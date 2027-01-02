"""Loading and measures for OpenNeuro ds004460 (Gramann et al. 2021, full-body and joystick rotation).

Where the parameters come from. "M1" to "M6" are the methods in the opening comment of
claims/gramann-2021.yaml, which cites the paper (doi:10.1038/s41598-021-97749-8) and its supplement. "BP" is the
authors' toolbox, github.com/BeMoBIL/bemobil-pipeline at commit 4161fd5f. "Substitution" marks a step the
paper did by hand or with software not run here. "Standard choice" marks a detail that the paper does not give
and that is not expected to change an outcome.

Nothing is written to disk. Files are read over HTTP from the pinned snapshot, EEG in byte ranges.
"""
import os
for _k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_k, "1")
os.environ.setdefault("OPENBLAS_L2_SIZE", "2048")   # OpenMathLib/OpenBLAS#6021
# The clusters change with rounding, so every machine takes the same code path (AVX2, no AVX-512).
for _k, _v in (("OPENBLAS_CORETYPE", "Haswell"), ("NPY_DISABLE_CPU_FEATURES", "X86_V4 AVX512_ICL AVX512_SPR"),
               ("NUMBA_CPU_NAME", "haswell"), ("NUMBA_CPU_FEATURES", "+avx2,+fma,+bmi,+bmi2")):
    os.environ.setdefault(_k, _v)
import gzip
import io
import itertools
import json
import re
import time
import warnings
import zlib
from concurrent.futures import ThreadPoolExecutor

warnings.filterwarnings("ignore", message="IProgress not found")

import numba
import numpy as np
import pandas as pd
import requests
import scipy.io as sio
import scipy.signal as sg
import scipy.stats as ss
from scipy.ndimage import label
from scipy.optimize import least_squares, minimize
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

PAPER = "gramann-2021"
DATASET, TAG = "ds004460", "1.1.0"
VOL_URL = ("https://raw.githubusercontent.com/sccn/dipfit/11b264a49322bf1805d659d2415deb65dde39c80/"
           "standard_BEM/standard_vol.mat")
SUBJECTS = [s for s in range(1, 21) if s != 8]   # sub-08 stopped after the first block of physR
CONDS = ("body", "joy")                          # physR, joyR
FS = 250.0                                       # EEG rate after decimation (standard choice; ERSPs go to 100 Hz)
FM = 100.0                                       # common rate of the motion data (standard choice)
BANDS = [(4, 6.5), (7, 9.5), (10, 12.5), (13, 15.5), (16, 18.5), (19, 21.5), (22, 24.5), (25, 27.5), (28, 30.5)]
EEG_ROWS = np.r_[0:156, 159]                     # rows N29 to N31 are spare inputs with no electrode
LEGEND = {"rsc": (8, -42, 18), "parietal": (44, -63, 23), "occipital": (9, -81, 20), "eye": (4, 46, -28),
          "neck": (54, -85, -10)}                # cluster centroids, legend of Figure 1E (Talairach)
ROI = np.array([0, -45, 10.0])                   # Methods, Repetitive clustering approach
_FILES = {}


def seed(claim, k=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + k


# ---------------------------------------------------------------- files

def files(tag=TAG):
    """{path: dict(url, size, id)} of a snapshot, the pinned one by default, from OpenNeuro's GraphQL API."""
    if tag not in _FILES:
        q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
             % (DATASET, tag))
        for k in range(6):
            try:
                r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=60).json()
                _FILES[tag] = {f["filename"]: dict(url=f["urls"][0], size=f["size"], id=f["id"])
                               for f in r["data"]["snapshot"]["files"] if f["urls"]}
                break
            except (requests.RequestException, KeyError, TypeError, ValueError):
                time.sleep(3 * (k + 1))
    return _FILES[tag]


def fetch(path_or_url, start=None, stop=None):
    """Bytes of a file (or of a range of it)."""
    url = path_or_url if path_or_url.startswith("http") else files()[path_or_url]["url"]
    h = {"Accept-Encoding": "identity"}
    if start is not None:
        h["Range"] = f"bytes={start}-{stop - 1}"
    for k in range(7):
        try:
            r = requests.get(url, headers=h, timeout=90, stream=True)
            if r.status_code in (200, 206):
                b = r.raw.read(decode_content=False)   # one motion file is served with a false gzip header
                if start is None or len(b) == stop - start:
                    return gzip.decompress(b) if start is None and b[:2] == b"\x1f\x8b" else b
        except Exception:
            pass
        time.sleep(1 + 2 * k)
    raise IOError(f"could not read {url}")


def read_tsv(path, **kw):
    return pd.read_csv(io.BytesIO(fetch(path)), sep="\t", **kw)


def stem(s, c, kind="eeg"):
    return f"sub-{s:02d}/ses-{c}/{kind}/sub-{s:02d}_ses-{c}"


def motion_path(s, c):
    return stem(s, c, "motion") + ("_task-Rotation_tracksys-HTCVive_motion.tsv" if c == "body"
                                   else "_task-Rotation_tracksys-VIRPos_motion.tsv")


# ---------------------------------------------------------------- trials and motion

_NUM = r"-?\d+\.?\d*(?:e-?\d+)?"
_TRIAL = re.compile(r"(start_outward_rotation|end_outward_rotation|start_back_rotation|end_back_rotation):"
                    r"(.*),(test|learn),(?:learn:)?(\d+),(clock|anticlock),(fast|slow),(-?[\d.]+)")


def trials(ev):
    """One row per trial from the marker strings: type, direction, speed, sphere end angle, times of the four
    phase markers, and p_<marker>, the yaw logged with the marker (absent in sub-01 and sub-02)."""
    T, cur, last = [], None, None
    for o, v in zip(ev.onset.values, ev.value.astype(str).values):
        m = _TRIAL.match(v)
        if m:
            last = m[1]
            if last == "start_outward_rotation":
                cur = dict(type=m[3], nr=int(m[4]), dir=m[5], speed=m[6], ang=float(m[7]))
                T.append(cur)
            cur[last] = o
        elif v.startswith("posori:") and cur is not None:
            cur["p_" + last] = float(re.findall(_NUM, v)[3])
    return pd.DataFrame(T).rename(columns=dict(start_outward_rotation="t0", end_outward_rotation="t1",
                                               start_back_rotation="t2", end_back_rotation="t3"))


def load_motion(s, c):
    """Raw head (physR) or view (joyR) stream: times on the EEG clock, quaternions w, x, y, z, positions.
    The clock offset is the difference of acq_time between the two rows of scans.tsv."""
    m = pd.read_csv(io.BytesIO(fetch(motion_path(s, c))), sep="\t", header=None, dtype=float).values
    sc = read_tsv(f"sub-{s:02d}/ses-{c}/sub-{s:02d}_ses-{c}_scans.tsv")
    a = pd.to_datetime(sc.acq_time)
    i = [k for k, n in enumerate(sc.filename) if "VIRPos" in n or "HTCVive" in n][0]
    off = (a[i] - a[0]).total_seconds()
    return m[:, -1] - m[0, -1] + off, m[:, :4], m[:, 4:7], off


def yaw_of(q):
    """Yaw in degrees about the vertical axis, unwrapped."""
    q = q * np.cumprod(np.r_[1, np.where((q[1:] * q[:-1]).sum(1) < 0, -1, 1)])[:, None]
    w, x, y, z = q.T
    return np.degrees(np.unwrap(np.arctan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z))))


def yaw_velocity(t, q):
    """M1: 6 Hz zero-lag low-pass FIR on the quaternions, Euler yaw, absolute time derivative. The filter's
    length (1.1 s, Hamming) is a standard choice."""
    q = q * np.cumprod(np.r_[1, np.where((q[1:] * q[:-1]).sum(1) < 0, -1, 1)])[:, None]
    g = np.arange(t[0], t[-1], 1 / FM)
    q = np.stack([np.interp(g, t, c) for c in q.T], 1)
    h = sg.firwin(111, 6, fs=FM)
    q = sg.oaconvolve(np.pad(q, ((55, 55), (0, 0)), mode="edge"), h[:, None], mode="valid", axes=0)
    Y = yaw_of(q)
    return g, Y, np.abs(np.gradient(Y) * FM)


def detect(v, coarse, bp=False, buffer=2.0, min_dur=0.285):
    """M1 movement onsets and offsets (sample indices), the loop of BP's bemobil_detect_motion_startstops.m.
    Fine threshold: 5% of the maximum in the 2 s after the coarse crossing (Methods), or with bp=True the
    minimum plus 5% of the range there (BP)."""
    nb, nmin, n = int(buffer * FM), min_dur * FM, len(v)
    st, en, last, i = [], [], -1, 0
    above = np.flatnonzero(v > coarse)
    while True:
        k = np.searchsorted(above, i)
        if k == len(above) or above[k] > n - nb - 1:
            break
        i = above[k]
        w = v[i:i + nb + 1]
        fine = w.min() + 0.05 * (w.max() - w.min()) if bp else 0.05 * w.max()
        j = i
        while v[j] > fine and j > last + 1:
            j -= 1
        e = i
        while e < n and v[e] >= fine:
            e += 1
        if e >= n - nb:
            break
        if e - 1 - j > nmin:
            st.append(j)
            en.append(e - 1)
        last, i = e, e + 1
    return np.array(st, int), np.array(en, int)


def behaviour(s, conds=CONDS):
    """Trials of one participant with yaw at the markers and, for the four readings of M1, the first movement
    onset and its offset after the sphere. Returns (trials, {cond: (times, yaw, speed)})."""
    M, T = {}, {}
    for c in conds:
        t, q, _, off = load_motion(s, c)
        T[c] = trials(read_tsv(stem(s, c) + "_task-Rotation_events.tsv")).assign(s=s, c=c, off_clock=off)
        Yr = yaw_of(q)
        M[c] = (*yaw_velocity(t, q), t, Yr)
    both = np.quantile(np.concatenate([M[c][2] for c in conds]), 0.65)
    out = []
    for c in conds:
        g, Y, v, t, Yr = M[c]
        d = T[c][T[c].type == "test"].reset_index(drop=True)
        at = lambda x: np.interp(x, t, Yr)
        d["yaw0"], d["yaw3"] = at(d.t0), at(d.t3)
        d["yaw0b"] = [Yr[(t >= o - 0.2) & (t <= o)].mean() for o in d.t0]       # mean of the 200 ms baseline
        rng = lambda a, b: float(np.ptp(Y[(g >= a) & (g <= b)])) if b > a + 0.01 else 0.0
        for th, x in (("cond", np.quantile(v, 0.65)), ("both", both)):
            for bp in (False, True):
                st, en = detect(v, x, bp)
                a, b = g[st], g[en]
                r = []
                for o, e in zip(d.t0, d.t1):
                    i, k = np.searchsorted(a, o), np.searchsorted(b, o)
                    on = a[i] if i < len(a) else np.inf
                    of = b[i] if i < len(a) else np.inf
                    mk = bool(((a >= o - 0.2) & (a <= o)).any() or ((b >= o - 0.2) & (b <= o)).any())
                    ed = (np.percentile(v[st[i]:en[i] + 1], np.arange(10, 101, 10)) if on < e and np.isfinite(of)
                          else np.full(10, np.nan))
                    r.append((on, of, bool(k < len(b) and b[k] < on), rng(o, min(on, e)), mk, ed))
                n = f"{th}{'_bp' if bp else ''}"
                for q_, name in enumerate(("on", "off", "first_off", "rmov", "mark", "edges")):
                    d[f"{name}:{n}"] = [y[q_] for y in r]
        d["r500"] = [rng(o - 0.5, o) for o in d.t0]
        d["r200"] = [rng(o - 0.2, o) for o in d.t0]
        out.append(d)
    return pd.concat(out, ignore_index=True), {c: M[c][:3] for c in conds}


# ---------------------------------------------------------------- statistics of behaviour (M3)

def rm_anova(X, names):
    """Repeated measures ANOVA on an array (participant, factor 1, factor 2, ...). Greenhouse-Geisser degrees of
    freedom where Mauchly's test has p < 0.05, as SPSS reports them and as M3 says."""
    n, k, out = X.shape[0], X.shape[1:], {}
    con = lambda m: np.linalg.qr(np.c_[np.ones(m), np.eye(m)[:, :m - 1]])[0][:, 1:]
    for r in range(1, len(k) + 1):
        for cmb in itertools.combinations(range(len(k)), r):
            M = np.ones((1, 1))
            for i in range(len(k)):
                M = np.kron(M, con(k[i]) if i in cmb else np.ones((k[i], 1)) / np.sqrt(k[i]))
            z = X.reshape(n, -1) @ M
            p = z.shape[1]
            S = np.atleast_2d(np.cov(z.T))
            F = n * (z.mean(0) @ z.mean(0)) / np.trace(S)
            d1, d2, eps, pm = p, p * (n - 1), 1.0, 1.0
            if p > 1:
                W = np.linalg.det(S) / (np.trace(S) / p) ** p
                chi = -(n - 1) * (1 - (2 * p * p + p + 2) / (6 * p * (n - 1))) * np.log(W)
                pm = ss.chi2.sf(chi, p * (p + 1) / 2 - 1)
                if pm < 0.05:
                    eps = np.trace(S) ** 2 / (p * np.sum(S * S))
            out[" x ".join(names[i] for i in cmb)] = dict(
                F=float(F), df1=d1 * eps, df2=d2 * eps, p=float(ss.f.sf(F, d1 * eps, d2 * eps)),
                eta2p=float(F * d1 / (F * d1 + d2)), mauchly_p=float(pm))
    return pd.DataFrame(out).T


def wrap(x):
    return (np.asarray(x) + 180) % 360 - 180


CELLS = [(c, d, e) for c in CONDS for d in ("clock", "anticlock") for e in (45, 90, 135)]


def heading_error(T, start="yaw0", rule="abs", wrapped=True):
    """M2. Signed error, positive for an overshoot (sign inverted for anti-clockwise trials). Filler trials out;
    outliers out per participant and condition, rule "abs" (absolute error above mean + 3 SD) or "signed"
    (signed error beyond 3 SD of the mean). Returns the kept trials, with columns e and cat."""
    e = -np.where(T.dir == "clock", 1, -1) * (T.yaw3 - T[start])
    d = T.assign(e=wrap(e) if wrapped else e, cat=np.select(
        [T.ang.between(30, 60), T.ang.between(75, 105), T.ang.between(120, 150)], [45, 90, 135], 0))
    d = d[d.cat > 0]
    x = d.e.abs() if rule == "abs" else d.e
    g = x.groupby([d.s, d.c])
    dev = (x - g.transform("mean")) if rule == "abs" else (x - g.transform("mean")).abs()
    return d[dev <= 3 * g.transform("std")]


def cell_means(V, absolute=True):
    """Participant x condition (physR, joyR) x direction (clockwise, anti-clockwise) x eccentricity."""
    p = V.assign(a=V.e.abs() if absolute else V.e).pivot_table(index="s", columns=["c", "dir", "cat"], values="a")
    return p[CELLS].values.reshape(-1, 2, 2, 3)


# ---------------------------------------------------------------- head model and dipoles (M4)

def head_model():
    """DIPFIT's standard MNI boundary element meshes and conductivities, solved with MNE's linear collocation."""
    import mne
    mne.set_log_level("ERROR")
    v = sio.loadmat(io.BytesIO(fetch(VOL_URL)), squeeze_me=True, struct_as_record=False)["vol"]
    out = []
    for bd, i, c in zip(v.bnd, (4, 3, 1), v.cond):
        tr, rr = bd.tri.astype(int) - 1, bd.pnt.astype(float) / 1000
        if np.einsum("ij,ij->i", rr[tr[:, 0]], np.cross(rr[tr[:, 1]], rr[tr[:, 2]])).sum() < 0:
            tr = tr[:, ::-1]
        o = dict(rr=rr, tris=tr, np=len(rr), ntri=len(tr), id=i, sigma=float(c), coord_frame=5)
        mne.surface.complete_surface_info(o, copy=False)
        out.append(o)
    bem = mne.make_bem_solution(out)
    H = dict(sol=bem["solution"], rr=np.concatenate([o["rr"] for o in out]) * 1000,
             mult=np.repeat(bem["source_mult"], [o["np"] for o in out]), skin=out[0]["rr"] * 1000, tris=out[0]["tris"])
    g = np.stack(np.meshgrid(np.arange(-80, 81, 8), np.arange(-112, 90, 8), np.arange(-64, 97, 8), indexing="ij"),
                 -1).reshape(-1, 3).astype(float)
    inside = mne.surface._CheckInside(out[0])(g / 1000)
    H["grid"] = g[inside]                         # start points of the dipole search, 8 mm (standard choice)
    return H


def project(p, V, F):
    """Nearest points on a mesh, as a matrix of barycentric weights, and the distances."""
    a, e0, e1 = V[F[:, 0]], V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]
    near = cKDTree(V[F].mean(1)).query(p, k=40)[1]
    W, d = np.zeros((len(p), len(V))), np.zeros(len(p))
    for i, q in enumerate(p):
        best = (np.inf,)
        for f in near[i]:
            A = np.c_[e0[f], e1[f]]
            u, v = np.maximum(np.linalg.lstsq(A, q - a[f], rcond=None)[0], 0)
            if u + v > 1:
                u, v = u / (u + v), v / (u + v)
            dd = np.linalg.norm(q - a[f] - A @ [u, v])
            if dd < best[0]:
                best = (dd, f, u, v)
        d[i], f, u, v = best
        W[i, F[f]] += [1 - u - v, u, v]
    return W, d


def coregister(P, neck, H):
    """Measured electrodes (x anterior, y left, z up, origin between the ears) rotated, shifted and rescaled to
    the skin mesh (Methods, ICA). Least squares on the scalp electrodes with a weak pull to the start, which puts
    the origin between the template's pre-auricular points (standard_1005.elc: 0, -20, -48)."""
    V, F = H["skin"], H["tris"]
    w = [(a, b, 1 - a - b) for a in np.linspace(0, 1, 6) for b in np.linspace(0, 1, 6) if a + b < 1.0001]
    tree = cKDTree(np.concatenate([a * V[F[:, 0]] + b * V[F[:, 1]] + c * V[F[:, 2]] for a, b, c in w]))
    q = np.c_[-P[:, 1], P[:, 0], P[:, 2]]
    f = lambda x: ((q * (1 + x[6:9])) @ Rotation.from_euler("xyz", x[:3]).as_matrix().T
                   + np.array([0, -20, -48]) + x[3:6] * 100)
    res = lambda x: np.r_[tree.query(f(x)[~neck])[0], np.sqrt((~neck).sum()) * 9 * x]
    x = least_squares(res, np.zeros(9), diff_step=1e-3).x
    return f(x), float(tree.query(f(x)[~neck])[0].mean())


def lead_field(S, H, r):
    """Average-referenced potentials at the electrodes for unit dipoles at r (n x 3): n x electrodes x 3."""
    d = H["rr"][None] - np.atleast_2d(r)[:, None]
    v = d / np.maximum(np.linalg.norm(d, axis=2, keepdims=True), 3) ** 3
    return np.einsum("ek,nkc->nec", S, v, optimize=True)


def electrode_matrix(E, H):
    """Average-referenced map from the potentials of the boundary elements to the electrodes."""
    W, _ = project(E, H["skin"], H["tris"])
    S = W @ H["sol"][:len(H["skin"])] * H["mult"][None]
    return S - S.mean(0)


def fit_dipoles(A, E, H):
    """One equivalent dipole per column of the mixing matrix A: grid search, then simplex search of the
    position with free moment. Like DIPFIT the position may leave the brain, as the paper's eye and neck clusters
    do; a soft bound keeps it near the head. The bound's penalty steers the search only and is not part of the
    residual variance returned. Returns MNI positions (mm), residual variances and the share of fits it touched."""
    S = electrode_matrix(E, H)
    M = A - A.mean(0)
    M = M / np.linalg.norm(M, axis=0)
    g, ex = H["grid"], []
    for i in range(0, len(g), 500):
        Q = np.linalg.qr(lead_field(S, H, g[i:i + 500]))[0]
        ex.append((np.einsum("nec,em->ncm", Q, M, optimize=True) ** 2).sum(1))
    ex, pos, rv, hit = np.concatenate(ex), [], [], []
    pen = lambda r: max(0, np.linalg.norm((r - [0, -15, 0]) / [110, 130, 110]) - 1) * 10
    for j in range(M.shape[1]):
        def resid(r):
            q = np.linalg.qr(lead_field(S, H, r)[0])[0]
            return 1 - ((q.T @ M[:, j]) ** 2).sum()

        def cost(r):
            return resid(r) + pen(r)
        p0 = g[ex[:, j].argmax()]
        o = minimize(cost, p0, method="Nelder-Mead", options=dict(
            initial_simplex=p0 + np.r_[np.zeros((1, 3)), np.eye(3) * 6], xatol=0.5, fatol=1e-5, maxiter=120))
        pos.append(o.x)
        rv.append(resid(o.x))
        hit.append(pen(o.x) > 0)
    return np.array(pos), np.array(rv), float(np.mean(hit))


def dipole_recovery(s, H, n=40, noise=0.1, rng_seed=0):
    """Check of fit_dipoles: n dipoles at random places inside the brain with random moments, seen by the electrodes
    of participant s with noise (share of the map's variance), are fitted again. Returns the location errors in mm
    and the residual variances. The same head model makes and fits the maps, so it tests the search and the
    electrode handling, not the model."""
    rng = np.random.default_rng(rng_seed)
    _, P, neck = electrodes(s)
    E, _ = coregister(P, neck, H)
    g = H["grid"]
    r = g[rng.choice(len(g), n, replace=False)] + rng.uniform(-4, 4, (n, 3))
    m = rng.normal(size=(n, 3))
    A = np.einsum("nec,nc->en", lead_field(electrode_matrix(E, H), H, r), m)
    A /= A.std(0)
    A += rng.normal(size=A.shape) * np.sqrt(noise / (1 - noise))
    pos, rv, _ = fit_dipoles(A, E, H)
    return np.linalg.norm(pos - r, axis=1), rv


def _recovery_job(a):
    return dipole_recovery(*a)


def mni2tal(p):
    """Brett's transform, as EEGLAB uses to give Talairach coordinates."""
    p = np.atleast_2d(p)
    u = np.array([[.99, 0, 0], [0, .9688, .046], [0, -.0485, .9189]])
    lo = np.array([[.99, 0, 0], [0, .9688, .042], [0, -.0485, .839]])
    return np.where(p[:, 2:] >= 0, p @ u.T, p @ lo.T)


# ---------------------------------------------------------------- EEG of one participant

def electrodes(s):
    e = read_tsv(stem(s, "body") + "_electrodes.tsv")
    neck = np.array([n.startswith("n") and n != "n32" for n in e.name])   # n32 is the vertex electrode
    return e.name.tolist(), e[["x", "y", "z"]].values, neck


def eeg_len(s, c):
    return (files()[stem(s, c) + "_task-Rotation_eeg.eeg"]["size"] // 640 + 3) // 4


def read_eeg(s, c, out=None, threads=4):
    """The 157 electrodes at 250 Hz, float32 microvolts, streamed in 20 s ranges (anti-alias FIR at 110 Hz)."""
    p = stem(s, c) + "_task-Rotation_eeg.eeg"
    fb, step = 640, 20000
    n = files()[p]["size"] // fb
    h = sg.firwin(81, 110, fs=1000).astype("f4")
    H = 40
    out = np.zeros((len(EEG_ROWS), (n + 3) // 4), "f4") if out is None else out

    def one(i0):
        a, b = max(0, i0 - H), min(n, i0 + step + H)
        x = np.frombuffer(fetch(p, a * fb, b * fb), "<f4").reshape(-1, 160)[:, EEG_ROWS]
        x = np.pad(x, ((H - (i0 - a), i0 + step + H - b), (0, 0)), mode="edge")
        y = sg.upfirdn(h, x.T, 1, 1, axis=1)[:, 2 * H:2 * H + step][:, ::4]
        k = i0 // 4
        m = min(y.shape[1], out.shape[1] - k)
        out[:, k:k + m] = y[:, :m]
    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(one, range(0, n, step)))
    return out


def highpass(X):
    """Zero-phase Hamming FIR of order 826, pass-band edge 1 Hz (Methods, ICA; the paper prints order 827)."""
    h = sg.firwin(827, 0.5, fs=FS, pass_zero=False).astype("f4")
    for i in range(len(X)):
        X[i] = sg.oaconvolve(np.pad(X[i] - X[i].mean(), 413, mode="edge"), h, mode="valid")
    return X


def bad_channels(X, P, neck, thr=0.7, thr_neck=0.4):
    """Substitution for the manual choice of bad channels. A channel is bad when it is flat (SD below 1 uV), its
    log SD is more than 4 robust SDs from that of its group (scalp or neck), or its median correlation at
    1 to 40 Hz with the distance-weighted mean of its six nearest good channels is below 0.7 (scalp) or 0.4
    (neck). The worst channel of each neighbourhood goes first, then the rest are tested again."""
    nw = X.shape[1] // 1250
    W = X[:, :nw * 1250].reshape(len(X), nw, 1250)
    sd = np.array([np.median(w.std(1)) for w in W])
    z = np.log(sd + 1e-6)
    b, a = sg.butter(4, [1 / 125, 40 / 125], "band")
    S = sg.filtfilt(b, a, W[:, np.unique(np.linspace(0, nw - 1, 60).astype(int))].astype("f8"), axis=2)
    S -= S.mean(2, keepdims=True)
    D = np.linalg.norm(P[:, None] - P[None], axis=2)
    flat, rz = sd < 1, np.zeros(len(X))
    for g in (neck, ~neck):
        q = z[g & ~flat]
        rz[g] = (z[g] - np.median(q)) / (1.4826 * np.median(abs(q - np.median(q))))
    bad = flat | (abs(rz) > 4)
    lim = np.where(neck, thr_neck, thr)
    while True:
        rel, nbs = np.full(len(X), np.nan), {}
        for i in np.flatnonzero(~bad):
            nbs[i] = nb = [j for j in np.argsort(D[i]) if j != i and not bad[j]][:6]
            w = 1 / D[i, nb]
            y = np.tensordot(w / w.sum(), S[nb], 1)
            rel[i] = np.median((S[i] * y).sum(1) / np.sqrt((S[i] ** 2).sum(1) * (y ** 2).sum(1) + 1e-9)) - lim[i]
        new = [i for i in nbs if rel[i] < 0 and rel[i] <= min(rel[j] for j in nbs[i])]
        if not new:
            return bad
        bad[new] = True


def spline_matrix(src, dst, n=50, m=4):
    """Spherical spline interpolation (Perrin et al. 1989) from electrodes src to dst."""
    from numpy.polynomial.legendre import legval
    c = np.linalg.lstsq(np.c_[2 * src, np.ones(len(src))], (src ** 2).sum(1), rcond=None)[0][:3]
    u = lambda p: (p - c) / np.linalg.norm(p - c, axis=1, keepdims=True)
    co = np.r_[0, [(2 * k + 1) / (k * (k + 1)) ** m for k in range(1, n)]] / (4 * np.pi)
    G = legval(u(src) @ u(src).T, co) + 1e-5 * np.eye(len(src))
    N = len(src)
    A = np.block([[G, np.ones((N, 1))], [np.ones((1, N)), np.zeros((1, 1))]])
    return np.hstack([legval(u(dst) @ u(src).T, co), np.ones((len(dst), 1))]) @ np.linalg.pinv(A)[:, :N]


def bad_segments(X, frac=0.1):
    """Substitution for the manual rejection of time segments: the worst 10% of 1 s windows by the four features
    of BP's bemobil_reject_continuous.m, equally weighted. True for samples to leave out of the ICA."""
    n = X.shape[1] // 250
    W = X[:, :n * 250].reshape(len(X), n, 250)
    mu, sd = W.mean(2), np.stack([w.std(1) for w in W])
    f = np.stack([abs(mu).mean(0), mu.std(0), sd.mean(0), sd.std(0)])
    score = (f / np.median(f, 1, keepdims=True)).sum(0)
    return np.r_[np.repeat(score > np.quantile(score, 1 - frac), 250), np.ones(X.shape[1] - n * 250, bool)]


def infomax(Z, maxit=100, tol=2e-3, W=None, m=7, block=8192):
    """Substitution for AMICA: extended infomax ICA on whitened data by preconditioned L-BFGS (the algorithm of
    Picard, Ablin, Cardoso and Gramfort 2018), in float32 blocks. Deterministic; starts from the identity."""
    N, T = Z.shape
    I = np.eye(N)
    W, sgn = (I.copy() if W is None else W.copy()), np.ones(N)
    sub = Z[:, ::max(1, T // 30000)]

    def ev(W, sgn):
        G, W4, s4 = np.zeros((N, N)), W.astype("f4"), sgn[:, None].astype("f4")
        a2, y2, lc = np.zeros(N), np.zeros(N), np.zeros(N)
        for i in range(0, T, block):
            Y = W4 @ Z[:, i:i + block]
            A = np.tanh(Y)
            G += (Y + s4 * A) @ Y.T
            a2 += np.einsum("ij,ij->i", A, A)
            y2 += np.einsum("ij,ij->i", Y, Y)
            a = np.abs(Y)
            lc += (a + np.log1p(np.exp(-2 * a))).sum(1)
        G, y2 = G / T, y2 / T
        crit = (1 - a2 / T) * y2 - (np.diag(G) - y2) * sgn
        return -np.linalg.slogdet(W)[1] + (sgn * lc / T).sum() + y2.sum() / 2, G - I, crit

    L, G, crit = ev(W, sgn)
    S, R, gn = [], [], np.inf
    for it in range(maxit):
        ns = np.where(crit >= 0, 1.0, -1.0)
        if (ns != sgn).any():
            sgn, S, R = ns, [], []
            L, G, crit = ev(W, sgn)
        gn = np.abs(G).max()
        if gn < tol:
            break
        Y = W.astype("f4") @ sub
        D = 1 + sgn[:, None] * (1 - np.tanh(Y) ** 2)
        H = (D.astype("f4") @ (Y * Y).T).astype("f8") / Y.shape[1]
        lam = 0.5 * (H + H.T - np.sqrt((H - H.T) ** 2 + 4))
        H = H + np.where(lam < 0.01, 0.01 - lam, 0)
        q, al = G.copy(), []
        for s, r in zip(S[::-1], R[::-1]):
            rho = 1 / (r * s).sum()
            a = rho * (s * q).sum()
            al.append((a, rho))
            q -= a * r
        q = (H.T * q - q.T) / (H * H.T - 1)
        for (s, r), (a, rho) in zip(zip(S, R), al[::-1]):
            q += s * (a - rho * (r * q).sum())
        step, ok = 1.0, False
        for _ in range(8):
            Wn = (I - step * q) @ W
            Ln, Gn, cn = ev(Wn, sgn)
            if Ln < L:
                ok = True
                break
            step /= 2
        if not ok:
            if not S:
                break
            S, R = [], []
            continue
        s, r = -step * q, Gn - G
        if (s * r).sum() > 0:
            S, R = (S + [s])[-m:], (R + [r])[-m:]
        W, L, G, crit = Wn, Ln, Gn, cn
    return W, it, float(gn)


NF_CLUST, NF = 20, 40


def wavelets(nf, nfft):
    """M5: 3 to 100 Hz log spaced, 3 cycles at 3 Hz to 50 at 100 Hz (newtimef with cycles [3 0.5], log increase).
    Fourier transforms of Morlet wavelets with EEGLAB's width, SD = cycles / (2 pi f)."""
    f = np.geomspace(3, 100, nf)
    sd = np.geomspace(3, 3 * 100 / 3 * 0.5, nf) / (2 * np.pi * f)
    w = np.fft.fftfreq(nfft, 1 / FS)
    return f, np.exp(-0.5 * (2 * np.pi * (w[None] - f[:, None]) * sd[:, None]) ** 2).astype("f4")


def warp_times(tout, on, off, mon, moff):
    """Linear time-warp (M5): output times to times in the trial. Before the sphere and after the offset the
    clock runs at its own rate."""
    return np.interp(tout, [-1, 0, mon, moff, moff + 100], [-1, 0, on, off, off + 100])


def spectrograms(act, t0, on, off, tout, mon, moff, nf, shift=0.0):
    """Warped single-trial power of one component: trials x frequencies x times, each trial divided by its mean
    over the epoch at each frequency. Epochs of 13 s from 1 s before the sphere."""
    import scipy.fft as fft
    n, nfft = int(13 * FS), 4096
    f, H = wavelets(nf, nfft)
    out = np.empty((len(t0), nf, len(tout)), "f4")
    for k in range(len(t0)):
        i = int(round((t0[k] - 1 + shift) * FS))
        x = np.zeros(n, "f4")
        a, b = max(0, i), min(len(act), i + n)
        x[a - i:b - i] = act[a:b]
        P = np.abs(fft.ifft(fft.fft(x - x.mean(), nfft)[None] * H, axis=1)[:, :n]) ** 2
        P /= P.mean(1, keepdims=True)
        u = np.clip((warp_times(tout, on[k], off[k], mon, moff) + 1) * FS, 0, n - 1.001)
        j = u.astype(int)
        w = (u - j).astype("f4")
        out[k] = P[:, j] * (1 - w) + P[:, j + 1] * w
    return out


def iclabel(act, A, E):
    """ICLabel class probabilities (brain, muscle, eye, heart, line noise, channel noise, other) with the network of
    mne-icalabel. act in microvolts at 250 Hz."""
    import mne
    from types import SimpleNamespace
    from mne_icalabel.iclabel import features as F
    from mne_icalabel.iclabel.network import run_iclabel
    mne.set_log_level("ERROR")
    nm = [f"E{i}" for i in range(len(E))]
    info = mne.create_info(nm, FS, "eeg")
    info.set_montage(mne.channels.make_dig_montage(dict(zip(nm, E / 1000)), coord_frame="head"))
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        raw = mne.io.RawArray(np.zeros((len(E), act.shape[1])), info)
        ica = SimpleNamespace(n_components_=act.shape[0])
        x = act.astype("f8")
        topo = F._eeg_topoplot(raw, A, nm)
        psd = F._eeg_rpsd(raw, ica, x)
        ac = F._eeg_autocorr_welch(raw, ica, x)
        return run_iclabel(topo * 0.99, psd * 0.99, ac * 0.99, backend="onnx")


def eeg_subject(args):
    """Everything from the raw EEG of one participant that the later steps need: 70 components with time courses
    (float16, unit SD), maps, dipoles, spectra, ERSPs for clustering and ICLabel probabilities (M4)."""
    s, T, H, mon, moff, thr = args
    t = [time.time()]
    log = dict(s=s)
    nm, P, neck = electrodes(s)
    lens = [eeg_len(s, c) for c in CONDS]
    X, bads = np.zeros((len(EEG_ROWS), sum(lens)), "f4"), []
    for c, a, b in zip(CONDS, (0, lens[0]), (lens[0], sum(lens))):
        read_eeg(s, c, X[:, a:b])
        highpass(X[:, a:b])
        bads.append(bad_channels(X[:, a:b], P, neck, *thr))
    t.append(time.time())
    bad = bads[0] | bads[1]
    G = spline_matrix(P[~bad], P[bad]).astype("f4")
    for i in range(0, X.shape[1], 50000):           # in blocks, to keep the memory low
        b = X[:, i:i + 50000]
        b[bad] = G @ b[~bad]
        b -= b.mean(0)
    keep = np.flatnonzero(~bad_segments(X))
    rank = len(X) - int(bad.sum()) - 1
    idx = keep[::max(1, len(keep) // 300000)]
    Y = X[:, idx].astype("f8")
    Y -= Y.mean(1, keepdims=True)
    w, V = np.linalg.eigh(Y @ Y.T / Y.shape[1])
    w, V = w[::-1][:rank], V[:, ::-1][:, :rank]
    K = (V / np.sqrt(w)).T
    Z = (K @ Y).astype("f4")
    del Y
    W, it1, _ = infomax(np.ascontiguousarray(Z[:, ::4]), maxit=100, tol=5e-3)
    W, it2, gn = infomax(Z, maxit=60, tol=3e-3, W=W)
    del Z
    t.append(time.time())
    U, A = W @ K, (V * np.sqrt(w)) @ np.linalg.inv(W)
    var = (A ** 2).sum(0) * ((U @ X[:, idx]) ** 2).mean(1)
    o = np.argsort(-var)[:70]                       # the 70 components that explain most variance
    U, A = U[o], A[:, o]
    act = (U.astype("f4") @ X)
    del X
    sd = act.std(1)
    act /= sd[:, None]
    A = A * sd
    E, dist = coregister(P, neck, H)
    pos, rv, hit = fit_dipoles(A, E, H)
    t.append(time.time())
    clean = keep[:int(len(keep) // 250 * 250)].reshape(-1, 250)
    clean = clean[(clean[:, -1] - clean[:, 0]) == 249]
    clean = clean[np.linspace(0, len(clean) - 1, min(600, len(clean))).astype(int)].ravel()   # 10 min
    lab = iclabel(act[:, clean] * np.sqrt((A ** 2).mean(0))[:, None], A, E)
    ff, sp = sg.welch(act[:, clean], FS, nperseg=500)
    spec = 10 * np.log10(sp[:, (ff >= 3) & (ff <= 100)] + 1e-12)
    tout = np.r_[np.linspace(-0.2, 0, 5), np.linspace(0, moff, 51)[1:]]
    ersp = np.zeros((70, 2, NF_CLUST, 50), "f4")
    ofs = [0, lens[0]]
    for ci, c in enumerate(CONDS):
        d = T[(T.c == c) & np.isfinite(T["on"]) & np.isfinite(T["off"])].iloc[::2]   # every second trial, for time
        seg = act[:, ofs[ci]:ofs[ci] + lens[ci]]
        for k in range(70):
            M = spectrograms(seg[k], d.t0.values, (d.on - d.t0).values, (d.off - d.t0).values, tout, mon, moff,
                             NF_CLUST).mean(0)
            ersp[k, ci] = 10 * np.log10(M[:, 5:] / M[:, :5].mean(1, keepdims=True))
    t.append(time.time())
    log.update(bad=int(bad.sum()), bad_body=int(bads[0].sum()), bad_joy=int(bads[1].sum()), rank=rank,
               frames=len(idx), outside=hit, it1=it1, it2=it2, grad=gn, coreg_mm=dist, rv_median=float(np.median(rv)),
               brain70=int((lab[:, 0] > 0.7).sum()),
               **{n: round(b - a, 1) for n, a, b in zip(("t_read", "t_ica", "t_dip", "t_ersp"), t, t[1:])})
    return dict(s=s, log=log, act=act.astype("f2"), ofs=ofs, lens=lens, A=A.astype("f4"), pos=pos, rv=rv, lab=lab,
                spec=spec.astype("f4"), ersp=ersp.reshape(70, -1), neck=neck, E=E, bad=bad)


# ---------------------------------------------------------------- clustering (M4)

def feature_space(R):
    """BP's precluster: dipole positions (weight 6), ERSPs (3), spectra (1) and absolute maps (1), each measure
    reduced to 10 principal components and divided by the SD of its first one, positions divided by the SD of
    their distance from the origin (EEGLAB's std_preclust), then 10 dimensions in all. The maps use the scalp electrodes, which are the same cap positions in everyone."""
    def pca(x, n=10):
        x = x - x.mean(0)
        u, s, _ = np.linalg.svd(x, full_matrices=False)
        y = u[:, :n] * s[:n]
        return y / y[:, 0].std()
    pos = np.concatenate([r["pos"] for r in R])
    m = np.concatenate([np.abs(ss.zscore(r["A"][~r["neck"]], axis=0)).T for r in R])
    e = np.concatenate([r["ersp"] for r in R])
    sp = np.concatenate([r["spec"] - r["spec"].mean(1, keepdims=True) for r in R])
    F = np.c_[6 * pos / np.linalg.norm(pos, axis=1).std(), 3 * pca(e), pca(sp), pca(m)]
    F = F - F.mean(0)
    u, s, _ = np.linalg.svd(F, full_matrices=False)
    return u[:, :10] * s[:10]


@numba.njit(fastmath=True, cache=False)
def _near(x, C, buf):
    """Nearest and second nearest centroid of one point: index, distance, second distance."""
    k = C.shape[1]
    buf[:] = 0
    for a in range(C.shape[0]):
        y = x[a]
        for c in range(k):
            buf[c] += (y - C[a, c]) ** 2
    b, d1, d2 = 0, np.float32(np.inf), np.float32(np.inf)
    for c in range(k):
        v = buf[c]
        if v < d1:
            b, d2, d1 = c, d1, v
        elif v < d2:
            d2 = v
    return b, np.sqrt(d1), np.sqrt(d2)


@numba.njit(fastmath=False, cache=False)
def _lloyd(X, C, maxit):
    """Lloyd's algorithm; points whose bounds show that they keep their centroid are skipped (Hamerly 2010),
    which does not change the result. An emptied cluster is dropped, as in EEGLAB's call."""
    n, m = X.shape
    k = C.shape[1]
    lab, up, lo = np.zeros(n, np.int64), np.zeros(n), np.zeros(n)
    buf, S, cnt, mv = np.empty(k, np.float32), np.zeros((k, m)), np.zeros(k), np.zeros(k)
    for i in range(n):
        lab[i], up[i], lo[i] = _near(X[i], C, buf)
        cnt[lab[i]] += 1
        for a in range(m):
            S[lab[i], a] += X[i, a]
    for _ in range(maxit):
        for c in range(k):
            q = 0.0
            for a in range(m):
                new = S[c, a] / cnt[c] if cnt[c] > 0 else 1e6
                q += (new - C[a, c]) ** 2
                C[a, c] = new
            mv[c] = np.sqrt(q) if cnt[c] > 0 else 0.0
        top = mv.max()
        moved = 0
        for i in range(n):
            up[i] += mv[lab[i]]
            lo[i] -= top
            if up[i] > lo[i] - 1e-3:
                b, up[i], lo[i] = _near(X[i], C, buf)
                o = lab[i]
                if b != o:
                    moved += 1
                    lab[i] = b
                    cnt[b] += 1
                    cnt[o] -= 1
                    for a in range(m):
                        S[b, a] += X[i, a]
                        S[o, a] -= X[i, a]
        if moved == 0:
            break
    d2 = np.zeros(n)
    for i in range(n):
        for a in range(m):
            d2[i] += (X[i, a] - C[a, lab[i]]) ** 2
    return lab, d2


@numba.njit(fastmath=True, cache=False)
def _kmeans(X, k, reps, seed, maxit=100):
    """Best of reps runs of Lloyd's algorithm from k-means++ starts (MATLAB's default start)."""
    np.random.seed(seed)
    n, m = X.shape
    best, bl, bd, bC = np.inf, np.zeros(n, np.int64), np.zeros(n), np.zeros((m, k), np.float32)
    for _ in range(reps):
        C, d = np.empty((m, k), np.float32), np.full(n, np.float32(np.inf), np.float32)
        j = np.random.randint(n)
        for c in range(k):
            C[:, c] = X[j]
            tot = 0.0
            for i in range(n):
                q = np.float32(0)
                for a in range(m):
                    q += (X[i, a] - X[j, a]) ** 2
                if q < d[i]:
                    d[i] = q
                tot += d[i]
            u, acc = np.random.random() * tot, 0.0
            for i in range(n):
                acc += d[i]
                if acc >= u:
                    j = i
                    break
        lab, d2 = _lloyd(X, C, maxit)
        t = d2.sum()
        if t < best:
            best, bl, bd, bC = t, lab, d2, C
    return bl, bd, bC


def kmeans_labels(F, sd, k=50, sigma=3, replicates=30):
    """One k-means solution, the best of 30 k-means++ starts as in EEGLAB's robust_kmeans. Outliers by its rule:
    squared distance to the own centroid above 3 SDs of its cluster's and above 3 times the mean over clusters.
    They get label -1 and the rest is clustered again from the centroids found (EEGLAB repeats this up to 5
    times with new starts; once here, for time)."""
    X = np.ascontiguousarray(F, "f4")
    l, d, C = _kmeans(X, k, replicates, int(sd) % 2 ** 31)
    d = d.astype(float)
    n = np.maximum(np.bincount(l, minlength=k), 1)
    mu = np.bincount(l, d, k) / n
    sd_ = np.sqrt(np.maximum(np.bincount(l, d * d, k) / n - mu ** 2, 0))
    out = (d > sigma * sd_[l]) & (d > sigma * mu.mean())
    lab = np.full(len(F), -1, "i2")
    lab[~out] = _lloyd(X[~out], C, 100)[0]
    return lab


def cluster_table(lab, pos, sub, rv, ref=ROI):
    """Per cluster: participants, components, ratio, spread about the centroid, mean RV, centroid, distance."""
    out = []
    for k in range(lab.max() + 1):
        i = lab == k
        if i.any():
            c = pos[i].mean(0)
            out.append((k, len(np.unique(sub[i])), i.sum(), i.sum() / len(np.unique(sub[i])),
                        ((pos[i] - c) ** 2).sum(1).mean(), rv[i].mean() * 100, *c, np.linalg.norm(c - ref),
                        ((pos[i] - ref) ** 2).sum(1).mean()))
    return pd.DataFrame(out, columns="k n_sub n_ic ratio spread rv x y z dist spread_roi".split())


def _kmeans_job(a):
    F, pos, sub, rv, seeds = a
    return [cluster_table(kmeans_labels(F, sd), pos, sub, rv).sort_values("dist").iloc[0].values for sd in seeds]


def solution_scores(Q):
    """BP's ranking of solutions: each measure of the cluster nearest the ROI divided by its maximum over the
    solutions, with weights 2, -3, -1, -1, -3, -1 (Methods)."""
    D = Q[:, 1:10]
    x = D - np.median(D, 0)
    maha = np.einsum("ij,jk,ik->i", x, np.linalg.pinv(np.cov(D.T)), x)
    M = np.c_[D[:, 0], D[:, 2], D[:, 3], D[:, 4], D[:, 8], maha]
    return (M / M.max(0) * np.array([2, -3, -1, -1, -3, -1])).sum(1)


def repeated_clustering(F, pos, sub, rv, n, rng_seed, pool):
    """BP's repeated clustering: n solutions, of each the cluster nearest the ROI. Returns scores, seeds and the
    measures of that cluster."""
    seeds = np.random.default_rng(rng_seed).integers(0, 2 ** 31 - 1, n)
    Q = np.array(sum(pool.map(_kmeans_job, [(F, pos, sub, rv, x) for x in np.array_split(seeds, 40)]), []))
    return solution_scores(Q), seeds, Q


# ---------------------------------------------------------------- ERSPs of a cluster (M5)

def epoch_sets(d, pre="r500", avg=None):
    """Masks of the baseline and ERSP epochs of one condition. avg: |component activity| averaged over the epoch's
    time, trials x components of the cluster. The worst 10% go by the ranks of the Mahalanobis distance (weight
    3), the SD across components (1) and the mean (1), as Supplement, Methods III says. A participant with one
    component has no SD across components; the other two measures then decide."""
    moved = (d[pre] > 5) | (d["rmov"] > 5)
    base = (~moved & np.isfinite(d.on)).values
    ok = (~moved & ~d.first_off & np.isfinite(d.on) & np.isfinite(d.off)).values.copy()
    if avg is not None and ok.sum() > 10:
        i = np.flatnonzero(ok)
        x = avg[i]
        z = x - x.mean(0)
        maha = np.einsum("ij,jk,ik->i", z, np.linalg.pinv(np.atleast_2d(np.cov(x.T))), z)
        rank = 3 * ss.rankdata(maha) + ss.rankdata(x.std(1)) + ss.rankdata(x.mean(1))
        ok[i[np.argsort(rank, kind="stable")[len(i) - int(round(0.1 * len(i))):]]] = False
    return base, ok


def cluster_ersp(a):
    """ERSPs of one participant in one cluster, for each variant. Returns {variant: (cond, freq, time) power
    relative to baseline} and the epoch counts."""
    r, comps, T, mon, moff, tout, variants = a
    nb = (tout < 0).sum()
    out, cnt = {v["name"]: [] for v in variants}, []
    for ci, c in enumerate(CONDS):
        d = T[T.c == c].reset_index(drop=True)
        on, off = (d.on - d.t0).values, (d.off - d.t0).values
        fin = np.isfinite(on) & np.isfinite(off)
        on, off = np.where(fin, on, 1.0), np.where(fin, off, 4.0)
        seg = r["act"][comps, r["ofs"][ci]:r["ofs"][ci] + r["lens"][ci]].astype("f4")
        n = int(13 * FS)
        av, bins = [], []                       # |activity|: mean over the epoch per component, and in 1 s bins
        for o in d.t0:
            i = max(0, int((o - 1) * FS))
            x = np.abs(seg[:, i:i + n])
            x = np.pad(x, ((0, 0), (0, n - x.shape[1])))
            av.append(x.mean(1))
            bins.append(x.mean(0).reshape(13, -1).mean(1))
        av, bins = np.array(av), np.array(bins)
        S = {sh: [spectrograms(x, d.t0.values, on, off, tout, mon, moff, NF, sh) for x in seg]
             for sh in {v.get("shift", 0.0) for v in variants}}
        for v in variants:
            base, ok = epoch_sets(d, v.get("pre", "r500"), bins if v.get("rank") == "time" else av)
            if v.get("base") == "ersp":
                base = ok
            e = [(p[ok].mean(0), p[base][:, :, :nb].mean((0, 2))[:, None]) for p in S[v.get("shift", 0.0)]]
            if v.get("avg") == "bp":                # power and baseline averaged apart; divided at group level
                out[v["name"]].append([np.mean([x[0] for x in e], 0),
                                       np.repeat(np.mean([x[1] for x in e], 0), len(tout), 1)])
            else:
                out[v["name"]].append(np.mean([x[0] / x[1] for x in e], 0))
            if v is variants[0]:
                cnt += [int(base.sum()), int(ok.sum())]
    return r["s"], {k: np.array(v, "f4") for k, v in out.items()}, cnt


def fdr_mask(p, q=0.01):
    """Benjamini-Hochberg (EEGLAB's fdr, 'Parametric')."""
    s = np.sort(p.ravel())
    k = np.flatnonzero(s <= q * np.arange(1, s.size + 1) / s.size)
    return p <= (s[k[-1]] if len(k) else -1)


def perm_p(D, rng, n=2000, boot=False):
    """Two-sided p of the paired t over participants (first axis), by sign flips of each participant's map
    (permutation, the Methods) or by resampling the centred maps with replacement (boot, BP's statcond mode)."""
    N = len(D)
    X = D.reshape(N, -1).astype("f8")
    t = lambda m, q: m / np.sqrt(np.maximum(q - m * m, 1e-12) / (N - 1))
    obs = np.abs(t(X.mean(0), (X * X).mean(0)))
    Z = X - X.mean(0) if boot else X
    Z2, cnt = Z * Z, np.ones(X.shape[1])
    for i in range(0, n, 200):
        if boot:
            w = np.stack([np.bincount(rng.integers(0, N, N), minlength=N) for _ in range(200)]) / N
            s = np.abs(t(w @ Z, w @ Z2))
        else:
            w = rng.choice([-1.0, 1.0], (200, N)) / N
            s = np.abs(t(w @ Z, Z2.mean(0)[None]))
        cnt += (s >= obs - 1e-12).sum(0)
    return (cnt / (n + 1)).reshape(D.shape[1:])


def flip_tests(D, rng, draws=200, n=2000, q=0.01):
    """The test of perm_p without and with its chance part. Exact: every one of the 2^N sign patterns of the N
    participants once. Draws: the same test with n random sign patterns, repeated. With the sum of squares fixed,
    |t| rises with |mean|, so the means are compared; a pattern and its mirror image give the same |mean|, so half of
    the patterns is enough, and a random flip picks each with equal chance. Returns the exact p, and for each draw
    the FDR mask and the smallest p."""
    N, M = len(D), 2 ** (len(D) - 1)
    X = D.reshape(N, -1).astype("f8")
    obs = np.abs(X.mean(0)) * (1 - 1e-10)
    C = np.stack([np.bincount(rng.integers(0, M, n), minlength=M) for _ in range(draws)]).astype("f4")
    exact, cnt = np.zeros(X.shape[1]), np.ones((draws, X.shape[1]))
    for i in range(0, M, 512):
        k = np.arange(i, min(i + 512, M))
        w = 1.0 - 2.0 * ((k[:, None] >> np.arange(N)) & 1)          # the last participant keeps the sign
        h = (np.abs(w @ X) / N >= obs).astype("f4")
        exact += h.sum(0)
        cnt += C[:, i:i + 512] @ h
    p = cnt / (n + 1)
    return (exact / M).reshape(D.shape[1:]), np.array([fdr_mask(x, q) for x in p]).reshape(draws, *D.shape[1:]), p.min(1)


def cluster_mask(D, rng, alpha=0.01, n=2000):
    """Not the paper's test; shown beside it because FDR needs many bins at the smallest p when participants are
    few. Cluster-based permutation test (Maris and Oostenveld 2007): neighbouring bins with an uncorrected
    two-sided p < 0.05 and the same sign, mass = summed |t|, against the largest mass under sign flips."""
    N = len(D)
    X = D.reshape(N, -1).astype("f8")
    q = (X * X).mean(0)
    t = lambda w: (lambda m: m / np.sqrt(np.maximum(q - m * m, 1e-12) / (N - 1)))(w @ X).reshape(D.shape[1:])
    thr = ss.t.ppf(0.975, N - 1)

    def masses(T):
        out = []
        for sgn in (1, -1):
            L, k = label(sgn * T > thr)
            out.append((L, np.bincount(L.ravel(), np.abs(T).ravel(), k + 1)[1:]))
        return out
    obs = masses(t(np.full(N, 1 / N)))
    null = np.array([max([m.max() for _, m in masses(t(rng.choice([-1.0, 1.0], N) / N)) if len(m)], default=0.0)
                     for _ in range(n)])
    M = np.zeros(D.shape[1:], bool)
    for L, m in obs:
        p = np.array([(1 + (null >= x).sum()) / (n + 1) for x in m])
        M |= np.isin(L, 1 + np.flatnonzero(p < alpha))
    return M


# ---------------------------------------------------------------- velocity binning and RSA (M6)

def velocity_bins(a):
    """Mean baseline-corrected Hilbert amplitude of one participant in one cluster: (2 conditions, 9 bands,
    10 velocity bins), averaged over the cluster's components. EEG taken 100 ms after the motion sample."""
    r, comps, T, mot = a
    res, nep = np.zeros((len(comps), 2, 9, 10)), []
    for ci, c in enumerate(CONDS):
        d = T[T.c == c]
        du = d.off - d.on
        d = d[np.isfinite(d.on) & np.isfinite(d.off) & (d.on < d.t1) & (du > 0.5) & (du < 15)
              & ~d.mark & (d.r200 <= 5)]
        g, _, v = mot[c]
        seg = r["act"][comps, r["ofs"][ci]:r["ofs"][ci] + r["lens"][ci]].astype("f8")
        ep = []
        for o, a0, a1 in zip(d.t0, d.on, d.off):
            i = np.arange(int(np.ceil(a0 * FS)), int(a1 * FS))
            vel = np.interp(i / FS, g, v)
            b = np.minimum((ss.rankdata(vel, "ordinal") - 1) * 10 // len(i), 9).astype(int)
            ep.append((i, b, np.bincount(b, minlength=10), np.arange(int((o - 0.2) * FS), int(o * FS))))
        sh = int(0.1 * FS)
        for k, x in enumerate(seg):
            for bi, (lo, hi) in enumerate(BANDS):
                env = np.abs(sg.hilbert(sg.sosfiltfilt(sg.butter(4, [lo, hi], "band", fs=FS, output="sos"), x)))
                last = len(env) - 1
                E = [env[np.minimum(i + sh, last)] for i, *_ in ep]
                top = np.array([e.mean() for e in E])
                keep = np.argsort(top)[:len(top) - int(round(0.2 * len(top)))]
                res[k, ci, bi] = np.mean([np.bincount(ep[j][1], E[j], 10) / ep[j][2]
                                          - env[np.minimum(ep[j][3] + sh, last)].mean() for j in keep], 0)
        nep.append(len(keep))
    return r["s"], res.mean(0), nep


def rank_rdm(x):
    """RDM of 180 single values (Mahalanobis distance of one value is the scaled absolute difference), ranked
    with ties kept equal and scaled to 0 to 1, as the RSA toolbox's rankTransform_equalsStayEqual."""
    i, j = np.triu_indices(len(x), 1)
    r = ss.rankdata(np.abs(x[i] - x[j]))
    return (r - r.min()) / (r.max() - r.min())


def noise_rdm(x, rng, n=1000):
    """Mean ranked RDM of n shuffles of the values. Shuffling the values only reorders the rows and columns of the
    ranked RDM, so the ranking is done once."""
    m = len(x)
    i, j = np.triu_indices(m, 1)
    R = np.zeros((m, m))
    R[i, j] = rank_rdm(x)
    R += R.T
    out = np.zeros(len(i))
    for _ in range(n):
        p = rng.permutation(m)
        out += R[p[i], p[j]]
    return out / n


# ---------------------------------------------------------------- summaries used by the claims

FREQS = np.geomspace(3, 100, NF)
EDGES = {"theta": (4, 7), "alpha": (8, 12), "alpha_b": (7, 12.5), "alphabeta": (8, 30), "beta": (13, 30),
         "13-60": (13, 60), "gamma": (30, 60), "3-10": (3, 10), "3-9": (3, 9), "hibeta": (22, 30.5),
         "hibeta_b": (20, 30), "10-60": (10, 60)}


def ersp_maps(P, claim, k=0, boot=False, bp_avg=False, q=0.01, n=2000, clust=False):
    """Group ERSPs in dB with masks of bins significant over participants (paired test, 2000 draws, FDR 0.01 over
    3 to 100 Hz and sphere onset to movement offset). P: participants x (physR, joyR) x frequency x time, power
    relative to baseline, baseline columns left out (bp_avg: participants x condition x (power, baseline) x ...)."""
    rng = np.random.default_rng(seed(claim, k))
    out = {}
    if bp_avg:
        Y = 10 * np.log10(P[:, :, 0] / P[:, :, 1])
        g = 10 * np.log10(P[:, :, 0].mean(0) / P[:, :, 1].mean(0))
    else:
        Y, g = 10 * np.log10(P), 10 * np.log10(P.mean(0))
    for name, D, m in (("physR", Y[:, 0], g[0]), ("joyR", Y[:, 1], g[1]), ("diff", Y[:, 1] - Y[:, 0], g[1] - g[0])):
        p = perm_p(D, rng, n, boot)                                    # diff is joyR minus physR, as in Figure 3
        r = np.sort(p.ravel())
        out[name] = (m, fdr_mask(p, q))
        out["p_" + name], out["minq_" + name] = p, float((r * len(r) / np.arange(1, len(r) + 1)).min())
        if clust:                                                      # own generator: the tests above stay as they are
            out["clust_" + name] = (m, cluster_mask(D, np.random.default_rng(seed(claim, k + 1))))
    return out


def remask(E, q):
    """The same maps with another FDR level."""
    return {k: (v[0], fdr_mask(E["p_" + k], q)) for k, v in E.items() if k in ("physR", "joyR", "diff")}


def band(E, cond, b, win):
    """Mean dB and percent of bins significantly below and above zero in a band and a time window."""
    m, sig = E[cond]
    lo, hi = EDGES[b]
    f = (FREQS >= lo) & (FREQS <= hi)
    x, s = m[f][:, win], sig[f][:, win]
    return float(x.mean()), float((s & (x < 0)).mean() * 100), float((s & (x > 0)).mean() * 100)


def desync(b):
    return b[0] < 0 and b[1] > 0


def sync(b):
    return b[0] > 0 and b[2] > 0


def rsa(W, claim, k=0, nperm=10000, nshuf=1000):
    """M6. W: participants x condition x band x velocity bin. Returns the group amplitudes, the group RDM, the
    masks of test I (against 0, FDR 0.0001, Benjamini-Yekutieli and Benjamini-Hochberg) and test II (above the
    noise estimate; paired sign flips and unpaired relabelling), and the percentages per quadrant."""
    rng = np.random.default_rng(seed(claim, k))
    X = W.reshape(len(W), -1)
    O = np.array([rank_rdm(x) for x in X])
    Z = np.array([noise_rdm(x, rng, nshuf) for x in X])
    n, D = len(X), O - Z
    obs, cp, cu = D.mean(0), np.ones(D.shape[1]), np.ones(D.shape[1])
    A = np.concatenate([O, Z])
    for _ in range(0, nperm, 500):
        cp += ((rng.choice([-1.0, 1.0], (500, n)) / n) @ D >= obs - 1e-12).sum(0)
        lab = np.argsort(rng.random((500, 2 * n)), 1) < n
        cu += (np.where(lab, 1.0, -1.0) / n @ A >= obs - 1e-12).sum(0)
    p1 = ss.ttest_1samp(O, 0, alternative="greater").pvalue
    m = len(p1)
    i, j = np.triu_indices(180, 1)
    quad = {"physR": (i < 90) & (j < 90), "joyR": (i >= 90) & (j >= 90), "between": (i < 90) & (j >= 90)}
    masks = dict(paired=cp / (nperm + 1) < 0.05, unpaired=cu / (nperm + 1) < 0.05,
                 test1_by=fdr_mask(p1, 1e-4 / np.sum(1 / np.arange(1, m + 1))), test1_bh=fdr_mask(p1, 1e-4))
    pct = {a: {c: float(b[q].mean() * 100) for c, q in quad.items()} for a, b in masks.items()}
    sq = lambda v: (lambda M: M + M.T)(np.bincount(i * 180 + j, v, 180 * 180).reshape(180, 180))
    return dict(amp=W.mean(0), rdm=sq(O.mean(0)), masks={a: sq(b.astype(float)) > 0 for a, b in masks.items()},
                pct=pct, noise=float(Z.mean()))


def grading(Q, cond, reading="paired"):
    """M6 velocity grading per band in one condition: Spearman rho between velocity bin and its mean distance to
    all other fields of that condition, and the share of significant fields between the bins of the band."""
    o = 90 * CONDS.index(cond)
    R, M, out = Q["rdm"][o:o + 90, o:o + 90], Q["masks"][reading][o:o + 90, o:o + 90], []
    for b in range(9):
        s = slice(10 * b, 10 * b + 10)
        rho = ss.spearmanr(np.arange(10), R[s].sum(1) / 89).statistic
        sh = M[s].sum() / (10 * 89) * 100
        out.append((rho, sh, bool(rho > 0 and sh > 0)))
    return pd.DataFrame(out, columns=["rho", "sig_pct", "graded"], index=[f"{a:g}-{b:g}" for a, b in BANDS])


def amp_rho(Q):
    """Spearman rho between velocity bin and group mean amplitude: bands x (physR, joyR)."""
    return np.array([[ss.spearmanr(np.arange(10), Q["amp"][c, b]).statistic for c in range(2)] for b in range(9)])


# ---------------------------------------------------------------- the EEG analysis step by step

STORE = {}                                       # components of all participants, shared with forked workers
MAX_DIST = 17.2                                  # claims file: square root of the RSC spread of 296
VARIANTS = [dict(name="main"), dict(name="pre200", pre="r200"), dict(name="shift", shift=0.1),
            dict(name="base_ersp", base="ersp"), dict(name="avg_bp", avg="bp"),       # the open points of M5
            dict(name="rank_time", rank="time")]   # ranking over 1 s bins of the mean over components


def eeg_trials(B, reading="cond"):
    """Trials with the movement markers of one reading of M1 as plain columns, and the warp targets: the mean
    latencies of movement onset and offset over epochs, then participants (M5)."""
    d = B.rename(columns={f"{k}:{reading}": k for k in ("on", "off", "first_off", "rmov", "mark")})
    ok = (d.r500 <= 5) & (d.rmov <= 5) & ~d.first_off & np.isfinite(d.off)
    m = lambda x: float((x - d.t0)[ok].groupby(d.s).mean().mean())
    return d, m(d.on), m(d.off)


def _eeg_job(a):
    fd = os.open(os.devnull, os.O_WRONLY)        # onnxruntime prints a hardware notice from C++; errors still
    os.dup2(fd, 2)                               # reach the notebook as exceptions through the pool
    r = eeg_subject(a)
    del r["E"]
    return r


def all_subjects(d, H, mon, moff, pool):
    """eeg_subject for everyone. Long and short recordings alternate, to keep the memory of four workers low."""
    todo = sorted(SUBJECTS, key=lambda s: -sum(eeg_len(s, c) for c in CONDS))
    h = len(todo) // 2
    todo = [x for p in zip(todo[:h], todo[::-1][:h]) for x in p] + todo[h:len(todo) - h]
    for r in pool.imap_unordered(_eeg_job, [(s, d[d.s == s], H, mon, moff, (0.7, 0.4)) for s in todo]):
        r["tal"] = mni2tal(r["pos"])
        STORE[r["s"]] = r
    return [STORE[s] for s in SUBJECTS]


def nearest(tab, name):
    return tab.assign(d=np.linalg.norm(tab[["x", "y", "z"]] - np.array(LEGEND[name]), axis=1)).sort_values("d")


def count_clean(tab, L, lab, sub):
    """tab with a column n_clean, the participants a cluster keeps after ICLabel cleaning."""
    return tab.assign(n_clean=[len(np.unique(sub[members(L, k, lab, "rsc")])) for k in tab.k])


def pick_all(tab, ranked, strict=False):
    """The clusters used downstream, {name: row}. RSC: the cluster the ranking scored. The other four get a
    cluster each, closest pair first, since the paper's are five different clusters. Participants are
    counted as the analyses use them, after ICLabel cleaning for parietal and occipital cortex; the paper's
    clusters all keep 14 or more then (Methods, Cluster cleaning with IClabel). A cluster with at least 14 within
    17.2 units of the legend's centroid comes first. Assumption: where there is none, the nearest cluster with at
    least 10 is analysed in its place. strict=True is the plain rule of M4, by which the fig1e claims are judged:
    nearest cluster with 14 participants before cleaning, shared clusters allowed."""
    out = {"rsc": nearest(tab, "rsc").query("k == @ranked").iloc[0]}
    names = [n for n in LEGEND if n != "rsc"]
    if strict:
        return out | {n: nearest(tab, n).query("n_sub >= 14").iloc[0] for n in names}
    t = tab[tab.k != ranked].reset_index(drop=True)
    D = np.array([np.linalg.norm(t[["x", "y", "z"]] - np.array(LEGEND[n]), axis=1) for n in names])
    N = np.array([t.n_clean if n in ("parietal", "occipital") else t.n_sub for n in names])
    cost = D + 1e3 * ~((N >= 14) & (D <= MAX_DIST)) + 1e6 * (N < 10)
    for _ in names:
        a, b = np.unravel_index(cost.argmin(), cost.shape)
        out[names[a]] = nearest(t.iloc[[b]], names[a]).iloc[0]
        cost[a], cost[:, b] = np.inf, np.inf
    return {n: out[n] for n in LEGEND}


def members(L, k, lab, name, rule="sum"):
    """Components of a cluster after ICLabel cleaning. The Methods keep the classes "brain" and "other" with a
    threshold of 0.7. rule "sum", the main one, is the authors' toolbox (BP, bemobil_clean_with_iclabel.m): kept
    when the summed score of the two classes is above 0.7. Variants: "either", one of the two is above 0.7;
    "artefact", dropped only when one artefact class is above 0.7. The eye and neck clusters are artefacts
    themselves and are not cleaned (assumption: the Methods count them after the cleaning, with 14 and 16
    participants, which this rule would empty)."""
    i = L == k
    if name not in ("rsc", "parietal", "occipital"):
        return i
    return i & {"sum": lab[:, 0] + lab[:, 6] > 0.7, "either": lab[:, [0, 6]].max(1) > 0.7,
                "artefact": ~(lab[:, 1:6].max(1) > 0.7)}[rule]


def _group_job(a):
    s, comps, variants, d, mot, mon, moff, tout = a
    r = STORE[s]
    e = cluster_ersp((r, list(comps), d, mon, moff, tout, variants))
    w = velocity_bins((r, list(comps), d, mot))
    return (s, comps), (e[1], e[2], w[1], w[2])


def _ersp_job(a):
    key, P, claim, k, kw = a
    return key, ersp_maps(P, claim, k, **kw)


def _flip_job(a):
    key, D, claim, k = a
    return key, flip_tests(D, np.random.default_rng(seed(claim, k)))


def _rsa_job(a):
    key, W, claim, k = a
    return key, rsa(W, claim, k)


def _null_job(a):
    """RSA of a cluster with the velocity bins shuffled within each participant, condition and band: what the
    grading rule of M6 finds when amplitude does not depend on velocity. Fewer draws than the claims use."""
    key, W, claim, k = a
    rng = np.random.default_rng(seed(claim, k))
    return key, rsa(rng.permuted(W, axis=-1), claim, k + 1, nperm=1000, nshuf=100)


# ---------------------------------------------------------------- criteria of the claims file, as code

def judge_ersp(claim, E, pre, out, tout, alpha="alpha"):
    """Outcome of a fig3 claim from E = {cluster: ersp_maps}. pre and out: masks of the times between sphere onset
    and movement onset, and of the outward rotation."""
    R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
    pick3 = lambda full, part: R if full else P if part else N
    B = lambda n, c, b, w=out: band(E[n], c, b, w)
    D, S = (lambda *a: desync(B(*a))), (lambda *a: sync(B(*a)))
    if claim == "fig3-neck-ersp":
        x = [B("neck", "joyR", b)[0] for b in ("theta", alpha, "13-60")]
        j = all(D("neck", "joyR", b) for b in ("theta", alpha, "13-60")) and max(x[:2]) < x[2]
        p = S("neck", "physR", "3-10")
        return pick3(j and p, j or p)
    if claim == "fig3-eye-ersp":
        j = all(D("eye", "joyR", b) for b in ("theta", alpha, "13-60"))
        p = S("eye", "physR", alpha) and S("eye", "physR", "hibeta")
        return pick3(j and p, j or p)
    if claim == "fig3-rsc-difference":               # maps are joyR minus physR: physR larger is negative
        t, a, g = (B("rsc", "diff", b) for b in ("theta", "alphabeta", "gamma"))
        return pick3(desync(t) and desync(a) and g[1] + g[2] > 0 and max(t[0], a[0]) < g[0], desync(t) or desync(a))
    if claim == "fig3-parietal-occipital-difference":
        x = [D(n, "diff", "alphabeta") for n in ("parietal", "occipital")]
        return pick3(all(x), any(x))
    if claim == "fig3-rsc-physr-synchronization":
        x = [S("rsc", "physR", b) for b in ("theta", "alphabeta")]
        return pick3(all(x), any(x))
    if claim == "fig3-parietal-joyr":
        de = D("parietal", "joyR", "3-9") and D("parietal", "joyR", "beta")

        def first(b):
            m, s = E["parietal"]["joyR"]
            f = (FREQS >= EDGES[b][0]) & (FREQS <= EDGES[b][1])
            i = np.flatnonzero((s[f] & (m[f] < 0)).any(0))
            return tout[i[0]] if len(i) else np.inf
        return pick3(S("parietal", "joyR", "theta", pre) and de and first("3-9") < first("beta"), de)
    if claim == "fig3-parietal-physr":
        b = S("parietal", "physR", alpha) and S("parietal", "physR", "beta")
        a = S("parietal", "physR", "theta", pre) and S("parietal", "physR", alpha, pre)
        return pick3(a and b, b)
    if claim == "fig3-occipital-joyr":
        de = all(D("occipital", "joyR", b) for b in ("theta", alpha, "13-60"))
        return pick3(S("occipital", "joyR", "theta", pre) and de, de)
    if claim == "fig3-occipital-physr":
        t = tout[out]
        mid = (tout >= t[0] + (t[-1] - t[0]) / 4) & (tout <= t[-1] - (t[-1] - t[0]) / 4)
        th, al, ga = B("occipital", "physR", "theta", mid), B("occipital", "physR", alpha), B("occipital", "physR", "gamma")
        a, g = th[1] > 0, ga[2] > ga[1]
        return pick3(a and g and al[2] > 0 and al[1] == 0, a or g)
    if claim == "fig3-alpha-desync-joyr":
        x = {n: B(n, "joyR", alpha) for n in ("rsc", "parietal", "occipital")}
        post = desync(x["parietal"]) and desync(x["occipital"])
        return pick3(post and desync(x["rsc"]) and x["rsc"][0] > max(x["parietal"][0], x["occipital"][0]), post)
    if claim == "fig3-no-alpha-desync-physr":
        return R if all(B(n, "physR", alpha)[1] == 0 for n in ("rsc", "parietal", "occipital")) else N
    raise KeyError(claim)


RSA_PAPER = {"neck": (39, 0, 30), "eye": (20, 35, 40), "rsc": (7, 14, 15), "parietal": (5, 16, 33),
             "occipital": (0, 22, 44)}           # percent of fields, test II: physR, joyR, between (claims file)


def judge_rsa(claim, Q, reading="paired"):
    """Outcome of a fig2 or supp-rsa claim from Q = {cluster: rsa}."""
    R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
    pick3 = lambda full, part: R if full else P if part else N
    g = lambda n, c: grading(Q[n], c, reading)
    if claim.startswith("supp-rsa-"):
        n = claim[9:]
        w = np.array(RSA_PAPER[n], float)
        x = [np.array([Q[n]["pct"][r][c] for c in ("physR", "joyR", "between")]) for r in ("paired", "unpaired")]
        tol = np.where(w == 0, 0.5, 0.1 * w)
        return pick3(any((abs(v - w) <= tol).all() for v in x), any((np.argsort(v) == np.argsort(w)).all() for v in x))
    if claim == "fig2-neck-amplitude-velocity":
        a = amp_rho(Q["neck"])[:, 0] > 0
        amp = a.sum() >= 5 and a[0] and a[3:8].sum() >= 3
        return pick3(amp and g("neck", "body").graded[3:8].sum() >= 3 and not g("neck", "joy").graded.any(), amp)
    if claim == "fig2-eye-amplitude-velocity":
        a = amp_rho(Q["eye"])[0]
        m = ss.spearmanr(np.arange(10), Q["eye"]["amp"][:, 0].mean(0)).statistic
        d = g("eye", "body").graded.iloc[0] and g("eye", "joy").graded.iloc[0]
        f = (a < 0).all() or m < 0
        return pick3(f and d, f or d)
    if claim == "fig2-brain-amplitude-falls":
        k = sum(int((amp_rho(Q[n])[:, c] < 0).sum() > 4) for n in ("rsc", "parietal", "occipital") for c in (0, 1))
        return pick3(k == 6, k >= 3)
    if claim == "fig2-joyr-broad-distance":
        x = {n: g(n, "joy").graded.values for n in ("rsc", "parietal", "occipital")}
        al = all(v[1:3].any() for v in x.values())
        return pick3(al and all(v[0] for v in x.values()) and x["rsc"][3:6].any() and x["occipital"][3:6].any(), al)
    if claim == "fig2-physr-narrow-distance":
        h = []
        for n, ok in (("rsc", (1,)), ("parietal", (2, 3))):
            t = g(n, "body")
            i = int(t.sig_pct.values.argmax())
            h.append(i in ok and bool(t.graded.iloc[i]))
        return pick3(all(h), any(h))
    if claim == "fig2-occipital-physr-none":
        return R if Q["occipital"]["pct"][reading]["physR"] < 0.5 else N
    raise KeyError(claim)
