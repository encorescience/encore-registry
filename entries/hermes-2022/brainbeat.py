"""Loading and measures for OpenNeuro ds004213 (Hermes, Wu, Kerr & Wandell, 2022, doi:10.1002/hbm.26128).

Everything is read into memory from the pinned snapshot 1.0.1; nothing is written to disk.

Where the methods come from. The names in brackets ([PEAKS], [RESPONSE], [R2], [CYCLE], [SIGN], [REGIONS],
[MODEL]) are those of the opening comment of claims/hermes-2022.yaml, which cites the paper's Methods and the
paper's code (github.com/vistalab/BrainBeat at commit 7de86c2, MATLAB). "bb04_SVD.m" and the like are files of
that code. The code is not run or imported here: each function is a Python version of the lines it names.
"""
import gzip
import io
import json
import time
import warnings
from functools import lru_cache

import nibabel as nib
import numpy as np
import requests
import scipy.io as sio
from scipy import signal as sg

DATASET, TAG = "ds004213", "1.0.1"
SCANS = [("1", "1"), ("2", "1"), ("3", "1"), ("4", "1"), ("5", "1"), ("1", "2")]  # order of the code's figures
NAMES = ["S1", "S2", "S3", "S4", "S5", "S1 ses-2"]
RUN2 = [("3", "1"), ("4", "1"), ("5", "1"), ("1", "2")]  # scans with a second run
RS = ["IRIS009", "IRIS010", "IRIS021", "IRIS029", "IRIS032"]
SHAPE = (56, 56, 40)
STEP = 0.05  # s, slice acquisition time (Methods, Functional MRI)
T = np.round(np.arange(-10, 41) * STEP, 3)  # -0.5 to 2 s (bbResponse2physio.m)
TC = np.linspace(-0.5, 1.5, 128)  # heartbeat cycle axis (bb03, bb05)


# ---------------------------------------------------------------- files
@lru_cache(None)
def files(tag=TAG):
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
    for k in range(5):
        try:
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": q % (DATASET, tag)}, timeout=60)
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}
        except Exception:
            if k == 4:
                raise
            time.sleep(3 * (k + 1))


def read(name, tag=TAG):
    """The bytes of one file of the snapshot, from its pinned address."""
    for k in range(5):
        try:
            r = requests.get(files(tag)[name]["urls"][0], timeout=300)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == 4:
                raise
            time.sleep(3 * (k + 1))


def nii(name):
    b = read(name)
    return nib.Nifti1Image.from_bytes(gzip.decompress(b) if name.endswith(".gz") else b)


def mat(name):
    return sio.loadmat(io.BytesIO(read(name)))


def base(sub, ses, run=1):
    return f"sub-{sub}/ses-{ses}/func/sub-{sub}_ses-{ses}_task-rest_acq-4mmFA48_run-{run}"


def deriv(sub, ses, run=1, pre=""):
    return f"derivatives/brainbeat/sub-{sub}/ses-{ses}/{pre}sub-{sub}_ses-{ses}_task-rest_acq-4mmFA48_run-{run}"


def flat(vol):
    """Voxels of a functional volume in MATLAB's order, so that volumes and responses share one index."""
    return np.asarray(vol).reshape(-1, *np.shape(vol)[3:], order="F")


def xform(sub, ses, run=1):
    """Functional voxel (0-based) to T1 mm. The stored matrix takes MATLAB's 1-based voxel numbers."""
    m = mat(deriv(sub, ses, run) + "_AcpcXform_new.mat")["acpcXform_new"]
    one = np.eye(4)
    one[:3, 3] = 1
    return m @ one


# ---------------------------------------------------------------- physiology, [PEAKS]
def physio(sub, ses, run, kind):
    """Samples and sampling rate of one recording (PPG, RESP, ECG2, ECG3)."""
    n = f"{base(sub, ses, run)}_recording-{kind}_physio"
    return np.array(gzip.decompress(read(n + ".tsv.gz")).split(), float), json.loads(read(n + ".json"))


def to_scan(x, fs, nvol, tr=0.25):
    """The last TR x volumes seconds: the recording ends with the scan (physioCreate.m)."""
    return x[-int(round(nvol * tr * fs)):]


def lowpass(x, fs, order=3):
    """5 Hz low-pass, forward and backward. order=3: third-order Butterworth (Methods). order="buttord": the order
    and cut-off MATLAB's buttord gives for 3 dB at 5 Hz and 60 dB at 0.1 of Nyquist above it (physioGet.m)."""
    wp = 5 * 2 / fs
    if order == "buttord":
        ws = min(1 - 0.001 * 2 / fs, wp + 0.1)
        a, b = np.tan(np.pi * wp / 2), np.tan(np.pi * ws / 2)
        order = int(np.ceil(np.log10((10**6 - 1) / (10**0.3 - 1)) / (2 * np.log10(b / a))))
        wp = 2 / np.pi * np.arctan(b / (10**6 - 1) ** (1 / (2 * order)))
    b, a = sg.butter(order, wp)
    return sg.filtfilt(b, a, x, padlen=3 * (len(a) - 1))


def find_peaks(x, dist):
    """MATLAB's findpeaks with minpeakdistance: a peak within dist samples of a higher one is dropped."""
    return sg.find_peaks(x, distance=int(round(dist)) + 1)[0]


def period(x, fs, maxlag):
    """Lag of the highest local peak of the autocorrelation, in s (physioGet.m, acf.m)."""
    x = x - x.mean()
    n = int(maxlag * fs)
    f = np.fft.rfft(x, 2 * len(x))
    ac = np.fft.irfft(np.abs(f) ** 2)[: n + 1] / np.sum(x**2)
    p = sg.find_peaks(ac[1:])[0]
    return (p[np.argmax(ac[1:][p])] + 1) / fs


def peaks(x, fs, order=3, maxlag=5, twice=False):
    """Peak times in s, with the first sample at 1/fs as in the code. twice: the ECG is filtered before the
    autocorrelation too, so it passes the filter twice (physioGet.m)."""
    if twice:
        x = lowpass(x, fs, order)
    return (find_peaks(lowpass(x, fs, order), 0.7 * period(x, fs, maxlag) * fs) + 1) / fs


# ---------------------------------------------------------------- cardiac aligned response, [RESPONSE] and [R2]
def weights(on, timing, nvol, step, tr, t):
    """For one slice, which volume is sampled at each time after each peak: beats x times, -1 where none."""
    grid0 = np.round((np.arange(nvol) * tr + timing) / step).astype(int)
    inv = np.full(int(round(nvol * tr / step)) + 200, -1)
    inv[grid0] = np.arange(nvol)
    c = np.round(on / step).astype(int)[:, None] + np.round(t / step).astype(int)[None]
    return inv[c]


def response(data, on, timing, tr=0.25, step=STEP, t=T, pre=0.5, post=2.0):
    """Mean response to all, odd and even peaks, in percent of the mean signal. data: x, y, slice, volume.
    The first three volumes are left out of the trend and the mean, and no peak used reaches them."""
    nvol = data.shape[3]
    last = timing.max() + (nvol - 1) * tr
    on = on[(on - pre > 1) & (on + post < last)]
    v = np.arange(1, nvol + 1.0)
    X = np.c_[np.ones(nvol), v]
    P = np.linalg.pinv(X[3:])
    out = np.full((3, data.shape[0] * data.shape[1], data.shape[2], len(t)), np.nan, np.float32)
    for s in range(data.shape[2]):
        y = data[:, :, s].reshape(-1, nvol, order="F").astype(float)
        m = y[:, 3:].mean(1, keepdims=True)
        with np.errstate(all="ignore"):
            y = 100 * (y - (y[:, 3:] @ P.T) @ X.T) / m
        idx = weights(on, timing[s], nvol, step, tr, t)
        for k, sel in enumerate((slice(None), slice(0, None, 2), slice(1, None, 2))):
            ii = idx[sel]
            W = np.zeros((nvol, len(t)))
            for j in range(len(t)):
                g = ii[:, j][ii[:, j] >= 0]
                np.add.at(W[:, j], g, 1)
            n = W.sum(0)
            with np.errstate(all="ignore"):
                out[k, :, s] = (y @ W) / n
    return out.reshape(3, -1, len(t), order="F"), len(on)


def by_beat(data, on, timing, w, tr=0.25, step=STEP, t=T, pre=0.5, post=2.0):
    """What response() averages, kept apart by heartbeat, for a weighted sum of voxels: slices x beats x times, NaN where
    a beat has no sample. w: one weight per voxel (MATLAB order). boot_curves() averages it over chosen beats."""
    nvol = data.shape[3]
    on = on[(on - pre > 1) & (on + post < timing.max() + (nvol - 1) * tr)]
    X = np.c_[np.ones(nvol), np.arange(1, nvol + 1.0)]
    P, W = np.linalg.pinv(X[3:]), w.reshape(-1, data.shape[2], order="F")
    out = []
    for s in np.flatnonzero((W != 0).any(0)):
        k = np.flatnonzero(W[:, s])
        y = data[:, :, s].reshape(-1, nvol, order="F")[k].astype(float)
        y = W[k, s] @ (100 * (y - (y[:, 3:] @ P.T) @ X.T) / y[:, 3:].mean(1, keepdims=True))
        idx = weights(on, timing[s], nvol, step, tr, t)
        out.append(np.where(idx >= 0, y[idx], np.nan))
    return np.array(out)


def boot_curves(Y, n):
    """Mean curves of by_beat() output when beat b is taken n[k, b] times: draws x times. n of ones gives response()."""
    ok = np.isfinite(Y)
    with np.errstate(all="ignore"):
        return sum((n @ np.where(o, y, 0)) / (n @ o) for y, o in zip(Y, ok.astype(float)))


def cod(pred, obs, axis=-1):
    """100 (1 - sum (obs - pred)^2 / sum obs^2), relative to zero, missing points left out (calccod.m)."""
    with np.errstate(all="ignore"), warnings.catch_warnings():
        warnings.simplefilter("ignore")
        ok = np.isfinite(pred) & np.isfinite(obs)
        r = np.where(ok, (obs - pred) ** 2, 0).sum(axis) / np.where(ok, obs**2, 0).sum(axis)
        return np.where(np.isfinite(r), 100 * (1 - r), np.nan)


def reliability(odd, even):
    """[R2] of the odd response against the even one, negative values set to 0 (bbCod2physio.m)."""
    return np.maximum(cod(odd.astype(float), even.astype(float)), 0)  # NaN stays NaN


SUBSETS = [120, 240, 480, 720, None]  # volumes: the last 30, 60, 120, 180 s and the whole scan (bb01 halfdata)


def load_scan(arg):
    """Read one SMS scan and reduce it: responses and R2 with both filter orders, R2 of parts of the scan, R2 with
    the peaks shifted in time (a chance level), single heartbeats of a few regions, and what is needed to check the scan."""
    (sub, ses, run), seeds = arg
    im = nii(base(sub, ses, run) + "_bold.nii.gz")
    data = np.asarray(im.dataobj)
    js = json.loads(read(base(sub, ses, run) + "_bold.json"))
    timing, tr, nvol = np.array(js["SliceTiming"]), float(im.header["pixdim"][4]), data.shape[3]
    raw, meta = physio(sub, ses, run, "PPG")
    x = to_scan(raw, meta["SamplingFrequency"], nvol, tr)
    o = dict(scan=(sub, ses, run), shape=data.shape, tr=tr, tr_json=js["RepetitionTime"], timing=timing, affine=im.affine,
             descrip=im.header["descrip"].item().decode(), first=flat(data[..., 0]).astype(np.float32),
             mean=flat(data[..., 3:].mean(3)).astype(np.float32), ppg=x, ppg_raw=raw, ppg_meta=meta, dur=nvol * tr)
    for key, order in (("m", 3), ("c", "buttord")):
        on = peaks(x, 100, order)
        r, n = response(data, on, timing, tr)
        o[key] = dict(peaks=on, resp=r[0], odd=r[1], even=r[2], used=n, R2=reliability(r[1], r[2]))
        sub_R2 = []
        for N in SUBSETS[:-1]:
            xs = to_scan(x, 100, N, tr)
            rs, _ = response(data[..., -N:], peaks(xs, 100, order), timing, tr)
            sub_R2.append(reliability(rs[1], rs[2]))
        o[key]["sub_R2"] = np.array(sub_R2 + [o[key]["R2"]])
    if run == 2:
        for key in "mc":
            o[key] = {k: v for k, v in o[key].items() if k not in ("resp", "odd", "even")}
    else:  # the PPG moved against the scan: one voxel in four
        few, on = data[::2, ::2], o["m"]["peaks"]
        o["shift"] = np.array([(d, (reliability(*response(few, (on + d)[(on + d > 0)], timing, tr)[0][1:]) > 50).sum())
                               for d in np.arange(-8, 8.5, 1.0)])
        # finer shifts. The window runs from -0.5 to 2 s, so at a shift of -0.75 s it is centered on the PPG peak
        o["fine"] = np.array([(d, (reliability(*response(few, (on + d)[on + d > 0], timing, tr)[0][1:]) > 50).sum())
                              for d in np.arange(-2, 1.01, 0.25)])
        dkt, cls = segment(sub, ses)
        region = {"ACC": [dkt == 1002], "veins": [cls == VENO], "ventricles": [dkt == l for l in LATVENT]}
        if (sub, ses) == ("1", "1"):  # the example voxels of Figure 2
            X = np.linalg.inv(xform(sub, ses))
            ijk = {n: np.round(X @ np.r_[p, 1])[:3].astype(int) for n, p in FIG2.items()}
            region |= {n: [np.arange(len(dkt)) == i[0] + SHAPE[0] * (i[1] + SHAPE[1] * i[2])] for n, i in ijk.items()}
        o["beats"] = {k: {n: by_beat(data, o[k]["peaks"], timing, np.mean([m / m.sum() for m in ms], 0), tr)
                          for n, ms in region.items()} for k in "mc"}
    on, o["null"] = o["m"]["peaks"], []
    for seed in seeds:  # every beat moved by its own random amount, up to one cycle
        j = np.sort(on + np.random.default_rng(seed).uniform(0, o["dur"] / len(on), len(on)))
        rs, _ = response(data, j[j < o["dur"]], timing, tr)
        o["null"].append(reliability(rs[1], rs[2]).astype(np.float32))
    return o


# ---------------------------------------------------------------- curves, [CYCLE] and [SIGN]
def to_cycle(y, cycle, axis="code"):
    """Curves (..., T) on the heartbeat axis TC (-0.5 to 1.5 cycles, 128 points).
    axis="code": the samples from -0.5 to 1.5 cycles are stretched onto the whole axis (bb03, bb04). When a cycle is
    longer than 1 s the response starts at -0.5 s, later than -0.5 cycle, and time zero lands before 0 on the axis.
    axis="true": the curve is read at TC x cycle seconds, so 0 is the PPG peak; missing before -0.5 s."""
    s = (T >= -0.5 * cycle) & (T <= 1.5 * cycle)
    x = np.linspace(T[s][0], T[s][-1], 128) if axis == "code" else TC * cycle
    y = np.asarray(y, float)
    out = np.apply_along_axis(lambda v: np.interp(x, T[s], v[s]), -1, y)
    if axis == "true":
        out[..., (x < T[s][0] - 1e-9) | (x > T[s][-1] + STEP)] = np.nan
    return out


def true_time(u, cycle):
    """A time on the code's axis as the true fraction of the cycle from the PPG peak."""
    s = (T >= -0.5 * cycle) & (T <= 1.5 * cycle)
    return (T[s][0] + (np.asarray(u) + 0.5) / 2 * (T[s][-1] - T[s][0])) / cycle


def extremum(y, t, lo=-0.5, hi=0.5):
    """[SIGN] of curves (..., t): -1 local minimum, +1 local maximum, 0 flat; the time of that extremum between lo and
    hi; the steepest slope, signed (bb06_SVDTimeWidthAmp.m)."""
    y = np.atleast_2d(y)
    d = np.diff(y, axis=-1)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        up, down = np.nanmax(d, -1), np.nanmin(d, -1)
    slope = np.where(up > np.abs(down), up, down)
    w = (t >= lo) & (t < hi)
    yy = np.where(np.isfinite(y[:, w]), y[:, w], 0)
    i = np.where(slope < 0, np.argmin(np.where(np.isfinite(y[:, w]), yy, np.inf), -1),
                 np.argmax(np.where(np.isfinite(y[:, w]), yy, -np.inf), -1))
    tt = np.where(slope == 0, np.nan, t[w][i])
    return np.sign(slope), tt, slope


def amplitude(y, t, lo=-0.5, hi=0.5):
    w = (t > lo) & (t < hi)
    return np.nanmax(y[..., w], -1) - np.nanmin(y[..., w], -1)


# ---------------------------------------------------------------- regions, [REGIONS]
ZONES = {  # the ind_arterial column of roi_labeling/dkt_areas_surface.tsv, as Freesurfer label numbers less 1000
    "ACA": [[14, 26], [2], [23, 28], [10, 17, 25]],
    "PCA": [[16], [13, 21], [5, 7], [9, 11]],
    "MCA": [[35, 34], [18, 19, 20, 30], [31], [3, 8, 12, 15, 22, 24, 27, 29]],
}
LATVENT = [4, 43]
ZONE1 = [h + a for z in ZONES.values() for a in z[0] for h in (1000, 2000)]
ACC = [1002, 2002, 1026, 2026]  # caudal and rostral anterior cingulate, both hemispheres
INSULA = [1035, 2035]
GM, WM, VENT, CSF, VENO = 1, 2, 3, 4, 5  # classes of the combined segmentation (bb00_CreateROIs.m)
FIG2 = {"Sagittal sinus": (-1, -65, -20), "Straight sinus": (-1, -41, -65), "Subarachnoid": (-1, -8, 21),
        "Lateral ventricle": (-1, 43, -22), "PCA": (-1, -50, -49), "Basilar": (-1, 21, -86), "ACA": (-1, 75, -30),
        "Posterior GM": (-1, -30, -15)}  # roi_labeling/bb_subs_rois.m, mm in T1 space


def segment(sub, ses):
    """The two deposited segmentations in the functional grid: Freesurfer DKT labels and the combined classes."""
    return tuple(flat(np.asarray(nii(deriv(sub, ses) + s).dataobj)).astype(int)
                 for s in ("_r_DKTatlas_aseg.nii.gz", "_combineSegm.nii.gz"))


def region_curves(resp, dkt, labels, stat=np.mean):
    return np.array([stat(resp[dkt == l], 0) for l in labels])


def zone_curves(get):
    """Curves of the 12 zones: a zone is the mean of its areas' curves over both hemispheres. get(label) -> curve."""
    return {a: np.array([np.mean([get(h + l) for h in (1000, 2000) for l in z], 0) for z in zs])
            for a, zs in ZONES.items()}


# ---------------------------------------------------------------- the two component model, [MODEL]
def scaled(r, R2):
    """Each response over its largest absolute value, times R2 from 0 to 1 (bb04)."""
    with np.errstate(all="ignore"):
        k = R2[:, None] / 100
        return tuple((x / np.abs(x).max(1, keepdims=True) * k).astype(float) for x in (r["odd"], r["even"]))


def subject_svd(r, cycle, ncheck=20):
    """SVD of the odd responses of one scan; components on TC; variance explained in the even and odd responses."""
    s = (T >= -0.5 * cycle) & (T <= 1.5 * cycle)
    odd, even = (x[:, s] for x in scaled(r, r["R2"]))
    a = np.nan_to_num(odd - odd.mean(1, keepdims=True))
    w, u = np.linalg.eigh(a.T @ a)
    w, u = w[::-1], u[:, ::-1]
    x = np.linspace(T[s][0], T[s][-1], 128)
    comps = np.array([np.interp(x, T[s], u[:, k]) for k in range(3)])
    test, ev = np.nan_to_num(even), []
    for k in range(1, ncheck + 1):
        pred = a @ u[:, :k] @ u[:, :k].T
        ev.append(100 * (1 - ((test - pred) ** 2).sum() / (test**2).sum()))
    return dict(comps=comps, cv=np.array(ev), insample=100 * np.cumsum(w) / w.sum())


def canonical(comp_sets, n):
    """Second SVD over the first n components of each subject. PC1 is signed to peak after time zero and PC2 to have its
    trough near it (Supplemental Figure 4A); the sign is arbitrary in the SVD. Returns pcs (2, 128) and the share."""
    M = np.concatenate([c[:n] for c in comp_sets]).T
    u, s, _ = np.linalg.svd(M, full_matrices=False)
    pc = (u * s).T[:2]
    w = (TC > -0.5) & (TC < 0.5)
    pc[0] *= np.sign(pc[0][(TC > 0) & (TC < 0.4)].mean())
    pc[1] *= -np.sign(pc[1][w][np.argmax(np.abs(pc[1][w]))])
    return pc, 100 * s**2 / (s**2).sum()


def fit_model(r, cycle, pc):
    """Regress each odd response on the canonical components (no intercept) and test on the even one (bb05)."""
    s = (T >= -0.5 * cycle) & (T <= 1.5 * cycle)
    odd, even = (x[:, s] for x in scaled(r, r["R2"]))
    x = np.linspace(T[s][0], T[s][-1], 128)
    Y = np.array([np.interp(T[s], x, p) for p in pc]).T
    beta = odd @ np.linalg.pinv(Y).T
    with np.errstate(all="ignore"):
        rel = np.sqrt(((even - beta @ Y.T) ** 2).sum(1)) / np.sqrt(((even - odd) ** 2).sum(1))
    sign, time_, slope = np.zeros(len(beta)), np.full(len(beta), np.nan), np.zeros(len(beta))
    ok = np.isfinite(beta).all(1) & (np.abs(beta).sum(1) > 0)
    sign[ok], time_[ok], slope[ok] = extremum(beta[ok] @ pc, TC)
    return dict(beta=beta, rel=rel, zero=even.sum(1) == 0, fitR2=cod(beta @ Y.T, odd), sign=sign, time=time_, slope=slope)


# ---------------------------------------------------------------- MNI space
BB = np.array([[-90, -120, -60], [90, 96, 130]])  # mm, 1 mm voxels (bb02_OverlayR2MNI_Fig2J.m)
MNI_SHAPE = tuple(BB[1] - BB[0] + 1)


def mni_index(arg):
    """For each 1 mm MNI voxel, the functional voxel it takes its value from (nearest neighbour), -1 outside. Uses the
    deposited SPM12 deformation field (MNI to T1 mm) and the coregistration, as spm_run_norm does."""
    from scipy.ndimage import map_coordinates
    sub, ses = arg
    name = next(k for k in files() if k.startswith(f"derivatives/spmSegmentation/sub-{sub}/ses-{ses}/y_"))
    y = nii(name)
    F, inv = np.asarray(y.dataobj, np.float32).squeeze(), np.linalg.inv(y.affine)
    X = np.linalg.inv(xform(sub, ses))
    g = np.stack(np.meshgrid(*[np.arange(a, b + 1) for a, b in BB.T], indexing="ij"), -1).reshape(-1, 3)
    c = (g @ inv[:3, :3].T + inv[:3, 3]).T
    mm = np.stack([map_coordinates(F[..., k], c, order=1, cval=np.nan) for k in range(3)], 1)
    ijk = mm @ X[:3, :3].T + X[:3, 3]
    bad = ~np.isfinite(ijk).all(1)
    i = np.round(np.where(bad[:, None], -9, ijk)).astype(int)
    bad |= ((i < 0) | (i >= SHAPE)).any(1)
    return np.where(bad, -1, i[:, 0] + SHAPE[0] * (i[:, 1] + SHAPE[1] * i[:, 2])).astype(np.int32)


def to_mni(v, idx):
    return np.where(idx >= 0, np.asarray(v, np.float32)[idx], np.nan)


def reslice(vol, X, mm=4):
    """A functional map on a 4 mm grid in T1 space, trilinear (mrAnatResliceSpm in bb01 halfdata)."""
    from scipy.ndimage import map_coordinates
    inv = np.linalg.inv(X)
    g = np.stack(np.meshgrid(*[np.arange(a, b + 1, mm) for a, b in BB.T], indexing="ij"), -1).reshape(-1, 3)
    return map_coordinates(vol.reshape(SHAPE, order="F").astype(float), (g @ inv[:3, :3].T + inv[:3, 3]).T, order=1,
                           cval=np.nan)


# ---------------------------------------------------------------- resting state, deposited averages
def load_rest(r):
    """Median and mean curve of every label of one resting-state subject, from the average the code of Figure 9 loads
    (bb09: 248 points, the PPG peak at 1000 on its axis, so time in cycles is axis / 1000 - 1). zeros: the share of
    labelled voxels with any signal whose value is exactly 0, at each time."""
    p = f"derivatives/rs_fmri/sub-{r}/"
    d = flat(np.asarray(nii(p + "avgGatedSignalNormalizedPercentage.nii.gz").dataobj))
    q = flat(np.asarray(nii(p + "fs_aparc_resampled.nii.gz").dataobj)).astype(int)
    t = mat(p + "avgTimes.mat")["interpTimesNormalizedC"].ravel() / 1000 - 1
    brain = d[(q > 0) & (d != 0).any(1)]
    return dict(t=t, zeros=(brain == 0).mean(0), median={l: np.median(d[q == l], 0) for l in np.unique(q)}, mean={l: d[q == l].mean(0) for l in np.unique(q)})


def spoiled(TE, FA, TR, T1, T2s):
    """Spoiled gradient echo signal (Hornak 1996, as the criterion of signal-equation-t1-sensitivity writes it)."""
    a, E = np.deg2rad(FA), np.exp(-TR / T1)
    return np.sin(a) * (1 - E) / (1 - np.cos(a) * E) * np.exp(-TE / T2s)


def buttord_order(fs):
    """Order MATLAB's buttord gives in the code at this sampling rate (see lowpass)."""
    wp = 5 * 2 / fs
    ws = min(1 - 0.001 * 2 / fs, wp + 0.1)
    return int(np.ceil(np.log10((10**6 - 1) / (10**0.3 - 1)) / (2 * np.log10(np.tan(np.pi * ws / 2) / np.tan(np.pi * wp / 2)))))
