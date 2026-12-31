"""Behavioural tests, voxelwise regressions and cluster inference for the claims of Wang et al. (2020) on
openneuro:ds003114/1.0.1.

- The behavioural tests are those the claims file names (independent t-tests with 47 degrees of freedom, Pearson and
  partial correlations, PROCESS Model 1 as an ordinary regression with an interaction).
- `cluster_table` follows SPM (spm_est_smoothness, spm_resels_vol, spm_ECdensity and spm_P_RF of
  github.com/spm/spm12 at commit 03ac9473): one-sided voxel threshold, clusters of voxels that share a face or an edge,
  smoothness from the standardised residuals, and the family-wise error corrected p of a cluster's extent.
- `at_printed` is the claims file's SHARED LOCATION RULE (a voxel within 6 mm of a printed peak).
"""
import numpy as np
import pandas as pd
import statsmodels.api as sm
from scipy import ndimage as ndi
from scipy import stats
from scipy.special import gamma, gammaln

from midbrain_fc import GRID, SHAPE, grid_xyz, masks

EDGE = ndi.generate_binary_structure(3, 2)      # 18 neighbours, as spm_clusters


# ---------------------------------------------------------------- behaviour and ROI tests

def group_test(d, v):
    a, b = d.loc[d.group == "FP", v], d.loc[d.group == "LP", v]
    t = stats.ttest_ind(a, b)
    return dict(measure=v, FP_n=len(a), FP_mean=a.mean(), FP_sd=a.std(), LP_n=len(b), LP_mean=b.mean(), LP_sd=b.std(),
                t=t.statistic, df=t.df, p=t.pvalue, cohen_d=2 * abs(t.statistic) / np.sqrt(t.df))


def correlation(x, y, control=None):
    """Pearson r and p, or partial with control variables (each takes one degree of freedom)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    df = len(x) - 2
    if control is not None:
        Z = np.column_stack([np.ones(len(x)), control])
        x, y = (v - Z @ np.linalg.lstsq(Z, v, rcond=None)[0] for v in (x, y))
        df -= Z.shape[1] - 1
    r = np.corrcoef(x, y)[0, 1]
    t = r * np.sqrt(df / (1 - r ** 2))
    return r, 2 * stats.t.sf(abs(t), df)


def moderation(d, y, at=(7.210, 100.965, 220.105, 339.244)):
    """PROCESS Model 1: Y = E2 + PROG + E2 x PROG, uncentred. Returns the coefficients and E2's conditional effects."""
    X = sm.add_constant(np.column_stack([d.E2, d.PROG, d.E2 * d.PROG]))
    m = sm.OLS(np.asarray(y, float), X).fit()
    cond = pd.DataFrame([dict(PROG=v, effect=c.effect.item(), t=c.tvalue.item(), p=float(c.pvalue))
                         for v in at for c in [m.t_test(np.array([0, 1, 0, v]))]])
    return dict(b_E2=m.params[1], p_E2=m.pvalues[1], b_int=m.params[3], se_int=m.bse[3], F=m.tvalues[3] ** 2, p=m.pvalues[3],
                df=int(m.df_resid), conditional=cond)


# ---------------------------------------------------------------- voxelwise regression, after SPM

def glm(Y, X, c):
    """t map of the contrast and the residuals standardised by their root mean square."""
    P = np.linalg.pinv(X)
    b = P @ Y
    e = Y - X @ b
    df = len(Y) - np.linalg.matrix_rank(X)
    s = np.sqrt((e ** 2).sum(0) / df)
    return (c @ b) / (s * np.sqrt(c @ P @ P.T @ c)), e / s, df


def smoothness(e, mask, df):
    """FWHM in voxels, as spm_est_smoothness."""
    L = np.zeros((3, 3, mask.sum()))
    ok = np.ones(mask.sum(), bool)
    for ax in range(3):
        ok &= np.roll(mask, -1, ax)[mask]
    vol = np.zeros(SHAPE)
    for r in e:
        vol[mask] = r
        g = [np.roll(vol, -1, ax)[mask] - r for ax in range(3)]
        for i in range(3):
            for j in range(3):
                L[i, j] += g[i] * g[j]
    L = L[:, :, ok] / df
    det = np.clip(np.linalg.det(L.transpose(2, 0, 1)), 0, None)
    img = np.sqrt(det / (4 * np.log(2)) ** 3).mean()
    xyz = np.sqrt(np.array([L[i, i] for i in range(3)]) / (4 * np.log(2))).mean(1)
    return 1 / (img ** (1 / 3) * xyz / np.prod(xyz) ** (1 / 3))


def resels(mask, fwhm):
    """Resel counts of the search volume, as spm_resels_vol."""
    m = np.pad(mask, 1)
    s = [np.roll(m, -1, a) for a in range(3)]
    E = [(m & s[a]).sum() for a in range(3)]
    F = {(a, b): (m & s[a] & s[b] & np.roll(s[a], -1, b)).sum() for a, b in ((0, 1), (0, 2), (1, 2))}
    c = m & s[0]
    c = c & np.roll(c, -1, 1)
    C = (c & np.roll(c, -1, 2)).sum()
    r = 1 / np.asarray(fwhm)
    faces = [F[0, 1] + F[0, 2], F[0, 1] + F[1, 2], F[0, 2] + F[1, 2]]
    return np.array([m.sum() - sum(E) + sum(F.values()) - C, sum((E[a] - faces[a] + C) * r[a] for a in range(3)),
                     sum((n - C) * r[a] * r[b] for (a, b), n in F.items()), C * r.prod()], float)


def extent_p(k, u, df, R, fwhm):
    """Family-wise error corrected p of a cluster of k voxels above t = u (spm_ECdensity, spm_P_RF)."""
    a = 4 * np.log(2)
    b = np.exp(gammaln((df + 1) / 2) - gammaln(df / 2))
    c = (1 + u ** 2 / df) ** ((1 - df) / 2)
    ec = np.array([stats.t.sf(u, df), a ** .5 / (2 * np.pi) * c, a / (2 * np.pi) ** 1.5 * c * u / np.sqrt(df / 2) * b,
                   a ** 1.5 / (2 * np.pi) ** 2 * c * ((df - 1) * u ** 2 / df - 1)])
    beta = (gamma(2.5) * ec[3] / ec[0]) ** (2 / 3)
    return 1 - np.exp(-(R * ec).sum() * np.exp(-beta * (np.asarray(k) / np.prod(fwhm)) ** (2 / 3)))


def cluster_table(t, e, df, mask, p_voxel=0.001):
    """Clusters of both signs above the voxel threshold; `sig` marks those with corrected p < 0.05 in their own
    one-sided contrast. The label maps give each voxel's cluster."""
    fwhm = smoothness(e, mask, df)
    R = resels(mask, fwhm)
    u = stats.t.isf(p_voxel, df)
    vol = np.zeros(SHAPE)
    vol[mask] = t
    xyz = grid_xyz().reshape((3,) + SHAPE)
    rows, maps = [], {}
    for sign in (1, -1):
        lab, n = ndi.label(sign * vol > u, structure=EDGE)
        maps[sign] = lab
        for i in range(1, n + 1):
            w = lab == i
            pk = np.unravel_index(np.argmax(np.where(w, sign * vol, -np.inf)), SHAPE)
            rows.append(dict(sign=sign, label=i, k=int(w.sum()), p_fwe=float(extent_p(w.sum(), u, df, R, fwhm)),
                             peak_T=float(vol[pk]), x=int(xyz[(0,) + pk]), y=int(xyz[(1,) + pk]), z=int(xyz[(2,) + pk])))
    T = pd.DataFrame(rows, columns=["sign", "label", "k", "p_fwe", "peak_T", "x", "y", "z"])
    T["sig"] = T.p_fwe < 0.05
    return T.sort_values("p_fwe").reset_index(drop=True), maps, dict(fwhm_mm=fwhm * 3, resels=R, u=u, df=df, t=vol)


def extent_needed(info):
    """Smallest cluster whose parametric corrected p is below 0.05."""
    k = np.arange(1, 1000)
    return int(k[extent_p(k, info["u"], info["df"], info["resels"], info["fwhm_mm"] / 3) < 0.05][0])


def at_printed(table, maps, sign, peaks, radius=6.0):
    """Significant clusters of this sign with a voxel within 6 mm of one of a printed cluster's peaks."""
    near = np.zeros(SHAPE, bool)
    for p in peaks:
        near |= (np.linalg.norm(grid_xyz() - np.array(p, float)[:, None], axis=0) <= radius + 1e-6).reshape(SHAPE)
    hit = set(np.unique(maps[sign][near])) - {0}
    return table[(table.sign == sign) & table.sig & table.label.isin(hit)]


def in_regions(table, maps, sign, regions, atlas):
    """Significant clusters of this sign that lie in the named AAL regions: their peak, or at least half of their voxels,
    is inside. (One shared voxel would also count clusters that belong to a neighbouring region.)"""
    lab, names = atlas
    inside = np.isin(lab, [k for k, v in names.items() if v in regions])
    own = table[(table.sign == sign) & table.sig]
    return own[[bool(inside[maps[sign] == c.label].mean() >= .5 or value_at(inside, (c.x, c.y, c.z))) for c in own.itertuples()]]


def value_at(vol, xyz):
    ijk = np.round(np.linalg.inv(GRID) @ [*xyz, 1])[:3].astype(int)
    return float(vol[tuple(ijk)])


# ---------------------------------------------------------------- the readings, run together

LEAD = "44"                                     # deciding where a claim needs the front of the brain
BACK = "47 (cut runs kept)"                     # deciding where all printed places have signal in the cut runs too
CUT = ["sub-117", "sub-121", "sub-238"]         # defacing removed part of the brain (shown in the notebook)
PAIR = ["sub-223", "sub-232"]                   # one recording under two women (shown in the notebook)


def subsets(d):
    """Which participants the image analyses use. The deciding sample leaves out both women of the duplicated recording, as
    it cannot be told whose it is, and, where a claim needs a part of the brain they lack, the three cut runs."""
    s = d["sub"]
    return {LEAD: d[~s.isin(CUT + PAIR)], "45 (pair as 223)": d[~s.isin(CUT + ["sub-232"])],
            "45 (pair as 232)": d[~s.isin(CUT + ["sub-223"])], "47 (cut runs kept)": d[~s.isin(PAIR)], "49 (all files)": d}


def maps_of(R, d, norm, seed, mask, band="main"):
    return np.stack([R[s][norm]["z"][band, seed][mask] for s in d["sub"]])


def regression(R, d, norm, seed, var, cov, mask, p_voxel, band="main"):
    X = d[[var, *cov]].to_numpy(float)
    X = np.column_stack([X - X.mean(0), np.ones(len(d))])
    t, e, df = glm(maps_of(R, d, norm, seed, mask, band), X, np.eye(X.shape[1])[0])
    return cluster_table(t, e, df, mask, p_voxel)


def two_groups(R, d, norm, seed, cov, mask, p_voxel):
    """Independent t-test, late FP minus mid-LP."""
    X = np.column_stack([(d.group == "FP") * 1.0, (d.group == "LP") * 1.0] + [d[c] - d[c].mean() for c in cov])
    t, e, df = glm(maps_of(R, d, norm, seed, mask), X, np.r_[1.0, -1.0, np.zeros(len(cov))])
    return cluster_table(t, e, df, mask, p_voxel)


def common_mask(R, d, norm):
    """Analysis mask of a sample: SPM's brain prior where every participant of the sample has signal, as SPM's implicit
    mask. With a cut run in the sample, the part of the brain it lacks is outside the mask."""
    return masks()["brain"] & np.all([R[s][norm]["covered"] for s in d["sub"]], 0)


def readings(d, hormone=None, lead=LEAD):
    """Every combination of O1 (voxel threshold), O2 (normalisation), O3 (covariates; hormones only) and of the
    participants used, the deciding one (claims file, D1, with the sample `lead`) first; then variants of the deciding one:
    the 0.01 to 0.08 Hz filter (O6), spheres of 27 voxels, and the global signal partialled out."""
    covs = {"age + other hormone": ["age", {"PROG": "E2", "E2": "PROG"}[hormone]], "age": ["age"]} if hormone else {
        "age": ["age"]}
    S = subsets(d)
    out = [dict(n=n, d=S[n], norm=norm, p=p, covariates=c, cov=v, band="main")
           for n in sorted(S, key=lambda n: n != lead) for norm in "abc" for p in (0.001, 0.005) for c, v in covs.items()]
    first = next(iter(covs))
    return out + [dict(n=lead, d=S[lead], norm="a", p=0.001, covariates=first, cov=covs[first], band=b)
                  for b in ("0.01-0.08", "27 voxels", "no global")]


def _null_extents(args):
    """Largest cluster of one sign in each of n random reorderings of the residuals (Freedman and Lane 1983)."""
    Y, X, mask, sign, u, seed, n = args
    rng = np.random.default_rng(seed)
    Z = X[:, 1:]
    E = (Y - Z @ (np.linalg.pinv(Z) @ Y)).astype(np.float32)
    total, df = (E ** 2).sum(0), len(X) - np.linalg.matrix_rank(X)
    Qz = np.linalg.qr(Z)[0]
    x = X[:, 0] - Qz @ (Qz.T @ X[:, 0])
    Q = np.column_stack([x / np.linalg.norm(x), Qz]).astype(np.float32)
    vol, out = np.zeros(SHAPE, bool), []
    for _ in range(n):
        b = Q[rng.permutation(len(X))].T @ E                 # reordering the design is the same as reordering the residuals
        t = b[0] / np.sqrt((total - (b ** 2).sum(0)).clip(1e-12) / df)
        vol[mask] = sign * t > u
        out.append(np.bincount(ndi.label(vol, structure=EDGE)[0].ravel())[1:].max(initial=0))
    return np.array(out)


def permutation_extent(jobs, n=400, workers=4):
    """Null distributions of the largest cluster for each job (Y, X with the tested variable first, mask, sign, u, seed),
    under the seed and the seed plus 1000 to 4000. A check on the parametric correction, with no assumption on smoothness."""
    import multiprocessing as mp
    tasks = [(Y, X, m, sign, u, seed + 1000 * i, n) for Y, X, m, sign, u, seed in jobs for i in range(5)]
    with mp.get_context("spawn").Pool(workers) as pool:
        out = pool.map(_null_extents, tasks, chunksize=1)
    return [out[5 * i:5 * i + 5] for i in range(len(jobs))]


def describe(rows, atlas, limit=6):
    lab, names = atlas
    if not len(rows):
        return "none"
    one = lambda c: f"k={c.k} p={c.p_fwe:.3f} T={c.peak_T:.2f} ({c.x},{c.y},{c.z}) " + names.get(
        int(value_at(lab, (c.x, c.y, c.z))), "outside AAL")
    return "; ".join(one(c) for c in list(rows.itertuples())[:limit]) + (f"; {len(rows) - limit} more" if len(rows) > limit else "")
