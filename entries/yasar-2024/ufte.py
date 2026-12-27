"""Loading and measures for Zenodo record 11236154 (Yasar, Gombkoto et al. 2024, Nature Communications).

Where the parameters come from. "Code" is github.com/Neurotechnology-at-ETH-Zurich/UFTE_paper at commit
a00d2728aa348ca4abd769fbec01cd26a8628a3e, the code the paper links. The claims file cites it for each criterion.

- DAYS, FIRST_SESSION_S, SESSION_S, SAMPLE_RATE, TO_DELETE_RAT2, LEFT_OUT_RAT2, at least 10 spikes per session:
  Figure5DF.py and figure4DE_and_related_supplementaries.py. The first excerpt of Rat 2 is 984.9152 s long.
- BROKEN_OHM (5 MOhm at 1 kHz) and the z-score of 3: legend of Figure 2b, impedance_spectroscopy_figure.py, Figure4C.py.
- Contacts of Rat 2 by bundle: Concataneted_Analysis_NatCom.m (1-64 iHPC, 65-128 dHPC, 129-192 RSC, above 192 mPFC).
- Functional contacts of Rat 2 (124 hippocampal, 117 cortical): comment in figure4DE_and_related_supplementaries.py.
- 25 ms bins, Marcenko-Pastur bound, Otsu's method, activation strength: Methods, Identification of neuron ensembles.
- Tract line, ring width, pixel size: Figure4G.py, and Methods, Immunohistological processing, paragraph 3.
- PSTH bins, kernel, baseline and response bins of Figure 5b: Concataneted_Analysis_NatCom.m.
"""
import hashlib
import html
import io
import re
import time
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
import scipy.io
import tifffile
from scipy import stats

RECORD = "11236154"  # Zenodo record id; a record id pins a version
API = f"https://zenodo.org/api/records/{RECORD}"
SAMPLE_RATE = 20000
DAYS = {1: np.r_[[11, 13, 14, 18, 20, 25, 27, 33, 35], [41, 43, 47, 49, 54, 57, 61, 64, 68], [71, 75, 77, 82, 84, 89, 92, 95]],
        2: np.r_[[3, 7, 9, 14, 17, 21, 24, 28, 31], [35, 37, 42, 44, 49, 52, 56, 59, 63], [66, 70, 76, 80, 84, 87, 90]]}
FIRST_SESSION_S, SESSION_S = 984.9152, 1200.0
EDGES_RAT2 = np.r_[0, FIRST_SESSION_S + SESSION_S * np.arange(25)]
N_SAMPLES_RAT2 = 595698304  # default length of the joined recording in Concataneted_Analysis_NatCom.m
# (cluster index from 0, session index) pairs the code removes for violating the interval rule
TO_DELETE_RAT2 = np.array([[48, 12], [48, 13], [79, 12], [82, 7], [98, 0], [98, 13], [126, 8], [130, 21], [151, 21],
                           [156, 18], [252, 0], [264, 5], [265, 18], [273, 18], [283, 0], [283, 3], [283, 4], [283, 9],
                           [305, 1], [309, 5], [317, 21], [320, 10], [354, 5], [354, 6], [354, 11]])
LEFT_OUT_RAT2 = [48, 98]  # clusters the code leaves out of both single and multi units
MIN_SPIKES = 10
BROKEN_OHM = 5e6
FUNCTIONAL_RAT2 = {"hippocampus": 124, "cortex": 117}
LINE_X, LINE_Y = (14189 / 4, 16215 / 4), (2922 / 4, 7625 / 4)
UM_PER_PIXEL, RING_UM, RADIUS_UM = 0.325 * 4, 25, 500


# ---------------------------------------------------------------- reading the record

def _get(url, headers=None):
    """A GET that is repeated on a dropped connection or a busy server; a last failure is raised."""
    for attempt in range(5):
        try:
            r = requests.get(url, headers=headers, timeout=180)
            r.raise_for_status()
            return r
        except (requests.ConnectionError, requests.Timeout, requests.HTTPError):
            if attempt == 4:
                raise
            time.sleep(5 * (attempt + 1))


def record_files():
    """{file name: (size, md5)} as the archive states them now."""
    return {f["key"]: (f["size"], f["checksum"].split(":")[1]) for f in _get(API).json()["files"]}


def description_lines():
    """The archive's description of the record as lines of plain text, without the markup."""
    text = re.sub(r"<[^>]+>", "\n", _get(API).json()["metadata"]["description"])
    return [line for line in (" ".join(html.unescape(x).split()) for x in text.splitlines()) if line]


def read_bytes(key, files, parts=8):
    """One file of the record, read into memory in ranges; its size and MD5 must match the archive's."""
    size, md5 = files[key]
    url = f"{API}/files/{key}/content"
    if size < 2**21:
        data = _get(url).content
    else:
        edges = np.linspace(0, size, parts + 1).astype(int)

        def part(ab):
            r = _get(url, {"Range": f"bytes={ab[0]}-{ab[1] - 1}"})
            if len(r.content) != ab[1] - ab[0]:
                raise OSError(f"short read of {key}")
            return r.content
        with ThreadPoolExecutor(parts) as pool:
            data = b"".join(pool.map(part, zip(edges[:-1], edges[1:])))
    if len(data) != size or hashlib.md5(data).hexdigest() != md5:
        raise OSError(f"{key} does not match the archive's size and MD5")
    return data


def read_csv(key, files):
    return pd.read_csv(io.BytesIO(read_bytes(key, files)))


def read_figure5(files):
    """Figure_5_data.mat. Returns (variables, spikes of Rat 2). `waveform` and the copies of the spike arrays
    outside `Spike` are not kept."""
    data = io.BytesIO(read_bytes("Figure_5_data.mat", files))
    listing = scipy.io.whosmat(data)
    data.seek(0)
    skip = {"spikeClusters", "spikeTimes", "waveform", "spikeSites"}
    m = scipy.io.loadmat(data, variable_names=[n for n, *_ in listing if n not in skip])
    spike = m.pop("Spike")[0, 0]
    times = spike["Times"][0, 0]["spikeTimes"].ravel()
    cluster = spike["Cluster"][0, 0]["spikeCluster"].ravel()
    raw = {"n_events": len(times), "n_unassigned": int((cluster <= 0).sum()),
           "order_breaks": np.flatnonzero(np.diff(times) < 0)}
    for b in raw["order_breaks"][:1]:
        raw["max_cluster_before_break"] = int(cluster[:b + 1].max())
    keep = cluster > 0
    order = np.lexsort((times[keep], cluster[keep]))
    c, t = cluster[keep][order], times[keep][order]
    n = int(c.max())
    bounds = np.searchsorted(c, np.arange(1, n + 2))
    spikes = {"times": [t[bounds[i]:bounds[i + 1]] for i in range(n)],  # samples, sorted within a cluster
              "site": spike["Sites"][0, 0]["spikeSites"].ravel().astype(int),
              "note": np.array([str(x[0]) for x in spike["clusterNotes"][0, 0]["clusterNotes"].ravel()]),
              "waveform": spike["meanWfLocalRaw"][0, 0]["meanWfLocalRaw"], "raw": raw}
    return {k: v for k, v in m.items() if not k.startswith("__")}, spikes, listing


def names(cells):
    return np.array([str(x[0]) for x in cells.ravel()])


# ---------------------------------------------------------------- impedance

def impedance_sessions(magnitude, phase, rat, drop_all_outliers=False):
    """Session medians and quartiles over functional contacts, as Figure4C.py selects them."""
    a, p = magnitude.to_numpy(float)[1:], phase.to_numpy(float)[1:]  # the first row numbers the contacts
    days, a, p = a[:, 0], a[:, 1:], p[:, 1:]
    if rat == 1:
        a, p = np.delete(a, np.arange(128, 192), 1), np.delete(p, np.arange(128, 192), 1)
    whole = np.flatnonzero(a[0] <= BROKEN_OHM)
    outliers = whole[np.abs(stats.zscore(a[0][whole])) > 3]
    good = np.setdiff1d(whole, outliers if drop_all_outliers else outliers[:1])
    rows = []
    for i, day in enumerate(days):
        v = a[i, good]
        ok = v <= BROKEN_OHM
        q1, q2, q3 = np.quantile(v[ok], [.25, .5, .75]) / 1e3
        rows.append({"day": int(day), "n": int(ok.sum()), "median_kohm": q2, "iqr_kohm": q3 - q1, "q1": q1, "q3": q3,
                     "phase_deg": np.median(p[i, good][ok])})
    info = {"contacts": a.shape[1], "broken_before": a.shape[1] - len(whole), "outliers_before": len(outliers)}
    return pd.DataFrame(rows), info


# ---------------------------------------------------------------- units of Rat 2

def presence(spikes, remove_listed=True):
    """(counts, present): spikes per cluster and session, and at least 10 spikes with the code's removals."""
    n = np.array([np.bincount(np.searchsorted(EDGES_RAT2[1:], t / SAMPLE_RATE), minlength=25)[:25] for t in spikes["times"]])
    present = n >= MIN_SPIKES
    if remove_listed:
        present[TO_DELETE_RAT2[:, 0], TO_DELETE_RAT2[:, 1]] = False
    return n, present


def isi_violations(spikes):
    """Percentage of interspike intervals under 2 ms, per cluster."""
    return np.array([100 * np.mean(np.diff(t) < 0.002 * SAMPLE_RATE) for t in spikes["times"]])


def tracking_days(present, days):
    """Last day minus first day plus 1 (return_unit_lifetimes)."""
    return np.array([days[np.flatnonzero(r)[-1]] - days[np.flatnonzero(r)[0]] + 1 if r.any() else 0 for r in present])


# ---------------------------------------------------------------- ensembles

def otsu_members(weights):
    """MATLAB's graythresh on the absolute weights (256 levels), as the code applies it; members are at or above it."""
    x = np.abs(weights)
    h = np.bincount(np.floor(np.clip(x, 0, 1) * 255 + .5).astype(int), minlength=256) / len(x)
    w, mu = np.cumsum(h), np.cumsum(h * np.arange(1, 257))
    with np.errstate(all="ignore"):
        between = (mu[-1] * w - mu) ** 2 / (w * (1 - w))
    between[~np.isfinite(between)] = -1
    return x >= np.flatnonzero(between == between.max()).mean() / 255


def activation(z, w):
    """Methods, equation 3: z' P z with the diagonal of the weights' outer product set to 0."""
    return (w @ z) ** 2 - (w ** 2) @ (z ** 2)


def lowess_matrix(x, span=4):
    """MATLAB's smooth(x, y, 4) for unequally spaced x, as a matrix: a line fitted to the 4 nearest points with
    tricube weights. The code calls smooth this way; with equal spacing it is a 3-point moving average."""
    out = np.zeros((len(x), len(x)))
    for i in range(len(x)):
        d = np.abs(x - x[i])
        j = np.sort(np.argsort(d, kind="stable")[:span])
        w = np.sqrt((1 - (d[j] / d[j].max()) ** 3) ** 3)
        out[i, j] = (np.linalg.pinv(np.c_[np.ones(span), x[j] - x[i]] * w[:, None]) * w)[0]
    return out


def straddling_bins(bin_starts, edges):
    """Indices of the 60 s bins that begin in one session and end in the next."""
    inner = edges[1:-1]
    return np.array([i for i, (a, b) in enumerate(zip(bin_starts[:-1], bin_starts[1:])) if ((inner > a) & (inner < b)).any()])


def active_sessions(smoothed, bin_starts, edges, n_sessions, by="start", skip=()):
    """Ensembles by sessions: any 60 s bin above 2 s.d. of the smoothed trace (Figure5DF.py). As there, a bin belongs
    to the session it starts in, so one that straddles a boundary counts for the earlier session. Variants that the
    code does not have: by="middle" uses the bin's middle, and the bins in `skip` are not counted."""
    n = smoothed.shape[1]
    point = bin_starts[:n] if by == "start" else (bin_starts[:n] + bin_starts[1:n + 1]) / 2
    session = np.searchsorted(edges[1:], point)
    above = smoothed > 2 * smoothed.std(1, keepdims=True)
    above[:, np.asarray(skip, int)] = False
    return np.array([[row[session == k].any() for k in range(n_sessions)] for row in above])


def span_days(flags, days):
    """Last minus first day of the flagged sessions, 0 for fewer than two (Figure5DF.py)."""
    i = np.flatnonzero(flags)
    return int(days[i[-1]] - days[i[0]]) if len(i) > 1 else 0


def silent_gaps(active, detectable, days):
    """Per ensemble, for gaps between successive active sessions with at least one session inside: the largest
    number of silent sessions and of days, over gaps whose silent sessions are all detectable."""
    out = []
    for a, d in zip(active, detectable):
        i = np.flatnonzero(a)
        gaps = [(q - p - 1, days[q] - days[p]) for p, q in zip(i[:-1], i[1:]) if q - p > 1 and d[p + 1:q].all()]
        out.append((max([g[0] for g in gaps], default=0), max([g[1] for g in gaps], default=0)))
    return np.array(out)


def distinct_events(centre, within):
    """Indices of the events left when each run of events, successive centres less than `within` s apart, is reduced to
    its first. The paper and its code do not do this; it is a variant."""
    order = np.argsort(centre, kind="stable")
    return np.sort(order[np.r_[True, np.diff(centre[order]) >= within]])


PSTH_EDGES = np.arange(67) * 0.015 - 0.5
_g = np.arange(-2.5, 2.6) * 0.001
KERNEL_CODE = stats.norm.pdf(_g, 0, 0.005) * 0.001                     # 6 points, 1 ms apart, applied to 15 ms bins
KERNEL_TRUE = stats.norm.pdf(np.array([-0.015, 0, 0.015]), 0, 0.005)   # a 5 ms Gaussian sampled at the 15 ms bins


def event_response(t, events, kernel):
    """z-scored rate around events for one neuron: smoothed counts, mean over events less the mean of bins 4 to 16,
    over the s.d. across events (Concataneted_Analysis_NatCom.m)."""
    lo, hi = np.searchsorted(t, events - .5), np.searchsorted(t, events + .5, "right")
    n = hi - lo
    e = np.repeat(np.arange(len(events)), n)
    j = np.repeat(lo - np.r_[0, np.cumsum(n)[:-1]], n) + np.arange(n.sum())
    counts = np.zeros((len(events), len(PSTH_EDGES)), np.float32)
    np.add.at(counts, (e, np.searchsorted(PSTH_EDGES, t[j] - events[e], "right") - 1), 1)
    full = np.zeros((len(events), counts.shape[1] + len(kernel) - 1), np.float32)
    for i, k in enumerate(kernel):
        full[:, i:i + counts.shape[1]] += k * counts
    c, mid = int(np.ceil(counts.shape[1] / 2)), int(np.ceil(full.shape[1] / 2))
    s = full[:, mid - c:mid + c - 1]
    with np.errstate(all="ignore"):
        mean = s.mean(0, dtype=float)
        return (mean - mean[3:16].mean()) / s.std(0, ddof=1, dtype=float)


# ---------------------------------------------------------------- histology

def read_image(key, files):
    with tifffile.TiffFile(io.BytesIO(read_bytes(key, files, parts=4))) as tif:
        return tif.asarray()


def read_npy(key, files):
    return np.load(io.BytesIO(read_bytes(key, files)))


def rings(shape):
    """Pixels (row, column) of each 25 um ring, built as in Figure4G.py: points on perpendiculars to the tract line,
    then pixels with more than 2 of their 4 neighbours in the ring."""
    x = np.arange(shape[1])
    lx, ly = np.linspace(*LINE_X, 1000, dtype=np.single), np.linspace(*LINE_Y, 1000, dtype=np.single)
    a, b = np.polyfit(lx, ly, 1)
    radii = np.arange(0, RADIUS_UM + RING_UM, RING_UM)
    masks = np.zeros((len(radii) - 1, *shape), bool)
    for xi, yi in zip(lx, ly):
        y = np.around(a * xi + b + (xi - x) / a)
        d = np.hypot(x - xi, y - yi) * UM_PER_PIXEL
        for r in np.flatnonzero(radii[:-1] < d.max()):
            c = (d > radii[r]) & (d < radii[r + 1])
            masks[r, y[c].astype(int), x[c]] = True
    out = []
    for m in masks:
        q = m.astype(np.int8)
        near = np.zeros_like(q)
        near[1:] += q[:-1]; near[:-1] += q[1:]; near[:, 1:] += q[:, :-1]; near[:, :-1] += q[:, 1:]
        out.append(np.nonzero(m | (near > 2)))
    return out


def ring_values(image, ring_pixels, swapped=False):
    """Non-zero pixel values per ring. `swapped` reads image[column, row], as Figure4G.py does."""
    values = [image[c, r] if swapped else image[r, c] for r, c in ring_pixels]
    return [v[v > 0].astype(float) for v in values]
