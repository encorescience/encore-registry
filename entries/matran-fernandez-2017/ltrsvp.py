"""Loading and measures for PhysioNet ltrsvp 1.0.0 (Matran-Fernandez and Poli 2017).

Every file is streamed from https://physionet.org/files/ltrsvp/1.0.0/<path> into memory and its
SHA-256 checked against the version's SHA256SUMS.txt. The EDF+ files are parsed here directly
(the format is simple: a 256-byte header, 256 bytes per signal, then data records of 16-bit
integers; the "EDF Annotations" signal holds time-stamped annotation lists), so that no file is
written to disk.

Where each parameter comes from:
- Epoch window 200 to 400 ms after onset, 14 samples at 64 Hz, baseline the mean of the 200 ms
  before onset (claims file header, "Methods fixed by the paper"; paper, Materials and methods,
  Feature selection and classification, paragraph 1). The files are already band-passed 0.15 to
  28 Hz (EDF header and project page), so taking every 32nd sample of the 2048 Hz signal from
  200 ms on is the paper's downsampling to 64 Hz without further filtering (a standard choice
  that cannot change a result beyond the sample grid).
- Features PO7-PO8, P7-P8, PO3-PO4, O1-O2, concatenated (same passage, paragraph 2).
- Lateral: centroid x at least 1.2 degrees from the centre, 640 px spanning 11.5 degrees
  (claims file, lateral-target-counts); 11.8 degrees as a variant.
- Participant numbering: the dataset's ids sorted (02, 03, 04, 06, 08 to 14) are assumed to be
  the paper's participants 1 to 11 (claims file, table2-participant-auc). The missing files
  (06 at 6 Hz, 14 at 10 Hz) match the paper's missing cells (participant 4 at 6 Hz,
  participant 11 at 10 Hz, Table 2).
"""
from __future__ import annotations

import hashlib
import itertools
import re
from functools import lru_cache

import fsspec
import numpy as np
import requests

BASE = "https://physionet.org/files/ltrsvp/1.0.0/"
FS = 2048
RATES = (5, 6, 10)
CHANNELS = ["PO8", "PO7", "P8", "P7", "O1", "O2", "PO3", "PO4"]
PAIRS = [("PO7", "PO8"), ("P7", "P8"), ("PO3", "PO4"), ("O1", "O2")]
WIN_S = 0.2 + np.arange(14) / 64.0          # 200 ms on, 14 samples at 64 Hz
BASE_S = (-0.2, 0.0)
PX_PER_DEG = {11.5: 640 / 11.5, 11.8: 640 / 11.8}


@lru_cache(maxsize=1)
def sha256sums() -> dict[str, str]:
    """The published SHA-256 of every file of version 1.0.0, by path."""
    text = requests.get(BASE + "SHA256SUMS.txt", timeout=60).text
    return {p: h for h, p in (line.split() for line in text.splitlines() if line.strip())}


def file_list() -> list[str]:
    return sorted(p for p in sha256sums() if p.endswith(".edf"))


def parse_name(path: str) -> tuple[int, str, str]:
    """(rate in Hz, participant id as in the file name, part a or b)."""
    m = re.search(r"rsvp_(\d+)Hz_(\d+)([ab])\.edf$", path)
    return int(m.group(1)), m.group(2), m.group(3)


def read_bytes(path: str, tries: int = 4) -> tuple[bytes, str]:
    """The file's bytes and SHA-256. A transient HTTP error (PhysioNet answered 502 once in a run)
    is retried up to four times; a file that still fails, or whose checksum differs, is an error."""
    import time
    for k in range(tries):
        try:
            with fsspec.open(BASE + path, "rb", block_size=2**20) as f:
                data = f.read()
            break
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(10 * (k + 1))
    digest = hashlib.sha256(data).hexdigest()
    if digest != sha256sums()[path]:
        raise ValueError(f"{path}: SHA-256 {digest} differs from SHA256SUMS.txt")
    return data, digest


def parse_edf(data: bytes) -> dict:
    """Header fields, the EEG in microvolts (channels by samples, float32), and the annotations."""
    h = data[:256].decode("latin1")
    n_sig = int(h[252:256])
    n_rec = int(h[236:244])
    rec_dur = float(h[244:252])
    sh = data[256:256 * (n_sig + 1)].decode("latin1")

    def field(offset, width):
        return [sh[offset + i * width: offset + (i + 1) * width].strip() for i in range(n_sig)]
    widths = [16, 80, 8, 8, 8, 8, 8, 80, 8]
    offs = np.concatenate([[0], np.cumsum([w * n_sig for w in widths])])
    labels, _, units, pmin, pmax, dmin, dmax, prefilt, spr = (field(o, w) for o, w in zip(offs, widths))
    spr = [int(s) for s in spr]
    rec_len = sum(spr)
    body = np.frombuffer(data[256 * (n_sig + 1):], dtype="<i2")
    n_full = body.size // rec_len
    trailing = body.size - n_full * rec_len
    body = body[: n_full * rec_len].reshape(n_full, rec_len)
    starts = np.concatenate([[0], np.cumsum(spr)])
    eeg, names = [], []
    for i, lab in enumerate(labels):
        if lab.startswith("EEG "):
            d = body[:, starts[i]:starts[i + 1]].ravel().astype(np.float32)
            gain = (float(pmax[i]) - float(pmin[i])) / (float(dmax[i]) - float(dmin[i]))
            eeg.append((d - float(dmin[i])) * gain + float(pmin[i]))
            names.append(lab[4:])
    ann_i = labels.index("EDF Annotations")
    # Each data record's annotation bytes hold time-stamped annotation lists (TALs), each
    # "+onset[\x15duration]\x14text\x14[text\x14...]\x00"; the record's first TAL is its time stamp,
    # with no text. Every text of a TAL is an annotation at its onset.
    ann_records = [body[k, starts[ann_i]:starts[ann_i + 1]].tobytes() for k in range(n_full)]
    events, tals_per_record, texts_per_record = [], [], []
    for rec in ann_records:
        tals = [t for t in rec.decode("latin1").split("\x00") if t]
        tals_per_record.append(len(tals))
        n_text = 0
        for tal in tals:
            parts = tal.split("\x14")
            for text in parts[1:]:
                if text:
                    events.append((float(parts[0].split("\x15")[0]), text))
                    n_text += 1
        texts_per_record.append(n_text)
    status = None
    if "Status Channel" in labels:
        i = labels.index("Status Channel")
        status = body[:, starts[i]:starts[i + 1]].ravel()
    return dict(labels=labels, units=units, prefilter=prefilt, samples_per_record=spr,
                n_records=n_rec, n_records_read=n_full, trailing_values=trailing,
                record_duration=rec_dur, start=h[168:184], patient=h[8:88].strip(),
                reserved=h[192:236].strip(), names=names, eeg=np.vstack(eeg), events=events,
                status=status, pmin=pmin, pmax=pmax, ann_records=ann_records,
                tals_per_record=np.array(tals_per_record), texts_per_record=np.array(texts_per_record))


def image_table(events: list) -> list[dict]:
    """One row per image annotation (T=0 or T=1), with its burst and position in the burst."""
    rows, burst, pos = [], -1, 0
    for t, text in events:
        if text.startswith("RSVP_burstSize"):
            burst = int(re.search(r"block=(\d+)", text).group(1))
            pos = 0
            continue
        m = re.match(r"T=(\d),x=(-?\d+)", text)
        if m:
            rows.append(dict(onset=t, target=int(m.group(1)), x=int(m.group(2)), burst=burst, pos=pos))
            pos += 1
    return rows


def lateral_side(x, deg_width=11.5):
    """-1 for left, +1 for right, 0 for central, from the centroid x in pixels (0 to 640)."""
    cut = 1.2 * PX_PER_DEG[deg_width]
    x = np.asarray(x, float)
    return np.where(x <= 320 - cut, -1, np.where(x >= 320 + cut, 1, 0))


def epochs(eeg: np.ndarray, names: list[str], onsets: np.ndarray) -> np.ndarray:
    """Baselined epochs, (n, channels, 14), at 200 ms + k / 64 s after each onset, in microvolts."""
    on = np.round(np.asarray(onsets) * FS).astype(int)
    win = on[:, None] + np.round(WIN_S * FS).astype(int)[None, :]
    b0, b1 = int(BASE_S[0] * FS), int(BASE_S[1] * FS)
    ok = (on + b0 >= 0) & (win[:, -1] < eeg.shape[1])
    out = np.full((len(on), eeg.shape[0], len(WIN_S)), np.nan, np.float32)
    cs = np.concatenate([np.zeros((eeg.shape[0], 1)), np.cumsum(eeg, axis=1, dtype=np.float64)], axis=1)
    for k in np.flatnonzero(ok):
        base = (cs[:, on[k]] - cs[:, on[k] + b0]) / (-b0)
        out[k] = eeg[:, win[k]] - base[:, None]
    return out


def epochs_at(eeg: np.ndarray, onsets: np.ndarray, times_s: np.ndarray) -> np.ndarray:
    """Baselined values at arbitrary times after each onset, (n, channels, len(times))."""
    on = np.round(np.asarray(onsets) * FS).astype(int)
    idx = on[:, None] + np.round(np.asarray(times_s) * FS).astype(int)[None, :]
    b0 = int(BASE_S[0] * FS)
    cs = np.concatenate([np.zeros((eeg.shape[0], 1)), np.cumsum(eeg, axis=1, dtype=np.float64)], axis=1)
    base = (cs[:, on] - cs[:, on + b0]) / (-b0)
    return eeg[:, idx].transpose(1, 0, 2) - base.T[:, :, None]


def shift_scan(eeg: np.ndarray, names: list[str], onsets: np.ndarray, side: np.ndarray, shifts_s: np.ndarray,
               times_s: np.ndarray, left="PO7", right="PO8") -> np.ndarray:
    """Contralateral minus ipsilateral at PO7/PO8, baselined, averaged over times_s after each onset
    moved by each shift: (shifts, epochs). Onsets too near either end of the recording give NaN."""
    ix = {n: i for i, n in enumerate(names)}
    d = (eeg[ix[left]] - eeg[ix[right]]).astype(np.float64)
    cs = np.concatenate([[0.0], np.cumsum(d)])
    b0 = int(BASE_S[0] * FS)
    t = np.round(np.asarray(times_s) * FS).astype(int)
    sign = np.where(np.asarray(side) > 0, 1.0, -1.0)
    out = np.full((len(shifts_s), len(onsets)), np.nan)
    for i, s in enumerate(shifts_s):
        on = np.round((np.asarray(onsets) + s) * FS).astype(int)
        ok = (on + b0 >= 0) & (on + t.max() < len(d))
        o = on[ok]
        base = (cs[o] - cs[o + b0]) / (-b0)
        out[i, ok] = sign[ok] * (d[o[:, None] + t[None, :]].mean(axis=1) - base)
    return out


def features(ep: np.ndarray, names: list[str]) -> np.ndarray:
    """The 56 features: PO7-PO8, P7-P8, PO3-PO4, O1-O2, 14 samples each, concatenated."""
    ix = {n: i for i, n in enumerate(names)}
    return np.concatenate([ep[:, ix[a]] - ep[:, ix[b]] for a, b in PAIRS], axis=1)


def contra_minus_ipsi(ep: np.ndarray, names: list[str], side: np.ndarray, left="PO7", right="PO8"):
    """Contralateral minus ipsilateral at a pair: for a right target PO7 - PO8, for a left one PO8 - PO7."""
    ix = {n: i for i, n in enumerate(names)}
    d = ep[:, ix[left]] - ep[:, ix[right]]
    return d * np.where(np.asarray(side) > 0, 1.0, -1.0)[:, None]


ERP_S = np.arange(-13, 39) / 64.0          # -203 to 594 ms at 64 Hz, for the ERP plots


def participant_numbers() -> dict[str, int]:
    """Dataset id -> paper participant number (sorted ids, assumed; see the module docstring)."""
    ids = sorted({parse_name(p)[1] for p in file_list()})
    return {pid: i + 1 for i, pid in enumerate(ids)}


def load_file(path: str):
    """One file: header summary, the image table, and the target epochs (features and ERP traces)."""
    data, digest = read_bytes(path)
    e = parse_edf(data)
    del data
    rows = image_table(e["events"])
    rate, pid, part = parse_name(path)
    tg = [r for r in rows if r["target"] == 1]
    on = np.array([r["onset"] for r in tg])
    ep = epochs(e["eeg"], e["names"], on)
    erp = epochs_at(e["eeg"], on, ERP_S)
    summary = dict(path=path, sha256=digest, rate=rate, pid=pid, part=part,
                   n_records=e["n_records"], n_annotations=len(e["events"]),
                   n_bursts_annotated=sum(t.startswith("RSVP_burstSize") for _, t in e["events"]),
                   n_images=len(rows), n_targets=len(tg), duration_s=e["eeg"].shape[1] / FS,
                   last_annotation_s=e["events"][-1][0], start=e["start"], channels=",".join(e["names"]),
                   units=",".join(sorted(set(e["units"][:8]))), prefilter=e["prefilter"][0],
                   eeg_min=float(e["eeg"].min()), eeg_max=float(e["eeg"].max()),
                   eeg_sd_median=float(np.median(e["eeg"].std(axis=1))),
                   status_values=len(np.unique(e["status"])) if e["status"] is not None else 0,
                   first_burst_text=e["events"][0][1],
                   ann_bytes_per_record=2 * e["samples_per_record"][e["labels"].index("EDF Annotations")],
                   ann_bytes_used_max=max(len(r.rstrip(b"\x00")) for r in e["ann_records"]),
                   tals_per_record=f"{e['tals_per_record'].min()}-{e['tals_per_record'].max()}",
                   annotations_per_record=f"{e['texts_per_record'].min()}-{e['texts_per_record'].max()}",
                   first_record=repr(e["ann_records"][0].rstrip(b"\x00")),
                   last_record=repr(e["ann_records"][-1].rstrip(b"\x00")))
    return summary, rows, tg, ep, erp, e["names"]


def load_all(paths=None):
    """Every file of the version: a table of files, a table of all images, and one row per target
    with its epoch arrays. Trials are identified across participants and rates by (part, burst,
    position in burst), since every file of a part shows the same burst sequence (checked in the
    notebook)."""
    import pandas as pd
    nums = participant_numbers()
    files, images, targets, feats, erps = [], [], [], [], []
    names0 = None
    for path in (paths or file_list()):
        s, rows, tg, ep, erp, names = load_file(path)
        names0 = names0 or names
        assert names == names0
        files.append(s)
        for r in rows:
            images.append(dict(r, rate=s["rate"], pid=s["pid"], part=s["part"]))
        prev = {}
        for r in rows:
            if r["target"]:
                prev_pos = prev.get(r["burst"])
                targets.append(dict(r, rate=s["rate"], pid=s["pid"], participant=nums[s["pid"]],
                                    part=s["part"], trial=f"{s['part']}{r['burst']:02d}-{r['pos']:03d}",
                                    prev_dist=(r["pos"] - prev_pos) if prev_pos is not None else -1))
                prev[r["burst"]] = r["pos"]
        feats.append(ep)
        erps.append(erp)
    files, images, targets = pd.DataFrame(files), pd.DataFrame(images), pd.DataFrame(targets)
    targets["side"] = lateral_side(targets["x"])
    targets["side_118"] = lateral_side(targets["x"], 11.8)
    ep = np.concatenate(feats)
    erp = np.concatenate(erps)
    targets["complete"] = ~np.isnan(ep).any(axis=(1, 2))
    targets["row"] = np.arange(len(targets))
    return files, images, targets, ep, erp, names0


# ---------------------------------------------------------------------------------------------
# Classification (paper, Materials and methods, Individual classification and Collaborative
# classification). C grid: a standard log grid, 1e-3 to 1e3 (claims file, table2-participant-auc).
# Features are not scaled: the paper does not mention scaling (standard choice, stated as such).

C_GRID = np.logspace(-3, 3, 7)
N_SPLITS = 10
TEST_FRACTION = 0.25


def outer_splits(trials, seed: int, n_splits: int = N_SPLITS):
    """Ten random 75/25 splits of the trial identities of one rate (claims file header, "The trial
    split for groups"; the split is drawn over the trials, so that every participant and group
    shares it: a trial is in the test set for all members or for none)."""
    rng = np.random.default_rng(seed)
    trials = np.array(sorted(set(trials)))
    out = []
    for _ in range(n_splits):
        perm = rng.permutation(len(trials))
        n_test = int(round(TEST_FRACTION * len(trials)))
        out.append(set(trials[perm[:n_test]]))
    return out


def fold_auc(y, s):
    """Area under the ROC curve (the Mann-Whitney form, ties counted half); NaN with one class."""
    from scipy.stats import rankdata
    y = np.asarray(y).astype(bool)
    n1 = y.sum()
    n0 = len(y) - n1
    if n1 == 0 or n0 == 0:
        return np.nan
    r = rankdata(s)
    return float((r[y].sum() - n1 * (n1 + 1) / 2) / (n1 * n0))


def lda_scores(F_train, y_train, F_test):
    """Two-class LDA (pooled within-class covariance, pseudo-inverse): the discriminant projection of
    the test rows. The AUC depends only on this direction, as for scikit-learn's LDA."""
    y_train = np.asarray(y_train).astype(bool)
    m1, m0 = F_train[y_train].mean(0), F_train[~y_train].mean(0)
    R = np.vstack([F_train[y_train] - m1, F_train[~y_train] - m0])
    S = R.T @ R / max(len(R) - 2, 1)
    w = np.linalg.pinv(S) @ (m1 - m0)
    return F_test @ w


def svm_path(X, y, grid=C_GRID):
    """Linear SVMs over the C grid. When no dual coefficient of a fit reaches its bound C, the fit is
    the hard-margin solution and is also the solution for every larger C, so it is reused (an exact
    shortcut that saves time and changes no result)."""
    from sklearn.svm import SVC
    models, last = [], None
    for C in grid:
        if last is None or np.abs(last.dual_coef_).max() >= last.C * (1 - 1e-6):
            last = SVC(kernel="linear", C=C).fit(X, y)
        models.append(last)
    return models


def svm_inner(X, y, seed: int):
    """Inner 10-fold stratified cross-validation over C. Returns the chosen C, the fold AUCs at that
    C, and the out-of-fold decision values at that C."""
    from sklearn.model_selection import StratifiedKFold
    import warnings
    # Ten folds (paper); fewer when the smaller class has fewer than ten training trials (which
    # happens at 10 Hz with the annotated trials only), so that every fold holds both classes.
    k = int(min(10, np.bincount(y, minlength=2).min()))
    skf = StratifiedKFold(n_splits=k, shuffle=True, random_state=seed % (2**32 - 1))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", UserWarning)
        folds = list(skf.split(X, y))
    aucs = np.full((len(C_GRID), len(folds)), np.nan)
    oof = np.zeros((len(C_GRID), len(y)))
    for fi, (tr, te) in enumerate(folds):
        for ci, m in enumerate(svm_path(X[tr], y[tr])):
            oof[ci, te] = m.decision_function(X[te])
            aucs[ci, fi] = fold_auc(y[te], oof[ci, te])
    best = int(np.nanargmax(np.nanmean(aucs, axis=1)))
    return C_GRID[best], aucs[best], oof[best]


def svm_fit(X, y, C):
    from sklearn.svm import SVC
    return SVC(kernel="linear", C=C).fit(X, y)


def single_user(tg, X, splits, seed: int):
    """For one participant and rate (lateral targets only): per outer split, the chosen C, the inner
    fold AUCs, the outer test AUC, and the decision values of the split's model on every trial
    (in-sample on training trials) and out-of-fold on training trials."""
    y = (tg["side"].to_numpy() > 0).astype(int)
    trials = tg["trial"].to_numpy()
    res = []
    for k, test in enumerate(splits):
        te = np.array([t in test for t in trials])
        tr = ~te
        C, inner, oof_tr = svm_inner(X[tr], y[tr], seed + k)
        m = svm_fit(X[tr], y[tr], C)
        dec = m.decision_function(X)
        oof = np.full(len(y), np.nan)
        oof[tr] = oof_tr
        res.append(dict(split=k, C=C, inner=inner, test_auc=fold_auc(y[te], dec[te]), n_train=int(tr.sum()),
                        n_test=int(te.sum()), dec=pd_series(dec, trials), oof=pd_series(oof, trials)))
    return res


def _single_task(tg, X, idx, splits, seed):
    return single_user(tg.loc[idx], X[idx], splits, seed)


def single_users_all(tg, X, seed: int, n_jobs: int = 4):
    """Single-user SVMs at every rate, in parallel: {rate: (splits, {participant: results})}."""
    from joblib import Parallel, delayed
    jobs, keys, splits = [], [], {}
    for rate in RATES:
        lat = tg[(tg["rate"] == rate) & (tg["side"] != 0)]
        splits[rate] = outer_splits(lat["trial"], seed)
        for p in sorted(lat["participant"].unique()):
            keys.append((rate, p))
            jobs.append(delayed(_single_task)(tg, X, lat.index[lat["participant"] == p].to_numpy(), splits[rate], seed))
    out = Parallel(n_jobs=n_jobs)(jobs)
    res = {rate: (splits[rate], {}) for rate in RATES}
    for (rate, p), r in zip(keys, out):
        res[rate][1][p] = r
    return res


def _sc_task(groups, A, X, seed):
    return [[None if r is None else r.get("SC") for r in group_eval(list(g), A, X, seed)] for g in groups]


def sc_all(groups, A, X, seed: int, n_jobs: int = 4, chunk: int = 20):
    """SC-cBCI test AUCs, (groups, splits), in parallel over chunks of groups."""
    from joblib import Parallel, delayed
    chunks = [groups[i:i + chunk] for i in range(0, len(groups), chunk)]
    out = Parallel(n_jobs=n_jobs)(delayed(_sc_task)(c, A, X, seed) for c in chunks)
    return np.array([[np.nan if v is None else v for v in row] for c in out for row in c], float)


def _nn_task(tg, X, idx, splits, seed):
    return nn_participant(tg.loc[idx], X[idx], splits, seed)


def nn_all(tg, X, seed: int, scheme: str = "outer", n_jobs: int = 4):
    """Localisation networks for every participant and rate: {rate: (splits, {participant: results})}.
    scheme "outer": ten random 75/25 splits of the targets; "kfold": a 10-fold partition."""
    from joblib import Parallel, delayed
    jobs, keys, splits = [], [], {}
    for rate in RATES:
        sub = tg[tg["rate"] == rate]
        splits[rate] = outer_splits(sub["trial"], seed) if scheme == "outer" else kfold_splits(sub["trial"], seed)
        for p in sorted(sub["participant"].unique()):
            keys.append((rate, p))
            jobs.append(delayed(_nn_task)(tg, X, sub.index[sub["participant"] == p].to_numpy(), splits[rate], seed))
    out = Parallel(n_jobs=n_jobs)(jobs)
    res = {rate: (splits[rate], {}) for rate in RATES}
    for (rate, p), r in zip(keys, out):
        res[rate][1][p] = r
    return res


def pd_series(v, index):
    import pandas as pd
    return pd.Series(v, index=index)


def inner_auc_mean(res_p):
    """Mean and SD of the inner test-fold AUCs over all outer splits (Table 2's per-participant values)."""
    a = np.concatenate([r["inner"] for r in res_p])
    return float(np.nanmean(a)), float(np.nanstd(a)), int(np.isnan(a).sum())


def rate_arrays(tg, singles, splits, rate):
    """Decision values of every participant's split models on a common trial axis (NaN where a
    participant has no annotation for the trial): dec and oof are (splits, participants, trials)."""
    lat = tg[(tg["rate"] == rate) & (tg["side"] != 0)]
    trials = np.array(sorted(set(lat["trial"])))
    side = lat.drop_duplicates("trial").set_index("trial")["side"].reindex(trials).to_numpy()
    parts = sorted(singles)
    dec = np.full((len(splits), len(parts), len(trials)), np.nan)
    oof = np.full_like(dec, np.nan)
    for j, p in enumerate(parts):
        for k, r in enumerate(singles[p]):
            dec[k, j] = r["dec"].reindex(trials).to_numpy()
            oof[k, j] = r["oof"].reindex(trials).to_numpy()
    test = np.array([[t in s for t in trials] for s in splits])
    rows = {p: lat[lat["participant"] == p].set_index("trial")["row"].reindex(trials).to_numpy() for p in parts}
    return dict(trials=trials, y=(side > 0).astype(int), parts=parts, dec=dec, oof=oof, test=test, rows=rows)


def group_eval(group, A, X=None, seed=0):
    """The cBCIs for one group (participant numbers) on each outer split. Trials are the lateral
    targets annotated for every member; the test set is those among the split's test trials.
    MC-cBCI averages the members' decision values; LDA-cBCI is an LDA on them, fitted on the
    training trials with (a) the split models' in-sample values or (b) the inner loop's out-of-fold
    values (claims file header). SC-cBCI (when X is given) averages the members' feature vectors and
    trains one SVM with the inner C search."""
    gi = [A["parts"].index(p) for p in group]
    have = ~np.isnan(A["dec"][0][gi]).any(axis=0)
    y = A["y"][have]
    out = []
    for k in range(A["test"].shape[0]):
        te = A["test"][k][have]
        tr = ~te
        if not (0 < y[te].sum() < te.sum()) or not (0 < y[tr].sum() < tr.sum()):
            out.append(None)
            continue
        dec = A["dec"][k][gi][:, have]
        oof = A["oof"][k][gi][:, have]
        member = np.array([fold_auc(y[te], d[te]) for d in dec])
        row = dict(split=k, n_trials=int(have.sum()), n_test=int(te.sum()), member=member,
                   MC=fold_auc(y[te], dec[:, te].mean(0)),
                   LDA=fold_auc(y[te], lda_scores(dec[:, tr].T, y[tr], dec[:, te].T)),
                   LDA_oof=fold_auc(y[te], lda_scores(oof[:, tr].T, y[tr], dec[:, te].T)),
                   y_te=y[te], s_mc=dec[:, te].mean(0), s_lda=lda_scores(dec[:, tr].T, y[tr], dec[:, te].T),
                   s_mem=dec[:, te])
        if X is not None:
            Xg = np.mean([X[A["rows"][p][have].astype(int)] for p in group], axis=0)
            C, _, _ = svm_inner(Xg[tr], y[tr], seed + k)
            row["SC"] = fold_auc(y[te], svm_fit(Xg[tr], y[tr], C).decision_function(Xg[te]))
        out.append(row)
    return out


# ---------------------------------------------------------------------------------------------
# Localisation (paper, Materials and methods, Collaborative target localisation): one network per
# participant on the 56 features, trained on lateral targets, hidden layer of 5, 10 or 20 units,
# tanh or logistic, chosen on the training set, linear output. The inner selection uses a 3-fold
# cross-validation and the networks are fitted with scikit-learn's lbfgs solver; the paper gives
# neither (standard choices; the claims file says the outcome rests on them).

NN_CONFIGS = [(h, a) for h in (5, 10, 20) for a in ("tanh", "logistic")]


def nn_fit(X, x, seed: int):
    """Choose hidden size and activation by 3-fold cross-validation (mean squared error) on the
    training set, then refit on all of it. Features are standardised on the training set."""
    from sklearn.model_selection import KFold
    from sklearn.neural_network import MLPRegressor
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    import warnings
    from sklearn.exceptions import ConvergenceWarning

    def make(h, a):
        return make_pipeline(StandardScaler(), MLPRegressor(hidden_layer_sizes=(h,), activation=a, solver="lbfgs",
                                                            alpha=1e-4, max_iter=200, random_state=seed % (2**32 - 1)))
    kf = KFold(n_splits=3, shuffle=True, random_state=seed % (2**32 - 1))
    errs = []
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ConvergenceWarning)
        for h, a in NN_CONFIGS:
            e = 0.0
            for tr, te in kf.split(X):
                m = make(h, a).fit(X[tr], x[tr])
                e += np.mean((m.predict(X[te]) - x[te]) ** 2)
            errs.append(e)
        best = int(np.argmin(errs))
        h, a = NN_CONFIGS[best]
        oof = np.zeros(len(x))
        for tr, te in kf.split(X):
            oof[te] = make(h, a).fit(X[tr], x[tr]).predict(X[te])
        return make(h, a).fit(X, x), (h, a), oof


def nn_participant(tg_p, X_p, splits, seed: int):
    """Reading (a): per outer split, a network trained on the lateral training targets, its
    predictions on every target (lateral and central) of the participant."""
    trials = tg_p["trial"].to_numpy()
    lat = tg_p["side"].to_numpy() != 0
    x = tg_p["x"].to_numpy().astype(float)
    res = []
    for k, test in enumerate(splits):
        te = np.array([t in test for t in trials])
        tr = ~te & lat
        m, cfg, oof_tr = nn_fit(X_p[tr], x[tr], seed + k)
        oof = np.full(len(x), np.nan)
        oof[tr] = oof_tr
        res.append(dict(split=k, cfg=cfg, pred=pd_series(m.predict(X_p), trials), oof=pd_series(oof, trials)))
    return res


def kfold_splits(trials, seed: int, k: int = 10):
    """Reading (b) of the localisation scheme: a k-fold partition of the trial identities (k = 10,
    a standard choice), as a list of test sets."""
    rng = np.random.default_rng(seed)
    trials = np.array(sorted(set(trials)))
    perm = rng.permutation(len(trials))
    return [set(trials[perm[i::k]]) for i in range(k)]


def nn_arrays(tg, nn_res, splits, rate):
    """Network predictions on a common trial axis: pred and oof are (splits, participants, trials)."""
    sub = tg[tg["rate"] == rate]
    trials = np.array(sorted(set(sub["trial"])))
    info = sub.drop_duplicates("trial").set_index("trial").reindex(trials)
    parts = sorted(nn_res)
    pred = np.full((len(splits), len(parts), len(trials)), np.nan)
    oof = np.full_like(pred, np.nan)
    for j, p in enumerate(parts):
        for k, r in enumerate(nn_res[p]):
            pred[k, j] = r["pred"].reindex(trials).to_numpy()
            oof[k, j] = r["oof"].reindex(trials).to_numpy()
    test = np.array([[t in s_ for t in trials] for s_ in splits])
    return dict(trials=trials, x=info["x"].to_numpy().astype(float), lat=info["side"].to_numpy() != 0,
                parts=parts, pred=pred, oof=oof, test=test)


def corr_slope(real, pred):
    """Pearson correlation and the slope of predicted on real x (Discussion, beta = rho s_out / s_in)."""
    real, pred = np.asarray(real, float), np.asarray(pred, float)
    if len(real) < 3 or np.std(pred) == 0:
        return np.nan, np.nan
    r = np.corrcoef(real, pred)[0, 1]
    return float(r), float(r * np.std(pred) / np.std(real))


def single_localisation(N, j, which="lateral"):
    """Participant j's test predictions pooled over the splits; which = lateral or all targets."""
    real, pred = [], []
    for k in range(N["test"].shape[0]):
        m = N["test"][k] & ~np.isnan(N["pred"][k, j])
        if which == "lateral":
            m &= N["lat"]
        real.append(N["x"][m])
        pred.append(N["pred"][k, j][m])
    return corr_slope(np.concatenate(real), np.concatenate(pred))


def group_localisation(group_idx, N, fit_on="insample", which="lateral"):
    """The cNN-BCI: a linear regression (the paper's "LDA regressor") of x on the members'
    predictions, fitted on the lateral training targets annotated for all members (with the split
    models' in-sample predictions, or the inner out-of-fold ones), applied to the test targets."""
    have = ~np.isnan(N["pred"][0][group_idx]).any(axis=0)
    real, pred = [], []
    for k in range(N["test"].shape[0]):
        te = N["test"][k] & have
        tr = ~N["test"][k] & have & N["lat"]
        F = (N["pred"] if fit_on == "insample" else N["oof"])[k][group_idx][:, tr].T
        A = np.column_stack([F, np.ones(len(F))])
        coef = np.linalg.lstsq(A, N["x"][tr], rcond=None)[0]
        m = te & N["lat"] if which == "lateral" else te
        P = np.column_stack([N["pred"][k][group_idx][:, m].T, np.ones(m.sum())]) @ coef
        real.append(N["x"][m])
        pred.append(P)
    return corr_slope(np.concatenate(real), np.concatenate(pred))


def all_groups(parts, sizes=None):
    sizes = sizes or range(2, len(parts) + 1)
    return [g for r in sizes for g in itertools.combinations(parts, r)]


def _zscore(v):
    return (v - v.mean()) / v.std() if v.std() > 0 else v - v.mean()


def _mc_task(groups, A):
    rows, pooled = [], []
    for g in groups:
        res = [r for r in group_eval(list(g), A) if r is not None]
        for r in res:
            rows.append(dict(group=g, size=len(g), split=r["split"], n_test=r["n_test"], MC=r["MC"], LDA=r["LDA"],
                             LDA_oof=r["LDA_oof"], member=r["member"], mem_mean=float(np.nanmean(r["member"])),
                             mem_max=float(np.nanmax(r["member"])), mem_sd=float(np.nanstd(r["member"]))))
        if res:
            # Variant: the test outputs of the ten splits pooled (each split's scores standardised
            # first), so that each AUC rests on all test trials of the group, not on one split's.
            y = np.concatenate([r["y_te"] for r in res])
            mem = np.array([fold_auc(y, np.concatenate([_zscore(r["s_mem"][i]) for r in res])) for i in range(len(g))])
            pooled.append(dict(group=g, size=len(g), split=-1, n_test=len(y),
                               MC=fold_auc(y, np.concatenate([_zscore(r["s_mc"]) for r in res])),
                               LDA=fold_auc(y, np.concatenate([_zscore(r["s_lda"]) for r in res])),
                               mem_mean=float(mem.mean()), mem_max=float(mem.max()), mem_sd=float(mem.std())))
    return rows, pooled


def group_table(A, inner_means: dict, groups, n_jobs: int = 4, chunk: int = 50):
    """MC-cBCI and LDA-cBCI AUCs and the members' AUCs on the group's test trials, one row per group
    and split, with the group's dissimilarity index (max minus min of the members' inner-loop mean
    AUCs, the selection rule of the paper's Group-member selection section)."""
    import pandas as pd
    from joblib import Parallel, delayed
    chunks = [groups[i:i + chunk] for i in range(0, len(groups), chunk)]
    out = Parallel(n_jobs=n_jobs)(delayed(_mc_task)(c, A) for c in chunks)
    dfs = []
    for part in (0, 1):
        df = pd.DataFrame([r for c in out for r in c[part]])
        im = df["group"].map(lambda g: np.array([inner_means[p] for p in g]))
        df["dissim"] = im.map(lambda v: v.max() - v.min())
        df["inner_mean"] = im.map(np.mean)
        df["inner_sd"] = im.map(np.std)
        if part == 0:
            # The test AUC of the member whose inner-loop mean AUC is highest: a best member chosen
            # without the test trials (a variant for Figs 6 and 7).
            df["mem_inner_best"] = [m[int(np.argmax(v))] for m, v in zip(df["member"], im)]
        dfs.append(df)
    return dfs[0], dfs[1]
