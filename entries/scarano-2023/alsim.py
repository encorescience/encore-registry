"""The antennal lobe model of Scarano et al. (2023), rewritten in numba.

Source of every equation and parameter: github.com/tnowotny/bee_al_2021 at commit
c07d7660ecd85b30ba6b632ebb4cc9aa0b87acd8 (OR.py, neuron.py, synapse.py, ALsimParameters.py, helper.py,
experiment1.py, experiment2.py, experiment3.py, scan_geo_breadth.py), which the claims file says to rerun.
The code uses PyGeNN 4, which has no distribution on PyPI and so cannot be put in a hashed lock file.

Kept as in the code: the Euler scheme and its order (synaptic input of the last step, then neurons, then
decay), the 0.2 ms step, the clipping of receptor fractions at 0 and 1, all constants, the way odours, Hill
exponents and connections are drawn.

Different from the code (assumed not to matter; the notebook checks the receptor neurons' spike
counts against those printed in figure2.ipynb, and the simulator against slower settings):
- PN and LN runs start every trial from the network's state after 3 s without odour and simulate 0.9 s
  before, 3 s during and 0.3 s after the odour. The code runs all trials in one sequence, 9 s apart.
- The white noise comes from a table of 2**20 standard normal numbers read at a random place in each
  step (`exact_noise=True` draws every number). Neurons are in single precision, the code in double.
- All-to-all inhibition is summed per glomerulus, which is the same arithmetic as the dense matrix.
"""
import numpy as np
from numba import njit, prange

NGLO, NORN, NPN, NLN = 160, 60, 5, 25
DT = 0.2
CONC = 1e-7 * np.power(10, 0.25) ** np.arange(25)  # experiment1.py
BIN = 5.0  # ms, bins of the PN spike counts (a standard choice, 1/20 of the SDF's width)
IAA = dict(sigma=3.0, eta=0.8, k2=0.1)       # Methods; ALsimParameters.py
GEO = dict(sigma=10.0, eta=4.4, k2=0.003)    # Methods; ALsimParameters.py
GEO_SHIFT = 30


def gauss_odor(m, sigma, eta, k2):
    """helper.gauss_odor: binding rate per receptor type (circular distance) and activation rate."""
    d = np.arange(NGLO) - m
    d = np.minimum(np.abs(d), np.abs(d + NGLO))
    d = np.minimum(np.abs(d), np.abs(d - NGLO))
    return np.column_stack([10.0 ** eta * np.exp(-d ** 2 / (2 * sigma ** 2)), np.full(NGLO, k2)])


def iaa_geosmin(rng, shift=GEO_SHIFT, k2_geo=GEO["k2"]):
    """The "IAA" and "Geosmin" odours, peaks `shift` types apart, shuffled with one permutation."""
    p = rng.permutation(NGLO)
    a = gauss_odor(NGLO // 2, IAA["sigma"], IAA["eta"], IAA["k2"])
    g = gauss_odor(NGLO // 2 + shift, GEO["sigma"], GEO["eta"], k2_geo)
    return [a[p], g[p]]


def draw_until(rng, mu, sd, lo, hi):
    while True:
        x = rng.normal(mu, sd)
        if lo <= x <= hi:
            return x


def experiment1_odors(rng, n=100):
    """experiment1.py: "IAA", "Geosmin" and n - 2 random odours. Returns odours, sigma of each."""
    odors, sig = iaa_geosmin(rng), [IAA["sigma"], GEO["sigma"]]
    for _ in range(n - 2):
        s = draw_until(rng, 3, 0.5, 1.5, np.inf)
        eta = draw_until(rng, 1.5, 0.5, 0.0, 4.0)
        k2 = draw_until(rng, 0.02, 0.02, 0.003, 0.2)
        odors.append(gauss_odor(0, s, eta, k2)[rng.permutation(NGLO)])
        sig.append(s)
    return np.array(odors), np.array(sig)


def breadth_scan_odors():
    """scan_geo_breadth.py: 3 sensitivities x 3 activations x 11 breadths, not shuffled."""
    odors, par = [], []
    for A in (-1, 0, 1):
        for a in (-1, 0, 1):
            for b in range(-5, 6):
                par.append((GEO["eta"] + A, GEO["k2"] * 2.0 ** a, GEO["sigma"] * 10 ** (0.2 * b)))
                odors.append(gauss_odor(NGLO // 2 + GEO_SHIFT, par[-1][2], par[-1][0], par[-1][1]))
    return np.array(odors), np.array(par)


def hill(rng):
    return rng.uniform(0.95, 1.05, NGLO)


def connections(rng):
    """12 receptor neurons of the own type for each PN and LN, drawn with replacement (synapse.py).
    Returned as lists of targets per receptor neuron (PNs numbered first, then LNs)."""
    n_t = NGLO * (NPN + NLN)
    glo = np.r_[np.repeat(np.arange(NGLO), NPN), np.repeat(np.arange(NGLO), NLN)]
    pre = (glo[:, None] * NORN + rng.integers(0, NORN, (n_t, 12))).ravel()
    trg = np.repeat(np.arange(n_t), 12)
    order = np.argsort(pre, kind="stable")
    start = np.searchsorted(pre[order], np.arange(NGLO * NORN + 1))
    return start.astype(np.int64), trg[order].astype(np.int64)


@njit(fastmath=True)
def _lif(V, a, I, G, gad, scale, noise, nA, spk):
    """One Euler step. I is a current, G a conductance towards 0 mV; inhibition is added by the caller."""
    # Three loops over few arrays each, so that the compiler can vectorize them.
    n = np.float32(0.0)
    for i in range(V.size):
        v = V[i]
        V[i] = v + np.float32(DT) * (np.float32(0.01) * (np.float32(-60.0) - v)
                                     + gad * a[i] * (np.float32(-70.0) - v) + scale * I[i] - G[i] * v + nA * noise[i])
    for i in range(V.size):
        s = np.float32(1.0) if V[i] >= np.float32(-40.0) else np.float32(0.0)
        spk[i] = s
        n += s
        V[i] += s * (np.float32(-70.0) - V[i])
    for i in range(V.size):
        a[i] = a[i] * np.float32(1.0 - DT / 1000.0) + np.float32(0.5) * spk[i]
    return n


@njit(fastmath=True)
def _sum(x):
    s = np.float32(0.0)
    for i in range(x.size):
        s += x[i]
    return s


@njit(fastmath=False)
def _receptors(rb, ra, r0, tot, k1, k2):
    """OR.py, two odour channels, k_-1 = k_-2 = 0.025 kHz, with the code's clipping."""
    for g in range(NGLO):
        for c in range(2):
            rb[c, g] = min(1.0, rb[c, g] + DT * (k1[c, g] * r0[g] - 0.025 * rb[c, g] + 0.025 * ra[c, g]
                                                  - k2[c, g] * rb[c, g]))
            ra[c, g] = min(1.0, ra[c, g] + DT * (k2[c, g] * rb[c, g] - 0.025 * ra[c, g]))
        tot[g] = min(1.0, ra[0, g] + ra[1, g])
        r0[g] = max(0.0, 1.0 - min(1.0, rb[0, g] + rb[1, g]) - tot[g])


@njit(fastmath=True)
def _run(k1, k2, table, seed, start, trg, state, t_pre, t_on, t_post, with_al, exact_noise, pn_bins, orn_count, reset):
    """One trial. `state` holds the neurons' variables and is changed in place."""
    np.random.seed(seed)
    nA = np.float32(1.4 / np.sqrt(DT))
    n_orn, n_pn, n_ln = NGLO * NORN, NGLO * NPN, NGLO * NLN
    V, a, gE, sPL, sI = state
    n_all = n_orn + (n_pn + n_ln if with_al else 0)
    I = np.zeros(n_all, np.float32)
    G = np.zeros(n_all, np.float32)
    spk = np.zeros(n_all, np.float32)
    noise = np.empty(n_all, np.float32)
    rb, ra = np.zeros((2, NGLO)), np.zeros((2, NGLO))
    r0, tot, zero = np.ones(NGLO), np.zeros(NGLO), np.zeros((2, NGLO))
    dE, dI = np.float32(np.exp(-DT / 10.0)), np.float32(np.exp(-DT / 20.0))
    on, off = int(round(t_pre / DT)), int(round((t_pre + t_on) / DT))
    steps = int(round((t_pre + t_on + t_post) / DT))
    per_bin = int(round(BIN / DT))
    lng = np.zeros(NGLO, np.float32)
    for t in range(steps):
        for g in range(NGLO):
            x = np.float32(tot[g])
            for i in range(g * NORN, (g + 1) * NORN):
                I[i] = x
        if exact_noise:
            for i in range(n_all):
                noise[i] = np.random.normal()
            z = noise
        else:
            o = np.random.randint(0, table.size - n_all)
            z = table[o:o + n_all]
        n = _lif(V[:n_orn], a[:n_orn], I[:n_orn], G[:n_orn], np.float32(0.0015), np.float32(10.0),
                 z[:n_orn], nA, spk[:n_orn])
        orn_count[0] += int(n)
        if with_al:
            tI = np.float32(0.0)
            for g in range(NGLO):
                tI += sI[g]
            for g in range(NGLO):   # inhibition from all other glomeruli, reversal -80 mV
                inh = tI - sI[g]
                gp, gl = np.float32(5.5e-5) * inh, np.float32(2.0e-5) * inh
                for i in range(g * NPN, (g + 1) * NPN):
                    G[n_orn + i] = gE[i] + gp
                    I[n_orn + i] = np.float32(-80.0) * gp
                e = np.float32(0.001) * sPL[g]
                for i in range(g * NLN, (g + 1) * NLN):
                    G[n_orn + n_pn + i] = gE[n_pn + i] + e + gl
                    I[n_orn + n_pn + i] = np.float32(-80.0) * gl
            p0, l0 = n_orn, n_orn + n_pn
            np_ = _lif(V[p0:l0], a[p0:l0], I[p0:l0], G[p0:l0], np.float32(0.0), np.float32(1.0),
                       z[p0:l0], nA, spk[p0:l0])
            nl_ = _lif(V[l0:n_all], a[l0:n_all], I[l0:n_all], G[l0:n_all], np.float32(0.0005), np.float32(1.0),
                       z[l0:n_all], nA, spk[l0:n_all])
            for i in range(n_pn + n_ln):
                gE[i] *= dE
            for g in range(NGLO):
                sPL[g] *= dE
                sI[g] *= dI
            if n:
                for q in range(0, n_orn, 60):       # blocks of 60, most of them without a spike
                    if _sum(spk[q:q + 60]) == 0:
                        continue
                    for i in range(q, q + 60):
                        if spk[i] == 0:
                            continue
                        for j in range(start[i], start[i + 1]):
                            gE[trg[j]] += np.float32(0.008)
            if np_:
                b = t // per_bin
                for i in range(n_pn):
                    if spk[p0 + i] > 0:
                        sPL[i // NPN] += np.float32(1.0)
                        pn_bins[b, i // NPN] += np.float32(1.0)
            if nl_:
                for g in range(NGLO):
                    lng[g] = _sum(spk[l0 + g * NLN:l0 + (g + 1) * NLN])
                for g in range(NGLO):
                    sI[g] += lng[g]
        if reset and t == off:
            rb[:] = 0.0
            ra[:] = 0.0
            tot[:] = 0.0
            r0[:] = 1.0
        if on <= t < off:
            _receptors(rb, ra, r0, tot, k1, k2)
        else:
            _receptors(rb, ra, r0, tot, zero, k2)


def _rest(with_al):
    n = NGLO * (NORN + (NPN + NLN if with_al else 0))
    return (np.full(n, -60.0, np.float32), np.zeros(n, np.float32), np.zeros(NGLO * (NPN + NLN), np.float32),
            np.zeros(NGLO, np.float32), np.zeros(NGLO, np.float32))


def _table(rng):
    z = rng.standard_normal(2 ** 20).astype(np.float32)
    return (z - z.mean()) / z.std()


@njit(parallel=True)
def _batch(k1, k2, table, seeds, start, trg, s0, t_pre, t_on, t_post, with_al, exact, kernel, wins, reset):
    n = k1.shape[0]
    counts = np.zeros(n, np.int64)
    nb = int(round((t_pre + t_on + t_post) / BIN))
    mean, mx = np.zeros((n, wins.shape[0], NGLO)), np.zeros((n, NGLO))
    h = kernel.size // 2
    for k in prange(n):
        st = (s0[0].copy(), s0[1].copy(), s0[2].copy(), s0[3].copy(), s0[4].copy())
        bins = np.zeros((nb if with_al else 1, NGLO), np.float32)
        c = np.zeros(1, np.int64)
        _run(k1[k], k2[k], table, seeds[k], start, trg, st, t_pre, t_on, t_post, with_al, exact, bins, c, reset)
        counts[k] = c[0]
        if with_al:
            for g in range(NGLO):
                sdf = np.zeros(nb)
                for b in range(nb):
                    if bins[b, g] > 0:
                        for q in range(max(0, b - h), min(nb, b + h + 1)):
                            sdf[q] += bins[b, g] * kernel[q - b + h]
                mx[k, g] = sdf.max() / NPN
                for w in range(wins.shape[0]):
                    mean[k, w, g] = sdf[wins[w, 0]:wins[w, 1]].mean() / NPN
    return counts, mean, mx


def rates(odor_pairs, conc_pairs, hill_exp):
    """(k1 c)^n and k2 per trial and channel (helper.set_odor_simple)."""
    od = np.asarray(odor_pairs)                       # trials x 2 x types x 2
    k1 = (od[..., 0] * np.asarray(conc_pairs)[..., None]) ** hill_exp
    return k1, od[..., 1].copy()


def simulate_al(odor_pairs, conc_pairs, hill_exp, rng, exact_noise=False):
    """Full network. Returns, per trial, the SDF (Gaussian, 100 ms, Hz, cut at 3 sd as in helper.make_sdf)
    averaged over the 5 PNs of each glomerulus: its mean over (0) the 3 s odour, the paper's window, and
    (1) -0.6 to 2.4 s, the window of figure3.ipynb, and its maximum over the trial."""
    k1, k2 = rates(odor_pairs, conc_pairs, hill_exp)
    start, trg = connections(rng)
    table = _table(rng)
    s0 = _rest(True)
    zero = np.zeros((2, NGLO))
    seeds = rng.integers(0, 2 ** 31 - 1, len(k1) + 1)
    _run(zero, zero, table, seeds[-1], start, trg, s0, 3000.0, 0.0, 0.0, True, exact_noise,
         np.zeros((int(3000 / BIN), NGLO), np.float32), np.zeros(1, np.int64), False)
    x = np.arange(-int(300 / BIN), int(300 / BIN) + 1) * BIN
    kernel = np.exp(-x ** 2 / (2 * 100.0 ** 2)) / (100.0 * np.sqrt(2 * np.pi)) * 1000.0
    wins = np.array([[900, 3900], [300, 3300]]) // int(BIN)
    _, mean, mx = _batch(k1, k2, table, seeds, start, trg, s0, 900.0, 3000.0, 300.0, True, exact_noise,
                         kernel, wins, False)
    return mean, mx


def simulate_orn(odor_pairs, conc_pairs, hill_exp, rng, exact_noise=False, reset=False):
    """experiment3.py: receptor neurons only. Spikes of all of them in the 12 s of each trial (3 s before,
    3 s odour, 6 s after), as summed in figure2.ipynb.

    reset=True sets all receptors to unbound when the odour stops. The Methods' equations do not do this.
    ALsim.py changes the odour with push_state_to_device("ORs"), which sends every receptor variable from
    the host to the device; the host's copies of the receptor states are never updated, so on a GPU the
    push puts them back to their initial values."""
    k1, k2 = rates(odor_pairs, conc_pairs, hill_exp)
    s0 = _rest(False)
    e = np.zeros(1, np.int64)
    seeds = rng.integers(0, 2 ** 31 - 1, len(k1))
    return _batch(k1, k2, _table(rng), seeds, e, e, s0, 3000.0, 3000.0, 6000.0, False, exact_noise,
                  np.ones(1), np.zeros((1, 2), np.int64), reset)[0]


EAG_STIMULI = [(a, g) for a in (0.0, 1e-3, 1e-1) for g in (0.0, 1e-6, 1e-5, 1e-4, 1e-3)]


def experiment3(rng, shift=GEO_SHIFT, k2_geo=GEO["k2"], exact_noise=False, reset=False):
    h = hill(rng)
    pair = iaa_geosmin(rng, shift, k2_geo)
    return simulate_orn([pair] * 15, EAG_STIMULI, h, rng, exact_noise, reset)


def monotonicity(x):
    """Methods: m = (x(10^-1) - max x) / mean x over the 25 concentrations (last axis)."""
    return (x[..., -1] - x.max(-1)) / x.mean(-1)
