"""Loading and measures for Peron et al. (2015) on CRCNS ssc-1 and ssc-2.

Where the parameters come from. "Claims Mx" is the shared method Mx in the opening comment of
claims/peron-2015.yaml, which cites the paper. EP = Experimental Procedures of the paper.

Loading
- One MATLAB file per session is read into memory from the public bucket and reduced; nothing is
  written to disk. The five sessions of ssc-1 are also in ssc-2, with the same values (one of the five files
  differs in size by 197 bytes), and each recording is used once.
- Excitatory neurons. The files carry no class label, but the reference image of each plane has the red
  channel, and the paper marks excitatory nuclei with mCherry in Emx1-Cre x LSL-H2B-mCherry mice (Results,
  Imaging Large Neuronal Populations, paragraph 3; Figure 2C). red_index measures the red signal at the
  centre of each ROI. The paper gives no rule for calling a nucleus red; ASSUMED, an index above 3 (background
  SDs), which lies between the two modes of the index. A ROI with a red nucleus is taken as an L2/3 excitatory
  neuron, as L1 holds no pyramidal neurons (L1-L2 border, Two Photon Imaging, paragraph 4) and apical dendrites
  hold no nucleus.
- Curvature change is set to zero outside the verified touches. The files hold a small non-zero
  curvature there; the paper's is zero (Figure 5B legend, "Curvature change (Dk; left) was zero for
  non-touch periods").

Event detection (EP, Calcium Imaging Analysis, step 5). The files hold no events, so the detector is
written again from the paper.
- From the paper: template bank with rise 3 to 5 frames and decay 7 to 35 frames; noise sigma from the
  residual of a Savitzky-Golay fit; candidates at large second derivatives; accepted when the RMS
  difference is below sigma and the mean amplitude above sigma; accepted events are subtracted and
  the search repeated.
- ASSUMED, because the paper does not give them: Savitzky-Golay window 11 frames, order 3, with the
  residual SD corrected for the fit's degrees of freedom; "large" second derivative means above the
  SD that noise of size sigma gives it (sqrt(6) sigma); "rise" is the time to peak; the match is judged from onset to one decay time after the peak;
  a running median (3 min, the length of the paper's F0 window) is removed first. The notebook checks
  the result on sign-inverted traces, which hold no calcium transients, against the 0.01 Hz
  false-positive rate at which the paper reports its detector.

Encoding model (claims M5; EP, Model-Based Encoding Analysis)
- From the paper: 16 tent functions, 14 time points at 7 Hz, tents applied at 500 Hz then averaged to
  7 Hz, alternating least squares with nonlinearities rescaled to 0..1 at each iteration, prior with
  the second-difference matrix (2, -1), 5 folds across trials, 100 event-shuffled traces.
- Standard choices that cannot change a result by themselves: three iterations; folds are the trials
  dealt in random order.
- ASSUMED: responses are scaled to unit SD so that one penalty scale serves all neurons. Before the
  whisker video of a trial starts, curvature is taken as 0 and angle as its first value, and after it ends as 0
  and its last value. Trials with less than 500 video samples (1 s) have a design of zeros. The frames outside the
  video enter only the fits with all imaged frames, on which the outcome of fig6h-days-different rests.
"""
import io
import time
import urllib.request

import numba as nb
import numpy as np
import scipy.io
from scipy.signal import savgol_coeffs

BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/"
MAT = BUCKET + "ssc-2/live/mat_files/{}_data_struct.mat"
TYPES = ["HitL", "HitR", "ErrL", "ErrR", "NoLickL", "NoLickR"]
SPARED = dict(an171923="c2", an194181="d2", an194672="c2", an197522="d2", an198503="c3",
              an229716="c2", an229717="d3", an229719="d2")  # Table S1
TABLE_S1 = dict(an171923=11031, an194181=9637, an194672=13788, an197522=16200, an198503=8288,
                an229716=12293, an229717=19012, an229719=18125)
TABLE_S1_LEARNING = dict(an194181=1612, an194672=1913, an197522=1552, an198503=1301)
DT = 142.922  # ms between volumes in the files (7 Hz)
NLAG, NTENT = 14, 16
NIT = 3  # alternations, the low end of the paper's "three to five"; 5 gives the same nulls
A = np.atleast_1d


# ---------------------------------------------------------------- archive
def fetch(url, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def listing(prefix):
    """{key: size} of every object under a prefix of the bucket."""
    import re
    from urllib.parse import quote
    out, tok = {}, ""
    while True:
        x = fetch(BUCKET + "?list-type=2&prefix=" + prefix + ("&continuation-token=" + quote(tok) if tok else "")).decode()
        out.update((k, int(s)) for k, s in re.findall(r"<Key>(.*?)</Key>.*?<Size>(\d+)</Size>", x, re.S))
        m = re.search(r"<NextContinuationToken>(.*?)<", x)
        if not m:
            return out
        tok = m[1]


def raw_struct(name, url=None):
    return scipy.io.loadmat(io.BytesIO(fetch(url or MAT.format(name))), squeeze_me=True, struct_as_record=False)["s"]


def _cells(x):
    """Members of a MATLAB cell that squeeze_me may have flattened to one array."""
    return list(x) if isinstance(x, np.ndarray) and x.dtype == object else [x]


def load(name, imaging=True, whisker=True, keep=None, struct=None):
    """One session, reduced. keep(plane_fov, ids) -> boolean mask of the ROIs to keep."""
    s = raw_struct(name) if struct is None else struct
    h = s.timeSeriesArrayHash
    values, dh = A(h.value), A(h.descrHash)
    ids = A(s.trialIds).astype(int)
    tm = np.asarray(s.trialTypeMat)
    out = dict(name=name, mouse=name[:8], trial=ids, start=A(s.trialStartTimes).astype(float),
               type=np.where(tm.sum(0) == 1, tm.argmax(0), -1), typestr=list(s.trialTypeStr),
               meta=dict(zip(s.metaDataHash.keyNames, s.metaDataHash.value)),
               valid_whisker=A(dh[0].value).astype(int))
    st = dict(zip(out["trial"], out["start"]))
    ev = dict(zip(s.eventSeriesArrayHash.keyNames, s.eventSeriesArrayHash.value))
    p, ptr = A(ev["poleInReach"].eventTimes).astype(float), A(ev["poleInReach"].eventTrials).astype(int)
    c, ctr = A(ev["rewardCue"].eventTimes).astype(float), A(ev["rewardCue"].eventTrials).astype(int)
    out["pole"] = {int(k): (a - st[k], b - st[k]) for a, b, k in zip(p[0::2], p[1::2], ptr[0::2]) if k in st}
    out["cue"] = {}
    for a, k in zip(c, ctr):
        if k in st:
            out["cue"].setdefault(int(k), a - st[k])
    w = values[0]
    labels = [str(x) for x in A(w.idStrs)]
    out["whisker_labels"] = labels
    t = ev["touches"]
    out["touch_labels"] = [str(x) for x in A(t.idStr)]
    out["touches"] = [A(x).astype(float) for x in _cells(t.eventTimes)]
    out["touch_trials"] = [A(x).astype(int) for x in _cells(t.eventTrials)]
    if whisker:
        sp = SPARED[name[:8]]
        half = len(labels) // 2
        # the spared whisker's traces; files that hold one whisker are used whatever its label
        k = 0 if half == 1 else [x.split(" for ")[-1] for x in labels[:half]].index(sp)
        W = np.atleast_2d(w.valueMatrix)
        tw = np.asarray(w.time, float)
        raw = W[half + k].astype(np.float32)
        touch = np.zeros(len(tw), bool)
        for lab, x in zip(out["touch_labels"], out["touches"]):
            if half > 1 and lab.split(" for ")[-1] != sp:
                continue
            for a, b in zip(np.searchsorted(tw, x[0::2] - .5), np.searchsorted(tw, x[1::2] + .5)):
                touch[a:b] = True
        kap = np.where(touch, np.nan_to_num(raw), 0).astype(np.float32)
        th = W[k].astype(np.float32)
        bad = np.isnan(th)
        if bad.any() and not bad.all():
            th[bad] = np.interp(tw[bad], tw[~bad], th[~bad])
        out.update(wt=tw, wtrial=np.asarray(w.trial).astype(int), theta=th, kappa=kap, kappa_raw=raw, touch=touch)
    if imaging:
        out["sub"] = []
        for v, d in zip(values[1:], dh[1:]):
            planes = [q for q in A(v.imagingPlane)]
            fov, roi_fov = [], []
            for q in planes:
                files = A(q.sourceFileList)
                f = str(files[0]).split("fov_")[1][:5] if len(files) and "fov_" in str(files[0]) else ""
                fov.append(f)
                roi_fov += [f] * len(A(q.ids))
            roi, roi_fov = A(v.ids).astype(int), np.array(roi_fov)
            if len(roi_fov) != len(roi):  # planes listed for ROIs that the value matrix does not hold
                where = {i: f for q, f in zip(planes, fov) for i in A(q.ids).astype(int)}
                roi_fov = np.array([where[i] for i in roi])
            m = np.ones(len(roi), bool) if keep is None else keep(roi_fov, roi)
            # single: one plane at 28 Hz, told by its frame interval, as some of these list planes they do not hold
            out["sub"].append(dict(fov=fov, single=float(np.median(np.diff(np.asarray(v.time, float)))) < 100, ids=roi[m], roi_fov=roi_fov[m], n_all=len(roi),
                                   t=np.asarray(v.time, float), trial=np.asarray(v.trial).astype(int),
                                   dff=np.atleast_2d(v.valueMatrix)[m].astype(np.float32),
                                   valid=A(d.value[1]).astype(int)))
    return out


RED_CUT = 3.0  # background SDs, see the module docstring


def red_index(struct):
    """{ROI id: index} of the red signal at the centre of each ROI, from the two-channel reference image of its plane.

    Green bleed-through is removed with the slope of red on green over pixels outside ROIs. The value of a ROI is the
    mean within 3.5 pixels (4 um; nuclei are about 10 um wide) of its centre minus the median of a ring 10 to 18
    pixels away, less the median of the same measure at random places outside ROIs, over the SD of those places (from
    their lower side, which nuclei without a ROI do not raise). Empty when the image has one channel (an171923)."""
    from scipy.ndimage import gaussian_filter
    out = {}
    for d in A(struct.timeSeriesArrayHash.descrHash)[1:]:
        for p in A(d.value[0]):
            m = np.asarray(p.masterImage, float)
            if m.ndim != 3 or not hasattr(p, "rois"):
                continue
            R = [(int(x.id), A(x.indicesWithinImage).astype(int) - 1) for x in A(p.rois) if np.size(x.indicesWithinImage)]
            if len(R) < 3:
                continue
            g, r = m[..., 0], m[..., 1]
            taken = np.zeros((512, 512), bool)
            for _, q in R:
                taken[q % 512, q // 512] = True
            free = ((g > 0) | (r > 0)) & ~taken
            hp = lambda z: z - gaussian_filter(z, 15)
            z = r - np.polyfit(hp(g)[free], hp(r)[free], 1)[0] * g
            def value(cy, cx):
                y0, x0 = max(0, int(cy) - 20), max(0, int(cx) - 20)
                w, t = z[y0:int(cy) + 21, x0:int(cx) + 21], taken[y0:int(cy) + 21, x0:int(cx) + 21]
                dist = np.hypot(*(np.ogrid[y0:y0 + w.shape[0], x0:x0 + w.shape[1]][k] - c for k, c in ((0, cy), (1, cx))))
                ring = (dist > 10) & (dist < 18) & ~t
                return w[dist <= 3.5].mean() - np.median(w[ring]) if ring.sum() > 30 else np.nan
            rng = np.random.default_rng(seed("results-gaba-fraction"))
            null = np.array([value(a, b) for a, b in rng.uniform(20, 490, (400, 2)) if not taken[int(a) - 4:int(a) + 5, int(b) - 4:int(b) + 5].any()])
            null = null[np.isfinite(null)]
            if len(null) < 20:
                continue
            c = np.median(null)
            for i, q in R:
                out[i] = (value((q % 512).mean(), (q // 512).mean()) - c) / max(c - np.percentile(null, 16), 1e-6)
    return out


def red_session(name):
    return red_index(raw_struct(name))


def centre_contrast(struct, med):
    """{class: (ROIs, green, red)}: median raw signal at the ROI centre minus a ring 10 to 18 pixels around it, for ROIs
    with and without a red nucleus."""
    q = {"red nucleus": [], "no red nucleus": []}
    yy, xx = np.mgrid[:512, :512]
    for d in A(struct.timeSeriesArrayHash.descrHash)[1:]:
        for p in A(d.value[0]):
            m = np.asarray(p.masterImage, float)
            if m.ndim != 3 or not hasattr(p, "rois"):
                continue
            for x in A(p.rois):
                i = A(x.indicesWithinImage).astype(int) - 1
                if len(i) and int(x.id) in med:
                    cy, cx = int(round((i % 512).mean())), int(round((i // 512).mean()))
                    s = np.s_[max(0, cy - 18):cy + 19, max(0, cx - 18):cx + 19]
                    r = np.hypot(yy[s] - cy, xx[s] - cx); w = m[s]
                    q["red nucleus" if med[int(x.id)] > RED_CUT else "no red nucleus"].append(w[r <= 2].mean(0) - np.median(w[(r > 10) & (r < 18)], 0))
    return {k: (len(v), *map(float, np.median(v, 0))) for k, v in q.items() if v}


def red_median(maps):
    """{ROI id: median index} over the sessions of one mouse; ROI ids are stable within a mouse."""
    q = {}
    for m in maps:
        for i, v in m.items():
            if np.isfinite(v):
                q.setdefault(i, []).append(v)
    return {i: float(np.median(v)) for i, v in q.items()}


def is_red(ids, med, cut=RED_CUT):
    return np.array([med.get(int(i), -np.inf) > cut for i in ids], bool)


def shift_imaging(s, before, by=-1):
    """Imaging trials below `before` moved to the trial `by` later, times included. For the two sessions of REALIGN,
    whose imaging agrees with the video of the trial before."""
    st = dict(zip(s["trial"], s["start"]))
    for u in s["sub"]:
        for k in np.unique(u["trial"][u["trial"] < before]):
            q = u["trial"] == k
            u["t"][q] += st[k + by] - st[k]
        u["trial"][u["trial"] < before] += by
    return s


def shift_by_window(name, width=24, step=12, shifts=range(-3, 4)):
    """clock_check over sliding windows of trials: rows of (first trial, last trial, best shift, values)."""
    s = load(name)
    out = []
    for u in s["sub"]:
        tr = np.unique(u["trial"])
        for i in range(0, max(1, len(tr) - width + step), step):
            b = tr[i:i + width]
            q = np.isin(u["trial"], b)
            if len(b) < 18:
                continue
            c = clock_check(dict(s, sub=[dict(u, t=u["t"][q], trial=u["trial"][q], dff=u["dff"][:, q])]), shifts)
            out.append((int(b.min()), int(b.max()), list(shifts)[int(c.argmax())], c))
    return out


# ---------------------------------------------------------------- events
RMS_FACTOR = 1.0  # accept below 1 x sigma, as the paper writes
RISES = np.array([3, 4, 5])
DECAYS = np.array([7, 10, 14, 20, 27, 35])
_SG = savgol_coeffs(11, 3)
_SGNORM = np.sqrt(1 - _SG[5])


def _bank():
    T, L, P = [], [], []
    for r in RISES:
        for d in DECAYS:
            # difference of exponentials whose peak falls at r frames
            lo, hi = 1e-3, d * .999
            for _ in range(60):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if d * m / (d - m) * np.log(d / m) < r else (lo, m)
            x = np.arange(int(5 * d) + r)
            y = np.exp(-x / d) - np.exp(-x / lo)
            T.append(y / y.max()); L.append(r + d); P.append((r, d))
    full = max(map(len, T))
    B = np.zeros((len(T), full), np.float32)
    for i, y in enumerate(T):
        B[i, :len(y)] = y
    return B, np.array([len(y) for y in T]), np.array(L), np.array(P)


BANK, BANK_LEN, BANK_WIN, BANK_PAR = _bank()


@nb.njit(cache=False, fastmath=True)
def _detect(y, sigma, factor, ampf, bank, blen, bwin, maxev, on, amp, tid):
    T = len(y)
    res = y.copy()
    H = 3
    d2 = np.full(T, -1e9, np.float32)
    for t in range(H, T - H):
        d2[t] = res[t + H] - 2 * res[t] + res[t - H]
    n = 0
    order = np.argsort(-d2)
    dead = np.zeros(T, np.uint8)
    for sweep in range(6):
        found = 0
        if sweep:
            order = np.argsort(-d2)
            dead[:] = 0
        for oi in range(T):
            t = order[oi]
            if d2[t] < 2.4495 * sigma:
                if d2[t] < -1e8 or not found:
                    break
                continue
            if dead[t] or d2[t] < d2[t - 1] or (t + 1 < T and d2[t] < d2[t + 1]):
                continue
            dead[t] = 1
            q = 0.0; m = min(10, T - t)  # shortcut: no template can pass when the next frames are at baseline
            for j in range(m):
                q += res[t + j]
            if q < 0.4 * sigma * m:
                continue
            best = 1e9; bi = -1; ba = 0.0; bt = 0
            for o in range(t - 1, t + 2):
                if o < 0:
                    continue
                for i in range(bank.shape[0]):
                    L = min(bwin[i], T - o)
                    if L < 6:
                        continue
                    sy = 0.0; ss = 0.0; yy = 0.0; st = 0.0
                    for j in range(L):
                        b = bank[i, j]; v = res[o + j]
                        sy += b * v; ss += b * b; yy += v * v; st += b
                    a = sy / ss
                    if a * st / L <= ampf * sigma:
                        continue
                    r = (yy - a * sy) / L
                    if r < best:
                        best = r; bi = i; ba = a; bt = o
            if bi >= 0 and best < (factor * sigma) ** 2:
                L = min(blen[bi], T - bt)
                for j in range(L):
                    res[bt + j] -= ba * bank[bi, j]
                for u in range(max(H, bt - H), min(T - H, bt + L + H)):
                    d2[u] = res[u + H] - 2 * res[u] + res[u - H]
                on[n] = bt; amp[n] = ba; tid[n] = bi
                n += 1; found += 1
                if n >= maxev:
                    return n
        if not found:
            break
    return n


@nb.njit(parallel=True, cache=False)
def _detect_all(Y, sig, factor, ampf, bank, blen, bwin, maxev, on, amp, tid, n):
    for i in nb.prange(Y.shape[0]):
        if sig[i] > 0:
            n[i] = _detect(Y[i], sig[i], factor, ampf, bank, blen, bwin, maxev, on[i], amp[i], tid[i])


def prepare(dff):
    """Gaps bridged, running median removed; returns the traces and sigma."""
    Y = np.array(dff, np.float32)
    bad = np.isnan(Y)
    x = np.arange(Y.shape[1])
    packed = np.packbits(bad, axis=1)
    _, first, inv = np.unique(packed.view(f"V{packed.shape[1]}").ravel(), return_index=True, return_inverse=True)
    for p in range(len(first)):
        b = bad[first[p]]
        rows = np.flatnonzero(inv.ravel() == p)
        if b.all():
            Y[rows] = 0
        elif b.any():
            g = np.flatnonzero(~b)
            j = np.clip(np.searchsorted(g, x[b]), 1, len(g) - 1) if len(g) > 1 else np.zeros(b.sum(), int)
            lo, hi = g[j - 1], g[j]
            f = np.clip((x[b] - lo) / np.maximum(hi - lo, 1), 0, 1).astype(np.float32)
            Y[np.ix_(rows, x[b])] = Y[np.ix_(rows, lo)] * (1 - f) + Y[np.ix_(rows, hi)] * f
    W = 1260  # 3 min at 7 Hz
    T = Y.shape[1]
    c = np.arange(0, max(T - W, 0) + 1, W // 2)
    med = np.stack([np.median(Y[:, a:a + W], axis=1) for a in c], 1)
    mid = np.minimum(c + W // 2, T - 1)
    j = np.clip(np.searchsorted(mid, x), 1, max(len(mid) - 1, 1)) if len(mid) > 1 else None
    if j is None:
        Y -= med[:, :1]
    else:
        f = np.clip((x - mid[j - 1]) / (mid[j] - mid[j - 1]), 0, 1).astype(np.float32)
        Y -= med[:, j - 1] * (1 - f) + med[:, j] * f
    r = Y[:, 5:-5].copy()
    for k in range(11):
        r -= _SG[k].astype(np.float32) * Y[:, k:T - 10 + k]
    ok = ~bad[:, 5:-5]
    sig = np.sqrt((r ** 2 * ok).sum(1) / np.maximum(ok.sum(1), 1)) / _SGNORM
    return Y, sig.astype(np.float32)


def detect(dff, factor=None, flip=False, maxev=3000, ampf=1.0):
    """Events of each ROI: dict of padded arrays on (onset frame), amp, tid (template), n. factor and ampf are the
    RMS and mean amplitude limits in units of sigma, both 1 in the paper."""
    Y, sig = prepare(-dff if flip else dff)
    N = len(Y)
    on = np.zeros((N, maxev), np.int32); amp = np.zeros((N, maxev), np.float32)
    tid = np.zeros((N, maxev), np.int16); n = np.zeros(N, np.int64)
    _detect_all(Y, sig, RMS_FACTOR if factor is None else factor, ampf, BANK, BANK_LEN, BANK_WIN, maxev, on, amp, tid, n)
    m = max(int(n.max()), 1) if N else 1
    return dict(on=on[:, :m].copy(), amp=amp[:, :m].copy(), tid=tid[:, :m].copy(), n=n, sigma=sig)


@nb.njit(parallel=True, cache=False, fastmath=True)
def _render(on, amp, tid, n, bank, blen, T, nrep, seeds, shuffle, out):
    """out[rep, roi, T]: event traces, with the events at their own or at random frames."""
    N = on.shape[0]
    for q in nb.prange(N * nrep):
        i = q % N; r = q // N
        if shuffle:
            np.random.seed(seeds[q])
        o = out[r, i]
        for e in range(n[i]):
            s = np.random.randint(0, T) if shuffle else on[i, e]
            k = tid[i, e]
            for j in range(min(blen[k], T - s)):
                o[s + j] += amp[i, e] * bank[k, j]


def event_trace(ev, T):
    out = np.zeros((1, len(ev["n"]), T), np.float32)
    _render(ev["on"], ev["amp"], ev["tid"], ev["n"], BANK, BANK_LEN, T, 1, np.zeros(len(ev["n"]), np.int64), False, out)
    return out[0]


def shuffled_traces(ev, T, nrep, rng, seeds=None):
    """Events of each ROI placed at random frames, keeping amplitude, rise and decay (M5)."""
    N = len(ev["n"])
    out = np.zeros((nrep, N, T), np.float32)
    _render(ev["on"], ev["amp"], ev["tid"], ev["n"], BANK, BANK_LEN, T, nrep, rng.integers(0, 2**31, N * nrep) if seeds is None else seeds, True, out)
    return out


# ---------------------------------------------------------------- encoding model
def knots(x, how):
    """Tent knots: 'range' equally spaced over the data's range, 'quantile', or a (lo, hi) pair (M5, open point b)."""
    x = x[np.isfinite(x)]
    if how == "range":
        return np.linspace(x.min(), x.max(), NTENT)
    if how == "quantile":
        k = np.quantile(x, np.linspace(0, 1, NTENT))
        for i in range(1, NTENT):  # knots must increase
            if k[i] <= k[i - 1]:
                k[i] = k[i - 1] + 1e-6 * max(1e-3, np.ptp(x))
        return k
    return np.linspace(how[0], how[1], NTENT)


def design(sess, sub, var, kn):
    """Frames x (lags x tents) design of one subvolume of one session, and which frames have video.

    The tents are applied to every 2 ms sample and averaged in frame-wide bins (EP, "the nonlinearity
    was applied to the whisker variables at their native temporal resolution, followed by linear down
    sampling to 7 Hz"). Lag 0 is the frame itself, lag 13 is 13 frames earlier.
    """
    ft, ftr = sub["t"], sub["trial"]
    T = len(ft)
    dt = np.median(np.diff(ft))
    x = np.clip(sess[var], kn[0], kn[-1])
    X = np.zeros((T, NLAG, NTENT), np.float32)
    video = np.zeros(T, bool)
    wtr = sess["wtrial"]
    bounds = {k: (np.searchsorted(wtr, k), np.searchsorted(wtr, k, "right")) for k in np.unique(ftr)}
    rel = np.zeros(T)
    st = dict(zip(sess["trial"], sess["start"]))
    for k in np.unique(ftr):
        fr = np.flatnonzero(ftr == k)
        rel[fr] = ft[fr] - st.get(k, np.nan)
        a, b = bounds[k]
        if b - a < 500:
            continue
        nb_ = len(fr) + NLAG - 1
        t0 = ft[fr[0]]
        bi = np.floor((sess["wt"][a:b] - t0) / dt + .5).astype(int) + NLAG - 1
        s = x[a:b]
        ok = (bi >= 0) & (bi < nb_)
        j = np.clip(np.searchsorted(kn, s, "right") - 1, 0, NTENT - 2)
        f = (s - kn[j]) / (kn[j + 1] - kn[j])
        cnt = np.bincount(bi[ok], minlength=nb_)
        P = np.bincount(bi[ok] * NTENT + j[ok], 1 - f[ok], nb_ * NTENT) + np.bincount(bi[ok] * NTENT + j[ok] + 1, f[ok], nb_ * NTENT)
        P = P.reshape(nb_, NTENT)
        has = cnt > 0
        P[has] /= cnt[has, None]
        first = np.flatnonzero(has)[0]; last = np.flatnonzero(has)[-1]
        if var == "kappa":
            j0 = min(max(np.searchsorted(kn, 0, "right") - 1, 0), NTENT - 2)
            f0 = np.clip((0 - kn[j0]) / (kn[j0 + 1] - kn[j0]), 0, 1)
            e = np.zeros(NTENT); e[j0] = 1 - f0; e[j0 + 1] = f0
            P[:first] = e; P[last + 1:] = e
        else:
            P[:first] = P[first]; P[last + 1:] = P[last]
        gaps = np.flatnonzero(~has[first:last]) + first
        for g in gaps:
            P[g] = P[g - 1]
        lagged = np.stack([P[NLAG - 1 - l: nb_ - l] for l in range(NLAG)], 1)
        X[fr] = lagged
        q = np.arange(len(fr)) + NLAG - 1
        video[fr] = (q >= first) & (q <= last)
    return X.reshape(T, -1), video, rel


# a singular system gives values that are not finite, and an Rfit of 0
@nb.njit(fastmath=True, cache=False, error_model="numpy")
def _chol_solve(M, b, n):
    for i in range(n):
        for j in range(i + 1):
            s = M[i, j]
            for k in range(j):
                s -= M[i, k] * M[j, k]
            if i == j:
                M[i, i] = np.sqrt(max(s, 1e-12))
            else:
                M[i, j] = s / M[j, j]
    for i in range(n):
        s = b[i]
        for k in range(i):
            s -= M[i, k] * b[k]
        b[i] = s / M[i, i]
    for i in range(n - 1, -1, -1):
        s = b[i]
        for k in range(i + 1, n):
            s -= M[k, i] * b[k]
        b[i] = s / M[i, i]


_LT = np.tril_indices(NLAG)
_IT = np.tril_indices(NTENT)


@nb.njit(parallel=True, fastmath=True, cache=False, error_model="numpy")
def _solve_all(P, W, B, rows, cols, lam, n, out):
    """Solve (M + lam D) x = b for each response, M[pair] = P[m, pair] . W[m], D the (2, -1) matrix."""
    q = P.shape[2]
    for m in nb.prange(P.shape[0]):
        M = np.zeros((n, n)); b = np.empty(n)
        for u in range(len(rows)):
            s = np.float32(0)
            for j in range(q):
                s += P[m, u, j] * W[m, j]
            M[rows[u], cols[u]] = s
        l = lam[m]
        for a in range(n):
            M[a, a] += 2 * l
            if a:
                M[a, a - 1] -= l
            b[a] = B[m, a]
        _chol_solve(M, b, n)
        for a in range(n):
            out[m, a] = b[a]


def als(G, C, lam, w0, nit=NIT, chunk=2048):
    """Alternating least squares for many responses that share one Gram matrix.

    G: (224, 224) float32; C: (M, 224); lam: (M,). Returns kernels (M, 14) and nonlinearities (M, 16),
    each nonlinearity scaled to 0..1 (EP), ending on a kernel step.
    """
    M = len(C)
    g = G.reshape(NLAG, NTENT, NLAG, NTENT)
    gk = g.transpose(1, 0, 2, 3)[:, _LT[0], _LT[1], :].reshape(NTENT, -1).astype(np.float32)       # i | (l, l') j
    gw = g.transpose(0, 1, 3, 2)[:, _IT[0], _IT[1], :].reshape(NLAG, -1).astype(np.float32)        # l | (i, i') l'
    K = np.zeros((M, NLAG), np.float32); W = np.tile(np.asarray(w0, np.float32), (M, 1))
    lam = np.broadcast_to(np.asarray(lam, float), (M,)).copy()
    for a in range(0, M, chunk):
        s = slice(a, min(a + chunk, M))
        c = C[s].reshape(-1, NLAG, NTENT)
        w, k = W[s].copy(), K[s].copy()
        for it in range(nit + 1):
            P = (w @ gk).reshape(len(w), len(_LT[0]), NTENT)
            _solve_all(P, w, np.einsum("mli,mi->ml", c, w), _LT[0], _LT[1], lam[s], NLAG, k)
            if it == nit:
                break
            P = (k @ gw).reshape(len(k), len(_IT[0]), NLAG)
            _solve_all(P, k, np.einsum("mli,ml->mi", c, k), _IT[0], _IT[1], lam[s], NTENT, w)
            lo, hi = w.min(1, keepdims=True), w.max(1, keepdims=True)
            flat = (hi - lo)[:, 0] < 1e-10
            w = (w - lo) / np.maximum(hi - lo, 1e-10)
            w[flat] = w0
        K[s], W[s] = k, w
    return K, W


def start_shape(var, kn):
    """Starting nonlinearity: |x| for curvature, a ramp for angle (a standard choice)."""
    w = np.abs(kn) if var == "kappa" else kn - kn[0]
    return (w - w.min()) / max(w.max() - w.min(), 1e-12)


class Fitter:
    """Cross-validated single-variable fits of many responses to one design (M5).

    X: frames x 224 for the frames that enter the fit; frames: their indices in the full recording;
    folds: fold of each frame. Frames are kept sorted by fold so that each fold is one block.
    """

    def __init__(self, X, frames, folds, var, kn):
        # Frames whose whole 2 s history is the same row (no touch) enter the sums as one row.
        ref = X[np.argmin(np.abs(X - np.median(X, 0)).sum(1))]
        const = (X == ref).all(1)
        o = np.lexsort((const, folds))
        self.w0, self.X, self.frames, self.ref = start_shape(var, kn), X[o], frames[o], ref
        e = np.concatenate([[0], np.cumsum(np.bincount(folds))])
        self.idx = [slice(e[i], e[i + 1]) for i in range(len(e) - 1)]
        c = [int((~const[folds == i]).sum()) for i in range(len(e) - 1)]
        self.act = [slice(i.start, i.start + k) for i, k in zip(self.idx, c)]
        self.con = [slice(i.start + k, i.stop) for i, k in zip(self.idx, c)]
        nc = [i.stop - i.start for i in self.con]
        self.G = [self.X[i].T @ self.X[i] + n * np.outer(ref, ref) for i, n in zip(self.act, nc)]
        self.sx = [self.X[i].sum(0) for i in self.idx]
        self.Gtot = np.sum(self.G, 0)

    def _cross(self, Z):
        return [Z[:, a] @ self.X[a] + Z[:, c].sum(1)[:, None] * self.ref for a, c in zip(self.act, self.con)]

    def rfit(self, R, lam, nit=NIT):
        """R: (M, all frames) responses. Returns Rfit over the joined held-out frames, and the mean over
        folds of the per-fold r (M5, open point d)."""
        M = len(R)
        Z = np.take(R, self.frames, axis=1)
        sz = np.stack([Z[:, i].sum(1) for i in self.idx])
        zz = np.stack([np.einsum("ij,ij->i", Z[:, i], Z[:, i]) for i in self.idx])
        n = Z.shape[1]
        sd = np.sqrt(np.maximum(zz.sum(0) / n - (sz.sum(0) / n) ** 2, 0))
        sd[sd < 1e-9] = 1
        C = [(c / sd[:, None]).astype(np.float32) for c in self._cross(Z)]
        Ct = np.sum(C, 0)
        S = np.zeros((6, M)); rf = np.zeros(M)
        for f, i in enumerate(self.idx):
            K, W = als(self.Gtot - self.G[f], Ct - C[f], lam, self.w0, nit)
            v = (K[:, :, None] * W[:, None, :]).reshape(M, -1)
            s = np.array([v @ self.sx[f], sz[f] / sd, np.einsum("ij,ij->i", v @ self.G[f], v), zz[f] / sd ** 2,
                          np.einsum("ij,ij->i", v, C[f]), np.full(M, i.stop - i.start)], float)
            rf += _r(s) / len(self.idx); S += s
        return _r(S), rf

    def full(self, R, lam, nit=NIT):
        """Kernel and nonlinearity fitted to all frames."""
        Z = np.take(R, self.frames, axis=1)
        sd = Z.std(1, keepdims=True); sd[sd < 1e-9] = 1
        C = (np.sum(self._cross(Z), 0) / sd).astype(np.float32)
        K, W = als(self.Gtot, C, lam, self.w0, nit)
        return K * sd, W


def _r(s):
    sp, sz, pp, zz, pz, n = s
    d = (pp - sp ** 2 / n) * (zz - sz ** 2 / n)
    return np.where(d > 0, (pz - sp * sz / n) / np.sqrt(np.maximum(d, 1e-30)), 0.0)


def fit_groups(sub):
    """ROI groups (one per imaging plane) with the frames each was imaged on.

    Frames are missing plane by plane. A plane's frames are those present in most of its ROIs; ROIs
    without any data are left out."""
    bad = np.isnan(sub["dff"])
    empty = bad.mean(1) > .9
    out = []
    for f in np.unique(sub["roi_fov"]):
        r = np.flatnonzero((sub["roi_fov"] == f) & ~empty)
        if len(r):
            out.append((r, bad[r].mean(0) < .5))
    return out


def make_folds(trial, rng, nf=5):
    """Trials dealt at random into nf equal groups; returns the fold of each frame."""
    u = np.unique(trial)
    f = np.empty(len(u), int)
    f[rng.permutation(len(u))] = np.arange(len(u)) % nf
    return f[np.searchsorted(u, trial)]


FIG_KAPPA = (-0.003, 0.003)   # per mm, the axis of Figure 8B
FIG_THETA = (0.0, 50.0)       # degrees, the axis of Figure 5C
# M5 open point (b). "main": curvature knots over the plotted range, angle knots over the data's range
KNOTS = {"main": dict(kappa=FIG_KAPPA, theta="range"), "figure": dict(kappa=FIG_KAPPA, theta=FIG_THETA),
         "range": dict(kappa="range", theta="range"), "quantile": dict(kappa="quantile", theta="quantile")}
LAMBDAS = np.array([0.1, 1, 10, 100, 1000])


def touch_values(sess, var):
    """Values that place the knots: curvature during touches, angle over all video."""
    return sess["kappa"][sess["touch"]] if var == "kappa" and sess["touch"].any() else sess[var]


def corr(R, x):
    """Pearson r of each row of R with the vector x."""
    x = x - x.mean()
    R = R - R.mean(1, keepdims=True)
    d = np.sqrt((R ** 2).sum(1) * (x ** 2).sum())
    return np.where(d > 0, R @ x / np.maximum(d, 1e-12), 0)


def null_rfit(F, ev, T, lam, rng, nrep=100, chunk=24, regress=None, block=3):
    """Rfit of nrep event-shuffled traces of each ROI: (2, nrep, N), pooled and fold-mean. With regress,
    a list of vectors over F.frames, also the correlation of the same traces with each: (len, nrep, N). The random
    numbers are drawn for `chunk` ROIs at a time and `block` ROIs are fitted at a time, which only saves memory."""
    N = len(ev["n"])
    out = np.zeros((2, nrep, N), np.float32)
    co = np.zeros((len(regress or []), nrep, N), np.float32)
    lam = np.broadcast_to(np.asarray(lam, float), (N,))
    for a in range(0, N, chunk):
        n = min(chunk, N - a)
        seeds = rng.integers(0, 2**31, n * nrep).reshape(nrep, n)
        for b in range(0, n, block):
            s = slice(a + b, a + min(b + block, n))
            e = {k: v[s] for k, v in ev.items()}
            S = shuffled_traces(e, T, nrep, rng, seeds[:, b:b + block].ravel()).reshape(-1, T)
            q = F.rfit(S, np.tile(lam[s], nrep))
            for j in (0, 1):
                out[j][:, s] = q[j].reshape(nrep, -1)
            for j, x in enumerate(regress or []):
                co[j][:, s] = corr(np.take(S, F.frames, axis=1), x).reshape(nrep, -1)
    return out if regress is None else (out, co)


def subset(ev, rows):
    return {k: v[rows] for k, v in ev.items()}


def percentiles(null):
    return np.percentile(null, [95, 99], axis=1).transpose(1, 0, 2)  # (2 kinds, 2 levels, N)


# ---------------------------------------------------------------- one learning session
def seed(claim, extra=0):
    import zlib
    return zlib.crc32(f"peron-2015/{claim}".encode()) + extra


SEEDC = dict(kappa="fig6b-touch-fraction-stable", theta="fig6b-whisking-fraction-early")


def third(ids):
    """A fixed pseudo-random third of the ROIs, the same in every session (ids are stable within a mouse)."""
    return (np.asarray(ids).astype(np.uint64) * np.uint64(2654435761) % np.uint64(2**32)) % np.uint64(3) == 0


def pseudo_sessions(u, groups, R, D, use, var, kn, lam, split="pairs", extra=0, nrep=25):
    """Rfit of every neuron in the two halves of a day's trials, for 25 splits (Figure 6H): (nrep, 2, N)."""
    rng = np.random.default_rng(seed("fig6h-days-different", extra) + (split == "halves"))
    N = len(R)
    lam = np.broadcast_to(np.asarray(lam, float), (N,))
    acc = np.full((nrep, 2, N), np.nan, np.float32)
    for rep in range(nrep):
        tr = np.unique(u["trial"])
        if split == "pairs":  # one trial of each consecutive pair to each half
            half = np.zeros(len(tr), int)
            half[np.arange(1, len(tr), 2)] = 1
            sw = rng.integers(0, 2, (len(tr) + 1) // 2)
            half = half ^ np.repeat(sw, 2)[:len(tr)]
        else:
            half = np.zeros(len(tr), int); half[rng.permutation(len(tr))[:len(tr) // 2]] = 1
        hf = half[np.searchsorted(tr, u["trial"])]
        for r, ok in groups:
            for h in (0, 1):
                fr = np.flatnonzero(use & ok & (hf == h))
                F = Fitter(D[fr], fr, make_folds(u["trial"][fr], rng), var, kn)
                acc[rep, h, r] = F.rfit(R[r], lam[r])[0]
    return acc


def learning_session(name, lam, day, variants=False, pseudo=False, neuro=False, nsub=100, max_roi=None, realign=None, red=None):
    """Everything the learning claims need from one session (M4, M5), so that each file is read once.

    variants: one of the six sessions of Figure 6B. There every ROI gets its 100 shuffles, and nsub random
    ROIs get the other readings of M5 and the other seeds. In the other sessions the shuffles are run for
    a fixed third of the ROIs, and for curvature also for every ROI with Rfit above 0.1 (Figure S7)."""
    s = load(name)
    if realign:
        s = shift_imaging(s, realign)
    if not s["sub"]:
        return dict(name=name, ids=np.array([], int))
    u = s["sub"][0]
    if max_roi:
        q = np.arange(0, len(u["ids"]), max(1, len(u["ids"]) // max_roi))
        u.update(ids=u["ids"][q], roi_fov=u["roi_fov"][q], dff=u["dff"][q])
    N, T = u["dff"].shape
    ev = detect(u["dff"])
    R = event_trace(ev, T)
    groups = fit_groups(u)
    out = dict(name=name, ids=u["ids"], rate=np.full(N, np.nan), frames=T, r={}, thr={}, sub={}, seeds={}, f2={}, k2={}, corr=np.full((2, N), np.nan), corr_thr=np.full((2, N), np.nan), ntr=len(np.unique(u["trial"])))
    for r, ok in groups:
        out["rate"][r] = ev["n"][r] / (ok.sum() * DT / 1000)
    kn, X = {}, {}
    for var in ("kappa", "theta"):
        for how in ("main", "figure", "range", "quantile"):
            if how == "figure" and var == "kappa" or how == "range" and var == "theta":
                continue  # the same as main for that variable
            k = knots(touch_values(s, var), KNOTS[how][var])
            kn[how, var] = k
            X[how, var] = design(s, u, var, k)
    out["knots"] = kn
    rs = np.random.default_rng(seed(SEEDC["kappa"], 7))
    pick = np.zeros(N, bool); pick[rs.permutation(N)[:nsub]] = True
    for var in ("kappa", "theta"):
        for (how, v), (D, vid, rel) in X.items():
            if v != var:
                continue
            for frames in (("video", "all", "6s") if how == "main" else ("video",)):
                use = dict(video=vid, all=np.ones(T, bool), **{"6s": vid & (rel < 6000)})[frames]
                tag = (var, how, frames)
                rr = np.full((2, N), np.nan, np.float32); f2 = np.full((N, NTENT), np.nan, np.float32); k2 = np.full((N, NLAG), np.nan, np.float32)
                th = np.full((2, 2, N), np.nan, np.float32)
                own = np.full((2, N), np.nan, np.float32); own_th = np.full((2, 2, N), np.nan, np.float32)
                loose, loose_th = own.copy(), own_th.copy()
                for gi, (r, ok) in enumerate(groups):
                    fr = np.flatnonzero(use & ok)
                    rng = np.random.default_rng(seed(SEEDC[var]) + 101 * gi)
                    folds = make_folds(u["trial"][fr], rng)
                    F = Fitter(D[fr], fr, folds, var, kn[how, var])
                    rr[:, r] = F.rfit(R[r], lam)
                    if var == "kappa":
                        k2[r], f2[r] = F.full(R[r], lam)
                    if how == "main" and frames == "video":
                        q = r if variants else r[third(u["ids"][r]) | ((rr[0, r] > .1) & (var == "kappa"))]
                        if len(q):
                            reg = touch_regressors(s, u, F.frames, ev) if var == "kappa" else None
                            z = null_rfit(F, subset(ev, q), T, lam, rng, regress=reg)
                            th[:, :, q] = percentiles(z if reg is None else z[0])
                            if reg is not None:
                                for j in (0, 1):
                                    out["corr"][j, q] = corr(np.take(R[q], F.frames, axis=1), reg[j])
                                    out["corr_thr"][j, q] = np.percentile(z[1][j], 95, axis=0)
                        if variants:
                            p = r[pick[r]]
                            for e in (1000, 2000, 3000, 4000):
                                g = np.random.default_rng(seed(SEEDC[var], e) + 101 * gi)
                                F2 = Fitter(D[fr], fr, make_folds(u["trial"][fr], g), var, kn[how, var])
                                a = out["seeds"].setdefault((var, e), [np.full((2, N), np.nan, np.float32), np.full((2, 2, N), np.nan, np.float32)])
                                a[0][:, p] = F2.rfit(R[p], lam)
                                a[1][:, :, p] = percentiles(null_rfit(F2, subset(ev, p), T, lam, g))
                            # penalty scale chosen per neuron (M5, open point a)
                            grid = np.stack([F.rfit(R[p], l)[0] for l in LAMBDAS])
                            best = LAMBDAS[grid.argmax(0)]
                            own[:, p] = F.rfit(R[p], best)
                            own_th[:, :, p] = percentiles(null_rfit(F, subset(ev, p), T, best, rng))
                            out["sub"][var, "own-penalty", "video"] = (own, own_th)
                            # events accepted up to 1.5 sigma instead of 1 sigma (sensitivity of the detector)
                            e15 = detect(u["dff"][p], 1.5)
                            loose[:, p] = F.rfit(event_trace(e15, T), lam)
                            loose_th[:, :, p] = percentiles(null_rfit(F, e15, T, lam, rng))
                            out["sub"][var, "events-1.5sigma", "video"] = (loose, loose_th)
                    elif variants:
                        p = r[pick[r]]
                        a = out["sub"].setdefault(tag, (rr, th))
                        th[:, :, p] = percentiles(null_rfit(F, subset(ev, p), T, lam, rng))
                out["r"][tag] = rr
                if how == "main" and frames == "video":
                    out["thr"][var] = th
                if var == "kappa":
                    out["f2"][how, frames] = f2; out["k2"][how, frames] = k2
    out["pick"] = pick
    if pseudo:
        out["pseudo"] = {}
        for var in ("kappa", "theta"):
            D, vid, _ = X["main", var]
            for split, extra in (("pairs", 0), ("halves", 0), ("pairs", 1000), ("pairs", 2000), ("pairs", 3000), ("pairs", 4000))[:None if pseudo is True else 1]:
                out["pseudo"][var, split, extra] = pseudo_sessions(u, groups, R, D, vid, var, kn["main", var], lam, split, extra)
    if neuro:
        out["neuro"] = neurometric(s, u, ev, day, red=None if red is None else is_red(u["ids"], red))
    return out


# ---------------------------------------------------------------- trial-type discrimination (M4)
def trial_tensor(s, u, ev):
    """Event amplitudes at their onsets, ROI x trial x frame from trial start to the reward cue (M4)."""
    ty = dict(zip(s["trial"], s["type"])); st = dict(zip(s["trial"], s["start"]))
    tr = np.array([k for k in np.unique(u["trial"]) if ty.get(k, -1) in (0, 1, 2, 3) and k in s["cue"] and k in s["pole"]])
    cue = np.array([s["cue"][k] for k in tr])
    nb_ = int(np.ceil(np.median(cue) / DT)) + 1
    N, T = u["dff"].shape
    E = np.zeros((N, T), np.float32)
    for i in range(N):
        np.add.at(E[i], ev["on"][i, :ev["n"][i]], ev["amp"][i, :ev["n"][i]])
    out = np.zeros((N, len(tr), nb_), np.float32); samp = np.zeros((len(tr), nb_), bool)
    good = np.zeros((N, len(tr)), bool); bad = np.isnan(u["dff"])
    for j, k in enumerate(tr):
        fr = np.flatnonzero(u["trial"] == k)
        rel = u["t"][fr] - st[k]
        fr, rel = fr[rel < cue[j]], rel[rel < cue[j]]
        b = np.minimum((rel / DT).astype(int), nb_ - 1)
        np.add.at(out, (slice(None), j, b), E[:, fr])
        good[:, j] = bad[:, fr].mean(1) < .5 if len(fr) else False
        c = (np.arange(nb_) + .5) * DT
        samp[j] = (c >= s["pole"][k][0]) & (c <= s["pole"][k][1])
    return out, samp, good, tr, np.array([ty[k] for k in tr])


@nb.njit(cache=False)
def _auc(d, lab):
    o = np.argsort(d); n = len(d)
    r = 0.0; i = 0; n1 = 0
    while i < n:
        j = i
        while j + 1 < n and d[o[j + 1]] == d[o[i]]:
            j += 1
        for k in range(i, j + 1):
            if lab[o[k]]:
                r += (i + j) / 2 + 1; n1 += 1
        i = j + 1
    return (r - n1 * (n1 + 1) / 2) / (n1 * (n - n1)) if 0 < n1 < n else 0.5


@nb.njit(cache=False)
def _dv(P, mean_lab, loo):
    n, B = P.shape
    a = np.zeros(B); b = np.zeros(B); na = 0; nb_ = 0
    for i in range(n):
        if mean_lab[i]:
            a += P[i]; na += 1
        else:
            b += P[i]; nb_ += 1
    d = np.zeros(n)
    for i in range(n):
        x = 0.0; y = 0.0; q = 0.0
        for j in range(B):
            x += P[i, j] * a[j]; y += P[i, j] * b[j]; q += P[i, j] * P[i, j]
        if loo:
            d[i] = (x - q) / max(na - 1, 1) - y / nb_ if mean_lab[i] else x / na - (y - q) / max(nb_ - 1, 1)
        else:
            d[i] = x / na - y / nb_
    return d


@nb.njit(cache=False)
def _discriminate(X, good, called, licked_side, loo, nshuf, sd):
    """AUC and its shuffled 95th percentile per ROI; decision variables."""
    np.random.seed(sd)
    N, n, B = X.shape
    auc = np.zeros(N); thr = np.zeros(N); DV = np.zeros((N, n))
    for i in range(N):
        g = np.flatnonzero(good[i])
        if len(g) < 20:
            thr[i] = 1; continue
        P = np.empty((len(g), B)); c = np.empty(len(g), np.bool_); m = np.empty(len(g), np.bool_)
        for k in range(len(g)):
            P[k] = X[i, g[k]]; c[k] = called[g[k]]; m[k] = licked_side[g[k]]
        d = _dv(P, m, loo)
        for k in range(len(g)):
            DV[i, g[k]] = d[k]
        auc[i] = _auc(d, c)
        q = np.empty(nshuf)
        for s in range(nshuf):
            p = np.random.permutation(len(g))
            q[s] = _auc(_dv(P, m[p], loo), c[p])
        thr[i] = np.percentile(q, 95)
    return auc, thr, DV


def _nb_decode(F, y, rng, nf=5):
    """Percent correct of a Gaussian naive Bayes decoder, 5-fold. F: groups x neurons x trials."""
    n = len(y); fold = np.empty(n, int); fold[rng.permutation(n)] = np.arange(n) % nf
    good = np.zeros(len(F))
    eps = 1e-3 * F.var(2, keepdims=True) + 1e-12
    for f in range(nf):
        te = fold == f; L = []
        for c in (0, 1):
            q = F[:, :, (~te) & (y == c)]
            m, v = q.mean(2, keepdims=True), q.var(2, keepdims=True) + eps
            L.append((-0.5 * ((F[:, :, te] - m) ** 2 / v + np.log(v))).sum(1) + np.log(((~te) & (y == c)).sum()))
        good += ((L[1] > L[0]).astype(int) == y[te]).sum(1)
    return 100 * good / n


def neurometric(s, u, ev, day, seeds=(0, 1000, 2000, 3000, 4000), red=None, main_only=False):
    """M4 for one day, then ensembles of ten (EP, Model-Free Analysis, paragraph 3). With red, a mask of ROIs, also
    with ensembles drawn from those alone, under keys that begin with "red"."""
    X, samp, good, tr, ty = trial_tensor(s, u, ev)
    called = np.isin(ty, (0, 2)); licked = np.isin(ty, (0, 3))
    feats = {"sample": (X * samp[None]).sum(2) / np.maximum(samp.sum(1), 1), "to-cue": X.mean(2)}
    res = {}
    for ml, lab in (("called", called), ("licked", licked))[:1 if main_only else 2]:
        for loo in (False, True)[:1 if main_only else 2]:
            for e in (seeds if ml == "called" and not loo else (0,)):
                sd = (seed("fig6d-neurometric-flat", e) + day) % 2**32
                auc, thr, DV = _discriminate(X, good, called, lab, loo, 100, sd)
                for tag, m in (((), None), (("red",), red)):
                    if tag and m is None:
                        continue
                    m = np.ones(len(auc), bool) if m is None else m
                    sel = np.flatnonzero((auc > thr) & (good.mean(1) > .9) & m)
                    q = dict(n=len(sel), frac=np.mean(auc[m] > thr[m]))
                    if len(sel) >= 10:
                        rng = np.random.default_rng(sd)
                        grp = np.stack([rng.permutation(sel)[:10] for _ in range(100)])
                        for fn, F in dict(dv=DV, **feats).items():
                            p = _nb_decode(F[grp], (~called).astype(int), np.random.default_rng(sd + 1))
                            q[fn] = (p.max(), p.mean())
                    res[tag + (ml, loo, e)] = q
    return res


def neurometric_chance(s, u, ev, day, red=None, nrep=5):
    """The whole of the main reading of neurometric() with the trial labels permuted first: (nrep, 2) best and mean of
    the 100 groups, or with red the same from red-nucleus ROIs alone as well: (nrep, 4)."""
    X, samp, good, tr, ty = trial_tensor(s, u, ev)
    called = np.isin(ty, (0, 2))
    out = np.full((nrep, 4), np.nan)
    for i in range(nrep):
        sd = (seed("fig6d-neurometric-flat", 50000 + 100 * i) + day) % 2**32
        rng = np.random.default_rng(sd)
        y = rng.permutation(called)
        auc, thr, DV = _discriminate(X, good, y, y, False, 100, sd)
        for j, m in enumerate((np.ones(len(auc), bool), red)):
            sel = np.flatnonzero((auc > thr) & (good.mean(1) > .9) & m) if m is not None else []
            if len(sel) >= 10:
                grp = np.stack([rng.permutation(sel)[:10] for _ in range(100)])
                p = _nb_decode(DV[grp], (~y).astype(int), np.random.default_rng(sd + 1))
                out[i, 2 * j:2 * j + 2] = p.max(), p.mean()
    return out


# ---------------------------------------------------------------- further checks of the learning claims
def learning_checks(name, lam, day, six=False, ref=False, realign=None, red=None, parts=("seeds", "chance", "loose", "raw", "own", "readings")):
    """What the second verification round asked for, for one learning session (seeds and detector notebooks).

    six: a session of Figure 6B; ref: day 1 or f-5, the reference days of Figure 6H. Parts:
    seeds     touch and whisking classes of all neurons under the four other seeds (six)
    chance    the decoder with permuted trial labels (six)
    loose     Rfit, tuning curves and classes with events accepted up to 1.5 sigma, and with those of the main reading
    raw       Rfit and tuning curves of the archived dF/F itself, without event detection, and of the same traces moved
              in time by half the session, which no longer belong to the whisker data
              (and the same with the events of the main reading, for comparison)
    own       the same as loose, with the penalty scale chosen for each neuron and the events of the main reading;
              classes only of neurons with a touch Rfit above 0.1
    readings  Rfit with all frames, with the first 6 s of a trial (its frames with whisker video) and with tents at quantiles, and Rfit in halves of the
              reference days (ref) for these three, the looser events and the penalty per neuron"""
    s = load(name)
    if realign:
        s = shift_imaging(s, realign)
    u = s["sub"][0]
    N, T = u["dff"].shape
    ev = detect(u["dff"]); R = event_trace(ev, T)
    groups = fit_groups(u)
    out = dict(name=name, ids=u["ids"], r={}, thr={}, f2={}, pseudo={}, seeds={}, secs={})
    kn, X = {}, {}
    for var in ("kappa", "theta"):
        for how in ("main", "quantile") if "readings" in parts else ("main",):
            kn[how, var] = knots(touch_values(s, var), KNOTS[how][var])
            X[how, var] = design(s, u, var, kn[how, var])
    out["knots"] = kn["main", "kappa"]
    clock = time.time()
    def tick(k):
        nonlocal clock
        out["secs"][k] = out["secs"].get(k, 0) + time.time() - clock; clock = time.time()
    if "loose" in parts:
        e15 = detect(u["dff"], 1.5); R15 = event_trace(e15, T)
        out["rate15"] = np.array([n / (ok.sum() * DT / 1000) for r, ok in groups for n in e15["n"][r]])
    if "raw" in parts:
        Y = prepare(u["dff"])[0]
    for var in ("kappa", "theta"):
        D, vid, _ = X["main", var]
        for k in ("main", "loose", "raw", "raw-moved", "own"):
            out["r"][k, var] = np.full(N, np.nan, np.float32); out["thr"][k, var] = np.full((2, N), np.nan, np.float32); out["f2"][k, var] = np.full((N, NTENT), np.nan, np.float32)
        best = np.full(N, lam)
        for gi, (r, ok) in enumerate(groups):
            fr = np.flatnonzero(vid & ok)
            fold = lambda e=0: np.random.default_rng(seed(SEEDC[var], e) + 101 * gi)
            rng = fold(); F = Fitter(D[fr], fr, make_folds(u["trial"][fr], rng), var, kn["main", var])
            def fit(k, Z, e, l):
                """One response set: Rfit, curve, and shuffles for a fixed third of the neurons (six) and those that may pass Figure S7."""
                out["r"][k, var][r] = x = F.rfit(Z[r], l)[0]
                if var == "kappa":
                    out["f2"][k, var][r] = F.full(Z[r], l)[1]
                if e is not None:
                    q = r[(third(u["ids"][r]) if six and k == "loose" else False) | ((x > .1) & (var == "kappa"))]
                    if len(q):
                        out["thr"][k, var][:, q] = percentiles(null_rfit(F, subset(e, q), T, np.broadcast_to(l, (len(r),))[np.isin(r, q)], rng))[0]
            clock = time.time()
            if "loose" in parts:
                fit("main", R, ev, lam); fit("loose", R15, e15, lam); tick("loose")
            if "raw" in parts:
                fit("raw", Y, None, lam); fit("raw-moved", np.roll(Y, T // 2, 1), None, lam); tick("raw")
            if "own" in parts:
                best[r] = LAMBDAS[np.stack([F.rfit(R[r], l)[0] for l in LAMBDAS]).argmax(0)]
                fit("own", R, ev, best[r]); tick("own")
            if six and "seeds" in parts:
                for e in (1000, 2000, 3000, 4000):
                    g = fold(e); F2 = Fitter(D[fr], fr, make_folds(u["trial"][fr], g), var, kn["main", var])
                    a = out["seeds"].setdefault((var, e), [np.full(N, np.nan, np.float32), np.full((2, N), np.nan, np.float32)])
                    a[0][r] = F2.rfit(R[r], lam)[0]; a[1][:, r] = percentiles(null_rfit(F2, subset(ev, r), T, lam, g))[0]
                tick("seeds")
        if "readings" in parts:
            for how, fk in (("main", "all"), ("main", "6s"), ("quantile", "video")):
                D2, vid2, rel = X[how, var]
                use = dict(video=vid2, all=np.ones(T, bool), **{"6s": vid2 & (rel < 6000)})[fk]
                x = out["r"][how + ", " + fk, var] = np.full(N, np.nan, np.float32)
                for gi, (r, ok) in enumerate(groups):
                    fr = np.flatnonzero(use & ok)
                    x[r] = Fitter(D2[fr], fr, make_folds(u["trial"][fr], np.random.default_rng(seed(SEEDC[var]) + 101 * gi)), var, kn[how, var]).rfit(R[r], lam)[0]
                if ref:
                    out["pseudo"][how + ", " + fk, var] = pseudo_sessions(u, groups, R, D2, use, var, kn[how, var], lam)
                    for e in (1000, 2000, 3000, 4000) if fk == "all" else ():  # the other seeds of the splits, for all frames
                        out["pseudo"][how + ", " + fk, var, e] = pseudo_sessions(u, groups, R, D2, use, var, kn[how, var], lam, extra=e)
            if ref:
                out["pseudo"]["loose", var] = pseudo_sessions(u, groups, R15, D, vid, var, kn["main", var], lam)
                out["pseudo"]["own", var] = pseudo_sessions(u, groups, R, D, vid, var, kn["main", var], best)
            tick("readings")
    if six and "chance" in parts:
        m = None if red is None else is_red(u["ids"], red)
        out["ntrials"] = len(np.unique(u["trial"]))
        out["neuro"] = neurometric(s, u, ev, day, seeds=(0,), red=m, main_only=True)
        out["chance"] = neurometric_chance(s, u, ev, day, m); tick("chance")
    return out


SCAN = 10.0 ** np.arange(-6, 4)  # a wider grid than LAMBDAS, for the controls notebook


def wide_scan(name):
    return penalty_scan(name, grid=SCAN)


def penalty_scan(name, nroi=100, grid=LAMBDAS):
    """Mean Rfit over a random subset of ROIs for each penalty scale (EP, "determined from a cross-validated
    inspection of a random subset of ROIs"): {var: (len(grid), nroi)}."""
    rng = np.random.default_rng(seed(SEEDC["kappa"], 13))
    s = load(name)
    out = {}
    for u in s["sub"][:1]:
        r = np.sort(rng.permutation(len(u["ids"]))[:nroi])
        u.update(ids=u["ids"][r], roi_fov=u["roi_fov"][r], dff=u["dff"][r])
        ev = detect(u["dff"]); R = event_trace(ev, u["dff"].shape[1])
        for var in ("kappa", "theta"):
            kn = knots(touch_values(s, var), KNOTS["main"][var])
            D, vid, _ = design(s, u, var, kn)
            res = np.full((len(grid), len(r)), np.nan)
            for g, ok in fit_groups(u):
                fr = np.flatnonzero(vid & ok)
                F = Fitter(D[fr], fr, make_folds(u["trial"][fr], rng), var, kn)
                for i, l in enumerate(grid):
                    res[i, g] = F.rfit(R[g], l)[0]
            out[var] = res
    return out


# ---------------------------------------------------------------- learning sessions
LEARNING = dict(  # sessions with a single tracked subvolume; an198503_2013_03_13 has no imaging
    an194181=["2013_01_09", "2013_01_10", "2013_01_11", "2013_01_13", "2013_01_14", "2013_01_15", "2013_01_16",
              "2013_01_17", "2013_01_18", "2013_01_19"],
    an194672=["2013_01_31", "2013_02_01", "2013_02_02", "2013_02_04", "2013_02_05", "2013_02_06", "2013_02_07",
              "2013_02_08", "2013_02_10", "2013_02_11", "2013_02_12", "2013_02_13", "2013_02_14", "2013_02_15"],
    an197522=["2013_02_18", "2013_02_19", "2013_02_20", "2013_02_21", "2013_02_22", "2013_02_24", "2013_02_25",
              "2013_02_26", "2013_02_27", "2013_02_28", "2013_03_01", "2013_03_02", "2013_03_03", "2013_03_04",
              "2013_03_05", "2013_03_06", "2013_03_07"],
    an198503=["2013_03_01", "2013_03_02", "2013_03_03", "2013_03_04", "2013_03_05", "2013_03_06", "2013_03_07",
              "2013_03_08", "2013_03_10", "2013_03_11", "2013_03_12", "2013_03_14"])


def day_groups(n):
    """Indices of days 1 and 2, f-5 and f-4, f-1 and f (Figure 6B)."""
    return dict(first=(0, 1), middle=(n - 6, n - 5), final=(n - 2, n - 1))


def learning_jobs(lam, red=None):
    """Arguments of learning_session for every imaging session of the four learning mice. red: {mouse: {ROI: index}}."""
    red = red or {}
    jobs = []
    for m, days in LEARNING.items():
        g = day_groups(len(days))
        six = [d for v in g.values() for d in v]
        for i, d in enumerate(days):
            jobs.append(dict(name=f"{m}_{d}", lam=lam, day=i, variants=i in six,
                             pseudo=i in (0, len(days) - 6), neuro=i in six, realign=REALIGN.get(f"{m}_{d}"), red=red.get(m)))
            if jobs[-1]["realign"]:  # and once as deposited
                jobs.append(dict(name=f"{m}_{d}", lam=lam, day=i, pseudo="first split", neuro=True, red=red.get(m)))
    return sorted(jobs, key=lambda j: -(j.get("variants", 0) + 2 * bool(j.get("pseudo"))))


def run_job(j):
    return learning_session(**j)


def check_jobs(lam, red, parts):
    jobs = []
    for m, days in LEARNING.items():
        n = len(days); six = [d for v in day_groups(n).values() for d in v]
        jobs += [dict(name=f"{m}_{d}", lam=lam, day=i, six=i in six, ref=i in (0, n - 6), realign=REALIGN.get(f"{m}_{d}"), red=red[m], parts=parts) for i, d in enumerate(days)
                 if i in six or "loose" in parts]
    return sorted(jobs, key=lambda j: -(j["six"] + 2 * j["ref"]))


def run_check(j):
    return learning_checks(**j)


def learning_red():
    """{mouse: {ROI: median red index}} of the neurons imaged during learning."""
    names = [f"{m}_{d}" for m, v in LEARNING.items() for d in v]
    maps = dict(zip(names, pool_map(red_session, names)))
    return {m: red_median([maps[f"{m}_{d}"] for d in v]) for m, v in LEARNING.items()}


def rms(a, b):
    return float(np.sqrt(np.mean((a - b) ** 2)))


def curve_stability(curves, rng, ndraw=20000):
    """Figure S7 for touch curves given as {(mouse, ROI): {day: curve}}: the mean RMS difference of each neuron over
    its pairs of days, and two nulls by neuron identity (the readings of figs7-direction-stable): two different neurons
    on any days, and a neuron on one day against another neuron of the mouse on the other day of a pair that occurs."""
    C = {k: v for k, v in curves.items() if len(v) > 1}
    out = dict(n=len(C))
    if len(C) < 4:
        return out
    act = np.array([np.mean([rms(v[a], v[b]) for i, a in enumerate(sorted(v)) for b in sorted(v)[i + 1:]]) for v in C.values()])
    flat = [(k, y) for k, v in C.items() for y in v.values()]
    p = rng.integers(0, len(flat), (ndraw, 2))
    any_ = np.array([rms(flat[a][1], flat[b][1]) for a, b in p if flat[a][0] != flat[b][0]])
    pairs = [(k, a, b) for k, v in C.items() for a in v for b in v if a != b]
    on = {}
    for k, v in C.items():
        for d in v:
            on.setdefault((k[0], d), []).append(k)
    same = []
    for i in rng.integers(0, len(pairs), ndraw):
        k, a, b = pairs[i]
        q = on[k[0], b]
        o = q[rng.integers(len(q))]
        if o != k:
            same.append(rms(C[k][a], C[o][b]))
    out["mean"] = act.mean()
    for lab, null in (("any days", any_), ("same day pairs", np.array(same))):
        if len(null) > 100:
            c = np.percentile(null, 5)
            out[lab] = dict(median=np.median(null), mean=null.mean(), p5=c, below=100 * np.mean(act < c), below_median=100 * np.mean(act < np.median(null)))
    return out


def stability_line(o):
    """One line of text for the result of curve_stability."""
    if "mean" not in o:
        return f"neurons on two or more days {o['n']}, too few"
    return f"neurons on two or more days {o['n']}; mean RMS {o['mean']:.3f}; " + "; ".join(
        f"null of {k}, median {o[k]['median']:.3f}, mean {o[k]['mean']:.3f}, 5th percentile {o[k]['p5']:.3f}, neurons below it {o[k]['below']:.0f}% (below the median {o[k]['below_median']:.0f}%)"
        for k in ("any days", "same day pairs") if k in o)


# ---------------------------------------------------------------- behaviour and inventory, one pass over a file
def whisking_amplitude(theta, fs=500.0, band=(6, 60)):
    """Hilbert amplitude of band-passed whisker angle. The band is the usual one for mouse whisking
    (Huber et al., 2012, which the Supplemental Experimental Procedures cite); ASSUMED, not in the paper."""
    from scipy.signal import butter, hilbert, sosfiltfilt
    return np.abs(hilbert(sosfiltfilt(butter(2, band, "bandpass", fs=fs, output="sos"), theta)))


def survey(name, struct=None):
    """Inventory, behaviour and whisker measures of one session; the imaging arrays are dropped."""
    st = raw_struct(name) if struct is None else struct
    s = load(name, struct=st)
    keep = {k: s[k] for k in ("name", "mouse", "trial", "start", "type", "typestr", "meta", "pole", "cue",
                              "whisker_labels", "touch_labels", "valid_whisker")}
    keep["n_touches"] = {l: len(x) // 2 for l, x in zip(s["touch_labels"], s["touches"])}
    keep["sub"] = [dict(fov=u["fov"], single=u["single"], ids=u["ids"], roi_fov=u["roi_fov"], T=len(u["t"]),
                        dt=float(np.median(np.diff(u["t"]))), trial=np.unique(u["trial"]), valid=u["valid"],
                        nan=float(np.isnan(u["dff"]).mean()), nan_rows=int((np.isnan(u["dff"]).mean(1) > .9).sum()),
                        minmax=(float(np.nanmin(u["dff"])), float(np.nanmax(u["dff"]))), fields=u["fov"],
                        head=u["dff"][0, :40].copy()) for u in s["sub"]]
    ts = st.timeSeriesArrayHash
    keep["series"] = [str(x) for x in A(ts.keyNames)]
    keep["event_series"] = [str(x) for x in A(st.eventSeriesArrayHash.keyNames)]
    keep["roi_keys"] = sorted({f for d in A(ts.descrHash)[1:] for p in A(d.value[0]) for f in p._fieldnames})
    keep["hash_keys"] = sorted({str(k) for d in A(ts.descrHash)[1:] for k in A(d.keyNames)})
    # whisker measures per trial
    stt = dict(zip(s["trial"], s["start"])); ty = dict(zip(s["trial"], s["type"]))
    rows, vec, vt = [], [], []
    wtr = s["wtrial"]
    amp = None
    grid = np.arange(100, 6500, 10.0)
    for k in np.unique(wtr):
        a, b = np.searchsorted(wtr, k), np.searchsorted(wtr, k, "right")
        if k not in stt or b - a < 1000:
            continue
        th, t = s["theta"][a:b], s["wt"][a:b] - stt[k]
        h = whisking_amplitude(th)
        p = s["pole"].get(int(k), (np.nan, np.nan))
        m = (t >= p[0]) & (t <= p[1])
        rows.append((k, np.ptp(th), np.ptp(th[m]) if m.sum() > 10 else np.nan, h.max(), np.percentile(th, 99) - np.percentile(th, 1), np.abs(th).max()))
        vec.append(np.interp(grid, t, th).astype(np.float32)); vt.append((ty[k], p[0], p[1]))
    keep["whisk_rows"] = np.array(rows, float).reshape(-1, 6)
    if len(s["sub"]) <= 1 and vec:  # training videography: stereotypy (Supplemental Experimental Procedures)
        V, vt = np.array(vec), np.array(vt)
        out = {}
        for win in ("trial", "sample"):
            g = np.ones(len(grid), bool) if win == "trial" else (grid >= np.nanmedian(vt[:, 1])) & (grid <= np.nanmedian(vt[:, 2]))
            num = den = 0.0
            for c in range(4):  # left and right, correct and error
                X = V[vt[:, 0] == c][:, g]
                if len(X) < 3:
                    continue
                r = np.array([np.corrcoef(x, X.mean(0))[0, 1] for x in X])
                num += len(X) * np.nanmean(r ** 2); den += len(X)
            out[win] = num / den
        keep["stereotypy"] = out
    touch, kr = s["touch"], np.abs(s["kappa_raw"])
    lab = [l for l in s["touch_labels"]]
    keep["kappa"] = dict(outside_median=float(np.nanmedian(kr[~touch])), outside_nonzero=float(np.mean(kr[~touch] > 0)),
                         inside_median=float(np.nanmedian(kr[touch])) if touch.any() else np.nan)
    sg = {}
    sp = SPARED[name[:8]]
    for l, x in zip(s["touch_labels"], s["touches"]):
        if len(s["touch_labels"]) > 2 and l.split(" for ")[-1] != sp or len(x) < 2:
            continue
        i = np.concatenate([np.arange(a, b) for a, b in zip(np.searchsorted(s["wt"], x[0::2] - .5), np.searchsorted(s["wt"], x[1::2] + .5))])
        sg[l.split()[0]] = float(np.nanmean(s["kappa_raw"][i]))
    keep["kappa_sign"] = sg
    keep["theta_range"] = np.nanpercentile(s["theta"], [0, 1, 50, 99, 100])
    keep["dt_whisker"] = float(np.median(np.diff(s["wt"])))
    keep["clock"] = clock_check(s)
    keep["file_offset"] = file_offsets(st)
    return keep


def file_offsets(struct):
    """Number in the source image file's name minus trial number, per recording: [(subvolume, first trial, offset)
    at the start and at every change]. It stays constant in a session whose trials are labelled consistently."""
    h = struct.timeSeriesArrayHash
    out = []
    for v in A(h.value)[1:]:
        q = [q for q in _cells(v.imagingPlane) if len(A(q.sourceFileList)) and np.isin(A(q.ids), A(v.ids)).all()]
        if not q:
            continue
        num = np.array([int("".join(c for c in str(x).split("_")[-1].split(".")[0] if c.isdigit()) or -1) for x in A(q[0].sourceFileList)])
        i = np.atleast_2d(np.asarray(q[0].sourceFileFrameIdx, float))[0]
        g = np.isfinite(i) & (i >= 1) & (i <= len(num))
        if g.any():
            tr = np.asarray(v.trial)[g].astype(int)
            d = num[i[g].astype(int) - 1] - tr
            c = np.r_[0, np.flatnonzero(np.diff(d)) + 1]
            out.append((str(A(q[0].sourceFileList)[0]).split("fov_")[-1][:5], [(int(tr[k]), int(d[k])) for k in c]))
    return out


# imaging trials before this one are labelled one too high: part of a session (learning notebook), a whole one (first notebook)
REALIGN = {"an194672_2013_01_31": 163, "an171923_2012_06_04": 10**6}


def clock_by_subvolume(name, shifts=range(-3, 4), realign=False):
    """clock_check for each subvolume of a session, the file offsets, and the check of the video against the trial
    table: |r| over trials between the curvature load and the side the trial called for, per shift."""
    st = raw_struct(name)
    s = load(name, struct=st)
    if realign:
        s = shift_imaging(s, REALIGN[name])
    rows = [(str(u["roi_fov"][0])[:2], int(u["trial"].min()), int(u["trial"].max()), clock_check(dict(s, sub=[u]), shifts))
            for u in s["sub"] if not u["single"]]
    side = {k: x % 2 for k, x in zip(s["trial"], s["type"]) if x >= 0}
    w = s["wtrial"]
    q = {k: np.abs(s["kappa"][np.searchsorted(w, k):np.searchsorted(w, k, "right")]).sum() for k in np.unique(w)}
    video = []
    for sh in shifts:
        x, y = np.array([(v, side[k + sh]) for k, v in q.items() if k + sh in side], float).T
        video.append(abs(np.corrcoef(x.argsort().argsort(), y)[0, 1]) if x.std() > 0 and y.std() > 0 else np.nan)
    return dict(name=name, rows=sorted((r for r in rows if np.any(r[3])), key=lambda r: r[1]), offsets=file_offsets(st), video=np.array(video))


def clock_check(s, shifts=range(-4, 5)):
    """Correlation, over trials, of each ROI's dF/F rise after the pole with the curvature load of the trial that
    many trials later; mean of the top 5% of ROIs per shift. It peaks at 0 when imaging and video agree."""
    st = dict(zip(s["trial"], s["start"]))
    load_ = {}
    for k in np.unique(s["wtrial"]):
        a, b = np.searchsorted(s["wtrial"], k), np.searchsorted(s["wtrial"], k, "right")
        load_[k] = np.abs(s["kappa"][a:b]).sum()
    acc, n = np.zeros(len(shifts)), 0
    for u in s["sub"]:
        D = u["dff"][np.isnan(u["dff"]).mean(1) < .5]
        tr = np.unique(u["trial"])
        if len(D) < 20 or len(tr) < 18:
            continue
        rel = u["t"] - np.array([st.get(k, np.nan) for k in u["trial"]])
        with np.errstate(all="ignore"):
            import warnings
            warnings.simplefilter("ignore")
            Y = np.nan_to_num(np.stack([np.nanmean(D[:, (u["trial"] == k) & (rel > 1500) & (rel < 4000)], 1)
                                        - np.nanmean(D[:, (u["trial"] == k) & (rel < 1300)], 1) for k in tr], 1))
        res = []
        for sh in shifts:
            x = np.array([load_.get(k + sh, np.nan) for k in tr])
            g = np.isfinite(x)
            # ranks of the load, so that single tracking errors in the curvature do not decide
            x = x[g].argsort().argsort().astype(float) if g.sum() > 9 and x[g].std() > 0 else None
            c = corr(Y[:, g], x) if x is not None else np.zeros(len(Y))
            res.append(np.sort(c)[-max(1, len(c) // 20):].mean())
        acc += res; n += 1
    return acc / max(n, 1)


def touch_regressors(s, u, frames, ev):
    """The two correlation-based touch measures of discussion-correlation-more-touch, per frame: mean |curvature
    change| in the frame, and a binary touch trace convolved with the ROIs' median event decay."""
    T = len(u["t"])
    e = np.append(u["t"], u["t"][-1] + DT) - DT / 2
    i = np.searchsorted(e, s["wt"]) - 1
    ok = (i >= 0) & (i < T)
    ok[ok] = np.abs(s["wt"][ok] - u["t"][i[ok]]) < DT
    n = np.maximum(np.bincount(i[ok], minlength=T), 1)
    k = np.bincount(i[ok], np.abs(s["kappa"][ok]), T) / n
    b = (np.bincount(i[ok], s["touch"][ok].astype(float), T) > 0).astype(float)
    used = np.concatenate([ev["tid"][q, :ev["n"][q]] for q in range(len(ev["n"]))]) if len(ev["n"]) else np.array([0])
    tau = float(np.median(BANK_PAR[used, 1])) if len(used) else 14.0
    c = np.convolve(b, np.exp(-np.arange(int(5 * tau)) / tau))[:T]
    return [k[frames], c[frames]] if frames is not None else [k, c]


def session_names():
    return sorted(k.split("/")[-1][:-len("_data_struct.mat")] for k in listing("ssc-2/live/mat_files/") if k.endswith(".mat"))


# ---------------------------------------------------------------- volume imaging, pooled over sessions
def als2(G, C, lam, w0, nit=NIT, chunk=256):
    """The two-variable model z = f1(angle)*k1 + f2(curvature)*k2 by alternating least squares.

    G: (448, 448), angle block first. Returns K (M, 2, 14), W (M, 2, 16)."""
    M = len(C); L, I = NLAG, NTENT
    g = G.reshape(2, L, I, 2, L, I).astype(np.float32)
    DL = 2 * np.eye(L) - np.eye(L, k=1) - np.eye(L, k=-1); DI_ = 2 * np.eye(I) - np.eye(I, k=1) - np.eye(I, k=-1)
    PK = lam * np.kron(np.eye(2), DL); PW = lam * np.kron(np.eye(2), DI_)
    Ko, Wo = np.zeros((M, 2, L)), np.zeros((M, 2, I))
    for a in range(0, M, chunk):
        c = C[a:a + chunk].reshape(-1, 2, L, I)
        m = len(c); w = np.tile(np.asarray(w0, np.float32)[None], (m, 1, 1)); k = np.zeros((m, 2, L), np.float32)
        for it in range(nit + 1):
            H = np.empty((m, 2 * L, 2 * L))
            for v in (0, 1):
                for u in (0, 1):
                    x = (w[:, v] @ g[v, :, :, u].transpose(1, 0, 2, 3).reshape(I, -1)).reshape(m, L * L, I)
                    H[:, v * L:(v + 1) * L, u * L:(u + 1) * L] = (x @ w[:, u, :, None]).reshape(m, L, L)
            k = np.linalg.solve(H + PK, np.einsum("mvli,mvi->mvl", c, w).reshape(m, -1, 1))[..., 0].reshape(m, 2, L).astype(np.float32)
            if it == nit:
                break
            H = np.empty((m, 2 * I, 2 * I))
            for v in (0, 1):
                for u in (0, 1):
                    x = (k[:, v] @ g[v, :, :, u].transpose(0, 1, 3, 2).reshape(L, -1)).reshape(m, I * I, L)
                    H[:, v * I:(v + 1) * I, u * I:(u + 1) * I] = (x @ k[:, u, :, None]).reshape(m, I, I)
            w = np.linalg.solve(H + PW, np.einsum("mvli,mvl->mvi", c, k).reshape(m, -1, 1))[..., 0].reshape(m, 2, I).astype(np.float32)
            lo, hi = w.min(2, keepdims=True), w.max(2, keepdims=True)
            w = np.where(hi - lo > 1e-10, (w - lo) / np.maximum(hi - lo, 1e-10), np.asarray(w0, np.float32)[None])
        Ko[a:a + chunk], Wo[a:a + chunk] = k, w
    return Ko, Wo


def sample_rois(ids, frac):
    """A fixed pseudo-random share of a mouse's ROIs."""
    return ((np.asarray(ids).astype(np.uint64) + np.uint64(77)) * np.uint64(2654435761) % np.uint64(2**32)).astype(float) / 2**32 < frac


def volume_session(name, frac=0.2):
    """survey(), plus what the pooled fits need: events of a share of the ROIs, and event counts of all."""
    st = raw_struct(name)
    out = survey(name, struct=st)
    s = load(name, struct=st)
    if name in REALIGN:
        s = shift_imaging(s, REALIGN[name])
    out["red"] = red_index(st)
    del st
    out["data"] = dict(name=name, trial=s["trial"], start=s["start"], type=s["type"], wt=s["wt"], wtrial=s["wtrial"].astype(np.int32), theta=s["theta"],
                       kappa=s["kappa"], touch=s["touch"], sub=[])
    for u, keep in zip(s["sub"], out["sub"]):
        if u["single"]:
            continue
        ev = detect(u["dff"])
        bad = np.isnan(u["dff"])
        keep["n_events"] = ev["n"]; keep["seconds"] = (~bad).sum(1) * DT / 1000
        keep["flip_rate"] = float(detect(u["dff"][::10], flip=True)["n"].sum() / max((~bad[::10]).sum() * DT / 1000, 1))
        q = np.flatnonzero(sample_rois(u["ids"], frac) & (bad.mean(1) < .9))
        good = {f: bad[(u["roi_fov"] == f) & (bad.mean(1) < .9)].mean(0) < .5 for f in np.unique(u["roi_fov"][q])}
        out["data"]["sub"].append(dict(fov=u["fov"], t=u["t"], trial=u["trial"], ids=u["ids"][q], roi_fov=u["roi_fov"][q],
                                       ev=subset(ev, q), good=good))
    return out


def volume_plane(args):
    """Pooled fits (M5) of the sampled ROIs of one imaging plane over all sessions that imaged it."""
    mouse, plane, parts, kn, lam, nmax = args
    ids = np.unique(np.concatenate([p["ids"] for _, p in parts]))
    ids = ids[np.all([np.isin(ids, p["ids"]) for _, p in parts], 0)]  # ROIs present in every one of its sessions
    ids = np.sort(np.random.default_rng(seed("fig8b-direction-tuned")).permutation(ids)[:nmax])
    if len(ids) == 0:
        return None
    X = {k: [] for k in kn}; use, trial, on, amp, tid, T0, reg = [], [], [], [], [], 0, [[], []]
    N = len(ids); cols = [[] for _ in range(N)]
    for j, (s, p) in enumerate(parts):
        r = np.searchsorted(p["ids"], ids)
        T = len(p["t"])
        u = dict(t=p["t"], trial=p["trial"])
        for k in kn:
            D, vid, _ = design(s, u, k[1], kn[k])
            X[k].append(D)
        use.append(vid & p["good"][plane]); trial.append(p["trial"] + 10000 * j)
        g = touch_regressors(s, u, None, subset(p["ev"], r))
        for q in (0, 1):
            reg[q].append(g[q])
        for i, e in enumerate(r):
            n = p["ev"]["n"][e]
            cols[i].append((p["ev"]["on"][e, :n] + T0, p["ev"]["amp"][e, :n], p["ev"]["tid"][e, :n]))
        T0 += T
    n = np.array([sum(len(c[0]) for c in q) for q in cols]); m = max(n.max(), 1)
    ev = dict(on=np.zeros((N, m), np.int32), amp=np.zeros((N, m), np.float32), tid=np.zeros((N, m), np.int16), n=n.astype(np.int64))
    for i, q in enumerate(cols):
        for f, z in zip(("on", "amp", "tid"), zip(*q)):
            ev[f][i, :n[i]] = np.concatenate(z)
    fr = np.flatnonzero(np.concatenate(use)); trial = np.concatenate(trial); reg = [np.concatenate(g) for g in reg]
    R = event_trace(ev, T0)
    out = dict(mouse=mouse, plane=plane, ids=ids, n_events=n, ntrials=len(np.unique(trial[fr])), frames=len(fr), r={}, thr={})
    out["task"] = task_related(parts, ev)
    out["range_kappa"] = np.round(kn["range", "kappa"][[0, -1]], 4).tolist()
    F = {}
    for var, c in (("kappa", SEEDC["kappa"]), ("theta", SEEDC["theta"])):
        rng = np.random.default_rng(seed("fig3d-principal-touch-whisking-equal") + int(plane) + (var == "theta") * 7)
        F[var] = f = Fitter(np.concatenate(X["main", var])[fr], fr, make_folds(trial[fr], rng), var, kn["main", var])
        out["r"][var] = f.rfit(R, lam)[0]
        if var == "kappa":
            g = [x[f.frames] for x in reg]
            z, c = null_rfit(f, ev, T0, lam, rng, regress=g)
            out["corr"] = np.stack([corr(np.take(R, f.frames, axis=1), x) for x in g])
            out["corr_thr"] = np.percentile(c, 95, axis=1)
            few = np.arange(min(N, 12)); out["seeds"] = {}
            for e in (1000, 2000, 3000, 4000):
                rg = np.random.default_rng(seed("discussion-correlation-more-touch", e) + int(plane))
                f2 = Fitter(np.concatenate(X["main", var])[fr], fr, make_folds(trial[fr], rg), var, kn["main", var])
                z2, c2 = null_rfit(f2, subset(ev, few), T0, lam, rg, regress=[x[f2.frames] for x in reg])
                out["seeds"][e] = (f2.rfit(R[few], lam)[0] > np.percentile(z2[0], 95, axis=0), out["corr"][:, few] > np.percentile(c2, 95, axis=1))
        else:
            z = null_rfit(f, ev, T0, lam, rng)
        out["thr"][var] = percentiles(z)[0]
    touch = out["r"]["kappa"] > out["thr"]["kappa"][0]; whisk = out["r"]["theta"] > out["thr"]["theta"][0]
    out["f2"] = {("main", "alone"): F["kappa"].full(R, lam)[1]}
    Z = R[:, fr]; sd = Z.std(1, keepdims=True); sd[sd < 1e-9] = 1
    for how in ("main", "range"):
        B = np.concatenate([np.concatenate(X["main", "theta"])[fr], np.concatenate(X[how, "kappa"])[fr]], 1)
        G = B.T @ B
        w0 = np.stack([start_shape("theta", kn["main", "theta"]), start_shape("kappa", kn[how, "kappa"])])
        K, W = als2(G, (Z / sd) @ B, lam, w0)
        out["f2"][how, "both"] = W[:, 1]
        if how == "range":
            Fr = Fitter(B[:, NLAG * NTENT:], fr, make_folds(trial[fr], np.random.default_rng(0)), "kappa", kn[how, "kappa"])
            out["f2"][how, "alone"] = Fr.full(R, lam)[1]
        else:
            out["norm"] = np.linalg.norm(K, axis=2)  # angle, curvature; responses in SD units
            q = np.flatnonzero(touch & ~whisk)
            out["norm_null"] = np.full((5, N, 2), np.nan)
            for i, e in enumerate((0, 1000, 2000, 3000, 4000)):
                if len(q):
                    S = shuffled_traces(subset(ev, q), T0, 100, np.random.default_rng(seed("discussion-no-position-tuning", e) + int(plane)))
                    S = S[:, :, fr].reshape(-1, len(fr)); ss = S.std(1, keepdims=True); ss[ss < 1e-9] = 1
                    k = als2(G, (S / ss) @ B, lam, w0)[0]
                    out["norm_null"][i, q] = np.percentile(np.linalg.norm(k, axis=2).reshape(100, len(q), 2), 95, axis=0)
    return out


@nb.njit(cache=False)
def _task_peak(on, n, amp_trial, amp_bin, ntr, nbin, nshuf, scope, lo, hi, sd):
    """Peak fraction of trials with an event in a time bin, and its shuffled 95th percentile, for one trial type.
    amp_trial: trial index of each frame, -1 outside the trials of the type; amp_bin: its time bin, -1 past 10 s.
    scope 0: each event goes to a random frame of its own trial; 1: to a random frame of the whole recording."""
    np.random.seed(sd)
    N, T = len(n), len(amp_trial)
    peak = np.zeros(N); thr = np.zeros(N)
    stamp = np.zeros((max(ntr, 1), nbin), np.int64); k = 0
    cnt = np.zeros(nbin); q = np.zeros(nshuf)
    for i in range(N):
        for s in range(-1, nshuf):
            k += 1; cnt[:] = 0; m = 0.0
            for e in range(n[i]):
                f = on[i, e]
                if s >= 0:
                    f = np.random.randint(0, T) if scope else np.random.randint(lo[f], hi[f])
                t, b = amp_trial[f], amp_bin[f]
                if t < 0 or b < 0 or stamp[t, b] == k:
                    continue
                stamp[t, b] = k; cnt[b] += 1
                if cnt[b] > m:
                    m = cnt[b]
            if s < 0:
                peak[i] = m / max(ntr, 1)
            else:
                q[s] = m / max(ntr, 1)
        thr[i] = np.percentile(q, 95)
    return peak, thr


def task_related(parts, ev, nshuf=10000, extra=0):
    """M3 for the ROIs of one plane, pooled over its sessions: (2 shuffle scopes, N), true when the peak exceeds the
    95th percentile of the shuffled peaks for correct left or correct right trials. Bins of one frame, 0 to 10 s."""
    lab, tid, lo, hi, T0 = [], [], [], [], 0
    base = 0
    for s, p in parts:
        st, ty = dict(zip(s["trial"], s["start"])), dict(zip(s["trial"], s["type"]))
        tr = p["trial"]
        c = np.r_[0, np.flatnonzero(np.diff(tr)) + 1, len(tr)]
        for a, b in zip(c[:-1], c[1:]):
            rel = ((p["t"][a:b] - st.get(tr[a], np.nan)) / DT)
            rel = np.where(np.isfinite(rel) & (rel >= 0) & (rel < 70), rel, -1).astype(int)
            lab.append(rel); tid.append(np.full(b - a, base)); base += 1
            lo.append(np.full(b - a, T0 + a)); hi.append(np.full(b - a, T0 + b))
            tid[-1] = np.stack([tid[-1], np.full(b - a, ty.get(tr[a], -1))])
        T0 += len(tr)
    lab, tid, lo, hi = np.concatenate(lab), np.concatenate(tid, 1), np.concatenate(lo), np.concatenate(hi)
    out = np.zeros((2, len(ev["n"])), bool)
    for scope in (0, 1):
        for side in (0, 1):  # HitL, HitR
            g = tid[1] == side
            u = np.unique(tid[0][g])
            if len(u) < 5:
                continue
            t = np.where(g, np.searchsorted(u, tid[0]), -1); t[~g] = -1
            peak, thr = _task_peak(ev["on"].astype(np.int64), ev["n"], t, lab, len(u), 70, nshuf, scope, lo, hi, (seed("fig3b-task-related", extra) + scope * 2 + side) % 2**32)
            out[scope] |= peak > thr
    return out


_SHARED = {}


def _plane_job(key):
    return volume_plane(_SHARED[key])


def survey_or_volume(name):
    learning = name in {f"{m}_{d}" for m, v in LEARNING.items() for d in v} | {"an198503_2013_03_13"}
    return survey(name) if learning else volume_session(name, frac=0.35)


def run_volume(sessions, lam, nmax=80, procs=4, only=None, mice=None, skip=()):
    """volume_plane for every imaging plane of the volume mice. Workers are forked, so that the pooled
    data are shared and not copied."""
    import multiprocessing as mp
    _SHARED.clear()
    for m in mice or SPARED:
        D = [s["data"] for s in sessions if s["mouse"] == m and "data" in s and s["name"] not in ("an198503_2013_03_21", *skip)]
        if not D:
            continue
        kn = {("main", "kappa"): np.linspace(*FIG_KAPPA, NTENT),
              ("range", "kappa"): knots(np.concatenate([d["kappa"][d["touch"]] for d in D]), "range"),
              ("main", "theta"): knots(np.concatenate([d["theta"] for d in D]), "range")}
        planes = {}
        for d in D:
            w = {k: v for k, v in d.items() if k != "sub"}
            for u in d["sub"]:
                for f in np.unique(u["roi_fov"]):
                    q = u["roi_fov"] == f
                    planes.setdefault(f, []).append((w, dict(t=u["t"], trial=u["trial"], ids=u["ids"][q], ev=subset(u["ev"], q), good=u["good"])))
        for f, v in planes.items():
            _SHARED[m, f] = (m, f, v, kn, lam, nmax)
    keys = sorted(_SHARED)[:only]
    with mp.get_context("fork").Pool(procs) as p:
        out = p.map(_plane_job, keys, chunksize=1)
    _SHARED.clear()
    return [o for o in out if o is not None]


# ---------------------------------------------------------------- raw frames: the neuropil correction
RAW = "ssc-2/live/raw_data/"


def raw_planes():
    """{session: {plane: key}} of the raw imaging in ssc-2."""
    out = {}
    for k in listing(RAW):
        if "/imaging/fov_" in k:
            p = k.split("/")
            out.setdefault(p[3], {})[p[-1][4:9]] = k
    return out


def raw_jobs(surveys, raw, lam, nmax=150, per_mouse=2):
    """The planes to read: per mouse, the planes with the most ROIs in the session with raw frames. A rule fixed
    before any result was seen. A session without a single touch cannot be fitted and is left out."""
    jobs = []
    for s in surveys:
        if s["name"] not in raw or not sum(s["n_touches"].values()):
            continue
        n = {}
        for u in s["sub"]:
            if not u["single"]:
                for f, c in zip(*np.unique(u["roi_fov"], return_counts=True)):
                    n[str(f)] = int(c)
        best = sorted((f for f in n if f in raw[s["name"]]), key=lambda f: -n[f])[:per_mouse]
        jobs += [(s["name"], f, raw[s["name"]][f], lam, nmax) for f in best]
    return jobs


def tiff_green(b):
    """The first-channel frames of one registered two-channel file (uncompressed, 512 x 512, 16 bit).
    Frames alternate between the green and the red channel."""
    import struct
    off, at = struct.unpack("<I", b[4:8])[0], []
    while off:
        n = struct.unpack("<H", b[off:off + 2])[0]
        for i in range(n):
            tag, typ, cnt, val = struct.unpack("<HHII", b[off + 2 + 12 * i:off + 14 + 12 * i])
            if tag == 273:
                at.append(struct.unpack("<I", b[val:val + 4])[0] if cnt > 1 else val)
            elif tag == 259 and val & 0xffff != 1:
                raise ValueError("compressed file")
        off = struct.unpack("<I", b[off + 2 + 12 * n:off + 6 + 12 * n])[0]
    return np.stack([np.frombuffer(b, "<u2", 512 * 512, a) for a in at[::2]])


def sliding_percentile(F, p, trial_gap=None, W=1260, step=90):
    """F0: a percentile in a 3 min sliding window (EP, Calcium Imaging Analysis, step 4)."""
    T = F.shape[1]
    c = np.arange(0, T, step)
    v = np.stack([np.percentile(F[:, max(0, a - W // 2):a + W // 2], p, axis=1) for a in c], 1)
    return np.stack([np.interp(np.arange(T), c, x) for x in v]).astype(np.float32)


def raw_plane(args):
    """One plane from its raw frames: ROI and peri-somatic neuropil fluorescence, dF/F without and with the
    correction, and the touch classes (M5, 95th percentile) of both."""
    import tarfile
    from scipy.ndimage import distance_transform_edt
    name, plane, key, lam, nmax = args
    s = raw_struct(name)
    sess = load(name, struct=s)
    h = s.timeSeriesArrayHash
    for v, d in zip(A(h.value)[1:], A(h.descrHash)[1:]):
        q = [q for q in _cells(v.imagingPlane) if len(A(q.sourceFileList)) and "fov_" + plane in str(A(q.sourceFileList)[0])
             and np.isin(A(q.ids), A(v.ids)).all()]
        if q:
            break
    q, ids = q[0], A(q[0].ids).astype(int)
    rois = {int(r.id): A(r.indicesWithinImage).astype(int) - 1 for p in A(d.value[0]) if hasattr(p, "rois") for r in A(p.rois)}
    red = red_index(s)
    files = [str(f).split("/")[-1] for f in A(q.sourceFileList)]
    idx = np.asarray(q.sourceFileFrameIdx).astype(int)  # file number and frame number of each time point
    cube = {}
    with urllib.request.urlopen(BUCKET + key, timeout=300) as r, tarfile.open(fileobj=r, mode="r|gz") as tar:
        for m in tar:
            f = m.name.split("/")[-1]
            if m.isfile() and f in files:
                cube[files.index(f)] = tiff_green(tar.extractfile(m).read())
    T = idx.shape[1]
    ok = np.array([a - 1 in cube and 1 <= b <= len(cube[a - 1]) for a, b in idx.T])
    # pixel lists are column-major (MATLAB); frames are stored row by row
    flat = {i: (rois[i] % 512) * 512 + rois[i] // 512 for i in ids}
    # correlation of each pixel with its right and lower neighbour, over every third frame
    M = np.concatenate([cube[f][::3] for f in sorted(cube)]).reshape(-1, 512, 512).astype(np.float32)
    M -= M.mean(0)
    sd = np.sqrt((M ** 2).mean(0)) + 1e-6
    hc = np.zeros((512, 512), np.float32)
    cx = np.einsum("tij,tij->ij", M[:, :, :-1], M[:, :, 1:]) / len(M) / (sd[:, :-1] * sd[:, 1:])
    cy = np.einsum("tij,tij->ij", M[:, :-1], M[:, 1:]) / len(M) / (sd[:-1] * sd[1:])
    hc[:, :-1] = np.maximum(hc[:, :-1], cx); hc[:, 1:] = np.maximum(hc[:, 1:], cx)
    hc[:-1] = np.maximum(hc[:-1], cy); hc[1:] = np.maximum(hc[1:], cy)
    del M
    taken = np.zeros(512 * 512, bool)
    for p in flat.values():
        taken[p] = True
    free = ~taken & (hc.ravel() <= .2)
    um = 600 / 512
    ids = np.sort(np.random.default_rng(seed("figs3d-neuropil-correction", 5)).permutation(ids)[:nmax])
    masks, rings = [], []
    for i in ids:
        g = np.ones(512 * 512, bool); g[flat[i]] = False
        dist = distance_transform_edt(g.reshape(512, 512)).ravel() * um
        ring = (dist > 3) & (dist <= 13)
        masks.append(flat[i]); rings.append(np.flatnonzero(ring & free))
    keep = np.array([len(r) >= 30 for r in rings])
    from scipy.sparse import csr_matrix
    def mat(L):
        return csr_matrix((np.concatenate([np.full(len(x), 1 / max(len(x), 1)) for x in L]),
                           (np.repeat(np.arange(len(L)), [len(x) for x in L]), np.concatenate(L))), (len(L), 512 * 512)).astype(np.float32)
    mr, mn = mat(masks), mat(rings)
    F, B = np.full((len(ids), T), np.nan, np.float32), np.full((len(ids), T), np.nan, np.float32)
    for f, c in cube.items():
        t = np.flatnonzero(ok & (idx[0] - 1 == f))
        c = c[idx[1, t] - 1].astype(np.float32).T
        F[:, t], B[:, t] = mr @ c, mn @ c
    del cube
    F, B, ids = F[keep], B[keep], ids[keep]
    row = np.searchsorted(A(v.ids).astype(int), ids)
    own = np.atleast_2d(v.valueMatrix)[row].astype(np.float32)
    use = ok & (np.isnan(own).mean(0) < .5)
    F[:, ~ok] = np.nanmedian(F, 1)[:, None]; B[:, ~ok] = np.nanmedian(B, 1)[:, None]
    D = {}
    for how, p in (("5th", 5), ("median", 50)):
        f0 = sliding_percentile(F, p)
        D["uncorrected", how] = (F - f0) / np.maximum(f0, 1)
        C = F - B
        b = sliding_percentile(C, p)
        D["corrected", how] = np.maximum(C - b, 0) / np.maximum(f0, 1)
        D["corrected, not clipped", how] = (C - b) / np.maximum(f0, 1)
    D["as archived", "-"] = np.nan_to_num(own)
    u = dict(t=np.asarray(v.time, float), trial=np.asarray(v.trial).astype(int))
    kn = knots(touch_values(sess, "kappa"), KNOTS["main"]["kappa"])
    X, vid, _ = design(sess, u, "kappa", kn)
    fr = np.flatnonzero(vid & use)
    out = dict(name=name, mouse=name[:8], plane=plane, ids=ids, red=is_red(ids, red), n_all=len(flat), frames=len(fr), missing=int((~ok).sum()), ntrials=len(np.unique(u["trial"][fr])),
               excluded=float((hc > .2).mean()), ring=float(np.median([len(r) for r in rings])), r={}, thr={}, rate={}, match={}, level=(float(np.median(F)), float(np.median(B))))
    g = np.isfinite(own) & use
    for k, x in D.items():
        out["match"][k] = np.array([np.corrcoef(x[i, g[i]], own[i, g[i]])[0, 1] if g[i].sum() > 50 else np.nan for i in range(len(ids))])
        ev = detect(x)
        out["rate"][k] = ev["n"] / (T * DT / 1000)
        R = event_trace(ev, T)
        for e in (0, 1000, 2000, 3000, 4000) if k[0] in ("uncorrected", "corrected") else (0,):
            rng = np.random.default_rng(seed("figs3d-neuropil-correction", e) + int(plane))
            ft = Fitter(X[fr], fr, make_folds(u["trial"][fr], rng), "kappa", kn)
            out["r"][k + (e,)] = ft.rfit(R, lam)[0]
            out["thr"][k + (e,)] = np.percentile(null_rfit(ft, ev, T, lam, rng)[0], 95, axis=0)
    return out


# ---------------------------------------------------------------- pinning, and one pool for every pass
DATASETS = {"ssc-1": "unversioned", "ssc-2": "unversioned"}  # CRCNS data sets carry no versions


def checksums(raw=False):
    """{file: MD5} from the archive's checksums.md5: the MATLAB files, or with raw every path of the data set."""
    t = fetch(BUCKET + "ssc-2/live/checksums.md5").decode().splitlines()
    if raw:
        return {l.split()[1]: l.split()[0] for l in t if l.strip()}
    return {l.split()[1].split("/")[-1]: l.split()[0] for l in t if l.strip().endswith(".mat")}


def pool_map(f, jobs, procs=4):
    """f over jobs in forked single-threaded workers, in order."""
    import multiprocessing as mp
    with mp.get_context("fork").Pool(procs) as p:
        return p.map(f, jobs, chunksize=1)


def same_recording(job):
    """Whether two files of one session (one per data set) hold the same values."""
    url, name = job
    a, b = load(name, struct=raw_struct(name, url)), load(name)
    eq = lambda x, y: bool(np.array_equal(x, y, equal_nan=np.asarray(x).dtype.kind == "f"))
    return dict(session=name, trials=eq(a["type"], b["type"]) and eq(a["start"], b["start"]), angle=eq(a["theta"], b["theta"]),
                curvature=eq(a["kappa_raw"], b["kappa_raw"]), touches=eq(np.concatenate(a["touches"]), np.concatenate(b["touches"])),
                subvolumes=(len(a["sub"]), len(b["sub"])), dff=all(eq(u["dff"], w["dff"]) and eq(u["ids"], w["ids"]) for u, w in zip(a["sub"], b["sub"])))


def dprime(ty, nolick=False):
    """d-prime with lick left as the signal side; rates of 0 and 1 are moved by half a trial."""
    from scipy.stats import norm
    n = np.bincount(np.asarray(ty)[np.asarray(ty) >= 0], minlength=6)
    a, b = n[0] + n[2] + nolick * n[4], n[1] + n[3] + nolick * n[5]
    c = lambda x, m: np.clip(x / m, .5 / m, 1 - .5 / m)
    return norm.ppf(c(n[0], a)) - norm.ppf(c(n[3], b)) if a and b else np.nan


def percent_correct(ty, nolick=False):
    n = np.bincount(np.asarray(ty)[np.asarray(ty) >= 0], minlength=6)
    return 100 * (n[0] + n[1]) / n[:6 if nolick else 4].sum()


def fraction(r, thr):
    """Share of ROIs above their own threshold, over the ROIs that have one."""
    g = np.isfinite(r) & np.isfinite(thr)
    return float(np.mean(r[g] > thr[g])) if g.any() else np.nan


def trial_types(name):
    return load(name, imaging=False, whisker=False)["type"]


# ---------------------------------------------------------------- the session without touches (controls notebook)
def whisker_reach(name, nvideo=3):
    """How far the longest whisker reaches in the first whisker videos of a session with raw data: per frame, the
    lowest image row of the dark region joined to the fur at the top, and the row of the pole's tip. Videos are read
    from the start of the archive's tar file."""
    import tarfile
    import av
    from scipy.ndimage import grey_closing, label
    out = []
    with urllib.request.urlopen(BUCKET + f"{RAW}{name}/whisk_mp4.tar.gz", timeout=300) as r, tarfile.open(fileobj=r, mode="r|gz") as tar:
        for m in tar:
            if not m.name.endswith(".mp4"):
                continue
            with av.open(io.BytesIO(tar.extractfile(m).read())) as v:
                F = np.stack([f.to_ndarray(format="gray") for i, f in enumerate(v.decode(video=0)) if i % 50 == 0])
            reach = []
            for f in F[:, :, 300:600].astype(float):              # the columns between the holder and the image's edge
                dark = (f < .9 * grey_closing(f, (15, 15))) | (f < 40)  # thin dark lines, and the fur
                lab, _ = label(dark, np.ones((3, 3)))
                top = np.unique(lab[0]); top = top[top > 0]
                reach.append(np.flatnonzero(np.isin(lab, top).any(1)).max() if len(top) else 0)
            out.append(dict(file=m.name.split("/")[-1], frames=len(F), reach=np.array(reach), image=F[len(F) // 3], height=F.shape[1]))
            if len(out) == nvideo:
                return out
