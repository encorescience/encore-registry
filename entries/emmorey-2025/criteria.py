"""The criteria of claims/emmorey-2025.yaml as code, one function per claim that has readings.

Each function takes an analysis under one reading (`ERP` or a d-prime table) and returns the
outcome the criterion gives and the numbers it rests on. Only criteria are here; how the
amplitudes and d-primes are made is in deafread.py.
"""
import functools

import numpy as np
import pandas as pd
from scipy import stats

import deafread as dr

R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
A = .05


class ERP:
    """Averages under one reading, with the ANOVAs the paper runs on them.

    For variants only: `grid`, other names for the 15 sites; `leave_out`, participants; and
    `min_trials`, which leaves out a participant at a word position (critical or final) where any
    of the six conditions has fewer trials."""

    def __init__(self, recs, scores, thr, chans, measure="abs", ref="left", hp=False,
                 final="N400", grid=dr.GRID, leave_out=(), min_trials=0):
        self.amp, self.n = dr.averages(recs, thr, chans, measure, ref, hp)
        self.grid = grid
        stay = np.array([r["sub"] not in leave_out for r in recs])
        self.used = {pos: stay & (n.min(1) >= min_trials) for pos, n in self.n.items()}
        self.group = np.array([r["group"] for r in recs])
        self.scores = scores
        self.final = final                     # window at the final word

    def window(self, pos, win):
        return self.final if pos == "final" else win

    @functools.lru_cache(None)
    def anova(self, viol, pos, win, group=None, posterior=False):
        """group None: the group ANOVA. Otherwise the within-group ANOVA."""
        sel = self.used[pos] & (True if group is None else self.group == group)
        d = dr.cells(self.amp, viol, pos, self.window(pos, win), sel,
                     slice(2, None) if posterior else slice(None), self.grid)
        return dr.anova(d, self.group[sel] if group is None else None)

    def sites(self, name):
        """all: the 15 sites; cp: the nine central-posterior; other: the other six; left, right"""
        g = self.grid
        return dict(all=g, cp=g[2:], other=g[:2], left=g[:, 0], right=g[:, 2])[name]

    def diff(self, viol, pos, win, group=None, sites="all"):
        """mean violation minus control, uV (both groups: the mean of the two group means)"""
        d = dr.diff_sites(self.amp, viol, pos, self.window(pos, win), self.sites(sites))
        return np.mean([d[self.used[pos] & (self.group == g)].mean()
                        for g in ([D, H] if group is None else [group])])

    def corr(self, viol, pos, win, group):
        d = dr.diff_sites(self.amp, viol, pos, self.window(pos, win), dr.CP9)
        g = self.used[pos] & (self.group == group)
        return stats.pearsonr(d[g], self.scores[g])


V, VL, VA, VLA = ("Violation", "Violation x Laterality", "Violation x Anteriority",
                  "Violation x Laterality x Anteriority")
D, H = "deaf", "hearing"


def pv(p):
    return "p < 0.0001" if p < .0001 else f"p = {p:.4f}"


def f(t, e):
    r = t.loc[e]
    return f"{e} F({r.df1:.0f},{r.df2:.0f}) = {r.F:.2f}, {pv(r.p)}"


def group_main(viol, pos, win, sign):
    def test(e):
        t = e.anova(viol, pos, win)
        d = e.diff(viol, pos, win)
        return (R if t.p[V] < A and sign * d > 0 else N,
                f"{f(t, V)}; difference {d:+.2f} uV (deaf {e.diff(viol, pos, win, D):+.2f}, "
                f"hearing {e.diff(viol, pos, win, H):+.2f})")
    return test


def none_significant(viol, pos, win, group=None, only=None):
    def test(e):
        t = e.anova(viol, pos, win, group)
        if only:
            t = t[[only(i) for i in t.index]]
        low = t.p.idxmin()
        gs = [group] if group else [D, H]
        return (N if (t.p < A).any() else R,
                f"smallest p: {f(t, low)}; significant: "
                + (", ".join(f"{i} ({pv(t.p[i])})" for i in t.index[t.p < A]) or "none") + "; "
                "difference " + ", ".join(f"{g} {e.diff(viol, pos, win, g):+.2f}" for g in gs)
                + " uV")
    return test


def semantic_group(e):
    t = e.anova("S", "crit", "N400")
    d, h = e.diff("S", "crit", "N400", D), e.diff("S", "crit", "N400", H)
    gv, gvl = "Group x " + V, "Group x " + VL
    o = N if d >= h else R if t.p[gv] < A else P if t.p[gvl] < A else N
    return o, f"{f(t, gv)}; {f(t, gvl)}; difference deaf {d:+.2f}, hearing {h:+.2f} uV"


def deaf_n400(viol, inter):
    def test(e):
        t = e.anova(viol, "crit", "N400", D)
        a, cp, fr = (e.diff(viol, "crit", "N400", D, s) for s in ("all", "cp", "other"))
        main = t.p[V] < A and a < 0
        rest = all(t.p[i] < A for i in inter) and cp < fr
        return (R if main and rest else P if main else N,
                "; ".join(f(t, i) for i in [V] + inter)
                + f"; difference {a:+.2f}, central-posterior {cp:+.2f}, other six {fr:+.2f} uV")
    return test


def control_group(sites):
    def test(e):
        a = e.amp["crit"][:, 0, :, 0][:, np.ravel(e.sites(sites))].mean(1)
        d, h = (a[e.used["crit"] & (e.group == g)] for g in (D, H))
        r = stats.ttest_ind(d, h)
        return (R if r.pvalue >= A else N,
                f"deaf {d.mean():+.2f}, hearing {h.mean():+.2f} uV, "
                f"t({len(d) + len(h) - 2}) = {r.statistic:.2f}, {pv(r.pvalue)}")
    return test


def semantic_p600_hearing(e):
    t, h = e.anova("S", "crit", "P600"), e.anova("S", "crit", "P600", H)
    r, l = (e.diff("S", "crit", "P600", H, s) for s in ("right", "left"))
    hear = h.p[VL] < A and r > l
    o = R if hear and t.p["Group x " + VL] < A else P if hear else N
    return o, (f"{f(t, 'Group x ' + VL)}; hearing {f(h, VL)}; hearing right {r:+.2f}, left "
               f"{l:+.2f} uV; main effect {pv(t.p[V])}")


def agreement_p600_group(e):
    t = e.anova("A", "crit", "P600")
    d, h = e.diff("A", "crit", "P600", D), e.diff("A", "crit", "P600", H)
    return (R if t.p["Group x " + V] < A and h > d else N,
            f"{f(t, 'Group x ' + V)}; {f(t, V)}; difference deaf {d:+.2f}, hearing {h:+.2f} uV")


def within_main(viol, win, group):
    def test(e):
        t = e.anova(viol, "crit", win, group)
        d = e.diff(viol, "crit", win, group)
        i = t.p.drop(V)
        return (R if t.p[V] < A and d > 0 else N,
                f"{f(t, V)}; difference {d:+.2f} uV; interactions p " +
                ", ".join(f"{x:.4f}" for x in i))
    return test


def double_n400_hearing(e):
    t = e.anova("D", "crit", "N400", H)
    cp, fr = (e.diff("D", "crit", "N400", H, s) for s in ("cp", "other"))
    return (R if t.p[VA] < A and cp < 0 and cp < fr else N,
            f"{f(t, VA)}; central-posterior {cp:+.2f}, other six {fr:+.2f} uV")


def double_p600_group(e):
    t = e.anova("D", "crit", "P600")
    d, h = e.diff("D", "crit", "P600", D), e.diff("D", "crit", "P600", H)
    gv, gvl = "Group x " + V, "Group x " + VL
    o = N if h <= d else R if t.p[gv] < A else P if t.p[gvl] < A else N
    return o, (f"{f(t, gv)}; {f(t, gvl)}; {f(t, V)}; difference deaf {d:+.2f}, hearing "
               f"{h:+.2f} uV")


def right_negativity(viol, win, effect):
    def test(e):
        t = e.anova(viol, "crit", win, D)
        r, l = (e.diff(viol, "crit", win, D, s) for s in ("right", "left"))
        return (R if t.p[effect] < A and r < 0 and r < l else N,
                f"{f(t, effect)}; right {r:+.2f}, left {l:+.2f} uV")
    return test


def double_p600_hearing(e):
    t, n = e.anova("D", "crit", "P600", H), e.anova("D", "crit", "P600", H, True)
    d = e.diff("D", "crit", "P600", H, "cp")
    main = n.p[V] < A and d > 0
    none = not (t.p < A).any()
    return (R if main and none else P if main else N,
            f"nine sites {f(n, V)}, difference {d:+.2f} uV, interactions p " +
            ", ".join(f"{x:.4f}" for x in n.p.drop(V)) +
            "; 15 sites p " + ", ".join(f"{x:.4f}" for x in t.p))


def word_order_p600(e):
    t = e.anova("W", "crit", "P600")
    d = e.diff("W", "crit", "P600")
    g = t.p[[i for i in t.index if i.startswith("Group")]]
    main = t.p[V] < A and d > 0
    return (N if not main else P if (g < A).any() else R,
            f"{f(t, V)}; difference {d:+.2f} uV; Group interactions p " +
            ", ".join(f"{x:.4f}" for x in g))


def word_order_p600_hearing(e):
    t = e.anova("W", "crit", "P600", H)
    a, cp, fr = (e.diff("W", "crit", "P600", H, s) for s in ("all", "cp", "other"))
    main = t.p[V] < A and a > 0
    return (R if main and t.p[VA] < A and cp > fr else P if main else N,
            f"{f(t, V)}; {f(t, VA)}; difference {a:+.2f}, central-posterior {cp:+.2f}, other six "
            f"{fr:+.2f} uV")


def final_group(e):
    low, bad = [], []
    for v in "SADW":
        t = e.anova(v, "final", "N400")
        g = t.p[[i for i in t.index if i.startswith("Group")]]
        low.append(f"{dr.NAMES[v]} p from {g.min():.4f} (deaf {e.diff(v, 'final', 'N400', D):+.2f}"
                   f", hearing {e.diff(v, 'final', 'N400', H):+.2f} uV)")
        bad += [f"{dr.NAMES[v]}: {i} {pv(g[i])}" for i in g.index[g < A]]
    return N if bad else R, "; ".join(low) + "; significant: " + (", ".join(bad) or "none")


CRIT5 = [("S", "N400"), ("A", "P600"), ("D", "N400"), ("D", "P600"), ("W", "P600")]


def corr_none(pairs, pos, groups):
    def test(e):
        out, bad = [], False
        for g in groups:
            for v, w in pairs:
                r = e.corr(v, pos, w, g)
                bad |= r.pvalue < A
                out.append(f"{g} {dr.NAMES[v]} {w} r = {r.statistic:+.3f} ({pv(r.pvalue)})")
        return N if bad else R, "; ".join(out)
    return test


def corr_semantic(e):
    r = e.corr("S", "crit", "N400", H)
    return (R if r.statistic > 0 and r.pvalue < A else N,
            f"r = {r.statistic:+.3f}, {pv(r.pvalue)}")


def corr_p600(e):
    d, a = e.corr("D", "crit", "P600", H), e.corr("A", "crit", "P600", H)
    k = int(d.statistic > 0 and d.pvalue < A) + int(a.statistic > 0 and a.pvalue < .1)
    return ([N, P, R][k], f"double r = {d.statistic:+.3f}, {pv(d.pvalue)}; agreement r = "
            f"{a.statistic:+.3f}, {pv(a.pvalue)}")


# claim: (test, does it use the final word)
TESTS = {
    "fig4-semantic-n400": (group_main("S", "crit", "N400", -1), False),
    "fig4-semantic-n400-group-interaction": (semantic_group, False),
    "fig4a-semantic-n400-deaf": (deaf_n400("S", [VL, VA]), False),
    "fig4b-semantic-n400-hearing-trend": (none_significant("S", "crit", "N400", H), False),
    "fig4b-semantic-p600-hearing-right": (semantic_p600_hearing, False),
    "fig4a-semantic-p600-deaf-none": (none_significant("S", "crit", "P600", D), False),
    "fig4cd-semantic-final-n400": (group_main("S", "final", "N400", -1), True),
    "fig5-agreement-n400-none": (none_significant("A", "crit", "N400"), False),
    "fig5-agreement-p600-group-interaction": (agreement_p600_group, False),
    "fig5b-agreement-p600-hearing": (within_main("A", "P600", H), False),
    "fig5a-agreement-p600-deaf-none": (none_significant("A", "crit", "P600", D), False),
    "fig5cd-agreement-final-n400": (group_main("A", "final", "N400", -1), True),
    "fig6-double-n400": (group_main("D", "crit", "N400", -1), False),
    "fig6a-double-n400-deaf": (deaf_n400("D", [VLA]), False),
    "fig6b-double-n400-hearing": (double_n400_hearing, False),
    "fig6-double-p600-group-interaction": (double_p600_group, False),
    "fig6a-double-p600-deaf-right-negativity": (right_negativity("D", "P600", VLA), False),
    "fig6b-double-p600-hearing-posterior": (double_p600_hearing, False),
    "fig6cd-double-final-n400": (group_main("D", "final", "N400", -1), True),
    "fig7a-word-order-n400-deaf-right": (right_negativity("W", "N400", VL), False),
    "fig7b-word-order-n400-hearing-none": (
        none_significant("W", "crit", "N400", H, lambda i: i != V), False),
    "fig7-word-order-p600": (word_order_p600, False),
    "fig7a-word-order-p600-deaf": (within_main("W", "P600", D), False),
    "fig7b-word-order-p600-hearing": (word_order_p600_hearing, False),
    "fig7cd-word-order-final-n400": (group_main("W", "final", "N400", -1), True),
    "final-word-n400-no-group-difference": (final_group, True),
    "table5-deaf-erp-reading-none": (corr_none(CRIT5, "crit", [D]), False),
    "table5-hearing-semantic-n400-reading": (corr_semantic, False),
    "table5-hearing-p600-reading": (corr_p600, False),
    "table5-final-word-reading-none": (
        corr_none([(v, "N400") for v in "SADW"], "final", [D, H]), True),
}


# ---------------------------------------------------------------- behaviour
def ttest1(x, y, hearing_higher=True):
    """hearing against deaf: t(60), one-tailed p in the direction hearing higher, two-tailed p"""
    r = stats.ttest_ind(x, y)
    return r.statistic, stats.t.sf(r.statistic, 60), r.pvalue


def dprime_group(d, g):
    k, out = 0, []
    for c in ("S", "D", "W", "all"):
        t, p1, p2 = ttest1(d[c][g == H], d[c][g == D])
        k += p1 < A
        out.append(f"{dr.NAMES.get(c, 'overall')} {d[c][g == D].mean():.2f} against "
                   f"{d[c][g == H].mean():.2f}, t = {t:.2f}, {pv(p1)} (two-tailed {p2:.4f})")
    return R if k == 4 else P if k >= 2 else N, "; ".join(out)


def above_zero(d, g, c="A"):
    """d' against zero, chance, in each group: one-sample t-test, two-tailed"""
    out = []
    for k in (D, H):
        x = d[c][g == k]
        t = stats.ttest_1samp(x, 0)
        out.append(f"{k} mean {x.mean():.2f} (SD {x.std():.2f}), t({len(x) - 1}) = {t.statistic:.2f}, "
                   f"{pv(t.pvalue)}, {(x <= 0).sum()} of {len(x)} at or below zero")
    return "; ".join(out)


def dprime_agreement(d, g):
    t, p1, p2 = ttest1(d["A"][g == H], d["A"][g == D])
    return R if p1 >= A else N, (f"deaf {d['A'][g == D].mean():.2f}, hearing "
                                 f"{d['A'][g == H].mean():.2f}, t = {t:.2f}, {pv(p1)} "
                                 f"(two-tailed {p2:.4f})")


def _tk(d, g, rep):
    return {k: dr.tukey(d.loc[g == k, list("SADW")], rep) for k in (D, H)}


def _pairs(t, pairs):
    return "; ".join(f"{g} {dr.NAMES[a]} minus {dr.NAMES[b]} {t[g][a, b][0]:+.2f}, "
                     f"{pv(t[g][a, b][1])}" for g, a, b in pairs)


def tk_lowest(d, g, rep):
    t = _tk(d, g, rep)
    ok = {k: all(t[k]["A", v][0] < 0 and t[k]["A", v][1] < A for v in "SDW") for k in (D, H)}
    return (R if all(ok.values()) else P if any(ok.values()) else N,
            _pairs(t, [(k, "A", v) for k in (D, H) for v in "SDW"]))


def tk_same(d, g, rep):
    t = _tk(d, g, rep)
    pr = [(D, "S", "D"), (H, "S", "D"), (D, "W", "S"), (D, "W", "D")]
    return N if any(t[k][a, b][1] < A for k, a, b in pr) else R, _pairs(t, pr)


def tk_word_order(d, g, rep):
    t = _tk(d, g, rep)
    pr = [(H, "W", "S"), (H, "W", "D")]
    k = sum(bool(t[g_][a, b][1] < A and t[g_][a, b][0] > 0) for g_, a, b in pr)
    return [N, P, R][k], _pairs(t, pr)


def dcorr(types, kind):
    def test(d, g, wj):
        r = {(k, c): stats.pearsonr(d[c][g == k], wj[g == k]) for c in types for k in (D, H)}
        txt = "; ".join(f"{k} {dr.NAMES.get(c, 'overall')} r = {v.statistic:+.3f}, "
                        f"{pv(v.pvalue)}" for (k, c), v in r.items())
        sig = {k: v.pvalue < A for k, v in r.items()}
        if kind == "all":
            n = sum(sig[k] and r[k].statistic > 0 for k in r)
            return R if n == 6 else P if n >= 3 else N, txt
        if kind == "none":
            return N if any(sig.values()) else R, txt
        deaf = sig[D, "W"] and r[D, "W"].statistic > 0
        return (N if not deaf else P if sig[H, "W"] else R), txt
    return test


DTESTS = {"fig3-hearing-better-dprime": dprime_group,
          "fig3-agreement-dprime-no-group-difference": dprime_agreement}
TUKEY = {"dprime-agreement-lowest": tk_lowest,
         "dprime-semantic-double-no-difference": tk_same,
         "dprime-hearing-word-order-highest": tk_word_order}
DCORR = {"table4-reading-dprime-semantic-double-overall": dcorr(["S", "D", "all"], "all"),
         "table4-reading-dprime-agreement-none": dcorr(["A"], "none"),
         "table4-reading-dprime-word-order-deaf-only": dcorr(["W"], "deaf")}


# the effect each claim is about, for counts of participants: violation, position, window, groups
EFFECT = {k: (dict(semantic="S", agreement="A", double="D", word="W")[k.split("-")[1]],
              "final" if "final" in k else "crit", "P600" if "p600" in k else "N400",
              [D] if "deaf" in k else [H] if "hearing" in k else [D, H])
          for k in TESTS if k.startswith("fig")}


def count_line(e, cid):
    v, pos, win, groups = EFFECT[cid]
    d = dr.diff_sites(e.amp, v, pos, e.window(pos, win), e.grid)
    sign, word = (-1, "negative") if win == "N400" else (1, "positive")
    return "participants with a " + word + " difference over the 15 sites: " + ", ".join(
        f"{(sign * d[e.group == g] > 0).sum()} of {(e.group == g).sum()} {g}" for g in groups)


def table(rows):
    """rows of (reading, (outcome, numbers)) printed one reading per paragraph"""
    for name, (o, txt) in rows:
        print(f"[{name}] {o.replace('_', ' ')}\n    {txt}")
    return pd.Series({n: o for n, (o, _) in rows})
