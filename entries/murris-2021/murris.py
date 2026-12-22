"""Loading and measures for EBRAINS dataset 2WE9-RYF, version v1 (Murris et al. 2021).

Where the parameters come from:

- Files are streamed into memory from the EBRAINS data proxy. For this dataset the proxy puts "v1.0" in front of the
  path without a slash, so the path starts with an encoded slash (see `file_url`).
- 400-trial bins, d-prime, criterion and reaction times are the deposited ones; nothing is recomputed from trials.
- Random intercepts, 5,000 parametric simulations and percentiles at alpha/2/6: STAR Methods, "LME models". One
  intercept per monkey and round is `monkey_rd` in the authors' dprime_stats.R. The REML fit searches the variance
  ratio on a grid (a standard choice).
- Colour task: runs with more than 200 answered trials, the run lists for high and parathreshold cues, the
  interference sessions and the sessions of each round are those of the authors' scripts, named where they are used.
  Duration levels are those of the Methods (criteria of the interference claims).
- Squared percent correct, sequential sums of squares: criteria of the interference claims (Table S1).
- 18-connectivity for clusters: criterion of fig4a-increased-categorical-response.
- Patch and network models: criteria of the Table S4, S5 and Figure 5 claims.
"""
from __future__ import annotations

import gzip
import io
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
import scipy.io as sio
import statsmodels.api as sm
import statsmodels.formula.api as smf
from scipy import ndimage, stats

KG_ID = "87a63af5-06ac-4fec-89e0-b7f1a9d6c192"
PROXY = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
BEH = "data_storage - behavior/"
FMRI = "data_storage - fMRI/"


def file_url(name: str) -> str:
    """Address of a file, named as in the listing without its "v1.0/"."""
    return f"{PROXY}/%2F{urllib.parse.quote(name)}"


def fetch(name: str, tries: int = 5) -> bytes:
    """A whole file, read into memory."""
    for attempt in range(tries):
        try:
            with fsspec.open(file_url(name), "rb", encoded=True, block_size=0) as f:
                return f.read()
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def fetch_many(names, workers=16):
    """Several files at once, as {name: bytes}."""
    names = list(names)
    with ThreadPoolExecutor(workers) as ex:
        return dict(zip(names, ex.map(fetch, names)))


def read_csv(name: str, **kw) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(fetch(name)), **kw)


# ---------------------------------------------------------------- profile task
SNR_LEVELS = range(6)
PROFILE = BEH + "behaviour_profile_task/behaviour_data_400trialbins/data/"


def load_profile_bins():
    """d-prime and criterion per 400-trial bin, and reaction times, with 0/1 columns for the models."""
    out = []
    for name in ("behavior_dprime_ccrit_bin400.csv", "behavior_rt_bin400.csv"):
        d = read_csv(PROFILE + name, index_col=0)
        d["post"] = (d.time == "post") * 1.0
        d["paired"] = (d.stim_category == "paired") * 1.0
        d["lvf"] = (d.visual_field == "LVF") * 1.0
        d["rvf"] = 1 - d.lvf
        d["stimvf"] = (d.stim_vf == "paired") * 1.0
        d["monkey_round"] = d.monkey + d["round"]
        out.append(d)
    return out


def design(d, terms):
    """Fixed-effect matrix; a term is a column of `d` or a product written 'a:b'."""
    cols = [np.ones(len(d))]
    for t in terms:
        cols.append(np.prod([d[c].to_numpy(float) for c in t.split(":")], axis=0))
    return np.column_stack(cols)


def _theta_grid(n_factors):
    g = np.concatenate([[0.0], np.geomspace(0.003, 6.0, 70 if n_factors == 1 else 26)])
    return [(t,) for t in g] if n_factors == 1 else [(a, b) for a in g for b in g]


def _reml(X, Zs, S, yy, n):
    """REML fits for many responses of one design. S = [X Z]'y (columns: responses), yy = y'y.

    The variance ratios are searched over a grid (one factor: refined by a parabola)."""
    p = X.shape[1]
    Z = np.hstack(Zs)
    XX, XZ, ZZ = X.T @ X, X.T @ Z, Z.T @ Z
    grid = _theta_grid(len(Zs))
    crit = np.empty((len(grid), S.shape[1]))
    betas = np.empty((len(grid), p, S.shape[1]))
    s2 = np.empty_like(crit)
    for i, th in enumerate(grid):
        lam = np.concatenate([np.full(z.shape[1], t) for z, t in zip(Zs, th)])
        M = np.eye(len(lam)) + lam[:, None] * ZZ * lam
        W = lam[:, None] * np.linalg.solve(M, np.diag(lam))     # V^-1 = I - Z W Z'
        A = XX - XZ @ W @ XZ.T
        b = S[:p] - XZ @ W @ S[p:]
        beta = np.linalg.solve(A, b)
        rss = yy - np.einsum("ij,ij->j", S[p:], W @ S[p:]) - np.einsum("ij,ij->j", b, beta)
        s2[i] = rss / (n - p)
        crit[i] = np.linalg.slogdet(M)[1] + np.linalg.slogdet(A)[1] + (n - p) * np.log(s2[i])
        betas[i] = beta
    k = crit.argmin(0)
    j = np.arange(S.shape[1])
    beta = betas[k, :, j].T
    if len(Zs) == 1:                          # parabola through the three grid points around the minimum
        inner = (k > 1) & (k < len(grid) - 1)
        a, m, c = (crit[np.clip(k + o, 0, len(grid) - 1), j] for o in (-1, 0, 1))
        den = a - 2 * m + c
        x = np.where(inner & (den > 0), 0.5 * (a - c) / np.where(den > 0, den, 1), 0.0)
        ba, bc = betas[np.clip(k - 1, 0, None), :, j].T, betas[np.clip(k + 1, None, len(grid) - 1), :, j].T
        beta = beta + 0.5 * x * (bc - ba) + 0.5 * x**2 * (ba - 2 * beta + bc)
    return beta, s2[k, j], [grid[i] for i in k[:1]][0]


def lmm(d, y, terms, groups, rng=None, nsim=5000, n_levels=6, alpha=0.05):
    """Random-intercept model by REML with parametric bootstrap percentile intervals.

    STAR Methods, "Behavioral analysis: main experiment (LME models)": 5,000 parametric simulations,
    percentiles alpha/2/n and 1 - alpha/2/n for n = 6 SNR levels. `groups` lists the columns that hold
    the random factors. Returns a table with estimate, low and high per term."""
    X = design(d, terms)
    Zs = [pd.get_dummies(d[g]).to_numpy(float) for g in groups]
    XZ = np.hstack([X] + Zs)
    v = d[y].to_numpy(float)
    n, p = X.shape
    beta, s2, th = _reml(X, Zs, (XZ.T @ v)[:, None], np.array([v @ v]), n)
    out = pd.DataFrame({"term": ["intercept"] + list(terms), "est": beta[:, 0]}).set_index("term")
    if rng is not None:
        mu, sd = X @ beta[:, 0], np.sqrt(s2[0])
        Ss, yys = [], []
        for start in range(0, nsim, 500):
            m = min(500, nsim - start)
            Y = mu[:, None] + sd * rng.standard_normal((n, m))
            for Z, t in zip(Zs, th):
                Y += Z @ (sd * t * rng.standard_normal((Z.shape[1], m)))
            Ss.append(XZ.T @ Y)
            yys.append(np.einsum("ij,ij->j", Y, Y))
        sims, _, _ = _reml(X, Zs, np.hstack(Ss), np.concatenate(yys), n)
        q = alpha / 2 / n_levels
        out["low"], out["high"] = np.quantile(sims, [q, 1 - q], axis=1)
    return out


# ------------------------------------------------------------------ colour task
VF = {225: "LVF", 315: "RVF"}
DURATIONS = {"m1": (33, 66, 100, 200, 400), "m2": (50, 100, 150, 300, 500)}
MIN_ANSWERED = 200


def load_color(folder, names):
    """Trials of the colour task with a colour target and an answer, for the given session files.

    `level` is the duration level of the Methods (0 to 4, by the nominal durations of each monkey) and
    `level_in_file` the rank of the duration within the session file, which is what the authors' scripts use.
    Runs with 200 answered trials or fewer are left out, as in the authors' scripts (clean_up_df_stim.py)."""
    files = fetch_many([f"{BEH}{folder}/{n}.csv" for n in names])
    out = []
    for name, raw in zip(names, files.values()):
        d = pd.read_csv(io.BytesIO(raw))
        d = d[d.Answer.isin([0, 1])]
        d = d[d.groupby("Run").Answer.transform("size") > MIN_ANSWERED]
        d["level_in_file"] = d.TargetTime.rank(method="dense").astype(int) - 1
        d = d[d.Condition.str.lower().str.contains("task_a|task_b")]
        nominal = np.array(DURATIONS[name[:2]])
        d["level"] = np.abs(d.TargetTime.to_numpy(float)[:, None] - nominal).argmin(1)
        d["ms"] = d.TargetTime
        d["monkey"], d["session"], d["date"] = name[:2], name, name[3:]
        d["run"] = name + "_" + d.Run.astype(str)
        d["cue"] = d.DistractorCategory.fillna("none").str.lower()
        d["vf"] = d.DistractorPosition.map(VF).fillna("none")
        d["stim"] = d.Condition.str.endswith("_stim")
        out.append(d[["monkey", "session", "date", "run", "Run", "ms", "level", "level_in_file", "cue", "vf",
                      "stim", "Answer"]])
    return pd.concat(out, ignore_index=True)


def cell_means(d, by):
    """Proportion correct per run and cell, with its square (Methods: the models use squared % correct)."""
    c = d.groupby(["monkey", "run"] + list(by)).Answer.mean().rename("p").reset_index()
    c["y"] = (100 * c.p) ** 2
    return c


def anova(c, formula):
    """Linear model with sequential sums of squares, in the order of the paper's Tables S1 and S2."""
    fit = smf.ols(formula, c).fit()
    return sm.stats.anova_lm(fit)[["df", "F", "PR(>F)"]], fit


def tukey(c, fit, factor="level"):
    """Tukey's HSD between the levels of `factor`, with the residual variance of the fitted model."""
    g = c.groupby(factor).y.agg(["mean", "size"])
    rows = []
    for a in g.index:
        for b in g.index[g.index > a]:
            diff = g["mean"][b] - g["mean"][a]
            q = abs(diff) / np.sqrt(fit.mse_resid / 2 * (1 / g["size"][a] + 1 / g["size"][b]))
            rows.append((a, b, diff, stats.studentized_range.sf(q, len(g), fit.df_resid)))
    return pd.DataFrame(rows, columns=["low", "high", "difference", "p"]).set_index(["low", "high"])


def friedman(c, factor, value="p"):
    """Friedman's test with runs as blocks; runs that lack a level of `factor` are left out."""
    w = c.pivot(index="run", columns=factor, values=value)
    w = w.dropna()
    r = stats.friedmanchisquare(*w.T.to_numpy())
    return r.statistic, r.pvalue, len(w)


# ------------------------------------------------------------------- SNR test
def load_snr_test(names):
    """Answered trials of the SNR test (Figure 1D): monkey, category, run, SNR and correct (1) or not (0)."""
    rows = []
    for name, raw in fetch_many(names).items():
        c = sio.loadmat(io.BytesIO(raw), simplify_cells=True)["c"]
        monkey, cat = name.split("/")[-1][9:11], name.split("/")[-1][12:16]
        run = 0
        for r in np.atleast_1d(c):
            r = np.atleast_1d(r)
            if r.size == 0:
                continue
            run += 1
            for t in r:
                t = t if isinstance(t, dict) else {k: getattr(t, k) for k in t._fieldnames}
                answer = np.squeeze(t["Answer"])
                if answer.size == 1 and float(answer) in (0.0, 1.0):
                    rows.append((monkey, {"face": "face", "bodi": "body"}[cat],
                                 f"{name.split('_')[-2]}_{run}", float(np.squeeze(t["SNR"])), int(answer)))
    return pd.DataFrame(rows, columns=["monkey", "category", "run", "snr", "correct"])


# ----------------------------------------------------------------------- maps
def load_map(name):
    """A NIfTI file of the dataset as an array, with its affine (millimetres in D99 space)."""
    import nibabel as nib
    b = fetch(name)
    while b[:2] == b"\x1f\x8b":
        b = gzip.decompress(b)
    img = nib.Nifti1Image.from_bytes(b)
    return np.squeeze(np.asarray(img.dataobj)).astype(float), img.affine


def cluster_map(p, t, threshold, sign, min_size):
    """Clusters (18-connectivity) with p below the threshold and one sign of t: labels and kept sizes."""
    lab, n = ndimage.label((p > 0) & (p < threshold) & (np.sign(t) == sign),
                           ndimage.generate_binary_structure(3, 2))
    size = np.bincount(lab.ravel(), minlength=n + 1)
    return lab, {k: int(size[k]) for k in range(1, n + 1) if size[k] >= min_size}


def at_peak(p, t, affine, xyz, threshold, sign, min_size):
    """Size of the surviving cluster that covers a peak (0 if none), and the distance to the nearest one."""
    ijk = np.round(np.linalg.solve(affine, [*xyz, 1])[:3]).astype(int)
    lab, kept = cluster_map(p, t, threshold, sign, min_size)
    here = kept.get(int(lab[tuple(ijk)]), 0)
    vox = np.argwhere(np.isin(lab, list(kept)))
    near = np.linalg.norm(vox - ijk, axis=1).min() * abs(affine[0, 0]) if len(vox) else np.inf
    return here, near


# ------------------------------------------------------------------ patch betas
BETAS = FMRI + "fMRI_category_representations/beta_values/"


def load_patch_betas():
    """Per-run patch betas: the categorical response (paired minus control category) and the visual one.

    The visual response comes from mean_facebody_roi_smooth_4mm.csv, since the `beta` column of its cleaned
    version, which the authors' script reads, is empty. 0/1 columns: post, rh (right hemisphere), lvf,
    left (orientation), m2, paired (cue category), net_paired and net_object (patch network)."""
    c = read_csv(BETAS + "cat_resp_facebody_roi_smooth_4mm_cleaned.csv", index_col=0).rename(
        columns={"patch_hemisphere": "hemi", "beta_categorical_response": "beta", "patch_category": "net"})
    v = read_csv(BETAS + "mean_facebody_roi_smooth_4mm.csv", index_col=0).rename(
        columns={"value": "beta", "times": "pairing", "patch_hemi": "hemi"})
    v["monkey"] = v.monkey.map({"dozer": "m1", "tank": "m2"})
    body = v.monkey == "m1"                                   # body was paired in M1, face in M2 (round 1)
    v["paired"] = np.where(body, v.category == "body", v.category == "face") * 1.0
    own = np.where(body, v.patch_category == "Body", v.patch_category == "Face")
    v["net"] = np.where(v.patch_category == "Other", "object", np.where(own, "paired", "control"))
    for d in (c, v):
        d["post"], d["rh"] = (d.pairing == "post") * 1.0, (d.hemi == "right") * 1.0
        d["lvf"], d["left"] = (d.vf == "lvf") * 1.0, (d.orient == "left") * 1.0
        d["m2"] = (d.monkey == "m2") * 1.0
        d["net_paired"], d["net_object"] = (d.net == "paired") * 1.0, (d.net == "object") * 1.0
    return c, v


def network_means(d):
    """Mean over the patches of a network, per run, condition and hemisphere (Methods, network analysis)."""
    by = ["monkey", "pairing", "run_no", "m2", "lvf", "left", "rh", "net", "net_object", "net_paired", "post"]
    return d.groupby(by + (["paired"] if "paired" in d else [])).beta.mean().reset_index()


def boot_lm(d, terms, rng, kind="parametric", nsim=5000):
    """Linear model with percentile 95% intervals from `nsim` bootstrap samples; estimate, low and high.

    kind: 'parametric' draws normal errors with the residual SD, 'residual' resamples the residuals, 'cases'
    resamples the rows, as `lm.boot` does in the authors' scripts."""
    X, y = design(d, terms), d.beta.to_numpy(float)
    n, p = X.shape
    pinv = np.linalg.pinv(X)
    b = pinv @ y
    res = y - X @ b
    if kind == "parametric":                 # least squares on y* = Xb + e, with e normal
        sims = b[:, None] + pinv @ (rng.standard_normal((n, nsim)) * np.sqrt(res @ res / (n - p)))
    elif kind == "residual":
        sims = b[:, None] + pinv @ res[rng.integers(n, size=(n, nsim))]
    else:
        w = rng.multinomial(n, np.full(n, 1 / n), size=nsim).astype(float)
        XX = np.einsum("ki,kj->kij", X, X).reshape(n, -1)
        sims = np.linalg.solve((w @ XX).reshape(nsim, p, p), (w @ (X * y[:, None]))[..., None])[..., 0].T
    low, high = np.quantile(sims, [0.025, 0.975], axis=1)
    return pd.DataFrame({"est": b, "low": low, "high": high}, index=["intercept"] + list(terms))


# ----------------------------------------------- runs and sessions of the authors' scripts
# High or parathreshold cues, by run (scripts_storage/Figure1E_TableS1_interference_initial,
# main_highlow_facebodynone.py). The session files do not say which SNR a run used.
HIGH_SNR_RUNS = {
    "m1": {"20181029": [2, 4, 6], "20181030": [1, 3, 5, 7], "20181031": [2, 4], "20181123": [2, 4, 6],
           "20181130": [1, 3, 5, 7]},
    "m2": {"20181029": [2, 4, 6], "20181030": [1, 3], "20181031": [3], "20181123": [2, 4], "20181130": [4]}}
PARATHRESHOLD_RUNS = {
    "m1": {"20181029": [1, 3, 5], "20181030": [2, 4, 6], "20181031": [1, 3, 5], "20181123": [1, 3, 5],
           "20181130": [2, 4, 6]},
    "m2": {"20181029": [1, 3, 5], "20181030": [2, 4], "20181031": [1, 2], "20181123": [1, 3],
           "20181130": [1, 2, 3]}}
# Interference tests of the main experiment, date: round (scripts_storage/Figure2C_TableS2_...,
# main_fig2d_color_test_fridays.py and clean_fig2d_color_test_fridays.py).
INTERFERENCE = {
    "m1": {"20180629": 1, "20180706": 1, "20180824": 2, "20180928": 3, "20181005": 3, "20181012": 4,
           "20181019": 4, "20181109": 5, "20181116": 5},
    "m2": {"20180713": 1, "20180803": 1, "20180824": 2, "20180928": 3, "20181005": 3, "20181012": 4,
           "20181019": 4, "20181109": 5, "20181116": 5}}
# Association sessions of the five rounds (scripts_storage/Figure2D_colourtask_control,
# clean_fig2c_color_test_stim.py).
ASSOCIATION = {
    1: ["20180625", "20180627", "20180702", "20180704", "20180709"],
    2: ["20180813", "20180816", "20180820", "20180822", "20180827"],
    3: ["20180924", "20180926", "20181001", "20181003", "20181008"],
    4: ["20181010", "20181015", "20181017", "20181022", "20181024"],
    5: ["20181105", "20181107", "20181112", "20181114", "20181119"]}


def list_files(prefixes=("data_storage - behavior/", "data_storage - fMRI/")):
    """The dataset's files under the given folders, with size and MD5, from the data proxy's listing."""
    import json
    import urllib.request

    def one(prefix):
        out, marker = [], None
        while True:
            q = {"limit": 1000, "prefix": "v1.0/" + prefix, **({"marker": marker} if marker else {})}
            with urllib.request.urlopen(f"{PROXY}?{urllib.parse.urlencode(q)}", timeout=300) as r:
                page = json.load(r)["objects"]
            out += page
            if len(page) < 1000:
                return out
            marker = page[-1]["name"]

    with ThreadPoolExecutor(len(prefixes)) as ex:
        f = pd.DataFrame(sum(ex.map(one, prefixes), []))
    f = f[f.bytes > 0]
    f["name"] = f.name.str.replace(r"^v1\.0/", "", regex=True)
    return f.set_index("name")[["bytes", "hash"]]
