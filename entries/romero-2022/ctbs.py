"""Loading and measures for Romero, Merken, Janssen & Davare (2022), eLife, on Dryad doi:10.5061/dryad.ns1rn8pvr.

The version read is 203399, the only one Dryad's public API lists as published. Dryad downloads need a token,
so the workflow stages the files before a run and they are read in place (docs/archives/dryad.md).
`check_files` compares what was staged with Dryad's public list, name by name and by SHA-256.

Where each parameter comes from:
- Which file is pre-cTBS, post-cTBS, or used for which figure: the deposit's README.md, parsed at run time.
- Alignment (PULSE_MS): the MATLAB lines in README.md, "It can be used to realign the spikes on the sTMS
  artifact: if condition == 1 ... evt = light(1) + stimOffset + 12". This is the only code deposited. The Methods
  (Data analysis, paragraph 1) align stimulation trials on the pulse and no-stimulation trials "on the same time
  bin", so the same shift is given to both trial types. It is adopted as an assumption: the gap that the removed
  artifact leaves in the spikes is around light onset, not 12 ms after it. Alignment on light onset, where the
  Methods put the pulse, and on the start of that gap (ONSET_MS) are run as the other readings.
- Baseline: 800 ms before the pulse (Methods, Data analysis, paragraph 1).
- Response window: the first 40 ms (Methods, Data analysis, paragraph 3; Results, Effect of cTBS on individual
  neurons, paragraph 3), and 12 to 40 ms from time zero as the claims file's reading O5b.
- Time zero: the first trial after cTBS. The files hold no cTBS time. Methods, Stimulation protocol: "Phase three
  started immediately after cTBS". A time zero at the end of the pre-cTBS file is a variant.
- Epochs: 10 min intervals from time zero (Figure 5 legend). The pre-cTBS epoch is the whole pre-cTBS file.
  Where the paper's epochs start is not said; other ways of cutting them (CUTS) are run as variants.
- Trials: completed trials (Answer = 1, "1 when the animal performs a correct trial", README.md) with a light
  onset.
  `all_trials` keeps every trial with a light onset, as a variant.
- Rank sum test: normal approximation with tie and continuity corrections, as MATLAB's ranksum gives a z value
  (Methods: analyses were in MATLAB; the paper prints z).
"""
import datetime as dt
import hashlib
import io
import re
from pathlib import Path

import numpy as np
import requests
from scipy import io as sio
from scipy.stats import norm, rankdata, wilcoxon

DRYAD_ID, DRYAD_VERSION = "ns1rn8pvr", "203399"
STAGED = Path("/tmp")
DIR = STAGED / "dryad" / DRYAD_ID / DRYAD_VERSION
PULSE_MS = 12
ONSET_MS = -4          # where spikes stop in stimulation trials, read from the spikes in the notebook's data check
STIM_CODE = 2          # Condition of trials whose stimulator type is 'lighton'; see the notebook's data check
EPOCHS = range(1, 7)

# name -> (shift of time zero from light onset, window start, window end, subtract the baseline)
READINGS = {f"{where}, {a}-40, {'net' if net else 'raw'}": (shift, a, 40, net)
            for where, shift in (("pulse", PULSE_MS), ("light", 0), ("onset", ONSET_MS))
            for a in (0, 12) for net in (True, False)}
MAIN = "pulse, 0-40, net"         # adopted
# How the hour after cTBS is cut into epochs; see `Neuron.cut`
CUTS = ("clock", "clock per file", "120 trials", "120 trials per file", "20 stimulation trials", "20 stimulation trials per file")


# ------------------------------------------------------------------ files

def dryad_list():
    """Dryad's public file list: name -> (size, SHA-256)."""
    out, url = {}, f"https://datadryad.org/api/v2/versions/{DRYAD_VERSION}/files?per_page=100"
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        j = r.json()
        out |= {f["path"]: (f["size"], f["digest"]) for f in j["_embedded"]["stash:files"]}
        nxt = j["_links"].get("next")
        url = "https://datadryad.org" + nxt["href"] if nxt else None
    return out


def check_files(listed):
    """(staged and matching: name -> SHA-256, staged but different, listed but not staged)."""
    good, bad = {}, []
    for p in sorted(DIR.iterdir()):
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        if p.name in listed and listed[p.name][1] == digest:
            good[p.name] = digest
        else:
            bad.append(p.name)
    return good, bad, sorted(set(listed) - set(good))


def readme_lists():
    """The README's file lists: (figure group, 'pre' | 'post' | 'visual') -> names without .mat, as listed."""
    out, group, part = {}, None, None
    for line in (DIR / "README.md").read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if m := re.match(r"Figures? (\d)", line):
            group = {"2": "examples", "4": "population", "7": "task", "8": "ninety"}[m[1]]
            part = "visual" if group == "task" else part
        elif re.match(r"Pre-cTBS", line):
            part = "pre"
        elif re.match(r"Post-cTBS", line):
            part = "post"
        elif m := re.match(r"(?:Abu|Yetti)Stim_70C_\S+", line):
            out.setdefault((group, part), []).append(m[0])
    return out


def monkey(name):
    return {"Abu": "A", "Yetti": "Y"}[name.split("Stim")[0]]


def named_time(name):
    """The recording's start in its file name: DD_MM_YY_HHhMM."""
    d, m, y, h, mi = map(int, re.search(r"(\d\d)_(\d\d)_(\d\d)_(\d\d)h(\d\d)", name).groups())
    return dt.datetime(2000 + y, m, d, h, mi)


def load(name):
    """One file as a dict of per-trial arrays; spike times stay in ms on the file's own clock."""
    d = sio.loadmat(io.BytesIO((DIR / f"{name}.mat").read_bytes()), squeeze_me=True, struct_as_record=False)["d"]
    first = lambda x: float(np.atleast_1d(x)[0]) if np.size(x) else np.nan
    T = np.atleast_1d(d.trial)
    a = [t.dsp_data for t in T]
    s = [t.stimul_data.stimulator for t in T]
    return dict(
        name=name,
        condition=np.array([int(x.Condition) for x in a]),
        kind=np.array([str(x.type) for x in s]),
        offset=np.array([first(x.offset) for x in s]),
        start=np.array([first(x.Start) for x in a]), stop=np.array([first(x.Stop) for x in a]),
        answer=np.array([first(x.Answer) for x in a]),
        led=np.array([first(x.Led) for x in a]),
        light=np.array([first(x.Light) for x in a]),
        photo=np.array([first(x.PhotoEvents) for x in a]),
        spikes=[np.atleast_1d(x.SpikeEvents).astype(float) for x in a],
        fields=list(a[0]._fieldnames), stim_fields=list(T[0].stimul_data._fieldnames))


# ---------------------------------------------------------------- neurons

def group_neurons(pre, post):
    """pre name -> its post-cTBS names: those of the same monkey and day after it and up to the next pre."""
    out = {}
    for p in sorted(set(pre), key=lambda n: (monkey(n), named_time(n))):
        same = [q for q in pre if monkey(q) == monkey(p) and named_time(q).date() == named_time(p).date()]
        later = [named_time(q) for q in same if named_time(q) > named_time(p)]
        end = min(later) if later else dt.datetime.max
        # A file listed both as post-cTBS and as the next pre-cTBS file (10_04_18_17h18) belongs to both.
        out[p] = sorted({q for q in post if monkey(q) == monkey(p) and named_time(q).date() == named_time(p).date()
                         and named_time(p) < named_time(q) <= end}, key=named_time)
    return out


class Neuron:
    """Completed trials of one pre-cTBS file and its post-cTBS files, spikes in ms from light onset."""

    def __init__(self, pre, posts, files, zero="first post trial", cut="clock", all_trials=False):
        self.name, self.posts, self.monkey = pre, posts, monkey(pre)
        A, B = files[pre], [files[p] for p in posts]
        self.pre_minutes = (A["stop"][-1] - A["start"][0]) / 6e4
        t, stim, spikes, dur = [np.full(len(A["start"]), np.nan)], [A["condition"] == STIM_CODE], list(A["spikes"]), []
        light, ok = [A["light"]], [(all_trials | (A["answer"] == 1)) & np.isfinite(A["light"])]
        stop, start = [A["stop"]], [A["start"]]
        # Minutes since the first post trial. The clock runs on from file to file; where it restarts, the times
        # in the file names place the file (they agree with the clock to within about 4 min elsewhere).
        self.restarts, ref = [], None
        for f in B:
            m = f["start"] / 6e4
            if ref is None:
                shift = -m[0]
            elif m[0] < ref[0]:
                self.restarts.append(f["name"])
                shift = (named_time(f["name"]) - named_time(B[0]["name"])).total_seconds() / 60 - m[0]
            t.append(m + shift)
            ref = m[0], shift
            stim.append(f["condition"] == STIM_CODE)
            spikes += f["spikes"]
            light.append(f["light"])
            ok.append((all_trials | (f["answer"] == 1)) & np.isfinite(f["light"]))
            stop.append(f["stop"])
            start.append(f["start"])
        self.gap = np.nan
        if B:
            self.gap = (B[0]["start"][0] - A["stop"][-1]) / 6e4
            if self.gap < 0:
                self.gap = (named_time(B[0]["name"]) - named_time(pre)).total_seconds() / 60 - self.pre_minutes
        light, ok = np.concatenate(light), np.concatenate(ok)
        self.t = np.concatenate(t)[ok]
        if zero == "end of pre":
            self.t = self.t + self.gap
        self.stim = np.concatenate(stim)[ok]
        self.end = (np.concatenate(stop) - light)[ok]
        self.begin = (np.concatenate(start) - light)[ok]
        keep = np.flatnonzero(ok)
        self.n_dropped = int((~ok).sum())
        n = np.array([len(spikes[i]) for i in keep])
        self.trial = np.repeat(np.arange(len(keep)), n)
        self.spk = np.concatenate([spikes[i] - light[i] for i in keep])
        self.n = len(keep)
        self.file = np.repeat(np.arange(len(B) + 1), [len(x) for x in start])[ok]
        self.cut(cut)

    def cut(self, how="clock"):
        """Number each trial's epoch: 0 before cTBS, k for the kth 10 min after it.

        "clock" counts 10 min intervals from time zero and is adopted. The others are readings of where the paper's
        epochs start, which it does not say. "120 trials" and "20 stimulation trials" count blocks of the size a
        10 min interval holds. "per file" starts the count again at each post-cTBS file, at the epoch nearest the
        file's start; trials left at the end of the file before stay in its last epoch."""
        self.epoch = np.zeros(self.n, int)
        post = self.file > 0
        begins = {k: 1 + int(round(self.t[self.file == k][0] / 10)) for k in np.unique(self.file[post])}
        parts = [(post, 1, None)] if "per file" not in how else [
            (self.file == k, begins[k], min([v for j, v in begins.items() if j > k], default=None)) for k in begins]
        for w, first, following in parts:
            if not w.any():
                continue
            if how.startswith("clock"):
                n = (self.t[w] - (self.t[w][0] if "per file" in how else 0)) // 10
            elif how.startswith("120"):
                n = np.arange(w.sum()) // 120
            else:
                n = np.maximum(np.cumsum(self.stim[w]) - 1, 0) // 20
            e = first + n.astype(int)
            self.epoch[w] = e if following is None else np.minimum(e, max(first, following - 1))

    def rate(self, a, b):
        """Spikes/s per trial between a and b ms from light onset."""
        w = (self.spk >= a) & (self.spk < b)
        return np.bincount(self.trial[w], minlength=self.n) * 1000 / (b - a)

    def where(self, epoch, stim=True):
        """Trials of an epoch (0 = pre-cTBS, k = the kth 10 min after cTBS); stim None for both types."""
        e = self.epoch == epoch
        return e if stim is None else e & (self.stim == stim)

    def baseline(self, reading=MAIN):
        s = READINGS[reading][0]
        return self.rate(s - 800, s)

    def response(self, reading=MAIN):
        s, a, b, net = READINGS[reading]
        return self.rate(s + a, s + b) - (self.baseline(reading) if net else 0)


# ------------------------------------------------------------------ tests

def ranksum(x, y):
    """Two-sided rank sum test of x against y: (z, p). z > 0 when x is larger. nan with fewer than 2 values."""
    n, m = len(x), len(y)
    if min(n, m) < 2:
        return np.nan, np.nan
    v = np.concatenate([x, y])
    N = n + m
    ties = np.unique(v, return_counts=True)[1].astype(float)
    var = n * m / 12 * (N + 1 - (ties**3 - ties).sum() / (N * (N - 1)))
    if var <= 0:
        return 0.0, 1.0
    d = rankdata(v)[:n].sum() - n * (N + 1) / 2
    z = (d - 0.5 * np.sign(d)) / np.sqrt(var)
    return float(z), float(2 * norm.sf(abs(z)))


def signedrank(x, y):
    """p of the two-sided signed rank test of paired x and y."""
    d = np.asarray(x) - np.asarray(y)
    return float(wilcoxon(d).pvalue) if (d != 0).sum() > 5 else np.nan


def per_neuron(neurons, measure, stim=True):
    """Pre-against-post test in each neuron and epoch: z (positive = higher after cTBS), p and the means.
    measure(neuron) gives one value per trial."""
    z, p, mean = (np.full((len(neurons), k), np.nan) for k in (7, 7, 7))
    for i, n in enumerate(neurons):
        v = measure(n)
        pre = v[n.where(0, stim)]
        mean[i, 0] = pre.mean()
        for e in EPOCHS:
            post = v[n.where(e, stim)]
            if len(post) >= 2:
                z[i, e], p[i, e] = ranksum(post, pre)
                mean[i, e] = post.mean()
    return z, p, mean


def reduction(mean, e):
    """Percent reduction from pre in epoch e over neurons with both: (ratio of averages, mean of percents)."""
    k = np.isfinite(mean[:, e])
    a, b = mean[k, 0], mean[k, e]
    with np.errstate(divide="ignore", invalid="ignore"):
        each = 100 * (1 - b / a)
    return 100 * (1 - b.mean() / a.mean()), float(np.mean(each[np.isfinite(each)]))


def low_frequency_power(neuron, where, a=-800, b=800, relative=False):
    """Mean power below 5 Hz of 1 ms spike trains, each trial's mean removed, averaged over trials. An assumption:
    the paper does not describe its estimator."""
    idx = np.flatnonzero(where)
    pos = np.full(neuron.n, -1)
    pos[idx] = np.arange(len(idx))
    X = np.zeros((len(idx), b - a))
    k = (neuron.spk >= a) & (neuron.spk < b) & (pos[neuron.trial] >= 0)
    np.add.at(X, (pos[neuron.trial[k]], np.floor(neuron.spk[k] - a).astype(int)), 1)
    P = (np.abs(np.fft.rfft(X - X.mean(1, keepdims=True), axis=1))**2 / (b - a) * 1000).mean(0)
    f = np.fft.rfftfreq(b - a, 0.001)
    low = P[(f > 0) & (f < 5)].mean()
    return low / P[f > 0].mean() if relative else low
