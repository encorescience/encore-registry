"""Loading and measures for Bellet et al. (2024) on EBRAINS CJ9N-6CZ (visual local-global paradigm).

Where each parameter comes from is said where it is used. "Methods" is the STAR Methods of the paper
(Cell Reports 43, 113952), "code" is github.com/mebellet/PFCSequenceModels at tag v1.2, M1 to M5,
O1 to O6 and V1 to V6 are the numbered items in the header of claims/bellet-2021.yaml.

Time is in seconds from the onset of the first item; the last item starts at 1.8 s. A bin is named
by its end, as in the code's figures (M1).
"""
import io
import pickle
import zlib

import fsspec
import numpy as np
import pandas as pd
from scipy.ndimage import convolve1d, label
from scipy.stats import rankdata
from sklearn.linear_model import LogisticRegression

DATASET = "ebrains:cj9n-6cz/v1"
KG_ID = "c1f8fad9-0ea8-4a15-aace-e1c11c418f10"  # EBRAINS CJ9N-6CZ, v1
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}/"
BLOCKS = {0: "aa", 1: "aB", 2: "bb", 3: "bA"}  # blockType codes (code, Figure 3.ipynb)
SOA = 0.6  # Methods, Sequence paradigm
LAST = 3 * SOA
NHAB = 50  # Methods, Sequence paradigm: 50 habituation trials open a block
FINE = 0.005  # width of the counts kept in memory; every bin used is a multiple of it
T0, T1 = -0.4, LAST + 1.6  # the rows hold spikes from -0.4 to 1.6 s around each item
NPERM = 100  # Methods, Random permutation test
# Windows that the code's bin indices come to (Figure 2.ipynb and Figure 3_supplement.ipynb): before the
# sequence, around the last onset, and for the ANOVA after the last onset. Used by variants only.
CODE_WINDOWS = ((-0.3, -0.025), (LAST - 0.05, LAST + 0.225), (LAST - 0.025, LAST + 0.975))


def seed_of(claim, extra=0):
    return zlib.crc32(f"bellet-2021/{claim}".encode()) + extra


SEED_STEPS = (0, 1000, 2000, 3000, 4000)  # the claim's own seed, then four more (protocol, step 3)


# ---------------------------------------------------------------- loading
class _Unpickler(pickle.Unpickler):
    """Reads only pandas and numpy objects, and keeps 1-D float arrays as bytes to save memory."""

    def find_class(self, module, name):
        if name == "_frombuffer":
            full = super().find_class(module, name)

            def frombuffer(buf, dtype, shape, order, *a):
                if len(shape) == 1 and dtype == np.float64:
                    return bytes(buf)
                return full(buf, dtype, shape, order, *a)

            return frombuffer
        if module.split(".")[0] in ("pandas", "numpy") or (module, name) == ("builtins", "slice"):
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"not allowed: {module}.{name}")


def read_table(name):
    with fsspec.open(BASE + name, "rb", block_size=2**24) as f:
        raw = f.read()
    return _Unpickler(io.BytesIO(raw)).load()


def flatten(column):
    """Spike times of a column of per-channel lists: counts per (row, channel) and all times."""
    n, parts = [], []
    for row in column:
        for x in row:
            x = x if isinstance(x, bytes) else np.asarray(x, float).ravel().tobytes()
            n.append(len(x) // 8)
            parts.append(x)
    return np.array(n, np.int64), np.frombuffer(b"".join(parts), np.float64).astype(np.float32)


def bin_trials(first, last, has, n, s, nch):
    """Counts in 5 ms bins, trials x channels x time from T0 to T1.

    first: row of item 0. last: number of the last item shown (0 to 3). has: rows of items 0 to 3,
    -1 where the table lacks the row. Each item fills the time from its onset to the next (the first
    also the time before it, the last up to 1.6 s after it), as in preprocessing.ipynb. Where an
    item's row is missing, the row before it, whose spikes reach 1.6 s, fills its time.
    """
    nb = int(round((T1 - T0) / FINE))
    out = np.zeros((len(first), nch, nb), np.uint8)
    off = np.r_[0, np.cumsum(n)]
    for tr in range(len(first)):
        i = 0
        while i <= last[tr]:
            j = i + 1
            while j <= last[tr] and has[tr, j] < 0:
                j += 1
            lo = T0 if i == 0 else 0.0
            hi = 1.6 if j > last[tr] else (j - i) * SOA
            r = has[tr, i]
            a, b = off[r * nch], off[(r + 1) * nch]
            t = s[a:b]
            ch = np.repeat(np.arange(nch), n[r * nch:(r + 1) * nch])
            k = np.floor(t.astype(float) / FINE + 1e-4)
            keep = (k >= round(lo / FINE)) & (k < round(hi / FINE))
            idx = k[keep].astype(int) + int(round((i * SOA - T0) / FINE))
            np.add.at(out[tr], (ch[keep], idx), 1)
            i = j
    return out


class Monkey:
    """All sessions of one monkey: trial table, spike counts, and the aborted trials."""

    def __init__(self, name, keep_ppc_summary=True):
        self.name = name
        d = read_table(f"{name}_stims_spikes_dataframe.pkl")
        self.columns = list(d.columns)
        meta = d.drop(columns=[c for c in d.columns if c.endswith(("MU", "SU"))])
        self.rows = meta
        self.nch = len(d.PFC_MU.iloc[0])
        date = meta.date.astype(str).to_numpy()
        if keep_ppc_summary:
            cnt = np.array([[len(x) // 8 if isinstance(x, bytes) else np.size(x) for x in r]
                            for r in d.PPC_MU])
            self.ppc_counts = pd.DataFrame(cnt).groupby(date).sum()
        n, s = flatten(d.PFC_MU)
        del d
        self.spike_range = (float(s.min()), float(s.max()), len(s))
        self.pfc_counts = pd.DataFrame(n.reshape(-1, self.nch)).groupby(date).sum()
        self.trials, self.aborted = trial_table(meta)
        for tab, attr in ((self.trials, "counts"), (self.aborted, "aborted_counts")):
            has = tab[["r0", "r1", "r2", "r3"]].to_numpy()
            setattr(self, attr, bin_trials(tab.r0.to_numpy(), tab.last_item.to_numpy(), has, n, s, self.nch))
        self.dates = sorted(set(date))


def trial_table(meta):
    """One row per trial. Definitions of local, block and global deviance as in Figure 3.ipynb."""
    m = meta.reset_index(drop=True)
    m["row"] = np.arange(len(m))
    piv = m.pivot(index=["date", "TrialID"], columns="ItemID", values="row")
    piv.columns = [f"r{int(c)}" for c in piv.columns]
    piv = piv.fillna(-1).astype(int).reset_index()
    rows = piv[["r0", "r1", "r2", "r3"]].to_numpy()
    piv["last_item"] = 3 - (rows[:, ::-1] >= 0).argmax(1)
    last_row = rows[np.arange(len(piv)), piv.last_item]
    for c in ("blockID", "blockType", "StimID", "StimOn", "RewardOn"):
        piv[c] = m[c].to_numpy()[last_row]
    piv["first_stim"] = m.StimID.to_numpy()[rows[:, 0]].astype(int)
    piv["date"] = piv.date.astype(str)
    piv = piv.sort_values(["date", "TrialID"]).reset_index(drop=True)
    piv["sess"] = pd.factorize(piv.date, sort=True)[0]
    piv["prev_completed"] = (piv.last_item.shift(1) == 3) & (piv.sess.shift(1) == piv.sess)
    done = piv[(piv.last_item == 3) & (piv.r0 >= 0)].copy().reset_index(drop=True)
    done["StimID"] = done.StimID.astype(int)
    done["local"] = (done.StimID != done.first_stim).astype(int)
    g = done.groupby(["sess", "blockID"])
    done["block"] = g.local.transform("first")  # 0 xx, 1 xY: the first habituation trial of the block
    done["order"] = g.cumcount()
    done["test"] = done.order >= NHAB
    done["glob"] = (done.local != done.block).astype(int)
    done["seq"] = [("aa", "bb")[f] if loc == 0 else ("aB", "bA")[f]
                   for f, loc in zip(done.first_stim, done.local)]
    done["frequent"] = done.blockType.map(BLOCKS)
    return done, piv[(piv.last_item < 3) & (piv.r0 >= 0)].copy().reset_index(drop=True)


# ---------------------------------------------------------------- rates
def rates_gauss(counts):
    """M1: 25 ms bins from -0.3 s, Gaussian of 50 ms SD, 4 SD cut at each edge. Returns rates in
    spikes/s and the bin ends (-0.075 to 3.2 s)."""
    a = int(round((-0.3 - T0) / FINE))
    c = counts[:, :, a:]
    nb = c.shape[2] // 5
    r = c[:, :, :nb * 5].reshape(c.shape[0], c.shape[1], nb, 5).sum(-1, dtype=np.float32) / 0.025
    x = np.arange(-8, 9)
    k = np.exp(-0.5 * (x / 2.0) ** 2)
    r = convolve1d(r, k / k.sum(), axis=2)[:, :, 8:-8]
    return r, np.round(-0.3 + 0.025 * (np.arange(nb)[8:-8] + 1), 4)


def rates_moving(counts):
    """Rates in a 50 ms window moved in steps of 10 ms (Methods, Data preprocessing, for Figure S5),
    from 0.1 s before to 1.4 s after the last onset. Named by the end of the window."""
    c = np.concatenate((np.zeros(counts.shape[:2] + (1,), np.uint16), np.cumsum(counts, 2, dtype=np.uint16)), 2)
    start = np.arange(round((LAST - 0.1 - T0) / FINE), round((LAST + 1.4 - T0) / FINE) - 9, 2)
    r = (c[:, :, start + 10] - c[:, :, start]).astype(np.float32) / 0.05
    return r, np.round(T0 + FINE * (start + 10), 4)


def mean_rate(counts, lo, hi):
    a, b = int(round((lo - T0) / FINE)), int(round((hi - T0) / FINE))
    return counts[:, :, a:b].sum(2, dtype=np.float32) / (hi - lo)


def zscore(r, sess, ref=None):
    """M2: each channel over all completed trials and bins of its session (of ref, when given)."""
    ref = r if ref is None else ref
    out = np.empty_like(r, dtype=np.float32)
    for k in np.unique(sess):
        i = sess == k
        mu = ref[i].mean((0, 2), dtype=np.float64)[None, :, None]
        sd = ref[i].std((0, 2), dtype=np.float64)[None, :, None] + 1e-5
        out[i] = (r[i] - mu) / sd
    return out


# ---------------------------------------------------------------- regression and projection
def sign(x):
    return np.where(np.asarray(x) > 0, 1.0, -1.0)


def folds_of(ntr, rng, k=10):
    """M4: ten shuffled folds; the last takes the remainder (code)."""
    p = rng.permutation(ntr)
    m = ntr // k
    return [p[m * i:] if i == k - 1 else p[m * i:m * (i + 1)] for i in range(k)]


def balance(cells, idx, rng):
    """Equal numbers of trials per cell among idx."""
    c = cells[idx]
    u, n = np.unique(c, return_counts=True)
    return np.concatenate([rng.permutation(idx[c == v])[:n.min()] for v in u])


def fit_axes(Y, X, cells, rng, k=10):
    """OLS of Y (trials x channels x bins) on X plus a constant, for each fold's balanced training
    trials (M3, M4). Returns coefficients (folds x variables x channels x bins) and the test folds."""
    n = len(Y)
    folds = folds_of(n, rng, k)
    Xc = np.column_stack((X, np.ones(n)))
    flat = Y.reshape(n, -1)
    coefs = []
    for te in folds:
        tr = balance(cells, np.setdiff1d(np.arange(n), te), rng)
        coefs.append((np.linalg.pinv(Xc[tr]) @ flat[tr])[:-1].reshape(X.shape[1], *Y.shape[1:]))
    return np.array(coefs, np.float32), folds


def unit(c, axis):
    return c / np.linalg.norm(c, axis=axis, keepdims=True)


def project_same_bin(Y, axes, folds):
    """Held-out projection of each bin on the unit axis of the same bin (Eq 4). axes: folds x
    channels x bins."""
    a = unit(axes, 1)
    out = np.empty((len(Y), Y.shape[2]), np.float32)
    for f, te in enumerate(folds):
        out[te] = np.einsum("tcb,cb->tb", Y[te], a[f])
    return out


def project_fixed(Y, axes, folds):
    """Held-out projection of every bin on one unit axis (Eq 3). axes: folds x channels."""
    a = unit(axes, 1)
    out = np.empty((len(Y), Y.shape[2]), np.float32)
    for f, te in enumerate(folds):
        out[te] = np.einsum("tcb,c->tb", Y[te], a[f])
    return out


# ---------------------------------------------------------------- decoding and tests
def auroc(y, x, rng=None, nperm=NPERM, perms=None):
    """AUROC of y (trials, or trials x bins) for each bin of x, and with nperm shuffles of the trials.
    perms gives the shuffles (orders of the trials) in place of drawing them."""
    x = np.asarray(x)
    r = rankdata(x, axis=0)
    y = np.asarray(y, float)
    y2 = y[:, None] if y.ndim == 1 else y
    n1 = y2.sum(0)
    n0 = len(y2) - n1
    norm = lambda s: (s - n1 * (n1 + 1) / 2) / (n1 * n0)
    auc = norm((r * y2).sum(0))
    if rng is None and perms is None:
        return auc
    if perms is None:
        perms = np.array([rng.permutation(len(y2)) for _ in range(nperm)])
    if y.ndim == 1:
        sur = norm(y[perms] @ r)
    else:
        sur = np.array([norm((r[p] * y2).sum(0)) for p in perms])
    return auc, sur


def clusters(t, thr):
    lab, k = label(np.abs(t) > thr)
    return [(lab == i + 1, np.abs(t)[lab == i + 1].sum()) for i in range(k)]


def cluster_test(true, sur, thr=3.0):
    """M5. true: bins. sur: surrogates x bins. Returns the p value of each bin's cluster (nan outside
    clusters) and t."""
    t = (true - sur.mean(0)) / sur.std(0)
    n = len(sur)
    big = np.zeros(n)
    tot, tot2 = sur.sum(0), (sur ** 2).sum(0)
    for i in range(n):
        m = (tot - sur[i]) / (n - 1)
        sd = np.sqrt(np.maximum((tot2 - sur[i] ** 2) / (n - 1) - m ** 2, 1e-12))
        big[i] = max([s for _, s in clusters((sur[i] - m) / sd, thr)], default=0.0)
    p = np.full(len(true), np.nan)
    for k, s in clusters(t, thr):
        p[k] = np.mean(big >= s)
    return p, t


class Curve:
    """A session-average AUROC with its cluster test."""

    def __init__(self, time, per_session, surrogates, thr=3.0, alpha=0.05):
        self.time = np.asarray(time)
        self.sessions = np.asarray(per_session)
        self.auc = self.sessions.mean(0)
        self.sur = np.asarray(surrogates).mean(0)
        self.p, self.t = cluster_test(self.auc, self.sur, thr)
        self.sig = np.nan_to_num(self.p, nan=1.0) < alpha
        self.above = self.sig & (self.auc > 0.5)

    def spans(self, lo=-9, hi=9, below=False):
        """Significant stretches above 0.5 (or below it) whose bins end in (lo, hi]."""
        m = self.sig & (self.auc < 0.5) if below else self.above
        m = m & (self.time > lo + 1e-6) & (self.time <= hi + 1e-6)
        lab, k = label(m)
        return [(float(self.time[lab == i + 1][0]), float(self.time[lab == i + 1][-1])) for i in range(k)]

    def peak(self, lo=-9, hi=9):
        m = (self.time > lo + 1e-6) & (self.time <= hi + 1e-6)
        i = np.flatnonzero(m)[np.argmax(self.auc[m])]
        return float(self.auc[i]), float(self.time[i])


def fmt(spans):
    return ", ".join(f"{a:.3f} to {b:.3f}" for a, b in spans) or "none"


# ---------------------------------------------------------------- prepared data of one monkey
class Prepared:
    """Normalised rates of the test trials, with the design variables."""

    def __init__(self, mk):
        self.name, self.mk = mk.name, mk
        t = mk.trials
        r, self.time = rates_gauss(mk.counts)
        self.after = self.time > LAST - 0.1 + 1e-6  # -0.075 to 1.4 s from the last onset
        sess = t.sess.to_numpy()
        self.seq_all = zscore(r, sess)  # whole sequence, all completed trials
        self.last_all = zscore(r[:, :, self.after], sess)  # after the last onset, own normalisation (code)
        self.seq_by_last = None
        self.raw = r
        self.t_last = np.round(self.time[self.after] - LAST, 4)
        self.k = t.test.to_numpy()
        self.trials = t[self.k].reset_index(drop=True)
        self.nsess = int(sess.max()) + 1
        self.seq, self.last = self.seq_all[self.k], self.last_all[self.k]
        q = self.trials
        self.sess = q.sess.to_numpy()
        self.local, self.glob, self.block = (q[c].to_numpy() for c in ("local", "glob", "block"))
        self.first, self.final = q.first_stim.to_numpy(), q.StimID.to_numpy()
        self.types = (self.first * 4 + self.local * 2 + self.glob).astype(int)  # the 8 trial types of Table S2
        w = (self.time > 1e-6) & (self.time <= LAST + 1e-6)
        self.first3 = self.seq[:, :, w].mean(2)

    def cells(self, balance_by, before):
        """8 trial types (Table S2 legend; main), or the 4 cells of the code (V2)."""
        if balance_by == 8:
            return self.types
        return self.block * 2 + self.first if before else self.local * 2 + self.glob

    def axes_before(self, rng, balance_by=8):
        """Eq 2: context and stimulus from the rate averaged over 0 to 1.8 s, per session."""
        out = []
        for s in range(self.nsess):
            i = self.sess == s
            X = np.column_stack((sign(self.block[i]), sign(self.first[i])))
            c, f = fit_axes(self.first3[i][:, :, None], X, self.cells(balance_by, True)[i], rng)
            out.append((c[..., 0], f))
        return out

    def axes_after(self, rng, balance_by=8, Y=None, interactions=False):
        """Eq 1: local, global and stimulus per bin after the last onset, per session. With
        interactions, also local x global, stimulus x local, stimulus x global; the products are of
        the 0 and 1 variables, 0 then recoded to -1 (Figure 3-supplement2.ipynb)."""
        Y = self.last if Y is None else Y
        out = []
        for s in range(self.nsess):
            i = self.sess == s
            v = [self.local[i], self.glob[i], self.final[i]]
            if interactions:
                v += [v[0] * v[1], v[2] * v[0], v[2] * v[1]]
            out.append(fit_axes(Y[i], np.column_stack([sign(x) for x in v]),
                                self.cells(balance_by, False)[i], rng))
        return out

    def held_out(self, axes, var, Y, fixed):
        """Held-out projections of the test trials of all sessions."""
        out = np.empty((len(Y), Y.shape[2]), np.float32)
        for s, (c, f) in enumerate(axes):
            i = self.sess == s
            out[i] = (project_fixed if fixed else project_same_bin)(Y[i], c[:, var], f)
        return out

    def curve(self, proj, y, rng, keep=None, time=None, thr=3.0, alpha=0.05):
        keep = np.ones(len(proj), bool) if keep is None else keep
        a, b = zip(*[auroc(y[keep & (self.sess == s)], proj[keep & (self.sess == s)], rng)
                     for s in range(self.nsess)])
        return Curve(self.t_last if time is None else time, a, b, thr, alpha)

    def session_mean(self, proj, mask):
        """Mean projection of the trials in mask, per session, then averaged."""
        return np.mean([proj[mask & (self.sess == s)].mean(0) for s in range(self.nsess)], 0)
