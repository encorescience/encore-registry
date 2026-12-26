"""Spike sorting, firing rates and cluster quality of McCallum et al. (2017), as the claims file of
the entry sets them out (its SORTING and RATES, from the Methods, "Post signal processing").

Where each choice comes from:
- average of eight amplifiers, 300 to 1000 Hz, local maxima above a threshold, 30 samples each side,
  PCA to 5 components, fuzzy c-means into two clusters: Methods, as cited in the claims file.
- the pair that holds the nerve signal (amplifiers 0 to 7, "B"), the filter (Butterworth of order 7,
  high-pass then low-pass, each run forward and backward) and the trigger level (3 V):
  run_Intan_postProcess.m and butt_band.m, the authors' code in the dataset (files/code).
- threshold: 3.9 SD (T1) or the one that matches Table 2 (T2), readings of the claims file. For a
  day's recordings together the SD is the mean of the recordings' SDs, as ss_detect does for trials.
- fcm options (exponent 2, 100 iterations, improvement 1e-5): the MATLAB defaults; the paper gives none.
- Group 1 is the cluster of smaller amplitude (claims file). Amplitude is the mean height of the
  aligned maximum.
- cluster quality: ported from UltraMegaSort2000, github.com/danamics/UMS2K, commit 07e99b1, with its
  defaults (refractory period 2.5 ms, shadow 0.75 ms).
"""
import zlib

import numpy as np
from scipy import signal, stats

PAPER = "mccallum-2017"
HALF = 30             # samples each side of a maximum
REFRACTORY = 2.5e-3   # s, UMS2000 default
SHADOW = 0.75e-3      # s, UMS2000 default
TRIGGER_V = 3.0       # run_Intan_postProcess.m
BOUNCE_S = 1.0        # drops of the trigger shorter than this do not end an event (see the notebook)


def seed_of(claim, offset=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + offset


def bandpass(x, fs, low=300.0, high=1000.0):
    """butt_band.m of the dataset."""
    bh, ah = signal.butter(7, low / (fs / 2), "high")
    bl, al = signal.butter(7, high / (fs / 2), "low")
    return signal.filtfilt(bl, al, signal.filtfilt(bh, ah, np.asarray(x, float)))


def trigger_runs(adc, fs, bounce=BOUNCE_S):
    """Start and end (s) of each stretch with the trigger high, joined over drops below `bounce`."""
    d = np.diff(np.r_[0, (adc > TRIGGER_V).astype(int), 0])
    runs = [[a / fs, b / fs] for a, b in zip(np.flatnonzero(d == 1), np.flatnonzero(d == -1))]
    out = []
    for r in runs:
        if out and r[0] - out[-1][1] < bounce:
            out[-1][1] = r[1]
        else:
            out.append(r)
    return np.array(out)


def detect(x, thr, dead=0, keep="first"):
    """Samples of the local maxima above thr with a whole window around them. The paper's rule has no
    dead time (dead=0). With one (in samples), a variant, a maximum closer than that to the last one
    kept is dropped (keep="first", the shadow of ss_detect), or the lower of the two is ("taller")."""
    i = np.flatnonzero((x[1:-1] > x[:-2]) & (x[1:-1] >= x[2:]) & (x[1:-1] > thr)) + 1
    i = i[(i >= HALF) & (i < x.size - HALF)]
    if dead:
        kept = []
        for k in i.tolist():
            if not kept or k - kept[-1] > dead:
                kept.append(k)
            elif keep == "taller" and x[k] > x[kept[-1]]:
                kept[-1] = k
        i = np.array(kept, int)
    return i


def waveforms(x, i):
    return x[i[:, None] + np.arange(-HALF, HALF + 1)]


def pca(w):
    """Centred PCA as MATLAB pca: scores, components (rows), fraction of variance."""
    c = w - w.mean(0)
    _, s, vt = np.linalg.svd(c, full_matrices=False)
    vt = vt * np.sign(vt[np.arange(len(vt)), np.abs(vt).argmax(1)])[:, None]
    return c @ vt.T, vt, s**2 / (s**2).sum()


def fcm(x, seed, c=2, m=2.0, max_iter=100, tol=1e-5):
    """MATLAB fcm with its default options; returns memberships (c by n) and the iterations used."""
    u = np.random.default_rng(seed).random((c, len(x)))
    u /= u.sum(0)
    last = None
    for it in range(1, max_iter + 1):
        um = u**m
        centre = um @ x / um.sum(1)[:, None]
        d = np.sqrt(((x[None] - centre[:, None]) ** 2).sum(2))
        obj = (d**2 * um).sum()
        t = np.maximum(d, 1e-12) ** (-2 / (m - 1))
        u = t / t.sum(0)
        if last is not None and abs(obj - last) < tol:
            break
        last = obj
    return u, it


def sort_unit(traces, fs, thr, seed, dead=0, keep="first"):
    """Detect, align, reduce and cluster the filtered traces of one unit of clustering (one recording,
    or the recordings of a day). Labels are 1 (smaller amplitude) and 2."""
    idx = [detect(x, thr, dead, keep) for x in traces]
    w = np.concatenate([waveforms(x, i) for x, i in zip(traces, idx)])
    score, comp, var = pca(w)
    u, it = fcm(score[:, :5], seed)
    k = u.argmax(0)
    height = w[:, HALF]
    if height[k == 0].mean() > height[k == 1].mean():
        k = 1 - k
    return {"idx": idx, "rec": np.repeat(np.arange(len(idx)), [len(i) for i in idx]),
            "t": np.concatenate(idx) / fs, "w": w, "score": score[:, :5], "comp": comp[:5],
            "offset": comp[:5] @ w.mean(0),  # score + offset: projection of the uncentred waveforms
            "var": var, "label": k + 1, "iterations": it, "thr": thr, "height": height,
            "ptp": np.ptp(w, axis=1), "dur": np.array([x.size / fs for x in traces]), "fs": fs}


# --- firing rates -------------------------------------------------------------------------------

def rate_curve(times, duration, grid, window=2.0, trailing=False):
    """Rate from a sliding window at `grid`. Centred unless trailing; at the ends of the recording
    the count is divided by the part of the window that was recorded."""
    lo = grid - window if trailing else grid - window / 2
    hi = grid if trailing else grid + window / 2
    n = np.searchsorted(times, hi) - np.searchsorted(times, lo)
    return n / (np.minimum(hi, duration) - np.maximum(lo, 0))


def mean_rate(times, duration, a, b, measure="R1", trailing=False):
    """Rate over [a, b]: R1, the mean of the 2 s sliding-window rate, linearly interpolated; R2, the
    count over the length. NaN when the interval is not wholly recorded."""
    if a < 0 or b > duration:
        return np.nan
    if measure == "R2":
        return np.count_nonzero((times >= a) & (times < b)) / (b - a)
    knots = np.arange(np.floor(a) - 2, np.ceil(b) + 2.01, 0.1)
    knots = knots[(knots >= 0) & (knots <= duration)]
    r = rate_curve(times, duration, knots, trailing=trailing)
    return np.interp(np.linspace(a, b, 501), knots, r).mean()


def event_rates(times, duration, start, stop, measure="R1", recovery="W1", trailing=False):
    """Rates before, at the end of, and after the event."""
    rec = (stop + 85, stop + 90) if recovery == "W1" else (stop + 90, stop + 95)
    return [mean_rate(times, duration, a, b, measure, trailing)
            for a, b in ((start - 5, start), (stop - 5, stop), rec)]


# --- cluster quality, from UMS2000 --------------------------------------------------------------

def unwrapped(s, spacing=0.5):
    off = np.r_[0, np.cumsum(s["dur"][:-1])] + spacing * np.arange(len(s["dur"]))
    return s["t"] + off[s["rec"]]


def rpv_contamination(s, g, shadow=SHADOW):
    """ss_rpv_contamination: expected fraction of false positives and the number of violations."""
    t = np.sort(unwrapped(s)[s["label"] == g])
    n = np.count_nonzero(np.diff(t) <= REFRACTORY)
    if len(t) == 0:
        return np.nan, 0
    p = (n / (2 * (REFRACTORY - shadow) * len(t))) / (len(t) / s["dur"].sum())
    return min(p, 1.0), int(n)


def undetected(s, g, bins=75):
    """ss_undetected: fraction of a Gaussian, fitted to the detection metric, below threshold."""
    crit = np.sort(s["w"][s["label"] == g].max(1) / s["thr"])
    if len(crit) < 20:
        return np.nan
    edges = np.linspace(1, crit[-1], bins + 1)
    x = edges + (edges[1] - edges[0]) / 2
    n = np.r_[np.histogram(crit, edges)[0], 0]
    n[-1] = np.count_nonzero(crit == edges[-1])  # histc counts values equal to the last edge apart
    n[-2] -= n[-1]
    shift = int(np.floor(len(crit) * 0.05 + 0.5))
    m = crit[min(int(np.floor(np.argmin(crit[shift:] - crit[:len(crit) - shift]) + 1 + shift / 2 + 0.5)),
                 len(crit)) - 1]
    init = np.sqrt(np.mean((m - crit[crit >= m]) ** 2))  # undetected.m: thresh_val >= m
    if init == 0:
        return np.nan
    sd = np.linspace(init / 2, init * 2, 20)
    mu = np.linspace(m - init, max(m + init, 1), 20)
    b = stats.norm.pdf(x[:, None, None], mu[None, :, None], sd[None, None, :])
    err = np.abs(b * n.sum() / b.sum(0) - n[:, None, None]).sum(0)
    j, k = np.unravel_index(np.argmin(err.T), err.T.shape)[::-1]  # first minimum in MATLAB's order
    return stats.norm.cdf(1, mu[j], sd[k])


def censored(s, g):
    """ss_censored."""
    return SHADOW * np.count_nonzero(s["label"] != g) / s["dur"].sum()


def _logpdf(x, mu, cov):
    c = np.linalg.cholesky(cov)
    z = np.linalg.solve(c, (x - mu).T)
    return -0.5 * (z**2).sum(0) - np.log(np.diag(c)).sum() - 0.5 * x.shape[1] * np.log(2 * np.pi)


def _confusion(post, lab):
    """{group: (false positives, false negatives)} from the memberships, as gaussian_overlap.m."""
    n1, n2 = np.count_nonzero(lab == 1), np.count_nonzero(lab == 2)
    a, b = post[1, lab == 1].sum(), post[0, lab == 2].sum()
    return {1: (a / n1, b / n1), 2: (b / n2, a / n2)}


def gaussian_overlap(s, max_iter=100, tol=1e-6, info=None):
    """ss_gaussian_overlap: false positives and false negatives of each group from the posteriors of
    a two-Gaussian mixture started at the clusters. Equal starting weights, the MATLAB default, as the
    package misspells the field that would set them. Returns {group: (fp, fn)}, dimensions, iterations.
    A dict given as `info` receives the fitted weights, means, covariances and memberships."""
    w = s["w"] - s["w"].mean(0)
    _, sv, vt = np.linalg.svd(w, full_matrices=False)
    cum = np.cumsum(sv)
    nd = np.count_nonzero(cum < cum[-1] * 0.98) - 1
    x = w @ vt[:nd].T
    lab = s["label"]
    par = [(x[lab == g].mean(0), np.cov(x[lab == g].T)) for g in (1, 2)]
    pi, last = np.array([0.5, 0.5]), -np.inf
    if info is not None:   # overlap at the starting clusters, before any fitting
        lp = np.array([np.log(p) + _logpdf(x, *q) for p, q in zip(pi, par)])
        info["start"] = _confusion(np.exp(lp - np.logaddexp(*lp)), lab)
    try:
        for it in range(1, max_iter + 1):
            lp = np.array([np.log(p) + _logpdf(x, *q) for p, q in zip(pi, par)])
            tot = np.logaddexp(*lp)
            post, ll = np.exp(lp - tot), tot.sum()
            if 0 <= ll - last < tol * abs(ll):
                break
            last, pi, par = ll, post.mean(1), []
            for r in post:
                mu = r @ x / r.sum()
                par.append((mu, (r[:, None] * (x - mu)).T @ (x - mu) / r.sum()))
    except np.linalg.LinAlgError:
        return {1: (np.nan, np.nan), 2: (np.nan, np.nan)}, nd, -1
    if post[0, lab == 1].mean() + post[1, lab == 2].mean() < 1:
        post = post[::-1]
        pi, par = pi[::-1], par[::-1]
    if info is not None:
        info.update(weights=pi, par=par, share=[[post[c, lab == g].mean() for c in (0, 1)] for g in (1, 2)])
    return _confusion(post, lab), nd, it


def l_ratio(s, g):
    """L-Ratio (Schmitzer-Torbert et al. 2005) in the five components."""
    a = s["score"][s["label"] == g]
    b = s["score"][s["label"] != g] - a.mean(0)
    d2 = (b @ np.linalg.inv(np.cov(a.T)) * b).sum(1)
    return stats.chi2.sf(d2, 5).sum() / len(a)


def quality(s):
    """All fractions of Tables 1 and 2 for both groups."""
    ov, nd, it = gaussian_overlap(s)
    out = {}
    for g in (1, 2):
        p, n = rpv_contamination(s, g)
        out[g] = {"n": int((s["label"] == g).sum()), "rpv": p, "rpv_n": n, "fp_overlap": ov[g][0],
                  "undetected": undetected(s, g), "fn_overlap": ov[g][1], "censored": censored(s, g),
                  "l_ratio": l_ratio(s, g), "gmm_dims": nd, "gmm_iter": it}
    return out


def xcorr(ta, tb, bin_s=0.002, maxlag=0.1):
    """pxcorr of UMS2000: lags (ta minus tb, s) and the rate (Hz), with times rounded to bins."""
    a, b = np.sort(np.round(ta / bin_s)), np.sort(np.round(tb / bin_s))
    k = int(np.ceil(maxlag / bin_s))
    c = np.zeros(2 * k + 1)
    lo, hi = np.searchsorted(a, b - k, "left"), np.searchsorted(a, b + k, "right")
    for v, i, j in zip(b, lo, hi):
        np.add.at(c, (a[i:j] - v + k).astype(int), 1)
    return np.arange(-k, k + 1) * bin_s, c / bin_s / len(a)
