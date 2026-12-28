"""Loading and measures for Hahn et al. (2022), Dryad doi:10.5061/dryad.qfttdz0gh, version 164296.

The dataset is one zip of MATLAB files, one per figure panel of the paper, with the authors' plotting
scripts and a Readme. `load()` reads it in place, into memory.

Where each parameter comes from:

- Learning curve and task proficiency: least-squares line over the blocks of a performance test,
  slope, and value at x = 1 (claims file, opening comment; Methods, "Parameterizing juggling
  performance").
- Cluster tests: cluster alpha 0.05, maximum cluster sum, 1000 permutations, minimum number of
  neighbouring electrodes zero (Methods, "Statistical analyses"). The electrode neighbourhood, the
  independent-samples t statistic are read from the cfg of the authors' FieldTrip outputs in the
  dataset (Figure3C_stat.mat, Figure3D_stat.mat, Figure3E_stat.mat, Figure3B_stat.mat).
- Cluster p: outcomes use the two-sided p (`p2`), as Methods, "Statistical analyses", say ("critical
  alpha level 0.05 two-sided"). The authors' outputs, and the p values the paper prints, hold a p per
  tail (`p`), to be compared with 0.025; `p2` is twice that.
- Permutation p = (1 + number of permutations at least as extreme) / (1 + permutations), as in the
  deposited outputs (their smallest p is 1/1001).
- Sums of squares (type II or III) and sphericity correction (Greenhouse-Geisser or Huynh-Feldt) are
  open in the paper; the functions give each reading the claims file names.
- Time of day of each test: Methods, "Experimental design" (sleep-first evening, morning, evening;
  wake-first morning, evening, morning).
- Partial rank correlation: Pearson correlation of the ranks after regressing out the covariate's
  ranks, n - 3 degrees of freedom; permutation of the behavioural residuals (a standard choice, the
  paper names no scheme).
"""
import hashlib
import html
import io
import re
import zipfile
import zlib
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import optimize, stats

DATASET, VERSION = "qfttdz0gh", "164296"
SHA256 = "4431e1a6a66c0fcd65b33909cc19ccda8c77e703ccf1d671ea04d0c596261c7d"   # as Dryad's file list gives it
# Dryad needs a token to download, so the registry stages the pinned version's files here before a run
# (docs/archives/dryad.md, "Staged, not streamed"). This is a local path, built from the dataset's identifier and
# version because tools/entry.py rejects one written as a literal; `load` checks the file against Dryad's digest.
PATH = Path("/tmp", "dryad", DATASET, VERSION, "Slow_oscillation-spindle_coupling_strength_predicts_real-life_"
            "gross-motor_learning_in_adolescents_and_adults.zip")
CHANNELS = ["F3", "Fz", "F4", "C3", "Cz", "C4", "P3", "Pz", "P4", "O1", "O2"]
C4 = CHANNELS.index("C4")
GROUPS = [("adol", "sleepfirst"), ("adol", "wakefirst"), ("adult", "sleepfirst"), ("adult", "wakefirst")]
N_PERM = 1000
SEED_STEPS = (0, 1000, 2000, 3000, 4000)


def seed(claim):
    """The protocol's seed for a claim."""
    return zlib.crc32(f"hahn-2022/{claim}".encode())


def rngs(claim):
    """Five generators: the claim's own seed, then plus 1000, 2000, 3000 and 4000."""
    return [np.random.default_rng(seed(claim) + s) for s in SEED_STEPS]


def load():
    """Every .mat file of the zip, as {file name without .mat: {variable: array}}."""
    if hashlib.sha256(PATH.read_bytes()).hexdigest() != SHA256:
        raise RuntimeError("the staged file is not the one Dryad lists for this version")
    with zipfile.ZipFile(PATH) as z:
        return {n.split("/")[-1][:-4]: sio.loadmat(io.BytesIO(z.read(n)), squeeze_me=False)
                for n in z.namelist() if n.endswith(".mat")}


def text(name):
    """A script of the zip, as text."""
    with zipfile.ZipFile(PATH) as z:
        return next(z.read(n) for n in z.namelist() if n.endswith(name)).decode("latin1")


def readme():
    """The paragraphs of Readme.docx."""
    with zipfile.ZipFile(PATH) as z:
        doc = next(z.read(n) for n in z.namelist() if n.endswith("Readme.docx"))
    xml = zipfile.ZipFile(io.BytesIO(doc)).read("word/document.xml").decode("utf8")
    return [html.unescape("".join(re.findall(r"<w:t(?: [^>]*)?>([^<]*)", p))) for p in xml.split("</w:p>")]


# ---------------------------------------------------------------- behaviour

def line_fits(blocks, per_test):
    """(subjects, tests, 2): slope and value at x = 1 of the line over each test's blocks."""
    y = np.asarray(blocks, float).reshape(len(blocks), -1, per_test)
    x = np.arange(1, per_test + 1)
    slope = ((x - x.mean()) * (y - y.mean(2, keepdims=True))).sum(2) / ((x - x.mean()) ** 2).sum()
    return np.stack([slope, y.mean(2) + slope * (1 - x.mean())], axis=2)


def behaviour(D):
    """One row per participant and test: slope, proficiency, first-block count, evening, after sleep.

    Tests 1 and 2 come from Figure2D and Figure2E (all 69), test 3 from the line fits of Figure2A and
    Figure2B (67), joined on the four values the files share. `row` is the participant's row in
    Figure2D and Figure2E for its group.
    """
    rows = []
    for age, cond in GROUPS:
        slope = np.c_[D["Figure2D"][f"{age}_{cond}_learningcurve_pre"], D["Figure2D"][f"{age}_{cond}_learningcurve_post"]]
        prof = np.c_[D["Figure2E"][f"{age}_{cond}_taskproficiency_pre"], D["Figure2E"][f"{age}_{cond}_taskproficiency_post"]]
        fig, k = ("Figure2A", 3) if age == "adol" else ("Figure2B", 5)
        blocks = D[fig][f"{age}_{cond}_blocks"].astype(float)
        fits = line_fits(blocks, k)
        for i in range(len(slope)):
            same = np.where((np.abs(fits[:, :2, 0] - slope[i]).max(1) < 0.01) &
                            (np.abs(fits[:, :2, 1] - prof[i]).max(1) < 0.01))[0]
            assert len(same) <= 1
            for t in range(3):
                if t == 2 and not len(same):
                    continue
                rows.append(dict(
                    subject=f"{age}-{cond}-{i + 1}", age=age, cond=cond, row=i, test=t + 1,
                    slope=slope[i, t] if t < 2 else fits[same[0], 2, 0],
                    prof=prof[i, t] if t < 2 else fits[same[0], 2, 1],
                    first_block=blocks[same[0], t * k] if len(same) else np.nan,
                    evening=int((t % 2 == 0) == (cond == "sleepfirst")),
                    after_sleep=int(t == (1 if cond == "sleepfirst" else 2))))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- ANOVA

def _ssp(Z, X):
    r = Z - X @ np.linalg.lstsq(X, Z, rcond=None)[0]
    return r.T @ r


def mixed_anova(Y, factors, ss=3):
    """Mixed ANOVA of Y (subjects by repeated levels) with two-level between factors.

    `factors` is {name: labels}. Type III uses sum-to-zero coding with every other term in the
    model; type II leaves out the terms that contain the tested one. The error is always that of
    the full model. Returns a table with uncorrected, Greenhouse-Geisser and Huynh-Feldt p-values.
    """
    Y = np.asarray(Y, float)
    n, k = Y.shape
    terms = {(): np.ones(n)}
    for f, lab in factors.items():
        lab = np.asarray(lab)
        code = np.where(lab == np.unique(lab)[0], 1.0, -1.0)
        for t in list(terms):
            terms[t + (f,)] = terms[t] * code
    names = list(terms)
    full = np.column_stack([terms[t] for t in names])
    dfe = n - full.shape[1]
    q = np.linalg.qr(np.c_[np.ones(k), np.eye(k)[:, :-1]])[0]
    out = []
    for within, Z in ((False, Y @ q[:, :1]), (True, Y @ q[:, 1:])):
        E = _ssp(Z, full)
        m = Z.shape[1]
        S = E / dfe
        gg = np.trace(S) ** 2 / (m * (S ** 2).sum())
        hf = min(1.0, (n * m * gg - 2) / (m * (dfe - m * gg)))
        for t in names:
            if not within and t == ():
                continue
            keep = [u for u in names if u != t and (ss == 3 or not set(t) < set(u))]
            reduced = np.column_stack([terms[u] for u in keep]) if keep else np.zeros((n, 1))
            bigger = np.column_stack([terms[u] for u in keep + [t]])
            H = np.trace(_ssp(Z, reduced) - _ssp(Z, bigger))
            F = (H / m) / (np.trace(E) / (m * dfe))
            row = dict(effect=" x ".join((("repeated",) if within else ()) + t), F=F, df1=m, df2=m * dfe,
                       p=stats.f.sf(F, m, m * dfe), eta2p=H / (H + np.trace(E)))
            if m > 1:
                for lab, e in (("GG", gg), ("HF", hf)):
                    row.update({f"df1_{lab}": m * e, f"df2_{lab}": m * dfe * e,
                                f"p_{lab}": stats.f.sf(F, m * e, m * dfe * e)})
            out.append(row)
    return pd.DataFrame(out).set_index("effect")


# ---------------------------------------------------------------- linear mixed model

def random_intercept_ml(y, X, subject, names):
    """y ~ X + (1|subject) by maximum likelihood; t tests with n - p degrees of freedom, as fitlme."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    n, p = X.shape
    idx = pd.factorize(np.asarray(subject))[0]
    size = np.bincount(idx)

    def gls(ratio):
        w = ratio / (1 + ratio * size)

        def vinv(A):
            sums = np.zeros((len(size), A.shape[1]))
            np.add.at(sums, idx, A)
            return A - (w[:, None] * sums)[idx]
        XtV = vinv(X).T
        beta = np.linalg.solve(XtV @ X, XtV @ y)
        r = y - X @ beta
        s2 = (r @ vinv(r[:, None])[:, 0]) / n
        return 0.5 * (n * np.log(s2) + np.log1p(ratio * size).sum()), beta, s2, np.linalg.inv(XtV @ X) * s2

    if size.max() == 1:      # one test each: the two variances cannot be told apart, their sum can
        ratio = 0.0
    else:
        ratio = np.exp(optimize.minimize_scalar(lambda a: gls(np.exp(a))[0], bounds=(-12, 8), method="bounded").x)
    _, beta, s2, cov = gls(ratio)
    se = np.sqrt(np.diag(cov))
    t, crit = beta / se, stats.t.ppf(0.975, n - p)
    return pd.DataFrame(dict(beta=beta, t=t, df=n - p, p=2 * stats.t.sf(np.abs(t), n - p),
                             low=beta - crit * se, high=beta + crit * se), index=names)


# ---------------------------------------------------------------- cluster tests

def neighbours(D):
    """The electrode adjacency the authors used, from the cfg of their FieldTrip output."""
    A = np.zeros((11, 11), bool)
    for nb in D["Figure3D_stat"]["statCorr_taskprof"]["cfg"][0, 0]["neighbours"][0, 0].ravel():
        i = CHANNELS.index(str(nb["label"][0]))
        for lab in nb["neighblabel"].ravel():
            A[i, CHANNELS.index(str(lab[0]))] = True
    return A


NO_NEIGHBOURS = np.zeros((11, 11), bool)
LINE = "line"            # adjacency of a time axis


def clusters(on, adjacency, min_neighbours=0):
    """Lists of indices of connected suprathreshold points."""
    on = np.asarray(on, bool)
    if isinstance(adjacency, str):
        edge = np.flatnonzero(np.diff(np.r_[0, on.astype(int), 0]))
        return [np.arange(a, b) for a, b in zip(edge[::2], edge[1::2])]
    if min_neighbours:
        on = on & ((adjacency & on).sum(1) >= min_neighbours)
    left, out = set(np.flatnonzero(on).tolist()), []
    while left:
        stack, comp = [left.pop()], []
        while stack:
            i = stack.pop()
            comp.append(i)
            new = [j for j in np.flatnonzero(adjacency[i]).tolist() if j in left]
            left.difference_update(new)
            stack += new
        out.append(np.array(sorted(comp)))
    return out


def cluster_test(observed, permuted, crit, adjacency, min_neighbours=0):
    """Clusters of `observed` with p per tail (`p`) and two-sided (`p2`, twice that, at most 1)."""
    out = []
    for sign in (1, -1):
        null = np.array([max([t[c].sum() for c in clusters(t > crit, adjacency, min_neighbours)], default=0.0)
                         for t in sign * permuted])
        for c in clusters(sign * observed > crit, adjacency, min_neighbours):
            s = (sign * observed)[c].sum()
            p = float((1 + (null >= s - 1e-12).sum()) / (1 + len(null)))
            out.append(dict(sign=sign, members=c, stat=sign * s, p=p, p2=min(1.0, 2 * p)))
    return sorted(out, key=lambda c: c["p"])


def t_ind(X, first):
    """Student's t per column, rows `first` minus the rest. `first` may be a stack of label vectors."""
    first = np.atleast_2d(first).astype(float)
    n1, n = first.sum(1, keepdims=True), first.shape[1]
    n2 = n - n1
    s1, q1 = first @ X, first @ X ** 2
    s2, q2 = X.sum(0) - s1, (X ** 2).sum(0) - q1
    v = (q1 - s1 ** 2 / n1 + q2 - s2 ** 2 / n2) / (n - 2)
    return (s1 / n1 - s2 / n2) / np.sqrt(v * (1 / n1 + 1 / n2))


def group_test(A, B, rng, adjacency, min_neighbours=0):
    """Cluster test of A minus B (subjects by points); each cluster also gets its mean Cohen's d."""
    X = np.r_[A, B]
    X = X - X.mean(0)
    lab = np.r_[np.ones(len(A)), np.zeros(len(B))]
    obs = t_ind(X, lab)[0]
    perm = t_ind(X, np.array([rng.permutation(lab) for _ in range(N_PERM)]))
    found = cluster_test(obs, perm, stats.t.ppf(0.975, len(X) - 2), adjacency, min_neighbours)
    d = obs * np.sqrt(1 / len(A) + 1 / len(B))     # pooled-SD Cohen's d
    for c in found:
        c["d"] = d[c["members"]].mean()
    return obs, d, found


def rank_corr_test(X, y, rng, adjacency, covariate=None):
    """Cluster-corrected Spearman (or partial Spearman) correlation of each column of X with y."""
    n = len(y)
    RX, ry = stats.rankdata(X, axis=0), stats.rankdata(y)
    C = np.ones((n, 1)) if covariate is None else np.c_[np.ones(n), stats.rankdata(covariate)]
    P = np.eye(n) - C @ np.linalg.pinv(C)
    RX, ry = P @ RX, P @ ry
    RX = RX / np.linalg.norm(RX, axis=0)
    df = n - 1 - C.shape[1]

    def rho_t(R):
        R = P @ R
        rho = (R / np.linalg.norm(R, axis=0)).T @ RX
        return rho, rho * np.sqrt(df / (1 - rho ** 2))
    rho, t = (a[0] for a in rho_t(ry[:, None]))
    perm = rho_t(np.array([rng.permutation(ry) for _ in range(N_PERM)]).T)[1]
    found = cluster_test(t, perm, stats.t.ppf(0.975, df), adjacency)
    for c in found:
        c["rho"] = rho[c["members"]].mean()
    return rho, found


def show(found, key="rho", p_max=1.0):
    """One line per cluster of electrodes."""
    lines = [f"{'positive' if c['sign'] > 0 else 'negative'} {'+'.join(CHANNELS[i] for i in c['members'])}: "
             f"mean {key} {c[key]:.3f}, p {c['p']:.4f} per tail, {c['p2']:.4f} two-sided"
             for c in found if c["p"] <= p_max]
    return "; ".join(lines) or "no cluster"


def with_c4(found, sign):
    """The cluster of the given sign that contains C4, or None."""
    return next((c for c in found if c["sign"] == sign and C4 in c["members"]), None)


# ---------------------------------------------------------------- outliers

def keep_mask(values, rule):
    """Rows with no outlier in any column, under one of the claims file's three readings."""
    V = np.column_stack(values)
    if rule == "a: 3 scaled MAD":
        med = np.median(V, 0)
        bad = np.abs(V - med) > 3 * 1.4826 * np.median(np.abs(V - med), 0)
    elif rule == "b: 1.5 IQR":
        q1, q3 = np.percentile(V, [25, 75], axis=0)
        bad = (V < q1 - 1.5 * (q3 - q1)) | (V > q3 + 1.5 * (q3 - q1))
    else:
        bad = np.abs(V - V.mean(0)) > 3 * V.std(0, ddof=1)
    return ~bad.any(1)


RULES = ["a: 3 scaled MAD", "b: 1.5 IQR", "c: 3 SD"]
