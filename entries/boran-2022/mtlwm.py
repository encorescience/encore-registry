"""Loading and measures for dandiset 000575 (Boran et al. 2022, visual working memory in the human MTL).

Everything is streamed from the DANDI archive at the pinned version (remfile + h5py); nothing is
written to disk. Where a parameter comes from is said next to it:

- "claim" means the criterion of the claim in claims/boran-2022.yaml (which cites the paper);
- "paper" cites the passage of the paper (author, step 1.6);
- "assumption" is a choice the paper leaves open, stated as such in the attempt record;
- "standard" is a choice that cannot change an outcome.

Trial layout in the files (checked in the notebook's sanity cell): each trial row starts at the
fixation epoch; fixation 0.9 s, memory array (encoding) 0.8 s, retention (maintenance) 0.9 s, test
array 2 s, so the trial row lasts 4.6 s and ends at test array offset. Spike times are stored only
inside the trial rows (units/obs_intervals equal the trial rows).
"""
from __future__ import annotations

import zlib
from dataclasses import dataclass, field

import h5py
import numpy as np
import remfile
import requests

DANDISET = "000575"
VERSION = "0.231010.1811"  # asked for by the attempt's prompt; also the newest published version
API = "https://api.dandiarchive.org/api"
PAPER_KEY = "boran-2022"

# Periods relative to trial start (paper Methods 2.2, 2.3; claims file opening comment).
FIX = (0.0, 0.9)    # 900 ms before memory array onset (paper 2.3)
ENC = (0.9, 1.7)    # memory array, 0.8 s (paper 2.2)
MAINT = (1.7, 2.6)  # delay, 0.9 s (paper 2.2)
TEST = (2.6, 4.6)   # test array, 2 s (paper 2.2)
PERIODS = {"fixation": FIX, "encoding": ENC, "maintenance": MAINT, "test": TEST}
TRIAL = (0.0, 4.6)
LOW, HIGH = (1, 2), (4, 6)  # workload groups (paper 2.2)


def seed(claim_id: str, k: int = 0) -> int:
    """Seed of a claim's generator (protocol, step 3); k adds 1000 * k for the seed checks."""
    return zlib.crc32(f"{PAPER_KEY}/{claim_id}".encode()) + 1000 * k


def rng(claim_id: str, k: int = 0, extra: int = 0):
    return np.random.default_rng(seed(claim_id, k) + extra)


# ---------------------------------------------------------------- loading

def list_assets():
    r = requests.get(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/",
                     params={"page_size": 200})
    r.raise_for_status()
    return sorted(r.json()["results"], key=lambda a: a["path"])


def asset_url(asset_id: str) -> str:
    r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=False)
    return r.headers["Location"]


def open_h5(asset_id: str) -> h5py.File:
    return h5py.File(remfile.File(asset_url(asset_id)), "r")


def _str(x):
    return x.decode() if isinstance(x, bytes) else str(x)


@dataclass
class Session:
    path: str
    asset_id: str
    identifier: str
    subject: str
    start_time: str
    trial_start: np.ndarray
    set_size: np.ndarray
    solution: np.ndarray      # True: the test array is the same ("no change")
    response: np.ndarray      # True: answered "same"
    response_time: np.ndarray  # stored response timestamp minus test array onset (s)
    probe_start: np.ndarray
    unit_label: list           # electrode label the unit points to, e.g. AHL2
    unit_location: list        # 'location' of that electrode row
    shaft_tip_location: list   # 'location' of contact 1 of the unit's shaft
    spikes: list               # absolute spike times per unit
    waveform_mean: np.ndarray
    waveform_sd: np.ndarray
    electrodes: dict = field(default_factory=dict)

    @property
    def correct(self):
        return self.response == self.solution

    @property
    def n_units(self):
        return len(self.spikes)


def load_session(asset) -> Session:
    h = open_h5(asset["asset_id"])
    st = h["units/spike_times"][:]
    idx = h["units/spike_times_index"][:]
    spikes = np.split(st, idx[:-1])
    el = h["units/electrodes"][:]
    lab = h["general/extracellular_ephys/electrodes/label"][:].astype(str)
    loc = np.array([_str(x) for x in h["general/extracellular_ephys/electrodes/location"][:]])
    tip = {}
    for l, o in zip(lab, loc):
        if l.endswith("1") and not l[:-1].endswith("1"):
            tip[l[:-1]] = o
    shaft = [lab[i].rstrip("0123456789") for i in el]
    ep_start = h["intervals/epochs/start_time"][:]
    tags = [_str(t) for t in h["intervals/epochs/tags"][:]]
    probe = ep_start[[i for i, t in enumerate(tags) if t == "Probe"]]
    resp = h["processing/behavior/BehavioralEvents.response/response"]
    s = Session(
        path=asset["path"], asset_id=asset["asset_id"], identifier=_str(h["identifier"][()]),
        subject=_str(h["general/subject/subject_id"][()]),
        start_time=_str(h["session_start_time"][()]),
        trial_start=h["intervals/trials/start_time"][:],
        set_size=h["intervals/trials/set_size"][:],
        solution=h["intervals/trials/solution"][:].astype(bool),
        response=resp["data"][:].astype(bool),
        response_time=resp["timestamps"][:] - probe,
        probe_start=probe,
        unit_label=[lab[i] for i in el], unit_location=[loc[i] for i in el],
        shaft_tip_location=[tip.get(sh, "") for sh in shaft],
        spikes=spikes,
        waveform_mean=h["units/waveform_mean"][:], waveform_sd=h["units/waveform_sd"][:],
        electrodes=dict(label=lab, location=loc, x=h["general/extracellular_ephys/electrodes/x"][:],
                        y=h["general/extracellular_ephys/electrodes/y"][:],
                        z=h["general/extracellular_ephys/electrodes/z"][:]),
    )
    s.obs_equals_trials = bool(np.allclose(h["units/obs_intervals"][: len(s.trial_start), 0], s.trial_start))
    s.trial_stop = h["intervals/trials/stop_time"][:]
    s.epoch_tags = tags
    s.epoch_start = ep_start
    s.epoch_stop = h["intervals/epochs/stop_time"][:]
    h.close()
    return s


# ---------------------------------------------------------------- regions

def region_by_name(label: str) -> str:
    """Reading (b) of neurons-recorded: by electrode name (Table 1 legend: AH hippocampal head,
    PH hippocampal body, EC entorhinal cortex, A amygdala). H (participant 11) is read as
    hippocampus; anything else is 'other'."""
    sh = label.rstrip("0123456789")[:-1]  # drop the side letter
    if sh in ("AH", "PH", "H"):
        return "Hipp"
    if sh == "EC":
        return "Ent"
    if sh == "A":
        return "Amg"
    return "other"


def region_by_atlas(location: str) -> str:
    """Reading (a): the atlas label of the shaft's deepest contact (contact 1, the one nearest the
    microwire tips, which protrude 4 mm beyond it; paper 2.3). Hipp -> hippocampus, Amyg ->
    amygdala, PhG (parahippocampal gyrus, which holds the entorhinal area) -> entorhinal; anything
    else 'other'. Assumption: the files give no microwire tip location."""
    if location.startswith("Hipp"):
        return "Hipp"
    if location.startswith("Amyg"):
        return "Amg"
    if location.startswith("PhG"):
        return "Ent"
    return "other"


# ---------------------------------------------------------------- spike counts

def rel_spikes(s: Session, u: int):
    """Spike times of unit u relative to the start of each trial (list over trials)."""
    x = s.spikes[u]
    lo = np.searchsorted(x, s.trial_start)
    hi = np.searchsorted(x, s.trial_start + TRIAL[1] + 1e-9)
    return [x[a:b] - t0 for a, b, t0 in zip(lo, hi, s.trial_start)]


def window_counts(s: Session, win, offset=0.0):
    """Spike counts, units x trials, in [win[0], win[1]) relative to trial start + offset."""
    out = np.zeros((s.n_units, len(s.trial_start)))
    for u, x in enumerate(s.spikes):
        a = np.searchsorted(x, s.trial_start + offset + win[0])
        b = np.searchsorted(x, s.trial_start + offset + win[1])
        out[u] = b - a
    return out


def period_rates(s: Session):
    """Rates (Hz), dict period -> units x trials."""
    return {k: window_counts(s, w) / (w[1] - w[0]) for k, w in PERIODS.items()}


# ---------------------------------------------------------------- permutation t-test

def tstat_unpaired(a, b):
    """Welch-free pooled two-sample t, statcond style (EEGLAB statcond uses ttest2 on unpaired
    data, pooled variance). a, b: (..., n) arrays."""
    na, nb = a.shape[-1], b.shape[-1]
    ma, mb = a.mean(-1), b.mean(-1)
    va, vb = a.var(-1, ddof=1), b.var(-1, ddof=1)
    sp = ((na - 1) * va + (nb - 1) * vb) / (na + nb - 2)
    with np.errstate(divide="ignore", invalid="ignore"):
        return (ma - mb) / np.sqrt(sp * (1 / na + 1 / nb))


def perm_ttest_paired(x, y, n_perm, gen, signs=None):
    """statcond 'paired' permutation: rows are units, columns trials. Labels are swapped within
    trials (sign flips of the differences). Returns t, p (two-sided), mean difference."""
    d = x - y
    n = d.shape[1]
    if signs is None:
        signs = gen.choice([-1.0, 1.0], size=(n_perm, n))
    sd = d.std(1, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        t = d.mean(1) / (sd / np.sqrt(n))
        # permuted mean and sd: the sum of squares is unchanged by sign flips
        pm = (signs @ d.T) / n                       # n_perm x units
        ss = (d ** 2).sum(1)
        pvar = (ss[None, :] - n * pm ** 2) / (n - 1)
        pt = pm / np.sqrt(pvar / n)
    t = np.nan_to_num(t)
    pt = np.nan_to_num(pt)
    p = ((np.abs(pt) >= np.abs(t)[None, :] - 1e-12).sum(0) + 1) / (n_perm + 1)
    return t, p, d.mean(1)


def perm_ttest_unpaired(a, b, n_perm, gen, M=None):
    """statcond unpaired permutation: values of the two groups pooled and reassigned. a: units x
    na, b: units x nb. Returns t, p (two-sided), mean difference a - b."""
    na, nb = a.shape[1], b.shape[1]
    z = np.concatenate([a, b], 1)
    n = na + nb
    t = np.nan_to_num(tstat_unpaired(a, b))
    if M is None:
        M = perm_matrix(n, na, n_perm, gen)
    S1 = M @ z.T                      # sums of group a, n_perm x units
    Q1 = M @ (z ** 2).T
    S = z.sum(1)[None, :]
    Q = (z ** 2).sum(1)[None, :]
    ma, mb = S1 / na, (S - S1) / nb
    va = (Q1 - na * ma ** 2) / (na - 1)
    vb = ((Q - Q1) - nb * mb ** 2) / (nb - 1)
    sp = ((na - 1) * va + (nb - 1) * vb) / (n - 2)
    with np.errstate(divide="ignore", invalid="ignore"):
        pt = np.nan_to_num((ma - mb) / np.sqrt(sp * (1 / na + 1 / nb)))
    p = ((np.abs(pt) >= np.abs(t)[None, :] - 1e-12).sum(0) + 1) / (n_perm + 1)
    return t, p, a.mean(1) - b.mean(1)


def perm_matrix(n, na, n_perm, gen):
    """n_perm random assignments of n values to a group of na (rows of 0 and 1)."""
    return (gen.random((n_perm, n)).argsort(1).argsort(1) < na).astype(float)


def higher(x, y, paired, n_perm, gen, alpha=0.05, perms=None):
    """Units with p < alpha and a higher mean in x (claims file opening comment). perms: a fixed
    set of permutations to reuse (sign rows for paired, assignment rows for unpaired); reusing one
    set across the repetitions of a null keeps each per-unit test a valid permutation test."""
    if paired:
        t, p, d = perm_ttest_paired(x, y, n_perm, gen, signs=perms)
    else:
        t, p, d = perm_ttest_unpaired(x, y, n_perm, gen, M=perms)
    return (p < alpha) & (d > 0), p, d


def make_perms(n, paired, n_perm, gen, na=None):
    if paired:
        return gen.choice([-1.0, 1.0], size=(n_perm, n))
    return perm_matrix(n, na if na is not None else n // 2, n_perm, gen)


# ---------------------------------------------------------------- behaviour

def capacity(s: Session):
    """Per set size: hit rate (change trials answered 'different'), false alarm rate (no-change
    trials answered 'different'), Pashler's and Cowan's K (paper 2.2; claim behavior-capacity)."""
    out = {}
    for n in (1, 2, 4, 6):
        m = s.set_size == n
        ch = m & ~s.solution
        nc = m & s.solution
        H = (~s.response[ch]).mean()
        FA = (~s.response[nc]).mean()
        kp = (H - FA) * n / (1 - FA) if FA < 1 else np.nan
        kc = (H - FA) * n
        out[n] = dict(H=H, FA=FA, KP=kp, KC=kc)
    return out


def rm_anova_F(Y):
    """One-way repeated-measures F. Y: subjects x conditions."""
    n, k = Y.shape
    gm = Y.mean()
    ss_c = n * ((Y.mean(0) - gm) ** 2).sum()
    ss_s = k * ((Y.mean(1) - gm) ** 2).sum()
    ss_t = ((Y - gm) ** 2).sum()
    ss_e = ss_t - ss_c - ss_s
    return (ss_c / (k - 1)) / (ss_e / ((k - 1) * (n - 1)))


# ---------------------------------------------------------------- smoothed rates (dPCA)

def smoothed_rates(s: Session, sd_s: float, dt=0.01, trials=None, edge_correct=True):
    """Gaussian-smoothed rate (Hz) on a grid of dt over the trial (0 to 4.6 s), units x trials x
    time. Equivalent to 1 ms bins smoothed with a Gaussian kernel (paper 2.4), sampled every dt
    (standard: the grid only samples the smoothed curve). The kernel is truncated at the trial
    edges, where spikes are not stored. With edge_correct, each point is divided by the kernel
    mass inside the trial (assumption: the paper smoothed continuous recordings, which have no
    such edges; this dataset holds spikes only within trials)."""
    grid = np.arange(TRIAL[0] + dt / 2, TRIAL[1], dt)
    tr = np.arange(len(s.trial_start)) if trials is None else trials
    out = np.zeros((s.n_units, len(tr), len(grid)), np.float32)
    norm = 1.0 / (sd_s * np.sqrt(2 * np.pi))
    for u in range(s.n_units):
        rel = rel_spikes(s, u)
        for j, k in enumerate(tr):
            x = rel[k]
            if len(x):
                out[u, j] = (norm * np.exp(-0.5 * ((grid[None, :] - x[:, None]) / sd_s) ** 2)).sum(0)
    if edge_correct:
        from scipy.stats import norm as _n
        mass = _n.cdf((TRIAL[1] - grid) / sd_s) - _n.cdf((TRIAL[0] - grid) / sd_s)
        out /= mass[None, None, :].astype(np.float32)
    return out, grid


# ---------------------------------------------------------------- dPCA (Kobak et al. 2016)

def dpca(Xc, n_comp=15, lam=0.0):
    """Demixed PCA without noise covariance. Xc: neurons x S x T trial-averaged, centred over
    S and T. Marginalizations: time ('t', mean over set size) and set size with its interaction
    ('st'), as Kobak et al. (2016) group them. For each marginalization phi the decoder solves the
    reduced-rank regression of X_phi on X (with ridge (lam * ||X||)^2, lam = 0 by default); the
    components of all marginalizations are pooled and ordered by explained variance.
    Returns dict with per-component 'margin', 'expvar' (fraction of total variance), encoders F
    (N x q), decoders D (q x N)."""
    Xc = np.asarray(Xc, dtype=np.float64)
    N, S, T = Xc.shape
    X = Xc.reshape(N, -1)
    Xt = np.broadcast_to(Xc.mean(1, keepdims=True), Xc.shape).reshape(N, -1)
    Xst = X - Xt
    tot = (X ** 2).sum()
    w, V = np.linalg.eigh(X @ X.T)
    w = w + (lam ** 2) * tot           # (lambda * ||X||)^2, as in the dPCA toolbox
    keep = w > w.max() * 1e-12         # pseudo-inverse
    Cinv = (V[:, keep] / w[keep]) @ V[:, keep].T
    comps = []
    for name, Xp in (("t", Xt), ("st", Xst)):
        B = Xp @ X.T @ Cinv            # full-rank regression
        BX = B @ X
        ev_, U = np.linalg.eigh(BX @ BX.T)
        U = U[:, ::-1]
        q = min(n_comp, U.shape[1])
        for i in range(q):
            F = U[:, i:i + 1]
            D = F.T @ B
            z = D @ X                    # 1 x ST
            # explained variance of the component, as dPCA defines it (Kobak et al. 2016):
            # 1 - ||X - F z||^2 / ||X||^2
            ev = 1 - ((X - F @ z) ** 2).sum() / tot
            comps.append((ev, name, F[:, 0], D[0]))
    comps.sort(key=lambda c: -c[0])
    comps = comps[:n_comp]
    return dict(margin=[c[1] for c in comps], expvar=np.array([c[0] for c in comps]),
                F=np.stack([c[2] for c in comps], 1), D=np.stack([c[3] for c in comps], 0),
                total=tot)


def cumulative_expvar(Xc, res, k):
    """Variance explained jointly by the first k components (reconstruction with F D)."""
    N = Xc.shape[0]
    X = Xc.reshape(N, -1)
    F, D = res["F"][:, :k], res["D"][:k]
    return 1 - ((X - F @ (D @ X)) ** 2).sum() / (X ** 2).sum()


def subset_expvar(Xc, res, idx):
    N = Xc.shape[0]
    X = Xc.reshape(N, -1)
    F, D = res["F"][:, idx], res["D"][idx]
    return 1 - ((X - F @ (D @ X)) ** 2).sum() / (X ** 2).sum()


# ---------------------------------------------------------------- neuron selections

def unique_sessions(sessions):
    """One Session per identifier: files deposited twice (same identifier) are counted once,
    keeping the first by path."""
    seen, out = set(), []
    for s in sessions:
        if s.identifier not in seen:
            seen.add(s.identifier)
            out.append(s)
    return out


def select_higher(rates_a, rates_b, paired, n_perm, gen, perms=None):
    """rates_a, rates_b: lists over sessions of units x trials arrays (the trials to compare).
    Returns a boolean array over all units: higher in a with p < .05 (permutation t-test).
    perms: optional list over sessions of fixed permutation sets (see higher)."""
    out = []
    for i, (a, b) in enumerate(zip(rates_a, rates_b)):
        sel, _, _ = higher(a, b, paired, n_perm, gen, perms=None if perms is None else perms[i])
        out.append(sel)
    return np.concatenate(out)


def session_perms(rates_a, rates_b, paired, n_perm, gen):
    """Fixed permutation sets, one per session, for select_higher."""
    out = []
    for a, b in zip(rates_a, rates_b):
        if paired:
            out.append(make_perms(a.shape[1], True, n_perm, gen))
        else:
            out.append(make_perms(a.shape[1] + b.shape[1], False, n_perm, gen, na=a.shape[1]))
    return out


def max_cluster_mass(t, thr):
    """t: (..., bins). Largest mass (sum of t) of a run of bins with t > thr, and the same for
    t < -thr (returned positive). Vectorised over leading axes."""
    out = []
    for sgn in (1, -1):
        v = sgn * t
        pos = v > thr
        c = np.cumsum(np.where(pos, v, 0.0), axis=-1)
        reset = np.where(~pos, c, 0.0)
        last = np.maximum.accumulate(reset, axis=-1)
        out.append((c - last).max(-1))
    return out[0], out[1]


def clusters(t, thr):
    """Runs of bins of one t series beyond +thr or -thr: list of (sign, start, stop, mass)."""
    res = []
    for sgn in (1, -1):
        v = sgn * t
        pos = v > thr
        i = 0
        while i < len(v):
            if pos[i]:
                j = i
                while j < len(v) and pos[j]:
                    j += 1
                res.append((sgn, i, j, v[i:j].sum()))
                i = j
            else:
                i += 1
    return res


def swap_within_trials(a, b, gen):
    """Period labels shuffled within each trial: for each trial, a and b are swapped with
    probability 1/2 (the claims file's reading of the scrambled-label test for period contrasts)."""
    sw = gen.random(a.shape[1]) < 0.5
    a2, b2 = a.copy(), b.copy()
    a2[:, sw], b2[:, sw] = b[:, sw], a[:, sw]
    return a2, b2


def count_p(observed, null):
    """Empirical p of a count against its null, minimum 1 / (N + 1) (paper 2.6)."""
    null = np.asarray(null)
    return float((np.sum(null >= observed) + 1) / (len(null) + 1))


def condition_means(R, set_size, correct):
    """R: units x trials x time for one session. Mean over correct trials of each set size, minus
    each unit's mean rate during fixation (paper 2.4). Returns units x 4 x time."""
    out = np.stack([R[:, correct & (set_size == n)].mean(1) for n in (1, 2, 4, 6)], 1)
    return out


def centre(X, fix_idx):
    X = X - X[:, :, fix_idx].mean((1, 2), keepdims=True)   # minus the fixation mean (paper 2.4)
    return X - X.mean((1, 2), keepdims=True)                # dPCA centres each unit


LAMBDAS = 1e-7 * 1.5 ** np.arange(26)  # the dPCA toolbox's default grid


def dpca_cv_lambda(trial_data, gen, n_rep=5, n_comp=15):
    """Cross-validated lambda in the manner of the dPCA toolbox's dpca_optimizeLambda: per
    repetition, one random trial per unit and condition is held out, the model is fit on the
    means of the rest, and the normalised reconstruction error of the held-out means is summed
    over marginalizations. trial_data: list over units of lists over 4 conditions of trials x T
    arrays. Returns the lambda with the smallest mean error, and the errors."""
    errs = np.zeros((n_rep, len(LAMBDAS)))
    for r in range(n_rep):
        tr, te = [], []
        for unit in trial_data:
            a, b = [], []
            for c in unit:
                k = gen.integers(len(c))
                b.append(c[k])
                a.append(np.delete(c, k, 0).mean(0))
            tr.append(a)
            te.append(b)
        Xtr = np.array(tr)
        Xte = np.array(te)
        Xtr = Xtr - Xtr.mean((1, 2), keepdims=True)
        Xte = Xte - Xte.mean((1, 2), keepdims=True)
        N = Xtr.shape[0]
        A = Xtr.reshape(N, -1)
        Bt = Xte.reshape(N, -1)
        margins_te = {"t": np.broadcast_to(Xte.mean(1, keepdims=True), Xte.shape).reshape(N, -1)}
        margins_te["st"] = Bt - margins_te["t"]
        for j, lam in enumerate(LAMBDAS):
            res = dpca(Xtr, n_comp=n_comp, lam=lam)
            e = 0.0
            for m in ("t", "st"):
                idx = [i for i, mm in enumerate(res["margin"]) if mm == m]
                if not idx:
                    continue
                F, D = res["F"][:, idx], res["D"][idx]
                e += ((margins_te[m] - F @ (D @ Bt)) ** 2).sum() / (margins_te[m] ** 2).sum()
            errs[r, j] = e
    return LAMBDAS[np.argmin(errs.mean(0))], errs


def speed_distance(Z, grid, span=TRIAL):
    """Z: components x 4 x T trajectories. Speed: Euclidean norm of the time derivative, averaged
    over set sizes; distance: Euclidean distance between the six pairs of set-size trajectories,
    averaged over pairs. Both averaged over time within each period (claims file readings).
    span: only time points inside it are averaged; an edge-free span (3 kernel SD from the trial
    edges) removes the dependence on how the kernel is treated at the edges (verifier round 1,
    problem 5). Returns dicts period -> value."""
    dt = grid[1] - grid[0]
    v = np.linalg.norm(np.diff(Z, axis=2) / dt, axis=0).mean(0)      # T-1
    tv = (grid[1:] + grid[:-1]) / 2
    pairs = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    d = np.mean([np.linalg.norm(Z[:, i] - Z[:, j], axis=0) for i, j in pairs], 0)
    sp, di = {}, {}
    for k, (a, b) in PERIODS.items():
        a, b = max(a, span[0]), min(b, span[1])
        sp[k] = v[(tv >= a) & (tv < b)].mean()
        di[k] = d[(grid >= a) & (grid < b)].mean()
    return sp, di


# ---------------------------------------------------------------- decoding (NDT-style pseudo-population)

def decoding_counts(sessions, centre, width=1.0):
    """Spike counts per unit and trial in a window of `width` s centred `centre` s after memory
    array onset (paper 2.5: 1000 ms windows, centres every 100 ms)."""
    off = ENC[0] + centre - width / 2
    return [window_counts(s, (off, off + width)) for s in sessions]


def make_splits(labels_per_session, k_per_label, n_splits, gen, mode="equal"):
    """One resampling run of the pseudo-population. For each session and label, trials are
    drawn and dealt into n_splits splits. mode 'equal' (reading c): k_per_label trials drawn
    without replacement, k_per_label / n_splits per split. mode 'own': all of the session's
    trials of that label dealt into the splits, then each split resampled with replacement to
    k_per_label / n_splits, so that no trial is in two splits. This uses every trial but still
    gives the classifier k_per_label trials per label; it is not the session's own trial count
    (reading d), which `decode_session` runs.
    Returns, per session, an array splits x labels x m of trial indices."""
    m = k_per_label // n_splits
    out = []
    for lab in labels_per_session:
        arr = np.zeros((n_splits, 2, m), int)
        for c in (0, 1):
            idx = np.flatnonzero(lab == c)
            if mode == "equal":
                pick = gen.permutation(idx)[: m * n_splits]
                arr[:, c] = pick.reshape(n_splits, m)
            else:
                perm = gen.permutation(idx)
                parts = np.array_split(perm, n_splits)
                for j, p in enumerate(parts):
                    arr[j, c] = gen.choice(p, m, replace=True)
        out.append(arr)
    return out


def decode_run(counts, splits, zscore=True, C=1.0):
    """Train and test a linear SVM (libsvm, C = 1, the NDT default) with leave-one-split-out
    cross-validation. counts: per session units x trials; splits from make_splits. Returns the
    mean accuracy over the splits."""
    from sklearn.svm import SVC
    n_splits, _, m = splits[0].shape
    # pseudo-population: rows (split, label, j), columns units of all sessions
    P = np.concatenate([c[:, sp.reshape(-1)].T for c, sp in zip(counts, splits)], 1)
    y = np.tile(np.repeat([0, 1], m), n_splits)
    grp = np.repeat(np.arange(n_splits), 2 * m)
    acc = []
    for k in range(n_splits):
        tr, te = grp != k, grp == k
        A, B = P[tr], P[te]
        if zscore:
            mu, sd = A.mean(0), A.std(0)
            sd[sd == 0] = 1
            A, B = (A - mu) / sd, (B - mu) / sd
        clf = SVC(kernel="precomputed", C=C)
        clf.fit(A @ A.T, y[tr])
        acc.append((clf.predict(B @ A.T) == y[te]).mean())
    return float(np.mean(acc))


def decode_session(counts, labels, gen, n_folds=20, zscore=True, C=1.0, shuffle=False):
    """Reading (d) of fig4d-decode-workload-all, per session: all of a session's trials, labels
    unbalanced as they are, n_folds stratified cross-validation folds (with 20 folds the classifier
    trains on 95% of the trials, the paper's 145 to 169 of 153 to 178 correct trials, Results 3.3).
    Linear SVM as in decode_run. counts: units x trials; labels 0/1. Returns the accuracy over all
    held-out trials and the majority-class rate."""
    from sklearn.svm import SVC
    from sklearn.model_selection import StratifiedKFold
    y = gen.permutation(labels) if shuffle else np.asarray(labels)
    X = counts.T.astype(float)
    cv = StratifiedKFold(n_folds, shuffle=True, random_state=int(gen.integers(2 ** 31)))
    hit = 0
    for tr, te in cv.split(X, y):
        A, B = X[tr], X[te]
        if zscore:
            mu, sd = A.mean(0), A.std(0)
            sd[sd == 0] = 1
            A, B = (A - mu) / sd, (B - mu) / sd
        clf = SVC(kernel="precomputed", C=C)
        clf.fit(A @ A.T, y[tr])
        hit += int((clf.predict(B @ A.T) == y[te]).sum())
    return hit / len(y), max(np.mean(y), 1 - np.mean(y))
