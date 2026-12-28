"""Loading and measures for Inagaki, Chen et al. (2022), Cell 185:1065, on dandiset 000221.

Every NWB file is streamed from the DANDI archive at the pinned version (VERSION). Nothing is
written to disk.

How the files hold the data (checked in the notebook's data check):
- Spike times are in seconds from the start of each trial, with `trialsID` (1-based trial id)
  per spike. The trial table's start_time and stop_time are all 0; event times (SampleOnset,
  DelayOnset, CueTime, FirstLick) are also from the start of each trial.
- One row of the electrodes table per unit, with the unit's estimated location and depth (z).
- A mean waveform per unit under /analysis (35 samples at 25 kHz), with the cell type in its
  `comments` ("regular spiking", "fast siking", "others"; ALM units only).

Sources of parameters (cited where used):
- [M-beh] STAR Methods, Behavioral analysis: early-lick trials excluded from lick proportions;
  correct rate excludes early-lick and no-response trials; for PPN/MRN stimulation the lick
  window is T_delay + 1.2 s < T_lick < T_delay + 1.8 s; hierarchical bootstrap (animals, then
  sessions, then trials, each with replacement).
- [M-lat] STAR Methods, Extracellular recording analysis, paragraph 4: neurons with >= 40 correct
  trials of each direction, 40 subsampled; Poisson latency with baseline 100 ms before T_go,
  alpha 0.001 then 0.05.
- [M-sel] Claims file, opening comment: ranksum of spike counts, lick-right against lick-left,
  in (T_go - 0.6, T_go) (delay) and (T_go, T_go + 0.6) (response), 40 trials of each direction.
- [M-cd] STAR Methods, Coding direction analysis, paragraphs 1-3: CD_delay (T_go - 0.6, T_go),
  CD_response (T_go, T_go + 0.4) orthogonalized to CD_delay, D_go (T_go, T_go + 0.1) minus
  (T_go - 0.1, T_go), D_ramp (T_go - 0.1, T_go) minus 0.6 s before sample onset; per-session
  normalization; neurons < 2 spikes/s excluded; sessions with < 5 cells or without selectivity
  before the Go cue excluded; cell-pooled analysis with 20 + 20 trials per direction, causal
  10 ms boxcar, 5 SD then 2 SD latency.
- [std] A standard choice for a detail that cannot change an outcome (stated where used).
"""
import json
import re
import warnings
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import stats

DANDISET = "000221"
VERSION = "0.220307.1320"
API = "https://api.dandiarchive.org/api"

# Experiment groups, from each file's experiment_description.
GROUPS = {
    "PT silencing": "pt",
    "hsyn PPN stim, condition 2\nbilateral": "stim_bi",
    "hsyn PPN stim, condition 2\nunilateral": "stim_uni",
    "hsyn GtACR": "syn_gtacr",
    "CamKII GtACR": "camkii_gtacr",
    "Chat GtACR": "chat_gtacr",
    "PPN recording": "ppn_rec",
    "SC recording": "sc_rec",
}
# Window of spike times kept, in s from each trial's alignment time T_go [std: covers the 0.6 s
# before sample onset (about T_go - 3.2 s) and the 1.5 s response window with the delayed cue].
KEEP = (-3.9, 2.8)


def list_assets(version=VERSION):
    """All assets of a version (the pinned one by default): path, asset id and size."""
    url = f"{API}/dandisets/{DANDISET}/versions/{version}/assets/?page_size=1000"
    rows = []
    while url:
        page = requests.get(url, timeout=60).json()
        rows += page["results"]
        url = page.get("next")
    return pd.DataFrame(
        {"path": [r["path"] for r in rows], "asset_id": [r["asset_id"] for r in rows],
         "size": [r["size"] for r in rows]}
    )


def asset_meta(asset_id, version=VERSION):
    m = requests.get(
        f"{API}/dandisets/{DANDISET}/versions/{version}/assets/{asset_id}/", timeout=60
    ).json()
    s3 = [u for u in m["contentUrl"] if "s3" in u][0]
    return s3, m["digest"].get("dandi:sha2-256")


def _str(x):
    x = x[()] if hasattr(x, "shape") else x
    if isinstance(x, np.ndarray):
        x = x.ravel()[0]
    return x.decode() if isinstance(x, bytes) else str(x)


def trough_to_peak_ms(wf, dt):
    """Trough-to-peak interval of a mean waveform, in ms."""
    i = int(np.argmin(wf))
    j = i + int(np.argmax(wf[i:]))
    return (j - i) * dt * 1000


class Session:
    """One recording session reduced to what the analyses use."""

    def __init__(self, path, s3):
        self.path = path
        f = h5py.File(remfile.File(s3), "r")
        self.session = _str(f["general/session_id"])
        self.subject = _str(f["general/subject/subject_id"])
        self.group = GROUPS[_str(f["general/experiment_description"]).strip()]
        t = f["intervals/trials"]
        tr = pd.DataFrame({k: t[k][:] for k in t if k not in ("id",)})
        tr["id"] = t["id"][:]
        self.n_trials = len(tr)
        self.trial_id_ok = bool(np.array_equal(tr["id"].values, np.arange(1, len(tr) + 1)))
        tr["ptype"] = tr["PhotostimulationType"].astype(int)
        # Alignment time T_go: the Go cue, or for Go cue omitted (1) and stimulation (2) trials
        # the time of the normal Go cue, T_delay + 1.2 s, when the stimulus was given (claims
        # file, opening comment, from the paper's code and the Methods, Optogenetics).
        tr["t_go"] = np.where(tr.ptype.isin([1, 2]), tr.DelayOnset + 1.2, tr.CueTime)
        tr["right"] = (tr.HitR + tr.ErrR + tr.NoLickR) > 0
        tr["left"] = (tr.HitL + tr.ErrL + tr.NoLickL) > 0
        tr["hit"] = (tr.HitR + tr.HitL) > 0
        tr["err"] = (tr.ErrR + tr.ErrL) > 0
        tr["nolick"] = (tr.NoLickR + tr.NoLickL) > 0
        tr["early"] = tr.LickEarly > 0
        tr["good"] = tr.GoodTrials > 0
        tr["fl_go"] = tr.FirstLick - tr.t_go          # first lick from T_go
        tr["fl_cue"] = tr.FirstLick - tr.CueTime      # first lick from the (delayed) Go cue
        tr["sample_go"] = tr.SampleOnset - tr.t_go
        self.trials = tr
        el = f["general/extracellular_ephys/electrodes"]
        self.loc = np.array([_str(np.array([x])) for x in el["location"][:]])
        self.depth = el["z"][:]
        self.x = el["x"][:]
        self.y = el["y"][:]
        n = f["units/id"].shape[0]
        self.n_units = n
        ctype, width = [], []
        for k in range(n):
            g = f["analysis"].get(f"unit{k + 1}")
            if g is None:
                ctype.append("")
                width.append(np.nan)
                continue
            c = g.attrs.get("comments", "")
            ctype.append(c.replace("cellType: ", "") if c != "no comments" else "")
            ts = g["timestamps"][:]
            width.append(trough_to_peak_ms(g["data"][:], ts[1] - ts[0]))
        self.ctype = np.array(ctype)
        self.width = np.array(width)
        st = f["units/spike_times"][:]
        tid = f["units/trialsID"][:].astype(int)
        idx = f["units/spike_times_index"][:]
        self.n_spikes_total = len(st)
        tgo = tr["t_go"].values
        # Spikes whose trialsID is not in the trial table are counted and dropped.
        self.n_spikes_outside = int(((tid < 1) | (tid > len(tr))).sum())
        self.max_trial_id = int(tid.max())
        self.spikes = []  # per unit: (time from T_go float32, trial index int16)
        self.rate_trial = np.zeros(n)  # mean rate over trials (whole kept window)
        start = 0
        for u in range(n):
            s, ti = st[start:idx[u]], tid[start:idx[u]] - 1
            start = idx[u]
            ok = (ti >= 0) & (ti < len(tr))
            s, ti = s[ok], ti[ok]
            rel = s - tgo[ti]
            keep = (rel >= KEEP[0]) & (rel < KEEP[1])
            self.spikes.append((rel[keep].astype(np.float32), ti[keep].astype(np.int16)))
            self.rate_trial[u] = keep.sum() / (len(tr) * (KEEP[1] - KEEP[0]))
        f.close()

    # --- spike counts -------------------------------------------------------------------
    def counts(self, t0, t1, units=None, trials=None):
        """Spike counts (units x trials) in [t0, t1) from T_go; trials is a boolean mask or index."""
        units = range(self.n_units) if units is None else units
        out = []
        for u in units:
            t, ti = self.spikes[u]
            m = (t >= t0) & (t < t1)
            out.append(np.bincount(ti[m], minlength=self.n_trials))
        out = np.array(out, dtype=float)
        if trials is not None:
            out = out[:, trials]
        return out

    def counts_var(self, starts, length, units=None):
        """Counts in [starts[trial], starts[trial] + length), starts per trial (from T_go)."""
        units = range(self.n_units) if units is None else units
        out = []
        for u in units:
            t, ti = self.spikes[u]
            s0 = starts[ti]
            m = (t >= s0) & (t < s0 + length)
            out.append(np.bincount(ti[m], minlength=self.n_trials))
        return np.array(out, dtype=float)

    def binned(self, u, t0, t1, dt):
        """Single-trial counts of unit u in bins of dt over [t0, t1): trials x bins."""
        nb = int(round((t1 - t0) / dt))
        t, ti = self.spikes[u]
        m = (t >= t0) & (t < t0 + nb * dt)
        b = ((t[m] - t0) / dt).astype(int)
        b = np.minimum(b, nb - 1)
        return np.bincount(ti[m].astype(int) * nb + b, minlength=self.n_trials * nb).reshape(
            self.n_trials, nb
        )


def load_sessions(assets, workers=8):
    """Stream and reduce every session in `assets` (rows with path and s3)."""
    warnings.filterwarnings("ignore")
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda r: Session(r[0], r[1]), zip(assets.path, assets.s3)))


# --- trial selections ---------------------------------------------------------------------
def correct_unperturbed(tr):
    """Unperturbed correct trials [M-cd]: no photostimulation, hit, no early lick, GoodTrials."""
    return (tr.ptype == 0) & tr.hit & ~tr.early & tr.good


# --- statistics ---------------------------------------------------------------------------
def hier_boot(groups, stat, n_iter=1000, rng=None):
    """Hierarchical bootstrap [M-beh]: resample animals, then sessions of each animal, then
    trials of each session, each with replacement.

    groups: dict animal -> list of sessions; a session is a dict of named 1-d arrays (trials).
    stat: function of a dict name -> concatenated resampled arrays, returning a number or array.
    Returns an array of n_iter statistics.
    """
    animals = list(groups)
    out = []
    for _ in range(n_iter):
        pooled = {}
        for a in rng.choice(len(animals), len(animals)):
            ses = groups[animals[a]]
            for s in rng.choice(len(ses), len(ses)):
                for k, v in ses[s].items():
                    if len(v) == 0:
                        continue
                    pooled.setdefault(k, []).append(v[rng.integers(0, len(v), len(v))])
        pooled = {k: np.concatenate(v) for k, v in pooled.items()}
        out.append(stat(pooled))
    return np.array(out)


def ranksum_p(a, b):
    return stats.ranksums(a, b).pvalue


# --- single-neuron latency [M-lat] ---------------------------------------------------------
def neuron_latency(counts_1ms, reading="a", max_t=0.6):
    """Latency of one neuron from 1 ms counts over the 80 subsampled trials.

    counts_1ms: trials x bins over [-0.1, max_t) from T_go (1 ms bins).
    Baseline, mean rate in the 100 ms before T_go [M-lat]. Readings of the counting window
    (claims file, opening comment): "a", count in a 5 ms causal boxcar at each 1 ms step; "b",
    count in each 1 ms bin. Search up to max_t after T_go [std: the 0.6 s response window].
    Returns (latency in ms or nan, sign +1 / -1 / 0).
    """
    tot = counts_1ms.sum(0).astype(float)
    ntr = counts_1ms.shape[0]
    base = tot[:100].sum() / (ntr * 0.1)  # spikes/s
    post = tot[100:]
    w = 5 if reading == "a" else 1
    if w > 1:
        c = np.convolve(np.concatenate([tot[100 - w + 1:100], post]), np.ones(w), "valid")
    else:
        c = post
    lam = base * ntr * w / 1000.0
    p_hi = stats.poisson.sf(c - 1, lam)  # P(X >= c)
    p_lo = stats.poisson.cdf(c, lam)     # P(X <= c)
    sig1 = np.where(p_hi < 0.001)[0]
    sig2 = np.where(p_lo < 0.001)[0]
    first_hi = sig1[0] if len(sig1) else np.inf
    first_lo = sig2[0] if len(sig2) else np.inf
    if np.isinf(first_hi) and np.isinf(first_lo):
        return np.nan, 0
    if first_hi <= first_lo:
        tp, p, sign = int(first_hi), p_hi, 1
    else:
        tp, p, sign = int(first_lo), p_lo, -1
    # last time in (T_go, T_p] at which the rate crosses alpha = 0.05: the onset of the run of
    # significant bins that ends at T_p.
    s = p[: tp + 1] < 0.05
    k = tp
    while k > 0 and s[k - 1]:
        k -= 1
    return float(k + 1), sign  # bins are 1 ms; bin k covers (k, k+1] ms after T_go


# --- coding directions ----------------------------------------------------------------------
def unit(v):
    n = np.linalg.norm(v)
    return v / n if n > 0 else v


def gram_schmidt(vs):
    out = []
    for v in vs:
        w = v.copy()
        for o in out:
            w = w - (w @ o) * o
        out.append(unit(w))
    return out


def causal_boxcar(x, w):
    """Causal boxcar of w bins along the last axis."""
    k = np.ones(w) / w
    pad = np.concatenate([np.repeat(x[..., :1], w - 1, axis=-1), x], axis=-1)
    return np.apply_along_axis(lambda r: np.convolve(r, k, "valid"), -1, pad)


def mode_latency(z, t, sd_hi=5, sd_lo=2):
    """5 SD then 2 SD latency [M-cd]: z is a standardized projection on times t (s from T_go).

    First time after T_go with z > 5; then the last time in (T_go, T_std=5] at which z passes
    2 (the start of the final run above 2 SD that reaches T_std=5). Returns ms or nan.
    """
    post = np.where(t > 0)[0]
    above5 = post[z[post] > sd_hi]
    if len(above5) == 0:
        return np.nan
    k = above5[0]
    while k - 1 >= post[0] and z[k - 1] > sd_lo:
        k -= 1
    return t[k] * 1000


# --- behaviour --------------------------------------------------------------------------------
def lick_class(tr, w0, w1, ref="cue"):
    """Per trial: 1 if the first lick falls in [w0, w1) s from the reference, 0 if not, nan if
    the trial is excluded or the first lick's time cannot place it.

    The dataset gives only the first lick of each trial (FirstLick). Early-lick trials are
    excluded [M-beh]. For trials with the normal Go cue, early lick is the LickEarly flag; a first
    lick before the Go cue in a trial not flagged early (before sample onset, or in the sample
    or delay without the flag) leaves the time of the first lick after the cue unknown, and the
    trial is excluded (counted in the notebook). For Go cue omitted and stimulation trials (codes
    1, 2) the LickEarly flag also marks licks between T_delay + 1.2 s and the delayed Go cue, the
    very licks counted in Figure 6B, so early lick is a first lick between sample onset and
    T_delay + 1.2 s, and the window is from T_delay + 1.2 s [M-beh, Figure 6B paragraph].
    ref: "cue" (CueTime) or "go" (T_go, the stimulation time in codes 1 and 2).
    """
    fl = tr.FirstLick - (tr.CueTime if ref == "cue" else tr.t_go)
    stimlike = tr.ptype.isin([1, 2]).values
    out = np.where(tr.FirstLick.isna(), 0.0, np.where((fl >= w0) & (fl < w1), 1.0, 0.0))
    early_flag = tr.early.values & ~stimlike
    before = (fl < 0).values & ~tr.FirstLick.isna().values
    out = np.where(early_flag | before, np.nan, out)
    out = np.where(~tr.good.values, np.nan, out)
    return out


def boot_mean_diff(groups, a, b, rng, n_iter=1000):
    """Hierarchical bootstrap of mean(a) - mean(b) over trials pooled across resampled animals
    and sessions [M-beh]. groups: animal -> list of {a: values, b: values}."""
    def stat(p):
        if a not in p or b not in p:
            return np.nan
        return np.nanmean(p[a]) - np.nanmean(p[b])
    return hier_boot(groups, stat, n_iter, rng)


def by_animal(rows):
    """rows: iterable of (animal, session_dict) -> animal -> list of session dicts."""
    g = {}
    for a, d in rows:
        g.setdefault(a, []).append(d)
    return g


# --- session-based mode analysis [M-cd, paragraph 2] ---------------------------------------
SB_T0, SB_T1, SB_DT = -1.3, 0.5, 0.01  # 10 ms bins [std: a plotting bin; windows are multiples]


class SessionModes:
    """Directions from a random 50% of a session's unperturbed correct trials, projections of
    every trial, normalized per session [M-cd]:
    - cells: ALM putative pyramidal units ("regular spiking", width > 0.5 ms) with a mean rate of
      at least 2 spikes/s over the trials (rate_min);
    - CD_delay, the lick-right minus lick-left rate over (T_go - 0.6, T_go); CD_response over
      (T_go, T_go + 0.4), orthogonalized to CD_delay; D_go, the mean of both trial types over
      (T_go, T_go + 0.1) minus (T_go - 0.1, T_go); unit vectors;
    - projections normalized on the held-out unperturbed correct trials: CD_delay 0 (lick-left)
      and 1 (lick-right) over (T_go - 0.1, T_go), CD_response the same over (T_go, T_go + 0.4),
      D_go so that its mean change across T_go (100 ms windows) is 1, and its mean over
      (T_go - 0.1, T_go) is 0.
    Attributes: proj[mode] (trials x bins), t (bin centres), train (mask), and the selectivity
    checks used for session inclusion.
    """

    def __init__(self, s, rng, rate_min=2.0, cdr_to_dgo=False):
        """cdr_to_dgo: also orthogonalize CD_response to D_go (a diagnostic variant; the Methods
        orthogonalize CD_response to CD_delay only)."""
        self.s = s
        tr = s.trials
        self.cells = np.where((s.loc == "ALM") & (s.ctype == "regular spiking") & (s.rate_trial >= rate_min))[0]
        cu = correct_unperturbed(tr).values
        R, L = np.where(cu & tr.right.values)[0], np.where(cu & tr.left.values)[0]
        train = np.zeros(len(tr), bool)
        train[rng.choice(R, len(R) // 2, replace=False)] = True
        train[rng.choice(L, len(L) // 2, replace=False)] = True
        self.train, self.cu = train, cu
        self.test_cu = cu & ~train
        nb = int(round((SB_T1 - SB_T0) / SB_DT))
        self.t = SB_T0 + SB_DT * (np.arange(nb) + 0.5)
        self.ok = len(self.cells) >= 5 and len(R) >= 4 and len(L) >= 4
        if not self.ok:
            return
        X = np.stack([s.binned(u, SB_T0, SB_T1, SB_DT) / SB_DT for u in self.cells])  # cells x trials x bins
        t = self.t
        trR, trL = train & tr.right.values, train & tr.left.values
        mR, mL = X[:, trR].mean(1), X[:, trL].mean(1)
        w = mR - mL
        cdd = unit(w[:, (t > -0.6) & (t < 0)].mean(1))
        cdr = w[:, (t > 0) & (t < 0.4)].mean(1)
        cdr = unit(cdr - (cdr @ cdd) * cdd)
        m = (mR + mL) / 2
        dgo = unit(m[:, (t > 0) & (t < 0.1)].mean(1) - m[:, (t > -0.1) & (t < 0)].mean(1))
        if cdr_to_dgo:
            cdr = gram_schmidt([cdd, dgo, w[:, (t > 0) & (t < 0.4)].mean(1)])[2]
        self.vec = dict(cdd=cdd, cdr=cdr, dgo=dgo)
        cdr_raw = unit(w[:, (t > 0) & (t < 0.4)].mean(1))
        self.raw = dict(cdd=cdd, cdr=cdr_raw, dgo=dgo)
        P = {k: np.einsum("c,ctb->tb", v, X) for k, v in self.vec.items()}
        teR, teL = self.test_cu & tr.right.values, self.test_cu & tr.left.values
        pre, post4, post1 = (t > -0.1) & (t < 0), (t > 0) & (t < 0.4), (t > 0) & (t < 0.1)
        for k, win in [("cdd", pre), ("cdr", post4)]:
            a, b = P[k][teL][:, win].mean(), P[k][teR][:, win].mean()
            P[k] = (P[k] - a) / (b - a)
        te = self.test_cu
        base = P["dgo"][te][:, pre].mean()
        delta = P["dgo"][te][:, post1].mean() - base
        P["dgo"] = (P["dgo"] - base) / delta
        self.proj = P
        # session inclusion: selectivity before the Go cue (100 ms), readings (a) and (b)
        self.p_proj = stats.ranksums(P["cdd"][teR][:, pre].mean(1), P["cdd"][teL][:, pre].mean(1)).pvalue
        cnt = X[:, :, pre].sum(2)
        self.n_sel_cells = int(sum(stats.ranksums(c[cu & tr.right.values], c[cu & tr.left.values]).pvalue < 0.05 for c in cnt))

    def included(self, reading="a"):
        if not self.ok:
            return False
        return self.p_proj < 0.05 if reading == "a" else self.n_sel_cells >= 1

    def win(self, mode, t0, t1):
        """Mean projection over (t0, t1) for every trial."""
        m = (self.t > t0) & (self.t < t1)
        return self.proj[mode][:, m].mean(1)

    def change(self, mode, w):
        """Mean over (0, w) minus mean over (-w, 0)."""
        return self.win(mode, 0, w) - self.win(mode, -w, 0)


# --- Allen CCF areas of midbrain units -------------------------------------------------------
# The paper places subcortical recording sites in the Allen CCF from CM-DiI tracks (Methods,
# Extracellular electrophysiology and Histology analysis, citing Wang et al. 2020, CCFv3). The
# electrodes table gives each midbrain unit x, y, z values that read as CCFv3 micrometres (x
# anterior-posterior, y medial-lateral, z dorsal-ventral); the link claim ccf-coordinates-link
# tests this. The annotation volume (CCFv3, 2017 release, 25 um) and the structure ontology are
# read from the Allen Institute and checked against the SHA-256 recorded here.
CCF_ANNOTATION = ("https://download.alleninstitute.org/informatics-archive/current-release/"
                  "mouse_ccf/annotation/ccf_2017/annotation_25.nrrd")
CCF_ANNOTATION_SHA256 = "c620cbcc562183e4dcd40250d440130501781f74b41de35b1c1bdabace290c42"
CCF_ONTOLOGY = "https://api.brain-map.org/api/v2/structure_graph_download/1.json"
CCF_ONTOLOGY_SHA256 = "b5f0d024d1df09ee18aef15093f55240f4a70b3924ee9689add612dadff80386"
# The paper's areas (Figure 5), each as Allen structures and their descendants.
PAPER_AREAS = {"PPN/MRN": {"PPN", "MRN"}, "NLL": {"NLL"}, "PRN": {"PRNr", "PRNc"}, "MGB": {"MG"},
               "SC": {"SCs", "SCm"}, "SNr": {"SNr"}}


def ccf_atlas():
    """Annotation volume (AP x DV x ML, 25 um voxels) and a dict id -> (acronym, ancestors)."""
    import gzip
    import hashlib
    b = requests.get(CCF_ANNOTATION, timeout=300).content
    g = requests.get(CCF_ONTOLOGY, timeout=300).content
    assert hashlib.sha256(b).hexdigest() == CCF_ANNOTATION_SHA256, "annotation volume changed"
    assert hashlib.sha256(g).hexdigest() == CCF_ONTOLOGY_SHA256, "ontology changed"
    head, raw = b.split(b"\n\n", 1)
    sizes = [int(v) for v in re.search(rb"sizes: (\d+) (\d+) (\d+)", head).groups()]
    # NRRD lists the fastest axis first; the volume is AP x DV x ML.
    vol = np.frombuffer(gzip.decompress(raw), dtype="<u4").reshape(sizes[::-1]).transpose(2, 1, 0)
    info = {}

    def walk(n, path):
        info[n["id"]] = (n["acronym"], path + [n["acronym"]])
        for c in n["children"]:
            walk(c, path + [n["acronym"]])

    for r in json.loads(g)["msg"]:
        walk(r, [])
    return vol, info


def ccf_labels(s, atlas):
    """Per unit of session s: the Allen acronym at its coordinates and the paper's area.

    'no coordinates' where x, y or z is not a number, 'outside' where the voxel is outside the
    brain, '' for ALM units (their coordinates are bregma values, not CCF)."""
    vol, info = atlas
    acr, area = [], []
    for k in range(s.n_units):
        if s.loc[k] == "ALM":
            acr.append(""); area.append("")
            continue
        p = np.array([s.x[k], s.depth[k], s.y[k]], float)  # AP, DV, ML
        if not np.isfinite(p).all():
            acr.append("no coordinates"); area.append("no coordinates")
            continue
        i = np.clip(np.round(p / 25).astype(int), 0, np.array(vol.shape) - 1)
        v = int(vol[tuple(i)])
        if v == 0:
            acr.append("outside"); area.append("outside")
            continue
        a, path = info[v]
        acr.append(a)
        area.append(next((n for n, keys in PAPER_AREAS.items() if keys & set(path)), "other"))
    return np.array(acr), np.array(area)
