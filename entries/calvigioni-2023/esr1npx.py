"""Loading and measures for the Neuropixels recordings of dandiset 000473.

Calvigioni, Fuzik, Le Merre et al. (2023), Nature Neuroscience 26, 1245-1255,
doi:10.1038/s41593-023-01367-8. Acute recordings in the mPFC of 25 head-fixed mice, one
Neuropixels probe per mouse, during the aversion task (block 1 tone, block 2 tone and light,
block 3 tone, block 4 blue noise and air puff, then light-alone blocks).

Each processed NWB file is streamed from the archive at the pinned version; nothing is written to
disk. Only what the analyses use is kept: the units table's scalar columns, the spike times of the
units whose main channel lies in the four mPFC subregions, the trials table, the stimulus
timestamps and the saturation epochs.

Where the parameters come from:

- Unit selection (`select_units`): the Methods, "In vivo electrophysiological data analysis"
  (units in ACAd, PL, ILA and ORBm, firing rate > 0.1 Hz, ISI violations < 1%), with the code's
  reading of each part (Fig4g_GLM_tuning.m and Fig4k_Extended_Data_Fig9n-o_binning_100ms.py in
  https://github.com/PierreLeMerre/Esr1_NPX_code at commit 85187f3): the region is the letters of
  the electrode location of the unit's main channel (`units/electrodes`, 0-indexed), the ISI
  violation rate is the first column of `units/quality` over the unit's spike count. The mean
  session rate is the spike count over the recording duration (`duration_s`, see there); the code
  reads it from its analysis/Mean_FR files, which the link claim compares.
- Saturation: the code removes spikes inside the `spike saturation start`/`stop` epochs of the
  file's analysis group; the Methods add a margin of 1 s before and after ("Spikes falling into
  LFP saturation periods were removed with a margin of 1 s"). Both are applied (`SAT_MARGIN_S`).
- GLM (`glm_tuning`): Methods, "Generalized linear model" and "Tuning scores": 100 ms bins over the
  whole session, four regressors, sound 1 (pure tone, 200 ms from onset), optogenetic stimulation
  (500 ms from the first pulse of a train), sound 2 (blue noise, 200 ms) and air puff (500 ms from
  onset), Poisson GLM with a constant (glmfit), 1,000 circular shifts of the binned spike counts
  at one random point per iteration for the whole session, tuning score (beta minus mean of the
  shifted betas) over their s.d., tuned when beta exceeds the 99.9th percentile (positive) or
  falls below the 0.01th percentile (negative) of the shifted betas. The four regressors are
  binary, so the Poisson likelihood depends only on the bin counts and spike sums of each pattern
  of regressor values; the fit is made from these (Newton's method, `_poisson_fit`), which gives
  what glmfit converges to and lets the 1,000 shifts be computed for all units with FFTs. Where
  the regressors do not overlap it is the closed form: exp(constant) is the mean count in bins
  outside every regressor and exp(constant + beta_k) the mean count in the bins of regressor k.
  A regressor window with no spikes has no finite estimate
  (glmfit stops at a large negative value); it is set to `BETA_FLOOR` (-30), a standard choice
  that matches the code's treatment of tuning scores below -30 as outliers.
  A bin belongs to a regressor when it overlaps the regressor's window (a standard choice).
  Which light trains make the optogenetic regressor is not stated: `OPTO_READINGS` (block 2
  only, or every train in the session, as the whole session is fitted, GLM_restrict = 0 in the
  code).
- Peri-event rates (`trial_counts`): 10 ms bins, aligned to the trial start, as in the Methods.
  For block 2, every other trial gives 50 trials ("one trial over two was removed from the block
  2 trial pool", Methods, In vivo electrophysiological data analysis).
"""

from __future__ import annotations

import io
import re
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
from dandi.dandiapi import DandiAPIClient

DANDISET_ID = "000473"
DANDISET_VERSION = "0.261121.1750"

CODE_REPO = "PierreLeMerre/Esr1_NPX_code"
CODE_COMMIT = "85187f3"
CODE_RAW = f"https://raw.githubusercontent.com/{CODE_REPO}/{CODE_COMMIT}/"

REGIONS = ["ACAd", "PL", "ILA", "ORBm"]
GENOTYPES = ["Ctl", "Vglut2", "Npy", "Esr1"]
MIN_ISI = 0.01            # Methods: ISI violations < 1%
MIN_FR = 0.1              # Methods: firing rate > 0.1 Hz
SAT_MARGIN_S = 1.0        # Methods: margin of 1 s around saturation
GLM_BIN = 0.1             # Methods: 100 ms bins
N_SHIFTS = 1000           # Methods: 1,000 circular shifts
BETA_FLOOR = -30.0        # standard choice, see docstring
REG_NAMES = ["sound1", "opto", "sound2", "airpuff"]
REG_WINDOWS = {"sound1": 0.2, "opto": 0.5, "sound2": 0.2, "airpuff": 0.5}   # Methods, GLM
OPTO_READINGS = ["block2", "all"]


# ---------------------------------------------------------------- outside inputs (paper's code)
def _fetch(path: str) -> bytes:
    with urllib.request.urlopen(CODE_RAW + path, timeout=60) as r:
        return r.read()


def session_table() -> pd.DataFrame:
    """The code's session table (utilities/Aversion_session_description.tsv): genotype per file."""
    txt = _fetch("utilities/Aversion_session_description.tsv").decode()
    rows = [l.split("\t")[:3] for l in txt.strip().splitlines()[1:]]
    df = pd.DataFrame(rows, columns=["name", "genotype_code", "analyze"])
    df["session"] = df.name.str.replace(".nwb", "", regex=False)
    df["analyze"] = df.analyze.astype(int)
    df["group"] = df.genotype_code.map(lambda g: {"NPY-Cre": "Npy", "Vglut2-cre": "Vglut2",
                                                  "C57BL-6J": "Ctl"}.get(g, "Esr1"))
    return df[["session", "genotype_code", "group", "analyze"]]


def code_mat(path: str) -> dict:
    import scipy.io as sio
    return sio.loadmat(io.BytesIO(_fetch(path)))


# ---------------------------------------------------------------- loading
def assets():
    ds = DandiAPIClient().get_dandiset(DANDISET_ID, DANDISET_VERSION)
    return [a for a in ds.get_assets() if "desc-raw" not in a.path]


def region_of(location: str) -> str:
    m = re.findall("[a-zA-Z]+", location)
    return m[0] if m else ""


def _remove_saturation(st, starts, stops):
    keep = np.ones(len(st), bool)
    for s0, s1 in zip(starts, stops):
        if np.isfinite(s0) and np.isfinite(s1):
            keep &= ~((st > s0 - SAT_MARGIN_S) & (st < s1 + SAT_MARGIN_S))
    return st[keep], int((~keep).sum())


def load_session(asset) -> dict:
    url = asset.get_content_url(follow_redirects=1, strip_query=True)
    f = h5py.File(remfile.File(url), "r")
    dec = lambda x: x.decode() if isinstance(x, bytes) else x
    s = {"path": asset.path, "session": dec(f["general/session_id"][()]),
         "genotype_file": dec(f["general/subject/genotype"][()]),
         "sex": dec(f["general/subject/sex"][()]),
         "subject": dec(f["general/subject/subject_id"][()])}
    tr = f["intervals/trials"]
    s["trials"] = pd.DataFrame({k: tr[k][:] for k in tr if tr[k].ndim == 1 and k != "id"})
    s["stim"] = {k: f[f"stimulus/presentation/{k}/timestamps"][:] for k in f["stimulus/presentation"]}
    s["opto_power_series"] = f["stimulus/presentation/OptogeneticSeries/data"][:]
    an = f["analysis"]
    s["sat"] = {k: an[k]["timestamps"][:] for k in an}
    s["has_behavior"] = "processing/behavior" in f
    loc = np.array([dec(x) for x in f["general/extracellular_ephys/electrodes/location"][:]])
    s["electrode_locations"] = loc
    lfp = f["processing/ecephys/LFP/ElectricalSeries"]
    s["lfp_duration_s"] = lfp["data"].shape[0] / lfp["starting_time"].attrs["rate"]
    u = f["units"]
    idx = u["spike_times_index"][:].astype(np.int64)
    n_spk = np.diff(np.concatenate([[0], idx]))
    units = pd.DataFrame({
        "unit": np.arange(len(idx)), "id": u["id"][:], "main_ch": u["electrodes"][:],
        "isi_count": u["quality"][:, 0], "fp_rate": u["quality"][:, 1], "n_spikes": n_spk,
        "FS": u["FS"][:], "RS": u["RS"][:], "peak_to_trough_ms": u["Peak_to_Trough"][:],
        "duration_ms": u["duration"][:]})
    units["location"] = loc[units.main_ch.values]
    units["region"] = units.location.map(region_of)
    units["in_pfc"] = units.region.isin(REGIONS)
    allst = u["spike_times"][:]
    s["last_spike_s"] = float(allst.max())
    s["first_spike_s"] = float(allst.min())
    s["spikes_sorted"] = bool(all(np.all(np.diff(allst[a:b]) >= 0) for a, b in
                                  zip(np.concatenate([[0], idx[:-1]]), idx)))
    starts = s["sat"]["spike saturation start"]
    stops = s["sat"]["spike saturation stop"]
    spikes, removed = {}, 0
    for i in np.flatnonzero(units.in_pfc.values):
        a = 0 if i == 0 else idx[i - 1]
        st, r = _remove_saturation(np.sort(allst[a:idx[i]]), starts, stops)
        spikes[i] = st
        removed += r
    del allst
    s["units"] = units
    s["spikes"] = spikes
    s["sat_removed"] = removed
    f.close()
    return s


def load_all(max_workers: int = 6) -> list[dict]:
    a = assets()
    with ThreadPoolExecutor(max_workers) as ex:
        out = list(ex.map(load_session, a))
    return sorted(out, key=lambda s: s["session"])


def duration_s(s: dict) -> float:
    """Recording duration for the mean session rate: the length of the LFP series (2.5 kHz), the
    span of the recording in the file. A choice here; the code's Mean_FR files are compared with it
    in the link claim. The code bins spikes over a duration read from files not in its repository
    (Fig4g_GLM_tuning.m: rec_dur = size(spk_cnt,2)*bin_sz, from analysis/Binned_FR); its Mean_FR is
    about 0.96 of the rate here, so a second reading, rates scaled by each session's median ratio,
    and a third, the code's Mean_FR itself, are shown for the GLM selection in the notebook."""
    return s["lfp_duration_s"]


def select_units(s: dict) -> pd.DataFrame:
    u = s["units"].copy()
    u["fr"] = u.n_spikes / duration_s(s)
    u["isi_rate"] = u.isi_count / u.n_spikes.clip(lower=1)
    u["selected"] = u.in_pfc & (u.isi_rate < MIN_ISI) & (u.fr > MIN_FR)
    return u


# ---------------------------------------------------------------- trial structure
def block_starts(s: dict, block: int) -> np.ndarray:
    t = s["trials"]
    return t.start_time.values[t.Block.values == block]


def opto_onsets(s: dict, which: str = "all") -> np.ndarray:
    """First pulse of each light train (pulses more than 1 s apart start a new train)."""
    p = np.sort(s["stim"]["OptogeneticSeries"])
    on = p[np.concatenate([[True], np.diff(p) > 1.0])]
    if which == "block2":
        b2 = block_starts(s, 2)
        k = np.searchsorted(b2, on, side="right") - 1
        ok = (k >= 0) & (on - b2[np.clip(k, 0, None)] < 3.0) & (on >= b2[0]) & (on <= b2[-1] + 3)
        on = on[ok]
    return on


def event_onsets(s: dict, opto: str = "all") -> dict:
    return {"sound1": np.sort(s["stim"]["AudStim_10kHz"]), "opto": opto_onsets(s, opto),
            "sound2": np.sort(s["stim"]["passive_bluenoise"]), "airpuff": np.sort(s["stim"]["air_puff"])}


# ---------------------------------------------------------------- GLM and tuning
def regressor_bins(onsets: dict, n_bins: int) -> np.ndarray:
    """Boolean matrix (4, n_bins): bin overlaps [onset, onset + window)."""
    X = np.zeros((len(REG_NAMES), n_bins), bool)
    for k, name in enumerate(REG_NAMES):
        w = REG_WINDOWS[name]
        for t in onsets[name]:
            a = int(np.floor(t / GLM_BIN))
            b = int(np.ceil((t + w) / GLM_BIN))
            X[k, max(a, 0):min(b, n_bins)] = True
    return X


def _poisson_fit(Xp, n_p, Y, n_iter=60):
    """Poisson GLM (log link, with constant) fitted from sufficient statistics.

    The regressors are binary, so the likelihood depends only on, for each pattern p of regressor
    values (a row of Xp, constant first), the number of bins n_p and the spike sum Y[..., p]. Newton
    iterations, vectorised over the leading axis of Y (the shifts). Estimates are kept at or above
    BETA_FLOOR, which stands for glmfit's divergent estimate when a regressor's bins hold no spike.
    When the regressors do not overlap this gives the closed form of the docstring."""
    Y = np.atleast_2d(Y).astype(float)
    M, P = Y.shape
    if np.all(Xp[:, 1:].sum(1) <= 1):      # disjoint regressors: closed form
        base_rows = np.flatnonzero(Xp[:, 1:].sum(1) == 0)
        base = Y[:, base_rows].sum(1) / n_p[base_rows].sum()
        b = np.full((M, Xp.shape[1]), BETA_FLOOR)
        b[:, 0] = np.log(base)
        for p in np.flatnonzero(Xp[:, 1:].sum(1) == 1):
            k = 1 + int(np.flatnonzero(Xp[p, 1:])[0])
            with np.errstate(divide="ignore"):
                b[:, k] = np.maximum(np.log(Y[:, p] / n_p[p]) - b[:, 0], BETA_FLOOR)
        return b
    b = np.zeros((M, Xp.shape[1]))
    b[:, 0] = np.log(np.maximum(Y.sum(1), 1e-12) / n_p.sum())
    for _ in range(n_iter):
        eta = np.clip(b @ Xp.T, -50, 50)
        mu = n_p[None, :] * np.exp(eta)
        g = (Y - mu) @ Xp
        H = np.einsum("mp,pi,pj->mij", mu, Xp, Xp) + 1e-9 * np.eye(Xp.shape[1])[None]
        step = np.linalg.solve(H, g[..., None])[..., 0]
        b_new = b + np.clip(step, -5, 5)
        b_new[:, 1:] = np.maximum(b_new[:, 1:], BETA_FLOOR)
        if np.max(np.abs(b_new - b)) < 1e-10:
            b = b_new
            break
        b = b_new
    return b


def glm_tuning(s: dict, unit_idx, rng, opto: str = "all", n_shifts: int = N_SHIFTS) -> dict:
    """Betas, tuning scores and tuned flags for the given units of one session.

    Spike counts in 100 ms bins over [0, LFP duration]; the circular shift moves the counts of all
    units by one random number of bins per iteration (Methods, Tuning scores)."""
    n_bins = int(np.floor(duration_s(s) / GLM_BIN))
    X = regressor_bins(event_onsets(s, opto), n_bins)
    code = (X * (1 << np.arange(len(REG_NAMES)))[:, None]).sum(0)
    pats = np.unique(code)
    Xp = np.array([[1] + [(c >> k) & 1 for k in range(len(REG_NAMES))] for c in pats], float)
    n_p = np.array([(code == c).sum() for c in pats], float)
    ind = np.array([code == c for c in pats], float)
    F = np.conj(np.fft.rfft(ind, axis=1))
    shifts = rng.integers(0, n_bins, n_shifts)
    out = {k: [] for k in ["beta", "null_mean", "null_sd", "score", "pos", "neg", "mean_count"]}
    for i in unit_idx:
        y = np.bincount(np.floor(s["spikes"][i] / GLM_BIN).astype(int), minlength=n_bins)[:n_bins].astype(float)
        Y_true = ind @ y
        # circular cross-correlation: C[p, T] = sum_i ind[p, i] * y[(i + T) mod n]
        C = np.fft.irfft(F * np.fft.rfft(y)[None, :], n=n_bins, axis=1)
        Y_null = np.maximum(np.round(C[:, shifts].T, 6), 0)
        b = _poisson_fit(Xp, n_p, Y_true[None, :])[0, 1:]
        bn = _poisson_fit(Xp, n_p, Y_null)[:, 1:]
        mu, sd = bn.mean(0), bn.std(0, ddof=1)
        out["beta"].append(b)
        out["null_mean"].append(mu)
        out["null_sd"].append(sd)
        with np.errstate(divide="ignore", invalid="ignore"):
            out["score"].append((b - mu) / sd)
        out["pos"].append(b > np.percentile(bn, 99.9, axis=0))
        out["neg"].append(b < np.percentile(bn, 0.01, axis=0))
        out["mean_count"].append(y.sum() / n_bins)
    out = {k: np.array(v) for k, v in out.items()}
    out["n_overlap_bins"] = int((X.sum(0) > 1).sum())
    return out


# ---------------------------------------------------------------- peri-event counts
def trial_counts(spikes: np.ndarray, starts: np.ndarray, t0: float, t1: float, bin_s: float) -> np.ndarray:
    """Spike counts (trials x bins) in [start + t0, start + t1)."""
    edges = np.arange(t0, t1 + bin_s / 2, bin_s)
    n_b = len(edges) - 1
    out = np.zeros((len(starts), n_b))
    for j, st in enumerate(starts):
        a, b = np.searchsorted(spikes, [st + t0, st + t1])
        if b > a:
            out[j] = np.histogram(spikes[a:b] - st, edges)[0]
    return out


def block_trials(s: dict, block: int, every_other_b2: bool = True, n: int = 50) -> np.ndarray:
    st = block_starts(s, block)
    if block == 2 and every_other_b2:
        st = st[::2]
    return st[:n]


PSTH_T0, PSTH_T1, PSTH_BIN = -2.1, 3.0, 0.01
WINDOWS = {"base": (-0.5, 0.0), "sound": (0.0, 0.5), "late": (0.7, 1.2), "base1s": (-1.0, 0.0)}
"""Per-trial windows (s from trial start). The Methods (Conditioned units) compare the 500 ms
before the sound with the 500 ms after the selected event; the sound starts at the trial start
and the light or air puff 0.7 s later (Methods, Extracellular electrophysiological head-fixed
recordings; checked against the stimulus timestamps in the notebook). The 1 s baseline is that of
the hierarchical clustering and the state mode (Methods)."""


def peri_event(s: dict, i: int) -> dict:
    """For unit i: trial-averaged rates (Hz) in 10 ms bins from -2.1 to 3 s for blocks 1 to 4 (50
    trials each, every other trial in block 2), per-trial window rates for all trials of blocks 1
    to 4, and the decoding matrix (49 trials per block, 100 ms bins from -2.1 to -0.1 s, as in
    Fig4k_Extended_Data_Fig9n-o_binning_100ms.py)."""
    sp = s["spikes"][i]
    psth = np.zeros((4, int(round((PSTH_T1 - PSTH_T0) / PSTH_BIN))), np.float32)
    win = {}
    dec = np.zeros((4, 49, 20), np.float32)
    for b in range(1, 5):
        st_all = block_starts(s, b)
        c = trial_counts(sp, st_all, PSTH_T0, PSTH_T1, PSTH_BIN)
        sub = c[::2][:50] if b == 2 else c[:50]
        psth[b - 1] = sub.mean(0) / PSTH_BIN
        t = PSTH_T0 + PSTH_BIN * np.arange(c.shape[1])
        win[b] = {k: c[:, (t >= a - 1e-9) & (t < e - 1e-9)].sum(1) / (e - a) for k, (a, e) in WINDOWS.items()}
        d = (c[::2] if b == 2 else c)[:49, :200]
        dec[b - 1, :d.shape[0]] = d.reshape(d.shape[0], 20, 10).sum(2)
    return {"psth": psth, "win": win, "dec": dec}


def block_rates(s: dict, i: int, t0: float, t1: float, bin_s: float) -> np.ndarray:
    """For unit i: trial-averaged rates (Hz), blocks 1 to 4 x bins over [t0, t1), with the trials
    of peri_event (50 per block, every other trial in block 2). Used for the window of
    Fig4i_Extended_Data_Fig9jk_Activity_mode_analysis.m (pre = -2, post = 5 s, 50 ms bins), which
    the per-region state shift of fig4jl-pl-esr1 averages over."""
    sp = s["spikes"][i]
    out = np.zeros((4, int(round((t1 - t0) / bin_s))), np.float32)
    for b in range(1, 5):
        c = trial_counts(sp, block_trials(s, b), t0, t1, bin_s)
        out[b - 1] = c[:, :out.shape[1]].mean(0) / bin_s
    return out


def decode_one(args):
    """Block-identity decoding for one group and subregion (Methods, Decoding; the code's
    Fig4k_Extended_Data_Fig9n_Decoding.py): logistic regression (lbfgs, max_iter 1000), twofold
    cross-validation over time bins repeated 25 times (50 splits), a new random draw of units for
    each split, unit numbers in `sizes`. X4 is units x 4 blocks x samples (z-scored).

    With a fifth argument `by_trial` true (a variant, not the paper's method), X4 holds raw counts
    with 20 consecutive samples per trial; the two folds split whole trials of each block, and each
    unit is z-scored with the mean and s.d. of the training fold only."""
    from sklearn.linear_model import LogisticRegression
    from sklearn.model_selection import RepeatedKFold
    X4, pair, seed, sizes = args[:4]
    by_trial = len(args) > 4 and args[4]
    rng = np.random.default_rng(seed)
    a, b = pair
    Xall = np.concatenate([X4[:, a], X4[:, b]], 1)
    n_s = X4.shape[2]
    y = np.r_[np.zeros(n_s), np.ones(n_s)]
    if by_trial:
        n_tr = n_s // 20
        splits = []
        for _ in range(25):
            f0 = np.concatenate([np.isin(np.arange(n_s) // 20, rng.permutation(n_tr)[:n_tr // 2]) for _ in range(2)])
            splits += [(np.flatnonzero(f0), np.flatnonzero(~f0)), (np.flatnonzero(~f0), np.flatnonzero(f0))]
    else:
        rcv = RepeatedKFold(n_splits=2, n_repeats=25, random_state=int(rng.integers(2**31)))
        splits = list(rcv.split(Xall.T))
    acc = np.full((len(sizes), 50), np.nan)
    for si, n in enumerate(sizes):
        if n > len(X4):
            continue
        for k, (tr, te) in enumerate(splits):
            pick = rng.choice(len(X4), n, replace=False)
            X = Xall[pick].T
            if by_trial:
                m_, s_ = X[tr].mean(0), X[tr].std(0)
                X = (X - m_) / np.where(s_ > 0, s_, 1)
            clf = LogisticRegression(solver="lbfgs", max_iter=1000).fit(X[tr], y[tr])
            acc[si, k] = (clf.predict(X[te]) == y[te]).mean()
    return acc


# ---------------------------------------------------------------- Patch-seq (BioStudies S-BSST1069)
BIOSTUDIES = "https://ftp.ebi.ac.uk/biostudies/fire/S-BSST/069/S-BSST1069/Files/"
TYPE_ORDER = ["FA-Bk", "Burst", "RS-N", "LS-N", "LS-W", "RS-W"]
"""The deposit names the electrophysiological types only by number (Ephys_Category 1 to 6). They
are read here in the order the paper lists the types everywhere (Results, Molecular diversity of
LHA-LHb neurons, paragraph 1; Fig. 2b legend), an assumption checked against the legend's counts
per type in the notebook."""


def patchseq(name: str) -> pd.DataFrame:
    """Read a tab-separated gzip file of the Patch-seq deposit into memory."""
    import gzip
    with urllib.request.urlopen(BIOSTUDIES + name, timeout=120) as r:
        raw = r.read()
    return pd.read_csv(io.BytesIO(gzip.decompress(raw)), sep="\t", index_col=0)
