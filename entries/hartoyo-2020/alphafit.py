"""Alpha blocking in the EEG of PhysioNet eegmmidb 1.0.0, and the neural population model of Hartoyo et al. (2020).

Loading of the baseline runs, the spectra and their Jensen-Shannon divergence, the two-state fits by particle swarm
optimization, the parameter responses and their slope on the divergence.

Where the parameters come from. "Paper" is doi:10.1371/journal.pcbi.1007662; "code" is its repository
github.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE at commit 49c4f5b; "ref 33" is
doi:10.1371/journal.pcbi.1006694 and its repository Hartoyo-et-al-2019-DATA-n-CODE at commit 39cf8c7. The letters are
those of the claims file.
- Spectra [S]: Oz, one minute, 160 Hz, Welch with a 4 s Hamming window and 50% overlap (ref 33, Methods, Spectral
  analysis of EEG data), bins from 2 to 20 Hz (Paper, EEG data), sum of 1. The window is Matlab's (symmetric), the
  language of the code; the choice moves D_JS by at most 0.2%.
- D_JS [J]: Eqs 10 and 11, natural logarithm.
- Model: Eqs 1 to 7, ranges of Table 1. Fixed points as FindSingularPoints.m finds them: roots between neighbouring
  points of a grid of 2000 values of h_e from -90 to 0 mV, the first stable one is used (CheckSolution.m).
- Fits [F]: Eq 12; swarm of RunPSOJointFitting.m (111 particles, inertia 1.2, factors 2.8 and 1.3, each times a uniform
  random number, step velocity/1.3, stop after more than 100 iterations in a row that improve the cost by less than
  1/500 of it). The swarm of ref 33 (RunPSO.m: 80 particles, factors 2 and 2) is an option.
- Responses [R] and slope [G]: NormalizeParamsets.m, ComputeGradient.m, ComputeGradientStatistics.m; 1e5 draws (S1
  Appendix, Fig C legend).

The engine computes the same cost as the code by a shorter route. The linearized 10-variable system reduces to
|Q|^2 / |P Q - K|^2 with cubic P and Q, so no matrix is inverted; stability is the Routh-Hurwitz criterion on the
remaining sixth-degree polynomial (the other four eigenvalues are -gamma_e and -gamma_i, twice each). `reference_cost`
is a plain port of the code, eigenvalues and matrix solves included, against which the notebook checks it. A particle
whose cost already exceeds its own best is dropped before the rest of its cost is computed, which changes no result.
"""

from __future__ import annotations

import hashlib
import io
import math
import os
import re
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import requests
import scipy.io
from numba import njit
from scipy.signal import welch, windows
from scipy.stats import spearmanr

SLUG, VERSION = "eegmmidb", "1.0.0"
FILES = f"https://physionet.org/files/{SLUG}/{VERSION}/"
SUMS_SHA256 = "7f5d16957d8ee7bce86cc7ccba0e5994f63f33781607eb3f838392d49311a208"  # of SHA256SUMS.txt, target list
CODE = ("https://raw.githubusercontent.com/cds-swinburne/Hartoyo-et-al-2020-DATA-n-CODE/"
        "49c4f5bdbeed7697ce507177e29ad7c86cba12a8/Datasets/")
FS = 160

# --- data ---------------------------------------------------------------------


def seed(claim: str, plus: int = 0) -> int:
    """The registry's seed of a claim."""
    return zlib.crc32(f"hartoyo-2020/{claim}".encode()) + plus


def fetch(url: str) -> bytes:
    for attempt in range(6):
        try:
            r = requests.get(url, timeout=120)
            if r.status_code == 200:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 ** attempt)
    raise OSError(f"could not read {url}")


def checksums() -> dict:
    raw = fetch(FILES + "SHA256SUMS.txt")
    if hashlib.sha256(raw).hexdigest() != SUMS_SHA256:
        raise ValueError("SHA256SUMS.txt differs from the pinned one")
    return {path: sha for sha, path in (line.split(maxsplit=1) for line in raw.decode().splitlines())}


def read_edf(raw: bytes) -> dict:
    """An EDF+ file of one-second records in memory: header fields, signals in physical units, annotation text."""
    n, start = int(raw[252:256]), int(raw[184:192])
    records, duration = int(raw[236:244]), float(raw[244:252])
    fields, at = {}, 256
    for name, width in (("label", 16), ("transducer", 80), ("unit", 8), ("pmin", 8), ("pmax", 8), ("dmin", 8),
                        ("dmax", 8), ("filter", 80), ("samples", 8), ("reserved", 32)):
        fields[name] = [raw[at + i * width:at + (i + 1) * width].decode("latin1").strip() for i in range(n)]
        at += n * width
    samples = np.array(fields["samples"], int)
    d = np.frombuffer(raw[start:start + 2 * samples.sum() * records], "<i2").reshape(records, samples.sum())
    off = np.r_[0, np.cumsum(samples)]
    signals = {}
    for i, label in enumerate(fields["label"]):
        if "Annotations" in label:
            notes = d[:, off[i]:off[i + 1]].tobytes().replace(b"\0", b"").decode("latin1")
            continue
        lo, hi, a, b = (float(fields[k][i]) for k in ("pmin", "pmax", "dmin", "dmax"))
        signals[label.strip(".")] = (d[:, off[i]:off[i + 1]].ravel() - a) * (hi - lo) / (b - a) + lo
    return dict(signals=signals, rate=samples[0] / duration, seconds=records * duration, unit=fields["unit"][0],
                digital=(float(fields["dmin"][0]), float(fields["dmax"][0])),
                physical=(float(fields["pmin"][0]), float(fields["pmax"][0])), notes=notes)


def load_baselines(subjects=range(1, 110)) -> dict:
    """{(subject, run): record} for run 1 (eyes open) and run 2 (eyes closed); Oz only, each file checked by SHA-256."""
    sums = checksums()

    def one(key):
        s, r = key
        path = f"S{s:03d}/S{s:03d}R{r:02d}.edf"
        raw = fetch(FILES + path)
        sha = hashlib.sha256(raw).hexdigest()
        if sha != sums[path]:
            raise ValueError(f"{path}: SHA-256 differs")
        e = read_edf(raw)
        every = np.array(list(e["signals"].values()))
        filled = np.flatnonzero((every != 0).any(0))
        return key, dict(oz=e["signals"]["Oz"], rate=e["rate"], seconds=e["seconds"], unit=e["unit"], sha=sha,
                         digital=e["digital"], physical=e["physical"], channels=len(every), codes=sorted(set(c for c in ("T0", "T1", "T2") if c in e["notes"])),
                         notes=re.findall(r"\+([\d.]+)([\d.]+)(T\d)", e["notes"]),
                         zeros_at_end=every.shape[1] - 1 - filled[-1])

    with ThreadPoolExecutor(8) as pool:
        return dict(pool.map(one, [(s, r) for s in subjects for r in (1, 2)]))


def deposited(name: str) -> dict:
    """A .mat file of the authors' code repository, at the pinned commit."""
    raw = fetch(CODE + name)
    m = {k: v for k, v in scipy.io.loadmat(io.BytesIO(raw)).items() if not k.startswith("_")}
    print(f"input {name}: sha256 {hashlib.sha256(raw).hexdigest()}")
    return next(iter(m.values()))


# --- spectra ------------------------------------------------------------------

FREQ = np.arange(8, 81) / 4  # 73 bins, 2 to 20 Hz


def spectrum_of(x, whole=False, detrend=False, symmetric=True):
    f, p = welch(x if whole else x[:60 * FS], FS, windows.hamming(4 * FS, sym=symmetric), 4 * FS, 2 * FS, detrend=detrend)
    p = p[(f >= 2) & (f <= 20)]
    return p / p.sum()


def djs(p, q):
    p, q = p / p.sum(), q / q.sum()
    m = (p + q) / 2
    return 0.5 * np.sum(p * np.log(p / m)) + 0.5 * np.sum(q * np.log(q / m))


# --- model --------------------------------------------------------------------

# Table 1, in the order of the code (README and RunPSOJointFitting.m)
TABLE1 = """tau_e 5 150; tau_i 5 150; gamma_e 0.1 1; gamma_i 0.01 0.1; Gamma_e 0.1 2; Gamma_i 0.1 2; Nee 2000 5000;
Nei 2000 5000; Nie 100 1000; Nii 100 1000; p_ee 0 10; p_ei 0 10; he_rest -80 -60; hi_rest -80 -60; he_eq -20 10;
hi_eq -90 -65; Se_max 0.05 0.5; Si_max 0.05 0.5; mu_e -55 -40; mu_i -55 -40; sigma_e 2 7; sigma_i 2 7; eta 0 2"""
RANGES = {n: (float(a), float(b)) for n, a, b in (row.split() for row in TABLE1.replace("\n", " ").split(";"))}
NAMES = list(RANGES)
DISTINCT = ["tau_e", "tau_i", "gamma_e", "gamma_i", "Gamma_e", "Gamma_i", "p_ee", "p_ei", "eta"]
EC = np.array([NAMES.index(n) for n in DISTINCT])  # eyes-closed values among the first 23; the eyes-open ones are 23 to 31
LO1, HI1 = (np.array([RANGES[n][k] for n in NAMES]) for k in (0, 1))
LO, HI = np.r_[LO1, LO1[EC]], np.r_[HI1, HI1[EC]]
EXAMPLES = [34, 25, 66, 80, 54]
# The 82 subjects, from the panel labels of S1 Appendix, Fig A
FIG_A = "1-4 6-11 14-18 20 21 23-31 34 35 38 40-44 47 48 50 52 54-57 59-62 64-66 70-72 74-82 84-87 89-98 100 104-109"
SUBJECTS = [s for part in FIG_A.split() for s in range(int(part.split("-")[0]), int(part.split("-")[-1]) + 1)]

JIT = dict(nogil=True, error_model="numpy")
W, LF = 2 * np.pi * FREQ / 1000, np.log(FREQ)
W2 = W * W
R2 = math.sqrt(2)
STEP, NB, H2000 = 90 / 128, 16, 90 / 1999


@njit(inline='always')
def fexp(x):
    """exp by scaling and squaring, plain arithmetic so that loops over it vectorize (relative error below 1e-9)"""
    y=x*(1/256)
    p=y*(1+y*(1/2)*(1+y*(1/3)*(1+y*(1/4)*(1+y*(1/5)))))
    p=p*(p+2);p=p*(p+2);p=p*(p+2);p=p*(p+2)
    p=p*(p+2);p=p*(p+2);p=p*(p+2);p=p*(p+2)
    return p+1
@njit(inline='always')
def rate_i(x,her,heeq,hieq,ide,idie,GNee,Gep,GNie,Se,mue,ke):
    """firing rate S_i that Eq 1 needs at he=x"""
    s=Se/(1+math.exp(ke*(mue-x)))
    return (x-her-(heeq-x)*ide*(GNee*s+Gep))/((hieq-x)*idie*GNie)
@njit(**JIT)
def state(p,step,g,co):
    """first stable fixed point of 22 params; fills co with the coefficients; returns 0 none,1 unstable,2 ok"""
    Te,Ti,ge,gi,A,B,Nee,Nei,Nie,Nii,Pee,Pei,her,hir,heeq,hieq,Se,Si,mue,mui,se,si=(p[0],p[1],p[2],p[3],p[4],p[5],p[6],p[7],p[8],p[9],p[10],p[11],p[12],p[13],p[14],p[15],p[16],p[17],p[18],p[19],p[20],p[21])
    e=math.e
    Ge=A*e/ge; Gi=B*e/gi
    ke=R2/se; ki=R2/si; ide=1/abs(heeq-her); idie=1/abs(hieq-her); i1=1/abs(heeq-hir); i2=1/abs(hieq-hir)
    GNee=Ge*Nee; Gep=Ge*Pee; GNei=Ge*Nei; Gpi=Ge*Pei; GNie=Gi*Nie; GNii=Gi*Nii
    start=min(her,hieq)-1e-6; n=int(-start/step)+2; found=0; tolr=1e-10*GNie*Si
    last=0.
    for blk in range(0,n,NB):
        for j in range(NB):
            he=start+(blk+j)*step
            s=Se/(1+fexp(ke*(mue-he)))
            num=he-her-(heeq-he)*ide*(GNee*s+Gep)
            psi=(hieq-he)*idie*GNie
            sc=min(max(num/psi,0.),Si)
            a=(GNei*s+Gpi)*i1; b=GNii*sc*i2
            hs=(hir+heeq*a+hieq*b)/(1+a+b)
            g[j+1]=psi*Si/(1+fexp(ki*(mui-hs)))-num
        g[0]=last if blk>0 else g[1]
        last=g[NB]
        for j in range(NB):
            if (g[j]>0)==(g[j+1]>0): continue
            b=start+(blk+j)*step; a=b-step; fa=g[j]; fb=g[j+1]; side=0
            for it in range(60):
                x=(fa*b-fb*a)/(fa-fb)
                s=Se/(1+math.exp(ke*(mue-x)))
                num=x-her-(heeq-x)*ide*(GNee*s+Gep)
                psi=(hieq-x)*idie*GNie
                sc=min(max(num/psi,0.),Si)
                hs=(hir+heeq*(GNei*s+Gpi)*i1+hieq*GNii*sc*i2)/(1+(GNei*s+Gpi)*i1+GNii*sc*i2)
                Sii=Si/(1+math.exp(ki*(mui-hs)))
                fx=psi*Sii-num
                if abs(fx)<tolr or b-a<1e-12: break
                if (fx>0)==(fb>0):
                    if side==-1:
                        m=1-fx/fb; fa*=m if m>0 else .5
                    b=x;fb=fx; side=-1
                else:
                    if side==1:
                        m=1-fx/fa; fb*=m if m>0 else .5
                    a=x;fa=fx; side=1
            # the code's scan sees a root only between two neighbours of its 2000 points at which 0<S_i<S_i max
            i0=math.floor((x+90)/H2000); u0=-90+i0*H2000; u1=u0+H2000
            r0=rate_i(u0,her,heeq,hieq,ide,idie,GNee,Gep,GNie,Se,mue,ke); r1=rate_i(u1,her,heeq,hieq,ide,idie,GNee,Gep,GNie,Se,mue,ke)
            if u0<-90 or u1>1e-9 or not (r0>0 and r0<Si and r1>0 and r1<Si): continue
            found=1
            Iee=GNee*s+Gep; Iei=GNei*s+Gpi; Iie=GNie*Sii; Iii=GNii*Sii
            a1=(Iee*ide+Iie*idie+1)/Te; a2=(Iei*i1+Iii*i2+1)/Ti
            k1=(heeq-x)*ide/Te; k2=(hieq-x)*idie/Te; k3=(heeq-hs)*i1/Ti; k4=(hieq-hs)*i2/Ti
            dS=ke*s*(1-s/Se); dI=ki*Sii*(1-Sii/Si)
            c1=A*ge*e*Nee*dS; c3=A*ge*e*Nei*dS; c2=B*gi*e*Nie*dI; c4=B*gi*e*Nii*dI
            p2=a1+2*ge;p1=ge*ge+2*a1*ge;p0=a1*ge*ge-k1*c1
            q2=a2+2*gi;q1=gi*gi+2*a2*gi;q0=a2*gi*gi-k4*c4
            K=k2*c2*k3*c3
            d5=p2+q2;d4=p1+q1+p2*q2;d3=p0+q0+p2*q1+p1*q2;d2=p2*q0+p0*q2+p1*q1;d1=p1*q0+p0*q1;d0=p0*q0-K
            b1=d4-d3/d5; b2=d2-d1/d5
            if d5>0 and b1>0 and d0>0:
                r1=d3-d5*b2/b1; r2=d1-d5*d0/b1
                if r1>0:
                    t1=b2-b1*r2/r1
                    if t1>0 and r2-r1*d0/t1>0:
                        co[0]=p2;co[1]=p1;co[2]=p0;co[3]=q2;co[4]=q1;co[5]=q0;co[6]=K;co[7]=x
                        return 2
    return found
@njit(**JIT)
def spectrum(co,eta,W,W2,LF,out):
    p2,p1,p0,q2,q1,q0,K=co[0],co[1],co[2],co[3],co[4],co[5],co[6]
    for k in range(W.shape[0]):
        w=W[k];w2=W2[k]
        pr=p0-p2*w2; pi=w*(p1-w2); qr=q0-q2*w2; qi=w*(q1-w2)
        dr=pr*qr-pi*qi-K; di=pr*qi+pi*qr
        out[k]=(qr*qr+qi*qi)/(dr*dr+di*di)*fexp(-eta*LF[k])
@njit(**JIT)
def sse(m,S):
    """0.5*sum((a*m-S)^2) with a by least squares"""
    n=S.shape[0]; x=np.zeros(8);y=np.zeros(8);z=np.zeros(8)
    nn=n//8*8
    for i in range(0,nn,8):
        for l in range(8):
            u=m[i+l];v=S[i+l]; x[l]+=u*v;y[l]+=u*u;z[l]+=v*v
    sx=x.sum();sy=y.sum();sz=z.sum()
    for i in range(nn,n):
        sx+=m[i]*S[i];sy+=m[i]*m[i];sz+=S[i]*S[i]
    return .5*(sz-sx*sx/sy)
@njit(**JIT)
def cost2(x,LO,HI,Sc,So,lam,bound,step,W,W2,LF,g,co,sp,pp):
    """cost of 32 params. When bound<=1e16, a value that cannot be below bound may be returned as 1e16"""
    phys=True; skip=bound<=1e16
    for z in range(32):
        if x[z]<LO[z] or x[z]>HI[z]:
            phys=False;break
    if not phys and skip: return 1e16
    c=0.
    if lam>0 and phys:
        reg=0.
        for z in range(6): reg+=abs(x[23+z]-x[z])/(HI[z]-LO[z])
        reg+=abs(x[29]-x[10])/(HI[10]-LO[10])+abs(x[30]-x[11])/(HI[11]-LO[11])+abs(x[31]-x[22])/(HI[22]-LO[22])
        c=lam*2*reg/9
        if skip and c>=bound: return 1e16
    for z in range(22): pp[z]=x[z]
    r1=state(pp,step,g,co)
    if r1==0: return 1e18
    if r1==1 and skip: return 1e17
    if phys and r1==2:
        spectrum(co,x[22],W,W2,LF,sp); c+=sse(sp,Sc)
        if skip and c>=bound: return 1e16
    for z in range(6): pp[z]=x[23+z]
    pp[10]=x[29];pp[11]=x[30]
    r2=state(pp,step,g,co)
    if r2==0: return 1e18
    if r1==1 or r2==1: return 1e17
    if not phys: return 1e16
    spectrum(co,x[31],W,W2,LF,sp); c+=sse(sp,So)
    return c
@njit(**JIT)
def cost1(x,nf,LO,HI,So,skip,step,W,W2,LF,g,co,sp):
    phys=True
    for z in range(nf):
        if x[z]<LO[z] or x[z]>HI[z]:
            phys=False;break
    if not phys and skip: return 1e16
    r=state(x,step,g,co)
    if r==0: return 1e18
    if r==1: return 1e17
    if not phys: return 1e16
    spectrum(co,x[22] if nf==23 else 0.,W,W2,LF,sp)
    return sse(sp,So)
@njit(**JIT)
def seedrng(seed,L):
    """state of L parallel xorshift128+ generators, filled by SplitMix64 from the seed"""
    st=np.empty((2,L),np.uint64); z0=np.uint64(seed)
    for a in range(2):
        for l in range(L):
            z0=z0+np.uint64(0x9E3779B97F4A7C15); z=z0
            z=(z^(z>>np.uint64(30)))*np.uint64(0xBF58476D1CE4E5B9)
            z=(z^(z>>np.uint64(27)))*np.uint64(0x94D049BB133111EB)
            st[a,l]=z^(z>>np.uint64(31))
    return st
@njit(**JIT)
def fill(o1,o2,a,b):
    """2 L uniform numbers in [0,1), of 32 bits each"""
    for l in range(a.shape[0]):
        x=a[l];y=b[l];r=x+y
        x=x^(x<<np.uint64(23)); x=x^y^(x>>np.uint64(18))^(y>>np.uint64(5))
        a[l]=y;b[l]=x
        o1[l]=np.float64(r>>np.uint64(32))*(1/4294967296)
        o2[l]=np.float64(r&np.uint64(0xFFFFFFFF))*(1/4294967296)
@njit(**JIT)
def pso(kind,Sc,So,lam,seed,LO,HI,step,W,W2,LF,best,ns=111,wi=1.2,c1=2.8,c2=1.3,dt=1/1.3,tol=1/500,patience=100,maxit=20000):
    """one swarm; returns lowest cost and iterations, and writes the best parameters to best"""
    nd=LO.shape[0]; L=(ns+1)//2; nr=2*L
    x=np.empty((nd,ns));v=np.zeros((nd,ns));pb=np.zeros((nd,ns));pc=np.full(ns,1e18)
    ua=np.empty(nr);ub=np.empty(nr);uc=np.empty(nr); st=seedrng(seed,L); sa=st[0]; sb=st[1]; inside=np.empty(ns,np.bool_)
    g=np.empty(NB+1);co=np.empty(8);sp=np.empty(W.shape[0]);pp=np.empty(22);xi=np.zeros(max(nd,23))
    for d in range(nd):
        fill(ua[:L],ua[L:],sa,sb)
        for i in range(ns): x[d,i]=LO[d]+ua[i]*(HI[d]-LO[d])
    vb=1e18;stuck=0;it=0;gb=0
    while it<maxit:
        it+=1
        inside[:]=True
        for d in range(nd):
            lo=LO[d];hi=HI[d]
            for i in range(ns): inside[i]&=(x[d,i]>=lo)&(x[d,i]<=hi)
        for i in range(ns):
            if not inside[i] and pc[i]<=1e16: continue
            for d in range(nd): xi[d]=x[d,i]
            if kind==2: val=cost2(xi,LO,HI,Sc,So,lam,pc[i],step,W,W2,LF,g,co,sp,pp)
            else: val=cost1(xi,nd,LO,HI,So,pc[i]<=1e16,step,W,W2,LF,g,co,sp)
            if val<pc[i]:
                pc[i]=val
                for d in range(nd): pb[d,i]=xi[d]
        prev=vb
        gb=0
        for i in range(ns):
            if pc[i]<pc[gb]: gb=i
        vb=pc[gb]
        if prev-vb<vb*tol: stuck+=1
        else: stuck=0
        if stuck>patience or vb<=1e-10: break
        for d in range(nd):
            fill(ua[:L],ua[L:],sa,sb);fill(ub[:L],ub[L:],sa,sb);fill(uc[:L],uc[L:],sa,sb); gd=pb[d,gb]
            for i in range(ns):
                xn=x[d,i]+v[d,i]*dt
                v[d,i]=ua[i]*wi*v[d,i]+c1*ub[i]*(pb[d,i]-xn)+c2*uc[i]*(gd-xn)
                x[d,i]=xn
    for d in range(nd): best[d]=pb[d,gb]
    return vb,it


# --- running fits -------------------------------------------------------------

SWARM_2020 = dict(ns=111, c1=2.8, c2=1.3)
SWARM_REF33 = dict(ns=80, c1=2.0, c2=2.0)


def _pool(run, jobs):
    run(jobs[0])  # compiles before the threads start
    with ThreadPoolExecutor(os.cpu_count() or 1) as pool:
        list(pool.map(run, jobs))


def fit_pairs(spectra, lam, seeds, swarm=SWARM_2020):
    """Joint fits of (n, 2, 73) spectra (EC, EO) with penalty lam (Eq 12), one per seed of seeds (n, k).
    Returns the costs and the parameters, each subject's fits sorted by cost."""
    n, k = seeds.shape
    cost, par = np.empty((n, k)), np.empty((n, k, 32))

    def run(job):
        i, j = job
        cost[i, j] = pso(2, spectra[i, 0].copy(), spectra[i, 1].copy(), lam, int(seeds[i, j]), LO, HI, STEP, W, W2, LF,
                         par[i, j], **swarm)[0]

    _pool(run, [(i, j) for i in range(n) for j in range(k)])
    return ranked(cost, par)


def fit_single(spectrum, eta, seeds, swarm):
    """Fits of one spectrum by least squares (ref 33, Eq 19), with 22 parameters (eta False) or 23. gamma_i has the range
    of ref 33, Table 1 (0.01 to 0.5 per ms)."""
    nd = 23 if eta else 22
    lo, hi = LO1[:nd].copy(), HI1[:nd].copy()
    hi[NAMES.index("gamma_i")] = 0.5
    cost, par = np.empty((1, len(seeds))), np.empty((1, len(seeds), nd))

    def run(j):
        cost[0, j] = pso(1, spectrum, spectrum, 0.0, int(seeds[j]), lo, hi, STEP, W, W2, LF, par[0, j], **swarm)[0]

    _pool(run, list(range(len(seeds))))
    cost, par = ranked(cost, par)
    return cost[0], (par[0] - lo) / (hi - lo)


def fit_seeds(plus, k):
    """k seeds for each of the 82 subjects, from the seed of claim fig4-pei-slope plus `plus`. The claims on the joint
    fits share them, and every lambda uses the same ones, as in the authors' code."""
    return np.random.default_rng(seed("fig4-pei-slope", plus)).integers(1, 2**62, size=(len(SUBJECTS), k))


def ranked(cost, par):
    order = np.argsort(cost, 1)
    return np.take_along_axis(cost, order, 1), np.take_along_axis(par, order[:, :, None], 1)


def keep(fits, share=0.1):
    """The share of the fits with the lowest cost (Model fitting strategy: 10 percent)."""
    cost, par = fits
    k = max(1, round(share * cost.shape[1]))
    return cost[:, :k], par[:, :k]


def pooled(*sets):
    return ranked(np.concatenate([s[0] for s in sets], 1), np.concatenate([s[1] for s in sets], 1))


def state_of(par, eyes_open):
    """The 22 model parameters and eta of one state."""
    p = np.array(par[:22], float)
    if eyes_open:
        p[EC[:8]] = par[23:31]
        return p, par[31]
    return p, par[22]


def model_psd(par, eyes_open, freq=FREQ):
    """Unscaled model spectrum of one state, None when no stable fixed point is found."""
    p, eta = state_of(par, eyes_open)
    co = np.zeros(8)
    if state(p, STEP, np.empty(NB + 1), co) != 2:
        return None
    w = 2 * np.pi * freq / 1000
    out = np.empty(len(freq))
    spectrum(co, eta, w, w * w, np.log(freq), out)
    return out


def scaled(model, data):
    """alpha times the model spectrum, alpha by least squares (ref 33, Eq 12)."""
    return model * (model @ data) / (model @ model)


def misfit(par, pair):
    """The first two terms of Eq 12."""
    return sum(0.5 * np.sum((scaled(model_psd(par, k == 1), pair[k]) - pair[k]) ** 2) for k in (0, 1))


def misfits(fits, spectra):
    """misfit of every fit, (subjects, fits)"""
    return np.array([[misfit(p, pair) for p in par] for par, pair in zip(fits[1], spectra)])


def cost_of(par, pair, lam):
    """Eq 12 for one parameter set."""
    return cost2(np.ascontiguousarray(par, float), LO, HI, pair[0].copy(), pair[1].copy(), lam, 1e99, STEP, W, W2, LF,
                 np.empty(NB + 1), np.empty(8), np.empty(73), np.empty(22))


# --- responses and slopes -----------------------------------------------------


def normalized(par):
    return 2 * (par - LO) / (HI - LO) - 1


def responses(par):
    """Eq 8 in normalized coordinates, (subjects, fits, 9) in the order of DISTINCT."""
    z = normalized(par)
    return z[..., 23:] - z[..., EC]


def slope(values, d, rng, draws=100_000):
    """[G]: values (subjects, fits); mean and SD, over draws, of the slope through the origin."""
    m, s = values.mean(1), values.std(1, ddof=1)
    g = ((m + s * rng.standard_normal((draws, len(d)))) @ d) / (d @ d)
    return g.mean(), g.std(ddof=1)


def rho(a, b):
    return spearmanr(a, b)[0]


def kld(unit, bins=10):
    """Divergence of a posterior sample from the uniform prior, 10-bin histogram (ref 33, Methods)."""
    p = np.histogram(unit, bins=bins, range=(0, 1))[0] / len(unit)
    p = p[p > 0]
    return float(np.sum(p * np.log(p * bins)))


# --- plain port of the code, for checking -------------------------------------


@njit(**JIT)
def _residual(h, q):
    """zfun of FindSingularPoints.m and the quantities there; NaN where S_i is outside (0, S_i max)"""
    e = math.e
    ge, gi = q[4] * e / q[2], q[5] * e / q[3]
    s = q[16] / (1 + math.exp(-R2 * (h - q[18]) / q[20]))
    iee = ge * q[6] * s + ge * q[10]
    iie = (h - q[12] - (q[14] - h) / abs(q[14] - q[12]) * iee) / ((q[15] - h) / abs(q[15] - q[12]))
    sii = iie / (gi * q[8])
    if not (sii > 0 and sii < q[17]):
        return np.nan, 0.0, 0.0, 0.0, 0.0, 0.0
    hi = -(q[21] / R2) * math.log(q[17] / sii - 1) + q[19]
    iei = ge * q[7] * s + ge * q[11]
    iii = gi * q[9] * sii
    f = q[13] - hi + (q[14] - hi) / abs(q[14] - q[13]) * iei + (q[15] - hi) / abs(q[15] - q[13]) * iii
    return f, hi, iee, iei, iie, iii


@njit(**JIT)
def _check(q, jm):
    """CheckSolution.m: 0 no fixed point, 1 none stable, 2 stable, with the Jacobian in jm"""
    n, m, found = 2000, 0, 0
    f, he = np.empty(n), np.empty(n)
    for i in range(n):
        h = -90 + 90 * i / (n - 1)
        v = _residual(h, q)[0]
        if not np.isnan(v):
            f[m] = v
            he[m] = h
            m += 1
    for i in range(m - 1):
        # a sign change across a gap in the valid range has no root (Matlab returns a complex h_i there and drops it)
        if f[i] * f[i + 1] > 0 or he[i + 1] - he[i] > 0.06:
            continue
        a, b, fa = he[i], he[i + 1], f[i]
        for _ in range(45):
            c = 0.5 * (a + b)
            fc = _residual(c, q)[0]
            if fc * fa <= 0:
                b = c
            else:
                a, fa = c, fc
        x = 0.5 * (a + b)
        v, hi, iee, iei, iie, iii = _residual(x, q)
        if np.isnan(v):
            continue
        found = 1
        jm[:] = 0
        d1, d2, d3, d4 = abs(q[14] - q[12]), abs(q[12] - q[15]), abs(q[14] - q[13]), abs(q[15] - q[13])
        jm[0, 0] = -(iee / d1 + iie / d2 + 1) / q[0]
        jm[0, 2], jm[0, 4] = -(x - q[14]) / (q[0] * d1), -(x - q[15]) / (q[0] * d2)
        jm[1, 1] = -(iei / d3 + iii / d4 + 1) / q[1]
        jm[1, 6], jm[1, 8] = (q[14] - hi) / (q[1] * d3), -(hi - q[15]) / (q[1] * d4)
        a1, a2 = math.exp(R2 * (q[18] - x) / q[20]), math.exp(R2 * (q[19] - hi) / q[21])
        se = q[4] * q[16] * q[2] * math.e * R2 * a1 / (q[20] * (a1 + 1) ** 2)
        si = q[5] * q[17] * q[3] * math.e * R2 * a2 / (q[21] * (a2 + 1) ** 2)
        for row, col, gain, rate in ((2, 0, se * q[6], q[2]), (4, 1, si * q[8], q[3]), (6, 0, se * q[7], q[2]),
                                     (8, 1, si * q[9], q[3])):
            jm[row, row + 1] = 1
            jm[row + 1, col] = gain
            jm[row + 1, row], jm[row + 1, row + 1] = -rate ** 2, -2 * rate
        if np.linalg.eigvals(jm.astype(np.complex128)).real.max() <= 0:
            return 2
    return found


@njit(**JIT)
def _reference(x, sc, so, penalty, lo, hi, ec):
    q = x[:22].copy()
    q2 = q.copy()
    for z in range(8):
        q2[ec[z]] = x[23 + z]
    j1, j2 = np.zeros((10, 10)), np.zeros((10, 10))
    a, b = _check(q, j1), _check(q2, j2)
    if a == 0 or b == 0:
        return 1e18
    if a == 1 or b == 1:
        return 1e17
    if ((x < lo) | (x > hi)).any():
        return 1e16
    cost, drive, o = 0.0, np.zeros(10, np.complex128), np.empty(73)
    drive[3] = 1
    for jm, eta, data in ((j1, x[22], sc), (j2, x[31], so)):
        for k in range(73):
            f = (k + 8) / 4
            m = jm.astype(np.complex128)
            for d in range(10):
                m[d, d] -= 0.002j * math.pi * f
            y = np.linalg.solve(m, drive)[0]
            o[k] = (y.real ** 2 + y.imag ** 2) / f ** eta
        g = (o * data).sum() / (o * o).sum()
        cost += 0.5 * ((g * o - data) ** 2).sum()
    reg = 0.0
    for z in range(9):
        reg += abs(x[23 + z] - x[ec[z]]) / (hi[ec[z]] - lo[ec[z]])
    return cost + penalty * reg / 9


def reference_cost(par, pair, lam):
    """The cost by a plain port of CheckSolution.m and RunPSOJointFitting.m; the code's penalty is lam times half of Eq 12's,
    so lam of Eq 12 is passed on doubled."""
    return _reference(np.array(par, float), pair[0].copy(), pair[1].copy(), 2 * lam, LO, HI, EC)
