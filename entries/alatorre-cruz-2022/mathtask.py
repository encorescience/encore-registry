"""Loading and measures for OPENNEURO:ds004019 (Alatorre-Cruz et al. 2022), snapshot 1.0.0.

Where each parameter comes from:

- Trials, condition, accuracy and response time: the Net Station events embedded in each
  `*_eeg.set` file (`ch++` marks the onset of the answer choices, `TRSP` the scored response).
  Cell 1 (`Op+`) is addition and cell 2 (`Op-`) subtraction with one operator. Cells 3 (`Op++`) and
  4 (`Op+-`) have two operators. The paper analyses problems of "two operands" (Experimental
  Design), so cells 3 and 4 are left out. The variant "with two operators" adds them.
- Band-pass 0.1 to 57 Hz, common average reference, independent component analysis with removal of eye
  and heart components, spherical spline interpolation of "less than ten" channels: Data
  Acquisition/Pre-processing.
- Segments of -200 to 1000 ms, 100 microvolt threshold and zero variance, baseline -200 to 0 ms,
  averages of correctly answered trials: Event-Related Potential Data.
- Component windows and regions of interest: Amplitude and Latency Analyses.

Assumptions, because the paper did these steps by eye or does not describe them:

- Components are chosen by ICLabel (EEGLAB's component classifier, by its Python port) when their most
  probable class is an artifact: eye, heart, muscle, line noise or channel noise. The paper names eye
  movements, blinks and heart rhythm, and adds "components with wave morphology and topographical
  location commonly associated with EEG artifacts". Eye and heart alone is run as a variant.
- Bad channels: robust z of the log amplitude above 4, or a correlation with the third most similar
  channel below 0.4 in more than 10% of one-second windows; at most the nine worst.
- Inside a segment, channels above 100 microvolts are interpolated while fewer than ten channels are bad,
  the paper's limit for a recording; the segment is dropped when ten or more are, or when a channel is
  still above 100 microvolts. The rule as printed (any channel drops the segment) is run as a variant; it
  keeps far fewer segments than the paper reports. The rule was set on the number of segments kept in
  four subjects, before any comparison of groups, so the counts are not independent evidence on the
  paper's number of accepted segments. A channel with zero variance in a segment is treated like one
  above the threshold; the variance is taken on the data as recorded.
- A recording with ten or more bad channels keeps the nine worst interpolated. The paper left such EEG
  out; the notebook names the recording and repeats the tests without it.
- The visual inspection of segments has no substitute here.

Standard choices for details that the paper leaves open: a zero-phase FIR filter applied to each
continuous stretch of recording on its own; ICA (Picard, extended infomax) on 64 principal components
of data high-passed at 1 Hz and sampled at 125 Hz, started from the identity matrix as EEGLAB's runica
is, so that nothing in the pipeline is random.
"""
import io
import json
import os
import time
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import pandas as pd
import scipy.io as sio

DATASET, VERSION = "ds004019", "1.0.0"
FS = 500.0
TIMES = np.arange(-100, 500) * 2.0          # ms, -200 to 998
CONDITIONS = {"addition": 1, "subtraction": 2}
CHANNELS = [f"E{i}" for i in range(1, 129)] + ["Cz"]

ROI = {
    "right frontal": [3, 4, 117, 118, 122, 123, 124],
    "left frontal": [19, 20, 23, 24, 27, 28, 33],
    "fronto-central": [5, 6, 10, 11, 12, 16, 18],
    "right central": [87, 93, 103, 104, 105, 110, 111],
    "left central": [29, 30, 35, 36, 37, 41, 42],
    "central": [6, 7, 31, 55, 80, 106, 129],
    "right parietal": [85, 86, 91, 92, 97, 98],
    "left parietal": [47, 51, 52, 53, 59, 60],
    "centro-parietal": [61, 62, 67, 72, 77, 78],
}
EXAMPLES = ("sub-01", "sub-02")                   # the first two, to show segments before and after ICA
EXAMPLE_CHANNELS = ("E9", "E11", "E62", "E75")     # Fp2, above the right eye, Fz, Pz, Oz
FRONTAL, POSTERIOR = list(ROI)[:3], list(ROI)[3:]
COMPONENTS = {"P150": (100, 200, 1, FRONTAL), "P300": (200, 400, 1, FRONTAL),
              "N400": (300, 500, -1, POSTERIOR)}


# --- reading -----------------------------------------------------------------

def list_files():
    """Every file of the pinned snapshot, with its size, checksum id and pinned address."""
    q = '{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
    r = urllib.request.Request("https://openneuro.org/crn/graphql",
                               json.dumps({"query": q % (DATASET, VERSION)}).encode(),
                               {"content-type": "application/json"})
    files = json.load(urllib.request.urlopen(r, timeout=120))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files}


def read_bytes(files, name, tries=5):
    for i in range(tries):
        try:
            return urllib.request.urlopen(files[name]["urls"][0], timeout=60).read()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(3 * (i + 1))


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(read_bytes(files, name)), sep="\t", skipinitialspace=True)


def participants(files):
    p = read_tsv(files, "participants.tsv")
    p.columns = [c.strip() for c in p.columns]
    for c in ("participant_id", "Gender", "WS", "Performance"):
        p[c] = p[c].str.strip()
    p["weight"] = p.WS.map({"O": "obese", "N-O": "non-obese"})
    p["skill"] = p.Performance.map({"L": "low", "H": "high"})
    return p


def read_recording(files, sub):
    """The EEGLAB structure of one subject, held in memory only."""
    b = read_bytes(files, f"{sub}/eeg/{sub}_task-math_eeg.set")
    return sio.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)["EEG"]


def _get(e, field):
    v = getattr(e, field, None)
    return None if isinstance(v, np.ndarray) else v


def trials(EEG):
    """One row per trial from the embedded events. `sample` is the 0-based sample of the choices."""
    rows = []
    for e in EEG.event:
        code = _get(e, "code")
        if code == "ch++":
            rows.append(dict(sample=e.latency - 1, clock=e.begintime, cell=int(e.mffkey_cel)))
        elif code == "resp" and rows and "resp_ms" not in rows[-1]:
            rows[-1]["resp_ms"] = (e.latency - 1 - rows[-1]["sample"]) * 2
        elif code == "TRSP" and rows:
            rows[-1].update(correct=int(e.mffkey_eval), rt=int(e.mffkey_rtim))
    return pd.DataFrame(rows)


def session_info(EEG):
    s = [e for e in EEG.event if _get(e, "code") == "SESS"][0]
    cells = {int(e.mffkey_cel): e.label for e in EEG.event if _get(e, "code") == "CELL"}
    return dict(net_station_subject=str(s.mffkey_subj), script=s.label, cells=cells,
                recorded=str(s.begintime)[:19], setname=EEG.setname,
                boundaries=[int(round(e.latency)) for e in EEG.event if _get(e, "type") == "boundary"])


# --- preprocessing -----------------------------------------------------------

def bad_channels(H, max_bad=9):
    """Indices of bad channels in average-referenced data high-passed at 1 Hz (250 Hz sampling)."""
    amp = np.log(np.median(np.abs(H[:, ::3]), 1))
    dev = amp - np.median(amp)
    z = dev / (1.4826 * np.median(np.abs(dev)))
    n = H.shape[1] // 250
    W = H[:, :n * 250].reshape(len(H), n, 250)[:, ::3]
    eye = np.eye(len(H))
    r = np.array([np.sort(np.abs(np.corrcoef(W[:, i]) - eye), axis=1)[:, -3] for i in range(W.shape[1])])
    score = np.maximum(z / 4, (r < 0.4).mean(0) / 0.1)
    order = np.argsort(-score)
    return [int(i) for i in order if score[i] > 1][:max_bad], int((score > 1).sum())


def artifact_components(H, good, n_comp=64):
    """ICA of the good channels: mixing and unmixing of the eye and heart components, and labels."""
    import mne
    from mne_icalabel.iclabel import iclabel_label_components
    from picard import picard
    gfp = H.std(0)
    C = H[:, gfp < 6 * np.median(gfp)][:, ::2].astype("f8")
    C -= C.mean(1, keepdims=True)
    w, V = np.linalg.eigh(C @ C.T / C.shape[1])
    V, w = V[:, ::-1][:, :n_comp], w[::-1][:n_comp]
    V = V * np.sign(V[np.abs(V).argmax(0), np.arange(n_comp)])   # fixes the arbitrary signs
    s = np.sqrt(w)
    _, W, _, n_iter = picard((V / s).T @ C, extended=True, ortho=False, whiten=False, centering=False,
                             w_init=np.eye(n_comp), max_iter=200, tol=1e-3, return_n_iter=True)
    U, A = (W / s) @ V.T, (V * s) @ np.linalg.inv(W)
    info = mne.create_info([CHANNELS[i] for i in good], FS / 2, "eeg")
    info.set_montage("GSN-HydroCel-129")
    raw = mne.io.RawArray(H.astype("f8") * 1e-6, info, verbose=False)
    raw.set_eeg_reference("average", projection=False, verbose=False)
    ica = mne.preprocessing.ICA(n_comp, method="infomax", fit_params=dict(extended=True))
    ica.n_components_, ica.ch_names, ica.current_fit = n_comp, raw.ch_names, "raw"
    ica.pca_components_, ica.pca_explained_variance_ = V.T, w
    ica.unmixing_matrix_, ica.mixing_matrix_ = W / s, np.linalg.inv(W / s)
    ica.info = raw.info
    p = iclabel_label_components(raw, ica, inplace=False, backend="onnx")
    top = p.argmax(1)
    drop = np.where((top >= 1) & (top <= 5))[0]      # muscle, eye, heart, line noise, channel noise
    return A[:, drop], U[drop], dict(n_eye=int((top == 2).sum()), n_heart=int((top == 3).sum()),
                                     n_other=int(np.isin(top, [1, 4, 5]).sum()), n_iter=int(n_iter)), \
        np.isin(top[drop], [2, 3])


def interpolate_segments(e, over, always, most=9):
    """Spherical splines from the good channels of each segment, for up to `most` bad ones.

    `over` marks the channels above threshold per segment, `always` the channels bad throughout.
    Returns the segments, average-referenced, and which of them had too many bad channels."""
    from mne.channels.interpolation import _make_interpolation_matrix
    import mne
    pos = mne.channels.make_standard_montage("GSN-HydroCel-129").get_positions()["ch_pos"]
    pos = np.array([pos[c] for c in CHANNELS])
    centre = mne.bem.fit_sphere_to_headshape(mne.create_info(CHANNELS, FS, "eeg").set_montage(
        "GSN-HydroCel-129"), dig_kinds="auto", units="m", verbose=False)[1]
    pos = pos - centre
    e, too_many, cache = e.copy(), np.zeros(len(e), bool), {}
    for i in range(len(e)):
        b = over[i].copy()
        b[always] = True
        if b.sum() > most:
            too_many[i] = True
            b[:] = False
            b[always] = True
        if b.any():
            key = b.tobytes()
            if key not in cache:
                cache[key] = _make_interpolation_matrix(pos[~b], pos[b])
            e[i, b] = cache[key] @ e[i, ~b]
    return e - e.mean(1, keepdims=True), too_many


def _process(args):
    """Load one subject and reduce it to trials, quality measures and averages."""
    files, sub, eeg = args
    warnings.filterwarnings("ignore")
    EEG = read_recording(files, sub)
    tr, info = trials(EEG), session_info(EEG)
    out = dict(sub=sub, info=info, shape=EEG.data.shape, srate=float(EEG.srate))
    out["events_tsv"] = read_tsv(files, f"{sub}/eeg/{sub}_task-math_events.tsv")
    out["trials"] = tr
    if not eeg:
        return out
    import mne
    from threadpoolctl import threadpool_limits
    mne.set_log_level("ERROR")
    with threadpool_limits(1):
        X = EEG.data[:129]
        del EEG.data
        # channels with zero variance in a segment, on the data as recorded: after the average reference a
        # dead channel carries the negative of the average and no longer looks flat. Cz, the recording
        # reference, is zero throughout and is left out.
        dead = np.zeros((len(tr), 129), bool)
        for i, s in enumerate(np.round(tr["sample"]).astype(int)):
            if s >= 100 and s + 500 <= X.shape[1]:
                dead[i, :128] = np.ptp(X[:128, s - 100:s + 500], axis=1) == 0
        # stretches between breaks in the recording, from the first that holds trials
        edges = [b for b in info["boundaries"] if b < tr["sample"].iloc[-1]] + [X.shape[1]]
        parts, where, offset = [], np.full(len(tr), -1), 0
        for a, b in zip(edges[:-1], edges[1:]):
            inside = tr["sample"].between(a + 100, b - 501)
            if not inside.any():
                continue
            x = X[:, a:b].astype("f8")
            x -= x.mean(1, keepdims=True)
            parts.append(mne.filter.filter_data(x, FS, 0.1, 57.0, copy=False).astype("f4"))
            where[inside] = np.round(tr["sample"][inside]).astype(int) - a + offset
            offset += b - a
        del X
        Y = np.concatenate(parts, 1)
        del parts
        Y -= Y.mean(0)                                             # common average, Cz included
        H = np.concatenate([mne.filter.filter_data(Y[i:i + 43].astype("f8"), FS, 1.0, None)[:, ::2].astype("f4")
                            for i in range(0, 129, 43)])
        bad, n_over = bad_channels(H)
        good = [i for i in range(129) if i not in bad]
        H = H[good]
        H -= H.mean(0)
        A, U, ic, eye_heart = artifact_components(H, good)
        del H
        ep = np.stack([Y[:, w - 100:w + 500] if w >= 100 else np.zeros((129, 600), "f4") for w in where])
        del Y
        ep = ep.astype("f8")
        ep[:, good] -= ep[:, good].mean(1, keepdims=True)
        inside, right = where >= 100, (tr.correct == 1).to_numpy()
        base = lambda e: e - e[:, :, :100].mean(2, keepdims=True)
        rest = np.ones(129, bool)
        rest[bad] = False

        def clean(which):
            g = ep.copy()
            if which.any():
                g[:, good] -= np.einsum("ck,nkt->nct", A[:, which], np.einsum("kc,nct->nkt", U[which], ep[:, good]))
            return g

        averages = {}
        for name, which in (("main", np.ones(len(U), bool)), ("eye and heart only", eye_heart),
                            ("no ica", np.zeros(len(U), bool))):
            g = clean(which)
            over = ((np.abs(g).max(2) > 100) | dead) & rest
            e, many = interpolate_segments(g, over, bad)
            keep = inside & ~many & (np.abs(e).max((1, 2)) <= 100)
            averages[name] = (base(e), keep & right)
            if name != "main":
                continue
            averages["all accepted"] = (base(e), keep)
            tr["accepted"], tr["n_interpolated"], tr["n_dead"] = keep, over.sum(1), (dead & rest).sum(1)
            # the threshold on every channel, with no interpolation inside a segment
            e, _ = interpolate_segments(g, np.zeros_like(over), bad)
            strict = inside & ~(dead & rest).any(1) & (np.abs(e).max((1, 2)) <= 100)
            tr["accepted_strict"] = strict
            averages["whole segment"] = (base(e), strict & right)
            averages["no rejection"] = (base(e), inside & right)
            # the threshold after the baseline correction
            g = base(g)
            e, many = interpolate_segments(g, ((np.abs(g).max(2) > 100) | dead) & rest, bad)
            tr["accepted_after_baseline"] = inside & ~many & (np.abs(e).max((1, 2)) <= 100)
            averages["after baseline"] = (base(e), tr["accepted_after_baseline"].to_numpy() & right)
        for name, (e, keep) in averages.items():
            for cond, cell in CONDITIONS.items():
                pick = keep & (tr.cell == cell).to_numpy()
                out[name, cond] = e[pick].mean(0).astype("f4") if pick.any() else np.full((129, 600), np.nan, "f4")
                out["n", name, cond] = int(pick.sum())
        # the main rule with the two-operator problems added: Op++ to addition, Op+- to subtraction
        e, keep = averages["main"]
        for cond, cell in CONDITIONS.items():
            pick = keep & tr.cell.isin([cell, cell + 2]).to_numpy()
            out["with two operators", cond] = e[pick].mean(0).astype("f4") if pick.any() else np.full((129, 600), np.nan, "f4")
            out["n", "with two operators", cond] = int(pick.sum())
        if sub in EXAMPLES:
            pick, ch = np.where(inside)[0][:60], [CHANNELS.index(c) for c in EXAMPLE_CHANNELS]
            out["example"] = dict(before=base(ep)[pick][:, ch].astype("f4"), after=base(clean(np.ones(len(U), bool)))[pick][:, ch].astype("f4"),
                                  trial=pick, accepted=tr["accepted"].to_numpy()[pick])
        count = (dead & rest).sum(0)
        out["quality"] = dict(dead={CHANNELS[i]: int(count[i]) for i in np.where(count)[0]}, bad=[CHANNELS[i] for i in bad], n_over=n_over, **ic)
    return out


def process_all(files, subs, eeg=True, workers=4):
    """Every subject, in parallel; each process peaks near 2.1 GB."""
    with ProcessPoolExecutor(workers, max_tasks_per_child=4) as pool:
        return {r["sub"]: r for r in pool.map(_process, [(files, s, eeg) for s in subs])}


# --- measures of the averages --------------------------------------------------

def erp_array(results, subs, rule, condition):
    """Subjects by channels by times, in microvolts."""
    return np.stack([results[s][rule, condition] for s in subs]).astype("f8")


def move_zero(results, rule, ms):
    """Adds the averages of `rule` with time zero moved `ms` later (an even number) and the baseline moved
    with it, as the rule "<rule> <ms> ms later". Times past the end of the segment are missing."""
    k, name = ms // 2, f"{rule} {ms} ms later"
    for r in results.values():
        for c in CONDITIONS:
            x = r[rule, c]
            y = np.full_like(x, np.nan)
            y[:, :600 - k] = x[:, k:] - x[:, k:k + 100].mean(1, keepdims=True)
            r[name, c] = y
    return name


def localizer_windows(results, subs, rule="main", share=0.5):
    """Reading W2: a window `share` (half) as wide as the printed range, centred on the peak that the average over
    conditions, subjects and the component's regions has inside the range, and kept inside it. The
    width is an assumption, as the paper gives no rule."""
    G = np.nanmean([erp_array(results, subs, rule, c) for c in CONDITIONS], (0, 1))
    out = {}
    for comp, (lo, hi, sign, rois) in COMPONENTS.items():
        w = np.mean([G[np.array(ROI[r]) - 1].mean(0) for r in rois], 0)
        inside = (TIMES >= lo) & (TIMES <= hi)
        peak = TIMES[inside][np.argmax(sign * w[inside])]
        half = (hi - lo) * share / 2
        centre = np.clip(peak, lo + half, hi - half)
        out[comp] = (centre - half, centre + half)
    return out


def observed_windows(results, subs, rule="main"):
    """Windows not bounded by the printed ranges: half as wide as each, centred on the local peak of the
    component's polarity (0 to 800 ms, collapsed average of its regions) nearest to the printed range's
    centre. Returns the windows and every local peak."""
    from scipy.ndimage import uniform_filter1d
    from scipy.signal import find_peaks
    G = np.nanmean([erp_array(results, subs, rule, c) for c in CONDITIONS], (0, 1))
    out, peaks = {}, {}
    for comp, (lo, hi, sign, rois) in COMPONENTS.items():
        w = uniform_filter1d(np.mean([G[np.array(ROI[r]) - 1].mean(0) for r in rois], 0), 11)   # 22 ms
        at = [i for i in find_peaks(sign * w, prominence=0.2)[0] if 0 <= TIMES[i] <= 800]
        peaks[comp] = [(float(TIMES[i]), round(float(w[i]), 2)) for i in at]
        centre = TIMES[min(at, key=lambda i: abs(TIMES[i] - (lo + hi) / 2))]
        out[comp] = (centre - (hi - lo) / 4, centre + (hi - lo) / 4)
    return out, peaks


def measures(X, component, roi, window=None):
    """Mean amplitude, latency per sensor then averaged (L1), latency of the region's average (L2)."""
    lo, hi, sign, _ = COMPONENTS[component]
    lo, hi = window or (lo, hi)
    inside = (TIMES >= lo) & (TIMES <= hi)
    R = X[:, np.array(ROI[roi]) - 1][:, :, inside]
    t = TIMES[inside]
    return dict(amplitude=R.mean((1, 2)), L1=t[(sign * R).argmax(2)].mean(1), L2=t[(sign * R.mean(1)).argmax(1)])


# --- statistics ------------------------------------------------------------------

def anova(y, weight, skill, covariate=None):
    """Two-way between-subject ANOVA, F(1, n - 4), with type III and type II sums of squares.

    Equals the between-subject part of the paper's design (the claims file, SHARED TEST). A covariate,
    not in the paper's design, is added to every model when given."""
    from scipy.stats import f as F
    y, a = np.asarray(y, float), np.where(np.asarray(weight) == "obese", 1.0, -1.0)
    b = np.where(np.asarray(skill) == "low", 1.0, -1.0)
    ok = np.isfinite(y)
    y, a, b = y[ok], a[ok], b[ok]
    one = np.ones(len(y))
    if covariate is not None:
        c = np.asarray(covariate, float)[ok]
        one = np.stack([one, c - c.mean()], 1)
    sse = lambda *c: np.sum((y - np.column_stack(c) @ np.linalg.lstsq(np.column_stack(c), y, rcond=None)[0]) ** 2)
    full, df = sse(one, a, b, a * b), len(y) - 4 - (covariate is not None)
    main = sse(one, a, b)
    out = dict(df=df)
    for name, three, two in (("weight", sse(one, b, a * b) - full, sse(one, b) - main),
                             ("skill", sse(one, a, a * b) - full, sse(one, a) - main),
                             ("interaction", main - full, main - full)):
        f3, f2 = three / (full / df), two / (full / df)
        out[name] = dict(F=f3, p=F.sf(f3, 1, df), p_type2=F.sf(f2, 1, df))
    return out


def tukey_weight(y, weight, skill, level):
    """Obese minus non-obese within a skill level: difference, p with two groups (reading a), and Tukey's
    p with all four groups (reading b)."""
    from scipy.stats import f_oneway, studentized_range
    y, weight, skill = map(np.asarray, (y, weight, skill))
    g = {(w, s): y[(weight == w) & (skill == s)] for w in ("obese", "non-obese") for s in ("low", "high")}
    o, n = g["obese", level], g["non-obese", level]
    df = sum(map(len, g.values())) - 4
    mse = sum(((v - v.mean()) ** 2).sum() for v in g.values()) / df
    q = abs(o.mean() - n.mean()) / np.sqrt(mse / 2 * (1 / len(o) + 1 / len(n)))
    return o.mean() - n.mean(), f_oneway(o, n).pvalue, studentized_range.sf(q, 4, df)


def fdr(p):
    from scipy.stats import false_discovery_control
    return false_discovery_control(np.asarray(p, float))


def erp_tests(results, people, rule="main", windows=None, covariate=None, flip=1):
    """Every ANOVA of the paper's ERP analysis: one row per condition, component, region, measure, effect.

    `flip=-1` reverses the polarity of the data."""
    rows = []
    subs = list(people.participant_id)
    for cond in CONDITIONS:
        X = flip * erp_array(results, subs, rule, cond)
        for comp, (_, _, _, rois) in COMPONENTS.items():
            for roi in rois:
                for meas, y in measures(X, comp, roi, windows and windows[comp]).items():
                    a = anova(y, people.weight, people.skill, covariate)
                    m = {f"{w} {s}".strip(): np.nanmean(y[((people.weight == w) & ((people.skill == s) | (s == ""))).to_numpy()])
                         for w in ("obese", "non-obese") for s in ("", "low", "high")}
                    for effect in ("weight", "skill", "interaction"):
                        rows.append(dict(condition=cond, component=comp, roi=roi, measure=meas, effect=effect,
                                         F=a[effect]["F"], p=a[effect]["p"], p_type2=a[effect]["p_type2"], **m))
    d = pd.DataFrame(rows)
    d["p_fdr_rois"] = d.groupby(["condition", "component", "measure", "effect"]).p.transform(fdr)
    used = d.measure != "L2"
    d.loc[used, "p_fdr_all"] = d[used].groupby("condition").p.transform(fdr)
    d.loc[~used, "p_fdr_all"] = d[d.measure != "L1"].groupby("condition").p.transform(fdr)
    return d


# --- sources ---------------------------------------------------------------------

def cortical_model(folder):
    """Lead field of the fsaverage template: 5 mm cortical voxels by 3 orientations, 129 sensors.

    Stands in for LORETA-KEY's head model (MNI template, 6239 cortical voxels of 5 mm; Source Analyses).
    The template, its boundary element model and its atlases come with MNE. A voxel's region is its
    label in the Desikan-Killiany atlas; its Brodmann area is that of the nearest vertex of the white
    surface in the PALS-B12 atlas. Positions are in fsaverage surface coordinates (close to MNI305), mm."""
    import mne
    import nibabel as nib
    from scipy.spatial import cKDTree
    from pathlib import Path
    fs = Path(mne.datasets.fetch_fsaverage(subjects_dir=folder, verbose="ERROR"))
    src = mne.read_source_spaces(fs / "bem" / "fsaverage-vol-5-src.fif", verbose=False)
    seg = nib.load(fs / "mri" / "aparc+aseg.mgz")
    data = np.asarray(seg.dataobj)
    to_vox = np.linalg.inv(seg.header.get_vox2ras_tkr())
    rr = src[0]["rr"] * 1000                                       # surface coordinates, mm
    ijk = np.round(rr @ to_vox[:3, :3].T + to_vox[:3, 3]).astype(int)
    ijk = np.clip(ijk, 0, 255)
    label = data[tuple(ijk.T)]
    keep = (src[0]["inuse"] > 0) & (label > 1000) & (label < 2036) & (label != 1004) & (label != 2004)
    src[0]["inuse"] = keep.astype(int)
    src[0]["vertno"], src[0]["nuse"] = np.where(keep)[0], int(keep.sum())
    info = mne.create_info(CHANNELS, FS, "eeg")
    info.set_montage("GSN-HydroCel-129")
    with info._unlock():
        info["custom_ref_applied"] = 0
    raw = mne.io.RawArray(np.zeros((129, 10)), info, verbose=False).set_eeg_reference(projection=True, verbose=False)
    fwd = mne.make_forward_solution(raw.info, fs / "bem" / "fsaverage-trans.fif", src,
                                    fs / "bem" / "fsaverage-5120-5120-5120-bem-sol.fif", meg=False,
                                    mindist=0, verbose="ERROR")
    vert = fwd["src"][0]["vertno"]
    names = {}
    for hemi, base in (("lh", 1000), ("rh", 2000)):
        ctab = nib.freesurfer.read_annot(fs / "label" / f"{hemi}.aparc.annot")[2]
        names.update({base + i: f"{hemi} {n.decode() if isinstance(n, bytes) else n}" for i, n in enumerate(ctab)})
    region = np.array([names[v] for v in label[vert]])
    brodmann = np.empty(len(vert), object)
    for hemi in ("lh", "rh"):
        xyz = nib.freesurfer.read_geometry(fs / "surf" / f"{hemi}.white")[0]
        lab, _, nm = nib.freesurfer.read_annot(fs / "label" / f"{hemi}.PALS_B12_Brodmann.annot")
        mine = np.char.startswith(region.astype(str), hemi)
        near = cKDTree(xyz).query(rr[vert][mine])[1]
        brodmann[mine] = [nm[i].decode() for i in lab[near]]
    return fwd["sol"]["data"].astype("f8"), region, brodmann.astype(str), rr[vert]


def sloreta(L, snr=3.0):
    """sLORETA (Pascual-Marqui 2002): returns f(V), the standardized current density amplitude per voxel
    of average-referenced potentials V (..., 129). The regularization, not given in the paper, is
    trace(K K') / (n - 1) / snr**2, with an SNR of 3, MNE's default for averages."""
    n = len(L)
    C = np.eye(n) - 1 / n
    K = C @ L
    K = K / np.sqrt(np.mean(K ** 2))
    M = K @ K.T
    T = K.T @ np.linalg.pinv(M + np.trace(M) / (n - 1) / snr ** 2 * C, rcond=1e-10)
    nv = K.shape[1] // 3
    R = np.einsum("vin,nvj->vij", T.reshape(nv, 3, n), K.reshape(n, nv, 3))
    val, vec = np.linalg.eigh((R + R.transpose(0, 2, 1)) / 2)
    white = np.einsum("vij,vj,vkj->vik", vec, val ** -0.5, vec)
    B = np.einsum("vij,vjn->vin", white, T.reshape(nv, 3, n)).reshape(3 * nv, n)

    def f(V):
        J = V @ C @ B.T
        return np.sqrt((J.reshape(*V.shape[:-1], nv, 3) ** 2).sum(-1))
    return f


def max_t(Y, first, seed, n_perm=5000):
    """Independent-groups t (first minus second) for every column of Y, and the permutation
    distribution of its largest absolute value. Subjects are rows."""
    from threadpoolctl import threadpool_limits
    Y = (Y - Y.mean(0)).astype("f4")
    n, n1 = len(Y), int(first.sum())
    n2 = n - n1
    ss = (Y ** 2).sum(0)
    rng = np.random.default_rng(seed)
    G = np.zeros((n_perm + 1, n), "f4")
    G[0] = first
    for i in range(1, n_perm + 1):
        G[i, rng.permutation(n)[:n1]] = 1

    def t_of(S):                                   # S is the sum of the first group; column means are 0
        d = S * (1 / n1 + 1 / n2)
        within = ss - S ** 2 * (1 / n1 + 1 / n2)
        return d / np.sqrt(within / (n - 2) * (1 / n1 + 1 / n2))
    t = t_of(G[0] @ Y)
    top = np.empty(n_perm)
    with threadpool_limits(4):
        for i in range(0, n_perm, 100):
            top[i:i + 100] = np.abs(t_of(G[i + 1:i + 101] @ Y)).max(1)
    return t, top


# --- checks ------------------------------------------------------------------------

def best_lag(results, subs, rule="no rejection", reach=50):
    """For each subject, the shift (ms) that best aligns its average, over both conditions and all
    channels, with the mean of the other subjects. Near 0 when events and EEG share a clock."""
    X = np.mean([erp_array(results, subs, rule, c) for c in CONDITIONS], 0)[:, :, 100:350]
    total, out = X.sum(0), []
    for x in X:
        g = (total - x) / (len(X) - 1)
        r = [np.corrcoef(x[:, reach + k:200 + k].ravel(),
                         g[:, reach:200].ravel())[0, 1] for k in range(-reach, reach + 1)]
        out.append((2 * (int(np.argmax(r)) - reach), max(r), r[reach]))
    return pd.DataFrame(out, columns=["lag_ms", "r_best", "r_zero"], index=subs)


def kmeans_groups(V, people, rt, seed):
    """k = 2 within each weight group, 100 random starts, the cluster with the shorter RT being "high"."""
    from sklearn.cluster import KMeans
    out = pd.Series("", index=people.index)
    for w in ("obese", "non-obese"):
        i = (people.weight == w).to_numpy()
        lab = KMeans(2, n_init=100, random_state=seed % 2 ** 32).fit(np.asarray(V)[i]).labels_
        fast = int(np.argmin([rt[i][lab == k].mean() for k in (0, 1)]))
        out[i] = np.where(lab == fast, "high", "low")
    return out
