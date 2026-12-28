"""Loading and measures for Dryad w3r2280qf (Ciaramelli et al. 2021, eLife, doi:10.7554/elife.67387).

The dataset is one Excel workbook (a sheet per participant and three summary sheets), a README and a
zip of lesion maps. Dryad needs a token to download, so the registry stages the files of the pinned
version (134318) in /tmp/dryad/w3r2280qf/134318 (docs/archives/dryad.md) and this module reads them there.

Where each parameter comes from:
- AuC, hyperbolic model, ANOVA factors, inconsistent preferences: the claims file, which cites the
  paper's Materials and methods and Results.
- Error term of the between-group Fisher tests ("between" below): read from the paper's Source data 1,
  "Statistical analyses", whose post hoc tables (for example p = .040143 for large rewards) follow from
  the between-subject error of the ANOVA alone. The claims file's readings are the pooled error and t-tests.
- The point (delay 0, value 1) in the hyperbolic fits, and R2 floored at 0: found here by comparison with
  the R2 columns the dataset holds. The paper does not state either. Shown as a variant.
- Delays in weeks ("weeks" in DAYS): the row under the delay names in the paper's Figure 3 source data 1 and Figure 3
  figure supplement 1 source data 1 (1, 4, 14, 28, 52, 156 and 520). The Methods say days, and the claims file
  names readings a and b only. Shown as a variant.
- Bounds and grid of the search for k: standard choices, wide enough that no optimum of a curve that
  discounts lies on them.
"""
import gzip
import hashlib
import io
import re
import urllib.request
import warnings
import zipfile
from pathlib import Path

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import integrate, stats
from scipy.optimize import minimize_scalar

DATASET, VERSION = "w3r2280qf", "134318"          # dryad:w3r2280qf/134318
ROOT = Path("/tmp") / "dryad" / DATASET / VERSION
SHA256 = {"Data_forRepository_Aug132021.xls": "7d0ca305426d93b81e8074d9f0b812985ab589243e9b085c56179e2482a94954",
          "README.docx": "fd9ffbb852628f734cc8eea838c345ae74986a720f2a5f7aa83179b9c382d19c",
          "vmpfc_nii.zip": "6420711d91944106048147e846bbc541c2657b9040ed263bc7005fc0ceea0e77"}
# Brodmann template distributed with MRIcron, the successor of MRIcro (claims file, lesion-overlap)
ATLAS_COMMIT = "ac40c6acb2ea15d57ac13311954a2d7a579b8d25"
ATLAS_URL = f"https://raw.githubusercontent.com/neurolabusc/MRIcron/{ATLAS_COMMIT}/Resources/templates/brodmann.nii.gz"
ATLAS_SHA256 = "63d1fb4d1dd0592f9a6a2724ce5e6147dfd51698e2c72f63df4536d6271ab633"

IDS = [f"P{i}" for i in range(1, 13)] + [f"C{i}" for i in range(1, 42)]
CELLS = [("Standard", "small"), ("Standard", "large"), ("EFT", "small"), ("EFT", "large")]
DELAY_NAMES = ["1 week", "1 month", "3 months", "6 months", "1 year", "3 years", "10 years"]
DAYS = {"a": np.array([7, 30, 90, 180, 365, 1095, 3650.]),
        "b": np.array([7, 30.44, 91.31, 182.62, 365.25, 1095.75, 3652.5]),
        "weeks": 7 * np.array([1, 4, 14, 28, 52, 156, 520.])}


def read(name):
    """Bytes of one staged file, checked against the SHA-256 Dryad's file list gives."""
    data = (ROOT / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA256[name]:
        raise ValueError(f"{name} is not the file of version {VERSION}")
    return data


def workbook():
    """Every sheet of the workbook, without header handling."""
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return pd.read_excel(io.BytesIO(read("Data_forRepository_Aug132021.xls")), sheet_name=None, header=None)


def readme():
    xml = zipfile.ZipFile(io.BytesIO(read("README.docx"))).read("word/document.xml").decode()
    return re.sub(r"<[^>]+>", "", re.sub(r"</w:p>", "\n", xml))


def load():
    """participants (one row each), curves (one row per participant, condition and amount, with the seven
    subjective values as fractions of the delayed amount), and the deposited AuC, R2 and inconsistency counts."""
    x = workbook()
    dd = x["data DD"].iloc[2:55]
    dd = dd.assign(id=[str(c) if str(c).startswith("P") else f"C{c}" for c in dd[1]]).set_index("id").loc[IDS]
    people, curves = [], []
    for i in IDS:
        s = x[i]
        label = " ".join(str(v) for v in s.iloc[26:, 0].dropna())
        people.append({"id": i, "group": "vmPFC" if i[0] == "P" else "control",
                       "site": "Italy" if "€" in s.iloc[1, 5] else "Canada", "lateral": "LPFC" in label,
                       "lateral_dd": "LPFC" in str(dd.loc[i, 0]),
                       "age_code": float(dd.loc[i, 3]), "edu": float(dd.loc[i, 4]), "sex": str(dd.loc[i, 5]).upper()})
        for j, (cond, amount) in enumerate(CELLS):
            row, col, norm = (3 if cond == "Standard" else 17), (5 if amount == "small" else 7), (3 if amount == "small" else 4)
            money = float(re.search(r"\d+", s.iloc[row - 2, col]).group())
            curves.append({"id": i, "condition": cond, "amount": amount, "money": money,
                           "months": s.iloc[row:row + 7, 1].astype(float).to_numpy(),
                           "raw": s.iloc[row:row + 7, col].astype(float).to_numpy(),
                           "sv": s.iloc[row:row + 7, norm].astype(float).to_numpy(),
                           "auc_sheet": float(s.iloc[row + 8, col + 1]), "inc_sheet": int(s.iloc[row + 8, col]),
                           "auc_dd": float(dd.loc[i, 6 + j]), "r2_dd": float(dd.loc[i, 10 + j]), "inc_dd": int(dd.loc[i, 14 + j])})
    return pd.DataFrame(people).set_index("id"), pd.DataFrame(curves)


def table(curves, values):
    """53 x 4 array, participants in IDS order, columns in CELLS order."""
    t = curves.assign(v=np.asarray(values, float)).pivot(index="id", columns=["condition", "amount"], values="v")
    return t.loc[IDS, CELLS].to_numpy()


def auc(months, sv, origin=False):
    """Trapezoids over delay / 120 months. origin=True adds the point (0, 1)."""
    x = np.asarray(months) / 120
    if origin:
        x, sv = np.r_[0, x], np.r_[1, sv]
    return float(((x[1:] - x[:-1]) * (sv[1:] + sv[:-1]) / 2).sum())


def inconsistent(sv):
    return int((sv[1:] > sv[:-1] + 0.1).sum())


def fit_r2(days, sv, origin=False):
    """Least-squares fit of 1/(1+kD), k >= 0. Returns k, R2 as 1 - SSres/SStot, and R2 as a squared correlation.
    Both R2 are NaN for a flat curve, whose total sum of squares is 0."""
    if origin:
        days, sv = np.r_[0, days], np.r_[1, sv]
    sse = lambda lk: float(((sv - 1 / (1 + np.exp(lk) * days)) ** 2).sum())
    grid = np.linspace(-16, 8, 241)
    j = int(np.argmin(((sv - 1 / (1 + np.exp(grid)[:, None] * days)) ** 2).sum(1)))
    r = minimize_scalar(sse, bounds=(grid[max(j - 1, 0)], grid[min(j + 1, 240)]), method="bounded", options={"xatol": 1e-9})
    k, best = float(np.exp(r.x)), float(r.fun)
    if ((sv - 1) ** 2).sum() < best:
        k, best = 0.0, float(((sv - 1) ** 2).sum())
    p = 1 / (1 + k * days)
    if np.ptp(sv) < 1e-9:
        return k, np.nan, np.nan
    corr = np.corrcoef(p, sv)[0, 1] ** 2 if np.ptp(p) > 1e-9 else np.nan
    return k, 1 - best / ((sv - sv.mean()) ** 2).sum(), corr


# --- statistics --------------------------------------------------------------

_WITHIN = {"": [1, 1, 1, 1], "Condition": [-1, -1, 1, 1], "Magnitude": [-1, 1, -1, 1], "Condition:Magnitude": [1, -1, -1, 1]}


def _rss(X, y):
    return float(((y - X @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2).sum()) if X.shape[1] else float((y ** 2).sum())


def anova(M, group, site=None, ss_type=3):
    """Mixed ANOVA for a 2 x 2 within design (columns as CELLS) with one or two two-level between factors.
    With two levels per within factor each within effect is a one-df contrast per participant, so every F is a
    comparison of linear models on that contrast. Type III drops one effects-coded term from the full model;
    type II compares models without the terms that contain it. Returns a table and the mean squares."""
    sign = lambda v: np.where(v, 1.0, -1.0)
    T = {"": np.ones(len(M)), "Group": sign(group)}
    if site is not None:
        T["Site"], T["Group:Site"] = sign(site), sign(group) * sign(site)
    parts = {k: set(k.split(":")) - {""} for k in T}
    X = lambda names: np.column_stack([T[k] for k in names]) if names else np.zeros((len(M), 0))
    rows, ms = [], {}
    for w, c in _WITHIN.items():
        y = M @ np.array(c) / 2.0
        df, sse = len(M) - len(T), _rss(X(list(T)), y)
        ms[w or "between"] = (sse / df, df)
        for t in T:
            if not w and not t:
                continue
            base = [k for k in T if k != t and (ss_type == 3 or not parts[t] <= parts[k])]
            ss = _rss(X(base), y) - _rss(X(base + [t]), y)
            F = ss / (sse / df)
            rows.append({"effect": ":".join(v for v in (t, w) if v), "F": F, "df": df, "p": stats.f.sf(F, 1, df), "eta2p": ss / (ss + sse)})
    return pd.DataFrame(rows).set_index("effect"), ms


def posthoc(M, group, ms, factor):
    """Fisher LSD on the Group x factor means (averaged over the other within factor). Within a group the error is
    the factor's within-subject mean square. Between groups: "pooled" (between and within error, Satterthwaite df),
    "between" (between-subject error alone, as the paper's Source data 1) and the t-tests of reading (b)."""
    c = np.array(_WITHIN[factor])
    level = {0: M[:, c < 0].mean(1), 1: M[:, c > 0].mean(1)}
    names = ("small", "large") if factor == "Magnitude" else ("Standard", "EFT")
    (mb, db), (mw, dw) = ms["between"], ms[factor]
    rows = []
    for g, gn in ((False, "controls"), (True, "patients")):
        k = group == g
        d = (level[1] - level[0])[k].mean()
        rows.append({"comparison": f"{gn}: {names[1]} - {names[0]}", "mean_1": level[1][k].mean(), "mean_2": level[0][k].mean(), "difference": d,
                     "p_fisher": 2 * stats.t.sf(abs(d) / np.sqrt(mw / k.sum()), dw), "p_ttest": stats.ttest_rel(level[1][k], level[0][k]).pvalue})
    h = 1 / group.sum() + 1 / (~group).sum()
    sat = (mb + mw) ** 2 / (mb ** 2 / db + mw ** 2 / dw)
    for j in (0, 1):
        a, b = level[j][group], level[j][~group]
        d = a.mean() - b.mean()
        rows.append({"comparison": f"{names[j]}: patients - controls", "mean_1": a.mean(), "mean_2": b.mean(), "difference": d,
                     "p_fisher": 2 * stats.t.sf(abs(d) / np.sqrt((mb + mw) / 4 * h), sat), "p_ttest": stats.ttest_ind(a, b).pvalue,
                     "p_between_error": 2 * stats.t.sf(abs(d) / np.sqrt(mb / 2 * h), db)})
    return pd.DataFrame(rows).set_index("comparison")


def lsm_tests(M, group, site, ms):
    """Fisher LSD, large against small rewards within each group, on least squares means (sites weighted equally).
    The error is the Magnitude within-subject mean square of the model with site, as in posthoc."""
    d = M @ np.array(_WITHIN["Magnitude"]) / 2.0
    mw, dw = ms["Magnitude"]
    rows = []
    for g, gn in ((False, "controls"), (True, "patients")):
        cells = [d[(group == g) & (site == s)] for s in (False, True)]
        diff, se = np.mean([c.mean() for c in cells]), np.sqrt(mw * sum(1 / len(c) for c in cells) / 4)
        rows.append({"comparison": f"{gn}: large - small", "difference": diff, "p_fisher": 2 * stats.t.sf(abs(diff) / se, dw)})
    return pd.DataFrame(rows).set_index("comparison")


def bf10(a, b, scale=0.5 ** 0.5):
    """Two-sided JZS Bayes factor of an independent-samples t-test (Rouder et al. 2009), as JASP computes it."""
    t = stats.ttest_ind(a, b).statistic
    v, n = len(a) + len(b) - 2, len(a) * len(b) / (len(a) + len(b))
    f = lambda g: ((1 + n * g * scale ** 2) ** -0.5 * (1 + t * t / ((1 + n * g * scale ** 2) * v)) ** (-(v + 1) / 2)
                   * (2 * np.pi) ** -0.5 * g ** -1.5 * np.exp(-1 / (2 * g)))
    return integrate.quad(f, 0, np.inf)[0] / (1 + t * t / v) ** (-(v + 1) / 2)


# --- lesion maps ---------------------------------------------------------------

def _zip():
    return zipfile.ZipFile(io.BytesIO(read("vmpfc_nii.zip")))


def lesion_bytes(patient):
    return _zip().read(f"vmpfc_nii/{patient}.nii")


def decode_roi(data, shape=(181, 217, 181)):
    """An MRIcro ROI: per slice, two 16-bit words (slice number from 1, length in words including these two), then
    pairs of (first pixel from 1, run length) along x then y. The shape is that of the overlap map."""
    w, i = np.frombuffer(data, "<u2").astype(int), 0
    vol = np.zeros(shape, bool)
    while i < len(w):
        s, n = w[i], w[i + 1]
        flat = np.zeros(shape[0] * shape[1], bool)
        for first, length in w[i + 2:i + n].reshape(-1, 2):
            flat[first - 1:first - 1 + length] = True
        vol[:, :, s - 1] = flat.reshape(shape[:2], order="F")
        i += n
    return vol


def overlap_image():
    return nib.Nifti1Image.from_bytes(_zip().read("vmpfc_nii/overlap.nii"))


def overlap_map():
    """The deposited overlap of the 12 lesions, and the x coordinate (mm) of each column."""
    im = overlap_image()
    a = np.asarray(im.dataobj).astype(int)
    return a, im.affine[0, 0] * np.arange(a.shape[0]) + im.affine[0, 3]


def brodmann_image():
    data = urllib.request.urlopen(ATLAS_URL, timeout=120).read()
    if hashlib.sha256(data).hexdigest() != ATLAS_SHA256:
        raise ValueError("unexpected Brodmann template")
    return nib.Nifti1Image.from_bytes(gzip.decompress(data))
