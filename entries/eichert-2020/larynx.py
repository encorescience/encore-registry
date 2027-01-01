"""Streaming and fMRI helpers for OpenNeuro ds002634 (Eichert et al. 2020, Cerebral Cortex), snapshot 3.0.0.

Everything is read over HTTPS into memory from the URL OpenNeuro pins to the snapshot. FSL and Connectome Workbench
cannot be installed from PyPI in a locked environment, so the first-level and group models of the paper's Methods are written
here in numpy and ANTs. Where each parameter comes from:

* first 25 volumes dropped: the dataset's README ("the first 25 volumes ... need to be discarded").
* fieldmap not applied to sub-11 Factorial: the dataset's README.
* 5 mm FWHM smoothing, 90 s high-pass, motion parameters and outlier volumes as regressors, rest unmodelled, contrasts:
  Methods, fMRI Data Analysis (claims file M1, M2).
* haemodynamic response (claims file O1): "gamma" = FEAT's default gamma (sd 3 s, mean lag 6 s) with temporal derivative,
  "dgamma" = double gamma without derivative. Both are run.
* outlier volumes: refrms above the 75th percentile + 1.5 IQR, the fsl_motion_outliers default (claims file O1).
* prewhitening: FILM's scheme (Woolrich et al. 2001, cited in the Methods), Tukey taper at sqrt(T), spatially smoothed;
  voxels pooled in 100 bins of autocorrelation, a numerical shortcut that cannot change a result materially.
* individual threshold: Gaussian field theory at P < 0.05 with the resel count (func_task_surf.sh, ptoz 0.05 -g).
* group model: FLAME stage 1 (Methods, Volumetric Group Average Activation Maps), REML between-subject variance.
* tongue sphere of 7 voxels diameter = 16.8 mm (supplement, Regions-of-interest); radius 7 mm in the code, a variant.
* registration: a mutual-information affine and ANTs SyN in place of FLIRT + FNIRT, and boundary-based rigid registration to
  the deposited surfaces in place of FLIRT (substitutions, recorded as deviations). No step draws random numbers.
"""
import os
os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS","1")
for _k in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ.setdefault(_k,"1")
import gzip,io,json,time,zlib,resource,warnings
import numpy as np, pandas as pd, nibabel as nib, requests, ants
from scipy import ndimage as ni, optimize as op, stats
from scipy.linalg import toeplitz
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation
from skimage.restoration import unwrap_phase

DATASET,TAG="ds002634","3.0.0"
SEED=zlib.crc32(b"eichert-2020/fig2a-vocalization-two-regions")%2**31   # passed to ANTs, whose deformable stage does not sample
_F={}
def files():
    """filename -> record of the pinned snapshot (size, id = checksum, urls)"""
    if not _F:
        q='{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed directory id urls } } }'%(DATASET,TAG)
        r=_retry(lambda:requests.post("https://openneuro.org/crn/graphql",json={"query":q},timeout=120))
        _F.update({x["filename"]:x for x in r.json()["data"]["snapshot"]["files"] if not x["directory"]})
    return _F
def _retry(f,n=5):
    for i in range(n):
        try:
            r=f(); r.raise_for_status(); return r
        except Exception:
            if i==n-1: raise
            time.sleep(3*2**i)
def geturl(u): return _retry(lambda:requests.get(u,timeout=300)).content
def get(n): return geturl(files()[n]["urls"][0])
def gii(n): return nib.gifti.GiftiImage.from_bytes(get(n))
def nii(n,ras=False):
    i=nib.Nifti1Image.from_bytes(gzip.decompress(get(n))); return nib.as_closest_canonical(i) if ras else i   # the group maps are stored left-right flipped
def tsv(n): return pd.read_csv(io.BytesIO(get(n)),sep="\t")
def csv(n): return pd.read_csv(io.BytesIO(get(n)))

# ---------- anatomy
TF="https://templateflow.s3.amazonaws.com/"
def urlnii(u): return nib.Nifti1Image.from_bytes(gzip.decompress(geturl(u)))
L=np.diag([-1.,-1,1])
def to_ants(data,aff):
    M=L@aff[:3,:3]; sp=np.linalg.norm(M,axis=0)
    return ants.from_numpy(np.asarray(data,dtype=np.float32),origin=tuple(L@aff[:3,3]),spacing=tuple(sp),direction=M/sp)
def pts(p,tl,inv):
    q=pd.DataFrame(p@L,columns=list("xyz")); return ants.apply_transforms_to_points(3,q,tl,whichtoinvert=inv)[list("xyz")].values@L
def apply(A,x): return x@A[:3,:3].T+A[:3,3]
def samp(img,aff,p,order=1,cval=0.): return ni.map_coordinates(img,apply(np.linalg.inv(aff),p).T,order=order,cval=cval)
def rigid(p,c):
    A=np.eye(4); A[:3,:3]=Rotation.from_euler("xyz",p[3:],degrees=True).as_matrix(); A[:3,3]=c+p[:3]-A[:3,:3]@c; return A
def normals(v,f):
    n=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]); o=np.zeros_like(v)
    for i in range(3): np.add.at(o,f[:,i],n)
    return o/np.maximum(np.linalg.norm(o,axis=1,keepdims=True),1e-9)
def affine12(p,c):
    """rigid part, then scales and shears about c"""
    A=rigid(p[:6],c); S=np.eye(3)+np.array([[p[6],p[9],p[10]],[0,p[7],p[11]],[0,0,p[8]]]); B=np.eye(4); B[:3,:3]=S; B[:3,3]=c-S@c; return A@B
def mi_reg(fix,fA,mov,mA,M0,dof=6,step=(8.,4.),mask=None):
    """linear registration by mutual information (32 bins, all points of a regular grid, Powell). Returns the matrix from
    fixed to moving scanner coordinates. ANTs' own linear stages draw jittered samples and do not repeat to the voxel."""
    M=M0; mm=np.percentile(mov,99.5); fm=np.percentile(fix,99.5)
    for st in step:
        vs=np.linalg.norm(fA[:3,:3],axis=0); F=ni.gaussian_filter(fix.astype(np.float32),st/2.355/vs); V=ni.gaussian_filter(mov.astype(np.float32),st/2.355/np.linalg.norm(mA[:3,:3],axis=0)); sl=tuple(slice(0,None,max(1,int(round(st/v)))) for v in vs)
        g=np.stack(np.meshgrid(*[np.arange(n)[s] for n,s in zip(fix.shape,sl)],indexing="ij"),-1).reshape(-1,3); k=(mask[tuple(g.T)] if mask is not None else F[tuple(g.T)]>.05*fm); g=g[k]
        a=np.clip(F[tuple(g.T)]/fm*31,0,31); q=apply(fA,g.astype(float)); c=q.mean(0); inv=np.linalg.inv(mA); ai=a.astype(int)
        def cost(x):
            w=ni.map_coordinates(V,apply(inv@M@(rigid if dof==6 else affine12)(x*sc,c),q).T,order=1,cval=0.); b=np.clip(w/mm*30,0,30); bi=b.astype(int); fr=b-bi
            h=np.bincount(ai*32+bi,1-fr,1024)+np.bincount(ai*32+bi+1,fr,1024); h=h.reshape(32,32)/len(q); e=lambda p:-(p[p>0]*np.log(p[p>0])).sum(); return -(e(h.sum(0))+e(h.sum(1)))/e(h)
        sc=np.r_[np.ones(6),np.full(6,.01)][:dof]; x=op.minimize(cost,np.zeros(dof),method="Powell",options=dict(xtol=1e-2,ftol=1e-6,maxiter=12)).x; M=M@(rigid if dof==6 else affine12)(x*sc,c)
    return M
def aff_file(M):
    """scanner-space matrix (fixed to moving) as an ANTs transform file"""
    import tempfile
    A=np.diag([-1.,-1,1,1])@M@np.diag([-1.,-1,1,1]); x=ants.create_ants_transform(transform_type="AffineTransform",dimension=3,matrix=A[:3,:3],offset=A[:3,3]); f=tempfile.mktemp(suffix=".mat"); ants.write_transform(x,f); return f
def anat(s,mni,mask):
    """bias correction, 12-parameter affine and SyN to MNI152; boundary-based rigid fit of the AC-PC surfaces to the raw T1w"""
    t0=time.time(); S=f"sub-{s:02d}"; t=nii(f"{S}/anat/{S}_T1w.nii.gz"); T=t.get_fdata(dtype=np.float32); A=t.affine; X=mni.get_fdata(dtype=np.float32); bm=mask.get_fdata()>0
    com=lambda x,a:apply(a,np.array([ni.center_of_mass(x>.2*np.percentile(x,99))]))[0]; M0=np.eye(4); M0[:3,3]=com(T,A)-com(X,mni.affine)
    M1=mi_reg(X,mni.affine,T,A,M0,6,(8.,)); M1=mi_reg(X,mni.affine,T,A,M1,12,(8.,),mask=ni.binary_dilation(bm,iterations=3))
    g=np.indices(T.shape).reshape(3,-1).T.astype(np.float32); br=(ni.map_coordinates(bm.astype(np.float32),apply(np.linalg.inv(mni.affine)@np.linalg.inv(M1)@A,g).T,order=1)>.5).reshape(T.shape)
    mv=to_ants(T,A); mvb=ants.n4_bias_field_correction(mv,mask=to_ants(br,A),shrink_factor=4)*to_ants(br,A); fx=to_ants(X*bm,mni.affine)
    M1=mi_reg(X*bm,mni.affine,mvb.numpy(),A,M1,12,(4.,),mask=ni.binary_dilation(bm,iterations=2))
    r2=ants.registration(fx,mvb,"SyNOnly",initial_transform=aff_file(M1),syn_metric="mattes",syn_sampling=32,reg_iterations=(100,70,30),random_seed=SEED)
    out=dict(T=mvb.numpy(),A=A,fwd=r2["fwdtransforms"],inv=r2["invtransforms"],warped=r2["warpedmovout"].numpy()); r1=dict(fwdtransforms=[aff_file(M1)])
    surf={}; V=[];N=[];TH=[]
    for h in "LR":
        g=gii(f"derivatives/{S}/anat/{S}.{h}.midthickness.native.surf.gii"); v=g.darrays[0].data.astype(float); f=g.darrays[1].data
        th=gii(f"derivatives/{S}/anat/{S}.{h}.thickness.native.shape.gii").darrays[0].data
        n=normals(v,f); surf[h]=(v,f,n,th); V.append(v);N.append(n);TH.append(th)
    V=np.vstack(V);N=np.vstack(N);TH=np.concatenate(TH); k=np.flatnonzero(TH>1)[::15]; V=V[k];N=N[k];TH=TH[k]
    # start: rigid part of the MNI affine
    p=V[::10]; q=pts(p,r1["fwdtransforms"],[False]); a=p-p.mean(0);b=q-q.mean(0); U,_,W=np.linalg.svd(a.T@b); R=(W.T@np.diag([1,1,np.linalg.det(W.T@U.T)])@U.T); A0=np.eye(4);A0[:3,:3]=R;A0[:3,3]=q.mean(0)-R@p.mean(0)
    Tb=ni.gaussian_filter(T,.5); c=V.mean(0)
    d=(TH/2+1)[:,None]
    def cost(x):
        M=A0@rigid(x,c); wi=samp(Tb,A,apply(M,V-N*d)); ou=samp(Tb,A,apply(M,V+N*d)); return -np.mean(np.tanh(3*(wi-ou)/(wi+ou+1e-3)))
    best=None
    for y in (-6,0,6):
        for z in (-6,0,6):
            c0=cost(np.array([0,y,z,0,0,0.]));
            if best is None or c0<best[0]: best=(c0,np.array([0,y,z,0,0,0.]))
    x=best[1]
    for it in range(2): x=op.minimize(cost,x,method="Powell",options=dict(xtol=1e-3,ftol=1e-5)).x
    out.update(M=A0@rigid(x,c),bbr=(best[0],cost(x),x),surf=surf,t=time.time()-t0)
    return out

# ---------- time series
TR=.8; NDISC=25
def stream(n,skip=NDISC):
    """the BOLD volumes after the first skip, decompressed as they arrive; a broken connection starts the file again"""
    for i in range(4):
        try: return _stream(n,skip)
        except (requests.RequestException,AssertionError,StopIteration,zlib.error):
            if i==3: raise
            time.sleep(5*2**i)
def _stream(n,skip):
    r=requests.get(files()[n]["urls"][0],stream=True,timeout=300); r.raise_for_status(); d=zlib.decompressobj(31)
    head=b""; it=r.iter_content(1<<20)
    while len(head)<352: head+=d.decompress(next(it))
    h=nib.Nifti1Header.from_fileobj(io.BytesIO(head),check=False); sh=h.get_data_shape(); off=int(h["vox_offset"])
    nv=int(np.prod(sh[:3])); buf=np.empty(((sh[3]-skip),nv),np.float32); mv=memoryview(buf).cast("B")
    start=off+skip*nv*4; pos=0; chunk=head
    while True:
        a=max(start-pos,0)
        if a<len(chunk):
            c=chunk[a:]; o=pos+a-start; mv[o:o+len(c)]=c[:len(mv)-o]
        pos+=len(chunk)
        try: chunk=d.decompress(next(it))
        except StopIteration: break
    assert pos-start==buf.nbytes,(pos,start,buf.nbytes)
    return buf.reshape((-1,)+tuple(sh[:3][::-1])), h.get_best_affine(), h   # T,z,y,x
def moco(D,z=2.4):
    """rigid Gauss-Newton to the middle volume (MCFLIRT's default reference), trilinear"""
    T,nz,ny,nx=D.shape; ref=ni.gaussian_filter(D[T//2],1.); thr=.25*np.percentile(ref,98)
    g=np.array(np.gradient(ref)); m=ni.binary_erosion(ref>thr,iterations=1); m[:2]=m[-2:]=False
    idx=np.argwhere(m)[::6].astype(float); c=np.array([nz,ny,nx])/2.; ii=tuple(idx.astype(int).T)
    G=g[(slice(None),)+ii].T; r=(idx-c)
    J=np.hstack([G,np.cross(r,G)]); y=ref[ii]
    P=np.zeros((T,6)); p=np.zeros(6)
    def step(vol,p,n):
        for _ in range(n):
            q=r@Rotation.from_rotvec(p[3:]).as_matrix().T+c+p[:3]
            v=ni.map_coordinates(vol,q.T,order=1,mode="nearest"); w=y*(v@y)/(y@y)
            e=v*(y@y)/(v@y)-y; s=1.4826*np.median(np.abs(e))+1e-6; W=1/(1+(e/(3*s))**2)
            d=np.linalg.solve((J*W[:,None]).T@J,(J*W[:,None]).T@e); p=np.r_[p[:3]-d[:3],(Rotation.from_rotvec(-d[3:])*Rotation.from_rotvec(p[3:])).as_rotvec()]
            if np.abs(d[:3]).max()<.002 and np.abs(d[3:]).max()<4e-5: break
        return p
    for t in list(range(T//2,T))+list(range(T//2-1,-1,-1)):
        if t==T//2-1: p=P[T//2]
        p=step(ni.gaussian_filter(D[t],1.,truncate=2),p.copy(),6); P[t]=p
    return P,c
def coords(P,c,g):
    return (g-c)@Rotation.from_rotvec(P[3:]).as_matrix().T+c+P[:3]
def hrf(kind,dt):
    t=np.arange(0,32,dt)
    if kind=="gamma": h=stats.gamma.pdf(t,(6/3)**2,scale=3**2/6.)          # FEAT gamma: sd 3 s, mean lag 6 s
    else:
        a1,b1,a2,b2=6,1,16,1; h=stats.gamma.pdf(t,a1,scale=b1)-stats.gamma.pdf(t,a2,scale=b2)/6   # double gamma
    return h/h.sum()
def hpmat(T,cut=90.):
    s=cut/2/TR; x=np.arange(T); H=np.zeros((T,T))
    for i in range(T):
        w=np.exp(-.5*((x-i)/s)**2); X=np.c_[np.ones(T),x-i]; A=np.linalg.solve((X*w[:,None]).T@X,(X*w[:,None]).T); H[i]=A[0]
    return np.eye(T)-H
CON={"ArtVoc":(["tongue","lip","vowel","breathe"],dict(tongue=[1,0,0,-1],lip=[0,1,0,-1],vowel=[0,0,1,-1],tongue_rest=[1,0,0,0],lip_rest=[0,1,0,0],vowel_rest=[0,0,1,0],breathe_rest=[0,0,0,1])),
 "Factorial":(["overt speech","mouthing","vowel","covert speech"],dict(articulation=[1,1,-1,-1],vocalization=[1,-1,1,-1],overt_rest=[1,0,0,0],mouthing_rest=[0,1,0,0],vowelF_rest=[0,0,1,0],covert_rest=[0,0,0,1]))}
def design(ev,conds,T,kind,deriv):
    dt=.1; n=int(round(T*TR/dt)); h=hrf(kind,dt); X=[]
    for c in conds:
        b=np.zeros(n)
        for o,d in ev.loc[ev.condition==c,["onset","duration"]].values: b[int(round(o/dt)):int(round((o+d)/dt))]=1
        r=np.convolve(b,h)[:n]; k=(np.arange(T)*TR/dt+TR/2/dt).astype(int); X.append(r[k])
    X=np.array(X).T; Xd=np.gradient(X,axis=0)
    return X,(Xd if deriv else np.zeros((T,0)))
def film(Y,X,C,mask,shape,nb=(20,5)):
    """GLS with FILM's autocorrelation: Tukey taper at sqrt(T), smoothed in space, prewhitening; voxels are pooled in 100
    bins of the smoothed autocorrelation. Y: T x V"""
    T,V=Y.shape; Q,_=np.linalg.qr(X); R=Y-Q@(Q.T@Y); M=int(round(np.sqrt(T)))
    v0=(R**2).sum(0); ac=np.empty((M,V),np.float32); ac[0]=1
    for l in range(1,M): ac[l]=(R[l:]*R[:-l]).sum(0)/v0
    w=.5*(1+np.cos(np.pi*np.arange(M)/M)); ac*=w[:,None]
    sm=ni.gaussian_filter(mask.astype(np.float32),5/2.4/2.355)[mask]; vol=np.zeros(shape,np.float32)
    for l in range(1,M): vol[mask]=ac[l]; ac[l]=ni.gaussian_filter(vol,5/2.4/2.355)[mask]/sm
    b1=np.argsort(np.argsort(ac[1]))*nb[0]//V; tot=ac.sum(0); B=np.zeros(V,int)
    for b in range(nb[0]):
        i=np.flatnonzero(b1==b); B[i]=b*nb[1]+np.argsort(np.argsort(tot[i]))*nb[1]//len(i)
    cope=np.empty((len(C),V),np.float32); var=np.empty_like(cope); W=np.empty((T,V),np.float32); dof=T-np.linalg.matrix_rank(X)
    nf=2*T
    for b in range(nb[0]*nb[1]):
        i=np.flatnonzero(B==b); a=ac[:,i].mean(1); r=np.zeros(nf); r[:M]=a; r[-(M-1):]=a[1:][::-1]
        s=np.maximum(np.fft.rfft(r).real,1e-3); f=1/np.sqrt(s); f[0]=0 if False else f[0]
        # prewhitening filter as a T x T matrix
        k=np.fft.irfft(f,nf); K=toeplitz(k[:T]).astype(np.float32)
        Xw=K@X; Yw=K@Y[:,i]; XtX=np.linalg.pinv(Xw.T@Xw); be=XtX@(Xw.T@Yw); e=Yw-Xw@be; s2=(e**2).sum(0)/dof
        cope[:,i]=C@be; var[:,i]=np.einsum("ij,jk,ik->i",C,XtX,C)[:,None]*s2; W[:,i]=e/np.sqrt((e**2).sum(0)+1e-12)
    t=cope/np.sqrt(var); z=np.where(t>0,-stats.norm.ppf(np.clip(stats.t.sf(np.abs(t),dof),1e-300,1)),stats.norm.ppf(np.clip(stats.t.sf(np.abs(t),dof),1e-300,1)))
    return cope,var,z.astype(np.float32),W,dof
def resels(W,mask,dof):
    """FSL smoothest: roughness of the standardised residuals; returns resel count and FWHM (voxels)"""
    vol=np.full(mask.shape,-1,int); vol[mask]=np.arange(mask.sum()); ss=[]
    good=mask.copy()
    for ax in range(3): good&=np.roll(mask,-1,ax)
    i0=vol[good]
    for ax in range(3):
        j=np.roll(vol,-1,ax)[good]; rho=np.einsum("ij,ij->j",W[:,i0],W[:,j]).mean(); ss.append(-1/(4*np.log(rho)))
    fw=np.sqrt(8*np.log(2)*np.array(ss)); return mask.sum()/np.prod(fw),fw
def zthr(R,p=.05):
    f=lambda z:R*(4*np.log(2))**1.5*(2*np.pi)**-2*(z*z-1)*np.exp(-z*z/2)-p
    return op.brentq(f,2.5,9)
def rss(): return round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6,2)
def fieldmap(S,A_epi,shape):
    ph=nii(f"{S}/fmap/{S}_phasediff.nii.gz"); mg=nii(f"{S}/fmap/{S}_magnitude1.nii.gz")
    j=json.loads(get(f"{S}/fmap/{S}_phasediff.json")); dte=float(j["EchoTime2"])-float(j["EchoTime1"])
    p=np.squeeze(ph.get_fdata()); m=np.squeeze(mg.get_fdata()); m=m[...,0] if m.ndim==4 else m
    rng=np.ptp(p); p=(p-p.min())/rng*2*np.pi-np.pi
    bm=ni.gaussian_filter(m,1)>.15*np.percentile(m,98); lab,n=ni.label(bm); bm=lab==1+np.argmax(ni.sum(bm,lab,range(1,n+1))); bm=ni.binary_fill_holes(bm)
    u=np.asarray(unwrap_phase(np.ma.array(p,mask=~bm),rng=1).filled(0)); hz=u/(2*np.pi*dte); hz[bm]-=np.median(hz[bm])
    w=ni.gaussian_filter(bm.astype(float),1.); hz=ni.gaussian_filter(hz*bm,1.)/np.maximum(w,1e-3)*(w>.05)
    return hz,ph.affine,m,dict(range=rng,dte=dte)

# ---------- registration of the EPI
ESP=.000510012*90
def epi_reg(ref_zyx,A,hz,sign,an,starts=None):
    """rigid EPI -> raw T1w: boundary-based fit on the deposited surfaces, from seven starts (the scanner headers, the
    headers moved 8 mm up, down, forward or back, and mutual information within the brain and within the brain plus an 8 mm
    rim); the lowest boundary cost is kept"""
    ref=ref_zyx.transpose(2,1,0); n=ref.shape; g=np.indices(n).reshape(3,-1).astype(float)
    if hz is not None: g[1]+=sign*(hz.reshape(-1)*ESP); jac=1+np.gradient(sign*hz*ESP,axis=1)
    U=ni.map_coordinates(ref,g,order=1).reshape(n)
    if hz is not None: U=U*np.clip(jac,.3,3)
    bm=an["T"]>0; rim=ni.binary_dilation(bm,iterations=int(round(8/np.linalg.norm(an["A"][:3,0]))))
    if starts is None: starts=[rigid(np.array([0,y,z,0,0,0.]),np.zeros(3)) for y,z in ((0,0),(0,8),(0,-8),(8,0),(-8,0))]+[mi_reg(an["T"],an["A"],U,A,np.eye(4),6,(8.,4.),mask=k) for k in (bm,rim)]
    V=[];N=[];TH=[]
    for h in "LR":
        v,f,nn,th=an["surf"][h][:4]; k=np.flatnonzero(th>1)[::15]; V.append(apply(an["M"],v[k]));N.append(nn[k]@an["M"][:3,:3].T);TH.append(th[k])
    V=np.vstack(V);N=np.vstack(N);TH=np.concatenate(TH); d=(TH/2)[:,None]
    c=V.mean(0); Ai=np.linalg.inv(A); best=None
    def sm(M,p): return ni.map_coordinates(U,apply(Ai@M,p).T,order=1)
    def bcost(M,j=slice(None)): w=sm(M,(V-N*(d+2))[j]); o=sm(M,V[j]); D=100*(o-w)/(.5*(o+w)+1e-3); return -np.mean(np.tanh(.05*D))
    for B0 in starts:
        cost=lambda x:bcost(B0@rigid(x,c))
        x=op.minimize(cost,np.zeros(6),method="Powell",options=dict(xtol=1e-3,ftol=1e-5)).x; q=(cost(np.zeros(6)),cost(x),B0@rigid(x,c))
        if best is None or q[1]<best[1]: best=q
    return U,best[2],best[:2]

SHIFTS=(-20,-10,-5,0,5,10)
def fit_r2(Y,ev,conds,H,shift):
    """99th percentile over voxels of the variance explained by the four conditions with the onsets moved by shift seconds:
    the check that the event times and the volumes share a clock (time 0 = the 26th volume of the file)"""
    e=ev.copy(); e["onset"]=e.onset+shift; T=len(Y); n=int(round(T*TR)); e=e[(e.onset>=0)&(e.onset+e.duration<=n)]; X,_=design(e,conds,T,"gamma",False); X=H@(X-X.mean(0)); X=X-X.mean(0); y=Y[:,::7]; Q,_=np.linalg.qr(X); return float(np.percentile(((Q.T@y)**2).sum(0)/np.maximum((y**2).sum(0),1e-9),99))
def fit_diff(Y,ev,conds,H,shift):
    """the same check on the differences between conditions: 99th percentile of the variance explained by the four conditions
    beyond one regressor for all blocks. Breathing and its slow vascular response repeat with every block and cannot drive it"""
    e=ev.copy(); e["onset"]=e.onset+shift; T=len(Y); n=int(round(T*TR)); e=e[(e.onset>=0)&(e.onset+e.duration<=n)]; X,_=design(e,conds,T,"gamma",False); X=H@(X-X.mean(0)); X=X-X.mean(0); y=Y[:,::7]; a=X.sum(1,keepdims=True); a/=np.linalg.norm(a); y=y-a@(a.T@y); D=X[:,:3]-a@(a.T@X[:,:3]); Q,_=np.linalg.qr(D); return float(np.percentile(((Q.T@y)**2).sum(0)/np.maximum((y**2).sum(0),1e-9),99))
def process_run(s,task,an,mnig,use_fmap=True,kinds=("gamma","dgamma"),verbose=False):
    t0=time.time(); lap=lambda x:verbose and print(x,round(time.time()-t0,1),rss(),flush=True)
    S=f"sub-{s:02d}"; ev=pd.read_csv(io.BytesIO(get(f"{S}/func/{S}_task-{task}_events.tsv")),sep="\t")
    D,A,h=stream(f"{S}/func/{S}_task-{task}_bold.nii.gz"); T=len(D); lap("load")
    P,c=moco(D); lap("moco"); ref=D[T//2].copy()
    fm=use_fmap and not (s==11 and task=="Factorial")
    if fm:
        hz,Af,mg,info=fieldmap(S,A,D.shape)
        if not np.allclose(Af,A,atol=.01):      # EPI and fieldmap grids differ: resample by scanner coordinates
            g=np.indices(hz.shape).reshape(3,-1).T; hz=samp(hz,Af,apply(A,g)).reshape(hz.shape)
    else: hz=None
    U,B,q=epi_reg(ref,A,hz,-1,an); lap("reg")
    # brain mask in the undistorted EPI grid
    n=U.shape; gi=np.indices(n).reshape(3,-1).T.astype(float); Bi=np.linalg.inv(B)
    br=samp((an["T"]>0).astype(np.float32),an["A"],apply(Bi,apply(A,gi)),order=1).reshape(n)>.5
    mask=(U>.1*np.percentile(U,98))&br; mz=mask.transpose(2,1,0)   # z,y,x order for the time series
    gz=np.argwhere(ni.binary_dilation(mz,iterations=2)).astype(float); src=gz.copy()
    if hz is not None:
        src[:,1]+=-ESP*hz.transpose(2,1,0)[tuple(gz.astype(int).T)]
    w=ni.gaussian_filter(mz.astype(np.float32),5/2.4/2.355); Y=np.empty((T,mz.sum()),np.float32); vol=np.zeros(mz.shape,np.float32); gt=tuple(gz.astype(int).T); rr=np.empty(T)
    base=ni.map_coordinates(ref,src.T,order=1); inm=mz[gt]
    for t in range(T):
        v=ni.map_coordinates(D[t],coords(P[t],c,src).T,order=1); rr[t]=np.sqrt(np.mean((v-base)[inm]**2))/np.median(base[inm])
        vol[gt]=v; vol*=mz; Y[t]=(ni.gaussian_filter(vol,5/2.4/2.355,truncate=3)/np.maximum(w,.05))[mz]
    del D; lap("resample+smooth")
    Y*=1e4/Y.mean(); H=hpmat(T).astype(np.float32); mean=Y.mean(0); Y=H@Y; Y-=Y.mean(0); lap("highpass")
    res0={"shift":{x:fit_r2(Y,ev,CON[task][0],H,x) for x in SHIFTS},"shift_diff":{x:fit_diff(Y,ev,CON[task][0],H,x) for x in SHIFTS},"order":None,"sign":None}
    common=tsv(f"sub-01/func/sub-01_task-{task}_events.tsv")
    if not common.equals(ev): res0["order"]=(fit_r2(Y,ev,CON[task][0],H,0),fit_r2(Y,common,CON[task][0],H,0))
    if fm and task=="ArtVoc": res0["sign"]=(float(q[1]),float(epi_reg(ref,A,hz,+1,an,[B])[2][1]))
    q1,q3=np.percentile(rr,[25,75]); out=np.flatnonzero(rr>q3+1.5*(q3-q1)); O=np.zeros((T,len(out))); O[out,range(len(out))]=1
    conds,cons=CON[task]; res={**res0,"P":P,"outliers":out,"refrms":rr,"bbr":q[:2],"A":A,"B":B,"nmask":int(mask.sum()),"dur":T*TR,"fmap":fm}
    mp=mnig; tp=pts(mp,an["fwd"],[False,False]); fc=apply(np.linalg.inv(A)@B,tp)[:,::-1]
    sp={h:apply(np.linalg.inv(A)@B,apply(an["M"],an["surf"][h][0]))[:,::-1] for h in "LR"}
    for kind in kinds:
        X,Xd=design(ev,conds,T,kind,kind=="gamma"); C=np.zeros((len(cons),X.shape[1]+Xd.shape[1]+6+len(out))); 
        for i,k in enumerate(cons): C[i,:4]=cons[k]
        X=np.c_[X,Xd]; X=H@(X-X.mean(0)); mo=H@(P-P.mean(0)); mo/=mo.std(0); XX=np.c_[X,mo,H@O]; XX=XX-XX.mean(0)
        cope,var,z,W,dof=film(Y,XX.astype(np.float64),C,mz,mz.shape); R,fw=resels(W,mz,dof); lap("glm "+kind)
        o={"cons":list(cons),"R":R,"fwhm":fw*2.4,"thr":zthr(R),"dof":dof}
        V=np.zeros(mz.shape,np.float32); m1=ni.map_coordinates(mz.astype(np.float32),fc.T,order=1); o["mni_ok"]=m1>.5; cc=np.zeros((2,len(cons),len(mp)),np.float32)
        for i in range(len(cons)):
            for k,a in enumerate((cope,var)): V[mz]=a[i]; cc[k,i]=ni.map_coordinates(V,fc.T,order=1)/np.maximum(m1,.5)
        o["mni"]=cc; o["z"]=z; res[kind]=o
    # for the figure that shows the registration: the unwarped axial EPI slice nearest the left dorsal larynx, and the vertices in it
    k=int(round(float(sp["L"][np.argmin(np.linalg.norm(an["surf"]["L"][4]-np.array([-42,-16,38]),axis=1)),0]))); res["slice"]=(U[:,:,k].astype(np.float32),np.vstack([q[np.abs(q[:,0]-k)<.4][:,[2,1]] for q in sp.values()]).astype(np.float32))
    res["mask"]=mz; res["surf"]=sp; lap("out"); return res

# ---------- all subjects
_G={}
def template():
    """MNI152NLin6Asym (FSL's MNI152) at 2 mm from TemplateFlow, by S3 object version"""
    m=urlnii(TF+"tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_T1w.nii.gz?versionId=wP4Tq34fGSO9geHNnPvjHqyakULe6puk")
    b=urlnii(TF+"tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_desc-brain_mask.nii.gz?versionId=EMMiAUjWVfcEJPWZlRP_AUwXIzFEI0NL")
    return m,b
def _init(m,b,fl): _G.update(m=m,b=b); _F.update(fl)
def _anat(s):
    o=anat(s,_G["m"],_G["b"]); b=_G["b"].get_fdata()>0; k=int(round(apply(np.linalg.inv(_G["b"].affine),np.array([[0,0,36.]]))[0,2])); o["slice"]=o["warped"][:,:,k].astype(np.float32); o["corr"]=float(np.corrcoef(o["warped"][b],_G["m"].get_fdata()[b])[0,1])
    for h in "LR": o["surf"][h]=tuple(np.asarray(x,np.int32 if i==1 else np.float32) for i,x in enumerate(o["surf"][h]+(pts(apply(o["M"],o["surf"][h][0]),o["inv"],[True,False]),)))   # + MNI coordinates
    del o["warped"]; return s,o
def _run(a):
    s,task,an,g=a; return s,task,process_run(s,task,an,g)
def mni_grid(b): return apply(b.affine,np.argwhere(b.get_fdata()>0))
def pool_all(subs,m,b,anatomy=None,workers=4,log=print):
    """anatomy of every subject, then every run; in four processes, whose peak memory the notebook prints. Volumes are dropped once used."""
    from concurrent.futures import ProcessPoolExecutor,as_completed
    import multiprocessing as mp
    t0=time.time(); files(); AN=dict(anatomy or {}); R={}
    with ProcessPoolExecutor(workers,mp_context=mp.get_context("spawn"),initializer=_init,initargs=(m,b,dict(_F))) as ex:
        for f in as_completed([ex.submit(_anat,s) for s in subs if s not in AN]): s,o=f.result(); AN[s]=o
        log(f"anatomy of {len(AN)} subjects: {time.time()-t0:.0f} s"); g=mni_grid(b)
        jobs=[ex.submit(_run,(s,t,AN[s],g)) for t in ("Factorial","ArtVoc") for s in subs]
        for f in as_completed(jobs): s,t,r=f.result(); R[s,t]=r
    log(f"{len(R)} runs: {time.time()-t0:.0f} s")
    for o in AN.values(): o.pop("T",None)
    return AN,R

# ---------- group level
def flame1(c,v,n=28):
    """FLAME stage 1 for a one-sample group mean: known first-level variances v, REML between-subject variance by
    bisection on the REML score, then t (N - 1 df) to z. c, v: subjects x voxels; NaN = no data"""
    c=c.astype(float); v=v.astype(float); lo=np.zeros(c.shape[1]); hi=np.nanvar(c,axis=0,ddof=1)*4+1e-12
    def score(s):
        w=1/(v+s); sw=np.nansum(w,0); m=np.nansum(w*c,0)/sw
        return np.nansum(w**2*(c-m)**2,0)-sw+np.nansum(w**2,0)/sw
    neg=score(lo)<=0
    for _ in range(n):
        mid=(lo+hi)/2; up=score(mid)>0; lo=np.where(up,mid,lo); hi=np.where(up,hi,mid)
    s=np.where(neg,0,(lo+hi)/2); w=1/(v+s); sw=np.nansum(w,0); m=np.nansum(w*c,0)/sw; t=m*np.sqrt(sw); df=np.isfinite(c).sum(0)-1
    return np.sign(t)*stats.norm.isf(np.clip(stats.t.sf(np.abs(t),np.maximum(df,1)),1e-300,1))
def group_z(R,task,con,kind,b,subs):
    """group z map in MNI space; voxels seen by every subject only, as FEAT's group mask"""
    C=[];V=[];ok=None
    for s in subs:
        o=R[s,task][kind]; i=o["cons"].index(con); C.append(o["mni"][0,i]); V.append(np.maximum(o["mni"][1,i],1e-9)); ok=o["mni_ok"] if ok is None else ok&o["mni_ok"]
    z=np.zeros(ok.shape); z[ok]=flame1(np.array(C)[:,ok],np.array(V)[:,ok]); out=np.zeros(b.shape,np.float32); out[b.get_fdata()>0]=z; return out

# ---------- atlases (TemplateFlow S3 object versions; the paper names the Destrieux atlas, its supplement Diedrichsen's)
_V={"D_L":("tpl-fsaverage/tpl-fsaverage_hemi-L_den-164k_atlas-Destrieux2009_dseg.label.gii","EtkuI3BUzlhTtYD7QgvLEEU66BSAUexm"),
"D_R":("tpl-fsaverage/tpl-fsaverage_hemi-R_den-164k_atlas-Destrieux2009_dseg.label.gii","f2Rmjuc0nu3B4bJ7Wxt3CnN3fIIoZyc."),
"S_L":("tpl-fsaverage/tpl-fsaverage_hemi-L_den-164k_sphere.surf.gii","APT8aMAh3nmOTzMeJ4QQ0Bl.satypN1T"),
"S_R":("tpl-fsaverage/tpl-fsaverage_hemi-R_den-164k_sphere.surf.gii","mStmFVtpfm95nMOmRftl6qbvTt3.fJpE"),
"A32_L":("tpl-fsLR/tpl-fsLR_hemi-L_space-fsaverage_den-32k_sphere.surf.gii","8LCuYQDd_iQnDsZpF8jGsXYCuE7ghx3w"),
"A32_R":("tpl-fsLR/tpl-fsLR_hemi-R_space-fsaverage_den-32k_sphere.surf.gii","_xtUSuY.y8S9Bbg0Ychv6PuzH7vp1cKa"),
"A164_L":("tpl-fsLR/tpl-fsLR_hemi-L_space-fsaverage_den-164k_sphere.surf.gii","HDEsUyt33R.dLfQqnX5VNkT9mS1KwaWT"),
"A164_R":("tpl-fsLR/tpl-fsLR_hemi-R_space-fsaverage_den-164k_sphere.surf.gii","86nOmcX46ijlxRn_jAcLsnCGXvtO8Msn"),
"M_L":("tpl-fsLR/tpl-fsLR_hemi-L_den-32k_midthickness.surf.gii","p5uDCQgUJXFsg5lyt8ulQfpft7VihCnJ"),
"M_R":("tpl-fsLR/tpl-fsLR_hemi-R_den-32k_midthickness.surf.gii","hGOYszQMYmetmlZsLBGP8Bs3CD_C0M81"),
"HO":("tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-HOCPA_seg-th25_res-2_dseg.nii.gz","rE._xjL52PinMSTKxXX7liHOcHeyKjdO"),
"CB":("tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_atlas-Diedrichsen2009_res-1_dseg.nii.gz","y1z3OQ4PBXliGrFKwidg4aC8JKX0F0gd")}
def tf(k): u,v=_V[k]; return geturl(f"{TF}{u}?versionId={v}")
def tfg(k): return nib.gifti.GiftiImage.from_bytes(tf(k))
def tfn(k): return nib.as_closest_canonical(nib.Nifti1Image.from_bytes(gzip.decompress(tf(k))))
STRIP=("G-precentral","G-postcentral","S-central","G-and-S-subcentral")   # claims file O2 (a)
def atlas(b):
    """Destrieux labels on the 32k fs_LR mesh (nearest vertex on the fsaverage-registered sphere) and, for the group maps, in
    MNI space: each voxel takes the label of the nearest vertex of the average midthickness surface within 6 mm (a standard
    choice; the volumetric atlas file of the usual host was not served)"""
    At={}; g=mni_grid(b); lab=np.full(len(g),"",object); best=np.full(len(g),6.)
    for h in "LR":
        d=tfg("D_"+h); nm={k:v.replace("_","-").strip() if v else "" for k,v in d.labeltable.get_labels_as_dict().items()}; x=d.darrays[0].data
        names=np.array([nm.get(int(i),"") for i in x],object); fs=cKDTree(tfg("S_"+h).darrays[0].data)
        l32=names[fs.query(tfg("A32_"+h).darrays[0].data)[1]]; s164=tfg("A164_"+h).darrays[0].data; l164=names[fs.query(s164)[1]]
        m=tfg("M_"+h); v=m.darrays[0].data.astype(float); f=m.darrays[1].data; a=cKDTree(tfg("A32_"+h).darrays[0].data).query(s164)[1]
        At[h]=dict(lab=l32,lab164=l164,v=v,f=f,to32=cKDTree(s164).query(tfg("A32_"+h).darrays[0].data)[1])
        dist,i=cKDTree(v).query(g,distance_upper_bound=6.); k=(dist<best)&((g[:,0]<0)==(h=="L")); lab[k]=l32[i[k]]; best[k]=dist[k]
    At["mni"]=lab; At["g"]=g; return At
def region(At,labels,hemi=None,zmin=-99,zmax=99):
    """boolean over MNI brain-mask voxels"""
    g=At["g"]; k=np.isin(At["mni"],labels)&(g[:,2]>=zmin)&(g[:,2]<=zmax); return k if hemi is None else k&((g[:,0]<0)==(hemi=="L"))
def clusters(x,thr=3.5): return ni.label(x>thr,np.ones((3,3,3)))[0]      # 26-neighbour, FSL cluster's default
def local_maxima(x): return (x==ni.maximum_filter(x,size=3))&(x>0)
def peak(x,b,k):
    """highest voxel of map x within region k (O2 a): (MNI mm, value)"""
    v=x[b.get_fdata()>0]; i=np.flatnonzero(k); j=i[np.argmax(v[i])]; return mni_grid(b)[j],float(v[j])
def nearest_max(x,b,xyz):
    """local maximum nearest a printed coordinate (O2 b)"""
    m=b.get_fdata()>0; k=np.flatnonzero(local_maxima(x)[m]); g=mni_grid(b)[k]; j=np.argmin(np.linalg.norm(g-xyz,axis=1)); return g[j],float(x[m][k[j]])
def cl_at(cl,b,p): return int(cl[tuple(np.round(apply(np.linalg.inv(b.affine),np.atleast_2d(p))[0]).astype(int))])

# ---------- statistics (mpm_stats.r: lmerTest with a random intercept per subject, Type III anova, emmeans with Tukey)
def _sum(x,lev):
    m=np.zeros((len(x),len(lev)-1)); x=np.asarray(x)
    for i,l in enumerate(lev[:-1]): m[x==l,i]=1
    m[x==lev[-1]]=-1; return m
class LMM:
    """REML random-intercept model with Satterthwaite degrees of freedom, as lmerTest's default"""
    def __init__(s,d,y,facs,group):
        from itertools import combinations
        s.lev={f:sorted(d[f].unique()) for f in facs}; B={f:_sum(d[f],s.lev[f]) for f in facs}; X=[np.ones((len(d),1))]; s.term={}; p=1
        for k in range(1,len(facs)+1):
            for c in combinations(facs,k):
                m=B[c[0]]
                for f in c[1:]: m=(m[:,:,None]*B[f][:,None,:]).reshape(len(d),-1)
                X.append(m); s.term[":".join(c)]=np.arange(p,p+m.shape[1]); p+=m.shape[1]
        s.X=np.hstack(X); s.y=d[y].values.astype(float); s.n,s.p=s.X.shape; g=pd.factorize(d[group])[0]; s.G=[np.flatnonzero(g==i) for i in range(g.max()+1)]
        r=s.y-s.X@np.linalg.lstsq(s.X,s.y,rcond=None)[0]; v=r@r/(s.n-s.p)
        o=min((op.minimize(lambda t:s.dev(np.exp(t)),np.log([v,v*k]),method="Nelder-Mead",options=dict(xatol=1e-6,fatol=1e-8,maxiter=2000)) for k in(.3,.01)),key=lambda o:o.fun)
        s.th=np.exp(o.x); s.singular=s.th[1]<1e-5*s.th[0]
        if s.singular: s.th=np.array([v,0.])
        s.C=s.cov(s.th); s.b=s.C@s._xy; s.A=np.linalg.inv(s.hess()/2) if not s.singular else None
    def cov(s,t):
        a=np.zeros((s.p,s.p)); b=np.zeros(s.p); s._ld=0; s._yy=0
        for i in s.G:
            n=len(i); k=t[1]/(t[0]+n*t[1]); X=s.X[i]; y=s.y[i]; sx=X.sum(0); sy=y.sum(); a+=(X.T@X-k*np.outer(sx,sx))/t[0]; b+=(X.T@y-k*sx*sy)/t[0]; s._yy+=(y@y-k*sy*sy)/t[0]; s._ld+=(n-1)*np.log(t[0])+np.log(t[0]+n*t[1])
        s._xy=b; s._a=a; return np.linalg.inv(a)
    def dev(s,t): C=s.cov(t); return s._ld+np.linalg.slogdet(s._a)[1]+s._yy-s._xy@C@s._xy
    def hess(s):
        h=s.th*1e-3; H=np.zeros((2,2)); f=s.dev
        for i in range(2):
            for j in range(2):
                e=np.zeros(2); e[i]=h[i]; g=np.zeros(2); g[j]=h[j]; H[i,j]=(f(s.th+e+g)-f(s.th+e-g)-f(s.th-e+g)+f(s.th-e-g))/(4*h[i]*h[j])
        s.cov(s.th); return H
    def df(s,l):
        if s.singular: return float(s.n-s.p)
        h=s.th*1e-3; g=[]
        for i in range(2): e=np.zeros(2); e[i]=h[i]; g.append((l@s.cov(s.th+e)@l-l@s.cov(s.th-e)@l)/(2*h[i]))
        g=np.array(g); return float(2*(l@s.C@l)**2/(g@s.A@g))
    def anova(s):
        out=[]
        for t,i in s.term.items():
            b=s.b[i]; V=s.C[np.ix_(i,i)]; F=b@np.linalg.solve(V,b)/len(i); w,P=np.linalg.eigh(V); nu=[]
            for k in range(len(i)): l=np.zeros(s.p); l[i]=P[:,k]; nu.append(s.df(l))
            nu=np.array(nu); q=len(i); E=(nu[nu>2]/(nu[nu>2]-2)).sum(); d=nu[0] if q==1 else 2*E/(E-q)
            out.append((t,q,round(d,1),F,stats.f.sf(F,q,d)))
        return pd.DataFrame(out,columns=["term","df","den df","F","p"]).set_index("term")
    def L(s,**at):
        """estimated marginal mean as a row vector over the coefficients, averaged equally over factors not given"""
        l=np.zeros(s.p); l[0]=1; e={f:_sum([v],s.lev[f])[0] for f,v in at.items()}
        for t,i in s.term.items():
            fs=t.split(":")
            if all(f in e for f in fs):
                m=e[fs[0]]
                for f in fs[1:]: m=np.outer(m,e[f]).ravel()
                l[i]=m
        return l
    def pairs(s,f):
        k=s.lev[f]; o=[]
        for i in range(len(k)):
            for j in range(i+1,len(k)):
                l=s.L(**{f:k[i]})-s.L(**{f:k[j]}); d=l@s.b; se=np.sqrt(l@s.C@l); nu=s.df(l); t=d/se; o.append((k[i],k[j],d,se,nu,t,float(stats.studentized_range.sf(abs(t)*2**.5,len(k),nu)) if len(k)>2 else float(2*stats.t.sf(abs(t),nu))))
        return pd.DataFrame(o,columns=["a","b","a - b","SE","df","t","p (Tukey)"])
    def emm(s,**at): return float(s.L(**at)@s.b)

# ---------- individual maxima and surface distances
import scipy.sparse as sp
from scipy.sparse.csgraph import dijkstra,connected_components
def edges(f): return np.unique(np.sort(np.vstack([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]),1),axis=0)
def graph(v,f):
    """mesh graph for geodesic distances: edges plus the unfolded diagonal across each pair of triangles (the scheme of
    wb_command -surface-geodesic-distance)"""
    e=edges(f); d=np.linalg.norm(v[e[:,0]]-v[e[:,1]],axis=1); T=np.vstack([f[:,[0,1,2]],f[:,[1,2,0]],f[:,[2,0,1]]]); k=np.sort(T[:,:2],1); o=np.lexsort((k[:,1],k[:,0])); k=k[o]; T=T[o]
    s=np.flatnonzero((k[1:]==k[:-1]).all(1)); a,b=v[k[s,0]],v[k[s,1]]; p,q=T[s,2],T[s+1,2]; u=b-a; n=np.maximum(np.linalg.norm(u,axis=1),1e-9); u=u/n[:,None]
    def fl(w): x=((w-a)*u).sum(1); return x,np.linalg.norm(w-a-x[:,None]*u,axis=1)
    x1,y1=fl(v[p]); x2,y2=fl(v[q]); c=x1+(x2-x1)*y1/np.maximum(y1+y2,1e-9); ok=(c>=0)&(c<=n); i=np.r_[e[:,0],p[ok]]; j=np.r_[e[:,1],q[ok]]; w=np.r_[d,np.hypot(x2-x1,y1+y2)[ok]]
    return sp.csr_matrix((np.maximum(w,1e-6),(i,j)),(len(v),len(v)))
def geo(gr,src,limit=np.inf): return dijkstra(gr,directed=False,indices=src,limit=limit)
def comps(f,k):
    """connected component of each vertex of mask k (-1 outside); joined when they share an edge"""
    e=edges(f); e=e[k[e].all(1)]; return np.where(k,connected_components(sp.coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),(len(k),)*2),directed=False)[1],-1)
def zvol(r,kind,con):
    o=r[kind]; V=np.full(r["mask"].shape,np.nan,np.float32); V[r["mask"]]=o["z"][o["cons"].index(con)]; return V
def zsurf(r,kind,con,h):
    """z map at the native midthickness vertices (trilinear)"""
    V=np.nan_to_num(zvol(r,kind,con)); return ni.map_coordinates(V,r["surf"][h].T,order=1)
def ribbon_vox(r,an,h,k):
    """voxels (z,y,x) of the run's grid that hold the cortical ribbon under vertices k: midthickness +- half the thickness"""
    v,f,n,th,_=an["surf"][h]; M=np.linalg.inv(r["A"])@r["B"]@an["M"]; q=[apply(M,v[k]+n[k]*(th[k]*x)[:,None]) for x in(-.5,-.25,0,.25,.5)]
    return np.unique(np.round(np.vstack(q)[:,::-1]).astype(int),axis=0)
def vox2surf(r,an,i):  # voxel centres in the surface (AC-PC) space
    return apply(np.linalg.inv(np.linalg.inv(r["A"])@r["B"]@an["M"]),np.asarray(i,float)[:,::-1])
def maxima(s,an,r1,r2,kind,dorsal,cs=None,sphere=8.4):
    """individual maxima as the Methods and func_ROIs.sh define them: highest voxel of the z image in each ROI.
    r1 = Factorial, r2 = ArtVoc. ROIs: central sulcus (the authors' own sulcal labels cs_1 to cs_5, or labels passed in cs);
    dorsal larynx = that sulcus inside the deposited dorsal mask (MNI z 30 to 50); ventral larynx = the deposited hand-drawn ROI"""
    S=f"sub-{s:02d}"; out={}
    for h in "LR":
        v,f,n,th,mn=an["surf"][h]; lab=gii(f"derivatives/{S}/anat/{S}_sulci_{h}.label.gii").darrays[0].data; c=(lab>=1)&(lab<=5) if cs is None else cs[h]
        dm=dorsal[h]; dor=c&(samp(np.asarray(dm.dataobj).astype(np.float32),dm.affine,mn,order=0)>0); ven=gii(f"derivatives/{S}/anat/{S}_ventral_ROI_{h}.func.gii").darrays[0].data>0; tree=cKDTree(v)
        def mx(r,con,roi,avoid=None):
            i=ribbon_vox(r,an,h,roi); i=i[((i>=0)&(i<np.array(r["mask"].shape))).all(1)]; p=vox2surf(r,an,i); z=zvol(r,kind,con)[tuple(i.T)]
            if avoid is not None: z=np.where(np.linalg.norm(p-avoid,axis=1)<=sphere,np.nan,z)
            j=np.nanargmax(z); return dict(z=float(z[j]),xyz=p[j],vert=int(tree.query(p[j])[1]),n=int(np.isfinite(z).sum()),thr=r[kind]["thr"])
        o={"tongue":mx(r2,"tongue",c),"lip":mx(r2,"lip",c)}; t=o["tongue"]["xyz"]
        o["dorsal_larynx"]=mx(r1,"vocalization",dor,t); o["ventral_larynx"]=mx(r1,"vocalization",ven,t)
        o["vowel_dorsal"]=mx(r2,"vowel",dor); o["vowel_ventral"]=mx(r2,"vowel",ven); o["articulation"]=mx(r1,"articulation",c)
        for k,q in o.items(): q["mni"]=mn[q["vert"]]; out[h,k]=q
    return out
def to_native(An,mn,h,what="lab"):
    """atlas labels on a native surface: label of the nearest vertex of the average midthickness surface in MNI space"""
    return An[h][what][cKDTree(An[h]["v"]).query(mn)[1]]

def individual(s,an,r1,r2,At,dorsal):
    """everything taken from one subject's own maps: maxima, distances between tasks, suprathreshold area, surface counts"""
    S=f"sub-{s:02d}"; rows=[]; rel=[]; ar=[]; cnt={}; GR={h:graph(np.asarray(an["surf"][h][0],float),an["surf"][h][1]) for h in "LR"}
    pk={h:{a.meta["Name"]:a.data>0 for a in gii(f"derivatives/{S}/func/{S}_peaks_{h}.func.gii").darrays} for h in "LR"}; des={h:to_native(At,an["surf"][h][4],h) for h in "LR"}
    for kind in ("gamma","dgamma"):
        for roi,kw in (("authors' sulcal labels",{}),("Destrieux",dict(cs={h:des[h]=="S-central" for h in "LR"})),("sphere 7 mm radius",dict(sphere=7.))):
            mx=maxima(s,an,r1,r2,kind,dorsal,**kw)
            for (h,k),q in mx.items():
                d=dict(s=s,hrf=kind,sulcus=roi,h=h,roi=k,z=q["z"],thr=q["thr"],dist=np.nan,z_dep=np.nan)
                if k in pk[h] and not kw:
                    p=pk[h][k]; d["dist"]=np.linalg.norm(q["xyz"]-an["surf"][h][0][p].mean(0)); c=k if k in("tongue","lip") else "vocalization"; d["z_dep"]=float(zsurf(r1 if c=="vocalization" else r2,kind,c,h)[p].max())
                rows.append(d)
            for h in "LR":
                for a,b_,n in (("dorsal_larynx","vowel_dorsal","dorsal larynx"),("ventral_larynx","vowel_ventral","ventral larynx"),("articulation","tongue","tongue")):
                    g=geo(GR[h],mx[h,a]["vert"]); p2=geo(GR[h],mx[h,b_]["vert"],limit=3.)<3.; rel.append(dict(s=s,hrf=kind,sulcus=roi,h=h,roi=n,d=float(g[p2].mean())))
                    if not kw and n!="tongue": rel.append(dict(s=s,hrf=kind,sulcus="deposited task 1 maximum",h=h,roi=n,d=float(geo(GR[h],int(np.flatnonzero(pk[h][a])[0]))[p2].mean())))
        for h in "LR":
            v,f=np.asarray(an["surf"][h][0],float),an["surf"][h][1]; a=np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1)/6; va=np.bincount(f.ravel(),np.repeat(a,3),len(v)); st=np.isin(des[h],STRIP)
            for c in ("vocalization","articulation"): ar.append(dict(s=s,hrf=kind,h=h,contrast=c,mm2=float(va[st&(zsurf(r1,kind,c,h)>r1[kind]["thr"])].sum())))
            i=cKDTree(an["surf"][h][4]).query(At[h]["v"])[1]
            for r in (r1,r2):
                for c in r[kind]["cons"]: cnt[h,kind,c]=zsurf(r,kind,c,h)[i]>(1.96 if c=="breathe_rest" else r[kind]["thr"])
    return rows,rel,ar,cnt
def _ind(a): return individual(*a)
def pool_individual(AN,R,At,workers=4):
    """returns three tables and the count maps on the 32k fs_LR mesh (native vertex nearest in MNI space; the registration
    spheres are not in the dataset)"""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    dm={h:nii(f"derivatives/group/anat/dorsal_mask_{h}.nii.gz") for h in "LR"}; b=nib.Nifti1Image(np.zeros((2,2,2),np.uint8),np.eye(4))
    with ProcessPoolExecutor(workers,mp_context=mp.get_context("spawn"),initializer=_init,initargs=(b,b,dict(_F))) as ex: O=list(ex.map(_ind,[(s,AN[s],R[s,"Factorial"],R[s,"ArtVoc"],At,dm) for s in sorted(AN)]))
    return [pd.DataFrame([r for o in O for r in o[i]]) for i in range(3)]+[{k:sum(o[3][k].astype(int) for o in O) for k in O[0][3]}]

# ---------- breathing, microstructure, area labels
import pickle
import pandas.compat.pickle_compat as _pc
class _Safe(_pc.Unpickler):
    """a pickle can run code: only pandas and numpy classes are allowed"""
    def find_class(self,m,n):
        if not (m.startswith("pandas.") or m.startswith("numpy") or (m=="builtins" and n=="slice")): raise ValueError(f"{m}.{n}")
        return super().find_class(m,n)
def breathing_pickle(s): return _Safe(io.BytesIO(get(f"derivatives/sub-{s:02d}/beh/sub-{s:02d}_breathing-traces.pkl"))).load()
def biopac(s):
    """belt trace of both tasks cut in 30 s segments from block onset and demeaned, as beh_breathing.py: 50 Hz low-pass (order
    6), first 25 volumes dropped. The task is the last train of 625 (ArtVoc) or 775 (Factorial) scanner pulses. 500 Hz to 50 Hz."""
    from scipy.io import loadmat
    from scipy import signal
    S=f"sub-{s:02d}"; m=loadmat(io.BytesIO(get(f"{S}/beh/{S}_biopac.mat"))); d=m["data"]; b,a=signal.butter(6,50/250); y=signal.lfilter(b,a,d[:,1]); on=np.flatnonzero(np.diff((d[:,2]>2.5).astype(int))==1)+1; tr=np.split(on,np.flatnonzero(np.diff(on)>1000)+1); out=dict(s=s,trains=[len(x) for x in tr],tr=float(np.median(np.diff(on))/500))
    for t,n in (("ArtVoc",625),("Factorial",775)):
        ev=tsv(f"{S}/func/{S}_task-{t}_events.tsv"); ev=ev[ev.condition!="rest"]; st=[x for x in tr if len(x)==n][-1][0]+int(NDISC*TR*500); G=[]
        for o in ev.onset: q=y[int(st+o*500):int(st+o*500)+15000]; q=np.r_[q,np.full(15000-len(q),np.nan)]; G.append(q-np.nanmean(q))
        out[t]=(ev.condition.tolist(),np.array(G,np.float32)[:,::10])
    return out
SIGMAS=(1.6,1.8,2.0,2.2,2.4,2.6)
def patches(s):
    """mean of each deposited native surface map within the deposited patch of each activation maximum (Methods, Cortical
    Surface Features), and the value at the patch's central vertex (claims file O6). g<sigma> is a variant that is not in the
    paper: the mean weighted by a Gaussian of geodesic distance (sigma in mm) and by vertex area around that vertex, which
    is what reading a map through a smoothed maximum gives (the code reads files named _max_s.txt, whose making it lacks)"""
    S=f"sub-{s:02d}"; o=[]
    for h in "LR":
        M={m:gii(f"derivatives/{S}/anat/{S}.{h}.{m}.native.func.gii").darrays[0].data for m in("T1vsT2","MT","R1","R2")}; M["thickness"]=gii(f"derivatives/{S}/anat/{S}.{h}.thickness.native.shape.gii").darrays[0].data; v=gii(f"derivatives/{S}/anat/{S}.{h}.midthickness.native.surf.gii"); f=v.darrays[1].data; v=v.darrays[0].data.astype(float); G=graph(v,f); ar=np.linalg.norm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]),axis=1)/6; ar=np.bincount(f.ravel(),np.repeat(ar,3),len(v))
        for a in gii(f"derivatives/{S}/func/{S}_peaks_{h}.func.gii").darrays:
            k=a.data>0; c=np.argmin(np.linalg.norm(v[k]-v[k].mean(0),axis=1)); g=geo(G,int(np.flatnonzero(k)[c]),limit=14.); q=np.flatnonzero(np.isfinite(g)); W={f"g{w}":ar[q]*np.exp(-g[q]**2/2/w**2) for w in SIGMAS}
            o+=[dict(s=s,h=h,roi=a.meta["Name"],map=m,value=float(x[k].mean()),centre=float(x[k][c]),nvert=int(k.sum()),**{n:float((x[q]*w).sum()/w.sum()) for n,w in W.items()}) for m,x in M.items()]
    return o
def csv_values(n):
    """an authors' value table with its subject position: rows run over ROI and hemisphere within subject, without a subject column"""
    c=csv(n); c["roi"]=c.ROI.str.replace("\n","_"); c["map"]=c["map"].replace({"R2s_OLS":"R2"}); R=["dorsal_larynx","lip","tongue","ventral_larynx","precentral"]; o={(r,h):i for i,(r,h) in enumerate((r,h) for r in R for h in "LR")}; pos=[]
    for m,q in c.groupby("map",sort=False):
        k,last=-1,99
        for r,h in zip(q.roi,q.hemi): k+=o[r,h]<=last; last=o[r,h]; pos.append(k)
    return c.assign(pos=pos).rename(columns={"hemi":"h"})[["pos","map","roi","h","value"]]
BA_URL="https://github.com/mne-tools/mne-data/releases/download/fsaverage-1.1/fsaverage-root.zip"
def areas(h):
    """FreeSurfer's probabilistic areas 3a, 3b, 4a, 4p on the 164k fs_LR mesh: each vertex takes the most probable area"""
    import fsspec,zipfile
    Q=[]; fs=cKDTree(tfg("S_"+h).darrays[0].data).query(tfg("A164_"+h).darrays[0].data)[1]
    with fsspec.open(BA_URL,block_size=2**20) as f:
        z=zipfile.ZipFile(f)
        for a in ("3a","3b","4a","4p"):
            q=np.array([l.split() for l in z.read(f"fsaverage/label/{h.lower()}h.BA{a}.label").decode().split("\n")[2:] if l.strip()],float); p=np.zeros(163842); p[q[:,0].astype(int)]=q[:,4]; Q.append(p[fs])
    Q=np.array(Q); return np.where(Q.max(0)>0,Q.argmax(0),-1)
MAPS={"T1w/T2w":"derivatives/group/anat/group_T1vsT2_avg_{}.164k_fs_LR.func.gii","MT":"derivatives/group/mpm/group_MT_avg_{}.164k_fs_LR.func.gii","R1":"derivatives/group/mpm/group_R1_avg_{}.164k_fs_LR.func.gii","R2*":"derivatives/group/mpm/group_R2_avg_{}.164k_fs_LR.func.gii","thickness":"derivatives/group/anat/group_thickness_avg_{}.164k_fs_LR.func.gii"}
