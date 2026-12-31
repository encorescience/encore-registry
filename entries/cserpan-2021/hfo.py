"""Loading and measures for OpenNeuro ds003555 (scalp EEG and HFO markings of 30 children).

Everything is read into memory from the pinned snapshot 1.0.1; nothing is written to disk.

Where the parameters come from
------------------------------
* HFOs: the accepted events (EvPassRejection = 1) of the deposited *_events.tsv files. The claims
  file says the deposited markings are the events to use.
* 80 to 250 Hz filter: the coefficients of the paper's detector (FILTER_URL, designed for 2000 Hz,
  the rate of the deposited bipolar runs), applied forwards and backwards as in +Core/FilterSignal.m.
* Channel with the highest rate: Methods, HFO characterization. Ties go to the first channel in the
  montage order, which is what MATLAB's max returns (a standard choice).
* Frequency: the mean of the stored crest frequency (fmax_FR) and trough frequency (Ftrough) of each
  event. The paper's words are "the frequency of the crest and trough waves of the HFO" (Methods, HFO
  characterization); the notebook shows that this gives Table 1's values. The two readings the claims
  file names, crest spacing and fmax_FR alone, are computed too.
* Duration: indDuration / 2000 Hz. Amplitude: Amplpp. The notebook shows both against Table 1.
* Reliability: +Reproducibility/getTestReTest.m of the detector, as the claims file describes it.
* An odd last 5-min interval is dropped when 10-min intervals are formed, the reading the claims file
  says the paper best supports: "10-min data intervals" (Results, Reliability of HFO detection,
  paragraph 2) and "event numbers in fix length interval" (comments of getTestReTest.m). An assumption;
  drop_odd=False keeps it.
* The limit of the reliability for many permutations (settled_reliability) is this attempt's check of how
  much the 2500 products per pair matter; no outcome is taken from another number of products.
* Quartiles: MATLAB's prctile (numpy's "hazen"). Rank tests: MATLAB's ranksum and signrank.
"""
import concurrent.futures as cf
import io
import itertools
import re
import time
import urllib.request
import xml.etree.ElementTree as ET

import numpy as np
import pandas as pd
import requests
import scipy.io
from scipy import stats
from scipy.signal import filtfilt

DATASET_ID = "ds003555"
SNAPSHOT = "1.0.1"
API = "https://openneuro.org/crn/graphql"
DETECTOR_COMMIT = "4632ee5ac01b9ae9799659ee459a8c86230d6bd0"
FILTER_URL = ("https://raw.githubusercontent.com/ZurichNCH/Automatic-High-Frequency-Oscillation-Detector/"
              f"{DETECTOR_COMMIT}/%2BDemo/Spec/Scalp/Parameters/RSpecScalpPara.mat")
PAPER_XML = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8042248"
FS = 2000            # Hz, sampling rate of the deposited bipolar runs (EDF headers)
RUN_S = 300          # s, length of a run
N_PATIENTS = 30


# ---------------------------------------------------------------- reading
def fetch(url, first=None, last=None, tries=5):
    """Bytes of a URL (or of a byte range of it), with retries."""
    for k in range(tries):
        try:
            req = urllib.request.Request(url)
            if first is not None:
                req.add_header("Range", f"bytes={first}-{last}")
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def list_files(tag=SNAPSHOT):
    """Table of the snapshot's files: filename, size, id (checksum), url (pinned to the snapshot)."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET_ID, tag))
    for k in range(5):
        r = requests.post(API, json={"query": query}, timeout=120)
        if r.ok and r.json().get("data"):
            break
        time.sleep(3 * (k + 1))
    f = pd.DataFrame(r.json()["data"]["snapshot"]["files"])
    f = f[~f.directory.astype(bool)].copy()
    f["url"] = f.urls.str[0]
    return f.set_index("filename").drop(columns=["directory", "urls"])


def load_tables(files):
    """participants, events of all runs (with `sub`, `run`), and data intervals of all subjects."""
    want = [n for n in files.index if n == "participants.tsv" or n.endswith("_events.tsv")
            or n.endswith("DataIntervals.tsv")]
    with cf.ThreadPoolExecutor(12) as ex:
        raw = dict(zip(want, ex.map(lambda n: fetch(files.url[n]), want)))
    ev, iv = [], []
    for name, b in raw.items():
        if name == "participants.tsv":
            participants = pd.read_csv(io.BytesIO(b), sep="\t")
            continue
        t = pd.read_csv(io.BytesIO(b), sep="\t")
        t["sub"] = int(re.search(r"sub-(\d+)", name)[1])
        if name.endswith("_events.tsv"):
            t["run"] = int(re.search(r"run-(\d+)", name)[1])
            ev.append(t)
        else:
            iv.append(t)
    events = pd.concat(ev, ignore_index=True).sort_values(["sub", "run", "nChannel", "indStart"])
    # fmax_FR and Ftrough are averaged only where the event has a trough (see the notebook)
    events["freq"] = (events.fmax_FR + events.Ftrough) / 2
    events["dur_ms"] = events.indDuration / FS * 1000
    return participants, events.reset_index(drop=True), pd.concat(iv).sort_values(["sub", "StartInd"])


def table1():
    """Table 1 of the paper (PMC8042248), one row per patient, read from its JATS XML."""
    root = ET.fromstring(fetch(PAPER_XML))
    wrap = next(w for w in root.iter("table-wrap") if w.get("id") == "fcab052-T1")
    rows = [["".join(td.itertext()).strip() for td in tr.iter("td")] for tr in wrap.iter("tr")]
    cols = ["patient", "age", "sex", "cls", "aet", "seizures", "n_int", "n_hfo", "rate", "freq",
            "dur", "amp", "snr", "rba", "channel", "rel10"]
    t = pd.DataFrame([r for r in rows if len(r) == len(cols)], columns=cols)
    for c in cols:
        if c not in ("sex", "cls", "aet", "channel"):
            t[c] = pd.to_numeric(t[c], errors="coerce")
    t["csws"] = t.cls.str.contains("CSWS")
    t["focal"] = t.cls.str.lower().str.startswith("focal")
    t["aetiology"] = t.aet.str.split(":").str[0].str.strip().str.lower()
    return t.astype({"patient": int, "n_int": int, "n_hfo": int}).set_index("patient")


def ripple_filter():
    m = scipy.io.loadmat(io.BytesIO(fetch(FILTER_URL)), squeeze_me=True, struct_as_record=False)
    return m["DetPara"].FilterPara


def edf_header(b):
    n = int(b[252:256])
    h, p = {"n": n, "records": int(b[236:244]), "size": 256 * (n + 1)}, 256
    for name, w in [("label", 16), ("transducer", 80), ("dim", 8), ("pmin", 8), ("pmax", 8), ("dmin", 8),
                    ("dmax", 8), ("prefilter", 80), ("ns", 8)]:
        h[name] = [b[p + i * w:p + (i + 1) * w].decode("latin1").strip() for i in range(n)]
        p += n * w
    return h


def edf_signal(h, samples, channel):
    """One channel of an array (records, channels, samples per record), scaled by the EDF header."""
    i = h["label"].index(channel)
    lo, hi, dlo, dhi = (float(h[k][i]) for k in ("pmin", "pmax", "dmin", "dmax"))
    return (samples[:, i].ravel().astype(float) - dlo) * (hi - lo) / (dhi - dlo) + lo


def run_name(sub, run):
    return f"derivatives/sub-{sub:02d}/ses-01/eeg/sub-{sub:02d}_ses-01_task-hfo_run-{run:02d}_eeg.edf"


def extrema_frequency(x):
    """Frequency from the mean spacing of successive crests and troughs of a filtered event."""
    s = np.sign(np.diff(x))
    k = np.flatnonzero(s[1:] * s[:-1] < 0) + 1
    return FS * (len(k) - 1) / 2 / (k[-1] - k[0]) if len(k) > 1 else np.nan


def _scan(job):
    """Read one run and reduce it: RMS of the filtered signal per channel wanted, and its events."""
    url, sub, run, channels, events, b = job
    data = fetch(url)
    h = edf_header(data)
    a = np.frombuffer(data, "<i2", offset=h["size"]).reshape(h["records"], h["n"], int(h["ns"][0]))
    out = {"sub": sub, "run": run, "fs": int(h["ns"][0]) * h["records"] / RUN_S, "n_channels": h["n"],
           "dim": sorted(set(h["dim"])), "fingerprint": edf_signal(h, a, "Cz-Pz").reshape(RUN_S, -1).std(axis=1)}
    rms, evs = [], []
    for ch in channels:
        y = filtfilt(b, [1.0], edf_signal(h, a, ch))
        sec = np.sqrt((y.reshape(RUN_S, -1) ** 2).mean(axis=1))
        rms.append({"sub": sub, "run": run, "channel": ch, "rms": np.sqrt(np.mean(y ** 2)),
                    "rms_1s": sec.mean(), "median_1s": np.median(sec)})
        for idx, i, j in events[events.strChannelName == ch][["indStart", "indStop"]].itertuples():
            z = y[int(i) - 1:int(j)]           # the indices are MATLAB's, from 1
            evs.append({"event": idx, "freq_spacing": extrema_frequency(z), "my_rms": np.sqrt(np.mean(z ** 2)),
                        "my_p2p": np.ptp(z)})
    out["rms"], out["events"] = rms, evs
    return out


def scan_runs(files, events, channels, workers=8):
    """Stream every run once. `channels` maps a subject to the channels wanted.

    Returns a table of runs, a table of RMS values (uV) and a table of event measures."""
    b = ripple_filter().bCoef
    acc = events[events.EvPassRejection == 1]
    jobs = [(files.url[run_name(s, r)], s, r, channels[s], acc[(acc["sub"] == s) & (acc.run == r)], b)
            for s, r in events[["sub", "run"]].drop_duplicates().itertuples(index=False)]
    with cf.ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_scan, jobs))
    runs = pd.DataFrame([{k: v for k, v in r.items() if k not in ("rms", "events")} for r in res])
    rms = pd.DataFrame([x for r in res for x in r["rms"]])
    return runs, rms, pd.DataFrame([x for r in res for x in r["events"]]).set_index("event")


def raw_segment(files, sub, start, seconds):
    """All channels of `seconds` of a raw recording from sample `start` (counted from 1), and its rate."""
    url = files.url[f"sub-{sub:02d}/ses-01/eeg/sub-{sub:02d}_ses-01_task-hfo_eeg.edf"]
    h = edf_header(fetch(url, 0, 8191))
    ns = int(h["ns"][0])
    rec, block = (start - 1) // ns, ns * h["n"] * 2
    first = h["size"] + rec * block
    a = np.frombuffer(fetch(url, first, first + (seconds + 1) * block - 1), "<i2")
    a = a.reshape(seconds + 1, h["n"], ns)
    o = (start - 1) - rec * ns
    return {c: edf_signal(h, a, c)[o:o + seconds * ns] for c in h["label"]}, ns


# ---------------------------------------------------------------- per patient
def rate_matrix(accepted, sub, runs, montage):
    """Accepted events per run (rows) and channel (columns), zeros included."""
    q = accepted[(accepted["sub"] == sub) & accepted.run.isin(runs)]
    m = q.groupby(["run", "strChannelName"]).size().unstack(fill_value=0)
    return m.reindex(index=list(runs), columns=list(montage), fill_value=0)


def paper_runs(accepted, rms, t1, n_runs):
    """The deposited runs that Table 1 describes, per patient: a list of the sets of runs that agree.

    A set agrees when it has Table 1's number of intervals and, on Table 1's channel, its number of
    HFOs, and the mean duration, amplitude and SNR within the table's rounding. Patient 30's amplitude
    is left out of the match, because the table prints it on another scale (see the notebook)."""
    out = {}
    for s in t1.index:
        t, q = t1.loc[s], accepted[(accepted["sub"] == s) & (accepted.strChannelName == t1.channel[s])]
        good = []
        for c in itertools.combinations(range(1, n_runs[s] + 1), t.n_int):
            z = q[q.run.isin(c)]
            if (len(z) == t.n_hfo and abs(z.dur_ms.mean() - t.dur) <= 0.6 and abs(z.SNR.mean() - t.snr) <= 0.06
                    and (s == 30 or abs(z.Amplpp.mean() / 2 - t.amp) <= 0.06)):
                good.append(c)
        out[s] = good
    return out


def patient_table(accepted, rms, ev_measures, runs_of, montage, channel_of=None):
    """One row per patient for a choice of runs. `channel_of` fixes the channel; default, the busiest."""
    rows = []
    for s, runs in runs_of.items():
        m = rate_matrix(accepted, s, runs, montage)
        tot, minutes = m.sum(), len(runs) * RUN_S / 60
        ch = tot.idxmax() if channel_of is None else channel_of[s]
        q = accepted[(accepted["sub"] == s) & accepted.run.isin(runs) & (accepted.strChannelName == ch)]
        r = rms[(rms["sub"] == s) & (rms.channel == ch) & rms.run.isin(runs)]
        assert len(r) == len(runs), (s, ch)
        rows.append({"sub": s, "n_runs": len(runs), "minutes": minutes, "channel": ch, "n_hfo": len(q),
                     "tied": int((tot == tot.max()).sum()), "rate_a": tot[ch] / minutes, "rate_b": tot.sum() / minutes,
                     "freq": q.freq.mean(), "freq_fmax": q.fmax_FR.mean(), "freq_trough": q.Ftrough.mean(),
                     "freq_spacing": ev_measures.freq_spacing.reindex(q.index).mean(), "dur": q.dur_ms.mean(),
                     "amp": q.Amplpp.mean(), "amp_event": q.EventPeak2Peak.mean(), "snr": q.SNR.mean(),
                     "rba_a": r.rms.mean(), "rba_b": np.sqrt((r.rms ** 2).mean()), "rba_1s": r.rms_1s.mean(),
                     "rba_med": r.median_1s.median()})
    return pd.DataFrame(rows).set_index("sub")


# ---------------------------------------------------------------- statistics
def iqr(x):
    x = np.asarray(x, float)
    x = x[~np.isnan(x)]
    return float(np.subtract(*np.percentile(x, [75, 25], method="hazen")))


def med_iqr(x):
    return float(np.nanmedian(x)), iqr(x)


def ranksum(x, y):
    """Two-sided P of MATLAB's ranksum: exact for small samples, else normal with tie correction."""
    x, y = np.asarray(x)[~np.isnan(x)], np.asarray(y)[~np.isnan(y)]
    exact = min(len(x), len(y)) < 10 and len(x) + len(y) < 20
    return float(stats.mannwhitneyu(x, y, method="exact" if exact else "asymptotic").pvalue)


def signrank(d):
    """Two-sided P of MATLAB's signrank on differences: zeros dropped, exact up to 15, else normal."""
    d = np.asarray(d, float)
    d = d[(d != 0) & ~np.isnan(d)]
    n, r = len(d), stats.rankdata(np.abs(d))
    w = r[d > 0].sum()
    if n <= 15:
        sums = np.array([0.0])
        for v in r:
            sums = np.concatenate([sums, sums + v])
        return n, float(min(1, 2 * min((sums <= w + 1e-9).mean(), (sums >= w - 1e-9).mean())))
    ties = np.unique(r, return_counts=True)[1]
    sd = np.sqrt((n * (n + 1) * (2 * n + 1) - (ties ** 3 - ties).sum() / 2) / 24)
    return n, float(2 * stats.norm.sf(abs(w - n * (n + 1) / 4) / sd))


def spearman(x, y):
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = ~np.isnan(x) & ~np.isnan(y)
    r = stats.spearmanr(x[ok], y[ok])
    return float(r.statistic), float(r.pvalue), int(ok.sum())


def ols(y, columns):
    """Least squares with an intercept: table of coefficient, 95% interval and P."""
    X = np.column_stack([np.ones(len(y))] + [np.asarray(c, float) for c in columns.values()])
    b, *_ = np.linalg.lstsq(X, np.asarray(y, float), rcond=None)
    dof = len(y) - X.shape[1]
    e = y - X @ b
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * (e @ e) / dof)
    q = stats.t.ppf(0.975, dof)
    return pd.DataFrame({"coef": b, "low": b - q * se, "high": b + q * se, "p": 2 * stats.t.sf(np.abs(b / se), dof)},
                        index=["intercept", *columns])


# ---------------------------------------------------------------- reliability
def join_intervals(m, drop_odd=True):
    """Consecutive 5-min intervals joined two by two; an odd last one is left out if `drop_odd`.

    A kept odd interval has half the duration; the scale of a vector does not matter below."""
    v = np.asarray(m, float)
    k = len(v) // 2
    out = [v[2 * i] + v[2 * i + 1] for i in range(k)]
    if len(v) % 2 and not drop_odd:
        out.append(v[-1])
    return np.array(out).reshape(-1, v.shape[1])


def reliability(v, rng, n_products=2500, percentile=97.5):
    """Percentage of interval pairs whose normalized scalar product is not below the 97.5th percentile
    of products after permuting the channels, (a) pooled over the pairs, (b) for each pair.

    Pairs with an interval without HFOs are undefined and left out, as in getTestReTest.m. The code
    permutes both vectors; permuting one gives the same distribution. 5000 permutations make 2500
    products per pair."""
    n = np.linalg.norm(v, axis=1)
    pairs = [(i, j) for i, j in itertools.combinations(range(len(v)), 2) if n[i] > 0 and n[j] > 0]
    if not pairs:
        return np.nan, np.nan, 0
    actual, rand = [], []
    for i, j in pairs:
        x, y = v[i] / n[i], v[j] / n[j]
        actual.append(x @ y)
        rand.append(rng.permuted(np.tile(y, (n_products, 1)), axis=1) @ x)
    actual, rand = np.array(actual), np.array(rand)
    tol = 1e-12                                # equal products are not "below"
    pooled = np.percentile(rand, percentile, method="hazen")
    each = np.percentile(rand, percentile, axis=1, method="hazen")
    return 100 * float((actual >= pooled - tol).mean()), 100 * float((actual >= each - tol).mean()), len(pairs)


def reliability_table(accepted, runs_of, montage, minutes, seed, drop_odd=True):
    """Reliability per patient for 5-min or 10-min intervals under both poolings."""
    rng = np.random.default_rng(seed)
    rows = {}
    for s, runs in runs_of.items():
        v = rate_matrix(accepted, s, runs, montage).to_numpy(float)
        if minutes == 10:
            v = join_intervals(v, drop_odd)
        rows[s] = reliability(v, rng)
    return pd.DataFrame(rows, index=["pooled", "each", "pairs"]).T


def tail_exact(x, y):
    """P(product > actual) over all orders of the channels, for two vectors of counts. No random draws.

    Goes through the channels with events in the sparser vector, keeping the probability of each state (counts
    of the other vector not yet used, sum so far)."""
    x, y = np.asarray(x).astype(int), np.asarray(y).astype(int)
    if (x > 0).sum() > (y > 0).sum():
        x, y = y, x
    actual, left = int(x @ y), len(y)
    values, counts = np.unique(y[y > 0], return_counts=True)
    states, above = {(tuple(counts.tolist()), 0): 1.0}, 0.0
    for xi in sorted(x[x > 0].tolist(), reverse=True):
        new = {}
        for (c, total), p in states.items():
            zeros = left - sum(c)
            if zeros:
                new[c, total] = new.get((c, total), 0) + p * zeros / left
            for k, v in enumerate(values.tolist()):
                if c[k]:
                    t, q = total + xi * v, p * c[k] / left
                    if t > actual:
                        above += q
                    else:
                        key = (c[:k] + (c[k] - 1,) + c[k + 1:], t)
                        new[key] = new.get(key, 0) + q
        states, left = new, left - 1
    return above


def settled_reliability(v, seed, n=50000, window=0.0025):
    """Reliability in the limit of many permutations, and the pairs that were close to the limit.

    A pair passes for itself when no more than 2.5% of the random products are above its own. The share is
    estimated from n products; where it is within `window` of 2.5% (3.6 standard errors) it is computed exactly.
    With one pair the pooled percentile is that of the pair; with more it is taken over the n products of each."""
    rng, close, passed, actual, rand = np.random.default_rng(seed), [], [], [], []
    norm = np.linalg.norm(v, axis=1)
    for i, j in itertools.combinations(range(len(v)), 2):
        if norm[i] == 0 or norm[j] == 0:
            continue
        r, a = rng.permuted(np.tile(v[j], (n, 1)), axis=1) @ v[i], v[i] @ v[j]
        above = float((r > a + 1e-9).mean())
        if abs(above - 0.025) < window:
            above = tail_exact(v[i], v[j])
            close.append((i + 1, j + 1, above))
        passed.append(above <= 0.025)
        actual.append(a / norm[i] / norm[j])
        rand.append((r / norm[i] / norm[j]).astype(np.float32))
    if not passed:
        return np.nan, np.nan, 0, close
    each = 100 * float(np.mean(passed))
    if len(passed) == 1:
        return each, each, 1, close
    limit = np.percentile(np.concatenate(rand), 97.5, method="hazen")
    return 100 * float((np.array(actual) >= limit - 1e-6).mean()), each, len(passed), close


def _settled(job):
    return settled_reliability(*job)


def settled_table(vectors, seed, workers=4):
    """settled_reliability for a dict of patients' vectors, each with the seed given."""
    with cf.ProcessPoolExecutor(workers) as ex:
        res = dict(zip(vectors, ex.map(_settled, [(v, seed) for v in vectors.values()])))
    return pd.DataFrame({s: r[:3] for s, r in res.items()}, index=["pooled", "each", "pairs"]).T, {s: r[3] for s, r in res.items()}


def _repeat(job):
    return reliability_table(*job)


def repeat_table(accepted, runs_of, montage, minutes, seeds, workers=4):
    """reliability_table under many seeds."""
    with cf.ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_repeat, [(accepted, runs_of, montage, minutes, k) for k in seeds]))
