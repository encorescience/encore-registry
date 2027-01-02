"""Group analyses of the fMRI data: regions, matching of clusters to printed peaks, subject-specific ROI values.

O10 in the claims file gives two rules for when a new cluster is the paper's: (a) its voxels include the
printed peak, (b) its peak lies within 8 mm of the printed one. Regions named without coordinates are read
from the Harvard-Oxford atlas on the template grid (TemplateFlow, atlas-HOCPAL, 25% threshold), with the
groupings of GROUPS, a choice of this attempt.
"""
import io

import numpy as np
import pandas as pd
from scipy import stats

import geomfmri as gf
import geomstats as gs

GROUPS = {   # Harvard-Oxford regions that stand for the region names of the paper
    "ventral occipito-temporal": ["Temporal Occipital Fusiform Cortex", "Occipital Fusiform Gyrus", "Lingual Gyrus",
                                  "Inferior Temporal Gyrus, temporooccipital part", "Lateral Occipital Cortex, inferior division",
                                  "Temporal Fusiform Cortex, posterior division"],
    "occipito-parietal": ["Lateral Occipital Cortex, superior division", "Superior Parietal Lobule", "Supramarginal Gyrus, anterior division",
                          "Supramarginal Gyrus, posterior division", "Angular Gyrus"],
    "intraparietal": ["Superior Parietal Lobule", "Supramarginal Gyrus, anterior division", "Supramarginal Gyrus, posterior division", "Angular Gyrus",
                      "Lateral Occipital Cortex, superior division"],
    "lateral occipital": ["Lateral Occipital Cortex, superior division", "Lateral Occipital Cortex, inferior division", "Occipital Pole"],
    "visual": ["Lateral Occipital Cortex, superior division", "Lateral Occipital Cortex, inferior division", "Occipital Pole", "Intracalcarine Cortex",
               "Supracalcarine Cortex", "Cuneal Cortex", "Lingual Gyrus", "Occipital Fusiform Gyrus"],
    "middle frontal": ["Middle Frontal Gyrus"],
    "anterior insula": ["Insular Cortex"],
    "anterior cingulate": ["Cingulate Gyrus, anterior division", "Paracingulate Gyrus", "Juxtapositional Lobule Cortex"],
    "posterior cingulate": ["Cingulate Gyrus, posterior division", "Precuneus Cortex"],
    "superior prefrontal": ["Superior Frontal Gyrus", "Juxtapositional Lobule Cortex", "Paracingulate Gyrus"],
    "dorsolateral prefrontal": ["Middle Frontal Gyrus", "Inferior Frontal Gyrus, pars triangularis", "Inferior Frontal Gyrus, pars opercularis"],
    "calcarine": ["Intracalcarine Cortex", "Supracalcarine Cortex"],
    "premotor": ["Precentral Gyrus", "Superior Frontal Gyrus", "Middle Frontal Gyrus", "Inferior Frontal Gyrus, pars opercularis"],
    "ventromedial prefrontal": ["Frontal Medial Cortex", "Subcallosal Cortex", "Paracingulate Gyrus", "Frontal Pole", "Cingulate Gyrus, anterior division"],
}


class Atlas:
    """Regions over the voxels of the template brain mask."""

    def __init__(self, tpl):
        t = pd.read_csv(io.BytesIO(gf.fetch(gf.TPL.replace("_res-02_", "_") + "atlas-HOCPAL_dseg.tsv")), sep="\t")
        self.name = dict(zip(t.iloc[:, 0], t.iloc[:, 1]))
        self.mask = tpl["brain"]
        self.lab = tpl["ho"][self.mask].astype(int)
        ijk = np.array(np.nonzero(self.mask)).T
        self.xyz = ijk * 2 + gf.AFF[:3, 3]
        self.num = {tuple(v): k for k, v in enumerate(ijk)}

    def voxel(self, p):
        """Index of the voxel at a printed coordinate, or -1 outside the mask."""
        return self.num.get(tuple(np.round((np.asarray(p) - gf.AFF[:3, 3]) / 2).astype(int)), -1)

    def sphere(self, p, r=8.0):
        return np.linalg.norm(self.xyz - np.asarray(p), axis=1) <= r

    def region(self, group, side=None):
        """Voxels of a region group. side: 'L', 'R' or None. Premotor cortex is the part between y = -20 and 25,
        anterior insula the part in front of y = 0, ventromedial prefrontal the part below z = 5 within 20 mm of
        the midline and in front of y = 20."""
        ids = [k for k, n in self.name.items() if n.split(" ", 1)[1] in GROUPS[group] and (side is None or n[0] == side)]
        v = np.isin(self.lab, ids)
        x, y, z = self.xyz.T
        if group == "premotor":
            v &= (y > -20) & (y < 25) & (z > 20)
        if group == "anterior insula":
            v &= y > 0
        if group == "ventromedial prefrontal":
            v &= (np.abs(x) < 20) & (z < 5) & (y > 20)
        return v

    def describe(self, vox, top=3):
        """The regions that hold most of a cluster, with their shares."""
        c = pd.Series(self.lab[vox]).value_counts(normalize=True)
        return "; ".join(f"{self.name.get(k, 'unlabelled')} {v:.0%}" for k, v in c.head(top).items())


def cluster_tests(M, mask, seeds, two_sided, key):
    """Smoothing and the cluster test of one group map under several seeds; the maps are kept for the first only."""
    X = gs.smooth_maps(M, mask)
    out = {key + (k,): gs.cluster_test(X, mask, s, two_sided=two_sided) for k, s in enumerate(seeds)}
    for k, r in out.items():
        if k[-1]:
            r.pop("t"), r.pop("z"), r.pop("lab")
    return out


def significant(res, stat="t", alpha=0.05, sign=None):
    """Voxels of the significant clusters under reading O1 stat."""
    T = res["table"]
    k = T[(T["p_" + stat] < alpha) & ((T.sign == sign) if sign else True)].label
    return np.isin(res["lab"], k.values)


def match(res, atlas, peak, sign, rule, stat="t", alpha=0.05, max_mm=8.0):
    """The cluster that corresponds to a printed peak by rule 'a' or 'b' of O10, or None."""
    T = res["table"]
    T = T[(T.sign == sign) & (T["p_" + stat] < alpha)]
    if rule == "a":
        v = atlas.voxel(peak)
        T = T[T.label == (res["lab"][v] if v >= 0 else -1)]
    else:
        d = np.linalg.norm(T[["x", "y", "z"]].values - np.asarray(peak), axis=1)
        T = T[d <= max_mm]
    return None if len(T) == 0 else T.iloc[0]


def near(res, atlas, peak, sign, mm=8.0):
    """For ROI analyses: the cluster at voxel p < 0.001, whatever its corrected p, that comes nearest to a printed
    peak, and the distance of its nearest voxel. Returns None beyond mm."""
    T = res["table"]
    lab = np.where(np.isin(res["lab"], T[T.sign == sign].label.values), res["lab"], 0)
    v = np.flatnonzero(lab)
    d = np.linalg.norm(atlas.xyz[v] - np.asarray(peak), axis=1)
    k = T[T.label.isin(np.unique(lab[v[d <= mm]]))]
    if len(k) == 0:
        return None, float(d.min()) if len(d) else np.inf
    k = k.sort_values("cm3", ascending=False).iloc[0]
    return k, float(d[lab[v] == k.label].min())


def roi_values(P, vox, con, sign, task="category", ref="category", how="top"):
    """M6 for each participant: conditions' mean betas in a cluster. how 'top': the 10% of voxels with the
    strongest z of the contrast `con` in one run (lowest for a negative cluster), betas from the other runs,
    averaged over the choice of run; 'mean': all voxels of the cluster, all runs (O5b). Voxels chosen in the
    localizer and read in the intruder task (ref differs from task) pair run r of one with the runs other than r
    of the other, as the code does."""
    out = {}
    for p in P:
        B = [b[:, vox].astype(float) for b in p["beta"][task]]
        Z = [z[con][vox].astype(float) for z in p["runz"][ref]]
        if how == "mean":
            if B:
                out[p["sub"]] = np.nanmean([np.nanmean(b, 1) for b in B], 0)
            continue
        vals = []
        for r in range(min(len(B), len(Z))):
            i = Z[r] > np.nanpercentile(Z[r], 90) if sign > 0 else Z[r] < np.nanpercentile(Z[r], 10)
            vals += [np.nanmean(B[o][:, i], 1) for o in range(len(B)) if o != r]
        if vals:
            out[p["sub"]] = np.mean(vals, 0)
    cols = gf.CATS[:-1] if task == "category" else gf.SHAPES
    return pd.DataFrame.from_dict(out, orient="index", columns=cols)


def group(df):
    return df[df.index < "sub-300"], df[df.index > "sub-300"]


def ttest(v, alternative="greater"):
    v = np.asarray(v, float)
    r = stats.ttest_1samp(v, 0, alternative=alternative)
    return float(np.mean(v)), float(r.statistic), float(r.pvalue)


def slope_test(df):
    """Fixed effect of the online error rate on ROI values in `value ~ model + (model | subject)` (beta_plot.R).
    Every participant has one value per shape, so the estimate is the mean of the participants' own slopes and
    its test, with Satterthwaite's or Kenward and Roger's degrees of freedom, a t-test across participants."""
    x = np.array([gf.ONLINE[s] for s in df.columns]); df = df.dropna()   # a region outside a participant's slab
    b = np.polyfit(x, df.values.T, 1)[0]
    r = stats.ttest_1samp(b, 0)
    return float(b.mean()), float(r.statistic), float(r.pvalue), b
