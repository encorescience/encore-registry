"""Stimulus envelopes, evoked responses and temporal response functions .

Methods, "Temporal response functions": the absolute values of the analytic signal of each stimulus are
filtered below 20 Hz, differentiated, half-wave rectified, brought to 250 Hz and cut into trials; EEG at 250
Hz; ridge regression, parameters 0.001 to 1000, as in the mTRF toolbox. Choices the Methods leave open:

- lags 0 to 500 ms (the claims file's standard choice); trials from noise onset to 4 s, the shortest noise;
- both stimulus and EEG are z-scored per participant before the regression, as the mTRF toolbox's authors
  advise; the scale sets the weight of the ridge parameter, so a much larger one (1e6) is shown too;
- separate models for the auditory and the visual stimulus;
- the backward models are fitted at 62.5 Hz, not 250 Hz, which keeps the stimulus (below 20 Hz) and makes 64
  electrodes x 32 lags tractable; the ridge parameter is divided by four with the number of samples.
"""

import numpy as np
from scipy.signal import butter, hilbert, resample_poly, sosfiltfilt

import mavis as M

FS_TRF = 250
LAGS = np.arange(0, 126)                 # 0 to 500 ms at 250 Hz
RIDGE = (1e-3, 1.0, 1e3, 1e6)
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
    """trials x time -> trials x time x lags, zero before the trial starts."""
    y = np.zeros(x.shape + (len(lags),), np.float32)
    for j, l in enumerate(lags):
        y[:, l:, j] = x[:, :x.shape[1] - l]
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


def both(args):
    """Spectral measures and evoked responses of one participant from one pass over the recording."""
    s, files, names, deleted, behav, exps, stim = args
    prepared = M.prepare(s, files, names)
    a = M.exponents((s, files, names, deleted, behav), prepared)
    return dict(s=s, spectra=a, evoked=responses((s, files, names, deleted, exps, stim), prepared))


def responses(args, prepared=None):
    """Evoked responses, their relation to the stimulus exponents, and response functions of one participant."""
    s, files, names, deleted, exps, stim = args
    x, tr, C, _ = prepared or M.prepare(s, files, names)
    keep = np.setdiff1d(tr.trial.values, deleted) - 1
    t = tr.iloc[keep]; att = t.attention.values
    ep = M.epochs(x, t["sample"]); del x
    D = M.csd_matrix(M.positions(names)).astype(np.float32)
    out = dict(s=s, n=len(keep), att=att)
    fs = M.FS; o = fs
    nT = 4 * FS_TRF
    S = {k: stim[k][keep] for k in ("aud", "vis")}
    S = {k: (v - v.mean()) / v.std() for k, v in S.items()}
    for kind, W in (("voltage", C), ("density", (D @ C).astype(np.float32))):
        y = np.stack([W @ e for e in ep])
        y -= y[..., o - fs // 2:o].mean(-1, keepdims=True)             # 500 ms before onset
        out["erp", kind] = np.stack([y[att == a].mean(0)[[names.index("Cz"), names.index("Oz")], o - fs // 2:o + 4 * fs]
                                     for a in (-1, 1)])
        z_ = y[..., o:o + 4 * fs:2]
        out["track", kind] = np.stack([corr_t(z_, e) for e in exps]).astype(np.float32)
        E = z_ - z_.mean((0, 2), keepdims=True); E /= E.std((0, 2), keepdims=True)
        for k in ("aud", "vis"):
            for cond, sel in (("all", att != 0), ("A", att == -1), ("V", att == 1)):
                XX = np.zeros((len(LAGS) + 1,) * 2); XY = np.zeros((len(LAGS) + 1, len(names)))
                for q, e in zip(S[k][sel], E[sel]):
                    X = np.column_stack([lagged(q[None])[0], np.ones(nT, np.float32)])
                    XX += X.T @ X; XY += X.T @ e.T
                out["trf", kind, k, cond] = np.stack([ridge(XX, XY, l)[:-1] for l in RIDGE]).astype(np.float32)
        if kind == "density":
            back = resample_poly(np.concatenate([E, np.zeros_like(E[..., :0])], -1), 1, 4, axis=-1).astype(np.float32)
        del y, z_, E
    del ep
    nb = back.shape[-1]; L = 32
    full = np.zeros((len(back), nb, len(names), L), np.float32)       # EEG after the stimulus: positive lags
    for l in range(L):
        full[:, :nb - l, :, l] = back[:, :, l:].transpose(0, 2, 1)
    X = full.reshape(-1, len(names) * L); del full
    m = X.mean(0); XX = (X.T @ X).astype(float) - len(X) * np.outer(m, m)
    lam = (1.0, 1e3, 1e5)
    ys = {k: resample_poly(S[k], 1, 4, axis=-1).astype(np.float32) for k in S}
    for k, y in ys.items():
        yy = y.ravel(); XY = X.T @ yy - len(X) * m * yy.mean()
        w = [np.linalg.solve(XX + l / 4 * np.eye(len(XX)), XY) for l in lam]
        out["back", k] = np.array([np.append(v, yy.mean() - m @ v) for v in w], np.float32)
    out["lam_back"] = lam
    out["eeg"] = back; out["stim"] = ys
    return out


def reconstruct(eeg, w):
    """Stimulus reconstructed from trials x electrodes x time with one backward model."""
    n, c, T = eeg.shape; L = (len(w) - 1) // c; W = w[:-1].reshape(c, L)
    y = np.full((n, T), w[-1], np.float32)
    for l in range(L):
        y[:, :T - l] += np.einsum("c,nct->nt", W[:, l], eeg[:, :, l:])
    return y


def trial_corr(a, b):
    a = a - a.mean(-1, keepdims=True); b = b - b.mean(-1, keepdims=True)
    return (a * b).sum(-1) / np.sqrt((a ** 2).sum(-1) * (b ** 2).sum(-1))
