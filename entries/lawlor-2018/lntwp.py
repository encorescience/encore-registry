"""Loading and model fitting for Lawlor et al. (2018), LNP+DTW models, on CRCNS pmd-1.

A Python port of the parts of the paper's code (github.com/pnlawlor/LNTWP at commit
0c0bc457a9bc623f43ec5a57358a4381aa3970ac, "the code") and of the dataset's own scripts
(visualize_data.m, remove_duplicate_neurons.m in data_and_scripts.tar.gz) that the claims need.

Where each parameter comes from:
- Reach windows (Data_win): visualize_data.m, part 1, of the dataset, with save_data on:
  movement onset is the first bin at least 100 ms after the target bin whose speed exceeds the
  threshold (8 cm/s; Methods, "Data acquisition and processing", paragraph 2), the reach is
  dropped when more than half of the 11 speed differences from onset to onset + 100 ms are
  negative, or when the largest speed in that span is under 12 cm/s (min_speed = 12; Methods,
  same paragraph: "minimum peak speed of 12 cm/s"), and spikes are kept from 600 ms before to
  400 ms after onset. The code's load_data.m reads such files (thresholds/MM_S1_8cms.mat).
- Unit selection: load_data.m (remove_duplicate_neurons, |r| > 0.4 on the Data_win spike
  counts, the lower-rate unit of each pair dropped) then initialize.m (mean rate in the
  trimmed window above FR_thresh = 2 spikes/s * dt). Claim units-after-exclusion.
- Analysis window 400 ms before to 200 ms after onset (Methods, "LNP: Temporal response
  parameterization"; initialize.m trim_times = [0.4, 0.2]).
- Basis functions and their shifts: TW_define_filters.m (model_num 8, 10, 11) and
  TW_define_filters2.m with getBasis/makeRaisedCosBasis (spike history). The claims file
  follows the Methods where the Methods and code differ on widths; see `movement_widths` and
  `sh_basis` (claims file header, point 2).
- GLM: lassoglm with alpha = 0.01 and lambda = 0.05 (main.m; Supplementary Methods, "Parameter
  selection"), objective (1/N) Deviance + lambda * P_alpha (Supplementary Eqns. 16 and 17),
  fitted here with glum, whose objective is Deviance / (2N) + a * P, so a = lambda / 2.
  Predictors standardized (stdize in fit_model.m; lassoglm standardizes by default).
- Cross validation: 2 folds of alternating reaches (misc/cvpartition_trialwise.m; Supplementary
  Methods, "Cross validation"); DTW with 10 neuron folds, neurons sorted by mean count and dealt
  in turn (dtw/align_signals_trialwise_WV.m, WV_partition).
- DTW: model time advances 0, 1 or 2 bins per spike-time bin (Methods, "DTW: Priors"); prior
  [up 2, diagonal, over 1] uniform (main.m transition_priors); cost is the summed Poisson log
  likelihood of the training neurons (dtw/align_signals_mult_nrn.m); the path starts at (1, 1)
  and ends at (T, T); ties go to the larger step, as in the code's order of candidates.
- Alternation: stop when |dLL| / min(|LL0|, |LL1|) < 1e-4 or after 10 iterations, LL being the
  mean held-out Poisson log likelihood (fit_model.m, main.m).
- Relative pseudo-R2 and pseudo-R2: misc/compute_rel_pseudo_R2.m, misc/compute_pseudo_R2.m.
- Bootstrap: Matlab bootci default (bias corrected and accelerated), 1000 resamples of bins
  (main.m, num_bs = 1000). Percentiles use the midpoint rule of Matlab's prctile.
"""
import hashlib
import io
import tarfile

import numpy as np
import scipy.io as sio
from scipy.signal import lfilter
from scipy.stats import norm

DATASET = "crcns:pmd-1/unversioned"  # CRCNS data sets are not versioned (docs/archives/crcns.md)
URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pmd-1/live/data_and_scripts.tar.gz"


# ----------------------------------------------------------------------------- loading

class _HashingReader(io.RawIOBase):
    """Wraps a stream and keeps the MD5 of every byte read through it."""

    def __init__(self, f):
        self.f = f
        self.md5 = hashlib.md5()
        self.n = 0

    def readable(self):
        return True

    def readinto(self, b):
        data = self.f.read(len(b))
        n = len(data)
        b[:n] = data
        self.md5.update(data)
        self.n += n
        return n


def stream_archive(want=lambda name: "/processed/" in name and name.endswith(".mat")):
    """Stream the data set's tar.gz once from S3 and return ({member: bytes}, md5, size).

    Nothing is written to disk; the members wanted are kept in memory. The MD5 is of the whole
    compressed file, to compare with checksums.md5.
    """
    import fsspec

    out = {}
    with fsspec.open(URL, block_size=2**22).open() as f:
        hr = _HashingReader(f)
        buf = io.BufferedReader(hr, buffer_size=2**22)
        with tarfile.open(fileobj=buf, mode="r|gz") as tf:
            names = []
            for m in tf:
                names.append((m.name, m.size))
                if m.isfile() and "/._" not in m.name and want(m.name):
                    out[m.name] = tf.extractfile(m).read()
        while buf.read(2**22):  # read to the end so that the MD5 covers the whole file
            pass
    return out, hr.md5.hexdigest(), hr.n, names


def load_mat(b):
    return sio.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)


def mround(x):
    """Matlab round (half away from zero)."""
    x = np.asarray(x, dtype=float)
    return np.sign(x) * np.floor(np.abs(x) + 0.5)


# ----------------------------------------------------------------------------- reach windows

def make_data_win(D, dt=0.01, thresh_speed=8.0, min_speed=12.0, window=(-0.6, 0.4),
                  min_rxn_time=0.1, wind_acc=0.1, wind_acc_tol=0.5, quality=True):
    """Port of visualize_data.m part 1 (save_data = 1, all reaches, all directions).

    Returns a dict of lists, one entry per kept reach, and the index of each kept reach in the
    processed file (0-based).
    """
    tw = np.arange(int(mround(window[0] / dt)), int(mround(window[1] / dt)) + 1)
    out = dict(spikes=[], onset=[], kin=[], dir=[], dir_num=[], src=[], speed=[], end_bin=[])
    nr = len(D.kinematics)
    for r in range(nr):
        kin = np.asarray(D.kinematics[r], float)
        speed = np.hypot(kin[:, 2], kin[:, 3])
        if not np.any(speed > thresh_speed):
            continue
        idx_t = int(np.flatnonzero(np.asarray(D.target_on[r]))[0])
        idx_possible = idx_t + int(np.ceil(min_rxn_time / dt))
        cross = (speed > thresh_speed) & (np.arange(len(speed)) >= idx_possible)
        if not cross.any():
            continue
        b = int(np.flatnonzero(cross)[0])
        sw = speed[b: b + int(mround(wind_acc / dt)) + 1]
        if quality:
            if np.sum(np.diff(sw) < 0) / len(sw) > wind_acc_tol:
                continue
            if sw.max() < min_speed:
                continue
        t = tw + b
        t = t[(t >= 0) & (t < len(speed))]
        spk = np.asarray(D.neural_data_PMd[r], float)[:, t].T  # bins x neurons
        out["spikes"].append(spk)
        out["onset"].append(int(np.flatnonzero(t == b)[0]))
        out["kin"].append(kin[t, :6])
        d = float(D.reach_dir[r])
        out["dir"].append(d)
        out["dir_num"].append(int(mround(d / (np.pi / 8))))
        out["src"].append(r)
        out["speed"].append(speed)
        out["end_bin"].append(b)
    return out


def methods_reach_rules(dw, thresh_speed=8.0, min_peak=12.0):
    """Reading (i) of the claims file for the reach exclusions of the Methods ("Data acquisition
    and processing", paragraph 2: "minimum peak speed of 12 cm/s", "excluded reaches with
    multiple speed peaks"), which the paper does not define further. Here (an assumption) the
    reach is the excursion of hand speed above the onset threshold that starts at onset and
    ends when speed next falls to the threshold or below; it is kept when its peak speed is at
    least 12 cm/s and it has exactly one local maximum. Apply to a Data_win built with
    quality=False. Returns the subset."""
    keep = []
    for k, (sp, b) in enumerate(zip(dw["speed"], dw["end_bin"])):
        s = sp[b:]
        below = np.flatnonzero(s <= thresh_speed)
        s = s[: below[0]] if len(below) else s
        if s.max() < min_peak:
            continue
        sp2 = np.concatenate([[-np.inf], s, [-np.inf]])
        i = np.arange(1, len(sp2) - 1)
        peaks = (sp2[i] >= sp2[i - 1]) & (sp2[i] > sp2[i + 1])
        if peaks.sum() == 1:
            keep.append(k)
    return {key: [v[k] for k in keep] for key, v in dw.items()}


def remove_duplicate_neurons(spikes_list, corr_threshold=0.4):
    """Port of remove_duplicate_neurons.m (FR_thresh = 0). As in the code, of a pair with equal
    mean rates both units are dropped (each order of the pair drops its first unit); no pair
    here has equal rates. Returns the boolean mask of kept units
    and the list of (i, j, r) pairs above threshold."""
    Y = np.vstack(spikes_list)
    with np.errstate(invalid="ignore", divide="ignore"):
        C = np.abs(np.corrcoef(Y.T))
    C = np.nan_to_num(C, nan=0.0)
    np.fill_diagonal(C, 0)
    fr = Y.mean(0)
    bad = set()
    pairs = []
    ii, jj = np.nonzero(C > corr_threshold)
    for i, j in zip(ii, jj):
        if i < j:
            pairs.append((int(i), int(j), float(C[i, j])))
        bad.add(int(j) if fr[i] > fr[j] else int(i))
    keep = np.ones(Y.shape[1], bool)
    keep[list(bad)] = False
    return keep, pairs


def trim(arr, onset, pre, post):
    return arr[onset - pre: onset + post + 1]


def select_units(dw, dt=0.01, fr_hz=2.0, corr=0.4, pre=0.4, post=0.2):
    """load_data.m then initialize.m: duplicates out first, then the rate threshold on the
    trimmed window. Returns (indices kept, info)."""
    keep_dup, pairs = remove_duplicate_neurons(dw["spikes"], corr)
    npre, npost = int(mround(pre / dt)), int(mround(post / dt))
    trimmed = np.vstack([trim(s, o, npre, npost) for s, o in zip(dw["spikes"], dw["onset"])])
    rate = trimmed[:, keep_dup].mean(0)
    idx_dup = np.flatnonzero(keep_dup)
    good = rate > fr_hz * dt
    return idx_dup[good], dict(n_total=len(keep_dup), n_after_dup=int(keep_dup.sum()),
                               n_final=int(good.sum()), pairs=pairs,
                               rate_all=np.vstack(dw["spikes"]).mean(0) / dt)


# ----------------------------------------------------------------------------- design matrices

def rcos_basis(widths, dt=0.01):
    """TW_define_filters.m: rcosbasis(1:round(0.8/dt), center round(0.2/dt), widths), with the
    leading zero sample. Columns are the four filters."""
    L = int(mround(0.8 / dt))
    c = mround(0.2 / dt)
    t = np.arange(1, L + 1)
    B = np.zeros((L + 1, len(widths)))
    for i, w in enumerate(widths):
        B[1:, i] = (np.cos(np.clip((t - c) * np.pi / w / 2, -np.pi, np.pi)) + 1) / 2
    return B[:-1]


def movement_widths(dt=0.01, reading="methods"):
    """Width parameters of rcosbasis (half-maximum width = 2 * parameter).

    code: round([0.03, 0.05, 0.075, 0.1] / dt) (TW_define_filters.m), half-maximum widths 60,
    100, 150 and 200 ms. methods: half-maximum widths 75, 100, 150 and 200 ms (Methods, "LNP:
    Basic and Comprehensive models", "widths = {75,100,150,200} ms"; and "width = 75 ms" for
    the kinematic filters), the reading of the claims file's header, point 2."""
    if reading == "code":
        return [mround(0.03 / dt), mround(0.05 / dt), mround(0.075 / dt), mround(0.1 / dt)]
    # Methods: not rounded to bins, so that the half-maximum widths are 75, 100, 150 and 200 ms
    # at every bin width (verifier round 1, problems 5 and 6). An earlier line of
    # TW_define_filters.m, left commented out, also passes the unrounded 7.5 bins.
    return [0.0375 / dt, 0.05 / dt, 0.075 / dt, 0.1 / dt]


def movement_cols_exact(onset, T, d, widths_s, use, dt):
    """Movement covariates of the Methods reading evaluated at the bin times, in seconds: the
    filter of shift s and width parameter w is centred 0.2 - s s after onset (offsets -300 to
    +100 ms), (1 + cos(pi u / (2 w))) / 2 for |u| <= 2 w. At 10 ms, where every shift is a
    whole number of bins, this equals the code's filter_and_insert with the same widths; at
    20 and 40 ms it keeps widths and offsets fixed in milliseconds, as the claim figs5-bin-duration
    says, where rounding shifts to bins would move them (verifier round 1, problem 5)."""
    tt = (np.arange(T) - onset) * dt
    ev = np.array([1.0, np.cos(d), np.sin(d)])[use]
    cols = []
    for bi, s in MOVE_FILTERS:
        w = widths_s[bi]
        u = (tt - (0.2 - s)) * np.pi / (2 * w)
        g = (np.cos(np.clip(u, -np.pi, np.pi)) + 1) / 2
        cols.append(g[:, None] * ev[None, :])
    return np.hstack(cols)


# Shifts (s) of model 8's 20 movement filters, by basis column (TW_define_filters.m, model 8).
MOVE_FILTERS = ([(0, s) for s in (0.5, 0.45, 0.4, 0.35, 0.3, 0.25, 0.2, 0.15, 0.1)]
                + [(1, s) for s in (0.5, 0.4, 0.3, 0.2, 0.1)]
                + [(2, s) for s in (0.5, 0.35, 0.2)]
                + [(3, s) for s in (0.5, 0.3, 0.1)])


def _filt(x, b, shift):
    """filter_and_insert.m for a negative shift: pad |shift| zeros at the end, filter, drop the
    first |shift| samples."""
    x = np.concatenate([x, np.zeros((shift,) + x.shape[1:])])
    y = lfilter(b, 1, x, axis=0)
    return y[shift:]


def sh_basis(dt=0.01, reading="methods"):
    """Spike-history filters, one column each, index = lag in bins (lag 0 is 0).

    code: getBasis('rcos', 5, round(0.2/dt)) (TW_define_filters2.m), Pillow-style log-time
    raised cosines (makeRaisedCosBasis(5, 1, [0, m/2], 1)), 36 lags at 10 ms.
    methods: raised cosines with half-maximum widths {30,40,80,140,270} ms centred at
    {10,30,40,70,120} ms after the spike (Methods, "LNP: Basic and Comprehensive models",
    spike history), the claims file's reading (claim tab1-comprehensive-time-warp)."""
    if reading == "code":
        m = int(mround(0.2 / dt))
        yr = np.log(np.array([0, m / 2]) + 1 + 1e-20)
        db = (yr[1] - yr[0]) / 4
        ctrs = yr[0] + db * np.arange(5)
        mxt = np.exp(yr[1] + 2 * db) - 1e-20 - 1
        iht = np.arange(0, np.floor(mxt) + 1)
        x = np.log(iht + 1 + 1e-20)[:, None]
        bas = (np.cos(np.clip((x - ctrs) * np.pi / db / 2, -np.pi, np.pi)) + 1) / 2
        return np.vstack([np.zeros((1, 5)), bas])
    widths = np.array([30, 40, 80, 140, 270]) / 1000 / dt
    centres = np.array([10, 30, 40, 70, 120]) / 1000 / dt
    lags = np.arange(0, int(np.ceil((centres + widths).max())) + 1)
    bas = (np.cos(np.clip((lags[:, None] - centres) * np.pi / widths, -np.pi, np.pi)) + 1) / 2
    bas[0] = 0
    return bas


def build_design(dw, units, model="basic", dt=0.01, reading="methods", pre=0.4, post=0.2):
    """Covariates per reach for the analysis window.

    model: 'basic' (model_num 8: untuned + cos + sin, 20 filters each), 'comp' (model_num 11:
    basic + x/y velocity, x/y acceleration and speed with two filters each), 'untuned' (comp
    without the 40 direction-tuned columns, the claims file's reading of the untuned model),
    'untuned_code' (model_num 10 as in the code: untuned + speed only).
    Returns X (list of T x K), Y (list of T x N), SH (list of T x N x 5) for the window.
    """
    W = movement_widths(dt, reading)
    B = rcos_basis(W, dt)
    Bk = rcos_basis([W[0]], dt)[:, 0]
    c = int(mround(0.2 / dt))
    npre, npost = int(mround(pre / dt)), int(mround(post / dt))
    shb = sh_basis(dt, reading)
    X, Y, SH = [], [], []
    for spk, o, kin, d in zip(dw["spikes"], dw["onset"], dw["kin"], dw["dir"]):
        T = spk.shape[0]
        mv = np.zeros((T, 3))
        mv[o] = [1.0, np.cos(d), np.sin(d)]
        cols = []
        use = [0] if model in ("untuned", "untuned_code") else [0, 1, 2]
        if reading == "methods":
            cols.append(movement_cols_exact(o, T, d, [0.0375, 0.05, 0.075, 0.1], use, dt))
        else:
            for bi, s in MOVE_FILTERS:
                sh = int(mround(s / dt))
                cols.append(_filt(mv[:, use], B[:, bi], sh))
        if model in ("comp", "untuned", "untuned_code"):
            speed = np.hypot(kin[:, 2], kin[:, 3])[:, None]
            kv = np.hstack([kin[:, 2:6], speed]) if model != "untuned_code" else speed
            # kinematic offsets 0 and -150 ms, rounded to bins (exact at 10 ms; the comprehensive
            # model is fitted only at 10 ms)
            for sh in (c, int(mround(0.15 / dt)) + c):
                cols.append(_filt(kv, Bk, sh))
        Xr = np.hstack(cols)
        X.append(trim(Xr, o, npre, npost))
        s = spk[:, units]
        Y.append(trim(s, o, npre, npost))
        h = np.stack([lfilter(shb[:, k], 1, s, axis=0) for k in range(shb.shape[1])], axis=2)
        SH.append(trim(h, o, npre, npost))
    return X, Y, SH


def stdize(X):
    mu, sd = X.mean(0), X.std(0, ddof=1)
    sd = np.where(sd > 0, sd, 1.0)
    mu = np.where(X.std(0) > 0, mu, 0.0)
    return (X - mu) / sd


# ----------------------------------------------------------------------------- GLM

def fit_glm_cv(X, y, reach_of_bin, lam=0.05, alpha=0.01, X_pred=None, n_cv=2, train_ll=False):
    """fit_poiss_GLM.m with lassoglm: 2-fold cross validation by alternating reaches.

    Returns held-out predictions (counts per bin) for every bin, and, when X_pred is given,
    the held-out predictions of the same coefficients applied to X_pred (fit_model.m,
    predictions_combined2). With train_ll, also the in-sample Poisson log likelihood summed
    over both folds' training bins.
    """
    import warnings
    from glum import GeneralizedLinearRegressor

    pred = np.full(len(y), np.nan)
    pred2 = np.full(len(y), np.nan) if X_pred is not None else None
    tll = 0.0
    ntr = 0
    for cv in range(n_cv):
        test = (reach_of_bin % n_cv) == cv
        m = GeneralizedLinearRegressor(family="poisson", alpha=lam / 2, l1_ratio=alpha,
                                       fit_intercept=True, scale_predictors=True,
                                       max_iter=1000, gradient_tol=1e-7)
        with warnings.catch_warnings(record=True) as w:
            warnings.simplefilter("always")
            m.fit(X[~test], y[~test])
        FIT_STATS["fits"] += 1
        FIT_STATS["warned"] += int(any("onvergence" in str(x.category.__name__) for x in w))
        pred[test] = m.predict(X[test])
        if X_pred is not None:
            pred2[test] = m.predict(X_pred[test])
        if train_ll:
            p = m.predict(X[~test])
            tll += poisson_ll(y[~test], p).sum()
            ntr += (~test).sum()
    if train_ll:
        return pred, pred2, tll / ntr
    return pred, pred2


FIT_STATS = {"fits": 0, "warned": 0}  # GLM fits, and fits for which glum warned of convergence


def poisson_ll(y, lam):
    from scipy.special import gammaln
    return y * np.log(lam + np.finfo(float).eps) - lam - gammaln(y + 1)


def pseudo_r2(y, yhat, ymean=None):
    eps = np.finfo(float).eps
    if ymean is None:
        ymean = y.mean()
    model = np.sum(y * np.log(eps + yhat) - yhat)
    inter = np.sum(y * np.log(eps + ymean) - ymean)
    sat = np.sum(y * np.log(eps + y) - y)
    return 1 - (sat - model) / (sat - inter)


def rel_pseudo_r2(y, yhat1, yhat2):
    eps = np.finfo(float).eps
    m1 = np.sum(y * np.log(eps + yhat1) - yhat1)
    m2 = np.sum(y * np.log(eps + yhat2) - yhat2)
    sat = np.sum(y * np.log(eps + y) - y)
    return 1 - (sat - m2) / (sat - m1)


# ----------------------------------------------------------------------------- DTW

def prior_log(diag=1.0, up2=1.0, over=1.0):
    p = np.array([up2, diag, over], float)
    return np.log(p / p.sum())  # order of steps: tau + 2, tau + 1, tau + 0


def dtw_paths(pred, spikes, logprior):
    """Best paths for all reaches at once.

    pred, spikes: arrays R x T x N (LNP predictions and spike counts of the training neurons).
    Returns tau (R x T, 0-based model time for each spike-time bin) and the alignment
    log-likelihood matrices (R x T(tau) x T(t)).
    """
    R, T, N = spikes.shape
    eps = 0.0
    with np.errstate(divide="ignore"):
        logp = np.log(pred + eps)
    # cost[r, tau, t] = sum_n y[r,t,n] log lam[r,tau,n] - lam[r,tau,n]  (log n! is the same
    # for every path, since each t is visited once)
    cost = np.einsum("rtn,run->rut", spikes, logp) - pred.sum(2)[:, :, None]
    A = np.full((R, T), -np.inf)
    A[:, 0] = cost[:, 0, 0] + logprior[1]
    ptr = np.zeros((R, T, T), np.int8)
    for t in range(1, T):
        c2 = np.full((R, T), -np.inf)
        c2[:, 2:] = A[:, :-2] + logprior[0]
        c1 = np.full((R, T), -np.inf)
        c1[:, 1:] = A[:, :-1] + logprior[1]
        c0 = A + logprior[2]
        S = np.stack([c2, c1, c0], 0)
        k = np.argmax(S, 0)
        A = np.take_along_axis(S, k[None], 0)[0] + cost[:, :, t]
        ptr[:, :, t] = k
    tau = np.zeros((R, T), int)
    tau[:, T - 1] = T - 1
    step = np.array([2, 1, 0])
    rr = np.arange(R)
    for t in range(T - 1, 0, -1):
        k = ptr[rr, tau[:, t], t]
        tau[:, t - 1] = tau[:, t] - step[k]
    return tau, cost


def wv_partition(weights, n_wv=10):
    order = np.argsort(-weights, kind="stable")
    folds = []
    for wv in range(n_wv):
        test = np.zeros(len(weights), bool)
        test[order[wv::n_wv]] = True
        folds.append(test)
    return folds


def warp_X(Xr, tau):
    """apply_warp_cov.m: covariates at spike time t take their value at model time tau_t."""
    return np.stack([x[t] for x, t in zip(Xr, tau)])


# ----------------------------------------------------------------------------- LNP + DTW

def fit_lntwp(X, Y, SH=None, logprior=None, lam=0.05, alpha=0.01, n_wv=10, max_iter=10,
              conv_thresh=1e-4, with_sh=False, shuffle_groups=None, shuffle_rng=None,
              fixed_iters=None, verbose=False):
    """fit_model.m. X: R x T x K covariates, Y: R x T x N counts, SH: R x T x N x 5.

    Returns a dict with, per neuron, held-out predictions (R x T) of: 'lnp' (iteration 1),
    'conv' (converged LNP+DTW), 'lnp_sh' and 'conv_sh' (with spike history, when with_sh),
    'shuffle' (when shuffle_groups is given: warps of the converged model permuted among reaches
    of the same group). Also the warp paths per iteration and fold, the mean held-out log
    likelihood per iteration, the mean training log likelihood, and the iteration count.
    """
    if logprior is None:
        logprior = prior_log()
    R, T, K = X.shape
    N = Y.shape[2]
    rob = np.repeat(np.arange(R), T)
    y_all = Y.reshape(R * T, N)
    X1 = stdize(X.reshape(R * T, K))
    out = dict(pred={}, tau=[], ll_mean=[], ll_train=[])

    def fit_all(Xw_by_fold, folds, X_pred):
        p = np.zeros((R * T, N))
        p2 = np.zeros((R * T, N))
        trl = np.zeros(N)
        for f, test in enumerate(folds):
            Xf = stdize(Xw_by_fold[f]) if Xw_by_fold[f] is not X1 else X1
            for n in np.flatnonzero(test):
                p[:, n], p2[:, n], trl[n] = fit_glm_cv(Xf, y_all[:, n], rob, lam, alpha,
                                                       X_pred=X_pred, train_ll=True)
        return p, p2, trl

    allfold = [np.ones(N, bool)]
    p, p2, trl = fit_all([X1], allfold, X1)
    out["pred"]["lnp"] = p
    out["ll_mean"].append(poisson_ll(y_all, p).mean())
    out["ll_train"].append(trl.mean())
    if with_sh:
        psh = np.zeros((R * T, N))
        for n in range(N):
            Xn = np.hstack([X1, SH[:, :, n, :].reshape(R * T, -1)])
            psh[:, n], _ = fit_glm_cv(Xn, y_all[:, n], rob, lam, alpha)
        out["pred"]["lnp_sh"] = psh
    weights = y_all.mean(0)
    folds = wv_partition(weights, n_wv)
    out["folds"] = folds
    pred2 = p2
    it = 1
    converged = False
    Xw_last = None
    while not converged and it < max_iter:
        it += 1
        taus = []
        Xw = []
        P2 = pred2.reshape(R, T, N)
        for test in folds:
            tau, _ = dtw_paths(P2[:, :, ~test], Y[:, :, ~test], logprior)
            taus.append(tau)
            Xw.append(warp_X(X, tau).reshape(R * T, K))
        out["tau"].append(taus)
        out.setdefault("pred2_used", []).append(pred2)
        p, p2, trl = fit_all(Xw, folds, X1)
        out["ll_mean"].append(poisson_ll(y_all, p).mean())
        out["ll_train"].append(trl.mean())
        LL0, LL1 = out["ll_mean"][-2], out["ll_mean"][-1]
        delta = abs(LL1 - LL0) / min(abs(LL0), abs(LL1))
        converged = delta < conv_thresh
        if fixed_iters is not None:
            converged = it >= fixed_iters
        if verbose:
            print(f"iteration {it}: mean held-out LL {LL1:.6f}, delta {delta:.2e}")
        pred2 = p2
        Xw_last = Xw
    out["n_iter"] = it
    out["converged"] = bool(converged)
    out["pred"]["conv"] = p
    if with_sh:
        psh = np.zeros((R * T, N))
        for f, test in enumerate(folds):
            for n in np.flatnonzero(test):
                Xn = np.hstack([Xw_last[f], SH[:, :, n, :].reshape(R * T, -1)])
                psh[:, n], _ = fit_glm_cv(Xn, y_all[:, n], rob, lam, alpha)
        out["pred"]["conv_sh"] = psh
    if shuffle_groups is not None:
        out["pred"]["shuffle"] = shuffle_refit(X, y_all, out, shuffle_groups, shuffle_rng,
                                               lam, alpha)
    out["y"] = y_all
    return out


def shuffle_refit(X, y_all, fit, groups, rng, lam=0.05, alpha=0.01):
    """fit_model.m, do_shuffle: the converged warps of all folds are permuted among reaches of
    the same direction group, applied to the unwarped covariates, and the GLM refitted."""
    R, T, K = X.shape
    N = y_all.shape[1]
    rob = np.repeat(np.arange(R), T)
    perm = np.arange(R)
    groups = np.asarray(groups)
    for g in np.unique(groups):
        idx = np.flatnonzero(groups == g)
        perm[idx] = idx[rng.permutation(len(idx))]
    taus = fit["tau"][-1]
    p = np.zeros((R * T, N))
    for f, test in enumerate(fit["folds"]):
        Xs = stdize(warp_X(X, taus[f][perm]).reshape(R * T, K))
        for n in np.flatnonzero(test):
            p[:, n], _ = fit_glm_cv(Xs, y_all[:, n], rob, lam, alpha)
    return p


# ----------------------------------------------------------------------------- bootstrap

def _prctile(x, p):
    return np.percentile(x, p, method="hazen")


def bootci_rpr2(y, p1, p2, rng, nboot=1000, alpha=0.05, chunk=100):
    """bootci(1000, {@compute_rel_pseudo_R2, y, p1, p2}) with Matlab's default BCa interval.
    Bins are resampled with replacement, y, p1 and p2 together."""
    eps = np.finfo(float).eps
    a = y * np.log(eps + y) - y
    b = y * np.log(eps + p1) - p1
    c = y * np.log(eps + p2) - p2
    n = len(y)
    stat = 1 - (a.sum() - c.sum()) / (a.sum() - b.sum())
    bs = np.empty(nboot)
    for s in range(0, nboot, chunk):
        idx = rng.integers(0, n, size=(min(chunk, nboot - s), n))
        A, Bm, C = a[idx].sum(1), b[idx].sum(1), c[idx].sum(1)
        bs[s:s + len(idx)] = 1 - (A - C) / (A - Bm)
    z0 = norm.ppf(np.mean(bs < stat) + np.mean(bs == stat) / 2)
    # jackknife acceleration (leave one bin out)
    A, Bm, C = a.sum() - a, b.sum() - b, c.sum() - c
    jk = 1 - (A - C) / (A - Bm)
    score = jk.mean() - jk
    acc = np.sum(score ** 3) / (6 * np.sum(score ** 2) ** 1.5)
    za = norm.ppf([alpha / 2, 1 - alpha / 2])
    zz = z0 + (z0 + za) / (1 - acc * (z0 + za))
    lo, hi = _prctile(bs, 100 * norm.cdf(zz))
    return stat, lo, hi


def bootci_median(x, rng, nboot=1000, alpha=0.05):
    """bootci(1000, @median, x), BCa."""
    x = np.asarray(x)
    n = len(x)
    stat = np.median(x)
    bs = np.median(x[rng.integers(0, n, size=(nboot, n))], axis=1)
    z0 = norm.ppf(np.mean(bs < stat) + np.mean(bs == stat) / 2)
    jk = np.array([np.median(np.delete(x, i)) for i in range(n)])
    score = jk.mean() - jk
    den = 6 * np.sum(score ** 2) ** 1.5
    acc = np.sum(score ** 3) / den if den > 0 else 0.0
    za = norm.ppf([alpha / 2, 1 - alpha / 2])
    zz = z0 + (z0 + za) / (1 - acc * (z0 + za))
    lo, hi = _prctile(bs, 100 * norm.cdf(zz))
    return stat, lo, hi


def compare(y, p1, p2, rng, nboot=1000):
    """Per-neuron RPR2 of model 2 over model 1 with BCa intervals. y, p1, p2: bins x neurons."""
    res = np.array([bootci_rpr2(y[:, n], p1[:, n], p2[:, n], rng, nboot)
                    for n in range(y.shape[1])])
    return res  # columns: rpr2, lo, hi


def count_sig(res):
    """Readings of 'significant': (a) interval wholly above zero, (b) interval excludes zero."""
    return int(np.sum(res[:, 1] > 0)), int(np.sum((res[:, 1] > 0) | (res[:, 2] < 0)))


# ----------------------------------------------------------------------------- raw files

def _matlab_decimate(x, r):
    """Matlab decimate(x, r) with its default 8th-order Chebyshev type I filter, run forwards
    and backwards, keeping samples nbeg:r:nd so that the last sample is kept."""
    from scipy.signal import cheby1, filtfilt
    if r == 1:
        return np.asarray(x, float)
    b, a = cheby1(8, 0.05, 0.8 / r)
    y = filtfilt(b, a, x, padtype="odd", padlen=3 * 8)
    nd = len(x)
    nout = int(np.ceil(nd / r))
    nbeg = r - (r * nout - nd)
    return y[nbeg - 1::r]


class _Struct:
    pass


def clean_raw(raw, dt=0.01):
    """Port of the dataset's clean_data.m (PMd only): bin spikes at dt, decimate kinematics, cut
    trials, then extract reaches. Returns an object with the fields of a processed file that
    make_data_win uses (kinematics, neural_data_PMd, target_on, reach_dir, reach_len, timestamps,
    trial_num, reach_num, block_info)."""
    tt = np.asarray(raw["trial_table"], float)
    c = raw["cont"]
    t = np.asarray(c.t, float).ravel()
    pos, vel, acc = (np.asarray(getattr(c, k), float) for k in ("pos", "vel", "acc"))
    units = raw["PMd"].units
    r = int(mround(1000 * dt))
    max_t = t.max()
    # edges = 0:dt:(max_t + dt), computed as Matlab's colon operator does (the second half
    # counted back from the end), so that spikes on bin edges fall in the same bins
    nn = int(np.floor((max_t + dt) / dt + 1e-10))
    k = np.arange(nn + 1)
    edges = np.where(k <= nn // 2, k * dt, nn * dt - (nn - k) * dt)
    spk = np.vstack([np.histogram(np.asarray(u.ts, float).ravel(), edges)[0] for u in units])
    nd = int(mround(1 / dt))
    spk = spk[:, nd:]
    kin_ts = t[::r]
    kin = np.column_stack([_matlab_decimate(pos[:, 0], r), _matlab_decimate(pos[:, 1], r),
                           _matlab_decimate(vel[:, 0], r), _matlab_decimate(vel[:, 1], r),
                           _matlab_decimate(acc[:, 0], r), _matlab_decimate(acc[:, 1], r)])
    ts = edges[:-1][nd:]
    n = min(len(ts), len(kin))
    # per trial
    trials = []
    for tr in range(tt.shape[0]):
        st, en = tt[tr, 0] - 0.3, tt[tr, 21] + 0.4
        m = (ts >= st) & (ts <= en)
        mk = m[: len(kin)]
        trials.append(dict(spk=spk[:, m], kin=np.column_stack([kin[mk], kin_ts[: len(kin)][mk]]),
                           ts=ts[m]))
    # per reach
    min_len, tbc = 2.0, -0.3
    max_reach_time = mround(1.4 / dt) + np.ceil(abs(tbc) / dt)
    buff, end_buff, pd_lag, spd_thresh = 0.3, 0.3, 0.096, 8.0
    out = []
    slot = None
    for tr in range(tt.shape[0]):
        reaches = [k + 1 for k in range(4) if not np.isnan(tt[tr, [2, 7, 12, 17][k]])]
        tr_end = tt[tr, 21]
        K = trials[tr]["kin"]
        ts_k = K[:, 6]
        spd = np.hypot(K[:, 2], K[:, 3])
        for reach in reaches:
            ic = 1 + 5 * (reach - 1)  # 0-based column of target appearance
            if np.isnan(tt[tr, ic + 1]) or np.isnan(tt[tr, ic + 2]):
                continue
            cue_on = tt[tr, ic] + pd_lag - (0.1 if reach > 1 else 0.0)
            wind_st = cue_on + tbc
            ic2 = int(np.argmin(np.abs(ts_k - cue_on)))
            if reach < 4:
                nxt = tt[tr, 1 + 5 * reach]
                cond = (spd < spd_thresh) & (ts_k > cue_on + buff) & (ts_k < nxt + buff)
            else:
                cond = (spd < spd_thresh) & (ts_k > cue_on + buff) & (ts_k < tr_end + end_buff)
            if not cond.any():
                continue
            ie = int(np.flatnonzero(cond)[np.argmin(spd[cond])])
            reach_end = ts_k[ie]
            w = (ts_k >= wind_st) & (ts_k <= reach_end)
            dpos = K[ie, :2] - K[ic2, :2]
            e = dict(kin=K[w], spk=trials[tr]["spk"][:, w[: trials[tr]["spk"].shape[1]]],
                     ts=trials[tr]["ts"][w[: len(trials[tr]["ts"])]],
                     dir=float(np.arctan2(dpos[1], dpos[0])), len=float(np.hypot(*dpos)),
                     trial=tr + 1, reach=reach)
            to = np.zeros(int(w.sum()))
            to[int(np.ceil(abs(tbc) / dt))] = 1
            e["target_on"] = to
            slot = e
            if e["len"] < min_len or w.sum() > max_reach_time:
                continue
            out.append(slot)
            slot = None
    if slot is not None:
        out.append(slot)
    P = _Struct()
    P.kinematics = [e["kin"] for e in out]
    P.neural_data_PMd = [e["spk"] for e in out]
    P.target_on = [e["target_on"] for e in out]
    P.reach_dir = [e["dir"] for e in out]
    P.reach_len = [e["len"] for e in out]
    P.timestamps = [e["ts"] for e in out]
    P.trial_num = [e["trial"] for e in out]
    P.reach_num = [e["reach"] for e in out]
    P.block_info = tt
    return P
