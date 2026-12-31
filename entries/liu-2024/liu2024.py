"""Loading and measures for Liu, Nair et al. (2024), Nature 634:901, on DANDI:001097.

Where each parameter comes from is said beside it: the claims file (claims/liu-2024.yaml), a
passage of the paper (Methods, legends), the authors' sample code named in the dandiset's
description (github.com/neuralcomputation/hypothalamic-dynamics at commit 28fee70, "the
sample code"), the rSLDS package the paper names (github.com/lindermanlab/ssm at commit
eb6c8aa), an assumption (said so), or a standard choice for a detail that cannot change a result.

The data are streamed from the archive (remfile and h5py); nothing is written to disk.
"""
from __future__ import annotations

import re
import zlib
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests

DANDISET = "001097"
VERSION = "0.260624.0330"     # the version this attempt was asked to read
API = "https://api.dandiarchive.org/api"
PAPER_KEY = "liu-2024"
RATE = 10.0                   # Hz; ImagingPlane/imaging_rate and the timestamps (checked in the notebook)

FEMALE = ["approach", "sniff", "lordose", "wiggle", "stay", "dart", "top_up", "kick", "turn", "check_genital"]
MALE = ["male_sniff", "mount", "intromission"]
# Groups, Methods "Behavioural annotations"
ACCEPT = ["lordose", "wiggle"]
RESIST = ["dart", "top_up", "kick", "turn"]
APPETITIVE = ["approach", "sniff"]
RESPONSIVE = ["lordose", "wiggle", "stay", "dart", "top_up", "kick", "turn"]
SELF_INIT = ["approach", "sniff", "check_genital"]
SOCIAL = ACCEPT + RESIST + APPETITIVE          # "All appetitive, accepting and resistance behaviours"
COPULATION = ["mount", "intromission"]          # Fig. 1e legend


def seed(claim: str, k: int = 0) -> int:
    """The claim's seed (docs/protocol.md, step 3), plus k (k = 1000..4000 for the seed check)."""
    return zlib.crc32(f"{PAPER_KEY}/{claim}".encode()) + k


# --- the archive -------------------------------------------------------------------------------

def assets() -> pd.DataFrame:
    """Every asset of the pinned version, with subject and experiment parsed from its path."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    rows = []
    while url:
        d = requests.get(url, timeout=60).json()
        rows += d["results"]
        url = d.get("next")
    out = []
    for a in rows:
        p = a["path"]
        m = re.match(r"(?:sub-[^/]+/)?sub-([^_/]+)(?:_ses-(.+?))?_(ecephys\+behavior|behavior)\.nwb$", p)
        subj, ses = m.group(1), m.group(2)
        if ses is None:
            kind = "rslds_weights"
        elif ses.startswith("wt_proestrus"):
            kind = "receptive"
        elif ses.startswith("ovx_primed"):
            kind = "ovx_primed"
        elif ses.startswith("wireless_opto"):
            kind = "wireless_opto"
        elif ses.startswith("WT_3d"):
            kind = "cycle_3d"
        elif ses.startswith("OVX_3d"):
            kind = "ovx_3d"
        elif ses.startswith("WT_7d"):
            kind = "estrogen_7d"
        else:
            kind = "other"
        day = re.search(r"_d(\d)$", ses or "")
        out.append(dict(path=p, asset_id=a["asset_id"], size=a["size"], subject=subj, session=ses,
                        kind=kind, day=int(day.group(1)) if day else None))
    return pd.DataFrame(out).sort_values("path").reset_index(drop=True)


def url(asset_id: str) -> str:
    return f"{API}/assets/{asset_id}/download/"


def _s(x):
    v = x[()]
    if isinstance(v, bytes):
        return v.decode()
    if isinstance(v, np.ndarray) and v.dtype == object:
        return [y.decode() if isinstance(y, bytes) else y for y in v]
    return v


def load_session(asset_id: str) -> dict:
    """One session file: the traces as deposited (frames x cells), their timestamps, and the
    behaviour intervals of both channels (Ch1 = male, Ch2 = female) in one table."""
    with h5py.File(remfile.File(url(asset_id)), "r") as h:
        iface = [k for k in ("Fluorescence", "DfOverF") if f"processing/ophys/{k}/RoiResponseSeries" in h][0]
        g = h[f"processing/ophys/{iface}/RoiResponseSeries"]
        r = dict(iface=iface, X=g["data"][:].astype(np.float64), t=g["timestamps"][:],
                 unit=g["data"].attrs.get("unit"), series_description=g.attrs.get("description"),
                 session_description=_s(h["session_description"]), subject_id=_s(h["general/subject/subject_id"]),
                 device=h["general/devices/Microscope"].attrs.get("description") if "general/devices/Microscope" in h else None,
                 imaging_rate=float(_s(h["general/optophysiology/ImagingPlane/imaging_rate"])),
                 session_start_time=_s(h["session_start_time"]))
        rows = []
        for ch in ("BehaviorIntervals_Ch1", "BehaviorIntervals_Ch2"):
            if f"intervals/{ch}" in h:
                gi = h[f"intervals/{ch}"]
                for b, s, e in zip(_s(gi["behavior"]), gi["start_time"][:], gi["stop_time"][:]):
                    rows.append((ch[-3:], b, float(s), float(e)))
        r["beh"] = pd.DataFrame(rows, columns=["channel", "label", "start", "stop"])
    return r


CODE_REPO = "neuralcomputation/hypothalamic-dynamics"
CODE_COMMIT = "28fee70fce99949ff34f6ae43937d5e99606dd81"


def load_perturbation_example():
    """The female VMHvl perturbation session of the authors' sample code (example_data/sub-M1188.nwb at the pinned
    commit). The code's README gives DANDI:001097 as its source, but the dandiset does not hold it."""
    import io
    r = requests.get(f"https://raw.githubusercontent.com/{CODE_REPO}/{CODE_COMMIT}/example_data/sub-M1188.nwb", timeout=120)
    r.raise_for_status()
    with h5py.File(io.BytesIO(r.content), "r") as h:
        g = h["processing/ophys/NeuralTrace"]
        X = g["data"][:]
        out = dict(X=X, rate=float(g["starting_time"].attrs["rate"]), subject_id=_s(h["general/subject/subject_id"]),
                   session_description=_s(h["session_description"]))
        rows = []
        for k, e in h["processing/behavior/BehavioralEpochs"].items():
            d, ts = e["data"][:], e["timestamps"][:]
            rows += [(k, float(a), float(b)) for a, b in zip(ts[d > 0], ts[d < 0])]
    out["beh"] = pd.DataFrame(rows, columns=["label", "start", "stop"])
    out["t"] = np.arange(len(X)) / out["rate"]
    return out


def load_weights_file(asset_id: str) -> dict:
    """A per-mouse file with the authors' rSLDS weights (analysis/rSLDS), a trace and behaviour."""
    with h5py.File(remfile.File(url(asset_id)), "r") as h:
        g = h["processing/ophys/NeuralTrace"]
        r = dict(X=g["data"][:], rate=float(g["starting_time"].attrs["rate"]),
                 W=np.c_[h["analysis/rSLDS/latent factor 1"][:], h["analysis/rSLDS/latent factor 2"][:]],
                 subject_id=_s(h["general/subject/subject_id"]),
                 subject_description=_s(h["general/subject/description"]) if "general/subject/description" in h else None,
                 session_description=_s(h["session_description"]))
        rows = []
        for k in h["processing/behavior/BehavioralEpochs"]:
            d = h[f"processing/behavior/BehavioralEpochs/{k}/data"][:]
            ts = h[f"processing/behavior/BehavioralEpochs/{k}/timestamps"][:]
            ch, lab = k.split(": ")
            on = ts[d > 0]
            off = ts[d < 0] if (d < 0).any() else ts[1::2]
            for s, e in zip(on, off):
                rows.append((ch, lab, float(s), float(e)))
        r["beh"] = pd.DataFrame(rows, columns=["channel", "label", "start", "stop"])
    return r


def load_many(ids, loader=load_session, workers=8):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(loader, ids))


# --- behaviour ---------------------------------------------------------------------------------

def male_entry(beh: pd.DataFrame) -> float:
    """Male entry: the start of the first `into_male_cage` interval."""
    return float(beh.loc[beh.label == "into_male_cage", "start"].min())


def annotation_end(beh: pd.DataFrame) -> float:
    """The end of the annotation: the last stop of any interval."""
    return float(beh["stop"].max())


def female_beh(beh):
    return beh[(beh.channel == "Ch2") & beh.label.isin(FEMALE)]


def male_beh(beh):
    return beh[(beh.channel == "Ch1") & beh.label.isin(MALE)]


def merge_intervals(iv, gap=0.0):
    """Union of intervals; intervals separated by at most `gap` seconds are merged."""
    iv = sorted((float(s), float(e)) for s, e in iv)
    out = []
    for s, e in iv:
        if out and s <= out[-1][1] + gap:
            out[-1][1] = max(out[-1][1], e)
        else:
            out.append([s, e])
    return [tuple(x) for x in out]


def duration(beh, labels, channel=None, lo=-np.inf, hi=np.inf):
    """Time covered by the union of the intervals of `labels`, clipped to [lo, hi]."""
    b = beh[beh.label.isin(labels)]
    if channel:
        b = b[b.channel == channel]
    iv = [(max(s, lo), min(e, hi)) for s, e in zip(b.start, b.stop) if min(e, hi) > max(s, lo)]
    return sum(e - s for s, e in merge_intervals(iv))


def overlap(iv_a, iv_b):
    """Total overlap between two lists of disjoint intervals."""
    tot = 0.0
    for s, e in iv_a:
        for s2, e2 in iv_b:
            tot += max(0.0, min(e, e2) - max(s, s2))
    return tot


def raster(beh, labels, t, channel=None):
    """1 where the frame time lies inside an interval of any of `labels` (standard choice)."""
    b = beh[beh.label.isin(labels)]
    if channel:
        b = b[b.channel == channel]
    r = np.zeros(len(t), bool)
    for s, e in zip(b.start, b.stop):
        r |= (t >= s) & (t <= e)
    return r


def behaviour_signature(beh):
    """Male annotations (label, start), to find sessions whose annotations are the same recording."""
    m = male_beh(beh)
    return tuple(sorted((l, float(s)) for l, s in zip(m.label, m.start)))


def same_annotations(sig_a, sig_b, tol=0.5):
    """True when two signatures hold the same male annotations, start times within `tol` seconds."""
    if len(sig_a) == 0 or len(sig_a) != len(sig_b):
        return False
    return all(la == lb and abs(sa - sb) <= tol for (la, sa), (lb, sb) in zip(sig_a, sig_b))


# --- neural measures ---------------------------------------------------------------------------

def zscore(X):
    X = np.asarray(X, float)
    return (X - X.mean(0)) / X.std(0)


def matlab_smooth(X, window=10):
    """MATLAB-style moving average along axis 0, as `smooth` in the sample code
    (processing/data_processing.py): an even window is reduced by one, and the ends use the
    shrinking symmetric windows. The sample code's `smooth_window` is 10, so 9 frames."""
    X = np.asarray(X, float)
    one = X.ndim == 1
    if one:
        X = X[:, None]
    w = window - 1 if window % 2 == 0 else window
    if w <= 1:
        return X[:, 0] if one else X
    h = (w - 1) // 2
    c = np.cumsum(np.vstack([np.zeros((1, X.shape[1])), X]), 0)
    out = np.empty_like(X)
    out[h:len(X) - h] = (c[w:] - c[:-w]) / w
    for k in range(h):
        out[k] = c[2 * k + 1] / (2 * k + 1)
        out[len(X) - 1 - k] = (c[-1] - c[-(2 * k + 2)]) / (2 * k + 1)
    return out[:, 0] if one else out


def achw(X, rate=RATE, max_lags=500):
    """Autocorrelation half-width of each column, as `sca_matlab` in the sample code
    (analysis/analysis_functions.py): MATLAB's autocorr (c_k = sum_{t<T-k} (y_t-ybar)(y_{t+k}-ybar)/T,
    over c_0 = sum (y-ybar)^2/(T-1)), lags 0..500 frames (50 s), the lag whose value is closest to 0.5.
    The Methods give the same definition ("Calculation of ACHW")."""
    X = np.asarray(X, float)
    T = len(X)
    Y = X - X.mean(0)
    c0 = (Y ** 2).sum(0) / (T - 1)
    n = 1 << int(np.ceil(np.log2(2 * T)))
    F = np.fft.rfft(Y, n, axis=0)
    ac = np.fft.irfft(F * np.conj(F), n, axis=0)[:max_lags + 1] / T
    acf = ac / c0
    acf[0] = 1.0
    idx = np.argmin(np.abs(acf - 0.5), axis=0)
    return idx / rate


# --- choice probability (Methods "Choice probability"; criterion of fig2c-few-tuned-cells) -----

def bin_1s(X, t, beh, labels_by_name, lo, hi):
    """1-s bins of X between lo and hi; a bin belongs to a behaviour when the behaviour covers at
    least half of it (criterion)."""
    edges = np.arange(lo, hi - 1 + 1e-9, 1.0)
    idx = np.clip(((t - lo) // 1.0).astype(int), -1, len(edges))
    Xb = np.zeros((len(edges), X.shape[1]))
    for i in range(len(edges)):
        m = idx == i
        Xb[i] = X[m].mean(0) if m.any() else np.nan
    cover = {}
    for name, (labels, ch) in labels_by_name.items():
        b = beh[beh.label.isin(labels) & (beh.channel == ch)]
        iv = merge_intervals(zip(b.start, b.stop))
        cover[name] = np.array([overlap([(e0, e0 + 1)], iv) >= 0.5 for e0 in edges])
    ok = ~np.isnan(Xb).any(1)
    return Xb[ok], {k: v[ok] for k, v in cover.items()}


def auc_from_ranks(R, y):
    """ROC area of each column of ranks R for binary labels y (columns of y: label sets)."""
    n1 = y.sum(0)
    n0 = y.shape[0] - n1
    return (R.T @ y - n1 * (n1 + 1) / 2) / (n1 * n0)


def choice_probability(Xb, y, n_shuffle, rng):
    """ROC area of each cell for bins of the behaviour against the other bins, and the mean and
    SD of the area over `n_shuffle` permutations of the labels (Methods: "shuffled data (repeated
    1,000 times)")."""
    from scipy.stats import rankdata
    R = rankdata(Xb, axis=0)
    yy = y.astype(float)[:, None]
    cp = auc_from_ranks(R, yy)[:, 0]
    S = np.stack([rng.permutation(y) for _ in range(n_shuffle)], 1).astype(float)
    sh = auc_from_ranks(R, S)
    return cp, sh.mean(1), sh.std(1)


# --- GLM (Methods "GLM"; criterion of fig2e) ---------------------------------------------------

def lagged(r, n_lags, step=1):
    """Columns r(t), r(t-step), ..., r(t-n_lags*step) of a binary raster (zeros before the start)."""
    out = np.zeros((len(r), n_lags + 1))
    for k in range(n_lags + 1):
        s = k * step
        out[s:, k] = r[:len(r) - s] if s else r
    return out


def lagged_basis(r, seconds=10, rate=RATE):
    """r(t) and the fraction of each preceding 1-s window covered by r, back to t - 10 s:
    11 regressors per behaviour (a boxcar basis over the paper's 10-s filter)."""
    f = int(rate)
    c = np.concatenate([[0.0], np.cumsum(r.astype(float))])
    cols = [r.astype(float)]
    T = len(r)
    t = np.arange(T)
    for k in range(seconds):
        a = np.clip(t - (k + 1) * f + 1, 0, T)
        b = np.clip(t - k * f + 1, 0, T)
        cols.append((c[b] - c[a]) / f)
    return np.column_stack(cols)


ALPHAS = np.logspace(-1, 6, 8)   # ridge penalties tried; the paper gives none (assumption, see the notebook)


def block_grams(Z, n_folds=10):
    """Contiguous folds (criterion: "tenfold contiguous cross-validation") and the Gram matrix
    of each, so that the training Gram of any fold is the total minus its own."""
    T = len(Z)
    edges = np.linspace(0, T, n_folds + 1).astype(int)
    folds = [np.arange(edges[i], edges[i + 1]) for i in range(n_folds)]
    G = [Z[f].T @ Z[f] for f in folds]
    return folds, G


def ridge_cv_multi(Xd, Y, alphas=ALPHAS, n_folds=10):
    """Ridge of every column of Y on the same design Xd (with intercept), tenfold contiguous CV.
    Returns, for each column, the cvR2 (R2 of the pooled held-out predictions) under each fixed penalty and,
    in the last row, with the penalty chosen across folds (see _scores): array (n_alpha + 1, n_cells).
    Columns are centred on the training mean in each fold."""
    T = len(Y)
    Z = np.hstack([Xd, Y])
    p = Xd.shape[1]
    edges = np.linspace(0, T, n_folds + 1).astype(int)
    pred = np.zeros((len(alphas),) + Y.shape)
    Zs = Z.sum(0)
    for i in range(n_folds):
        te = np.arange(edges[i], edges[i + 1])
        tr = np.setdiff1d(np.arange(T), te)
        mu = Z[tr].mean(0)
        Zc = Z[tr] - mu
        G = Zc.T @ Zc
        Gxx, Gxy = G[:p, :p], G[:p, p:]
        w, V = np.linalg.eigh(Gxx)
        VtG = V.T @ Gxy
        Xte = Xd[te] - mu[:p]
        XV = Xte @ V
        for a, al in enumerate(alphas):
            B = VtG / (w + al)[:, None]
            pred[a, te] = XV @ B + mu[p:]
    return _scores(pred, Y, edges)


def _scores(pred, Y, edges):
    """cvR2 of the pooled held-out predictions for each fixed penalty (rows 0..n_alpha-1), and a last row
    where each fold's penalty is the one with the highest cvR2 on the other nine folds (so no fold's
    penalty is chosen on its own error)."""
    ss = ((Y - Y.mean(0)) ** 2).sum(0)
    fixed = 1 - ((pred - Y[None]) ** 2).sum(1) / ss
    n_folds = len(edges) - 1
    se = np.stack([((pred[:, edges[i]:edges[i + 1]] - Y[None, edges[i]:edges[i + 1]]) ** 2).sum(1) for i in range(n_folds)])
    tot = se.sum(0)
    chosen = np.zeros(Y.shape[1])
    for i in range(n_folds):
        a = np.argmin(tot - se[i], axis=0)
        chosen += se[i][a, np.arange(Y.shape[1])]
    return np.vstack([fixed, 1 - chosen / ss])


def ridge_cv_coupled(Xd, Y, alphas=ALPHAS, n_folds=10):
    """As ridge_cv_multi, with the instantaneous activity of every other cell added to the design
    of each cell (Methods: "the activity of simultaneously imaged neurons as regressors")."""
    T, N = Y.shape
    p = Xd.shape[1]
    Z = np.hstack([Xd, Y])
    edges = np.linspace(0, T, n_folds + 1).astype(int)
    pred = np.zeros((len(alphas), T, N))
    for i in range(n_folds):
        te = np.arange(edges[i], edges[i + 1])
        tr = np.setdiff1d(np.arange(T), te)
        mu = Z[tr].mean(0)
        Zc = Z[tr] - mu
        G = Zc.T @ Zc
        Zte = Z[te] - mu
        for c in range(N):
            keep = np.r_[np.arange(p), p + np.delete(np.arange(N), c)]
            A = G[np.ix_(keep, keep)]
            b = G[keep, p + c]
            w, V = np.linalg.eigh(A)
            Vb = V.T @ b
            ZV = Zte[:, keep] @ V
            for a, al in enumerate(alphas):
                pred[a, te, c] = ZV @ (Vb / (w + al)) + mu[p + c]
    return _scores(pred, Y, edges)


# --- rSLDS (Methods "Dynamical system modelling"; the sample code's `rslds`) -------------------

def preprocess_for_rslds(X):
    """The sample code's preprocessing (config_neural_activity with smooth_window 10 and
    zscore_method "All"): MATLAB-style 9-frame smoothing, then z-score of each cell."""
    return zscore(matlab_smooth(X, 10))


SSM_COMMIT = "eb6c8aa33e5311d3564075807dec340759dd8081"


def ensure_ssm():
    """Install ssm at SSM_COMMIT into this kernel's environment if it is not there.

    ssm's setup.py imports numpy and Cython but declares no build dependencies, so it cannot be
    built in the isolated build that installing the lock file uses; it is built here without
    isolation, against the locked numpy, Cython and setuptools (as in entries/mountoufaris-2024)."""
    import importlib
    import importlib.util
    import subprocess
    import sys
    if importlib.util.find_spec("ssm") is None:
        subprocess.run(["uv", "pip", "install", "--quiet", "--python", sys.executable,
                        "--no-build-isolation", "--no-deps",
                        f"ssm @ git+https://github.com/lindermanlab/ssm@{SSM_COMMIT}"], check=True)
        importlib.invalidate_caches()
    return SSM_COMMIT


def to_annotation_end(d, extra=0.0):
    """The session cut at the end of its annotation (plus `extra` seconds). The authors' deposited model traces stop there (m541 6451
    frames for an annotation that ends at 640.6 s, 543 10527 frames for 1052.3 s; round 1 of the verification),
    while seven receptive sessions run on for 270 to 430 s, taken as the pencil-cup period."""
    n = int(np.searchsorted(d["t"], annotation_end(d["beh"]) + extra, side="right"))
    return {**d, "X": d["X"][:n], "t": d["t"][:n]}


L2_A, L2_TRANS = 300, 130     # l2_penalty_A and l2_penalty of the sample code's mating notebook


def _model(N, K, D, l2_A, l2_trans):
    import ssm
    m = ssm.SLDS(N, K, D, transitions="recurrent_only" if K > 1 else "standard", dynamics="gaussian",
                 emissions="gaussian", single_subspace=True, dynamics_kwargs=dict(l2_penalty_A=l2_A),
                 transitions_kwargs=dict(l2_penalty=l2_trans) if K > 1 else {})
    # The ELBO only monitors the fit. It is evaluated on every 50th iteration, not on each, to save time.
    full, n = m._laplace_em_elbo, [0]
    def elbo(*a, **k):
        n[0] += 1
        return full(*a, **k) if n[0] % 50 == 1 else np.nan
    m._laplace_em_elbo = elbo
    return m


def simulate(As, bs, x0, z):
    """x[0] = x0 and x[t+1] = A x[t] + b under the discrete states z, as calculate_model_prediction in the
    sample code. x0 may hold many starting points (n x D) with z (steps x n); the last step is returned."""
    if np.ndim(x0) == 1:
        out = [np.asarray(x0)]
        for t in range(len(z) - 1):
            out.append(As[z[t]] @ out[-1] + bs[z[t]])
        return np.array(out)
    X = np.array(x0)
    for zt in z:
        X = np.einsum("tij,tj->ti", As[zt], X) + bs[zt]
    return X


def corr2(a, b):
    """Squared Pearson correlation per latent dimension, averaged over dimensions (Methods: "the Pearson's
    correlation coefficient (R2) between the predicted and observed data for each dimension"; corr2_by_dim in the
    sample code's cross-validation notebook)."""
    if not (np.isfinite(a).all() and np.isfinite(b).all()):
        return np.nan
    return float(np.mean([np.corrcoef(a[:, d], b[:, d])[0, 1] ** 2 for d in range(a.shape[1])]))


def det_r2(a, b):
    """Coefficient of determination per latent dimension, averaged (r2_score in the sample code's mating notebook)."""
    return float(np.mean(1 - ((a - b) ** 2).sum(0) / ((a - a.mean(0)) ** 2).sum(0)))


HORIZONS = (10, 20, 50, 100)  # frames: 1, 2, 5 and 10 s. The sample code's forward-simulation error uses
                              # 100 frames (plotting/rslds_plots_redux.py, plot_fse, tpost=100), 10 s here.


def horizon_scores(As, bs, x, z):
    """Forward simulation over a fixed interval from every time point (Methods, "Dynamical system modelling"):
    {seconds: (squared correlation, coefficient of determination, squared correlation of a prediction that the
    latents stay where they are)}. The last is a reference, not in the paper (added after verifier round 2)."""
    out = {}
    for h in HORIZONS:
        n = len(x) - h
        pred = simulate(As, bs, x[:n], [z[s:s + n] for s in range(h)])
        out[h / RATE] = (corr2(x[h:], pred), det_r2(x[h:], pred), corr2(x[h:], x[:n]))
    return out


def fit_rslds(Y, K=3, D=2, iters=150, seed=0, l2_A=L2_A, l2_trans=L2_TRANS):
    """Fit one rSLDS as the sample code does: ssm.SLDS with K states and D latent factors, recurrent_only
    transitions, gaussian dynamics, gaussian emissions on a single subspace, initialize(), then Laplace-EM with the
    structured mean-field posterior, alpha 0.9; seeded with autograd's numpy.random.seed, as the code. Y is one
    array (frames x cells) or a list of separate segments. Returns the parameters and in-sample scores."""
    import warnings
    warnings.filterwarnings("ignore")
    import autograd.numpy.random as npr
    segs = Y if isinstance(Y, list) else [Y]
    npr.seed(seed % (2 ** 32))
    m = _model(segs[0].shape[1], K, D, l2_A, l2_trans)
    m.initialize(segs)
    elbos, post = m.fit(segs, method="laplace_em", variational_posterior="structured_meanfield",
                        initialize=False, num_iters=iters, alpha=0.9, verbose=0)
    xs = post.mean_continuous_states
    zs = [m.most_likely_states(x, y) for x, y in zip(xs, segs)]
    As, bs = m.dynamics.As.copy(), m.dynamics.bs.copy()
    out = dict(As=As, bs=bs, C=m.emissions.Cs[0].copy(), d=m.emissions.ds[0].copy(), elbos=np.asarray(elbos))
    if K > 1:
        out.update(Rs=m.transitions.Rs.copy(), r=m.transitions.r.copy())
    if isinstance(Y, list):
        r2 = float(np.average([det_r2(x, simulate(As, bs, x[0], z)) for x, z in zip(xs, zs)], weights=[len(x) for x in xs]))
        return {**out, "xhat": xs, "zhat": zs, "r2_forward": r2}
    x, z = xs[0], zs[0]
    pred = simulate(As, bs, x[0], z)
    return {**out, "xhat": x, "zhat": z, "r2_forward": det_r2(x, pred), "corr2_forward": corr2(x, pred),
            "horizons": horizon_scores(As, bs, x, z)}


def gate(Rs, r, x):
    """The most likely next state given the latent position (transition_logits_manual in the sample code)."""
    return np.argmax(x @ Rs.T + r, axis=-1)


def project(C, d, Y):
    """Neural activity in the model's latent space, by least squares on the emission matrix
    (project_neural_to_latent_via_emissions in the sample code, PROJECTION_METHOD "least_squares")."""
    return np.linalg.lstsq(C, (Y - d).T, rcond=None)[0].T


def cv_rslds(Y, fold, K=3, D=2, iters=100, seed=0, n_folds=5):
    """One fold of fivefold contiguous cross-validation (Methods: "across cross-validation folds", "fivefold
    cross-validation"), as the sample code's cross-validation notebook: fit on the training frames as separate
    segments (100 iterations), infer the held-out latents with the parameters fixed, and score predictions of them.
    fixed interval: from the held-out latent at every t, simulated over 1 to 10 s with the inferred states;
    posterior and rollout: the notebook's two scores, against the least-squares projection of the held-out activity
    (rollout: one simulation of the whole held-out fold under the model's own state gating)."""
    import warnings
    warnings.filterwarnings("ignore")
    import autograd.numpy.random as npr
    edges = np.linspace(0, len(Y), n_folds + 1).astype(int)
    lo, hi = edges[fold], edges[fold + 1]
    train = [s for s in (Y[:lo], Y[hi:]) if len(s) > 1]
    npr.seed(seed % (2 ** 32))
    m = _model(Y.shape[1], K, D, L2_A, L2_TRANS)
    m.initialize(train)
    m.fit(train, method="laplace_em", variational_posterior="structured_meanfield", initialize=False,
          num_iters=iters, alpha=0.9, verbose=0)
    test = Y[lo:hi]
    _, post = m.approximate_posterior(test, method="laplace_em", variational_posterior="structured_meanfield",
                                      num_iters=20, verbose=0)
    x = post.mean_continuous_states[0]
    z = m.most_likely_states(x, test)
    As, bs, C, d = m.dynamics.As, m.dynamics.bs, m.emissions.Cs[0], m.emissions.ds[0]
    target = project(C, d, test)
    roll = [target[0]]
    for _ in range(len(test) - 1):
        k = 0 if K == 1 else int(gate(m.transitions.Rs, m.transitions.r, roll[-1]))
        roll.append(As[k] @ roll[-1] + bs[k])
    return dict(fold=fold, horizons=horizon_scores(As, bs, x, z), posterior=corr2(target[1:], x[1:]),
                rollout=corr2(target[1:], np.array(roll)[1:]))


def _call(job):
    fn, kwargs = job
    return globals()[fn](**kwargs)


def fit_many(jobs, procs=4):
    """Run (function name, keyword arguments) jobs in their own processes, four at a time, longest first."""
    import multiprocessing as mp
    def size(j):
        Y = j[1]["Y"]
        return sum(map(len, Y)) if isinstance(Y, list) else len(Y)
    order = sorted(range(len(jobs)), key=lambda i: -size(jobs[i]) * jobs[i][1].get("iters", 150))
    with mp.get_context("fork").Pool(procs, maxtasksperchild=1) as pool:
        res = pool.map(_call, [jobs[i] for i in order], chunksize=1)
    return [r for _, r in sorted(zip(order, res), key=lambda x: x[0])]


def best_fit(fits):
    """Of the fits of one session under several seeds, the one with the highest forward-simulation R2 over the
    recording: the sample code's mating notebook says to "select a seed with good model diagnostics (i.e high model
    performance)" and measures that performance with this R2."""
    return max(range(len(fits)), key=lambda i: fits[i]["r2_forward"])


def slow_mode(fit):
    """The coordinate of the slowest mode: for the state whose dynamics matrix has the longest time constant, the
    projection of the latents on the left eigenvector of that eigenvalue, and each cell's weight on the mode. It does
    not change when the latent space is rotated, unlike a raw latent axis. None if that eigenvalue is complex."""
    k = int(np.argmax([time_constants(A)[0] for A in fit["As"]]))
    w, V = np.linalg.eig(fit["As"][k])
    i = int(np.argmax(np.abs(w)))
    if abs(w[i].imag) > 1e-12:
        return None
    V = V.real
    U = np.linalg.inv(V)
    return dict(state=k, x=fit["xhat"] @ U[i], u=U[i], weights=fit["C"] @ V[:, i])


def signed(x, t, entry):
    """x with its sign set so that it is higher after male entry than before (claims file, ed6e)."""
    return x if x[t >= entry].mean() > x[t < entry].mean() else -x


def minmax(x, lo=None, hi=None):
    lo, hi = (x.min() if lo is None else lo), (x.max() if hi is None else hi)
    return (x - lo) / (hi - lo)


def time_constants(A, rate=RATE):
    """Time constants of a dynamics matrix, |1/log|lambda|| / rate, as the sample code
    (Methods, equation 5), sorted from longest."""
    w = np.linalg.eigvals(A)
    return np.sort(np.abs(1 / np.log(np.abs(w))) / rate)[::-1]
