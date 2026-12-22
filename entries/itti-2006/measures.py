"""Statistics of the scores from salience.py, following the criteria of claims/itti-2006.yaml.

A set of scores is {(variant, clip, observer): result of salience.score_clip}. Status codes of the traces
(data set's README): 0 fixation, 1 saccade, 2 and 3 the same during a blink, 4 smooth pursuit, 5 loss of
tracking. The tests are those of the claims file: two-sided sign
test over samples with ties dropped, and one-way ANOVA over samples. Bins of Figure 5: 0.25 wide, centred on
0 to 1.5 (claims file).
"""
import numpy as np
from salience import CATS, sign_test

VARIANTS = ("NS.NF", "NS.F", "S.F")
NAMES = ("salience",) + CATS


def valid(status, blinks=True):
    """Samples counted as valid: not lost tracking; with blinks=False also not blinks."""
    return (status != 5) & (blinks | ((status != 2) & (status != 3)))


def pool(scores, traces, onset=270, columns=None, seed=0, blinks=True, border=True, keep=None):
    """{variant: (human (n, 6), random (n, 6))}, the same valid samples in every variant.

    columns: None for the main maps with random draw number `seed`; otherwise six columns of
    salience.COLS, with the first random draw. border=False leaves out gaze outside the sampling area.
    keep: function of (clip, observer) that selects traces. Undefined scores stay NaN and are
    left out of each statistic.
    """
    from salience import MAIN
    variants = [v for v in VARIANTS if any(k[0] == v for k in scores)]
    keys = sorted({k[1:] for k in scores if keep is None or keep(*k[1:])})
    H, R = {v: [] for v in variants}, {v: [] for v in variants}
    for c, o in keys:
        n = len(scores[variants[0], c, o]["human"])
        t = traces[c, o][onset:onset + n]
        ok = valid(t[:, 3], blinks)
        if not border:
            ok &= (t[:, 0] >= 48) & (t[:, 0] < 592) & (t[:, 1] >= 48) & (t[:, 1] < 432)
        for v in variants:
            s = scores[v, c, o]
            H[v].append(s["human"][ok][:, MAIN if columns is None else columns])
            R[v].append(s["random"][ok][..., seed] if columns is None else s["random_all"][ok][:, columns])
    return {v: (np.concatenate(H[v]), np.concatenate(R[v])) for v in variants}


def anova(*groups):
    """One-way ANOVA over samples. Returns (F, p)."""
    from scipy.stats import f_oneway
    r = f_oneway(*[g[np.isfinite(g)].astype(float) for g in groups])
    return float(r.statistic), float(r.pvalue)


def tail(x):
    """(share of samples in the bins centred on 0 to 0.75, share in the bin centred on 1)."""
    x = x[np.isfinite(x)]
    return float(((x >= -0.125) & (x < 0.875)).mean()), float(((x >= 0.875) & (x < 1.125)).mean())


def summary(p):
    """Every quantity the criteria use, from the output of `pool`."""
    vs, out = list(p), {}
    for v in vs:
        h, r = p[v]
        out[v] = dict(human=100 * np.nanmean(h, 0), random=100 * np.nanmean(r, 0),
                      test=[sign_test(h[:, k], r[:, k]) for k in range(6)], tail=(tail(h[:, 0]), tail(r[:, 0])))
    for a, b in (("NS.F", "NS.NF"), ("S.F", "NS.NF"), ("S.F", "NS.F")):
        if a in p and b in p:
            out[a, b] = [sign_test(p[a][0][:, k], p[b][0][:, k]) for k in range(6)]
    if len(vs) == 3:
        out["anova"] = [[anova(*[p[v][w][:, k] for v in vs]) for k in range(6)] for w in (0, 1)]
    return out


def outcomes(s, human_derived=None):
    """The criteria of the claims applied to `summary`; {claim: outcome}."""
    R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
    out, E = {}, 1e-10
    paper = {"NS.NF": (87.51, 1.25), "NS.F": (81.85, 1.82), "S.F": (77.24, 2.28)}
    feat = {"NS.NF": ((93.38, .66), (93.71, .63), (97.54, .25), (93.80, .62), (93.73, .63)),
            "NS.F": ((93.44, .66), (87.13, 1.29), (97.18, .28), (87.02, 1.30), (92.01, .80)),
            "S.F": ((95.85, .42), (84.41, 1.56), (97.34, .27), (89.82, 1.02), (90.11, .99))}
    rnd = {"NS.NF": 99.97, "NS.F": 100.05, "S.F": 99.94}
    vs = [v for v in VARIANTS if v in s]
    order = {v: [s[v]["human"][k] < s[v]["random"][k] and s[v]["test"][k][1] < E and s[v]["test"][k][0] > .5
                 for k in range(6)] for v in vs}
    # mean and test hold, most samples on the other side: at most partially reproduced (claims file)
    weak = {v: [s[v]["human"][k] < s[v]["random"][k] and s[v]["test"][k][1] < E for k in range(6)] for v in vs}
    ids = {"NS.NF": "table1-nsnf-salience", "NS.F": "table1-nsf-salience", "S.F": "table1-sf-salience"}
    for v in vs:
        near = abs(s[v]["human"][0] - paper[v][0]) <= paper[v][1]
        out[ids[v]] = R if order[v][0] and near else P if weak[v][0] else N
    h = {v: s[v]["human"] for v in vs}
    out["salience-better-than-each-feature"] = R if (h["NS.NF"][0] < h["NS.NF"][1:]).all() else N
    if "NS.F" in vs:
        t, d = s["NS.F", "NS.NF"], h["NS.F"] - h["NS.NF"]
        out["foveation-improves-salience"] = (N if d[0] >= 0 or t[0][1] >= E else R if t[0][0] > .5 else P)
        most = max(abs(d[1]), abs(d[3]), abs(d[5]))
        good = [d[k] < 0 and t[k][1] < E and t[k][0] > .5 and -d[k] > most for k in (2, 4)]
        out["foveation-improves-flicker-orientation"] = R if all(good) else P if any(good) else N
        out["foveation-intensity-unchanged"] = R if t[3][1] >= .1 else N
    if len(vs) == 3:
        ok = {v: abs(s[v]["random"][0] - rnd[v]) <= .1 for v in vs}
        out["table1-random-at-chance"] = R if all(ok.values()) else P if ok["NS.NF"] and ok["NS.F"] else N
        t1, t2 = s["S.F", "NS.NF"][0], s["S.F", "NS.F"][0]
        b1, b2 = h["S.F"][0] < h["NS.NF"][0] and t1[1] < E, h["S.F"][0] < h["NS.F"][0] and t2[1] < E
        full = b1 and b2 and h["NS.F"][0] < h["NS.NF"][0]
        out["shifting-improves-salience"] = (R if full and t1[0] > .5 and t2[0] > .5 else
                                             P if full or (b1 and not b2) else N)
        near = all(abs(h[v][k + 1] - feat[v][k][0]) <= feat[v][k][1] for v in vs for k in range(5))
        alls = {v: all(order[v][1:]) for v in vs}
        out["table1-features-above-chance"] = (R if near and all(alls.values()) else
                                               P if all(all(weak[v][1:]) for v in ("NS.NF", "NS.F")) else N)
        k = sum(h[v][0] < h[v][3] for v in vs)
        out["salience-better-than-intensity"] = R if k == 3 else P if k == 2 else N
        d, t = h["S.F"] - h["NS.F"], s["S.F", "NS.F"]
        fm = d[2] < 0 and d[5] < 0
        side = [(t[q][0] > .5) == (d[q] < 0) and t[q][1] < E for q in range(1, 6)]
        out["shifting-feature-changes"] = (R if fm and min(d[1], d[3], d[4]) > 0 and all(side) else P if fm else N)
        A, B = s["anova"]
        pa = [a[1] < E for a in A]
        out["table2-variant-affects-human-scores"] = R if all(pa) else P if pa[0] else N
        none = all(b[1] >= .05 for b in B[1:])
        out["table2-variant-barely-affects-random"] = (R if none and all(b[0] < a[0] for a, b in zip(A, B)) else N)
        rank = np.argsort([a[0] for a in A[1:]])
        out["intensity-least-affected"] = R if tuple(rank[:2]) == (2, 0) else P if rank[0] == 2 else N
        first = all(s[v]["tail"][0][0] > s[v]["tail"][1][0] and s[v]["tail"][1][1] > s[v]["tail"][0][1] for v in vs)
        g = [s[v]["tail"][0][0] - s[v]["tail"][1][0] for v in vs]
        out["fig5-human-tail-towards-zero"] = R if first and g[0] < g[1] < g[2] else P if first else N
        if human_derived is not None:
            fr = (100 - h["S.F"][0]) / (100 - human_derived)
            between = all(human_derived < h[v][0] < 100 for v in vs)
            out["all-variants-between-humans-and-chance"] = (R if between and abs(fr - .476) <= .048 else
                                                             P if between else N)
    return out


def show(s, title=""):
    """Print the quantities of `summary`."""
    vs = [v for v in VARIANTS if v in s]
    print(title)
    print(f"{'':12s}" + "".join(f"{v + ' human':>13s}{'random':>9s}{'share<':>8s}{'p':>9s}" for v in vs))
    for k, n in enumerate(NAMES):
        print(f"{n:12s}" + "".join(f"{s[v]['human'][k]:13.2f}{s[v]['random'][k]:9.2f}{s[v]['test'][k][0]:8.3f}"
                                   f"{s[v]['test'][k][1]:9.1e}" for v in vs))
    for q in (("NS.F", "NS.NF"), ("S.F", "NS.NF"), ("S.F", "NS.F")):
        if q in s:
            print(f"{q[0]} below {q[1]}: " + "; ".join(f"{n} {t[0]:.3f} (p {t[1]:.1e})" for n, t in zip(NAMES, s[q])))
    if "anova" in s:
        for w, a in zip(("human", "random"), s["anova"]):
            print(f"ANOVA {w}: " + "; ".join(f"{n} F {x[0]:.2f} (p {x[1]:.1e})" for n, x in zip(NAMES, a)))
    print("tails (human, random; share 0 to 0.75, share at 1): "
          + "; ".join(f"{v} {s[v]['tail'][0][0]:.3f}/{s[v]['tail'][1][0]:.3f}, {s[v]['tail'][0][1]:.3f}/"
                      f"{s[v]['tail'][1][1]:.3f}" for v in vs))


def per_trace(scores, traces, variant, onset=270, column=0):
    """{(clip, observer): mean human score, %} of one variant."""
    out = {}
    for (v, c, o), r in sorted(scores.items()):
        if v == variant:
            ok = valid(traces[c, o][onset:onset + len(r["human"]), 3])
            out[c, o] = 100 * float(np.nanmean(r["human"][ok][:, column]))
    return out
