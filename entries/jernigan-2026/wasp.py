"""Loading dandiset 000578 (Jernigan et al. 2026, Cell) and the measures of the paper.

Sources of parameters. "Methods" is the STAR Methods of doi:10.1016/j.cell.2026.10.052 (paper/...txt in
the registry's checkout); "claims" is claims/jernigan-2026.yaml, whose readings (S, U, L, P, N, Z) are
named in its header.

- Total response window 0 to 1080 ms after onset: Methods, "Quantification and Statistical Analyses"
  ("total response window rates (0 to 1080 ms)").
- Net rate: the rate minus the session mean rate in the 40 ms before onset (Methods, same paragraph;
  defined there for stimulus set 4, reading N(a) of the claims for set 1).
- Selectivity index (SI): Methods, "Stimulus category selectivity"; which categories enter it is
  reading S of the claims (functions `si_table` and `SI_READINGS`).
- 10 ms bins for the peak window: the Methods' PSTH bin ("binned every 10 ms", "Within neuron stimulus
  category response differences"); the 200 ms peak window width of reading P(c) is the claims'.
- Visually responsive units and their neuropil: the preprint's per-unit tables (doi:10.1101/2024.04.11.589095,
  supplementary media-1 and media-2), shipped in inputs/ with their sha256 (reading U(b) and L(b)).
"""
import hashlib
import json
from pathlib import Path

import h5py
import numpy as np
import pandas as pd
import remfile
import requests

DANDISET = "000578"
VERSION = "0.261027.1550"
API = "https://api.dandiarchive.org/api"
HERE = Path(__file__).resolve().parent

# The preprint's supplementary tables (bioRxiv doi:10.1101/2024.04.11.589095, v1), as supplied with the
# paper; bioRxiv refuses scripted downloads, so they are kept in inputs/ and checked by hash.
PREPRINT = {
    "media-1": "a7a053e6128e96d54e8c1efc5719d3d2d187726f31b21d6af984f37f39ac5943",
    "media-2": "f3cefa1735cd990a1c87ddad64d52725f3c272c804b0c299fdb39a0c4c01e2fe",
    "media-4": "e24df6fcb9153b89a9f4d35898c46b36ad4e320f539bfebc293749fe4694e0ac",
    "media-5": "c686c304fadaf6bf245d1dfea17f8f568d248d8809e7afa11e83a4ed0c4dc696",
}

TOTAL = (0.0, 1.08)          # total response window, s (Methods)
BASE = (-0.04, 0.0)          # pre-onset window for the net rate, s (Methods, set 4 definition)
BIN = 0.01                   # PSTH bin, s (Methods)
BINS = np.arange(-0.2, 1.08 + 1e-9, BIN)   # 10 ms edges from -200 to 1080 ms

# Set 1 categories as the files name them (stim_cat), with the paper's names.
SET1 = {"face": "front wasp", "sil": "front silhouette", "scramble": "scramble", "car": "car",
        "other": "natural object", "shape": "shape", "arthropod": "arthropod", "waspside": "side wasp",
        "waspside_sil": "side silhouette"}
TRIAD = ("face", "sil", "scramble")
CONTROLS = ("car", "other", "shape", "arthropod", "waspside", "waspside_sil")


def preprint(name):
    """One of the preprint tables, checked against its hash."""
    path = HERE / "inputs" / f"preprint-{name}.csv"
    digest = hashlib.sha256(path.read_bytes()).hexdigest()
    if digest != PREPRINT[name]:
        raise ValueError(f"{path.name}: sha256 {digest} differs from the pinned {PREPRINT[name]}")
    return pd.read_csv(path)


def assets():
    """The NWB assets of the pinned version: session id (folder name) to asset id and size."""
    out, url = {}, f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200"
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        d = r.json()
        for a in d["results"]:
            if a["path"].endswith(".nwb"):
                out[a["path"].split("/")[0]] = dict(asset_id=a["asset_id"], path=a["path"], size=a["size"])
        url = d["next"]
    return out


def open_nwb(asset_id):
    url = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60).url
    return h5py.File(remfile.File(url), "r")


def _str(a):
    return np.array([x.decode() if isinstance(x, bytes) else x for x in a], dtype=object)


def load_session(asset_id):
    """Trials (all columns of intervals/stimulus_timing), the spike times of every unit, and metadata."""
    f = open_nwb(asset_id)
    st = f["intervals/stimulus_timing"]
    cols = {}
    for k in st.keys():
        if k in ("id",) or k.endswith("_index"):
            continue
        v = st[k][:]
        cols[k] = _str(v) if v.dtype.kind in "OS" else v
    trials = pd.DataFrame(cols)
    idx = f["units/spike_times_index"][:].astype(np.int64)
    allspk = f["units/spike_times"][:]
    starts = np.concatenate([[0], idx[:-1]])
    spikes = [allspk[a:b] for a, b in zip(starts, idx)]
    meta = dict(session_id=f["general/session_id"][()].decode(),
                subject_description=f["general/subject/description"][()].decode(),
                unit_ids=f["units/id"][:], unit_colnames=list(_str(f["units"].attrs["colnames"])),
                interval_description=str(st.attrs.get("description", "")),
                electrode_location=_str(f["general/extracellular_ephys/electrodes/location"][:])
                if "location" in f["general/extracellular_ephys/electrodes"] else None)
    f.close()
    return trials, spikes, meta


def counts(spikes, onsets, window):
    """Spike counts, units x trials, in [onset + window[0], onset + window[1])."""
    out = np.empty((len(spikes), len(onsets)), dtype=np.int32)
    lo, hi = onsets + window[0], onsets + window[1]
    for i, s in enumerate(spikes):
        out[i] = np.searchsorted(s, hi) - np.searchsorted(s, lo)
    return out


def binned(spikes, onsets, edges=BINS):
    """Spike counts in bins, units x trials x bins, bins relative to onset."""
    out = np.empty((len(spikes), len(onsets), len(edges) - 1), dtype=np.uint16)
    grid = onsets[:, None] + edges[None, :]
    for i, s in enumerate(spikes):
        c = np.searchsorted(s, grid.ravel()).reshape(grid.shape)
        out[i] = np.diff(c, axis=1)
    return out


def category_means(rate, cats, names):
    """Mean rate per category, units x categories (in the order of names)."""
    return np.stack([rate[:, cats == c].mean(axis=1) for c in names], axis=1)


def si(target_rate, other_rates):
    """Selectivity index (Methods): (FR_target - mean FR_others) / (FR_target + mean FR_others)."""
    m = np.mean(other_rates, axis=0)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (target_rate - m) / (target_rate + m)


def si_table(rate, cats, reading="a", triad=TRIAD, controls=CONTROLS):
    """SI of every unit for every category, units x categories, under reading S of the claims.

    rate: units x trials; cats: category of each trial.
    (a) For a target in the triad (front wasp, front silhouette, scramble) the other two are left out;
        for a control target the triad is pooled into one non-target category (its trials pooled).
    (b) As (a), but for a triad target the other two are pooled into one non-target category.
    (c) All categories separate.
    """
    names = list(triad) + list(controls)
    fr = {c: rate[:, cats == c].mean(axis=1) for c in names}
    pooled = rate[:, np.isin(cats, triad)].mean(axis=1)
    out = {}
    for t in names:
        if reading == "c":
            others = [fr[c] for c in names if c != t]
        elif t in triad:
            others = [fr[c] for c in controls]
            if reading == "b":
                rest = [c for c in triad if c != t]
                others.append(rate[:, np.isin(cats, rest)].mean(axis=1))
        else:
            others = [fr[c] for c in controls if c != t] + [pooled]
        out[t] = si(fr[t], np.array(others))
    return pd.DataFrame(out)


def align(table_si, dandi_si):
    """One-to-one match of the table's units to the dandiset's units by their SI vectors.

    The dandiset numbers its units 0..N-1, not by the paper's cluster numbers, so units are matched by the
    SI values the table publishes (the protocol's "summary values"). The distance of a pair is the largest
    absolute difference over the columns given; the assignment with the least summed distance is taken
    (Hungarian algorithm). Returns, per table row, the dandiset index and the distance.
    """
    from scipy.optimize import linear_sum_assignment
    T, D = np.asarray(table_si, float), np.asarray(dandi_si, float)
    dist = np.max(np.abs(T[:, None, :] - D[None, :, :]), axis=2)
    dist = np.where(np.isnan(dist), 10.0, dist)
    rows, cols = linear_sum_assignment(dist)
    out = np.empty(len(T), int)
    out[rows] = cols
    return out, dist[np.arange(len(T)), out]


# Column of the preprint tables for each category name of the files, per stimulus set.
TABLE_COLS = {
    1: {"face": "front_wasp_index", "sil": "front_sil_index", "scramble": "scramble_index", "car": "car_index",
        "other": "other_index", "shape": "shape_index", "arthropod": "arthropod_index",
        "waspside": "waspside_index", "waspside_sil": "waspside_sil_index"},
    2: {"wasp": "wasp_pic_index", "pattern": "wasp_pattern_index", "sil": "wasp_front_sil_index",
        "random": "scramble_index", "car": "car_index", "shape": "shape_index", "body": "waspside_index"},
}
# Columns left out of the matching: the front wasp SI, which the link claim then compares, and the side views,
# whose published indices differ from the recomputed ones by about 0.02 even for units that match exactly.
MATCH_EXCLUDE = ("face", "wasp", "waspside", "waspside_sil", "body")
# The held-out group (reading S) and the controls, per set. For set 2 the group is the front wasp photos,
# patterns, front silhouettes and scrambles: the grouping that reproduces the preprint table's indices
# (shown in the notebook); the claims' reading S names the photos or the patterns as set 2's front wasp.
GROUPS = {1: (TRIAD, CONTROLS),
          2: (("wasp", "pattern", "sil", "random"), ("car", "shape", "body"))}


def table_units(set_no):
    """The preprint's per-unit table of a stimulus set, with the recording date and unit number split out."""
    t = preprint("media-1" if set_no == 1 else "media-2")
    t["date"] = t.CellID.str.rsplit("_", n=1).str[0]
    t["unit"] = t.CellID.str.rsplit("_", n=1).str[1].astype(int)
    return t


def experiment_dates():
    """Recording date (as in the CellIDs) to session id, from the preprint's Table S1 (media-5)."""
    t = preprint("media-5")
    return dict(zip(t.WaspID.str.replace('"', ""), t.ExperimentID))


def process_session(asset_id, set_no, table):
    """Everything the notebook needs from one set 1 or set 2 session.

    table: the preprint rows of this recording. Returns the trials, the session's SI of every unit (readings
    a, b, c), the match of the table's units, and for the matched units the total and baseline counts and
    10 ms binned counts (-200 to 1080 ms) of every trial.
    """
    trials, spikes, meta = load_session(asset_id)
    on = trials.start_time.values
    cats = trials.stim_cat.values
    group, controls = GROUPS[set_no]
    tot = counts(spikes, on, TOTAL).astype(float) / (TOTAL[1] - TOTAL[0])
    si_all = {r: si_table(tot, cats, r, group, controls) for r in "abc"}
    cols = {k: v for k, v in TABLE_COLS[set_no].items() if k not in MATCH_EXCLUDE}
    table = table.sort_values("unit").reset_index(drop=True)
    idx, dist = align(table[list(cols.values())].values, si_all["a"][list(cols)].values)
    table["dandi_index"], table["match_dist"] = idx, dist
    sel = [spikes[i] for i in idx]
    base = counts(sel, on, BASE).astype(float) / (BASE[1] - BASE[0])
    # evoked rate (0-300 ms minus the 200 ms before) at onsets shifted by 0.9 s, for the clock check
    shifted = counts(sel, on + 0.9, (0.0, 0.3)) / 0.3 - counts(sel, on + 0.9, (-0.2, 0.0)) / 0.2
    out = dict(meta=meta, trials=trials, si_all=si_all, table=table, n_units=len(spikes),
               rate=tot[idx], base_rate=base, binned=binned(sel, on).astype(np.uint8),
               evoked_shifted=shifted, n_spikes=np.array([len(s) for s in sel]))
    return out


def session_summary(asset_id):
    """Metadata, trial onsets and unit counts of a session, without its spikes (for the data check)."""
    f = open_nwb(asset_id)
    st = f["intervals/stimulus_timing"]
    catcol = "stim_cat" if "stim_cat" in st else "stim_category"
    idx = f["units/spike_times_index"]
    spk = f["units/spike_times"]
    out = dict(session_id=f["general/session_id"][()].decode(),
               subject=f["general/subject/description"][()].decode(),
               interval_description=str(st.attrs.get("description", "")),
               n_units=len(f["units/id"]), unit_columns=", ".join(_str(f["units"].attrs["colnames"])),
               n_trials=len(st["id"]), onsets=st["start_time"][:], offsets=st["stop_time"][:],
               categories=_str(st[catcol][:]), first_spike=float(spk[0]), last_spike=float(np.max(spk[-1000:])),
               n_spikes=int(idx[-1]),
               electrode_locations=sorted(set(_str(f["general/extracellular_ephys/electrodes/location"][:])))
               if "location" in f["general/extracellular_ephys/electrodes"] else [])
    f.close()
    return out


def stimulus_set(subject_description):
    """The stimulus set a file states in its subject description ("... shown stimulus set1")."""
    return int(subject_description.rsplit("set", 1)[1])


def load_all():
    """All set 1 and set 2 sessions that the preprint tables list, processed (see process_session)."""
    files, dates = assets(), experiment_dates()
    res = {}
    for set_no in (1, 2):
        for date, rows in table_units(set_no).groupby("date"):
            sid = dates.get(date)
            key = "sub-" + sid.replace("_", "-") if sid else None
            if key in files:
                res[sid] = process_session(files[key]["asset_id"], set_no, rows)
                res[sid]["set"], res[sid]["date"] = set_no, date
    return res


def peak_window(binned_unit, trial_mask, reading):
    """Peak window (s) of one unit, reading P of the claims: (b) the whole 'on' period 0 to 600 ms; (c) 200 ms
    centred on the peak of the unit's mean 10 ms PSTH over the trials given, within 0 to 600 ms (kept inside
    0 to 600 ms)."""
    if reading == "b":
        return 0.0, 0.6
    centres = BINS[:-1] + BIN / 2
    on = (centres > 0) & (centres < 0.6)
    psth = binned_unit[trial_mask][:, on].mean(axis=0)
    c = centres[on][int(np.argmax(psth))]
    start = float(np.clip(c - 0.1, 0.0, 0.4))
    return start, start + 0.2


def window_rate(binned_unit, window):
    """Rate (spikes/s) per trial in a window built from the 10 ms bins."""
    lo = int(round((window[0] - BINS[0]) / BIN))
    hi = int(round((window[1] - BINS[0]) / BIN))
    return binned_unit[:, lo:hi].sum(axis=1) / (window[1] - window[0])


def bh(p):
    """Benjamini-Hochberg adjusted p-values (R's p.adjust(method = "BH"))."""
    p = np.asarray(p, float)
    n = len(p)
    order = np.argsort(p)[::-1]
    adj = np.minimum.accumulate(p[order] * n / np.arange(n, 0, -1))
    out = np.empty(n)
    out[order] = np.minimum(adj, 1.0)
    return out


def mantel(d1, d2, n_perm, rng):
    """Mantel test as ade4's mantel.rtest: Pearson r of the two distance matrices' lower triangles, one-sided
    p from permuting the rows and columns of the first, (count of permuted r >= observed + 1) / (n_perm + 1)."""
    n = d1.shape[0]
    iu = np.tril_indices(n, -1)
    y = d2[iu]
    y = (y - y.mean()) / y.std()
    def r_of(perm):
        x = d1[np.ix_(perm, perm)][iu]
        return np.mean((x - x.mean()) / x.std() * y)
    obs = r_of(np.arange(n))
    ge = 0
    for _ in range(n_perm):
        ge += r_of(rng.permutation(n)) >= obs
    return obs, (ge + 1) / (n_perm + 1)


def face_images(asset_id, faces, body="body1"):
    """The front wasp images of the faces given, all on one body, from a file's image_collection."""
    f = open_nwb(asset_id)
    ic = f["acquisition/image_collection"]
    out = np.stack([ic[f"{fc}_{body}"][:] for fc in faces])
    f.close()
    return out


def face_pattern_features(images, rng, k=3):
    """Face pattern features standing in for the paper's patternize analysis (Tumulty et al.), an assumption.

    The faces sit at one standard position on the same body, so the face region is the set of pixels that differ
    between the images. The region's pixel colors are clustered by k-means (k = 3: the yellow, brown and black of
    the faces, Methods "Stimulus set 1 wasp images") and each face becomes a one-hot raster of the clusters;
    (ii) uses the raw RGB values of the region in place of the clusters.
    """
    from scipy.cluster.vq import kmeans2
    x = images.astype(float).reshape(len(images), -1, 3)
    region = (x.std(axis=0).sum(axis=1) > 0)
    pix = x[:, region, :]
    centroids, labels = kmeans2(pix.reshape(-1, 3), k, seed=rng, minit="++")
    labels = labels.reshape(len(images), -1)
    onehot = np.concatenate([(labels == c).astype(float) for c in range(k)], axis=1)
    return {"i": onehot, "ii": pix.reshape(len(images), -1)}, int(region.sum()), centroids


def pca_scores(m, scale=False):
    """R's prcomp(m, center = TRUE, scale. = scale): scores and the proportion of variance of each PC."""
    x = m - m.mean(axis=0)
    if scale:
        sd = x.std(axis=0, ddof=1)
        x = x[:, sd > 0] / sd[sd > 0]
    u, s, vt = np.linalg.svd(x, full_matrices=False)
    var = s ** 2 / np.sum(s ** 2)
    return u * s, var


def n_pcs(var, level=0.75):
    """Number of PCs whose cumulative proportion of variance first exceeds the level."""
    return int(np.searchsorted(np.cumsum(var), level, side="right") + 1)


def distances(scores):
    d = scores[:, None, :] - scores[None, :, :]
    return np.sqrt((d ** 2).sum(axis=2))
