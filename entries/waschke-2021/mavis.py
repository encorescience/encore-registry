"""Loading and preprocessing for OPENNEURO:ds004010 (MAVIS), snapshot 1.0.0, and the files its authors put on OSF.

Everything is read into memory; nothing is written to disk.

Where the parameters come from. "Methods" is the paper's section "EEG recording and pre-processing"
unless another is named; "main script" is MAVIS_reproduce_EEG_tracking_results.m (OSF xf8rk);
"claims file" is claims/waschke-2021.yaml, opening comment.

- Average reference; 0.05 to 100 Hz acausal FIR filter, order 207; epochs -1 to 5 s from noise onset;
  baseline 1 s before onset: Methods.
- Decimation from 1000 to 500 Hz after the 100 Hz filter: a standard choice that cannot change a result
  (every measure lies below 100 Hz); it halves the memory.
- Rejected trials: the authors' own list, MAVIS_deleted_trials.mat (OSF asv7p), as the claims file prefers.
- Rejected independent components: ASSUMPTION. The Methods chose them by eye ("Components were rejected
  based on power spectra, time-series, topography and dipole fit") and no list is deposited. ICLabel, the
  classifier distributed with EEGLAB, is used on an extended infomax decomposition; components labelled eye,
  heart, muscle or channel noise with a probability of 0.9 or more are removed (0.9 is EEGLAB's default for
  flagging eye and muscle components; the classes are those of the Methods: "heartbeat, movement, eye
  blinks or saccades and channel noise"). The variant without any removal is computed beside it.
- Scalp current density: FieldTrip's default spherical spline (ft_scalpcurrentdensity.m and splint.m,
  release 20200409, which the main script names): order 4, 14 Legendre terms for 64 electrodes, lambda
  1e-5, conductivity 0.33. The dataset has no electrode positions; its eeg.json names EasyCap as the maker of
  the cap, and that maker's spherical positions (mne's "easycap-M1") are used. The current
  density is computed for a sphere of radius 1; its unit bears only on the alpha power that the script
  substitutes in linear units. `model.Study` scales that power to positions in millimetres, the unit
  FieldTrip assumes ("trying to correct the units, assuming uV and mm", ft_scalpcurrentdensity.m).
- Spectra: Welch with the defaults of MATLAB's pwelch, which the Methods name (Hamming window, eight segments
  with 50% overlap, no detrending), evaluated on the stated frequency grid, on the trial with a mirrored copy
  on each side, from 600 ms after noise onset to target onset (Methods). The Methods give no window length;
  the claims file asks for "MATLAB's default Hamming window and 50% overlap". The variant "fixed" uses a window
  of one over the resolution (2 s), shortened to the padded trial where that is shorter.
- End of the analysed window: the first scheduled target time of either modality, catch trials included, from
  the authors' behaviour files (OSF asv7p, fields tone_wait and vis_wait). The dataset's own target events hold
  this schedule rounded to whole seconds (notebook, finding-target-times), so they cannot be used. The
  Methods say only "between 600 ms after noise stimulus onset and the appearance of a target sound" and
  "Trials during which the target appeared within 500 ms after trial start were excluded (1.5% +- 0.3% of
  trials)". Counting 500 ms from the start of the window (0.6 s) and taking the first time of either modality
  leaves out 1.47 +- 0.29% and matches the 9940 observations of Supplementary files 1 and 2; the notebook
  prints the count under every other reading. VARIANTS: the attended modality's time alone ("attended"), and
  the dataset's rounded event of the attended modality ("events").
"""

import hashlib
import io
import os
import struct
import warnings
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy.signal import firwin, oaconvolve, welch

DATASET, TAG = "ds004010", "1.0.0"
SUBJECTS = [1, 3, 5, 6, 7] + list(range(10, 29))
FS_RAW, FS = 1000, 500
OSF_NODES = {"6sntb": "Stimuli", "asv7p": "Behaviour"}      # components of the project xchkq
OSF_DIGEST = "8e892c0b50f48ebd542a94839c33a3c318583c0d93b58834a84ec4b1036d4875"          # of every path and SHA-256 below: pins them
CENTRAL = ["FC1", "FC2", "Fz", "C1", "C2", "Cz"]
OCCIPITAL = ["PO3", "PO4", "POz", "O1", "O2", "Oz"]
AUD_TRACK = ["FC2", "Cz", "C1", "C2"]      # channels 10, 14, 48, 49 of the main script
VIS_TRACK = ["Oz", "O2", "POz"]            # channels 30, 31, 62
WIN_START, WIN_MIN_END, NOISE_MIN = 0.6, 1.1, 4.0


# ---------------------------------------------------------------- sources

def _get(url, tries=5, **kw):
    for i in range(tries):
        try:
            r = requests.get(url, timeout=120, **kw)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if i == tries - 1:
                raise


def snapshot_files():
    q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size annexed id urls}}}'
         % (DATASET, TAG))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=60)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def osf_files():
    """Every file of the authors' Stimuli and Behaviour components: path -> version, SHA-256, address."""
    out = {}

    def walk(url):
        while url:
            j = requests.get(url, timeout=60).json()
            for d in j["data"]:
                a = d["attributes"]
                if a["kind"] == "folder":
                    walk(d["relationships"]["files"]["links"]["related"]["href"])
                else:
                    out[a["materialized_path"]] = dict(version=a["current_version"], size=a["size"],
                                                       sha256=a["extra"]["hashes"]["sha256"],
                                                       url=d["links"]["download"] + f"?version={a['current_version']}")
            url = j["links"].get("next")
    for n in OSF_NODES:
        walk(f"https://api.osf.io/v2/nodes/{n}/files/osfstorage/?page[size]=100")
    digest = hashlib.sha256("".join(k + str(v["sha256"]) for k, v in sorted(out.items())).encode()).hexdigest()
    assert digest == OSF_DIGEST, f"the OSF files are not the ones this entry was written on: {digest}"
    return out


def osf_mat(files, path):
    b = _get(files[path]["url"])
    assert hashlib.sha256(b).hexdigest() == files[path]["sha256"], path
    return sio.loadmat(io.BytesIO(b), squeeze_me=True)


def events_table(files, s):
    return pd.read_csv(io.BytesIO(_get(files[f"sub-{s}/eeg/sub-{s}_task-MAVIS_events.tsv"]["urls"][0])), sep="\t")


def channel_names(files, s):
    b = _get(files[f"sub-{s}/eeg/sub-{s}_task-MAVIS_channels.tsv"]["urls"][0])
    return pd.read_csv(io.BytesIO(b), sep="\t")["name"].astype(str).tolist()


def set_layout(files, s):
    """Where the samples sit in a .set file (MATLAB 5, uncompressed), and the structure's other fields."""
    f = files[f"sub-{s}/eeg/sub-{s}_task-MAVIS_eeg.set"]
    u = f["urls"][0]
    rng = lambda a, b: _get(u, headers={"Range": f"bytes={a}-{b - 1}"})
    h = rng(0, 4096)
    p = 128
    while True:
        n = struct.unpack("<II", h[p:p + 8])[1]
        if n > 1e6:                       # the vector of times, just before the data
            break
        p += 8 + n
    q = p + 8 + n
    h2 = rng(q, q + 64)
    n = struct.unpack("<II", h2[:8])[1]
    nch, npt = struct.unpack("<ii", h2[32:40])
    kind, nbytes = struct.unpack("<II", h2[48:56])
    assert h2[44:48] == b"data" and kind == 7 and nbytes == 4 * nch * npt
    tail = sio.loadmat(io.BytesIO(h[:128] + rng(q + 8 + n, f["size"])), squeeze_me=True)
    return dict(url=u, nch=nch, npt=npt, offset=q + 56, tail=tail)


# ---------------------------------------------------------------- trials

def trial_table(ev):
    """One row per trial from an events table: onset, attention, targets, outcome. Doubled rows are dropped."""
    ev = ev.drop_duplicates(["sample", "value"])
    on = ev[ev.value == "Auditory noise onset"]
    on_s = on["sample"].values
    blk = ev[ev.value.isin(["Auditory attention block", "Viusal attention block"])]
    att = np.where(blk.value.str.startswith("Aud").values[np.searchsorted(blk["sample"].values, on_s) - 1], -1, 1)

    def first(name):
        d = ev[ev.value == name]["sample"].values
        i = np.searchsorted(on_s, d) - 1
        r = np.full(on_s.size, np.nan)
        for k, t in zip(i[::-1], d[::-1]):
            if k >= 0:
                r[k] = (t - on_s[k]) / FS_RAW
        return r
    t = pd.DataFrame(dict(sample=on_s, attention=att, block=np.arange(on_s.size) // 36,
                          aud_target=first("Auditory target onset"), vis_target=first("Visual target onset"),
                          aud_catch=first("Auditory catch trial"), vis_catch=first("Visual catch trial")))
    t["trial"] = np.arange(1, len(t) + 1)
    oc = ev[ev.value.isin(["Hit", "Miss", "Correct rejection", "False alarm"])]
    i = np.searchsorted(on_s, oc["sample"].values) - 1
    t["outcome"] = None
    t.loc[i, "outcome"] = oc.value.values
    t["correct"] = t.outcome.isin(["Hit", "Correct rejection"])
    a = np.where(att == -1, t.aud_target, t.vis_target)
    resp = ev[ev.value == "Response"]["sample"].values
    t["rt_event"] = np.nan                                # first key press after the attended target
    for k in np.where(~np.isnan(a))[0]:
        end = on_s[k + 1] if k + 1 < len(on_s) else on_s[k] + 6 * FS_RAW
        r = resp[(resp > on_s[k] + a[k] * FS_RAW) & (resp < end)]
        if r.size:
            t.loc[k, "rt_event"] = (r[0] - on_s[k]) / FS_RAW - a[k]
    t["end_events"] = np.where(np.isnan(a), NOISE_MIN, a)
    return t


# ---------------------------------------------------------------- signals

def fir():
    return firwin(208, [0.05, 100], pass_zero=False, fs=FS_RAW, window="hamming").astype(np.float32)


def stream(lay, chunk_s=250, workers=3, step=FS_RAW // FS):
    """The whole recording, average referenced, filtered and decimated to FS: channels x samples, microvolts.
    Read in pieces, so that the full-rate data are never in memory at once."""
    nch, npt = lay["nch"], lay["npt"]
    h = fir(); half = (h.size - 1) // 2
    out = np.empty((nch, (npt + step - 1) // step), np.float32)
    first = np.empty(nch)

    def piece(a):
        b = min(a + chunk_s * FS_RAW, npt)
        a0, b0 = max(a - h.size, 0), min(b + h.size, npt)
        o = lay["offset"]
        raw = _get(lay["url"], headers={"Range": f"bytes={o + 4 * nch * a0}-{o + 4 * nch * b0 - 1}"})
        x = np.frombuffer(raw, "<f4").reshape(-1, nch)
        if a == 0:
            first[:] = x[0]
        x = (x - x.mean(1, keepdims=True)).T
        y = oaconvolve(x, h[None], axes=1)[:, half:half + x.shape[1]][:, a - a0:b - a0]
        out[:, a // step:(b + step - 1) // step] = y[:, ::step]
    with ThreadPoolExecutor(workers) as ex:
        list(ex.map(piece, range(0, npt, chunk_s * FS_RAW)))
    return out


def positions(names):
    import mne
    p = mne.channels.make_standard_montage("easycap-M1").get_positions()["ch_pos"]
    return np.array([p[n] for n in names])            # on a sphere about the origin, in metres


def csd_matrix(pos, order=4, degree=14, lam=1e-5, cond=0.33):
    """FieldTrip's spline current density (splint.m) as a matrix, for a sphere of radius 1."""
    r = np.sqrt((pos ** 2).sum(1)); e = pos / r[:, None]
    c = np.clip(1 - ((e[:, None] - e[None]) ** 2).sum(-1) / 2, -1, 1)
    P = [np.ones_like(c), c]
    for n in range(1, degree):
        P.append(((2 * n + 1) * c * P[n] - n * P[n - 1]) / (n + 1))
    n = np.arange(1, degree + 1)
    P = np.array(P[1:])
    g = np.tensordot((2 * n + 1) / (n * (n + 1.0)) ** order, P, 1) / (4 * np.pi)
    h = np.tensordot(-(2 * n + 1) / (n * (n + 1.0)) ** (order - 1), P, 1) / (4 * np.pi)
    N = len(pos); H = np.ones((N + 1, N + 1)); H[0, 0] = 0; H[1:, 1:] = g + lam * np.eye(N)
    C = np.linalg.inv(H)[:, 1:]
    return -cond * (h @ C[1:])


def clean_matrix(x, names, segments, prob=0.9):
    """A channels x channels matrix that removes the artifact components, and each component's label. The
    decomposition is fitted on every second trial, about 26 samples for each of its 64 x 64 weights."""
    import mne
    from mne_icalabel import label_components
    warnings.filterwarnings("ignore"); mne.set_log_level("ERROR")
    y = np.concatenate([x[:, a:b:2] for a, b in segments[::2]], 1).astype(float) * 1e-6
    raw = mne.io.RawArray(y, mne.create_info(names, FS / 2, "eeg"))
    raw.set_montage("standard_1005")
    raw.set_eeg_reference("average", projection=False)
    raw.filter(1.0, None)
    k = len(names) - 1                                    # the average reference removes one dimension
    ica = mne.preprocessing.ICA(n_components=k, method="picard", max_iter=300,
                                fit_params=dict(ortho=False, extended=True, w_init=np.eye(k)))
    ica.fit(raw, decim=3)                                 # starts from the identity: no random draw
    lab = label_components(raw, ica, method="iclabel")
    p, l = lab["y_pred_proba"], np.array(lab["labels"])
    bad = np.isin(l, ["eye blink", "heart beat", "muscle artifact", "channel noise"]) & (p >= prob)
    white = ica.pca_components_[:k] if hasattr(ica, "pca_components_") else ica.pca_components_
    un = ica.unmixing_matrix_ @ white / ica.pre_whitener_.ravel()[None]
    mix = ica.pre_whitener_.ravel()[:, None] * (white.T @ ica.mixing_matrix_)
    return np.eye(len(names)) - mix[:, bad] @ un[bad], l, p, bad


def mirror(x):
    return np.concatenate([x[..., ::-1], x, x[..., ::-1]], -1)


def spectrum(x, resolution, fixed=False):
    """Welch spectra (last axis: time) on a grid of `resolution` Hz, 1 to 100 Hz."""
    y = mirror(x); n = int(round(FS / resolution)); L = y.shape[-1]
    w = min(n, L) if fixed else int(L // 4.5)             # pwelch's default: eight segments, half overlapping
    m = int(np.ceil(w / n))                               # a finer grid, thinned, when the window is longer
    f, p = welch(y, FS, window="hamming", nperseg=w, noverlap=w // 2, nfft=n * m, detrend=False)
    f, p = f[::m], p[..., ::m]
    k = (f >= 1) & (f <= 100)
    return f[k], p[..., k]


def epochs(x, samples, t0=-1.0, t1=5.0):
    """Trials x channels x time, less the mean of the second before noise onset."""
    a, b = int(round(t0 * FS)), int(round(t1 * FS))
    i0 = np.round(np.asarray(samples) / (FS_RAW / FS)).astype(int)
    e = np.empty((len(i0), x.shape[0], b - a), np.float32)
    for k, i in enumerate(i0):
        e[k] = x[:, i + a:i + b]
        e[k] -= e[k, :, :FS].mean(-1, keepdims=True)
    return e


# ---------------------------------------------------------------- features of one participant

READINGS = {   # name: (end of the window, Hz, fixed window, components removed, current density)
    "main": ("end_first", 0.5, False, True, True),       # the Methods' 0.5 Hz (claims file, reading i)
    "quarter": ("end_first", 0.25, False, True, True),   # the main script's 0.25 Hz (reading ii)
    "fixed": ("end_first", 0.5, True, True, True),       # Welch window of 2 s
    "attended": ("end_attended", 0.5, False, True, True),  # window to the attended modality's scheduled time
    "events": ("end_events", 0.5, False, True, True),    # window to the attended target event of the dataset
    "noica": ("end_first", 0.5, False, False, True),     # no component removed
    "volt": ("end_first", 0.5, False, True, False),      # voltage in place of current density
}


def alpha_of(peaks, lo, hi):
    """Mean height and centre of the peaks between lo and hi Hz; NaN where there is none."""
    k = (peaks[..., 0] >= lo) & (peaks[..., 0] <= hi)
    n = k.sum(-1)
    with np.errstate(invalid="ignore"):
        return np.where(n, np.where(k, peaks[..., 1], 0).sum(-1) / n, np.nan)


def parameterize(ep, W, ends, resolution, fixed):
    """Per trial and electrode: exponent, R2, alpha and low-frequency power. `ep` starts at -1 s;
    `W` is the channels x channels matrix applied to it."""
    import fastfooof
    nt, nc = ep.shape[:2]
    out = {k: np.full((nt, nc), np.nan, np.float32) for k in
           ("exp", "off", "r2", "alpha_peak", "alpha_peak_wide", "alpha_lin", "alpha_rel", "low", "low_wide", "low_peak")}
    spec = None                                            # trials with a window under 0.5 s stay empty
    groups = [np.where((np.round(ends, 2) == L) & (ends >= WIN_MIN_END))[0] for L in np.unique(np.round(ends[ends >= WIN_MIN_END], 2))]
    for i in [g[k:k + 12] for g in groups for k in range(0, len(g), 12)]:      # few at a time, for memory
        L = round(float(ends[i[0]]), 2)
        x = W @ ep[i][..., int(round((1 + WIN_START) * FS)):int(round((1 + L) * FS))]
        f, p = spectrum(x, resolution, fixed)
        o, e, r, pk = fastfooof.fit(f, p)
        out["off"][i], out["exp"][i], out["r2"][i] = o, e, r
        out["alpha_peak"][i] = alpha_of(pk, 8, 12)
        out["alpha_peak_wide"][i] = alpha_of(pk, 7, 13)
        out["low_peak"][i] = alpha_of(pk, 1, 6.5)
        a = (f >= 8) & (f <= 12)
        out["alpha_lin"][i] = p[..., a].mean(-1)
        out["alpha_rel"][i] = np.log10(out["alpha_lin"][i]) - (o[..., None] - e[..., None] * np.log10(f[a])).mean(-1)
        out["low"][i] = p[..., (f >= 1) & (f <= 5)].mean(-1)
        out["low_wide"][i] = p[..., (f >= 1) & (f <= 6.5)].mean(-1)
        if spec is None:
            spec = np.full((nt, nc, f.size), np.nan, np.float32)
        spec[i] = p
    return out, spec, f


def prepare(s, files, names, ica=True):
    """Trials and cleaned epochs (trials x channels x time, microvolts, average reference)."""
    lay = set_layout(files, s)
    x = stream(lay)
    tr = trial_table(events_table(files, s))
    seg = [(int(a / 2) - FS, int(a / 2) + 5 * FS) for a in tr["sample"]]
    C, lab, prob, bad = clean_matrix(x, names, seg) if ica else (np.eye(len(names)), [], [], [])
    return x, tr, C.astype(np.float32), (lab, prob, bad)


def exponents(args, prepared=None):
    """The single-trial spectral measures of one participant. Runs in a worker process."""
    s, files, names, deleted, behav = args
    import fastfooof
    x, tr, C, (lab, prob, bad) = prepared or prepare(s, files, names)
    D = csd_matrix(positions(names)).astype(np.float32)
    keep = np.setdiff1d(tr.trial.values, deleted) - 1
    tr = pd.concat([tr, behav], axis=1)
    tr["end_first"] = np.minimum(tr.aud_wait, tr.vis_wait)
    tr["end_attended"] = np.where(tr.attention == -1, tr.aud_wait, tr.vis_wait)
    t = tr.iloc[keep].reset_index(drop=True)
    res = dict(s=s, trials=t, n_components=len(lab), removed=[(str(l), float(p)) for l, p in zip(np.array(lab)[bad], np.array(prob)[bad])],
               corr=np.corrcoef(x[:, ::25]))
    ep = epochs(x, t["sample"])
    del x
    for name, (end, hz, fixed, clean, density) in READINGS.items():
        W = (D if density else np.eye(len(names), dtype=np.float32)) @ (C if clean else np.eye(len(names), dtype=np.float32))
        ends = t[end].values.copy()
        r, spec, f = parameterize(ep, W, ends, hz, fixed)
        ok = ends >= WIN_MIN_END
        for v in r.values():
            v[~ok] = np.nan
        q = np.mean([spectrum(W @ e[:, :FS // 2], hz, fixed)[1] for e in ep], 0)   # 1000 to 500 ms before onset
        r["rest"] = fastfooof.fit(f, q)[1]
        r["freqs"] = f
        r["mean_spec"] = np.stack([spec[ok & (t.attention.values == c)].mean(0) for c in (-1, 1)])
        if name == "main":
            r["sample_spec"] = spec[ok].reshape(-1, spec.shape[-1])[::1301]
        res[name] = r
    return res


def run_all(function, jobs, workers=4):
    """One job per participant on forked workers (compiled code is shared), each with one thread."""
    import multiprocessing as mp
    import time
    from concurrent.futures import ProcessPoolExecutor, as_completed
    t0, out = time.time(), {}
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork")) as ex:
        for f in as_completed([ex.submit(function, j) for j in jobs]):
            r = f.result(); out[r["s"]] = r
    print(f"{len(out)} participants in {(time.time() - t0) / 60:.1f} min")
    return [out[j[0]] for j in jobs]


def deleted_trials(files):
    d = osf_mat(files, "/Info/MAVIS_deleted_trials.mat")["all_delts"]
    return {s: np.atleast_1d(v).astype(int) for s, v in zip(SUBJECTS, d)}


def behaviour(files, s):
    """The authors' behaviour file of a participant (OSF asv7p) as one row per trial, and the final depths.

    aud_wait, vis_wait: scheduled target (or catch) times; aud_class, vis_class: exponent level, 0 to 3; aud_start,
    vis_start: first sample of the noise cut; rt: response time; md: modulation depth of the attended modality's target,
    rebuilt as the main script does, from the staircase of each modality and level (its last 54 values)."""
    P = osf_mat(files, f"/Info/MAVIS_Performance_sub_{s}.mat")["P"]
    P = dict(zip(P.dtype.names, P.item()))
    cat = lambda k: np.concatenate([np.atleast_1d(np.asarray(v, float)) for v in P[k]])
    b = pd.DataFrame(dict(aud_wait=cat("tone_wait"), vis_wait=cat("vis_wait"), aud_class=cat("aud_rand_tr").astype(int) - 1,
                          vis_class=cat("vis_rand_tr").astype(int) - 1, aud_start=cat("aud_rand_start"),
                          vis_start=cat("vis_rand_start"), start_time=cat("start_time"), osf_correct=np.asarray(P["bin_resp"]).astype(bool)))
    b["rt"] = np.asarray(osf_mat(files, f"/RTs/MAVIS_rts_sub_{s}.mat")["rts"], float)
    stair = {-1: [np.asarray(q)[-54:] for q in P["aud_md"]], 1: [np.asarray(q)[-54:] for q in P["vis_md"]]}
    first = 1 if s % 2 == 1 else -1                       # checked against the events in the notebook
    b["osf_attention"] = np.where(np.arange(432) // 36 % 2 == 0, first, -first)
    n = {(a, c): 0 for a in (-1, 1) for c in range(4)}; md = []
    for a, ca, cv in zip(b.osf_attention, b.aud_class, b.vis_class):
        c = ca if a == -1 else cv
        md.append(stair[a][c][n[a, c]]); n[a, c] += 1
    b["md"] = md
    return b, {a: float(np.mean([v[24:].mean() for v in stair[a]])) for a in (-1, 1)}


def first_second(files, s):
    """The first second of a recording as stored, samples x channels."""
    lay = set_layout(files, s)
    b = _get(lay["url"], headers={"Range": f"bytes={lay['offset']}-{lay['offset'] + 4 * lay['nch'] * FS_RAW - 1}"})
    return np.frombuffer(b, "<f4").reshape(-1, lay["nch"]).astype(float), lay
