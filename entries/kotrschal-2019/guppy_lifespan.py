"""Loading and Cox regression for the guppy lifespans of Kotrschal et al. (2019), FIGSHARE:8052488 version 1.

Where the choices come from:

- Codes: the key beside the data (selection 0 small-brained, 1 large-brained; sex 1 male, 2 female). The sex
  column holds 0 and 1, so 1 is male by the key and 0 is taken as female, the only other sex.
- Model: the claims file, from the paper's Methods ("proportional hazards-based mixed-effects Cox regression",
  fitted with coxme in R) and Table 1 (its three random effects). Every fish has died, so no fish is censored.
- Random effects: the readings (a), (b) and (c) of the claims file.
- Survival variable: the readings (i) days and (ii) weekly censuses of the claims file. A death is put in the
  census that ends its week, the lifespan divided by 7 and rounded up (a standard choice).
- Ties: Efron's approximation, the default of coxme (claims file).
- Estimation: that of coxme. Random effects are normal. For given variances the penalised partial likelihood is
  maximised over fixed and random effects; the variances maximise its Laplace approximation (Ripatti and
  Palmgren 2000, Therneau's coxme documentation). Standard errors come from the inverse of the penalised
  information matrix at those variances, as in coxme. The full information matrix is used. coxme's default
  `sparse` setting leaves out off-diagonal terms for the individual effect when that term is written first.
- coxme itself: `coxme_fits` runs coxme_fits.R in an R environment built from r-environment.txt, which pins every
  package by its MD5. The notebook sets its fits beside those of this module.
"""
import hashlib
import io
import os
import subprocess
import tempfile
import urllib.request
from pathlib import Path

import fsspec
import numpy as np
import openpyxl
import pandas as pd
from scipy import optimize, stats

ARTICLE = "8052488"
VERSION = "1"
FILE_ID = 15008342
FILES_API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{VERSION}"

RANDOM_EFFECTS = {
    "(a) replicate, replicate within selection, individual": ["replicate", "line", "ID"],
    "(b) replicate nested in selection (six lines)": ["line"],
    "(c) replicate, replicate within selection": ["replicate", "line"],
}
MAIN = "(a) replicate, replicate within selection, individual"
MICROMAMBA = ("https://github.com/mamba-org/micromamba-releases/releases/download/2.10.0-0/micromamba-linux-64",
              "443d1d661dae658b6759b11202ab3f914678e4a0fff571d27c0d574182d1b520")
TIMES = {"(i) days": "lifespan", "(ii) weekly censuses": "week"}


def read_bytes():
    """The one file of the pinned version, read into memory."""
    with fsspec.open(f"https://ndownloader.figshare.com/files/{FILE_ID}", block_size=2**20) as f:
        return f.read()


def load(raw):
    """One row per fish, with readable labels beside the codes."""
    sheet = openpyxl.load_workbook(io.BytesIO(raw))["Data"]
    rows = [[c.value for c in r[:5]] for r in sheet.iter_rows()]
    fish = pd.DataFrame(rows[1:], columns=rows[0]).dropna(how="all").astype(int)
    fish["regime"] = fish.selection.map({0: "small-brained", 1: "large-brained"})
    fish["sex_label"] = fish.sex.map({1: "male", 0: "female"})
    fish["line"] = fish.selection.astype(str) + "/" + fish.replicate.astype(str)
    fish["week"] = np.ceil(fish.lifespan / 7).astype(int)
    return fish


def partial_likelihood(eta, X, times):
    """Efron log partial likelihood with its gradient and information, every time being a death."""
    r = np.exp(eta - eta.max())
    loglik = (eta - eta.max()).sum()
    grad = X.sum(axis=0).astype(float)
    info = np.zeros((X.shape[1], X.shape[1]))
    for t in np.unique(times):
        at_risk, dead = times >= t, times == t
        d = int(dead.sum())
        for k in range(d):
            w = np.where(at_risk, r, 0.0) - np.where(dead, r, 0.0) * k / d
            total = w.sum()
            mean = w @ X / total
            loglik -= np.log(total)
            grad -= mean
            info += (X * w[:, None]).T @ X / total - np.outer(mean, mean)
    return loglik, grad, info


def fit_at(sds, F, groups, times):
    """Penalised fit for given random-effect standard deviations (random effects scaled to unit variance)."""
    Z = [sd * g for sd, g in zip(sds, groups)]
    X = np.hstack([F] + Z)
    p = F.shape[1]
    penalty = np.r_[np.zeros(p), np.ones(X.shape[1] - p)]
    theta = np.zeros(X.shape[1])

    def objective(th):
        ll, g, info = partial_likelihood(X @ th, X, times)
        return ll - 0.5 * (penalty * th**2).sum(), g - penalty * th, info + np.diag(penalty)

    value, grad, H = objective(theta)
    for _ in range(100):
        step = np.linalg.solve(H, grad)
        scale = 1.0
        while True:
            new = objective(theta + scale * step)
            if new[0] >= value - 1e-10 or scale < 1e-6:
                break
            scale /= 2
        theta = theta + scale * step
        value, grad, H = new
        if np.abs(grad).max() < 1e-8:
            break
    else:
        raise RuntimeError("the penalised fit did not converge")
    logdet = np.linalg.slogdet(H[p:, p:])[1] if X.shape[1] > p else 0.0
    return {"beta": theta[:p], "cov": np.linalg.inv(H)[:p, :p], "integrated": value - 0.5 * logdet}


def cox_mixed(fish, fixed, random, time="lifespan", variances=None):
    """Mixed-effects Cox regression. `variances` maps a random effect to a variance it is held at; the variances of
    the others are estimated."""
    F = np.column_stack([fish[a] * fish[b] if b else fish[a]
                         for a, _, b in (name.partition(":") for name in fixed)]).astype(float)
    groups = [pd.get_dummies(fish[name]).to_numpy(float) for name in random]
    times = fish[time].to_numpy()
    held = {name: np.sqrt(v) for name, v in (variances or {}).items()}
    free = [name for name in random if name not in held]

    def all_sds(s):
        estimated = dict(zip(free, s))
        return [held[name] if name in held else estimated[name] for name in random]

    s = []
    if free:
        runs = [optimize.minimize(lambda s: -fit_at(all_sds(s), F, groups, times)["integrated"],
                                  np.full(len(free), start), method="L-BFGS-B", bounds=[(0, 5)] * len(free))
                for start in (0.05, 0.3, 1.0)]
        s = min(runs, key=lambda run: run.fun).x
    sds = all_sds(s)
    fit = fit_at(sds, F, groups, times)
    se = np.sqrt(np.diag(fit["cov"]))
    z = fit["beta"] / se
    table = pd.DataFrame({"coef": fit["beta"], "exp_coef": np.exp(fit["beta"]), "se": se, "z": z,
                          "p": 2 * stats.norm.sf(np.abs(z))}, index=fixed)
    return {"table": table, "cov": fit["cov"], "variances": dict(zip(random, np.asarray(sds)**2)),
            "integrated": fit["integrated"]}


def coxme_fits(fish):
    """The models fitted by coxme itself: its versions, the fits, the tests of proportional hazards, and how
    cox.zph ends on a coxme fit."""
    url, sha256 = MICROMAMBA
    with tempfile.TemporaryDirectory(prefix="kotrschal-r-") as tmp:
        tmp = Path(tmp)
        blob = urllib.request.urlopen(url, timeout=300).read()
        if hashlib.sha256(blob).hexdigest() != sha256:
            raise RuntimeError("micromamba does not have the pinned SHA-256")
        (tmp / "micromamba").write_bytes(blob)
        (tmp / "micromamba").chmod(0o755)
        env = {**os.environ, "MAMBA_ROOT_PREFIX": str(tmp / "mamba"), "OMP_NUM_THREADS": "1"}

        def run(*command):
            done = subprocess.run([str(c) for c in command], env=env, capture_output=True, text=True)
            if done.returncode:
                raise RuntimeError(f"{command[0]} failed:\n{done.stdout[-2000:]}\n{done.stderr[-4000:]}")
            return done.stdout

        run(tmp / "micromamba", "create", "-y", "-q", "-p", tmp / "r", "--file", Path("r-environment.txt").resolve())
        fish.to_csv(tmp / "fish.csv", index=False)
        versions = run(tmp / "r/bin/Rscript", "coxme_fits.R", tmp / "fish.csv", tmp).strip()
        return versions, *(pd.read_csv(tmp / name) for name in ("fits.csv", "ph.csv", "zph_on_coxme.csv"))
