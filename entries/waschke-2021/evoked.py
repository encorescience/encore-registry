"""Stimulus envelopes, evoked responses and temporal response functions.

Methods, "Temporal response functions": the absolute values of the analytic signal of each stimulus are
filtered below 20 Hz, differentiated, half-wave rectified, brought to 250 Hz and cut into trials; EEG at 250
Hz; ridge regression, parameters 0.001 to 1000, as in the mTRF toolbox. Choices the Methods leave open:

- lags 0 to 500 ms (the claims file's standard choice); trials from noise onset to 4 s, the shortest noise;
  three other ranges of lags are fitted beside it (RANGES);
- both stimulus and EEG are z-scored per participant before the regression, as the mTRF toolbox's authors
  advise; the scale sets the weight of the ridge parameter, so a much larger one (1e6) is shown too;
- separate models for the auditory and the visual stimulus;
- the backward models are fitted at 62.5 Hz, not 250 Hz, which keeps the stimulus (below 20 Hz) and makes 64
  electrodes x 32 lags tractable; the ridge parameter is divided by four with the number of samples. Three other
  ranges of lags are fitted beside the main one here too (BACK).
"""

import numpy as np
from scipy.linalg import solve
from scipy.signal import butter, hilbert, resample_poly, sosfiltfilt

import mavis as M

FS_TRF = 250
LAGS = np.arange(0, 126)                 # 0 to 500 ms at 250 Hz
WIDE_LAGS = np.arange(-25, 201)          # -100 to 800 ms, from which the ranges below are cut
RANGES = {"main": (0, 125), "-100 to 500": (-25, 125), "0 to 300": (0, 75), "0 to 800": (0, 200)}      # name in ms: first and last sample
RIDGE = (1e-3, 1.0, 1e3, 1e4, 1e5, 1e6)
BACK = {"main": (0, 31), "-96 to 496": (-6, 31), "0 to 304": (0, 19), "0 to 800": (0, 50)}      # the same in steps of 16 ms
LAM_BACK = (1.0, 1e3, 1e5)
FS_AUD, FS_VIS = 44100, 85


def envelopes(aud, vis, cut=20):
    """The four 30 s envelopes of each modality before (`env`) and after (`onset`) differentiation, 250 Hz."""
    out = {}
    for name, cells, fs in (("aud", aud, FS_AUD), ("vis", vis, FS_VIS)):
        env = []
        for x in cells:
            x = np.asarray(x, float)
            x = x[:, 0] if x.ndim == 2 else x             # the auditory file holds two identical channels
            e = np.abs(hilbert(x, int(2 ** np.ceil(np.log2(x.size)))))[:x.size]
            if fs > 1000:                                 # 44100 -> 900 Hz before the narrow filter
                e = resample_poly(e, 1, 49); f = 900
            else:
                f = fs
            if cut < f / 2:
                e = sosfiltfilt(butter(4, cut, fs=f, output="sos"), e)
            t = np.arange(int(e.size * FS_TRF / f)) / FS_TRF
            env.append(np.interp(t, np.arange(e.size) / f, e))
        env = np.array(env)
        d = np.diff(env, axis=1, prepend=env[:, :1])
        out[name] = dict(env=env, onset=np.maximum(d, 0))
    return out


def snippets(bank, kind, start, fs, n):
    """The piece of the 30 s series each trial played: `start` counts samples at `fs`, `kind` 0 to 3."""
    i0 = np.round((np.asarray(start) - 1) / fs * FS_TRF).astype(int)
    return np.stack([np.pad(bank[k, i:i + n], (0, max(0, n - len(bank[k, i:i + n])))) for k, i in zip(kind, i0)])


def lagged(x, lags=LAGS):
    """trials x time -> trials x time x lags, zero outside the trial."""
    y = np.zeros(x.shape + (len(lags),), np.float32); n = x.shape[1]
    for j, l in enumerate(lags):
        y[:, max(l, 0):n + min(l, 0), j] = x[:, max(-l, 0):n - max(l, 0)]
    return y


def ridge(XX, XY, lam):
    """Ridge solution without a penalty on the constant (the last column)."""
    P = np.eye(len(XX)); P[-1, -1] = 0
    return np.linalg.solve(XX + lam * P, XY)


def corr_t(v, x):
    """t-value of the correlation over trials (first axis) of v with x."""
    x = (x - x.mean()) / x.std(); v = v - v.mean(0)
    r = np.tensordot(x, v, (0, 0)) / len(x) / v.std(0)
    return r * np.sqrt((len(x) - 2) / (1 - r ** 2))


def simple(ep, C, t, D, names, exps, tag=""):
    """Evoked potentials at Cz and Oz per condition, and the t-value of each channel's and time point's correlation
    with the stimulus exponents. `ep`: trials x channels x time from -1 s; `C`: matrix that cleans them."""
    out, fs, att = {}, M.FS, t.attention.values; o = fs
    for kind, W in (("voltage", C), ("density", (D @ C).astype(np.float32))):
        y = np.stack([W @ e[:, :o + 4 * fs] for e in ep]); y -= y[..., o - fs // 2:o].mean(-1, keepdims=True)    # 500 ms before onset
        out["erp", kind + tag] = np.stack([y[att == a].mean(0)[[names.index("Cz"), names.index("Oz")], o - fs // 2:] for a in (-1, 1)])
        out["track", kind + tag] = np.stack([corr_t(y[..., o::2], e) for e in exps]).astype(np.float32)
    return out


def responses(ep, t, D, names, exps, stim):
    """Evoked responses, their relation to the stimulus exponents, and response functions of one participant."""
    att = t.attention.values; keep = t.trial.values - 1; fs = M.FS; o = fs; nT = 4 * FS_TRF
    I = np.eye(len(names), dtype=np.float32)
    out = {"n": len(keep), "att": att, **simple(ep, I, t, D, names, exps)}
    S = {k: stim[k][keep] for k in ("aud", "vis")}
    S = {k: (v - v.mean()) / v.std() for k, v in S.items()}
    for kind, W in (("voltage", I), ("density", D)):
        z_ = np.stack([W @ (e[:, o:o + 4 * fs:2] - e[:, o - fs // 2:o].mean(-1, keepdims=True)) for e in ep])
        E = z_ - z_.mean((0, 2), keepdims=True); E /= E.std((0, 2), keepdims=True)
        for k in ("aud", "vis"):
            for cond, sel in (("all", att != 0), ("A", att == -1), ("V", att == 1)):
                XX = np.zeros((len(WIDE_LAGS) + 1,) * 2); XY = np.zeros((len(WIDE_LAGS) + 1, len(names)))
                for q, e in zip(S[k][sel], E[sel]):
                    X = np.column_stack([lagged(q[None], WIDE_LAGS)[0], np.ones(nT, np.float32)])
                    XX += X.T @ X; XY += X.T @ e.T
                for rng, (lo, hi) in RANGES.items():
                    i = np.append(np.where((WIDE_LAGS >= lo) & (WIDE_LAGS <= hi))[0], len(WIDE_LAGS))
                    if rng == "main" or cond == "all" or kind == "density":
                        out["trf", kind, k, cond, rng] = np.stack([ridge(XX[np.ix_(i, i)], XY[i], l)[:-1] for l in RIDGE]).astype(np.float32)
        if kind == "density":
            back = resample_poly(E, 1, 4, axis=-1).astype(np.float32)
        del z_, E
    ys = {k: resample_poly(S[k], 1, 4, axis=-1).astype(np.float32) for k in S}
    out.update(backward(back, ys))
    out["lam_back"] = LAM_BACK
    out["eeg"] = back; out["stim"] = ys
    return out


def backward(back, ys):
    """Backward models of each stimulus (62.5 Hz) for every range of lags in BACK. The sums are kept in double
    precision: the cleaned EEG has few dimensions, so that at a ridge parameter of 1 the rounding of single
    precision would decide the weights."""
    n, nc, nb = back.shape; wide = np.arange(-6, 51); L, N = len(wide), n * nb; out = {}
    x = np.zeros((nc, n, nb + 2 * 51)); x[..., 51:51 + nb] = back.transpose(1, 0, 2)      # zero outside the trial
    at = lambda l: x[..., 51 + l:51 + l + nb].reshape(nc, -1)         # the EEG `l` samples after the stimulus
    edge = lambda t: x[..., 51 + t]                                   # one time point: electrodes x trials
    m = np.stack([at(l).sum(1) for l in wide], 1).ravel()
    XY = {k: np.stack([at(l) @ y.ravel().astype(float) for l in wide], 1).ravel() for k, y in ys.items()}
    Q = np.zeros((nc, L, nc, L)); first = at(wide[0])
    for d in range(L):                                                # products of lags i and i + d: the next pair differs
        q = first @ at(wide[d]).T                                     # from this one by its first and last time points
        for i in range(L - d):
            Q[:, i, :, i + d] = q; Q[:, i + d, :, i] = q.T
            u, v = wide[i], wide[i + d]; q = q - edge(u) @ edge(v).T + edge(nb + u) @ edge(nb + v).T
    XX = Q.reshape(nc * L, nc * L); m /= N; XX -= N * np.outer(m, m)
    for k, y in ys.items():
        mean = float(y.mean(dtype=float)); q = XY[k] - N * m * mean
        for rng, (lo, hi) in BACK.items():
            i = (np.arange(nc)[:, None] * L + np.where((wide >= lo) & (wide <= hi))[0]).ravel()
            w = [solve(XX[np.ix_(i, i)] + l / 4 * np.eye(len(i)), q[i], assume_a="pos") for l in (LAM_BACK if rng == "main" else (1e3,))]
            out["back", k, rng] = np.array([np.append(v, mean - m[i] @ v) for v in w])
    return out


def reconstruct(eeg, w, first=0):
    """Stimulus reconstructed from trials x electrodes x time with one backward model whose lags start at `first`."""
    n, c, T = eeg.shape; L = (len(w) - 1) // c; W = w[:-1].reshape(c, L)
    y = np.full((n, T), float(w[-1]))
    for i in range(n):
        q = W.T @ eeg[i].astype(float)                                # lags x time
        for j in range(L):
            l = first + j; y[i, max(-l, 0):T - max(l, 0)] += q[j, max(l, 0):T + min(l, 0)]
    return y


def trial_corr(a, b):
    a = a - a.mean(-1, keepdims=True); b = b - b.mean(-1, keepdims=True)
    return (a * b).sum(-1) / np.sqrt((a ** 2).sum(-1) * (b ** 2).sum(-1))
