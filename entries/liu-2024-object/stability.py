"""Loading and measures for Liu, Ayzenberg & Lourenco (2024), Sci Rep 14:1701, on OSF:q4yce.

Every file is streamed from OSF at the version pinned below and checked against its SHA-256;
nothing is written to disk. Where a parameter comes from is said beside it:

- "claims": the claim's criterion in claims/liu-2024-object.yaml (which cites the paper);
- "paper": a passage of the paper, quoted or cited (protocol, author step 1.6);
- "code": the paper's own scripts on OSF (Computational data/Computational_script.py, the .Rmd
  files under Analytical scripts/);
- "assumption": a choice the paper leaves open, said why;
- "standard": a detail that cannot change a result.
"""
from __future__ import annotations

import hashlib
import io
import zlib

import fsspec
import numpy as np
import pandas as pd
from scipy import stats
from scipy.special import expit
from sklearn import svm

PAPER_KEY = "liu-2024-object"
OSF_GUID = "q4yce"
# date_modified of the project when the registry's target list was built; OSF does not version a
# project as a whole, so the files are pinned one by one below (docs/archives/osf.md).
PUBLISHED_VERSION = "2026-02-15T05:11:40.599639"

# path: (download address, version, size in bytes, sha256), from targets/osf.json.
FILES = {
    "Raw data/human_data_full.csv": ("https://osf.io/download/sc7mh/", 1, 1399782, "b424a2fafb9396a92e9d47e89366ac45c4bc58c53e5a50663b50d2cd81d7e6b8"),
    "Experiment 1A/Data/Exp1_adults.csv": ("https://osf.io/download/nc6uk/", 1, 5169, "707b0ccdc56aa7097d3611a0ec3096ef963e3a3e4873e37e988792b6e138dc0e"),
    "Experiment 1A/Data/Exp1_children.csv": ("https://osf.io/download/5ugex/", 1, 4788, "afd594f4f280d8145149c469998d12a3412ff5d363e5519a9a3acb9c60041526"),
    "Experiment 1B/Data/Exp_rect_Adults.csv": ("https://osf.io/download/7jgsy/", 1, 4405, "428134b6a61470790972d9f95085f75848eb9ad9228cf8924b6ba627a662b715"),
    "Experiment 1B/Data/Exp_rect_children.csv": ("https://osf.io/download/7brs5/", 1, 3172, "ae46dd849d28788ecd22599875cc837e9e0df36eec45be5bbbbc7f775bb8d061"),
    "Experiment 2/Data/Exp_2Conds_full.csv": ("https://osf.io/download/yf9wj/", 1, 13308, "95dc2a7dad534715c1b5d0502a3d4081f219911e723b7b0fd136e309e2770880"),
    "Computational data/qp_thresholds.csv": ("https://osf.io/download/c7qh6/", 1, 4767, "ab743835fab3d394f2370960e9dd2f8edf6622410ca7ef80f4e4d184d65194bc"),
    "Computational data/labels_adjusted.csv": ("https://osf.io/download/b34gs/", 1, 5954, "a8b0bfcc3eaaa49ad56ef56b75fff629e6a036f3087a8270935c1922eb7dd630"),
    "Computational data/pca90_geo_feature.csv": ("https://osf.io/download/d4wqr/", 1, 28080, "5f1abd8f31ebb9dc040e889c3619528a82e880026dc9f264a85dc00920fd24dc"),
    # the paper's code and its knitted outputs, read as text
    "Computational data/Computational_script.py": ("https://osf.io/download/mqvbh/", 1, 16860, "b28dc9e4c5ab89000e591033bc72065414f82ae60239a35fe338b210ee00898d"),
    "Analytical scripts/Analytical_script_Exp1.html": ("https://osf.io/download/3w4mr/", 1, 625014, "67b4237273d494bd97700cb7269895651b456fef72557ab8bf5f318837cff4bb"),
    "Analytical scripts/Exp.2A.html": ("https://osf.io/download/fyv8g/", 1, 624139, "1b3d8e8dbf9e15d9616653e8f98049ed32e55495d7cc4f56b5b2c2d4ed548da6"),
    "Analytical scripts/Exp.2B.html": ("https://osf.io/download/546jg/", 1, 623878, "000f2e86f2e61d0e98827ab783767dcb0af1cbe24df1137f73944f46215fd120"),
    "Analytical scripts/commonality_analysis_OSF.html": ("https://osf.io/download/rn52e/", 1, 1622140, "71f27591cf184ffd53223cc4292ca770e7abeccc79672b05f30f3b1e86d54fed"),
    # one stimulus image per Experiment 1A object, at a tilt of 5 degrees
    "Stimuli/Exp1A_Stimuli/one_5.jpg": ("https://osf.io/download/60eb48ebf80fdb01df4dcadd/", 1, 593573, "c6f8f5a792a7c18cce11dba0bb2a0f2f7322ecdcb47a355148f2d92c88d59a5d"),
    "Stimuli/Exp1A_Stimuli/two_5.jpg": ("https://osf.io/download/60eb4912924b4001e74ecc36/", 1, 592578, "6e43f8c5852692bcc73c9d3e22bd99e00dc545078195b6f077d2cd22bdfa8acc"),
    "Stimuli/Exp1A_Stimuli/three_5.jpg": ("https://osf.io/download/2nvby/", 1, 590949, "de75b38bea357315206704bd6cb6f5956d34f0b63c0a102b0f35d5f1c83a07dd"),
    "Stimuli/Exp1A_Stimuli/four_5.jpg": ("https://osf.io/download/60eb48d5924b4001e74ecb7e/", 1, 590803, "edb04c0b7ba4964499be65d2c18e101ef141ebc781e47d21f98ace81a02a3c29"),
}
CSV_FILES = [p for p in FILES if p.endswith(".csv")]

# The eleven objects. code: the type code in human_data_full.csv; obj: the name in the per-experiment
# PSE tables; label: the prefix of the image ids in labels_adjusted.csv and pca90_geo_feature.csv;
# qp: the type in qp_thresholds.csv. The match is by critical angle (raw Critical_angle against the
# labels file) and, for qp, by the aspect ratio h / (2 R) of the .Rmd scripts (Exp1A 0.5 to 2,
# Exp1B 0.5 to 2) and by the "more/less stable" names of Exp.2B.Rmd.
OBJECTS = pd.DataFrame([
    ("exp1a", "0.5", "one", "exp1_one", "0.5"),
    ("exp1a", "1", "two", "exp1_two", "1.0"),
    ("exp1a", "1.5", "three", "exp1_three", "1.5"),
    ("exp1a", "2", "four", "exp1_four", "2.0"),
    ("exp1b", "0.5", "one", "exp3_one", "0.5"),
    ("exp1b", "1", "two", "exp3_two", "1.0"),
    ("exp1b", "2", "three", "exp3_three", "2.0"),
    ("exp2a", "cone", "cone", "exp2a_cone", "Cone"),
    ("exp2a", "cyl", "cyl", "exp2a_cyl", "Cylinder"),
    ("exp2b", "six", "six", "exp2b_six", "Less stable"),
    ("exp2b", "two", "two", "exp2b_two", "More stable"),
], columns=["exp", "code", "obj", "label", "qp"])
EXPS = ["exp1a", "exp1b", "exp2a", "exp2b"]
MODELS = ["Base", "Centroid", "Height", "T/B ratio", "ResNet50"]
# Geometric feature of each model, as in Computational_script.py (feature_type and bars_label:
# base_r, h_centroid, height, top_r).
GEO_FEATURE = {"Base": "base_r", "Centroid": "h_centroid", "Height": "height", "T/B ratio": "top_r"}


def seed(claim_id: str, offset: int = 0) -> int:
    """The claim's seed, zlib.crc32(b"<paper key>/<claim id>") (protocol, author step 3)."""
    return zlib.crc32(f"{PAPER_KEY}/{claim_id}".encode()) + offset


def read_bytes(path: str) -> bytes:
    """Stream one file at its pinned version and check its SHA-256."""
    url, version, size, sha = FILES[path]
    fs = fsspec.filesystem("http")
    with fs.open(f"{url}?version={version}", block_size=2**20, size=size) as h:
        data = h.read()
    got = hashlib.sha256(data).hexdigest()
    if got != sha:
        raise ValueError(f"{path}: sha256 {got} differs from the pinned {sha}")
    return data


def read_csv(path: str) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(read_bytes(path)))


def read_text(path: str) -> str:
    return read_bytes(path).decode("utf-8", errors="replace")


def html_text(path: str) -> list[str]:
    """The visible text of a knitted R Markdown file, one line per non-empty line: scripts, styles
    and tags removed (the embedded JavaScript libraries make up most of the bytes)."""
    import html
    import re
    t = read_text(path)
    t = re.sub(r"<script.*?</script>|<style.*?</style>", "", t, flags=re.S)
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    return [ln.rstrip() for ln in t.splitlines() if ln.strip()]


def object_widths(path: str):
    """Silhouette of the orange object in a stimulus image: the number of orange pixels per image row
    (hue 8 to 35 of 255, saturation above 120, value above 40; a standard colour threshold), and a
    straight line fitted to the widths over the rows from 15% to 90% of the object's height (the
    rim of the top face and the shadow at the base left out). Returns the object's height in pixels
    and the fitted widths at its top and bottom rows."""
    # The image is data here (the stimulus shown to participants), measured, not displayed.
    from PIL import JpegImagePlugin
    hsv = np.asarray(JpegImagePlugin.JpegImageFile(io.BytesIO(read_bytes(path))).convert("HSV")).astype(int)
    h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    w = ((h >= 8) & (h <= 35) & (s > 120) & (v > 40)).sum(1)
    rows = np.where(w > 10)[0]
    top, bot = rows.min(), rows.max()
    sel = np.arange(top + int(0.15 * (bot - top)), bot - int(0.10 * (bot - top)))
    k, c = np.polyfit(sel, w[sel], 1)
    return dict(height_px=int(bot - top), top_width_px=k * top + c, bottom_width_px=k * bot + c)


def load_trials() -> pd.DataFrame:
    """All human trials, with the object, side and age group named as elsewhere."""
    raw = read_csv("Raw data/human_data_full.csv")
    raw["type"] = raw["type"].astype(str)
    obj = OBJECTS.set_index(["exp", "code"])
    raw["obj"] = [obj.loc[(e, c), "obj"] for e, c in zip(raw.exp, raw.type)]
    raw["label"] = [obj.loc[(e, c), "label"] for e, c in zip(raw.exp, raw.type)]
    raw["side"] = np.where(raw.image.str.startswith("-"), "left_or_neg", "right_or_pos")
    raw["rt"] = raw["mouse_exp.time"]
    raw["age"] = raw.age_group.str.lower()
    raw["subject"] = raw.exp + "/" + raw.age + "/" + raw.participant.astype(str)
    return raw


def load_deposited_pse() -> pd.DataFrame:
    """The per-participant PSE tables of the four experiments, in one long table."""
    parts = []
    for exp, age, path in [("exp1a", "adults", "Experiment 1A/Data/Exp1_adults.csv"),
                           ("exp1a", "children", "Experiment 1A/Data/Exp1_children.csv"),
                           ("exp1b", "adults", "Experiment 1B/Data/Exp_rect_Adults.csv"),
                           ("exp1b", "children", "Experiment 1B/Data/Exp_rect_children.csv")]:
        d = read_csv(path)
        d["exp"], d["age"] = exp, age
        parts.append(d)
    e2 = read_csv("Experiment 2/Data/Exp_2Conds_full.csv")
    e2["exp"] = e2.condition.map({"same-centroid": "exp2a", "differ-centroid": "exp2b"})
    e2["age"] = e2.age_group.str.lower()
    parts.append(e2)
    out = pd.concat(parts, ignore_index=True).rename(columns={"type": "obj"})
    return out[["exp", "age", "participant", "participant_recode", "obj", "a", "b", "pse", "jnd"]]


def load_labels() -> pd.DataFrame:
    lab = read_csv("Computational data/labels_adjusted.csv")
    lab["label"] = lab.image_id.str.rsplit("_", n=1).str[0]
    return lab


def ground_truth(labels: pd.DataFrame) -> pd.DataFrame:
    """Ground-truth critical angle per object, the labels file's critical_angle (one value per
    object), with the value recomputed from SI Table 1 as the .Rmd scripts do it:
    atan(1 / h_centroid) with the larger radius 1 (code)."""
    g = labels.groupby("label").agg(critical_angle=("critical_angle", "first"),
                                    n_values=("critical_angle", "nunique"),
                                    h_centroid=("h_centroid", "first"), height=("height", "first"),
                                    base_r=("base_r", "first"), top_r=("top_r", "first"))
    g["ca_rmd"] = np.degrees(np.arctan(1 / g.h_centroid))
    return OBJECTS.merge(g.reset_index(), on="label")


# ---------------------------------------------------------------- psychometric fits

def _link(link):
    if link == "logit":
        return (lambda m: np.log(m / (1 - m)), expit, lambda e: expit(e) * (1 - expit(e)))
    return (stats.norm.ppf, stats.norm.cdf, stats.norm.pdf)


def fit_psychometric(x, k, n, link="logit", maxit=25, epsilon=1e-8):
    """Maximum-likelihood fit of P(green) = F(a + b x), one fit per row of k, by R's glm.fit
    algorithm (start from mu = (k + 0.5) / (n + 1), iteratively reweighted least squares, stop
    when the relative change of deviance is below 1e-8 or after 25 iterations; R defaults).

    x: (K,) tilt angles; k: (B, K) "green mat" counts; n: (K,) or (B, K) trial counts.
    F is the logistic (link "logit"; the deposited a, b and pse columns are R glm logistic fits,
    see the data check) or the cumulative normal (link "probit", the shape of quickpsy's default
    cum_normal_fun, guess and lapse 0; claims, opening comment). Following glm.fit matters only
    for separable responses (all "table" below some tilt, all "green" above it), where the slope
    has no finite maximum and the PSE depends on where the iterations stop; R's stopping rule
    reproduces the deposited PSEs. Returns a, b, pse arrays of length B.
    """
    lf, inv, deriv = _link(link)
    x = np.asarray(x, float)
    k = np.atleast_2d(np.asarray(k, float))
    n = np.broadcast_to(np.asarray(n, float), k.shape)
    y = np.where(n > 0, k / np.where(n > 0, n, 1), 0.0)
    eta = lf((n * y + 0.5) / (n + 1))
    B = k.shape[0]
    a = np.zeros(B)
    b = np.zeros(B)
    active = np.ones(B, bool)
    dev_old = np.full(B, np.inf)

    def deviance(mu):
        with np.errstate(divide="ignore", invalid="ignore"):
            t1 = np.where(y > 0, y * np.log(y / mu), 0.0)
            t2 = np.where(y < 1, (1 - y) * np.log((1 - y) / (1 - mu)), 0.0)
        return 2 * (n * (t1 + t2)).sum(1)

    eps = np.finfo(float).eps
    for _ in range(maxit):
        mu = np.clip(inv(eta), eps, 1 - eps)
        dmu = np.maximum(deriv(eta), eps)
        wt = n * dmu ** 2 / (mu * (1 - mu))
        z = eta + (y - mu) / dmu
        s0, s1, s2 = wt.sum(1), (wt * x).sum(1), (wt * x * x).sum(1)
        t0, t1 = (wt * z).sum(1), (wt * x * z).sum(1)
        det = s0 * s2 - s1 ** 2
        ok = active & (det > 0)
        nb = np.where(ok, (s0 * t1 - s1 * t0) / np.where(ok, det, 1), b)
        na = np.where(ok, (t0 - nb * s1) / np.where(s0 > 0, s0, 1), a)
        a, b = na, nb
        eta = np.where(ok[:, None], a[:, None] + b[:, None] * x, eta)
        dev = deviance(np.clip(inv(eta), eps, 1 - eps))
        conv = np.abs(dev - dev_old) / (np.abs(dev) + 0.1) < epsilon
        dev_old = np.where(ok, dev, dev_old)
        active = ok & ~conv
        if not active.any():
            break
    with np.errstate(divide="ignore", invalid="ignore"):
        pse = -a / b
    return a, b, pse


def counts_table(trials: pd.DataFrame, by):
    """Green-mat counts and trial counts per group and tilt (sides pooled: the paper gathers
    responses "for each angle, object, and individual participant", Analytical approach)."""
    return trials.groupby(by + ["Angle"]).fall_judge.agg(["sum", "count"]).reset_index()


def human_pse(trials: pd.DataFrame, boot_seeds=(), n_boot=1000):
    """PSE per participant and object under the four PSE readings of the claims file:
    logit or probit, the point estimate (pse_logit, pse_probit) or the mean of n_boot parametric
    bootstrap PSEs (pse_logit_boot, pse_probit_boot; quickpsy's default bootstrap is parametric,
    and the paper says 1000 resamples, Analytical approach paragraph 3). A bootstrap column is made
    for every seed given, with the seed index as suffix (_s0, _s1, ...)."""
    rows = []
    for (exp, age, subj, obj), g in trials.groupby(["exp", "age", "subject", "obj"]):
        c = g.groupby("Angle").fall_judge.agg(["sum", "count"])
        rows.append((exp, age, subj, obj, c.index.values.astype(float), c["sum"].values, c["count"].values))
    out = pd.DataFrame([r[:4] for r in rows], columns=["exp", "age", "subject", "obj"])
    for link in ["logit", "probit"]:
        res = [fit_psychometric(x, k[None], n, link) for *_, x, k, n in rows]
        out[f"pse_{link}"] = [r[2][0] for r in res]
        out[f"slope_{link}"] = [r[1][0] for r in res]
        for si, s in enumerate(boot_seeds):
            rng = np.random.default_rng(s)
            vals, dropped = [], []
            for (*_, x, k, n), r in zip(rows, res):
                a, b = r[0][0], r[1][0]
                p = expit(a + b * x) if link == "logit" else stats.norm.cdf(a + b * x)
                kb = rng.binomial(n, p, size=(n_boot, len(x)))
                bp = fit_psychometric(x, kb, n, link)[2]
                # A resample with every response the same has no PSE (b = 0); such a resample,
                # and any PSE beyond the tested range widened by its own width on each side, is
                # left out of the mean (assumption: quickpsy's unbounded fit would return an
                # arbitrary value there, and one such value would dominate a mean of 1000).
                lo, hi = x.min() - (x.max() - x.min()), x.max() + (x.max() - x.min())
                keep = np.isfinite(bp) & (bp > lo) & (bp < hi)
                vals.append(bp[keep].mean() if keep.any() else np.nan)
                dropped.append(int((~keep).sum()))
            out[f"pse_{link}_boot_s{si}"] = vals
            out[f"dropped_{link}_boot_s{si}"] = dropped
    return out


PSE_READINGS = ["pse_logit", "pse_probit", "pse_logit_boot_s0", "pse_probit_boot_s0"]


# ---------------------------------------------------------------- statistics

def mixed_anova_2x(df, dv, within="obj", between="age", subject="subject"):
    """Mixed ANOVA with one within and one between factor, Greenhouse-Geisser corrected where the
    within factor has more than two levels (pingouin), as the SI describes for Exp 1A
    ("an ANOVA (Greenhause-Geisser corrected) ... with object (within-subject) and age group
    (between-subject)"; Age group analyses)."""
    import pingouin as pg
    return pg.mixed_anova(data=df, dv=dv, within=within, between=between, subject=subject,
                          correction=True, effsize="np2")


def within_main_type3(df, dv, within="obj", between="age", subject="subject"):
    """The within-subject main effect of a mixed design with unweighted (type III) means: the
    groups' mean profiles are averaged with equal weight, as R's afex and SPSS do by default. With
    unequal group sizes this differs from the weighted test of mixed_anova_2x (pingouin); the
    between effect and the interaction are the same under both. Uses orthonormal contrasts of the
    within factor per subject, a regression of each on the sum-coded group, and the univariate F
    from the intercepts; the Greenhouse-Geisser epsilon is computed from the pooled error matrix
    of the contrasts. Returns F, df1, df2, p, eps, p_GG and the partial eta squared."""
    w = df.pivot_table(index=[between, subject], columns=within, values=dv)
    k = w.shape[1]
    # orthonormal contrasts (rows) orthogonal to the constant
    q, _ = np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, : k - 1]]))
    C = q[:, 1:k].T
    Y = w.values @ C.T
    groups = w.index.get_level_values(0)
    levels = sorted(set(groups))
    X = np.column_stack([np.ones(len(Y))] + [np.where(groups == g, 1.0, 0.0) - np.where(groups == levels[-1], 1.0, 0.0)
                                            for g in levels[:-1]])
    XtXi = np.linalg.inv(X.T @ X)
    B = XtXi @ X.T @ Y
    E = (Y - X @ B).T @ (Y - X @ B)
    ss_h = (B[0] ** 2 / XtXi[0, 0]).sum()
    ss_e = np.trace(E)
    df1, df2 = k - 1, (k - 1) * (len(Y) - len(levels))
    F = (ss_h / df1) / (ss_e / df2)
    eps = 1.0 if k == 2 else np.trace(E) ** 2 / ((k - 1) * np.trace(E @ E))
    return dict(F=F, df1=df1, df2=df2, p=stats.f.sf(F, df1, df2), eps=eps,
                p_GG=stats.f.sf(F, df1 * eps, df2 * eps), np2=ss_h / (ss_h + ss_e))


def within_contrast(df, dv, a_level, b_level, group_col="age", subject="subject", obj="obj"):
    """Object a minus object b within each group, on the pooled error of the mixed design:
    the per-subject differences, their variance pooled over groups, df = N - groups (the paper's
    t[36] in 2A, t[39] in 2B). Bonferroni for the number of groups (claims; 2B: "Bonferroni
    corrected")."""
    w = df.pivot_table(index=[group_col, subject], columns=obj, values=dv)
    d = (w[a_level] - w[b_level]).rename("d").reset_index()
    groups = d.groupby(group_col).d
    n_tot, n_g = len(d), groups.ngroups
    ss = groups.apply(lambda s: ((s - s.mean()) ** 2).sum()).sum()
    dfe = n_tot - n_g
    s2 = ss / dfe
    rows = []
    for g, s in groups:
        se = np.sqrt(s2 / len(s))
        t = s.mean() / se
        p = 2 * stats.t.sf(abs(t), dfe)
        half = stats.t.ppf(0.975, dfe) * se
        rows.append(dict(group=g, n=len(s), mean_diff=s.mean(), t=t, df=dfe, p=p,
                         p_bonf=min(1.0, p * n_g), ci_low=s.mean() - half, ci_high=s.mean() + half,
                         d=s.mean() / np.sqrt(s2)))
    return pd.DataFrame(rows)


def between_contrast(df, dv, g1="children", g0="adults", group_col="age", obj="obj"):
    """g1 minus g0 at each object, a pooled-variance t-test (df = n1 + n0 - 2, the paper's t[37]
    in 1A and t[39] in 2B)."""
    rows = []
    for o, s in df.groupby(obj):
        x1, x0 = s.loc[s[group_col] == g1, dv], s.loc[s[group_col] == g0, dv]
        t, p = stats.ttest_ind(x1, x0)
        sp = np.sqrt(((len(x1) - 1) * x1.var() + (len(x0) - 1) * x0.var()) / (len(x1) + len(x0) - 2))
        rows.append(dict(obj=o, n1=len(x1), n0=len(x0), diff=x1.mean() - x0.mean(), t=t,
                         df=len(x1) + len(x0) - 2, p=p, d=(x1.mean() - x0.mean()) / sp))
    out = pd.DataFrame(rows)
    out["p_bonf"] = np.minimum(1.0, out.p * len(out))
    return out


def linear_trend(df, dv, order, scale="orthonormal", model="ols", subject="subject", obj="obj"):
    """Linear trend of dv over objects in the given order, as a regression (paper, Models'
    estimates, Experiment 1: "Trend analyses (with polynomial contrasts) were performed as
    regressions"). scale: "orthonormal" (R's contr.poly) or "integer" (1, 2, ...), the two
    readings of the claims file; or "paper_ratio", a variant that is no reading of the claims file:
    the contrast (-0.6, -0.2, 0.2, 0.6) for four objects and (-0.5, 0, 0.5) for three, the scale at
    which the orthonormal human coefficients become the paper's (their ratio is sqrt(5)/2 and
    sqrt(2)). It is fitted to the paper's numbers, not taken from a passage. model: "ols" on all
    participant-object values, or "rm" with participant as a factor. Returns b, its p, the partial
    eta squared SS_trend / (SS_trend + SS_error), and the error df."""
    import statsmodels.formula.api as smf
    k = len(order)
    if scale == "orthonormal":
        c = np.arange(k) - (k - 1) / 2
        c = c / np.sqrt((c ** 2).sum())
    elif scale == "paper_ratio":
        c = {4: np.array([-0.6, -0.2, 0.2, 0.6]), 3: np.array([-0.5, 0.0, 0.5])}[k]
    else:
        c = np.arange(1, k + 1, dtype=float)
    d = df[df[obj].isin(order)].copy()
    d["lin"] = d[obj].map(dict(zip(order, c)))
    d["y"] = d[dv]
    f = "y ~ lin" if model == "ols" else f"y ~ lin + C({subject})"
    m = smf.ols(f, data=d).fit()
    ss_lin = m.params["lin"] ** 2 / m.bse["lin"] ** 2 * m.mse_resid  # t^2 * MSE = SS of the term
    np2 = ss_lin / (ss_lin + m.ssr)
    return dict(b=m.params["lin"], p=m.pvalues["lin"], t=m.tvalues["lin"], np2=np2, df_resid=m.df_resid, n=len(d))


# ---------------------------------------------------------------- models

def retrain_geometric(labels, n_resamples, seed_value, C=0.1):
    """Leave-one-object-out linear SVMs, one per geometric feature, each trained on one feature and
    the tilt angle (Computational_script.py: X = subset[ft + ['angle']], resample(df_train,
    replace=True), svm.SVC(kernel='linear', C=0.1) in its first loop, default C = 1 in its second),
    n_resamples bootstrap resamples of the ten training objects. Returns one row per resample,
    model, test image: the binary prediction."""
    rng = np.random.default_rng(seed_value)
    lab = labels.reset_index(drop=True)
    out = []
    for obj in OBJECTS.label:
        test = lab[lab.label == obj]
        train = lab[lab.label != obj]
        for i in range(n_resamples):
            idx = rng.integers(0, len(train), len(train))
            s = train.iloc[idx]
            if s.fall.nunique() < 2:
                continue
            for model, ft in GEO_FEATURE.items():
                m = svm.SVC(kernel="linear", C=C).fit(s[[ft, "angle"]].values, s.fall.values)
                out.append(pd.DataFrame({"model": model, "resample": i, "label": obj,
                                         "image_id": test.image_id.values, "angle": test.angle.values,
                                         "pred": m.predict(test[[ft, "angle"]].values)}))
    return pd.concat(out, ignore_index=True)


def retrain_resnet(pca, labels, n_resamples, seed_value, with_fall_column=False):
    """Leave-one-object-out linear SVM on the 15 ResNet-50 principal components of
    pca90_geo_feature.csv (Computational_script.py, last loop: resample(df_train, replace=True,
    n_samples=int(len(df_train)*1.5)), svm.SVC(kernel='linear'), model_dt.fit(subset, y)).
    The script fits on every column of its table, `ob_feats`, which it uses but never defines (its
    comment says "must use 90%"); with_fall_column=True keeps the `fall` column (the correct answer)
    of this file among the features, as the script would if its table is this file; False drops
    it. That the table is this file is inferred: only with the column are the deposited ResNet-50
    PSEs reproduced (notebook, finding-resnet-label-feature)."""
    rng = np.random.default_rng(seed_value)
    d = pca.merge(labels[["image_id", "label", "angle"]], on="image_id")
    feats = [c for c in pca.columns if c not in ("image_id", "fall")]
    if with_fall_column:
        feats = ["fall"] + feats
    out = []
    for obj in OBJECTS.label:
        test = d[d.label == obj]
        train = d[d.label != obj]
        for i in range(n_resamples):
            idx = rng.integers(0, len(train), int(len(train) * 1.5))
            s = train.iloc[idx]
            m = svm.SVC(kernel="linear").fit(s[feats].values, s.fall.values)
            out.append(pd.DataFrame({"model": "ResNet50", "resample": i, "label": obj,
                                     "image_id": test.image_id.values, "angle": test.angle.values,
                                     "pred": m.predict(test[feats].values)}))
    return pd.concat(out, ignore_index=True)


def in_range(pse, x):
    """NaN for a PSE that is not finite or lies beyond the tested tilt range widened by its own
    width on each side: a resample whose predictions are all of one kind has no PSE (assumption,
    as for the human bootstrap in human_pse)."""
    x = np.asarray(x, float)
    lo, hi = x.min() - (x.max() - x.min()), x.max() + (x.max() - x.min())
    pse = np.asarray(pse, float)
    return np.where(np.isfinite(pse) & (pse > lo) & (pse < hi), pse, np.nan)


def model_pse(preds, link="logit"):
    """PSE per model and object from the predictions aggregated over resamples ("The binary
    predictions were then aggregated across all resampling data", Testing SVM classification),
    and one PSE per resample (readings of claims fig2-models-closer-and-above and
    fig3c-*: the resample PSEs)."""
    agg, per = [], []
    for (model, obj), g in preds.groupby(["model", "label"]):
        c = g.groupby("angle").pred.agg(["sum", "count"])
        x = c.index.values.astype(float)
        agg.append(dict(model=model, label=obj, pse=fit_psychometric(x, c["sum"].values[None], c["count"].values, link)[2][0]))
        w = g.pivot_table(index="resample", columns="angle", values="pred")
        p = in_range(fit_psychometric(w.columns.values.astype(float), w.values, 1.0, link)[2], w.columns.values)
        per.append(pd.DataFrame({"model": model, "label": obj, "resample": w.index.values, "pse": p}))
    return pd.DataFrame(agg), pd.concat(per, ignore_index=True)


def bootstrap_aggregated_pse(preds, n_boot, rng, link="logit"):
    """PSEs of bootstrap resamples of the aggregated predictions (claims fig3c-*, reading (b)):
    per model and object, n_boot draws with replacement of the training resamples, the share of
    green predictions per tilt over the drawn resamples, and its PSE."""
    out = []
    for (model, obj), g in preds.groupby(["model", "label"]):
        w = g.pivot_table(index="resample", columns="angle", values="pred")
        P = w.values
        idx = rng.integers(0, len(P), size=(n_boot, len(P)))
        k = P[idx].sum(axis=1)
        pse = in_range(fit_psychometric(w.columns.values.astype(float), k, float(len(P)), link)[2], w.columns.values)
        out.append(pd.DataFrame({"model": model, "label": obj, "resample": np.arange(n_boot), "pse": pse}))
    return pd.concat(out, ignore_index=True)


def model_proportions(preds):
    """Share of resamples predicting the green mat, per model and image (object and tilt)."""
    return preds.groupby(["model", "image_id"]).pred.mean().unstack("model")


# ---------------------------------------------------------------- variance partitioning

def r2(y, X):
    X = np.column_stack([np.ones(len(y))] + [np.asarray(c, float) for c in X])
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ beta
    return 1 - (res @ res) / ((y - y.mean()) @ (y - y.mean()))


def adj_r2(y, X):
    """Adjusted R2, 1 - (1 - R2)(n - 1)/(n - p - 1)."""
    n, p = len(y), len(X)
    return 1 - (1 - r2(y, X)) * (n - 1) / (n - p - 1)


def vpa(y, preds: dict, adjusted=False):
    """Variance partitioning (commonality analysis) for two or three predictors: the R2 of every
    subset, and from them the unique part of each predictor (full R2 minus R2 without it), and the
    shared parts. adjusted=True uses adjusted R2, as the paper's code does
    (commonality_analysis_OSF.html: vegan's varpart and rdacca.hp with method "adjR2")."""
    names = list(preds)
    from itertools import combinations
    R = {(): 0.0}
    f = adj_r2 if adjusted else r2
    for k in range(1, len(names) + 1):
        for s in combinations(names, k):
            R[s] = f(y, [preds[n] for n in s])
    full = R[tuple(names)]
    unique = {n: full - R[tuple(m for m in names if m != n)] for n in names}
    out = dict(full=full, unique=unique, R=R)
    if len(names) == 2:
        a, b = names
        out["shared"] = R[(a,)] + R[(b,)] - full
        out["shared_all"] = out["shared"]
    else:
        a, b, c = names
        ab = R[(a, b)]; ac = R[(a, c)]; bc = R[(b, c)]
        # commonality coefficients for three predictors
        out["shared_ab"] = -R[(c,)] + ac + bc - full
        out["shared_ac"] = -R[(b,)] + ab + bc - full
        out["shared_bc"] = -R[(a,)] + ab + ac - full
        out["shared_abc"] = R[(a,)] + R[(b,)] + R[(c,)] - ab - ac - bc + full
        out["shared"] = full - sum(unique.values())
        out["shared_all"] = out["shared_abc"]
    return out
