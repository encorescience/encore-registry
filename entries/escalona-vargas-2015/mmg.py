"""Loading and measures for the uterine MMG recordings of PhysioNet mmgdb, version 1.0.0.

Escalona-Vargas, Govindan, Furdea, Murphy, Lowery & Eswaran (2015), PLoS ONE 10(10):e0140894,
doi:10.1371/journal.pone.0140894.

The project holds 25 WFDB records (`<id>_<GA>`), each 147 or 148 SARA channels at 32 Hz in pT,
already downsampled, band-pass and notch filtered, with movement segments cut out (the project's
Data Description), and a record `sensorpositions` with the x, y, z (cm) of 149 channels. Files
are streamed from https://physionet.org/files/mmgdb/1.0.0/ and checked against SHA256SUMS.txt;
nothing is written to disk.

Where the parameters come from. "Paper" is the Methods, Recordings, paragraphs 1 to 3; ref 24 is
Furdea et al. 2011 (Conf Proc IEEE EMBC 6025-6028, PMC3428146); ref 26 is Furdea et al. 2009
(Physiol Meas 30:1051, PMC2965828); ref 27 is Govindan et al. 2008 (NeuroImage 43:521,
PMC2597186). The paper gives these three only by citation, and says it follows them.

- 30 s non-overlapping windows; a window is active in a quadrant when more than 20% of its
  sensors show a contractile pattern; pair windows need this in both quadrants: paper, and the
  claims file's opening comment. A remainder shorter than 30 s at the end is dropped (ref 26,
  section 2).
- Contraction detection per sensor (paper: "for each sensor"; ref 24, Introduction: "for each
  sensor a contraction marker is computed using the power information from the respective
  sensor") by the Hilbert-wavelet method of ref 26, section 2: db2 discrete wavelet
  decomposition with nine levels; the signal rebuilt from the detail coefficients of one level
  at a time; the mean Hilbert amplitude of each rebuilt signal in each 30 s window, summed over
  the levels of 0.0625 to 1 Hz (levels 5 to 8 at 32 Hz; ref 26, Results 3.2 and its Figure 2
  use these four bands); affinity propagation over the windows with similarity minus the
  squared difference; SNR = max(y) / min(y) (ref 26, eq. 3); threshold fraction
  T = 1.179 exp(-0.273 SNR) (ref 26, eq. 6), and no burst when SNR <= 1 (ref 26, 3.1). The
  windows of every cluster whose exemplar exceeds T * SNR (in units of min(y)) are contractile
  (ref 26: "the clusters above this threshold are quantified as contractile patterns"). The
  preference of affinity propagation is not given in ref 26; scikit-learn's default (median
  similarity, Frey and Dueck 2007, the paper ref 26 cites) is used, an assumption. Ref 26 sums
  y(k) over all sensors before the clustering and fitted T on such sums; applying the clustering
  and T to each sensor's own y(k), as the paper's "for each sensor" asks, is an assumption of this
  attempt. T * SNR never exceeds about 1.59 and is below 1 for SNR over about 8.3, where every
  window is marked (`marker_snr`). `detect_hw_summed` is ref 26 as written, one marker per record,
  computed as a diagnostic only.
- Channels whose standard deviation exceeds 10 times the median over the record's channels are
  left out of every quadrant (`bad_channels`). The paper says nothing of bad channels; four
  records hold channels with artefacts up to 16,000 times the median, which would pin the
  amplitude-weighted CoG of their quadrant to one sensor. This is an assumption of this attempt;
  the primary pipeline is also run with them kept (`exclude=False`).
- Reading (b) of the claims file for detection, `detect_envelope`: the mean Hilbert amplitude of
  the sensor's signal in each window, a window contractile when it exceeds 1.5 times the
  sensor's median over windows. The factor 1.5 is this attempt's choice, stated as one.
- Quadrants: Q1 and Q2 upper, Q3 and Q4 lower, Q1 above Q4 and Q2 above Q3 (claims file,
  opening comment). +y is taken as up, an assumption (the dataset does not say; ref 26 says only
  that the array spans the abdomen from the symphysis to the fundus); +y down is run as a variant
  by relabelling (`ORIENTATIONS`, `relabel`). The split is at the midpoints of the range (`split="range"`) or at the
  medians (`split="median"`) of the sensors' x and y; both readings of the claims file. Which
  side is Q1 only relabels pairs (`relabel`).
- CoG (ref 24, eq. 2): per sample the sensors' positions (x, y, z) weighted by their Hilbert
  amplitude (MATLAB `hilbert`, the magnitude of the analytic signal), over all sensors of the
  quadrant ("n representing the number of magnetic sensors"). `weight="abs"` is the Hilbert
  amplitude, `weight="sq"` its square (claims file, weights (i) and (ii)). `series="cog"` is the
  3D CoG (ref 24, reading (b) of the claims file); `series="strength"` is the scalar sum of the
  weights over the quadrant (reading (a)). The Hilbert transform is taken over the whole record.
- Delay (ref 24, section II.C): the high-dimension cross-correlation
  C = tr(X'Y) / sqrt(tr(X'X) tr(Y'Y)) between the CoG of the first quadrant held fixed and the
  CoG of the second shifted by tau, with the same number of samples (window length minus the
  maximum lag) for every shift. Ref 24 does not say whether the CoGs are centred; a correlation
  coefficient between CoG positions that are never near zero is only informative when they are
  centred, so each segment is centred on its own mean, an assumption. Shifts run both ways (ref
  24 uses the absolute value of negative delays). The delay is the shift of the largest C. The
  maximum lag is 15 s in ref 24 (`mode="within"`, `max_lag_s=15`); the claims file's readings are
  20 s (within the window) and the whole window, 30 s, which needs data from outside the window
  (`mode="extended"`: the window of the first quadrant against the second shifted by up to 30 s
  either way, as far as the record allows).
- Significance (ref 27, "Assessing the statistical significance of CCF"): 50 surrogates made by
  shuffling disjoint 1 s blocks of the second series; the delay is significant when the peak C
  exceeds the largest C of every surrogate at any shift (K = 1, alpha about 0.04). The 50
  surrogates are drawn in turn and correlated as one batch by FFT (`_corr_valid_batch`), which
  gives the values of `_corr_valid` to rounding error.
- Delays with |delay| <= 0.5 s are "without delay" and get no speed (paper, paragraph 3). Speed is
  the distance between the window-averaged CoGs of the two quadrants over |delay| (paper,
  paragraph 2), in 3D (`dist3`) or in the x, y plane (`dist2`).
"""

from __future__ import annotations

import hashlib
import io
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
import pywt
import wfdb
from scipy import fft as sp_fft
from scipy.signal import hilbert
from sklearn.cluster import AffinityPropagation

SLUG = "mmgdb"
VERSION = "1.0.0"
PN_DIR = f"{SLUG}/{VERSION}"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
SHA256SUMS_SHA = "0c4123d133f2d0b38a75ec8d7845fbc406bbf07ad7341bdd226c8e491fb45426"  # target list

FS = 32                 # Hz, the records' sampling rate (the paper's 32 Hz after downsampling)
WIN_S = 30              # paper, paragraph 2
ACTIVE_FRACTION = 0.20  # paper, paragraph 2
NO_DELAY_S = 0.5        # paper, paragraph 3
LEVELS = (5, 6, 7, 8)   # db2 detail levels for 1-0.5, 0.5-0.25, 0.25-0.125, 0.125-0.0625 Hz (ref 26)
N_SURROGATES = 50       # ref 27
BLOCK_S = 1             # ref 27, disjoint one-second blocks
AP_MAX_ITER = 2000      # affinity propagation iterations; a standard choice (scikit-learn's default is 200)
BAD_SD_FACTOR = 10      # a channel whose SD exceeds this many times the record's median channel SD is excluded
PAIRS = ["Q1-Q2", "Q1-Q3", "Q1-Q4", "Q2-Q3", "Q2-Q4", "Q3-Q4"]
ORIENTATION = {"Q1-Q2": "horizontal", "Q3-Q4": "horizontal", "Q1-Q4": "vertical",
               "Q2-Q3": "vertical", "Q1-Q3": "crossed", "Q2-Q4": "crossed"}
# Left-right reading (b) swaps Q1 with Q2 and Q3 with Q4.
SWAP = {"Q1": "Q2", "Q2": "Q1", "Q3": "Q4", "Q4": "Q3"}
# The other vertical orientation of the array (+y towards the symphysis) swaps Q1 with Q4 and Q2
# with Q3.
FLIP = {"Q1": "Q4", "Q4": "Q1", "Q2": "Q3", "Q3": "Q2"}
# Orientation codes: "a" and "b" are the claims file's left-right readings with +y up (the
# assumption of this attempt); "a-down" and "b-down" are the same with +y down.
ORIENTATIONS = ("a", "b", "a-down", "b-down")


def _read(path: str) -> bytes:
    with fsspec.open(BASE + path, block_size=2**20) as f:
        return f.read()


def sha256sums() -> dict[str, str]:
    """SHA256SUMS.txt of the version, checked against the target list's checksum."""
    data = _read("SHA256SUMS.txt")
    assert hashlib.sha256(data).hexdigest() == SHA256SUMS_SHA, "SHA256SUMS.txt differs"
    out = {}
    for line in data.decode().splitlines():
        digest, path = line.split(maxsplit=1)
        out[path.strip()] = digest
    return out


def record_names() -> list[str]:
    return [r for r in _read("RECORDS").decode().split() if r != "sensorpositions"]


def load_record(name: str, sums: dict[str, str]) -> dict:
    """One record: header with wfdb at the pinned version, signal bytes streamed and checked.

    The .dat is format 16 (little-endian int16, channels interleaved, every channel with
    baseline 0 in the headers); physical values are digital / gain, as wfdb computes them.
    """
    head = wfdb.rdheader(name, pn_dir=PN_DIR)
    raw = _read(f"{name}.dat")
    hea = _read(f"{name}.hea")
    sha = {f"{name}.dat": hashlib.sha256(raw).hexdigest(), f"{name}.hea": hashlib.sha256(hea).hexdigest()}
    for path, digest in sha.items():
        assert sums[path] == digest, f"{path}: SHA-256 differs from SHA256SUMS.txt"
    assert set(head.fmt) == {"16"}
    digital = np.frombuffer(raw, dtype="<i2").reshape(-1, head.n_sig)
    gain = np.asarray(head.adc_gain, float)
    base = np.asarray(head.baseline, float)
    signal = (digital - base) / gain
    comments = dict(c.split(":", 1) for c in head.comments)
    return {"name": name, "subject": name.split("_")[0], "ga": name.split("_")[1],
            "fs": head.fs, "n_samples": head.sig_len, "channels": list(head.sig_name),
            "units": sorted(set(head.units)), "signal": signal.astype(np.float32),
            "comments": {k.strip(): v.strip() for k, v in comments.items()}, "sha256": sha}


def load_positions(sums: dict[str, str]) -> pd.DataFrame:
    """Sensor positions (cm) from the record `sensorpositions`, read with wfdb."""
    for path in ("sensorpositions.dat", "sensorpositions.hea"):
        assert hashlib.sha256(_read(path)).hexdigest() == sums[path], path
    rec = wfdb.rdrecord("sensorpositions", pn_dir=PN_DIR)
    pos = pd.DataFrame(rec.p_signal.T, index=rec.sig_name, columns=["x", "y", "z"])
    pos.attrs["units"] = rec.units
    return pos


def load_all(names: list[str], sums: dict[str, str], threads: int = 4) -> list[dict]:
    with ThreadPoolExecutor(threads) as ex:
        return list(ex.map(lambda n: load_record(n, sums), names))


# ---------------------------------------------------------------- contraction detection


def n_windows(n_samples: int) -> int:
    return n_samples // (WIN_S * FS)


def window_hilbert_power(signal: np.ndarray) -> np.ndarray:
    """y_s(k) of ref 26: mean Hilbert amplitude per 30 s window, summed over levels 5 to 8.

    Returns (windows, channels). The decomposition runs over the whole record (ref 26 uses nine
    levels, which a 30 s window of 960 samples cannot hold).
    """
    n = signal.shape[0]
    nw = n_windows(n)
    coeffs = pywt.wavedec(signal, "db2", level=9, axis=0)
    y = np.zeros((nw, signal.shape[1]))
    for level in LEVELS:
        kept = [np.zeros_like(c) for c in coeffs]
        kept[-level] = coeffs[-level]
        band = pywt.waverec(kept, "db2", axis=0)[:n]
        amp = np.abs(hilbert(band, axis=0))[: nw * WIN_S * FS]
        y += amp.reshape(nw, WIN_S * FS, -1).mean(axis=1)
    return y


def ap_threshold_marker(y: np.ndarray) -> np.ndarray:
    """Contractile windows of one sensor from its y(k) (ref 26, section 2 and 3.1)."""
    yn = y / y.min()
    snr = yn.max()
    if snr <= 1:
        return np.zeros(len(y), bool)
    frac = 1.179 * np.exp(-0.273 * snr)
    sim = -np.subtract.outer(yn, yn) ** 2
    ap = AffinityPropagation(affinity="precomputed", max_iter=AP_MAX_ITER, random_state=0).fit(sim)
    if len(ap.cluster_centers_indices_) == 0:  # did not converge: no burst marked (counted in prepare)
        return np.zeros(len(y), bool)
    exemplar_value = yn[ap.cluster_centers_indices_][ap.labels_]
    return exemplar_value > frac * snr


def marker_snr(y: np.ndarray) -> tuple[float, float]:
    """SNR = max(y) / min(y) of one y(k) (ref 26, eq. 3) and the threshold T * SNR it implies,
    in units of min(y) (ref 26, eq. 6). Every window is marked when T * SNR < 1."""
    snr = float(y.max() / y.min())
    return snr, 1.179 * np.exp(-0.273 * snr) * snr


def detect_hw_summed(y: np.ndarray, keep: np.ndarray) -> np.ndarray:
    """Ref 26 as written: y(k) summed over the sensors (`keep`, a bool mask) and the levels, and
    one contraction marker for the whole record (windows,). A diagnostic only: applied to every
    sensor, it makes every quadrant active in the same windows."""
    return ap_threshold_marker(y[:, keep].sum(axis=1))


def detect_hw(signal: np.ndarray) -> np.ndarray:
    """Hilbert-wavelet detection of ref 26 on each sensor: (windows, channels) bool."""
    y = window_hilbert_power(signal)
    return np.column_stack([ap_threshold_marker(y[:, c]) for c in range(y.shape[1])])


def detect_envelope(signal: np.ndarray, factor: float = 1.5) -> np.ndarray:
    """Reading (b): the window's mean Hilbert amplitude over `factor` times the sensor's median."""
    nw = n_windows(signal.shape[0])
    amp = np.abs(hilbert(signal, axis=0))[: nw * WIN_S * FS]
    m = amp.reshape(nw, WIN_S * FS, -1).mean(axis=1)
    return m > factor * np.median(m, axis=0)


# ---------------------------------------------------------------- quadrants and CoG


def quadrants(pos: pd.DataFrame, split: str = "range") -> pd.Series:
    """Quadrant of each sensor: Q1 upper and negative x, Q2 upper and positive x, Q3 lower and
    positive x, Q4 lower and negative x (Q1 above Q4, Q2 above Q3). Sensors on a split line go
    to the upper or positive-x side."""
    if split == "range":
        cx, cy = (pos.x.min() + pos.x.max()) / 2, (pos.y.min() + pos.y.max()) / 2
    else:
        cx, cy = pos.x.median(), pos.y.median()
    upper, right_x = pos.y >= cy, pos.x >= cx
    q = np.where(upper & ~right_x, "Q1", np.where(upper, "Q2", np.where(right_x, "Q3", "Q4")))
    return pd.Series(q, index=pos.index)


def relabel(pair: str, lr: str = "b") -> str:
    """Pair name under orientation `lr` (see ORIENTATIONS); "a" leaves it as it is. Sensors on a
    split line stay in the same set of sensors, which only changes its label."""
    qs = pair.split("-")
    if lr.startswith("b"):
        qs = [SWAP[q] for q in qs]
    if lr.endswith("down"):
        qs = [FLIP[q] for q in qs]
    return "-".join(sorted(qs))


def quadrant_series(amp: np.ndarray, xyz: np.ndarray, idx: np.ndarray, series: str, weight: str):
    """CoG (samples, 3) or scalar strength (samples, 1) of one quadrant, and its CoG."""
    w = amp[:, idx] if weight == "abs" else amp[:, idx] ** 2
    total = w.sum(axis=1)
    cog = (w @ xyz[idx]) / total[:, None]
    return (cog if series == "cog" else total[:, None]), cog


# ---------------------------------------------------------------- delay


def _corr_valid(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """C between a (m, d) and every segment b[s:s+m] (s = 0..len(b)-m), both centred.

    The numerator is the trace of the product (ref 24, eq. 3) summed over the d coordinates; the
    segment means and norms of b come from cumulative sums, so C equals the centred
    tr(X'Y) / sqrt(tr(X'X) tr(Y'Y)) of each segment pair.
    """
    m = len(a)
    ac = a - a.mean(axis=0)
    num = sum(np.correlate(b[:, d], ac[:, d], mode="valid") for d in range(a.shape[1]))
    c1 = np.vstack([np.zeros((1, b.shape[1])), np.cumsum(b, axis=0)])
    c2 = np.vstack([np.zeros((1, b.shape[1])), np.cumsum(b * b, axis=0)])
    s1, s2 = c1[m:] - c1[:-m], c2[m:] - c2[:-m]
    var_b = np.clip((s2 - s1 ** 2 / m).sum(axis=1), 0, None)
    den = np.sqrt((ac ** 2).sum() * var_b)
    return np.divide(num, den, out=np.full(len(num), np.nan), where=den > 0)


def _corr_valid_batch(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """`_corr_valid` for a batch of surrogates: a (m, d) or (S, m, d), b (L, d) or (S, L, d);
    returns (S, L - m + 1). The numerator is computed by FFT (zero-padded to at least L samples,
    so that no product wraps around), which equals np.correlate to rounding error."""
    a = a[None] if a.ndim == 2 else a
    b = b[None] if b.ndim == 2 else b
    m, L = a.shape[1], b.shape[1]
    ac = a - a.mean(axis=1, keepdims=True)
    n = sp_fft.next_fast_len(L)
    spec = (sp_fft.rfft(b, n, axis=1) * np.conj(sp_fft.rfft(ac, n, axis=1))).sum(axis=2)
    num = sp_fft.irfft(spec, n, axis=1)[:, :L - m + 1]
    zero = np.zeros((b.shape[0], 1, b.shape[2]))
    c1 = np.concatenate([zero, np.cumsum(b, axis=1)], axis=1)
    c2 = np.concatenate([zero, np.cumsum(b * b, axis=1)], axis=1)
    s1, s2 = c1[:, m:] - c1[:, :-m], c2[:, m:] - c2[:, :-m]
    var_b = np.clip((s2 - s1 ** 2 / m).sum(axis=2), 0, None)
    den = np.sqrt((ac ** 2).sum(axis=(1, 2))[:, None] * var_b)
    return np.divide(num, den, out=np.full(num.shape, np.nan), where=den > 0)


def hdcc_within(a: np.ndarray, b: np.ndarray, lag: int) -> np.ndarray:
    """C(tau), tau = -lag..lag, inside one window (ref 24): segments of len(a) - lag samples,
    a[0:m] against b[tau:tau+m] for tau >= 0 and b[0:m] against a[-tau:-tau+m] for tau < 0.
    With b a batch of surrogates (S, n, d), returns (S, 2 lag + 1)."""
    if b.ndim == 3:
        m = len(a) - lag
        pos = _corr_valid_batch(a[:m], b)
        neg = _corr_valid_batch(b[:, :m], a)
        return np.concatenate([neg[:, :0:-1], pos], axis=1)
    m = len(a) - lag
    pos = _corr_valid(a[:m], b)
    neg = _corr_valid(b[:m], a)
    return np.concatenate([neg[:0:-1], pos])


def hdcc_extended(a_win: np.ndarray, b_ext: np.ndarray, offset: int, lag_lo: int, lag_hi: int):
    """C(tau) for the whole window of a against b shifted by tau, b_ext holding the samples
    around the window (b_ext[offset] is the window's first sample); tau = lag_lo..lag_hi.
    With b_ext a batch of surrogates (S, samples, d), returns (S, lag_hi - lag_lo + 1)."""
    if b_ext.ndim == 3:
        return _corr_valid_batch(a_win, b_ext[:, offset + lag_lo: offset + lag_hi + len(a_win)])
    return _corr_valid(a_win, b_ext[offset + lag_lo: offset + lag_hi + len(a_win)])


def block_shuffle(z: np.ndarray, rng: np.random.Generator) -> np.ndarray:
    """Shuffle disjoint 1 s blocks (ref 27); a remainder shorter than a block stays at the end."""
    n_blocks = len(z) // (BLOCK_S * FS)
    cut = n_blocks * BLOCK_S * FS
    blocks = z[:cut].reshape(n_blocks, BLOCK_S * FS, -1)[rng.permutation(n_blocks)]
    return np.concatenate([blocks.reshape(cut, -1), z[cut:]])


# ---------------------------------------------------------------- one recording


def analyse_record(rec: dict, pos: pd.DataFrame, active: np.ndarray, split: str, series: str,
                   weight: str, mode: str, max_lag_s: float, rng: np.random.Generator | None,
                   amp: np.ndarray | None = None, drop: list[str] = ()) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Per pair and window: activity fractions, and for windows active in both quadrants the
    delay, peak C, significance (when `rng` is given), distances and speed.

    `active` is the (windows, channels) contractile marker of the record's channels. Returns the
    table of pair windows and a table of window fractions per quadrant.
    """
    chans = [c for c in rec["channels"] if c in pos.index]
    col = [rec["channels"].index(c) for c in chans]
    if amp is None:
        amp = np.abs(hilbert(rec["signal"][:, col].astype(float), axis=0))
    act = active[:, col]
    keep = np.array([c not in drop for c in chans])
    chans, amp, act = [c for c, k in zip(chans, keep) if k], amp[:, keep], act[:, keep]
    xyz = pos.loc[chans, ["x", "y", "z"]].to_numpy()
    quad = quadrants(pos, split).loc[chans].to_numpy()
    nw, n = act.shape[0], WIN_S * FS
    lag = int(round(max_lag_s * FS))
    qs = {q: np.flatnonzero(quad == q) for q in ["Q1", "Q2", "Q3", "Q4"]}
    frac = pd.DataFrame({q: act[:, i].mean(axis=1) for q, i in qs.items()})
    anyact = pd.DataFrame({q: act[:, i].any(axis=1) for q, i in qs.items()})
    ser, cogs = {}, {}
    for q, i in qs.items():
        ser[q], cogs[q] = quadrant_series(amp, xyz, i, series, weight)
    rows = []
    for pair in PAIRS:
        qa, qb = pair.split("-")
        for k in range(nw):
            fa, fb = frac.at[k, qa], frac.at[k, qb]
            row = {"subject": rec["subject"], "pair": pair, "window": k, "frac_a": fa, "frac_b": fb,
                   "any_a": bool(anyact.at[k, qa]), "any_b": bool(anyact.at[k, qb]),
                   "active": fa > ACTIVE_FRACTION and fb > ACTIVE_FRACTION}
            if row["active"]:
                s0 = k * n
                a, b = ser[qa][s0:s0 + n], ser[qb][s0:s0 + n]
                if mode == "within":
                    c = hdcc_within(a, b, lag)
                    taus = np.arange(-lag, lag + 1)
                else:
                    lo, hi = max(-lag, -s0), min(lag, len(ser[qb]) - (s0 + n))
                    ext0 = s0 + lo
                    b_ext = ser[qb][ext0: s0 + n + hi]
                    c = hdcc_extended(a, b_ext, -lo, lo, hi)
                    taus = np.arange(lo, hi + 1)
                j = int(np.nanargmax(c))
                row.update(delay=taus[j] / FS, c_peak=float(c[j]))
                if rng is not None:
                    # The 50 surrogates are drawn in turn from rng and correlated as one batch.
                    if mode == "within":
                        cs = hdcc_within(a, np.stack([block_shuffle(b, rng) for _ in range(N_SURROGATES)]), lag)
                    else:
                        cs = hdcc_extended(a, np.stack([block_shuffle(b_ext, rng) for _ in range(N_SURROGATES)]),
                                           -lo, lo, hi)
                    limit = float(np.nanmax(cs))
                    row.update(c_limit=limit, significant=bool(c[j] > limit))
                ca, cb = cogs[qa][s0:s0 + n].mean(axis=0), cogs[qb][s0:s0 + n].mean(axis=0)
                row.update(dist3=float(np.linalg.norm(ca - cb)), dist2=float(np.linalg.norm(ca[:2] - cb[:2])))
            rows.append(row)
    out = pd.DataFrame(rows)
    if "delay" in out:
        out["with_delay"] = out.delay.abs() > NO_DELAY_S
    frac["subject"] = rec["subject"]
    return out, frac


# ---------------------------------------------------------------- all recordings, all readings

DETECTIONS = ("hw", "env")
SPLITS = ("range", "median")
SERIES = (("cog", "abs"), ("cog", "sq"), ("strength", "abs"), ("strength", "sq"))
LAGS = (("within", 15.0), ("within", 20.0), ("extended", 30.0))
PRIMARY = {"detection": "hw", "split": "range", "series": "cog", "weight": "abs", "mode": "within",
           "max_lag_s": 15.0, "exclude": True}


def all_configs() -> list[dict]:
    return [{"detection": d, "split": s, "series": se, "weight": w, "mode": m, "max_lag_s": l, "exclude": True}
            for d in DETECTIONS for s in SPLITS for se, w in SERIES for m, l in LAGS]


def one_factor_configs() -> list[dict]:
    """The primary reading and each reading that differs from it in one detail."""
    out = [dict(PRIMARY)]
    for c in all_configs():
        if sum(c[k] != PRIMARY[k] for k in ("detection", "split", "series", "weight")) + \
                ((c["mode"], c["max_lag_s"]) != (PRIMARY["mode"], PRIMARY["max_lag_s"])) == 1:
            out.append(c)
    return out


def config_name(c: dict) -> str:
    name = f"{c['detection']}/{c['split']}/{c['series']}-{c['weight']}/{c['mode']}{c['max_lag_s']:g}"
    return name if c.get("exclude", True) else name + "/keep-bad"


def prepare(rec: dict, pos: pd.DataFrame) -> dict:
    """Hilbert amplitude and both contraction markers of one record."""
    chans = [c for c in rec["channels"] if c in pos.index]
    col = [rec["channels"].index(c) for c in chans]
    sig = rec["signal"].astype(float)
    y = window_hilbert_power(sig)
    hw = np.column_stack([ap_threshold_marker(y[:, c]) for c in range(y.shape[1])])
    bad = bad_channels(rec)
    keep = np.array([c not in bad for c in rec["channels"]])
    return {"amp": np.abs(hilbert(sig[:, col], axis=0)), "hw": hw, "env": detect_envelope(sig),
            "bad": bad, "ap_failed": ap_failures(y), "snr": [marker_snr(y[:, c]) for c in range(y.shape[1])],
            "keep": keep, "hw_summed": detect_hw_summed(y, keep), "snr_summed": marker_snr(y[:, keep].sum(axis=1))}


def bad_channels(rec: dict) -> list[str]:
    sd = rec["signal"].std(axis=0)
    return [c for c, v in zip(rec["channels"], sd) if v > BAD_SD_FACTOR * np.median(sd)]


def ap_failures(y: np.ndarray) -> int:
    """Sensors whose affinity propagation did not converge (no burst marked for them)."""
    n = 0
    for c in range(y.shape[1]):
        yn = y[:, c] / y[:, c].min()
        if yn.max() <= 1:
            continue
        ap = AffinityPropagation(affinity="precomputed", max_iter=AP_MAX_ITER, random_state=0).fit(
            -np.subtract.outer(yn, yn) ** 2)
        n += len(ap.cluster_centers_indices_) == 0
    return n


def _run_record(args):
    rec, pos, prep, configs, seeds = args
    tables, fracs = [], []
    for c in configs:
        seed = seeds.get(config_name(c))
        rng = None if seed is None else np.random.default_rng([seed, int(rec["subject"])])
        drop = prep["bad"] if c.get("exclude", True) else []
        out, frac = analyse_record(rec, pos, prep[c["detection"]], c["split"], c["series"], c["weight"],
                                   c["mode"], c["max_lag_s"], rng, amp=prep["amp"], drop=drop)
        out["config"] = frac["config"] = config_name(c)
        tables.append(out)
        fracs.append(frac)
    return pd.concat(tables), pd.concat(fracs)


def run(recs: list[dict], pos: pd.DataFrame, preps: list[dict], configs: list[dict],
        seeds: dict[str, int] | None = None, workers: int = 4) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Every config on every record. `seeds` maps a config name to the seed of its bootstrap;
    configs not in it are run without the bootstrap. Each record draws from its own generator,
    seeded with (seed, subject id)."""
    from concurrent.futures import ProcessPoolExecutor
    seeds = seeds or {}
    jobs = [(r, pos, p, configs, seeds) for r, p in zip(recs, preps)]
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_run_record, jobs))
    return pd.concat([r[0] for r in res], ignore_index=True), pd.concat([r[1] for r in res], ignore_index=True)


# ---------------------------------------------------------------- claim measures


def segments(tab: pd.DataFrame, config: str, lr: str = "a", boot: str = "all", dist: str = "dist3"):
    """Active pair windows of one config, with pair names under left-right reading `lr`, the
    bootstrap reading `boot` ("sig": only significant delays count as detected; "all": every
    peak), and speed = distance / |delay| for windows with delay."""
    t = tab[(tab.config == config) & tab.active].copy()
    if lr != "a":
        t["pair"] = t.pair.map(lambda p: relabel(p, lr))
    t["detected"] = t.significant.astype(bool) if boot == "sig" else True
    t["with_delay"] = t.detected & (t.delay.abs() > NO_DELAY_S)
    t["dist"] = t[dist]
    t["speed"] = np.where(t.with_delay, t.dist / t.delay.abs(), np.nan)
    return t


def pair_speeds(seg: pd.DataFrame) -> pd.DataFrame:
    """Mean speed per subject and pair over the windows with delay (subjects x pairs, NaN where
    there is none)."""
    return seg[seg.with_delay].groupby(["subject", "pair"]).speed.mean().unstack().reindex(columns=PAIRS)


def grand_average(seg: pd.DataFrame, how: str) -> pd.Series:
    """Per-subject grand average speed: (a) over all windows with delay, (b) mean of pair means."""
    if how == "a":
        return seg[seg.with_delay].groupby("subject").speed.mean()
    return pair_speeds(seg).mean(axis=1)


def counts(tab: pd.DataFrame, config: str, subjects: list[str], lr: str = "a", boot: str = "all"):
    """Per subject and pair: windows with more than 20% active in both quadrants, the two
    readings of the "< 20%" class, and windows with and without delay."""
    t = tab[tab.config == config].copy()
    if lr != "a":
        t["pair"] = t.pair.map(lambda p: relabel(p, lr))
    both_any = t.any_a & t.any_b
    t["gt20"] = t.active
    t["lt20_a"] = both_any & ~t.active
    t["lt20_b"] = both_any & (t.frac_a < ACTIVE_FRACTION) & (t.frac_b < ACTIVE_FRACTION)
    seg = segments(tab, config, lr, boot)
    t["with_delay"] = False
    t["without_delay"] = False
    key = ["subject", "pair", "window"]
    t = t.set_index(key)
    s = seg.set_index(key)
    t.loc[s.index, "with_delay"] = s.with_delay
    t.loc[s.index, "without_delay"] = s.detected & ~s.with_delay
    g = t.reset_index().groupby(["subject", "pair"])[["gt20", "lt20_a", "lt20_b", "with_delay", "without_delay"]].sum()
    full = pd.MultiIndex.from_product([subjects, PAIRS], names=["subject", "pair"])
    return g.reindex(full, fill_value=0)


def kw_posthoc(groups: dict[str, np.ndarray], alpha: float = 0.01) -> tuple[float, float, pd.DataFrame]:
    """Kruskal-Wallis over the groups, then every pair of groups compared on mean ranks.

    The standard error of a difference of mean ranks is sqrt(N(N+1)/12 (1/ni + 1/nj)), with the
    tie correction of the Kruskal-Wallis statistic. Reading (a), Tukey-Kramer: significant when
    |diff| / se exceeds the studentized range quantile q(1 - alpha; k, inf) / sqrt(2), as MATLAB's
    multcompare does after kruskalwallis. Reading (b), Fisher's least significant difference:
    when it exceeds the normal quantile z(1 - alpha/2), uncorrected, and only when the
    Kruskal-Wallis test itself is significant at alpha (Fisher's protected LSD, `lsd`); the same
    without that condition is `lsd_raw`, shown as a variant.
    """
    from scipy import stats
    names = list(groups)
    vals = np.concatenate([groups[g] for g in names])
    lab = np.concatenate([[g] * len(groups[g]) for g in names])
    h, p = stats.kruskal(*[groups[g] for g in names])
    ranks = stats.rankdata(vals)
    n_all = len(vals)
    _, tie_counts = np.unique(vals, return_counts=True)
    tie = 1 - (tie_counts ** 3 - tie_counts).sum() / (n_all ** 3 - n_all)
    mean_rank = {g: ranks[lab == g].mean() for g in names}
    q = stats.studentized_range.ppf(1 - alpha, len(names), 1e6) / np.sqrt(2)
    z = stats.norm.ppf(1 - alpha / 2)
    rows = []
    for i, gi in enumerate(names):
        for gj in names[i + 1:]:
            se = np.sqrt(tie * n_all * (n_all + 1) / 12 * (1 / len(groups[gi]) + 1 / len(groups[gj])))
            d = mean_rank[gi] - mean_rank[gj]
            rows.append({"a": gi, "b": gj, "rank_diff": d, "z": d / se, "tukey": abs(d / se) > q,
                         "lsd": abs(d / se) > z and p < alpha, "lsd_raw": abs(d / se) > z})
    return h, p, pd.DataFrame(rows)
