"""Loading and nQi computation for PhysioNet nqmitcsxpd 1.0.0 (neuroQWERTY MIT-CSXPD).

Giancardo et al. (2016), Sci. Rep. 6, 34468, doi:10.1038/srep34468.

Sources of each parameter:

- Files are read from https://physionet.org/files/nqmitcsxpd/1.0.0/ and checked against the
  version's SHA256SUMS.txt, whose own SHA-256 is the one in the registry's target list.
- Keystroke CSV columns (key, hold time, release time, press time) and the cleaning in
  `sanity_mask` follow nqDataLoader.py, the loader deposited with the dataset by the paper's
  authors (`dataTimeStart = data['f3']`, `dataTimeEnd = data['f2']`, and `sanityCheck`: drop
  press or release <= 0, hold time < 0 or >= 5 s, and presses earlier than a preceding press).
  The paper does not describe cleaning; this is the authors' deposited code.
- Kept keys: Methods, Signal Representation, "We consider only the keys for which we expect a
  short hold time, i.e. alphanumeric characters, symbols and space bar." The list of key names
  counted as symbols (`SYMBOL_KEYS`) is our reading of that sentence for the key names in the
  files (Spanish keyboard: ntilde, ccedilla and the dead accent keys are counted as characters).
  The loader's own filter (drop mouse, Shift/Alt/Control and BackSpace) is `LOADER_FILTER`, a
  variant.
- Windows of 90 s, at least N_w/3 = 30 key presses, 7 features (outlier fraction beyond 1.5 IQR,
  quartile skewness (q2 - q1)/(q3 - q1), 4 histogram bins from 0 to 0.5 s, v_de = d1 - p2
  clipped at 0): Methods, Signal Representation, and the Fig. 1 legend; claims file header.
  Windows start at the first kept press (claims file O6, a standard choice).
- Readings of the open details O1 (v_de aggregate), O2 (histogram normalization), O3 (feature
  scaling), O4 (target normalization), O5 (Early-PD sessions) and O6 (whether the 30-press
  minimum counts kept keys or all keys) are the claims file's.
- Ensemble: 200 linear epsilon-SVR models (LibSVM, through scikit-learn's SVR, which wraps
  LibSVM) with C = 0.094 and epsilon = 0.052, each on a bootstrap sample of the training windows
  of the size of the training set, median of the 200 outputs per window, mean over a subject's
  windows: Methods, Ensemble regression; claims file header and O7.
- Cross-validation by cohort (Fig. 4): Early-PD scored by models trained on De-novo and the
  reverse.
"""

import hashlib
import io
import zipfile
import zlib

import fsspec
import numpy as np
import pandas as pd
from sklearn.svm import SVR

BASE = "https://physionet.org/files/nqmitcsxpd/1.0.0/"
# SHA-256 of SHA256SUMS.txt of version 1.0.0, from the registry's target list.
SUMS_SHA256 = "09e1b1b478113cec4b027dfd05694153b0a6bf4d5989b35524f8a8cec2135724"

COHORTS = {"early": "MIT-CS1PD", "denovo": "MIT-CS2PD"}

SYMBOL_KEYS = {
    "space", "ntilde", "ccedilla", "period", "comma", "colon", "semicolon", "minus", "plus",
    "exclam", "exclamdown", "question", "questiondown", "parenleft", "parenright", "quotedbl",
    "apostrophe", "less", "greater", "underscore", "grave", "masculine", "ordfeminine",
    "periodcentered", "acute", "slash", "equal", "bracketleft", "bracketright", "backslash",
    "[65105]", "[65104]",
}

NW = 90.0  # window length, s (Methods)
MIN_PRESSES = 30  # N_w / 3 (Methods)
N_MODELS = 200  # Methods, Ensemble regression
C_SVR = 0.094
EPS_SVR = 0.052


def seed_for(paper, claim):
    return zlib.crc32(f"{paper}/{claim}".encode())


def _read(path):
    with fsspec.open(BASE + path, "rb", block_size=2**20) as f:
        return f.read()


def checksums():
    """SHA256SUMS.txt of the version, checked against the target list, as {path: sha256}."""
    data = _read("SHA256SUMS.txt")
    assert hashlib.sha256(data).hexdigest() == SUMS_SHA256
    out = {}
    for line in data.decode().splitlines():
        if line.strip():
            sha, path = line.split(maxsplit=1)
            out[path] = sha
    return out


def read_checked(path, sums):
    data = _read(path)
    sha = hashlib.sha256(data).hexdigest()
    assert sha == sums[path], path
    return data


def load_subjects(sums):
    """Both ground-truth tables, one row per subject, with the cohort and its typing files."""
    frames = []
    for cohort, folder in COHORTS.items():
        path = f"{folder}/GT_DataPD_{folder}.csv"
        df = pd.read_csv(io.BytesIO(read_checked(path, sums)))
        df["cohort"] = cohort
        fcols = [c for c in df.columns if c.startswith("file_")]
        df["files"] = [
            [f"{folder}/data_{folder}/{r[c]}" for c in fcols if isinstance(r[c], str)]
            for _, r in df.iterrows()
        ]
        frames.append(df.drop(columns=fcols))
    out = pd.concat(frames, ignore_index=True)
    out["pd"] = out["gt"].astype(bool)
    return out


def load_typing(sums):
    """Every keystroke file, from neuroQWERTY.zip, each member checked against SHA256SUMS.txt.

    Returns {path: DataFrame(key, ht, release, press)} with the raw rows.
    """
    zdata = read_checked("neuroQWERTY.zip", sums)
    z = zipfile.ZipFile(io.BytesIO(zdata))
    out = {}
    for name in z.namelist():
        if not (name.endswith(".csv") and "/data_" in name):
            continue
        raw = z.read(name)
        assert hashlib.sha256(raw).hexdigest() == sums[name], name
        out[name] = pd.read_csv(io.BytesIO(raw), header=None, keep_default_na=False,
                                names=["key", "ht", "release", "press"])
    return out


def sanity_mask(df):
    """Rows kept by nqDataLoader.sanityCheck."""
    press = df["press"].to_numpy()
    bad = (press <= 0) | (df["release"].to_numpy() <= 0)
    bad |= (df["ht"].to_numpy() < 0) | (df["ht"].to_numpy() >= 5)
    prev_max = np.maximum.accumulate(press)
    nonmono = np.zeros(len(press), bool)
    nonmono[1:] = press[1:] < prev_max[:-1]
    return ~(bad | nonmono)


def is_kept_key(keys):
    k = pd.Series(keys)
    return ((k.str.len() == 1) | k.isin(SYMBOL_KEYS)).to_numpy()


def loader_filter_key(keys):
    """nqDataLoader.getDataFiltHelper: drop mouse, Shift/Alt/Control and BackSpace."""
    k = pd.Series(keys)
    drop = k.str.match(r"mouse.+") | k.str.match(r"(Shift.+)|(Alt.+)|(Control.+)")
    drop |= k == "BackSpace"
    return (~drop).to_numpy()


def clean(df, key_filter="paper"):
    """Apply the loader's sanity check, then the key filter. Returns (kept, all_clean)."""
    allc = df[sanity_mask(df)].reset_index(drop=True)
    keep = is_kept_key(allc["key"]) if key_filter == "paper" else loader_filter_key(allc["key"])
    return allc[keep].reset_index(drop=True), allc


def window_features(kept, allc, vde="mean", hist="all", count="kept"):
    """Features of every kept 90 s window of one typing test.

    vde: O1 reading, 'mean', 'median' or 'std'. hist: O2 reading, 'all' (counts over all HTs in
    the window), 'inrange' (over HTs within 0 to 0.5 s) or 'density' ('inrange' over the bin
    width). count: O6 reading, 'kept' or 'all' keys for the 30-press minimum.
    Returns (features array n x 7, window index array).
    """
    press = kept["press"].to_numpy()
    rel = kept["release"].to_numpy()
    ht = kept["ht"].to_numpy()
    t0 = press[0]
    win = np.floor((press - t0) / NW).astype(int)
    if count == "kept":
        counts = np.bincount(win)
    else:
        aw = np.floor((allc["press"].to_numpy() - t0) / NW).astype(int)
        aw = aw[aw >= 0]
        counts = np.bincount(aw, minlength=win.max() + 1)
    feats, idx = [], []
    for w in np.unique(win):
        if counts[w] < MIN_PRESSES:
            continue
        sel = win == w
        h = ht[sel]
        q1, q2, q3 = np.percentile(h, [25, 50, 75])
        iqr = q3 - q1
        outl = np.mean((h < q1 - 1.5 * iqr) | (h > q3 + 1.5 * iqr))
        skew = (q2 - q1) / (q3 - q1) if q3 > q1 else 0.0
        cnt, _ = np.histogram(h, bins=4, range=(0, 0.5))
        if hist == "all":
            hb = cnt / len(h)
        else:
            hb = cnt / max(cnt.sum(), 1)
            if hist == "density":
                hb = hb / 0.125
        p, r = press[sel], rel[sel]
        o = np.argsort(p, kind="stable")
        d = np.clip(r[o][:-1] - p[o][1:], 0, None)
        v = {"mean": np.mean, "median": np.median, "std": np.std}[vde](d)
        feats.append([outl, skew, *hb, v])
        idx.append(w)
    return np.array(feats, float).reshape(-1, 7), np.array(idx, int)


def ensemble_scores(Xtr, ytr, Xte, rng, scale=False, n_models=N_MODELS):
    """Median over n_models bagged linear epsilon-SVRs of the window scores of Xte."""
    if scale:
        mu, sd = Xtr.mean(0), Xtr.std(0)
        sd[sd == 0] = 1
        Xtr, Xte = (Xtr - mu) / sd, (Xte - mu) / sd
    n = len(Xtr)
    W = np.empty((n_models, Xtr.shape[1]))
    b = np.empty(n_models)
    for m in range(n_models):
        i = rng.integers(0, n, n)
        f = SVR(kernel="linear", C=C_SVR, epsilon=EPS_SVR).fit(Xtr[i], ytr[i])
        W[m], b[m] = f.coef_[0], f.intercept_[0]
    return np.median(Xte @ W.T + b, axis=1)


def target(updrs, how, train_updrs):
    """O4: 'max108', 'max132', 'minmax' or 'z' over the training subjects."""
    if how == "max108":
        return updrs / 108.0
    if how == "max132":
        return updrs / 132.0
    if how == "minmax":
        lo, hi = train_updrs.min(), train_updrs.max()
        return (updrs - lo) / (hi - lo)
    if how == "z":
        return (updrs - train_updrs.mean()) / train_updrs.std(ddof=0)
    raise ValueError(how)


def roc_auc(pos, neg):
    """AUC as P(pos > neg) + 0.5 P(tie)."""
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    d = pos[:, None] - neg[None, :]
    return float(np.mean(d > 0) + 0.5 * np.mean(d == 0))


def _placements(pos, neg):
    d = pos[:, None] - neg[None, :]
    psi = (d > 0) + 0.5 * (d == 0)
    return psi.mean(1), psi.mean(0)


def delong(pos_list, neg_list):
    """DeLong et al. (1988) AUCs and covariance for k correlated scores on the same subjects.

    pos_list, neg_list: lists of arrays, one per score, same subjects in the same order.
    Returns (aucs, covariance matrix).
    """
    k = len(pos_list)
    m, n = len(pos_list[0]), len(neg_list[0])
    V10 = np.empty((k, m))
    V01 = np.empty((k, n))
    aucs = np.empty(k)
    for j in range(k):
        V10[j], V01[j] = _placements(np.asarray(pos_list[j], float), np.asarray(neg_list[j], float))
        aucs[j] = V10[j].mean()
    S = np.cov(V10) / m + np.cov(V01) / n
    return aucs, np.atleast_2d(S)


def delong_ci(pos, neg, level=0.95):
    from scipy.stats import norm
    a, S = delong([pos], [neg])
    se = np.sqrt(S[0, 0])
    z = norm.ppf(0.5 + level / 2)
    return a[0], max(0.0, a[0] - z * se), min(1.0, a[0] + z * se)


def delong_test(pos1, neg1, pos2, neg2):
    """Two-sided DeLong test of two correlated AUCs. Returns (auc1, auc2, z, p)."""
    from scipy.stats import norm
    a, S = delong([pos1, pos2], [neg1, neg2])
    var = S[0, 0] + S[1, 1] - 2 * S[0, 1]
    z = (a[0] - a[1]) / np.sqrt(var)
    return a[0], a[1], float(z), float(2 * norm.sf(abs(z)))


def bootstrap_auc_ci(pos, neg, rng, n_boot=2000, level=0.95):
    """Stratified bootstrap percentile CI of the AUC."""
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    vals = np.empty(n_boot)
    for i in range(n_boot):
        vals[i] = roc_auc(pos[rng.integers(0, len(pos), len(pos))],
                          neg[rng.integers(0, len(neg), len(neg))])
    a = (1 - level) / 2
    return float(np.quantile(vals, a)), float(np.quantile(vals, 1 - a))


def youden_cutoff(pos, neg, cost_fn=1.0, cost_fp=1.0, prevalence_weight=False):
    """Cut-off on a score (higher = PD) maximizing the generalized Youden index.

    J = sensitivity + r * specificity - 1, with r = cost_fp / cost_fn (reading (a)), or that
    ratio times the control-to-PD ratio of the sample (reading (b)). The cut-off is the midpoint
    between adjacent sorted scores, a standard choice. Returns dict.
    """
    pos, neg = np.asarray(pos, float), np.asarray(neg, float)
    r = cost_fp / cost_fn
    if prevalence_weight:
        r *= len(neg) / len(pos)
    s = np.unique(np.concatenate([pos, neg]))
    cuts = np.concatenate([[s[0] - 1e-9], (s[:-1] + s[1:]) / 2, [s[-1] + 1e-9]])
    best = None
    for c in cuts:
        tp, fn = int(np.sum(pos > c)), int(np.sum(pos <= c))
        tn, fp = int(np.sum(neg <= c)), int(np.sum(neg > c))
        sens, spec = tp / len(pos), tn / len(neg)
        j = sens + r * spec - 1
        if best is None or j > best["J"] + 1e-12:
            best = dict(cutoff=float(c), J=j, sens=sens, spec=spec,
                        acc=(tp + tn) / (len(pos) + len(neg)), TP=tp, FN=fn, TN=tn, FP=fp)
    return best


# Readings of the claims file's open details, in the order the claims file lists them. The first
# combination of all of them is the one whose value is recorded when none or several match.
O1 = ["mean", "median", "std"]  # v_de aggregate
O2 = ["all", "inrange", "density"]  # histogram normalization
O3 = [False, True]  # standardize features with the training cohort's mean and SD
O4 = ["max108", "max132", "minmax", "z"]  # normalized UPDRS-III target
O5 = ["pooled", "sessions"]  # Early-PD subject nQi: pooled windows, or mean of session means
O6 = ["kept", "all"]  # the 30-press minimum counts kept keys, or all keys


def score_combo(subj, cleaned, vde, hist, count, scale, tg, seed, n_models=N_MODELS):
    """Window nQi of every subject under one combination of readings, by cohort cross-validation.

    The Early-PD windows are scored by models trained on the De-novo windows (generator seeded
    with `seed`) and the De-novo windows by models trained on the Early-PD windows (`seed` + 1).
    Each window's target is its subject's normalized UPDRS-III (updrs108). Returns a DataFrame
    with one row per kept window: pID, file, win, score.
    """
    W = {f: window_features(k, a, vde, hist, count) for f, (k, a) in cleaned.items()}
    out = []
    for i, (test, train) in enumerate((("early", "denovo"), ("denovo", "early"))):
        tr = subj[subj["cohort"] == train]
        te = subj[subj["cohort"] == test]
        Xtr = np.vstack([W[f][0] for fs in tr["files"] for f in fs])
        ytr = np.concatenate([
            target(np.full(len(W[f][0]), u), tg, tr["updrs108"].to_numpy())
            for u, fs in zip(tr["updrs108"], tr["files"]) for f in fs])
        Xte = np.vstack([W[f][0] for fs in te["files"] for f in fs])
        s = ensemble_scores(Xtr, ytr, Xte, np.random.default_rng(seed + i), scale, n_models)
        k = 0
        for pid, fs in zip(te["pID"], te["files"]):
            for f in fs:
                n = len(W[f][0])
                out.append(pd.DataFrame({"pID": pid, "file": f, "win": W[f][1], "score": s[k:k + n]}))
                k += n
    return pd.concat(out, ignore_index=True)


def subject_scores(windows, how):
    """O5: subject nQi as the mean over its pooled windows, or the mean of its session means."""
    if how == "pooled":
        return windows.groupby("pID")["score"].mean()
    return windows.groupby(["pID", "file"])["score"].mean().groupby("pID").mean()
