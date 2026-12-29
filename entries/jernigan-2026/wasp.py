"""Loading and measures for Jernigan et al. (2026) on dandiset 000578.

Streams the NWB files of the pinned version with remfile and h5py, and reads
only the stimulus table and the units' spike times (the raw voltage traces and
the stimulus videos are not read).

Where the parameters come from:
- Total response window 0 to 1080 ms after onset: STAR Methods, "Stimulus
  category selectivity" and "Quantification and Statistical Analyses".
- Selectivity index (SI): STAR Methods, "Stimulus category selectivity". The
  handling of front wasp, front silhouette and scramble follows the readings
  S(a), S(b), S(c) of the claims file.
- Net rate: STAR Methods, "Quantification and Statistical Analyses" (mean rate
  in the 40 ms before onset over the session, subtracted per trial).
- Peak window: chosen by hand per unit in the paper and not given; the readings
  P(b) (0 to 600 ms) and P(c) (200 ms centred on the peak of the mean front wasp
  PSTH in 10 ms bins within 0 to 600 ms) of the claims file.
- 10 ms bins for counting spikes: a standard choice that cannot change a result,
  as every window used is a whole number of 10 ms bins.
"""
import functools
import hashlib
import io

import h5py
import numpy as np
import pandas as pd
import remfile
import requests

DANDISET = "000578"
VERSION = "0.261027.1550"
API = "https://api.dandiarchive.org/api"

# 10 ms bins from -600 ms to +1200 ms around onset
BIN = 0.01
T0 = -0.6
NBINS = 180
EDGES = T0 + BIN * np.arange(NBINS + 1)

# set 1 stimulus categories (stim_cat in the files) and the names used here
SET1_CATS = {
    "face": "front_wasp", "sil": "front_sil", "scramble": "scramble",
    "car": "car", "other": "other", "shape": "shape", "arthropod": "arthropod",
    "waspside": "waspside", "waspside_sil": "waspside_sil",
}
TRIAD = ("front_wasp", "front_sil", "scramble")


@functools.lru_cache(None)
def assets():
    """NWB assets of the pinned version, keyed by subject folder."""
    out, url = {}, f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/"
    params = {"page_size": 200}
    while url:
        r = requests.get(url, params=params, timeout=60)
        r.raise_for_status()
        j = r.json()
        for a in j["results"]:
            if a["path"].endswith(".nwb"):
                out[a["path"].split("/")[0]] = a
        url, params = j["next"], None
    return out


def open_nwb(subject):
    a = assets()[subject]
    s3 = requests.head(f"{API}/assets/{a['asset_id']}/download/", allow_redirects=True, timeout=60).url
    return h5py.File(remfile.File(s3), "r")


def electrodes(subject):
    """Location and depth along the shank (y, um) of each electrode, sorted by y."""
    with open_nwb(subject) as f:
        el = f["general/extracellular_ephys/electrodes"]
        d = pd.DataFrame({"location": _dec(el["location"][:]), "y": el["y"][:]})
    return d.sort_values("y", kind="stable").reset_index(drop=True)


def _dec(v):
    return v.astype(str) if v.dtype.kind in "OS" else v


def read_session(subject):
    """Stimulus table, unit ids, spike times per unit, and file metadata."""
    with open_nwb(subject) as f:
        st = f["intervals/stimulus_timing"]
        trials = pd.DataFrame({c: _dec(st[c][:]) for c in st.keys()})
        u = f["units"]
        ids = u["id"][:]
        idx = u["spike_times_index"][:]
        spikes = u["spike_times"][:]
        trains = np.split(spikes, idx[:-1])
        el = f["general/extracellular_ephys/electrodes"]
        meta = {
            "subject_description": f["general/subject/description"][()].decode(),
            "subject_id": f["general/subject/subject_id"][()].decode(),
            "session_start_time": str(np.atleast_1d(_dec(np.asarray(f["session_start_time"][()])))[0]),
            "stim_description": st.attrs["description"],
            "units_columns": list(u.keys()),
            "electrode_locations": _dec(el["location"][:]).tolist(),
            "electrode_y": el["y"][:],
        }
    return trials, ids, trains, meta


def binned(trains, onsets):
    """Spike counts, units x trials x 10 ms bins from -600 to +1200 ms (uint8)."""
    e = onsets[:, None] + EDGES[None, :]
    out = np.empty((len(trains), len(onsets), NBINS), np.uint8)
    for i, s in enumerate(trains):
        c = np.searchsorted(s, e.ravel()).reshape(e.shape)
        out[i] = np.minimum(np.diff(c, axis=1), 255)
    return out


def bins_for(t_start, t_stop):
    """Bin slice for a window in seconds relative to onset."""
    a = int(round((t_start - T0) / BIN))
    b = int(round((t_stop - T0) / BIN))
    return slice(a, b)


def rate(counts, t_start, t_stop):
    """Firing rate (Hz) in a window, per unit and trial."""
    return counts[..., bins_for(t_start, t_stop)].sum(-1) / (t_stop - t_start)


def category_means(r, cats):
    """Mean rate per category: r is units x trials, cats is per trial."""
    cats = np.asarray(cats)
    return pd.DataFrame({c: r[:, cats == c].mean(1) for c in pd.unique(cats)})


def si_set(r, cats, base, triad=TRIAD, reading="a"):
    """SI of every category for every unit, under reading S(a), S(b) or S(c).

    r: units x trials total response rates; cats: category per trial; base:
    the non-triad categories of the set. A pooled category takes the mean
    rate over all its trials (the triad "treated as a single response
    category").
    """
    cats = np.asarray(cats)
    fr = category_means(r, cats)
    pooled = {}
    for t in triad:
        rest = [x for x in triad if x != t and x in fr]
        pooled[t] = r[:, np.isin(cats, rest)].mean(1) if rest else None
    allp = r[:, np.isin(cats, [x for x in triad if x in fr])].mean(1)
    out = {}
    for t in list(base) + [x for x in triad if x in fr]:
        if t in triad:
            if reading == "a":
                others = [fr[b] for b in base]
            elif reading == "b":
                others = [fr[b] for b in base] + [pd.Series(pooled[t], index=fr.index)]
            else:
                others = [fr[b] for b in base] + [fr[x] for x in triad if x != t and x in fr]
        else:
            if reading == "c":
                others = [fr[b] for b in base if b != t] + [fr[x] for x in triad if x in fr]
            else:
                others = [fr[b] for b in base if b != t] + [pd.Series(allp, index=fr.index)]
        m = pd.concat(others, axis=1).mean(1)
        out[t] = (fr[t] - m) / (fr[t] + m)
    return pd.DataFrame(out)


def peak_window_c(counts, sel):
    """Reading P(c): 200 ms window centred on the peak 10 ms bin of the mean PSTH
    over the trials `sel`, within 0 to 600 ms; returns (start, stop) per unit in s.
    """
    b0, b1 = bins_for(0, 0.6).start, bins_for(0, 0.6).stop
    psth = counts[:, sel, b0:b1].mean(1)
    pk = psth.argmax(1)
    centre = (pk + 0.5) * BIN
    start = np.clip(centre - 0.1, 0, 0.4)
    start = np.round(start / BIN) * BIN
    return start, start + 0.2


def rate_windows(counts, starts, stops):
    """Rate per unit and trial in a unit-specific window."""
    out = np.empty(counts.shape[:2])
    for i, (a, b) in enumerate(zip(starts, stops)):
        out[i] = counts[i, :, bins_for(a, b)].sum(-1) / (b - a)
    return out


def bh(p):
    """Benjamini-Hochberg adjusted p-values (R's p.adjust 'BH')."""
    p = np.asarray(p, float)
    n = len(p)
    o = np.argsort(p)[::-1]
    adj = np.minimum.accumulate(p[o] * n / np.arange(n, 0, -1))
    out = np.empty(n)
    out[o] = np.minimum(adj, 1)
    return out


# ---------------------------------------------------------------------------
# Sessions and the link to the preprint per-unit tables (Data S1, media-1/-2)

# The preprint's supplementary tables (doi:10.1101/2024.04.11.589095, version 1), read from PubMed
# Central's public copy (PMC11042187), as bioRxiv refuses scripted downloads. They are not kept in
# the repository, since the preprint's licence (CC BY-NC-ND) does not allow it; each is checked by hash.
TABLES_URL = "https://pmc-oa-opendata.s3.amazonaws.com/PMC11042187.1/media-{n}.csv"
TABLES_SHA256 = {
    1: "34c174f21c2fb77631f2da6698ea4ea73d85eb1f0c27335b29a0a064222d931c",
    2: "99532fc8ed46247736adcaae23c69923d54cccd7da6aec80ef6fec915564c5c2",
    3: "bb0873d2138ab1891af904771cf4c1207480c5f6144c36e02443ee54e2f733b8",
    4: "3cc7738be61eab6fc1613564546cf8bd314d85274c79d151c7124c563c3c8856",
    5: "2c22b7db0e8e04d1a2ce23f9e9c84a985b3c2b9605733e6536596247cb19f0bf",
}

# set 1 table columns by the category names used here
SET1_TABLE = {
    "front_wasp": "front_wasp_index", "front_sil": "front_sil_index",
    "scramble": "scramble_index", "car": "car_index", "other": "other_index",
    "shape": "shape_index", "arthropod": "arthropod_index",
    "waspside": "waspside_index", "waspside_sil": "waspside_sil_index",
}
SET1_BASE = ["car", "other", "shape", "arthropod", "waspside", "waspside_sil"]

# set 2: the files name photos "wasp", patterns "pattern", front silhouettes
# "sil", scrambles "random"; side wasps and side silhouettes are both "body".
# This arrangement (four held-out categories, side views pooled) is the one
# that reproduces the preprint table (notebook, data-s1-unit-link).
SET2_CATS = {"wasp": "front_wasp", "pattern": "pattern", "sil": "front_sil",
             "random": "scramble", "car": "car", "shape": "shape", "body": "waspside"}
SET2_TABLE = {
    "front_wasp": "wasp_pic_index", "pattern": "wasp_pattern_index",
    "front_sil": "wasp_front_sil_index", "scramble": "scramble_index",
    "car": "car_index", "shape": "shape_index", "waspside": "waspside_index",
}
SET2_BASE = ["car", "shape", "waspside"]
SET2_TRIAD = ("front_wasp", "pattern", "front_sil", "scramble")


def table_date(meta):
    """Recording date as the preprint tables write it (05May2022, 18July2022, 08Sept2021)."""
    d = pd.Timestamp(meta["session_start_time"][:10])
    mon = {6: "June", 7: "July", 9: "Sept"}.get(d.month, d.strftime("%b"))
    return f"{d.day:02d}{mon}{d.year}"


def sessions():
    """Subject folders by stimulus set, from the subject description of each file."""
    from concurrent.futures import ThreadPoolExecutor

    def one(sub):
        with open_nwb(sub) as f:
            desc = f["general/subject/description"][()].decode()
            sdesc = f["intervals/stimulus_timing"].attrs["description"]
        return sub, {"subject_description": desc, "stim_description": sdesc,
                     "set": int(desc.rsplit("set", 1)[1]), "wasp": desc.split(" from")[0]}

    with ThreadPoolExecutor(8) as ex:
        return dict(ex.map(one, sorted(assets())))


@functools.lru_cache(None)
def _table_bytes(n):
    r = requests.get(TABLES_URL.format(n=n), timeout=60)
    r.raise_for_status()
    found = hashlib.sha256(r.content).hexdigest()
    if found != TABLES_SHA256[n]:
        raise ValueError(f"media-{n}.csv has SHA-256 {found}, not {TABLES_SHA256[n]}")
    return r.content


def supplement(n):
    """The preprint's supplementary table media-n, as deposited."""
    return pd.read_csv(io.BytesIO(_table_bytes(n)))


def read_table(n):
    t = supplement(n)
    t["date"] = t.CellID.str.rsplit("_", n=1).str[0]
    t["unit"] = t.CellID.str.rsplit("_", n=1).str[1].astype(int)
    return t


def match_units(si_dandi, table, cols):
    """Assign table units to dandiset units by their selectivity indices.

    Minimises the largest absolute difference over all the table's indices
    (Hungarian assignment). Returns, per table row, the dandiset row, that
    difference, and the smallest difference to any other dandiset unit of the
    session (how close the runner-up is). The paper gives no unit identifier that the dandiset keeps, so
    this uses the summary values the paper published (protocol, author 1.4).
    """
    from scipy.optimize import linear_sum_assignment
    A = si_dandi[list(cols)].to_numpy()
    B = table[list(cols.values())].to_numpy()
    D = np.nan_to_num(np.abs(A[:, None, :] - B[None, :, :]).max(2), nan=9.0)
    ri, ci = linear_sum_assignment(D)
    order = np.argsort(ci)
    best = D[ri, ci][order]
    D[ri, ci] = np.inf
    return ri[order], best, D.min(0)[ci[order]]


def load_linked(subject, stim_set, table):
    """Read one set 1 or set 2 session and link its units to the preprint table.

    Returns trials (all rows, with `cat` the analysis category or None), the
    binned counts of the linked units over all trials, the per-unit frame
    (dandiset id, table row, link distance, SI under readings S(a) to S(c)),
    the SI of the table's own units by unit number (the criterion's link), and
    the file metadata.
    """
    trials, ids, trains, meta = read_session(subject)
    if stim_set == 1:
        trials["cat"] = trials.stim_cat.map(SET1_CATS)
        base, triad, tcols = SET1_BASE, TRIAD, SET1_TABLE
    else:
        c = trials.stim_cat.where(trials.stim_type == "EXP2_3")
        trials["cat"] = c.map(SET2_CATS)
        trials["side_sil"] = trials.stim_name.str.endswith("_sil") & (c == "body")
        base, triad, tcols = SET2_BASE, SET2_TRIAD, SET2_TABLE
    use = trials.cat.notna().to_numpy()
    counts_all = binned(trains, trials.start_time.to_numpy())
    r = rate(counts_all[:, use], 0, 1.08)
    cats = trials.cat[use].to_numpy()
    si = {rd: si_set(r, cats, base, triad, rd) for rd in "abc"}
    date = table_date(meta)
    tab = table[table.date == date].reset_index(drop=True)
    # the criterion's link: table unit number read as the dandiset unit id
    by_number = pd.DataFrame({"unit": tab.unit})
    pos = {int(u): i for i, u in enumerate(ids)}
    by_number["found"] = tab.unit.map(lambda u: u in pos)
    by_number["si_dandi"] = [si["a"]["front_wasp"].iloc[pos[u]] if u in pos else np.nan for u in tab.unit]
    by_number["si_table"] = tab[tcols["front_wasp"]].to_numpy()
    # fingerprint link
    row, dist, second = match_units(si["a"], tab, tcols)
    units = tab.copy()
    units["subject"] = subject
    units["dandi_row"] = row
    units["dandi_id"] = ids[row]
    units["link_dist"] = dist
    units["second_dist"] = second
    for rd in "abc":
        for c in si[rd].columns:
            units[f"si_{rd}_{c}"] = si[rd][c].to_numpy()[row]
    counts = counts_all[row]
    del counts_all
    return {"subject": subject, "set": stim_set, "date": date, "trials": trials,
            "counts": counts, "units": units, "by_number": by_number, "meta": meta,
            "n_units": len(ids), "ids": ids, "si_a": si["a"], "tcols": tcols}
