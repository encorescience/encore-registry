"""Loading and measures for EBRAINS dataset H38T-5C2 and the Allen human MTG RNA-seq data.

Kroon, Dawitz, Kramvis et al. (2019), Frontiers in Cellular Neuroscience 13, 315,
doi:10.3389/fncel.2019.00315.

The dataset, "Physiological data recording of interneurons from human temporal neocortex"
(doi:10.25493/H38T-5C2, version v1, Knowledge Graph id d36336ac-1613-410c-99f6-ac9691545705),
holds one Axon Binary File (ABF) per cell, in folders L1 and L2-3, an overview spreadsheet and a
data descriptor. Files are read anonymously through the EBRAINS data proxy and held in memory;
pyabf needs a path, so each file is handed to it as an anonymous in-memory file (memfd). Nothing
is written to disk.

The GRM1 and GRM5 claims use the Allen Institute human middle temporal gyrus (MTG) single-nucleus
RNA-seq release of 2018-06-14 (Hodge et al., 2018), streamed from the Allen Institute's
download service and checked against its sha256.

Where the parameters come from:

- Step amplitudes are read from the epoch table of the analog output that carries the step
  waveform (the file's own protocol). In files with a second input channel ("stimulus signal
  included" in the overview) the recorded current is compared with it.
- Spike detection (upward crossings of 0 mV), the half-width of the first spike, the maximum
  firing rate over steps and rebound spikes within 300 ms of the end of a hyperpolarizing step
  are standard choices for a description of the cells. No claim's outcome rests on them; they
  only describe what the dataset holds.
- CPM is counts per million of exon plus intron reads, as the Allen release's readme defines
  its CPM criterion ("intron and exon counts included"). The paper plots CPM (Methods,
  Quantification of GRM1 and GRM5 Expression) without defining it, so CPM of exon reads over the
  exon library size is computed too, as a second reading (columns ending `_cpm_exon`).
- Nuclei are pooled into SST, PVALB, PAX6/LAMP5 and excitatory types by the marker in the
  cluster name, as the Methods say ("pooled to represent higher-order hierarchical clusters
  (SST, PVALB, PAX6/LAMP5, and excitatory types)"). Nuclei without a cluster ("no class") are
  left out, since the Methods pool "transcriptomic types". Layers are the dissection layer
  (`brain_subregion`), the Methods' "dissected per layer".
"""

import hashlib
import io
import os
import time
import zipfile

import fsspec
import numpy as np
import pandas as pd
import pyabf
import requests

DATASET = "EBRAINS:H38T-5C2"
DATASET_DOI = "10.25493/H38T-5C2"
DATASET_VERSION = "v1"
KG_ID = "d36336ac-1613-410c-99f6-ac9691545705"
BASE = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"

ALLEN_URL = "https://celltypes.brain-map.org/api/v2/well_known_file_download/694416044"
ALLEN_FILE = "human_MTG_gene_expression_matrices_2018-06-14.zip"
ALLEN_SHA256 = "cf5207902880df44e1271b38f577b0a28061971712f0e780fe08f113115b6eab"
ALLEN_PREFIX = "human_MTG_2018-06-14_"


def list_files():
    """Every object the data proxy lists for the dataset version, with its size in bytes."""
    for attempt in range(8):
        r = requests.get(BASE, params={"limit": 500}, timeout=60)
        if r.ok or attempt == 7:
            break
        time.sleep(3 * (attempt + 1))
    r.raise_for_status()
    return pd.DataFrame([{"name": o["name"], "bytes": o["bytes"]} for o in r.json()["objects"]])


def read_bytes(name, tries=8):
    """One file of the dataset, into memory. The data proxy sometimes answers 500; such a
    failure is retried, and raised after `tries` attempts."""
    for attempt in range(tries):
        try:
            with fsspec.open(f"{BASE}/{name}", "rb") as f:
                return f.read()
        except (FileNotFoundError, OSError):
            if attempt == tries - 1:
                raise
            time.sleep(3 * (attempt + 1))


def overview():
    """The overview spreadsheet, one row per file; its second row is empty and is dropped."""
    df = pd.read_excel(io.BytesIO(read_bytes("HumanData_overview.xlsx")))
    return df.dropna(how="all").reset_index(drop=True)


def descriptor_text():
    import pypdf
    reader = pypdf.PdfReader(io.BytesIO(read_bytes(f"EBRAINS-DataDescriptor_{KG_ID}.pdf")))
    return "\n".join(p.extract_text() for p in reader.pages)


def open_abf(name):
    """Read one ABF file into memory and open it with pyabf through an in-memory file."""
    data = read_bytes(name)
    fd = os.memfd_create("abf")
    try:
        os.write(fd, data)
        abf = pyabf.ABF(f"/proc/self/fd/{fd}")
    finally:
        os.close(fd)
    abf.n_bytes = len(data)
    abf.sha256 = hashlib.sha256(data).hexdigest()
    return abf


def step_protocol(abf):
    """Step epoch of the analog output that carries the waveform: (dac, start_s, duration_s,
    first amplitude, increment). ABF files start each sweep with a holding period of 1/64 of
    the sweep before the first epoch."""
    ep = abf._epochPerDacSection
    dacs = sorted(set(ep.nDACNum))
    for dac in dacs:
        rows = [i for i, d in enumerate(ep.nDACNum) if d == dac]
        t = abf.sweepPointCount // 64
        for i in rows:
            if ep.fEpochInitLevel[i] != 0 or ep.fEpochLevelInc[i] != 0:
                return {"dac": dac, "start_s": t / abf.dataRate,
                        "duration_s": ep.lEpochInitDuration[i] / abf.dataRate,
                        "first_pA": ep.fEpochInitLevel[i], "increment_pA": ep.fEpochLevelInc[i]}
            t += ep.lEpochInitDuration[i]
    return None


def sweeps(abf, channel=0):
    out = []
    for s in range(abf.sweepCount):
        abf.setSweep(s, channel=channel)
        out.append(abf.sweepY.copy())
    return np.array(out)


def spike_times(v, rate, threshold=0.0):
    """Indices of upward crossings of `threshold` mV (standard choice)."""
    above = v > threshold
    return np.flatnonzero(above[1:] & ~above[:-1]) + 1


def half_width_ms(v, rate, peak_index):
    """Width of a spike at half its height above its threshold (dV/dt above 20 V/s, standard)."""
    dv = np.diff(v) * rate / 1000.0
    lo = max(peak_index - int(0.003 * rate), 1)
    seg = np.flatnonzero(dv[lo:peak_index] > 20)
    if len(seg) == 0:
        return np.nan
    thr_i = lo + seg[0]
    peak_i = thr_i + int(np.argmax(v[thr_i:thr_i + int(0.002 * rate)]))
    half = (v[thr_i] + v[peak_i]) / 2
    up = thr_i + np.flatnonzero(v[thr_i:peak_i + 1] >= half)[0]
    down_seg = np.flatnonzero(v[peak_i:peak_i + int(0.005 * rate)] < half)
    if len(down_seg) == 0:
        return np.nan
    return (peak_i + down_seg[0] - up) / rate * 1000


def cell_features(abf):
    """Descriptive features of one step recording (standard choices; see the module docstring)."""
    v = sweeps(abf, 0)
    rate = abf.dataRate
    p = step_protocol(abf)
    i0 = int(round(p["start_s"] * rate))
    i1 = i0 + int(round(p["duration_s"] * rate))
    amps = p["first_pA"] + p["increment_pA"] * np.arange(abf.sweepCount)
    counts = np.array([len(spike_times(v[s, i0:i1], rate)) for s in range(len(v))])
    base = np.median(v[:, :i0])
    firing = np.flatnonzero(counts > 0)
    hw = np.nan
    if len(firing):
        s = firing[0]
        k = i0 + spike_times(v[s, i0:i1], rate)[0]
        hw = half_width_ms(v[s], rate, k)
    neg = np.flatnonzero(amps < 0)
    rebound = [len(spike_times(v[s, i1:i1 + int(0.3 * rate)], rate)) for s in neg]
    return {"sweeps": abf.sweepCount, "step_s": p["duration_s"], "amp_min_pA": amps.min(),
            "amp_max_pA": amps.max(), "baseline_mV": base,
            "rheobase_pA": amps[firing[0]] if len(firing) else np.nan,
            "max_rate_Hz": counts.max() / p["duration_s"], "half_width_ms": hw,
            "rebound_sweeps": int(np.sum(np.array(rebound) > 0)), "neg_sweeps": len(neg)}


def allen_zip():
    """The Allen MTG release in memory, checked against its sha256."""
    with fsspec.open(ALLEN_URL, "rb") as f:
        data = f.read()
    digest = hashlib.sha256(data).hexdigest()
    if digest != ALLEN_SHA256:
        raise ValueError(f"{ALLEN_FILE} has sha256 {digest}, not the pinned {ALLEN_SHA256}")
    return zipfile.ZipFile(io.BytesIO(data))


def allen_expression(z, genes=("GRM1", "GRM5")):
    """Per nucleus: the sample table, the library size (exon plus intron reads over all genes),
    the number of genes with any read (to check against `genes_detected_cpm_criterion`), and the
    exon plus intron counts and CPM of `genes`; also the exon library size and the exon-only
    counts and CPM of `genes`. The two matrices are streamed row by row."""
    samples = pd.read_csv(z.open(ALLEN_PREFIX + "samples-columns.csv"))
    rows = pd.read_csv(z.open(ALLEN_PREFIX + "genes-rows.csv"))
    want = {int(rows.index[rows.gene == g][0]): g for g in genes}
    n = len(samples)
    lib = np.zeros(n)
    lib_exon = np.zeros(n)
    detected = np.zeros(n, dtype=int)
    counts = {}
    counts_exon = {}
    ids_ok = True
    with z.open(ALLEN_PREFIX + "exon-matrix.csv") as fe, z.open(ALLEN_PREFIX + "intron-matrix.csv") as fi:
        he, hi = fe.readline(), fi.readline()
        names = [x.strip(b'"\r\n').decode() for x in he.split(b",")[1:]]
        if names != samples.sample_name.tolist() or he != hi:
            raise ValueError("matrix columns do not match the sample table")
        for r, (le, li) in enumerate(zip(fe, fi)):
            ke, ki = le.index(b","), li.index(b",")
            if le[:ke] != li[:ki]:
                raise ValueError(f"row {r}: exon and intron matrices are not aligned")
            xe = np.fromstring(le[ke + 1:], sep=",")
            x = xe + np.fromstring(li[ki + 1:], sep=",")
            lib += x
            lib_exon += xe
            detected += x > 0
            if r in want:
                ids_ok &= int(le[:ke].strip(b'"')) == int(rows.entrez_id[r])
                counts[want[r]] = x
                counts_exon[want[r]] = xe
        if r + 1 != len(rows):
            raise ValueError(f"{r + 1} matrix rows, {len(rows)} genes")
    out = samples.copy()
    out["library_size"] = lib
    out["library_size_exon"] = lib_exon
    out["genes_detected_check"] = detected
    for g in genes:
        out[g + "_count"] = counts[g]
        out[g + "_cpm"] = counts[g] / lib * 1e6
        out[g + "_count_exon"] = counts_exon[g]
        out[g + "_cpm_exon"] = counts_exon[g] / lib_exon * 1e6
    out.attrs["entrez_ids_match"] = bool(ids_ok)
    parts = out.cluster.str.split()
    out["marker"] = np.where(out["class"].isin(["GABAergic"]), parts.str[2], None)
    out["layer"] = out.brain_subregion
    return out


def group_summary(df, genes=("GRM1", "GRM5"), cpm="_cpm"):
    """Median CPM and fraction of nuclei with CPM above zero; `cpm` is "_cpm" (exon plus
    intron) or "_cpm_exon" (exon only)."""
    row = {"n": len(df)}
    for g in genes:
        row[g + "_median_cpm"] = float(np.median(df[g + cpm])) if len(df) else np.nan
        row[g + "_frac_gt0"] = float(np.mean(df[g + cpm] > 0)) if len(df) else np.nan
    return row
