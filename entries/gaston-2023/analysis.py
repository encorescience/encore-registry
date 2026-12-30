"""The analysis of one participant, and the tests over participants, for the notebooks of this entry.

`prepare_words` and `prepare_audiobook` take a recording from the archive to a source operator and cleaned sensor data
(run in worker processes); `fit_words` and `fit_audiobook` fit the models (Methods, mTRF analysis).
"""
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
    """Filtered data and empty-room noise at 100 Hz with artifact components removed, as arrays with their info."""
    data = meg.at_100hz(raw, 20)
    noise = meg.read_fif(noise_path, dataset)
    keep = [c for c in data.ch_names if c in noise.ch_names]
    if ica is not None:
        keep = [c for c in ica.ch_names if c in keep]
        if len(keep) < len(ica.ch_names):
            keep = [c for c in data.ch_names if c in noise.ch_names]
    noise.pick(keep).filter(1, 40)
    noise = meg.at_100hz(noise, 20)
    data = data.pick(keep)
    noise = mne.io.RawArray(noise.get_data(), data.info)
    out = [(data.copy(), noise.copy())]
    if ica is not None and len(exclude):
        for r in (data, noise):
            remove(r, ica, exclude)
    return out + [(data, noise)]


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
    with_all, cleaned = _sensor(raw, room, meg.WORDS, ica, ex)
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
    _, cleaned = _sensor(raw, room, A, ica, ex)
    del raw
    trans = mne.read_trans(meg.temporary(f"derivatives/mne/sub-{s}/meg/sub-{s}_trans.fif", A, TMP, f"{s}-trans.fif"))
    cfg = [k for k in meg.files(A) if k.startswith(f"derivatives/freesurfer/sub-{s}/") and k.endswith(".cfg")][0]
    scale = meg.scaling(cfg, A)
    K = T.operator(cleaned[0].info, T.forward(cleaned[0].info, scale, trans), cleaned[1])
    names = [str(x).removesuffix(".0") for x in on.stimulus]
    return {"subject": s, "segments": names, "onsets": on.onset.values, "flat": flat, "excluded": ex, "scale": scale,
            "n_channels": len(cleaned[0].ch_names), "shared": len(set(ica.ch_names) & set(cleaned[0].ch_names)),
            "K": K, "data": cleaned[0].get_data().astype(np.float32), "room": room,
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


def fit_words(p, X, T, exact_only=False):
    """All models of one participant. Keys: (reading, model, solver)."""
    roi = np.flatnonzero(T.rois["stg+hg"])
    D = trf.Design([X[:20]] if exact_only else [X], 5)
    K, x = p["ica"]
    Y, scale = D.place(K[roi] if exact_only else K, [x])
    F = trf.Fit(D, Y, np.arange(len(roi)) if exact_only else roi)
    full = LINEAR + [W, P, S, H]
    out = {}
    for name, rows in (("full", full), ("-S", without(full, S)), ("-H", without(full, H))):
        out["main", name, "l1"] = F.model(rows, "l1", keep_h=[S] if name == "full" else ())
        out["main", name, "l1"]["steps"] = float(np.mean(F.steps))
    if exact_only:
        return out
    readings = {"main": full, "power": POWER + [W, P, S, H], "stress": LINEAR + [W, P, S_STRESS, H_STRESS]}
    for r, rows in readings.items():
        for name, drop in (("full", ()), ("-S", (S, S_STRESS)), ("-H", (H, H_STRESS))):
            out[r, name, "l2"] = F.model(without(rows, *drop), keep_h=[S] if (r, name) == ("main", "full") else ())
    out["main", "first", "l2"] = F.model(LINEAR + [W, P] + FIRST)
    for k, extra in SYLL.items():
        rows = LINEAR + [W, P] + extra
        out["syll " + k, "full", "l2"] = F.model(rows, sources=roi)
        for name, d in zip(("-S mono", "-S multi", "-H mono", "-H multi"), extra):
            out["syll " + k, name, "l2"] = F.model(without(rows, d), sources=roi)
    out["main", "full", "l2"]["scale"] = scale
    del F, Y
    # the clock of the stimuli against that of the recording: the same model with the predictors moved by 60 s
    D = trf.Design([np.roll(X[:20], 6000, 1)], 5)
    out["moved", "full", "l2"] = trf.Fit(D, D.place(K[roi], [x])[0]).model(full)
    D = trf.Design([X[:20]], 5)
    K, x = p["no ica"]
    Y, _ = D.place(K[roi], [x])
    F = trf.Fit(D, Y)
    for name, rows in (("full", full), ("-S", without(full, S)), ("-H", without(full, H))):
        out["no ica", name, "l2"] = F.model(rows)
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


def fit_audiobook(p, X, T):
    """Models of one listener: all segments with four partitions, and segments 5 and 6 with five."""
    roi = np.flatnonzero(T.rois["stg+hg"])
    K, x = p["K"], p["data"]
    out = {}
    full = LINEAR + [W, P, S, H]
    models = (("full", ()), ("-S", (S, S_STRESS)), ("-H", (H, H_STRESS)))
    readings = {"main": full, "power": POWER + [W, P, S, H], "stress": LINEAR + [W, P, S_STRESS, H_STRESS]}
    for part, names, n_parts in (("all", p["segments"], 4), ("matched", ["5", "6"], 5)):
        xs, ys = [], []
        for k in names:
            a = int(round(p["onsets"][p["segments"].index(k)] * 100))
            xs.append(X[k])
            ys.append(x[:, a:a + X[k].shape[1]])
        D = trf.Design(xs, n_parts)
        Y, _ = D.place(K if part == "all" else K[roi], ys)
        F = trf.Fit(D, Y, roi if part == "all" else np.arange(len(roi)))
        for name, drop in models:
            out[part, "main", name, "l1"] = F.model(without(full, *drop), "l1")
            out[part, "main", name, "l1"]["steps"] = float(np.mean(F.steps))
            for r, rows in readings.items():
                # stress kept: region of interest only
                out[part, r, name, "l2"] = F.model(without(rows, *drop),
                                                   sources=roi if (part, r) == ("all", "stress") else None)
        del F, Y
    return out


# --- over participants ----------------------------------------------------------------------------------------

METRICS = {"det_l1": "l1 norm", "det_l2": "squares"}      # D5 (a), (b)


def gain(results, model, key="main", solver="l2", metric="det_l1", part=None):
    """Participants x sources: the metric of the full model minus that of the model without a predictor."""
    k = (part,) if part else ()
    return np.array([r[k + (key, "full", solver)][metric] - r[k + (key, model, solver)][metric]
                     for r in results.values()])


def roi_values(results, T, model, key="main", solver="l1", metric="det_l1", label="stg", part=None, hemi=None):
    """The gain averaged over the region of interest, per hemisphere and then over the two (or in one hemisphere)."""
    g = gain(results, model, key, solver, metric, part)
    inside, hem = T.rois[label], T.hemi
    if g.shape[1] == T.rois["stg+hg"].sum():      # fitted in the larger region only
        inside, hem = inside[T.rois["stg+hg"]], hem[T.rois["stg+hg"]]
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
