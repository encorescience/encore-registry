"""Load and measure the ferret A1 imaging data of Gaucher et al. (2020), DRYAD:9ghx3ffd9, version 68505.

The deposit holds no response traces. Per ferret neuron it holds: a position on the common A1 template, a best
frequency (BF) and a selection flag (utils.zip, utils/globalCoord/<ferret>_globalCoord.mat), and an automatic and a
visual count of tuning peaks (<ferret>_manualPeaks_allROI.mat). Four deposited vector figures (ferretTonotopy*.svg)
plot one point per neuron with up to three peaks (position on the tonotopic axis, BF or peak 2).
ferretCumulativeDistribution.svg and miceCumulativeDistribution.svg hold the authors' cumulative curves for all neurons, one step per neuron or tie, so each
neuron's distance from the median can be read back (`curve_values`). Those points and curves are read here as data.

Where each choice comes from ("script" is a Matlab file of the deposit, the paper's own code):

- fields: an imaging field is a run of consecutive neurons with one recorded depth (third column of finalCoord). The
  files give no field label. That this recovers the fields is shown in the notebook (32 fields, 3604 neurons).
- fields used: `goodAreas.m` lists the fields kept, by a number the files do not carry. They are found here as the
  fields where most neurons were inspected by eye (figure_review_2.m inspects every neuron of the kept fields).
- class: the visual count, or the automatic count where there is no visual one (every script,
  `newPeaks(isnan(newPeaks)) = Peaks(isnan(newPeaks))`); 1 single-peaked, 2 double-peaked, 3 or more complex.
- sensitive: the flag `idx` of the globalCoord files. ASSUMPTION: it is the paper's "frequency sensitive"
  (`idx = selidx` in both figure scripts, selidx being the ANOVA result); the files do not define it.
- position: the scaling, shift and projection of "Fig 4a-b" and "Fig 4d" of tonotopy_paper_figures.m, whose axis
  coordinates (`taxis`) are AXIS below. It grows from the dorsal to the ventral end.
- field width: the scripts divide by 512 pixels times getPixelSize(zoom). The zoom is not in the files; the width is
  found from the cumulative curves (`field_widths`).
- exponential fit: 'exp1' of Matlab's `fit` with Normalize and Robust on ("Fig 4d"), and plain least squares.
"""

import io
import os
import re
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import io as sio
from scipy import optimize, stats

DATASET, VERSION = "9ghx3ffd9", "68505"
# Dryad files are staged by the registry at a fixed place (docs/archives/dryad.md) and read there, in place.
STAGED = Path(os.sep) / "tmp" / "dryad" / DATASET / VERSION
FERRETS = ["Leela", "Nala", "Elsa", "Bender", "Anna", "Harambe", "Coral", "Naja"]     # order of the scripts
GCAMP6M = ["Elsa", "Harambe", "Coral", "Naja"]          # tonotopy_paper_supplementary_figures.m, "Fig 2-supp 2 ad"
GCAMP6F = ["Leela", "Nala", "Bender", "Anna"]           # same place
AXIS = ((254.1, 4968.7), (2121.3, 2074.6))              # taxis, "Fig 4d - BF projection on tonotopic axis"
WIDTHS = [0.2, 0.25, 0.32, 0.4, 1.0]                    # mm; getPixelSize.m for zoom 5, 4, 3, 2, 1
CLASSES = {1: "single", 2: "double", 3: "complex"}
FIELD = ["ferret", "field"]


def read(name):
    return (STAGED / name).read_bytes()


def world_limit(mat):
    """XWorldLimits(2) of the template's imref2d object, from the file's Matlab object store: the one value above
    1000 after the image size (553 x 553)."""
    raw = mat["__function_workspace__"].tobytes()
    d = np.frombuffer(raw[:len(raw) // 8 * 8], dtype="<f8")
    k = next(i for i in range(len(d) - 1) if d[i] == 553 and d[i + 1] == 553)
    return next(v for v in d[k + 2:k + 30] if v > 1000)


def labels(name):
    m = sio.loadmat(io.BytesIO(read(f"{name}_manualPeaks_allROI.mat")))
    return m["Peaks"].ravel().astype(float), m["newPeaks"].ravel().astype(float)


def load_ferrets():
    """One row per ferret neuron, all fields. Returns the table and, per ferret, the tones presented (Hz)."""
    archive = zipfile.ZipFile(io.BytesIO(read("utils.zip")))
    get = lambda n: sio.loadmat(io.BytesIO(archive.read(f"utils/globalCoord/{n}.mat")))
    shift = get("globalCoord_Correction")["xyCorrection"].ravel()
    (x1, y1), (x2, y2) = AXIS
    slope = (y2 - y1) / (x2 - x1)
    offset = y1 - slope * x1
    rows, tones, ref = [], {}, None
    for f in FERRETS:
        mat = get(f"{f}_globalCoord")
        out, limit = mat["out"][0, 0], world_limit(mat)
        ref = ref or limit
        xyz = out["finalCoord"].astype(float)
        auto, manual = labels(f)
        d = pd.DataFrame({"ferret": f, "depth": xyz[:, 2], "x": xyz[:, 0] / (limit / ref) + shift[0],
                          "y": xyz[:, 1] / (limit / ref) + shift[1], "x_raw": xyz[:, 0], "y_raw": xyz[:, 1],
                          "bf_stored": out["BFs"].ravel(), "sensitive": out["idx"].ravel().astype(bool),
                          "auto": auto, "manual": manual})
        d["field"] = np.r_[0, np.cumsum(np.diff(d.depth) != 0)] + 1
        foot = (d.y + d.x / slope - offset) / (slope + 1 / slope)          # foot of the perpendicular on the axis
        d["position"] = foot * np.hypot(1, slope)
        tones[f] = out["fList"].ravel()
        rows.append(d)
    n = pd.concat(rows, ignore_index=True)
    n["peaks"] = n.manual.fillna(n.auto).astype(int)
    n["cls"] = n.peaks.clip(upper=3)
    n["used"] = n.groupby(FIELD).manual.transform(lambda v: v.notna().mean() > 0.6)
    return n, tones


def svg_points(name):
    """Position (um) and frequency (Hz) of every neuron in a ferretTonotopy figure, from its axes' tick marks, which
    are at 0, 500, ... um and at 1, 10 and 100 kHz (the three long ticks of the log axis)."""
    s = re.sub(r"\s+", " ", read(name).decode())
    p = np.array(re.findall(r'translate\(([-\d.]+),([-\d.]+)\)"[^>]*> ?<circle r="1\.6667"', s), float)
    xt = [float(v) for v in re.findall(r'<line y2="448\.4" style="fill:none;" x1="([\d.]+)"', s)]
    yt = sorted({float(v) for v in re.findall(r'<line y2="([\d.]+)" style="fill:none;" x1="94" x2="88\.6"', s)})
    return (p[:, 0] - xt[0]) / (xt[1] - xt[0]) * 500, 10 ** (5 - (p[:, 1] - yt[0]) / (yt[2] - yt[0]) * 2)


def svg_fit(name):
    """The authors' fitted curve in a ferretTonotopy figure: position (um) and frequency (Hz)."""
    s = re.sub(r"\s+", " ", read(name).decode())
    path = max(re.findall(r'<path d="(M[^"Z]*)"', s), key=len)
    v = np.array(re.findall(r"(-?[\d.]+) (-?[\d.]+)", path), float)
    xt = [float(t) for t in re.findall(r'<line y2="448\.4" style="fill:none;" x1="([\d.]+)"', s)]
    yt = sorted({float(t) for t in re.findall(r'<line y2="([\d.]+)" style="fill:none;" x1="94" x2="88\.6"', s)})
    return (v[:, 0] - xt[0]) / (xt[1] - xt[0]) * 500, 10 ** (5 - (v[:, 1] - yt[0]) / (yt[2] - yt[0]) * 2)


def add_figure_bfs(used, tones):
    """Add `bf_figure` and `peak2` to the neurons used, by matching the figures' points to the neurons in order of
    position. Returns a table of how well they match."""
    known = np.unique(np.concatenate(list(tones.values())))
    used["bf_figure"], used["peak2"] = np.nan, np.nan
    report = []
    for name, peaks, column in [("Single", 1, "bf_figure"), ("Double", 2, "bf_figure"),
                                ("Peak2", 2, "peak2"), ("Complex", 3, "bf_figure")]:
        pos, hz = svg_points(f"ferretTonotopy{name}.svg")
        g = used[used.peaks == peaks].sort_values("position", kind="stable")
        pos, hz = pos[np.argsort(pos, kind="stable")], hz[np.argsort(pos, kind="stable")]
        tone = known[np.abs(np.log(hz[:, None] / known)).argmin(1)]
        report.append({"figure": name, "points": len(pos), "neurons": len(g),
                       "max position difference (um)": np.abs(g.position - g.position.min() - pos).max(),
                       "max distance to a tone (oct)": np.abs(np.log2(hz / tone)).max()})
        used.loc[g.index, column] = tone
    return pd.DataFrame(report)


def curves(species="ferret"):
    """The five cumulative curves of <species>CumulativeDistribution.svg ("ferret" or "mice"), in the order of the file:
    single, double, peak 2, all neurons, complex ("Fig 2c / 5d" plots them in this order). Each is the distance from the
    median (oct/mm) and the cumulative fraction, from the grid lines (1, 3, ... oct/mm; 0 to 100%)."""
    s = re.sub(r"\s+", " ", read(f"{species}CumulativeDistribution.svg").decode())
    gx = sorted({float(v) for v in re.findall(r'<line y2="39" style="fill:none;" x1="([\d.]+)" x2="\1"', s)} - {96.0})
    out = []
    for p in re.findall(r'<path d="(M96 443[^"]*)"', s):
        v = np.array(re.findall(r"(-?[\d.]+) (-?[\d.]+)", p), float)
        out.append(((v[:, 0] - gx[0]) / (gx[1] - gx[0]) * 2 + 1, (443 - v[:, 1]) / (443 - 39)))
    return out


def curve_values(x, f, most, tolerance=0.02):
    """The values behind an empirical cumulative curve: the smallest number of neurons (50 to `most`) that makes every
    step a whole number of neurons, and one value per neuron. Returns the values and the largest departure of a step from
    a whole number (neurons)."""
    step = np.diff(f)
    at, step = x[1:][step > 1e-5], step[step > 1e-5]
    for n in range(50, most + 1):
        off = np.abs(step * n - np.round(step * n)).max()
        if off < tolerance:
            return np.repeat(at, np.round(step * n).astype(int)), off
    raise ValueError("no number of neurons fits the steps")


def field_widths(used):
    """Width (mm) of each field: the value of WIDTHS for which the distances computed here give the authors' curves.
    Starts from the width that puts most of a field's distances on a step of the curves, then changes single fields
    while that lowers the mismatch. Returns the widths, the mismatch (neurons), and the smallest mismatch after
    changing any one field."""
    target = curves()[:3]
    cols = [(1, "bf_figure"), (2, "bf_figure"), (2, "peak2")]
    dist = [{k: np.abs(np.log2(g[c].median() / g[c].values)) for k, g in used[used.peaks == p].groupby(FIELD)}
            for p, c in cols]

    def mismatch(w):
        total = 0
        for (x, f), d in zip(target, dist):
            v = np.sort(np.concatenate([a / w[k] for k, a in d.items()]))
            steps = np.unique(np.round(x, 3))
            mid = (steps[1:] + steps[:-1]) / 2
            theirs = np.maximum.accumulate(f)[np.searchsorted(x, mid) - 1]
            total += np.abs(theirs - np.searchsorted(v, mid) / len(v)).max() * len(v)
        return total

    keys, w = list(dist[0]), {}
    for k in keys:
        hits = [sum((np.abs(a[a > 0][:, None] / c - np.unique(x)).min(1) < 1e-4).sum()
                    for (x, _), a in zip(target, (d[k] for d in dist)) if (a > 0).any()) for c in WIDTHS]
        w[k] = WIDTHS[int(np.argmax(hits))]
    best = mismatch(w)
    for _ in range(5):
        before = best
        for k in keys:
            for c in WIDTHS:
                m = mismatch({**w, k: c})
                if m < best - 1e-6:
                    w[k], best = c, m
        if best == before:
            break
    other = min(mismatch({**w, k: c}) for k in keys for c in WIDTHS if c != w[k])
    return w, best, other


def eligible(d, minimum=3):
    """The neurons in fields with at least `minimum` of each class (Methods, Quantification of local BF variability)."""
    n = d.groupby(FIELD + ["cls"]).size().unstack(fill_value=0).reindex(columns=[1, 2, 3], fill_value=0)
    ok = set(n.index[(n >= minimum).all(axis=1)])
    return d[[k in ok for k in zip(d.ferret, d.field)]].copy()


def local_distance(d, column, group="class", itself=True, center="median", center_column=None):
    """|octaves| between each neuron's frequency and the center of its reference group in the field (claims file,
    P3). group: 'class' or 'all'; itself: keep the neuron in its group; center: 'median', 'mean' (of Hz) or
    'log mean' (of octaves). The scripts use class, itself, median."""
    out = pd.Series(np.nan, index=d.index)
    for _, g in d.groupby(FIELD + (["cls"] if group == "class" else [])):
        v, ref = g[column].values, g[center_column or column].values
        for i, ix in enumerate(g.index):
            u = ref if itself else np.delete(ref, i)
            c = {"median": np.median, "mean": np.mean, "log mean": stats.gmean}[center](u)
            out[ix] = abs(np.log2(v[i] / c))
    return out


def exp_fit(x, y, robust):
    """y = a exp(b z), z the standardised position, by least squares on Hz; robust: Matlab's bisquare weights
    (tuning 4.685, leverage-adjusted residuals, median absolute residual / 0.6745). Returns a function of x."""
    m, s = x.mean(), x.std(ddof=1)
    z = (x - m) / s
    solve = lambda w, p: optimize.least_squares(
        lambda q: np.sqrt(w) * (q[0] * np.exp(q[1] * z) - y / 1e4), p, xtol=1e-12, ftol=1e-12).x
    b, a = np.polyfit(z, np.log(y / 1e4), 1)
    p = solve(np.ones(len(y)), [np.exp(a), b])
    for _ in range(200 if robust else 0):
        e = np.exp(p[1] * z)
        q, _r = np.linalg.qr(np.c_[e, p[0] * z * e])
        r = (y / 1e4 - p[0] * e) / np.sqrt(1 - np.minimum(0.9999, (q ** 2).sum(1)))
        u = r / (4.685 * np.median(np.sort(np.abs(r))[1:]) / 0.6745)
        new = solve(np.where(np.abs(u) < 1, (1 - u ** 2) ** 2, 0), p)
        done = np.all(np.abs(new - p) <= 1e-8 * np.abs(p))
        p = new
        if done:
            break
    return lambda t: 1e4 * p[0] * np.exp(p[1] * (t - m) / s)


def fit_distance(d, column, fit):
    """|octaves| of each neuron from its class's fitted gradient; fit: 'Hz', 'Hz robust' or 'octaves' (a line)."""
    x, y = d.position.values, d[column].values
    if fit == "octaves":
        curve = 2 ** np.polyval(np.polyfit(x, np.log2(y), 1), x)
    else:
        curve = exp_fit(x, y, fit == "Hz robust")(x)
    return np.abs(np.log2(y / curve))


def ttest(a, b):
    """Unpaired two-sided Student's t-test with pooled variance (claims file, P4)."""
    r = stats.ttest_ind(a, b)
    return f"t = {r.statistic:.2f}, p = {r.pvalue:.2g}"


def lrt(k1, n1, k2, n2):
    """Likelihood ratio test of two proportions (claims file, P5; the scripts' formula)."""
    r = stats.chi2_contingency([[k1, n1 - k1], [k2, n2 - k2]], correction=False, lambda_="log-likelihood")
    return r.statistic, r.pvalue


def in_range(bf, center, width, slope=2.93):
    """Whether each BF is in the range expected around `center`: slope (oct/mm, 2.93 in ferrets) times width (mm),
    half to each side (modelTonotopy.m)."""
    return np.abs(np.log2(bf / center)) <= slope * width / 2
