"""Loading and measures for DANDI:001888, the EEG/EMG recordings of Hristova, Fasol et al. (2025).

The files are streamed from the archive. Times inside a baseline day are seconds from zeitgeber time (ZT) 0, and the
5-s scoring epochs of the two consecutive days BL1 and BL2 form arrays of shape (2, 17280).

Where the method choices come from ("claims" is claims/hristova-2025.yaml, which cites the paper; "SM" is the
Supplementary Methods, section "Absence seizure detection and sleep-wake scoring"):

- SWD epochs are the epochs an SWD event overlaps; a bout is a run of one state; SWD epochs end a bout (claims).
- The state of an SWD, and a wake-NREM transition in the six epochs before it (claims; SM: "SWD distribution across
  wake and REM was determined by evaluating the first 5 second epoch prior to a seizure occurring, while the first 30
  seconds (six epochs) prior were used to assess SWD initiation in NREM and wake-NREM transitions").
- Spectra: third-order 0.2-100 Hz Butterworth, epochs with a sample above 3000 uV dropped, Welch with Hann taper and
  50% overlap, each epoch divided by the animal's mean spectrum over wake, NREM and REM (claims; SM). The 2-s segments
  and the bands are the claims file's. SM prints the limit as "3000 mV"; the recording range is 13 mV, so uV is meant.
- Lost samples are bridged by a straight line before filtering, as the lab's scorer does (rat.patchsgn in
  Sleep_autoscore_Beta.R of AUTOMATIC-SLEEP-SCORER, commit 95b25fb), and every epoch that holds one is dropped (claims).
- The filter is run forwards and backwards, a standard choice: it only sets the phase and the slope outside the bands.
"""

from __future__ import annotations

import json
import time
import urllib.request
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy import signal, stats

DANDISET, VERSION = "001888", "0.261119.1736"      # the dataset as dandi:001888/0.261119.1736
API = f"https://api.dandiarchive.org/api/dandisets/{DANDISET}/versions/{VERSION}/"

WAKE, NREM, REM, SWD = 0, 1, 2, 4                   # 0-2 as stored in sleep_states; 4 as the lab's scorer writes SWD
STATES = {"wake": WAKE, "NREM": NREM, "REM": REM}
EPOCH_S, N_EPOCHS, DAY_S = 5, 17280, 86400
RATE, EPOCH_SAMPLES = 250.4, 1252
LOST = 32767                                        # raw value of a lost sample (description of the series)
BANDS = {"delta": (1, 4), "theta": (4, 8), "sigma": (10, 15), "beta": (15, 30), "gamma": (30, 48)}
# The SWD event times of GRIN2B-424 run on another clock than its traces and sleep states: they must be multiplied by
# 1.024 to fall on the SWDs of its own raw EEG. The value is measured in the notebook (cell finding-event-clock-424).
EVENT_CLOCK = {"424": 1.024}
WINDOWS = (b"baseline_window_1", b"baseline_window_2")


# ---- archive -------------------------------------------------------------------------------------------------------

def _get(url, tries=5):
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                return json.load(r)
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def list_files():
    """One row per file of the pinned version: animal, path, size, and where to stream it from."""
    rows = []
    for a in _get(API + "assets/?page_size=200")["results"]:
        meta = _get(f"{API}assets/{a['asset_id']}/")
        rows.append(dict(animal=a["path"].split("/")[0].replace("sub-GRIN2B-", ""), path=a["path"], size=a["size"],
                         url=next(u for u in meta["contentUrl"] if "s3" in u)))
    return pd.DataFrame(rows).sort_values("animal").set_index("animal")


def open_nwb(url):
    return h5py.File(remfile.File(url), "r")


def _table(f, path):
    if path not in f:
        return None
    return {k: f[path][k][:] for k in f[path].attrs["colnames"] if k not in ("tags", "group")}


def _load_tables(args):
    animal, url = args
    with open_nwb(url) as f:
        text = lambda p: f[p][()].decode()
        eeg, emg = f["acquisition/EEGElectricalSeries"], f["acquisition/EMGElectricalSeries"]
        return dict(
            animal=animal, url=url, genotype=text("general/subject/genotype"), sex=text("general/subject/sex"),
            session_start=text("session_start_time"), windows=f["intervals/epochs/start_time"][:],
            window_stops=f["intervals/epochs/stop_time"][:], epochs=_table(f, "intervals/epochs"),
            sleep=_table(f, "processing/behavior/sleep_states"), events=_table(f, "processing/behavior/seizure_events"),
            flags=_table(f, "processing/behavior/swd_epochs"),
            hourly=_table(f, "processing/behavior/seizure_counts_by_zt_hour"),
            spectra=_table(f, "processing/ecephys/sleep_state_power_spectra"),
            electrodes=_table(f, "general/extracellular_ephys/electrodes"),
            eeg_shape=eeg["data"].shape, emg_shape=emg["data"].shape, rate=eeg["starting_time"].attrs["rate"],
            uv_per_code=eeg["data"].attrs["conversion"] * 1e6, chunk=eeg["data"].chunks[0],
            eeg_description=eeg.attrs["description"])


def load_tables(files, workers=8):
    """Everything in the files but the raw traces, one dict per animal. Processes, as h5py reads one file at a time."""
    with ProcessPoolExecutor(workers) as pool:
        out = list(pool.map(_load_tables, files.url.items()))
    for d in out:
        d["het"] = d["genotype"] != "WT"
        d["stored"] = d["sleep"]["sleep_score"].reshape(2, N_EPOCHS)
        d["swd_stored"] = swd_events(d)
        d["swd"] = [e * EVENT_CLOCK.get(d["animal"], 1.0) for e in d["swd_stored"]]
    return out


# ---- SWD events and states -----------------------------------------------------------------------------------------

def swd_events(d):
    """[start, stop] of each SWD event in seconds from ZT 0, one array per day. A file without the table has none."""
    if d["events"] is None:
        return [np.zeros((0, 2)), np.zeros((0, 2))]
    e, out = d["events"], []
    for w, start in zip(WINDOWS, d["windows"]):
        k = e["baseline_window"] == w
        out.append(np.round(np.c_[e["start_time"][k], e["stop_time"][k]] - start, 3))
    return out


def as_stored(data):
    """The same animals with the SWD event times as the files have them (only GRIN2B-424 differs)."""
    return [{**d, "swd": d["swd_stored"]} for d in data]


def swd_epoch_mask(d, rule="overlap"):
    """Which epochs are SWD. 'overlap': an event overlaps them (main). 'flag': the lab scorer's rule, the point 0.1 s
    into the epoch lies in an event (it gives the files' swd_epochs table). 'none': no epoch."""
    m = np.zeros((2, N_EPOCHS), bool)
    point = np.arange(N_EPOCHS) * EPOCH_S + 0.1
    for day, events in enumerate(d["swd"]):
        for a, b in events:
            if rule == "overlap":
                m[day, int(a // EPOCH_S):int(np.ceil(b / EPOCH_S - 1e-9))] = True
            elif rule == "flag":
                m[day] |= (point >= a - 1e-3) & (point <= b + 1e-3)
    return m


def event_power(events, power, scale=1.0, shift=0.0):
    """Mean of a 0.2-s power trace inside the SWD events, with the event times scaled and shifted (s)."""
    c = np.r_[0, np.cumsum(power, dtype=float)]
    a = np.clip(np.round((events * scale + shift) * 5).astype(int), 0, len(power))
    return (c[a[:, 1]] - c[a[:, 0]]).sum() / max(1, (a[:, 1] - a[:, 0]).sum())


def log_power(power):
    """z-scored log of a 0.2-s power trace, its top 0.1% clipped."""
    x = np.log(np.minimum(power, np.quantile(power, 0.999)) + 1)
    return (x - x.mean()) / x.std()


def states(d, rule="overlap"):
    s = d["stored"].copy()
    s[swd_epoch_mask(d, rule)] = SWD
    return s


def bouts(day_states):
    """State and length (epochs) of each run of one state."""
    cuts = np.r_[0, np.flatnonzero(np.diff(day_states)) + 1, len(day_states)]
    return day_states[cuts[:-1]], np.diff(cuts)


def _nanmean(x):
    x = np.asarray(x, float)
    return x[~np.isnan(x)].mean() if (~np.isnan(x)).any() else np.nan


def swd_measures(data):
    """SWD number, mean duration (s) and total duration (min) per day, averaged over the two days. The mean duration
    is missing for a day without SWDs."""
    rows = []
    for d in data:
        dur = [e[:, 1] - e[:, 0] for e in d["swd"]]
        rows.append(dict(animal=d["animal"], het=d["het"], sex=d["sex"], number=np.mean([len(x) for x in dur]),
                         mean_duration=_nanmean([x.mean() if len(x) else np.nan for x in dur]),
                         total_min=np.mean([x.sum() / 60 for x in dur])))
    return pd.DataFrame(rows).set_index("animal")


def sleep_measures(data, rule="overlap"):
    """Minutes, number of bouts and mean bout duration (s) per day of each state, averaged over the two days."""
    rows = []
    for d in data:
        s, row = states(d, rule), dict(animal=d["animal"], het=d["het"])
        for name, code in STATES.items():
            per_day = [bouts(day) for day in s]
            row[f"{name}_min"] = (s == code).sum(1).mean() * EPOCH_S / 60
            row[f"{name}_bouts"] = np.mean([(v == code).sum() for v, _ in per_day])
            row[f"{name}_bout_s"] = np.mean([n[v == code].mean() * EPOCH_S for v, n in per_day])
        rows.append(row)
    return pd.DataFrame(rows).set_index("animal")


def hourly_swd(data):
    """Animals x 24: SWDs that start in each ZT hour, mean of the two days."""
    edges = np.arange(25) * 3600
    return np.array([np.mean([np.histogram(e[:, 0], edges)[0] for e in d["swd"]], 0) for d in data])


def hourly_minutes(data, code, rule="overlap"):
    return np.array([(states(d, rule) == code).reshape(2, 24, 720).sum(2).mean(0) * EPOCH_S / 60 for d in data])


def swd_context(data):
    """One row per SWD: the stored state of the epoch before the one that holds its start, whether any of the six
    epochs before is NREM, and whether they hold a wake epoch followed directly by a NREM epoch. The days are
    consecutive, so epochs before ZT 0 of BL2 come from BL1."""
    rows = []
    for d in data:
        s = d["stored"].ravel()
        for day, events in enumerate(d["swd"]):
            for start in events[:, 0]:
                i = day * N_EPOCHS + int(start // EPOCH_S)
                if i == 0:
                    continue                         # no epoch before it (counted by the notebook)
                six = s[max(0, i - 6):i]
                rows.append((d["animal"], d["het"], day, s[i - 1], (six == NREM).any(),
                             ((six[:-1] == WAKE) & (six[1:] == NREM)).any()))
    t = pd.DataFrame(rows, columns=["animal", "het", "day", "before", "nrem_in_six", "transition"])
    t["before_six"] = np.where(t.nrem_in_six, NREM, t.before)
    return t


# ---- tests ---------------------------------------------------------------------------------------------------------

def rank_sum(wt, het):
    """Wilcoxon rank-sum test; W is R's (the U of the wild types). Exact without ties and normal with them, as R's
    wilcox.test does below 50 animals per group."""
    wt, het = np.asarray(wt, float), np.asarray(het, float)
    ties = len(np.unique(np.r_[wt, het])) < len(wt) + len(het)
    r = stats.mannwhitneyu(wt, het, method="asymptotic" if ties else "exact")
    return r.statistic, r.pvalue


def split_plot(y, het):
    """F and p of a split-plot ANOVA, y animals x levels: genotype between, level within, and their interaction. The
    groups differ in size, so the test of the level depends on the type of sum of squares; both are given. 'level' is
    type III (lmerTest's default), 'level_II' type II (car's default). Genotype and interaction do not depend on it."""
    y, het = np.asarray(y, float), np.asarray(het, bool)
    n, k = y.shape
    a, b = y[~het], y[het]
    ss_g = sum(k * len(g) * (g.mean() - y.mean()) ** 2 for g in (a, b))
    ms_subject = sum(k * ((g.mean(1) - g.mean()) ** 2).sum() for g in (a, b)) / (n - 2)
    df_e = (n - 2) * (k - 1)
    ms_e = sum(((g - g.mean(1, keepdims=True) - g.mean(0) + g.mean()) ** 2).sum() for g in (a, b)) / df_e
    pa, pb = a.mean(0) - a.mean(), b.mean(0) - b.mean()
    weight = len(a) * len(b) / n
    f = dict(genotype=ss_g / ms_subject,
             level=4 * weight * (((pa + pb) / 2) ** 2).sum() / (k - 1) / ms_e,
             level_II=n * ((y.mean(0) - y.mean()) ** 2).sum() / (k - 1) / ms_e,
             interaction=weight * ((pa - pb) ** 2).sum() / (k - 1) / ms_e)
    out = {name: (v, stats.f.sf(v, *((1, n - 2) if name == "genotype" else (k - 1, df_e)))) for name, v in f.items()}
    out["ms_subject_over_error"] = ms_subject / ms_e  # above 1: the mixed model has the same F tests
    return out


def two_way(long, value, a, b):
    """Type II two-way ANOVA with interaction, and Tukey's HSD over the a-by-b groups, read for the pairs of a within
    each level of b."""
    import statsmodels.api as sm
    import statsmodels.formula.api as smf
    from statsmodels.stats.multicomp import pairwise_tukeyhsd
    t = long[[value, a, b]].rename(columns={value: "y", a: "a", b: "b"})
    t["a"] = t["a"].astype(str)
    table = sm.stats.anova_lm(smf.ols("y ~ C(a) * C(b)", t).fit(), typ=2)
    hsd = pairwise_tukeyhsd(t.y.to_numpy(), (t.a + "|" + t.b).to_numpy())
    pairs = {}
    for (i, j), p in zip(zip(*np.triu_indices(len(hsd.groupsunique), 1)), hsd.pvalues):
        (a1, b1), (a2, b2) = (str(hsd.groupsunique[q]).split("|") for q in (i, j))
        if b1 == b2:
            pairs[b1] = float(p)
    names = {"C(a)": a, "C(b)": b, "C(a):C(b)": "interaction"}
    return {names[i]: (table.F[i], table["PR(>F)"][i]) for i in names}, pairs


# ---- raw traces ----------------------------------------------------------------------------------------------------

def _bridge(x, lost):
    if lost.any() and not lost.all():
        i = np.arange(len(x))
        x[lost] = np.interp(i[lost], i[~lost], x[~lost])
    return x


def epoch_spectra(task):
    """Stream the two baseline days of one animal and return, per channel asked for, the Welch spectrum (uV^2/Hz, 0-48
    Hz) of each 5-s epoch, which epochs are usable, and the 5-20 Hz power in 0.2-s bins of the first channel. Epochs
    lie on the scoring grid. Chunks are read one at a time and only the channels needed are kept."""
    animal, url, windows, channels = task
    freq = np.fft.rfftfreq(501, 1 / RATE)
    keep = freq <= 48
    band = signal.butter(3, [0.2, 100], "bandpass", fs=RATE, output="sos")
    fast = signal.butter(3, [5, 20], "bandpass", fs=RATE, output="sos")
    out = dict(animal=animal, freq=freq[keep], psd={c: [] for c in channels}, ok={c: [] for c in channels},
               lost=[], too_high={c: [] for c in channels}, power=[], chunk_start=None)
    with open_nwb(url) as f:
        data = f["acquisition/EEGElectricalSeries/data"]
        scale, step = data.attrs["conversion"] * 1e6, data.chunks[0]
        out["chunk"] = step
        for start in windows:
            first = int(round(start * RATE))
            last = first + N_EPOCHS * EPOCH_SAMPLES
            raw = np.empty((last - first, len(channels)), np.int16)
            for c in range(first // step, (last - 1) // step + 1):
                lo, hi = max(first, c * step), min(last, (c + 1) * step)
                raw[lo - first:hi - first] = data[lo:hi][:, channels]
            lost = raw[:, 0] == LOST
            lost_epoch = lost.reshape(N_EPOCHS, -1).mean(1)
            out["lost"].append(lost_epoch)
            for j, c in enumerate(channels):
                x = _bridge(raw[:, j].astype(np.float64), lost) * scale
                x -= x.mean()
                if j == 0:
                    p = signal.sosfiltfilt(fast, x) ** 2
                    q = np.linspace(0, len(p), DAY_S * 5 + 1).round().astype(int)
                    out["power"].append((np.add.reduceat(p, q[:-1]) / np.diff(q)).astype(np.float32))
                    del p
                x = signal.sosfiltfilt(band, x).reshape(N_EPOCHS, EPOCH_SAMPLES)
                high = np.abs(x).max(1) > 3000
                spec = np.empty((N_EPOCHS, keep.sum()), np.float32)
                for a in range(0, N_EPOCHS, 2880):
                    spec[a:a + 2880] = signal.welch(x[a:a + 2880], RATE, "hann", 501, 250)[1][:, keep]
                out["psd"][c].append(spec)
                out["too_high"][c].append(high)
                out["ok"][c].append((lost_epoch == 0) & ~high)
                del x
    for k in ("psd", "ok", "too_high"):
        out[k] = {c: np.stack(v) for c, v in out[k].items()}
    out["lost"], out["power"] = np.stack(out["lost"]), np.stack(out["power"])
    return out


def all_epoch_spectra(data, workers=3):
    """epoch_spectra for every animal: channel S1_Tr_R (index 0), and the channel the lab's sleep scorer used."""
    tasks = []
    for d in data:
        names = d["electrodes"]["channel_name"].tolist()
        used = {names.index(c) for c in d["epochs"]["sleep_scoring_eeg_channel"]}
        tasks.append((d["animal"], d["url"], d["windows"], [names.index(b"S1_Tr_R")] + sorted(used)))
    with ProcessPoolExecutor(workers) as pool:
        return {r["animal"]: r for r in pool.map(epoch_spectra, tasks)}


def window_mask(d, zts=(0, 4, 8, 12, 16, 20)):
    """Epochs of the claims file's raw windows: for each ZT of each day, the epochs wholly inside the first storage
    chunk that starts at or after it (24 min; the chunk that holds ZT 0 itself starts before the first day)."""
    m = np.zeros((2, N_EPOCHS), bool)
    for day, start in enumerate(d["windows"]):
        zero = int(round(start * RATE))
        for zt in zts:
            lo = -(-(zero + int(round(zt * 3600 * RATE))) // d["chunk"]) * d["chunk"] - zero
            m[day, -(-lo // EPOCH_SAMPLES):(lo + d["chunk"]) // EPOCH_SAMPLES] = True
    return m


def state_spectra(spec, d, channel, where=None, rule="overlap", extra=None):
    """Spectra of one animal by state, from the usable epochs (inside `where`): absolute (uV^2/Hz) and divided by the
    mean spectrum over wake, NREM and REM epochs. A value is the mean of the two days' means. Also the epochs used."""
    s, ok = states(d, rule), spec["ok"][channel]
    if where is not None:
        ok = ok & where
    if extra is not None:
        ok = ok & extra
    psd = spec["psd"][channel]
    base = psd[ok & (s != SWD)].mean(0, dtype=np.float64)
    absolute, count = {}, {}
    for name, code in {**STATES, "SWD": SWD}.items():
        k = ok & (s == code)
        count[name] = int(k.sum())
        days = [psd[i][k[i]].mean(0, dtype=np.float64) for i in (0, 1) if k[i].any()]
        if days:
            absolute[name] = np.mean(days, 0)
    return absolute, {n: v / base for n, v in absolute.items()}, count


def stored_spectra(d, state):
    """The frequencies and {day: spectrum} of the lab's spectra in the file, for 'wake', 'NREM', 'REM' or 'SWD'.
    They are log10 amplitude relative to each frequency's 5th percentile, not power over the animal's mean."""
    t, name = d["spectra"], "Wake" if state == "wake" else state
    days = {}
    for i, w in enumerate(WINDOWS):
        rows = t["baseline_window"] == w
        if name in t and rows.any() and np.nanmax(t[name][rows]) > 0:
            days[i] = t[name][rows]
    return t["frequency_hz"][t["baseline_window"] == t["baseline_window"][0]], days


def band_means(freq, spectrum, bands=BANDS):
    return {b: spectrum[(freq >= lo) & (freq < hi)].mean() for b, (lo, hi) in bands.items()}


# ---- the lab's SWD detector ----------------------------------------------------------------------------------------

def detect_swds(task):
    """The lab's detector on the first baseline day of one animal, for each channel asked for: the start and stop (s
    from ZT 0) of its SWDs. It follows TAINI_autodetect.m, first_spec.m and cepstral_analysis.m of
    AUTOMATIC-SLEEP-SCORER (commit 95b25fb): outliers beyond 4.5 scaled MAD bridged, high-pass, two samples dropped in
    1252 to reach 250 Hz, multitaper spectrogram (1-s window, 0.2-s step, 3 tapers), cepstrum of its log, threshold 16,
    events closer than 2 s joined, events of 0.8 s or less dropped. A zero-phase Butterworth filter at 2 Hz stands in for
    MATLAB's highpass, so a few events differ."""
    animal, url, start, channels = task
    first = int(round(start * RATE))
    last = first + N_EPOCHS * EPOCH_SAMPLES
    raw = np.empty((last - first, len(channels)), np.int16)
    with open_nwb(url) as f:
        data = f["acquisition/EEGElectricalSeries/data"]
        step = data.chunks[0]
        for c in range(first // step, (last - 1) // step + 1):
            lo, hi = max(first, c * step), min(last, (c + 1) * step)
            raw[lo - first:hi - first] = data[lo:hi][:, channels]
    lost, out = raw[:, 0] == LOST, {}
    tapers = (signal.windows.dpss(250, 2, 3) * np.sqrt(250)).astype(np.float32)
    for j, c in enumerate(channels):
        x = _bridge(raw[:, j] * (13 / 4095), lost)
        away = np.abs(x - np.median(x))
        x = _bridge(x, away > 4.5 * 1.4826 * np.median(away))
        x = signal.sosfiltfilt(signal.butter(4, 2, "high", fs=RATE, output="sos"), x - x.mean()) * 1000
        x = np.delete(x, np.s_[1251::1252])
        x = np.delete(x, np.s_[1250::1251])
        windows, score = np.lib.stride_tricks.sliding_window_view(x, 250)[::50], []
        for a in range(0, len(windows), 20000):
            w = windows[a:a + 20000].astype(np.float32)
            power = sum(np.abs(np.fft.rfft(w * t, 512) / 250) ** 2 for t in tapers) / 3
            cep = 4 * np.fft.ifft(np.log(power[:, :164] + 1e-30), axis=1).real
            score.append(cep[:, 0] - cep[:, 2:12].sum(1))
        above = np.diff(np.r_[0, 0, np.concatenate(score) >= 16, 0, 0, 0].astype(int))
        events = []
        for a, b in zip(np.flatnonzero(above == 1) * 0.2 + 0.3, np.flatnonzero(above == -1) * 0.2 + 0.1):
            if events and a - events[-1][1] < 2:
                events[-1][1] = b
            else:
                events.append([a, b])
        out[c] = np.array([e for e in events if e[1] - e[0] > 0.8]).reshape(-1, 2)
    return animal, out


def overlap(a, b):
    """Time covered by both sets of events over the time covered by either, on a 0.2-s grid."""
    grids = []
    for events in (a, b):
        m = np.zeros(DAY_S * 5 + 50, bool)
        for s, e in events:
            m[int(round(s * 5)):int(round(e * 5)) + 1] = True
        grids.append(m)
    return (grids[0] & grids[1]).sum() / max(1, (grids[0] | grids[1]).sum())
