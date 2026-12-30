"""Loading and measures for OPENNEURO:ds005448 ("STReEF"), snapshot 1.0.0.

Used by reproduce_jelsma_2025.ipynb (Jelsma et al. 2025, doi:10.1016/j.ynirp.2025.100274).

Where each parameter comes from:

- "the criterion": claims/jelsma-2025.yaml, which cites the paper and its code.
- "the code": https://github.com/UMCU-EpiLAB/umcuEpi_CCEP_DTI at commit
  a06c6e6768e941fdfe3b9e1074a0cfd4d58f15c4, linked by the paper.
- "the R package": jaccard 0.1.2, https://github.com/cran/jaccard at commit
  f6d3888a59067b5d2ab1751e948923bd480f8ed9, named in the Methods (Inter-modal similarity).

Everything is read into memory from the addresses the archive gives for the snapshot; nothing is
written to disk.
"""

import io
import re
import time
from concurrent.futures import ThreadPoolExecutor

import networkx as nx
import numpy as np
import pandas as pd
import requests
from scipy import io as sio
from scipy import optimize, special, stats

DATASET, TAG = "ds005448", "1.0.0"
PATIENTS = list(range(1, 14))
ECOG, SEEG = PATIENTS[:5], PATIENTS[5:]
NO_SOZ = [9, 13]  # SOZ not determined (Table 1)
DF_SMALL_FILE = 5_000_000  # bytes; everything except the recordings is smaller


def sub(p):
    return f"sub-STREEF{p:02d}"


def _get(url, headers=None, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, headers=headers, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(2**k)


class Snapshot:
    """The file list of the pinned snapshot, and its small files, read on demand."""

    def __init__(self):
        query = (
            f'{{ snapshot(datasetId: "{DATASET}", tag: "{TAG}") '
            "{ files(recursive: true) { filename size annexed id urls } } }"
        )
        for k in range(5):
            r = requests.post(
                "https://openneuro.org/crn/graphql", json={"query": query}, timeout=120
            )
            if r.ok and r.json().get("data"):
                break
            time.sleep(2**k)
        self.files = {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
        self._cache = {}

    def names(self, pattern):
        return sorted(n for n in self.files if re.search(pattern, n))

    def read(self, name):
        if name not in self._cache:
            self._cache[name] = _get(self.files[name]["urls"][0])
        return self._cache[name]

    def preload(self):
        """Fetch every file except the recordings (about 5 MB in all)."""
        small = [n for n, f in self.files.items() if (f["size"] or 0) < DF_SMALL_FILE]
        with ThreadPoolExecutor(8) as ex:
            list(ex.map(self.read, small))
        return small

    def tsv(self, name):
        return pd.read_csv(io.BytesIO(self.read(name)), sep="\t", keep_default_na=False)

    def csv(self, name):
        return pd.read_csv(io.BytesIO(self.read(name)))

    def mat(self, name):
        return sio.loadmat(io.BytesIO(self.read(name)))

    def read_range(self, name, start, stop):
        """Bytes start to stop (exclusive) of a recording, from its pinned object version."""
        data = _get(self.files[name]["urls"][0], {"Range": f"bytes={start}-{stop - 1}"})
        if len(data) != stop - start:
            raise IOError(f"{name}: asked for {stop - start} bytes, got {len(data)}")
        return data


def _strings(cell):
    return [str(np.ravel(c)[0]) for c in np.ravel(cell)]


def load_patient(snap, p):
    """The deposited networks of one patient and the CCEPs behind the effective one."""
    d = f"derivatives/{sub(p)}/{sub(p)}_ses-1_"
    e, s = snap.mat(d + "Effective_Connectivity.mat"), snap.mat(d + "Structural_Connectivity.mat")
    runs = []
    for n in snap.names(rf"^derivatives/{sub(p)}/.*_N1sChecked\.mat$"):
        m = snap.mat(n)
        runs.append(
            dict(
                file=n,
                run=re.search(r"run-(\d+)", n)[1],
                data_name=str(m["dataName"][0]),
                ch=_strings(m["ch"]),
                stimsets=m["cc_stimsets"].astype(int) - 1,
                checked=m["checked"].astype(bool),
                sample=m["n1_peak_sample"],
                amplitude=m["n1_peak_amplitude"],
            )
        )
    return dict(
        p=p,
        modality=str(e["modality"][0]),
        ch=_strings(e["ch_select"]),
        ec=e["EC_matrix"].astype(int),
        sc=s["SC_matrix"].astype(int),
        soz=e["soz_select"].ravel().astype(bool),
        vea=s["VEA"].ravel().astype(int),
        xyz=np.c_[e["x_select"], e["y_select"], e["z_select"]].astype(float),
        runs=runs,
    )


def contacts(snap, p):
    """electrodes.tsv without the rows of group 'other' (load_derivatives_data.m in the code)."""
    t = snap.tsv(f"{sub(p)}/ses-1/ieeg/{sub(p)}_ses-1_electrodes.tsv")
    return t[t.group != "other"].reset_index(drop=True)


def included(snap, p):
    """Included electrodes by the rule of the criterion's header (STReEF02 in the code)."""
    t = contacts(snap, p)
    yes = lambda c: t[c].str.lower() == "yes"
    if "graymatter" in t:
        out = yes("screw") | yes("csf") | (yes("whitematter") & (t.graymatter.str.lower() == "no"))
    else:
        out = yes("silicon")
    for n in snap.names(rf"^{sub(p)}/.*_channels\.tsv$"):
        c = snap.tsv(n)
        c = c[c.type.isin(["ECOG", "SEEG"])]
        assert list(c.name) == list(t.name)
        out |= (c.status == "bad").values
    return t, ~out.values


def effective_network(pat, which="checked"):
    """Both contacts of a stimulated pair joined to each contact with a CCEP, made symmetric
    (Methods, Effective connectivity; construct_connectivity.m), over the included electrodes.
    `which` is 'checked' (kept in the visual check), 'detected' (the detector alone), or a list with
    one channels x pairs array of kept responses per run."""
    ch = pat["runs"][0]["ch"]
    m = np.zeros((len(ch), len(ch)), bool)
    for i, r in enumerate(pat["runs"]):
        if isinstance(which, list):
            hit = which[i]
        else:
            hit = r["checked"] if which == "checked" else np.isfinite(r["sample"])
        for k, (a, b) in enumerate(r["stimsets"]):
            m[:, a] |= hit[:, k]
            m[:, b] |= hit[:, k]
    m |= m.T
    ix = [ch.index(c) for c in pat["ch"]]
    m = m[np.ix_(ix, ix)].astype(int)
    if not (isinstance(which, str) and which == "checked"):
        np.fill_diagonal(m, 0)
    return m


# ---- measures between two networks -------------------------------------------------------------


def density(m, squared=False):
    """Methods, equation 1.3. `squared` divides by N squared, as jaccard.m in the code does."""
    n = len(m)
    return m.sum() / (n * n if squared else n * (n - 1))


def jaccard(sc, ec):
    """Methods, equation 1.1."""
    return (sc & ec).sum() / (sc | ec).sum()


def jaccard_expected(sc, ec, squared=False):
    """Methods, equation 1.2."""
    a, b = density(sc, squared), density(ec, squared)
    return a * b / (a + b - a * b)


def log_ratio(sc, ec):
    """Methods, equation 1.4: log10 of structural-only over effective-only connections."""
    return np.log10((sc > ec).sum() / (ec > sc).sum())


def jaccard_test(x, y, accuracy=1e-5):
    """The test of jaccard.test.mca in the R package (Chung et al. 2019), in Python.

    The m entries are independent draws of (x, y) with P(x) and P(y) at their observed rates and x
    independent of y. The statistic is the Jaccard index less its expectation under the rates of
    the draw, and the p-value the probability of an absolute value at least the observed one. The
    package adds up configurations from the most probable down until they hold 1 - `accuracy` of
    the probability, and divides by what they hold.

    Returns that p-value (`p_mca`; 0 when no configuration in that set is as extreme, which means
    below `accuracy`, not zero) and the p-value over the whole distribution (`p_all`), from every
    configuration within 9 standard deviations of the mean in each count. `omitted` is an upper
    bound on the probability of the configurations outside that range, from the binomial tails of
    the three counts, so the exact p-value lies between `p_all` and `p_all` + `omitted`.
    """
    x, y = np.ravel(x).astype(bool), np.ravel(y).astype(bool)
    m, px, py = len(x), x.mean(), y.mean()
    obs = (x & y).sum() / (x | y).sum() - px * py / (px + py - px * py)
    probs = np.array([px * py, px * (1 - py), (1 - px) * py, (1 - px) * (1 - py)])
    lf = special.gammaln(np.arange(m + 1) + 1.0)
    lp = np.log(probs)

    def span(q):
        w = 9 * np.sqrt(m * q * (1 - q)) + 9
        return np.arange(max(0, int(m * q - w)), min(m, int(m * q + w)) + 1)

    omitted = sum(
        stats.binom.cdf(k[0] - 1, m, q) + stats.binom.sf(k[-1], m, q)
        for q, k in ((q, span(q)) for q in probs[:3])
    )
    b, c = np.meshgrid(span(probs[1]), span(probs[2]), indexing="ij")
    edges = np.arange(0, 60, 0.01)  # drop in log-probability below the mode, for the ordering
    base = lf[m] - lf[b] - lf[c] + b * lp[1] + c * lp[2]
    top = -np.inf
    parts = []
    for a in span(probs[0]):
        d = m - a - b - c
        ok = d >= 0
        logp = np.where(ok, base - lf[a] - lf[np.maximum(d, 0)] + a * lp[0] + d * lp[3], -np.inf)
        qx, qy = (a + b) / m, (a + c) / m
        with np.errstate(invalid="ignore", divide="ignore"):
            t = a / (a + b + c) - qx * qy / (qx + qy - qx * qy)
        hit = np.abs(np.nan_to_num(t)) >= abs(obs) * (1 - 1e-12)
        top = max(top, logp.max())
        w = np.exp(logp)
        # bins of -logp, on a fixed grid, for the total and for the extreme configurations
        k = np.clip((-logp[ok] / 0.01).astype(int), 0, 6000)
        parts.append(
            (np.bincount(k, w[ok], 6001), np.bincount(k, w[ok] * hit[ok], 6001))
        )
    total, extreme = (sum(q[i] for q in parts) for i in (0, 1))
    cum = np.cumsum(total)
    last = np.searchsorted(cum, 1 - accuracy)
    return dict(
        statistic=obs,
        p_mca=extreme[: last + 1].sum() / cum[last],
        p_all=extreme.sum(),
        covered=cum[-1],
        omitted=omitted,
        m=m,
    )


# ---- node measures -----------------------------------------------------------------------------


def betweenness(m):
    """Methods, equation 1.6, for a binary undirected network. Rounded so that nodes that tie do
    not get different ranks from floating-point error."""
    g = nx.from_numpy_array(m)
    b = nx.betweenness_centrality(g, normalized=False)
    return np.round([b[k] for k in range(len(m))], 8)


def node_proximity(xyz, with_self=False):
    """Median Euclidean distance (mm) to the other included electrodes (Methods, Network topology;
    calculate_topology.m). `with_self` counts the zero distance of the electrode to itself too."""
    d = np.linalg.norm(xyz[:, None] - xyz[None], axis=2)
    if with_self:
        return np.median(d, axis=1)
    return np.array([np.median(np.delete(r, k)) for k, r in enumerate(d)])


def node_table(patients, effective=None):
    """One row per included electrode of every patient. `effective` gives other effective networks
    by patient, in place of the deposited ones."""
    rows = []
    for p, q in patients.items():
        ec = q["ec"] if effective is None else effective[p]
        rows.append(
            pd.DataFrame(
                dict(
                    subj=p,
                    ch=q["ch"],
                    SCD=q["sc"].sum(0),
                    ECD=ec.sum(0),
                    BC_SC=betweenness(q["sc"]),
                    BC_EC=betweenness(ec),
                    NP=node_proximity(q["xyz"]),
                    NP_self=node_proximity(q["xyz"], with_self=True),
                    SOZ=q["soz"].astype(int),
                    VEA=q["vea"],
                )
            )
        )
    return pd.concat(rows, ignore_index=True)


# ---- statistics --------------------------------------------------------------------------------


def bh(p, alpha=0.05):
    """Benjamini-Hochberg step-up procedure (Methods, Network topology)."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    ok = p[o] <= alpha * np.arange(1, len(p) + 1) / len(p)
    out = np.zeros(len(p), bool)
    if ok.any():
        out[o[: np.max(np.nonzero(ok)) + 1]] = True
    return out


def bh_adjust(p):
    return stats.false_discovery_control(p, method="bh")


def own_rank(p, alpha=0.05):
    """The rule of the code's figure scripts: each p-value against its own rank / n x alpha."""
    p = np.asarray(p, float)
    r = stats.rankdata(p, method="ordinal")
    return p < alpha * r / len(p)


def correlations(nodes, a, b):
    """Spearman's rho of two columns per patient, two-sided, with both corrections."""
    rows = []
    for p, g in nodes.groupby("subj"):
        r = stats.spearmanr(g[a], g[b])
        rows.append((p, len(g), r.statistic, r.pvalue))
    t = pd.DataFrame(rows, columns=["patient", "n", "rho", "p"]).set_index("patient")
    t["sig"] = bh(t.p)
    t["sig_own_rank"] = own_rank(t.p)
    return t


QUANTILES = {"R type 7": "linear", "MATLAB prctile": "hazen"}


def quartiles(v):
    return {k: np.quantile(v, [0.25, 0.5, 0.75], method=q) for k, q in QUANTILES.items()}


def lmm(data, y, xs, group="subj"):
    """Linear model with a random intercept per group, by REML, the default of lme4's lmer.

    The likelihood is profiled over the ratio of the between-group to the residual variance.
    p-values and intervals use the t distribution with n - (fixed effects + 2) degrees of freedom,
    as the criterion says (852 for 857 electrodes and three fixed effects).
    """
    Y = data[y].to_numpy(float)
    X = np.column_stack([np.ones(len(data))] + [data[x].to_numpy(float) for x in xs])
    g = pd.factorize(data[group])[0]
    n, k = X.shape
    size = np.bincount(g)

    def whiten(theta2, v):
        # V^-1/2 for V = I + theta2 J in each group
        shrink = (1 - 1 / np.sqrt(1 + theta2 * size)) / size
        s = np.zeros((len(size),) + v.shape[1:])
        np.add.at(s, g, v)
        return v - (s * shrink.reshape(-1, *[1] * (v.ndim - 1)))[g]

    def fit(theta2):
        xw, yw = whiten(theta2, X), whiten(theta2, Y)
        xtx = xw.T @ xw
        beta = np.linalg.solve(xtx, xw.T @ yw)
        rss = ((yw - xw @ beta) ** 2).sum()
        s2 = rss / (n - k)
        dev = (n - k) * np.log(s2) + np.log(1 + theta2 * size).sum() + np.linalg.slogdet(xtx)[1]
        return dev, beta, s2, np.linalg.inv(xtx) * s2

    o = optimize.minimize_scalar(
        lambda q: fit(np.exp(q))[0], bounds=(-12, 6), method="bounded", options=dict(xatol=1e-10)
    )
    theta2 = float(np.exp(o.x))
    _, beta, s2, cov = fit(theta2)
    se = np.sqrt(np.diag(cov))
    df = n - k - 2
    t = beta / se
    half = stats.t.ppf(0.975, df) * se
    tab = pd.DataFrame(
        dict(coef=beta, se=se, t=t, p=2 * stats.t.sf(np.abs(t), df), low=beta - half, high=beta + half),
        index=["(Intercept)"] + list(xs),
    )
    between = theta2 * s2
    fixed = np.var(X @ beta, ddof=1)
    tot = fixed + between + s2
    return dict(
        table=tab,
        df=df,
        n=n,
        between=between,
        residual=s2,
        icc=between / (between + s2),
        fixed=fixed,
        r2_marginal=fixed / tot,
        r2_conditional=(fixed + between) / tot,
    )


# ---- the recordings ----------------------------------------------------------------------------


FS, BEFORE, AFTER = 2048, 4096, 1025  # Hz; samples before and after the pulse (-2 to 0.5 s)


def evoked(snap, p, run, pair, shift=0, methods=False):
    """The averaged, re-referenced response to one stimulated pair, from the raw recording.

    Follows the code (preprocess_ECoG.m, rerefCCEPdata.m): the pulses of a pair (either polarity;
    at most the median number per pair in the run), less the median of -2 to -0.1 s; in each
    pulse, less the median of the signals with less variance than the common average, filled up to
    10% of the signals with those of lowest variance 10 to 100 ms after the pulse.

    `methods` follows the text of the Methods (Effective connectivity) where the code departs from
    it ('both' returns the two): the baseline is the whole 2 s before the pulse, and the reference the median of the 10% of
    signals with the lowest variance. The Methods do not say over which part of the trial; the
    code's 10 to 100 ms is used (an assumption, for this variant alone).

    Reads only the bytes from 2 s before to 0.5 s after each pulse, all the detector looks at.
    `shift` moves the epochs by that many samples, as a control. Returns channels x 5121 samples,
    in the order of `contacts`, and the number of pulses.
    """
    stem = f"{sub(p)}/ses-1/ieeg/{sub(p)}_ses-1_task-SPESclin_run-{run}_"
    ch = snap.tsv(stem + "channels.tsv")
    keep = ch.type.isin(["ECOG", "SEEG"]).values
    names = list(ch.name[keep])
    ev = snap.tsv(stem + "events.tsv")
    a, b = pair
    first = ev.index[ev.electrical_stimulation_site == f"{a}-{b}"]
    second = ev.index[ev.electrical_stimulation_site == f"{b}-{a}"]
    site = ev.electrical_stimulation_site[ev.trial_type == "electrical_stimulation"]
    count = site.map(lambda x: "-".join(sorted(x.split("-")))).value_counts()
    most = int(count[count >= 5].median())
    start = ev.loc[list(first) + list(second), "sample_start"].astype(int).values[:most] + shift
    eeg, nb = stem + "ieeg.eeg", 4 * len(ch)
    n_samples = snap.files[eeg]["size"] // nb
    start = [s for s in start if s - 4096 >= 0 and s + 4096 <= n_samples]  # the code's 4 s epoch

    def epoch(s):
        raw = snap.read_range(eeg, (s - BEFORE) * nb, (s + AFTER) * nb)
        return np.frombuffer(raw, "<f4").reshape(-1, len(ch))[:, keep].T.astype(float)

    with ThreadPoolExecutor(5) as ex:
        raw = np.stack(list(ex.map(epoch, start)))
    kinds = [False, True] if methods == "both" else [methods]
    out = [_reference(raw, [names.index(a), names.index(b)], m) for m in kinds]
    return (out if methods == "both" else out[0]), len(start)


def _time():
    return np.arange(1, BEFORE + AFTER + 1) / FS - 2


def _baseline(methods):
    tt = _time()
    return (tt > -2) & (tt < (0 if methods else -0.1))


def _reference(raw, stimulated, methods):
    """Baseline, reference and average of the pulses x channels x samples of one pair."""
    tt, base = _time(), _baseline(methods)
    trials = raw - np.median(raw[:, :, base], axis=2, keepdims=True)
    trials[:, stimulated] = np.nan
    pre, post = (tt > -0.5) & (tt < -0.1), (tt > 0.01) & (tt < 0.1)
    for x in trials:
        v_post = np.var(x[:, post], axis=1, ddof=1)
        used = []
        if not methods:
            v_car = np.var(np.nanmean(x, 0)[pre], ddof=1)
            v_pre = np.var(x[:, pre], axis=1, ddof=1)
            used = list(np.flatnonzero((v_post < v_car) & (v_pre < v_car)))
        need = int(np.ceil(0.1 * (np.isfinite(x[:, 0]).sum() + 2)))
        rest = [k for k in np.argsort(v_post) if k not in used and np.isfinite(v_post[k])]
        used += rest[: max(0, need - len(used))]
        x -= np.median(x[used], axis=0)
    avg = trials.mean(0)
    return avg - np.median(avg[:, base], axis=1, keepdims=True)


def peakfinder(x0, sel, extrema):
    """matlab/external/peakfinder.m of the code, with its defaults (no threshold, end points
    included, no interpolation), for a vector. Returns 0-based positions and values of the peaks."""
    x0 = extrema * np.asarray(x0, float)
    dx = np.diff(x0)
    dx[dx == 0] = -np.finfo(float).eps
    ind = np.r_[0, np.flatnonzero(dx[:-1] * dx[1:] < 0) + 1, len(x0) - 1]
    x = x0[ind]
    low = left = x.min()
    if len(x) <= 2:
        k = int(x.argmax())
        ok = x[k] > low + sel
        return (ind[[k]], extrema * x[[k]]) if ok else (ind[:0], x[:0])
    sign = np.sign(np.diff(x[:3]))
    if sign[0] == sign[1]:
        drop = 1 if sign[0] <= 0 else 0
        x, ind = np.delete(x, drop), np.delete(ind, drop)
    n, mag, at, found, peaks = len(x), low, None, False, []
    i = -1 if x[0] >= x[1] else 0
    while i < n - 1:
        i += 1  # a peak
        if found:
            mag, found = low, False
        if x[i] > mag and x[i] > left + sel:
            at, mag = i, x[i]
        if i == n - 1:
            break
        i += 1  # the valley after it
        if not found and mag > sel + x[i]:
            found, left = True, x[i]
            peaks.append(at)
        elif x[i] < left:
            left = x[i]
    if x[-1] > mag and x[-1] > left + sel:
        peaks.append(n - 1)
    elif not found and mag > low:
        peaks.append(at)
    return ind[peaks], extrema * x[peaks]


# detector settings: STReEF01_preprocessCCEP.m; the factors are in the Methods too
DETECTOR = {"ecog": dict(factor=2.6, floor=50, sel=20), "seeg": dict(factor=3.5, floor=16, sel=0)}


def detect(avg, modality, skip, methods=False):
    """The N1 detector of the code (detect_n1peak_ECoG_ccep.m, detect_n1peak_sEEG_ccep.m) on one
    averaged response. `skip` marks the channels it leaves out: the stimulated pair, bad ones, and
    in sEEG screw, csf and white matter contacts. Returns the 1-based sample and the amplitude of
    the peak in each channel, NaN where there is none."""
    q, tt = DETECTOR[modality], _time()
    base = _baseline(methods)
    zero = int(np.flatnonzero(tt > 0)[0])
    lo, hi = np.flatnonzero(tt > 19 / FS)[0], np.flatnonzero(tt > 0.1)[0]
    sample, amplitude = np.full(len(avg), np.nan), np.full(len(avg), np.nan)
    for c in np.flatnonzero(~np.asarray(skip)):
        y = avg[c]
        sd = max(y[base].std(ddof=1), q["floor"])
        found = [peakfinder(y[zero:], q["sel"], e) for e in ([-1] if modality == "ecog" else [-1, 1])]
        at = np.concatenate([f[0] for f in found])
        v = np.concatenate([f[1] for f in found])
        ok = (at > 0) & (at + zero >= lo) & (at + zero <= hi)
        at, v = at[ok] + zero, v[ok]
        if not len(at) or (modality == "ecog" and (v > 0).all()):
            continue
        k = np.lexsort((at, -np.abs(v)))[0]
        if q["factor"] * sd <= abs(v[k]) <= 3000:
            sample[c], amplitude[c] = at[k] + 1, v[k]
    return sample, amplitude


def kept_pulses(snap, pat):
    """One row per stimulated pair of a patient: its pulses in events.tsv, those the code averages
    (the first ones, up to the median per pair of the run; pairs with fewer than 5 are left out,
    preprocess_ECoG.m), and the currents (mA) of all and of the averaged ones."""
    rows = []
    for r in pat["runs"]:
        e = snap.tsv(f"{sub(pat['p'])}/ses-1/ieeg/{sub(pat['p'])}_ses-1_task-SPESclin_run-{r['run']}_events.tsv")
        e = e[e.trial_type == "electrical_stimulation"].assign(
            mA=lambda d: d.electrical_stimulation_current.astype(float) * 1000)
        pair = e.electrical_stimulation_site.map(lambda s: tuple(sorted(s.split("-"), key=r["ch"].index)))
        count = pair.value_counts()
        most = int(count[count >= 5].median())
        for k, n in count.items():
            g = e[pair == k]
            first = "-".join(k)
            g = pd.concat([g[g.electrical_stimulation_site == first], g[g.electrical_stimulation_site != first]])
            used = g[:most] if n >= 5 else g[:0]
            rows.append(dict(patient=pat["p"], run=r["run"], pair=first, pulses=n, averaged=len(used),
                             mA=sorted(set(g.mA)), averaged_mA=used.mA.value_counts().sort_index().to_dict()))
    return pd.DataFrame(rows)


def redetect(snap, pat):
    """The detector run on every stimulated pair of a patient, from the raw recordings. Returns
    one dict per run with the samples and amplitudes (channels x pairs) under the code's baseline
    and reference (`code`) and under the text of the Methods (`methods`)."""
    p = pat["p"]
    _, keep = included(snap, p)
    out = []
    for r in pat["runs"]:
        # in sEEG the code skips what the inclusion rule excludes, but with this run's bad channels;
        # in ECoG only the bad ones
        c = snap.tsv(f"{sub(p)}/ses-1/ieeg/{sub(p)}_ses-1_task-SPESclin_run-{r['run']}_channels.tsv")
        bad = (c[c.type.isin(["ECOG", "SEEG"])].status == "bad").values
        t = contacts(snap, p)
        if "graymatter" in t:
            yes = lambda k: (t[k].str.lower() == "yes").values
            bad = bad | yes("screw") | yes("csf") | (yes("whitematter") & (t.graymatter.str.lower() == "no").values)

        def one(k):
            pair = [r["ch"][i] for i in r["stimsets"][k]]
            both, n = evoked(snap, p, r["run"], pair, methods="both")
            skip = bad.copy()
            skip[r["stimsets"][k]] = True
            return [detect(a, pat["modality"], skip, m) for a, m in zip(both, (False, True))] + [n]

        with ThreadPoolExecutor(4) as ex:
            res = list(ex.map(one, range(len(r["stimsets"]))))
        out.append(dict(
            run=r["run"], pulses=np.array([q[2] for q in res]),
            code=tuple(np.stack([q[0][i] for q in res], 1) for i in (0, 1)),
            methods=tuple(np.stack([q[1][i] for q in res], 1) for i in (0, 1)),
        ))
    return out
