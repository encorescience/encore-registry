"""Loading CRCNS infe-1 and the estimators of Kanitscheider, Coen-Cagli, Kohn & Pouget (2015).

The data set (doi:10.6080/K0PK0D3B) holds two MATLAB files, read here in place from the public
S3 bucket crcnsarchive over range requests (docs/archives/crcns.md):

- ``infe-1/V1data.mat``: spike counts of the macaque V1 population, one 900 x 51 (trials x units)
  uint8 array per condition, ``V1data_ORI{0,1,2}_NOISE{0,1}``, and the orientations ``ORI0``,
  ``ORI1``, ``ORI2`` in radians (-7, 0 and 14 deg).
- ``infe-1/BCFisher_Release_1.zip``: the authors' MATLAB code and ``ModelData.mat``, the synthetic
  responses ``resp`` (50 neurons x 2 orientations x 100,000 trials, uint8) of the model of Methods
  section 8, and the ground truths ``FI_TRUE``, ``FI_TRUE_SHUF`` and ``FI_TRUE_DIAG``.

Where each parameter comes from:

- ``bc_fisher``: Eq 2 of the paper; the code's BCFisher.m (pinv of the pooled unbiased
  covariance, the same correction) is followed line by line.
- ``bc_shuffle``: Eq 6, as BCFisherShuf.m, which also drops neurons with zero variance in the
  sample (the code's comment: "remove neurons with 0 variance (eg due to no spikes)").
- ``bc_diag``: Eq 29, as BCFisherDiag.m, including its shuffle of the training copy by a
  circular shift of neuron n by k + n trials with k random (a random draw: seeded by the caller).
- ``early_stopping``: Methods section 2 ("We split the data in three sets (training, test, and
  validation) of approximately equal size ... until the test set error ... starts to increase").
  The details the Methods leave open are taken from EarlyStopping.m: fractions 1/3, 1/3 and the
  rest, split separately per stimulus; training-set mean removed from all sets; regression
  target +-dtheta/2; step size 1/(10 * largest eigenvalue of the training second moment); at most
  10,000 iterations; stop when -grad_TR . grad_TE is no longer negative; information on each set
  with the code's correction, I = b^2 / (v (n-2)/(n-4)) - 2/(0.5 n dtheta^2). The start: the
  Methods say "We initialize the weights randomly" (section 2, after Eq 7); EarlyStopping.m starts
  from zero (``w=zeros(nn,1)``). Where the Methods and the code disagree the Methods are followed
  (protocol, reader step 2), so the main runs start from random weights, w0 ~ N(0, s^2 I) with s^2
  tr(COVTR) = (w0_scale dtheta/2)^2, i.e. the start's output has an SD of w0_scale times the
  regression target dtheta/2 on the training set. The scale is not given anywhere; ``W0_SCALE`` =
  0.1, a small start, is an assumption: early stopping regularizes only when the weights start
  small (it then acts like a penalty on the weights' size), which is why small random starts are
  the standard practice, and the deposited code's zero start is the limit of a small one. The
  code's zero start (``w0_scale`` = 0) and a large start (1, the start's output as large as the
  target) are run as variants. The draws of the start come from their own generator, so the
  variants share their splits.
  ``n_splits`` = 20 is the code's NR ("cross-validation splits"); results are the mean over
  splits, as the code's AVG = 1.
- ``early_stopping_shufdiag``: as EarlyStoppingShufDiag.m: every set shuffled across trials per
  neuron, validation on shuffled (I_shuffle) and on the original validation trials (I_diag).
  Its information on the original (unshuffled) training trials, ``diag_tr``, is the I_diag
  decoder's training value used in the s5 test (ii); the code does not compute it.
- ``fi_to_pc``: FI2Pcorrect.m, PC = Phi(0.5 dtheta / sd) with sd = 1/sqrt(I), so PC =
  Phi(dtheta sqrt(I) / 2) with dtheta in radians (reading (a) of the claims file).
- ``mse``: as the code's figures, (mean - truth)^2 + var over experiments (var with n - 1).

Random draws (subsamples, splits, shuffles) all take a numpy Generator from the caller, seeded
from the claim (protocol, "Take every random seed from the claim").
"""
import io
import time
import zipfile

import numpy as np
from scipy.stats import norm

DATASET = "infe-1"
VERSION = "unversioned"  # CRCNS data sets have no versions (docs/archives/crcns.md); the MD5 sums identify the files
MD5 = {"V1data.mat": "669ac9c57f410dd3979fef6abef79e05", "BCFisher_Release_1.zip": "9e3caf2037e790bb05ae43a92d723090"}
BUCKET = f"https://crcnsarchive.s3-us-west-2.amazonaws.com/{DATASET}/"
V1_FILE = "V1data.mat"
ZIP_FILE = "BCFisher_Release_1.zip"
MODEL_MEMBER = "BCFisher_Release_1/ModelData.mat"


def _open(name):
    import fsspec

    return fsspec.open(BUCKET + name, block_size=2**20).open()


def load_v1():
    """Return (counts, ori): counts[(ori_index, noise)] is a float (900, n_units) array."""
    import scipy.io as sio

    with _open(V1_FILE) as f:
        d = sio.loadmat(io.BytesIO(f.read()))
    counts = {(o, s): d[f"V1data_ORI{o}_NOISE{s}"].astype(float) for o in range(3) for s in range(2)}
    ori = np.array([float(d[f"ORI{o}"].squeeze()) for o in range(3)])
    return counts, ori


def load_model():
    """Return (resp, truths): resp is uint8 (2, 100000, 50) (orientation, trial, neuron)."""
    import scipy.io as sio

    with _open(ZIP_FILE) as f:
        z = zipfile.ZipFile(f)
        d = sio.loadmat(io.BytesIO(z.read(MODEL_MEMBER)))
    resp = np.ascontiguousarray(np.transpose(d["resp"], (1, 2, 0)))
    truths = {k: float(d[k].squeeze()) for k in ("FI_TRUE", "FI_TRUE_SHUF", "FI_TRUE_DIAG")}
    return resp, truths


def zip_listing():
    with _open(ZIP_FILE) as f:
        z = zipfile.ZipFile(f)
        return [(i.filename, i.file_size) for i in z.infolist()]


# ---------------------------------------------------------------- direct estimators


def bc_fisher(D1, D2, ds):
    """Eq 2 (BCFisher.m). D1, D2: (..., T, N). Returns (FI_bc, var_FI_bc (Eq 19), FI_naive)."""
    T, N = D1.shape[-2:]
    S = 0.5 * (_cov(D1) + _cov(D2))
    fp = (D1.mean(-2) - D2.mean(-2)) / ds
    naive = np.einsum("...i,...ij,...j->...", fp, np.linalg.pinv(S, hermitian=True), fp)
    fi = naive * (2 * T - 2 - N - 1) / (2 * T - 2) - 2 * N / (T * ds**2)
    var = (2 * fi**2) / (2 * T - N - 5) * (
        1 + 4 * (2 * T - 3) / (T * fi * ds**2) + 4 * N * (2 * T - 3) / (T * fi * ds**2) ** 2
    )
    return fi, var, naive


def bc_shuffle(D1, D2, ds):
    """Eq 6 (BCFisherShuf.m). Neurons with zero variance are dropped, as in the code."""
    T = D1.shape[-2]
    v = 0.5 * (D1.var(-2, ddof=1) + D2.var(-2, ddof=1))
    fp2 = (D1.mean(-2) - D2.mean(-2)) ** 2 / ds**2
    with np.errstate(divide="ignore", invalid="ignore"):
        f1 = fp2 / v
    ok = np.isfinite(f1)
    n = ok.sum(-1)
    naive = np.where(ok, f1, 0).sum(-1)
    return naive * (T - 2) / (T - 1) - 2 * n / (T * ds**2), naive


def bc_diag(D1, D2, ds, rng):
    """Eq 29 (BCFisherDiag.m) for one experiment, D1, D2: (T, N)."""
    T, N = D1.shape
    E1, E2 = D1, D2
    if T > N:
        k = rng.integers(0, T - N)  # randi(T-N,1)-1
        A1 = np.empty_like(D1)
        A2 = np.empty_like(D2)
        for n in range(N):  # MATLAB D1(:,n) = E1([k+n:T 1:k+n-1], n), n from 1
            idx = np.roll(np.arange(T), -(k + n))
            A1[:, n] = E1[idx, n]
            A2[:, n] = E2[idx, n]
    else:
        A1 = np.column_stack([rng.permutation(D1[:, n]) for n in range(N)])
        A2 = np.column_stack([rng.permutation(D2[:, n]) for n in range(N)])
    mupD = (A1.mean(0) - A2.mean(0)) / ds
    mupE = (E1.mean(0) - E2.mean(0)) / ds
    CD = 0.5 * (np.cov(A1, rowvar=False) + np.cov(A2, rowvar=False))
    CE = 0.5 * (np.cov(E1, rowvar=False) + np.cov(E2, rowvar=False))
    einv = np.linalg.pinv(CD, hermitian=True)
    inv = einv * (2 * T - 2 - N - 1) / (2 * T - 2)
    FID = mupD @ inv @ mupD - 2 * N / (T * ds**2)
    c = 2 * (T - 1) / (2 * T - 2 - N - 1)
    d = (2 * T - N - 2) * (2 * T - N - 5)
    tr = np.trace(CE @ inv)
    a = ((2 * c**2) / (T * ds**2)) * (tr * (1 + ((2 * T - N - 1) + N * (2 * T - N - 3)) / d))
    b = FID * tr * (c**2) * (2 * T - N - 3) / d
    varnum = (mupD @ einv @ CE @ einv @ mupD - a - b) / (c**2 * (1 + (2 * T - N - 1) / d))
    return (mupD @ inv @ mupE - 2 * N / (T * ds**2)) ** 2 / varnum


def _cov(D):
    Dc = D - D.mean(-2, keepdims=True)
    return np.einsum("...ti,...tj->...ij", Dc, Dc) / (D.shape[-2] - 1)


# ---------------------------------------------------------------- decoders


def _split(T, rng):
    ntr = int(np.floor(T / 3))
    nte = int(np.floor(T / 3))
    p = rng.permutation(T)
    return p[:ntr], p[ntr : ntr + nte], p[ntr + nte :]


def _fi_on(X1, X2, w, ds):
    """The code's decoder information on a set: b^2/(v (n-2)/(n-4)) - 2/(0.5 n ds^2)."""
    n = X1.shape[-2] + X2.shape[-2]
    bias = np.einsum("...i,...i->...", X2.mean(-2) - X1.mean(-2), w) / ds
    var = 0.5 * (
        np.einsum("...i,...ij,...j->...", w, _cov(X1), w) + np.einsum("...i,...ij,...j->...", w, _cov(X2), w)
    )
    return bias**2 / (var * (n - 2) / (n - 4)) - 2 / (0.5 * n * ds**2)


def _gd(COVTR, mupTR, M2TE, mupTE, w0, maxiters=10000):
    """Batched gradient descent with the code's stopping rule. Shapes (B,N,N), (B,N)."""
    lam = np.linalg.eigvalsh(COVTR)[:, -1]
    dt = (1 / 10 / lam)[:, None]
    w = w0.copy()
    g = (COVTR @ w[..., None])[..., 0] - mupTR
    N = w.shape[1]
    C = np.concatenate([COVTR, M2TE], axis=1)  # (B, 2N, N): both gradients in one product
    mT, mE = mupTR, mupTE
    keep = np.ones(w.shape[0], bool)
    active = np.arange(w.shape[0])
    iters = np.zeros(w.shape[0], int)
    for _ in range(maxiters):
        if active.size == 0:
            break
        wa = w[active] - dt[active] * g[active]
        w[active] = wa
        iters[active] += 1
        if active.size < C.shape[0]:
            C, mT, mE = C[keep], mT[keep], mE[keep]
        both = (C @ wa[..., None])[..., 0]
        ga = both[:, :N] - mT
        g[active] = ga
        gte = both[:, N:] - mE
        dEdt = -np.einsum("bi,bi->b", ga, gte)
        keep = dEdt < 0
        active = active[keep]
    return w, iters


def early_stopping(D1, D2, ds, rng, n_splits=20, w0_scale=0.0, shuffle=False, rng_init=None,
                   max_values=2e7):
    """Run ``_early_stopping`` in chunks of experiments, to hold at most about ``max_values``
    trial values per set in memory (a standard choice that does not change results)."""
    B, T, N = D1.shape
    step = max(1, int(max_values // (n_splits * T * N)))
    parts = [
        _early_stopping(D1[i : i + step], D2[i : i + step], ds, rng, n_splits, w0_scale, shuffle, rng_init)
        for i in range(0, B, step)
    ]
    return {k: np.concatenate([p[k] for p in parts]) for k in parts[0]}


def _early_stopping(D1, D2, ds, rng, n_splits=20, w0_scale=0.0, shuffle=False, rng_init=None):
    """Early-stopping decoder (EarlyStopping.m; EarlyStoppingShufDiag.m when shuffle=True).

    D1, D2: (B, T, N) batches of experiments. Returns a dict of (B, n_splits) arrays: 'val',
    'tr' and, with shuffle, 'diag' (trained on shuffled data, tested on the original
    validation trials), plus 'iters'.
    """
    B, T, N = D1.shape
    S = B * n_splits
    sets = {k: [] for k in ("TR1", "TE1", "VAL1", "TR2", "TE2", "VAL2", "E1", "E2", "O1", "O2")}
    for b in range(B):
        for _ in range(n_splits):
            for X, s in ((D1[b], "1"), (D2[b], "2")):
                tr, te, va = _split(T, rng)
                A = {"TR": X[tr], "TE": X[te], "VAL": X[va]}
                if shuffle:
                    sets["E" + s].append(A["VAL"])
                    sets["O" + s].append(A["TR"])
                    for key in A:
                        Y = A[key]
                        idx = np.argsort(rng.random(Y.shape), axis=0)
                        A[key] = np.take_along_axis(Y, idx, axis=0)
                for key in A:
                    sets[key + s].append(A[key])
    arr = {k: np.stack(v) for k, v in sets.items() if v}
    ntr = arr["TR1"].shape[1]
    muTR = (arr["TR1"].sum(1) + arr["TR2"].sum(1)) / (2 * ntr)
    for k in arr:
        arr[k] = arr[k] - muTR[:, None, :]
    mupTR = (arr["TR2"].sum(1) - arr["TR1"].sum(1)) / (2 * ntr) * ds / 2
    nte = arr["TE1"].shape[1]
    mupTE = (arr["TE2"].sum(1) - arr["TE1"].sum(1)) / (2 * nte) * ds / 2
    COVTR = (np.einsum("bti,btj->bij", arr["TR1"], arr["TR1"]) + np.einsum("bti,btj->bij", arr["TR2"], arr["TR2"])) / (2 * ntr)
    M2TE = (np.einsum("bti,btj->bij", arr["TE1"], arr["TE1"]) + np.einsum("bti,btj->bij", arr["TE2"], arr["TE2"])) / (2 * ntr)
    w0 = np.zeros((S, N))
    if w0_scale > 0:
        # w0 ~ N(0, s^2 I) with s^2 tr(COVTR) = (w0_scale ds/2)^2: the start's output SD on the training
        # set is w0_scale times the regression target ds/2
        sc = w0_scale * (ds / 2) / np.sqrt(np.trace(COVTR, axis1=1, axis2=2))[:, None]
        w0 = (rng_init or rng).standard_normal((S, N)) * sc
    w, iters = _gd(COVTR, mupTR, M2TE, mupTE, w0)
    out = {
        "tr": _fi_on(arr["TR1"], arr["TR2"], w, ds),
        "val": _fi_on(arr["VAL1"], arr["VAL2"], w, ds),
        "iters": iters,
    }
    if shuffle:
        out["diag"] = _fi_on(arr["E1"], arr["E2"], w, ds)
        out["diag_tr"] = _fi_on(arr["O1"], arr["O2"], w, ds)
    return {k: v.reshape(B, n_splits) for k, v in out.items()}


# ---------------------------------------------------------------- summaries


def fi_to_pc(fi, ds):
    """FI2Pcorrect.m: PC = Phi(0.5 ds / sd), sd = 1/sqrt(FI); ds and FI in radians."""
    return norm.cdf(0.5 * ds * np.sqrt(fi))


def fi_to_pc_2ifc(fi, ds):
    """Reading (b) of the claims file: PC = Phi(ds sqrt(FI) / sqrt(2))."""
    return norm.cdf(ds * np.sqrt(fi) / np.sqrt(2))


def mse(est, truth, axis=-1):
    est = np.asarray(est, float)
    return (np.nanmean(est, axis) - truth) ** 2 + np.nanvar(est, axis, ddof=1)


def subsample_pairs(n_total, T, n_sub, rng):
    """Index arrays (n_sub, T) of trials drawn without replacement, the same rows used for both
    stimuli, as the code's ``indtmp = randperm(N); D1 = ...(indtmp(1:NVAL))``."""
    return np.stack([rng.permutation(n_total)[:T] for _ in range(n_sub)])


# ---------------------------------------------------------------- whole runs, one per seed

W0_SCALE = 0.1  # the decoder's random start (Methods section 2), assumption: see the module docstring
V1_GRID = [50, 75, 100, 150, 300, 600, 900]  # main_CompareEstimators_V1Data.m, NT
V1_NSUB = 100  # NP, "subsampling trials"; Fig 6 legend "subsampled 100 times"
V1_CONDITIONS = {  # (orientation index A, orientation index B, noise); Fig 6 panel
    "7deg_nonoise": (0, 1, 0),  # top-left (DORI row [1 2], s = 1)
    "7deg_noise": (0, 1, 1),  # top-right
    "21deg_nonoise": (0, 2, 0),  # bottom-left (DORI row [1 3])
    "21deg_noise": (0, 2, 1),  # bottom-right
}
MODEL_GRID = [50, 100, 250, 500, 1000, 2500, 4000]  # main_CompareEstimators_ModelData.m, NT
MODEL_NEXP = 200  # NP, "for each T we ran 200 experiments" (Methods section 8)
MODEL_DS = 7 * np.pi / 180  # ORI = [-7 0]*pi/180


def _estimate(D1, D2, ds, rng, rng_diag, decoders=True, w0_scale=W0_SCALE, rng_init=None):
    """All estimators on a batch of experiments (B, T, N)."""
    bc, var, naive = bc_fisher(D1, D2, ds)
    shuf, _ = bc_shuffle(D1, D2, ds)
    diag = np.array([bc_diag(a, b, ds, rng_diag) for a, b in zip(D1, D2)])
    out = {"bc": bc, "bc_var": var, "naive": naive, "bc_shuf": shuf, "bc_diag": diag}
    if decoders:
        es = early_stopping(D1, D2, ds, rng, w0_scale=w0_scale, rng_init=rng_init)
        sd = early_stopping(D1, D2, ds, rng, shuffle=True, w0_scale=w0_scale, rng_init=rng_init)
        out.update({
            "dec_val_splits": es["val"], "dec_tr_splits": es["tr"], "dec_iters": es["iters"],
            "dec_val": es["val"].mean(1), "dec_tr": es["tr"].mean(1),
            "shuf_val": sd["val"].mean(1), "shuf_tr": sd["tr"].mean(1), "diag_val": sd["diag"].mean(1),
            "diag_tr": sd["diag_tr"].mean(1),
            "sd_iters": sd["iters"],
        })
    return out


def run_v1(seed, conditions=None, grid=V1_GRID, nsub=V1_NSUB, decoders=True, w0_scale=W0_SCALE):
    """Fig 6 / S4 / S5 analysis for one seed: res[cond][T][estimator] = array (nsub,).

    One generator draws the subsamples and the decoder splits; a second (seed + 1) draws the
    circular shifts of bc_diag (protocol, "a second generator ... adds 1"); a third (seed + 2) draws
    the decoder's random starts, so that runs with different ``w0_scale`` share their subsamples
    and splits."""
    counts, ori = load_v1()
    rng = np.random.default_rng(seed)
    rng_diag = np.random.default_rng(seed + 1)
    rng_init = np.random.default_rng(seed + 2)
    res = {}
    for name, (a, b, s) in (conditions or V1_CONDITIONS).items():
        ds = ori[b] - ori[a]
        X1, X2 = counts[(a, s)], counts[(b, s)]
        res[name] = {}
        for T in grid:
            idx = subsample_pairs(X1.shape[0], T, nsub, rng)
            res[name][T] = _estimate(X1[idx], X2[idx], ds, rng, rng_diag, decoders, w0_scale, rng_init)
    return res


def run_model(seed, grid=MODEL_GRID, nexp=MODEL_NEXP, decoders=True, w0_scale=W0_SCALE):
    """Figs 1, 2A, 4, 5 analysis for one seed: res[T][estimator] = array (nexp,). Generators as
    in ``run_v1``."""
    resp, _ = load_model()
    rng = np.random.default_rng(seed)
    rng_diag = np.random.default_rng(seed + 1)
    rng_init = np.random.default_rng(seed + 2)
    res = {}
    for T in grid:
        idx = subsample_pairs(resp.shape[1], T, nexp, rng)
        res[T] = _estimate(resp[0][idx].astype(float), resp[1][idx].astype(float), MODEL_DS, rng,
                           rng_diag, decoders, w0_scale, rng_init)
    return res


# ---------------------------------------------------------------- S7 Fig decoders


def ridge_loocv(D1, D2, ds, lam=0.1):
    """RidgeRegLOOCV.m with lambda = 0.1 (S7 Fig legend): w = (0.5 (C1 + C2) + lam I)^-1 dmu on each
    leave-one-out training set (trial k of each stimulus left out); training information with the
    code's correction, averaged over folds; validation information from the percent correct of the
    left-out trials, FI = (2 norminv(PC) / ds)^2 (Pcorrect2FI.m). The T fold covariances are
    computed exactly by removing one trial's outer product from the full scatter matrix."""
    T, N = D1.shape
    out = []
    folds = {}
    for X in (D1, D2):
        mu = X.mean(0)
        Xc = X - mu
        S = Xc.T @ Xc
        mk = (T * mu - X) / (T - 1)  # (T, N): mean without trial k
        Ck = (S[None] - (T / (T - 1)) * np.einsum("ki,kj->kij", Xc, Xc)) / (T - 2)
        folds[id(X)] = (mk, Ck)
    m1, C1 = folds[id(D1)]
    m2, C2 = folds[id(D2)]
    A = 0.5 * (C1 + C2) + lam * np.eye(N)
    d = m2 - m1
    w = np.linalg.solve(A, d[..., None])[..., 0]
    n = 2 * (T - 1)
    bias = np.einsum("ki,ki->k", d, w) / ds
    var = 0.5 * (np.einsum("ki,kij,kj->k", w, C1, w) + np.einsum("ki,kij,kj->k", w, C2, w))
    fitr = np.mean(bias**2 / (var * (n - 2) / (n - 4)) - 2 / (0.5 * n * ds**2))
    muTR = 0.5 * (m1 + m2)
    p1 = np.einsum("ki,ki->k", D1 - muTR, w)
    p2 = np.einsum("ki,ki->k", D2 - muTR, w)
    pc = (np.mean(p2 > 0) + np.mean(p1 < 0)) / 2
    fival = (2 * norm.ppf(pc) / ds) ** 2
    return fival, fitr


def _vb_logit_ard(X, y, max_iter=1000):
    """vb_logit_fit_ard.m (J. Drugowitsch), returning the posterior mean weights."""
    from scipy.special import gammaln

    a0, b0 = 1e-2, 1e-4
    n, D = X.shape
    an = a0 + 0.5
    D_g = D * (gammaln(an) + an)
    t_w = 0.5 * (X * y[:, None]).sum(0)
    lam_xi = np.full(n, 1 / 8)
    E_a = np.full(D, a0 / b0)
    invV = np.diag(E_a) + 2 * X.T @ (X * lam_xi[:, None])
    V = np.linalg.inv(invV)
    w = V @ t_w
    bn = b0 + 0.5 * (w**2 + np.diag(V))
    L_last = -n * np.log(2) + 0.5 * (w @ invV @ w - np.linalg.slogdet(invV)[1]) - np.sum(b0 * an / bn) - np.sum(an * np.log(bn)) + D_g
    for _ in range(max_iter):
        xi = np.sqrt(np.sum(X * (X @ (V + np.outer(w, w))), 1))
        with np.errstate(divide="ignore", invalid="ignore"):
            lam_xi = np.tanh(xi / 2) / (4 * xi)
        lam_xi[~np.isfinite(lam_xi)] = 1 / 8
        bn = b0 + 0.5 * (w**2 + np.diag(V))
        E_a = an / bn
        invV = np.diag(E_a) + 2 * X.T @ (X * lam_xi[:, None])
        V = np.linalg.inv(invV)
        logdetV = -np.linalg.slogdet(invV)[1]
        w = V @ t_w
        L = (-np.sum(np.log1p(np.exp(-xi))) + np.sum(lam_xi * xi**2) + 0.5 * (w @ invV @ w + logdetV - np.sum(xi))
             - np.sum(b0 * E_a) - np.sum(an * np.log(bn)) + D_g)
        if L_last > L or abs(L_last - L) < abs(0.00001 * L):
            break
        L_last = L
    return w


def vb_logreg(D1, D2, ds, rng, frac_tr=2 / 3, n_splits=20):
    """VBLogReg.m: 2/3 of the trials of each stimulus for training (fracTRVB = 2/3 in the script),
    the rest for validation, n_splits = 20 random splits averaged; information with the code's
    correction on each set."""
    T, N = D1.shape
    ntr = int(np.floor(T * frac_tr))
    tr_, va_ = [], []
    for _ in range(n_splits):
        p1, p2 = rng.permutation(T), rng.permutation(T)
        TR1, VA1, TR2, VA2 = D1[p1[:ntr]], D1[p1[ntr:]], D2[p2[:ntr]], D2[p2[ntr:]]
        mu = (TR1.sum(0) + TR2.sum(0)) / (2 * ntr)
        TR1, TR2, VA1, VA2 = TR1 - mu, TR2 - mu, VA1 - mu, VA2 - mu
        w = _vb_logit_ard(np.vstack([TR1, TR2]), np.r_[-np.ones(ntr), np.ones(ntr)])
        tr_.append(_fi_on(TR1, TR2, w, ds))
        va_.append(_fi_on(VA1, VA2, w, ds))
    return np.mean(va_), np.mean(tr_)


def run_s7(seed, T, nexp=MODEL_NEXP, w0_scale=W0_SCALE):
    """S7 Fig for one T: BC, early stopping, variational Bayes and ridge LOOCV on the same nexp
    experiments, each timed per experiment (wall clock, one experiment at a time). The generator
    is numpy's default_rng([seed, T]), so that the grid points can run in parallel."""
    resp, _ = load_model()
    rng = np.random.default_rng([seed, T])
    rng_init = np.random.default_rng([seed + 2, T])
    idx = subsample_pairs(resp.shape[1], T, nexp, rng)
    out = {k: np.empty(nexp) for k in ["bc", "es_val", "es_tr", "vb_val", "vb_tr", "rd_val", "rd_tr",
                                       "t_bc", "t_es", "t_vb", "t_rd"]}
    ds = MODEL_DS
    for e in range(nexp):
        D1, D2 = resp[0][idx[e]].astype(float), resp[1][idx[e]].astype(float)
        t = time.perf_counter(); out["bc"][e] = bc_fisher(D1, D2, ds)[0]; out["t_bc"][e] = time.perf_counter() - t
        t = time.perf_counter(); r = early_stopping(D1[None], D2[None], ds, rng, w0_scale=w0_scale, rng_init=rng_init); out["t_es"][e] = time.perf_counter() - t
        out["es_val"][e], out["es_tr"][e] = r["val"].mean(), r["tr"].mean()
        t = time.perf_counter(); out["vb_val"][e], out["vb_tr"][e] = vb_logreg(D1, D2, ds, rng); out["t_vb"][e] = time.perf_counter() - t
        t = time.perf_counter(); out["rd_val"][e], out["rd_tr"][e] = ridge_loocv(D1, D2, ds); out["t_rd"][e] = time.perf_counter() - t
    return out
