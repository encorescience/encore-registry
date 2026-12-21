"""Loading and models for OSF:wh2m3, the data of Moffat & Cross (2025), Imaging Neuroscience,
doi:10.1162/imag.a.962, "Individual abilities to estimate levels of movement synchrony predict
action observation network activation".

The project's folder "Data and Code" holds five tables (trials, per-video kinematic measures,
questionnaire scores, recognition rates, and per-ROI fNIRS GLM estimates), the authors'
analysis script Analysis.Rmd and its rendered output Analysis.html. Each file is streamed from OSF at the version the target list
gives and checked against its SHA-256; nothing is written to disk.

Where the parameters come from:

- Data preparation follows Analysis.Rmd (OSF:wh2m3, "Data and Code/Analysis.Rmd", version 1,
  sha256 81d655dc...), which the paper's Data and Code Availability names as part of the data:
  measured synchrony x 100 minus estimated synchrony is `sim_dif` (Methods, "Estimation error");
  traits z-scored over the trial rows (`scale()` on behav3); the fNIRS table without the
  mirroring condition, HbO-HbR per participant, ROI and condition, kept only where HbO and HbR
  have opposite signs or one is 0 (`data.neg`), with the participant's mean estimation error
  (`sim_dif_M`) and mean enjoyment per condition and the recognition rate per condition from
  accuracy_rates.csv (`Accuracy_M`).
- Model formulas and priors are those of Analysis.Rmd (models rec_m1, enj_m1, pred_m1, beh_m1,
  dif_m1, dif_bcq). The paper says only "weakly informed priors" (Methods, "Data analysis"); the
  script sets normal(50, 10) on the intercept, normal(0, 10) on the slopes and normal(0, 1) on
  the random-intercept SD for the behavioural models, and normal(0, 7), normal(0, 2), normal(0,
  1) and normal(0, 0.5) on intercept, slopes, SD and residual SD for the fNIRS models. The
  claims file's prior readings (O1: brms default priors; normal(0, SD of the outcome) on the
  slopes) are run as well (`PRIORS`).
- The models are fit as brms fits them: Gaussian likelihood, random intercept per participant
  (non-centred), population-level predictors centred with the intercept prior on the centred
  intercept, treatment coding with the first level as reference (Performed; LIFG). brms's
  defaults where a model sets no prior: flat slopes, student_t(3, 0, max(2.5, mad(y))) on SDs
  and sigma, student_t(3, median(y), max(2.5, mad(y))) on the intercept (brms 2.20 `get_prior`).
  The sampler is numpyro's NUTS in place of Stan's (a substitution, recorded as a deviation).
- Estimates follow emmeans 1.8.8 on a brmsfit: predictions on the reference grid (covariates at
  their means over the model's rows, factors at every level, equal weights when averaging),
  posterior median, 95% HPD by the method of coda::HPDinterval (`hpd`).
- Draws: the fits that decide an outcome use Analysis.Rmd's 4 chains of 8000 after 2000 warm-up
  (the notebook passes them); the default here, 4 chains of 2000 after 1000, is for the variants,
  a standard choice whose Monte Carlo error the notebook's five-seed checks show.
  target_accept_prob 0.95 (Stan's adapt_delta 0.99 in the script; a sampler setting, standard
  choice).
"""

from __future__ import annotations

import hashlib
import io
import os

os.environ.setdefault("XLA_FLAGS", "--xla_force_host_platform_device_count=4")

import fsspec
import jax
import jax.numpy as jnp
import numpy as np
import numpyro
import numpyro.distributions as dist
import pandas as pd
import patsy
from numpyro.infer import MCMC, NUTS

jax.config.update("jax_enable_x64", True)

OSF_ID = "wh2m3"
PUBLISHED_VERSION = "2025-08-06T06:48:58.707581"

# path: (download address, version, size, sha256), from targets/osf.json
FILES = {
    "behavioural_data_long.csv": ("https://osf.io/download/ypu8f/", 1, 146190,
                                  "82678496425fa2407ba004c162dda6c3b62ab3e344389f8593d1c395dc962d9b"),
    "objective_measures.csv": ("https://osf.io/download/68346002ff42bc8943ab81ec/", 1, 2241,
                               "3e642dd4d2d1978a17f6797f8c805a9ead7226122c91f402d8a3a1c6c8afeb91"),
    "scores.csv": ("https://osf.io/download/683460046f8331e23ca4db59/", 1, 2041,
                   "aa22bb39b90fbb1206d2ccc8692e764c87285c08920180f6e33fe05f2882e2e2"),
    "accuracy_rates.csv": ("https://osf.io/download/68345ffde2e08f448185b221/", 1, 1237,
                           "657cb87e952a634404c8edf841587083976c64ec05b504bc4347cfb6e1b261a2"),
    "ROI_results_16s_TDDR.csv": ("https://osf.io/download/ja3yh/", 1, 408347,
                                 "3cf05e80839428f7648977536e6c25f0d0b0baa878f1ba5c3182d2c966efd5a6"),
    "Analysis.Rmd": ("https://osf.io/download/b2px9/", 1, 34138,
                     "81d655dc5cbf919c8530463bf493c67356ba90b78836827951f1ef3ef8907a64"),
    "Analysis.html": ("https://osf.io/download/ntgc7/", 1, 11574973,
                      "4217a5522b3c0bbe0f8c13885b80f09956f7cfe56234598e03341afce250d0c8"),
}
FOLDER = "Data and Code/"

ROIS = ["LIFG", "LMFG", "LPMC", "LMC", "LSTG", "LIPL", "RIFG", "RMFG", "RPMC", "RMC", "RSTG", "RIPL"]
CONDITIONS = ["Performed", "Unknown"]
TRAITS = ["extraversion", "selfEsteem", "bpq", "bcq", "iri", "cati"]
TRAIT_NAMES = {"extraversion": "extraversion", "selfEsteem": "self-esteem", "bpq": "body perception",
               "bcq": "body competence", "iri": "empathy", "cati": "autistic traits"}


def read_bytes(name: str) -> bytes:
    """Stream one file at its pinned version and check its SHA-256."""
    url, version, size, sha = FILES[name]
    fs = fsspec.filesystem("http")
    with fs.open(f"{url}?version={version}", block_size=2**20, size=size) as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if got != sha:
        raise ValueError(f"{name}: sha256 {got} differs from the target list's {sha}")
    return data


def read_csv(name: str) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(read_bytes(name)))


def load() -> dict:
    """The five tables, as read, keyed by file name."""
    return {n: read_csv(n) for n in FILES if n.endswith(".csv")}


def zscore(x):
    """R's scale(): (x - mean) / sd with n - 1."""
    x = np.asarray(x, float)
    return (x - x.mean()) / x.std(ddof=1)


def behaviour(raw: dict) -> pd.DataFrame:
    """One row per dyad-video trial (Analysis.Rmd behav1 to behav4)."""
    b = raw["behavioural_data_long.csv"].rename(columns={"Performed": "Condition"})
    b = b[["ID", "video", "Condition", "Similarity", "Enjoyment", "Accuracy"]].copy()
    b["ID"] = b["ID"].str[4:7]
    obj = raw["objective_measures.csv"].copy()
    obj["M_similarity"] = obj["M_similarity"] * 100
    b = b.merge(obj, left_on="video", right_on="video_code", how="outer")
    b["sim_dif"] = b["M_similarity"] - b["Similarity"]
    sc = raw["scores.csv"].copy()
    sc["ID"] = sc["ID"].astype(str)
    b = b.merge(sc[["ID", "age"] + TRAITS], on="ID", how="outer")
    for t in TRAITS:
        b[t + "_z"] = zscore(b[t])
    acc = acc_long(raw)
    b = b.merge(acc, on=["ID", "Condition"], how="outer")
    # a reading of the claims file (recognition-none): the trial's own recognition column
    b["Accuracy_trial"] = b["Accuracy"].astype(float)
    b["said_performed"] = np.where(b["Condition"] == "Performed", b["Accuracy"], 1 - b["Accuracy"]).astype(float)
    return b


def acc_long(raw: dict) -> pd.DataFrame:
    a = raw["accuracy_rates.csv"]
    out = pd.concat([pd.DataFrame({"ID": a["ID"].str[4:7], "Condition": c, "Accuracy_M": a[f"{c.lower()}_rate"]})
                     for c in CONDITIONS])
    return out


def brain(raw: dict, behav: pd.DataFrame) -> pd.DataFrame:
    """One row per participant, ROI and condition (Analysis.Rmd data1 to data.all), all rows;
    `opposite` marks the rows Analysis.Rmd keeps (data.neg)."""
    r = raw["ROI_results_16s_TDDR.csv"]
    r = r[r["Condition"] != "Mirroring"].copy()
    r["ROI"] = r["ROI"].str.replace("_", "")
    r["ID"] = r["ID"].astype(str)
    w = r.pivot_table(index=["ROI", "Condition", "ID"], columns="Chroma", values="theta").reset_index()
    w = w.rename(columns={"hbo": "HbO", "hbr": "HbR"})
    m = behav.groupby(["ID", "Condition"]).agg(sim_dif_M=("sim_dif", "mean"),
                                                Enjoyment_M=("Enjoyment", "mean"),
                                                said_performed_M=("said_performed", "mean"),
                                                Accuracy_trial_M=("Accuracy_trial", "mean")).reset_index()
    w = w.merge(m, on=["ID", "Condition"], how="outer").merge(acc_long(raw), on=["ID", "Condition"], how="right")
    pooled = behav.groupby("ID").sim_dif.mean().rename("sim_dif_P")
    w = w.merge(pooled, on="ID", how="left")
    # recognition as the share of correct responses per condition (claims file reading a)
    w["correct_rate"] = np.where(w["Condition"] == "Performed", w["Accuracy_M"], 1 - w["Accuracy_M"])
    w["dif"] = w["HbO"] - w["HbR"]
    w["opposite"] = ((w.HbO >= 0) & (w.HbR <= 0)) | ((w.HbO <= 0) & (w.HbR >= 0))
    w["ROI"] = pd.Categorical(w["ROI"], ROIS)
    return w.sort_values(["ID", "Condition", "ROI"]).reset_index(drop=True)


# ---------------------------------------------------------------- priors

def r_mad(y):
    """R's mad(): 1.4826 x median absolute deviation."""
    y = np.asarray(y, float)
    return 1.4826 * np.median(np.abs(y - np.median(y)))


def brms_default(y) -> dict:
    """brms 2.20 defaults for a Gaussian model with one random intercept."""
    s = round(max(2.5, r_mad(y)), 1)
    return {"Intercept": ("student_t", 3, round(float(np.median(y)), 1), s), "b": ("flat",),
            "sd": ("half_student_t", 3, s), "sigma": ("half_student_t", 3, s)}


def priors(kind: str, y, model: str) -> dict:
    """kind: 'code' (Analysis.Rmd), 'default' (brms defaults), 'sd_y' (normal(0, SD of y) on
    slopes, otherwise brms defaults); model: 'behaviour' or 'brain'."""
    d = brms_default(y)
    if kind == "default":
        return d
    if kind == "sd_y":
        d["b"] = ("normal", 0.0, float(np.std(y, ddof=1)))
        return d
    if model == "behaviour":
        d.update({"Intercept": ("normal", 50.0, 10.0), "b": ("normal", 0.0, 10.0), "sd": ("half_normal", 1.0)})
    else:
        d.update({"Intercept": ("normal", 0.0, 7.0), "b": ("normal", 0.0, 2.0), "sd": ("half_normal", 1.0),
                  "sigma": ("half_normal", 0.5)})
    return d


def _prior(spec, shape=()):
    k = spec[0]
    if k == "normal":
        return dist.Normal(spec[1], spec[2]).expand(shape) if shape else dist.Normal(spec[1], spec[2])
    if k == "student_t":
        return dist.StudentT(spec[1], spec[2], spec[3])
    if k == "half_normal":
        return dist.HalfNormal(spec[1])
    if k == "half_student_t":
        return dist.TruncatedDistribution(dist.StudentT(spec[1], 0.0, spec[2]), low=0.0)
    if k == "flat":
        return dist.ImproperUniform(dist.constraints.real, (), event_shape=shape)
    raise ValueError(k)


# ---------------------------------------------------------------- model

class Fit:
    """A brms-style Gaussian multilevel fit: y ~ X + (1|ID) [, sigma ~ Xs]."""

    def __init__(self, formula: str, data: pd.DataFrame, prior: dict, seed: int, group: str = "ID",
                 sigma_formula: str | None = None, draws: int = 2000, warmup: int = 1000, chains: int = 4):
        # rows with a missing value in any model variable are dropped, as brms drops them
        full = formula + (" + " + sigma_formula.split("~", 1)[-1] if sigma_formula else "")
        yy, _ = patsy.dmatrices(full, data, return_type="dataframe")
        d = data.loc[yy.index].dropna(subset=[group]).reset_index(drop=True)
        self.data = d
        self.n_dropped = len(data) - len(d)
        self.y = d[formula.split("~")[0].strip()].to_numpy(float)
        X = patsy.dmatrix(formula.split("~", 1)[1], d, return_type="dataframe")
        self.design_info = X.design_info
        self.names = list(X.columns)
        Xn = X.to_numpy(float)[:, 1:]
        self.means = Xn.mean(0)
        self.Xc = Xn - self.means
        gid, self.groups = pd.factorize(d[group])
        self.g = gid
        self.sigma_info = None
        if sigma_formula:
            Xs = patsy.dmatrix(sigma_formula, d, return_type="dataframe")
            self.sigma_info = Xs.design_info
            Xsn = Xs.to_numpy(float)[:, 1:]
            self.s_means = Xsn.mean(0)
            self.Xsc = Xsn - self.s_means
        self.prior = prior
        self.seed = seed
        self._run(draws, warmup, chains)

    def _model(self, Xc, g, ng, y, Xsc=None):
        p = self.prior
        k = Xc.shape[1]
        intercept = numpyro.sample("Intercept", _prior(p["Intercept"]))
        b = numpyro.sample("b", _prior(p["b"], (k,)))
        sd = numpyro.sample("sd", _prior(p["sd"]))
        z = numpyro.sample("z", dist.Normal(0, 1).expand([ng]))
        mu = intercept + Xc @ b + sd * z[g]
        if Xsc is None:
            sigma = numpyro.sample("sigma", _prior(p["sigma"]))
        else:
            s0 = numpyro.sample("Intercept_sigma", dist.StudentT(3, 0.0, 2.5))
            bs = numpyro.sample("b_sigma", _prior(("flat",), (Xsc.shape[1],)))
            sigma = jnp.exp(s0 + Xsc @ bs)
        numpyro.sample("y", dist.Normal(mu, sigma), obs=y)

    def _run(self, draws, warmup, chains):
        kernel = NUTS(self._model, target_accept_prob=0.95)
        mcmc = MCMC(kernel, num_warmup=warmup, num_samples=draws, num_chains=chains,
                    chain_method="parallel", progress_bar=False)
        args = (jnp.asarray(self.Xc), jnp.asarray(self.g), len(self.groups), jnp.asarray(self.y))
        if self.sigma_info is not None:
            args = args + (jnp.asarray(self.Xsc),)
        mcmc.run(jax.random.PRNGKey(self.seed), *args)
        s = mcmc.get_samples(group_by_chain=True)
        self.rhat = {k: float(np.max(numpyro.diagnostics.split_gelman_rubin(np.asarray(v))))
                     for k, v in s.items() if k != "z"}
        s = {k: np.asarray(v).reshape((-1,) + np.asarray(v).shape[2:]) for k, v in s.items()}
        self.samples = s
        b = s["b"]
        b0 = s["Intercept"] - b @ self.means
        self.beta = np.column_stack([b0, b])          # draws x columns of the uncentred design
        self.n_draws = len(b0)
        self.divergences = int(np.asarray(mcmc.get_extra_fields()["diverging"]).sum())

    # ------------------------------------------------------------ emmeans
    def X(self, grid: pd.DataFrame) -> np.ndarray:
        return np.asarray(patsy.build_design_matrices([self.design_info], grid)[0])

    def grid(self, at: dict | None = None) -> pd.DataFrame:
        """emmeans reference grid: every factor level, each covariate at its mean over the rows."""
        at = at or {}
        levels, covs = {}, {}
        for f in self.design_info.factor_infos.values():
            name = f.factor.name()
            col = name[2:-1].split(",")[0].strip() if name.startswith("C(") else name
            if f.type == "categorical":
                levels[col] = list(f.categories)
            else:
                covs[col] = float(self.data[col].mean())
        covs.update({k: v for k, v in at.items() if not isinstance(v, (list, tuple))})
        for k, v in at.items():
            if isinstance(v, (list, tuple)):
                levels[k] = list(v)
                covs.pop(k, None)
        idx = pd.MultiIndex.from_product(list(levels.values()), names=list(levels)) if levels else None
        g = idx.to_frame(index=False) if idx is not None else pd.DataFrame(index=[0])
        for k, v in covs.items():
            g[k] = v
        return g

    def emmeans(self, by: list[str], at: dict | None = None) -> pd.DataFrame:
        g = self.grid(at)
        L = self.X(g)
        return self._summ(g, L, by)

    def emtrends(self, var: str, by: list[str], at: dict | None = None) -> tuple[pd.DataFrame, np.ndarray, pd.DataFrame]:
        g = self.grid(at)
        g1 = g.copy()
        g1[var] = g1[var] + 1.0
        L = self.X(g1) - self.X(g)      # exact for a model linear in var
        return self._summ(g, L, by)

    def _summ(self, g, L, by):
        draws = self.beta @ L.T          # draws x grid rows
        keys = g[by].astype(str).agg("|".join, axis=1) if by else pd.Series(["all"] * len(g))
        out, D = [], []
        for k in pd.unique(keys):
            d = draws[:, (keys == k).to_numpy()].mean(1)
            D.append(d)
            out.append({"level": k, **summary(d)})
        return pd.DataFrame(out), np.column_stack(D)


def hpd(x, prob=0.95):
    """coda::HPDinterval."""
    x = np.sort(np.asarray(x))
    n = len(x)
    gap = max(1, min(n - 1, int(round(n * prob))))
    w = x[gap:] - x[: n - gap]
    i = int(np.argmin(w))
    return x[i], x[i + gap]


def summary(d) -> dict:
    lo, hi = hpd(d, 0.95)
    lo89, hi89 = hpd(d, 0.89)
    med = float(np.median(d))
    # Analysis.Rmd's trend rule: overlap = |lower| / (|upper| + |lower|) x 100, trend when < 10 or >= 90
    overlap = abs(lo) / (abs(hi) + abs(lo)) * 100
    substantial = (lo > 0) or (hi < 0)
    return {"median": med, "mean": float(np.mean(d)), "lower": float(lo), "upper": float(hi),
            "substantial": bool(substantial),
            "trend_a": bool((not substantial) and (overlap < 10 or overlap >= 90)),
            "trend_b": bool((not substantial) and (lo89 > 0 or hi89 < 0)),
            "trend_c": bool((not substantial) and min((d > 0).mean(), (d < 0).mean()) < 0.10),
            "p_opposite": float((d > 0).mean() if med < 0 else (d < 0).mean())}


def contrast_pairs(D: np.ndarray, labels: list[str]) -> pd.DataFrame:
    """emmeans pairs(): each earlier level minus each later level."""
    out = []
    for i in range(len(labels)):
        for j in range(i + 1, len(labels)):
            out.append({"contrast": f"{labels[i]} - {labels[j]}", **summary(D[:, i] - D[:, j])})
    return pd.DataFrame(out)


def _get_json(url: str, tries: int = 3) -> dict:
    import time
    import requests
    for i in range(tries):
        try:
            r = requests.get(url, timeout=120)
            if r.ok:
                return r.json()
        except (requests.RequestException, ValueError):
            pass
        time.sleep(10 * (i + 1))
    raise RuntimeError(f"no JSON from {url} after {tries} tries")


def list_current_files() -> pd.DataFrame:
    """Every file of the project at its current version, from the OSF API: one storage provider at
    a time, following each folder's relationships.files and each page's links.next."""
    rows = []

    def walk(url):
        while url:
            page = _get_json(url)
            for item in page["data"]:
                a = item["attributes"]
                if a["kind"] == "folder":
                    walk(item["relationships"]["files"]["links"]["related"]["href"])
                else:
                    h = a.get("extra", {}).get("hashes", {})
                    rows.append({"provider": a["provider"], "path": a["materialized_path"].lstrip("/"),
                                 "size": a["size"], "current_version": a.get("current_version"),
                                 "sha256": h.get("sha256")})
            url = page["links"].get("next")

    for prov in _get_json(f"https://api.osf.io/v2/nodes/{OSF_ID}/files/")["data"]:
        walk(prov["relationships"]["files"]["links"]["related"]["href"])
    return pd.DataFrame(rows)


# The authors' fitted models, deposited as R serialisations (gzip XDR). They are read only to
# check which priors and data each fit used and to compare the refits' posteriors with theirs;
# no result of this attempt is taken from them.
RDS = {
    "beh_m1": ("https://osf.io/download/683465e6d782c0418c5392b3/", 1, 33861738,
               "413d51adbe1a4144fa7863ebd6cfb3d516bc1cef042928043d58c6b37c0f7afa"),
    "enj_m1": ("https://osf.io/download/683465efa2726da972ab80ad/", 1, 30910855,
               "fc71af3f8ab96ac10b87991899aea66ca741feab2db44b8a2586473b7bfa5bb8"),
    "pred_m1": ("https://osf.io/download/683465f5382035590f5392cd/", 1, 30859931,
                "96c24c4ebb4ca94e8d825b58261ab2bc4003e72ce325c0ec1ff256824877429a"),
    "rec_m1": ("https://osf.io/download/nw29v/", 1, 31361360,
               "821fa2cc1e2ba101c72a19a95bdfe19a121f263e5db524d42ea7008f97cb8352"),
    "dif_m1": ("https://osf.io/download/683465f12f37302b2da4da15/", 1, 46376318,
               "0781042d55fd7ae7950112b3dd808c186327245fb5bf7faadc269fa7b96a691b"),
    "dif_bcq": ("https://osf.io/download/683465e7bd3bcf6bcad6a392/", 1, 33571865,
                "13d109a42292137f0e6c35afa002ec64e10bc4a48e3bbc03e47b8fc63318615f"),
}
FILES.update({f"models/{k}.rds": v for k, v in RDS.items()})


def rds_bytes(model: str) -> bytes:
    import gzip
    return gzip.decompress(read_bytes(f"models/{model}.rds"))


def rds_priors(raw: bytes) -> list[str]:
    """The prior strings stored in a brmsfit (its `prior` table and Stan code). A regular
    expression over the whole file: it finds which priors a fit used, not the parameter each
    belongs to. The notebook settles the assignment by refitting each model with the priors
    assumed and comparing the posterior with the deposited draws (`rds_draws`)."""
    import re
    return sorted({m.group(0).decode() for m in re.finditer(rb"(normal|student_t)\([^)]{1,40}\)", raw)})


def rds_vectors(raw: bytes, n: int, rtype: int = 14) -> list:
    """Every attribute-free vector of length n in an XDR serialisation: REALSXP (14) as float
    arrays, STRSXP (16) as lists of str."""
    import re
    import struct
    out = []
    for m in re.finditer(re.escape(struct.pack(">ii", rtype, n)), raw):
        p = m.start() + 8
        if rtype == 14:
            out.append(np.frombuffer(raw[p:p + 8 * n], dtype=">f8").astype(float))
        else:
            vals = []
            for _ in range(n):
                _, ln = struct.unpack(">ii", raw[p:p + 8])
                p += 8
                vals.append(None if ln == -1 else raw[p:p + ln].decode())
                p += max(ln, 0)
            out.append(vals)
    return out


def rds_draws(raw: bytes, n_iter: int = 10000, warmup: int = 2000) -> pd.DataFrame:
    """The post-warm-up draws of a deposited brmsfit, one column per Stan parameter, the chains
    stacked. rstan stores each chain as a list of attribute-free REAL vectors of length n_iter
    (warm-up included), followed by the list's names; the names are found by their first entry,
    b_Intercept, and each chain's vectors are the len(names) vectors of length n_iter that come
    just before them."""
    import re
    import struct
    head = struct.pack(">ii", 14, n_iter)
    starts = np.array([m.start() for m in re.finditer(re.escape(head), raw)])
    pat = re.compile(rb"\x00\x00\x00\x10(....)\x00\x04\x00\x09\x00\x00\x00\x0bb_Intercept", re.S)
    chains, names = [], None
    for m in pat.finditer(raw):
        n = struct.unpack(">i", m.group(1))[0]
        before = starts[starts < m.start()]
        if len(before) < n:
            continue
        p, vals = m.start() + 8, []
        for _ in range(n):
            _, ln = struct.unpack(">ii", raw[p:p + 8])
            p += 8
            vals.append(raw[p:p + ln].decode())
            p += ln
        # runs of contiguous vectors (each starting where the previous one ends); the chain's
        # parameters are the last run of exactly len(names) vectors (the sampler's own six
        # vectors, accept_stat__ to energy__, come after them in a run of their own)
        breaks = np.flatnonzero(np.diff(before) != 8 + 8 * n_iter) + 1
        runs = [r for r in np.split(before, breaks) if len(r) == n]
        if not runs:
            continue
        pos = runs[-1]
        if names is not None and vals != names:
            continue
        names = vals
        chains.append(np.column_stack([np.frombuffer(raw[q + 8:q + 8 + 8 * n_iter], dtype=">f8")[warmup:] for q in pos]))
        if len(chains) == 4:
            break
    return pd.DataFrame(np.vstack(chains), columns=names)


def canonical_term(name: str, rename: dict | None = None) -> tuple:
    """A coefficient's name as a sorted tuple of its parts, the same for brms ('b_ConditionUnknown:
    ROILMFG') and patsy ('C(Condition)[T.Unknown]:ROI[T.LMFG]'), so that the two can be matched."""
    import re
    rename = rename or {}
    name = name[2:] if name.startswith("b_") else name
    parts = []
    for p in name.split(":"):
        m = re.match(r"C\((\w+)\)\[T\.(\w+)\]$", p) or re.match(r"(\w+?)\[T\.(\w+)\]$", p)
        if m:
            parts.append(f"{m.group(1)}={m.group(2)}")
            continue
        for f in ("Condition", "ROI"):
            if p.startswith(f) and p != f and not p.startswith(f + "_"):
                parts.append(f"{f}={p[len(f):]}")
                break
        else:
            parts.append(rename.get(p, p))
    return tuple(sorted(parts))
