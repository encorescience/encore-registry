"""Group tests of the fMRI claims of Al Roumi et al. (2023), on what fmri.reduce_participant returns.

"Methods" is the paper, "criterion" the claim's criterion in claims/roumi-2023.yaml. SPM12 is replaced by
the formulas it documents: the within-subject analysis of variance with pooled error, and the cluster
p-values of random field theory (Friston et al., 1994) with a false discovery rate over clusters. SPM's
correction for unequal variances and correlated errors between conditions is not made (a deviation); the
test on one slope per participant, which needs no such correction, is given beside it.
"""

import hashlib
import io
import re
import tarfile
import urllib.request
import warnings

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import interpolate, ndimage, special, stats

import behaviour as bh
from fmri import COMPLEXITY, GRID, ORDER, SPHERES, TR, apply, sphere

ROIS = list(SPHERES)
WEIGHTS = COMPLEXITY - COMPLEXITY.mean()


def condition_maps(result, kind):
    """Sequences x voxels: a participant's coefficients, averaged over the two mini-sessions of each."""
    seq = np.array([q["seq"] for q in result["info"]])
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        return np.stack([np.nanmean(result["betas"][kind][: len(seq)][seq == s], 0) for s in range(10)])


# ---------------------------------------------------------------- whole brain


def anova(x):
    """t map of the linear contrast on complexity in a participants x sequences x voxels analysis of
    variance with participants as blocks (Methods, General linear model), its degrees of freedom, and the
    residuals."""
    n, k = x.shape[:2]
    r = x - x.mean(1, keepdims=True) - x.mean(0) + x.mean((0, 1))
    df = (n - 1) * (k - 1)
    var = (r**2).sum((0, 1)) / df
    t = np.tensordot(WEIGHTS, x.mean(0), 1) / np.sqrt(var * (WEIGHTS**2).sum() / n)
    return t, df, r.reshape(n * k, -1)


def one_sample(x):
    r = x - x.mean(0)
    n = len(x)
    return x.mean(0) / np.sqrt((r**2).sum(0) / (n - 1) / n), n - 1, r


def smoothness(residuals, mask):
    """Full width at half maximum of the residual field, in voxels along each axis (Worsley's estimate)."""
    u = residuals / np.sqrt((residuals**2).sum(0))
    slopes = np.zeros(3)
    for row in u:
        v = np.full(mask.shape, np.nan)
        v[mask] = row
        for a in range(3):
            slopes[a] += np.nanmean(np.diff(v, axis=a) ** 2)
    return np.sqrt(4 * np.log(2) / slopes)


def clusters(t, df, fwhm, mask, level=0.001, q=0.05):
    """Clusters of the positive tail: voxel-wise p < 0.001, cluster-wise p < 0.05 with false discovery
    rate (Methods). Returns the labelled volume of the clusters that pass, and one row for each."""
    u = stats.t.isf(level, df)
    volume = np.zeros(mask.shape)
    volume[mask] = t
    label, n = ndimage.label(volume > u, ndimage.generate_binary_structure(3, 2))  # SPM's 18 neighbours
    if not n:
        return label, pd.DataFrame(columns=["k", "p", "t", "ijk", "id"])
    size = np.bincount(label.ravel())[1:]
    density = (4 * np.log(2)) ** 1.5 / (2 * np.pi) ** 2 * (1 + u**2 / df) ** (-(df - 1) / 2) * ((df - 1) / df * u**2 - 1)
    expected = level / density  # mean size of a cluster, in resels
    p = np.exp(-((special.gamma(2.5) / expected) ** (2 / 3)) * (size / np.prod(fwhm)) ** (2 / 3))
    order = np.argsort(p)
    passed = np.where(p[order] <= q * np.arange(1, n + 1) / n)[0]
    good = order[: passed[-1] + 1] if len(passed) else []
    keep = np.zeros_like(label)
    rows = []
    for new, c in enumerate(sorted(good, key=lambda c: -size[c]), 1):
        keep[label == c + 1] = new
        peak = np.unravel_index(np.where(label == c + 1, volume, -np.inf).argmax(), mask.shape)
        rows.append({"k": int(size[c]), "p": float(p[c]), "t": float(volume[peak]), "ijk": peak, "id": new})
    return keep, pd.DataFrame(rows, columns=["k", "p", "t", "ijk", "id"])


def network(x, mask):
    """Positive and negative clusters of the effect of complexity: {1: (labels, table), -1: ...}, t, df."""
    t, df, r = anova(x)
    fwhm = smoothness(r, mask)
    return {s: clusters(s * t, df, fwhm, mask) for s in (1, -1)} | {"t": t, "df": df, "fwhm": fwhm * GRID}


def contrast_network(x, mask):
    """The same for one map per participant (the localizer)."""
    t, df, r = one_sample(x)
    return clusters(t, df, smoothness(r, mask), mask)


AAL = ("https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz",
       "1a2817b2745ceae8e92f97a82b8a8390965d8b636dd890348de7c908da18975b")  # address, sha256 of the file


def atlas(tpl):
    """The AAL label of each voxel of the analysis grid (0 outside), and the names. The atlas is the one
    the criteria name for their reading (b); the file is checked against its sha256."""
    data = urllib.request.urlopen(AAL[0], timeout=120).read()
    assert hashlib.sha256(data).hexdigest() == AAL[1]
    with tarfile.open(fileobj=io.BytesIO(data)) as t:
        xml = t.extractfile("aal/atlas/AAL.xml").read().decode("latin1")
        image = nib.Nifti1Image.from_bytes(t.extractfile("aal/atlas/AAL.nii").read())
    names = {n: int(i) for i, n in re.findall(r"<index>(\d+)</index>\s*<name>([^<]+)</name>", xml)}
    out = np.zeros(tpl["mask"].shape, int)
    out[tpl["mask"]] = ndimage.map_coordinates(np.asarray(image.dataobj), apply(np.linalg.inv(image.affine), tpl["xyz"]).T, order=0)
    return out, names


def look(label, spec, tpl, aal):
    """Whether each region is found under the criteria's two readings: (a) a significant cluster includes a
    reported peak; (b) a significant cluster has voxels in the region of the AAL atlas. Also (a) within
    5 mm, which no reading allows. `spec`: {region: (atlas names, peaks)}."""
    regions, names = aal
    rows = []
    for region, (parts, peaks) in spec.items():
        n = int(np.isin(regions[label > 0], [names[p] for p in parts]).sum())
        a, wide = [any(near(label, tpl["affine"], p, d) for p in peaks) if peaks else np.nan for d in (0, 5)]
        rows.append({"region": region, "(a) peak in cluster": a, "peak within 5 mm": wide, "(b) voxels in AAL region": n})
    return pd.DataFrame(rows).set_index("region")


def near(label, affine, peak, reach):
    """Whether a cluster has a voxel within `reach` mm of a point (0: the voxel that holds it)."""
    ijk = (np.asarray(peak, float) - affine[:3, 3]) / GRID
    if reach == 0:
        i = tuple(np.round(ijk).astype(int))
        return bool(label[i] > 0)
    at = np.argwhere(label > 0)
    return bool(len(at) and np.sqrt(((at - ijk) ** 2).sum(1)).min() * GRID <= reach)


def describe(table, affine):
    out = table.copy()
    out["cm3"] = (out.k * GRID**3 / 1000).round(1)
    out["peak"] = [tuple((affine[:3, 3] + GRID * np.array(q)).astype(int).tolist()) for q in out.ijk]
    return out[["k", "cm3", "p", "t", "peak"]].round(4)


# ---------------------------------------------------------------- regions of interest


def slope_map(b, seq):
    """Contrast on complexity over the sequences of one half of the mini-sessions."""
    ok = ~np.isnan(b[:, 0])
    w = COMPLEXITY[seq[ok]] - COMPLEXITY[seq[ok]].mean()
    return w @ b[ok]


def choose(result, xyz):
    """The voxels of each region: the 20% highest in the sphere for the complexity contrast during
    habituation, from the mini-sessions that start with A (0) or with B (1) (Methods)."""
    seq = np.array([q["seq"] for q in result["info"]])
    first = np.array([q["first"] for q in result["info"]])
    out = {}
    for half in (0, 1):
        m = slope_map(result["betas"]["hab"][: len(seq)][first == half], seq[first == half])
        for name, centre in SPHERES.items():
            at = sphere(xyz, centre)
            out[name, half] = at[np.argsort(-m[at], kind="stable")[: int(round(0.2 * len(at)))]]
    return out


def region_values(result, xyz, kinds=("hab", "test", "dev", "hit")):
    """Cross-validated values: voxels from one half, coefficients from the other, averaged."""
    chosen = choose(result, xyz)
    rows = []
    for name in ROIS:
        for kind in kinds:
            v = np.full((10, 2), np.nan)
            for i, q in enumerate(result["info"]):
                v[q["seq"], q["first"]] = result["betas"][kind][i][chosen[name, 1 - q["first"]]].mean()
            for s in range(10):
                if not np.isnan(v[s]).all():
                    rows.append({"subject": result["subject"], "roi": name, "kind": kind, "seq": ORDER[s], "lot": COMPLEXITY[s], "y": np.nanmean(v[s])})
    return rows


def linear(d, term="lot"):
    """Effect of a predictor with a random intercept (a), and with a random slope as well (b), for which
    balanced data give the t-test on one slope per participant: estimate, t, degrees of freedom, p."""
    f = bh.Mixed(d, "y", [term], reml=True)
    df = len(d) - d.subject.nunique() - 1
    a = (f.beta[term], f.t[term], df, 2 * stats.t.sf(abs(f.t[term]), df))
    s = np.array([stats.linregress(v[term], v.y).slope for _, v in d.groupby("subject")])
    t = stats.ttest_1samp(s, 0)
    return a, (s.mean(), t.statistic, len(s) - 1, t.pvalue)


def quadratic(d):
    """The quadratic term added to the model, with a random intercept (a), and with a random slope for
    complexity as well (b), by taking each participant's line out first."""
    d = d.assign(lot2=(d.lot - COMPLEXITY.mean()) ** 2)
    f = bh.Mixed(d, "y", ["lot", "lot2"], reml=True)
    df = len(d) - d.subject.nunique() - 2
    a = (f.beta["lot2"], f.t["lot2"], df, 2 * stats.t.sf(abs(f.t["lot2"]), df))
    x, y = [], []
    for _, v in d.groupby("subject"):
        line = np.column_stack([np.ones(len(v)), v.lot])
        out = np.eye(len(v)) - line @ np.linalg.pinv(line)
        x.append(out @ v.lot2.to_numpy()), y.append(out @ v.y.to_numpy())
    x, y = np.concatenate(x), np.concatenate(y)
    b, df = x @ y / (x @ x), len(d) - 2 * d.subject.nunique() - 1
    t = b / np.sqrt(((y - b * x) ** 2).sum() / df / (x @ x))
    return a, (b, t, df, 2 * stats.t.sf(abs(t), df))


# ---------------------------------------------------------------- time courses

AXIS = np.arange(-6, 155.01, 0.5)  # s from the first sound of the mini-session


def time_courses(result, xyz, starts):
    """Regions x sequences x time: the signal of the cross-validated voxels over a mini-session.

    Each of the five blocks gives -6 to 32 s about its first trial, read with a cubic spline; the parts
    are laid at the mean block onsets (`starts`) and averaged where they overlap; the mean of the 6 s
    before the first trial is taken off (Methods).
    """
    chosen = choose(result, xyz)
    column = {v: i for i, v in enumerate(result["spheres"])}
    total, count = np.zeros((9, 10, len(AXIS))), np.zeros((9, 10, len(AXIS)))
    runs = sorted({q["run"] for q in result["info"]})
    for q in result["info"]:
        y = result["courses"][runs.index(q["run"])]
        if q["end"] > len(y) * TR:
            continue
        for r, name in enumerate(ROIS):
            v = y[:, [column[c] for c in chosen[name, 1 - q["first"]]]].mean(1)
            curve = interpolate.CubicSpline(np.arange(len(v)) * TR, v)
            parts, seen = np.zeros(len(AXIS)), np.zeros(len(AXIS))
            for onset, start in zip(q["onsets"], starts):
                at = (AXIS >= start - 6) & (AXIS <= start + 32) & (AXIS - start + onset >= 0) & (AXIS - start + onset <= (len(v) - 1) * TR)
                parts[at] += curve(AXIS[at] - start + onset)
                seen[at] += 1
            m = parts / np.where(seen, seen, np.nan)
            m -= np.nanmean(m[AXIS <= 0])
            ok = ~np.isnan(m)
            total[r, q["seq"], ok] += m[ok]
            count[r, q["seq"], ok] += 1
    return total / np.where(count, count, np.nan)
