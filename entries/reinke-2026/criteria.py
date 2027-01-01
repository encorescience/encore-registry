"""The criteria of claims/reinke-2026.yaml as code, one function per tested claim.

Each function takes the participants' classes (segregation.classes) and a generator, and returns the
outcome the criterion gives, the values in the order of `expected`, and a line of details. Keeping them
as functions lets the notebook apply the same criterion under every reading of the open details.
EXPECTED holds the paper's values and tolerances, copied from the claims file. They are only compared
with what is measured.
"""
import numpy as np
import pandas as pd

from segregation import (AGG, PAT4, PAT8, binom18, chi_gof, chi_ind, count_table, exact_gof, holm, patterns,
                         six_label, stdres, typical, within)

EXPECTED = {
    "task-compliance": [
        ('median errors, words task', 2, 0.2),
        ('median errors, faces and emotional faces tasks', 1, 0.1),
    ],
    "fig1-typical-most-common": [
        ('typical lateralization, emotional faces task', 55.1, 5.51),
        ('typical lateralization, faces task', 63.3, 6.33),
        ('typical lateralization, words task', 74.5, 7.45),
    ],
    "fig1-emotional-faces-female-residuals": [
        ('typical, emotional faces, left-handed females', 28.6, 7.2),
        ('typical, emotional faces, mixed-handed females', 76.2, 7.62),
    ],
    "fig1-faces-mixed-male-residual": [
        ('typical, faces, mixed-handed males', 30.0, 10.0),
    ],
    "fig1-words-typical-two-groups": [
        ('typical, words, mixed-handed females', 90.5, 9.05),
        ('typical, words, right-handed males', 86.4, 8.64),
    ],
    "disc-atypical-majority-groups": [
        ('atypical, faces, mixed-handed males', 70.0, 10.0),
        ('atypical, emotional faces, mixed-handed males', 70.0, 10.0),
        ('atypical, emotional faces, left-handed females', 71.4, 7.2),
        ('atypical, emotional faces, left-handed males', 53.8, 7.75),
    ],
    "fig2-tfs-most-common": [
        ('participants with TFS', 36.7, 3.67),
    ],
    "fig2-pattern-distribution": [
        ('faces and emotional faces reversed (all left)', 26.5, 2.65),
        ('language reversed (all right)', 14.3, 1.43),
        ('emotional faces reversed', 9.2, 1.08),
        ('rTFS', 6.1, 1.08),
        ('language and emotional faces reversed', 3.1, 1.08),
        ('faces and language reversed', 2.0, 1.08),
        ('faces reversed', 2.0, 1.08),
    ],
    "fig2-rtfs-not-rarest": [
        ('participants with rTFS', 6.1, 1.08),
    ],
    "fig2-two-reversals-not-rarer": [
        ('participants with 1rFS', 25.5, 2.55),
        ('participants with 2rFS', 31.6, 3.16),
    ],
    "disc-language-faces-same-hemisphere": [
        ('language and faces in the same hemisphere', 45.9, 4.59),
    ],
    "disc-faces-emotional-faces-same-hemisphere": [
        ('faces and emotional faces in the same hemisphere', 83.6, 8.36),
        ('faces and emotional faces in different hemispheres', 16.3, 1.63),
    ],
    "disc-emotional-faces-left": [
        ('emotional faces lateralized to the left', 44.9, 4.49),
    ],
    "fig3-tfs-share-two-handedness": [
        ('TFS, right-handers (EHI above 0)', 42.6, 4.26),
        ('TFS, left-handers (EHI 0 or below)', 29.5, 2.95),
    ],
    "fig4-tfs-share-three-handedness": [
        ('TFS, right-handers', 40.0, 4.0),
        ('TFS, mixed-handers', 48.4, 4.84),
        ('TFS, left-handers', 18.5, 3.76),
    ],
    "fig4-rtfs-least-common": [
        ('rTFS, right-handers', 2.5, 2.5),
        ('2rFS, left-handers', 40.7, 4.07),
    ],
    "disc-right-handers-model-order": [
        ('TFS, right-handers', 40, 4.0),
        ('1rFS, right-handers', 30, 3.0),
        ('2rFS, right-handers', 27.5, 2.75),
        ('rTFS, right-handers', 2.5, 2.5),
    ],
    "fig5-shares-by-sex": [
        ('TFS, females', 41.5, 4.15),
        ('TFS, males', 31.1, 3.11),
        ('rTFS, females', 5.7, 1.94),
        ('rTFS, males', 6.7, 2.28),
    ],
    "fig6-mixed-females-tfs": [
        ('TFS, mixed-handed females', 66.7, 6.67),
        ('1rFS, mixed-handed females', 9.5, 4.82),
    ],
    "fig6-males-tfs-by-handedness": [
        ('TFS, right-handed males', 50.0, 5.0),
        ('TFS, left-handed males', 15.4, 7.75),
        ('TFS, mixed-handed males', 10.0, 10.0),
    ],
    "fig6-males-2rfs-most-common": [
        ('2rFS, left-handed males', 46.2, 7.75),
        ('2rFS, mixed-handed males', 50.0, 10.0),
    ],
    "fig7-males-2rfs-left-crowding": [
        ('faces and emotional faces reversed, left-handed males', 30.8, 7.75),
        ('language and faces reversed, left-handed males', 7.7, 7.75),
        ('emotional faces and language reversed, left-handed males', 7.7, 7.75),
    ],
    "fig7-females-2rfs-left-crowding": [
        ('faces and language reversed, right-handed females', 5.6, 5.61),
        ('emotional faces and language reversed, left-handed females', 14.3, 7.2),
    ],
    "fig7-language-reversal-most-common-1rfs": [
        ('language reversed, right-handed males', 9.1, 4.6),
        ('language reversed, mixed-handed males', 20, 10.0),
        ('language reversed, left-handed males', 23.1, 7.75),
        ('language reversed, right-handed females', 27, 6.39),
        ('language reversed, mixed-handed females', 4.8, 4.82),
        ('language reversed, left-handed females', 7.1, 7.2),
    ],
    "fig7-females-eight-patterns-residuals": [
        ('emotional faces and language reversed, left-handed females', 14.3, 7.2),
        ('TFS, mixed-handed females', 66.7, 6.67),
        ('language reversed, right-handed females', 27.8, 5.61),
    ],
    "supa-p1-right-handers-right": [
        ('right-lateralized P1, emotional faces, right-handed females', 83.3, 8.33),
        ('right-lateralized P1, faces, right-handed females', 83.3, 8.33),
        ('right-lateralized P1, words, right-handed females', 66.7, 6.67),
        ('right-lateralized P1, emotional faces, right-handed males', 77.3, 7.73),
        ('right-lateralized P1, faces, right-handed males', 81.8, 8.18),
        ('right-lateralized P1, words, right-handed males', 59.1, 5.91),
    ],
    "supa-p1-mixed-females-emotional-faces": [
        ('right-lateralized P1, emotional faces, mixed-handed females', 85.7, 8.57),
    ],
    "supa-p1-pattern-distribution": [
        ('P1, all right', 39.8, 3.98),
        ('P1, words left, faces and emotional faces right', 23.5, 2.35),
        ('P1, all left', 12.2, 1.22),
        ('P1, words right, faces and emotional faces left', 10.2, 1.08),
        ('P1, words and faces left, emotional faces right', 5.1, 1.08),
        ('P1, words and emotional faces left, faces right', 5.1, 1.08),
        ('P1, words and faces right, emotional faces left', 3.1, 1.08),
        ('P1, words and emotional faces right, faces left', 1.0, 1.08),
    ],
    "supa-p1-males-all-right": [
        ('P1 all left, mixed-handed males', 40.0, 10.0),
        ('P1 all right, right-handed males', 50, 5.0),
        ('P1 all right, left-handed males', 7.7, 7.75),
    ],
    "supb-p2p-words-no-lateralization": [
        ('typical, words, peak-to-peak, right-handed males', 50, 5.0),
        ('typical, words, peak-to-peak, left-handed females', 71.4, 7.2),
    ],
    "supb-p2p-pattern-distribution": [
        ('language reversed', 29.6, 2.96),
        ('faces and emotional faces reversed', 22.4, 2.24),
        ('TFS', 21.4, 2.14),
        ('rTFS', 10.2, 1.08),
        ('faces and language reversed', 1.0, 1.08),
        ('faces reversed', 3.1, 1.08),
        ('emotional faces and language reversed', 3.1, 1.08),
    ],
    "supb-mean-faces-reversal": [
        ('typical, emotional faces, main measure, right-handed males', 63.6, 6.36),
        ('typical, faces, main measure, right-handed males', 68.2, 6.82),
        ('typical, emotional faces, mean amplitude, right-handed males', 31.8, 4.6),
        ('typical, faces, mean amplitude, right-handed males', 32.8, 5.6),
    ],
    "supb-mean-mixed-males-unchanged": [
        ('atypical, emotional faces, main measure, mixed-handed males', 70, 10.0),
        ('atypical, faces, main measure, mixed-handed males', 70, 10.0),
        ('atypical, emotional faces, mean amplitude, mixed-handed males', 80, 10.0),
        ('atypical, faces, mean amplitude, mixed-handed males', 70, 10.0),
        ('atypical, emotional faces, main measure, left-handed males', 53.8, 7.75),
        ('atypical, faces, main measure, left-handed males', 38.5, 7.75),
        ('atypical, emotional faces, mean amplitude, left-handed males', 61.5, 7.75),
        ('atypical, faces, mean amplitude, left-handed males', 38.5, 7.75),
    ],
    "supb-mean-pattern-distribution": [
        ('faces and emotional faces reversed', 51.0, 5.1),
        ('TFS', 14.3, 1.43),
        ('language reversed', 11.2, 1.12),
        ('rTFS', 8.2, 1.08),
        ('emotional faces and language reversed', 5.1, 1.08),
        ('faces reversed', 5.1, 1.08),
        ('faces and language reversed', 1.0, 1.08),
    ],
}

R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
CRITERIA = {}


def claim(name):
    def wrap(f):
        CRITERIA[name] = f
        return f
    return wrap


def inside(name, vals):
    return [abs(v - e) <= t + 1e-9 for v, (_, e, t) in zip(vals, EXPECTED[name], strict=True)]


def judge(name, vals, conds):
    """All parts hold: reproduced. Some: partially. None: not reproduced."""
    a = inside(name, vals) + [bool(c) for c in conds]
    txt = f"values within tolerance {sum(inside(name, vals))}/{len(vals)}; conditions {[bool(c) for c in conds]}"
    return (R if all(a) else P if any(a) else N), vals, txt


def pct(mask):
    return 100 * float(np.mean(mask))


def grp(D, sex=None, g=None):
    m = pd.Series(True, D.index)
    if sex:
        m &= D.sex == sex
    if g:
        m &= D.g3 == g
    return m


def share(s, m, *names):
    return 100 * float(s[m].isin(names).mean())


# ---------------------------------------------------------------- Figure 1
@claim("fig1-typical-most-common")
def _(D, rng):
    T = typical(D)
    v = [pct(T[t]) for t in ("emotions", "faces", "words")]
    return judge("fig1-typical-most-common", v, [min(v) > 50])


def six_by_typical(D, task, which="main"):
    return count_table(D, six_label(D), typical(D, which)[task], [True, False])


@claim("fig1-no-group-difference")
def _(D, rng):
    r = {t: chi_ind(six_by_typical(D, t), rng) for t in ("emotions", "faces", "words")}
    p = holm([x["p"] for x in r.values()])
    txt = "; ".join(f"{t} X2={x['x2']:.2f} p_adj={q:.3f} V={x['V']:.2f}" for (t, x), q in zip(r.items(), p))
    return (R if min(p) >= 0.05 else N), [], txt


@claim("fig1-emotional-faces-female-residuals")
def _(D, rng):
    n = "fig1-emotional-faces-female-residuals"
    T, z = typical(D).emotions, stdres(six_by_typical(D, "emotions"))[True]
    o, v, t = judge(n, [pct(T[grp(D, "F", "L")]), pct(T[grp(D, "F", "M")])], [z["FL"] < -2, z["FM"] > 2])
    return o, v, t + f"; residuals FL {z['FL']:.2f}, FM {z['FM']:.2f}"


@claim("fig1-faces-mixed-male-residual")
def _(D, rng):
    T, z = typical(D).faces, stdres(six_by_typical(D, "faces"))[True]
    o, v, t = judge("fig1-faces-mixed-male-residual", [pct(T[grp(D, "M", "M")])],
                    [z["MM"] < -2, z.drop("MM").abs().max() <= 2])
    return o, v, t + "; residuals " + ", ".join(f"{k} {x:.2f}" for k, x in z.items())


@claim("fig1-words-no-residual")
def _(D, rng):
    z = stdres(six_by_typical(D, "words"))[True]
    return (R if z.abs().max() <= 2 else N), [], "residuals " + ", ".join(f"{k} {x:.2f}" for k, x in z.items())


@claim("fig1-words-typical-two-groups")
def _(D, rng):
    b = binom18(typical(D), six_label(D)).loc["words"]
    o, v, t = judge("fig1-words-typical-two-groups", [b.share["FM"], b.share["MR"]],
                    [b.p_adj[g] < 0.05 and b.share[g] > 50 for g in ("FM", "MR")])
    return o, v, t + f"; p_adj FM {b.p_adj['FM']:.4f}, MR {b.p_adj['MR']:.4f}"


@claim("fig1-no-other-group-above-chance")
def _(D, rng):
    b = binom18(typical(D), six_label(D)).drop([("words", "FM"), ("words", "MR")])
    i = b.p_adj.idxmin()
    return (R if b.p_adj.min() >= 0.05 else N), [], (
        f"smallest p_adj {b.p_adj.min():.3f} at {i}; shares {b.share.min():.1f} to {b.share.max():.1f}%")


@claim("disc-atypical-majority-groups")
def _(D, rng):
    T = ~typical(D)
    v = [pct(T.faces[grp(D, "M", "M")]), pct(T.emotions[grp(D, "M", "M")]),
         pct(T.emotions[grp(D, "F", "L")]), pct(T.emotions[grp(D, "M", "L")])]
    return judge("disc-atypical-majority-groups", v, [x > 50 for x in v])


# ---------------------------------------------------------------- Figure 2 and Discussion
def shares8(D, which="main"):
    return 100 * patterns(D, which).value_counts(normalize=True).reindex(PAT8, fill_value=0)


@claim("fig2-tfs-most-common")
def _(D, rng):
    s = shares8(D)
    return judge("fig2-tfs-most-common", [s.TFS], [s.drop("TFS").max() < s.TFS])


@claim("fig2-pattern-distribution")
def _(D, rng):
    n, s = "fig2-pattern-distribution", shares8(D)
    v = [s[k] for k in ("faces+emotional", "language", "emotional", "rTFS", "emotional+language",
                        "faces+language", "faces")]
    k = sum(inside(n, v))
    return (R if k == 7 and s.min() > 0 else P if k >= 4 else N), v, f"{k} of 7 values within tolerance; {(s > 0).sum()} patterns occur"


@claim("fig2-crowding-common")
def _(D, rng):
    s = shares8(D)
    a, b = s["faces+emotional"], s["language"]
    ra, rb = [((s > x).sum() + 1, (s >= x).sum()) for x in (a, b)]
    ok = ra == (2, 2) and rb == (3, 3)
    return (R if ok else P if max(ra[1], rb[1]) <= 3 else N), [], (
        f"all left {a:.1f}% rank {ra[0]}, all right {b:.1f}% rank {rb[0]} (ties to {ra[1]}, {rb[1]})")


@claim("fig2-rtfs-not-rarest")
def _(D, rng):
    s = shares8(D)
    o, v, t = judge("fig2-rtfs-not-rarest", [s.rTFS], [s["faces+language"] < s.rTFS, s["emotional+language"] < s.rTFS])
    return o, v, t + f"; faces+language {s['faces+language']:.1f}%, emotional+language {s['emotional+language']:.1f}%"


@claim("fig2-two-reversals-not-rarer")
def _(D, rng):
    s = shares8(D)
    g = s.groupby(AGG).sum()
    rest = s.drop("TFS")
    top = rest[rest == rest.max()].index
    return judge("fig2-two-reversals-not-rarer", [g["1rFS"], g["2rFS"]],
                 [g["2rFS"] >= g["1rFS"], all(AGG[k] == "2rFS" for k in top)])


@claim("disc-language-faces-same-hemisphere")
def _(D, rng):
    n = "disc-language-faces-same-hemisphere"
    v = [pct(D.Wm == D.Fp)]
    return (R if all(inside(n, v)) else N), v, ""


@claim("disc-faces-emotional-faces-same-hemisphere")
def _(D, rng):
    v = [pct(D.Fp == D.Ep), pct(D.Fp != D.Ep)]
    return judge("disc-faces-emotional-faces-same-hemisphere", v, [])


@claim("disc-emotional-faces-left")
def _(D, rng):
    v = [pct(~D.Ep.astype(bool))]
    return (R if all(inside("disc-emotional-faces-left", v)) else N), v, ""


# ---------------------------------------------------------------- handedness and sex
def p4(D):
    return patterns(D).map(AGG)


def four(D, by):
    return count_table(D, by, p4(D), PAT4)


def absence(tab, rng):
    x = chi_ind(tab, rng)
    return x, f"X2={x['x2']:.2f} p={x['p']:.4f} V={x['V']:.2f}; largest |residual| {np.nanmax(stdres(tab).abs().values):.2f}"


@claim("fig3-two-handedness-no-difference")
def _(D, rng):
    t = four(D, D.g2)
    x, s = absence(t, rng)
    big = np.nanmax(stdres(t).abs().values) > 2
    return (N if x["p"] < 0.05 else P if big else R), [], s


@claim("fig3-tfs-share-two-handedness")
def _(D, rng):
    s = p4(D)
    v = [share(s, D.g2 == "R", "TFS"), share(s, D.g2 == "L", "TFS")]
    return judge("fig3-tfs-share-two-handedness", v, [v[0] > v[1]])


def omnibus_absent(m):
    def f(D, rng):
        k = p4(D)[m(D)].value_counts().reindex(PAT4, fill_value=0)
        x2, p = chi_gof(k.values, rng)
        return (R if p >= 0.05 else N), [], f"counts {k.to_dict()} X2={x2:.2f} p={p:.4f} (exact {exact_gof(k):.4f})"
    return f


CRITERIA["table1-left-no-pattern-difference"] = omnibus_absent(lambda D: D.g2 == "L")
CRITERIA["table2-left-no-pattern-difference"] = omnibus_absent(lambda D: D.g3 == "L")


def within_text(k, x2, p, pp):
    return f"counts {k.to_dict()} X2={x2:.2f} p={p:.4f} (exact {exact_gof(k):.4f}); p_adj " + ", ".join(f"{a}/{b} {q:.3f}" for (a, b), q in pp.items())


def pattern_test(m, need, forbid_rest):
    """Omnibus significant; each pair (more, less) in `need` significant in that direction; with
    `forbid_rest`, no other pair significant (or, given a list, none of those)."""
    def f(D, rng):
        k = p4(D)[m(D)].value_counts().reindex(PAT4, fill_value=0)
        x2, p, pp = within(k, rng)
        q = lambda a, b: pp.get((a, b), pp.get((b, a)))
        ok = [k[a] > k[b] and q(a, b) < 0.05 for a, b in need]
        rest = [v for (a, b), v in pp.items() if (a, b) not in need and (b, a) not in need]
        good = all(ok) and (not forbid_rest or all(v >= 0.05 for v in rest))
        return (N if p >= 0.05 else R if good else P), [], within_text(k, x2, p, pp)
    return f


RAREST = [("TFS", "rTFS"), ("1rFS", "rTFS"), ("2rFS", "rTFS")]


CRITERIA["table1-right-rtfs-rarer"] = pattern_test(lambda D: D.g2 == "R", RAREST, True)
CRITERIA["table2-right-rtfs-rarer"] = pattern_test(lambda D: D.g3 == "R", RAREST, True)
CRITERIA["table2-mixed-tfs-over-rtfs"] = pattern_test(lambda D: D.g3 == "M", RAREST[:1], True)


@claim("fig4-three-handedness-no-difference")
def _(D, rng):
    x, s = absence(four(D, D.g3), rng)
    return (R if x["p"] >= 0.05 else N), [], s


@claim("fig4-tfs-share-three-handedness")
def _(D, rng):
    s, z = p4(D), stdres(four(D, D.g3))
    o, v, t = judge("fig4-tfs-share-three-handedness", [share(s, D.g3 == g, "TFS") for g in "RML"], [z.loc["L", "TFS"] < -2])
    return o, v, t + f"; residual of TFS in left-handers {z.loc['L', 'TFS']:.2f}"


def rarest(tab, k="rTFS"):
    return [tab.loc[g, k] < tab.loc[g].drop(k).min() for g in tab.index]


@claim("fig4-rtfs-least-common")
def _(D, rng):
    s, t4 = p4(D), four(D, D.g3)
    o, v, t = judge("fig4-rtfs-least-common", [share(s, D.g3 == "R", "rTFS"), share(s, D.g3 == "L", "2rFS")], rarest(t4))
    return o, v, t + f" (rarest in {list(t4.index)})"


@claim("disc-right-handers-model-order")
def _(D, rng):
    s = p4(D)
    v = [share(s, D.g3 == "R", k) for k in PAT4]
    a = [share(s, D.g3 != "", k) for k in PAT4]
    dec = lambda x: all(i > j for i, j in zip(x, x[1:]))
    o, v, t = judge("disc-right-handers-model-order", v, [dec(v), not dec(a)])
    return o, v, t + "; whole sample " + ", ".join(f"{k} {x:.1f}%" for k, x in zip(PAT4, a))


@claim("fig5-sex-no-difference")
def _(D, rng):
    x, s = absence(four(D, D.sex), rng)
    return (R if x["p"] >= 0.05 else N), [], s


@claim("fig5-shares-by-sex")
def _(D, rng):
    s = p4(D)
    v = [share(s, D.sex == g, k) for k in ("TFS", "rTFS") for g in "FM"]
    return judge("fig5-shares-by-sex", v, [v[0] > v[1], *rarest(four(D, D.sex))])


CRITERIA["table3-females-pattern-difference"] = pattern_test(lambda D: D.sex == "F", [RAREST[0], RAREST[2]], False)
CRITERIA["table3-males-pattern-difference"] = pattern_test(lambda D: D.sex == "M", RAREST[2:], True)


def one_sex(sex, cols, present):
    def f(D, rng):
        d = D[D.sex == sex]
        s = patterns(d) if cols is PAT8 else p4(d)
        t = count_table(d, d.g3, s, cols)
        x, txt = absence(t.loc[:, t.sum() > 0], rng)
        if cols is PAT8:
            txt += f"; residual of TFS in right-handers {stdres(t).loc['R', 'TFS']:.2f}"
        return (R if (x["p"] < 0.05) == present else N), [], txt
    return f


CRITERIA["fig6-males-handedness-no-difference"] = one_sex("M", PAT4, False)
CRITERIA["fig6-females-handedness-difference"] = one_sex("F", PAT4, True)
CRITERIA["fig7-males-eight-patterns-no-difference"] = one_sex("M", PAT8, False)
CRITERIA["fig7-females-eight-patterns-difference"] = one_sex("F", PAT8, True)


@claim("fig6-mixed-females-tfs")
def _(D, rng):
    d = D[D.sex == "F"]
    s, z = p4(d), stdres(four(d, d.g3))
    o, v, t = judge("fig6-mixed-females-tfs", [share(s, d.g3 == "M", "TFS"), share(s, d.g3 == "M", "1rFS")],
                    [z.loc["M", "TFS"] > 2, z.loc["M", "1rFS"] < -2])
    return o, v, t + f"; residuals TFS {z.loc['M', 'TFS']:.2f}, 1rFS {z.loc['M', '1rFS']:.2f}"


@claim("fig6-males-tfs-by-handedness")
def _(D, rng):
    d = D[D.sex == "M"]
    s, z = p4(d), stdres(four(d, d.g3))
    o, v, t = judge("fig6-males-tfs-by-handedness", [share(s, d.g3 == g, "TFS") for g in "RLM"], [z.loc["R", "TFS"] > 2])
    return o, v, t + f"; residual of TFS in right-handers {z.loc['R', 'TFS']:.2f}"


@claim("fig6-males-2rfs-most-common")
def _(D, rng):
    d = D[D.sex == "M"]
    s, t4 = p4(d), four(d, d.g3)
    top = [t4.loc[g, "2rFS"] > t4.loc[g].drop("2rFS").max() for g in "LM"]
    return judge("fig6-males-2rfs-most-common", [share(s, d.g3 == g, "2rFS") for g in "LM"], top)


six = lambda sex, g: (lambda D: grp(D, sex, g))
CRITERIA["table4-right-males-tfs-over-rtfs"] = pattern_test(six("M", "R"), RAREST[:1], False)
CRITERIA["table4-mixed-females-tfs-over-rtfs"] = pattern_test(six("F", "M"), RAREST[:1], False)


@claim("table4-other-groups-no-pattern-difference")
def _(D, rng):
    s, out, ps = p4(D), [], []
    for a, b in (("M", "L"), ("M", "M"), ("F", "R"), ("F", "L")):
        k = s[grp(D, a, b)].value_counts().reindex(PAT4, fill_value=0)
        x2, p = chi_gof(k.values, rng)
        ps.append(p)
        out.append(f"{a}{b} {list(k)} X2={x2:.2f} p={p:.3f} (exact {exact_gof(k):.3f})")
    return (R if min(ps) >= 0.05 else N), [], "; ".join(out)


# ---------------------------------------------------------------- Figure 7
TWO = ["faces+emotional", "faces+language", "emotional+language"]
ONE = ["language", "faces", "emotional"]


@claim("fig7-males-2rfs-left-crowding")
def _(D, rng):
    d = D[D.sex == "M"]
    s, t = patterns(d), count_table(d, d.g3, patterns(d), PAT8)
    v = [share(s, d.g3 == "L", k) for k in TWO]
    c = [min(v) > 0 and v[0] > max(v[1:]), t.loc[["R", "M"], TWO[1:]].values.sum() == 0]
    o, v, x = judge("fig7-males-2rfs-left-crowding", v, c)
    return o, v, x + f"; other two 2rFS patterns in right- and mixed-handed males {t.loc[['R', 'M'], TWO[1:]].values.sum()}"


@claim("fig7-females-2rfs-left-crowding")
def _(D, rng):
    d = D[D.sex == "F"]
    s, t = patterns(d), count_table(d, d.g3, patterns(d), PAT8)
    v = [share(s, d.g3 == "R", TWO[1]), share(s, d.g3 == "L", TWO[2])]
    only = lambda k, g: t.loc[g, k] > 0 and t[k].drop(g).sum() == 0
    c = [t[TWO[0]].sum() > t[TWO[1:]].sum().max(), t[TWO[0]].min() > 0, only(TWO[1], "R"), only(TWO[2], "L")]
    o, v, x = judge("fig7-females-2rfs-left-crowding", v, c)
    return o, v, x + "; counts L/M/R " + ", ".join(f"{k} {list(t[k])}" for k in TWO)


@claim("fig7-language-reversal-most-common-1rfs")
def _(D, rng):
    s = patterns(D)
    v = [share(s, grp(D, a, b), "language") for a, b in (("M", "R"), ("M", "M"), ("M", "L"), ("F", "R"), ("F", "M"), ("F", "L"))]
    c, txt = [], []
    for g in "MF":
        k = s[D.sex == g].value_counts().reindex(ONE, fill_value=0)
        c.append(k.language > k.drop("language").max())
        txt.append(f"{g} {k.to_dict()}")
    o, v, x = judge("fig7-language-reversal-most-common-1rfs", v, c)
    return o, v, x + "; " + "; ".join(txt)


@claim("fig7-females-eight-patterns-residuals")
def _(D, rng):
    d = D[D.sex == "F"]
    s = patterns(d)
    z = stdres(count_table(d, d.g3, s, PAT8)).fillna(0)
    ks = [("L", "emotional+language"), ("M", "TFS"), ("R", "language")]
    o, v, t = judge("fig7-females-eight-patterns-residuals", [share(s, d.g3 == g, k) for g, k in ks], [z.loc[g, k] > 2 for g, k in ks])
    return o, v, t + "; residuals " + ", ".join(f"{z.loc[g, k]:.2f}" for g, k in ks)


# ---------------------------------------------------------------- Supplement A, P1
def p1_right(D):
    return pd.DataFrame({"emotions": D.E1, "faces": D.F1, "words": D.W1}).astype(bool)


@claim("supa-p1-right-handers-right")
def _(D, rng):
    T = p1_right(D)
    v = [pct(T[t][grp(D, s, "R")]) for s in "FM" for t in T]
    return judge("supa-p1-right-handers-right", v, [min(v) > 50, v[2] < min(v[:2]), v[5] < min(v[3:5])])


@claim("supa-p1-mixed-females-emotional-faces")
def _(D, rng):
    n = "supa-p1-mixed-females-emotional-faces"
    b = binom18(p1_right(D), six_label(D))
    me = b.loc[("emotions", "FM")]
    rest = b.drop(("emotions", "FM"))
    v = [me.share]
    sig = me.p_adj < 0.05 and me.share > 50
    o = R if all(inside(n, v)) and sig and rest.p_adj.min() >= 0.05 else P if sig else N
    return o, v, f"p_adj {me.p_adj:.4f}; {(rest.p_adj < 0.05).sum()} other tests below 0.05, smallest {rest.p_adj.min():.3f} at {rest.p_adj.idxmin()}"


def dist(name, which, order, top, extra=lambda D, s: True, need=0):
    def f(D, rng):
        s = shares8(D, which)
        v = [s[k] for k in order]
        k, first = sum(inside(name, v)), s[top] > s.drop(top).max()
        o = R if k == len(v) and first else P if first and extra(D, s) and k >= need else N
        return o, v, f"{k} of {len(v)} values within tolerance; most common {s.idxmax()} {s.max():.1f}%"
    return f


LESS = lambda D, s: s.TFS < shares8(D).TFS
CRITERIA["supa-p1-pattern-distribution"] = dist(
    "supa-p1-pattern-distribution", "p1",
    ["language", "TFS", "faces+emotional", "rTFS", "faces", "emotional", "emotional+language", "faces+language"],
    "language", need=4)
CRITERIA["supb-p2p-pattern-distribution"] = dist(
    "supb-p2p-pattern-distribution", "p2p",
    ["language", "faces+emotional", "TFS", "rTFS", "faces+language", "faces", "emotional+language"], "language", LESS)
CRITERIA["supb-mean-pattern-distribution"] = dist(
    "supb-mean-pattern-distribution", "mean",
    ["faces+emotional", "TFS", "language", "rTFS", "emotional+language", "faces", "faces+language"], "faces+emotional", LESS)


@claim("supa-p1-handedness-no-difference")
def _(D, rng):
    ps, txt = [], []
    for g in "MF":
        d = D[D.sex == g]
        x, t = absence(count_table(d, d.g3, patterns(d, "p1"), PAT8).loc[:, lambda t: t.sum() > 0], rng)
        ps.append(x["p"])
        txt.append(f"{g} {t}")
    return (R if min(ps) >= 0.05 else N), [], "; ".join(txt)


@claim("supa-p1-males-all-right")
def _(D, rng):
    d = D[D.sex == "M"]
    s = patterns(d, "p1")
    z = stdres(count_table(d, d.g3, s, PAT8)).fillna(0)
    ks = [("M", "faces+emotional"), ("R", "language"), ("L", "language")]
    q = [z.loc[k] for k in ks]
    o, v, t = judge("supa-p1-males-all-right", [share(s, d.g3 == g, k) for g, k in ks], [q[0] > 2, q[1] > 2, q[2] < -2])
    return o, v, t + "; residuals " + ", ".join(f"{x:.2f}" for x in q)


# ---------------------------------------------------------------- Supplement B
@claim("supb-p2p-words-no-lateralization")
def _(D, rng):
    T, lab = typical(D, "p2p"), six_label(D)
    b = binom18(T, lab).loc["words"]
    x = [chi_ind(six_by_typical(D, t, "p2p"), rng) for t in ("words", "faces", "emotions")]
    q = holm([i["p"] for i in x])[0]
    o, v, t = judge("supb-p2p-words-no-lateralization", [b.share["MR"], b.share["FL"]], [b.p_adj.min() >= 0.05, q >= 0.05])
    return o, v, t + f"; smallest binomial p_adj {b.p_adj.min():.3f}; X2={x[0]['x2']:.2f} p_adj={q:.3f} V={x[0]['V']:.2f}"


@claim("supb-mean-faces-reversal")
def _(D, rng):
    A, B = typical(D), typical(D, "mean")
    mr = grp(D, "M", "R")
    v = [pct(A.emotions[mr]), pct(A.faces[mr]), pct(B.emotions[mr]), pct(B.faces[mr])]
    gs = [("M", "R"), ("F", "R"), ("F", "M")]
    a = [pct(A[t][grp(D, *g)]) for g in gs for t in ("emotions", "faces")]
    b = [pct(B[t][grp(D, *g)]) for g in gs for t in ("emotions", "faces")]
    o, v, t = judge("supb-mean-faces-reversal", v, [max(b) < 50, min(a) > 50])
    f = lambda x: "/".join(f"{i:.0f}" for i in x)
    return o, v, t + f"; MR, FR, FM (emotional/faces) main {f(a)}%, mean {f(b)}%"


@claim("supb-mean-mixed-males-unchanged")
def _(D, rng):
    A, B = ~typical(D), ~typical(D, "mean")
    v = [pct(T[t][grp(D, "M", g)]) for g in "ML" for T in (A, B) for t in ("emotions", "faces")]
    ch = {f"M{g} {t}": int(B[t][grp(D, "M", g)].sum() - A[t][grp(D, "M", g)].sum()) for g in "ML" for t in ("emotions", "faces")}
    o, v, t = judge("supb-mean-mixed-males-unchanged", v, [])
    return o, v, t + f"; change in participants, mean minus main {ch}"


@claim("supb-tfs-reduced-by-group")
def _(D, rng):
    a, lab, ok, low, txt = patterns(D), six_label(D), [], [], []
    for w, gain in (("p2p", "language"), ("mean", "faces+emotional")):
        b = patterns(D, w)
        d = shares8(D, w) - shares8(D)
        g = {x: int((b[lab == x] == "TFS").sum() - (a[lab == x] == "TFS").sum()) for x in sorted(lab.unique())}
        low.append(d.TFS < 0)
        ok += [d.TFS < 0, max(g.values()) <= 0, d.drop(gain).max() < d[gain]]
        txt.append(f"{w}: TFS {d.TFS:+.1f} points, lower in {sum(v < 0 for v in g.values())} and higher in "
                   f"{sum(v > 0 for v in g.values())} of 6 groups, largest gain {d.idxmax()} {d.max():+.1f}")
    return (R if all(ok) else P if all(low) else N), [], "; ".join(txt)
