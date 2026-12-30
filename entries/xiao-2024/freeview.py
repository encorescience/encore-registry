"""Load DANDI:000628 (Xiao et al. 2024, macaque free viewing) and measure return-fixation
self-consistency.

Where the parameters come from. "Claims F, U, L, S, V, C, T" are the shared methods in the header of
claims/xiao-2024.yaml, which cite the paper's Methods and its code
(https://github.com/willwx/free_viewing at commit CODE_COMMIT, called "the code" below).

- Fixations (claims F; Methods, Fixation detection and selection; code script_0a and script_0c):
  tracker lag subtracted, fixations overlapping a presentation kept, the zeroth fixation clipped to
  image onset, then a minimum of 100 ms, inside the image, and 500 ms away from the recording's ends.
- Units (claims U): Methods, Neuron selection (halves compared with each other); the code's rule
  (second half compared with the whole session) is `stable_code`.
- Rates: 50-ms bins centred every 25 ms from -375 to 375 ms (Methods, Return-fixation
  self-consistency; the 31 time points are those of Methods, Adjusting model fit). The code's grid is
  the same bin sampled every 10 ms from -375 to 365 ms.
- Self-consistency (claims S): Pearson r over at most 10,000 return pairs, drawn at random without
  replacement (lib/self_consistency.py). The code puts the two fixations of a pair in random order;
  here each pair is counted in both orders, which is the average over those orders (a standard
  choice, it cannot change a result by more than the noise of the random order).
- Decorrelated pairs: the nonpaired fixations are at least 4 dva apart (Results, "To further control
  for the nonpaired fixation..."). The code also looks at other fixations within 100 ms of the
  saccade; selected fixations last at least 100 ms, so there are none.
"""
import io
import re
import time
import zlib
import tarfile
import functools
import urllib.request
from concurrent.futures import ProcessPoolExecutor, as_completed

import h5py
import numba
import numpy as np
import scipy.fft as sfft
import pandas as pd

DANDISET, VERSION = "000628", "0.240501.1912"   # dandi:000628/0.240501.1912
API = "https://api.dandiarchive.org/api"
CODE_REPO = "https://github.com/willwx/free_viewing"
CODE_COMMIT = "8b0c4af8e93d2855696dd46644ba107660038ae3"
PAPER = "xiao-2024"

REGIONS = ["V1", "V2", "V4", "PIT", "CIT", "AIT"]
DEFAULT_LATENCY = {"V1": 40, "V2": 40, "V4": 50, "PIT": 65, "CIT": 80, "AIT": 100}  # Methods
T25 = np.arange(-375, 376, 25)     # Methods grid (bin centres, ms)
T10 = np.arange(-375, 375, 10)     # the code's grid
MAX_PAIRS = 10000


# ---------------------------------------------------------------- access
def get(url, tries=6):
    """The bytes at a URL, kept in memory. A failed request is retried, then raised."""
    for k in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 ** k)


def list_assets():
    """One row per session: subject, start (from the file name) and the three assets."""
    import json
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    rows = {}
    while url:
        page = json.loads(get(url))
        for a in page["results"]:
            m = re.match(r"sub-(\w+)/sub-\w+_ses-(\d{8}T\d{6})(_image|_behavior)?\.nwb$", a["path"])
            row = rows.setdefault((m[1], m[2]), dict(subject=m[1], start=m[2]))
            kind = (m[3] or "_rasters")[1:]
            row[kind], row[kind + "_size"] = a["asset_id"], a["size"]
        url = page["next"]
    return pd.DataFrame(rows.values()).sort_values(["subject", "start"]).reset_index(drop=True)


def open_asset(asset_id):
    return h5py.File(io.BytesIO(get(f"{API}/assets/{asset_id}/download/")), "r")


@functools.lru_cache(1)
def code_archive():
    """The files of the paper's code at the pinned commit, read into memory."""
    raw = get(f"https://codeload.github.com/willwx/free_viewing/tar.gz/{CODE_COMMIT}")
    out = {}
    with tarfile.open(fileobj=io.BytesIO(raw), mode="r:gz") as tar:
        for m in tar:
            name = m.name.split("/", 1)[-1]
            if m.isfile() and name.startswith(("db/", "Postprocessing/Latency/summary/", "Summary/unit_sel/")):
                out[name] = tar.extractfile(m).read()
    return out


def code_table(name, **kw):
    raw = code_archive()[name]
    return pd.read_csv(io.BytesIO(raw), compression="gzip" if name.endswith(".gz") else None, **kw)


OSF_EVENTS = ("https://osf.io/download/ja4md/?version=1", "db71d1ab3c9da56302130b441d19f402")   # sde8m, ttl_events.zip


def ttl_events():
    """session -> HDF5 file (bytes) of its digital events, from the paper's OSF deposit (sde8m), which the paper's
    Data availability names. The MD5 is the one OSF lists for version 1 of the file."""
    import hashlib
    import zipfile
    raw = get(OSF_EVENTS[0])
    if hashlib.md5(raw).hexdigest() != OSF_EVENTS[1]:
        raise ValueError("ttl_events.zip is not the pinned file")
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        return {n.split("/")[-1][:-len("-events.h5")]: z.read(n) for n in z.namelist() if n.endswith("-events.h5")}


def dot_trials(events, trials):
    """Mask of the trials that showed a fixation dot (script_2c, "Exclude trials showing fixation point unless all
    did"): the word for fixation-dot onset (5) between 50 ms before the trial and 50 ms after it, words up to a
    trial header (3, 2, 1, 255, 255) left out."""
    with h5py.File(io.BytesIO(events), "r") as f:
        t, w = f["events/times"][()], f["events/words"][()]
    a, b = np.searchsorted(t, trials.t0.values - 50), np.searchsorted(t, trials.t1.values + 50)
    out = np.zeros(len(trials), bool)
    for i, (j, k) in enumerate(zip(a, b)):
        v = w[j:k]
        for h in np.flatnonzero(v == 3):
            if np.array_equal(v[h:h + 5], [3, 2, 1, 255, 255]):
                j = a[i] + h + 5
        out[i] = (w[j:k] == 5).any()
    return out


def grid_patch(x, size):
    """Centre (dva from the image centre) of the 4 x 4 dva patch nearest to x on the 1-dva grid of
    script_cache_stim_grid_repr, for an image `size` dva wide."""
    return np.floor(np.asarray(x) + size / 2 - 1.5) + 2 - size / 2


def seed(claim, extra=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + extra


def rng(claim, extra=0, stream=0):
    """The claim's generator (protocol, author step 3); `stream` gives each session its own child."""
    return np.random.default_rng(np.random.SeedSequence(seed(claim, extra), spawn_key=(stream,)))


# ---------------------------------------------------------------- one session
class Session:
    """Presentations, fixations and spike counts of one session (both files read into memory)."""

    def __init__(self, row, lag_ms, rasters=True):
        self.row = row
        with open_asset(row["image"]) as f:
            self.identifier = f["identifier"][()].decode()
            self.start = f["session_start_time"][()].decode()
            stim = f["general/stimulus"][()].decode()
            self.species = f["general/subject/species"][()].decode()
            ppd = stim.split("pix per degree")[0].split("[")[-1].strip("] ").split(",")
            self.ppd = np.array([float(v) for v in ppd])
            tem = f["stimulus/templates/stimuli"]
            self.im_px = tem["dimension"][()]
            self.im_dva = np.round(self.im_px / self.ppd, 1)     # script_0a
            files = tem["external_file"][()].astype(str)
            p = f["intervals/presentations"]
            pres = pd.DataFrame({
                "trial": p["trial_id"][()].astype(int), "t0": p["start_time"][()] * 1e3,
                "t1": p["stop_time"][()] * 1e3, "order": p["order_in_trial"][()].astype(int),
                "x": p["position"][:, 0], "y": p["position"][:, 1],
                "image": f["stimulus/presentation/presentations/data"][()].astype(int)})
            g = f["processing/behavior/fixations"]
            fix = pd.DataFrame({
                "trial": g["trial_id"][()].astype(int), "t0": g["start_time"][()] * 1e3,
                "t1": g["stop_time"][()] * 1e3, "sx": g["x"][()], "sy": g["y"][()]})
            self.n_fix_file = len(fix)
            tr = f["intervals/trials"]
            self.trials = pd.DataFrame({"trial": tr["id"][()].astype(int),
                                        "t0": tr["start_time"][()] * 1e3, "t1": tr["stop_time"][()] * 1e3})
        self.files = np.array([v.replace("\\", "/") for v in files])
        # one integer per distinct image path (a path can be listed twice)
        _, self.file_image = np.unique(self.files, return_inverse=True)
        self.pres = pres
        self._fixations(fix, lag_ms)
        self.raster = None
        if rasters:
            self.raster = open_asset(row["rasters"])
            self.data = self.raster["processing/ecephys/rasters/data"]
            self.names = self.raster["processing/ecephys/unit_names/unit_name"][()].astype(str)
            self.duration = self.data.shape[0]        # ms, one sample per ms
            self.select()

    def _fixations(self, fix, lag):
        """script_0a: lag, overlap with a presentation, zeroth fixation, order in the trial."""
        pres = self.pres.drop_duplicates("trial").set_index("trial")
        self.n_multi = len(self.pres) - len(pres)
        fix = fix[fix.trial.isin(pres.index)].copy()
        fix["t0"] -= lag
        fix["t1"] -= lag
        p = pres.loc[fix.trial]
        keep = (fix.t1.values > p.t0.values) & (fix.t0.values <= p.t1.values)
        fix, p = fix[keep].copy(), p[keep]
        zeroth = fix.t0.values <= p.t0.values
        fix["t0"] = np.where(zeroth, p.t0.values, fix.t0.values)
        fix["x"], fix["y"] = fix.sx - p.x.values, fix.sy - p.y.values
        fix["image"] = self.file_image[p.image.values]
        fix["file"] = p.image.values
        fix["trial_t"] = fix.t0 - p.t0.values
        fix["pres_dur"] = p.t1.values - p.t0.values
        fix["zeroth"] = zeroth
        fix = fix.sort_values(["trial", "t0"], kind="stable").reset_index(drop=True)
        first = fix.groupby("trial").cumcount().values
        has0 = fix.groupby("trial").zeroth.transform("any").values
        fix["order"] = first + np.where(has0, 0, 1)
        fix["prev"] = np.where(first > 0, np.arange(len(fix)) - 1, -1)
        fix["dur"] = fix.t1 - fix.t0
        self.fix = fix

    def select(self):
        """script_0c: fixations of at least 100 ms, in the image, 500 ms from the recording's ends."""
        f = self.fix
        inside = (np.abs(f.x) < self.im_dva[0] / 2) & (np.abs(f.y) < self.im_dva[1] / 2)
        ok = (f.dur >= 100) & (f.t0 >= 500) & (f.t1 <= self.duration - 500) & inside
        self.fsel = np.flatnonzero(ok.values)
        second = self.fsel[f.prev.values[self.fsel] >= 0]
        second = second[ok.values[f.prev.values[second]]]
        self.sacc = np.array([f.prev.values[second], second])       # (start, end) fixation rows

    def cumulative(self, u):
        """Cumulative spike count of a unit; count in [a, b) ms is c[b] - c[a]."""
        c = np.empty(self.duration + 1, np.int32)
        c[0] = 0
        np.cumsum(self.data[:, u], dtype=np.int32, out=c[1:])
        return c

    def mode_duration(self):
        """script_3a/3b: most common presentation duration (100-ms resolution, over 200 ms)."""
        d = np.round((self.pres.t1 - self.pres.t0) / 100) * 100
        self.dur100 = d.values
        return int(d[d > 200].mode().mean().round(-2)) if (d > 200).any() else 0


def halves(c):
    n = len(c) - 1
    h = n // 2
    return c[h], c[n] - c[h], h, n - h


def stability(c):
    """(Methods rule, code rule). Methods: no spikes in the second half, or half rates differing by
    more than 50%, relative to the first half. Code: second half against the whole session."""
    a, b, na, nb = halves(c)
    if b == 0:
        return False, False
    r1, r2, r = a / na, b / nb, (a + b) / (na + nb)
    return bool(r1 > 0 and abs(r2 / r1 - 1) <= .5), bool(abs(r2 / r - 1) <= .5)


def window_counts(c, start, width):
    """Spikes in [start, start + width) for an array of integer starts (ms), clipped to the data."""
    n = len(c) - 1
    return c[np.clip(start + width, 0, n)] - c[np.clip(start, 0, n)]


# ---------------------------------------------------------------- pairs
@numba.njit(cache=True)
def _near(im_start, x, y, lo2, hi2):
    n = 0
    for k in range(len(im_start) - 1):
        for i in range(im_start[k], im_start[k + 1]):
            for j in range(i + 1, im_start[k + 1]):
                d = (x[i] - x[j]) ** 2 + (y[i] - y[j]) ** 2
                n += (d >= lo2) and (d <= hi2)
    out = np.empty((n, 2), np.int32)
    n = 0
    for k in range(len(im_start) - 1):
        for i in range(im_start[k], im_start[k + 1]):
            for j in range(i + 1, im_start[k + 1]):
                d = (x[i] - x[j]) ** 2 + (y[i] - y[j]) ** 2
                if (d >= lo2) and (d <= hi2):
                    out[n, 0], out[n, 1] = i, j
                    n += 1
    return out


def find_pairs(image, x, y, within=np.inf, beyond=0.0):
    """All pairs (i < j) on one image, at most `within` and at least `beyond` dva apart."""
    o = np.argsort(image, kind="stable")
    im = np.asarray(image)[o]
    st = np.r_[0, np.flatnonzero(np.diff(im)) + 1, len(im)] if len(im) else np.array([0, 0])
    p = _near(st.astype(np.int64), np.asarray(x, float)[o], np.asarray(y, float)[o],
              float(beyond) ** 2, float(within) ** 2 if np.isfinite(within) else 1e300)
    return np.sort(o[p], axis=1) if len(p) else np.empty((0, 2), int)


def dist(x, y, p):
    return np.hypot(x[p[:, 0]] - x[p[:, 1]], y[p[:, 0]] - y[p[:, 1]])


def subsample(pairs, gen, n=MAX_PAIRS):
    return pairs if len(pairs) <= n else pairs[np.sort(gen.choice(len(pairs), n, replace=False))]


# ---------------------------------------------------------------- self-consistency
def r_from_sums(s, p, q, n):
    """Pearson r of pairs counted in both orders, from sums of x+y, xy and x^2+y^2 over n pairs."""
    m = s / (2 * n)
    v = q / (2 * n) - m * m
    with np.errstate(all="ignore"):
        r = (p / n - m * m) / v
    return np.where(v > 1e-9, r, np.nan)


def self_consistency(resp, pairs, weights=None, chunk=256):
    """r over pairs for every column of resp (n_fix, n_col). With weights (n_draw, n_pair), also r for
    each weighted draw (bootstrap)."""
    nc = resp.shape[1]
    if len(pairs) < 2:
        r = np.full(nc, np.nan, np.float32)
        return r if weights is None else (r, np.full((len(weights), nc), np.nan, np.float32))
    W = np.ones((1, len(pairs)), np.float32)
    if weights is not None:
        W = np.r_[W, weights.astype(np.float32)]
    S = np.zeros((3, len(W), nc), np.float64)
    for a in range(0, len(pairs), chunk):
        x = resp[pairs[a:a + chunk, 0]].astype(np.float32)
        y = resp[pairs[a:a + chunk, 1]].astype(np.float32)
        w = W[:, a:a + chunk]
        S[0] += w @ (x + y)
        S[1] += w @ (x * y)
        x *= x
        y *= y
        x += y
        S[2] += w @ x
    r = r_from_sums(*S, W.sum(1, dtype=np.float64)[:, None]).astype(np.float32)
    return r[0] if weights is None else (r[0], r[1:])


def bootstrap_weights(gen, n_boot, n):
    return gen.multinomial(n, np.full(n, 1 / n), size=n_boot).astype(np.float32)


@numba.njit(cache=True)
def crossing(ts, d, cent):
    """Upward zero crossing of d nearest to `cent`, and its clearance (lib/crossing_point.py): the
    distance to the next upward crossing, or to the nearer end when there is one crossing."""
    n = 0
    x = np.empty(len(ts))
    pt, pd_, first, last = np.nan, np.nan, np.nan, np.nan
    for i in range(len(ts)):
        if not np.isfinite(d[i]):
            continue
        if np.isnan(first):
            first = ts[i]
        elif d[i] > 0 and not pd_ > 0:
            x[n] = pt + (ts[i] - pt) * (-pd_) / (d[i] - pd_)
            n += 1
        pt, pd_, last = ts[i], d[i], ts[i]
    if n == 0:
        return np.nan, np.nan
    k = 0
    for i in range(n):
        if abs(x[i] - cent) < abs(x[k] - cent):
            k = i
    if n == 1:
        return x[0], min(abs(x[0] - first), abs(last - x[0]))
    cl = np.inf
    for i in range(n):
        if i != k:
            cl = min(cl, abs(x[i] - x[k]))
    return x[k], cl


@numba.njit(cache=True)
def hierarchy(ts, d, parent, clear):
    """d: (n_draw, n_time, n_node), nodes ordered from arrays to units; parent[i] < i or -1.
    The crossing of the parent is the central time when its clearance is at least `clear`."""
    nb, _, nn = d.shape
    lat = np.empty((nb, nn))
    cl = np.empty((nb, nn))
    for b in range(nb):
        for i in range(nn):
            c = 0.0
            p = parent[i]
            if p >= 0 and cl[b, p] >= clear:
                c = lat[b, p]
            lat[b, i], cl[b, i] = crossing(ts, d[b, :, i].copy(), c)
    return lat, cl


def nodes(names, bank_array):
    """Hierarchy of a session: arrays, banks, electrodes with at least two units, then units."""
    ch = np.array([int(re.search(r"\d+", n)[0]) for n in names])
    bank = (ch - 1) // 32
    arr = np.array([bank_array.get(b, -1) for b in bank])
    out, parent = [], []
    where = {}
    for level, key in (("Array", arr), ("Bank", bank), ("Channel", ch)):
        for k in np.unique(key):
            idx = np.flatnonzero(key == k)
            if len(idx) < 2:
                continue
            i0 = idx[0]
            up = {"Array": [], "Bank": [("Array", arr[i0])],
                  "Channel": [("Bank", bank[i0]), ("Array", arr[i0])]}[level]
            parent.append(next((where[u] for u in up if u in where), -1))
            where[(level, k)] = len(out)
            out.append((level, str(k), idx))
    for i, n in enumerate(names):
        up = [("Channel", ch[i]), ("Bank", bank[i]), ("Array", arr[i])]
        parent.append(next((where[u] for u in up if u in where), -1))
        out.append(("Unit", n, np.array([i])))
    M = np.zeros((len(names), len(out)), np.float32)
    for j, (_, _, idx) in enumerate(out):
        M[idx, j] = 1 / len(idx)
    return out, np.array(parent), M


def summarise_latency(nd, lat, cl, d_peak0, d_peak1):
    """Table of script_2u1 / 2u2: draw 0 is the data; odd draws select, even draws give the s.d."""
    tr, te = slice(1, None, 2), slice(2, None, 2)
    with np.errstate(all="ignore"):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            return pd.DataFrame({
                "level": [n[0] for n in nd], "name": [n[1] for n in nd],
                "lat": lat[0], "clear": cl[0],
                "bias_tr": lat[0] - np.nanmean(lat[tr], 0), "sd_tr": np.nanstd(lat[tr], 0),
                "clear_tr": np.nan_to_num(np.nanmean(cl[tr], 0)),
                "frac_tr": np.isfinite(lat[tr]).mean(0),
                "sd": np.nanstd(lat[te], 0), "peak0": d_peak0, "peak1": d_peak1})


def keep_latency(t, rule, onset="fix"):
    """'methods': bootstrap s.d. below 25 ms and no other crossing within 100 ms (Methods, Per-neuron
    parameter estimates). 'strict' and 'more': the code's rules (Postprocessing/Latency/Summarize
    latency.ipynb) with 25 ms and 50% of draws, or 50 ms and 25% of draws (its Fig. 5a,b input)."""
    ok = np.isfinite(t.lat) & (t.clear >= 100)
    if onset == "stim":
        ok &= t.lat > 0
    if rule == "methods":
        return ok & (t.sd_tr < 25)
    sd, frac = {"strict": (25, .5), "more": (50, .25)}[rule]
    order = (t.lat <= t.peak1) & ((t.lat >= t.peak0) if onset == "fix" else True)
    return (ok & order & (t.frac_tr >= frac) & (t.bias_tr.abs() < sd) & (t.sd_tr < sd)
            & (t.clear_tr >= 100))


# ---------------------------------------------------------------- population summaries (claims C)
def monkeys_kept(region, subject):
    """Mask that drops monkeys with fewer than 5% of a region's median neuron count (Methods)."""
    d = pd.DataFrame({"r": region, "s": subject})
    n = d.groupby(["r", "s"]).size()
    med = n.groupby("r").transform("median")
    bad = n.index[n < .05 * med]
    return ~pd.MultiIndex.from_frame(d).isin(bad)


def by_monkey(vals, subject):
    return {s: vals[..., subject == s] for s in np.unique(subject)}


def centre(groups, stat=np.nanmean):
    return stat([stat(v, axis=-1) for v in groups.values()], axis=0)


def boot(groups, gen, n=1000, stat=np.nanmean):
    """Bootstrap monkeys, then neurons per monkey (Methods, Center estimates)."""
    ks = list(groups)
    out = []
    for _ in range(n):
        pick = gen.integers(len(ks), size=len(ks))
        out.append(stat([stat(groups[ks[k]][..., gen.integers(groups[ks[k]].shape[-1],
                         size=groups[ks[k]].shape[-1])], axis=-1) for k in pick], axis=0))
    return np.array(out)


def signflip(groups, gen, n=10000):
    """Per-neuron differences (n_time, n_neuron) by monkey: observed mean over monkeys and n
    sign-flipped ones (lib/stats_utils.hier_perm_test)."""
    obs = np.mean([v.mean(-1) for v in groups.values()], axis=0)
    null = 0
    for v in groups.values():
        k = v.shape[-1]
        part = []
        for a in range(0, n, 1000):
            s = gen.integers(0, 2, size=(min(1000, n - a), k), dtype=np.int8).astype(np.float32) * 2 - 1
            part.append(s @ v.T.astype(np.float32) / k)
        null = null + np.concatenate(part)
    return obs, null / len(groups)


def p_of(obs, null, side):
    if side == "greater":
        c = (null >= obs).mean(0)
    elif side == "less":
        c = (null <= obs).mean(0)
    else:
        c = (np.abs(null) >= np.abs(obs)).mean(0)
    return np.maximum(c, 1 / (len(null) + 1))


def fdr(p, q=.01):
    """Two-stage Benjamini-Krieger-Yekutieli; non-finite p are never rejected."""
    from statsmodels.stats.multitest import multipletests
    p = np.asarray(p, float)
    out = np.zeros(p.shape, bool)
    m = np.isfinite(p)
    if m.any():
        out[m] = multipletests(p[m], alpha=q, method="fdr_tsbky")[0]
    return out


# ---------------------------------------------------------------- running over sessions
def _init():
    from threadpoolctl import threadpool_limits
    globals()["_lim"] = threadpool_limits(1)


def run_sessions(fun, jobs, workers=4, label="", budget_min=None):
    """fun(*job) for every job in worker processes, largest first. A failure stops the run."""
    t0, out = time.time(), [None] * len(jobs)
    with ProcessPoolExecutor(workers, initializer=_init) as ex:
        fut = {ex.submit(fun, *j): i for i, j in enumerate(jobs)}
        for k, f in enumerate(as_completed(fut), 1):
            out[fut[f]] = f.result()
            if k % 100 == 0 or k == len(jobs):
                print(f"{label} {k}/{len(jobs)} sessions, {(time.time() - t0) / 60:.1f} min", flush=True)
    return out


# ---------------------------------------------------------------- pairs with a second condition
@numba.njit(cache=True)
def _scan(im_start, x, y, lo2, hi2, x2, y2, far2, trial, tmode, keep):
    """Count pairs (keep empty) or return those whose rank is in the sorted array `keep`."""
    out = np.empty((len(keep), 2), np.int32)
    n, k = 0, 0
    for g in range(len(im_start) - 1):
        for i in range(im_start[g], im_start[g + 1]):
            for j in range(i + 1, im_start[g + 1]):
                if tmode and ((trial[i] == trial[j]) != (tmode == 1)):
                    continue
                d = (x[i] - x[j]) ** 2 + (y[i] - y[j]) ** 2
                if d < lo2 or d > hi2:
                    continue
                if far2 > 0 and (x2[i] - x2[j]) ** 2 + (y2[i] - y2[j]) ** 2 < far2:
                    continue
                if k < len(keep) and keep[k] == n:
                    out[k, 0], out[k, 1] = i, j
                    k += 1
                n += 1
    return n, out


def sample_pairs(gen, image, x, y, within=np.inf, beyond=0., other=None, far=0., trial=None,
                 which="any", n=MAX_PAIRS):
    """At most n random pairs on one image, `beyond` to `within` dva apart; optionally with the other
    fixation of each saccade (other = (x, y)) at least `far` dva apart, and within one presentation
    ('same') or across presentations ('different'). Returns the pairs and how many there were."""
    image = np.asarray(image)
    if len(image) < 2:
        return np.empty((0, 2), int), 0
    o = np.argsort(image, kind="stable")
    im = image[o]
    st = np.r_[0, np.flatnonzero(np.diff(im)) + 1, len(im)].astype(np.int64)
    x, y = np.asarray(x, float)[o], np.asarray(y, float)[o]
    x2, y2 = (np.asarray(v, float)[o] for v in other) if other is not None else (x, y)
    tr = np.asarray(trial, np.int64)[o] if trial is not None else np.zeros(len(o), np.int64)
    a = (st, x, y, float(beyond) ** 2, 1e300 if np.isinf(within) else float(within) ** 2, x2, y2,
         float(far) ** 2, tr, {"any": 0, "same": 1, "different": 2}[which])
    total, _ = _scan(*a, np.empty(0, np.int64))
    if total == 0:
        return np.empty((0, 2), int), 0
    keep = (np.arange(total) if total <= n else np.sort(gen.choice(total, n, replace=False)))
    _, p = _scan(*a, keep.astype(np.int64))
    return np.sort(o[p], axis=1), total


@numba.njit(cache=True)
def _match_pairs(pairs, order, st, group, sx, sy, ex, ey, near2, far2, ret2, closer, rnd, tries):
    out = np.full((len(pairs), 2), -1, np.int64)
    cand = [np.empty(len(order), np.int64), np.empty(len(order), np.int64)]
    for p in range(len(pairs)):
        n = [0, 0]
        for s in range(2):
            a = pairs[p, s]
            for q in range(st[group[a]], st[group[a] + 1]):
                m = order[q]
                if m == a:
                    continue
                if (sx[m] - sx[a]) ** 2 + (sy[m] - sy[a]) ** 2 > near2:
                    continue
                if (ex[m] - ex[a]) ** 2 + (ey[m] - ey[a]) ** 2 < far2:
                    continue
                cand[s][n[s]] = m
                n[s] += 1
        if n[0] == 0 or n[1] == 0:
            continue
        a, b = pairs[p]
        src = (sx[a] - sx[b]) ** 2 + (sy[a] - sy[b]) ** 2
        tot = n[0] * n[1]
        i0 = int(rnd[p] * tot)
        step = 1 + int(rnd[p] * 7919) * 2
        while np.gcd(step, tot) != 1:
            step += 1
        for k in range(min(tot, tries)):
            v = (i0 + k * step) % tot
            m0, m1 = cand[0][v // n[1]], cand[1][v % n[1]]
            if m0 == m1 or (ex[m0] - ex[m1]) ** 2 + (ey[m0] - ey[m1]) ** 2 <= ret2:
                continue
            if closer and (sx[m0] - sx[m1]) ** 2 + (sy[m0] - sy[m1]) ** 2 > src:
                continue
            out[p, 0], out[p, 1] = m0, m1
            break
    return out


def match_pairs(gen, pairs, image, sx, sy, ex, ey, far=4., closer=True, tries=5000):
    """For each current-return pair of saccades, a pair of match saccades (Fig. 5g): each starts within
    1 dva of its template and ends at least `far` dva from the template's end, and the two matches do
    not form a return pair. closer: the matches start no further apart than the templates (script_2b).
    Options are visited in a random order, at most `tries` of them."""
    if len(pairs) == 0:
        return pairs, pairs
    _, g = np.unique(image, return_inverse=True)
    o = np.argsort(g, kind="stable")
    st = np.r_[0, np.cumsum(np.bincount(g))]
    m = _match_pairs(pairs, o, st, g, sx, sy, ex, ey, 1., far ** 2, 1., closer, gen.random(len(pairs)),
                     tries)
    ok = m[:, 0] >= 0
    return pairs[ok], m[ok]


# ---------------------------------------------------------------- permutation tests
# The null draws are cyclic shifts of random orderings, computed by FFT: every draw is a random draw
# from the permutation null, and draws from one ordering are nearly independent of one another.
# notebook section "Checks of the implementation" compares them with direct permutation.
def _orders(n, n_perm):
    return max(int(np.ceil(n_perm / n)), 4)


def perm_partner_p(gen, x, y, n_perm=10000):
    """One-tailed P of r > 0 when the partners of the pairs are permuted (S). x, y (n_pair, n_col).
    Permuting partners leaves the mean and variance over pairs unchanged, so r is compared through
    sum(x * y)."""
    n, nc = x.shape
    if n < 2:
        return np.full(nc, np.nan)
    x, y = x.astype(np.float64), y.astype(np.float64)
    obs = (x * y).sum(0)
    k = _orders(n, n_perm)
    ge = np.zeros(nc)
    for _ in range(k):
        fx = sfft.rfft(x[gen.permutation(n)], axis=0)
        fy = sfft.rfft(y[gen.permutation(n)], axis=0)
        ge += (sfft.irfft(np.conj(fx) * fy, n, axis=0) >= obs - 1e-6).sum(0)
    var = (x + y).std(0) + (x - y).std(0)
    return np.where(var > 0, np.maximum(ge / (k * n), 1 / (k * n + 1)), np.nan)


def feats(x, y):
    """The three per-pair terms of r_from_sums, stacked: (3, n_pair, n_col)."""
    x, y = x.astype(np.float32), y.astype(np.float32)
    return np.stack([x + y, x * y, x * x + y * y])


def perm_two_conditions_p(gen, f0, f1, paired, n_perm=10000, share=False):
    """Self-consistency of condition 0 minus condition 1 and its one-tailed P (greater), permuting pairs
    between the conditions, or exchanging the two pairs of a match when paired. Draws in which either r is undefined
    (no variance) are left out of the null, as the code masks them. share: also the fraction of draws that are defined."""
    n0, n1 = f0.shape[1], f1.shape[1]
    nc = f0.shape[2]
    if min(n0, n1) < 2:
        return (np.full(nc, np.nan),) * (3 if share else 2)
    t0, t1 = f0.sum(1, dtype=np.float64), f1.sum(1, dtype=np.float64)
    obs = r_from_sums(*t0, n0) - r_from_sums(*t1, n1)
    if paired:
        n, d, base = n0, f0 - f1, t1            # sum0 = sum f1 + sum over kept of (f0 - f1)
    else:
        n, d, base = n0 + n1, np.concatenate([f0, f1], 1), 0
    tot, base = (t0 + t1).astype(np.float32), np.float32(base)
    F = sfft.rfft(d, axis=1)                    # single precision
    k = _orders(n, n_perm)
    ge, valid = np.zeros(nc), np.zeros(nc)
    for _ in range(k):
        s = np.zeros(n, np.float32)
        if paired:
            s = gen.integers(0, 2, n).astype(np.float32)
        else:
            s[gen.choice(n, n0, replace=False)] = 1
        S0 = sfft.irfft(F * np.conj(sfft.rfft(s))[None, :, None], n, axis=1) + (
            base[:, None] if paired else 0)
        S1 = tot[:, None] - S0
        diff = r_from_sums(*S0, n0) - r_from_sums(*S1, n1)
        with np.errstate(invalid="ignore"):
            ge += (diff >= obs - 1e-6).sum(0)
        valid += np.isfinite(diff).sum(0)
    p = np.where(np.isfinite(obs) & (valid > 0), np.maximum(ge / np.maximum(valid, 1), 1 / (valid + 1)), np.nan)
    return (obs, p, valid / (k * n)) if share else (obs, p)


def link_sessions(assets):
    """The code's session name, eye-tracker lag and bank-to-array map for every session of the dandiset.
    Names are subject + yymmdd, with a suffix (_2, ...) for later sessions of a day; sessions of one
    day are taken in time order, which the notebook then checks against the unit names."""
    info = code_table("db/sess_rig_info.csv", keep_default_na=False)
    lag = code_table("db/rig_eye_latency.csv", keep_default_na=False)
    lag = {(int(r), t): int(v) for r, t, v in lag.values}
    m = info.Name.str.extract(r"^([A-Z][a-z])(\d{6})(.*)$")
    info = info.assign(subject=m[0], date="20" + m[1], suffix=m[2])
    info["tracker"] = info["Eye tracker"].str.split().str[-1]
    info["lag"] = [lag[(int(r), t)] for r, t in zip(info.Rig, info.tracker)]
    # sess_rig_info also lists sessions that are in no unit table; the dandiset's are those of units.csv
    info = info[info.Name.isin(code_table("db/units.csv.gz").Session)].copy()
    info["rank"] = info.sort_values(["subject", "date", "suffix"]).groupby(["subject", "date"]).cumcount()
    a = assets.assign(date=assets.start.str[:8])
    a["rank"] = a.sort_values("start").groupby(["subject", "date"]).cumcount()
    out = a.merge(info[["subject", "date", "rank", "Name", "lag", "Rig", "tracker"]], how="outer",
                  on=["subject", "date", "rank"], indicator=True)
    reg = code_table("db/bank_array_regions.csv")
    arrays = {s: dict(zip(d.Bank, d["Array ID"])) for s, d in reg.groupby("Session")}
    return out.rename(columns={"Name": "session"}), arrays, reg


def impute_latency(units, lat):
    """Latency per unit (claims L, reading a): its own estimate when reliable, else its electrode's, the
    array's in the session, the array's across sessions (median), else the region's default. units needs
    session, unit, subject, array, region; lat is the table of all levels."""
    k = lat[keep_latency(lat, "methods")]
    val = {lv: d.set_index(["session", "name"]).lat for lv, d in k.groupby("level")}
    ch = units.unit.str.extract(r"(\d+)")[0].astype(int).astype(str)
    arr = units.array.astype(int).astype(str)
    get = lambda lv, key: val[lv].reindex(pd.MultiIndex.from_arrays([units.session, key])).values
    a = k[k.level == "Array"].merge(units[["session", "subject"]].drop_duplicates(), on="session")
    across = a.groupby(["subject", "name"]).lat.median()
    steps = [("Unit", get("Unit", units.unit)), ("Channel", get("Channel", ch)), ("Array", get("Array", arr)),
             ("Array across sessions", across.reindex(pd.MultiIndex.from_arrays([units.subject, arr])).values),
             ("Default", units.region.map(DEFAULT_LATENCY).values.astype(float))]
    v, src = np.full(len(units), np.nan), np.full(len(units), "", object)
    for name, x in steps:
        m = np.isnan(v) & np.isfinite(x)
        v[m], src[m] = x[m], name
    return np.maximum(v, 40), src


def unit_info(tables, linked, reg):
    """Unit table with subject, electrode bank, array and region from the code's db."""
    u = pd.concat(tables, ignore_index=True)
    u["subject"] = u.session.map(linked.set_index("session").subject)
    u["bank"] = (u.unit.str.extract(r"(\d+)")[0].astype(int) - 1) // 32
    u = u.merge(reg.rename(columns={"Session": "session", "Bank": "bank", "Array ID": "array",
                                    "Region": "region"})[["session", "bank", "array", "region"]],
                on=["session", "bank"], how="left", validate="many_to_one")
    return u


FACE_ARRAYS = {("Pa", 1): "M1", ("Pa", 2): "M1", ("Bo", 3): "M2", ("Re", 6): "M3"}     # Summary/Fig 2b


def pass_two_jobs(units, linked):
    """Arguments of passes.pass_two per session, for the units kept by either stability rule."""
    lt = code_table("db/per_unit_latency-fix_on.csv.gz").set_index(["Session", "Name"]).Latency
    rf = code_table("db/per_unit_rf.csv.gz").set_index(["Session", "Name"])[["x", "y", "r"]]
    key = pd.MultiIndex.from_arrays([units.session, units.unit])
    units["lat_b"] = np.maximum(lt.reindex(key).fillna(units.region.map(DEFAULT_LATENCY).set_axis(key)).values, 40)
    units["lat_c"] = units.region.map(DEFAULT_LATENCY)
    units[["rf_x", "rf_y", "rf_r"]] = rf.reindex(key).values
    units["monkey_face"] = [FACE_ARRAYS.get(k) for k in zip(units.subject, units.array)]
    row = {r["session"]: (i, r) for i, r in enumerate(linked.to_dict("records"))}
    jobs = []
    for s, d in units.groupby("session"):
        i, r = row[s]
        jobs.append((r, s, r["lag"], i, d.unit.values, {q: d["lat_" + q].values for q in "abc"},
                     d[["rf_x", "rf_y", "rf_r"]].values, d.monkey_face.notna().values))
    jobs.sort(key=lambda j: -j[0]["rasters_size"])
    return jobs
