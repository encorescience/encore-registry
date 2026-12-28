"""Loading and heart rate variability (HRV) measures for SPARC:406 (Ali et al. 2023).

Where each parameter comes from:

- "script" is the authors' MATLAB code deposited in the dataset, files/code/HRV_Heal_Study.m. It
  gives the detrending (6th order polynomial), the low-pass filter (lowpass(x, 4, Fs)), the peak
  finder (findpeaks, minimum distance 200 samples), the RR limits (400 to 1400 ms), the SI (mode of
  the RR intervals, 50 ms histogram from 0.5 s, range), SD1, SD2, RMSSD and RSA (log of HF power).
- "paper" is Ali et al. 2023, Table 1 and Methods 2.3 and 2.4: the bands of HF and LF, SDSD, pNN50,
  SDNN, SDNN Index, HFn, LFn and LF/HF, and the choice between paired t-test and Wilcoxon test.
- Assumptions, because neither fixes them: the peak threshold (half of the recording's own R peak
  height; the script has a fixed 0.2, above the R peaks of many files, with a comment that marks it
  as a setting), the artifact rule of `clean`, and the spectral estimator for HF and LF (`spectrum`).
"""
import base64
import io
import json
import re
from concurrent.futures import ThreadPoolExecutor

import cv2
import fsspec
import numpy as np
import pymupdf
import scipy.io.wavfile
import scipy.signal as ss
import scipy.stats as st
from scipy.interpolate import PchipInterpolator

BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/406/"
MANIFEST = BUCKET + "manifest.json?versionId=SiM6WRUSDv2JV2hwoRPYXjmLxurVSPAi"  # version 1
FS = 500  # Hz, checked against every wav header in `load_ecg`

PARAMS = ["SI", "RMSSD", "SDSD", "pNN50", "SDNN", "SDNNI", "HF", "HFn", "RSA", "SD1", "LF", "LFn",
          "SD2", "LF/HF", "SD2/SD1"]
PARA = ["RMSSD", "SDSD", "pNN50", "SDNN", "SDNNI", "HF", "HFn", "RSA", "SD1"]
FREQ = ["HF", "HFn", "RSA", "LF", "LFn", "LF/HF"]


# ---------------------------------------------------------------- files

def manifest():
    with fsspec.open(MANIFEST, block_size=2**20) as f:
        return {x["path"]: x for x in json.load(f)["files"]}


class Archive:
    """Reads files of the pinned version into memory and keeps their SHA-256 from the manifest."""

    def __init__(self):
        self.files = manifest()
        self.sha = {}

    def read(self, path):
        x = self.files[path]
        self.sha[path] = base64.b64decode(x["sha256"]).hex()
        with fsspec.open(f"{BUCKET}{path}?versionId={x['s3VersionId']}", block_size=2**20) as f:
            return f.read()

    def map(self, fun, items, workers=4):
        with ThreadPoolExecutor(workers) as ex:
            return list(ex.map(fun, items))

    def find(self, pattern):
        """{(subject, visit letter): [paths]} for files of perf- folders matching a pattern."""
        out = {}
        for p in sorted(self.files):
            m = re.match(r"files/primary/sub-(\d+)/perf-\1-(\w)/(.*)$", p)
            if m and re.search(pattern, m[3]):
                out.setdefault((int(m[1]), m[2]), []).append(p)
        return out

    def ecg_files(self, k):
        """ECG recordings: k = 1 baseline, k = 2 first distension. The names are as in the case
        report forms (01-A-1, 01-A-2). A few lack the .wav ending or are in two parts."""
        return {key: [p for p in v if "Copy" not in p]
                for key, v in self.find(rf"-{k}[AB]?(_92221)?\.(wav|1|2)$").items()}


def load_ecg(ar, path):
    fs, y = scipy.io.wavfile.read(io.BytesIO(ar.read(path)))
    assert fs == FS and y.dtype == np.int16
    return y / 32768.0  # as MATLAB audioread


# ---------------------------------------------------------------- RR intervals

def lab_filter(y):
    """Script: subtract a 6th order polynomial, then MATLAB lowpass(x, 4, Fs). That function's
    default steepness (0.85) gives a transition from 4 to 40.9 Hz with 60 dB, so QRS stays."""
    x = np.arange(1, len(y) + 1.0)
    x = (x - x.mean()) / x.std(ddof=1)
    r = y - np.polyval(np.polyfit(x, y, 6), x)
    w = 0.15 * (FS / 2 - 4)
    n, beta = ss.kaiserord(60, w / (FS / 2))
    n += (n + 1) % 2
    h = ss.firwin(n, 4 + w / 2, window=("kaiser", beta), fs=FS)
    return np.convolve(r, h, "same")


def r_height(f):
    """Height of the R peaks: median of the maxima of 2 s windows."""
    return np.median([f[i:i + 1000].max() for i in range(0, len(f) - 999, 1000)])


def peaks(f, mode="adaptive"):
    """R peaks (samples). adaptive: threshold at half the R height. script: the deposited values
    (0.2, and values above 0.4 set to 0). clipped: values above 0.55 of the R height set to 0, about
    what the deposited RD_A.mat shows for 01-A-2.wav (a diagnostic, not a reading of the paper)."""
    a = r_height(f)
    if mode == "script":
        f, th = np.where(f > 0.4, 0, f), 0.2
    elif mode == "clipped":
        f, th = np.where(f > 0.55 * a, 0, f), 0.35 * a
    else:
        th = 0.5 * a
    return ss.find_peaks(f, height=th, distance=200)[0]


def median_beat(y, pk):
    """The median beat, from 300 ms before to 500 ms after the R peaks `pk`, of the ECG between 0.5 and 40 Hz.
    Used to compare recordings of two patients; the band is a standard choice and enters no HRV value."""
    y = ss.sosfiltfilt(ss.butter(2, [0.5, 40], "band", fs=FS, output="sos"), y)
    return np.median([y[i - 150:i + 250] for i in pk if i >= 150 and i + 250 <= len(y)], axis=0)


def intervals(parts, limits=True):
    """RR intervals (ms) and the time of each (ms, end of interval in the recording); a recording
    in two parts is joined without the interval between them. Script: 400 to 1400 ms are kept."""
    rr, t, off = [], [], 0
    for pk, n in parts:
        rr.append(np.diff(pk) * 1000 / FS)
        t.append(pk[1:] * 1000 / FS + off)
        off += n * 1000 / FS
    rr, t = np.concatenate(rr), np.concatenate(t)
    ok = (rr >= 400) & (rr <= 1400) if limits else np.ones(len(rr), bool)
    return rr[ok], t[ok]


def clean(rr, t, tol=0.3):
    """Artifact removal (assumption): drop intervals more than `tol` from the median of 11."""
    med = np.array([np.median(rr[max(0, i - 5):i + 6]) for i in range(len(rr))])
    ok = np.abs(rr - med) <= tol * med
    return rr[ok], t[ok]


# ---------------------------------------------------------------- HRV

def band(f, p, lo, hi):
    k = (f >= lo) & (f <= hi)
    return np.trapezoid(p[k], f[k])


def spectrum(rr):
    """HF and LF power (ms2) in the paper's bands. Assumption: resampled at 4 Hz, mean removed,
    Welch with Hann windows of 256 s (or the whole record when shorter)."""
    t = np.cumsum(rr)
    y = PchipInterpolator(t, rr)(np.arange(t[0], t[-1], 250.0))
    f, p = ss.welch(y - y.mean(), 4, "hann", min(1024, len(y)))
    return band(f, p, 0.15, 0.4), band(f, p, 0.04, 0.15)


def script_spectrum(rr):
    """HF and LF as the script has them: a 272 ms grid labelled 10 Hz, Hamming periodogram, bands
    0.14 to 0.5 and 0.04 to 0.14. The label is wrong (272 ms is 3.68 Hz), so its bands are at 0.37
    times their nominal frequencies."""
    t = np.cumsum(rr)
    t = t - t[0] + rr[0]
    x = np.arange(1, t[-1], 272.0)
    y = PchipInterpolator(t, rr, extrapolate=True)(x)
    f, p = ss.periodogram(y, 10, "hamming", detrend=False)
    return band(f, p, 0.14, 0.5), band(f, p, 0.04, 0.14)


def sympathetic_index(rr, width=0.05):
    """Script: AMo% / (2 Mo MxDMn), Mo the most frequent RR value (s), bins from 0.5 s."""
    r = np.round(rr / 1000, 6)
    u, c = np.unique(r, return_counts=True)
    h = np.histogram(r, np.arange(0.5, 1.8 + 1e-9, width))[0]
    return 100 * h.max() / len(r) / (2 * u[c.argmax()] * np.ptp(r))


def sdnn_index(rr, t, remainder=False):
    """Mean SD of 5 min segments. Full segments only, or the remainder too. A record shorter than
    5 min counts as one segment (assumption, to keep the patient)."""
    k = ((t - t[0] + rr[0]) // 300000).astype(int)
    n = int((t[-1] - t[0] + rr[0]) // 300000)
    last = k.max() if remainder or n == 0 else n - 1
    return np.mean([rr[k == i].std(ddof=1) for i in range(last + 1) if (k == i).sum() > 30])


def measures(rr, t, width=0.05, spectral="dB", remainder=False, adjacent=False):
    """The 15 parameters of the paper's Table 1. As in the script, successive differences are taken
    between the intervals that are kept, also across a removed one. adjacent=True uses only pairs of
    intervals that follow each other in the recording (a variant)."""
    ok = np.abs(np.diff(t) - rr[1:]) < 1 if adjacent else np.ones(len(rr) - 1, bool)
    d = np.diff(rr)[ok]
    o = {"SI": sympathetic_index(rr, width), "RMSSD": np.sqrt(np.mean(d**2)),
         "SDSD": d.std(ddof=1), "pNN50": 100 * np.mean(np.abs(d) > 50), "SDNN": rr.std(ddof=1),
         "SDNNI": sdnn_index(rr, t, remainder), "SD1": d.std(ddof=1) / np.sqrt(2),
         "SD2": (rr[:-1] + rr[1:])[ok].std(ddof=1) / np.sqrt(2)}
    hf, lf = script_spectrum(rr) if spectral.startswith("script") else spectrum(rr)
    o["RSA"] = np.log(script_spectrum(rr)[0])
    if spectral.endswith("dB"):
        hf, lf = 10 * np.log10(hf), 10 * np.log10(lf)
    o.update({"HF": hf, "LF": lf, "HFn": hf / (hf + lf), "LFn": lf / (hf + lf), "LF/HF": lf / hf,
              "SD2/SD1": o["SD2"] / o["SD1"]})
    return {p: o[p] for p in PARAMS}


# ---------------------------------------------------------------- statistics

def paired_test(b, r, normality="each"):
    """Methods 2.4. Normality by Shapiro-Wilk at 0.05: (a) each condition, (b) the differences."""
    b, r = np.asarray(b, float), np.asarray(r, float)
    groups = [b, r] if normality == "each" else [r - b]
    if min(st.shapiro(g).pvalue for g in groups) >= 0.05:
        return "t-test", st.ttest_rel(b, r).pvalue
    return "Wilcoxon", st.wilcoxon(b, r).pvalue


def visits_test(groups, normality="each"):
    """Methods 2.4: one-way ANOVA, or Kruskal-Wallis when not normal."""
    check = groups if normality == "each" else [np.concatenate(groups)]
    if min(st.shapiro(g).pvalue for g in check) >= 0.05:
        return "ANOVA", st.f_oneway(*groups).pvalue
    return "Kruskal-Wallis", st.kruskal(*groups).pvalue


# ---------------------------------------------------------------- barostat

def barostat(ar, paths):
    """The first distension of a visit from the barostat's .dat log. The log has one row a second,
    a stage number (odd: inflation to 5 mmHg x (stage + 1) / 2, even: deflation) and the pressure.
    Restarts within 10 min of the previous run's last inflation belong to the same distension."""
    runs = []
    for p in paths:
        for line in ar.read(p).decode("latin1").splitlines():
            if line.startswith("~Index"):
                runs.append([])
            elif re.match(r"\d+,", line) and runs:
                c = [x.strip() for x in line.split(",", 11)]
                h, m, s = map(int, c[1].split(":"))
                if int(c[9]) < 100:
                    runs[-1].append((h * 3600 + m * 60 + s, float(c[2]), int(c[9])))
    runs = sorted([np.array(r) for r in runs if len(r) > 1], key=lambda r: r[0, 0])
    first = [runs[0]]
    for r in runs[1:]:
        last = first[-1][first[-1][:, 1] > 3]  # the log may run on after the last deflation
        if r[0, 0] - (last if len(last) else first[-1])[-1, 0] > 600:
            break
        first.append(r)
    x = np.vstack(first)
    begun = [k for k in range(1, 24, 2) if (x[:, 2] == k).sum() >= 3]
    done = [k for k in begun if (x[:, 2] == k).sum() >= 25]
    t0 = x[x[:, 2] >= 1][0, 0]
    end = x[x[:, 2] == max(begun)]
    t1 = min(end[-1, 0], end[0, 0] + 30)  # the log may run on
    return {"completed": 5 * (max(done) + 1) / 2, "begun": 5 * (max(begun) + 1) / 2,
            "minutes": (t1 - t0) / 60, "runs": len(first), "start": t0}


# ---------------------------------------------------------------- pain worksheets

ROWS = {1: [228, 287, 340, 393, 446, 499, 551, 604, 657, 710], 2: [153, 206]}  # y of the scales
UNIT = 51.4  # pixels between two scale marks at 100 dpi


def worksheet_pages(ar, path):
    """Pages 2 and 3 of a scanned participant worksheet, 100 dpi, landscape."""
    out = []
    for page in list(pymupdf.open(stream=ar.read(path), filetype="pdf"))[1:3]:
        x = page.get_pixmap(dpi=100, colorspace=pymupdf.csGRAY)
        a = np.frombuffer(x.samples, np.uint8).reshape(x.height, x.stride)[:, :x.width].copy()
        out.append(cv2.rotate(a, cv2.ROTATE_90_COUNTERCLOCKWISE) if a.shape[0] > a.shape[1] else a)
    return out


def form_crop(ar, path, page, top, bottom, dpi=80):
    """A strip of a scanned case report form, between two heights given as fractions of the page.
    Used for the parts with times and file names, which hold no names of persons."""
    x = list(pymupdf.open(stream=ar.read(path), filetype="pdf"))[page].get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
    a = np.frombuffer(x.samples, np.uint8).reshape(x.height, x.stride)[:, :x.width]
    return a[int(top * len(a)):int(bottom * len(a))]


def register(a, ref):
    """Aligns a scan with a reference scan of the same form (affine; ORB, then ECC)."""
    orb = cv2.ORB_create(4000)
    ka, da = orb.detectAndCompute(a, None)
    kr, dr = orb.detectAndCompute(ref, None)
    m = [x for x in cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True).match(da, dr)
         if x.distance < 60 and np.hypot(*np.subtract(ka[x.queryIdx].pt, kr[x.trainIdx].pt)) < 120]
    w, _ = cv2.estimateAffine2D(np.float32([ka[x.queryIdx].pt for x in m]),
                                np.float32([kr[x.trainIdx].pt for x in m]), ransacReprojThreshold=3)
    w = cv2.invertAffineTransform(w).astype(np.float32)

    def soft(z):
        return cv2.GaussianBlur(255 - z, (0, 0), 2)
    _, w = cv2.findTransformECC(soft(ref), soft(a), w, cv2.MOTION_AFFINE, (3, 200, 1e-6), None, 5)
    return cv2.warpAffine(a, w, ref.shape[::-1], flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                          borderValue=255)


def read_marks(page, template, number):
    """Scores marked on the 0 to 10 scales of a page: {row: [(score, ink, fill), ...]}, the answer
    first. Ink is what the page has and the empty form (the median of all scans) lacks. Each mark
    goes to the row its centre is nearest to. The answer is the mark with most ink, unless that one
    is scribbled over (it fills more than 0.16 of its box, and the next mark less)."""
    form = cv2.dilate((template < 170).astype(np.uint8), np.ones((4, 4), np.uint8))
    ink = ((page < 150) & (form == 0)).astype(np.uint8)
    y0, y1 = ROWS[number][0] - 24, ROWS[number][-1] + 29
    ink = ink[y0:y1, 195:760]
    n, lab, _, _ = cv2.connectedComponentsWithStats(cv2.dilate(ink, np.ones((5, 5), np.uint8)))
    rows = {}
    for j in range(1, n):
        y, x = np.where((lab == j) & (ink > 0))
        if len(x) < 10:
            continue
        r = int(np.argmin(np.abs(np.array(ROWS[number]) + 6 - (np.median(y) + y0))))
        x_zero = 217 + (0.25 * r if number == 1 else 1)
        rows.setdefault(r, []).append((((x + 195 - x_zero) / UNIT), y))
    out = {}
    for r, marks in rows.items():
        groups = []
        for x, y in sorted(marks, key=lambda m: np.median(m[0])):
            if groups and np.median(x) - np.median(groups[-1][0]) < 0.75:
                groups[-1] = tuple(np.concatenate(z) for z in zip(groups[-1], (x, y)))
            else:
                groups.append((x, y))
        g = []
        for x, y in groups:
            lo, hi = np.percentile(x, [2, 98])
            fill = len(x) / (np.ptp(x) * UNIT + 1) / (np.ptp(y) + 1)
            g.append((float(np.clip((lo + hi) / 2, 0, 10)), len(x), float(fill)))
        g.sort(key=lambda m: -m[1])
        g = [m for m in g if m[1] >= 0.12 * g[0][1]]
        if len(g) > 1 and g[0][2] > 0.16 and g[1][2] < 0.8 * g[0][2]:
            g = g[1:] + g[:1]
        out[r] = g
    return out
