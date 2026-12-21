"""Loading and measures for EBRAINS 6C7V-HKW, the laminar V1 recordings of Self et al. (2013).

The dataset is one MATLAB file, ``laminar_recording_monkey_V1.mat``, streamed from the EBRAINS
data proxy into memory (docs/archives/ebrains.md). It holds trial averages only: ``MUA`` and
``CSD`` (one row per penetration, block, condition and aligned depth, 763 samples from -300 to
700 ms), a look-up table ``LUT`` and the sample times ``px`` in seconds.

LUT columns, as read from the values (the data descriptor documents four columns, the file has
five; see the notebook's data check):

1. penetration, 2. monkey (1 = S, 2 = E), 3. block, read here as 1 = figure center, 2 = figure
edge (the descriptor does not list this column), 4. condition (1 figure, 2 and 3 the two
ground positions, 4 the catch or "uniform" texture), 5. depth relative to the layer 4c/5
reversal in steps of 0.1 mm (negative is deeper).

Where each parameter comes from:

- Compartments (deep -0.7 to -0.1 mm, 4c 0 to 0.2, 4ab 0.3 to 0.5, superficial 0.6 to 1.1):
  Experimental Procedures, as the claims file's opening comment gives them.
- MUA normalization (subtract the mean from -150 to 0 ms, divide by the maximum from 50 to 90
  ms of the catch-trial response of the same site and block): Experimental Procedures, as the
  claims file gives it. The deposited MUA is already close to normalized with an unstated rule;
  ``normalize=False`` keeps the deposited values, a variant.
- Ground response as the mean of the two ground conditions: claims file opening comment (the
  Figure 3 trial counts imply the two ground locations are pooled); an equal-weight mean is an
  assumption, since trial counts per condition are not in the dataset.
- CSD normalization per penetration and block by the maximum absolute CSD across depths from
  50 to 90 ms in the catch condition: Experimental Procedures.
- CSD sign: the deposited CSD is positive where the paper's alignment procedure places the
  layer 4c sink (Supplemental Experimental Procedures, "Aligning penetrations based on CSD
  analysis": "a clear reversal from current sources in the deep layers to a current sink in
  layer 4c"), so positive values are read as sinks. This is an assumption, stated in the record.
- Mixed model: one fixed factor, penetration as random intercept, REML (Supplemental
  Experimental Procedures, MUA Statistics). Denominator degrees of freedom by Satterthwaite's
  approximation, the default of SPSS MIXED which the paper used; an inference from the paper's
  fractional degrees of freedom, as the claims file says. Post hoc tests: pairwise comparisons
  of estimated marginal means, Bonferroni-corrected over all pairs, as SPSS does (MUA
  Statistics, "Bonferroni correction for multiple comparisons").
- Latency function: two Gaussians plus a cumulative Gaussian fit by nonlinear least squares,
  latency where the fitted curve reaches 33% of the maximum of the earliest Gaussian
  (Supplemental Experimental Procedures, Latency Analysis). The reading "33% of the curve's
  first maximum" is from the Figure 6A legend. Fit window 0 to 300 ms and the rule for an
  unmeasurable latency come from the claims file (fig2c criterion). Starting values and bounds
  are not given by the paper; the grid of starts below is a standard choice made here, and the
  best of them by squared error is kept. Narrower bounds (Gaussian widths of at least 10 ms, or
  Gaussian means of at least 40 ms) are variants, run because the verifier asked for them.
- CSD latency (Figure S4 legend): the time the population trace reaches 33% of its maximum in
  0 to 300 ms, without fitting. The legend does not say how a trace that hovers near the
  threshold is timed; ``trace_latency`` takes the first crossing from below and
  ``peak_latency`` the last crossing from below before the maximum, both readings.
- Cluster statistic for the CSD: t maps over 0 to 300 ms and 19 depths, threshold p < 0.05,
  clusters of one sign, cluster statistic the sum of absolute t, size threshold 10 samples
  (Supplemental Experimental Procedures, CSD cluster statistics). The paper's null resamples
  trials, which the dataset does not hold; ``cluster_test`` uses random sign flips of whole
  penetration maps (Maris and Oostenveld 2007, the paper's reference S17), a variant.
"""

import io
import zlib

import fsspec
import numpy as np
import pandas as pd
import scipy.io
from scipy import optimize, stats
from scipy.ndimage import label as nd_label
from scipy.special import erf

KG_ID = "73d0b7e2-7e7c-4082-b057-609f8b2ca333"
DOI = "10.25493/6C7V-HKW"
VERSION = "v1"
FILE = "laminar_recording_monkey_V1.mat"
URL = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/{FILE}"
PAPER_KEY = "self-2013"

COMPARTMENTS = ["deep", "4c", "4ab", "super"]
MONKEYS = {1: "S", 2: "E"}
BLOCKS = {1: "center", 2: "edge"}
DEPTHS = np.arange(-7, 12)  # aligned depth in steps of 0.1 mm


def compartment(depth):
    """Compartment of an aligned depth in 0.1 mm steps (Experimental Procedures)."""
    depth = np.asarray(depth)
    out = np.full(depth.shape, None, dtype=object)
    out[(depth >= -7) & (depth <= -1)] = "deep"
    out[(depth >= 0) & (depth <= 2)] = "4c"
    out[(depth >= 3) & (depth <= 5)] = "4ab"
    out[(depth >= 6) & (depth <= 11)] = "super"
    return out


def seed(claim, offset=0):
    """Seed of a claim's generator (docs/protocol.md, Write the entry)."""
    return zlib.crc32(f"{PAPER_KEY}/{claim}".encode()) + offset


def load():
    """Stream the MATLAB file into memory; return (lut DataFrame, MUA, CSD, t in ms)."""
    with fsspec.open(URL, "rb") as f:
        raw = f.read()
    m = scipy.io.loadmat(io.BytesIO(raw))
    lut = pd.DataFrame(m["LUT"].astype(int), columns=["pen", "monkey", "block", "cond", "depth"])
    t = m["px"].ravel() * 1000.0
    return lut, m["MUA"].astype(float), m["CSD"].astype(float), t, len(raw)


def site_table(lut, mua, t, normalize=True):
    """One row per included MUA site (penetration, block, depth) with its four traces.

    A site is included when its MUA rows are not all zero (excluded sites are stored as zeros;
    see the notebook). Returns a DataFrame and an array (n_sites, 4 conditions, n_time).
    """
    included = np.abs(mua).max(1) > 0
    lut = lut.assign(row=np.arange(len(lut)), inc=included)
    rows, traces = [], []
    base = (t >= -150) & (t < 0)
    peak = (t >= 50) & (t <= 90)
    for (pen, block, depth), g in lut.groupby(["pen", "block", "depth"]):
        if not g.inc.all():
            continue
        g = g.sort_values("cond")
        x = mua[g.row.values].copy()
        if normalize:
            x = x - x[:, base].mean(1, keepdims=True)
            x = x / x[3, peak].max()
        rows.append({"pen": pen, "monkey": MONKEYS[g.monkey.iloc[0]], "block": BLOCKS[block],
                     "depth": depth, "comp": compartment(depth).item()})
        traces.append(x)
    sites = pd.DataFrame(rows)
    return sites, np.array(traces)


def renormalize_with(traces_raw, ref_catch, t):
    """Normalize deposited traces (n, 4, T) by another block's catch trace (n, T)."""
    base = (t >= -150) & (t < 0)
    peak = (t >= 50) & (t <= 90)
    x = traces_raw - traces_raw[:, :, base].mean(2, keepdims=True)
    r = ref_catch - ref_catch[:, base].mean(1, keepdims=True)
    return x / r[:, peak].max(1)[:, None, None]


def window_mean(x, t, a, b):
    w = (t >= a) & (t <= b)
    return x[..., w].mean(-1)


def csd_maps(lut, csd, t, block, pens=None):
    """Normalized CSD per penetration: dict cond -> array (n_pen, 19 depths, T), NaN where absent.

    Normalized by the maximum absolute CSD across depths from 50 to 90 ms of the catch
    condition of the same block (Experimental Procedures).
    """
    b = {"center": 1, "edge": 2}[block]
    sub = lut[lut.block == b].assign(row=np.flatnonzero(lut.block.values == b))
    if pens is None:
        pens = sorted(sub.pen.unique())
    out = {c: np.full((len(pens), len(DEPTHS), len(t)), np.nan) for c in (1, 2, 3, 4)}
    w = (t >= 50) & (t <= 90)
    for i, p in enumerate(pens):
        g = sub[sub.pen == p]
        for _, r in g.iterrows():
            x = csd[r.row]
            if np.abs(x).max() > 0:
                out[r.cond][i, r.depth + 7] = x
        scale = np.nanmax(np.abs(out[4][i][:, w]))
        for c in out:
            out[c][i] /= scale
    return pens, out


# ---------------------------------------------------------------- mixed model


class MixedModel:
    """Linear mixed model with a random intercept per group, fit by REML.

    y = X b + u_group + e. Tests of linear contrasts use Satterthwaite's degrees of freedom
    (the SPSS MIXED default), computed from the REML information of the two variance
    parameters on the log scale.
    """

    def __init__(self, y, X, groups):
        ok = np.isfinite(y)
        self.y = np.asarray(y, float)[ok]
        self.X = np.asarray(X, float)[ok]
        g = np.asarray(groups)[ok]
        self.idx = [np.flatnonzero(g == k) for k in pd.unique(g)]
        self.n_groups = len(self.idx)
        self.n = len(self.y)
        res = None
        for s in ([0.0, 0.0], [-3.0, 0.0], [0.0, -3.0]):
            v = np.log(max(np.var(self.y), 1e-12))
            r = optimize.minimize(self._negll, np.array(s) + v, method="Nelder-Mead",
                                  options={"xatol": 1e-8, "fatol": 1e-10, "maxiter": 4000})
            if res is None or r.fun < res.fun:
                res = r
        self.theta = res.x
        self.s2u, self.s2e = np.exp(self.theta)
        self.cov_b, self.b = self._gls(self.theta)
        self.A = self._theta_cov()

    def _parts(self, theta):
        s2u, s2e = np.exp(theta)
        p = self.X.shape[1]
        XtViX = np.zeros((p, p))
        XtViy = np.zeros(p)
        ytViy = 0.0
        logdet = 0.0
        for ix in self.idx:
            Xg, yg = self.X[ix], self.y[ix]
            n = len(ix)
            c = s2u / (s2e + n * s2u)
            sx, sy = Xg.sum(0), yg.sum()
            XtViX += (Xg.T @ Xg - c * np.outer(sx, sx)) / s2e
            XtViy += (Xg.T @ yg - c * sx * sy) / s2e
            ytViy += (yg @ yg - c * sy * sy) / s2e
            logdet += (n - 1) * np.log(s2e) + np.log(s2e + n * s2u)
        return XtViX, XtViy, ytViy, logdet

    def _negll(self, theta):
        if np.any(np.abs(theta) > 60):
            return 1e12
        XtViX, XtViy, ytViy, logdet = self._parts(theta)
        try:
            b = np.linalg.solve(XtViX, XtViy)
        except np.linalg.LinAlgError:
            return 1e12
        sign, ld = np.linalg.slogdet(XtViX)
        return 0.5 * (logdet + ld + ytViy - XtViy @ b)

    def _gls(self, theta):
        XtViX, XtViy, _, _ = self._parts(theta)
        C = np.linalg.inv(XtViX)
        return C, C @ XtViy

    def _theta_cov(self):
        h = 1e-4
        th = self.theta
        H = np.zeros((2, 2))
        for i in range(2):
            for j in range(2):
                e_i, e_j = np.eye(2)[i] * h, np.eye(2)[j] * h
                H[i, j] = (self._negll(th + e_i + e_j) - self._negll(th + e_i - e_j)
                           - self._negll(th - e_i + e_j) + self._negll(th - e_i - e_j)) / (4 * h * h)
        try:
            return np.linalg.pinv(H)
        except np.linalg.LinAlgError:
            return np.zeros((2, 2))

    def _df(self, l):
        """Satterthwaite df for the variance of one contrast l."""
        h = 1e-5
        v = l @ self.cov_b @ l
        g = np.zeros(2)
        for i in range(2):
            e = np.eye(2)[i] * h
            g[i] = (l @ self._gls(self.theta + e)[0] @ l - l @ self._gls(self.theta - e)[0] @ l) / (2 * h)
        denom = g @ self.A @ g
        if denom <= 0:
            return float(self.n - self.X.shape[1])
        return float(2 * v * v / denom)

    def contrast(self, l):
        """Estimate, SE, t, df and two-sided p of one contrast."""
        l = np.asarray(l, float)
        est = l @ self.b
        se = np.sqrt(l @ self.cov_b @ l)
        df = self._df(l)
        tval = est / se
        return {"est": est, "se": se, "t": tval, "df": df, "p": 2 * stats.t.sf(abs(tval), df)}

    def ftest(self, L):
        """F test of L b = 0 with Satterthwaite denominator df (as lmerTest computes it)."""
        L = np.atleast_2d(np.asarray(L, float))
        q = L.shape[0]
        Lb = L @ self.b
        V = L @ self.cov_b @ L.T
        F = Lb @ np.linalg.solve(V, Lb) / q
        w, P = np.linalg.eigh(V)
        nus = np.array([self._df(P[:, m] @ L) for m in range(q)])
        if q == 1:
            ddf = nus[0]
        else:
            E = np.sum(nus / (nus - 2) * (nus > 2))
            ddf = 2 * E / (E - q) if E > q else np.nan
        return {"F": F, "df1": q, "df2": ddf, "p": stats.f.sf(F, q, ddf)}


def comp_model(df, value="value", comps=COMPARTMENTS, group="pen"):
    """Mixed model with compartment as the fixed effect (cell-means coding)."""
    d = df[df.comp.isin(comps) & np.isfinite(df[value])]
    X = np.column_stack([(d.comp == c).values for c in comps]).astype(float)
    m = MixedModel(d[value].values, X, d[group].values)
    m.levels = list(comps)
    m.data = d
    return m


def omnibus(m):
    k = len(m.levels)
    L = np.zeros((k - 1, k))
    for i in range(k - 1):
        L[i, i], L[i, k - 1] = 1, -1
    return m.ftest(L)


def mean_test(m):
    """Type III intercept: the mean of the estimated marginal means against zero."""
    k = len(m.levels)
    return m.ftest(np.full((1, k), 1.0 / k))


def posthoc(m):
    """All pairwise comparisons of estimated marginal means, Bonferroni over all pairs."""
    k = len(m.levels)
    npairs = k * (k - 1) // 2
    rows = []
    for i in range(k):
        for j in range(i + 1, k):
            l = np.zeros(k)
            l[i], l[j] = 1, -1
            c = m.contrast(l)
            rows.append({"a": m.levels[i], "b": m.levels[j], "diff": c["est"], "se": c["se"],
                         "df": c["df"], "p": c["p"], "p_bonf": min(1.0, c["p"] * npairs)})
    return pd.DataFrame(rows)


def pair(ph, a, b):
    """Row of a post hoc table for a minus b (sign flipped when stored as b minus a)."""
    r = ph[(ph.a == a) & (ph.b == b)]
    if len(r):
        return r.iloc[0].to_dict()
    r = ph[(ph.a == b) & (ph.b == a)].iloc[0].to_dict()
    r["diff"] = -r["diff"]
    r["a"], r["b"] = a, b
    return r


def emms(m):
    return pd.Series(m.b, index=m.levels)


# ---------------------------------------------------------------- latency


def latency_function(t, G1, m1, s1, G2, m2, s2, G3, m3, s3):
    """Two Gaussians and a cumulative Gaussian (Supplemental Experimental Procedures)."""
    g1 = G1 * np.exp(-0.5 * ((t - m1) / s1) ** 2) / (np.sqrt(2 * np.pi) * s1)
    g2 = G2 * np.exp(-0.5 * ((t - m2) / s2) ** 2) / (np.sqrt(2 * np.pi) * s2)
    c = 0.5 * G3 * (1 + erf((t - m3) / np.sqrt(2 * s3 ** 2)))
    return g1 + g2 + c


def fit_latency(t, y, window=(0, 300), starts=(45, 60, 75, 100), s_min=2, m_min=None,
                params=False):
    """Fit the latency function; return latencies under both readings and the fit quality.

    ``lat_gauss``: the first time from the window start at which the fitted curve reaches 33% of
    the peak of the earliest of the two Gaussians (Supplemental Latency Analysis); unmeasurable
    (NaN) when that Gaussian is not positive or the curve starts above the threshold.
    ``lat_firstmax``: 33% of the fitted curve's first local maximum (Figure 6A legend).

    ``s_min`` is the lower bound of the two Gaussians' widths (2 ms by default) and ``m_min`` the
    lower bound of their means (the window start by default). The paper gives neither; the
    variants ``s_min=10`` and ``m_min=40`` were run after the round-1 verification, which asked
    for them, to show how the FGM latencies depend on the bounds. ``params=True`` also returns
    the fitted parameters (for plots).
    """
    w = (t >= window[0]) & (t <= window[1])
    tt, yy = t[w], y[w]
    a, b = window
    amp = max(np.max(np.abs(yy)), 1e-6)
    A = amp * 200  # amplitude scale of a Gaussian with sigma near 30 ms and peak near amp
    ma = a if m_min is None else max(a, m_min)
    lo = [-A, ma, s_min, -A, ma, s_min, -3 * amp, a, 2]
    hi = [A, b, 100, A, b, 100, 3 * amp, b, 150]
    best = None
    for m1 in starts:
        for dm in (30, 80):
            for m3 in (m1, m1 + 60):
                for G3 in (0.5 * amp,):
                    p0 = [amp * 25, m1, 10, amp * 25, min(m1 + dm, b - 1), 30, G3,
                          min(m3, b - 1), 15]
                    p0 = np.clip(p0, np.array(lo) + 1e-9, np.array(hi) - 1e-9)
                    try:
                        r = optimize.least_squares(
                            lambda p: latency_function(tt, *p) - yy, p0, bounds=(lo, hi),
                            max_nfev=1000)
                    except Exception:
                        continue
                    if best is None or r.cost < best.cost:
                        best = r
    out = {"lat_gauss": np.nan, "lat_firstmax": np.nan, "r2_adj": np.nan, "ok": False}
    if best is None:
        return out
    p = best.x
    if params:
        out["params"] = p
    fit = latency_function(tt, *p)
    ss_res = np.sum((yy - fit) ** 2)
    ss_tot = np.sum((yy - yy.mean()) ** 2)
    n, k = len(yy), 9
    out["r2_adj"] = 1 - (ss_res / (n - k - 1)) / (ss_tot / (n - 1)) if ss_tot > 0 else np.nan
    out["ok"] = bool(best.success)
    fine = np.arange(a, b + 0.01, 0.1)
    curve = latency_function(fine, *p)
    # earliest Gaussian
    G, mu, sg = (p[0], p[1], p[2]) if p[1] <= p[4] else (p[3], p[4], p[5])
    if G > 0:
        thr = 0.33 * G / (np.sqrt(2 * np.pi) * sg)
        out["lat_gauss"] = _first_crossing(fine, curve, thr)
    # first local maximum of the curve
    d = np.diff(curve)
    peaks = np.flatnonzero((d[:-1] > 0) & (d[1:] <= 0)) + 1
    if len(peaks):
        pk = curve[peaks[0]]
    else:
        pk = curve[-1] if curve[-1] > curve[0] else np.nan
    if np.isfinite(pk) and pk > 0:
        out["lat_firstmax"] = _first_crossing(fine, curve, 0.33 * pk)
    return out


def _first_crossing(t, curve, thr):
    if curve[0] >= thr:
        return np.nan
    above = np.flatnonzero(curve >= thr)
    return float(t[above[0]]) if len(above) else np.nan


def trace_latency(t, y, window=(0, 300), frac=0.33):
    """Time a trace reaches frac of its maximum in the window, without fitting (Figure S4).

    The latency is the first sample at or above the threshold whose previous sample is below it,
    so a trace that starts above the threshold is timed at its first crossing from below; NaN
    when it never crosses from below. (Before the round-1 verification the first sample above
    the threshold was taken, which returned the window start for such traces.)
    """
    up = upward_crossings(t, y, window, frac)
    return up[0] if len(up) else np.nan


def peak_latency(t, y, window=(0, 300), frac=0.33):
    """Variant of ``trace_latency``: the last crossing from below before the trace's maximum.

    This times the rise into the maximum and ignores earlier crossings of a trace that hovers
    near the threshold. Figure S4 says only "the point at which the trace reached 33% of the
    maximum response", so the two rules are both readings of that passage.
    """
    w = (t >= window[0]) & (t <= window[1])
    tmax = t[w][np.nanargmax(y[w])]
    up = [x for x in upward_crossings(t, y, window, frac) if x <= tmax]
    return up[-1] if up else np.nan


def upward_crossings(t, y, window=(0, 300), frac=0.33):
    """All times a trace crosses frac of its window maximum from below."""
    w = (t >= window[0]) & (t <= window[1])
    tt, yy = t[w], y[w]
    mx = np.nanmax(yy)
    if not mx > 0:
        return []
    above = yy >= frac * mx
    return [float(tt[i]) for i in np.flatnonzero(above[1:] & ~above[:-1]) + 1]


# ---------------------------------------------------------------- CSD clusters


def tmap(diff):
    """One-sample t over penetrations (axis 0), ignoring NaN; returns t and p."""
    n = np.sum(np.isfinite(diff), 0)
    mu = np.nanmean(diff, 0)
    sd = np.nanstd(diff, 0, ddof=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        tv = mu / (sd / np.sqrt(n))
    p = 2 * stats.t.sf(np.abs(tv), np.maximum(n - 1, 1))
    tv[~np.isfinite(tv)] = 0
    p[~np.isfinite(p)] = 1
    return tv, p


def clusters(tv, p, alpha=0.05, min_size=10):
    """Clusters of adjacent same-sign t values with p < alpha (4-connectivity in depth x time)."""
    out = []
    for sign in (1, -1):
        mask = (p < alpha) & (np.sign(tv) == sign)
        lab, n = nd_label(mask)
        for k in range(1, n + 1):
            cells = lab == k
            size = int(cells.sum())
            out.append({"sign": sign, "size": size, "stat": float(np.abs(tv[cells]).sum()),
                        "mask": cells, "keep": size >= min_size})
    return out


def cluster_test(diff, n_perm, rng, alpha=0.05, min_size=10):
    """Cluster test over penetrations with random sign flips of whole maps (variant null)."""
    tv, p = tmap(diff)
    cl = clusters(tv, p, alpha, min_size)
    null = np.zeros(n_perm)
    n = diff.shape[0]
    for i in range(n_perm):
        s = rng.choice([-1.0, 1.0], size=n)[:, None, None]
        tq, pq = tmap(diff * s)
        c = [x["stat"] for x in clusters(tq, pq, alpha, min_size) if x["keep"]]
        null[i] = max(c) if c else 0.0
    thr = np.percentile(null, 95)
    for c in cl:
        c["p_perm"] = float((np.sum(null >= c["stat"]) + 1) / (n_perm + 1))
        c["significant"] = bool(c["keep"] and c["stat"] > thr)
    return tv, p, cl, thr


def _fit_job(args):
    t, y, window, kw = args
    return fit_latency(t, y, window, **kw)


def fit_many(t, jobs, workers=4, **kw):
    """Run fit_latency on (trace, window) jobs in parallel processes; results in job order."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_fit_job, [(t, y, w, kw) for y, w in jobs], chunksize=8))
