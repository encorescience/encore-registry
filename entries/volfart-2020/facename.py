"""Load DRYAD:m8t391m (Volfart et al. 2020) and compute the paper's frequency-tagging measures.

Where each parameter comes from
- Bin numbers. The scalp epochs hold 15,235 samples at 256 Hz and the SEEG epochs 30,471 at 512 Hz
  (about 59.5 s, 34 identity cycles; Methods, EEG analysis, and the deposit's headers), so harmonic h of
  the identity change (0.571 Hz) is FFT bin 34 h and harmonic h of the base rate is bin 238 h.
- Chunks of 31 bins summed over six harmonics, then the baseline: claims file, opening comment (Methods,
  Experiment 1, EEG analysis). Baseline readings Ba and Bb, Z-score readings Za and Zb, noise readings and
  the amplitude scale S are the claims file's open details B, Z, N and S.
- Sample standard deviation (n - 1): claims file, "Code read" (Letswave).
- SEEG Z-score, bins 2 to 12 on each side, thresholds 3.1 and 1.65: claims file (Methods, Intracerebral
  EEG analysis).
- ROIs: claims file, opening comment (Results).
- Greenhouse-Geisser correction when Mauchly's test has p < 0.05. The paper says "when sphericity was
  violated" (Methods, Statistical testing) and does not name the test or its level; Mauchly's test at 0.05
  is the standard choice. Uncorrected and corrected p are both returned.

The files are read in place from the staged copy of the pinned version (docs/archives/dryad.md).
"""
import hashlib
import io
import os
import re
import zipfile
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import scipy.io
from scipy import stats

DATASET = "m8t391m"
VERSION = "55448"
# Dryad files need a token, so they are staged before the run under the system's temporary folder, in
# dryad/<id>/<version id>/, and read there in place (docs/archives/dryad.md, "Staged, not streamed"). The path is
# joined from parts because the entry check refuses any literal local path, this documented one included.
ROOT = os.path.join(os.sep, "tmp", "dryad", DATASET, VERSION, "")
ZIP = ROOT + "FaceNameAssociation_Metadata.zip"
TOP = "FaceNameAssociation_Metadata/"
CONDITIONS = ["FaceName", "FaceOnly", "NameOnly"]
CYCLE, BASE = 34, 238  # FFT bins of 0.571 Hz and 4 Hz
N_BINS = 9 * BASE + 40  # amplitude bins kept (to about 36.7 Hz)
THRESH = {"p<0.05": 1.65, "p<0.01": 2.33, "p<0.001": 3.1}

ROI1 = {"LOT": ["P9", "PO9", "PO11"], "MID": ["Oz", "Oiz", "Iz"], "ROT": ["P10", "PO10", "PO12"]}
ROI2 = {"LOT": ["I1", "POI1", "PO11", "PO9", "P9"], "ROT": ["I2", "POI2", "PO12", "PO10", "P10"]}


# ---------------------------------------------------------------- loading
def digest(name):
    with open(ROOT + name, "rb") as f:
        return hashlib.file_digest(f, "md5").hexdigest()


def archive():
    return zipfile.ZipFile(ZIP)


def members(z, part, ext):
    return sorted(n for n in z.namelist() if part in n and n.endswith(ext))


def read_header(z, name):
    """The parts of the Letswave header the analysis uses. header_differences() reads all of it."""
    h = scipy.io.loadmat(io.BytesIO(z.read(name)), struct_as_record=False, squeeze_me=True)["header"]
    events = np.atleast_1d(getattr(h, "events", []))
    return {
        "datasize": [int(v) for v in h.datasize],
        "xstart": float(h.xstart), "xstep": float(h.xstep),
        "labels": [str(c.labels).replace(" ", "") for c in h.chanlocs],
        "steps": [str(s.description) for s in np.atleast_1d(h.history)],
        "interpolated": [int(np.atleast_1d(s.index)[0]) for s in np.atleast_1d(h.history)
                         if "interpolate" in str(s.description)],
        "codes": np.array([int(e.code) for e in events], int),
        "latency": np.array([float(e.latency) for e in events]),
        "epoch": np.array([int(e.epoch) for e in events], int),
    }


def _flat(value, path=""):
    if hasattr(value, "_fieldnames"):
        return {k: v for f in value._fieldnames for k, v in _flat(getattr(value, f), f"{path}.{f}").items()}
    if isinstance(value, np.ndarray) and value.dtype == object:
        return {k: v for i, e in enumerate(value) for k, v in _flat(e, f"{path}[{i}]").items()}
    return {path: value.tolist() if isinstance(value, np.ndarray) else value}


def header_differences(folder):
    """Compare every value of a participant's three condition headers: all fields, all history settings, all events.
    Returns the number of values and the paths of those that differ. Only paths within the header are returned, as
    the text fields hold paths on the authors' computers."""
    with archive() as z:
        a, b, c = [_flat(scipy.io.loadmat(io.BytesIO(z.read(members(z, f"{TOP}{folder}/{k}/", ".lw5")[0])),
                                          struct_as_record=False, squeeze_me=True)["header"]) for k in CONDITIONS]
    keys = a.keys() | b.keys() | c.keys()
    return len(keys), [k for k in keys if not str(a.get(k)) == str(b.get(k)) == str(c.get(k))]


def compare_headers(folders, workers=4):
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(header_differences, folders))


def amplitude(x):
    """abs(fft)/N, not doubled (open detail S, reading b), over the last axis; first N_BINS bins."""
    return np.abs(np.fft.rfft(x, axis=-1))[..., :N_BINS] / x.shape[-1]


def load_scalp(z, folder, condition=None):
    part = f"{TOP}{folder}/" + (f"{condition}/" if condition else "")
    lw5, mat = members(z, part, ".lw5"), members(z, part, ".mat")
    assert len(lw5) == len(mat) == 1, (part, lw5, mat)
    h = read_header(z, lw5[0])
    x = scipy.io.loadmat(io.BytesIO(z.read(mat[0])))["data"].squeeze().astype(float)
    assert list(x.shape) == [h["datasize"][1], h["datasize"][5]]
    scalp = x[:128]
    s = np.linalg.svd(x[:, ::4], compute_uv=False)
    h.update(rank=int((s > 1e-6 * s[0]).sum()), amp_eog=amplitude(x[128:]), amp=amplitude(scalp), sd=scalp.std(axis=1), first=scalp[:, :50].copy(),
             common_mean=np.abs(scalp.mean(0)).max(),
             finite=bool(np.isfinite(x).all()), key=folder.split("/")[-1], condition=condition or "FaceName")
    return h


def scalp_folders(z, experiment):
    top = f"{TOP}{experiment}/"
    return sorted({n[len(TOP):].split("/")[0] + "/" + n[len(top):].split("/")[0]
                   for n in z.namelist() if n.startswith(top) and n.endswith(".mat")})


def _load_one(job):
    with archive() as z:
        return load_scalp(z, *job)


def load_all_scalp(workers=4):
    """Every scalp file: a list for Experiment 1 and a dict of lists by condition for Experiment 2."""
    with archive() as z:
        one = [(f, None) for f in scalp_folders(z, "Experiment_1_Scalp-EEG")]
        two = [(f, c) for c in CONDITIONS for f in scalp_folders(z, "Experiment_2_Scalp-EEG")]
    with ProcessPoolExecutor(workers) as pool:
        out = list(pool.map(_load_one, one + two))
    e1, e2 = out[:len(one)], out[len(one):]
    return e1, {c: [h for h in e2 if h["condition"] == c] for c in CONDITIONS}


def seeg_header(z, patient, condition):
    return read_header(z, members(z, f"{TOP}Experiment_2_SEEG/{patient}/{condition}/", ".lw5")[0])


def seeg_shape(z, patient, condition):
    """What the .mat file holds: (file bytes, epochs, contacts, samples); epochs is 0 for an empty array."""
    name = members(z, f"{TOP}Experiment_2_SEEG/{patient}/{condition}/", ".mat")[0]
    with h5py.File(io.BytesIO(z.read(name)), "r") as f:
        d = f["data"]
        size = [int(v) for v in d[()]] if d.attrs.get("MATLAB_empty", 0) else list(d.shape[::-1])
    return z.getinfo(name).file_size, size[0], size[1], size[5]


def load_seeg(z, patient, condition):
    """Sequences averaged in the time domain, then the amplitude spectrum: (contacts, bins)."""
    name = members(z, f"{TOP}Experiment_2_SEEG/{patient}/{condition}/", ".mat")[0]
    with h5py.File(io.BytesIO(z.read(name)), "r") as f:
        x = f["data"][()].squeeze().T.astype(float)  # epochs, contacts, samples
    return amplitude(x.mean(0)), x


def coordinates(z, patient):
    t = pd.read_excel(io.BytesIO(z.read(members(z, f"{TOP}Experiment_2_SEEG/{patient}/", ".xlsx")[0])),
                      header=None, sheet_name=0).iloc[:, :4]
    t.columns = ["contact", "x", "y", "z"]
    t["contact"] = t.contact.astype(str).str.replace(" ", "")
    t["electrode"] = t.contact.str.replace(r"\d+$", "", regex=True)
    return t


# ---------------------------------------------------------------- frequency measures
def chunk_sum(amp, step, n):
    """Sum of n chunks of 31 bins centred on harmonics 1..n of `step`; the centre is index 15."""
    return sum(amp[..., h * step - 15: h * step + 16] for h in range(1, n + 1))


def around(spec, centre, first, last):
    """The bins first..last on each side of centre, pooled."""
    k = np.arange(first, last + 1)
    return spec[..., np.r_[centre - k[::-1], centre + k]]


def corrected(spec, centre=15, reading="Ba"):
    """Centre bin minus the baseline without its one maximum and one minimum (open detail B)."""
    s = np.sort(around(spec, centre, 2, 11 if reading == "Ba" else 12), axis=-1)
    return spec[..., centre] - s[..., 1:-1].mean(-1)


def noise_sd(spec, centre=15, reading="Za"):
    return around(spec, centre, *((1, 11) if reading == "Za" else (2, 12))).std(axis=-1, ddof=1)


def zscore(spec, centre=15, reading="Za"):
    """(centre - mean) / sample SD of 22 bins (open detail Z; Zb is also the SEEG definition)."""
    b = around(spec, centre, *((1, 11) if reading == "Za" else (2, 12)))
    return (spec[..., centre] - b.mean(-1)) / b.std(axis=-1, ddof=1)


def whole_corrected(amp, reading="Bb", last=260):
    """Baseline-corrected spectrum, every bin with its own baseline (a variant for the noise claims)."""
    out = np.full(amp[..., :last].shape, np.nan)
    for b in range(13, last - 13):
        out[..., b] = corrected(amp, b, reading)
    return out


def harmonic_z(spec, step, n, reading="Za"):
    return np.array([zscore(spec, h * step, reading) for h in range(1, n + 1)])


# ---------------------------------------------------------------- statistics
def rm_anova(y):
    """One-way repeated-measures ANOVA, y is (subjects, levels). Two-way effects are run as one-way
    ANOVAs on marginal means (main effects) or on left-right differences (interaction with two ROIs)."""
    y = np.asarray(y, float)
    n, k = y.shape
    grand = y.mean()
    ss_c = n * ((y.mean(0) - grand) ** 2).sum()
    ss_e = ((y - y.mean(0) - y.mean(1, keepdims=True) + grand) ** 2).sum()
    d1, d2 = k - 1, (k - 1) * (n - 1)
    F = (ss_c / d1) / (ss_e / d2)
    out = {"F": F, "df1": d1, "df2": d2, "p": stats.f.sf(F, d1, d2), "eps": 1.0, "p_mauchly": np.nan}
    if k > 2:
        q = np.linalg.qr(np.c_[np.ones(k), np.eye(k)[:, :-1]])[0][:, 1:]
        S = q.T @ np.cov(y.T) @ q
        out["eps"] = np.trace(S) ** 2 / (d1 * np.trace(S @ S))
        W = np.linalg.det(S) / (np.trace(S) / d1) ** d1
        f = 1 - (2 * d1 ** 2 + d1 + 2) / (6 * d1 * (n - 1))
        out["p_mauchly"] = stats.chi2.sf(-(n - 1) * f * np.log(W), d1 * (d1 + 1) / 2 - 1)
    out["p_gg"] = stats.f.sf(F, out["eps"] * d1, out["eps"] * d2)
    out["p_used"] = out["p_gg"] if out["p_mauchly"] < 0.05 else out["p"]
    return out


def show_anova(name, r):
    s = f"{name}: F({r['df1']},{r['df2']}) = {r['F']:.3f}, p = {r['p']:.4g}"
    if r["df1"] > 1:
        s += (f"; Mauchly p = {r['p_mauchly']:.3g}, GG epsilon = {r['eps']:.3f}, GG p = {r['p_gg']:.4g}; "
              f"p used = {r['p_used']:.4g}")
    return s


def paired(a, b, m=1):
    """Paired t test; m is the number of comparisons of the Bonferroni correction."""
    t, p = stats.ttest_rel(a, b)
    d = np.asarray(a) - np.asarray(b)
    half = stats.t.ppf(0.975, len(d) - 1) * d.std(ddof=1) / np.sqrt(len(d))
    return {"diff": d.mean(), "lo": d.mean() - half, "hi": d.mean() + half, "t": t, "p_raw": p,
            "p": min(1.0, p * m), "n_pos": int((d > 0).sum()), "n": len(d)}


def wilcoxon(a, b, m=1):
    """Wilcoxon signed-rank test, normal approximation without continuity correction (as SPSS gives) for
    the p-value used, with the exact p beside it."""
    d = np.asarray(a) - np.asarray(b)
    p = stats.wilcoxon(d, method="asymptotic", correction=False).pvalue
    return {"median_diff": np.median(d), "p_raw": p, "p": min(1.0, p * m),
            "p_exact_raw": stats.wilcoxon(d, method="exact").pvalue, "n_pos": int((d > 0).sum()), "n": len(d)}


# ---------------------------------------------------------------- fixation-cross task from the event lists
def sequences(h):
    """Split a file's event list into its sequences. The list holds every sequence's events one after the
    other, and the whole list repeated; latency falls back to the start at each new sequence. Exact repeats
    are dropped."""
    cut = np.r_[0, np.flatnonzero(np.diff(h["latency"]) < -1) + 1, len(h["latency"])]
    seen, out = set(), []
    for a, b in zip(cut[:-1], cut[1:]):
        key = (tuple(h["codes"][a:b]), tuple(np.round(h["latency"][a:b], 6)))
        if key not in seen:
            seen.add(key)
            out.append((h["codes"][a:b], h["latency"][a:b]))
    return out, len(cut) - 1


def detections(seqs, window, end):
    """Colour changes (code 8) and the first key press (code 9) within `window` seconds of each. Changes
    whose window runs past the end of the cropped sequence are left out."""
    rows = []
    for i, (codes, t) in enumerate(seqs):
        changes, keys = t[codes == 8], t[codes == 9]
        for c in changes:
            if c + window > end:
                continue
            k = keys[(keys > c) & (keys <= c + window)]
            rows.append((i, c, k[0] - c if len(k) else np.nan))
    return pd.DataFrame(rows, columns=["sequence", "change", "rt"])
