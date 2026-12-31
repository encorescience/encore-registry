"""Loading, preprocessing and mixed models for the DENS dataset, OpenNeuro ds003751.

Mishra, Srinivasan & Tiwary (2022), Brain Sciences 12(6), 702, doi:10.3390/brainsci12060702.

Each participant has one EEGLAB recording (`.set` header, `.fdt` samples, 132 channels at 250 Hz:
E1 to E128, Cz as E129, ECG, two EMG), an events file, and for 34 of 40 a table of ratings.
Files are streamed from the pinned snapshot; nothing is written to disk. The `onset` column of the
events files is in samples of the `.fdt` file (the notebook shows it), not in seconds.

Where the parameters come from. "Shared method" and O1 to O6 are in the header of
claims/mishra-2022.yaml, which cites the paper.

- Shared method (Methods 2.5 to 2.8): 1 to 40 Hz fifth-order Butterworth bandpass, average
  reference, click segments of -6 to 1 s, a baseline segment of 10 to 70 s after the baseline
  marker, the order of the cleaning steps, ICLabel brain probability above 0.3 in the second ICA,
  the frequency bands, the electrodes of the regions, high arousal above 5, the models.
- Assumptions, as the paper gives no rule and the rejection sheet it says is online (Methods 2.5.1,
  reference 47) is not in the dataset:
  MANUAL_PP and MANUAL_FRACTION stand for the manual rejection of electrodes and samples "with very
  high amplitude"; BLINK_P is the ICLabel eye probability at which a first-pass component is
  called an eye blink; KURTOSIS_Z is the automatic channel rejection, set to what EEGLAB's
  pop_rejchan window offers (kurtosis, normalized, 5 standard deviations), the files being EEGLAB's.
  As in its rejkurt.m, the mean and SD come from the channels left after the lowest and highest
  tenth are trimmed; MIN_KEPT_S is
  the least of a click segment that must be left; ECG_FLAT_UV stands for the visual inspection of
  the ECG. The average reference is taken after the manual rejection, so that a detached electrode
  does not enter it.
- Standard choices that cannot be expected to change a result (O5): zero-phase filtering, inclusive
  lower and exclusive upper band edges, no taper, PAD_S of signal on each side of a segment while
  filtering. ICA is extended infomax (as EEGLAB's runica) solved with picard and started from the
  identity matrix, so no random number is drawn. The solution still depends on rounding: with about
  120 components on 67 to 200 s of data it changes with the processor's linear algebra. The notebook
  therefore fixes the OpenBLAS kernel (OPENBLAS_CORETYPE=Haswell) before numpy loads, and repeats
  the ICA of some participants from a random start (job["start"]) to show how much the powers move.
- ELECTRODES_1010 gives the HydroCel net's equivalents of the 10-10 names in Methods 2.7; the
  notebook checks them against the electrode positions in the files' headers.
"""

from __future__ import annotations

import ast
import io
import json
import re
import time
import urllib.request
import warnings
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
from scipy import optimize, stats
from scipy.io import loadmat
from scipy.signal import butter, sosfiltfilt

DATASET, SNAPSHOT = "ds003751", "1.0.6"
PAPER_KEY = "mishra-2022"
FS, N_CHANNELS, FRAME_BYTES = 250, 132, 132 * 4
CZ, ECG = 128, 129                      # column of the reference electrode and of the ECG
SEGMENT_S, BASELINE_S = (-6, 1), (10, 70)
PAD_S = 10
BANDS = {"theta": (4, 8), "alpha": (8, 13), "lower beta": (13, 20), "upper beta": (20, 30), "gamma": (30, 40)}
ECG_BAND = (25, 40)
ELECTRODES_1010 = {"Fp1": 22, "AF3": 23, "AF7": 26, "Fp2": 9, "AF4": 3, "AF8": 2, "FC1": 13, "FC3": 29,
                   "FC5": 28, "FC2": 112, "FC4": 111, "FC6": 117, "O1": 70, "PO7": 65, "O2": 83, "PO8": 90}
_REGION_NAMES = {
    "left PF": ["Fp1", "AF3", "AF7", 18, 21, 25], "right PF": ["Fp2", "AF4", "AF8", 8, 10, 14],
    "left FC": ["FC1", "FC3", "FC5", 20], "right FC": ["FC2", "FC4", "FC6", 118],
    "left PO": ["O1", "PO7", 66, 69, 73, 74], "right PO": ["PO8", "O2", 82, 84, 88, 89]}
REGIONS = {r: [ELECTRODES_1010.get(e, e) for e in es] for r, es in _REGION_NAMES.items()}   # E numbers
MANUAL_PP, MANUAL_FRACTION = 500.0, 0.2  # microvolts peak to peak in 1 s; fraction of windows or electrodes
BLINK_P, KURTOSIS_Z, BRAIN_P = 0.8, 5.0, 0.3
MIN_KEPT_S = 4
ECG_FLAT_UV = 1.0


# ---------------------------------------------------------------- files

def _open(url: str, headers: dict | None = None, data: bytes | None = None) -> bytes:
    for attempt in range(5):
        try:
            request = urllib.request.Request(url, data=data, headers={"User-Agent": "python", **(headers or {})})
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read()
        except OSError:
            if attempt == 4:
                raise
            time.sleep(2 ** attempt)


def list_files(snapshot: str = SNAPSHOT) -> dict[str, dict]:
    """Path -> {size, id, url} of every file of a snapshot; the URLs are pinned to it."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size directory id urls } } }' % (DATASET, snapshot))
    answer = json.loads(_open("https://openneuro.org/crn/graphql", {"Content-Type": "application/json"},
                              json.dumps({"query": query}).encode()))
    return {f["filename"]: {"size": f["size"], "id": f["id"], "url": f["urls"][0]}
            for f in answer["data"]["snapshot"]["files"] if not f["directory"]}


def participants(files: dict) -> list[str]:
    return sorted({p.split("/")[0] for p in files if p.startswith("sub-")})


def paths(subject: str) -> dict[str, str]:
    return {"set": f"{subject}/eeg/{subject}_task-Emotion_eeg.set", "fdt": f"{subject}/eeg/{subject}_task-Emotion_eeg.fdt",
            "events": f"{subject}/eeg/{subject}_task-emotion_events.tsv", "json": f"{subject}/eeg/{subject}_task-emotion_eeg.json",
            "beh": f"{subject}/beh/{subject}_task-Emotion_beh.tsv"}


def read_header(files: dict, subject: str) -> dict:
    """What the .set header says: channels, samples, rate, labels, positions, event latencies."""
    m = loadmat(io.BytesIO(_open(files[paths(subject)["set"]]["url"])), squeeze_me=True, struct_as_record=False)
    get = (lambda k: getattr(m["EEG"], k)) if "EEG" in m else m.__getitem__
    locs = get("chanlocs")
    xyz = np.array([[c.X, c.Y, c.Z] if np.size(c.X) == 1 and np.size(c.Y) == 1 else [np.nan] * 3 for c in locs], float)
    return {"subject": subject, "nbchan": int(get("nbchan")), "pnts": int(get("pnts")), "srate": float(get("srate")),
            "labels": [str(c.labels) for c in locs], "xyz": xyz,
            "latency": np.array([float(e.latency) for e in get("event")])}


def _clicks(text) -> list[float]:
    return [float(v) for v in ast.literal_eval(text)] if isinstance(text, str) and text.startswith("[") else []


def load_participant(files: dict, subject: str) -> dict:
    """Header, events, ratings, and how many samples the .fdt file really holds."""
    p = paths(subject)
    events = pd.read_csv(io.BytesIO(_open(files[p["events"]]["url"])), sep="\t")
    beh = pd.read_csv(io.BytesIO(_open(files[p["beh"]]["url"])), sep="\t") if p["beh"] in files else None
    return {"subject": subject, "header": read_header(files, subject), "events": events, "beh": beh,
            "sidecar": json.loads(_open(files[p["json"]]["url"])), "fdt_bytes": files[p["fdt"]]["size"],
            "samples_held": files[p["fdt"]]["size"] // FRAME_BYTES, "fdt_url": files[p["fdt"]]["url"]}


def load_all(files: dict) -> list[dict]:
    with ThreadPoolExecutor(8) as pool:
        return list(pool.map(lambda s: load_participant(files, s), participants(files)))


def read_samples(url: str, start: int, stop: int) -> np.ndarray:
    """Samples start to stop (0-based, stop excluded) of a .fdt file, as samples x 132 channels."""
    raw = _open(url, {"Range": f"bytes={start * FRAME_BYTES}-{stop * FRAME_BYTES - 1}"})
    return np.frombuffer(raw, "<f4").reshape(-1, N_CHANNELS)


def _stem(name) -> str:
    return re.sub(r"\.(mp4|m4v)$", "", str(name))


def trial_table(people: list[dict]) -> pd.DataFrame:
    """One row per video shown: its clicks in the events file and in the ratings file, its ratings,
    and which clicks have their whole -6 to 1 s segment in the .fdt file."""
    rows = []
    for p in people:
        ev = p["events"]
        shown = ev[ev.trial_type == "stm"]
        clicks = ev[ev.trial_type == "clic"].onset.to_numpy()
        ends = np.r_[shown.onset.to_numpy()[1:], np.inf]
        beh = {} if p["beh"] is None else {_stem(r.stimuliName): r for r in p["beh"].itertuples()}
        for onset, end, label in zip(shown.onset, ends, shown.label):
            stimulus = str(label).rsplit("_", 1)[0]
            mine = clicks[(clicks > onset) & (clicks < end)]
            b = beh.get(stimulus)
            first = np.round(mine).astype(int) - 1 + SEGMENT_S[0] * FS
            held = (first >= 0) & (first + (SEGMENT_S[1] - SEGMENT_S[0]) * FS <= p["samples_held"])
            rows.append({"subject": p["subject"], "stimulus": stimulus, "emotional": not stimulus.startswith("neutral"),
                         "onset": onset, "clicks": mine, "n_clicks": len(mine), "n_held": int(held.sum()),
                         "clicks_held": mine[held], "rated": b is not None,
                         "clicks_beh": [] if b is None else _clicks(b.MouseClick),
                         **{k: (np.nan if b is None else float(getattr(b, k)))
                            for k in ("valence", "arousal", "dominance", "liking", "familiarity", "relevance")}})
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- preprocessing

def band_power(x: np.ndarray, band: tuple) -> np.ndarray:
    """Mean over the band's frequencies of the squared amplitude (Methods 2.6); x is channels x samples."""
    n = x.shape[-1]
    amplitude = 2 * np.abs(np.fft.rfft(x, axis=-1)) / n
    f = np.fft.rfftfreq(n, 1 / FS)
    return (amplitude[..., (f >= band[0]) & (f < band[1])] ** 2).mean(-1)


def _filtered(url: str, held: int, start: int, stop: int) -> np.ndarray:
    a, b = max(0, start - PAD_S * FS), min(held, stop + PAD_S * FS)
    x = read_samples(url, a, b).astype(float)
    sos = butter(5, [1, 40], btype="bandpass", fs=FS, output="sos")
    return sosfiltfilt(sos, x - x.mean(0), axis=0)[start - a:stop - a].T


def trimmed_z(k: np.ndarray) -> np.ndarray:
    """Normalized as EEGLAB's rejkurt.m does with normalize = 2: the mean and SD of the values left
    after the lowest and highest tenth are trimmed."""
    n, tenth = len(k), int(np.floor(len(k) * 0.1 + 0.5))
    kept = np.sort(k)[max(tenth, 1) - 1:n - tenth]
    return (k - kept.mean()) / kept.std(ddof=1)


def _fit_ica(raw, rank, start=None):
    """start: None for the identity matrix, or a seed for a random orthogonal starting matrix."""
    from mne.preprocessing import ICA
    w = np.eye(rank) if start is None else np.linalg.qr(np.random.default_rng(start).normal(size=(rank, rank)))[0]
    ica = ICA(n_components=rank, method="picard", max_iter=500,
              fit_params={"extended": True, "ortho": False, "w_init": w})
    ica.fit(raw, verbose="error")
    return ica


def _probabilities(raw, ica):
    from mne_icalabel.iclabel import iclabel_label_components
    return iclabel_label_components(raw, ica, inplace=False, backend="onnx")  # brain, muscle, eye, heart, line, channel, other


def _powers(x, names, spans, bads_interpolated=None):
    """Region x band power per click segment, by the two readings of O2."""
    number = {int(n[1:]): i for i, n in enumerate(names)}
    out = {}
    for region, electrodes in REGIONS.items():
        index = [number[e] for e in electrodes if e in number]
        for band, limits in BANDS.items():
            for how in ("power then mean", "mean then power"):
                if not index:
                    out[(region, band, how)] = np.full(len(spans), np.nan)
                    continue
                values = []
                for a, b in spans:
                    seg = x[index, a:b]
                    values.append(band_power(seg, limits).mean() if how == "power then mean" else band_power(seg.mean(0), limits))
                out[(region, band, how)] = np.array(values)
    return out


def preprocess(job: dict) -> dict:
    """Clean one participant's baseline and click segments and measure their power.

    job: subject, url, held (samples in the file), base (sample of the baseline marker), clicks, and
    optionally start (seed of a random start of both ICAs; then only the main reading of O4 is run)."""
    import mne
    from threadpoolctl import threadpool_limits
    warnings.filterwarnings("ignore")
    start = job.get("start")
    mne.set_log_level("ERROR")
    started = time.time()
    with threadpool_limits(1):
        spans = [(job["base"] + BASELINE_S[0] * FS, job["base"] + BASELINE_S[1] * FS)]
        for c in job["clicks"]:
            a = int(round(c)) - 1 + SEGMENT_S[0] * FS
            spans.append((a, a + (SEGMENT_S[1] - SEGMENT_S[0]) * FS))
        parts = [_filtered(job["url"], job["held"], a, b) for a, b in spans]
        ecg = [p[ECG] for p in parts[1:]]
        x = np.concatenate([p[:129] for p in parts], axis=1)        # microvolts, referenced to Cz
        owner = np.concatenate([np.full(p.shape[1], i) for i, p in enumerate(parts)])
        names = np.array([f"E{i + 1}" for i in range(129)])
        # Stand-in for the manual rejection: electrodes, then 1 s windows, of very high amplitude.
        w = x.reshape(129, -1, FS)
        high = np.ptp(w, axis=2) > MANUAL_PP
        bad = high.mean(1) > MANUAL_FRACTION
        bad[CZ] = False
        window_ok = high[~bad].mean(0) <= MANUAL_FRACTION
        keep = np.repeat(window_ok, FS)
        x, owner, names = x[~bad][:, keep], owner[keep], names[~bad]
        kept_s = np.array([(owner == i + 1).sum() / FS for i in range(len(job["clicks"]))])
        clicks_ok = kept_s >= MIN_KEPT_S
        info = {"subject": job["subject"], "electrodes_manual": int(bad.sum()), "windows_removed": int((~window_ok).sum()),
                "windows": len(window_ok), "baseline_s": float((owner == 0).sum() / FS), "clicks_in": len(clicks_ok),
                "clicks_kept": int(clicks_ok.sum())}
        ecg_sd = np.array([e.std() for e in ecg])
        ecg_power = np.array([band_power(e, ECG_BAND) for e in ecg])
        result = {"info": info, "clicks": np.asarray(job["clicks"]), "clicks_ok": clicks_ok, "ecg_sd": ecg_sd,
                  "ecg_power": ecg_power, "power": {}}
        if not clicks_ok.any():
            return result
        x = x - x.mean(0)                                            # average reference, Cz included
        result["manual_names"] = [f"E{i + 1}" for i in np.flatnonzero(bad)]
        montage = mne.channels.make_standard_montage("GSN-HydroCel-129")
        montage.rename_channels({"Cz": "E129"})

        def as_raw(data, labels):
            raw = mne.io.RawArray(data * 1e-6, mne.create_info(list(labels), FS, "eeg"))
            raw.set_montage(montage)
            return raw.set_eeg_reference("average", projection=False)

        raw = as_raw(x, names)
        rank = np.linalg.matrix_rank(np.cov(raw.get_data() * 1e6), tol=1e-6)
        ica = _fit_ica(raw, int(min(rank, len(names) - 1)), start)
        info["iterations_1"] = int(ica.n_iter_)
        p1 = _probabilities(raw, ica)
        blinks = np.flatnonzero(p1[:, 2] > BLINK_P)
        info["blink_components"] = len(blinks)
        cleaned = ica.apply(raw.copy(), exclude=list(blinks)).get_data() * 1e6
        k = stats.kurtosis(cleaned, axis=1)
        auto = np.abs(trimmed_z(k)) > KURTOSIS_Z
        result["auto_names"] = names[auto].tolist()
        info["electrodes_auto_untrimmed"] = int((np.abs((k - k.mean()) / k.std()) > KURTOSIS_Z).sum())
        info["electrodes_auto"] = int(auto.sum())
        click_spans = []
        for i in range(len(clicks_ok)):
            idx = np.flatnonzero(owner == i + 1)
            click_spans.append((idx[0], idx[-1] + 1) if clicks_ok[i] else (0, 0))
        good_spans = [s for s, ok in zip(click_spans, clicks_ok) if ok]
        result["before"] = {key: v for key, v in _powers(x, names, good_spans).items() if key[2] == "power then mean"}
        for rejection, drop in (("kurtosis", auto), ("manual only", np.zeros_like(auto)))[:1 if start is not None else 2]:
            if rejection == "manual only" and not auto.any():        # nothing was rejected: the same run
                for key in list(result["power"]):
                    result["power"][("manual only", *key[1:])] = result["power"][key]
                for what in ("brain_components", "components", "iterations_2"):
                    info[f"{what} manual only"] = info[f"{what} kurtosis"]
                continue
            raw2 = as_raw(cleaned[~drop], names[~drop])
            rank2 = np.linalg.matrix_rank(np.cov(raw2.get_data() * 1e6), tol=1e-6)
            ica2 = _fit_ica(raw2, int(min(rank2, (~drop).sum() - 1)), start)
            info[f"iterations_2 {rejection}"] = int(ica2.n_iter_)
            p2 = _probabilities(raw2, ica2)
            brain = p2[:, 0] > BRAIN_P
            info[f"brain_components {rejection}"] = int(brain.sum())
            info[f"components {rejection}"] = len(brain)
            final = ica2.apply(raw2.copy(), exclude=list(np.flatnonzero(~brain)))
            if not brain.any():
                continue
            data = final.get_data() * 1e6
            for key, v in _powers(data, names[~drop], good_spans).items():
                result["power"][(rejection, "left out", *key)] = v
            missing = [f"E{i + 1}" for i in range(129) if f"E{i + 1}" not in set(names[~drop])]
            if missing:
                full = mne.io.RawArray(np.vstack([data, np.zeros((len(missing), data.shape[1]))]) * 1e-6,
                                       mne.create_info(list(names[~drop]) + missing, FS, "eeg"))
                full.set_montage(montage)
                full.info["bads"] = missing
                full.interpolate_bads(reset_bads=True)
                data, labels = full.get_data() * 1e6, list(names[~drop]) + missing
            else:
                labels = list(names)
            for key, v in _powers(data, labels, good_spans).items():
                result["power"][(rejection, "interpolated", *key)] = v
        info["seconds"] = round(time.time() - started, 1)
        import resource
        info["peak_gb"] = round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6, 2)
    return result


def jobs(people: list[dict], trials: pd.DataFrame) -> list[dict]:
    """The participants with a rated emotional trial whose click segment is in the file."""
    out = []
    for p in people:
        t = trials[(trials.subject == p["subject"]) & trials.emotional & trials.rated & (trials.n_held > 0)]
        base = p["events"][p["events"].trial_type == "base"].onset
        if len(t):
            out.append({"subject": p["subject"], "url": p["fdt_url"], "held": p["samples_held"],
                        "base": int(round(base.iloc[0])) - 1, "clicks": np.concatenate(list(t.clicks_held))})
    return out


def preprocess_all(work: list[dict], processes: int = 4) -> list[dict]:
    order = sorted(range(len(work)), key=lambda i: -len(work[i]["clicks"]))     # longest first
    with ProcessPoolExecutor(processes) as pool:
        done = dict(zip(order, pool.map(preprocess, [work[i] for i in order])))
    return [done[i] for i in range(len(work))]


def segment_check(person: dict, trials: pd.DataFrame) -> list[dict]:
    """For every click segment of an emotional trial that is in the file, rated or not: the SD of the
    filtered ECG, and what the stand-in for the manual rejection finds in the EEG."""
    out = []
    t = trials[(trials.subject == person["subject"]) & trials.emotional & (trials.n_held > 0)]
    for r in t.itertuples():
        for c in r.clicks_held:
            a = int(round(c)) - 1 + SEGMENT_S[0] * FS
            x = _filtered(person["fdt_url"], person["samples_held"], a, a + (SEGMENT_S[1] - SEGMENT_S[0]) * FS)
            high = np.ptp(x[:129].reshape(129, -1, FS), axis=2) > MANUAL_PP
            keep = high.mean(1) <= MANUAL_FRACTION
            out.append({"subject": r.subject, "stimulus": r.stimulus, "rated": r.rated, "ecg_sd": x[ECG].std(),
                        "seconds_kept": int((high[keep].mean(0) <= MANUAL_FRACTION).sum())})
    return out


SCREENS = ("vlnc", "arsl", "dmns", "lkng", "fmrt", "relv")


def screen_response(person: dict, shift_s: float = 0.0, most: int = 24) -> dict:
    """Evoked response over the occipital electrodes to the rating screens, whose times are in the
    events file: RMS of the median over screens at 50 to 300 ms, over that of the 250 ms before."""
    ev = person["events"]
    onsets = ev[ev.trial_type.isin(SCREENS)].onset.to_numpy() + shift_s * FS
    onsets = [int(round(o)) - 1 for o in onsets if o - 3 * FS > 0 and o + 3 * FS < person["samples_held"]][:most]
    sos = butter(4, [1, 30], btype="bandpass", fs=FS, output="sos")
    index = np.array(REGIONS["left PO"] + REGIONS["right PO"]) - 1
    epochs = []
    for o in onsets:
        x = read_samples(person["fdt_url"], o - 2 * FS, o + 2 * FS)[:, :129].astype(float)
        x = sosfiltfilt(sos, x - x.mean(0), axis=0)
        x = x[:, index] - np.median(x, axis=1, keepdims=True)
        epochs.append(x[FS:3 * FS])
    if len(epochs) < 6:
        return {"subject": person["subject"], "screens": len(epochs), "ratio": np.nan}
    m = np.median(epochs, axis=0)
    rms = lambda a, b: np.sqrt((m[FS + int(a * FS):FS + int(b * FS)] ** 2).mean())
    return {"subject": person["subject"], "screens": len(epochs), "ratio": rms(0.05, 0.3) / rms(-0.25, 0)}


# ---------------------------------------------------------------- mixed models (Methods 2.8)

def _dummies(groups) -> np.ndarray:
    codes, _ = pd.factorize(np.asarray(groups))
    return np.eye(codes.max() + 1)[codes]


def lmm(y, x, names, groups: list) -> dict:
    """Linear mixed model with one random intercept per element of `groups`, by REML, as lme4's lmer
    fits it (relative standard deviations bounded at 0), with Kenward-Roger F tests of each
    coefficient (Kenward & Roger 1997; for one numerator degree of freedom F = b^2 / adjusted
    variance, and the denominator is 2 / A2)."""
    y, x = np.asarray(y, float), np.asarray(x, float)
    scale = y.std()
    y = y / scale
    size = np.sqrt((x ** 2).mean(0))
    x = x / size
    n, k = x.shape
    zz = [z @ z.T for z in map(_dummies, groups)]

    def parts(theta):
        v = np.eye(n) + sum(t * t * m for t, m in zip(theta, zz))
        c = np.linalg.cholesky(v)
        xs, ys = np.linalg.solve(c, x), np.linalg.solve(c, y)
        a = xs.T @ xs
        b = np.linalg.solve(a, xs.T @ ys)
        rss = ((ys - xs @ b) ** 2).sum()
        return 2 * np.log(np.diag(c)).sum() + np.linalg.slogdet(a)[1] + (n - k) * np.log(rss), b, rss / (n - k), v

    best = min((optimize.minimize(lambda t: parts(t)[0], [s] * len(zz), method="L-BFGS-B",
                                  bounds=[(0, 100)] * len(zz), options={"ftol": 1e-13, "gtol": 1e-8})
                for s in (0.05, 0.5, 1.5)), key=lambda r: r.fun)
    theta = np.where(best.x < 1e-4, 0, best.x)
    for i in range(len(theta)):         # the criterion is flat near 0, where the search can stop short: take 0 if it is as good
        trial = np.where(np.arange(len(theta)) == i, 0, theta)
        if parts(trial)[0] <= parts(theta)[0] + 1e-5:
            theta = trial
    _, beta, s2, v = parts(theta)
    vi = np.linalg.inv(v * s2)
    residual = s2 * vi @ (y - x @ beta) * scale          # given the random intercepts
    phi = np.linalg.inv(x.T @ vi @ x)
    proj = vi - vi @ x @ phi @ x.T @ vi
    g = [np.eye(n), *zz]
    r = range(len(g))
    pg = [proj @ m for m in g]
    w = np.linalg.pinv(np.array([[0.5 * (pg[i] * pg[j].T).sum() for j in r] for i in r]))
    vx = vi @ x
    p = [-vx.T @ m @ vx for m in g]
    q = [[vx.T @ g[i] @ vi @ g[j] @ vx for j in r] for i in r]
    adjusted = phi + 2 * phi @ sum(w[i, j] * (q[i][j] - p[i] @ phi @ p[j]) for i in r for j in r) @ phi
    out = {}
    for c, name in enumerate(names):
        t = np.array([(phi @ p[i] @ phi)[c, c] / phi[c, c] for i in r])
        ddf = 2 / (t @ w @ t)
        f = beta[c] ** 2 / adjusted[c, c]
        out[name] = {"b": beta[c] * scale / size[c], "se": np.sqrt(adjusted[c, c]) * scale / size[c],
                     "F": f, "ddf": ddf, "p": stats.f.sf(f, 1, ddf)}
    return {"coef": out, "sd": theta * np.sqrt(s2) * scale, "theta": theta, "residual_sd": np.sqrt(s2) * scale,
            "n": n, "residual": residual,
            "groups": [len(np.unique(np.asarray(gr))) for gr in groups]}


def glmm(y, x, names, group) -> dict:
    """Logistic mixed model with a random intercept, by the Laplace approximation of the likelihood
    (as lme4's glmer), with Wald tests from the Hessian of the deviance."""
    y, x = np.asarray(y, float), np.asarray(x, float)
    code, levels = pd.factorize(np.asarray(group))
    m, (n, k) = len(levels), x.shape
    qmat, rmat = np.linalg.qr(x)
    qmat, rmat = qmat * np.sqrt(n), rmat / np.sqrt(n)

    def deviance(par):
        eta0, u = qmat @ par[1:], np.zeros(m)
        for _ in range(100):
            mu = 1 / (1 + np.exp(-np.clip(eta0 + par[0] * u[code], -500, 500)))
            h = 1 + par[0] ** 2 * np.bincount(code, mu * (1 - mu), m)
            step = (par[0] * np.bincount(code, y - mu, m) - u) / h
            u = u + np.clip(step, -3, 3)
            if np.abs(step).max() < 1e-10:
                break
        eta = eta0 + par[0] * u[code]
        mu = 1 / (1 + np.exp(-np.clip(eta, -500, 500)))
        h = 1 + par[0] ** 2 * np.bincount(code, mu * (1 - mu), m)
        return -2 * (y * eta - np.logaddexp(0, eta)).sum() + (u ** 2).sum() + np.log(h).sum()

    bounds = [(0, None)] + [(-60, 60)] * k
    best = min((optimize.minimize(deviance, np.r_[s, np.zeros(k)], method="L-BFGS-B", bounds=bounds,
                                  options={"maxiter": 2000, "maxfun": 100000, "ftol": 1e-13, "gtol": 1e-7})
                for s in (0.3, 1.5)), key=lambda r: r.fun)
    par = best.x
    free = np.arange(k + 1) if par[0] > 1e-3 else np.arange(1, k + 1)
    e = np.eye(k + 1) * 1e-3
    hess = np.array([[(deviance(par + e[i] + e[j]) - deviance(par + e[i] - e[j]) - deviance(par - e[i] + e[j])
                       + deviance(par - e[i] - e[j])) / 4e-6 for j in free] for i in free])
    cov = np.linalg.pinv(hess / 2)[-k:, -k:]
    back = np.linalg.inv(rmat)
    beta, se = back @ par[1:], np.sqrt(np.diag(back @ cov @ back.T))
    z = beta / se
    separated = bool(np.abs(qmat @ par[1:]).max() > 30 or np.abs(par[1:]).max() > 59 or not np.isfinite(se).all())
    return {"coef": {nm: {"b": beta[i], "se": se[i], "z": z[i], "p": 2 * stats.norm.sf(abs(z[i]))} for i, nm in enumerate(names)},
            "sd": par[0], "n": n, "groups": m, "converged": bool(np.linalg.eigvalsh(hess).min() > 0) and not separated, "deviance": best.fun}


def design(columns: dict, terms: list[str]) -> np.ndarray:
    """Intercept and the named terms; "a:b" is a product of columns."""
    return np.column_stack([np.ones(len(columns["fam"]))]
                           + [np.prod([columns[c] for c in t.split(":")], axis=0) for t in terms])


# ---------------------------------------------------------------- observations and readings (Methods 2.8; O1 to O4)

EEG_READINGS = [(r, m, h) for r in ("kurtosis", "manual only") for m in ("left out", "interpolated")
                for h in ("power then mean", "mean then power")]
ECG_READINGS = ["flat segments left out", "participant with flat segments left out"]
SCALES = ["raw", "power standardized", "all standardized"]
MAIN = (("kurtosis", "left out", "power then mean"), "flat segments left out")


def observations(cleaned: list[dict], trials: pd.DataFrame, eeg=MAIN[0], ecg=MAIN[1], without=None) -> pd.DataFrame:
    """One row per participant and stimulus: the mean EEG power of each region and band and the mean
    ECG midF power over the trial's clicks, with its ratings. without: a (subject, click number) left out as well."""
    rows = []
    for c in cleaned:
        flat = c["ecg_sd"] < ECG_FLAT_UV
        if without is not None and without[0] == c["info"]["subject"]:
            flat = flat | (np.arange(len(flat)) == without[1])
        if not c["power"] or (ecg == ECG_READINGS[1] and (c["ecg_sd"] < ECG_FLAT_UV).any()):
            continue
        ok = c["clicks_ok"]
        position = np.cumsum(ok) - 1
        for t in trials[(trials.subject == c["info"]["subject"]) & trials.emotional].itertuples():
            use = [i for i in np.flatnonzero(np.isin(c["clicks"], t.clicks_held)) if ok[i] and not flat[i]]
            if use:
                rows.append({"subject": t.subject, "stimulus": t.stimulus, "familiarity": t.familiarity,
                             "arousal": t.arousal, "high": float(t.arousal > 5), "n_clicks": len(use),
                             "ecg": c["ecg_power"][use].mean(),
                             **{(r, b): c["power"][(*eeg[:2], r, b, eeg[2])][position[use]].mean()
                                for r in REGIONS for b in BANDS}})
    return pd.DataFrame(rows)


def scaled(obs: pd.DataFrame, region: str, band: str, scale: str) -> tuple[pd.DataFrame, dict]:
    """The model's columns under a reading of O1, and familiarity 1 to 5 on the same scale."""
    d = pd.DataFrame({"subject": obs.subject, "stimulus": obs.stimulus, "high": obs.high, "eeg": obs[(region, band)],
                      "ecg": obs.ecg, "fam": obs.familiarity}).dropna().reset_index(drop=True)
    m, s = d.fam.mean(), d.fam.std()
    marks = {"1": 1.0, "3": 3.0, "5": 5.0, "-1 SD": m - s, "mean": m, "+1 SD": m + s}
    if scale != "raw":
        for k in ("eeg", "ecg"):
            d[k] = (d[k] - d[k].mean()) / d[k].std()
    if scale == "all standardized":
        d["fam"] = (d.fam - m) / s
        marks = {k: (v - m) / s for k, v in marks.items()}
    return d, marks


def linear(obs, region, band, scale, terms=("ecg", "fam", "ecg:fam"), stimulus=False) -> dict:
    d, marks = scaled(obs, region, band, scale)
    fit = lmm(d.eeg, design(d, list(terms)), ["1", *terms], [d.subject] + ([d.stimulus] if stimulus else []))
    fit["marks"], fit["data"] = marks, d
    return fit


def logistic(obs, region, band, scale, terms=("ecg", "eeg", "fam", "ecg:eeg", "ecg:fam", "eeg:fam", "ecg:eeg:fam")) -> dict:
    d, marks = scaled(obs, region, band, scale)
    fit = glmm(d.high, design(d, list(terms)), ["1", *terms], d.subject)
    fit["marks"], fit["data"] = marks, d
    return fit


def slope(fit: dict, mark: str, of: str = "ecg") -> float:
    """Slope of `of` (ecg or eeg) at a familiarity, the other power at its mean."""
    b, d = {k: v["b"] for k, v in fit["coef"].items()}, fit["data"]
    f = fit["marks"][mark]
    other = "eeg" if of == "ecg" else "ecg"
    out = b.get(of, 0) + f * b.get(f"{of}:fam", 0)
    if "ecg:eeg" in b:
        out += d[other].mean() * (b["ecg:eeg"] + f * b.get("ecg:eeg:fam", 0))
    return out
