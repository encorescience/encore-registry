"""Loading and measures for EBRAINS dataset 10.25493/93YQ-6QM (v1), the data of Yang, Günter, Qi,
Radnikow & Feldmeyer (2020), "Muscarinic and Nicotinic Modulation of Neocortical Layer 6A Synaptic
Microcircuits Is Cooperative and Cell-Specific", Cerebral Cortex 30, 3528-3542.

Files are streamed anonymously from the EBRAINS data proxy into memory with fsspec; nothing is
written to disk. Igor packed experiments (.pxp) are parsed with igor2; their variables records are
skipped (igor2 cannot parse the ones in these files and no analysis uses them). Excel files are read
with pandas.

Where parameters come from:
- Resting membrane potential windows (vm_response): the paper gives no window ("persisted until
  the end of bath application", Results). The claims file's opening comment names two readings:
  (a) baseline against the last part of the application (steady state) and (b) baseline against
  the peak change. Window lengths are standard choices that are stated here: baseline is the
  mean of the last 60 s of the control trace; steady state is the last 10 s of the drug trace;
  the peak is the 5 s bin with the largest deviation from baseline over the drug trace and the
  first 180 s of the washout trace (a 50 s bath application keeps acting while the drug is
  washed out of the chamber, and the responses peak 60 to 120 s after it ends). Each 5 s bin is
  its median, so that action potentials and brief artefacts do not move the value. These choices could change an outcome; the notebook shows both readings.
- Hill equation (hill): Methods, Drug Application: "fitted with the Hill equation" with Emin,
  Emax, the concentration of half-maximal effect and the Hill coefficient. It is written in the
  form of Igor's built-in Hill fit, y = base + (max - base) / (1 + (xhalf / x) ** rate).
- uEPSP measures (epsp_measures): Methods, Data Analysis: sweeps aligned to presynaptic APs and
  averaged; amplitude is the maximum of the mean uEPSP minus the mean baseline; PPR is the second
  over the first amplitude of the mean response to paired APs at 10 Hz; failures are events below
  1.5 times the SD of the baseline noise; CV is SD over mean of the uEPSP amplitudes. The
  baseline and amplitude windows are the ones the authors' Igor analysis stored in each file
  (Wave_BaselineBegin/Width, Wave_AmpBegin/Width, in samples); the second response is taken
  100 ms (10 Hz) after the first. Per-sweep amplitude is the sweep's mean over 1 ms around the
  time of the mean uEPSP's peak minus the sweep's baseline mean (a standard choice).
- CV (epsp_measures) is left undefined (NaN) when the mean per-sweep amplitude is not positive,
  as SD over mean has no meaning there (a standard choice; one connection in ACh has a mean of
  -0.01 mV and would give a CV of -856).
- Peak bias (epsp_measures, noise_amp): the amplitude measure (maximum of the mean trace in the
  stored amplitude window minus the baseline mean) applied to the baseline window itself, where
  there is no response. It estimates how much the maximum adds on noise alone.
- Wilcoxon signed-rank test (wilcoxon_readings): Methods, Statistical Tests. Sidedness is not
  stated; the claims file's readings are exact two-sided, exact one-sided in the stated
  direction, and the normal approximation, given here two-sided and one-sided in the stated
  direction (without continuity correction, scipy's default).
- Apple Numbers files (read_numbers) are read with numbers-parser from memory.
"""

import io
import json
import re
import time
import urllib.parse
import urllib.request

import aiohttp
import fsspec
import numpy as np
import pandas as pd
from scipy import optimize, stats

import igor2.packed as _packed
import numbers_parser
import numbers_parser.document as _numbers_document
from igor2.record.base import UnusedRecord

# igor2 fails on the variables records of these files; they hold Igor's numeric variables, which
# no analysis here uses, so they are skipped.
_packed._RECORD_TYPE[1] = UnusedRecord

DOI = "10.25493/93YQ-6QM"
VERSION = "v1"
KG_ID = "5b55cc01-8eb2-48fa-967d-d0c6c2c0e67d"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
ACH = "Acetylcholine modulation in S1 cortex layer 6/"


def _retry(call, tries=5):
    """The data proxy sometimes answers with a server error (HTTP 500); a call is tried up to
    `tries` times, and the last error is raised."""
    for attempt in range(tries):
        try:
            return call()
        except (OSError, aiohttp.ClientError):
            if attempt == tries - 1:
                raise
            time.sleep(5 * (attempt + 1))


def list_files():
    """All objects of the dataset version, as dicts with name, bytes, hash and last_modified."""
    objs, marker = [], None
    while True:
        url = BASE + "?limit=500" + (f"&marker={urllib.parse.quote(marker)}" if marker else "")
        page = _retry(lambda: json.load(urllib.request.urlopen(url))["objects"])
        objs += page
        if len(page) < 500:
            return objs
        marker = page[-1]["name"]


def read_bytes(path):
    """Stream one file of the dataset into memory. `path` is relative to the dataset root."""
    def read():
        with fsspec.open(BASE + "/" + urllib.parse.quote(path), "rb", block_size=2**24) as fh:
            return fh.read()
    return _retry(read)


def _walk(folder, prefix=""):
    for k, v in folder.items():
        k = k.decode("latin1") if isinstance(k, bytes) else k
        if isinstance(v, dict):
            yield from _walk(v, prefix + k + "/")
        else:
            yield prefix + k, v


def load_pxp(path, keep=None):
    """Waves of an Igor packed experiment: {name: (array, dx)}. Waves under Packages/ are left
    out. `keep`, a function of the wave name, limits which waves are kept."""
    _, fsys = _packed.load(io.BytesIO(read_bytes(path)))
    out = {}
    for name, rec in _walk(fsys["root"]):
        if name.startswith("Packages/") or not hasattr(rec, "wave"):
            continue
        if keep is not None and not keep(name):
            continue
        w = rec.wave["wave"]
        hdr = w["wave_header"]
        dx = hdr["sfA"][0] if "sfA" in hdr else hdr["hsA"]
        out[name] = (np.asarray(w["wData"]), float(dx))
    return out


def read_excel(path):
    """All sheets of an Excel file, without headers."""
    return pd.read_excel(io.BytesIO(read_bytes(path)), sheet_name=None, header=None)


class _NumbersBytes(io.BytesIO):
    """An in-memory .numbers file, with the few path methods numbers-parser calls."""
    suffix = ".numbers"

    def exists(self):
        return True

    def is_dir(self):
        return False

    def is_file(self):
        return True


_path = _numbers_document.Path
_numbers_document.Path = lambda p: p if isinstance(p, _NumbersBytes) else _path(p)


def read_numbers(path):
    """All tables of an Apple Numbers file: {sheet name: list of rows (cell values)}, first table
    of each sheet."""
    doc = numbers_parser.Document(_NumbersBytes(read_bytes(path)))
    return {s.name: s.tables[0].rows(values_only=True) for s in doc.sheets}


# --- membrane potential -------------------------------------------------------------------

def bins_mv(trace, dx, bin_s=1.0):
    """Median of each `bin_s` bin of a trace in volts, in mV."""
    n = int(round(bin_s / dx))
    m = len(trace) // n
    return np.median(np.asarray(trace[: m * n], dtype=float).reshape(m, n), axis=1) * 1e3


def vm_response(ctrl, drug, wash, dx, bin_s=5, base_s=60, steady_s=10, wash_s=180):
    """Baseline, steady-state and peak membrane potential (mV) for one application.
    ctrl, drug and wash are the consecutive traces (volts) before, during and after it."""
    k = lambda s: int(round(s / bin_s))
    b = bins_mv(ctrl, dx, bin_s)[-k(base_s):].mean()
    d = bins_mv(drug, dx, bin_s)
    w = bins_mv(wash, dx, bin_s)[:k(wash_s)] if wash is not None else np.array([])
    steady = d[-k(steady_s):].mean()
    win = np.concatenate([d, w])
    i = int(np.argmax(np.abs(win - b)))
    return {"base": b, "steady": steady, "peak": win[i], "d_steady": steady - b, "d_peak": win[i] - b,
            "peak_time_s": float(i * bin_s)}


# --- statistics ----------------------------------------------------------------------------

def wilcoxon_readings(x, y, direction):
    """Wilcoxon signed-rank test of y against x (paired). direction is 'greater' when y is
    expected above x, 'less' when below. Returns the p of the exact two-sided test, the exact
    one-sided test in that direction, and the normal approximation two-sided (p_norm) and
    one-sided in that direction (p_norm_one). n counts the pairs; n_test the pairs with a nonzero
    difference, which are the ones the test ranks (zeros are dropped)."""
    d = np.asarray(y, float) - np.asarray(x, float)
    d = d[np.isfinite(d)]
    out = {"n": int(len(d)), "n_test": int(np.sum(d != 0)), "mean_diff": float(d.mean()) if len(d) else np.nan}
    if len(d) == 0 or np.all(d == 0):
        return {**out, "p_two": 1.0, "p_one": 1.0, "p_norm": 1.0, "p_norm_one": 1.0}
    d = d[d != 0]
    out["p_two"] = float(stats.wilcoxon(d, alternative="two-sided", method="exact").pvalue)
    out["p_one"] = float(stats.wilcoxon(d, alternative=direction, method="exact").pvalue)
    out["p_norm"] = float(stats.wilcoxon(d, alternative="two-sided", method="approx").pvalue)
    out["p_norm_one"] = float(stats.wilcoxon(d, alternative=direction, method="approx").pvalue)
    return out


# --- Hill fits ------------------------------------------------------------------------------

def hill(x, base, top, rate, xhalf):
    """Igor's Hill equation: base + (top - base) / (1 + (xhalf / x) ** rate)."""
    return base + (top - base) / (1.0 + (xhalf / x) ** rate)


def fit_hill(x, y, p0):
    """Least-squares Hill fit; returns (coefficients, their SD from the covariance)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = np.isfinite(x) & np.isfinite(y)
    p, cov = optimize.curve_fit(hill, x[ok], y[ok], p0=p0, maxfev=20000)
    return p, np.sqrt(np.diag(cov))


# --- paired recordings ---------------------------------------------------------------------

def _sweep_names(waves):
    """Postsynaptic sweeps of an Igor EPSP analysis file. sweep0 is left out: in 84 of the 86
    files read it equals the stored average (EPSPWave_Average), and every file stores one
    per-sweep amplitude fewer than it has sweepN waves (the notebook shows this)."""
    names = [k for k in waves if re.fullmatch(r"sweep\d+", k) and k != "sweep0"]
    return sorted(names, key=lambda k: int(k[5:]))


def epsp_measures(waves, ppr_delay_s=0.1, avg_ms=1.0):
    """uEPSP measures from an Igor EPSP analysis file (its aligned postsynaptic sweeps sweepN and
    stored windows). Returns None when the file holds no sweeps or windows."""
    names = _sweep_names(waves)
    if not names or "Wave_BaselineBegin" not in waves or "Wave_AmpBegin" not in waves:
        return None
    dx = waves[names[0]][1]
    n = min(len(waves[k][0]) for k in names)
    sw = np.stack([waves[k][0][:n].astype(float) for k in names]) * 1e3  # mV
    bb = int(waves["Wave_BaselineBegin"][0][0]); bw = int(waves["Wave_BaselineWidth"][0][0])
    ab = int(waves["Wave_AmpBegin"][0][0]); aw = int(waves["Wave_AmpWidth"][0][0])
    lag = int(round(ppr_delay_s / dx))
    half = max(1, int(round(avg_ms * 1e-3 / dx / 2)))
    mean = sw.mean(axis=0)

    def one(shift):
        b0, a0 = bb + shift, ab + shift
        if a0 + aw > n:
            return None
        base = mean[b0:b0 + bw].mean()
        seg = mean[a0:a0 + aw]
        ip = a0 + int(np.argmax(seg))
        amp = mean[ip] - base
        per_base = sw[:, b0:b0 + bw].mean(axis=1)
        per = sw[:, max(ip - half, 0):ip + half + 1].mean(axis=1) - per_base
        noise_sd = np.median(sw[:, b0:b0 + bw].std(axis=1))
        bias = mean[b0:b0 + min(aw, bw)].max() - base
        return {"amp": amp, "per_sweep": per, "noise_sd": noise_sd, "peak_idx": ip, "noise_amp": bias}

    first = one(0)
    second = one(lag)
    per = first["per_sweep"]
    fail = per < 1.5 * first["noise_sd"]
    return {
        "n_sweeps": len(names),
        "amp_mV": first["amp"],
        "ppr": (second["amp"] / first["amp"]) if second is not None and first["amp"] != 0 else np.nan,
        "cv": per.std(ddof=1) / per.mean() if per.mean() > 0 else np.nan,
        "failure_pct": 100.0 * fail.mean(),
        "noise_amp": first["noise_amp"],
        "amp2_mV": second["amp"] if second is not None else np.nan,
    }


# --- the paired recordings -----------------------------------------------------------------

# Each connection of the authors' summary workbook "L6A paired ACh analysis/ Ach effec on L6A
# PSP.xls" (its experiment name and "Morphology comment" label), with the analysis folder and the
# Igor EPSP analysis file of each condition in it. The workbook names no files; the files are
# matched here by folder date and letters and by file name (control: "control", "CTRL", "CTL";
# ACh: "Ach", "Ach 30"; TRO: "Ach TRO"; PIR: "Ach PIR"; PIR and TRO: "Ach PIR TRO" or "Ach TRO
# PIR"). Where a folder holds two connections (workbook names ending in 2), the files named "rec"
# (reciprocal) are taken for the second one and the others for the first; this assignment is an
# assumption. 30112017 EF and 28112017 CD hold no file with TRO alone, only PIR and PIR with TRO.
PA = ACH + "L6A paired ACh analysis/"
PAIRS = {
    # workbook name: (label, folder, {condition: file})
    "BC 30072015 CD": ("CC-CC", "e-e/BC30072015 P20 Analysis", {"control": "control.pxp", "ach": "Ach 30.pxp"}),
    "BC 01092015 AB": ("CC-CC", "e-e/BC 01092015 AB Anylasis P18", {"control": "control.pxp", "ach": "Ach 30.pxp"}),
    "BC 07092015 AB": ("CC-CC", "e-e/BC 07092015 AB Analysis", {"control": "control.pxp", "ach": "Ach.pxp"}),
    "BC 07092015 AB2": ("CC-CC", "e-e/BC 07092015 AB Analysis", {"control": "rec control EPSP.pxp", "ach": "rec Ach EPSP.pxp"}),
    "BC 15092015 AB": ("CC-CC", "e-e/BC 15092015 AB Analysis", {"control": "control.pxp", "ach": "Ach 30.pxp"}),
    "BC 21092015 CD": ("CC-CC", "e-e/BC 21092015 CD P17 Analysis", {"control": "control.pxp", "ach": "Ach.pxp"}),
    "BC 28092015 EF": ("CC-CC", "e-e/BC 28092015 P17 EF Analysis", {"control": "control.pxp", "ach": "Ach 30µM.pxp"}),
    "BC 20102015 KL": ("CC-CC", "e-e/BC 20102015 KL P18 Analysis", {"control": "EPSP control.pxp", "ach": "EPSP Ach.pxp"}),
    "BC 23102015 BC": ("CC-CC", "e-e/BC 23102015 BC P21 Analysis", {"control": "2310 EPSP control.pxp", "ach": "EPSP Ach .pxp"}),
    "BC 26102015 AB": ("CC-CC", "e-e/BC 26102015 AB Analysis", {"control": "pre EPSP control.pxp", "ach": "Pre Ach.pxp"}),
    "BC 26102015 AB2": ("CC-CC", "e-e/BC 26102015 AB Analysis", {"control": "rec EPSP control.pxp", "ach": "rec EPSP Ach30.pxp"}),
    "BC 09112015 BC": ("CC-CC", "e-e/BC 09112015 CD P17 Analysis", {"control": "EPSP control.pxp", "ach": "EPSP Ach.pxp"}),
    "BC 09112015 BC2": ("CC-CC", "e-e/BC 09112015 CD P17 Analysis", {"control": "20 rec EPSP control 091115.pxp", "ach": "rec EPSP Ach.pxp"}),
    "BC 19112015 EF": ("CC-CC", "e-e/BC 19112015 EF P20 Analysis", {"control": "EPSP control.pxp", "ach": "EPSP Ach 30.pxp"}),
    "BC 27112015 AB": ("CC-CC", "e-e/BC 27112015 AB P21 Analysis", {"control": "control EPSP.pxp", "ach": "Ach EPSP.pxp"}),
    "BC 30112017 EF": ("CC-CC", "e-e/BC 30112017 EF nalysis", {"control": "CTRL.pxp", "ach": "Ach 30.pxp", "pir": "Ach PIR.pxp", "pir_tro": "Ach PIR TRO.pxp"}),
    "BC 11122017 EF": ("CC-CC", "e-e/BC 11122017 P17", {"control": "CTRL.pxp", "ach": "Ach30.pxp", "tro": "Ach TRO.pxp", "pir_tro": "Ach TRO PIR.pxp"}),
    "BC 09062016 EF": ("CC-(bip)CC", "e-e/BC 09062016 EF P20 Analysis", {"control": "control.pxp", "ach": "Ach 30.pxp"}),
    "BC 29022016 GH": ("CC-CC", "e-e/BC 29022016 GH P17 Analysis", {"control": "control.pxp", "ach": "Ach.pxp"}),
    "BC 11012016 CD": ("CC-CC", "e-e/BC 11012016 P17 CD Analysis", {"control": "EPSP control.pxp", "ach": "EPSP Ach.pxp"}),
    "BC 11122015 AB": ("CC-CT", "e-e/BC 11122015 P21 AB Analysis", {"control": "EPSP control.pxp", "ach": "EPSP Ach.pxp"}),
    "BC 07032016 FG": ("CC-CT", "e-e/BC 07032016 FG P17 Analysis", {"control": "control.pxp", "ach": "Ach.pxp"}),
    "BC 23032016 CD": ("CC-CT", "e-e/BC 23032016 CD analysis", {"control": "control.pxp", "ach": "Ach.pxp"}),
    "BC 12042016 AB": ("CC-CT", "e-e/BC 12042016 AB Analysis", {"control": "CONTROL.pxp", "ach": " Ach.pxp"}),
    "BC 28112017 CD": ("CC-CT", "e-e/BC 28112017 P18", {"control": "CTL.pxp", "ach": "Ach 30.pxp", "pir": "Ach PIR.pxp", "pir_tro": "Ach PIR TRO.pxp"}),
    "BC 18082015 BC": ("CC-nonFS", "e-i/BC 18082015 BC Anylasis", {"control": "control.pxp", "ach": "Ach.pxp"}),
    "BC 02092015 AB": ("CC-FS", "e-i/BC 02092015 P19 AB Analysis", {"control": "control.pxp", "ach": "Ach 30.pxp"}),
    "BC 23092015 CD": ("CC-FS", "e-i/BC 23092015 CD P19 Anylasis", {"control": "control.pxp", "ach": "Ach 30.pxp"}),
    "BC 02112015 EF": ("CC-FS", "e-i/BC 02112015 EF P17 Analysis", {"control": "control EPSP.pxp", "ach": "EPSP Ach.pxp"}),
    "BC 09122015 AB": ("CC-FS", "e-i/BC 09122015 AB P19 Analysis", {"control": "EPSP control.pxp", "ach": "EPSP Ach30.pxp"}),
    "BC 16032016 AB": ("CC-nonFS", "e-i/BC 16032016 AB P19 Analysis", {"control": "control.pxp", "ach": "Ach.pxp"}),
    "BC 24082016 AB": ("(inv)CC-nFS", "e-i/BC 24082016 AB P19 Analysis", {"control": "EPSP control.pxp", "ach": "EPSP Ach30.pxp"}),
    "BC 22112017 CD": ("CC-FS", "e-e/BC 22112017 CD1", {"control": "CTRL.pxp", "ach": "Ach.pxp", "tro": "Ach TRO.pxp"}),
    "BC 06122017 AB": ("CC-nFS", "e-i/BC 06122017 P19", {"control": "CTRL.pxp", "ach": "Ach 30.pxp", "tro": "Ach TRO.pxp", "pir_tro": "Ach TRO PIR.pxp"}),
    "BC 13062016 HI": ("CT-CT", "e-e/BC 13062016 HI P17 Analysis/13062016", {"control": "control EPSP1.pxp", "ach": "Ach30 EPSP1.pxp"}),
    "BC19122017 CD": ("CT-CC", "e-e/BC 19122017 P18", {"control": "CTRL.pxp", "ach": "Ach 30.pxp", "pir": "Ach PIR.pxp"}),
    "BC 03082016 AB": ("CT-nFS", "e-i/BC 03082016 AB P19 Analysis", {"control": "control.pxp", "ach": "Ach30.pxp"}),
    "BC 09082016 AB": ("CT-nFS", "e-i/BC 09082016 AB P18 Analysis", {"control": "control.pxp", "ach": "Ach 30.pxp"}),
}


def pre_class(label):
    """CC or CT: the presynaptic class in a workbook label such as 'CC-FS' or '(inv)CC-nFS'."""
    pre = label.split("-")[0]
    return "CT" if "CT" in pre else "CC"


def post_class(label):
    """CC, CT or IN (interneuron: FS, nFS or nonFS) for the postsynaptic cell of a label."""
    post = label.split("-", 1)[1]
    if "FS" in post:
        return "IN"
    return "CT" if "CT" in post else "CC"
