"""Resting-state and score analyses of the fajardo-valdez-2024 entry. Every model, threshold and reading is the
one of the claims file's criteria ("shared score models", open details 1 to 4), which cite the paper."""
import numpy as np
from scipy import stats
from scipy.optimize import linear_sum_assignment

import tle_fmri as T
import tle_stats as S

N = len(T.NODES)
PAIRS = np.column_stack(np.triu_indices(N, 1))
EDGES = [f"{T.NODES[a]}-{T.NODES[b]}" for a, b in PAIRS]
IX = {e: i for i, e in enumerate(EDGES)}
DMN = PAIRS < 8
KIND = np.where(DMN.all(1), "DMN", np.where(~DMN.any(1), "TPN", "DMN-TPN"))

FIG3 = {"DMN": "C.HIPP-I.HIPP C.HIPP-I.MTG C.HIPP-PCC I.HIPP-C.MTG I.HIPP-VmPFC C.MTG-I.MTG".split(),
        "TPN": "PCG-I.INS PCG-C.INS PCG-C.SMG I.INS-C.INS I.INS-C.SMG".split()}
# the 53 pairs of S4C Fig and the 8 of S4D Fig, as the claims file's opening comment lists them
GLM53 = """AMI: C.HIPP-I.HIPP 0.46, C.INS-C.FP 0.41, C.MTG-I.MTG 0.41, I.HIPP-C.INS -0.37, I.HIPP-C.SMG -0.41, I.HIPP-I.MTG 0.38, I.HIPP-I.PrG -0.39, I.HIPP-I.SMG -0.48, I.INS-C.FP 0.37, I.INS-I.SMG 0.39, I.MTG-TO-C.PrC 0.39, I.MTG-TO-I.SMG 0.47, PCC-I.INS -0.39, PCG-C.INS 0.47, PCG-I.INS 0.47
DMI: C.HIPP-I.HIPP 0.45, I.MTG-TO-I.SMG 0.49, PCG-C.INS 0.54, PCG-I.INS 0.49
IMI: C.INS-C.FP 0.39, I.HIPP-I.PrG -0.40, I.MTG-TO-I.SMG 0.50, PCG-C.INS 0.40, PCG-I.INS 0.42
PR: I.INS-I.FP 0.39, I.MTG-TO-I.SMG 0.48, PCG-I.INS 0.41
PS: I.HIPP-C.SMG -0.39, I.INS-C.FP 0.38, I.INS-C.PrC 0.38, I.INS-I.SMG 0.41, I.MTG-C.PrC -0.48
VCI: I.HIPP-I.PrG -0.46, I.INS-I.FP 0.40, I.MTG-TO-I.SMG 0.44, I.PPL-C.SMG -0.38, I.SMG-C.SMG 0.38, PCC-C.PrC -0.39
VMI: I.MTG-TO-I.SMG 0.44, PCG-C.INS 0.41
VWMI: C.MTG-I.MTG 0.41, I.FP-I.SMG 0.40
WMI: C.INS-C.FP 0.40, C.PPL-I.PPL 0.39, I.HIPP-I.PrG -0.53, I.INS-I.SMG 0.41, I.MTG-C.PrC -0.37, I.MTG-C.SMG -0.39, I.PrG-I.SMG 0.36, PCG-C.FP 0.40, PCG-C.INS 0.36, PCG-C.SMG 0.37, PCG-I.INS 0.46"""
ANC8 = [("C.HIPP-I.FP", "PS", -.41, .60), ("C.HIPP-I.FP", "VWMI", -.043, .74), ("C.POS-C.FP", "VMI", -.42, .42),
        ("I.PPL-I.SMG", "PS", .16, -.57), ("I.PrG-I.FP", "PS", .37, -.46), ("PCC-C.POS", "PS", -.016, -.64),
        ("PCC-C.POS", "VWMI", .24, -.52), ("PCG-I.FP", "AMI", -.23, .59)]


def edge(name):
    """Edge label with its nodes in Table 1 order (the figures write some the other way round)."""
    if name in IX:
        return name
    for a in T.NODES:
        if name.startswith(a + "-") and name[len(a) + 1:] in T.NODES:
            return f"{name[len(a) + 1:]}-{a}"
    raise KeyError(name)


def paper53():
    out = {}
    for line in GLM53.splitlines():
        s, rest = line.split(": ")
        for item in rest.split(", "):
            e, r = item.rsplit(" ", 1)
            out[edge(e), s] = float(r)
    return out


def edges(fc, scale="z"):
    """Subjects x 210 from subjects x 21 x 21, as Fisher z or r."""
    x = np.asarray(fc)[:, PAIRS[:, 0], PAIRS[:, 1]]
    return np.arctanh(x) if scale == "z" else x


def authors_matrices():
    """The 21 x 21 x 46 array of the paper's repository."""
    return np.squeeze(T.nifti(T.get(T.REPO + "rs-analysis_templates/all_array.nii.gz")).get_fdata())


def match_authors(a, fc):
    """Match the array to this entry's matrices. Its node and subject order are not documented; both node
    orders that are natural (Table 1, and Table 1 reversed) are scored on the group mean, and subjects are
    assigned one to one by the correlation of their deviations from the group mean."""
    iu = tuple(PAIRS.T)
    me = np.asarray(fc)[:, iu[0], iu[1]]
    score = {k: np.corrcoef(a[np.ix_(o, o)].mean(2)[iu], me.mean(0))[0, 1]
             for k, o in {"Table 1": np.arange(N), "Table 1 reversed": np.arange(N)[::-1]}.items()}
    o = np.arange(N)[::-1] if score["Table 1 reversed"] > score["Table 1"] else np.arange(N)
    b = a[np.ix_(o, o)].transpose(2, 0, 1)
    bb = b[:, iu[0], iu[1]]
    c = np.corrcoef(bb - bb.mean(0), me - me.mean(0))[:len(bb), len(bb):]
    r, k = linear_sum_assignment(-c)
    srt = np.sort(c, 1)
    return dict(score=score, order=k, matched=b[np.argsort(k)], r=c[r, k], best=(c.argmax(1) == k).sum(),
                second=srt[:, -2], c=c)


def edge_tests(x, g):
    t = S.two_sample_t(x, g)
    p = 2 * stats.t.sf(np.abs(t), len(g) - 2)
    return t, p, S.fdr(p)


def nbs_group(x, g, rng, sign, kinds=None, n_perm=5000, cov=None, null=None):
    """NBS of controls - patients (sign 1) or the reverse (-1), over the whole matrix or one block."""
    sel = np.arange(len(EDGES)) if kinds is None else np.flatnonzero(KIND == kinds)
    d = np.column_stack([1 - g, np.ones(len(g))] + ([] if cov is None else [cov]))
    return [(sel[c], pe, pi) for c, pe, pi in S.nbs(x[:, sel], d, 0, PAIRS[sel], N, rng, n_perm=n_perm, sign=sign, null=null)]


def nodes_of(c):
    return [n for i, n in enumerate(T.NODES) if (PAIRS[c] == i).any()]


def score_models(x, scores, g, alpha=0.0055):
    """p and slope sign of the FC term of score = b0 + b1 FC + b2 group under the readings G1 (FC entered
    first), G2 (adjusted for group) and G3 (no group term), and of the interaction. Arrays edges x scores."""
    n = len(g)
    out = {k: np.zeros((x.shape[1], scores.shape[1])) for k in
           ("G1", "G2", "G3", "int", "b1", "b_int", "r", "b1adj")}
    g = g.astype(float)
    for e in range(x.shape[1]):
        f = x[:, e]
        base = np.column_stack([np.ones(n), g])
        d = np.column_stack([np.ones(n), f, g])
        di = np.column_stack([d, f * g])
        rss = lambda m: ((scores - m @ np.linalg.pinv(m) @ scores) ** 2).sum(0)
        r0, rf, rg, rd, ri = [rss(m) for m in (np.ones((n, 1)), d[:, :2], base, d, di)]
        out["G1"][e] = stats.f.sf((r0 - rf) / (rd / (n - 3)), 1, n - 3)
        out["G2"][e] = stats.f.sf((rg - rd) / (rd / (n - 3)), 1, n - 3)
        out["G3"][e] = stats.f.sf((r0 - rf) / (rf / (n - 2)), 1, n - 2)
        out["int"][e] = stats.f.sf((rd - ri) / (ri / (n - 4)), 1, n - 4)
        out["b1"][e] = (np.linalg.pinv(d[:, :2]) @ scores)[1]
        out["b1adj"][e] = (np.linalg.pinv(d) @ scores)[1]
        out["b_int"][e] = (np.linalg.pinv(di) @ scores)[3]
        out["r"][e] = [np.corrcoef(f, scores[:, j])[0, 1] for j in range(scores.shape[1])]
    return out


def pairs_found(m, reading, alpha=0.0055):
    """{(edge, score): sign of the slope} of the pairs that pass."""
    b = m["b_int"] if reading == "int" else m["b1adj"] if reading == "G2" else m["b1"]
    return {(EDGES[e], T.SCORES[s]): int(np.sign(b[e, s])) for e, s in np.argwhere(m[reading] < alpha)}


def covariate_models(d, onset="onset", control="zero"):
    """The seven models of S3 Fig as covariate matrices (None for the plain one). Left hippocampus is
    ipsilateral in left TLE and in controls, right in right TLE, as in the flipped images."""
    pat = (d.Group == "Patient").values
    on = d["years.onset"].astype(float).values
    age = d.age.astype(float).values
    v = np.where(pat, on if onset == "onset" else age - on, 0.0 if control == "zero" else age)
    right = (d.TLEside == "Right-TLE").values
    le, ri = d["L.hipp Volume"].astype(float).values, d["R.hipp Volume"].astype(float).values
    vol = np.column_stack([np.where(right, ri, le), np.where(right, le, ri)])
    sex, mts = (d.gender == "F").astype(float).values, d.hasMTS.astype(float).values
    return {"group": None, "onset": v[:, None], "age+sex": np.column_stack([age, sex]), "MTS": mts[:, None],
            "volumes": vol, "onset+MTS": np.column_stack([v, mts]), "onset+volumes": np.column_stack([v, vol])}


def covariate_tests(x, g, cov):
    """p of the group term for each edge (subjects with a missing covariate left out), and n."""
    ok = np.ones(len(g), bool) if cov is None else np.isfinite(cov).all(1)
    d = np.column_stack([1 - g, np.ones(len(g))] + ([] if cov is None else [cov]))[ok]
    t, df = S.ols_t(x[ok], d, 0)
    return 2 * stats.t.sf(np.abs(t), df), t, ok


# ---------------------------------------------------------------- seed maps (Figure 6C)
_SCA = {}


def _sca_chunk(job):
    i, perms = job
    k, scale = _SCA["jobs"][i][:2]
    y = _SCA["data"][k]
    return i, S.null_maxima(np.arctanh(np.clip(y, -.9999, .9999)) if scale == "z" else y, _SCA["g"], _SCA["grid"], perms)


def seed_tests(maps, g, mask, jobs, procs=4, chunk=125):
    """The two-group test of randomise (TFCE, maximum over voxels) for each job (seed map, scale, random seed,
    permutations); maps is seed map -> subjects x voxels of `mask`. The first relabelling is the true one. Returns
    {job: (t, (p controls > TLE, p TLE > controls) per voxel, smallest p)}."""
    import multiprocessing as mp
    nei = S.neighbours(mask)
    n = len(g)
    todo = []
    for i, (_, _, sd, m) in enumerate(jobs):
        rng = np.random.default_rng(sd)
        perms = np.array([rng.permutation(n) for _ in range(m - 1)])
        todo += [(i, perms[a:a + chunk]) for a in range(0, m - 1, chunk)]
    _SCA.update(data=maps, g=g, grid=S.padded(mask), jobs=jobs)
    got = {i: [] for i in range(len(jobs))}
    with mp.get_context("fork").Pool(procs) as pool:
        for i, mx in pool.imap_unordered(_sca_chunk, todo):
            got[i].append(mx)
    out = {}
    for i, job in enumerate(jobs):
        y = maps[job[0]]
        y = np.arctanh(np.clip(y, -.9999, .9999)) if job[1] == "z" else y
        yc = (y - y.mean(0)).astype(np.float32)
        t = next(S.group_t(yc, (yc ** 2).sum(0), g[None]))
        p = []
        for j, u in enumerate((t, -t)):
            obs = S.tfce_map(u, nei)
            s = np.sort(np.r_[obs.max(), np.concatenate(got[i])[:, j]])
            p.append((len(s) - np.searchsorted(s, obs - 1e-9 * s[-1], side="left")) / len(s))
        out[job] = (t, p, [float(a.min()) for a in p])
    return out
