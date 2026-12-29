"""Loading and measures for OpenNeuro ds004771 (Kuo & Prat 2024, EEG while reading Python code).

The files are streamed from the pinned snapshot 1.0.0 and read into memory; nothing is written to disk.

Where the choices come from
- Conditions, windows, electrodes, models: the header of claims/kuo-2024.yaml, which cites the Methods.
- Trigger codes: 110/115 well-formed, 130/135 semantically implausible, 220/225 syntactically invalid,
  240/245 doubly anomalous (the dataset's code/PY_BinDesc.txt); +1 and +2 mark the next two items.
- Answers: stimuli/PYerp2.sce gives the YES button the code 100 and the NO button 200, whichever side
  YES is on (tButtCodes), and writes button codes to the EEG trigger channel (write_codes = true).
- Artifact readings: O1, O2 and O7 of the claims file. The dataset's code/ProcessSessionERP_Python.m
  settles them another way: epochs beyond +/-65 uV at eight centroparietal electrodes, or with a range
  above 100 uV in a 200 ms window at Cz or at either eye electrode. The reading "authors" takes the
  flags that code left in each .set file; "recomputed" applies the code's rules again, as a check, and
  gives the same flag for every epoch. ERPLAB rounds the window (200 ms) and its step (100 ms) down to
  whole samples, 51 and 25 at 256 Hz. FLAGS names the bits of its flags.
- Baseline: the samples up to and including time 0 (-101.6 to 0 ms), as the deposited epochs have it.
- Window end points: excluded, as in the dataset's code/PlotGrandAverages_Python.m (cannot matter).
- Sliding windows move by one sample, the claims file's standard choice. The authors' code moves by 100 ms.
"""
import io
import itertools
import json
import re
import time
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import scipy.io
import scipy.stats as st

DATASET, TAG = "ds004771", "1.0.0"
CONDS = {"WF": (110, 115), "SEM": (130, 135), "SYN": (220, 225), "BOTH": (240, 245)}
CODE2COND = {c: k for k, v in CONDS.items() for c in v}
# anomalous on (semantics, syntax)
ANOM = {"WF": (0, 0), "SEM": (1, 0), "SYN": (0, 1), "BOTH": (1, 1)}
MIDLINE = ["Fz", "Cz", "Pz"]
EYES = ["LIO", "ROC"]
CENTROPARIETAL = ["C3", "Cz", "C4", "CP1", "CP2", "P3", "Pz", "P4"]  # ProcessSessionERP_Python.m
FLAGS = {"range at Cz": 2, "range at an eye electrode": 4, "beyond 65 uV, centroparietal": 8}  # ERPLAB flags 2, 3, 4
SCREEN_DELAY = 1.0  # s, PYerp2.sce: see add_answers
WINDOWS = {"N400": (300, 500), "P600": (500, 800)}


def _open(url, data=None, tries=5):
    for i in range(tries):
        try:
            h = {"Content-Type": "application/json"} if data else {}
            with urllib.request.urlopen(urllib.request.Request(url, data=data, headers=h), timeout=120) as r:
                return r.read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def snapshots():
    q = '{ dataset(id: "%s") { snapshots { tag created } } }' % DATASET
    return json.loads(_open("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode()))["data"]["dataset"]["snapshots"]


def list_files():
    """File name -> {size, id, urls} for the pinned snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, TAG))
    d = json.loads(_open("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode()))
    return {f["filename"]: f for f in d["data"]["snapshot"]["files"] if not f["directory"]}


def read(files, name):
    return _open(files[name]["urls"][0])


def read_many(files, names, workers=8):
    """The contents of several small files, in the order of `names`."""
    with ThreadPoolExecutor(workers) as p:
        return list(p.map(lambda n: read(files, n), names))


def excel_conditions(files, k):
    """The Condition column (F) of stimulus list k's Excel copy, one per line of code, without the header."""
    z, q = zipfile.ZipFile(io.BytesIO(read(files, f"stimuli/Stimuli_v4_List{k}.xlsx"))), "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
    shared = ["".join(t.text or "" for t in s.iter(q + "t")) for s in ET.fromstring(z.read("xl/sharedStrings.xml"))]
    cells = [c for c in ET.fromstring(z.read("xl/worksheets/sheet1.xml")).iter(q + "c") if re.fullmatch(r"F\d+", c.get("r"))]
    out = [shared[int(c.find(q + "v").text)] for c in cells if c.find(q + "v") is not None]
    assert out[0].strip() == "Condition"
    return out[1:]


def participants(files):
    return pd.read_csv(io.BytesIO(read(files, "participants.tsv")), sep="\t").dropna(how="all")


def stimulus_lists(files):
    """List number -> table of its trials: number of items, critical position, trigger code."""
    out = {}
    for k in range(1, 5):
        lines = read(files, f"stimuli/Stimuli_v4_List{k}.txt").decode("utf-8", "replace").splitlines()
        n = len(lines) // 5
        r = [lines[5 * i:5 * i + 5] for i in range(n)]
        out[k] = pd.DataFrame({"n_items": [int(x[0]) for x in r], "position": [int(x[1]) for x in r],
                               "code": [int(x[4]) for x in r], "line": [x[3] for x in r]})
    return out


def _step(x, half):
    """Largest |mean of second half - mean of first half| over a sliding window of 2*half samples."""
    c = np.cumsum(np.insert(x, 0, 0, axis=-1), axis=-1)
    m = (c[..., half:] - c[..., :-half]) / half
    return np.abs(m[..., half:] - m[..., :-half]).max(-1)


def _p2p(x, w, step=1):
    v = np.lib.stride_tricks.sliding_window_view(x, w, axis=-1)[..., ::step, :]
    return (v.max(-1) - v.min(-1)).max(-1)


def load_subject(files, sub):
    """The critical-item epochs of one participant, reduced to what the claims need."""
    base = f"{sub}/eeg/{sub}_task-PY_eeg"
    m = scipy.io.loadmat(io.BytesIO(read(files, base + ".set")), struct_as_record=False, squeeze_me=True)
    nch, npt, ntr = m["nbchan"], m["pnts"], m["trials"]
    x = np.frombuffer(read(files, base + ".fdt"), "<f4").reshape(ntr, npt, nch).transpose(0, 2, 1)
    names = [c.labels for c in m["chanlocs"]]
    times, fs = np.asarray(m["times"], float), float(m["srate"])
    ev = pd.DataFrame([(int(e.code), float(e.time), int(e.bepoch), int(e.flag))
                       for e in m["EVENTLIST"].eventinfo], columns=["code", "time", "bepoch", "flag"])
    crit = ev[(ev.bepoch > 0) & ev.code.isin(CODE2COND)].copy()
    all_crit = int(ev.code.isin(CODE2COND).sum())
    x = x[crit.bepoch.to_numpy() - 1].astype(float)
    pre = times <= 0
    stored_baseline = np.abs(x[..., pre].mean(-1)).max()
    x = x - x[..., pre].mean(-1, keepdims=True)
    w = int(round(0.2 * fs))
    cz, eye = names.index("Cz"), [names.index(c) for c in EYES]
    crit["cond"] = crit.code.map(CODE2COND)
    crit["stored_reject"] = np.atleast_1d(m["reject"].rejmanual)[crit.bepoch.to_numpy() - 1].astype(bool)
    crit["cz_range"] = _p2p(x[:, cz], w)
    crit["cz_ends"] = np.abs(x[:, cz, w - 1:] - x[:, cz, :-(w - 1)]).max(-1)
    k = int(0.1 * fs)  # the authors' window step of 100 ms: 25 samples, as ERPLAB rounds down
    crit["cz_range_100"], crit["eye_range_100"] = _p2p(x[:, cz], w, k), _p2p(x[:, eye], w, k).max(1)
    crit["sub"] = sub
    return dict(sub=sub, trials=crit.reset_index(drop=True), events=ev, names=names, times=times, fs=fs,
                n_epochs=ntr, n_crit_events=all_crit, stored_baseline=stored_baseline,
                absmax=np.abs(x).max(-1), step=_step(x, w // 2),
                wave=x[:, [names.index(c) for c in MIDLINE]].astype("f4"), history=str(m["history"]),
                ref=str(m["ref"]))


def load_all(files, subs, workers=4):
    with ThreadPoolExecutor(workers) as p:
        return list(p.map(lambda s: load_subject(files, s), subs))


def add_answers(S, lists):
    """Match a participant to a stimulus list and take the answer to each line of code.

    In PYerp2.sce an item lasts 0.7 s and items start every 0.9 s; the last is followed by a 0.2 s
    delay, a 1.0 s fixation and then the Yes/No screen, which waits for a press. So the screen comes
    0.9 s per item, from the critical item on, plus 1.0 s after the critical item, and the answer is
    the first button code from then on, before the next line's critical item. Presses before the
    screen are not answers to it; "answer_any" takes the first press after the last item instead.
    "answer_100ms" and "answer_200ms" count a line as unanswered when its answer came sooner than that
    after the screen, too soon to be a reaction to it."""
    t, ev = S["trials"], S["events"]
    got = t.code.to_list()
    best = {}
    for k, L in lists.items():
        full = L.code.to_list()[3:]  # three practice lines first
        # allow missing lines: align in order
        i, idx = 0, []
        for c in got:
            while i < len(full) and full[i] != c:
                i += 1
            idx.append(i)
            i += 1
        best[k] = (sum(j < len(full) for j in idx), idx)
    k = max(best, key=lambda q: best[q][0])
    S["list"], S["n_matched"] = k, best[k][0]
    S["matches"] = {q: v[0] for q, v in best.items()}
    L = lists[k].iloc[3:].reset_index(drop=True)
    idx = np.array(best[k][1])
    ok = idx < len(L)
    left = np.where(ok, (L.n_items - L.position + 1).to_numpy()[np.minimum(idx, len(L) - 1)], np.nan)
    t["line"] = np.where(ok, idx, -1)
    b = ev[ev.code.isin([100, 200])]
    bt, bc = b.time.to_numpy(), b.code.to_numpy()
    nxt = np.append(t.time.to_numpy()[1:], np.inf)
    ans, rt, early, first = [], [], [], []
    for tm, n, nx in zip(t.time, left, nxt):
        end = tm + 0.9 * n + SCREEN_DELAY
        q = np.flatnonzero((bt > end) & (bt < nx))
        ans.append(bc[q[0]] if len(q) else 0)
        rt.append(bt[q[0]] - end if len(q) else np.nan)
        early.append(int(((bt > tm) & (bt <= end)).sum()))
        q = np.flatnonzero((bt > end - SCREEN_DELAY) & (bt < nx))
        first.append(bc[q[0]] if len(q) else 0)
    t["answer"], t["rt"], t["early_presses"], t["answer_any"] = ans, rt, early, first
    for ms in (100, 200):
        t[f"answer_{ms}ms"] = np.where(t.rt >= ms / 1000, t.answer, 0)
    return S


# ---------------------------------------------------------------- artifact readings
READINGS = [f"O1{a}/O2{b}/O7{c}" for a, b, c in itertools.product("ab", "ab", "ab")]


def reject(S, reading):
    """Boolean per critical epoch: rejected under a reading of the paper's artifact rules."""
    t, names = S["trials"], S["names"]
    if reading == "authors":
        return t.stored_reject.to_numpy()
    if reading == "recomputed":
        cp = [names.index(c) for c in CENTROPARIETAL]
        return ((t.cz_range_100 > 100) | (t.eye_range_100 > 100) | (S["absmax"][:, cp].max(1) > 65)).to_numpy()
    a, b, c = (p[2] for p in reading.split("/"))
    ch = [i for i, n in enumerate(names) if b == "a" or n not in EYES]
    v = S["absmax"] if a == "a" else S["step"]
    cz = t.cz_range if c == "a" else t.cz_ends
    return ((cz > 100) | (v[:, ch].max(1) > 65)).to_numpy()


def rule_agreement(data):
    """The code's three tests applied again, against the flag each left on the critical epochs."""
    rows = []
    for S in data:
        t, cp = S["trials"], [S["names"].index(c) for c in CENTROPARIETAL]
        again = (t.cz_range_100 > 100, t.eye_range_100 > 100, S["absmax"][:, cp].max(1) > 65)
        rows += [(k, int(((t.flag & bit) > 0).sum()), int(np.sum(a)), int((((t.flag & bit) > 0) != a).sum()))
                 for (k, bit), a in zip(FLAGS.items(), again)]
    return pd.DataFrame(rows, columns=["test", "flagged in the files", "flagged again here", "epochs that differ"]).groupby("test", sort=False).sum()


def rates_all_epochs(data):
    """Percent of epochs with an authors' flag, over the critical item and the two after it (480 epochs)."""
    rows = {}
    for S in data:
        e = S["events"][S["events"].bepoch > 0]
        cond = (e.code - e.code % 5).map(CODE2COND)
        r = 100 * (e.flag > 0)
        rows[S["sub"]] = {"epochs": len(e), "all": r.mean(), **r.groupby(cond).mean()}
    return pd.DataFrame(rows).T


def rejection_rates(data, reading):
    """Percent rejected per participant: over all trials, and per condition."""
    rows = {}
    for S in data:
        r, c = reject(S, reading), S["trials"].cond
        rows[S["sub"]] = {"all": 100 * r.mean(), **{k: 100 * r[(c == k).to_numpy()].mean() for k in CONDS}}
    return pd.DataFrame(rows).T


def amplitudes(data, reading, measure="mean"):
    """One amplitude per participant, condition, midline electrode and window, from the averaged ERP."""
    rows = []
    for S in data:
        keep, c, tm = ~reject(S, reading), S["trials"].cond.to_numpy(), S["times"]
        for k in CONDS:
            sel = keep & (c == k)
            erp = S["wave"][sel].mean(0) if sel.any() else np.full(S["wave"].shape[1:], np.nan)
            for w, (lo, hi) in WINDOWS.items():
                y = erp[:, (tm > lo) & (tm < hi)]
                v = y.mean(1) if measure == "mean" else (y.min(1) if w == "N400" else y.max(1))
                rows += [(S["sub"], k, e, w, float(a), int(sel.sum())) for e, a in zip(MIDLINE, v)]
    return pd.DataFrame(rows, columns=["sub", "cond", "electrode", "window", "y", "n_kept"])


def acceptability(data, answer="answer", denominator="presented", reject_reading=None):
    """Percent of lines answered Yes, per participant and condition (O4: denominator; O5: rejection)."""
    rows = []
    for S in data:
        t = S["trials"]
        if reject_reading:
            t = t[~reject(S, reject_reading)]
        if denominator == "answered":
            t = t[t[answer] > 0]
        for k in CONDS:
            a = t[answer][t.cond == k]
            rows.append((S["sub"], k, 100 * (a == 100).mean(), len(a)))
    return pd.DataFrame(rows, columns=["sub", "cond", "y", "n"])


# ---------------------------------------------------------------- the mixed model
def fit_lmm(d, covariate=None, sign=1):
    """REML fit of y ~ Semantics * Syntax [+ Electrode] [+ x + Semantics:x + Syntax:x] + (1 | Subject).

    d: complete, balanced table with sub, cond, y (and electrode). Factors are coded -0.5/+0.5
    (sign=+1: anomalous minus not; -1 the reverse). covariate: Series by participant, already scaled.
    With complete balanced data and a random intercept, the REML fit has a closed form, used here: the
    effects within participants are tested on the residual with its own degrees of freedom, those
    between participants on the participants' means. The Satterthwaite degrees of freedom are then
    exactly those strata's (the paper's 488, 130 and 43). It holds when the between-participant mean
    square exceeds the residual one, which is asserted."""
    d = d.sort_values(["sub", "cond"] + (["electrode"] if "electrode" in d else [])).reset_index(drop=True)
    subs = d["sub"].unique()
    n, m = len(subs), len(d) // len(subs)
    assert (d.groupby("sub").size() == m).all() and d.y.notna().all()
    s = np.array([ANOM[c] for c in d.cond]) - 0.5
    sem, syn = sign * s[:, 0], sign * s[:, 1]
    cols = {"Semantics": sem, "Syntax": syn, "Semantics:Syntax": sem * syn}
    if "electrode" in d:
        e = d.electrode.to_numpy()
        cols["E1"], cols["E2"] = (e == "Fz") - 1 / 3, (e == "Pz") - 1 / 3
    if covariate is not None:
        x = d["sub"].map(covariate).to_numpy(float)
        x = x - x.mean()
        cols["Semantics:Expertise"], cols["Syntax:Expertise"] = sem * x, syn * x
    W = np.column_stack(list(cols.values()))
    y = d.y.to_numpy(float)
    g = pd.Categorical(d["sub"], categories=subs).codes
    ybar = np.bincount(g, y) / m
    yw = y - ybar[g]
    XtX = np.linalg.inv(W.T @ W)
    b = XtX @ W.T @ yw
    rss, dfw = float(((yw - W @ b) ** 2).sum()), n * (m - 1) - W.shape[1]
    s2 = rss / dfw
    B = np.column_stack([np.ones(n)] + ([(covariate.reindex(subs) - covariate.reindex(subs).mean()).to_numpy(float)]
                                       if covariate is not None else []))
    BtB = np.linalg.inv(B.T @ B)
    bb = BtB @ B.T @ ybar
    dfb = n - B.shape[1]
    msb = m * float(((ybar - B @ bb) ** 2).sum()) / dfb
    assert msb > s2
    names, rows = list(cols), []

    def add(name, est, se, df):
        t = est / se
        q = st.t.ppf(0.975, df) * se
        rows.append((name, est, se, est - q, est + q, df, t, 2 * st.t.sf(abs(t), df)))

    add("Intercept", bb[0], np.sqrt(msb / m * BtB[0, 0]), dfb)
    if covariate is not None:
        add("Expertise", bb[1], np.sqrt(msb / m * BtB[1, 1]), dfb)
    for i, k in enumerate(names):
        if k not in ("E1", "E2"):
            add(k, b[i], np.sqrt(s2 * XtX[i, i]), dfw)
    out = {}
    if "electrode" in d:
        i, j = names.index("E1"), names.index("E2")
        add("Fz-Cz", b[i], np.sqrt(s2 * XtX[i, i]), dfw)
        add("Cz-Pz", -b[j], np.sqrt(s2 * XtX[j, j]), dfw)
        k = [i, j]
        F = float(b[k] @ np.linalg.inv(XtX[np.ix_(k, k)]) @ b[k] / 2 / s2)
        out["F_electrode"], out["p_electrode"] = F, float(st.f.sf(F, 2, dfw))
    fixed = W @ b + (B @ bb)[g]
    vs = (msb - s2) / m
    f = fixed.var(ddof=1)
    out.update(table=pd.DataFrame(rows, columns=["term", "est", "se", "lo", "hi", "df", "t", "p"]).set_index("term"),
               s2=s2, dfw=dfw, var_subject=vs, r2m=100 * f / (f + vs + s2), r2c=100 * (f + vs) / (f + vs + s2),
               d=d, W=W, yw=yw)
    return out


def judge(f, term, expected, tol, alpha=0.05):
    """The claims file's effect rule: sign and p, then the tolerance."""
    r = f["table"].loc[term]
    if np.sign(r.est) != np.sign(expected) or r.p >= alpha:
        return "not_reproduced"
    return "reproduced" if abs(r.est - expected) <= tol else "partially_reproduced"


def absent(f, terms, alpha=0.05):
    """A claim of absence: reproduced when no term is significant."""
    return "reproduced" if (f["table"].loc[terms].p >= alpha).all() else "not_reproduced"


def least_residual(d, sign=1):
    """The least residual variance any participant covariate could leave.

    A covariate enters within participants only through Semantics:x and Syntax:x, so it can take away
    at most the variation of the participants' own Semantics and Syntax effects. Taking all of it away,
    for two degrees of freedom, bounds the standard errors from below for every possible set of scores."""
    f = fit_lmm(d, None, sign)
    r = f["d"].copy()
    r["res"] = f["yw"] - f["W"] @ np.linalg.lstsq(f["W"], f["yw"], rcond=None)[0]
    s = np.array([ANOM[c] for c in r.cond]) - 0.5
    m = r.groupby("sub").size().iloc[0]
    ss = sum(float((r.assign(z=r.res * s[:, i]).groupby("sub").z.sum() ** 2).sum()) / (m / 4) for i in (0, 1))
    return (f["s2"] * f["dfw"] - ss) / (f["dfw"] - 2), f["dfw"] - 2
