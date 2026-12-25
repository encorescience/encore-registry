"""The paper's per-unit measures and tests, and the rule that judges each claim, for DANDI:001171.

Measures and tests follow the opening comment of claims/lakhani-2024.yaml, whose names are used here (RESPONDER,
VRC, VRC TEST, PROPORTION TEST, SPONTANEOUS TEST). Sources of parameters are marked as in wd.py.
"""
import zlib

import numpy as np
import pandas as pd
from scipy.stats import f as f_dist
from scipy.stats import mannwhitneyu, norm, studentized_range, ttest_ind

from wd import EVOKED, FS, VELOCITIES, VOLTS

PAPER = "lakhani-2024"
ALPHA = .05
P_RESPONDER = .0056        # 0.05 / 9 [criterion]
P_THRESHOLD = .05 / 7      # [criterion, vel_threshold_for_unit.m]
RS_MS = .72                # trough to peak, ms [criterion]
L56_CHANNELS = 35          # 700 um at 20 um [paper: Methods, Current source density]
V = [f"{v}" for v in VELOCITIES]


def seed(claim, extra=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + extra


# --- one row per unit ------------------------------------------------------------------------------------

def greater(evoked, spontaneous):
    """One-sided Wilcoxon rank sum p, normal approximation, as MATLAB's ranksum gives for these sizes."""
    if evoked.max() == 0:
        return 1.
    return mannwhitneyu(evoked, spontaneous, alternative="greater", method="asymptotic").pvalue


def unit_table(sorted_sessions, labels, boundaries):
    """Measures of every cluster: the four single unit criteria, layer, class, spontaneous rate, CW and BW curves,
    responder tests and velocity thresholds. Curves are arrays of seven velocities."""
    rows = []
    for i, r in sorted_sessions.items():
        lab = labels[i]
        step3 = lab["blocks"].get("step3")
        for u in r["units"]:
            pre, ev = u["pre"].astype(float), u["ev"] / EVOKED
            d = {k: u[k] for k in ("session", "ch", "n", "rate", "t2p", "ptp", "snr", "viol", "unstable", "missed", "small")}
            d.update(condition=lab["condition"], cw=lab["cw"] if step3 is not None else 0, wave=u["wave"],
                     depth=u["ch"] - boundaries[i], spont=pre.mean(), cw_p=np.nan, bw=0, bw_rate=0, any=None,
                     cw_thr=np.nan, bw_thr=np.nan)
            d["single"] = u["viol"] < 1.5 and u["unstable"] < 10 and u["missed"] < 20 and u["small"] < 3
            if step3 is not None:
                w, v = step3[:, 0].astype(int), np.abs(step3[:, 1][:, None] - VOLTS).argmin(1)
                own = ev - pre                                       # trial by trial [criterion, VRC]
                near = (u["ev"] - u["pre50"].astype(float)) / EVOKED  # the code's 50 ms window
                curve = lambda x, k: np.array([x[(w == k) & (v == j)].mean() for j in range(7)])
                p = np.array([greater(ev[(w == k) & (v == 6)], pre) for k in range(1, 10)])
                mean = np.array([ev[(w == k) & (v == 6)].mean() for k in range(1, 10)])
                d["any"] = bool((p < P_RESPONDER).any())
                if d["any"]:
                    d["bw"] = int(p.argmin()) + 1                    # the most significant response [criterion]
                    top = np.flatnonzero(mean == mean.max()) + 1     # BW_VRC_for_unit.m: highest mean, ties to the day's BW
                    d["bw_rate"] = int(lab["bw"] if lab["bw"] in top else top[0])
                    d["bw_vrc"], d["bw_vrc_rate"] = curve(own, d["bw"]), curve(own, d["bw_rate"])
                def threshold(k):
                    q = [greater(ev[(w == k) & (v == j)], pre) for j in range(7)]
                    hit = np.flatnonzero(np.array(q) < P_THRESHOLD)
                    return float(VELOCITIES[hit[0]]) if len(hit) else np.nan
                if d["bw"]:
                    d["bw_thr"] = threshold(d["bw"])
                if d["cw"]:
                    d["cw_p"] = p[d["cw"] - 1]
                    d["cw_vrc"], d["cw_vrc50"] = curve(own, d["cw"]), curve(near, d["cw"])
                    if d["cw_p"] < P_RESPONDER:
                        d["cw_thr"] = threshold(d["cw"])
            rows.append(d)
    t = pd.DataFrame(rows)
    t["responsive"] = t.cw_p < P_RESPONDER
    t["barrel"] = t.cw > 0
    t["L56"] = (t.depth > 0) & (t.depth <= L56_CHANNELS)
    t["RS"], t["FS"] = t.t2p > RS_MS, t.t2p < RS_MS
    return t


# --- tests -----------------------------------------------------------------------------------------------

def vrc_test(A, B):
    """VRC TEST: two-way mixed ANOVA (condition between units, velocity within) and Tukey's comparison of the two
    conditions at each velocity. The comparisons use the error pooled over velocities (within cells, df 7(N-2)),
    as a pooled two-way analysis does; `p_sep` uses each velocity's own error. A, B: (units, 7)."""
    n, q = np.array([len(A), len(B)]), 7
    N, d = n.sum(), B.mean(0) - A.mean(0)
    X, g = np.vstack([A, B]), np.repeat([0, 1], n)
    unit, cell = X.mean(1), np.array([A.mean(0), B.mean(0)])
    group, grand, vel = cell.mean(1), X.mean(), X.mean(0)
    ss_c = q * (n * (group - grand) ** 2).sum()
    ss_u = q * ((unit - group[g]) ** 2).sum()
    ss_i = (n[:, None] * (cell - group[:, None] - vel + grand) ** 2).sum()
    ss_e = ((X - unit[:, None] - cell[g] + group[g][:, None]) ** 2).sum()
    F_c, F_i = ss_c / (ss_u / (N - 2)), (ss_i / (q - 1)) / (ss_e / ((N - 2) * (q - 1)))
    df = q * (N - 2)
    ms, half = (ss_u + ss_e) / df, .5 * (1 / n).sum()
    stat = np.abs(d) / np.sqrt(ms * half)
    ms1 = (((A - cell[0]) ** 2).sum(0) + ((B - cell[1]) ** 2).sum(0)) / (N - 2)
    return dict(n=tuple(int(k) for k in n), diff=d, F_c=F_c, p_c=f_dist.sf(F_c, 1, N - 2), F_i=F_i,
                p_i=f_dist.sf(F_i, q - 1, (N - 2) * (q - 1)), p_two=studentized_range.sf(stat, 2, df),
                p_all=studentized_range.sf(stat, 14, df),
                p_sep=studentized_range.sf(np.abs(d) / np.sqrt(ms1 * half), 2, N - 2), mean=cell,
                sem=np.array([A.std(0, ddof=1), B.std(0, ddof=1)]) / np.sqrt(n)[:, None])


def proportion_test(k1, n1, k2, n2):
    """PROPORTION TEST: two-proportion z test, pooled variance, two-sided."""
    a, b, p = k1 / n1, k2 / n2, (k1 + k2) / (n1 + n2)
    se = np.sqrt(p * (1 - p) * (1 / n1 + 1 / n2))
    z = (b - a) / se if se > 0 else 0.
    return a, b, z, 2 * norm.sf(abs(z))


def share_interval(k, n):
    """95% Wilson interval of a share."""
    z, p = 1.96, k / n
    c, h = p + z * z / (2 * n), z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - h) / (1 + z * z / n), (c + h) / (1 + z * z / n)


# --- claims ----------------------------------------------------------------------------------------------

R, P_, N_, X_ = "reproduced", "partially_reproduced", "not_reproduced", "blocked"
LOW, FAST = [1, 2, 3], [4, 5, 6]


class Judge:
    """Applies each criterion to a table of units. `single` is the table's selected units."""

    def __init__(self, units, rs_from=RS_MS, window="cw_vrc", error="p_two", bw="bw_vrc"):
        self.u, self.rs, self.window, self.error, self.bwc = units[units.single & units.L56], rs_from, window, error, bw

    def cells(self, c, cls="RS"):
        u = self.u[self.u.condition == c]
        return u[u.t2p > self.rs] if cls == "RS" else u[u.t2p < RS_MS]

    def curves(self, c, which, cls="RS"):
        u = self.cells(c, cls)
        if which == "bw":
            u, col = u[u.bw > 0], self.bwc
        else:
            u, col = u[u.barrel], self.window
            if which == "responsive":
                u = u[u.responsive]
        return np.vstack(u[col].to_list()) if len(u) else np.empty((0, 7))

    def share(self, c, which="cw", cls="RS"):
        u = self.cells(c, cls)
        u = u[u.barrel] if which == "cw" else u[u["any"].notna()]
        return int((u.responsive if which == "cw" else u["any"].astype(bool)).sum()), len(u)

    def vrc(self, a, b, which, cls="RS"):
        A, B = self.curves(a, which, cls), self.curves(b, which, cls)
        return vrc_test(A, B) if min(len(A), len(B)) >= 3 else None

    # Each reading of the ANOVA term (main effect, interaction) and Tukey family (two, all cells) gives an outcome.
    def readings(self, t, rule):
        return {(term, fam): rule(t[p] < ALPHA, t[self.error if fam == "within velocity" else "p_all"] < ALPHA, t["diff"], t)
                for term, p in (("main effect", "p_c"), ("interaction", "p_i"))
                for fam in ("within velocity", "all cells")}

    @staticmethod
    def rule_differ(sign):
        def f(anova, sig, d, t):
            s, w = sig[1:] & (np.sign(d[1:]) == sign), sig[1:] & (np.sign(d[1:]) == -sign)
            tukey = s.any() and not w.any()
            # the ANOVA must find the difference in the claimed direction to count for the claim
            anova = anova and np.sign(d[1:].mean()) == sign
            return R if anova and tukey else P_ if anova or tukey else N_
        return f

    @staticmethod
    def rule_all_six(anova, sig, d, t):
        k = int((sig[1:] & (d[1:] > 0)).sum())
        anova = anova and d[1:].mean() > 0
        return R if anova and k == 6 else P_ if anova or k == 6 else N_

    @staticmethod
    def rule_low(anova, sig, d, t):
        low, fast = (sig[LOW] & (d[LOW] < 0)).any(), (sig[FAST]).any()
        lower_fast = (sig[FAST] & (d[FAST] < 0)).any()
        if anova and low and not fast:
            return R
        return P_ if (low and (lower_fast or not anova)) or (anova and not low) else N_

    @staticmethod
    def rule_absent(t, error="p_two"):
        if t["p_c"] < ALPHA:
            return N_
        return P_ if (t[error] < ALPHA).any() else R


def tukey_marks(t, key="p_two"):
    return " ".join(f"{v}:{'+' if d > 0 else '-'}{abs(d):.2f}(p={p:.2g})" for v, d, p in zip(V, t["diff"], t[key]))


# claim: (kind, baseline, comparison, units, class, extra)
VRC_CLAIMS = {
    "fig2b-overall-vrc-lower-ko-p16": ("lower", "P16 WT", "P16 KO", "all", "RS"),
    "fig2c-responsive-vrc-same-p16": ("absent", "P16 WT", "P16 KO", "responsive", "RS"),
    "figs2a-bw-vrc-same-p16": ("absent", "P16 WT", "P16 KO", "bw", "RS"),
    "fig3b-wt-overall-vrc-increase-p16": ("all six", "P16 WT", "P16 WT WD", "all", "RS"),
    "fig3c-wt-responsive-vrc-increase-p16": ("higher", "P16 WT", "P16 WT WD", "responsive", "RS"),
    "fig3f-ko-overall-vrc-increase-p16": ("higher", "P16 KO", "P16 KO WD", "all", "RS"),
    "fig3g-ko-responsive-vrc-increase-p16": ("higher", "P16 KO", "P16 KO WD", "responsive", "RS"),
    "fig4b-overall-vrc-shape-p21": ("low", "P21 WT", "P21 KO", "all", "RS"),
    "fig4c-responsive-vrc-low-velocities-p21": ("low", "P21 WT", "P21 KO", "responsive", "RS"),
    "fig5b-wt-overall-vrc-increase-p21": ("higher", "P21 WT", "P21 WT WD", "all", "RS"),
    "fig5c-wt-responsive-vrc-same-p21": ("absent", "P21 WT", "P21 WT WD", "responsive", "RS"),
    "fig5f-ko-overall-vrc-increase-p21": ("higher", "P21 KO", "P21 KO WD", "all", "RS"),
    "fig5g-ko-responsive-vrc-increase-p21": ("higher", "P21 KO", "P21 KO WD", "responsive", "RS"),
    "fig6a-fs-overall-vrc-ko-p16": ("lower ns", "P16 WT", "P16 KO", "all", "FS"),
    "fig6c-fs-wt-overall-vrc-increase-p16": ("higher", "P16 WT", "P16 WT WD", "all", "FS"),
    "fig6e-fs-ko-overall-vrc-increase-p16": ("higher", "P16 KO", "P16 KO WD", "all", "FS"),
    "figs2b-wt-bw-vrc-increase-p16": ("higher", "P16 WT", "P16 WT WD", "bw", "RS"),
    "figs2c-ko-bw-vrc-same-p16": ("absent", "P16 KO", "P16 KO WD", "bw", "RS"),
    "figs2d-bw-vrc-low-velocities-p21": ("low", "P21 WT", "P21 KO", "bw", "RS"),
    "figs2e-wt-bw-vrc-same-p21": ("absent", "P21 WT", "P21 WT WD", "bw", "RS"),
    "figs2f-ko-bw-vrc-increase-p21": ("higher", "P21 KO", "P21 KO WD", "bw", "RS"),
}
# claim: (rule, baseline, comparison, cw or any whisker, class, expected shares with tolerances)
SHARE_CLAIMS = {
    "fig2d-proportion-lower-ko-p16": ("lower ns", "P16 WT", "P16 KO", "cw", "RS", None),
    "figs1a-any-whisker-lower-ko-p16": ("lower", "P16 WT", "P16 KO", "any", "RS", None),
    "fig3d-wt-recruitment-p16": ("higher", "P16 WT", "P16 WT WD", "cw", "RS", ((45, 4.5), (80, 8))),
    "fig3h-ko-recruitment-p16": ("same", "P16 KO", "P16 KO WD", "cw", "RS", ((34, 3.4), (49, 4.9))),
    "fig4d-proportion-same-p21": ("same", "P21 WT", "P21 KO", "cw", "RS", None),
    "fig5d-wt-recruitment-p21": ("higher", "P21 WT", "P21 WT WD", "cw", "RS", ((30, 3), (57, 5.7))),
    "fig5h-ko-recruitment-p21": ("same", "P21 KO", "P21 KO WD", "cw", "RS", None),
    "fig6b-fs-proportion-ko-p16": ("lower ns", "P16 WT", "P16 KO", "cw", "FS", None),
    "fig6d-fs-wt-recruitment-p16": ("higher", "P16 WT", "P16 WT WD", "cw", "FS", None),
    "fig6f-fs-ko-recruitment-p16": ("same", "P16 KO", "P16 KO WD", "cw", "FS", None),
    "figs1b-wt-any-whisker-same-p16": ("same", "P16 WT", "P16 WT WD", "any", "RS", None),
    "figs1d-any-whisker-same-p21": ("same", "P21 WT", "P21 KO", "any", "RS", None),
    "figs1e-wt-any-whisker-increase-p21": ("higher", "P21 WT", "P21 WT WD", "any", "RS", None),
}
SPONT_CLAIMS = {
    "fig2a-spontaneous-same-p16": ("same", "P16 WT", "P16 KO"),
    "fig3a-wt-spontaneous-decrease-p16": ("lower", "P16 WT", "P16 WT WD"),
    "fig3e-ko-spontaneous-decrease-p16": ("lower", "P16 KO", "P16 KO WD"),
    "fig4a-spontaneous-same-p21": ("same", "P21 WT", "P21 KO"),
    "fig5a-wt-spontaneous-decrease-p21": ("lower", "P21 WT", "P21 WT WD"),
    "fig5e-ko-spontaneous-same-p21": ("same", "P21 KO", "P21 KO WD"),
}
THRESHOLD_CLAIMS = {
    "table1-threshold-higher-ko-p21": ("higher", "P21 WT", "P21 KO", (302.6, 452.2)),
    "table1-threshold-same-p16": ("same", "P16 WT", "P16 KO", (332.2, 373.5)),
    "table1-threshold-lower-wt-wd-p16": ("lower", "P16 WT", "P16 WT WD", (332.2, 232.4)),
    "table1-threshold-lower-ko-wd-p21": ("lower", "P21 KO", "P21 KO WD", (452.2, 351.5)),
}


def judge_vrc(j, claim):
    """(outcome under the best supported reading, outcome under every reading, the test)."""
    kind, a, b, which, cls = VRC_CLAIMS[claim]
    t = j.vrc(a, b, which, cls)
    if t is None:
        return X_, {}, None
    if kind == "absent":
        o = j.rule_absent(t, j.error)
        return o, {"main effect, within velocity": o, "main effect, all cells": j.rule_absent(t, "p_all")}, t
    if kind == "lower ns":
        low = (t["diff"][1:] < 0).all()
        f = lambda e: (R if t["p_c"] >= ALPHA and not (t[e] < ALPHA).any() else P_) if low else N_
        return f(j.error), {"within velocity": f(j.error), "all cells": f("p_all")}, t
    rule = {"lower": j.rule_differ(-1), "higher": j.rule_differ(1), "all six": j.rule_all_six, "low": j.rule_low}[kind]
    r = j.readings(t, rule)
    best = ("interaction" if kind == "low" else "main effect", "within velocity")
    return r[best], {", ".join(k): v for k, v in r.items()}, t


def judge_share(j, claim):
    kind, a, b, which, cls, expected = SHARE_CLAIMS[claim]
    (k1, n1), (k2, n2) = j.share(a, which, cls), j.share(b, which, cls)
    if min(n1, n2) < 3:
        return X_, None
    s1, s2, z, p = proportion_test(k1, n1, k2, n2)
    near = expected is None or all(abs(s * 100 - v) <= tol for s, (v, tol) in zip((s1, s2), expected))
    if kind == "same":
        o = N_ if p < ALPHA else R if near else P_
    elif kind == "higher":
        o = (R if near else P_) if p < ALPHA and s2 > s1 else N_
    elif kind == "lower":
        o = R if p < ALPHA and s2 < s1 else N_
    else:                                                       # lower, not significantly
        o = N_ if s2 >= s1 else R if p >= ALPHA else P_
    return o, dict(k=(k1, k2), n=(n1, n2), share=(s1 * 100, s2 * 100), z=z, p=p)


def judge_spont(j, claim):
    kind, a, b = SPONT_CLAIMS[claim]
    x, y = j.cells(a).spont, j.cells(b).spont
    p = mannwhitneyu(x, y, alternative="two-sided").pvalue
    auc = mannwhitneyu(y, x).statistic / len(x) / len(y)        # chance that a unit of b exceeds a unit of a
    o = (R if p >= ALPHA else N_) if kind == "same" else (R if p < ALPHA and auc < .5 else N_)
    return o, dict(n=(len(x), len(y)), median=(x.median(), y.median()), mean=(x.mean(), y.mean()), p=p, auc=auc)


def judge_threshold(j, claim):
    """Readings: units (a) CW-responsive or (b) with a BW; test (i) Mann-Whitney or (ii) t."""
    kind, a, b, exp = THRESHOLD_CLAIMS[claim]
    out, near = {}, {}
    for name, col in (("a", "cw_thr"), ("b", "bw_thr")):
        x, y = (j.cells(c)[col].dropna() for c in (a, b))
        if min(len(x), len(y)) < 3:
            return X_, out
        near[name] = all(abs(m - e) <= .1 * e for m, e in zip((x.mean(), y.mean()), exp))
        out[name] = dict(n=(len(x), len(y)), mean=(x.mean(), y.mean()), sd=(x.std(), y.std()), near=near[name],
                         p_u=mannwhitneyu(x, y, alternative="two-sided").pvalue, p_t=ttest_ind(x, y).pvalue)

    def verdict(test):
        if kind == "same":                                      # absence judged on (a); means match under either
            return N_ if out["a"][test] < ALPHA else R if near["a"] or near["b"] else P_
        s = 1 if kind == "higher" else -1
        holds = {k: v[test] < ALPHA and np.sign(v["mean"][1] - v["mean"][0]) == s for k, v in out.items()}
        return R if any(holds[k] and near[k] for k in holds) else P_ if any(holds.values()) else N_
    return verdict("p_u"), dict(out, t_test=verdict("p_t"))


def judge_recruits_less(j):
    (k1, n1), (k2, n2) = j.share("P16 WT WD"), j.share("P16 KO WD")
    s1, s2, z, p = proportion_test(k1, n1, k2, n2)
    near = abs(s2 * 100 - 49) <= 4.9 and abs(s1 * 100 - 80) <= 8
    return R if near else P_ if s2 < s1 and p < ALPHA else N_, dict(k=(k2, k1), n=(n2, n1), share=(s2 * 100, s1 * 100), p=p)


def judge_smaller(j, age):
    """Is the KO's increase with deprivation smaller: (a) level reached, (b) size of the increase."""
    t = j.vrc(f"{age} WT WD", f"{age} KO WD", "all")
    if t is None:
        return X_, None
    a = {n: R if t[p] < ALPHA and t["diff"][1:].mean() < 0 else N_ for n, p in (("main effect", "p_c"), ("interaction", "p_i"))}
    gain = {g: j.curves(f"{age} {g} WD", "all").mean(0) - j.curves(f"{age} {g}", "all").mean(0) for g in ("WT", "KO")}
    size = {g: v[1:].mean() for g, v in gain.items()}
    b = R if size["KO"] < size["WT"] else N_
    return a["main effect"] if age == "P16" else b, dict(a=a, b=b, test=t, gain=gain, size=size)


def judge_still_weaker(j):
    out = {}
    for ref in ("P21 WT WD", "P21 WT"):
        for which in ("all", "responsive"):
            t = j.vrc(ref, "P21 KO WD", which)
            if t is None:
                continue
            sig, d = t[j.error] < ALPHA, t["diff"]
            low = (sig[LOW] & (d[LOW] < 0)).any()
            o = R if low and not (sig[FAST]).any() else P_ if (d[LOW] < 0).all() and not low else N_
            out[ref, which] = (o, t)
    return out["P21 WT WD", "all"][0], out


def judge_any_both(j):
    """Any-whisker shares of KO against KO WD at P16 and at P21."""
    r = {}
    for age in ("P16", "P21"):
        (k1, n1), (k2, n2) = j.share(f"{age} KO", "any"), j.share(f"{age} KO WD", "any")
        s1, s2, z, p = proportion_test(k1, n1, k2, n2)
        r[age] = dict(k=(k1, k2), n=(n1, n2), share=(s1 * 100, s2 * 100), z=z, p=p)
    return {2: R, 1: P_, 0: N_}[sum(x["p"] >= ALPHA for x in r.values())], r


def judge_all(j):
    """The outcome of every claim but fig1c, overlap and link, under the best supported readings."""
    o = {c: judge_spont(j, c)[0] for c in SPONT_CLAIMS}
    o.update({c: judge_share(j, c)[0] for c in SHARE_CLAIMS})
    o.update({c: judge_vrc(j, c)[0] for c in VRC_CLAIMS})
    o.update({c: judge_threshold(j, c)[0] for c in THRESHOLD_CLAIMS})
    o["fig3dh-ko-wd-recruits-less-p16"] = judge_recruits_less(j)[0]
    o["figs1cf-ko-any-whisker-same"] = judge_any_both(j)[0]
    o["fig3bf-ko-increase-smaller-p16"] = judge_smaller(j, "P16")[0]
    o["fig5bf-ko-increase-smaller-p21"] = judge_smaller(j, "P21")[0]
    o["fig5-ko-wd-weaker-low-velocities-p21"] = judge_still_weaker(j)[0]
    return o


# --- the two-class waveform mixture ----------------------------------------------------------------------

def mixture(t2p, state):
    """Two-component Gaussian mixture of trough to peak times (Figure 1C). Boundary: where the two curves cross
    between the means; overlap: area under the lower curve, in percent. Curves of unit area, and weighted."""
    from sklearn.mixture import GaussianMixture
    g = GaussianMixture(2, random_state=state).fit(np.asarray(t2p)[:, None])
    o = np.argsort(g.means_[:, 0])
    m, s, w = g.means_[o, 0], np.sqrt(g.covariances_[o, 0, 0]), g.weights_[o]
    x = np.linspace(-1, 3, 40001)
    out = dict(mean=m, sd=s, weight=w)
    for name, k in (("unit area", (1, 1)), ("weighted", w)):
        a, b = (k[i] * norm.pdf(x, m[i], s[i]) for i in (0, 1))
        inside = np.flatnonzero((x[:-1] > m[0]) & (x[:-1] < m[1]) & (np.diff(np.sign(a - b)) != 0))
        out[name] = (x[inside[0]] if len(inside) else np.nan, np.minimum(a, b).sum() * (x[1] - x[0]) * 100)
    return out


# --- variants and printing ------------------------------------------------------------------------------

def variants(U):
    """The same judgement under other choices, each changed alone."""
    lenient = (U.viol < 1.5) & (U.unstable < 10) & (U.small < 3)
    return {
        "main": Judge(U),
        "code's missed-spike rule": Judge(U.assign(single=lenient)),
        "stricter isolation": Judge(U.assign(single=U.single & (U.viol < .5) & (U.snr > 12))),
        "L5/6 40 um higher": Judge(U.assign(L56=(U.depth > -2) & (U.depth <= L56_CHANNELS - 2))),
        "L5/6 40 um lower": Judge(U.assign(L56=(U.depth > 2) & (U.depth <= L56_CHANNELS + 2))),
        "50 ms baseline (code)": Judge(U, window="cw_vrc50"),
        "each velocity's own error": Judge(U, error="p_sep"),
        "BW by highest rate": Judge(U, bw="bw_vrc_rate"),
        "without the 3 re-timed mice": Judge(U[~U.session.isin(["240131", "240209", "240629"])]),
    }


COLORS = ("#257de0", "#eb6834")


def _others(table, claim):
    row = table.loc[claim]
    print("Outcome under each variant:", "; ".join(f"{k}: {v}" for k, v in row.items()))


def power(p1, p2, n1, n2):
    """Chance that the PROPORTION TEST gives p < 0.05 when the true shares are p1 and p2."""
    from scipy.stats import binom
    k1, k2 = np.arange(n1 + 1), np.arange(n2 + 1)
    w = np.outer(binom.pmf(k1, n1, p1), binom.pmf(k2, n2, p2))
    a, b = k1[:, None] / n1, k2[None] / n2
    p = (k1[:, None] + k2[None]) / (n1 + n2)
    with np.errstate(divide="ignore", invalid="ignore"):
        z = np.nan_to_num((b - a) / np.sqrt(p * (1 - p) * (1 / n1 + 1 / n2)))
    return float(w[np.abs(z) > norm.isf(.025)].sum())


# Shares of units the paper prints or draws for each comparison (claims file), used only to compute power.
PAPER_SHARES = {
    "fig2d-proportion-lower-ko-p16": (.47, .34), "figs1a-any-whisker-lower-ko-p16": (.73, .48),
    "fig3d-wt-recruitment-p16": (.47, .79), "fig3h-ko-recruitment-p16": (.34, .49),
    "fig4d-proportion-same-p21": (.30, .38), "fig5d-wt-recruitment-p21": (.30, .57),
    "fig5h-ko-recruitment-p21": (.38, .46), "fig6b-fs-proportion-ko-p16": (.61, .38),
    "fig6d-fs-wt-recruitment-p16": (.61, .83), "fig6f-fs-ko-recruitment-p16": (.38, .48),
    "figs1b-wt-any-whisker-same-p16": (.73, .79), "figs1d-any-whisker-same-p21": (.48, .56),
    "figs1e-wt-any-whisker-increase-p21": (.48, .77)}


def show_vrc(j, claim, table, ax=None):
    kind, a, b, which, cls = VRC_CLAIMS[claim]
    o, readings, t = judge_vrc(j, claim)
    print(f"{cls} units, L5/6, {which}: {a} n = {t['n'][0]}, {b} n = {t['n'][1]}. "
          f"{'Best' if which == 'bw' else 'Columnar'} whisker, evoked minus spontaneous rate (Hz)")
    print(pd.DataFrame({"velocity": VELOCITIES, a: t["mean"][0], "sem ": t["sem"][0], b: t["mean"][1], "sem": t["sem"][1],
                        "difference": t["diff"], "Tukey p, within velocity": t["p_two"], "own error": t["p_sep"],
                        "all 14 cells": t["p_all"]}).round(4).to_string(index=False))
    print(f"ANOVA: main effect of condition F = {t['F_c']:.2f}, p = {t['p_c']:.3g}; "
          f"condition by velocity F = {t['F_i']:.2f}, p = {t['p_i']:.3g}")
    print("Mean difference over the six velocities above 0:", round(t["diff"][1:].mean(), 2), "Hz")
    print("Outcome under each reading:", readings)
    _others(table, claim)
    for c in (a, b):
        u = j.cells(c, cls)
        u = u[u.bw > 0] if which == "bw" else u[u.barrel & (u.responsive if which == "responsive" else True)]
        col = j.bwc if which == "bw" else j.window
        m = u.assign(m=[x[1:].mean() for x in u[col]]).groupby("session").m.agg(["size", "mean"])
        print(f"By mouse, {c} (units: mean over 65 to 797 deg/s):", ", ".join(f"{i} {int(r['size'])}: {r['mean']:.1f}" for i, r in m.iterrows()))
    if ax is not None:
        for c, m, s, col in zip((a, b), t["mean"], t["sem"], COLORS):
            ax.errorbar(VELOCITIES, m, s, color=col, lw=2, marker="o", ms=5, label=f"{c} ({len(j.curves(c, which, cls))})")
        ax.axhline(0, color="0.8", lw=.8, zorder=0)
        ax.set(xlabel="velocity (deg/s)", ylabel="evoked minus spontaneous (Hz)")
        ax.spines[["top", "right"]].set_visible(False)
        low, high = ax.get_ylim()
        ax.set_ylim(low, high + .3 * (high - low))  # room for the legend
        ax.legend(frameon=False, loc="upper left")


def show_share(j, claim, table):
    kind, a, b, which, cls, exp = SHARE_CLAIMS[claim]
    o, r = judge_share(j, claim)
    what = "CW-responsive" if which == "cw" else "responsive to any of nine whiskers"
    for c, k, n, s in zip((a, b), r["k"], r["n"], r["share"]):
        lo, hi = share_interval(k, n)
        u = j.cells(c, cls)
        u = u[u.barrel] if which == "cw" else u[u["any"].notna()]
        hit = u.responsive if which == "cw" else u["any"].astype(bool)
        g = hit.groupby(u.session).agg(["sum", "size"])
        print(f"{c}: {k} of {n} {cls} units {what}, {s:.1f}% (95% interval {lo * 100:.0f} to {hi * 100:.0f})")
        print("   by mouse:", ", ".join(f"{i} {int(x['sum'])}/{int(x['size'])}" for i, x in g.iterrows()))
    p1, p2 = PAPER_SHARES[claim]
    print(f"Two-proportion z = {r['z']:.2f}, p = {r['p']:.3g}. Paper's shares: {p1 * 100:.0f}% and {p2 * 100:.0f}%; with those and "
          f"these numbers of units the test would give p < 0.05 with probability {power(p1, p2, *r['n']):.2f}")
    _others(table, claim)


def show_spont(j, claim, table):
    kind, a, b = SPONT_CLAIMS[claim]
    o, r = judge_spont(j, claim)
    for c, n, md, mn in zip((a, b), r["n"], r["median"], r["mean"]):
        g = j.cells(c).groupby("session").spont.agg(["size", "median"])
        print(f"{c}: {n} L5/6 RS units, median {md:.3f} Hz, mean {mn:.3f} Hz")
        print("   by mouse (units: median):", ", ".join(f"{i} {int(x['size'])}: {x['median']:.2f}" for i, x in g.iterrows()))
    print(f"Mann-Whitney p = {r['p']:.3g}; chance that a {b} unit exceeds a {a} unit {r['auc']:.2f} (0.5 when alike)")
    _others(table, claim)


def show_threshold(j, claim, table):
    kind, a, b, exp = THRESHOLD_CLAIMS[claim]
    o, r = judge_threshold(j, claim)
    print(f"Velocity threshold (deg/s), {a} against {b}; paper {exp[0]} and {exp[1]}")
    for k, name, col in (("a", "(a) CW-responsive units, CW", "cw_thr"), ("b", "(b) units with a BW, BW", "bw_thr")):
        x = r[k]
        print(f"{name}: n = {x['n']}, means {x['mean'][0]:.1f} and {x['mean'][1]:.1f}, s.d. {x['sd'][0]:.0f} and {x['sd'][1]:.0f}, "
              f"both within 10%: {x['near']}; Mann-Whitney p = {x['p_u']:.3g}, t test p = {x['p_t']:.3g}")
        for c in (a, b):
            g = j.cells(c).dropna(subset=[col]).groupby("session")[col].agg(["size", "mean"])
            print(f"   {c} by mouse (units: mean):", ", ".join(f"{i} {int(q['size'])}: {q['mean']:.0f}" for i, q in g.iterrows()))
    print("Outcome with the Mann-Whitney test:", o, "; with the t test:", r["t_test"])
    _others(table, claim)
