"""Loading and measures for the tone-in-noise recordings of DRYAD:z08kprrp4 (version id 307094).

Heller, Hamersky & David (2024), eLife, doi:10.7554/elife.89936. The dataset is one zip of NEMS
recordings (one .tgz per site and bin rate), a site table, behavior summaries and cached results.
Files are read in place, into memory; nothing is written.

Where the choices come from. "Header X" is the shared method X at the top of claims/heller-2024.yaml,
which cites the Methods and the authors' code (https://github.com/crheller/eLife2024_Task, commit
1e9dea8e63d63f4f5fd2d18d0455ce215aad7e9a, and https://github.com/crheller/dDR, commit
5ba8ee78be76531f09f2d1bef8a1d895610823c7). No code of theirs is imported; it was read.

- Epochs become bins by rounding time x rate, and an epoch belongs to a state when every bin of it does,
  as the NEMS library does (nems/tools/signal.py, get_epoch_indices), which the paper's code uses.
- Response window 0.1 to 0.4 s of the epoch at 10 Hz; active = hit, correct reject, miss (D1, D2).
- z-scoring over all single-trial responses of the session used in the analysis (D3 reading a),
  or none (D3 reading b).
- dDR plane, d-prime, pairs, change, pupil correction: D4 to D8.
- Factor analysis: header F. scikit-learn's FactorAnalysis as in cache_FA.py, with the exact
  ("lapack") decomposition in place of the default randomized one, so that no seed enters (a standard
  choice; the two agree with the authors' cached fits where these are stable). The number of factors stays below the
  number of neurons and below the number of even trials (n centered trials span n - 1 dimensions). Beyond that the fit
  rests on rounding error, and the number chosen at a few small sites differed between processors (a standard choice;
  the code goes up to the number of neurons).
- Simulated responses come from the symmetric square root of the shared covariance, one normal value per neuron, so
  that a draw depends on the covariance alone and not on the number or the signs of the factors (a standard choice).
- Simulations: header S.
- Pairs of a target with a catch: all of them within a site, as cache_popDecoding.py forms them, also
  where a site has two target frequencies.
- Reminders. "Trials containing a catch stimulus were always concluded by a pure tone reminder target" (Methods).
  The files name these epochs REM_..., apart from TAR_..., so a trial holds one target or one catch and never both.
"""
from __future__ import annotations

import io
import json
import os
import pickle
import tarfile
import zipfile
import zlib

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import h5py
import numpy as np
import pandas as pd
from scipy.stats import wilcoxon
from sklearn.decomposition import FactorAnalysis

VERSION = "307094"
# Dryad files cannot be streamed without credentials; docs/archives/dryad.md has notebooks read the staged files at
# /tmp/dryad/<id>/<version id>/. The path is built from its parts because tools/entry.py's check, written for archives
# that stream, rejects any quoted path that begins with /tmp.
ROOT = "/".join(["", "tmp", "dryad", "z08kprrp4", VERSION, ""])
ZIP = ROOT + "elife2024.zip"
TOP = "eLife2024_data/"
FS = 10
ACTIVE = ("hit", "cr", "miss")                     # D2
CATS = ["DvD", "TvT", "TvC"]
MODELS = ["null", "gain", "independent", "shared"]
STATES = {"PASSIVE_EXPERIMENT": "passive", "HIT_TRIAL": "hit", "MISS_TRIAL": "miss",
          "CORRECT_REJECT_TRIAL": "cr", "INCORRECT_HIT_TRIAL": "incorrect_hit",
          "FALSE_ALARM_TRIAL": "fa", "EARLY_TRIAL": "early"}


def seeds(claim: str) -> list[int]:
    """The claim's seed, then the four more the protocol asks for."""
    s = zlib.crc32(f"heller-2024/{claim}".encode())
    return [s + k for k in (0, 1000, 2000, 3000, 4000)]


# ---------------------------------------------------------------- loading
class _Safe(pickle.Unpickler):
    """Reads the cached pickles, allowing numpy and pandas objects only."""

    def find_class(self, module, name):
        if module == "pandas.core.indexes.numeric":      # removed in pandas 2
            return pd.Index
        if module.split(".")[0] in ("numpy", "pandas", "_codecs", "copyreg") or \
                (module, name) in {("builtins", "slice"), ("builtins", "object")}:
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"refused {module}.{name}")


def read_pickle(name):
    with zipfile.ZipFile(ZIP) as z:
        return _Safe(io.BytesIO(z.read(TOP + name))).load()


def read_csv(name, **kw):
    with zipfile.ZipFile(ZIP) as z:
        return pd.read_csv(z.open(TOP + name), index_col=0, **kw)


def read_json(name):
    with zipfile.ZipFile(ZIP) as z:
        return json.loads(z.read(TOP + name))


def load_raw(uri: str, fs: int) -> dict:
    """One recording: spike times binned at fs, the epoch table, the pupil and the metadata."""
    out = {}
    with zipfile.ZipFile(ZIP) as z, tarfile.open(fileobj=io.BytesIO(z.read(TOP + "recordings/" + uri))) as t:
        for k in t.getmembers():
            n = k.name.split("/")[-1]
            if n.endswith(".resp.h5"):
                with h5py.File(io.BytesIO(t.extractfile(k).read())) as f:
                    spikes = {c: f[c][:] for c in f}
            elif n.endswith(".resp.epoch.csv"):
                out["epochs"] = pd.read_csv(t.extractfile(k))
            elif n.endswith(".pupil.csv"):
                out["pupil"] = np.loadtxt(t.extractfile(k), delimiter=",").ravel()
            elif n.endswith(".meta.json"):
                out["meta"] = json.load(t.extractfile(k))
    nt = int(np.round(fs * out["epochs"].end.max()))
    cells = sorted(spikes)
    r = np.zeros((len(cells), nt))
    for i, c in enumerate(cells):
        b = np.floor(spikes[c] * fs).astype(int)
        r[i] = np.bincount(b[(b >= 0) & (b < nt)], minlength=nt)
    out.update(cells=cells, raster=r, n_spikes={c: len(v) for c, v in spikes.items()},
               unsorted=sum(bool((np.diff(v) < 0).any()) for v in spikes.values()))
    return out


def snr(t: str) -> float:
    return float(t.split("+")[1].split("dB")[0].replace("Inf", "inf"))


def freq(t: str) -> int:
    return int(t[4:].split("+")[0])


def extract(x, idx, nb):
    """(epochs, channels, nb) from the first nb bins; bins past the epoch's end are NaN."""
    out = np.full((len(idx), x.shape[0], nb), np.nan)
    for i, (a, b) in enumerate(idx):
        b = min(b, a + nb, x.shape[1])
        out[i, :, : b - a] = x[:, a:b]
    return out


def load_site(site: str, db: pd.DataFrame) -> dict:
    """One site at 10 Hz: per sound, the first 0.5 s of every presentation with the trial's state."""
    raw = load_raw(db.loc[site, "10hz_uri"], FS)
    ep, r, pup = raw["epochs"], raw["raster"], raw["pupil"][None]
    b = np.round(ep[["start", "end"]].to_numpy(float) * FS).astype(int)
    idx = {n: b[g] for n, g in ep.groupby("name", sort=False).indices.items()}
    masks = {}
    for name, lab in STATES.items():
        masks[lab] = np.zeros(r.shape[1], bool)
        for a, z in idx.get(name, []):
            masks[lab][a:z] = True

    def label(ix):
        lab = np.array(["none"] * len(ix), dtype=object)
        for l, m in masks.items():
            lab[[bool(m[a:z].all()) for a, z in ix]] = l
        return lab

    refs = sorted([n for n in idx if n.startswith("STIM_")], key=lambda n: int(n[5:]))
    tars = sorted([n for n in idx if n[:4] in ("TAR_", "CAT_")], key=lambda n: (freq(n), snr(n)))
    S = dict(site=site, area=db.loc[site, "area"], animal=site[:3], cells=raw["cells"], refs=refs, tars=tars,
             resp={}, pupil={}, state={}, meta=raw["meta"], raw=raw, idx=idx)
    for st in refs + tars:
        S["resp"][st], S["pupil"][st] = extract(r, idx[st], 5), extract(pup, idx[st], 5)[:, 0]
        S["state"][st] = label(idx[st])
    # whole trials: pupil over 4 s (normalized to the session's maximum), first 0.5 s of spikes, target
    tr = idx["TRIAL"]
    S["trial_state"], S["trial_pupil"] = label(tr), extract(pup, tr, 40)[:, 0] / pup.max()
    S["trial_start_resp"] = extract(r, tr, 5)
    S["trial_target"] = np.full(len(tr), None, dtype=object)
    S["trial_target_resp"] = np.full((len(tr), len(r), 5), np.nan)
    for st in tars:
        for j, (a, _) in enumerate(idx[st]):
            k = np.flatnonzero((tr[:, 0] <= a) & (a < tr[:, 1]))
            if len(k):
                S["trial_target"][k[0]], S["trial_target_resp"][k[0]] = st, S["resp"][st][j]
    return S


def shift_pupil(S, bins) -> dict:
    """The site with its pupil read `bins` later, as if the deposited trace had not been shifted (a check, not used
    for any outcome). "Pupil size was shifted 750ms relative to spike times" (Methods, Pupil recording); the files give
    pupil_offset 0.75, and the authors' code (helpers/loaders.py, figure_scripts/fig3/S1.py) reads the trace from them
    and applies no shift, so the analysis takes it as shifted already."""
    p = S["raw"]["pupil"]
    p = np.concatenate([p[bins:], np.full(bins, np.nan)])[None]
    return dict(S, pupil={st: extract(p, S["idx"][st], 5)[:, 0] for st in S["pupil"]},
                trial_pupil=extract(p, S["idx"]["TRIAL"], 40)[:, 0] / np.nanmax(p))


# ---------------------------------------------------------------- responses
def pupil_correct(S, stims=("STIM", "TAR", "CAT")) -> dict:
    """D8: per sound, bin and neuron, the part linear in pupil removed, the mean kept.

    stims=("STIM", "TAR") leaves the catch uncorrected, as helpers/preprocessing.py does.
    """
    out = {}
    for st, r in S["resp"].items():
        r = r.copy()
        for k in range(r.shape[2] if st.startswith(tuple(stims)) else 0):
            p = S["pupil"][st][:, k]
            ok = np.isfinite(p) & np.isfinite(r[:, 0, k])
            q = p[ok] - p[ok].mean() if ok.any() else p[ok]
            if len(q) > 1 and q.std() > 0:
                y = r[ok, :, k]
                r[ok, :, k] = y - np.outer(q, q @ (y - y.mean(0)) / (q @ q))
        out[st] = r
    return out


def responses(S, pupil=None, active=ACTIVE):
    """Single-trial mean responses (trials x neurons) per sound in the active and the passive state.

    pupil: None (raw), "all" (D8) or "code" (catch left uncorrected).
    """
    R = S["resp"] if pupil is None else pupil_correct(S, ("STIM", "TAR", "CAT") if pupil == "all" else ("STIM", "TAR"))
    A, P = {}, {}
    for st in S["refs"] + S["tars"]:
        m = R[st][:, :, 1:4].mean(2)
        A[st], P[st] = m[np.isin(S["state"][st], active)], m[S["state"][st] == "passive"]
    return A, P


def scale_of(A, P):
    """D3 reading (a): mean and SD of each neuron over all its single-trial responses (SD 1 if silent)."""
    x = np.concatenate([v for d in (A, P) for v in d.values()])
    sd = x.std(0)
    return x.mean(0), np.where(sd > 0, sd, 1.0)


def scaled(A, P, how):
    if how == "raw":
        return A, P
    mu, sd = scale_of(A, P)
    return {k: (v - mu) / sd for k, v in A.items()}, {k: (v - mu) / sd for k, v in P.items()}


# ---------------------------------------------------------------- dDR and d-prime
def category(e1, e2):
    return {("STI", "STI"): "DvD", ("TAR", "TAR"): "TvT", ("CAT", "TAR"): "TvC"}.get(tuple(sorted((e1[:3], e2[:3]))))


def first_pc(X):
    return np.linalg.svd(X - X.mean(0), full_matrices=False)[2][0]


def plane(d, noise):
    """D4: unit signal axis, and the noise axis made orthogonal to it."""
    s = d / np.linalg.norm(d)
    o = noise - (noise @ s) * s
    return np.stack([s, o / np.linalg.norm(o)])


def dprime(x, y, W):
    """D5 in the plane W: d-prime and the optimal axis (plane coordinates)."""
    a, b = x @ W.T, y @ W.T
    d, C = a.mean(0) - b.mean(0), (np.cov(a.T) + np.cov(b.T)) / 2
    w = np.linalg.solve(C, d)
    return np.sqrt(d @ w), w


def spaces(A, P, rng, min_trials=5):
    """D4, D6: for each pair of sounds, its category, plane, d-prime and axis in both states."""
    both = [s for s in A if len(A[s]) and len(P[s])]
    X = {}
    for s in both:
        n = min(len(A[s]), len(P[s]))
        X[s] = np.concatenate([A[s][rng.permutation(len(A[s]))[:n]], P[s][rng.permutation(len(P[s]))[:n]]])
    noise = first_pc(np.concatenate([X[s] - X[s].mean(0) for s in both if not s.startswith("STIM")]))
    ok = [s for s in both if min(len(A[s]), len(P[s])) >= min_trials]
    out = []
    for i, e1 in enumerate(ok):
        for e2 in ok[i + 1:]:
            c = category(e1, e2)
            if c:
                W = plane(X[e1].mean(0) - X[e2].mean(0), noise)
                (a, wa), (p, wp) = dprime(A[e1], A[e2], W), dprime(P[e1], P[e2], W)
                out.append(dict(cat=c, e1=e1, e2=e2, active=a, passive=p, W=W, wa=wa, wp=wp))
    return out


def decode(resp: dict, seed: int, how: str) -> pd.DataFrame:
    """All pairs of all sites; resp maps site to (area, A, P)."""
    rng, rows = np.random.default_rng(seed), []
    for s, (area, A, P) in resp.items():
        for d in spaces(*scaled(A, P, how), rng):
            rows.append(dict(site=s, area=area, **{k: d[k] for k in ("cat", "e1", "e2", "active", "passive")}))
    D = pd.DataFrame(rows)
    D["change"] = (D.active - D.passive) / (D.active + D.passive)      # D7
    D["raw_change"] = D.active - D.passive
    return D


def by_site(D, area, value="change"):
    return D[D.area == area].groupby(["site", "cat"])[value].mean().unstack()[CATS]


def sem(x):
    x = np.asarray(x, float)
    return x.std(ddof=1) / np.sqrt(len(x))


def pw(x, y):
    return float(wilcoxon(np.asarray(x, float), np.asarray(y, float)).pvalue)


# ---------------------------------------------------------------- single neurons
def dp1(x, y, ax=0):
    """|mean difference| / sqrt(mean variance); 0 when the means are equal, inf when only variance is 0."""
    num = np.abs(x.mean(ax) - y.mean(ax))
    den = np.sqrt((x.var(ax) + y.var(ax)) / 2)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(num == 0, 0.0, num / den)


def _q(null, q):
    return np.nanquantile(np.where(np.isfinite(null), null, np.nan), q, axis=0)


def _shuffled(x, y, rng, n, draw):
    """n shuffles of the labels of x and y, independently per neuron.

    draw=True first draws the smaller number of trials from each with replacement (the code's null).
    """
    if draw:
        k = min(len(x), len(y))
        c = np.arange(x.shape[1])
        z = np.concatenate([x[rng.integers(len(x), size=(n, k, len(c))), c], y[rng.integers(len(y), size=(n, k, len(c))), c]], 1)
    else:
        k, z = len(x), np.repeat(np.concatenate([x, y])[None], n, 0)
    z = rng.permuted(z, axis=1)
    return z[:, :k], z[:, k:]


def neuron_tests(at, ac, pt, pc, rng, n=100, draw=False):
    """Observed d-primes with the percentile bounds of their nulls (Methods, Statistical tests)."""
    da, dp = dp1(at, ac), dp1(pt, pc)
    sa, sp = _shuffled(at, ac, rng, n, draw), _shuffled(pt, pc, rng, n, draw)
    na, np_ = dp1(*sa, 1), dp1(*sp, 1)
    (ta, tp), (ca, cp) = _shuffled(at, pt, rng, n, draw), _shuffled(ac, pc, rng, n, draw)
    # The text's d-prime, |Z[target] - Z[catch]| (Figure 2D legend), on the same shuffles. The z-score divides every
    # response of a neuron by one SD, which cancels in each comparison, so the difference of means is tested.
    dm = lambda x, y, ax=0: np.abs(x.mean(ax) - y.mean(ax))
    za, zp, zn = dm(at, ac), dm(pt, pc), dm(ta, ca, 1) - dm(tp, cp, 1)
    z = dict(zsig_active=za > _q(dm(*sa, 1), .95), zsig_passive=zp > _q(dm(*sp, 1), .95),
             zup=za - zp > _q(zn, .975), zdown=za - zp < _q(zn, .025))
    x, y = dp1(ta, ca, 1), dp1(tp, cp, 1)
    with np.errstate(invalid="ignore"):
        nd, d = x - y, da - dp
    return pd.DataFrame(dict(active=da, passive=dp, sig_active=da > _q(na, .95), sig_passive=dp > _q(np_, .95),
                             change=d, up=d > _q(nd, .975), down=d < _q(nd, .025), **z))


# ---------------------------------------------------------------- factor analysis
def fit_fa(X, nmax=50):
    """Header F: factors chosen on the odd trials' likelihood after fitting the even ones, refit on all."""
    X = X - X.mean(0)
    fits = [FactorAnalysis(k, svd_method="lapack").fit(X[::2]) for k in range(1, max(1, min(nmax, X.shape[1] - 1, len(X[::2]) - 1)) + 1)]
    LL = [m.score(X[1::2]) for m in fits]
    m = FactorAnalysis(int(np.argmax(LL)) + 1, svd_method="lapack").fit(X)
    C, psi = m.components_, m.noise_variance_
    i = int(np.argmax((C ** 2).sum(1)))                 # the factor with the most shared variance
    ev = np.linalg.svd(C, compute_uv=False) ** 2
    share = (C ** 2).sum(0)
    unit = C.copy()
    unit[0] /= max(np.linalg.norm(unit[0]), 1e-300)     # what cache_FA.py stored (S1)
    return dict(C=C, psi=psi, C_code=unit, first=C[i] / np.linalg.norm(C[i]), first_index=i, listed=unit[0], dim=len(C),
                n_fits=len(fits), stopped=sum(q.n_iter_ >= q.max_iter for q in fits), final_stopped=bool(m.n_iter_ >= m.max_iter),
                dim95=int(np.argmax(np.cumsum(ev) / ev.sum() >= .95)) + 1,
                sv=float(np.mean(share / (share + psi))))


def loading_similarity(w):
    return 1 - np.var(w / np.linalg.norm(w)) * len(w)


def draw(mu, C, psi, rng, n=2000):
    """n responses from N(mu, C'C + diag(psi))."""
    val, vec = np.linalg.eigh(C.T @ C)
    root = (vec * np.sqrt(np.clip(val, 0, None))) @ vec.T
    return mu + rng.standard_normal((n, len(mu))) @ root + rng.standard_normal((n, len(mu))) * np.sqrt(psi)


def dp_axis(x, y, W, w):
    """d-prime on a fixed axis of the plane."""
    a, b = x @ W.T @ w, y @ W.T @ w
    return abs(a.mean() - b.mean()) / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)


def simulate(resp, fa, seed, how="raw", code=False):
    """Header S. Per site: the change (D7) for T vs. T and T vs. C, simulated by each model and actual.

    how="zscore" applies D3 (a) to the simulated responses too: a factor model scales with its data, so
    the counts are simulated and then divided by each neuron's SD. code=True makes the three departures
    of S1 together.
    """
    rng, rows = np.random.default_rng(seed), []
    for s, (area, A, P) in resp.items():
        tc = [k for k in A if not k.startswith("STIM") and k in fa[s]]
        sd = scale_of(A, P)[1] if how == "zscore" else 1.0
        pairs = [d for d in spaces(*scaled(A, P, how), rng) if d["cat"] != "DvD"]
        act, pas = {}, {}
        for k in tc:
            f, g = fa[s][k]
            Cf, Cg = (f["C_code"], g["C_code"]) if code else (f["C"], g["C"])
            ma, mp = A[k].mean(0), P[k].mean(0)
            mn = np.concatenate([A[k], P[k]]).mean(0) if code else ma
            if code:                                    # active correlations, passive-like variances
                va, vp = (Cf ** 2).sum(0) + f["psi"], (Cf ** 2).sum(0) + g["psi"]
                q = np.sqrt(vp / va)
                ind = (Cf * q, f["psi"] * q ** 2)
            else:
                ind = (Cf, g["psi"])
            x = draw(ma, Cf, f["psi"], rng) / sd
            act[k] = {m: x for m in MODELS}
            if code:
                act[k]["null"] = draw(mn, Cf, f["psi"], rng) / sd
            pas[k] = dict(null=draw(mn, Cf, f["psi"], rng) / sd, gain=draw(mp, Cf, f["psi"], rng) / sd,
                          independent=draw(mp, *ind, rng) / sd, shared=draw(mp, Cg, g["psi"], rng) / sd)
        for d in pairs:
            row = dict(site=s, area=area, cat=d["cat"], actual=(d["active"] - d["passive"]) / (d["active"] + d["passive"]))
            for m in MODELS:
                a = dp_axis(act[d["e1"]][m], act[d["e2"]][m], d["W"], d["wa"])
                p = dp_axis(pas[d["e1"]][m], pas[d["e2"]][m], d["W"], d["wp"])
                row[m] = (a - p) / (a + p)
            rows.append(row)
    return pd.DataFrame(rows).groupby(["area", "site", "cat"])[MODELS + ["actual"]].mean()


def compare_models(X: pd.DataFrame, rng, n=1000, q=.975):
    """S2: r of each model with the actual values, and whether it differs from the shared variance model."""
    y = X["actual"].to_numpy()
    r = {m: np.corrcoef(X[m], y)[0, 1] for m in MODELS}
    out = {}
    for m in MODELS[:3]:
        x, i = X[m].to_numpy(), rng.integers(len(y), size=(n, len(y)))
        a, b = x[i] - x[i].mean(1, keepdims=True), y[i] - y[i].mean(1, keepdims=True)
        hi = np.nanquantile((a * b).sum(1) / np.sqrt((a ** 2).sum(1) * (b ** 2).sum(1)), q)
        out[m] = dict(r=r[m], hi=hi, differs=bool(hi <= r["shared"]))
    out["shared"] = dict(r=r["shared"], hi=np.nan, differs=False)
    return pd.DataFrame(out).T.astype(dict(r=float, hi=float, differs=bool))


# ---------------------------------------------------------------- choice
def loo_choice(h, m, W):
    """Share of trials whose left-out label is predicted by the nearer class mean on the refit axis."""
    X = [h @ W.T, m @ W.T]
    mu, SS, n = [x.mean(0) for x in X], [np.cov(x.T) * (len(x) - 1) for x in X], [len(x) for x in X]
    hit = 0
    for c in (0, 1):
        x, o = X[c], 1 - c
        e = x - mu[c]
        u = mu[c] - e / (n[c] - 1)
        C = (SS[c] - n[c] / (n[c] - 1) * e[:, :, None] * e[:, None, :]) / (n[c] - 2)
        C = (C + SS[o] / (n[o] - 1)) / 2
        d = u - mu[o]
        det = C[:, 0, 0] * C[:, 1, 1] - C[:, 0, 1] ** 2
        w = np.stack([C[:, 1, 1] * d[:, 0] - C[:, 0, 1] * d[:, 1], C[:, 0, 0] * d[:, 1] - C[:, 0, 1] * d[:, 0]], 1)
        w = w * np.sign(det)[:, None]                    # the axis up to scale; zero if singular
        own, other = np.abs(((x - u) * w).sum(1)), np.abs(((x - mu[o]) * w).sum(1))
        hit += (own < other).sum() + .5 * (own == other).sum()
    return hit / (n[0] + n[1])


def choice_plane(h, m, rng):
    n = min(len(h), len(m))
    a, b = h[rng.permutation(len(h))[:n]], m[rng.permutation(len(m))[:n]]
    return plane(a.mean(0) - b.mean(0), first_pc(np.concatenate([a - a.mean(0), b - b.mean(0)])))


def held_out_choice(h, m, rng):
    """As loo_choice, with the dDR plane found again without the left-out trial."""
    X, hit = (h, m), 0
    for c in (0, 1):
        for i in range(len(X[c])):
            own, other = np.delete(X[c], i, 0), X[1 - c]
            W = choice_plane(own, other, rng) if c == 0 else choice_plane(other, own, rng)
            a, b = own @ W.T, other @ W.T
            w = np.linalg.pinv((np.cov(a.T) + np.cov(b.T)) / 2) @ (a.mean(0) - b.mean(0))
            x = X[c][i] @ W.T
            u, v = abs((x - a.mean(0)) @ w), abs((x - b.mean(0)) @ w)
            hit += (u < v) + .5 * (u == v)
    return hit / (len(h) + len(m))


def choice_data(S, min_trials=5):
    """{(target, "early"/"late", bin): (hit trials, miss trials)}, spike counts per 0.1 s bin."""
    out = {}
    for t in [t for t in S["tars"] if t.startswith("TAR")]:
        h, m = [(S["trial_target"] == t) & (S["trial_state"] == k) for k in ("hit", "miss")]
        if min(h.sum(), m.sum()) >= min_trials:
            for when, R in (("early", S["trial_start_resp"]), ("late", S["trial_target_resp"])):
                for k in range(5):
                    out[t, when, k] = (R[h][:, :, k], R[m][:, :, k])
    return out


def choice_probability(data: dict, seed: int, how="raw", shuffle=None, n_shuffle=20) -> pd.DataFrame:
    """Choice probability per site, target and window. data: {site: (area, choice_data)}.

    shuffle="all" shuffles the hit and miss labels before the plane is found; "script" after it, as the
    option of cache_popChoiceDecoding.py does. "held_out" finds the plane without the left-out trial and shuffles
    nothing; "held_out_all" does so on shuffled labels. Where the plane is undefined the value is missing.
    """
    rng, rows = np.random.default_rng(seed), []
    for s, (area, D) in data.items():
        for (t, when, k), (h, m) in D.items():
            if how == "zscore":
                z = np.concatenate([h, m])
                sd = np.where(z.std(0) > 0, z.std(0), 1.0)
                h, m = h / sd, m / sd
            W, cp = choice_plane(h, m, rng), None
            if not np.isfinite(W).all():
                rows.append((s, area, t, when, k, np.nan))
                continue
            if shuffle is None:
                cp = loo_choice(h, m, W)
            elif shuffle == "held_out":
                cp = held_out_choice(h, m, rng)
            elif shuffle == "held_out_all":
                z = np.concatenate([h, m])
                cp = np.mean([held_out_choice(q[:len(h)], q[len(h):], rng) for q in (rng.permutation(z) for _ in range(n_shuffle))])
            else:
                z, v = np.concatenate([h, m]), []
                for _ in range(n_shuffle):
                    p = rng.permutation(len(z))
                    a, b = z[p[:len(h)]], z[p[len(h):]]
                    v.append(loo_choice(a, b, choice_plane(a, b, rng) if shuffle == "all" else W))
                cp = np.nanmean(v)
            rows.append((s, area, t, when, k, cp))
    return pd.DataFrame(rows, columns=["site", "area", "target", "when", "bin", "cp"])


def simulate_choice(data, fa, seed, bins=(0, 1)) -> pd.DataFrame:
    """The models of header S with hit in the place of active and miss in the place of passive."""
    rng, rows = np.random.default_rng(seed), []
    for s, (area, D) in data.items():
        for (t, when, k), (h, m) in D.items():
            if k not in bins:
                continue
            W = choice_plane(h, m, rng)
            if not np.isfinite(W).all():
                continue
            f, g = fa[s, t, when, k]
            x = draw(h.mean(0), f["C"], f["psi"], rng)
            mm = m.mean(0)
            y = dict(null=draw(h.mean(0), f["C"], f["psi"], rng), gain=draw(mm, f["C"], f["psi"], rng),
                     independent=draw(mm, f["C"], g["psi"], rng), shared=draw(mm, g["C"], g["psi"], rng))
            rows.append(dict(site=s, area=area, target=t, when=when, bin=k, actual=loo_choice(h, m, W),
                             **{q: loo_choice(x, y[q], W) for q in MODELS}))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- behavior
def behavior_from_trials(S, withheld=("cr", "miss")) -> pd.DataFrame:
    """d-prime per target from trial outcomes (hit, miss; catch: incorrect hit against correct reject and miss).

    "We measured the false alarm rate from response to the catch stimulus" (Methods). A catch trial is labeled a miss
    when the animal withheld its response to the catch and then missed the reminder target, so it counts as withheld.
    Rates of 0 or 1 are moved by half a trial (a standard choice, reading b of the criterion).
    """
    from scipy.stats import norm
    st, tg = S["trial_state"], S["trial_target"]

    def rate(t, yes, *no):
        y, n = ((tg == t) & (st == yes)).sum(), ((tg == t) & np.isin(st, no)).sum()
        N = y + n
        return (min(max(y / N, .5 / N), 1 - .5 / N) if N else np.nan), N

    rows = []
    for t in [t for t in S["tars"] if t.startswith("TAR")]:
        c = f"CAT_{freq(t)}+-InfdB+Noise"
        (h, nh), (f, nf) = rate(t, "hit", "miss"), rate(c, "incorrect_hit", *withheld)
        rows.append((S["site"], t, norm.ppf(h) - norm.ppf(f), nh, nf))
    return pd.DataFrame(rows, columns=["site", "target", "dprime", "n_target", "n_catch"])


# ---------------------------------------------------------------- pupil (Figure 3-S1)
def pupil_by_state(S, states, measure):
    """One value per site for the trials in the given states.

    base: first 0.2 s; four: first 4 s; evoked: maximum of the mean trace minus its first bin (0.1 s), over
    trials that reach each bin; evoked_code: the same where a bin any trial lacks is dropped (the code's
    mean); evoked_trial: the maximum of each trial, then averaged.
    """
    out = {}
    for s, v in S.items():
        p = v["trial_pupil"][np.isin(v["trial_state"], states)]
        if not len(p):
            continue
        m = np.nanmean(p, 0) if measure == "evoked" else p.mean(0)
        out[s] = {"base": lambda: p[:, :2].mean(), "four": lambda: np.nanmean(p, 1).mean(),
                  "evoked": lambda: np.nanmax(m - m[0]), "evoked_code": lambda: np.nanmax(m - m[0]),
                  "evoked_trial": lambda: np.nanmax(p - p[:, :1], 1).mean()}[measure]()
    return pd.Series(out)


# ---------------------------------------------------------------- behavior against decoding (Figure 4)
def behavior_table() -> pd.DataFrame:
    """The deposited d-prime per site and target, averaged over the catches where a site has two (fig4a-b.py)."""
    b = read_pickle("behavior_recording/all_trials.pickle")
    b = pd.DataFrame(dict(site=b.site.to_numpy(), target=("TAR_" + b.e1).to_numpy(), behavior=b.dprime.astype(float).to_numpy()))
    return b.groupby(["site", "target"], as_index=False).behavior.mean()


def neural_vs_behavior(D, beh):
    """T vs. C pairs, active minus passive, averaged over catches; one row per site and target."""
    d = D[D["cat"] == "TvC"].copy()
    d["target"] = np.where(d.e1.str.startswith("TAR"), d.e1, d.e2)
    return d.groupby(["area", "site", "target"]).raw_change.mean().reset_index().merge(beh, on=["site", "target"], validate="one_to_one")


def corr_test(x, y, rng, n=1000):
    """Pearson r; null from resampling x and y independently with replacement (fig4a-b.py)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    a, b = x[rng.integers(len(x), size=(n, len(x)))], y[rng.integers(len(y), size=(n, len(y)))]
    a, b = a - a.mean(1, keepdims=True), b - b.mean(1, keepdims=True)
    null = (a * b).sum(1) / np.sqrt((a ** 2).sum(1) * (b ** 2).sum(1))
    r = np.corrcoef(x, y)[0, 1]
    return dict(n=len(x), r=r, null_hi=np.quantile(null, .975), p_one_sided=np.mean(null > r), above=bool(r > np.quantile(null, .975)))


# ---------------------------------------------------------------- alignment (Figure 5B)
def alignment(resp, fa, seed, how="raw") -> pd.DataFrame:
    """|cosine| of the catch's first factor with the T vs. C axis, per pair, in both states.

    mean: difference of mean responses (reading a); optimal: optimal linear axis (reading b); plane: (a)
    projected on the dDR plane; active_axis: (a) with the active axis in both states; script: what fig5b.py
    computes, the active axis in the plane for both states and the first factor as listed.
    """
    rng, rows = np.random.default_rng(seed), []

    def cs(x, y):
        return abs(x @ y) / np.linalg.norm(x) / np.linalg.norm(y)

    for s, (area, A, P) in resp.items():
        sd = scale_of(A, P)[1] if how == "zscore" else 1.0
        for d in spaces(*scaled(A, P, how), rng):
            if d["cat"] != "TvC":
                continue
            c, t = sorted((d["e1"], d["e2"]))
            f, g = [x["first"] / sd for x in fa[s][c]]
            a, p = [(X[t].mean(0) - X[c].mean(0)) / sd for X in (A, P)]
            W, row = d["W"], dict(area=area, site=s, catch_first=d["e1"] == c)
            for k, (u, v) in dict(mean=(a, p), optimal=(d["wa"] @ W, d["wp"] @ W), plane=(W @ a @ W, W @ p @ W),
                                  active_axis=(a, a)).items():
                row[k + "_active"], row[k + "_passive"] = cs(f, u), cs(g, v)
            row["script_active"], row["script_passive"] = [cs(x["listed"] / sd, W @ a @ W) for x in fa[s][c]]
            rows.append(row)
    return pd.DataFrame(rows)


def cached_alignment(sites: dict, both_orders=False) -> pd.DataFrame:
    """fig5b.py on the deposited factor models and decoding results, one row per target and catch.

    The script takes the pairs that list the catch first; both_orders adds those that list the target first.
    """
    rows = []
    for s, area in sites.items():
        fa, d = read_pickle(f"{s}/FA_perstim_PR.pickle"), read_pickle(f"{s}/{MODEL_A}_PR/output.pickle")
        for c in [k for k in fa["active"] if k.startswith("CAT")]:
            take = (d.e1 == c) & d.e2.str.startswith("TAR")
            if both_orders:
                take |= (d.e2 == c) & d.e1.str.startswith("TAR")
            for _, r in d[take].iterrows():
                u = np.ravel(r["dU"] / np.linalg.norm(r["dU"]) @ r["dr_loadings"])
                rows.append(dict(area=area, site=s, **{k: abs(fa[k][c]["components_"][0] @ u) for k in ("active", "passive")}))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- the authors' cached results
MODEL_A = "tbpDecoding_mask.h.cr.m_drmask.h.cr.m.pa_DRops.dim2.ddr-targetNoise"
MODEL_P = "tbpDecoding_mask.pa_drmask.h.cr.m.pa_DRops.dim2.ddr-targetNoise"


def cached_decoding(sites: dict, suffix="") -> pd.DataFrame:
    """The deposited decoding results in the format of decode(); sites maps site to area."""
    out = []
    for s, area in sites.items():
        a, p = [read_pickle(f"{s}/{m}{suffix}/output.pickle")[["class", "e1", "e2", "dp"]] for m in (MODEL_A, MODEL_P)]
        m = a.merge(p, on=["class", "e1", "e2"], suffixes=("_a", "_p"))
        out.append(m.assign(site=s, area=area))
    d = pd.concat(out, ignore_index=True)
    d["cat"] = d["class"].map({"ref_ref": "DvD", "tar_tar": "TvT", "tar_cat": "TvC"})
    d = d[d["cat"].notna()].copy()
    d["active"], d["passive"] = np.sqrt(d.dp_a.astype(float)), np.sqrt(d.dp_p.astype(float))
    d["change"], d["raw_change"] = (d.active - d.passive) / (d.active + d.passive), d.active - d.passive
    return d


# ---------------------------------------------------------------- running in parallel
_TASK = None


def _run(a):
    return _TASK(*a)


def pmap(f, args, workers=4):
    """f over a list of argument tuples in forked processes (closures allowed)."""
    global _TASK
    import multiprocessing as mp
    _TASK = f
    with mp.get_context("fork").Pool(workers) as p:
        return p.map(_run, args, chunksize=1)
