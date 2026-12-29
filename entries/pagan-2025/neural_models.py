"""The paper's population analysis (Figure 1e, f) and recurrent networks (Figures 3a, 5c).

Nothing here comes from dandiset 001550, which holds behaviour only. Two pinned repositories are read
in memory: the paper's rat repository (`flexrats.CODE_REPO`, data/Arrays_Pagan) and its network
repository (`RNN_REPO`), which holds three trained networks and the code that engineers others.

Where the methods come from:

- `load_mtdr`: Figure1f.m with ManteData_AllData.m, ECMEsuffstat.m, EBpost_W_uneqvar.m and
  MakeBhat_data.m. The fitted temporal factors, baselines and noise precisions are the paper's; the
  neuron weights are their posterior means, computed here from the paper's trial responses.
- `figure_projections`: Figure1f.m, TrajPlotPars.m and PlotPSTHsettings.m (correct trials, axes
  orthogonalised in the order choice, location, frequency, context).
- `heldout_separation`: a test added here, as the paper gives none for the claim. Like the Methods'
  comparison ("Statistical methods") it works in the subspace orthogonal to the choice encoding.
- `choice_weights`: the regression of the Methods' "Trial-based TDR analysis", without its rank limit.
- `training_step`: train_model.py, to time it only.
- Networks: `fixed_points` and `linearise` port subsample_fixed_points.m, analysis_fixed_points.m;
  the choice of fixed point for an engineered network is that of plot_handcrafted_RNNs.m; `components`
  localize_model.m; `engineer` handcraft_model.m; `pulse_response` plot_pulse_response.m; `simulate`
  create_stim.m and compute_model_psychometrics.m.
"""

from __future__ import annotations

import io
import tarfile

import numpy as np
import pandas as pd
import scipy.io as sio

import flexrats as fr

RNN_REPO = "Brody-Lab/flexible_decision_making_rnn"
RNN_COMMIT = "13cd24544258da2e3d846115afb075443db8a8a1"
VARIABLES = ("stim_dir", "targ_dir", "stim_col2dir", "context")     # location, choice, frequency, context


# ---------------------------------------------------------------- mTDR

def load_mtdr() -> dict:
    base = f"https://raw.githubusercontent.com/{fr.CODE_REPO}/{fr.CODE_COMMIT}/data/Arrays_Pagan/"
    par, data, psth, cat = (sio.loadmat(io.BytesIO(fr.fetch(base + f + ".mat")), squeeze_me=True)
                            for f in ("Pars_mTDR_rank3_AllData", "dataT_Pagan", "PSTHs0", "TrlCtlg"))
    n, T, r = int(par["n"]), int(par["T"]), par["r0"].astype(int)
    h, R = par["parhist"], int(r.sum())
    lam, S, b = h[:n], h[n:n + R * T].reshape(R, T), h[n + R * T:].reshape(n, T)
    owner = np.repeat(np.arange(4), r)
    units = data["dataT"][()]["unit"]
    X = [np.column_stack([u["task_variable"][()][k] for k in VARIABLES]).astype(float) for u in units]
    Y = [u["response"].astype(float) for u in units]
    norm = 1 / np.sqrt(np.mean(np.concatenate(X) ** 2, axis=0))
    W = np.zeros((n, R))
    for i in range(n):
        x = X[i] * norm
        Z = (Y[i] - b[i]).T @ x
        G = (S @ S.T) * (x.T @ x)[np.ix_(owner, owner)]
        W[i] = np.linalg.solve(lam[i] * G + np.eye(R), lam[i] * np.array([S[k] @ Z[:, owner[k]] for k in range(R)]))
    session = [str(u["filename"]) for u in units]
    return {"session": session, "B": [W[:, owner == p] @ S[owner == p] for p in range(4)], "lam": lam, "b": b, "X": X, "Y": Y,
            "correct": [np.asarray(u["task_variable"][()]["correct"]) == 1 for u in units],
            "time": data["dataT"][()]["time"], "psth": psth["AllPSTHs"], "cond": cat["unique_cond"]}


def explained(M: np.ndarray, centre: bool) -> np.ndarray:
    """Cumulative fraction of variance of the first dimensions of M (time by units)."""
    s = np.linalg.svd(M - M.mean(0) if centre else M, compute_uv=False) ** 2
    return np.cumsum(s) / s.sum()


def figure_projections(m: dict) -> dict:
    """Mean projection of correct-trial responses on the location or frequency axis, (6 strengths, 2 choices, time)."""
    U = np.column_stack([np.linalg.svd(m["B"][p], full_matrices=False)[0][:, 0] for p in (1, 0, 2, 3)])
    Q, up = np.linalg.qr(U)
    Q = Q * np.sign(np.diag(up))
    strengths = np.unique(m["cond"][:, 0])
    out = {}
    for feature, axis, col in (("location", 1, 0), ("frequency", 2, 4)):
        for context, code in (("LOC", 1), ("FRQ", -1)):
            a = np.full((6, 2, len(m["time"])), np.nan)
            for i, g in enumerate(strengths):
                for j, c in enumerate((-1, 1)):
                    k = (m["cond"][:, col] == g) & (m["cond"][:, 1] == c) & (m["cond"][:, 2] == code) & (m["cond"][:, 3] == 1)
                    if k.any() and np.isfinite(m["psth"][:, :, k]).any():
                        p = np.nan_to_num(np.nanmean(m["psth"][:, :, k], axis=2)) - m["b"]
                        a[i, j] = (Q[:, axis] * m["lam"]) @ p
            out[feature, context] = a
    return out


def keep_units(m: dict, keep: np.ndarray) -> dict:
    """The arrays of `load_mtdr` that `heldout_separation` uses, for some units only."""
    i = np.flatnonzero(keep)
    return {"time": m["time"], **{k: [m[k][j] for j in i] for k in ("session", "X", "Y", "correct")}}


def choice_weights(m: dict) -> np.ndarray:
    """Each unit's choice weight in every time bin, (units, time): least squares on the four task variables.

    The regression that the TDR model constrains to low rank, without that constraint.
    """
    return np.array([np.linalg.lstsq(np.c_[np.ones(len(x)), x], y, rcond=None)[0][2] for x, y in zip(m["X"], m["Y"])])


def heldout_separation(m: dict, rng: np.random.Generator) -> pd.DataFrame:
    """Per recording session, how far held-out responses move along each sensory axis per unit of evidence.

    Each unit's trials are split into random halves, and each half is used once to find the axes and once
    held out. On the first, the response averaged over the stimulus is regressed on the four task
    variables; the location and frequency weights, scaled by the unit's noise, are made orthogonal to the
    choice weights. On the correct trials of the other half, per context, each unit's slope against signed
    strength is taken within choice. A unit adds its axis weight times its slope; the units of a session
    are summed, as they share trials, so that sessions are the independent samples. Zero means that the
    strengths do not separate along the axis.
    """
    stim = m["time"] <= fr.STIM_S
    n = len(m["Y"])
    keys = [(f, c) for f in (0, 2) for c in (1, -1)]
    total = np.zeros((n, 4))
    halves = [rng.permutation(len(y)) < len(y) // 2 for y in m["Y"]]
    for fold in (False, True):
        weights, slopes = np.zeros((n, 5)), np.zeros((n, 4))
        for i in range(n):
            x, y = m["X"][i], m["Y"][i][:, stim].mean(1)
            train = halves[i] ^ fold
            A = np.c_[np.ones(train.sum()), x[train]]
            w, *_ = np.linalg.lstsq(A, y[train], rcond=None)
            noise = max(np.std(y[train] - A @ w), 1e-3)
            weights[i] = w / noise
            for q, (f, c) in enumerate(keys):
                k = ~train & m["correct"][i] & (x[:, 3] == c)
                num = den = 0.0
                for ch in (-1, 1):
                    j = k & (x[:, 1] == ch)
                    if j.sum() > 2:
                        g = x[j, f] - x[j, f].mean()
                        num, den = num + g @ y[j], den + g @ g
                slopes[i, q] = num / den / noise if den > 0 else 0
        choice = weights[:, 2] / np.linalg.norm(weights[:, 2])
        for q, (f, c) in enumerate(keys):
            a = weights[:, 1 + f] - (weights[:, 1 + f] @ choice) * choice
            total[:, q] += a / np.linalg.norm(a) * slopes[:, q] / 2
    names = [f"{'location' if f == 0 else 'frequency'} in {'LOC' if c == 1 else 'FRQ'}" for f, c in keys]
    return pd.DataFrame(total, columns=names).groupby(m["session"]).sum()


# ---------------------------------------------------------------- recurrent networks

def training_step(net: dict, rng: np.random.Generator, batch: int = 256, steps: int = 130) -> float:
    """One gradient step of train_model.py for a network of this size, to time it; returns the loss.

    A batch of pulse trains, the forward pass, backpropagation through time, and an Adam update of a copy
    of the weights, with the script's batch size, learning rate, clipping and loss.
    """
    p = {k: np.array(net[k], np.float32) for k in ("h0", "wI", "wR", "wO", "bR")}
    left, high = 0.25 + 0.5 * rng.random((2, batch))
    lh, ll, rh, rl = (rng.poisson(np.repeat((0.4 * a)[:, None], steps, 1)).astype(np.float32)
                      for a in (left * high, left * (1 - high), (1 - left) * high, (1 - left) * (1 - high)))
    loc, frq, context = lh + ll - rh - rl, lh - ll + rh - rl, rng.random(batch) < 0.5
    ones = np.ones(steps, np.float32)
    x = np.stack([loc, frq, np.outer(context, ones), np.outer(~context, ones)], 2).transpose(1, 0, 2).astype(np.float32)
    drive = x @ p["wI"].T + p["bR"]
    h = np.empty((steps + 1, batch, len(p["bR"])), np.float32)
    h[0] = p["h0"].ravel()
    for t in range(steps):
        h[t + 1] = np.tanh(h[t] @ p["wR"].T + drive[t])
    e = h[-1] @ p["wO"] + np.float32(net["bO"]) - np.sign(np.where(context, loc.sum(1), frq.sum(1)))
    d = np.outer(2 * e / batch / steps, p["wO"]).astype(np.float32)
    back = np.empty_like(h[1:])
    for t in range(steps - 1, -1, -1):
        back[t] = d * (1 - h[t + 1] ** 2)
        d = back[t] @ p["wR"]
    flat = back.reshape(-1, back.shape[2])
    grads = {"h0": d.sum(0), "wI": flat.T @ x.reshape(-1, 4), "wR": flat.T @ h[:-1].reshape(flat.shape),
             "wO": 2 * e @ h[-1] / batch / steps, "bR": flat.sum(0)}
    clip = min(1.0, 10.0 / np.sqrt(sum((g ** 2).sum() for g in grads.values())))
    for k, g in grads.items():
        p[k] = p[k].reshape(g.shape) - 0.002 * g * clip / (np.abs(g * clip) + 0.1)      # Adam's first update
    return float((e ** 2).mean() / steps)


def load_networks() -> dict:
    blob = fr.fetch(f"https://codeload.github.com/{RNN_REPO}/tar.gz/{RNN_COMMIT}")
    nets = {}
    with tarfile.open(fileobj=io.BytesIO(blob)) as tar:
        for member in tar:
            if member.name.endswith(".npy"):
                *_, net, name = member.name.split("/")
                nets.setdefault(net, {})[name[:-4]] = np.load(io.BytesIO(tar.extractfile(member).read())).astype(float)
    for net in nets.values():
        net["wO"], net["bO"], net["bR"] = net["wO"].ravel(), net["bO"].item(), net["bR"].ravel()
    return nets


def fixed_points(net: dict, context: int) -> np.ndarray:
    """The slow points of one context, one per bin of the output (subsample_fixed_points.m)."""
    f, ctx = net["f1" if context == 0 else "f2"], net["wI"][:, 2 + context]
    o = f @ net["wO"] + net["bO"]
    loss = np.sqrt(((np.tanh(f @ net["wR"].T + net["bR"] + ctx) - f) ** 2).mean(1))
    edges = np.linspace(o.min(), o.max() + 1e-12, 501)
    keep = []
    for lo, hi in zip(edges[:-1], edges[1:]):
        j = np.flatnonzero((o >= lo) & (o < hi))
        if len(j) and loss[j].min() < 0.01:
            keep.append(j[loss[j].argmin()])
    return f[keep]


def linearise(net: dict, context: int, points: np.ndarray | None = None) -> dict:
    """Linearised dynamics at the fixed point with the smallest output, in one context (0 LOC, 1 FRQ).

    `points` are the fixed points to choose from, by default those of `net`. An engineered network keeps
    the points of the network it was made from, and the choice among them is made again with its own
    readout, as plot_handcrafted_RNNs.m does before plot_pulse_response.m.
    """
    points = fixed_points(net, context) if points is None else points
    fp = points[np.abs(points @ net["wO"] + net["bO"]).argmin()]
    gain = 1 - np.tanh(net["wR"] @ fp + net["bR"] + net["wI"][:, 2 + context]) ** 2
    ev, V = np.linalg.eig(gain[:, None] * net["wR"])
    k = np.argmax(ev.real)
    right, left = V[:, k].real, np.linalg.inv(V)[k].real
    left = left / np.linalg.norm(left)
    if np.corrcoef(right, net["wO"])[0, 1] < 0:
        right, left = -right, -left
    return {"fp": fp, "gain": gain, "right": right, "left": left, "eigenvalue": float(ev[k].real), "points": points}


def components(net: dict, loc: dict, frq: dict, feature: int) -> np.ndarray:
    """Shares of selection vector, direct input and indirect input modulation for one feature."""
    u = net["wI"][:, feature]
    i1, i2 = loc["gain"] * u, frq["gain"] * u
    r = (loc["right"] + frq["right"]) / 2
    s = (loc["left"] + frq["left"]) / 2 - r
    c = np.abs([(i1 + i2) / 2 @ (loc["left"] - frq["left"]), r @ (i1 - i2), s @ (i1 - i2)])
    return c / c.sum()


def _last_orthogonal(vectors):
    u = []
    for v in vectors:
        w = v - sum(((v @ x) * x for x in u), np.zeros(len(v)))
        u.append(w / np.linalg.norm(w))
    return u[-1]


def engineer(net: dict, loc: dict, frq: dict, weights) -> dict:
    """The network with input weights that mix the three mechanisms in the given proportions."""
    r = (loc["right"] + frq["right"]) / 2
    s = (loc["left"] + frq["left"]) / 2 - r
    dgain = loc["gain"] - frq["gain"]
    target = [(loc["gain"] + frq["gain"]) / 2 * (frq["left"] - loc["left"]), dgain * r, dgain * s]
    wI = net["wI"].copy()
    for col, here, other in ((0, loc, frq), (1, frq, loc)):
        total = 0
        for k, w in enumerate(weights):
            v = _last_orthogonal([other["gain"] * other["left"]] + [t for j, t in enumerate(target) if j != k] + [target[k]])
            if (here["gain"] * v) @ here["left"] < (other["gain"] * v) @ other["left"]:
                v = -v
            total = total + w * v
        wI[:, col] = total / np.linalg.norm(total) * np.linalg.norm(net["wI"][:, 0])
    return {**net, "wI": wI, "wO": r, "h0": (loc["fp"] + frq["fp"]) / 2}


def pulse_response(net: dict, loc: dict, frq: dict, feature: int, steps: int = 50) -> np.ndarray:
    """Differential response (relevant minus irrelevant context) to one pulse, on the choice axis, 10 ms steps.

    `loc` and `frq` are the linearisations of `net` itself. The choice axis is the mean of their line
    attractors, as in plot_pulse_response.m.
    """
    axis = (loc["right"] + frq["right"]) / 2
    out = []
    for c, lin in enumerate((loc, frq)):
        x = np.arctanh(lin["fp"])
        track = []
        for i in range(1, steps):
            u = net["bR"] + net["wI"][:, 2 + c] + (net["wI"][:, feature] if i == 1 else 0)
            x = 0.9 * x + 0.1 * (net["wR"] @ np.tanh(x) + u)
            track.append((np.tanh(x) - lin["fp"]) @ axis)
        out.append(np.array(track))
    return out[0] - out[1] if feature == 0 else out[1] - out[0]


def make_trials(rng: np.random.Generator, n: int) -> list:
    """Pulse counts per 10 ms (right high, right low, left high, left low), at strengths from -4 to 4."""
    levels = np.linspace(-4, 4, 6)
    right = 40 / (1 + np.exp(-rng.choice(levels, n)))
    high = 1 / (1 + np.exp(-rng.choice(levels, n)))
    return [rng.poisson((a * b * 0.01)[:, None], (n, 130)).astype(np.int8)
            for a, b in ((right, high), (right, 1 - high), (40 - right, high), (40 - right, 1 - high))]


def simulate(net: dict, pulses: list, context: int) -> np.ndarray:
    """Choice (right) of the network on each trial."""
    rh, rl, lh, ll = (p.astype(np.float32) for p in pulses)
    loc, frq = rh + rl - lh - ll, rh + lh - rl - ll
    wR, wI = net["wR"].astype(np.float32), net["wI"].astype(np.float32)
    base = net["bR"].astype(np.float32) + wI[:, 2 + context]
    x = np.repeat(net["h0"].astype(np.float32)[None], len(loc), axis=0)
    for t in range(1, 130):
        x = 0.9 * x + 0.1 * (np.tanh(x) @ wR.T + np.outer(loc[:, t], wI[:, 0]) + np.outer(frq[:, t], wI[:, 1]) + base)
    return np.tanh(x) @ net["wO"] + net["bO"] > 0


NETWORK_LAMBDAS = (0.02, 0.2, 2.0, 20.0, 200.0)     # an assumption: the paper gives no penalty for the simulated behaviour


def network_indices(args) -> dict:
    """Neural and behavioural slope indices of one engineered network, per feature.

    The weight of the behavioural penalty is chosen from `NETWORK_LAMBDAS` ("behaviour"), and, on the same
    folds, from the rats' `fr.LAMBDAS` ("behaviour_rats"); "behaviour200" has it fixed at the code's 200.
    """
    net, loc, frq, dim, n_trials, seed = args
    rng = np.random.default_rng(seed)
    e = engineer(net, loc, frq, ((1 - dim) / 2, dim, (1 - dim) / 2))
    pulses = make_trials(rng, n_trials)
    b = [p.reshape(n_trials, fr.N_BINS, 5).sum(2) for p in pulses]
    X = fr.design(np.stack([b[0] + b[1], b[2] + b[3], b[0] + b[2], b[1] + b[3]]))
    P = fr.smoothness_penalty()
    grid = NETWORK_LAMBDAS + (2000.0,)
    theta, fixed, rats, acc, lams = [], [], [], [], []
    for c in (0, 1):
        y = simulate(e, pulses, c)
        ev = sum(s * p.astype(int).sum(1) for s, p in zip((1, 1, -1, -1) if c == 0 else (1, -1, 1, -1), pulses))
        acc.append(((y == (ev > 0))[ev != 0]).mean())
        _, loss = fr.choose_lambda(X, y, P, rng, lambdas=grid)
        lam, lam_rats = (min(g, key=lambda w: loss[grid.index(w)]) for g in (NETWORK_LAMBDAS, fr.LAMBDAS))
        fit = {w: fr.fit_kernel(X, y, w, P) for w in {lam, lam_rats, fr.CODE_LAMBDA}}
        theta.append(fit[lam])
        rats.append(fit[lam_rats])
        fixed.append(fit[fr.CODE_LAMBDA])
        lams.append(lam)
    out = {"DIM": dim, "acc_LOC": acc[0], "acc_FRQ": acc[1], "lam_LOC": lams[0], "lam_FRQ": lams[1]}
    own = [linearise(e, c, lin["points"]) for c, lin in enumerate((loc, frq))]
    t = 0.65 * np.arange(1, 50) / 49
    for k, name in enumerate(("location", "frequency")):
        z = pulse_response(e, *own, k)
        d = fr.differential(*theta)[k]
        out[f"share_{name}"] = components(e, loc, frq, k)[1]
        out[f"neural_{name}"] = float(np.polyfit(t, z / np.abs(z).max(), 1)[0])
        z = pulse_response(e, loc, frq, k)          # from the base network's fixed points, shown for comparison
        out[f"neural0_{name}"] = float(np.polyfit(t, z / np.abs(z).max(), 1)[0])
        out[f"behaviour_{name}"] = fr.slope_index(d)
        out[f"behaviour2_{name}"] = fr.slope_index(d, 13)
        out[f"behaviour_rats_{name}"] = fr.slope_index(fr.differential(*rats)[k])
        out[f"behaviour200_{name}"] = fr.slope_index(fr.differential(*fixed)[k])
    return out
