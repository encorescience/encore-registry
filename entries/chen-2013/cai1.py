"""Loading and single-spike measures for CRCNS cai-1 (Chen et al. 2013, Nature 499:295, Figure 3).

The data set (doi:10.6080/K02R3PMN, version `unversioned`, as CRCNS data sets are not versioned) holds
one `processed_data.tar.gz` per sensor in the public bucket crcnsarchive. Each archive is streamed and
decompressed as it is read (a gzip tar file has no index, so it cannot be opened in place like a zip),
and each .mat member is loaded in memory and reduced at once to what the analysis needs: frame times,
ROI and neuropil fluorescence, and spike times. Nothing is written to disk.

Where each parameter comes from:
- r = 0.7 and F = F_roi - r F_neuropil: Methods, Image analysis, paragraph 1 (also the data set's own
  example script plot_spike_ca_traces.m).
- Event vectors of 10 frames before and 60 frames after a spike, the template (mean of the 1 AP
  vectors, mean-subtracted, unit length), the projection, the 99th percentile threshold and the
  detection efficiency: Methods, Image analysis, paragraph 3, as the claims file's opening comment
  gives them. With per-cell thresholds the notebook uses one template per sensor, the average of all its 1 AP
  vectors ("The average of all 1 AP traces was used as a template vector", same paragraph).
- Single APs "with nearby APs at least 1 s away": same paragraph. The two isolation readings
  (1 s either side, or no AP in the 70-frame window) are the claims file's.
- F0 for dF/F0: the claims file's reading (a), the mean of the 10 pre-spike frames. Reading (b), the
  2 s before grating onset, cannot be computed: the files hold no stimulus times.
- The frame index of a spike is the first frame whose time is at or after the spike: a standard
  choice that cannot change a result by more than one frame (16.6 ms); the frame times in the files
  share the ephys clock (they come from the ScanImage frame triggers, Methods, Electrophysiology).
"""

from __future__ import annotations

import io
import re
import tarfile

import fsspec
import numpy as np
import scipy.io as sio

DATASET = "cai-1"
VERSION = "unversioned"
DOI = "10.6080/K02R3PMN"
BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/cai-1/"
FOLDERS = {
    "GCaMP6s": "GCaMP6s_9cells_Chen2013",
    "GCaMP6f": "GCaMP6f_11cells_Chen2013",
    "GCaMP5K": "GCaMP5k_9cells_Akerboom2012",
}
# MD5 sums from the data set's checksums.md5, checked against the listing in the notebook header.
MD5 = {
    "GCaMP6s": "74f71dcd8e1bc7e736db7b4d1b19a2d0",
    "GCaMP6f": "16c8ee933f039b1f531b03f1d8c6aaef",
    "GCaMP5K": "e43836e90570e188284a65c5b14f4ed4",
}
R_NEUROPIL = 0.7          # Methods, Image analysis, paragraph 1
PRE, POST = 10, 60        # frames before and after the spike, Methods, Image analysis, paragraph 3
ISOLATION_S = 1.0         # "nearby APs at least 1 s away", same paragraph


def cell_name(member: str) -> tuple[str, str]:
    """(cell, recording) from a member name such as data_20120417_cell3_002.mat or data_090111_cell1002.mat."""
    m = re.match(r".*data_(\d+)_cell(\d+?)_?(\d{3})\.mat$", member)
    return f"{m.group(1)}_cell{m.group(2)}", m.group(3)


def _reduce(obj) -> dict:
    hash_ = obj.timeSeriesArrayHash[0, 0]
    keys = [str(k[0]) for k in hash_.keyNames.ravel()]
    vals = [v[0, 0] for v in hash_.value.ravel()]
    ts = dict(zip(keys, vals))
    t_frame = ts["fmean_roi"].time.ravel().astype(float)
    roi = ts["fmean_roi"].valueMatrix.ravel().astype(float)
    neu = ts["fmean_neuropil"].valueMatrix.ravel().astype(float)
    t_np = ts["fmean_neuropil"].time.ravel().astype(float)
    t_ephys = ts["detected_spikes"].time.ravel()
    det = ts["detected_spikes"].valueMatrix.ravel().astype(bool)
    filt = ts["filtered ephys"].valueMatrix.ravel()
    spikes = t_ephys[det]
    return dict(
        keys=keys,
        t=t_frame, roi=roi, neuropil=neu, neuropil_same_clock=bool(np.array_equal(t_np, t_frame)),
        spikes=spikes,
        ephys_dt=float(np.median(np.diff(t_ephys[:1000]))), ephys_t0=float(t_ephys[0]), ephys_t1=float(t_ephys[-1]),
        n_ephys=int(t_ephys.size),
        spike_amp=filt[det].astype(float),
        filt_sd=float(np.std(filt)),
        trial_start_times=np.asarray(obj.trialStartTimes).size,
        trial_props=np.asarray(obj.trialPropertiesHash).size,
        time_units=[str(u[0]) for u in obj.timeUnitNames.ravel()],
    )


def load_sensor(sensor: str) -> list[dict]:
    """Stream one sensor's processed_data.tar.gz and return one reduced record per .mat recording."""
    out = []
    with fsspec.open(BASE + FOLDERS[sensor] + "/processed_data.tar.gz", block_size=2**22) as f:
        with tarfile.open(fileobj=f, mode="r|gz") as tf:
            for m in tf:
                if not (m.isfile() and m.name.endswith(".mat")):
                    continue
                raw = tf.extractfile(m).read()
                obj = sio.loadmat(io.BytesIO(raw), squeeze_me=False, struct_as_record=False)["obj"][0, 0]
                del raw
                rec = _reduce(obj)
                cell, run = cell_name(m.name)
                rec.update(sensor=sensor, file=m.name.split("/")[-1], cell=cell, recording=run)
                out.append(rec)
    return out


def corrected(rec: dict, r: float = R_NEUROPIL) -> np.ndarray:
    """Neuropil-corrected fluorescence, F_roi - r F_neuropil (Methods, Image analysis, paragraph 1)."""
    return rec["roi"] - r * rec["neuropil"]


def spike_frames(rec: dict, spikes=None) -> np.ndarray:
    """Index of the first frame at or after each spike."""
    s = rec["spikes"] if spikes is None else spikes
    return np.searchsorted(rec["t"], s, side="left")


def covered(rec: dict) -> int:
    """Number of leading frames that lie inside the electrophysiology recording. In some files the
    ephys stops before the imaging; frames after it have no spike information and are not used."""
    return int(np.searchsorted(rec["t"], rec["ephys_t1"], side="right"))


def isolated_spikes(rec: dict, reading: str = "a", pre: int = PRE, post: int = POST) -> np.ndarray:
    """Indices into rec['spikes'] of isolated single APs.

    reading 'a': no other AP within 1 s before or after (the Methods' "nearby APs at least 1 s away").
    reading 'b': no other AP inside the window of `pre` frames before to `post` frames after.
    Both readings require the window, and for 'a' the 1 s either side, to lie inside the recording and
    inside the ephys (a standard choice: isolation cannot be confirmed outside it).
    """
    s = rec["spikes"]
    t = rec["t"]
    n = covered(rec)
    fr = spike_frames(rec)
    keep = []
    for i, ts in enumerate(s):
        k = fr[i]
        if k - pre < 0 or k + post > n:
            continue
        others = np.delete(s, i)
        if reading == "a":
            if ts - ISOLATION_S < rec["ephys_t0"] or ts + ISOLATION_S > rec["ephys_t1"]:
                continue
            ok = not np.any(np.abs(others - ts) < ISOLATION_S)
        else:
            ok = not np.any((others >= t[k - pre]) & (others <= t[k + post - 1]))
        if ok:
            keep.append(i)
    return np.array(keep, dtype=int)


def event_vectors(F: np.ndarray, frames: np.ndarray, pre: int = PRE, post: int = POST) -> np.ndarray:
    """dF/F0 vectors of pre+post frames around each frame index, F0 the mean of the `pre` frames before
    (the claims file's F0 reading (a))."""
    if len(frames) == 0:
        return np.zeros((0, pre + post))
    idx = np.asarray(frames)[:, None] + np.arange(-pre, post)[None, :]
    seg = F[idx]
    f0 = seg[:, :pre].mean(axis=1, keepdims=True)
    return (seg - f0) / f0


def noise_starts(rec: dict, mode: str = "a", pre: int = PRE, post: int = POST) -> np.ndarray:
    """Start frames (frame index of the 'spike' position, i.e. pre frames into the segment) of
    pre+post frame segments with no AP in them and none within 1 s before (claims file, opening comment).

    mode 'a': non-overlapping segments; mode 'b': every frame offset.
    """
    t = rec["t"]
    s = np.sort(rec["spikes"])
    n = covered(rec)
    # a frame j is 'clean' as a segment start when no spike in [t[j] - 1 s, t[j + pre + post - 1]]
    starts = np.arange(0, n - (pre + post) + 1)
    starts = starts[t[starts] - ISOLATION_S >= rec["ephys_t0"]]
    lo = t[starts] - ISOLATION_S
    hi = t[starts + pre + post - 1] + 1e-9
    c_lo = np.searchsorted(s, lo, side="left")
    c_hi = np.searchsorted(s, hi, side="right")
    clean = starts[(c_hi - c_lo) == 0]
    if mode == "b":
        return clean + pre
    chosen = []
    nxt = -1
    for j in clean:
        if j >= nxt:
            chosen.append(j)
            nxt = j + pre + post
    return np.array(chosen, dtype=int) + pre


def template_unit(vectors: np.ndarray) -> np.ndarray:
    """Mean of the 1 AP vectors, mean-subtracted, normalised to unit length (Methods, paragraph 3)."""
    m = vectors.mean(axis=0)
    m = m - m.mean()
    return m / np.linalg.norm(m)


def detection(events: np.ndarray, noise: np.ndarray, template: np.ndarray) -> tuple[float, float]:
    """Detection efficiency (percent of event projections above the 99th percentile of the noise
    projections) and the threshold (Methods, Image analysis, paragraph 3)."""
    pe = events @ template
    pn = noise @ template
    thr = np.percentile(pn, 99)
    return 100.0 * float(np.mean(pe > thr)), float(thr)


def kinetics(avg: np.ndarray, dt: float, offset: float, pre: int = PRE) -> dict:
    """Peak, rise time and half decay times of an average 1 AP trace.

    The trace sample j is at time (j - pre) * dt + offset after the spike, offset being the mean delay of
    the spike's first frame after the spike. Rise is spike to peak; half decay is the first sample after
    the peak at or below half the peak, (a) from the peak, (b) from the spike (claims file readings).
    Peak within the 1 s after the spike.
    """
    post = avg[pre:]
    k = int(np.argmax(post))
    peak = float(post[k])
    t_peak = k * dt + offset
    after = np.nonzero(post[k:] <= peak / 2)[0]
    if after.size == 0:
        half_from_spike = np.nan
    else:
        j = k + after[0]
        # linear interpolation between j-1 and j
        y0, y1 = post[j - 1], post[j]
        frac = (y0 - peak / 2) / (y0 - y1) if y0 != y1 else 0.0
        half_from_spike = (j - 1 + frac) * dt + offset
    return dict(peak=peak, rise=t_peak, decay_from_peak=half_from_spike - t_peak, decay_from_spike=half_from_spike)
