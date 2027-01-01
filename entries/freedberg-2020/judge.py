"""Applies the criteria of claims/freedberg-2020.yaml to the similarity curves made by tep.py.

A combination is (O1 test, O2 baseline, O3 transform, O4 channels, O5 rejection). Every function
takes the kept clusters of one combination as {curve: [(start, end), ...]} in ms after the pulse,
curves 0 to 2 being repeatability (M1, PPC, DLPFC) and 3 to 8 the comparisons of tep.BETWEEN, and
returns (outcome, values). Tolerances are the claims file's.
"""
import itertools
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import tep

RANK = {"reproduced": 2, "partially_reproduced": 1, "not_reproduced": 0}
MAIN = ("t", "same index") + tep.MAIN
COMBOS = [MAIN] + [c for c in itertools.product(tep.TESTS, tep.BASELINES, tep.TRANSFORMS[:2], tep.CHANNELS,
                                              ["rules", "eye"]) if c != MAIN]
OUTSIDE = [c[:4] + ("pulse",) for c in COMBOS if c[4] == "rules"]     # round 1 with the pulse rule only
RULES = [c for c in COMBOS if c[4] == "rules"]                          # without the review by eye
PLAIN = [MAIN[:2] + ("none",) + MAIN[3:]]                             # no Hjorth transform
PULSE_MAIN, PULSE_PLAIN = MAIN[:4] + ("pulse",), PLAIN[0][:4] + ("pulse",)   # the same two, pulse rule only in round 1
SIZES = ["by_p", "by_stat"]      # M5 as written, and the variant that sums the statistic


def _test(a):
    curve, test, base, seed = a
    r = tep.cluster_test(curve, test, base, np.random.default_rng(seed))
    r["base_mean"] = float(curve[:, :1000].mean())
    return r


def all_tests(curves, combos, seed_w, seed_b, workers=4):
    """{combo: [result of each of the 9 curves]}. curves: {variant: participants x 9 x 2000}."""
    jobs = [(curves[c[2:]][:, j].astype(float), c[0], c[1], [seed_w if j < 3 else seed_b, 100 + j])
            for c in combos for j in range(9)]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as p:
        r = list(p.map(_test, jobs, chunksize=9))
    return {c: r[9 * i:9 * i + 9] for i, c in enumerate(combos)}


def kept(results, size):
    return {j: [(c["start"], c["end"]) for c in r["clusters"] if c[size]] for j, r in enumerate(results)}


def mask(cl):
    m = np.zeros(1000, bool)
    for a, b in cl:
        m[a - 15:b - 14] = True
    return m


def near(x, value, tol):
    return x is not None and bool(np.isfinite(x)) and abs(x - value) <= tol + 1e-9


def grade(full, part):
    return "reproduced" if full else "partially_reproduced" if part else "not_reproduced"


def mean_or_none(x):
    return None if any(v is None for v in x) or not len(x) else float(np.mean(x))


# ---- the claims

ACTIVE_UV, SHAM_UV = ((13.9, 1.39), (12.9, 1.29), (23.0, 2.3)), ((10.9, 1.09), (12.5, 1.25), (17.9, 1.79))
MAP_MS = [20, 40, 60, 80, 100, 150, 200, 300, 400, 500]


def amplitudes(group):
    """fig1: peak-to-peak of the group average, 15 to 500 ms, readings (a) and (b), six conditions."""
    w = (tep.EVT >= 15) & (tep.EVT <= 500)
    return {"a": [float(np.ptp(group[c][:, w], 0).max()) for c in tep.CONDS],
            "b": [float(np.ptp(group[c][:, w], 1).max()) for c in tep.CONDS]}


def active_amplitude(v):
    n = sum(near(x, *t) for x, t in zip(v[:3], ACTIVE_UV))
    return grade(n == 3, n > 0)


def sham_amplitude(v):
    lower = all(s < a for a, s in zip(v[:3], v[3:]))
    return grade(lower and all(near(x, *t) for x, t in zip(v[3:], SHAM_UV)), lower)


def map_similarity(group):
    """fig4: mean over the 15 pairs of conditions, (a) correlation, (b) cosine of signs."""
    out = {"a": [], "b": []}
    for ms in MAP_MS:
        m = np.stack([group[c][:, ms - tep.EVT[0]] for c in tep.CONDS])
        sg = np.sign(m)
        i, j = np.triu_indices(6, 1)
        out["a"].append(float(np.corrcoef(m)[i, j].mean()))
        out["b"].append(float(((sg @ sg.T) / m.shape[1])[i, j].mean()))
    return out


def maps(v):
    d = dict(zip(MAP_MS, v))
    first = min(d[100], d[150], d[200]) > max(d[20], d[40], d[60])
    return grade(first and d[80] > (d[20] + d[40] + d[60]) / 3, first)


def peak(mean3):
    """fig5-repeatability-peaks-early: latency of the maximum of each site's group curve."""
    t = [int(tep.RESP[x.argmax()]) for x in mean3]
    n = sum(15 <= x <= 80 for x in t)
    return grade(n == 3, n == 2), t


def drop(mean3, ends):
    """fig5-repeatability-drop: {reading: latencies}. ends: end of significance of each site.

    (a) after a 5 ms moving average (a standard choice), the local maximum before the largest fall
    from a local maximum to the next local minimum, both from 80 to 250 ms; (a2) the same with the
    largest fall between any two points in the window; (b) the steepest fall over 20 ms.
    """
    t = tep.RESP
    out = {"a": [], "a2": [], "b": []}
    for x in mean3:
        y = np.convolve(x, np.ones(5) / 5, "same")
        w = np.flatnonzero((t >= 80) & (t <= 250))
        z = y[w]
        turn = np.flatnonzero(np.diff(np.sign(np.diff(z))) != 0) + 1
        k = np.r_[0, turn, len(z) - 1]
        out["a"].append(int(t[w[k[np.argmin(np.diff(z[k]))]]]))
        top = np.maximum.accumulate(z)
        i = np.argmax(top - z)
        out["a2"].append(int(t[w[np.argmax(z[:i + 1])]]))
        s = [x[i + 10] - x[i - 10] for i in w]
        out["b"].append(int(t[w[np.argmin(s)]]))
    res = {}
    for r, v in out.items():
        part = all(x[:d - 15].mean() > x[d - 15:e - 14].mean() for x, d, e in zip(mean3, v, ends))
        res[r] = (grade(near(np.mean(v), 136, 13.6) and part, part), v, float(np.mean(v)))
    return res

def duration(k, gap=None):
    """fig5-repeatability-duration. gap: end at the last cluster before a gap longer than this."""
    s, e = [], []
    for j in range(3):
        c = k[j]
        s.append(c[0][0] if c else None)
        if c and gap:
            n = 0
            while n + 1 < len(c) and c[n + 1][0] - c[n][1] <= gap:
                n += 1
            c = c[:n + 1]
        e.append(c[-1][1] if c else None)
    m = mean_or_none(e)
    st = all(near(x, 15, 1.5) for x in s)
    en = [near(x, v, t) for x, v, t in zip(e + [m], (381, 318, 339, 346), (38.1, 31.8, 33.9, 26))]
    return grade(st and all(en), st), dict(starts=s, ends=e, mean_end=m)


def common(k, bridge=5):
    """Runs significant in all six comparisons, gaps of up to bridge ms closed."""
    m = np.all([mask(k[j]) for j in range(3, 9)], 0)
    t = tep.RESP[m]
    if not len(t):
        return []
    cut = np.flatnonzero(np.diff(t) > bridge + 1)
    return [(int(t[i]), int(t[j])) for i, j in zip(np.r_[0, cut + 1], np.r_[cut, len(t) - 1])]


def common_epochs(k, bridge=5):
    e = common(k, bridge)
    full = len(e) == 2 and near(e[0][0], 126, 12.6) and near(e[0][1], 152, 15.2) \
        and near(e[1][0], 230, 23) and near(e[1][1], 233, 23.3)
    return grade(full, any(a <= 152 and b >= 126 for a, b in e)), dict(epochs=e)


def rises(k, curves_mean):
    """fig6-rise-onsets: {reading: (mean before epoch 1, mean before epoch 2)}."""
    e = common(k)
    if not e:
        return "not_reproduced", {r: (None, None) for r in "abc"}
    out = {}
    first = lambda c, after, under: next((a for a, b in c if a > after or (under and a <= after <= b)), None)
    for r in "ab":
        out[r] = (mean_or_none([first(k[j], 80, r == "b") for j in range(3, 9)]),
                  mean_or_none([first(k[j], e[0][1], False) for j in range(3, 9)]))
    v = []
    for a, b in e[:2]:
        o = []
        for j in range(3, 9):
            start = next(s for s, t in k[j] if s <= a <= t)
            x = np.convolve(curves_mean[j], np.ones(5) / 5, "same")
            i = np.flatnonzero((x[1:-1] <= x[:-2]) & (x[1:-1] < x[2:])) + 1
            t = tep.RESP[i[(i > 2) & (tep.RESP[i] <= start)]]
            o.append(float(t[-1]) if len(t) else None)
        v.append(mean_or_none(o))
    out["c"] = (v[0], v[1] if len(v) > 1 else None)
    hit = [(near(x, 90, 14), near(y, 196, 13)) for x, y in out.values()]
    return grade(any(all(h) for h in hit), any(any(h) for h in hit)), out


def early(k):
    """fig6-early-similarity-by-comparison: significant ms from 15 to 80 ms in each comparison."""
    n = [int(mask(k[j])[:66].sum()) for j in range(3, 9)]
    absent = n[1] == 0 and n[2] == 0
    others = sum(n[i] > 0 for i in (0, 3, 4, 5))
    return grade(absent and others == 4, absent and others == 3), dict(ms=n)


def overlap(k):
    """fig6-no-common-early-epoch."""
    c = np.sum([mask(k[j])[:66] for j in range(3, 9)], 0)
    a, b = float(c.mean()), float(c[c > 0].mean()) if (c > 0).any() else float("nan")
    none = c.max() < 6
    return grade(none and near(c.max(), 4, 0.4) and (near(a, 2, 0.5) or near(b, 2, 0.5)), none), \
        dict(mean_all=a, mean_active=b, maximum=int(c.max()))


def onsets(k):
    """fig6-first-onset-by-comparison-type."""
    f = [k[j][0][0] if k[j] else None for j in range(3, 9)]
    act, sham = mean_or_none(f[:3]), mean_or_none(f[3:])
    a = near(sham, 30, 3) and near(act, 89, 8.9)
    b = near(act, 30, 3) and near(sham, 89, 8.9)
    order = act is not None and sham is not None and sham < act
    return grade(a or b, order), dict(first=f, active_active=act, active_sham=sham,
                                      reading="a" if a else "b" if b else "")


def decay(k, limit=1015):
    """fig6-similarity-decay; limit is O6. The claims file gives no partial outcome."""
    e = [max([min(b, limit) for a, b in k[j] if a <= limit], default=None) for j in range(3, 9)]
    m = mean_or_none(e)
    return grade(near(m, 263, 18), False), dict(ends=e, mean=m)


def m1_ppc(k):
    c = k[3]
    full = bool(c) and near(c[0][0], 30, 3) and near(c[0][1], 54, 5.4)
    return grade(full, any(a <= 54 and b >= 30 for a, b in c)), dict(first=c[0] if c else None)


def m1_dlpfc(k):
    """fig6-m1-dlpfc-dissimilar-until-112. With no cluster at all there is no start, so not reproduced."""
    c = k[4]
    s = c[0][0] if c else None
    return grade(near(s, 112, 11.2), bool(c) and not mask(c)[:66].any()), dict(start=s, ppc_dlpfc=k[5][0][0] if k[5] else None)


def conclusion(k):
    """early-components-site-specific."""
    m = np.all([mask(k[j]) for j in range(3, 9)], 0)
    return grade(not m[:66].any() and m[66:].any(), False), dict(common_early=int(m[:66].sum()),
                                                                 common_late=int(m[66:].sum()))
