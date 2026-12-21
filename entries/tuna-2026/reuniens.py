"""Loading and LFP measures for dandiset 002092 (Tuna, Mourao and Maren 2026).

Tuna, Mourao and Maren (2026), Brain Stimulation 19, 102984, doi:10.1016/j.brs.2025.11.011.

Each NWB file holds one session (baseline or extinction) of one rat: 32 Plexon channels as
wideband (40 kHz) and low-pass field potential (`processing/ecephys/LFP/FP01..FP32`, 1 kHz)
series, the event channels, and a `stimulation_bouts` table. Channel 1 is the reference, 2 to
8 infralimbic (IL), 9 to 16 prelimbic (PL), 17 to 32 dorsal CA1 (dHPC), as the dandiset
description and the electrodes table give it. Files are streamed from the archive at the
pinned version; nothing is written to disk.

Where the parameters come from:

- Signal: the 1 kHz FP series of one channel, with its mean removed (Methods, "LFP analysis":
  "LFPs from a single channel were processed by detrending ... downsampled to 1 kHz"; the
  paper's code, Extracting_LFPs_and_events.m, detrends with 'constant'). The paper's code
  scales by 1/0.153, a constant that cancels in every normalized measure, so it is left out.
- Clock: the FP series state starting times of -473 to -17786 s, while the events lie between
  1 and 1946 s. The paper's code (Pre_processing_*.m) indexes the signal from its first
  sample with the event times, so sample i is taken at i / 1000 s on the events' clock. The
  notebook checks this with the response to stimulation.
- Periods, from the paper's code (github.com/marenlab/RE-OptoStim_dHPC-mPFC_Coupling, commit
  4f91e46c83b09da102e7336da31ec89f581ab3a0; the Methods do not define them), as the claims
  file states them: pre-stimulation baseline 10 to 170 s (Analysis_mPFC_dHPC_REStim.m,
  B_clean); laser on, the 10 s from each 8-Hz bout onset (baseline session) or from each CS
  onset (extinction); laser off, the 30 s before the next onset and 30 s after the last
  (baseline session), trimmed by 5 s at each end in extinction
  (Pre_processing_mPCF_dHPC_Extinction_CS_8Hz_Stim.m). `ON20` is the full 20-s light period,
  a variant named in the claims file.
- Power (Methods 2.1): Welch, 2-s Hamming window, 90% overlap, nfft 2^15; spectrum divided
  by its sum over 2 to 12 Hz; mean over 7.8 to 8.2 Hz. MATLAB's pwelch does not detrend the
  windows, so neither does `welch_norm`.
- Null distributions of power (claims file, from p_welch_permut.m and the Methods): the
  laser-on segments of a block are concatenated, cut into 200 equal segments whose order is
  permuted, and the normalized 8-Hz power recomputed, 1000 times. `null_power` computes the
  Welch estimate only at the frequencies needed (2 to 12 Hz on the nfft = 2^15 grid) from the
  signal low-pass filtered and resampled to 100 Hz, a numerical shortcut that cannot change
  a result; the notebook prints its agreement with the full computation. `process_session`
  also keeps 10-s segments without light (the start of each laser-off period and five pieces
  of the pre-stimulation baseline) to calibrate this null.
- Null distributions of PLV (claims file, from PLV_permut.m): readings (a) a random circular
  shift and (b) a permutation of 200 equal segments of the mPFC phase. The notebook adopts (a)
  as an assumption: PLV_permut.m describes shuffle_esc as a circular shift, and the Methods
  speak of "shuffling insertion across 200 segments".
- Phase (Methods 2.3): band-pass 7.5 to 8.5 Hz with an EEGLAB eegfilt-style FIR (firls,
  order 3 * fix(fs / 7.5), transition 15%, zero phase), Hilbert phase, per segment.
  scipy's firls needs an odd number of taps, so the order is rounded up to an even 400; this
  is a standard choice that cannot change a result.
- PLV: reading (a), Methods 2.3, PLV in 250-ms windows averaged over windows; reading (b),
  PLV_Hilbert_.m, PLV over each whole segment. Both then averaged over trials.
"""

from __future__ import annotations

import re

import h5py
import numpy as np
import pandas as pd
import remfile
from dandi.dandiapi import DandiAPIClient
from scipy import signal

DANDISET_ID = "002092"
DANDISET_VERSION = "0.261119.2120"

FS = 1000.0
REGIONS = {"IL": list(range(2, 9)), "PL": list(range(9, 17)), "dHPC": list(range(17, 33))}
ALL_CHANNELS = [c for chans in REGIONS.values() for c in chans]

PRE = (10.0, 170.0)          # B_clean, seconds
ON_S = 10.0
OFF_S = 30.0
EXT_OFF_TRIM_S = 5.0
WELCH_WIN = 2000
WELCH_OVERLAP = 0.90
NFFT = 2 ** 15
BAND = (7.8, 8.2)
NORM_BAND = (2.0, 12.0)
PHASE_BAND = (7.5, 8.5)
PLV_WIN = 250                # samples (250 ms), Methods 2.3
N_SHUFFLE = 1000
N_SEGMENTS = 200


def list_assets() -> pd.DataFrame:
    """Every asset of the pinned version, with subject, session and S3 URL."""
    with DandiAPIClient() as client:
        ds = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)
        rows = []
        for a in ds.get_assets():
            m = re.match(r"sub-([^/]+)/sub-[^_]+_ses-([a-z]+)_", a.path)
            rows.append(dict(path=a.path, subject=m.group(1), session=m.group(2),
                             size_gb=a.size / 1e9,
                             url=a.get_content_url(follow_redirects=1, strip_query=True)))
    return pd.DataFrame(rows).sort_values(["session", "subject"]).reset_index(drop=True)


def _str(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def open_file(url: str) -> h5py.File:
    return h5py.File(remfile.File(url), "r")


def session_info(f: h5py.File) -> dict:
    """Subject, group and the stimulation table of an open file."""
    desc = _str(f["general/subject/description"][()])
    group = re.search(r"viral group (\w+)", desc).group(1)
    cohort = int(re.search(r"cohort (\d+)", desc).group(1))
    t = f["intervals/stimulation_bouts"]
    bouts = pd.DataFrame({k: (t[k][:] if t[k].dtype.kind != "O" else [_str(v) for v in t[k][:]])
                          for k in t.attrs["colnames"]})
    fp = f["processing/ecephys/LFP/FP01"]
    return dict(subject=_str(f["general/subject/subject_id"][()]),
                sex=_str(f["general/subject/sex"][()]), group=group, cohort=cohort,
                session=_str(f["general/session_id"][()]), bouts=bouts,
                fp_rate=float(fp["starting_time"].attrs["rate"]),
                fp_start=float(fp["starting_time"][()]), n_samples=fp["data"].shape[0],
                fp_conversion=float(fp["data"].attrs["conversion"]),
                fp_unit=_str(fp["data"].attrs["unit"]))


def read_channel(f: h5py.File, ch: int) -> np.ndarray:
    """One FP channel in volts, its mean removed (float64)."""
    d = f[f"processing/ecephys/LFP/FP{ch:02d}/data"]
    x = d[:].astype(np.float64) * float(d.attrs["conversion"])
    return x - x.mean()


def periods(info: dict, on20: bool = False) -> dict:
    """Sample ranges (start, stop) of the pre-stimulation baseline, laser on and laser off.

    Baseline session: only the five 8-Hz bouts. Extinction: one trial per row, in order.
    """
    b = info["bouts"]
    n = info["n_samples"]
    pre = [(int(PRE[0] * FS), int(PRE[1] * FS))]
    if info["session"] == "baseline":
        onsets_all = b["start_time"].to_numpy()
        idx = np.flatnonzero(b["frequency_hz"].to_numpy() == 8.0)
        on, off = [], []
        for i in idx:
            s = int(round(onsets_all[i] * FS))
            on.append((s, s + int(ON_S * FS)))
            if i + 1 < len(onsets_all):
                nxt = int(round(onsets_all[i + 1] * FS))
                off.append((nxt - int(OFF_S * FS), nxt))
            else:
                e = s + int(ON_S * FS)
                off.append((e, e + int(OFF_S * FS)))
    else:
        cs = b["cs_onset"].to_numpy()
        light = b["start_time"].to_numpy()
        on, off = [], []
        for i in range(len(cs)):
            if on20:
                s = int(round(light[i] * FS))
                on.append((s, s + int(2 * ON_S * FS)))
            else:
                s = int(round(cs[i] * FS))
                on.append((s, s + int(ON_S * FS)))
            if i + 1 < len(cs):
                nxt = int(round(cs[i + 1] * FS))
                a, z = nxt - int(OFF_S * FS), nxt
            else:
                e = int(round(cs[i] * FS)) + int(ON_S * FS)
                a, z = e, e + int(OFF_S * FS)
            off.append((a + int(EXT_OFF_TRIM_S * FS), z - int(EXT_OFF_TRIM_S * FS)))
    keep = lambda rs: [r for r in rs if r[1] <= n]
    return dict(pre=keep(pre), on=keep(on), off=keep(off))


def _dft_rows(nwin: int, fs: float):
    """Symmetric Hamming window (MATLAB's hamming(n), as the paper's code passes to pwelch)
    times cos and -sin at the 2-12 Hz frequencies of the nfft = 2^15 grid at 1 kHz."""
    f = np.arange(NFFT // 2 + 1) * FS / NFFT
    fk = f[(f >= NORM_BAND[0]) & (f <= NORM_BAND[1])]
    w = signal.windows.hamming(nwin, sym=True)
    ang = 2 * np.pi * np.outer(np.arange(nwin), fk) / fs
    return fk, np.concatenate([w[:, None] * np.cos(ang), -w[:, None] * np.sin(ang)], axis=1)


_FK1, _E1 = _dft_rows(WELCH_WIN, FS)
_E1 = _E1.astype(np.float32)


def welch_norm(x: np.ndarray, overlap: float = WELCH_OVERLAP):
    """Welch spectrum (Methods 2.1) over 2-12 Hz, normalized by its sum.

    The periodogram of each 2-s Hamming window is computed by a direct DFT at the frequencies
    of the nfft = 2^15 grid between 2 and 12 Hz (the bins pwelch returns there), and averaged
    over windows; the constant scale of pwelch cancels in the normalization. x: (..., n).
    Returns f (2-12 Hz) and the normalized spectrum (..., n_f).
    """
    nov = int(np.floor(overlap * WELCH_WIN))
    step = WELCH_WIN - nov
    x = np.asarray(x, dtype=np.float32)
    lead = x.shape[:-1]
    x2 = x.reshape(-1, x.shape[-1])
    starts = np.arange(0, x2.shape[1] - WELCH_WIN + 1, step)
    wins = np.lib.stride_tricks.sliding_window_view(x2, WELCH_WIN, axis=1)[:, starts, :]
    r = wins.reshape(-1, WELCH_WIN) @ _E1
    k = _FK1.size
    p = (r[:, :k].astype(np.float64) ** 2 + r[:, k:].astype(np.float64) ** 2)
    p = p.reshape(x2.shape[0], len(starts), k).mean(axis=1)
    p = p / p.sum(axis=1, keepdims=True)
    return _FK1, p.reshape(lead + (k,))


def welch_norm_scipy(x: np.ndarray, overlap: float = WELCH_OVERLAP):
    """The same with scipy.signal.welch over the full nfft (a check of welch_norm)."""
    nov = int(np.floor(overlap * WELCH_WIN))
    f, p = signal.welch(x, fs=FS, window=signal.windows.hamming(WELCH_WIN, sym=True),
                        noverlap=nov, nfft=NFFT, detrend=False, axis=-1)
    sel = (f >= NORM_BAND[0]) & (f <= NORM_BAND[1])
    p = p[..., sel]
    return f[sel], p / p.sum(axis=-1, keepdims=True)


def band_power(f: np.ndarray, pn: np.ndarray) -> np.ndarray:
    sel = (f >= BAND[0]) & (f <= BAND[1])
    return pn[..., sel].mean(axis=-1)


# --- fast Welch for the null distributions -------------------------------------------------

_DEC = 10                      # 1 kHz -> 100 Hz
_FS_D = FS / _DEC


def decimate(x: np.ndarray) -> np.ndarray:
    """Low-pass (FIR, zero phase) and resample to 100 Hz, along the last axis."""
    return signal.decimate(x, _DEC, ftype="fir", zero_phase=True, axis=-1)


def _dft_matrix():
    """For 2-s windows at 100 Hz: the windowed DFT rows at the 7.8-8.2 Hz frequencies of the
    nfft = 2^15 grid, and the matrix Q with y' Q y equal to the sum of |DFT|^2 over all grid
    frequencies from 2 to 12 Hz (Q[n, m] = sum_k cos(w_k (n - m))), so that the normalizing
    sum is exact without computing every frequency."""
    f = np.arange(NFFT // 2 + 1) * FS / NFFT
    fk = f[(f >= NORM_BAND[0]) & (f <= NORM_BAND[1])]
    fb = fk[(fk >= BAND[0]) & (fk <= BAND[1])]
    nwin = int(WELCH_WIN / _DEC)
    w = signal.windows.hamming(nwin, sym=True)
    n = np.arange(nwin)
    ang = 2 * np.pi * np.outer(n, fb) / _FS_D
    e = np.concatenate([w[:, None] * np.cos(ang), -w[:, None] * np.sin(ang)], axis=1)
    lag = n[:, None] - n[None, :]
    q = np.cos(2 * np.pi * lag[..., None] * fk[None, None, :] / _FS_D).sum(axis=-1)
    q = w[:, None] * q * w[None, :]
    return fb.size, fk.size, e.astype(np.float32), q.astype(np.float32)


_NB, _NK, _E, _Q = _dft_matrix()


def fast_welch_band(xd: np.ndarray, overlap: float = WELCH_OVERLAP) -> np.ndarray:
    """Normalized 7.8-8.2 Hz Welch power of 100-Hz signals xd (..., n), one value per row:
    the mean periodogram over the band divided by its sum over the 2-12 Hz grid."""
    nwin = int(WELCH_WIN / _DEC)
    step = nwin - int(np.floor(overlap * nwin))
    xd = np.ascontiguousarray(xd, dtype=np.float32)
    lead = xd.shape[:-1]
    xd = xd.reshape(-1, xd.shape[-1])
    starts = np.arange(0, xd.shape[1] - nwin + 1, step)
    wins = np.lib.stride_tricks.sliding_window_view(xd, nwin, axis=1)[:, starts, :].reshape(-1, nwin)
    r = wins @ _E
    band = (r[:, :_NB] ** 2 + r[:, _NB:] ** 2).sum(axis=1)
    total = np.einsum("ij,ij->i", wins @ _Q, wins)
    band = band.reshape(xd.shape[0], len(starts)).sum(axis=1)
    total = total.reshape(xd.shape[0], len(starts)).sum(axis=1)
    return (band / _NB / total).reshape(lead)


def permutation_orders(rng: np.random.Generator, n_shuffle: int = N_SHUFFLE,
                       n_segments: int = N_SEGMENTS) -> np.ndarray:
    """n_shuffle random orders of n_segments segments, drawn from the claim's generator."""
    return np.argsort(rng.random((n_shuffle, n_segments)), axis=1).astype(np.int32)


def null_power(xd: np.ndarray, orders: np.ndarray, overlap: float = WELCH_OVERLAP,
               batch: int = 250):
    """Null distribution of normalized 8-Hz power for a 100-Hz signal xd (the laser-on
    segments of a block, concatenated), its equal segments put in each of the given orders.

    Returns (value of the unshuffled signal, null mean, null SD).
    """
    n_seg = orders.shape[1]
    seg = len(xd) // n_seg
    pieces = np.asarray(xd[: seg * n_seg], dtype=np.float32).reshape(n_seg, seg)
    obs = float(fast_welch_band(xd[None, :], overlap)[0])
    out = []
    for b0 in range(0, len(orders), batch):
        sh = pieces[orders[b0:b0 + batch]].reshape(-1, seg * n_seg)
        out.append(fast_welch_band(sh, overlap))
    null = np.concatenate(out)
    return obs, float(null.mean()), float(null.std(ddof=1))


def _null_job(args):
    key, xd, orders, overlap = args
    return key, null_power(xd, orders, overlap)


def run_null_jobs(jobs: list, workers: int = 4) -> dict:
    """Run null_power over (key, xd, orders, overlap) jobs in parallel processes."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return dict(ex.map(_null_job, jobs, chunksize=4))


# --- phase and PLV -------------------------------------------------------------------------

def _eegfilt_taps():
    lo, hi = PHASE_BAND
    nyq = FS / 2
    order = 3 * int(FS // lo)
    order += order % 2                         # scipy's firls needs an odd number of taps
    trans = 0.15
    bands = [0, (1 - trans) * lo / nyq, lo / nyq, hi / nyq, (1 + trans) * hi / nyq, 1]
    return signal.firls(order + 1, bands, [0, 0, 1, 1, 0, 0])


_TAPS = _eegfilt_taps()


def phase(x: np.ndarray) -> np.ndarray:
    """7.5-8.5 Hz Hilbert phase of a segment (along the last axis)."""
    y = signal.filtfilt(_TAPS, [1.0], x, axis=-1)
    return np.angle(signal.hilbert(y, axis=-1))


def plv(ph1: np.ndarray, ph2: np.ndarray, reading: str = "b") -> np.ndarray:
    """PLV between phases along the last axis: 'b' whole segment, 'a' mean of 250-ms windows."""
    return plv_z(np.exp(1j * (ph1 - ph2)), reading)


def plv_z(z: np.ndarray, reading: str = "b") -> np.ndarray:
    """PLV from unit phase-difference vectors z along the last axis."""
    if reading == "b":
        return np.abs(z.mean(axis=-1))
    n = z.shape[-1] // PLV_WIN
    zz = z[..., : n * PLV_WIN].reshape(z.shape[:-1] + (n, PLV_WIN))
    return np.abs(zz.mean(axis=-1)).mean(axis=-1)


# --- statistics ----------------------------------------------------------------------------

def mann_whitney(a, b):
    """Mann-Whitney U (two-sided, normal approximation without continuity correction, as the
    claims file reads the paper's p = .02), with Rosenthal's r = |Z| / sqrt(N) signed by the
    direction a > b. Also returns the exact two-sided p."""
    from scipy.stats import mannwhitneyu
    a, b = np.asarray(a, float), np.asarray(b, float)
    res = mannwhitneyu(a, b, alternative="two-sided", method="asymptotic", use_continuity=False)
    n1, n2 = len(a), len(b)
    mu = n1 * n2 / 2
    sd = np.sqrt(n1 * n2 * (n1 + n2 + 1) / 12)
    zval = (res.statistic - mu) / sd
    exact = mannwhitneyu(a, b, alternative="two-sided", method="exact").pvalue
    return dict(U=float(res.statistic), z=float(zval), p=float(res.pvalue),
                p_exact=float(exact), r=float(zval / np.sqrt(n1 + n2)))


def plv_null(ph_m: np.ndarray, ph_h: np.ndarray, shifts: np.ndarray, orders: np.ndarray):
    """Null PLV (whole segment, reading b) for one channel pair over trials.

    ph_m, ph_h: (n_trials, n) phases of the mPFC and dHPC channels. The mPFC phase of each
    trial is shuffled, per iteration, by (a) a circular shift (`shifts`, (n_trials, n_iter))
    or (b) a permutation of equal segments (`orders`, (n_trials, n_iter, n_seg)); the null
    value of an iteration is the PLV averaged over trials, as the observed value is.
    Returns dict with the observed value and, per shuffle reading, the null mean and SD.
    """
    z1 = np.exp(1j * ph_m)
    z2 = np.exp(1j * ph_h)
    n = z1.shape[1]
    obs = float(np.abs((z1 * z2.conj()).mean(axis=1)).mean())
    # (a) all circular shifts at once: c[k] = sum_t z1[t + k] conj(z2[t])
    c = np.fft.ifft(np.fft.fft(z1, axis=1) * np.fft.fft(z2, axis=1).conj(), axis=1)
    null_a = np.abs(np.take_along_axis(c, shifts, axis=1) / n).mean(axis=0)
    # (b) segment permutation: M[s', s] = sum over a segment of z1 of segment s' times
    # conj(z2) of segment s; a permutation puts segment perm[s] of z1 at position s
    n_seg = orders.shape[2]
    seg = n // n_seg
    a1 = z1[:, : seg * n_seg].reshape(len(z1), n_seg, seg)
    a2 = z2[:, : seg * n_seg].reshape(len(z2), n_seg, seg)
    m = np.einsum("tin,tjn->tij", a1, a2.conj())
    cols = np.arange(n_seg)
    vals = np.stack([np.abs(m[t][orders[t], cols].sum(axis=1)) / (seg * n_seg)
                     for t in range(len(z1))])
    null_b = vals.mean(axis=0)
    return dict(obs=obs, a=(float(null_a.mean()), float(null_a.std(ddof=1))),
                b=(float(null_b.mean()), float(null_b.std(ddof=1))))


def itc_profile(x: np.ndarray, onsets, before: float = 10.0, after: float = 30.0) -> np.ndarray:
    """Inter-trial phase coherence of the 7.5-8.5 Hz phase across trials, in 1-s bins from
    `before` s before to `after` s after each onset (a check of the clock: an 8-Hz
    stimulation of fixed phase at the light onset makes the LFP phase consistent across
    trials only while the light is on)."""
    segs = []
    for t in onsets:
        s = int(round(t * FS))
        if s - before * FS >= 0 and s + after * FS <= len(x):
            segs.append(x[s - int(before * FS):s + int(after * FS)])
    ph = phase(np.stack(segs))
    itc = np.abs(np.exp(1j * ph).mean(axis=0))
    return itc.reshape(-1, int(FS)).mean(axis=1)


TC_WIN, TC_STEP = 2000, 100        # Methods 2.3: 2-s sliding windows, 95% overlap


def plv_timecourse(ph1: np.ndarray, ph2: np.ndarray) -> np.ndarray:
    """PLV in 2-s windows with 95% overlap along the last axis."""
    z = np.exp(1j * (ph1 - ph2))
    cs = np.concatenate([np.zeros(z.shape[:-1] + (1,), complex), np.cumsum(z, axis=-1)], axis=-1)
    starts = np.arange(0, z.shape[-1] - TC_WIN + 1, TC_STEP)
    return np.abs(cs[..., starts + TC_WIN] - cs[..., starts]) / TC_WIN


def process_session(url: str, channels=range(1, 33)) -> dict:
    """All per-channel and per-pair measures of one session, read channel by channel.

    Returns the session info, normalized 8-Hz power per period and trial, normalized laser-on
    and pre-stimulation spectra, the laser-on segments resampled to 100 Hz (for the null
    distributions), PLV per pair, period and trial (readings a and b), the laser-on phases of
    the trials the PLV nulls use, and the PLV time courses around the light of trials 1 to 5
    and 41 to 45.
    """
    f = open_file(url)
    info = session_info(f)
    per = periods(info)
    ext = info["session"] == "extinction"
    if ext:
        per["on20"] = periods(info, on20=True)["on"]
    n_on = len(per["on"])
    null_trials = list(range(min(5, n_on))) + ([t for t in range(40, 45) if t < n_on] if ext else [])
    tc_trials = [t for t in (list(range(5)) + list(range(40, 45))) if t < n_on] if ext else []
    light = info["bouts"]["start_time"].to_numpy() if ext else None
    out = dict(info=info, periods=per, channels=list(channels), power={}, power50={},
               spec={}, dec_on={}, dec_cal={}, null_trials=null_trials, tc_trials=tc_trials)
    phases, expo = {}, {}
    out["snip"], out["itc"] = {}, {}
    b = info["bouts"]
    if ext:
        onsets = b["start_time"].to_numpy()
        other = None
    else:
        is8 = b["frequency_hz"].to_numpy() == 8.0
        onsets, other = b["start_time"].to_numpy()[is8], b["start_time"].to_numpy()[~is8]
    for ch in channels:
        x = read_channel(f, ch)
        out["snip"][ch] = x[20000:80000].astype(np.float32)
        out["itc"][ch] = {k: itc_profile(x, v) for k, v in
                          (("light", onsets), ("other", other)) if v is not None}
        for name, rs in per.items():
            segs = np.stack([x[a:z] for a, z in rs]) if name != "pre" else x[rs[0][0]:rs[0][1]][None]
            fq, pn = welch_norm(segs)
            out["power"].setdefault(name, {})[ch] = band_power(fq, pn)
            if name in ("on", "pre", "off"):
                fq50, pn50 = welch_norm(segs, overlap=0.5)
                out["power50"].setdefault(name, {})[ch] = band_power(fq50, pn50)
            if name == "on":
                out["spec"].setdefault("on_all", {})[ch] = pn.mean(axis=0)
                out["spec"].setdefault("on_block1", {})[ch] = pn[:5].mean(axis=0)
                out["dec_on"][ch] = decimate(segs).astype(np.float32)
            if name == "off" and not ext:
                # calibration of the power null without stimulation: the first 10 s of each
                # laser-off period, the length of a laser-on segment
                out["dec_cal"].setdefault("off", {})[ch] = decimate(segs[:, :int(ON_S * FS)]).astype(np.float32)
            if name == "pre":
                if not ext:
                    # the same from five 10-s pieces of the pre-stimulation baseline
                    pieces = segs[0, :5 * int(ON_S * FS)].reshape(5, -1)
                    out["dec_cal"].setdefault("pre", {})[ch] = decimate(pieces).astype(np.float32)
                out["spec"].setdefault("pre", {})[ch] = pn[0]
            if name in ("on", "off", "pre"):
                phases.setdefault(name, {})[ch] = phase(segs).astype(np.float32)
                expo.setdefault(name, {})[ch] = np.exp(1j * phases[name][ch]).astype(np.complex64)
        if ext:
            tc = []
            for t in tc_trials:
                s = int(round(light[t] * FS))
                tc.append(x[s - 10000:s + 30000])
            phases.setdefault("tc", {})[ch] = phase(np.stack(tc)).astype(np.float32)
        out["freq"] = fq
    mpfc = [c for c in channels if c <= 16]
    hpc = [c for c in channels if c >= 17]
    pairs = [(m, h) for m in mpfc for h in hpc]
    out["pairs"] = pairs
    out["plv"] = {}
    for name in ("on", "off", "pre"):
        for rd in ("a", "b"):
            out["plv"][(name, rd)] = {p: plv_z(expo[name][p[0]] * expo[name][p[1]].conj(), rd)
                                      for p in pairs}
    out["null_phase"] = {ch: phases["on"][ch][null_trials] for ch in channels}
    if ext:
        out["tc"] = {p: plv_timecourse(phases["tc"][p[0]], phases["tc"][p[1]]) for p in pairs}
        out["tc_pre"] = {p: float(plv_timecourse(phases["pre"][p[0]], phases["pre"][p[1]]).mean())
                         for p in pairs}
        offp = {p: plv_timecourse(phases["off"][p[0]][tc_trials], phases["off"][p[1]][tc_trials])
                for p in pairs}
        out["tc_off"] = {p: float(v.mean()) for p, v in offp.items()}
    return out


# --- aligned rank transform ANOVA ----------------------------------------------------------

def art_group_effect(df: pd.DataFrame, value: str = "value", reading: str = "a") -> dict:
    """ART ANOVA (Wobbrock et al. 2011) for the main effect of group in group x phase.

    The response is aligned for the group effect (residual from the group x phase cell mean
    plus the group marginal effect), ranked, and a full factorial ANOVA run on the ranks; the
    F of group is kept. Readings (claims file): 'a' and 'c' a fixed-effects ANOVA (type III,
    sum contrasts) on the rows given (per block, or averaged per animal and phase); 'b' the
    same aligned ranks with animal as the repeated factor, group tested against the
    between-animal error (one-way ANOVA on per-animal mean ranks).
    """
    import statsmodels.formula.api as smf
    from statsmodels.stats.anova import anova_lm
    from scipy.stats import rankdata, f as fdist
    d = df.copy()
    cell = d.groupby(["group", "phase"])[value].transform("mean")
    gmean = d.groupby("group")[value].transform("mean")
    d["aligned"] = d[value] - cell + (gmean - d[value].mean())
    d["rank"] = rankdata(d["aligned"])
    if reading in ("a", "c"):
        m = smf.ols("rank ~ C(group, Sum) * C(phase, Sum)", data=d).fit()
        t = anova_lm(m, typ=3)
        row = t.loc["C(group, Sum)"]
        return dict(F=float(row["F"]), df1=int(row["df"]), df2=int(t.loc["Residual", "df"]),
                    p=float(row["PR(>F)"]))
    sub = d.groupby(["animal", "group"])["rank"].mean().reset_index()
    groups = [g["rank"].to_numpy() for _, g in sub.groupby("group")]
    gm = sub["rank"].mean()
    ssb = sum(len(g) * (g.mean() - gm) ** 2 for g in groups)
    ssw = sum(((g - g.mean()) ** 2).sum() for g in groups)
    df1, df2 = len(groups) - 1, len(sub) - len(groups)
    F = (ssb / df1) / (ssw / df2)
    return dict(F=float(F), df1=df1, df2=df2, p=float(fdist.sf(F, df1, df2)))


def _plv_job(args):
    key, ph_m, ph_h, shifts, orders = args
    return key, plv_null(ph_m.astype(np.float64), ph_h.astype(np.float64), shifts, orders)


def run_plv_null_jobs(jobs: list, workers: int = 4) -> dict:
    """Run plv_null over (key, ph_m, ph_h, shifts, orders) jobs in parallel processes."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return dict(ex.map(_plv_job, jobs, chunksize=16))
