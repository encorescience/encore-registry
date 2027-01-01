"""Group statistics for ds003764: factorial models over participants x levels, cluster correction, and the region rule.

- Cluster FWER 0.05 by random-field theory as SPM12 computes it (spm_P_RF, spm_est_smoothness; Friston et al. 1994,
  Worsley et al. 1996). Methods: "cluster-level FWER ... as implemented in the SPM package".
- Factorial(subject=True) has a subject factor, so every effect is tested against the within-participant error with
  (n-2)(K-1) degrees of freedom. This is what the degrees of freedom in the headers of the deposited maps show
  (290 for six blocks, 232 for five windows; O6a). subject=False has group and block cells only (O6b).
- Both error models test the group effect on the same error as the block effect, which is not an error between
  participants. OneSample with g is the two-sample t-test on participants' means.
- permuted: the largest cluster of each effect when group labels are permuted or participants' changes over blocks
  change sign. It gives the extent for cluster FWER 0.05 without the random-field formula, and keeps the variation
  between participants. A check of the correction, not the paper's method.
- The region rule (claims file, header) uses AAL2. The names map to AAL2 regions as REG lists. IFG is the opercular,
  triangular and orbital parts (IFG_Orb_2), MFG is Frontal_Mid_2, medial SFG/ACC is Frontal_Sup_Medial and
  Cingulate_Ant, dmPFC is Frontal_Sup_Medial. A Table 1 cluster is the AAL2 region that holds, or is nearest to, its peak.
- The 54+ mask fills a participant without data with the mean of their group, and its rows keep the full degrees of freedom,
  which understates the variance a little. The mask "54+ counted" is the same voxels with only the participants who have
  data counted, in the means, the degrees of freedom and the standard errors, voxel by voxel (seen, Fit.count)."""
import math
import numpy as np
from scipy import ndimage as ndi, stats
from scipy.special import gammaln
from imaging import GA, GSH, GX3, ap

G18 = ndi.generate_binary_structure(3, 2)
def ec(kind, z, df):
    """Euler characteristic densities (resels) of a t or F field, dimensions 0 to 3 (Worsley et al., 1996)."""
    a = 4*math.log(2); g = lambda x: math.exp(gammaln(x))
    if kind == "T":
        v = df; q = (1+z*z/v)**((1-v)/2)
        return np.array([stats.t.sf(z, v), a**.5/(2*math.pi)*q, a/(2*math.pi)**1.5*g((v+1)/2)/(math.sqrt(v/2)*g(v/2))*z*q, a**1.5/(2*math.pi)**2*((v-1)*z*z/v-1)*q])
    k, v = df; b = gammaln(v/2)+gammaln(k/2); r = k*z/v; h = (1+r)**(-(v+k-2)/2); G = lambda x: math.exp(gammaln(x)-b)
    return np.array([stats.f.sf(z, k, v), (a/(2*math.pi))**.5*G((v+k-1)/2)*2**.5*r**((k-1)/2)*h, a/(2*math.pi)*G((v+k-2)/2)*r**((k-2)/2)*h*((v-1)*r-(k-1)),
        (a/(2*math.pi))**1.5*G((v+k-3)/2)*2**-.5*r**((k-3)/2)*h*((v-1)*(v-2)*r*r-(2*v*k-v-k-1)*r+(k-1)*(k-2))])
def resels(mask, fwhm):
    m = mask.astype(int); x, y, z = 1/np.asarray(fwhm); P = m.sum(); s = lambda *t: np.sum(np.prod([m[tuple(slice(o, m.shape[i]-1+o if any(q[i] for q in t) else None) for i, o in enumerate(c))] for c in t], 0))
    Ex, Ey, Ez = s((0,0,0),(1,0,0)), s((0,0,0),(0,1,0)), s((0,0,0),(0,0,1)); f = lambda a, b: s((0,0,0), a, b, tuple(np.add(a, b))); X, Y, Z = (1,0,0),(0,1,0),(0,0,1)
    Fxy, Fxz, Fyz = f(X, Y), f(X, Z), f(Y, Z); C = np.sum(np.prod([m[i:m.shape[0]-1+i, j:m.shape[1]-1+j, k:m.shape[2]-1+k] for i in (0,1) for j in (0,1) for k in (0,1)], 0))
    return np.array([P-(Ex+Ey+Ez)+(Fyz+Fxz+Fxy)-C, (Ex-Fxy-Fxz+C)*x+(Ey-Fxy-Fyz+C)*y+(Ez-Fxz-Fyz+C)*z, (Fxy-C)*x*y+(Fxz-C)*x*z+(Fyz-C)*y*z, C*x*y*z])
def fwhm_of(res, mask, df):
    """Smoothness in voxels from the residual images (observations x mask voxels)."""
    s = np.sqrt((res**2).sum(0)/df); L = np.zeros((3, 3)+mask.shape); v = np.zeros(mask.shape, np.float32); er = mask.copy()
    for a in range(3): er &= np.roll(mask, -1, a)
    for r in res:
        v[mask] = r/s; g = [np.diff(v, axis=a, append=0) for a in range(3)]
        for a in range(3):
            for b in range(a, 3): L[a, b] += g[a]*g[b]
    L = L[:, :, er]/df; det = L[0,0]*L[1,1]*L[2,2]+2*L[0,1]*L[1,2]*L[0,2]-L[0,0]*L[1,2]**2-L[1,1]*L[0,2]**2-L[2,2]*L[0,1]**2
    rs = np.sqrt(np.maximum(det, 0)/(4*math.log(2))**3).mean(); ax = np.sqrt(np.array([L[i, i].mean() for i in range(3)])/(4*math.log(2))); return 1/(ax*(rs/ax.prod())**(1/3))
def cluster_p(k, u, kind, df, R, fw):
    """FWE-corrected p of a cluster of k voxels above u (Friston et al., 1994; spm_P_RF)."""
    from scipy.linalg import toeplitz
    E = np.maximum(ec(kind, u, df), np.finfo(float).eps); G = math.sqrt(math.pi)/np.array([math.gamma((d+1)/2) for d in range(4)]); P = np.triu(toeplitz(E*G))[0]; EM = R/G*P; EN = P[0]*R[3]; En = EN/EM[3]
    b = (math.gamma(2.5)/En)**(2/3); return 1-np.exp(-(EM.sum())*np.exp(-b*(np.asarray(k, float)/np.prod(fw))**(2/3)))
def seen(Y, g):
    """Y with NaN for participants without data at a voxel: filled with the group's mean (so their residual is 0), and the
    number of participants with data per group and voxel, or None when nobody is missing."""
    ok = np.isfinite(Y.reshape(len(Y), -1, Y.shape[-1])).all(1)
    if ok.all(): return Y, None
    Y = Y.copy(); c = np.unique(g)
    for a in c:
        i = np.flatnonzero(g == a); w = ok[i].reshape(len(i), *[1]*(Y.ndim-2), -1); m = np.where(w, Y[i], 0).sum(0)/ok[i].sum(0); Y[i] = np.where(w, Y[i], m)
    return Y, np.stack([ok[g == a].sum(0) for a in c])
class Fit:
    """Statistic maps with their residual smoothness. mask: 3D boolean group mask."""
    def __init__(s, res, df, mask): s.ms = (res**2).sum(0)/df; s.df = df; s.mask = mask; s.fw = fwhm_of(res, mask, df); s.R = resels(mask, s.fw); s.dfv = s.seen = None
    def count(s, n, ng, per):
        """Mean square and degrees of freedom of the participants with data (n: groups x voxels, ng: all, per: df per participant)."""
        if n is not None: s.seen = n; s.dfv = (n.sum(0)-len(n))*per; s.r = (1/n).sum(0)/(1/np.asarray(ng)).sum(); s.ms = s.ms*s.df/s.dfv*s.r
    def clusters(s, stat, kind, df1, p, alpha=.05, extent=None):
        """Clusters above the voxel threshold p that survive cluster FWER alpha (or an extent in voxels)."""
        df = s.df if kind == "T" else (df1, s.df); u = stats.t.isf(p, s.df) if kind == "T" else stats.f.isf(p, df1, s.df); v = np.zeros(s.mask.shape); v[s.mask] = stat
        uv = u if s.dfv is None else volume(stats.t.isf(p, s.dfv) if kind == "T" else stats.f.isf(p, df1, s.dfv), s.mask)
        lab, n = ndi.label(v > uv, G18); out = []
        if n:
            sz = np.bincount(lab.ravel())[1:]; pc = cluster_p(sz, u, kind, df, s.R, s.fw)
            for i in np.argsort(-sz):
                if (sz[i] >= extent if extent else pc[i] < alpha): w = lab == i+1; q = np.unravel_index(np.argmax(np.where(w, v, -9)), v.shape); out.append(dict(k=int(sz[i]), p=float(pc[i]), peak=q, stat=float(v[q]), vox=w))
        return out
    def kcrit(s, kind, df1, p, alpha=.05):
        df = s.df if kind == "T" else (df1, s.df); u = stats.t.isf(p, s.df) if kind == "T" else stats.f.isf(p, df1, s.df); k = np.arange(1, 3000); return int(k[np.argmax(cluster_p(k, u, kind, df, s.R, s.fw) < alpha)])
class Factorial(Fit):
    """Y subjects x levels x voxels, g 0/1 group. subject=True: subject factor (within-subject error), as the deposited maps' degrees of freedom show; False: group and block cells only."""
    def __init__(s, Y, g, mask, subject=True):
        s.g = np.asarray(g); Y, n = seen(Y, s.g); s.Y = Y; s.n, s.K, _ = Y.shape; s.M = np.stack([Y[s.g == a].mean(0) for a in (0, 1)]); s.ng = np.bincount(s.g); r = Y-s.M[s.g]
        if subject: r = r-r.mean(1, keepdims=True)
        super().__init__(r.reshape(-1, Y.shape[2]).astype(np.float32), (s.n-2)*(s.K-1 if subject else s.K), mask); s.count(n, s.ng, s.K-1 if subject else s.K)
    def group(s): d = s.M[0].mean(0)-s.M[1].mean(0); return d*d/(s.ms*(1/s.ng).sum()/s.K), d
    def omni(s, what):
        a = s.M.mean(0) if what == "block" else (s.M[0]-s.M[1])/2; a = a-a.mean(0); return (a**2).sum(0)/(s.K-1)/(s.ms*(1/s.ng).sum()/4)
    def line(s, what, w):
        w = np.asarray(w, float); w = w-w.mean(); a = s.M.mean(0) if what == "block" else (s.M[0]-s.M[1])/2; e = np.tensordot(w, a, 1); return e*e/(s.ms*(1/s.ng).sum()/4*(w@w)), e
    def one(s, a, w):  # weighted t within group a, weights as printed
        w = np.asarray(w, float); k = 1 if s.seen is None else s.ng[a]/s.seen[a]/s.r; return np.tensordot(w, s.M[a], 1)/np.sqrt(s.ms*k*(w@w)/s.ng[a])
class OneGroup(Fit):
    """One group's levels, no subject factor (cells = levels), as the deposited Figure 5 and 6 maps' df of 145."""
    def __init__(s, Y, mask, subject=False):
        Y, n = seen(Y, np.zeros(len(Y), int)); s.n, s.K, _ = Y.shape; s.M = Y.mean(0); r = Y-s.M
        if subject: r = r-r.mean(1, keepdims=True)
        super().__init__(r.reshape(-1, Y.shape[2]).astype(np.float32), (s.n-1)*(s.K-1 if subject else s.K), mask); s.count(n, [s.n], s.K-1 if subject else s.K)
    def t(s, w): w = np.asarray(w, float); return np.tensordot(w, s.M, 1)/np.sqrt(s.ms*(w@w)/s.n)
class OneSample(Fit):
    def __init__(s, Y, mask, g=None):
        Y, n = seen(Y, np.zeros(len(Y), int) if g is None else np.asarray(g))
        if g is None: r = Y-Y.mean(0); df = len(Y)-1
        else: g = np.asarray(g); r = Y-np.stack([Y[g == a].mean(0) for a in (0, 1)])[g]; df = len(Y)-2
        super().__init__(r.astype(np.float32), df, mask); s.count(n, [len(Y)] if g is None else np.bincount(g), 1); s.stat = Y.mean(0)/np.sqrt(s.ms/len(Y)) if g is None else (Y[g == 0].mean(0)-Y[g == 1].mean(0))/np.sqrt(s.ms*(1/np.bincount(g)).sum())

# ---------------------------------------------------------------- region rule
IFG = ["Frontal_Inf_Oper", "Frontal_Inf_Tri", "Frontal_Inf_Orb_2"]; OCC = ["Calcarine", "Cuneus", "Lingual", "Occipital_Sup", "Occipital_Mid", "Occipital_Inf"]
both = lambda n, *r: {f"L.{n}": (r, "L"), f"R.{n}": (r, "R")}
REG = {"figs4a": {**both("IFG/MFG", *IFG, "Frontal_Mid_2"), **both("IPL", "Parietal_Inf"), "insula": (["Insula"], "LR"), "L.MTG": (["Temporal_Mid"], "L"), "occipital": (OCC, "LR")},
  "figs4b": {**both("putamen", "Putamen"), **both("caudate", "Caudate")},
  "fig3b": {"L.PreCG": (["Precentral"], "L"), "R.MFG": (["Frontal_Mid_2"], "R"), **both("IPL", "Parietal_Inf"), "mSFG/ACC": (["Frontal_Sup_Medial", "Cingulate_Ant"], "LR"), "occipital": (OCC, "LR"), **both("putamen", "Putamen"), "caudate": (["Caudate"], "LR")},
  "figs5a": {**both("IFG", *IFG), **both("insula", "Insula"), **both("PreCG", "Precentral"), **both("PostCG", "Postcentral"), **both("IPL", "Parietal_Inf"), **both("HG", "Heschl"), **both("STG", "Temporal_Sup"), "striatum": (["Putamen", "Caudate"], "LR")},
  "figs5b": {"STG": (["Temporal_Sup"], "LR"), "SMG/IPL/PreCG": (["SupraMarginal", "Parietal_Inf", "Precentral"], "LR")},
  "figs5d": {"dmPFC": (["Frontal_Sup_Medial"], "LR"), "SMG": (["SupraMarginal"], "LR"), "MTG": (["Temporal_Mid"], "LR")},
  "block": {"L.IFG": (IFG, "L"), "L.MFG": (["Frontal_Mid_2"], "L"), "R.IFG": (IFG, "R"), **both("PreCG", "Precentral"), **both("IPL", "Parietal_Inf"), "SMA": (["Supp_Motor_Area"], "LR"), "PCC": (["Cingulate_Post"], "LR")},
  "group": {"L.PreCG": (["Precentral"], "L"), "L.IPL": (["Parietal_Inf"], "L")}, "inter": {"L.STG": (["Temporal_Sup"], "L"), "L.IFGtri": (["Frontal_Inf_Tri"], "L")},
  "slope": {"L.STG/SMG": (["Temporal_Sup", "SupraMarginal"], "L"), "L.IFG": (IFG, "L")}}
PEAK = {"fig5a": {"L.IFG": (-54, 35, 7), "L.PreCG": (-30, -1, 64), "L.SMG/IPL": (-39, -40, 13), "L.STGm": (-60, -19, 7), "L.Precun/IPL": (-12, -55, 40), "R.IFG/MFG": (39, 20, 43), "R.MTG": (48, -76, 22)},
  "fig6a": {"L.STGp": (-60, -37, 13), "L.MOG": (-30, -85, 13), "R.STG": (63, -34, 19)},
  "fig6b": {"R.PreCGv": (54, -1, 49), "R.IPL/SPL": (39, -52, 64), "R.ACC": (6, 20, 25), "R.Precun": (9, -70, 61), "R.Hipp": (24, -22, -17)},
  "fig6c": {"SMA": (-6, 32, 43), "R.IPL": (36, -37, 43), "R.PreCGd": (12, -10, 67)}}   # Table 1
class Atlas:
    """AAL2 on the group grid."""
    def __init__(s, lab, aff, names):
        v = np.round(ap(np.linalg.inv(aff), GX3)).astype(int); ok = ((v >= 0) & (v < np.array(lab.shape))).all(1); f = np.zeros(len(v), int); f[ok] = lab[tuple(v[ok].T)]
        s.flat = f; s.vol = f.reshape(GSH); s.names = names; s.num = {n: k for k, n in names.items()}; s.near = ndi.distance_transform_edt(s.vol == 0, return_indices=True)[1]
    def nums(s, parts, sides="LR"): return [s.num[f"{r}_{h}"] for r in parts for h in sides]
    def at(s, p): q = np.round(ap(np.linalg.inv(GA), np.array([p], float))[0]).astype(int); return int(s.vol[tuple(s.near[(slice(None), *q)])])
    def regions(s, key): return {n: [s.at(p)] for n, p in PEAK[key].items()} if key in PEAK else {n: s.nums(*v) for n, v in REG[key].items()}
    def name(s, c): return s.names[int(s.vol[tuple(s.near[(slice(None), *c["peak"])])])]
    def mm(s, c): return tuple(int(v) for v in np.round(ap(GA, np.array([c["peak"]], float))[0]))
    def hits(s, clusters, key, sign=None):
        """Regions with voxels in a surviving cluster, with their number. sign: a map whose mean must be positive over the overlap."""
        o = {}
        for n, ks in s.regions(key).items():
            r = np.isin(s.vol, ks); k = [int((c["vox"] & r).sum()) for c in clusters if (c["vox"] & r).any() and (sign is None or sign[c["vox"] & r].mean() > 0)]
            if k: o[n] = sum(k)
        return o
    def line(s, tag, clusters, key=None, sign=None):
        """Print a row: surviving clusters, their sizes and the regions found, each with its number of overlapping voxels."""
        h = s.hits(clusters, key, sign) if key else {}; t = f"  {tag:<44s} clusters {len(clusters):2d}, voxels {[c['k'] for c in clusters][:5]}"
        print(t+(f"; {len(h)}/{len(s.regions(key))} {' '.join(f'{n}({k})' for n, k in h.items())}" if key else "")); return h
    def table(s, clusters, n=6, key=None):
        for c in clusters[:n]: h = s.hits([c], key) if key else {}; print(f"      {c['k']:5d} voxels, cluster p {c['p']:.4f}, peak {c['stat']:.2f} at {s.mm(c)} {s.name(c)}"+("; overlap "+" ".join(f"{a}({b})" for a, b in h.items()) if h else ""))
class Group:
    """Maps of all participants with the voxels that enter the group tests. maps(Y): Y participants x ... x template
    brain voxels, returned on the mask: "complete" (voxels with data in all 60, main), "54+" (at least 54, a
    participant without data taking the mean of their group at that level) or "54+ counted" (the same voxels, NaN for a
    participant without data, which the models above leave out)."""
    def __init__(s, br, present, g): s.br, s.cov, s.g = br, present.sum(0), np.asarray(g)
    def maps(s, Y, mask="complete"):
        k = s.cov >= (54 if mask[:3] == "54+" else len(s.g)); Y = Y[..., k]
        if mask == "54+":
            Y = Y.copy()
            for a in (0, 1):
                m = np.nanmean(Y[s.g == a], 0)
                for i in np.flatnonzero(s.g == a): q = ~np.isfinite(Y[i]); Y[i][q] = m[q]
        M = np.zeros(int(np.prod(GSH)), bool); M[s.br[k]] = 1; return Y, M.reshape(GSH)
def permuted(Y, g, mask, what, p, seed, n=500, w=None, subject=True):
    """The largest cluster of each of n null datasets. what: "group", "inter" and "slope" permute the group labels,
    "block" and "pattern" (one group, t of weights w) flip the sign of participants' deviations from their own mean."""
    rng = np.random.default_rng(seed); N, K, V = Y.shape; Y = Y.astype(np.float32); m = Y.mean(1); W = Y-m[:, None]; ssw = (W**2).sum((0, 1)); W = W.reshape(N, -1); o = np.zeros(n, int); g = np.asarray(g)
    w = None if w is None else np.asarray(w, float); lo = [slice(a.min(), a.max()+1) for a in np.nonzero(mask)]; box = mask[tuple(lo)]; v = np.zeros(box.shape)
    if what == "slope": C = np.tensordot(Y, w/(w@w), (1, 0)); sc = (C**2).sum(0)
    for i in range(n):
        flip = what in ("block", "pattern"); q = g if flip else rng.permutation(g); s = rng.choice([-1., 1.], N) if flip else np.ones(N)
        if what == "pattern":
            M = (s@W/N).reshape(K, V); df = (N-1)*K; ms = (ssw-N*(M**2).sum(0)+K*((m-m.mean(0))**2).sum(0))/df; st = w@M/np.sqrt(ms*(w@w)/N); u = stats.t.isf(p, df)
        else:
            A = np.stack([(q == a)/np.sum(q == a) for a in (0, 1)]); k = np.bincount(q); r = (1/k).sum()
            if what == "slope":
                c = A@C; st = (c[0]-c[1])/np.sqrt((sc-(k[:, None]*c**2).sum(0))/(N-2)*r); u = stats.t.isf(p, N-2)
            else:
                M = ((A*s)@W).reshape(2, K, V); e = ssw-(k[:, None, None]*M**2).sum((0, 1)); df = (N-2)*(K-1); gm = A@m
                if not subject: e = e+K*((m-gm[q])**2).sum(0); df = (N-2)*K
                ms = e/df; u = stats.f.isf(p, 1, df)
                if what == "group": st = (gm[0]-gm[1])**2/(ms*r/K)
                else: c = np.tensordot(w, M.mean(0) if what == "block" else (M[0]-M[1])/2, 1); st = c*c/(ms*r/4*(w@w))
        v[box] = st; l, z = ndi.label(v > u, G18); o[i] = np.bincount(l.ravel())[1:].max() if z else 0
    return o
def volume(v, m): o = np.zeros(m.shape); o[m] = v; return o
def roi_anova(Y, g, subject):
    """Group x block ANOVA of a participants x 6 table with F on 348 residual df. Not used for the mixed model."""
    n, K = Y.shape; M = np.stack([Y[g == a].mean(0) for a in (0, 1)]); r = Y-M[g]
    if subject: r = r-r.mean(1, keepdims=True)
    ms = (r**2).sum()/((n-2)*(K-1 if subject else K)); mb = M.mean(0); a = (M[0]-M[1])/2; bs = ((Y.mean(1)-M.mean(1)[g])**2).sum()*K/(n-2)
    F = dict(group=n*K*a.mean()**2/(bs if subject else ms), block=n*((mb-mb.mean())**2).sum()/(K-1)/ms, inter=n*((a-a.mean())**2).sum()/(K-1)/ms)
    return {k: (f, stats.f.sf(f, 1 if k == "group" else 5, 348)) for k, f in F.items()}
def fdr(p):
    """Benjamini-Hochberg q values."""
    p = np.asarray(p); o = np.argsort(p.ravel()); q = p.ravel()[o]*p.size/np.arange(1, p.size+1); r = np.empty(p.size); r[o] = np.minimum.accumulate(q[::-1])[::-1].clip(max=1); return r.reshape(p.shape)
