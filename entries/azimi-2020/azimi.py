"""Loading and measures for DRYAD:931zcrjgk, the source data of Azimi et al. (2020).

Azimi, Barzan, Spoida, Surdin, Wollenweber, Mark, Herlitze & Jancke (2020), eLife,
doi:10.7554/eLife.53552. The dataset is one MATLAB file with a struct array of twelve `table`
objects, one or two per figure. Each table row is one animal (or one unit) and each variable one
condition. The file is read in place at the path Dryad files are staged at (docs/archives/dryad.md);
nothing is written.

The tables carry no time axis, sampling rate or units. The times below come from the paper and were
checked against the traces (notebook, "Data check").

Where the parameters come from:

- Stimulus timing. Methods, "Visual stimuli and DRN photostimulation": gratings of 200 ms every 3 s,
  200 ms pre-stimulus time, photostimulation from 2.5 s after recording onset for 16 s; in the
  contrast series, photostimulation starts 700 ms before the grating and lasts to the end. The
  file gives no times for the contrast tables, so the grating's onset is taken from the traces of the two
  anesthetized tables (notebook, "Data check"). The light's ripple is there from their first sample, which
  in Figure 9, figure supplement 1 is 0.98 s before the grating. The awake table is given the onset of that
  table (an assumption), as the paper says the same paradigm was used; earlier onsets are shown.
- Sampling. Imaging tables have 1500 samples for the 30 s of a condition, so 50 Hz (the Methods give
  a camera rate of 100 Hz). The contrast tables are at the same rate (an inference, see the
  notebook). MUA is in 200 ms bins (Methods, MUA).
- MUA timing (an assumption). The MUA traces last 34 s, not 30, so stimulus times cannot be taken from the
  Methods alone. Two timelines are run. "4.2/6.5": first grating at 4.2 s (4 s of extra recording, then
  the 0.2 s of the Methods), photostimulation 2.3 s later as the Methods have it; the mean response is
  centred near 4.47 s, which fits this better. "4.4/6.7": photostimulation at 6.7 s, as the claims file
  reads it off the paper's figures. The first is the main one.
- Windows w1 (400 ms around the peak) and w2 (200 ms before the stimulus; 1 s for MUA), and the
  normalizations. Methods, "Data analysis" and "In vivo extracellular multi-unit recording"; Figure 5
  and Figure 5, figure supplement 1 legends.
- Tests. "one sided t test: one-sample, two-sample, and paired t test with permutation correction for
  multiple comparisons" (Statistical analysis). The permutation correction is not described; the
  readings are the claims file's.
- Peak search (an assumption). The paper gives no window in which a peak is sought. It is the first 1 s
  after the grating, in the stimulus trains and in the contrast series alike (SEARCH). It can change
  an outcome, so the notebook shows other windows, up to the next grating or the end of the trace.
- Evoked component. Vph minus Sph (Methods, Data analysis; claims file, header), computed here. The
  deposited column Vph_Sph is the same except in the awake table (notebook, "Data check").
- Standard choice that the paper does not give: the Naka-Rushton fits start from a grid of values with
  Rmax, c50 and n positive.
"""

from __future__ import annotations

import hashlib
import io
import itertools
import struct
from pathlib import Path

import numpy as np
import scipy.io
from scipy import stats
from scipy.io.matlab._mio5 import MatFile5Reader
from scipy.optimize import least_squares

DATASET, VERSION = "931zcrjgk", "56799"
PATH = Path("/", "tmp", "dryad", DATASET, VERSION, "Azimietal2020_eLife.mat")

FS = 50.0                                   # imaging samples per second
STIM = 10 + 150 * np.arange(10)             # imaging: grating onsets (0.2 s, then every 3 s)
PS = slice(125, 925)                        # imaging: 2.5 to 18.5 s
EARLY = slice(125 + 35, 125 + 345)          # 0.7 to 6.9 s after photostimulation onset (claims file)
DURING = slice(1, 7)                        # stimuli 2 to 7
SEARCH = 50                                 # samples after a grating in which a peak is sought, 1 s (assumption)

BIN = 0.2                                   # MUA bin, s
TIMELINES = {"4.2/6.5": (21, 6.5), "4.4/6.7": (22, 6.7)}   # MUA: bin of the first grating, photostimulation onset (s)
CONTRASTS = (100, 50, 25, 12, 6)
FRACTION = np.array([1.0, 0.5, 0.25, 0.125, 0.0625])


# ---------------------------------------------------------------- loading

def sha256() -> str:
    with open(PATH, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def load() -> dict[str, dict[str, np.ndarray]]:
    """{figure name: {variable: rows x samples}} for every table in the file.

    scipy returns MATLAB `table` objects as opaque references. Their contents are in the file's
    function workspace, itself a MAT-file, whose first cell maps objects to their properties.
    """
    mat = scipy.io.loadmat(str(PATH), struct_as_record=True)
    workspace = mat["__function_workspace__"].tobytes()
    reader = MatFile5Reader(io.BytesIO(b" " * 124 + workspace[:4] + workspace[8:]), struct_as_record=True)
    reader.initialize_read()
    reader.mat_stream.seek(128)
    header, _ = reader.read_var_header()
    cells = reader.read_var_array(header, process=False)["MCOS"][0, 0]["_ObjectMetadata"][0].ravel()
    raw = cells[0].tobytes()
    n_names, *offsets = struct.unpack("<7I", raw[4:32])
    names = [s.decode() for s in raw[40:offsets[0]].split(b"\0")[:n_names]]
    objects = np.frombuffer(raw[offsets[2]:offsets[3]], "<u4").reshape(-1, 6)
    words = np.frombuffer(raw[offsets[3]:offsets[4]], "<u4")[2:]
    properties, i = [], 0
    while i < len(words):
        n = int(words[i])
        properties.append({names[words[i + 1 + 3 * k] - 1]: cells[2 + words[i + 3 + 3 * k]] for k in range(n)})
        i += 1 + 3 * n
        i += i % 2
    out = {}

    def visit(name, value):
        if "_Class" in value.dtype.names:
            props = properties[objects[int(value["_ObjectMetadata"][0].ravel()[4])][4] - 1]
            out[name] = {str(v[0]): (d if d.dtype.kind == "f" else np.array([str(np.ravel(x)[0]) for x in d.ravel()]))
                         for v, d in zip(props["varnames"].ravel(), props["data"].ravel())}
        else:
            for field in value.dtype.names:
                visit(f"{name} {field}", value[0, 0][field])

    for element in mat["Azimietal2020"].ravel():
        visit(str(element["Figure_name"][0]), element["Figure_Data"])
    return out


# ---------------------------------------------------------------- tests

def t_one(x, alternative="less"):
    """One-sided one-sample t test against 0 (Statistical analysis): (mean, SEM, p)."""
    x = np.asarray(x, float)
    return x.mean(), stats.sem(x), stats.ttest_1samp(x, 0, alternative=alternative).pvalue


def fmt(x, alternative="less"):
    m, s, p = t_one(x, alternative)
    return f"{m:+.3f} +/- {s:.3f} (n={len(x)}, p={p:.2g})"


def corrected(diff, reading, alternative="less"):
    """One-sided p-values for diff (animals x comparisons) under a reading of the correction.

    max-t: largest t over all comparisons under every sign flip of the animals' differences;
    flip: a sign-flip p-value for each comparison alone; t: the paired t test's own p-value.
    All sign flips are enumerated, so no random numbers are drawn.
    """
    d = np.asarray(diff, float) * (-1 if alternative == "less" else 1)
    n = len(d)

    squares = (d ** 2).sum(0)                       # unchanged by sign flips

    def t(mean):
        return mean / np.sqrt((squares - n * mean ** 2) / (n - 1) / n)

    observed = t(d.mean(0))
    if reading == "t":
        return stats.t.sf(observed, n - 1)
    flips = np.array(list(itertools.product([1, -1], repeat=n)))
    null = t(flips @ d / n)
    if reading == "max-t":
        return (null.max(1)[:, None] >= observed - 1e-9).mean(0)
    return (null >= observed - 1e-9).mean(0)


CORRECTIONS = ("max-t", "flip", "t")


# ---------------------------------------------------------------- stimulus-train imaging

def normalized(table) -> dict[str, np.ndarray]:
    """Imaging traces divided by each animal's first control peak; S is the mean of S1 and S2, E = Vph - Sph."""
    peak = table["V"][:, STIM[0]:STIM[0] + 50].max(1)[:, None]
    out = {k: table[k] / peak for k in ("V", "Vph", "Sph", "S1", "S2")}
    out["E"] = table["Vph_Sph"] / peak
    out["S"] = (out["S1"] + out["S2"]) / 2
    return out


def windows(n, w1="own", search=SEARCH):
    """Amplitude (w1), baseline (w2) and magnitude, animals x 10 stimuli, for V, Vph and E; w2 for Sph and S."""
    amp, base, mag = {}, {}, {}
    for c in ("V", "Vph", "E", "Sph", "S"):
        base[c] = np.stack([n[c][:, s - 10:s].mean(1) for s in STIM], 1)
    for c in ("V", "Vph", "E"):
        source = n[c] if w1 == "own" else n["V"]
        amp[c] = np.zeros((len(n["V"]), 10))
        for j, s in enumerate(STIM):
            p = s + source[:, s:min(s + search, 1500)].argmax(1)
            amp[c][:, j] = [row[max(q - 10, 0):q + 10].mean() for row, q in zip(n[c], p)]
        mag[c] = np.abs(amp[c] - base[c])
    return amp, base, mag


# ---------------------------------------------------------------- stimulus-train MUA (one row per animal)

def mua_time(n_bins):
    return (np.arange(n_bins) + 0.5) * BIN


def mua_normalized(table):
    """Evoked traces: first 1 s subtracted, divided by the first response in V. E is Vph - Sph before that."""
    raw = {c: table[c] for c in ("V", "Vph", "Sph", "S")}
    raw["E"] = table["Vph"] - table["Sph"]
    out = {c: x - x[:, :5].mean(1, keepdims=True) for c, x in raw.items()}
    first = out["V"][:, 19:26].max(1, keepdims=True)
    return {c: x / first for c, x in out.items()}


def mua_windows(n, w1="own", onset=21, w2_end=0, half=(0.5, 1.0, 0.5)):
    """As `windows`, in 200 ms bins. `half` weights the bins around the peak bin: (.5, 1, .5) is 400 ms.

    w2 is the five bins (1 s) that end `w2_end` bins before the onset bin.
    """
    k = np.asarray(half) / np.sum(half)
    r = len(k) // 2
    amp, base, mag = {}, {}, {}
    on = onset + 15 * np.arange(10)
    for c in n:
        base[c] = np.stack([n[c][:, s - w2_end - 5:s - w2_end].mean(1) for s in on], 1)
    for c in ("V", "Vph", "E"):
        source = n[c] if w1 == "own" else n["V"]
        amp[c] = np.zeros((len(n["V"]), 10))
        for j, s in enumerate(on):
            p = s - 2 + source[:, s - 2:s + 5].argmax(1)
            amp[c][:, j] = [(row[q - r:q + r + 1] * k).sum() for row, q in zip(n[c], p)]
        mag[c] = np.abs(amp[c] - base[c])
    return amp, base, mag


# ---------------------------------------------------------------- regression, Equation 7

def gain_model(pre0, post0, pre1, post1):
    """fr_post = b1 + b2 ph + b3 fr_pre + b4 fr_pre ph; coefficients, standard errors, two-sided p-values."""
    scale = max(pre0.max(), pre1.max())
    pre = np.r_[pre0, pre1] / scale
    post = np.r_[post0, post1] / scale
    ph = np.r_[np.zeros(len(pre0)), np.ones(len(pre1))]
    X = np.c_[np.ones_like(pre), ph, pre, pre * ph]
    b, *_ = np.linalg.lstsq(X, post, rcond=None)
    df = len(post) - 4
    s2 = ((post - X @ b) ** 2).sum() / df
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    return b, se, 2 * stats.t.sf(np.abs(b / se), df)


# ---------------------------------------------------------------- contrast series

def _stop(onset, search):
    return None if search is None else onset + search


def contrast(table, onset, search=SEARCH):
    """Contrast tables divided by each animal's control peak at 100%.

    Returns {condition: animals x contrasts x samples} for V, Vph, E (Vph - Sph) and E_dep (the
    deposited column Vph_Sph), and Sph, S (animals x samples). search: samples after the onset in
    which peaks are sought, None for the rest of the trace.
    """
    peak = table["V_100"][:, onset:_stop(onset, search)].max(1)[:, None]
    out = {"Sph": table["Sph"] / peak}
    s = [table[k] for k in ("S1", "S2", "S") if k in table]
    out["S"] = np.mean(s, 0) / peak
    for c, prefix in (("V", "V_"), ("Vph", "Vph_"), ("E_dep", "Vph_Sph_")):
        out[c] = np.stack([table[f"{prefix}{k}"] / peak for k in CONTRASTS], 1)
    out["E"] = out["Vph"] - out["Sph"][:, None]
    return out


def peaks(traces, onset, search=SEARCH):
    """Peak after the grating's onset, along the last axis."""
    return traces[..., onset:_stop(onset, search)].max(-1)


def around_peak(traces, onset, search=SEARCH, half=10):
    """Mean in w1, 400 ms (20 samples) around each trace's own peak after the onset."""
    p = onset + traces[..., onset:_stop(onset, search)].argmax(-1)
    flat, q = traces.reshape(-1, traces.shape[-1]), p.ravel()
    return np.array([r[max(i - half, 0):i + half].mean() for r, i in zip(flat, q)]).reshape(p.shape)


def naka_rushton(c, rmax, c50, n, r0):
    """Equation 6 in its standard form (claims file, header)."""
    return rmax * c ** n / (c ** n + c50 ** n) + r0


def fit_naka_rushton(y):
    """Least-squares fit to five mean peaks from a grid of starts; returns (parameters, fitted values)."""
    y = np.asarray(y, float)
    best = None
    for c50, n, r0 in itertools.product((0.05, 0.2, 0.6), (0.7, 1.5, 3), (0, y.min())):
        r = least_squares(lambda q: naka_rushton(FRACTION, *q) - y, [max(np.ptp(y), 1e-3), c50, n, r0],
                          bounds=([0, 1e-4, 1e-2, -np.inf], [np.inf, np.inf, np.inf, np.inf]))
        if best is None or r.cost < best.cost - 1e-12:
            best = r
    return best.x, naka_rushton(FRACTION, *best.x)


def r_squared(y, fitted):
    """1 - SSE/SST of values y (last axis: contrasts) about the fitted curve."""
    y = np.asarray(y, float)
    return 1 - ((y - fitted) ** 2).sum() / ((y - y.mean()) ** 2).sum()


def duration(trace, onset, contiguous=True, search=SEARCH):
    """Time above 50% of the peak, ms (Methods, "Latency and duration"); NaN when the peak is not above 0.

    contiguous: the unbroken stretch around the peak, as Figure 8, figure supplement 1a draws it (t50);
    otherwise all samples after the onset that are above half the peak.
    """
    p = onset + trace[onset:_stop(onset, search)].argmax()
    if trace[p] <= 0:
        return np.nan
    above = trace > 0.5 * trace[p]
    if not contiguous:
        return above[onset:].sum() * 1000 / FS
    left = right = p
    while left > 0 and above[left - 1]:
        left -= 1
    while right < len(trace) - 1 and above[right + 1]:
        right += 1
    return (right - left + 1) * 1000 / FS


def latency(trace, onset):
    """First time after the onset above mean + 2 SD of the 700 ms before it, ms (Methods); NaN if never.

    Figure 8 has 34 samples (680 ms) before the grating, and all of them are used.
    """
    before = trace[max(onset - 35, 0):onset]
    hit = np.where(trace[onset:] > before.mean() + 2 * before.std(ddof=1))[0]
    return hit[0] * 1000 / FS if len(hit) else np.nan


def two_sample(a, b, alternative):
    """One-sided two-sample t test (Statistical analysis), NaNs left out."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    return stats.ttest_ind(a[~np.isnan(a)], b[~np.isnan(b)], alternative=alternative).pvalue
