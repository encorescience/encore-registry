"""Loading and measures for OSF project 4rn7p ("Preview crowding").

Morea, Francis, Herzog & Manassi (2025), "Dynamics of vision: Grouping takes longer than
crowding", Journal of Vision 25(12):16, doi:10.1167/jov.25.12.16.

The project holds, in OSF Storage, four CSV files of vernier offset thresholds (arcsec), one
row per observer and condition (`Behavioral Data/EXP1.csv` to `EXP4.csv`), and `OSFfiles.zip`,
the LAMINART simulation code (`PreviewSims.py` and its modules) with one simulated trial per
condition (`SimFiguresPreview/<condition>/MatchValues.txt` and, under `Trial0/`, the contrast
score per 20 ms step for each segmentation layer and animated GIFs of each layer's activity).
Each file is read into memory at the version the target list gives, and its SHA-256 checked.

Where the parameters come from:

- Thresholds are used as deposited; the paper fits them from trials (General methods,
  Procedure) and the files hold no trials, so header (T) of the claims file does not arise.
- Vernier alone in EXP1 and EXP2 is the 20 ms unflanked vernier: Figure 2 and 5 legends, "an
  unflanked vernier displayed for 20 ms" (claims, exp1-crowding-160ms).
- d = |t| / sqrt(n): claims file, header (E).
- Post hoc contrasts of the two-way designs (claims, header (P)): reading (b), the
  univariate repeated-measures model with error strata pooled and Satterthwaite degrees of
  freedom (`rm2_contrast`); (a) the mixed model with random intercepts for observer and for
  observer by each factor (`rm2_mixed_contrast`); (a') observer random intercept alone,
  integer residual df (`rm2_additive_contrast`); (c) paired t-tests.
- Model evidence: the deposited `MatchValues.txt` per condition (claims, exp1-model, "the
  deposited summary values take precedence"). `evidence_from_steps` recomputes it from the
  Layer 0 contrast scores with the window `PreviewSims.py` sets per condition
  (`templateTime1` to `templateTime1 + 5 steps`, both ends included), as a check.
- Layer fractions for exp1-model-segmentation: activity in the GIF frames (sum of the three
  colour channels, which the code fills with the spike counts of the four orientations,
  scaled by the run's maximum), inside masks of the vernier and of the flankers made from the
  stimulus bitmaps in `Stimuli/`. The dilation of the masks (`MASK_DILATE`, 2 pixels) is a
  choice made here, as contours in V2 spread by a pixel or two; results are also given for 0
  and 4 pixels. These GIF and BMP files are the dataset's own data (the simulation's layer
  activity, written by `PreviewSims.py`, and the stimuli it reads), not figures of results; they
  are decoded from the zip in memory with PIL's GIF and BMP readers.
"""

from __future__ import annotations

import hashlib
import io
import json
import re
import zipfile
from itertools import combinations

import fsspec
import numpy as np
import pandas as pd
from scipy import stats

GUID = "4rn7p"
PUBLISHED_VERSION = "2025-07-16T08:14:56.242640"
DOI = "10.17605/osf.io/4rn7p"

# path: (download address, version, size, sha256), from targets/osf.json
FILES = {
    "OSFfiles.zip": ("https://osf.io/download/4kbjz/", 2, 690895,
                     "aaa35f954b1fca32d36657a24b8a1b5292715bf782eaa01b1695f2a46fcc4ec9"),
    "Behavioral Data/EXP1.csv": ("https://osf.io/download/anxgv/", 1, 1711,
                                 "30d49b77afc5d9b781814479feeac444a505a0056c947ab6cd946c9008f45617"),
    "Behavioral Data/EXP2.csv": ("https://osf.io/download/q6vae/", 1, 1713,
                                 "22990bbcf00699883bc1fbdb6ee484a5f84c7b695537098df30c26c78164d38a"),
    "Behavioral Data/EXP3.csv": ("https://osf.io/download/euk9g/", 2, 1118,
                                 "c0c3af7d1d4d53d8464c988974a012ddd34650290e49c25eeebbf32dd8a53db6"),
    "Behavioral Data/EXP4.csv": ("https://osf.io/download/grq9v/", 1, 1696,
                                 "8a4842701cac7db1f93075ae96d3b14ff428af047eb327563058ea903a321be4"),
}
# earlier versions, read only to show how they differ
EARLIER = {
    "OSFfiles.zip": (1, 1060082),
    "Behavioral Data/EXP3.csv": (1, 879),
}

# OSF file ids, from targets/osf.json, for the version history
FILE_IDS = {
    "OSFfiles.zip": "66aa78b2c8da7cd70e5196a1",
    "Behavioral Data/EXP3.csv": "67190679cea4d2feda1151db",
}

_cache: dict = {}


def version_dates(path: str) -> pd.DataFrame:
    """Every version of a file with its OSF creation date and size, from the OSF API."""
    fs = fsspec.filesystem("http")
    d = json.loads(fs.cat(f"https://api.osf.io/v2/files/{FILE_IDS[path]}/versions/"))
    return pd.DataFrame([dict(version=int(v["id"]), date_created=v["attributes"]["date_created"],
                              size=v["attributes"]["size"]) for v in d["data"]]).sort_values("version")


def read_bytes(path: str, version: int | None = None, size: int | None = None) -> bytes:
    """Read one file into memory at its pinned version (or a given one); check the SHA-256."""
    url, v, s, sha = FILES[path]
    if version is not None:
        v, s, sha = version, size, None
    key = (path, v)
    if key not in _cache:
        fs = fsspec.filesystem("http")
        with fs.open(f"{url}?version={v}", block_size=2**20, size=s) as f:
            b = f.read()
        if sha is not None and hashlib.sha256(b).hexdigest() != sha:
            raise ValueError(f"sha256 of {path} v{v} does not match the target list")
        _cache[key] = b
    return _cache[key]


def sha_table() -> pd.DataFrame:
    rows = []
    for p, (url, v, s, sha) in FILES.items():
        b = read_bytes(p)
        rows.append(dict(path=p, version=v, size=len(b), sha256=hashlib.sha256(b).hexdigest(),
                         matches=hashlib.sha256(b).hexdigest() == sha))
    return pd.DataFrame(rows)


def read_csv(path: str, version: int | None = None, size: int | None = None) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(read_bytes(path, version, size)), encoding="utf-8-sig")


# --- behavioural data, in long form: observer, condition, threshold -------------------------

EXP1_LEVELS = {"Lines20": ("Lines", 20), "Lines160": ("Lines", 160), "Rect20": ("Rectangles", 20),
               "Rect160": ("Rectangles", 160), "Cubs20": ("Cubes", 20), "Cubs160": ("Cubes", 160)}
EXP4_NAMES = {"Cubs 20": "Cub20", "Cubs": "Cubes", "Rects": "Rectangles", "Triangles": "Triangles",
              "Square": "Central-Rect", "Scrambled": "Scrambled", "Lines": "Lines"}
# order of Table 1
EXP4_ORDER = ["Cub20", "Cubes", "Rectangles", "Triangles", "Central-Rect", "Scrambled", "Lines"]


def load_exp1() -> pd.DataFrame:
    d = read_csv("Behavioral Data/EXP1.csv")
    return d.rename(columns={"ID": "observer", "Threshold": "threshold", "Condition": "condition"})


def load_exp2() -> pd.DataFrame:
    d = read_csv("Behavioral Data/EXP2.csv")
    d = d.rename(columns={"Subject Id": "observer", "Threshold": "threshold",
                          "Flanker Type": "flanker", "Condition": "design"})
    d["design"] = d["design"].map({"20 dur": "20 ms", "Pre": "preview", "Post": "postview"})
    return d


def load_exp3(version: int | None = None, size: int | None = None) -> pd.DataFrame:
    d = read_csv("Behavioral Data/EXP3.csv", version, size)
    d.columns = [c.strip() for c in d.columns]
    return d.rename(columns={"Subj ID": "observer", "Threshold": "threshold", "ISI dur": "isi"})


def load_exp4() -> pd.DataFrame:
    d = read_csv("Behavioral Data/EXP4.csv")
    d = d.rename(columns={"Subject.ID": "observer", "Threshold": "threshold", "Condition": "raw"})
    d["condition"] = d["raw"].map(EXP4_NAMES)
    return d


def wide(d: pd.DataFrame, col: str) -> pd.DataFrame:
    return d.pivot(index="observer", columns=col, values="threshold")


# --- tests --------------------------------------------------------------------------------

def paired(a, b, alternative="two-sided"):
    """Paired t-test of a against b; d = |t|/sqrt(n) (claims header (E))."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    r = stats.ttest_rel(a, b, alternative=alternative)
    n = len(a)
    return dict(t=float(r.statistic), df=n - 1, p=float(r.pvalue), d=abs(float(r.statistic)) / np.sqrt(n), n=n)


def bonferroni(p, m):
    return min(1.0, p * m)


def bh(ps):
    """Benjamini-Hochberg adjusted p-values."""
    ps = np.asarray(ps, float)
    m = len(ps)
    o = np.argsort(ps)
    adj = np.empty(m)
    adj[o] = np.minimum.accumulate((ps[o] * m / np.arange(1, m + 1))[::-1])[::-1]
    return np.minimum(adj, 1.0)


def rm_anova(Y: np.ndarray) -> dict:
    """One-way repeated-measures ANOVA, Y observers x levels. Greenhouse-Geisser epsilon too."""
    n, k = Y.shape
    gm = Y.mean()
    ss_cond = n * ((Y.mean(0) - gm) ** 2).sum()
    ss_subj = k * ((Y.mean(1) - gm) ** 2).sum()
    ss_tot = ((Y - gm) ** 2).sum()
    ss_err = ss_tot - ss_cond - ss_subj
    df1, df2 = k - 1, (k - 1) * (n - 1)
    F = (ss_cond / df1) / (ss_err / df2)
    S = np.cov(Y, rowvar=False)
    C = np.eye(k) - 1.0 / k
    Sc = C @ S @ C
    eps = np.trace(Sc) ** 2 / ((k - 1) * np.sum(Sc * Sc))
    return dict(F=F, df1=df1, df2=df2, p=stats.f.sf(F, df1, df2), eta_p2=ss_cond / (ss_cond + ss_err),
                gg_eps=eps, p_gg=stats.f.sf(F, df1 * eps, df2 * eps), ms_err=ss_err / df2)


def rm_anova2(Y: np.ndarray) -> dict:
    """Two-way repeated-measures ANOVA. Y has shape observers x A x B.

    Returns the three effects with F, df, p, partial eta squared and Greenhouse-Geisser p, and
    the error mean squares of the strata (observer x A, observer x B, observer x A x B)."""
    n, a, b = Y.shape
    gm = Y.mean()
    mA, mB, mS = Y.mean((0, 2)), Y.mean((0, 1)), Y.mean((1, 2))
    mAB = Y.mean(0)
    mSA, mSB = Y.mean(2), Y.mean(1)
    ssA = n * b * ((mA - gm) ** 2).sum()
    ssB = n * a * ((mB - gm) ** 2).sum()
    ssAB = n * ((mAB - mA[:, None] - mB[None, :] + gm) ** 2).sum()
    ssSA = b * ((mSA - mS[:, None] - mA[None, :] + gm) ** 2).sum()
    ssSB = a * ((mSB - mS[:, None] - mB[None, :] + gm) ** 2).sum()
    ssSAB = ((Y - mSA[:, :, None] - mSB[:, None, :] - mAB[None] + mS[:, None, None]
              + mA[None, :, None] + mB[None, None, :] - gm) ** 2).sum()
    out = {}
    dfs = dict(A=(a - 1, (a - 1) * (n - 1)), B=(b - 1, (b - 1) * (n - 1)),
               AB=((a - 1) * (b - 1), (a - 1) * (b - 1) * (n - 1)))
    ss = dict(A=(ssA, ssSA), B=(ssB, ssSB), AB=(ssAB, ssSAB))
    for e in ("A", "B", "AB"):
        d1, d2 = dfs[e]
        F = (ss[e][0] / d1) / (ss[e][1] / d2)
        # Greenhouse-Geisser epsilon from the observers' scores on orthonormal contrasts
        if e == "A":
            Z = Y.mean(2) @ _helmert(a)
        elif e == "B":
            Z = Y.mean(1) @ _helmert(b)
        else:
            Z = Y.reshape(n, a * b) @ np.kron(_helmert(a), _helmert(b))
        S = np.atleast_2d(np.cov(Z, rowvar=False))
        q = S.shape[0]
        eps = np.trace(S) ** 2 / (q * np.trace(S @ S))
        out[e] = dict(F=F, df1=d1, df2=d2, p=stats.f.sf(F, d1, d2), eta_p2=ss[e][0] / (ss[e][0] + ss[e][1]),
                      gg_eps=eps, p_gg=stats.f.sf(F, d1 * eps, d2 * eps))
    out["ms"] = dict(SA=ssSA / dfs["A"][1], SB=ssSB / dfs["B"][1], SAB=ssSAB / dfs["AB"][1])
    out["df_err"] = dict(SA=dfs["A"][1], SB=dfs["B"][1], SAB=dfs["AB"][1])
    out["shape"] = (n, a, b)
    return out


def _helmert(k):
    """k x (k-1) orthonormal contrasts."""
    H = np.zeros((k, k - 1))
    for j in range(1, k):
        H[:j, j - 1] = 1.0 / j
        H[j, j - 1] = -1.0
        H[:, j - 1] /= np.linalg.norm(H[:, j - 1])
    return H


def rm2_contrast(Y, cell1, cell2, aov=None):
    """Reading (P)(b): difference of two cell means of a two-way within design that share a
    level of one factor, with the variance from the pooled error strata and Satterthwaite df
    (what emmeans gives for an aov model with Error(observer/(A*B))).

    For cells sharing A level (differ in B): var = 2/n * (MS_SB + (a-1) MS_SAB)/a.
    For cells sharing B level (differ in A): var = 2/n * (MS_SA + (b-1) MS_SAB)/b."""
    aov = aov or rm_anova2(Y)
    n, a, b = Y.shape
    ms, dfe = aov["ms"], aov["df_err"]
    (i1, j1), (i2, j2) = cell1, cell2
    diff = Y[:, i1, j1].mean() - Y[:, i2, j2].mean()
    if i1 == i2:
        w = {"SB": 1 / a, "SAB": (a - 1) / a}
    elif j1 == j2:
        w = {"SA": 1 / b, "SAB": (b - 1) / b}
    else:
        raise ValueError("cells must share a level")
    v = sum(w[k] * ms[k] for k in w)
    df = v ** 2 / sum((w[k] * ms[k]) ** 2 / dfe[k] for k in w)
    se = np.sqrt(2 / n * v)
    t = diff / se
    return dict(t=t, df=df, p=2 * stats.t.sf(abs(t), df), d=abs(t) / np.sqrt(n), diff=diff)


def rm2_additive_contrast(Y, cell1, cell2):
    """Reading (P)(a'): observer random intercept alone (equivalently observer as an additive
    block): one residual mean square, df = n*a*b - n - a*b + 1."""
    n, a, b = Y.shape
    cells = Y.reshape(n, a * b)
    resid = cells - cells.mean(0)[None] - cells.mean(1)[:, None] + cells.mean()
    df = (n - 1) * (a * b - 1)
    mse = (resid ** 2).sum() / df
    (i1, j1), (i2, j2) = cell1, cell2
    diff = Y[:, i1, j1].mean() - Y[:, i2, j2].mean()
    t = diff / np.sqrt(2 * mse / n)
    return dict(t=t, df=df, p=2 * stats.t.sf(abs(t), df), d=abs(t) / np.sqrt(n), diff=diff)


def rm2_mixed_contrast(Y, cell1, cell2):
    """Reading (P)(a): linear mixed model (REML) with random intercepts for observer, observer
    by A and observer by B; the contrast's t with the df of reading (b) (statsmodels gives no
    Satterthwaite df). `converged` is False when statsmodels warned that the fit did not
    converge (a variance component at zero, typically); the estimate is then reported as is."""
    import statsmodels.formula.api as smf
    n, a, b = Y.shape
    rows = [dict(obs=s, A=i, B=j, y=Y[s, i, j]) for s in range(n) for i in range(a) for j in range(b)]
    df = pd.DataFrame(rows)
    df["cell"] = df["A"].astype(str) + "_" + df["B"].astype(str)
    import warnings
    from statsmodels.tools.sm_exceptions import ConvergenceWarning
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        m = smf.mixedlm("y ~ 0 + C(cell)", df, groups="obs",
                        vc_formula={"sA": "0 + C(A)", "sB": "0 + C(B)"}).fit(reml=True)
    converged = bool(m.converged) and not any(issubclass(w.category, ConvergenceWarning) for w in caught)
    names = list(m.fe_params.index)
    c = np.zeros(len(names))
    c[names.index(f"C(cell)[{cell1[0]}_{cell1[1]}]")] = 1
    c[names.index(f"C(cell)[{cell2[0]}_{cell2[1]}]")] = -1
    est = c @ m.fe_params.values
    se = np.sqrt(c @ m.cov_params().loc[names, names].values @ c)
    t = est / se
    dfb = rm2_contrast(Y, cell1, cell2)["df"]
    return dict(t=t, df=dfb, p=2 * stats.t.sf(abs(t), dfb), d=abs(t) / np.sqrt(n), diff=est, converged=converged)


def oneway_model_contrast(Y, j, ref, alternative="less"):
    """Contrast of level j against level ref in a one-way within design, pooled error of the
    repeated-measures ANOVA (df (k-1)(n-1)); reading (a) of exp3-preview-up-to-1000ms."""
    n, k = Y.shape
    r = rm_anova(Y)
    diff = Y[:, j].mean() - Y[:, ref].mean()
    t = diff / np.sqrt(2 * r["ms_err"] / n)
    df = r["df2"]
    p = stats.t.cdf(t, df) if alternative == "less" else 2 * stats.t.sf(abs(t), df)
    return dict(t=t, df=df, p=p, d=abs(t) / np.sqrt(n), diff=diff)


def mixed_oneway_F(d: pd.DataFrame, level_col: str):
    """Reading (b) of exp3-isi-effect: linear mixed model with an observer random intercept,
    Wald F test of the condition (statsmodels). statsmodels gives no Satterthwaite or
    Kenward-Roger df, so the denominator df is computed from the data: the number of
    observations less the rank of the design with observer and condition as fixed effects.
    For a random-intercept model the condition effect is a within-observer contrast, so its
    Satterthwaite and Kenward-Roger df are this residual df when every observer has every
    level; `complete` says whether that holds. On complete data the F equals the
    repeated-measures ANOVA's, so readings (a) and (b) of the claims file coincide."""
    import statsmodels.formula.api as smf
    m = smf.mixedlm(f"threshold ~ C({level_col})", d, groups="observer").fit(reml=True)
    names = [x for x in m.fe_params.index if x.startswith("C(")]
    k = len(names)
    b = m.fe_params[names].values
    V = m.cov_params().loc[names, names].values
    F = float(b @ np.linalg.solve(V, b)) / k
    X = pd.get_dummies(d[["observer", level_col]].astype(str), drop_first=True).astype(float)
    X.insert(0, "const", 1.0)
    df2 = int(len(d) - np.linalg.matrix_rank(X.values))
    complete = bool((d.groupby(["observer", level_col]).size() == 1).all()
                    and d.groupby("observer").size().nunique() == 1
                    and d.groupby("observer").size().iloc[0] == d[level_col].nunique())
    return dict(F=F, df1=k, df2=df2, p=stats.f.sf(F, k, df2), complete=complete, n_obs=len(d))


# --- model results ---------------------------------------------------------------------------

def model_zip() -> zipfile.ZipFile:
    return zipfile.ZipFile(io.BytesIO(read_bytes("OSFfiles.zip")))


def _txt(z, name):
    return z.read(name).decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n")


def model_evidence(z=None) -> pd.Series:
    """Deposited model evidence per condition (MatchValues.txt, trial 0)."""
    z = z or model_zip()
    out = {}
    for n in z.namelist():
        if n.startswith("OSFfiles/SimFiguresPreview/") and n.endswith("/MatchValues.txt") \
                and "__MACOSX" not in n:
            cond = n.split("/")[-2]
            txt = _txt(z, n)
            m = re.search(r"^0\t([-0-9.eE]+)", txt, re.M)
            out[cond] = float(m.group(1))
    return pd.Series(out).sort_index()


def template_steps(cond, level, z=None) -> pd.DataFrame:
    z = z or model_zip()
    txt = _txt(z, f"OSFfiles/SimFiguresPreview/{cond}/Trial0/TemplateMatch-Level{level}.txt")
    rows = [l.split() for l in txt.split("\n") if re.match(r"^\d+\.\d+\s", l)]
    return pd.DataFrame([[float(x) for x in r] for r in rows], columns=["time", "C", "SR", "SL"])


def code_windows(z=None) -> dict:
    """templateTime1 (ms) for each condition, read from PreviewSims.py."""
    z = z or model_zip()
    src = _txt(z, "OSFfiles/PreviewSims.py")
    out = {}
    for m in re.finditer(r"thisConditionName=='(\w+)':.*?templateTime1 = stepDuration\*(\d+)", src, re.S):
        out[m.group(1)] = 20.0 * int(m.group(2))
    return out


def code_window_audit(z=None) -> pd.DataFrame:
    """Per condition of PreviewSims.py: the step of the first frame showing the vernier in
    `ShapeList` (step k is k x 20 ms), the window the code sets, and its source lines, so that
    the windows can be read against the paper's "generally 20 to 100 ms after vernier onset"."""
    z = z or model_zip()
    L = _txt(z, "OSFfiles/PreviewSims.py").split("\n")
    rows = []
    for i, l in enumerate(L):
        m = re.match(r"\s*if thisConditionName=='(\w+)':", l)
        if not m:
            continue
        block = L[i + 1:i + 5]
        shapes = next(b for b in block if "ShapeList" in b)
        shapes = re.findall(r"'(\w+)'", shapes)
        onset = next((s for s, x in enumerate(shapes) if "ernier" in x or x.endswith("V")), None)
        t1 = next(b.strip() for b in block if b.strip().startswith("templateTime1"))
        t2 = next(b.strip() for b in block if b.strip().startswith("templateTime2"))
        k1 = int(re.search(r"stepDuration\*(\d+)", t1).group(1))
        k2 = int(re.search(r"stepDuration\*(\d+)", t2).group(1))
        rows.append(dict(condition=m.group(1), line=i + 1, vernier_onset_ms=20 * onset,
                         window_ms=f"{20 * k1}-{20 * (k1 + k2)}",
                         window_from_onset_ms=f"{20 * (k1 - onset)}-{20 * (k1 + k2 - onset)}",
                         templateTime1=t1.split("#")[0].strip(), templateTime2=t2.split("#")[0].strip()))
    return pd.DataFrame(rows)


def evidence_from_steps(cond, t1, z=None) -> float:
    """Sum of the Layer 0 contrast score over t1 .. t1+100 ms inclusive (PreviewSims.py)."""
    s = template_steps(cond, 0, z)
    return float(s.loc[(s.time >= t1) & (s.time <= t1 + 100), "C"].sum())


# --- layer activity for exp1-model-segmentation ------------------------------------------------

MASK_DILATE = 2


def gif_frames(cond, layer, z=None) -> np.ndarray:
    """Activity per frame (frames x rows x cols): sum of the RGB channels of the GIF."""
    from PIL import GifImagePlugin, ImageSequence
    z = z or model_zip()
    im = GifImagePlugin.GifImageFile(io.BytesIO(z.read(f"OSFfiles/SimFiguresPreview/{cond}/Trial0/V2OrientationsSeg{layer}.GIF")))
    fr = [np.asarray(f.convert("RGB"), dtype=float).sum(2) for f in ImageSequence.Iterator(im)]
    return np.stack(fr)


def stim_mask(name, shape, dilate=MASK_DILATE, z=None) -> np.ndarray:
    """Boolean mask of the white pixels of a stimulus bitmap, padded to the model's grid
    (the network adds one row and one column; padding at the bottom right is a choice made
    here, checked by the overlap printed in the notebook), dilated by `dilate` pixels."""
    from PIL import BmpImagePlugin
    from scipy.ndimage import binary_dilation
    z = z or model_zip()
    im = np.asarray(BmpImagePlugin.BmpImageFile(io.BytesIO(z.read(f"OSFfiles/Stimuli/{name}.bmp"))).convert("L"), float)
    m = im > im.max() / 2
    M = np.zeros(shape, bool)
    M[:m.shape[0], :m.shape[1]] = m
    if dilate:
        M = binary_dilation(M, iterations=dilate)
    return M


def layer_fractions(cond, flanker_bmp, step, dilate=MASK_DILATE, z=None) -> dict:
    """Share of flanker-contour and of vernier-contour activity in Layer 1 at a frame."""
    z = z or model_zip()
    L0, L1 = gif_frames(cond, 0, z), gif_frames(cond, 1, z)
    shape = L0.shape[1:]
    V = stim_mask("vernierOnly", shape, dilate, z)
    F = stim_mask(flanker_bmp, shape, dilate, z) & ~V
    f0, f1 = L0[step][F].sum(), L1[step][F].sum()
    v0, v1 = L0[step][V].sum(), L1[step][V].sum()
    return dict(flanker_in_L1=f1 / (f0 + f1) if f0 + f1 else np.nan,
                vernier_in_L1=v1 / (v0 + v1) if v0 + v1 else np.nan,
                flanker_total=f0 + f1, vernier_total=v0 + v1)


# Table 1 of the paper (t(11) upper triangle, FDR-adjusted p lower triangle), in EXP4_ORDER:
# printed reference values for exp4-table1-pairwise, not data. "<0.001" and "<0.01" are
# entered as the bound.
PAPER_TABLE1_T = {
    ("Cub20", "Cubes"): 6.43, ("Cub20", "Rectangles"): -11.46, ("Cub20", "Triangles"): -3.46,
    ("Cub20", "Central-Rect"): -3.11, ("Cub20", "Scrambled"): -2.60, ("Cub20", "Lines"): -1.60,
    ("Cubes", "Rectangles"): -0.29, ("Cubes", "Triangles"): 1.85, ("Cubes", "Central-Rect"): 2.12,
    ("Cubes", "Scrambled"): 2.98, ("Cubes", "Lines"): 4.70,
    ("Rectangles", "Triangles"): 3.13, ("Rectangles", "Central-Rect"): 3.76,
    ("Rectangles", "Scrambled"): 3.75, ("Rectangles", "Lines"): -5.86,
    ("Triangles", "Central-Rect"): -0.75, ("Triangles", "Scrambled"): -0.89, ("Triangles", "Lines"): -2.06,
    ("Central-Rect", "Scrambled"): -0.20, ("Central-Rect", "Lines"): -1.78,
    ("Scrambled", "Lines"): -1.57,
}
PAPER_TABLE1_P = {
    ("Cub20", "Cubes"): 0.001, ("Cub20", "Rectangles"): 0.001, ("Cub20", "Triangles"): 0.02,
    ("Cub20", "Central-Rect"): 0.02, ("Cub20", "Scrambled"): 0.05, ("Cub20", "Lines"): 0.18,
    ("Cubes", "Rectangles"): 0.82, ("Cubes", "Triangles"): 0.14, ("Cubes", "Central-Rect"): 0.10,
    ("Cubes", "Scrambled"): 0.03, ("Cubes", "Lines"): 0.01,
    ("Rectangles", "Triangles"): 0.02, ("Rectangles", "Central-Rect"): 0.01,
    ("Rectangles", "Scrambled"): 0.01, ("Rectangles", "Lines"): 0.001,
    ("Triangles", "Central-Rect"): 0.52, ("Triangles", "Scrambled"): 0.46, ("Triangles", "Lines"): 0.10,
    ("Central-Rect", "Scrambled"): 0.84, ("Central-Rect", "Lines"): 0.14,
    ("Scrambled", "Lines"): 0.18,
}


def all_pairs(W: pd.DataFrame, order, alternative="two-sided"):
    """Paired t-tests of every pair (first minus second, in `order`), BH over all pairs."""
    rows = []
    for a, b in combinations(order, 2):
        r = paired(W[a], W[b])
        if alternative == "one-sided":
            r["p"] = r["p"] / 2  # one-tailed in the direction of the difference
        rows.append(dict(a=a, b=b, **r))
    out = pd.DataFrame(rows)
    out["p_fdr"] = bh(out["p"])
    return out
