"""Loading and analysis of OPENNEURO:ds005777 (Peng et al. 2018), snapshot 1.0.1.

Raw fNIRS intensity (SNIRF) of 14 men, two visits (morphine, placebo), four scans per visit.
Files are read into memory from the snapshot's pinned URLs; nothing is written to disk.

Where each step comes from ("Methods" is Peng et al. 2018, Materials and Methods):

- Optical density, artifact detection, exclusion of stimuli "within the interval of 20 s before an
  artifact to 5 s after the artifact", third-order Butterworth low-pass at 0.5 Hz, modified
  Beer-Lambert law, HbT = HbO + HbR: Methods, Data Pre-processing.
- HRF: ordinary least squares on Gaussians (SD 1 s, spacing 1 s), the best correlated short
  separation channel and a third-order polynomial drift: same section.
- Details of those steps that the paper leaves to its toolbox follow the toolbox. HOMER2 itself is
  not on a public repository that could be pinned, so its successor by the same laboratory was read:
  BUNPC/Homer3 at commit a2bdfcf65e932478110cd9abdd4f0d1b773c5217, FuncRegistry/UserFunctions
  (hmrR_MotionArtifact, hmrR_StimRejection, hmrR_OD2Conc, hmrR_GLM, hmrR_MotionCorrectPCArecurse,
  GetExtinctions). It gives tMotion 0.5 s, tMask 1 s, STDEVthresh 50, AMPthresh 5; the HRF window
  -2 to 20 s; baseline subtraction over the 2 s before onset; samples inside artifacts left out of the
  fit; the short channel chosen on the same chromophore. Partial path length factors are 6 and 6, the
  HOMER2 default (claims file, "Standard choices"; Homer3 now uses 1).
- GLM: high-pass 0.01 Hz (4th-order Butterworth), low-pass with the shape of the canonical HRF,
  regressors for noxious and innocuous stimuli and a constant: Methods, General Linear Model Analysis.
  The precoloring variance and effective degrees of freedom are those of SPM (Worsley and Friston 1995)
  and NIRS-SPM (Ye et al. 2009), which the Methods cite; claims file O8.

Assumptions (not in the paper):
- CHANNELS, the match of the paper's C1 to C24 to source-detector pairs. The files have no channel
  numbers. Figure 2 shows C1-4, C9-12 and C17-20 as one row of the layout and the others as the second
  row; numbering by detector and then source gives exactly that, with y pointing to the nose.
  `flip_rows` gives the other orientation as a variant.
- The adopted exclusion reading "T95": STDEVthresh 95 over all 66 measurements. On a grid of 40 to 150 in
  steps of 5 it gives the smallest cell by cell difference from the paper's Table 1. The S1 claims use
  "head50", the reading closest to Supplementary Table 1 on the same grid. No response enters either rule.
- The stimuli the files mark -1 are dropped under "T95", "T1", "T80" and "c". "head50", "head60" and "head70"
  ignore the marks, which fits Supplementary Table 1 better by one stimulus (31 against 32 at 50). This keeps
  one marked stimulus in the S1 analysis. "head50m", "head60m" and "head70m" use the marks, as variants.
- ONSET_FIX. One stimulus stored at 36 s is taken to have been given at 360 s. The Methods (Experimental
  Design) give each stimulus 5 s and then 25 s of rest, which 36 s breaks, and all other recordings have
  stimuli at 30, 60, ..., 360 s. The stored time and leaving the stimulus out are variants.
- The high-pass of the GLM runs forwards and backwards with the filter routine's default padding, as the
  paper does not describe its edges. `glm` offers a long padding and trimmed edges as variants.
- PAPER_TO_DATA, the match of the paper's subject numbers to the dataset's, from Table 1.
"""
import io
import os
import re
from concurrent.futures import ProcessPoolExecutor

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import h5py
import numpy as np
import pandas as pd
import requests
from scipy import stats
from scipy.interpolate import CloughTocher2DInterpolator
from scipy.ndimage import maximum_filter
from scipy.signal import butter, filtfilt, sosfiltfilt
from scipy.spatial import Delaunay

DATASET_ID = "ds005777"
VERSION = "1.0.1"  # DOI 10.18112/openneuro.ds005777.v1.0.1
GRAPHQL = "https://openneuro.org/crn/graphql"

SCANS = ["pre", "30 min", "60 min", "90 min"]
VISITS = ["morphine", "placebo"]
CONDS = ["noxious", "innocuous"]
HB = ["HbO", "HbR", "HbT"]
FS = 25.0
STEP = 5          # after the 0.5 Hz low-pass the series are kept at 5 Hz (no loss below 0.5 Hz)
DT = STEP / FS
T_HRF = np.arange(-10, 101) * DT  # -2 to 20 s, as in the paper's figures

# C1..C24 as (source, detector): numbered by detector, then source (see the docstring).
CHANNELS = [(1, 1), (2, 1), (2, 2), (3, 2), (1, 3), (2, 3), (2, 4), (3, 4),
            (4, 5), (5, 5), (5, 6), (6, 6), (4, 7), (5, 7), (5, 8), (6, 8),
            (7, 9), (8, 9), (8, 10), (9, 10), (7, 11), (8, 11), (8, 12), (9, 12)]
PFC, BA10, S1 = np.arange(0, 8), np.arange(8, 16), np.arange(16, 24)
BA10_SEL = np.array([9, 13, 14, 15])   # C10, C14, C15, C16 (Results, paragraph 1 of the HRF section)
S1_SEL = np.array([17, 18])            # C18, C19 (Results, S1 section, paragraph 2)
REGION = np.repeat([0, 1, 2], 8)
ROW_FLIP = np.r_[4:8, 0:4, 12:16, 8:12, 20:24, 16:20]

# Paper subject number: dataset subject. Assumption, supported in the notebook's Table 1 section.
PAPER_TO_DATA = {1: 5, 2: 9, 3: 10, 4: 12, 5: 13, 6: 14, 7: 15, 8: 16, 9: 18, 10: 19, 11: 20}
S1_PAPER = [2, 3, 4, 6, 11]
PCA_SCANS = (5, "placebo")  # "the placebo visit of subject 1" had targeted PCA (Results, paragraph 1)

# Readings of the artifact rule (claims file O1): (STDEVthresh, scope, use the -1 marks)
READINGS = {
    "T95": (95.0, "head", True),      # adopted: closest to Table 1, cell by cell
    "T1": (100.0, "head", True),      # variant: adopted before the first verification round
    "a": (50.0, "region", False),     # HOMER default, any channel of the region
    "b": (50.0, "channel", False),    # HOMER default, channel by channel
    "c": (None, "none", True),        # only the exclusion marks found in the files
    "T80": (80.0, "head", True),      # variant: the threshold whose totals are closest to Table 1
    "head70": (70.0, "head", False),
    "head60": (60.0, "head", False),
    "head50": (50.0, "head", False),  # HOMER default, any of the 66 measurements; adopted for S1
    "head70m": (70.0, "head", True),  # variants: the same three with the stimuli marked -1 dropped
    "head60m": (60.0, "head", True),
    "head50m": (50.0, "head", True),
}
SWEEP = range(40, 155, 5)
EDGES = {"T95": ("pad", "trim"), "head50": ("pad", "trim")}  # readings whose GLM is also run with other edges

# (subject, visit, scan): (stored onset, onset used), in s. See the docstring.
ONSET_FIX = {(10, "morphine", "30 min"): (36.0, 360.0)}


# ---------------------------------------------------------------- files

def list_files(version=VERSION):
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET_ID, version))
    r = requests.post(GRAPHQL, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def fetch(f):
    for attempt in range(5):
        try:
            b = requests.get(f["urls"][0], timeout=120).content
            if len(b) == f["size"]:
                return b
        except requests.RequestException:
            pass
    raise IOError("could not read " + f["filename"])


def read_table(files, name):
    return pd.read_csv(io.BytesIO(fetch(files[name])), sep="\t")


def scan_table(files):
    """One row per recording, with its visit (participants.tsv; V1 is read as ses-1) and scan."""
    part = read_table(files, "participants.tsv").set_index("participant_id")
    rows = []
    for name, f in files.items():
        m = re.match(r"(sub-(\d+))/ses-(\d)/nirs/.*run-(\d+)_nirs\.snirf$", name)
        if m:
            visit = "morphine" if part.loc[m[1], "MORPHINE"] == "V" + m[3] else "placebo"
            run = int(m[4])
            rows.append(dict(sub=int(m[2]), ses=int(m[3]), run=run, visit=visit,
                             scan=SCANS[run - 1] if run else "run-00", file=name))
    return pd.DataFrame(rows).sort_values(["sub", "ses", "run"]).reset_index(drop=True)


def read_snirf(b):
    h = h5py.File(io.BytesIO(b), "r")["nirs"]
    d = h["data1"]
    n = d["dataTimeSeries"].shape[1]
    ml = [tuple(int(d[f"measurementList{i + 1}/{k}Index"][0]) for k in ("source", "detector", "wavelength"))
          for i in range(n)]
    stim = {}
    for k in sorted(h):
        if re.match(r"stim\d+$", k):
            name = h[k]["name"][0].decode().strip("\0").strip()
            if name.endswith("7"):
                stim["noxious"] = h[k]["data"][()]
            elif name.endswith("VAS 3"):
                stim["innocuous"] = h[k]["data"][()]
    pos = h["probe/sourcePos2D"][()], h["probe/detectorPos2D"][()]
    return dict(d=d["dataTimeSeries"][()], t=d["time"][()], ml=ml, stim=stim, pos=pos,
                wl=h["probe/wavelengths"][()].tolist(),
                date=h["metaDataTags/MeasurementDate"][0].decode().strip("\0"))


# ---------------------------------------------------------------- pre-processing (HOMER)

def motion_profile(od, t_motion=0.5):
    """Largest change of each measurement over up to t_motion s, and the SD of its sample differences."""
    n = len(od)
    m = np.zeros((n - 1, od.shape[1]))
    for i in range(1, round(t_motion * FS) + 1):
        a = np.abs(od[i:] - od[:-i])
        np.maximum(m[:len(a)], a, out=m[:len(a)])
    return m, np.diff(od, axis=0).std(0, ddof=1)


def artifact_samples(profile, std_thresh, amp_thresh=5.0, t_mask=1.0):
    """Boolean (time, measurement): samples hmrR_MotionArtifact marks, per measurement."""
    m, sd = profile
    bad = m > np.minimum(sd * std_thresh, amp_thresh)
    n, k = len(m) + 1, round(t_mask * FS)
    c = np.cumsum(np.vstack([np.zeros((1, m.shape[1])), bad]), axis=0)
    hi, lo = np.minimum(np.arange(n - 1) + k + 1, n - 1), np.maximum(np.arange(n - 1) - k, 0)
    out = np.zeros((n, m.shape[1]), bool)
    out[1:] = (c[hi] - c[lo]) > 0
    return out


def targeted_pca(od, std_thresh=20.0, n_sv=0.97, max_iter=5):
    """hmrR_MotionCorrectPCArecurse with its defaults (nSV 0.97 and 5 iterations are Yucel et al. 2014)."""
    d = od.copy()
    for _ in range(max_iter):
        bad = artifact_samples(motion_profile(d), std_thresh).any(1)
        if not bad.any():
            break
        y = d[bad]
        _, s, vt = np.linalg.svd(y.T @ y)
        k = int(np.argmax(np.cumsum(s / s.sum()) >= n_sv))
        v = vt[:k].T
        yc = np.zeros_like(d)
        yc[bad] = y - y @ v @ v.T
        edges = np.r_[0, np.flatnonzero(np.diff(bad)) + 1, len(d)]
        new = d.copy()
        for a, b in zip(edges[:-1], edges[1:]):  # splice the segments end to end
            seg = yc[a:b] if bad[a] else d[a:b]
            new[a:b] = seg - seg[0] + (new[a - 1] if a else seg[0])
        d = new
    return d


def concentrations(od, ml, pos, wl):
    """Low-pass filtered OD to HbO, HbR (micromolar) for the 24 long and 9 short channels, at 5 Hz."""
    b, a = butter(3, 0.5 / (FS / 2))
    lp = filtfilt(b, a, od, axis=0)[::STEP]
    ext = {690.0: (276.0, 2051.96), 830.0: (974.0, 693.04)}  # GetExtinctions, per cm per M
    e = np.array([ext[w] for w in wl]) * 2.303 / 10
    einv = np.linalg.inv(e)
    short = sorted((s, d) for s, d, w in ml if w == 1 and d > 12)
    pairs = CHANNELS + short
    out = np.zeros((len(lp), 2, len(pairs)))
    for i, (s, d) in enumerate(pairs):
        rho = np.linalg.norm(pos[0][s - 1] - pos[1][d - 1])
        y = lp[:, [ml.index((s, d, 1)), ml.index((s, d, 2))]] / (rho * 6.0)
        out[:, :, i] = (y @ einv.T) * 1e6
    return out


N_BASIS = 21  # floor((20 + 2) / 1) - 1, hmrR_GLM
BASIS = np.exp(-(T_HRF[:, None] - (-2 + np.arange(1, N_BASIS + 1))) ** 2 / 2)


def basis_design(onsets, n):
    """Gaussian regressors for each condition; onsets in s."""
    out = np.zeros((n, 2 * N_BASIS))
    for c, on in enumerate(onsets):
        for o in on:
            i0 = round((o + T_HRF[0]) / DT)
            k = np.arange(len(T_HRF)) + i0
            ok = (k >= 0) & (k < n)
            if ok.all():
                out[k, c * N_BASIS:(c + 1) * N_BASIS] += BASIS
    return out


def hrf_from_normal(G, g):
    """HRF (time, condition) from the normal equations; a condition with no stimulus gives NaN."""
    h = np.full((len(T_HRF), 2), np.nan)
    have = [np.trace(G[c * N_BASIS:(c + 1) * N_BASIS, c * N_BASIS:(c + 1) * N_BASIS]) > 1e-9 for c in (0, 1)]
    idx = np.concatenate([np.arange(N_BASIS) + c * N_BASIS for c in (0, 1) if have[c]] or [np.zeros(0, int)])
    if len(idx) == 0:
        return h, np.zeros(2 * N_BASIS)
    beta = np.zeros(2 * N_BASIS)
    beta[idx] = np.linalg.lstsq(G[np.ix_(idx, idx)], g[idx], rcond=1e-10)[0]
    for c in (0, 1):
        if have[c]:
            y = BASIS @ beta[c * N_BASIS:(c + 1) * N_BASIS]
            h[:, c] = y - y[T_HRF < -1e-9].mean()
    return h, beta


# ---------------------------------------------------------------- GLM (SPM8 / NIRS-SPM)

def canonical_hrf(dt=DT):
    u = np.arange(0, 32 + dt / 2, dt)
    h = stats.gamma.pdf(u, 6) - stats.gamma.pdf(u, 16) / 6
    return h / h.sum()


_LP = {}


def lowpass_matrix(n):
    """spm_filter's 'hrf' low-pass: convolution with a zero-phase kernel of the HRF's amplitude spectrum."""
    if n not in _LP:
        h = canonical_hrf()
        h = np.fft.fftshift(np.real(np.fft.ifft(np.abs(np.fft.fft(np.r_[h, np.zeros_like(h)])))))
        mid = len(h) // 2
        lag = np.arange(n)[:, None] - np.arange(n)[None]
        K = np.where(np.abs(lag) < mid, h[np.clip(mid + lag, 0, len(h) - 1)], 0.0)
        K /= K.sum(1, keepdims=True)
        while len(_LP) > 2:
            _LP.pop(next(iter(_LP)))
        V = K @ K.T
        _LP[n] = K, V, np.trace(V), np.sum(V * V)
    return _LP[n]


SOS_HP = butter(4, 0.01 / (FS / STEP / 2), "high", output="sos")


EDGE_S = 30  # the first and last 30 s of a scan hold no stimulus onset but the one at 30 s


def glm(y, onsets, edge="default"):
    """y (time, series). Betas for the two conditions, residuals, variance factors, traces and dof.

    edge: "default" padding of the high-pass (3 s), "pad" (100 s, one period of the cutoff), or "trim"
    (default padding, then the first and last 30 s are left out of the fit).
    """
    n = len(y)
    K, V, tr_v, tr_vv = lowpass_matrix(n)
    box = np.zeros((n, 2))
    for c, on in enumerate(onsets):
        for o in on:
            box[round(o / DT):round((o + 5) / DT), c] = 1
    h = canonical_hrf()
    X = np.column_stack([np.convolve(box[:, c], h)[:n] for c in (0, 1)])
    use = [c for c in (0, 1) if box[:, c].any()]
    pad = dict(padlen=min(round(100 / DT), n - 1)) if edge == "pad" else {}
    X = np.column_stack([K @ sosfiltfilt(SOS_HP, X[:, use], axis=0, **pad), np.ones(n)])
    Y = K @ sosfiltfilt(SOS_HP, y, axis=0, **pad)
    if edge == "trim":
        k = slice(round(EDGE_S / DT), n - round(EDGE_S / DT))
        X, Y, V = X[k], Y[k], V[k, k]
        n, tr_v, tr_vv = len(X), np.trace(V), np.sum(V * V)
    P = np.linalg.pinv(X)
    b = P @ Y
    res = Y - X @ b
    PV = P @ V
    # traces of RV and RVRV with R = I - XP, without forming the n by n products
    PVX = PV @ X
    tr_rv = tr_v - np.trace(PVX)
    tr_rvrv = tr_vv - 2 * np.trace(PV @ (V @ X)) + np.trace(PVX @ PVX)
    c_eff = np.diag(PV @ P.T)
    c_ols = np.diag(P @ P.T)
    beta, ce, co = np.full((2, y.shape[1]), np.nan), np.full(2, np.nan), np.full(2, np.nan)
    for i, c in enumerate(use):
        beta[c], ce[c], co[c] = b[i], c_eff[i], c_ols[i]
    return beta, res, tr_rv, ce, tr_rv ** 2 / tr_rvrv, co, n - X.shape[1]


def glm_groups(cl3, fits, edge="default"):
    """The GLM of one recording (time, channel, HbO/HbR/HbT), fitted per group of channels.

    Channels fitted apart (their stimuli differ) still share noise, so the residual covariance is taken
    over all channels, each pair divided by the geometric mean of the two fits' traces.
    """
    q = dict(beta=np.full((2, 24, 3), np.nan), c=np.full((2, 24), np.nan), c_ols=np.full((2, 24), np.nan))
    tr, df0, dof, R = np.zeros(24), np.zeros(24), [], None
    for ch, on in fits:
        b, res, tr_rv, c, d, c0, d0 = glm(cl3[:, ch].reshape(len(cl3), -1), on, edge)
        R = np.zeros((len(res), 24, 3)) if R is None else R
        R[:, ch] = res.reshape(len(res), len(ch), 3)
        q["beta"][:, ch] = b.reshape(2, len(ch), 3)
        q["c"][:, ch], q["c_ols"][:, ch] = c[:, None], c0[:, None]
        tr[ch], df0[ch] = tr_rv, d0
        dof.append((d, d0))
    q["dof"], q["dof_ols"] = np.min(dof, axis=0)
    RR = np.stack([R[:, :, hb].T @ R[:, :, hb] for hb in range(3)])
    q["cov"], q["cov_ols"] = RR / np.sqrt(np.outer(tr, tr)), RR / np.sqrt(np.outer(df0, df0))
    e = round(EDGE_S / DT)
    mid = R[e:-e, :, 0].var(0)  # residual variance (HbO) in the first and last 30 s over that between
    q["edge_ratio"] = np.array([R[:e, :, 0].var(0) / mid, R[-e:, :, 0].var(0) / mid])
    return q


# ---------------------------------------------------------------- one recording

def process(job):
    """Everything the notebook needs from one recording, under every reading of the artifact rule.

    onset: "fixed" uses ONSET_FIX, "stored" the time in the file, "dropped" leaves that stimulus out.
    """
    f, row, readings, onset = job
    r = read_snirf(fetch(f))
    x, ml = r["d"], r["ml"]
    od = -np.log(np.abs(x) / np.abs(x).mean(0))
    info = dict(row, n=len(x), dt=float(np.median(np.diff(r["t"]))), dt_max=float(np.diff(r["t"]).max()),
                min=float(x.min()), max=float(x.max()), n_meas=x.shape[1], wl=r["wl"], date=r["date"],
                dist=sorted({round(float(np.linalg.norm(r["pos"][0][s - 1] - r["pos"][1][d - 1])), 1)
                             for s, d, _ in ml}),
                onsets={c: r["stim"][c][:, 0].tolist() for c in CONDS},
                marks={c: (r["stim"][c][:, 2] < 0).tolist() for c in CONDS},
                values={c: r["stim"][c][:, 2].tolist() for c in CONDS},
                median_ba10_690=float(np.median(x[:, [ml.index((*CHANNELS[i], 1)) for i in BA10]])),
                cv=float(100 * np.median(od.std(0))))
    used = {c: list(info["onsets"][c]) for c in CONDS}
    marks = {c: list(info["marks"][c]) for c in CONDS}
    fix = ONSET_FIX.get((row["sub"], row["visit"], row["scan"]))
    if fix and onset != "stored":
        for c in CONDS:
            if fix[0] in used[c]:
                i = used[c].index(fix[0])
                if onset == "fixed":
                    used[c][i] = fix[1]
                else:
                    del used[c][i], marks[c][i]
    versions = {"": od}
    if (row["sub"], row["visit"]) == PCA_SCANS:
        versions["pca"] = targeted_pca(od)
    out = dict(info=info, res={})
    # one detrended trace at 1 Hz, to look for recordings deposited twice
    out["trace"] = np.diff(od[::25, ml.index((5, 7, 2))])[:380]
    # kept stimuli over a range of thresholds, for the comparison with Table 1
    out["sweep"] = {}
    prof = {k: motion_profile(v) for k, v in versions.items()}
    conc = {k: concentrations(v, ml, r["pos"], r["wl"]) for k, v in versions.items()}
    best = "pca" if "pca" in versions else ""
    for S in SWEEP:  # stimuli kept without and with the -1 marks
        bad = np.flatnonzero(artifact_samples(prof[""], S).any(1)) / FS
        hit = {c: [bool(((bad >= o - 5) & (bad <= o + 20)).any()) for o in used[c]] for c in CONDS}
        out["sweep"][S] = {c: (sum(not h for h in hit[c]), sum(not (h or m) for h, m in zip(hit[c], marks[c])))
                           for c in CONDS}
    iw = {i: [ml.index((*CHANNELS[i], w)) for w in (1, 2)] for i in range(24)}
    for name in readings:
        thr, scope, use_marks = READINGS[name.split("+")[0]]
        if name.endswith("+nopca") and best == "":
            out["res"][name] = out["res"][name[:-6]]  # the correction touches one visit only
            continue
        ver = "" if name.endswith("+nopca") else best
        o, y = versions[ver], conc[ver]
        nt = len(y)
        long, short = y[:, :, :24], y[:, :, 24:]
        art = artifact_samples(prof[ver], thr) if thr else np.zeros(o.shape, bool)
        if scope == "head":
            groups = [(np.arange(24), art.any(1))]
        elif scope == "region":
            groups = [(ch, art[:, sum((iw[i] for i in ch), [])].any(1)) for ch in (PFC, BA10, S1)]
        elif scope == "channel":
            groups = [(np.array([i]), art[:, iw[i]].any(1)) for i in range(24)]
        else:
            groups = [(np.arange(24), np.zeros(len(o), bool))]
        q = dict(kept=np.zeros((24, 2), int), G=np.zeros((24, 2, 42, 42)), g=np.zeros((24, 2, 42)),
                 hrf=np.full((len(T_HRF), 24, 3, 2), np.nan),
                 lost=float(np.mean([a.mean() for _, a in groups])))
        clean = np.zeros((nt, 24, 2))
        drift = np.column_stack([np.linspace(0, 1, nt) ** k for k in range(4)])
        kept_on = []
        for ch, bad in groups:
            tb = np.flatnonzero(bad) / FS
            on = [[s for s, m in zip(used[c], marks[c])
                   if not ((tb >= s - 5) & (tb <= s + 20)).any() and not (use_marks and m)] for c in CONDS]
            q["kept"][ch] = [len(v) for v in on]
            kept_on.append(on)
            inc = ~bad[::STEP][:nt]
            A = basis_design(on, nt)
            for i in ch:
                for hb in (0, 1):
                    yy = long[:, hb, i]
                    z = (short[:, hb] - short[:, hb].mean(0)) / short[:, hb].std(0)
                    ss = short[:, hb, np.argmax((yy - yy.mean()) @ z)]
                    N = np.column_stack([drift, ss - ss.mean()])
                    Q, R = np.linalg.qr(N[inc])
                    Ai = A[inc] - Q @ (Q.T @ A[inc])
                    yi = yy[inc] - Q @ (Q.T @ yy[inc])
                    G, g = Ai.T @ Ai, Ai.T @ yi
                    q["G"][i, hb], q["g"][i, hb] = G, g
                    q["hrf"][:, i, hb], b = hrf_from_normal(G, g)
                    # noise- and drift-corrected course: data minus the nuisance part of the fit;
                    # zero inside artifacts, as hmrR_GLM leaves it
                    coef = np.linalg.solve(R, Q.T @ (yy[inc] - A[inc] @ b))
                    clean[inc, i, hb] = yy[inc] - N[inc] @ coef
        q["hrf"][:, :, 2] = q["hrf"][:, :, 0] + q["hrf"][:, :, 1]
        cl3 = np.concatenate([clean, clean.sum(2, keepdims=True)], axis=2)
        if len(groups) == 1 or len({str(v) for v in kept_on}) == 1:
            fits = [(np.arange(24), kept_on[0])]
        else:
            fits = [(ch, on) for (ch, _), on in zip(groups, kept_on)]
        q.update(glm_groups(cl3, fits))
        for edge in EDGES.get(name, ()):
            out["res"][f"{name}+{edge}"] = {**q, **glm_groups(cl3, fits, edge)}
        out["res"][name] = q
    # responses with the stimulus times shifted, for the clock check (default handling, adopted reading)
    out["shift"] = {}
    y = conc[best]
    art = artifact_samples(prof[best], READINGS["T95"][0]).any(1)[::STEP][:len(y)]
    glob = y[:, 0, 24:].mean(1)
    for sh in (-12, -9, -6, -3, 0, 3, 6, 9, 12):
        on = [[s + sh for s, m in zip(used[c], marks[c]) if 5 < s + sh < len(y) * DT - 21]
              for c in CONDS]
        A = basis_design(on, len(y))
        N = np.column_stack([np.linspace(0, 1, len(y)) ** k for k in range(4)])[~art]
        Q, _ = np.linalg.qr(N)
        Ai, yi = A[~art] - Q @ (Q.T @ A[~art]), glob[~art] - Q @ (Q.T @ glob[~art])
        out["shift"][sh] = hrf_from_normal(Ai.T @ Ai, Ai.T @ yi)[0]
    return out


def process_all(files, table, readings, workers=4, onset="fixed"):
    order = sorted(table.index, key=lambda i: files[table.file[i]]["size"])  # equal lengths together
    jobs = [(files[table.file[i]], table.loc[i].to_dict(), readings, onset) for i in order]
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(process, jobs, chunksize=4))


# ---------------------------------------------------------------- measures

def window_mean(h, lo, hi):
    return h[(T_HRF >= lo - 1e-9) & (T_HRF <= hi + 1e-9)].mean(0)


SEARCH = (T_HRF >= 2 - 1e-9) & (T_HRF <= 15 + 1e-9)  # "within 2-15 s after the stimulus" (Methods)


def pre_magnitude(pre, how):
    """Magnitude of the pre-scan peak or nadir, per channel (claims file O3)."""
    s = pre[SEARCH]
    if how == "larger":
        return np.abs(s).max(0)
    return np.abs(s.min(0)) if how == "nadir" else np.abs(s.max(0))


def gpower_paired(diff, tails, alpha=0.05):
    """Post hoc power of a paired t-test (G*Power 3.1: noncentral t, dz = mean / SD of the differences)."""
    n = len(diff)
    d = abs(np.mean(diff)) / np.std(diff, ddof=1)
    crit = stats.t.ppf(1 - alpha / tails, n - 1)
    p = 1 - stats.nct.cdf(crit, n - 1, d * np.sqrt(n))
    return p + (stats.nct.cdf(-crit, n - 1, d * np.sqrt(n)) if tails == 2 else 0)


class Study:
    """The processed recordings by (dataset subject, visit, scan)."""

    def __init__(self, processed, pre_run00=False, replace=()):
        self.d = {(o["info"]["sub"], o["info"]["visit"], o["info"]["scan"]): o for o in [*processed, *replace]}
        if pre_run00:  # sub-018 has an extra run-00 in its morphine visit
            self.d[18, "morphine", "pre"] = self.d[18, "morphine", "run-00"]

    def q(self, sub, visit, scan, rd):
        return self.d[sub, visit, scan]["res"][rd]

    def kept(self, subs, rd, channels, cond):
        """(subject, visit, scan) stimuli kept, averaged over the channels when they differ."""
        return np.array([[[self.q(s, v, k, rd)["kept"][channels, cond].mean() for k in SCANS]
                          for v in VISITS] for s in subs])

    def pre_combined(self, subs, rd, hb=0, how="runs"):
        """Pre-scans of both visits combined, (time, subject, channel, condition); claims file O4."""
        out = []
        for s in subs:
            q = [self.q(s, v, "pre", rd) for v in VISITS]
            if how == "mean":
                out.append(np.nanmean([x["hrf"][:, :, hb] for x in q], axis=0))
            else:
                out.append(np.stack([hrf_from_normal(q[0]["G"][i, hb] + q[1]["G"][i, hb],
                                                     q[0]["g"][i, hb] + q[1]["g"][i, hb])[0]
                                     for i in range(24)], axis=1))
        return np.stack(out, axis=1)

    def normalized(self, subs, rd, sel, hb=0, cond=0, o3="larger"):
        """Normalized HRF averaged over the channels, (time, subject, visit, scan)."""
        out = np.zeros((len(T_HRF), len(subs), 2, 4))
        for a, s in enumerate(subs):
            for b, v in enumerate(VISITS):
                h = [self.q(s, v, k, rd)["hrf"][:, sel, hb, cond] for k in SCANS]
                m = pre_magnitude(h[0], o3) if o3 != "none" else 1.0
                out[:, a, b] = np.stack([(x / m).mean(1) for x in h], axis=1)
        return out


def magnitude(h, window, o2="mean", sign=-1):
    """One number per HRF: the window mean, or the nadir (sign -1) or peak (+1) from 2 to 15 s; O2."""
    if o2 == "mean":
        return window_mean(h, *window)
    return h[SEARCH].min(0) if sign < 0 else h[SEARCH].max(0)


# ---------------------------------------------------------------- maps

POS_S = np.array([[-130, 65], [-100, 65], [-70, 65], [-30, 80], [0, 80], [30, 80], [40, 0], [70, 0], [100, 0]], float)
POS_D = np.array([[-115, 91], [-85, 91], [-115, 39], [-85, 39], [-15, 106], [15, 106], [-15, 54], [15, 54],
                  [55, 26], [85, 26], [55, -26], [85, -26]], float)
MID = np.array([(POS_S[s - 1] + POS_D[d - 1]) / 2 for s, d in CHANNELS])


class View:
    """Pixels (2 mm) of a flat view and the cubic weights that carry channel values to them.

    The paper's "inhomogeneous interpolation kernel" on a brain template is not given. As NIRS-SPM does
    with griddata, channel values are interpolated by cubic patches between the channel midpoints, here on
    the probe's own layout (assumption). The pixels stay inside the hull of the channels.
    """

    def __init__(self, channels, area):
        self.ch = np.asarray(channels)
        p = MID[self.ch]
        gx = np.arange(p[:, 0].min(), p[:, 0].max() + 1, 2.0)
        gy = np.arange(p[:, 1].min(), p[:, 1].max() + 1, 2.0)
        self.shape = len(gy), len(gx)
        xy = np.column_stack([a.ravel() for a in np.meshgrid(gx, gy)])
        W = CloughTocher2DInterpolator(p, np.eye(len(p)))(xy)
        self.ok = np.isfinite(W).all(1)
        self.W = np.where(self.ok[:, None], W, 0)
        self.area = (Delaunay(MID[np.asarray(area)]).find_simplex(xy) >= 0) & self.ok
        self.extent = gx[0], gx[-1], gy[0], gy[-1]

    def subject(self, q, hb, cond=0, ols=False):
        """Interpolated beta, its variance and the degrees of freedom of one scan."""
        cov = q["cov_ols" if ols else "cov"][hb][np.ix_(self.ch, self.ch)]
        c = q["c_ols" if ols else "c"][cond][self.ch]
        cov = cov * np.sqrt(np.outer(c, c))
        return self.W @ q["beta"][cond][self.ch, hb], np.einsum("ij,jk,ik->i", self.W, cov, self.W), \
            q["dof_ols" if ols else "dof"]


def group_t(parts):
    """Fixed effects, precision-weighted (Methods, General Linear Model Analysis)."""
    parts = [p for p in parts if np.isfinite(p[0]).all()]
    b, v = np.array([p[0] for p in parts]), np.array([np.maximum(p[1], 1e-30) for p in parts])
    w = 1 / v
    return (b * w).sum(0) / np.sqrt(w.sum(0)), sum(p[2] for p in parts)


def peak_threshold(tmap, view, dof, method, alpha=0.05):
    """|t| height of a peak FDR at alpha; None when no peak survives.

    Benjamini-Hochberg runs over the local maxima of |t| in the view; with k of m rejected the height is
    the t whose p equals alpha k / m. "uncorrected" takes the two-tailed p of each peak's t;
    "topological" takes the random-field p of a peak above the two-tailed p < 0.05 height (Chumbley et
    al. 2010), a ratio of 2D Euler densities. The Methods cite both papers and give no formula. The
    colour scales of Figure 5 start at |t| 2.4 to 2.6, which the first gives and the second does not.
    """
    a = np.where(view.ok, np.abs(tmap), 0).reshape(view.shape)
    u = stats.t.ppf(0.975, dof)
    grid = np.linspace(u if method == "topological" else 0, 40, 40001)
    if method == "topological":
        z = np.minimum(stats.norm.isf(stats.t.sf(grid, dof)), 37)
        pg = z * np.exp(-z ** 2 / 2) / (z[0] * np.exp(-z[0] ** 2 / 2))
    else:
        pg = 2 * stats.t.sf(grid, dof)
    pk = np.sort(a[(a == maximum_filter(a, 3)) & (a > grid[0])])[::-1]
    p = np.interp(pk, grid, pg)
    k = np.flatnonzero(p <= alpha * np.arange(1, len(p) + 1) / max(len(p), 1))
    if len(k) == 0:
        return None
    return float(grid[np.argmax(pg <= alpha * (k[-1] + 1) / len(p))])


def cluster(tmap, view, thr, sign):
    """Pixels of the area beyond the threshold with the given sign, and the extreme t in the area."""
    v = sign * tmap[view.area]
    n = 0 if thr is None else int((v >= thr - 1e-12).sum())
    return n, float(sign * v.max())
