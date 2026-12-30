"""Load OpenNeuro ds009134 (snapshot 1.0.0), preprocess its EEG, decode it, and compute Bayes factors.

Where each parameter comes from. Letters are the shared methods in the opening comment of
claims/ramirez-haro-2026.yaml, which cites the paper (doi:10.1167/jov.26.8.4) and its code
(github.com/Almudena607/illusory-occlusion at 6749109915937bd66b5042d21cb221cf0eed0e22).

- Preprocessing (P): Methods, "EEG recording and preprocessing". Common average reference, 0.1 to 100 Hz,
  epochs of -100 to 800 ms, baseline -100 to 0 ms, then down-sampling to 1000 Hz. The order (reference,
  filter, epoch, resample), the 64 scalp channels and MNE's default filter and resampling settings
  are those of run_preprocess in eeg/data/functions.py.
- Labels (L): the file name in `stimpath`, as functions.py reads it.
- Decoding (D): Methods, "EEG decoding analyses", and functions.py. Linear discriminant analysis with equal
  priors at each sample, leaving one sequence out, balanced accuracy averaged over folds.
  The pooled covariance is solved directly, which gives the same classifier as scikit-learn's default (SVD)
  solver; `compare_routines` compares the two in three subjects. The average reference makes the 64 channels sum to zero, so one
  channel is dropped before solving; LDA does not change under an invertible linear map of the remaining 63.
- Smoothing (S): centered rolling mean of 10 samples, min_periods 1, from the paper's notebook.
- Bayes factors (B): Methods, "Statistical analysis", and statistics.R. Cauchy prior of width 0.707,
  truncated to the stated interval, against the point null.

Recordings are read into memory from the snapshot's pinned addresses, one at a time; nothing is written
to disk.
"""
import io
import json
import re
import warnings
from concurrent.futures import ThreadPoolExecutor

import mne
import numpy as np
import pandas as pd
import requests
from scipy import fft, integrate, stats
from threadpoolctl import threadpool_limits

DATASET = "ds009134"
VERSION = "1.0.0"
RELATED = "openneuro:ds009134/1.0.0"
SFREQ = 2048
RSCALE = np.sqrt(2) / 2  # "medium" in the BayesFactor package, 0.707 in the Methods
CHANCE = {"alignment": 1 / 2, "category": 1 / 2, "object": 1 / 30}
WORKERS = 4
mne.set_log_level("ERROR")


CODE = ("https://raw.githubusercontent.com/Almudena607/illusory-occlusion/"
        "6749109915937bd66b5042d21cb221cf0eed0e22/")


def code_source(path):
    """The authors' code at the commit the claims file cites, as (place, line) pairs; for a notebook, its cells and printed text."""
    text = get(CODE + path).decode("utf-8")
    if not path.endswith(".ipynb"):
        return [(f"line {i}", line) for i, line in enumerate(text.splitlines(), 1)]
    out = []
    for i, cell in enumerate(json.loads(text)["cells"]):
        out += [(f"cell {i}", line) for line in "".join(cell["source"]).splitlines()]
        for output in cell.get("outputs", []):
            out += [(f"cell {i}, output", line) for line in "".join(output.get("text", [])).splitlines()]
    return out


def code_lines(source, pattern, where=""):
    """The lines of `source` that match `pattern`, in places that match `where`."""
    return [(place, line.strip()) for place, line in source if re.search(pattern, line) and re.search(where, place)]


def list_files():
    """The snapshot's files: filename -> {size, id, urls}."""
    query = ('query { snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, VERSION))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def get(url, start=None, stop=None):
    """Bytes start to stop (exclusive) of an address, or all of it, with retries."""
    headers = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
    for attempt in range(6):
        try:
            r = requests.get(url, headers=headers, timeout=120)
            r.raise_for_status()
            if start is None or len(r.content) == stop - start:
                return r.content
        except requests.RequestException:
            if attempt == 5:
                raise
    raise OSError(f"incomplete read of {url}")


def bdf_name(sub):
    return f"{sub}/eeg/{sub}_task-detection_eeg.bdf"


def events_name(sub):
    return f"{sub}/eeg/{sub}_task-detection_events.tsv"


def load_events(files, sub):
    """The events table with the labels of (L) added."""
    ev = pd.read_csv(io.BytesIO(get(files[events_name(sub)]["urls"][0])), sep="\t")
    name = ev.stimpath.str.split("\\").str[-1]
    ev["stimulus"] = name
    ev["aligned"] = name.str.contains("_valid_")
    ev["partial"] = name.str.contains("_behind_")
    code = name.str.extract(r"^(\d{7})_")[0]
    ev["category"] = pd.to_numeric(code.str[0])   # first digit, 0 nonbiological and 1 biological
    ev["object"] = pd.to_numeric(code.str[:3])    # first three digits, 30 objects
    return ev


def bdf_header(url):
    h = get(url, 0, 256 * 100)
    ns = int(h[252:256])

    def field(offset, width):
        base = 256 + ns * offset
        return [h[base + width * i: base + width * (i + 1)].decode("latin1").strip() for i in range(ns)]

    phys = np.array(field(104, 8), float), np.array(field(112, 8), float)
    dig = np.array(field(120, 8), float), np.array(field(128, 8), float)
    return {"labels": field(0, 16), "unit": field(96, 8), "samples": int(field(216, 8)[0]),
            "gain": (phys[1] - phys[0]) / (dig[1] - dig[0]), "records": int(h[236:244]),
            "seconds": float(h[244:252]), "bytes": int(h[184:192]), "ns": ns, "start": h[168:184].decode()}


def load_bdf(files, sub):
    """(int32 array of the 64 scalp channels by sample, status channel, header)."""
    f = files[bdf_name(sub)]
    url = f["urls"][0]
    head = bdf_header(url)
    ns, spr, nrec = head["ns"], head["samples"], head["records"]
    assert spr * head["seconds"] ** -1 == SFREQ
    # A file can hold fewer records than its header declares (sub-12); only complete ones are read.
    held = (int(f["size"]) - head["bytes"]) / (ns * spr * 3)
    head["records held"] = held
    nrec = min(nrec, int(held))
    status_at = head["labels"].index("Status")
    eeg = np.empty((64, nrec * spr), np.int32)
    status = np.empty(nrec * spr, np.int32)
    step = 48  # one-second records per request

    def part(first):
        last = min(first + step, nrec)
        size = ns * spr * 3
        raw = get(url, head["bytes"] + first * size, head["bytes"] + last * size)
        b = np.frombuffer(raw, np.uint8).reshape(last - first, ns, spr, 3)
        span = slice(first * spr, last * spr)
        for ch in list(range(64)) + [status_at]:
            v = np.zeros((last - first, spr, 4), np.uint8)
            v[..., 1:] = b[:, ch]
            v = (v.reshape(-1, 4).view("<i4")[:, 0]) >> 8
            if ch == status_at:
                status[span] = v
            else:
                eeg[ch, span] = v

    with ThreadPoolExecutor(8) as pool:
        list(pool.map(part, range(0, nrec, step)))
    return eeg, status, head


def trigger_onsets(status):
    """Samples where the 16 trigger bits change, and their new values (functions.py, run_preprocess)."""
    v = status & 0xFFFF
    at = 1 + np.flatnonzero(np.diff(v))
    return at, v[at]


FIRST, LAST = round(-0.1 * SFREQ), round(0.8 * SFREQ)


def mne_epochs(x):
    """Baseline-correct and resample epochs (trial by sample) of one channel with MNE."""
    info = mne.create_info(1, SFREQ, "eeg")
    ep = mne.EpochsArray(x[:, None], info, tmin=FIRST / SFREQ, baseline=(-0.1, 0), proj=False)
    ep.resample(1000, n_jobs=1)
    return ep.get_data(copy=False)[:, 0], ep.times


def preprocess(eeg, gain, onsets, channels=range(64)):
    """(P). Epochs in microvolts, trial by channel by time (float32), and times in s.

    MNE's filter is applied as one FFT product, and MNE's baseline correction and resampling, which are linear,
    as the matrix they give for unit impulses. `mne_check` compares the result with MNE called directly.
    """
    mean = np.zeros(eeg.shape[1])
    for row in eeg:
        mean += row
    mean /= len(eeg)
    index = onsets[:, None] + np.arange(FIRST, LAST + 1)[None]
    n = eeg.shape[1]
    kernel = mne.filter.create_filter(np.zeros(n), SFREQ, 0.1, 100)
    edge, half = len(kernel) - 1, (len(kernel) - 1) // 2
    size = fft.next_fast_len(n + 2 * edge + len(kernel), real=True)
    kernel_f = fft.rfft(kernel, size)
    resampler, times = mne_epochs(np.eye(LAST - FIRST + 1))
    out = np.empty((len(onsets), len(channels), len(times)), np.float32)

    def channel(i):
        x = (eeg[channels[i]] - mean) * gain
        padded = np.concatenate([2 * x[0] - x[edge:0:-1], x, 2 * x[-1] - x[-2:-edge - 2:-1]])
        y = fft.irfft(fft.rfft(padded, size) * kernel_f, size)[edge + half:edge + half + n]
        out[:, i] = y[index] @ resampler

    with threadpool_limits(1), ThreadPoolExecutor(WORKERS) as pool:
        list(pool.map(channel, range(len(channels))))
    return out, times


def mne_check(eeg, gain, onsets, ch):
    """One channel's epochs from MNE's own filter, baseline and resampling."""
    x = (eeg[ch] - eeg.mean(0)) * gain
    y = mne.filter.filter_data(x, SFREQ, 0.1, 100, n_jobs=1)
    return mne_epochs(y[onsets[:, None] + np.arange(FIRST, LAST + 1)[None]])[0]


def lda_time_course(x, y, groups, samples=None):
    """(D). Balanced accuracy at each sample, averaged over the leave-one-group-out folds."""
    classes, y = np.unique(y, return_inverse=True)
    folds, g = np.unique(groups, return_inverse=True)
    n_k, n_g = len(classes), len(folds)
    counts = np.zeros((n_g, n_k))
    np.add.at(counts, (g, y), 1)
    train_n = counts.sum(0) - counts
    assert (train_n > 0).all()
    order = np.argsort(g * n_k + y, kind="stable")
    x, y, g = x[order], y[order], g[order]
    cell = np.zeros((len(y), n_g * n_k))
    cell[np.arange(len(y)), g * n_k + y] = 1
    bounds = np.searchsorted(g, np.arange(n_g + 1))
    samples = range(x.shape[2]) if samples is None else samples

    def at(t):
        d = x[:, :-1, t].astype(float)
        d -= d.mean(0)
        sums = (cell.T @ d).reshape(n_g, n_k, -1)
        scatter = np.stack([d[a:b].T @ d[a:b] for a, b in zip(bounds[:-1], bounds[1:])])
        means = (sums.sum(0) - sums) / train_n[..., None]
        within = scatter.sum(0) - scatter - np.einsum("gk,gki,gkj->gij", train_n, means, means, optimize=True)
        w = np.linalg.solve(within, means.transpose(0, 2, 1))
        b = -0.5 * np.einsum("gki,gik->gk", means, w)
        hit = np.empty(len(y))
        for f, (a, z) in enumerate(zip(bounds[:-1], bounds[1:])):
            hit[a:z] = np.argmax(d[a:z] @ w[f] + b[f], 1) == y[a:z]
        right = np.bincount(g * n_k + y, hit, n_g * n_k).reshape(n_g, n_k)
        with np.errstate(invalid="ignore"):
            return np.nanmean(right / counts, 1).mean()

    with threadpool_limits(1), ThreadPoolExecutor(WORKERS) as pool:
        return np.array(list(pool.map(at, samples)))


def lda_check(x, y, groups, samples):
    """The same accuracies from scikit-learn, as functions.py computes them (all 64 channels, SVD solver)."""
    from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
    from sklearn.model_selection import LeaveOneGroupOut, cross_val_score
    k = len(np.unique(y))
    clf = LinearDiscriminantAnalysis(priors=np.ones(k) / k)
    with threadpool_limits(1), warnings.catch_warnings():
        # A left-out sequence need not hold every object; balanced accuracy averages over those it holds.
        warnings.filterwarnings("ignore", message="y_pred contains classes not in y_true")
        return np.array([cross_val_score(clf, x[:, :, t].astype(float), y, groups=groups, cv=LeaveOneGroupOut(),
                                         scoring="balanced_accuracy", n_jobs=1).mean() for t in samples])


def smooth(acc):
    """(S). Participant by time array, smoothed over time."""
    return pd.DataFrame(np.asarray(acc).T).rolling(10, center=True, min_periods=1).mean().to_numpy().T


def _bf(t, n, intervals):
    """Bayes factor of a Cauchy(0, RSCALE) prior truncated to `intervals`, against delta = 0, for each t."""
    t = np.atleast_1d(np.asarray(t, float))
    total, mass = np.zeros_like(t), 0.0
    for low, high in intervals:
        # Effect sizes beyond 15 have no likelihood here, so an infinite end is integrated to 15.
        # delta = tan(u) spreads the points over the interval.
        u = np.linspace(np.arctan(max(low, -15)), np.arctan(min(high, 15)), 1501)
        d = np.tan(u)
        weight = stats.cauchy.pdf(d, scale=RSCALE) * (1 + d ** 2)
        with ThreadPoolExecutor(WORKERS) as pool:  # in parts, for speed; each t is computed on its own
            like = np.concatenate(list(pool.map(lambda part: np.nan_to_num(stats.nct.pdf(part[:, None], n - 1, d[None] * np.sqrt(n))),
                                                np.array_split(t, WORKERS))))
        total += integrate.simpson(like * weight, x=u, axis=1)
        mass += stats.cauchy.cdf(high, scale=RSCALE) - stats.cauchy.cdf(low, scale=RSCALE)
    return total / mass / stats.t.pdf(t, n - 1)


def t_stat(x):
    return x.mean(0) / (x.std(0, ddof=1) / np.sqrt(len(x)))


def bf_chance(acc, chance):
    """(B), against chance: effects of 0.5 and larger against the point null."""
    return _bf(t_stat(acc - chance), len(acc), [(0.5, np.inf)])


def bf_difference(a, b):
    """(B), paired: effects below -0.5 or above 0.5 against the point null."""
    return _bf(t_stat(a - b), len(a), [(-np.inf, -0.5), (0.5, np.inf)])


def runs(flag, ms, minimum=9, start=0, stop=800):
    """Runs of at least `minimum` consecutive samples from start to stop: (first ms, last ms, samples)."""
    inside = np.flatnonzero((ms >= start - 0.5) & (ms <= stop + 0.5))
    out, begin = [], None
    for i in list(inside) + [None]:
        if i is not None and flag[i]:
            begin = i if begin is None else begin
            end = i
        elif begin is not None:
            if end - begin + 1 >= minimum:
                out.append((float(round(ms[begin], 1)), float(round(ms[end], 1)), int(end - begin + 1)))
            begin = None
    return out


def onset(run_list, earliest=50):
    """First sample of the first run that starts after 50 ms (T), or nan."""
    later = [r[0] for r in run_list if r[0] > earliest]
    return later[0] if later else np.nan


def usable_subjects(files):
    """Subjects with both a recording and an events table."""
    subs = sorted({f.split("/")[0] for f in files if f.startswith("sub-")})
    return [s for s in subs if bdf_name(s) in files and events_name(s) in files]


def complete_sequences(ev, samples):
    """The events of the sequences whose every epoch lies inside a recording of this many samples."""
    cut = ev.onsetsample + LAST >= samples
    return ev[~ev.sequencenumber.isin(ev.sequencenumber[cut])]


def decode_subject(ev, raw):
    """All decoding time courses of one subject, and the numbers used to check its recording.

    Keys of the accuracies: (label, trials, folds). Folds are "sequences", the 24 sequences (Methods), or, as a
    variant for category and object, "blocks", the 12 values of `blocksequencenumber` (functions.py, run_main_decoding).
    Only sequences recorded to the end are used, which matters for sub-12, whose file is cut short.
    The label "partial", partial against full image, is not a claim of the paper. It is the code's
    "position" control and serves here to check that the events and the EEG share a clock.
    """
    eeg, status, head = raw
    all_events, ev = len(ev), complete_sequences(ev, eeg.shape[1])
    onsets = ev.onsetsample.to_numpy()
    at, value = trigger_onsets(status)
    stim = at[value == 40708]  # the stimulus-onset code of run_preprocess
    x, times = preprocess(eeg, head["gain"][0], onsets)
    sd = x.std((0, 2))
    info = {"start": head["start"], "seconds declared": head["records"] * head["seconds"],
            "seconds held": round(head["records held"] * head["seconds"], 1), "extra channels": head["ns"] - 65,
            "onset triggers": len(stim), "events": all_events, "events used": len(ev),
            "sequences used": ev.sequencenumber.nunique(), "used events on a trigger": int(np.isin(onsets, stim).sum()),
            "channel SD median uV": float(np.median(sd)), "channel SD max uV": float(sd.max())}
    shown = (ev.istarget == 0).to_numpy()
    aligned, partial = ev.aligned.to_numpy(), ev.partial.to_numpy()
    acc = {}

    def run(label, trials, mask, folds="sequencenumber"):
        acc[label, trials, "blocks" if folds.startswith("block") else "sequences"] = lda_time_course(
            x[mask], ev[label].to_numpy()[mask], ev[folds].to_numpy()[mask])

    run("partial", "all", shown)
    run("aligned", "all", shown)
    run("aligned", "partial only", shown & partial)
    for name, side in (("aligned", aligned), ("misaligned", ~aligned)):
        for label in ("category", "object"):
            for folds in ("sequencenumber", "blocksequencenumber"):
                run(label, name, shown & partial & side, folds)
    return acc, info, times, x


def decode_all(files, subjects, check=(), log=print):
    """Decode every subject, one recording at a time while the next one loads.

    Returns {key: subject by time array}, a table of checks, the times in ms, and, for the subjects in
    `check`, the comparison of the fast routines with MNE and scikit-learn.
    """
    import time
    accs, infos, compared = [], [], []
    with ThreadPoolExecutor(1) as ahead:
        nxt = ahead.submit(load_bdf, files, subjects[0])
        for i, sub in enumerate(subjects):
            began = time.time()
            raw = nxt.result()
            if i + 1 < len(subjects):
                nxt = ahead.submit(load_bdf, files, subjects[i + 1])
            ev = load_events(files, sub)
            acc, info, times, x = decode_subject(ev, raw)
            if sub in check:
                compared.append(compare_routines(ev, raw, x, acc).assign(subject=sub))
            accs.append(acc)
            infos.append({"subject": sub, **info})
            del raw, x
            log(f"{sub} {time.time() - began:.0f} s", end="; ", flush=True)
    return ({k: np.stack([a[k] for a in accs]) for k in accs[0]}, pd.DataFrame(infos).set_index("subject"),
            times * 1000, pd.concat(compared) if compared else None)


def compare_routines(ev, raw, x, acc):
    """Largest differences between this module's preprocessing and decoding and MNE's and scikit-learn's.

    Three channels at every sample and trial, and five decoding analyses at eight samples from -50 to 750 ms.
    """
    eeg, _, head = raw
    ev = complete_sequences(ev, eeg.shape[1])
    out = []
    for ch in (0, 31, 47):
        direct = mne_check(eeg, head["gain"][ch], ev.onsetsample.to_numpy(), ch)
        out.append((f"epochs of channel {ch + 1}, uV, against MNE", float(np.abs(x[:, ch] - direct).max()), float(direct.std())))
    shown, partial, aligned = (ev.istarget == 0).to_numpy(), ev.partial.to_numpy(), ev.aligned.to_numpy()
    samples = [50, 150, 200, 250, 330, 400, 600, 850]
    for label, key, m in (("aligned", "all", shown), ("category", "aligned", shown & partial & aligned),
                          ("category", "misaligned", shown & partial & ~aligned), ("object", "aligned", shown & partial & aligned),
                          ("object", "misaligned", shown & partial & ~aligned)):
        sk = lda_check(x[m], ev[label].to_numpy()[m], ev.sequencenumber.to_numpy()[m], samples)
        out.append((f"accuracy, {label}, {key}, 8 samples, against scikit-learn",
                    float(np.abs(sk - acc[label, key, "sequences"][samples]).max()), float(sk.mean())))
    return pd.DataFrame(out, columns=["what", "largest difference", "SD or mean of the values"])


def se(acc, ddof=0):
    """(S). Standard error over participants. The default is the standard deviation numpy gives by default, as in the
    paper's notebook (np.nanstd); ddof=1 gives the sample standard deviation, a variant."""
    return acc.std(0, ddof=ddof) / np.sqrt(len(acc))


def curve_runs(acc, chance, ms, ddof=0):
    """Runs of at least 9 samples from 0 to 800 ms where the group mean minus its standard error is above chance."""
    return runs(acc.mean(0) - se(acc, ddof) > chance, ms)


def above_chance(acc, chance, ms):
    """Runs of at least 9 samples above chance from 0 to 800 ms under each reading of the claims file.

    T1 and T2 are Bayes factors above 2 and above 6; curve is the group mean minus its standard error above chance.
    """
    bf = bf_chance(acc, chance)
    return {"T1": runs(bf > 2, ms), "T2": runs(bf > 6, ms), "curve": curve_runs(acc, chance, ms)}
