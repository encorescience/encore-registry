"""Loading and measures for dandiset 001084 (Vu, Brown, Wen et al. 2024, Neuron).

Everything is streamed from the DANDI Archive at VERSION. Nothing is written to disk.

Where the parameters come from:
- the claims file's criteria (claims/vu-2024.yaml), which cite the paper's Methods and code;
- "Methods" below is the paper's STAR Methods, "code" the analysis code the paper deposited
  (Zenodo, doi:10.5281/zenodo.10272874), named by folder;
- a choice that is ours is called a standard choice (it cannot change a result) or an assumption.
"""

import json
import time
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import h5py
import numpy as np
import remfile
from scipy import sparse, stats
from scipy.interpolate import BSpline
from scipy.signal import firwin

DANDISET = "001084"
VERSION = "0.261211.1238"
API = "https://api.dandiarchive.org/api"

SALIENT_MICE = ["DL18", "DL20", "DL21", "DL23", "DL27", "DL29", "DL30"]
TONE_SHIFT_S = 11 / 30        # claims file; code Fig04 README: 11-frame delay of the tone's speaker at 30 Hz
BALL_DIAMETER = 8 * 0.0254    # m; Methods, "Head-fixed behavior": 8 inch ball; code Fig01 ball2xy.m
N_NULL = 10000                # Methods, "DA release to salient stimuli": 10000 iterations
TAIL_AP = -1.0                # mm from bregma; fixed in the claims file


def seed(claim, extra=0):
    """The protocol's seed for a claim's generator."""
    return zlib.crc32(f"vu-2024/{claim}".encode()) + extra


# --- loading ------------------------------------------------------------------

def list_assets():
    """Path to asset id, for every file of the pinned version."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200"
    assets = {}
    while url:
        page = json.load(urllib.request.urlopen(url, timeout=60))
        assets.update({a["path"]: a["asset_id"] for a in page["results"]})
        url = page["next"]
    return assets


def open_nwb(asset_id):
    """An NWB file as an h5py file streamed from the archive (the public S3 address of its asset)."""
    for k in range(5):
        try:
            asset = json.load(urllib.request.urlopen(f"{API}/assets/{asset_id}/", timeout=60))
            return h5py.File(remfile.File(next(u for u in asset["contentUrl"] if "s3.amazonaws.com" in u)), "r")
        except OSError:
            if k == 4:
                raise
            time.sleep(2 ** k)


def load_session(asset_id):
    """The traces, behaviour, events and fiber table of one session (not the movies).

    `channels` maps 'green', 'red' and 'isosbestic' to DF/F (frames x fibers), its timestamps and
    the rows of the fiber table its columns belong to.
    """
    names = {"DfOverFFiberPhotometryResponseSeriesGreen": "green",
             "DfOverFFiberPhotometryResponseSeriesRed": "red",
             "DfOverFFiberPhotometryResponseSeriesGreenIsosbestic": "isosbestic"}
    with open_nwb(asset_id) as f:
        ophys, behavior = f["processing/ophys"], f["processing/behavior"]
        s = {"channels": {}}
        for key, name in names.items():
            if key in ophys:
                s["channels"][name] = dict(dff=ophys[key]["data"][:], t=ophys[key]["timestamps"][:],
                                           rows=ophys[key]["fiber_photometry_table_region"][:])
        s["roi_centroids"] = ophys["ImageSegmentation/PlaneSegmentation/ROICentroids"][:]
        s["velocity"] = behavior["Velocity/data"][:]
        s["angular"] = behavior["AngularVelocity/data"][:]
        s["behavior_t"] = behavior["AngularVelocity/timestamps"][:]
        s["phase"] = behavior["VirmenPhase/data"][:] if "VirmenPhase" in behavior else None
        events = behavior["TimeIntervals"]
        s["event_type"] = events["event_type"][:].astype(str)
        s["event_start"], s["event_stop"] = events["start_time"][:], events["stop_time"][:]
        table = f["general/FiberPhotometry/FiberPhotometryTable"]
        s["coordinates"] = table["coordinates"][:]           # AP, ML, DV in mm from bregma
        s["included"] = table["included"][:]
        s["location"] = table["location"][:].astype(str)
        s["stimulated"] = table["stimulated"][:] if "stimulated" in table else None
        s["start"] = f["session_start_time"][()].decode()
    return s


def load_sessions(asset_ids, workers=8):
    """{name: session} for {name: asset id}, read in parallel."""
    with ProcessPoolExecutor(workers) as pool:
        return dict(zip(asset_ids, pool.map(load_session, asset_ids.values())))


def channel(s, name):
    """DF/F, coordinates and indices of the included fibers of one channel."""
    c = s["channels"][name]
    keep = s["included"][c["rows"]]
    return c["dff"][:, keep], s["coordinates"][c["rows"]][keep], np.flatnonzero(keep)


def onsets(s, event):
    """Frame index of each start of an event. Behaviour and imaging are sampled frame by frame, so
    the index on the behaviour clock is the index of the imaging frame (checked in the notebook)."""
    start = np.sort(s["event_start"][s["event_type"] == event])
    t = s["behavior_t"]
    i = np.searchsorted(t, start).clip(1, len(t) - 1)
    return np.where(np.abs(t[i] - start) < np.abs(t[i - 1] - start), i, i - 1)


# --- locomotion ---------------------------------------------------------------

def _moving_average(x, span):
    """MATLAB smooth(x, span): a centred moving average whose window shrinks at the ends."""
    span = int(span) - (int(span) % 2 == 0)
    half, n = span // 2, len(x)
    c = np.concatenate([[0], np.cumsum(x)])
    k = np.minimum(half, np.minimum(np.arange(n), n - 1 - np.arange(n)))
    i = np.arange(n)
    return (c[i + k + 1] - c[i - k]) / (2 * k + 1)


def _lowpass(x, fs, cut=1.5):
    """MATLAB lowpass(x, 1.5, fs) in its default form: a Kaiser FIR filter with 60 dB stopband and
    steepness 0.85, corrected for its delay."""
    stop = cut + 0.15 * (fs / 2 - cut)
    order = int(np.ceil((60 - 7.95) / (2.285 * np.pi * (stop - cut) / (fs / 2))))
    order += order % 2
    b = firwin(order + 1, (cut + stop) / 2, window=("kaiser", 5.65326), fs=fs)
    return np.convolve(x, b, mode="same")


def overall_locomotion(s, fs):
    """Overall velocity and acceleration (Methods, "Velocity and acceleration"; code Fig04
    get_overall_vel_acc.m): linear speed plus absolute yaw speed in m/s, low-passed at 1.5 Hz and
    smoothed over 300 ms, and its frame-to-frame difference filtered the same way."""
    speed = np.hypot(*s["velocity"].T) + np.abs(s["angular"]) * BALL_DIAMETER / 2
    vel = _moving_average(_lowpass(speed, fs), round(0.3 * fs))
    acc = np.concatenate([[np.nan], _moving_average(_lowpass(np.diff(vel), fs), round(0.3 * fs))])
    return vel, acc


def locomotion_lags(y, vel, acc, cue_frames, stop_frames, fs, code_lags=False):
    """Per fiber, the lags (frames) of the most positive and most negative correlation of DF/F with
    velocity and acceleration between stimuli, NaN where p >= 0.05 (Methods; code sal_stim_iti_acc_cc.m:
    within 500 ms, stimulus periods plus 1 s left out). Columns: vel max, vel min, acc max, acc min.

    The code does not shift the traces at negative lags (it only truncates them); `code_lags` does the
    same. By default both signs are shifted, as the Methods say.
    """
    half = int(round(0.5 * fs))
    keep = np.ones(len(vel), bool)
    for a, b in zip(cue_frames, stop_frames):
        keep[a:b + int(round(fs)) + 1] = False
    out = np.full((y.shape[1], 4), np.nan)
    lags = np.arange(-half, half + 1)
    for j, loco in enumerate((vel, acc)):
        x = np.where(keep, loco, np.nan)
        r = np.empty((len(lags), y.shape[1]))
        p = np.empty_like(r)
        for i, lag in enumerate(lags):
            if lag >= 0:
                xx, yy = x[lag:], y[:len(x) - lag]
            elif code_lags:
                xx, yy = x[:len(x) + lag], y[:len(x) + lag]
            else:
                xx, yy = x[:len(x) + lag], y[-lag:len(x)]
            m = min(len(xx), len(yy))
            ok = np.isfinite(xx[:m])
            a = xx[:m][ok] - xx[:m][ok].mean()
            b = yy[:m][ok] - yy[:m][ok].mean(0)
            r[i] = a @ b / np.sqrt((a @ a) * (b * b).sum(0))
            t = r[i] * np.sqrt((ok.sum() - 2) / (1 - r[i] ** 2))
            p[i] = 2 * stats.t.sf(np.abs(t), ok.sum() - 2)
        f = np.arange(y.shape[1])
        hi, lo = r.argmax(0), r.argmin(0)
        out[:, 2 * j] = np.where((p[hi, f] < 0.05) & (r[hi, f] > 0), lags[hi], np.nan)
        out[:, 2 * j + 1] = np.where((p[lo, f] < 0.05) & (r[lo, f] < 0), lags[lo], np.nan)
    return out


# --- GLM of the salient stimuli -------------------------------------------------

def spline_basis(n):
    """13 cubic B-splines over frames 0..n (code run_sal_stim_glm.m: 11 even knots over 1 s)."""
    knots = np.linspace(0, n, 11)
    full = np.r_[[0] * 3, knots, [n] * 3]
    return np.nan_to_num(BSpline(full, np.eye(13), 3, extrapolate=False)(np.minimum(np.arange(n + 1), n - 1e-9)))


class SalientGLM:
    """The paper's GLM for one mouse: DF/F in the -1 to 2 s windows on an intercept, 13 splines per
    stimulus over 0 to 1 s, and each fiber's locomotion regressors.

    Every sum the normal equations need is tabulated per possible onset frame, so that a refit with
    random onsets is a sum over rows of a table. The result is the same least-squares fit.
    """

    def __init__(self, y, vel, acc, cues, stops, fs, code_lags=False, lags=None):
        self.fs, self.n1 = fs, int(round(fs))
        self.cues = [np.asarray(c) for c in cues]             # light, tone (tone already shifted)
        self.y, self.B = y, spline_basis(self.n1)
        self.pre, self.post = self.n1, 2 * self.n1
        self.loco = [vel, acc]
        cue_frames = np.concatenate(self.cues)
        self.lags = locomotion_lags(y, vel, acc, *stops, fs, code_lags) if lags is None else lags
        n = len(vel)
        window = self.pre + self.post
        free = np.arange(window + 2, n - self.post - self.pre)     # `sampleable` in eventTriggeredAverage.m
        self.sampleable = np.setdiff1d(free, cue_frames)
        self.N = [len(c) for c in self.cues]

    def _regressors(self, fiber):
        cols = []
        for j in range(4):
            lag = self.lags[fiber, j]
            if np.isfinite(lag):
                x = np.nan_to_num(self.loco[j // 2])
                cols.append(np.roll(x, -int(lag)))
        return np.array(cols).reshape(len(cols), len(self.y))

    def _tables(self, series):
        """For each onset frame t: the sum of the series over the window, and over 0 to 1 s with each spline."""
        n = series.shape[1]
        c = np.concatenate([np.zeros((len(series), 1)), np.cumsum(series, 1)], 1)
        total = np.zeros_like(series)
        t = np.arange(self.pre, n - self.post)
        total[:, t] = c[:, t + self.post + 1] - c[:, t - self.pre]
        spl = np.zeros((len(series), 13, n))
        for k, x in enumerate(series):
            w = np.lib.stride_tricks.sliding_window_view(x, self.n1 + 1)
            spl[k, :, :len(w)] = (w @ self.B).T
        return total, spl

    def fit(self, fiber, onset_sets=None):
        """Spline estimates (iterations x 2 stimuli x frames 0..1 s). `onset_sets` is a pair of sparse
        matrices (iterations x frames) that pick the light and tone onsets; default, the real ones."""
        n = len(self.y)
        if onset_sets is None:
            onset_sets = [sparse.csr_matrix((np.ones(len(c)), (np.zeros(len(c), int), c)), (1, n)) for c in self.cues]
        S1, S2 = onset_sets
        y, L = self.y[:, fiber], self._regressors(fiber)
        q = len(L)
        pairs = [(a, b) for a in range(q) for b in range(a, q)]
        total, spl = self._tables(np.vstack([y[None], L]))
        cross = np.array([L[a] * L[b] for a, b in pairs] + [L[a] * y for a in range(q)]).reshape(-1, n)
        cc = np.concatenate([np.zeros((len(cross), 1)), np.cumsum(cross, 1)], 1) if q else np.zeros((0, n + 1))
        t = np.arange(self.pre, n - self.post)
        ctot = np.zeros_like(cross)
        ctot[:, t] = cc[:, t + self.post + 1] - cc[:, t - self.pre]
        both = S1 + S2
        it = both.shape[0]
        T = both @ total.T                                    # it x (1+q)
        P1, P2 = (S @ spl.reshape(-1, n).T for S in (S1, S2))   # it x (1+q)*13
        P = np.concatenate([P1.reshape(it, 1 + q, 13), P2.reshape(it, 1 + q, 13)], 2)
        Z = np.concatenate([T[:, :, None], P], 2)            # [1, splines]' [y, L], it x (1+q) x 27
        # The block of the intercept and splines is the same for every iteration.
        b1, G = self.B.sum(0), self.B.T @ self.B
        A = np.zeros((27, 27))
        A[0, 0] = sum(self.N) * (self.pre + self.post + 1)
        for k, m in enumerate(self.N):
            s = slice(1 + 13 * k, 14 + 13 * k)
            A[0, s] = A[s, 0] = m * b1
            A[s, s] = m * G
        AZ = Z @ np.linalg.inv(A)                             # it x (1+q) x 27
        beta = AZ[:, 0]
        gamma = np.zeros((it, 0))
        if q:
            C = both @ ctot.T
            LL = np.empty((it, q, q))
            for k, (a, b) in enumerate(pairs):
                LL[:, a, b] = LL[:, b, a] = C[:, k]
            Ly = C[:, len(pairs):]
            schur = LL - np.einsum("iak,ibk->iab", AZ[:, 1:], Z[:, 1:])
            gamma = np.linalg.solve(schur, (Ly - np.einsum("iak,ik->ia", AZ[:, 1:], Z[:, 0]))[..., None])[..., 0]
            beta = beta - np.einsum("ia,iak->ik", gamma, AZ[:, 1:])
        mu = np.stack([beta[:, 1:14] @ self.B.T, beta[:, 14:27] @ self.B.T], 1)
        return mu, gamma

    def windows(self, series, k):
        """A frames x ... series cut into the -1 to 2 s windows of stimulus k (window x trials x ...),
        NaN where a window runs over the ends of the recording (as eventTriggeredAverage.m does)."""
        at = self.cues[k] + np.arange(-self.pre, self.post + 1)[:, None]
        ok = (at >= 0) & (at < len(series))
        out = series[np.where(ok, at, 0)].astype(float)
        out[~ok] = np.nan
        return out

    def estimates(self):
        """The fit to the real onsets, by least squares over the frames with no missing value (as
        fitglm does): spline estimates (2 x frames x fibers) and the trial activity of frames -1 to
        2 s with locomotion regressed out (list per stimulus: frames x fibers x trials)."""
        w = self.pre + self.post + 1
        base = np.zeros((w, 13))
        base[self.pre:self.pre + self.n1 + 1] = self.B
        X = np.vstack([np.kron(np.eye(2)[k], np.repeat(base[:, None], m, 1).reshape(-1, 13)) for k, m in enumerate(self.N)])
        Y = [self.windows(self.y, k) for k in (0, 1)]
        mu, act = [], [np.empty((w, self.y.shape[1], m)) for m in self.N]
        for f in range(self.y.shape[1]):
            loco = []
            for j in range(4):
                if np.isfinite(self.lags[f, j]):
                    lag, x = int(self.lags[f, j]), self.loco[j // 2]
                    shifted = np.full(len(x), np.nan)
                    shifted[max(0, -lag):len(x) - max(0, lag)] = x[max(0, lag):len(x) + min(0, lag)]
                    loco.append(shifted)
            L = np.array(loco).reshape(len(loco), len(self.y)).T
            Lw = [self.windows(L, k) for k in (0, 1)]
            y = np.concatenate([Y[k][..., f].ravel() for k in (0, 1)])
            D = np.hstack([np.ones((len(X), 1)), X, np.vstack([v.reshape(w * v.shape[1], L.shape[1]) for v in Lw])])
            ok = np.isfinite(y) & np.isfinite(D).all(1)
            beta = np.linalg.lstsq(D[ok], y[ok], rcond=None)[0]
            mu.append([self.B @ beta[1:14], self.B @ beta[14:27]])
            for k in (0, 1):
                act[k][:, f] = Y[k][..., f] - Lw[k] @ beta[27:]
        return np.array(mu).transpose(1, 2, 0), act

    def raw_average(self, k):
        """Triggered average of raw DF/F over the window (frames x fibers)."""
        return np.nanmean(self.windows(self.y, k), 1)

    def random_onsets(self, rng, n_iter=N_NULL):
        """Random onsets without replacement within an iteration, in random order, as the code's
        randsample and shuffled labels: the first are lights, the rest tones."""
        m = sum(self.N)
        draws = np.array([rng.choice(len(self.sampleable), m, replace=False) for _ in range(n_iter)])
        draws = self.sampleable[draws]
        n, rows = len(self.y), np.arange(n_iter)
        cut = self.N[0]
        return [sparse.csr_matrix((np.ones(d.size), (np.repeat(rows, d.shape[1]), d.ravel())), (n_iter, n))
                for d in (draws[:, :cut], draws[:, cut:])]

    def null_band(self, rng, n_iter=N_NULL):
        """0.5 and 99.5 percentiles of the null estimates: 2 (lower, upper) x 2 stimuli x frames x fibers."""
        sets = self.random_onsets(rng, n_iter)
        out = [np.percentile(self.fit(f, sets)[0], [0.5, 99.5], axis=0, method="hazen") for f in range(self.y.shape[1])]
        return np.array(out).transpose(1, 2, 3, 0)


def runs_of_three(mask):
    """Whether 3 consecutive entries along axis 0 are true (Methods: 3 consecutive timepoints)."""
    return (mask[:-2] & mask[1:-1] & mask[2:]).any(0)


def significance(mu, band):
    """Significant increase and decrease per stimulus and fiber (2 x 2 x fibers: up, down)."""
    up = runs_of_three((mu > band[1]).transpose(1, 0, 2))
    down = runs_of_three((mu < band[0]).transpose(1, 0, 2))
    return np.array([up, down])


def largest(x):
    """The signed largest-magnitude value along axis 0 (code sal_stim_bubbles_loco.m)."""
    hi, lo = x.max(0), x.min(0)
    return np.where(np.abs(lo) > np.abs(hi), lo, hi)


def half_max_index(x):
    """Frame (0 = onset) at which a trace crosses half its peak, by the code's rule (Fig05
    rise_dip_time.m, sal_stim_lat_plots.m): the last crossing before the peak, half way from
    max(0, the minimum before the peak). NaN when there is no crossing. Pass -x for a dip."""
    k = int(np.argmax(x))
    start = max(0.0, x[:k + 1].min())
    thr = 0.5 * (x[k] - start) + start
    below = np.flatnonzero(x[:k + 1] < thr)
    if len(below) == 0:
        return np.nan
    above = np.flatnonzero(x[below[-1]:k + 1] >= thr)
    return float(below[-1] + above[0]) if len(above) else np.nan


# --- optogenetic stimulation -----------------------------------------------------

ARTEFACT = 0.4       # DF/F; claims file, from code Fig06 getStimTimes.m


def laser_epochs(trace, fs, gate, threshold=ARTEFACT):
    """Laser on and off frames from the artefact in the stimulated fiber (code Fig06 getStimTimes.m):
    crossings of DF/F 0.4, those within 4 s of another left out, and those more than 2 frames from an
    onset of the laser's gate signal (`gate`, the OptogeneticStimulation events) left out."""
    high = (trace > threshold).astype(int)
    on, off = np.flatnonzero(np.diff(high) == 1) + 1, np.flatnonzero(np.diff(high) == -1) + 1
    if len(off) and len(on) and off[0] < on[0]:
        off = off[1:]
    on = on[:len(off)]
    gap = round(4 * fs)
    close = np.diff(on) < gap
    alone = ~(np.r_[False, close] | np.r_[close, False]) if len(on) > 1 else np.ones(len(on), bool)
    gated = np.array([np.abs(gate - a).min() < 3 for a in on], bool) if len(on) else alone
    return on[alone & gated], off[alone & gated]


def stimulation_response(dff, trace, on, off, fs, rng, n_iter=N_NULL):
    """Response after laser offset and its bootstrap test (Methods, "DA release to optogenetic
    stimulation"; code getStimResp.m, getNullDist_stim.m).

    `trace` is the stimulated fiber's DF/F, whose artefact marks the laser periods.
    Mean DF/F over one frame to 0.5 s after offset, averaged over trials; significant when the
    triggered average leaves the 0.5 to 99.5 percentile band of `n_iter` averages at as many random
    frames (laser periods, the 0.5 s before each onset and the end of the session left out) for 3
    consecutive frames. The code's null leaves out frames above 0.5, not 0.4 (getNullDist_stim.m); the
    claims file gives 0.4. Returns, per fiber, the response, significant increase, significant decrease, the
    response minus the median of the null, and the smallest constant that would have to be added to the
    triggered average for a significant increase (negative where there is one).
    """
    frames = np.arange(1, round(0.5 * fs) + 1)
    n = len(dff)
    off = off[off + frames[-1] < n]
    mean = dff[off[:, None] + frames].mean(0)                   # frames x fibers
    laser = trace > ARTEFACT
    exclude = laser.copy()
    for a in np.flatnonzero(np.diff(laser.astype(int)) == 1) + 1:
        exclude[max(0, a - frames[-1]):a] = True
    exclude[n - frames[-1] - 1:] = True
    free = np.flatnonzero(~exclude)
    draws = free[rng.integers(len(free), size=(n_iter, len(off)))]
    pick = sparse.csr_matrix((np.full(draws.size, 1 / len(off)),
                              (np.repeat(np.arange(n_iter), len(off)), draws.ravel())), (n_iter, n))
    lower, middle, upper = np.empty_like(mean), np.empty_like(mean), np.empty_like(mean)
    for i, k in enumerate(frames):
        shifted = np.vstack([dff[k:], np.zeros((k, dff.shape[1]))])
        lower[i], middle[i], upper[i] = np.percentile(pick @ shifted, [0.5, 50, 99.5], axis=0, method="hazen")
    gap = upper - mean
    missing = np.maximum(np.maximum(gap[:-2], gap[1:-1]), gap[2:]).min(0)
    return mean.mean(0), runs_of_three(mean > upper), runs_of_three(mean < lower), (mean - middle).mean(0), missing


# --- analyses shared by several claims --------------------------------------------

def salient_model(s, name="green", fs=30, tones=None, code_lags=False, moves=None):
    """The GLM of one session and the coordinates of its fibers. `tones`: indices of the tone
    presentations to use (default all). `moves`: frames to add to each light and each tone onset, a pair
    of lists (default none). The tone's onset is shifted by the speaker's delay."""
    y, coordinates, _ = channel(s, name)
    n = min(len(y), len(s["velocity"]))
    s = {**s, "velocity": s["velocity"][:n], "angular": s["angular"][:n]}
    vel, acc = overall_locomotion(s, fs)
    light, tone = onsets(s, "Light"), onsets(s, "Tone")
    ends = {e: np.sort(s["event_stop"][s["event_type"] == e]) for e in ("Light", "Tone")}
    stops = np.concatenate([np.searchsorted(s["behavior_t"], ends[e] - 1e-3) for e in ("Light", "Tone")])
    used = tone if tones is None else tone[list(tones)]
    cues = [light, used + round(TONE_SHIFT_S * fs)]
    if moves is not None:
        cues = [c + np.array(m) for c, m in zip(cues, moves)]
    model = SalientGLM(y[:n], vel, acc, cues,
                       (np.concatenate([light, tone]), stops), fs, code_lags)
    return model, coordinates


def matched_tones(s, published):
    """The tone presentation of session `s` each published tone trial comes from: the one whose DF/F, over
    all fibers, has the highest correlation with the trial's published activity (`cue2_loco_regr_act` of
    glm_spline_results.mat, DF/F with locomotion regressed out). Returns the presentations, and the
    highest and second highest correlation of each trial."""
    model = salient_model(s)[0]
    windows = model.windows(model.y, 1).transpose(1, 0, 2)                # trials x frames x fibers
    a = np.nan_to_num(windows - windows.mean(1, keepdims=True)).reshape(len(windows), -1)
    b = np.nan_to_num(np.moveaxis(published.cue2_loco_regr_act, 2, 0))
    b = (b - b.mean(1, keepdims=True)).reshape(len(b), -1)
    r = (b @ a.T) / np.sqrt((b * b).sum(1)[:, None] * (a * a).sum(1))
    return r.argmax(1), np.sort(r, 1)[:, ::-1][:, :2]


def salient_task(task):
    """(session, options of salient_model, seed or None) to the estimates, or to the null band."""
    s, options, rng_seed = task
    model, coordinates = salient_model(s, **options)
    if rng_seed is not None:
        return model.null_band(np.random.default_rng(rng_seed))
    mu, activity = model.estimates()
    return dict(mu=mu, activity=activity, coordinates=coordinates, raw=[model.raw_average(k) for k in (0, 1)],
                cues=model.cues, lags=model.lags)


def trial_latencies(est, band, sig, k):
    """Mean over presentations of a fiber's latency relative to the fastest fiber of the presentation,
    in ms (code Fig05 sal_stim_lat_plots.m; claims file, fig5g and fig5h). For light (k = 0) the
    latency of the increase; for tone (k = 1) the earlier of the increase and the decrease. Only
    fibers with a significant mean response of that sign, and trials whose activity leaves the null
    band for 3 consecutive frames. Traces are of 0 to 1 s at 30 Hz."""
    activity = est["activity"][k][30:61]
    n_fibers, n_trials = activity.shape[1:]
    out = np.full((2, n_fibers, n_trials), np.nan)
    for j, sign in enumerate((1, -1) if k else (1,)):
        edge = band[1 - j, k]
        for f in np.flatnonzero(sig[j, k]):
            beyond = sign * (activity[:, f] - edge[:, f, None]) > 0
            for t in np.flatnonzero(runs_of_three(beyond) & np.isfinite(activity[:, f]).all(0)):
                out[j, f, t] = half_max_index(sign * activity[:, f, t])
    first = np.fmin(out[0], out[1])
    relative = (first - np.nanmin(np.where(np.isfinite(first).any(0), first, 0), 0)) * 1000 / 30
    count = np.isfinite(relative).sum(1)
    return np.where(count, np.nansum(relative, 1) / np.maximum(count, 1), np.nan)


def stimulation_task(task):
    """(session, seeds, fiber or None) to the stimulation responses of one optogenetic session. The
    stimulated fiber is `fiber`, by default the one the file flags."""
    s, seeds, fiber = task
    dff = s["channels"]["red"]["dff"]
    t = s["channels"]["red"]["t"]
    fs = 1 / np.diff(t).mean()
    gate = onsets(s, "OptogeneticStimulation")
    flagged = int(np.flatnonzero(s["stimulated"])[0])
    on_laser = np.array([dff[a + 3:a + 28].mean(0) - dff[a - 30:a - 2].mean(0) for a in gate]).mean(0)
    crossing = [f for f in range(dff.shape[1]) if len(laser_epochs(dff[:, f], fs, gate)[0]) >= 3]
    fiber = flagged if fiber is None else fiber
    on, off = laser_epochs(dff[:, fiber], fs, gate)
    out = dict(stimulated=fiber, flagged=flagged, largest_artefact=int(on_laser.argmax()), crossing=crossing, gates=len(gate),
               epochs=len(on), included=s["included"], coordinates=s["coordinates"], up=[], down=[])
    for x in seeds:
        response, up, down, effect, missing = stimulation_response(dff, dff[:, fiber], on, off, fs, np.random.default_rng(x))
        out["response"] = response
        out.setdefault("effect", effect)           # these two under the first seed
        out.setdefault("missing", missing)
        out["up"].append(up)
        out["down"].append(down)
    return out


def exponential_fit(distance, response, site, weights):
    """Least-squares fits of y = a exp(b d) (code Fig06), one per row of `weights` (how often each
    stimulation site is drawn). For a given b the best a is known, so b is found on a grid of step
    0.005 per mm from -8 to 4. Returns b per row."""
    grid = np.arange(-8, 4, 0.005)
    e = np.exp(np.outer(grid, distance))
    sites = np.unique(site)
    pick = (site[:, None] == sites).astype(float)
    ye, ee = (e * response) @ pick, (e * e) @ pick                # grid x sites
    gain = (ye @ weights.T) ** 2 / (ee @ weights.T)
    return grid[gain.argmax(0)]
