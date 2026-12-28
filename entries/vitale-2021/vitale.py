"""Loading and measures for EBRAINS dataset 10.25493/YJFW-HPY (v1), the CA1 current-clamp
recordings of Vitale et al. (2021), Front. Aging Neurosci. 13, 668948.

Data. Each ABF file is one neuron: 13 sweeps of 5 s at 10 kHz, a 400 ms step from -200 to +400 pA
in 50 pA increments (0 pA included), recorded in mV. Files are streamed from the EBRAINS data proxy
with fsspec into memory; pyabf only opens paths, so the bytes are handed to it through an anonymous
in-memory file (os.memfd_create), never written to disk. The folder gives genotype and age; the
file name's suffix (S23, S75, ...) is the mouse: the dataset's Knowledge Graph record names each
neuron's tissue sample sub-<suffix>_sample-<file number><R or H> under subject <suffix>
(kg_samples; the descriptor itself does not say so).

Parameters and where they come from.
- THRESHOLD = -10 mV: the spike threshold, Methods, Feature Extraction ("To calculate spike times,
  action potential threshold was set at -10 mV"), via the claims file header.
- Stimulus start and end: read from the command waveform of each file (sweepC).
- LJP_SHIFT: an assumption (see the notebook). The paper's voltage features (Table S2,
  voltage_base about -80 mV) lie about 15 mV below the files' baselines (about -65 mV, the holding
  potential the Methods give), so the paper's feature extraction ran on traces shifted by about
  -15 mV, which the paper does not state. The -10 mV threshold then applied to shifted traces.
  Every feature is computed under both readings: shift 0 (the files as they are) and shift 15 mV.
- Per-comparison test: the claims file header, readings (a) Student's t-test and (b) the t-test
  unless Shapiro-Wilk rejects normality at 0.05 in either group, then Mann-Whitney (both two-sided).
- Time-constant readings: claim fig2e-tau-1m-slower, (a) eFEL time_constant, (b) a direct fit of
  V(t) = V_min + A exp(-t/tau) from step onset to the voltage minimum (V_min, A, tau free; the
  first 0.3 ms after onset is skipped to leave out the step artefact, a standard choice).
- AP width readings: claim fig4a-apwidth-1m-wider, (a) eFEL AP_width, (b) eFEL spike_half_width.
- dV/dt readings: claim fig4c-dvdt-unchanged, on the first spike of the step, between its onset
  (eFEL AP_begin_indices) and its AHP minimum (eFEL min_AHP_indices): (a) maximum dV/dt,
  (b) mean dV/dt, (c) minimum (most negative) dV/dt.
- min_voltage_between_spikes (a classification feature): eFEL gives one value per interval; the
  mean over the trace's intervals is taken, a standard choice the paper does not state.
- Instantaneous frequency readings: claim fig6b-instfreq-1m-lower, (a) from all spikes in the
  step, 1000 over each of the first 10 intervals, neurons with fewer intervals contributing those
  they have; (b) only neurons with at least 11 spikes; (c) eFEL ISI_values, which drops the first
  interval.
"""

from __future__ import annotations

import io
import os
import re
from concurrent.futures import ThreadPoolExecutor

import efel
import fsspec
import numpy as np
import pandas as pd
import pyabf
import requests
from scipy import optimize, stats

DATASET_DOI = "10.25493/YJFW-HPY"
DATASET_VERSION = "v1"
KG_ID = "bd5f91ff-e829-4b85-92eb-fc56991541f1"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
GROUPS = {
    "control_3-4_months": ("WT", "4m"),
    "control_9-10_months": ("WT", "10m"),
    "APPPS1_mouse_model_3-4_months": ("AD", "4m"),
    "APPPS1_mouse_model_9-10_months": ("AD", "10m"),
}
THRESHOLD = -10.0
LJP_SHIFT = 15.0
NEG = [-200, -150, -100, -50]
POS = [50, 100, 150, 200, 250, 300, 350, 400]


def list_files():
    """The data proxy's listing of the dataset (name, bytes, md5 hash, modified)."""
    r = requests.get(BASE, params={"limit": 500}, timeout=60)
    r.raise_for_status()
    return pd.DataFrame(r.json()["objects"])


def kg_samples():
    """The dataset's subjects and tissue samples from its EBRAINS Knowledge Graph record (public
    search API): one row per sample, with its subject, the subject's age and its pathology or
    control attribute."""
    r = requests.get(f"https://search.kg.ebrains.eu/api/groups/public/documents/{KG_ID}",
                     timeout=60)
    r.raise_for_status()
    rows = []
    for subj in r.json()["fields"]["specimenBySubject"]["children"]:
        d = subj["data"]
        label = ("control" if any(a["value"] == "control" for a in d.get("attributes") or [])
                 else "; ".join(p["value"] for p in d.get("pathology") or []))
        for coll in subj.get("children", []):
            for s in coll.get("children", []):
                rows.append(dict(sample=s["title"].replace("Tissue sample ", ""),
                                 subject=subj["title"].replace("Subject ", ""),
                                 age=d["age"]["value"], label=label))
    return pd.DataFrame(rows)


def read_abf(name):
    """Stream one ABF file into memory and return its sweeps (mV), commands (pA) and header."""
    with fsspec.open(f"{BASE}/{name}", "rb") as f:
        data = f.read()
    fd = os.memfd_create("abf")
    try:
        os.write(fd, data)
        abf = pyabf.ABF(f"/proc/self/fd/{fd}")
        v, c = [], []
        for s in range(abf.sweepCount):
            abf.setSweep(s)
            v.append(abf.sweepY.astype(np.float32))
            c.append(abf.sweepC.astype(np.float32))
    finally:
        os.close(fd)
    c = np.array(c)
    on = np.nonzero(c[0])[0]
    return dict(
        file=name,
        v=np.array(v),
        current=np.round([cc[on[0]] if len(on) else 0 for cc in c]).astype(int),
        fs=abf.sampleRate,
        on=int(on[0]),
        off=int(on[-1]) + 1,
        units=abf.adcUnits[0],
        cmd_units=abf.dacUnits[0],
        abf_version=abf.abfVersionString,
        protocol=abf.protocol,
        recorded=str(abf.abfDateTime),
        holding=list(abf.holdingCommand),
        nbytes=len(data),
    )


def load_cells(workers=4):
    """Every ABF file of the dataset, with group, age, mouse and investigator."""
    files = list_files()
    names = sorted(n for n in files["name"] if n.endswith(".abf"))
    with ThreadPoolExecutor(workers) as ex:
        cells = list(ex.map(read_abf, names))
    for c in cells:
        folder, base = c["file"].split("/")
        c["genotype"], c["age"] = GROUPS[folder]
        c["group"] = f"{c['genotype']}-{c['age']}"
        c["mouse"] = re.search(r"_(S\d+)\.abf$", base).group(1)
        c["investigator"] = "rita" if "_rita_" in base else "HM"
        c["cell"] = base[:-4]
    return cells


EFEL_FEATURES = [
    "time_constant", "sag_amplitude", "minimum_voltage", "steady_state_voltage_stimend",
    "voltage_base", "steady_state_voltage", "AP_width", "spike_half_width", "Spikecount",
    "Spikecount_stimint", "inv_first_ISI", "ISI_values", "peak_time", "AP_amplitude",
    "time_to_first_spike", "mean_frequency", "min_voltage_between_spikes", "AP_begin_indices",
    "min_AHP_indices",
]


def _first(x):
    return float(x[0]) if x is not None and len(x) else np.nan


def tau_fit(t, v, on, off):
    """Reading (b): fit V_min + A exp(-t/tau) from step onset to the voltage minimum in the step."""
    i0 = on + 3
    imin = on + int(np.argmin(v[on:off]))
    if imin - i0 < 10:
        return np.nan
    tt = t[i0:imin + 1] - t[i0]
    vv = v[i0:imin + 1].astype(float)
    p0 = (vv[-1], vv[0] - vv[-1], max(tt[-1] / 3, 1.0))
    try:
        p, _ = optimize.curve_fit(lambda x, c, a, tau: c + a * np.exp(-x / tau), tt, vv, p0=p0,
                                  maxfev=5000)
    except RuntimeError:
        return np.nan
    return float(p[2]) if 0 < p[2] < 1000 else np.nan


def dvdt_first_spike(v, fs, begin, ahp):
    """dV/dt (mV/ms) of the first spike from its onset to its AHP minimum: max, mean, min."""
    if begin is None or ahp is None or not len(begin) or not len(ahp):
        return (np.nan,) * 3
    b = int(begin[0])
    a = [int(x) for x in ahp if x > b]
    if not a:
        return (np.nan,) * 3
    seg = v[b:a[0] + 1].astype(float)
    d = np.diff(seg) * fs / 1000.0
    return float(d.max()), float(d.mean()), float(d.min())


def features(cells, shift=0.0):
    """One row per cell and current: the eFEL features and the readings, on V - shift."""
    efel.reset()
    efel.set_setting("Threshold", THRESHOLD)
    rows = []
    for c in cells:
        fs = c["fs"]
        t = np.arange(c["v"].shape[1]) / fs * 1000.0
        start, end = c["on"] / fs * 1000.0, c["off"] / fs * 1000.0
        traces = [dict(T=t, V=(v - shift).astype(float), stim_start=[start], stim_end=[end])
                  for v in c["v"]]
        res = efel.get_feature_values(traces, EFEL_FEATURES, raise_warnings=False)
        for k, (cur, r) in enumerate(zip(c["current"], res)):
            v = c["v"][k] - shift
            peaks = r["peak_time"]
            peaks = np.array([] if peaks is None else peaks)
            peaks = peaks[(peaks >= start) & (peaks <= end)]
            isi = np.diff(peaks)
            isiv = r["ISI_values"]
            dmax, dmean, dmin = dvdt_first_spike(v, fs, r["AP_begin_indices"], r["min_AHP_indices"])
            mvbs = r["min_voltage_between_spikes"]
            row = dict(
                cell=c["cell"], group=c["group"], genotype=c["genotype"], age=c["age"],
                mouse=c["mouse"], investigator=c["investigator"], current=int(cur),
                tau_efel=_first(r["time_constant"]) if cur < 0 else np.nan,
                tau_fit=tau_fit(t, v, c["on"], c["off"]) if cur < 0 else np.nan,
                sag=_first(r["sag_amplitude"]) if cur < 0 else np.nan,
                vmin=_first(r["minimum_voltage"]),
                ss_stimend=_first(r["steady_state_voltage_stimend"]),
                voltage_base=_first(r["voltage_base"]),
                steady_state_voltage=_first(r["steady_state_voltage"]),
                ap_width=_first(r["AP_width"]),
                half_width=_first(r["spike_half_width"]),
                spike_count=_first(r["Spikecount"]),
                spike_count_stim=_first(r["Spikecount_stimint"]),
                inv_first_isi=_first(r["inv_first_ISI"]),
                ap_amplitude=_first(r["AP_amplitude"]),
                time_to_first_spike=_first(r["time_to_first_spike"]),
                mean_frequency=_first(r["mean_frequency"]),
                min_v_between=float(np.mean(mvbs)) if mvbs is not None and len(mvbs) else np.nan,
                dvdt_max=dmax, dvdt_mean=dmean, dvdt_min=dmin,
                n_spikes_step=len(peaks),
            )
            for j in range(10):
                row[f"if_a{j + 1}"] = 1000.0 / isi[j] if j < len(isi) else np.nan
                row[f"if_c{j + 1}"] = (1000.0 / isiv[j] if isiv is not None and j < len(isiv)
                                       else np.nan)
            rows.append(row)
    df = pd.DataFrame(rows)
    for j in range(10):
        df[f"if_b{j + 1}"] = np.where(df["n_spikes_step"] >= 11, df[f"if_a{j + 1}"], np.nan)
    return df


def compare(wt, ad):
    """WT against AD: means, SEMs, n, Student's t p (reading a) and the Methods' rule (reading b)."""
    wt = np.asarray(wt, float)
    ad = np.asarray(ad, float)
    wt, ad = wt[~np.isnan(wt)], ad[~np.isnan(ad)]
    out = dict(n_wt=len(wt), n_ad=len(ad), wt=np.mean(wt) if len(wt) else np.nan,
               ad=np.mean(ad) if len(ad) else np.nan,
               sem_wt=stats.sem(wt) if len(wt) > 1 else np.nan,
               sem_ad=stats.sem(ad) if len(ad) > 1 else np.nan)
    if len(wt) < 3 or len(ad) < 3:
        out.update(p_t=np.nan, p_mw=np.nan, normal=np.nan, p_b=np.nan)
        return out
    out["p_t"] = stats.ttest_ind(wt, ad).pvalue
    out["p_mw"] = stats.mannwhitneyu(wt, ad, alternative="two-sided").pvalue
    normal = stats.shapiro(wt).pvalue > 0.05 and stats.shapiro(ad).pvalue > 0.05
    out["normal"] = normal
    out["p_b"] = out["p_t"] if normal else out["p_mw"]
    return out


def table(df, col, age, currents):
    """compare() for one feature and age over currents, as a DataFrame indexed by current."""
    rows = []
    for cur in currents:
        sub = df[(df.age == age) & (df.current == cur)]
        r = compare(sub[sub.genotype == "WT"][col], sub[sub.genotype == "AD"][col])
        r["current"] = cur
        rows.append(r)
    return pd.DataFrame(rows).set_index("current")


def drop_subsets(df, age, k_wt, k_ad):
    """Every way of leaving out k_wt WT and k_ad AD neurons of an age, as tuples of cells. The
    dataset holds more neurons than the paper analysed, and which were left out is not known."""
    from itertools import combinations, product

    d = df[df.age == age].drop_duplicates("cell")
    wt = sorted(d[d.genotype == "WT"].cell)
    ad = sorted(d[d.genotype == "AD"].cell)
    return [a + b for a, b in product(combinations(wt, k_wt), combinations(ad, k_ad))]


def subset_table(df, col, age, currents, subsets):
    """compare() for one feature and age at each current, on the neurons left after each subset
    of `subsets` is left out: one row per subset and current."""
    d = df[(df.age == age) & df.current.isin(currents)]
    wide = d.pivot(index="cell", columns="current", values=col)
    geno = d.drop_duplicates("cell").set_index("cell").genotype.loc[wide.index].to_numpy()
    cells = wide.index.to_numpy()
    rows = []
    for k, drop in enumerate(subsets):
        keep = ~np.isin(cells, drop)
        for cur in currents:
            v = wide[cur].to_numpy()
            r = compare(v[keep & (geno == "WT")], v[keep & (geno == "AD")])
            rows.append(dict(subset=k, dropped=" ".join(drop), current=cur, wt=r["wt"], ad=r["ad"],
                             p_t=r["p_t"], p_b=r["p_b"]))
    return pd.DataFrame(rows)


def per_mouse(df, col, age, currents):
    """Mean of a feature per mouse, for the break-down by animal."""
    sub = df[(df.age == age) & df.current.isin(currents)]
    return sub.pivot_table(index=["genotype", "mouse"], columns="current", values=col,
                           aggfunc="mean").round(2)


# The 11 current-dependent features of the classification (claim table3-classify-genotype-by-age:
# the 14 features less input resistance, RMP and the 300 pA instantaneous frequency).
CLASS_FEATURES = ["voltage_base", "steady_state_voltage", "tau_efel", "sag", "min_v_between",
                  "time_to_first_spike", "inv_first_isi", "ap_width", "ap_amplitude",
                  "spike_count", "mean_frequency"]


def class_samples(df, reading):
    """Samples for the classifier. (a) one per trace, absent features as NaN; (b) the same with the
    current as a predictor; (c) one per neuron, every feature at every current as predictors."""
    d = df[df.current != 0]
    if reading in ("a", "b"):
        cols = CLASS_FEATURES + (["current"] if reading == "b" else [])
        return d[cols].to_numpy(float), d["genotype"].to_numpy(), d["cell"].to_numpy(), d
    wide = d.set_index(["cell", "current"])[CLASS_FEATURES].unstack("current")
    wide = wide.loc[:, wide.notna().any()]
    meta = d.drop_duplicates("cell").set_index("cell").loc[wide.index, ["genotype", "age"]]
    meta = meta.reset_index()
    return wide.to_numpy(float), meta["genotype"].to_numpy(), meta["cell"].to_numpy(), meta


def cv_accuracy(X, y, groups, seed, grouped=False):
    """10-fold cross-validated accuracy (%) of 30 bagged trees with random predictor subsets (the
    Classification Learner 'Bagged Trees' defaults, a standard choice named in the claim). A feature
    a trace does not have (no spikes) is missing; scikit-learn's trees send missing values down the
    branch that fits best, where Matlab's use surrogate splits, a difference the paper's tool
    implies and the claim does not settle."""
    from sklearn.ensemble import RandomForestClassifier
    from sklearn.model_selection import GroupKFold, KFold

    folds = (GroupKFold(10, shuffle=True, random_state=seed).split(X, y, groups) if grouped
             else KFold(10, shuffle=True, random_state=seed).split(X))
    correct = 0
    for tr, te in folds:
        clf = RandomForestClassifier(n_estimators=30, max_features="sqrt", random_state=seed,
                                     n_jobs=1)
        clf.fit(X[tr], y[tr])
        correct += int((clf.predict(X[te]) == y[te]).sum())
    return 100.0 * correct / len(y)


def repeated_accuracy(X, y, groups, seed, repeats=10, grouped=False):
    """Mean accuracy over repeats of the cross-validation; the repeats' seeds are drawn from a
    generator seeded with `seed`."""
    rng = np.random.default_rng(seed)
    seeds = rng.integers(0, 2**31 - 1, repeats)
    accs = [cv_accuracy(X, y, groups, int(s), grouped) for s in seeds]
    return float(np.mean(accs)), accs


# The I_h model (claim table2-ih-model-10m). ModelDB accession 266848, read from its GitHub mirror
# at a fixed commit. Figure3D.hoc holds the WT-10m and AD-10m parameter sets of Table 2 and the
# protocol (holding current, 400 ms step from 88 ms, 34 C); the six experimental traces are 700 ms
# at 0.1 ms. The refit's free parameters and starting values are those the claim names (Results,
# I h Current Is Affected, paragraph 3; h.mod defaults; g_pas and e_pas from cell_new.hoc).
MODELDB_URL = ("https://github.com/ModelDBRepository/266848/archive/"
               "277d7106ba369bae09bcc26702def57390db4a80.zip")
MODEL_PARAMS = ["gpas_all", "epas_all", "peack_cond", "kl_hd", "vhalfl_hd", "vhalft_hd", "a0t_hd",
                "zetat_hd", "gmt_hd"]
MODEL_LOG = [True, False, True, False, False, False, True, True, True]
MODEL_START = [3.3e-5, -82.0, 1e-4, -8.0, -81.0, -75.0, 0.011, 2.2, 0.4]
# Search bounds, wide physiological ranges (a standard choice that keeps the search in a region
# where the model runs): g_pas, e_pas, peak conductance, kl, Vl1/2, Vt1/2, a0t, zetat, gmt.
MODEL_BOUNDS = [(1e-6, 1e-3), (-100.0, -60.0), (1e-6, 1e-3), (-30.0, -2.0), (-110.0, -60.0),
                (-110.0, -50.0), (1e-4, 0.1), (0.5, 20.0), (0.05, 0.95)]


def fetch_modeldb():
    """Download ModelDB 266848 at the pinned commit into a temporary directory, compile h.mod and
    return the directory. The model's code must be on disk for NEURON to compile and load it."""
    import shutil
    import subprocess
    import sys
    import tempfile
    import zipfile

    r = requests.get(MODELDB_URL, timeout=120)
    r.raise_for_status()
    tmp = tempfile.mkdtemp(prefix="modeldb266848_")
    zipfile.ZipFile(io.BytesIO(r.content)).extractall(tmp)
    root = os.path.join(tmp, os.listdir(tmp)[0])
    nrnivmodl = os.path.join(os.path.dirname(sys.executable), "nrnivmodl")
    if not os.path.exists(nrnivmodl):
        nrnivmodl = shutil.which("nrnivmodl")
    subprocess.run([nrnivmodl, "."], cwd=root, check=True, capture_output=True)
    return root


def modeldb_traces(root):
    """The six experimental traces of ModelDB 266848, keyed by (group, |current| in pA)."""
    out = {}
    for g in ("WT", "AD"):
        for cur in (150, 100, 50):
            out[(g, cur)] = np.loadtxt(os.path.join(root, f"trace_{g}10m_{cur}.txt"))
    return out


class IhModel:
    """Figure3D.hoc loaded in NEURON, run without its graphical panels."""

    def __init__(self, root):
        from neuron import h

        self.h = h
        cwd = os.getcwd()
        os.chdir(root)
        try:
            h.nrn_load_dll(os.path.join(root, "x86_64", ".libs", "libnrnmech.so")
                           if os.path.exists(os.path.join(root, "x86_64", ".libs"))
                           else os.path.join(root, "x86_64", "libnrnmech.so"))
            h.load_file("Figure3D.hoc")
        finally:
            os.chdir(cwd)
        self.vec = h.Vector()
        self.vec.record(h.testcell.soma[0](0.5)._ref_v, 0.1)

    def run(self, group, current, params=None, n=6999):
        """Somatic voltage (mV, 0.1 ms) for a step of -current pA, with the group's Table 2
        parameters, or with `params` (in MODEL_PARAMS order) over them."""
        h = self.h
        getattr(h, f"{group}10m")()
        if params is not None:
            for name, val in zip(MODEL_PARAMS, params):
                setattr(h, name, float(val))
        h.stim2.amp = -current / 1000.0
        h.tstop = (n - 1) * 0.1
        h.run()
        return np.array(self.vec)[:n]

    def table2(self, group):
        """The parameters Figure3D.hoc sets for a group, read back from NEURON."""
        h = self.h
        getattr(h, f"{group}10m")()
        return [float(getattr(h, name)) for name in MODEL_PARAMS]


def model_errors(sim, exp, window=None):
    """RMSE, mean squared error and mean absolute error (mV, mV^2, mV) of a simulated trace."""
    d = sim - exp
    if window is not None:
        d = d[window[0]:window[1]]
    return dict(rmse=float(np.sqrt(np.mean(d ** 2))), mse=float(np.mean(d ** 2)),
                mae=float(np.mean(np.abs(d))))


def refit(model, group, traces, start=None, max_nfev=400):
    """Refit the nine parameters to the group's three traces from `start` (MODEL_START, the h.mod
    defaults, when None), minimising the squared error over the three traces (scipy least_squares,
    trust-region reflective, within MODEL_BOUNDS; a standard least-squares search in place of
    NEURON's Run Fitter). nfev counts the evaluations of the error, not those that estimate the
    Jacobian (9 more per iteration); status 0 means the budget ran out, above 0 that a tolerance
    was met."""
    def unpack(x):
        return [np.exp(a) if lg else a for a, lg in zip(x, MODEL_LOG)]

    def resid(x):
        p = unpack(x)
        return np.concatenate([model.run(group, c, p) - traces[(group, c)][:, 1]
                               for c in (150, 100, 50)])

    start = MODEL_START if start is None else start
    x0 = [np.log(a) if lg else a for a, lg in zip(start, MODEL_LOG)]
    lo = [np.log(b[0]) if lg else b[0] for b, lg in zip(MODEL_BOUNDS, MODEL_LOG)]
    hi = [np.log(b[1]) if lg else b[1] for b, lg in zip(MODEL_BOUNDS, MODEL_LOG)]
    res = optimize.least_squares(resid, x0, bounds=(lo, hi), max_nfev=max_nfev, diff_step=1e-3)
    return dict(params=unpack(res.x), mse=float(np.mean(res.fun ** 2)), nfev=res.nfev,
                njev=res.njev, status=res.status, message=res.message)


def _refit_job(args):
    root, group, start, max_nfev = args
    model = IhModel(root)
    return refit(model, group, modeldb_traces(root), start, max_nfev)


def refits(root, jobs, max_nfev=400):
    """refit() for each (group, start) of `jobs`, one process per job (each loads its own NEURON)."""
    import multiprocessing
    from concurrent.futures import ProcessPoolExecutor

    ctx = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(len(jobs), mp_context=ctx) as ex:
        return list(ex.map(_refit_job, [(root, g, s, max_nfev) for g, s in jobs]))


def swc_lengths(path):
    """Total length (um) of the basal (type 3) and apical (type 4) dendrites in an SWC file."""
    a = np.loadtxt(path, comments="#")
    pos = {int(r[0]): r for r in a}
    out = {3: 0.0, 4: 0.0}
    for r in a:
        t, parent = int(r[1]), int(r[6])
        if t in out and parent in pos and int(pos[parent][1]) == t:
            out[t] += float(np.linalg.norm(r[2:5] - pos[parent][2:5]))
    return out


def hoc_reference_run(root, group, current):
    """Run the unmodified Figure3D.hoc in a separate nrniv process with the group's parameters and
    a step of -current pA, and return the somatic voltage at 0.1 ms."""
    import subprocess
    import sys

    driver = (f'load_file("Figure3D.hoc")\nobjref rec, f\nrec = new Vector()\n'
              f'rec.record(&testcell.soma[0].v(0.5), 0.1)\n{group}10m()\n'
              f'stim2.amp = {-current / 1000.0}\ntstop = 699.8\nrun()\nf = new File()\n'
              f'f.wopen("ref_out.txt")\nrec.printf(f, "%.6f\\n")\nf.close()\nquit()\n')
    with open(os.path.join(root, "ref_run.hoc"), "w") as fh:
        fh.write(driver)
    nrniv = os.path.join(os.path.dirname(sys.executable), "nrniv")
    subprocess.run([nrniv, "-nogui", "ref_run.hoc"], cwd=root, check=True, capture_output=True)
    return np.loadtxt(os.path.join(root, "ref_out.txt"))
