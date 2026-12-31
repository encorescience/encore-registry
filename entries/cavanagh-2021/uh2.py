"""Loading and measures for OpenNeuro ds003638 (Cavanagh et al. 2021), humans and mice.

Everything is read into memory from the pinned snapshot 1.0.0; nothing is written to disk.

Where the parameters come from. "Code" is the authors' Matlab code deposited in the dataset's own
`code/` folder (the paper: "All data and Matlab codes are available on Openneuro.org"). The claims
file names it as the source that may settle the details it calls open (E1 to E6).

- Wavelets: Methods, "Human and mouse EEG processing" (50 log-spaced frequencies from 1 to 50 Hz,
  width 3/(2 pi f) to 10/(2 pi f)). The exact grid, logspace(.01, 1.7, 50), and the logarithmic growth
  of the width (E5) are the code's (Step2_Process_UH2.m, UH2_PST_LEC1234.m and the others).
- tf-ROIs: Table 3 and Table S2 for the times and bands. The grid rows (E4) are the code's
  (for example frex1=18, frex2=27 for 4 to 8 Hz), which are the frequencies nearest the band edges.
- Artifact handling (E1): APPLE_UH2.m, see `clean_epochs`. Which ICA components the authors removed is
  not deposited, so the rule for them is an assumption (`blinks`).
- Baselines (E2, E3), PLT trials and the epoch rejection of the second mouse cohort: the code's, quoted
  with their line numbers by `CODE_LINES`, which the notebook prints from the deposited files.
Random numbers are drawn only for the starts of `other_solutions`, from seeds the notebook gives.
"""
import io
import json
import os
import re
import time
import urllib.request
import warnings

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")          # one thread each: the subjects run in parallel

import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import fft as sfft
from scipy import stats
from scipy.special import ndtri

DATASET, TAG = "ds003638", "1.0.0"
TASK = "5CCPTPSTPRBP"
_files = None


# ---------------------------------------------------------------- reading the snapshot
def _open(req, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def files():
    """{path: {size, id, urls}} of the pinned snapshot, from OpenNeuro's GraphQL API."""
    global _files
    if _files is None:
        q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }' % (DATASET, TAG)
        req = urllib.request.Request("https://openneuro.org/crn/graphql", data=json.dumps({"query": q}).encode(),
                                     headers={"Content-Type": "application/json"})
        out = json.loads(_open(req))["data"]["snapshot"]["files"]
        _files = {f["filename"]: f for f in out}
    return _files


def fetch(path, start=None, stop=None):
    """Bytes of one file (or of the range start:stop) at its snapshot-pinned URL."""
    h = {} if start is None else {"Range": "bytes=%d-%d" % (start, stop - 1)}
    return _open(urllib.request.Request(files()[path]["urls"][0], headers=h))


def tsv(path):
    return pd.read_csv(io.BytesIO(fetch(path)), sep="\t")


def excel(path, sheet):
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return pd.read_excel(io.BytesIO(fetch(path)), sheet_name=sheet)


# ---------------------------------------------------------------- the deposited code's own words
# (what it settles, file in code/, line numbers): printed by the notebook from the snapshot's files
CODE_LINES = [
    ("Human artifact handling (E1): channels flagged by pop_rejchan or FASTER are interpolated, epochs flagged by FASTER are rejected", "APPLE_UH2.m", [62, 68, 71, 73, 78, 100, 101, 108, 109]),
    ("Human blinks: the components APPLE_UH2.m proposes, by the vertical EOG and by a frontopolar template", "APPLE_UH2.m", [128, 142, 145, 146, 162, 167, 170, 171]),
    ("Human blinks: the components removed are read from ICAs.xlsx and ICAs_PRBP.xlsx, which are not deposited", "Step2_Process_UH2.m", [10, 20, 23, 39]),
    ("", "Step2_Process_UH2_PRBP.m", [10, 20, 23, 32]),
    ("Human PRBT: first and last 50 epochs, baseline over all epochs", "Step2_Process_UH2_PRBP.m", [40, 41, 79, 80, 87, 91]),
    ("Human baseline window (E2): the epoch is moved to the feedback or the response before the baseline is cut", "Step2_Process_UH2.m", [154, 155, 204, 206, 217, 219]),
    ("Human baseline average (E3): all trials of the task, whatever the condition or the outcome", "Step2_Process_UH2.m", [233, 234, 241, 247]),
    ("Human PLT trials: used only when at least two events follow the stimulus inside the epoch of -2 to 5 s", "Step1_Import_UH2.m", [49]),
    ("", "Step2_Process_UH2.m", [92, 97, 100, 128]),
    ("Human PLT: the 50/50 block is taken out of the conditions (column 8) and stays in the baseline (column 2 is 31)", "Do_PLT_BEH.m", [68, 70]),
    ("Human PLT: minimum number of epochs and sample", "Step3_Aggregate_UH2_PST.m", [85, 87, 93]),
    ("Human band rows (E4): reward delta, punishment theta, 5C-CPT theta, PRBT alpha", "Step3_Aggregate_UH2_PST.m", [122, 136]),
    ("", "Step3_Aggregate_UH2_5CCPT.m", [126]),
    ("", "Step3_Aggregate_UH2_PRBP.m", [120, 121]),
    ("Mouse band rows (E4): reward delta, punishment theta, 5C-CPT theta, PRBT alpha", "Mouse/UH2_PST_LEC1234.m", [380, 414]),
    ("", "Mouse/UH2_5CCPT_LEC1234.m", [348]),
    ("", "Mouse/UH2_PRBP_LEC1234.m", [373, 374]),
    ("Wavelets (E5)", "Step2_Process_UH2.m", [166, 167]),
    ("", "Step2_Process_UH2_PRBP.m", [48, 49]),
    ("Human d prime and bias: rates of 1 and 0 replaced by .99 and .01, bias c", "Step3b_UH2_5CCPT_BEH.m", [52, 53, 54, 55]),
    ("Mouse PLT baseline (E2, E3): before the feedback, each condition's own trials", "Mouse/UH2_PST_LEC1234.m", [240, 242]),
    ("Mouse 5C-CPT baseline (E3): that of the first condition, hits in hard, for all four", "Mouse/UH2_5CCPT_LEC1234.m", [111, 167, 169, 172]),
    ("Mouse 5C-CPT, 30 epochs: the step blanks one frequency row (fi), not the mouse", "Mouse/UH2_5CCPT_LEC1234.m", [197, 202, 205]),
    ("Second mouse cohort: epochs with a value beyond 1 are dropped; accuracy without the unrewarded choices", "Mouse/UH3_PST_C2.m", [45, 46, 111, 112, 113, 182]),
    ("Mouse breakpoint: number of stimuli matched to row 2 of Ratios, the cumulative touches", "Mouse/UH2_PRBP_LEC1234.m", [254, 255]),
]


def code_lines():
    """Print the lines of CODE_LINES from the files of the snapshot."""
    for what, f, n in CODE_LINES:
        t = fetch("code/" + f).decode("latin1").splitlines()
        if what:
            print("\n" + what)
        for i in n:
            print("   %s:%d  %s" % (f.split("/")[-1], i, " ".join(t[i - 1].split())))


# ---------------------------------------------------------------- statistics
def _contrast(d, sex, typ=3):
    """F test that the mean of a per-subject contrast d is 0, in a model with sex as a factor."""
    m, f = d[sex == "M"], d[sex == "F"]
    n1, n2 = len(m), len(f)
    dfe = n1 + n2 - 2
    sse = ((m - m.mean()) ** 2).sum() + ((f - f.mean()) ** 2).sum()
    if typ == 3:      # unweighted mean of the two sexes
        est, v = (m.mean() + f.mean()) / 2, (1 / n1 + 1 / n2) / 4
    else:             # type II: mean over subjects
        est, v = d.mean(), 1 / (n1 + n2)
    F = est ** 2 / v / (sse / dfe)
    return F, stats.f.sf(F, 1, dfe), dfe, F / (F + dfe)


def _between(d, sex):
    m, f = d[sex == "M"], d[sex == "F"]
    dfe = len(d) - 2
    t = stats.ttest_ind(m, f).statistic
    return t ** 2, stats.f.sf(t ** 2, 1, dfe), dfe, t ** 2 / (t ** 2 + dfe)


def anova(Y, sex, typ=3, names=("A", "B")):
    """Mixed ANOVA with sex between subjects and one (n x 2) or two (n x 2 x 2) two-level factors
    within. With two-level factors every within effect is a one-degree-of-freedom contrast per
    subject, so the F tests are exact and need no sphericity. Subjects with a missing cell are dropped.
    typ 3 or 2 gives the sums of squares (E6)."""
    Y, sex = np.asarray(Y, float), np.asarray(sex)
    ok = np.isfinite(Y.reshape(len(Y), -1)).all(1)
    Y, sex = Y[ok], sex[ok]
    rows = {}
    if Y.ndim == 2:
        d = {names[0]: Y[:, 1] - Y[:, 0]}
    else:
        d = {names[0]: (Y[:, 1] - Y[:, 0]).mean(1), names[1]: (Y[:, :, 1] - Y[:, :, 0]).mean(1),
             names[0] + " x " + names[1]: (Y[:, 1, 1] - Y[:, 1, 0]) - (Y[:, 0, 1] - Y[:, 0, 0])}
    for k, v in d.items():
        rows[k] = _contrast(v, sex, typ)
    rows["sex"] = _between(Y.reshape(len(Y), -1).mean(1), sex)
    for k, v in d.items():
        rows[k + " x sex"] = _between(v, sex)
    out = pd.DataFrame(rows, index=["F", "p", "df", "pes"]).T
    out["df"] = out["df"].astype(int)
    out.attrs.update(n=len(Y), M=int((sex == "M").sum()), F=int((sex == "F").sum()))
    return out


def paired(a, b):
    """Two-tailed paired t test of a > b, with d as the paper's code computes it (mean difference over
    the SD of all values pooled) and the 95% CI of the mean difference."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = np.isfinite(a) & np.isfinite(b)
    a, b = a[ok], b[ok]
    r = stats.ttest_rel(a, b)
    ci = r.confidence_interval()
    return dict(n=int(ok.sum()), diff=(a - b).mean(), t=r.statistic, p=r.pvalue,
                d=(a - b).mean() / np.std(np.r_[a, b], ddof=1), lo=ci.low, hi=ci.high)


def zrates(hit, nhit, fa, nfa, how):
    """z(hit rate) and z(false alarm rate). how: 'loglinear' (0.5 added to counts, 1 to trial numbers),
    'edge' (0 and 1 replaced by 1/(2N) and 1 - 1/(2N)), 'code' (hit rate 1 set to .99, false alarm
    rate 0 set to .01, as Step3b_UH2_5CCPT_BEH.m does)."""
    hit, nhit, fa, nfa = (np.asarray(x, float) for x in (hit, nhit, fa, nfa))
    if how == "loglinear":
        h, f = (hit + .5) / (nhit + 1), (fa + .5) / (nfa + 1)
    elif how == "edge":
        h = np.clip(hit / nhit, 1 / (2 * nhit), 1 - 1 / (2 * nhit))
        f = np.clip(fa / nfa, 1 / (2 * nfa), 1 - 1 / (2 * nfa))
    else:
        h, f = hit / nhit, fa / nfa
        h, f = np.where(h == 1, .99, h), np.where(f == 0, .01, f)
    return ndtri(h), ndtri(f)


# ---------------------------------------------------------------- wavelet power
FREX = np.logspace(.01, 1.7, 50)
# rows of FREX for each band: 'code' = the rows the deposited code uses (nearest the edges, E4 b),
# 'inside' = the grid frequencies inside the band of Table 3 or S2 (E4 a)
BANDS = {"alpha": (8, 12, 27, 32), "delta": (1.3, 2, 4, 9), "theta": (4, 8, 18, 27), "ptheta": (4, 6.5, 18, 24),
         "mdelta": (1, 1.4, 1, 4), "mptheta": (4.5, 7.5, 20, 26)}


def rows(band, how="code"):
    lo, hi, a, b = BANDS[band]
    return np.arange(a - 1, b) if how == "code" else np.where((FREX >= lo) & (FREX <= hi))[0]


def allrows(band):
    return np.union1d(rows(band), rows(band, "inside"))


def power(X, srate, fidx, width="log"):
    """Single-trial wavelet power of X (time x trials) at rows fidx of FREX; (freq, time, trial).
    As the code does, the epochs are joined end to end, convolved by FFT and cut again."""
    cyc = np.logspace(np.log10(3), 1, 50) if width == "log" else np.linspace(3, 10, 50)
    s = cyc / (2 * np.pi * FREX)
    t = np.arange(-2 * srate, 2 * srate + 1) / srate
    nt, ntr = X.shape
    x = X.T.ravel()
    n = sfft.next_fast_len(len(x) + len(t) - 1)
    fx = sfft.fft(x, n)
    h = (len(t) - 1) // 2
    out = np.empty((len(fidx), nt, ntr), np.float32)
    for i, k in enumerate(fidx):
        w = np.exp(2j * np.pi * FREX[k] * t) * np.exp(-t ** 2 / (2 * s[k] ** 2))
        c = sfft.ifft(sfft.fft(w, n) * fx)[h:h + len(x)]
        out[i] = (np.abs(c) ** 2).reshape(ntr, nt).T
    return out


def db(P, base):
    """Mean over time and frequency of 10 log10(trial-averaged power / baseline). P is freq x time."""
    return float((10 * np.log10(P / np.asarray(base)[:, None])).mean())


# ---------------------------------------------------------------- mice
# Folder, position of the mouse id in the file name, and sex, as in the deposited code (the sexes are
# given only in the code's comments).
COHORTS = [("LEC", 3, "M"), ("LEC2", 4, "F"), ("LEC3", 4, "M"), ("LEC4", 5, "F")]
MDIR = {"PRBP": ["PRBP"] * 4, "PSD": ["PSD/3Pair", "PSD/3Pair", "PSD/3 Pair", "PSD"],
        "5CCPT": ["5CCPT/1.5,3s Rand Stim Pres", "5CCPT/2,4s Rand Stim Pres", "5CCPT/1.5s-3s Rand", "5CCPT/1.5s-3s Rand"]}


def mouse_files(task):
    """(path, mouse, sex) of the files the deposited code reads for a task (no subfolders), in its order."""
    out = []
    for (c, lead, sex), d in zip(COHORTS, MDIR[task]):
        pre = "code/Mouse/%s/%s/" % (c, d)
        for f in sorted(files()):
            if f.startswith(pre) and f.endswith(".mat") and "/" not in f[len(pre):]:
                i = f[len(pre):][lead:lead + 3]
                out.append((f, c + "_" + i, sex))
    for (a, x, s) in out:
        assert re.fullmatch(r"\d\.\d", x[-3:]), a
    return out


def mouse_c2_files():
    out = []
    for f in sorted(files()):
        m = re.match(r"code/Mouse/C2/(Males|Females)/PLT/(EWDF?2_\d\.\d)_.*\.mat$", f)
        if m:
            out.append((f, m.group(2), m.group(1)[0]))
    return out


def raw(path):
    """The cell array of a mouse file as {event name: {channel or row name: array}}."""
    m = sio.loadmat(io.BytesIO(fetch(path)))
    R = m["Raw"] if "Raw" in m and m["Raw"].size else m["Out"]
    s = lambda c: str(np.squeeze(c)).strip() if c.dtype.kind in "US" else ""
    names = [s(R[i, 0]) for i in range(R.shape[0])]
    out = []
    for j in range(1, R.shape[1]):
        out.append((s(R[0, j]), {names[i]: R[i, j] for i in range(1, R.shape[0])}))
    return out


def _event(name):
    """Event names of the 5C-CPT files with the response window (1.5 and 3 s, or 2 and 4 s) as hard or easy."""
    return re.sub(r" (3|4)s$", " easy", re.sub(r" (1\.5|2)s$", " hard", name))


def load_mice(task, listing=None, dedupe=True):
    """{mouse: dict(sex, files, has, ev={event name: dict(FP01, FP08, rt, ts, file)})}, the sessions of a
    mouse joined in file order (Methods: 'individual sessions were concatenated'). Events are matched by
    name: some 5C-CPT files lack two of the twelve. dedupe removes repeats of an epoch, found by identical
    traces (constant, railed ones apart): copies under one event are kept once, and an epoch filed under
    several events that exclude each other is dropped, since its event is not known.
    d['repeats'] = {file: (copies removed, epochs under several events removed)}."""
    from concurrent.futures import ThreadPoolExecutor
    lst = mouse_files(task) if listing is None else listing
    with ThreadPoolExecutor(8) as ex:
        raws = list(ex.map(raw, [f for f, _, _ in lst]))
    mice = {}
    for (f, m, sex), R in zip(lst, raws):
        d = mice.setdefault(m, dict(sex=sex, files=[], ev={}, repeats={}, has=[]))
        d["files"].append(f)
        d["has"].append({_event(n) for n, _ in R})
        for name, r in R:
            e = d["ev"].setdefault(_event(name), dict(FP01=[], FP08=[], rt=[], ts=[], file=[], key=[]))
            x = {c: r[c].astype(np.float64) for c in ("FP01", "FP08")}
            n = max(v.shape[1] if v.size else 0 for v in x.values())
            for c, v in x.items():
                e[c].append(v if v.size else np.empty((len(v), n))[:0])
            for c, v in (("rt", "Reaction Time"), ("ts", "Timestamps")):
                v = np.ravel(r[v]).astype(float)
                e[c].append(v if len(v) == n else np.full(n, np.nan))
            e["file"] += [f] * n
            for i in range(n):
                t = [v[:, i] for v in x.values() if v.size]
                e["key"].append(b"".join(v.tobytes() for v in t) if max(np.ptp(v) for v in t) > 0 else None)
    for d in mice.values():
        where = {}
        for name, e in d["ev"].items():
            for c in ("FP01", "FP08"):
                v = [q for q in e[c] if q.size]
                e[c] = np.concatenate(v, 1) if v else np.empty((3001, 0))
            e["rt"], e["ts"], e["file"] = np.concatenate(e["rt"]), np.concatenate(e["ts"]), np.array(e["file"])
            for k in set(e["key"]) - {None}:
                where.setdefault(k, set()).add(name)
        for name, e in d["ev"].items():
            seen, keep = set(), np.ones(len(e["key"]), bool)
            for i, k in enumerate(e.pop("key")):
                if k is not None and dedupe:
                    copy, many = k in seen, len(where[k]) > 1
                    seen.add(k)
                    if copy or many:
                        keep[i] = False
                        c = d["repeats"].setdefault(e["file"][i], [0, 0])
                        c[int(not copy)] += 1
            if not keep.all():
                for c in ("FP01", "FP08", "rt", "ts", "file"):
                    e[c] = e[c][..., keep]
    return mice


def join(d, names, ch):
    """The epochs (time x trials) of one mouse's events, end to end, each with its mean removed."""
    x = np.concatenate([d["ev"][n][ch] for n in names], 1)
    return x - x.mean(0) if x.shape[1] else x


def mouse_measure(d, conds, band, roi, pre, ch="FP01", zero=1000, before=None, reject=None, need=1, ref=None):
    """{(width, rows, e2, e3, cond): dB} of one mouse. conds = {cond: event names}, roi and pre = the tf-ROI
    and the baseline (ms about the event), zero = the sample of the event. before = {cond: names of the same
    trials locked to the stimulus} adds E2 a, a baseline -300 to -200 ms before the stimulus. e3 'own' or
    'pooled', or 'ref', the baseline of the condition named by ref for all of them. reject: drop epochs with
    a value beyond +-reject (mV). None when a condition has fewer than `need` epochs. Also returns the epoch
    counts."""
    def get(names):
        x = np.concatenate([d["ev"][n][ch] for n in names if n in d["ev"]], 1)
        if reject is not None:
            x = x[:, (np.abs(x) <= reject).all(0)]
        return x - x.mean(0) if x.shape[1] else x
    X = {c: get(v) for c, v in conds.items()}
    n = {c: x.shape[1] for c, x in X.items()}
    if min(n.values()) < need:
        return None, n
    W = lambda a, b: slice(zero + a, zero + b + 1)
    idx, out = allrows(band), {}
    for width in ("log", "lin"):
        P = {c: power(x, 1000, idx, width) for c, x in X.items()}
        B = {"b": {c: p[:, W(*pre)].mean(1) for c, p in P.items()}}
        if before:
            Y = {c: get(v) for c, v in before.items()}
            B["a"] = {c: power(y, 1000, idx, width)[:, W(-300, -200)].mean(1) for c, y in Y.items() if y.shape[1]}
        for r in ("code", "inside"):
            k = np.isin(idx, rows(band, r))
            for e2, b in B.items():
                for c, p in P.items():
                    m = p[:, W(*roi)].mean(2)[k]
                    if c in b:
                        out[width, r, e2, "own", c] = db(m, b[c].mean(1)[k])
                    if ref in b:
                        out[width, r, e2, "ref", c] = db(m, b[ref].mean(1)[k])
                    out[width, r, e2, "pooled", c] = db(m, np.concatenate(list(b.values()), 1).mean(1)[k])
    return out, n


def ratios(n=60):
    """The mouse schedule, 1,1,1,2,2,2,4,4,4,7,7,7 and so on (Methods, Mouse PRBT)."""
    r, up, boost = [], 1, 0
    while len(r) < n:
        r += [up] * 3
        boost += 1
        up += boost
    return np.array(r[:n])


# ---------------------------------------------------------------- humans: events and behaviour
GO, NOGO = (1, 2, 3, 4, 5), (6,)          # Trigger Translator.xlsx in the dataset's code folder
HIT, WRONG, FA, CR, MISS = range(11, 16), range(41, 46), range(61, 66), (30,), (80,)


def subjects():
    p = tsv("participants.tsv").rename(columns={"UH2_ID": "uid"})
    p["sub"] = p.participant_id
    return p[["sub", "uid", "sex", "age"]]


def events(sub):
    """events.tsv with `c`, the task code: the low byte of the BioSemi trigger word (Step1_Import_UH2.m)."""
    e = tsv("%s/eeg/%s_task-%s_events.tsv" % (sub, sub, TASK))
    e["value"] = pd.to_numeric(e["value"], errors="coerce")
    e = e[np.isfinite(e.value)].copy()
    e["c"] = e.value.astype(int) & 255
    return e.reset_index(drop=True)


def cpt_trials(e):
    """One row per 5C-CPT stimulus: onset (s), go, hard (a mask, code 22, follows), out (hit, wrong
    direction, fa, cr, miss), rt (s, stimulus to response), end (s, stimulus to code 30)."""
    keep = set(range(1, 7)) | {21, 22, 23, 25, 30, 80} | set(HIT) | set(WRONG) | set(FA)
    q = e[e.c.isin(keep)]
    on, c = q.onset.values, q.c.values
    st = np.r_[np.where(c <= 6)[0], len(c)]
    kinds = [("hit", HIT), ("wrong", WRONG), ("fa", FA), ("cr", CR), ("miss", MISS)]
    T = []
    for a, b in zip(st[:-1], st[1:]):
        cc, lat = c[a + 1:b], on[a + 1:b] - on[a]
        first = lambda S: next((l for x, l in zip(cc, lat) if x in S), np.nan)
        out = next((k for x in cc for k, S in kinds if x in S), "none")
        T.append(dict(onset=on[a], go=c[a] < 6, hard=22 in cc, out=out, rt=first((21, 23, 25)), end=first((30,)), mask=first((22,))))
    return pd.DataFrame(T)


def plt_trials(e):
    """One row per PLT stimulus pair (code 31): onset, fb ('R' for 32, 'P' for 39), lat (s to feedback),
    after (number of events of any kind after the stimulus and inside the code's epoch, which ends at 5 s)."""
    q = e[e.c.isin([31, 32, 39])]
    on, c = q.onset.values, q.c.values
    T = []
    for i in np.where(c == 31)[0]:
        ok = i + 1 < len(c) and c[i + 1] != 31
        T.append(dict(onset=on[i], fb={32: "R", 39: "P"}[c[i + 1]] if ok else "", lat=on[i + 1] - on[i] if ok else np.nan,
                      after=int(((e.onset > on[i]) & (e.onset < on[i] + 5)).sum())))
    return pd.DataFrame(T)


_plt = None


def plt_choices(uid):
    """The PLT behaviour of one subject from the sheets in the dataset's code folder, or None: Target
    Choice (1 target, 0 nontarget, -1 no response), Reaction Time (ms), Target Probability, Reinforcement."""
    global _plt
    if _plt is None:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            _plt = pd.read_excel(io.BytesIO(fetch("code/Copy of UH2 PLT Updated 09-11-17.xlsx")), sheet_name=None)
    up = [f for f in files() if f.startswith("code/updated subjs xls sheets/UH2_PL_U%05d_" % uid)]
    if up:
        d = pd.read_csv(io.BytesIO(fetch(up[0])))
    elif "U%05d" % uid in _plt:
        d = _plt["U%05d" % uid]
    else:
        return None
    d = d.rename(columns=lambda c: str(c).strip())
    d = d[["Trial", "Target Choice", "Reaction Time", "Target Probability", "Reinforcement"]].apply(pd.to_numeric, errors="coerce")
    d = d[d.Trial.fillna(0) != 0].reset_index(drop=True)
    d.columns = ["trial", "choice", "rt", "prob", "reinf"]
    return d


# ---------------------------------------------------------------- humans: reading and cleaning the EEG
def bdf_header(path):
    h = fetch(path, 0, 256)
    nc = int(h[252:256])
    v = fetch(path, 256, 256 * (nc + 1))
    f = lambda o, w: [v[o * nc + i * w:o * nc + (i + 1) * w].decode("latin1").strip() for i in range(nc)]
    pmin, pmax, dmin, dmax = (np.array(f(o, 8), float) for o in (104, 112, 120, 128))
    return dict(names=f(0, 16), unit=f(96, 8), n=int(h[236:244]), dur=float(h[244:252]), size=256 * (nc + 1), nc=nc,
                srate=int(f(216, 8)[0]), gain=(pmax - pmin) / (dmax - dmin))


def bdf(sub, t0, t1, threads=4):
    """(header, first second read, X (72 channels x samples, float32, microvolts), trigger byte)
    for the whole seconds covering t0 to t1, streamed in ranges."""
    from concurrent.futures import ThreadPoolExecutor
    path = "%s/eeg/%s_task-%s_eeg.bdf" % (sub, sub, TASK)
    h = bdf_header(path)
    a, b = max(0, int(t0)), min(h["n"], int(np.ceil(t1)))
    fs, nc = h["srate"], h["nc"]
    X, trig = np.empty((72, (b - a) * fs), np.float32), np.empty((b - a) * fs, np.uint8)
    rec = nc * fs * 3

    def part(r):
        n = min(40, b - r)
        d = np.frombuffer(fetch(path, h["size"] + r * rec, h["size"] + (r + n) * rec), np.uint8).reshape(n, nc, fs, 3)
        o = slice((r - a) * fs, (r - a + n) * fs)
        trig[o] = d[:, nc - 1, :, 0].ravel()
        v = np.zeros((n, 72, fs, 4), np.uint8)
        v[..., 1:] = d[:, :72]
        v = v.reshape(-1).view("<i4").reshape(n, 72, fs) >> 8
        X[:, o] = v.transpose(1, 0, 2).reshape(72, -1) * h["gain"][:72, None]

    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(part, range(a, b, 40)))
    return h, a, X, trig


def cut(X, fs, first, onsets, lo, hi):
    """Epochs (channels x time x trials) from lo to hi s about the onsets, re-referenced to channel 65
    as in Step1_Import_UH2.m, with each epoch's mean removed; ok marks the onsets inside the data."""
    s = np.round((np.asarray(onsets) - first) * fs).astype(int)
    a, n = int(round(lo * fs)), int(round((hi - lo) * fs))
    ok = (s + a >= 0) & (s + a + n <= X.shape[1])
    E = np.empty((72, n, ok.sum()), np.float32)
    for j, i in enumerate(s[ok]):
        x = X[:, i + a:i + a + n]
        E[:, :, j] = x - x.mean(1, keepdims=True)
    E -= E[64:65].copy()
    return E, ok


_loc = None


def locs():
    global _loc
    if _loc is None:
        c = sio.loadmat(io.BytesIO(fetch("code/chanlocs_BS64.mat")), squeeze_me=True)["chanlocs_BS64"]
        _loc = dict(names=[str(x["labels"]) for x in c], xyz=np.array([[float(x[k]) for k in "XYZ"] for x in c]),
                    theta=np.array([float(x["theta"]) for x in c]), radius=np.array([float(x["radius"]) for x in c]))
    return _loc


def _z(x):
    """min_z_JFC in APPLE_UH2.m: z over items, NaN to 0."""
    s = x.std(0, ddof=1)
    return np.nan_to_num((x - x.mean(0)) / np.where(s == 0, np.nan, s))


def hurst(x):
    """FASTER's hurst_exponent.m: slope of log(bin size x SD) on log(bin size), halving the series."""
    lx, ly, b = [], [], 1
    x = x.astype(np.float64)
    while len(x) > 4:
        lx.append(np.log(b))
        ly.append(np.log(b * x.std(ddof=1)) if x.std() > 0 else np.nan)
        n = len(x) // 2
        x, b = (x[0:2 * n:2] + x[1:2 * n:2]) / 2, b * 2
    return np.polyfit(lx, ly, 1)[0] if np.isfinite(ly).all() else np.nan


def bad_channels(D, ref=46):
    """(FASTER, pop_rejchan) flags for D (64 x samples, referenced to FCz). FASTER as APPLE_UH2.m uses it:
    |z| > 3 on the variance (corrected for the distance to the reference by a quadratic) or the Hurst
    exponent. pop_rejchan with its defaults: kurtosis over 400."""
    L = locs()
    r, th = L["radius"], np.deg2rad(L["theta"])
    dist = np.sqrt(np.maximum(0, r[ref] ** 2 + r ** 2 - 2 * r[ref] * r * np.cos(th[ref] - th)))
    var = D.var(1, ddof=1, dtype=np.float64)
    v = var - np.polyval(np.polyfit(dist, var, 2), dist)
    h = np.array([hurst(x) for x in D])
    h = np.where(np.isnan(h), np.nanmean(h), h)
    z = _z(np.c_[v, h])
    k = np.zeros(64)
    for i in range(64):
        if var[i] > 0:
            y = D[i].astype(np.float64)
            y -= y.mean()
            y *= y
            k[i] = (y @ y) / len(y) / y.mean() ** 2
    return (np.abs(z) > 3).any(1), k > 400


def interpolator(bad):
    """64 x 64 matrix of EEGLAB's spherical interpolation (eeg_interp.m, spheric_spline: m = 4, 7 terms)."""
    from scipy.special import eval_legendre
    W = np.eye(64)
    if not bad.any():
        return W
    xyz = locs()["xyz"]
    xyz = xyz / np.linalg.norm(xyz, axis=1, keepdims=True)
    g, b = np.where(~bad)[0], np.where(bad)[0]

    def G(A, B):
        ei = 1 - np.sqrt(((A[:, None] - B[None]) ** 2).sum(2))
        return sum((2 * n + 1) / (n ** 4 * (n + 1) ** 4) * eval_legendre(n, ei) for n in range(1, 8)) / (4 * np.pi)
    C = np.linalg.pinv(np.vstack([G(xyz[g], xyz[g]), np.ones(len(g))]))[:, :len(g)]
    cen = np.eye(len(g)) - 1 / len(g)
    W[b] = 0
    W[np.ix_(b, g)] = G(xyz[b], xyz[g]) @ C @ cen + 1 / len(g)
    return W


def bad_epochs(E):
    """FASTER's epoch_properties.m: |z| > 3 on the mean deviation, the variance or the amplitude range."""
    m = E.mean(1)
    dev = np.abs(m - m.mean(1, keepdims=True)).mean(0)
    return (np.abs(_z(np.c_[dev, E.var(1, ddof=1).mean(0), np.ptp(E, axis=1).mean(0)])) > 3).any(1)


def _infomax(B, W, single=True, max_iter=1000, tol=1e-5, m=7, lam=.01, seen=None):
    """Picard's infomax (its core_picard with the tanh density, not extended, not orthogonal, the same steps,
    Hessian approximation and stopping rule), with the sums over samples taken over the blocks B, which fit in the
    processor's cache, and in single precision. It takes a third of the time of picard.picard (`solver_check` compares the two). (W, converged).
    seen: a dict {tolerance: None}, filled with W as it was when each looser tolerance was first met."""
    from picard._core_picard import _l_bfgs_direction, _regularize_hessian
    N, one, eye = len(W), np.ones(len(W)), np.eye(len(W))
    n = sum(b.shape[1] for b in B)
    dt = np.float32 if single else np.float64

    def at(W):
        """Loss, relative gradient and Hessian moments at W."""
        G, H, loss, w = np.zeros((N, N)), np.zeros((N, N)), 0., W.astype(dt)
        for b in B:
            Y = w @ b.astype(dt, copy=False)
            a = np.abs(Y)
            x = np.exp(-2 * a)
            loss += float((a + np.log(1 + x)).sum(dtype=float))
            s = np.copysign((1 - x) / (1 + x), Y)               # tanh(Y)
            G += s @ Y.T
            H += (1 - s * s) @ (Y * Y).T
        return loss / n - np.linalg.slogdet(W)[1], G / n - eye, H / n

    L, G, H = at(W)
    S, Q, R, old = [], [], [], None
    for _ in range(max_iter):
        for k in seen or ():
            if seen[k] is None and np.abs(G).max() < k:
                seen[k] = W
        if np.abs(G).max() < tol:
            return W, True
        if old is not None:
            y = G - old
            sy = (d * y).sum()
            if np.isfinite(sy) and sy > np.finfo(float).tiny:
                S, Q, R = (S + [d])[-m:], (Q + [y])[-m:], (R + [1 / sy])[-m:]
        old, h = G, _regularize_hessian(H, one, lam)
        d = _l_bfgs_direction(G, h, one, S, Q, R, False)
        for d in (d, -G):                                       # the gradient when the line search fails
            for a in .5 ** np.arange(10):
                new = (eye + a * d) @ W
                got = at(new)
                if np.isfinite(got[0]) and got[0] < L:
                    break
            else:
                S, Q, R = [], [], []
                continue
            break
        else:
            return W, False
        W, (L, G, H), d = new, got, a * d
    return W, np.abs(G).max() < tol


def ica(D, n_max=100000, block=2048, more=None):
    """Infomax ICA (logistic source model, as runica) solved with Picard's algorithm from the identity, on the
    principal components up to the rank, as pop_runica does. (W, A, converged). Every k-th sample is
    used, k chosen so that 100000 to 200000 remain (the 25 C^2 samples APPLE_UH2.m asks for). There is
    no random draw: runica's data shuffle is replaced by a full-batch solver of the same likelihood. It stops
    when no element of the relative gradient exceeds 1e-5; at 1e-4 the choice of a component near |z| = 3 could
    still depend on the solver. The likelihood has several maxima, and which one is reached can turn on
    rounding (`other_solutions`). more: a dict whose keys ask for further solutions, a float for another tolerance
    and an integer for the seed of another start, the identity plus normal noise of SD 0.01; each is filled
    with (W, A, converged, loss), and more['main'] with the loss of the main one."""
    X = D[:, ::max(1, D.shape[1] // n_max)].astype(np.float64)
    X = X - X.mean(1, keepdims=True)
    d, U = np.linalg.eigh(X @ X.T / X.shape[1])
    keep = d > d.max() * 1e-7
    K = (U[:, keep] / np.sqrt(d[keep])).T
    Z = K @ X
    cuts = range(0, Z.shape[1], block)
    seen = {k: None for k in more or () if isinstance(k, float) and k > 1e-5}
    single = [np.ascontiguousarray(Z[:, i:i + block], np.float32) for i in cuts]
    W, conv = _infomax(single, np.eye(len(K)), seen=seen)
    if not conv:                                                # single precision stalled: go on in double precision
        W, conv = _infomax([np.ascontiguousarray(Z[:, i:i + block]) for i in cuts], W, single=False)
    full = lambda W, conv: (W @ K, (U[:, keep] * np.sqrt(d[keep])) @ np.linalg.inv(W), bool(conv))
    if more is not None:
        loss = lambda W: float(sum(np.logaddexp(Y, -Y).sum() for Y in (W @ Z[:, i:i + block] for i in cuts)) / Z.shape[1] - np.linalg.slogdet(W)[1])
        for k in list(more):
            if k in seen:
                V, c = seen[k], True
            else:
                tol = k if isinstance(k, float) else 1e-5
                V0 = W if isinstance(k, float) else np.eye(len(K)) + .01 * np.random.default_rng(k).standard_normal((len(K), len(K)))
                V, c = _infomax(single, V0, tol=tol)
                if not c:
                    V, c = _infomax([np.ascontiguousarray(Z[:, i:i + block]) for i in cuts], V, single=False, tol=tol)
            more[k] = full(V, c) + (loss(V),)
        more["main"] = loss(W)
    return full(W, conv)


def blinks(D, W, A, veog):
    """Components APPLE_UH2.m proposes for removal: by the correlation with VEOG, and by the frontopolar
    template; in each, |z| > 3 over components, else the largest."""
    s = W @ D
    s -= s.mean(1, keepdims=True)
    v = veog - veog.mean()
    r = np.abs(s @ v) / np.sqrt((s ** 2).sum(1) * (v ** 2).sum())
    pick = lambda r: np.where(np.abs(_z(r[:, None])[:, 0]) > 3)[0] if (np.abs(_z(r[:, None])) > 3).any() else np.array([np.abs(r).argmax()])
    xyz = locs()["xyz"]
    fp = xyz[xyz[:, 0].argmax()]
    tmpl = np.exp(-((xyz - fp) ** 2).sum(1) / (2 * 30 ** 2))
    t = np.array([np.corrcoef(a, tmpl)[0, 1] for a in A.T])
    return pick(r), pick(t), r


def clean_epochs(E, uid, chan, both=False, flags=None, more=None):
    """One scalp channel after APPLE_UH2.m. E is 72 x time x trials from `cut`. Returns a dict with the
    channel (time x good trials) under three blink rules: 'veog' (components matching the vertical EOG,
    the main one), 'both' (those and the frontopolar template's) and 'none'. both=True interpolates only
    the channels flagged by the two methods (E1 b). more: see `ica`; the channel under the 'veog' rule is added
    for each further solution, under its key."""
    n, k = E.shape[1:]
    D = E[:64].reshape(64, -1) - E[46].reshape(1, -1)            # reference FCz, for FASTER
    fa, ke = bad_channels(D) if flags is None else flags        # the flags do not depend on E1, so they are reused
    bad = fa & ke if both else fa | ke
    if uid == 38 and not both:                                   # by hand in APPLE_UH2.m
        bad[56] = True
    D = interpolator(bad).astype(np.float32) @ D
    D -= D.mean(0)
    D = D.reshape(64, n, k)
    be = bad_epochs(D)
    D = D[:, :, ~be].reshape(64, -1)
    veog = (E[68] - E[69])[:, ~be].reshape(-1)
    W, A, conv = ica(D, more=more)
    iv, it, r = blinks(D, W.astype(np.float32), A, veog)
    unit = np.eye(64)[chan]
    fpz = [x.upper() for x in locs()["names"]].index("FPZ")
    vc = veog - veog.mean()
    slope = D @ vc / (vc @ vc)                                   # microvolts per microvolt of vertical EOG, by channel
    back = lambda c: (A[c, iv] @ (W[iv] @ D)).astype(np.float32)
    j = np.ptp(veog.reshape(n, -1), axis=0).argmax()             # the epoch with the largest vertical EOG
    ep = lambda x: x.reshape(n, -1)[::4, j]
    diag = dict(map=A[:, iv], slope=slope, slope_after=slope - A[:, iv] @ (W[iv] @ slope), veog=ep(veog),
                fpz=ep(D[fpz]), fpz_after=ep(D[fpz] - back(fpz)), chan=ep(D[chan]), chan_after=ep(D[chan] - back(chan)))
    op = {q: (unit - A[chan, c] @ W[c]).astype(np.float32) for q, c in
          (("veog", iv), ("both", np.union1d(iv, it)), ("none", np.array([], int)))}
    others = {"main": dict(comps=len(iv), converged=conv, loss=more["main"])} if more is not None else {}
    for k in [k for k in more or () if k != "main"]:
        Wk, Ak, ck, lk = more[k]
        c = blinks(D, Wk.astype(np.float32), Ak, veog)[0]
        op[k] = (unit - Ak[chan, c] @ Wk[c]).astype(np.float32)
        others[k] = dict(comps=len(c), converged=ck, loss=lk)
    return dict({q: (v @ D).reshape(n, -1) for q, v in op.items()}, good=~be, op=op, flags=(fa, ke), faster=np.where(fa)[0], kurt=np.where(ke)[0],
                bad=np.where(bad)[0], ncomp=len(W), removed=iv, template=it, rmax=float(r.max()), converged=conv, diag=diag, others=others)


# ---------------------------------------------------------------- humans: the measures
FS = 512


def _win(P, centre, lo, hi):
    """P (freq, time, trial) in a window lo to hi s about each trial's own sample `centre`."""
    a, n = int(round(lo * FS)), int(round((hi - lo) * FS)) + 1
    i = centre[None] + a + np.arange(n)[:, None]
    return P[:, i, np.arange(P.shape[2])[None]]


def _measure(band, P, all_idx, conds, lock, stim, roi, everyone):
    """{(rows, e2, e3, cond): dB} for conditions given as trial masks. lock and stim are the samples of
    the locked event and of the stimulus. e2: 'a' baseline before the stimulus, 'b' before the locked
    event; e3: 'own', 'pooled' (the conditions together), 'all' (every trial of the task, as the code)."""
    R = _win(P, lock, *roi)
    B = {"a": _win(P, stim, -.3, -.2).mean(1), "b": _win(P, lock, -.3, -.2).mean(1)}
    M = {c: R[:, :, m].mean(2) if m.any() else None for c, m in conds.items()}
    pooled = np.any(list(conds.values()), 0)
    out = {}
    for r in ("code", "inside"):
        k = np.isin(all_idx, rows(band, r))
        for e2 in "ab":
            for c, m in conds.items():
                for e3, who in (("own", m), ("pooled", pooled), ("all", everyone)):
                    if m.any():
                        out[r, e2, e3, c] = db(M[c][k], B[e2][k][:, who].mean(1))
    return out


def _plt_measures(add, lk, P, idx, G, among, base, lock, stim, q):
    """Reward delta and punishment theta of the PLT for the trials `among`, with the baseline over `base`."""
    cc = {(f, x): among & (G.fb == f).values & (G.choice == x).values for f in "RP" for x in (0, 1)}
    for task, band, roi, c in (("reward", "delta", (.25, .55), dict(high=cc["R", 1], low=cc["R", 0])),
                               ("punish", "ptheta", (.45, .75), dict(high=cc["P", 0], low=cc["P", 1]))):
        if base.any():
            add(task, lk, _measure(band, P, idx, c, lock, stim, roi, base))
        if q is not None:
            q.update({"n_%s_%s_%s" % (task, lk, k): int(m.sum()) for k, m in c.items()})


def human_eeg(sub, uid, e1b=True, prbt=True):
    """All EEG measures of one subject: (list of records, dict of quality numbers)."""
    e = events(sub)
    C, Pl = cpt_trials(e), plt_trials(e)
    h, first, X, trig = bdf(sub, e.onset.min() - 3, e.onset.max() + 6)
    fs = h["srate"]
    s = np.round((e.onset.values - first) * fs).astype(int)
    q = dict(sub=sub, uid=uid, seconds=X.shape[1] / fs, trigger_match=float(np.mean(trig[s] == e.c.values)), unit=h["unit"][0])
    rec = []
    # ---- 5C-CPT and PLT
    b = plt_choices(uid)
    Pl["choice"], Pl["prob"] = np.nan, np.nan
    if b is not None and len(b) == len(Pl):
        Pl["choice"], Pl["prob"] = b.choice.values, b.prob.values
    C["task"], Pl["task"] = "cpt", "plt"
    T = pd.concat([C, Pl]).sort_values("onset").reset_index(drop=True)
    E, ok = cut(X, fs, first, T.onset, -2, 5)
    T = T[ok].reset_index(drop=True)
    flags = None
    for e1 in ("a", "b") if e1b else ("a",):
        r = clean_epochs(E, uid, 46, e1 == "b", flags)
        flags = r["flags"]
        q.update({"cpt_%s_%s" % (k, e1): r[k] for k in ("bad", "ncomp", "removed", "template", "rmax", "converged")})
        if e1 == "a":
            q["cpt_diag"] = r["diag"]
        q["cpt_kurt"], q["cpt_good"], q["cpt_n"] = r["kurt"], int(r["good"].sum()), len(ok)
        G = T[r["good"]].reset_index(drop=True)
        cpt, hard = (G.task == "cpt").values, (G.hard == True).values
        o = G.out.values
        sm = lambda t: np.nan_to_num(np.round(np.asarray(t, float) * fs)).astype(int) + 2 * fs
        stim = np.full(len(G), 2 * fs)
        for blink in ("veog", "both", "none") if e1 == "a" else ("veog",):
            for width in ("log", "lin") if (e1, blink) == ("a", "veog") else ("log",):
                add = lambda task, lk, D: rec.extend(dict(sub=sub, task=task, e1=e1, blink=blink, width=width, lock=lk, rows=k[0],
                                                          e2=k[1], e3=k[2], cond=k[3], db=v) for k, v in D.items())
                idx = np.union1d(allrows("delta"), allrows("theta"))
                P = power(r[blink], fs, idx, width)
                off = np.where(hard, 1.010, 1.100)          # CR locks: 1 s after onset, 1 s after offset, code 30
                for lk, t in (("onset", np.full(len(G), 1.)), ("offset", off), ("marker", G.end.values)):
                    for go, name in ((("hit",), lk), (("hit", "wrong", "fa"), "codego")):
                        if name == "codego" and lk != "marker":
                            continue
                        cond = {a + "_" + d: cpt & np.isin(o, w) & (hard == (d == "hard")) & np.isfinite(np.where(o == "cr", G.end, G.rt).astype(float))
                                for a, w in (("go", go), ("nogo", ("cr",))) for d in ("easy", "hard")}
                        used = np.any(list(cond.values()), 0)
                        lock = np.where(used, np.where(o == "cr", sm(t), sm(G.rt)), stim)
                        add("cpt", name, _measure("theta", P, idx, cond, lock, stim, (-.5, 0), cpt))
                        if (e1, blink, width) == ("a", "veog", "log"):
                            q.update({"n_%s_%s" % (name, c): int(m.sum()) for c, m in cond.items()})
                # PLT. trials: 'code' (at least two events after the stimulus in the epoch), 'window' (feedback up to
                # 4.2 s, so that the tf-ROI ends inside the epoch); with 'code', the 50/50 block also in the
                # conditions ('with5050') or also out of the baseline ('no5050')
                first_run = (e1, blink, width) == ("a", "veog", "log")
                has = (G.task == "plt").values & (G.fb.fillna("") != "").values
                code, window = has & (G.after >= 2).values, has & (G.lat <= 4.2).values
                three = (G.prob != .5).values
                q["late_feedback"], q["code_left_out"] = int((has & ~window).sum()), int((has & ~code).sum())
                for lk, use, among, base in (("code", code, three, code), ("window", window, three, window), ("with5050", code, code, code), ("no5050", code, three, code & three)):
                    if lk in ("with5050", "no5050") and not first_run:
                        continue
                    _plt_measures(add, lk, P, idx, G, use & among, base, np.where(use, sm(G.lat), stim), stim, q if first_run else None)
                del P
        if e1 == "a":      # every feedback, on epochs of -2 to 8 s cleaned with the same channels, components and bad epochs
            H = T[r["good"] & (T.task == "plt").values & (T.fb.fillna("") != "").values].reset_index(drop=True)
            if len(H):
                L, inside = cut(X, fs, first, H.onset, -2, 8)
                H = H[inside].reset_index(drop=True)
                Y = interpolator(np.isin(np.arange(64), r["bad"])).astype(np.float32) @ L[:64].reshape(64, -1)
                Y -= Y.mean(0)
                y = (r["op"]["veog"] @ Y).reshape(L.shape[1], -1)
                del L, Y
                idx = np.union1d(allrows("delta"), allrows("ptheta"))
                add = lambda task, lk, D: rec.extend(dict(sub=sub, task=task, e1="a", blink="veog", width="log", lock=lk, rows=k[0],
                                                          e2=k[1], e3=k[2], cond=k[3], db=v) for k, v in D.items())
                every = np.ones(len(H), bool)
                _plt_measures(add, "long", power(y, fs, idx), idx, H, (H.prob != .5).values, every, np.round(H.lat.values * fs).astype(int) + 2 * fs,
                              np.full(len(H), 2 * fs), q)
        del r
    del E
    # ---- PRBT: markers every second in the recording (code 116), and every second from the first to the last task event
    tick = e.onset[e.c == 116].values
    q["ticks"] = len(tick)
    if len(tick) > 20 and prbt:
        E, ok = cut(X, fs, first, tick, -2, 2)
        idx, w = allrows("alpha"), slice(2 * fs, 2 * fs + int(round(.2 * fs)) + 1)

        def alpha(x, e1, blink, width, lk, good_t):
            P = power(x, fs, idx, width)
            n = P.shape[2]
            base = dict(cut=P[:, int(1.5 * fs):3 * fs + 1].mean((1, 2)), full=P.mean((1, 2)), code=P[:, 2 * fs - 154:2 * fs - 102].mean((1, 2)))
            sel = dict(first=np.arange(n) < 50, last=np.arange(n) >= n - 50)
            tim = dict(first=good_t < good_t.min() + 50, last=good_t > good_t.max() - 50)
            for r in ("code", "inside"):
                k = np.isin(idx, rows("alpha", r))
                for e3, b in base.items():
                    for c in ("first", "last"):
                        for name, ss in ((lk, sel), (lk + "_seconds", tim)):
                            rec.append(dict(sub=sub, task="prbt", e1=e1, blink=blink, width=width, lock=name, rows=r, e2="", e3=e3, cond=c,
                                            db=db(P[:, w][:, :, ss[c]].mean(2)[k], b[k])))

        flags = None
        for e1 in ("a", "b") if e1b else ("a",):
            r = clean_epochs(E, uid, 29, e1 == "b", flags)
            flags = r["flags"]
            q.update({"prbt_%s_%s" % (k, e1): r[k] for k in ("bad", "ncomp", "removed", "template", "rmax", "converged")})
            if e1 == "a":
                q["prbt_diag"] = r["diag"]
            q["prbt_kurt"], q["prbt_good"], q["prbt_n"] = r["kurt"], int(r["good"].sum()), len(ok)
            for blink in ("veog", "both", "none") if e1 == "a" else ("veog",):
                for width in ("log", "lin") if (e1, blink) == ("a", "veog") else ("log",):
                    alpha(r[blink], e1, blink, width, "tick", tick[ok][r["good"]])
            if e1 == "a":
                keep = (r["op"]["veog"], r["bad"])
            del r
        del E
        t = e.onset[(e.c >= 116) & (e.c <= 122)].values
        reg = np.arange(t.min(), t.max(), 1.)
        E, ok = cut(X, fs, first, reg, -2, 2)
        n, k = E.shape[1:]
        D = interpolator(np.isin(np.arange(64), keep[1])).astype(np.float32) @ E[:64].reshape(64, -1)
        del E
        D -= D.mean(0)
        be = bad_epochs(D.reshape(64, n, k))
        q["regular_n"], q["regular_good"] = k, int((~be).sum())
        alpha((keep[0] @ D).reshape(n, k)[:, ~be], "a", "veog", "log", "regular", reg[ok][~be])
    return rec, q


def solver_check(sub):
    """_infomax against picard.picard itself on the PRBT recording of one subject, both from the identity to the
    tolerance of the main analysis. The likelihood has several maxima, so the two need not reach the same one;
    picard is therefore also started from the solution of _infomax, which it must leave as it is. (samples, losses
    of the two, iterations picard needs from that solution, largest change it makes to it, seconds of each)."""
    from picard import picard
    e = events(sub)
    tick = e.onset[e.c == 116].values
    h, first, X, _ = bdf(sub, tick.min() - 4, tick.max() + 4)
    E, _ = cut(X, h["srate"], first, tick, -2, 2)
    del X
    D = E[:64].reshape(64, -1)
    D = D - D.mean(0)
    x = D[:, ::max(1, D.shape[1] // 100000)].astype(np.float64)
    x -= x.mean(1, keepdims=True)
    d, U = np.linalg.eigh(x @ x.T / x.shape[1])
    k = d > d.max() * 1e-7
    Z = (U[:, k] / np.sqrt(d[k])).T @ x
    t = time.time()
    W, _ = _infomax([np.ascontiguousarray(Z[:, i:i + 2048], np.float32) for i in range(0, Z.shape[1], 2048)], np.eye(len(Z)))
    t1 = time.time()
    kw = dict(ortho=False, extended=False, fun="tanh", whiten=False, centering=False, max_iter=1000, return_n_iter=True)
    _, R, _, _ = picard(Z, w_init=np.eye(len(Z)), tol=1e-5, **kw)
    t2 = time.time()
    _, V, _, n = picard(Z, w_init=W, tol=1e-5, **kw)
    loss = lambda W: float(np.logaddexp(W @ Z, -W @ Z).sum() / Z.shape[1] - np.linalg.slogdet(W)[1])
    return Z.shape[1], loss(W), loss(R), int(n), np.abs(V - W).max() / np.abs(W).max(), t1 - t, t2 - t1


def other_solutions(sub, uid, keys):
    """The alpha difference (last minus first 50 epochs, main readings) of one subject with the main component
    analysis and with each further one that `keys` asks for (see `ica`): a list of records."""
    e = events(sub)
    tick = e.onset[e.c == 116].values
    if len(tick) <= 20:
        return []
    h, first, X, _ = bdf(sub, tick.min() - 4, tick.max() + 4)
    E, _ = cut(X, h["srate"], first, tick, -2, 2)
    del X
    r = clean_epochs(E, uid, 29, more=dict.fromkeys(keys))
    del E
    fs, idx, out = h["srate"], rows("alpha"), []
    for name, o in r["others"].items():
        P = power(r["veog" if name == "main" else name], fs, idx)
        b = P[:, int(1.5 * fs):3 * fs + 1].mean((1, 2))
        w = P[:, 2 * fs:2 * fs + int(round(.2 * fs)) + 1]
        out.append(dict(sub=sub, solution=str(name), good=int(r["good"].sum()), alpha=db(w[:, :, -50:].mean(2), b) - db(w[:, :, :50].mean(2), b), **o))
    return out


def _parallel(f, jobs, procs, hours=1.5):
    """[f(job)] in `procs` processes, each replaced after four jobs to give its memory back. multiprocessing.Pool and
    not ProcessPoolExecutor, which can deadlock when it replaces its processes; a stall ends in a TimeoutError."""
    from multiprocessing import get_context
    with get_context("spawn").Pool(procs, maxtasksperchild=4) as pool:
        return pool.map_async(f, jobs, chunksize=1).get(hours * 3600)


def _other(a):
    return other_solutions(*a)


def all_solutions(keys, procs=4):
    """other_solutions for every subject with a PRBT recording, as a data frame."""
    P = subjects()
    out = _parallel(_other, [(s, int(u), keys) for s, u in zip(P["sub"], P.uid)], procs)
    return pd.DataFrame([r for x in out for r in x])


def _one(a):
    return human_eeg(*a)


def all_humans(procs=4):
    """human_eeg for the 57 subjects, `procs` at a time: (records, quality table) as data frames."""
    P = subjects()
    out = _parallel(_one, list(zip(P["sub"], P.uid.astype(int))), procs)
    q = pd.DataFrame([x[1] for x in out]).merge(P[["sub", "sex"]], on="sub").set_index("sub")
    return pd.DataFrame([r for x in out for r in x[0]]), q


# ---------------------------------------------------------------- tables of a contrast under the readings
MAIN = dict(e1="a", blink="veog", width="log", rows="code", e2="b", e3="all")     # the deposited code's choices


def pick(D, subs, conds, **k):
    """The dB values (subjects x conditions) of one reading."""
    for a, b in k.items():
        D = D[D[a] == b]
    return D.pivot(index="sub", columns="cond", values="db").reindex(subs)[list(conds)]


def effect(w, sex, name="cond"):
    """One line for a two-condition contrast (second minus first column of w): paired t, sex ANOVA (type
    III, and the main effect of the condition under type II), means of the two sexes."""
    sx = sex[w.index].values
    t, a, b = paired(w.iloc[:, 1], w.iloc[:, 0]), anova(w.values, sx, 3, [name]), anova(w.values, sx, 2, [name])
    g = w.mean(axis=1).groupby(sx).mean()
    return {"n": t["n"], "M/F": "%d/%d" % (a.attrs["M"], a.attrs["F"]), "diff": t["diff"], "ci_lo": t["lo"], "ci_hi": t["hi"], "t": t["t"],
            "p_t": t["p"], "d": t["d"], "F_" + name: a.F[name], "p_" + name: a.p[name], "p_II": b.p[name], "F_sex": a.F["sex"], "p_sex": a.p["sex"],
            "F_int": a.F.iloc[2], "p_int": a.p.iloc[2], "pes_" + name: a.pes[name], "pes_sex": a.pes["sex"], "pes_int": a.pes.iloc[2],
            "mean_M": g["M"], "mean_F": g["F"]}


def both_tests(r, name):
    """The rule of the 'late > early' and 'low > high' claims: t test and main effect."""
    k = int(r["p_t"] < .05) + int(r["p_" + name] < .05) if r["diff"] > 0 else 0
    return ["not_reproduced", "partially_reproduced", "reproduced"][k]
