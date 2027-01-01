"""The analysis of one participant, and the tests over participants, for the notebooks of this entry.

`prepare_words` and `prepare_audiobook` take a recording from the archive to a source operator and cleaned sensor data
(run in worker processes). The models (Methods, mTRF analysis) are fitted by `fit_words` and `fit_audiobook` (maps, squared
error), `fit_response` (the TRF of surprisal, l1 error), and `words_roi`, `words_variants` and `audiobook_roi` (region of
interest, both errors).
"""
import hashlib
import json
import multiprocessing
import zlib
from concurrent.futures import ProcessPoolExecutor

import mne
import numpy as np
from threadpoolctl import threadpool_limits

import meg
import stimuli as st
import trf

KEY = "gaston-2023"
SPAWN = multiprocessing.get_context("spawn")     # the fits use OpenMP threads, which do not survive a fork
SUBJECTS = [f"{i:03}" for i in range(1, 19)]
LISTENERS = [f"{i:02}" for i in range(1, 13)]
SEGMENTS = [str(i) for i in range(1, 12)]

# rows of the design of the single words
LINEAR, POWER = list(range(16)), list(range(20, 36))
W, P, S, H = st.WORD, st.PHONEME, st.SURPRISAL, st.ENTROPY
S_STRESS, H_STRESS = 36, 37
FIRST = [38, 39, 40, 41]                   # surprisal first, later; entropy first, later
SYLL = {"a": [42, 43, 44, 45], "b": [46, 47, 48, 49]}   # surprisal mono, multi; entropy mono, multi


def seed_of(claim, k=0):
    return zlib.crc32(f"{KEY}/{claim}".encode()) + k


def _sensor(raw, noise_path, dataset, ica=None, exclude=()):
    """Filtered data and empty-room noise at 100 Hz with artifact components removed, as arrays with their info: before
    and after the removal, and after it with temporal signal space separation applied to the noise too (a check)."""
    data = meg.at_100hz(raw, 20)
    noise = meg.read_fif(noise_path, dataset)
    keep = [c for c in data.ch_names if c in noise.ch_names]
    if ica is not None:
        keep = [c for c in ica.ch_names if c in keep]
        if len(keep) < len(ica.ch_names):
            keep = [c for c in data.ch_names if c in noise.ch_names]
    noise.pick(keep)
    data = data.pick(keep)
    info = data.info.copy()
    with info._unlock():
        info["sfreq"], info["proc_history"] = noise.info["sfreq"], []
    separated = mne.preprocessing.maxwell_filter(mne.io.RawArray(noise.get_data(), info), st_duration=10.0,
                                                 st_correlation=0.9, st_only=True, ignore_ref=True)
    noise, separated = (mne.io.RawArray(meg.at_100hz(r.filter(1, 40), 20).get_data(), data.info)
                        for r in (noise, separated))
    before = (data.copy(), noise.copy())
    if ica is not None and len(exclude):
        for r in (data, noise, separated):
            remove(r, ica, exclude)
    return before, (data, noise), separated


def _noise_check(T, info, fwd, K, separated, x):
    """Correlation of the source time courses with those from noise that also had temporal signal space separation, over
    100 s: median and lowest over the sources of the region of interest."""
    a, b = K @ x[:, 2000:12000], T.operator(info, fwd, separated) @ x[:, 2000:12000]
    a, b = (v - v.mean(1, keepdims=True) for v in (a, b))
    r = (a * b).sum(1) / np.sqrt((a ** 2).sum(1) * (b ** 2).sum(1))
    r = r[T.rois["stg+hg"]]
    return float(np.median(r)), float(r.min())


def _checksum(*arrays):
    """Of the prepared data, to show that the notebooks, and two runs, fit the same numbers."""
    return hashlib.md5(b"".join(np.ascontiguousarray(a).tobytes() for a in arrays)).hexdigest()[:8]


def remove(raw, ica, exclude):
    """Subtract components: x - A[:, excluded] U[excluded] x, on the channels both have."""
    n = ica.n_components_
    pre = ica.pre_whitener_
    U = ica.unmixing_matrix_ @ ica.pca_components_[:n] / pre.T
    A = pre * (ica.pca_components_[:n].T @ ica.mixing_matrix_)
    i = [ica.ch_names.index(c) for c in raw.ch_names if c in ica.ch_names]
    j = [raw.ch_names.index(ica.ch_names[k]) for k in i]
    raw._data[j] -= A[np.ix_(i, exclude)] @ (U[np.ix_(exclude, i)] @ raw._data[j])


def _start(directory):
    global T, TMP, LIMIT
    LIMIT = threadpool_limits(1)      # the fits in the main process use the other threads
    TMP = directory
    T = meg.Template(directory)


def prepare_words(s):
    base = f"sub-{s}/meg/sub-{s}_task-words"
    ev = meg.read_tsv(base + "_events.tsv")
    words = ev[ev.trial_type == "word"]
    raw, flat = meg.clean(meg.read_fif(base + "_meg.fif"))
    raw100 = meg.at_100hz(raw)
    ica = meg.fit_ica(raw100, seed_of("fig3a-surprisal-improves-model") % 2 ** 32)
    f = meg.ica_features(ica, raw100)
    ex = meg.artifact_components(f)
    room = json.loads(meg.read_text(base + "_meg.json"))["AssociatedEmptyRoom"]
    with_all, cleaned, separated = _sensor(raw, room, meg.WORDS, ica, ex)
    S = ica.get_sources(raw100, start=6000, stop=8000).get_data()[ex]      # 20 s, one minute into the recording
    pos = np.array([c["loc"][:3] for c in ica.info["chs"]])
    trans = mne.read_trans(meg.temporary(f"derivatives/mne/sub-{s}/meg/sub-{s}_trans.fif", meg.WORDS, TMP,
                                         f"{s}-trans.fif"))
    scale = meg.scaling(f"derivatives/freesurfer/sub-{s}/MRI scaling parameters.cfg")
    fwd = T.forward(cleaned[0].info, scale, trans)
    # "cropped it from 1 s before the first word to 2 s after the last word"
    a = int(round((words.onset.iloc[0] - 1) * 100))
    n = int(round((words.onset.iloc[-1] + 2) * 100)) - a
    out = {"subject": s, "words": words, "a": a, "n": n, "flat": flat, "excluded": ex, "features": f.loc[ex],
           "n_channels": len(cleaned[0].ch_names), "scale": scale, "room": room,
           "trace": with_all[0]._data[0, a:a + 60000].astype(np.float32)}
    for name, (d, e) in (("ica", cleaned), ("no ica", with_all)):
        out[name] = (T.operator(d.info, fwd, e), d.get_data(start=a, stop=a + n).astype(np.float32))
    out["noise"] = _noise_check(T, cleaned[0].info, fwd, *out["ica"][:1], separated, out["ica"][1])
    out["checksum"] = _checksum(*out["ica"])
    out["components"] = dict(maps=ica.get_components()[:, ex], pos=pos, course=S)
    return out


def prepare_audiobook(s):
    A = meg.AUDIOBOOK
    base = f"sub-{s}/meg/sub-{s}_task-Appleseed"
    ev = meg.read_tsv(base + "_events.tsv", A)
    on = ev[ev.trial_type == "onset"]
    parts = [meg.read_fif(f"{base}_split-0{i}_meg.fif", A) for i in (1, 2)]
    raw = mne.io.RawArray(np.concatenate([p._data for p in parts], 1), parts[0].info)
    del parts
    raw, flat = meg.clean(raw)
    ica = mne.preprocessing.read_ica(meg.temporary(f"derivatives/mne/sub-{s}/meg/sub-{s}_desc-ica_ica.fif", A, TMP,
                                                   f"{s}-ica.fif"))
    ex = [int(i) for i in ica.exclude]
    room = json.loads(meg.read_text(base + "_meg.json", A))["AssociatedEmptyRoom"]
    _, cleaned, separated = _sensor(raw, room, A, ica, ex)
    del raw
    trans = mne.read_trans(meg.temporary(f"derivatives/mne/sub-{s}/meg/sub-{s}_trans.fif", A, TMP, f"{s}-trans.fif"))
    cfg = [k for k in meg.files(A) if k.startswith(f"derivatives/freesurfer/sub-{s}/") and k.endswith(".cfg")][0]
    scale = meg.scaling(cfg, A)
    fwd = T.forward(cleaned[0].info, scale, trans)
    K = T.operator(cleaned[0].info, fwd, cleaned[1])
    x = cleaned[0].get_data().astype(np.float32)
    names = [str(x).removesuffix(".0") for x in on.stimulus]
    return {"subject": s, "segments": names, "onsets": on.onset.values, "flat": flat, "excluded": ex, "scale": scale,
            "n_channels": len(cleaned[0].ch_names), "shared": len(set(ica.ch_names) & set(cleaned[0].ch_names)),
            "K": K, "data": x, "checksum": _checksum(K, x), "room": room, "noise": _noise_check(T, cleaned[0].info, fwd, K, separated, x),
            "trace": cleaned[0]._data[0, 1000:61000].astype(np.float32)}


def stream(function, subjects, directory, workers):
    """Results of `function` for each subject, in order, computed ahead by worker processes, never more than
    `workers` waiting."""
    with ProcessPoolExecutor(workers, mp_context=SPAWN, initializer=_start, initargs=(str(directory),)) as ex:
        waiting = []
        for s in subjects:
            waiting.append(ex.submit(function, s))
            if len(waiting) > workers:
                yield waiting.pop(0).result()
        while waiting:
            yield waiting.pop(0).result()


def word_design(p, ac, align, cohorts, cohorts_stress, mono):
    """All predictor rows of the single words. `mono` gives for each reading of the syllable count the set of
    monosyllabic words."""
    t0, on, ws = p["a"] / 100, p["words"].onset.values, list(p["words"].word)
    lin = st.assemble(p["n"], t0, on, ws, ac, align, cohorts, "linear")
    pow_ = st.assemble(p["n"], t0, on, ws, ac, align, cohorts, "power")
    stress = st.assemble(p["n"], t0, on, ws, ac, align, cohorts_stress, "linear")
    rows = [lin, pow_[:16], stress[[S, H]]]
    first = np.zeros(p["n"], bool)
    first[np.round((on - t0) * 100).astype(int)] = True
    rows.append(np.array([lin[S] * first, lin[S] * ~first, lin[H] * first, lin[H] * ~first]))
    edges = np.append(np.round((on - t0) * 100).astype(int), p["n"])
    for k in ("a", "b"):
        m = np.zeros(p["n"], bool)
        for i, w in enumerate(ws):
            if w in mono[k]:
                m[edges[i]:edges[i + 1]] = True
        rows.append(np.array([lin[S] * m, lin[S] * ~m, lin[H] * m, lin[H] * ~m]))
    return np.concatenate(rows)


def without(rows, *drop):
    return [r for r in rows if r not in drop]


FULL = LINEAR + [W, P, S, H]
READINGS = {"main": FULL, "power": POWER + [W, P, S, H], "stress": LINEAR + [W, P, S_STRESS, H_STRESS]}   # D3, D4
MODELS = (("full", ()), ("-S", (S, S_STRESS)), ("-H", (H, H_STRESS)))


def fit_words(p, X, T):
    """Models of one participant at all sources, squared error. Keys: (reading, model, solver)."""
    roi = np.flatnonzero(T.rois["stg+hg"])
    K, x = p["ica"]
    out = {}
    for keys, use in ((("main", "stress"), LINEAR + [W, P, S, H, S_STRESS, H_STRESS] + FIRST), (("power",), POWER + [W, P, S, H])):
        D = trf.Design([X[use]], 5)
        Y, scale = D.place(K, [x])
        F = trf.Fit(D, Y)
        at = lambda rows: [use.index(i) for i in rows]
        for r in keys:
            for name, drop in MODELS:
                out[r, name, "l2"] = F.model(at(without(READINGS[r], *drop)), keep_h=at([S]) if (r, name) == ("main", "full") else ())
        if "main" in keys:
            out["main", "full", "l2"]["scale"] = scale
            out["main", "first", "l2"] = F.model(at(LINEAR + [W, P] + FIRST))
        del F, Y
    # the clock of the stimuli against that of the recording: the same model with the predictors moved by 60 s
    D = trf.Design([np.roll(X[:20], 6000, 1)], 5)
    out["moved", "full", "l2"] = trf.Fit(D, D.place(K[roi], [x])[0]).model(FULL)
    return out


def fit_response(p, X, T, sources):
    """The full model on the l1 error at the given sources, with the TRF of surprisal."""
    D = trf.Design([X[:20]], 5)
    K, x = p["ica"]
    Y, scale = D.place(K[sources], [x])
    return trf.Fit(D, Y, np.arange(len(sources)), l2=False).model(FULL, "l1", keep_h=[S]) | {"src": sources, "scale": scale}


def _roi_models(xs, n_parts, K, ys, T, l1):
    """The models of each reading (D3, D4) in the region of interest: squared error at all its sources, and for
    the readings `l1` also the l1 error, at the sources of the coarser grid."""
    roi = np.flatnonzero(T.rois["stg+hg"])
    coarse = np.flatnonzero(T.coarse[roi])
    out = {}
    for keys, use in ((("main", "stress"), LINEAR + [W, P, S, H, S_STRESS, H_STRESS]), (("power",), POWER + [W, P, S, H])):
        D = trf.Design([x[use] for x in xs], n_parts)
        F = trf.Fit(D, D.place(K[roi], ys)[0], coarse if "main" in keys else ())
        for r in keys:
            models = [[use.index(i) for i in without(READINGS[r], *drop)] for _, drop in MODELS]
            for (name, _), rows in zip(MODELS, models):
                out[r, name, "l2"] = F.model(rows) | {"src": roi}
            if r in l1:
                for (name, _), o in zip(MODELS, F.models_l1(models)):
                    out[r, name, "l1"] = o | {"src": roi[coarse]}
    return out


def words_roi(p, X, T):
    """Models of one participant in the region of interest."""
    K, x = p["ica"]
    return _roi_models([X[:38]], 5, K, [x], T, ("main", "stress"))


def words_variants(p, X, unsaturated, T):
    """Further models in the region of interest. With separate predictors for monosyllabic and longer words: squared error
    at all its sources for both readings of the syllable count, l1 error at the sources of the coarser grid for (a). On the
    squared error, the models of the main reading, with edge detection without saturation (predictors `unsaturated`) and
    with the data without ICA."""
    roi = np.flatnonzero(T.rois["stg+hg"])
    coarse = np.flatnonzero(T.coarse[roi])
    use = LINEAR + [W, P] + SYLL["a"] + SYLL["b"]
    K, x = p["ica"]
    D = trf.Design([X[use]], 5)
    F = trf.Fit(D, D.place(K[roi], [x])[0], coarse)
    names = ("full", "-S mono", "-S multi", "-H mono", "-H multi")
    out = {}
    for k, extra in SYLL.items():
        models = [[use.index(i) for i in without(LINEAR + [W, P] + extra, d)] for d in [None] + extra]
        for name, rows in zip(names, models):
            out["syll " + k, name, "l2"] = F.model(rows) | {"src": roi}
        if k == "a":
            for name, o in zip(names, F.models_l1(models)):
                out["syll a", name, "l1"] = o | {"src": roi[coarse]}
    for r, x20, (K, x) in (("main", X[:20], p["ica"]), ("C = 0", unsaturated, p["ica"]), ("no ica", X[:20], p["no ica"])):
        D = trf.Design([x20], 5)
        F = trf.Fit(D, D.place(K[roi], [x])[0])
        for name, drop in MODELS:
            out[r, name, "l2"] = F.model(without(FULL, *drop)) | {"src": roi}
    return out


def segment(p, k, n, extra=0):
    """The recording from the start trigger of a segment, for n samples and some more."""
    a = int(round(p["onsets"][p["segments"].index(k)] * 100))
    return p["data"][:, a:a + n + extra]


def fit_audiobook(p, X, T):
    """Models of one listener at all sources, squared error, all segments with four partitions."""
    D = trf.Design([X[k] for k in p["segments"]], 4)
    F = trf.Fit(D, D.place(p["K"], [segment(p, k, X[k].shape[1]) for k in p["segments"]])[0])
    roi = np.flatnonzero(T.rois["stg+hg"])
    out = {}
    for r, rows in READINGS.items():
        for name, drop in MODELS:       # stress kept: region of interest only
            out["all", r, name, "l2"] = (F.model(without(rows, *drop), sources=roi) | {"src": roi} if r == "stress"
                                         else F.model(without(rows, *drop)))
    return out


def audiobook_roi(p, X, T):
    """Models of one listener in the region of interest: all segments with four partitions, and segments 5 and 6 with
    five."""
    out = {}
    for part, names, n_parts in (("all", p["segments"], 4), ("matched", ["5", "6"], 5)):
        o = _roi_models([X[k] for k in names], n_parts, p["K"], [segment(p, k, X[k].shape[1]) for k in names], T, ("main",))
        out.update({(part,) + k: v for k, v in o.items()})
    return out


def segment_shifts(p, X, T, test=("5", "6", "7"), window=3000):
    """Where in time the responses to a segment fit the speech best. The full model is fitted on the other segments (region
    of interest, squared error), its prediction for each 30 s of the tested segments is compared with the recording moved by
    -600 to 1980 ms. Returns for each segment the best shift (ms), its correlation and the correlation without a shift."""
    src = np.flatnonzero(T.rois["stg+hg"])
    src = src[T.coarse[src]]
    train = [k for k in p["segments"] if k not in test]
    D = trf.Design([X[k][:20] for k in train], 4)
    Y, _ = D.place(p["K"][src], [segment(p, k, X[k].shape[1]) for k in train])
    h = trf.basis(trf.Fit(D, Y).model(FULL, keep_h=FULL)["h"])
    out = {}
    for k in test:
        x = (X[k][:20] - D.mean[:, None]) / D.scale[:, None]
        q = sum(h[:, i, j][:, None] * np.roll(x[i], trf.LAG0 + j) for i in range(20) for j in range(trf.N_LAGS))
        y = p["K"][src] @ segment(p, k, x.shape[1], 300)
        rows = []
        for a in range(0, x.shape[1] - window // 2, window):
            b = min(a + window, x.shape[1])
            shifts = np.arange(-60 if a else 0, 200, 2)
            u = q[:, a:b] - q[:, a:b].mean(1, keepdims=True)
            r = []
            for d in shifts:
                v = y[:, a + d:b + d]
                v = v - v.mean(1, keepdims=True)
                r.append(((u * v).sum(1) / np.sqrt((u ** 2).sum(1) * (v ** 2).sum(1))).mean())
            r = np.array(r)
            rows.append((int(10 * shifts[r.argmax()]), float(r.max()), float(r[shifts == 0][0])))
        out[k] = rows
    return out


def words_stimuli():
    """Everything of the stimuli that does not depend on the participant."""
    items, probes = st.tables()
    words = list(items.Item)
    align = st.alignments(words)
    freq, cmu = st.lexicon_sources()
    extra = [(w, [q[2] for q in align[w]]) for w in words]
    coh, coh_s = (st.Cohorts(freq, cmu, extra, strip) for strip in (True, False))
    vowels = {w: {sum(x[-1].isdigit() for x in q.split()) for q in cmu.get(w.upper(), ())} for w in words}
    mono = {"a": set(items.Item[items.NumSylls == 1]), "b": {w for w in words if 1 in vowels[w]}}
    return dict(items=items, probes=probes, words=words, align=align, freq=freq, cmu=cmu, coh=coh, coh_s=coh_s,
                mono=mono)


def audiobook_stimuli(freq, cmu, workers=3):
    """Predictors of each segment: rows as for the single words, then the power scale and the values with stress kept."""
    names = SEGMENTS + ["11b"]
    grids = {k: st.audiobook_grid(k) for k in names}
    extra = [(w, [q[1] for q in ph]) for k in names for w, ph in grids[k][0]]
    coh, coh_s = (st.Cohorts(freq, cmu, extra, strip) for strip in (True, False))
    X, info = {}, {}
    with ProcessPoolExecutor(workers, mp_context=SPAWN) as ex:
        for k, i, ac in ex.map(st.audiobook_acoustics, names):
            a, b = ac["linear"], ac["power"]
            n = a.shape[1]
            X[k] = np.concatenate([a, st.audiobook_rows(grids[k][0], n, coh), b,
                                   st.audiobook_rows(grids[k][0], n, coh_s)[2:]])
            info[k] = i
    return dict(X=X, info=info, grids=grids, coh=coh, coh_s=coh_s)


# --- over participants ----------------------------------------------------------------------------------------

METRICS = {"det_l1": "l1 norm", "det_l2": "squares"}      # D5 (a), (b)


def gain(results, model, key="main", solver="l2", metric="det_l1", part=None):
    """Participants x sources: the metric of the full model minus that of the model without a predictor."""
    k = (part,) if part else ()
    return np.array([r[k + (key, "full", solver)][metric] - r[k + (key, model, solver)][metric]
                     for r in results.values()])


def roi_values(results, T, model, key="main", solver="l1", metric="det_l1", label="stg", part=None, hemi=None,
               coarse=False):
    """The gain averaged over the region of interest, per hemisphere and then over the two (or in one hemisphere). The l1
    fits are at the sources of the coarser grid; `coarse` limits the others to the same sources."""
    g = gain(results, model, key, solver, metric, part)
    k = (part,) if part else ()
    src = next(iter(results.values()))[k + (key, "full", solver)].get("src", np.arange(len(T.used)))
    inside, hem = T.rois[label][src] & (T.coarse[src] | (not coarse)), T.hemi[src]
    both = [g[:, inside & (hem == h)].mean(1) for h in (0, 1)]
    return both[hemi] if hemi is not None else (both[0] + both[1]) / 2


def cohen_d(x):
    return x.mean() / x.std(ddof=1)


def mirrored(T):
    """For each source, the nearest source of the other hemisphere on FreeSurfer's left-right registered spheres."""
    pts = [mne.read_surface(f"{T.dir}/fsaverage/surf/{h}.sphere.left_right")[0][T.verts[i]]
           for i, h in enumerate(("lh", "rh"))]
    pts = [p / np.linalg.norm(p, axis=1, keepdims=True) for p in pts]
    pts = np.concatenate(pts)[T.used]
    out = np.empty(len(pts), int)
    for h in (0, 1):
        a, b = np.flatnonzero(T.hemi == h), np.flatnonzero(T.hemi == 1 - h)
        out[a] = b[(pts[a] @ pts[b].T).argmax(1)]
    return out


def symmetric(mask, T):
    """"A mirror-symmetric region": sources significant in either hemisphere, in both."""
    other = mirrored(T)
    return mask | mask[other]


def two_peaks(y, times):
    """The two local maxima separated by the deepest trough (the pair with the largest smaller height above the lowest
    value between them), within 0 to 1000 ms; for each, its time, and the interval above half its height over the trough."""
    ok = np.flatnonzero((times >= 0) & (times < 1000))
    top = [i for i in ok[1:-1] if y[i] >= y[i - 1] and y[i] > y[i + 1]]
    pairs = [(min(y[i], y[j]) - y[i:j + 1].min(), i, j) for a, i in enumerate(top) for j in top[a + 1:]]
    _, i, j = max(pairs)
    k = i + y[i:j + 1].argmin()
    out = []
    for p, lo, hi in ((i, ok[0], k), (j, k, ok[-1])):
        half = y[k] + (y[p] - y[k]) / 2
        a = b = p
        while a > lo and y[a - 1] >= half:
            a -= 1
        while b < hi and y[b + 1] >= half:
            b += 1
        out.append({"peak": times[p], "half": (times[a], times[b]), "mid": (times[a] + times[b]) / 2})
    return out, times[k]


def principal(h, T, region, hemi, centre=True):
    """First principal component of the TRFs (sources x lags) of a hemisphere's part of the region: weights and time
    course, with the sign that points the mean current vector up."""
    i = np.flatnonzero(region & (T.hemi == hemi))
    M = h[i] - (h[i].mean(1, keepdims=True) if centre else 0)
    u, s, v = np.linalg.svd(M, full_matrices=False)
    w, tc = u[:, 0], v[0] * s[0]
    vec = (w[:, None] * T.nn[i]).mean(0)
    sign = 1 if vec[2] >= 0 else -1
    return i, w * sign, tc * sign, vec * sign, s[0] ** 2 / (s ** 2).sum()
