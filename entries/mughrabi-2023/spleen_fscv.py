"""Load the spleen voltammetry recordings of SPARC dataset 418 (version 1) and measure the
norepinephrine (NE) signal of Mughrabi, Gerber et al. (2023), doi:10.1186/s12974-023-02902-x.

Loading
    `Archive` reads version 1's manifest and its files, each pinned by its S3 object version and
    checked against the manifest's SHA-256. `load_all` streams every recording and returns the
    smoothed sweeps in memory.

Where each parameter of the measure comes from ("criterion" is the header of
claims/mughrabi-2023.yaml, "the paper's Qo algorithm", which cites the Methods, the Supplementary
Methods and the authors' code; the code files are also in the dataset under files/code)
    SPAN_SWEEP = 50 samples, moving average within a sweep: criterion, step 1 (extract_fcsv.m).
    BASELINE = sweeps 10 to 40, SEGMENT = 1800 sweeps: criterion, step 1 (main.m).
    CLIP = 0.5 and 99.5 percentiles, SPAN_RHO = 100 sweeps, PROMINENCE = 2200: criterion, steps 2
        and 3 (bounddetect_v2.m). The filter and the reference voltammogram are read from the
        dataset (wvfilt.mat, norms.mat, NEID.mat).
    AFTER = 600 sweeps, one minute after the stimulus end: criterion, step 3.
    SPAN_IO = 100 sweeps (10 s) on io before integrating: Supplementary Methods, last paragraph.
    Eo from the recording of the session with the largest peak: criterion, step 4.
    DT = 0.1 s between sweeps: criterion, step 5 (Methods, cycling frequency of 10 Hz).
    TRAIN, the sweeps the stimulus covers: the files do not hold it. The authors' own table of
        results (data_table.mat, column StimBounds) has 101 to 200 for splenic and splanchnic nerve
        stimulation of 10 s, 101 to 500 for NE injection and 61 to 140 for vagus nerve stimulation
        of 8 s (one of its ten vagus sessions has 141 to 220). A 20 s train is taken as 101 to 300 by the
        same rule. It has one recording of each electrical vagus nerve animal of the dataset, whose timing
        is extended to that animal's other recordings, and no optogenetic recording and none of the
        dataset's splanchnic ones, which are taken as those of the same nerve in the table. These are
        assumptions; the notebook shows the results with other onsets.
Assumptions (the paper and its code leave these open)
    Segments are joined without a gap, as in the authors' stored io traces, which this reproduces
        to 0.002 nA. readFCSV.m as deposited puts 5 empty sweeps between segments; `gap=5`.
    A recording shorter than SEGMENT is padded with NaN, as in main.m. The step from a positive value
        to NaN then counts as a return to zero (rho > 0 is false for NaN in bounddetect_v2.m), so a
        signal that had not returned gets a window if its recording is short and none if it is long.
        The code does this and the paper does not mention it; the notebook shows its effect.
    When several oxidation peaks fall in the accepted band, the highest is taken.
    When the mean voltammogram of a session has no peak in the band, Eo and the trough are the mean
        NE positions of NEID.mat (the code stops with an error there).
"""
import base64
import hashlib
import io
import json
import re
import sqlite3
import tempfile
import time
import urllib.parse
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import fsspec
import matio
import numpy as np
import pandas as pd
from scipy import stats
from scipy.signal import filtfilt, find_peaks

BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/418/"
MANIFEST = BUCKET + "manifest.json?versionId=bc3qfTGnoOXa4bCBNZmjxP5YuNlhAR9y"
GITHUB = ("https://raw.githubusercontent.com/mgerber000/SpleenFSCV/"
          "cc9ae17d6d8fc3cefdddf8adfaf273d64444f08c/")

SPAN_SWEEP, SPAN_RHO, SPAN_IO = 50, 100, 100
BASELINE, SEGMENT, CLIP = (10, 40), 1800, (0.5, 99.5)
PROMINENCE, AFTER, DT = 2200, 600, 0.1


# ---------------------------------------------------------------- reading
def read_url(url, tries=5):
    for k in range(tries):
        try:
            with fsspec.open(url, block_size=2**20) as f:
                return f.read()
        except FileNotFoundError:
            raise
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


class Archive:
    """Version 1 of SPARC:418, by its manifest."""

    def __init__(self):
        raw = read_url(MANIFEST)
        self.manifest_sha256 = hashlib.sha256(raw).hexdigest()
        self.meta = json.loads(raw)
        self.files = {f["path"]: f for f in self.meta["files"]}

    def url(self, path):
        return BUCKET + urllib.parse.quote(path) + "?versionId=" + self.files[path]["s3VersionId"]

    def read(self, path):
        data = read_url(self.url(path))
        check_sha(data, self.files[path]["sha256"], path)
        return data

    def mat(self, path):
        return read_mat(self.read(path))

    def sheet(self, path):
        return pd.read_excel(io.BytesIO(self.read(path)))


def check_sha(data, sha, path):
    if base64.b64encode(hashlib.sha256(data).digest()).decode() != sha:
        raise OSError(f"SHA-256 differs from the manifest: {path}")


def read_mat(data):
    """MATLAB file, including tables and digitalFilter objects. mat-io needs a file name."""
    with tempfile.NamedTemporaryFile(suffix=".mat") as f:
        f.write(data)
        f.flush()
        return matio.load_from_mat(f.name)


def performances(arc):
    p = arc.sheet("files/performances.xlsx")
    p = p.rename(columns={"performance id": "perf", "subject id": "subject",
                          "stimulation type": "type", "intensity (μA)": "uA",
                          "frequency (Hz)": "hz", "train duration (s)": "train_s",
                          "Experimental Condition": "condition"})
    p["perf"] = p.perf.str.removeprefix("perf-")
    p["subject"] = p.subject.str.removeprefix("sub-")
    return p.set_index("perf")[["subject", "type", "uA", "hz", "train_s", "condition"]]


def smooth_columns(y, span):
    """MATLAB smooth(y, span) of each column (odd window, shorter at the ends); no NaN allowed."""
    n, h = y.shape[0], (span - 1 + span % 2) // 2
    c = np.vstack([np.zeros((1, y.shape[1])), np.cumsum(y, 0)])
    i = np.arange(n)
    k = np.minimum(np.minimum(i, n - 1 - i), h)
    return (c[i + k + 1] - c[i - k]) / (2 * k + 1)[:, None]


def parse_segment(data):
    """One exported segment: header, the voltage of each sample and the current, samples x sweeps."""
    lines = data.replace(b"\r\n", b"\n").split(b"\n")
    head = dict(zip(lines[0].decode().split("\t"), lines[1].decode().split("\t")))
    ncol = len(lines[3].split(b"\t"))
    a = np.fromstring(b"\n".join(lines[4:]).replace(b"\t", b" "), sep=" ").reshape(-1, ncol)
    return head, a[:, 0], a[:, 1:]


def _load(job):
    name, urls = job
    sweeps, count, volts, head = [], [], None, None
    for url, sha, path in urls:
        data = read_url(url)
        if sha:
            check_sha(data, sha, path)
        head, v, x = parse_segment(data)
        if volts is not None and not np.array_equal(volts, v):
            raise ValueError(f"voltage differs between segments: {path}")
        volts = v
        sweeps.append(np.float32(smooth_columns(x, SPAN_SWEEP)))
        count.append(x.shape[1])
    return name, dict(I=np.concatenate(sweeps, 1), n=count, V=volts, head=head)


def load_all(arc, workers=4):
    """Every recording: I (nA, smoothed within each sweep, 1000 samples x sweeps), n (sweeps per
    segment), V (volts of each sample), head (acquisition settings) and stem (the file's name)."""
    jobs, stems = {}, {}
    for path, f in arc.files.items():
        m = re.match(r"files/primary/sub-[^/]+/perf-([^/]+)/(.+)_SEGMENT_(\d+)\.tsv$", path)
        if m:
            jobs.setdefault(m[1], []).append((int(m[3]), arc.url(path), f["sha256"], path))
            stems[m[1]] = m[2]
    work = [(k, [x[1:] for x in sorted(v)]) for k, v in jobs.items()]
    with ProcessPoolExecutor(workers) as ex:
        out = dict(ex.map(_load, work))
    for k in out:
        out[k]["stem"] = stems[k]
    return out


def load_github(folder, stem, segments=9):
    """A recording among the example recordings of the authors' repository, first segments only."""
    base = GITHUB + urllib.parse.quote(f"raw data examples/{folder}/{stem}")
    return _load((stem, [(f"{base}_SEGMENT_{i}.tsv", None, None) for i in range(1, segments + 1)]))[1]


def _load_example(job):
    return job, load_github(*job)


def load_examples(jobs, workers=4):
    """Several (folder, stem) recordings of the authors' repository, up to 1800 sweeps of each. A
    recording of 1600 sweeps has 8 segments and is given as (folder, stem, 8)."""
    with ProcessPoolExecutor(workers) as ex:
        return {job[:2]: rec for job, rec in ex.map(_load_example, jobs)}


def example_start(folder, stem):
    """Start of a recording of the authors' repository, from its .db3 file."""
    c = sqlite3.connect(":memory:")
    c.deserialize(read_url(GITHUB + urllib.parse.quote(f"raw data examples/{folder}/{stem}.db3")))
    t = c.execute("select start_time_seconds, timezone from experiment_information_table").fetchone()
    return pd.Timestamp(t[0] + t[1] * 3600, unit="s")


def acquisition(arc):
    """What each recording's .db3 file says: start, stimulator use and number of annotations."""
    paths = [p for p in arc.files if p.endswith(".db3")]
    with ThreadPoolExecutor(16) as ex:
        blobs = list(ex.map(arc.read, paths))
    rows = []
    for p, b in zip(paths, blobs):
        c = sqlite3.connect(":memory:")
        c.deserialize(b)
        par = {k: v for k, _, v in c.execute("select * from experiment_extra_parameters_table")}
        t = c.execute("select start_time_seconds, timezone from experiment_information_table").fetchone()
        rows.append(dict(perf=p.split("/")[3].removeprefix("perf-"), file=p.split("/")[-1],
                         start=pd.Timestamp(t[0] + t[1] * 3600, unit="s"),
                         stim_used=par["8500::stim_used"],
                         annotations=c.execute(
                             "select count(*) from experiment_annotation_table").fetchone()[0]))
    return pd.DataFrame(rows).set_index("perf")


# ---------------------------------------------------------------- the paper's Qo algorithm
def smooth(y, span):
    """MATLAB smooth(y, span): moving average that ignores NaN."""
    y = np.asarray(y, float)
    n = len(y)
    h = (min(span, n) - 1 + min(span, n) % 2) // 2
    ok = np.isfinite(y)
    a, b = np.r_[0, np.cumsum(np.where(ok, y, 0))], np.r_[0, np.cumsum(ok)]
    i = np.arange(n)
    k = np.minimum(np.minimum(i, n - 1 - i), h)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (a[i + k + 1] - a[i - k]) / (b[i + k + 1] - b[i - k])


class Reference:
    """The authors' reference voltammogram, NE positions and filter, from the dataset's code folder."""

    def __init__(self, arc):
        d = "files/code/dependents/"
        self.norm = arc.mat(d + "norms.mat")["normsig"].ravel().astype(float)
        ne = arc.mat(d + "NEID.mat")
        self.peak, self.sd = float(ne["pm"].item()), float(ne["pstd"].item())
        self.trough = float(ne["vb1m"].item())
        self.volts = ne["v"].ravel()
        props = arc.mat(d + "wvfilt.mat")["wvD"].properties.values()
        for p in (getattr(q, "properties", None) for q in props):
            if p and "DynamicName_" in p and str(p["DynamicName_"][0]) == "Coefficients":
                self.fir = np.asarray(p["DynamicValue_"], float).ravel()


def sweeps(rec, total=SEGMENT, gap=0):
    """Background-subtracted sweeps (main.m): segments joined, cut or padded to `total` sweeps
    (None for the whole recording), minus the mean of the baseline sweeps."""
    parts, k = [], 0
    for m in rec["n"]:
        parts += [rec["I"][:, k:k + m].astype(float), np.full((len(rec["I"]), gap), np.nan)]
        k += m
    c = np.concatenate(parts, 1)
    if total and c.shape[1] >= total:
        c = c[:, :total]
    elif total:                                  # main.m also blanks the last recorded sweep
        c = np.pad(c[:, :-1], ((0, 0), (0, total - c.shape[1] + 1)), constant_values=np.nan)
    return c - np.nanmean(c[:, BASELINE[0] - 1:BASELINE[1]], 1)[:, None]


def similarity(c, ref):
    """Dot product of each sweep with the NE voltammogram, clipped and smoothed (bounddetect_v2.m)."""
    r = ref.norm @ c
    lo, hi = np.percentile(r[np.isfinite(r)], CLIP, method="hazen")   # MATLAB prctile
    return smooth(np.where((r > hi) | (r < lo), np.nan, r), SPAN_RHO)


def _peaks(x):
    f = np.flatnonzero(np.isfinite(x))
    return find_peaks(x[f[0]:f[-1] + 1], prominence=PROMINENCE)[0] + f[0] + 1


def window(r, start, end, close_at_end=False):
    """The integration window (bounddetect_v2.m), sweeps counted from 1: (low, high, sweep of the
    highest peak, its height), or None when the signal is sub-threshold. `close_at_end` is NOT in the
    paper: it also accepts the end of the recording as an upper bound, to show signals that had not
    returned to baseline when the recording was cut."""
    tops, dips = _peaks(r), _peaks(-r)
    valid = [p for p in tops if start < p < end + AFTER and r[p - 1] > 0]
    if not valid:
        return None
    pts = sorted([(int(i), 1) for i in dips] + [(int(i), 2) for i in tops])
    j = [i for i, _ in pts].index(valid[0])
    if j == 0:
        pts, j = [(start, 1)] + pts, 1
    if pts[j - 1][0] < start:                    # the stimulus start overrides earlier bounds
        pts[j - 1] = (start, pts[j - 1][1])
    trough = [i for i, kind in pts if kind == 1]
    up, last = r > 0, int(np.flatnonzero(np.isfinite(r))[-1]) + 1
    low, high, kept = [], [], []
    for p in valid:
        rise = [t for t in range(start - 1, p) if not up[t - 1] and up[t]]
        fall = [t for t in range(p + 1, len(r)) if up[t - 1] and not up[t]]
        before = [t for t in trough if start - 1 <= t < p]
        after = [t for t in trough if p + 1 < t <= len(r)]
        lo = rise[-1] if rise else before[-1] if before else None
        hi = fall[0] if fall else after[0] if after else last if close_at_end else None
        low += [lo] if lo is not None else []
        high += [hi] if hi is not None else []
        if lo is not None and hi is not None:
            kept.append(int(p))
    if not kept:
        return None
    best = max(kept, key=lambda p: r[p - 1])
    return int(min(low)), int(max(high)), best, float(r[best - 1])


def oxidation(c, win, ref):
    """Mean voltammogram in the window, filtered, and its NE peak and flanking troughs (dynamicband.m):
    (voltammogram, trough before, peak, trough after), positions from 1, None where absent."""
    wave = filtfilt(ref.fir, [1.0], np.nanmean(c[:, win[0] - 1:win[1]], 1))
    return (wave, *ne_peak(wave, ref))


def ne_peak(wave, ref):
    tops, dips = find_peaks(wave)[0] + 1, find_peaks(-wave)[0] + 1
    near = [p for p in tops if abs(p - ref.peak) < 4 * ref.sd]
    if not near:
        return None, None, None
    e = max(near, key=lambda p: wave[p - 1])
    a, b = dips[dips < e], dips[dips > e]
    return (int(a[-1]) if len(a) else None), int(e), (int(b[0]) if len(b) else None)


def train(row, onset=None):
    """First and last sweep of the stimulus (see TRAIN in the module's docstring). `onset='sheet'`
    takes the 8 s that performances.xlsx gives some splenic recordings, at sweeps 61 to 140;
    `onset='late'` puts vagus and optogenetic trains at sweep 101, and a number puts vagus, optogenetic
    and splanchnic trains at that sweep."""
    if row.type == "NE Injection":
        return 101, 500
    if isinstance(onset, int) and row.type != "Splenic Nerve Stimulation":
        return onset, onset - 1 + int(row.train_s * 10)
    if row.type == "Vagus Nerve Stimulation":
        s = 101 if onset == "late" else 61
        return s, s - 1 + int(row.train_s * 10)
    if row.type == "Splenic Nerve Stimulation":
        return (61, 140) if onset == "sheet" and row.train_s == 8 else (101, 200)
    return 101, 100 + int(row.train_s * 10)


def analyse(perf, recs, ref, total=SEGMENT, gap=0, io_span=SPAN_IO, eo_from="largest", onset=None,
            close_at_end=False):
    """Qo and its parts for every recording. One Eo per subject, from the recording with the largest
    peak of the similarity trace (`eo_from='latest'`: the latest peak, as main.m is written)."""
    rows = {}
    for subject, group in perf.groupby("subject", sort=False):
        c = {p: sweeps(recs[p], total, gap) for p in group.index}
        trains = {p: train(row, onset) for p, row in group.iterrows()}
        rho = {p: similarity(c[p], ref) for p in c}
        win = {p: window(rho[p], *trains[p], close_at_end) for p in c}
        valid = [p for p in c if win[p]]
        eo = trough = source = None
        if valid:
            source = max(valid, key=lambda p: win[p][3 if eo_from == "largest" else 2])
            _, trough, eo, _ = oxidation(c[source], win[source], ref)
        fallback = bool(valid) and (eo is None or trough is None)
        if fallback:
            eo, trough = round(ref.peak), round(ref.trough)
        for p in c:
            out = dict(subject=subject, start=trains[p][0], sweeps=int(np.isfinite(c[p][0]).sum()),
                       low=np.nan, high=np.nan, Qo=0.0, peak_io=0.0, io_at_eo=0.0, similarity=0.0,
                       own_eo=None, eo=eo, trough=trough, eo_source=p == source, fallback=fallback,
                       max_similarity=float(np.nanmax(rho[p][trains[p][0]:trains[p][1] + AFTER])),
                       last_similarity=float(rho[p][np.isfinite(rho[p])][-1]))
            if win[p]:
                lo, hi, _, height = win[p]
                t = np.arange(lo, hi + 1)
                raw = c[p][eo - 1] - c[p][trough - 1]
                y = (smooth(raw, io_span) if io_span else raw)[t - 1]
                ok = np.isfinite(y)
                out.update(low=lo, high=hi, similarity=height, own_eo=oxidation(c[p], win[p], ref)[2],
                           Qo=np.trapezoid(y[ok], DT * t[ok]) / 1000, peak_io=np.nanmax(y),
                           io_at_eo=np.nanmax(c[p][eo - 1][t - 1]))
            out["signal"] = win[p] is not None
            rows[p] = out
    return perf.drop(columns="subject").join(pd.DataFrame(rows).T.infer_objects())


def fixed_window(m, recs, ref, last=1600):
    """NOT in the paper: Qo and peak io of every recording of a table of results `m` over one window,
    from the stimulus onset to sweep `last` (the length of the shortest recordings), at the animal's Eo
    or, where it has none, at the reference positions. It shows what the window rule decides."""
    rows = {}
    for p, r in m.iterrows():
        eo, trough = (r.eo, r.trough) if pd.notna(r.eo) else (round(ref.peak), round(ref.trough))
        c = sweeps(recs[p], None)
        t = np.arange(int(r.start), last + 1)
        y = smooth(c[int(eo) - 1] - c[int(trough) - 1], SPAN_IO)[t - 1]
        rows[p] = dict(Qo_fixed=np.trapezoid(y, DT * t) / 1000, peak_io_fixed=y.max())
    return m.join(pd.DataFrame(rows).T)


VARIANTS = {
    "main": {},
    "io not smoothed (code)": dict(io_span=None),
    "Eo from latest peak (main.m)": dict(eo_from="latest"),
    "5 empty sweeps between segments (code)": dict(gap=5),
    "whole recording, not 180 s": dict(total=None),
    "8 s splenic trains as in the sheet": dict(onset="sheet"),
    "vagus trains from sweep 101": dict(onset="late"),
    "end of recording closes a window (not in the paper)": dict(total=None, close_at_end=True),
}


# ---------------------------------------------------------------- statistics
def posthoc(groups, method):
    """All pairs after a one-way ANOVA with pooled variance, as MATLAB's multcompare: 'tukey'
    (Tukey-Kramer, its default) or 'bonferroni'. Returns the ANOVA's p and {(a, b): p}."""
    names = list(groups)
    x = [np.asarray(groups[k], float) for k in names]
    n = np.array([len(v) for v in x])
    df = n.sum() - len(x)
    mse = sum(((v - v.mean()) ** 2).sum() for v in x) / df
    pairs = {}
    for i in range(len(x)):
        for j in range(i + 1, len(x)):
            t = abs(x[i].mean() - x[j].mean()) / np.sqrt(mse * (1 / n[i] + 1 / n[j]))
            if method == "tukey":
                q = stats.studentized_range.sf(t * np.sqrt(2), len(x), df)
            else:
                q = min(1, 2 * stats.t.sf(t, df) * len(x) * (len(x) - 1) / 2)
            pairs[names[i], names[j]] = float(q)
    return float(stats.f_oneway(*x).pvalue), pairs


def artefact_sweeps(rec, last=900, z=4):
    """Sweeps that stand out from their neighbours (stimulus artefact): SD over the sweep of its
    difference from the mean of the two sweeps beside it, more than `z` robust SDs above the
    median. A standard choice for a check; it decides no outcome."""
    s = rec["I"][:, :last].astype(float)
    d = np.log((s[:, 1:-1] - (s[:, :-2] + s[:, 2:]) / 2).std(0))
    m = np.median(d)
    return np.flatnonzero((d - m) / (1.4826 * np.median(abs(d - m))) > z) + 2
