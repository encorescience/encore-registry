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
  - 1/6 retrieval. That holds for FEAT's regressors, which are boxcars of height 1 convolved with the response.
  `design` scales each to a largest value of 1, so `contrasts` carries the weights over to that scale, and
  `d1_check` compares them with the pseudo-inverse of the six-regressor model. The differences between loads
  are the part that is missing.
Smoothing: S1 6 mm, S2 5 mm. High-pass 100 s, with 128 s as a variant (open detail 6).
"""
import numpy as np
from scipy import stats

import tle_fmri as T
import tle_stats as S

CONS = ("D2", "D1")
STAGES = ("Coding", "Retention", "Test")
MODELS = [("S1", 6, 100), ("S2", 5, 100), ("S1hp128", 6, 128)]


def stage_regressors(events, n, shift=0.0):
    """Encoding, retention and retrieval as unit boxcars convolved with the gamma response; the events can be
    moved by `shift` seconds."""
    cols = []
    for k in STAGES:
        e = events[events.trial_type == k]
        cols.append(S.gamma_regressor(np.maximum(e.onset.values + shift, 0), e.duration.values, n))
    return np.column_stack(cols)


def contrasts(height):
    """Weights on the three height-scaled stage regressors: D2, D1, and encoding and retrieval alone. A
    coefficient of a regressor divided by its height h is h times that of the unscaled one, so the D1 weights w of
    the unscaled regressors become w / h, times the height of retention to give percent at the peak as D2 does."""
    d1 = np.array([-1, 5, -1]) / 6 / height * height[1]
    return np.array([(0, 1, 0), d1, (1, 0, 0), (0, 0, 1)], float)


def d1_check(events, n, rng):
    """Retention coefficient of a noise-free signal without load differences, from the pseudo-inverse of the six
    unscaled regressors (loads over the whole trial, drawn at random, four trials each) and from `contrasts`."""
    r = stage_regressors(events, n)
    on = events[events.trial_type == "Coding"].onset.values
    load = rng.permutation(np.repeat([0, 1, 2], len(on) // 3))
    end = events[events.trial_type == "Test"]
    dur = (end.onset + end.duration).values - on
    ld = np.column_stack([S.gamma_regressor(on[load == k], dur[load == k], n) for k in range(3)])
    y = r @ rng.normal(size=3) + 1
    six = np.linalg.pinv(np.column_stack([r, ld, np.ones(n)]), rcond=1e-3) @ y
    h = r.max(0)
    three = np.linalg.pinv(np.column_stack([r / h, np.ones(n)])) @ y
    return float(six[1] * h[1]), float(contrasts(h)[1] @ three[:3]), float(np.dot([-1 / 6, 5 / 6, -1 / 6], three[:3]))


def nuisance(n, motion, pcs, cutoff):
    c = np.column_stack([motion["par"], pcs, S.cosines(n, cutoff)])
    c = c - c.mean(0)
    return np.column_stack([c / c.std(0), np.ones(n)])


def design(events, n, motion, pcs, cutoff):
    """Design matrix and the heights of the stage regressors. They come first, each scaled so that its largest
    value is 1, which makes a coefficient the height of the response."""
    r = stage_regressors(events, n)
    h = r.max(0)
    return np.column_stack([r / h, nuisance(n, motion, pcs, cutoff)]), h


SHIFTS = np.arange(-12, 13)
CLOCK = {"visual (intracalcarine) with encoding + retrieval": ((47, 48), (0, 2)),
         "sensorimotor (pre- and postcentral) with retrieval": ((13, 14, 33, 34), (2,))}


def clock_check(vox, grid, tpl, events, motion, pcs):
    """Partial correlation of the mean signal of two regions with the stages that should drive them (digits are on
    the screen in encoding and retrieval, the button is pressed in retrieval), with the events moved by each of
    SHIFTS seconds (regions x shifts). If images and events share a clock it peaks near zero."""
    n = vox.shape[1]
    c = nuisance(n, motion, pcs, 100)
    clean = lambda y: y - c @ (np.linalg.pinv(c) @ y)
    out = np.zeros((len(CLOCK), len(SHIFTS)))
    for j, s in enumerate(SHIFTS):
        r = stage_regressors(events, n, s)
        for i, (lb, st) in enumerate(CLOCK.values()):
            y = vox[(np.isin(tpl["cort"], lb) & tpl["mask"])[grid]].mean(0)
            out[i, j] = np.corrcoef(clean(y), clean(r[:, list(st)].sum(1)))[0, 1]
    return out


def task_measures(vox, grid, wm, csf, motion, tpl, events):
    """Percent signal change and its variance (contrasts x brain voxels) for each model; encoding and retrieval
    alone are kept for the first model only."""
    n = vox.shape[1]
    inb = tpl["mask"][grid]
    hp = np.column_stack([np.ones(n), S.cosines(n, 128)])  # fMRIPrep filters at 128 s before aCompCor
    ts = vox[(wm | csf)[grid]]
    pcs = T.compcor(ts - (ts @ np.linalg.pinv(hp).T) @ hp.T, 10)
    out, mean = {}, vox[inb].mean(1)
    for name, fwhm, cutoff in MODELS:
        y = T.smooth(vox, grid, fwhm)[inb]
        base = np.maximum(y.mean(1), 0.1 * mean.mean())
        x, h = design(events, n, motion, pcs, cutoff)
        w = contrasts(h)[:4 if name == "S1" else 2]
        con = np.column_stack([w, np.zeros((len(w), x.shape[1] - 3))])
        c, v = S.first_level(y, x, con)
        out[name] = (100 * c / base, 1e4 * v / base ** 2)
    out["cover"] = mean > 0.2 * np.percentile(mean, 75)
    out["edge"] = mean == 0  # outside the slices, as opposed to a weak signal
    out["clock"], out["heights"] = clock_check(vox, grid, tpl, events, motion, pcs), h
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
    anat = T.anatomy(files[f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"]["urls"][0], tpl, keep=False)
    wm, csf = T.tissue(anat, tpl, flip)
    stem = f"sub-{sub}/func/sub-{sub}_task-sternberg"
    events = pd.read_csv(io.BytesIO(T.get(files[stem + "_events.tsv"]["urls"][0])), sep="\t")
    vox, grid, motion = T.bold_to_mni(files[stem + "_bold.nii.gz"]["urls"][0],
                                      T.sidecar_times(files, sub, "sternberg"), anat, tpl, flip)
    return sub, dict(task_measures(vox, grid, wm, csf, motion, tpl, events), m=motion, r=anat["r_t1"], hipp=anat["hipp"],
                     fit=T.epi_check(vox, grid, anat, tpl, flip))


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
    """Voxelwise z of a score model on BOLD c: `glm` is the BOLD slope adjusted for group (reading G2), `glm1` BOLD
    entered before group (G1, sequential F with the sign of the slope), `int` the slope in TLE minus the slope in
    controls. Smoothness from the residuals of BOLD on the same terms."""
    n = len(y)
    if term == "glm":
        x = np.column_stack([y - y.mean(), g, np.ones(n)])
        t, df = S.ols_t(c, x, 0)  # the partial t of BOLD on the score equals that of the score on BOLD
    elif term == "glm1":
        x = np.column_stack([y - y.mean(), g, np.ones(n)])
        b, s, df = c - c.mean(0), y - y.mean(), n - 3
        share = (s @ b) ** 2 / (b ** 2).sum(0)           # sum of squares that BOLD takes when entered first
        tg, _ = S.ols_t(c, x, 0)
        q = np.column_stack([g, np.ones(n)])
        r0 = ((s - q @ (np.linalg.pinv(q) @ s)) ** 2).sum()
        t = np.sign(s @ b) * np.sqrt(share / (r0 / (1 + tg ** 2 / df) / df))  # residual of the full model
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
