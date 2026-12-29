"""Loading and measures for OpenNeuro ds005296, snapshot 1.0.1 (Emmorey et al. 2025,
doi:10.1016/j.neuropsychologia.2025.109171).

Where the parameters come from. "Claims file" is claims/emmorey-2025.yaml, whose opening comment
cites the paper. "Methods" is the paper's section "Data acquisition and analysis".

- Condition codes: the dataset's own code/CODING.xlsx, checked against stimuli/sentece-lists.xlsx.
- Epoch 0 to 1000 ms for artifacts, 100 ms baseline, 15 Hz low-pass, windows 350 to 550 and 600 to
  900 ms: Methods, paragraphs 2 and 3. Final-word window 350 to 500 ms: headings of the Results.
- Fifteen sites: reading (a) of the claims file. Nine central-posterior sites: Methods, paragraph 4.
- Low-pass type: a zero-phase second-order Butterworth filter, run forwards and backwards. A
  standard choice, as the claims file says. It is run on the continuous signal, which for a linear
  filter is the same as filtering the averages, without edge effects.
- Artifact threshold: ASSUMPTION. The paper names no method. A trial is rejected when the
  baseline-corrected voltage of any channel of a set exceeds a threshold in absolute value within
  1000 ms of word onset. The two channel sets, and the rule that sets the threshold from the
  paper's rejection rates (9.3% deaf, 7.8% hearing), are the claims file's readings.
- Reference: left mastoid as recorded, or the average of the mastoids (claims file readings). The
  right mastoid is in neither channel set of the artifact readings; a variant screens it too.
- High-pass: none is applied here, but the deposited EEG was already band-pass filtered at 0.01 to
  30 Hz (the processing history in the .set files), so no reading is free of a high-pass filter.
"""
from __future__ import annotations

import concurrent.futures as cf
import io
import itertools
import time

import numpy as np
import pandas as pd
import requests
from scipy import signal, stats

DATASET, TAG = "ds005296", "1.0.1"
TASK = "task-sentencesemanticandsyntacticviolations"
FS = 500
CHANNELS = ["LE", "HE", "A2", "Fz", "Cz", "Pz", "C3", "Fp1", "F7", "T3", "T5", "O1", "F3", "FC5",
            "CP5", "P3", "FC1", "CP1", "Fpz", "FC2", "CP2", "Oz", "F4", "FC6", "CP6", "P4", "C4",
            "Fp2", "F8", "T4", "T6", "O2"]
EYE = [CHANNELS.index(c) for c in ("LE", "HE")]
A2 = CHANNELS.index("A2")
SCALP = [i for i in range(32) if i not in EYE + [A2]]
# rows prefrontal to occipital, columns left, middle, right
GRID = np.array([[CHANNELS.index(c) for c in row] for row in
                 (("Fp1", "Fpz", "Fp2"), ("F3", "Fz", "F4"), ("C3", "Cz", "C4"),
                  ("P3", "Pz", "P4"), ("O1", "Oz", "O2"))])
CP9 = GRID[2:].ravel()                    # the nine central-posterior sites
FRONT6 = GRID[:2].ravel()                 # the other six
# variant: F7 and F8, the outer sites of the frontal row, in place of F3 and F4
GRID_F78 = GRID.copy()
GRID_F78[1] = [CHANNELS.index(c) for c in ("F7", "Fz", "F8")]
WINDOWS = {"N400": (350, 550), "P600": (600, 900), "N400r": (350, 500)}
WKEYS = list(WINDOWS)
# condition of each tens digit(s) of a word code; the sixth to ninth sets repeat the first four
COND = {1: "C", 5: "C", 2: "A", 6: "A", 3: "S", 7: "S", 4: "D", 8: "D", 11: "W", 12: "WC"}
CONDS = ["C", "S", "A", "D", "W", "WC"]
NAMES = {"C": "control (type 1)", "S": "semantic", "A": "agreement", "D": "double",
         "W": "word order", "WC": "word order control (type 6)"}
CONTROL = {"S": "C", "A": "C", "D": "C", "W": "WC"}
PAPER_REJECT = {"deaf": 9.3, "hearing": 7.8}


# ---------------------------------------------------------------- files
def snapshot_files(tag=TAG):
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    for k in range(5):
        try:
            r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
            r.raise_for_status()
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]
                    if not f["directory"]}
        except Exception:
            if k == 4:
                raise
            time.sleep(5 * (k + 1))


def get(files, name, first=None):
    """Bytes of a file at its pinned address (the first `first` bytes when given)."""
    f = files[name]
    h = {} if first is None else {"Range": f"bytes=0-{first - 1}"}
    want = f["size"] if first is None else min(first, f["size"])
    for k in range(5):
        try:
            b = requests.get(f["urls"][0], headers=h, timeout=300).content
            if len(b) != want:
                raise OSError(f"{name}: {len(b)} bytes, expected {want}")
            return b
        except Exception:
            if k == 4:
                raise
            time.sleep(5 * (k + 1))


def path(s, kind):
    return f"sub-{s}/eeg/sub-{s}_{TASK}_{kind}"


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(get(files, name)), sep="\t")


def participants(files):
    p = read_tsv(files, "participants.tsv")
    p["sub"] = p.participant_id.str[4:].astype(int)
    p["group"] = p.Group.map({1: "deaf", 2: "hearing"})   # 1 has the ASL scores
    return p.set_index("sub").sort_index()


# ---------------------------------------------------------------- trials
def trials(ev):
    """One row per experimental sentence. Practice sentences carry code 99 and are not included."""
    v, t = ev["value"].values, ev["sample"].values
    crit = [i for i, x in enumerate(v) if x % 10 == 4 and x // 10 in COND]
    rows = []
    for k, i in enumerate(crit):
        end = i + 1                                      # up to the next fixation cross
        while end < len(v) and v[end] != 101 and not (v[end] % 10 == 4 and v[end] // 10 in COND):
            end += 1
        seg = range(i, end)
        fin = [m for m in seg if v[m] == v[i] + 2]
        q = [m for m in seg if v[m] == 102]
        resp = [m for m in seg if v[m] in (251, 252)]
        after = [m for m in resp if q and m > q[0]]
        # the first response after the question mark; a few came just before it
        use = after[0] if after else (resp[-1] if resp else None)
        ok_final = bool(fin) and (t[fin[0]] - t[i]) / FS < 10   # not across a pause
        rows.append(dict(trial=k, code=v[i], cond=COND[v[i] // 10], crit=t[i],
                         final=t[fin[0]] if ok_final else -1,
                         resp=0 if use is None else v[use]))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- EEG
def load_eeg(files, s):
    """The recording as samples x 32 channels, float32, in microvolts (EEGLAB .fdt)."""
    return np.frombuffer(get(files, path(s, "eeg.fdt")), "<f4").reshape(-1, 32)


def _filt(x, band, fc, fs=FS):
    sos = signal.butter(2, fc, band, fs=fs, output="sos")
    return signal.sosfiltfilt(sos, x.T.astype(float)).T.astype("f4")


def _windows(y, on, fs=FS):
    """Baseline-corrected window means, onsets x channels x windows. y is sampled at fs."""
    out = np.full((len(on), y.shape[1], len(WINDOWS)), np.nan, "f4")
    at = lambda ms: round(ms * fs / 1000)
    for k, o in enumerate(on):
        o = round(o * fs / FS)
        if o < at(100) or o + at(1000) > len(y):
            continue
        b = y[o - at(100):o].mean(0)
        for w, (a, z) in enumerate(WINDOWS.values()):
            out[k, :, w] = y[o + at(a):o + at(z) + 1].mean(0) - b
    return out


def word_average(z, on, ok_abs=100):
    """Average response to words in the 800 ms between word onsets, over epochs without artifact
    (all channels within 100 uV after the 1 to 15 Hz filter). Returns samples x channels, n."""
    e = [z[o:o + 400] for o in on if o + 400 <= len(z)]
    e = [k for k in e if np.abs(k).max() < ok_abs]
    if not e:
        return np.full((400, z.shape[1]), np.nan, "f4"), 0
    m = np.mean(e, 0)
    return m - m.mean(0), len(e)


def process(files, s, ev, shift=0):
    """Everything the analysis keeps of one recording. `shift` (ms) moves every event later, for the
    variant that corrects the recordings whose word response is late."""
    ev = ev.assign(sample=ev["sample"] + round(shift * FS / 1000))
    x = load_eeg(files, s)
    tr = trials(ev)
    y = _filt(x, "lowpass", 15)
    h = _filt(y[::2], "highpass", 0.1, FS / 2)   # variant only, at 250 Hz
    out = {"sub": s, "trials": tr, "n": len(x), "std": x.std(0), "max": np.abs(x).max(0)}
    for pos in ("crit", "final"):
        on = tr[pos].values
        out[pos] = _windows(y, on)
        out[pos + "_hp"] = _windows(h, on, FS / 2)
        absmax = np.full((len(on), 32), np.nan, "f4")
        ptp = absmax.copy()
        cz = np.full((len(on), 110), np.nan, "f4")
        for k, o in enumerate(on):
            if o < 50 or o + 500 > len(x):
                continue
            e = x[o:o + 501]
            absmax[k] = np.abs(e - x[o - 50:o].mean(0)).max(0)
            ptp[k] = np.ptp(e, 0)
            w = y[o - 50:o + 500, 4]
            cz[k] = (w - w[:50].mean())[::5]
        out[pos + "_abs"], out[pos + "_ptp"], out[pos + "_cz"] = absmax, ptp, cz
    # clock checks: response to every word, by thirds of the session and after the longest pause,
    # and eye activity
    v, t = ev["value"].values, ev["sample"].values
    words = t[[(a % 10 in range(1, 7) and a // 10 in COND) or a == 98 for a in v]]
    mid = np.median(tr.crit)
    z = _filt(y, "highpass", 1)              # clock check only
    third = np.array_split(words, 3)
    out["word"] = [word_average(z, k) for k in third]
    gap = np.diff(tr.crit)
    out["pause_s"] = gap.max() / FS
    out["word_pause"] = word_average(z, words[words >= tr.crit.values[gap.argmax() + 1]])
    blink = []
    for code in (101, 103):                  # sentence start and "you may blink"
        on = [o for o in t[v == code] if o + 750 <= len(x)]
        blink.append(np.median([np.ptp(x[o:o + 750, 0]) for o in on]))
    out["eye"] = blink
    return out


def load_all(files, events, workers=4, subs=None, shifts=None):
    """Four processes, each holding one recording (about 150 MB) and its filtered copies."""
    subs = subs or sorted(events)
    shifts = shifts or {}
    with cf.ProcessPoolExecutor(workers) as ex:
        return list(ex.map(process, [files] * len(subs), subs, [events[s] for s in subs],
                           [shifts.get(s, 0) for s in subs]))


def lag_check(recs):
    """For each recording and part of the session, the shift (ms, circular over the 800 ms between
    words) at which its word response best matches the mean of the other recordings."""
    chans = SCALP
    norm = lambda m: (m[:, chans] - m[:, chans].mean(1, keepdims=True))
    full = {r["sub"]: norm(np.nanmean([m for m, n in r["word"]], 0)) for r in recs}
    full = {s: m / np.linalg.norm(m) for s, m in full.items()}
    rows = []
    total = sum(full.values())
    for r in recs:
        t = total - full[r["sub"]]
        ft = np.conj(np.fft.rfft((t - t.mean()) / (t.std() * t.size), axis=0))
        parts = r["word"] + [(np.nanmean([m for m, n in r["word"]], 0),
                              sum(n for m, n in r["word"])), r["word_pause"]]
        row = dict(sub=r["sub"])
        for nm, (m, n) in zip(("third1", "third2", "third3", "all", "after pause"), parts):
            m = norm(m)
            # correlation over channels and time at every circular shift
            c = np.fft.irfft(np.fft.rfft((m - m.mean()) / m.std(), axis=0) * ft, 400, 0).sum(1)
            k = int(np.argmax(c))
            row.update({f"{nm} lag": ((k + 200) % 400 - 200) * 2, f"{nm} r": c[k],
                        f"{nm} r0": c[0], f"{nm} n": n})
        rows.append(row)
    return pd.DataFrame(rows).set_index("sub")


# ---------------------------------------------------------------- artifact rejection
def keep(rec, pos, thr, chans, measure="abs"):
    if thr is None:
        return ~np.isnan(rec[pos][:, 4, 0])
    m = rec[f"{pos}_{measure}"][:, chans]
    return ~np.isnan(m).any(1) & (m <= thr).all(1)


def reject_rates(recs, thr, chans, measure="abs", pos="crit"):
    r = {"deaf": [], "hearing": []}
    for rec in recs:
        r[rec["group"]].append(100 * (1 - keep(rec, pos, thr, chans, measure).mean()))
    return {g: np.array(v) for g, v in r.items()}


def calibrate(recs, chans, measure="abs"):
    """The threshold (steps of 5 uV) whose two group means are nearest to the paper's rates."""
    best = None
    for thr in range(30, 801, 5):
        r = reject_rates(recs, thr, chans, measure)
        d = sum((r[g].mean() - PAPER_REJECT[g]) ** 2 for g in PAPER_REJECT)
        if best is None or d < best[1]:
            best = (thr, d)
    return best[0]


# ---------------------------------------------------------------- averages
def averages(recs, thr, chans, measure="abs", ref="left", hp=False):
    """amp[pos]: participants x conditions x channels x windows; n[pos]: trials averaged."""
    amp, n = {}, {}
    for pos in ("crit", "final"):
        a = np.full((len(recs), len(CONDS), 32, len(WINDOWS)), np.nan)
        m = np.zeros((len(recs), len(CONDS)), int)
        for i, rec in enumerate(recs):
            k = keep(rec, pos, thr, chans, measure)
            d = rec[pos + ("_hp" if hp else "")]
            for c, cond in enumerate(CONDS):
                sel = k & (rec["trials"].cond.values == cond)
                m[i, c] = sel.sum()
                if sel.any():
                    a[i, c] = d[sel].mean(0)
        if ref == "mastoids":
            a = a - a[:, :, [A2]] / 2
        amp[pos], n[pos] = a, m
    return amp, n


# ---------------------------------------------------------------- ANOVA
def _contrasts(k):
    return np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, 1:]]))[0][:, 1:]


def anova(data, group=None):
    """Repeated-measures ANOVA of data (participants x Violation x Laterality x Anteriority), with
    a between-participants factor when `group` is given. Greenhouse-Geisser p. With unequal groups
    (only in variants that leave participants out) the groups are weighted equally (Type III).
    Returns the effects that involve Violation, as the paper examines (Methods, paragraph 3)."""
    N = len(data)
    dims = data.shape[1:]
    y = data.reshape(N, -1)
    letters = ["Violation", "Laterality", "Anteriority"]
    labels = np.zeros(N, int) if group is None else np.unique(group, return_inverse=True)[1]
    G = labels.max() + 1
    rows = []
    for r in range(3):
        for extra in itertools.combinations((1, 2), r):
            m = np.ones((1, 1))
            for f, k in enumerate(dims):
                m = np.kron(m, _contrasts(k) if f == 0 or f in extra
                            else np.ones((k, 1)) / np.sqrt(k))
            z = y @ m
            q = z.shape[1]
            means = np.array([z[labels == g].mean(0) for g in range(G)])
            ns = np.bincount(labels)
            err = z - means[labels]
            sse, dfe = (err ** 2).sum(), (N - G) * q
            S = err.T @ err / (N - G)
            eps = np.trace(S) ** 2 / (q * (S ** 2).sum())
            name = " x ".join(["Violation"] + [letters[f] for f in extra])
            todo = [(name, G ** 2 / (1 / ns).sum() * (means.mean(0) ** 2).sum(), q)]
            if G > 1:                          # two groups
                todo.append(("Group x " + name,
                             ((means[0] - means[1]) ** 2).sum() / (1 / ns).sum(), q))
            for nm, ss, df in todo:
                F = (ss / df) / (sse / dfe)
                rows.append(dict(effect=nm, df1=df, df2=dfe, F=F, eps=eps,
                                 p=stats.f.sf(F, df * eps, dfe * eps), eta2p=ss / (ss + sse)))
    return pd.DataFrame(rows).set_index("effect")


def cells(amp, viol, pos, win, sel=None, rows=slice(None), grid=GRID):
    """participants x (control, violation) x laterality x anteriority."""
    a = amp[pos][:, :, :, WKEYS.index(win)]
    if sel is not None:
        a = a[sel]
    g = grid[rows]
    return np.stack([a[:, CONDS.index(c)][:, g].transpose(0, 2, 1)
                     for c in (CONTROL[viol], viol)], 1)


def diff_sites(amp, viol, pos, win, sites):
    """violation minus control per participant, averaged over sites"""
    a = amp[pos][:, :, :, WKEYS.index(win)][:, :, np.asarray(sites).ravel()].mean(2)
    return a[:, CONDS.index(viol)] - a[:, CONDS.index(CONTROL[viol])]


# ---------------------------------------------------------------- d-prime
def dprime_table(beh, control="own", corr="2N"):
    """beh: rows with sub, cond, bad (judged unacceptable). d' = z(hits) - z(false alarms)."""
    g = beh.groupby(["sub", "cond"]).bad.agg(["sum", "count"])
    k, n = g["sum"].unstack(), g["count"].unstack()

    def z(k, n):
        if corr == "2N":
            r = (k / n).clip(1 / (2 * n), 1 - 1 / (2 * n))
        else:
            r = (k + .5) / (n + 1)
        return stats.norm.ppf(r)
    kc, nc = k.C + k.WC, n.C + n.WC
    out = pd.DataFrame(index=k.index)
    for v in "SADW":
        c = CONTROL[v]
        out[v] = z(k[v], n[v]) - (z(k[c], n[c]) if control == "own" else z(kc, nc))
    hits = sum(k[v] for v in "SADW")
    out["all"] = z(hits, sum(n[v] for v in "SADW")) - z(kc, nc)
    return out


def tukey(d, repeated=True):
    """Tukey tests over the four violation types; d is participants x types (data frame)."""
    y = d.values
    n, k = y.shape
    if repeated:
        r = y - y.mean(1, keepdims=True) - y.mean(0) + y.mean()
        df = (n - 1) * (k - 1)
    else:
        r = y - y.mean(0)
        df = k * (n - 1)
    se = np.sqrt((r ** 2).sum() / df / n)
    out = {}
    for a, b in itertools.combinations(d.columns, 2):
        diff = d[a].mean() - d[b].mean()
        out[a, b] = (diff, stats.studentized_range.sf(abs(diff) / se, k, df))
        out[b, a] = (-diff, out[a, b][1])
    return out
