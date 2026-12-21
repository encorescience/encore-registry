"""Loading and measures for Sedlinska et al. (2023) on OSF:73huk.

Dataset: OSF project 73huk ("Transcranial direct-current stimulation enhances
Pavlovian tendencies during intermittent loss of control"), osfstorage, every file
read at version 1; the target list dates the project at published_version
2022-12-16T11:16:00.169960 (OSF:73huk/2022-12-16T11:16:00.169960).

Files are listed through OSF's API v2, read into memory at version 1 with fsspec
(size given, as docs/archives/osf.md requires) and checked against the SHA-256 of
that version. Nothing is written to disk.

Where each parameter comes from is said beside it:
- "criterion": the claim's criterion in claims/sedlinska-2023.yaml;
- "paper, <section>": the published text (paper/ in the registry);
- "manuscript": the authors' manuscript deposited in the dataset
  (04 Manuscript/...pdf), used only for the model equations that the flattened
  published text lost;
- "assumption": a choice the paper leaves open, said why;
- "standard": a choice that cannot change a result.
"""
import hashlib
import io
import zlib

import fsspec
import numpy as np
import pandas as pd
import requests

GUID = "73huk"
PUBLISHED_VERSION = "2022-12-16T11:16:00.169960"
PIN_VERSION = 1  # every file of the project is at version 1 in the target list
API = "https://api.osf.io/v2"
KEY = "sedlinska-2023"

_fs = fsspec.filesystem("http")
_session = requests.Session()


def seed(claim, k=0):
    """Seed of a claim's generator (protocol, Write the entry)."""
    return zlib.crc32(f"{KEY}/{claim}".encode()) + k


def _pages(url):
    while url:
        js = _session.get(url, params=None, timeout=60).json()
        yield from js["data"]
        url = js["links"].get("next")


def list_files():
    """Every file in the project's OSF Storage: path, id, current version, size, hashes, download."""
    rows = []
    for prov in _pages(f"{API}/nodes/{GUID}/files/"):
        stack = [prov["relationships"]["files"]["links"]["related"]["href"]]
        while stack:
            for it in _pages(stack.pop() + "?page[size]=100"):
                a = it["attributes"]
                if a["kind"] == "folder":
                    stack.append(it["relationships"]["files"]["links"]["related"]["href"])
                else:
                    rows.append(dict(provider=a["provider"], path=a["materialized_path"].lstrip("/"),
                                     id=it["id"], current_version=a["current_version"], size=a["size"],
                                     md5=a["extra"]["hashes"]["md5"], sha256=a["extra"]["hashes"]["sha256"],
                                     download=it["links"]["download"]))
    return pd.DataFrame(rows).sort_values("path").reset_index(drop=True)


def _version1(row):
    """Size and SHA-256 of version 1 of a file (the listing gives the current version's)."""
    if row["current_version"] == PIN_VERSION:
        return row["size"], row["sha256"]
    vs = _session.get(f"{API}/files/{row['id']}/versions/", timeout=60).json()["data"]
    v = [x for x in vs if str(x["id"]) == str(PIN_VERSION)][0]["attributes"]
    rev = _session.get(row["download"].replace("osf.io/download", "files.osf.io/v1/resources/" + GUID + "/providers/osfstorage") + "?revisions", timeout=60)
    sha = [r for r in rev.json()["data"] if str(r["attributes"]["version"]) == str(PIN_VERSION)][0]["attributes"]["extra"]["hashes"]["sha256"]
    return v["size"], sha


def read(files, path):
    """Bytes of a file at version 1, checked against its SHA-256."""
    row = files.set_index("path").loc[path]
    size, sha = _version1(row)
    for attempt in range(4):  # OSF's file server answers 502 now and then; try again after a pause
        try:
            with _fs.open(row["download"] + f"?version={PIN_VERSION}", block_size=2**20, size=int(size)) as h:
                b = h.read()
            break
        except Exception:
            if attempt == 3:
                raise
            import time
            time.sleep(10 * (attempt + 1))
    if hashlib.sha256(b).hexdigest() != sha:
        raise ValueError(f"SHA-256 mismatch for {path}")
    return b


def read_csv(files, path, **kw):
    return pd.read_csv(io.BytesIO(read(files, path)), **kw)


# ---------------------------------------------------------------- behaviour

BEH = "01 Raw data/Behavioural data/"


def load_behaviour(files):
    """All trials of every participant's task file.

    Columns follow the folder's 00_README.txt: `RT_in_frames` holds the
    feedback with the go-cost (renamed `outcome`), `reward` whether the outcome
    was the frequent one (renamed `frequent`).
    """
    out = []
    for p in files.path[files.path.str.startswith(BEH) & files.path.str.endswith(".csv")]:
        df = pd.read_csv(io.BytesIO(read(files, p)), skiprows=1)
        df["file"] = p.rsplit("/", 1)[1]
        out.append(df)
    d = pd.concat(out, ignore_index=True).rename(columns={"session_index": "block", "RT_in_frames": "outcome",
                                                          "reward": "frequent"})
    d["go"] = d.response.astype(int)
    d["feedback"] = d.outcome + d.go  # without the 1 point go-cost (paper, Experimental task)
    d["win"] = (d.reward_type == "win").astype(int)
    d["go_card"] = (d.trial_type == "go").astype(int)
    d["correct"] = (d.go == d.go_card).astype(int)  # correct response fixed by the card's label (criterion)
    d["congruent"] = (d.go_card == d.win).astype(int)  # Go-to-Win and NoGo-to-Avoid (paper, Experimental task)
    d["card"] = np.select([(d.go_card == 1) & (d.win == 1), (d.go_card == 0) & (d.win == 1),
                           (d.go_card == 1) & (d.win == 0)], ["GW", "NW", "GA"], "NA")
    return d


def accuracy(d):
    """Correct responses over all trials, per participant, block and card type (paper, Model-agnostic analysis)."""
    return d.groupby(["subj", "block", "card"]).correct.mean().unstack("card")


def pavlovian_indices(d):
    """RBI = Go on Win trials / all Go; PBS = NoGo on Avoid trials / all NoGo; PPI their mean
    (paper, Model-agnostic analysis)."""
    g = d.groupby(["subj", "block"])
    rbi = g.apply(lambda x: ((x.go == 1) & (x.win == 1)).sum() / (x.go == 1).sum())
    pbs = g.apply(lambda x: ((x.go == 0) & (x.win == 0)).sum() / (x.go == 0).sum())
    out = pd.DataFrame({"RBI": rbi, "PBS": pbs})
    out["PPI"] = (out.RBI + out.PBS) / 2
    return out


# ---------------------------------------------------------------- statistics

def _contrasts(k):
    """Orthonormal contrasts for a factor with k levels."""
    c = np.eye(k) - 1.0 / k
    q, _ = np.linalg.qr(c)
    return q[:, : k - 1]


def mixed_anova(wide, levels, group):
    """Split-plot ANOVA with type III sums of squares (unweighted group means, as SPSS and JASP).

    wide: participants x cells, columns ordered as the product of `levels`
    (dict of within factor name -> number of levels, first factor slowest).
    group: array of 0/1 for each participant (the between factor, 'Stimulation').
    Gives F, p with no correction, Greenhouse-Geisser and Huynh-Feldt (criterion:
    the sphericity readings), the GG and HF epsilons and partial eta squared.
    """
    import itertools
    from scipy import stats
    names = list(levels)
    ks = [levels[n] for n in names]
    Y = np.asarray(wide, float)
    g = np.asarray(group, float)
    n, N = len(g), len(g)
    X = np.column_stack([np.ones(n), np.where(g == 1, 0.5, -0.5)])  # effect coding: type III
    XtXi = np.linalg.inv(X.T @ X)
    rows = []
    for r in range(len(names) + 1):
        for sub in itertools.combinations(range(len(names)), r):
            mats = [(_contrasts(k) if i in sub else np.ones((k, 1)) / np.sqrt(k)) for i, k in enumerate(ks)]
            C = mats[0]
            for m in mats[1:]:
                C = np.kron(C, m)
            Z = Y @ C  # n x df_effect
            B = XtXi @ X.T @ Z
            R = Z - X @ B
            sse = (R ** 2).sum()
            dfe_eff = C.shape[1]
            df_err = dfe_eff * (n - 2)
            S = R.T @ R / (n - 2)
            if dfe_eff > 1:
                gg = np.trace(S) ** 2 / (dfe_eff * np.trace(S @ S))
                hf = min(1.0, (N * dfe_eff * gg - 2) / (dfe_eff * (N - 2 - dfe_eff * gg)))
            else:
                gg = hf = 1.0
            for term, idx in (("", 0), ("Stimulation", 1)):
                ss = (B[idx] ** 2).sum() / XtXi[idx, idx]
                label = " x ".join([names[i] for i in sub] + ([term] if term else []))
                if not label:
                    continue  # the grand mean
                F = (ss / dfe_eff) / (sse / df_err)
                row = dict(effect=label, SS=ss, df1=dfe_eff, df2=df_err, F=F,
                           p=stats.f.sf(F, dfe_eff, df_err),
                           p_GG=stats.f.sf(F, dfe_eff * gg, df_err * gg),
                           p_HF=stats.f.sf(F, dfe_eff * hf, df_err * hf),
                           eps_GG=gg, eps_HF=hf, eta_p2=ss / (ss + sse))
                rows.append(row)
    return pd.DataFrame(rows).set_index("effect")


def cohen_d_between(a, b):
    """Cohen's d, a minus b, standardised by the pooled SD (criterion; the d of the
    estimation statistics the paper cites, ref. 29)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    na, nb = len(a), len(b)
    sp = np.sqrt(((na - 1) * a.var(ddof=1) + (nb - 1) * b.var(ddof=1)) / (na + nb - 2))
    return (a.mean() - b.mean()) / sp


def cohen_d_paired(x, y, sd="pooled"):
    """Within-subject d, y minus x: (a) pooled SD of the two conditions, (b) SD of the differences (criterion)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    if sd == "pooled":
        s = np.sqrt((x.var(ddof=1) + y.var(ddof=1)) / 2)
    else:
        s = (y - x).std(ddof=1)
    return (y - x).mean() / s


def bca_between(a, b, rng, n=5000):
    """d with its bias-corrected and accelerated 95% CI, 5,000 resamples (paper, Model-agnostic analysis)."""
    from scipy.stats import bootstrap
    r = bootstrap((np.asarray(a, float), np.asarray(b, float)), cohen_d_between, n_resamples=n,
                  method="BCa", random_state=rng, vectorized=False)
    return cohen_d_between(a, b), r.confidence_interval.low, r.confidence_interval.high


def bca_paired(x, y, rng, sd="pooled", n=5000):
    from scipy.stats import bootstrap
    f = lambda u, v: cohen_d_paired(u, v, sd)
    r = bootstrap((np.asarray(x, float), np.asarray(y, float)), f, n_resamples=n, paired=True,
                  method="BCa", random_state=rng, vectorized=False)
    return f(x, y), r.confidence_interval.low, r.confidence_interval.high


# ---------------------------------------------------------------- RL model

PARAMS = ("pi", "beta", "alpha", "b")
TERMS = ("intercept", "block2", "block3", "stim", "stim x block2", "stim x block3")


def model_data(d, group, cost=False, stim_coding="01"):
    """Arrays for the RL model: one row per participant and block (s), 160 trials each.

    cost False: r is the feedback (-10, 0, 10); True: the feedback with the go-cost
    (the claim's two readings of r). stim_coding "01": sham 0, active 1; "pm": -0.5 and 0.5
    (the criterion's two codings of Stimulation)."""
    d = d.sort_values(["subj", "block", "trial"])
    subj = np.sort(d.subj.unique())
    sb = d.groupby(["subj", "block"], sort=True)
    keys = list(sb.groups)
    card = np.stack([g.cardnumber.values - 1 for _, g in sb])
    go = np.stack([g.go.values for _, g in sb])
    r = np.stack([(g.outcome if cost else g.feedback).values for _, g in sb]).astype(float)
    si = np.array([np.searchsorted(subj, k[0]) for k in keys])
    blk = np.array([k[1] for k in keys])
    st = np.asarray(pd.Series(group).loc[[k[0] for k in keys]].values, float)
    if stim_coding == "pm":
        st = st - 0.5
    X = np.column_stack([np.ones(len(keys)), blk == 2, blk == 3, st, st * (blk == 2), st * (blk == 3)]).astype(float)
    return dict(card=card, go=go, r=r, subj_index=si, X=X, n_subj=len(subj), keys=keys, subjects=subj)


def rl_model(card, go, r, subj_index, X, n_subj, link="logit", block_dev=True):
    """Hierarchical Go/NoGo RL model.

    Choice rule and weights from the manuscript (Computational modeling, its equations
    1 to 4, lost in the flattened published text): p(Go) = softmax of W/beta over the two
    actions; W(Go) = Q(Go) + b + pi V, W(NoGo) = Q(NoGo); V and the eight Q values updated by
    the prediction error with learning rate alpha. Q and V start at 0 (standard choice in the
    task's models, refs. 14 and 17; assumption).
    Group level (paper, Computational modeling, last paragraph): each parameter, on its
    unbounded scale, is a regression on block 2, block 3, Stimulation and their interactions,
    plus a participant intercept, and with block_dev also a participant-by-block deviation.
    The paper does not give the hierarchy (assumption, both run): the per-participant pi the
    dataset holds (02_Midfrontal_theta_LME.csv) changes from block 1 to 3 by nearly the same
    amount in every participant of a group, as without participant-by-block deviations.
    Transforms (assumption, both run): pi and alpha logistic (link "logit", the criterion's
    standard choice) or normal CDF (link "probit"; the deposited pi changes from block 1 to 3 in
    the sham group by -0.388 on this scale, the paper's block 3 MC); beta exp, b none.
    Priors weakly informative: coefficients normal(0, 1), intercepts normal(0, 2), SDs
    half-normal(1) (assumption, criterion: "standard weakly informative choices").
    """
    import jax
    import jax.numpy as jnp
    import numpyro
    import numpyro.distributions as dist
    S, T = go.shape
    K = X.shape[1]
    raw = {}
    for p in PARAMS:
        w0 = numpyro.sample(f"{p}_w0", dist.Normal(0, 2))
        w = numpyro.sample(f"{p}_w", dist.Normal(0, 1).expand([K - 1]))
        su = numpyro.sample(f"{p}_su", dist.HalfNormal(1))
        u = numpyro.sample(f"{p}_u", dist.Normal(0, 1).expand([n_subj]))
        raw[p] = w0 + X[:, 1:] @ w + su * u[subj_index]
        if block_dev:
            se = numpyro.sample(f"{p}_se", dist.HalfNormal(1))
            e = numpyro.sample(f"{p}_e", dist.Normal(0, 1).expand([S]))
            raw[p] = raw[p] + se * e
    squash = jax.nn.sigmoid if link == "logit" else jax.scipy.stats.norm.cdf
    pi = squash(raw["pi"])
    beta = jnp.exp(raw["beta"])
    alpha = squash(raw["alpha"])
    b = raw["b"]
    numpyro.deterministic("pi_sb", pi)
    numpyro.deterministic("beta_sb", beta)
    numpyro.deterministic("alpha_sb", alpha)
    numpyro.deterministic("b_sb", b)
    idx = jnp.arange(S)

    def step(carry, xs):
        Q, V = carry  # Q: S x 4 cards x 2 actions (0 NoGo, 1 Go); V: S x 4
        c, a, rr = xs
        q = Q[idx, c]
        v = V[idx, c]
        wgo = q[:, 1] + b + pi * v
        wno = q[:, 0]
        logit = (wgo - wno) / beta
        ll = a * jax.nn.log_sigmoid(logit) + (1 - a) * jax.nn.log_sigmoid(-logit)
        Q = Q.at[idx, c, a].add(alpha * (rr - Q[idx, c, a]))
        V = V.at[idx, c].add(alpha * (rr - v))
        return (Q, V), ll

    init = (jnp.zeros((S, 4, 2)), jnp.zeros((S, 4)))
    _, ll = jax.lax.scan(step, init, (jnp.asarray(card.T), jnp.asarray(go.T), jnp.asarray(r.T)))
    numpyro.factor("ll", ll.sum())


def fit_rl(md, rng_seed, chains=6, warmup=1000, samples=1000, progress=False, **model_kw):
    """NUTS (the HMC sampler of Stan, as the paper used) in numpyro: six chains of 1,000 warm-up and
    1,000 kept samples, 6,000 in all (paper, Computational modeling)."""
    import jax
    from numpyro.infer import MCMC, NUTS
    import os
    if os.environ.get("GONOGO_QUICK"):  # development only: a short run to test the code
        chains, warmup, samples = 2, 30, 30
    kw = {k: md[k] for k in ("card", "go", "r", "subj_index", "X", "n_subj")}
    mcmc = MCMC(NUTS(rl_model, target_accept_prob=0.9), num_warmup=warmup, num_samples=samples,
                num_chains=chains, chain_method="parallel" if jax.local_device_count() >= chains else "sequential",
                progress_bar=progress)
    mcmc.run(jax.random.PRNGKey(rng_seed), **kw, **model_kw, extra_fields=("num_steps", "diverging"))
    return mcmc


def hdi(x, prob=0.95):
    x = np.sort(np.asarray(x))
    n = len(x)
    k = int(np.floor(prob * n))
    w = x[k:] - x[: n - k]
    i = int(np.argmin(w))
    return x[i], x[i + k]


def evidence_ratio(x):
    """ER+ = P(b > 0) / (1 - P(b > 0)) (paper, Computational modeling)."""
    p = np.mean(np.asarray(x) > 0)
    return np.inf if p == 1 else p / (1 - p)


COEFS = ("block2", "block3", "stim", "stim x block2", "stim x block3")


def coef_table(s):
    """MC (posterior mean), 95% HDI and evidence ratios of every group-level coefficient
    (paper, Computational modeling, last paragraph)."""
    rows = []
    for p in PARAMS:
        w = np.asarray(s[p + "_w"]).reshape(-1, len(COEFS))
        for i, term in enumerate(COEFS):
            lo, hi = hdi(w[:, i])
            er = evidence_ratio(w[:, i])
            rows.append(dict(param=p, term=term, MC=w[:, i].mean(), lo=lo, hi=hi, excludes0=(lo > 0) or (hi < 0),
                             ER_pos=er, ER_neg=1 / er if er > 0 else np.inf))
    return pd.DataFrame(rows).set_index(["param", "term"])


def pattern(t, param, want):
    """Which terms have the paper's pattern: want[term] is +1 (HDI above zero), -1 (below zero) or
    0 (HDI includes zero), the criterion's rule."""
    sub = t.loc[param]
    return {term: bool(sub.loc[term, "lo"] > 0 if v == 1 else sub.loc[term, "hi"] < 0 if v == -1
                       else not sub.loc[term, "excludes0"]) for term, v in want.items()}


def lmm_satterthwaite(df, formula, group):
    """Linear mixed model with a random intercept per participant (REML, statsmodels), with
    t tests on Satterthwaite degrees of freedom (criterion: "degrees of freedom by
    Satterthwaite"; lmerTest's method).

    The df of coefficient k is 2 (c'Cc)^2 / (g' A g), where C = (X'V^-1 X)^-1 is the
    covariance of the fixed effects, g its derivative in the two variance parameters
    (participant and residual variance) and A the inverse of the REML information
    0.5 tr(P V_i P V_j) at the estimates."""
    import warnings
    import statsmodels.formula.api as smf
    from scipy import stats
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        r = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
    X = np.asarray(r.model.exog)
    gid = pd.factorize(df[group])[0]
    Z = (gid[:, None] == np.arange(gid.max() + 1)[None, :]).astype(float)
    th = np.array([float(r.cov_re.iloc[0, 0]), float(r.scale)])
    Vd = [Z @ Z.T, np.eye(len(X))]
    V = th[0] * Vd[0] + th[1] * Vd[1]
    Vi = np.linalg.inv(V)
    C = np.linalg.inv(X.T @ Vi @ X)
    P = Vi - Vi @ X @ C @ X.T @ Vi
    info = np.array([[0.5 * np.trace(P @ Vd[i] @ P @ Vd[j]) for j in range(2)] for i in range(2)])
    A = np.linalg.inv(info)
    dC = [C @ X.T @ Vi @ Vd[i] @ Vi @ X @ C for i in range(2)]
    rows = []
    for k, name in enumerate(r.model.exog_names):
        var = C[k, k]
        gk = np.array([dC[0][k, k], dC[1][k, k]])
        dfk = 2 * var ** 2 / (gk @ A @ gk)
        t = r.fe_params.iloc[k] / np.sqrt(var)
        rows.append(dict(term=name, estimate=r.fe_params.iloc[k], se=np.sqrt(var), df=dfk, t=t,
                         p=2 * stats.t.sf(abs(t), dfk)))
    return pd.DataFrame(rows).set_index("term")


# ---------------------------------------------------------------- EEG

EEG = "01 Raw data/EEG/"
CHANNELS = ["Fpz", "Fz", "Cz", "F3", "F4", "AFz", "FCz", "TP10"]  # order of the EDF header, taken for the .easy columns (checked in the notebook)
FS = 500.0
POOL = ["Fz", "FCz", "Cz"]  # paper, Preprocessing of the EEG data
FREQS = np.array([5.17, 5.81, 6.53])  # paper, Preprocessing of the EEG data
N_CYCLES = 3.0  # Morlet parameter c = 3 (paper); c = 2 pi f sigma_t, which is MNE's n_cycles
WINDOW = (0.175, 0.350)  # paper
BASELINE = (-0.300, -0.200)  # paper
EPOCH = (-1.0, 1.0)  # assumption: long enough for 3-cycle wavelets at 5 Hz around the windows; cannot change the result
BAND = (0.1, 40.0)  # assumption: band-pass, the EDF exports' own 0.1 Hz high-pass and a standard low-pass
REJECT_UV = 150.0  # assumption: peak-to-peak limit on the pooled channel within the epoch (not given)
CUE = {k: c for c, start in (("GW", 16), ("GA", 20), ("NW", 24), ("NA", 28)) for k in range(start, start + 4)}  # EEG_triggers.xlsx: Sheet1 gives 16/20/24/28 in block 1 and 18/22/26/30 in block 3, Sheet3 the ranges 16-19, 20-23, 24-27, 28-31


def read_xlsx(files, path):
    """Rows of each sheet of an .xlsx file as lists of cell texts (stdlib only: zip and XML)."""
    import zipfile
    import xml.etree.ElementTree as ET
    m = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    z = zipfile.ZipFile(io.BytesIO(read(files, path)))
    ss = ["".join(t.text or "" for t in si.iter(m + "t")) for si in ET.fromstring(z.read("xl/sharedStrings.xml")).findall(m + "si")]
    names = [s.get("name") for s in ET.fromstring(z.read("xl/workbook.xml")).iter(m + "sheet")]
    out = {}
    for k, name in enumerate(names, 1):
        rows = []
        for row in ET.fromstring(z.read(f"xl/worksheets/sheet{k}.xml")).iter(m + "row"):
            vals = [ss[int(c.find(m + "v").text)] if c.get("t") == "s" else c.find(m + "v").text
                    for c in row.findall(m + "c") if c.find(m + "v") is not None]
            if vals:
                rows.append([v.strip() for v in vals])
        out[name] = rows
    return out


def edf_prefilter(files, path):
    """The prefiltering and physical-dimension fields of an EDF header, per signal."""
    b = read(files, path)[:256 * 64]
    n = int(b[252:256])
    lab = [b[256 + 16 * i:256 + 16 * (i + 1)].decode().strip() for i in range(n)]
    dim = 256 + n * 96
    pre = 256 + n * (16 + 80 + 8 + 8 + 8 + 8 + 8)  # label, transducer, dimension, physical and digital min and max
    return pd.DataFrame(dict(label=lab, dimension=[b[dim + 8 * i:dim + 8 * (i + 1)].decode().strip() for i in range(n)],
                             prefilter=[b[pre + 80 * i:pre + 80 * (i + 1)].decode().strip() for i in range(n)]))


def eeg_files(files):
    """Pre (block 1) and post (block 3) recordings per participant, from the file names."""
    import re
    rows = []
    for p in files.path[files.path.str.startswith(EEG)]:
        m = re.search(r"_(?:TE_)?0*(\d+)[-_](pre|post)", p, re.I)
        if not m:
            continue
        rows.append(dict(subj=int(m.group(1)), block=1 if m.group(2).lower() == "pre" else 3,
                         fmt=p.rsplit(".", 1)[1], path=p))
    return pd.DataFrame(rows).pivot_table(index=["subj", "block"], columns="fmt", values="path", aggfunc="first")


def read_easy(files, path):
    """EEG in microvolts (channels x samples) and the marker channel of a .easy file
    (Neuroelectrics text format: 8 EEG channels in nV, 3 accelerometer, marker, time in ms)."""
    a = pd.read_csv(io.BytesIO(read(files, path)), sep="\t", header=None).values
    return a[:, :8].T / 1000.0, a[:, 11].astype(int), a[:, 12]


def read_edf(files, path):
    """EEG in microvolts and a marker channel rebuilt from the EDF+ annotations."""
    import mne
    raw = mne.io.read_raw_edf(io.BytesIO(read(files, path)), preload=True, verbose="ERROR")
    x = raw.get_data(picks=CHANNELS) * 1e6
    mk = np.zeros(x.shape[1], int)
    for on, desc in zip(raw.annotations.onset, raw.annotations.description):
        if desc.startswith("Trigger#"):
            mk[int(round(on * FS))] = int(desc.split("#")[1])
    return x, mk, None


def theta(x, marker, baselines=("db", "percent", "subtract")):
    """Cue-locked MFtheta per card for one recording, under each baseline reading.

    The pooled channel is the mean signal of Fz, FCz and Cz (assumption: 'pooled channel').
    Single-trial Morlet power at the paper's three central frequencies, averaged over the
    kept trials of a condition, baseline-corrected (-300 to -200 ms), then averaged over
    175 to 350 ms and the three frequencies (paper, Preprocessing of the EEG data).
    Returns a table: card or congruency x baseline reading, and the trial counts.
    """
    from mne.time_frequency import tfr_array_morlet
    from scipy.signal import butter, sosfiltfilt
    sos = butter(4, BAND, btype="band", fs=FS, output="sos")
    sig = sosfiltfilt(sos, x[[CHANNELS.index(c) for c in POOL]].mean(0))
    on = np.flatnonzero(np.isin(marker, list(CUE)))
    lo, hi = int(EPOCH[0] * FS), int(EPOCH[1] * FS)
    on = on[(on + lo >= 0) & (on + hi < len(sig))]
    ep = np.stack([sig[o + lo:o + hi] for o in on])
    ptp = ep.max(1) - ep.min(1)
    keep = ptp <= REJECT_UV
    cards = np.array([CUE[marker[o]] for o in on])
    pw = tfr_array_morlet(ep[:, None, :], FS, FREQS, n_cycles=N_CYCLES, output="power", verbose=False)[:, 0]
    t = np.arange(lo, hi) / FS
    bl = (t >= BASELINE[0]) & (t < BASELINE[1])
    win = (t >= WINDOW[0]) & (t <= WINDOW[1])
    groups = {"GW": cards == "GW", "NA": cards == "NA", "GA": cards == "GA", "NW": cards == "NW",
              "congruent": np.isin(cards, ["GW", "NA"]), "incongruent": np.isin(cards, ["GA", "NW"])}
    out = {}
    for name, sel in groups.items():
        m = pw[sel & keep].mean(0)  # freqs x time
        base = m[:, bl].mean(1, keepdims=True)
        for kind in baselines:
            if kind == "db":
                c = 10 * np.log10(m / base)
            elif kind == "percent":
                c = 100 * (m - base) / base
            else:
                c = m - base
            out[(name, kind)] = c[:, win].mean()
        out[(name, "n_trials")] = int((sel & keep).sum())
        out[(name, "n_cues")] = int(sel.sum())
    return pd.Series(out)


def response_lag(marker, beh):
    """Lag of each Go response marker behind the cue marker of its trial, minus the task file's RT
    (seconds), for a recording whose cue markers match its task file one to one. The response
    marker is taken as the first non-cue marker after the cue on Go trials; NoGo trials have only
    the feedback marker (checked in the notebook)."""
    on = np.flatnonzero(np.isin(marker, list(CUE)))
    oth = np.flatnonzero((marker > 0) & ~np.isin(marker, list(CUE)))
    nxt = np.r_[on[1:], len(marker)]
    n_ev = np.array([((oth > o) & (oth < e)).sum() for o, e in zip(on, nxt)])
    first = np.array([oth[(oth > o)][0] if ((oth > o) & (oth < e)).any() else -1 for o, e in zip(on, nxt)])
    go = beh.go.values == 1
    lag = (first[go] - on[go]) / FS - beh.RT.values[go]
    return lag, n_ev, go


def mftheta_all(files, E, subjects):
    """MFtheta by card for blocks 1 and 3 of every participant given (theta() on each recording;
    the .easy file, or the EDF where there is no .easy)."""
    rows = []
    for s in subjects:
        for b in (1, 3):
            fmt = "easy" if isinstance(E.loc[(s, b)].get("easy"), str) else "edf"
            x, mk, _ = (read_easy if fmt == "easy" else read_edf)(files, E.loc[(s, b), fmt])
            rows.append(pd.concat([theta(x, mk), pd.Series({("subj", ""): s, ("block", ""): b})]))
    out = pd.DataFrame(rows)
    out[["subj", "block"]] = out[["subj", "block"]].astype(int)
    return out.set_index(["subj", "block"])
