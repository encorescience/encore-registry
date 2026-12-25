"""The paper's per-unit measures and tests, and the rule that judges each claim, for DANDI:001171.

Measures and tests follow the opening comment of claims/lakhani-2024.yaml, whose names are used here (RESPONDER,
VRC, VRC TEST, PROPORTION TEST, SPONTANEOUS TEST). Sources of parameters are marked as in wd.py.
"""
import zlib

import numpy as np
import pandas as pd
from scipy.stats import f as f_dist
from scipy.stats import t as t_dist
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
    """One-sided Wilcoxon rank sum p that `evoked` exceeds `spontaneous`, a table made by `counted`: normal
    approximation with ties and continuity corrected, as MATLAB's ranksum gives for these sizes and
    scipy.stats.mannwhitneyu with method="asymptotic"."""
    if evoked.max() == 0:
        return 1.
    value, count, below = spontaneous
    n1, n2 = len(evoked), int(below[-1])
    i = np.searchsorted(value, evoked)
    tied = (i < len(value)) & (value[np.minimum(i, len(value) - 1)] == evoked)
    U = (below[i] + .5 * np.where(tied, count[np.minimum(i, len(value) - 1)], 0)).sum()
    own, k = np.unique(evoked, return_counts=True)
    j = np.searchsorted(value, own)
    same = (j < len(value)) & (value[np.minimum(j, len(value) - 1)] == own)
    at = np.minimum(j, len(value) - 1)
    ties = (count.astype(float) ** 3 - count).sum() + (k[~same].astype(float) ** 3 - k[~same]).sum()
    both, one = (count[at][same] + k[same]).astype(float), count[at][same].astype(float)
    ties += ((both ** 3 - both) - (one ** 3 - one)).sum()
    n = n1 + n2
    sd = np.sqrt(n1 * n2 / 12 * ((n + 1) - ties / (n * (n - 1))))
    return float(norm.sf((U - n1 * n2 / 2 - .5) / sd)) if sd > 0 else 1.


def counted(x):
    """Distinct values of x, how many of each, and how many lie below each (then the total)."""
    value, count = np.unique(x, return_counts=True)
    return value, count, np.r_[0, np.cumsum(count)]


def is_single(u):
    """The paper's four single unit criteria [criterion, UNITS]."""
    return u["viol"] < 1.5 and u["unstable"] < 10 and u["missed"] < 20 and u["small"] < 3


TWICE = .5                 # share of the smaller train found within 0.5 ms in the other [assumption]


def found_twice(units):
    """Indices of single units that are another single unit found again on a nearby channel: more than TWICE of
    the smaller train coincides (wd.coincidences). The unit with more spikes is kept. In the paper this fell to the
    merging by hand from cross-correlograms [paper: Methods, Spike sorting]."""
    keep, drop = set(), set()
    for k in sorted((k for k, u in enumerate(units) if is_single(u)), key=lambda k: -units[k]["n"]):
        (drop if any(b in keep and s > TWICE for b, s in units[k].get("same", ())) else keep).add(k)
    return drop


def unit_table(sorted_sessions, labels, boundaries, sort="main"):
    """Measures of every cluster of one sort (wd.SORTS; for the sorts other than the main one, only of clusters
    that pass the single unit criteria; responses are left out for clusters no variant uses): the four single unit criteria, layer, class, spontaneous rate, CW and BW curves,
    responder tests and velocity thresholds. Curves are arrays of seven velocities."""
    rows = []
    for i, r in sorted_sessions.items():
        lab = labels[i]
        step3 = lab["blocks"].get("step3")
        again = found_twice(r["units"][sort])
        for k, u in enumerate(r["units"][sort]):
            if sort != "main" and not is_single(u):
                continue
            pre, ev = u["pre"].astype(float), u["ev"] / EVOKED
            d = {k: u[k] for k in ("session", "ch", "n", "rate", "t2p", "ptp", "snr", "viol", "unstable", "missed", "small", "spont", "spont3")}
            d.update(condition=lab["condition"], cw=lab["cw"] if step3 is not None else 0, wave=u["wave"],
                     depth=u["ch"] - boundaries[i], cw_p=np.nan, bw=0, bw_rate=0, any=None,
                     cw_thr=np.nan, bw_thr=np.nan)
            d["again"] = k in again
            d["single"] = is_single(u) and not d["again"]
            if sort == "main":
                d["acg"] = u["acg"]
            if step3 is not None and u["viol"] < 1.5 and u["unstable"] < 10 and u["small"] < 3:
                w, v = step3[:, 0].astype(int), np.abs(step3[:, 1][:, None] - VOLTS).argmin(1)
                own = ev - pre                                       # trial by trial [criterion, VRC]
                near = (u["ev"] - u["pre50"].astype(float)) / EVOKED  # the code's 50 ms window
                curve = lambda x, k: np.array([x[(w == k) & (v == j)].mean() for j in range(7)])
                rest = counted(pre)
                p = np.array([greater(ev[(w == k) & (v == 6)], rest) for k in range(1, 10)])
                mean = np.array([ev[(w == k) & (v == 6)].mean() for k in range(1, 10)])
                d["any"] = bool((p < P_RESPONDER).any())
                if d["any"]:
                    d["bw"] = int(p.argmin()) + 1                    # the most significant response [criterion]
                    top = np.flatnonzero(mean == mean.max()) + 1     # BW_VRC_for_unit.m: highest mean, ties to the day's BW
                    d["bw_rate"] = int(lab["bw"] if lab["bw"] in top else top[0])
                    d["bw_vrc"], d["bw_vrc_rate"] = curve(own, d["bw"]), curve(own, d["bw_rate"])
                def threshold(k):
                    q = [greater(ev[(w == k) & (v == j)], rest) for j in range(7)]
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
    t["L56"] = in_l56(t.depth)
    t["RS"], t["FS"] = t.t2p > RS_MS, t.t2p < RS_MS
    return t


def in_l56(depth):
    return (depth > 0) & (depth <= L56_CHANNELS)


def relayer(t, boundaries):
    """The table with L5/6 taken from other boundaries."""
    depth = t.ch - t.session.map(boundaries)
    return t.assign(depth=depth, L56=in_l56(depth))


# --- tests -----------------------------------------------------------------------------------------------

ERRORS = {"own": "each condition's own variance at each velocity", "velocity": "one variance per velocity",
          "pooled": "one variance over all velocities"}


def comparisons(d, v1, v2, n1, n2):
    """Tukey's comparison of two conditions at each velocity, from the differences `d` and the variances of the two
    conditions, for each error term in ERRORS and for a family of the two conditions (within velocity) or of all
    condition by velocity cells: {(error, family): p}. With each condition's own variance this is the Games-Howell
    form, which for two groups is Welch's t test."""
    d, v1, v2, q = np.abs(d), np.asarray(v1, float), np.asarray(v2, float), len(d)
    a, b, h = v1 / n1, v2 / n2, .5 * (1 / n1 + 1 / n2)
    one = (v1 * (n1 - 1) + v2 * (n2 - 1)) / (n1 + n2 - 2)
    with np.errstate(divide="ignore", invalid="ignore"):
        terms = {"own": (np.sqrt((a + b) / 2), (a + b) ** 2 / (a ** 2 / (n1 - 1) + b ** 2 / (n2 - 1))),
                 "velocity": (np.sqrt(one * h), n1 + n2 - 2), "pooled": (np.sqrt(one.mean() * h), q * (n1 + n2 - 2))}
        return _Lazy({e: (np.nan_to_num(d / se), np.nan_to_num(df, nan=1.), 2 * q) for e, (se, df) in terms.items()})


class _Lazy(dict):
    """p values of `comparisons`, computed when first asked for. The studentized range of two groups is the square
    root of 2 times |t|, so that family needs no numerical integral."""

    def __init__(self, terms):
        super().__init__()
        self.terms = terms

    def __missing__(self, key):
        stat, df, cells = self.terms[key[0]]
        self[key] = 2 * t_dist.sf(stat / np.sqrt(2), df) if key[1] == "within velocity" else studentized_range.sf(stat, cells, df)
        return self[key]

    def items(self):
        return [((e, f), self[e, f]) for e in self.terms for f in ("within velocity", "all cells")]


def vrc_test(A, B):
    """VRC TEST: two-way mixed ANOVA (condition between units, velocity within) and Tukey's comparison of the two
    conditions at each velocity (`comparisons`). A, B: (units, 7)."""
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
    return dict(n=tuple(int(k) for k in n), diff=d, F_c=F_c, p_c=f_dist.sf(F_c, 1, N - 2), F_i=F_i,
                p_i=f_dist.sf(F_i, q - 1, (N - 2) * (q - 1)), mean=cell, tukey=comparisons(d, A.var(0, ddof=1), B.var(0, ddof=1), *n),
                sem=np.array([A.std(0, ddof=1), B.std(0, ddof=1)]) / np.sqrt(n)[:, None])


# The paper's own velocity response curves, units and asterisks, read from the vector drawings of Figures 2 to 5
# (PDF pages 21 to 24): units, means (Hz) and s.e.m. at the six velocities above 0. None where the marker hides the
# bar. They serve only to find which form of Tukey's comparison gives the asterisks the paper prints.
PAPER_CURVES = {
    ("P16 WT", "all"): (49, [4.44, 6.76, 9.4, 8.47, 10.14, 11.07], [0.74, 0.93, 1.0, 0.91, 1.19, 1.1]),
    ("P16 WT WD", "all"): (87, [7.11, 10.03, 13.15, 16.08, 15.92, 16.08], [0.69, 0.93, 0.93, 0.95, 1.02, 0.95]),
    ("P16 KO", "all"): (119, [1.84, 3.71, 5.46, 5.76, 5.87, 7.43], [None, None, 0.61, 0.61, 0.61, 0.69]),
    ("P16 KO WD", "all"): (45, [3.36, 7.37, 9.03, 10.2, 10.51, 10.79], [0.78, 1.21, 1.34, 1.39, 1.26, 1.47]),
    ("P21 WT", "all"): (81, [3.51, 5.59, 7.0, 7.3, 8.8, 9.36], [0.74, 1.06, 1.06, 1.0, 1.17, 1.23]),
    ("P21 WT WD", "all"): (47, [4.42, 8.41, 10.64, 10.6, 11.48, 13.63], [1.06, 1.26, 1.32, 1.32, 1.52, 1.62]),
    ("P21 KO", "all"): (71, [0.89, 2.73, 3.94, 6.63, 8.93, 9.77], [None, 0.56, 0.58, 0.93, 1.19, 1.17]),
    ("P21 KO WD", "all"): (91, [1.71, 3.99, 7.13, 9.9, 11.92, 12.76], [None, 0.61, 0.87, 1.1, 1.21, 1.34]),
    ("P16 WT", "responsive"): (23, [6.04, 10.05, 13.21, 12.34, 14.4, 16.59], [1.3, 1.33, 1.33, 1.16, 1.74, 1.28]),
    ("P16 WT WD", "responsive"): (69, [8.33, 11.74, 15.34, 18.57, 18.26, 18.77], [0.77, 1.04, 0.97, 0.89, 1.06, 0.94]),
    ("P16 KO", "responsive"): (40, [4.08, 8.6, 12.03, 12.0, 12.51, 15.94], [1.01, 1.09, 1.09, 1.09, 1.04, 1.06]),
    ("P16 KO WD", "responsive"): (22, [6.13, 13.04, 15.41, 16.93, 16.69, 18.5], [1.3, 1.74, 1.88, 1.98, 1.64, 1.86]),
    ("P21 WT", "responsive"): (24, [8.88, 15.44, 17.54, 18.21, 21.0, 22.73], [1.96, 2.56, 2.2, 1.68, 2.22, 2.27]),
    ("P21 WT WD", "responsive"): (27, [7.82, 12.71, 16.06, 16.14, 17.9, 20.69], [1.52, 1.73, 1.55, 1.55, 1.7, 1.81]),
    ("P21 KO", "responsive"): (27, [1.76, 4.7, 8.21, 14.13, 18.13, 19.91], [None, 1.16, 1.01, 1.37, 1.86, 1.45]),
    ("P21 KO WD", "responsive"): (42, [2.02, 6.66, 12.4, 18.52, 21.31, 23.79], [None, 1.03, 1.39, 1.39, 1.5, 1.65]),
}
PAPER_MARKS = {      # asterisks at 65, 195, 326, 456, 587 and 797 deg/s
    "2B": ("P16 WT", "P16 KO", "all", [2, 2, 2, 1, 2, 2]),
    "2C": ("P16 WT", "P16 KO", "responsive", [0, 0, 0, 0, 0, 0]),
    "3B": ("P16 WT", "P16 WT WD", "all", [1, 1, 2, 4, 3, 3]),
    "3C": ("P16 WT", "P16 WT WD", "responsive", [0, 0, 0, 4, 0, 0]),
    "3F": ("P16 KO", "P16 KO WD", "all", [0, 2, 1, 2, 2, 1]),
    "3G": ("P16 KO", "P16 KO WD", "responsive", [0, 1, 0, 1, 1, 0]),
    "4B": ("P21 WT", "P21 KO", "all", [2, 1, 1, 0, 0, 0]),
    "4C": ("P21 WT", "P21 KO", "responsive", [2, 3, 3, 0, 0, 0]),
    "5B": ("P21 WT", "P21 WT WD", "all", [0, 0, 1, 0, 0, 1]),
    "5C": ("P21 WT", "P21 WT WD", "responsive", [0, 0, 0, 0, 0, 0]),
    "5F": ("P21 KO", "P21 KO WD", "all", [0, 0, 2, 1, 0, 0]),
    "5G": ("P21 KO", "P21 KO WD", "responsive", [0, 0, 1, 1, 0, 0]),
}
HIDDEN = .45                # Hz, about the radius of a marker, for the bars that cannot be seen


def paper_comparisons(hidden=HIDDEN):
    """How many of the paper's 72 printed marks each form of the comparison gives from the paper's own curves:
    {(error, family): (same number of asterisks, same side of p = 0.05)}, and the p values by panel. At 0 deg/s,
    which has no visible bar, the pooled error takes `hidden`."""
    hit, p = {}, {}
    for panel, (a, b, which, marks) in PAPER_MARKS.items():
        (n1, m1, s1), (n2, m2, s2) = PAPER_CURVES[a, which], PAPER_CURVES[b, which]
        v1, v2 = (np.array([hidden] + [hidden if x is None else x for x in s]) ** 2 * n for s, n in ((s1, n1), (s2, n2)))
        p[panel] = {k: v[1:] for k, v in comparisons(np.r_[0, np.subtract(m2, m1)], v1, v2, n1, n2).items()}
        for k, v in p[panel].items():
            stars = (v[:, None] < np.array([.05, .01, .001, .0001])).sum(1)
            x, y = hit.get(k, (0, 0))
            hit[k] = x + int((stars == marks).sum()), y + int(((stars > 0) == (np.array(marks) > 0)).sum())
    return hit, p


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
    """Applies each criterion to a table of units. `single` is the table's selected units. `signed`: a significant
    main effect counts for a claimed difference only when the mean difference has the claimed direction. The criteria
    do not say this [assumption]; the variant without it counts a main effect in either direction."""

    def __init__(self, units, rs_from=RS_MS, window="cw_vrc", error="own", bw="bw_vrc", signed=True, spont="spont"):
        self.u, self.rs, self.window, self.error, self.bwc = units[units.single & units.L56], rs_from, window, error, bw
        self.signed, self.rate = signed, spont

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
        return {(term, fam): rule(t[p] < ALPHA, t["tukey"][self.error, fam] < ALPHA, t["diff"], t)
                for term, p in (("main effect", "p_c"), ("interaction", "p_i"))
                for fam in ("within velocity", "all cells")}

    def rule_differ(self, sign):
        def f(anova, sig, d, t):
            s, w = sig[1:] & (np.sign(d[1:]) == sign), sig[1:] & (np.sign(d[1:]) == -sign)
            tukey = s.any() and not w.any()
            anova = anova and (np.sign(d[1:].mean()) == sign or not self.signed)
            return R if anova and tukey else P_ if anova or tukey else N_
        return f

    def rule_all_six(self, anova, sig, d, t):
        k = int((sig[1:] & (d[1:] > 0)).sum())
        anova = anova and (d[1:].mean() > 0 or not self.signed)
        return R if anova and k == 6 else P_ if anova or k == 6 else N_

    @staticmethod
    def rule_low(anova, sig, d, t):
        low, fast = (sig[LOW] & (d[LOW] < 0)).any(), (sig[FAST]).any()
        lower_fast = (sig[FAST] & (d[FAST] < 0)).any()
        if anova and low and not fast:
            return R
        return P_ if (low and (lower_fast or not anova)) or (anova and not low) else N_

    def rule_absent(self, t, family="within velocity"):
        if t["p_c"] < ALPHA:
            return N_
        return P_ if (t["tukey"][self.error, family] < ALPHA).any() else R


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
        o = j.rule_absent(t)
        return o, {"main effect, within velocity": o, "main effect, all cells": j.rule_absent(t, "all cells")}, t
    if kind == "lower ns":
        low = (t["diff"][1:] < 0).all()
        f = lambda fam: (R if t["p_c"] >= ALPHA and not (t["tukey"][j.error, fam] < ALPHA).any() else P_) if low else N_
        return f("within velocity"), {fam: f(fam) for fam in ("within velocity", "all cells")}, t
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
    x, y = j.cells(a)[j.rate].dropna(), j.cells(b)[j.rate].dropna()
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
    if min(n1, n2) < 3:
        return X_, None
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
            sig, d = t["tukey"][j.error, "within velocity"] < ALPHA, t["diff"]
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
    out = dict(mean=m, sd=s, weight=w, loglik=float(g.score(np.asarray(t2p)[:, None]) * len(t2p)))
    for name, k in (("unit area", (1, 1)), ("weighted", w)):
        a, b = (k[i] * norm.pdf(x, m[i], s[i]) for i in (0, 1))
        inside = np.flatnonzero((x[:-1] > m[0]) & (x[:-1] < m[1]) & (np.diff(np.sign(a - b)) != 0))
        out[name] = (x[inside[0]] if len(inside) else np.nan, np.minimum(a, b).sum() * (x[1] - x[0]) * 100)
    return out


def judge_mixture(t2p, extra=0):
    """Figure 1C: boundary within 0.072 of 0.72 ms and overlap within 2.5 points of 10%, both under one reading of the
    curves (unit area, weighted), or one of the two [criterion]."""
    m = mixture(t2p, seed("fig1c-rs-fs-boundary", extra))
    near = [(abs(m[k][0] - .72) <= .072, abs(m[k][1] - 10) <= 2.5) for k in ("unit area", "weighted")]
    return R if any(a and b for a, b in near) else P_ if any(a or b for a, b in near) else N_, m


OVERLAP_CLAIMS = ("fig3d-wt-recruitment-p16", "fig3h-ko-recruitment-p16", "fig5d-wt-recruitment-p21", "fig5h-ko-recruitment-p21")


def judge_overlap(units):
    """The four comparisons of shares with RS units above 0.72 and above 0.80 ms. (outcome under reading (a), the same
    side of p = 0.05, which decides; outcome under (b), the same direction; the tests)."""
    d = {c: [judge_share(Judge(units, rs_from=x), c)[1] for x in (RS_MS, .80)] for c in OVERLAP_CLAIMS}
    side = sum((x["p"] < ALPHA) == (y["p"] < ALPHA) for x, y in d.values())
    way = sum(np.sign(x["z"]) == np.sign(y["z"]) for x, y in d.values())
    verdict = lambda k: R if k == 4 else P_ if k else N_
    return verdict(side), verdict(way), dict(tests=d, side=side, way=int(way))


# --- variants and printing ------------------------------------------------------------------------------

def variants(U, sorts, layers):
    """The same judgement under other choices, each changed alone. `sorts`: tables from the other sorts (wd.SORTS);
    `layers`: other L4 to L5a boundaries."""
    enough = (U.viol < 1.5) & (U.unstable < 10) & (U.small < 3) & ~U.again
    out = {
        "main": Judge(U),
        "code's missed-spike rule": Judge(U.assign(single=enough)),
        "missed spikes under 30%": Judge(U.assign(single=enough & (U.missed < 30))),
        "stricter isolation": Judge(U.assign(single=U.single & (U.viol < .5) & (U.snr > 12))),
        "cells found twice kept": Judge(U.assign(single=U.single | U.again)),
        "L5/6 40 um higher": Judge(U.assign(L56=in_l56(U.depth + 2))),
        "L5/6 40 um lower": Judge(U.assign(L56=in_l56(U.depth - 2))),
        **{k: Judge(relayer(U, b)) for k, b in layers.items()},
        **{k: Judge(t) for k, t in sorts.items()},
        "50 ms baseline (code)": Judge(U, window="cw_vrc50"),
        "one variance per velocity": Judge(U, error="velocity"),
        "one variance over all velocities": Judge(U, error="pooled"),
        "main effect in either direction": Judge(U, signed=False),
        "BW by highest rate": Judge(U, bw="bw_vrc_rate"),
        "spontaneous rate from step 3 only": Judge(U, spont="spont3"),
        "without the 3 re-timed mice": Judge(U[~U.session.isin(["240131", "240209", "240629"])]),
    }
    return out


COLORS = ("#257de0", "#eb6834")


def _others(table, claim):
    row = table.loc[claim]
    print("Outcome:", row["main"])
    print(f"Variants with another outcome (of {len(row) - 1}):", "; ".join(f"{k}: {v}" for k, v in row.items() if v != row["main"]) or "none")
    if "rounding" in table.attrs:
        show_rounding(row["main"], table.attrs["rounding"][claim])


def show_rounding(main, others):
    """Outcome of the sort of wd.ROUNDING, which differs from the main sort only by noise of the size of rounding."""
    print("The same sort with rounding noise added gives:", ", ".join(others), "(the same)" if set(others) == {main} else "(ANOTHER OUTCOME)")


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
                        "difference": t["diff"], "Tukey p, own variances": t["tukey"]["own", "within velocity"],
                        "all 14 cells": t["tukey"]["own", "all cells"], "one variance per velocity": t["tukey"]["velocity", "within velocity"],
                        "pooled variance": t["tukey"]["pooled", "within velocity"]}).round(4).to_string(index=False))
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
        g = j.cells(c).groupby("session")[j.rate].agg(["size", "median"])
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
