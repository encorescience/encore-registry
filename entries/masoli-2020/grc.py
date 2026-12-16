"""Loading and measures for Masoli et al. (2020) on EBRAINS dataset CHJG-7QC (v1).

The files are Axon ABF recordings, streamed from the EBRAINS data proxy with fsspec
and parsed in memory with pyabf (docs/archives/ebrains.md). Nothing is written to disk.
"""
import hashlib
import io
import os

import fsspec
import numpy as np
import pyabf

KG_ID = "7dc5d5d5-4323-41d6-bdfd-0b841cfe7000"  # EBRAINS CHJG-7QC v1, doi:10.25493/CHJG-7QC
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"


def fetch(url, tries=5):
    """The bytes at `url`, read into memory with fsspec. The data proxy sometimes fails a request
    (fsspec reports it as FileNotFoundError), so each read is tried up to `tries` times."""
    import time
    for k in range(tries):
        try:
            with fsspec.open(url, "rb") as f:
                return f.read()
        except (FileNotFoundError, OSError) as e:
            if k == tries - 1:
                raise
            print(f"retrying {url.rsplit('/', 1)[-1]} after {type(e).__name__}")
            time.sleep(5 * (k + 1))


def list_files():
    """Every object the data proxy lists for the pinned version (name, bytes, hash)."""
    import json
    return json.loads(fetch(f"{BASE}?limit=500"))["objects"]


def _abf_from(fb, name, load_data):
    """Build a pyabf.ABF from an open binary file object (pyabf itself only takes paths)."""
    abf = pyabf.ABF.__new__(pyabf.ABF)
    abf._preLoadData = load_data
    abf._cacheStimulusFiles = False
    abf.abfFilePath = name
    abf.abfFolderPath = ""
    abf.stimulusFileFolder = ""
    abf.abfID = os.path.splitext(os.path.basename(name))[0]
    abf.abfVersion = {}
    fb.seek(0)
    sig = fb.read(4).decode("ascii", errors="ignore")
    if sig == "ABF ":
        abf.abfVersion["major"] = 1
        abf._readHeadersV1(fb)
    elif sig == "ABF2":
        abf.abfVersion["major"] = 2
        abf._readHeadersV2(fb)
    else:
        raise ValueError(f"{name}: not an ABF file")
    abf._makeAdditionalVariables()
    fb.seek(0, io.SEEK_END)
    abf._fileSize = fb.tell()
    if load_data:
        # pyabf reads samples with np.fromfile, which needs a file on disk; read the bytes instead
        fb.seek(abf.dataByteStart)
        n = abf.dataPointCount
        raw = np.frombuffer(fb.read(n * np.dtype(abf._dtype).itemsize), dtype=abf._dtype, count=n)
        data = raw.reshape(-1, abf.channelCount).T.astype(np.float32)
        if abf._dtype == np.int16:
            for i in range(abf.channelCount):
                data[i] = data[i] * abf._dataGain[i] + abf._dataOffset[i]
        abf.data = data
        abf.setSweep(0)
    return abf


def read_abf(path, load_data=True):
    """Stream one ABF file into memory and parse it. With load_data=False only the header is
    parsed (the file is still read whole: the proxy's redirect makes ranged reads no faster)."""
    return _abf_from(io.BytesIO(fetch(f"{BASE}/{path}")), path, load_data)


def clamp_mode(abf):
    """The amplifier mode of channel 0 as the MultiClamp telegraph recorded it in the ABF header:
    0 voltage clamp, 1 current clamp (None when the telegraph was off)."""
    a = abf._adcSection
    return int(a.nTelegraphMode[0]) if a.nTelegraphEnable[0] else None


# ---------------------------------------------------------------------------
# File inventory
# ---------------------------------------------------------------------------

def protocol_of(name):
    """Protocol named in the file name: 'CC step', 'IV' or 'EPSP' (data descriptor, 'Protocols used')."""
    for key in ("CC step", "IV", "EPSP"):
        if key in name:
            return key
    return None


def cell_of(name):
    """Cell label: the file name before '_' (date, plus the A/B prefix that the data descriptor says
    marks different cells of one subject), e.g. '101018-B'. Files of one cell share it."""
    base = name.split("/")[1]
    stem = base.split(" ")[0]
    return stem.rsplit("_", 1)[0] if "_" in stem else stem[:-3]


# ---------------------------------------------------------------------------
# Current-clamp steps (CC step protocol)
# ---------------------------------------------------------------------------

SPIKE_THRESHOLD_MV = 0.0  # claims file, opening comment: upward crossing of 0 mV, a standard choice
REFRACTORY_S = 0.001      # standard choice: crossings closer than 1 ms are one spike


def spike_times(v, fs, threshold=SPIKE_THRESHOLD_MV):
    """Times (s from sweep start) of upward crossings of the threshold."""
    up = np.nonzero((v[1:] >= threshold) & (v[:-1] < threshold))[0] + 1
    if len(up) == 0:
        return np.array([])
    keep = np.r_[True, np.diff(up) > REFRACTORY_S * fs]
    return up[keep] / fs


def cc_sweeps(abf):
    """One record per sweep of a CC step file: the commanded step (pA, from the protocol's epoch
    table), its onset and offset (s), the spike times relative to the step onset, and the spikes
    before the onset. The membrane potential is channel 0 (mV). Spike times at a -20 mV threshold
    ('t_rel_m20') are kept to show that the 0 mV choice does not decide a result."""
    out = []
    for s in abf.sweepList:
        abf.setSweep(s, 0)
        c = abf.sweepC
        v = abf.sweepY
        fs = abf.sampleRate
        nz = np.nonzero(c != c[0])[0]
        if len(nz):
            on, off = nz[0] / fs, (nz[-1] + 1) / fs
            amp = float(np.median(c[nz]))
        else:
            # 0 pA sweep: take the onset of the other sweeps (set by the caller)
            on, off, amp = np.nan, np.nan, 0.0
        # latency of the voltage response: first time the potential is 2 mV from its pre-step median
        k_on = nz[0] if len(nz) else None
        base = float(np.median(v[: int(0.09 * fs)]))
        if k_on is not None:
            dev = np.nonzero(np.abs(v[k_on:] - base) > 2.0)[0]
            lat = dev[0] / fs if len(dev) else np.nan
        else:
            dev = np.nonzero(np.abs(v[int(0.1 * fs):] - base) > 2.0)[0]
            lat = dev[0] / fs if len(dev) else np.nan
        out.append({"sweep": s, "I": amp, "on": on, "off": off, "fs": fs, "latency": lat,
                    "hash": hashlib.md5(np.round(v, 3).tobytes()).hexdigest(),
                    "t": spike_times(v, fs), "t_m20": spike_times(v, fs, -20.0), "v_pre": float(np.median(v[: int(0.09 * fs)])),
                    "duration": len(v) / fs})
    ons = [r["on"] for r in out if np.isfinite(r["on"])]
    offs = [r["off"] for r in out if np.isfinite(r["off"])]
    for r in out:
        if not np.isfinite(r["on"]):
            r["on"], r["off"] = float(np.median(ons)), float(np.median(offs))
        r["n_pre"] = int(np.sum(r["t"] < r["on"]))
        r["t_rel"] = r["t"][(r["t"] >= r["on"]) & (r["t"] < r["off"])] - r["on"]
        r["t_rel_m20"] = r["t_m20"][(r["t_m20"] >= r["on"]) & (r["t_m20"] < r["off"])] - r["on"]
    return out


def window_rate(t_rel, a, b):
    """Spike count in [a, b) s from the step onset divided by its length (Methods: the action
    potential frequency in 0-500 ms and 1500-2000 ms)."""
    return float(np.sum((t_rel >= a) & (t_rel < b)) / (b - a))


def f_initial(t_rel):
    """f initial: 0 to 500 ms of the step (Methods, Patch-clamp recordings and analysis, paragraph 3)."""
    return window_rate(t_rel, 0.0, 0.5)


def f_final(t_rel):
    """f final: 1500 to 2000 ms of the step (same passage)."""
    return window_rate(t_rel, 1.5, 2.0)


def ifc(t_rel):
    """IFC = (f final - f initial) / f initial, in percent (Results, paragraph 4). NaN without
    spikes in 0-500 ms."""
    fi = f_initial(t_rel)
    return np.nan if fi == 0 else 100.0 * (f_final(t_rel) - fi) / fi


def delta_f_isi(t_rel, end):
    """Reading (a) of fig1-early-stable-late-diverse: % change from the instantaneous frequency of
    the first ISI to that of the last ISI ending by `end` s. NaN with fewer than two ISIs."""
    t = t_rel[t_rel <= end]
    if len(t) < 3:
        return np.nan
    isi = np.diff(t)
    return 100.0 * (1 / isi[-1] - 1 / isi[0]) / (1 / isi[0])


def delta_f_window(t_rel, which):
    """Reading (b) of fig1-early-stable-late-diverse: for 0-2000, the IFC windows; for 0-500, the
    first 100 ms against 400-500 ms (a standard choice named in the criterion)."""
    if which == 2000:
        return ifc(t_rel)
    a = window_rate(t_rel, 0.0, 0.1)
    b = window_rate(t_rel, 0.4, 0.5)
    return np.nan if a == 0 else 100.0 * (b - a) / a


# ---------------------------------------------------------------------------
# Voltage-clamp IV protocol: passive properties
# ---------------------------------------------------------------------------

def first_epoch(c):
    """(holding level, onset sample, end sample, step in mV) of the first command step of a sweep."""
    nz = np.nonzero(c != c[0])[0]
    i0 = nz[0]
    i1 = i0 + np.nonzero(c[i0:] != c[i0])[0][0]
    return float(c[0]), int(i0), int(i1), float(c[i0] - c[0])


def iv_transient(abf):
    """Mean current (pA) around the first command step of the IV protocol, over all sweeps.
    The step's timing and size are taken from sweep 0; the first epoch of every sweep is returned
    too, so that the notebook can show they are the same.
    Returns (t from step onset in s, current, holding current, step in mV, onset s, step end s,
    [first_epoch per sweep])."""
    abf.setSweep(0, 0)
    fs = abf.sampleRate
    _, i0, i1, dv = first_epoch(abf.sweepC)
    pre = int(0.01 * fs)
    seg, epochs = [], []
    for s in abf.sweepList:
        abf.setSweep(s, 0)
        epochs.append(first_epoch(abf.sweepC))
        seg.append(abf.sweepY[i0 - pre: i1])
    y = np.mean(seg, axis=0)
    hold = float(np.median(y[:pre]))
    t = (np.arange(len(y)) - pre) / fs
    return t, y, hold, dv, i0 / fs, i1 / fs, epochs


def fit_biexp(t, y, hold):
    """Bi-exponential fit of the current relaxation after a voltage step (Methods, paragraph 2:
    'The transients were reliably fitted with a bi-exponential function'). The fit starts at the
    peak of the capacitive transient and runs to the end of the step; returns
    (A_fast, tau_fast, A_slow, tau_slow, I_ss, t_peak) with currents relative to holding, in pA and s."""
    from scipy.optimize import curve_fit
    d = y - hold
    post = t >= 0
    k_peak = np.nonzero(post)[0][0] + int(np.argmax(np.abs(d[post])))
    tt, dd = t[k_peak:], d[k_peak:]
    sgn = np.sign(dd[0])
    iss0 = float(np.median(dd[-max(5, len(dd) // 10):]))

    def f(x, a1, t1, a2, t2, c):
        return a1 * np.exp(-(x - tt[0]) / t1) + a2 * np.exp(-(x - tt[0]) / t2) + c

    p0 = [dd[0] - iss0, 1e-4, 0.1 * (dd[0] - iss0), 2e-3, iss0]
    lo = [-np.inf, 5e-6, -np.inf, 2e-4, -np.inf]
    hi = [np.inf, 2e-3, np.inf, 0.1, np.inf]
    p, _ = curve_fit(f, tt, dd, p0=p0, bounds=(lo, hi), maxfev=20000)
    a1, t1, a2, t2, c = p
    if t1 > t2:
        a1, t1, a2, t2 = a2, t2, a1, t1
    # amplitudes referred to the step onset (t = 0), by extrapolating the fit back from the peak
    a1_0 = a1 * np.exp(tt[0] / t1)
    a2_0 = a2 * np.exp(tt[0] / t2)
    return dict(a_fast=a1_0, tau_fast=t1, a_slow=a2_0, tau_slow=t2, i_ss=c, t_peak=tt[0], sign=sgn)


def passive_from_fit(fit, dv_mv):
    """Cm, Rm, Rs and f VC from the fit, under the readings of claim passive-properties.
    (a) Cm = charge under the fast component / step; Rs = tau_fast / Cm; Rm = step / I_ss - Rs.
    (b) Rs = step / fitted current at onset; Cm = tau_fast / Rs; Rm as in (a).
    Units: pF, GOhm, MOhm, kHz."""
    dv = dv_mv * 1e-3
    out = {}
    q_fast = fit["a_fast"] * 1e-12 * fit["tau_fast"]
    i0 = (fit["a_fast"] + fit["a_slow"] + fit["i_ss"]) * 1e-12
    iss = fit["i_ss"] * 1e-12
    cm_a = q_fast / dv
    rs_a = fit["tau_fast"] / cm_a
    rs_b = dv / i0
    cm_b = fit["tau_fast"] / rs_b
    for key, cm, rs in (("a", cm_a, rs_a), ("b", cm_b, rs_b)):
        rm = dv / iss - rs
        out[key] = {"Cm_pF": cm * 1e12, "Rs_MOhm": rs * 1e-6, "Rm_GOhm": rm * 1e-9,
                    "fVC_kHz_2pi": 1 / (2 * np.pi * rs * cm) * 1e-3,
                    "fVC_kHz_printed": 1 / (2 * rs * cm) * 1e-3}
    return out


def passive_from_charge(t, y, hold, fit, dv_mv):
    """A variant of claim passive-properties that does not use the fit's amplitudes: Cm = the charge
    of the transient (current above the fitted steady state, integrated from the step onset to the
    end of the step) / step; Rs = tau_fast / Cm; Rm as in (a). The integral is not changed by the
    amplifier's low-pass filter, which the fitted amplitudes are. Not a reading of the criterion;
    shown to judge the fit. Units as in passive_from_fit."""
    dv = dv_mv * 1e-3
    k = t >= 0
    q = np.sum(y[k] - hold - fit["i_ss"]) * (t[1] - t[0]) * 1e-12
    cm = q / dv
    rs = fit["tau_fast"] / cm
    rm = dv / (fit["i_ss"] * 1e-12) - rs
    return {"Cm_pF": cm * 1e12, "Rs_MOhm": rs * 1e-6, "Rm_GOhm": rm * 1e-9,
            "fVC_kHz_2pi": 1 / (2 * np.pi * rs * cm) * 1e-3, "fVC_kHz_printed": 1 / (2 * rs * cm) * 1e-3}


def synthetic_iv(cm_pf, rs_mohm, rm_gohm, fs, dv_mv=-10.0, filter_hz=10000.0, hold_pa=-8.0):
    """A synthetic current response to a 100 ms voltage step through Rs into Rm parallel to Cm, as
    iv_transient returns it (10 ms before the onset). It is computed at 1 MHz, passed through a
    4-pole Bessel low-pass at `filter_hz` (the Methods: 'filtered at 10 kHz'; the files' telegraph
    gives the same) and sampled at `fs`. Used to test fit_biexp and the readings on known values."""
    from scipy.signal import bessel, lfilter
    f_hi = 1_000_000
    cm, rs, rm, dv = cm_pf * 1e-12, rs_mohm * 1e6, rm_gohm * 1e9, dv_mv * 1e-3
    tau = rs * cm * rm / (rs + rm)
    th = np.arange(int(0.110 * f_hi)) / f_hi - 0.010
    i = np.where(th >= 0, dv / (rs + rm) + (dv / rs - dv / (rs + rm)) * np.exp(-np.clip(th, 0, None) / tau), 0.0)
    b, a = bessel(4, filter_hz, fs=f_hi, norm="mag")
    yh = lfilter(b, a, i * 1e12) + hold_pa
    step = f_hi // int(fs)
    return th[::step], yh[::step], hold_pa


# ---------------------------------------------------------------------------
# k-means (claim fig3a-kmeans-three-clusters)
# ---------------------------------------------------------------------------

def kmeans_silhouette(X, seed, ks=range(2, 7), scale="raw"):
    """k-means as in the Methods (Statistics and reproducibility): Matlab kmeans (squared Euclidean
    distance) with the data shuffled and 20 replicates with different initial centroids, the
    number of clusters chosen by the silhouette value. sklearn's KMeans (n_init=20) stands for
    Matlab's kmeans; the silhouette uses the squared Euclidean distance, Matlab's default for
    silhouette (a standard choice; the Euclidean silhouette is shown as a variant in the notebook).
    k from 2 to 6 is the criterion's standard choice; `scale` is reading (i) 'raw' or (ii) 'z'.
    Returns {k: (labels in the input order, sqeuclidean silhouette, euclidean silhouette)}."""
    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score
    X = np.asarray(X, float)
    Z = X if scale == "raw" else (X - X.mean(0)) / X.std(0, ddof=1)
    rng = np.random.default_rng(seed)
    perm = rng.permutation(len(Z))
    out = {}
    for k in ks:
        km = KMeans(n_clusters=k, n_init=20, random_state=int(rng.integers(2**31))).fit(Z[perm])
        lab = np.empty(len(Z), int)
        lab[perm] = km.labels_
        out[k] = (lab, silhouette_score(Z, lab, metric="sqeuclidean"), silhouette_score(Z, lab))
    return out


def name_by_ifc(labels, ifc_values, names):
    """Name clusters by their mean IFC, most negative first (claims file: most negative =
    strong-adapting). Returns an array of names."""
    labels = np.asarray(labels)
    ids = sorted(set(labels), key=lambda j: np.mean(np.asarray(ifc_values)[labels == j]))
    m = {j: names[i] for i, j in enumerate(ids)}
    return np.array([m[j] for j in labels])


# ---------------------------------------------------------------------------
# The four granule cell models of the live paper (HBP Model Catalog)
# ---------------------------------------------------------------------------

MODEL_BUCKET = "https://data-proxy.ebrains.eu/api/v1/buckets/pc0a33-cerebellum_circuits"
MODEL_PREFIX = "BlueNaaS_models/live_paper_grc/"
# catalog model id (model-validation-api.apps.ebrains.eu), zip, hoc template, md5 of the zip as listed
# by the bucket on 2026-12-16; the notebook checks each hash before use.
MODELS = {
    "regular": ("12564edc-2199-421b-85f2-aa954250b35a", "SM_GrC2019_non_adapting_low_ahp",
                "SMGrC2019_noadapt_low_ahp", "196bcae4c55c26592e44ffed86f28284"),
    "mild adapting": ("70b01e7d-7cec-48f1-8934-76eb6edbb53f", "SM_GrC2019_mild_adapting",
                      "SMGrC2019_mildadapt", "b89907051f458d9c512e5a081c748dea"),
    "strong adapting": ("a222f243-2bf9-491b-93a1-8810505df71e", "SM_GrC2019_adapting",
                        "SMGrC2019_adapting", "7ae13cfd926332dcf6afb2d46b0278fd"),
    "accelerating": ("dae51b52-2229-446c-bb48-8176e2e66e7d", "SM_GrC2019_accellerating",
                     "SMGrC2019_accelerating", "34f771e9aad46a84a34ed853b0530dbd"),
}

# The live paper at the commit the claims file read (hbp-bsp-live-papers ef2fd6a) and the Model Catalog's
# records, to show that the ids above are the models the live paper links.
LIVE_PAPER = ("https://raw.githubusercontent.com/HumanBrainProject/hbp-bsp-live-papers/ef2fd6a/"
              "2019/masoli_et_al_2019/masoli_et_al_2019.html")
CATALOG = "https://model-validation-api.apps.ebrains.eu/models/"


def catalog_record(model_id):
    """(HTTP status, record) of a Model Catalog id; the record is None unless the status is 200."""
    import json
    import urllib.error
    import urllib.request
    try:
        with urllib.request.urlopen(CATALOG + model_id, timeout=60) as r:
            return r.status, json.loads(r.read())
    except urllib.error.HTTPError as e:
        return e.code, None


def model_zip_names(name):
    """The files in a model's zip (fetched from the live paper's bucket and checked against its md5)."""
    import zipfile
    _, zname, _, md5 = MODELS[name]
    blob = fetch(f"{MODEL_BUCKET}/{MODEL_PREFIX}{zname}.zip")
    if hashlib.md5(blob).hexdigest() != md5:
        raise ValueError(f"{zname}.zip does not match its md5")
    return zipfile.ZipFile(io.BytesIO(blob)).namelist()


_SIM_SCRIPT = r'''
import json, sys
import numpy as np
from neuron import h
base, template, amps, out = sys.argv[1], sys.argv[2], json.loads(sys.argv[3]), sys.argv[4]
h.nrn_load_dll(base + "/mechanisms/x86_64/.libs/libnrnmech.so")
h.load_file("stdrun.hoc")
h.load_file(base + "/checkpoints/cell.hoc")
cell = getattr(h, template)(base + "/morphology", "GrC2018.asc")
h.celsius = 32
h.v_init = -70.0
h.dt = 0.025
res = {}
for amp in amps:
    st = h.IClamp(cell.soma[0](0.5))
    st.delay, st.dur, st.amp = 100.0, 2000.0, amp * 1e-3
    t = h.Vector().record(h._ref_t)
    v = h.Vector().record(cell.soma[0](0.5)._ref_v)
    rec = []
    if amp == 10:
        for sec in cell.all:
            for seg in sec:
                a = seg.area() * 10.0  # mA/cm2 * um2 -> pA
                vk = h.Vector().record(seg._ref_ik, 0.1) if h.ismembrane("k_ion", sec=sec) else None
                vc = h.Vector().record(seg._ref_ica, 0.1) if h.ismembrane("ca_ion", sec=sec) else None
                rec.append((sec.name(), a, vk, vc))
    h.tstop = 2200.0
    h.finitialize(-70.0)
    h.run()
    r = {"t": np.array(t), "v": np.array(v)}
    if rec:
        n = int(round(h.tstop / 0.1)) + 1
        soma_k = np.zeros(n); all_k = np.zeros(n); soma_ca = np.zeros(n); all_ca = np.zeros(n)
        for name, a, vk, vc in rec:
            if vk is not None:
                x = np.array(vk)[:n] * a
                all_k += x
                if name.endswith("soma[0]"):
                    soma_k += x
            if vc is not None:
                x = np.array(vc)[:n] * a
                all_ca += x
                if name.endswith("soma[0]"):
                    soma_ca += x
        r.update(soma_k=soma_k, all_k=all_k, soma_ca=soma_ca, all_ca=all_ca)
    res[amp] = r
    st = None
np.savez(out, **{f"{amp}_{k}": x for amp, r in res.items() for k, x in r.items()})
'''


def run_models(amps=(10, 16, 22), which=None, workers=4):
    """Fetch each model zip from the live paper's bucket, check its md5, unpack and compile its
    mechanisms (nrnivmodl) in a temporary directory, and simulate it in a separate process (each
    model has its own mechanism library). Protocol from the Methods ('Model simulations and
    analysis': 2.2 s at 32 C, fixed time step, 10, 16 and 22 pA) and the catalog's instructions
    (100 ms delay, 2000 ms step, v_init -70 mV); the step is applied at the soma, dt = 0.025 ms
    (NEURON's default; a standard choice). At 10 pA, total K+ and Ca2+ currents (pA, inward
    negative) are summed at the soma and over all segments, sampled every 0.1 ms.
    Returns {model: {amp: {'t','v',...}}} with times in ms from the start of the simulation."""
    import concurrent.futures
    import hashlib as _hl
    import json
    import subprocess
    import sys
    import tempfile
    import zipfile

    which = list(which or MODELS)
    tmp = tempfile.TemporaryDirectory()

    def one(name):
        _, zname, template, md5 = MODELS[name]
        blob = fetch(f"{MODEL_BUCKET}/{MODEL_PREFIX}{zname}.zip")
        got = _hl.md5(blob).hexdigest()
        if got != md5:
            raise ValueError(f"{zname}.zip has md5 {got}, expected {md5}")
        zipfile.ZipFile(io.BytesIO(blob)).extractall(tmp.name)
        base = f"{tmp.name}/{zname}"
        nrnivmodl = os.path.join(os.path.dirname(sys.executable), "nrnivmodl")  # the environment's own
        subprocess.run([nrnivmodl if os.path.exists(nrnivmodl) else "nrnivmodl", "."], cwd=f"{base}/mechanisms", check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        out = f"{tmp.name}/{zname}.npz"
        subprocess.run([sys.executable, "-c", _SIM_SCRIPT, base, template, json.dumps(list(amps)), out],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
        z = np.load(out)
        res = {}
        for key in z.files:
            amp, k = key.split("_", 1)
            res.setdefault(int(float(amp)), {})[k] = z[key]
        return name, res

    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
        results = dict(ex.map(one, which))
    tmp.cleanup()
    return results
