"""Measures on fitted models and simulations for the claims of Cui et al. (2013).

Eq. numbers are the paper's. Choices the paper leaves open are named in the docstrings; the claims
file (claims/cui-2013.yaml) lists the readings."""
import numba as nb
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.special import ndtri

from mtflow import GX, GY, NX, NSP, softplus

KEYS = ("E", "ES", "EN", "ESN")


def latency(k, lobe="largest"):
    """Peak of a cubic spline through five points around the kernel's peak, ms (paper, Measurement of the
    properties of suppressive components, last paragraph). Lag 0 is the bin of the response itself. The sign of a
    kernel is not constrained in the fit: the peak is that of the lobe with the largest absolute value, or, with
    lobe='positive', the largest positive value, which is a smaller lobe when the main one is negative."""
    k = k * np.sign(k[np.abs(k).argmax()]) if lobe == "largest" else k
    i = int(np.clip(np.argmax(k), 2, len(k) - 3))
    x = np.arange(i - 2, i + 3)
    f = np.linspace(i - 2, i + 2, 401)
    return float(f[np.argmax(CubicSpline(x, k[i - 2:i + 3])(f))] * 25)


def main_sign(c):
    """1 when the main lobe of the component's kernel, times its speed tuning at its largest value, has the sign
    the component is named for (excitation raises the rate, suppression lowers it), -1 when it is reversed."""
    return int(np.sign(c.k[np.abs(c.k).argmax()]) * np.sign(c.c[np.abs(c.c).argmax()]))


def centre(w):
    a = np.abs(w)
    return np.array([(a * GX).sum(), (a * GY).sum()]) / a.sum()


def distance(w, c, norm=True):
    """Eqs. 10 and 11: weighted distance of the weights from c; weights normalised to sum 1 or raw."""
    a = np.abs(w)
    d = (a * np.hypot(GX - c[0], GY - c[1])).sum()
    return d / a.sum() if norm else d


def overlap(we, ws):
    """Eq. 12."""
    return float(np.abs(we * ws).sum() / (np.linalg.norm(we) * np.linalg.norm(ws)))


def ddiff(a, b):
    """Difference of two directions in radians, folded to 0 to 180 degrees."""
    return abs((np.degrees(a - b) + 180) % 360 - 180)


# ------------------------------------------------------------------ static responses
@nb.njit(fastmath=True, cache=False)
def _static(px, py, w, cs, b, tp, top, cx, cy, half, vt, vn, ge, rot):
    """Weighted subunit sum for stimuli of constant flow. Stimulus i: translation vt[i], gradient ge[i]
    (2 x 2, row major) about (cx, cy), shown within `half` of it. rot turns the direction tuning."""
    n = len(vt)
    out = np.zeros(n)
    for j in range(len(w)):
        if w[j] == 0:
            continue
        x, y = px[j] - cx, py[j] - cy
        if x * x + y * y > half * half:
            continue
        for i in range(n):
            vx = vt[i, 0] + ge[i, 0] * x + ge[i, 1] * y
            vy = vt[i, 1] + ge[i, 2] * x + ge[i, 3] * y
            s = np.sqrt(vx * vx + vy * vy)
            u = np.log1p(s) / top * NSP
            if u >= NSP:
                v = cs[NSP]
            else:
                k = int(u)
                v = cs[k] * (1 - (u - k)) + cs[k + 1] * (u - k)
            if b != 0:
                v *= np.exp(b * (np.cos(np.arctan2(vy, vx) - tp - rot) - 1))
            out[i] += v * w[j]
    return out


def respond(m, top, vt, ge, pos=None, stim=(0.0, 0.0), half=1e3, rot=0.0, gain="sum"):
    """Generating signal of model m for constant stimuli: gain 'sum' holds the stimulus for the whole
    kernel, 'peak' reads one bin of it at the kernel's peak."""
    px, py = (GX, GY) if pos is None else pos
    g = np.full(len(vt), m["b0"])
    for c in m["comps"]:
        a = c.k.sum() if gain == "sum" else c.k.max()
        g += a * _static(px, py, c.w, np.r_[0.0, c.c].astype(float), c.b, c.tp, top, stim[0], stim[1], half, vt, vt, ge, rot)
    return g


def gradients(e, r, s1, s2):
    """Velocity gradient of expansion, rotation and the two shears, as in GetVelField.m."""
    return np.stack([e + s1, -r + s2, r + s2, e - s1], 1)


def corr(a, b):
    a, b = a - a.mean(), b - b.mean()
    n = np.linalg.norm(a) * np.linalg.norm(b)
    return float(a @ b / n) if n > 1e-12 else np.nan


FRACS = np.round(np.arange(0, 1.01, 0.1), 1)


def flow_simulation(models, top, sd, diam, rng, mix="power", gain="sum", extent="grid", n=200):
    """Figure 7B and 7C. At each nontranslational fraction, n random stimuli centred on the receptive field
    (the centre of excitation of the MO model). Amplitudes are those of the unit's recorded stimulus (sd
    of its six components); the two parts are scaled to the same mean squared speed over the unit's
    aperture, so that the fraction is one of power, or, with mix='amplitude', of amplitude."""
    c = centre(models["E"]["comps"][0].w)
    pt = sd[0]**2 + sd[1]**2
    pn = (sd[2:]**2).sum() * (diam / 2)**2 / 2
    half = 1e3 if extent == "grid" else diam / 2
    rate = {k: np.zeros((len(FRACS), n)) for k in KEYS}
    trans = np.zeros((len(FRACS), n, 2))
    for i, f in enumerate(FRACS):
        z = rng.standard_normal((n, 6)) * sd
        a, b = (np.sqrt(1 - f), np.sqrt(f)) if mix == "power" else (1 - f, f)
        tot = np.sqrt(pt + pn)
        vt = z[:, :2] * a * tot / np.sqrt(pt)
        zn = z[:, 2:] * b * tot / np.sqrt(pn)
        trans[i] = vt
        for k in KEYS:
            rate[k][i] = respond(models[k], top, vt, gradients(*zn.T), stim=c, half=half, gain=gain)
    out = {}
    for o, F in (("rate", softplus), ("signal", lambda x: x)):
        for k in ("ESN", "ES", "EN"):
            out[o, k] = np.array([corr(F(rate[k][i]), F(rate["E"][i])) for i in range(len(FRACS))])
        for k in KEYS:
            t = np.full((3, len(FRACS)), np.nan)
            tp = models["E"]["comps"][0].tp
            for i in range(len(FRACS) - 1):
                r = F(rate[k][i])
                x, y = corr(r, trans[i, :, 0]), corr(r, trans[i, :, 1])
                rxy = corr(trans[i, :, 0], trans[i, :, 1])
                t[0, i] = corr(r, trans[i] @ np.array([np.cos(tp), np.sin(tp)]))
                t[1, i] = np.sqrt(max((x * x + y * y - 2 * x * y * rxy) / (1 - rxy**2), 0))
                t[2, i] = (x + y) / 2
            out[o, "trans", k] = t
    return out


# ------------------------------------------------------------------ decoding
def motions(rng, n=200):
    """3D velocities: directions uniform on the sphere, speed uniform in 0.87 to 2.62 m/s (paper)."""
    v = rng.standard_normal((n, 3))
    return v / np.linalg.norm(v, axis=1, keepdims=True) * rng.uniform(0.87, 2.62, (n, 1))


def set_rate(g, target=20.0):
    """Shift the threshold of each row of g so that its mean rate over stimuli is `target` Hz."""
    lo, hi = np.full(len(g), -60.0) - g.max(1), 60.0 - g.min(1)
    for _ in range(60):
        mid = (lo + hi) / 2
        up = 40 * softplus(g + mid[:, None]).mean(1) > target
        hi, lo = np.where(up, mid, hi), np.where(up, lo, mid)
    return (lo + hi) / 2


def clones(models, top, vel, offset=0.0, gain="sum", keys=("E", "ES", "ESN"), flip=False):
    """Generating signals of the 100 copies of a unit (5 x 5 positions 5 degrees apart, 4 rotations) for an
    object covering a 20-degree disc at 5 m, displaced by `offset` degrees along x. Its image moves at
    (vx, vy)/5 rad/s, and motion in depth scales it by -vz/5 per s about its centre. flip: the grid is read with
    its vertical axis reversed, as GetVelField.m does after building the field, where an expansion of the image is
    the first shear of the flow components."""
    Z = 5.0
    vt = np.degrees(vel[:, :2] / Z)
    e = -vel[:, 2] / Z
    ge = gradients(0 * e, 0 * e, e, 0 * e) if flip else gradients(e, 0 * e, 0 * e, 0 * e)
    c = centre(models["E"]["comps"][0].w)
    out = {k: [] for k in keys}
    for q in range(4):
        r = q * np.pi / 2
        X = np.cos(r) * (GX - c[0]) - np.sin(r) * (GY - c[1])
        Y = np.sin(r) * (GX - c[0]) + np.cos(r) * (GY - c[1])
        for sx in range(-10, 11, 5):
            for sy in range(-10, 11, 5):
                for k in keys:
                    out[k].append(respond(models[k], top, vt, ge, (X + sx, Y + sy), (offset, 0.0), 10.0, r, gain))
    return {k: np.array(v) for k, v in out.items()}


def lstsq_fit(X, V):
    A = np.c_[X, np.ones(len(X))]
    return np.linalg.lstsq(A, V, rcond=1e-10)[0]


def rmse(X, W, V):
    """Root mean squared error over the range of each velocity component, percent."""
    e = np.c_[X, np.ones(len(X))] @ W - V
    return 100 * np.sqrt((e**2).mean(0)) / np.ptp(V, axis=0)


# ------------------------------------------------------------------ decoding, population level
def population_clones(P, vel, offset=0.0, gain="sum", keys=("E", "ES", "ESN"), flip=False):
    """Generating signals of all copies of the units with both components: {model: units x 100 x motions}."""
    C = [clones(P.R[i]["models"], P.R[i]["top"], vel, offset, gain, keys, flip) for i in np.flatnonzero(P.both)]
    return {k: np.stack([c[k] for c in C]) for k in keys}


@nb.njit(cache=False)
def _poisson(u, lam):
    """Poisson counts by inversion: the smallest n whose cumulative probability reaches u."""
    out = np.empty(u.shape)
    for i in range(u.shape[0]):
        for j in range(u.shape[1]):
            m, n = lam[i, j], 0
            p = c = np.exp(-m)
            while c < u[i, j] and n < m + 12 * np.sqrt(m) + 40:
                n += 1
                p *= m / n
                c += p
            out[i, j] = n
    return out


def poisson_counts(rng, lam):
    """Poisson counts from one uniform number per value. A generator's own Poisson method uses a number of draws that depends
    on the rates, so rates that differ in the last digits between machines change every later draw. Here they change a count only
    where the uniform number lies next to a step. Above 600 the count is a rounded normal value of the same mean and variance."""
    u = rng.random(lam.shape)
    big = lam > 600
    n = _poisson(u, np.where(big, 1.0, lam))
    if big.any():
        n[big] = np.maximum(np.round(lam[big] + np.sqrt(lam[big]) * ndtri(u[big])), 0)
    return n


def decode(G, V, rng, reading="heldout", units=None, draws=20, ncell=200, share=True, G2=None, V2=None, nrep=10, win=1.0, noise=None):
    """Error of the linear decoder (percent of range), draws x models x 3. G: signals for the training
    motions V. Readings of the claims file: 'heldout' tests on other motions (G2, V2); 'noise' fits and
    tests on the training motions with Poisson counts in `win` s, nrep per motion (or, with G2, tests on other
    motions with noise); 'train' is the training
    error without noise. With G2 the thresholds are those set on the training motions. `noise` is the generator of
    the counts; without it they come from `rng` by its own Poisson method, so that the cells drawn depend on the rates."""
    count = rng.poisson if noise is None else lambda x: poisson_counts(noise, x)
    out = np.zeros((draws, len(G), 3))
    S = {}
    for k, g in G.items():
        g = g if units is None else g[units]
        g = g.reshape(-1, g.shape[-1])
        b = set_rate(g)[:, None]
        S[k] = (40 * softplus(g + b), None if G2 is None else
                40 * softplus((G2[k] if units is None else G2[k][units]).reshape(-1, G2[k].shape[-1]) + b))
    N = len(next(iter(S.values()))[0])
    for d in range(draws):
        pick = rng.choice(N, ncell, replace=N < ncell)
        for q, k in enumerate(G):
            if not share and q:
                pick = rng.choice(N, ncell, replace=N < ncell)
            X, X2 = S[k][0][pick].T, None if S[k][1] is None else S[k][1][pick].T
            if reading == "noise":
                Xn, Vn = count(win * np.tile(X, (nrep, 1))).astype(float), np.tile(V, (nrep, 1))
                W = lstsq_fit(Xn, Vn)
                out[d, q] = rmse(Xn, W, Vn) if X2 is None else rmse(count(win * np.tile(X2, (nrep, 1))), W, np.tile(V2, (nrep, 1)))
            else:
                W = lstsq_fit(X, V)
                out[d, q] = rmse(X, W, V) if X2 is None else rmse(X2, W, V2)
    return out


# ------------------------------------------------------------------ population measures
class Pop:
    """The fits of all units on one split: selection of the best model and the measures of the claims."""
    def __init__(self, R, keep=None):
        self.R = R = [r for r in R if keep is None or r["cell"] in keep]
        self.cells = np.array([r["cell"] for r in R])
        self.L = np.array([[r["llx"][k] for k in KEYS] for r in R])
        self.free = np.array([r["llx"].get("free", np.nan) for r in R])
        self.null = (self.L <= 0).all(1)  # the null model beats all four stimulus-dependent models
        self.best = self.L.argmax(1)
        self.ok = ~self.null
        self.both = self.ok & (self.best == 3)
        self.ds = self.ok & np.isin(self.best, (1, 3))

    def fractions(self):
        b = self.best[self.ok]
        return np.array([(b > 0).mean(), (b == 3).mean(), (b == 1).mean(), (b == 2).mean()])

    def gain(self, zero="mo", ref="E"):
        """Improvement of LLx of ES, EN and ESN over the reference, %: divided by the reference (O1 a) or
        by the model with both components (O1 b)."""
        r = self.L[:, 0] if ref == "E" else self.free
        return 100 * (self.L[:, 1:] - r[:, None]) / (r if zero == "mo" else self.L[:, 3])[:, None]

    def comps(self, i, best=False):
        k = KEYS[self.best[i]] if best else "ESN"
        return self.R[i]["models"][k]["comps"]

    def spatial(self, norm=True, scale=True):
        """D_ES (Eq. 10) and dispersion (Eq. 11) of DS-Sup and NS-Sup, units with both: n x 4. The scale is
        the spread of the excitatory weights."""
        o = []
        for i in np.flatnonzero(self.both):
            e, s, n = self.comps(i)
            if not (s.w.any() and n.w.any()):
                o.append([np.nan] * 4)
                continue
            c = centre(e.w)
            z = distance(e.w, c) if scale else 1.0
            o.append([distance(s.w, c, norm) / z, distance(n.w, c, norm) / z,
                      distance(s.w, centre(s.w), norm) / z, distance(n.w, centre(n.w), norm) / z])
        return np.array(o)

    def latencies(self, lobe="largest", last=None):
        """Latency of E, DS-Sup and NS-Sup, units with both; `last` cuts the kernel after that lag."""
        return np.array([[latency(c.k[:last], lobe) for c in self.comps(i)] for i in np.flatnonzero(self.both)])

    def signs(self):
        return np.array([[main_sign(c) for c in self.comps(i)] for i in np.flatnonzero(self.both)])

    def groups(self):
        """Units with DS-Sup in the best model: index, direction difference, overlap, has NS-Sup, distances of
        DS-Sup and NS-Sup, and the smaller tuning parameter b of excitation and DS-Sup (near 0, theta_p says little)."""
        o = []
        for i in np.flatnonzero(self.ds):
            c = self.comps(i, True)
            e = centre(c[0].w)
            o.append([i, ddiff(c[0].tp, c[1].tp), overlap(c[0].w, c[1].w), self.best[i] == 3, distance(c[1].w, e),
                      distance(c[2].w, e) if self.best[i] == 3 else np.nan, min(c[0].b, c[1].b)])
        return np.array(o, float)
