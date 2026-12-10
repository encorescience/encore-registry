"""Loading and per-session measures for Xiao, Sharma, Kreiman & Livingstone (2024) on DANDI:000628.

The dandiset holds three NWB files per session: `<ses>.nwb` (spike rasters at 1 ms, one column
per unit, with unit names only), `<ses>_image.nwb` (presentations, trials, ClusterFix fixations
and saccades, image file names, image size) and `<ses>_behavior.nwb` (raw eye traces, not used).
Files are streamed from the archive with remfile and h5py at the pinned version.

Where each parameter comes from (C = the claims file, which cites the paper or its code;
P = the paper or its code, cited here; A = an assumption; S = a standard choice that cannot
change a result):

- Eye-tracker lag subtracted from fixation times, per rig and tracker (C, shared method F; the
  code's db/sess_rig_info.csv and db/rig_eye_latency.csv; script_0a).
- Fixations in presentations, zeroth fixation clipped to onset (C, F; script_0a).
- Selected fixations: duration >= 100 ms, inside the image, >= 500 ms from the recording's ends
  (C, F; script_0c).
- Unit stability, first against second half (Methods, main) and second half against the whole
  session (script_0a, variant); threshold 50% (C, U). "Differing by more than 50%" is taken as the
  second-half rate outside 0.5 to 1.5 times the first-half rate (A: the Methods give no base for
  the percentage; the first half is taken as the base, as the code takes the whole session).
- Response window: 200 ms from the unit's latency, latency lower-bounded at 40 ms (C, V and L;
  script_2d). Latency from the code's db/per_unit_latency-fix_on.csv.gz (C, L reading b) or from
  the region defaults alone (C, L reading c).
- Return pairs within 1 dva on the same image; at most 10,000 pairs, a random subset, with the
  order inside each pair randomised (C, S; lib/self_consistency.py).
- Decorrelation: the nonpaired fixations within 100 ms of the saccade at least 4 dva apart
  (C, S; script_2a).
- Self-consistency time courses: 50-ms windows every 25 ms from -375 to 375 ms (C, T, Methods
  reading), and the code's reading, a centred 50-ms moving average sampled every 10 ms from -375 to
  375 ms (C, T; script_0b uniform_filter1d with size 50, script_2a t_step 10). Both readings use the
  same pairs. Spike counts in the windows are stored as uint8 (Pearson r does not depend on the
  scale; S).
- Image-onset PSTH: 200-ms windows every 50 ms from -500 ms to 500 ms after the modal duration,
  presentations of the modal duration only, modal duration from durations rounded to 100 ms
  above 200 ms (C fig1g; script_3b).
- Fig. 4c trial-level self-consistency (script_3a): sessions with a modal duration of 1.5 s,
  presentations of that duration holding a selected fixation, 200-ms windows centred every 50 ms
  from -100 ms to 100 ms after offset; two presentations are paired in a window when two selected
  fixations overlapping the window, one in each, form a return pair (within 1 dva) or a distant
  pair (same image, more than 8 dva); same-image pairs are all pairs of presentations of one image.
  At most 10,000 pairs, a random subset, with a random order in each pair (C fig4c; script_3a).
- Region of a unit: bank = (channel - 1) // 32 from the unit name, region from
  db/bank_array_regions.csv per session and bank (C, regions; lib/summary_utils.annotate_unit_df).
"""
import re

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy.spatial.distance import pdist

DANDISET = "000628"
VERSION = "0.240501.1912"
API = "https://api.dandiarchive.org/api"
CODE_REPO = "https://github.com/willwx/free_viewing"
CODE_COMMIT = "8b0c4af8e93d2855696dd46644ba107660038ae3"
RAW = f"https://raw.githubusercontent.com/willwx/free_viewing/{CODE_COMMIT}/"

REGIONS = ["V1", "V2", "V4", "PIT", "CIT", "AIT"]
# Methods, Per-neuron parameter estimates: default latency per region (C, L).
REGION_DEFAULT_LATENCY = {"V1": 40, "V2": 40, "V4": 50, "PIT": 65, "CIT": 80, "AIT": 100}
TC_TIMES = np.arange(-375, 376, 25)  # centres of the 50-ms windows (C, T, Methods)
TC10_TIMES = np.arange(-375, 376, 10)  # the code's 10-ms sampling (C, T, script_2a)
TC_HALF = 25
MAX_PAIRS = 10000


# --------------------------------------------------------------------------- archive
def list_assets():
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        j = r.json()
        out += j["results"]
        url = j["next"]
    return out


def s3_url(asset_id):
    r = requests.get(f"{API}/assets/{asset_id}/download/", allow_redirects=False, timeout=60)
    return r.headers["Location"]


def open_asset(asset_id):
    return h5py.File(remfile.File(s3_url(asset_id)), "r")


def session_table(assets):
    """One row per session: subject, session start, and the three asset ids."""
    rows = {}
    for a in assets:
        p = a["path"]
        m = re.match(r"sub-(\w+)/sub-\w+_ses-(\d{8}T\d{6})(_image|_behavior)?\.nwb$", p)
        kind = (m.group(3) or "_main")[1:]
        key = (m.group(1), m.group(2))
        rows.setdefault(key, {"subject": m.group(1), "ses": m.group(2)})
        rows[key][kind] = a["asset_id"]
        rows[key][kind + "_size"] = a["size"]
    df = pd.DataFrame(rows.values()).sort_values(["subject", "ses"]).reset_index(drop=True)
    return df


def raster_unit_names(asset_id):
    with open_asset(asset_id) as f:
        return tuple(f["processing/ecephys/unit_names/unit_name"][()].astype(str))


def map_code_sessions(sessions, code_units):
    """Match dandiset sessions to the code's session names (subject + yymmdd, with a suffix
    _1, _2 ... when a day has several). The file names carry the date and time, the code's names
    the date only. A day with one session on each side is matched directly. On a day with several,
    each dandiset session is matched to the code session whose unit list (db/units.csv.gz) equals
    the raster's unit names; when that does not decide, by time order. Returns the code names
    and how each was matched."""
    code_names = pd.Series(sorted(code_units))
    code_day = code_names.str[:8]
    out = pd.Series(index=sessions.index, dtype=object)
    how = pd.Series(index=sessions.index, dtype=object)
    sessions = sessions.assign(day=sessions.subject + sessions.ses.str[2:8])
    for day, g in sessions.groupby("day"):
        g = g.sort_values("ses")
        cands = list(code_names[code_day == day])
        if len(g) == 1 and len(cands) == 1:
            out[g.index[0]], how[g.index[0]] = cands[0], "single"
            continue
        left = list(cands)
        for idx in g.index:
            names = raster_unit_names(g.loc[idx, "main"])
            hits = [c for c in left if tuple(code_units[c]) == names]
            if len(hits) == 1:
                out[idx], how[idx] = hits[0], "unit names"
                left.remove(hits[0])
        rest = [i for i in g.index if pd.isna(out[i])]
        if len(rest) == len(left):
            for idx, c in zip(rest, sorted(left)):
                out[idx], how[idx] = c, "time order"
    return out, how


# --------------------------------------------------------------------------- code tables
def load_code_tables():
    """Tables of the paper's code repository at the pinned commit (an input; see the record)."""
    rd = lambda p, **k: pd.read_csv(RAW + p, **k)
    return dict(
        regions=rd("db/bank_array_regions.csv"),
        units=rd("db/units.csv.gz"),
        latency=rd("db/per_unit_latency-fix_on.csv.gz"),
        rig=rd("db/sess_rig_info.csv", keep_default_na=False),
        rig_latency=rd("db/rig_eye_latency.csv", keep_default_na=False),
        vsel=rd("db/unit_sel/visually_selective.csv.gz"),
        fsel=rd("db/unit_sel/fixation_selective.csv.gz"),
    )


def eye_latency(code_sess, tables):
    """Tracker lag in ms for a session, as script_0a reads it."""
    row = tables["rig"].set_index("Name").loc[code_sess]
    tracker = str(row["Eye tracker"]).split(" ")[-1] or "None"
    rl = tables["rig_latency"].astype({"Rig": int})
    rl = rl.set_index(["Rig", "Tracker"])
    return float(rl.loc[(int(row["Rig"]), tracker), "Latency"])


def unit_bank(name):
    return (int(re.search(r"\d+", name).group()) - 1) // 32


# --------------------------------------------------------------------------- behaviour
def read_image_file(f):
    """Presentations, trials and fixations of one `_image.nwb` file, as stored."""
    stim_desc = f["general/stimulus"][()].decode()
    ppd = stim_desc.split("pix per degree")[0].split("[")[-1].strip("] ").split(",")
    ppd = np.array(list(map(float, ppd)))
    size_px = f["stimulus/templates/stimuli/dimension"][()]
    files = f["stimulus/templates/stimuli/external_file"][()].astype(str)
    pr = f["intervals/presentations"]
    pres = pd.DataFrame({
        "trial": pr["trial_id"][()].astype(int),
        "t0": pr["start_time"][()], "t1": pr["stop_time"][()],
        "x": pr["position"][:, 0], "y": pr["position"][:, 1],
        "image": files[f["stimulus/presentation/presentations/data"][()].astype(int)],
    })
    fx = f["processing/behavior/fixations"]
    fix = pd.DataFrame({k: fx[v][()] for k, v in
                        dict(t0="start_time", t1="stop_time", trial="trial_id", sx="x", sy="y").items()})
    fix["trial"] = fix["trial"].astype(int)
    sc = f["processing/behavior/saccades"]
    sac = pd.DataFrame({"t0": sc["start_time"][()], "t1": sc["stop_time"][()]})
    tr = f["intervals/trials"]
    trials = pd.DataFrame({"t0": tr["start_time"][()], "t1": tr["stop_time"][()],
                           "error": tr["error_code"][()]})
    return dict(stim_desc=stim_desc, ppd=ppd, size_px=size_px,
                size_dva=np.round(size_px / ppd, 1), pres=pres, fix=fix, sac=sac, trials=trials)


def fixation_table(img, lag_ms):
    """Fixations during presentations, as script_0a builds them. Times in ms."""
    fix, pres = img["fix"].copy(), img["pres"].set_index("trial")
    fix[["t0", "t1"]] -= lag_ms / 1e3
    fix = fix[fix["trial"].isin(pres.index)]
    p = pres.loc[fix["trial"]]
    keep = ((fix["t1"].values - p["t0"].values) > 0) & ((fix["t0"].values - p["t1"].values) <= 0)
    fix = fix[keep].copy()
    p = pres.loc[fix["trial"]]
    zeroth = fix["t0"].values <= p["t0"].values
    fix.loc[zeroth, "t0"] = p.loc[zeroth, "t0"].values
    fix["rx"] = fix["sx"].values - p["x"].values
    fix["ry"] = fix["sy"].values - p["y"].values
    fix["image"] = p["image"].values
    fix["pres_t0"] = p["t0"].values * 1e3
    fix = fix.sort_values(["trial", "t0"]).reset_index(drop=True)
    fix["ord"] = fix.groupby("trial").cumcount()
    has0 = fix.groupby("trial")["t0"].transform("min").values <= fix["pres_t0"].values / 1e3
    fix.loc[~has0, "ord"] += 1  # order starts at 1 in trials without a zeroth fixation
    fix[["t0", "t1"]] *= 1e3
    fix["dur"] = fix["t1"] - fix["t0"]
    prev = np.full(len(fix), -1)
    same = (fix["trial"].values[1:] == fix["trial"].values[:-1])
    prev[1:][same] = np.arange(len(fix) - 1)[same]
    fix["prev"] = prev
    return fix


def select_fixations(fix, size_dva, duration_ms, min_dur=100, t_margin=500):
    m = (fix["dur"] >= min_dur) & (fix["t0"] >= t_margin) & (fix["t1"] <= duration_ms - t_margin)
    inside = (np.abs(fix["rx"]) < size_dva[0] / 2) & (np.abs(fix["ry"]) < size_dva[1] / 2)
    return np.nonzero((m & inside).values)[0]


def select_saccades(fix, fix_sel):
    """Pairs (previous, current) of selected fixations (script_0c)."""
    cur = fix_sel[fix["prev"].values[fix_sel] >= 0]
    prv = fix["prev"].values[cur]
    m = np.isin(prv, fix_sel)
    return np.array([prv[m], cur[m]])


def presentation_duration(pres, dur_res=100, min_dur=200):
    """Modal presentation duration as script_3b computes it, in ms."""
    durs = np.round((pres["t1"] - pres["t0"]).values * 1e3 / dur_res) * dur_res
    d = durs[durs > min_dur]
    if not d.size:
        return np.nan
    return float(round(pd.Series(d).mode().values.mean() / dur_res) * dur_res)


# --------------------------------------------------------------------------- pairs
def return_pairs(imids, pos, thres, distant=False):
    """Pairs of fixations on the same image within `thres` dva (lib/self_consistency)."""
    out = []
    order = np.argsort(imids, kind="stable")
    ims = imids[order]
    bounds = np.flatnonzero(np.r_[True, ims[1:] != ims[:-1], True])
    for a, b in zip(bounds[:-1], bounds[1:]):
        idc = order[a:b]
        if len(idc) < 2:
            continue
        d = pdist(pos[idc])
        m = d > thres if distant else d <= thres
        i0, i1 = np.triu_indices(len(idc), k=1)
        out.append(np.array([idc[i0[m]], idc[i1[m]]]))
    if not out:
        return np.empty((0, 2), int)
    return np.concatenate(out, axis=1).T


def decorrelate(pairs, cond, fix, sacc, min_sep=4, win=100):
    """Keep pairs whose nonpaired fixations within `win` ms of the saccade are >= min_sep apart
    (script_2a). `pairs` index the saccades; cond is 'current' or 'previous'."""
    if not len(pairs):
        return pairs
    trial = fix["trial"].values
    t0, t1 = fix["t0"].values, fix["t1"].values
    xy = fix[["rx", "ry"]].values
    ordv = fix["ord"].values
    keep = np.ones(len(pairs), bool)
    by_trial = {k: np.asarray(v) for k, v in fix.groupby("trial").indices.items()}
    for k, (a, b) in enumerate(pairs):
        if cond == "previous":  # compare the current fixations and those that follow
            i0, i1 = sacc[1, a], sacc[1, b]
            g0 = by_trial[trial[i0]]
            g0 = g0[(ordv[g0] >= ordv[i0]) & (t0[g0] <= t0[i0] + win)]
            g1 = by_trial[trial[i1]]
            g1 = g1[(ordv[g1] >= ordv[i1]) & (t0[g1] <= t0[i1] + win)]
        else:  # compare the previous fixations and those that precede
            i0, i1 = sacc[0, a], sacc[0, b]
            g0 = by_trial[trial[i0]]
            g0 = g0[(ordv[g0] <= ordv[i0]) & (t1[g0] > t1[i0] - win)]
            g1 = by_trial[trial[i1]]
            g1 = g1[(ordv[g1] <= ordv[i1]) & (t1[g1] > t1[i1] - win)]
        if len(g0) and len(g1):
            d = np.linalg.norm(xy[g0][:, None] - xy[g1][None], axis=-1).min()
            keep[k] = d >= min_sep
    return pairs[keep]


def subsample_pairs(pairs, rng, max_pairs=MAX_PAIRS):
    """At most `max_pairs` pairs, a random subset, and a random order inside each pair."""
    if len(pairs) > max_pairs:
        pairs = pairs[np.sort(rng.choice(len(pairs), max_pairs, replace=False))]
    flip = rng.integers(2, size=len(pairs)).astype(bool)
    pairs = pairs.copy()
    pairs[flip] = pairs[flip, ::-1]
    return pairs


def pearson_cols(x, y):
    """Pearson r per column (last axis) between x and y of shape (n, ..., units)."""
    if len(x) < 2:
        return np.full(x.shape[1:], np.nan)
    xm = x - x.mean(0)
    ym = y - y.mean(0)
    den = np.sqrt((xm ** 2).mean(0) * (ym ** 2).mean(0))
    with np.errstate(invalid="ignore", divide="ignore"):
        r = (xm * ym).mean(0) / den
    return np.where(den > 0, r, np.nan)


def pair_r(resps, pairs):
    if len(pairs) < 2:
        return np.full(resps.shape[1:], np.nan)
    return pearson_cols(resps[pairs[:, 0]], resps[pairs[:, 1]])


def perm_p_rsc(resps, pairs, rng, n_perm):
    """One-tailed permutation P of r > 0, shuffling the partner of each pair
    (lib/self_consistency.pairwise_self_consistency)."""
    if len(pairs) < 2:
        return np.full(resps.shape[1:], np.nan)
    x = resps[pairs[:, 0]].astype(np.float64)
    y = resps[pairs[:, 1]].astype(np.float64)
    x = x - x.mean(0); y = y - y.mean(0)
    den = np.sqrt((x ** 2).mean(0) * (y ** 2).mean(0))
    with np.errstate(invalid="ignore", divide="ignore"):
        x = (x / den).astype(np.float32); y = (y / den).astype(np.float32)
    # float32 products (S: the permuted and the observed r are computed the same way)
    r0 = np.einsum("iu,iu->u", x, y) / len(x)
    cnt = np.zeros(r0.shape)
    for _ in range(n_perm):
        cnt += np.einsum("iu,iu->u", x, y.take(rng.permutation(len(y)), axis=0)) / len(x) >= r0
    p = np.maximum(cnt / n_perm, 1 / (n_perm + 1))
    p[~np.isfinite(r0)] = np.nan
    return p


def perm_p_diff(resps, pairs0, pairs1, rng, n_perm, chunk=250):
    """One-tailed permutation P of r(pairs0) > r(pairs1), permuting pairs between the two
    sets (lib/self_consistency.pairwise_self_consistency_perm_test, unpaired). The pair
    orientation is kept as drawn; r of each permuted set comes from its sums of x, y, x2, y2
    and xy, taken with one matrix product per chunk of permutations."""
    if len(pairs0) < 2 or len(pairs1) < 2:
        return np.full(resps.shape[1:], np.nan)
    allp = np.concatenate([pairs0, pairs1])
    n0, n = len(pairs0), len(allp)
    x = resps[allp[:, 0]].astype(np.float64)
    y = resps[allp[:, 1]].astype(np.float64)
    M = np.concatenate([x, y, x * x, y * y, x * y], axis=1)  # (n, 5u)
    u = x.shape[1]

    def r_from(sums, k):
        sx, sy, sxx, syy, sxy = (sums[..., i * u:(i + 1) * u] / k for i in range(5))
        with np.errstate(invalid="ignore", divide="ignore"):
            return (sxy - sx * sy) / np.sqrt((sxx - sx ** 2) * (syy - sy ** 2))

    tot = M.sum(0)
    s0 = M[:n0].sum(0)
    d0 = r_from(s0, n0) - r_from(tot - s0, n - n0)
    cnt = np.zeros(u)
    done = 0
    while done < n_perm:
        k = min(chunk, n_perm - done)
        ind = np.zeros((k, n))
        for i in range(k):
            ind[i, rng.permutation(n)[:n0]] = 1
        s = ind @ M
        cnt += (r_from(s, n0) - r_from(tot - s, n - n0) >= d0).sum(0)
        done += k
    p = np.maximum(cnt / n_perm, 1 / (n_perm + 1))
    p[~np.isfinite(d0)] = np.nan
    return p


def tc_r(TC, pairs, chunk=16):
    """pair_r for each time bin of TC (fixations, bins, units), in float32, `chunk` bins at a time."""
    if len(pairs) < 2:
        return np.full(TC.shape[1:], np.nan, np.float32)
    out = []
    for k0 in range(0, TC.shape[1], chunk):
        out.append(pearson_cols(TC[pairs[:, 0], k0:k0 + chunk].astype(np.float32),
                                TC[pairs[:, 1], k0:k0 + chunk].astype(np.float32)))
    return np.concatenate(out)


def p_from_r(r, n):
    """One-tailed P of r > 0 from the t distribution with n - 2 degrees of freedom."""
    from scipy import stats
    with np.errstate(invalid="ignore", divide="ignore"):
        t = r * np.sqrt((n - 2) / (1 - r ** 2))
    return stats.t.sf(t, n - 2)


# --------------------------------------------------------------------------- rasters
def window_counts(cs, starts, width):
    """Spike count in [start, start + width) ms from cumulative spike counts."""
    s = np.clip(np.round(starts).astype(np.int64), 0, len(cs) - 1)
    e = np.clip(s + width, 0, len(cs) - 1)
    return cs[e] - cs[s]


def window_rates(cs, starts, width):
    """Mean rate (spikes/s) in [start, start + width) ms from cumulative spike counts."""
    return window_counts(cs, starts, width) * (1000.0 / width)


def bky(p, q=0.01):
    """Two-stage Benjamini-Krieger-Yekutieli FDR (statsmodels 'fdr_tsbky', as stats_utils)."""
    from statsmodels.stats.multitest import multipletests
    p = np.asarray(p, float)
    rej = np.zeros(p.shape, bool)
    m = np.isfinite(p)
    if m.any():
        rej[m] = multipletests(p[m], alpha=q, method="fdr_tsbky")[0]
    return rej


def hier_mean(values, groups, stat=np.nanmean):
    """Mean over units per group (monkey), then over groups. values (..., n_units)."""
    gs = np.unique(groups)
    return stat(np.array([stat(values[..., groups == g], axis=-1) for g in gs]), axis=0)


def hier_boot(values, groups, rng, n_boot=1000, stat=np.nanmean):
    """Bootstrap over monkeys, then over units in each monkey (stats_utils.hier_center_boots)."""
    gs = np.unique(groups)
    per = {g: values[..., groups == g] for g in gs}
    out = []
    for _ in range(n_boot):
        ks = rng.choice(gs, len(gs))
        out.append(stat(np.array([stat(per[k][..., rng.integers(0, per[k].shape[-1], per[k].shape[-1])],
                                       axis=-1) for k in ks]), axis=0))
    return np.array(out)


def hier_perm(diff, groups, rng, n_perm=10000, alternative="greater", chunk=500):
    """Sign-flip test of the mean difference per monkey, then over monkeys
    (stats_utils.hier_perm_test). diff (bins, n_units), without missing values. Returns P per
    bin for `alternative` ('greater', 'less' or 'both'), or a dict of all three when
    alternative is None. The null means come from one matrix product per chunk."""
    gs = np.unique(groups)
    per = [diff[..., groups == g] for g in gs]
    h1 = np.mean([v.mean(-1) for v in per], 0)
    cnt = {"greater": np.zeros(h1.shape), "less": np.zeros(h1.shape), "both": np.zeros(h1.shape)}
    done = 0
    while done < n_perm:
        k = min(chunk, n_perm - done)
        h0 = np.mean([(rng.choice([-1.0, 1.0], (k, v.shape[-1])) @ v.T) / v.shape[-1] for v in per], 0)
        cnt["greater"] += (h0 >= h1).sum(0)
        cnt["less"] += (h0 <= h1).sum(0)
        cnt["both"] += (np.abs(h0) >= np.abs(h1)).sum(0)
        done += k
    ps = {k: np.maximum(v / n_perm, 1 / (n_perm + 1)) for k, v in cnt.items()}
    return ps if alternative is None else ps[alternative]


def exclude_rare(subjects, regions, frac=0.05):
    """Drop monkeys with fewer than `frac` of the median unit count per region
    (summary_utils.select_units)."""
    df = pd.DataFrame({"s": subjects, "r": regions})
    cts = df.groupby(["r", "s"]).size()
    med = cts.groupby("r").transform("median")
    rare = set(cts[(cts / med) < frac].index)
    return np.array([(r, s) not in rare for s, r in zip(subjects, regions)], dtype=bool)


# --------------------------------------------------------------------------- one session
def trial_level_pairs(sf, pres, tr_sel, ts, half=100):
    """script_3a: per window centre in ts, the presentation pairs (indices into tr_sel) for the
    return and distant rules, and the same-image presentation pairs. sf: selected fixations."""
    tr_index = pd.Series(np.arange(len(tr_sel)), index=pres["trial"].values[tr_sel])
    f = sf[sf["trial"].isin(tr_index.index)]
    ritr = tr_index.loc[f["trial"]].values
    t0 = f["t0"].values - f["pres_t0"].values
    t1 = t0 + f["dur"].values
    imids, pos = f["image"].values, f[["rx", "ry"]].values
    rules = dict(ret=return_pairs(imids, pos, 1.0), dist=return_pairs(imids, pos, 8.0, distant=True))
    out = {}
    for k, pairs in rules.items():
        per = []
        for t in ts:
            ok = (t0 < t + half) & (t1 >= t - half)
            pp = ritr[pairs[ok[pairs[:, 0]] & ok[pairs[:, 1]]]] if len(pairs) else np.empty((0, 2), int)
            pp = pp[pp[:, 0] != pp[:, 1]]
            per.append(np.unique(pp, axis=0) if len(pp) else pp)
        out[k] = per
    out["same"] = return_pairs(pres["image"].values[tr_sel], np.zeros((len(tr_sel), 2)), 1.0)
    return out


def process_session(row, tables, seed, n_perm=0, n_perm_diff=0, example=None, extra_seeds=(), seeds_4c=()):
    """All per-unit and per-fixation measures of one session.

    row: a row of session_table with its code session name `code`.
    seed: the generator seed for random pair subsets and permutations; a sequence such as
        (claim seed, session index) is passed to numpy as entropy.
    extra_seeds: further seeds under which the 200-ms self-consistency (return and same-image)
        is recomputed, for the seed check (no permutations).
    seeds_4c: seeds of the Fig. 4c pair subsets, the claim's first (sessions with 1.5-s
        presentations only).
    n_perm: permutations for the test of r > 0 (0 to skip).
    n_perm_diff: permutations for the test of return against same-image r (0 to skip).
    example: a unit name for the Fig. 3e example, or None.
    """
    rng = np.random.default_rng(seed)
    code = row["code"]
    with open_asset(row["image"]) as f:
        img = read_image_file(f)
    lag = eye_latency(code, tables)
    with open_asset(row["main"]) as f:
        d = f["processing/ecephys/rasters/data"]
        st = f["processing/ecephys/rasters/starting_time"]
        raster_t0, raster_rate = float(st[()]), float(st.attrs["rate"])
        names = f["processing/ecephys/unit_names/unit_name"][()].astype(str)
        T, nu = d.shape
        fix = fixation_table(img, lag)
        fsel = select_fixations(fix, img["size_dva"], T)
        sacc = select_saccades(fix, fsel)
        pres = img["pres"]
        mode_dur = presentation_duration(pres)
        durs_ms = np.round((pres["t1"] - pres["t0"]).values * 1e3 / 100) * 100
        pres_sel = np.nonzero(durs_ms == mode_dur)[0]
        psth_t = np.arange(-500, (mode_dur if np.isfinite(mode_dur) else 0) + 500, 50)
        # latency per unit
        lat = tables["latency"].query("Session == @code").set_index("Name")["Latency"]
        reg = tables["regions"].query("Session == @code").set_index("Bank")["Region"]
        banks = np.array([unit_bank(n) for n in names])
        regions = np.array([reg.get(b, None) for b in banks], dtype=object)
        lat_b = np.array([lat.get(n, np.nan) for n in names], float)
        lat_c = np.array([REGION_DEFAULT_LATENCY.get(r, np.nan) for r in regions], float)
        lat_b = np.clip(lat_b, 40, None)
        # fixation sets
        t_fix = fix["t0"].values[fsel]
        t_cur = fix["t0"].values[sacc[1]]
        nsel, nsac = len(fsel), sacc.shape[1]
        R_b = np.full((nsel, nu), np.nan, np.float32)
        R_c = np.full((nsel, nu), np.nan, np.float32)
        TC = np.zeros((nu, nsac, len(TC_TIMES)), np.uint8)  # unit first while filling
        TC10 = np.zeros((nu, nsac, len(TC10_TIMES)), np.uint8)
        PSTH = np.full((len(psth_t), nu), np.nan, np.float32)
        ex = {}
        do4c = mode_dur == 1500 and len(seeds_4c)
        if do4c:
            ts4c = np.arange(-100, mode_dur + 100, 50)
            tr4c = pres_sel[np.isin(pres["trial"].values[pres_sel], fix["trial"].values[fsel])]
            R4c = np.zeros((nu, len(tr4c), len(ts4c)), np.float32)
            t0_4c = pres["t0"].values[tr4c] * 1e3
        rate_whole = np.zeros(nu); rate_h1 = np.zeros(nu); rate_h2 = np.zeros(nu)
        for j in range(nu):
            cs = np.zeros(T + 1, np.int32)
            np.cumsum(d[:, j], dtype=np.int32, out=cs[1:])
            h = T // 2
            rate_whole[j] = cs[-1] / T * 1e3
            rate_h1[j] = cs[h] / h * 1e3
            rate_h2[j] = (cs[-1] - cs[h]) / (T - h) * 1e3
            if np.isfinite(lat_b[j]):
                R_b[:, j] = window_rates(cs, t_fix + lat_b[j], 200)
            if np.isfinite(lat_c[j]):
                R_c[:, j] = window_rates(cs, t_fix + lat_c[j], 200)
            TC[j] = window_counts(cs, t_cur[:, None] + (TC_TIMES - TC_HALF), 2 * TC_HALF)
            TC10[j] = window_counts(cs, t_cur[:, None] + (TC10_TIMES - TC_HALF), 2 * TC_HALF)
            if len(pres_sel):
                t0s = pres["t0"].values[pres_sel] * 1e3
                PSTH[:, j] = window_rates(cs, t0s[:, None] + (psth_t - 100), 200).mean(0)
            if do4c:
                R4c[j] = window_rates(cs, t0_4c[:, None] + (ts4c - 100), 200)
            if example is not None and names[j] == example:
                ex["pre"] = window_rates(cs, t_cur - 200, 200)
                ex["post"] = window_rates(cs, t_cur, 200)
    TC = np.ascontiguousarray(TC.transpose(1, 2, 0))  # (fixations, bins, units)
    TC10 = np.ascontiguousarray(TC10.transpose(1, 2, 0))
    if do4c:
        R4c = np.ascontiguousarray(R4c.transpose(1, 2, 0))
    # unit selection U
    u_methods = (rate_h2 > 0) & (np.abs(rate_h2 / np.where(rate_h1 > 0, rate_h1, np.nan) - 1) <= 0.5)
    u_code = (rate_h2 > 0) & (np.abs(rate_h2 / np.where(rate_whole > 0, rate_whole, np.nan) - 1) <= 0.5)
    u_methods = np.nan_to_num(u_methods).astype(bool)
    u_code = np.nan_to_num(u_code).astype(bool)

    sf = fix.iloc[fsel]
    imids = sf["image"].values
    pos = sf[["rx", "ry"]].values
    is0 = sf["ord"].values == 0
    out = dict(code=code, subject=row["subject"], ses=row["ses"], names=names, regions=regions,
               banks=banks, T=T, lag=lag, size_dva=img["size_dva"], mode_dur=mode_dur,
               max_dur=float(((pres["t1"] - pres["t0"]).max()) * 1e3), n_pres=len(pres),
               n_fix_raw=len(img["fix"]), n_fix_pres=len(fix), n_fix_sel=nsel, n_sacc=nsac,
               u_methods=u_methods, u_code=u_code, rate=rate_whole,
               lat_b=lat_b, lat_c=lat_c, psth=PSTH, psth_t=psth_t, n_pres_sel=len(pres_sel),
               raster_t0=raster_t0, raster_rate=raster_rate,
               pres_pos=(pres["x"].min(), pres["x"].max(), pres["y"].min(), pres["y"].max()))
    inside = (np.abs(fix["rx"]) < img["size_dva"][0] / 2) & (np.abs(fix["ry"]) < img["size_dva"][1] / 2)
    out["n_fix_inside"] = int(inside.sum())
    # fig1g: interval from the offset of each modal-duration presentation to the next onset (ms)
    gap = (pres["t0"].values[1:] - pres["t1"].values[:-1]) * 1e3
    out["gap_next"] = gap[np.isin(np.arange(len(pres) - 1), pres_sel)].astype(np.float32)
    # Fig. 1c-e behaviour (Summary/Fig 1cde)
    nz = fix["ord"].values != 0
    out["fix_dur_nonfirst"] = fix["dur"].values[nz].astype(np.float32)
    pv = fix["prev"].values
    m = pv >= 0
    ptt = (fix["t0"].values - fix["pres_t0"].values).clip(0)
    out["sacc_dur"] = (ptt[m] - (ptt[pv[m]] + fix["dur"].values[pv[m]])).astype(np.float32)
    out["sacc_size"] = np.linalg.norm(fix[["rx", "ry"]].values[m] - fix[["rx", "ry"]].values[pv[m]],
                                      axis=1).astype(np.float32)
    # largest distance from the screen centre (dva) of the two fixations of each saccade
    far = np.abs(fix[["sx", "sy"]].values).max(1)
    out["sacc_far"] = np.maximum(far[m], far[pv[m]]).astype(np.float32)

    # Fig. 3b, 3c, 4a, ED 2b,c: 200-ms window responses
    pc = return_pairs(imids, pos, 1.0)
    ps = return_pairs(imids, np.zeros_like(pos), 1.0)
    out["n_pairs_cur"], out["n_pairs_same"] = len(pc), len(ps)
    pc_s, ps_s = subsample_pairs(pc, rng), subsample_pairs(ps, rng)
    for tag, R in (("b", R_b), ("c", R_c)):
        out[f"rsc_{tag}"] = pair_r(R, pc_s)
        out[f"rsame_{tag}"] = pair_r(R, ps_s)
    out["n_pairs_used"] = len(pc_s)
    out["p_rsc_t"] = p_from_r(out["rsc_b"], len(pc_s))
    out["seed_rsc"], out["seed_rsame"] = [], []
    for es in extra_seeds:
        r2 = np.random.default_rng(es)
        out["seed_rsc"].append(pair_r(R_b, subsample_pairs(pc, r2)))
        out["seed_rsame"].append(pair_r(R_b, subsample_pairs(ps, r2)))
    if n_perm:
        out["p_rsc_perm"] = perm_p_rsc(R_b, pc_s, rng, n_perm)
    if n_perm_diff:
        out["p_diff_perm"] = perm_p_diff(R_b, pc_s, ps_s, rng, n_perm_diff)
    # ED 2b,c: zeroth only and nonzeroth only (script_2d ifix_sel 0 and 1: Fixation index 0, and
    # every other index); the first nonzeroth fixation only (ord 1) is a variant
    for tag, msk in (("z", is0), ("nz", ~is0), ("nz1", sf["ord"].values == 1)):
        idx = np.nonzero(msk)[0]
        a0 = return_pairs(imids[idx], pos[idx], 1.0)
        b0 = return_pairs(imids[idx], np.zeros_like(pos[idx]), 1.0)
        out[f"n_pairs_{tag}"], out[f"n_same_{tag}"] = len(a0), len(b0)
        a, b = subsample_pairs(a0, rng), subsample_pairs(b0, rng)
        out[f"rsc_{tag}"] = pair_r(R_b[idx], a)
        out[f"rsame_{tag}"] = pair_r(R_b[idx], b)
    # Fig. 4a: return thresholds
    out["thresholds"] = np.array([0.25, 0.5, 1, 2, 4, 8, 16])
    out["rsc_thr"] = np.array([pair_r(R_b, subsample_pairs(return_pairs(imids, pos, t), rng))
                               for t in out["thresholds"]])
    out["n_pairs_thr"] = np.array([len(return_pairs(imids, pos, t)) for t in out["thresholds"]])

    # Fig. 4c: trial-level self-consistency (script_3a), under each seed of seeds_4c
    if do4c:
        tp = trial_level_pairs(sf, pres, tr4c, ts4c)
        sc = np.full((len(seeds_4c), 3, len(ts4c), nu), np.nan, np.float32)
        for si, s4 in enumerate(seeds_4c):
            r4 = np.random.default_rng(s4)
            for ci, k in enumerate(("ret", "same", "dist")):
                if k == "same":
                    sc[si, ci] = tc_r(R4c, subsample_pairs(tp[k], r4))
                    continue
                for it in range(len(ts4c)):
                    sc[si, ci, it] = pair_r(R4c[:, it], subsample_pairs(tp[k][it], r4))
        out["sc4c"], out["ts4c"], out["n_tr4c"] = sc, ts4c, len(tr4c)
        out["n_pairs4c"] = np.array([[len(p) for p in tp["ret"]], [len(tp["same"])] * len(ts4c),
                                     [len(p) for p in tp["dist"]]])

    # Fig. 3h, ED 2a, Fig. 3e: saccade-based current and previous return pairs
    sim = fix["image"].values[sacc[1]]
    pos1 = fix[["rx", "ry"]].values[sacc[1]]
    pos0 = fix[["rx", "ry"]].values[sacc[0]]
    cur = return_pairs(sim, pos1, 1.0)
    prv = return_pairs(sim, pos0, 1.0)
    cur_d = decorrelate(cur, "current", fix, sacc)
    prv_d = decorrelate(prv, "previous", fix, sacc)
    out["n_cur_d"], out["n_prv_d"] = len(cur_d), len(prv_d)
    trial_s = fix["trial"].values[sacc[1]]
    cd_s, pd_s = subsample_pairs(cur_d, rng), subsample_pairs(prv_d, rng)
    out["tc_cur"] = tc_r(TC, cd_s)  # (bins, units)
    out["tc_prv"] = tc_r(TC, pd_s)
    out["tc10_cur"] = tc_r(TC10, cd_s)
    out["tc10_prv"] = tc_r(TC10, pd_s)
    for tag, within in (("within", True), ("between", False)):
        a = cur_d[(trial_s[cur_d[:, 0]] == trial_s[cur_d[:, 1]]) == within] if len(cur_d) else cur_d
        b = prv_d[(trial_s[prv_d[:, 0]] == trial_s[prv_d[:, 1]]) == within] if len(prv_d) else prv_d
        a, b = subsample_pairs(a, rng), subsample_pairs(b, rng)
        out[f"tc_cur_{tag}"], out[f"tc_prv_{tag}"] = tc_r(TC, a), tc_r(TC, b)
        out[f"tc10_cur_{tag}"], out[f"tc10_prv_{tag}"] = tc_r(TC10, a), tc_r(TC10, b)
    if ex:
        exr = {}
        for ptag, pairs in (("cur", cur), ("prv", prv), ("cur_d", cur_d), ("prv_d", prv_d)):
            pp = subsample_pairs(pairs, rng)
            for w in ("pre", "post"):
                v = ex[w][:, None]
                exr[f"{ptag}_{w}"] = float(pair_r(v, pp)[0])
                exr[f"n_{ptag}"] = len(pairs)
        out["example"] = exr
        out["example_seeds"] = []
        for es in extra_seeds:
            r2 = np.random.default_rng(es)
            e2 = {}
            for ptag, pairs in (("cur", cur), ("prv", prv)):
                pp = subsample_pairs(pairs, r2)
                for w in ("pre", "post"):
                    e2[f"{ptag}_{w}"] = float(pair_r(ex[w][:, None], pp)[0])
            out["example_seeds"].append(e2)
    return out


def offset_scan(row, tables, seed, offsets=np.arange(-10000, 10001, 100), width=200):
    """Clock check of one session over a range of offsets (ms). For each offset: the self-consistency
    of the window [t + offset, t + offset + width) after the selected fixations' onsets, for return
    pairs (within 1 dva) and same-image pairs, means over units, and the population rate in the same
    window after image onsets."""
    rng = np.random.default_rng(seed)
    with open_asset(row["image"]) as f:
        img = read_image_file(f)
    fix = fixation_table(img, eye_latency(row["code"], tables))
    t_on = img["pres"]["t0"].values * 1e3
    with open_asset(row["main"]) as f:
        d = f["processing/ecephys/rasters/data"][()]
    T, nu = d.shape
    fsel = select_fixations(fix, img["size_dva"], T)
    sf = fix.iloc[fsel]
    pos = sf[["rx", "ry"]].values
    pc = subsample_pairs(return_pairs(sf["image"].values, pos, 1.0), rng)
    ps = subsample_pairs(return_pairs(sf["image"].values, np.zeros_like(pos), 1.0), rng)
    t_fix = sf["t0"].values
    rc, rs, rate = (np.full((len(offsets), nu), np.nan) for _ in range(3))
    for j in range(nu):
        cs = np.zeros(T + 1, np.int64)
        np.cumsum(d[:, j], out=cs[1:])
        R = window_rates(cs, t_fix[:, None] + offsets, width)
        rc[:, j], rs[:, j] = pair_r(R, pc), pair_r(R, ps)
        rate[:, j] = window_rates(cs, t_on[:, None] + offsets, width).mean(0)
    with np.errstate(invalid="ignore"):
        return dict(code=row["code"], offsets=offsets, rsc=np.nanmean(rc, 1), rsame=np.nanmean(rs, 1),
                    rate=rate.mean(1), n_pairs=len(pc), n_units=nu, minutes=T / 6e4)


def _scan_worker(args):
    return offset_scan(*args)


def scan_sessions(rows, tables, seed, workers=6):
    """offset_scan over sessions in parallel, session k with default_rng([seed, k])."""
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(_scan_worker, [(r, tables, [seed, k]) for k, (_, r) in enumerate(rows.iterrows())]))


def _worker(args):
    row, tables, seed, n_perm, n_perm_diff, example, extra, seeds_4c = args
    import os
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    for attempt in range(3):  # a dropped connection is retried; a third failure is an error
        try:
            return process_session(row, tables, seed, n_perm=n_perm, n_perm_diff=n_perm_diff, example=example,
                                   extra_seeds=extra, seeds_4c=seeds_4c)
        except (OSError, requests.RequestException) as e:
            err = e
    raise RuntimeError(f"session {row['code']} failed: {err}")


def run_all(sessions, tables, claim_seed, seed_4c, n_perm=1000, n_perm_diff=10000, workers=4,
            example=("Pa200515", "4a")):
    """process_session over all sessions in parallel. Session i uses the generator
    default_rng([claim_seed, i]) and, for Fig. 4c, default_rng([seed_4c, i]); the seed checks
    use each seed + 1000, ..., + 4000."""
    from concurrent.futures import ProcessPoolExecutor
    jobs = []
    for i, (_, row) in enumerate(sessions.iterrows()):
        ex = example[1] if row["code"] == example[0] else None
        extra = [[claim_seed + k, i] for k in (1000, 2000, 3000, 4000)]
        s4c = [[seed_4c + k, i] for k in (0, 1000, 2000, 3000, 4000)]
        jobs.append((row, tables, [claim_seed, i], n_perm, n_perm_diff, ex, extra, s4c))
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(_worker, jobs))
