"""Loading and measures for CRCNS pvc-5 (Chu, Chien & Hung 2014), version `unversioned`.

The data set holds one monkey, M1: pairwise tables (similarities, distance, correlogram heights and
significance) for the 2278 pairs of 68 units, and the sorted spikes of one 15 min block.

Where the parameters come from. "2.4.3" and the like are sections of the paper; "O1" to "O6" are the open
details listed in the header of claims/chu-2014.yaml.
- CCH: 1 ms bins centred on -50 to 50 ms, coincidences / sqrt(N1 N2) (2.4.3).
- Jitter: 50 ms, 2020 jitters, threshold the per-bin maximum, strength the peak of CCH minus the per-bin median
  (2.4.3). How spikes are jittered is open (O6), and every reading is a parameter.
- Cell cross-validation: half of the cells train, pairs among the others test. Pair cross-validation: 70% of
  the pairs train (2.4.10). 200 splits for explained variance, 20 for tests (O2).
- Explained variance: Eq. 6 on held-out pairs. For strength the prediction is exp of the sum (2.4.8).
- Shuffling: 2.4.11.
Assumptions and standard choices are named in the functions that make them.
"""
import hashlib
import io
import urllib.request
import zipfile
import zlib

import fsspec
import numba as nb
import numpy as np
import scipy.io as sio
from scipy import stats

DATASET, VERSION = "pvc-5", "unversioned"
URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/crcns-pvc5.zip"
CHECKSUMS = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-5/checksums.md5"
ROOT = "crcns-pvc5/"
FACTORS = ["OD", "SF/phase/ori", "STRF", "color", "H distance"]     # x1 to x5
N_UNITS = 68


def rng_for(claim, offset=0):
    """The claim's generator (docs/protocol.md): crc32 of "<paper>/<claim>", plus an offset."""
    return np.random.default_rng(zlib.crc32(f"chu-2014/{claim}".encode()) + offset)


SEEDS = (0, 1000, 2000, 3000, 4000)


# --- loading --------------------------------------------------------------------------------------
def open_zip():
    return zipfile.ZipFile(fsspec.open(URL, block_size=2**20).open())


def md5_of_zip():
    """MD5 of the whole archive, streamed and not kept, to compare with the published checksums.md5."""
    h = hashlib.md5()
    with urllib.request.urlopen(URL) as r:
        while block := r.read(2**20):
            h.update(block)
    return h.hexdigest()


def load_pairs(z):
    """Every variable of the M1_*.mat files, as flat float arrays of 2278 pairs."""
    out = {}
    for name in ("M1_CCG", "M1_ODsimi", "M1_SF_phase_Ori_simi", "M1_STRFsimi", "M1_Colorsimi", "M1_distance"):
        for k, v in sio.loadmat(io.BytesIO(z.read(f"{ROOT}{name}.mat"))).items():
            if not k.startswith("_"):
                out[k] = v.ravel().astype(float)
    return out


def load_spikes(z):
    """{channel: {cluster: spike times in ms}} of rawSpikeTime, and {channel: sampling rate in the file}."""
    spikes, rate = {}, {}
    for name in z.namelist():
        if name.startswith(ROOT + "rawSpikeTime/times_"):
            m = sio.loadmat(io.BytesIO(z.read(name)), variable_names=["cluster_class", "par"])
            c, ch = m["cluster_class"], int(name.split("_ch")[1][:-4])
            spikes[ch] = {int(k): c[c[:, 0] == k, 1] for k in np.unique(c[:, 0])}
            rate[ch] = float(m["par"]["sr"][0, 0][0, 0])
    return spikes, rate


def square(v, n=N_UNITS):
    """The symmetric unit by unit matrix of a pair vector (pairs in the order (0,1), (0,2), ..., (66,67))."""
    M = np.zeros((n, n))
    i, j = np.triu_indices(n, 1)
    M[i, j] = M[j, i] = v
    return M


def geometry(d):
    """Shank (0-7) and row (0-7, from the top) of each unit, from the pairwise distances. The first unit is put on
    row 1 and shank 0, with rows increasing: of the eight placements the distances allow, the only one that matches the
    channels with spike files (the notebook, cell `check-unit-positions`)."""
    H, V = np.rint(square(d["H_distance"]) / .2).astype(int), np.rint(square(d["V_distance"]) / .2).astype(int)
    shank, row = H[0], 1 + V[0]
    assert (abs(shank[:, None] - shank) == H).all() and (abs(row[:, None] - row) == V).all()
    return shank, row


def match_units(d, spikes, channel):
    """The cluster of each unit. No file says which cluster a unit is. The first unit of a channel in the pair
    tables starts as cluster 1; each unit is then given the cluster of its channel whose correlogram peaks with all
    other units (5 ms running mean) lie closest to the deposited ones, two units of a channel never sharing one."""
    keys = [(c, k) for c in spikes for k in spikes[c] if k > 0]
    idx = {k: i for i, k in enumerate(keys)}
    P = np.zeros((len(keys),) * 2)
    for a in range(len(keys)):
        for b in range(a + 1, len(keys)):
            s, t = spikes[keys[a][0]][keys[a][1]], spikes[keys[b][0]][keys[b][1]]
            P[a, b] = P[b, a] = np.convolve(cch(s, t), np.ones(5) / 5, "valid").max() / np.sqrt(len(s) * len(t))
    R, seen, unit = square(d["rawCCHpeakheight"]), {}, []
    for c in channel:
        seen[c] = seen.get(c, 0) + 1
        unit.append((c, seen[c]) if (c, seen[c]) in idx else None)

    def cost(u, key):
        v = [abs(P[idx[key], idx[unit[w]]] - R[u, w]) for w in range(len(unit))
             if w != u and unit[w] and unit[w][0] != key[0] and R[u, w] > 0]
        return np.median(v)
    for _ in range(20):
        changed = False
        for c in spikes:
            mine = [u for u in range(len(unit)) if channel[u] == c]
            options = [(c, k) for k in spikes[c] if k > 0]
            if len(mine) == 1:
                best = [min(options, key=lambda k: cost(mine[0], k))]
            else:
                best = min(([a, b] for a in options for b in options if a != b),
                           key=lambda p: sum(cost(u, k) for u, k in zip(mine, p)))
            for u, k in zip(mine, best):
                changed |= unit[u] != k
                unit[u] = k
        if not changed:
            break
    return unit


# --- correlograms ---------------------------------------------------------------------------------
@nb.njit(nogil=True)
def cch(a, b, half=50):
    """Counts of b minus a in 1 ms bins centred on -half..half ms; both trains sorted, in ms."""
    out, lo, m, e = np.zeros(2 * half + 1, np.int64), 0, len(b), half + .5
    for x in a:
        while lo < m and b[lo] < x - e:
            lo += 1
        j = lo
        while j < m and b[j] < x + e:
            out[int(np.floor(b[j] - x + e))] += 1
            j += 1
    return out


@nb.njit(nogil=True, fastmath=True)
def _add(a, raster, out):
    """Adds to out[q] the number of spikes in the 1 ms bin a[i] + q - 50 of the raster (padded by 100 bins)."""
    for t in a:
        w = raster[t + 50:t + 151]
        for q in range(101):
            out[q] += w[q]


@nb.njit(nogil=True)
def _jitter(base, width, out, state):
    """One jitter of binned spike times: base plus a uniform draw from 0 to width - 1 (xorshift64 generator, whose
    state is returned). With base the start of the spike's fixed 50 ms window and width 50 the spike is redrawn
    within the window (mode 0); with base the time minus 25 and width 51 it moves by up to 25 ms (mode 1). O6."""
    for k in range(len(base)):
        state ^= state << np.uint64(13)
        state ^= state >> np.uint64(7)
        state ^= state << np.uint64(17)
        out[k] = base[k] + np.int64(((state >> np.uint64(32)) * np.uint64(width)) >> np.uint64(32))
    return state


@nb.njit(parallel=True)
def _jitter_all(flat, start, stop, order, mode, both, n_jit, seed):
    """order: units from fewest to most spikes. Each unit is the reference b of all pairs with an earlier unit a."""
    n, length = len(order), flat.max() + 201
    base, width = (flat // 50 * 50, 50) if mode == 0 else (flat - 25, 51)
    sig, raw, strength = np.zeros((n, n), np.bool_), np.zeros((n, n)), np.zeros((n, n))
    for y in nb.prange(1, n):
        state = np.uint64((seed + 1) * 1000003 + y * 7919) * np.uint64(11400714819323198485)
        b, base_b = flat[start[order[y]]:stop[order[y]]], base[start[order[y]]:stop[order[y]]]
        raster = np.zeros(length, np.uint8)
        for t in b:
            raster[t + 100] += 1
        c, sims = np.zeros((y, 101), np.uint16), np.zeros((y, n_jit, 101), np.uint16)
        for x in range(y):
            _add(flat[start[order[x]]:stop[order[x]]], raster, c[x])
        jb, work = b.copy(), np.empty(len(b), np.int64)
        for k in range(n_jit):
            if both:
                for t in jb:
                    raster[t + 100] = 0
                state = _jitter(base_b, width, jb, state)
                for t in jb:
                    raster[t + 100] += 1
            for x in range(y):
                ja = work[:stop[order[x]] - start[order[x]]]
                state = _jitter(base[start[order[x]]:stop[order[x]]], width, ja, state)
                _add(ja, raster, sims[x, k])
        for x in range(y):
            norm, best = np.sqrt((stop[order[x]] - start[order[x]]) * len(b)), -1e18
            for q in range(101):
                sig[x, y] |= c[x, q] > sims[x, :, q].max()
                best = max(best, float(c[x, q]) - np.median(sims[x, :, q]))
            raw[x, y], strength[x, y] = c[x].max() / norm, best / norm
    return sig, raw, strength


def jitter_test(trains, mode, both, seed, n_jit=2020):
    """2.4.3 for every pair of the trains (in ms, put in whole 1 ms bins): matrices of significance (CCH above the
    per-bin maximum of the jitters in any bin of -50 to 50 ms), raw peak and strength (peak of CCH minus the per-bin
    median), both over sqrt(N1 N2). `both` jitters the two trains, otherwise only the one with fewer spikes: which train
    the paper jittered is not stated, and this is a choice made here."""
    n = np.array([len(t) for t in trains])
    flat, stop, order = np.floor(np.concatenate(trains)).astype(np.int64), np.cumsum(n), np.argsort(n, kind="stable")
    with nb.parallel_chunksize(1):
        out = _jitter_all(flat, stop - n, stop, order, mode, both, n_jit, seed)
    full = []
    for m in out:
        f = np.zeros_like(m)
        f[np.ix_(order, order)] = m | m.T if m.dtype == bool else m + m.T
        full.append(f)
    return full


# --- models ---------------------------------------------------------------------------------------
def logit(X, y, iters=50):
    """Logistic regression by Newton's method: coefficients (offset first), Wald p-values, converged."""
    A = np.c_[np.ones(len(X)), X]
    b, ok = np.zeros(A.shape[1]), False
    for _ in range(iters):
        p = 1 / (1 + np.exp(-np.clip(A @ b, -30, 30)))
        H = A.T @ (A * (p * (1 - p))[:, None])
        s = np.linalg.solve(H, A.T @ (y - p))
        b = b + s
        if abs(s).max() < 1e-8:
            ok = True
            break
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    return b, 2 * stats.norm.sf(abs(b / se)), ok


def linear(X, y):
    """Least squares: coefficients (offset first) and t-test p-values."""
    A = np.c_[np.ones(len(X)), X]
    G = np.linalg.inv(A.T @ A)
    b = G @ A.T @ y
    r, df = y - A @ b, len(y) - A.shape[1]
    return b, 2 * stats.t.sf(abs(b / np.sqrt(np.diag(G) * (r @ r) / df)), df)


def loglik_cp(X, y):
    b, _, _ = logit(X, y)
    f = np.c_[np.ones(len(X)), X] @ b
    return float((y * f - np.logaddexp(0, f)).sum())                  # Eq. 4


def loglik_cs(X, y):
    b, _ = linear(X, y)
    r = y - np.c_[np.ones(len(X)), X] @ b
    return float(stats.norm.logpdf(r, scale=np.sqrt((r**2).mean())).sum())       # Eq. 5, on log strength


def ev(y, p):
    """Eq. 6, in percent."""
    return 100 * (1 - ((y - p)**2).sum() / ((y - y.mean())**2).sum())


def auc(y, s):
    r, n1 = stats.rankdata(s), y.sum()
    return (r[y > 0].sum() - n1 * (n1 + 1) / 2) / (n1 * (len(y) - n1))


def hosmer_lemeshow(y, p, groups=10):
    """Chi square over ten groups of predicted probability, 8 degrees of freedom (the paper's printed values)."""
    parts = np.array_split(np.argsort(p, kind="stable"), groups)
    chi = sum((y[g].sum() - p[g].sum())**2 / (p[g].mean() * (1 - p[g].mean()) * len(g)) for g in parts)
    return chi, stats.chi2.sf(chi, groups - 2)


class Pairs:
    """The pairs of a model: factors X, significance Z, strength Y and the units (i, j) of each pair.
    The log of a zero strength does not exist, so the strength model uses significant pairs with Y > 0."""

    def __init__(self, X, Z, Y, i, j, n=N_UNITS):
        self.X, self.Z, self.Y, self.i, self.j, self.n = X, Z.astype(float), Y, i, j, n
        self.s = (Z > 0) & (Y > 0)

    def keep(self, m):
        return Pairs(self.X[m], self.Z[m], self.Y[m], self.i[m], self.j[m], self.n)

    def split(self, rng, kind="cell"):
        if kind == "cell":
            half = np.zeros(self.n, bool)
            half[rng.permutation(self.n)[:self.n // 2]] = True
            return half[self.i] & half[self.j], ~half[self.i] & ~half[self.j]
        train = np.zeros(len(self.Z), bool)
        train[rng.permutation(len(self.Z))[:int(round(.7 * len(self.Z)))]] = True
        return train, ~train


def cross_validate(data, cols, rng, n=200, kind="cell", splits=None):
    """Both models with the factors `cols` over n splits. Returns arrays over splits: explained variance (percent)
    of CP and CS, of CS on the log scale, the squared correlation of held-out data and prediction, AUC, the
    Hosmer-Lemeshow test, coefficients and p-values (without the offset), and the number of failed fits."""
    keys = "cp cs cs_log r2_cp r2_cs auc hl_chi hl_p b_cp b_cs p_cp p_cs".split()
    out, failed = {k: [] for k in keys}, 0
    for k in range(n):
        tr, te = splits[k] if splits is not None else data.split(rng, kind)
        X, s = data.X[:, cols], data.s
        b, p, ok = logit(X[tr], data.Z[tr])
        failed += not ok
        q = 1 / (1 + np.exp(-(b[0] + X[te] @ b[1:])))
        z = data.Z[te]
        c, pc = linear(X[tr & s], np.log(data.Y[tr & s]))
        g, y = c[0] + X[te & s] @ c[1:], data.Y[te & s]
        chi, hp = hosmer_lemeshow(z, q)
        for key, v in zip(keys, (ev(z, q), ev(y, np.exp(g)), ev(np.log(y), g), 100 * np.corrcoef(z, q)[0, 1]**2,
                                 100 * np.corrcoef(y, np.exp(g))[0, 1]**2, auc(z, q), chi, hp,
                                 b[1:], c[1:], p[1:], pc[1:])):
            out[key].append(v)
    out = {k: np.array(v) for k, v in out.items()}
    out["failed"] = failed
    return out


def z_p(v, null=0.):
    """The z-test of 2.4.10: mean over splits minus the null, over the SD across splits; two-sided p."""
    v = np.asarray(v)
    return 2 * stats.norm.sf(abs((v.mean(0) - null) / v.std(0, ddof=1)))


def p_readings(r, m, k=0):
    """O4, the p-value of factor k of a cross-validated model for measure m ("cp" or "cs"): (a) the median p of the
    training fits, (b) the z-test of the coefficient over splits, (c) the z-test of the explained variance."""
    return {"a": float(np.median(r["p_" + m][:, k])), "b": float(z_p(r["b_" + m][:, k])), "c": float(z_p(r[m]))}


def shuffled(data, position, rate, rng):
    """2.4.11: each pair takes the significance and strength of another pair, whose units each lie within one contact
    (0.2 mm) of the unit they replace along `position` (shank, or row) and fire within 5 sp/s of it."""
    near = (abs(position[:, None] - position) <= 1) & (abs(rate[:, None] - rate) <= 5)
    where = -np.ones((data.n, data.n), int)
    where[data.i, data.j] = where[data.j, data.i] = np.arange(len(data.Z))
    take = np.empty(len(data.Z), int)
    for p, (i, j) in enumerate(zip(data.i, data.j)):
        c = np.unique(where[np.ix_(near[i], near[j])])
        c = c[(c >= 0) & (c != p)]
        take[p] = rng.choice(c) if len(c) else p
    return Pairs(data.X, data.Z[take], data.Y[take], data.i, data.j, data.n), int((take == np.arange(len(take))).sum())
