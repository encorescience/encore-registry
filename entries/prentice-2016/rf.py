"""Receptive fields of cells and modes from the checkerboard, after Supplement 3 of Prentice et al. (2016).

From the paper: the spatial part by singular value decomposition over time, smoothing with a Gaussian of 1 check standard
deviation, interpolation by 4, the 29 x 29 interpolated window on the extremal point (Supplement 3); the unconstrained
difference of Gaussians and the noise and dipole rules, 4.5 and -0.4 (3.a, Eqs. 34 to 36); the single Gaussian with
Sigma = L L^T, the radius sqrt(5.991 lambda_1) and its error from L11 and L21 (3.b, Eqs. 38 to 40); the classes at one and
two standard deviations of that error (3.c, Eqs. 41 to 43). 100 random starts for each fit (3.a, 3.b).

Not the paper's: the difference of Gaussians is minimized by Levenberg-Marquardt from 100 random starts, where the paper used
a genetic algorithm; both look for the least-squares minimum. The interpolation is a cubic spline, a standard choice. The
derivatives of Eq. 40 are taken numerically. The parameter variances are those of the least-squares fit, MSE (J'J)^-1.
This is an assumption: the paper says only "estimated via our fitting procedure" (3.b, after Eq. 39) and fits by ordinary
least squares. Its Eq. 35 (3.a.1) equates the noise variance with the MSE if the points of the field are independent, but
as a condition in the test for noise modes, so it is weaker support. The points are not independent after the smoothing
and the interpolation, so this error is several times too small. `bootstrap` gives
the sampling error of the radius without that assumption; it is not the paper's method and is shown as a second reading.
"""

import numpy as np
from scipy.ndimage import gaussian_filter, zoom
from scipy.optimize import least_squares

UM = 55.0                                    # a check on the retina (Methods, Visual stimulation)
HALF = 14                                    # 29 x 29 window
yy, xx = np.mgrid[-HALF:HALF + 1, -HALF:HALF + 1].astype(float)


def separable(K):
    """Best separable approximation of a lags x 40 x 40 average. The temporal profile is signed so that its largest
    peak is positive; the spatial part then carries the polarity (positive ON, negative OFF)."""
    u, s, v = np.linalg.svd(K.reshape(len(K), -1), full_matrices=False)
    t, x = u[:, 0], v[0].reshape(K.shape[1:]) * s[0]
    if t[np.abs(t).argmax()] < 0:
        t, x = -t, -x
    return t, x


def window(space, kernel="3x3"):
    """Smoothed with a Gaussian of 1 check standard deviation (kernel: "full", cut at 4 checks, or "3x3", cut at one
    check, the default size of MATLAB's fspecial), interpolated by 4 and cut to 29 x 29 around the extremal point. Returns the window (nan outside the
    screen), its centre in checks and the value there."""
    z = gaussian_filter(space, 1.0, mode="nearest", truncate={"full": 4.0, "3x3": 1.0}[kernel])
    n = z.shape[0]
    f = zoom(z, ((n - 1) * 4 + 1) / n, order=3, grid_mode=False)
    r, c = np.unravel_index(np.abs(f).argmax(), f.shape)
    g = np.pad(f, HALF, constant_values=np.nan)[r:r + 2 * HALF + 1, c:c + 2 * HALF + 1]
    return g, (r / 4, c / 4), f[r, c]


def _gauss(q, x, y):
    """Unnormalized Gaussian with Sigma = L L^T (L lower triangular) and its derivatives to mx, my, L11, L21, L22."""
    mx, my, a, b, c = q
    u = (x - mx) / a
    v = (y - my - b * u) / c
    g = np.exp(-0.5 * (u * u + v * v))
    return g, np.stack([g * (u / a - v * b / (a * c)), g * v / c, g * (u * u / a - v * b * u / (a * c)), g * v * u / c,
                        g * v * v / c], 1)


def _fit(z, x, y, k, starts, rng):
    """Least squares of a sum of k Gaussians with free signed amplitudes; the best of `starts` random starts."""
    scale = np.abs(z).max()
    z = z / scale

    def model(p):
        return sum(p[6 * j] * _gauss(p[6 * j + 1:6 * j + 6], x, y)[0] for j in range(k))

    def jac(p):
        J = []
        for j in range(k):
            g, d = _gauss(p[6 * j + 1:6 * j + 6], x, y)
            J += [g[:, None], p[6 * j] * d]
        return np.concatenate(J, 1)

    lo = np.tile([-50, -20, -20, 0.8, -40, 0.8], k)
    hi = np.tile([50, 20, 20, 40, 40, 40], k)
    best, costs = None, []
    for s in range(starts):
        p = []
        for j in range(k):
            wide = 2 if j == 0 else 8
            p += [np.sign(z[np.abs(z).argmax()]) * rng.uniform(0.3, 1.5) * (1 if j == 0 else rng.choice([-1, 1])),
                  rng.uniform(-wide, wide), rng.uniform(-wide, wide), rng.uniform(2, 8), rng.uniform(-2, 2), rng.uniform(2, 8)]
        try:
            r = least_squares(lambda p: model(p) - z, p, jac, bounds=(lo, hi), max_nfev=60, xtol=1e-7, ftol=1e-7)
        except (ValueError, np.linalg.LinAlgError):
            continue
        costs.append(r.cost)
        if best is None or r.cost < best.cost:
            best = r
    p = best.x.copy()
    for j in range(k):
        p[6 * j] *= scale
    return p, 2 * best.cost / len(z) * scale ** 2, best.jac, np.array(costs) * scale ** 2


def _radius(a, b, c):
    """Semi-major axis of the 95% ellipse, in interpolated steps (Eq. 38)."""
    L = np.array([[a, 0], [b, c]])
    return np.sqrt(5.991 * np.linalg.eigvalsh(L @ L.T)[-1])


def characterize(job):
    """Fits of one receptive field. job: name, K (lags x 40 x 40), seed, starts, dog (whether to fit the difference of
    Gaussians), kernel (see window). Lengths come back in micrometres, the ellipse in checks."""
    t, space = separable(job["K"])
    w, centre, peak = window(space, job.get("kernel", "3x3"))
    ok = np.isfinite(w)
    x, y, z = xx[ok], yy[ok], w[ok]
    rng = np.random.default_rng(job["seed"])
    out = dict(name=job["name"], time=t, window=w, centre=centre, peak=peak, polarity=np.sign(peak))
    k3 = job["K"]
    out["extremal"] = np.sign(k3.ravel()[np.abs(k3).argmax()])
    p, mse, J, costs = _fit(z, x, y, 1, job["starts"], rng)
    a, b, c = p[3:6]
    r = _radius(a, b, c)
    # amplitudes in J are for the scaled data; the shape parameters are unaffected by the scale
    s2 = mse / np.abs(z).max() ** 2 * len(z) / (len(z) - 6)
    var = np.diag(np.linalg.pinv(J.T @ J)) * s2
    d = 1e-4
    g = [(_radius(a + d, b, c) - _radius(a - d, b, c)) / (2 * d), (_radius(a, b + d, c) - _radius(a, b - d, c)) / (2 * d),
         (_radius(a, b, c + d) - _radius(a, b, c - d)) / (2 * d)]
    out["radius"] = r / 4 * UM
    out["radius_sd"] = np.sqrt(var[3] * g[0] ** 2 + var[4] * g[1] ** 2) / 4 * UM                        # Eq. 39, two terms
    out["radius_sd3"] = np.sqrt(var[3] * g[0] ** 2 + var[4] * g[1] ** 2 + var[5] * g[2] ** 2) / 4 * UM  # with L22 too
    L = np.array([[a, 0], [b, c]]) / 4
    out["cov"] = L @ L.T                                                    # (col, row) in checks
    out["mean"] = np.array([centre[1] + p[1] / 4, centre[0] + p[2] / 4])      # (col, row) in checks
    out["near_best"] = np.mean(costs < costs.min() * 1.01)
    if job.get("dog"):
        q, mse2, _, costs2 = _fit(z, x, y, 2, job["starts"], rng)
        f = (q[0] * _gauss(q[1:6], xx.ravel(), yy.ravel())[0] + q[6] * _gauss(q[7:12], xx.ravel(), yy.ravel())[0]).reshape(xx.shape)
        # extrema of the fitted surface: interior points above or below their 8 neighbours
        nb = np.stack([np.roll(np.roll(f, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0)])
        inner = np.zeros(f.shape, bool)
        inner[1:-1, 1:-1] = True
        e = f[inner & ((f > nb.max(0)) | (f < nb.min(0)))]
        e = e[np.argsort(-np.abs(e))]
        v1 = e[0] if len(e) else 0.0
        opposite = e[np.sign(e) == -np.sign(v1)]
        out["snr"] = np.abs(peak) / np.sqrt(mse2)
        out["ratio"] = e[1] / v1 if len(e) > 1 else 0.0                       # the second-largest extremum, V2 / V1
        out["ratio_opp"] = opposite[0] / v1 if len(opposite) else 0.0           # the largest of opposite sign
        out["ratio_range"] = -(np.max(-np.sign(v1) * f) / np.abs(v1)) if v1 else 0.0   # opposite extreme, edges included
        out["near_best2"] = np.mean(costs2 < costs2.min() * 1.01)
    return out


def ellipse_masks(rs, step=0.25, size=40):
    """One-standard-deviation ellipses of the single Gaussian fits as masks on a grid of `step` checks."""
    g = np.arange(0, size, step)
    X, Y = np.meshgrid(g, g)
    out = []
    for r in rs:
        d = np.stack([X - r["mean"][0], Y - r["mean"][1]], -1)
        out.append(np.einsum("...i,ij,...j->...", d, np.linalg.inv(r["cov"]), d) <= 1)
    return np.array(out)


def time_measures(t):
    """(lag of the largest peak, its full width at half maximum, ratio of the largest opposite extremum), lags in frames
    counted back from the bin."""
    k = int(np.abs(t).argmax())
    t = t * np.sign(t[k]) / np.abs(t[k])
    a = k
    while a > 0 and t[a - 1] >= 0.5:
        a -= 1
    b = k
    while b < len(t) - 1 and t[b + 1] >= 0.5:
        b += 1
    left = a - (t[a] - 0.5) / (t[a] - t[a - 1]) if a > 0 else 0.0
    right = b + (t[b] - 0.5) / (t[b] - t[b + 1]) if b < len(t) - 1 else float(b)
    return k, right - left, -t.min()


def bootstrap(job):
    """Standard deviation of a mode's radius over resamples of the mode's visits (runs of consecutive bins), drawn with
    replacement. The temporal profile is held at that of the whole average. job: name, board, k (positions of the mode's bins in
    board.bins), time, seed, n (resamples), kernel."""
    import treehmm as th
    k, kern = job["k"], job.get("kernel", "3x3")
    board = th.DATA[job["board"]]
    Z = board.filtered(k, job["time"])
    cut = np.flatnonzero(np.r_[True, np.diff(board.bins[k]) > 1])
    S, n = np.add.reduceat(Z, cut, axis=0), np.diff(np.r_[cut, len(k)])
    rng = np.random.default_rng(job["seed"])
    r = []
    for _ in range(job["n"]):
        w = np.bincount(rng.integers(len(cut), size=len(cut)), minlength=len(cut)).astype(np.float32)
        x = (w @ S / (w @ n)).reshape(40, 40, order="F")
        r.append(_quick_radius(x, kern, rng))
    return dict(name=job["name"], radii=np.array(r), visits=len(cut))


def _quick_radius(space, kernel, rng, starts=3):
    """Radius (um) of the single Gaussian fitted to one spatial field."""
    w = window(space, kernel)[0]
    ok = np.isfinite(w)
    p = _fit(w[ok], xx[ok], yy[ok], 1, starts, rng)[0]
    return _radius(*p[3:6]) / 4 * UM


def error_check(job):
    """Known fields (a Gaussian of `sigma` checks and height 1) with independent noise of sd `noise` on each check, put
    through the analysis `n` times. Returns the radii and the errors that characterize gives for them."""
    rng = np.random.default_rng(job["seed"])
    r, c = np.mgrid[0:40, 0:40]
    out = []
    for i in range(job["n"]):
        x = np.exp(-((r - 20) ** 2 + (c - 20) ** 2) / 2 / job["sigma"] ** 2) + rng.normal(0, job["noise"], (40, 40))
        q = characterize(dict(name=i, K=np.outer([0.0, 1.0, 0.5], x.ravel()).reshape(3, 40, 40), seed=i, starts=3, kernel=job["kernel"]))
        out.append((q["radius"], q["radius_sd"]))
    return np.array(out).T
