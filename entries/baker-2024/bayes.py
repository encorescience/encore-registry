"""Hierarchical Bayesian two-stage models of Baker et al. (2024), ported from Stan to NumPyro.

Source: manuscript.qmd in github.com/bakerdh/colourdippers at commit
ae68dfafb1731516c6ed313553322cd62c57178c, chunks stanmodelspecification and domodellingstan
(Experiments 1 and 3, one fit per stimulus) and stanmodelspecification2 and domodellingMCS
(Experiment 2, cross-pathway weights). Every prior, bound, the d' clipping (NaN to 0, above 10
to 10) and the binomial likelihood with Phi(d'/sqrt(2)) are as in the Stan code. Stan adds the
log density of a bounded parameter without the truncation constant; here each bounded parameter
has a uniform base over its bounds and the normal term is added as a factor, which is the same
log density. The unused parameter `sigma` of the Stan code is left out (it does not enter the
likelihood or any other parameter's density).

Sampling differs from the paper (a deviation recorded in the attempt): NUTS in NumPyro with 4
chains in place of Stan's NUTS with 64 chains, and fewer draws (set by the caller), where the
paper drew about 1 million and kept 100,000 (Methods, "Data analysis and computational
modeling", last paragraph; qmd setup). MAP estimates follow bayestestR::map_estimate, the mode
of a Gaussian kernel density with R's default bandwidth (nrd0) on 512 points (a standard choice
that does not change a result beyond the density's resolution).
"""
import os

import numpy as np

THD = 0.9538725524944481   # qnorm(0.75) * sqrt(2), qmd setup thdcriteria


def _jax():
    import jax
    import jax.numpy as jnp
    return jax, jnp


def _spow(x, a):
    """x ** a for x >= 0 with a zero result, and a finite gradient, at x = 0."""
    _, jnp = _jax()
    pos = x > 0
    xs = jnp.where(pos, x, 1.0)
    return jnp.where(pos, jnp.exp(a * jnp.log(xs)), 0.0)


def _loglik(ncorrect, ntrials, dprime):
    from jax.scipy.stats import norm
    _, jnp = _jax()
    dprime = jnp.where(jnp.isnan(dprime), 0.0, dprime)
    dprime = jnp.where(jnp.isinf(dprime), 10.0, dprime)
    dprime = jnp.minimum(dprime, 10.0)
    z = dprime / jnp.sqrt(2.0)
    return jnp.sum(ncorrect * norm.logcdf(z) + (ntrials - ncorrect) * norm.logcdf(-z))


def dipper_data(df, scale):
    """Rows per subject, arrangement, pedestal and target level (qmd domodellingstan).
    df: trials of one stimulus; scale: subject -> monocular detection threshold (linear %), the
    individual psignifit threshold at zero pedestal. Contrasts are divided by it."""
    df = df.assign(c=(df.Condition + 1) // 2)
    subjects = list(dict.fromkeys(df.Subject))
    g = df.groupby(["Subject", "c", "PedestalContrast", "TargetContrast"]).IsCorrect.agg(
        ["sum", "size"]).reset_index()
    s = g.Subject.map({k: i for i, k in enumerate(subjects)}).values
    sc = g.Subject.map(scale).values
    return dict(ncorrect=g["sum"].values.astype(float), ntrials=g["size"].values.astype(float),
                ped=g.PedestalContrast.values / sc, tar=g.TargetContrast.values / sc,
                c=g.c.values.astype(int), s=s.astype(int), nsub=len(subjects), subjects=subjects)


def dipper_model(d):
    """qmd stanmodelspecification."""
    import numpyro
    import numpyro.distributions as dist
    _, jnp = _jax()
    n = d["nsub"]
    bounds = dict(p=(1, 3), q=(2, 16), m=(0.5, 2), S=(0, 2), Z=(0, 1), w=(0, 2), k=(0, 2))
    hyper_prior = dict(p=(1.4, 0.2), q=(6.59, 2), m=(1.28, 0.2), w=(1, 0.2))
    par = {}
    for name, (lo, hi) in bounds.items():
        mu = numpyro.sample(name + "mu", dist.Uniform(lo, hi))
        if name in hyper_prior:
            numpyro.factor(name + "mu_prior", dist.Normal(*hyper_prior[name]).log_prob(mu))
        sd = numpyro.sample(name + "sigma", dist.Uniform(1e-3, 1e3))
        with numpyro.plate("sub_" + name, n):
            v = numpyro.sample(name, dist.Uniform(lo, hi))
        numpyro.factor(name + "_h", dist.Normal(mu, sd).log_prob(v).sum())
        par[name] = v
    s = d["s"]
    p, q, m, S, Z, w, k = (par[x][s] for x in "pqmSZwk")
    P, T, c = d["ped"], d["tar"], d["c"]
    PT = P + T
    zero = jnp.zeros_like(P)
    # monocular
    Lt1 = _spow(PT, m) / (S + PT); Ln1 = _spow(P, m) / (S + P)
    # binocular
    Lt2 = _spow(PT, m) / (S + PT + w * PT); Ln2 = _spow(P, m) / (S + P + w * P)
    # half-binocular
    Lt3 = _spow(PT, m) / (S + PT + w * P); Rt3 = _spow(P, m) / (S + P + w * PT)
    # dichoptic
    Lt4 = _spow(T, m) / (S + T + w * P); Rt4 = _spow(P, m) / (S + P + w * T)
    Rn4 = _spow(P, m) / (S + P)
    Lt = jnp.select([c == 1, c == 2, c == 3, c == 4], [Lt1, Lt2, Lt3, Lt4])
    Rt = jnp.select([c == 1, c == 2, c == 3, c == 4], [zero, Lt2, Rt3, Rt4])
    Ln = jnp.select([c == 1, c == 2, c == 3, c == 4], [Ln1, Ln2, Ln2, zero])
    Rn = jnp.select([c == 1, c == 2, c == 3, c == 4], [zero, Ln2, Ln2, Rn4])
    tr = _spow(Lt + Rt, p + q) / (Z + _spow(Lt + Rt, q))
    nr = _spow(Ln + Rn, p + q) / (Z + _spow(Ln + Rn, q))
    dprime = (tr - nr) / (k / THD)
    numpyro.factor("lik", _loglik(d["ncorrect"], d["ntrials"], dprime))


MASKS = {"AC": 16.0, "RG": 64.0, "BY": 64.0}   # qmd domodellingMCS maskvals, in the data's units
CROSS = ["wAcR", "wAcB", "wRgA", "wRgB", "wByA", "wByR"]


def mcs_data(df, scale):
    """Rows per subject, condition and target level (qmd domodellingMCS). Conditions 1-3 are
    target-only (AC, RG, BY), 4-6 achromatic mask, 7-9 L-M mask, 10-12 S-(L+M) mask, each with
    targets AC, RG, BY. scale: (subject, stimulus) -> detection threshold (linear %)."""
    subjects = list(dict.fromkeys(df.Subject))
    peds = ["DET", "AC", "RG", "BY"]
    tars = ["AC", "RG", "BY"]
    g = df.groupby(["Subject", "PedestalType", "TargetType", "TargetContrast"]).IsCorrect.agg(
        ["sum", "size"]).reset_index()
    cond = np.array([peds.index(a) * 3 + tars.index(b) + 1 for a, b in zip(g.PedestalType, g.TargetType)])
    tsc = np.array([scale[(a, b)] for a, b in zip(g.Subject, g.TargetType)])
    ped = np.array([0.0 if pt == "DET" else MASKS[pt] / scale[(sj, pt)]
                    for sj, pt in zip(g.Subject, g.PedestalType)])
    return dict(ncorrect=g["sum"].values.astype(float), ntrials=g["size"].values.astype(float),
                ped=ped, tar=g.TargetContrast.values / tsc, c=cond,
                s=g.Subject.map({k: i for i, k in enumerate(subjects)}).values.astype(int),
                nsub=len(subjects), subjects=subjects)


def mcs_model(d, fixed, fix_c9=False):
    """qmd stanmodelspecification2. fixed: stimulus -> (pnum, q, m, S, Z, w, k), the MAPs of the
    Experiment 1 fits (pnum = MAP of pmu + qmu). The code's condition 9 (S-(L+M) target, L-M
    mask) uses S in place of q in the Stage 2 denominator exponent; fix_c9=False keeps that, as
    in the code; fix_c9=True uses q, as in every other condition (a variant)."""
    import numpyro
    import numpyro.distributions as dist
    _, jnp = _jax()
    n = d["nsub"]
    par = {}
    for name, hi in [("ZAc", 1), ("ZRg", 1), ("ZBy", 1)] + [(w, 8) for w in CROSS]:
        mu = numpyro.sample(name + "mu", dist.Uniform(0, hi))
        sd = numpyro.sample(name + "sigma", dist.Uniform(1e-3, 1e3))
        with numpyro.plate("sub_" + name, n):
            v = numpyro.sample(name, dist.Uniform(0, hi))
        numpyro.factor(name + "_h", dist.Normal(mu, sd).log_prob(v).sum())
        par[name] = v[d["s"]]
    T, P, c = d["tar"], d["ped"], d["c"]
    A, R, B = (np.asarray(fixed[x], float) for x in ("AC", "RG", "BY"))
    tgt = {1: "AC", 2: "RG", 3: "BY"}
    out = []
    for cc in range(1, 13):
        t = (cc - 1) % 3 + 1
        mask = (cc - 1) // 3          # 0 none, 1 AC, 2 RG, 3 BY
        pp = {1: A, 2: R, 3: B}[t]
        Z = par["Z" + {1: "Ac", 2: "Rg", 3: "By"}[t]]
        pnum, q, m, S, _, w, k = pp
        if mask == 0:
            Lt = _spow(T, m) / (S + T); Rt = 0.0; Ln = 0.0; Rn = 0.0
        elif mask == t:
            Lt = _spow(T, m) / (S + T + w * P)
            Rt = _spow(P, m) / (S + P + w * T)
            Ln = 0.0
            Rn = _spow(P, m) / (S + P)
        else:
            wname = "w" + {1: "Ac", 2: "Rg", 3: "By"}[t] + {1: "A", 2: "R", 3: "B"}[mask]
            Lt = _spow(T, m) / (S + T + par[wname] * P); Rt = 0.0; Ln = 0.0; Rn = 0.0
        qd = q
        if cc == 9 and not fix_c9:
            qd = S
        tr = _spow(Lt + Rt, pnum) / (Z + _spow(Lt + Rt, qd))
        nr = _spow(jnp.asarray(Ln + Rn) * jnp.ones_like(T), pnum) / (Z + _spow(jnp.asarray(Ln + Rn) * jnp.ones_like(T), qd))
        out.append((tr - nr) / (k / THD))
    dprime = jnp.select([c == i for i in range(1, 13)], out)
    numpyro.factor("lik", _loglik(d["ncorrect"], d["ntrials"], dprime))


def sample(model, args, seed, warmup, samples, chains=4, **kw):
    """NUTS draws; returns a dict of arrays of the pooled samples and the sampler diagnostics."""
    import jax
    from numpyro.infer import MCMC, NUTS
    from numpyro.diagnostics import summary
    mcmc = MCMC(NUTS(model, **kw), num_warmup=warmup, num_samples=samples, num_chains=chains,
                chain_method="parallel" if jax.local_device_count() >= chains else "sequential",
                progress_bar=False)
    mcmc.run(jax.random.PRNGKey(seed), *args)
    s = {k: np.asarray(v) for k, v in mcmc.get_samples().items()}
    grouped = mcmc.get_samples(group_by_chain=True)
    diag = summary({k: v for k, v in grouped.items() if k.endswith("mu")})
    div = int(np.asarray(mcmc.get_extra_fields()["diverging"]).sum())
    return s, diag, div


def map_estimate(x, n=512):
    """Mode of a Gaussian kernel density with R's nrd0 bandwidth (bayestestR::map_estimate)."""
    x = np.asarray(x, float)
    sd = x.std(ddof=1)
    iqr = np.subtract(*np.percentile(x, [75, 25]))
    lo = min(sd, iqr / 1.34) if iqr > 0 else sd
    bw = 0.9 * lo * len(x) ** -0.2
    grid = np.linspace(x.min() - 3 * bw, x.max() + 3 * bw, n)
    xs = np.sort(x)
    # binned density for speed: histogram on a fine grid, then Gaussian smoothing
    edges = np.linspace(grid[0], grid[-1], 4097)
    h, _ = np.histogram(xs, edges)
    centres = (edges[:-1] + edges[1:]) / 2
    dens = np.array([np.sum(h * np.exp(-0.5 * ((g - centres) / bw) ** 2)) for g in grid])
    return float(grid[np.argmax(dens)])


def hdi(x, prob=0.95):
    """Shortest interval holding prob of the samples (bayestestR::hdi)."""
    xs = np.sort(np.asarray(x, float))
    n = len(xs)
    m = int(np.ceil(prob * n))
    widths = xs[m - 1:] - xs[:n - m + 1]
    i = int(np.argmin(widths))
    return float(xs[i]), float(xs[i + m - 1])


def eti(x, prob=0.95):
    a = (1 - prob) / 2
    return tuple(float(v) for v in np.quantile(x, [a, 1 - a]))
