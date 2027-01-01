"""Preprocessing and group tests of the fMRI data of Keren et al. (2021), in Python, following the paper's afni_proc.py script
(OSF vw7sz, afni_proc_MoodPrimacyKeren2020.txt), as AFNI cannot be installed from a locked list of Python packages.

Step by step, the script's option and what is done here:
- tcat_remove_first_trs 4: the same; event times are counted from the start of the scan, so regressors start at 8 s.
- despike: distance from a running median (15 volumes) in units of the MAD, squashed above 2.5 (3dDespike's default cuts).
- tshift: six-point Lagrange (quintic) interpolation to the start of each volume, with the SliceTiming of the sidecar.
- align, lpc+ZZ: affine with the largest mutual information between the EPI base volume and the T1.
- tlrc_NL_warp: affine by least squares, then ANTs SyN, to AFNI's TT_N27.
- volreg to MIN_OUTLIER: rigid Gauss-Newton registration to the volume with the fewest outliers.
- volreg_warp_dxyz 2.5: one cubic interpolation from the raw grid to the 2.5 mm grid of the deposited Figure 4 images.
- blur_size 6 (Gaussian, FWHM in mm), scale (percent of the run mean, at most 200).
- regress: GAM(8.6, 0.547) for choice (one per block), expectation, outcome (one per block, AM2 with RPE), rating and
  pre-rating (AM2 with the mood rating that follows); 6 motion parameters; Legendre drift per run, order 1 + int(D / 150).
  RPE is 0 where the certain amount was chosen (the script's file names say outcome1xRPEzero1).
- censor: motion above 0.8 (Euclidean norm of the change, mm and degrees) and that volume's predecessor, outliers above 0.1.
Its only random step is the metric sampling of the registrations, seeded through ants.config (the random_seed argument of
ants.registration has no effect in the version used). The notebook repeats everything from the registration on under a second seed.
"""

import os

for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(k, "1")
import gzip, hashlib, io, json, re, resource, tarfile, tempfile, time
import ants, nibabel as nib, numba as nb, numpy as np, pandas as pd
from scipy import ndimage as ndi
from scipy.optimize import minimize
from scipy.stats import norm, t as T
from keren import get

ATLAS_URL = "https://afni.nimh.nih.gov/pub/dist/atlases/afni_atlases_dist.tgz"
ATLAS_SHA = "41b808b5f4e502ebdbfd7b0a0a684abdd0966476b634f7ee48c2289fbf6ac36f"
GRID = (64, 76, 60)
GRID_AFFINE = np.array(
    [[-2.5, 0, 0, 78.75], [0, -2.5, 0, 78.75], [0, 0, 2.5, -63.75], [0, 0, 0, 1]]
)  # header of the deposited images


def afni_head(txt):
    att = lambda k: re.split(r"name\s*=\s*" + k + r"\s*\n", txt)[1].split("\n", 1)[1].split("\n\n")[0].split()
    sh = [int(x) for x in att("DATASET_DIMENSIONS")[:3]]
    org = np.array(att("ORIGIN"), float)
    dl = np.array(att("DELTA"), float)
    ori = [int(x) for x in att("ORIENT_SPECIFIC")]
    A = np.zeros((4, 4))
    A[3, 3] = 1
    for i in range(3):
        ax = [0, 0, 1, 1, 2, 2][ori[i]]
        A[ax, i] = dl[i]
        A[ax, 3] = org[i]
    A[:2] *= -1
    return sh, A, att


def nii(url):
    im = nib.Nifti1Image.from_bytes(gzip.decompress(get(url)))
    return np.asarray(im.dataobj, dtype=np.float32), im.affine


def atlas(names=("TT_N27_SSW.nii.gz", "TT_caez_ml_18+tlrc", "FS.afni.TTN27.nii.gz")):
    """AFNI's TT_N27 template (with skull, brain mask), its AAL labels (macro labels of the N27 brain) and its FreeSurfer labels"""
    b = get(ATLAS_URL)
    assert hashlib.sha256(b).hexdigest() == ATLAS_SHA, "the atlas archive has changed"
    z = tarfile.open(fileobj=io.BytesIO(b))
    o = {}
    for n in names:
        rd = lambda m: z.extractfile("afni_atlases_dist/" + m).read()
        if n.endswith("nii.gz"):
            im = nib.Nifti1Image.from_bytes(gzip.decompress(rd(n)))
            o[n] = (np.asarray(im.dataobj), im.affine)
        else:
            H = rd(n + ".HEAD").decode("latin1")
            sh, A, att = afni_head(H)
            ty = {"0": "u1", "1": "<i2"}[att("BRICK_TYPES")[0]]
            raw = gzip.decompress(rd(n + ".BRIK.gz"))
            lab = {int(v): k for k, v in re.findall(r'STRUCT="([^"]+)"\s+VAL="(\d+)"', H)}
            o[n] = (np.frombuffer(raw, ty)[: np.prod(sh)].reshape(sh, order="F"), A, lab)
    return o


def automask(v):
    # clip level at half the median of the voxels above it (3dClipLevel), largest component, holes filled
    c = np.percentile(v, 50)
    for _ in range(50):
        n = 0.5 * np.median(v[v > c])
        if abs(n - c) < 1e-3 * c:
            break
        c = n
    m = ndi.binary_erosion(v > c)
    l, n = ndi.label(m)
    if n:
        m = l == (np.argmax(np.bincount(l.ravel())[1:]) + 1)
    return ndi.binary_fill_holes(ndi.binary_dilation(m, iterations=2) & (v > c * 0.8))


def despike(Y):
    # Y [t, vox]; robust version of 3dDespike: distance from a running median in units of the MAD, squashed above 2.5
    med = ndi.median_filter(Y, size=(15, 1), mode="nearest")
    r = Y - med
    mad = np.median(np.abs(r), 0) * 1.4826 + 1e-6
    s = r / mad
    a = np.abs(s)
    k = a > 2.5
    s2 = np.where(k, np.sign(s) * (2.5 + 1.5 * np.tanh((a - 2.5) / 1.5)), s)
    return med + s2 * mad, k.mean()


def tshift(D, st, tr):
    # each slice interpolated to the start of the volume, six-point (quintic) Lagrange
    o = np.empty_like(D)
    T = D.shape[3]
    k = np.arange(-3, 3)
    for z in range(D.shape[2]):
        f = -st[z] / tr
        w = np.array([np.prod([(f - j) / (i - j) for j in k if j != i]) for i in k])
        x = np.zeros_like(D[:, :, z])
        for i, wi in zip(k, w):
            x += wi * D[:, :, z][:, :, np.clip(np.arange(T) + i, 0, T - 1)]
        o[:, :, z] = x
    return o


def rigid(p):
    # p: rotations (rad) about x,y,z then translations (mm)
    cx, cy, cz = np.cos(p[:3])
    sx, sy, sz = np.sin(p[:3])
    R = (
        np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])
        @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
        @ np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]])
    )
    M = np.eye(4)
    M[:3, :3] = R
    M[:3, 3] = p[3:]
    return M


def volreg(D, aff, base, mask):
    # Gauss-Newton rigid registration of each volume to the base over the mask, rotations about its centre
    sm = lambda v: ndi.gaussian_filter(v, 0.8)
    ijk = np.argwhere(mask)[::2]
    xyz = nib.affines.apply_affine(aff, ijk)
    c = xyz.mean(0)
    q = xyz - c
    inv = np.linalg.inv(aff)
    B = sm(base)
    g = np.stack(np.gradient(B), -1)[tuple(ijk.T)] @ inv[:3, :3]
    b = B[tuple(ijk.T)]
    J = np.c_[
        g[:, 2] * q[:, 1] - g[:, 1] * q[:, 2],
        g[:, 0] * q[:, 2] - g[:, 2] * q[:, 0],
        g[:, 1] * q[:, 0] - g[:, 0] * q[:, 1],
        g,
    ]
    w = 1 / (1 + ((b - np.median(b)) / b.std()) ** 2 * 0)
    J1 = np.c_[J, b]
    pin = np.linalg.pinv(J1)
    C = np.eye(4)
    C[:3, 3] = c
    Ci = np.eye(4)
    Ci[:3, 3] = -c
    out = []
    M = np.eye(4)
    for t in range(D.shape[3]):
        V = sm(D[..., t])
        for it in range(15):
            x = (inv @ C @ M @ Ci) @ np.c_[xyz, np.ones(len(xyz))].T
            v = ndi.map_coordinates(V, x[:3], order=1, mode="nearest")
            d = pin @ (v - b)
            dp = d[:6]
            M = M @ np.linalg.inv(rigid(dp))
            if np.abs(dp[:3]).max() < 5e-5 and np.abs(dp[3:]).max() < 3e-3:
                break
        out.append(C @ M @ Ci)
    return np.array(out), c, it


def params(M, c):
    o = []
    for m in M:
        R = m[:3, :3]
        t = m[:3, :3] @ c + m[:3, 3] - c
        o.append(
            [
                np.degrees(np.arctan2(-R[1, 2], R[2, 2])),
                np.degrees(np.arcsin(R[0, 2])),
                np.degrees(np.arctan2(-R[0, 1], R[0, 0])),
                *t,
            ]
        )
    return np.array(o)


apply = nib.affines.apply_affine
LPS = np.diag([-1.0, -1, 1, 1])


def toants(v, aff):
    # RAS affine to an ANTs (LPS) image
    zo = np.sqrt((aff[:3, :3] ** 2).sum(0))
    R = aff[:3, :3] / zo
    f = np.diag([-1.0, -1, 1])
    return ants.from_numpy(
        np.asarray(v, dtype="float32"),
        origin=tuple(f @ aff[:3, 3]),
        spacing=tuple(float(x) for x in zo),
        direction=f @ R,
    )


def half(v, aff):
    # means of 2x2x2 voxels
    s = [n // 2 * 2 for n in v.shape]
    v = v[: s[0], : s[1], : s[2]].reshape(s[0] // 2, 2, s[1] // 2, 2, s[2] // 2, 2).mean((1, 3, 5))
    a = aff.copy()
    a[:3, 3] = (aff @ np.r_[0.5, 0.5, 0.5, 1])[:3]
    a[:3, :3] *= 2
    return v, a


def affine_gn(F, fa, M, ma, w, A0, levels=((3, 3), (1.5, 2), (0.7, 1))):
    """affine A (template mm to subject mm) that minimises the squared difference of F and a scaled M over the voxels w, by Gauss-Newton"""
    A = A0.copy()
    im = np.linalg.inv(ma)
    for sg, step in levels:
        f = ndi.gaussian_filter(F, sg)
        m = ndi.gaussian_filter(M, sg)
        ijk = np.argwhere(w)[::step]
        x = apply(fa, ijk)
        c = x.mean(0)
        u = np.c_[(x - c) / 50, np.ones(len(x))]
        b = f[tuple(ijk.T)]
        G = np.stack(np.gradient(m), -1)
        last = np.inf
        for it in range(40):
            q = apply(im @ A, x).T
            v = ndi.map_coordinates(m, q, order=1, mode="nearest")
            g = (
                np.stack([ndi.map_coordinates(G[..., k], q, order=1, mode="nearest") for k in range(3)], -1)
                @ im[:3, :3]
            )
            s, o = np.polyfit(v, b, 1)
            r = b - s * v - o
            ww = 1 / (1 + (r / (2 * np.median(np.abs(r)) + 1e-9)) ** 2)
            J = np.c_[(s * g[:, :, None] * u[:, None, :]).reshape(len(x), 12), v, np.ones(len(x))]
            d = np.linalg.solve((J * ww[:, None]).T @ J + 1e-9 * np.eye(14), (J * ww[:, None]).T @ r)[:12].reshape(3, 4)
            A[:3, :3] += d[:, :3] / 50
            A[:3, 3] += d[:, 3] - d[:, :3] @ c / 50
            if np.abs(d).max() < 0.003:
                break
    return A


def mi(a, b, n=32):
    # mutual information from a smoothed joint histogram, a and b scaled to 0..n-1
    ia = np.clip(a, 0, n - 1.001)
    ib = np.clip(b, 0, n - 1.001)
    fa, fb = ia.astype(int), ib.astype(int)
    da, db = ia - fa, ib - fb
    h = np.zeros(n * n)
    for i, wa in ((0, 1 - da), (1, da)):
        for j, wb in ((0, 1 - db), (1, db)):
            h += np.bincount((fa + i) * n + fb + j, wa * wb, n * n)
    h = ndi.gaussian_filter(h.reshape(n, n), 0.7) + 1e-9
    h /= h.sum()
    return (h * np.log(h / h.sum(1, keepdims=True) / h.sum(0, keepdims=True))).sum()


def epi_to_t1(E, ea, m, A, aa, bm, B0):
    """affine (EPI mm to T1 mm) with the largest mutual information over the voxels of the EPI mask: rigid, then affine"""
    mm = ndi.binary_dilation(m, iterations=2)
    ijk = np.argwhere(mm)
    x = apply(ea, ijk)
    c = x.mean(0)
    ia = np.linalg.inv(aa)
    T1 = np.where(bm, A, 0.0)
    sc = lambda v: (v - np.percentile(v, 1)) / (np.percentile(v, 99.5) - np.percentile(v, 1)) * 31
    C = np.eye(4)
    C[:3, 3] = c
    Ci = np.eye(4)
    Ci[:3, 3] = -c

    def mat(p):
        R = rigid(np.r_[p[:3] / 50, p[3:6]])
        S = np.eye(4)
        if len(p) > 6:
            S[0, 0], S[1, 1], S[2, 2] = np.exp(p[6:9] / 50)
            S[0, 1], S[0, 2], S[1, 2] = p[9:] / 50
        return C @ R @ S @ Ci

    p = np.zeros(6)
    for sg, k in ((2, 6), (1, 6), (0.5, 12)):
        t = sc(ndi.gaussian_filter(T1, sg))
        e = sc(ndi.gaussian_filter(E, sg / 2)[mm])
        p = np.r_[p, np.zeros(k - len(p))]
        f = (
            lambda q: -mi(e, ndi.map_coordinates(t, apply(ia @ B0 @ mat(q), x).T, order=1))
            + (0.02 * (np.r_[q[6:]] / 2.5) ** 2).sum()
        )
        p = minimize(f, p, method="Powell", options=dict(xtol=0.01, ftol=1e-6, maxiter=12 if k == 6 else 8)).x
    return B0 @ mat(p)


def antsaff(M):
    # a RAS affine (fixed mm to moving mm) as an ANTs transform file
    L = LPS @ M @ LPS
    t = ants.create_ants_transform("AffineTransform", dimension=3, matrix=L[:3, :3], translation=L[:3, 3])
    f = tempfile.mktemp(suffix=".mat")
    ants.write_transform(t, f)
    return f


def warps(A, aa, E, af, m, T, seed, grid_xyz, log=False):
    """grid_xyz (template mm, RAS) to the EPI base volume's space and to the T1's space (mm, RAS)"""
    ants.config.set_ants_deterministic(True, int(seed))  # `registration` ignores its own random_seed argument in this version
    t = time.time()
    tm = []

    def tick(n):
        tm.append((n, round(time.time() - t, 1)))
        if log:
            print(tm[-1], flush=True)

    t1, ta = half(T[0][..., 1].astype(float), T[1])
    tb, _ = half((T[0][..., 3] > 0).astype(float), T[1])
    fix = toants(t1, ta)
    fm = toants(tb > 0.5, ta)
    a2, aa2 = half(A, aa)
    mov = ants.n4_bias_field_correction(toants(a2, aa2), shrink_factor=4, convergence=dict(iters=[30, 30], tol=1e-6))
    mn = mov.numpy()
    r1 = ants.registration(
        fix,
        mov,
        "Affine",
        aff_iterations=(300, 200, 50),
        aff_shrink_factors=(4, 2, 1),
        aff_smoothing_sigmas=(2, 1, 0),
    )
    q = ants.apply_transforms_to_points(
        3, pd.DataFrame(np.r_[np.zeros((1, 3)), np.eye(3) * 50], columns=list("xyz")), r1["fwdtransforms"]
    ).values
    I = np.eye(4)
    I[:3, 3] = q[0]
    I[:3, :3] = ((q[1:] - q[0]) / 50).T
    I = LPS @ I @ LPS
    tick("start")
    G = affine_gn(t1, ta, mn, aa2, ndi.binary_dilation(tb > 0.5, iterations=1), I)
    tick("affine")
    fa = antsaff(G)
    r2 = ants.registration(
        fix,
        mov,
        "SyNOnly",
        initial_transform=fa,
        mask=toants(ndi.binary_dilation(tb > 0.5, iterations=2), ta),
        syn_metric="mattes",
        syn_sampling=32,
        reg_iterations=(100, 70, 20),
    )
    tick("syn")
    b2 = ants.apply_transforms(mov, fm, r2["invtransforms"], "linear", whichtoinvert=[True, False]).numpy() > 0.5
    B = epi_to_t1(E, af, m, mn, aa2, ndi.binary_dilation(b2, iterations=1), np.eye(4))
    tick("epi")
    P = pd.DataFrame(grid_xyz * [-1.0, -1, 1], columns=list("xyz"))
    Q = ants.apply_transforms_to_points(3, P, r2["fwdtransforms"])[list("xyz")].values * [-1, -1, 1]
    for f in {fa, *r1["fwdtransforms"], *r1["invtransforms"], *r2["fwdtransforms"], *r2["invtransforms"]}:
        if os.path.exists(f):
            os.remove(f)
    return apply(np.linalg.inv(B), Q), Q, tm


def gam(t):
    p, q = 8.6, 0.547
    t = np.maximum(t, 0)
    return (t / (p * q)) ** p * np.exp(p - t / q)


def reg(on, T, t0, amp=None):
    t = t0 + 2.0 * np.arange(T)
    amp = np.ones(len(on)) if amp is None else amp
    o = np.zeros(T)
    for a, s in zip(amp, on):
        o += a * gam(t - s)
    return o


def design(e, nv, mot, shift=0.0):
    """columns of the afni_proc script: choice x3, expectation, outcome x3 (AM2), rating, pre-rating (AM2), motion, drift"""
    N = sum(nv)
    st = np.r_[0, np.cumsum(nv)]
    X = []
    nm = []

    def add(name, phase, blocks, mod=None):
        q = [e[(e.trial_phase == phase) & (e.block == b) & (e.onset >= 0)] for b in (1, 2, 3)]
        am = None
        if mod is not None:
            am = np.concatenate([mod(q[b - 1]) for b in blocks]).mean()
        c0 = np.zeros(N)
        c1 = np.zeros(N)
        for b in blocks:
            on = q[b - 1].onset.values + shift
            c0[st[b - 1] : st[b]] = reg(on, nv[b - 1], 8.0)
            if mod is not None:
                c1[st[b - 1] : st[b]] = reg(on, nv[b - 1], 8.0, mod(q[b - 1]) - am)
        X.append(c0)
        nm.append(name + "#0")
        if mod is not None:
            X.append(c1)
            nm.append(name + "#1")

    rpe = lambda q: np.where(
        q.outcome == "Certain",
        0,
        np.where(q.outcome == "Outcome1", q.outcome1_amount, q.outcome2_amount)
        - (q.outcome1_amount + q.outcome2_amount) / 2,
    )
    R = e[e.trial_phase == "TrialHappiness"].set_index("trial_number").slider_response
    mood = lambda q: R.loc[q.trial_number].values / 1000.0
    for b in (1, 2, 3):
        add(f"choice{b}", "GetAnswer", [b])
    add("expect", "ShowChoice", [1, 2, 3])
    for b in (1, 2, 3):
        add(f"outcome{b}", "ShowResult", [b], rpe)
    add("rate", "TrialHappiness", [1, 2, 3])
    add("prerate", "TrialHappPreview", [1, 2, 3], mood)
    X = np.array(X).T
    po = 1 + int(max(nv) * 2 / 150)
    D = np.zeros((N, 3 * (po + 1)))
    for b in range(3):
        D[st[b] : st[b + 1], b * (po + 1) : (b + 1) * (po + 1)] = np.polynomial.legendre.legvander(
            np.linspace(-1, 1, nv[b]), po
        )
    return np.c_[X, mot - mot.mean(0), D], nm


def outfrac(Y):
    Y = Y.astype(np.float32)
    T, V = Y.shape
    P = np.polynomial.legendre.legvander(np.linspace(-1, 1, T), 4)
    r = Y - P @ (np.linalg.pinv(P) @ Y)
    mad = np.median(np.abs(r - np.median(r, 0)), 0) + 1e-6
    return (np.abs(r - np.median(r, 0)) > norm.isf(0.001 / T) * np.sqrt(np.pi / 2) * mad).mean(1)


@nb.njit(nogil=True, cache=False)
def cubic(C, A, q, out):
    """ndi.map_coordinates(C, A @ q, order=3, prefilter=False, mode="constant") for spline coefficients C, with the same values, compiled for speed"""
    n0, n1, n2 = C.shape
    N = (n0, n1, n2)
    w = np.empty((3, 4))
    ix = np.empty((3, 4), np.int64)
    for p in range(q.shape[1]):
        ok = True
        for a in range(3):
            x = A[a, 0] * q[0, p] + A[a, 1] * q[1, p] + A[a, 2] * q[2, p] + A[a, 3]
            n = N[a]
            if not (0 <= x <= n - 1):
                ok = False
                break
            f = int(np.floor(x))
            t = x - f
            u = 1 - t
            w[a, 0] = u * u * u / 6
            w[a, 1] = (t * t * (t - 2) * 3 + 4) / 6
            w[a, 2] = (u * u * (u - 2) * 3 + 4) / 6
            w[a, 3] = 1 - w[a, 0] - w[a, 1] - w[a, 2]
            for k in range(4):
                i = f - 1 + k
                if i < 0:
                    i = -i
                elif i >= n:
                    i = 2 * n - 2 - i
                ix[a, k] = i
        s = 0.0
        if ok:
            for i in range(4):
                for j in range(4):
                    v = w[0, i] * w[1, j]
                    r = 0.0
                    for k in range(4):
                        r += w[2, k] * C[ix[0, i], ix[1, j], ix[2, k]]
                    s += v * r
        out[p] = s


def subject(s, U, e, T, LAB, G, Ga, seed, log=False):
    """U: urls (t1, [bold], [json]); G: grid shape, Ga: its affine; returns maps on the grid. `seed` is one seed or several: the
    registration and everything after it is repeated for each, and the maps of the later seeds are under "again"."""
    seed, *more = np.atleast_1d(seed).tolist()
    t0 = time.time()
    tick = lambda n: print(n, round(time.time() - t0, 1), flush=True) if log else None
    A, aa = nii(U[0])
    R = []
    af0 = None
    ms = []
    of = []
    dsp = []
    nraw = []
    for u, j in zip(U[1], U[2]):
        D, af = nii(u)
        nraw.append(D.shape[3])
        D = D[..., 4:]
        af0 = af if af0 is None else af0
        m = automask(D.mean(-1))
        of.append(outfrac(D[m].T))
        mm = ndi.binary_dilation(m, iterations=2)
        Y, k = despike(D[mm].T)
        D[mm] = Y.T
        dsp.append(k)
        D = tshift(D, json.loads(get(j))["SliceTiming"], 2.0)
        R.append((D, af))
        ms.append(m)
    tick("load")
    nv = [d.shape[3] for d, _ in R]
    o = np.concatenate(of)
    i = int(np.argmin(o))
    r = int(np.searchsorted(np.cumsum(nv), i, side="right"))
    base = R[r][0][..., i - int(np.r_[0, np.cumsum(nv)][r])].copy()
    ab = R[r][1]
    mb = automask(R[r][0].mean(-1))
    MM = []
    for D, af in R:
        # volumes of a run whose header differs from the base's are placed by the headers first
        M, c, _ = volreg(
            D,
            af,
            ndi.affine_transform(base, np.linalg.inv(ab) @ af, output_shape=D.shape[:3], order=1),
            mb if D.shape[:3] == mb.shape else automask(D.mean(-1)),
        )
        MM.append(M)
    mot = np.concatenate([params(M, c) for M in MM])
    tick("volreg")
    meanE = np.mean([R[k][0][..., ::20].mean(-1) for k in range(3) if R[k][0].shape[:3] == base.shape], 0)
    g = np.argwhere(np.ones(G, bool))
    xyz = nib.affines.apply_affine(Ga, g)
    tb = T[0][..., 3] > 0
    near = (
        ndi.map_coordinates(
            ndi.distance_transform_edt(~tb),
            nib.affines.apply_affine(np.linalg.inv(T[1]), xyz).T,
            order=1,
            mode="nearest",
            cval=99,
        )
        < 8
    )
    st = np.r_[0, np.cumsum(nv)]
    en = np.r_[0, np.sqrt((np.diff(mot, axis=0) ** 2).sum(1))]
    en[st[:3]] = 0
    bad = en > 0.8
    bad |= np.r_[bad[1:], False]
    cm = bad.copy()
    bad |= o > 0.1
    keep = ~bad
    X, nm = design(e, nv, mot)
    pin = np.linalg.pinv(X[keep])
    for D, _ in R:  # spline coefficients of every volume, in place, for the cubic interpolation under each seed
        for t in range(D.shape[3]):
            D[..., t] = ndi.spline_filter(D[..., t], 3, output=np.float32)

    def maps(seed):
        Q, Q1, tm = warps(A, aa, base, ab, mb, T, seed, xyz[near])
        tick(f"warp {tm}")
        ix = tuple(g[near].T)
        q = np.c_[Q, np.ones(len(Q))].T
        W = near.reshape(G).astype(np.float32)
        sg = 6 / 2.3548 / 2.5
        norm_ = np.maximum(ndi.gaussian_filter(W, sg), 1e-3)
        mask = np.zeros(G, bool)
        mask[ix] = (
            ndi.map_coordinates(
                np.mean([x.astype(np.float32) for x in ms if x.shape == mb.shape], 0),
                nib.affines.apply_affine(np.linalg.inv(ab), Q).T,
                order=1,
            )
            > 0.5
        )
        P = np.empty((sum(nv), len(Q)), np.float32)
        at = 0
        for M, (D, af) in zip(MM, R):
            ia = np.linalg.inv(af)
            Yr = np.empty((D.shape[3], len(Q)), np.float32)
            B = np.zeros(G, np.float32)
            v = np.empty(len(Q), np.float32)
            for t in range(D.shape[3]):
                cubic(np.ascontiguousarray(D[..., t]), ia @ M[t], q, v)
                B[ix] = v
                Yr[t] = (ndi.gaussian_filter(B, sg) / norm_)[ix]
            mu = Yr.mean(0)
            P[at : at + len(Yr)] = np.where(mu > 0, np.clip(100 * Yr / np.where(mu > 0, mu, 1), 0, 200), 0)
            at += len(Yr)
        tick("resample+blur")
        b = np.zeros((X.shape[1], P.shape[1]))
        s2 = np.zeros(P.shape[1])
        for c in range(0, P.shape[1], 10000):
            y = P[keep, c : c + 10000]
            b[:, c : c + 10000] = pin @ y
            s2[c : c + 10000] = ((y - X[keep] @ b[:, c : c + 10000]) ** 2).sum(0) / (
                keep.sum() - np.linalg.matrix_rank(X[keep])
            )
        V = np.diag(pin @ pin.T)
        out = {}
        for n in ["prerate#0", "prerate#1", "choice1#0", "rate#0"]:
            k = nm.index(n)
            z = np.zeros(G, np.float32)
            z[ix] = b[k]
            out[n] = z
            z = np.zeros(G, np.float32)
            z[ix] = b[k] / np.sqrt(np.maximum(s2 * V[k], 1e-12))
            out["t:" + n] = z
        # the base volume and the T1 on the grid, to look at the registration
        for n, v, q1 in (("epi", base, apply(np.linalg.inv(ab), Q)), ("t1", ndi.gaussian_filter(A, 1.0), apply(np.linalg.inv(aa), Q1))):
            z = np.zeros(G, np.float32)
            z[ix] = ndi.map_coordinates(v, q1.T, order=1)
            out[n] = z
        return out, mask, P, ix

    out, mask, P, ix = maps(seed)
    lab = ndi.map_coordinates(LAB[0], np.round(nib.affines.apply_affine(np.linalg.inv(LAB[1]), xyz[near])).T, order=0)
    inm = mask[ix]
    roi = np.array(
        [P[:, (lab == l) & inm].mean(1) if ((lab == l) & inm).sum() > 5 else np.zeros(len(P)) for l in range(1, 117)],
        np.float32,
    )
    tb2 = (
        ndi.map_coordinates(tb.astype(float), nib.affines.apply_affine(np.linalg.inv(T[1]), xyz).T, order=1).reshape(G)
        > 0.5
    )
    dice = lambda k: float(2 * (k & tb2).sum() / (k.sum() + tb2.sum()))
    out.update(
        s=s,
        again=[],
        mask=mask,
        roi=roi,
        nv=nv,
        nraw=nraw,
        mot=mot,
        out=o,
        cens=float(bad.mean()),
        cens_mot=float(cm.mean()),
        enorm=float(en.mean()),
        despiked=float(np.mean(dsp)),
        dice=dice(mask),
        rank=int(np.linalg.matrix_rank(X[keep])),
        ncol=X.shape[1],
        sec=time.time() - t0,
        rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6,
    )
    del P
    for k in more:
        o2, m2, _, _ = maps(k)
        out["again"].append({"mask": m2, "dice": dice(m2), **{n: o2[n] for n in ("prerate#0", "prerate#1", "epi", "t1")}})
    out["sec"] = time.time() - t0
    tick("glm")
    return out


# --- group ---
def ols(Y, C, k):
    X = np.c_[np.ones(len(C)), C - C.mean(0)] if C is not None else np.ones((len(Y), 1))
    p = np.linalg.pinv(X)
    b = p @ Y
    r = Y - X @ b
    df = len(X) - X.shape[1]
    s = np.sqrt((r**2).sum(0) / df * (p @ p.T)[k, k])
    return b[k], b[k] / s, df


def found(t, df, pv, mask, touch, mn=100, sign=1):
    """whether a map has a cluster (NN1) of at least mn voxels with the given sign that shares a voxel with `touch`"""
    l, n = ndi.label((sign * t > T.isf(pv / 2, df)) & mask)
    sz = np.bincount(l.ravel(), minlength=n + 1)
    return any(sz[i] >= mn for i in np.unique(l[touch & mask]) if i)


def box(m, pad):
    w = np.argwhere(m)
    return tuple(slice(max(a - pad, 0), b + pad + 1) for a, b in zip(w.min(0), w.max(0)))


def power_covariate(Y, C, k, effect, mask, touch, factors, n, rng, pv, n_paper=56):
    """share of n simulated data sets in which a cluster is found in `touch`, for each factor. Each data set is the
    participants' residuals from the regression on C (all covariates), with participants permuted, plus an effect of
    covariate k. The effect is a t map of a study of n_paper participants, turned into a slope per SD of the covariate
    (after the others are regressed out) in units of the residual SD, t / sqrt(n_paper), times the factor. Volumes are
    cut to a box around `touch`. A standard permutation of residuals (Freedman and Lane), which keeps their spatial form."""
    X = np.c_[np.ones(len(C)), C - C.mean(0)]
    df = len(X) - X.shape[1]
    H = np.linalg.pinv(X)
    r = (Y - X @ (H @ Y)).astype(np.float32)
    sd = np.sqrt((r**2).sum(0) / df)
    r *= np.sqrt(len(X) / df)
    o = np.delete(X, k, 1)
    z = X[:, k] - o @ (np.linalg.pinv(o) @ X[:, k])
    e = np.outer(z / z.std(), effect[mask] / np.sqrt(n_paper) * sd)
    hit = np.zeros(len(factors))
    for _ in range(n):
        q = r[rng.permutation(len(r))]
        for i, f in enumerate(factors):
            y = q + f * e
            b = H @ y
            s = np.sqrt(((y - X @ b) ** 2).sum(0) / df * (H[k] @ H[k]))
            hit[i] += found(vol(b[k] / s, mask), df, pv, mask, touch)
    return hit / n


def blob(centre, peak, edge, voxels, shape):
    """a round effect in t units: `peak` at its centre, falling as a Gaussian to `edge` at the radius of a sphere of that many voxels"""
    r2 = ((np.indices(shape).T - centre).T ** 2).sum(0)
    R2 = (3 * voxels / (4 * np.pi)) ** (2 / 3)
    return peak * np.exp(-r2 / R2 * np.log(peak / edge)), r2 <= R2


def power_mean(Y, mask, peak, voxels, factors, n, rng, pv, n_paper=56, sign=-1):
    """as power_covariate, for a one-sample test: residuals with random signs, plus a round effect at a random voxel of the mask"""
    df = len(Y) - 1
    r = (Y - Y.mean(0)).astype(np.float32)
    sd = np.sqrt((r**2).sum(0) / df)
    V = np.zeros(mask.shape, int)
    V[mask] = np.arange(mask.sum())
    at = np.argwhere(mask)
    hit = np.zeros(len(factors))
    for _ in range(n):
        c = at[rng.integers(len(at))]
        e, ins = blob(c, peak, T.isf(pv / 2, n_paper - 1), voxels, mask.shape)
        b = box(ins, 8)
        m = mask[b]
        q = r[:, V[b][m]] * rng.choice([-1, 1], len(r))[:, None] * np.sqrt(len(r) / df)
        s0 = sd[V[b][m]]
        for i, f in enumerate(factors):
            y = q + sign * f * e[b][m] / np.sqrt(n_paper) * s0
            t = y.mean(0) / (y.std(0, ddof=1) / np.sqrt(len(y)))
            hit[i] += found(vol(t, m), df, pv, m, ins[b], sign=sign)
    return hit / n


def clus(tm, df, pv, mask, Ga, L, names, REG, mn=100, nn=1, sign=0):
    """clusters (sign, voxels, peak t, peak [x,y,z] in Talairach mm with left and posterior negative, voxels in the ACC and vmPFC labels, AAL label of the peak)"""
    th = T.isf(pv / 2, df)
    o = []
    for sg in ((1, -1) if sign == 0 else (sign,)):
        l, n = ndi.label((sg * tm > th) & mask, ndi.generate_binary_structure(3, nn))
        sz = np.bincount(l.ravel(), minlength=n + 1)[1:]
        for i in np.argsort(-sz):
            if sz[i] < mn:
                break
            w = np.argwhere(l == i + 1)
            v = sg * tm[l == i + 1]
            j = w[v.argmax()]
            o.append(
                (
                    sg,
                    int(sz[i]),
                    round(float(sg * v.max()), 2),
                    (Ga @ np.r_[j, 1])[:3].round(0).astype(int).tolist(),
                    int(REG[l == i + 1].sum()),
                    names.get(int(L[tuple(j)]), "-"),
                )
            )
    return o


def vol(v, m):
    z = np.zeros(m.shape)
    z[m] = v
    return z


def th2C(th):
    return np.c_[1 / (1 + np.exp(-th[:, -1])), th[:, :-1]]


def urls(F, s):
    """the pinned addresses of a subject's T1, bold runs and sidecars"""
    b = f"{s}/ses-visit1/"
    f = b + f"func/{s}_ses-visit1_task-MMI_run-%d_bold"
    n = [b + f"anat/{s}_ses-visit1_run-1_T1w.nii.gz"] + [f % k + x for x in (".nii.gz", ".json") for k in (1, 2, 3)]
    u = [F[x][0] for x in n]
    return (u[0], u[1:4], u[4:7]), n


def job(a):
    s, U, e, TT, LAB, seed = a
    return subject(s, U, e, TT, LAB, GRID, GRID_AFFINE, seed)


def job_warp(a):
    # the mapping of one subject under one seed, for the check of how much the seed matters
    s, U, TT, seed, g = a
    A, aa = nii(U[0])
    D, af = nii(U[1][0])
    E = D[..., 4:].mean(-1)
    return warps(A, aa, E, af, automask(E), TT, seed, g)[0]


def deposited(name, FIG4):
    """an image of Figure4_SourceData on the grid, with its sub-brick labels and statistic parameters"""
    b = []
    for x in (".HEAD", ".BRIK"):
        u, h = FIG4[name + x]
        y = get(u)
        assert hashlib.sha256(y).hexdigest() == h
        b.append(y)
    H = b[0].decode("latin1")
    sh, A, att = afni_head(H)
    assert np.allclose(A, GRID_AFFINE)
    fac = [float(x) or 1 for x in att("BRICK_FLOAT_FACS")]
    v = (
        np.frombuffer(b[1], "<i2").reshape((-1,) + tuple(sh)[::-1]).transpose(0, 3, 2, 1)
        * np.array(fac)[:, None, None, None]
    )
    lab = (
        re.split(r"name\s*=\s*BRICK_LABS\s*\n", H)[1]
        .split("\n", 1)[1]
        .split("\n\n")[0]
        .strip()
        .lstrip("'")
        .split("~")[: len(v)]
    )
    return v, lab


def labels(img, aff):
    """nearest label of an atlas at each voxel of the grid"""
    g = np.argwhere(np.ones(GRID, bool))
    return ndi.map_coordinates(
        img, np.round(apply(np.linalg.inv(aff) @ GRID_AFFINE, g)).T, order=0, mode="constant"
    ).reshape(GRID)
