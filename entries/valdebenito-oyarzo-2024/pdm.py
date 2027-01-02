"""Loading, mixed models and cognitive models for OPENNEURO:ds004917 (behaviour).

Valdebenito-Oyarzo et al. (2024), PLOS Biology, doi:10.1371/journal.pbio.3002452.

The BIDS events give, per trial, the hidden proportion `a`, the visible share of the left option
`pv`, the choice (`response`, 1 left and 2 right, fMRI files only), the reaction time and the
feedback. They do not give the rewards. The rewards come from the authors' own R workspace,
model_fMRI_23082022.RData (OSF component yptue), which stores the data they passed to JAGS. It is
read into memory and checked against its MD5.

Where the methods come from:

- Simple measures and mixed models: fmri_paper_V2_OSF.R (OSF yptue, file qut7d, 2023-04-04), as the
  claims file gives them. `fit_glmm` maximises the Laplace approximation of the likelihood, which is
  what lme4's glmer does by default. Standard errors come from the Hessian of the deviance, as in
  glmer.
- Cognitive models: Eqs 1 to 18 of the paper ("methods" form) and the deposited JAGS files ("code"
  form). Eq 8 is a logistic of beta_1 * (U - beta_0), the code's of beta_0 + beta_1 * U.
- Sampling: JAGS through pyjags, 3 chains, burn-in 10,000, 10,000 samples per chain thinned by 10
  (Methods, Statistical analysis of the behavior). The 1,000 steps of adaptation before the burn-in
  are the default of run.jags.
- Group mean of tau_i: in the "methods" form participants' tau_i are normal and cut at zero, so the
  group parameter mu.tau_i is the location and not the mean. `truncated_mean` gives the mean at each
  posterior sample, as the criterion of fig2d-tau-i-above-one states it.
- DIC is the mean deviance plus half its variance (fmri_paper_V2_OSF.R). LOOIC is Pareto smoothed
  importance sampling as in the loo package, written out in `looic`.

Assumptions (the paper and its code leave these open; the claims file lists the readings):

- Prediction error model: tau_i on a trial is the participant's tau_i plus beta_valency * win and
  beta_ppe * PPE of the preceding trial, floored at zero, since a negative share of the hidden area
  has no meaning in Eqs 1 to 3.
- Discount model: the probability of each option is its objective value, visible part plus half the
  hidden part, minus delta * Pa / 2 (Levy et al. 2010, SV = (p - beta * A / 2) * v^alpha), kept
  inside 0 and 1. delta can be negative, so its group mean has the prior of Wr and beta.
"""

from __future__ import annotations

import gzip
import hashlib
import io
import os
import re
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
from scipy import optimize, stats

DATASET, VERSION = "ds004917", "1.0.1"
API = "https://openneuro.org/crn/graphql"
OSF_RDATA = "https://osf.io/download/vmz4r/"
OSF_MD5 = "e21460357ed87b8864a784eef348ca41"
KEY = "valdebenito-oyarzo-2024"


def seed_of(claim: str) -> int:
    return zlib.crc32(f"{KEY}/{claim}".encode())


BLUE, ORANGE, AQUA, GREY = "#257de0", "#f47230", "#00b894", "#9c9c9c"


def style():
    import matplotlib.pyplot as plt
    plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#9c9c9c", "font.size": 9,
                         "axes.labelcolor": "#191919", "xtick.color": "#666666", "ytick.color": "#666666", "axes.titlesize": 10,
                         "legend.frameon": False, "axes.grid": True, "grid.color": "#efefef", "axes.axisbelow": True,
                         "figure.constrained_layout.use": True})
    return plt


# ---------------------------------------------------------------- loading

def list_files(version: str = VERSION) -> dict:
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size id directory urls } } }' % (DATASET, version))
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def fetch(f: dict, tries: int = 4) -> bytes:
    for k in range(tries):
        try:
            r = requests.get(f["urls"][0], timeout=180)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise


def load_events(files: dict) -> dict:
    """{(subject, 'func' or 'eeg'): events table} for every events.tsv of a snapshot."""
    names = sorted(n for n in files if n.endswith("_events.tsv"))
    with ThreadPoolExecutor(8) as ex:
        raw = list(ex.map(lambda n: fetch(files[n]), names))
    return {(n[4:6], n.split("/")[1]): pd.read_csv(io.BytesIO(b), sep="\t") for n, b in zip(names, raw)}


def trials_of(ev: pd.DataFrame) -> pd.DataFrame:
    """One row per trial: the options (code 10), the waiting time (20) and the feedback (30 or 31)."""
    t = ev[ev.value == 10].reset_index(drop=True)
    fb = ev[ev.value.isin([30, 31])].reset_index(drop=True)
    j = np.searchsorted(fb.onset.values, t.onset.values)
    nxt = np.append(t.onset.values[1:], np.inf)
    ok = (j < len(fb)) & (fb.onset.values[np.minimum(j, len(fb) - 1)] < nxt)
    j = np.minimum(j, len(fb) - 1)
    return pd.DataFrame(dict(onset=t.onset, rt=pd.to_numeric(t.rt) / 1000, response=pd.to_numeric(t.response),
                             a=t.a.astype(float), pv=t.pv.astype(float), p=t.p.astype(float),
                             fb_onset=np.where(ok, fb.onset.values[j], np.nan),
                             win=np.where(ok, (fb.value.values[j] == 31).astype(float), np.nan)))


def load_osf() -> pd.DataFrame:
    """The data the authors gave to JAGS: y (left = 1), idSub, Rw (left reward), PV = pv * (1 - a), Am = a."""
    raw = requests.get(OSF_RDATA, timeout=600).content
    md5 = hashlib.md5(raw).hexdigest()
    if md5 != OSF_MD5:
        raise ValueError(f"the OSF workspace has changed: md5 {md5}")
    b = gzip.decompress(raw)
    at = b.find(b'"y" <- c(')
    out = {}
    for k in ("y", "idSub", "Rw", "PV", "Am"):
        m = re.compile(rb'"%s" <- c\(([^)]*)\)' % k.encode()).search(b, at)
        out[k] = np.array([float(x) for x in m.group(1).replace(b"L", b"").split(b",")])
    return pd.DataFrame(out)


def link(osf: pd.DataFrame, events: dict) -> pd.DataFrame:
    """Match each participant of the workspace to a BIDS subject by the sequence of (a, pv)."""
    func = {s: trials_of(e) for (s, k), e in events.items() if k == "func"}
    rows = []
    for i, g in osf.groupby("idSub"):
        pv = g.PV.values / (1 - g.Am.values)
        n = {s: int(((np.abs(t.a.values - g.Am.values) < 1e-3) & (np.abs(t.pv.values - pv) < 2e-3)).sum())
             for s, t in func.items()}
        best, second = sorted(n, key=n.get)[::-1][:2]
        same = int(((func[best].response.values == 1) == (g.y.values == 1)).sum())
        rows.append((int(i), best, n[best], n[second], same, len(g)))
    return pd.DataFrame(rows, columns=["osf_id", "subject", "match", "next_best", "same_choice", "n"])


def fmri_table(events: dict, osf: pd.DataFrame | None = None, links: pd.DataFrame | None = None) -> pd.DataFrame:
    """All trials of the fMRI session. `o` is the left reward, from the workspace through the link."""
    out = []
    for (s, k), e in sorted(events.items()):
        if k != "func":
            continue
        t = trials_of(e)
        t.insert(0, "sub", s)
        t["trial"] = np.arange(len(t))
        if osf is not None:
            i = links.osf_id[links.subject == s].iloc[0]
            t["o"] = osf.Rw.values[osf.idSub.values == i]
        out.append(t)
    d = pd.concat(out, ignore_index=True)
    d["y"] = (d.response == 1).astype(int)
    d["amb"] = (d.a > 0).astype(int)
    d["major"] = (((d.pv > .5) & (d.y == 1)) | ((d.pv < .5) & (d.y == 0))).astype(int)   # MayorP of the code
    d["tie"] = np.isclose(d.pv, .5)                                                      # equal visible shares
    d["s"] = d["sub"].astype("category").cat.codes
    return d


# ---------------------------------------------------------------- mixed logit model

def fit_glmm(y, X, group, Z=None, names=None, starts=2):
    """Binomial (logit) mixed model with correlated random effects Z by group, Laplace approximation (glmer)."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    Z = X if Z is None else np.asarray(Z, float)
    g = pd.factorize(np.asarray(group))[0]
    G, p, q = g.max() + 1, X.shape[1], Z.shape[1]
    n = np.bincount(g).max()
    pos = np.concatenate([np.arange(c) for c in np.bincount(g)])
    order = np.argsort(g, kind="stable")
    Y, W = np.zeros((G, n)), np.zeros((G, n))
    XX, ZZ = np.zeros((G, n, p)), np.zeros((G, n, q))
    gi = g[order]
    Y[gi, pos], W[gi, pos], XX[gi, pos], ZZ[gi, pos] = y[order], 1, X[order], Z[order]
    tri = np.tril_indices(q)
    state = {"u": np.zeros((G, q))}

    def dev(par, keep=True):
        L = np.zeros((q, q))
        L[tri] = par[p:]
        A = ZZ @ L
        off = XX @ par[:p]
        u = state["u"]

        def pen(u):
            eta = off + np.einsum("gnq,gq->gn", A, u)
            return eta, (-2 * W * (Y * eta - np.logaddexp(0, eta))).sum(1) + (u ** 2).sum(1)
        eta, f = pen(u)
        for _ in range(60):
            mu = 1 / (1 + np.exp(-eta))
            grad = np.einsum("gnq,gn->gq", A, W * (Y - mu)) - u
            H = np.einsum("gnq,gn,gnr->gqr", A, W * mu * (1 - mu), A) + np.eye(q)
            step = np.linalg.solve(H, grad[..., None])[..., 0]
            s = np.ones(G)
            for _ in range(12):
                e2, f2 = pen(u + s[:, None] * step)
                bad = f2 > f + 1e-10
                if not bad.any():
                    break
                s[bad] /= 2
            s[f2 > f + 1e-10] = 0
            u = u + s[:, None] * step
            eta, f = pen(u)
            if np.abs(s[:, None] * step).max() < 1e-9:
                break
        mu = 1 / (1 + np.exp(-eta))
        H = np.einsum("gnq,gn,gnr->gqr", A, W * mu * (1 - mu), A) + np.eye(q)
        if keep:
            state["u"] = u
        return f.sum() + np.linalg.slogdet(H)[1].sum(), u, L

    fun = lambda par: dev(par)[0]
    b0 = np.zeros(p)
    for _ in range(25):                                     # fixed-effects logit as the start
        mu = 1 / (1 + np.exp(-X @ b0))
        b0 = b0 + np.linalg.solve((X * (mu * (1 - mu))[:, None]).T @ X + 1e-8 * np.eye(p), X.T @ (y - mu))
    best = None
    for k in range(starts):
        state["u"] = np.zeros((G, q))
        L0 = np.eye(q) * (1.0 if k == 0 else .3)
        r = optimize.minimize(fun, np.r_[b0, L0[tri]], method="L-BFGS-B",
                              options=dict(maxiter=600, maxfun=200000, ftol=1e-12, gtol=1e-5))
        r = optimize.minimize(fun, r.x, method="BFGS", options=dict(maxiter=200, gtol=1e-4))
        if best is None or r.fun < best.fun:
            best = r
    d, u, L = dev(best.x)
    m = len(best.x)                                         # Hessian by central differences
    h = 1e-3 * np.maximum(1, np.abs(best.x))
    E = np.diag(h)
    H = np.zeros((m, m))
    f0 = fun(best.x)
    for i in range(m):
        H[i, i] = (fun(best.x + E[i]) - 2 * f0 + fun(best.x - E[i])) / h[i] ** 2
        for j in range(i):
            H[i, j] = H[j, i] = (fun(best.x + E[i] + E[j]) - fun(best.x + E[i] - E[j])
                                 - fun(best.x - E[i] + E[j]) + fun(best.x - E[i] - E[j])) / (4 * h[i] * h[j])
    V = np.linalg.pinv(H / 2, rcond=1e-9, hermitian=True)[:p, :p]
    L_ = np.zeros((q, q)); L_[tri] = best.x[p:]             # fixed-effects information given theta (RX in lme4)
    eta = XX @ best.x[:p] + np.einsum("gnq,gq->gn", ZZ @ L_, u)
    w = W / (1 + np.exp(-eta)) / (1 + np.exp(eta))
    A = ZZ @ L_
    I = np.einsum("gnp,gn,gnr->pr", XX, w, XX)
    B = np.einsum("gnq,gn,gnp->gqp", A, w, XX)
    C = np.einsum("gnq,gn,gnr->gqr", A, w, A) + np.eye(q)
    Vrx = np.linalg.inv(I - np.einsum("gqp,gqr->pr", B, np.linalg.solve(C, B)))
    se, se_rx = np.sqrt(np.clip(np.diag(V), 0, None)), np.sqrt(np.diag(Vrx))
    beta = best.x[:p]
    with np.errstate(divide="ignore", invalid="ignore"):
        z = beta / se
    sv = np.linalg.svd(L_, compute_uv=False)
    tab = pd.DataFrame(dict(beta=beta, se=se, z=z, p=2 * stats.norm.sf(np.abs(z)), se_rx=se_rx,
                            p_rx=2 * stats.norm.sf(np.abs(beta / se_rx))), index=names or range(p))
    return dict(table=tab, loglik=-d / 2, df_resid=len(y) - m, ranef=u @ L_.T, singular=bool(sv.min() < 1e-3),
                aic=d + 2 * m, groups=pd.unique(np.asarray(group)[order]))


def wilcoxon(x):
    """Wilcoxon signed-rank test as R's wilcox.test does with ties or zeros: zeros dropped, normal
    approximation with continuity correction."""
    x = np.asarray(x, float)
    x = x[np.abs(x) > 1e-12]
    r = stats.rankdata(np.round(np.abs(x), 10))
    n, V = len(x), r[x > 0].sum()
    _, c = np.unique(r, return_counts=True)
    sd = np.sqrt(n * (n + 1) * (2 * n + 1) / 24 - (c ** 3 - c).sum() / 48)
    d = V - n * (n + 1) / 4
    return 2 * stats.norm.sf(np.abs(d - np.sign(d) * .5) / sd), V, n


# ---------------------------------------------------------------- cognitive models

_PRI = {"methods": {"tau": "dunif(0.01,100)", "alpha": ("dunif(0.01,100)", "dunif(0.001,100)"), "gamma": "dunif(0.01,100)",
                    "T": "T(0,)", "kappa": "dunif(0.001,100)"},
        "code": {"tau": "dunif(0,100)", "alpha": ("dunif(0.1,5)", "dunif(0.001,1)"), "gamma": "dunif(0.1,10)",
                 "T": "", "kappa": "dunif(0.001,30)"}}
MODELS = ("logit", "null", "tau", "tau_b", "Wr", "pe_ac", "pe_ad", "pe_bc", "pe_bd", "disc_a", "disc_b")


BURN = {"logit": 20000, "tau_b": 20000}                      # fmri_paper_V2_OSF.R; the others 10,000


def jags_code(model: str, form: str = "methods"):
    """The JAGS text of a model and its participant-level parameters. pe_xy: x is the tau_i used in the
    prediction error (a the participant's, b one), y the preceding trial (c any, d ambiguity only)."""
    if model == "logit":                                    # Modelo_logic_bayesiano.txt
        pr = "\n".join(f" b{k}[S] ~ dnorm(mu.b{k},1/sigma.b{k}^2)" for k in range(6))
        hy = "\n".join(f"mu.b{k} ~ dnorm(0,{'0.001' if k < 2 else '0.0001'})\nsigma.b{k} ~ dunif(0.0001,100)" for k in range(6))
        return ("model {\nfor (S in 1:Nsubj) {\n" + pr + "\n}\nfor (i in 1:Ntotal) {\n"
                " y[i] ~ dbern(ilogit(b0[id[i]] + b1[id[i]]*pv[i] + b2[id[i]]*RwZ[i] + b3[id[i]]*pv[i]*AmZ[i]"
                " + b4[id[i]]*RwZ[i]*AmZ[i] + b5[id[i]]*AmZ[i]))\n}\n" + hy + "\n}"), [f"b{k}" for k in range(6)]
    P, T = _PRI[form], _PRI[form]["T"]
    par, pri, hyp = [], [], []

    def add(name, trunc, mu, sd="dunif(0.001,100)"):
        par.append(name)
        pri.append(f" {name}[S] ~ dnorm(mu.{name},1/sigma.{name}^2){trunc}")
        hyp.extend([f"mu.{name} ~ {mu}", f"sigma.{name} ~ {sd}"])
    N = "dnorm(0,0.0001)"
    wr_code = model == "Wr" and form == "code"
    if model in ("tau", "tau_b", "Wr") or model.startswith("pe"):
        add("tau", T, P["tau"])
    add("alpha", T, "dunif(0.8,1.2)" if wr_code else P["alpha"][0], P["alpha"][1])
    if model != "disc_b":
        add("gamma", "T(0.001,100)" if wr_code else T, P["gamma"])
    add("t0", "", N)
    add("t1", "", N)
    body = []
    tb = "0.5"
    if model == "tau_b":
        par.append("taub")
        pri.append(" taub[S] ~ dbeta(mu.taub*k.taub,(1-mu.taub)*k.taub)")
        hyp.extend(["mu.taub ~ dbeta(1,1)", f"k.taub ~ {P['kappa']}"])
        tb = "taub[id[i]]"
    eL = eR = "alpha[id[i]]"
    if model == "Wr":                                       # Eq 7; the code weights Wr by Pa
        add("Wr", "", N)
        w = "Am[i]" if form == "code" else "amb[i]"
        eL, eR = f"(alpha[id[i]]+{w}*big[i]*Wr[id[i]])", f"(alpha[id[i]]+{w}*(1-big[i])*Wr[id[i]])"
    tau = "tau[id[i]]"
    if model.startswith("pe"):
        add("bv", "", N)
        add("bp", "", N)
        if model[3] == "a":
            body += [" q[i] <- (pPV[i]+pAm[i]*0.5*tau[id[i]])/(1-pAm[i]+tau[id[i]]*pAm[i])",
                     " ppe[i] <- abs(pwin[i] - (py[i]*q[i]+(1-py[i])*(1-q[i])))"]
            e = "ppe[i]"
        else:
            e = "ppe1[i]"
        body.append(f" tt[i] <- max(0, tau[id[i]] + use[i]*(bv[id[i]]*pwin[i] + bp[id[i]]*{e}))")
        tau = "tt[i]"
    if model == "null":
        body.append(" nu[i] <- PV[i]/(1-Am[i])")
    elif model.startswith("disc"):
        add("delta", "", N)
        body += [" nL[i] <- min(max(PV[i]+Am[i]/2-delta[id[i]]*Am[i]/2,0.000001),0.999999)",
                 " nR[i] <- min(max(1-PV[i]-Am[i]/2-delta[id[i]]*Am[i]/2,0.000001),0.999999)"]
    else:
        body.append(f" nu[i] <- (PV[i]+Am[i]*{tb}*{tau})/(1-Am[i]+{tau}*Am[i])")
    g = "gamma[id[i]]"
    if model == "disc_a":
        U = (f"Rw[i]^{eL}*nL[i]^{g}/((nL[i]^{g}+(1-nL[i])^{g})^(1/{g})) - "
             f"(1-Rw[i])^{eR}*nR[i]^{g}/((nR[i]^{g}+(1-nR[i])^{g})^(1/{g}))")
    elif model == "disc_b":
        U = f"Rw[i]^{eL}*nL[i] - (1-Rw[i])^{eR}*nR[i]"
    else:
        U = f"(Rw[i]^{eL}*nu[i]^{g} - (1-Rw[i])^{eR}*(1-nu[i])^{g})/((nu[i]^{g}+(1-nu[i])^{g})^(1/{g}))"
    if form == "methods":
        lin = "t1[id[i]]*(U[i]-t0[id[i]])"                  # Eq 8
    else:
        lin = "t1[id[i]]*U[i]" if model == "tau_b" else "t0[id[i]]+t1[id[i]]*U[i]"
    # Trials are sorted with the ambiguous ones first (jags_data gives the order), and the others get their own loop
    # without the ambiguity parameters: the same likelihood, without evaluating terms that Pa = 0 cancels.
    def loop(rng, lines, u):
        return f"for (i in {rng}) {{\n" + "\n".join(lines) + f"\n U[i] <- {u}\n y[i] ~ dbern(ilogit({lin}))\n}}\n"
    Un = f"(Rw[i]^alpha[id[i]]*wn[i] - (1-Rw[i])^alpha[id[i]]*(1-wn[i]))" if model == "disc_b" else \
         f"(Rw[i]^alpha[id[i]]*PV[i]^{g} - (1-Rw[i])^alpha[id[i]]*(1-PV[i])^{g})/((PV[i]^{g}+(1-PV[i])^{g})^(1/{g}))"
    Un = Un.replace("wn[i]", "PV[i]")
    return ("model {\nfor (S in 1:Nsubj) {\n" + "\n".join(pri) + "\n}\n" + loop("1:Namb", body, U)
            + loop("(Namb+1):Ntotal", [], Un) + "\n".join(hyp) + "\n}"), par


def jags_data(d: pd.DataFrame, y=None) -> dict:
    """Arrays for the models, with the preceding trial's outcome for the prediction error models."""
    y = d.y.values if y is None else np.asarray(y)
    z = lambda x: (x - x.mean()) / x.std(ddof=1)
    PV = d.pv.values * (1 - d.a.values)
    prev = np.r_[-1, np.arange(len(d) - 1)]
    first = np.r_[True, d.s.values[1:] != d.s.values[:-1]]
    prev[first] = np.flatnonzero(first)                     # the first trial of a run gets no adjustment
    nu1 = PV + d.a.values / 2
    ch1 = np.where(y == 1, nu1, 1 - nu1)
    win = d.win.values
    return dict(y=y.astype(int), id=d.s.values + 1, pv=d.pv.values, PV=PV, Am=d.a.values, amb=(d.a.values > 0).astype(float),
                Rw=d.o.values, RwZ=z(d.o.values), AmZ=z(d.a.values), big=(d.o.values >= .5).astype(float),
                pPV=PV[prev], pAm=d.a.values[prev], pwin=win[prev], py=y[prev].astype(float),
                ppe1=np.abs(win - ch1)[prev], use_c=(~first).astype(float),
                use_d=((~first) & (d.a.values[prev] > 0)).astype(float))


def _chain(job):
    import pyjags
    code, data, par, form, seed, chain, adapt, burn, n, thin = job
    r = np.random.default_rng([seed, chain])
    init = {".RNG.name": ["base::Super-Duper", "base::Wichmann-Hill", "base::Mersenne-Twister"][chain % 3],
            ".RNG.seed": int(r.integers(1, 2 ** 30))}
    for k, lo, hi in (("tau", .4, 1.2), ("alpha", .81, 1.1), ("gamma", .7, 1.5), ("t1", 4, 10), ("taub", .4, .6)):
        if k in par:
            init[f"mu.{k}"] = float(r.uniform(lo, hi))
    mon = [f"mu.{k}" for k in par] + (["sigma.tau"] if "tau" in par else []) + par
    m = pyjags.Model(code, data=data, chains=1, adapt=adapt, init=[init], progress_bar=False)
    m.sample(burn, vars=[])
    s = m.sample(n, vars=mon, thin=thin)
    return {k: v[..., 0] for k, v in s.items()}


def run_jobs(jobs: dict, workers: int = 4, chains: int = 3) -> dict:
    """jobs: {key: (model, form, data, seed, short)}. Returns {key: {parameter: array (chains, draws[, participants])}}.
    `short` fits (one chain, burn-in 2,000, 6,000 samples thinned by 6) serve only to show how much the seed
    matters, and as the variant of the recovery test."""
    flat, where = [], []
    for key, (model, form, data, seed, short) in jobs.items():
        code, par = jags_code(model, form)
        dd = dict(data)
        if model.startswith("pe"):
            dd["use"] = dd["use_" + model[4]]
        order = np.argsort(data["Am"] == 0, kind="stable")          # ambiguous trials first
        dd = {k: v[order] for k, v in dd.items() if re.search(rf"\b{k}\[", code)}
        dd.update(Ntotal=len(data["y"]), Nsubj=int(data["id"].max()))
        if model != "logit":
            dd["Namb"] = int((data["Am"] > 0).sum())
        for c in range(1 if short else chains):
            flat.append((code, dd, par, form, seed, c, 1000) + ((2000, 6000, 6) if short else (BURN.get(model, 10000), 10000, 10)))
            where.append((key, c))
    out = {k: [None] * (1 if j[4] else chains) for k, j in jobs.items()}
    with ProcessPoolExecutor(workers) as ex:
        for (key, c), s in zip(where, ex.map(_chain, flat, chunksize=1)):
            out[key][c] = s
    res = {}
    for key, ch in out.items():
        group = lambda k: k.startswith(("mu.", "sigma."))
        res[key] = {k: np.stack([c[k][0] if group(k) else c[k] for c in ch]) for k in ch[0]}
        for k in res[key]:                                  # participants last
            if not group(k):
                res[key][k] = np.moveaxis(res[key][k], 1, 2)
    return res


def predict(model: str, form: str, s: dict, data: dict):
    """P(left) per draw and trial, from the participant-level draws."""
    i = data["id"] - 1
    g = lambda k: s[k].reshape(-1, s[k].shape[-1])[:, i]
    if model == "logit":
        pv, R, A = data["pv"], data["RwZ"], data["AmZ"]
        eta = g("b0") + g("b1") * pv + g("b2") * R + g("b3") * pv * A + g("b4") * R * A + g("b5") * A
        return 1 / (1 + np.exp(-eta))
    PV, Am, R, amb, big = (data[k] for k in ("PV", "Am", "Rw", "amb", "big"))
    eL = eR = g("alpha")
    if model == "Wr":
        w = Am if form == "code" else amb
        eL, eR = eL + w * big * g("Wr"), eR + w * (1 - big) * g("Wr")
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        if model.startswith("disc"):
            dl = g("delta") * Am / 2
            nL, nR = np.clip(PV + Am / 2 - dl, 1e-6, 1 - 1e-6), np.clip(1 - PV - Am / 2 - dl, 1e-6, 1 - 1e-6)
        else:
            t = 0 if model == "null" else g("tau")
            if model.startswith("pe"):
                if model[3] == "a":
                    q = (data["pPV"] + data["pAm"] * .5 * t) / (1 - data["pAm"] + t * data["pAm"])
                    e = np.abs(data["pwin"] - np.where(data["py"] == 1, q, 1 - q))
                else:
                    e = data["ppe1"]
                t = np.maximum(0, t + data["use_" + model[4]] * (g("bv") * data["pwin"] + g("bp") * e))
            tb = g("taub") if model == "tau_b" else .5
            nL = (PV + Am * tb * t) / (1 - Am + t * Am)
            nR = 1 - nL
        if model == "disc_b":
            pL, pR = nL, nR
        else:
            gm = g("gamma")
            pi = lambda n: n ** gm / (n ** gm + (1 - n) ** gm) ** (1 / gm)
            pL, pR = pi(nL), pi(nR)
        U = R ** eL * pL - (1 - R) ** eR * pR
    if form == "methods":
        eta = g("t1") * (U - g("t0"))
    else:
        eta = g("t1") * U + (0 if model == "tau_b" else g("t0"))
    return 1 / (1 + np.exp(-np.clip(eta, -700, 700)))


def loglik(model, form, s, data):
    p = np.clip(predict(model, form, s, data), 1e-300, 1 - 1e-16)
    return np.where(data["y"] == 1, np.log(p), np.log1p(-p))


def _gpd(x):
    """Generalised Pareto fit of Zhang and Stephens (2009), as in the loo package. x sorted, positive."""
    n, prior = len(x), 3
    m = 30 + int(np.sqrt(n))
    b = (1 - np.sqrt(m / (np.arange(1, m + 1) - .5))) / (prior * x[int(n / 4 + .5) - 1]) + 1 / x[-1]
    k = np.log1p(-b[:, None] * x).mean(1)
    L = n * (np.log(-b / k) - k - 1)
    w = 1 / np.exp(L - L[:, None]).sum(1)
    bm = (b * w).sum() / w.sum()
    k = np.log1p(-bm * x).mean()
    return (k * n + 5) / (n + 10), -k / bm


def looic(ll):
    """PSIS-LOO information criterion from a (draws, trials) matrix; also how many trials have Pareto k > 0.7."""
    S, n = ll.shape
    M = int(np.ceil(min(.2 * S, 3 * np.sqrt(S))))
    el, high = 0., 0
    for j in range(n):
        lw = -ll[:, j]
        lw = lw - lw.max()
        o = np.argsort(lw)
        cut = lw[o[-M - 1]]
        x = np.exp(lw[o[-M:]]) - np.exp(cut)
        if x[-1] > 1e-12 and x[0] >= 0:
            x = np.maximum(x, 1e-300)
            k, sig = _gpd(x)
            pr = (np.arange(1, M + 1) - .5) / M
            q = sig * (-np.log1p(-pr)) if abs(k) < 1e-12 else sig * np.expm1(-k * np.log1p(-pr)) / k
            lw = lw.copy()
            lw[o[-M:]] = np.minimum(np.log(q + np.exp(cut)), 0)
            high += k > .7
        a = lw - lw.max()
        el += np.log((np.exp(a) * np.exp(ll[:, j])).sum() / np.exp(a).sum())
    return -2 * el, int(high)


def fit_stats(model, form, s, data):
    ll = loglik(model, form, s, data)
    D = -2 * ll.sum(1)
    l, k = looic(ll)
    return dict(DIC=D.mean() + D.var(ddof=1) / 2, LOOIC=l, deviance=D.mean(), sd=D.std(ddof=1), high_k=k)


def hdi(x, mass=.95):
    """Shortest interval (HDIofMCMC.r)."""
    x = np.sort(np.ravel(x))
    n = int(np.ceil(mass * len(x)))
    w = x[n:] - x[:-n]
    i = np.argmin(w)
    return x[i], x[i + n]


def p_mcmc(x, ref=0.):
    x = np.ravel(x)
    return min(1., 2 * min((x > ref).mean(), (x < ref).mean()))


def truncated_mean(mu, sigma):
    """Mean of a normal(mu, sigma) cut at zero, at each posterior sample: mu + sigma * dnorm(mu / sigma) / pnorm(mu / sigma)
    (criterion of fig2d-tau-i-above-one)."""
    z = mu / sigma
    return mu + sigma * np.exp(stats.norm.logpdf(z) - stats.norm.logcdf(z))


def rhat(x):
    """Gelman-Rubin statistic of (chains, draws)."""
    n = x.shape[1]
    if x.shape[0] == 1:
        return float("nan")
    W, B = x.var(1, ddof=1).mean(), n * x.mean(1).var(ddof=1)
    return np.sqrt(((n - 1) / n * W + B / n) / W)


def summ(x, ref=0.):
    lo, hi = hdi(x)
    return dict(mean=x.mean(), lo=lo, hi=hi, p=p_mcmc(x, ref), rhat=rhat(x))
