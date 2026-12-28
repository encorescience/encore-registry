"""Loading and measures for DANDI:001880 (Huszar, Kirsanov et al. 2026), CA1 and CA3 recordings on a cheeseboard maze.

Where the parameters come from. "M1" to "M16" are the method notes at the head of claims/huszar-2026.yaml, which cite
the paper's STAR Methods and its code (github.com/rhuszar/optotag_ca1ca3 at 4417252). Details those notes lack are
marked here with the passage they were taken from, as an assumption, or as a standard choice.

Lines of the paper's code that decide a result, quoted from that commit (MATLAB/).
  attributions/getAttribution_hpc.m, 11-12: "choice of reference baseline- zero was used in the  study", baseline = 'zero';
    and 68-70: elseif strcmp( baseline, 'zero' ), x0_learn = min( Z_learn_rec_new ); x0_pre = min( Z_learn_rec_old );
  cPCA/util/run_gcpca.m, 12: addParameter(p,'sigthresh',2,@isnumeric);   % number of sd above mean
    63-64: sigA_gpc_select = sigA_gpc & S.a > S.b; sigA_gpc_select( nf_subset+1:end ) = false;
  cPCA/gcPCA_hpc.m, 18: min_n_spk = 5; 117-118: every ripple with its peak in the rest, from its start - ripple_dt/2 to
    its end + ripple_dt/2 in steps of ripple_dt; 145: run_gcpca( Z_rest2, Z_rest1, 'gcPCAversion', 4.1, 'nshuffle', nshuff )
  cPCA/get_projDiff.m: rew1_bininds(~( bout_data.rewID == 1 )) = 0;  % remove data that are not behavior ending with reward1
  cPCA_decoder/decodePos_gpr_hpc.m: gpr_rec_new_x = fitrgp( Z_learn_rec_new( train_ids,: ), xpos( train_ids ) ), no options
"""
import json
import os
import urllib.request

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import h5py
import numba as nb
import numpy as np
import remfile
import scipy.linalg as sla
from scipy import stats
from scipy.linalg import lapack
from scipy.optimize import minimize

DANDISET, VERSION = "001880", "0.261007.1849"
API = "https://api.dandiarchive.org/api"
NO_OPSIN = "iuvE15_camkiiCre_cagDIOchr2_1"  # the mouse without opsin (claims file header)
DT = 1 / 30          # camera frame, M6
RUN = 5.0            # cm/s, M3
DIST_EDGES = np.arange(0, 31, 5.0)  # cm, M7
SD_PER_FWHM = 1 / (2 * np.sqrt(2 * np.log(2)))


# ---------------------------------------------------------------- loading
def list_sessions():
    """(session id, asset id) of the 42 files of the pinned version, sorted by session."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200"
    res = json.load(urllib.request.urlopen(url))["results"]
    return sorted((a["path"].split("_ses-")[1].split("_")[0].replace("-", "_"), a["asset_id"]) for a in res)


def _s(x):
    return np.array([v.decode() if isinstance(v, bytes) else v for v in x])


class Session:
    pass


def open_nwb(asset_id):
    return h5py.File(remfile.File(f"{API}/assets/{asset_id}/download/"), "r")


def load(asset_id, spikes=True):
    """Stream one session. Cells are the units located in CA1 or CA3 (M1)."""
    f = open_nwb(asset_id)
    S = Session()
    S.id = f["general/session_id"][()].decode()
    S.sub = f["general/subject/subject_id"][()].decode()
    u = f["units"]
    ct, loc = _s(u["cell_type"][:]), _s(u["location"][:])
    n = len(ct)
    col = lambda k: u[k][:] > 0 if k in u else np.zeros(n, bool)
    S.all_units = list(zip(loc, ct))
    S.has_tag, S.has_long = "CA1_optoTag" in u, "long_response_optoTag" in u
    keep = np.flatnonzero(np.isin(loc, ["CA1", "CA3"]))
    S.region = loc[keep]
    S.pyr = ct[keep] == "Pyramidal Cell"
    S.int = np.array(["Interneuron" in c for c in ct[keep]])
    S.tag_any = (col("CA1_optoTag") | col("CA3_optoTag"))[keep]
    S.tag = S.tag_any & S.pyr
    S.long = col("long_response_optoTag")[keep] & S.pyr
    S.shank = np.array([int(g.replace("Group", "")) for g in _s(u["group_id"][:])])[keep]
    if spikes:
        st, ix = u["spike_times"][:], np.r_[0, u["spike_times_index"][:].astype(np.int64)]
        S.spk = [np.sort(st[ix[k]:ix[k + 1]]) for k in keep]
        S.unsorted = sum(bool((np.diff(st[ix[k]:ix[k + 1]]) < 0).any()) for k in keep)
    b = f["processing/behavior"]
    S.T = b["SubjectPosition/PositionSeries/timestamps"][:]
    S.P = b["SubjectPosition/PositionSeries/data"][:]
    S.V = b["SubjectPosition/VelocitySeries/data"][:, 2]
    S.rew = np.c_[b["rewardCoordinates/x"][:], b["rewardCoordinates/y"][:]]
    L = b["LearningTrials"]
    S.rt, S.ro = L["rewardTime"][:], L["rewardOrder"][:].astype(int)
    S.on, S.box_close = L["onMaze_start_time"][:], L["stop_time"][:]
    S.trials = np.c_[S.on, np.nanmax(S.rt, 1)]  # first frame on the platform to the last water consumption, M3
    S.done = np.isfinite(S.rt).all(1)           # both rewards consumed; the others were aborted
    om = b["onMaze"]
    lab, iv = _s(om["subSession"][:]), np.c_[om["start_time"][:], om["stop_time"][:]]
    S.probe1, S.probe2 = iv[lab == "PRE"], iv[lab == "POST"]
    ss = b["subSessions"]
    S.sub_iv = np.c_[ss["start_time"][:], ss["stop_time"][:]]
    S.rest = [(S.sub_iv[0, 1], S.sub_iv[1, 0]), (S.sub_iv[1, 1], S.sub_iv[2, 0])]
    R = f["processing/ecephys/Ripples"]
    S.rip = np.c_[R["start_time"][:], R["stop_time"][:], R["peaks"][:]]
    Z = b["SleepStates"]
    S.states = (Z["start_time"][:], Z["stop_time"][:], _s(Z["label"][:]))
    S.pulses = None
    if "acquisition/pulses" in f:
        p = f["acquisition/pulses"]
        S.pulses = (p["start_time"][:], p["duration"][:], _s(p["ledIDs"][:]) if "ledIDs" in p else None)
    f.close()
    return S


# ---------------------------------------------------------------- binning
@nb.njit(cache=False)
def _bin(t, start, dt, out):
    i0 = np.searchsorted(t, start)
    n = len(out)
    for i in range(i0, len(t)):
        k = int((t[i] - start) / dt)
        if k >= n:
            break
        out[k] += 1


def binned(spk, iv, dt):
    """Counts (bins x cells), bin midpoints and interval number, for spikes in each interval."""
    X, ts, ids = [], [], []
    for j, (a, b) in enumerate(iv):
        n = int((b - a) / dt)
        if n < 1:
            continue
        x = np.zeros((len(spk), n), np.float32)
        for c, t in enumerate(spk):
            _bin(t, a, dt, x[c])
        X.append(x.T), ts.append(a + dt * (np.arange(n) + 0.5)), ids.append(np.full(n, j))
    return np.concatenate(X), np.concatenate(ts), np.concatenate(ids)


def smooth(X, ids, sd):
    """Gaussian smoothing within each interval, renormalised at its edges (process_spikes.m, nanconv 'nanout')."""
    h = int(np.ceil(5 * sd))
    k = np.exp(-0.5 * (np.arange(-h, h + 1) / sd) ** 2).astype(np.float32)
    out = np.empty_like(X, np.float32)
    for j in np.unique(ids):
        m = np.flatnonzero(ids == j)
        x = np.pad(X[m], ((h, h), (0, 0)))
        w = np.convolve(np.ones(len(m)), k, "full")[h:h + len(m)]
        y = np.zeros((len(m), X.shape[1]), np.float32)
        for i, c in enumerate(k):
            y += c * x[i:i + len(m)]
        out[m] = y / w[:, None]
    return out


def at(S, ts):
    """Position (x, y) and stored speed interpolated to times (process_spikes.m uses interp1)."""
    return (np.c_[np.interp(ts, S.T, S.P[:, 0]), np.interp(ts, S.T, S.P[:, 1])], np.interp(ts, S.T, S.V))


# ---------------------------------------------------------------- contrastive PCA (M5)
def ripple_bins(S, rest, cells):
    """10 ms bins of the ripples whose peak is in the rest period, from start - 5 ms to stop + 5 ms (gcPCA_hpc.m)."""
    a, b = S.rest[rest]
    r = S.rip[(S.rip[:, 2] >= a) & (S.rip[:, 2] <= b)]
    X, _, ev = binned([S.spk[c] for c in cells], np.c_[r[:, 0] - 0.005, r[:, 1] + 0.005 + 1e-9], 0.01)
    return X


def gcpca(C2, C1, dtype=np.float64):
    """Orthogonal generalized contrastive PCA, version 4.1 of gcPCA.m. Takes the two correlation matrices and returns
    loadings ordered from Rest 2 specific to Rest 1 specific. The components are found alternately from the two ends,
    each maximizing (minimizing) x'(C2 - C1)x / x'(C2 + C1)x among the x orthogonal to those already found, as gcPCA.m
    does. gcPCA.m makes a new basis with an SVD at every step; here the problem is whitened once, x = L^-T y, and each
    orthogonality constraint on x is removed from y with a Householder reflection. The vectors are the same."""
    n = len(C2)
    T = np.array(C2 + C1)
    T[np.diag_indices(n)] += 1e-9 * np.trace(T) / n
    L = sla.cholesky(T, lower=True, check_finite=False)
    M = sla.solve_triangular(L, C2 - C1, lower=True, check_finite=False)
    M = sla.solve_triangular(L, M.T, lower=True, check_finite=False)
    Li = sla.solve_triangular(L, np.eye(n), lower=True, check_finite=False).astype(dtype)
    M, J = np.array((M + M.T) / 2, dtype), np.eye(n, dtype=dtype)
    first, last = [], []
    for it in range(n):
        m = len(M)
        if m > 1:
            k = m - 1 if it % 2 == 0 else 0
            y = sla.eigh(M, lower=True, subset_by_index=[k, k], check_finite=False, driver="evr")[1][:, 0]
        else:
            y = np.ones(1, dtype)
        x = Li.T @ (J @ y)
        x /= np.linalg.norm(x)
        (first if it % 2 == 0 else last).append(x)
        if m == 1:
            break
        w = J.T @ (Li @ x)                 # the constraint, in the coordinates of y; reflect it onto the first axis
        w /= np.linalg.norm(w)
        w[0] += 1.0 if w[0] >= 0 else -1.0
        w /= np.linalg.norm(w)
        q = M @ w
        q -= w * (w @ q)
        M -= 2 * (np.outer(w, q) + np.outer(q, w))
        M = np.array(M[1:, 1:])
        J = np.array((J - 2 * np.outer(J @ w, w))[:, 1:])
    return np.array(first + last[::-1], np.float64).T


def _corr_from_sums(G, s, n):
    """Correlation matrix. A cell whose few spikes all fall in the other permuted half has no variance here: 0."""
    c = G / n - np.outer(s, s) / n**2
    d = np.sqrt(np.maximum(np.diag(c), 0))
    d = np.where(np.diag(G) > 0, 1 / np.maximum(d, 1e-12), 0)
    return c * np.outer(d, d)


def variances(V, C2, C1):
    return np.einsum("ij,ij->j", V, C2 @ V), np.einsum("ij,ij->j", V, C1 @ V)


def gcpca_null(X2, X1, rng, n_perm):
    """Variances explained per component after permuting the rows across the two rests (Methods, Contrastive PCA)."""
    X = np.concatenate([X2, X1]).astype(np.float32)
    G, s, n, n2 = (X.T @ X).astype(float), X.sum(0, dtype=float), len(X), len(X2)
    out = []
    for _ in range(n_perm):
        a = X[np.sort(rng.permutation(n)[:n2])]
        Ga, sa = (a.T @ a).astype(float), a.sum(0, dtype=float)
        C2, C1 = _corr_from_sums(Ga, sa, n2), _corr_from_sums(G - Ga, s - sa, n - n2)
        out.append(variances(gcpca(C2, C1, np.float32), C2, C1))  # single precision for speed
    return np.array(out)  # permutation x (rest 2, rest 1) x component


def choose(sig_new, sig_old, v2, v1, rule):
    """Loadings indices of the new and old subspaces, cut to one dimensionality d, and whether d was set to 5.

    Rule "a" (Methods): the components above the 95th percentile of the null; the larger set loses its lowest variance
    components ("starting with the lowest variance components", Contrastive PCA). Rule "b" (run_gcpca.m): the sets are
    already ordered from their end of the spectrum. Fewer than five in either gives the five at each end."""
    n = len(v2)
    a, b = np.flatnonzero(sig_new), np.flatnonzero(sig_old)[::-1]
    d = min(len(a), len(b))
    if d < 5:
        return np.arange(5), np.arange(n - 5, n)[::-1], True
    if rule == "a":
        a, b = a[np.argsort(-v2[a], kind="stable")], b[np.argsort(-v1[b], kind="stable")]
    return a[:d], b[:d], False


def subspaces(S, seed, n_perm=100):
    """New and old subspaces of a session under both significance rules of M5."""
    cells = np.flatnonzero(S.pyr)
    X1, X2 = ripple_bins(S, 0, cells), ripple_bins(S, 1, cells)
    ok = (X1.sum(0) >= 5) & (X2.sum(0) >= 5)  # gcPCA_hpc.m
    cells, X1, X2 = cells[ok], X1[:, ok], X2[:, ok]
    C1, C2 = np.corrcoef(X1.T), np.corrcoef(X2.T)
    V = gcpca(C2, C1)
    v2, v1 = variances(V, C2, C1)
    null = gcpca_null(X2, X1, np.random.default_rng(seed), n_perm)
    q = np.quantile(null, 0.95, axis=0)
    s2, s1 = v2 > q[0], v1 > q[1]
    out = dict(cells=cells, V=V, v2=v2, v1=v1, n=len(cells), bins=(len(X1), len(X2)), dropped=int((~ok).sum()),
               sig2=s2, sig1=s1)
    # a component can pass in both rests; it is given to the rest where it explains more (as run_gcpca.m, S.a > S.b)
    a = (s2 & (v2 > v1), s1 & (v1 > v2))
    S2, S1, N = np.sqrt(v2), np.sqrt(v1), np.sqrt(null)
    m, sd, k, r = N.mean(0), N.std(0, ddof=1), int(np.ceil(0.2 * len(V))), np.arange(len(V))
    b = ((S2 > m[0] + 2 * sd[0]) & (S2 > S1) & (r < k), (S1 > m[1] + 2 * sd[1]) & (S1 > S2) & (r >= len(V) - k))
    out["both_b"] = int(((S2 > m[0] + 2 * sd[0]) & (S1 > m[1] + 2 * sd[1])).sum())  # above 2 SD in both, before rule (b)
    out["ratio"] = max(S2.sum() / S1.sum(), S1.sum() / S2.sum())  # limit 1.03 in run_gcpca.m
    for nm, sig in (("a", a), ("b", b)):
        i, j, forced = choose(*sig, v2, v1, nm)
        out[nm] = dict(new=V[:, i], old=V[:, j], d=len(i), forced=forced, n_new=int(sig[0].sum()), n_old=int(sig[1].sum()))
    return out


def expression(Z, sp):
    """Subspace expression z per time bin (M6): Fisher z test between sqrt(r2) of the two reconstructions."""
    tot = (Z ** 2).sum(1)
    r = [np.sqrt(np.clip(((Z @ sp[k]) ** 2).sum(1) / tot, 0, 1 - 1e-12)) for k in ("new", "old")]
    return (np.arctanh(r[0]) - np.arctanh(r[1])) / np.sqrt(2 / (Z.shape[1] - 3))


# ---------------------------------------------------------------- behaviour
def bouts(S):
    """Runs of camera frames above 5 cm/s within learning trials. A bout is rewarded when a consumption falls in it or
    before the next bout (fig2c criterion, iii). Rows: trial, start, stop, reward (0 or 1 in order of consumption, -1)."""
    rows = []
    for k, (a, b) in enumerate(S.trials):
        i = np.flatnonzero((S.T >= a) & (S.T <= b))
        fast = np.r_[False, S.V[i] > RUN, False]
        e = np.flatnonzero(np.diff(fast.astype(int)))
        st, en = S.T[i[e[::2]]], S.T[i[e[1::2] - 1]]
        nxt = np.r_[st[1:], np.inf]
        for s, t, n in zip(st, en, nxt):
            w = [r for r in (0, 1) if np.isfinite(S.rt[k, r]) and s <= S.rt[k, r] < n]
            rows.append((k, s, t, w[-1] if w else -1))
    return np.array(rows)


def learning_table(S, ts, pos):
    """Trial, reward that ends the bout (reading a of M7), next reward (reading b), and distances to each."""
    tr = np.searchsorted(S.trials[:, 0], ts, "right") - 1
    B = bouts(S)
    i = np.clip(np.searchsorted(B[:, 1], ts, "right") - 1, 0, None)
    # bin midpoints up to one frame outside the bout's frames belong to it, as speed is interpolated
    ra = np.where((ts >= B[i, 1] - DT) & (ts <= B[i, 2] + DT), B[i, 3], -1).astype(int)
    rb = np.where(ts <= S.rt[tr, 0], 0, 1)
    well = np.where(S.ro > 0, S.ro - 1, 0)
    # animal's mean position at consumption, the code's choice of reward position
    xy = np.stack([np.interp(S.rt, S.T, S.P[:, k]) for k in (0, 1)], -1)
    drink = np.array([np.nanmean(np.where((S.ro == w + 1)[..., None], xy, np.nan), axis=(0, 1)) for w in (0, 1)])
    d = {}
    for nm, R in (("", S.rew), ("_animal", drink)):
        d["a" + nm] = np.where(ra >= 0, np.linalg.norm(pos - R[well[tr, np.clip(ra, 0, 1)]], axis=1), np.nan)
        d["b" + nm] = np.linalg.norm(pos - R[well[tr, rb]], axis=1)
    return tr, d


def behaviour(S):
    """Measures of Figure 2C per trial and the exploration times of Figures 2D and S2."""
    B, out = bouts(S), dict(path=[], frac=[], angle=[], angle_signed=[])
    vx, vy = np.gradient(S.P[:, 0], S.T), np.gradient(S.P[:, 1], S.T)
    for k, (a, b) in enumerate(S.trials):
        i = np.flatnonzero((S.T >= a) & (S.T <= b) & np.isfinite(S.P[:, 0]))
        out["path"].append(np.hypot(*np.diff(S.P[i], axis=0).T).sum() / 100 if S.done[k] else np.nan)
        b_k = B[B[:, 0] == k]
        out["frac"].append((b_k[:, 3] >= 0).mean() if len(b_k) else np.nan)
        ang = []
        for _, s, t, r in b_k[b_k[:, 3] >= 0]:
            j = np.flatnonzero((S.T >= s) & (S.T <= t))
            to = S.rew[S.ro[k, int(r)] - 1] - S.P[j]
            ang.append(np.angle((to[:, 0] + 1j * to[:, 1]) * np.conj(vx[j] + 1j * vy[j])))
        ang = np.concatenate(ang) if ang else np.array([np.nan])
        ang = ang[np.isfinite(ang)]
        cm = lambda q: np.degrees(np.angle(np.exp(1j * q).mean())) if len(q) else np.nan
        out["angle"].append(cm(np.abs(ang))), out["angle_signed"].append(abs(cm(ang)))
    return {k: np.array(v) for k, v in out.items()}


def explore_time(S, rew, probe, minutes=4):
    """Seconds above 5 cm/s within 10 cm of either location in the first 4 min of a probe (Behavioral analysis)."""
    a = (S.probe1, S.probe2)[probe][0, 0]
    m = (S.T >= a) & (S.T < a + 60 * minutes) & (S.V > RUN)
    d = np.min([np.linalg.norm(S.P - r, axis=1) for r in rew], axis=0)
    return float((m & (d < 10)).sum() * np.median(np.diff(S.T)))


# ---------------------------------------------------------------- pairs
def pair_index(S, cells):
    """Pairs with at least one light-responsive cell. sbd is True for two such cells, False for one (M2).
    reg is 0 for CA1, 1 for CA3-CA1 and 2 for CA3 pairs."""
    t, r = S.tag[cells], (S.region[cells] == "CA3").astype(int)
    i, j = np.triu_indices(len(cells), 1)
    k = t[i] | t[j]
    if S.sub == NO_OPSIN:
        k[:] = False
    i, j = i[k], j[k]
    return i, j, t[i] & t[j], r[i] + r[j]


def corr_pairs(X, i, j):
    X = X - X.mean(0)
    s = np.sqrt((X ** 2).sum(0))
    with np.errstate(invalid="ignore", divide="ignore"):
        X = X / s
    u, inv = np.unique(i, return_inverse=True)
    return np.array((X[:, u].T @ X)[inv, j], float)


FWHMS = np.logspace(np.log10(0.01), np.log10(5), 30)  # Pairwise correlation analyses


def running_correlations(S, cells, i, j, fwhms):
    """Spikes in 5 ms bins smoothed with a Gaussian, bins at 5 cm/s or less dropped, Pearson per pair, within trials."""
    out = []
    for w in fwhms:
        # windows above 0.2 s use wider bins (at most FWHM / 10) to save time; shown only, not judged
        dt = 0.005 * max(1, int(w / 10 / 0.005))
        X, ts, ids = binned([S.spk[c] for c in cells], S.trials, dt)
        X = smooth(X, ids, w * SD_PER_FWHM / dt)
        out.append(corr_pairs(X[np.interp(ts, S.T, S.V) > RUN], i, j))
    return np.array(out).T


def in_state(S, t, label):
    a, b, lab = S.states
    k = np.clip(np.searchsorted(a, t, "right") - 1, 0, None)
    return (lab[k] == label) & (t >= a[k]) & (t <= b[k])


def ripple_correlations(S, cells, i, j):
    """One count per ripple from onset to offset. Columns: Rest 1 and 2 with all ripples, then with NREM ones only."""
    out, n = [], []
    for nrem in (False, True):
        for a, b in S.rest:
            r = S.rip[(S.rip[:, 2] >= a) & (S.rip[:, 2] <= b)]
            if nrem:
                r = r[in_state(S, r[:, 2], "Non-REM")]
            X = np.array([np.searchsorted(S.spk[c], r[:, 1], "right") - np.searchsorted(S.spk[c], r[:, 0]) for c in cells])
            out.append(corr_pairs(X.T.astype(float), i, j)), n.append(len(r))
    return np.array(out).T, n


# ---------------------------------------------------------------- statistics (M10)
@nb.njit(cache=False)
def _boot(x, n_boot, rng):
    n, out = len(x), np.empty(n_boot)
    for b in range(n_boot):
        s = 0.0
        for _ in range(n):
            s += x[int(rng.random() * n)]
        out[b] = s / n
    return out


def boot(x, rng, y=None, n_boot=5000):
    """Mean of x, or mean of x minus mean of y, with the 95% percentile interval of 5000 resamples and the fraction of
    resamples above zero. NaN values are left out."""
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    if len(x) < 2:
        return dict(mean=np.nan, lo=np.nan, hi=np.nan, above=np.nan, n=len(x))
    m, b, n = x.mean(), _boot(x, n_boot, rng), len(x)
    if y is not None:
        y = np.asarray(y, float)
        y = y[np.isfinite(y)]
        if len(y) < 2:
            return dict(mean=np.nan, lo=np.nan, hi=np.nan, above=np.nan, n=(n, len(y)))
        m, b, n = m - y.mean(), b - _boot(y, n_boot, rng), (n, len(y))
    lo, hi = np.percentile(b, [2.5, 97.5])
    return dict(mean=m, lo=lo, hi=hi, above=(b > 0).mean(), n=n)


def boots(jobs, n_jobs=4):
    """boot for a list of (x, seed, y) or (x, seed, y, number of resamples), in parallel."""
    from joblib import Parallel, delayed
    return Parallel(n_jobs=n_jobs)(delayed(boot)(x, np.random.default_rng(s), y, *n) for x, s, y, *n in jobs)


def show(r, d=4):
    side = max(r["above"], 1 - r["above"])
    return f"{r['mean']:.{d}g} [{r['lo']:.{d}g}, {r['hi']:.{d}g}], {100 * side:.1f}% of resamples on one side, n={r['n']}"


def sign(r):
    return 1 if r["lo"] > 0 else -1 if r["hi"] < 0 else 0


def linreg(x, y):
    """Least squares line with the slope's 95% interval and R2."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    k = np.isfinite(x) & np.isfinite(y)
    r = stats.linregress(x[k], y[k])
    h = stats.t.ppf(0.975, k.sum() - 2) * r.stderr
    return dict(slope=r.slope, lo=r.slope - h, hi=r.slope + h, r2=r.rvalue ** 2, p=r.pvalue, n=int(k.sum()))


def showreg(r):
    return f"slope {r['slope']:.4g} [{r['lo']:.4g}, {r['hi']:.4g}], R2 {r['r2']:.3f}, p {r['p']:.3g}, n={r['n']}"


def centred_speed(S):
    """Speed from the positions 7 frames before and after each frame. A variant of the stored speed, which lags it."""
    v = np.full(len(S.T), np.nan)
    v[7:-7] = np.hypot(*(S.P[14:] - S.P[:-14]).T) / (S.T[14:] - S.T[:-14])
    return v


# ---------------------------------------------------------------- position decoder and attributions (M8, M9)
def _nll(p, D2, y):
    """Negative log likelihood and its gradient for log length scale, signal SD and noise SD; the constant is profiled."""
    l2, sf, sn = np.exp(2 * p[0]), np.exp(2 * p[1]), np.exp(2 * p[2])
    K = np.exp(D2 * (-0.5 / l2))
    K *= sf
    C = K.copy(order="F")
    C[np.diag_indices(len(y))] += sn + 1e-8 * sf
    L, info = lapack.dpotrf(C, lower=1, overwrite_a=1, clean=1)
    if info:
        return 1e25, np.zeros(3)
    logdet = np.log(np.diag(L)).sum()
    Ci = np.tril(lapack.dpotri(L, lower=1, overwrite_c=1)[0])
    Ci += np.tril(Ci, -1).T
    s = Ci.sum(1)
    a = Ci @ y
    beta = a.sum() / s.sum()
    a -= beta * s
    KD = K * D2
    return 0.5 * (y - beta) @ a + logdet, np.array([0.5 * ((Ci * KD).sum() - a @ (KD @ a)) / l2, (Ci * K).sum() - a @ (K @ a),
                                                    sn * (np.trace(Ci) - a @ a)])


def sqdist(A, B):
    d = (A ** 2).sum(1)[:, None] + (B ** 2).sum(1)[None] - 2 * A @ B.T
    return np.maximum(d, 0, out=d)


class GP:
    """Gaussian process regression as MATLAB's fitrgp runs it by default for 2000 to 10000 points (the paper's code gives
    no options): constant basis, squared exponential kernel with one length scale, hyperparameters from a random active
    set of min(2000, n) points (FitMethod "sd"; mathworks.com/help/stats/fitrgp.html, ActiveSetSize), prediction from all
    training points (PredictMethod "exact"), no standardization. d2 holds the squared distances of the training points."""

    def __init__(self, U, y, rng, d2, active=2000):
        s = rng.choice(len(U), min(active, len(U)), replace=False)
        p0 = np.log([U.std(0).mean(), y.std() / np.sqrt(2), y.std() / np.sqrt(2)])
        # the distances depend on the data only, so each evaluation is one Cholesky factorization
        # start from the optimum on a quarter of the active set, with the curvature there, which saves evaluations
        D, h, e = d2[np.ix_(s, s)], len(s) // 4, 1e-3 * np.eye(3)
        q = minimize(_nll, p0, args=(D[:h, :h], y[s[:h]]), jac=True, method="L-BFGS-B").x
        H = np.array([_nll(q + v, D[:h, :h], y[s[:h]])[1] - _nll(q - v, D[:h, :h], y[s[:h]])[1] for v in e]) / 2e-3
        w, B = np.linalg.eigh((H + H.T) / 2 * len(s) / h)
        fit = minimize(_nll, q, args=(D, y[s]), jac=True, method="BFGS",
                       options=dict(gtol=0.05, hess_inv0=(lambda M: (M + M.T) / 2)(B / np.maximum(w, 1) @ B.T)))
        self.nfev = fit.nfev
        self.l, self.sf, self.sn = np.exp(fit.x)
        self.converged = bool(fit.success)
        K = np.array(d2, order="F")
        K *= -0.5 / self.l ** 2
        np.exp(K, out=K)
        K *= self.sf ** 2
        K[np.diag_indices(len(U))] += self.sn ** 2
        L = sla.cho_factor(K, lower=True, overwrite_a=True, check_finite=False)
        a, b = sla.cho_solve(L, y, check_finite=False), sla.cho_solve(L, np.ones(len(y)), check_finite=False)
        self.beta = a.sum() / b.sum()
        self.alpha = ((a - self.beta * b) * self.sf ** 2).astype(np.float32)

    def predict_d2(self, d2):
        return self.beta + np.exp(d2 * np.float32(-0.5 / self.l ** 2)) @ self.alpha


@nb.njit(fastmath=True, cache=False)
def _line_integrals(E, k1, k0, bb, a, l, A, B):
    """Integrals over t in [0, 1] of k(t) and t k(t), where k(t) = exp(-(a t^2 - 2 b t + c) / 2 l^2), from its value at
    both ends (k0, k1) and at its vertex (E). erf is Abramowitz and Stegun 7.1.26 (error below 2e-7)."""
    for i in range(E.shape[0]):
        ai = a[i]
        s = np.sqrt(ai * np.float32(0.5)) / l
        g = np.float32(0.88622693) / s
        for j in range(E.shape[1]):
            q = bb[i, j] / ai
            z1, z0 = (np.float32(1) - q) * s, -q * s
            t1 = np.float32(1) / (np.float32(1) + np.float32(0.3275911) * abs(z1))
            t0 = np.float32(1) / (np.float32(1) + np.float32(0.3275911) * abs(z0))
            p1 = t1 * (np.float32(0.254829592) + t1 * (np.float32(-0.284496736) + t1 * (np.float32(1.421413741)
                       + t1 * (np.float32(-1.453152027) + t1 * np.float32(1.061405429)))))
            p0 = t0 * (np.float32(0.254829592) + t0 * (np.float32(-0.284496736) + t0 * (np.float32(1.421413741)
                       + t0 * (np.float32(-1.453152027) + t0 * np.float32(1.061405429)))))
            s1 = np.float32(1) if z1 >= 0 else np.float32(-1)
            s0 = np.float32(1) if z0 >= 0 else np.float32(-1)
            v = g * ((s1 - s0) * E[i, j] - s1 * p1 * k1[i, j] + s0 * p0 * k0[j])
            A[i, j] = v
            B[i, j] = (bb[i, j] * v + l * l * (k0[j] - k1[i, j])) / ai


def attributions(gps, U, Ut, V, x0, block=1000):
    """Integrated gradients of the sum of the models' predictions for each row of U, per neuron, along the straight
    path from the baseline x0 (Decoder attribution analysis; Butler et al., the paper's reference 60). The integral over
    the path is exact. U and Ut are test and training points in subspace coordinates, X = U V'. x0 need not lie in the
    subspace. Returns the signed sum over the x and y models, and the predictions of each model."""
    f = np.float32
    u0 = x0 @ V
    p2 = max(x0 @ x0 - u0 @ u0, 0.0)
    Xt = (Ut @ V.T - x0).astype(f)
    d0 = (((Ut - u0) ** 2).sum(1) + p2)
    out, pred = np.zeros((len(U), len(V)), f), np.zeros((len(gps), len(U)))
    for s in range(0, len(U), block):
        u = U[s:s + block]
        D = (u @ V.T - x0).astype(f)
        dx = sqdist(u, Ut)
        a = ((u - u0) ** 2).sum(1) + p2
        b = (a[:, None] + d0[None] - dx) / 2
        vert = np.maximum(d0[None] - b ** 2 / a[:, None], 0).astype(f)
        dx, b = dx.astype(f), b.astype(f)
        for g, gp in enumerate(gps):
            c = f(-0.5 / gp.l ** 2)
            k1, k0, E = np.exp(dx * c), np.exp(d0 * c).astype(f), np.exp(vert * c)
            pred[g, s:s + block] = gp.beta + k1 @ gp.alpha
            A, B = np.empty_like(k1), np.empty_like(k1)
            _line_integrals(E, k1, k0, b, a.astype(f), f(gp.l), A, B)
            out[s:s + block] += D / f(gp.l ** 2) * ((A * gp.alpha) @ Xt - D * (B @ gp.alpha)[:, None])
    return out, pred


class Decoder:
    """Position decoder on activity reconstructed from a subspace (M8). x and y are separate models. The kernel depends
    on distances only, so it is evaluated in the subspace's coordinates, which preserves them."""

    def __init__(self, Z, V, pos, train, test, rng, active=2000):
        self.V, self.U = V, Z @ V
        self.train, self.test, self.pos = train, test, pos
        d2 = sqdist(self.U[train], self.U[train])
        self.gps = [GP(self.U[train], pos[train, k], rng, d2, active) for k in (0, 1)]

    def error(self, block=2000):
        out = []
        for s in range(0, len(self.test), block):
            t = self.test[s:s + block]
            d2 = sqdist(self.U[t], self.U[self.train]).astype(np.float32)
            p = np.c_[self.gps[0].predict_d2(d2), self.gps[1].predict_d2(d2)]
            out.append(np.linalg.norm(p - self.pos[t], axis=1))
        return np.concatenate(out)

    def attribute(self, zero="min", keep=slice(None)):
        """Test error and importance weights |attribution x + attribution y| on the test bins in keep. The baseline of
        zero activity is each cell's minimum reconstructed value, which the paper's code calls 'zero' and says was used
        in the study (getAttribution_hpc.m, lines 11-12 and 68-70); zero="mean" is the numerical zero (variant)."""
        x0 = (self.U @ self.V.T).min(0) if zero == "min" else np.zeros(len(self.V))
        t = self.test[keep]
        a, p = attributions(self.gps, self.U[t], self.U[self.train], self.V, x0)
        return np.linalg.norm(p.T - self.pos[t], axis=1), np.abs(a)

    def shuffler(self, bins):
        """Function giving the mean error on some test bins when the activity of cells `src` is given to cells `dst`."""
        X, Xt = (self.U[bins] @ self.V.T).astype(np.float32), (self.U[self.train] @ self.V.T).astype(np.float32)
        d2, pos = sqdist(self.U[bins], self.U[self.train]).astype(np.float32), self.pos[bins]

        def err(dst=None, src=None):
            q = d2 if dst is None else d2 - 2 * (X[:, src] - X[:, dst]) @ Xt[:, dst].T  # |x| does not change
            p = np.c_[self.gps[0].predict_d2(q), self.gps[1].predict_d2(q)]
            return np.linalg.norm(p - pos, axis=1).mean()
        return err


# ---------------------------------------------------------------- monosynaptic pairs (M12)
@nb.njit(cache=False)
def _ccg(tp, ti, li, n_int, h, w, out):
    j0 = 0
    lim = (h + 0.5) * w
    for t in tp:
        while j0 < len(ti) and ti[j0] < t - lim:
            j0 += 1
        j = j0
        while j < len(ti) and ti[j] <= t + lim:
            k = int(np.floor((ti[j] - t) / w + 0.5)) + h
            if 0 <= k < out.shape[1]:
                out[li[j], k] += 1
            j += 1


def ccgs(S, pyr, ints, t0, t1, h=75, w=0.0008):
    """Cross-correlograms (pyramidal cell x interneuron x lag) of spikes between t0 and t1, 0.8 ms bins, +-60 ms."""
    ti = np.concatenate([S.spk[c] for c in ints])
    li = np.repeat(np.arange(len(ints)), [len(S.spk[c]) for c in ints])
    k = np.flatnonzero((ti >= t0) & (ti < t1))
    k = k[np.argsort(ti[k], kind="stable")]
    ti, li = ti[k], li[k]
    out = np.zeros((len(pyr), len(ints), 2 * h + 1), np.int64)
    for a, c in enumerate(pyr):
        t = S.spk[c]
        _ccg(t[(t >= t0) & (t < t1)], ti, li, len(ints), h, w, out[a])
    return out


def _poisson_p(k, mu):
    """P of a count at least as high, counting half of the observed bin's probability (bz_cch_conv.m)."""
    return 1 - stats.poisson.cdf(k - 1, mu) - 0.5 * stats.poisson.pmf(k, mu)


def connected(C, same_shank, alpha=0.01, w=0.8):
    """Pyramidal cell to interneuron connections: the peak at 0.8 to 2.8 ms exceeds the baseline from a partially hollow
    Gaussian (SD 10 ms), and the highest count there exceeds the highest at -2 to 0 ms, both Poisson, p < 0.01 (Detection
    of monosynaptic connectivity). The hollow fraction, 0.6, the reflection at the edges and the removal of the central
    bin for cells of one shank are those of buzcode (bz_cch_conv.m, bz_MonoSynConvClick.m, commit e615663), the
    implementation of the algorithm the paper cites (Stark and Abeles; English et al.)."""
    n = C.shape[2]
    c = n // 2
    sd = 10 / w
    m = int(3 * sd)
    ker = np.exp(-0.5 * (np.arange(-m, m + 1) / sd) ** 2)
    ker[m] *= 1 - 0.6
    ker /= ker.sum()
    post, pre = np.arange(c + 1, c + 4), np.arange(c - 2, c + 1)  # bins centred at 0.8, 1.6, 2.4 and -1.6, -0.8, 0 ms
    out = np.ones(C.shape[:2], np.float32)
    for shank in (False, True):
        a, b = np.nonzero(same_shank == shank)
        if not len(a):
            continue
        X = C[a, b].astype(float)
        keep = np.delete(np.arange(n), c) if shank else np.arange(n)
        Y = np.pad(X[:, keep], ((0, 0), (m, m)), mode="symmetric")
        pred = np.zeros((len(X), n))
        F = np.lib.stride_tricks.sliding_window_view(Y, 2 * m + 1, axis=1)
        pred[:, keep] = F @ ker
        p_peak = _poisson_p(X[:, post], pred[:, post]).min(1)
        ante = X[:, np.setdiff1d(pre, [c]) if shank else pre].max(1)
        p_causal = _poisson_p(X[:, post].max(1), ante)
        out[a, b] = np.maximum(p_peak, p_causal)
    return out


# ---------------------------------------------------------------- interneuron GLM (M14)
def _poisson_fit(X, y):
    b = np.zeros(X.shape[1])
    b[0] = np.log(max(y.mean(), 1e-9))
    for _ in range(50):
        mu = np.exp(np.clip(X @ b, -30, 30))
        step = np.linalg.solve((X * mu[:, None]).T @ X, X.T @ (y - mu))
        b = b + step
        if np.abs(step).max() < 1e-8:
            break
    mu = np.exp(np.clip(X @ b, -30, 30))
    dev = 2 * (np.where(y > 0, y * np.log(np.maximum(y, 1e-300) / mu), 0) - (y - mu)).sum()
    return b, dev


def glm(y, speed, z):
    """Stepwise Poisson GLM: constant, then speed if it lowers the deviance (chi-squared, p < 0.05), then z.
    Returns the percentage gain per unit of z and the p-value of adding z."""
    if y.sum() < 1:
        return np.nan, np.nan
    one = np.ones(len(y))
    b0, d0 = _poisson_fit(one[:, None], y)
    b1, d1 = _poisson_fit(np.c_[one, speed], y)
    base, d = (np.c_[one, speed], d1) if stats.chi2.sf(d0 - d1, 1) < 0.05 else (one[:, None], d0)
    b2, d2 = _poisson_fit(np.c_[base, z], y)
    return 100 * (np.exp(b2[-1]) - 1), stats.chi2.sf(d - d2, 1)


# ---------------------------------------------------------------- demixed PCA (M16)
@nb.njit(cache=False)
def frechet(a, b):
    """Discrete Frechet distance between two paths."""
    n, m = len(a), len(b)
    c = np.empty((n, m))
    for i in range(n):
        for j in range(m):
            d = np.hypot(a[i, 0] - b[j, 0], a[i, 1] - b[j, 1])
            if i and j:
                d = max(d, min(c[i - 1, j], c[i, j - 1], c[i - 1, j - 1]))
            elif i:
                d = max(d, c[i - 1, 0])
            elif j:
                d = max(d, c[0, j - 1])
            c[i, j] = d
    return c[-1, -1]


def stereotyped(paths):
    """Largest cluster of at least 5 trials, complete linkage cut at 20 cm, every fifth sample (trajectory_clustering.py)."""
    from scipy.cluster.hierarchy import fcluster, linkage
    q = [p[::5] for p in paths]
    n = len(q)
    if n < 5:
        return np.array([], int)
    D = np.array([frechet(q[i], q[j]) for i in range(n) for j in range(i + 1, n)])
    lab = fcluster(linkage(D, "complete"), 20, criterion="distance")
    size = np.bincount(lab)
    return np.flatnonzero(lab == size.argmax()) if size.max() >= 5 else np.array([], int)


NCOMP = {"s": 4, "t": 1, "r": 1, "st": 3, "sr": 2, "tr": 2, "str": 2}


def dpca(X, bins, lam=1e-5):
    """Encoders per marginalization, a port of Python/dpca.py. bins gives the s, t and r labels."""
    from itertools import combinations
    names = list(bins)
    lab = [np.unique(b, return_inverse=True)[1] for b in bins.values()]
    lev = tuple(b.max() + 1 for b in lab)
    flat = np.ravel_multi_index(lab, lev)
    N, K = X.shape[1], len(names)
    M, noise, valid = np.zeros((int(np.prod(lev)), N)), np.zeros((N, N)), 0
    for c in np.unique(flat):
        x = X[flat == c]
        M[c] = x.mean(0)
        if len(x) > 1:
            y = x - M[c]
            noise += y.T @ y / len(x)
            valid += 1
    noise = noise / valid if valid else np.eye(N)
    R = M.T.reshape((N,) + lev)
    R = R - R.mean(axis=tuple(range(1, K + 1)), keepdims=True)
    inter = {}
    for r in range(1, K + 1):
        for sub in combinations(range(K), r):
            ax = tuple(i + 1 for i in range(K) if i not in sub)
            m = np.broadcast_to(R.mean(axis=ax, keepdims=True), R.shape).copy() if ax else R.copy()
            for o in inter:
                if set(o) < set(sub):
                    m -= inter[o]
            inter[sub] = m
    F = R.reshape(N, -1)
    inv = np.linalg.pinv(F @ F.T + noise + lam * np.eye(N))
    enc = {}
    for sub, m in inter.items():
        key = "".join(names[i] for i in sub)
        U = np.linalg.svd(m.reshape(N, -1) @ F.T @ inv @ F, full_matrices=False)[0]
        enc[key] = U[:, :NCOMP[key]]
    return enc


def demixed(S, cells, end, seeds):
    """Trial and reward encoders of one session, one result per K-means seed. end = 1 takes trajectories to the second
    consumption (reading a of M16), end = 0 to the first (reading b). Returns None when fewer than 5 trials are
    stereotyped."""
    from scipy.cluster.vq import kmeans2
    ok = np.flatnonzero(np.isfinite(S.rt[:, end]))
    iv = np.c_[S.on[ok], S.rt[ok, end]]
    fr = [S.P[(S.T >= a) & (S.T <= b)] for a, b in iv]
    fr = [p[np.isfinite(p[:, 0])] for p in fr]
    k = np.flatnonzero([len(p) >= 10 for p in fr])
    ok, iv, fr = ok[k], iv[k], [fr[i] for i in k]
    st = stereotyped(fr)
    if not len(st):
        return None
    grid = np.linspace(0, 1, 100)  # the pointwise mean needs paths of one length; 100 points is a standard choice
    res = lambda p: np.c_[[np.interp(grid, np.linspace(0, 1, len(p)), p[:, q]) for q in (0, 1)]].T
    tmpl = np.mean([res(fr[i]) for i in st], 0)

    def running(iv):
        X, ts, ids = binned([S.spk[c] for c in cells], iv, DT)
        X = smooth(X, ids, 0.1 / DT) / DT
        pos, v = at(S, ts)
        m = (v > RUN) & np.isfinite(pos[:, 0])
        X = X[m].astype(float)
        return X, X - X.mean(0), pos[m], ids[m], np.linalg.norm(pos[m][:, None] - S.rew[None], axis=2).min(1)

    X, Xc, pos, ids, dist = running(iv[st])
    lin = np.linalg.norm(pos[:, None] - tmpl[None], axis=2).argmin(1).astype(float)
    t = np.minimum(ids * 8 // len(st), 7)
    r = np.searchsorted(np.quantile(dist, np.arange(1, 8) / 8), dist)
    probes = {p: running([(q[0, 0], min(q[0, 1], q[0, 0] + 240))]) for p, q in (("probe1", S.probe1), ("probe2", S.probe2))}
    R = [ripple_bins(S, q, cells) for q in (0, 1)]
    A = np.concatenate(R).astype(float)
    sd = A.std(0)
    A = np.where(sd > 0, (A - A.mean(0)) / np.where(sd > 0, sd, 1), 0)
    res = []
    for seed in seeds:
        s = kmeans2(lin[:, None], 8, seed=np.random.default_rng(seed), minit="++")[1]
        enc = dpca(X, {"s": s, "t": t, "r": r})
        e_t, e_r = enc["t"][:, 0], enc["r"][:, 0]
        e_t = e_t * np.sign(np.corrcoef(Xc @ e_t, ids)[0, 1])
        e_r = -e_r * np.sign(np.corrcoef(Xc @ e_r, dist)[0, 1])
        out = dict(n=len(st), trial=e_t, reward=e_r)
        for nm, e in (("trial", e_t), ("reward", e_r)):
            for p, (_, Y, _, _, d) in probes.items():
                y = Y @ e
                out[p, nm] = (y[d < 5].mean() if (d < 5).any() else np.nan) - (y[d > 30].mean() if (d > 30).any() else np.nan)
            y = (A @ e) ** 2
            out["energy", nm] = (y[:len(R[0])].mean(), y[len(R[0]):].mean())
        res.append(out)
    return res


# ---------------------------------------------------------------- arousal state (figs3e)
def svm_accuracy(P, lab, rng, balanced=False, n_model=100):
    """Mean test accuracy (%) of linear support vector machines, each trained on 1000 and tested on 100 random points."""
    from sklearn.svm import SVC
    acc = []
    k1, k0 = np.flatnonzero(lab), np.flatnonzero(~lab)
    if balanced and min(len(k1), len(k0)) < 550 or len(lab) < 1100:
        return np.nan
    for _ in range(n_model):
        if balanced:
            q = np.r_[rng.choice(k1, 550, replace=False), rng.choice(k0, 550, replace=False)]
            q = rng.permutation(q)
        else:
            q = rng.choice(len(lab), 1100, replace=False)
        a, b = q[:1000], q[1000:]
        if lab[a].all() or not lab[a].any():
            acc.append((lab[b] == lab[a][0]).mean())
            continue
        acc.append((SVC(kernel="linear", C=1).fit(P[a], lab[a]).predict(P[b]) == lab[b]).mean())
    return 100 * np.mean(acc)


def arousal(S, sp, seed, variants=True, n_model=100, sleep=True):
    """Accuracy for running against stationary (Probe 1) and NREM against awake (whole session), per projection."""
    out, spk = {}, [S.spk[c] for c in sp["cells"]]
    X, ts, _ = binned(spk, S.probe1, DT)
    pos, v = at(S, ts)
    data = [("run", X[np.isfinite(v)], v[np.isfinite(v)] > RUN)]
    if sleep:
        X, ts, _ = binned(spk, [(0, max(t[-1] for t in spk if len(t)))], 1.0)
        nrem, wake = in_state(S, ts, "Non-REM"), in_state(S, ts, "Awake")
        data.append(("sleep", X[nrem | wake], nrem[nrem | wake]))
    rng = np.random.default_rng(seed)
    for nm, X, lab in data:
        sd = X.std(0)
        Z = np.where(sd > 0, (X - X.mean(0)) / np.where(sd > 0, sd, 1), 0).astype(float)
        W = np.linalg.eigh(np.cov(Z.T))[1][:, ::-1][:, :5]
        P = dict(new=Z @ sp["a"]["new"][:, :5], old=Z @ sp["a"]["old"][:, :5], pca=Z @ W,
                 shuffled=Z[:, rng.permutation(Z.shape[1])] @ W)
        for k, p in P.items():
            for bal in (False, True) if variants else (False,):
                out[nm, k, bal] = svm_accuracy(p, lab, rng, bal, min(n_model, 25) if bal else n_model)
        out[nm, "share"] = 100 * lab.mean()
    return out


# ---------------------------------------------------------------- rate maps (Place cell analysis)
NB = 95  # positions run from 0.2 to 93.1 cm in the 42 files, so no position is clipped (data check of the first notebook)


def rate_maps(S, cells, iv):
    """1 cm maps of spikes and occupancy above 5 cm/s, each smoothed (4 cm FWHM) and divided; unvisited bins are NaN.
    Spikes take the position and speed of the nearest camera frame."""
    from scipy.ndimage import gaussian_filter
    on = np.zeros(len(S.T), bool)
    for a, b in iv:
        on |= (S.T >= a) & (S.T <= b)
    on &= (S.V > RUN) & np.isfinite(S.P[:, 0])
    ix = np.clip(np.nan_to_num(S.P), 0, NB - 0.001).astype(int)
    flat = ix[:, 0] * NB + ix[:, 1]
    occ = np.bincount(flat[on], minlength=NB * NB).reshape(NB, NB) * DT
    sd = 4 * SD_PER_FWHM
    so, mid = gaussian_filter(occ, sd), (S.T[1:] + S.T[:-1]) / 2
    M = np.full((len(cells), NB, NB), np.nan, np.float32)
    for q, c in enumerate(cells):
        f = np.searchsorted(mid, S.spk[c])
        f = f[on[f] & (np.abs(S.T[f] - S.spk[c]) < DT)]
        m = gaussian_filter(np.bincount(flat[f], minlength=NB * NB).reshape(NB, NB).astype(float), sd)
        M[q] = np.where(occ > 0, m / np.maximum(so, 1e-12), np.nan)
    return M


def has_field(m):
    """Peak above 0.4 Hz and more than 72 contiguous cm2 above 60% of the peak, with a bin above 80% of it."""
    from scipy.ndimage import label
    x = np.nan_to_num(m)
    pk = x.max()
    if pk <= 0.4:
        return False
    L, n = label(x > 0.6 * pk)
    return any(size > 72 and x[L == k + 1].max() > 0.8 * pk for k, size in enumerate(np.bincount(L.ravel())[1:]))


def cross_corr(A, B):
    """Correlation of every map in A with every map in B over the bins both sets have."""
    k = np.isfinite(A).all(0) & np.isfinite(B).all(0)
    a, b = A[:, k].astype(float), B[:, k].astype(float)
    a, b = a - a.mean(1, keepdims=True), b - b.mean(1, keepdims=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        a, b = a / np.linalg.norm(a, axis=1, keepdims=True), b / np.linalg.norm(b, axis=1, keepdims=True)
    return a @ b.T


def halves(iv, block=60.0):
    """The intervals cut into blocks of one minute, dealt alternately to two halves (a standard split)."""
    b = [(t, min(t + block, e)) for s, e in iv for t in np.arange(s, e, block)]
    return b[::2], b[1::2]


def split_half(S, cells):
    """Control for remapping: the measures of figs3fh between halves of Probe 1 and between halves of the two probes,
    all from half the data. Rows are cells; a field in each map, and the map correlation with its chance level."""
    (a, b), (c, d) = halves(S.probe1[1:]), halves(S.probe2[1:])
    M = {k: rate_maps(S, cells, iv) for k, iv in dict(p1a=a, p1b=b, p2a=c, p2b=d).items()}
    out = {k: np.array([has_field(m) for m in x]) for k, x in M.items()}
    for x, y in (("p1a", "p1b"), ("p2a", "p2b"), ("p1a", "p2a"), ("p1b", "p2b")):
        C = cross_corr(M[x], M[y])
        out[x, y] = np.diag(C).copy(), np.nanpercentile(C[~np.eye(len(C), dtype=bool)], 95)
    return out


def place(S, sp, Z_learn):
    """Remapping, similarity of the Learning map to the probes' maps, and tuning similarity of high-weight pairs."""
    cells = np.flatnonzero(S.pyr)
    M = [rate_maps(S, cells, iv) for iv in (S.probe1[1:], S.trials, S.probe2[1:])]
    F = np.array([[has_field(m) for m in x] for x in M])
    out = dict(field=F, region=S.region[cells])
    C = cross_corr(M[0], M[2])
    off = C[~np.eye(len(C), dtype=bool)]
    out["r12"], out["chance95"] = np.diag(C).copy(), np.nanpercentile(off, 95)
    c1, c2 = cross_corr(M[1], M[0]), cross_corr(M[1], M[2])
    out["rL1"], out["rL2"] = np.diag(c1).copy(), np.diag(c2).copy()
    any_f = F.any(0)
    k = np.isfinite(np.array(M)[:, any_f]).all((0, 1))
    Q = [x[any_f][:, k].astype(float) for x in M]
    zc = lambda a: (a - a.mean(0)) / np.maximum(a.std(0), 1e-12)
    out["pv"] = [float((zc(Q[1]) * zc(Q[q])).mean(0).mean()) for q in (0, 2)]
    # tuning similarity of cells with high weights on one component (figs5b)
    pos = {c: q for q, c in enumerate(cells)}
    sel = np.array([pos[c] for c in sp["cells"]])
    R = cross_corr(M[1][sel], M[1][sel])
    i, j = np.triu_indices(len(sel), 1)
    out["sim"] = R[i, j].astype(np.float32)
    d = sp["a"]["d"]
    W = np.linalg.eigh(np.cov(Z_learn.T))[1][:, ::-1][:, :d]
    for nm, V in (("pca", W), ("new", sp["a"]["new"]), ("old", sp["a"]["old"])):
        h1, h2 = np.zeros((len(sel),) * 2, bool), np.zeros((len(sel),) * 2, bool)
        for w in V.T:
            q = np.abs(w) >= np.quantile(np.abs(w), 0.9)
            h1 |= np.outer(q, q)
            for s in (1, -1):
                q = s * (w - w.mean()) > 2 * w.std()
                h2 |= np.outer(q, q)
        out["high", nm, "a"], out["high", nm, "b"] = h1[i, j], h2[i, j]
    return out


# ---------------------------------------------------------------- connectivity and modulation of one session
def in_ripples(S, t):
    k = np.clip(np.searchsorted(S.rip[:, 0], t, "right") - 1, 0, None)
    return (t >= S.rip[k, 0]) & (t <= S.rip[k, 1])


def connectivity(S, checks=False):
    """Connections under both readings of M12: (a) spikes before the end of Probe 2, without the light pulses that
    follow it; (b) the whole recording. Rows are pyramidal cells, columns interneurons; a pair is connected when the
    value, the larger p of the two tests, is below 0.01."""
    p, i = np.flatnonzero(S.pyr), np.flatnonzero(S.int)
    end = S.sub_iv[2, 1]
    A = ccgs(S, p, i, -1, end)
    B = A + ccgs(S, p, i, end, np.inf)
    same = S.shank[p][:, None] == S.shank[i][None]
    out = dict(a=connected(A, same), b=connected(B, same))
    if checks:
        # the test on the mirrored correlograms (interneuron before pyramidal cell), and without the spikes in ripples
        out["mirror"], out["same"] = connected(A[:, :, ::-1], same), same
        keep = S.spk
        S.spk = [t[~in_ripples(S, t)] for t in keep]
        out["no_ripples"] = connected(ccgs(S, p, i, -1, end), same)
        S.spk = keep
        out["spikes"] = np.array([len(S.spk[c]) for c in i])
    return out


def modulation(S, sp):
    """Gain (% per unit z) and p of every interneuron, readings (a) Learning and (b) Probe 1, Learning and Probe 2."""
    Z, seg, ts, pos, v = running_activity(S, sp["cells"])
    z = expression(Z, sp["a"])
    iv = np.r_[S.probe1[:1], S.trials, S.probe2[:1]]
    Y, t2, _ = binned([S.spk[c] for c in np.flatnonzero(S.int)], iv, DT)
    Y = Y[np.isin(t2, ts)].astype(float)
    L = seg == 1
    return dict(a=np.array([glm(y[L], v[L], z[L]) for y in Y.T]), b=np.array([glm(y, v, z) for y in Y.T]))


def salt(sp, on, window=0.010):
    """SALT: first-spike latencies in the 10 ms after light against windows before it (Detecting light-responsive
    neurons). 46 baseline windows from 100 to 10 ms before the pulse, 1 ms bins; P is the share of baseline pairs at
    least as far apart (Jensen-Shannon) as the median distance of the light window from them. Windows and bins are
    standard choices; the paper gives neither."""
    off = np.r_[0.0, -0.1 + 0.002 * np.arange(46)]
    H = np.zeros((len(off), 11))
    for q, o in enumerate(off):
        k = np.searchsorted(sp, on + o)
        d = np.where(k < len(sp), sp[np.minimum(k, len(sp) - 1)] - on - o, np.inf)
        H[q] = np.bincount(np.where(d < window, (d * 1000).clip(0, 9), 10).astype(int), minlength=11) / len(on)
    ent = lambda x: -np.where(x > 0, x * np.log2(np.maximum(x, 1e-300)), 0).sum(-1)
    e = ent(H)
    J = ent((H[:, None] + H[None]) / 2) - (e[:, None] + e[None]) / 2
    i, j = np.triu_indices(46, 1)
    return (J[1:, 1:][i, j] >= np.median(J[0, 1:])).mean()


def fidelity(sp, on):
    """Largest of the two Poisson P values on the 1 ms histogram around light: the highest of the 10 bins after light
    against a hollow Gaussian baseline (SD 15 ms), and against the highest of the 10 bins before it. The bin and the
    hollow fraction are those of the connection test, a standard choice."""
    lags = np.concatenate([sp[a:b] - t for a, b, t in zip(np.searchsorted(sp, on - 0.09), np.searchsorted(sp, on + 0.09), on)])
    h = np.histogram(lags, np.arange(-90, 91) / 1000)[0].astype(float)
    g = np.exp(-0.5 * (np.arange(-45, 46) / 15) ** 2)
    g[45] *= 0.4
    base = np.convolve(np.pad(h, 45, mode="symmetric"), g / g.sum(), "valid")
    return max(_poisson_p(h[90:100], base[90:100]).min(), _poisson_p(h[90:100].max(), h[80:90].max()))


def light(S):
    """For each pyramidal cell and light source: whether it passes both tests of light responsiveness (P < 0.001; the
    fidelity test Bonferroni corrected for 10 bins), whether the source's name holds the cell's shank, and the firing in
    the 10 ms after light and the 50 ms before it (Hz). For the source that drives the cell most, the median, SD and
    interquartile range (ms) of the first spikes within 20 ms of light, and their number."""
    if S.pulses is None or not S.tag.any() or S.pulses[2] is None:
        return None
    t, _, led = S.pulses
    names = sorted(set(led))
    p = np.flatnonzero(S.pyr)
    out = dict(names=names, own=np.array([[f"S{S.shank[c]}" in n.split("_") for n in names] for c in p]),
               ok=np.zeros((len(p), len(names)), bool), rate=np.zeros((len(p), len(names), 2)), lat=np.full((len(p), 4), np.nan))
    for q, c in enumerate(p):
        sp = S.spk[c]
        if len(sp) < 2:
            continue
        for w, n in enumerate(names):
            on = np.sort(t[led == n])
            cnt = lambda a, b: (np.searchsorted(sp, on + b) - np.searchsorted(sp, on + a)).sum() / len(on) / (b - a)
            out["rate"][q, w] = cnt(0, 0.01), cnt(-0.05, 0)
            out["ok"][q, w] = salt(sp, on) < 0.001 and fidelity(sp, on) < 0.001 / 10
        on = np.sort(t[led == names[np.argmax(out["rate"][q, :, 0] - out["rate"][q, :, 1])]])
        k = np.searchsorted(sp, on)
        d = 1000 * (sp[k[k < len(sp)]] - on[k < len(sp)])
        d = d[d < 20]
        out["lat"][q, 3] = len(d)
        if len(d) > 1:
            out["lat"][q, :3] = np.median(d), d.std(), np.subtract(*np.percentile(d, [75, 25]))
    return out


def clock_check(S):
    """Whether the streams share a clock: firing in ripples against 100 to 200 ms either side; position decoded from
    spikes in Learning with the position shifted in time (cross-validated R2 of a ridge regression); the distance of the
    animal to the baited well at the two consumptions."""
    c = np.flatnonzero(S.pyr)
    al = np.sort(np.concatenate([S.spk[k] for k in c]))
    cnt = lambda a, b: (np.searchsorted(al, b) - np.searchsorted(al, a)).sum() / (b - a).sum()
    a, b = S.rip[:, 0], S.rip[:, 1]
    gain = cnt(a, b) / ((cnt(a - 0.2, a - 0.1) + cnt(b + 0.1, b + 0.2)) / 2)
    X, ts, ids = binned([S.spk[k] for k in c], S.trials, DT)
    X = smooth(X, ids, 0.1 / DT).astype(float)
    m = np.interp(ts, S.T, S.V) > RUN
    X, ts, ids = X[m] - X[m].mean(0), ts[m], ids[m]
    r2 = {}
    folds = ids % 5
    for lag in (-10, -5, -1, -0.5, 0, 0.5, 1, 5, 10):
        y = at(S, ts + lag)[0]
        ok = np.isfinite(y).all(1)
        num = den = 0
        for f in range(5):
            a, b = ok & (folds != f), ok & (folds == f)
            G = X[a].T @ X[a]
            w = np.linalg.solve(G + 0.1 * np.trace(G) / len(G) * np.eye(len(G)), X[a].T @ (y[a] - y[a].mean(0)))
            num += ((X[b] @ w + y[a].mean(0) - y[b]) ** 2).sum()
            den += ((y[b] - y[a].mean(0)) ** 2).sum()
        r2[lag] = 1 - num / den
    k = S.ro > 0
    xy = np.stack([np.interp(S.rt, S.T, S.P[:, q]) for q in (0, 1)], -1)
    d = np.linalg.norm(xy[k] - S.rew[S.ro[k] - 1], axis=1)
    i0, i1 = np.searchsorted(S.T, S.probe1[0])
    x = np.full(i1 - i0, np.nan)
    P = S.P[i0:i1]
    x[15:-15] = np.hypot(*(P[30:] - P[:-30]).T) / 30 / DT
    lag = {}
    for q in range(-30, 31, 3):   # stored speed against centred speed, shifted by q frames
        y = S.V[np.clip(np.arange(i0, i1) + q, 0, len(S.V) - 1)]
        ok = np.isfinite(x) & np.isfinite(y)
        lag[q] = np.corrcoef(x[ok], y[ok])[0, 1]
    return dict(ripple_gain=gain, r2=r2, well=np.nanmedian(d), speed_lag=lag)


# ---------------------------------------------------------------- one session, first notebook
def running_activity(S, cells):
    """Smoothed activity (100 ms FWHM) in running bins of the first interval of Probe 1, the trials and the first
    interval of Probe 2, z-scored over the three together (get_projDiff.m)."""
    iv = np.r_[S.probe1[:1], S.trials, S.probe2[:1]]
    X, ts, ids = binned([S.spk[c] for c in cells], iv, DT)
    X = smooth(X, ids, 0.1 * SD_PER_FWHM / DT)
    pos, v = at(S, ts)
    m = (v >= RUN) & np.isfinite(pos).all(1)
    Z = X[m].astype(float)
    sd = Z.std(0, ddof=1)
    Z = np.where(sd > 0, (Z - Z.mean(0)) / np.where(sd > 0, sd, 1), 0)
    seg = np.where(ids[m] == 0, 0, np.where(ids[m] == len(S.trials) + 1, 2, 1))
    return Z, seg, ts[m], pos[m], v[m]


def tables(S, sps):
    """Per running bin: segment, trial, distances (M7) and one column of z for each subspace pair in sps."""
    Z, seg, ts, pos, v = running_activity(S, sps[0][0]["cells"])
    z = np.array([expression(Z, sp[rule]) for sp, rule in sps], np.float32).T
    L = seg == 1
    tr, d = learning_table(S, ts[L], pos[L])
    near = np.linalg.norm(pos[:, None] - S.rew[None], axis=2).min(1)
    start = np.array([S.probe1[0, 0], 0, S.probe2[0, 0]])[seg]
    return dict(seg=seg, t=ts - start, near=near, z=z, trial=tr, dist=d), Z[L]


def session_one(asset, seeds):
    """Everything the first notebook needs from one session. seeds: dict of claim seeds (lists of five)."""
    import time
    t0 = time.time()
    S = load(asset)
    out = dict(id=S.id, mouse=S.sub, units=S.all_units, region=S.region, pyr=S.pyr, int=S.int, tag=S.tag, long=S.long,
               n_int_tag=int((S.tag_any & S.int).sum()), rew=S.rew, unsorted=S.unsorted, n_trials=len(S.trials),
               n_done=int(S.done.sum()), pulses=S.pulses is not None, has_tag=S.has_tag, has_long=S.has_long)
    out["beh"] = behaviour(S)
    out["explore"] = [explore_time(S, S.rew, p) for p in (0, 1)]
    m = (S.T >= S.probe1[0, 0]) & (S.T < S.probe1[0, 0] + 240) & (S.V > RUN)
    out["probe1_xy"] = S.P[m]
    cells = np.flatnonzero(S.pyr)
    i, j, sbd, reg = pair_index(S, cells)
    rate = np.array([len(S.spk[c]) for c in cells]) / S.T[-1]
    lg = S.long[cells]
    out["pairs"] = dict(i=i.astype(np.int16), j=j.astype(np.int16), sbd=sbd, reg=reg, gm=np.sqrt(rate[i] * rate[j]), long=lg[i] | lg[j],
                        run=running_correlations(S, cells, i, j, np.r_[0.1, FWHMS]) if len(i) else np.zeros((0, 31)))
    out["pairs"]["rip"], out["n_rip"] = ripple_correlations(S, cells, i, j) if len(i) else (np.zeros((0, 4)), None)
    sps = [subspaces(S, s) for s in seeds["fig3a-new-old-subspaces"]]
    out["spaces"] = [{k: ({q: sp[k][q] for q in ("d", "forced", "n_new", "n_old")} if k in "ab" else sp[k])
                   for k in ("a", "b", "n", "bins", "dropped", "both_b", "ratio", "sig1", "sig2", "v1", "v2")} for sp in sps]
    out["tab"], ZL = tables(S, [(sp, "a") for sp in sps] + [(sps[0], "b")])
    out["time_a"] = time.time() - t0
    out["place"] = place(S, sps[0], ZL)
    # the other four seeds use 25 classifiers each, to save time
    out["svm"] = [arousal(S, sp, s, variants=q == 0, n_model=100 if q == 0 else 25) for q, (sp, s) in
                  enumerate(zip(sps, seeds["figs3e-no-arousal-information"]))]
    out["clock"] = clock_check(S)
    out["light"] = light(S)
    out["split"] = split_half(S, cells)
    out["conn"] = connectivity(S, checks=True)
    out["xy"] = np.r_[np.nanmin(S.P, 0), np.nanmax(S.P, 0)]
    out["glm"] = [modulation(S, sp) for sp in sps]
    dp, q = [], np.isin(cells, sps[0]["cells"])
    for e in (1, 0):
        res = demixed(S, cells, e, seeds["figs4ij-reward-component-probe2"])
        for r, s in zip(res or [], seeds["figs4k-reward-component-overlap"]):
            g = np.random.default_rng(s)
            for nm in ("trial", "reward"):
                u = r[nm][q] / np.linalg.norm(r[nm][q])
                ov = lambda x: [np.linalg.norm(sps[0]["a"][k].T @ x) for k in ("new", "old")]
                r["overlap", nm] = ov(u)
                for ref in ("shuffle", "random"):
                    ch = []
                    for _ in range(500):
                        x = g.permutation(u) if ref == "shuffle" else g.standard_normal(len(u))
                        ch.append(ov(x / np.linalg.norm(x)))
                    r["chance", ref, nm] = np.mean(ch, 0)
        dp.append(res)
    out["dpca"] = dp
    # variant with speed from the positions, which the stored speed lags
    S.V = np.nan_to_num(centred_speed(S))
    out["glm_c"] = [modulation(S, sp) for sp in sps]
    out["probe1_xy_c"] = S.P[(S.T >= S.probe1[0, 0]) & (S.T < S.probe1[0, 0] + 240) & (S.V > RUN)]
    out["beh_c"], out["explore_c"] = behaviour(S), [explore_time(S, S.rew, p) for p in (0, 1)]
    out["tab_c"], _ = tables(S, [(sps[0], "a")])
    out["run_c"] = running_correlations(S, cells, i, j, [0.1]) if len(i) else np.zeros((0, 1))
    out["time"] = time.time() - t0
    return out


# ---------------------------------------------------------------- one session, second notebook
EPOCHS = ((0, 15), (14, 30))  # early trials 1-15 and late trials 15-30, as in Figure 4B


def speed_variants(asset, seeds):
    """The parts of both notebooks that rest on the running threshold and were run on the stored speed only, with speed
    from the positions: rate maps, arousal classifiers for running, demixed PCA, decoders, weights and shuffles."""
    S = load(asset)
    S.V = np.nan_to_num(centred_speed(S))
    sp = subspaces(S, seeds["fig3a-new-old-subspaces"][0])
    ZL = tables(S, [(sp, "a")])[1]
    out = session_two(asset, seeds, S, sp)
    out["place"], cells = place(S, sp, ZL), np.flatnonzero(S.pyr)
    out["svm"] = arousal(S, sp, seeds["figs3e-no-arousal-information"][0], variants=False, sleep=False)
    out["dpca"] = []
    q = np.isin(cells, sp["cells"])
    for e in (1, 0):
        res = demixed(S, cells, e, seeds["figs4ij-reward-component-probe2"][:1])
        if res:
            r, g = res[0], np.random.default_rng(seeds["figs4k-reward-component-overlap"][0])
            u = r["reward"][q] / np.linalg.norm(r["reward"][q])
            ov = lambda x: np.array([np.linalg.norm(sp["a"][k].T @ x) for k in ("new", "old")])
            r["over_chance"] = ov(u) - np.mean([ov(g.permutation(u)) for _ in range(500)], 0)
        out["dpca"].append(res[0] if res else None)
    return out


def session_two(asset, seeds, S=None, sp=None):
    """Decoders, importance weights and shuffles of one session (figures 5, 6, S5A, S6 and S7D). The subspaces are those
    of the first notebook's claim seed; the five seeds vary the decoder's random draws."""
    import time
    t0 = time.time()
    S = S or load(asset)
    sp = sp or subspaces(S, seeds["fig3a-new-old-subspaces"][0])
    tab, Z = tables(S, [(sp, "a")])
    z, tr, dist = tab["z"][tab["seg"] == 1, 0].astype(float), tab["trial"], tab["dist"]
    sd = Z.std(0, ddof=1)
    Z = np.where(sd > 0, (Z - Z.mean(0)) / np.where(sd > 0, sd, 1), 0)  # z-scored within Learning (decodePos_gpr_hpc.m)
    pos = running_activity(S, sp["cells"])[3][tab["seg"] == 1]
    cells = sp["cells"]
    i, j, sbd, reg = pair_index(S, cells)
    opto = S.sub != NO_OPSIN
    among = np.flatnonzero(np.isin(np.flatnonzero(S.pyr), cells))   # the cells' places among all pyramidal cells
    out = dict(id=S.id, mouse=S.sub, d=sp["a"]["d"], n_bins=len(Z), sbd=sbd, reg=reg, i=among[i].astype(np.int16),
               j=among[j].astype(np.int16), light=light(S), tag=S.tag[S.pyr], long_cell=S.long[S.pyr], has_long=S.has_long, long=S.long[cells][i] | S.long[cells][j],
               load=[np.abs(sp["a"][k][S.tag[cells]]).ravel() if opto else np.zeros(0) for k in ("new", "old")],
               load_dbd=[np.abs(sp["a"][k][~S.tag[cells]]).ravel() if opto else np.zeros(0) for k in ("new", "old")],
               seeds=[])
    # convergence on positively modulated interneurons, for figs7d
    con, mod = connectivity(S)["a"][np.isin(np.flatnonzero(S.pyr), cells)], modulation(S, sp)["a"]
    ii, jj = np.triu_indices(len(cells), 1)
    jac = []
    for alpha in (0.01, 0.0001):  # the Methods' threshold and a stricter variant
        P = (con[:, (mod[:, 1] < 0.05) & (mod[:, 0] > 0)] < alpha).astype(float)
        inter, deg = P @ P.T, P.sum(1)
        uni = deg[:, None] + deg[None] - inter
        jac.append(np.where(uni > 0, inter / np.maximum(uni, 1), np.nan)[ii, jj].astype(np.float32))
    t = S.tag[cells].astype(int) if opto else np.zeros(len(cells), int)
    r = (S.region[cells] == "CA3").astype(int)
    out["all"] = dict(jac=jac[0], jac_strict=jac[1],
                      reg=(r[ii] + r[jj]).astype(np.int8), ntag=(t[ii] + t[jj]).astype(np.int8), cc=[], cc0=[])
    pca = np.linalg.eigh(np.cov(Z.T))[1][:, ::-1][:, :sp["a"]["d"]]
    for q, seed in enumerate(seeds["fig5c-new-decoder-near-reward"]):
        rng = np.random.default_rng(seed)
        p = rng.permutation(len(Z))
        n_tr = min(5000, len(Z) // 2)
        train, test = np.sort(p[:n_tr]), np.sort(p[n_tr:])
        o = dict(n_test=len(test), n_train=len(train))
        D = {k: Decoder(Z, V, pos, train, test, rng) for k, V in (("new", sp["a"]["new"]), ("old", sp["a"]["old"]), ("pca", pca))}
        (e_new, A_new), (e_old, A_old), e_pca = D["new"].attribute(), D["old"].attribute(), D["pca"].error()
        o["converged"] = [g.converged for k in D for g in D[k].gps]
        err = dict(new=e_new, old=e_old, pca=e_pca)
        o["err"] = {k: v.mean() for k, v in err.items()}
        o["chance"] = np.linalg.norm(pos[test] - pos[train].mean(0), axis=1).mean()
        zt, tt = z[test], tr[test]
        for rd in ("a", "b", "a_animal"):
            dd = dist[rd][test]
            bn = np.digitize(dd, DIST_EDGES) - 1
            o["near", rd] = {k: (v[dd < 5].mean() if (dd < 5).any() else np.nan, v[dd > 30].mean() if (dd > 30).any() else np.nan)
                             for k, v in err.items()}
            if rd != "a_animal":
                o["map", rd] = {k: np.array([[v[(bn == a) & (tt == b)].mean() if ((bn == a) & (tt == b)).any() else np.nan
                                              for b in range(30)] for a in range(6)]) for k, v in err.items() if k != "pca"}
        hi, lo = zt >= np.percentile(zt, 90), zt <= np.percentile(zt, 10)
        o["cc"] = np.c_[corr_pairs(A_new[hi], i, j), corr_pairs(A_new, i, j), corr_pairs(A_old[lo], i, j), corr_pairs(A_old, i, j)]
        out["all"]["cc"].append(corr_pairs(A_new[hi], ii, jj).astype(np.float32))
        # variant, baseline of numerical zero, in the same deciles
        A0, B0 = D["new"].attribute("mean", hi)[1], D["old"].attribute("mean", lo)[1]
        o["cc0"] = np.c_[corr_pairs(A0, i, j), corr_pairs(B0, i, j)]
        out["all"]["cc0"].append(corr_pairs(A0, ii, jj).astype(np.float32))
        # by distance and trial (fig6b): samples in the new-subspace decile (0) or all test bins (1)
        G = np.full((len(i), 3, 2, 6, 2), np.nan, np.float32)   # third: the decile with a baseline of numerical zero
        o["grid_bins"] = np.zeros((2, 2, 6, 2), int)
        for si, (A, mk) in enumerate(((A_new, hi), (A_new, np.ones(len(zt), bool)), (A0, hi))):
            for ri, rd in enumerate("ab"):
                bn = np.digitize(dist[rd][test], DIST_EDGES) - 1
                for b in range(6):
                    for ei, (e0, e1) in enumerate(EPOCHS):
                        m = mk & (bn == b) & (tt >= e0) & (tt < e1)
                        if si < 2:
                            o["grid_bins"][si, ri, b, ei] = m.sum()
                        if m.sum() >= 20 and len(i):
                            G[:, si, ri, b, ei] = corr_pairs(A[m] if si < 2 else A[m[hi]], i, j)
        o["grid"] = G
        if q == 0:
            bn = np.digitize(dist["b"][test], DIST_EDGES) - 1
            H = np.full((2, 26, 6), np.nan)
            for k0 in range(26):
                for b in range(6):
                    m = (bn == b) & (tt >= k0) & (tt < k0 + 5)
                    if m.sum() >= 20 and len(i):
                        x = corr_pairs(A_new[m], i, j)
                        H[:, k0, b] = np.nanmean(x[sbd]) if sbd.any() else np.nan, np.nanmean(x[~sbd])
            out["slide"] = H
            Xn, Xo = D["new"].U[test] @ sp["a"]["new"].T, D["old"].U[test] @ sp["a"]["old"].T
            out["cc_rec"] = np.c_[corr_pairs(Xn[hi], i, j), corr_pairs(Xo[lo], i, j)]
        # identity shuffles (figs6e, figs6fg), on 500 random test bins to save time
        o["shuf"], o["grow"] = {}, {}
        if opto:
            g = np.random.default_rng(seeds["figs6e-shuffle-error"][q])
            f = D["new"].shuffler(np.sort(g.choice(test, min(500, len(test)), replace=False)))
            o["base"] = f()
            for rg in (0, 1):
                T = np.flatnonzero((t == 1) & (r == rg))
                if len(T) < 2:
                    continue
                pools = dict(sbd=T, a=np.flatnonzero((t == 0) & (r == rg)), b=np.flatnonzero(t == 0))
                for k, pool in pools.items():
                    v = []
                    if len(pool) >= len(T):
                        for _ in range(100 if q == 0 else 30):  # fewer for the further seeds, to save time
                            x = pool if k == "sbd" else g.choice(pool, len(T), replace=False)
                            v.append(f(x, g.permutation(x)))
                    o["shuf"][rg, k] = np.mean(v) if v else np.nan
            g = np.random.default_rng(seeds["figs6fg-error-growth"][q])
            for rg in (0, 1):
                T = np.flatnonzero((t == 1) & (r == rg))
                o["grow"][rg] = []
                for n in range(2, len(T) + 1):
                    v = []
                    for _ in range(10 if q == 0 else 5):
                        x = g.choice(T, n, replace=False)
                        v.append(f(x, g.permutation(x)))
                    o["grow"][rg].append((n, np.mean(v)))
        out["seeds"].append(o)
    out["time"] = time.time() - t0
    return out


# ---------------------------------------------------------------- the alternation task (figs4d, figs4e)
ALT_DANDISET, ALT_VERSION = "000552", "0.261113.1035"  # the data of Huszar et al. (2022), also at zenodo 14248902


def alternation_sessions():
    """(session, asset id) of the processed files of dandiset 000552."""
    url = f"{API}/dandisets/{ALT_DANDISET}/versions/{ALT_VERSION}/assets/?page_size=300"
    res = json.load(urllib.request.urlopen(url))["results"]
    return sorted((a["path"].split("_ses-")[1].split("_")[0], a["asset_id"]) for a in res if "behavior" in a["path"])


def alternation(asset, seeds):
    """Subspace expression in one alternation session: mean z per trial and near and far from the upcoming reward.
    Returns a dict with the reason when the session cannot be used. Rest 1 and Rest 2 are the home cage periods just
    before and after the first sub-session of the alternation task in the familiar maze."""
    import time
    t0 = time.time()
    f = open_nwb(asset)
    S = Session()
    S.id = f["general/session_id"][()].decode()
    out = dict(id=S.id, mouse=f["general/subject/subject_id"][()].decode(), why=None)
    b = f["processing/behavior"]
    if "SubjectPosition" not in b:
        return dict(out, why="no maze")
    e = f["intervals/epochs"]
    task, env, e0, e1 = _s(e["task"][:]), _s(e["environment"][:]), e["start_time"][:], e["stop_time"][:]
    o = np.argsort(e0)
    task, env, e0, e1 = task[o], env[o], e0[o], e1[o]
    k = np.flatnonzero((task == "alternation") & np.isin(env, ["figure-8 maze", "tmaze_familiar"]))
    if not len(k):
        return dict(out, why="no alternation in the familiar maze")
    k = k[0]
    # the home cage periods are the epochs beside the maze, or, where none is listed, the time not in any epoch; the
    # one after the maze ends at the first light pulses
    listed = [k > 0 and env[k - 1] == "none", k < len(e0) - 1 and env[k + 1] == "none"]
    pulses = f["intervals/OptogeneticPulsePeriods/start_time"][:]
    last = f["processing/ecephys/Ripples/stop_time"][-1]
    before = (e0[k - 1], e1[k - 1]) if listed[0] else (e1[k - 1] if k else 0.0, e0[k])
    after = (e0[k + 1], e1[k + 1]) if listed[1] else (e1[k], e0[k + 1] if k < len(e0) - 1 else last)
    after = (after[0], min([after[1], *pulses[pulses > after[0]]]))
    u = f["units"]
    keep = np.flatnonzero(_s(u["putative_cell_type"][:]) == "Pyramidal Cell")
    st, ix = u["spike_times"][:], np.r_[0, u["spike_times_index"][:].astype(np.int64)]
    S.spk = [np.sort(st[ix[c]:ix[c + 1]]) for c in keep]
    S.pyr = np.ones(len(keep), bool)
    S.rest = [before, after]
    R = f["processing/ecephys/Ripples"]
    S.rip = np.c_[R["start_time"][:], R["stop_time"][:], R["peaks"][:]]
    n_rip = [int(((S.rip[:, 2] >= x) & (S.rip[:, 2] <= y)).sum()) for x, y in S.rest]
    out.update(cells=len(keep), listed=listed, ripples=n_rip, rest_min=[(y - x) / 60 for x, y in S.rest])
    if min(n_rip) < 100:   # the author's own floor for a stable correlation matrix; it leaves out one session
        return dict(out, why="fewer than 100 ripples in a rest")
    cat = lambda g: (lambda q: (np.concatenate([x["timestamps"][:] for x in q]), np.concatenate([x["data"][:] for x in q])))(
        [x for x in g.values() if x["timestamps"][0] < e1[k] and x["timestamps"][-1] > e0[k]])
    S.T, S.P = cat(b["SubjectPosition"])
    tl, lin = cat(b["LinearizedPosition"])
    S.V = centred_speed(S)
    t = f["intervals/trials"]
    a, z1 = t["start_time"][:], t["stop_time"][:]
    q = (a >= e0[k] - 1) & (z1 <= e1[k] + 1)
    iv, rw = np.c_[a, z1][q], np.sort(b["RewardEvents/timestamp"][:])
    f.close()
    try:
        sps = [subspaces(S, s) for s in seeds]
    except (np.linalg.LinAlgError, IndexError):
        return dict(out, why="too few cells for the subspaces")
    if sps[0]["n"] < 10:
        return dict(out, why="fewer than 10 cells with 5 spikes in the ripples of both rests")
    cells = sps[0]["cells"]
    X, ts, ids = binned([S.spk[c] for c in cells], iv, DT)
    X = smooth(X, ids, 0.1 * SD_PER_FWHM / DT)
    pos, v = at(S, ts)
    m = (v >= RUN) & np.isfinite(pos).all(1)
    Z, ts, ids, pos = X[m].astype(float), ts[m], ids[m], pos[m]
    sd = Z.std(0, ddof=1)
    Z = np.where(sd > 0, (Z - Z.mean(0)) / np.where(sd > 0, sd, 1), 0)
    r = np.array([next((x for x in rw if c <= x <= d), np.nan) for c, d in iv])   # reward event of each trial
    ahead = ts <= r[ids]
    lr = np.interp(r, tl, lin)
    along = np.where(ahead, np.abs(lr[ids] - np.interp(ts, tl, lin)), np.nan)
    pr = np.c_[np.interp(r, S.T, S.P[:, 0]), np.interp(r, S.T, S.P[:, 1])]
    plane = np.where(ahead, np.linalg.norm(pos - pr[ids], axis=1), np.nan)
    mean = lambda x: x.mean() if len(x) else np.nan
    out.update(trials=len(iv), rewards=int(np.isfinite(r).sum()), bins=len(ts), lin_range=[float(lin.min()), float(lin.max())],
               xy_range=np.r_[np.nanmin(S.P, 0), np.nanmax(S.P, 0)].round(0).tolist(), d=[s["a"]["d"] for s in sps],
               forced=[s["a"]["forced"] for s in sps], z=[], near=[])
    for s in sps:
        z = expression(Z, s["a"])
        out["z"].append(np.array([mean(z[ids == j]) for j in range(len(iv))]))
        out["near"].append({k: (mean(z[x < 5]), mean(z[x > 30])) for k, x in (("along", along), ("plane", plane))})
    return dict(out, time=time.time() - t0)
