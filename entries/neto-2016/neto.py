"""Loading and measures for CRCNS spe-2 (Neto et al. 2016, paired juxtacellular and polytrode recordings).

Every file is streamed from the public S3 bucket of CRCNS; nothing is written to disk. Each paired-recording
is a tar.gz archive holding a ReadMe (.docx), a probe map (.pdf), a summary page (.pdf), the juxtacellular
ADC file and the extracellular amplifier file, in that order. `process_pair` reads the archive once, from
start to end: it detects the juxtacellular spikes in the ADC file, then sums the raw extracellular snippets
around them while the amplifier file streams past, so that no recording is held whole in memory.

Where each parameter comes from:

- Juxtacellular spike detection (`find_peaks`): the claims file's method M1, which follows find_peaks in the
  authors' repository (georgedimitriadis/themeaningofbrain, BrainDataAnalysis/timelocked_analysis_functions.py,
  commit f138cf5): the ADC trace minus its mean, scaled by 10 V / (65536 x gain); local maxima above the
  threshold (local minima below it when the threshold is negative); peaks closer than 30 samples chained into
  one group of which the largest value (np.argmax, also for negative thresholds, as in the code) is kept.
- Extracellular filter (`bandpass`): claims file M2, from the Methods ("third-order Butterworth band-pass
  filter (100-14,250 Hz)", forward-backward; 100 to 5,000 Hz for some recordings) and the code (paired_32ch.py
  14,250 Hz, paired_128ch.py 5,000 Hz, scipy.signal.filtfilt with its default padding).
- JTA (`jta`): claims file M3, from paired_32ch.py: each snippet is 128 + 256 samples centred on the spike
  (start = spike - 192), filtered, and cropped to the central 128 samples (spike - 64 to spike + 63). The
  filter is linear and every snippet has the same length, so the filtered mean of the raw snippets equals the
  mean of the filtered snippets; the sum of raw snippets is what is accumulated here (a computational
  shortcut, not a change of method). Spikes whose snippet runs past either end of the recording are dropped
  and counted (the code stops at the first such spike, with `break`).
- P2P (`p2p`): claims file M4, from pairedheatmapps.py (peaktopeak, windowSize=60): max minus min of the JTA in
  samples 34 to 93 of the 128 (spike - 30 to spike + 29), in uV with the ReadMe's step size (0.195 uV).
- Distances (`site_positions`, `distances`): claims file M5 and claim table1-distances, from paireddistances.py
  (eval_dist). The site layout is read from each pair's MapElectrodes.pdf (which site is where) with the
  spacings of the ReadMe's probe drawing; see `site_positions` for the readings.
"""
from __future__ import annotations

import io
import re
import tarfile
import time

import fsspec
import numpy as np
import pandas as pd
from scipy import signal

BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/spe-2/live"
DATASET, VERSION = "spe-2", "unversioned"   # CRCNS data sets have no versions (docs/archives/crcns.md)
FS = 30000.0                     # Hz, the data set's description and every ReadMe
SNIP = 128                       # samples kept around each spike (paired_32ch.py)
PAD = 2 * SNIP                   # padding samples filtered with each snippet (paired_32ch.py)
HALF = (SNIP + PAD) // 2         # 192: snippet start is spike - 192
P2P_WIN = 60                     # samples, pairedheatmapps.py windowSize (+/-1 ms)
TILT = 0.8412486985              # rad, 48.2 degrees: the IVM angle (Methods), as in paireddistances.py


# --- the archive -------------------------------------------------------------------------------------------

def list_pairs() -> pd.DataFrame:
    """The data set's paired-recording archives, from its checksums.md5 (name, md5)."""
    with fsspec.open(f"{BASE}/checksums.md5", "rt") as f:
        rows = [line.split() for line in f if line.strip()]
    df = pd.DataFrame(rows, columns=["md5", "path"])
    df = df[df.path.str.startswith("data/")].copy()
    df["archive"] = df.path.str.slice(5, -7)
    return df.reset_index(drop=True)


def archive_to_pair(archive: str) -> str:
    """2014_11_25_Pair_3_0 -> 2014_11_25_Pair3.0, the naming of Table 1 and DataSummary.xlsx."""
    m = re.fullmatch(r"(\d{4}_\d{2}_\d{2})_Pair_(\d+)_(\d+)", archive)
    return f"{m.group(1)}_Pair{m.group(2)}.{m.group(3)}"


def read_summary(path: str | None = None, blob: bytes | None = None) -> pd.DataFrame:
    """DataSummary.xlsx (the data set's docs) or the paper's Table 1 (as bytes), as a table with short column
    names."""
    if blob is None:
        with fsspec.open(path or f"{BASE}/docs/DataSummary.xlsx", "rb") as f:
            blob = f.read()
    raw = pd.read_excel(io.BytesIO(blob), header=None)
    head = raw.iloc[1, 2:].tolist()
    body = raw.iloc[2:, 2:].copy()
    body.columns = head
    names = {"Pair-recorded": "pair", "Distance (µm)": "distance", "Error (µm)": "error",
             "P2P amplitude (µV)": "p2p", "AP from bregma (µm)": "ap", "Depth (µm)": "depth",
             "ADC channel": "adc_channel", "ADC gain": "adc_gain", "Juxta threshold (mV)": "threshold_mV",
             "Juxta spikes": "spikes", "XExtra (µm)": "x_extra", "YExtra (µm)": "y_extra",
             "ZExtra (µm)": "z_extra", "XJuxta (µm)": "x_juxta", "YJuxta (µm)": "y_juxta",
             "ZJuxta (µm)": "z_juxta"}
    body = body.rename(columns={k.strip(): v for k, v in names.items()})
    body.columns = [names.get(str(c).strip(), str(c).strip()) for c in body.columns]
    body["depth_raw"] = body["depth"].astype(str)
    body["depth"] = pd.to_numeric(body["depth"].astype(str).str.replace("~", "").str.strip(), errors="coerce")
    for c in body.columns:
        if c not in ("pair", "depth_raw"):
            body[c] = pd.to_numeric(body[c])
    return body.reset_index(drop=True)


# The paper's supplement (Europe PMC's supplementary files of PMC5002440, the version of record), read only to
# compare its Table 1 with DataSummary.xlsx; and the authors' repository at the commit the claims file read.
SUPPLEMENT = "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5002440/supplementaryFiles"
REPO = "https://raw.githubusercontent.com/georgedimitriadis/themeaningofbrain/f138cf500a3ca6c8d76613c942787d9f073d67a7"


def read_table1() -> pd.DataFrame:
    """The paper's Supplemental Table 1 (Table_1.xlsx in the supplement's zip), streamed, nothing on disk."""
    import zipfile
    # Europe PMC answers HEAD requests slowly and GETs at times with 500 or 503: a plain GET (no HEAD), tried
    # again after a pause; this runs in a thread beside the archive pass, so the waits cost no time
    for attempt in range(30):
        try:
            blob = fsspec.filesystem("http").cat_file(SUPPLEMENT)
            z = zipfile.ZipFile(io.BytesIO(blob))
            break
        except Exception:
            if attempt == 29:
                raise
            time.sleep(60)
    return read_summary(blob=z.read("Table_1.xlsx"))


def authors_prb_graph():
    """The adjacency graph that the authors' prb generator builds for the 32-channel probe, by running their
    function: _generate_adjacency_graph of Layouts/Probes/klustakwik_prb_generator.py on the grid of
    Layouts/Probes/neuronexus32chprobe.py (electrode_amplifier_index_on_grid, 23 rows of 3), with steps_r=3,
    steps_c=3 as create_32channels_nn_prb passes them. Returns the undirected edges, the call line of
    neuronexus32chprobe.py and the generator's generate_prb_file, for the notebook to print."""
    import ast
    with fsspec.open(f"{REPO}/Layouts/Probes/klustakwik_prb_generator.py", "rt") as f:
        gen_src = f.read()
    with fsspec.open(f"{REPO}/Layouts/Probes/neuronexus32chprobe.py", "rt") as f:
        probe_src = f.read()
    ns = {}
    exec(compile(gen_src, "klustakwik_prb_generator.py", "exec"), ns)   # imports numpy only
    m = re.search(r"electrode_amplifier_index_on_grid = np.array\((\[.*?\])\)", probe_src, re.S)
    grid = np.array(ast.literal_eval(m.group(1))).reshape(23, 3)
    g = ns["_generate_adjacency_graph"](grid, steps_r=3, steps_c=3)
    edges = {frozenset((int(a), int(b))) for a, ns_ in g.items() for b in ns_}
    call = re.search(r"prb_gen.generate_prb_file\(.*?\)", probe_src, re.S).group(0)
    return edges, " ".join(call.split()), ns["generate_prb_file"]


def parse_readme(blob: bytes) -> dict:
    """The `key = value` lines of a pair's ReadMe.docx, with numbers parsed where they are numbers."""
    import docx
    doc = docx.Document(io.BytesIO(blob))
    out = {"_lines": [p.text for p in doc.paragraphs if p.text.strip()]}
    for line in out["_lines"]:
        m = re.match(r"\s*([A-Za-z_]+)(?:\s*\(([^)]*)\))?\s*=\s*(.+?)\s*$", line)
        if m:
            val = m.group(3).replace(" ", "")
            try:
                val = float(val)
            except ValueError:
                pass
            out[m.group(1)] = val
    return out


def parse_map(blob: bytes) -> pd.DataFrame:
    """The channel numbers of MapElectrodes.pdf with their place on the page: column (left to right) and the
    rank of the row (top to bottom). The page is the layout of the sites, the tip at the bottom."""
    import pymupdf
    doc = pymupdf.open(stream=blob, filetype="pdf")
    words = [w for w in doc[0].get_text("words") if w[4].strip().isdigit()]
    df = pd.DataFrame({"channel": [int(w[4]) for w in words],
                       "x": [(w[0] + w[2]) / 2 for w in words], "y": [(w[1] + w[3]) / 2 for w in words]})
    xs = np.sort(df.x.unique())
    cols = [[xs[0]]]
    for x in xs[1:]:
        (cols[-1].append(x) if x - cols[-1][-1] < 15 else cols.append([x]))
    centres = np.array([np.mean(c) for c in cols])
    df["col"] = np.abs(df.x.values[:, None] - centres[None, :]).argmin(1)
    ys = np.sort(df.y.unique())
    rows = [[ys[0]]]
    for y in ys[1:]:
        (rows[-1].append(y) if y - rows[-1][-1] < 3 else rows.append([y]))
    rc = np.array([np.mean(r) for r in rows])
    df["row"] = np.abs(df.y.values[:, None] - rc[None, :]).argmin(1)
    return df.sort_values("channel").reset_index(drop=True)


def drawing_rgb(blob: bytes) -> np.ndarray:
    """The probe drawing of a ReadMe (a PNG inside the .docx) as an RGB array in 0..1, decoded with pymupdf.
    The drawing is the data set's metadata: its red marker is the point the probe coordinates refer to."""
    import pymupdf
    pm = pymupdf.Pixmap(blob)
    a = np.frombuffer(pm.samples, dtype=np.uint8).reshape(pm.height, pm.width, pm.n)
    return a[..., :3] / 255.0


# --- juxtacellular spikes ----------------------------------------------------------------------------------

def find_peaks(trace: np.ndarray, threshold: float, gain: float, inter_spike=30, keep="argmax"):
    """Juxtacellular spike times (samples) and the trace in volts, as find_peaks of the authors' code (M1).

    keep="argmax" keeps the largest value of each chained group, also for a negative threshold, where it is the
    least negative minimum (the authors' code); keep="extreme" keeps the most negative one for a negative
    threshold, a variant shown for the two pairs with negative thresholds."""
    v = (trace.astype(np.float64) - trace.mean()) * (10.0 / (65536 * gain))
    d = np.diff(np.sign(np.diff(v)))
    d = d < 0 if threshold > 0 else d > 0
    peaks = d.nonzero()[0] + 1
    del d
    peaks = peaks[v[peaks] > threshold] if threshold > 0 else peaks[v[peaks] < threshold]
    if inter_spike > 0 and len(peaks):
        starts = np.r_[0, np.nonzero(np.diff(peaks) > inter_spike)[0] + 1]
        ends = np.r_[starts[1:], len(peaks)]
        pick = np.argmin if (keep == "extreme" and threshold < 0) else np.argmax
        peaks = np.array([peaks[s:e][pick(v[peaks[s:e]])] for s, e in zip(starts, ends)], dtype=np.int64)
    return peaks, v


def juxta_waveforms(v: np.ndarray, peaks: np.ndarray, half=30):
    """Mean juxtacellular waveform (V) within +/-half samples of each peak, and each spike's peak-to-peak."""
    ok = peaks[(peaks >= half) & (peaks + half < len(v))]
    idx = ok[:, None] + np.arange(-half, half + 1)[None, :]
    w = v[idx]
    return w.mean(0), np.ptp(w, axis=1)


def periodic_windows(x: np.ndarray, period_s=0.05, win_s=1.0):
    """A search for the juxtacellular amplifier's test pulse (25 mV steps at 20 Hz, Methods) in one trace. The
    trace is cut into windows of win_s; in each, the part that repeats every 20 ms (the 50 Hz mains and all its
    harmonics) is removed by subtracting the window's mean 20 ms cycle, and the autocorrelation of what is left
    is computed at a lag of one test-pulse period (50 ms) and at 20 ms. A 20 Hz train of steps gives a value
    near +1 at 50 ms and a negative one at 20 ms; noise and spikes give about 0 at 50 ms. A window counts when
    r(50 ms) > 0.5 and r(20 ms) < 0 (a standard choice for a screen; the notebook shows it on made-up traces).
    Returns the number of windows, the number that count, and the largest r(50 ms)."""
    n = int(win_s * FS)
    cyc = int(round(0.02 * FS))
    nw = len(x) // n
    if nw == 0:
        return 0, 0, np.nan
    w = x[:nw * n].astype(np.float32).reshape(nw, n // cyc, cyc)
    w = (w - w.mean(1, keepdims=True)).reshape(nw, -1)
    e = (w * w).sum(1) + 1e-12
    def r(lag):
        lag = int(round(lag * FS))
        return (w[:, :-lag] * w[:, lag:]).sum(1) / e
    r50, r20 = r(period_s), r(0.02)
    hit = (r50 > 0.5) & (r20 < 0)
    return nw, int(hit.sum()), float(r50.max())


# --- extracellular -----------------------------------------------------------------------------------------

def bandpass(x: np.ndarray, high=14250.0, low=100.0, order=3, axis=-1):
    """Third-order Butterworth band-pass, forward-backward (Methods; paired_32ch.py highpass)."""
    b, a = signal.butter(order, (low / (FS / 2), high / (FS / 2)), "bandpass")
    return signal.filtfilt(b, a, x, axis=axis)


def step_uV(readme: dict) -> float:
    """uV per stored unit of the extracellular file: the ReadMe's Probe_voltage_step_size (0.195e-6 V for the
    uint16 recordings); the float32 recordings have none, and their Software.docx reads them as microvolts
    (`extra_microVolts = extra`), so 1."""
    v = readme.get("Probe_voltage_step_size")
    if isinstance(v, float) and np.isfinite(v):
        return v * 1e6
    if readme.get("Probe_dtype") == "np.float32":
        return 1.0
    raise ValueError("no voltage step for this recording")


def jta(snippet_mean_raw: np.ndarray, high=14250.0, step_uV=0.195):
    """JTA in uV (channels x 128) from the mean raw snippet (channels x 384), by M2 and M3."""
    f = bandpass(snippet_mean_raw, high=high)
    return f[:, PAD // 2:-PAD // 2] * step_uV


def p2p(jta_uV: np.ndarray, window=P2P_WIN):
    """Peak-to-peak per channel within the central `window` samples (pairedheatmapps.py peaktopeak)."""
    n = jta_uV.shape[1]
    lo, hi = int(n / 2 - window / 2), int(n / 2 + window / 2)
    seg = jta_uV[:, lo:hi]
    return seg.max(1) - seg.min(1)


# --- geometry ----------------------------------------------------------------------------------------------

def site_positions(probe_map: pd.DataFrame, n_channels: int, pitch128=22.5, side_sign=1.0):
    """In-plane site positions (u across the shank, z along it, up from the lowest row), in um.

    32 channels (NeuroNexus A1x32-Poly3-5mm-25s-177): three columns; the map's order of sites in each column,
    with the ReadMe drawing's spacings: 25 um between sites of a column, the side columns starting 37.5 um below
    the top site of the centre column, which spans 275 um, and 18 um between columns (the drawing's 18 um, and
    its 22 um diagonal, sqrt(18^2 + 12.5^2)). The same grid as neuronexus32chprobe.py in the authors' code.
    Which side column is +u is not fixed by the map (its mirror image is the same drawing); `side_sign` flips it.
    128 channels (NeuroSeeker): 32 rows of 4 square sites; `pitch128` 22.5 um (Methods; the ReadMe drawing's
    20 um sites with 2.5 um gaps) or 25 um (paireddistances.py)."""
    m = probe_map.copy()
    if n_channels == 32:
        m["u"] = (m.col - 1) * 18.0 * side_sign
        m["k"] = m.groupby("col").y.rank(method="first") - 1
        m["z"] = np.where(m.col == 1, 275.0 - 25.0 * m.k, 275.0 - 37.5 - 25.0 * m.k)
    else:
        m["u"] = m.col * pitch128
        m["z"] = (m.row.max() - m.row) * pitch128
    return m[["channel", "u", "z"]].set_index("channel")


def distances(pos: pd.DataFrame, ref_uz, extra_xyz, juxta_xyz, code_sign=True):
    """Distance from the pipette tip to each site, as eval_dist in paireddistances.py.

    Site positions minus the reference point (ref_uz, the point the extracellular coordinates refer to), the
    along-shank coordinate rotated by the 48.2 degree tilt into X (cos) and Z (sin), Z of both coordinate sets
    negated. code_sign=True: site - IVM + juxta, as the code writes it; False: site + IVM - juxta, the
    geometric reading (the site's position in manipulator space minus the pipette's)."""
    u = pos.u.values - ref_uz[0]
    z = pos.z.values - ref_uz[1]
    p = np.c_[z * np.cos(TILT), u, z * np.sin(TILT)]
    e = np.asarray(extra_xyz, float) * [1, 1, -1]
    j = np.asarray(juxta_xyz, float) * [1, 1, -1]
    s = p - e + j if code_sign else p + e - j
    return pd.Series(np.linalg.norm(s, axis=1), index=pos.index)


# --- one pass over a pair's archive ------------------------------------------------------------------------

def open_archive(archive: str):
    """A forward-only stream of the pair's tar.gz (fsspec's HTTP stream, no file on disk)."""
    import aiohttp
    # aiohttp's default limit of 300 s on a whole request would cut the stream of a large archive
    fs = fsspec.filesystem("http", skip_instance_cache=True,
                           client_kwargs={"timeout": aiohttp.ClientTimeout(total=None, sock_connect=60, sock_read=300)})
    f = fs.open(f"{BASE}/data/{archive}.tar.gz", block_size=0)
    return f, tarfile.open(fileobj=f, mode="r|gz")


def process_pair(archive: str, threshold_V: float, adc_channel: int | None = None, gain: float | None = None,
                 variant_gain: float | None = None, keep_amp: bool = False, shift_s: float = 0.05,
                 more_shifts_s=tuple(k * 0.05 for k in range(-10, 11) if k not in (0, 1)),
                 chunk_samples: int = 300000) -> dict:
    """Read one pair's archive once and return what the claims need.

    threshold_V, adc_channel and gain are Table 1's (adc_channel and gain fall back to the ReadMe's). Returns the
    ReadMe, the probe map, the spike times, the juxtacellular waveform, the summed raw snippets around the spikes
    (and around the spike times shifted by `shift_s`, a control for the shared clock, and by each of
    `more_shifts_s`, +/-50 to +/-500 ms in steps of 50 ms, for a noise floor of the JTA; for a negative threshold
    also around the peaks find_peaks gives with keep="extreme"), a screen of every ADC channel for test pulses
    (`periodic_windows`), the recording's length,
    and, with keep_amp, the whole extracellular recording (int16 after removing the 32768 offset, or float32 for
    the recordings stored as float32)."""
    t0 = time.time()
    out = {"archive": archive, "members": []}
    f, tf = open_archive(archive)
    with f, tf:
        for m in tf:
            if not m.isfile():
                continue
            name = m.name.split("/")[-1]
            out["members"].append((name, m.size))
            if name.endswith("_ReadMe.docx"):
                out["readme"] = parse_readme(tf.extractfile(m).read())
            elif name.endswith("_MapElectrodes.pdf"):
                out["map"] = parse_map(tf.extractfile(m).read())
            elif name.startswith("adc") and name.endswith(".bin"):
                rd = out["readme"]
                nj = int(rd["Juxta_numChannels"])
                dt = np.dtype(rd["Juxta_dtype"].replace("np.", ""))
                raw = np.frombuffer(tf.extractfile(m).read(), dtype=dt).reshape(-1, nj)
                ch = int(rd["Juxta_ADC_used_channel"] if adc_channel is None else adc_channel)
                g = float(rd["Juxta_Gain"] if gain is None else gain)
                trace = np.ascontiguousarray(raw[:, ch])
                out["adc_ranges"] = np.c_[raw.min(0), raw.max(0)]
                out["adc_std"] = raw.astype(np.float32).std(0)
                out["test_pulse_scan"] = [periodic_windows(raw[:, k]) for k in range(nj)]
                del raw
                out["n_adc"] = len(trace)
                peaks, v = find_peaks(trace, threshold_V, g)
                out["peaks"], out["gain_used"], out["adc_channel_used"] = peaks, g, ch
                out["juxta_mean"], out["juxta_p2p_each"] = juxta_waveforms(v, peaks)
                out["juxta_mean_wide"], _ = juxta_waveforms(v, peaks, half=90)
                if threshold_V < 0:
                    out["peaks_extreme"], _ = find_peaks(trace, threshold_V, g, keep="extreme")
                    out["juxta_mean_extreme"], _ = juxta_waveforms(v, out["peaks_extreme"])
                if variant_gain is not None:
                    out["peaks_variant"], _ = find_peaks(trace, threshold_V, variant_gain)
                del v, trace
            elif name.startswith("amplifier") and name.endswith(".bin"):
                rd = out["readme"]
                nc = int(rd["Probe_numChannels"])
                dt = np.dtype(rd["Probe_dtype"].replace("np.", ""))
                out["n_amp"] = m.size // (nc * dt.itemsize)
                starts = {"spk": out["peaks"], "ctl": out["peaks"] + int(round(shift_s * FS))}
                for k, sh in enumerate(more_shifts_s):
                    starts[f"ctl{k}"] = out["peaks"] + int(round(sh * FS))
                if "peaks_extreme" in out:
                    starts["ext"] = out["peaks_extreme"]
                out["more_shifts_s"] = list(more_shifts_s)
                out.update(_stream_snippets(tf.extractfile(m), nc, dt, starts, chunk_samples,
                                            out["n_amp"] if keep_amp else 0))
    out["seconds"] = time.time() - t0
    return out


def _stream_snippets(fo, nc, dt, centres, chunk_samples, keep_n):
    """Sum raw snippets (centre - 192 to centre + 191, all channels) around each set of centres (sorted sample
    indices, by name) while the amplifier file streams past; returns sum_<name> and n_<name>_used."""
    offset = 32768 if dt == np.uint16 else 0
    starts = {k: np.sort(np.asarray(c)) - HALF for k, c in centres.items()}
    sums = {k: np.zeros((nc, SNIP + PAD)) for k in starts}
    used = {k: 0 for k in starts}
    nxt = {k: 0 for k in starts}
    carry = np.zeros((0, nc))
    pos = 0                                     # sample index of carry[0]
    kept = np.empty((keep_n, nc), dtype=np.float32 if dt.kind == "f" else np.int16) if keep_n else None
    filled = 0
    bytes_per = nc * dt.itemsize
    stds = []
    while True:
        b = fo.read(chunk_samples * bytes_per)
        if not b:
            break
        x = np.frombuffer(b, dtype=dt).reshape(-1, nc)
        x = x.astype(np.float64) if dt.kind == "f" else x.astype(np.int32) - offset
        if keep_n:
            kept[filled:filled + len(x)] = x
            filled += len(x)
        if len(stds) < 20:
            stds.append(x.std(0))
        buf = np.concatenate([carry, x]) if len(carry) else x
        end = pos + len(buf)
        for k, st in starts.items():
            i = nxt[k]
            while i < len(st) and st[i] + SNIP + PAD <= end:
                s0 = st[i] - pos
                if st[i] >= 0:
                    sums[k] += buf[s0:s0 + SNIP + PAD].T
                    used[k] += 1
                i += 1
            nxt[k] = i
        keep = SNIP + PAD
        carry = buf[-keep:]
        pos = end - len(carry)
    res = {"amp_std_first_chunks": np.mean(stds, 0) if stds else None}
    for k in starts:
        res[f"sum_{k}"], res[f"n_{k}_used"] = sums[k], used[k]
    if keep_n:
        res["amp"] = kept[:filled]
    return res


# --- SpikeDetekt (claims fig4d-easy-detection and fig4e-hard-detection) ------------------------------------

def adjacency(pos: pd.DataFrame, reading: str) -> dict:
    """The probe adjacency graph for SpikeDetekt, under the readings of claim fig4d-easy-detection.

    'pitch': sites within one pitch (25 um, the 32-channel probe's spacing along a column), which takes the
    diagonal neighbours (21.9 um) and the next site of the same column; 'delaunay': the Delaunay triangulation
    of the site positions; 'code': the authors' prb generator (Layouts/Probes/klustakwik_prb_generator.py,
    _generate_adjacency_graph with steps_r=3, steps_c=3, as neuronexus32chprobe.py calls it) on the probe's grid
    of 12.5 um rows and three columns: every site within rows -3 to +2 and columns -3 to +2 of a site. 'pitch'
    and 'delaunay' are the criterion's readings; 'code' is a variant, which the notebook checks edge by edge
    against the authors' function (authors_prb_graph)."""
    ch = pos.index.values
    xy = pos[["u", "z"]].values
    graph = {int(c): set() for c in ch}
    if reading == "pitch":
        d = np.linalg.norm(xy[:, None] - xy[None], axis=2)
        for i, j in zip(*np.nonzero((d > 0) & (d <= 25.0 + 1e-6))):
            graph[int(ch[i])].add(int(ch[j]))
    elif reading == "delaunay":
        from scipy.spatial import Delaunay
        for s in Delaunay(xy).simplices:
            for a in s:
                for b in s:
                    if a != b:
                        graph[int(ch[a])].add(int(ch[b]))
    elif reading == "code":
        rows = np.round((xy[:, 1].max() - xy[:, 1]) / 12.5).astype(int)
        cols = np.round((xy[:, 0] - xy[:, 0].min()) / 18.0).astype(int)
        grid = {(r, c): int(k) for r, c, k in zip(rows, cols, ch)}
        for (r, c), k in grid.items():
            for dr in range(-3, 3):
                for dc in range(-3, 3):
                    n = grid.get((r + dr, c + dc))
                    if n is not None and n != k:
                        graph[k].add(n)
                        graph[n].add(k)
    else:
        raise ValueError(reading)
    return graph


def spikedetekt(amp: np.ndarray, graph: dict, tempdir: str, **overrides):
    """Run klusta's SpikeDetekt with its default parameters (filter 500 Hz to 0.475 x 30 kHz = 14,250 Hz,
    third order, forward-backward; strong and weak thresholds 4.5 and 2 SD; the Results' values) on the
    recording (samples x channels). Returns event times (samples) and masks (events x channels). `overrides`
    replace defaults, for the variants of the notebook (not readings of the criterion)."""
    import os
    import warnings
    os.environ["TQDM_DISABLE"] = "1"            # no progress bars in the notebook
    np.object = object                          # klusta 3.0.16 uses np.object, removed from numpy
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")         # pkg_resources is deprecated (klusta imports it)
        from klusta.traces import SpikeDetekt
    from klusta.traces.default_settings import spikedetekt as defaults
    params = dict(defaults)
    params["sample_rate"] = FS
    params["probe_channels"] = {0: sorted(graph)}
    params["probe_adjacency_list"] = {k: set(v) for k, v in graph.items()}
    params.update(overrides)
    sd = SpikeDetekt(tempdir=tempdir, **params)
    out = sd.run_serial(amp)
    times = np.concatenate([np.atleast_1d(x) for x in out.spike_samples[0]])
    masks = np.concatenate([x for x in out.masks[0]])
    return times, masks


def peth_zero_bin(events: np.ndarray, spikes: np.ndarray, half_ms=0.5):
    """Events within +/-half_ms of a juxtacellular spike, counted over all (event, spike) pairs (the PETH's
    0 ms bin, as crosscorrelate and plt.hist in pairedcrosscorrelation.py)."""
    events = np.sort(events)
    h = half_ms * FS / 1000.0
    lo = np.searchsorted(events, spikes - h, side="left")
    hi = np.searchsorted(events, spikes + h, side="left")
    return int((hi - lo).sum())


def run_pair(task: dict) -> dict:
    """One worker's job: process_pair, and for the pairs of Fig. 4 SpikeDetekt under each adjacency reading.
    The extracellular recording itself is not returned."""
    import tempfile
    readings = task.pop("sd_readings", None)
    variants = task.pop("sd_variants", {})          # name -> (reading, parameter overrides)
    for attempt in range(3):                     # a network error restarts the archive from its start
        try:
            r = process_pair(**task, keep_amp=bool(readings))
            break
        except Exception as e:
            if attempt == 2:
                raise
            print(f"{task['archive']}: {type(e).__name__}, reading it again", flush=True)
    r["tries"] = attempt + 1
    if readings:
        t0 = time.time()
        pos = site_positions(r["map"], int(r["readme"]["Probe_numChannels"]))
        r["sd"] = {}
        for reading in readings:
            with tempfile.TemporaryDirectory() as td:
                r["sd"][reading] = spikedetekt(r["amp"], adjacency(pos, reading), td)
        for name, (reading, over) in variants.items():
            with tempfile.TemporaryDirectory() as td:
                r["sd"][name] = spikedetekt(r["amp"], adjacency(pos, reading), td, **over)
        r["sd_seconds"] = time.time() - t0
        del r["amp"]
    import resource
    r["maxrss_GB"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6
    return r
