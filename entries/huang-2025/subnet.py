"""Loading and measures for Huang et al. (2025) on DANDI:001349.

Paper: Huang, Hess, Bajpai, Li, Hobson, Xu, Barton & Lu (2025), "From initial formation to
developmental refinement: GABAergic inputs shape neuronal subnetworks in the primary
somatosensory cortex", iScience 28, 112104, doi:10.1016/j.isci.2025.112104.

Where each parameter comes from:

- The claims file (claims/huang-2025.yaml) fixes the measures and the readings O1 to O6 in its
  header; those are cited by their label.
- The paper's code is github.com/EdnaHuang/SubnetworkAssembley2024 at commit
  28e1b6d79c830b77831ceb97738ab423f9fc333f (REPO below). Its summary tables give the
  quiescent window of each dataset (O1 reading a): the dataset has no behavioural video, so
  reading b cannot be run.
- Events are the dataset's own `ca_events_chn0` series (non-zero frames), which the notebook
  shows to match the detection of Step2_Event_Detection_binaryRaster.mlx run on the dataset's
  `z_score_chn0`.
- The window is cut as in Step4 and Modol_script.m:
  frames floor(start/0.0656) to floor(end/0.0656) - 1, 1-based and inclusive.
- Shuffle thresholds whose distribution is known in closed form (the participation tests of
  Modol_script.m, which draw random frames or random cells without replacement) use the exact
  hypergeometric quantile in place of 5,000 random draws; this is a standard choice that
  only removes Monte Carlo noise. The code's quantile is that of its sorted 5,000 draws,
  floor(5000 (1 - 0.05/NCl)) / 5000.
- The clustering is in clusters.py and the tests T1 and T2 in lmm.py.
- Random seeds are fixed (a standard choice); each dataset's generator is seeded from its
  asset path.
"""

import hashlib
import json
import os

import h5py
import numba as nb
import numpy as np
import pandas as pd
import remfile
import requests
from scipy.signal import find_peaks
from scipy.stats import hypergeom

import clusters

DANDISET_ID = "001349"
DANDISET_VERSION = "0.250604.1510"
API = "https://api.dandiarchive.org/api"
REPO = "EdnaHuang/SubnetworkAssembley2024"
REPO_COMMIT = "28e1b6d79c830b77831ceb97738ab423f9fc333f"
RAW = f"https://raw.githubusercontent.com/{REPO}/{REPO_COMMIT}/Statistical_Script_Data"
DEV_TABLE = f"{RAW}/Analysis_Develop_WT/data/Kmean_CovM_SummaryDevAll_CorrDistanceArea.xlsx"
DREADD_TABLE = f"{RAW}/Analysis_WT_Dlx_GsDREADD/data/Kmean_CovM_SummaryDlxGsDREADD_CorrDistanceArea.xlsx"
MI_DEV_TABLE = f"{RAW}/Analysis_Develop_WT/data/Kmean_CovM_MI_Corr.xlsx"
MI_DREADD_TABLE = f"{RAW}/Analysis_WT_Dlx_GsDREADD/data/Kmean_CovM_SummaryDlxGsDREADD_MICorr.xlsx"
METHOD_TABLES = {k: f"{RAW}/Analysis_Develop_WT/data/{v}_SummaryDevAll_CorrDistanceArea.xlsx" for k, v in {
    "kmeans_cov": "Kmean_CovM", "kmeans_cosine": "Kmean_Cosine", "kmeans_jaccard": "Kmean_Jaccard",
    "louvain_uniform": "CommDetectUni_CovM", "louvain_asymmetric": "CommDetectAsy_CovM", "dbscan": "DBSCAN_CovM"}.items()}
HISTO_TABLE = f"{RAW}/Analysis_VGAT-Syt2/data/P15_VGAT_SYT2_20230318.xlsx"
FRAME_S = 0.0656  # Step4 and Modol_script.m, 65.6 ms per frame (Methods)
CNO_LABELS = {"CNOInjection: Neg; P15CNO: Neg": "none",
              "CNOInjection: +; P15CNO: Neg": "before",
              "CNOInjection: +; P15CNO: CNO": "after"}


# ---------------------------------------------------------------- archive

def list_assets():
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000"
    out = []
    while url:
        page = requests.get(url, timeout=60).json()
        out += page["results"]
        url = page.get("next")
    return out


def s3_url(asset_id):
    return requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60).url


def _scalar(f, key):
    try:
        v = f[key][()]
    except KeyError:
        return None
    return v.decode() if isinstance(v, bytes) else v


def read_metadata(asset):
    """Metadata and array shapes of one file, no data."""
    for attempt in range(4):
        try:
            with h5py.File(remfile.File(s3_url(asset["asset_id"])), "r") as f:
                fl = f["processing/ophys/Fluorescence"]
                ip = f["general/optophysiology/ImagingPlane_1_chn1"]
                loc = _scalar(ip, "location")
                parts = dict(p.split(": ") for p in loc.split(", "))
                return {
                    "path": asset["path"], "asset_id": asset["asset_id"], "size": asset["size"],
                    "subject": _scalar(f, "general/subject/subject_id"),
                    "sex": _scalar(f, "general/subject/sex"),
                    "age": _scalar(f, "general/subject/age"),
                    "date_of_birth": _scalar(f, "general/subject/date_of_birth"),
                    "line": json.loads(_scalar(f, "general/subject/description")).get("line"),
                    "session_start": _scalar(f, "session_start_time"),
                    "session_description": _scalar(f, "session_description"),
                    "hemisphere": parts.get("hemisphere"), "layer": int(parts["layer"]),
                    "location": int(parts["location_id"]),
                    "rate": float(fl["z_score_chn0/starting_time"].attrs["rate"]),
                    "imaging_rate": float(ip["imaging_rate"][()]),
                    "n_frames": fl["z_score_chn0/data"].shape[0],
                    "n_rois": fl["z_score_chn0/data"].shape[1],
                    "series": sorted(fl.keys()),
                }
        except Exception as e:  # network errors: retry
            err = e
    raise err


def _read_chunk(chunk):
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(4) as ex:
        return list(ex.map(read_metadata, chunk))


def metadata_table(assets, workers=8):
    """read_metadata() over all assets, in processes (h5py holds the interpreter lock)."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    chunks = [assets[i::workers * 4] for i in range(workers * 4)]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        rows = [r for part in ex.map(_read_chunk, chunks) for r in part]
    d = pd.DataFrame(rows)
    d["age_days"] = d.age.str.extract(r"P(\d+)D", expand=False).astype(int)
    d["cno"] = d.session_description.map(CNO_LABELS)
    d["session"] = d.path.str.extract(r"ses-(\d+)_", expand=False).astype(int)
    return d


# ---------------------------------------------------------------- the paper's tables (O1 a)

def _norm_subject(s):
    s = s.replace("chrm3q", "Chrm3q")
    if s.startswith("C2-"):
        s = "C57-" + s
    return s.replace("_", "-")


def paper_tables():
    """Per-dataset rows of the repository's summary tables, with the dataset's naming of subjects."""
    dev = pd.read_excel(DEV_TABLE)
    dre = pd.read_excel(DREADD_TABLE)
    mi_dev = pd.read_excel(MI_DEV_TABLE)
    mi_dre = pd.read_excel(MI_DREADD_TABLE)
    # in the MI tables, the R_* columns hold MI of the event rasters and the ZF_* columns MI of the
    # Z-scored traces (their scale differs from the Pearson ZF_* columns of the other tables)
    for t, m in ((dev, mi_dev), (dre, mi_dre)):
        t["MI_events_allpair_mean"] = m["R_allpair_mean"].values
        t["MI_Z_allpair_mean"] = m["ZF_R_allpair_mean"].values
    assert (mi_dev["name"].values == dev["name"].values).all()
    assert (mi_dre["name"].values == dre["name"].values).all()
    for t in (dev, dre):
        t["subject"] = t.SubjectID.map(_norm_subject)
    dev["table"] = "developmental"
    dre["table"] = "dreadd"
    dre["cno"] = np.where(dre.P15CNO == "CNO", "after", "before")
    return dev, dre


def link(meta, table, kind):
    """Match table rows to files by subject, layer, location and ROI count, then by age.

    Returns the matched pairs and the unmatched rows on each side. The age is used to break ties
    and is reported, since one file's age field is wrong (P190D)."""
    if kind == "developmental":
        files = meta[meta.cno != "after"]
    else:
        files = meta[(meta.cno != "none") & (meta.age_days == 15)]
    t = table.rename(columns={"Layer": "layer", "Location": "location"}).copy()
    t["row"] = np.arange(len(t))
    keys = ["subject", "layer", "location"]
    if kind == "dreadd":
        keys.append("cno")
    m = t.merge(files, left_on=keys + ["total_cell_number"], right_on=keys + ["n_rois"],
                suffixes=("_paper", ""))
    m["age_match"] = m.Age == m.age_days
    # several candidates: keep the one whose age agrees
    m = m.sort_values("age_match", ascending=False).drop_duplicates("row")
    m = m.drop_duplicates("path")
    unmatched_rows = t[~t.row.isin(m.row)]
    unmatched_files = files[~files.path.isin(m.path)]
    return m.sort_values("row").reset_index(drop=True), unmatched_rows, unmatched_files


def window_frames(start_s, end_s):
    """0-based slice of the window, as MATLAB floor(start/0.0656):floor(end/0.0656) - 1."""
    a = int(np.floor(start_s / FRAME_S))
    b = int(np.floor(end_s / FRAME_S)) - 1
    return slice(a - 1, b)


# ---------------------------------------------------------------- loading

def load_dataset(path, asset_id, start_s, end_s):
    """Read the events and Z-score series and the ROI centres of one file, and cut the window."""
    sl = window_frames(start_s, end_s)
    for attempt in range(4):
        try:
            with h5py.File(remfile.File(s3_url(asset_id)), "r") as f:
                fl = f["processing/ophys/Fluorescence"]
                ev = fl["ca_events_chn0/data"][:].T != 0
                z = fl["z_score_chn0/data"][:].T.astype(float)
                ps = f["processing/ophys/ImageSegmentation/PlaneSegmentation_1"]
                pm = ps["pixel_mask"][:]
                idx = ps["pixel_mask_index"][:]
            break
        except Exception as e:
            err = e
    else:
        raise err
    starts = np.r_[0, idx[:-1]].astype(int)
    # Calcuate_Subnetwork_Distances.m uses Suite2p's stat.med, the median pixel, rounded
    centres = np.array([[np.round(np.median(pm["x"][s:e])), np.round(np.median(pm["y"][s:e]))]
                        for s, e in zip(starts, idx.astype(int))])
    return {"events": ev[:, sl], "z": z[:, sl], "events_full": ev, "z_full": z, "window": sl,
            "xy": centres, "seconds": end_s - start_s}


# ---------------------------------------------------------------- Step2 event detection

def step2_events(Z, W=77, factor=4):
    """Step2_Event_Detection_binaryRaster.mlx on cells x frames Z-score traces (whole recording)."""
    from numpy.lib.stride_tricks import sliding_window_view
    out = np.zeros(Z.shape, bool)
    for i, z in enumerate(Z):
        tr = z + abs(z.min()) if z.min() < 0 else z
        rms = np.sqrt((sliding_window_view(tr, W) ** 2).mean(1))
        k = int(np.argmin(rms))
        wf = z[k:k + W]
        mu = wf.mean()
        p, _ = find_peaks(wf)
        v, _ = find_peaks(wf.max() - wf)
        mm = np.sort(np.r_[p, v])
        thr = np.mean(np.abs(np.diff(wf[mm]))) * factor
        ev = np.where(z <= mu, 0, z - mu if mu > 0 else z + abs(mu))
        pk, _ = find_peaks(ev)
        out[i, pk[ev[pk] >= thr]] = True
    return out


# ---------------------------------------------------------------- activity measures

def event_frequency(E, seconds):
    """Step4: events per second per neuron in the window. O6 a, cells with an event; b, all ROIs."""
    f = E.sum(1) / seconds
    return {"event_freq_active": float(f[f > 0].mean()) if (f > 0).any() else np.nan,
            "event_freq_all": float(f.mean())}


def _runs_above(x, th):
    above = x > th
    return int(np.sum(above[1:] & ~above[:-1]) + above[0])


def synchrony_methods(E, seconds, rng, n_shuffle=100, pct=95):
    """O2 main reading (Methods): each cell's events shuffled in time 100 times (rate kept); the
    threshold is the 95th percentile of the shuffles' peak percent of active cells; an event runs
    from an upward to a downward crossing."""
    n, T = E.shape
    frac = E.mean(0)
    peaks = np.empty(n_shuffle)
    counts = E.sum(1)
    for s in range(n_shuffle):
        sh = np.zeros_like(E)
        for i in range(n):
            if counts[i]:
                sh[i, rng.choice(T, counts[i], replace=False)] = True
        peaks[s] = sh.mean(0).max()
    th = np.percentile(peaks, pct)
    return _runs_above(frac, th) / seconds


def synchrony_step7(E, any_event, seconds, rng, n_shuffle=100, pct=95):
    """O2 variant (Step7_Synchrony_analysis.mlx): cells with no event in the recording dropped;
    circular shifts; threshold the 95th percentile of all shuffled frames; findpeaks above it."""
    E = E[any_event]
    n, T = E.shape
    frac = E.mean(0)
    shifted = np.zeros((n_shuffle, T))
    for s in range(n_shuffle):
        sh = rng.integers(1, T + 1, n)
        for i in range(n):
            shifted[s] += np.roll(E[i], sh[i])
    th = np.percentile(shifted.ravel() / n, pct)
    pk, _ = find_peaks(frac, height=th)
    # MATLAB MinPeakHeight keeps peaks >= th; scipy height is >= too
    return len(pk) / seconds


def pearson_mean(Z):
    """Mean over all pairs of the Pearson correlation of Z-scored traces (Step8)."""
    ok = Z.std(1) > 0
    C = np.corrcoef(Z[ok])
    iu = np.triu_indices(len(C), 1)
    return float(np.nanmean(C[iu]))


@nb.njit(cache=True)
def _mi_pairs(q, marg, L):
    n, T = q.shape
    H = np.zeros((L, L))
    total, pairs = 0.0, 0
    for i in range(n):
        for j in range(i + 1, n):
            for t in range(T):
                H[q[i, t], q[j, t]] += 1
            v = 0.0
            for t in range(T):
                a, b = q[i, t], q[j, t]
                if H[a, b] > 0:
                    p, pp = H[a, b] / T, marg[i, a] * marg[j, b]
                    if p > 1e-12 and pp > 1e-12:
                        v += p * np.log2(p / pp)
                    H[a, b] = 0
            total += v
            pairs += 1
    return total / pairs if pairs else np.nan


def mi_mean(Z, L=256):
    """Mean over pairs of calculate_mi_matrix_trace.m: marginals from histcounts with L bins,
    joint histogram from values scaled and rounded to 0..L-1, MI in bits. The claims file gives
    256 bins, the function's default; other L are run as variants."""
    mins, maxs = Z.min(1, keepdims=True), Z.max(1, keepdims=True)
    q = np.round((Z - mins) * (L - 1) / (maxs - mins + np.finfo(float).eps)).astype(np.int64)
    marg = np.array([np.histogram(z, bins=L)[0] / Z.shape[1] for z in Z])
    return float(_mi_pairs(q, marg, L))


def tetrachoric(E):
    """tetrac.m on cells x frames binary rasters: cos(pi / (1 + sqrt(ad / bc))), 1 when bc = 0."""
    X = E.astype(float)
    d = X @ X.T
    s = X.sum(1)
    T = X.shape[1]
    b = s[None, :] - d   # col 0, row 1 (symmetric counts)
    c = s[:, None] - d
    a = T - d - b - c
    ad, bc = a * d, b * c
    with np.errstate(divide="ignore", invalid="ignore"):
        r = np.cos(np.pi / (1 + np.sqrt(ad / bc)))
    r[bc == 0] = 1.0
    np.fill_diagonal(r, 1.0)
    return r


# ---------------------------------------------------------------- subnetworks

def assemblies(E, labels, participation):
    """Modol_script.m after the clustering. `participation` is "methods" (95th percentile of
    shuffled data, O4 main) or "code" (the 1 - 0.05/NCl quantile, O4 variant). Shuffles are
    replaced by the exact hypergeometric quantiles."""
    n, T = E.shape
    k = labels.max() + 1
    X = E.astype(int)
    onehot = np.zeros((T, k), int)
    onehot[np.arange(T), labels] = 1
    size = onehot.sum(0)
    CellP = X @ onehot
    CellR = CellP / size
    q_cell = 0.95 if participation == "methods" else np.floor(5000 * (1 - 0.05 / k)) / 5000
    nrnd = X.sum(1)
    us, si = np.unique(size, return_inverse=True)
    un, ni = np.unique(nrnd, return_inverse=True)
    th = hypergeom.ppf(q_cell, T, us[:, None], un[None])[si][:, ni]
    CellCl = (CellP.T > th) & (nrnd > 0)
    nin = CellCl.sum(0)
    A0, A1, A2 = nin == 0, nin == 1, nin >= 2
    for j in np.where(A2)[0]:
        CellCl[:, j] = False
        CellCl[np.argmax(CellR[j]), j] = True
    C0 = [np.where(CellCl[i])[0] for i in range(k) if CellCl[i].sum() > 2]
    out = {"n_clusters_before": int(k), "n_subnetworks": len(C0), "C0": C0,
           "pct_non": 100 * A0.mean(), "pct_single": 100 * A1.mean(), "pct_multiple": 100 * A2.mean()}
    active = nrnd > 0
    na = active.sum()
    out.update({"pct_non_active": 100 * (A0 & active).sum() / na if na else np.nan,
                "pct_single_active": 100 * (A1 & active).sum() / na if na else np.nan,
                "pct_multiple_active": 100 * (A2 & active).sum() / na if na else np.nan})
    # frames recruiting assemblies (PCl)
    NCl = len(C0)
    if NCl:
        # the frame test is the code's under both readings: the Methods describe only the cell test
        q_frame = np.round(5000 * (1 - 0.05 / NCl)) / 5000
        nact = X.sum(0)
        recruited = np.zeros(T, int)
        for C in C0:
            RCl = X[C].sum(0)
            th = hypergeom.ppf(q_frame, n, len(C), nact)
            recruited += (RCl > th) & (nact > 0)
        out.update({"pct_frames_none": 100 * np.mean(recruited == 0),
                    "pct_frames_single": 100 * np.mean(recruited == 1),
                    "pct_frames_multiple": 100 * np.mean(recruited >= 2)})
    else:
        out.update({"pct_frames_none": 100.0, "pct_frames_single": 0.0, "pct_frames_multiple": 0.0})
    return out


def subnetwork_measures(E, xy, C0):
    """tCC within and between subnetworks (Calculate_Correlation_in_out_Cluster.mlx) and distances
    (Calcuate_Subnetwork_Distances.m), in pixels."""
    out = {}
    if len(C0) == 0:
        return {k: np.nan for k in ["tcc_in", "tcc_out", "tcc_all", "pw_neuron", "neuron_centroid",
                                    "centroid_centroid"]}
    r = tetrachoric(E)
    iu = np.triu_indices(len(r), 1)
    out["tcc_all"] = float(np.nanmean(r[iu]))
    ins, outs = [], []
    member = np.full(len(r), -1)
    for i, C in enumerate(C0):
        member[C] = i
    for i, C in enumerate(C0):
        sub = r[np.ix_(C, C)]
        ins.append(sub[np.triu_indices(len(C), 1)])
        others = np.where((member >= 0) & (member != i))[0]
        if len(others):
            outs.append(r[np.ix_(C, others)].ravel())
    out["tcc_in"] = float(np.nanmean(np.concatenate(ins)))
    out["tcc_out"] = float(np.nanmean(np.concatenate(outs))) if outs else np.nan
    pw, cd, cents = [], [], []
    for C in C0:
        p = xy[C]
        c = p.mean(0)
        cents.append(c)
        cd.append(np.sqrt(((p - c) ** 2).sum(1)))
        D = np.sqrt(((p[:, None] - p[None]) ** 2).sum(-1))
        pw.append(D[np.triu_indices(len(C), 1)])
    out["pw_neuron"] = float(np.mean(np.concatenate(pw)))
    out["neuron_centroid"] = float(np.mean(np.concatenate(cd)))
    cents = np.array(cents)
    if len(cents) >= 2:
        D = np.sqrt(((cents[:, None] - cents[None]) ** 2).sum(-1))
        out["centroid_centroid"] = float(D[np.triu_indices(len(cents), 1)].mean())
    else:
        out["centroid_centroid"] = np.nan
    return out


def seed_for(path):
    return int(hashlib.sha256(path.encode()).hexdigest()[:8], 16)


SEEDS = (0, 1, 2)  # k-means seeds: the first is the main result, the others test its Monte Carlo error
MI_BINS = (8, 12, 16, 20, 32, 64)  # variants of the claims file's 256


def describe(E, xy, labels, prefix):
    """Subnetworks and their measures under both participation tests (O4)."""
    out = {}
    for part in ("methods", "code"):
        a = assemblies(E, labels, part)
        a.update(subnetwork_measures(E, xy, a.pop("C0")))
        out.update({f"{prefix}_{part}_{k}": v for k, v in a.items()})
    return out


def analyse(job):
    """The measures of one dataset. `job` holds path, asset_id, start, end."""
    d = load_dataset(job["path"], job["asset_id"], job["start"], job["end"])
    E, Z, sec, sl = d["events"], d["z"], d["seconds"], d["window"]
    base = seed_for(job["path"])
    rng = np.random.default_rng(base)
    res = {"path": job["path"], "start": job["start"], "end": job["end"], "n_rois": E.shape[0],
           "n_window_frames": E.shape[1], "n_active": int(E.any(1).sum())}
    res.update(event_frequency(E, sec))
    res["pearson"] = pearson_mean(Z)
    # clock check: the same measures in windows shifted by 30 s
    for shift in (-30, 30):
        k = int(round(shift / FRAME_S))
        a, b = sl.start + k, sl.stop + k
        inside = a >= 0 and b <= d["z_full"].shape[1]
        res[f"event_freq_shift{shift:+d}"] = (
            event_frequency(d["events_full"][:, a:b], sec)["event_freq_active"] if inside else np.nan)
        res[f"pearson_shift{shift:+d}"] = pearson_mean(d["z_full"][:, a:b]) if inside else np.nan
    # the paper's event detection (Step2) run on the file's own Z score
    s2 = step2_events(d["z_full"])
    res.update({k + "_step2": v for k, v in event_frequency(s2[:, sl], sec).items()})
    res["step2_events"], res["file_events"] = int(s2.sum()), int(d["events_full"].sum())
    res["step2_shared"] = int((s2 & d["events_full"]).sum())
    res["step2_rois_identical"] = float((s2 == d["events_full"]).all(1).mean())
    res["sync_methods"] = synchrony_methods(E, sec, rng)
    res["sync_step7"] = synchrony_step7(E, d["events_full"].any(1), sec, rng)
    res["mi"] = mi_mean(Z)
    for L in MI_BINS:
        res[f"mi_{L}"] = mi_mean(Z, L)
    res["mi_whole_256"], res["mi_whole_16"] = mi_mean(d["z_full"]), mi_mean(d["z_full"], 16)
    M = clusters.covariance_matrix(E)
    for s in SEEDS:
        for runs in (100, 10):
            labels, med, nan_runs = clusters.kmeans_opt(M, runs, (base + 7919 * s + runs) % 2**31)
            tag = f"r{runs}" if s == 0 else f"r{runs}s{s}"
            res[f"{tag}_silhouette"] = float(np.nanmean(med))
            res[f"{tag}_singleton_runs"] = nan_runs
            res.update(describe(E, d["xy"], labels, tag))
    # reference: every cell's events placed at random frames of the window, its count kept
    R = np.array([rng.permutation(e) for e in E])
    labels, med, _ = clusters.kmeans_opt(clusters.covariance_matrix(R), 10, base % 2**31)
    res["null_silhouette"] = float(np.nanmean(med))
    res.update(describe(R, d["xy"], labels, "null"))
    return res


def analyse_seeds(job):
    """k-means on the covariance matrix with many random seeds (kmeans_seeds.ipynb), one dict per seed. Seeds
    0, 1 and 2 are those of analyse(). `job` holds path, asset_id, start, end, the number of seeds and the
    numbers of runs per cluster number (O3)."""
    d = load_dataset(job["path"], job["asset_id"], job["start"], job["end"])
    E = d["events"]
    base = seed_for(job["path"])
    M = clusters.covariance_matrix(E)
    out = []
    for s in range(job["seeds"]):
        res = {"path": job["path"], "start": job["start"], "end": job["end"], "seed": s}
        for runs in job["runs"]:
            labels, _, _ = clusters.kmeans_opt(M, runs, (base + 7919 * s + runs) % 2**31)
            res.update(describe(E, d["xy"], labels, f"r{runs}"))
        out.append(res)
    return out


def analyse_methods(job):
    """The six clustering methods of Figures S7 and S8 on one dataset. The remaining steps are those
    of k-means (Methods: "the remaining analysis steps were performed in the same manner")."""
    d = load_dataset(job["path"], job["asset_id"], job["start"], job["end"])
    E, xy = d["events"], d["xy"]
    base = seed_for(job["path"])
    M = clusters.covariance_matrix(E)
    res = {"path": job["path"], "start": job["start"], "end": job["end"]}

    def add(name, S, labels):
        med = clusters.cluster_medians(S, labels)
        res[f"{name}_silhouette"] = float(np.nanmean(med)) if np.isfinite(med).any() else np.nan
        res[f"{name}_event_clusters"] = int(np.isfinite(med).sum())
        res.update(describe(E, xy, labels, name))

    for name, S, runs in (("kmeans_cov", M, 100), ("kmeans_cov10", M, 10),
                          ("kmeans_cosine", clusters.cosine_matrix(E), 100),
                          ("kmeans_jaccard", clusters.jaccard_matrix(E), 100)):
        add(name, S, clusters.kmeans_opt(S, runs, (base + runs) % 2**31)[0])
    for name, model, reps in (("louvain_uniform", "uniform", job.get("uniform_reps", 500)),
                              ("louvain_asymmetric", "asymmetric", 100)):
        add(name, M, clusters.louvain_events(M, model, reps, np.random.default_rng([base, reps])))
    labels, res["dbscan_epsilon"] = clusters.dbscan_events(M)
    res["dbscan_noise"] = float((labels < 0).mean())
    k = labels.max() + 1
    if k == 0:      # DBSCAN.m stops when no cluster is found
        res.update({"dbscan_silhouette": np.nan, "dbscan_event_clusters": 0})
        for part in ("methods", "code"):
            res.update({f"dbscan_{part}_n_subnetworks": 0, f"dbscan_{part}_pct_frames_none": 100.0})
    else:           # DBSCAN.m gives the noise frames a cluster of their own, left out of the silhouette
        full = np.where(labels < 0, k, labels)
        res.update(describe(E, xy, full, "dbscan"))
        med = clusters.cluster_medians(M, full)[:k]
        res["dbscan_silhouette"], res["dbscan_event_clusters"] = float(np.nanmean(med)), int(np.isfinite(med).sum())
    return res


def map_jobs(function, jobs, workers=4):
    """function over jobs in parallel processes, one linear-algebra thread each."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    names = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMBA_NUM_THREADS")
    before = {k: os.environ.get(k) for k in names}
    os.environ.update({k: "1" for k in names})
    try:
        with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
            return list(ex.map(function, jobs, chunksize=1))
    finally:
        for k, v in before.items():
            os.environ.pop(k) if v is None else os.environ.__setitem__(k, v)


# ---------------------------------------------------------------- Figure S9 histology

def histology_tables():
    """The neuropil (Sorted-ForMultilevel) and perisomatic (Somatic_input_ForMultilevel) sheets of
    the repository's P15_VGAT_SYT2_20230318.xlsx, with short column names."""
    neu = pd.read_excel(HISTO_TABLE, sheet_name="Sorted-ForMultilevel")
    som = pd.read_excel(HISTO_TABLE, sheet_name="Somatic_input_ForMultilevel")
    def find(df, *words):
        cols = [c for c in df.columns if all(w in str(c) for w in words)]
        assert len(cols) == 1, (words, cols)
        return cols[0]
    n = pd.DataFrame({
        "subject": neu["Animal ID"], "sex": neu["Sex"], "layer": neu["Layer"].astype(str),
        "location": neu["Image_number"],
        "vgat": neu[find(neu, "Density (#/100 um^3) VGAT")],
        "syt2": neu[find(neu, "Density (#/100 um^3) Syt2")],
        "vgat_syt2": neu[find(neu, "colocalized signal", "VGA")]}).dropna(subset=["subject"])
    s = pd.DataFrame({
        "subject": som["Animal ID"], "sex": som["Sex"], "layer": som["Layer"].astype(str),
        "location": som["Image_number"], "soma_volume": som[find(som, "Soma_Volum")],
        "vgat_on_soma": som["VGAT+  punctate # on soma"],
        "vgat_syt2_on_soma_norm": som[find(som, "VGAT+ and Syt2+ punctate # on soma_normalized")]}).dropna(subset=["subject"])
    return n, s


def histology_test(df, y, B=10000, seed=0):
    """The Figure S9 model of VGAT_Syt2_Function_20230319.R (model_select): y ~ layer * sex with
    random intercepts for animal and animal by image, dropped when singular, then the bootstrap of
    lmm.py (animals for a mixed model, rows for a linear one)."""
    import lmm
    d = df.dropna(subset=[y]).reset_index(drop=True)
    levels = {"layer": sorted(d.layer.unique()), "sex": ["F", "M"]}
    grid = pd.DataFrame([(l, s) for l in levels["layer"] for s in levels["sex"]], columns=["layer", "sex"])

    def X(t):
        l, s = (t.layer.values == levels["layer"][1]).astype(float), (t.sex.values == "M").astype(float)
        return np.column_stack([np.ones(len(t)), l, s, l * s])

    v = d[y].astype(float).values
    nre, trail = lmm.structure_of(X(d), v, d.subject.values, d.location.values)
    sel = {"data": d, "y": y, "X": X(d), "nre": nre}
    est, boot = lmm.bootstrap(sel, X(grid), B, seed)
    return {"grid": grid, "est": est, "boot": boot, "dropped": int(np.isnan(boot[:, 0]).sum()),
            "structure": lmm.NAMES[nre], "n": len(d), "n_subjects": d.subject.nunique()}


def averaged_contrast(r, factor, a, b):
    """Contrast a minus b of one factor, averaged over the levels of the other (emmeans' default)."""
    g = r["grid"]
    other = [c for c in g.columns if c != factor][0]
    est, bt = 0.0, 0.0
    levels = sorted(g[other].unique())
    for lv in levels:
        i = np.where((g[factor] == a) & (g[other] == lv))[0][0]
        j = np.where((g[factor] == b) & (g[other] == lv))[0][0]
        est = est + (r["est"][i] - r["est"][j]) / len(levels)
        bt = bt + (r["boot"][:, i] - r["boot"][:, j]) / len(levels)
    bt = bt[np.isfinite(bt)]
    pd_ = max(np.mean(bt > 0), np.mean(bt < 0))
    return {"estimate": float(est), "lo": float(np.percentile(bt, 2.5)), "hi": float(np.percentile(bt, 97.5)),
            "p": float(2 * (1 - pd_))}
