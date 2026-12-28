"""Loading and agreement measures for PhysioNet psg-ipa 1.0.0 (Alvarez-Estevez and Rijsman 2022).

Every file is streamed from https://physionet.org/files/psg-ipa/1.0.0/ and checked against
the SHA-256 that the version's SHA256SUMS.txt gives (copied into the registry's target list).

Where each parameter comes from:

- Mini-epochs of 30 s for sleep staging (classes W, N1, N2, N3, R) and 0.5 s for leg movements,
  respiratory events and arousals, a mini-epoch positive when it overlaps an event the scorer
  marked: Analysis methods, paragraph 1 (claims file, criteria of the kappa claims).
- Kappa per pair of the 12 scorers per recording (66 pairs): Analysis methods, paragraph 2.
- Leg movement kappa per leg channel, averaged over the two legs: Results, Analysis of kappa
  agreement, paragraph 2 (claims file, kappa-leg-movements).
- Analysis limited to time in bed, between the "Lights off" and "Lights on" markers: Methods,
  Rescoring task, paragraph 5.
- The 0.5 s grid starts at lights off: a standard choice that the claims file names, which cannot
  change the outcome much. A 30 s scored epoch is used when it overlaps time in bed: an
  assumption of this attempt (the stage epochs are on the recording's grid, not the lights-off
  one); it moves at most one epoch at each end of a night of 700 to 1640.
- ICC(A,1), two-way, absolute agreement, single measures, with its 95% CI and its F test against
  a null value r0: McGraw and Wong (1996), the paper's ref 37 (Analysis methods, paragraph 3).
  The test is one-sided (H1, ICC above r0), the reading the claims file adopts.
- Index definitions (SE, SOL, WASO, event indices per hour of TST) and their readings: the claims
  file's opening comment. LMI and PLMI after WASM2016 (Ferri et al. 2016, the paper's ref 3):
  monolateral LMs 0.5 to 10 s, bilateral LMs from monolateral LMs on the two legs that overlap or
  are less than 0.5 s apart, at most 4 LMs and 15 s; PLM series of at least 4 candidate LMs with
  onset-to-onset intervals of 10 to 90 s; respiratory-related LMs kept (Analysis methods,
  paragraph 3). An LM that is not a candidate (too long) ends a series, and so does a CLM less
  than 10 s after the one before it: WASM2016 sections 3.3.3 to 3.3.6 ("Long (>90 s) and short
  (<10 s) CLM IMIs end a sequence"; the prior IMI is not measured for a CLM whose preceding LM is
  not a CLM).
- Cohen's D for paired data: three readings named in the claims file's opening comment.
"""

import hashlib
import io
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from itertools import combinations

import fsspec
import numpy as np
import pandas as pd
from scipy import stats

BASE = "https://physionet.org/files/psg-ipa/1.0.0/"
VERSION = "1.0.0"
# SHA-256 of SHA256SUMS.txt of version 1.0.0, as the registry's target list records it
SUMS_SHA256 = "3a7af8542aa07417f027ba49d05185340f51abd051f2305cbf17a240dd111c52"

TASKS = {
    "sleep": ("Sleep_stages", "SleepStages"),
    "arousal": ("EEG_arousals", "EEGarousals"),
    "resp": ("Resp_events", "Respiration"),
    "lm": ("Limb_movements", "LimbMovements"),
}
SETTINGS = ("manual", "semiauto")
RECORDINGS = (1, 2, 3, 4, 5)
SCORERS = tuple(range(1, 13))
STAGES = ("W", "N1", "N2", "N3", "R")
SLEEP = ("N1", "N2", "N3", "R")
APNEAS = ("Obstructive apnea", "Central apnea", "Mixed apnea")
HYPOPNEAS = ("Hypopnea", "Central hypopnea")
RESP_ALL = APNEAS + HYPOPNEAS + ("RERA",)
LEGS = ("EMG LAT", "EMG RAT")
STEP = 0.5


def load_checksums():
    """SHA-256 of every file of psg-ipa 1.0.0, from SHA256SUMS.txt of the version, itself checked
    against the SHA-256 the registry's target list gives for it."""
    with urllib.request.urlopen(BASE + "SHA256SUMS.txt") as r:
        raw = r.read()
    if hashlib.sha256(raw).hexdigest() != SUMS_SHA256:
        raise ValueError("SHA256SUMS.txt differs from the pinned version")
    text = raw.decode()
    sums = {}
    for line in text.splitlines():
        if line.strip():
            h, p = line.split(maxsplit=1)
            sums[p.strip()] = h
    return sums


def fetch(path, sums):
    """Read one file whole into memory and check its SHA-256. A transfer cut short is retried,
    up to three attempts; a failure after that is an error."""
    for attempt in range(3):
        try:
            with fsspec.open(BASE + path, "rb", block_size=2**20) as fh:
                data = fh.read()
            break
        except Exception:
            if attempt == 2:
                raise
    digest = hashlib.sha256(data).hexdigest()
    if digest != sums[path]:
        raise ValueError(f"SHA-256 mismatch for {path}")
    return data


def ann_path(task, setting, rec, scorer=None):
    folder, tid = TASKS[task]
    if setting == "auto":
        return f"{folder}/Annotations/auto/SN{rec}_{tid}_auto.txt"
    return f"{folder}/Annotations/{setting}/SN{rec}_{tid}_{setting}_scorer{scorer}.txt"


def psg_path(task, rec):
    folder, tid = TASKS[task]
    return f"{folder}/PSG/SN{rec}_{tid}.edf"


def parse_annotations(data):
    df = pd.read_csv(io.BytesIO(data), skipinitialspace=True)
    df = df.rename(columns={"Recording onset": "onset", "Duration": "duration",
                            "Annotation": "label", "Linked channel": "channel"})
    df["label"] = df["label"].str.strip()
    return df[["onset", "duration", "label", "channel"]]


def load_all_annotations(sums, workers=16):
    """Every scoring file (manual, semiauto, and the automatic starting points), as DataFrames.

    Returns a dict keyed by (task, setting, recording, scorer); scorer is 0 for the auto files.
    The .txt files are read: the data description says they hold the same annotations as the
    EDF+ annotation files."""
    keys = [(t, s, r, c) for t in TASKS for s in SETTINGS for r in RECORDINGS for c in SCORERS]
    keys += [(t, "auto", r, 0) for t in TASKS for r in RECORDINGS]

    def one(k):
        t, s, r, c = k
        return k, parse_annotations(fetch(ann_path(t, s, r, c), sums))

    with ThreadPoolExecutor(workers) as ex:
        return dict(ex.map(one, keys))


def lights(df):
    off = df.loc[df.label == "Lights off", "onset"]
    on = df.loc[df.label == "Lights on", "onset"]
    if len(off) != 1 or len(on) != 1:
        raise ValueError("expected one lights off and one lights on marker")
    return float(off.iloc[0]), float(on.iloc[0])


def hypnogram(df):
    """Scored 30 s epochs as a Series of stage names indexed by epoch onset (s)."""
    s = df[df.label.str.startswith("Sleep stage")]
    return pd.Series(s.label.str.replace("Sleep stage ", "", regex=False).values,
                     index=s.onset.round(3).values)


def tib_epochs(hyp, off, on):
    """Epochs that overlap time in bed."""
    keep = (hyp.index < on) & (hyp.index + 30 > off)
    return hyp[keep]


def binary_grid(df, labels, off, on, channel=None):
    """0.5 s mini-epochs from lights off to lights on, True where an event of `labels` overlaps."""
    n = int(np.floor((on - off) / STEP))
    grid = np.zeros(n, bool)
    ev = df[df.label.isin(labels)]
    if channel is not None:
        ev = ev[ev.channel == channel]
    for o, d in zip(ev.onset.values, ev.duration.values):
        a = max(int(np.floor((o - off) / STEP)), 0)
        b = min(int(np.ceil((o + d - off) / STEP)), n)
        if b > a:
            grid[a:b] = True
    return grid


def stage_grid(hyp, off, on):
    """The clinical stage of each 0.5 s mini-epoch of time in bed (for wake/sleep contexts)."""
    n = int(np.floor((on - off) / STEP))
    t = off + STEP * np.arange(n) + STEP / 2
    idx = np.searchsorted(hyp.index.values, t, side="right") - 1
    out = np.array(hyp.values, dtype=object)[np.clip(idx, 0, len(hyp) - 1)]
    out[idx < 0] = "?"
    return out


def kappa(a, b, undefined=np.nan):
    """Cohen's kappa of two label arrays. When expected agreement is 1 (both scorers gave one
    and the same class everywhere) kappa is 0/0, returned as `undefined`."""
    a = np.asarray(a)
    b = np.asarray(b)
    cats = np.unique(np.concatenate([a, b]))
    po = np.mean(a == b)
    pe = sum(np.mean(a == c) * np.mean(b == c) for c in cats)
    if np.isclose(pe, 1.0):
        return undefined
    return (po - pe) / (1 - pe)


def pair_kappas(arrays, undefined=np.nan):
    """Kappa of each of the 66 pairs of 12 scorers; arrays is a dict scorer -> labels."""
    return {(i, j): kappa(arrays[i], arrays[j], undefined) for i, j in combinations(SCORERS, 2)}


def cohens_d(manual, semi):
    """Cohen's D, manual minus semi-automatic, under the three readings of the claims file:
    (a) d_z, mean of paired differences over their SD; (b) difference of means over the root of
    the mean of the two variances; (c) difference of means over the SD of the manual values."""
    m = np.asarray(manual, float)
    s = np.asarray(semi, float)
    d = m - s
    return {
        "a_dz": d.mean() / d.std(ddof=1),
        "b_pooled": (m.mean() - s.mean()) / np.sqrt((m.var(ddof=1) + s.var(ddof=1)) / 2),
        "c_manual_sd": (m.mean() - s.mean()) / m.std(ddof=1),
    }


def paired_summary(manual, semi):
    """Medians, IQRs, two-sided paired Wilcoxon signed-rank test and Cohen's D."""
    m = np.asarray(manual, float)
    s = np.asarray(semi, float)
    w = stats.wilcoxon(m, s)
    out = {
        "n": len(m),
        "manual_median": np.median(m), "manual_q1": np.percentile(m, 25), "manual_q3": np.percentile(m, 75),
        "semi_median": np.median(s), "semi_q1": np.percentile(s, 25), "semi_q3": np.percentile(s, 75),
        "wilcoxon_p": w.pvalue, "semi_higher_pairs": int(np.sum(s > m)), "manual_higher_pairs": int(np.sum(m > s)),
    }
    out.update({f"d_{k}": v for k, v in cohens_d(m, s).items()})
    return out


def icc_a1(x, r0=0.0, alpha=0.05):
    """ICC(A,1) of McGraw and Wong (1996) for an n targets by k raters matrix, with its 95% CI
    and the one-sided F test of H0 ICC = r0 against ICC > r0 (their Tables 7 and 8, case 2A)."""
    x = np.asarray(x, float)
    n, k = x.shape
    gm = x.mean()
    ssr = k * np.sum((x.mean(1) - gm) ** 2)
    ssc = n * np.sum((x.mean(0) - gm) ** 2)
    sse = np.sum((x - gm) ** 2) - ssr - ssc
    msr = ssr / (n - 1)
    msc = ssc / (k - 1)
    mse = sse / ((n - 1) * (k - 1))
    r = (msr - mse) / (msr + (k - 1) * mse + k * (msc - mse) / n)
    # test against r0
    a0 = k * r0 / (n * (1 - r0))
    b0 = 1 + k * r0 * (n - 1) / (n * (1 - r0))
    f = msr / (a0 * msc + b0 * mse)
    v0 = (a0 * msc + b0 * mse) ** 2 / ((a0 * msc) ** 2 / (k - 1) + (b0 * mse) ** 2 / ((n - 1) * (k - 1)))
    p = stats.f.sf(f, n - 1, v0)
    # confidence interval
    a = k * r / (n * (1 - r))
    b = 1 + k * r * (n - 1) / (n * (1 - r))
    v = (a * msc + b * mse) ** 2 / ((a * msc) ** 2 / (k - 1) + (b * mse) ** 2 / ((n - 1) * (k - 1)))
    fs = stats.f.ppf(1 - alpha / 2, n - 1, v)
    lo = n * (msr - fs * mse) / (fs * (k * msc + (k * n - k - n) * mse) + n * msr)
    fs = stats.f.ppf(1 - alpha / 2, v, n - 1)
    hi = n * (fs * msr - mse) / (k * msc + (k * n - k - n) * mse + n * fs * msr)
    # variant: the degrees of freedom of the test taken at the estimate (v), not at r0
    p_v_est = stats.f.sf(f, n - 1, v)
    return {"icc": r, "ci_low": lo, "ci_high": hi, "F": f, "df2": v0, "p": p, "p_df_at_estimate": p_v_est}


# ---------------------------------------------------------------- diagnostic indices

def sleep_indices(df, waso_end="lights_on"):
    """SE (%), SOL (min) and WASO (min) of one sleep staging scoring, from its own hypnogram.

    TST counts the sleep epochs that overlap time in bed, each 30 s; SE is TST over TIB; SOL runs
    from lights off to the onset of the first sleep epoch; WASO is the wake from sleep onset to
    lights on (reading a) or to the end of the last sleep epoch (reading b)."""
    off, on = lights(df)
    h = tib_epochs(hypnogram(df), off, on)
    tib = on - off
    sleep = h.isin(SLEEP)
    tst = 30.0 * sleep.sum()
    first = h.index[sleep.values][0]
    last = h.index[sleep.values][-1]
    end = on if waso_end == "lights_on" else last + 30
    after = h[(h.index >= first) & (h.index < end)]
    return {"SE": 100 * tst / tib, "SOL": max(first - off, 0) / 60, "WASO": 30.0 * (after == "W").sum() / 60,
            "TST_h": tst / 3600, "TIB_h": tib / 3600}


def tst_hours(df):
    off, on = lights(df)
    h = tib_epochs(hypnogram(df), off, on)
    return 30.0 * h.isin(SLEEP).sum() / 3600


def events_in(df, labels, sleep_only, hyp_df=None):
    """Events of `labels` whose onset lies in time in bed (and in a sleep epoch when
    `sleep_only`), with the hypnogram of `hyp_df` (default: the scoring's own)."""
    off, on = lights(df)
    h = hypnogram(df if hyp_df is None else hyp_df)
    ev = df[df.label.isin(labels) & (df.onset >= off) & (df.onset < on)]
    if sleep_only:
        idx = np.searchsorted(h.index.values, ev.onset.values, side="right") - 1
        st = np.array(h.values, dtype=object)[np.clip(idx, 0, len(h) - 1)]
        ev = ev[np.isin(st, SLEEP) & (idx >= 0)]
    return ev


def event_index(df, labels, sleep_only, hyp_df=None):
    """Events per hour of TST, TST from the hypnogram in the file (or `hyp_df`)."""
    return len(events_in(df, labels, sleep_only, hyp_df)) / tst_hours(df if hyp_df is None else hyp_df)


def bilateral_lms(df):
    """WASM2016 combination of monolateral LMs (EMG LAT, EMG RAT) into LMs.

    Monolateral LMs shorter than 0.5 s are not LMs and are dropped. Monolateral LMs that overlap
    or are less than 0.5 s apart are combined into one LM, bilateral when it spans both legs (two
    LMs on one leg less than 0.5 s apart are one LM under WASM2016's 0.5 s offset rule). Returns a
    DataFrame of LMs with onset, offset, the number of monolateral LMs, whether bilateral, and
    whether a candidate LM (monolateral 0.5 to 10 s, bilateral at most 15 s and 4 LMs)."""
    ev = df[(df.label == "Limb movement") & df.channel.isin(LEGS) & (df.duration >= 0.5)]
    ev = ev.sort_values("onset")
    out = []
    cur = None
    for o, d, ch in zip(ev.onset.values, ev.duration.values, ev.channel.values):
        e = o + d
        if cur is not None and o - cur["offset"] < 0.5:
            cur["offset"] = max(cur["offset"], e)
            cur["n"] += 1
            cur["legs"].add(ch)
        else:
            if cur is not None:
                out.append(cur)
            cur = {"onset": o, "offset": e, "n": 1, "legs": {ch}}
    if cur is not None:
        out.append(cur)
    lm = pd.DataFrame(out, columns=["onset", "offset", "n", "legs"])
    lm["duration"] = lm.offset - lm.onset
    lm["bilateral"] = lm.legs.apply(len) > 1
    lm["clm"] = np.where(lm.bilateral, (lm.duration <= 15) & (lm.n <= 4), lm.duration <= 10)
    return lm.drop(columns="legs")


def plm_flags(lm, short_imi="end"):
    """PLM membership of each LM: series of at least 4 consecutive CLMs with onset-to-onset
    intervals of 10 to 90 s. An interval outside that range, or an LM that is not a CLM, ends
    the series (WASM2016, short_imi "end"). The variant short_imi "skip" passes over a CLM less
    than 10 s after the previous one, leaving the series running, as in the AASM rules that
    WASM2016 replaced."""
    flags = np.zeros(len(lm), bool)
    run = []
    prev = None
    for i, (o, clm) in enumerate(zip(lm.onset.values, lm.clm.values)):
        if not clm:
            if len(run) >= 4:
                flags[run] = True
            run, prev = [], None
            continue
        if short_imi == "skip" and prev is not None and o - prev < 10:
            continue
        if prev is not None and 10 <= o - prev <= 90:
            run.append(i)
        else:
            if len(run) >= 4:
                flags[run] = True
            run = [i]
        prev = o
    if len(run) >= 4:
        flags[run] = True
    return flags


def lm_indices(df, lmi_reading="all_lms", short_imi="end"):
    """LMI and PLMI per hour of TST, LMs whose onset is in a sleep epoch of time in bed.

    LMI reading "all_lms": every LM of at least 0.5 s after bilateral combination (the paper's
    wording, Analysis methods, paragraph 3); "clm": candidate LMs only."""
    off, on = lights(df)
    h = hypnogram(df)
    lm = bilateral_lms(df)
    lm["plm"] = plm_flags(lm, short_imi)
    idx = np.searchsorted(h.index.values, lm.onset.values, side="right") - 1
    st = np.array(h.values, dtype=object)[np.clip(idx, 0, len(h) - 1)]
    in_sleep = np.isin(st, SLEEP) & (idx >= 0) & (lm.onset.values >= off) & (lm.onset.values < on)
    tst = tst_hours(df)
    lmi_sel = in_sleep if lmi_reading == "all_lms" else in_sleep & lm.clm.values
    return {"LMI": lmi_sel.sum() / tst, "PLMI": (in_sleep & lm.plm.values).sum() / tst}


# ---------------------------------------------------------------- PSG signals (clock checks)

def read_edf(data, channels):
    """Signals of `channels` from an EDF file held in memory, in physical units, with rates."""
    h = data[:256]
    ns = int(h[252:256])
    hb = int(h[184:192])
    nrec = int(h[236:244])
    recdur = float(h[244:252])
    sh = data[256:256 + ns * 256]

    def field(off, width):
        return [sh[ns * off + i * width: ns * off + (i + 1) * width].decode().strip() for i in range(ns)]

    labels = field(0, 16)
    pmin = np.array(field(104, 8), float)
    pmax = np.array(field(112, 8), float)
    dmin = np.array(field(120, 8), float)
    dmax = np.array(field(128, 8), float)
    nsamp = np.array(field(216, 8), int)
    raw = np.frombuffer(data, "<i2", count=nrec * nsamp.sum(), offset=hb).reshape(nrec, nsamp.sum())
    starts = np.concatenate([[0], np.cumsum(nsamp)])
    out = {}
    for ch in channels:
        i = labels.index(ch)
        x = raw[:, starts[i]:starts[i + 1]].reshape(-1).astype(float)
        gain = (pmax[i] - pmin[i]) / (dmax[i] - dmin[i])
        out[ch] = ((x - dmin[i]) * gain + pmin[i], nsamp[i] / recdur)
    return out, labels, nrec * recdur


def edf_annotations(data):
    """Annotations of an EDF+ annotation-only file, as (onset, duration, text) tuples."""
    h = data[:256]
    ns = int(h[252:256])
    hb = int(h[184:192])
    raw = data[hb:].decode("latin-1")
    out = []
    for tal in raw.split("\x00"):
        if not tal or tal[0] not in "+-":
            continue
        parts = tal.split("\x14")
        head = parts[0].split("\x15")
        onset = float(head[0])
        dur = float(head[1]) if len(head) > 1 and head[1] else 0.0
        for text in parts[1:]:
            if text:
                out.append((onset, dur, text))
    return out


def window_rms(x, n):
    """RMS about the mean in consecutive windows of n samples."""
    m = len(x) // n
    y = x[:m * n].reshape(m, n)
    return np.sqrt(np.mean((y - y.mean(1, keepdims=True)) ** 2, 1))


def shift_contrast(feature, grid, shifts, step):
    """Median of `feature` inside the marked bins over the median outside, with the marks moved
    by each shift (s). Used to show that annotations and signals share one clock."""
    out = {}
    n = min(len(feature), len(grid))
    f = feature[:n]
    for s in shifts:
        g = np.roll(grid[:n], int(round(s / step)))
        out[s] = np.median(f[g]) / np.median(f[~g])
    return out
