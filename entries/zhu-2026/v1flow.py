"""Loading and measures for Zhu et al., eLife 103255 (Dryad 7m0cfxq94, version id 414567).

The registry stages the files at /tmp/dryad/<id>/<version id>/ (docs/archives/dryad.md); they are read
there, in place, into memory. They are MATLAB 7.3 files (HDF5), so arrays come out transposed.

Where the parameters come from:
- Rate window 0.05 to 0.5 s, 8x8 dva objects, index formulas, two-factor ANOVA per trial: the claims
  file's header (INDEX, ANOVA), from Methods, "Modulation index for border ownership".
- CCG smoothing kernel, flanks 50 to 100 ms, 7 (or 10) SD, 10 ms limit, 13 ms asymmetry window: the
  header (CCG), from Methods, "Cross-correlograms (CCGs)".
- Jitter-corrected CCG: Methods, same section, and the paper's code (analyze_ccgs.m, jitter.m).
- SD of the flanks with n - 1: MATLAB's std, as in get_significant_ccgs.m.
- Sign test: exact binomial, zeros dropped. MATLAB's signtest uses the exact form below 100 values and a
  normal approximation above; a standard choice, both are available here (`method`).
- Rank-sum test: normal approximation with tie and continuity correction, MATLAB's form for these sizes.
"""
import hashlib
import json
import urllib.request
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
from scipy import stats

DATASET, VERSION = "7m0cfxq94", "414567"
ROOT = Path("/tmp") / "dryad" / DATASET / VERSION  # where the registry stages Dryad files
API = "https://datadryad.org/api/v2/versions"
PENS = (1, 2, 3, 4)
LAYER = {1: "5/6", 2: "4C", 3: "4A/B", 4: "2/3", 5: "WM"}          # the files' cluster_layerID_label
CCG_LAYER = {"56": "5/6", "4C": "4C", "4AB": "4A/B", "23": "2/3", "WM": "WM"}
COMBOS = ("4C-2/3", "4A/B-2/3", "4C-5/6", "4A/B-5/6")
LAGS = np.arange(-100, 101)
KERNEL = np.array([0.05, 0.25, 0.4, 0.25, 0.05])
FLANK = np.abs(LAGS) >= 50                                         # Methods: 100 >= |lag| >= 50 ms
CODE_FLANK = (LAGS <= -51) | (LAGS >= 50)                          # get_significant_ccgs.m, columns 1:50 and 151:201
T0 = 0.3                                                           # s of blank before onset in `spiketrain`


# ---------------------------------------------------------------- loading

def published_digests():
    """{file name: SHA-256} from Dryad's public file list of the pinned version."""
    with urllib.request.urlopen(f"{API}/{VERSION}/files", timeout=60) as r:
        files = json.load(r)["_embedded"]["stash:files"]
    return {f["path"]: f["digest"] for f in files}


def sha256(name):
    return hashlib.sha256((ROOT / name).read_bytes()).hexdigest()


def _text(h, ref):
    return "".join(map(chr, h[ref][()].ravel()))


def load_session(pen):
    """One penetration: spikes (trials, 1 ms bins, neurons), the trial table, stored values per neuron."""
    with h5py.File(ROOT / f"data_BO_session{pen}.mat", "r") as h:
        g = h["data_BO"]
        trials = pd.DataFrame(g["trial_condition_ID"][()].T.astype(int), columns=["side", "lc", "ori", "size"])
        p = g["p_anova"][()].T
        neurons = pd.DataFrame({"pen": pen, "neuron": np.arange(p.shape[0]), "depth": g["cluster_depth"][()].ravel(),
                                "layer": [LAYER[int(i)] for i in g["cluster_layerID"][()].ravel()],
                                "bo": g["BO_index"][()].ravel(), "lci": g["LC_index"][()].ravel(),
                                "p_side": p[:, 0], "p_lc": p[:, 1], "p_int": p[:, 2]})
        return {"pen": pen, "spikes": g["spiketrain"][()].transpose(2, 1, 0), "trials": trials, "neurons": neurons,
                "layer_depth": g["layer_depth"][()].ravel(),
                "labels": {k: _text(h, g[k][()].ravel()[0]) for k in g if k.endswith("_label")}}


def load_ccgs(condition):
    """The stored significant pairs of a condition ("CRF" or "nCRF"): a table, raw and smoothed CCGs."""
    with h5py.File(ROOT / f"data_ccg_{condition}.mat", "r") as h:
        g = h[[k for k in h if not k.startswith("#")][0]]
        fields = sorted(g)
        columns = {}
        for k in fields:
            if g[k].shape[0] == 1:
                v = g[k][()].ravel()
                columns[k] = [_text(h, r) for r in v] if g[k].dtype == object else v.astype(float)
        raw, smooth = g["CCG"][()].T.astype(float), g["CCG_smoothed"][()].T.astype(float)
    t = pd.DataFrame(columns).rename(columns={"id_session": "pen", "PeakLag": "pl", "Asymmetry": "asym"})
    t["pen"] = t.pen.astype(int)
    t["ref"] = t.first_ref_neuron_layer.map(CCG_LAYER)
    t["target"] = t.second_tgt_neuron_layer.map(CCG_LAYER)
    t["combo"] = t.ref + "-" + t.target
    return t, raw, smooth, fields


# ---------------------------------------------------------------- border ownership from spikes

def rates(session, start=0.05, stop=0.5):
    """Spike rate per trial and neuron in a window after stimulus onset."""
    a, b = round((T0 + start) * 1000), round((T0 + stop) * 1000)
    return session["spikes"][:, a:b].sum(1).astype(float) / (stop - start)


def condition_means(session, r, size=2):
    """Mean rate per side, local contrast, orientation and neuron (size code 2 is 8x8 dva)."""
    t = session["trials"]
    return np.array([[[r[((t.side == s) & (t.lc == c) & (t.ori == o) & (t["size"] == size)).values].mean(0)
                       for o in (1, 2, 3, 4)] for c in (1, 2)] for s in (1, 2)])


def indices(means, ori):
    """Ownership and local contrast index at one orientation code; Rmax over all 16 conditions of 8x8 dva."""
    m, rmax = means[:, :, ori - 1], means.max((0, 1, 2))
    with np.errstate(divide="ignore", invalid="ignore"):
        return (m[0].mean(0) - m[1].mean(0)) / rmax, (m[:, 0].mean(0) - m[:, 1].mean(0)) / rmax


def anova(session, r, ori):
    """p of side, local contrast and interaction per neuron, one value per trial (balanced two-way ANOVA)."""
    t = session["trials"]
    k = ((t.ori == ori) & (t["size"] == 2)).values
    y, s, c = r[k], t.side[k].values, t.lc[k].values
    cells = [[y[(s == i) & (c == j)] for j in (1, 2)] for i in (1, 2)]
    n = len(y) // 4
    assert all(len(x) == n for row in cells for x in row), "unbalanced"
    m, grand = np.array([[x.mean(0) for x in row] for row in cells]), y.mean(0)
    sse = sum(((x - x.mean(0)) ** 2).sum(0) for row in cells for x in row)
    ss_side = 2 * n * ((m.mean(1) - grand) ** 2).sum(0)
    ss_lc = 2 * n * ((m.mean(0) - grand) ** 2).sum(0)
    ss_int = n * ((m - grand) ** 2).sum((0, 1)) - ss_side - ss_lc
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.array([stats.f.sf(np.maximum(x, 0) / (sse / (4 * n - 4)), 1, 4 * n - 4)
                         for x in (ss_side, ss_lc, ss_int)]).T


def shared_spikes(session):
    """Fraction of the smaller unit's 1 ms bins with a spike that also hold one of the other unit's, per pair,
    and the same after shifting one unit by a trial (the chance level)."""
    x = (session["spikes"] > 0).transpose(2, 0, 1).astype(np.float32)
    flat, moved = x.reshape(len(x), -1), np.roll(x, 1, axis=1).reshape(len(x), -1)
    n = flat.sum(1)
    least = np.minimum.outer(n, n)
    return flat @ flat.T / least, flat @ moved.T / least, n


# ---------------------------------------------------------------- CCGs

def smooth(raw):
    return np.apply_along_axis(np.convolve, 1, raw, KERNEL, "same")


def asymmetry(s):
    """Sum over 0 to 13 ms minus sum over -13 to 0 ms."""
    return s[:, (LAGS >= 0) & (LAGS <= 13)].sum(1) - s[:, (LAGS >= -13) & (LAGS <= 0)].sum(1)


def peak_sd(s, flank=FLANK):
    """Height of the peak above the flank mean, in SD of the flanks."""
    return (s.max(1) - s[:, flank].mean(1)) / s[:, flank].std(1, ddof=1)


def _jittered(x, width=25):
    psth = x.mean(0)
    counts = x.reshape(len(x), -1, width).sum(2)
    expected = psth.reshape(-1, width).sum(1)
    expected[expected == 0] = 1e-9
    return np.repeat(counts / expected, width, axis=1) * psth


def ccg(x, y):
    """Jitter-corrected CCG of two binary (trials, bins) arrays; positive lag means x leads y."""
    x, y = x.astype(float), y.astype(float)
    xj, yj, n = _jittered(x), _jittered(y), x.shape[1]
    out = []
    for lag in LAGS:
        a, b = (slice(0, n - lag), slice(lag, n)) if lag >= 0 else (slice(-lag, n), slice(0, n + lag))
        value = 0.0
        for sign, u, v in ((1, x, y), (-1, xj, yj)):
            norm = np.sqrt(u[:, a].sum() * v[:, b].sum())
            value += sign * (u[:, a] * v[:, b]).sum() / norm if norm > 0 else 0.0
        out.append(value)
    return np.array(out)


def identify_pairs(table, neurons, tol=1e-9):
    """For each stored nCRF pair, the (reference, target) neurons of its layers whose indices give the stored
    geometric means MI_BO and MI_LC: a list per pair, of length 1 when the pair is identified."""
    found = []
    by = {(p, l): g for (p, l), g in neurons.groupby(["pen", "layer"])}
    for r in table.itertuples():
        j, k = by[(r.pen, r.ref)], by[(r.pen, r.target)]
        miss = (np.abs(np.sqrt(np.abs(np.outer(j.bo, k.bo))) - r.MI_BO)
                + np.abs(np.sqrt(np.abs(np.outer(j.lci, k.lci))) - r.MI_LC))
        found.append([(int(j.neuron.values[a]), int(k.neuron.values[b])) for a, b in np.argwhere(miss < tol)])
    return found


# ---------------------------------------------------------------- tests

def sign_test(x, method="exact"):
    x = np.asarray(x, float)
    x = x[np.isfinite(x) & (x != 0)]
    up, n = int((x > 0).sum()), len(x)
    if n == 0:
        return np.nan
    if method == "exact":
        return stats.binomtest(up, n).pvalue
    d = 2 * up - n
    return 2 * stats.norm.sf(abs(d - np.sign(d)) / np.sqrt(n))


def compare(crf, ncrf, column, combos=COMBOS):
    """CRF against nCRF per combination: medians, mean ranks and the two-sided rank-sum test."""
    rows = []
    for c in combos:
        x, y = crf.loc[crf.combo == c, column].values, ncrf.loc[ncrf.combo == c, column].values
        if len(x) == 0 or len(y) == 0:
            rows.append({"combo": c, "n_crf": len(x), "n_ncrf": len(y)})
            continue
        rank = stats.rankdata(np.r_[x, y])
        mx, my = np.median(x), np.median(y)
        rx, ry = rank[:len(x)].mean(), rank[len(x):].mean()
        rows.append({"combo": c, "n_crf": len(x), "n_ncrf": len(y), "crf": mx, "ncrf": my, "shift": my - mx,
                     "rank_crf": rx, "rank_ncrf": ry,
                     "p": stats.mannwhitneyu(x, y, alternative="two-sided", method="asymptotic").pvalue,
                     "lower": my < mx or (my == mx and ry < rx)})
    return pd.DataFrame(rows)


def within(value, expected, tolerance):
    return bool(abs(value - expected) <= tolerance + 1e-12)
