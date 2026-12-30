"""Streaming and preprocessing of the MEG recordings, source localization on the scaled fsaverage brain, and labels.

The steps are those of Gaston et al. (2023), Methods, Data Preprocessing, quoted at each function. Files are read from
OpenNeuro snapshots at their versioned addresses, into memory.
"""
import io
import json
import struct
import threading
import warnings
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from functools import lru_cache
from pathlib import Path

import mne
import numpy as np
import pandas as pd
import requests
from scipy.signal import find_peaks, resample_poly
from scipy.stats import kurtosis

mne.set_log_level("ERROR")
warnings.filterwarnings("ignore", category=RuntimeWarning)

WORDS = ("ds004276", "1.1.0")   # Auditory single word recognition in MEG, doi:10.18112/openneuro.ds004276.v1.1.0
AUDIOBOOK = ("ds007870", "1.3.4")  # Appleseed Audiobook MEG, doi:10.18112/openneuro.ds007870.v1.3.4
API = "https://openneuro.org/crn/graphql"
SFREQ = 100          # Methods: "down-sampled it to 100 Hz"
N_ICA = 40           # principal components given to ICA (assumption, the paper gives no number)


@lru_cache(None)
def files(dataset=WORDS):
    """{path: (address pinned to the snapshot, size, checksum id)}"""
    q = '{snapshot(datasetId: "%s", tag: "%s") {files(recursive: true) {filename size annexed id urls}}}' % dataset
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: (f["urls"][0], f["size"], f["id"]) for f in r.json()["data"]["snapshot"]["files"]}


def get(url, **kw):
    for attempt in range(5):
        try:
            r = requests.get(url, timeout=120, **kw)
            r.raise_for_status()
            return r
        except requests.RequestException:
            if attempt == 4:
                raise


def read_text(path, dataset=WORDS):
    return get(files(dataset)[path][0]).content.decode("utf-8-sig")


def read_tsv(path, dataset=WORDS):
    # "null" is one of the words, so only empty fields and "n/a" count as missing
    return pd.read_csv(io.StringIO(read_text(path, dataset)), sep="\t", keep_default_na=False, na_values=["", "n/a"])


def read_fif(path, dataset=WORDS, chunk=2 ** 25, n_threads=6, extra=(), down=4):
    """MEG channels of a raw FIF file, as an mne Raw at 1000 / down Hz.

    The file is read in ranges and its data buffers are taken from it as they arrive and decimated, so that neither the
    file nor the misc channels are held in memory. 250 Hz is enough for signals that are then filtered at 40 Hz.
    `extra` names other channels to return, at the original rate."""
    url, size, _ = files(dataset)[path]

    def ranges():
        starts = list(range(0, size, chunk))
        with ThreadPoolExecutor(n_threads) as ex:
            waiting = []
            for a in starts:
                waiting.append(ex.submit(lambda a=a: get(
                    url, headers={"Range": f"bytes={a}-{min(a + chunk, size) - 1}"}).content))
                if len(waiting) > n_threads:
                    yield waiting.pop(0).result()
            for w in waiting:
                yield w.result()

    head, buf, info = io.BytesIO(), b"", None
    margin, block = 100 * down, 25000 * down      # samples; the margin is longer than the decimation filter
    pending, out, extras = [], [], []
    state = {"left": 0}

    def flush(last=False):
        x = np.concatenate(pending)
        while len(x) - state["left"] >= block + margin or (last and len(x) > state["left"]):
            stop = state["left"] + block
            part = x[:stop + margin] if not (last and len(x) < stop + margin) else x
            y = resample_poly(part.T.astype(np.float64), 1, down, axis=1)
            y = y[:, state["left"] // down:]
            end = len(part) == len(x) and last
            out.append((y if end else y[:, :block // down]).astype(np.float32))
            if end:
                x = x[:0]
                state["left"] = 0
                break
            x = x[stop - margin:]
            state["left"] = margin
        pending[:] = [x]

    for part in ranges():
        buf = buf + part if buf else part
        pos = 0
        while len(buf) - pos >= 16:
            kind, typ, n, nxt = struct.unpack(">iIii", buf[pos:pos + 16])
            if len(buf) - pos < 16 + n:
                break
            tag = buf[pos:pos + 16 + n]
            if kind == 300:
                if info is None:
                    # the tags before the data, and one buffer, make a small file from which mne reads the header
                    small = io.BytesIO(head.getvalue() + tag + struct.pack(">iIii", 108, 0, 0, -1))
                    info = mne.io.read_raw_fif(small, preload=True).info
                    picks = mne.pick_types(info, meg=True, ref_meg=False)
                    extra_picks = [info["ch_names"].index(e) for e in extra]
                    cal = np.array([c["cal"] * c["range"] for c in info["chs"]], np.float32)
                if typ & 0xFFFF != 4:
                    raise ValueError("data are expected as 4-byte floats")
                d = np.frombuffer(tag, ">f4", offset=16).reshape(-1, len(cal))
                pending.append((d[:, picks] * cal[picks]).astype(np.float32))
                extras.append(d[:, extra_picks].astype(np.float32))
                if sum(map(len, pending)) >= block + 2 * margin:
                    flush()
            elif info is None:
                if kind == 101:   # directory pointer: none, so that the tags are read in order
                    tag = tag[:16] + struct.pack(">i", -1)
                head.write(tag[:12] + struct.pack(">i", 0) + tag[16:])
            pos += 16 + n
            if nxt == -1:
                break
        buf = buf[pos:]
    flush(last=True)
    info = mne.pick_info(info, picks)
    with info._unlock():
        info["sfreq"] = info["sfreq"] / down
    raw = mne.io.RawArray(np.concatenate(out, 1).astype(np.float64), info)
    return (raw, np.concatenate(extras).T) if extra else raw


def clean(raw):
    """"Flat channels were automatically removed, and we used temporal signal space separation ..., with a buffer
    duration of 10 s. We then band-pass filtered the recordings between 1 and 40 Hz (mne-python default settings)".
    The correlation limit 0.9 and temporal projection alone (st_only) are those of Eelbrain's documentation for this
    step (doc/experiment.rst, version 0.34); the paper gives neither."""
    sd = raw.get_data(start=int(2 * raw.info["sfreq"]), stop=int(62 * raw.info["sfreq"])).std(1)
    flat = [raw.ch_names[i] for i in np.flatnonzero(sd < 1e-2 * np.median(sd))]
    raw = raw.drop_channels(flat)
    raw = mne.preprocessing.maxwell_filter(raw, st_duration=10.0, st_correlation=0.9, st_only=True, ignore_ref=True)
    raw.filter(1, 40)
    return raw, flat


def at_100hz(raw, low_pass=None):
    raw = raw.copy()
    if low_pass:
        raw.filter(None, low_pass)      # "we further low-pass filtered the data at 20 Hz"
    ratio = Fraction(SFREQ / raw.info["sfreq"]).limit_denominator(100)
    x = resample_poly(raw.get_data(), ratio.numerator, ratio.denominator, axis=1)
    if abs(x.shape[1] - raw.n_times / raw.info["sfreq"] * SFREQ) > 1:
        raise RuntimeError("resampling changed the duration")
    info = raw.info.copy()
    with info._unlock():
        info["sfreq"] = float(SFREQ)
    return mne.io.RawArray(x, info)


def fit_ica(raw100, seed):
    """"independent components analysis (ICA), with the extended infomax method". Picard with these options maximises the
    same likelihood as extended infomax and converges faster."""
    ica = mne.preprocessing.ICA(N_ICA, method="picard", fit_params=dict(ortho=False, extended=True, tol=1e-5),
                                random_state=seed, max_iter=200)
    return ica.fit(raw100)


def ica_features(ica, raw100):
    """For each component: how much of its map lies over the front of the head, its kurtosis, and how regular its peaks
    are (as heart beats)."""
    S = ica.get_sources(raw100).get_data()
    S = S / S.std(1, keepdims=True)
    A = np.abs(ica.get_components())
    pos = np.array([c["loc"][:3] for c in ica.info["chs"]])
    pos = mne.transforms.apply_trans(ica.info["dev_head_t"], pos)
    front = pos[:, 1] > np.quantile(pos[:, 1], 0.8)
    out = []
    for s, a in zip(S, A.T):
        s = s * np.sign((s ** 3).mean())
        pk, _ = find_peaks(s, height=2.5, distance=40)
        iv = np.diff(pk) / SFREQ
        med = np.median(iv) if len(iv) > 50 else np.nan
        reg = np.mean(np.abs(iv - med) < 0.2 * med) if len(iv) > 50 else 0
        out.append(dict(front=(a[front] ** 2).sum() / (a ** 2).sum(), kurt=kurtosis(s), n_peaks=len(pk),
                        rate=60 / med if med else np.nan, regular=reg))
    return pd.DataFrame(out)


def artifact_components(f):
    """The rule that stands in for the authors' choice by eye (claims file, D1; an assumption): cardiac when more than
    60% of the intervals between peaks are within 20% of their median at 45 to 110 per minute, ocular when more than
    30% of the squared map lies over the frontal fifth of the sensors and the kurtosis is above 4."""
    cardiac = f.index[(f.regular > 0.6) & f.rate.between(45, 110)]
    ocular = f.index[(f["front"] > 0.3) & (f["kurt"] > 4)]
    return sorted(set(cardiac) | set(ocular))


# --- the template brain ----------------------------------------------------------------------------------------

# aparc regions left out: occipital lobe, insula and midline structures, as Brodbeck et al. (2022b) name them for the
# same lab's analysis (claims file, PREP). The list of midline regions is an assumption.
EXCLUDED = ("lateraloccipital", "cuneus", "pericalcarine", "lingual", "insula", "unknown", "corpuscallosum",
            "caudalanteriorcingulate", "rostralanteriorcingulate", "posteriorcingulate", "isthmuscingulate", "precuneus",
            "paracentral", "parahippocampal", "entorhinal", "medialorbitofrontal")
TEMPORAL = ("superiortemporal", "middletemporal", "inferiortemporal", "transversetemporal", "bankssts")


class Template:
    """fsaverage, as mne distributes it, with an ico-4 source space on the white surface (2,562 per hemisphere)."""

    def __init__(self, directory):
        directory = str(directory)
        self.dir = directory
        mne.datasets.fetch_fsaverage(subjects_dir=directory, verbose=False)
        self.src = mne.setup_source_space("fsaverage", "ico4", surface="white", subjects_dir=directory, add_dist=False)
        self.src = mne.add_source_space_distances(self.src, dist_limit=0.03, n_jobs=1)
        bem = f"{directory}/fsaverage/bem/fsaverage-5120-5120-5120-bem.fif"
        self.inner = [s for s in mne.read_bem_surfaces(bem) if s["id"] == mne.io.constants.FIFF.FIFFV_BEM_SURF_ID_BRAIN]
        self.verts = [s["vertno"] for s in self.src]
        self.n_lh = len(self.verts[0])
        names = np.full(sum(map(len, self.verts)), "unknown", object)
        for lab in mne.read_labels_from_annot("fsaverage", "aparc", subjects_dir=directory):
            h = 0 if lab.hemi == "lh" else 1
            hit = np.isin(self.verts[h], lab.vertices)
            names[(0 if h == 0 else self.n_lh) + np.flatnonzero(hit)] = lab.name[:-3]
        self.hemi_all = np.repeat([0, 1], [len(v) for v in self.verts])
        self.used = np.flatnonzero(~np.isin(names.astype(str), EXCLUDED))
        self.region = names[self.used].astype(str)
        self.hemi = self.hemi_all[self.used]
        self.temporal = np.isin(self.region, TEMPORAL)
        # the sources that also belong to the next coarser grid (ico-3, the first 642 vertices of each hemisphere),
        # about a quarter of them, evenly spread
        self.coarse = np.concatenate(self.verts)[self.used] < 642
        self.auditory = np.isin(self.region, ("superiortemporal", "transversetemporal"))
        self.rois = {"stg": self._posterior(("superiortemporal",)),
                     "stg+hg": self._posterior(("superiortemporal", "transversetemporal"))}
        D = np.full((len(names), len(names)), np.inf, np.float32)
        for h, s in enumerate(self.src):
            o = 0 if h == 0 else self.n_lh
            d = s["dist"][s["vertno"]][:, s["vertno"]].toarray()
            d[d == 0] = np.inf
            np.fill_diagonal(d, 0)
            D[o:o + len(d), o:o + len(d)] = d
        D = D[np.ix_(self.used, self.used)]
        # "smoothed (Gaussian kernel, SD = 5 mm)", over the surface, within the analysed area
        W = np.where(np.isfinite(D), np.exp(-0.5 * (np.where(np.isfinite(D), D, 0) / 0.005) ** 2), 0)
        self.smoother = (W / W.sum(1, keepdims=True)).astype(np.float32)
        adj = mne.spatial_src_adjacency(self.src).tocsr()[self.used][:, self.used]
        self.adjacency = adj
        self.xyz = np.concatenate([s["rr"][s["vertno"]] for s in self.src])[self.used]
        self.nn = np.concatenate([s["nn"][s["vertno"]] for s in self.src])[self.used]

    def _posterior(self, regions):
        """The posterior two thirds of the label, cut along its long axis (mne.split_label, which orders the parts from
        posterior to anterior; claims file, D7)."""
        out = np.zeros(len(self.used), bool)
        labs = mne.read_labels_from_annot("fsaverage", "aparc", subjects_dir=self.dir)
        for h, hemi in enumerate(("lh", "rh")):
            lab = sum((x for x in labs if x.hemi == hemi and x.name[:-3] in regions[1:]),
                      [x for x in labs if x.name == f"{regions[0]}-{hemi}"][0])
            parts = mne.split_label(lab, 3, "fsaverage", self.dir)
            pos = [self.src[h]["rr"][p.vertices][:, 1].mean() for p in parts]
            keep = np.concatenate([parts[i].vertices for i in np.argsort(pos)[:2]])
            v = np.concatenate(self.verts)[self.used]
            out |= (self.hemi == h) & np.isin(v, keep)
        return out

    def forward(self, info, scale, trans):
        """Lead field for the sources of the scaled template. The conductor is the scaled inner skull, one layer."""
        scale = np.asarray(scale, float) * np.ones(3)
        inner = dict(self.inner[0])
        inner["rr"] = inner["rr"] * scale
        inner["nn"] = _unit(inner["nn"] / scale)
        inner["sigma"] = 0.3
        inner["coord_frame"] = mne.io.constants.FIFF.FIFFV_COORD_MRI
        inner = mne.surface.complete_surface_info(inner, copy=False, do_neighbor_tri=False)
        src = self.src.copy()
        for s in src:
            s["rr"] = s["rr"] * scale
            s["nn"] = _unit(s["nn"] / scale)
        fwd = mne.make_forward_solution(info, trans, src, mne.make_bem_solution([inner]), meg=True, eeg=False,
                                        mindist=0.0, n_jobs=1)
        if fwd["nsource"] != len(self.hemi_all):
            raise RuntimeError(f"{len(self.hemi_all) - fwd['nsource']} sources lie outside the inner skull")
        return fwd

    def operator(self, info, fwd, noise):
        """Minimum norm operator (used sources x channels): "Orientation of the source dipoles was fixed perpendicular
        to the white matter surface ... regularized minimum norm estimator (lambda = 1/6)", signed currents. `noise` is
        the empty-room recording, filtered and cleaned of the artifact components like the data, but without temporal
        signal space separation (`analysis._sensor` compares the two). Depth weighting 0.8 is the default of
        MNE-Python and Eelbrain; the paper does not give it (an assumption)."""
        cov = mne.compute_raw_covariance(noise, method="empirical")
        inv = mne.minimum_norm.make_inverse_operator(info, fwd, cov, loose=0.0, fixed=True, depth=0.8, use_cps=False,
                                                     rank=mne.compute_rank(cov, info=info))
        one = mne.io.RawArray(np.eye(len(info["ch_names"])), info)
        return mne.minimum_norm.apply_inverse_raw(one, inv, 1 / 36, "MNE").data[self.used].astype(np.float32)


def _unit(v):
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def scaling(path, dataset=WORDS):
    for line in read_text(path, dataset).splitlines():
        if line.startswith("scale"):
            return [float(v) for v in line.split("=")[1].split()]


def temporary(path, dataset, directory, name):
    """Small mne files (head positions, ICA) are read by name, so they pass through the notebook's temporary folder."""
    p = Path(directory) / name
    p.write_bytes(get(files(dataset)[path][0]).content)
    return str(p)
