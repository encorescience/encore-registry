"""Loading and measures for the 40 Hz auditory entrainment EEG of OpenNeuro ds005048.

Lahijanian, Aghajan & Vahabi (2024), Scientific Reports, doi:10.1038/s41598-024-63727-z.

Each participant has one EEGLAB recording: 19 channels at 250 Hz, already preprocessed, in a .fdt
(float32 samples) and a .set file (MATLAB 7.3: ICA weights, dipoles, history). Files are streamed
into memory from the pinned snapshot; nothing is written to disk.

Where the parameters come from. M and O numbers are those of claims/lahijanian-2024.yaml, whose
header takes the method from the paper (M) and lists the readings of what it leaves open (O).

- Cleaning. `deposited` is the recording as deposited (O1, last sentence). `rejected` subtracts the
  ICs whose dipole has a residual variance of 15% or more or lies outside the brain (O1 reading a;
  Methods, EEG recording and preprocessing, "rejecting bad dipoles (sources) for further cleaning
  the data"). It is run because the deposited signals still hold every IC. "Inside the brain" is
  inside the innermost surface of the head model the files name (standard_vol.mat), or at most 1 mm
  outside it, and for a pair of symmetric dipoles the first is used; both are the defaults of
  EEGLAB's eeg_dipselect.m. That surface leaves out many shallow dipoles 1 to 4 mm outside it, so
  `rejected_rv`, a variant of this module, applies the residual variance alone.
- Normalisation to zero mean and unit variance per channel over the whole recording (M2).
- ES: M4, with the readings of O2 (spectrum) and O3 (trials), linear power and dB.
- PLV: M5 and M6, with the filter readings of O4. Filters run on the continuous recording and the
  phase is cut into windows afterwards (Methods, Phase locking value: filter, Hilbert transform,
  "Then ... segmented into 20 s windows").
- Time course: M7, 2 s windows every 0.2 s (90% overlap).
- Density: EEGLAB's dipoledensity.m, method 'alldistance', a Gaussian of 20 mm standard deviation,
  a pair of symmetric dipoles counting one half each (O10).
- Named regions of Figure 3. The paper names no atlas labels. NAMED takes the AAL region of the same
  name for each; "superior frontal" is then the dorsolateral part only (codes 2101 and 2102).
  SUPERIOR_FRONTAL_WIDE, a variant, adds AAL's orbital and medial superior frontal regions.
- Checks that draw random numbers (chance levels, bootstrap, random removal of ICs) take a generator
  seeded from the claim they serve. No outcome is decided by them.
"""

from __future__ import annotations

import io
import json
import re
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from functools import lru_cache
from itertools import combinations

import h5py
import nibabel as nib
import numpy as np
import pandas as pd
import scipy.io
from scipy import fft, signal
from scipy.spatial import cKDTree
from scipy.stats import mannwhitneyu, zscore

DATASET_ID = "ds005048"
DATASET_VERSION = "1.0.1"
TASK = "task-40HzAuditoryEntrainment"
SUBJECTS = list(range(1, 36))
EXCLUDED = (6, 13)                       # Methods, Participants; Supplementary Table 1
INCLUDED = [s for s in SUBJECTS if s not in EXCLUDED]

FS = 250
STIM_S, REST_S = 40, 20                  # Methods, Entrainment session
FRONTAL = ["Fp1", "Fp2", "F3", "Fz", "F4"]      # Methods, Bipolar setup
PARIETAL = ["P3", "Pz", "P4", "O1", "O2"]
SETS = ["F2F", "F2P", "P2P"]
CLEANINGS = ["deposited", "rejected", "rejected_rv"]
RV_LIMIT = 0.15                          # O1 (a)
DEPTH_MM = 1.0                           # eeg_dipselect.m, depthThreshold

# O4: half width of the passband (Hz), design order (2 gives a 4th-order bandpass), direction.
FILTERS = {
    "a.i.w1": (0.5, 2, False),           # the main reading
    "a.ii.w1": (0.5, 2, True),
    "b.i.w1": (0.5, 1, False),
    "b.ii.w1": (0.5, 1, True),
    "a.i.w2": (0.25, 2, False),
}
MAIN_FILTER = "a.i.w1"
FREQS = np.arange(1, 45.01, 0.5)

BLOCK = 50                               # samples; the 0.2 s step of the 2 s windows
WIN_BLOCKS = 10                          # 2 s

FIELDTRIP = ("https://raw.githubusercontent.com/fieldtrip/fieldtrip/"
             "1dc3bf1d56f7641564e4dc2e9427fd2fd3140c80/template/atlas/")
DIPFIT = ("https://raw.githubusercontent.com/sccn/dipfit/"
          "11b264a49322bf1805d659d2415deb65dde39c80/standard_BEM/")


# ---------------------------------------------------------------- reading

def _open(request, tries=4):
    for k in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=120) as r:
                return r.read()
        except OSError:
            if k == tries - 1:
                raise


def listing(version=DATASET_VERSION):
    """{path: file record} of a snapshot; each record's urls[0] is pinned to that snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET_ID, version))
    request = urllib.request.Request("https://openneuro.org/crn/graphql",
                                     json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json", "User-Agent": "python"})
    files = json.loads(_open(request))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def read(files, path):
    return _open(files[path]["urls"][0])


def read_tsv(files, path):
    return pd.read_csv(io.BytesIO(read(files, path)), sep="\t")


def eeg_path(s, suffix):
    return f"sub-{s:02d}/eeg/sub-{s:02d}_{TASK}_{suffix}"


def _value(ds):
    v = ds[()]
    if ds.attrs.get("MATLAB_empty"):
        return "" if ds.attrs.get("MATLAB_class") == b"char" else np.array([])
    if ds.attrs.get("MATLAB_class") == b"char":
        return "".join(chr(c) for c in v.T.ravel())
    return v


def load_subject(files, s, samples=True):
    """The recording (unless samples is False) and the parts of its .set file the analysis uses."""
    x = (np.frombuffer(read(files, eeg_path(s, "eeg.fdt")), "<f4").reshape(-1, 19).T
         if samples else None)
    f = h5py.File(io.BytesIO(read(files, eeg_path(s, "eeg.set"))), "r")
    cells = lambda ds: [_value(f[r]) for r in ds[()].ravel()]
    model = f["dipfit/model"]
    # Settings of the preprocessing, taken from the EEGLAB history. Only these are kept: the
    # history also holds the authors' local file names, which are not needed here.
    history = _value(f["history"])
    return {
        "s": s, "x": x, "fs": float(f["srate"][0, 0]),
        "labels": cells(f["chanlocs/labels"]), "group_in_set": _value(f["group"]),
        "weights": f["icaweights"][()].T @ f["icasphere"][()].T, "winv": f["icawinv"][()].T,
        "rv": np.array([v.ravel()[0] for v in cells(model["rv"])]),
        "pos": [v.T.reshape(-1, 3) if v.shape[0] != 3 else v.T for v in cells(model["posxyz"])],
        "area_dk": cells(model["areadk"]),
        "event_sample": np.array([v.ravel()[0] for v in cells(f["event/latency"])]),
        "asr_cutoff": [float(v) for v in re.findall(r"'BurstCriterion',([\d.]+)", history)],
        "lowpass": [float(v) for v in re.findall(r"'hicutoff',([\d.]+)", history)],
        "subtracted_ics": "pop_subcomp" in history,
        "events": read_tsv(files, eeg_path(s, "events.tsv")),
    }


def load_all(files, subjects=SUBJECTS, samples=True, workers=8):
    with ThreadPoolExecutor(workers) as pool:
        return list(pool.map(lambda s: load_subject(files, s, samples), subjects))


def head_model():
    """Innermost surface of the BEM template the files name: vertices (mm, MNI) and triangles."""
    m = scipy.io.loadmat(io.BytesIO(_open(DIPFIT + "standard_vol.mat")), squeeze_me=True,
                         struct_as_record=False)["vol"]
    surface = min(m.bnd, key=lambda b: np.ptp(b.pnt, axis=0).prod())
    return np.asarray(surface.pnt, float), np.asarray(surface.tri, int) - 1


def inside(points, surface):
    """Whether each point is inside a closed surface, by the sum of the solid angles."""
    pnt, tri = surface
    out = []
    for p in np.atleast_2d(points):
        a, b, c = (pnt[tri[:, k]] - p for k in range(3))
        la, lb, lc = (np.linalg.norm(v, axis=1) for v in (a, b, c))
        num = np.einsum("ij,ij->i", a, np.cross(b, c))
        den = (la * lb * lc + np.einsum("ij,ij->i", a, b) * lc
               + np.einsum("ij,ij->i", b, c) * la + np.einsum("ij,ij->i", c, a) * lb)
        out.append(abs(2 * np.arctan2(num, den).sum()) > 2 * np.pi)
    return np.array(out)


def surface_distance(points, surface):
    """Distance (mm) of each point to the nearest of a dense set of points on the triangles."""
    pnt, tri = surface
    k = np.linspace(0, 1, 9)
    w = np.array([(a, b, 1 - a - b) for a in k for b in k if a + b <= 1 + 1e-9])
    dense = np.einsum("wk,tkd->wtd", w, pnt[tri]).reshape(-1, 3)
    return cKDTree(dense).query(np.atleast_2d(points))[0]


def atlases():
    """AAL (values and names) and the Yeo 7-network map, each as (array, inverse affine)."""
    aal = nib.Nifti1Image.from_bytes(_open(FIELDTRIP + "aal/ROI_MNI_V4.nii"))
    names = {int(c): n for _, n, c in
             (line.split("\t") for line in _open(FIELDTRIP + "aal/ROI_MNI_V4.txt").decode().splitlines()
              if line.strip())}
    yeo = nib.Nifti1Image.from_bytes(_open(
        FIELDTRIP + "yeo/Yeo2011_7Networks_MNI152_FreeSurferConformed1mm_LiberalMask_colin27.nii"))
    return aal, names, yeo


# ---------------------------------------------------------------- cleaning and intervals

def good_ics(rec, surface):
    """Which ICs each rejection rule keeps."""
    first = np.array([p[0] for p in rec["pos"]])
    inner = inside(first, surface) | (surface_distance(first, surface) <= DEPTH_MM)
    low = rec["rv"] < RV_LIMIT
    return {"rejected": low & inner, "rejected_rv": low, "inside": inner}


def cleaned(rec, cleaning, good):
    x = rec["x"].astype(float)
    if cleaning != "deposited":
        good = good[cleaning]
        x = rec["winv"][:, good] @ (rec["weights"][good] @ x)
    return zscore(x, axis=1)


def intervals(rec):
    """Start samples of the stimulus trials and of the full 20 s rests between them.

    Reading (b) of O5 adds the 20 s after the last trial "when recorded". The recordings end 5 s
    after the last trial, so no such interval exists and (b) is the same as (a).
    """
    e = rec["events"]
    start = (e.onset * FS).round().astype(int).to_numpy()
    stim = start[(e.value == 2) & (e.duration == STIM_S)]
    rest = start[(e.value == 1) & (e.duration == REST_S)]
    return stim, rest


# ---------------------------------------------------------------- spectra and entrainment score

ES_READINGS = [(o2, o3, scale) for o2 in "ab" for o3 in "ab" for scale in ("linear", "dB")]
MAIN_ES = ("a", "a", "linear")


def psd_intervals(x, starts, length_s, segment_s):
    """PSD of each interval (Hann taper, segments without overlap, averaged): (n, channels, freqs)."""
    n, seg = length_s * FS, segment_s * FS
    out = []
    for a in starts:
        f, p = signal.welch(x[:, a:a + n], FS, window="hann", nperseg=seg, noverlap=0,
                            detrend="constant")
        out.append(p)
    return f, np.array(out)


def es_from_psd(f, p):
    """z-score of the 40 Hz sample among the samples from 38 to 42 Hz (M4), over the last axis."""
    band = (f > 38 - 1e-6) & (f < 42 + 1e-6)
    z = zscore(p[..., band], axis=-1)
    return z[..., np.argmin(abs(f[band] - 40))]


def spectra(x, stim, rest):
    return {"a": {"stim": psd_intervals(x, stim, STIM_S, 20), "rest": psd_intervals(x, rest, REST_S, 20)},
            "b": {"stim": psd_intervals(x, stim, STIM_S, 40), "rest": psd_intervals(x, rest, REST_S, 20)}}


def entrainment(spec):
    """{(o2, o3, scale): {condition: ES per channel}}."""
    out = {}
    for o2, o3, scale in ES_READINGS:
        out[o2, o3, scale] = {}
        for cond, (f, p) in spec[o2].items():
            q = p if o3 == "a" else p.mean(0, keepdims=True)
            q = q if scale == "linear" else 10 * np.log10(q)
            out[o2, o3, scale][cond] = es_from_psd(f, q).mean(0)
    return out


# ---------------------------------------------------------------- phase locking

@lru_cache
def sites():
    """The 45 bipolar sites (Supplementary Table 2), and per set the pairs sharing no channel."""
    chans = FRONTAL + PARIETAL
    all_sites = list(combinations(chans, 2))
    kind = ["F2F" if b in FRONTAL else "P2P" if a in PARIETAL else "F2P" for a, b in all_sites]
    pairs = {k: np.array([(i, j) for i, j in combinations(range(45), 2)
                          if kind[i] == kind[j] == k and not set(all_sites[i]) & set(all_sites[j])])
             for k in SETS}
    return all_sites, kind, pairs


def site_phase_direct(x, labels, centre, reading):
    """Unit phase vectors of the 45 bipolar sites: Butterworth filter, then Hilbert transform.

    The plain form of `site_phase`, kept to check it.
    """
    half, order, both = FILTERS[reading]
    sos = signal.butter(order, [centre - half, centre + half], "bandpass", fs=FS, output="sos")
    ten = x[[labels.index(c) for c in FRONTAL + PARIETAL]]
    y = signal.sosfiltfilt(sos, ten, axis=1) if both else signal.sosfilt(sos, ten, axis=1)
    return _bipolar_phase(signal.hilbert(y, axis=1).astype(np.complex64))


def _bipolar_phase(h):
    names = FRONTAL + PARIETAL
    i, j = np.array([(names.index(a), names.index(b)) for a, b in sites()[0]]).T
    u = h[i] - h[j]                      # filter and Hilbert transform are linear
    return u / np.abs(u)


STEP = 5                                 # the spectrum uses every 5th sample of the phase (50 Hz)
PAD_S = 20                               # zeros after the recording, so that nothing wraps round


def transform(x, labels):
    """Fourier transform of the ten channels, computed once per recording for `site_phase`."""
    ten = x[[labels.index(c) for c in FRONTAL + PARIETAL]]
    n = STEP * fft.next_fast_len(-(-(x.shape[1] + PAD_S * FS) // STEP))
    return fft.rfft(ten, n, axis=1), n, x.shape[1]


def site_phase(spectrum, centre, reading, step=1):
    """As `site_phase_direct`, with the same filter and the Hilbert transform applied to the
    recording's Fourier transform in one step.

    All samples are kept with step 1. With step 5 every 5th sample is computed (exactly, by folding
    the Fourier transform), which is enough for the mean of a phase that varies within 1 Hz."""
    half, order, both = FILTERS[reading]
    sos = signal.butter(order, [centre - half, centre + half], "bandpass", fs=FS, output="sos")
    full, n, samples = spectrum
    gain = signal.sosfreqz(sos, fft.rfftfreq(n, 1 / FS), fs=FS)[1]
    if both:
        gain = np.abs(gain) ** 2
    one_sided = np.zeros((len(full), n), np.complex64)
    one_sided[:, :full.shape[1]] = 2 * full * gain          # negative frequencies stay zero
    if step > 1:
        one_sided = one_sided.reshape(len(full), step, n // step).mean(1)
    return _bipolar_phase(fft.ifft(one_sided, axis=1, overwrite_x=True)[:, :-(-samples // step)])


def _set_means(coherence):
    """Mean over a set's pairs of |coherence|, for coherence (..., 45, 45)."""
    _, _, pairs = sites()
    return np.stack([np.abs(coherence[..., pairs[k][:, 0], pairs[k][:, 1]]).mean(-1) for k in SETS], -1)


def plv20(u, starts, length_s, step=1):
    """PLV in 20 s windows, averaged over the pairs of each set and an interval's windows: (n, 3)."""
    n = 20 * FS // step
    out = []
    for a in np.asarray(starts) // step:
        w = [u[:, b:b + n] for b in range(a, a + length_s * FS // step, n)]
        out.append(np.mean([_set_means(v @ v.conj().T / n) for v in w], axis=0))
    return np.array(out)


def plv_course(u):
    """PLV in 2 s windows every 0.2 s, averaged over the pairs of each set: (windows, 3).

    Window k covers samples 50 k to 50 k + 499; it ends at 0.2 (k + 10) s.
    """
    n = u.shape[1] // BLOCK
    v = u[:, :n * BLOCK].reshape(45, n, BLOCK).transpose(1, 0, 2)
    blocks = (v @ v.conj().transpose(0, 2, 1)).astype(np.complex128)
    c = np.concatenate([np.zeros((1, 45, 45)), np.cumsum(blocks, 0)])
    return _set_means((c[WIN_BLOCKS:] - c[:-WIN_BLOCKS]) / (WIN_BLOCKS * BLOCK))


def course_times(n, stamp="end"):
    """Time (s) of each window of plv_course: its end (O6 a) or its centre (O6 b)."""
    return 0.2 * (np.arange(n) + WIN_BLOCKS) - (0 if stamp == "end" else 1.0)


def onset(k):
    """Onset (s) of stimulus trial k (from 0); checked against every events.tsv in the notebook."""
    return 5 + (STIM_S + REST_S) * k


def session_means(course, stamp="end", trials=6):
    """Mean of a time course within each of the first trials and the rests between them (M7, O7)."""
    t = course_times(len(course), stamp) - 1e-6
    mean = lambda a, b: course[(t >= a) & (t < b)].mean(0)
    stim = [mean(onset(k), onset(k) + STIM_S) for k in range(trials)]
    rest = [mean(onset(k) + STIM_S, onset(k + 1)) for k in range(trials - 1)]
    return np.array(stim), np.array(rest)


EPOCH = np.round(np.arange(-10, 60.01, 0.2), 1)      # s from stimulus onset; the paper draws to 50


def onset_locked(course, n_trials, stamp="end", trials=None):
    """Time course around stimulus onset, averaged over trials (all, or the first `trials`).

    A trial contributes where the epoch was recorded (O7): the first has 5 s before its onset and
    the last 5 s after its end.
    """
    t0 = course_times(len(course), stamp)[0]
    out = np.full((trials or n_trials, len(EPOCH), course.shape[1]), np.nan)
    for k in range(len(out)):
        i = np.round((onset(k) + EPOCH - t0) / 0.2).astype(int)
        ok = (i >= 0) & (i < len(course))
        out[k, ok] = course[i[ok]]
    return np.nanmean(out, axis=0)


def time_to_maximum(y, reading):
    """Seconds from onset to the maximum (fig4b-onset-latency, readings a and b); nan if none."""
    stim = np.nonzero((EPOCH > 0) & (EPOCH <= STIM_S))[0]
    if reading == "b":
        return EPOCH[stim[y[stim].argmax()]]
    level = y[(EPOCH >= 10) & (EPOCH <= STIM_S)].mean()
    peaks = [i for i in stim if y[i] >= y[i - 1] and y[i] >= y[i + 1] and y[i] >= level]
    return EPOCH[peaks[0]] if peaks else np.nan


def time_to_return(y, reading):
    """(undershoot?, s from stimulus end to the lowest point, s to the return) (fig4b-offset-decay)."""
    before = (EPOCH >= -8) & (EPOCH <= 0)            # windows lying wholly in the 10 s before onset
    initial = y[before].mean() if reading == "a" else y[np.argmin(np.abs(EPOCH))]
    after = np.nonzero(EPOCH > STIM_S)[0]
    low = after[y[after].argmin()]
    back = [i for i in after if i >= low and y[i] >= initial]
    return bool(y[low] < initial), EPOCH[low] - STIM_S, EPOCH[back[0]] - STIM_S if back else np.nan


def claim_seeds(claim):
    """The claim's seed (docs/protocol.md, step 3) and the four that show how much it matters."""
    seed = zlib.crc32(f"lahijanian-2024/{claim}".encode())
    return [seed + 1000 * k for k in range(5)]


def shifted_onset_locked(courses, n_trials, rng, draws):
    """Group mean onset-locked courses (draws, epoch, sets) when each participant's whole time course
    is rotated by a random amount first (window times at the end, all trials).

    The curves keep their own noise and smoothness but are no longer tied to the stimulus, so they show
    what the rules of Figure 4b give by chance. They still hold the responses to the stimulus, at the
    wrong times; `noise_onset_locked` takes those out."""
    t0 = course_times(1)[0]
    total = np.zeros((draws, len(EPOCH), 3))
    for course, n in zip(courses, n_trials):
        i = np.round((np.array([onset(k) for k in range(n)])[:, None] + EPOCH - t0) / 0.2).astype(int)
        ok = (i >= 0) & (i < len(course))
        for d, shift in enumerate(rng.integers(len(course), size=draws)):
            y = course[(i - shift) % len(course)]
            total[d] += (y * ok[..., None]).sum(0) / ok.sum(0)[:, None]
    return total / len(courses)


def noise_onset_locked(courses, n_trials, rng, draws):
    """As `shifted_onset_locked`, without the stimulus response those curves still hold.

    Each participant's mean course over the 60 s cycle is subtracted, and every trial is then read from
    a random place of its own. What is left is scaled by sqrt(n / (n - 1)), n being the number of
    trials, for the noise the subtraction also takes out. The recorded part of each trial is kept."""
    t0, cycle = course_times(1)[0], round((STIM_S + REST_S) / 0.2)
    total = np.zeros((draws, len(EPOCH), 3))
    for course, n in zip(courses, n_trials):
        phase = np.arange(len(course)) % cycle
        count = np.bincount(phase, minlength=cycle)
        mean = np.stack([np.bincount(phase, course[:, k], cycle) / count for k in range(3)], -1)
        left = (course - mean[phase]) * np.sqrt(n / (n - 1)) + course.mean(0)
        i = np.round((np.array([onset(k) for k in range(n)])[:, None] + EPOCH - t0) / 0.2).astype(int)
        ok = (i >= 0) & (i < len(course))
        for d, start in enumerate(rng.integers(len(course), size=(draws, n))):
            y = left[(start[:, None] + np.arange(len(EPOCH))) % len(course)]
            total[d] += (y * ok[..., None]).sum(0) / ok.sum(0)[:, None]
    return total / len(courses)


def bootstrap_means(y, rng, draws):
    """Means of y (participants, ...) over participants drawn with replacement: (draws, ...)."""
    weights = rng.multinomial(len(y), np.full(len(y), 1 / len(y)), size=draws) / len(y)
    return np.tensordot(weights, y, 1)


def ranksum_p(a, b):
    """Two-sided Wilcoxon rank-sum p over axis 0, as MATLAB's ranksum chooses its method: exact when
    the smaller group is under 10 and both together under 20, else normal with continuity correction."""
    exact = min(len(a), len(b)) < 10 and len(a) + len(b) < 20
    return mannwhitneyu(a, b, axis=0, method="exact" if exact else "asymptotic").pvalue


# ---------------------------------------------------------------- everything for one participant

def analyse(args):
    rec, good, with_spectrum = args
    stim, rest = intervals(rec)
    out = {"s": rec["s"], "n_stim": len(stim), "n_rest": len(rest), "good": good,
           "es": {}, "psd": {}, "plv": {}, "course": {}, "spectrum": {}}
    for cleaning in CLEANINGS:
        x = cleaned(rec, cleaning, good)
        spec, ten = spectra(x, stim, rest), transform(x, rec["labels"])
        out["es"][cleaning] = entrainment(spec)
        out["psd"][cleaning] = {}
        for o2 in "ab":
            for cond, (f, p) in spec[o2].items():
                keep = f <= 50
                out["psd"][cleaning][o2, cond] = (
                    f[keep], 10 * np.log10(p.mean((0, 1))[keep]), (10 * np.log10(p[..., keep])).mean((0, 1)))
        for reading in FILTERS:
            u = site_phase(ten, 40.0, reading)
            out["plv"][cleaning, reading] = {"stim": plv20(u, stim, STIM_S), "rest": plv20(u, rest, REST_S)}
            out["course"][cleaning, reading] = plv_course(u)
            # Every filter under both readings of O1; the variant `rejected_rv` with the main one.
            if with_spectrum and (cleaning != "rejected_rv" or reading == MAIN_FILTER):
                rows = []
                for f0 in FREQS:
                    u = site_phase(ten, f0, reading, STEP)
                    rows.append([plv20(u, stim, STIM_S, STEP).mean(0), plv20(u, rest, REST_S, STEP).mean(0)])
                out["spectrum"][cleaning, reading] = np.array(rows)      # (freqs, stim/rest, sets)
    act = rec["weights"] @ rec["x"].astype(float)
    es = entrainment(spectra(act, stim, rest))
    out["ic_er"] = {k: v["stim"] - v["rest"] for k, v in es.items()}
    return out


def random_removal(args):
    """40 Hz PLV (draws, stimulus/rest, sets), main filter, after subtracting as many ICs as `rejected`
    does, chosen at random: what the loss of rank alone does to the PLV."""
    rec, good, seeds = args
    stim, rest = intervals(rec)
    n, out = len(rec["rv"]), []
    for seed in seeds:
        keep = np.sort(np.random.default_rng([seed, rec["s"]]).permutation(n)[:good["rejected"].sum()])
        x = zscore(rec["winv"][:, keep] @ (rec["weights"][keep] @ rec["x"].astype(float)), axis=1)
        u = site_phase(transform(x, rec["labels"]), 40.0, MAIN_FILTER, STEP)
        out.append([plv20(u, stim, STIM_S, STEP).mean(0), plv20(u, rest, REST_S, STEP).mean(0)])
    return np.array(out)


def random_removal_all(recs, good, seeds, workers=4):
    with ProcessPoolExecutor(workers) as pool:
        return np.array(list(pool.map(random_removal, [(r, k, seeds) for r, k in zip(recs, good)])))


def analyse_all(recs, good, with_spectrum=True, workers=4):
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(analyse, [(r, g, with_spectrum) for r, g in zip(recs, good)]))


# ---------------------------------------------------------------- sources

# AAL codes (ROI_MNI_V4.txt): the hundreds group the lobes, and the six regions the paper names.
LOBES = {2: "frontal", 3: "insula", 4: "limbic", 5: "occipital", 6: "parietal", 7: "subcortical",
         8: "temporal", 9: "cerebellum"}
NAMED = {"superior parietal": (6101, 6102), "inferior parietal": (6201, 6202),
         "precuneus": (6301, 6302), "supramarginal": (6211, 6212),
         "superior frontal": (2101, 2102), "superior temporal": (8111, 8112)}
SUPERIOR_FRONTAL_WIDE = (2101, 2102, 2111, 2112, 2601, 2602, 2611, 2612)
NOT_CORTEX = (4101, 4102, 4201, 4202)    # hippocampus and amygdala; also codes 7xxx and 9xxx


def labelled_points(image, every=1):
    """Coordinates (mm) and labels of an atlas image's non-zero voxels."""
    data = np.asarray(image.dataobj)
    ijk = np.argwhere(data > 0)[::every]
    return nib.affines.apply_affine(image.affine, ijk), data[tuple(ijk.T)].astype(int)


def select_sources(recs, results, reading, rule, keep):
    """Dipoles and weights of the most responsive ICs (O9 a, b, c).

    `keep` is a rejection rule of `good_ics`, or None for all ICs. A pair of symmetric dipoles
    counts one half each. In b an IC with a negative ER has weight 0, as a density cannot be negative.
    """
    dip, weight, owner = [], [], []
    for rec, res in zip(recs, results):
        er = res["ic_er"][reading]
        ics = np.arange(len(er)) if keep is None else np.nonzero(res["good"][keep])[0]
        if rule == "a":
            ics = ics[[er[ics].argmax()]]
        elif rule == "c":
            ics = ics[er[ics] >= 1]
        for i in ics:
            w = max(er[i], 0) if rule == "b" else 1.0
            for p in rec["pos"][i]:
                dip.append(p)
                weight.append(w / len(rec["pos"][i]))
                owner.append((rec["s"], i))
    return np.array(dip), np.array(weight), owner


def source_profile(recs, vox, region, net_vox, net):
    """One row per IC (index: participant, IC): its weight in each lobe, in the parietal lobe without
    the postcentral gyrus and paracentral lobule, and its mean density in each part of the brain.

    Densities add up over ICs, so any selection's densities are weighted sums of these rows."""
    cortex = ((region < 7000) | (region // 1000 == 8)) & ~np.isin(region, NOT_CORTEX)
    six, wide = np.isin(region, sum(NAMED.values(), ())), np.isin(region, SUPERIOR_FRONTAL_WIDE)
    parts = {"six": six, "rest": cortex & ~six, "cortex": cortex, "wide": wide, "six+wide": six | wide,
             "rest-wide": cortex & ~(six | wide), **{k: np.isin(region, c) for k, c in NAMED.items()}}
    nets = {"dmn": net == 7, "other": net < 7}
    nearest, rows = cKDTree(vox), {}
    for rec in recs:
        for i, p in enumerate(rec["pos"]):
            w = np.full(len(p), 1 / len(p))
            d, dn, at = density(vox, p, w), density(net_vox, p, w), region[nearest.query(p)[1]]
            rows[rec["s"], i] = {
                **{k: d[v].mean() for k, v in parts.items()}, **{k: dn[v].mean() for k, v in nets.items()},
                **{f"lobe {n}": w[at // 1000 == k].sum() for k, n in LOBES.items()},
                "strict parietal": w[(at // 1000 == 6) & ~np.isin(at, (6001, 6002, 6401, 6402))].sum()}
    return pd.DataFrame.from_dict(rows, orient="index")


def density(points, dipoles, weights, sd=20.0):
    """Gaussian-weighted sum over dipoles at each point (dipoledensity.m, 'alldistance')."""
    out = np.zeros(len(points))
    for d, w in zip(dipoles, weights):
        out += w * np.exp(-((points - d) ** 2).sum(1) / (2 * sd ** 2))
    return out
