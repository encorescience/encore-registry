"""Loading and measures for the Neuropixels recordings of dandiset 000302.

Sylwestrak, Jo et al. (2022), Cell 185, 3568-3587, doi:10.1016/j.cell.2022.08.019.

Each NWB file holds one session: units after spike sorting (spike times, the CCF region id of
the unit's channel, firing rate and ISI violation metrics, and the SALT optotagging metrics), a
trials table whose `start_time` is cue onset and whose `trial_type` is 1 lick-reward, 2
lick-noreward, 3 no lick, 0 perturbation, lick and reward timestamps, and, in sessions with
optogenetics, the stimulation blocks and pulses. Files are streamed from the archive at the
pinned version; nothing is written to disk. Units are reduced to per-trial window means as
they load, so spike times are not kept.

Where the parameters come from. "Claims Q, O, T, Z, R, B, K" are the shared methods in the
header of claims/sylwestrak-2022.yaml, which cite the paper's Methods and its code
(github.com/youngju-jo/YJ_neuropixels at commit 4c74ea3, read for this attempt):

- `ISI_MAX = 0.5`, `FR_MIN = 0.2` Hz: claims Q (Methods, Spike sorting; MHb_analysis.m).
- `SALT_P_MAX = 0.01`, `SPIKE_PROB_MIN = 0.2`: claims O (MHb_analysis.m). The SALT p and spike
  probability are the values stored in the files, which process_session_MHb.m computed; the
  spike probability is recomputed here from the stimulation blocks as a check.
- 10 ms bins centred on -4 to 7 s from the event (`T_START`, `T_STOP`, `BIN`), as
  bin_spikes.m with countParam [-4 7 0.010 1] (align_MHb.m, align_across_trials_MHb.m).
- z-scoring, claims Z: the mean and SD of a unit's 10 ms counts from 0 to 10 s after the last
  trial, smoothed with a moving average (`Z_SMOOTH = 19` bins: bin_spikes.m calls MATLAB
  `smooth` with span 20, which MATLAB reduces to the odd span 19), SD normalised by N
  (`std(x, 1)` in process_session_MHb.m).
- Ramping baseline, claims R: bins 200 to 400 of align_across_trials_MHb.m (1-based), centred
  on -2.01 to -0.01 s; the last `N_LAST = 70` + 1 rewarded trials (MHb_analysis.m).
- Within-trial change, claims B: baseline bins at -2 to 0 s and the analysis window at 5 to 7
  s, both ends included (window_time2idx.m), 100 bootstrap iterations (PSTH2_MHb.m).
- Recovery time, claims K: 14 windows of 0.5 s from perturbation onset, each spanning 51 bins
  from bin 401 + 50 (k - 1) to 401 + 50 k (1-based, stim_tau_MHb.m), Benjamini-Hochberg at 0.01
  across neurons and windows, three non-significant windows in a row.
- Region groups: the region id is an Allen CCF id ("id" column of structure_tree_safe_2017.csv,
  the units table says). Groups follow region_update_MHb.m (a unit belongs to a group when the
  group is its structure or an ancestor), with the ontology file from
  github.com/cortex-lab/allenCCF at commit `CCF_COMMIT`, the file the code loads.
"""

from __future__ import annotations

import io
import zlib
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import stats
from scipy.ndimage import uniform_filter1d

DANDISET_ID = "000302"
DANDISET_VERSION = "0.260825.0031"
API = "https://api.dandiarchive.org/api"

CCF_COMMIT = "e5a57fe7e1c9fb333fec51c29a8471131c233a76"
CCF_URL = ("https://raw.githubusercontent.com/cortex-lab/allenCCF/"
           f"{CCF_COMMIT}/structure_tree_safe_2017.csv")
# region_update_MHb.m, in its order of precedence
GROUPS = ["VS", "fiber tracts", "MH", "LH", "LAT", "MED", "MTN", "ILM", "DORsm", "MB", "HIP",
          "MSC", "TRS", "LSX", "STR", "BST", "HY"]

ISI_MAX = 0.5
FR_MIN = 0.2
SALT_P_MAX = 0.01
SPIKE_PROB_MIN = 0.2

BIN = 0.010
T_START, T_STOP = -4.0, 7.0
CENTERS = np.round(np.arange(T_START, T_STOP + BIN / 2, BIN), 5)   # 1101 bin centres
EDGES = np.append(CENTERS - BIN / 2, CENTERS[-1] + BIN / 2)
Z_SMOOTH = 19
N_LAST = 70

# 0-based bin ranges, both ends included
RAMP_BASE = (199, 399)    # MATLAB 200:400, -2.01 to -0.01 s
PRE = (200, 400)          # window_time2idx([-2 0]), -2 to 0 s
POST = (900, 1100)        # window_time2idx([5 7]), 5 to 7 s
TAU_WINDOWS = [(400 + 50 * (k - 1), 400 + 50 * k) for k in range(1, 15)]
CLOCK_WINDOWS = [(round((t - T_START) / BIN), round((t + 0.5 - T_START) / BIN) - 1)
                 for t in np.arange(-4.0, 6.99, 0.5)]   # 0.5 s windows for the clock check


def seed(claim: str) -> int:
    """The claim's seed, as docs/protocol.md asks."""
    return zlib.crc32(f"sylwestrak-2022/{claim}".encode())


def assets() -> list[dict]:
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=200"
    out = requests.get(url, timeout=60).json()["results"]
    return sorted(out, key=lambda a: a["path"])


def s3_url(asset_id: str) -> str:
    r = requests.head(f"{API}/assets/{asset_id}/download/", allow_redirects=True, timeout=60)
    return r.url


def ontology() -> pd.DataFrame:
    st = pd.read_csv(io.StringIO(requests.get(CCF_URL, timeout=60).text))
    return st.set_index("id")


def region_group(ids, st: pd.DataFrame) -> list[str]:
    """Group of each CCF id as region_update_MHb.m assigns it (NA when none applies)."""
    acr_id = {a: i for i, a in st["acronym"].items()}
    gid = {g: acr_id[g] for g in GROUPS}
    out = []
    for i in ids:
        i = int(i)
        if i not in st.index:
            out.append("unknown")
            continue
        path = [int(p) for p in st.loc[i, "structure_id_path"].strip("/").split("/")]
        g = next((g for g in GROUPS if gid[g] in path), "NA")
        if g == "STR" and acr_id["LSX"] in path:
            g = "LSX"
        out.append(g)
    return out


def _text(v) -> str:
    v = v[()]
    return v.decode() if isinstance(v, bytes) else str(v)


def _cohort(description: str) -> str:
    if "perturbation" in description:
        return "perturbation"
    if "septum" in description:
        return "septum"
    return "MHb"


def bin_counts(spikes: np.ndarray, events: np.ndarray, edges: np.ndarray = EDGES) -> np.ndarray:
    """Spike counts in the bins `edges` around each event: trials x bins."""
    idx = np.searchsorted(spikes, events[:, None] + edges[None, :])
    return np.diff(idx, axis=1).astype(np.float32)


def zscore_stats(spikes: np.ndarray, t_end: float) -> tuple[float, float]:
    """Mean and SD of the smoothed 10 ms counts from 0 to t_end + 10 s (claims Z)."""
    centers = np.arange(0.0, t_end + 10 + BIN / 2, BIN)
    edges = np.append(centers - BIN / 2, centers[-1] + BIN / 2)
    counts = np.histogram(spikes, edges)[0].astype(float)
    sm = uniform_filter1d(counts, Z_SMOOTH, mode="nearest")
    return float(sm.mean()), float(sm.std())


def _wmean(c: np.ndarray, w: tuple[int, int]) -> np.ndarray:
    return c[:, w[0]:w[1] + 1].mean(axis=1)


def load_session(asset: dict, all_units: bool = False) -> dict:
    """Read one file and reduce each unit that passes claims Q to per-trial window means.

    Window means are mean counts per 10 ms bin; divide by BIN for spikes/s, or use the unit's
    `mu` and `sd` for z scores. With all_units, units failing Q are reduced too (flag `q`).
    """
    f = h5py.File(remfile.File(s3_url(asset["asset_id"])), "r")
    desc = _text(f["general/experiment_description"])
    tr = f["intervals/trials"]
    trials = pd.DataFrame({"cue": tr["start_time"][:], "stop": tr["stop_time"][:],
                           "trial_type": tr["trial_type"][:].astype(int),
                           "response_time": tr["responseTime"][:]})
    u = f["units"]
    cols = ["region", "channel_index", "avg_firing_rate", "isi_violation", "salt_p", "salt_I",
            "spike_probability", "x", "y", "z", "unit_index"]
    units = pd.DataFrame({c: u[c][:] for c in cols})
    units["region"] = units["region"].astype(np.int64)
    units["q"] = (units.isi_violation < ISI_MAX) & (units.avg_firing_rate > FR_MIN)
    units["tagged"] = (units.salt_p < SALT_P_MAX) & (units.spike_probability > SPIKE_PROB_MIN)
    loc = [x.decode() if isinstance(x, bytes) else str(x) for x in f["general/extracellular_ephys/electrodes/location"][:]]
    events = f["processing/behavior/BehavioralEvents"]
    s = {
        "path": asset["path"], "asset_id": asset["asset_id"],
        "subject": _text(f["general/subject/subject_id"]),
        "genotype": _text(f["general/subject/genotype"]),
        "date": _text(f["session_start_time"])[:10], "identifier": _text(f["identifier"]),
        "description": desc, "cohort": _cohort(desc), "trials": trials,
        "electrode_location": loc,
        "lick": events["timestamp_lick/timestamps"][:],
        "reward": events["timestamp_reward/timestamps"][:],
        "spike_count_total": int(u["spike_times"].shape[0]),
        "related": _text(f["general/related_publications"]) if "related_publications" in f["general"] else "",
    }
    for name in ("stimblock", "stim"):
        if name in f["intervals"]:
            g = f[f"intervals/{name}"]
            s[name] = pd.DataFrame({k: g[k][:] for k in g.keys() if k not in ("id",)
                                    and g[k].ndim == 1 and g[k].shape[0] == g["id"].shape[0]})
        else:
            s[name] = None
    idx_end = u["spike_times_index"][:].astype(np.int64)
    starts = np.concatenate([[0], idx_end[:-1]])
    keep = np.arange(len(units)) if all_units else np.flatnonzero(units.q.values)
    st_all = u["spike_times"]
    lo, hi = (int(starts[keep].min()), int(idx_end[keep].max())) if len(keep) else (0, 0)
    spk_all = st_all[lo:hi]
    f.close()

    cue = trials.cue.values
    t_end = float(cue[-1])
    sb = s["stimblock"]
    tag_trains = None
    if sb is not None:
        tag_trains = sb.start_time.values[(np.isclose(sb.width, 0.010)) & (sb.power == 5)]
    red = {k: [] for k in ["mu", "sd", "ramp_base", "pre", "post", "tau", "clock",
                           "first_spike_s", "sorted", "spike_prob_recomputed", "n_spikes"]}
    for i in keep:
        sp = spk_all[starts[i] - lo: idx_end[i] - lo]
        red["sorted"].append(bool(np.all(np.diff(sp) >= 0)))
        sp = np.sort(sp)
        red["n_spikes"].append(len(sp))
        red["first_spike_s"].append(float(sp[0]) if len(sp) else np.nan)
        mu, sd = zscore_stats(sp, t_end)
        red["mu"].append(mu)
        red["sd"].append(sd)
        c = bin_counts(sp, cue)
        red["ramp_base"].append(_wmean(c, RAMP_BASE))
        red["pre"].append(_wmean(c, PRE))
        red["post"].append(_wmean(c, POST))
        red["tau"].append(np.stack([_wmean(c, w) for w in TAU_WINDOWS], axis=1))
        red["clock"].append(np.stack([_wmean(c, w) for w in CLOCK_WINDOWS], axis=1))
        if tag_trains is not None and len(tag_trains):
            j = np.searchsorted(sp, tag_trains, side="right")
            nxt = np.where(j < len(sp), sp[np.minimum(j, len(sp) - 1)], np.inf)
            d = nxt - tag_trains
            red["spike_prob_recomputed"].append(float(np.mean((d > 0) & (d < 0.015))))
        else:
            red["spike_prob_recomputed"].append(np.nan)
    sel = units.iloc[keep].reset_index(drop=True)
    for k in ["mu", "sd", "first_spike_s", "sorted", "spike_prob_recomputed", "n_spikes"]:
        sel[k] = red[k]
    s["units"] = sel
    s["units_all"] = units
    shape0 = (len(cue), 0)
    s["ramp_base"] = np.stack(red["ramp_base"], axis=1) if len(keep) else np.zeros(shape0)
    s["pre"] = np.stack(red["pre"], axis=1) if len(keep) else np.zeros(shape0)
    s["post"] = np.stack(red["post"], axis=1) if len(keep) else np.zeros(shape0)
    s["tau"] = np.stack(red["tau"], axis=1) if len(keep) else np.zeros((len(cue), 0, 14))
    s["clock"] = np.stack(red["clock"], axis=1) if len(keep) else np.zeros((len(cue), 0, len(CLOCK_WINDOWS)))
    return s


def load_all(workers: int = 4) -> list[dict]:
    a = assets()
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(load_session, a))


def z(s: dict, window: str) -> np.ndarray:
    """Trials x units z scores of a window mean (claims Z)."""
    u = s["units"]
    return (s[window] - u.mu.values[None, :]) / u.sd.values[None, :]


def last_rewarded(values: np.ndarray, trial_type: np.ndarray, n_last: int = N_LAST) -> np.ndarray:
    """Rows of the last n_last + 1 rewarded trials, aligned to the session end (NaN above)."""
    v = values[trial_type == 1]
    out = np.full((n_last + 1, v.shape[1]), np.nan)
    v = v[-(n_last + 1):]
    out[-len(v):] = v
    return out


def slope_test(y: np.ndarray, x: np.ndarray | None = None) -> dict:
    """Linear fit of y on x (default trial index 1..n), as fit_ramping_MHb.m and MHb_analysis.m.

    Returns the slope, the 95% t interval (MATLAB confint), the class (+1 when the interval is
    above zero, -1 below, 0 otherwise), the code's p (exp(-0.717 z - 0.416 z^2) with
    SE = interval width / 3.92) and the regression's own two-sided t-test p.
    """
    y = np.asarray(y, float)
    if x is None:
        x = np.arange(1, len(y) + 1, dtype=float)
    ok = np.isfinite(y)
    x, y = np.asarray(x, float)[ok], y[ok]
    if len(y) < 3:
        return {"slope": np.nan, "lo": np.nan, "hi": np.nan, "cls": 0, "p_code": np.nan, "p_t": np.nan, "n": len(y)}
    r = stats.linregress(x, y)
    tq = stats.t.ppf(0.975, len(y) - 2)
    lo, hi = r.slope - tq * r.stderr, r.slope + tq * r.stderr
    se = (hi - lo) / (2 * 1.96)
    zz = abs(r.slope) / se if se > 0 else np.inf
    return {"slope": r.slope, "lo": lo, "hi": hi, "cls": int(lo > 0) - int(hi < 0),
            "p_code": float(np.exp(-0.717 * zz - 0.416 * zz ** 2)), "p_t": float(r.pvalue), "n": len(y)}


def hierarchical_bootstrap(blocks: list[np.ndarray], rng: np.random.Generator, nboot: int = 100) -> np.ndarray:
    """PSTH2_MHb.m: resample sessions, then neurons within a session, then trials for each
    neuron, all with replacement, and take the mean over all resampled rows.

    `blocks` holds one trials x neurons array per session, or trials x neurons x k for k
    quantities resampled together. Returns nboot x k means.
    """
    blocks = [b if b.ndim == 3 else b[:, :, None] for b in blocks]
    out = np.empty((nboot, blocks[0].shape[2]))
    for i in range(nboot):
        total, rows = 0.0, 0
        for si in rng.integers(0, len(blocks), len(blocks)):
            b = blocks[si]
            nt, nn = b.shape[0], b.shape[1]
            if nn == 0 or nt == 0:
                continue
            neur = rng.integers(0, nn, nn)
            tri = rng.integers(0, nt, (nn, nt))
            total = total + b[tri, neur[:, None], :].sum(axis=(0, 1))
            rows += nn * nt
        out[i] = total / rows
    return out


def signrank_p(x: np.ndarray) -> tuple[float, float]:
    """Two-sided Wilcoxon signed-rank p and the sign of the effect (MATLAB signrank, zeros
    dropped, normal approximation for more than 15 trials; p = 1 when every value is 0)."""
    x = x[np.isfinite(x)]
    if np.all(x == 0) or len(x) == 0:
        return 1.0, 0.0
    method = "exact" if np.count_nonzero(x) <= 15 else "approx"
    r = stats.wilcoxon(x, zero_method="wilcox", method=method)
    nz = x[x != 0]
    ranks = stats.rankdata(np.abs(nz))
    w_plus = ranks[nz > 0].sum()
    return float(r.pvalue), float(np.sign(w_plus - len(nz) * (len(nz) + 1) / 4))


def recovery_time(s_list: list[dict], unit_masks: list[np.ndarray], fdr: float = 0.01, run: int = 3):
    """stim_tau_MHb.m on perturbation trials (claims K). Returns a DataFrame with one row per
    unit: the p and sign of each 0.5 s window, FDR decisions, and the recovery time."""
    from statsmodels.stats.multitest import multipletests
    rows, P, S = [], [], []
    for s, m in zip(s_list, unit_masks):
        t0 = s["trials"].trial_type.values == 0
        base = s["pre"][t0][:, m] / BIN
        win = s["tau"][t0][:, m, :] / BIN
        d = win - base[:, :, None]
        for j, ui in enumerate(np.flatnonzero(m)):
            ps, sg = zip(*[signrank_p(d[:, j, k]) for k in range(d.shape[2])])
            P.append(ps)
            S.append(sg)
            rows.append({"session": s["identifier"], "unit": int(s["units"].unit_index.iloc[ui]),
                         "tagged": bool(s["units"].tagged.iloc[ui])})
    P, S = np.array(P), np.array(S)
    h = multipletests(P.ravel(), alpha=fdr, method="fdr_bh")[0].reshape(P.shape)
    tau = np.full(len(P), np.nan)
    for i in range(len(P)):
        for k in range(P.shape[1] - run + 1):
            if not h[i, k:k + run].any():
                tau[i] = (k + 1) * 0.5
                break
    df = pd.DataFrame(rows)
    df["tau"] = tau
    df["modulated"] = h.any(axis=1)
    df["sig_up_first"] = h[:, 0] & (S[:, 0] > 0)
    df["any_up"] = (h & (S > 0)).any(axis=1)
    df["any_down"] = (h & (S < 0)).any(axis=1)
    return df, P, S, h
