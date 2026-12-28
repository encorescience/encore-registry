"""Analysis helpers for the reproduction of Dunn et al. (2025), doi:10.1016/j.cub.2025.10.018.

"Code" below is github.com/focolab/2025-dunn-et-al-curr-biol at COMMIT; "Methods" is the STAR
Methods of the paper. Recordings are read by zenodo_recs.py. Times are in volumes (frames) unless a
name ends in _s. Command state codes (stored per recording): 1 low (FWD), 2 rise and 3 high (REV),
4 fall1 (ventral TURN), 5 fall2 (dorsal TURN).
"""
import ast
import json

import numpy as np
import requests
import scipy.signal
import scipy.stats
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import minimize

COMMIT = "98016334b89ef087bdf39de938dad52a2cc8a47a"
CODE = "https://raw.githubusercontent.com/focolab/2025-dunn-et-al-curr-biol/" + COMMIT + "/20250915_paper_submission/"
GLOBALS = CODE + "shared_globals_and_stylization_paper_20250915.py"
LOW, RISE, HIGH, VENTRAL, DORSAL = 1, 2, 3, 4, 5


def load_globals():
    """Recording lists and manual labels typed into the paper's code. Parsed, never executed."""
    source = requests.get(GLOBALS, timeout=60).text
    out = {}
    for node in ast.parse(source).body:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            try:
                out[node.targets[0].id] = ast.literal_eval(node.value)
            except ValueError:  # an expression over other names
                pass
    out["FC134_recs_all"] = sorted({r for k in ("FC134_recs", "FC134_recs_20240801", "FC134_recs_20240829",
                                                "FC134_recs_IAA", "FC134_recs_20240917") for r in out.get(k, [])})
    return out


def figure_1_counts():
    """The binned turn angles typed into figure_1.ipynb, cell 2: bin centres in degrees, counts of
    ventral-triggered and of dorsal-triggered trials. They are all the code has of Figure 1B."""
    cells = json.loads(requests.get(CODE + "figure_1.ipynb", timeout=60).text)["cells"]
    line = next(q for q in "".join(cells[2]["source"]).split("\n") if q.startswith("angle_counts"))
    counts = np.array(ast.literal_eval(line.split("=", 1)[1].strip()))
    return np.linspace(-180, 180, 30), counts[:30], counts[30:]


# ---------------------------------------------------------------- smoothing and scaling
def fastsmooth(y, w, npass=1):
    """O'Haver's sliding box of round(w) samples with tapered ends (code: thirdparty/fastsmooth, ends=1)."""
    y = np.asarray(y, float)
    for _ in range(npass):
        y = _box(y, w)
    return y


def _box(y, w):
    k, n = int(round(w)), len(y)
    if k < 2:
        return y.copy()
    half = int(round(k / 2))
    c = np.concatenate([np.zeros((1,) + y.shape[1:]), np.cumsum(y, 0)])
    s = np.zeros_like(y)
    m = np.arange(n - k + 1)
    s[m + half - 1] = (c[m + k] - c[m]) / k
    s[0] = (y[0] + y[1]) / 2
    for i in range(1, int((w + 1) / 2)):
        s[i] = (c[2 * i + 1] - c[0]) / (2 * i + 1)
        s[n - 1 - i] = (c[n] - c[n - 2 * i - 1]) / (2 * i + 1)
    s[-1] = (y[-1] + y[-2]) / 2
    return s


def butter_lowpass(y, fps, high=0.1):
    """Code, lib/wbliveDataClass.py: 2nd-order causal Butterworth, the cutoff divided by Nyquist twice."""
    sos = scipy.signal.butter(2, high / (0.5 * fps), "lowpass", output="sos", fs=fps)
    return scipy.signal.sosfilt(sos, y, axis=0)


def minmax(y):
    return (y - y.min(0)) / (y.max(0) - y.min(0))


def plus_minus_one(y):
    """Positive values scaled to 0..1 and negative values to -1..0 (Methods, Correlation to linear projection)."""
    y = np.asarray(y, float).copy()
    p, n = y > 0, y < 0
    if p.any():
        y[p] = (y[p] - y[p].min()) / max(np.ptp(y[p]), 1e-12)
    if n.any():
        y[n] = (y[n] - y[n].max()) / max(np.ptp(y[n]), 1e-12)
    return y


def detrend(y):
    return scipy.signal.detrend(y, axis=0)


def pca(x, n=1):
    """Loadings (n, neurons) and mean of a frames by neurons matrix."""
    mu = x.mean(0)
    _, _, vt = np.linalg.svd(x - mu, full_matrices=False)
    return vt[:n], mu


# ---------------------------------------------------------------- recordings
def runs(mask):
    """Onsets and offsets (exclusive) of the runs of True that both start and end inside the array."""
    d = np.diff(np.asarray(mask, int))
    on, off = np.where(d == 1)[0] + 1, np.where(d == -1)[0] + 1
    if len(off) and len(on):
        off = off[off > on[0]]
        on = on[on < off[-1]] if len(off) else on[:0]
    return list(zip(on[:len(off)], off[:len(on)]))


def family(name):
    """Neuron class: identity without '?' and L/R suffix (code, figure_2 cell 12)."""
    q = name.rstrip("?").strip("()")
    q = {"REMV": "RMEV", "OLQR": "OLQV"}.get(q, q)
    if q in ("AVL", "AQR", "PQR", "RIR", "ALA", "RIH", "RIS", "RID", "AVM", "AVG"):
        return q
    return q[:-1] if q[-1:] in "LR" else q


class Rec:
    """One recording: dF/F (frames by neurons), derivatives, identities, command states, stimulations."""

    def __init__(self, name, o):
        self.name, self.dff = name, np.asarray(o["dff"], float)
        self.T, self.N = self.dff.shape
        self.duration_s = float(o["t_last"])
        self.fps = self.T / self.duration_s
        self.derivs = np.asarray(o["md_derivs"], float) if "md_derivs" in o else None
        if self.derivs is not None and self.derivs.shape != self.dff.shape:
            self.derivs = self.derivs.T
        self.ids = [q if isinstance(q, str) and q.strip() else None for q in o["ID1"]]
        g = o["md"]["gooey_args"]
        self.zsize, self.strain = g["zsize"], g.get("subject_strain")
        nose, vnc = g.get("nose_orientation"), g.get("vnc_orientation")
        # side of the animal nearest the objective (code, wbliveDataClass.get_worm_side_near_objective)
        self.side = "R" if (nose, vnc) in (("right", "down"), ("left", "up")) else "L"
        ts = (o["md"]["postprocessing"].get("tracestate") or {}).get("ava_tracestate")
        self.state = None if ts is None else np.asarray(ts, int)
        self.stims = [(int(e["stim_on"]) // self.zsize, int(e["stim_off"]) // self.zsize)
                      for e in o["stim_param_list"]]

    def index(self, cls, near=True):
        """Column of a class, near side first, else the other side, else an uncertain label; None if absent."""
        other = "L" if self.side == "R" else "R"
        for q in ([cls + self.side] + ([] if near == "only" else [cls + other, cls, cls + self.side + "?", cls + other + "?"])):
            if q in self.ids:
                return self.ids.index(q)
        return None

    def segments(self, codes):
        return [] if self.state is None else runs(np.isin(self.state, codes))

    def revs(self):
        """Every REV (rise plus high): dict of onset, offset, turn (V, D or None), onset of the preceding
        FWD state (None if there is none) and of the TURN before that FWD state."""
        out = []
        for on, off in self.segments([RISE, HIGH]):
            prev = fall = None
            if self.state[on - 1] == LOW:
                prev = on - 1
                while prev > 0 and self.state[prev - 1] == LOW:
                    prev -= 1
                fall = prev
                while fall > 0 and self.state[fall - 1] in (VENTRAL, DORSAL):
                    fall -= 1
            out.append(dict(rec=self.name, on=on, off=off, fwd=prev, fall=fall,
                            turn={VENTRAL: "V", DORSAL: "D"}.get(self.state[off]),
                            complete=HIGH in self.state[on:off] and RISE in self.state[on:off]))
        return out

    def smooth_derivs(self, seconds, npass=1):
        """Stored TV derivatives, box smoothed (code replaces the first and last sample by their neighbours)."""
        d = fastsmooth(self.derivs, round(self.fps, 2) * seconds, npass)
        d[0], d[-1] = d[1], d[-2]
        return d


# ---------------------------------------------------------------- projections
def command_pca(x, rec, crop=(None, None), standardize=False):
    """PC1 of the detrended matrix, raw matrix projected, AVA positive (code, analysis_utils.pca_wrapper).
    standardize: every neuron scaled to unit variance first, pca_wrapper's default, which the Figure 5
    decoder code keeps (linear_modeling_haltcont_dv.py, get_stim_psth_df) and Figure 2 switches off."""
    if standardize:
        x = x / np.maximum(detrend(x[slice(*crop)]).std(0), 1e-12)
    w, mu = pca(detrend(x[slice(*crop)]))
    a = rec.index("AVA")
    sign = -1 if a is not None and w[0, a] < 0 else 1
    return (x - mu) @ w[0] * sign, w[0] * sign, mu


def smdv_related(x, rec, threshold, crop=(None, None), smooth=0):
    """Mask of the neurons whose residual after PC1 correlates with SMDV's at |r| above threshold, over the
    whole recording (Methods, Neural time series derivatives and embeddings: "in some cases ... first
    filtering neurons with thresholded (0.3-0.5) normalized covariance to SMDV", the cases not named).
    smooth: box width in volumes, passed twice, before correlating (code, dv_oscillation.py: 5)."""
    w, mu = pca(detrend(x[slice(*crop)]))
    res = x - mu - ((x - mu) @ w[0])[:, None] * w[0]
    res = fastsmooth(res, smooth, 2) if smooth else res
    s = rec.index("SMDV")
    z = (res - res.mean(0)) / np.maximum(res.std(0), 1e-12)
    return np.abs(z.T @ z[:, s] / len(z)) > threshold


def decoder_headswing(x, rec, crop=(None, None), threshold=0.5):
    """The headswing projection of the paper's Figure 5 decoder code (dv_oscillation.py, calculate_dv_head_pca):
    residuals of x after PC1, only the neurons whose derivative residual correlates with SMDV's at |r|
    above 0.5 (lowered by a tenth until 3 pass), each scaled to unit variance, PC1 over every volume,
    SMDV negative. Returns scores and the number of neurons."""
    keep = smdv_related(rec.derivs, rec, threshold, crop, 5)
    while keep.sum() < 3:
        threshold *= 0.9
        keep = smdv_related(rec.derivs, rec, threshold, crop, 5)
    w, mu = pca(detrend(x[slice(*crop)]))
    res = (x - mu - ((x - mu) @ w[0])[:, None] * w[0])[:, keep]
    res = (res - res.mean(0)) / np.maximum(res.std(0), 1e-12)
    v = pca(res)[0][0]
    return res @ v * (-1 if v[np.flatnonzero(keep).tolist().index(rec.index("SMDV"))] > 0 else 1), int(keep.sum())


def headswing_pca(x, rec, how="methods", crop=(None, None), scale_segments=False, keep=None):
    """The headswing projection of a frames by neurons matrix x. Returns scores, loadings, residuals.

    methods: residuals after PC1; FWD states of at least 4 s, each detrended, concatenated, PCA; the full
      residual series projected on component 1 (Methods, Neural time series derivatives and embeddings).
    code: as piecewise_pca_wrapper: 'high' states over 10 s, their first 10 s clipped, stimulation
      frames plus 10 s removed, no cropping; dF/F (scale_segments) is detrended before everything,
      derivatives are not detrended.
    keep: mask of the neurons the second PCA uses (smdv_related); the others get loading 0.
    """
    if how == "code":
        crop = (None, None)
        x = detrend(x) if scale_segments else x
        w, mu = pca(x)
    else:
        w, mu = pca(detrend(x[slice(*crop)]))
    res = x - mu - ((x - mu) @ w[0])[:, None] * w[0]
    rows, segs = [], []
    a, b = crop[0] or 0, crop[1] or rec.T
    stim = np.zeros(rec.T, bool)
    if how == "code":
        for on, off in rec.stims:
            stim[on:off + int(round(10 * rec.fps))] = True
    for on, off in rec.segments([LOW] if how == "methods" else [HIGH]):
        on, off = max(on, a), min(off, b)
        if how == "methods":
            if (off - on) / rec.fps < 4:
                continue
        else:
            if off - on <= round(10 * rec.fps):
                continue
            on += int(round(10 * rec.fps))
        if off - on < 3:
            continue
        seg = detrend(res[on:off])
        if scale_segments:  # code, for dF/F only
            seg = seg - seg.min(0)
            seg = seg / seg.max()
            seg = seg - seg.mean(0)
        rows.append(seg[~stim[on:off]])
    rows = np.concatenate(rows)
    v, m = pca(rows if keep is None else rows * keep)
    s = rec.index("SMDV")
    sign = -1 if s is not None and v[0, s] > 0 else 1
    return (res - m) @ v[0] * sign, v[0] * sign, res


# ---------------------------------------------------------------- phase
def extrema_phase(trace, sigma, prominence=0.05):
    """Gaussian smoothing, find_peaks, phase 0 at peaks and pi at valleys, linear between (Methods;
    code, figure_2 cell 11). Returns phase in 0 to 2 pi, peaks and valleys."""
    f = gaussian_filter1d(trace, sigma)
    peaks = scipy.signal.find_peaks(f, prominence=prominence)[0]
    valleys = scipy.signal.find_peaks(-f, prominence=prominence)[0]
    n = len(f)
    if not len(peaks) or not len(valleys):
        return np.full(n, np.nan), peaks, valleys
    pts = sorted([(p, 0) for p in peaks] + [(v, 1) for v in valleys])
    pts = [(0, 1 - pts[0][1])] + pts + [(n - 1, 1 - pts[-1][1])]
    x, y, level = [pts[0][0]], [pts[0][1]], pts[0][1]
    for (_, k0), (f1, k1) in zip(pts[:-1], pts[1:]):
        level += 1 if k1 != k0 else 2
        x.append(f1)
        y.append(level)
    return (np.interp(np.arange(n), x, y) * np.pi) % (2 * np.pi), peaks, valleys


# ---------------------------------------------------------------- statistics
def control_durations(durations, elapsed):
    """Methods, Evaluating the effect of neuron stimulation: every duration >= t, minus t, pooled over t."""
    durations = np.asarray(durations)
    return np.concatenate([durations[durations >= t] - t for t in elapsed]) if len(elapsed) else np.array([])


def regress(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    r = scipy.stats.linregress(x, y)
    return dict(n=len(x), r=r.rvalue, p=r.pvalue, slope=r.slope)


def circular_corr(a, b):
    """Jammalamadaka and SenGupta circular correlation."""
    ma, mb = (np.angle(np.exp(1j * q).mean()) for q in (a, b))
    sa, sb = np.sin(a - ma), np.sin(b - mb)
    return (sa * sb).sum() / np.sqrt((sa**2).sum() * (sb**2).sum())


def permutation_p(a, b, n, rng, two_sided=False):
    """Mean of a minus mean of b with a label-permutation p, the observed labelling counted once.

    The pooled values take few distinct levels (fold accuracies), so each permutation is drawn exactly
    from the multivariate hypergeometric distribution over the levels.
    """
    a, b = np.asarray(a, float), np.asarray(b, float)
    d, na, nb = a.mean() - b.mean(), len(a), len(b)
    levels, counts = np.unique(np.round(np.concatenate([a, b]), 9), return_counts=True)
    total = (levels * counts).sum()
    s = rng.multivariate_hypergeometric(counts, na, size=n, method="marginals") @ levels
    diff = s / na - (total - s) / nb
    hits = (np.abs(diff) >= abs(d) - 1e-9) if two_sided else (diff >= d - 1e-9)
    return d, (hits.sum() + 1) / (n + 1)


# ---------------------------------------------------------------- decoders
def knn_cv(x, y, seed, shuffle=False, n_iter=100, folds=20, k=5):
    """Per-fold balanced accuracies of k nearest neighbours (unscaled, as cross-validated in the code,
    figure_3 cell 13) over n_iter stratified fold assignments. Returns accuracies and mean predictions."""
    from sklearn.model_selection import StratifiedKFold
    rng = np.random.default_rng(seed)
    order = np.argsort(((x[:, None] - x[None]) ** 2).sum(-1), 1, kind="stable")
    acc, pred = [], np.zeros(len(y))
    for _ in range(n_iter):
        t = rng.permutation(y) if shuffle else y
        fold = np.zeros(len(y), int)
        cv = StratifiedKFold(folds, shuffle=True, random_state=int(rng.integers(2**31)))
        for f, (_, test) in enumerate(cv.split(x, t)):
            fold[test] = f
        ok = fold[order] != fold[:, None]
        ok &= np.cumsum(ok, 1) <= k
        votes = (t[order] * ok).sum(1) / k
        guess = (votes > 0.5).astype(int)
        pred += guess
        hit = guess == t
        for f in range(folds):
            m = fold == f
            acc.append(np.mean([hit[m & (t == c)].mean() for c in (0, 1) if (m & (t == c)).any()]))
    return np.array(acc), pred / n_iter


def svm_cv(x, y, seed, folds=20, repeats=100, scale=True, shuffle=False, weight=None):
    """Mean balanced accuracy of a linear SVM over repeated stratified cross-validation (Methods, Linear
    predictive modeling framework; code, linear_modeling_haltcont_dv.py)."""
    import warnings
    from sklearn.metrics import balanced_accuracy_score
    from sklearn.model_selection import StratifiedKFold
    from sklearn.svm import LinearSVC
    warnings.simplefilter("ignore")
    rng = np.random.default_rng(seed)
    folds = min(folds, np.bincount(y).min())
    out = []
    for _ in range(repeats):
        t = rng.permutation(y) if shuffle else y
        cv = StratifiedKFold(folds, shuffle=True, random_state=int(rng.integers(2**31)))
        acc = []
        for train, test in cv.split(x, t):
            mu, sd = (x[train].mean(0), x[train].std(0) + 1e-12) if scale else (0, 1)
            m = LinearSVC(class_weight=weight, random_state=0, dual=not scale).fit((x[train] - mu) / sd, t[train])
            acc.append(balanced_accuracy_score(t[test], m.predict((x[test] - mu) / sd)))
        out.append(np.mean(acc))
    return float(np.mean(out))


# ---------------------------------------------------------------- sine fits (Figure 4)
FIT_IDS = {"PC_DV": 1, "SMDDL": 1, "SMDDR": 1, "SMDVL": -1, "SMDVR": -1, "RIVL": -0.5, "RIVR": -0.5}
W0 = 0.18


def grid_start(t, y, lo, hi):
    """The best of 60 frequencies by 48 phases, with the best amplitudes inside the bounds for each."""
    w, phi = np.linspace(lo[0], hi[0], 60), np.linspace(0, 2 * np.pi, 48, endpoint=False)
    s = np.sin(w[:, None, None] * t + phi[:, None])
    sy, ss = s @ y, (s * s).sum(-1)[..., None]
    amp = np.clip(sy / ss, lo[2:], hi[2:])
    i, j = np.unravel_index(np.argmin((ss * amp**2 - 2 * amp * sy).sum(-1)), ss.shape[:2])
    v = np.concatenate([[w[i], phi[j]], amp[i, j]])
    margin = np.where(np.isfinite(lo), 1e-3 * (hi - lo), 0)  # a start on a bound could not move
    return np.clip(v, lo + margin, hi - margin)


def sine_fit(t, y, a0, w_bounds, amp_bounds, search=False):
    """A_i sin(w t + phi) fit to the columns of y with one w and phi (Methods, Sinusoid fitting), by
    Nelder-Mead from w = 0.18 rad/s, phi = pi. amp_bounds: (low, high) multiples of |initial amplitude|,
    sign kept, or None. The optimiser is what lmfit's "nelder" runs: scipy's Nelder-Mead on the sum of
    squares, bounded parameters replaced by arcsin(2 (v - low) / (high - low) - 1), 2000 (n + 1)
    evaluations at most. A start in the middle of its bounds is 0 after that change of variable, and
    scipy steps by 0.00025 from an exact 0 but by 5% otherwise, so a rounding error of 1e-16 in place
    of 0 would hold the parameter at its start: such values are set to 0. search: start from the best
    point of a grid and not from the paper's values (a variant). Returns w, phi and the amplitudes."""
    n = len(a0)
    lo, hi = np.full(n + 2, -np.inf), np.full(n + 2, np.inf)
    lo[0], hi[0], lo[1], hi[1] = W0 * w_bounds[0], W0 * w_bounds[1], 0, 2 * np.pi
    if amp_bounds is not None:
        lim = np.sort(np.outer(a0, amp_bounds), 1)
        lo[2:], hi[2:] = lim[:, 0], lim[:, 1]
    v0 = grid_start(t, y, lo, hi) if search else np.concatenate([[W0, np.pi], a0])
    bounded = np.isfinite(lo)
    span = np.where(bounded, hi - lo, 1)
    base = np.where(bounded, lo, 0)
    x0 = v0.copy()
    x0[bounded] = np.arcsin(2 * (v0 - base)[bounded] / span[bounded] - 1)
    x0[np.abs(x0) < 1e-12] = 0

    def values(x):
        return np.where(bounded, base + (np.sin(x) + 1) * span / 2, x)

    yy = (y**2).sum()

    def cost(x):
        v = values(x)
        s = np.sin(v[0] * t + v[1])
        return yy - 2 * v[2:] @ (s @ y) + (s @ s) * (v[2:] @ v[2:])

    r = minimize(cost, x0, method="Nelder-Mead", options=dict(maxfev=2000 * (n + 3)))
    v = values(r.x)
    return v[0], v[1], v[2:]


def variance_explained(t, y, w, phi):
    """Per trace, the share of (uncentred) variance along the fitted sine, and the r2 of a line."""
    s = np.sin(w * t + phi)
    return (y.T @ s) ** 2 / (s @ s) / (y**2).sum(0), np.array([np.corrcoef(t, q)[0, 1] ** 2 for q in y.T])


FITS = {  # window crops in s; smoothing widths in s of (projection, neurons); bounds as multiples of the initial value
    # the claims file's reading: 9 s box, whole FWD state (plus the 10 frames before it) and whole REV
    "criterion": dict(proj=9, neuron=9, fwd=None, rev_on=0, rev_end=0, w=(0.5, 2.5), amp=(0.25, 1.5), halves=True),
    # 20241215_sine_fits_all_fastsmooth.csv ("FWD" from the preceding turn's onset). Recorded in its columns: the crops
    # and the start values. Recovered from its values (notebook, "Sine fits"): the bounds and the box widths
    "table 1215": dict(proj=5, neuron=9, fwd=8, rev_on=10, rev_end=10, w=(0.5, 1.5), amp=(0.25, 1.5), halves=False),
    # 20250131_all_sine_fits_fastsmooth_rescaled.csv: crops, start values and the 9 s box recorded, bounds recovered
    "table 0131": dict(proj=9, neuron=9, fwd=10, rev_on=10, rev_end=10, w=(0.25, 3), amp=None, halves=True),
}


def fit_recording(rec, how, setting, search=False):
    """Sine fits of every REV that follows a FWD state and ends in a TURN: one dict per REV."""
    c = FITS.get(setting, setting) if isinstance(setting, str) else setting
    xp = rec.smooth_derivs(c["proj"], 2)
    xn = xp if c["neuron"] == c["proj"] else rec.smooth_derivs(c["neuron"], 2)
    s = headswing_pca(xp, rec, how)[0]
    ids = ["PC_DV"] + [q for q in FIT_IDS if q in rec.ids]
    y = np.column_stack([s] + [xn[:, rec.ids.index(q)] for q in ids[1:]])
    a0 = np.array([FIT_IDS[q] for q in ids], float)
    near = "SMDV" + rec.side
    out = []
    for v in rec.revs():
        if v["fwd"] is None or v["turn"] is None:
            continue
        fr = lambda sec: int(sec * rec.fps)
        fwd0 = v["fwd"] - 10 if c["fwd"] is None else v["fall"] + fr(c["fwd"])
        end = min(v["off"] + fr(c["rev_end"]), rec.T)
        half = v["on"] + (end - v["on"]) // 2 + (end - v["on"]) % 2
        win = {"fwd": (max(fwd0, 0), v["on"]), "rev": (v["on"] + fr(c["rev_on"]), end)}
        if c["halves"]:
            win.update(front=(v["on"], half), back=(half, end))
        if min(b - a for a, b in win.values()) < 3:
            continue
        row = dict(rec=rec.name, code=f"{rec.name}_{v['on']}", turn=v["turn"], dur=(v["off"] - v["on"]) / rec.fps, n_traces=len(ids))
        for k, (a, b) in win.items():
            peak = np.abs(y[a:b]).max(0)  # amplitudes in trace units: fitted amplitude times peak, as in the tables
            seg = np.column_stack([plus_minus_one(q) for q in y[a:b].T])
            wb = (0.25, 3) if k in ("front", "back") else c["w"]
            t = (np.arange(a, b) - v["on"]) / rec.fps
            w, phi, amp = sine_fit(t, seg, a0, wb, c["amp"], search)
            ev, lin = variance_explained(t, y[a:b] if c["amp"] is None else seg, w, phi)
            row.update({f"w_{k}": w, f"phi_{k}": phi, f"amp_{k}": np.abs(amp * peak).mean(),
                        f"ampn_{k}": np.abs(amp).mean(), f"cost_{k}": ((seg - np.sin(w * t + phi)[:, None] * amp) ** 2).sum()})
            for lab in ("PC_DV", near):
                if lab in ids:
                    q = "smdv" if lab == near else "pcdv"
                    row.update({f"ev_{q}_{k}": ev[ids.index(lab)], f"lin_{q}_{k}": lin[ids.index(lab)]})
        out.append(row)
    return out


# ---------------------------------------------------------------- trial features for the Figure 3 decoders
FEATURES = {  # code, figure_3 cell 13 (numbers as in Table S2)
    0: ["AWA_zscore_at_stim_onset"],
    2: ["AWA_min_deriv_during_stim", "AWA_deriv_2s_pre_stim_onset", "PC_DV_deriv_7s_post_stim_onset",
        "PC_DV_phase_deriv_2s_pre_stim_onset"],
    4: ["PC_DV_phase_deriv_5s_pre_stim_onset", "PC_DV_phase_deriv_6s_pre_stim_onset",
        "PC_DV_zscore_1s_pre_stim_onset", "PC_DV_zscore_7s_pre_stim_onset"],
    5: ["PC_DV_max_deriv_during_stim", "PC_DV_deriv_at_stim_onset", "PC_DV_deriv_1s_pre_stim_onset",
        "PC_DV_deriv_5s_pre_rev_onset"],
    7: ["PC_DV_max_deriv_during_stim", "PC1_deriv_at_stim_offset", "SMDD_zscore_at_stim_offset",
        "RIA_zscore_5s_pre_stim_onset", "RIA_deriv_7s_post_stim_onset"],
    8: ["AVA_zscore_at_stim_onset"],
    9: ["AVA_zscore_at_stim_onset", "AVA_deriv_at_rev_onset"],
}


def zscore(y):
    return (y - y.mean(0)) / y.std(0)


def trial_features(rec, trials, how):
    """Features of the trials (dicts with on, so, sf: REV onset, last stimulation onset and offset),
    computed from a recording by their names. Smoothing as recovered from the paper's trial table: box,
    9 frames for neurons and 5 for projections, 2 passes (1 for dF/F); every trace z-scored."""
    def box(y, w, k):
        y = fastsmooth(y, w, k)
        y[0], y[-1] = y[1], y[-2]
        return y
    dn, zn = box(rec.derivs, 9, 2), fastsmooth(rec.dff, 9, 1)
    dp, zp = box(rec.derivs, 5, 2), fastsmooth(rec.dff, 5, 2)
    traces = {}
    for c in ("AWA", "SMDD", "RIA", "AVA"):
        i = rec.index(c)
        if i is not None:
            traces[c, "deriv"], traces[c, "zscore"] = zscore(dn[:, i]), zscore(zn[:, i])
    traces["PC1", "deriv"] = zscore(command_pca(dp, rec)[0])
    traces["PC_DV", "deriv"] = zscore(headswing_pca(dp, rec, how)[0])
    traces["PC_DV", "zscore"] = zscore(headswing_pca(zp, rec, how, scale_segments=how == "code")[0])
    traces["PC_DV_phase", "deriv"] = extrema_phase(traces["PC_DV", "deriv"], 8 / (3 if rec.fps < 2 else 1))[0]
    out = []
    for t in trials:
        row = {}
        for name in {n for v in FEATURES.values() for n in v}:
            head, tail = name.split("_deriv" if "_deriv" in name else "_zscore")
            kind = "deriv" if "_deriv" in name else "zscore"
            stat = None
            if head.endswith(("_min", "_max")):
                head, stat = head[:-4], head[-3:]
            x = traces.get((head, kind))
            if x is None:
                row[name] = np.nan
            elif stat:
                row[name] = getattr(np, stat)(x[t["so"]:max(t["sf"], t["so"] + 1)])
            else:
                base = t["on"] if "rev_onset" in tail else t["sf"] if "stim_offset" in tail else t["so"]
                lag = 0 if "_at_" in tail else int(tail.split("s_")[0].strip("_")) * (-1 if "_pre_" in tail else 1)
                f = base + int(round(lag * rec.fps))
                row[name] = x[f] if 0 <= f < rec.T else np.nan
        out.append(row)
    return out


# ---------------------------------------------------------------- half-center oscillator model (Figure 6)
def simulate_model(k, seed, t_end=100000.0, dt=0.02, record=None):
    """The model of figure_6.ipynb with its parameters, by the Euler method. k is the coupling of the fast
    oscillator to the slow one (4.0 in the paper, in units of 1e-6). Returns the durations (s) for which
    the slow unit is above 0 V, the fast period (s), and a stretch of both traces when record is given."""
    n = int(round(t_end / dt)) + 1
    noise = np.random.default_rng(seed).standard_normal(n - 1) * 0.1e-6 * np.sqrt(dt)
    a, b = (0, 0) if record is None else (int(record[0] / dt), int(record[1] / dt))
    dur, peaks, slow, fast = _euler(n, dt, k * 1e-6, noise, a, b)
    return np.array(dur), np.diff(peaks).mean() * dt, slow, fast


def _model():
    import numba

    @numba.njit
    def unit(v1, v2, n1, i, cap, phi, g_syn):
        m = 0.5 * (1 + np.tanh(v1 / 15e-3))
        s = 0.5 * (1 + np.tanh(v2 / 16e-3))
        dv = (i - 5e-6 * (v1 + 50e-3) - 15e-6 * m * (v1 - 100e-3) - 20e-6 * n1 * (v1 + 80e-3)
              - g_syn * s * (v1 + 30e-3)) / cap
        return dv, phi * np.cosh(v1 / 30e-3) * (0.5 * (1 + np.tanh(v1 / 15e-3)) - n1)

    @numba.njit
    def euler(n, dt, k, noise, a, b):
        v1, v2, n1, n2 = 5e-3, -5e-3, 0.7, 0.06
        f1, f2, m1, m2 = v1, v2, n1, n2
        ou = 0.4e-6
        run, dur, peaks = 0, [0.0], [0]
        p2, p1 = 0.0, 0.0
        slow, fast = np.zeros(b - a), np.zeros(b - a)
        for i in range(n):
            if a <= i < b:
                slow[i - a], fast[i - a] = v1, f1
            if v1 > 0:
                run += 1
            elif run:
                dur.append(run * dt)
                run = 0
            h = f1 - f2
            if i > 1 and p1 > 0 and p1 > p2 and p1 > h:
                peaks.append(i - 1)
            p2, p1 = p1, h
            if i == n - 1:
                break
            d1, e1 = unit(v1, v2, n1, 0.4e-6 + ou + k * h, 1.1e-6, 0.0021, 30e-6)
            d2, e2 = unit(v2, v1, n2, 0.4e-6, 1.1e-6, 0.0021, 30e-6)
            g1, q1 = unit(f1, f2, m1, 2.3e-6, 25.1e-6, 0.0181, 60e-6)
            g2, q2 = unit(f2, f1, m2, 2.2e-6, 25.1e-6, 0.0181, 60e-6)
            v1, v2, n1, n2 = v1 + dt * d1, v2 + dt * d2, n1 + dt * e1, n2 + dt * e2
            f1, f2, m1, m2 = f1 + dt * g1, f2 + dt * g2, m1 + dt * q1, m2 + dt * q2
            ou += (0.4e-6 - ou) / 8.2 * dt + noise[i]
        return dur[1:], np.array(peaks[1:]), slow, fast

    return euler


def _euler(*args):
    global _compiled
    if "_compiled" not in globals():
        _compiled = _model()
    return _compiled(*args)


# ---------------------------------------------------------------- stimulation trials
def awa_trials(rec, start="fwd"):
    """REVs that end in a TURN and have stimulation onsets in the FWD state before them. start="fwd": onsets
    after the onset of the FWD state; "fall": after the onset of the TURN before it, which is what the
    paper's trial table calls the preceding FWD state."""
    out = []
    for v in rec.revs():
        if v["fwd"] is None or v["turn"] is None:
            continue
        s = [x for x in rec.stims if v[start] < x[0] < v["on"]]
        if s:
            out.append(dict(code=f"{rec.name}_{v['on']}", rec=rec.name, begin=v[start], onsets=[a for a, _ in s],
                            so=s[-1][0], sf=s[-1][1], on=v["on"], off=v["off"], turn=v["turn"], fps=rec.fps))
    return out


def spontaneous_revs(rec):
    """Durations (s) of the control REVs of Figure 5: a rise followed by a high state, each longer than 1 s
    (code, figure_5 cell 3 and wbliveDataClass.compute_state_duration_data, "we don't have confidence in
    <1s states"). As there, the 1 s rule uses the frame rate rounded to 2 decimals, the duration the exact one."""
    if rec.state is None:
        return []
    ok = lambda code: [(a, b) for a, b in runs(rec.state == code) if (b - a) / round(rec.fps, 2) > 1]
    rise = {b: a for a, b in ok(RISE)}
    return [(b - rise[a]) / rec.fps for a, b in ok(HIGH) if a in rise]


def rev_trials(rec, g):
    """Every stimulation of an SMD, RIV or RIA recording: target and manual labels from the paper's globals g,
    time since REV onset and to the next TURN, and that TURN's stored direction. Times are frames over the
    frame rate rounded to 2 decimals, as in figure_5 cell 3; `exact` is what turns them into true seconds."""
    loc = g["stim_localization_dict"].get(rec.name, {})
    hc = g["halt_continue_dict"].get(rec.name, {})
    dv = g["dorsal_ventral_dict"].get(rec.name, {})
    out = []
    for i, (on, off) in enumerate(rec.stims):
        low = np.where(rec.state[:on] == LOW)[0]
        turn = np.where(np.isin(rec.state[on:], (VENTRAL, DORSAL)))[0]
        row = dict(rec=rec.name, stim=i, on=on, state=rec.state[on], dur=(off - on) / rec.fps,
                   target=next((k for k, v in loc.items() if i in v), None),
                   label=next((k.split("_")[0] for k, v in hc.items() if i in v), None),
                   manual_turn=next((k[0].upper() for k, v in dv.items() if i in v), None))
        if len(low) and len(turn):
            fps = round(rec.fps, 2)
            row.update(since=(on - low[-1] - 1) / fps, after=turn[0] / fps, exact=fps / rec.fps,
                       turn="V" if rec.state[on + turn[0]] == VENTRAL else "D")
        out.append(row)
    return out


def at_bound(w, bounds):
    """Fitted frequencies stuck at a bound (multiples of the initial value), as figure_4.ipynb drops them."""
    return np.isclose(w, W0 * bounds[0], rtol=1e-3) | np.isclose(w, W0 * bounds[1], rtol=1e-3)
