"""Loading and measures for Figshare 22312216 (Scarano et al. 2023): stinging assay, EAG, calcium imaging.

Where each parameter comes from:
- stinging model (odour group fixed; hive and dummy random; pairwise comparisons; Benjamini-Hochberg):
  Methods, Behavioural experiments, Data analysis. Binomial family with logit link: standard for one yes or
  no per trial, as the claims file says.
- normalization and Friedman/Dunn tests of the EAG: Methods, EAG, Data analysis; Figure 2 legend.
- stimulus frames 31 to 60 of the imaging traces: the deposit's README ("stimulus (frames 31-60)"), at the
  paper's 10.1 Hz the 3 s stimulus of the Methods.
"""
import io
import itertools

import fsspec
import numpy as np
import pandas as pd
from scipy import optimize, stats

ARTICLE, VERSION = "22312216", "1"   # figshare:22312216/1, DOI 10.25377/sussex.22312216.v1
API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{VERSION}"
FILES = {  # name: (file id, MD5 as listed by the archive)
    "Bee_Aggression_Behaviour.csv": (39730576, "7ffffe15090c1514ae23d98432aa38ba"),
    "Bee_EAG_Data.csv": (39730579, "581728072e85ef5b6ff6beea3e269ff2"),
    "Bee_AL_Calcium_imaging.csv": (39730582, "8cfdf7deca9759d8c1979bbc802eb04d"),
    "README.txt": (39730600, "d1e29748975503f8bcc210ec0a447cd5"),
}
GROUPS = ["Control", "Geosmin6", "Geosmin3", "IAA", "IAAGeo6", "IAAGeo3"]
PRINTED_PAIRS = [("IAA", "Control"), ("IAAGeo6", "IAA"), ("IAAGeo6", "Control"), ("IAAGeo3", "IAA"),
                 ("IAAGeo3", "Control")]    # the pairs whose p-value the Results print
GEO_LEVELS = ["0", "1e-6", "1e-5", "1e-4", "1e-3"]
# Results, Projection neuron responses, paragraph 2
TONIC, PHASIC, INHIBITED = [19, 28, 36], [25, 29, 35, 49], [42, 48, 60]
PAPER_GLOMERULI = [17, 18, 19, 23, 25, 28, 29, 33, 35, 36, 37, 38, 42, 43, 47, 48, 49, 52, 60]
FRAMES = [f"Frame_{i}" for i in range(1, 92)]


def read(name):
    """One file of the pinned version, read into memory."""
    url = f"https://ndownloader.figshare.com/files/{FILES[name][0]}"
    with fsspec.open(url, block_size=2 ** 20) as f:
        return f.read()


def load_stinging():
    d = pd.read_csv(io.BytesIO(read("Bee_Aggression_Behaviour.csv")))
    d["date"] = pd.to_datetime(d.Day, dayfirst=True)
    d["sting"] = d["b.sting"]
    # days on which all six odour groups were tested
    d["balanced_day"] = d.groupby("date").Group.transform("nunique") == 6
    return d


def load_eag():
    """Bees x 15 stimuli in microvolts, in the file's column order, and an array bees x IAA level x geosmin."""
    d = pd.read_csv(io.BytesIO(read("Bee_EAG_Data.csv"))).rename(columns=lambda c: c.strip())
    d = d.set_index("Bee") * 1e6      # volts (README) to microvolts
    return d, d.values.reshape(len(d), 3, 5)


def load_imaging():
    return pd.read_csv(io.BytesIO(read("Bee_AL_Calcium_imaging.csv")))


def bh(p):
    """Benjamini-Hochberg adjusted p-values."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = np.minimum.accumulate((p[o] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    out = np.empty(len(p))
    out[o] = np.minimum(q, 1)
    return out


def sting_model(d, random=True):
    """Binomial logit model of stinging with a mean per odour group and, if random, normal intercepts for
    hive and dummy. For given standard deviations the coefficients are the joint mode; the deviations
    maximize the Laplace approximation of the likelihood (as lme4's glmer with nAGQ = 0).
    Returns the group logits, their covariance and the two standard deviations."""
    y = d.sting.values.astype(float)
    X = np.column_stack([(d.Group == g).astype(float) for g in GROUPS])
    hives, dummies = sorted(d.Hive.unique()), sorted(d.Dummy.unique())
    Z = np.column_stack([d.Hive == h for h in hives] + [d.Dummy == h for h in dummies]).astype(float)
    p, q = X.shape[1], Z.shape[1]
    P = np.diag(np.r_[np.zeros(p), np.ones(q)])

    def mode(sd):
        W = np.column_stack([X, Z * np.r_[np.full(len(hives), sd[0]), np.full(len(dummies), sd[1])]])
        b = np.zeros(p + q)
        for _ in range(100):
            m = 1 / (1 + np.exp(-W @ b))
            H = W.T @ (W * (m * (1 - m))[:, None]) + P
            step = np.linalg.solve(H, W.T @ (y - m) - P @ b)
            b += step
            if np.abs(step).max() < 1e-10:
                break
        eta = W @ b
        ll = (y * eta - np.logaddexp(0, eta)).sum() - 0.5 * (b[p:] ** 2).sum() - 0.5 * np.linalg.slogdet(H[p:, p:])[1]
        return b, H, ll

    sd = np.zeros(2)
    if random:
        fits = [optimize.minimize(lambda s: -mode(np.abs(s))[2], x0, method="Nelder-Mead")
                for x0 in ([0.5, 0.5], [0.1, 0.1], [1.0, 0.1])]
        sd = np.abs(min(fits, key=lambda r: r.fun).x)
    b, H, _ = mode(sd)
    return b[:p], np.linalg.inv(H)[:p, :p], sd


def sting_pairs(d, random=True):
    """All 15 pairwise comparisons, with Wald z, uncorrected p (normal and t with 47 df, the paper's
    printed df) and the p under the claims file's FDR readings: all 15 pairs, the five printed pairs."""
    b, V, sd = sting_model(d, random)
    rows = []
    for i, j in itertools.combinations(range(6), 2):
        z = (b[j] - b[i]) / np.sqrt(V[i, i] + V[j, j] - 2 * V[i, j])
        rows.append({"group": GROUPS[j], "versus": GROUPS[i], "z": z, "p_raw": 2 * stats.norm.sf(abs(z)),
                     "p_t47": 2 * stats.t.sf(abs(z), 47)})
    t = pd.DataFrame(rows)
    t["p_fdr15"] = bh(t.p_raw)
    printed = [(g, v) in PRINTED_PAIRS for g, v in zip(t.group, t.versus)]
    t["p_fdr5"] = np.nan
    t.loc[printed, "p_fdr5"] = bh(t.p_raw[printed])
    return t.set_index(["group", "versus"]), sd


def dunn(m):
    """Friedman test over the columns of m (bees x stimuli) and Dunn's comparisons of each column with the
    first, with ranks within bee and p multiplied by the number of comparisons."""
    n, k = m.shape
    r = np.apply_along_axis(stats.rankdata, 1, m).mean(0)
    z = (r[1:] - r[0]) / np.sqrt(k * (k + 1) / (6 * n))
    p = np.minimum(1, 2 * stats.norm.sf(np.abs(z)) * (k - 1))
    return stats.friedmanchisquare(*m.T).pvalue, z, p


def rm_bonferroni(m):
    """Repeated-measures ANOVA's comparisons of each column with the first, with the ANOVA's error term, and
    Bonferroni correction (the Methods' first test; Supplementary Fig. 1a to 1c)."""
    n, k = m.shape
    e = m - m.mean(1, keepdims=True) - m.mean(0) + m.mean()
    df = (n - 1) * (k - 1)
    t = (m[:, 1:].mean(0) - m[:, 0].mean()) / np.sqrt(2 * (e ** 2).sum() / df / n)
    return t, np.minimum(1, 2 * stats.t.sf(np.abs(t), df) * (k - 1))


def responses(img, first=31, last=60):
    """Mean dF/F (%) over the frames first to last: one row per bee and glomerulus, one column per odour."""
    v = img[["Bee_id", "Glo_id", "Odour"]].assign(r=img[[f"Frame_{i}" for i in range(first, last + 1)]].mean(axis=1))
    return v.pivot(index=["Bee_id", "Glo_id"], columns="Odour", values="r")


def mean_curves(img):
    """Mean over bees of the response curve, per odour and glomerulus."""
    return img.groupby(["Odour", "Glo_id"])[FRAMES].mean()


def paired(diff, glomeruli=PAPER_GLOMERULI):
    """One-sample t-test of a per-bee difference in each glomerulus."""
    rows = {}
    for g in glomeruli:
        x = diff.xs(g, level="Glo_id").dropna()
        t = stats.ttest_1samp(x, 0)
        rows[g] = {"bees": len(x), "mean_diff": x.mean(), "t": t.statistic, "p_raw": t.pvalue}
    return pd.DataFrame(rows).T


COMPARISONS = [("Geo6", "Geo3"), ("IAA", "IAA-Geo6"), ("IAA", "IAA-Geo3"), ("IAA-Geo6", "IAA-Geo3")]


def imaging_tests(resp, glomeruli=PAPER_GLOMERULI):
    """The four paired comparisons, with BH within a comparison and over all four."""
    out = {}
    for a, b in COMPARISONS:
        t = paired(resp[a] - resp[b], glomeruli)
        t["p_fdr_comparison"] = bh(t.p_raw)
        out[f"{a} - {b}"] = t
    t = pd.concat(out, names=["comparison", "glomerulus"])
    t["p_fdr_all"] = bh(t.p_raw)
    return t
