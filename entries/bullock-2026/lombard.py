"""Loading and measures for the figshare deposit of Bullock, Vissani, Bush et al. (2026), item 32209947, version 1.

The deposit holds six parquet files of three participants, DM1015, DM1033 and DM1037: one table of LFP broadband
gamma power per participant and one table of unit firing rates per participant and run, all at 100 Hz. Each table is
a stack of windows of 882 (LFP) or 900 (firing rate) samples around each stimulus onset, so neighbouring windows
overlap and one sample can be in the table twice. A trial is one such window here.

Where each parameter comes from. "Methods", "Results" and "legend" are the paper's (doi:10.1038/s41467-026-77937-8).
"A04v5" is A04v5_analyze_all_trials_bandpower_table.R and "A06" is A06_dpca.m, in the folder
20230524-subctx-lfp-group-PLB of github.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN at commit
5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320. "Criterion" is the claim's criterion in claims/bullock-2026.yaml.
"""
import hashlib
import io
import json
import re
import time
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import pandas as pd
import pyarrow.parquet as pq
from scipy import stats

ARTICLE, VERSION = 32209947, 1          # figshare:32209947/1, doi:10.6084/m9.figshare.32209947.v1
API = f"https://api.figshare.com/v2/articles/{ARTICLE}/versions/{VERSION}"
FILES = "https://ndownloader.figshare.com/files/"

# The DBS target of each participant is not in the deposit. It is read from the paper's code repository.
CODE_COMMIT = "5172e0b5b8eff14d8dfb3c2a7d528e1679ef6320"
CODE = f"https://raw.githubusercontent.com/Brain-Modulation-Lab/Paper_Lombard-ambient-noise-GP-STN/{CODE_COMMIT}/"
SUBJECT_TABLE = CODE + "20230524-subctx-lfp-group-PLB/A01_00_subject-metadata.tsv"

WARP = np.array([-1.0, 0.0, 2.0, 3.0, 5.3])   # Results; Fig. 1F; A04v5: baseline start, stimulus on/off, speech on/off
MIN_TRIALS = 10                               # Methods, Data selection: trials in each of NOISE and QUIET


def rng_for(claim, extra=0):
    """The claim's generator (docs/protocol.md): crc32 of "<paper>/<claim>", plus an offset for further seeds."""
    return np.random.default_rng(zlib.crc32(f"bullock-2026/{claim}".encode()) + extra)


def load_files():
    """Every file of the pinned version, read into memory, with its MD5 checked against the archive's."""
    with fsspec.open(API) as f:
        meta = json.load(f)

    def get(f):
        with fsspec.open(FILES + str(f["id"]), block_size=2 ** 20) as h:
            raw = h.read()
        fields = list(pq.read_schema(io.BytesIO(raw)))
        info = {"md5_ok": hashlib.md5(raw).hexdigest() == f["computed_md5"], "columns_": len(fields),
                "described": sum(b"description" in (x.metadata or {}) for x in fields)}
        return f["name"], pd.read_parquet(io.BytesIO(raw)), info

    with ThreadPoolExecutor(6) as pool:
        got = list(pool.map(get, meta["files"]))
    listing = pd.DataFrame([{"file": f["name"], "id": f["id"], "bytes": f["size"], "md5": f["computed_md5"],
                             "rows": len(d), **info} for f, (_, d, info) in zip(meta["files"], got)])
    return {n: d for n, d, _ in got}, listing


def description():
    """The item's description on the archive, without its markup."""
    with fsspec.open(API) as f:
        return re.sub("<[^>]+>", " ", json.load(f)["description"]).strip()


def load_targets():
    """subject_id, target and the paper's own counts (nc_LFP and so on), from the paper's repository."""
    for wait in (2, 4, 8, 16, 30, 60, 60, None):           # the host at times answers 503, so the request is repeated
        try:
            with urllib.request.urlopen(SUBJECT_TABLE, timeout=30) as h:
                return pd.read_csv(io.BytesIO(h.read()), sep="\t").set_index("subject_id")
        except OSError:
            if wait is None:
                raise
            time.sleep(wait)


def runs_of(mask):
    edge = np.flatnonzero(np.diff(np.r_[0, np.asarray(mask).astype(int), 0]))
    return list(zip(edge[::2], edge[1::2]))


def windows(d):
    """One row per trial window: its events, in seconds from the annotated stimulus onset, and its rows in the table."""
    n = 900 if len(d) % 882 else 882
    out = []
    t_all, lab = d.time_t0.to_numpy(), d.trial_id.to_numpy()
    itg, aud, sen = (d[c].to_numpy() == 1 for c in ("beh_itg", "beh_audio", "beh_sentence"))
    noise, gtc, run = d.beh_noise_type.to_numpy(), d.time_GTC.to_numpy(), d.run_id.to_numpy()
    for k in range(len(d) // n):
        s = slice(k * n, (k + 1) * n)
        t = t_all[s]
        a = next(((i, j) for i, j in runs_of(aud[s]) if t[i] > -0.2 and t[i] < 0.2), None)
        if a is None:
            continue
        on, off = t[a[0]], t[a[1] - 1] + 0.01
        sp = [(i, j) for i, j in runs_of(sen[s]) if t[i] > off - 0.5]     # speech after this trial's stimulus
        b = [(i, j) for i, j in runs_of(itg[s]) if t[i] < on]             # the gap before this trial's stimulus
        mid = np.argmin(np.abs(t - (on + 0.5)))
        out.append(dict(run=int(run[s][0]), trial=int((run[: k * n: n] == run[k * n]).sum()) + 1, label=int(lab[s][mid]),
                        noise=int(noise[s][mid]), start=k * n, n=n, on=on, off=off - on,
                        bsln=(t[b[-1][0]] - on) if b else np.nan,
                        sp_on=(t[sp[0][0]] - on) if sp else np.nan, sp_off=(t[sp[0][1] - 1] + 0.01 - on) if sp else np.nan,
                        clipped=bool(sp) and sp[0][1] == n, gtc=float(gtc[s][0] - t[0] + on)))
    return pd.DataFrame(out)


def is_site(c):
    """Monopolar macroelectrode contacts and units. The deposit's bipolar and common-average versions of the same
    contacts are left out: the paper's channel counts (nc_LFP in its subject table) are those of the monopolar ones."""
    return (c.startswith("macro_") and "-" not in c and not c.endswith("_CA")) or "_micro_" in c


class Site:
    """One LFP site or unit in one run: Y is trials by samples (log10 power, or spikes/s), t the time from stimulus onset."""

    def __init__(self, subject, target, channel, w, y, kind):
        self.subject, self.region, self.channel, self.kind = subject, {"GPi": "GP", "STN": "STN"}[target], channel, kind
        self.run = int(w.run.iloc[0])
        self.id = f"{subject}_{self.run}_{channel.replace(subject + '_', '')}"
        n = w.n.iloc[0]
        Y = np.stack([y[s:s + n] for s in w.start])
        keep = np.isfinite(Y).mean(1) > 0.5                # artifact trials are already empty in the deposit
        self.dropped = int((~keep).sum())
        w = w[keep].reset_index(drop=True)
        self.w, self.Y = w, Y[keep]
        self.usable = bool(keep.sum()) and all((w.noise == c).sum() >= MIN_TRIALS for c in (0, 1))
        self.t = np.arange(n) * 0.01                       # filled by set_time

    def set_time(self, t0):
        self.t = t0 - self.w.on.to_numpy()[:, None]        # trials by samples, seconds from annotated stimulus onset
        self.gtc = self.w.gtc.to_numpy()[:, None] + self.t
        w = self.w
        self.good = np.isfinite(w.sp_on.to_numpy()) & np.isfinite(w.sp_off.to_numpy())
        # epoch of each sample: 0 baseline, 1 stimulus, 2 PREP, 3 speech, -1 none (Methods; A04v5)
        on, off = w.sp_on.to_numpy()[:, None], w.sp_off.to_numpy()[:, None]
        so = w.off.to_numpy()[:, None]
        t = self.t + 1e-6
        self.epoch = np.select([(t >= -1.0) & (t < 0), (t >= 0) & (t < so), (t >= so) & (t < on), (t >= on) & (t < off)],
                               [0, 1, 2, 3], -1)
        self.ts = self.t - on                              # seconds from speech onset
        self.warp = np.full(self.Y.shape, np.nan)
        for i in np.flatnonzero(self.good):
            ev = np.array([-1.0, 0.0, w.off[i], w.sp_on[i], w.sp_off[i]])
            inside = self.epoch[i] >= 0
            self.warp[i, inside] = np.interp(self.t[i, inside], ev, WARP)
        return self

    def subset(self, keep):
        """The same site with only the trials in keep."""
        import copy
        s = copy.copy(self)
        s.w = self.w[keep].reset_index(drop=True)
        for a in ("Y", "t", "gtc", "epoch", "ts", "warp"):
            setattr(s, a, getattr(self, a)[keep])
        s.good = self.good[keep]
        s.usable = all((s.w.noise == c).sum() >= MIN_TRIALS for c in (0, 1))
        return s

    def code_selection(self):
        """A04v5's further trial exclusions, not in the Methods: the first trial of a run, and trials whose mean lies
        more than 1.5 IQR outside the quartiles."""
        m = np.nanmean(np.where(self.epoch >= 0, self.Y, np.nan), 1)
        first = self.w.trial.to_numpy() == 1
        q1, q3 = np.quantile(m[~first], [0.25, 0.75])
        return self.subset(~first & (m >= q1 - 1.5 * (q3 - q1)) & (m <= q3 + 1.5 * (q3 - q1)))

    def drift_free(self, how):
        """Activity without slow drift, on every sample of the four epochs. "methods": residuals of A ~ 1 + time + time^2
        (Methods, Permutation tests, last paragraph). "code": time, time^2 and NOISE_TYPE fitted together, the time part
        subtracted, then the mean of the QUIET baseline (A04v5, fit_lm_time)."""
        use = (self.epoch >= 0) & np.isfinite(self.Y)
        noise = np.broadcast_to(self.w.noise.to_numpy()[:, None], self.Y.shape)
        x = (self.gtc - self.gtc[use].mean()) / self.gtc[use].std()
        X = np.column_stack([np.ones(use.sum()), x[use], x[use] ** 2, noise[use]])[:, : 3 if how == "methods" else 4]
        b = np.linalg.lstsq(X, self.Y[use], rcond=None)[0]
        R = np.where(use, self.Y - (b[0] + b[1] * x + b[2] * x ** 2), np.nan)
        if how == "code":
            R = R - np.nanmean(R[use & (self.epoch == 0) & (noise == 0)])
        return R


def load_sites(files, targets):
    """Every monopolar LFP site and unit, by run. Sites below the 10-trial rule are returned with usable = False."""
    sites = []
    for name, d in files.items():
        subject = d.subject_id.iloc[0]
        w = windows(d)
        for c in [c for c in d.columns if is_site(c)]:
            y = d[c].to_numpy(dtype=float)
            kind = "unit" if "_micro_" in c else "LFP"
            if kind == "LFP":
                y = np.log10(y)                            # Methods: BGA values were log-transformed; log10 in A04v5
            for r, wr in w.groupby("run"):
                s = Site(subject, targets.target[subject], c, wr.reset_index(drop=True), y, kind)
                sites.append(s.set_time(d.time_t0.to_numpy()[: s.w.n.iloc[0]] if len(s.w) else np.zeros(1)))
    return sites


# ---- channel model (Methods, Permutation tests) ------------------------------------------------------------------

def trial_means(s, code=False):
    """Trial-window means: BSLN and SPEECH per trial. Fig. 3E,F legend: BSLN -0.5 to 0 s from stimulus onset, SPEECH 0
    to 0.5 s from speech onset. code: A04v5's windows, the whole baseline, the first 1 s of speech, and the first 1 s
    of the stimulus as a third epoch."""
    if code:
        masks = [s.epoch == 0, (s.epoch == 3) & (s.ts < 1), (s.epoch == 1) & (s.t < 1)]
    else:
        masks = [(s.epoch == 0) & (s.t >= -0.5), (s.epoch == 3) & (s.ts < 0.5)]
    rows = []
    for e, m in enumerate(masks):
        with np.errstate(invalid="ignore"):
            cnt = (m & np.isfinite(s.Y)).sum(1)
            val = np.where(m, s.Y, 0.0)
            val = np.nansum(val, 1) / np.where(cnt, cnt, np.nan)
            g = np.where(m, s.gtc, 0.0).sum(1) / np.where(m.sum(1), m.sum(1), np.nan)
        rows.append(pd.DataFrame({"y": val, "time": g, "noise": s.w.noise, "epoch": e, "trial": s.w.trial}))
    return pd.concat(rows).dropna().reset_index(drop=True)


def _design(d):
    x = ((d.time - d.time.mean()) / d.time.std()).to_numpy()
    E = [(d.epoch == e).to_numpy(float) for e in range(1, int(d.epoch.max()) + 1)]
    n = d.noise.to_numpy(float)
    base = [np.ones(len(d)), x, x ** 2]
    return base, [n], E, [n * e for e in E]


def _rss(X, Y):
    Q, _ = np.linalg.qr(X)
    return (Y ** 2).sum(0) - ((Q.T @ Y) ** 2).sum(0)


def channel_model(s, rng, n_perm=1000, code=False, merge=False):
    """A ~ 1 + time + time^2 + NOISE + EPOCH + NOISE:EPOCH, and its residual permutation test. For each factor: the
    coefficient against the 2.5 to 97.5 percentile of its null (reading a), and the sequential ANOVA F against the 95th
    percentile of its null (reading b). The null permutes the residuals of the model without the factor and its
    interaction (A04v5, remove_predictor), within noise blocks and then across blocks (Methods); code: all residuals
    at random. A block is 10 consecutive trials (Methods, Speech task: "Each block consisted of 10 trials"; so too A04v5's
    blockwise shuffles). merge: neighbouring blocks of one condition are taken as one, a variant. Coefficients use treatment coding with QUIET and BSLN as reference, as A04v5 does."""
    d = trial_means(s, code)
    base, N, E, I = _design(d)
    full = np.column_stack(base + N + E + I)
    y = d.y.to_numpy()
    steps = [np.column_stack(base), np.column_stack(base + N), np.column_stack(base + N + E), full]
    pinv, dof = np.linalg.pinv(full), len(d) - full.shape[1]

    def stat(Y):
        b = pinv @ Y
        r = [_rss(X, Y) for X in steps]
        s2 = r[3] / dof
        return {"NOISE": (b[3], (r[0] - r[1]) / s2), "SPEECH": (b[4], (r[1] - r[2]) / len(E) / s2)}

    obs = stat(y[:, None])
    blk = (d.trial.to_numpy() - 1) // 10
    if merge:
        tr = d[["trial", "noise"]].drop_duplicates().sort_values("trial")
        blk = d.trial.map(dict(zip(tr.trial, (tr.noise.diff().fillna(0) != 0).cumsum()))).to_numpy()
    order = np.lexsort((d.epoch.to_numpy(), d.trial.to_numpy()))
    by_block = [order[blk[order] == b] for b in np.unique(blk)]
    home = np.concatenate(by_block)
    out = {"site": s.id, "subject": s.subject, "region": s.region, "n_quiet": int((s.w.noise == 0).sum()),
           "n_noise": int((s.w.noise == 1).sum())}
    for name, reduced in (("NOISE", np.column_stack(base + E)), ("SPEECH", np.column_stack(base + N))):
        fit = reduced @ np.linalg.lstsq(reduced, y, rcond=None)[0]
        res = y - fit
        P = np.empty((len(y), n_perm))
        for k in range(n_perm):
            if code:
                P[:, k] = rng.permutation(res)
            else:
                P[home, k] = res[np.concatenate([rng.permutation(by_block[j]) for j in rng.permutation(len(by_block))])]
        null = stat(fit[:, None] + P)[name]
        lo, hi = np.quantile(null[0], [0.025, 0.975])
        c, F = obs[name][0][0], obs[name][1][0]
        out |= {f"{name}_coef": c, f"{name}_F": F, f"{name}_a": bool(c < lo or c > hi),
                f"{name}_b": bool(F > np.quantile(null[1], 0.95)), f"{name}_pF": (1 + (null[1] >= F).sum()) / (1 + n_perm)}
    return out


# ---- sliding-window test (Methods, Determining significant activation; A04v5, find_first_sig) ----------------------

CENTERS = np.round(np.arange(-2, 2.01, 0.1), 2)


def sliding(s, R, reading, lock="speech", ends=CENTERS, boot=None):
    """Unpaired t-test of a 250 ms window ending at each time against the 0.75 s before stimulus onset. reading "s1":
    one mean per trial and window (Methods). "s2": every sample of every trial (A04v5). A window counts when p < 0.01 in
    a run of more than 5 windows of one sign (A04v5). boot: a generator; the test is then the 95% interval of 500
    bootstrapped mean differences (Results, STN and GP are modulated, paragraph 6)."""
    t = s.ts if lock == "speech" else s.t
    base = (s.epoch == 0) & (s.t > -0.75)
    task = s.epoch > 0

    def pool(m):
        if reading == "s2":
            v = R[m]
            return v[np.isfinite(v)]
        c = (m & np.isfinite(R)).sum(1)
        return (np.where(m, np.nan_to_num(R), 0).sum(1) / np.where(c, c, np.nan))[c > 0]

    b = pool(base)
    beta, sig, tval = np.full(len(ends), np.nan), np.zeros(len(ends)), np.full(len(ends), np.nan)
    for i, e in enumerate(ends):
        v = pool(task & (t > e - 0.25 + 1e-9) & (t <= e + 1e-9))
        if len(v) < 3:
            continue
        beta[i] = v.mean() - b.mean()
        if boot is None:
            r = stats.ttest_ind(v, b)
            ok, tval[i] = r.pvalue < 0.01, r.statistic
        else:
            dd = (v[boot.integers(0, len(v), (500, len(v)))].mean(1) - b[boot.integers(0, len(b), (500, len(b)))].mean(1))
            lo, hi = np.quantile(dd, [0.025, 0.975])
            ok = lo > 0 or hi < 0
        sig[i] = np.sign(beta[i]) * ok
    if boot is None:
        for v in (-1, 1):
            for i, j in runs_of(sig == v):
                if j - i <= 5:
                    sig[i:j] = 0
    if not (sig != 0).any():
        return dict(type="ns", peak=np.nan, amp=np.nan, beta=beta, sig=sig, t=tval)
    k = np.nanargmax(np.where(sig != 0, np.abs(beta), np.nan))
    return dict(type="INC" if beta[k] > 0 else "DEC", peak=ends[k], amp=beta[k], beta=beta, sig=sig, t=tval)


def surrogate(s, R, x, rng):
    """A site with its own noise and no response: the mean time course along x (50 ms bins) is taken out and each trial's
    remainder is multiplied by +1 or -1 at random. What is left keeps each trial's autocorrelation and changes of
    variance, and its expected mean is 0 at every time. This check of the tests is the attempt's own, not the paper's."""
    edges = np.arange(-4, 9.001, 0.05)
    c = np.nanmean(binned(x, R, edges), 0)
    k = np.clip(np.digitize(np.nan_to_num(x, nan=-9), edges) - 1, 0, len(c) - 1)
    return (R - np.nan_to_num(c)[k]) * rng.choice([-1, 1], len(R))[:, None]


def autocorrelation(R, lags):
    """Correlation of samples lag steps of 10 ms apart within a trial, each trial's mean removed, pooled over trials."""
    Z = R - np.nanmean(R, 1, keepdims=True)
    return [np.nanmean(Z[:, k:] * Z[:, :-k]) / np.nanmean(Z ** 2) for k in lags]


# ---- time courses ---------------------------------------------------------------------------------------------------

def binned(x, R, edges):
    """Trials by bins: mean of R in bins of x, one trial per row."""
    out = np.full((len(R), len(edges) - 1), np.nan)
    for i in range(len(R)):
        ok = np.isfinite(R[i]) & np.isfinite(x[i])
        k = np.digitize(x[i][ok], edges) - 1
        v = R[i][ok]
        inside = (k >= 0) & (k < len(edges) - 1)
        c = np.bincount(k[inside], minlength=len(edges) - 1)
        out[i] = np.bincount(k[inside], v[inside], len(edges) - 1) / np.where(c, c, np.nan)
    return out


def window_mean(R, m):
    c = (m & np.isfinite(R)).sum(1)
    return np.where(m, np.nan_to_num(R), 0).sum(1) / np.where(c, c, np.nan)


# ---- demixed PCA, after the MATLAB toolbox github.com/machenslab/dPCA (commit 1def5b1), which A06 calls ------------
# Arrays are sites x condition x time (Xavg) and sites x condition x time x trial (X); K holds trials per site and
# condition. Two marginalizations: 0 condition with its interaction with time, 1 time (A06, combinedParams {1,[1 2]},{2}).

def tensor(sites, how, n_bins=100, max_trials=40, min_trials=5):
    """Warped, drift-corrected activity in 100 bins from -1 to 5.3 s, at most 40 trials per condition (A04v5, Convert
    data to tensor format), empty bins filled from the previous and then the next one, sites with 5 trials per condition
    (A06). NOISE is condition 1."""
    edges = np.linspace(-1, 5.3, n_bins + 1)
    X, K, ids = [], [], []
    for s in sites:
        B = binned(s.warp, s.drift_free(how), edges)
        B = pd.DataFrame(B).ffill(axis=1).bfill(axis=1).to_numpy()
        ok = np.isfinite(B).all(1)
        cond = [np.flatnonzero(ok & (s.w.noise.to_numpy() == c))[:max_trials] for c in (0, 1)]
        if min(map(len, cond)) < min_trials:
            continue
        x = np.full((2, n_bins, max_trials), np.nan)
        for c in (0, 1):
            x[c, :, : len(cond[c])] = B[cond[c]].T
        X.append(x), K.append([len(c) for c in cond]), ids.append(s.id)
    X, K = np.array(X), np.array(K)
    return X, K, ids


def _marg(Xc):
    time = Xc.mean(1, keepdims=True)
    return [(Xc - time).reshape(len(Xc), -1), np.broadcast_to(time, Xc.shape).reshape(len(Xc), -1)]


def noise_cov(Xavg, X, K):
    """dpca_getNoiseCovariance, not simultaneous, pooled: a diagonal matrix."""
    ss = np.nansum(X ** 2, 3) - Xavg ** 2 * K[:, :, None]
    return np.diag(ss.sum((1, 2)) / K.mean(1))


def dpca(Xavg, n_comp, lam, C, order=True):
    """dpca.m. n_comp components for each marginalization (a pair) or n_comp each and the best n_comp kept (a number)."""
    flat = Xavg.reshape(len(Xavg), -1)
    flat = flat - flat.mean(1, keepdims=True)
    total = (flat ** 2).sum()
    margs = _marg(flat.reshape(Xavg.shape))
    A = np.linalg.inv(flat @ flat.T + C + (total * lam) ** 2 * np.eye(len(flat)))
    each = (n_comp, n_comp) if np.isscalar(n_comp) else n_comp
    W, V, which = [], [], []
    for m, nc in enumerate(each):
        nc = min(nc, len(flat))
        if nc == 0:
            continue
        D = margs[m] @ flat.T @ A
        M = D @ flat
        val, U = np.linalg.eigh(M @ M.T)
        U = U[:, ::-1][:, :nc]
        W.append((U.T @ D).T), V.append(U), which.extend([m] * nc)
    W, V, which = np.hstack(W), np.hstack(V), np.array(which)
    flip = np.where(np.sign(V).sum(0) < 0, -1, 1)
    W, V = W * flip, V * flip
    if order:
        ev = np.array([1 - ((flat - np.outer(V[:, i], W[:, i] @ flat)) ** 2).sum() / total for i in range(W.shape[1])])
        o = np.argsort(-ev)[: n_comp if np.isscalar(n_comp) else sum(each)]
        return W[:, o], V[:, o], which[o], 100 * ev[o]
    return W, V, which, None


def _held_out(X, Xavg, K, rng):
    """One held-out trial per site and condition, and the training average without it (dpca_getTestTrials)."""
    pick = (rng.random(K.shape) * K).astype(int)
    test = np.take_along_axis(X, pick[:, :, None, None], 3)[..., 0]
    train = (Xavg * K[:, :, None] - test) / (K - 1)[:, :, None]
    ss = np.nansum(X ** 2, 3) - test ** 2 - train ** 2 * (K - 1)[:, :, None]
    return test, train, np.diag(ss.sum((1, 2)) / (K - 1).mean(1))


def optimize_lambda(X, K, rng, lambdas, n_rep=100, n_comp=25):
    """dpca_optimizeLambda, method "training", 25 components for each marginalization by default."""
    Xavg = np.nanmean(X, 3)
    err = np.zeros((len(lambdas), n_rep))
    for r in range(n_rep):
        test, train, C = _held_out(X, Xavg, K, rng)
        tc = test.reshape(len(X), -1)
        tc = tc - tc.mean(1, keepdims=True)
        tr = train.reshape(len(X), -1)
        margs = _marg((tr - tr.mean(1, keepdims=True)).reshape(train.shape))
        norm = sum((m ** 2).sum() for m in margs)
        for i, lam in enumerate(lambdas):
            W, V, which, _ = dpca(train, (n_comp, n_comp), lam, C, order=False)
            err[i, r] = sum(((margs[m] - V[:, which == m] @ (W[:, which == m].T @ tc)) ** 2).sum() for m in (0, 1)) / norm
    return lambdas[np.argmin(err.mean(1))], err.mean(1)


def decode(X, K, lam, rng, n_rep=101):
    """dpca_classificationAccuracy for the first NOISE component: share of held-out pseudo-trials whose projection is
    nearer to their own condition's training mean, at each time bin."""
    Xavg = np.nanmean(X, 3)
    hit = np.zeros(X.shape[2])
    for _ in range(n_rep):
        test, train, C = _held_out(X, Xavg, K, rng)
        W, _, _, _ = dpca(train, (1, 0), lam, C, order=False)
        mu = train.reshape(len(X), -1).mean(1)[:, None, None]
        a, b = np.tensordot(W[:, 0], train - mu, (0, 0)), np.tensordot(W[:, 0], test - mu, (0, 0))
        hit += (np.abs(b[0] - a[0]) <= np.abs(b[0] - a[1])).astype(float) + (np.abs(b[1] - a[1]) < np.abs(b[1] - a[0]))
    return hit / (2 * n_rep)


def shuffle_trials(X, K, rng):
    """dpca_classificationShuffled: whole trials shuffled between conditions within each site, trial counts kept."""
    S = np.full(X.shape, np.nan)
    for i in range(len(X)):
        allx = np.concatenate([X[i, 0, :, : K[i, 0]], X[i, 1, :, : K[i, 1]]], 1)
        allx = allx[:, rng.permutation(allx.shape[1])]
        S[i, 0, :, : K[i, 0]], S[i, 1, :, : K[i, 1]] = allx[:, : K[i, 0]], allx[:, K[i, 0]:]
    return S


# ---- small tests ----------------------------------------------------------------------------------------------------

def barnard(a, b, c, d):
    """One-sided (first p-value of R's barnard.test, the smaller tail) and two-sided Barnard test, pooled statistic, on
    [[a, b], [c, d]] with columns as the two groups."""
    T = np.array([[a, b], [c, d]])
    if (T.sum(0) == 0).any() or (T.sum(1) == 0).any():
        return np.nan, np.nan
    one = min(stats.barnard_exact(T, alternative=h, pooled=True).pvalue for h in ("less", "greater"))
    return one, stats.barnard_exact(T, pooled=True).pvalue
