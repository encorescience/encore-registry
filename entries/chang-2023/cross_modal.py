"""Loading and measures for DANDI:000232 (Chang, Finkel, Xu & O'Connor 2024, "chang-2023").

Where each choice comes from. "Criterion" is claims/chang-2023.yaml, which cites the paper's Methods and
its code (github.com/YitingChang/cross_modal_task at commit 227631e). "Code" is that repository.

- Trials. The deposited tables already lack the trials the paper removes (last 20 of a session, licks from
  -1 to 0.1 s in the recordings), which the notebook's data check shows, so none is removed again.
- Bins: 10 ms from -1 to 2.5 s (CM_data_array.m), smoothed over 5 bins with a Gaussian of s.d. one bin,
  which is what MATLAB's smoothdata(x, 'gaussian', 5) does; its edges are renormalised. 100 ms bins raw.
- Trial types: block (touch, light) x stimulus (tactile, visual) x response (right, left, none), as in the
  code. Index b*6 + s*3 + d. Trials of block type "Change" (the free drop) belong to none.
- Early and late transition, and trials from the first hit on: +CM/Process.m, GetTransitionInfo.
- Laser-only trials of the simple task: the change plotted by the code for Figure 6j is line 219 of
  Figure_6/photoinhibition_analysis_tactileDetection.m, lick_prob(2,2) - lick_prob(4,1) ("iti vs. window after laser
  offset"). `inhibition_counts` gives both terms as T_split_after and T_split_before.
- Spike times are binned with a 1 microsecond guard against floating point error at bin edges (a standard
  choice; it cannot matter beyond single spikes on an edge).
- Minimal regularisation of the full discriminant: see `transition_boot`.
"""
import multiprocessing
import os
import tempfile
import time
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor

import h5py
import numba as nb
import numpy as np
import remfile
import requests

DANDISET_ID = "000232"
DANDISET_VERSION = "0.240510.2038"
API = f"https://api.dandiarchive.org/api/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}"
ZENODO = "https://zenodo.org/api/records/11176244/files"       # the authors' processed data
AREAS = ["S1", "S2", "MM", "ALM"]
SITES = ["S1/S2", "MM", "ALM", "AMM", "PPC", "sham"]
BIN = 0.01
T0, T1 = -1.0, 2.5
NT = 350
TYPES = ["TTT", "TTV", "TTN", "TVT", "TVV", "TVN", "VTT", "VTV", "VTN", "VVT", "VVV", "VVN"]
THIT, TCR, VHIT, VCR = 0, 8, 10, 5
CORRECT = [THIT, VCR, TCR, VHIT]                                # order of the code's `tts`
SEED_STEPS = [0, 1000, 2000, 3000, 4000]


def seed_of(claim, step=0, extra=0):
    """The protocol's seed for a claim (plus 1000 to 4000 for the repeats, plus 1, 2.. for more generators)."""
    return (zlib.crc32(f"chang-2023/{claim}".encode()) + step + extra) % (2 ** 32)


# ---------------------------------------------------------------- loading

def _retry(f, n=5):
    for k in range(n):
        try:
            return f()
        except Exception:
            if k == n - 1:
                raise
            time.sleep(3 * (k + 1))


def list_assets():
    out, url = [], f"{API}/assets/?page_size=200"
    while url:
        r = _retry(lambda: requests.get(url, timeout=60).json())
        out += [(a["path"], a["asset_id"]) for a in r["results"]]
        url = r["next"]
    return sorted(out)


def _open(asset_id):
    url = requests.head(f"https://api.dandiarchive.org/api/assets/{asset_id}/download/",
                        allow_redirects=True, timeout=60).url.split("?")[0]
    return h5py.File(remfile.File(url), "r")


def _ragged(t, key, n):
    if key not in t:
        return [np.empty(0)] * n
    return np.split(t[key][()], t[key + "_index"][()][:-1].astype(int))


def smooth(x):
    w = np.exp(-0.5 * np.arange(-2, 3) ** 2.0)
    pad = np.zeros(x.shape[:-1] + (2,), x.dtype)
    y = np.concatenate([pad, x, pad], -1)
    num = sum(w[k] * y[..., k:k + x.shape[-1]] for k in range(5))
    return (num / np.convolve(np.ones(x.shape[-1]), w, "same")).astype(np.float32)


def _load(item):
    """One file: the trial table with times relative to stimulus onset, and binned spikes if it has units."""
    path, asset = item

    def go():
        with _open(asset) as f:
            t = f["intervals/trials"]
            n = len(t["id"])
            text = lambda k: t[k][()].astype(str)
            num = lambda k: t[k][()].astype(float) if k in t else np.full(n, np.nan)
            on = num("stimOnset_times")
            desc = f["general/experiment_description"][()].decode()
            s = dict(path=path, asset=asset, name=f["session_description"][()].decode(), desc=desc,
                     mouse=f["general/subject/subject_id"][()].decode(), n=n, on=on,
                     start=num("start_time"), stop=num("stop_time"),
                     block=text("blockType"), kind=text("trialType"), resp=num("response").astype(int),
                     som=~np.isnan(num("somOnset_times")), vis=~np.isnan(num("visOnset_times")),
                     som_on=num("somOnset_times") - on, vis_on=num("visOnset_times") - on,
                     opto_on=num("optoOnset_times") - on, opto_off=num("optoOffset_times") - on,
                     first_lick=num("firstLick_times") - on,
                     rlick=[x - o for x, o in zip(_ragged(t, "rLickOnset_times", n), on)],
                     llick=[x - o for x, o in zip(_ragged(t, "lLickOnset_times", n), on)],
                     columns=list(t), described=sum(str(t[k].attrs.get("description", "")) not in
                                                    ("", "no description") for k in t),
                     task="tactile detection" if "tactile detection" in desc else "cross-modal",
                     site=desc.split(" of ")[1].split(" ")[0] if " of " in desc else "sham",
                     recording="units" in f)
            if "TTT" in t:                                         # the files' own trial-type columns
                s["coded"] = np.array([t[k][()].astype(float) for k in TYPES])
            if s["recording"]:
                u = f["units"]
                sp = np.split(u["spike_times"][()], u["spike_times_index"][()][:-1].astype(int))
                s["unit_columns"] = list(u)
                s["locations"] = sorted(set(f["general/extracellular_ephys/electrodes/location"][()].astype(str)))
                s["n_units"] = len(sp)
                i = [np.searchsorted(s["start"], x, "right") - 1 for x in sp]
                s["spikes_in_trials"] = np.mean(np.concatenate(
                    [(k >= 0) & (x <= s["stop"][np.clip(k, 0, None)] + 0.0015) for k, x in zip(i, sp)]))
                s["isi_violation"] = np.array([(np.diff(np.sort(x)) < 0.0015).mean() for x in sp])
                s["duplicates"] = np.array([(np.diff(np.sort(x)) == 0).sum() for x in sp])
                raw = np.zeros((len(sp), n, NT), np.float32)
                for a, x in enumerate(sp):
                    for k, o in enumerate(on):
                        y = x[np.searchsorted(x, o + T0 - 0.001):np.searchsorted(x, o + T1 + 0.001)] - o - T0
                        j = np.floor(y / BIN + 1e-4).astype(int)
                        j = j[(j >= 0) & (j < NT)]
                        np.add.at(raw[a, k], j, 1 / BIN)
                s["raw"] = raw                                     # units x trials x bins, spikes/s
                _label(s)
            return s
    return _retry(go)


def blocks_of(s):
    """Block of every trial with the "Change" trials given their predecessor's block (Process.m), and the
    first trial of each block."""
    lab = s["block"].copy()
    for i in range(1, len(lab)):
        if lab[i] == "Change":
            lab[i] = lab[i - 1]
    starts = [0] + [i for i in range(1, len(lab)) if lab[i] != lab[i - 1]]
    return lab, starts


def _label(s):
    b = np.where(s["block"] == "Whisker", 0, np.where(s["block"] == "Visual", 1, -1))
    d = np.where(s["resp"] == 1, 0, np.where(s["resp"] == 2, 1, 2))
    s["type"] = np.where(b >= 0, b * 6 + np.where(s["som"], 0, 1) * 3 + d, -1)
    lab, starts = blocks_of(s)
    n = s["n"]
    early, late, settled = np.zeros(n, bool), np.zeros(n, bool), np.zeros(n, bool)
    for a, z in zip(starts, starts[1:] + [n]):
        touch = lab[a] == "Whisker"
        hit = np.flatnonzero(s["type"][a:z] == (THIT if touch else VHIT))
        fa = np.flatnonzero(s["type"][a:z] == (4 if touch else 6))  # irrelevant stimulus, old port
        if len(hit):
            settled[a + hit[0]:z] = True
        if a > 0 and len(hit) and len(fa):
            if fa[0] < hit[0]:
                early[a:a + fa[0] + 1] = True
                late[a + fa[0] + 1:a + hit[0]] = True
            else:
                early[a:a + hit[0] + 1] = True
    s["early"], s["late"], s["settled"] = early, late, settled


def load_all():
    with ProcessPoolExecutor(8) as ex:
        out = list(ex.map(_load, list_assets()))
    for s in out:
        if s["recording"]:
            s["fr"] = smooth(s["raw"])
            # one 100 ms bin before and one after onset, unsmoothed
            s["pre"] = s["raw"][:, :, 90:100].mean(-1).astype(np.float64)
            s["post"] = s["raw"][:, :, 100:110].mean(-1).astype(np.float64)
    return out


def without_units(s, bad):
    """The recording without the units where `bad` is true."""
    out = {**s, "n_units": int((~bad).sum())}
    for k in ("raw", "fr", "pre", "post", "isi_violation"):
        out[k] = s[k][~bad]
    return out


def zenodo_table(name):
    """A MATLAB table of the authors' processed data: {column: list of cells}. The reader needs a file, so the few
    megabytes pass through a temporary one."""
    from matio import load_from_mat
    def get():
        r = requests.get(f"{ZENODO}/{name}/content", timeout=300)
        r.raise_for_status()                                       # Zenodo answers 429 when asked too often
        return r.content
    data = _retry(get, 8)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        with tempfile.NamedTemporaryFile(suffix=".mat") as f:
            f.write(data)
            f.flush()
            obj = load_from_mat(f.name, raw_data=True)
    p = [v for v in obj.values() if hasattr(v, "properties")][0].properties
    cols = [str(np.ravel(x)[0]) for x in p["varnames"].ravel()]
    return dict(zip(cols, [v.ravel() if isinstance(v, np.ndarray) else v for v in p["data"].ravel()]))


# ---------------------------------------------------------------- single neurons

@nb.njit(parallel=True, cache=False)
def _auc_boot(pos, neg, npos, nneg, nk, nboot, seed):
    """pos, neg: ranks (units x bins x trials) padded; AUC of each bootstrap sample, trials resampled within
    each class and independently per bin, as in the code."""
    U, B = pos.shape[0], pos.shape[1]
    lo, hi, mean = np.zeros((U, B)), np.zeros((U, B)), np.zeros((U, B))
    for u in nb.prange(U):
        np.random.seed((seed + 7919 * u) % 4294967296)
        for b in range(B):
            K = nk[u, b]
            n, m = npos[u], nneg[u]
            l, h, tot = 2.0, -1.0, 0.0
            for _ in range(nboot):
                hp, hn = np.zeros(K), np.zeros(K)
                for i in range(n):
                    hp[pos[u, b, np.random.randint(n)]] += 1
                for i in range(m):
                    hn[neg[u, b, np.random.randint(m)]] += 1
                c, a = 0.0, 0.0
                for k in range(K):
                    a += hp[k] * (c + 0.5 * hn[k])
                    c += hn[k]
                a /= n * m
                l, h, tot = min(l, a), max(h, a), tot + a
            lo[u, b], hi[u, b], mean[u, b] = l, h, tot / nboot
    return lo, hi, mean


def auc_boot(sessions, value, pos_types, neg_types, seed, nboot=1000):
    """Bootstrap AUC for every unit of `sessions` (value(s): units x trials x bins). Returns the smallest and
    largest of the samples, which are the code's Bonferroni bounds with 1000 samples, and their mean."""
    P, N = [], []
    for s in sessions:
        v = value(s)
        p, q = np.isin(s["type"], pos_types), np.isin(s["type"], neg_types)
        P += list(np.moveaxis(v[:, p], 1, 2))
        N += list(np.moveaxis(v[:, q], 1, 2))
    U, B = len(P), P[0].shape[0]
    npos, nneg = np.array([x.shape[1] for x in P]), np.array([x.shape[1] for x in N])
    pos = np.zeros((U, B, npos.max()), np.int64)
    neg = np.zeros((U, B, nneg.max()), np.int64)
    nk = np.zeros((U, B), np.int64)
    for u in range(U):
        for b in range(B):
            x = np.round(np.r_[P[u][b], N[u][b]].astype(float), 3)
            uq, inv = np.unique(x, return_inverse=True)
            pos[u, b, :npos[u]], neg[u, b, :nneg[u]], nk[u, b] = inv[:npos[u]], inv[npos[u]:], len(uq)
    return _auc_boot(pos, neg, npos, nneg, nk, nboot, seed)


def three_in_a_row(sig):
    return (sig[:, :-2] & sig[:, 1:-1] & sig[:, 2:]).any(1)


def zscored(s, types):
    """Trial-averaged smoothed rate of the trials in `types`, z-scored by the mean and s.d. over all scored
    trials and bins from -1 to 0 s (CM_zScore.m; trials of block type "Change" are not in its arrays)."""
    base = s["fr"][:, s["type"] >= 0, :100].reshape(s["n_units"], -1).astype(float)
    x = s["fr"][:, np.isin(s["type"], types)]
    if not x.shape[1]:
        return np.full((s["n_units"], NT), np.nan)
    return (x.mean(1) - base.mean(1)[:, None]) / base.std(1, ddof=1)[:, None]


def boot_mean_ci(x, rng, nboot=1000):
    """Bootstrap over the rows of x: mean, 2.5 and 97.5% bounds as the code takes them (sorted samples 25, 975)."""
    b = np.sort(np.stack([x[i].mean(0) for i in rng.integers(0, len(x), (nboot, len(x)))]), 0)
    return b.mean(0), b[int(0.025 * nboot) - 1], b[int(0.975 * nboot) - 1]


def ci(x):
    """Percentile bounds as in the code: sorted samples number 0.025 n and 0.975 n."""
    x = np.sort(np.asarray(x)[~np.isnan(x)])
    return x[round(0.025 * len(x)) - 1], x[round(0.975 * len(x)) - 1]


def psth_permutation(s, type_a, type_b, rng, nshuffle):
    """p per unit: share of label permutations with a Euclidean distance between mean PSTHs (0 to 250 ms, 10 ms
    smoothed bins) at least as large as the observed one (CM_zScore.m, "Permutation test")."""
    a, b = s["type"] == type_a, s["type"] == type_b
    na, nb_ = a.sum(), b.sum()
    if not na or not nb_:
        return np.full(s["n_units"], np.nan)
    x = np.concatenate([s["fr"][:, a, 100:125], s["fr"][:, b, 100:125]], 1)
    U, K, T = x.shape
    X = np.moveaxis(x, 1, 0).reshape(K, -1)
    tot = X.sum(0)

    def dist(M):
        sa = M @ X
        return np.linalg.norm((sa / na - (tot - sa) / nb_).reshape(len(M), U, T), axis=2)
    obs = dist(np.r_[np.ones(na, np.float32), np.zeros(nb_, np.float32)][None])[0]
    count, done = np.zeros(U), 0
    while done < nshuffle:
        m = min(4000, nshuffle - done)
        order = np.argpartition(rng.random((m, K), dtype=np.float32), na - 1, axis=1)[:, :na]
        M = np.zeros((m, K), np.float32)
        np.put_along_axis(M, order, 1, 1)
        count += (dist(M) >= obs * (1 - 1e-6)).sum(0)
        done += m
    return count / nshuffle


# ---------------------------------------------------------------- decoding

def pack(sessions, key, types=CORRECT, mask=None):
    """Padded array sessions x units x types x trials of a one-bin rate, with the counts."""
    sel = [[np.flatnonzero((s["type"] == t) & (s[mask] if mask else True)) for t in types] for s in sessions]
    N = np.array([s["n_units"] for s in sessions])
    K = np.array([[len(i) for i in q] for q in sel])
    X = np.zeros((len(sessions), N.max(), len(types), K.max()))
    for a, s in enumerate(sessions):
        for t, i in enumerate(sel[a]):
            X[a, :N[a], t, :len(i)] = s[key][:, i]
    mice = np.unique([s["mouse"] for s in sessions], return_inverse=True)[1]
    return X, N, K, mice


@nb.njit(cache=False)
def _draw_sessions(S, mice, by_mouse):
    if not by_mouse:
        return np.random.randint(0, S, S)
    M = mice.max() + 1
    out = []
    for _ in range(M):
        mine = np.flatnonzero(mice == np.random.randint(M))
        for _ in range(len(mine)):
            out.append(mine[np.random.randint(len(mine))])
    return np.array(out)


@nb.njit(cache=False)
def _diag_lda(X, y, nx, Z, z, nz):
    """Accuracy on Z, z of a diagonal linear discriminant fitted to X, y (pooled variances, empirical priors)."""
    n1 = 0
    for i in range(nx):
        n1 += y[i]
    n0 = nx - n1
    if n1 == 0 or n0 == 0:
        return np.nan
    U = X.shape[0]
    w, c = np.zeros(U), np.log(n1 / n0)
    for u in range(U):
        m0, m1 = 0.0, 0.0
        for i in range(nx):
            if y[i]:
                m1 += X[u, i]
            else:
                m0 += X[u, i]
        m0, m1 = m0 / n0, m1 / n1
        v = 0.0
        for i in range(nx):
            v += (X[u, i] - (m1 if y[i] else m0)) ** 2
        v /= nx - 2
        if v > 1e-9:                                            # a constant predictor carries nothing
            w[u] = (m1 - m0) / v
            c -= w[u] * (m0 + m1) / 2
    good = 0
    for i in range(nz):
        a = c
        for u in range(U):
            a += w[u] * Z[u, i]
        good += (a > 0) == (z[i] == 1)
    return good / nz


@nb.njit(parallel=True, cache=False)
def lda_boot(X, N, K, mice, cls, nboot, seed, by_mouse=False):
    """Hierarchical bootstrap of the cross-validated diagonal discriminant (CM_Classification_correctTrials.m):
    sessions, neurons, then trials within the training and test part of ten random folds of each trial type.
    Returns nboot x 2 session-averaged accuracies, true and with labels permuted within each part. Scaling a
    neuron cannot change this classifier, so the normalisation is left out."""
    S, T = X.shape[0], X.shape[2]
    out = np.zeros((nboot, 2))
    for b in nb.prange(nboot):
        np.random.seed((seed + 7919 * b) % 4294967296)
        draw = _draw_sessions(S, mice, by_mouse)
        acc = np.zeros(2)
        cnt = np.zeros(2)
        for s in draw:
            units = np.random.randint(0, N[s], N[s])
            ntot = K[s].sum()
            fold = np.zeros((T, K.max()), np.int64)
            for t in range(T):
                for _ in range(50):
                    seen = np.zeros(10)
                    for i in range(K[s, t]):
                        fold[t, i] = np.random.randint(10)
                        seen[fold[t, i]] += 1
                    if seen.min() > 0:
                        break
            for cv in range(10):
                A, Z = np.zeros((N[s], ntot)), np.zeros((N[s], ntot))
                y, z = np.zeros(ntot, np.int64), np.zeros(ntot, np.int64)
                nx, nz = 0, 0
                for t in range(T):
                    te = np.flatnonzero(fold[t, :K[s, t]] == cv)
                    tr = np.flatnonzero(fold[t, :K[s, t]] != cv)
                    for _ in range(len(tr)):
                        i = tr[np.random.randint(len(tr))]
                        for u in range(N[s]):
                            A[u, nx] = X[s, units[u], t, i]
                        y[nx] = cls[t]
                        nx += 1
                    for _ in range(len(te)):
                        i = te[np.random.randint(len(te))]
                        for u in range(N[s]):
                            Z[u, nz] = X[s, units[u], t, i]
                        z[nz] = cls[t]
                        nz += 1
                if nz == 0:
                    continue
                for q in range(2):
                    if q:
                        y[:nx] = y[:nx][np.random.permutation(nx)]
                        z[:nz] = z[:nz][np.random.permutation(nz)]
                    a = _diag_lda(A, y, nx, Z, z, nz)
                    if not np.isnan(a):
                        acc[q] += a
                        cnt[q] += 1
        out[b] = acc / cnt
    return out


@nb.njit(cache=False)
def _four(a, b, c, d):
    y = np.empty(4)
    y[0], y[1], y[2], y[3] = a, b, c, d
    return y


@nb.njit(cache=False)
def _mean2(a, b):
    """Mean of two values, a missing one skipped."""
    return b if np.isnan(a) else a if np.isnan(b) else (a + b) / 2


@nb.njit(cache=False)
def _tau_b(y):
    """Kendall's tau-b of y against 1..n, missing values dropped (MATLAB corr, 'Kendall')."""
    v = y[~np.isnan(y)]
    n = len(v)
    if n < 2:
        return np.nan
    s, ties = 0.0, 0
    for i in range(n):
        for j in range(i + 1, n):
            s += np.sign(v[j] - v[i])
            ties += v[i] == v[j]
    n0 = n * (n - 1) / 2
    return s / np.sqrt(n0 * (n0 - ties)) if ties < n0 else np.nan


@nb.njit(parallel=True, cache=False)
def transition_boot(X, N, K, E, KE, mice, nboot, seed, gamma=1e-6, diagonal=False, by_mouse=False, resample=True):
    """Discriminant for block type through the block transitions (CM_Classification_transition.m).

    X, N, K: settled correct trials (types tHit, vCR, tCR, vHit). E, KE: transition trials, in the order early
    into touch, early into light, late into touch, late into light. 90% of each correct type trains the full linear
    discriminant, 10% is held out. Sessions, neurons and trials are resampled. Returns
      tau: nboot x 2 (measure: fraction classified as respond-to-touch, posterior) x 2 (into light, into touch),
      frac: nboot x 2 x 6 session averages (held-out touch, held-out light, then the four transition sets).
    A neuron drawn twice makes the pooled correlation matrix singular; MATLAB then applies the smallest
    regularisation (gamma) that makes it invertible. gamma = 1e-6 stands for that limit, a standard choice: the paper
    does not give it, and gamma = 1e-3 or 0.1 and a diagonal discriminant change no outcome."""
    S = X.shape[0]
    tau, frac = np.full((nboot, 2, 2), np.nan), np.full((nboot, 2, 6), np.nan)
    for b in nb.prange(nboot):
        np.random.seed((seed + 7919 * b) % 4294967296)
        draw = _draw_sessions(S, mice, by_mouse) if resample else np.arange(S)
        ts = np.full((len(draw), 2, 2), np.nan)
        fs = np.full((len(draw), 2, 6), np.nan)
        for k in range(len(draw)):
            s = draw[k]
            units = np.random.randint(0, N[s], N[s]) if resample else np.arange(N[s])
            U = len(units)
            ntot = K[s].sum()
            A, y, nx = np.zeros((U, ntot)), np.zeros(ntot, np.int64), 0
            test = np.zeros((4, K.max()), np.int64)
            ntest = np.zeros(4, np.int64)
            for t in range(4):
                order = np.random.permutation(K[s, t])
                m = int(np.floor(K[s, t] / 10 + 0.5))
                hold, tr = order[:m], order[m:]
                ntest[t] = m
                for i in range(m):
                    test[t, i] = hold[np.random.randint(m)] if resample else hold[i]
                for i in range(len(tr)):
                    j = tr[np.random.randint(len(tr))] if resample else tr[i]
                    for u in range(U):
                        A[u, nx] = X[s, units[u], t, j]
                    y[nx] = 1 if t < 2 else 0
                    nx += 1
            A, y = A[:, :nx], y[:nx]
            n1 = y.sum()
            n0 = nx - n1
            m0, m1 = np.zeros(U), np.zeros(U)
            for i in range(nx):
                for u in range(U):
                    if y[i]:
                        m1[u] += A[u, i] / n1
                    else:
                        m0[u] += A[u, i] / n0
            R = np.zeros((U, nx))
            for i in range(nx):
                for u in range(U):
                    R[u, i] = A[u, i] - (m1[u] if y[i] else m0[u])
            C = R @ R.T / (nx - 2)
            sd = np.sqrt(np.diag(C))
            keep = np.flatnonzero(sd > 1e-6)
            Q = np.zeros((len(keep), len(keep)))
            d = np.zeros(len(keep))
            for i in range(len(keep)):
                d[i] = (m1[keep[i]] - m0[keep[i]]) / sd[keep[i]]
                for j in range(len(keep)):
                    r = C[keep[i], keep[j]] / (sd[keep[i]] * sd[keep[j]])
                    Q[i, j] = 1.0 if i == j else (0.0 if diagonal else r * (1 - gamma))
            sol = np.linalg.solve(Q, d)
            w = np.zeros(U)
            for i in range(len(keep)):
                w[keep[i]] = sol[i] / sd[keep[i]]
            c = np.log(n1 / n0) - (w * (m0 + m1)).sum() / 2
            lab, prob = np.full(8, np.nan), np.full(8, np.nan)
            for g in range(8):
                n = ntest[g] if g < 4 else KE[s, g - 4]
                if n == 0:
                    continue
                f, p = 0.0, 0.0
                for i in range(n):
                    a = c
                    j = test[g, i] if g < 4 else (np.random.randint(n) if resample else i)
                    for u in range(U):
                        a += w[u] * (X[s, units[u], g, j] if g < 4 else E[s, units[u], g - 4, j])
                    f += a > 0
                    p += 1 / (1 + np.exp(-a))
                lab[g], prob[g] = f / n, p / n
            for q in range(2):
                v = lab if q == 0 else prob
                touch, light = (v[0] + v[1]) / 2, (v[2] + v[3]) / 2
                fs[k, q, 0], fs[k, q, 1] = touch, light
                fs[k, q, 2:] = v[4:]
                ts[k, q, 0] = _tau_b(_four(touch, v[5], v[7], light))
                ts[k, q, 1] = _tau_b(_four(light, v[4], v[6], touch))
        for q in range(2):
            for j in range(2):
                tau[b, q, j] = np.nanmean(ts[:, q, j])
            for j in range(6):
                frac[b, q, j] = np.nanmean(fs[:, q, j])
    return tau, frac


def pack_transitions(sessions):
    sel = [[np.flatnonzero((s["type"] >= 0) & (s["type"] // 6 == b) & s[g]) for g in ("early", "late") for b in (0, 1)]
           for s in sessions]
    KE = np.array([[len(i) for i in q] for q in sel])
    E = np.zeros((len(sessions), max(s["n_units"] for s in sessions), 4, max(1, KE.max())))
    for a, s in enumerate(sessions):
        for t, i in enumerate(sel[a]):
            E[a, :s["n_units"], t, :len(i)] = s["pre"][:, i]
    return E, KE


# ---------------------------------------------------------------- populations

def type_means(s, x):
    """Trial averages units x 12 types x bins; a type without trials is missing."""
    out = np.full((s["n_units"], 12, x.shape[-1]), np.nan)
    for t in range(12):
        if (s["type"] == t).any():
            out[:, t] = x[:, s["type"] == t].mean(1)
    return out


def norm_params(s, x):
    """Mean and range over the trial averages of all types in the window (the code's reference responses)."""
    m = type_means(s, x).reshape(s["n_units"], -1)
    return np.nanmean(m, 1), np.nanmax(m, 1) - np.nanmin(m, 1)


def trajectory_distance(s, x, constant=5.0, center=False):
    """Mean Euclidean distance per bin between all tHit and tCR trial pairs in the top three components
    (CM_PCA_distnace.m). x: units x trials x the 25 bins from -100 to 150 ms."""
    mu, r = norm_params(s, x)
    z = (x - mu[:, None, None]) / (r + constant)[:, None, None]
    a, b = z[:, s["type"] == THIT], z[:, s["type"] == TCR]
    M = np.concatenate([a.mean(1), b.mean(1)], 1)
    if center:
        M = M - M.mean(1, keepdims=True)
    W = np.linalg.svd(M, full_matrices=False)[0][:, :3]
    pa, pb = np.einsum("nk,ntb->ktb", W, a), np.einsum("nk,ntb->ktb", W, b)
    return np.sqrt(((pa[:, :, None] - pb[:, None]) ** 2).sum(0)).mean((0, 1))


def subspace_overlap(s, x, rng, per_neuron=False, c_ref=5.0, c_proj=5.0, center=False):
    """Overlaps with the top three components of a random half of the tHit trials (CM_Subspace_overlap.m):
    the other half after onset, tCR after onset, tCR before onset."""
    mu, r = norm_params(s, x)
    i = np.flatnonzero(s["type"] == THIT)
    n, half = len(i), int(np.floor(len(i) / 2 + 0.5))
    ref, con = np.zeros((s["n_units"], 15)), np.zeros((s["n_units"], 15))
    if per_neuron:
        for u in range(s["n_units"]):
            p = rng.permutation(n)
            con[u], ref[u] = x[u, i[p[:half]], 10:].mean(0), x[u, i[p[half:]], 10:].mean(0)
    else:
        p = rng.permutation(n)
        con, ref = x[:, i[p[:half]], 10:].mean(1), x[:, i[p[half:]], 10:].mean(1)
    tcr = x[:, s["type"] == TCR].mean(1)

    def z(v, c):
        v = (v - mu[:, None]) / (r + c)[:, None]
        return v - v.mean(1, keepdims=True) if center else v
    W = np.linalg.svd(z(ref, c_ref), full_matrices=False)[0][:, :3]

    def overlap(v):
        v = z(v, c_proj)
        own = np.linalg.svd(v, compute_uv=False)[:3]
        return ((W.T @ v) ** 2).sum() / (own ** 2).sum()
    return overlap(con), overlap(tcr[:, 10:]), overlap(tcr[:, :10])


def pack_flat(sessions):
    """Smoothed rates from -100 to 150 ms, trials sorted by type, as one flat array."""
    parts, off, K, N = [], [], [], []
    p = 0
    for s in sessions:
        order = np.concatenate([np.flatnonzero(s["type"] == t) for t in range(12)])
        x = s["fr"][:, order, 90:115]
        parts.append(np.ascontiguousarray(x).ravel())
        off.append(p)
        p += x.size
        K.append([(s["type"] == t).sum() for t in range(12)])
        N.append(s["n_units"])
    mice = np.unique([s["mouse"] for s in sessions], return_inverse=True)[1]
    return np.concatenate(parts), np.array(off), np.array(N), np.array(K), mice


@nb.njit(parallel=True, cache=False)
def cd_boot(flat, off, N, K, mice, nboot, seed, by_mouse=False):
    """|dot product| between the coding dimensions of the two block types in a bootstrap of sessions, neurons and
    trials (within each neuron and type), and after permuting trials among types within each neuron
    (CM_coding_dimension_bootstrapping.m, CM_coding_dimension_lick_trials.m, Statistics.m).
    Returns nboot x drawn sessions x 2 (constant 5, 0.01) x 3 (stimulus; choice, lick against none; choice, right
    against left) x 2 (true, shuffled). Average over the second axis (nanmean: with mice drawn first the number of
    sessions varies, and the rest is missing)."""
    T, S = 25, len(N)
    most = S * (mice.max() + 1) if by_mouse else S
    out = np.full((nboot, most, 2, 3, 2), np.nan)
    for b in nb.prange(nboot):
        np.random.seed((seed + 7919 * b) % 4294967296)
        draw = _draw_sessions(S, mice, by_mouse)
        for g in range(len(draw)):
            s = draw[g]
            acc = np.zeros((2, 3, 2))
            Kt = K[s].sum()
            X = flat[off[s]:off[s] + N[s] * Kt * T].reshape((N[s], Kt, T))
            v = np.zeros((2, 3, 2, 2, N[s]))                    # constant, dimension, shuffle, block, neuron
            for n in range(N[s]):
                u = np.random.randint(N[s])
                pick = np.zeros(Kt, np.int64)
                a = 0
                for t in range(12):
                    for i in range(K[s, t]):
                        pick[a + i] = a + np.random.randint(K[s, t])
                    a += K[s, t]
                for q in range(2):
                    if q:
                        pick = pick[np.random.permutation(Kt)]
                    post = np.full(12, np.nan)
                    lo, hi, tot, cells = np.inf, -np.inf, 0.0, 0
                    a = 0
                    for t in range(12):
                        if K[s, t] == 0:
                            continue
                        m = np.zeros(T)
                        for i in range(K[s, t]):
                            row = X[u, pick[a + i]]
                            for j in range(T):
                                m[j] += row[j]
                        m /= K[s, t]
                        a += K[s, t]
                        lo, hi = min(lo, m.min()), max(hi, m.max())
                        tot += m.sum()
                        cells += T
                        post[t] = m[10:].mean()
                    for c in range(2):
                        z = (post - tot / cells) / (hi - lo + (5.0 if c == 0 else 0.01))
                        for bl in range(2):
                            k = 6 * bl
                            v[c, 0, q, bl, n] = (z[k + bl] + z[k + 2]) / 2 - (z[k + 3 + bl] + z[k + 5]) / 2
                            v[c, 1, q, bl, n] = (z[k + bl] + z[k + 3 + bl]) / 2 - (z[k + 2] + z[k + 5]) / 2
                            v[c, 2, q, bl, n] = _mean2(z[k], z[k + 3]) - _mean2(z[k + 1], z[k + 4])
            for c in range(2):
                for d in range(3):
                    for q in range(2):
                        x, y = v[c, d, q, 0], v[c, d, q, 1]
                        acc[c, d, q] += abs((x * y).sum()) / np.sqrt((x * x).sum() * (y * y).sum())
            out[b, g] = acc
    return out


def carry_over(samples, last=-1):
    """What CM_coding_dimension_bootstrapping.m returns if it runs through the areas in one go. Its arrays DP_stim and
    DP_choice hold one value per drawn session and are not cleared between areas (line 117 clears others), so an area
    with fewer sessions than an earlier one averages in values left from that area's last bootstrap sample.
    samples: {area: bootstraps x sessions x (true, shuffled)} in the code's order; last: which sample was the last."""
    held, used, out = np.zeros((99, 2)), 0, {}
    for a, x in samples.items():
        n = x.shape[1]
        used = max(used, n)
        out[a] = (x.sum(1) + held[n:used].sum(0)) / used
        held[:n] = x[last]
    return out


# ---------------------------------------------------------------- behaviour in the recordings

OUTCOMES = ["hit", "correct rejection", "miss", "false alarm"]


def outcome_counts(s):
    """Trials per block type (touch, light) and outcome (order of OUTCOMES)."""
    n = np.array([(s["type"] == t).sum() for t in range(12)])
    return np.array([[n[0], n[5], n[2], n[1] + n[3] + n[4]], [n[10], n[8], n[11], n[6] + n[7] + n[9]]])


def mouse_mean(sessions, values):
    """Average over a mouse's sessions; rows are mice in alphabetical order."""
    m = np.array([s["mouse"] for s in sessions])
    return np.array([np.mean(np.asarray(values)[m == k], 0) for k in np.unique(m)])


def lick_curves(s):
    """Right and left licks (scored response) from 10 trials before to 15 after every block switch, by retained
    trial (index 0 is the first trial of the new block): {0 into touch, 1 into light: switches x 2 ports x 26}."""
    lab, starts = blocks_of(s)
    out = {0: [], 1: []}
    for a in starts[1:]:
        i = np.arange(a - 10, a + 16)
        inside = (i >= 0) & (i < s["n"])
        r = s["resp"][np.clip(i, 0, s["n"] - 1)]
        out[int(lab[a] == "Visual")].append(np.where(inside, np.stack([r == 1, r == 2]).astype(float), np.nan))
    return {k: np.array(v) for k, v in out.items()}


def switch_boot(sessions, nboot, seed, resample=True):
    """Lick curves averaged over switches, sessions of a mouse and mice, with mice, sessions and switches
    resampled: nboot x 2 directions x 2 ports x 26."""
    rng = np.random.default_rng(seed)
    curves = [lick_curves(s) for s in sessions]
    mouse = np.array([s["mouse"] for s in sessions])
    groups = [np.flatnonzero(mouse == m) for m in np.unique(mouse)]
    out = np.zeros((nboot, 2, 2, 26))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for b in range(nboot):
            per_mouse = []
            for g in (rng.integers(0, len(groups), len(groups)) if resample else range(len(groups))):
                g = groups[g]
                v = []
                for i in (rng.choice(g, len(g)) if resample else g):
                    v.append([np.nanmean(c[rng.integers(0, len(c), len(c))] if resample else c, 0)
                              if len(c) else np.full((2, 26), np.nan) for c in (curves[i][0], curves[i][1])])
                per_mouse.append(np.nanmean(v, 0))
            out[b] = np.nanmean(per_mouse, 0)
    return out


def first_hits(s):
    """One row per block: touch (True) or light, whether it is the session's first, trials kept, trial of the
    first hit and of the free drop, each counted over the retained trials and with one trial added for every gap
    in time between retained trials (the files do not hold the original trial numbers)."""
    lab, starts = blocks_of(s)
    gap = np.r_[False, s["start"][1:] - s["stop"][:-1] > 0.1]
    number = np.arange(s["n"]) + np.cumsum(gap)
    rows = []
    for a, z in zip(starts, starts[1:] + [s["n"]]):
        touch = lab[a] == "Whisker"
        hit = np.flatnonzero(s["type"][a:z] == (THIT if touch else VHIT))
        cue = np.flatnonzero(s["block"][a:z] == "Change")
        at = lambda i: (i[0] + 1, number[a + i[0]] - number[a] + 1) if len(i) else (np.nan, np.nan)
        rows.append(dict(session=s["name"], mouse=s["mouse"], touch=touch, first=a == 0, trials=z - a,
                         hit_row=at(hit)[0], hit=at(hit)[1], cue_row=at(cue)[0], cue=at(cue)[1]))
    return rows


# ---------------------------------------------------------------- single-session decoders

def rule_data(s, scale=None):
    """Correct trials x units, -100 to 0 ms, and the block type (1 touch). scale: None, "soft" ((x - mean) /
    (range + 5)) or "z" ((x - mean) / (sd + 0.01)), over the single trials of all twelve types."""
    x = s["pre"][:, s["type"] >= 0]
    keep = np.isin(s["type"], CORRECT)
    X = s["pre"][:, keep]
    if scale == "soft":
        X = (X - x.mean(1)[:, None]) / (np.ptp(x, 1) + 5)[:, None]
    elif scale == "z":
        X = (X - x.mean(1)[:, None]) / (x.std(1, ddof=1) + 0.01)[:, None]
    return X.T, (s["type"][keep] < 6).astype(np.int64)


def cv_accuracy(fit_predict, X, y, seed):
    """Accuracy over 10 stratified folds, all held-out trials pooled (MATLAB kfoldLoss)."""
    from sklearn.model_selection import StratifiedKFold
    good = 0
    for tr, te in StratifiedKFold(10, shuffle=True, random_state=seed).split(X, y):
        good += (fit_predict(X[tr], y[tr], X[te]) == y[te]).sum()
    return good / len(y)


def diagonal_lda(X, y, Z):
    """Labels a diagonal linear discriminant gives Z (pooled variances, priors of the training trials)."""
    m0, m1 = X[y == 0].mean(0), X[y == 1].mean(0)
    v = ((X - np.where(y[:, None] == 1, m1, m0)) ** 2).sum(0) / (len(y) - 2)
    w = np.divide(m1 - m0, v, out=np.zeros_like(v), where=v > 1e-9)
    return (Z @ w - (w * (m0 + m1)).sum() / 2 + np.log((y == 1).sum() / (y == 0).sum()) > 0).astype(int)


def linear_svm(X, y, Z):
    from sklearn.svm import SVC
    return SVC(kernel="linear", C=1.0).fit(X, y).predict(Z)


def _forest_job(job):
    """Out-of-bag accuracy of 500 trees, or the accuracy over 10 folds."""
    from sklearn.ensemble import RandomForestClassifier
    X, y, seed, folds = job
    make = lambda **k: RandomForestClassifier(500, random_state=seed, n_jobs=1, **k)
    if folds:
        return cv_accuracy(lambda A, b, Z: make().fit(A, b).predict(Z), X, y, seed)
    return make(oob_score=True).fit(X, y).oob_score_


def forests(jobs):
    """Accuracy of each job (X, y, seed, folds), four at a time."""
    with ProcessPoolExecutor(4, mp_context=multiprocessing.get_context("spawn")) as ex:
        return np.array(list(ex.map(_forest_job, jobs, chunksize=4)))


def stimulus_and_lick_p(s, rng, nperm=200):
    """Clock check: accuracy of decoding the stimulus (0 to 100 ms) and lick against no lick (300 to 600 ms) from
    the session's units, and the share of label permutations that do at least as well."""
    k = s["type"] >= 0
    out = []
    for X, y in ((s["post"][:, k].T, s["som"][k].astype(int)),
                 (s["raw"][:, k, 130:160].mean(-1).T.astype(float), (s["resp"][k] > 0).astype(int))):
        seed = int(rng.integers(2 ** 31))
        a = cv_accuracy(diagonal_lda, X, y, seed)
        null = [cv_accuracy(diagonal_lda, X, rng.permutation(y), seed) for _ in range(nperm)]
        out += [a, (1 + np.sum(np.array(null) >= a)) / (nperm + 1)]
    return out


def within(value, expected, tolerance):
    return np.abs(np.asarray(value) - np.asarray(expected)) <= np.asarray(tolerance) + 1e-9


# ---------------------------------------------------------------- figures

COLORS = ["#257de0", "#f47230", "#00b894", "#f2a600"]             # validated categorical order, light surface
INK, MUTED, GRID, GREY = "#191919", "#666666", "#e4e4e4", "#9c9c9c"


def style():
    import matplotlib as mpl
    mpl.rcParams.update({
        "figure.dpi": 90, "font.size": 9, "text.color": INK, "axes.labelcolor": MUTED, "axes.titlecolor": INK,
        "xtick.color": MUTED, "ytick.color": MUTED, "axes.edgecolor": GREY, "axes.spines.top": False,
        "axes.spines.right": False, "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID,
        "axes.axisbelow": True, "lines.linewidth": 2, "legend.frameon": False, "figure.constrained_layout.use": True,
        "axes.titlesize": 10})


def intervals(ax, rows, labels, printed=None, zero=0.0):
    """Horizontal intervals: rows of (low, value, high), and the paper's printed (low, high) in grey below."""
    for i, (lo, v, hi) in enumerate(rows):
        ax.plot([lo, hi], [i, i], color=COLORS[0], label="this attempt" if i == 0 else None)
        ax.plot(v, i, "o", color=COLORS[0], ms=8, mec="white", mew=2)
        if printed is not None and printed[i] is not None:
            ax.plot(printed[i], [i + 0.28] * 2, color=GREY, label="paper, 95% interval" if i == 0 else None)
    ax.axvline(zero, color=INK, lw=0.8)
    ax.set_yticks(range(len(rows)), labels)
    ax.set_ylim(len(rows) - 0.4, -0.6)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", visible=True)


# ---------------------------------------------------------------- inhibition

def licked(times, a, z):
    return np.array([((x > a) & (x < z)).any() for x in times])


def inhibition_counts(s):
    """Lick outcomes per condition (Inhibition.m, GetBehavInfo and GetBehavInfo_tDetection): {name: bool array}.

    Conditions end in 0 (no light), 1 (light before onset) or 2 (light from onset). Cross-modal task: Hit and FA in
    the touch block (T, right licks) and the light block (V, left licks) from the scored response. Simple task: right
    licks 0 to 2 s after onset on Go and NoGo trials. Laser-only trials: short (0.8 s) trains aligned to the laser
    offset, long (2 s) trains to the laser onset; right licks in the 2 s before the laser and the 2 s after the
    alignment. Trials with a lick from -0.2 to 0.1 s of the alignment are removed; `_all` keeps them."""
    on, dur = np.round(s["opto_on"], 1), np.round(s["opto_off"] - s["opto_on"], 1)
    nostim = ~s["som"] & ~s["vis"]
    # One session (YT080_190503) has its short laser-only trials aligned to the laser onset: realign them.
    shift = np.where(nostim & (on == 0) & (dur == 0.8), 0.8, 0.0)
    rl = [x - d for x, d in zip(s["rlick"], shift)]
    ll = [x - d for x, d in zip(s["llick"], shift)]
    on = np.round(on - shift, 1)
    light = ~np.isnan(on)
    opto = [~light, light & (on < 0), light & (on == 0)]
    cg = licked(rl, -0.2, 0) | licked(rl, 0, 0.1) | licked(ll, -0.2, 0) | licked(ll, 0, 0.1)
    ok = ~cg
    out = {}
    touch, vblock = s["block"] == "Whisker", s["block"] == "Visual"
    for o in range(3):
        if s["task"] == "cross-modal":
            for name, m, port in (("T_hit", touch & s["som"], 1), ("T_fa", touch & s["vis"], 1),
                                  ("V_hit", vblock & s["vis"], 2), ("V_fa", vblock & s["som"], 2),
                                  ("T_cr", touch & s["vis"], 0), ("V_cr", vblock & s["som"], 0)):
                out[f"{name}{o}"] = s["resp"][m & opto[o] & ok] == port
        else:
            r = licked(rl, 0, 2)
            out[f"T_hit{o}"], out[f"T_fa{o}"] = r[s["som"] & opto[o] & ok], r[nostim & opto[o] & ok]
    for name, o, w in (("short", 1, 0.8), ("long", 2, 0.0)):
        for tag, keep in (("", ok), ("_all", True)):
            for bl, bm in (("T", touch), ("V", vblock)):
                m = nostim & opto[o] & bm & keep
                port = rl if bl == "T" else ll
                out[f"{bl}_{name}{tag}_before"] = licked(port, -w - 2, -w)[m]
                out[f"{bl}_{name}{tag}_after"] = licked(port, 0, 2)[m]
    # The simple-task code (GetBehavInfo_tDetection) gives the short trains two versions. Its rows 3 to 5 count licks
    # from the laser onset and remove trials with a right lick around the onset (`_code`). Figure 6j is made from line
    # 219 of photoinhibition_analysis_tactileDetection.m, which takes "after" from the laser offset, trials with a lick
    # around the offset removed, and "before" as in `_code`, trials with a lick around the onset removed (`_split`).
    near = licked(rl, -1.0, -0.8) | licked(rl, -0.8, -0.7)
    m = nostim & opto[1] & touch if s["task"] == "cross-modal" else nostim & opto[1]
    out["T_short_code_before"], out["T_short_code_after"] = licked(rl, -2.8, -0.8)[m & ~near], licked(rl, -0.8, 1.2)[m & ~near]
    out["T_split_before"], out["T_split_after"] = licked(rl, -2.8, -0.8)[m & ~near], licked(rl, 0, 2)[m & ok]
    # The same trials one by one, for the paired bootstrap, and with the licks of the whole session: a row holds the
    # licks from its own trial's start only, and a trial can start less than 2 s before the laser.
    at = s["on"] + shift
    every = np.sort(np.concatenate([x + o for x, o in zip(s["rlick"], s["on"])]))
    inside = lambda a, z: np.searchsorted(every, at + z, "left") > np.searchsorted(every, at + a, "right")
    s["laser_only"] = {"before": licked(rl, -2.8, -0.8)[m], "after": licked(rl, 0, 2)[m], "ok_offset": ok[m], "ok_onset": ~near[m],
                       "before_all_rows": inside(-2.8, -0.8)[m], "after_all_rows": inside(0, 2)[m],
                       "ok_onset_all_rows": ~inside(-1, -0.7)[m]}
    q = s["laser_only"]
    out["T_rows_split_before"], out["T_rows_split_after"] = q["before_all_rows"][q["ok_onset_all_rows"]], q["after_all_rows"][q["ok_offset"]]
    out["T_rows_short_before"], out["T_rows_short_after"] = q["before_all_rows"][q["ok_offset"]], q["after_all_rows"][q["ok_offset"]]
    for w in ("before", "after"):
        out[f"T_all_code_{w}"] = np.r_[out[f"T_short_code_{w}"], out[f"T_long_{w}"]]
    return out


def _draw_mice(sessions, rng, nboot):
    """Mice, then sessions within a mouse: session indices (nboot x mice x sessions), which are used, and how many."""
    mice = sorted({s["mouse"] for s in sessions})
    groups = [[i for i, s in enumerate(sessions) if s["mouse"] == m] for m in mice]
    size, most = np.array([len(g) for g in groups]), max(map(len, groups))
    table = np.array([(g * most)[:most] for g in groups])
    m = rng.integers(0, len(mice), (nboot, len(mice)))
    k = np.floor(rng.random((nboot, len(mice), most)) * size[m][..., None]).astype(int)
    return table[m[..., None], k], np.arange(most) < size[m][..., None], size[m], groups


def change_boot(sessions, terms, rng, nboot=1000, fixed=()):
    """Hierarchical bootstrap of a change in lick probability: mice, sessions within a mouse, trials within a
    condition; averaged over sessions within a mouse, then over mice. terms: [(sign, condition)]. Resampling n
    yes/no trials is a binomial draw. `fixed` conditions are not resampled. Returns the samples and the point
    value (same averages, no resampling)."""
    idx, used, size, groups = _draw_mice(sessions, rng, nboot)
    p = {c: np.array([np.mean(s["counts"][c]) for s in sessions]) for _, c in terms}
    n = {c: np.array([len(s["counts"][c]) for s in sessions]) for _, c in terms}
    point = np.mean([np.mean([sum(sg * p[c][i] for sg, c in terms) for i in g]) for g in groups])
    v = 0.0
    for sg, c in terms:
        v = v + sg * (p[c][idx] if c in fixed else rng.binomial(n[c][idx], p[c][idx]) / n[c][idx])
    return ((v * used).sum(-1) / size).mean(-1), point


def paired_boot(sessions, removal, rng, nboot=1000):
    """As change_boot for the short laser-only trials, but a trial is drawn with both its windows, so that "before" and
    "after" stay paired. removal: "split" (each window with its own trials removed, as line 219 of the code), "offset"
    (both without the trials with a lick around the laser offset) or "none". Returns the samples."""
    idx, used, size, _ = _draw_mice(sessions, rng, nboot)
    share = []
    for s in sessions:                                              # joint shares of 0 no lick, 1 lick, 2 removed
        q = s["laser_only"]
        keep = {"split": (q["ok_onset"], q["ok_offset"]), "offset": (q["ok_offset"],) * 2, "none": (True, True)}[removal]
        b, a = np.where(keep[0], q["before"], 2), np.where(keep[1], q["after"], 2)
        share.append(np.bincount(3 * b + a, minlength=9) / len(b))
    n = np.array([len(s["laser_only"]["before"]) for s in sessions])
    c = rng.multinomial(n[idx], np.array(share)[idx]).reshape(*idx.shape, 3, 3)
    rate = lambda q: q[..., 1] / np.maximum(q[..., 0] + q[..., 1], 1)
    v = rate(c.sum(-2)) - rate(c.sum(-1))
    return ((v * used).sum(-1) / size).mean(-1)


if os.environ.get("NUMBA_NUM_THREADS") is None:
    nb.set_num_threads(min(4, nb.config.NUMBA_NUM_THREADS))
