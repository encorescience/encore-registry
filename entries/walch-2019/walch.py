"""Loading, features and classifier evaluation for Walch et al. (2019) on PhysioNet sleep-accel 1.0.0.

The methods follow the paper's code, https://github.com/ojwalch/sleep_classifiers at commit 7f2b521
(2019-08-20), which the claims file names as the code nearest to publication. Each function says
which file of that commit it follows. Where a parameter comes from elsewhere, the docstring says so:
the claims file's opening comment or a claim's criterion, a passage of the paper, an assumption, or
a standard choice for a detail that cannot change a result.

Data are streamed from https://physionet.org/files/sleep-accel/1.0.0/ and each file read whole is
checked against the version's SHA256SUMS.txt.
"""

import hashlib
import io

import fsspec
import numpy as np
import pandas as pd
from scipy.signal import butter, filtfilt

VERSION = "1.0.0"
BASE = f"https://physionet.org/files/sleep-accel/{VERSION}/"
SHA256SUMS_SHA = "a227a4b611b044fe1d2a3498fdff560f4071ce5895d744d5b1f60a3ad784fa71"  # target list, "checksums"

EPOCH = 30  # s; Methods, Feature and algorithm selection ("30-second epoch")
WINDOW = 10 * 30 - 15  # s either side of the epoch; activity_count_feature_service.py (Methods: "local window of 10 minutes")
LOWER_BOUND = -0.2  # clock proxy floor; constants.py

# Subject order of subject_builder.py at 7f2b521.
SUBJECTS = ["3509524", "5132496", "1066528", "5498603", "2638030", "2598705", "5383425", "1455390",
            "4018081", "9961348", "1449548", "8258170", "781756", "9106476", "8686948", "8530312",
            "3997827", "4314139", "1818471", "4426783", "8173033", "7749105", "5797046", "759667",
            "8000685", "6220552", "844359", "9618981", "1360686", "46343", "8692923"]

FEATURE_SETS = {"motion": ["count"], "HR": ["hr"], "motion HR": ["count", "hr"],
                "motion HR clock": ["count", "hr", "clock"]}
# The cosine time feature (build_cosine), the code's default at HEAD, in place of the clock proxy: a variant only.
VARIANT_SETS = {"motion HR cosine": ["count", "hr", "cosine"]}


# ---------------------------------------------------------------- reading

def read_bytes(path):
    with fsspec.open(BASE + path, block_size=2**20) as f:
        return f.read()


def checksums():
    """The version's SHA256SUMS.txt as {path: sha256}, itself checked against the target list."""
    raw = read_bytes("SHA256SUMS.txt")
    assert hashlib.sha256(raw).hexdigest() == SHA256SUMS_SHA, "SHA256SUMS.txt differs from the target list"
    out = {}
    for line in raw.decode().splitlines():
        sha, path = line.split(maxsplit=1)
        out[path.strip()] = sha
    return out


def read_checked(path, sums, **kw):
    """Read one file whole, check its SHA-256, and parse it with pandas. Returns (array, sha256)."""
    raw = read_bytes(path)
    sha = hashlib.sha256(raw).hexdigest()
    if sha != sums[path]:
        raise ValueError(f"SHA-256 mismatch for {path}")
    return pd.read_csv(io.BytesIO(raw), header=None, **kw).values, sha


def remove_repeats(a):
    """utils.remove_repeats: unique rows, sorted by time."""
    a = np.unique(a, axis=0)
    return a[np.argsort(a[:, 0], kind="stable")]


# ---------------------------------------------------------------- activity counts

def max2epochs(data, fs, epoch):
    """te Lindert max2epochs, as ported in activity_count_service.py (commit 4722ecc on)."""
    data = np.abs(data.ravel())
    seconds = int(np.floor(len(data) / fs))
    data = data[: seconds * fs].reshape(fs, seconds, order="F").max(0)
    n = int(np.floor(len(data) / epoch))
    return data[: n * epoch].reshape(epoch, n, order="F").sum(0)


def activity_counts(motion):
    """Counts from the z axis (make_counts.m at 7f2b521; Python port from 4722ecc on).

    Resample to 50 Hz, band-pass 3 to 11 Hz (5th order Butterworth, filtfilt), rectify, bin into
    128 bins on 0 to 5 g, sum per-second maxima over 15 s epochs, (counts - 18) * 3.07, floor at 0.
    Paper: Methods, Motion feature ("converted our raw acceleration data to activity counts using
    MATLAB code ... of te Lindert and colleagues").
    """
    fs = 50
    t = np.arange(motion[:, 0].min(), motion[:, 0].max(), 1.0 / fs)
    z = np.interp(t, motion[:, 0], motion[:, 3])
    b, a = butter(5, [3 / (fs / 2), 11 / (fs / 2)], "bandpass")
    zf = np.abs(filtfilt(b, a, z))
    binned = np.digitize(zf, np.linspace(0, 5, 129))
    counts = (max2epochs(binned, fs, 15) - 18) * 3.07
    counts[counts < 0] = 0
    tc = np.linspace(motion[:, 0].min(), motion[:, 0].max(), len(counts))
    return np.column_stack([tc, counts])


# ---------------------------------------------------------------- feature kernels (utils.py)

def smooth_gauss(y):
    """utils.smooth_gauss: weighted mean with a Gaussian of sigma 50 s centred on the window."""
    n = len(y)
    mu = int(n / 2.0)
    box = np.exp(-0.5 * ((np.arange(n) - mu) / 50.0) ** 2)
    return np.sum(box / box.sum() * y)


def convolve_with_dog(y, box_pts):
    """utils.convolve_with_dog: difference of Gaussians (sigma 120 s and 600 s, second scaled by 0.75)
    over a kernel of box_pts samples, after subtracting the mean, with reflected padding."""
    y = y - np.mean(y)
    ind = np.arange(box_pts)
    mu = int(box_pts / 2.0)
    box = np.exp(-0.5 * ((ind - mu) / 120.0) ** 2) - 0.75 * np.exp(-0.5 * ((ind - mu) / 600.0) ** 2)
    y = np.insert(y, 0, np.flip(y[0:int(box_pts / 2)]))
    y = np.insert(y, len(y) - 1, np.flip(y[int(-box_pts / 2):]))
    return np.convolve(y, box, mode="valid")


# ---------------------------------------------------------------- circadian clock proxy

def circadian_model(light_t, light_a, dur, tau=24.2, dt=0.1, y0=(0.0, 0.0, 0.0)):
    """circadianModel.m ('simple', Forger 1999) integrated with fixed-step RK4 (ode4.m), dt 0.1 h.

    The light at time t is the last light value whose time is before t (find(u.time < t, 1, 'last')),
    0 before the first. The MATLAB code starts from random initial conditions and simulates 60 days
    so that they do not matter; a fixed start is used here (standard choice; checked in the notebook).
    """
    G, k, mu, b = 19.875, 0.55, 0.23, 0.013
    w2 = (24 / (0.99669 * tau)) ** 2

    def alpha(t):
        i = np.searchsorted(light_t, t, side="left") - 1
        return light_a[i] if i >= 0 else 0.0

    def f(t, y):
        x, xc, n = y
        al = alpha(t)
        B = G * (1 - n) * al * (1 - 0.4 * x) * (1 - 0.4 * xc)
        return np.array([np.pi / 12 * (xc + B),
                         np.pi / 12 * (mu * (xc - 4 * xc ** 3 / 3) - x * (w2 + k * B)),
                         60 * (al * (1 - n) - b * n)])

    tc = np.arange(0, dur + 1e-9, dt)
    y = np.zeros((len(tc), 3))
    y[0] = y0
    for i in range(len(tc) - 1):
        h = tc[i + 1] - tc[i]
        t, yi = tc[i], y[i]
        k1 = f(t, yi)
        k2 = f(t + h / 2, yi + h / 2 * k1)
        k3 = f(t + h / 2, yi + h / 2 * k2)
        k4 = f(t + h, yi + h * k3)
        y[i + 1] = yi + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return tc, y


def steps2light(steps, start_hour, dt):
    """steps2light.m: bins with at least 20 steps get 50 lux (before 07:00 or after 22:00), 1000 lux
    (10:00 to 16:00) or 500 lux (otherwise); bins with fewer get 0. The hour of bin i (from 1) is
    start_hour + i*dt/3600, as in the MATLAB loop. Paper: Methods, "Clock proxy" and time-based feature."""
    out = np.zeros(len(steps))
    for i in range(1, len(steps) + 1):
        h = np.mod(start_hour + i * dt / 3600, 24)
        value = 500
        if 10 < h < 16:
            value = 1000
        if h < 7 or h > 22:
            value = 50
        s = steps[i - 1] if steps[i - 1] >= 20 else 0
        out[i - 1] = value * np.sign(s)
    return out


def lux2alpha(lux):
    """lux2alpha.m."""
    return 0.16 * (lux ** 0.6 / 9500 ** 0.6)


def clock_proxy_series(steps, psg_times, psg_start_hour):
    """runCircadianModel.m: the circadian model driven by each subject's average day of steps.

    The files give times in seconds from the start of the PSG, not UNIX time, so the clock time of
    day that steps2light needs is not in the dataset. psg_start_hour is the assumed local clock time
    of the first PSG epoch (an assumption; the paper says only that lights out was "at the time of
    habitual bedtime", Methods, Laboratory PSG). Times are shifted so that a day starts at local
    midnight, which takes the place of the code's America/New_York conversion.
    Returns an array (time, x, xc) every 30 s over the 9 h from the start of the cropped PSG.
    """
    spd, dt = 86400.0, 600.0
    max_days, buffer_days, sim_days = 5, 3, 60
    st = steps.astype(float)  # cleanStepsData drops UNIX time 0 and converts ms; neither applies to these files
    st = st[np.argsort(st[:, 0], kind="stable")]
    t0 = psg_start_hour * 3600.0  # clock seconds of relative time 0
    st[:, 0] += t0
    score_t = psg_times + t0
    dur = (st[:, 0].max() - st[:, 0].min()) / spd
    if dur > max_days:
        dur = max_days
    else:
        base = st[:, 0].max() - max_days * spd
        pad = [[base, np.interp(base + max_days * spd - spd, st[:, 0], st[:, 1])]]
        p, cum = base, 0.0
        while p < st[:, 0].min():
            cum += dt
            p = base + cum
            pad.append([p, np.interp(base + np.mod(cum, spd) + max_days * spd - spd, st[:, 0], st[:, 1])])
        st = np.vstack([np.array(pad), st])
        dur = (st[:, 0].max() - st[:, 0].min()) / spd
    nbins = int(spd / dt)
    avg = np.zeros(nbins)
    cnt = np.zeros(nbins)
    crop_start = st[:, 0].max() - spd * np.floor(dur)
    end_light = st[:, 0].max() - dt / 2
    end_ts = st[:, 0].max() + buffer_days * spd
    if score_t.max() < st[:, 0].max():
        end_ts = score_t.max() + buffer_days * spd
        end_light = score_t.max() - dt / 2
        crop_start = score_t.max() - spd * np.floor(dur)
    for bi, t in enumerate(np.arange(crop_start + dt / 2, end_light + 1e-6, dt)):
        j = bi % nbins
        sel = (st[:, 0] >= t - dt / 2) & (st[:, 0] < t + dt / 2)
        avg[j] += st[sel, 1].sum()
        cnt[j] += 1
    avg = avg / cnt
    start_hour = np.mod(crop_start, spd) / 3600.0
    light = lux2alpha(np.tile(steps2light(avg, start_hour, dt), sim_days))
    ts = np.arange(end_ts - sim_days * spd + dt, end_ts + 1e-6, dt)[: len(light)]
    light = light[: len(ts)]
    light[ts > score_t.min()] = 0  # in the laboratory dark from PSG start (numHoursInDark = 0)
    keep = ts <= 10 * 3600 + score_t.min()
    ts, light = ts[keep], light[keep]
    th = (ts - ts.min()) / 3600.0
    tc, y = circadian_model(th, light, th.max())
    tout = np.arange(score_t.min(), score_t.min() + 9 * 3600 + 1e-6, 30.0)
    tsec = tc * 3600 + ts.min()
    x = np.interp(tout, tsec, y[:, 0])
    xc = np.interp(tout, tsec, y[:, 1])
    return np.column_stack([tout - t0, x, xc])


def clock_feature(series, epoch_times):
    """time_based_feature_service.build_circadian_model_from_raw: x at each epoch, minus x at the
    first valid epoch, divided by the minimum of (x - first) over the 9 h output, floored at -0.2."""
    first = np.interp(epoch_times[0], series[:, 0], series[:, 1])
    vals = np.interp(epoch_times, series[:, 0], series[:, 1])
    v = (vals - first) / np.min(series[:, 1] - first)
    return np.maximum(v, LOWER_BOUND)


def cosine_feature(epoch_times):
    """time_based_feature_service.build_cosine: -cos(2 pi (t - t_first - 5 h) / 24 h). A variant only."""
    t = epoch_times - epoch_times[0]
    return -np.cos((t - 5 * 3600) * 2 * np.pi / 86400)


# ---------------------------------------------------------------- one subject

def window_indices(grid, t):
    """Samples of a 1 s grid strictly inside (t - 285, t + 30 + 285); get_window at 7f2b521."""
    lo = np.searchsorted(grid, t - WINDOW, side="right")
    hi = np.searchsorted(grid, t + EPOCH + WINDOW, side="left")
    return slice(lo, hi)


def build_subject(sid, sums, psg_start_hours=(23.0,)):
    """Read one subject's four files and compute the paper's features for each valid epoch.

    Follows raw_data_processor.py and feature_builder.py at 7f2b521: labels are read as in
    psg_service.read_precleaned (the first row's time, then 30 s per row); motion and heart rate
    have repeated rows removed; all three are cropped to the interval common to the three; an epoch
    is valid when it is scored and has at least one motion and one heart rate sample.
    Returns a dict of arrays and summary values.
    """
    lab, sha_l = read_checked(f"labels/{sid}_labeled_sleep.txt", sums, sep=" ")
    hr, sha_h = read_checked(f"heart_rate/{sid}_heartrate.txt", sums, sep=",")
    steps, sha_s = read_checked(f"steps/{sid}_steps.txt", sums, sep=",")
    mot, sha_m = read_checked(f"motion/{sid}_acceleration.txt", sums, sep=" ")
    raw_motion = dict(n=len(mot), t0=mot[:, 0].min(), t1=mot[:, 0].max(),
                      dt_median=float(np.median(np.diff(np.sort(mot[:, 0])))),
                      amax=float(np.abs(mot[:, 1:]).max()), n_unsorted=int((np.diff(mot[:, 0]) < 0).sum()))
    mot = remove_repeats(mot)
    raw_motion["n_unique"] = len(mot)
    hr_raw_n = len(hr)
    hr = remove_repeats(hr)

    psg_t = lab[0, 0] + EPOCH * np.arange(len(lab))
    psg_s = lab[:, 1].astype(int)
    psg_s[psg_s == 6] = -1  # psg_converter: 6 is unscored; none appear in 1.0.0
    start = max(psg_t.min(), mot[:, 0].min(), hr[:, 0].min())
    end = min(psg_t.max(), mot[:, 0].max(), hr[:, 0].max())
    keep = (psg_t >= start) & (psg_t < end)
    cpsg_t, cpsg_s = psg_t[keep], psg_s[keep]
    mot = mot[(mot[:, 0] >= start) & (mot[:, 0] < end)]
    hr = hr[(hr[:, 0] >= start) & (hr[:, 0] < end)]

    counts = activity_counts(mot)

    t_first = cpsg_t[0]
    floor = lambda ts: set(ts - np.mod(ts - t_first, EPOCH))
    m_ep, h_ep = floor(mot[:, 0]), floor(hr[:, 0])
    valid = np.array([(t in m_ep) and (t in h_ep) and s != -1 for t, s in zip(cpsg_t, cpsg_s)])
    ep_t = cpsg_t[valid]
    labels = np.interp(ep_t, cpsg_t, cpsg_s)

    cgrid = np.arange(counts[:, 0].min(), counts[:, 0].max(), 1)
    cint = np.interp(cgrid, counts[:, 0], counts[:, 1])
    count_f = np.array([smooth_gauss(cint[window_indices(cgrid, t)]) for t in ep_t])

    hgrid = np.arange(hr[:, 0].min(), hr[:, 0].max(), 1)
    hint = np.interp(hgrid, hr[:, 0], hr[:, 1])
    hint = convolve_with_dog(hint, WINDOW)
    hint = hint / np.percentile(np.abs(hint), 90)
    hr_f = np.array([np.std(hint[window_indices(hgrid, t)]) for t in ep_t])

    clocks = {}
    for h in psg_start_hours:
        series = clock_proxy_series(steps, cpsg_t, h)
        clocks[h] = clock_feature(series, ep_t)

    return dict(sid=sid, sha={"labels": sha_l, "heart_rate": sha_h, "steps": sha_s, "motion": sha_m},
                psg_t=psg_t, psg_s=psg_s, cpsg_t=cpsg_t, cpsg_s=cpsg_s, ep_t=ep_t, labels=labels,
                count=count_f, hr=hr_f, clock=clocks[psg_start_hours[0]], clocks=clocks,
                cosine=cosine_feature(ep_t), steps=steps, raw_motion=raw_motion,
                hr_n=hr_raw_n, hr_unique=len(hr), hr_range=(hr[:, 1].min(), hr[:, 1].max()),
                hr_dt_median=float(np.median(np.diff(hr[:, 0]))), crop=(start, end),
                counts_range=(counts[:, 1].min(), counts[:, 1].max()))


# ---------------------------------------------------------------- labels and sleep metrics

def sleep_wake(stage):
    """sleep_labeler.label_sleep_wake: sleep is any stage above wake."""
    return (np.asarray(stage) > 0).astype(int)


def three_class(stage):
    """sleep_labeler.label_three_class: 0 wake, 2 REM (stage 5), 1 NREM (stages 1 to 4)."""
    s = np.asarray(stage)
    return np.where(s == 0, 0, np.where(s == 5, 2, 1))


def sleep_metrics(tc):
    """sleep_metrics_calculator.py on three-class labels: minutes of TST, TIB, SOL, WASO, REM, NREM, and SE (%)."""
    tc = np.asarray(tc)
    sleep_idx = np.where(tc > 0)[0]
    half = EPOCH / 60
    tst = len(sleep_idx) * half
    if len(sleep_idx):
        sol = sleep_idx.min() * half
        waso = np.sum(np.where(tc == 0)[0] > sleep_idx.min()) * half
    else:
        sol = waso = len(tc) * half
    return dict(TST=tst, TIB=len(tc) * half, SOL=sol, WASO=waso, SE=100 * len(sleep_idx) / len(tc),
                REM=np.sum(tc == 2) * half, NREM=np.sum(tc == 1) * half)


# ---------------------------------------------------------------- classifiers

class OvRLogistic:
    """Logistic regression as scikit-learn 0.20 fitted it for three classes with liblinear and
    multi_class='auto': one binary l1/l2 model per class, each sample weighted by the balanced
    weight of its own class, probabilities the per-class sigmoids divided by their sum. Recent
    scikit-learn refuses liblinear for three classes, so the scheme is written out here."""

    def __init__(self, C=1.0, l1_ratio=1.0, class_weight=None):
        self.C, self.l1_ratio, self.class_weight = C, l1_ratio, class_weight

    def get_params(self, deep=True):
        return dict(C=self.C, l1_ratio=self.l1_ratio, class_weight=self.class_weight)

    def set_params(self, **p):
        for k, v in p.items():
            setattr(self, k, v)
        return self

    def __sklearn_tags__(self):
        from sklearn.utils import Tags, ClassifierTags, TargetTags, InputTags
        return Tags(estimator_type="classifier", target_tags=TargetTags(required=True),
                    classifier_tags=ClassifierTags(), input_tags=InputTags())

    def fit(self, X, y):
        from sklearn.linear_model import LogisticRegression
        self.classes_ = np.unique(y)
        w = np.ones(len(y)) if self.class_weight is None else np.array([self.class_weight[int(c)] for c in y])
        self.models_ = [LogisticRegression(solver="liblinear", C=self.C, l1_ratio=self.l1_ratio)
                        .fit(X, (y == c).astype(int), sample_weight=w) for c in self.classes_]
        return self

    def predict_proba(self, X):
        p = np.column_stack([m.predict_proba(X)[:, 1] for m in self.models_])
        return p / p.sum(axis=1, keepdims=True)

    def predict(self, X):
        return self.classes_[np.argmax(self.predict_proba(X), axis=1)]


def make_classifier(name, seed, task="sw"):
    """utils.get_classifiers at 7f2b521 with the grid of parameter_search.py.

    seed fixes the random state of the random forest and the neural net (the code sets none); it is
    drawn from the claim's generator. scikit-learn 1.9 replaces `penalty` by `l1_ratio` (0 is l2,
    1 is l1), so the logistic regression grid over penalty l1 and l2 is a grid over l1_ratio 1 and 0.
    """
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.linear_model import LogisticRegression
    from sklearn.neighbors import KNeighborsClassifier
    from sklearn.neural_network import MLPClassifier
    if name == "logistic regression" and task != "sw":
        return OvRLogistic(), {"C": [0.001, 0.01, 0.1, 1, 10, 100], "l1_ratio": [1.0, 0.0]}, True
    if name == "logistic regression":
        return (LogisticRegression(solver="liblinear", l1_ratio=1.0),
                {"C": [0.001, 0.01, 0.1, 1, 10, 100], "l1_ratio": [1.0, 0.0]}, True)
    if name == "k-nearest neighbors":
        return KNeighborsClassifier(weights="distance"), {"n_neighbors": [500, 1000]}, False
    if name == "random forest":
        return (RandomForestClassifier(n_estimators=100, max_features=1.0, max_depth=10, min_samples_split=10,
                                       min_samples_leaf=32, bootstrap=True, random_state=seed, n_jobs=1),
                {"max_depth": [10, 50, 100]}, True)
    if name == "neural net":
        return (MLPClassifier(activation="relu", hidden_layer_sizes=(15, 15, 15), max_iter=1000, alpha=0.01,
                              solver="lbfgs", random_state=seed),
                {"alpha": [0.1, 0.0001]}, False)
    raise ValueError(name)


CLASSIFIERS = ["logistic regression", "k-nearest neighbors", "random forest", "neural net"]


def class_weights(y):
    """classifier_service.get_class_weights: 'balanced' weights from the training labels. Only the
    logistic regression and random forest use them (scikit-learn's kNN and MLP take none)."""
    classes = np.unique(y)
    w = len(y) / (len(classes) * np.array([np.sum(y == c) for c in classes]))
    return {int(c): float(v) for c, v in zip(classes, w)}


def train(name, X, y, scoring, seed, task="sw"):
    """classifier_service.train_classifier: 3-fold grid search on the training set (ROC AUC for
    sleep/wake, log loss for three classes), then a fit on the whole training set. The grid search's
    own refit, which the code discards, is skipped; the model is the same."""
    import warnings
    from sklearn.model_selection import GridSearchCV
    clf, grid, weighted = make_classifier(name, seed, task)
    if weighted:
        clf.set_params(class_weight=class_weights(y))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        gs = GridSearchCV(clf, grid, scoring=scoring, cv=3, refit=False)  # the code's refit was discarded
        gs.fit(X, y)
        clf.set_params(**gs.best_params_)
        clf.fit(X, y)
    return clf, gs.best_params_


def stack(subjects, ids, features, labeler):
    X = np.vstack([np.column_stack([subjects[s][f] for f in features]) for s in ids])
    y = np.concatenate([labeler(subjects[s]["labels"]) for s in ids])
    return X, y


def mc_splits(rng, n_splits, ids=SUBJECTS, test_fraction=0.3):
    """train_test_splitter.by_fraction: shuffle the subjects, hold out round(0.3 * 31) = 9 for testing."""
    n_test = int(np.round(test_fraction * len(ids)))
    out = []
    for _ in range(n_splits):
        perm = list(rng.permutation(ids))
        out.append((perm[n_test:], perm[:n_test]))
    return out


# ---------------------------------------------------------------- sleep/wake performance

def sw_at_threshold(y, p_sleep, threshold):
    """performance_builder.build_with_sleep_threshold: sleep when p(sleep) >= threshold."""
    from sklearn.metrics import cohen_kappa_score, roc_auc_score
    pred = (p_sleep >= threshold).astype(int)
    wake, sleep = y == 0, y == 1
    return dict(accuracy=np.mean(pred == y), wake_correct=np.mean(pred[wake] == 0),
                sleep_correct=np.mean(pred[sleep] == 1), kappa=cohen_kappa_score(y, pred),
                auc=roc_auc_score(y, p_sleep))


def sw_at_tpr(y, p_sleep, tpr):
    """performance_builder.build_with_true_positive_rate_threshold: the threshold interpolated on the
    ROC (drop_intermediate=False) at the target fraction of sleep correct."""
    from sklearn.metrics import roc_curve
    fpr, tprs, thr = roc_curve(y, p_sleep, pos_label=1, drop_intermediate=False)
    thr = thr.copy()
    thr[0] = thr[1] + 1  # scikit-learn 0.20 put max + 1 here; recent versions put inf
    return sw_at_threshold(y, p_sleep, np.interp(tpr, tprs, thr))


TPRS = [0.8, 0.9, 0.93, 0.95]


# ---------------------------------------------------------------- three-class performance

def kappa(a, b):
    """Cohen's kappa of two label vectors, as sklearn.metrics.cohen_kappa_score (unweighted), in numpy."""
    a, b = np.asarray(a), np.asarray(b)
    labels = np.union1d(a, b)
    pa = np.array([np.mean(a == c) for c in labels])
    pb = np.array([np.mean(b == c) for c in labels])
    pe = np.sum(pa * pb)
    return (np.mean(a == b) - pe) / (1 - pe)


def three_class_search(y, prob, goals=None):
    """curve_performance_builder.build_three_class_roc_with_binary_search at 7f2b521, for one split.

    For each target fraction of wake scored as sleep (0 to 0.95 in steps of 0.05), a binary search on
    the wake threshold, then up to 15 steps of a binary search on the REM threshold to balance NREM
    and REM accuracy (tolerance 0.01). Returns the grid, the per-target NREM, REM and sleep accuracies
    (with a leading 0 point as in the code), best accuracy and its kappa, and NREM and REM correct
    interpolated at 0.4 wake scored as sleep (wake correct 0.6). As in the code, a target the wake
    search does not reach within 50 steps is left out; `n_converged` counts those reached.
    """
    goals = np.arange(20) / 20.0 if goals is None else goals
    tw, tn, tr = np.where(y == 0)[0], np.where(y == 1)[0], np.where(y == 2)[0]
    ws, sa, na, ra, accs, kaps = [], [], [], [], [], []
    for goal in goals:
        frac, count = -1.0, 0
        thr, delta = 0.5, 0.25
        while (frac < goal - 0.001 or frac >= goal + 0.001) and count < 50:
            if count > 0:
                if frac < goal - 0.001:
                    thr -= delta
                    delta /= 2
                if frac >= goal + 0.001:
                    thr += delta
                    delta /= 2
            if goal == 1:
                thr = 0.0
            if goal == 0:
                thr = 1.0
            psi = np.where(1 - prob[:, 0] >= thr)[0]
            pred = np.zeros(len(y))
            pred[psi] = 1
            frac = 1.0 - (len(tw) - np.count_nonzero(pred[tw])) / len(tw)
            count += 1
        if count < 50:
            diff, best, kbest = 2.0, -1.0, -1.0
            c, rthr, rdelta = 0, 0.5, 0.5
            nacc = racc = sacc = 0.0
            while c < 15 and diff > 1e-2:
                c += 1
                pred[psi] = np.where(prob[psi, 2] > rthr, 2, 1)
                acc = np.mean(pred == y)
                kap = kappa(pred, y)
                if acc > best:
                    best, kbest = acc, kap
                cn = np.sum(pred[tn] == 1)
                cr = np.sum(pred[tr] == 2)
                nacc = cn / len(tn)
                racc = cr / len(tr) if len(tr) else 0.0
                sacc = (cn + cr) / (len(tn) + len(tr))
                diff = abs(nacc - racc)
                if racc < nacc:
                    rthr -= rdelta / 2
                else:
                    rthr += rdelta / 2
                rdelta /= 2
            ws.append(frac); sa.append(sacc); na.append(nacc); ra.append(racc)
            accs.append(best); kaps.append(kbest)
    ws, sa, na, ra = (np.insert(np.array(v), 0, 0) for v in (ws, sa, na, ra))
    i = int(np.argmax(accs))
    return dict(goals=goals, nrem_curve=np.interp(goals, ws, na), rem_curve=np.interp(goals, ws, ra),
                sleep_curve=np.interp(goals, ws, sa), accuracy=accs[i], kappa=kaps[i],
                nrem_correct=np.interp(0.4, ws, na), rem_correct=np.interp(0.4, ws, ra),
                n_targets=len(goals), n_converged=len(accs))


# ---------------------------------------------------------------- one split

def three_class_labels(prob, wake_threshold, rem_threshold):
    """performance_builder.apply_threshold_three_class: wake when p(wake) >= the wake threshold,
    otherwise REM when p(REM) >= the REM threshold, otherwise NREM."""
    return np.where(prob[:, 0] >= wake_threshold, 0, np.where(prob[:, 2] >= rem_threshold, 2, 1))


def run_split(subjects, train_ids, test_ids, name, fset, task, seed):
    """Train on train_ids and return the test labels and class probabilities."""
    labeler = sleep_wake if task == "sw" else three_class
    scoring = "roc_auc" if task == "sw" else "neg_log_loss"
    features = {**FEATURE_SETS, **VARIANT_SETS}[fset]
    Xtr, ytr = stack(subjects, train_ids, features, labeler)
    Xte, yte = stack(subjects, test_ids, features, labeler)
    clf, params = train(name, Xtr, ytr, scoring, seed, task)
    if hasattr(clf, "coef_"):  # logistic regression: the fitted coefficients, in the order of the features
        params = {**params, "coef": [float(v) for v in clf.coef_.ravel()]}
    return yte, clf.predict_proba(Xte), params


# ---------------------------------------------------------------- whole dataset and parallel runs

def load_all(psg_start_hours=(23.0,)):
    """Every subject's features, and the SHA-256 of each file read (all checked against SHA256SUMS.txt)."""
    sums = checksums()
    subjects = {}
    for sid in SUBJECTS:
        s = build_subject(sid, sums, psg_start_hours)
        del s["steps"]
        subjects[sid] = s
    return subjects, sums


def _job(args):
    subjects, train_ids, test_ids, name, fset, task, seed = args
    y, p, params = run_split(subjects, train_ids, test_ids, name, fset, task, seed)
    return y, p.astype(np.float32), params


def run_many(subjects, jobs, n_jobs=4):
    """Run (train_ids, test_ids, classifier, feature set, task, seed) jobs on n_jobs processes, each
    with one linear-algebra thread. Returns the list of (labels, probabilities, chosen parameters)."""
    from joblib import Parallel, delayed
    from threadpoolctl import threadpool_limits

    def one(job):
        with threadpool_limits(1):
            return _job((subjects, *job))
    return Parallel(n_jobs=n_jobs, backend="loky")(delayed(one)(j) for j in jobs)


def split_seeds(claim_seed, n):
    """Random states for the classifiers of n splits: the claim's second generator (seed + 1)."""
    return [int(v) for v in np.random.default_rng(claim_seed + 1).integers(0, 2**31 - 1, size=n)]
