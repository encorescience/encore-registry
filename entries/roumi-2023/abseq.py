"""Loading, cleaning and measures for the MEG recordings of Al Roumi et al. (2023), OpenNeuro ds004483.

Where a parameter comes from is said beside it:

- "Mn" is step n of the method in the opening comment of claims/roumi-2023.yaml, which cites the
  paper's Methods or the author's repository (github.com/Fosca/Binary_Sequences at commit
  9528a5a749f707861aff91eedc3fe9f05c806ca3, called "code" here).
- "Methods, <section>" is a passage of the paper.
- "assumption" is a choice the paper and the code leave open. It is listed in the attempt record.
- "standard" is a choice that is not expected to change a result.

Nothing is written to disk: each run is read into memory, reduced and dropped.
"""

import io
import json
import platform
import time
import urllib.request
import warnings
import zlib
from pathlib import Path

import mne
import numpy as np
import pandas as pd
from sklearn.svm import SVC
from threadpoolctl import threadpool_info

mne.set_log_level("ERROR")

DATASET, TAG = "ds004483", "1.0.0"
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 20)]
SEQ_NAMES = ["Repeat", "Alternate", "Pairs", "Quadruplets", "Pairs&Alt.1", "Shrinking", "Complex"]
PATTERNS = [
    "0000000000000000", "0101010101010101", "0011001100110011", "0000111100001111",
    "0011010100110101", "0000111100110101", "0100011110110001",
]  # Figure 1A, with A = 0
COMPLEXITY = np.array([4, 6, 6, 6, 12, 15, 28.0])  # Figure 1A
DEVPOS = [[9, 12, 13, 15], [9, 12, 14, 15], [10, 11, 14, 15], [9, 12, 13, 15],
          [10, 11, 14, 15], [10, 11, 14, 15], [9, 12, 14, 15]]  # Figure 1A
N_TRIALS, N_HAB = 46, 10  # Methods, Stimuli and tasks
SFREQ = 250.0
ITEM = (-12, 150)  # samples of -50 to 600 ms at 250 Hz (M2); mne rounds -12.5 to -12
FULL = (-50, 1062)  # samples of -200 to 4250 ms (code, run_epochs)
TIMES = np.arange(ITEM[0], ITEM[1] + 1) * 4.0  # ms
FTIMES = np.arange(FULL[0], FULL[1] + 1) * 4.0  # ms
SW = 25  # samples of the 100 ms smoothing window (M8)
STIMES = TIMES[SW // 2 : SW // 2 + len(TIMES) - SW + 1]  # centres, as in the code
SEEDS = [0, 1000, 2000, 3000, 4000]
TRAIN_WINDOW = (131.0, 210.0)  # ms, code; the legend of Figure 8 rounds it to 130 to 210


def seed(claim, extra=0):
    """The seed the protocol gives a claim."""
    return zlib.crc32(f"roumi-2023/{claim}".encode()) + extra


def processor():
    """The processor, and the kind of code OpenBLAS uses on it, as results at a threshold depend on them."""
    info = Path("/proc/cpuinfo")
    lines = info.read_text().splitlines() if info.exists() else []
    model = next((line.split(":", 1)[1].strip() for line in lines if line.startswith("model name")), platform.processor())
    kinds = sorted({str(lib.get("architecture")) for lib in threadpool_info() if lib.get("internal_api") == "openblas"})
    return f"processor: {model}; OpenBLAS code: {', '.join(kinds)}"


# ---------------------------------------------------------------- files


def list_files(dataset=DATASET, tag=TAG):
    """The files of a pinned OpenNeuro snapshot, by name."""
    query = (
        '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
        "{ filename size annexed id urls } } }" % (dataset, tag)
    )
    request = urllib.request.Request(
        "https://openneuro.org/crn/graphql",
        json.dumps({"query": query}).encode(),
        {"Content-Type": "application/json"},
    )
    for k in range(5):
        try:
            answer = json.load(urllib.request.urlopen(request, timeout=120))
            return {f["filename"]: f for f in answer["data"]["snapshot"]["files"]}
        except Exception as error:  # a slow or dropped answer is asked again
            last = error
            time.sleep(3 * (k + 1))
    raise last


def fetch(entry):
    """One file's bytes, read into memory from its pinned address."""
    for k in range(6):
        try:
            data = urllib.request.urlopen(entry["urls"][0], timeout=120).read()
            if not entry["annexed"] or len(data) == entry["size"]:
                return data
            last = OSError(f"{len(data)} bytes of {entry['size']}")
        except Exception as error:
            last = error
        time.sleep(3 * (k + 1))
    raise last


def read_events(files, subject, run):
    """One run's events.tsv with its labels split into columns, or None when there is no file."""
    name = f"{subject}/meg/{subject}_task-abseq_run-{run:02d}_events.tsv"
    if name not in files:
        return None
    table = pd.read_csv(io.BytesIO(fetch(files[name])), sep="\t", encoding="utf-8-sig")
    labels = table.trial_type.str.extract(
        r"SequenceID_(?P<seq>\d+)/RunNumber_(?P<run>\d+)/StimPosition_(?P<pos>\d+)/StimID_(?P<stim>\d+)"
        r"/ViolationOrNot_(?P<dev>\d+)/Complexity_(?P<cplx>\d+)/ViolationInSequence_(?P<devpos>\d+)"
    ).astype(int)
    return pd.concat([table, labels], axis=1)


def runs_of(files, subject):
    return sorted(int(n[-10:-8]) for n in files if n.startswith(subject + "/") and "_run-" in n and n.endswith("_meg.fif"))


def label_runs(files, subject):
    """A label for each of the 736 sounds of every run of a participant.

    The tables have lost the first sounds of most first runs (their times came out negative) and the
    two last sounds of one run, and six first runs have no table. Rows are matched to the triggers by
    order. A lost habituation sound is known, since the 10 habituation trials repeat the run's
    sequence. The sequence of a run without a table is the one of the 14 (seven sequences, each
    starting with A or with B) that the participant's other runs lack (assumption). Test trials whose
    sounds are not all in the table have `known` False and are not used.
    """
    tables = {r: read_events(files, subject, r) for r in runs_of(files, subject)}
    seen, out = {}, {}
    for r, t in tables.items():
        if t is None:
            continue
        n = len(t)
        first = 736 - n if t.pos.iloc[-1] == 16 else 0
        lab = pd.DataFrame({"trial": np.repeat(np.arange(1, 47), 16), "pos": np.tile(np.arange(1, 17), 46)})
        at = slice(first, first + n)
        assert (lab["pos"].to_numpy()[at] == t["pos"].to_numpy()).all()
        s = int(t.seq.iloc[0]) - 1
        ok = t[t.dev == 0]
        flip = int(np.round(np.mean(ok.stim.to_numpy() != np.array([int(PATTERNS[s][p - 1]) for p in ok.pos]))))
        seen[r] = (s, flip)
        have = np.zeros(736, bool)
        have[at] = True
        for c in ("stim", "dev", "devpos"):
            v = np.zeros(736, int)
            v[at] = t[c]
            lab[c] = v
        out[r] = (lab, have)
    missing = [r for r, t in tables.items() if t is None]
    left = {(s, f) for s in range(7) for f in (0, 1)} - set(seen.values())
    for r in missing:
        assert len(missing) == 1 and len(left) == 1
        seen[r] = left.pop()
        lab = pd.DataFrame({"trial": np.repeat(np.arange(1, 47), 16), "pos": np.tile(np.arange(1, 17), 46)})
        lab["stim"], lab["dev"], lab["devpos"] = 0, 0, 0
        out[r] = (lab, np.zeros(736, bool))
    for r, (lab, have) in out.items():
        s, flip = seen[r]
        standard = np.array([int(PATTERNS[s][p - 1]) ^ flip for p in lab.pos])
        hab = (lab.trial <= N_HAB).to_numpy()
        lab.loc[hab & ~have, "stim"] = standard[hab & ~have]
        # a trial of the test phase is known when any of its rows is there: each row names the
        # position of the trial's deviant
        known = hab.copy()
        for k in range(N_HAB, N_TRIALS):
            rows = slice(16 * k, 16 * k + 16)
            # one run keeps the end of its last trial only, which is too little to use
            if have[rows].any() and have.sum() > 16:
                known[rows] = True
                d = int(lab.devpos.to_numpy()[rows].max())
                stim = standard[rows].copy()
                if d:
                    stim[d - 1] ^= 1
                lost = ~have[rows]
                assert (lab.stim.to_numpy()[rows][~lost] == stim[~lost]).all()
                lab.loc[lab.index[rows], "devpos"] = d
                lab.loc[lab.index[rows], "stim"] = stim
                lab.loc[lab.index[rows], "dev"] = (np.arange(1, 17) == d).astype(int)
        lab["known"], lab["in_table"] = known, have
        lab["seq"], lab["flip"], lab["run"] = s, flip, r
        lab["hab"] = hab
        out[r] = lab
    return dict(sorted(out.items()))


# ---------------------------------------------------------------- regressors


def surprise(stim, known, decay=100, prior=1.0):
    """-log2 p of each sound given the one before, for an observer of first-order transitions.

    The ideal observer of the paper's code (TransitionProbModel, 'fixed', order 1): counts of each
    transition multiplied by exp(-1/decay) at every sound and every pause, prior weight 1, with the
    pause between trials entered as a third symbol, so that no transition crosses it. The first sound
    of a trial has no surprise. `decay` None keeps every count. From the first unknown trial on,
    nothing is defined.
    """
    counts = np.zeros((2, 2))
    f = 1.0 if decay is None else np.exp(-1.0 / decay)
    out = np.full(len(stim), np.nan)
    for i, x in enumerate(stim):
        if not known[i]:
            break
        if i % 16 == 0:
            if i:
                counts *= f  # the pause
            counts *= f
            continue
        prev = stim[i - 1]
        out[i] = -np.log2((counts[prev, x] + prior) / (counts[prev].sum() + 2 * prior))
        counts[prev, x] += 1
        counts *= f
    return out


def add_regressors(lab):
    """Surprise and repetition or alternation of each sound and of the next one."""
    lab = lab.copy()
    stim = lab.stim.to_numpy()
    lab["sur"] = surprise(stim, lab.known.to_numpy())
    alt = np.full(len(stim), np.nan)
    alt[1:] = (stim[1:] != stim[:-1]).astype(float)
    alt[lab.pos.to_numpy() == 1] = np.nan  # after the pause, as the surprise
    alt[~lab.known.to_numpy()] = np.nan
    lab["alt"] = alt
    for c in ("sur", "alt"):
        lab[c + "_next"] = np.append(lab[c].to_numpy()[1:], np.nan)
    return lab


# ---------------------------------------------------------------- cleaning


def average_head(transforms):
    """The mean of the runs' device-to-head transforms (rotation through its quaternion)."""
    from scipy.spatial.transform import Rotation

    mats = np.array([t["trans"] for t in transforms])
    out = np.eye(4)
    out[:3, :3] = Rotation.from_matrix(mats[:, :3, :3]).mean().as_matrix()
    out[:3, 3] = mats[:, :3, 3].mean(0)
    return mne.transforms.Transform("meg", "head", out)


def load_run(files, subject, run):
    """One raw recording in memory: MEG, EOG, ECG and the trigger times (samples from its start)."""
    name = f"{subject}/meg/{subject}_task-abseq_run-{run:02d}_meg.fif"
    raw = mne.io.read_raw_fif(io.BytesIO(fetch(files[name])), preload=True, allow_maxshield="yes")
    onsets = mne.find_events(raw, "STI008", shortest_event=1)[:, 0] - raw.first_samp
    # 46 trials of 16 sounds 250 ms apart, with a longer gap after each trial
    gaps = np.diff(onsets)
    assert len(onsets) == 736 and (gaps[15::16] > 150).all() and gaps.min() >= 55
    raw.pick(["meg", "eog", "ecg"], exclude=[])
    return raw, onsets


def side_files(files, subject):
    """The fine calibration and the crosstalk of the recording site, as mne wants them."""
    import os
    import tempfile

    paths = []
    for kind, ext in (("calibration", "dat"), ("crosstalk", "fif")):
        handle, path = tempfile.mkstemp(suffix="_ct_sparse.fif" if ext == "fif" else ".dat")
        os.write(handle, fetch(files[f"{subject}/meg/{subject}_acq-{kind}_meg.{ext}"]))
        os.close(handle)
        paths.append(path)
    return paths


def to_magnetometers(info):
    """The matrix behind epochs.as_type('mag', mode='accurate') (M4), from an identity recording."""
    n = len(info["ch_names"])
    evoked = mne.EvokedArray(np.eye(n), mne.create_info(n, SFREQ) if info is None else info, tmin=0)
    virtual = evoked.as_type("mag", mode="accurate")
    return virtual.data, virtual.info


def cut(data, onsets, window):
    """Epochs (epochs, channels, samples) and which of the onsets fit inside the recording."""
    a, b = window
    ok = (onsets + a >= 0) & (onsets + b < data.shape[1])
    index = onsets[ok][:, None] + np.arange(a, b + 1)[None]
    return data[:, index].transpose(1, 0, 2), ok


QUANTILES = np.r_[np.linspace(0.02, 0.98, 97), 0.985, 0.99, 0.995, 1.0]


def rejection(clean, data, remove, window, base, step, package=False):
    """Which epochs pass autoreject's global peak-to-peak thresholds, one per channel type (M3).

    The threshold minimises the score of autoreject.get_rejection_threshold: over five consecutive
    folds, the root mean square difference between the mean of the training epochs under the
    threshold and the median of the test epochs. autoreject searches it with at most 16 trials of a
    Bayesian optimiser; here it is computed at 101 quantiles of the epochs' peak-to-peak
    amplitudes, on all epochs, with the means and medians compared at every fourth sample (standard). Sensors are read a few at a time to save memory.

    With `package` the thresholds of the autoreject package itself, whose search is run on every
    fourth sample (its own `decim`), are applied to the same amplitudes as a check, and returned too.
    """
    from sklearn.model_selection import KFold

    grad = np.array([n[-1] in "23" for n in clean["info"]["ch_names"]])
    # what the ICA takes out has at most three components: sensors x components, components x time
    u, sv, vt = np.linalg.svd(np.eye(len(remove)) - remove)
    k = 3
    left, sources = (u[:, :k] * sv[:k]).astype("f4"), {r: vt[:k].astype("f4") @ d for r, d in data.items()}
    good, limit, checked, theirs = None, {}, None, {}
    for kind, sensors in (("mag", np.where(~grad)[0]), ("grad", np.where(grad)[0])):
        blocks = [sensors[k : k + 6] for k in range(0, len(sensors), 6)]

        def read(block, every=1):
            parts = []
            for r, d in data.items():
                onsets = clean["onsets"][r][::step]
                ok = (onsets + window[0] >= 0) & (onsets + window[1] < d.shape[1])
                at = onsets[ok][:, None] + np.arange(window[0], window[1] + 1)
                e = d[block] - left[block] @ sources[r]
                mean = e[:, at[:, :base]].mean(2, keepdims=True)
                parts.append((e[:, at[:, ::every]] - mean).transpose(1, 0, 2))
            return np.concatenate(parts)

        size = np.max([np.ptp(read(b), axis=2).max(1) for b in blocks], 0)
        if package:
            theirs[kind] = package_threshold(np.concatenate([read(b, 4) for b in blocks], 1), kind)
            checked = size <= theirs[kind] if checked is None else checked & (size <= theirs[kind])
        tries = np.quantile(size, QUANTILES, method="lower")
        folds = list(KFold(5).split(size))
        order = [train[np.argsort(size[train])] for train, _ in folds]
        until = [np.searchsorted(size[o], tries, side="right") for o in order]
        sse, count = np.zeros((5, len(tries))), 0
        for b in blocks:
            e = read(b, 4)
            count += e.shape[1] * e.shape[2]
            wide = e.astype(float)
            for f, (_, test) in enumerate(folds):
                # the test epochs of one sensor and sample side by side in memory, for speed
                median, total, last = np.median(np.ascontiguousarray(e[test].transpose(1, 2, 0)), 2), 0.0, 0
                for k, n in enumerate(until[f]):
                    if n > last:
                        total = total + wide[order[f][last:n]].sum(0)
                        last = n
                    sse[f, k] += ((total / max(n, 1) - median) ** 2).sum() if n else np.inf
        limit[kind] = float(tries[np.sqrt(sse / count).mean(0).argmin()])
        good = size <= limit[kind] if good is None else good & (size <= limit[kind])
    return good, limit, checked, theirs


def package_threshold(epochs, kind):
    """The threshold of autoreject.get_rejection_threshold for the epochs of one channel type."""
    from autoreject import get_rejection_threshold

    info = mne.create_info(epochs.shape[1], SFREQ / 4, kind)
    return float(get_rejection_threshold(mne.EpochsArray(epochs, info), ch_types=kind, verbose=False)[kind])


def clean_subject(files, subject, ica_seeds):
    """A participant's recordings after signal space separation, and what removes the heart and the
    eyes (M1): one array of the 306 sensors per run, and one matrix per random start of the ICA."""
    labels = {r: add_regressors(l) for r, l in label_runs(files, subject).items()}
    runs = list(labels)
    cal, ct = side_files(files, subject)
    data, infos, onsets, log = {}, {}, {}, {"runs": len(runs)}
    for r in runs:
        raw, onsets[r] = load_run(files, subject, r)
        data[r], infos[r] = raw.get_data().astype("f4"), raw.info
        del raw
    log["header_highpass"] = [round(float(infos[r]["highpass"]), 3) for r in runs]
    log["bads"] = {r: [c for c in infos[r]["bads"] if c.startswith("MEG")] for r in runs}
    # signal space separation, every run brought to the average head position
    heads = [infos[r]["dev_head_t"] for r in runs]
    where = average_head(heads)
    log["head_shift_mm"] = float(
        max(np.linalg.norm(h["trans"][:3, 3] - where["trans"][:3, 3]) for h in heads) * 1000
    )
    for r in runs:
        raw = mne.io.RawArray(data[r].astype(float), infos[r])
        raw = mne.preprocessing.maxwell_filter(
            raw, calibration=cal, cross_talk=ct, destination=where, coord_frame="head"
        )
        data[r], infos[r] = raw.get_data().astype("f4"), raw.info
        del raw
    # independent components of the last four runs, from five random starts
    names = infos[runs[0]]["ch_names"]
    joined = mne.concatenate_raws([mne.io.RawArray(data[r].astype(float), infos[r]) for r in runs[-4:]])
    joined.filter(1.0, None)  # standard, for the fit only
    meg = [i for i, n in enumerate(names) if n.startswith("MEG")]
    # taking components out is linear, so each start is kept as one matrix on the 306 sensors
    probe = mne.io.RawArray(np.c_[np.zeros(len(names)), np.eye(len(names))], infos[runs[0]])
    piece = joined.get_data(picks=meg)[:, ::50]
    clean, taken = [], []
    log["ica"] = []
    for s in ica_seeds:
        ica, found = fit_ica(joined, s)
        v = ica.apply(probe.copy()).get_data()[meg]
        clean.append((v[:, 1:] - v[:, :1])[:, meg].astype("f4"))
        taken.append((piece - clean[-1] @ piece).ravel())
        log["ica"].append(found)
    log["ica_seed_corr"] = [float(np.corrcoef(taken[0], t)[0, 1]) for t in taken]
    del joined, piece, taken
    data = {r: d[meg] for r, d in data.items()}
    return {"data": data, "clean": clean, "info": mne.pick_info(infos[runs[0]], meg), "onsets": onsets, "labels": labels, "log": log}


def epoch_subject(clean, start=0, highpass=None, package=False):
    """Epochs on sounds and on whole sequences, on 102 virtual magnetometers (M2 to M4).

    Returns the epochs on sounds (`item`, epochs x sensors x samples), those on whole sequences
    (`full`), their labels, and which pass autoreject. With `package` those that pass the autoreject
    package's thresholds are returned too, under `package`.
    """
    matrix, info = to_magnetometers(clean["info"])
    remove = clean["clean"][start]
    matrix = (matrix @ remove).astype("f4")
    data = clean["data"]
    if highpass:
        data = {r: mne.filter.filter_data(d.astype(float), SFREQ, highpass, None).astype("f4") for r, d in data.items()}
    out, log, offset, labels = {"info": info}, {}, 0, []
    for r, d in data.items():
        lab = clean["labels"][r].copy()
        lab["time"] = clean["onsets"][r] + offset
        offset += d.shape[1]
        labels.append(lab)
    for name, window, base, step in (("item", ITEM, 13, 1), ("full", FULL, 51, 16)):
        good, limit, checked, theirs = rejection(clean, data, remove, window, base, step, package)
        epochs, labs = [], []
        for lab, (r, d) in zip(labels, data.items()):
            e, ok = cut(matrix @ d, clean["onsets"][r][::step], window)
            epochs.append(e - e[:, :, :base].mean(2, keepdims=True))  # M2; Methods, Epoching parameters
            labs.append(lab[::step][ok])
        out[name] = np.concatenate(epochs)
        out[name + "_lab"] = pd.concat(labs, ignore_index=True)
        out[name + "_good"] = good
        log[name] = {"n": len(good), "dropped": float(1 - good.mean()), **limit}
        if package:
            out.setdefault("package", {})[name + "_good"] = checked
            log[name] |= {"dropped_package": float(1 - checked.mean()), "package": theirs}
    out["log"] = log
    return out


def fit_ica(joined, random_state):
    """Independent components, with those of the heart and the eyes marked for removal.

    Methods, Data cleaning: the components that correlate most with the ECG and the EOG, at most one
    and two. The authors also looked at them; here mne's automatic detection decides (M1, OPEN).
    Components for 99.9% of the variance is a standard choice after signal space separation.
    """
    ica = mne.preprocessing.ICA(n_components=0.999, random_state=random_state, max_iter="auto")
    ica.fit(joined, picks="meg", decim=5)
    ecg, score = ica.find_bads_ecg(joined, method="correlation")
    ecg = sorted(ecg, key=lambda i: -abs(score[i]))[:1]
    eog, scores = ica.find_bads_eog(joined)
    best = np.abs(np.atleast_2d(scores)).max(0)
    eog = [i for i in sorted(eog, key=lambda i: -best[i]) if i not in ecg][:2]
    ica.exclude = [int(i) for i in ecg + eog]
    maps = ica.get_components()[mne.pick_types(ica.info, meg="mag")]
    rows = [("heart", abs(score[i]), maps[:, i]) for i in ecg] + [("eyes", best[i], maps[:, i]) for i in eog]
    removed = [{"what": w, "r": float(q), "map": m.astype("f4")} for w, q, m in rows]
    return ica, {"removed": removed, "components": int(ica.n_components_), "ecg": len(ecg), "eog": len(eog),
                 "ecg_r": float(np.abs(score).max()), "eog_r": float(best.max())}


# ---------------------------------------------------------------- measures


def fold_betas(x, y, strata):
    """Least squares in four unshuffled folds stratified by sequence and position, averaged (M6)."""
    from sklearn.model_selection import StratifiedKFold

    # the average over the folds is linear in the data, so it is one matrix, applied once
    weights = np.zeros((x.shape[1], len(y)))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")  # a class with fewer than four members
        for train, _ in StratifiedKFold(4).split(np.zeros(len(y)), strata):
            weights[:, train] += np.linalg.pinv(x[train]) / 4
    flat, out = y.reshape(len(y), -1), 0
    for a in range(0, len(y), 500):  # a few epochs at a time, to save memory
        out = out + weights[:, a : a + 500] @ flat[a : a + 500].astype(float)
    return out.reshape(x.shape[1], *y.shape[1:])


TYPES = ["habituation", "standard", "deviant"]


def pick_type(lab, kind):
    """Which sounds are of a trial type, before positions are chosen (code)."""
    if kind == "habituation":
        return lab.hab.to_numpy()
    test = (~lab.hab & lab.known).to_numpy()
    if kind == "standard":
        return test & (lab.devpos == 0).to_numpy()
    return test & (lab.dev == 1).to_numpy()


def matched(lab):
    """Standards of trials without a deviant at the sequence's four deviant positions."""
    at = np.array([p in DEVPOS[s] for p, s in zip(lab.pos, lab.seq)])
    return pick_type(lab, "standard") & at


def balance(lab, standards):
    """As many standards as deviants at each position of each sequence (M8).

    The standards kept are those nearest in time, by mne's equalize_event_counts, as in the code.
    """
    keep = []
    dev = pick_type(lab, "deviant")
    info = mne.create_info(1, SFREQ)
    for s in range(7):
        for p in DEVPOS[s]:
            at = np.where(((lab.seq == s) & (lab.pos == p)).to_numpy() & (dev | standards))[0]
            if not (dev[at].any() and standards[at].any()):
                continue  # a sequence whose labels are lost
            events = np.c_[lab.time.to_numpy()[at], np.zeros(len(at), int), dev[at].astype(int)]
            e = mne.EpochsArray(np.zeros((len(at), 1, 1)), info, events, event_id={"s": 0, "d": 1})
            e.metadata = pd.DataFrame({"i": at})
            e.equalize_event_counts(["s", "d"])
            keep.append(e.metadata.i.to_numpy())
    return np.sort(np.concatenate(keep))


def smooth(x):
    """Means over a sliding window of 100 ms (M8)."""
    out = np.empty((*x.shape[:-1], x.shape[-1] - SW + 1), "f4")
    for k in range(len(x)):
        c = np.cumsum(np.pad(x[k].astype(float), ((0, 0), (1, 0))), -1)
        out[k] = (c[:, SW:] - c[:, :-SW]) / SW
    return out


def assign_folds(lab, rng):
    """Two folds: for each sequence one run, picked at random, and the other (M8).

    A sequence with one usable run has its trials split in half. Returns the fold in which each
    trial (run, trial) is left out.
    """
    out = {}
    use = lab[lab.known & ~lab.hab]
    for s in range(7):
        rows = use[use.seq == s]
        runs = sorted(rows.run.unique())
        full = [r for r in runs if (rows[rows.run == r].dev == 1).sum() > 4]
        if not full:
            continue
        if len(full) == 2:
            first = full[rng.integers(2)]
            for r in full:
                for t in range(1, 47):
                    out[(r, t)] = 1 if r == first else 0
        else:
            trials = rows[rows.run == full[0]].trial.unique()
            half = rng.permutation(trials)
            for k, t in enumerate(half):
                out[(full[0], int(t))] = int(k >= len(half) // 2)
    return out


def train(x, y):
    """A linear support vector machine per time point, C = 1, on z-scored sensors (M8).

    Returns weights and offsets in the units of the data, so that projections are x @ w + b.
    """
    w, b = np.zeros((x.shape[2], x.shape[1])), np.zeros(x.shape[2])
    for t in range(x.shape[2]):
        v = x[:, :, t].astype(float)
        m, s = v.mean(0), v.std(0)
        svm = SVC(C=1.0, kernel="linear").fit((v - m) / s, y)
        w[t] = svm.coef_[0] / s
        b[t] = svm.intercept_[0] - w[t] @ m
    return w.astype("f4"), b.astype("f4")


def decode(sub, rng, standards="trial", gat=True):
    """The deviance decoder of one participant for one draw of the folds, and all its projections."""
    lab, good = sub["item_lab"], sub["item_good"]
    dev = pick_type(lab, "deviant")
    if standards == "trial":
        std = matched(lab)
    else:  # the code's choice: any sound of the test phase that is not itself the deviant
        std = (~lab.hab & lab.known & (lab.dev == 0)).to_numpy()
    keep = balance(lab[good].reset_index(drop=True), std[good])
    keep = np.where(good)[0][keep]
    folds = assign_folds(lab, rng)
    left = np.array([folds.get((r, t), -1) for r, t in zip(lab.run.iloc[keep], lab.trial.iloc[keep])])
    keep, left = keep[left >= 0], left[left >= 0]
    x, y, seq = smooth(sub["item"][keep]), dev[keep].astype(int), lab.seq.to_numpy()[keep]
    nt = x.shape[2]
    hab = np.where(good & lab.hab.to_numpy())[0]
    hseq = lab.seq.to_numpy()[hab]
    hx = sub.setdefault("hab_smooth", smooth(sub["item"][hab]))
    out = {"proj": np.zeros((7, nt)), "acc": np.zeros((7, nt)), "hab": np.zeros((7, nt)), "n": len(keep)}
    if gat:
        out["gat"] = np.zeros((7, nt, nt), "f4")
    filters = []
    for f in (0, 1):
        w, b = train(x[left != f], y[left != f])
        a, z = np.searchsorted(STIMES, TRAIN_WINDOW, side="right") - 1  # code, time_as_index
        filters.append((w[a:z].mean(0), b[a:z].mean()))
        for s in range(7):
            at = (left == f) & (seq == s)
            if not at.any():
                out["proj"][s] = out["acc"][s] = np.nan
                if gat:
                    out["gat"][s] = np.nan
            v, u = x[at], y[at]
            h = hx[hseq == s].mean(0)
            out["hab"][s] += (np.einsum("tc,ct->t", w, h) + b) / 2
            if not at.any():
                continue
            score = np.einsum("rc,ect->ret", w, v, optimize=True) + b[:, None, None]
            diag = np.einsum("tet->et", score)
            out["proj"][s] += (diag[u == 1].mean(0) - diag[u == 0].mean(0)) / 2
            right = (score > 0) == (u[None, :, None] == 1)
            if gat:
                out["gat"][s] += right.mean(1) / 2
            out["acc"][s] += np.einsum("tet->t", right.astype("f4")) / len(u) / 2
    # Figure 8A: the averaged filters on whole sequences
    fl = sub["full_lab"]
    fs = sub.setdefault("full_smooth", smooth(sub["full"]))
    values = np.stack([np.einsum("c,ect->et", w, fs) + b for w, b in filters])
    out["full"] = np.full((2, 7, 6, fs.shape[2]), np.nan, "f4")  # cleaned or not; habituation, standard, 4 deviants
    out["full_n"] = np.zeros((2, 7, 6), int)
    where = np.array([folds.get((r, t), -1) for r, t in zip(fl.run, fl.trial)])
    test = values[np.maximum(where, 0), np.arange(len(fl))]
    for c in (0, 1):
        ok = sub["full_good"] if c else np.ones(len(fl), bool)
        for s in range(7):
            mine = ok & (fl.seq == s).to_numpy()
            groups = [mine & fl.hab.to_numpy()] + [
                mine & (where >= 0) & (fl.devpos == p).to_numpy() & (fl.known & ~fl.hab).to_numpy() for p in [0] + DEVPOS[s]
            ]
            for g, rows in enumerate(groups):
                out["full_n"][c, s, g] = rows.sum()
                if rows.any():
                    out["full"][c, s, g] = (values[:, rows].mean((0, 1)) if g == 0 else test[rows].mean(0))
    return out


MODEL6 = ["cplx", "sur", "sur_next", "alt", "alt_next"]


def regressions(sub, lab_keep=None):
    """The complexity and transition regressions of one participant (M6; fig6s2 and fig6s3)."""
    lab, good = sub["item_lab"], sub["item_good"] & sub["item_lab"].known.to_numpy()
    if lab_keep is not None:
        good = good & lab_keep
    cplx = COMPLEXITY[lab.seq.to_numpy()]
    z = lambda v, on: (v - v[on].mean()) / v[on].std()
    full = good & lab[["sur", "sur_next", "alt", "alt_next"]].notna().all(axis=1).to_numpy()
    columns = {c: lab[c].to_numpy(float) for c in MODEL6[1:]} | {"cplx": cplx}
    one = np.ones(len(lab))
    x1 = np.c_[one, z(cplx, good)]
    x6 = np.c_[one, np.column_stack([z(columns[c], full) for c in MODEL6])]
    strata = (lab.seq * 100 + lab.pos).to_numpy()
    out = {}
    for kind in TYPES:
        at = pick_type(lab, kind) & (lab.pos > 1).to_numpy()
        a = np.where(at & good)[0]
        out[kind, "alone"] = fold_betas(x1[a], sub["item"][a], strata[a])[1]
        out[kind, "n"] = len(a)
        if lab_keep is not None:
            continue
        a = np.where(at & full)[0]
        y = sub["item"][a]
        out[kind, "six"] = fold_betas(x6[a], y, strata[a])[1:]
        others = np.delete(x6[a], 1, axis=1)
        first = fold_betas(others, y, strata[a])
        rest = y - (others @ first.reshape(len(first), -1)).reshape(y.shape).astype("f4")
        c = cplx[a]
        out[kind, "residual"] = fold_betas(((c - c.mean()) / c.std())[:, None], rest, strata[a])[0]
        out[kind, "n6"] = len(a)
    return out


def evokeds(sub, lab_keep=None):
    """Mean response per sequence for each trial type, and deviants minus matched standards."""
    lab, good = sub["item_lab"], sub["item_good"].copy()
    if lab_keep is not None:
        good &= lab_keep
    out = {}
    seq = lab.seq.to_numpy()
    empty = np.full(sub["item"].shape[1:], np.nan, "f4")
    mean = lambda mask: np.stack(
        [sub["item"][m].mean(0) if (m := mask & (seq == s)).any() else empty for s in range(7)]
    )
    for kind in TYPES:
        out[kind] = mean(good & pick_type(lab, kind))
        if lab_keep is not None:
            return out
    dev, std = pick_type(lab, "deviant") & good, matched(lab) & good
    out["contrast_all"] = out["deviant"] - mean(std)
    keep = np.zeros(len(lab), bool)
    keep[np.where(good)[0][balance(lab[good].reset_index(drop=True), matched(lab)[good])]] = True
    out["contrast_equal"] = mean(dev & keep) - mean(std & keep)
    # each deviant minus the mean of the standards of its sequence and position, by epoch
    pos = lab.pos.to_numpy()
    a = np.where(dev)[0]
    y = sub["item"][a].copy()
    for s in range(7):
        for p in DEVPOS[s]:
            if not (std & (seq == s) & (pos == p)).any():
                continue
            y[(seq[a] == s) & (pos[a] == p)] -= sub["item"][std & (seq == s) & (pos == p)].mean(0)
    c = COMPLEXITY[seq[a]]
    x = np.c_[np.ones(len(a)), (c - c.mean()) / c.std()]
    out["contrast_epochs"] = fold_betas(x, y, seq[a] * 100 + pos[a])[1]
    at = ~np.isnan(out["contrast_all"][:, 0, 0])
    v = (COMPLEXITY[at] - COMPLEXITY[at].mean()) / COMPLEXITY[at].std()
    out["contrast_evoked"] = np.tensordot(v / at.sum(), out["contrast_all"][at], 1)
    return out


HIGHPASS = 0.1  # Hz (Methods, MEG recordings); see the notebook, "Readings"


def reduce_subject(args):
    """All of one participant's measures; what the notebook runs in parallel."""
    subject, files, seeds = args
    import resource

    from threadpoolctl import threadpool_limits

    t0 = time.time()
    with threadpool_limits(1):
        clean = clean_subject(files, subject, [seed("fig6a-gfp-habituation", k) for k in seeds])
        out = {"subject": subject, "log": clean["log"], "seeds": []}
        number = SUBJECTS.index(subject)
        rng = lambda k: np.random.default_rng([seed("fig7a-decoding-by-sequence", k), number])
        # each seed has its own start of the ICA and its own folds of the decoder
        for i, k in enumerate(seeds):
            sub = epoch_subject(clean, i, package=i == 0)
            res = {"log": sub["log"], "evoked": evokeds(sub), "beta": regressions(sub), "decode": decode(sub, rng(k))}
            out["seeds"].append(res)
            if i == 0:
                lab, good = sub["item_lab"], sub["item_good"]
                out["info"] = sub["info"]
                # the same without the runs whose habituation labels were restored
                whole = (lab.groupby("run").in_table.transform("sum") >= 500).to_numpy()
                res["evoked_whole"] = evokeds(sub, whole)
                res["beta_whole"] = regressions(sub, whole)["habituation", "alone"]
                res["decode_code"] = decode(sub, rng(k), standards="code", gat=False)
                rows = [(t, s, pick_type(lab, t) & (lab.seq == s).to_numpy()) for t in TYPES for s in range(7)]
                res["counts"] = pd.DataFrame(
                    [(t, s, int(m.sum()), int((m & good).sum())) for t, s, m in rows],
                    columns=["type", "seq", "n", "kept"],
                )
                # checks on the same epochs: the autoreject package's thresholds, and no epoch rejected
                every = {k: np.ones(len(sub[k]), bool) for k in ("item_good", "full_good")}
                for name, passed in (("package", sub["package"]), ("all", every)):
                    v = {k: q for k, q in sub.items() if k != "hab_smooth"} | passed
                    out[name] = {"evoked": evokeds(v), "beta": regressions(v), "decode": decode(v, rng(k))}
                    del v
            del sub
        # the second reading: a high-pass filter at the 0.1 Hz of the Methods, under the first seed
        sub = epoch_subject(clean, 0, highpass=HIGHPASS)
        out["high"] = {"log": sub["log"], "evoked": evokeds(sub), "beta": regressions(sub), "decode": decode(sub, rng(seeds[0]))}
        del sub
        out["log"] |= {"total_s": time.time() - t0,
                       "peak_gb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6}
    return out


# ---------------------------------------------------------------- group statistics


def gfp(evoked):
    """Global field power: root mean square over the magnetometers (M5)."""
    return np.sqrt((evoked**2).mean(1))


def corr_complexity(x):
    """Pearson correlation of each time course with complexity over the sequences a participant has."""
    ok = ~np.isnan(x).any(axis=tuple(range(1, x.ndim)))
    c = COMPLEXITY[ok] - COMPLEXITY[ok].mean()
    v = x[ok] - x[ok].mean(0)
    return np.tensordot(c, v, 1) / np.sqrt((c**2).sum() * (v**2).sum(0))


def clusters_1d(x, times, window, rng_seed, tail=0, n=4096):
    """Temporal cluster permutation test over participants against 0: [(start, end, p, sign)].

    mne's permutation_cluster_1samp_test with its defaults, 4096 permutations, as in the code. The
    cluster-forming threshold is mne's own for t at p < 0.05. The window is open at its start and
    closed at its end, as in the code.
    """
    at = (times > window[0]) & (times <= window[1])
    x = x[~np.isnan(x).any(1)][:, at]
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        t, clusters, p, _ = mne.stats.permutation_cluster_1samp_test(
            x, n_permutations=n, tail=tail, seed=rng_seed % 2**32, out_type="mask", n_jobs=1
        )
    ts = times[at]
    out = []
    for c, q in zip(clusters, p):
        k = np.arange(len(ts))[c[0]] if isinstance(c, tuple) else np.where(c)[0]
        out.append((float(ts[k[0]]), float(ts[k[-1]]), float(q), int(np.sign(t[k].sum()))))
    return sorted(out, key=lambda c: c[2])


def clusters_st(x, info, window, rng_seed, n=5000, level=0.05):
    """Spatiotemporal cluster test on participants x sensors x samples (M7), two-tailed.

    Returns the t map and, for each cluster with p < `level`, a dict with its edges, p, sign, sensors.
    """
    at = (TIMES >= window[0]) & (TIMES <= window[1])
    adjacency = mne.channels.find_ch_adjacency(info, "mag")[0]
    data = x[:, :, at].transpose(0, 2, 1).astype(float)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        t, clusters, p, _ = mne.stats.permutation_cluster_1samp_test(
            data, n_permutations=n, tail=0, adjacency=adjacency, seed=rng_seed % 2**32,
            out_type="indices", n_jobs=1
        )
    ts, found = TIMES[at], []
    for (time_i, space_i), q in zip(clusters, p):
        if q < level:
            found.append({"start": float(ts[time_i.min()]), "end": float(ts[time_i.max()]), "p": float(q),
                          "sign": int(np.sign(t[time_i, space_i].sum())), "sensors": np.unique(space_i),
                          "n_time": len(np.unique(time_i)), "size": len(time_i),
                          "map": t[np.unique(time_i)].mean(0)})
    return t, sorted(found, key=lambda c: c["p"])


def clusters_gat(x, rng_seed, n=4096):
    """Temporal-temporal cluster test of accuracy above 0.5 on 0 to 600 ms, one-tailed (code)."""
    at = (STIMES > 0) & (STIMES <= 600)
    data = x[~np.isnan(x).any((1, 2))][:, at][:, :, at].astype(float) - 0.5
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        _, clusters, p, _ = mne.stats.permutation_cluster_1samp_test(
            data, n_permutations=n, tail=1, seed=rng_seed % 2**32, out_type="mask", n_jobs=1
        )
    mask = np.zeros(data.shape[1:], bool)
    for c, q in zip(clusters, p):
        if q < 0.05:
            mask |= c
    return STIMES[at], mask, float(np.min(p)) if len(p) else 1.0


def overlaps(c, window):
    return c[0] <= window[1] and c[1] >= window[0]
