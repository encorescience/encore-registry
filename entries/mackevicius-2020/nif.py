"""Loading and measures for CRCNS am-4 (Mackevicius, Happ & Fee 2020, NIf recordings).

The data set is one 16.7 GB tar.gz (``am-4/live/data.tar.gz``) on the public S3 bucket
crcnsarchive. A tar.gz cannot be read at random, so ``stream_dataset`` reads it once, in
order, over HTTP, keeps only the annotation files (``analysis.mat``, one per unit), the unit
spreadsheet ``NIfUnits1.xlsx`` and the posting script, and counts the raw ``Audio_*``/``Neural_*``
files of each unit folder without reading them. Nothing is written to disk.

Where each parameter comes from (the analysis code is the dataset's ``code.zip``; its files are
cited by name):

- Units. Singing units are rows with ``singing? == 1``, ``hash? > 0`` and quality >= 3; tutoring
  units the same with ``tutoring? == 1`` (CalculatingSignificanceNeuronByNeuron.m, ``TestMe``).
  Projectors are ``Put Proj? == 1``. Spikes are ``EventTimes{spikeEventNum}`` (first row of the
  cell), selected spikes only (PSTH_elm.m).
- Syllables. Reading "code": selected segments whose label is in the row's ``song syl names``
  (singing) or ``T syl names`` (tutoring), ``[]`` matching an unlabelled segment (PSTH_elm.m).
  Reading "all": every segment of the file. Reading "selected": every selected segment. The
  claims file's header names "selected" and "all"; "code" is what the paper's code does.
- Raster and PSTH. 1 ms bins centred on whole ms; a spike belongs to a syllable's raster when it
  lies within the raster extent plus half a bin (PSTH_elm.m). Extent +-500 ms in the code;
  +-100 and +-200 ms are the claims file's readings.
- Smoothing. "box19": MATLAB ``smooth(y, 19)``, a centred 19-bin moving average with shrinking
  span at the edges (the code: "smoothwin = 19"). "box20": a 20-bin moving average (Methods,
  "smoothed over 20 bins", claims header reading a). "gauss20": a Gaussian over 20 bins with
  sigma 4 bins, the window/5 convention of MATLAB's ``smoothdata`` (claims header reading b; the
  sigma is a standard choice made here).
- Latency. Time of the smoothed PSTH maximum over bins strictly inside -100 to +100 ms (code
  ``indElig``; Methods).
- Single-unit controls. Each syllable's spikes shifted by its own uniform random amount in
  -100 to +100 ms, wrapped circularly within the raster extent (code; Fig. 2e legend). p is
  max(1/n, fraction of controls >= the true statistic) (code); significant when
  p <= 0.05 / number of units tested (Bonferroni; code ``SONGSIG>=(1-.05/sum(TestMe))``).
  Controls are counted in float64, and a control equal to the true statistic up to a relative
  rounding error of 1e-9 (``TIE``) counts as reaching it, as an exact tie does in the code. (The
  first version stored control histograms as float32, which rounded some ties below the true
  value and made p too small; the round-1 verifier found it.)
  Singing statistic in the code: the maximum of the unsmoothed PSTH over bins strictly inside
  -50 to +25 ms, against the same in controls. Tutoring statistic in the code: spikes in
  [0, 25] ms per syllable / 25 ms, upper tail for an increase, lower tail for a dip.
- Number of controls per unit: 10,000, the claims file's standard choice.
- Population. Each unit's smoothed PSTH is z-scored; in the code by the mean and SD of bins
  outside +-100 ms of the +-500 ms PSTH (Figure2_revised.m, ``indBaseline``); in the claims
  header readings over the whole extent. The population mean's maximum within -100 to +100 ms is
  compared with that of controls in which each unit's z-scored PSTH is shifted circularly by its
  own uniform integer shift of -100 to +100 bins (Fig. 2e legend).
"""
import io
import re
import tarfile
import zlib

import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import stats
from scipy.ndimage import convolve1d

DATASET = "crcns:am-4/unversioned"     # CRCNS data sets are not versioned; data.tar.gz MD5 c3b518f1afbf380800b607ca35ba0726
URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/am-4/live/"
DT = 0.001
TIE = 1e-9    # relative tolerance: a control equal to the true statistic up to rounding counts as reaching it


# ---------------------------------------------------------------- loading

def stream_dataset(url=URL + "data.tar.gz", block_size=2**24, progress=None):
    """Read data.tar.gz once as a stream; return (members, kept bytes by name)."""
    import fsspec
    members, keep = [], {}
    with fsspec.open(url, block_size=block_size).open() as f:
        with tarfile.open(fileobj=f, mode="r|gz") as t:
            for n, m in enumerate(t):
                base = m.name.split("/")[-1]
                members.append((m.name, m.size, m.isfile()))
                if m.isfile() and (base == "analysis.mat" or base.endswith(".xlsx")
                                   or base.endswith(".m") or base == "analysis_old.mat"):
                    keep[m.name] = t.extractfile(m).read()
                if progress and n % 2000 == 0:
                    progress(n, m.name)
    return members, keep


def parse_names(s):
    """MATLAB cell string such as "{'a' 'b' []}" to a list ('' for [])."""
    if not isinstance(s, str):
        return []
    return [a if a is not None else "" for a in
            [m.group(1) if m.group(1) is not None else None
             for m in re.finditer(r"'([^']*)'|\[\]", s)]]


def load_table(xlsx_bytes):
    x = pd.read_excel(io.BytesIO(xlsx_bytes))
    x["row"] = np.arange(len(x)) + 2          # MATLAB row (title row is row 1)
    q = x["quality (1 = bad multi, 2 = ok, 3 = single, 4 = good single)"]
    h = x["hash? (2  = unit)"]
    x["single"] = q >= 3
    x["hash"] = h > 0
    x["SING"] = (x["singing?"] == 1) & x["hash"] & x["single"]
    x["TUT"] = (x["tutoring?"] == 1) & x["hash"] & x["single"]
    x["PROJ"] = x["Put Proj?"] == 1
    day = pd.to_datetime(x["day"].astype(str).str[:10])
    x["age"] = (day - pd.to_datetime(x["birthday"])).dt.days
    x["song_names"] = x["song syl names"].map(parse_names)
    x["tutor_names"] = x["T syl names"].map(parse_names)
    return x.set_index("row", drop=False)


def _s(v):
    if isinstance(v, str):
        return v
    return ""


class _Struct:
    def __init__(self, d):
        self.__dict__.update(d)
        self._fieldnames = list(d)


def _h5(f, o):
    """MATLAB 7.3 (HDF5) object to the shapes scipy.io.loadmat(squeeze_me=True) gives."""
    import h5py
    cls = o.attrs.get("MATLAB_class", b"")
    cls = cls.decode() if isinstance(cls, bytes) else cls
    if isinstance(o, h5py.Group):
        return _Struct({k: _h5(f, o[k]) for k in o if not k.startswith("#")})
    if o.attrs.get("MATLAB_empty", 0):
        return np.zeros(0) if cls != "char" else ""
    v = o[()]
    if cls == "cell" or v.dtype == h5py.ref_dtype:
        out = np.empty(v.shape, object)
        for idx in np.ndindex(v.shape):
            out[idx] = _h5(f, f[v[idx]])
        out = out.T
        return out.squeeze() if out.size != 1 else out.reshape(-1)[0]
    if cls == "char":
        return "".join(chr(c) for c in v.T.ravel())
    v = v.T
    return v.squeeze() if v.size != 1 else v.reshape(-1)[0]


def read_dbase(mat_bytes):
    """dbase from analysis.mat, MATLAB 5 (scipy) or 7.3 (HDF5) format."""
    if b"MATLAB 7.3" in mat_bytes[:128]:
        import h5py
        f = h5py.File(io.BytesIO(mat_bytes), "r")
        return _h5(f, f["dbase"])
    return sio.loadmat(io.BytesIO(mat_bytes), squeeze_me=True, struct_as_record=False)["dbase"]


def parse_unit(mat_bytes, event_num):
    """Reduce one analysis.mat to the per-file segments and the unit's selected spikes (s)."""
    d = read_dbase(mat_bytes)
    fs = float(d.Fs)
    st = np.atleast_1d(d.SegmentTimes)
    nfiles = len(np.atleast_1d(d.FileLength))
    ev = np.atleast_1d(d.EventTimes)[event_num - 1]
    evs = np.atleast_1d(d.EventIsSelected)[event_num - 1]
    files = []
    for i in range(nfiles):
        seg = np.asarray(st[i], dtype=float).reshape(-1, 2) if np.size(st[i]) else np.zeros((0, 2))
        tit = np.atleast_1d(d.SegmentTitles[i]) if np.size(d.SegmentTitles[i]) else []
        tit = [_s(v) for v in tit][: len(seg)]
        sel = np.atleast_1d(np.asarray(d.SegmentIsSelected[i])).astype(int)
        sp = np.atleast_1d(np.asarray(ev[0, i] if ev.ndim == 2 else ev[i], dtype=float)).ravel()
        ss = np.atleast_1d(np.asarray(evs[0, i] if evs.ndim == 2 else evs[i])).ravel()
        if len(sel) != len(seg):
            sel = np.zeros(len(seg), int) if len(sel) == 0 else sel
        files.append(dict(on=seg[:, 0] / fs, off=seg[:, 1] / fs, label=tit, sel=sel,
                          spikes=np.sort(sp[ss == 1] / fs) if len(sp) else np.zeros(0),
                          nspk_all=len(sp), length=float(np.atleast_1d(d.FileLength)[i]) / fs))
    return dict(fs=fs, files=files, nfiles=nfiles,
                event_functions=[str(v) for v in np.atleast_1d(d.EventFunctions)])


def build(members, keep):
    """Spreadsheet plus one reduced unit per row; folder of each row from its name."""
    tab = load_table(keep["data/NIfUnits1.xlsx"])
    folders = {}
    for name in keep:
        m = re.match(r"data/(row(\d+)_[^/]+)/analysis\.mat$", name)
        if m:
            folders[int(m.group(2))] = m.group(1)
    units = {}
    for row in tab.index:
        if row in folders:
            units[row] = parse_unit(keep[f"data/{folders[row]}/analysis.mat"],
                                    int(tab.loc[row, "spikeEventNum"]))
    return tab, folders, units


# ---------------------------------------------------------------- syllables and rasters

def syllables(unit, names, mode="code", align="onset"):
    """List of (file, time, label, gap_after) for the syllables of a reading.

    gap_after: to the next syllable of the same reading in the file, or to the file end
    (PSTH_elm.m, 'gapdur' for offsets)."""
    out = []
    for fi, f in enumerate(unit["files"]):
        n = len(f["on"])
        if n == 0:
            continue
        lab = f["label"] + [""] * (n - len(f["label"]))
        sel = f["sel"] if len(f["sel"]) == n else np.zeros(n, int)
        if mode == "code":
            keep = [(sel[i] == 1) and (lab[i] in names) for i in range(n)]
        elif mode == "selected":
            keep = [sel[i] == 1 for i in range(n)]
        else:
            keep = [True] * n
        idx = [i for i in range(n) if keep[i]]
        for j, i in enumerate(idx):
            nxt = f["on"][idx[j + 1]] if j + 1 < len(idx) else f["length"]
            t = f["on"][i] if align == "onset" else f["off"][i]
            out.append((fi, t, lab[i], nxt - f["off"][i]))
    return out


def raster(unit, syls, extent=0.5):
    """Spike times relative to each syllable within +-extent (+ half a bin); (t, syl index, n)."""
    ts, ids = [], []
    for k, (fi, t0, _, _) in enumerate(syls):
        sp = unit["files"][fi]["spikes"]
        lo, hi = np.searchsorted(sp, [t0 - extent - DT / 2, t0 + extent + DT / 2])
        r = sp[lo:hi] - t0
        r = r[(r > -extent - DT / 2) & (r < extent + DT / 2)]
        ts.append(r)
        ids.append(np.full(len(r), k))
    if ts:
        return np.concatenate(ts), np.concatenate(ids), len(syls)
    return np.zeros(0), np.zeros(0, int), 0


def bin_index(t, extent):
    """Bin (centres every ms from -extent to +extent) of each time, as MATLAB hist does."""
    nb = int(round(2 * extent / DT)) + 1
    i = np.floor((t + extent) / DT + 0.5).astype(int)
    return np.clip(i, 0, nb - 1), nb


def psth(t, nsyl, extent):
    i, nb = bin_index(t, extent)
    return np.bincount(i, minlength=nb) / max(nsyl, 1) / DT


def centres(extent):
    nb = int(round(2 * extent / DT)) + 1
    return np.round(np.linspace(-extent, extent, nb), 6)


def smooth(y, how):
    """Smooth along the last axis."""
    y = np.asarray(y, float)
    if how == "none":
        return y
    if how == "box19":                        # MATLAB smooth(y,19)
        span = 19
        k = np.ones(span) / span
        out = convolve1d(y, k, axis=-1, mode="constant")
        n = y.shape[-1]
        h = span // 2
        cs = np.cumsum(np.concatenate([np.zeros(y.shape[:-1] + (1,)), y], axis=-1), axis=-1)
        for i in range(h):                    # shrinking odd span at the edges
            w = 2 * i + 1
            out[..., i] = (cs[..., w] - cs[..., 0]) / w
            out[..., n - 1 - i] = (cs[..., n] - cs[..., n - w]) / w
        return out
    if how == "box20":
        return convolve1d(y, np.ones(20) / 20, axis=-1, mode="nearest", origin=0)
    if how == "gauss20":
        x = np.arange(20) - 9.5
        k = np.exp(-0.5 * (x / 4.0) ** 2)
        return convolve1d(y, k / k.sum(), axis=-1, mode="nearest")
    raise ValueError(how)


def latency(sm, extent):
    c = centres(extent)
    w = np.where((c > -0.1) & (c < 0.1))[0]
    return c[w[np.argmax(sm[..., w], axis=-1)]]


# ---------------------------------------------------------------- single-unit tests

def _control_hists(t, ids, nsyl, extent, rng, n, b0, b1, chunk=500):
    """Histograms (counts) over bins b0..b1 of n control rasters."""
    nb_win = b1 - b0 + 1
    L = 2 * extent
    out = np.empty((n, nb_win), np.float64)     # float64: float32 rounds ties below the true value
    for s in range(0, n, chunk):
        m = min(chunk, n - s)
        sh = rng.uniform(-0.1, 0.1, size=(m, nsyl))
        tt = np.mod(t[None, :] + sh[:, ids] + extent, L) - extent
        bi, _ = bin_index(tt, extent)
        ok = (bi >= b0) & (bi <= b1)
        rows = np.broadcast_to(np.arange(m)[:, None], bi.shape)
        flat = rows[ok] * nb_win + (bi[ok] - b0)
        out[s:s + m] = np.bincount(flat, minlength=m * nb_win).reshape(m, nb_win)
    return out


def singing_test(t, ids, nsyl, rng, n=10000, extent=0.5, how="code", window="a",
                 win=(-0.05, 0.025)):
    """Peak test. how='code': unsmoothed max in the window (code); otherwise the smoothing
    named. window 'a': max within win vs controls' max within win; 'b': max over the latency
    window (-100, 100) vs controls' max there, latency required inside win."""
    c = centres(extent)
    margin = 0 if how in ("code", "none") else 12
    sm_how = "none" if how == "code" else how
    if window == "a":
        w = np.where((c > win[0] - 1e-9) & (c < win[1] + 1e-9))[0] if how != "code" else \
            np.where((c > win[0]) & (c < win[1]))[0]
    else:
        w = np.where((c > -0.1) & (c < 0.1))[0]
    b0, b1 = max(w[0] - margin, 0), min(w[-1] + margin, len(c) - 1)
    # restrict spikes to those that can reach b0..b1 after a shift of up to 100 ms
    if extent >= 0.3:
        keep = (t > c[b0] - 0.1 - DT) & (t < c[b1] + 0.1 + DT)
        tt, ii = t[keep], ids[keep]
    else:
        tt, ii = t, ids
    real = psth(t, nsyl, extent)
    real_sm = smooth(real, sm_how)
    stat = real_sm[w].max()
    H = _control_hists(tt, ii, nsyl, extent, rng, n, b0, b1) / max(nsyl, 1) / DT
    if sm_how != "none":
        H = smooth(H, sm_how)
    ctrl = H[:, (w - b0)].max(axis=1)
    p = max(1.0 / n, np.mean(ctrl >= stat - TIE * abs(stat)))
    return p, stat


def tutoring_test(t, ids, nsyl, rng, n=10000, extent=0.5, how="code", stat="count",
                  win=(0.0, 0.025)):
    """Window test after onset (or offset). stat='count': spikes in [win] per syllable per s
    (code). 'mean'/'max': mean or maximum of the smoothed PSTH over bin centres in win.
    Returns p for an increase (upper tail), p for a dip (lower tail), the true statistic and
    the mean of the controls' statistic."""
    c = centres(extent)
    L = 2 * extent
    if stat == "count":
        def f(x):
            return np.sum((x >= win[0]) & (x <= win[1]), axis=-1) / max(nsyl, 1) / (win[1] - win[0])
        real = f(t)
        keep = (t > win[0] - 0.1 - DT) & (t < win[1] + 0.1 + DT) if extent >= 0.3 else \
            np.ones(len(t), bool)
        tt, ii = t[keep], ids[keep]
        ctrl = np.empty(n)
        for s in range(0, n, 500):
            m = min(500, n - s)
            sh = rng.uniform(-0.1, 0.1, size=(m, nsyl))
            x = np.mod(tt[None, :] + sh[:, ii] + extent, L) - extent
            ctrl[s:s + m] = f(x)
    else:
        w = np.where((c >= win[0] - 1e-9) & (c <= win[1] + 1e-9))[0]
        b0, b1 = max(w[0] - 12, 0), min(w[-1] + 12, len(c) - 1)
        if extent >= 0.3:
            keep = (t > c[b0] - 0.1 - DT) & (t < c[b1] + 0.1 + DT)
            tt, ii = t[keep], ids[keep]
        else:
            tt, ii = t, ids
        red = np.mean if stat == "mean" else np.max
        real = red(smooth(psth(t, nsyl, extent), how)[w])
        H = smooth(_control_hists(tt, ii, nsyl, extent, rng, n, b0, b1) / max(nsyl, 1) / DT, how)
        ctrl = red(H[:, w - b0], axis=1)
    p_up = max(1.0 / n, np.mean(ctrl >= real - TIE * abs(real)))
    p_dn = max(1.0 / n, np.mean(ctrl <= real + TIE * abs(real)))
    return p_up, p_dn, float(real), float(np.mean(ctrl))


def cut(t, ids, extent):
    """The raster of a smaller extent, from a +-500 ms one."""
    k = (t > -extent - DT / 2) & (t < extent + DT / 2)
    return t[k], ids[k]


def _job(args):
    kind, row, t, ids, nsyl, cfg, seed_, n = args
    rng = np.random.default_rng([seed_, row, cfg["index"]])
    tt, ii = cut(t, ids, cfg["extent"])
    out = dict(row=row, nsyl=nsyl, nspk=len(tt), **{k: v for k, v in cfg.items()})
    if nsyl == 0:
        return out
    sm = smooth(psth(tt, nsyl, cfg["extent"]), "box19" if cfg["how"] == "code" else cfg["how"])
    out["latency"] = float(latency(sm, cfg["extent"]))
    if kind == "sing":
        p, st = singing_test(tt, ii, nsyl, rng, n=n, extent=cfg["extent"], how=cfg["how"],
                             window=cfg["window"], win=cfg["win"])
        out.update(p=p, value=st)
    else:
        pu, pd_, st, cm = tutoring_test(tt, ii, nsyl, rng, n=n, extent=cfg["extent"],
                                        how=cfg["how"], stat=cfg["stat"], win=cfg["win"])
        out.update(p_up=pu, p_dn=pd_, value=st, ctrl_mean=cm)
    return out


def run_tests(kind, rasters, configs, seed_, n=10000, workers=3):
    """Run single-unit tests for every unit and config, in parallel processes.

    rasters: {row: (t, ids, nsyl)} at +-500 ms. Each unit and config draws from its own
    generator, seeded by [claim seed, row, config index], so results do not depend on order."""
    from concurrent.futures import ProcessPoolExecutor
    jobs = [(kind, r, t, i, ns, cfg, seed_, n) for cfg in configs
            for r, (t, i, ns) in rasters.items()]
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_job, jobs, chunksize=4))
    return pd.DataFrame(res)


# ---------------------------------------------------------------- population

def zscore(sm, extent, how="code"):
    """z-score each row: code, by bins outside +-100 ms; header, over the whole extent.
    A unit with no spike in the baseline has no SD and gives NaN; callers drop it."""
    c = centres(extent)
    base = (c < -0.1) | (c > 0.1) if how == "code" else np.ones(len(c), bool)
    mu = sm[:, base].mean(axis=1, keepdims=True)
    sd = sm[:, base].std(axis=1, ddof=1, keepdims=True)
    return (sm - mu) / sd


def population_test(Z, extent, rng, n=100000, chunk=2000):
    """Peak of the mean z-scored PSTH in (-100,100) ms against circularly shifted controls.

    Each unit's PSTH is shifted by its own uniform integer amount in -100 to +100 ms (Methods,
    Analysis of neural data, "shifting the PSTH of each individual neuron by a different random
    amount (uniform between -100 and 100 ms)"). Two comparisons, the claims header's readings:
    (a) n_exceed, the controls whose peak in the window reaches the true peak; (b) n_exceed_all,
    the control values, every window bin of every control average, that reach it, out of
    n_values (as Figure5_revised.m compares the peak with every bin of its shuffles).

    Returns latency (s), peak, both counts, controls' peak maxima summary, and the pooled control
    values' 0.5 and 99.5 percentiles within the window (the p = 0.01 two-sided band)."""
    c = centres(extent)
    w = np.where((c > -0.1) & (c < 0.1))[0]
    pop = Z.mean(axis=0)
    peak = pop[w].max()
    lat = c[w[np.argmax(pop[w])]]
    nu, nb = Z.shape
    shifts = np.arange(-100, 101)
    # rolled[u, k, :] = Z[u] rolled by shifts[k], at window bins
    rolled = np.stack([np.stack([np.roll(Z[u], s)[w] for s in shifts]) for u in range(nu)])
    cnt = cnt_all = 0
    maxima = []
    band_samples = []
    for s in range(0, n, chunk):
        m = min(chunk, n - s)
        K = rng.integers(0, len(shifts), size=(m, nu))
        acc = np.zeros((m, len(w)))
        for u in range(nu):
            acc += rolled[u][K[:, u]]
        acc /= nu
        mx = acc.max(axis=1)
        cnt += int(np.sum(mx >= peak))
        cnt_all += int(np.sum(acc[mx >= peak] >= peak))   # only a control whose peak reaches it has values that do
        maxima.append(mx)
        if s < 20000:
            band_samples.append(acc)
    maxima = np.concatenate(maxima)
    bs = np.concatenate(band_samples)
    return dict(latency=lat, peak=peak, n_exceed=cnt, n=n, p=max(cnt, 1) / n if cnt else 0.0,
                n_exceed_all=cnt_all, n_values=n * len(w),
                ctrl_max=float(maxima.max()), band=(float(np.percentile(bs, 0.5)),
                                                    float(np.percentile(bs, 99.5))), pop=pop)


# ---------------------------------------------------------------- selectivity

def counts_by_type(unit, names, align_win=(-0.05, 0.02)):
    """Spike counts per labelled syllable (code selection) in a window around onset, by type.
    Unlabelled syllables are left out (Figure4_revised.m)."""
    out = {}
    for nm in names:
        if nm == "":
            continue
        syls = syllables(unit, [nm], "code")
        if not syls:
            continue
        cnt = []
        for fi, t0, _, _ in syls:
            sp = unit["files"][fi]["spikes"] - t0
            cnt.append(int(np.sum((sp > align_win[0] - DT / 2) & (sp < align_win[1] + DT / 2))))
        out[nm] = np.array(cnt)
    return out


def anova(groups):
    g = [v for v in groups.values() if len(v) > 0]
    if len(g) < 2:
        return np.nan, np.nan, sum(len(v) for v in g)
    F, p = stats.f_oneway(*g)
    return float(F), float(p), sum(len(v) for v in g)


def seed(key):
    return zlib.crc32(key.encode())
