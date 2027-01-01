"""Measures and tests for Srirangarajan et al. (2021) on ds003858. "M" and "O" codes are those at the head of
claims/srirangarajan-2021.yaml, which cites the paper and its code (osf.io/pef8g) for each.

Windows (M4): anticipation 6 to 10 s and outcome 12 to 14 s after trial onset, the end not included.
The mixed models are those of the code, `y ~ 1 + ... + (1|subject)` in lme4: t values from the REML fit, p from the
likelihood ratio of maximum likelihood fits (R's anova). They are fitted here directly, as the model has one variance
ratio, which is found by bounded search (a variance of zero is allowed, as in lme4).
"""

import itertools

import numpy as np
import pandas as pd
from scipy import ndimage, optimize, stats

import midprep as mp

WINDOW = {"ant": (6, 10), "out": (12, 14)}       # M4


# --- mixed model with a random intercept -------------------------------------------------------------

class Fit:
    pass


def lmm(y, X, g, reml=True):
    """y ~ X + (1|g). Returns beta, covariance, t, variances and log likelihood."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    n, p = X.shape
    Z = (np.asarray(g)[:, None] == np.unique(g)[None]).astype(float)
    nj = Z.sum(0)
    def solve(lam):
        w = lam / (1 + lam * nj)
        vi = lambda A: A - Z @ (w[:, None] * (Z.T @ A))
        XV = X.T @ vi(X)
        b = np.linalg.solve(XV, X.T @ vi(y[:, None])[:, 0])
        r = y - X @ b
        q = r @ vi(r[:, None])[:, 0]
        ld = np.log1p(lam * nj).sum()
        m = n - p if reml else n
        ll = -0.5 * (m * np.log(2 * np.pi * q / m) + m + ld + (np.linalg.slogdet(XV)[1] if reml else 0))
        return ll, b, XV, q / m
    f = lambda u: -solve(np.exp(u))[0]
    grid = np.linspace(-9, 7, 33)
    u0 = grid[np.argmin([f(u) for u in grid])]
    u = optimize.minimize_scalar(f, bounds=(u0 - 0.6, u0 + 0.6), method="bounded", options={"xatol": 1e-8}).x
    lam = np.exp(u) if -f(u) > solve(0.0)[0] else 0.0
    o = Fit()
    o.ll, o.beta, XV, o.s2 = solve(lam)
    o.cov = o.s2 * np.linalg.inv(XV)
    o.t = o.beta / np.sqrt(np.diag(o.cov))
    o.sb2 = lam * o.s2
    return o


def design(df, terms, order="number"):
    cols = [np.ones(len(df))]
    for t in terms:
        if t == "order" and order == "category":
            cols += [(df.order == 2).to_numpy(float), (df.order == 3).to_numpy(float)]
        else:
            cols.append(df[t].to_numpy(float))
    return np.column_stack(cols)


def test(df, y, terms, drop, order="number"):
    """Coefficient, t and likelihood ratio p of `drop` in y ~ terms + (1|subject)."""
    full, less = design(df, terms, order), design(df, [t for t in terms if t != drop], order)
    k = full.shape[1] - less.shape[1]
    a, b = lmm(df[y], full, df.subject, reml=False), lmm(df[y], less, df.subject, reml=False)
    r = lmm(df[y], full, df.subject)
    i = 1 + terms.index(drop) if k == 1 else None
    return {"beta": r.beta[i] if k == 1 else np.nan, "t": r.t[i] if k == 1 else np.nan,
            "p": float(stats.chi2.sf(max(2 * (a.ll - b.ll), 0), k)),
            "p_normal": float(2 * stats.norm.sf(abs(r.t[i]))) if k == 1 else np.nan}


# --- VOI time courses --------------------------------------------------------------------------------

def courses(runs, voi, lowpass=None, censor="enorm", outlier="run", highpass=mp.HIGHPASS, filt="3dFourier"):
    """Filtered VOI time course of every run, with excluded values as NaN. censor: O6, 'enorm' (a) or 'translation'
    (b). outlier: O5, 'run' (a), 'all' (b, over the subjects of a protocol), or None. highpass: the cutoff of M1, or 0 for none (a variant).
    filt: how the filter is made (midprep.FILTERS)."""
    y = {}
    for k, r in runs.items():
        x = mp.FILTERS[filt](np.asarray(r["voi"][voi], float), mp.TR[k[1]], lo=highpass, hi=lowpass)
        P = r["motion"]
        move = mp.displacement(P) if censor == "enorm" else np.r_[0, np.abs(np.diff(P[:, 3:], axis=0)).max(1)]
        x[move > 1] = np.nan
        y[k] = x
    if outlier == "run":
        for x in y.values():
            x[np.abs(x - np.nanmean(x)) > 3 * np.nanstd(x)] = np.nan
    elif outlier == "all":
        for mb in mp.MBS:
            a = np.concatenate([x for k, x in y.items() if k[1] == mb])
            for k, x in y.items():
                if k[1] == mb:
                    x[np.abs(x - np.nanmean(a)) > 3 * np.nanstd(a)] = np.nan
    return y


def epochs(x, ev, mb, start, stop):
    """Samples (trial, time) from start to stop (not included) seconds after each onset."""
    tr = mp.TR[mb]
    i = np.rint((ev.onset.to_numpy() - mp.DROP_S) / tr).astype(int)
    j = np.arange(int(np.ceil(start / tr)), int(np.ceil(stop / tr)))
    ij = i[:, None] + j[None]
    return np.where(ij < len(x), x[np.minimum(ij, len(x) - 1)], np.nan)


def _pair(E, a, b):
    """Two conditions of one run: means, and d by both readings of O2."""
    A, B = E[a], E[b]
    f = lambda x: np.sqrt((np.nanvar(x[0], ddof=1) + np.nanvar(x[1], ddof=1)) / 2)
    with np.errstate(all="ignore"):
        ta, tb = np.nanmean(A, 1), np.nanmean(B, 1)
    d = np.nanmean(A) - np.nanmean(B)
    return np.nanmean(A), np.nanmean(B), d, d / f((A, B)), (np.nanmean(ta) - np.nanmean(tb)) / f((ta, tb))


OUTCOME = {"a: +$5 minus +$0": (("+$5", None), ("+$0", None)), "b: hits only": (("+$5", 1), ("+$0", 1)),
           "c: +$5 hits minus misses": (("+$5", 1), ("+$5", 0))}       # O3


def summary(runs, ev, order, voi, **kw):
    """One row per run: condition means, their difference (the contrast of M6), and the per-run d, for the
    anticipation contrast and each reading of the outcome contrast."""
    rows = []
    for (s, mb), x in courses(runs, voi, **kw).items():
        e = ev[s, mb]
        row = {"subject": s, "mb": mb, "order": order[s, mb]}
        for name, (a, b) in {"ant": OUTCOME["a: +$5 minus +$0"], **OUTCOME}.items():
            E = epochs(x, e, mb, *WINDOW["ant" if name == "ant" else "out"])
            sel = [((e.trial_type == c) & ((e.hit == h) if h is not None else True)).to_numpy() for c, h in (a, b)]
            k = name.split(":")[0]
            row[k + "_hi"], row[k + "_lo"], row[k], row[k + "_d1"], row[k + "_d2"] = _pair(E, *sel)
        rows.append(row)
    return pd.DataFrame(rows).sort_values(["subject", "mb"]).reset_index(drop=True)


def group_d(df, c):
    """Cohen's d over subjects at each protocol, by both readings of O1."""
    out = {}
    for mb, q in df.groupby("mb"):
        hi, lo = q[c + "_hi"], q[c + "_lo"]
        out[mb] = ((hi.mean() - lo.mean()) / np.sqrt((hi.var() + lo.var()) / 2), (hi - lo).mean() / (hi - lo).std())
    return out


def mediate(df, m, y, rng, sims=3000, order="number"):
    """Causal mediation as in mediate() of the R package mediation with two linear mixed models: coefficients drawn
    from their normal approximation (quasi-Bayesian), a treatment step of one unit. Without an interaction the
    mediated effect of a draw is a*b and the direct effect is c'."""
    fm = lmm(df[m], design(df, ["mb_c", "order"], order), df.subject)
    fy = lmm(df[y], design(df, ["mb_c", m, "order"], order), df.subject)
    a = rng.multivariate_normal(fm.beta, fm.cov, sims)[:, 1]
    by = rng.multivariate_normal(fy.beta, fy.cov, sims)
    ac, de = a * by[:, 2], by[:, 1]
    p = lambda x: min(1.0, 2 * min((x > 0).mean(), (x < 0).mean()))
    return {"acme": ac.mean(), "lo": np.quantile(ac, 0.025), "hi": np.quantile(ac, 0.975), "p": p(ac),
            "ade": de.mean(), "ade_p": p(de), "total": (ac + de).mean(), "total_p": p(ac + de),
            "share": 100 * np.median(ac / (ac + de))}


# --- group maps (M9) ----------------------------------------------------------------------------------

def group_contrast(runs, name, mb, mask):
    """Paired t over subjects of MBx minus MB1 at each voxel, as Z. 3dANOVA2 tests a contrast of a fixed factor with
    subjects random by the contrast's own variance, which is the paired t test."""
    subs = sorted({k[0] for k in runs})
    d = np.stack([runs[s, mb]["maps"][name] - runs[s, 1]["maps"][name] for s in subs])[:, mask]
    t = d.mean(0) / (d.std(0, ddof=1) / np.sqrt(len(d)))
    z = np.full(mask.shape, np.nan)
    z[mask] = mp.t_to_z(t, len(d) - 1)
    return z


def clusters(z, brain, thr, size):
    """Voxels below -thr in clusters of at least `size` sharing faces."""
    v = np.zeros(brain.shape, bool)
    v[brain] = np.nan_to_num(z) < -thr
    lab, n = ndimage.label(v)
    keep = np.isin(lab, 1 + np.flatnonzero(ndimage.sum(v, lab, np.arange(1, n + 1)) >= size))
    return keep[brain]


def voi_map_values(runs, name, sel):
    return pd.DataFrame([{"subject": k[0], "mb": k[1], "v": np.nanmean(r["maps"][name][sel])} for k, r in runs.items()])


def combos(**kw):
    return [dict(zip(kw, v)) for v in itertools.product(*kw.values())]


# --- the criteria of the claims file, applied by rule ---------------------------------------------------

def at_seed(runs, i):
    """The runs as they come out with the i-th seed of the alignment (midprep.SEEDS)."""
    return {k: {**r, "voi": r["voi_seeds"][i], "maps": r["maps_seeds"][i]} for k, r in runs.items()}


def judge(runs, ev, order, at, seed_of, filt="3dFourier"):
    """Each claim's outcome by its criterion, with the numbers that decide it. Found effects: reproduced when one
    combination of readings holds; claims of absence: the first reading. Assumptions as stated in the notebook. The two
    mediation claims are judged on their first readings with order as a number (O4 a), as the authors' table settles that
    coding; the notebook shows every other combination with the claim. filt: how the VOI time courses are filtered."""
    summary = lambda *a, **kw: globals()["summary"](*a, filt=filt, **kw)
    R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
    T, out = ["mb", "order"], {}
    first = {v: summary(runs, ev, order, v) for v in mp.VOIS}
    every = {v: [first[v], summary(runs, ev, order, v, outlier="all")] for v in mp.VOIS}
    nacc = every["nacc"] + [summary(runs, ev, order, "nacc_p50", outlier=o) for o in ("run", "all")]
    near = lambda d, want, tol: all(abs(d[mb] - w) <= t for mb, w, t in zip(mp.MBS, want, tol))
    ds = lambda df, c: [{mb: x[i] for mb, x in group_d(df, c).items()} for i in (0, 1)]
    # NAcc effect size. A test that holds with MB4 and MB8 out of order is "partially" (see the claim's section)
    t = [test(q, "ant", T, "mb") for q in nacc]
    hold = [a["t"] < 0 and a["p"] < 0.05 for a in t]
    good = any(h and near(d, (1.98, 1.77, 1.21), (0.11, 0.08, 0.05)) for h, q in zip(hold, nacc) for d in ds(q, "ant"))
    out["fig3a-nacc-effect-size"] = (R if good else P if any(hold) else N, {
        "t": t[0]["t"], "p": t[0]["p"], "largest p": max(a["p"] for a in t), **{f"d MB{mb}": x for mb, x in ds(nacc[0], "ant")[0].items()},
        "in order": any(d[1] > d[4] > d[8] for q in nacc for d in ds(q, "ant"))})
    a, d = test(first["mpfc"], "a", T, "mb"), [d for q in every["mpfc"] for c in "abc" for d in ds(q, c)]
    good = any(near(x, (1.44, 1.09, 0.88), (0.13, 0.15, 0.18)) for x in d)
    top = ds(first["mpfc"], "a")[0]
    out["fig3a-mpfc-effect-size"] = (N if a["p"] < 0.05 else R if good else P if top[1] == max(top.values()) else N,
                                     {"t": a["t"], "p": a["p"], **{f"d MB{mb}": x for mb, x in top.items()}})
    t = {v: test(first[v], "ant", T, "mb") for v in ("ains", "v1", "m1")}
    d = {v: ds(first[v], "ant") for v in t}
    n, big = sum(a["p"] > 0.05 for a in t.values()), max(sum(x > 1.5 for v in d for x in d[v][i].values()) for i in (0, 1))
    out["fig3a-control-vois"] = (R if n == 3 and big == 9 else P if n >= 2 else N, {**{f"p {v}": a["p"] for v, a in t.items()}, "d above 1.5": big})
    o = [{v: test(every[v][i], "a" if v == "mpfc" else "ant", T, "order") for v in mp.VOIS} for i in (0, 1)]
    four = [all(q[v][p] > 0.05 for v in mp.VOIS if v != "ains") for q in o for p in ("p", "p_normal")]
    ains = [q["ains"]["t"] > 0 and q["ains"][p] < 0.05 for q in o for p in ("p", "p_normal")]
    out["order-effects"] = (R if any(a and b for a, b in zip(four, ains)) else P if any(four) else N, {
        "p AIns, O5 a": o[0]["ains"]["p"], "p AIns, O5 b": o[1]["ains"]["p"], "least p of the others": min(q[v]["p"] for q in o for v in mp.VOIS if v != "ains")})
    p = {}
    for v in mp.VOIS:
        q, c = first[v][first[v].mb == 1], "c" if v == "mpfc" else "ant"
        L = pd.concat([q.assign(value=q[c + "_hi"], condition=1), q.assign(value=q[c + "_lo"], condition=-1)])
        a = test(L, "value", ["condition", "order"], "condition")
        p[v] = a["p"] if a["t"] > 0 else 1.0
    n = sum(x < 0.05 for x in p.values())
    out["fig3b-single-band-responses"] = (R if n == 5 else P if n >= 3 and p["nacc"] < 0.05 else N, {f"p {v}": x for v, x in p.items()})
    want, tol = np.array([0.19, 0.15, 0.12, -0.01, 0.01, 0.02]), np.array([0.035, 0.026, 0.02, 0.023, 0.017, 0.026])
    m = [np.r_[q.groupby("mb").ant_hi.mean(), q.groupby("mb").ant_lo.mean()] for q in nacc]
    n = max(int((np.abs(x - want) <= tol).sum()) for x in m)
    out["tables2-nacc-activity"] = (R if n == 6 else P if n >= 4 else N, {"within": n, **{f"{c} MB{mb}": x for (c, mb), x in zip([(c, mb) for c in ("+$5", "+$0") for mb in mp.MBS], m[0])}})
    from scipy import signal
    pk = {}
    for mb in (4, 8):
        X = mp.FILTERS[filt](np.stack([np.asarray(r["voi"]["nacc"], float) for k, r in sorted(runs.items()) if k[1] == mb], 1), mp.TR[mb])
        f, w = signal.periodogram(X, 1 / mp.TR[mb], axis=0)
        pk[f"peak MB{mb} (Hz)"] = f[f > 0.2][w.mean(1)[f > 0.2].argmax()]
    n = sum(0.7 <= x <= 1 for x in pk.values())
    out["figs1-high-frequency-peak"] = ((N, P, R)[n], pk)
    pf, pm, filters = {}, {}, (None, 0.25, 0.20, 0.15)
    for v in mp.VOIS:
        D = pd.concat([summary(runs, ev, order, v, lowpass=hi).assign(hz=hi or 0.0, level=i) for i, hi in enumerate(filters)])
        c = "a" if v == "mpfc" else "ant"
        for cod in ("hz", "level"):
            D["x"] = D.mb * D[cod]
            for y in (c, c + "_d1"):
                a = test(D, y, ["mb", cod, "x"], "mb")
                pm[v, cod, y == c] = a["p_normal"] if a["t"] < 0 else 1.0
                if cod == "hz" and y == c:
                    pf[v] = test(D, y, ["mb", cod, "x"], cod)["p_normal"]
    out["figs3-filtering-no-effect"] = (R if min(pf.values()) > 0.05 else N, {"least p of the filter": min(pf.values())})
    # a found effect: any reading of the filter's coding and of the outcome (the contrast, or the per-run d)
    reads = [(cod, raw) for cod in ("hz", "level") for raw in (True, False)]
    out["figs3-scan-effect-persists"] = (R if any(pm["nacc", *k] < 0.05 and pm["v1", *k] < 0.05 for k in reads) else P if any(pm["nacc", *k] < 0.05 for k in reads) else N,
                                         {f"p {NAME}, {lab}": pm[v, "hz", raw] for raw, lab in ((True, "contrast"), (False, "d")) for v, NAME in (("nacc", "NAcc"), ("v1", "V1"))})
    # maps
    covered = np.all([np.isfinite(r["maps"]["first100_mean"]) for r in runs.values()], axis=0)
    vox = {v: at["voi"][v][at["brain"]] & covered for v in mp.VOIS}
    z = {(k, mb): group_contrast(runs, k, mb, covered) for k in mp.SEED_MAPS for mb in (4, 8)}
    pair = lambda k, sel, mb: test((lambda d: d.assign(order=[order[j] for j in zip(d.subject, d.mb)])[d.mb.isin([1, mb])])(voi_map_values(runs, k, sel)), "v", T, "mb")
    share = lambda k, mb, s, v: float(np.mean(s * z[k, mb][vox[v]] > 2.576))
    low = {(k, mb): (lambda a: a["t"] < 0 and a["p"] < 0.05)(pair(k, covered, mb)) for k in ("first100_mean", "first100_sd") for mb in (4, 8)}
    both = [all(low[k, mb] for mb in (4, 8)) for k in ("first100_mean", "first100_sd")]
    out["fig4-mean-and-sd-lower"] = (R if all(both) else P if any(both) or any(all(low[k, mb] for k in ("first100_mean", "first100_sd")) for mb in (4, 8)) else N,
                                     {f"{k[9:]} lower, MB{mb}": np.mean(z[k, mb][covered] < -2.576) for k, mb in low})
    for c, k, s in (("fig4-tsnr-subcortical", "first100_tsnr", -1), ("figs4-downsampled-tsnr", "down_tsnr", -1), ("fig4-residual-sd-larger", "resid_sd", 1)):
        one = {mb: (lambda a: s * a["t"] > 0 and a["p"] < 0.05)(pair(k, vox["nacc"], mb)) for mb in (4, 8)}
        two = {mb: share(k, mb, s, "nacc") > max(share(k, mb, s, "v1"), share(k, mb, s, "m1")) for mb in (4, 8)}
        full = [one[mb] and two[mb] for mb in (4, 8)]
        out[c] = (R if all(full) else P if all(one.values()) or any(full) else N, {f"{v} MB{mb}": share(k, mb, s, v) for v in ("nacc", "v1", "m1") for mb in (4, 8)})
    hit = {mb: int((clusters(z["z", mb], at["brain"], 2.576, 4) & vox["nacc"]).sum()) for mb in (4, 8)}
    out["fig4-nacc-coefficient-not-lower"] = (N if any(hit.values()) else R, {f"NAcc voxels in clusters, MB{mb}": n for mb, n in hit.items()})
    # mediation
    for c, k in (("fig5", "first100_tsnrd"), ("figs5", "down_tsnrd")):
        v = voi_map_values(runs, k, vox["nacc"]).set_index(["subject", "mb"]).v / 100
        d = first["nacc"].assign(mb_c=first["nacc"].mb - first["nacc"].mb.mean())
        d["m"] = np.array([v[j] for j in zip(d.subject, d.mb)]) - v.mean()
        a = [test(d, "ant_d1", ["mb_c", "order"], "mb_c"), test(d, "m", ["mb_c", "order"], "mb_c"), test(d, "ant_d1", ["m", "order"], "m")]
        e = test(d, "ant_d1", ["mb_c", "m", "order"], "mb_c")
        name = "fig5-acme" if c == "fig5" else "figs5-downsampled-mediation"
        q = mediate(d, "m", "ant_d1", np.random.default_rng(seed_of(name)))
        med = q["acme"] < 0 and q["p"] < 0.05
        if c == "fig5":
            n = sum(s * x["t"] > 0 and x["p"] < 0.05 for s, x in zip((-1, -1, 1), a))
            out["fig5-mediation-paths"] = (R if n == 3 else P if n == 2 else N, {f"t{i}": x["t"] for i, x in enumerate(a, 1)} | {"largest p": max(x["p"] for x in a)})
            out["fig5-direct-effect"] = (R if a[0]["p"] < 0.05 and e["p"] > 0.05 and abs(e["t"]) < abs(a[0]["t"]) else N, {"t": e["t"], "p": e["p"]})
            good = -0.082 <= q["acme"] <= -0.010 and 79.686 <= q["share"] <= 97.394 and e["p"] > 0.05
        else:
            good = -0.08 <= q["acme"] <= -0.001 and e["p"] > 0.05
        out[name] = (R if med and good else P if med else N, {"effect": q["acme"], "p": q["p"], "share (%)": q["share"], "p direct": e["p"]})
    return out
