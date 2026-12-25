"""Virtual fish in a temperature gradient, and the KL divergence between fish and simulation, for
Balakrishnan & Haesemeyer (2025); the fish are DANDI:000707 and DANDI:000708 (see tn_behavior.py).

Geometry and timing from the header block SIMULATION of claims/balakrishnan-2025.yaml and from
https://github.com/kaarthik-balakrishnan/thermonavigation-simulation at a000007 ("simulation code").
"""
import numba as nb
import numpy as np

PX = 7.0                       # pixels per mm
LENGTH, WIDTH = 1464, 320      # pixels (Methods, Simulations)
FULL_LENGTH = 2562             # pixels, 18 to 32 C (simulation code)
FRAMES, BURN = 180_000, 12_000
MOVE = 20                      # frames per bout (simulation code)
REGIMES = {"cold": (26.0, 18.0, LENGTH), "hot": (32.0, 24.0, LENGTH), "full": (32.0, 18.0, FULL_LENGTH)}
MAX_BOUTS = 12_000
# columns of the simulated bout table
S_FRAME, S_DISP, S_ANGLE, S_IBI, S_TEMP, S_DT, S_X, S_Y, S_MODE = range(9)


@nb.njit(cache=False)
def add_path(hist, frame, wait, t0, t1, lo, width):
    """Count the frames of one interbout interval (at the start position) and one bout (20 evenly spaced
    positions) in a histogram of temperature, for frames from BURN to FRAMES."""
    a, b = max(frame, BURN), min(frame + wait, FRAMES)
    k = int(np.floor((t0 - lo) / width))
    if b > a and 0 <= k < hist.size:
        hist[k] += b - a
    for m in range(MOVE):
        f = frame + wait + m
        if BURN <= f < FRAMES:
            k = int(np.floor((t0 + (t1 - t0) * m / (MOVE - 1) - lo) / width))
            if 0 <= k < hist.size:
                hist[k] += 1


@nb.njit(cache=False)
def move(x, y, heading, angle, disp, end):
    """Turn, then swim along the new heading; the position is clipped to the arena."""
    heading += np.radians(angle)
    x2 = min(max(x + disp * PX * np.cos(heading), 0.0), WIDTH)
    y2 = min(max(y + disp * PX * np.sin(heading), 0.0), end)
    return x2, y2, heading


@nb.njit(cache=False)
def _nonparametric(seed, front, back, end, order, first, count, cell, dT0, disp, angle, ibi, joint, lo, width, nbins):
    np.random.seed(seed)
    hist = np.zeros(nbins)
    y, x, heading = np.random.randint(0, end) * 1.0, np.random.randint(0, 300) * 1.0, np.random.uniform(0, 2 * np.pi)
    T = front + (back - front) * y / end
    dT, frame = 0.0, 0
    nT, nD = cell.shape
    while frame < FRAMES:
        i = min(max(int((T - 18) / 0.5), 0), nT - 1)
        j = min(max(int(np.floor((dT - dT0) / 0.05)), 0), nD - 1)
        c = cell[i, j]
        a = order[first[c] + np.random.randint(count[c])]
        if joint:
            b = d = a
        else:
            b, d = order[first[c] + np.random.randint(count[c])], order[first[c] + np.random.randint(count[c])]
        x2, y2, heading = move(x, y, heading, angle[a], disp[b], end)
        T2 = front + (back - front) * y2 / end
        wait = int(ibi[d] / 10)
        add_path(hist, frame, wait, T, T2, lo, width)
        frame += wait + MOVE
        dT, x, y, T = T2 - T, x2, y2, T2
    return hist


def nonparametric(bouts, regime, bins, rng, joint=True, n=200):
    """Simulated fish that draw their swims from the fish's bouts of the same temperature (0.5 C) and
    previous temperature change (0.05 C). A state without bouts takes those of the nearest filled bin.

    joint=True draws turn, displacement and next interbout interval of one bout (Methods). joint=False
    draws the three from separate bouts of the bin, takes the interval that preceded each, and puts changes
    beyond 0.25 C in the outermost bins (simulation code, variant)."""
    dT0 = -0.25 if not joint else -0.5
    nT, nD = 28, 11 if not joint else 20
    ibi = (bouts.next_ibi if joint else bouts.ibi).values
    ok = np.isfinite(ibi)
    b, ibi = bouts[ok], ibi[ok]
    i = np.clip(((b.temp.values - 18) / 0.5).astype(int), 0, nT - 1)
    j = np.clip(np.floor((b.dT.values - dT0) / 0.05).astype(int), 0, nD - 1)
    key = i * nD + j
    order = np.argsort(key, kind="stable")
    count = np.bincount(key, minlength=nT * nD)
    first = np.r_[0, np.cumsum(count)[:-1]]
    filled = np.argwhere(count.reshape(nT, nD) > 0)
    cell = np.zeros((nT, nD), np.int64)
    for a in range(nT):
        for c in range(nD):
            k = np.argmin((filled[:, 0] - a) ** 2 + (filled[:, 1] - c) ** 2)
            cell[a, c] = filled[k, 0] * nD + filled[k, 1]
    front, back, end = REGIMES[regime]
    return np.array([_nonparametric(int(s), front, back, end, order, first, count, cell, dT0, b.disp.values,
                                    b.angle.values, ibi, joint, bins[0], bins[1] - bins[0], len(bins) - 1)
                     for s in rng.integers(0, 2 ** 31, n)])


def kl(p, q):
    """KL divergence of q from p, natural logarithm; both are normalised here."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    p, q = p / p.sum(), q / q.sum()
    m = p > 0
    return np.sum(p[m] * np.log(p[m] / q[m]))


def fish_occupancy(fish, regime, passing):
    """Occupancy of the fish in the bins used for KL: pooled frames (code) and mean of the fish's own
    distributions (Methods)."""
    h = np.array([f[f"kl_{regime}"] for f in fish if f["condition"] == regime and passing(f)], float)
    return {"mean of fish": (h / h.sum(1, keepdims=True)).mean(0), "pooled frames": h.sum(0) / h.sum()}
