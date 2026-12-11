"""Loading, feature extraction and models for testing Arbabi et al. (2023) on the Allen Patch-seq dandisets.

Where each parameter comes from:

- Dandiset versions (``VERSIONS``): the only published version of each dandiset; the paper cites
  none (notebook headers). DANDI:000023 is read because the paper's human cells are there and not
  in DANDI:000209, the dandiset the paper names (claim link-berg-dandi).
- The paper's per-cell inputs (contamination scores, Allen metadata sheets, donor histology, the
  paper's own IPFX feature tables, used only for the link claims) are read from the paper's code
  repository at ``CODE_COMMIT``, as the claims file directs. The Scala et al. metadata and features
  are read from github.com/berenslab/mini-atlas at ``MINIATLAS_COMMIT``, the head of its master
  branch, which the paper's code reads (2-variable-analysis-scala.Rmd).
- Cell selection and t-type aggregation follow the paper's code (2-variable-analysis.Rmd,
  4a-ephys-analysis.Rmd, 2-variable-analysis-scala.Rmd), as the claims file states.
- Feature extraction, reading F-a (claims file header): the settings of the code's
  4b-ephys-analysis.ipynb, ``process_dataset_sweeps`` and ``extract_features``: IPFX
  ``drop_failed_sweeps``, passed current-clamp long squares, ``SpikeFeatureExtractor(filter=1)``,
  ``SpikeTrainFeatureExtractor(baseline_interval=0.05)``, ``LongSquareAnalysis(subthresh_min_amp=-100)``.
  Reading F-b: IPFX's own ``extract_cell_long_square_features`` with its default detection
  parameters, on the same passed sweeps. The sweep QC is computed only for the long-square
  sweeps: IPFX's ``qc_sweeps`` judges each sweep on its own, so the states of the long squares are
  the same (``check_qc_restriction`` in the notebook compares the two on example files).
- Seal resistance and recording date are IPFX's ``cell_qc_features`` (``seal_gohm``,
  ``recording_date``), the source of the code's ``qc_seal_gohm`` and ``qc_recording_date``
  (claims file, figs2b-seal-resistance; 4b-ephys-analysis.ipynb).
- Mixed models are fitted by maximum likelihood (lme4's REML = FALSE, as the code), with the
  profiled deviance of lme4 (Bates et al. 2015) for random intercepts, written here (``fit_lmm``),
  as no Python package fits crossed random intercepts this way; the notebook checks it against
  statsmodels on a model with one grouping factor. The p-value of a fixed effect is the Wald z test,
  where the paper used lmerTest's Satterthwaite t test (deviation; with 245 and 4,121 degrees of
  freedom in the paper's tables the two differ little). R2 is Nakagawa's marginal and conditional
  R2 (MuMIn r.squaredGLMM, the code), with the variance of the fixed part computed with n - 1 as R's
  var() does.
"""

from __future__ import annotations

import io
import logging
import multiprocessing as mp
import os
import warnings
import zlib

for _var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_var, "1")

import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
import requests  # noqa: E402
from scipy import optimize, stats  # noqa: E402

PAPER_KEY = "arbabi-2023"
API = "https://api.dandiarchive.org/api"
VERSIONS = {"000020": "0.210913.1639", "000209": "0.230522.1918", "000023": "0.210914.1900"}
CODE_COMMIT = "bb5c0e206c6f01a0a5639fa3ef843641ecf4cb7e"
CODE_RAW = f"https://raw.githubusercontent.com/keon-arbabi/patch-seq-microglia/{CODE_COMMIT}/"
MINIATLAS_COMMIT = "3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9"
MINIATLAS_RAW = f"https://raw.githubusercontent.com/berenslab/mini-atlas/{MINIATLAS_COMMIT}/"

HUMAN_TTYPES = {"Exc L2 LAMP5 LTK": "LTK", "Exc L2-4 LINC00507 GLP2R": "GLP2R",
                "Exc L2-3 LINC00507 FREM3": "FREM3", "Exc L3-4 RORB CARM1P1": "CARM1P1",
                "Exc L3-5 RORB COL22A1": "COL22A1"}
FEATURES = ["v_baseline", "rheobase_i", "fi_fit_slope", "sag", "vm_for_sag", "input_resistance", "tau"]
RHEO = ["threshold_v", "trough_v", "fast_trough_v", "width", "peak_v", "upstroke_downstroke_ratio"]
HERO = ["adapt", "avg_rate", "stim_amp", "latency", "mean_isi", "isi_cv", "first_isi"]


def seed_of(claim: str) -> int:
    """The claim's seed (protocol, author step 3)."""
    return zlib.crc32(f"{PAPER_KEY}/{claim}".encode())


def _get(url: str, tries: int = 4) -> bytes:
    for k in range(tries):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            return r.content
        except Exception:
            if k == tries - 1:
                raise
    raise RuntimeError("unreachable")


def code_csv(path: str, **kw) -> pd.DataFrame:
    """A CSV of the paper's code repository at CODE_COMMIT, read into memory."""
    return pd.read_csv(io.BytesIO(_get(CODE_RAW + path)), **kw)


def miniatlas_csv(path: str, **kw) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(_get(MINIATLAS_RAW + path)), **kw)


def list_assets(dandiset: str) -> list[dict]:
    url = f"{API}/dandisets/{dandiset}/versions/{VERSIONS[dandiset]}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=120)
        r.raise_for_status()
        js = r.json()
        out += js["results"]
        url = js["next"]
    for a in out:
        name = a["path"].split("/")[-1]
        a["subject"] = name.split("_")[0].replace("sub-", "")
        a["session"] = int(name.split("ses-")[1].split("_")[0])
    return out


def dandiset_info(dandiset: str) -> dict:
    r = requests.get(f"{API}/dandisets/{dandiset}/versions/{VERSIONS[dandiset]}/info/", timeout=120)
    r.raise_for_status()
    return r.json()


# --- the paper's cells ---------------------------------------------------------------------------

def human_cells() -> pd.DataFrame:
    """The Berg cells as 2-variable-analysis.Rmd builds them: metadata merged (inner) with the
    scores and with the donor histology, Iba1 and GFAP binned at 1 (low <= 1, high > 1)."""
    qc = code_csv("output/human_qcMetrics.csv")
    meta = code_csv("data/patchseq/20200625_patchseq_metadata_human.csv")
    patho = code_csv("data/patchseq/pathology_scoring.csv")
    patho["donor_id"] = patho["donor_id"].str.extract(r"(H\d+\.\d+.\d+)")[0]
    meta = meta.rename(columns={"transcriptomics_sample_id": "sample_id"})
    meta["ttype"] = meta["corresponding_AIT2.3.1_alias"].map(HUMAN_TTYPES)
    scored = meta.merge(qc[["sample_id", "Microglia"]], on="sample_id")
    scored["in_pathology"] = scored["donor_id"].isin(set(patho["donor_id"]))
    patho = patho.rename(columns={"Iba1 Cortex": "iba1", "GFAP Cortex": "gfap"})
    out = scored.merge(patho[["donor_id", "iba1", "gfap"]], on="donor_id", how="left")
    out["iba1_bin"] = np.where(out["iba1"].isna(), None, np.where(out["iba1"] <= 1, "Low", "High"))
    out["gfap_bin"] = np.where(out["gfap"].isna(), None, np.where(out["gfap"] <= 1, "Low", "High"))
    out["age_yrs"] = pd.to_numeric(out["age"].astype(str).str.replace(" yrs", ""), errors="coerce")
    return out


def mouse_cells() -> pd.DataFrame:
    """The Gouwens cells as 2-variable-analysis.Rmd builds them: metadata merged with the scores,
    t-type aggregated to subclass and first marker, t-types under 20 cells dropped, subclass the
    first word. The recording-date filter is applied once the dates are read from the files."""
    qc = code_csv("output/mouse_qcMetrics.csv")
    meta = code_csv("data/patchseq/20200711_patchseq_metadata_mouse.csv")
    meta = meta.rename(columns={"transcriptomics_sample_id": "sample_id"})
    m = meta.merge(qc[["sample_id", "Microglia"]], on="sample_id")
    lab = m["T-type Label"].fillna("").astype(str)
    m["subclass"] = lab.str.extract(r"^(\w+)")[0]
    # tidyr separate(into = c("subclass", "second")) splits on non-alphanumerics and keeps two pieces
    parts = lab.str.split(r"[^A-Za-z0-9]+", regex=True)
    m["ttype"] = parts.apply(lambda p: f"{p[0] if len(p) > 0 else 'NA'} {p[1] if len(p) > 1 else 'NA'}")
    m.loc[lab == "", "ttype"] = ""
    counts = m["ttype"].value_counts()
    leave = set(counts[counts < 20].index) | {"", " NA", "NA NA"}
    m["ttype_kept"] = ~m["ttype"].isin(leave) & m["subclass"].notna()
    m["layer"] = m["structure"].astype(str).str.extract(r"([0-9].?[0-9]?)")[0]
    # as the code (2-variable-analysis.Rmd, lines 480 to 483), which maps 9 and 6 weeks to P90 and P60
    age = m["age"].astype(str).replace({"10 wks": "P70", "9 wks": "P90", "6 wks": "P60"})
    m["age_days"] = pd.to_numeric(age.str.replace("P", ""), errors="coerce")
    return m


def scala_cells(with_ephys: bool = False) -> pd.DataFrame:
    """The Scala cells as 2-variable-analysis-scala.Rmd builds them: mini-atlas metadata joined with
    the scores; class glutamatergic when the top ALM/VISp cluster names a layer ("L<digit>"), else
    GABAergic; t-type "layer type region" for glutamatergic and subclass with first marker for
    GABAergic cells; t-types under 10 cells dropped. With ``with_ephys``, the mini-atlas features
    are joined and transformed as in 4a-ephys-analysis-scala.Rmd (rheobase > 0 kept)."""
    meta = miniatlas_csv("data/m1_patchseq_meta_data.csv", sep="\t")
    qc = code_csv("output/scala_qcMetrics.csv")
    m = meta.merge(qc[["sample_id", "Microglia", "major_type"]], left_on="Cell", right_on="sample_id", how="left")
    top = m["ALM/VISp top-3"].astype(str).str.split(" ,").str[0].str.split(r" \(").str[0].str.strip()
    m["top_cluster"] = top
    m["depth_from_pia_um"] = pd.to_numeric(m["Soma depth (µm)"], errors="coerce")
    m = m.rename(columns={"Mouse age": "age", "Mouse gender": "biological_sex", "Mouse": "donor_id"})
    top = top.fillna("")
    exc = top.str.contains(r"L\d", regex=True)
    m["class"] = np.where(exc, "Glutamatergic", "GABAergic")
    words = top.str.replace("/", ".", regex=False).str.split(" ")
    m["ttype"] = np.where(exc, words.str[:3].str.join(" "),
                          top.str.split(r"[^A-Za-z0-9]+", regex=True).apply(
                              lambda p: f"{p[0] if len(p) > 0 and p[0] else 'NA'} {p[1] if len(p) > 1 else 'NA'}"))
    counts = m["ttype"].value_counts()
    leave = set(counts[counts < 10].index) | {"", "NA NA", "nan NA"}
    m["ttype_kept"] = ~m["ttype"].isin(leave)
    if with_ephys:
        e = miniatlas_csv("data/m1_patchseq_ephys_features.csv")
        m = m.merge(e, left_on="Cell", right_on="cell id", how="left")
        m["input_resistance"] = np.log10(m["Input resistance (MOhm)"])
        m["rheobase_i"] = np.log10(m["Rheobase (pA)"].where(m["Rheobase (pA)"] > 0))
        m["sag"] = m["Sag ratio"] - 1
        m["threshold_v"] = m["AP threshold (mV)"]
        m["trough_v"] = m["AP threshold (mV)"] + m["Afterhyperpolarization (mV)"]
        m["v_baseline"] = m["Resting membrane potential (mV)"]
        m["width"] = np.log10(m["AP width (ms)"] * 1000)
    return m


# --- a faster IPFX reader (from entries/yang-2026-flexible/patchseq.py) -------------------------

class _Series:
    """The fields of a pynwb PatchClampSeries that IPFX reads, taken from the HDF5 group directly."""

    def __init__(self, group, h5):
        ntype = group.attrs["neurodata_type"]
        ntype = ntype.decode() if isinstance(ntype, bytes) else str(ntype)
        self.is_stimulus = ntype.endswith("StimulusSeries")
        self.clamp_mode = "VoltageClamp" if ntype.startswith("VoltageClamp") else (
            "CurrentClamp" if ntype.startswith(("CurrentClamp", "IZero")) else ntype)
        self.data = group["data"]
        self.conversion = float(self.data.attrs.get("conversion", 1.0))
        unit = self.data.attrs.get("unit", "")
        self.unit = unit.decode() if isinstance(unit, bytes) else str(unit)
        self.rate = float(group["starting_time"].attrs["rate"])
        desc = group.attrs.get("stimulus_description", "")
        self.stimulus_description = desc.decode() if isinstance(desc, bytes) else str(desc)

        def scalar(key):
            if key not in group:
                return None
            val = group[key][()]
            return float(np.ravel(val)[0]) if np.size(val) else None
        self.gain = scalar("gain")
        self.bias_current = scalar("bias_current")
        self.bridge_balance = scalar("bridge_balance")


def _fast_reader(base):
    """A subclass of an IPFX NWB reader that builds its sweep table from HDF5 without pynwb.

    pynwb builds an object for every group in the file, about a third of the time IPFX spends on a
    cell; IPFX itself reads only the sweep table and, per sweep, the data, conversion, unit, rate,
    gain, stimulus description, bias current and bridge balance of its two series, which this
    reader takes from the same HDF5 fields pynwb reads them from. ``check_fast_reader`` in the
    notebook compares the features it gives with those of IPFX's own reader."""

    class Fast(base):
        def load_nwb(self, nwb_file, load_into_memory=True):
            import h5py
            self.nwb_file = nwb_file
            h5 = h5py.File(nwb_file, "r")
            st = h5["general/intracellular_ephys/sweep_table"]
            numbers = st["sweep_number"][:]
            refs = st["series"][:]
            index = st["series_index"][:]
            self._by_sweep = {}
            start = 0
            for row, stop in enumerate(index):
                for ref in refs[start:stop]:
                    self._by_sweep.setdefault(int(numbers[row]), []).append(_Series(h5[ref], h5))
                start = stop
            self._h5 = h5
            self.nwb = None

        def _get_series(self, sweep_number, series_class):
            want_stimulus = series_class == self.STIMULUS
            found = [s for s in self._by_sweep.get(int(sweep_number), []) if s.is_stimulus == want_stimulus]
            if len(found) != 1:
                raise ValueError(f"Found {len(found)} {'stimulus' if want_stimulus else 'response'} series "
                                 f"for sweep number {sweep_number}.")
            return found[0]

        def get_sweep_attrs(self, sweep_number):
            rs = self._get_series(sweep_number, self.RESPONSE)
            attrs = {"gain": rs.gain, "stimulus_description": rs.stimulus_description,
                     "sweep_number": sweep_number, "clamp_mode": rs.clamp_mode}
            if rs.clamp_mode == "CurrentClamp":
                attrs.update(bias_current=rs.bias_current, bridge_balance=rs.bridge_balance)
            elif rs.clamp_mode != "VoltageClamp":
                raise ValueError(f"Must be response series {self.RESPONSE} ")
            return attrs

        @property
        def sweep_numbers(self):
            return np.unique(np.array(sorted(self._by_sweep), dtype=int))

    Fast.__name__ = "Fast" + base.__name__
    return Fast


def open_data_set(data, fast: bool = True):
    """The IPFX data set of a file, built as ``ipfx.dataset.create.create_ephys_data_set`` builds it;
    with ``fast``, its reader takes the sweeps from HDF5 directly (``_fast_reader``). ``data`` is
    the file's bytes, held in memory, or its URL, read by HTTP range requests with remfile (only
    the parts IPFX reads are fetched). The reader and ``_Series`` are taken from the registry's
    entry yang-2026-flexible (patchseq.py), which reads the same dandiset; ``check_reader`` in the
    mouse notebook compares the ways of reading on example files."""
    from ipfx.dataset.create import create_ephys_data_set, get_nwb_version, is_file_mies
    if isinstance(data, str):
        import remfile
        src = lambda: remfile.File(data)  # noqa: E731
    else:
        src = lambda: io.BytesIO(data)  # noqa: E731
    if not fast:
        return create_ephys_data_set(nwb_file=src())
    import ipfx.json_utilities as ju
    from ipfx.dataset.ephys_data_set import EphysDataSet
    from ipfx.dataset.hbg_nwb_data import HBGNWBData
    from ipfx.dataset.labnotebook import LabNotebookReaderIgorNwb
    from ipfx.dataset.mies_nwb_data import MIESNWBData
    from ipfx.stimulus import StimulusOntology
    if get_nwb_version(src())["major"] != 2:
        raise ValueError("Unsupported NWB version")
    ontology = StimulusOntology(ju.read(StimulusOntology.DEFAULT_STIMULUS_ONTOLOGY_FILE))
    if is_file_mies(src()):
        nwb_data = _fast_reader(MIESNWBData)(src(), LabNotebookReaderIgorNwb(src()), ontology)
    else:
        nwb_data = _fast_reader(HBGNWBData)(src(), ontology)
    return EphysDataSet(sweep_info=None, data=nwb_data)


def s3_url(asset: dict) -> str:
    """The S3 address the archive's download link of an asset redirects to."""
    for k in range(4):
        try:
            r = requests.head(f"{API}/assets/{asset['asset_id']}/download/", allow_redirects=False, timeout=60)
            return r.headers["Location"]
        except Exception:
            if k == 3:
                raise
    raise RuntimeError("unreachable")


def _cache_sweeps(ds):
    """Read each sweep's data and metadata from the file once: IPFX reads a sweep again for each
    step (QC, F-a, F-b); each call gets its own copy, as IPFX changes sweeps in place."""
    def memo(fn):
        store = {}

        def wrapped(sweep_number):
            if sweep_number not in store:
                store[sweep_number] = fn(sweep_number)
            d = store[sweep_number]
            return {k: (v.copy() if isinstance(v, (np.ndarray, dict)) else v) for k, v in d.items()}
        return wrapped
    ds.get_sweep_data = memo(ds.get_sweep_data)
    ds._data.get_sweep_metadata = memo(ds._data.get_sweep_metadata)


def _drop_failed_long_squares(ds):
    """IPFX ``drop_failed_sweeps``, with the sweep QC computed for the long squares only."""
    import ipfx.qc_feature_evaluator as qcp
    import ipfx.sweep_props as sweep_props
    from ipfx.qc_feature_extractor import check_sweep_integrity, current_clamp_sweep_qc_features
    from ipfx.qc_feature_extractor import current_clamp_sweep_stim_features
    from ipfx.stimulus import StimulusOntology
    ont = ds.ontology
    tab = ds.filtered_sweep_table(clamp_mode=ds.CURRENT_CLAMP, stimuli=ont.long_square_names,
                                  stimuli_exclude=["Test", "Search"])
    feats = []
    for info in tab.to_dict(orient="records"):
        f = dict(info)
        sweep = ds.sweep(info["sweep_number"])
        tags = check_sweep_integrity(sweep, False)
        f["tags"] = tags
        f.update(current_clamp_sweep_stim_features(sweep))
        if not tags:
            f.update(current_clamp_sweep_qc_features(sweep, False))
        feats.append(f)
    sweep_props.drop_tagged_sweeps(feats)
    sweep_props.remove_sweep_feature("tags", feats)
    states = qcp.qc_sweeps(StimulusOntology.default(), feats, qcp.load_default_qc_criteria())
    sweep_props.assign_sweep_states(states, feats)
    ds.sweep_info = feats


def _num(x):
    try:
        v = float(x)
    except (TypeError, ValueError):
        return np.nan
    return v


def _pack(res, spikes_of_rheo, prefix: str) -> dict:
    out = {f"{prefix}{k}": _num(res.get(k)) for k in FEATURES}
    hero = res.get("hero_sweep")
    for k in HERO:
        out[f"{prefix}hero_{k}"] = _num(hero.get(k)) if hero is not None else np.nan
    sp = spikes_of_rheo
    for k in RHEO:
        out[f"{prefix}rheo_{k}"] = _num(sp.get(k)) if sp is not None else np.nan
    return out


def _features_fa(ds) -> tuple[dict, list]:
    """Reading F-a, the code's 4b-ephys-analysis.ipynb."""
    import ipfx.stimulus_protocol_analysis as spa
    from ipfx.epochs import get_stim_epoch
    from ipfx.feature_extractor import SpikeFeatureExtractor, SpikeTrainFeatureExtractor
    tab = ds.filtered_sweep_table(stimuli=ds.ontology.long_square_names)
    tab = tab[(tab["passed"] == True) & (tab["clamp_mode"] == "CurrentClamp")]  # noqa: E712
    good = []
    for sn in tab["sweep_number"]:
        try:
            ds.sweep_set(sn).sweeps[0]
            good.append(sn)
        except Exception:
            pass
    ss = ds.sweep_set(good)
    ss.select_epoch("recording")
    ss.align_to_start_of_epoch("experiment")
    si, ei = get_stim_epoch(ss.i[0])
    st, et = ss.t[0][si], ss.t[0][ei]
    lsa = spa.LongSquareAnalysis(SpikeFeatureExtractor(start=st, end=et, filter=1),
                                 SpikeTrainFeatureExtractor(start=st, end=et, baseline_interval=0.05),
                                 subthresh_min_amp=-100.0)
    r = lsa.analyze(ss)
    rs = r["rheobase_sweep"]
    sp = r["spikes_set"][rs.name].iloc[0] if rs is not None and len(r["spikes_set"][rs.name]) else None
    sweeps = []
    tab_sw = r["sweeps"]
    for idx in range(len(ss.sweeps)):
        spk = r["spikes_set"][idx]
        n = len(spk)
        sweeps.append({"sweep_number": int(good[idx]), "stim_amp": _num(tab_sw.iloc[idx].get("stim_amp")),
                       "avg_rate": _num(tab_sw.iloc[idx].get("avg_rate")), "n_spikes": n,
                       "last_spike_t": float(spk["threshold_t"].max() - st) if n else np.nan,
                       "stim_dur": float(et - st)})
    return _pack(r, sp, "fa_"), sweeps


def _features_fb(ds) -> dict:
    """Reading F-b, IPFX's extract_cell_long_square_features with its defaults."""
    import ipfx.data_set_features as dsf
    f, state = dsf.extract_cell_long_square_features(ds)
    if (state or {}).get("failed_fx") or not isinstance(f, dict) or not f:
        raise ValueError(f"F-b extraction failed: {(state or {}).get('fail_fx_message')}")
    rs = f.get("rheobase_sweep") or {}
    spikes = rs.get("spikes") or []
    return _pack(f, spikes[0] if spikes else None, "fb_")


def extract_seal(asset: dict) -> dict:
    """The session start time and the seal resistance of one file, read by HTTP range requests with
    h5py alone: IPFX's ``extract_clamp_seal`` (``measure_seal`` on the last voltage-clamp sweep of the
    ontology's seal stimulus, EXTPCllATT), with the scaling of IPFX's ``get_sweep_data``. The mouse
    notebook checks it against IPFX's ``cell_qc_features`` on the files it extracts in full."""
    warnings.filterwarnings("ignore")
    rec = {"path": asset["path"], "session": asset["session"], "subject": asset["subject"], "error": ""}
    try:
        import h5py
        import remfile
        from ipfx.qc_features import measure_seal
        with h5py.File(remfile.File(s3_url(asset)), "r") as h5:
            v = np.ravel(h5["session_start_time"][()])[0]
            rec["session_start_time"] = v.decode() if isinstance(v, bytes) else str(v)
            st = h5["general/intracellular_ephys/sweep_table"]
            numbers, refs, index = st["sweep_number"][:], st["series"][:], st["series_index"][:]
            by_sweep, start = {}, 0
            for row, stop in enumerate(index):
                for ref in refs[start:stop]:
                    by_sweep.setdefault(int(numbers[row]), []).append(h5[ref])
                start = stop
            seal = []
            for sn in sorted(by_sweep):
                groups = by_sweep[sn]
                types = [g.attrs["neurodata_type"] for g in groups]
                types = [t.decode() if isinstance(t, bytes) else str(t) for t in types]
                desc = groups[0].attrs.get("stimulus_description", b"")
                desc = desc.decode() if isinstance(desc, bytes) else str(desc)
                if desc.startswith("EXTPCllATT") and "VoltageClampSeries" in types and "VoltageClampStimulusSeries" in types:
                    seal.append(sn)
            if not seal:
                raise ValueError("no seal sweep")
            groups = by_sweep[seal[-1]]
            types = [g.attrs["neurodata_type"] for g in groups]
            types = [t.decode() if isinstance(t, bytes) else str(t) for t in types]
            if types.count("VoltageClampSeries") != 1:
                raise ValueError(f"{types.count('VoltageClampSeries')} response series for the seal sweep")
            stim = groups[types.index("VoltageClampStimulusSeries")]
            resp = groups[types.index("VoltageClampSeries")]
            vs = stim["data"][:] * float(stim["data"].attrs.get("conversion", 1.0)) * 1.0e3
            ia = resp["data"][:] * float(resp["data"].attrs.get("conversion", 1.0)) * 1.0e12
            rate = float(stim["starting_time"].attrs["rate"])
            t = np.arange(len(vs)) / rate
            rec["qc_seal_gohm"] = _num(measure_seal(vs, ia, t))
    except Exception as exc:
        rec["error"] = f"{type(exc).__name__}: {exc}"[:300]
    return rec


def extract_qc(asset: dict) -> dict:
    """The session start time and IPFX's cell QC features of one file, read by HTTP range requests
    (only the header, the lab notebook and the test sweeps are fetched)."""
    warnings.filterwarnings("ignore")
    logging.disable(logging.WARNING)
    rec = {"path": asset["path"], "session": asset["session"], "subject": asset["subject"], "error": "", "error_qc": ""}
    try:
        import h5py
        import remfile
        from ipfx.qc_feature_extractor import cell_qc_features
        url = s3_url(asset)
        with h5py.File(remfile.File(url), "r") as h5:
            v = np.ravel(h5["session_start_time"][()])[0]
            rec["session_start_time"] = v.decode() if isinstance(v, bytes) else str(v)
        ds = open_data_set(url, True)
        try:
            qc, _tags = cell_qc_features(ds)
            for k in ("seal_gohm", "recording_date", "initial_access_resistance_mohm", "input_resistance_mohm"):
                rec[f"qc_{k}"] = qc.get(k) if k == "recording_date" else _num(qc.get(k))
        except Exception as exc:
            rec["error_qc"] = f"{type(exc).__name__}: {exc}"[:200]
    except Exception as exc:
        rec["error"] = f"{type(exc).__name__}: {exc}"[:300]
    return rec


def extract_cell(asset: dict, fast: bool = True, remote: bool = False, with_fb: bool = True) -> dict:
    """Stream one NWB file into memory (never to disk) and compute what the notebooks need. With
    ``remote``, only the parts read are fetched, by HTTP range requests."""
    warnings.filterwarnings("ignore")
    logging.disable(logging.WARNING)
    rec = {"path": asset["path"], "session": asset["session"], "subject": asset["subject"], "error_fa": "",
           "error_fb": "", "error_qc": "", "error": ""}
    try:
        import h5py
        from ipfx.qc_feature_extractor import cell_qc_features
        if remote:
            data = s3_url(asset)
            import remfile
            fh = remfile.File(data)
        else:
            data = _get(f"{API}/assets/{asset['asset_id']}/download/")
            fh = io.BytesIO(data)
        with h5py.File(fh, "r") as h5:
            v = np.ravel(h5["session_start_time"][()])[0]
            rec["session_start_time"] = v.decode() if isinstance(v, bytes) else str(v)
            g = h5["general"]
            for key, path in (("subject_id", "subject/subject_id"), ("species", "subject/species"),
                              ("nwb_session_id", "session_id")):
                val = g[path][()] if path in g else b""
                rec[key] = val.decode() if isinstance(val, bytes) else str(val)
        ds = open_data_set(data, fast)
        del data
        try:
            qc, _tags = cell_qc_features(ds)
            for k in ("seal_gohm", "recording_date", "initial_access_resistance_mohm", "input_resistance_mohm"):
                rec[f"qc_{k}"] = qc.get(k) if k == "recording_date" else _num(qc.get(k))
        except Exception as exc:
            rec["error_qc"] = f"{type(exc).__name__}: {exc}"[:200]
        _cache_sweeps(ds)
        _drop_failed_long_squares(ds)
        try:
            fa, sweeps = _features_fa(ds)
            rec.update(fa)
            rec["sweeps"] = sweeps
        except Exception as exc:
            rec["error_fa"] = f"{type(exc).__name__}: {exc}"[:200]
        try:
            if with_fb:
                rec.update(_features_fb(ds))
        except Exception as exc:
            rec["error_fb"] = f"{type(exc).__name__}: {exc}"[:200]
    except Exception as exc:
        rec["error"] = f"{type(exc).__name__}: {exc}"[:300]
    finally:
        try:
            from ipfx.dataset.ephys_nwb_data import EphysNWBData
            EphysNWBData._get_series.cache_clear()
        except Exception:
            pass
        import gc
        gc.collect()
    return rec


def _init():
    warnings.filterwarnings("ignore")
    logging.disable(logging.WARNING)


def extract_all(assets: list[dict], workers: int = 4, chunk: int = 400, progress: int = 500,
                remote: bool = False, qc_only: bool = False, seal_only: bool = False, with_fb: bool = True) -> list[dict]:
    """``extract_cell`` (or, with ``qc_only``, ``extract_qc``) over the assets in forked worker
    processes, a fresh pool for every ``chunk`` files; a file whose worker failed is recorded with
    an error."""
    from concurrent.futures import ProcessPoolExecutor, as_completed
    out = {}
    done = 0
    for start in range(0, len(assets), chunk):
        batch = assets[start:start + chunk]
        with ProcessPoolExecutor(max_workers=workers, initializer=_init, mp_context=mp.get_context("fork")) as ex:
            futs = {(ex.submit(extract_seal, a) if seal_only else ex.submit(extract_qc, a) if qc_only
                     else ex.submit(extract_cell, a, True, remote, with_fb)): a for a in batch}
            for fut in as_completed(futs):
                a = futs[fut]
                try:
                    out[a["path"]] = fut.result()
                except Exception as exc:
                    out[a["path"]] = {"path": a["path"], "session": a["session"], "subject": a["subject"],
                                      "error": f"worker: {exc}"[:300]}
                done += 1
                if progress and done % progress == 0:
                    print(f"  {done}/{len(assets)} files", flush=True)
    return [out[a["path"]] for a in assets]


def features_table(recs: list[dict]) -> pd.DataFrame:
    df = pd.DataFrame([{k: v for k, v in r.items() if k != "sweeps"} for r in recs])
    for col in ("error", "error_fa", "error_fb", "error_qc"):
        if col not in df:
            df[col] = ""
        df[col] = df[col].fillna("")
    return df


def break_in_hours(df: pd.DataFrame, time_col: str, donor_col: str) -> pd.Series:
    """Hours since the donor's first recorded cell (Methods, Associations, paragraph 2)."""
    t = pd.to_datetime(df[time_col], utc=True, errors="coerce", format="mixed")
    first = t.groupby(df[donor_col]).transform("min")
    return (t - first).dt.total_seconds() / 3600.0


# --- linear mixed models with random intercepts -----------------------------------------------------

def _design(df: pd.DataFrame, fixed: list[str]) -> tuple[np.ndarray, list[str]]:
    """Treatment-coded design matrix with an intercept; a term "scale(x)" is x standardised."""
    cols, names = [np.ones(len(df))], ["(Intercept)"]
    for term in fixed:
        if term.startswith("scale(") and term.endswith(")"):
            x = df[term[6:-1]].astype(float).to_numpy()
            cols.append((x - x.mean()) / x.std(ddof=1))
            names.append(term)
        elif term.startswith("C(") and term.endswith(")"):
            var = term[2:-1]
            levels = sorted(df[var].astype(str).unique())
            for lev in levels[1:]:
                cols.append((df[var].astype(str) == lev).to_numpy(float))
                names.append(f"{var}[{lev}]")
        else:
            cols.append(df[term].astype(float).to_numpy())
            names.append(term)
    return np.column_stack(cols), names


def fit_lmm(y: np.ndarray, X: np.ndarray, groups: list[np.ndarray], reml: bool = False) -> dict:
    """ML (or, with ``reml``, REML) fit of y = X b + sum_k Z_k u_k + e with independent random
    intercepts u_k ~ N(0, s_k^2), by minimising lme4's profiled deviance (or REML criterion) over
    theta_k = s_k / s (sparse matrices, so that a grouping factor may have thousands of levels)."""
    from scipy import sparse
    from scipy.sparse.linalg import splu
    n, p = X.shape
    Zs, sizes = [], []
    for g in groups:
        codes, uniq = pd.factorize(pd.Series(g).astype(str))
        Zs.append(sparse.csr_matrix((np.ones(n), (np.arange(n), codes)), shape=(n, len(uniq))))
        sizes.append(len(uniq))
    Z = sparse.hstack(Zs).tocsc() if Zs else sparse.csc_matrix((n, 0))
    ZtZ = (Z.T @ Z).tocsc()
    ZtX, Zty = np.asarray(Z.T @ X), np.asarray(Z.T @ y)
    XtX, Xty = X.T @ X, X.T @ y
    q = Z.shape[1]

    def solve(theta):
        lam = np.repeat(theta, sizes)
        Lam = sparse.diags(lam)
        A = (Lam @ ZtZ @ Lam + sparse.identity(q)).tocsc()
        lu = splu(A, permc_spec="MMD_AT_PLUS_A")
        logdet = np.sum(np.log(np.abs(lu.U.diagonal())))
        rhs = np.column_stack([lam[:, None] * ZtX, lam * Zty])
        sol = lu.solve(rhs)
        XtVX = XtX - (lam[:, None] * ZtX).T @ sol[:, :p]
        beta = np.linalg.solve(XtVX, Xty - (lam[:, None] * ZtX).T @ sol[:, p])
        u = sol[:, p] - sol[:, :p] @ beta
        b = lam * u
        r2 = np.sum((y - X @ beta - Z @ b) ** 2) + np.sum(u ** 2)
        if reml:
            dev = logdet + np.linalg.slogdet(XtVX)[1] + (n - p) * (1 + np.log(2 * np.pi * r2 / (n - p)))
        else:
            dev = logdet + n * (1 + np.log(2 * np.pi * r2 / n))
        return dev, beta, r2, XtVX, b

    if len(groups) == 1:
        # one variance ratio: a bounded search over a grid, then refined, so a boundary minimum is not taken for the optimum
        grid = np.concatenate([[0.0], np.logspace(-3, 1.5, 46)])
        devs = [solve(np.array([g]))[0] for g in grid]
        k = int(np.argmin(devs))
        lo, hi = grid[max(k - 1, 0)], grid[min(k + 1, len(grid) - 1)]
        res = optimize.minimize_scalar(lambda t: solve(np.array([t]))[0], bounds=(lo, hi), method="bounded",
                                       options={"xatol": 1e-6})
        theta = np.array([res.x]) if res.fun <= devs[k] else np.array([grid[k]])
    elif groups:
        best = None
        for start in (1.0, 0.3, 0.1):
            res = optimize.minimize(lambda t: solve(t)[0], np.full(len(groups), start), method="L-BFGS-B",
                                    bounds=[(0, None)] * len(groups))
            if best is None or res.fun < best.fun:
                best = res
        theta = best.x
    else:
        theta = np.zeros(0)
    dev, beta, r2, XtVX, b = solve(theta)
    sigma2 = r2 / (n - p) if reml else r2 / n
    cov = sigma2 * np.linalg.inv(XtVX)
    se = np.sqrt(np.diag(cov))
    z = beta / se
    return {"beta": beta, "se": se, "p": 2 * stats.norm.sf(np.abs(z)), "sigma2": sigma2,
            "re_var": (theta ** 2) * sigma2, "theta": theta, "deviance": dev, "loglik": -dev / 2, "n": n,
            "X": X, "b": b}


def r2_nakagawa(fit: dict) -> tuple[float, float]:
    """Marginal and conditional R2 of Nakagawa et al. for random-intercept models (MuMIn)."""
    vf = np.var(fit["X"] @ fit["beta"], ddof=1)
    vr = float(np.sum(fit["re_var"]))
    tot = vf + vr + fit["sigma2"]
    return vf / tot, (vf + vr) / tot


def lmm(df: pd.DataFrame, response: str, fixed: list[str], random: list[str], reml: bool = False) -> dict:
    """Fit ``response ~ fixed + (1|r) for r in random`` on the rows of df (complete cases); a
    response "scale(x)" is standardised."""
    if response.startswith("scale("):
        yv = df[response[6:-1]].astype(float).to_numpy()
        y = (yv - yv.mean()) / yv.std(ddof=1)
    else:
        y = df[response].astype(float).to_numpy()
    X, names = _design(df, fixed)
    fit = fit_lmm(y, X, [df[r].to_numpy() for r in random], reml=reml)
    fit["names"] = names
    fit["random"] = list(random)
    return fit


def coef(fit: dict, name: str) -> tuple[float, float, float]:
    i = fit["names"].index(name)
    return float(fit["beta"][i]), float(fit["se"][i]), float(fit["p"][i])


def variance_partition(df: pd.DataFrame, response: str, fixed: list[str], donor: str, reading: str) -> pd.DataFrame:
    """R2 of each fixed term: marginal R2 of the full model minus that of a reduced model, and the
    donor's share, conditional minus marginal R2 of the full model (Methods, Quantification).
    Reading "R-a" replaces the term by a random intercept on its values; "R-b" drops it (the code).
    For a continuous term whose values are all distinct (seal resistance in the human cells), the
    random intercept of R-a cannot be told from the residual, so R-a gives what R-b gives; the two
    differ for categorical terms and for continuous terms with repeated values (depth; break-in time in
    the mouse cells, zero for each animal's first cell)."""
    full = lmm(df, response, fixed, [donor])
    fm, fc = r2_nakagawa(full)
    rows = []
    for term in fixed:
        rest = [t for t in fixed if t != term]
        if reading == "R-a":
            var = term[6:-1] if term.startswith("scale(") else term[2:-1] if term.startswith("C(") else term
            red = lmm(df, response, rest, [donor, var])
        else:
            red = lmm(df, response, rest, [donor])
        tm, _tc = r2_nakagawa(red)
        rows.append({"term": term, "R2_pct": 100 * (fm - tm)})
    rows.append({"term": "donor", "R2_pct": 100 * (fc - fm)})
    out = pd.DataFrame(rows)
    out.attrs.update(marginal=fm, conditional=fc, n=full["n"])
    return out
