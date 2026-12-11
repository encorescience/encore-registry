"""Loading and measures for Sylwestrak, Jo, Vesuna et al. (2022) on DANDI:000302.

The dandiset holds 32 Neuropixels sessions (one NWB file each) of head-fixed mice in
the cue-reward task: units with spike times, CCFv3 region ids and the authors'
optotagging metrics, a trials table (cue onset, trial type), lick and reward
timestamps, and the laser pulse tables.

Where each parameter comes from. "Claims" is claims/sylwestrak-2022.yaml (its
header defines the shared methods Q, O, T, Z, R, B and K, taken from the Methods and
from the paper's code). "Code" is github.com/youngju-jo/YJ_neuropixels at commit
4c74ea3, the in vivo electrophysiology code the paper links (Data and code
availability).

- Unit selection Q: isi_violation < 0.5 and firing rate > 0.2 Hz (claims Q; Methods,
  Spike sorting; MHb_analysis.m lines 61 and 62).
- Tagging O: salt_p < 0.01 and spike_probability > 0.2 (claims O; MHb_analysis.m
  line 80). `salt_test` re-computes SALT from the pulse tables as process_session_MHb.m
  and salt.m do (trains of 10 ms pulses at power 5, 300 ms baseline, 15 ms test
  window, 1 ms bins).
- Trial types: 1 rewarded, 2 unrewarded, 3 miss, 0 perturbation (the trials table's
  own description; process_session_MHb.m).
- z-scoring Z: 10 ms bins over 0 to 10 s after the last trial, moving average over 20
  bins (MATLAB `smooth` makes an even span odd, so 19), the mean and population SD of
  the smoothed counts (process_session_MHb.m; claims Z).
- Windows: the 10 ms bins of bin_spikes.m are centred on multiples of 10 ms, so a
  window from a to b seconds that includes both end bins counts spikes in
  [a - 0.005, b + 0.005). The ramping baseline is bins 200 to 400 of the -4 to 7 s
  axis, centres -2.01 to -0.01 s (MHb_analysis.m line 211). The bootstrap windows
  use window_time2idx.m (centres -2.00 to 0.00 s and 5.00 to 7.00 s), and the
  recovery windows are bins 401 + 50(k-1) to 401 + 50k (stim_tau_MHb.m).
- Ramping R: last 71 rewarded trials of each session aligned to the session end
  (rows 430 to 500 of 500; MHb_analysis.m), 95% confidence interval of the slope
  (fit_ramping_MHb.m), population p = exp(-0.717 z - 0.416 z^2) (MHb_analysis.m
  line 221).
- Bootstrap B: session, then neuron, then trial, with replacement, 100 iterations
  (PSTH2_MHb.m). The seed is the claim's (docs/protocol.md). The drawn trials of all
  drawn neurons are stacked and averaged, so each drawn trial weighs the same and a
  session weighs by its units x trials (PSTH2_MHb.m lines 24 to 37:
  `rand_sess = randsample(num_sess,num_sess,true)`, then for each drawn session
  `rand_neuron = randsample(num_neuron,num_neuron,true)`, for each drawn neuron
  `rand_trial = randsample(num_trial,num_trial,true)` and
  `temp = [temp; dFR_bxt(rand_trial,:)]`, and `mean(temp,1)` per iteration).
- Split into halves (fig7i): align_MHb.m lines 14 to 18,
  `mid_trial = round(numel(TTL_trial)/2)`; the first half is `TTL_trial(1:mid_trial)`
  and the second `TTL_trial(mid_trial:end)`, so the middle trial is in both.
- Recovery K: paired signed-rank tests of 0.5 s windows against the 2 s baseline,
  Benjamini-Hochberg at 0.01 over all neurons and windows, recovery at the first run
  of three non-significant windows, reported as window index x 0.5 s
  (stim_tau_MHb.m lines 34 to 46: `adj_p_thres = 0.01`,
  `fdr_bh(p_TT,adj_p_thres,'pdep','no')`, `conti_crit = 3`, and
  `tau_N(idx_neuron) = idx_bin * tbin_size` at the first `idx_bin` whose three
  windows are all non-significant). By this convention a unit significant only in
  the first window gets 1.0 s; the start of the recovering window,
  (idx_bin - 1) x 0.5 s, is reported as well.
"""

from __future__ import annotations

import io
import json
import urllib.request

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy import stats

DANDISET = "000302"
VERSION = "0.260825.0031"
# The published version's own asset manifest, kept with the version on the archive's
# S3 bucket. The DANDI REST API returned errors on the day this entry was written, so
# the manifest is read directly; it lists the same assets with their blob URLs.
MANIFEST = f"https://dandiarchive.s3.amazonaws.com/dandisets/{DANDISET}/{VERSION}/assets.jsonld"
TREE_URL = ("https://raw.githubusercontent.com/cortex-lab/allenCCF/"
            "e5a57fe7e1c9fb333fec51c29a8471131c233a76/structure_tree_safe_2017.csv")

BIN = 0.010      # 10 ms bins (code)
HALF = BIN / 2


def _get(url: str, tries: int = 4) -> bytes:
    last = None
    for _ in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception as e:  # retried, then raised
            last = e
    raise last


def list_assets() -> pd.DataFrame:
    """The assets of the pinned version: path, subject, session, cohort, size, S3 URL."""
    assets = json.loads(_get(MANIFEST))
    rows = []
    for a in assets:
        url = [u for u in a["contentUrl"] if "s3.amazonaws.com" in u][0]
        p = a["path"]
        name = p.split("/")[1]
        rows.append(dict(path=p, subject=name.split("_")[0][4:], session=name.split("_")[1][4:],
                         size=a["contentSize"], url=url,
                         genotype=a["wasAttributedTo"][0].get("genotype")))
    return pd.DataFrame(rows).sort_values("path").reset_index(drop=True)


def structure_tree() -> pd.DataFrame:
    """structure_tree_safe_2017.csv of cortex-lab/allenCCF at the pinned commit."""
    return pd.read_csv(io.BytesIO(_get(TREE_URL)))


def descendants_of(tree: pd.DataFrame, acronym: str) -> set:
    """Ids of a structure and all structures below it in the tree."""
    sid = int(tree.loc[tree.acronym == acronym, "id"].iloc[0])
    return set(tree.loc[tree.structure_id_path.str.contains(f"/{sid}/"), "id"].astype(int))


def _s(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def load_session(url: str) -> dict:
    """Read one NWB file: units, spike times, trials, events, pulses, electrodes."""
    f = h5py.File(remfile.File(url), "r")
    u = f["units"]
    cols = ["probe_index", "unit_index", "channel_index", "region", "x", "y", "z",
            "avg_firing_rate", "isi_violation", "salt_p", "salt_I", "spike_probability"]
    units = pd.DataFrame({c: u[c][:] for c in cols})
    idx = u["spike_times_index"][:]
    st = u["spike_times"][:]
    spikes = np.split(st, idx[:-1])
    tr = f["intervals/trials"]
    trials = pd.DataFrame({"cue": tr["start_time"][:], "stop": tr["stop_time"][:],
                           "rt": tr["responseTime"][:], "type": tr["trial_type"][:].astype(int)})
    ev = f["processing/behavior/BehavioralEvents"]
    lick = ev["timestamp_lick/timestamps"][:]
    reward = ev["timestamp_reward/timestamps"][:]
    out = dict(units=units, spikes=spikes, trials=trials, lick=lick, reward=reward,
               genotype=_s(f["general/subject/genotype"][()]),
               subject=_s(f["general/subject/subject_id"][()]),
               description=_s(f["general/experiment_description"][()]),
               location=np.array([_s(x) for x in f["general/extracellular_ephys/electrodes/location"][:]]),
               n_spikes=len(st))
    for name in ("stim", "stimblock"):
        if f"intervals/{name}" in f:
            g = f[f"intervals/{name}"]
            out[name] = pd.DataFrame({k: g[k][:] for k in g.keys()
                                      if k not in ("id",) and g[k].ndim == 1})
    f.close()
    return out


def cohort_of(description: str) -> str:
    """The cohort, from the file's experiment description."""
    if "perturbation" in description:
        return "perturbation"
    if "septum" in description:
        return "septum"
    return "mhb"


def passes_q(units: pd.DataFrame) -> np.ndarray:
    """Unit selection Q (claims Q)."""
    return ((units.isi_violation < 0.5) & (units.avg_firing_rate > 0.2)).to_numpy()


def tagged(units: pd.DataFrame, salt_p=None, prob=None) -> np.ndarray:
    """Tagging O on the stored metrics, or on re-computed ones when given."""
    sp = units.salt_p.to_numpy() if salt_p is None else salt_p
    pr = units.spike_probability.to_numpy() if prob is None else prob
    with np.errstate(invalid="ignore"):
        return (sp < 0.01) & (pr > 0.2)


def window_counts(spk: np.ndarray, events: np.ndarray, a: float, b: float) -> np.ndarray:
    """Spikes in [event + a - 5 ms, event + b + 5 ms): the 10 ms bins centred a to b."""
    return np.searchsorted(spk, events + b + HALF) - np.searchsorted(spk, events + a - HALF)


def nbins(a: float, b: float) -> int:
    return int(round((b - a) / BIN)) + 1


def zstats(spk: np.ndarray, t_end: float) -> tuple[float, float]:
    """Mean and population SD of 10 ms counts smoothed over 19 bins, 0 to t_end (Z)."""
    n = int(round(t_end / BIN)) + 1
    k = np.floor((spk + HALF) / BIN).astype(np.int64)
    k = k[(k >= 0) & (k < n)]
    c = np.bincount(k, minlength=n).astype(float)
    span = 19
    h = span // 2
    cs = np.concatenate([[0.0], np.cumsum(c)])
    i = np.arange(n)
    w = np.minimum(np.minimum(i, n - 1 - i), h)   # MATLAB smooth shrinks the span at the ends
    sm = (cs[i + w + 1] - cs[i - w]) / (2 * w + 1)
    return float(sm.mean()), float(sm.std())


def salt_test(spk: np.ndarray, trains: np.ndarray, dt=0.001, wn=0.015, base=0.3):
    """SALT (salt.m, Kvitsiani et al. 2013) and spike probability, as process_session_MHb.m.

    trains: onset of each optotagging train (first pulse). Returns (p, I, probability).
    """
    nmbn = int(round(wn / dt))
    nb = int(round(base / dt))
    # baseline: 1 ms bins centred -300 to -1 ms; test: bins centred 0 to 14 ms
    def first_latency(t0, nwin_bins):
        # first bin index (1-based) with a spike in each window of nmbn bins
        lo = t0 - dt / 2
        out = np.zeros((len(t0), nwin_bins // nmbn), dtype=int)
        for j in range(nwin_bins // nmbn):
            a = lo + j * nmbn * dt
            i0 = np.searchsorted(spk, a)
            for r in range(len(t0)):
                if i0[r] < len(spk):
                    d = spk[i0[r]] - a[r]
                    if d < nmbn * dt:
                        out[r, j] = int(np.floor(d / dt)) + 1
        return out
    lat_b = first_latency(trains - base, nb)
    lat_t = first_latency(trains, nmbn)[:, :1]
    lat = np.concatenate([lat_b, lat_t], axis=1)
    kn = lat.shape[1]
    H = np.stack([np.bincount(lat[:, j], minlength=nmbn + 1)[: nmbn + 1] for j in range(kn)], axis=1).astype(float)
    H = H / H.sum(axis=0, keepdims=True)
    eps = np.finfo(float).eps

    def kl(P, Q):
        P = P + eps
        Q = Q + eps
        m = P * Q > 0
        P2, Q2 = P[m] / P[m].sum(), Q[m] / Q[m].sum()
        return np.sum(P2 * np.log(P2 / Q2))

    def jsd(P, Q):
        M = (P + Q) / 2
        return np.sqrt((kl(P, M) + kl(Q, M)) / 2 * 2)

    null = [jsd(H[:, a], H[:, b]) for a in range(kn - 1) for b in range(a + 1, kn - 1)]
    test = np.median([jsd(H[:, a], H[:, kn - 1]) for a in range(kn - 1)])
    null = np.array(null)
    p = np.mean(null >= test)
    I = test - np.median(null)
    # spike probability: a spike within (0, 15 ms) of the train onset
    i = np.searchsorted(spk, trains, side="right")
    nxt = np.where(i < len(spk), spk[np.minimum(i, len(spk) - 1)], np.inf)
    d = nxt - trains
    prob = np.mean((d > 0) & (d < wn))
    return p, I, prob


def tagging_trains(stimblock: pd.DataFrame) -> np.ndarray:
    """Optotagging trains: 10 ms pulses at power 5 (process_session_MHb.m)."""
    m = np.isclose(stimblock.width, 0.010) & np.isclose(stimblock.power, 5)
    return stimblock.start_time.to_numpy()[m]


def linfit_ci(y: np.ndarray, x: np.ndarray | None = None):
    """Least-squares line with the 95% CI of the slope (MATLAB fit 'poly1', confint)."""
    y = np.asarray(y, float)
    if x is None:
        x = np.arange(1, len(y) + 1, dtype=float)
    m = ~np.isnan(y)
    x, y = np.asarray(x, float)[m], y[m]
    r = stats.linregress(x, y)
    t = stats.t.ppf(0.975, len(x) - 2)
    return r.slope, r.stderr, (r.slope - t * r.stderr, r.slope + t * r.stderr), r.pvalue


def ramp_class(y: np.ndarray) -> int:
    """+1, -1 or 0 by whether the slope's 95% CI excludes zero (fit_ramping_MHb.m)."""
    s, se, (lo, hi), _ = linfit_ci(y)
    return 1 if lo > 0 else (-1 if hi < 0 else 0)


def code_p(slope: float, ci: tuple) -> float:
    """The population p of MHb_analysis.m: z from the CI, p = exp(-0.717 z - 0.416 z^2)."""
    sd = (ci[1] - ci[0]) / (2 * 1.96)
    z = abs(slope) / sd
    return float(np.exp(-0.717 * z - 0.416 * z ** 2))


def hier_boot(per_session: list, rng: np.random.Generator, nboot: int = 100) -> np.ndarray:
    """Hierarchical bootstrap of PSTH2_MHb.m on per-trial scalars.

    per_session: one (trials x neurons) array per session. Each iteration draws
    sessions, then neurons within each drawn session, then trials for each drawn
    neuron, all with replacement, and returns the mean of the drawn values.
    Several arrays of the same shape per session (a tuple) are drawn with the same
    indices, and a mean is returned for each.
    """
    multi = isinstance(per_session[0], tuple)
    sess = per_session if multi else [(a,) for a in per_session]
    k = len(sess[0])
    out = np.zeros((nboot, k))
    S = len(sess)
    for b in range(nboot):
        tot = np.zeros(k)
        cnt = 0
        for s in rng.integers(0, S, S):
            arrs = sess[s]
            T, N = arrs[0].shape
            nn = rng.integers(0, N, N)
            tt = rng.integers(0, T, (N, T))
            for j in range(k):
                tot[j] += arrs[j][tt, nn[:, None]].sum()
            cnt += N * T
        out[b] = tot / cnt
    return out if multi else out[:, 0]


def fdr_bh(p: np.ndarray, q: float) -> np.ndarray:
    """Benjamini-Hochberg over all entries of p (fdr_bh 'pdep'); True where significant."""
    flat = p.ravel()
    ok = ~np.isnan(flat)
    pv = flat[ok]
    order = np.argsort(pv)
    m = len(pv)
    thr = q * np.arange(1, m + 1) / m
    below = pv[order] <= thr
    h = np.zeros(m, bool)
    if below.any():
        kmax = np.max(np.nonzero(below)[0])
        h[order[: kmax + 1]] = True
    out = np.zeros(flat.shape, bool)
    out[ok] = h
    return out.reshape(p.shape)


def signrank(x: np.ndarray) -> tuple[float, float]:
    """Two-sided signed-rank test of x against zero, and the sign of its statistic.

    MATLAB signrank, as stim_tau_MHb.m calls it: zeros dropped, the normal
    approximation with continuity correction for n > 15 and the exact test below.
    """
    x = np.asarray(x, float)
    x = x[x != 0]
    if len(x) == 0:
        return 1.0, 0.0
    r = stats.rankdata(np.abs(x))
    w = r[x > 0].sum() - len(x) * (len(x) + 1) / 4
    method = "exact" if len(x) <= 15 else "approx"
    p = stats.wilcoxon(x, zero_method="wilcox", correction=True, method=method).pvalue
    return float(p), float(np.sign(w))


# Windows (seconds from the event), as the 10 ms bin centres they include (see above).
RAMP = (-2.01, -0.01)       # ramping baseline, bins 200 to 400 (MHb_analysis.m)
PRE = (-2.0, 0.0)           # bootstrap and recovery baseline (window_time2idx.m)
POST = (5.0, 7.0)           # integration window (PSTH2_MHb.m, Methods)
REC = [((k - 1) * 0.5, k * 0.5) for k in range(1, 15)]   # recovery windows (stim_tau_MHb.m)


def reduce_session(s: dict) -> dict:
    """Reduce one loaded session to what the analyses use.

    For every unit passing Q: z-score mean and SD (Z), re-computed SALT when the file
    has optotagging trains, and per-trial spike counts in the windows above, aligned
    to cue (or perturbation) onset. Also the per-trial counts used by the clock check
    (pre-cue, and after the first lick of the response).
    """
    u = s["units"].copy()
    tr = s["trials"]
    q = passes_q(u)
    u["q"] = q
    u["tag"] = tagged(u)
    u["location"] = [s["location"][int(c)] if 0 <= int(c) < len(s["location"]) else "?"
                     for c in u.channel_index]
    t_end = tr.cue.max() + 10
    trains = tagging_trains(s["stimblock"]) if "stimblock" in s else np.array([])
    rec_p, rec_I, rec_prob = (np.full(len(u), np.nan) for _ in range(3))
    zmu, zsd = np.full(len(u), np.nan), np.full(len(u), np.nan)
    qi = np.nonzero(q)[0]
    cue = tr.cue.to_numpy()
    resp = cue + tr.rt.to_numpy()
    counts = {k: np.zeros((len(tr), len(qi)), np.int32) for k in
              ["ramp", "pre", "post", "clk_pre", "clk_post"] + [f"rec{k}" for k in range(1, 15)]}
    for j, i in enumerate(qi):
        spk = s["spikes"][i]
        zmu[i], zsd[i] = zstats(spk, t_end)
        if len(trains):
            rec_p[i], rec_I[i], rec_prob[i] = salt_test(spk, trains)
        counts["ramp"][:, j] = window_counts(spk, cue, *RAMP)
        counts["pre"][:, j] = window_counts(spk, cue, *PRE)
        counts["post"][:, j] = window_counts(spk, cue, *POST)
        for k, (a, b) in enumerate(REC, 1):
            counts[f"rec{k}"][:, j] = window_counts(spk, cue, a, b)
        counts["clk_pre"][:, j] = window_counts(spk, cue, -2.5, -0.5)
        counts["clk_post"][:, j] = window_counts(spk, resp, 0.5, 2.5)
    u["zmu"], u["zsd"] = zmu, zsd
    u["salt_p_re"], u["salt_I_re"], u["prob_re"] = rec_p, rec_I, rec_prob
    out = {k: v for k, v in s.items() if k not in ("spikes", "units")}
    out.update(units=u, counts=counts, qi=qi, n_trains=len(trains), t_end=t_end,
               cohort=cohort_of(s["description"]))
    return out
