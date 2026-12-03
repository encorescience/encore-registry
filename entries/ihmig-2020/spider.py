"""Loading, features and classifiers for Ihmig et al. (2020) on PhysioNet ecg-spider-clip 1.0.0.

Where each parameter comes from is given at its definition:
  [claims]  the claims file claims/ihmig-2020.yaml (which cites the paper),
  [paper]   a passage of the paper, paper/10.1371-journal.pone.0231517.txt (author, step 1.6),
  [assumed] an assumption, with the reason,
  [standard] a standard choice for a detail that cannot change a result.

Files are streamed from https://physionet.org/files/ecg-spider-clip/1.0.0/ and each file read
whole is checked against the SHA-256 the project publishes in SHA256SUMS.txt.
"""
import hashlib
import io
from concurrent.futures import ThreadPoolExecutor

import fsspec
import neurokit2 as nk
import numpy as np
import pandas as pd
from scipy.signal import butter, filtfilt, find_peaks

BASE = "https://physionet.org/files/ecg-spider-clip/1.0.0/"
FS = 100  # Hz, [paper] "sampling frequency set to 100 Hz per channel"; checked against the timestamps
CLIPS = [f"CLIP-{i}" for i in range(1, 17)]


def read_bytes(path):
    with fsspec.open(BASE + path, block_size=2**20) as f:
        return f.read()


_SUMS = None


def sha256sums():
    """The project's own SHA256SUMS.txt, as {path: sha256}."""
    global _SUMS
    if _SUMS is None:
        text = read_bytes("SHA256SUMS.txt").decode()
        _SUMS = {ln.split()[1]: ln.split()[0] for ln in text.splitlines() if ln.strip()}
    return _SUMS


def read_checked(path):
    data = read_bytes(path)
    digest = hashlib.sha256(data).hexdigest()
    if digest != sha256sums()[path]:
        raise ValueError(f"SHA-256 mismatch for {path}")
    return data, digest


def hhmmss_to_sec(s):
    s = str(s).split(".")[0].zfill(6)
    return int(s[:2]) * 3600 + int(s[2:4]) * 60 + int(s[4:6])


def load_groups():
    data, digest = read_checked("subject_groups.csv")
    g = pd.read_csv(io.BytesIO(data))
    rows = [(s, int(c.replace("Group", ""))) for c in g.columns for s in g[c].dropna()]
    return pd.DataFrame(rows, columns=["subject", "group"]), digest


def load_triggers(subject):
    data, digest = read_checked(f"{subject}/Triggers.txt")
    t = pd.read_csv(io.BytesIO(data), sep="\t", header=None, names=["id", "start", "end"], dtype=str)
    t["start_s"] = t["start"].map(hhmmss_to_sec)
    t["end_s"] = t["end"].map(hhmmss_to_sec)
    return t, digest


def load_signal(subject, kind):
    """One Bitalino file: values, the integer second of day of each sample, and the raw stamps.

    The timestamp column is hhmmss.<milliseconds>, with the milliseconds not zero-padded
    (".21" is 21 ms), so only the integer second is used here; the clip and rest triggers are
    given to the second as well.
    """
    data, digest = read_checked(f"{subject}/Bitalino{kind}.txt")
    df = pd.read_csv(io.BytesIO(data), sep="\t", header=None, names=["v", "ts", "label"],
                     dtype={"ts": str})
    sec = df["ts"].str.slice(0, 2).astype(int) * 3600 + df["ts"].str.slice(2, 4).astype(int) * 60 \
        + df["ts"].str.slice(4, 6).astype(int)
    return {"v": df["v"].to_numpy(float), "sec": sec.to_numpy(np.int64),
            "ts": df["ts"].to_numpy(str), "label": df["label"].unique().tolist(), "sha256": digest}


# ---------------------------------------------------------------- signal processing

def lowpass(x, fc, order=2):
    b, a = butter(order, fc / (FS / 2), "low")
    return filtfilt(b, a, x)


def highpass(x, fc, order=2):
    b, a = butter(order, fc / (FS / 2), "high")
    return filtfilt(b, a, x)


def bandpass(x, lo, hi, order=2):
    if hi >= FS / 2:
        return highpass(x, lo, order)
    b, a = butter(order, [lo / (FS / 2), hi / (FS / 2)], "band")
    return filtfilt(b, a, x)


def process_subject(subject):
    """Read one subject's files and reduce them to what the features need.

    ECG: R peaks by the Pan-Tompkins detector ([paper] Biosignal processing, "the MATLAB function
      of the Pan-Tompkins QRS detection algorithm [39], implemented by Sedghamiz [40]"), here as
      implemented in NeuroKit2 (method "pantompkins1985"), since Sedghamiz's MATLAB code is not
      Python. No further cleaning of the beats [paper: none described].
    EDA: second order Butterworth low-pass at 1.5 Hz [paper]; phasic signal by a high-pass at
      0.05 Hz [paper], order 2 [claims, standard choice]; zero-phase filtering (filtfilt)
      [standard].
    RSP: band-pass, both readings of the claims file: 0.1 to 0.4 Hz ("rsp_a") and 0.1 to 24 Hz
      ("rsp_b"), order 2 [standard]; breaths are the peaks scipy find_peaks finds with default
      settings, as MATLAB findpeaks with default settings [claims].
    """
    trig, trig_sha = load_triggers(subject)
    out = {"subject": subject, "triggers": trig, "sha256": {"Triggers.txt": trig_sha}}
    ecg = load_signal(subject, "ECG")
    gsr = load_signal(subject, "GSR")
    br = load_signal(subject, "BR")
    for k, s in (("ECG", ecg), ("GSR", gsr), ("BR", br)):
        out["sha256"][f"Bitalino{k}.txt"] = s["sha256"]
        out[f"n_{k}"] = len(s["v"])
        out[f"range_{k}"] = (float(np.min(s["v"])), float(np.max(s["v"])))
        out[f"label_{k}"] = s["label"]
    out["same_length"] = len(ecg["v"]) == len(gsr["v"]) == len(br["v"])
    for k, s in (("ECG", ecg), ("GSR", gsr), ("BR", br)):
        out["sec_" + k] = s["sec"]
    # ECG
    _, info = nk.ecg_peaks(ecg["v"], sampling_rate=FS, method="pantompkins1985")
    out["rpeaks"] = np.asarray(info["ECG_R_Peaks"], dtype=np.int64)
    # EDA
    eda = lowpass(gsr["v"], 1.5)
    out["eda"] = eda.astype(np.float32)
    out["phasic"] = highpass(eda, 0.05).astype(np.float32)
    # RSP
    for name, (lo, hi) in (("rsp_a", (0.1, 0.4)), ("rsp_b", (0.1, 24.0))):
        r = bandpass(br["v"], lo, hi)
        out[name + "_peaks"] = find_peaks(r)[0].astype(np.int64)
    # stamp diagnostics: the fraction field read as a decimal goes backwards; read as milliseconds
    frac = pd.Series(ecg["ts"]).str.split(".").str[1].fillna("0")
    ms = frac.astype(int).to_numpy()
    out["frac_len_counts"] = frac.str.len().value_counts().to_dict()
    t_ms = ecg["sec"] + ms / 1000.0
    t_dec = ecg["sec"] + ("0." + frac).astype(float).to_numpy()
    out["backwards_ms"] = int((np.diff(t_ms) < 0).sum())
    out["backwards_dec"] = int((np.diff(t_dec) < 0).sum())
    return out


def process_all(subjects, workers=4):
    with ThreadPoolExecutor(workers) as ex:
        return dict(zip(subjects, ex.map(process_subject, subjects)))


# ---------------------------------------------------------------- windows and labels

def sample_range(sec, a, b):
    """Indices of the samples whose second of day lies in [a, b)."""
    i0 = np.searchsorted(sec, a, "left") if np.all(np.diff(sec) >= 0) else None
    if i0 is None:
        idx = np.flatnonzero((sec >= a) & (sec < b))
        return (idx[0], idx[-1] + 1) if len(idx) else (0, 0)
    return i0, np.searchsorted(sec, b, "left")


def windows(rec, win):
    """Non-overlapping windows of `win` seconds aligned to clip onset [claims, Windows], and the
    rest windows. Returns a table: subject, segment (CLIP-k or REST), part (index in segment),
    start, end (seconds of day), i0_<signal>, i1_<signal> (sample indices in each file, whose
    lengths differ), complete (at least 90% of the window's samples present in every file
    [standard choice]).

    Rest: the 'BIOFEEDBACK-REST' trigger, the only rest phase in the files [assumed: see the
    notebook; the paper takes 'low' from the biofeedback-session rest a week earlier, which is
    not in the dataset]. Last 3 min [paper, HR and EDA approaches] are [end-180, end); the whole
    5 min are [start, start+300). The first 3 min, [start, start+180) ("rest3first"), are for a
    variant only (verifier, round 1).
    """
    rows = []
    trig = rec["triggers"]
    for _, t in trig.iterrows():
        if t["id"] in CLIPS:
            for k in range(60 // win):
                a = t["start_s"] + k * win
                rows.append((t["id"], "clip", k, a, a + win))
        elif t["id"] == "BIOFEEDBACK-REST":
            for k in range(300 // win):
                a = t["start_s"] + k * win
                rows.append(("REST", "rest5", k, a, a + win))
            for k in range(180 // win):
                a = t["end_s"] - 180 + k * win
                rows.append(("REST", "rest3", k, a, a + win))
            for k in range(180 // win):
                a = t["start_s"] + k * win
                rows.append(("REST", "rest3first", k, a, a + win))
    out = []
    for seg, kind, k, a, b in rows:
        row = [rec["subject"], seg, kind, k, a, b]
        ok = True
        for sig in ("ECG", "GSR", "BR"):
            i0, i1 = sample_range(rec["sec_" + sig], a, b)
            row += [i0, i1]
            ok &= (i1 - i0) >= 0.9 * FS * (b - a)
        out.append(row + [ok])
    return pd.DataFrame(out, columns=["subject", "segment", "kind", "part", "start", "end",
                                      "i0_ECG", "i1_ECG", "i0_GSR", "i1_GSR", "i0_BR", "i1_BR",
                                      "complete"])


def rest_bounds(rec, sig):
    t = rec["triggers"]
    r = t[t["id"] == "BIOFEEDBACK-REST"].iloc[0]
    return sample_range(rec["sec_" + sig], r["start_s"], r["end_s"])


# ---------------------------------------------------------------- features (Eqs 1 to 15)

def _norm_diffs(x, mode, base):
    """x-hat of Eqs 4 and 5: [claims] readings (a) z-scored within the window ("z"),
    (b) normalized as for Nmean ("nmean": minus the rest mean for HR and BR, min-max by the rest
    for EDA)."""
    if len(x) < 3:
        return np.nan, np.nan
    if mode == "z":
        sd = np.std(x, ddof=1)
        xh = (x - np.mean(x)) / sd if sd > 0 else np.zeros_like(x)
    else:
        xh = base(x)
    return np.mean(np.abs(np.diff(xh))), np.mean(np.abs(xh[2:] - xh[:-2]))


def rate_series(peaks, i0, i1, mode, fs=FS, max_iv=None):
    """Beat (or breath) rate in the window [claims, HR series]: (a) "beats", 60 over each interval
    whose closing beat lies in the window; (b) "resampled", that series linearly interpolated to
    100 Hz over the window's samples. Also returns the intervals (s) closing in the window.
    Intervals are sample counts over `fs` (100 Hz [paper]); `max_iv` drops longer intervals
    (used only by the cleaned-beats variant, `clean_beats`)."""
    nn = np.diff(peaks) / fs
    tclose = peaks[1:]
    if max_iv is not None:
        keep = nn <= max_iv
        nn, tclose = nn[keep], tclose[keep]
    sel = (tclose >= i0) & (tclose < i1)
    ivals = nn[sel]
    if mode == "beats":
        return 60.0 / ivals, ivals
    if len(nn) < 2:
        return np.array([]), ivals
    grid = np.arange(i0, i1)
    return np.interp(grid, tclose, 60.0 / nn), ivals


def clean_beats(rec, lo=40, hi=180):
    """A variant record for the beat-cleaning check (verifier, round 1): R peaks less than 60/hi s
    after the last kept peak are dropped, intervals over 60/lo s are left out, and intervals are
    converted with the ECG file's own rate (samples over the span of its timestamps) in place of
    100 Hz. [assumed, a check only: the paper describes no beat cleaning]"""
    out = dict(rec)
    keep, last = [], -np.inf
    for p in rec["rpeaks"]:
        if p - last >= FS * 60 / hi:
            keep.append(p)
            last = p
    out["rpeaks"] = np.asarray(keep, dtype=np.int64)
    sec = rec["sec_ECG"]
    out["ecg_fs"] = len(sec) / (sec[-1] - sec[0] + 1)
    out["ecg_max_iv"] = 60 / lo
    return out


def _hr(rec, i0, i1, mode):
    return rate_series(rec["rpeaks"], i0, i1, mode, rec.get("ecg_fs", FS), rec.get("ecg_max_iv"))


def or_events(phasic, threshold=0.03):
    """Skin conductance orienting responses [paper, Braithwaite et al.]: each positive lobe of the
    phasic signal (between zero crossings) whose peak exceeds 0.03 uS [claims: "0.03 Siemens"
    read as 0.03 microsiemens]; onset and offset are the zero crossings around the peak
    [claims, standard choice]. Returns peak index, magnitude (peak minus onset value), duration (s).
    """
    pos = phasic > 0
    edges = np.flatnonzero(np.diff(pos.astype(np.int8)))
    ups = edges[~pos[edges]] + 1  # first positive sample
    downs = edges[pos[edges]] + 1  # first non-positive sample
    ev = []
    for u in ups:
        d = downs[downs > u]
        if not len(d):
            break
        d = d[0]
        seg = phasic[u:d]
        p = u + int(np.argmax(seg))
        if phasic[p] > threshold:
            ev.append((p, float(phasic[p] - phasic[u - 1 if u > 0 else u]), (d - u) / FS))
    return np.array(ev, dtype=float).reshape(-1, 3)


FEATURES = (["HRNmean", "HRstd", "HRNFD", "HRNSD", "HRHRV", "HRavNN", "HRsdNN", "HRrMSSD", "HRNN50",
             "HRpNN50", "HRpNN20"]
            + ["BRNmean", "BRstd", "BRNFD", "BRNSD", "BRBRV", "BRavNN", "BRsdNN"]
            + ["EDANmean", "EDAstd", "EDANFD", "EDANSD", "EDAnOR", "EDAmmOR", "EDAmdOR"])
SIX = ["HRNmean", "HRstd", "EDANmean", "EDANFD", "EDAnOR", "EDAmmOR"]


def _var_feats(ivals, prefix):
    """Eqs 6 to 9 (and 7, 8 for breathing). Eq 6 is printed with 1/N over N-1 signed successive
    differences; it is computed as printed."""
    n = len(ivals)
    d = np.diff(ivals)
    return {
        prefix + "V": d.sum() / n if n else np.nan,
        prefix + "avNN": ivals.mean() if n else np.nan,
        prefix + "sdNN": ivals.std(ddof=1) if n > 1 else np.nan,
    }, d


def window_features(rec, win_table, hr_mode="beats", nfd_mode="z", nn_mode="succ", rsp="rsp_a"):
    """The 25 features of Table 2 for each window.

    hr_mode: "beats" or "resampled" [claims, HR series readings]; also used for breathing rate.
    nfd_mode: "z" or "nmean" [claims, x-hat readings].
    nn_mode: "succ" (successive differences over 50 or 20 ms, the words) or "printed" (intervals
      over 50 or 20 ms, Eq 10 to 12 as printed) [claims, NN50 readings].
    rsp: "rsp_a" (0.1 to 0.4 Hz) or "rsp_b" (0.1 to 24 Hz) [claims, RSP band-pass readings].
    Normalization baselines are the whole rest phase [paper, Eqs 1 and 2: "the signal during the
    resting phase"].
    """
    hr_rest, _ = _hr(rec, *rest_bounds(rec, "ECG"), hr_mode)
    br_rest, _ = rate_series(rec[rsp + "_peaks"], *rest_bounds(rec, "BR"), hr_mode)
    mu_hr, mu_br = np.mean(hr_rest), np.mean(br_rest)
    eda = rec["eda"].astype(float)
    r0, r1 = rest_bounds(rec, "GSR")
    e_min, e_max = eda[r0:r1].min(), eda[r0:r1].max()
    eda_norm = lambda x: (x - e_min) / (e_max - e_min)
    ors = or_events(rec["phasic"].astype(float))
    out = []
    for _, w in win_table.iterrows():
        f = {}
        hr, nn = _hr(rec, int(w.i0_ECG), int(w.i1_ECG), hr_mode)
        f["HRNmean"] = np.mean(hr) - mu_hr if len(hr) else np.nan
        f["HRstd"] = np.std(hr, ddof=1) if len(hr) > 1 else np.nan
        f["HRNFD"], f["HRNSD"] = _norm_diffs(hr, nfd_mode, lambda x: x - mu_hr)
        v, d = _var_feats(nn, "HR")
        f["HRHRV"], f["HRavNN"], f["HRsdNN"] = v["HRV"], v["HRavNN"], v["HRsdNN"]
        f["HRrMSSD"] = np.sqrt(np.sum(d ** 2) / len(d)) if len(d) else np.nan
        if nn_mode == "succ":
            f["HRNN50"] = float(np.sum(np.abs(d) > 0.05))
            f["HRpNN50"] = f["HRNN50"] / len(nn) if len(nn) else np.nan
            f["HRpNN20"] = float(np.sum(np.abs(d) > 0.02)) / len(nn) if len(nn) else np.nan
        else:
            f["HRNN50"] = float(np.sum(nn > 0.05))
            f["HRpNN50"] = f["HRNN50"] / len(nn) if len(nn) else np.nan
            f["HRpNN20"] = float(np.sum(nn > 0.02)) / len(nn) if len(nn) else np.nan
        br, bi = rate_series(rec[rsp + "_peaks"], int(w.i0_BR), int(w.i1_BR), hr_mode)
        f["BRNmean"] = np.mean(br) - mu_br if len(br) else np.nan
        f["BRstd"] = np.std(br, ddof=1) if len(br) > 1 else np.nan
        f["BRNFD"], f["BRNSD"] = _norm_diffs(br, nfd_mode, lambda x: x - mu_br)
        v, _ = _var_feats(bi, "BR")
        f["BRBRV"], f["BRavNN"], f["BRsdNN"] = v["BRV"], v["BRavNN"], v["BRsdNN"]
        i0, i1 = int(w.i0_GSR), int(w.i1_GSR)
        x = eda[i0:i1]
        f["EDANmean"] = np.mean(eda_norm(x))
        f["EDAstd"] = np.std(x, ddof=1)
        f["EDANFD"], f["EDANSD"] = _norm_diffs(x, nfd_mode, eda_norm)
        e = ors[(ors[:, 0] >= i0) & (ors[:, 0] < i1)] if len(ors) else ors
        f["EDAnOR"] = float(len(e))
        # no response in the window: magnitude and duration 0 [standard choice]
        f["EDAmmOR"] = e[:, 1].mean() if len(e) else 0.0
        f["EDAmdOR"] = e[:, 2].mean() if len(e) else 0.0
        out.append(f)
    return pd.concat([win_table.reset_index(drop=True), pd.DataFrame(out)[FEATURES]], axis=1)


# ---------------------------------------------------------------- labels

def clip_means(recs, signal="HR", hr_mode="beats"):
    """Normalized mean of HR (Eq 1) or EDA (Eq 2) over each whole 60 s clip, per subject.
    [paper, HR and EDA approaches: labels from "the average of the normalized signal"]"""
    rows = []
    for s, rec in recs.items():
        wt = windows(rec, 60)
        wt = wt[wt.kind == "clip"]
        if signal == "HR":
            mu = np.mean(_hr(rec, *rest_bounds(rec, "ECG"), hr_mode)[0])
        else:
            r0, r1 = rest_bounds(rec, "GSR")
            eda = rec["eda"].astype(float)
            lo, hi = eda[r0:r1].min(), eda[r0:r1].max()
        for _, w in wt.iterrows():
            if signal == "HR":
                v = np.mean(_hr(rec, int(w.i0_ECG), int(w.i1_ECG), hr_mode)[0]) - mu
            else:
                v = np.mean((rec["eda"][int(w.i0_GSR):int(w.i1_GSR)] - lo) / (hi - lo))
            rows.append((s, w.segment, v))
    return pd.DataFrame(rows, columns=["subject", "segment", "value"])


def labels_clip_based(means, medium="a"):
    """HR1/EDA1 [paper]: the 3 clips with the highest mean (over subjects) of the normalized clip
    mean are 'high'; 3 'medium' clips: [claims] reading (a) ranks 7 to 9 of 16, (b) ranks 8 to 10;
    'low' is the last 3 min of the rest. Returns {segment: label} for clips."""
    order = means.groupby("segment")["value"].mean().sort_values(ascending=False).index.tolist()
    med = order[6:9] if medium == "a" else order[7:10]
    lab = {c: "high" for c in order[:3]}
    lab.update({c: "medium" for c in med})
    return lab, order


def labels_subject_based(means):
    """HR2/EDA2 [paper]: per subject the 8 clips with the highest normalized mean are 'high', the
    other 8 'medium'; 'low' is the whole 5-min rest. Returns {(subject, segment): label}.
    A clip with no samples in a file has no mean (NaN); it sorts last and is labelled 'medium',
    and as none of its windows is complete it gives no observation (the notebook lists them)."""
    lab = {}
    for s, g in means.groupby("subject"):
        g = g.sort_values("value", ascending=False)
        for i, seg in enumerate(g["segment"]):
            lab[(s, seg)] = "high" if i < 8 else "medium"
    return lab


def build_set(feats, approach, levels, clip_lab=None, subj_lab=None, low=None):
    """Observations for one approach (HR1/EDA1 clip-based or HR2/EDA2 subject-based) and number of
    levels. Two levels leave 'medium' out [claims, Labels]. Only complete windows are kept.
    'low' is the last 3 min of the rest for the clip-based approach and the whole rest for the
    subject-based one [paper]; `low` names another rest segment ("rest3", "rest3first", "rest5")
    for a variant."""
    f = feats[feats.complete].copy()
    low = low or ("rest3" if approach == "clip" else "rest5")
    if approach == "clip":
        lab = np.where(f.segment == "REST", "", f.segment.map(clip_lab).fillna("").to_numpy())
    else:
        lab = np.array(["" if seg == "REST" else subj_lab.get((s, seg), "")
                        for s, seg in zip(f.subject, f.segment)])
    lab = np.where(f.kind == low, "low", lab)
    f["label"] = lab
    keep = {"high", "low"} if levels == 2 else {"high", "medium", "low"}
    return f[f.label.isin(keep)].reset_index(drop=True)


# ---------------------------------------------------------------- classifiers and validation

def bagged_trees(reading, seed):
    """[paper] Bagged Trees, 30 learners, maximum number of splits = observations - 1 (grown
    fully), Gini. [claims] readings: (a) all features candidates at each split (bagging),
    (b) the square root of the number of features, (c) one feature drawn at each split."""
    from sklearn.ensemble import RandomForestClassifier
    mf = {"a": None, "b": "sqrt", "c": 1}[reading]
    return RandomForestClassifier(n_estimators=30, max_features=mf, criterion="gini",
                                  bootstrap=True, random_state=seed, n_jobs=4)


def folds(reading, seed):
    """[claims] 10-fold cross-validation: (a) stratified random folds over windows (MATLAB's
    default), (b) folds by subject."""
    from sklearn.model_selection import GroupKFold, StratifiedKFold
    if reading == "a":
        return StratifiedKFold(10, shuffle=True, random_state=seed)
    return GroupKFold(10, shuffle=True, random_state=seed)


def cv_scores(model, X, y, groups, cv):
    """Cross-validated class scores (predict_proba or decision function) and predictions,
    pooled over folds [paper: measures "calculated from the confusion matrix"]."""
    from sklearn.base import clone
    classes = np.unique(y)
    scores = np.zeros((len(y), len(classes)))
    split = cv.split(X, y, groups) if hasattr(cv, "shuffle") and type(cv).__name__ == "GroupKFold" \
        else cv.split(X, y)
    for tr, te in split:
        med = np.nanmedian(X[tr], axis=0)
        Xtr, Xte = impute(X[tr], med), impute(X[te], med)
        m = clone(model).fit(Xtr, y[tr])
        if hasattr(m, "predict_proba"):
            p = m.predict_proba(Xte)
            cols = [list(m.classes_).index(c) if c in m.classes_ else None for c in classes]
            scores[te] = np.column_stack([p[:, c] if c is not None else np.zeros(len(te)) for c in cols])
        else:
            d = m.decision_function(Xte)
            if d.ndim == 1:
                d = np.column_stack([-d, d])
            scores[te] = d
    pred = classes[np.argmax(scores, axis=1)]
    return classes, scores, pred


def metrics(y, pred, classes, scores=None):
    """Accuracy, each class's true positive rate (THR, TMR, TLR; [claims] recall), Cohen's kappa,
    and per class the one-against-rest AUC and false positive rate at the operating point."""
    from sklearn.metrics import cohen_kappa_score, roc_auc_score
    m = {"accuracy": 100 * np.mean(pred == y), "kappa": cohen_kappa_score(y, pred)}
    for c in classes:
        tag = {"high": "THR", "medium": "TMR", "low": "TLR"}[c]
        m[tag] = 100 * np.mean(pred[y == c] == c)
        m["FPR_" + c] = 100 * np.mean(pred[y != c] == c)
        if scores is not None:
            m["AUC_" + c] = roc_auc_score(y == c, scores[:, list(classes).index(c)])
    return m


def run_cv(model, data, feats, seed, fold_reading, return_scores=False):
    """Cross-validated metrics of `model` on the features `feats` of the observations `data`."""
    X = data[feats].to_numpy(float)
    y = data["label"].to_numpy()
    classes, scores, pred = cv_scores(model, X, y, data["subject"].to_numpy(), folds(fold_reading, seed))
    m = metrics(y, pred, classes, scores)
    return (m, y, scores, classes) if return_scores else m


def impute(X, med):
    """Missing feature values (a 10 s window with fewer than two breaths, say) are set to the
    feature's median over the training fold [standard choice]; the notebook reports how many."""
    return np.where(np.isnan(X), med, X)


# ---------------------------------------------------------------- the other classifiers and selection

class KernelNB:
    """Naive Bayes with a Gaussian kernel density per class and feature [paper: "Naive Bayes were
    computed with a gaussian kernel"]; bandwidth by Silverman's rule [standard choice, as
    MATLAB's default kernel width is the one optimal for normal densities]."""

    def __init__(self):
        pass

    def get_params(self, deep=True):
        return {}

    def set_params(self, **p):
        return self

    def fit(self, X, y):
        self.classes_ = np.unique(y)
        self.data_ = [X[y == c] for c in self.classes_]
        self.bw_ = []
        for d in self.data_:
            sd = d.std(axis=0, ddof=1)
            iqr = np.subtract(*np.percentile(d, [75, 25], axis=0))
            s = np.minimum(sd, iqr / 1.349)
            s = np.where(s > 0, s, np.where(sd > 0, sd, 1.0))
            self.bw_.append(0.9 * s * len(d) ** (-0.2))
        self.logprior_ = np.log([len(d) / len(X) for d in self.data_])
        return self

    def predict_proba(self, X):
        ll = np.zeros((len(X), len(self.classes_)))
        for k, (d, bw) in enumerate(zip(self.data_, self.bw_)):
            for j in range(X.shape[1]):
                z = (X[:, j][:, None] - d[:, j][None, :]) / bw[j]
                dens = np.exp(-0.5 * z ** 2).mean(axis=1) / (bw[j] * np.sqrt(2 * np.pi))
                ll[:, k] += np.log(dens + 1e-300)
            ll[:, k] += self.logprior_[k]
        ll -= ll.max(axis=1, keepdims=True)
        p = np.exp(ll)
        return p / p.sum(axis=1, keepdims=True)

    def predict(self, X):
        return self.classes_[np.argmax(self.predict_proba(X), axis=1)]


def classifier(name, seed, scale=True, kernel_scale=1.0):
    """The classifiers the paper names [paper, Classifier training and validation]. Features are
    standardized for kNN and SVM [claims, table3-hr1-60s-svm reading (a), MATLAB Classification
    Learner's default]; `scale=False` gives reading (b), raw features. The quadratic SVM kernel is
    (1 + (x/s)'(y/s))^2 with kernel scale s = 1, fitcsvm's default [assumed: the paper does not
    give it; MATLAB Classification Learner's preset may use 'auto', a heuristic whose procedure
    MATLAB does not document, so the notebook shows other scales as a variant];
    three classes one-against-one [claims, reading (a)]. The decision tree has at most 100 splits
    (101 leaves) and the Gini index [paper]."""
    from sklearn.discriminant_analysis import LinearDiscriminantAnalysis, QuadraticDiscriminantAnalysis
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.pipeline import make_pipeline
    from sklearn.preprocessing import StandardScaler
    from sklearn.svm import SVC
    from sklearn.tree import DecisionTreeClassifier
    pre = [StandardScaler()] if scale else []
    if name == "Bagged Trees":
        return bagged_trees("a", seed)
    if name == "Decision Tree":
        return DecisionTreeClassifier(max_leaf_nodes=101, criterion="gini", random_state=seed)
    if name == "LDA":
        return LinearDiscriminantAnalysis()
    if name == "QDA":
        # a class covariance can be singular (a count feature constant in a class); a ridge of
        # 1e-4 keeps it invertible [standard choice; MATLAB offers 'pseudoQuadratic' for this]
        return QuadraticDiscriminantAnalysis(reg_param=1e-4)
    if name.startswith("kNN"):
        return make_pipeline(*pre, KNeighborsClassifier(int(name.split("=")[1]), metric="euclidean"))
    if name == "Linear SVM":
        return make_pipeline(*pre, SVC(kernel="linear", C=1))
    if name == "Quadratic SVM":
        return make_pipeline(*pre, SVC(kernel="poly", degree=2, gamma=1 / kernel_scale ** 2, coef0=1, C=1,
                                       max_iter=2_000_000))
    if name == "Kernel naive Bayes":
        return KernelNB()
    raise ValueError(name)


CLASSIFIERS = ["Decision Tree", "LDA", "QDA", "kNN k=1", "kNN k=10", "Linear SVM", "Quadratic SVM",
               "Kernel naive Bayes", "Bagged Trees"]


def sequential_fs(data, candidates, seed, fold_reading="a", bag_reading="a"):
    """Forward sequential feature selection as MATLAB sequentialfs does it [claims,
    relevant-features; paper, "starts with an empty feature set and sequentially adds a candidate
    feature ... stopped when there was no further improvement in accuracy"]: at each step add the
    feature that most raises the 10-fold cross-validated accuracy of Bagged Trees; stop when none
    raises it. The same folds are used for every candidate."""
    chosen, best, path = [], 0.0, []
    while True:
        scores = {}
        for f in candidates:
            if f in chosen:
                continue
            scores[f] = run_cv(bagged_trees(bag_reading, seed + 1), data, chosen + [f], seed,
                               fold_reading)["accuracy"]
        if not scores:
            break
        f, acc = max(scores.items(), key=lambda kv: kv[1])
        if acc <= best:
            break
        chosen.append(f)
        best = acc
        path.append((f, acc))
    return path


def within(value, expected, tol):
    return abs(value - expected) <= tol + 1e-9
