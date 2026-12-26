"""The paper's model: a multivariate Hawkes process, for the claims on its simulations.

The paper's code, mhpSim.m (Figshare 24530434 version 1; version 2 holds the same file and adds
getLocCon.m), draws each event from the intensities of all N units, which is too slow for N = 10^4
here. The process is linear, so it is also a Poisson cluster process (Hawkes and Oakes 1974):
spontaneous spikes at a constant rate, each spike of unit j giving a Poisson number of spikes with mean
C_ij in every unit i, at delays drawn from the kernel exp(-t). `simulate` draws that, which has the
same distribution. `simulate_direct` is a port of mhpSim.m, used in the notebook to check it on a
small network.

Parameters: N = 10^4, connection probability 0.1, kernel exp(-t), mu = 6, C scaled to a largest eigenvalue L
(Results, Theory of critical dynamics confirms experimental results). mu has two readings [I]:
(a) 6 shared by all units, as mhpSim.m divides its rate argument by N; (b) 6 for each unit.
"""

import numpy as np
from numba import njit
from scipy import sparse

import crit

N_UNITS = 10_000
P_CONNECT = 0.1
MU = 6.0
N_SAMPLE = 200          # "a subset of only 200 units" (same section)


def random_network(rng, n=N_UNITS, p=P_CONNECT):
    """Targets of each unit as (start, target); each connection present with probability p, as
    rand(N, N) < p in mhpSim.m."""
    deg = rng.binomial(n, p, n)
    start = np.concatenate([[0], np.cumsum(deg)])
    target = np.empty(start[-1], np.int16)
    _fill(rng, n, start, target)
    return start, target


@njit(cache=True)
def _fill(rng, n, start, target):
    mark = np.full(n, -1, np.int32)
    for j in range(n):
        for k in range(start[j], start[j + 1]):
            i = int(rng.random() * n)
            while mark[i] == j:
                i = int(rng.random() * n)
            mark[i] = j
            target[k] = i


def lattice_network(side, length=50, periodic=False, self_connections=False):
    """Each site connected to the sites of a square of `side` centred on it (Fig. S7 legend).
    getLocCon.m (Figshare 24530434 version 2) has open edges and leaves out self-connections; the other
    readings are variants."""
    h = (side - 1) // 2
    x, y = np.divmod(np.arange(length**2), length)
    dx, dy = np.abs(x[:, None] - x[None]), np.abs(y[:, None] - y[None])
    if periodic:
        dx, dy = np.minimum(dx, length - dx), np.minimum(dy, length - dy)
    C = (dx <= h) & (dy <= h)
    if not self_connections:
        np.fill_diagonal(C, False)
    deg = C.sum(1)
    return np.concatenate([[0], np.cumsum(deg)]), np.nonzero(C)[1].astype(np.int16)


def largest_eigenvalue(net, iterations=3000, tol=1e-10):
    """Power iteration; the matrix is non-negative, so its largest eigenvalue is real."""
    start, target = net
    n = len(start) - 1
    A = sparse.csr_matrix((np.ones(len(target), np.float32), target, start), shape=(n, n)).T.tocsr()
    v, old = np.ones(n, np.float64) / np.sqrt(n), 0.0
    for _ in range(iterations):
        u = A @ v
        new = np.linalg.norm(u)
        v = u / new
        if abs(new - old) < tol * new:
            break
        old = new
    return new


@njit(cache=True)
def _grow(a, n):
    b = np.empty(n, a.dtype)
    b[:len(a)] = a
    return b


@njit(cache=True)
def _cascade(rng, t, u, n, start, target, w, T):
    """Offspring of every spike, appended until none is left. t and u hold n first spikes."""
    i = 0
    while i < n:
        j = u[i]
        d = start[j + 1] - start[j]
        k = rng.poisson(w * d) if d > 0 else 0
        if n + k > len(t):
            t, u = _grow(t, int(1.5 * (n + k))), _grow(u, int(1.5 * (n + k)))
        for _ in range(k):
            s = t[i] + rng.exponential(1.0)
            if s < T:
                t[n], u[n] = s, target[start[j] + int(rng.random() * d)]
                n += 1
        i += 1
    return t[:n], u[:n]


def simulate(rng, net, L, T, mu_total=None, mu_unit=None, rho=None):
    """Spike times in [0, T) and units. With mu_total (reading a) the run starts 10/(1-L) earlier and
    that part is dropped. With mu_unit (reading b) such a lead-in would cost far more than the run, so it starts at
    the stationary mean intensity, whose fluctuations are about 0.3% there."""
    start, target = net
    n = len(start) - 1
    w = L / (largest_eigenvalue(net) if rho is None else rho)
    if mu_unit is None:
        lead = 10 / (1 - L)
        k = rng.poisson(mu_total * (T + lead))
        t0, u0 = rng.random(k) * (T + lead) - lead, rng.integers(0, n, k)
    else:
        A = sparse.csr_matrix((np.full(len(target), w), target, start), shape=(n, n)).T.tocsr()
        lam = np.full(n, mu_unit / (1 - L))
        for _ in range(int(40 / (1 - L)) if n < N_UNITS else 40):
            old, lam = lam, mu_unit + A @ lam
        lam = lam + (lam - old) * L / (1 - L)            # the rest of the geometric series
        k1, k2 = rng.poisson(mu_unit * n * T), rng.poisson((lam - mu_unit) * (1 - np.exp(-T)))
        t0 = np.concatenate([rng.random(k1) * T, -np.log1p(-rng.random(k2.sum()) * (1 - np.exp(-T)))])
        u0 = np.concatenate([rng.integers(0, n, k1), np.repeat(np.arange(n), k2)])
    cap = int(1.3 * len(t0) / (1 - L)) + 1000 if mu_unit is None else int(6 * len(t0)) + 1000
    t, u = np.empty(cap), np.empty(cap, np.int16)
    t[:len(t0)], u[:len(t0)] = t0, u0
    t, u = _cascade(rng, t, u, len(t0), start, target, w, T)
    keep = t >= 0
    return t[keep], u[keep]


@njit(cache=True)
def simulate_direct(rng, C, mu, n_spikes):
    """Port of mhpSim.m: per event, the waiting time of every unit's excited and baseline parts."""
    n = len(C)
    lam = np.zeros(n)                       # intensity above the baseline mu
    st, clu, t = np.empty(n_spikes), np.empty(n_spikes, np.int64), 0.0
    for e in range(n_spikes):
        best, idx = np.inf, 0
        for i in range(n):
            s = -np.log(rng.random()) / mu
            if lam[i] > 0:
                d = 1 + np.log(rng.random()) / lam[i]
                if d > 0:
                    s = min(s, -np.log(d))
            if s < best:
                best, idx = s, i
        t += best
        st[e], clu[e] = t, idx
        lam = lam * np.exp(-best) + C[:, idx]
    return st, clu


def as_recording(t, u, units, T):
    """The spikes of `units` in the form crit.Counts takes."""
    new = np.full(int(u.max()) + 1 if len(u) else 1, -1, np.int32)
    units = np.asarray(units)
    units = units[units < len(new)]
    new[units] = np.arange(len(units))
    k = new[u]
    keep = k >= 0
    return dict(ts=t[keep], unit=k[keep], ids=units, T=T, isi=T / max(keep.sum(), 1))


def run_random(seed, L, spikes=600_000, reading="a", n_sample=N_SAMPLE):
    """One simulation of the main model, long enough for `spikes` spikes in 200 units. Returns the
    spike times, units, a random order of the units (its first k are the sample of k) and T."""
    rng = np.random.default_rng(seed)
    net = random_network(rng)
    rate = MU * (1 if reading == "a" else N_UNITS) / (1 - L)            # of all units
    T = spikes * N_UNITS / N_SAMPLE / rate
    t, u = simulate(rng, net, L, T, **({"mu_total": MU} if reading == "a" else {"mu_unit": MU}))
    return t, u, rng.permutation(N_UNITS), T


def range_curve(rec, mult, n_target, fits=("main", "cont", "ref38", "literal")):
    """Avalanche fits (crit.fit_all) of the population sum of `rec` at each multiple of its <ISI>, on
    the first n_target avalanches (Figure 3 legend: matched to the experiments' average for each
    dT/<ISI>). The counts are made for as much of the run as those avalanches need."""
    out = []
    for m, target in zip(mult, n_target):
        dt, frac = m * rec["isi"], min(1.0, 700_000 / max(len(rec["ts"]), 1))
        while True:
            T = rec["T"] * frac
            M = int(T / dt)
            ts = rec["ts"] if frac == 1 else rec["ts"][rec["ts"] < T]
            X = np.bincount((ts / dt).astype(np.int64), minlength=M)[:M].astype(float)
            if frac == 1 or len(crit.avalanches(X)[0]) >= target:
                break
            frac = min(1.0, 2 * frac)
        out += [dict(at=m, **r) for r in crit.fit_all(X, fits=fits, max_avalanches=int(target))]
    return out


# ---------------------------------------------------------------- jobs, one simulation each

def curve_job(args):
    """Fits against the bin for samples of the given sizes from one simulation."""
    seed_no, seed, L, reading, mult, target, samples = args
    t, u, order, T = run_random(seed, L, reading=reading)
    rows = []
    for n in samples:
        rec = as_recording(t, u, order[:n], T)
        rows += [dict(seed=seed_no, L=L, mu=reading, sample=n, spikes=len(rec["ts"]), **r)
                 for r in range_curve(rec, mult, target)]
    return rows


def removal_job(args):
    """Size range of 200 units at L = 0.99 after removing PCs 1..d, d = 0..5 (Figure 3I)."""
    seed_no, seed, reading, m, target = args
    t, u, order, T = run_random(seed, 0.99, reading=reading)
    rec = as_recording(t, u, order[:N_SAMPLE], T)
    c = crit.Counts(rec, m * rec["isi"])
    return [dict(seed=seed_no, mu=reading, at=m, fit=b, removed=d, var1=c.pca()[0][0] / c.pca()[0].sum(),
                 range=crit.fit_power_law(crit.avalanches(c.psum(d + 1, c.N))[0][:int(target)], bounds=b)["range"])
            for d in range(6) for b in ("authors", "ref38", "literal")]


def divergence_job(args):
    """Rate per unit and autocorrelation time of the population sum of all units, in bins of one
    time unit of the kernel. (a) lag at which it falls below 0.1; (b) exponential fit to the
    autocorrelation from lag 1 to that lag."""
    seed_no, seed, L = args
    t, u, order, T = run_random(seed, L)
    out = dict(seed=seed_no, L=L, rate=len(t) / T / N_UNITS)
    for name, x in (("all", t), ("200", as_recording(t, u, order[:N_SAMPLE], T)["ts"])):
        ac = crit.autocorrelation(np.bincount(x.astype(np.int64), minlength=int(T))[:int(T)].astype(float), 3000)
        k = crit.drop_lag(ac)
        out[f"lag_{name}"] = k
        out[f"tau_{name}"] = -1 / np.polyfit(np.arange(1, k), np.log(ac[1:k]), 1)[0] if k > 2 else np.nan
    return out


def lattice_job(args):
    """Critical dimension of the central 15 x 15 patch of the 50 x 50 lattice at 30 <ISI> (Fig. S7)."""
    seed_no, seed, side, periodic, self_connections, reading, spikes = args
    rng = np.random.default_rng(seed)
    net = lattice_network(side, 50, periodic, self_connections)
    x, y = np.divmod(np.arange(2500), 50)
    patch = np.nonzero((x >= 17) & (x < 32) & (y >= 17) & (y < 32))[0]
    rate = MU * (1 if reading == "a" else 2500) / (1 - 0.99) * 225 / 2500        # about, of the patch
    t, u = simulate(rng, net, 0.99, spikes / rate, **({"mu_total": MU} if reading == "a" else {"mu_unit": MU}))
    rec = as_recording(t, u, patch, spikes / rate)
    c = crit.Counts(rec, 30 * rec["isi"])
    out = []
    # no bounds only on the paper's own lattice, as that curve seldom stops early
    for b in ("authors", "ref38") + (("literal",) if reading == "a" and not periodic and not self_connections else ()):
        curve = crit.removal_curve(c, 100, stop_below=True, bounds=b)
        dc = len(curve) - 1 if curve[-1] < crit.CUTOFF and len(curve) > 1 else np.nan
        out.append(dict(seed=seed_no, side=side, periodic=periodic, self=self_connections, mu=reading, fit=b,
                        spikes=len(rec["ts"]), start=curve[0], dc=dc))
    return out
