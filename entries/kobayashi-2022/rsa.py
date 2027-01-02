"""Searchlight RSA of OpenNeuro ds004128, after Kobayashi et al. (2022), and its group test.

SPM12 and FSL cannot be installed in a locked Python environment, so their steps are written out here. Passages are
of Methods, "MRI data analysis: trait perception", unless another is named.

From the paper (claims file, method R)
- motion correction only, before the GLM: rigid, least squares, to the first volume, on volumes smoothed at 5 mm
  (SPM12's defaults), resampled once with cubic splines.
- GLM per run: a boxcar per recipient from the recipient's onset to the payoffs' onset, button presses, both with the
  canonical response and its temporal derivative; six motion regressors; 128 s high-pass; AR(1).
- cross-validated Mahalanobis distance over the two runs, gray-matter voxels within 10 mm, covariance of the
  residuals, shrunk.
- Spearman correlation with the trait RDM (Euclidean distance of z-scored warmth and competence), the
  character-count RDM partialled out, Fisher-transformed.
- 8 mm FWHM smoothing in MNI space; sign-flip test with TFCE, 4,999 iterations.

Standard choices, which the paper does not state
- SPM12's canonical response, sampled at the middle of the volume (microtime bin 8 of 16); the derivative made
  orthogonal to it; one AR(1) coefficient per run, pooled over voxels, corrected for the bias the regressors give.
- TFCE with FSL's defaults (H 2, E 0.5, 6 neighbours, 100 steps), no variance smoothing; clusters by 26 neighbours.

- Voxels without signal are left out of gray matter and of every searchlight, by SPM12's default masking threshold: a
  voxel stays where the signal exceeds 0.8 of the image's global mean (the mean of the voxels above an eighth of the
  plain mean). SPM12 asks this of every volume; here it is asked of the mean image. The paper does not mention a mask, so
  this could change a result: no mask at all and a laxer cut (0.3 of the brain's median) are run as variants.

Assumptions
- The line shown for each recipient, whose characters are counted, is put together from Methods, Recipient Identities;
  the paper prints two in full (see `dictator.SHOWN`).
- Shrinkage is Ledoit and Wolf's, toward the diagonal, as in the RSA toolbox; the paper cites its reference 94.
- The snapshot's T1 images cannot be read (see the notebook), so gray matter and the normalisation come from the mean
  EPI: tissue from the template's probability maps, brought to the participant by a nonlinear (SyN) registration of
  the mean EPI to an EPI template; maps are taken to MNI space by the affine part alone. The affine was preferred
  because its maps agree better with the authors' deposited maps over the whole gray matter; the nonlinear one is run
  as a variant.
- Gray matter and the covariance, which the paper leaves open, are run in several readings (`participant`, `keys`); the
  notebook takes the one whose maps agree best with the authors' deposited maps for the trait claims of presence.
"""
import os

for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_k, "1")
os.environ["ANTS_RANDOM_SEED"] = "1"    # the registration draws random samples; its own random_seed argument does not fix them

import multiprocessing
import resource
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

import ants
import nibabel as nib
import numba as nb
import numpy as np
from scipy import ndimage as ndi
from scipy.special import gammaln
from scipy.stats import rankdata

import dictator as dg

TR, RADIUS, FWHM = 2.0, 10.0, 8.0
GM_THRESHOLD = 0.1          # the "fixed threshold" reading of gray matter
SIGNAL = 0.8                # SPM12's default masking threshold, a share of the image's global mean
LOW_SIGNAL = 0.3            # a laxer cut, a share of the brain's median, run as a variant
_TF = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_"
TEMPLATE = {  # TemplateFlow, MNI152NLin2009cAsym at 2 mm, each at a fixed S3 object version
    "epi": "desc-fMRIPrep_boldref.nii.gz?versionId=0orJ9YHWLoY_yShoiJpqabAK0J9YMfNn",
    "gm": "label-GM_probseg.nii.gz?versionId=6bKxZYLIrAQwNW6PjLnlr.46CZq.uOeP",
    "wm": "label-WM_probseg.nii.gz?versionId=Z0MZMfc0v8HmhcQS7iU7rjIBN_tJE4ph",
    "csf": "label-CSF_probseg.nii.gz?versionId=vxncHSkCIkIu9n5D4kmrDu2UxW9ev7yE",
    "brain": "desc-brain_mask.nii.gz?versionId=BwC.I2PVm_9ELJ1ZwIJJhJjHRZ5VhX6A"}
ATLAS = {"cortical": "atlas-HOCPA_desc-th25_dseg.nii.gz?versionId=mY2abewQ0ux7CuKoejUscE5nQJRO3Egx",
         "subcortical": "atlas-HOSPA_desc-th25_dseg.nii.gz?versionId=AjCB8htrZrzC277oeOkDlsRBwC6jLg18"}
REGIONS = {"frontal medial cortex": ("cortical", 25), "paracingulate gyrus": ("cortical", 28),      # Harvard-Oxford numbers
           "left hippocampus": ("subcortical", 9), "right hippocampus": ("subcortical", 19)}
PEAKS = {"right TPJ": (56, -56, 18), "left IFG": (-48, 30, 12), "left OFC": (-26, 24, -22),   # SI, Table S1
         "left SFG": (-24, 54, 26), "left STS": (-56, -14, -14), "right PMC": (42, 6, 36)}
TABLE_S1 = {"right TPJ": (518, 4.71), "left IFG": (371, 4.30), "left OFC": (143, 4.64),
            "left SFG": (110, 4.25), "left STS": (48, 4.52), "right PMC": (36, 4.47)}
SHIFTS = np.arange(-12, 13, 2.0)
SHIFTED = (-2,)             # seconds by which the events are moved in a check of the timing
_cache = {}


def template(name):
    if name not in _cache:
        _cache[name] = dg.nifti(dg.fetch(_TF + {**TEMPLATE, **ATLAS}[name]))
    return _cache[name]


# --- motion ---------------------------------------------------------------------------------------------------------

@nb.njit(cache=True, fastmath=True)
def _trilinear(v, x, y, z, out):
    a, b, c = v.shape
    for i in range(x.size):
        p = min(max(x[i], 0.0), a - 1.001)
        q = min(max(y[i], 0.0), b - 1.001)
        r = min(max(z[i], 0.0), c - 1.001)
        i0, j0, k0 = int(p), int(q), int(r)
        f, g, h = p - i0, q - j0, r - k0
        lo = (v[i0, j0, k0] * (1 - f) + v[i0 + 1, j0, k0] * f) * (1 - g) + \
             (v[i0, j0 + 1, k0] * (1 - f) + v[i0 + 1, j0 + 1, k0] * f) * g
        hi = (v[i0, j0, k0 + 1] * (1 - f) + v[i0 + 1, j0, k0 + 1] * f) * (1 - g) + \
             (v[i0, j0 + 1, k0 + 1] * (1 - f) + v[i0 + 1, j0 + 1, k0 + 1] * f) * g
        out[i] = lo * (1 - h) + hi * h


def rigid(p):
    (cx, cy, cz), (sx, sy, sz) = np.cos(p[3:]), np.sin(p[3:])
    m = np.eye(4)
    m[:3, :3] = (np.array([[1, 0, 0], [0, cx, sx], [0, -sx, cx]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
                 @ np.array([[cz, sz, 0], [-sz, cz, 0], [0, 0, 1]]))
    m[:3, 3] = p[:3]
    return m


def realign(runs, affines, zoom):
    """Rigid motion of every volume against the first of run 1. Returns, per run, the parameters (mm, radians) and the
    voxel-to-voxel maps used to resample."""
    sigma = 5 / 2.3548 / np.array(zoom)
    ref = ndi.gaussian_filter(runs[0][..., 0].astype(np.float32), sigma)
    a0, inside = affines[0], ref > ref.mean() * 0.8
    inside[:2] = inside[-2:] = inside[:, :2] = inside[:, -2:] = inside[:, :, :1] = inside[:, :, -1:] = False
    ijk = np.argwhere(inside)[::2]
    centre = np.eye(4)
    centre[:3, 3] = (a0 @ np.r_[ijk.mean(0), 1])[:3]
    x = ijk @ a0[:3, :3].T + a0[:3, 3] - centre[:3, 3]
    grad = np.stack(np.gradient(ref), -1)[tuple(ijk.T)] @ np.linalg.inv(a0[:3, :3])
    f0, jac = ref[tuple(ijk.T)].astype(float), []
    for k in range(6):
        m = rigid(np.eye(6)[k] * 1e-4)
        jac.append((grad * ((x @ m[:3, :3].T + m[:3, 3] - x) / 1e-4)).sum(1))
    solve = np.linalg.pinv(np.stack(jac + [f0], 1))      # six motions and a scale
    xh, values, params, maps = np.c_[x, np.ones(len(x))].T, np.empty(len(x)), [], []
    for data, a in zip(runs, affines):
        inv, m, ps, vs = np.linalg.inv(a), np.eye(4), [], []
        for t in range(data.shape[3]):
            v = ndi.gaussian_filter(data[..., t].astype(np.float32), sigma, truncate=3)
            for _ in range(40):
                q = (inv @ centre @ m @ xh)[:3]
                _trilinear(v, q[0], q[1], q[2], values)
                d = solve @ (values - f0)
                m = m @ np.linalg.inv(rigid(d[:6] / (1 + d[6])))
                if np.abs(d[:3]).max() < 2e-3 and np.abs(d[3:6]).max() < 3e-5:
                    break
            ps.append([*m[:3, 3], np.arctan2(m[1, 2], m[2, 2]), np.arcsin(np.clip(m[0, 2], -1, 1)),
                       np.arctan2(m[0, 1], m[0, 0])])
            vs.append(inv @ centre @ m @ np.linalg.inv(centre) @ a0)
        params.append(np.array(ps))
        maps.append(vs)
    return params, maps


def resample(data, maps, ijk):
    out, h = np.empty((data.shape[3], len(ijk)), np.float32), np.c_[ijk, np.ones(len(ijk))].T
    for t, m in enumerate(maps):
        out[t] = ndi.map_coordinates(data[..., t].astype(np.float32), (m @ h)[:3], order=3, mode="nearest")
    return out


# --- GLM ------------------------------------------------------------------------------------------------------------

def hrf(dt):
    """SPM12's canonical response."""
    u = np.arange(0, 32 + dt / 2, dt)
    g = lambda h: np.where(u > 0, np.exp((h - 1) * np.log(np.maximum(u, 1e-12)) - u - gammaln(h)), 0)
    h = g(6) - g(16) / 6
    return h / h.sum()


def _convolved(onset, duration, n, functions):
    dt = TR / 16
    u = np.zeros((n + 20) * 16)
    for o, d in zip(onset, duration):
        a = int(round(o / dt))
        u[a:max(a + 1, int(round((o + d) / dt)))] += 1 if d > 0 else 1 / dt
    return [np.convolve(u, f)[7 + 16 * np.arange(n)] for f in functions]


def design(ev, n, recipients, motion):
    """Columns: canonical and derivative of each recipient, then of the button presses, then motion."""
    dt, h = TR / 16, hrf(TR / 16)
    k = int(round(1 / dt))
    d = h - np.r_[np.zeros(k), h[:-k]]
    d = d - h * (h @ d) / (h @ h)
    shown, press, cols = ev[ev.event_type == "Recipient"], ev[ev.event_type == "Choice"], []
    for r in recipients:
        q = shown[shown.rec == r]
        cols += _convolved(q.onset, q.duration, n, (h, d))
    cols += _convolved(press.onset, press.onset * 0, n, (h, d))
    return np.c_[np.stack(cols, 1), motion - motion.mean(0)]


def cosines(n, cutoff=128):
    t = np.arange(n)
    k = np.stack([np.cos(np.pi * (2 * t + 1) * j / (2 * n)) for j in range(int(2 * n * TR / cutoff + 1))], 1)
    return k / np.linalg.norm(k, axis=0)


def ar1(confounds, observed):
    """The AR(1) coefficient whose expected lag-1 autocorrelation in residuals of this design is the observed one."""
    n = len(confounds)
    q = np.linalg.qr(confounds)[0]
    m, lag = np.eye(n) - q @ q.T, np.eye(n, k=-1)
    mlm, gap, grid, expected = m @ lag @ m, np.abs(np.subtract.outer(np.arange(n), np.arange(n))), np.linspace(-.2, .8, 11), []
    for r in grid:
        v = (np.sign(r) ** gap * np.abs(r) ** gap) if abs(r) > 1e-9 else (gap == 0).astype(float)
        expected.append((mlm * v).sum() / (m * v).sum())
    return float(np.interp(observed, expected, grid))


def glm(y, x, use):
    """Coefficients, whitened residuals, their degrees of freedom, the AR(1) coefficient, and the norm of the first
    recipients' derivative regressors over that of their canonical ones. use: the voxels the coefficient is pooled over."""
    k = cosines(len(y))
    filt = lambda a: a - k @ (k.T @ a)
    yf, xf = filt(y / y[:, use].mean() * 100), filt(x)
    scale = np.linalg.norm(xf, axis=0)
    xf = xf / scale
    e = yf - xf @ (np.linalg.pinv(xf) @ yf)
    e = e[:, use]
    rho = ar1(np.c_[k, x], float((e[1:] * e[:-1]).sum() / (e ** 2).sum()))
    white = lambda a: np.r_[a[:1] * np.sqrt(1 - rho ** 2), a[1:] - rho * a[:-1]]
    xw, yw = white(xf), white(yf)
    b = np.linalg.pinv(xw) @ yw
    return (b / scale[:, None], (yw - xw @ b).astype(np.float32), len(y) - np.linalg.matrix_rank(xw) - k.shape[1], rho,
            float(np.mean(scale[1:40:2] / scale[0:40:2])))


# --- searchlight ----------------------------------------------------------------------------------------------------

def pair_table(off):
    """A number for each displacement between two voxels of one searchlight, one of each pair of opposite ones."""
    r = np.abs(off).max()
    d = np.unique((off[:, None] - off[None]).reshape(-1, 3), axis=0)
    d = d[[tuple(x) >= (0, 0, 0) for x in d]]
    table = np.full((4 * r + 1,) * 3, -1)
    table[tuple((d + 2 * r).T)] = np.arange(len(d))
    return d, table


@nb.njit(cache=True, fastmath=True)
def pair_products(e, pos, lut, d):
    """Sum over time of the product of each voxel's residuals with those of the voxel displaced by each row of d. The
    searchlights share these, so each is worked out once. e: voxels by time."""
    out = np.zeros((len(pos), len(d)), np.float32)
    for i in range(len(pos)):
        for o in range(len(d)):
            x, y, z = pos[i, 0] + d[o, 0], pos[i, 1] + d[o, 1], pos[i, 2] + d[o, 2]
            if 0 <= x < lut.shape[0] and 0 <= y < lut.shape[1] and 0 <= z < lut.shape[2] and lut[x, y, z] >= 0:
                j, t = lut[x, y, z], np.float32(0)
                for k in range(e.shape[1]):
                    t += e[i, k] * e[j, k]
                out[i, o] = t
    return out


@nb.njit(cache=True, fastmath=True)
def _fourth(e, w):
    """Sum over time of the squared sum of squares less the sum of fourth powers, for the voxels w of e."""
    a, total = np.zeros(e.shape[1], np.float32), 0.0
    for i in w:
        for t in range(e.shape[1]):
            s = e[i, t] * e[i, t]
            a[t] += s
            total -= s * s
    for t in range(len(a)):
        total += a[t] * a[t]
    return total


@nb.njit(cache=True, fastmath=True)
def shrink(gram, fourth, n, df):
    """Ledoit-Wolf shrinkage of the residual covariance toward its diagonal, and the weight."""
    p, below = len(gram), 0.0
    cov = gram.astype(np.float64) / n
    for i in range(p):
        for j in range(p):
            if i != j:
                below += cov[i, j] ** 2
    weight = min(1.0, max(0.0, (fourth / n - below) / n / below)) if below > 0 else 1.0
    for i in range(p):
        for j in range(p):
            if i != j:
                cov[i, j] *= 1 - weight
    return cov * (n / df), weight


@nb.njit(cache=True, fastmath=True)
def _whiten(cov, rhs):
    """Rows of L^-1 rhs, for cov = L L' (rhs: voxels by coefficients)."""
    low, y = np.linalg.cholesky(cov), rhs.copy()
    for i in range(len(y)):
        for j in range(i):
            f = low[i, j]
            for c in range(y.shape[1]):
                y[i, c] -= f * y[j, c]
        y[i] /= low[i, i]
    return y.T.copy()


@nb.njit(cache=True)
def _distances(g):
    k, c = g.shape[0], 0
    out = np.empty(k * (k - 1) // 2)
    for i in range(k):
        for j in range(i + 1, k):
            out[c] = g[i, i] + g[j, j] - g[i, j] - g[j, i]
            c += 1
    return out


@nb.njit(cache=True)
def searchlight(e1, e2, p1, p2, table, df1, df2, b, d, pos, off, lut, member, readings):
    """Cross-validated Mahalanobis RDM at each voxel, for several masks of gray matter in one pass. member: masks by
    voxels. readings: rows of (mask, kind), kind 0 covariance pooled over runs, 1 of the training run alone, 2 pooled with
    the derivative's distance added. p1, p2, table: `pair_products` of each run and `pair_table`. Also the number of voxels and shrinkage weight of each mask's searchlight."""
    m, q, masks, half = len(pos), np.empty(len(off), np.int64), len(member), table.shape[0] // 2
    n1, n2 = e1.shape[1], e2.shape[1]
    side, flat = table.shape[0], table.ravel()           # a displacement is one number, the difference of two voxels' codes
    code, middle = (pos[:, 0] * side + pos[:, 1]) * side + pos[:, 2], (half * side + half) * side + half
    out, info = np.full((len(readings), m, 190), np.nan, np.float32), np.zeros((masks, m, 2))
    for c in range(m):
        k = 0
        for o in range(len(off)):
            x, y, z = pos[c, 0] + off[o, 0], pos[c, 1] + off[o, 1], pos[c, 2] + off[o, 2]
            if 0 <= x < lut.shape[0] and 0 <= y < lut.shape[1] and 0 <= z < lut.shape[2] and lut[x, y, z] >= 0:
                q[k] = lut[x, y, z]
                k += 1
        for a in range(masks):
            if not member[a, c] or not (readings[:, 0] == a).any():
                continue
            w = np.array([j for j in range(k) if member[a, q[j]]])
            n = len(w)
            info[a, c, 0] = n
            if n < 10:
                continue
            same = -1                       # an earlier mask with the same voxels here and the same readings
            for z in range(a):
                if same < 0 and info[z, c, 0] == n and np.all(member[z][q[w]]):
                    same = z
            h1, h2, ready = np.empty((n, n), np.float32), np.empty((n, n), np.float32), False
            rhs, extra = np.empty((n, 40)), np.empty((n, 40))
            cov, pooled, f1, f2 = np.empty((0, 0)), np.empty(0), 0.0, 0.0
            for r in range(len(readings)):
                if readings[r, 0] != a:
                    continue
                twin = -1
                for z in range(r):
                    if same >= 0 and readings[z, 0] == same and readings[z, 1] == readings[r, 1]:
                        twin = z
                if twin >= 0:
                    out[r, c], info[a, c, 1] = out[twin, c], info[same, c, 1]
                    continue
                if not ready:
                    for i in range(n):
                        x = q[w[i]]
                        rhs[i, :20], rhs[i, 20:], start = b[0, :, x], b[1, :, x], middle - code[x]
                        for j in range(n):
                            o = flat[code[q[w[j]]] + start]
                            if o >= 0:
                                h1[i, j], h2[i, j] = p1[x, o], p2[x, o]
                                h1[j, i], h2[j, i] = h1[i, j], h2[i, j]
                    f1, f2 = _fourth(e1, q[w]), _fourth(e2, q[w])
                    cov, info[a, c, 1] = shrink(h1 + h2, f1 + f2, n1 + n2, df1 + df2)
                    white = _whiten(cov, rhs)
                    pooled, ready = _distances(white[:20] @ white[20:].T), True
                if readings[r, 1] == 0:
                    out[r, c] = pooled
                elif readings[r, 1] == 1:
                    w1, w2 = _whiten(shrink(h1, f1, n1, df1)[0], rhs), _whiten(shrink(h2, f2, n2, df2)[0], rhs)
                    out[r, c] = (_distances(w1[:20] @ w1[20:].T) + _distances(w2[:20] @ w2[20:].T)) / 2
                else:
                    for i in range(n):
                        extra[i, :20], extra[i, 20:] = d[0, :, q[w[i]]], d[1, :, q[w[i]]]
                    we = _whiten(cov, extra)
                    out[r, c] = pooled + _distances(we[:20] @ we[20:].T)
    return out, info


def unit_ranks(a):
    r = rankdata(a, axis=-1)
    r = r - r.mean(-1, keepdims=True)
    return r / np.linalg.norm(r, axis=-1, keepdims=True)


def correlate(ranked, model, control=None):
    """Fisher z of the Spearman correlation of each row with a model RDM, a control RDM partialled out."""
    m = unit_ranks(model)
    r = ranked @ m
    if control is not None:
        c = unit_ranks(control)
        x, y = ranked @ c, m @ c
        r = (r - x * y) / np.sqrt((1 - x ** 2) * (1 - y ** 2))
    return np.arctanh(np.clip(r, -0.999999, 0.999999))


def correlate_choice(rdms, ranked, model, control=None):
    """As `correlate`, leaving out pairs without an observed frequency. A constant RDM has no correlation."""
    ok = np.isfinite(model)
    if model[ok].std() == 0:
        return np.nan
    if ok.all():
        return correlate(ranked, model, control)
    return correlate(unit_ranks(rdms[:, ok]), model[ok], None if control is None else control[ok])


def pair_distance(m):
    m = np.asarray(m, float)
    return np.sqrt(((m[:, None] - m[None]) ** 2).sum(-1))[np.triu_indices(len(m), 1)]


def model_rdms(wc):
    """Trait RDM, and character-count RDMs of the whole line shown and of the group's name alone."""
    z = lambda x: (x - x.mean()) / x.std(ddof=1)
    shown = [dg.SHOWN[r] for r in wc.index]
    return dict(trait=pair_distance(np.c_[z(wc.w_behav), z(wc.c_behav)]),
                line=pair_distance([[len(f"{a}: {b}")] for a, b in shown]),
                name=pair_distance([[len(b)] for _, b in shown]))


def choice_rdm(t, recipients, missing_as_no=False):
    """One participant's RDM in the plane of the frequencies of choosing the two kinds of unequal allocation."""
    t = t[t.selfpay != t.recipientpay]
    t = t.drop_duplicates(["rec", "pay"], keep="last") if missing_as_no else dg.answered(t)
    f = (t.button == "L").astype(float).groupby([t.rec, t.selfpay > t.recipientpay]).mean().unstack().reindex(recipients)
    return pair_distance(np.c_[f[True], f[False]])


# --- one participant ------------------------------------------------------------------------------------------------

def to_ants(data, affine):
    lps = np.diag([-1, -1, 1, 1]) @ affine
    spacing = np.linalg.norm(lps[:3, :3], axis=0)
    return ants.from_numpy(np.asarray(data, np.float32), origin=tuple(lps[:3, 3]), spacing=tuple(spacing),
                           direction=lps[:3, :3] / spacing)


def clock_checks(y, ev, motion, xyz):
    """Variance explained by the button presses and the recipients' onsets when the events are shifted, and the t of
    left minus right presses at the left and right hand areas (MNI -38/38, -24, 56, 10 mm) at each shift."""
    n = len(y)
    q = np.linalg.qr(np.c_[cosines(n), motion - motion.mean(0)])[0]
    filt = lambda a: a - q @ (q.T @ a)
    yf = filt(y / y.mean(0) * 100)
    yn, h, out = yf / np.linalg.norm(yf, axis=0), hrf(TR / 16), {}

    def reg(onsets):
        u = np.zeros((n + 40) * 16)
        k = np.rint((np.asarray(onsets) + 20) / (TR / 16)).astype(int)
        np.add.at(u, k[(k >= 0) & (k < len(u))], 1)
        return filt(np.convolve(u, h)[160 + 7 + 16 * np.arange(n)])
    for kind in ("Choice", "Recipient"):
        xs = [reg(ev[ev.event_type == kind].onset + s) for s in SHIFTS]
        out[kind] = [float((((x / np.linalg.norm(x)) @ yn) ** 2).mean()) for x in xs]
    press, c = ev[ev.event_type == "Choice"], np.array([1, -1])
    out["hand"] = np.full((2, len(SHIFTS)), np.nan)
    near = [np.linalg.norm(xyz - np.array([x, -24, 56]), axis=1) <= 10 for x in (-38, 38)]
    for i, m in enumerate(near):
        for j, s in enumerate(SHIFTS if m.any() and {"L", "R"} <= set(press.button) else []):
            x = np.stack([reg(press[press.button == b].onset + s) for b in "LR"], 1)
            b = np.linalg.pinv(x) @ yf[:, m]
            var = ((yf[:, m] - x @ b) ** 2).sum(0) / (n - q.shape[1] - 2) * (c @ np.linalg.inv(x.T @ x) @ c)
            out["hand"][i, j] = float(((c @ b) / np.sqrt(var)).mean())
    return out


def participant(sub, files, rdms, choices, recipients):
    """Everything the group stage needs from one participant; images are dropped as soon as they are used."""
    start, clock = time.time(), {}
    tick = lambda k: clock.__setitem__(k, round(time.time() - start, 1))
    stem = f"{sub}/func/{sub}_task-DG_run-%d"
    ev = [dg.read_events(files, stem % r + "_events.tsv") for r in (1, 2)]
    images = [dg.nifti(dg.read(files, stem % r + "_bold.nii.gz")) for r in (1, 2)]
    data, aff = [np.asarray(i.dataobj) for i in images], [i.affine for i in images]
    zoom, shape = images[0].header.get_zooms()[:3], data[0].shape[:3]
    del images
    tick("load")
    motion, maps = realign(data, aff, zoom)
    tick("realign")
    every = np.argwhere(np.ones(shape, bool))
    mean = np.mean(np.concatenate([resample(d[..., ::12], m[::12], every) for d, m in zip(data, maps)]), 0).reshape(shape)

    epi = template("epi")
    fixed = to_ants(epi.get_fdata(), epi.affine)
    moving = ants.n4_bias_field_correction(to_ants(np.maximum(mean, 0), aff[0]))
    reg = ants.registration(fixed, moving, "SyN", random_seed=1, reg_iterations=(40, 20, 5))
    forward = {"affine": [reg["fwdtransforms"][1]], "syn": reg["fwdtransforms"]}
    to_native = lambda im, kind: ants.apply_transforms(
        moving, im, transformlist=[reg["fwdtransforms"][1]] if kind == "affine" else reg["invtransforms"],
        whichtoinvert=[True] if kind == "affine" else [True, False]).numpy()
    tissue = {k: to_native(to_ants(template(k).get_fdata(), template(k).affine), "syn") for k in ("gm", "wm", "csf", "brain")}
    grid = (epi.affine @ np.r_[np.indices(epi.shape).reshape(3, -1), np.ones((1, np.prod(epi.shape)))])[:3]
    mni = np.stack([to_native(to_ants(g.reshape(epi.shape), epi.affine), "affine") for g in grid], -1)
    mni_syn = np.stack([to_native(to_ants(g.reshape(epi.shape), epi.affine), "syn") for g in grid], -1)
    most = (tissue["brain"] > .5) & (tissue["gm"] > tissue["wm"]) & (tissue["gm"] > tissue["csf"])
    over, signal = tissue["gm"] > GM_THRESHOLD, mean > SIGNAL * mean[mean > mean.mean() / 8].mean()
    low = mean > LOW_SIGNAL * np.median(mean[tissue["brain"] > .5])
    gray = {"most": most & signal, "over": over & signal, "over_low": over & low,
            "most_all": most & (mean > 0), "over_all": over & (mean > 0)}
    tick("register")

    ijk = np.argwhere(np.any(list(gray.values()), 0))
    member, use = np.stack([g[tuple(ijk.T)] for g in gray.values()]), signal[tuple(ijk.T)]
    lut = -np.ones(shape, np.int64)
    lut[tuple(ijk.T)] = np.arange(len(ijk))
    y = [resample(data[r], maps[r], ijk).astype(float) for r in (0, 1)]
    del data
    n = int(np.ceil(RADIUS / min(zoom)))
    off = np.array([o for o in np.ndindex(2 * n + 1, 2 * n + 1, 2 * n + 1)]) - n
    off = off[np.linalg.norm(off * np.array(zoom), axis=1) <= RADIUS + 1e-6]

    pairs, table = pair_table(off)

    def search(shift, readings):
        """RDMs of the readings with every event moved by `shift` seconds."""
        fits = [glm(y[r], design(ev[r].assign(onset=ev[r].onset + shift), len(y[r]), recipients, motion[r]), use) for r in (0, 1)]
        b, d = np.stack([f[0][0:40:2] for f in fits]), np.stack([f[0][1:40:2] for f in fits])
        e = [np.ascontiguousarray(f[1].T) for f in fits]
        found, info = searchlight(*e, *(pair_products(x, ijk, lut, pairs) for x in e), table, fits[0][2], fits[1][2], b, d, ijk, off, lut,
                                  member, np.array([(list(gray).index(m), k) for m, k in readings]))
        return found, info, [f[2] for f in fits], [f[3] for f in fits], fits[0][4] * fits[1][4]
    checks = [clock_checks(y[r][:, use], ev[r], motion[r], mni[tuple(ijk[use].T)]) for r in (0, 1)]
    tick("clock")
    native, out = {}, {}
    nearest = np.rint((mni - epi.affine[:3, 3]) @ np.linalg.inv(epi.affine[:3, :3]).T).astype(int)
    inside = ((nearest >= 0) & (nearest < epi.shape)).all(-1)
    nearest = tuple(np.moveaxis(np.clip(nearest, 0, np.array(epi.shape) - 1), -1, 0))
    place = {k: inside & (np.rint(template(a).get_fdata())[nearest] == v) for k, (a, v) in REGIONS.items()}
    out["region_voxels"] = {"in the image": {k: int((v & (mean > 0)).sum()) for k, v in place.items()}}
    keys = {"main": ("most", 0), "train": ("most", 1), "derivative": ("most", 2), "over": ("over", 0), "over_train": ("over", 1),
            "over_low": ("over_low", 0), "most_all": ("most_all", 0), "over_all": ("over_all", 0),
            "over_all_train": ("over_all", 1)}
    found, info, df, rho, ratio = search(0, list(keys.values()))
    tick("search")
    rdm = dict(zip(keys, found))
    rdm["derivative_scaled"] = rdm["main"] + ratio * (rdm["derivative"] - rdm["main"])
    keys["derivative_scaled"] = ("most", 2)
    for s in SHIFTED:
        rdm[f"shift{s:+d}"], keys[f"shift{s:+d}"] = search(s, [("over", 0)])[0][0], ("over", 0)
    tick("shifted")
    del y
    for key, (name, _) in keys.items():
        ok = member[list(gray).index(name)] & np.isfinite(rdm[key][:, 0])
        pos, here = ijk[ok], rdm.pop(key)[ok].astype(float)
        ranked = unit_ranks(here)
        z = correlate(ranked, rdms["trait"], rdms["line"])
        out["region_voxels"][key] = {k: int(v[tuple(pos.T)].sum()) for k, v in place.items()}
        native[key] = (pos, z)
        if key == "main":
            native.update(name=(pos, correlate(ranked, rdms["trait"], rdms["name"])), none=(pos, correlate(ranked, rdms["trait"])))
            out.update(voxels=info[0, ok, 0].astype(np.int16), weight=info[0, ok, 1].astype(np.float32))
        kinds = {"main": [("plain", "answered", None), ("partial", "answered", rdms["line"]), ("partial_name", "answered", rdms["name"]),
                          ("missing", "missing", None)],
                 **{k: [("plain", "answered", None)] for k in ("over", "over_train", "over_low", "over_all", "most_all")}}.get(key, [])
        for label, which, control in kinds:
            out[f"choice_{key}_{label}"] = np.stack(
                [np.broadcast_to(correlate_choice(here, ranked, c, control), (len(pos),)) for c in choices[which]], 1).astype(np.float32)
        if kinds:
            out[f"mni_{key}"], out[f"mnisyn_{key}"] = (v[tuple(pos.T)].astype(np.float32) for v in (mni, mni_syn))
            out[f"trait_{key}"] = z.astype(np.float32)
    at = np.unravel_index(np.linalg.norm(mni - np.array(PEAKS["left OFC"]), axis=-1).argmin(), shape)
    near = {w: np.linalg.norm(v - np.array(PEAKS["left OFC"]), axis=-1) <= 10 for w, v in (("affine", mni), ("syn", mni_syn))}
    left_first = slice(None, None, -1 if aff[0][0, 0] < 0 else 1)      # so that the left of the head is at low indices
    out["ofc"] = dict(voxel=(shape[0] - 1 - at[0] if aff[0][0, 0] < 0 else at[0], *at[1:]), epi=mean[left_first, :, at[2]].astype(np.float32),
                      gray={k: gray[k][left_first, :, at[2]] for k in ("over", "over_all")},
                      counts={(w, k): int((near[w] & g).sum()) for w in near for k, g in gray.items()})
    tick("correlate")

    def to_mni(key, kind):
        pos, z = native[key]
        v = np.zeros(shape, np.float32)
        v[tuple(pos.T)] = z
        w = ants.apply_transforms(fixed, to_ants(v, aff[0]), transformlist=forward[kind]).numpy()
        return ndi.gaussian_filter(w, FWHM / 2.3548 / 2, truncate=6).astype(np.float32)
    out["maps"] = {**{k: to_mni(k, "affine") for k in native}, "syn": to_mni("main", "syn")}
    brain = template("brain").get_fdata() > .5
    for kind, chain in forward.items():
        w = ants.apply_transforms(fixed, moving, transformlist=chain).numpy()
        q = brain & (w > 0)
        out[f"match_{kind}"] = float(np.corrcoef(w[q], epi.get_fdata()[q])[0, 1])
        if kind == "affine":
            out["epi_affine"] = w.astype(np.float32)
    for f in set(reg["fwdtransforms"] + reg["invtransforms"]):
        if os.path.exists(f):
            os.remove(f)
    tick("end")
    out.update(motion=motion, rho=rho, df=df, checks=checks, gray={k: int(v.sum()) for k, v in gray.items()}, ratio=ratio, clock=clock,
               memory_gb=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6)
    return out


def all_participants(subs, files, rdms, choices, recipients, workers=4, report=None):
    """`participant` for each, in separate processes, in the order of `subs`."""
    done = {}
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn"), max_tasks_per_child=4) as pool:
        jobs = {pool.submit(participant, s, files, rdms, choices, recipients): s for s in subs}
        for job in as_completed(jobs):
            done[jobs[job]] = job.result()
            if report:
                report(jobs[job], done[jobs[job]])
    return {s: done[s] for s in subs}


# --- group ----------------------------------------------------------------------------------------------------------

def neighbours(mask):
    """For each voxel of the mask its six neighbours' numbers, -1 outside."""
    ix, c = -np.ones(np.array(mask.shape) + 2, np.int32), np.argwhere(mask) + 1
    ix[tuple(c.T)] = np.arange(len(c))
    return np.stack([ix[tuple((c + s * np.eye(3, dtype=int)[a]).T)] for a in range(3) for s in (-1, 1)], 1)


@nb.njit(cache=True)
def _bins(t, steps, b, order, count, first):
    """Voxels in order of falling threshold: bin k holds those with k dh <= t < (k + 1) dh."""
    dh = t.max() / steps
    count[:] = 0
    for i in range(t.size):
        b[i] = min(int(t[i] / dh + 1e-9), steps) if t[i] > 0 else 0
        count[b[i]] += 1
    first[steps] = 0
    for k in range(steps - 1, -1, -1):
        first[k] = first[k + 1] + count[k + 1]
    at = first.copy()
    for i in range(t.size):
        if b[i] > 0:
            order[at[b[i]]] = i
            at[b[i]] += 1
    return dh


@nb.njit(cache=True)
def tfce(t, near, steps=100):
    """Threshold-free cluster enhancement, the sum over thresholds h of sqrt(cluster size) h^2 dh. Voxels are added as
    the threshold falls and clusters merged; each voxel's value is the sum of `add` on its path to the root."""
    n, out = t.size, np.zeros(t.size)
    if t.max() <= 0:
        return out
    b, order, count, first = np.empty(n, np.int32), np.empty(n, np.int32), np.empty(steps + 1, np.int64), np.empty(steps + 1, np.int64)
    dh = _bins(t, steps, b, order, count, first)
    parent, size, add, roots, nr = np.full(n, -1, np.int32), np.zeros(n), np.zeros(n), np.empty(n, np.int32), 0
    for k in range(steps, 0, -1):
        for q in range(first[k], first[k] + count[k]):
            a = order[q]
            parent[a], size[a], roots[nr] = a, 1, a
            nr += 1
            for z in range(near.shape[1]):
                j = near[order[q], z]
                if j >= 0 and parent[j] >= 0:
                    while parent[j] != j:
                        j = parent[j]
                    if j != a:
                        if size[a] < size[j]:
                            a, j = j, a
                        parent[j] = a
                        size[a] += size[j]
                        add[j] -= add[a]
        m = 0
        for r in range(nr):
            i = roots[r]
            if parent[i] == i:
                add[i] += np.sqrt(size[i]) * (k * dh) ** 2 * dh
                roots[m] = i
                m += 1
        nr = m
    for i in range(n):
        if parent[i] >= 0:
            j = i
            out[i] = add[j]
            while parent[j] != j:
                j = parent[j]
                out[i] += add[j]
    return out


@nb.njit(cache=True, fastmath=True)
def _tfce_max(t, near, steps, b, order, count, first, parent, size, best, roots):
    """The largest value of `tfce`, without the map. near: as `neighbours`, with a number past the last voxel for outside."""
    if t.max() <= 0:
        return 0.0
    dh, n, nr = t.max() / steps, 0, 0
    count[:] = 0
    for i in range(t.size):                     # as `_bins`, for the voxels above 0 alone
        if t[i] > 0:
            k = min(int(t[i] / dh + 1e-9), steps)
            if k > 0:
                roots[n], b[n] = i, k
                count[k] += 1
                n += 1
    first[steps] = 0
    for k in range(steps - 1, -1, -1):
        first[k] = first[k + 1] + count[k + 1]
    at = first.copy()
    for q in range(n):
        order[at[b[q]]] = roots[q]
        at[b[q]] += 1
    parent[:] = -1
    for k in range(steps, 0, -1):
        for q in range(first[k], first[k] + count[k]):
            i = a = order[q]
            parent[a], size[a], best[a] = a, 1, 0
            for z in range(near.shape[1]):
                j = near[i, z]
                p = parent[j]
                if p >= 0 and p != a:
                    while p != j:
                        up = parent[p]
                        parent[j] = up
                        j = up
                        p = parent[j]
                    if j != a:
                        if size[a] < size[j]:
                            a, j = j, a
                        parent[j] = a
                        size[a] += size[j]
                        best[a] = max(best[a], best[j])
            if a == i:
                roots[nr] = i
                nr += 1
        m = 0
        for r in range(nr):
            i = roots[r]
            if parent[i] == i:
                best[i] += np.sqrt(size[i]) * (k * dh) ** 2 * dh
                roots[m] = i
                m += 1
        nr = m
    top = 0.0
    for r in range(nr):
        top = max(top, best[roots[r]])
    return top


@nb.njit(parallel=True, cache=True, fastmath=True)
def _null(y, near, signs, threads):
    its, n = signs.shape
    v, out = y.shape[1], np.empty(its)
    ss = np.zeros(v, np.float32)
    for i in range(n):
        for j in range(v):
            ss[j] += y[i, j] ** 2
    for th in nb.prange(threads):
        m, b, order, parent = np.empty(v, np.float32), np.empty(v, np.int32), np.empty(v, np.int32), np.empty(v + 1, np.int32)
        size, best, roots = np.empty(v, np.int32), np.empty(v), np.empty(v, np.int32)
        count, first = np.empty(101, np.int64), np.empty(101, np.int64)
        for p in range(th, its, threads):
            m[:] = 0
            for i in range(n):
                s = signs[p, i]
                for j in range(v):
                    m[j] += s * y[i, j]
            for j in range(v):
                x = m[j] / n
                m[j] = x / np.sqrt((ss[j] - n * x * x) / (n - 1) / n)
            out[p] = _tfce_max(m, near, 100, b, order, count, first, parent, size, best, roots)
    return out


class Group:
    """One-sample test of maps (participants first) in a mask: T, TFCE and, per seed, whole-brain corrected P."""

    def __init__(self, maps, mask):
        self.mask, self.near = mask, neighbours(mask)
        self.y = np.ascontiguousarray(maps[:, mask]).astype(np.float32)
        y = self.y.astype(float)
        self.t = y.mean(0) / (y.std(0, ddof=1) / np.sqrt(len(y)))
        self.enhanced = tfce(self.t, self.near)

    def volume(self, values, fill=0.0):
        v = np.full(self.mask.shape, fill)
        v[self.mask] = values
        return v

    def corrected(self, s, iterations=4999):
        """P = (permuted maxima at or above the voxel's TFCE + 1) / (iterations + 1), as a volume (1 outside)."""
        signs = np.random.default_rng(s).choice([-1.0, 1.0], size=(iterations, len(self.y))).astype(np.float32)
        near = np.where(self.near < 0, self.y.shape[1], self.near).astype(np.int32)
        null = np.sort(_null(self.y, near, signs, nb.get_num_threads()))
        above = iterations - np.searchsorted(null, self.enhanced * (1 - 1e-5))
        return self.volume((above + 1) / (iterations + 1), 1.0)


def coordinates(affine, shape):
    return (affine[:3, :3] @ np.indices(shape).reshape(3, -1) + affine[:3, 3:]).reshape(3, *shape)


def voxel_of(affine, xyz):
    return tuple(np.rint(np.linalg.inv(affine) @ np.r_[xyz, 1])[:3].astype(int))


def regions(group, p, affine, alpha=0.05, near_mm=10):
    """Each printed peak against the significant clusters: reading (a), the peak is in one; reading (b), one comes
    within 10 mm. The cluster given is the one that holds the peak, else the one whose voxel is nearest."""
    labels, _ = ndi.label(p < alpha, np.ones((3, 3, 3)))
    t, xyz, out = group.volume(group.t), coordinates(affine, p.shape), {}
    enhanced = group.volume(group.enhanced)
    for name, peak in PEAKS.items():
        far = np.linalg.norm(xyz - np.array(peak)[:, None, None, None], axis=0)
        ball, at = (far <= near_mm) & group.mask, voxel_of(affine, peak)
        hit = ball & (labels > 0)
        row = dict(p_at_peak=p[at], t_at_peak=t[at], min_p_10mm=p[ball].min(), max_t_10mm=t[ball].max(),
                   a=bool(labels[at] > 0), b=bool(hit.any()), cluster=0, size=0, max_t=np.nan, t_at_tfce=np.nan, where="")
        if row["a"] or row["b"]:
            row["cluster"] = int(labels[at] or labels[hit][np.argmin(far[hit])])
            c = labels == row["cluster"]
            best = np.argwhere(c)[np.argmax(t[c])]
            row.update(size=int(c.sum()), max_t=t[c].max(), t_at_tfce=t[c][np.argmax(enhanced[c])],
                       where=" ".join(f"{v:.0f}" for v in (affine @ np.r_[best, 1])[:3]))
        out[name] = row
    return out, labels


# --- choices and neural RDMs ----------------------------------------------------------------------------------------

def choice_matrix(people, key, reading, masks, affine, place="mni"):
    """[region, participant i, participant j]: mean over i's voxels in the region of the correlation of i's neural RDM
    with j's choice RDM, the number of those voxels, and the mean of their trait correlation. A group mask is read at each
    native voxel's MNI position, by the affine ("mni") or the nonlinear ("mnisyn") registration."""
    inv, subs = np.linalg.inv(affine), list(people)
    out, count = np.full((len(masks), len(subs), len(subs)), np.nan), np.zeros((len(masks), len(subs)), int)
    trait = np.full((len(masks), len(subs)), np.nan)
    for i, s in enumerate(subs):
        at = np.rint(people[s][f"{place}_{reading}"] @ inv[:3, :3].T + inv[:3, 3]).astype(int)
        at = np.clip(at, 0, np.array(masks[0].shape) - 1)
        for r, m in enumerate(masks):
            inside = m[tuple(at.T)]
            count[r, i] = inside.sum()
            if inside.any():
                out[r, i] = people[s][f"choice_{reading}_{key}"][inside].mean(0)
                trait[r, i] = people[s][f"trait_{reading}"][inside].mean()
    return out, count, trait


def choice_test(c, s, iterations=4999, own=False, zero=False):
    """Mean over participants of each region's correlation with their own choices, against pairings with others';
    corrected over regions by the largest mean. own: allow a participant their own data. zero: a participant without a
    defined choice RDM counts as zero; otherwise they are left out. A participant without a voxel in a region is left
    out of that region's mean."""
    c = c.copy()
    bad = np.isnan(c[0]).all(0)
    if zero:
        c[:, :, bad] = 0
    else:
        c = c[:, ~bad][:, :, ~bad]
    n, rng = c.shape[1], np.random.default_rng(s)
    rows, null = np.arange(n), np.empty((iterations, len(c)))
    observed = np.nanmean(c[:, rows, rows], 1)
    for k in range(iterations):
        p = rng.permutation(n)
        while not own and (p == rows).any():
            p = rng.permutation(n)
        null[k] = np.nanmean(c[:, rows, p], 1)
    top = null.max(1)
    return dict(n=n, mean=observed, null=null, top=top, p=((top[:, None] >= observed).sum(0) + 1) / (iterations + 1),
                p_region=((null >= observed).sum(0) + 1) / (iterations + 1))


def fit_affine(moving, target, mask, steps=25):
    """The moving map resampled by the 12-parameter affine (and a scale) that brings it closest to the target map in the
    mask, by least squares. Used only to ask whether position explains a difference between two maps of one person."""
    x = np.argwhere(mask)
    grid, centre, a = np.indices(mask.shape).reshape(3, -1).T, x.mean(0), np.zeros((3, 4))
    u, goal = np.c_[(x - centre) / 30, np.ones(len(x))], target[mask]
    grads = np.gradient(moving)
    for _ in range(steps):
        at = (x + u @ a.T).T
        value = ndi.map_coordinates(moving, at, order=1)
        g = np.stack([ndi.map_coordinates(q, at, order=1) for q in grads], 1)
        scale = (value @ goal) / (value @ value)
        jac = np.c_[np.concatenate([scale * g[:, [k]] * u for k in range(3)], 1), value]
        step = np.linalg.lstsq(jac.T @ jac, jac.T @ (goal - scale * value), rcond=None)[0][:12].reshape(3, 4)
        a += step
        if np.abs(step).max() < 1e-3:
            break
    shift = np.c_[(grid - centre) / 30, np.ones(len(grid))] @ a.T
    return ndi.map_coordinates(moving, (grid + shift).T, order=1).reshape(mask.shape).astype(np.float32), 2 * (u @ a.T)
