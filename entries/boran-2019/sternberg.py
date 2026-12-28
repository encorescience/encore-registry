"""Loading and measures for dandiset 000574 (human MTL units, scalp EEG and iEEG, Sternberg task).

Boran, Fedele, Klaver, Hilfiker, Stieglitz, Grunwald & Sarnthein (2019), Science Advances 5,
eaav3687, doi:10.1126/sciadv.aav3687. Files are streamed from the archive at the pinned
version with remfile and h5py; nothing is written to disk.

Each NWB file holds one session of 50 trials. Only the 8 s of each trial are stored (trial
start = fixation onset, probe onset at +6 s, trial end at +8 s), so all times here are made
relative to probe onset, as in the paper ("Times are relative to probe onset"). Trial periods
are from the paper (Methods, Task): fixation [-6, -5] s, encoding [-5, -3] s, maintenance
[-3, 0] s, probe at 0 s.

Where the parameters come from:

- Regions of units: the units' `electrodes` column points at macroelectrode rows of the
  electrodes table; the microwire bundle is named by that row's label without its contact
  number (AHL, PHR, ECL, AL...). The claims file (neurons-recorded criterion, as amended after
  the question of 2026-10-30) takes the region of a unit from the tip contact of its
  electrode, where the microwires protrude: (a) its anatomical label as updated after visual
  inspection of MRI, (b) its Brainnetome label. That contact 1 is the tip is established from
  the coordinates (contact 1 is nearest the midline, checked in the notebook). The dandiset's
  `location` of a contact is the label of the G-Node deposit (doi:10.12751/g-node.d76994),
  where the four tip contacts flagged as manually entered carry the updated label, so
  `location` is reading (a); for reading (b) the units of a flagged tip contact have no
  Brainnetome label in either deposit and are left out (`gin_electrodes`, `tip_regions`).
  Hipp is hippocampus, PhG entorhinal cortex, Amyg amygdala. `region_of` gives the variant by
  electrode name: AH and PH hippocampus, EC entorhinal cortex, A amygdala (Table 1 of the
  data descriptor).
- IN/OUT: `response_type` holds 51 (IN) and 52 (OUT) on correct trials and 1 (IN) and 2 (OUT)
  on incorrect ones. The meaning is read from the data: with `solution`, every correct trial
  has 51 when the probe was in the set, and every incorrect trial has 1 when it was not
  (checked in the notebook). The codes are not described in the files.
- Spike times are sorted on loading; some units store them unsorted (counted in the notebook).
- Hippocampal iEEG: one bipolar signal per hippocampal macroelectrode from its two deepest
  deposited contacts, contact 1 minus contact 2 (3 for subject 8's AHL, whose contact 2 is not
  deposited; Methods, Recording setup, "Only one bipolar signal from a
  pair involving the deepest contacts of each macroelectrode"). That contact 1 is the deepest
  is an assumption from the coordinates (contact 1 is nearest the midline, checked in the
  notebook). Which macroelectrodes are hippocampal has readings, by electrode name and by the
  label of contact 1 (`CHANNEL_SETS`).
- Multitaper spectra: +/- 2 Hz smoothing with seven tapers on 2-s epochs (Methods, Frequency
  spectra). FieldTrip's mtmfft takes tapers = 2 * T * W - 1 = 7 for T = 2 s and W = 2 Hz, so
  DPSS with NW = 4 and K = 7; the frequency resolution is 0.5 Hz.
- PLV: Methods equation 3. How the tapers enter is not stated. `plv` follows FieldTrip (cited
  by the Methods for the spectra and the PLV): the cross-spectrum of each trial is averaged
  over tapers, then normalized and averaged over trials (assumption, the toolbox's standard
  path). `plv_tapers`, normalizing each taper on its own, is a variant, run for every PLV claim.
- Spike-field coherence: P-hat-2 of Vinck et al. (2012), FieldTrip's ppc2 (`ppc`), P-hat-1 as a
  variant. A spike whose window leaves the stored trial is left out at that frequency alone.
- dPCA: rates smoothed with a kernel renormalized at the edges of the stored trial
  (`smooth_rates`), the kernel's width read four ways (`DPCA_KERNELS`), and the toolbox's
  cross-validated regularization (`cv_lambda`).
- Units of the G-Node files (`gin_units`) are counted for the sessions the dandiset holds none for.
"""

from __future__ import annotations

import re
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy.signal.windows import dpss

DANDISET_ID = "000574"
DANDISET_VERSION = "0.250815.1108"
API = "https://api.dandiarchive.org/api"

FIX = (-6.0, -5.0)
ENC = (-5.0, -3.0)
MAINT = (-3.0, 0.0)
LAST2 = (-2.0, 0.0)          # last 2 s of maintenance (Methods, Frequency spectra)
PROBE_OFFSET = 6.0           # probe onset relative to trial start (Methods, Task)
IN_CODES = ("51", "1")    # IN on correct trials 51, on incorrect trials 1 (read from the data)


def assets():
    """Asset paths and ids of the pinned version, sorted by path."""
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=200"
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    rows = [(a["path"], a["asset_id"], a["size"]) for a in r.json()["results"]]
    return pd.DataFrame(rows, columns=["path", "asset_id", "size"]).sort_values("path").reset_index(drop=True)


def s3_url(asset_id):
    """The asset's S3 address (from its metadata); reading it directly avoids a redirect on
    every range request, which halves streaming time."""
    r = requests.get(f"{API}/assets/{asset_id}/", timeout=60)
    r.raise_for_status()
    return [u for u in r.json()["contentUrl"] if "amazonaws" in u][0]


def open_asset(asset_id):
    return h5py.File(remfile.File(s3_url(asset_id)), "r")


def _str(a):
    return np.array([x.decode() if isinstance(x, bytes) else x for x in a], dtype=object)


def _scalar(x):
    x = x[()]
    return x.decode() if isinstance(x, bytes) else x


def region_of(bundle):
    if bundle.startswith(("AH", "PH")):
        return "hippocampus"
    if bundle.startswith("EC"):
        return "entorhinal"
    if bundle.startswith("A"):
        return "amygdala"
    return "other"


ATLAS_REGION = {"Hipp": "hippocampus", "PhG": "entorhinal", "Amyg": "amygdala"}

# The G-Node deposit the data descriptor names (Data Records), pinned at a commit. Its NIX
# files hold, per contact, the anatomical label (the source of the dandiset's `location`) and
# a flag `iEEG_Electrode_Manual_Entry` marking labels entered by hand ("Anatomical label
# updated after visual inspection of MRI", data descriptor, Data Records). The server does not
# serve byte ranges, so a whole file is read into memory; the smallest session of each subject
# is used, since the electrodes of a subject are the same in all its sessions.
# The server answers 404 for any path that names a commit (seen 2026-12-27), so the files are
# read from `master`, after a check that `master` is still at the pinned commit (_gin_check).
GIN_REPO = "https://gin.g-node.org/USZ_NCH/Human_MTL_units_scalp_EEG_and_iEEG_verbal_WM"
GIN_COMMIT = "0b27b34ecd0da217e4403bdd080b4a0d78f155fd"
GIN = GIN_REPO + "/raw/master/data_nix/"
GIN_SESSIONS = {1: 4, 2: 7, 3: 3, 4: 2, 5: 3, 6: 7, 7: 4, 8: 5, 9: 2}


def _gin_request(method, url, timeout):
    """A request to the G-Node server, retried on server errors (it returns 500 now and then)."""
    import time
    for attempt in range(5):
        r = requests.request(method, url, timeout=timeout, allow_redirects=True)
        if r.status_code < 500:
            break
        time.sleep(10 * (attempt + 1))
    r.raise_for_status()
    return r


def _gin_check():
    """Stop unless the deposit's `master` is at the pinned commit, read from the repository's list of refs."""
    r = _gin_request("GET", GIN_REPO + "/info/refs?service=git-upload-pack", 60)
    found = re.search(r"([0-9a-f]{40}) refs/heads/master\b", r.text)
    if not found or found.group(1) != GIN_COMMIT:
        raise RuntimeError(f"the G-Node deposit is at {found.group(1) if found else 'an unknown commit'}, "
                           f"not at {GIN_COMMIT}")


def _gin_subject(s):
    import io
    sizes = {}
    for k in range(1, GIN_SESSIONS[s] + 1):
        r = _gin_request("HEAD", GIN + f"Data_Subject_{s:02d}_Session_{k:02d}.h5", 60)
        sizes[k] = int(r.headers["content-length"])
    k = min(sizes, key=sizes.get)
    r = _gin_request("GET", GIN + f"Data_Subject_{s:02d}_Session_{k:02d}.h5", 1800)
    with h5py.File(io.BytesIO(r.content), "r") as f:
        da = f[f"data/Data_Subject_{s:02d}_Session_{k:02d}/data_arrays"]
        me = da["iEEG_Electrode_Manual_Entry"]
        names = list(_str(me["dimensions/1/labels"][:]))
        manual = me["data"][:, 0].astype(bool)
        mp = da["iEEG_Electrode_Map/sources"]
        label_of = {}
        for g in mp.values():
            sub = [g["sources"][x].attrs["name"] for x in g["sources"]]
            sub = [x.decode() if isinstance(x, bytes) else x for x in sub]
            name = [x for x in sub if x in names][0]
            label_of[name] = [x for x in sub if x != name][0]
        mni = da["iEEG_Electrode_MNI_Coordinates/data"][:]
    return pd.DataFrame({"subject": f"{s:02d}", "session_read": f"{k:02d}", "label": [n[1:] for n in names],
                         "gin_location": [label_of[n] for n in names], "manual_entry": manual,
                         "mni_x": mni[:, 0], "mni_y": mni[:, 1], "mni_z": mni[:, 2]})


def gin_electrodes(workers=3):
    """Contacts of the G-Node deposit, one row per subject and contact: the contact label
    without the deposit's leading "m", the anatomical label, the manual-entry flag and the MNI
    coordinates."""
    _gin_check()
    with ThreadPoolExecutor(workers) as ex:
        return pd.concat(ex.map(_gin_subject, sorted(GIN_SESSIONS)), ignore_index=True)


def _gin_units(sk):
    import io
    s, k = sk
    r = _gin_request("GET", GIN + f"Data_Subject_{s:02d}_Session_{k:02d}.h5", 1800)
    with h5py.File(io.BytesIO(r.content), "r") as f:
        names = {re.sub(r"_Trial_\d+$", "", n) for n in f[f"data/Data_Subject_{s:02d}_Session_{k:02d}/data_arrays"]
                 if n.startswith("Spike_Times_Unit_")}
    return [{"subject": f"{s:02d}", "session": f"{k:02d}", "unit": n, "bundle": re.search(r"_u([A-Z]+)_\d+$", n).group(1)}
            for n in sorted(names)]


def gin_units(sessions, workers=4):
    """Sorted units the G-Node deposit holds for the given (subject, session) pairs, one row per
    unit with its microwire bundle (arrays named Spike_Times_Unit_<unit>_u<bundle>_<wire>_Trial_<trial>)."""
    _gin_check()
    with ThreadPoolExecutor(workers) as ex:
        rows = [r for rs in ex.map(_gin_units, sessions) for r in rs]
    return pd.DataFrame(rows, columns=["subject", "session", "unit", "bundle"])


def tip_regions(subject, bundle, location_of, manual_tips):
    """Region of a unit on `bundle` under readings (a) and (b) of the claims file: the label of
    the bundle's contact 1 (`location_of`, label -> dandiset location), and the same with the
    manually entered tip contacts (`manual_tips`, a set of (subject, label)) left out."""
    loc1 = location_of.get(bundle + "1", "?").split(",")[0]
    a = ATLAS_REGION.get(loc1, "other")
    b = "no Brainnetome label" if (subject, bundle + "1") in manual_tips else a
    return a, b, loc1


def load_session(path, asset_id):
    """Trials, trial stages, electrodes and units of one session (tables and spike times only)."""
    with open_asset(asset_id) as f:
        tr = f["intervals/trials"]
        trials = pd.DataFrame({
            "start": tr["start_time"][:], "stop": tr["stop_time"][:],
            "set_size": tr["set_size"][:], "solution": tr["solution"][:].astype(bool),
            "artifact": tr["artifact"][:].astype(bool), "response": _str(tr["response_type"][:]),
            "response_time": tr["response_time"][:], "correct_raw": tr["correct"][:],
            "probe_letter": _str(tr["probe_letter"][:]),
        })
        if "ttl_stage" in f["intervals"]:
            st = f["intervals/ttl_stage"]
            tags_idx = st["tags_index"][:]
            tags = _str(st["tags"][:])
            starts = np.concatenate([[0], tags_idx[:-1]])
            stages = pd.DataFrame({"start": st["start_time"][:], "stop": st["stop_time"][:],
                                   "trial": st["trial_number"][:],
                                   "tag": [",".join(tags[a:b]) for a, b in zip(starts, tags_idx)]})
        else:
            stages = pd.DataFrame(columns=["start", "stop", "trial", "tag"])
        el = f["general/extracellular_ephys/electrodes"]
        elec = pd.DataFrame({c: el[c][:] for c in ["x", "y", "z", "is_inside_soz"]})
        for c in ["label", "group_name", "location"]:
            elec[c] = _str(el[c][:])
        has_units = "units" in f
        if has_units:
            u = f["units"]
            sidx = u["spike_times_index"][:]
            spikes = u["spike_times"][:]
            eidx = u["electrodes_index"][:]
            uel = u["electrodes"][:]
            wm = u["waveform_mean"][:]
            wsd = u["waveform_sd"][:]
            obs = u["obs_intervals"][:]
            oidx = u["obs_intervals_index"][:]
        meta = {k: _scalar(f[p]) for k, p in [("subject", "general/subject/subject_id"),
                                               ("description", "general/subject/description"),
                                               ("start_time", "session_start_time"),
                                               ("identifier", "identifier")]}
        shapes = {k: f[f"acquisition/ecephys.{k}/data"].shape for k in ["eeg", "ieeg", "lfp"]}
    stage_probe = stages[stages.tag == "Probe"].groupby("trial")["start"].min()
    trials["probe"] = trials["start"] + PROBE_OFFSET
    trials["stage_probe"] = stage_probe.reindex(np.arange(len(trials))).to_numpy()
    trials["rt"] = trials["response_time"] - trials["probe"]
    trials["correct"] = trials["correct_raw"] == 1
    trials["is_in"] = trials["response"].isin(IN_CODES)
    units = []
    if not has_units:
        sidx = []
    else:
        sb = np.concatenate([[0], sidx])
        ob = np.concatenate([[0], oidx])
        eb = np.concatenate([[0], eidx])
    for i in range(len(sidx)):
        rows = uel[eb[i]:eb[i + 1]]
        label = elec.label[rows[0]]
        bundle = re.sub(r"\d+$", "", label)
        units.append({"unit": i, "electrode_row": int(rows[0]), "label": label, "bundle": bundle,
                      "region": region_of(bundle), "spikes": np.sort(spikes[sb[i]:sb[i + 1]]),
                      "sorted_in_file": bool(np.all(np.diff(spikes[sb[i]:sb[i + 1]]) >= 0)),
                      "obs": obs[ob[i]:ob[i + 1]], "waveform_mean": wm[i], "waveform_sd": wsd[i]})
    sub = path.split("/")[0].replace("sub-", "")
    ses = path.split("_ses-")[1].split(".")[0]
    return {"path": path, "asset_id": asset_id, "subject": sub, "session": ses, "meta": meta,
            "trials": trials, "stages": stages, "electrodes": elec, "units": units, "shapes": shapes}


def load_all(table, workers=12):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda r: load_session(r.path, r.asset_id), table.itertuples()))


def lfp_trial_starts(asset_id):
    """Timestamp of the first sample of each 8 s block of the microwire LFP, and the number of samples."""
    with open_asset(asset_id) as f:
        ts = f["acquisition/ecephys.lfp/timestamps"]
        n_s = int(8 * LFP_FS)
        return np.array([ts[k * n_s] for k in range(ts.shape[0] // n_s)]), ts.shape[0]


def aligned_spikes(spk, probes, lo=-6.0, hi=2.0):
    """Spike times of one unit relative to each trial's probe onset, a list over trials."""
    out = []
    for p in probes:
        a, b = np.searchsorted(spk, [p + lo, p + hi])
        out.append(spk[a:b] - p)
    return out


def count_in(aligned, window):
    lo, hi = window
    return np.array([np.sum((s >= lo) & (s < hi)) for s in aligned], dtype=float)


def rate_in(aligned, window):
    return count_in(aligned, window) / (window[1] - window[0])


def binned(aligned, edges):
    return np.array([np.histogram(s, edges)[0] for s in aligned], dtype=float)


# ---- statistics -------------------------------------------------------------------------

def perm_t(a, b, n_perm=2000, paired=False, rng=None):
    """Permutation t test as in EEGLAB statcond (Methods, Statistics: values of the two
    distributions mixed 2000 times). Paired: signs of the differences flipped. Returns
    (t, two-sided P), P = (exceedances + 1) / (n_perm + 1)."""
    rng = rng if rng is not None else np.random.default_rng(0)
    a = np.asarray(a, float)
    b = np.asarray(b, float)
    if paired:
        d = a - b
        def tstat(x):
            s = x.std(axis=-1, ddof=1)
            with np.errstate(divide="ignore", invalid="ignore"):
                return np.where(s > 0, x.mean(axis=-1) / (s / np.sqrt(x.shape[-1])), 0.0)
        t0 = tstat(d)
        signs = rng.choice([-1.0, 1.0], size=(n_perm, d.size))
        tn = tstat(signs * d)
    else:
        x = np.concatenate([a, b])
        na = a.size
        def tstat2(xa, xb):
            va = xa.var(axis=-1, ddof=1)
            vb = xb.var(axis=-1, ddof=1)
            se = np.sqrt(va / xa.shape[-1] + vb / xb.shape[-1])
            with np.errstate(divide="ignore", invalid="ignore"):
                return np.where(se > 0, (xa.mean(axis=-1) - xb.mean(axis=-1)) / se, 0.0)
        t0 = tstat2(a, b)
        perms = np.argsort(rng.random((n_perm, x.size)), axis=1)
        xp = x[perms]
        tn = tstat2(xp[:, :na], xp[:, na:])
    p = (np.sum(np.abs(tn) >= abs(t0)) + 1) / (n_perm + 1)
    return float(t0), float(p)


# ---- spectra and PLV ---------------------------------------------------------------------

def mt_fourier(x, fs, nw=4.0, k=7):
    """Multitaper Fourier coefficients of epochs x (... x samples): tapers x ... x freqs.
    Each epoch is demeaned first (as FieldTrip does by default for mtmfft with demean)."""
    x = np.asarray(x, float)
    x = x - x.mean(axis=-1, keepdims=True)
    n = x.shape[-1]
    tap = dpss(n, nw, k)
    tap = tap.reshape((k,) + (1,) * (x.ndim - 1) + (n,))
    F = np.fft.rfft(tap * x[None], axis=-1)
    freqs = np.fft.rfftfreq(n, 1 / fs)
    return F, freqs


def mt_power(x, fs):
    F, f = mt_fourier(x, fs)
    return (np.abs(F) ** 2).mean(axis=0), f   # epochs x freqs


def plv(Fi, Fj):
    """PLV (Methods eq. 3) from multitaper coefficients (tapers x epochs x ... x freqs). The
    cross-spectrum of each epoch is averaged over tapers, normalized, and averaged over epochs,
    as FieldTrip's ft_connectivityanalysis does with method 'plv' on mtmfft output (the
    toolbox the Methods cite; the cross-spectra per trial are taper averages)."""
    c = (Fi * np.conj(Fj)).mean(axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        c = c / np.abs(c)
    return np.abs(np.nanmean(c, axis=0))


def plv_tapers(Fi, Fj):
    """Variant: each taper's cross-spectrum normalized on its own, averaged over tapers and epochs."""
    c = Fi * np.conj(Fj)
    with np.errstate(divide="ignore", invalid="ignore"):
        c = c / np.abs(c)
    return np.abs(np.nanmean(c, axis=(0, 1)))


# ---- vectorized permutation tests --------------------------------------------------------
# For a permutation test whose relabelings keep the pooled values (sign flips of paired
# differences, or reassigning pooled values to two groups), the permutation distribution of a
# relabeled data set is the same as that of the original. So the reference distribution is
# computed once per unit and reused for the relabeled ("scrambled") repetitions of a selection.

def t_paired_rows(Dm):
    """Paired t of each row of Dm (rows = sets of differences)."""
    n = Dm.shape[-1]
    m = Dm.mean(-1)
    v = Dm.var(-1, ddof=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(v > 0, m / np.sqrt(v / n), 0.0)


def t_groups(X, G):
    """Unequal-variance t of group A (G True) against B for each row of the masks G (P x N),
    for every column of X (N x K). Returns P x K."""
    G = G.astype(float)
    na = G.sum(1, keepdims=True)
    nb = X.shape[0] - na
    s1 = G @ X
    q1 = G @ (X ** 2)
    S1, Q1 = X.sum(0), (X ** 2).sum(0)
    ma, mb = s1 / na, (S1 - s1) / nb
    va = (q1 - na * ma ** 2) / (na - 1)
    vb = ((Q1 - q1) - nb * mb ** 2) / (nb - 1)
    se = np.sqrt(np.clip(va, 0, None) / na + np.clip(vb, 0, None) / nb)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(se > 0, (ma - mb) / se, 0.0)


def random_masks(n_a, n, n_perm, rng):
    """n_perm random boolean masks with n_a of n entries True."""
    r = rng.random((n_perm, n))
    idx = np.argsort(r, axis=1)[:, :n_a]
    G = np.zeros((n_perm, n), bool)
    np.put_along_axis(G, idx, True, axis=1)
    return G


def perm_p(t_obs, t_ref):
    """Two-sided permutation P of each observed t against the reference |t| values."""
    t_ref = np.sort(np.abs(np.asarray(t_ref)))
    k = len(t_ref) - np.searchsorted(t_ref, np.abs(np.asarray(t_obs)) - 1e-12, side="left")
    return (k + 1) / (len(t_ref) + 1)


def cluster_masses(Tm, thr):
    """Masses (sum of t) of positive and negative supra-threshold runs in each row of Tm (P x K).
    Returns (max |mass| per row, list of (start, stop, mass) for row 0)."""
    P, K = Tm.shape
    out = np.maximum(cluster_max(Tm, thr, 1), cluster_max(Tm, thr, -1))
    row0 = []
    for sign in (1, -1):
        sup = sign * Tm[0] > thr
        i = 0
        while i < K:
            if sup[i]:
                j = i
                while j < K and sup[j]:
                    j += 1
                row0.append((i, j, float(Tm[0, i:j].sum())))
                i = j
            else:
                i += 1
    return out, row0


def cluster_max(Tm, thr, sign=1):
    """Largest mass of runs with sign * t > thr in each row of Tm (P x K); 0 when none."""
    P, K = Tm.shape
    sup = sign * Tm > thr
    start = sup & ~np.concatenate([np.zeros((P, 1), bool), sup[:, :-1]], 1)
    rid = np.cumsum(start, 1) * sup
    flat = (np.arange(P)[:, None] * (K + 1) + rid)[sup]
    mass = np.bincount(flat, weights=(sign * Tm)[sup], minlength=P * (K + 1)).reshape(P, K + 1)
    return mass[:, 1:].max(1)


def cluster_test(X, g, n_perm, rng, alpha=0.05, sign=1, extra=None):
    """Cluster-based permutation test (Maris & Oostenveld 2007, as in FieldTrip; Methods,
    Statistics): runs of points with two-sided t beyond the threshold at alpha, cluster mass =
    sum of t, null of the maximal |cluster mass| over label permutations. Group g (True)
    against the rest; rows of X are trials. Returns the P of the largest cluster in direction
    `sign` (1.0 when there is none) and, if `extra` masks (relabelings) are given, the P of each
    of them against the same null."""
    from scipy import stats as _st
    n = len(g)
    thr = _st.t.ppf(1 - alpha / 2, n - 2)
    G = random_masks(int(g.sum()), n, n_perm, rng)
    Tn = t_groups(X, G)
    null = np.sort(np.maximum(cluster_max(Tn, thr, 1), cluster_max(Tn, thr, -1)))

    def pval(m):
        k = len(null) - np.searchsorted(null, m - 1e-12, side="left")
        return np.where(m > 0, (k + 1) / (len(null) + 1), 1.0)

    T0 = t_groups(X, g[None, :])
    p0 = float(pval(cluster_max(T0, thr, sign))[0])
    if extra is None:
        return p0
    Te = t_groups(X, extra)
    return p0, pval(cluster_max(Te, thr, sign))


# ---- scalp EEG and hippocampal iEEG ------------------------------------------------------

EEG_FS = 200.0      # deposited sampling rate (checked in the notebook)
IEEG_FS = 2000.0


def _load_signals(args):
    from scipy.signal import decimate
    path, asset_id = args
    with open_asset(asset_id) as f:
        el = f["general/extracellular_ephys/electrodes"]
        labels = _str(el["label"][:])
        soz = el["is_inside_soz"][:].astype(bool)
        xyz = np.stack([el["x"][:], el["y"][:], el["z"][:]], 1)
        e = f["acquisition/ecephys.eeg"]
        erows = e["electrodes"][:]
        eeg = e["data"][:].astype(np.float32)
        ets = e["timestamps"][:]
        ie = f["acquisition/ecephys.ieeg"]
        irows = ie["electrodes"][:]
        ilab = labels[irows]
        loc = dict(zip(labels, _str(el["location"][:])))
        chans, seconds, by_name, by_label, cols = [], [], [], [], []
        for b in sorted({re.sub(r"\d+$", "", l) for l in ilab}):
            named = bool(re.match(r"^(AH|PH)[LR]$", b))
            tip = loc.get(b + "1", "?").split(",")[0] == "Hipp"
            others = sorted(int(l[len(b):]) for l in ilab if re.fullmatch(re.escape(b) + r"\d+", l) and l != b + "1")
            if not (named or tip) or b + "1" not in ilab or not others:
                continue
            chans.append(b)
            seconds.append(others[0])
            by_name.append(named)
            by_label.append(tip)
            cols += [int(np.where(ilab == b + "1")[0][0]), int(np.where(ilab == f"{b}{others[0]}")[0][0])]
        raw = np.stack([ie["data"][:, c] for c in cols], 1) if cols else np.zeros((ie["data"].shape[0], 0))
        its = ie["timestamps"][:]
        tr = f["intervals/trials"]
        starts = tr["start_time"][:]
    n_tr = len(starts)
    ne, ni = int(8 * EEG_FS), int(8 * IEEG_FS)
    eeg_ep = eeg.reshape(n_tr, ne, -1).transpose(0, 2, 1)
    bip = raw[:, 0::2] - raw[:, 1::2]
    bip_ep = bip.reshape(n_tr, ni, -1).transpose(0, 2, 1)
    bip_ep = decimate(bip_ep, 10, axis=-1, zero_phase=True).astype(np.float32) if bip.shape[1] else np.zeros((n_tr, 0, ne), np.float32)
    lab_rows = {l: i for i, l in enumerate(labels)}
    pairs = [(lab_rows[c + "1"], lab_rows[f"{c}{k}"]) for c, k in zip(chans, seconds)]
    meta = {"eeg_labels": list(labels[erows]), "hipp_channels": chans, "hipp_second": seconds,
            "hipp_by_name": by_name, "hipp_by_label": by_label,
            "flat": (np.ptp(eeg_ep, axis=2) == 0).all(1) | (np.ptp(bip_ep, axis=2) == 0).all(1),
            "hipp_soz": [bool(soz[i] or soz[j]) for i, j in pairs],
            "hipp_xyz1": [xyz[i] for i, j in pairs],
            "hipp_xyz12": [(xyz[i] + xyz[j]) / 2 for i, j in pairs],
            "eeg_start_err": float(np.max(np.abs(ets[::ne] - starts))),
            "ieeg_start_err": float(np.max(np.abs(its[::ni] - starts))),
            "eeg_dt": float(np.median(np.diff(ets[:ne]))), "ieeg_dt": float(np.median(np.diff(its[:ni])))}
    return path, eeg_ep, bip_ep, meta


def load_signals(table, workers=16):
    """Scalp EEG (trials x channels x 1600 samples at 200 Hz) and hippocampal bipolar iEEG
    (contact 1 minus the next deposited contact, decimated to 200 Hz with a zero-phase filter)
    of every session, from -6 to +2 s around probe onset. Channels are the macroelectrodes named
    AH or PH (`hipp_by_name`) and those whose contact 1 is labelled hippocampus
    (`hipp_by_label`); `channel_set` picks a reading. `flat` marks trials whose EEG or iEEG is
    constant in every channel (nothing recorded). Read in parallel processes (h5py
    serializes threads)."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        out = list(ex.map(_load_signals, [(r.path, r.asset_id) for r in table.itertuples()]))
    return {p: {"eeg": e, "ieeg": i, **m} for p, e, i, m in out}


# Which macroelectrodes are hippocampal. The Results say "We included the electrode contacts that
# targeted the hippocampus" (Cortico-hippocampal low-frequency coupling, paragraph 1), which is the
# implantation target, the electrode name; the Methods assign contacts to regions by their atlas
# label (Depth electrode localization). Contact 2 of subject 8's AHL is not deposited, so its
# deepest deposited pair is contacts 1 and 3.
CHANNEL_SETS = {"name": "named AH or PH, contacts 1 and 2",
                "name+": "named AH or PH, with subject 8 AHL from contacts 1 and 3",
                "label": "contact 1 labelled hippocampus, with subject 8 AHL from contacts 1 and 3"}


def channel_set(meta, reading):
    """Indices of the hippocampal channels of one session or subject under a reading of CHANNEL_SETS."""
    return [i for i, (n, l, k) in enumerate(zip(meta["hipp_by_name"], meta["hipp_by_label"], meta["hipp_second"]))
            if (l if reading == "label" else n and (k == 2 or reading == "name+"))]


# The PLV depends on a pair of channels only through one unit vector per trial and frequency
# (taper-averaged cross-spectrum, normalized: `per_taper` False, as in `plv`) or through the mean over
# tapers of one unit vector per taper (`per_taper` True, as in `plv_tapers`). The two functions
# below work on those vectors, which makes the permutation tests of the Methods fast.

def pair_vectors(Fi, Fe, per_taper=False):
    """Vectors v (trials x freqs) of a pair from coefficients (tapers x trials x freqs), with
    PLV = |mean of v over trials|."""
    if per_taper:
        return (Fi / np.abs(Fi) * np.conj(Fe / np.abs(Fe))).mean(0)
    c = (Fi * np.conj(Fe)).mean(0)
    return c / np.abs(c)


def cross_vectors(Fi, Fe, per_taper=False):
    """The same for every trial of channel i with every trial of channel j (trials x trials x
    freqs): entry [n, perm[n]] gives the PLV with the trials of j permuted."""
    if per_taper:
        Fi, Fe = Fi / np.abs(Fi), Fe / np.abs(Fe)
    c = np.einsum("knf,kmf->nmf", Fi, np.conj(Fe), optimize=True) / Fi.shape[0]
    return c if per_taper else c / np.abs(c)


def plv_surrogates(C, perms):
    """PLVs (perms x freqs) with the trials of the second channel permuted, from `cross_vectors`."""
    n = C.shape[0]
    return np.abs(C[np.arange(n)[None], perms].mean(1))


def plv_difference(va, vb, rng, n_perm=200, extra=0):
    """PLV(a) - PLV(b) from `pair_vectors` and the 95th percentile of `n_perm` differences with the
    epochs randomly assigned to the two conditions (Methods, Phase-locking value). With `extra`,
    also that many further differences under random assignment (for the test's false-positive rate)."""
    v = np.concatenate([va, vb])
    na, n = len(va), len(va) + len(vb)
    G = random_masks(na, n, n_perm + extra, rng).astype(float)
    null = np.abs(G @ v) / na - np.abs((1 - G) @ v) / (n - na)
    d = np.abs(va.mean(0)) - np.abs(vb.mean(0))
    return d, np.percentile(null[:n_perm], 95, axis=0), null[n_perm:]


# ---- pseudopopulation decoding (Methods, Neural decoding of firing rates) -----------------
# A support vector machine (linear kernel, C = 1, the NDT toolbox's libsvm default) trained and
# tested at each time step on pseudopopulations: in each resampling run, for each neuron, a
# number of trials per class is drawn at random and spread over the cross-validation splits
# (one trial per class per split, NDT's default), features are z-scored with the training
# mean and SD (NDT's zscore_normalize_FP), and the accuracy is averaged over the splits. The
# null runs scramble the labels of each neuron's trials before drawing.

_DEC = {}


def _decode_chunk(args):
    from sklearn.svm import SVC
    seed, n_runs, n_splits, per_class, scramble, zscore = args
    rng = np.random.default_rng(seed)
    feats, labels = _DEC["feats"], _DEC["labels"]     # per neuron: trials x times, trials
    n_t = feats[0].shape[1]
    classes = (0, 1)
    out = np.zeros((n_runs, n_t))
    for r in range(n_runs):
        # draw trials: for each class, per_class[c] trials per neuron, assigned to splits in turn
        Xc = {c: np.zeros((per_class[c], len(feats), n_t)) for c in classes}
        for j, (F, y) in enumerate(zip(feats, labels)):
            yy = rng.permutation(y) if scramble else y
            for c in classes:
                idx = np.flatnonzero(yy == c)
                pick = rng.choice(idx, per_class[c], replace=False)
                Xc[c][:, j, :] = F[pick]
        split_of = {c: np.arange(per_class[c]) % n_splits for c in classes}
        acc = np.zeros(n_t)
        for t in range(n_t):
            a_t = []
            for s in range(n_splits):
                tr = [Xc[c][split_of[c] != s, :, t] for c in classes]
                te = [Xc[c][split_of[c] == s, :, t] for c in classes]
                Xtr = np.concatenate(tr)
                ytr = np.concatenate([np.full(len(x), c) for c, x in zip(classes, tr)])
                Xte = np.concatenate(te)
                yte = np.concatenate([np.full(len(x), c) for c, x in zip(classes, te)])
                if zscore:
                    mu, sd = Xtr.mean(0), Xtr.std(0)
                    sd[sd == 0] = 1.0
                    Xtr, Xte = (Xtr - mu) / sd, (Xte - mu) / sd
                clf = SVC(kernel="linear", C=1.0).fit(Xtr, ytr)
                a_t.append(np.mean(clf.predict(Xte) == yte))
            acc[t] = np.mean(a_t)
        out[r] = acc
    return out


def decode(feats, labels, n_splits, n_runs, rng, scramble=False, zscore=True, per_class=None, workers=4):
    """Accuracy (runs x time steps). feats: list over neurons of trials x time-step features;
    labels: list over neurons of 0/1 class labels per trial. per_class: trials drawn per class
    (default n_splits each, balanced)."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    per_class = per_class or {0: n_splits, 1: n_splits}
    _DEC["feats"], _DEC["labels"] = feats, labels
    chunks = np.array_split(np.arange(n_runs), workers)
    seeds = rng.integers(0, 2 ** 31, len(chunks))
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        res = list(ex.map(_decode_chunk, [(int(s), len(c), n_splits, per_class, scramble, zscore)
                                          for s, c in zip(seeds, chunks) if len(c)]))
    return np.concatenate(res)


# ---- dPCA (Kobak et al. 2016; Methods, dPCA of firing rates) -----------------------------

def smooth_rates(counts, bin_s, sd_s, half_s):
    """Rates (Hz) of spike counts (trials x bins) smoothed with a Gaussian of SD `sd_s` cut at
    +/- `half_s`. The kernel is renormalized over the bins inside the stored trial, so a constant
    rate stays constant at the trial's edges (a plain convolution pads with zeros and halves it)."""
    from scipy.ndimage import convolve1d
    h = int(round(half_s / bin_s))
    k = np.exp(-0.5 * (np.arange(-h, h + 1) * bin_s / sd_s) ** 2)
    x = convolve1d(np.asarray(counts, float), k, axis=1, mode="constant")
    w = convolve1d(np.ones((1, counts.shape[1])), k, axis=1, mode="constant")
    return x / w / bin_s


# "smoothed the rates in a window of 1000 ms with a Gaussian kernel" (Methods, dPCA of firing
# rates) does not give the kernel's width. Readings, as (SD, half width) in s: the window as +/- 3 SD;
# the window as MATLAB's smoothdata and gausswin take it (SD a fifth of the window; the toolboxes the
# Methods name are MATLAB ones); a quarter; and 1000 ms as the full width at half maximum.
DPCA_KERNELS = {"SD 167 ms": (1 / 6, 0.5), "SD 200 ms": (0.2, 0.5), "SD 250 ms": (0.25, 0.5),
                "FWHM 1000 ms": (1 / 2.3548, 3 / 2.3548)}


def _svd(M):
    """Thin SVD; falls back to LAPACK gesvd when gesdd does not converge (subsamples drawn with
    replacement repeat rows, which gesdd sometimes fails on)."""
    try:
        return np.linalg.svd(M, full_matrices=False)
    except np.linalg.LinAlgError:
        from scipy.linalg import svd
        return svd(M, full_matrices=False, lapack_driver="gesvd")


def dpca(X, n_comp=15, lam=0.0, per_marg=None):
    """dPCA of trial-averaged data X (neurons x set sizes x times) with a time marginalization
    and a set-size marginalization (set size plus its interaction with time). For each
    marginalization the reduced-rank regression of Kobak et al. (2016): B = X_phi X' (X X' +
    mu I)^-1 with mu = (lam ||X||)^2 (lam = 0 uses the pseudo-inverse), decoder and encoder
    from the SVD of B X. Returns components ordered by explained variance: a list of dicts
    with marginalization, decoder (neurons), encoder, and explained variance (% of the total)."""
    N, Sn, Tn = X.shape
    Xc = X - X.mean(axis=(1, 2), keepdims=True)
    Xf = Xc.reshape(N, -1)
    Xt = np.broadcast_to(Xc.mean(1, keepdims=True), Xc.shape).reshape(N, -1)
    margs = {"time": Xt, "set size": Xf - Xt}
    total = np.sum(Xf ** 2)
    # X X' + mu I through the thin SVD of X: B = X_phi V S / (S^2 + mu) U' (mu = 0 is the
    # pseudo-inverse, singular values below 1e-10 of the largest dropped)
    # With mu > 0 the same solution comes faster from X X' (Cholesky) and the leading eigenvectors of
    # (B X)(B X)', which are the left singular vectors of B X.
    mu = (lam * np.sqrt(total)) ** 2
    k_max = min(per_marg or n_comp, N)
    if lam > 0:
        from scipy.linalg import cho_factor, cho_solve, eigh
        XXt = Xf @ Xf.T
        cf = cho_factor(XXt + mu * np.eye(N))
    else:
        U0, S0, Vt0 = _svd(Xf)
        keep = S0 > 1e-10 * S0[0]
        U0, S0, Vt0 = U0[:, keep], S0[keep], Vt0[keep]
    comps = []
    for name, Xm in margs.items():
        if lam > 0:
            B = cho_solve(cf, Xf @ Xm.T).T
            U = eigh(B @ XXt @ B.T, subset_by_index=[N - k_max, N - 1])[1][:, ::-1]
        else:
            B = ((Xm @ Vt0.T) * (S0 / S0 ** 2)) @ U0.T
            U = _svd(B @ Xf)[0]
        for k in range(min(k_max, U.shape[1])):
            enc = U[:, k]
            dec = U[:, k] @ B
            z = dec @ Xf
            # ||X - enc z||^2 = ||X||^2 - 2 enc' X z + ||enc||^2 ||z||^2
            ev = 100 * (2 * enc @ (Xf @ z) - (enc @ enc) * (z @ z)) / total
            comps.append({"marg": name, "decoder": dec, "encoder": enc, "ev": ev,
                          "z": z.reshape(Sn, Tn)})
    comps.sort(key=lambda c: -c["ev"])
    return comps[:n_comp], Xf, total


LAMBDAS = 1e-7 * 1.5 ** np.arange(26)      # the grid of the dPCA toolbox


def _cv_job(seed):
    trials, z, n_comp, lambdas = _DEC["cv"]
    rng = np.random.default_rng(seed)
    tr, te = [], []
    for ts, (m, sd) in zip(trials, z):
        a, b = [], []
        for x in ts:
            j = rng.integers(len(x))
            b.append(x[j])
            a.append((x.sum(0) - x[j]) / (len(x) - 1))
        tr.append((np.array(a) - m) / sd)
        te.append((np.array(b) - m) / sd)
    tr, te = np.array(tr), np.array(te)
    mu = tr.mean(axis=(1, 2), keepdims=True)
    T, E = tr - mu, (te - mu).reshape(len(te), -1)
    Mt = np.broadcast_to(T.mean(1, keepdims=True), T.shape).reshape(len(T), -1)
    marg = {"time": Mt, "set size": T.reshape(len(T), -1) - Mt}
    err = []
    for lam in lambdas:
        comps, _, tot = dpca(tr, 2 * n_comp, lam, per_marg=n_comp)
        e = 0.0
        for name, X in marg.items():
            F = np.array([c["encoder"] for c in comps if c["marg"] == name]).T
            W = np.array([c["decoder"] for c in comps if c["marg"] == name])
            e += np.sum((X - F @ (W @ E)) ** 2)
        err.append(e / tot)
    return err


def cv_lambda(trials, z, rng, n_rep=10, n_comp=25, lambdas=LAMBDAS, workers=4):
    """Cross-validated regularization of the dPCA toolbox (dpca_optimizeLambda; Kobak et al. 2016,
    Materials and methods, Regularization), for neurons not recorded together: one trial per neuron and set size
    is held out, dPCA is fitted to the average of the others, and lambda minimizes the error of
    reconstructing each marginalization of the training averages from the held-out trials. The
    toolbox's noise covariance term is left out. Lambda is relative to the norm of the data, so it can be
    found on thinned time points of the smoothed rates.
    trials: per neuron a list of 3 arrays (trials x times); z: per neuron (mean, SD). Returns the
    lambda, the grid and the mean error at each of its values."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    _DEC["cv"] = (trials, z, n_comp, lambdas)
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        m = np.mean(list(ex.map(_cv_job, [int(s) for s in rng.integers(0, 2 ** 31, n_rep)])), axis=0)
    return float(lambdas[np.argmin(m)]), lambdas, m


def cumulative_ev(comps, Xf, total, k):
    """Variance of the data explained jointly by the first k components (% of the total)."""
    E = np.array([c["encoder"] for c in comps[:k]]).T
    Dm = np.array([c["decoder"] for c in comps[:k]])
    R = Xf - E @ (Dm @ Xf)
    return 100 * (total - np.sum(R ** 2)) / total


DPCA_T = np.round(np.arange(-6.0, 2.0, 0.02) + 0.01, 4)      # centres of the 20 ms bins
DPCA_PERIODS = {"fixation": (-6, -5), "fixation, kernel inside": (-5.5, -5), "encoding": (-5, -3), "maintenance": (-3, 0),
                "retrieval_a": (0, 1), "retrieval_b": (0, 2)}


def dpca_rates(units, kernel, scale="a"):
    """Smoothed rates of each neuron's correct trials with their set sizes and the mean and SD of its
    z-score. units: dicts with `bins` (trials x 20 ms bins), `correct`, `set_size`. The mean is the
    fixation rate's (Methods, dPCA of firing rates); the SD (a) over trials of the fixation
    rate, (b) of the trial-averaged rate over the whole trial."""
    out = []
    for u in units:
        c = u["correct"]
        r = smooth_rates(u["bins"][c], 0.02, *DPCA_KERNELS[kernel])
        fix = u["bins"][c][:, :50].sum(1) / 1.0
        sd = fix.std(ddof=1) if scale == "a" else r.mean(0).std()
        out.append((r, u["set_size"][c], fix.mean(), sd if sd > 0 else 1.0))
    return out


def dpca_input(rates, rng=None):
    """Neurons x set sizes x times, z-scored; with `rng` the set sizes are shuffled over each neuron's trials."""
    out = []
    for r, s, m, sd in rates:
        q = s if rng is None else rng.permutation(s)
        out.append((np.array([r[q == v].mean(0) for v in (4, 6, 8)]) - m) / sd)
    return np.array(out)


def dpca_lambda(rates, rng, n_rep=10, lambdas=LAMBDAS):
    """`cv_lambda` on the rates thinned to every fifth 20 ms bin."""
    return cv_lambda([[r[s == v][:, 2::5] for v in (4, 6, 8)] for r, s, _, _ in rates], [(m, sd) for _, _, m, sd in rates],
                     rng, n_rep=n_rep, lambdas=lambdas)


def set_size_distances(Z):
    """Distance (Methods, equation 1) of each pair of set sizes (4-6, 4-8, 6-8) over time; Z set sizes x components x times."""
    return np.array([np.sqrt(((Z[i] - Z[j]) ** 2).sum(0)) for i, j in [(0, 1), (0, 2), (1, 2)]])


def separation(comps):
    """Mean maintenance distance of each pair of set sizes in the first 15 components and in the
    plane of the first two set-size components (fig. S3b: dPC2 and dPC3 are the stimulus-dependent
    ones)."""
    m = (DPCA_T >= -3) & (DPCA_T < 0)
    Z = lambda cs: np.array([[c["z"][s] for c in cs] for s in range(3)])
    plane = [c for c in comps if c["marg"] == "set size"][:2]
    return np.concatenate([set_size_distances(Z(comps[:15]))[:, m].mean(1), set_size_distances(Z(plane))[:, m].mean(1)])


def set_size_angles(c1, c2):
    """The three angles at the centroid between the maintenance means of set sizes 4, 6 and 8 in the plane of two components."""
    m = (DPCA_T >= -3) & (DPCA_T < 0)
    P = np.array([[c1["z"][s][m].mean(), c2["z"][s][m].mean()] for s in range(3)])
    a = np.sort(np.degrees(np.arctan2(*(P - P.mean(0)).T[::-1])))
    return np.sort(np.diff(np.r_[a, a[0] + 360]))


def speed_distance(comps):
    """Speed (Methods, equation 2, step 20 ms, averaged over set sizes) and distance (equation 1,
    averaged over pairs) in the first 15 components, averaged over each period."""
    Z = np.array([[c["z"][s] for c in comps[:15]] for s in range(3)])
    V = (np.sqrt((np.diff(Z, axis=2) ** 2).sum(1)) / Z.shape[1] / 0.02).mean(0)
    Dd = set_size_distances(Z).mean(0)
    out = {}
    for k, (a, b) in DPCA_PERIODS.items():
        m = (DPCA_T >= a) & (DPCA_T < b)
        out["V_" + k], out["D_" + k] = V[m[1:]].mean(), Dd[m].mean()
    return out


def _dpca_job(args):
    kind, seed, n = args
    rng = np.random.default_rng(seed)
    X, rates, lam = _DEC["dpca"]
    if kind == "shuffled":
        return [separation(dpca(dpca_input(rates, rng), 15, lam)[0]) for _ in range(n)]
    return [speed_distance(dpca(X[rng.integers(0, len(X), int(round(0.2 * len(X))))], 15, lam)[0]) for _ in range(n)]


def dpca_repeat(kind, X, rates, lam, n, rng, workers=4):
    """`kind` "shuffled": `separation` of n dPCA runs on label-shuffled trials. "subsampled":
    `speed_distance` of n runs on 20% of the neurons drawn with replacement (Methods)."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    _DEC["dpca"] = (X, rates, lam)
    size = 5 if kind == "shuffled" else 50
    jobs = [(kind, int(s), min(size, n - i * size)) for i, s in enumerate(rng.integers(0, 2 ** 31, -(-n // size)))]
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        res = [r for rs in ex.map(_dpca_job, jobs) for r in rs]
    return np.array(res) if kind == "shuffled" else pd.DataFrame(res)


# ---- spike-field coherence ---------------------------------------------------------------

LFP_FS = 32000.0
SFC_FS = 1000.0


def _load_wire(args):
    """One microwire LFP column, its bundle's deepest bipolar iEEG pair and the scalp EEG of one
    session, as trials x samples, the LFP decimated to 1 kHz with zero-phase filters. Trials for
    which the file holds no LFP are NaN."""
    from scipy.signal import decimate
    asset_id, lfp_row, bundle, scalp = args
    with open_asset(asset_id) as f:
        labels = _str(f["general/extracellular_ephys/electrodes/label"][:])
        lf = f["acquisition/ecephys.lfp"]
        col = int(np.flatnonzero(lf["electrodes"][:] == lfp_row)[0])
        x = lf["data"][:, col].astype(np.float64)
        ie = f["acquisition/ecephys.ieeg"]
        il = labels[ie["electrodes"][:]]
        c1 = np.flatnonzero(il == bundle + "1")
        nxt = sorted(int(l[len(bundle):]) for l in il if re.fullmatch(re.escape(bundle) + r"\d+", l) and l != bundle + "1")
        c2 = np.flatnonzero(il == f"{bundle}{nxt[0]}") if nxt else []     # contact 2; 3 for subject 8 AHL
        bip = (ie["data"][:, int(c1[0])] - ie["data"][:, int(c2[0])]) if len(c1) and len(c2) else None
        e = f["acquisition/ecephys.eeg"]
        el = list(labels[e["electrodes"][:]])
        eeg = e["data"][:, [el.index(scalp), el.index("A1"), el.index("A2")]] if scalp in el else None
        starts = f["intervals/trials/start_time"][:]
        n_tr, n_s = len(starts), int(8 * LFP_FS)
        n_lfp = len(x) // n_s                                   # subject 2 session 5 holds fewer LFP trials
        first = np.array([lf["timestamps"][k * n_s] for k in range(n_lfp)])
        if len(x) % n_s or np.abs(first - starts[:n_lfp]).max() > 1e-3:
            raise RuntimeError(f"LFP of {asset_id} is not the first {n_lfp} trials")
    lfp = np.full((n_tr, int(8 * SFC_FS)), np.nan)
    lfp[:n_lfp] = decimate(decimate(x.reshape(n_lfp, -1), 8, axis=-1, zero_phase=True), 4, axis=-1, zero_phase=True)
    out = {"lfp": lfp.astype(np.float32)}
    if bip is not None:
        out["ieeg"] = decimate(bip.reshape(n_tr, -1), 2, axis=-1, zero_phase=True).astype(np.float32)   # 1 kHz
    if eeg is not None:
        ref = eeg[:, 0] - eeg[:, 1:].mean(1)            # re-referenced to the averaged mastoids
        out["eeg"] = ref.reshape(n_tr, -1).astype(np.float32)                                   # 200 Hz
    return out


def load_wires(jobs, workers=20):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_load_wire, jobs))


def spike_phases_setup(x, fs, freqs, cycles):
    """Complex convolution of each trial (trials x samples) with Hanning-tapered complex
    exponentials of `cycles` cycles per frequency, as FieldTrip's spike-triggered spectrum
    (ft_spiketriggeredspectrum_convol) uses around each spike. NaN where the window passes the
    trial's edges. Returns trials x samples x freqs (complex64)."""
    from scipy.signal import fftconvolve
    n_tr, n = x.shape
    out = np.full((n_tr, n, len(freqs)), np.nan + 0j, dtype=np.complex64)
    for k, f in enumerate(freqs):
        L = int(round(cycles / f * fs))
        L += (L % 2 == 0)
        t = (np.arange(L) - L // 2) / fs
        w = np.hanning(L) * np.exp(-2j * np.pi * f * t)
        c = fftconvolve(x, w[None, ::-1], mode="same", axes=1)
        h = L // 2
        c[:, :h] = np.nan
        c[:, n - h:] = np.nan
        out[:, :, k] = c
    return out


def ppc(Z, trial_of, weighting="trial pairs"):
    """Pairwise phase consistency of Vinck et al. (2012) per frequency, from the spikes' phases Z
    (spikes x freqs; NaN where a spike's window leaves the trial, which leaves the spike out at that
    frequency alone). Only pairs of spikes from different trials count. `weighting` "trial
    pairs" is P-hat-2 (the Methods' estimator, FieldTrip's ppc2): the mean over pairs of trials of
    the mean over their spike pairs. "spike pairs" is P-hat-1: all spike pairs pooled."""
    with np.errstate(divide="ignore", invalid="ignore"):
        Z = Z / np.abs(Z)
    ok = np.isfinite(Z)
    tr = np.unique(trial_of, return_inverse=True)[1]
    M = tr.max() + 1
    order = np.argsort(tr, kind="stable")
    first = np.searchsorted(tr[order], np.arange(M))
    Sm = np.add.reduceat(np.where(ok, Z, 0)[order], first, axis=0)
    Nm = np.add.reduceat(ok[order].astype(float), first, axis=0)
    if weighting == "trial pairs":
        with np.errstate(divide="ignore", invalid="ignore"):
            Sm = np.where(Nm > 0, Sm / Nm, 0)
        Nm = (Nm > 0).astype(float)
    num = np.abs(Sm.sum(0)) ** 2 - (np.abs(Sm) ** 2).sum(0)
    den = Nm.sum(0) ** 2 - (Nm ** 2).sum(0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(den > 0, num / den, np.nan)


def spike_field_sums(U, idx, tri, n_trials):
    """Sums of unit phase vectors of the spikes of trial n read from the field of trial m
    (n x m x freqs), and the number of spikes counted (n x freqs). U: unit phases (trials x
    samples x freqs, NaN where the window leaves the trial, the same samples in every trial);
    idx, tri: sample and trial of each spike. The diagonal n = m is the data; [n, perm[n]] gives
    the spike trains assigned to permuted trials."""
    Sm = np.zeros((n_trials, n_trials, U.shape[2]), complex)
    Nm = np.zeros((n_trials, U.shape[2]))
    for n in range(n_trials):
        z = U[:, idx[tri == n]]
        ok = np.isfinite(z)
        Sm[n] = np.where(ok, z, 0).sum(1)
        Nm[n] = ok[n].sum(0)
    return Sm, Nm


def ppc_from_sums(Sm, Nm, perms, weighting="trial pairs"):
    """P-hat-2 ("trial pairs") or P-hat-1 ("spike pairs") as in `ppc`, for each assignment of field
    trials to spike trials in `perms` (perms x trials), from `spike_field_sums`."""
    V = Sm[np.arange(len(Nm))[None], perms]                  # perms x trials x freqs
    N = Nm
    with np.errstate(divide="ignore", invalid="ignore"):
        if weighting == "trial pairs":
            V = np.where(N > 0, V / N, 0)
            N = (N > 0).astype(float)
        num = np.abs(V.sum(1)) ** 2 - (np.abs(V) ** 2).sum(1)
        den = N.sum(0) ** 2 - (N ** 2).sum(0)
        return np.where(den > 0, num / den, np.nan)


def _sfc_job(args):
    """Significance per frequency of one neuron's coherence to each signal, see `sfc_significance`."""
    i, seed = args
    units, W, freqs, cycles, n_perm = _DEC["sfc"]
    x, rng, out = units[i], np.random.default_rng(seed), {}
    for name, fs in (("lfp", SFC_FS), ("ieeg", SFC_FS), ("eeg", EEG_FS)):
        sig = W[x["wire"]].get(name)
        if sig is None:
            continue
        c = np.flatnonzero(x["correct"] & np.isfinite(sig).all(1) & (np.ptp(sig, axis=1) > 0))
        if len(c) < 10:                                   # nothing recorded in this session
            continue
        perms = np.array([rng.permutation(len(c)) for _ in range(n_perm)])
        same = np.arange(len(c))[None]
        spikes = {}
        for per, (lo, hi) in (("maintenance", LAST2), ("encoding", ENC)):
            s = [x["aligned"][k] for k in c]
            s = [v[(v >= lo) & (v < hi)] for v in s]
            idx = np.minimum(np.round((np.concatenate(s) + PROBE_OFFSET) * fs).astype(int), sig.shape[1] - 1)
            spikes[per] = idx, np.repeat(np.arange(len(c)), [len(v) for v in s])
        n_min = min(len(v[0]) for v in spikes.values())
        if n_min < 2:
            continue
        for cy in cycles:
            Z = spike_phases_setup(sig[c].astype(float), fs, freqs, cy)
            Z = Z / np.abs(Z)
            for per, (idx, tri) in spikes.items():
                k = np.sort(rng.choice(len(idx), n_min, replace=False))
                for est, weighting, q in (("P-hat-2", "trial pairs", slice(None)), ("P-hat-1", "spike pairs", slice(None)),
                                          ("P-hat-2, matched counts", "trial pairs", k)):
                    if est != "P-hat-1":
                        sums = spike_field_sums(Z, idx[q], tri[q], len(c))
                    if est == "P-hat-2":
                        full = sums
                    use = full if est == "P-hat-1" else sums
                    obs = ppc_from_sums(*use, same, weighting)[0]
                    out[name, cy, est, per] = obs > np.nanpercentile(ppc_from_sums(*use, perms, weighting), 95, axis=0)
                out[name, cy, "spikes", per] = full[1].sum(0)
    return out


def sfc_significance(units, W, rng, freqs, cycles=(3, 5), n_perm=200, workers=4):
    """Per neuron a dict (signal, cycles, estimator, period) -> whether its pairwise phase consistency
    exceeds the 95th percentile of `n_perm` with the spike trains assigned to permuted trials
    (Methods, Spike-field coherence), per frequency; estimator "spikes" holds the number of spikes
    kept. "matched counts" draws the same number of spikes in both periods. units: dicts with
    `aligned`, `correct` and `wire`, the key of its signals in W. Trials without signal are left out."""
    from concurrent.futures import ProcessPoolExecutor
    import multiprocessing as mp
    _DEC["sfc"] = (units, W, np.asarray(freqs), cycles, n_perm)
    seeds = rng.integers(0, 2 ** 31, len(units))
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(_sfc_job, [(i, int(s)) for i, s in enumerate(seeds)], chunksize=4))
