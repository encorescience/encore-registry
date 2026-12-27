"""Loading, preprocessing and measures for the Stroop and Simon EEG of Zenodo record 22553919.

Velasquez et al. (2024), Frontiers in Human Neuroscience, doi:10.3389/fnhum.2024.1384179.

The record is one zip, Raw_Files.zip, with one BrainVision recording (.vhdr, .vmrk, .eeg) per
participant and task, a table of questionnaire scores and mean reaction times, and a table of
training groups. The zip is opened in place over HTTP; nothing is written to disk.

Markers. S 1 is a congruent and S 2 an incongruent stimulus, R 1 a correct and R 2 an incorrect
response. The record does not say so: the counts are 80% and 20% as the paper has them, and the
mean reaction time of the S and R 1 pairs equals the record's own Stroop means. Recordings start
with the practice trials (30 Stroop, 15 Simon; section 2.2), so the last 600 trials are the test.

Where the parameters come from:

- Correct trials, 0.1 to 30 Hz, average of the mastoids, segments of -100 to 800 ms, baseline -100
  to 0 ms, ICA for blinks: section 2.3, through the claims file.
- Component windows, the five measures: section 2.4.2, through the claims file. The readings P1, P2
  (peak), S1, S2 (slope), A1, A2 (area) are details P, S and A of the claims file.
- Assumptions, because the paper does not give them (detail E of the claims file):
  the filter is a zero-phase second order Butterworth band-pass; the mastoids are TP9 and TP10, the
  electrodes of this 32-channel cap over the mastoids; ICA is a symmetric FastICA of the 30 scalp
  channels on the segments, started from the identity matrix, so that nothing is random; the blink
  component is the one that correlates most with the mean of Fp1 and Fp2, and any other with an
  absolute correlation above 0.5; in place of the inspection by eye, a segment is rejected when its
  range (the largest over Cz, Fz, Pz, F7 and F8, after blink correction) stands out from the
  participant's own segments, above the median plus 3 scaled median absolute deviations. The
  notebook shows the results under fixed limits, a laxer rule and no rejection, without ICA, with
  a wider rule for blink components (every one with a correlation above 0.3), with a steeper
  (fourth order) filter, and with the high-pass at 0.5 and 1 Hz in place of 0.1 Hz. The last three
  use the blink components found on the main signal.
- Standard choices that cannot change a result in kind: before ICA, segments with a range over 500
  uV on any scalp channel are left out of the fit, and the fit uses every fifth sample.
"""

from __future__ import annotations

import io
import re
import time
import zipfile
import zlib
from concurrent.futures import ProcessPoolExecutor

import fsspec
import numpy as np
import pandas as pd
from scipy import signal, stats

RECORD = "22553919"
KEY = "Raw_Files.zip"
MD5 = "82a688f73a173edac541852166fa4de3"  # of the whole zip, as the record gives it
URL = f"https://zenodo.org/api/records/{RECORD}/files/{KEY}/content"

FS = 500
SITES = ["Cz", "Fz", "Pz", "F7", "F8"]
MASTOIDS = ["TP9", "TP10"]
TIMES = np.arange(-50, 401) * 2  # ms, -100 to 800
WINDOWS = {"N100": (90, 120), "P200": (170, 240), "P300": (320, 380), "N450": (450, 530)}
POLARITY = {"N100": -1, "P200": 1, "P300": 1, "N450": -1}
REJECT = "mad3"
DAMPED = {(121, "Simon"), (126, "Simon")}  # recordings whose ICA takes damped steps, see _fastica


def open_zip():
    return zipfile.ZipFile(fsspec.open(URL, block_size=2**20).open())


def _read(f, start, length, tries=8):
    """One range request, waiting and trying again when Zenodo limits the rate."""
    for k in range(tries):
        try:
            f.seek(start)
            return f.read(length)
        except Exception as e:
            if getattr(e, "status", None) not in (429, 500, 502, 503, 504) or k == tries - 1:
                raise
            wait = (getattr(e, "headers", None) or {}).get("Retry-After", "")
            time.sleep(min(float(wait), 120) if str(wait).isdigit() else 5 * 2**min(k, 4))


def read_member(source, info):
    """One member of the zip in a single range request (zipfile makes one per block), CRC checked."""
    h = 30 + len(info.filename.encode()) + 400  # local header, name and room for its extra field
    data = _read(source, info.header_offset, h + info.compress_size)
    n = 30 + int.from_bytes(data[26:28], "little") + int.from_bytes(data[28:30], "little")
    data = data[n:n + info.compress_size]
    if info.compress_type == zipfile.ZIP_DEFLATED:
        data = zlib.decompress(data, -15)
    if zlib.crc32(data) != info.CRC:
        raise OSError(f"CRC mismatch in {info.filename}")
    return data


def tables(z):
    """The behaviour and questionnaire table, with the training group of mus_code_tab.csv."""
    b = pd.read_csv(io.BytesIO(z.read("Raw_Files/Beh_Musicianship_Simon&Stroop.csv")),
                    skiprows=4, encoding="utf-8-sig")
    b = b[pd.to_numeric(b["Subject"], errors="coerce").notna()].iloc[:, 1:19]
    b["Subject"] = b["Subject"].astype(int)
    b = b.set_index("Subject")
    b.columns = [c.strip() for c in b.columns]
    text = ["Notes", "Hand", "Yrs formal train"]
    for c in b.columns.difference(text):
        b[c] = pd.to_numeric(b[c], errors="coerce")
    g = pd.read_csv(io.BytesIO(z.read("Raw_Files/mus_code_tab.csv")), header=None, index_col=0)[1]
    b["group"] = g.str.strip().map({"mus": "high", "nm": "low"})
    return b


def recordings(z):
    """One row per recording: header fields, markers and counts."""
    infos = {i.filename: i for i in z.infolist() if not i.filename.startswith("__MACOSX")}
    heads = sorted((i for n, i in infos.items() if n.endswith(".vhdr")),
                   key=lambda i: i.header_offset)
    rows = []
    for i in heads:
        base = i.filename[:-5]
        stem = base.split("/")[-1]
        hdr = read_member(z.fp, i).decode("utf-8", "replace")
        mrk = read_member(z.fp, infos[base + ".vmrk"]).decode("utf-8", "replace")
        marks = [m.split("=", 1)[1].split(",") for m in mrk.splitlines() if re.match(r"Mk\d+=", m)]
        ch = re.findall(r"^Ch\d+=([^,]*),([^,]*),([^,]*),(.*)$", hdr, re.M)
        rows.append(dict(
            stem=stem, eeg=infos[base + ".eeg"], subject=int(re.search(r"(\d+)$", stem)[1]),
            task="Simon" if stem.lower().startswith("simon") else "Stroop",
            channels=[c[0] for c in ch], resolution=[float(c[2] or 1) for c in ch],
            interval_us=float(re.search(r"SamplingInterval=(\S+)", hdr)[1]),
            format=re.search(r"BinaryFormat=(\S+)", hdr)[1],
            samples=infos[base + ".eeg"].file_size // (4 * len(ch)),
            started=marks[0][-1], markers=marks))
    return pd.DataFrame(rows)


def trials(markers):
    """Every stimulus with its condition, the response before the next stimulus and its time."""
    ev = [(m[1], int(m[2]) - 1) for m in markers
          if m[0] in ("Stimulus", "Response") and re.match(r"[SR]\s+[12]$", m[1])]
    out = []
    for k, (d, p) in enumerate(ev):
        if d[0] != "S":
            continue
        r = ev[k + 1] if k + 1 < len(ev) and ev[k + 1][0][0] == "R" else None
        out.append((p, "congruent" if d[-1] == "1" else "incongruent",
                    int(r[0][-1]) if r else 0, (r[1] - p) * 1000 / FS if r else np.nan))
    return pd.DataFrame(out, columns=["sample", "condition", "response", "rt"])


def test_trials(markers):
    """The 600 trials of the five blocks, without practice."""
    return trials(markers).iloc[-600:].reset_index(drop=True)


# ---------------------------------------------------------------- preprocessing

def _fastica(x, damped=False, max_iter=3000, tol=1e-5):
    """Symmetric FastICA (tanh) from the identity matrix. x: channels by samples, centred.

    Two recordings (121 and 126, Simon) wander before they settle. Rounding errors then grow, and the
    fit ends in a different solution on each kind of processor. For these two every step is damped (the
    new matrix is averaged with the last one, a usual remedy), which gives one solution. The other
    recordings settle on one solution without it, and are left alone: damped, a few of them depend on
    rounding in their turn. preprocess measures this for every recording (rounding_uV).
    """
    d, e = np.linalg.eigh(np.cov(x))
    K = (e / np.sqrt(np.maximum(d, d.max() * 1e-10))).T
    X = K @ x
    W = np.eye(len(X))
    n = X.shape[1]
    for it in range(max_iter):
        g = np.tanh(W @ X)
        W1 = g @ X.T / n - (1 - g**2).mean(1)[:, None] * W
        u, _, vt = np.linalg.svd(W1)
        W1 = u @ vt
        same = np.einsum("ij,ij->i", W1, W)
        lim = np.max(np.abs(np.abs(same) - 1))  # of the full step
        if damped:
            u, _, vt = np.linalg.svd(W + np.sign(same)[:, None] * W1)
            W1 = u @ vt
        W = W1
        if lim < tol:
            break
    return W @ K, it + 1


def preprocess(rec):
    """Segments of one recording at SITES, blink corrected and not, with the trial table.

    Also what is needed to check the blink correction: the size of the largest frontal (mean of Fp1
    and Fp2) deflections before and after it, and ten seconds of Fp1 and Cz at each stage.
    """
    names = rec["channels"]
    with fsspec.open(URL, block_size=2**20) as f:
        raw = np.frombuffer(read_member(f, rec["eeg"]), "<f4").reshape(-1, len(names))
    x = raw[:, :32].astype(np.float64) * np.array(rec["resolution"][:32])
    del raw
    x -= np.median(x, axis=0)
    starts = [int(m[2]) - 1 for m in rec["markers"] if m[0] == "New Segment"] + [len(x)]
    scalp = [c for c in names[:32] if c not in MASTOIDS]

    def filtered(order=2, highpass=0.1):
        sos = signal.butter(order, [highpass, 30], "bandpass", fs=FS, output="sos")
        y = np.zeros_like(x)
        for a, b in zip(starts[:-1], starts[1:]):  # a paused recording is filtered in parts
            if b - a > 1000:
                y[a:b] = signal.sosfiltfilt(sos, x[a:b] - x[a], axis=0,
                                            padlen=min(b - a - 1, 5000))
        y -= y[:, [names.index(m) for m in MASTOIDS]].mean(1, keepdims=True)
        return y[:, [names.index(c) for c in scalp]]

    t = test_trials(rec["markers"])
    idx = t["sample"].to_numpy()[:, None] + np.arange(-50, 401)
    inside = (idx[:, 0] >= 0) & (idx[:, -1] < len(x))
    idx[~inside] = np.arange(451)
    y = filtered()
    seg = y[idx].transpose(0, 2, 1)  # trials, channels, times
    gross = np.ptp(seg, axis=2).max(1) > 500
    fit = seg[inside & ~gross][:, :, ::5]
    fit = np.concatenate(list(fit - fit.mean(2, keepdims=True)), axis=1)
    fp = fit[[scalp.index("Fp1"), scalp.index("Fp2")]].mean(0)
    si = [scalp.index(c) for c in SITES]

    def solve(x, damped):
        """Unmixing and mixing matrix, correlations with Fp1 and Fp2, blink components, iterations."""
        U, n = _fastica(x, damped)
        r = np.array([abs(np.corrcoef(s, fp)[0, 1]) for s in U @ fit])
        return U, np.linalg.pinv(U), r, sorted(set(np.flatnonzero(r > 0.5)) | {int(r.argmax())}), n

    def rounding(damped, first=None):
        """Does rounding decide the solution? The fit again with the samples in reverse order, which
        changes only the rounding: RMS difference of the corrected signal at SITES, in uV."""
        (U, A, _, k, _), (U2, A2, _, k2, _) = first or solve(fit, damped), solve(fit[:, ::-1], damped)
        return float(np.sqrt((((A[:, k] @ U[k] - A2[:, k2] @ U2[k2])[si] @ fit)**2).mean()))
    damped = (rec["subject"], rec["task"]) in DAMPED
    U, A, r, bad, n_iter = first = solve(fit, damped)
    rounding_uV = rounding(damped, first)
    rounding_undamped_uV = rounding(False) if damped else rounding_uV
    M = np.eye(len(scalp)) - A[:, bad] @ U[bad]
    clean = np.einsum("ij,tjk->tik", M[si], seg)
    wide = sorted(set(np.flatnonzero(r > 0.3)) | {int(r.argmax())})
    M_wide = np.eye(len(scalp)) - A[:, wide] @ U[wide]
    plain = seg[:, si]
    cleaner = np.einsum("ij,tjk->tik", M_wide[si], seg)
    # blink check: the tenth of the segments with the largest frontal range before correction
    front = [scalp.index("Fp1"), scalp.index("Fp2")]
    f0, f1 = seg[:, front].mean(1), np.einsum("ij,tjk->tik", M[front], seg).mean(1)
    size = np.where(inside & ~gross, np.ptp(f0, axis=1), -1)
    top = np.argsort(size)[-int((size >= 0).sum()) // 10:]
    f2 = np.einsum("ij,tjk->tik", M_wide[front], seg[top]).mean(1)
    blink = dict(fp_before=np.median(np.ptp(f0[top], axis=1)), fp_after=np.median(np.ptp(f1[top], axis=1)),
                 fp_after_wide=np.median(np.ptp(f2, axis=1)), n_wide=len(wide),
                 r_next=float(np.sort(np.delete(r, bad))[-1]))
    a = max(int(t["sample"].iloc[0]), 0)
    two = [scalp.index("Fp1"), scalp.index("Cz")]
    raw_two = x[a:a + 5000][:, [names.index("Fp1"), names.index("Cz")]]
    trace = dict(raw=raw_two, filtered=y[a:a + 5000][:, two], clean=y[a:a + 5000] @ M[two].T)
    del seg, y

    def corrected(**kw):
        return np.einsum("ij,tjk->tik", M[si], filtered(**kw)[idx].transpose(0, 2, 1))
    out = {}
    for k, v in (("ica", clean), ("no_ica", plain), ("ica_wide", cleaner), ("steep", corrected(order=4)),
                 ("hp0.5", corrected(highpass=0.5)), ("hp1", corrected(highpass=1.0))):
        v = v - v[:, :, :50].mean(2, keepdims=True)
        out[k] = v.astype(np.float32)
        t["range_" + k] = np.ptp(v, axis=2).max(1)
    t["inside"] = inside
    out.update(trials=t, subject=rec["subject"], task=rec["task"], blink_r=r[bad], n_blink=len(bad),
               n_iter=n_iter, rounding_uV=rounding_uV,
               rounding_undamped_uV=rounding_undamped_uV, gross=int(gross.sum()), blink=blink, trace=trace)
    return out


def preprocess_all(recs, workers=4):
    from threadpoolctl import threadpool_limits
    with threadpool_limits(1), ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(preprocess, [r for _, r in recs.iterrows()]))
    return {(r["subject"], r["task"]): r for r in res}


def limit(ranges, rule):
    """Largest accepted range in uV: a number, or "madK" for median + K scaled MADs."""
    if isinstance(rule, str):
        med = ranges.median()
        return med + float(rule[3:]) * 1.4826 * (ranges - med).abs().median()
    return rule


def average(rec, signal_key="ica", which="correct", reject=REJECT, over=SITES):
    """Congruent and incongruent averages (condition: sites by times) and their trial counts.

    over: the sites whose largest range decides whether a segment is rejected.
    """
    t = rec["trials"]
    x = t["range_" + signal_key]
    if list(over) != SITES:
        x = pd.Series(np.ptp(rec[signal_key][:, [SITES.index(s) for s in over]], axis=2).max(1), t.index)
    ok = t["inside"] & (x <= limit(x[t["inside"]], reject))
    ok &= (t["response"] == 1) if which == "correct" else (t["response"] > 0)
    out, n = {}, {}
    for c in ("congruent", "incongruent"):
        k = (ok & (t["condition"] == c)).to_numpy()
        n[c] = int(k.sum())
        out[c] = rec[signal_key][k].mean(0).astype(float) if k.any() else np.full((5, 451), np.nan)
    out["difference"] = out["incongruent"] - out["congruent"]
    return out, n


# ---------------------------------------------------------------- measures

def _extrema(w):
    d = np.diff(w)
    k = np.arange(1, len(w) - 1)
    return k[(d[:-1] > 0) & (d[1:] <= 0)], k[(d[:-1] < 0) & (d[1:] >= 0)]


def find_peak(w, component, rule="P1", window=None):
    """Index of the peak in the wave, its polarity, and whether it is a local extremum."""
    lo, hi = window or WINDOWS[component]
    inside = np.flatnonzero((TIMES >= lo) & (TIMES <= hi))
    mx, mn = _extrema(w)
    mx, mn = mx[(TIMES[mx] >= lo) & (TIMES[mx] <= hi)], mn[(TIMES[mn] >= lo) & (TIMES[mn] <= hi)]
    if rule == "P1":
        s = POLARITY[component]
        c = mx if s > 0 else mn
        found = len(c) > 0
        c = c if found else inside
        return int(c[np.argmax(s * w[c])]), s, found
    c = np.concatenate([mx, mn])
    found = len(c) > 0
    c = c if found else inside
    k = int(c[np.argmax(np.abs(w[c]))])
    return k, (1 if k in mx else -1) if found else int(np.sign(w[k]) or 1), found


def measures(w, component, rule="P1", window=None):
    """The five measures of one wave. Slopes in uV per ms, areas in uV ms.

    latency_0 and slope_ext are variants for windows without a local extremum: the first enters 0
    for the latency (detail P of the claims file), the second leaves the slope out.
    """
    lo, hi = window or WINDOWS[component]
    win = (TIMES >= lo) & (TIMES <= hi)
    k, s, found = find_peak(w, component, rule, window)
    first = int(np.flatnonzero(win)[0])
    mx, mn = _extrema(w)
    before = [j for j in (mn if s > 0 else mx) if j < k]
    start2 = before[-1] if before else 0

    def slope(a):
        return stats.linregress(TIMES[a:k + 1], w[a:k + 1]).slope if k - a >= 1 else np.nan
    return {"mean": w[win].mean(), "peak": w[k], "latency": float(TIMES[k]),
            "latency_0": float(TIMES[k]) if found else 0.0,
            "slope_ext": slope(first) if found else np.nan, "slope_S1": slope(first), "slope_S2": slope(start2),
            "area_A1": np.trapezoid(np.abs(w[win]), TIMES[win]),
            "area_A2": np.trapezoid(w[win], TIMES[win]), "found": found}


def measure_table(erps, rule="P1", window=None, waves=("congruent", "incongruent", "difference")):
    rows = []
    for (s, task), (w, _) in erps.items():
        for wave in waves:
            for j, site in enumerate(SITES):
                for c in WINDOWS:
                    rows.append(dict(subject=s, task=task, wave=wave, site=site, component=c,
                                     **measures(w[wave][j], c, rule, (window or {}).get(c))))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- statistics

def anova(values, group):
    """One-way ANOVA on training group. values and group are Series on the same participants."""
    v = values.dropna()
    g = group.loc[v.index]
    h, l = v[g == "high"], v[g == "low"]
    F, p = stats.f_oneway(h, l)
    return dict(F=F, p=p, high=h.mean(), low=l.mean(), sd_high=h.std(), sd_low=l.std(),
                n_high=len(h), n_low=len(l))


def holm(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    adj = np.maximum.accumulate((len(p) - np.arange(len(p))) * p[o])
    out = np.empty(len(p))
    out[o] = np.minimum(adj, 1)
    return out


def bh(p):
    p = np.asarray(p, float)
    o = np.argsort(p)[::-1]
    adj = np.minimum.accumulate(p[o] * len(p) / np.arange(len(p), 0, -1))
    out = np.empty(len(p))
    out[o] = np.minimum(adj, 1)
    return out


def channel_anova(x, group, within=True):
    """ANOVA with training group, channel (F7, F8) and, when present, condition.

    x: participants by (condition, channel), or by channel for a difference wave. within: channel
    and condition within participants, by contrasts, each F(1, n - 2), group means weighted
    equally. Otherwise every factor is between, with type II sums of squares. Returns F and p.
    """
    out = {}
    if within:
        two = x.columns.nlevels == 2
        lat = {"channel": (x.xs("F8", axis=1, level=-1).mean(1) - x.xs("F7", axis=1, level=-1).mean(1))
               if two else x["F8"] - x["F7"]}
        if two:
            d = x.xs("F8", axis=1, level=-1) - x.xs("F7", axis=1, level=-1)
            lat["channel:condition"] = d["incongruent"] - d["congruent"]
        g = group.loc[x.index]
        for k, v in lat.items():
            h, l = v[g == "high"], v[g == "low"]
            df = len(h) + len(l) - 2
            s2 = (((h - h.mean())**2).sum() + ((l - l.mean())**2).sum()) / df
            F = ((h.mean() + l.mean()) / 2)**2 / (s2 / 4 * (1 / len(h) + 1 / len(l)))
            out[k] = (F, stats.f.sf(F, 1, df))
        F, p = stats.f_oneway(lat["channel"][g == "high"], lat["channel"][g == "low"])
        out["group:channel"] = (F, p)
        return out
    from statsmodels.formula.api import ols
    from statsmodels.stats.anova import anova_lm
    names = ["condition", "channel"] if x.columns.nlevels == 2 else ["channel"]
    long = x.copy()
    long.columns = long.columns.set_names(names)
    long = long.stack(names, future_stack=True).rename("y").reset_index()
    long["group"] = long.iloc[:, 0].map(group)
    t = anova_lm(ols("y ~ " + " * ".join(["group"] + names[::-1]), long).fit(), typ=2)
    for k in ("group", "channel", "group:channel", "channel:condition"):
        if k in t.index:
            out[k] = (t.loc[k, "F"], t.loc[k, "PR(>F)"])
    return out
