"""Loading and measures for Harris & Gong (2026) on the Allen Visual Behavior Neuropixels data.

Harris & Gong (2026), "Nested spatiotemporal theta-gamma waves organize hierarchical processing
across the mouse visual cortex", Nature Communications, doi:10.1038/s41467-026-68893-4. The data
are DANDI:000713 at version 0.240702.1725, the version the paper's Data availability cites. Each
session has one NWB file (stimulus and trial tables, units, the electrodes table with CCF
coordinates) and one NWB file per probe with the LFP (1250 Hz, every fourth channel, 40 um apart).
Files are streamed with remfile and h5py; nothing is written to disk.

Where the parameters come from (claims file claims/harris-2026.yaml, "the criterion"; the paper,
"Methods, <section>"; the paper's code SpatiotemporalMotifs.jl v0.4.0 as cited by the claims file):

- Areas and their anatomical hierarchy scores: the claims file header (src/Plots.jl:39-40).
- Theta 3 to 10 Hz and gamma 30 to 100 Hz, fourth-order zero-phase Butterworth bandpass, Hilbert
  phase and amplitude per channel (Methods, theta traveling waves; gamma packets). The filter is
  applied as second-order sections forward and backward (scipy sosfiltfilt), a standard choice.
- A trial is 0.25 s before to 0.75 s after the stimulus onset (Methods, LFP preprocessing). Task
  trials are the change presentations of the active Natural_Images block, aligned to the change
  image's display time in the stimulus table (the code aligns to change_time_with_display_delay,
  src/Calculations.jl:296-297; the presentation table's start time includes the display delay);
  hit and miss from the trials table. Each window is read with 1 s of padding on each side and
  filtered before it is cut, so that filter edges fall outside the trial (a standard choice).
- Wavenumber k = -dphi/dx along the probe, central circular differences, in rad/mm; positive is
  superficial to deep (Methods, Eq. 8). Samples with negative instantaneous frequency are masked
  (Methods, theta traveling waves, paragraph 4). Order parameter R = mean of sign(k) over a
  probe's channels (Methods, Eq. 10).
- Power spectra: Welch periodogram, Hann window of 2500 samples with 10,000 samples of zero
  padding (0.1 Hz spacing), 50% overlap, 1 to 300 Hz (Methods, Power spectra; the 2 s window is
  what the stated padding and spacing imply at 1250 Hz). FOOOF fit with at most 8 peaks; the
  Methods' knee model on 1 to 300 Hz and the code's fixed model on 3 to 300 Hz (the criterion).
- Cortical channels are the LFP channels whose structure label is the probe's target area.
  Probe depth is the distance in um from the most superficial cortical channel (Methods, Depth
  estimation). Streamline depth is read from the Allen CCF 2017 Laplacian field
  (laplacian_10.nrrd, 0 at the pia and 1 at the white matter), the potential field the Methods'
  streamlines are computed from; the value at the channel's voxel is taken as its normalized
  streamline depth, an assumption (the paper projects along the streamlines, done in
  AllenNeuropixels.jl, which was not read). Channels with non-increasing streamline depth are
  removed (Methods, Depth estimation). Layers come from the CCF 2017 annotation volume at 25 um
  (annotation_25.nrrd) and the Allen structure ontology (structure graph 1), as the dataset's
  structure labels carry no layer.
- Values per channel are put on 20 common streamline depths by linear interpolation at the
  centres of 20 equal bins over 0 to 1 (the claims file's "20 common depths", Utils.jl:358-369;
  the interpolation is a standard choice).
- Gamma packets: the zero level of each burst's half maximum is the smaller of the nearest local
  minima on either side (Methods, gamma packets; Figure 5a legend), with the prominence bases as
  a second rule; the code's per-slice runs (fig5.jl:68-98) are kept beside the 2D components.
- Prony fits (Supplementary Figure 2 legend) and comodulograms (Methods, Phase-amplitude
  coupling) are computed on subsets of channels, trials and frequencies for cost; the notebook
  says which.
"""

import gzip
import io
import json
import re
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import signal, stats

DANDISET = "000713"
VERSION = "0.240702.1725"
API = "https://api.dandiarchive.org/api"

AREAS = ["VISp", "VISl", "VISrl", "VISal", "VISpm", "VISam"]
# Anatomical hierarchy scores of Siegle et al. 2021, as hard-coded in the paper's code
# (src/Plots.jl:39-40, quoted in the claims file header).
HIERARCHY = {"VISp": -0.357, "VISl": -0.093, "VISrl": -0.059, "VISal": 0.152, "VISpm": 0.327,
             "VISam": 0.441}
LAYERS = ["L1", "L2/3", "L4", "L5", "L6"]
FS = 1250.0
THETA = (3.0, 10.0)
GAMMA = (30.0, 100.0)
DEPTHS20 = (np.arange(20) + 0.5) / 20

# Allen project metadata that the dandiset's own metadata links (relatedResource,
# "IsMetadataFor"), pinned by S3 object version. Used for the abnormal histology and activity
# flags, which no NWB file holds.
ALLEN_META = ("https://visual-behavior-neuropixels-data.s3.us-west-2.amazonaws.com/"
              "visual-behavior-neuropixels/project_metadata/")
SESSIONS_CSV = ALLEN_META + "ecephys_sessions.csv?versionId=8YM2O27q.bpcSD6DWIJ1EHIMq9UixZ4W"
CCF = "https://download.alleninstitute.org/informatics-archive/current-release/mouse_ccf/"
ANNOTATION_URL = CCF + "annotation/ccf_2017/annotation_25.nrrd"
LAPLACIAN_URL = CCF + "cortical_coordinates/ccf_2017/laplacian_10.nrrd"
ONTOLOGY_URL = "http://api.brain-map.org/api/v2/structure_graph_download/1.json"

# Sessions the Methods (Session filtering) remove by hand; the last is in the Methods only.
MANUAL_EXCLUDE = [1047969464, 1099598937, 1069461581, 1099869737, 1128520325]
MANUAL_EXCLUDE_METHODS_ONLY = [1093642839]


# ---------------------------------------------------------------- archive access

def list_assets():
    """All assets of the pinned version: a DataFrame with path, size and asset_id."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    rows = []
    while url:
        d = requests.get(url, timeout=60).json()
        rows += [(a["path"], a["size"], a["asset_id"]) for a in d["results"]]
        url = d["next"]
    return pd.DataFrame(rows, columns=["path", "size", "asset_id"])


def s3_url(asset_id):
    r = requests.get(f"{API}/assets/{asset_id}/download/", allow_redirects=False, timeout=60)
    return r.headers["Location"]


def open_h5(asset_id):
    for attempt in range(4):
        try:
            return h5py.File(remfile.File(s3_url(asset_id)), "r")
        except Exception:
            if attempt == 3:
                raise
            time.sleep(5)


def _s(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def _col(g, name):
    v = g[name][:]
    if v.dtype.kind in "OS":
        v = np.array([_s(a) for a in v])
    return v


def read_session_meta(asset_id):
    """Metadata of one session file: ids, subject, electrodes, probes, trials table."""
    f = open_h5(asset_id)
    out = {"session_id": int(_s(f["identifier"][()]))}
    subj = f["general/subject"]
    out["mouse_id"] = _s(subj["subject_id"][()])
    out["genotype"] = _s(subj["genotype"][()])
    out["sex"] = _s(subj["sex"][()])
    out["age"] = _s(subj["age"][()])
    eg = f["general/extracellular_ephys"]
    el = eg["electrodes"]
    cols = ["id", "location", "probe_id", "probe_vertical_position", "probe_horizontal_position",
            "probe_channel_number", "valid_data", "x", "y", "z"]
    out["electrodes"] = pd.DataFrame({c: _col(el, c) for c in cols})
    probes = []
    for name in eg:
        if name.startswith("probe"):
            a = eg[name].attrs
            probes.append((name, int(a["probe_id"]), bool(a["has_lfp_data"]),
                           float(a["lfp_sampling_rate"])))
    out["probes"] = pd.DataFrame(probes, columns=["name", "probe_id", "has_lfp", "lfp_rate"])
    tr = f["intervals/trials"]
    tcols = ["start_time", "stop_time", "go", "catch", "hit", "miss", "false_alarm",
             "correct_reject", "aborted", "auto_rewarded", "response_time",
             "change_time_no_display_delay"]
    out["trials"] = pd.DataFrame({c: tr[c][:] for c in tcols})
    out["intervals"] = sorted(f["intervals"])
    f.close()
    return out


def session_assets(assets):
    """Session files (one per session) and probe LFP files, from the asset list."""
    a = assets.copy()
    a["subject"] = a.path.str.split("/").str[0].str.replace("sub-", "")
    ses = a[a.path.str.endswith(".nwb") & ~a.path.str.contains("_ecephys")
            & ~a.path.str.contains("_image")]
    prb = a[a.path.str.contains("_probe-") & a.path.str.endswith("_ecephys.nwb")].copy()
    prb["probe_id"] = prb.path.str.extract(r"probe-(\d+)_")[0].astype(int)
    return ses.reset_index(drop=True), prb.reset_index(drop=True)


def read_all_session_meta(ses, workers=8):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(read_session_meta, ses.asset_id))


# ---------------------------------------------------------------- CCF inputs

def _nrrd_stream(url):
    """Yield (header dict, generator of raw decompressed byte chunks) of a gzip NRRD file."""
    r = requests.get(url, stream=True, timeout=120)
    r.raise_for_status()
    it = r.iter_content(chunk_size=1 << 22)
    buf = b""
    while b"\n\n" not in buf:
        buf += next(it)
    head, rest = buf.split(b"\n\n", 1)
    hdr = {}
    for line in head.decode().splitlines()[1:]:
        if ":" in line and not line.startswith("#"):
            k, v = line.split(":", 1)
            hdr[k.strip()] = v.strip()
    d = zlib.decompressobj(16 + zlib.MAX_WBITS)

    def chunks():
        yield d.decompress(rest)
        for c in it:
            yield d.decompress(c)
        yield d.flush()
    return hdr, chunks()


def read_annotation():
    """CCF 2017 annotation at 25 um: a uint32 volume indexed [ap, dv, lr] in voxels."""
    hdr, ch = _nrrd_stream(ANNOTATION_URL)
    sizes = [int(s) for s in hdr["sizes"].split()]
    vol = np.frombuffer(b"".join(ch), dtype="<u4")
    return vol.reshape(sizes[::-1]).transpose(2, 1, 0), hdr


def read_ontology():
    d = requests.get(ONTOLOGY_URL, timeout=60).json()["msg"][0]
    out = {}

    def walk(n):
        out[n["id"]] = n["acronym"]
        for c in n["children"]:
            walk(c)
    walk(d)
    return out


def laplacian_at(points_um):
    """Value of the CCF 2017 Laplacian field (10 um) at each point (ap, dv, lr in um).

    The 4.8 GB volume is decompressed as a stream and only the needed voxels are kept."""
    hdr, ch = _nrrd_stream(LAPLACIAN_URL)
    sx, sy, sz = [int(s) for s in hdr["sizes"].split()]
    p = np.round(np.asarray(points_um, float) / 10).astype(int)
    p[:, 0] = np.clip(p[:, 0], 0, sx - 1)
    p[:, 1] = np.clip(p[:, 1], 0, sy - 1)
    p[:, 2] = np.clip(p[:, 2], 0, sz - 1)
    lin = p[:, 0] + sx * (p[:, 1] + sy * p[:, 2])
    order = np.argsort(lin)
    want = lin[order] * 4
    vals = np.full(len(lin), np.nan)
    pos = 0
    k = 0
    carry = b""
    for c in ch:
        c = carry + c
        n = len(c) - len(c) % 4
        end = pos + n
        while k < len(want) and want[k] < end:
            o = int(want[k] - pos)
            vals[order[k]] = np.frombuffer(c[o:o + 4], "<f4")[0]
            k += 1
        carry = c[n:]
        pos = end
        if k == len(want):
            break
    return vals


def read_session_table():
    """The Allen ecephys session table (pinned S3 object version), for the abnormality flags."""
    return pd.read_csv(io.StringIO(requests.get(SESSIONS_CSV, timeout=60).text))


def layer_of(acronym):
    """L1, L2/3, L4, L5 or L6 from a CCF isocortex acronym (6a and 6b are L6), else None."""
    m = re.match(r"^[A-Za-z-]+?(1|2/3|4|5|6a|6b)$", acronym or "")
    if not m:
        return None
    return {"1": "L1", "2/3": "L2/3", "4": "L4", "5": "L5", "6a": "L6", "6b": "L6"}[m.group(1)]


# ---------------------------------------------------------------- channels and selection

def probe_area(el_probe):
    """The target area of a probe: the visual area with most channels on it, or None."""
    loc = el_probe.location[el_probe.location.isin(AREAS)]
    if loc.empty:
        return None
    return loc.value_counts().index[0]


def lfp_channel_mask(el):
    """The LFP channels are every fourth channel (40 um apart), probe_channel_number % 4 == 2
    in the LFP files read; the notebook checks this against the LFP files of the analysed
    sessions, where it also drops channels that an LFP file lacks."""
    return el.probe_channel_number % 4 == 2


def cortical_channels(el, area):
    """Cortical LFP channels of one probe, superficial first, with probe depth (um)."""
    c = el[lfp_channel_mask(el) & (el.location == area)].copy()
    c = c.sort_values("probe_vertical_position", ascending=False)
    c["probe_depth"] = c.probe_vertical_position.max() - c.probe_vertical_position
    return c


def keep_increasing(depth):
    """Mask of channels kept when non-increasing streamline depths are removed (superficial
    first): a channel is kept when its depth exceeds every depth above it."""
    keep = np.zeros(len(depth), bool)
    best = -np.inf
    for i, d in enumerate(depth):
        if np.isfinite(d) and d > best:
            keep[i] = True
            best = d
    return keep


def dprime(trials, rolling=True, window=100, limits=(0.01, 0.99)):
    """Behavioural d' of a session from its trials table (go and catch trials, not aborted and
    not auto-rewarded). rolling: mean of the d' over a 100-trial rolling window (AllenSDK's
    mean_dprime, a reading); else one d' over the session. Rates clipped to [0.01, 0.99]."""
    t = trials[(trials.go | trials["catch"]) & ~trials.aborted.astype(bool)
               & ~trials.auto_rewarded.astype(bool)]
    hit = np.where(t.go, t.hit.astype(float), np.nan)
    fa = np.where(t["catch"], t.false_alarm.astype(float), np.nan)
    if rolling:
        h = pd.Series(hit).rolling(window, min_periods=1).mean().to_numpy()
        f = pd.Series(fa).rolling(window, min_periods=1).mean().to_numpy()
    else:
        h = np.array([np.nanmean(hit)])
        f = np.array([np.nanmean(fa)])
    h = np.clip(h, *limits)
    f = np.clip(f, *limits)
    d = stats.norm.ppf(h) - stats.norm.ppf(f)
    return float(np.nanmean(d))


# ---------------------------------------------------------------- signals

def bandpass(x, band, order=4, axis=0, causal=False):
    """Butterworth bandpass. Zero-phase (forward-backward) by default, as the Methods; causal
    for the variant of Supplementary Fig. 15."""
    sos = signal.butter(order, band, btype="bandpass", fs=FS, output="sos")
    if causal:
        return signal.sosfilt(sos, x, axis=axis)
    return signal.sosfiltfilt(sos, x, axis=axis)


def wavenumber(phase, dx_mm):
    """k = -dphi/dx by central circular differences along axis -1 (channels, superficial
    first), one-sided at the ends; rad/mm."""
    d = np.angle(np.exp(1j * np.diff(phase, axis=-1)))
    k = np.empty_like(phase)
    k[..., 1:-1] = (d[..., 1:] + d[..., :-1]) / 2
    k[..., 0] = d[..., 0]
    k[..., -1] = d[..., -1]
    return -k / dx_mm


def inst_freq(phase, axis=-2):
    """Instantaneous frequency (Hz) by central circular differences over time."""
    d = np.angle(np.exp(1j * np.diff(phase, axis=axis)))
    d = np.concatenate([np.take(d, [0], axis=axis), d], axis=axis)
    d2 = np.concatenate([d.take(range(1, d.shape[axis]), axis=axis),
                         np.take(d, [-1], axis=axis)], axis=axis)
    return (d + d2) / 2 * FS / (2 * np.pi)


def half_z(r, axis=None):
    """Half z-score, Methods Eq. 16."""
    return (r - np.nanmin(r, axis=axis, keepdims=True)) / np.nanstd(r, axis=axis, keepdims=True) \
        * np.sqrt(1 - 2 / np.pi)


def psd(x):
    """Welch PSD of each column of x: Hann 2500, nfft 12500, 50% overlap; 1 to 300 Hz."""
    f, p = signal.welch(x, fs=FS, window="hann", nperseg=2500, noverlap=1250, nfft=12500,
                        axis=0)
    m = (f >= 1) & (f <= 300)
    return f[m], p[m]


def to_depths(depth, values, grid=DEPTHS20):
    """Linear interpolation of channel values (last axis) onto common streamline depths."""
    values = np.asarray(values, float)
    return np.apply_along_axis(lambda v: np.interp(grid, depth, v, left=np.nan, right=np.nan),
                               -1, values)


# ---------------------------------------------------------------- statistics

def kendall_tau(x, y):
    m = np.isfinite(x) & np.isfinite(y)
    if m.sum() < 3:
        return np.nan
    return stats.kendalltau(np.asarray(x)[m], np.asarray(y)[m]).statistic


def bca_ci(x, rng, stat=np.median, n=10000, level=0.95):
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    if len(x) < 3:
        return (np.nan, np.nan)
    r = stats.bootstrap((x,), stat, n_resamples=n, confidence_level=level, method="BCa",
                        random_state=rng)
    return (float(r.confidence_interval.low), float(r.confidence_interval.high))


def depth_tau_test(taus_by_session, n_points, rng, n_perm=10000, _cache={}):
    """Two-sided Mann-Whitney U test of per-session taus against taus from random permutations
    of depth order (the claims file, Utils.jl:978-999). n_points is the number of depths. The
    permutation null is drawn once per generator and reused."""
    taus = np.asarray(taus_by_session, float)
    taus = taus[np.isfinite(taus)]
    key = (id(rng), n_points, n_perm)
    if key not in _cache:
        base = np.arange(n_points)
        null = np.empty(n_perm)
        for i in range(n_perm):
            null[i] = stats.kendalltau(base, rng.permutation(n_points)).statistic
        _cache[key] = null
    return stats.mannwhitneyu(taus, _cache[key], alternative="two-sided").pvalue


def group_tau_perm(values, rng, n_perm=100000, batch=2000, scores=None):
    """Group-level hierarchy correlation (claims file header; Utils.jl:962-976).

    values: array (sessions, 6 areas in AREAS order). Kendall's tau-b between hierarchy scores
    and the values pooled over sessions; p from shuffling area labels within each session, as
    the fraction of shuffles with |tau| >= |observed| (two-sided, the main reading) and with
    tau >= observed (one-sided, the Methods' literal form). Returns tau, p2, p1."""
    h = np.array([HIERARCHY[a] for a in AREAS]) if scores is None else np.asarray(scores)
    v = np.asarray(values, float)
    ok = np.isfinite(v)
    S, A = v.shape
    sess = np.repeat(np.arange(S), A)
    vv = v.ravel()
    keep = ok.ravel()
    vv = vv[keep]
    sv = np.sign(vv[:, None] - vv[None, :])
    hh = np.tile(h, S)[keep]
    obs_tau = stats.kendalltau(hh, vv).statistic
    iu = np.triu_indices(len(vv), 1)
    sv_u = sv[iu]

    def numer(hmat):
        sh = np.sign(hmat[:, :, None] - hmat[:, None, :])
        return (sh[:, iu[0], iu[1]] * sv_u).sum(axis=1)
    obs = numer(hh[None])[0]
    ge2 = ge1 = 0
    done = 0
    while done < n_perm:
        b = min(batch, n_perm - done)
        perm = np.argsort(rng.random((b, S, A)), axis=2)
        hp = h[perm].reshape(b, S * A)[:, keep]
        nm = numer(hp)
        ge2 += int((np.abs(nm) >= abs(obs) - 1e-9).sum())
        ge1 += int((nm >= obs - 1e-9).sum())
        done += b
    return float(obs_tau), (ge2 + 1) / (n_perm + 1), (ge1 + 1) / (n_perm + 1)


def individual_tau(values, rng, scores=None):
    """Individual-level hierarchy correlation: tau per session across the six areas, median over
    sessions; two-sided Wilcoxon signed-rank test of observed against one probe-shuffled tau
    per session (Methods, Statistics; Utils.jl:1009-1035). Returns median, IQR, p, taus."""
    h = np.array([HIERARCHY[a] for a in AREAS]) if scores is None else np.asarray(scores)
    v = np.asarray(values, float)
    obs, null = [], []
    for row in v:
        m = np.isfinite(row)
        if m.sum() < 3:
            continue
        obs.append(stats.kendalltau(h[m], row[m]).statistic)
        null.append(stats.kendalltau(rng.permutation(h)[m], row[m]).statistic)
    obs = np.array(obs)
    null = np.array(null)
    p = stats.wilcoxon(obs, null).pvalue if len(obs) > 1 else np.nan
    q = np.percentile(obs, [25, 75]) if len(obs) else [np.nan, np.nan]
    return float(np.median(obs)), float(q[1] - q[0]), float(p), obs


def bh(p):
    """Benjamini-Hochberg adjusted p-values (NaN kept)."""
    p = np.asarray(p, float)
    out = np.full(p.shape, np.nan)
    m = np.isfinite(p)
    if m.any():
        from statsmodels.stats.multitest import multipletests
        out[m] = multipletests(p[m], method="fdr_bh")[1]
    return out


# ---------------------------------------------------------------- per-session extraction

# Functional hierarchy distances of Siegle et al. 2021 (claims file header; fig4.jl:50-58 reads
# them), from the Allen Institute's neuropixels_platform_paper repository at a fixed commit.
FF_URL = ("https://raw.githubusercontent.com/AllenInstitute/neuropixels_platform_paper/"
          "4f8bcc26fa6fbec1ae687c650bacc9ea67a7036d/data/processed_data/FFscore_grating_10.npy")
PAD = 1.0          # s of padding read on each side of a trial window before filtering
PRE, POST = 0.25, 0.75
NT = int(round((PRE + POST) * FS))   # 1250 samples per trial
TT = (np.arange(NT) / FS - PRE)      # trial time (s)
DEPTHS19 = np.arange(1, 20) * 0.05
DEPTHS5 = np.array([0.1, 0.3, 0.5, 0.7, 0.9])


def read_ff():
    """Functional distance matrix (6 x 6). The file holds a (3, 6, 6) array whose first slice
    is the score matrix; its area order is taken to be AREAS (Siegle et al.'s order, an
    assumption). D[i, j] = (M[j, i] - M[i, j]) / 2 is positive when j is higher than i, as
    a_j - a_i is for the anatomical scores."""
    m = np.load(io.BytesIO(requests.get(FF_URL, timeout=60).content), allow_pickle=True)[0]
    return (m.T - m) / 2


def anat_dist():
    h = np.array([HIERARCHY[a] for a in AREAS])
    return h[None, :] - h[:, None]


def hier_order_param(phase, freq_ok, D):
    """A_theta (Methods, Eq. 15): phase (..., 6 areas), mask of valid samples (..., 6), D the
    distance matrix D[i, j] (positive when j is higher), rescaled to max |D| = 1. Mean over
    ordered pairs i != j of -sgn(angle(phi_j - phi_i)) / D[i, j], pairs with a masked sample
    dropped."""
    D = D / np.nanmax(np.abs(D))
    num = 0.0
    cnt = 0.0
    for i in range(6):
        for j in range(6):
            if i == j:
                continue
            d = np.angle(np.exp(1j * (phase[..., j] - phase[..., i])))
            ok = freq_ok[..., i] & freq_ok[..., j]
            num = num + np.where(ok, -np.sign(d) / D[i, j], 0.0)
            cnt = cnt + ok
    with np.errstate(invalid="ignore", divide="ignore"):
        return num / cnt


class RangeLFP:
    """The LFP array of a probe file, read by HTTP range requests in parallel threads.

    The array is stored contiguous and uncompressed (time x channels, float32), so a block of
    rows is one byte range of the file; h5py gives its offset."""

    def __init__(self, url, offset, shape):
        self.url, self.offset, self.shape = url, offset, shape
        self.row = shape[1] * 4

    def _get(self, a, b):
        for attempt in range(5):
            try:
                r = requests.get(self.url, timeout=120, headers={
                    "Range": f"bytes={self.offset + a * self.row}-{self.offset + b * self.row - 1}"})
                r.raise_for_status()
                x = np.frombuffer(r.content, "<f4")
                if len(x) == (b - a) * self.shape[1]:
                    return x.reshape(b - a, self.shape[1])
            except Exception:
                pass
            time.sleep(3)
        raise IOError(f"range read failed: rows {a} to {b}")

    def rows(self, spans, workers=8):
        with ThreadPoolExecutor(workers) as ex:
            return list(ex.map(lambda ab: self._get(*ab), spans))

    def block(self, a, b, piece=50000):
        spans = [(i, min(i + piece, b)) for i in range(a, b, piece)]
        return np.concatenate(self.rows(spans))


def _reader(asset_id):
    url = s3_url(asset_id)
    f = h5py.File(remfile.File(url), "r")
    g = [k for k in f["acquisition"]][0]
    d = f["acquisition"][g][g + "_data"]
    ts = d["timestamps"]
    n = ts.shape[0]
    t0, t1 = float(ts[0]), float(ts[n - 1])
    dt = (t1 - t0) / (n - 1)
    probe_ts = ts[::200000]
    dev = np.max(np.abs(probe_ts - (t0 + np.arange(len(probe_ts)) * 200000 * dt)))
    ids = d["electrodes"][:]
    elid = f["general/extracellular_ephys/electrodes/id"][:]
    chan_ids = elid[ids]
    dat = d["data"]
    assert dat.chunks is None and dat.compression is None and dat.dtype == np.float32
    lfp = RangeLFP(url, dat.id.get_offset(), dat.shape)
    return f, lfp, t0, dt, n, dev, chan_ids


def _phase_amp(x, band, axis=0, causal=False):
    a = signal.hilbert(bandpass(x, band, axis=axis, causal=causal), axis=axis)
    return np.angle(a), np.abs(a)


def fooof_fit(f, p, mode, rng):
    """FOOOF fit, at most 8 peaks; returns offset b, knee k (0 for fixed), exponent alpha, and
    the aperiodic fit L(f) in log10 power over f."""
    from fooof import FOOOF
    fm = FOOOF(max_n_peaks=8, aperiodic_mode=mode, verbose=False)
    fm.fit(f, p, rng)
    ap = fm.aperiodic_params_
    if mode == "knee":
        b, k, a = ap
    else:
        (b, a), k = ap, 0.0
    L = b - np.log10(k + f ** a)
    return b, k, a, L


def spectral_measures(f, P, modes=(("knee", (1, 300)), ("fixed", (3, 300)))):
    """Per channel (columns of P): FOOOF under both readings and residual measures.

    Knee on 1 to 300 Hz (the Methods) and fixed on 3 to 300 Hz (the code). R(f) = P / 10**L.
    Residual theta and gamma power by Eq. 5 with denominator over 3 to 300 Hz (Methods) and
    1 to 300 Hz (code, fig2.jl:561-562)."""
    out = {}
    df = f[1] - f[0]
    for mode, rng in modes:
        rng = list(rng)
        res, ex, off = [], [], []
        th3, th1, ga3, ga1 = [], [], [], []
        for c in range(P.shape[1]):
            p = P[:, c]
            try:
                b, k, a, L = fooof_fit(f, p, mode, rng)
            except Exception:
                b = k = a = np.nan
                L = np.full(len(f), np.nan)
            ap = 10 ** L
            res.append(p / ap)
            ex.append(a)
            off.append(b)
            d3 = p[f >= 3].sum() * df
            d1 = p.sum() * df
            mt = (f >= THETA[0]) & (f <= THETA[1])
            mg = (f >= GAMMA[0]) & (f <= GAMMA[1])
            nt = (p[mt] - ap[mt]).sum() * df
            ng = (p[mg] - ap[mg]).sum() * df
            th3.append(nt / d3)
            th1.append(nt / d1)
            ga3.append(ng / d3)
            ga1.append(ng / d1)
        out[mode] = dict(residual=np.array(res, np.float32), exponent=np.array(ex),
                         offset=np.array(off), theta3=np.array(th3), theta1=np.array(th1),
                         gamma3=np.array(ga3), gamma1=np.array(ga1))
    return out


def modulation_index(phase, amp, nbins, axis=0):
    """Tort modulation index (Methods, Eq. 17 to 19) and the preferred phase (centre of the bin
    with the largest mean amplitude), along axis."""
    edges = np.linspace(-np.pi, np.pi, nbins + 1)
    centres = (edges[:-1] + edges[1:]) / 2
    b = np.clip(np.digitize(phase, edges) - 1, 0, nbins - 1)
    means = []
    for k in range(nbins):
        m = b == k
        s = np.where(m, amp, 0).sum(axis=axis)
        n = m.sum(axis=axis)
        with np.errstate(invalid="ignore", divide="ignore"):
            means.append(s / n)
    r = np.stack(means, 0)
    r = r / np.nansum(r, axis=0, keepdims=True)
    with np.errstate(invalid="ignore", divide="ignore"):
        mi = np.nansum(r * np.log(nbins * r), axis=0) / np.log(nbins)
    pref = centres[np.nanargmax(np.nan_to_num(r, nan=-1), axis=0)]
    return mi, pref


def _last_run(m):
    """Length of the last run of True along the last axis (0 where there is none)."""
    n = m.shape[-1]
    idx = np.arange(n)
    has = m.any(-1)
    end = n - 1 - np.argmax(m[..., ::-1], -1)                       # last True
    before = np.where(~m & (idx < end[..., None]), idx, -1).max(-1)  # last False before it
    return np.where(has, end - before, 0)


def gamma_packets(amp_n):
    """Gamma packets of one probe (Methods, gamma packets). amp_n: half-z-scored gamma amplitude
    (trials, time, channels). Per channel and trial, peaks with prominence >= 2; the duration of
    each is its full width at half its height above the zero level; the time points within that
    width are masked; connected components of the (time, channel) mask of each trial give
    packets, with duration and width from their bounding boxes. The zero level has two rules:
    "adjacent", the smaller of the nearest local minima on either side of the peak (Methods,
    "the height of the smallest adjacent minimum"; Figure 5a legend, "from the closest minima"),
    the main one, and "bases", the smaller of find_peaks' prominence bases (the lowest point out
    to the next higher peak). Returns the packets (trial, onset sample, duration in s, width in
    um, rule) and, for the "adjacent" mask, the code's runs (fig5.jl:68-98): per trial and
    channel the length of the last run of masked time points (s), and per trial and time point
    the length of the last run of masked channels (um); 0 where there is none."""
    from scipy import ndimage
    rows = []
    ntr, nt, nch = amp_n.shape
    last_t = np.zeros((ntr, nch), np.float32)
    last_x = np.zeros((ntr, nt), np.float32)
    for tr in range(ntr):
        masks = {"adjacent": np.zeros((nt, nch), bool), "bases": np.zeros((nt, nch), bool)}
        for c in range(nch):
            x = amp_n[tr, :, c]
            pk, pr = signal.find_peaks(x, prominence=2)
            if not len(pk):
                continue
            mins = np.where((x[1:-1] <= x[:-2]) & (x[1:-1] <= x[2:]))[0] + 1
            j = np.searchsorted(mins, pk)
            lmin = np.where(j > 0, mins[np.maximum(j - 1, 0)] if len(mins) else 0, 0)
            rmin = np.where(j < len(mins), mins[np.minimum(j, len(mins) - 1)] if len(mins)
                            else nt - 1, nt - 1)
            for rule, lo, hi in [("adjacent", lmin, rmin),
                                 ("bases", pr["left_bases"], pr["right_bases"])]:
                for p, lb, rb in zip(pk, lo, hi):
                    zero = min(x[lb], x[rb])
                    half = (x[p] + zero) / 2
                    l = p
                    while l > 0 and x[l - 1] > half:
                        l -= 1
                    r = p
                    while r < nt - 1 and x[r + 1] > half:
                        r += 1
                    masks[rule][l:r + 1, c] = True
        for rule, mask in masks.items():
            lab, n = ndimage.label(mask)
            for sl in ndimage.find_objects(lab):
                ts, cs = sl
                rows.append((tr, ts.start, (ts.stop - ts.start) / FS,
                             (cs.stop - cs.start) * 40.0, rule))
        last_t[tr] = _last_run(masks["adjacent"].T) / FS
        last_x[tr] = _last_run(masks["adjacent"]) * 40.0
    return (pd.DataFrame(rows, columns=["trial", "onset", "duration", "width", "rule"]),
            dict(last_t=last_t, last_x=last_x, nt=nt, nch=nch))


def prony_dominant(x, order, fs):
    """Prony fit of each row of x (series, time) with `order` damped complex exponentials
    (linear prediction by least squares, roots of the prediction polynomial, amplitudes by least
    squares). The dominant component is the one whose reconstruction (a conjugate pair taken
    together) has the smallest RMSE against the series (Supplementary Figure 2 legend). Returns
    its frequency (Hz) and amplitude per series."""
    ns, n = x.shape
    p = order
    A = np.stack([x[:, p - k - 1:n - k - 1] for k in range(p)], -1)     # (ns, n-p, p)
    b = x[:, p:]
    AtA = A.transpose(0, 2, 1) @ A + 1e-9 * np.eye(p)
    a = np.linalg.solve(AtA, (A.transpose(0, 2, 1) @ b[..., None]))[..., 0]
    comp = np.zeros((ns, p, p))
    comp[:, 0, :] = a
    comp[:, np.arange(1, p), np.arange(p - 1)] = 1
    z = np.linalg.eigvals(comp)                                         # (ns, p)
    t = np.arange(n)
    with np.errstate(all="ignore"):
        V = z[:, None, :] ** t[None, :, None]                           # (ns, n, p)
        VhV = V.conj().transpose(0, 2, 1) @ V + 1e-9 * np.eye(p)
        h = np.linalg.solve(VhV, V.conj().transpose(0, 2, 1) @ x[..., None].astype(complex))[..., 0]
        c = V * h[:, None, :]
        rec = np.where(np.abs(z.imag)[:, None, :] > 1e-12, 2 * c.real, c.real)
        rmse = np.sqrt(np.mean((x[..., None] - rec) ** 2, 1))
    rmse = np.where((z.imag < -1e-12) | ~np.isfinite(rmse), np.inf, rmse)
    k = np.argmin(rmse, 1)
    zk = z[np.arange(ns), k]
    hk = h[np.arange(ns), k]
    freq = np.abs(np.angle(zk)) * fs / (2 * np.pi)
    amp = np.where(np.abs(zk.imag) > 1e-12, 2, 1) * np.abs(hk)
    return freq, amp


PHASE_CENTRES = np.arange(3, 12 + 1e-9, 0.25)
AMP_CENTRES_COARSE = np.arange(25, 125 + 1e-9, 5.0)


def comodulogram(x, axis=0, cut=None, nbins=(18, 20)):
    """Tort modulation index for phase bands centred at 3 to 12 Hz in 0.25 Hz steps (2 Hz wide)
    and amplitude bands centred at 25 to 125 Hz in 5 Hz steps (20 Hz wide; the criterion's 1 Hz
    step thinned for cost), per channel. x: (time, channels) or (trials, time, channels) with
    axis the time axis; cut: slice of the time axis kept after filtering. Returns
    {nbins: (phase bands, amplitude bands, channels)}."""
    def band(lo, hi, phase):
        y = signal.hilbert(bandpass(x, (lo, hi), axis=axis), axis=axis)
        if cut is not None:
            y = np.take(y, range(cut.start, cut.stop), axis=axis)
        y = np.angle(y) if phase else np.abs(y)
        return y.reshape(-1, y.shape[-1]).astype(np.float32)
    amps = [band(c - 10, c + 10, False) for c in AMP_CENTRES_COARSE]
    nch = x.shape[-1]
    out = {}
    for nb in nbins:
        out[nb] = np.full((len(PHASE_CENTRES), len(AMP_CENTRES_COARSE), nch), np.nan)
    for i, c in enumerate(PHASE_CENTRES):
        ph = band(c - 1, c + 1, True)
        for nb in nbins:
            bi = np.clip(((ph + np.pi) / (2 * np.pi) * nb).astype(int), 0, nb - 1)
            idx = (bi + nb * np.arange(nch)[None]).ravel()
            cnt = np.bincount(idx, minlength=nb * nch).reshape(nch, nb)
            for j, am in enumerate(amps):
                s = np.bincount(idx, weights=am.ravel(), minlength=nb * nch).reshape(nch, nb)
                r = s / np.maximum(cnt, 1)
                r = r / r.sum(1, keepdims=True)
                with np.errstate(divide="ignore", invalid="ignore"):
                    out[nb][i, j] = np.nansum(r * np.log(nb * r), 1) / np.log(nb)
    return out


def ppc(ph):
    """Pairwise phase consistency (Vinck et al. 2010; Methods, Eq. 20) from spike phases."""
    n = len(ph)
    if n < 2:
        return np.nan
    s = np.abs(np.exp(1j * ph).sum()) ** 2
    return (s - n) / (n * (n - 1))


def read_stimuli(asset_id):
    """Stimulus and trial tables of one session file."""
    f = open_h5(asset_id)
    stim = {}
    for name in f["intervals"]:
        g = f["intervals"][name]
        keep = [c for c in ["start_time", "stop_time", "stimulus_block", "is_change", "active",
                            "trials_id", "omitted", "color", "go", "catch", "hit", "miss",
                            "aborted", "auto_rewarded", "response_time", "false_alarm",
                            "correct_reject"] if c in g]
        stim[name] = pd.DataFrame({c: _col(g, c) for c in keep})
    f.close()
    return stim


def task_events(stim):
    """Change onsets of the active and passive Natural_Images blocks, flash onsets and the
    longest spontaneous interval. The active change trials carry hit, miss and the response
    latency from the trials table (joined on trials_id)."""
    ni = [k for k in stim if k.startswith("Natural_Images")][0]
    p = stim[ni]
    tr = stim["trials"]
    act = p[p.active.astype(bool)]
    ch = act[act.is_change.astype(bool)].copy()
    ch["hit"] = tr.hit.to_numpy()[ch.trials_id.astype(int)].astype(bool)
    ch["miss"] = tr.miss.to_numpy()[ch.trials_id.astype(int)].astype(bool)
    ch["latency"] = tr.response_time.to_numpy()[ch.trials_id.astype(int)] - ch.start_time
    ch = ch[ch.hit | ch.miss]
    pas = p[~p.active.astype(bool) & p.is_change.astype(bool)]
    fl = stim["flash_250ms_presentations"]
    sp = stim["spontaneous_presentations"]
    sp = sp.iloc[np.argmax((sp.stop_time - sp.start_time).to_numpy())]
    return dict(change=ch.reset_index(drop=True), passive=pas.start_time.to_numpy(),
                flash=fl.start_time.to_numpy(), flash_color=fl.color.to_numpy(),
                spont=(float(sp.start_time), float(sp.stop_time)),
                active=(float(act.start_time.min()), float(act.stop_time.max())))


def read_units(asset_id, peak_ids):
    """Units whose peak channel is in peak_ids: metadata and spike times."""
    f = open_h5(asset_id)
    u = f["units"]
    pk = u["peak_channel_id"][:]
    sel = np.where(np.isin(pk, list(peak_ids)))[0]
    idx = u["spike_times_index"][:]
    cols = {c: u[c][:][sel] for c in ["id", "peak_channel_id", "isi_violations",
                                      "amplitude_cutoff", "presence_ratio", "firing_rate"]}
    q = u["quality"][:][sel]
    cols["quality"] = np.array([_s(a) for a in q])
    st = u["spike_times"]

    def get(i):
        a = idx[i - 1] if i > 0 else 0
        return st[a:idx[i]]
    with ThreadPoolExecutor(8) as ex:
        spikes = list(ex.map(get, sel))
    f.close()
    df = pd.DataFrame(cols)
    df["spikes"] = spikes
    return df


def _windows(data, t0, dt, n, col, onsets, pre, post):
    m = int(round((pre + post) * FS))
    spans = []
    for t in onsets:
        i0 = int(round((t - pre - t0) / dt))
        spans.append((i0, i0 + m))
    return np.stack([x[:, col] for x in data.rows(spans)]).astype(np.float32) * 1e6


def _block(data, t0, dt, col, a, b):
    i0 = int(round((a - t0) / dt))
    i1 = int(round((b - t0) / dt))
    return data.block(i0, i1)[:, col].astype(np.float32) * 1e6, t0 + i0 * dt


def _waves(phase, dx_mm, axis_t=1):
    """Masked wavenumber and order parameter from phase (..., time, channels)."""
    k = wavenumber(phase, dx_mm)
    fr = inst_freq(phase, axis=axis_t)
    ok = fr > 0
    km = np.where(ok, k, np.nan)
    with np.errstate(invalid="ignore"):
        R = np.nanmean(np.sign(km), axis=-1)
    return km, R, ok


def probe_products(asset_id, chans, ev, perm_seed, spikes=None):
    """Everything computed on one probe of one session (see the notebook for what each is).
    Cortical channels missing from the LFP file are dropped first; perm_seed seeds the
    channel shuffle of the Supplementary Fig. 3 null."""
    f, data, t0, dt, n, dev, chan_ids = _reader(asset_id)
    n_before = len(chans)
    chans = chans[chans.id.isin(chan_ids)].reset_index(drop=True)
    perm_ch = np.random.default_rng(perm_seed).permutation(len(chans))
    nearest19 = np.abs(chans.sdepth.to_numpy()[None, :] - DEPTHS19[:, None]).argmin(1)
    nearest20 = np.abs(chans.sdepth.to_numpy()[None, :] - DEPTHS20[:, None]).argmin(1)
    nearest5 = np.abs(chans.sdepth.to_numpy()[None, :] - DEPTHS5[:, None]).argmin(1)
    spike_chan = None
    if spikes is not None:
        cvp = chans.probe_vertical_position.to_numpy()
        spike_chan = dict(zip(spikes.id, np.abs(spikes.vpos.to_numpy()[:, None]
                                                 - cvp[None, :]).argmin(1)))
    pos = {c: i for i, c in enumerate(chan_ids)}
    col = np.array([pos[c] for c in chans.id])
    order = np.argsort(col)
    colsorted = col[order]
    inv = np.argsort(order)
    out = {"ts_dev": dev, "dt": dt, "n_lfp_channels": len(chan_ids), "chans": chans,
           "n_dropped": n_before - len(chans)}
    dx = 0.04
    pads = int(PAD * FS)

    def rd_win(onsets):
        x = _windows(data, t0, dt, n, colsorted, onsets, PRE + PAD, POST + PAD)
        return x[..., inv]

    def rd_blk(a, b):
        x, ta = _block(data, t0, dt, colsorted, a, b)
        return x[:, inv], ta

    # flash block
    _tick(out, "flash block")
    fl = ev["flash"]
    xf, tf0 = rd_blk(fl[0] - 3, fl[-1] + 3)
    fq, P = psd(xf)
    out["freqs"] = fq
    out["flash_psd"] = P.astype(np.float32)
    out["flash_spec"] = spectral_measures(fq, P)
    ph, am = _phase_amp(xf, THETA)
    km, R, ok = _waves(ph[None], dx)
    idx = np.array([int(round((t - PRE - tf0) * FS)) for t in fl])
    sl = idx[:, None] + np.arange(NT)[None]
    kf = km[0][sl]                            # (flash, time, ch)
    with np.errstate(all="ignore"):
        out["flash_k_median"] = np.nanmedian(kf, axis=0)
    Rf = R[0][sl]
    out["flash_R"] = Rf.astype(np.float32)
    out["flash_phase19"] = ph[sl][..., nearest19].astype(np.float32)
    out["flash_ok19"] = ok[0][sl][..., nearest19]
    kn, Rn, _ = _waves(ph[None][..., perm_ch], dx)
    out["flash_events"] = (np.nanmean(Rf > 0.5), np.nanmean(Rf < -0.5),
                           np.nanmean(Rn[0][sl] > 0.5), np.nanmean(Rn[0][sl] < -0.5))
    del ph, am, km, R, ok, kf, kn, Rn
    _tick(out, "flash comodulogram")
    e = min(len(xf), int(66 * FS))
    out["comod_flash"] = comodulogram(xf[:e, nearest5], cut=slice(int(3 * FS), e - int(3 * FS)))
    del xf

    # spontaneous block
    _tick(out, "spontaneous block")
    a, b = ev["spont"]
    xs, _ = rd_blk(a, b)
    fq, P = psd(xs)
    out["spont_psd"] = P.astype(np.float32)
    out["spont_spec"] = spectral_measures(fq, P, modes=(("knee", (1, 300)),))
    ph, _ = _phase_amp(xs, THETA)
    _, ga = _phase_amp(xs, GAMMA)
    out["spont_pac18"], _ = modulation_index(ph, ga, 18)
    out["spont_pac20"], out["spont_pref20"] = modulation_index(ph, ga, 20)
    _, R, _ = _waves(ph[None], dx)
    _, Rn, _ = _waves(ph[None][..., perm_ch], dx)
    out["spont_events"] = (np.nanmean(R > 0.5), np.nanmean(R < -0.5), np.nanmean(Rn > 0.5),
                           np.nanmean(Rn < -0.5))
    del ph, ga, R, Rn
    _tick(out, "spontaneous comodulogram")
    e = min(len(xs), int(66 * FS))
    out["comod_spont"] = comodulogram(xs[:e, nearest5], cut=slice(int(3 * FS), e - int(3 * FS)))
    del xs

    # first 300 s of the active Natural_Images block
    _tick(out, "first 300 s of the active Natural_Images block")
    a, _ = ev["active"]
    xn, _ = rd_blk(a, a + 300)
    fq, P = psd(xn)
    out["ni_psd"] = P.astype(np.float32)
    out["ni_spec"] = spectral_measures(fq, P, modes=(("knee", (1, 300)),))
    del xn

    # active change trials
    _tick(out, "active change trials")
    chg = ev["change"]
    xw = rd_win(chg.start_time.to_numpy())             # (trials, time, ch)
    cut = slice(pads, pads + NT)
    raw = xw[:, cut]
    fq1, P1 = signal.periodogram(raw, fs=FS, window="hann", nfft=12500, axis=1)
    m = (fq1 >= 10) & (fq1 <= 300)
    out["supp1_exponent"] = {}
    for lab in ["hit", "miss"]:
        Pm = P1[chg[lab].to_numpy()].mean(0)[m]
        out["supp1_exponent"][lab] = np.array([fooof_fit(fq1[m], Pm[:, c], "fixed", [10, 300])[2]
                                               for c in range(Pm.shape[1])])
    # per-trial exponents (the criterion's second reading): 1 Hz periodogram of each trial, on
    # the channels nearest five depths and at most 25 hit and 25 miss trials (for cost)
    _tick(out, "per-trial 1/f exponents")
    rs = np.random.default_rng((seed("supp1-exponent-hit-miss"), perm_seed))
    out["supp1_trial"] = {}
    fq2, P2 = signal.periodogram(raw[..., nearest5], fs=FS, window="hann", nfft=1250, axis=1)
    m2 = (fq2 >= 10) & (fq2 <= 300)
    for lab in ["hit", "miss"]:
        tr_ = np.where(chg[lab].to_numpy())[0]
        tr_ = np.sort(rs.choice(tr_, min(25, len(tr_)), replace=False))
        out["supp1_trial"][lab] = np.array([[fooof_fit(fq2[m2], P2[t_, m2, c], "fixed", [10, 300])[2]
                                             for c in range(len(nearest5))] for t_ in tr_])
    del P1, P2
    # Prony fits of the 750 ms after image offset (Supplementary Figure 2 legend): 1 to 30 Hz,
    # z-scored over time, every 10th sample (125 Hz), channels nearest the 19 depths
    _tick(out, "Prony fits")
    i0 = pads + int(round((PRE + 0.25) * FS))
    y = signal.sosfiltfilt(signal.butter(4, (1, 30), btype="bandpass", fs=FS, output="sos"),
                           xw[..., nearest19], axis=1)[:, i0:i0 + int(round(0.75 * FS)):10]
    y = (y - y.mean(1, keepdims=True)) / y.std(1, keepdims=True)
    y = y.transpose(0, 2, 1).reshape(-1, y.shape[1]).astype(float)
    out["prony"] = {}
    for p in range(2, 11):
        fr_, am_ = prony_dominant(y, p, FS / 10)
        out["prony"][p] = (fr_.reshape(len(xw), 19).astype(np.float32),
                           am_.reshape(len(xw), 19).astype(np.float32))
    del y
    _tick(out, "task comodulogram")
    out["comod_task"] = comodulogram(xw[:80, :, nearest5], axis=1, cut=cut)   # first 80 trials
    ph, _ = _phase_amp(xw, THETA, axis=1)
    _, ga = _phase_amp(xw, GAMMA, axis=1)
    ph, ga = ph[:, cut], ga[:, cut]
    km, R, ok = _waves(ph, dx)
    out["neg_freq"] = (int((~ok).sum()), int(ok.size))
    hit = chg.hit.to_numpy()
    with np.errstate(all="ignore"):
        out["k_median_hit"] = np.nanmedian(km[hit], axis=0)
        out["k_median_miss"] = np.nanmedian(km[~hit], axis=0)
    out["R"] = R.astype(np.float32)
    th = bandpass(xw, THETA, axis=1)[:, cut]
    z = (th - th.mean(1, keepdims=True)) / th.std(1, keepdims=True)
    out["theta_lfp"] = z.mean(-1).astype(np.float32)
    out["phase19"] = ph[..., nearest19].astype(np.float32)
    out["ok19"] = ok[..., nearest19]
    _, Rn, _ = _waves(ph[..., perm_ch], dx)
    out["task_events"] = (np.nanmean(R > 0.5), np.nanmean(R < -0.5), np.nanmean(Rn > 0.5),
                          np.nanmean(Rn < -0.5))
    gz = half_z(ga.transpose(2, 0, 1).reshape(ga.shape[2], -1), axis=1)
    gz = gz.reshape(ga.shape[2], ga.shape[0], ga.shape[1]).transpose(1, 2, 0)
    _tick(out, "gamma packets")
    out["packets"], out["packet_runs"] = gamma_packets(gz)
    out["st_pac"], _ = modulation_index(ph, ga, 18, axis=0)         # (time, ch) over trials
    # per phase bin, the sum of gamma amplitude and the count over trials at the channels
    # nearest the 20 depths, for the modulation index pooled over sessions
    bi = np.clip(np.digitize(ph[..., nearest20], np.linspace(-np.pi, np.pi, 19)) - 1, 0, 17)
    g20 = ga[..., nearest20]
    out["st_bins"] = (np.stack([np.where(bi == k, g20, 0).sum(0) for k in range(18)], -1),
                      np.stack([(bi == k).sum(0) for k in range(18)], -1))
    del bi, g20
    out["ni_pac18"], _ = modulation_index(ph.reshape(-1, ph.shape[2]), ga.reshape(-1, ga.shape[2]), 18)
    out["ni_pac20"], out["ni_pref20"] = modulation_index(ph.reshape(-1, ph.shape[2]),
                                                         ga.reshape(-1, ga.shape[2]), 20)
    # band and filter variants (Supplementary Figs. 13 to 15)
    _tick(out, "band and filter variants (Supplementary Figs. 13 to 15)")
    out["variants"] = {}
    for name, band, causal in [("3-5", (3, 5), False), ("6-10", (6, 10), False),
                               ("causal", THETA, True)]:
        pv, _ = _phase_amp(xw, band, axis=1, causal=causal)
        pv = pv[:, cut]
        _, Rv, okv = _waves(pv, dx)
        out["variants"][name] = dict(R=Rv.astype(np.float32),
                                     phase19=pv[..., nearest19].astype(np.float32),
                                     ok19=okv[..., nearest19])
    # units
    _tick(out, "units")
    if spikes is not None and len(spikes):
        on = chg.start_time.to_numpy()
        urows = []
        gzt = gz
        edges = np.arange(-0.25, 0.75 + 1e-9, 0.015)
        for _, u in spikes.iterrows():
            c = spike_chan[u.id]
            st = u.spikes
            ph_all, am_all, trl, rel = [], [], [], []
            lo = np.searchsorted(st, on - PRE)
            hi = np.searchsorted(st, on + POST)
            counts = np.zeros((len(on), len(edges) - 1))
            for i in range(len(on)):
                s = st[lo[i]:hi[i]] - on[i]
                if len(s):
                    j = np.clip(np.round((s + PRE) * FS).astype(int), 0, NT - 1)
                    ph_all.append(ph[i, j, c])
                    am_all.append(gzt[i, j, c])
                    trl.append(np.full(len(s), i))
                    rel.append(s)
                counts[i] = np.histogram(s, edges)[0]
            if ph_all:
                ph_all = np.concatenate(ph_all)
                am_all = np.concatenate(am_all)
                trl = np.concatenate(trl)
                rel = np.concatenate(rel)
            else:
                ph_all = am_all = rel = np.array([])
                trl = np.array([], int)
            rate = counts / 0.015
            mu, sd = rate.mean(), rate.std()
            z = (rate - mu) / sd if sd > 0 else np.full_like(rate, np.nan)
            onw = (rel >= 0) & (rel < 0.25)
            hh = hit[trl] if len(trl) else np.array([], bool)
            ph_hit = ph_all[onw & hh]
            ph_miss = ph_all[onw & ~hh]
            urows.append(dict(
                unit=u.id, channel=c, n_spikes=len(ph_all), ppc=ppc(ph_all),
                pref=np.angle(np.exp(1j * ph_all).sum()) if len(ph_all) else np.nan,
                sac=np.mean(am_all) if len(am_all) else np.nan,
                pref_hit=np.angle(np.exp(1j * ph_hit).sum()) if len(ph_hit) else np.nan,
                pref_miss=np.angle(np.exp(1j * ph_miss).sum()) if len(ph_miss) else np.nan,
                n_hit=len(ph_hit), n_miss=len(ph_miss),
                rayleigh_hit=_rayleigh(ph_hit), rayleigh_miss=_rayleigh(ph_miss),
                psth_hit=np.nanmean(z[hit], 0), psth_miss=np.nanmean(z[~hit], 0),
                quality=u.quality, isi_violations=u.isi_violations,
                amplitude_cutoff=u.amplitude_cutoff, presence_ratio=u.presence_ratio))
        out["units"] = pd.DataFrame(urows)
    # passive change trials (Supplementary Fig. 3)
    _tick(out, "passive change trials (Supplementary Fig. 3)")
    xp = rd_win(ev["passive"])
    pp, _ = _phase_amp(xp, THETA, axis=1)
    _, Rp, _ = _waves(pp[:, cut], dx)
    out["passive_R_mean"] = np.nanmean(Rp, 0)
    _tick(out, "end")
    f.close()
    return out


def _tick(out, name):
    """Record the time at each stage of probe_products, for the timing table."""
    out.setdefault("timing", []).append((name, time.time()))


def _rayleigh(ph):
    n = len(ph)
    if n < 2:
        return np.nan
    R = np.abs(np.exp(1j * ph).sum())
    z = R ** 2 / n
    return float(np.exp(np.sqrt(1 + 4 * n + 4 * (n ** 2 - R ** 2)) - (1 + 2 * n)))


def session_products(sess, chans, probe_assets, D_func, perms, units=True, probe_threads=1):
    """All per-session products. sess: dict with session_id and asset_id; chans: the kept
    cortical channels of the session (columns id, probe_id, area, sdepth, layer, probe_depth,
    probe_vertical_position); probe_assets: probe_id -> asset_id; perms: per-session random
    permutations drawn in the notebook from each claim's generator."""
    t_start = time.time()
    stim = read_stimuli(sess["asset_id"])
    ev = task_events(stim)
    per_area = {}
    jobs = {}
    spikes = {}
    spike_chan = {}
    if units:
        allpk = set()
        el = sess["electrodes"]
        for a in AREAS:
            c = chans[chans.area == a]
            pid = c.probe_id.iloc[0]
            e = el[(el.probe_id == pid) & (el.location == a)]
            allpk |= set(e.id)
        U = read_units(sess["asset_id"], allpk)
        elpos = el.set_index("id").probe_vertical_position
        for a in AREAS:
            c = chans[chans.area == a]
            pid = c.probe_id.iloc[0]
            e = el[(el.probe_id == pid) & (el.location == a)]
            u = U[U.peak_channel_id.isin(e.id)].copy()
            u["vpos"] = elpos.loc[u.peak_channel_id].to_numpy()
            spikes[a] = u
    with ThreadPoolExecutor(probe_threads) as ex:
        for a in AREAS:
            c = chans[chans.area == a].reset_index(drop=True)
            jobs[a] = ex.submit(probe_products, probe_assets[c.probe_id.iloc[0]], c, ev,
                                perms["channels"][a], spikes.get(a))
        for a in AREAS:
            per_area[a] = jobs[a].result()
    res = {"session_id": sess["session_id"], "areas": per_area, "events": ev}
    # hierarchical order parameters (Methods, Eq. 15)
    Da = anat_dist()
    ah = {}
    for cond, pk, ok in [("task", "phase19", "ok19"), ("flash", "flash_phase19", "flash_ok19")]:
        ph = np.stack([per_area[a][pk] for a in AREAS], -1)     # (trials, time, 19, 6)
        okk = np.stack([per_area[a][ok] for a in AREAS], -1)
        for dname, D in [("anat", Da), ("func", D_func)]:
            ah[(cond, dname, "real")] = np.nanmean(hier_order_param(ph, okk, D), 0)
            Dn = D[np.ix_(perms["areas"], perms["areas"])]
            ah[(cond, dname, "null")] = np.nanmean(hier_order_param(ph, okk, Dn), 0)
    for name in ["3-5", "6-10", "causal"]:
        ph = np.stack([per_area[a]["variants"][name]["phase19"] for a in AREAS], -1)
        okk = np.stack([per_area[a]["variants"][name]["ok19"] for a in AREAS], -1)
        ah[(name, "anat", "real")] = np.nanmean(hier_order_param(ph, okk, Da), 0)
        Dn = Da[np.ix_(perms["areas"], perms["areas"])]
        ah[(name, "anat", "null")] = np.nanmean(hier_order_param(ph, okk, Dn), 0)
        for a in AREAS:
            del per_area[a]["variants"][name]["phase19"], per_area[a]["variants"][name]["ok19"]
    for a in AREAS:
        for k in ["phase19", "ok19", "flash_phase19", "flash_ok19"]:
            del per_area[a][k]
    res["hier"] = ah
    res["seconds"] = time.time() - t_start
    return res


# ---------------------------------------------------------------- aggregation helpers

def seed(claim, paper="harris-2026"):
    """The claim's seed (protocol, Write the entry)."""
    return zlib.crc32(f"{paper}/{claim}".encode())


def layer_bounds(chans):
    """Per probe, the streamline depth range [min, max] of each layer's channels."""
    rows = []
    for (sid, a), g in chans.groupby(["session_id", "area"]):
        for l in LAYERS:
            d = g.sdepth[g.layer == l]
            if len(d):
                rows.append((sid, a, l, d.min(), d.max()))
    return pd.DataFrame(rows, columns=["session_id", "area", "layer", "lo", "hi"])


def depth_layer(bounds, area=None):
    """Layer of each of the 20 common depths, from the median layer ranges (over probes of the
    area, or of all areas): a depth takes the layer whose median range centre is nearest. The
    paper plots unified boundaries (the most extreme over probes), which overlap; the median
    is used here to give each depth one layer (a standard choice)."""
    b = bounds if area is None else bounds[bounds.area == area]
    med = b.groupby("layer")[["lo", "hi"]].median().reindex(LAYERS)
    edges = [0.0]
    for l1, l2 in zip(LAYERS[:-1], LAYERS[1:]):
        edges.append((med.loc[l1, "hi"] + med.loc[l2, "lo"]) / 2)
    edges.append(1.0)
    lab = np.array([LAYERS[min(np.searchsorted(edges, d) - 1, 4)] for d in DEPTHS20])
    return lab, edges


def unified_range(bounds, layer):
    """Unified boundary of a layer (Methods, Depth estimation): the most extreme lower and
    upper depths over probes."""
    b = bounds[bounds.layer == layer]
    return float(b.lo.min()), float(b.hi.max())


def lda_fit(X, y, eps=0.5):
    """Regularized two-class LDA (Methods, Eq. 11 to 14): S_w = S_h + S_m + eps*lambda_1*I;
    w = S_w^-1 (mu_h - mu_m), the leading eigenvector of S_w^-1 S_b; hits project positive.
    The threshold is the midpoint of the projected class means (a standard choice)."""
    Xh, Xm = X[y], X[~y]
    mh, mm = Xh.mean(0), Xm.mean(0)
    A = np.vstack([Xh - mh, Xm - mm])
    G = A @ A.T                       # same nonzero eigenvalues as S_h + S_m = A'A
    lam = np.linalg.eigvalsh(G)[-1]
    c0 = eps * lam
    v = mh - mm
    # (A'A + c0 I)^-1 v by the Woodbury identity, as there are more features than trials
    w = (v - A.T @ np.linalg.solve(G + c0 * np.eye(len(G)), A @ v)) / c0
    c = (mh @ w + mm @ w) / 2
    return w, c


def lda_cv(X, y, rng, folds=5, repeats=20, shuffle_labels=False, probe_shuffle=None):
    """Mean balanced accuracy over stratified 5-fold, 20-repeat cross-validation (Methods).
    Features are standardized on the training folds and NaN set to 0. shuffle_labels gives
    the label-shuffled null (labels permuted once per repeat); probe_shuffle, a function of
    (X, rng), gives the probe-shuffled null."""
    from sklearn.model_selection import StratifiedKFold
    X = np.nan_to_num(np.asarray(X, float))
    y = np.asarray(y, bool)
    accs = []
    for r in range(repeats):
        yy = rng.permutation(y) if shuffle_labels else y
        XX = probe_shuffle(X, rng) if probe_shuffle is not None else X
        skf = StratifiedKFold(folds, shuffle=True, random_state=int(rng.integers(2**31)))
        for tr, te in skf.split(XX, yy):
            mu = XX[tr].mean(0)
            sd = XX[tr].std(0)
            sd[sd == 0] = 1
            Xtr = (XX[tr] - mu) / sd
            Xte = (XX[te] - mu) / sd
            w, c = lda_fit(Xtr, yy[tr])
            pred = Xte @ w > c
            t = yy[te]
            accs.append((np.mean(pred[t]) + np.mean(~pred[~t])) / 2)
    return float(np.mean(accs))


def coarse(x, k=8):
    """Mean over groups of k time points along the last axis (Methods, order parameter)."""
    n = x.shape[-1] // k * k
    return x[..., :n].reshape(*x.shape[:-1], -1, k).mean(-1)


def rank_biserial(d):
    """Matched-pairs rank-biserial correlation of differences d (Utils.jl:1338-1345 as the
    claims file cites): (sum of positive ranks - sum of negative ranks) / total rank sum."""
    d = np.asarray(d, float)
    d = d[np.isfinite(d) & (d != 0)]
    if not len(d):
        return np.nan
    r = stats.rankdata(np.abs(d))
    return float((r[d > 0].sum() - r[d < 0].sum()) / r.sum())


def circmean(a, w=None):
    a = np.asarray(a, float)
    m = np.isfinite(a)
    w = np.ones_like(a) if w is None else np.asarray(w, float)
    m &= np.isfinite(w)
    return float(np.angle((w[m] * np.exp(1j * a[m])).sum()))


def circdist(a, b):
    return np.abs(np.angle(np.exp(1j * (a - b))))
