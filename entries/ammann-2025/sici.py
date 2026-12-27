"""Loading, MEP measures and JASP-style Bayes factors for Ammann et al. (2025), Zenodo 15053174.

Where each parameter comes from ([M], [T], [C], [A], [R], [O] are the shared methods in the header of
claims/ammann-2025.yaml):

- MEP window, 10 to 60 ms after the test stimulus, peak to peak: [M], paper Methods, Data Analysis.
- SICI (%) = 100 x (MEP_CS - MEP_TS) / MEP_TS, intervals pooled by available trials, subject value the
  plain mean of the two hemispheres: [M].
- Meaning of the state codes: not in the files. Read from the stimulus artifacts (`artifact_ratio`) and
  the intervals in Data S1, Transcranial magnetic stimulation (SICI 2 and 3 ms, ICF 10 ms with the
  conditioning stimulus first; SICF 1.2, 1.4 and 1.6 ms with it second).
- Two states hold the test stimulus alone. They are pooled: Data S1 gives 12 to 14 test trials and 6 to
  7 per interval, and the two together have a median of 14 (14 to 18), one alone about half.
- Recorded muscle: the files hold both FDI muscles and do not say which hemisphere was stimulated. The
  target is the FDI with the larger median response to the test stimulus alone (assumption; the MEP
  is recorded from the contralateral FDI, Figure 1 legend).
- t-test prior Cauchy 0.707 [T]; correlation priors [C]; ANOVA fixed effects scale 0.5 [A], random
  effects scale 1 (the default of JASP and of the BayesFactor package it uses; the paper is silent);
  regression JZS scale 0.354 with uniform model prior [R].
"""
import hashlib
import io
import itertools
import re
import zipfile
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
import scipy.io
from scipy import integrate, special, stats

RECORD = "15053174"
KEY = "RAW%20data.zip"
URL = f"https://zenodo.org/api/records/{RECORD}/files/{KEY}/content"
MD5 = "0db6108aaee970a9cdabf2cba0886bee"
BLOCK = 2**20

FOLDERS = {  # folder in the zip: (group, hemisphere label)
    "HC_SICI D_mat": ("HC", "D"), "HC_SICI ND_mat": ("HC", "ND"),
    "PD_SICI MA_mat": ("PD", "MA"), "PD_SICI_LA_mat": ("PD", "LA"),
}
CONDITIONS = {1: "TS", 8: "TS", 2: "SICI2", 3: "SICI3", 4: "ICF10", 5: "SICF1.2", 6: "SICF1.4", 7: "SICF1.6"}
FS = 5000            # Hz, `interval` in the files and Data S1
TS_SAMPLE = 1000     # test stimulus, 200 ms into the frame (from the artifact)
WINDOW = slice(TS_SAMPLE + 50, TS_SAMPLE + 301)  # 10 to 60 ms


# ---------------------------------------------------------------- loading
def fetch(n_parallel=6, chunk=8 * 2**20):
    """The whole zip in memory, read as parallel byte ranges; returns (bytes, md5)."""
    with fsspec.open(URL, block_size=BLOCK) as f:
        size = f.size

    def part(start):
        with fsspec.open(URL, block_size=BLOCK, cache_type="none") as f:
            for attempt in range(4):
                try:
                    f.seek(start)
                    want = min(chunk, size - start)
                    b = f.read(want)
                    if len(b) == want:
                        return b
                except Exception:
                    if attempt == 3:
                        raise
        raise IOError(f"short read at {start}")

    with ThreadPoolExecutor(n_parallel) as ex:
        data = b"".join(ex.map(part, range(0, size, chunk)))
    return data, hashlib.md5(data).hexdigest()


def subject_key(name):
    """Subject from a file name or a spreadsheet code: the two spell the same subject differently."""
    if "PD10_SICI_24m" in name:
        return "STN19"
    m = re.search(r"(CTRL|SMACR|STN|PD|HC)0*(\d+)", name.split("/")[-1])
    return f"{m.group(1)}{int(m.group(2)):02d}"


def read_table(zf):
    t = pd.read_excel(io.BytesIO(zf.read("SST-12_Data.xlsx")))
    t.columns = [str(c).strip() for c in t.columns]
    t["subject"] = [subject_key(c) for c in t["PD CODE"]]
    return t


def recordings(zf):
    return [i.filename for i in zf.infolist() if i.filename.endswith(".mat") and "__MACOSX" not in i.filename]


def read_mat(zf, name):
    d = scipy.io.loadmat(io.BytesIO(zf.read(name)), squeeze_me=True, struct_as_record=False)
    return d[next(k for k in d if k.endswith("wave_data"))]


def artifact_ratio(values, states):
    """Largest sample-to-sample step near each candidate stimulus time over the baseline step.

    One row per state; columns: test stimulus, 2, 3 and 10 ms before it. Then the time (ms after the
    test stimulus onset) of the last step above 20 times baseline, for the stimulus that follows it."""
    a = np.abs(np.diff(values, axis=0)).max(1)
    a = a / np.median(a[200:900], axis=0)
    before, last = [], []
    for s in range(1, 9):
        m = np.median(a[:, states == s], axis=1)
        before.append([m[TS_SAMPLE + o - 2:TS_SAMPLE + o + 3].max() for o in (0, -10, -15, -50)])
        w = np.where(m[TS_SAMPLE - 2:TS_SAMPLE + 40] > 20)[0]
        last.append((w.max() - 2) * 1000 / FS)
    return np.array(before), np.array(last)


def load_recording(zf, name):
    """One recording reduced to trial amplitudes (both FDI) and what the checks need."""
    w = read_mat(zf, name)
    v = np.asarray(w.values, float)
    group, hemi = FOLDERS[name.split("/")[0]]
    states = np.array([f.state for f in w.frameinfo])
    before, last = artifact_ratio(v, states)
    amp = np.ptp(v[WINDOW, :2], axis=0)       # muscle x trial
    ts = np.isin(states, (1, 8))
    med = np.median(amp[:, ts], axis=1)
    target = int(med[1] > med[0])
    return dict(file=name, subject=subject_key(name), group=group, hemi=hemi, states=states, amp=amp,
                muscle=("right", "left")[target], med_target=med[target], med_other=med[1 - target],
                titles=[c.title for c in w.chaninfo], units=w.chaninfo[target].units,
                interval=float(w.interval), before=before, last=last,
                cs_artifact=np.median(np.ptp(v[945:960][:, :4, states == 4], axis=0), axis=1),
                prestim=np.ptp(v[500:900, target], axis=0),
                mean_wave={c: v[900:1400, target][:, [CONDITIONS[s] == c for s in states]].mean(1)
                           for c in dict.fromkeys(CONDITIONS.values())},
                digest=hashlib.md5(v.tobytes()).hexdigest())


def trials(recs):
    """Long table: one row per trial, with the amplitude in the target FDI."""
    out = []
    for r in recs:
        a = r["amp"][0 if r["muscle"] == "right" else 1]
        out.append(pd.DataFrame(dict(subject=r["subject"], group=r["group"], hemi=r["hemi"], state=r["states"],
                                     cond=[CONDITIONS[s] for s in r["states"]], amp=a, prestim=r["prestim"])))
    return pd.concat(out, ignore_index=True)


def change(tr, conds, ts_states=(1, 8), how=np.mean):
    """Percent change against the test stimulus alone, subject x hemisphere. Averaging all trials of the
    pooled intervals is the average of the interval means weighted by their trials."""
    g = ["subject", "hemi"]
    cs = tr[tr.cond.isin(conds)].groupby(g).amp.agg(how)
    ts = tr[tr.state.isin(ts_states)].groupby(g).amp.agg(how)
    return (100 * (cs - ts) / ts).unstack()


# ---------------------------------------------------------------- t-tests and correlations
def bf_t(t, n1, n2=None, side=0, r=0.707):
    """JZS t-test. side 0: BF10; +1: BF+0; -1: BF-0. n2 None: one sample or paired."""
    nu = n1 - 1 if n2 is None else n1 + n2 - 2
    neff = n1 if n2 is None else n1 * n2 / (n1 + n2)

    def f(d):
        x = stats.nct.pdf(t, nu, d * np.sqrt(neff))
        return (x if np.isfinite(x) else 0.0) * stats.cauchy.pdf(d, scale=r)

    c = t / np.sqrt(neff)
    pts = sorted({0.0, c - 0.5, c, c + 0.5})
    lo, hi = min(pts) - 4, max(pts) + 4
    edge = [0.0 if side > 0 else lo, 0.0 if side < 0 else hi]
    pts = [edge[0]] + [p for p in pts if edge[0] < p < edge[1]] + [edge[1]]
    tot = sum(integrate.quad(f, a, b, limit=200)[0] for a, b in zip(pts[:-1], pts[1:]))
    return (2 if side else 1) * tot / stats.t.pdf(t, nu)


def ttest(a, b, side):
    """Student's t (a minus b) and its Bayes factor."""
    t, p = stats.ttest_ind(a, b)
    return dict(t=t, p=p, BF=bf_t(t, len(a), len(b), side), mean_a=np.mean(a), sd_a=np.std(a, ddof=1),
                mean_b=np.mean(b), sd_b=np.std(b, ddof=1))


def bf_pearson(r, n, side=0):
    """Uniform prior on rho; exact reduced likelihood (Ly et al. 2016, as in JASP)."""
    def f(rho):
        return np.exp((n - 1) / 2 * np.log1p(-rho**2) + (1.5 - n) * np.log1p(-rho * r)) * special.hyp2f1(
            0.5, 0.5, n - 0.5, (1 + r * rho) / 2)
    lo, hi = (0 if side > 0 else -1), (0 if side < 0 else 1)
    num = integrate.quad(f, lo, hi, points=[r] if lo < r < hi else None, limit=200)[0] / (hi - lo)
    return num / f(0.0)


def bf_kendall(tau, n, side=0):
    """Standardised tau is normal with mean 1.5 sqrt(n) tau (van Doorn et al. 2018, as in JASP);
    prior (pi/4) cos(pi tau / 2), the one a uniform Pearson correlation implies [C]."""
    z = tau * np.sqrt(9 * n * (n - 1) / (4 * n + 10))
    def f(x):
        return stats.norm.pdf(z, 1.5 * np.sqrt(n) * x) * np.pi / 4 * np.cos(np.pi * x / 2)
    lo, hi = (0 if side > 0 else -1), (0 if side < 0 else 1)
    c = z / (1.5 * np.sqrt(n))
    num = integrate.quad(f, lo, hi, points=[c] if lo < c < hi else None, limit=200)[0]
    return (2 if side else 1) * num / stats.norm.pdf(z)


def subject_table(tr, table, ts_states=(1, 8), how=np.mean):
    """One row per subject: SICI, ICF, SICF (%), test MEP (mV), mean of the two hemispheres [M]; SST-12,
    MDS-UPDRS-III, RMT (mean of the hemispheres)."""
    t = table.set_index("subject")
    out = pd.DataFrame({
        "SICI": change(tr, ["SICI2", "SICI3"], ts_states, how).mean(axis=1),
        "ICF": change(tr, ["ICF10"], ts_states, how).mean(axis=1),
        "SICF": change(tr, ["SICF1.2", "SICF1.4", "SICF1.6"], ts_states, how).mean(axis=1),
        "TS": tr[tr.state.isin(ts_states)].groupby(["subject", "hemi"]).amp.agg(how).unstack().mean(axis=1)})
    out["group"] = t["GROUP PD_HC"]
    out["PD"] = (out.group == "PD").astype(int)
    out["SST"] = t["SNIFF TOTAL"]
    out["UPDRS"] = t["PD UPDRS OFF"]
    out["RMT"] = np.where(out.PD == 1, t[["RMT MA", "RMT LA"]].mean(axis=1), t[["RMT Dom", "RMT Ndom"]].mean(axis=1))
    return out


def mediation(x, m, y):
    """z of the direct effect of x on y and of the indirect one through m: maximum-likelihood standard
    errors, delta method (reading (a) of [D]), without a background confounder."""
    def ols(Y, *X):
        X = np.column_stack([np.ones(len(Y)), *X])
        b = np.linalg.lstsq(X, Y, rcond=None)[0]
        r = Y - X @ b
        return b, np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * (r @ r) / len(Y))
    a, sa = ols(m, x)
    b, sb = ols(y, x, m)
    return b[1] / sb[1], a[1] * b[2] / np.sqrt(a[1]**2 * sb[2]**2 + b[2]**2 * sa[1]**2)


def correlate(x, y, side, drop=None):
    """Pearson (without the subjects in the boolean `drop`) and Kendall (tau-b, all subjects)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    k = np.ones(len(x), bool) if drop is None else ~np.asarray(drop)
    r, p = stats.pearsonr(x[k], y[k])
    tau, pt = stats.kendalltau(x, y)
    return dict(n_r=int(k.sum()), r=r, p_r=p, BF_r=bf_pearson(r, k.sum(), side),
                n_tau=len(x), tau=tau, p_tau=pt, BF_tau=bf_kendall(tau, len(x), side))


# ---------------------------------------------------------------- ANOVA Bayes factors
def _log_ig(logg, scale):
    """log density of log g, g ~ inverse gamma(1/2, scale^2 / 2)."""
    b = scale**2 / 2
    return 0.5 * np.log(b) - special.gammaln(0.5) - 0.5 * logg - b * np.exp(-logg)


def _marginal(loglik, scales, rng, n=60000):
    """Marginal likelihood over the g parameters by importance sampling (multivariate t around the
    mode). Returns (log marginal, relative error)."""
    from scipy.optimize import minimize
    k = len(scales)
    scales = np.asarray(scales)

    def lp(x):
        return loglik(np.exp(x)) + _log_ig(x, scales).sum(-1)

    if k == 0:
        return float(loglik(np.zeros((1, 0)))[0]), 0.0
    best = min((minimize(lambda x: -lp(x[None])[0], np.full(k, s), method="Nelder-Mead",
                         options=dict(maxiter=4000, maxfev=4000, xatol=1e-3, fatol=1e-4)) for s in (-3.0, -1.0)),
               key=lambda o: o.fun)
    m, h = best.x, 0.05
    H = np.zeros((k, k))
    E = np.eye(k) * h
    for i in range(k):
        for j in range(k):
            H[i, j] = -(lp((m + E[i] + E[j])[None]) - lp((m + E[i] - E[j])[None])
                        - lp((m - E[i] + E[j])[None]) + lp((m - E[i] - E[j])[None]))[0] / (4 * h * h)
    w, V = np.linalg.eigh((H + H.T) / 2)
    C = V @ np.diag(1 / np.clip(w, 0.05, None)) @ V.T * 1.5
    q = stats.multivariate_t(m, C, df=4, seed=rng)
    x = q.rvs(n).reshape(n, k)
    lw = lp(x) - q.logpdf(x)
    top = lw.max()
    u = np.exp(lw - top)
    return top + np.log(u.mean()), u.std() / u.mean() / np.sqrt(n)


def _inclusion(ml, effect, models):
    """BFincl across matched models: models with the effect and no higher term holding it, against the
    same models without it. Uniform model prior."""
    with_ = [m for m in models if effect in m and not any(set(effect) < set(e) for e in m)]
    without = [frozenset(m - {effect}) for m in with_]
    top = max(v[0] for v in ml.values())
    a = [np.exp(ml[m][0] - top) for m in with_]
    b = [np.exp(ml[m][0] - top) for m in without]
    ea = np.sqrt(sum((x * ml[m][1])**2 for x, m in zip(a, with_))) / sum(a)
    eb = np.sqrt(sum((x * ml[m][1])**2 for x, m in zip(b, without))) / sum(b)
    return sum(a) / sum(b), np.hypot(ea, eb)


MODELS = [frozenset(m) for m in [(), ("A",), ("B",), ("A", "B"), ("A", "B", "AB")]]


def rm_anova(Y, rng, slopes):
    """Two-way repeated measures, 2 x 2. Y is subject x A x B. F tests, and BFincl with a random
    intercept per subject and, with `slopes`, random slopes of A and B in every model.

    The design is balanced, so the likelihood given the g's is diagonal in the usual strata."""
    S = len(Y)
    c = np.array([1, -1]) / np.sqrt(2)
    o = np.array([1, 1]) / np.sqrt(2)
    d = {"A": np.einsum("sab,a,b->s", Y, c, o),
         "B": np.einsum("sab,a,b->s", Y, o, c), "AB": np.einsum("sab,a,b->s", Y, c, c)}
    d["S"] = np.einsum("sab,a,b->s", Y, o, o)
    ss = {k: ((v - v.mean())**2).sum() for k, v in d.items()}
    ms = {k: S * v.mean()**2 for k, v in d.items()}
    out = {}
    for e in ("A", "B", "AB"):
        F = ms[e] / (ss[e] / (S - 1))
        out[e] = dict(F=F, df=(1, S - 1), p=stats.f.sf(F, 1, S - 1))
    mult = {"A": 2, "B": 2, "AB": 1}
    ml = {}
    for m in MODELS:
        fx = sorted(m)
        names = fx + ["S"] + (["SA", "SB"] if slopes else [])
        sc = [0.5] * len(fx) + [1.0] * (len(names) - len(fx))

        def loglik(g, names=names):
            G = {k: g[:, i] for i, k in enumerate(names)}
            zero = np.zeros(len(g))
            lam = {"S": 1 + 4 * G["S"], "A": 1 + 2 * G.get("SA", zero), "B": 1 + 2 * G.get("SB", zero), "AB": 1 + zero}
            ld = (S - 1) * sum(np.log(v) for v in lam.values())
            q = sum(ss[k] / lam[k] for k in lam)
            for e in ("A", "B", "AB"):
                l1 = lam[e] + S * mult[e] * G.get(e, zero)
                ld = ld + np.log(l1)
                q = q + ms[e] / l1
            return -0.5 * ld - (4 * S - 1) / 2 * np.log(q)

        ml[m] = _marginal(loglik, sc, rng)
    for e in ("A", "B", "AB"):
        out[e]["BFincl"], out[e]["err"] = _inclusion(ml, e, MODELS)
    return out


def mixed_anova(Y, group, rng):
    """Subject x item scores, items repeated (A) and group between subjects (B). With one score per
    subject and item a random item slope cannot be told from the residual, so both readings of the
    subject terms are the random intercept model."""
    S, I = Y.shape
    z = np.where(group, 1, -1) / np.sqrt(2)
    Q = np.linalg.svd(np.eye(I) - 1 / I)[0][:, :I - 1]
    D = Y @ Q                                   # subject x item contrast
    m = Y.mean(1) * np.sqrt(I)
    zc, mc = z - z.mean(), m - m.mean()
    # F tests (type III: each item contrast regressed on intercept and centred +-1 group code)
    X = np.column_stack([np.ones(S), np.where(group, 1, -1)])
    XtX = np.linalg.inv(X.T @ X)
    b = XtX @ X.T @ D
    rss = ((D - X @ b)**2).sum()
    dfe = (S - 2) * (I - 1)
    out = {"A": dict(F=(b[0]**2).sum() / XtX[0, 0] / (I - 1) / (rss / dfe), df=(I - 1, dfe)),
           "AB": dict(F=(b[1]**2).sum() / XtX[1, 1] / (I - 1) / (rss / dfe), df=(I - 1, dfe))}
    t, p = stats.ttest_ind(m[group], m[~group])
    out["B"] = dict(F=t**2, df=(1, S - 2))
    for e in out.values():
        e["p"] = stats.f.sf(e["F"], *e["df"])
    one = np.ones(S)
    A11, A12, A22 = S, z.sum(), z @ z
    u1, u2, dd = one @ D, z @ D, (D**2).sum()
    ml = {}
    for mod in MODELS:
        fx = sorted(mod)
        names = fx + ["S"]

        def loglik(g, names=names):
            G = {k: g[:, i] for i, k in enumerate(names)}
            zero = np.zeros(len(g))
            lam = 1 + I * G["S"]
            gb = I * G.get("B", zero)
            l1 = lam + gb * (zc @ zc)
            ld = (S - 2) * np.log(lam) + np.log(l1)
            q = (mc @ mc) / lam - gb * (zc @ mc)**2 / (lam * l1)
            ga, gc = G.get("A", zero), G.get("AB", zero)
            # det and quadratic form of I + ga 11' + gc zz'
            det = (1 + ga * A11) * (1 + gc * A22) - ga * gc * A12**2
            ld = ld + (I - 1) * np.log(det)
            quad = (ga * (1 + gc * A22) * (u1 @ u1) + gc * (1 + ga * A11) * (u2 @ u2)
                    - 2 * ga * gc * A12 * (u1 @ u2)) / det
            return -0.5 * ld - (S * I - 1) / 2 * np.log(q + dd - quad)

        ml[mod] = _marginal(loglik, [0.5] * len(fx) + [1.0], rng)
    for e in ("A", "B", "AB"):
        out[e]["BFincl"], out[e]["err"] = _inclusion(ml, e, MODELS)
    return out


# ---------------------------------------------------------------- regression
def bf_regression(R2, n, p, r=0.354):
    """JZS Bayes factor of a regression with p predictors against the intercept (Liang et al. 2008)."""
    if p == 0:
        return 1.0
    b = n * r**2 / 2

    def f(x):
        g = np.exp(x)
        return np.exp((n - p - 1) / 2 * np.log1p(g) - (n - 1) / 2 * np.log1p((1 - R2) * g)
                      + 0.5 * np.log(b) - special.gammaln(0.5) - 0.5 * x - b / g)
    return integrate.quad(f, -8, 25, limit=400, points=[0, 3, 6])[0]


def regression(df, y, terms):
    """BFincl across matched models of each term. A term is a tuple of column names; an interaction
    enters only with its main effects."""
    n = len(df)
    Yv = df[y].to_numpy(float)
    cols = {t: np.prod([df[c].to_numpy(float) for c in t], axis=0) for t in terms}
    bf = {}
    for k in range(len(terms) + 1):
        for m in itertools.combinations(terms, k):
            if any(len(t) > 1 and any((c,) not in m for c in t) for t in m):
                continue
            X = np.column_stack([np.ones(n)] + [cols[t] for t in m])
            res = Yv - X @ np.linalg.lstsq(X, Yv, rcond=None)[0]
            bf[frozenset(m)] = bf_regression(1 - res @ res / ((Yv - Yv.mean())**2).sum(), n, k)
    out = {}
    for t in terms:
        w = [m for m in bf if t in m and not any(set(t) < set(e) for e in m)]
        out[" x ".join(t)] = sum(bf[m] for m in w) / sum(bf[m - {t}] for m in w)
    return out
