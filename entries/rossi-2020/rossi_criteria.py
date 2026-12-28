"""The paper's values and the claims' criteria for rossi-2020, as code.

EXPECTED holds (value, tolerance) of each claim in claims/rossi-2020.yaml, in its order; ES_PAPER the
effect sizes of the paper's Tables 1 and 2, drawn beside the measured ones. No result is taken from
either. Each function below applies one claim's criterion to the tables of one combination of readings
and returns the measured values, the conditions the criterion names, and the outcome it gives.
"""

from concurrent.futures import ThreadPoolExecutor
from itertools import product

import numpy as np
import pandas as pd
from scipy.stats import pearsonr, spearmanr

import hrv_missing as h
from hrv_missing import LENGTHS

PCT = (0, 5, 10, 15, 30, 50, 70)
R, P, N = "reproduced", "partially_reproduced", "not_reproduced"

EXPECTED = {
    "data-5min-windows": [
        (6130, 613.0),
    ],
    "preproc-artifact-fraction": [
        (2.18, 0.218), (1.29, 0.129),
    ],
    "table1-sdnn-descriptive": [
        (72.7, 7.27), (30.23, 3.023), (69.32, 6.932), (35.83, 3.583), (65.96, 6.596),
        (31.99, 3.199), (63.57, 6.357), (31.39, 3.139), (58.95, 5.895), (30.35, 3.035),
        (51.41, 5.141), (28.62, 2.862), (67.64, 6.764), (64.54, 6.454), (61.94, 6.194),
        (56.61, 5.661), (48.11, 4.811),
    ],
    "table1-sdnn-agreement-no-missing": [
        (0.79, 0.079), (23.17, 2.317), (-6.92, 0.692), (0.2, 0.02), (0.76, 0.076),
        (22.88, 2.288), (-7.64, 0.764), (0.26, 0.026), (0.71, 0.071), (25.15, 2.515),
        (-9.51, 0.951), (0.34, 0.034), (0.63, 0.063), (29.03, 2.903), (-13.5, 1.35),
        (0.45, 0.045), (0.53, 0.053), (34.18, 3.418), (-19.97, 1.997), (0.67, 0.067),
    ],
    "table1-sdnn-agreement-70-missing": [
        (0.74, 0.074), (26.02, 2.602), (-8.27, 0.827), (0.23, 0.023), (0.73, 0.073),
        (24.65, 2.465), (-8.76, 0.876), (0.29, 0.029), (0.69, 0.069), (26.84, 2.684),
        (-10.7, 1.07), (0.38, 0.038), (0.6, 0.06), (30.98, 3.098), (-15.28, 1.528),
        (0.52, 0.052), (0.48, 0.048), (36.85, 3.685), (-22.63, 2.263), (0.77, 0.077),
    ],
    "table2-rmssd-descriptive": [
        (42.49, 4.249), (20.75, 2.075), (42.34, 4.234), (22.12, 2.212), (42.15, 4.215),
        (22.36, 2.236), (41.83, 4.183), (22.7, 2.27), (41.26, 4.126), (23.47, 2.347),
        (38.73, 3.873), (24.13, 2.413), (39.04, 3.904), (39.0, 3.9), (38.38, 3.838),
        (36.73, 3.673), (32.63, 3.263),
    ],
    "table2-rmssd-agreement-no-missing": [
        (0.93, 0.093), (7.87, 0.787), (-0.56, 0.056), (0.03, 0.01), (0.92, 0.092),
        (8.82, 0.882), (-0.57, 0.057), (0.04, 0.01), (0.9, 0.09), (9.85, 0.985),
        (-0.82, 0.082), (0.04, 0.01), (0.86, 0.086), (12.02, 1.202), (-1.22, 0.122),
        (0.06, 0.01), (0.79, 0.079), (15.13, 1.513), (-2.34, 0.234), (0.11, 0.011),
    ],
    "table2-rmssd-agreement-70-missing": [
        (0.72, 0.072), (18.34, 1.834), (-3.69, 0.369), (0.16, 0.016), (0.71, 0.071),
        (19.21, 1.921), (-3.48, 0.348), (0.16, 0.016), (0.68, 0.068), (20.63, 2.063),
        (-4.0, 0.4), (0.17, 0.017), (0.62, 0.062), (24.01, 2.401), (-5.37, 0.537),
        (0.22, 0.022), (0.53, 0.053), (27.14, 2.714), (-7.8, 0.78), (0.31, 0.031),
    ],
    "sdnn-2min-small-es": [
        (0.38, 0.038), (0.69, 0.069), (10.7, 1.07), (26.84, 2.684),
    ],
    "sdnn-1min-larger-es": [
        (0.45, 0.045),
    ],
    "sdnn-no-systematic-error": [
        (0.1, 0.01),
    ],
    "rmssd-30s-trivial-es": [
        (0.19, 0.019), (4.83, 0.483), (21.41, 2.141),
    ],
    "rmssd-no-systematic-error": [
        (0.16, 0.016), (0.39, 0.039),
    ],
    "rmssd-70-short-small-es": [
        (0.22, 0.022), (0.31, 0.031), (0.62, 0.062), (5.37, 0.537), (24.01, 2.401),
    ],
    "es-change-rmssd-vs-sdnn": [
        (0.12, 0.012), (0.04, 0.01), (0.04, 0.01), (0.03, 0.01),
    ],
    "rmssd-es-increase-50-70": [
        (0.05, 0.01), (0.02, 0.01), (0.15, 0.015), (0.03, 0.01),
    ],
    "table3-spearman-5min": [
        (0.62, 0.062), (0.51, 0.051), (0.45, 0.045), (-0.04, 0.05), (0.73, 0.073),
        (0.19, 0.019), (0.43, 0.043), (0.8, 0.08), (-0.47, 0.047), (0.45, 0.045),
    ],
    "table4-5min-spectrum": [
        (1891.44, 189.144), (1208.11, 120.811), (689.49, 68.949), (3.31, 0.331), (3907.5, 390.75),
        (49.92, 4.992), (31.88, 3.188), (18.2, 1.82),
    ],
    "table4-missing-shifts-bands": [
        (3.31, 0.331), (0.69, 0.069), (0.72, 0.072),
    ],
}

ES_PAPER = {   # rows 4, 3, 2, 1 min, 30 s; columns 0, 5, 10, 15, 30, 50, 70%
    "SDNN": [(.20, .20, .20, .21, .21, .21, .23), (.26, .26, .26, .26, .26, .27, .29),
             (.34, .34, .35, .35, .35, .37, .38), (.45, .45, .45, .45, .45, .47, .52),
             (.67, .67, .69, .69, .70, .71, .77)],
    "rMSSD": [(.03, .03, .03, .04, .05, .07, .16), (.04, .04, .04, .04, .05, .08, .16),
              (.04, .05, .05, .06, .07, .11, .17), (.06, .07, .07, .09, .09, .13, .22),
              (.11, .13, .13, .13, .15, .19, .31)],
}
SHORT70 = [(60, 70), (30, 70)]


def within(claim, measured):
    return np.array([abs(m - v) <= tol + 1e-9 for m, (v, tol) in zip(measured, EXPECTED[claim], strict=True)])


def grid(T, col):
    """Table column as lengths (240 to 30 s) by levels (0 to 70%)."""
    return T[col]


def decide(claim, measured, order):
    """Reproduced: every value within tolerance and `order` (the conditions beyond the values) holds.
    Partially reproduced: `order` holds and a value is out of tolerance."""
    ok = within(claim, measured) if claim in EXPECTED else np.array([True])
    return {"measured": [float(m) for m in measured], "ok": int(ok.sum()), "of": len(ok), "order": bool(order),
            "outcome": R if ok.all() and order else P if order else N}


def descriptive(claim, five, T):
    """five: (mean, SD) of the 5 min window."""
    m, s = grid(T, "mean"), grid(T, "sd")
    measured = [*five] + [x for k in range(5) for x in (m[k, 0], s[k, 0])] + list(m[:, 6])
    seq = np.r_[five[0], m[:, 0]] if "sdnn" in claim else m[:, 0]
    return decide(claim, measured, (np.diff(seq) < 0).all() and (m[:, 6] < m[:, 0]).all())


def _four(T, v, es):
    return [x for k in range(5) for x in (grid(T, "r")[k, v], grid(T, "rmse")[k, v], grid(T, "bias")[k, v], grid(T, es)[k, v])]


def no_missing(claim, T, es):
    r, rm, b, e = (grid(T, c)[:, 0] for c in ("r", "rmse", "bias", es))
    if "rmssd" in claim:
        order = (e < 0.2).all()
    else:
        order = (np.diff(r) < 0).all() and (np.diff(abs(b)) > 0).all() and (np.diff(e) > 0).all() and rm[4] > rm[0]
    return decide(claim, _four(T, 0, es), order)


def missing70(claim, T, es):
    r, rm, e = (grid(T, c) for c in ("r", "rmse", es))
    return decide(claim, _four(T, 6, es), (r[:, 6] < r[:, 0]).all() and (rm[:, 6] > rm[:, 0]).all() and (e[:, 6] > e[:, 0]).all())


def sdnn_2min(claim, T, es):
    e = grid(T, es)[:3]
    return decide(claim, [e.max(), grid(T, "r")[:3].min(), abs(grid(T, "bias")[:3]).max(), grid(T, "rmse")[:3].max()], (e <= 0.5).all())


def sdnn_1min(claim, T, es):
    e = grid(T, es)[3:]
    full, half = (e >= 0.405).all() and (e[1] > 0.5).all(), (e[1] >= 0.405).all() and (e[1] > 0.5).all()
    ok = within(claim, [e.min()])
    # the criterion asks for ES at least 0.405, not for the smallest ES to be inside 0.45 +- 0.045
    return {"measured": [float(e.min())], "ok": int(ok.sum()), "of": 1, "order": bool(full), "outcome": R if full else P if half else N}


def rmssd_rows(T, col):
    keep = np.array([[(L, p) not in SHORT70 for p in PCT] for L in LENGTHS])
    return T[col][keep]


def rmssd_trivial(claim, T, es):
    e = grid(T, es)
    out = decide(claim, [rmssd_rows(T, es).max(), abs(rmssd_rows(T, "bias")).max(), rmssd_rows(T, "rmse").max()],
                 (rmssd_rows(T, es) < 0.2).all())
    out["outcome"] = R if out["outcome"] == R else P if (e[:, :6] < 0.2).all() else N
    return out


def rmssd_short(claim, T, es):
    e = grid(T, es)
    others = (rmssd_rows(T, es) < 0.2).all()
    pattern = others and e[3, 6] > 0.2 and e[4, 6] > 0.2
    m = [e[3, 6], e[4, 6], grid(T, "r")[3:, 6].max(), abs(grid(T, "bias")[3:, 6]).min(), grid(T, "rmse")[3:, 6].min()]
    out = decide(claim, m, pattern)
    if not pattern and others and e[4, 6] > 0.2:
        out["outcome"] = P
    return out


def bias_grows(claim, TS, TR, es):
    b, e, q = abs(grid(TS, "bias")), grid(TS, es), grid(TR, es)
    per = [(np.diff(b[:, v]) > 0).all() and (np.diff(e[:, v]) > 0).all() and (e[:, v] > q[:, v]).all() for v in range(7)]
    triv = (q[:, 0] < 0.2).all()
    full = all(per) and triv
    return {"measured": [], "ok": int(sum(per)), "of": 7, "order": bool(full), "outcome": R if full else P if per[0] and triv else N}


def length_over_missing(claim, TS, es):
    e = grid(TS, es)
    a, b = (e[4] - e[0]).min(), (e[:, 6] - e[:, 0]).max()
    return {"measured": [float(a), float(b)], "ok": int(a > b), "of": 1, "order": bool(a > b), "outcome": R if a > b else N}


def missing_small(claim, TS, TR, es):
    ok = []
    for T in (TS, TR):
        b, r = abs(grid(T, "bias")), grid(T, "rmse")
        for k in range(5):
            ok.append(b[k, 6] > b[k, 0] and r[k, 6] > r[k, 0] and spearmanr(PCT, b[k]).statistic > 0)
    e = grid(TS, es)
    rise = (e[:, 6] - e[:, 0]).max()
    return {"measured": [float(rise)], "ok": int(sum(ok)), "of": 10, "order": all(ok),
            "outcome": (R if rise < 0.2 else P) if all(ok) else N}


def es_change(claim, TS, TR, es, how):
    def f(T):
        e = grid(T, es)
        d = e[:, 1:] - e[:, :1]
        x = {"a": d[:, 5], "b": d.mean(1), "c": d.ravel()}[how]
        return x.mean(), x.std(ddof=1)
    r, s = f(TR), f(TS)
    return decide(claim, [*r, *s], r[0] > s[0])


def es_increase(claim, TR, es, how):
    e = grid(TR, es)
    d = e[:, 1:] - e[:, :1]
    x = d[:, 4] if how == "a" else d[:, :5].mean(1)
    return decide(claim, [x.mean(), x.std(ddof=1), d[:, 5].mean(), d[:, 5].std(ddof=1)], (d[:, 5] > d[:, 4]).all())


def systematic(gold, sim, user, rows, per_participant):
    """r and p of the correlation between Bland-Altman means and differences, for each (k, v)."""
    out = {}
    for k, v in rows:
        x = sim[:, k + 1, v]
        ok = ~np.isnan(gold) & ~np.isnan(x)
        m, d, u = (gold[ok] + x[ok]) / 2, x[ok] - gold[ok], user[ok]
        if per_participant:
            m, d = (np.array([q[u == i].mean() for i in np.unique(u)]) for q in (m, d))
        t = pearsonr(m, d)
        out[(LENGTHS[k], PCT[v])] = (float(t.statistic), float(t.pvalue))
    return out


# ---------------------------------------------------------------- spectrum: x[window, length, level, band]
def spearman5(claim, sdnn, rmssd, x):
    """x[window, band] of the 5 min windows."""
    cols = [x[:, 0], x[:, 1], x[:, 2], x[:, 1] / x[:, 2], x[:, 3]]
    rho = [spearmanr(y, c, nan_policy="omit").statistic for y in (sdnn, rmssd) for c in cols]
    s, r = rho[:5], rho[5:]
    return decide(claim, rho, s[4] > s[0] > max(s[1], s[2]) and np.argmax(r) == 2)


def spectrum5(claim, x, units=True):
    """Shares and LF/HF decide; without a match of the absolute powers the claim is partial. A spectrum
    without units (reading c) cannot match the powers, so it gives partially reproduced at most."""
    m = np.nanmean(x, axis=0)
    share = 100 * m[:3] / m[:3].sum()
    meas = [m[0], m[1], m[2], np.nanmean(x[:, 1] / x[:, 2]), m[3], *share]
    ok = within(claim, meas)
    shape = ok[3] and ok[5:].all()
    power = units and ok[[0, 1, 2, 4]].all()
    return {"measured": [float(v) for v in meas], "ok": int(ok.sum()), "of": 8, "order": bool(shape),
            "outcome": (R if power else P) if shape else N}


def band_es(x, agreement, which="es"):
    """ES (reading a; which="es_b" for reading b) and means: arrays [length, level, column]; columns VLF, LF, HF, total, LF/HF."""
    y = np.concatenate([x, (x[..., 1] / x[..., 2])[..., None]], axis=-1)
    es = np.full((5, 7, 5), np.nan)
    for k in range(5):
        for v in range(7):
            for j in range(5):
                if j == 0 and k == 4:
                    continue                                   # Table 4 has no VLF at 30 s
                es[k, v, j] = agreement(y[:, 0, 0, j], y[:, k + 1, v, j])[which]
    return es, np.nanmean(y, axis=0)


def lose_vlf(claim, es, mean):
    lfhf = es[:, :, 1:3].copy()
    lfhf[4, 6] = 0
    one = (lfhf <= 0.5).all()
    two = (np.diff(mean[:5, 0, 0]) < 0).all() and (es[:, 0, 1:3] < 0.2).all()
    return {"measured": [], "ok": int(one) + int(two), "of": 2, "order": bool(one and two), "outcome": R if one and two else P if one or two else N}


def total_vlf(claim, es, mean):
    """Marks of Table 4: 2 trivial, 1 small, 0 unmarked. Rows 4, 3, 2, 1 min, 30 s."""
    tot = np.array([[2] * 7, [2] + [1] * 6, [1] * 7, [1] * 6 + [0], [0] * 7])
    vlf = np.array([[2, 2, 2, 2, 1, 1, 0], [1, 1, 1, 1, 1, 0, 0], [1, 1, 1, 1, 0, 0, 0], [0] * 7])
    cls = lambda e: np.where(e < 0.2, 2, np.where(e <= 0.5, 1, 0))
    trivial = cls(es[:, :, 3]) == 2
    want = np.zeros((5, 7), bool)
    want[0], want[1, 0] = True, True
    a = (es[:3, :, 3] <= 0.5).all() and (es[0, :, 0] <= 0.5).all()
    b = (cls(es[:, :, 3]) == tot).all() and (cls(es[:4, :, 0]) == vlf).all()
    rows = (trivial == want).all()
    return {"measured": [], "ok": int((trivial == want).sum()), "of": 35, "order": bool(a),
            "outcome": R if rows and (a or b) else P if a else N}


def shifts(claim, es, mean):
    checks = {}
    for j, sign, name in ((0, -1, "VLF"), (1, -1, "LF"), (2, 1, "HF"), (4, -1, "LF/HF")):
        for k in range(4 if j == 0 else 5):
            m = mean[k + 1, :, j]
            checks[(name, LENGTHS[k])] = bool(sign * (m[6] - m[0]) > 0 and sign * spearmanr(PCT, m).statistic > 0)
    near = es[:, :, 4] <= 0.5
    want = np.zeros((5, 7), bool)
    want[0, 0] = True
    out = decide(claim, [mean[1, 0, 4], mean[1, 6, 4], mean[5, 6, 4]], all(checks.values()))
    if out["outcome"] == R and not (near == want).all():
        out["outcome"] = P
    out["checks"], out["ratio_cells"] = checks, int(near.sum())
    return out


# ---------------------------------------------------------------- running a claim over the readings
MAIN = ("malik", "time", "clock", "random", "adjacent", "a")
# The main spectrum is (a). Table 4's powers are in the hundreds and thousands, which the standard
# normalization (c) cannot give, so (a) or (b); the notebook shows that these two agree.
MAIN_SPECTRUM = "a"
DETECT, RECON, WINDOW = ("malik", "kamath", "karlsson"), ("time", "time_raw"), ("clock", "first", "cumulative")
COLUMNS = ["detection", "reconstruction", "windows", "placement", "rMSSD", "ES"]


def evaluate(claim, bases, fn, k=0, variants=True, rm=("adjacent", "bridge"), es=("a", "b")):
    """fn(claim, TS, TR, es column) under every combination of readings, with seed k of the claim.
    `reading` is False for the claims file's variants (durations interpolated; ultra-short window at the
    start of the 5 min window), which are shown and decide nothing."""
    def one(key):
        m, q, w, place = key
        sim = h.run(bases[m, q, w], h.seed(claim, k), place == "random")
        five = {"SDNN": sim[:, 0, 0, 0], "adjacent": sim[:, 0, 0, 1], "bridge": sim[:, 0, 0, 2]}
        TS = h.table(sim, 0) | {"five": (np.nanmean(five["SDNN"]), np.nanstd(five["SDNN"], ddof=1))}
        rows = []
        for r in rm:
            TR = h.table(sim, 1 if r == "adjacent" else 2) | {"five": (np.nanmean(five[r]), np.nanstd(five[r], ddof=1))}
            for e in es:
                res = fn(claim, TS, TR, "es" if e == "a" else "es_b")
                bias = {f"{name} bias 30 s, {pc}%": T["bias"][4, v] for name, T in (("SDNN", TS), ("rMSSD", TR)) for v, pc in ((0, 0), (6, 70))}
                rows.append(dict(zip(COLUMNS, (*key, r, e))) | {"reading": q != "duration" and place == "random"} | res | bias)
        return rows
    keys = [(m, q, w, "random") for m, q, w in product(DETECT, RECON, WINDOW)]
    if variants:
        keys += [(m, "duration", w, "random") for m, w in product(DETECT, WINDOW)]
        keys += [(m, q, w, "start") for m, q, w in product(DETECT, RECON + ("duration",), WINDOW)]
    with ThreadPoolExecutor(4) as pool:
        return pd.DataFrame([x for rows in pool.map(one, keys) for x in rows])


def main_row(res):
    return res[(res[COLUMNS] == list(MAIN)).all(axis=1)].iloc[0]


def outcome(res):
    """Reproduced when one combination of readings gives it (the criteria: "the claim holds when its values
    are within tolerance under one combination of readings"). Otherwise the outcome all readings give or,
    when they differ, that of the main reading, adopted as an assumption (docs/protocol.md, Author, 1.6)."""
    use = res[res["reading"]]
    return R if (use["outcome"] == R).any() else main_row(res)["outcome"]


def closest(res):
    """The best row: by outcome first, then by the number of values or conditions that hold."""
    rank = res["outcome"].map({R: 2, P: 1, N: 0}) * 1000 + res["ok"]
    return res.loc[rank.sort_values(ascending=False, kind="stable").index[0]]


def breakdown(res, columns):
    """Outcomes counted by the level of each reading."""
    order = [o for o in (R, P, N) if (res["outcome"] == o).any()]
    parts = {k: pd.crosstab(res[k], res["outcome"]).reindex(columns=order, fill_value=0) for k in columns if res[k].nunique() > 1}
    return pd.concat(parts, names=["choice", "reading"])
