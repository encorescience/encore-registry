"""Checks of the fit for fit_checks.ipynb: the velocity field against the data set's own script, the scale of the
translation, and the recovery of known components. Nothing here decides an outcome."""
import mtflow as F  # before numpy: it limits each worker to one thread

import numpy as np

import mtsim as S


def script_field(flow, ap, diam, flip=True):
    """GetVelField.m of the data set, line for line, on the grid of DemoScript.m (30 x 30 deg at 2 deg): vx, vy, each
    T x 15 (rows, y) x 15 (columns, x). Its last block flips the rows of both maps and leaves vy as it is."""
    ax = np.arange(-7, 8) * 2.0
    xi0, yi0 = np.meshgrid(ax, ax)
    o = [flow[:, k, None, None] for k in range(6)]
    xi, yi = xi0[None] - ap[:, 0, None, None], yi0[None] - ap[:, 1, None, None]
    mask = xi**2 + yi**2 <= (diam / 2)**2
    vx = (o[0] + xi * o[2] - yi * o[3] + xi * o[4] + yi * o[5]) * mask
    vy = (o[1] + yi * o[2] + xi * o[3] - yi * o[4] + xi * o[5]) * mask
    return (vx[:, ::-1], vy[:, ::-1]) if flip else (vx, vy)


SCALES = (0.0, 0.3, 1.0, 3.0, 10.0)


def scale_job(i):
    """Held-out LLx of the excitation-only model with the recorded translation multiplied by each of SCALES."""
    o = F.load_raw(i)
    if i in F.OFFSET_FRAMES:
        o["offset_ms"] = F.OFFSET_FRAMES[i] * o["dt"]
    base, r = o["opticflows"].copy(), []
    for s in SCALES:
        o["opticflows"] = base * np.r_[s, s, 1, 1, 1, 1]
        d = F.prepare(o)
        tr, te, res = F.split(d, F.seed_of(F.FIT_CLAIM))
        f = F.Fitter(d, tr, res=res, maxit=3)
        r.append(F.llx(f, f.excitation(), np.flatnonzero(te), max(f.y[tr].mean(), 1e-6)))
    return i, float(base[:, 0].std()), float(base[:, 2].std()), r


# ---------------------------------------------------------------- known components
SCEN = {"opponent": (180, False), "antagonistic": (15, False), "antagonistic + NS-Sup": (15, True), "orthogonal + NS-Sup": (90, True)}
LAT = (90.0, 105.0, 120.0)  # ms, peak latencies given to E, DS-Sup and NS-Sup


def _kernel(peak, L=F.NLAG):
    t = np.arange(L) * 25.0
    g = lambda p, s: np.exp(-0.5 * ((t - p) / s)**2)
    return (g(peak, 30) - 0.25 * g(peak + 90, 45)).astype(np.float32)


def synthetic(d, scen, rng):
    """A response to a recorded stimulus from known components: excitation in the centre (SD 3 deg), opponent DS-Sup in
    the same place, other DS-Sup 7 deg to one side, NS-Sup on a ring of 8 deg radius. Each suppressive drive has 0.6
    times the SD of the excitatory one, and the mean rate is about 15 spikes/s."""
    dd, ns = SCEN[scen]
    tp = rng.uniform(0, 2 * np.pi)
    f = F.Fitter(d, d["keep"])
    r, a = np.hypot(F.GX, F.GY), rng.uniform(0, 2 * np.pi)
    we = np.exp(-r**2 / 18)
    ws = we if dd == 180 else np.exp(-((F.GX - 7 * np.cos(a))**2 + (F.GY - 7 * np.sin(a))**2) / 18)
    comps = []
    for kind, w, lat in (("E", we, LAT[0]), ("S", ws, LAT[1]), ("N", np.exp(-(r - 8)**2 / 8), LAT[2]))[:3 if ns else 2]:
        c = F.Comp(kind, tp if kind == "E" else (tp + np.radians(dd)) % (2 * np.pi), F.NLAG)
        c.b = 0.0 if kind == "N" else 1.2
        c.k, c.w = _kernel(lat), w
        c.w = c.sign * w * (1.5 if kind == "E" else 0.9) / f.sig(c)[d["keep"]].std()
        comps.append(c)
    g = sum(f.sig(c) for c in comps)
    lo, hi = -40.0, 40.0
    for _ in range(50):
        m = (lo + hi) / 2
        lo, hi = (lo, m) if F.softplus(g + m)[d["keep"]].mean() > 0.375 else (m, hi)
    return dict(d, y=rng.poisson(F.softplus(g + lo)).astype(np.float32)), comps


def recover_job(a):
    """Fit the four models to one synthetic response; what was put in against what comes out."""
    i, scen, seed, kw = a
    d = F.unit_data(i)
    d2, true = synthetic(d, scen, np.random.default_rng([seed, i, list(SCEN).index(scen)]))
    r = F.fit_unit(d2, seed, **kw)
    best = S.KEYS[int(np.argmax([r["llx"][k] for k in S.KEYS]))]
    want = "ESN" if SCEN[scen][1] else "ES"
    c = r["models"][want]["comps"]
    o = dict(stimulus=i, given=scen, best=best, wanted=want, dir_diff=S.ddiff(c[0].tp, c[1].tp), given_diff=float(SCEN[scen][0]), b_E=c[0].b, b_DS=c[1].b,
             w_corr_DS=float(np.corrcoef(c[1].w, true[1].w)[0, 1]), signs="".join("+" if S.main_sign(x) > 0 else "-" for x in c))
    o.update({f"lat_{n}": S.latency(x.k) for n, x in zip(("E", "DS", "NS"), c)})
    return o
