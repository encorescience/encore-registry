"""Loading and measures for the reproduction of Yang (2026) on DANDI:000020.

Where each parameter comes from:

- DANDISET, VERSION: the version the paper cites (Methods, Dataset and animals: "DANDI dandiset
  000020, version 0.210913.1639"); it is also the only published version.
- The IPFX calls: the claims file, table1-phenotype-spaces, reading (1a): IPFX's per-regime cell
  feature extractors (extract_cell_long_square_features, extract_cell_ramp_features,
  extract_cell_short_square_features, the parts of extract_data_set_features), flattened as the
  paper's split-half script does (scripts/q1_split_half_long_square.py, _pack_long_square_features
  and pack_cell_record: the cell feature record plus the nested feature dictionaries without the
  spike and sweep lists). The sweep-level features of extract_data_set_features are not computed;
  no claim uses them.
- The epoch repair (empty epoch fields dropped before IPFX builds a sweep) and the use of sweeps with
  both an experiment and a stim epoch only: the claims file (table1-phenotype-spaces), from the
  paper's repair_nwb_epochs and its filtered get_sweep_numbers (q1_split_half_long_square.py).
- Usable stimulus window: a sweep enters only when its stim epoch has an offset after its onset.
  Many long-square sweeps (the rheobase search) were stopped during the stimulus; IPFX finds
  no stimulus end in them and its long-square analysis then fails for the whole cell. The Methods
  say "only sweeps with a usable stimulus window contributed features"; this is read as excluding
  such sweeps (an assumption). The code's literal test, an experiment and a stim epoch present, is
  also run on a fixed one-in-three sample of the cells that have such a sweep (extract_cell,
  rec["literal"]).
- Subthreshold minimum amplitude of the long squares: as the paper's split-half script computes it
  (q1_split_half_long_square.py, main extraction): from the coarse long squares' stimulus_amplitude
  when the sweep table has that column, else -100. IPFX 2.2.0's NWB readers give no such column, so
  it is -100 in every file. IPFX's own default (extract_cell_long_square_features with no minimum,
  as extract_data_set_features calls it) reads the column for a cell with coarse long squares and
  fails; that default is also run on those cells (rec["default_lp"]).
- extract_ok: 1 when at least one regime's extraction succeeded; this is how IPFX's own
  extract_data_set_features sets the cell state (failed only when every part failed). An
  assumption, as the script that ran IPFX on all cells is not in the paper's code.
- Split halves: the claims file (split-half-reliability), from q1_split_half_long_square.py
  (at least four usable long squares, at least two sweeps per half, candidate order odd/even,
  sweep-number interleaved, amplitude interleaved, random; the subthreshold minimum amplitude from
  the coarse long squares). The random candidate is drawn, as in the paper's code, from a generator
  made for each cell with seed 0 (the criterion: "random (seed 0)"); since the draw depends only on
  the number of sweeps, the seed fixes one split pattern per sweep count, and the claim's seed and
  four more are run as variants.
- A file without any sweep of one regime: IPFX raises IndexError when asked for its sweeps; each
  regime is extracted alone, so the other regimes are kept, as IPFX's extract_data_set_features
  treats a regime whose extraction fails.
- Missing rule (at most 30% missing, nonzero variance), mean imputation, z-score with the population
  SD, PCA by SVD, k80: the Methods (Protocol-resolved cellular phenotype) via the claims file.
- Spearman with ordinal ranks np.argsort(np.argsort(x)): the claims file (from the paper's code).
- Random generators: seeded from the claim (protocol), not with seed 0 as in the paper's code; the
  seed cannot change an outcome beyond the spread reported over five seeds. The one exception is
  the random split candidate above, whose seed 0 the criterion states.
"""

from __future__ import annotations

import io
import logging
import zlib
import os
import time
import warnings
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import requests

DANDISET = "000020"
VERSION = "0.210913.1639"
API = "https://api.dandiarchive.org/api"

REGIMES = ("long_pulse", "ramp", "brief_pulse")
PREFIX = {"long_pulse": "feat.long_squares.", "ramp": "feat.ramps.", "brief_pulse": "feat.short_squares."}

SKIP_FEATURE_KEYS = {"spikes", "sweeps", "spiking_sweeps", "subthreshold_sweeps",
                     "subthreshold_membrane_property_sweeps", "common_amp_sweeps"}
LONG_RECORD = {"vrest", "ri", "sag", "tau", "vm_for_sag", "f_i_curve_slope", "adaptation", "latency",
               "avg_isi"}
RECORD_SUFFIX = {"_long_square": "long_squares", "_ramp": "ramps", "_short_square": "short_squares"}
MIN_USABLE = 4
MIN_SWEEPS_PER_HALF = 2
LITERAL_SAMPLE = 3  # the literal filter is run on the cells with a stopped long square whose crc32(stem) % 3 == 0


# --- archive -----------------------------------------------------------------------------------

def list_assets() -> list[dict]:
    """All assets of the pinned version, from the DANDI REST API."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=120)
        r.raise_for_status()
        js = r.json()
        out += js["results"]
        url = js["next"]
    return out


def version_info() -> dict:
    return requests.get(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/info/", timeout=120).json()


def blob_url(asset: dict) -> str:
    """The asset's blob in the archive's S3 bucket (the address its download link redirects to).
    Plain HTTP: the files are public, and TLS decryption cost a fifth of the CPU time per file;
    the length of every file read is checked against the archive's size."""
    b = asset["blob"]
    return f"http://dandiarchive.s3.amazonaws.com/blobs/{b[:3]}/{b[3:6]}/{b}"


def fetch(asset: dict) -> io.BytesIO:
    """Stream one NWB file into memory (never to disk)."""
    for attempt in range(5):
        try:
            r = requests.get(blob_url(asset), timeout=300)
            r.raise_for_status()
            if len(r.content) != asset["size"]:
                raise IOError(f"read {len(r.content)} bytes of {asset['size']}")
            return io.BytesIO(r.content)
        except Exception:
            if attempt == 4:
                raise
            time.sleep(2 + 3 * attempt)


# --- IPFX feature extraction --------------------------------------------------------------------

def _as_float(value):
    try:
        num = float(value)
    except (TypeError, ValueError):
        return None
    return None if num != num else num


def _flatten(prefix, obj, out):
    if obj is None:
        return
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in SKIP_FEATURE_KEYS:
                continue
            _flatten(f"{prefix}{k}.", v, out)
        return
    num = _as_float(obj)
    if num is not None:
        out[prefix.rstrip(".")] = num


def _pack_cell_record(cell_record, rec):
    for key, value in cell_record.items():
        num = _as_float(value)
        if num is None:
            continue
        proto, name = None, key
        for suffix, protocol in RECORD_SUFFIX.items():
            if key.endswith(suffix):
                proto, name = protocol, key[: -len(suffix)]
                break
        if proto is None:
            if key in LONG_RECORD:
                proto = "long_squares"
            else:
                continue
        rec[f"feat.{proto}.{name}"] = num


def pack_features(cell_features: dict) -> dict:
    """Flatten IPFX cell features as the paper's code does (record first, then nested dicts)."""
    from ipfx.feature_record import build_cell_feature_record
    rec: dict = {}
    full = {k: (cell_features.get(k) or {}) for k in ("long_squares", "ramps", "short_squares")}
    try:
        _pack_cell_record(build_cell_feature_record(full), rec)
    except Exception:
        # one regime's record can fail (e.g. a rheobase sweep without spikes); pack each alone
        for k in full:
            part = {kk: (full[kk] if kk == k else {}) for kk in full}
            try:
                _pack_cell_record(build_cell_feature_record(part), rec)
            except Exception:
                pass
    _flatten("feat.", {k: v for k, v in cell_features.items() if v}, rec)
    return rec


def _repair_epochs():
    from ipfx.sweep import Sweep
    if getattr(Sweep.__init__, "_epoch_repair", False):
        return
    original = Sweep.__init__

    def patched(self, t, v, i, clamp_mode, sampling_rate, sweep_number=None, epochs=None):
        if epochs:
            epochs = {k: val for k, val in epochs.items() if val is not None}
        original(self, t, v, i, clamp_mode, sampling_rate, sweep_number=sweep_number, epochs=epochs)

    patched._epoch_repair = True
    Sweep.__init__ = patched


def _candidate_splits(sns, rng, amps):
    """Candidate halves in the paper's order (q1_split_half_long_square.py, candidate_splits)."""
    sns = [int(s) for s in sns]
    out = []
    out.append((sorted(s for s in sns if s % 2 == 0), sorted(s for s in sns if s % 2 == 1),
                "odd_even_sweep_number"))
    s_sorted = sorted(sns)
    out.append((s_sorted[0::2], s_sorted[1::2], "interleaved_index"))
    if amps:
        ordered = [s for s, _a in sorted(((s, amps.get(s, 0.0)) for s in sns), key=lambda t: (t[1], t[0]))]
        out.append((ordered[0::2], ordered[1::2], "amplitude_interleaved"))
    mid = max(MIN_SWEEPS_PER_HALF, len(s_sorted) // 2)
    if rng is not None and len(s_sorted) - mid >= MIN_SWEEPS_PER_HALF:
        perm = rng.permutation(len(s_sorted))
        out.append((sorted(int(s_sorted[i]) for i in perm[:mid]), sorted(int(s_sorted[i]) for i in perm[mid:]),
                    "random"))
    seen, uniq = set(), []
    for a, b, rule in out:
        if len(a) < MIN_SWEEPS_PER_HALF or len(b) < MIN_SWEEPS_PER_HALF:
            continue
        key = (tuple(a), tuple(b))
        if key in seen:
            continue
        seen.add(key)
        uniq.append((a, b, rule))
    return uniq


class _Series:
    """The attributes of a PatchClampSeries that IPFX reads, taken from the HDF5 group."""

    def __init__(self, g):
        def get(name):
            return float(np.asarray(g[name][()]).ravel()[0]) if name in g else None
        self.neurodata_type = g.attrs["neurodata_type"]
        if isinstance(self.neurodata_type, bytes):
            self.neurodata_type = self.neurodata_type.decode()
        self.data = g["data"]
        self.conversion = g["data"].attrs.get("conversion", 1.0)
        self.unit = g["data"].attrs.get("unit")
        self.rate = g["starting_time"].attrs["rate"]
        self.stimulus_description = g.attrs.get("stimulus_description")
        self._get = get

    gain = property(lambda self: self._get("gain"))
    bias_current = property(lambda self: self._get("bias_current"))
    bridge_balance = property(lambda self: self._get("bridge_balance"))


def _fast_data_class():
    """MIESNWBData reading the series straight from HDF5 instead of building every pynwb object
    (pynwb's read took 40% of the time per file). get_sweep_data, units and scaling are IPFX's own;
    only the lookup of a sweep's series is replaced. Whether it gives the same features as the
    pynwb path is checked in the notebook on a sample of files (fast=False)."""
    import h5py
    from ipfx.dataset.mies_nwb_data import MIESNWBData

    class FastMIESNWBData(MIESNWBData):
        def load_nwb(self, nwb_file=None, load_into_memory=None):
            self.nwb_file = nwb_file
            self._h5 = h5py.File(nwb_file, "r")
            st = self._h5["general/intracellular_ephys/sweep_table"]
            refs, sns = st["series"][()], st["sweep_number"][()]
            self._by_sweep = {}
            for ref, sn in zip(refs, sns):
                self._by_sweep.setdefault(int(sn), []).append(_Series(self._h5[ref]))
            self.nwb = None

        def _get_series(self, sweep_number, series_class):
            kinds = ({"VoltageClampStimulusSeries", "CurrentClampStimulusSeries"} if series_class == self.STIMULUS
                     else {"VoltageClampSeries", "CurrentClampSeries"})
            match = [x for x in self._by_sweep.get(int(sweep_number), []) if x.neurodata_type in kinds]
            if len(match) != 1:
                raise ValueError(f"{len(match)} series for sweep {sweep_number}")
            return match[0]

        def get_sweep_attrs(self, sweep_number):
            rs = self._get_series(sweep_number, self.RESPONSE)
            if rs.neurodata_type == "VoltageClampSeries":
                return {"gain": rs.gain, "stimulus_description": rs.stimulus_description,
                        "sweep_number": sweep_number, "clamp_mode": "VoltageClamp"}
            return {"gain": rs.gain, "stimulus_description": rs.stimulus_description,
                    "sweep_number": sweep_number, "bias_current": rs.bias_current,
                    "bridge_balance": rs.bridge_balance, "clamp_mode": "CurrentClamp"}

        def get_sweep_data(self, sweep_number):
            # memoized: IPFX builds the same sweep several times per cell (nothing writes to the arrays)
            cache = self.__dict__.setdefault("_data_cache", {})
            if sweep_number not in cache:
                cache[sweep_number] = super().get_sweep_data(sweep_number)
            return cache[sweep_number]

        def get_sweep_metadata(self, sweep_number):
            cache = self.__dict__.setdefault("_meta_cache", {})
            if sweep_number not in cache:
                cache[sweep_number] = super().get_sweep_metadata(sweep_number)
            return dict(cache[sweep_number])

        def get_stimulus_name(self, stim_code):
            cache = self.__dict__.setdefault("_name_cache", {})
            if stim_code not in cache:
                cache[stim_code] = super().get_stimulus_name(stim_code)
            return cache[stim_code]

        @property
        def sweep_numbers(self):
            return np.unique(list(self._by_sweep))

    return FastMIESNWBData


def _fast_notebook_class():
    """IPFX's lab notebook reader with its row loop vectorized (same rule: the last non-NaN value
    of the column among the rows of the sweep whose enable flag, when there is one, is 1)."""
    from ipfx.dataset.labnotebook import LabNotebookReaderIgorNwb

    class FastNotebook(LabNotebookReaderIgorNwb):
        def get_numeric_value(self, name, data_col, sweep_col, enable_col, sweep_num, default_val):
            data = self.val_number
            swp = data[:, sweep_col, 0].astype(float)
            ok = ~np.isnan(swp)
            ok[ok] = np.trunc(swp[ok]).astype(np.int64) == int(sweep_num)
            if enable_col is not None:
                ok &= data[:, enable_col, 0] == 1.0
            val = data[:, data_col, 0].astype(float)
            ok &= ~np.isnan(val)
            idx = np.flatnonzero(ok)
            return data[idx[-1], data_col, 0] if idx.size else default_val

    return FastNotebook


def open_data_set(buf, fast=True):
    """An IPFX EphysDataSet on an in-memory NWB file; fast=False uses IPFX's own pynwb reader."""
    from ipfx.dataset.create import create_ephys_data_set
    if not fast:
        return create_ephys_data_set(nwb_file=buf)
    from ipfx.dataset.ephys_data_set import EphysDataSet
    from ipfx.stimulus import StimulusOntology
    import ipfx.dataset.create as cr
    if not cr.is_file_mies(buf):
        return create_ephys_data_set(nwb_file=buf)
    ontology = StimulusOntology(cr.ju.read(StimulusOntology.DEFAULT_STIMULUS_ONTOLOGY_FILE))
    has_any = ontology.stimulus_has_any_tags
    memo = {}

    def has_any_memo(stim, tags, tag_type=None):
        # the same lookup, memoized: IPFX repeats it for every sweep at every sweep selection
        key = (stim, tuple(tags), tag_type)
        if key not in memo:
            memo[key] = has_any(stim, tags, tag_type=tag_type)
        return memo[key]

    ontology.stimulus_has_any_tags = has_any_memo
    data = _fast_data_class()(buf, _fast_notebook_class()(buf), ontology)
    return EphysDataSet(sweep_info=None, data=data)


def extract_cell(asset: dict, split_seed, do_split: bool = True, usable_window: bool = True,
                 fast: bool = True) -> dict:
    """Everything the analysis needs from one NWB file: metadata, IPFX cell features per regime,
    split-half long-square features, and a few checks of units, rates and clocks.

    split_seed is one seed or a list of seeds; the first decides the split kept as the main one, and
    each seed's random candidate is recorded (the other candidates do not depend on it). For a cell
    with a long square stopped during the stimulus, the long-square features are also extracted with
    the literal filter (rec["literal"]) when crc32 of its file stem is divisible by LITERAL_SAMPLE, a fixed
    one-in-three sample that keeps the notebook within its time limit; for a cell without such a sweep the
    two filters keep the same sweeps."""
    warnings.filterwarnings("ignore")
    logging.disable(logging.CRITICAL)
    os.environ.setdefault("HDF5_USE_FILE_LOCKING", "FALSE")
    import h5py
    _repair_epochs()
    from ipfx.data_set_features import (extract_cell_long_square_features, extract_cell_ramp_features,
                                        extract_cell_short_square_features,
                                        select_subthreshold_min_amplitude)
    path = asset["path"]
    ds = buf = None
    rec = {"path": path, "file_stem": os.path.basename(path)[:-4], "size": asset["size"], "extract_ok": 0,
           "error": "", "features": {}, "split": None, "state": {}, "fail_msg": {}, "literal": None}
    seeds = list(split_seed) if isinstance(split_seed, (list, tuple)) else [split_seed]
    t0 = time.time()
    try:
        buf = fetch(asset)
        rec["t_fetch"] = time.time() - t0
        with h5py.File(buf, "r") as f:
            g = f["general"]
            get = lambda p: (g[p][()].decode() if isinstance(g[p][()], bytes) else str(g[p][()])) if p in g else ""
            rec["session_id"] = get("session_id")
            rec["subject_id"] = get("subject/subject_id")
            rec["genotype"] = get("subject/genotype")
            rec["sex"] = get("subject/sex")
            rec["age"] = get("subject/age")
            rec["n_acquisition"] = len(f["acquisition"])
            spikes = {}
            if "processing/spikes" in f:
                for k, v in f["processing/spikes"].items():
                    if "timestamps" in v:
                        spikes[int(k.split("_")[-1])] = v["timestamps"][()]
            units = set()
            for k, v in f["acquisition"].items():
                if "data" in v:
                    units.add((v.attrs.get("neurodata_type", b""), v["data"].attrs.get("unit", "")))
            rec["acq_units"] = sorted(str(u) for u in units)
        buf.seek(0)
        ds = open_data_set(buf, fast)
        original_get = ds.get_sweep_numbers
        allowed = {"set": None, "window": usable_window}
        epochs = {}

        def safe_get(*args, **kwargs):
            # IPFX raises IndexError when a file has no sweep of a stimulus type; that is zero sweeps
            try:
                return original_get(*args, **kwargs)
            except IndexError:
                return []

        def filtered(*args, **kwargs):
            keep = []
            for sn in safe_get(*args, **kwargs):
                if allowed["set"] is not None and int(sn) not in allowed["set"]:
                    continue
                if sn not in epochs:
                    sw = ds.sweep(int(sn))
                    stim = sw.epochs.get("stim")
                    # (an experiment and a stim epoch present, the stim epoch has an offset after its onset)
                    epochs[sn] = (bool(sw.epochs.get("experiment") and stim), bool(stim and stim[1] > stim[0]))
                both, offset = epochs[sn]
                # a usable stimulus window has an offset after its onset; a sweep whose recording
                # stopped during the stimulus has none (assumption, see docstring)
                if both and (offset or not allowed["window"]):
                    keep.append(sn)
            return keep

        ds.get_sweep_numbers = filtered
        names = {"long_pulse": ds.ontology.long_square_names, "ramp": ds.ontology.ramp_names,
                 "brief_pulse": ds.ontology.short_square_names}
        rec["n_sweeps_all"] = {r: len(safe_get(names[r], clamp_mode=ds.CURRENT_CLAMP)) for r in REGIMES}
        rec["n_sweeps_usable"] = {r: len(filtered(names[r], clamp_mode=ds.CURRENT_CLAMP)) for r in REGIMES}
        rec["truncated"] = {r: sorted(int(s) for s in safe_get(names[r], clamp_mode=ds.CURRENT_CLAMP)
                                      if epochs.get(s, (False, True))[0] and not epochs[s][1]) for r in REGIMES}
        clsq = ds.filtered_sweep_table(clamp_mode=ds.CURRENT_CLAMP, stimuli=ds.ontology.coarse_long_square_names)
        if clsq is not None and len(clsq) > 0 and "stimulus_amplitude" in clsq:
            sub_min, _ = select_subthreshold_min_amplitude(clsq["stimulus_amplitude"])
        else:
            sub_min = -100
        rec["coarse"] = {"n": 0 if clsq is None else len(clsq), "amp_col": "stimulus_amplitude" in ds.sweep_table}
        t1 = time.time()
        cf, ok = {}, {}
        # each regime alone, as IPFX's extract_data_set_features does: one failing does not stop the others
        for reg, key, fx in [("long_pulse", "long_squares", lambda: extract_cell_long_square_features(ds, sub_min)),
                             ("ramp", "ramps", lambda: extract_cell_ramp_features(ds)),
                             ("brief_pulse", "short_squares", lambda: extract_cell_short_square_features(ds))]:
            try:
                cf[key], st = fx()
                ok[reg] = not st["failed_fx"]
                rec["fail_msg"][reg] = str(st.get("fail_fx_message") or "")[:200]
            except Exception as exc:
                cf[key], ok[reg] = None, False
                rec["fail_msg"][reg] = f"{type(exc).__name__}: {exc}"[:200]
        rec["state"] = ok
        if rec["coarse"]["n"] and not rec["coarse"]["amp_col"]:
            # IPFX's own default (no minimum given) reads the coarse long squares' stimulus_amplitude; elsewhere
            # it takes the same minimum as above, so it is run only on these cells
            try:
                _, st_d = extract_cell_long_square_features(ds)
                rec["default_lp"] = {"ok": not st_d["failed_fx"], "msg": str(st_d.get("fail_fx_message") or "")[:200]}
            except Exception as exc:
                rec["default_lp"] = {"ok": False, "msg": f"{type(exc).__name__}: {exc}"[:200]}
        rec["extract_ok"] = int(any(ok.values()))
        rec["features"] = pack_features(cf)
        rec["t_fx"] = time.time() - t1
        if usable_window and rec["truncated"]["long_pulse"] and zlib.crc32(rec["file_stem"].encode()) % LITERAL_SAMPLE == 0:
            # the code's literal filter (an experiment and a stim epoch present): stopped sweeps stay in
            allowed["window"] = False
            try:
                f_l, st_l = extract_cell_long_square_features(ds, sub_min)
                lit_ok, lit_msg = not st_l["failed_fx"], str(st_l.get("fail_fx_message") or "")
            except Exception as exc:
                f_l, lit_ok, lit_msg = None, False, f"{type(exc).__name__}: {exc}"
            rec["literal"] = {"ok": lit_ok, "msg": lit_msg[:200],
                              "features": pack_features({"long_squares": f_l}) if lit_ok else {}}
            allowed["window"] = True
        # checks: sampling rate, voltage range and the clock of the stored spike times
        ls = cf.get("long_squares") or {}
        hero = ls.get("hero_sweep") if (ls and ok["long_pulse"]) else None
        if hero and hero.get("spikes"):
            sn = int(hero["sweep_number"])
            sw = ds.sweep(sn)
            rec["check"] = {"sweep": sn, "rate": float(sw.sampling_rate), "v_min": float(np.nanmin(sw.v)),
                            "v_max": float(np.nanmax(sw.v)), "i_max": float(np.nanmax(sw.i)),
                            "ipfx_spikes": [float(s["threshold_t"]) for s in hero["spikes"]],
                            "ipfx_peaks": [float(s["peak_t"]) for s in hero["spikes"]],
                            "stored_spikes": [float(x) for x in spikes.get(sn, [])],
                            "exp_offset": float(sw.epochs["experiment"][0] / sw.sampling_rate),
                            "stored_other": {int(k): [float(x) for x in v] for k, v in spikes.items() if k != sn
                                             and len(v)}}
        if do_split:
            rec["split"] = _split_half(ds, filtered, allowed, names["long_pulse"], sub_min, seeds)
            allowed["set"] = None
    except Exception as exc:
        rec["error"] = f"{type(exc).__name__}: {exc}"[:300]
    finally:
        # release the file; IPFX objects keep references that would otherwise pile up in a worker
        try:
            ds._data._h5.close()
        except Exception:
            pass
        ds = buf = None
        import gc
        gc.collect()
    rec["t_total"] = time.time() - t0
    import resource
    rec["maxrss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    return rec


def _split_half(ds, filtered, allowed, lsq_names, sub_min, seeds):
    """The paper's split (q1_split_half_long_square.py, extract_one_split): the candidates in order,
    the first whose two halves both extract is kept. The random candidate is drawn from a generator
    made for the cell with each seed (the paper: np.random.default_rng(0) per cell). Returns the
    result under each seed (by[seed]) and the failure messages of the deterministic candidates."""
    from ipfx.data_set_features import extract_cell_long_square_features
    out = {"n_usable": 0, "by": {}, "fails": [], "fail": ""}
    usable = [int(s) for s in filtered(lsq_names, clamp_mode=ds.CURRENT_CLAMP)]
    out["n_usable"] = len(usable)
    if len(usable) < MIN_USABLE:
        out["fail"] = "too_few_sweeps"
        for s in seeds:
            out["by"][s] = {"ok": 0, "rule": "", "a": {}, "b": {}}
        return out
    amps = {}
    try:
        tab = ds.filtered_sweep_table(clamp_mode=ds.CURRENT_CLAMP, stimuli=lsq_names)
        for sn, amp in zip(tab["sweep_number"], tab["stimulus_amplitude"]):
            a = _as_float(amp)
            if a is not None:
                amps[int(sn)] = a
    except Exception:
        amps = {}
    cache = {}

    def run_half(half):
        key = tuple(half)
        if key not in cache:
            allowed["set"] = set(half)
            try:
                f, st = extract_cell_long_square_features(ds, sub_min)
                cache[key] = ((pack_features({"long_squares": f}), "") if (f and not st["failed_fx"])
                              else (None, str(st.get("fail_fx_message") or "failed_fx")[:150]))
            except Exception as exc:
                cache[key] = (None, f"{type(exc).__name__}: {exc}"[:150])
            allowed["set"] = None
        return cache[key]

    det = None
    # a candidate whose first half fails cannot be kept, so its second half is not extracted (the
    # paper's code extracts it; the split kept is the same)
    for a, b, rule in _candidate_splits(usable, None, amps or None):
        (fa, ma) = run_half(a)
        (fb, mb) = run_half(b) if fa is not None else (None, "not run")
        if fa is not None and fb is not None:
            det = {"ok": 1, "rule": rule, "a": fa, "b": fb}
            break
        out["fails"].append((rule, ma, mb))
    for s in seeds:
        if det is not None:
            out["by"][s] = det
            continue
        res = {"ok": 0, "rule": "", "a": {}, "b": {}}
        for a, b, rule in _candidate_splits(usable, np.random.default_rng(s), amps or None):
            if rule != "random":
                continue
            (fa, ma) = run_half(a)
            (fb, mb) = run_half(b) if fa is not None else (None, "not run")
            if fa is not None and fb is not None:
                res = {"ok": 1, "rule": rule, "a": fa, "b": fb}
            else:
                res["fail_random"] = (ma, mb)
        out["by"][s] = res
    out["fail"] = "" if det is not None else "deterministic_failed"
    return out


def extract_all(assets, split_seed, workers=6, do_split=True, progress=500, usable_window=True, fast=True):
    """Run extract_cell over assets in parallel processes; returns records in asset order."""
    out = [None] * len(assets)
    t0 = time.time()
    # one linear-algebra thread per worker: the workers already use every CPU (speed only)
    for var in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[var] = "1"
    with ProcessPoolExecutor(max_workers=workers, max_tasks_per_child=80) as ex:
        futs = {ex.submit(extract_cell, a, split_seed, do_split, usable_window, fast): i for i, a in enumerate(assets)}
        from concurrent.futures import as_completed
        for n, fu in enumerate(as_completed(futs), 1):
            out[futs[fu]] = fu.result()
            if progress and n % progress == 0:
                print(f"  {n}/{len(assets)} files, {time.time() - t0:.0f} s", flush=True)
    return out


# --- phenotype spaces ---------------------------------------------------------------------------

def regime_candidates(recs, regime):
    """All numeric feature names of a regime found in any cell."""
    names = set()
    for r in recs:
        names.update(k for k in r["features"] if k.startswith(PREFIX[regime]))
    return sorted(names)


def feature_matrix(recs, names):
    X = np.full((len(recs), len(names)), np.nan)
    col = {n: j for j, n in enumerate(names)}
    for i, r in enumerate(recs):
        for k, v in r["features"].items():
            j = col.get(k)
            if j is not None:
                X[i, j] = v
    return X


def retained_by_rule(X, names, max_missing=0.30):
    """Methods: numeric features with at most 30% missing values and nonzero variance."""
    miss = np.mean(~np.isfinite(X), axis=0)
    var = np.array([np.nanvar(X[:, j]) if np.isfinite(X[:, j]).any() else 0.0 for j in range(X.shape[1])])
    keep = (miss <= max_missing) & (var > 0)
    return [n for n, k in zip(names, keep) if k], miss, var


def fit_pca(X):
    """Mean imputation, z-score (population SD), PCA by SVD (Methods; fit_full_cell_pca)."""
    mu = np.nanmean(X, axis=0)
    xf = np.where(np.isfinite(X), X, mu)
    xc = xf - xf.mean(axis=0, keepdims=True)
    sd = xc.std(axis=0, keepdims=True)
    sd[sd == 0] = 1.0
    z = xc / sd
    u, sv, vt = np.linalg.svd(z, full_matrices=False)
    var = sv ** 2 / np.sum(sv ** 2)
    k80 = int(np.searchsorted(np.cumsum(var), 0.80 - 1e-12) + 1)
    return {"mu": mu, "sd": sd.ravel(), "vt": vt, "scores": u * sv, "var": var, "k80": k80}


def build_space(recs, regime, names, denominator="present"):
    """Cells of a regime: extract_ok and at least one non-missing value among the features (claims,
    reading 2a). Returns stems, the raw matrix and the PCA."""
    ok = [r for r in recs if r["extract_ok"] == 1]
    X = feature_matrix(ok, names)
    present = np.isfinite(X).any(axis=1)
    stems = [r["file_stem"] for r, p in zip(ok, present) if p]
    return stems, X[present], fit_pca(X[present])


# --- statistics ---------------------------------------------------------------------------------

def ordinal_rank(a):
    """np.argsort(np.argsort(a)) computed as the inverse permutation of one argsort (identical)."""
    o = np.argsort(a)
    r = np.empty(o.size, dtype=float)
    r[o] = np.arange(o.size)
    return r


def spearman_ord(a, b):
    """Spearman as the paper's code computes it: Pearson of ordinal ranks argsort(argsort(x))."""
    ra, rb = ordinal_rank(a), ordinal_rank(b)
    if ra.std() == 0 or rb.std() == 0:
        return float("nan")
    return float(np.corrcoef(ra, rb)[0, 1])


def spearman_stable(a, b):
    """The code's ordinal-rank Spearman with ties ranked in input order (a stable sort), the variant
    that does not depend on how numpy's default sort orders tied values."""
    ra = np.empty(len(a)); ra[np.argsort(a, kind="stable")] = np.arange(len(a))
    rb = np.empty(len(b)); rb[np.argsort(b, kind="stable")] = np.arange(len(b))
    if ra.std() == 0 or rb.std() == 0:
        return float("nan")
    return float(np.corrcoef(ra, rb)[0, 1])


def spearman_avg(a, b):
    """Tie-corrected Spearman (average ranks), the variant."""
    from scipy.stats import spearmanr
    return float(spearmanr(a, b).statistic)


def pairs_code(n, rng, n_pairs=80000):
    """The code's draw (q1_describe_phenotype.py, sample_pairs): random i < j, repeats possible."""
    take = min(n_pairs, n * (n - 1) // 2)
    i = rng.integers(0, n, size=take * 3)
    j = rng.integers(0, n, size=take * 3)
    m = i < j
    i, j = i[m], j[m]
    if i.size < take:
        ii, jj = np.triu_indices(n, k=1)
        pick = rng.choice(ii.size, size=take, replace=False)
        return ii[pick], jj[pick]
    return i[:take], j[:take]


def pairs_unique(n, rng, n_pairs=80000):
    """80,000 unique unordered pairs (Methods: "up to 80,000 unique cell pairs")."""
    total = n * (n - 1) // 2
    lin = np.sort(rng.choice(total, size=min(n_pairs, total), replace=False))
    # linear index -> (i, j), i < j, row-major over the upper triangle
    i = (n - 2 - np.floor(np.sqrt(-8 * lin + 4 * n * (n - 1) - 7) / 2.0 - 0.5)).astype(np.int64)
    j = (lin + i + 1 - n * (n - 1) // 2 + (n - i) * ((n - i) - 1) // 2).astype(np.int64)
    return i, j


def pdist_rows(x, i, j):
    return np.sqrt(np.sum((x[i] - x[j]) ** 2, axis=1))


def pairwise(x):
    x = np.asarray(x, dtype=np.float64)
    nrm = np.sum(x * x, axis=1, keepdims=True)
    d2 = nrm + nrm.T - 2.0 * (x @ x.T)
    np.maximum(d2, 0.0, out=d2)
    d = np.sqrt(d2)
    np.fill_diagonal(d, 0.0)
    return d


def knn(d, k):
    """Each row's k nearest neighbours, itself excluded (q1_knn_scale.py, knn_indices)."""
    n = d.shape[0]
    k = min(k, n - 1)
    dd = d.copy()
    np.fill_diagonal(dd, np.inf)
    idx = np.argpartition(dd, kth=k - 1, axis=1)[:, :k]
    return idx


def neighbour_matrix(idx, n):
    """Each row's neighbour set as a packed bit row."""
    m = np.zeros((idx.shape[0], n), dtype=bool)
    m[np.arange(idx.shape[0])[:, None], idx] = True
    return np.packbits(m, axis=1)


def jaccard_rows(ma, mb, k):
    inter = np.bitwise_count(ma & mb).sum(axis=1, dtype=np.int64)
    return inter / (2 * k - inter)


def knn_jaccard(xa, xb, k, rng, n_shuffle=100):
    """Mean Jaccard of the two neighbour sets, and its index-shuffle chance (the neighbour lists of
    the second space permuted over cells, q1_knn_scale.py)."""
    n = xa.shape[0]
    ma = neighbour_matrix(knn(pairwise(xa), k), n)
    mb = neighbour_matrix(knn(pairwise(xb), k), n)
    jac = jaccard_rows(ma, mb, k)
    null = np.empty(n_shuffle)
    for t in range(n_shuffle):
        null[t] = jaccard_rows(ma, mb[rng.permutation(n)], k).mean()
    return float(jac.mean()), float(null.mean()), jac


def knn_sets(xa, xb, k):
    """The two neighbour sets as packed bit rows, and each cell's Jaccard (the part of knn_jaccard that
    does not depend on the generator)."""
    n = xa.shape[0]
    ma = neighbour_matrix(knn(pairwise(xa), k), n)
    mb = neighbour_matrix(knn(pairwise(xb), k), n)
    return ma, mb, jaccard_rows(ma, mb, k)


def knn_chance(ma, mb, k, rng, n_shuffle=100):
    """Index-shuffle chance of knn_jaccard on precomputed neighbour sets (the same draws)."""
    n = ma.shape[0]
    null = np.empty(n_shuffle)
    for t in range(n_shuffle):
        null[t] = jaccard_rows(ma, mb[rng.permutation(n)], k).mean()
    return float(null.mean())


def eta2(x, labels):
    x = np.asarray(x, float)
    labels = np.asarray(labels)
    grand = x.mean(axis=0)
    total = np.sum((x - grand) ** 2)
    between = 0.0
    for lab in np.unique(labels):
        sel = labels == lab
        between += sel.sum() * np.sum((x[sel].mean(axis=0) - grand) ** 2)
    return float(between / total)


def residualize(x, groups):
    out = np.array(x, float, copy=True)
    groups = np.asarray(groups)
    for g in np.unique(groups):
        sel = groups == g
        out[sel] -= out[sel].mean(axis=0)
    return out


def align_labels(x, labels, rng, n_shuffle=100, rank=spearman_ord, n_pairs=80000):
    """A_p: Spearman of binary label mismatch with phenotypic distance over sampled pairs; null by
    permuting the cell labels (q2_anchor.py, align_D)."""
    labels = np.asarray(labels)
    n = x.shape[0]
    ii, jj = pairs_code(n, rng, n_pairs)
    dp = pdist_rows(x, ii, jj)
    obs = rank(dp, (labels[ii] != labels[jj]).astype(float))
    null = np.empty(n_shuffle)
    for t in range(n_shuffle):
        perm = rng.permutation(n)
        null[t] = rank(dp, (labels[perm[ii]] != labels[perm[jj]]).astype(float))
    p = (1 + np.sum(null >= obs)) / (1 + n_shuffle)
    return {"A": obs, "null_mean": float(null.mean()), "null_max": float(null.max()), "p": float(p)}


def knn_enrichment(x, labels, k=15):
    labels = np.asarray(labels)
    n = x.shape[0]
    idx = knn(pairwise(x), k)
    same = (labels[idx] == labels[:, None]).mean(axis=1)
    _, inv, cnt = np.unique(labels, return_inverse=True, return_counts=True)
    chance = (cnt[inv] - 1) / (n - 1)
    pos = chance > 0  # a cell alone in its t-type has chance 0; the mean of ratios leaves it out
    return {"ratio_of_means": float(same.mean() / chance.mean()), "mean_of_ratios": float(np.mean(same[pos] / chance[pos])),
            "n_singletons": int(np.sum(~pos)),
            "same": float(same.mean()), "chance": float(chance.mean())}


def centroid_S(x, labels, types, take=None):
    labels = np.asarray(labels)
    M = []
    for t in types:
        idx = np.flatnonzero(labels == t) if take is None else take[t]
        M.append(x[idx].mean(axis=0))
    return pairwise(np.asarray(M))


def upper(S):
    i, j = np.triu_indices(S.shape[0], k=1)
    return S[i, j]


def rank_norm(v):
    r = np.argsort(np.argsort(v)).astype(float)
    return r / max(1.0, r.size - 1)


def pair_tags(S_by, stable_cv=0.25, selective_range=0.55):
    R = np.vstack([rank_norm(upper(S_by[p])) for p in REGIMES])
    mean = R.mean(axis=0)
    cv = np.where(mean > 1e-9, R.std(axis=0) / np.where(mean > 1e-9, mean, 1), 0.0)
    rr = R.max(axis=0) - R.min(axis=0)
    tag = np.where(cv < stable_cv, "stable", np.where(rr >= selective_range, "selective", "intermediate"))
    return tag, cv, rr


def empirical_p_shuffle(x, y, rng, n, two_sided=True, rank=spearman_ord):
    """Permute y across pairs (q3bc_explain.py, empirical_spearman_p)."""
    obs = rank(x, y)
    yw = np.array(y, copy=True)
    c = 0
    for _ in range(n):
        rng.shuffle(yw)
        v = rank(x, yw)
        c += (abs(v) >= abs(obs)) if two_sided else (v >= obs)
    return float((1 + c) / (1 + n))


# --- transcriptomics (NeMO) ---------------------------------------------------------------------

NEMO = ("https://data.nemoarchive.org/other/AIBS/AIBS_patchseq/transcriptome/scell/SMARTseq/processed/"
        "analysis/20200611/20200513_Mouse_PatchSeq_Release_count.v2.csv.tar")


def load_counts(samples):
    """Stream the NeMO count matrix v2 (a tar holding one CSV, genes by samples) and keep the
    columns of the given samples, as float32."""
    import tarfile
    import pandas as pd
    r = requests.get(NEMO, stream=True, timeout=600)
    r.raise_for_status()
    tf = tarfile.open(fileobj=r.raw, mode="r|")
    for m in tf:
        if not m.isfile():
            continue
        f = tf.extractfile(m)
        cols = [c.strip().strip('"') for c in f.readline().decode().strip().split(",")]
        want = set(samples)
        use = [0] + [i for i, c in enumerate(cols) if i > 0 and c in want]
        df = pd.read_csv(f, header=None, usecols=use, index_col=0,
                         dtype={i: np.float32 for i in use[1:]}, engine="c")
        df.columns = [cols[i] for i in use[1:]]
        df.index = [str(g).strip('"') for g in df.index]
        return df, m.name, len(cols) - 1
    raise IOError("no CSV in the NeMO tar")


def log_cpm(counts):
    lib = counts.sum(axis=0)
    lib[lib == 0] = 1.0
    return np.log1p(np.float32(1.0e6) * counts / lib)


def pca_scores_cells(X, n_pcs=10):
    Xc = X - X.mean(axis=0, keepdims=True)
    sd = Xc.std(axis=0, keepdims=True)
    sd[sd == 0] = 1.0
    u, s, vt = np.linalg.svd(Xc / sd, full_matrices=False)
    return u[:, :n_pcs] * s[:n_pcs]


MODULES = {
    "Nav": ["Scn1a", "Scn2a1", "Scn3a", "Scn8a", "Scn9a", "Scn1b", "Scn2b", "Scn3b", "Scn4b"],
    "Kv3": ["Kcnc1", "Kcnc2", "Kcnc3", "Kcnc4"],
    "Kv_delayed": ["Kcna1", "Kcna2", "Kcnb1", "Kcnb2", "Kcnq2", "Kcnq3", "Kcnq5"],
    "HCN": ["Hcn1", "Hcn2", "Hcn3", "Hcn4"],
    "Cav": ["Cacna1a", "Cacna1b", "Cacna1c", "Cacna1d", "Cacna1e", "Cacna1g", "Cacna1h", "Cacna1i"],
    "SK_BK": ["Kcnn1", "Kcnn2", "Kcnn3", "Kcnma1", "Kcnmb1", "Kcnmb2", "Kcnmb4"],
    "K_leak": ["Kcnk1", "Kcnk2", "Kcnk3", "Kcnk9", "Kcnj2", "Kcnj4", "Kcnj12"],
    "GABA_A": ["Gabra1", "Gabra2", "Gabra3", "Gabra4", "Gabra5", "Gabrb1", "Gabrb2", "Gabrb3", "Gabrg1", "Gabrg2",
               "Gabrg3"],
    "AMPA_NMDA": ["Gria1", "Gria2", "Gria3", "Gria4", "Grin1", "Grin2a", "Grin2b", "Grin2c", "Grin2d"],
    "Pvalb_marker": ["Pvalb", "Tac1"],
    "Sst_marker": ["Sst", "Crh", "Cort", "Chodl"],
    "Vip_marker": ["Vip", "Cck", "Calb2"],
}
"""The module gene sets of the paper's code (scripts/q3bc_explain.py, MODULES; the claims file,
fig4c-joint-excitability-modules)."""
MARKERS = {"Pvalb_marker", "Sst_marker", "Vip_marker"}
