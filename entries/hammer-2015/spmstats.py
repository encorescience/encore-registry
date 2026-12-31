"""Group maps and random field theory p-values after SPM8 (spm_est_smoothness, spm_resels_vol, spm_P_RF), and the Talairach
Daemon mask and labels, for Hammer et al. (2015). Letters M and O are those of claims/hammer-2015.yaml.

- Thresholds are the paper's (M6: voxel p < 0.0002, cluster p[FWE] < 0.01, 50 voxels; M9: voxel p < 0.01, with cluster
  p[FWE] < 0.05 as O9 gives). Clusters join voxels that share a face or an edge (18 neighbours), SPM8's rule.
- MNI coordinates are taken to the atlas's Talairach space with the SPM version of Lancaster et al. (2007), doi:10.1002/hbm.20345
  (a standard choice: the paper does not say how its atlas tool was brought to MNI space).
- `dilate = 3` is taken as three steps of dilation at the 2 mm voxels of SPM's templates.
"""
import functools, hashlib
import numpy as np, pandas as pd, nibabel as nib
from scipy import ndimage as ndi, stats, special
import hammer as h

CONN = ndi.generate_binary_structure(3, 2)
MNI2TAL = np.array([[0.9254, 0.0024, -0.0118, -1.0207], [-0.0048, 0.9316, -0.0871, -1.7667],
                    [0.0152, 0.0883, 0.8924, 4.0926], [0, 0, 0, 1]])

@functools.cache
def talairach():
    b = h._get(h.TALAIRACH)
    assert hashlib.sha256(b).hexdigest() == h.TALAIRACH_SHA256
    im = nib.Nifti1Image.from_bytes(b)
    lab = im.header.extensions[0].get_content()
    lab = (lab.decode("latin-1") if isinstance(lab, bytes) else lab).strip("\0\n").split("\n")
    return np.asanyarray(im.dataobj).astype(int).squeeze(), im.affine, [l.split(".") for l in lab]

def atlas_at(mm):
    """Label index of the atlas at MNI coordinates."""
    v, a, _ = talairach()
    m = np.linalg.inv(a) @ MNI2TAL
    ijk = np.round(mm @ m[:3, :3].T + m[:3, 3]).astype(int)
    ok = ((ijk >= 0) & (ijk < v.shape)).all(1)
    out = np.zeros(len(mm), int)
    out[ok] = v[tuple(ijk[ok].T)]
    return out

@functools.cache
def gm_mask(dilate=3):
    """Grey matter of the atlas, dilated at 2 mm, on the analysis grid (O10)."""
    shape, aff = (91, 109, 91), np.array([[-2., 0, 0, 90], [0, 2, 0, -126], [0, 0, 2, -72], [0, 0, 0, 1]])
    mm = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij"), -1).reshape(-1, 3) @ aff[:3, :3].T + aff[:3, 3]
    gm = np.array([len(l) > 3 and l[3] == "Gray Matter" for l in talairach()[2]])
    m = ndi.binary_dilation(gm[atlas_at(mm)].reshape(shape), iterations=dilate)
    return h.at_mm(m.astype("f4"), aff, h.grid_mm(), order=0).reshape(h.GRID) > 0.5

def label_mask(names, side=None):
    """Voxels of the grid whose atlas gyrus (level 3) is one of `names`."""
    L = talairach()[2]
    ok = np.array([len(l) > 2 and l[2] in names and (side is None or l[0].startswith(side)) for l in L])
    return ok[atlas_at(h.grid_mm())].reshape(h.GRID)

# ---------------------------------------------------------------- models
def fit(Y, X, c):
    """Y: images x voxels. Returns t, residuals scaled to unit variance, df."""
    pX = np.linalg.pinv(X)
    b = pX @ Y
    r = Y - X @ b
    df = len(Y) - np.linalg.matrix_rank(X)
    s = np.sqrt((r ** 2).sum(0) / df)
    return (c @ b) / (s * np.sqrt(c @ pX @ pX.T @ c)), r / s, df

def one_sample(con, reading="a"):
    """O8. con: boys x 4 x voxels. (a) boys' means over the tasks; (b) one image per boy and task, mean over tasks."""
    if reading == "a":
        return fit(con.mean(1), np.ones((len(con), 1)), np.ones(1))
    n = len(con)
    return fit(con.transpose(1, 0, 2).reshape(4 * n, -1), np.kron(np.eye(4), np.ones((n, 1))), np.full(4, .25))

def two_sample(con, adhd, k, reading="a"):
    """O9, NC minus ADHD in condition k. (a) two-sample t-test; (b) one Group by Reward by Feedback model (eight cells)."""
    g = np.asarray(adhd, bool)
    if reading == "a":
        return fit(con[:, k], np.column_stack([~g, g]).astype(float), np.array([1., -1]))
    n = len(con)
    X = np.zeros((4 * n, 8))
    for i in range(n):
        for j in range(4):
            X[i * 4 + j, j + 4 * g[i]] = 1
    c = np.zeros(8); c[k], c[k + 4] = 1, -1
    return fit(con.reshape(4 * n, -1), X, c)

# ---------------------------------------------------------------- random field theory
def smoothness(res, mask, df):
    """FWHM in voxels on each axis (spm_est_smoothness)."""
    n = len(res)
    d = np.zeros((3, 3, mask.sum()))
    ok = mask.copy()
    for a in range(3):
        ok &= np.roll(mask, -1, a) & (np.arange(mask.shape[a]).reshape([-1 if i == a else 1 for i in range(3)]) < mask.shape[a] - 1)
    v = np.zeros(mask.shape, "f8")
    for r in res:
        v[mask] = r
        g = [(np.roll(v, -1, a) - v)[mask] for a in range(3)]
        for a in range(3):
            for b in range(a, 3):
                d[a, b] += g[a] * g[b]
                if a != b: d[b, a] = d[a, b]
    d = d[:, :, ok[mask]] / df
    l = 4 * np.log(2)
    axis = np.sqrt(np.array([d[a, a] for a in range(3)]) / l).mean(1)
    resel = np.sqrt(np.maximum(np.linalg.det(d.transpose(2, 0, 1)), 0) / l ** 3).mean()
    return 1 / (axis * (resel / axis.prod()) ** (1 / 3))

def resels(mask, fwhm):
    m = mask.astype(int)
    r = 1 / np.asarray(fwhm)
    x, y, z = m[:-1] & m[1:], m[:, :-1] & m[:, 1:], m[:, :, :-1] & m[:, :, 1:]
    xy, xz, yz = x[:, :-1] & x[:, 1:], x[:, :, :-1] & x[:, :, 1:], y[:, :, :-1] & y[:, :, 1:]
    c = xy[:, :, :-1] & xy[:, :, 1:]
    P, Ex, Ey, Ez, Fxy, Fxz, Fyz, C = [float(a.sum()) for a in (m, x, y, z, xy, xz, yz, c)]
    return np.array([P - Ex - Ey - Ez + Fyz + Fxz + Fxy - C,
                     (Ex - Fxy - Fxz + C) * r[0] + (Ey - Fxy - Fyz + C) * r[1] + (Ez - Fxz - Fyz + C) * r[2],
                     (Fxy - C) * r[0] * r[1] + (Fxz - C) * r[0] * r[2] + (Fyz - C) * r[1] * r[2], C * r.prod()])

def ec_density(t, v):
    a, b = 4 * np.log(2), np.exp(special.gammaln((v + 1) / 2) - special.gammaln(v / 2))
    c = (1 + t * t / v) ** ((1 - v) / 2)
    return np.array([stats.t.sf(t, v), a ** .5 / (2 * np.pi) * c, a / (2 * np.pi) ** 1.5 * c * t / np.sqrt(v / 2) * b,
                     a ** 1.5 / (2 * np.pi) ** 2 * c * ((v - 1) * t * t / v - 1)])

def p_peak(t, v, R):
    return 1 - np.exp(-(R * np.maximum(ec_density(t, v), 1e-300)).sum())

def p_cluster(k, u, v, R, fwhm):
    ec = np.maximum(ec_density(u, v), 1e-300)
    Ek = ec[0] / ec[3]                                       # expected extent, in resels
    beta = (special.gamma(2.5) / Ek) ** (2 / 3)
    return 1 - np.exp(-(R * ec).sum() * np.exp(-beta * (k / np.prod(fwhm)) ** (2 / 3)))

class Map:
    """A t map with its clusters for both signs. valid: voxels with data in every boy; explicit: the grey matter mask.
    masked=True is O10 (a), the mask as search volume; False is (b), applied after a whole-brain correction."""
    def __init__(self, fitted, valid, explicit, p_voxel, masked=True):
        t, res, self.df = fitted
        search = valid & explicit if masked else valid
        full = np.full(h.GRID, np.nan); full[valid] = t
        self.t = np.where(search, full, np.nan)
        self.fwhm = smoothness(res[:, search[valid]], search, self.df)
        self.R = resels(search, self.fwhm)
        self.u, self.search, self.show = stats.t.isf(p_voxel, self.df), search, search & explicit
        rows, self.lab = [], {}
        for sign in (1, -1):
            lab, n = ndi.label(np.nan_to_num(sign * self.t) > self.u, CONN)
            size = np.bincount(lab.ravel(), minlength=n + 1)
            lab[np.isin(lab, [i for i in range(1, n + 1) if not (self.show & (lab == i)).any()] if not masked else [])] = 0
            self.lab[sign] = lab
            for i in range(1, n + 1):
                if size[i] >= 10 and (lab == i).any():
                    s = np.where(lab == i, sign * np.nan_to_num(self.t), 0)
                    pk = np.unravel_index(s.argmax(), h.GRID)
                    rows.append((sign, i, int(((lab == i) & self.show).sum()), *(h.GAFF[:3, :3] @ pk + h.GAFF[:3, 3]).astype(int), s.max(),
                                 p_peak(s.max(), self.df, self.R), p_cluster(size[i], self.u, self.df, self.R, self.fwhm)))
        self.table = pd.DataFrame(rows, columns="sign label size x y z t p_peak p_cluster".split())

    def passing(self, p=0.05, kmin=0):
        t = self.table
        return t[(t.p_cluster < p) & (t["size"] >= kmin)].sort_values(["sign", "p_cluster"], ascending=[False, True])

    def voxels(self, sign, labels):
        return np.isin(self.lab[sign], list(labels)) & self.show

def within(mask, xyz, mm=8):
    """Least distance (mm) from a point to the voxels of a mask, and whether it is within `mm`."""
    q = h.grid_mm()[mask.reshape(-1)]
    d = np.sqrt(((q - np.asarray(xyz)) ** 2).sum(1)).min() if len(q) else np.inf
    return d, d <= mm

def grow(t, sign, xyz, volume):
    """A region of the volume Table 4 prints around its peak: from the strongest voxel within 8 mm of the peak, the voxel with
    the highest t that touches the region is added until the volume is reached."""
    import heapq
    s = np.where(np.isnan(t), -np.inf, sign * t)
    d = np.sqrt(((h.grid_mm() - np.asarray(xyz)) ** 2).sum(1)).reshape(h.GRID)
    seed = np.unravel_index(np.where(d <= 8, s, -np.inf).argmax(), h.GRID)
    out, seen, heap = np.zeros(h.GRID, bool), {seed}, [(-s[seed], seed)]
    off = np.argwhere(CONN) - 1
    while heap and out.sum() < volume:
        v, i = heapq.heappop(heap)
        if not np.isfinite(v): break
        out[i] = True
        for o in off:
            j = tuple(np.add(i, o))
            if all(0 <= a < b for a, b in zip(j, h.GRID)) and j not in seen:
                seen.add(j); heapq.heappush(heap, (-s[j], j))
    return out

# ---------------------------------------------------------------- Table 4
TABLE4 = pd.DataFrame([("r-SPL", 1, 6, -56, 50, 683), ("r-MFG", 1, 28, -4, 54, 420), ("l-AntI", 1, -28, 26, 6, 78),
    ("r-SOC", 1, 20, -94, 6, 85), ("l-MFG", 1, -26, 2, 58, 434), ("MeFG", 1, -8, 24, 38, 476), ("r-AntI", 1, 36, 22, 6, 123),
    ("l-SPL", 1, -28, -52, 46, 123), ("r-AntOFC", 1, 28, 50, -10, 112), ("r-IOC", -1, 34, -92, -14, 58), ("MeOFC", -1, 0, 48, 2, 750),
    ("l-MTG", -1, -38, -18, -22, 830), ("l-PostCing", -1, -8, -56, 14, 244), ("r-Precentral", -1, 50, -4, 10, 626),
    ("l-Angular", -1, -46, -68, 30, 154), ("r-Postcentral", -1, 32, -30, 70, 65), ("l-STG", -1, -40, -16, -2, 156),
    ("MidCing", -1, -2, -16, 38, 102)], columns="region sign x y z volume".split()).set_index("region")
FRONTAL = ["l-MFG", "MeFG", "r-MFG", "l-AntI", "MeOFC", "r-AntOFC", "r-AntI"]     # Table 5's order

def found(M, regions=TABLE4):
    """Each Table 4 peak against the clusters that pass M6 (p[FWE] < 0.01, 50 voxels) with the same sign."""
    P = M.passing(0.01, 50)
    rows = []
    for name, r in regions.iterrows():
        d = [(within(M.voxels(r.sign, [l]), (r.x, r.y, r.z))[0], l, n) for l, n in zip(P.label[P.sign == r.sign], P["size"][P.sign == r.sign])]
        d, l, n = min(d) if d else (np.inf, 0, 0)
        near = (np.sqrt(((h.grid_mm() - np.array([r.x, r.y, r.z])) ** 2).sum(1)) <= 8).reshape(h.GRID)
        s = r.sign * M.t[near]
        rows.append((name, r.sign, r.volume, d, d <= 8, l if d <= 8 else 0, n if d <= 8 else 0,
                     np.nanmax(s) if np.isfinite(s).any() else np.nan, np.isfinite(s).mean()))
    return pd.DataFrame(rows, columns="region sign paper_volume mm found cluster size best_t in_mask".split()).set_index("region")

def regions(M, names=FRONTAL, kind="own"):
    """The fROIs of M7. 'own': the cluster of this map that lies within 8 mm of the Table 4 peak; where there is none, or one
    cluster serves two peaks, a region of the printed volume grown around the peak. 'grown': the latter for every region.
    'sphere': the voxels within 8 mm of the printed peak."""
    T = found(M)
    out, how = {}, {}
    for n in names:
        r = TABLE4.loc[n]
        shared = (T.cluster[T.sign == r.sign] == T.cluster[n]).sum() > 1
        if kind == "own" and T.found[n] and not shared:
            out[n], how[n] = M.voxels(r.sign, [T.cluster[n]]), "own cluster"
        elif kind == "sphere":
            d = np.sqrt(((h.grid_mm() - np.array([r.x, r.y, r.z])) ** 2).sum(1)).reshape(h.GRID)
            out[n], how[n] = (d <= 8) & np.isfinite(M.t), "8 mm sphere"
        else:
            out[n], how[n] = grow(M.t, r.sign, (r.x, r.y, r.z), int(r.volume)), "grown to printed volume"
    return out, how

def rena(v, outlier="all", adhd=None):
    """M8. v: dict region -> boys x 4. outlier: O11, 'all' 136 values (a), or 'cell', within group and condition (b)."""
    out, changed = 0, {}
    for n in ("l-MFG", "r-MFG", "r-AntI", "MeOFC"):
        x = v[n].astype(float).copy()
        sets = [np.ones(x.shape, bool)] if outlier == "all" else [
            (np.arange(4)[None] == k) & (np.asarray(adhd)[:, None] == g) for k in range(4) for g in (True, False)]
        c = np.zeros(x.shape, bool)
        for s in sets:
            m, sd = x[s].mean(), x[s].std(ddof=1)
            hi, lo = s & (x >= m + 2 * sd), s & (x <= m - 2 * sd)
            ok = s & ~hi & ~lo
            top, bottom = x[ok].max(), x[ok].min()
            x[hi], x[lo] = top, bottom
            c |= hi | lo
        z = (x - x.min()) / np.ptp(x)
        out = out + (1 - z if n == "MeOFC" else z) / 4
        changed[n] = c
    return out, changed
