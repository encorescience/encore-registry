"""First-level model and group maps of the Sternberg task for the fajardo-valdez-2024 entry.

Model (criterion, "shared task method"): stage regressors for encoding, retention and retrieval with FSL's gamma
response, high-pass, 6 motion terms and the top 10 aCompCor components; retention is the contrast.

The dataset's events files give the three stages of each trial but not the number of digits or the response,
so the load regressors and the regressor of incorrect trials cannot be built. What that leaves of open
detail 5:
- D2 (load during retrieval): the load regressors then only split the retrieval response, so the retention
  estimate of the three-stage model stands in for it.
- D1 (load over the whole trial, rank deficiency solved by a pseudo-inverse): the null direction is the
  three stages minus the three loads. With no difference between loads the minimum-norm solution takes one
  sixth of the sum of the stage effects from each of them, so retention becomes 5/6 retention - 1/6 encoding
  - 1/6 retrieval. Computed as that contrast; the differences between loads are the part that is missing.
Smoothing: S1 6 mm, S2 5 mm. High-pass 100 s, with 128 s as a variant (open detail 6).
"""
import numpy as np
from scipy import stats

import tle_fmri as T
import tle_stats as S

CONS = {"D2": (0, 1, 0), "D1": (-1 / 6, 5 / 6, -1 / 6)}
MODELS = [("S1", 6, 100), ("S2", 5, 100), ("S1hp128", 6, 128)]


def design(events, n, motion, pcs, cutoff):
    """Design matrix; the three stage regressors first, each scaled so that its largest value is 1, which
    makes a coefficient the height of the response."""
    cols = []
    for k in ("Coding", "Retention", "Test"):
        e = events[events.trial_type == k]
        r = S.gamma_regressor(e.onset.values, e.duration.values, n)
        cols.append(r / r.max())
    x = np.column_stack(cols + [motion["par"], pcs, S.cosines(n, cutoff)])
    c = x[:, 3:] - x[:, 3:].mean(0)
    return np.column_stack([x[:, :3], c / c.std(0), np.ones(n)])


def task_measures(vox, grid, wm, csf, motion, tpl, events):
    """Percent signal change and its variance (contrasts x brain voxels) for each model."""
    n = vox.shape[1]
    inb = tpl["mask"][grid]
    hp = np.column_stack([np.ones(n), S.cosines(n, 128)])  # fMRIPrep filters at 128 s before aCompCor
    ts = vox[(wm | csf)[grid]]
    pcs = T.compcor(ts - (ts @ np.linalg.pinv(hp).T) @ hp.T, 10)
    out, mean = {}, vox[inb].mean(1)
    for name, fwhm, cutoff in MODELS:
        y = T.smooth(vox, grid, fwhm)[inb]
        base = np.maximum(y.mean(1), 0.1 * mean.mean())
        x = design(events, n, motion, pcs, cutoff)
        con = np.zeros((len(CONS), x.shape[1]))
        con[:, :3] = list(CONS.values())
        c, v = S.first_level(y, x, con)
        out[name] = (100 * c / base, 1e4 * v / base ** 2)
    out["cover"] = mean > 0.2 * np.percentile(mean, 75)
    return out


def t_contrast(y, x, k):
    """z of column k of x in voxelwise OLS."""
    t, df = S.ols_t(y, x, k)
    return S.t_to_z(t, df)


def task_subject(job):
    """Everything the group analyses need from one task run: (subject, files, flip on x)."""
    import io
    import pandas as pd
    sub, files, flip = job
    tpl = T._tpl()
    anat = T.anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0], tpl)
    wm, csf = T.tissue(anat, tpl, flip)
    stem = f"sub-{sub}/func/sub-{sub}_task-sternberg"
    events = pd.read_csv(io.BytesIO(T.get(files[stem + "_events.tsv"]["urls"][0])), sep="\t")
    vox, grid, motion = T.bold_to_mni(files[stem + "_bold.nii.gz"]["urls"][0],
                                      T.sidecar_times(files, sub, "sternberg"), anat, tpl, flip)
    return sub, dict(task_measures(vox, grid, wm, csf, motion, tpl, events), m=motion, r=anat["r_t1"])


# ---------------------------------------------------------------- group analyses
# Harvard-Oxford cortical labels (odd left, even right). Images are flipped for right TLE, so left is ipsilateral.
TEN = {"I. frontal pole": (1,), "C. frontal pole": (2,), "I. supramarginal": (37, 39), "C. supramarginal": (38, 40),
       "I. insula": (3,), "C. insula": (4,), "I. middle frontal": (7,), "C. middle frontal": (8,),
       "I. precentral": (13,), "juxtapositional/paracingulate": (51, 52, 55, 56)}
FIG5C = {"JLC": (51, 52), "I.PrG": (13,), "I.SMG": (37, 39), "C.SMG": (38, 40), "C.MFG": (8,), "C.FP": (2,),
         "I.FP": (1,), "C.INS": (4,), "I.INS": (3,)}
C_FO = (82,)
I_PARIETAL, C_PARIETAL = (35, 37, 39, 41), (36, 38, 40, 42)  # superior lobule, supramarginal (2), angular


def volume(x, mask):
    o = np.zeros(mask.shape, np.float32)
    o[mask] = x
    return o


def group_map(c, v, mask, x, con, thr=3.1):
    """FLAME 1 map, its GRF-significant clusters and their list."""
    z, b, r = S.flame1(c, v, x, np.asarray(con, float))
    d, _, fwhm = S.smoothness(r, mask)
    z = volume(z, mask)
    lab, cl = S.grf_clusters(z, mask, d, thr)
    return dict(z=z, lab=lab, clusters=cl, fwhm=fwhm * 2)


def peak(z, labels, atlas, mask, affine):
    """MNI coordinate and z of the highest voxel of z within an atlas region."""
    w = np.where(np.isin(atlas, labels) & mask, z, -np.inf)
    i = np.unravel_index(np.argmax(w), w.shape)
    return tuple(float(a) for a in T.nib.affines.apply_affine(affine, i)), float(w[i])


def roi_mean(c, xyz, mask, affine):
    """Mean over a 4 mm sphere for each subject (c: subjects x voxels of mask), and its voxel count."""
    s = T.sphere(xyz, affine, mask.shape)[mask]
    return (c[:, s].mean(1) if s.any() else np.full(len(c), np.nan)), int(s.sum())


def roi_coordinates(reading, zmap, repo, atlas, mask, affine):
    """Sphere centres under open detail 7: T1 maxima of this map, T2 of the repository's map, T3 Table 1. Table 1
    has no juxtapositional lobule and no contralateral middle frontal gyrus; T3 takes those two from T1."""
    out = {k: peak(repo if reading == "T2" else zmap, lb, atlas, mask, affine)[0] for k, lb in FIG5C.items()}
    if reading == "T3":
        out.update({k: T.ROIS[k] for k in FIG5C if k in T.ROIS})
    return {**out, "I.HIPP": T.ROIS["I.HIPP"], "C.HIPP": T.ROIS["C.HIPP"]}


def compare(vals, g):
    """Per ROI: group means, t and U tests, each with FDR over the ROIs."""
    k = list(vals)
    a = np.array([vals[i][g == 0].mean() for i in k])
    b = np.array([vals[i][g == 1].mean() for i in k])
    t = np.array([stats.ttest_ind(vals[i][g == 0], vals[i][g == 1]) for i in k])
    u = np.array([stats.mannwhitneyu(vals[i][g == 0], vals[i][g == 1]).pvalue for i in k])
    import pandas as pd
    return pd.DataFrame({"controls": a, "TLE": b, "t": t[:, 0], "p t": t[:, 1], "FDR t": S.fdr(t[:, 1]),
                         "p U": u, "FDR U": S.fdr(u)}, index=k)


def score_map(c, y, g, mask, term):
    """Voxelwise z of a score model on BOLD c: `glm` is the BOLD slope adjusted for group, `int` the slope in
    TLE minus the slope in controls. Smoothness from the residuals of BOLD on the same terms."""
    n = len(y)
    if term == "glm":
        x = np.column_stack([y - y.mean(), g, np.ones(n)])
        t, df = S.ols_t(c, x, 0)  # the partial t of BOLD on the score equals that of the score on BOLD
    else:
        x = np.column_stack([y - y.mean(), g, (y - y.mean()) * g, np.ones(n)])
        rss, sl, sx = 0, [], []
        for k in (0, 1):
            b, s = c[g == k] - c[g == k].mean(0), y[g == k] - y[g == k].mean()
            sxx = (b ** 2).sum(0)
            sl.append(s @ b / sxx)
            sx.append(1 / sxx)
            rss = rss + (s ** 2).sum() - (s @ b) ** 2 / sxx
        df = n - 4
        t = (sl[1] - sl[0]) / np.sqrt(rss / df * (sx[0] + sx[1]))
    r = c - x @ (np.linalg.pinv(x) @ c)
    d, _, _ = S.smoothness(r, mask)
    z = volume(S.t_to_z(t, df), mask)
    lab, cl = S.grf_clusters(z, mask, d)
    return z, lab, cl
