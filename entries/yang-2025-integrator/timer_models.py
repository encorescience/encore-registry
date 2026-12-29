"""Models of Yang et al. (2025): the timer of Fig. 6b,c, simulated from the Methods; the positive-feedback
networks of Extended Data Fig. 1, by running the paper's Python code; and the feedforward networks of Extended
Data Fig. 9, by a numpy port of the paper's MATLAB code (codeForEDF15_github.m), as there is no MATLAB here."""
import sys
import types
import urllib.request

import numpy as np

COMMIT = "1d500d7d3192fde532f9bf5d716c34c56685e9cc"
RAW = f"https://raw.githubusercontent.com/inagaki-lab/Yang_et_al_2024/{COMMIT}"

# --- timer (Methods, Timer model and hazard rate analyses) ---------------------------------------


def timer(r, onset=None, kind="control", c=0.0, decay=None, inflow=True, stop=8.0, dt=0.001, dur=0.6, ramp=0.3, hold=0.32):
    """First-passage times of T at 1 (nan: no lick). T grows at r (per trial); the manipulation has weight 1
    for dur - ramp and falls linearly to 0 over the last `ramp`. Pause and slowdown: the rate is
    r (1 - w (1 - c)). Rewind: the rate is w decay + (1 - w) r, with `decay` < 0; T has a floor at 0, and a
    trial that stays at 0 for more than 320 ms stays there. inflow=True: the inflow returns as the rewind
    fades, as it does in the pause; False: only w decay acts until the offset, as the Methods' formula for
    the rewind reads."""
    n = len(r)
    T, lick, zero, dead = np.zeros(n), np.full(n, np.nan), np.zeros(n), np.zeros(n, bool)
    for k in range(int(stop / dt)):
        t = k * dt
        w = 0.0
        if onset is not None and onset <= t < onset + dur:
            w = 1.0 if t < onset + dur - ramp else (onset + dur - t) / ramp
        rate = r if kind == "control" else r * (1 - w * (1 - c)) if kind == "pause" else r if w == 0 else w * decay + (1 - w) * r * inflow
        T = np.maximum(T + rate * dt, 0)
        if kind == "rewind" and onset is not None and t >= onset:
            zero = np.where(T <= 0, zero + dt, 0)
            dead |= zero > hold
            T[dead] = 0
        new = np.isnan(lick) & (T >= 1)
        lick[new] = t + dt
    return lick


def hazard(lick, n_total=None, width=0.02, box=5, stop=8.0):
    """h = f / (1 - F) in 20-ms bins with a 5-bin boxcar; no-lick trials stay in the denominator."""
    n_total = len(lick) if n_total is None else n_total
    e = np.arange(0, stop + width / 2, width)
    k = np.histogram(lick[np.isfinite(lick)], e)[0]
    left = n_total - np.r_[0, np.cumsum(k)[:-1]]
    h = np.where(left > 0, k / np.maximum(left, 1), np.nan) / width
    g = np.ones(box)
    ok = np.isfinite(h)
    hs = np.convolve(np.where(ok, h, 0), g, "same") / np.maximum(np.convolve(ok, g, "same"), 1)
    return e[:-1] + width / 2, hs, h


# --- Extended Data Fig. 1 --------------------------------------------------------------------------

EDF1 = ["externally_driven_1input", "two_region_integrator_1input", "two_integrator_1input",
        "one_integrator_follower_opposite_1input", "one_integrator_follower_opposite_leaky_1input", "data"]


def source(path):
    with urllib.request.urlopen(f"{RAW}/{path}") as r:
        return r.read().decode()


def edf1_sources():
    return {m: source(f"codeForEDF1_github/{m}.py") for m in ("config", "network", "simulation")}


class _Saver:
    """numpy with `save` kept in memory, so that the paper's code writes no file."""

    def __init__(self):
        self.saved = {}

    def __getattr__(self, k):
        return getattr(np, k)

    def save(self, path, x):
        self.saved[path.rsplit("/", 1)[-1]] = x


def run_edf1(src, network_type):
    """Run the paper's code for one model. Changed: the hard-coded network type, and the output (figures and
    arrays are not written). Returns lick times (five input levels) for control, ALM silencing and
    striatal inhibition, and for each run the striatal ramp-mode activity of the last level."""
    import matplotlib.pyplot as plt
    cfg = src["config"].replace("network_type = 'data' #", f"network_type = {network_type!r} #")
    cfg = cfg.replace("os.makedirs(base_save_folder, exist_ok=True)", "")
    assert f"network_type = {network_type!r} #" in cfg
    old, mods = {k: sys.modules.get(k) for k in src}, {}
    try:
        for name, code in (("config", cfg), ("network", src["network"]), ("simulation", src["simulation"])):
            m = types.ModuleType(name)
            sys.modules[name] = m
            exec(compile(code, name + ".py", "exec"), m.__dict__)
            if name == "config":
                m.ensure_directory_exists = lambda t: ""
                m.save_figure = lambda fig, folder, f: plt.close(fig)
            mods[name] = m
        c, sim = mods["config"], mods["simulation"]
        saver, runs, inner = _Saver(), [], sim.run_simulation
        sim.np, sim.print = saver, lambda *a, **k: None

        def record(*a, **k):
            out = inner(*a, **k)
            runs.append(out)
            return out
        sim.run_simulation = record
        W, iv, cv, _, _ = mods["network"].configure_network(network_type)
        Ithresh = -(-c.r + np.dot(W, c.r))
        sim.run_silencing(W, c.h_init, c.I_adj, c.I_dc, c.Inh, c.timePoints, iv, cv, Ithresh, 1100, 300, network_type)
    finally:
        for k, v in old.items():
            sys.modules.pop(k, None) if v is None else sys.modules.__setitem__(k, v)
        plt.close("all")
    LT = saver.saved["LickTimes.npy"]
    # run_simulation returns (f1, f2, ALMRM, STRRM, r of the last level, ..., LT)
    v = runs[0][3].ravel()
    rise = [float(v @ (o[4][2:, -1] - o[4][2:, 499])) for o in runs]
    return dict(ctrl=LT["LT_ctrl"][1:], alm=LT["LT_ALM"][1:], str=LT["LT_STR"][1:], entire=runs[3][12][1:], rise=rise,
                end=(c.timePoints - 500) / 1000)


# --- Extended Data Fig. 9 --------------------------------------------------------------------------

# recurrent and mutual weights and feedforward weight of ALM, of striatum, STR to ALM, ALM to STR,
# extra weight (to, from), sustained input (neuron, value), cue input, silenced baseline neuron, s1, s2
FF = dict(
    STRintegrator=dict(alm=(.3, 0, 0), str=(.696, -.3, .05), sa=(.39, 0, 0, 0), as_=(.39, .39, 0, 0), extra=(9, 2),
                       iv=(2, .8), iv2=(1, 3), zero=2, s1=-3.3, s2=-.055),
    ALMintegrator=dict(alm=(.69, -.3, .04), str=(.3, 0, 0), sa=(.35, .35, 0, 0), as_=(.35, 0, 0, 0), extra=(1, 10),
                       iv=(10, 1.2), iv2=(9, 1), zero=10, s1=-3.2, s2=-1),
    distributed=dict(alm=(.4, -.3, 0), str=(.395, -.3, .2), sa=(.3, 0, .6, .9), as_=(.9, .6, 0, .3), extra=None,
                     iv=(1, 4.5), iv2=(1, 1), zero=None, s1=-3.2, s2=-1),
    redundant=dict(alm=(.69, -.3, .02), str=(.69, -.3, .02), sa=(.4, .4, 0, 0), as_=(.4, .4, 0, 0), extra=None,
                   iv=(1, 1.5), iv2=(1, 1), zero=None, s1=-3.2, s2=-.08))

# what Supplementary Table 2 (sheet Feedforward) gives where it differs from the code; its two input columns for
# the ALM and striatal integrators are read by the neuron they belong to
FF_TABLE = dict(STRintegrator=dict(iv=(2, 1.5), iv2=(1, 2), s1=-3.2, s2=-.04), ALMintegrator=dict(iv=(10, 1), iv2=(9, 2), s2=-.1),
                distributed=dict(iv=(1, 2), iv2=(1, 0), s2=-.2), redundant=dict(iv=(1, 2), iv2=(1, 0), s2=-.03))


def ff_network(p, L=4):
    W, F = np.zeros((4 * L, 4 * L)), np.zeros((4 * L, 4 * L), bool)
    for c in range(L):
        for (re, mi, ff), o in ((p["alm"], 2 * c), (p["str"], 2 * c + 2 * L)):
            W[o, o] = W[o + 1, o + 1] = re
            W[o, o + 1] = W[o + 1, o] = mi
            if c < L - 1:
                W[o + 2, o], F[o + 2, o] = ff, True
        a, s = 2 * c, 2 * c + 2 * L
        W[s, a], W[s + 1, a], W[s, a + 1], W[s + 1, a + 1] = p["as_"]
        W[a, s], W[a + 1, s], W[a, s + 1], W[a + 1, s + 1] = p["sa"]
    if p["extra"]:
        W[p["extra"][0] - 1, p["extra"][1] - 1] = 1
    r0 = np.full(4 * L, 5.0)
    if p["zero"]:
        r0[p["zero"] - 1] = 0
    th = np.zeros(4 * L)
    for c in range(L):
        # as in the code, layers 2 to 4 all take the threshold currents of layer 2
        q = min(c, 1)
        m = np.array([2 * q, 2 * q + 1, 2 * q + 2 * L, 2 * q + 1 + 2 * L])
        v = r0[m] - W[np.ix_(m, m)] @ r0[m]
        th[[2 * c, 2 * c + 1]], th[[2 * c + 2 * L, 2 * c + 1 + 2 * L]] = v[:2], v[2:]
    return W, F, r0, th


def run_edf9(name, table=False, L=4, n=10000, cue=1500, rthr=5.5, lick_rate=10.0):
    """Lick times (s from the cue) of the five input levels: control, ALM silencing, striatal inhibition;
    a trial that never reaches threshold gets the end of the simulation (8.5 s), as in the code.
    table: the values of Supplementary Table 2 in place of the code's."""
    p = dict(FF[name], **(FF_TABLE[name] if table else {}))
    W, F, r0, th = ff_network(p, L)
    Wn, Wf = np.where(F, 0, W), np.where(F, W, 0)
    tm = np.arange(1, n + 1)                                     # MATLAB sample numbers
    prof = np.where((tm >= 2100) & (tm <= 2400), 1.0, np.where((tm > 2400) & (tm <= 2700), 1 - (tm - 2400) / 300, 0))
    cueprof = np.where((tm >= cue) & (tm < cue + 150), 1.0, np.where((tm >= cue + 150) & (tm <= cue + 600), (cue + 600 - tm) / 450, 0))
    alm = np.arange(2 * L)
    who = dict(control=(alm, 0.0), alm=(alm, p["s1"]), str=(np.arange(2 * L, 4 * L, 2), p["s2"]))
    out, RM, thr = {}, None, None
    for cond, (cells, s) in who.items():
        inh = np.zeros(4 * L)
        inh[cells] = s
        LT = []
        for i in range(1, 6):
            a, b = np.zeros(4 * L), np.zeros(4 * L)
            a[p["iv"][0] - 1] = p["iv"][1] * (10 - 1.25 * i) * 1.5 / 200
            b[p["iv2"][0] - 1] = p["iv2"][1] / 10
            r, h = np.empty((4 * L, n)), np.zeros(4 * L)         # h starts at 0, as in the code
            r[:, 0] = r0
            for k in range(1, n):
                x = r[:, k - 1]
                I = th + inh * prof[k] + a * (tm[k] >= cue) + b * cueprof[k]
                h = h + 0.1 * (-h + Wn @ x + Wf @ np.maximum(x - rthr, 0) + I)
                r[:, k] = np.clip(h, 0, 100)
            if RM is None:                                       # first control condition: neuron 7 at 10 Hz
                hit = np.where(r[2 * L - 2] >= lick_rate)[0]
                l = hit[0] if len(hit) else n - 1
                RM = r[alm, l - 200] - r[alm, cue - 2]
                RM = RM / np.linalg.norm(RM)
                thr = RM @ r[alm, l]
            else:
                hit = np.where(RM @ r[alm] >= thr)[0]
                l = hit[0] if len(hit) else n - 1
            LT.append((tm[l] - cue) / 1000)
        out[cond] = np.array(LT)
    return out
