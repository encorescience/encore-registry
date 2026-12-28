"""The attractor network of Bonnevie et al. (2013), Online Methods, Computational model, equations 1 and 2.

tau ds_i/dt + s_i = g [I + alpha v cos(theta - theta_i) + sum_j W_ij s_j]+ , with
W_ij = W0 heaviside(R - |x_i - x_j - l (cos theta_i, sin theta_i)|) on an N x N sheet with periodic boundaries.
alpha = 1, W0 = -0.015, l = 2, g = 1, R = 25, N = 128 and the 1-ms step are the paper's. Equation 1 prints s_i in the
recurrent sum, read as s_j (the claim's criterion). tau is not printed: "As in ref. 31" (Couey et al. 2013), whose
value, 10 ms, is taken from memory of that paper, which was not supplied. Assumption; 5 and 20 ms are variants.
"""
import math

import numpy as np
from numba import njit

N, R, L, W0, TAU = 128, 25, 2, -0.015, 0.010


@njit(cache=True, fastmath=True, error_model="numpy", inline="always")
def _add(o, a, b, c, d):
    for j in range(128):
        o[j] += (a[j] - b[j]) + (c[j] - d[j])


@njit(cache=True, fastmath=True, error_model="numpy")
def _disc(s, out, P, half):
    """Sum of s over the disc of radius R around every neuron."""
    n = s.shape[0]
    pad = R + 1
    for i in range(n):
        a = np.float32(0)
        P[i, 0] = 0
        for j in range(pad):
            a += s[i, n - pad + j]
            P[i, j + 1] = a
        for j in range(n):
            a += s[i, j]
            P[i, pad + j + 1] = a
        for j in range(pad):
            a += s[i, j]
            P[i, pad + n + j + 1] = a
    out[:] = 0
    for j0 in range(0, n, 128):  # 128 columns at a time, so that the rows in use stay in the fastest cache
        for i in range(n):
            o = out[i, j0:j0 + 128]
            for dy in range(1, R + 1):  # rows +-dy
                h = half[dy + R]
                _add(o, P[(i + dy) % n, pad + j0 + h + 1:], P[(i + dy) % n, pad + j0 - h:],
                     P[(i - dy) % n, pad + j0 + h + 1:], P[(i - dy) % n, pad + j0 - h:])
            q, h = P[i], half[R]
            for j in range(128):
                o[j] += q[pad + j0 + h + 1 + j] - q[pad + j0 - h + j]


@njit(cache=True, fastmath=True, error_model="numpy")
def simulate(s, drive, speed, theta, pref, per, pick, keep, tau=TAU):
    """Integrate with 1-ms steps; `speed` (m/s) and `theta` hold for `per` steps each. Returns the mean rate of the
    picked neurons in every sample; `s` is advanced in place. `pref` is each neuron's preferred direction / (pi/2)."""
    n = s.shape[0]
    half = np.array([int(math.floor(math.sqrt(R * R - d * d) + 1e-9)) for d in range(-R, R + 1)])
    P = np.zeros((n, n + 2 * (R + 1) + 1), np.float32)
    D = np.zeros((n, n), np.float32)
    dx, dy = np.array([L, 0, -L, 0]), np.array([0, L, 0, -L])
    out = np.zeros((speed.size if keep else 1, pick.shape[0]), np.float32)
    a, tiny = np.float32(0.001 / tau), np.float32(1e-20)  # smaller rates are set to 0: subnormal numbers are slow
    vel, w0 = np.zeros(4, np.float32), np.float32(W0)
    s1, d1, drv, k1 = s.ravel(), D.ravel(), np.zeros(n * n, np.float32), pref.ravel()
    at = np.zeros(n * n, np.int64)
    for i in range(n):
        for j in range(n):  # neuron i's inhibition comes from the disc centred at its position less the offset
            k = pref[i, j]
            at[i * n + j] = ((i - dy[k]) % n) * n + (j - dx[k]) % n
    for t in range(speed.size):
        for k in range(4):
            vel[k] = drive + speed[t] * math.cos(theta[t] - k * math.pi / 2)
        for q in range(n * n):
            drv[q] = vel[k1[q]]
        for _ in range(per):
            _disc(s, D, P, half)
            for q in range(n * n):
                x = drv[q] + w0 * d1[at[q]]
                v = s1[q] + a * (max(x, np.float32(0)) - s1[q])
                s1[q] = v if v > tiny else np.float32(0)
            if keep:
                for q in range(pick.shape[0]):
                    out[t, q] += s[pick[q, 0], pick[q, 1]] / per
    return out


def preferences(directions=4):
    """Preferred directions in 2 x 2 tiles, k = 0 to 3 (refs. 30 and 31's scheme), or k = 1, 2, 3 as printed, which are
    laid out in repeating triplets along each row, shifted by one from row to row (the paper gives no layout)."""
    i, j = np.mgrid[:N, :N]
    return (2 * (i % 2) + j % 2 if directions == 4 else 1 + (i + j) % 3).astype(np.int64)


def hexagonal(rng, drive=6.0, settle=2.0):
    """A hexagonal pattern that fits the sheet, settled for `settle` s without movement at strong drive."""
    y, x = np.mgrid[:N, :N] / N * 2 * np.pi
    m = HEX
    ph = rng.uniform(0, 2 * np.pi, 2)
    k = [(m[0], 0), (m[0] // 2, m[1]), (m[0] // 2 - m[0], m[1])]
    s = sum(np.cos(a * x + b * y + (ph[0] * a + ph[1] * b)) for a, b in k)
    s = np.maximum(s, 0).astype(np.float32) * np.float32(drive / 6)
    if settle:
        z = np.zeros(int(settle * 50))
        simulate(s, drive, z, z, preferences(), 20, np.zeros((1, 2), np.int64), False)
    return s


HEX = (4, 4)  # spots 32 neurons apart in rows 32 apart, the spacing the network settles to by itself


def run_model(row, drive, heading, directions, idx, sd, tau=TAU, start=0, n_pick=250):
    """One 10-min simulation on the first baseline block of a cell's session; grid score and mean vector length of
    `n_pick` random neurons, measured as in the experiment (gridmusc).

    `heading` is "head direction" (from the two LEDs, as M words it; a constant offset between the LEDs' axis and the
    nose turns the pattern's path as a whole and changes nothing) or "movement" (direction of the smoothed path).
    `start` k draws another start pattern and other neurons, from the claim's seed plus 1000 k."""
    import gridmusc as G
    import pandas as pd
    c = G.Cell(row)
    pa = c.path[0]
    n = min(pa.n, 30000)
    fill = lambda v: pd.Series(v[:n]).interpolate(limit_direction="both").to_numpy()
    x, y = fill(pa.x), fill(pa.y)
    vx, vy = np.gradient(x) * G.FS / 100, np.gradient(y) * G.FS / 100
    speed = np.hypot(vx, vy)
    th = np.arctan2(vy, vx) if heading == "movement" else pd.Series(pa.hd[:n]).ffill().bfill().to_numpy()
    rng = np.random.default_rng([sd + 1000 * start, idx])
    s = hexagonal(rng)
    out = simulate(s, float(drive), speed, th, preferences(directions), 20, rng.integers(0, N, (n_pick, 2)), True, tau)
    m = np.zeros(pa.n, bool)
    m[:n] = True
    occ = G.occupancy(pa, m)
    A = G.Autocorr(occ > 0)
    b, h = pa.bin[:n], (np.floor(np.mod(th, 2 * np.pi) / (2 * np.pi / 120)).astype(int) % 120)
    k = b >= 0
    hocc = np.bincount(h[k], minlength=120) / G.FS
    res = []
    for q in range(n_pick):
        r = out[k, q] / G.FS
        ac = A(G.smooth_rate(np.bincount(b[k], r, minlength=pa.nb ** 2).reshape(pa.nb, pa.nb), occ))
        res.append((G.grid_score(ac, c.rmax)[0] if ac is not None else np.nan, G.tuning_from(np.bincount(h[k], r, minlength=120), hocc)[0]))
    return pd.DataFrame(res, columns=["grid", "mvl"]).assign(session=row["session"], drive=drive, heading=heading, directions=directions, tau=tau, start=start,
                                                            pick=np.arange(n_pick), mean_rate=float(out.mean()))
