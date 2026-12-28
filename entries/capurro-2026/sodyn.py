"""Loading and measures for Capurro et al. (2026), doi:10.1093/pnasnexus/pgag108.

Dataset 3 of the paper is PHYSIONET sleep-edfx version 1.0.0 (doi:10.13026/c2x676). Dataset 2 is OpenNeuro
ds005555 snapshot 1.1.0, and the elderly half of dataset 1 is OSF b6afs. Files are read into memory from
the archives and checked against the archives' SHA-256 (the git blob id for the text files of OpenNeuro); nothing is
written to disk.

Where the parameters come from. "P1" to "P8", "T1" to "T4" and "O1" to "O13" are the pipeline steps, tests
and open details at the head of claims/capurro-2026.yaml, which cites the paper for each. Choices made here:

- Night (O1). The second night is the main reading, the first the other reading.
- End of the night (O2). The main sleep period ends at the last sleep epoch before the first stretch of
  NAP_GAP_H hours without sleep after lights off. ASSUMPTION: the paper gives no rule. In the recordings used no gap
  lies between 92 and 314 minutes, so every limit in that range gives the same result.
- Positive peak (P3). "An unspecified positive peak amplitude" (Methods, SO detection) is passed to YASA as no
  limit. YASA's default (10 uV) is a variant.
- Channel of dataset 2 (O12). The choice is not listed. For the young adults, match_channels finds the one choice that gives
  their column of Table S7. For the elderly adults every choice is run. ASSUMPTION. cleaner_channel, an automatic rule, is
  another reading, and is used where datasets 1 and 2 enter the pooled variants.
- Randomization (O10). A marker closer than 0.5 s to the one before it is drawn again. Standard choice.
- Welch blocks (Methods, power analysis) are taken within unbroken runs of a stage. Standard choice.
"""
import contextlib
import hashlib
import io
import re
import time
import warnings
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime

import mne
import numpy as np
import pandas as pd
import requests
import yasa
from scipy import optimize, special, stats

mne.set_log_level("ERROR")
yasa_log = __import__("logging").getLogger("yasa")
yasa_log.setLevel("CRITICAL")

SLUG, VERSION = "sleep-edfx", "1.0.0"
# The public bucket to which https://physionet.org/files/sleep-edfx/1.0.0/<path> redirects (docs/archives/physionet.md)
PN = f"https://physionet-open.s3.amazonaws.com/{SLUG}/{VERSION}/"
SUMS_SHA256 = "1bc88e19e2e921f7851d7cf61e31ceb8f6d670211ca546a323e9db5a77525edf"  # targets/physionet.json
ON_ID, ON_TAG = "ds005555", "1.1.0"
OSF_ID = "b6afs"

# Table S15 of the supplement: the subjects of each dataset.
DS3 = {"young": [*range(0, 13), *range(14, 20)], "elderly": [*range(40, 60), 77]}
DS2 = {"young": [1, 2, 3, 5, 11, 14, 25, 26, 28, 29, 44, 46, 48, 49, 104, 105, 106, 108, 122, 123, 126, 127, 128],
       "elderly": [17, 19, 21, 32, 37, 39, 40, 41, 50, 54, 91, 109, 110, 111, 120, 121]}
PTP_MIN = {"young": 75, "elderly": 60}  # uV, Methods, SO detection
EPOCH = 30.0
NAP_GAP_H = 2.0
STAGES = {"NREM": (2, 3), "stage 2": (2,), "SWS": (3,)}
BANDS = {"SO": (0.5, 1), "delta": (1, 4), "theta": (4, 8), "fast spindle": (12, 15)}
FEATURES = ["PTP", "ValNegPeak", "ValPosPeak", "Slope", "SlopeNeg", "Duration", "Frequency"]


# ---------------------------------------------------------------- reading
def get(url, tries=5):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def checked(url, sha256):
    data = get(url)
    found = hashlib.sha256(data).hexdigest()
    if found != sha256:
        raise OSError(f"{url}: SHA-256 {found}, expected {sha256}")
    return data


def physionet_files():
    text = checked(PN + "SHA256SUMS.txt", SUMS_SHA256).decode()
    return {p: s for s, p in (line.split(maxsplit=1) for line in text.splitlines())}


def git_checked(f):
    """A file OpenNeuro keeps in git, checked against its git blob id."""
    data = get(f["urls"][0])
    if hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest() != f["id"]:
        raise OSError(f"{f['filename']}: git blob hash differs")
    return data


def openneuro_files():
    query = '{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename id size urls}}}' % (ON_ID, ON_TAG)
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"]}


def osf_files():
    out = {}

    def walk(url, path):
        while url:
            page = requests.get(url, timeout=60)
            page.raise_for_status()
            page = page.json()
            for item in page["data"]:
                a = item["attributes"]
                if a["kind"] == "folder":
                    walk(item["relationships"]["files"]["links"]["related"]["href"], path + a["name"] + "/")
                else:
                    out[path + a["name"]] = {"url": item["links"]["download"] + "?version=1", "size": a["size"],
                                             "sha256": a["extra"]["hashes"]["sha256"], "version": a["current_version"]}
            url = page["links"].get("next")

    walk(f"https://api.osf.io/v2/nodes/{OSF_ID}/files/osfstorage/", "")
    return out


def edf_header(b):
    n = int(b[252:256])
    fields, at = {}, 256
    for name, width in (("label", 16), ("transducer", 80), ("unit", 8), ("pmin", 8), ("pmax", 8), ("dmin", 8),
                        ("dmax", 8), ("prefilter", 80), ("nsamp", 8), ("reserved", 32)):
        fields[name] = [b[at + i * width:at + (i + 1) * width].decode("latin-1").strip() for i in range(n)]
        at += n * width
    start = datetime.strptime(b[168:184].decode(), "%d.%m.%y%H.%M.%S")
    return {"start": start, "bytes": int(b[184:192]), "kind": b[192:236].decode("latin-1").strip(),
            "records": int(b[236:244]), "record_s": float(b[244:252]), **fields}


def edf_signals(b, channels):
    """The named signals of an EDF file, in physical units, with the sampling rate and the header."""
    h = edf_header(b)
    nsamp = np.array([int(x) for x in h["nsamp"]])
    edge = np.r_[0, np.cumsum(nsamp)]
    raw = np.frombuffer(b, "<i2", offset=h["bytes"])
    n_rec = min(h["records"], len(raw) // edge[-1]) if h["records"] > 0 else len(raw) // edge[-1]
    raw = raw[:n_rec * edge[-1]].reshape(n_rec, edge[-1])
    out = {}
    for ch in channels:
        i = h["label"].index(ch)
        dmin, dmax, pmin, pmax = (float(h[k][i]) for k in ("dmin", "dmax", "pmin", "pmax"))
        scale = {"uV": 1.0, "mV": 1e3, "V": 1e6}[h["unit"][i]]
        out[ch] = ((raw[:, edge[i]:edge[i + 1]].ravel() - dmin) * (pmax - pmin) / (dmax - dmin) + pmin) * scale
    return out, nsamp[h["label"].index(channels[0])] / h["record_s"], h


def edf_annotations(b):
    found = re.findall(rb"\+(\d+(?:\.\d+)?)\x15(\d+(?:\.\d+)?)\x14([^\x14]*)\x14", b[edf_header(b)["bytes"]:])
    return [(float(a), float(d), c.decode()) for a, d, c in found]


RK = {"W": 0, "1": 1, "2": 2, "3": 3, "4": 3, "R": 4}  # S3 and S4 merged (Methods, Dataset 3); M and ? are -1


def sc_hypnogram(annotations):
    epochs = np.concatenate([np.full(int(round(d / EPOCH)), RK.get(c[-1], -1)) for _, d, c in annotations])
    return epochs.astype(int)


# ---------------------------------------------------------------- signal
def runs_of(mask):
    """Number of the unbroken run each True element is in, -1 elsewhere."""
    m = np.asarray(mask, bool)
    return np.where(m, np.cumsum(np.r_[m[0], m[1:] & ~m[:-1]]) - 1, -1)


def detect(x, sf, hyp_samples, ptp_min, amp_pos=(None, None)):
    if not np.isin(hyp_samples, (2, 3)).any():
        return pd.DataFrame({c: pd.Series(dtype=float) for c in ["t", "stage", "epoch", *FEATURES]})
    with contextlib.redirect_stderr(io.StringIO()):  # YASA's filter call prints a progress line of joblib
        found = yasa.sw_detect(x, sf, hypno=hyp_samples, include=(2, 3), freq_sw=(0.3, 1.5), dur_neg=(0.3, 1.5),
                               dur_pos=(0.1, 1), amp_neg=(40, None), amp_pos=amp_pos, amp_ptp=(ptp_min, np.inf),
                               remove_outliers=False)
    columns = ["t", "stage", "epoch", *FEATURES]
    if found is None:
        return pd.DataFrame({c: pd.Series(dtype=float) for c in columns})
    d = found.summary().sort_values("NegPeak", ignore_index=True)
    d["SlopeNeg"] = d.ValNegPeak.abs() / (d.MidCrossing - d.NegPeak)  # the Fig. 5 legend's slope (O11)
    d["t"], d["stage"], d["epoch"] = d.NegPeak, d.Stage.astype(int), (d.NegPeak // EPOCH).astype(int)
    return d[columns]


def power(x, sf, hyp):
    """Band power per stage: Welch, 10-s Hann blocks with 50% overlap, area under the PSD."""
    out, spe, n = {}, int(EPOCH * sf), int(10 * sf)
    for name, codes in (("stage 2", (2,)), ("SWS", (3,)), ("REM", (4,))):
        run = runs_of(np.isin(hyp, codes))
        total, blocks = 0, 0
        for r in range(run.max() + 1):
            e = np.where(run == r)[0]
            seg = x[e[0] * spe:(e[-1] + 1) * spe]
            if len(seg) < n:
                continue
            psd, freqs = mne.time_frequency.psd_array_welch(seg, sf, fmin=0, fmax=35, n_fft=n, n_overlap=n // 2,
                                                            window="hann", average=None, verbose="ERROR")
            total, blocks = total + psd.sum(-1), blocks + psd.shape[-1]
        for band, (lo, hi) in BANDS.items():
            if blocks:
                k = (freqs >= lo - 1e-9) & (freqs <= hi + 1e-9)
                out[name, band] = np.trapezoid(total[k] / blocks, freqs[k])
            else:
                out[name, band] = np.nan
    return out


def process(signals, sf, hyp, group):
    """Filter (P1), detect (P3) and measure power for each channel. `hyp` has a stage code per 30-s epoch."""
    n_ep = min(len(hyp), int(len(next(iter(signals.values()))) / (sf * EPOCH)))
    hyp, spe, out = np.asarray(hyp[:n_ep]), int(EPOCH * sf), {}
    for ch, x in signals.items():
        y = mne.filter.filter_data(x, sf, 0.3, 35, method="fir", phase="zero")
        cut = y[:n_ep * spe].reshape(n_ep, spe)
        swing = np.ptp(cut, axis=1)[np.isin(hyp, (2, 3))]
        full = np.full(len(y), -1)
        full[:n_ep * spe] = np.repeat(hyp, spe)
        out[ch] = {"so": detect(y, sf, full, PTP_MIN[group]),
                   "so_75": detect(y, sf, full, 75),
                   "so_pos10": detect(y, sf, full, PTP_MIN[group], amp_pos=(10, None)),
                   "power": power(y, sf, hyp), "nrem_swing": swing,
                   "epoch_sd": cut.std(axis=1)}
    return hyp, out


def main_sleep_end(hyp):
    """Index after the last sleep epoch of the main sleep period (O2a)."""
    s = np.where(np.asarray(hyp) > 0)[0]
    far = np.where(np.diff(s) * EPOCH > NAP_GAP_H * 3600)[0]
    return int(s[far[0]] + 1) if len(far) else int(s[-1] + 1)


def _load_ds3(job):
    subject, night, group, psg, hyp_file, sha_p, sha_h, lights = job
    x, sf, h = edf_signals(checked(PN + psg, sha_p), ["EEG Fpz-Cz"])
    hb = checked(PN + hyp_file, sha_h)
    scored = sc_hypnogram(edf_annotations(hb))
    start = h["start"]
    off = ((lights.hour * 60 + lights.minute) - (start.hour * 60 + start.minute)) % 1440 * 60
    hyp = scored.copy()
    hyp[:int(off // EPOCH)] = -9  # before lights off: outside the analysis
    hyp, channels = process({"Fpz-Cz": x["EEG Fpz-Cz"]}, sf, hyp, group)
    return {"dataset": 3, "subject": f"SC4{subject:02d}", "person": f"SC4{subject:02d}", "night": night, "group": group,
            "sf": sf, "hyp": hyp, "first": int(off // EPOCH), "main_end": main_sleep_end(np.where(hyp == -9, 0, hyp)),
            "channels": channels, "lights_off_h": off / 3600, "hours": len(x["EEG Fpz-Cz"]) / sf / 3600,
            "same_start": h["start"] == edf_header(hb)["start"], "scored": scored,
            "prefilter": h["prefilter"][h["label"].index("EEG Fpz-Cz")], "files": {psg: sha_p, hyp_file: sha_h}}


def _load_ds2(job):
    number, group, person, edf, events = job
    sha = re.search(r"--([0-9a-f]{64})", edf["id"]).group(1)
    x, sf, h = edf_signals(checked(edf["urls"][0], sha), ["PSG_C3", "PSG_C4"])
    text = git_checked(events)
    table = pd.read_csv(io.BytesIO(text), sep="\t")
    if not np.allclose(table.onset, np.arange(len(table)) * EPOCH):
        raise ValueError(f"{events['filename']}: epochs are not consecutive")
    hyp = np.where(table.stage_hum.isin([0, 1, 2, 3, 4]), table.stage_hum, -1).astype(int)
    hyp, channels = process({"C3": x["PSG_C3"], "C4": x["PSG_C4"]}, sf, hyp, group)
    return {"dataset": 2, "subject": f"sub-{number}", "person": f"pid-{person}", "night": 0, "group": group, "sf": sf,
            "hyp": hyp, "first": 0, "main_end": len(hyp), "channels": channels, "scored": hyp,
            "files": {edf["filename"]: sha, events["filename"]: hashlib.sha256(text).hexdigest()}}


def _load_ds1(job):
    subject, parts = job
    hyps, stages, channels, t0, end = [], [], {}, None, 0
    for edf, scoring in parts:  # a recording interrupted by an awakening is in two files (Methods, Dataset 1)
        x, sf, h = edf_signals(checked(edf["url"], edf["sha256"]), ["C3", "C4"])
        table = np.loadtxt(io.BytesIO(checked(scoring["url"], scoring["sha256"])), dtype=int, ndmin=2)
        # Codes 0 to 4 and 8, without a key: 3 is SWS (S3 and S4 were scored together, Methods, Dataset 1), 4 is
        # read as REM and 8 as movement; the second column marks epochs with artifacts.
        code = pd.Series(table[:, 0]).map({0: 0, 1: 1, 2: 2, 3: 3, 4: 4}).fillna(-1).astype(int).to_numpy()
        hyp = np.where((table[:, 1] != 0) & np.isin(code, (2, 3)), -1, code) if table.shape[1] > 1 else code
        hyp, found = process(x, sf, hyp, "elderly")
        t0 = t0 or h["start"]
        shift = int(round((h["start"] - t0).total_seconds() / EPOCH))
        for kept, h1 in ((hyps, hyp), (stages, code[:len(hyp)])):
            kept.append(np.zeros(max(shift - end, 0), int))  # the time between the two files counts as wake
            kept.append(h1)
        end = shift + len(hyp)
        for ch, f in found.items():
            for key in ("so", "so_75", "so_pos10"):
                f[key]["t"] += shift * EPOCH
                f[key]["epoch"] += shift
            if ch in channels:
                channels[ch]["nrem_swing"] = np.r_[channels[ch]["nrem_swing"], f["nrem_swing"]]
                for key in ("so", "so_75", "so_pos10"):
                    channels[ch][key] = pd.concat([channels[ch][key], f[key]], ignore_index=True)
            else:
                channels[ch] = f
    hyp = np.concatenate(hyps)
    return {"dataset": 1, "subject": subject, "person": subject, "night": 0, "group": "elderly", "sf": sf, "hyp": hyp,
            "first": 0, "main_end": len(hyp), "channels": channels, "scored": hyp, "stages": np.concatenate(stages),
            "n_files": len(parts), "files": {}}


def jobs_ds3():
    files = physionet_files()
    table = pd.read_excel(io.BytesIO(checked(PN + "SC-subjects.xls", files["SC-subjects.xls"])))
    lights = {(r.subject, r.night): r.LightsOff for r in table.itertuples()}
    jobs = []
    for group, subjects in DS3.items():
        for s in subjects:
            for night in (1, 2):
                psg = [p for p in files if p.startswith(f"sleep-cassette/SC4{s:02d}{night}") and p.endswith("PSG.edf")]
                hyp = [p for p in files if p.startswith(f"sleep-cassette/SC4{s:02d}{night}") and p.endswith("Hypnogram.edf")]
                if psg:
                    jobs.append((s, night, group, psg[0], hyp[0], files[psg[0]], files[hyp[0]], lights[s, night]))
    return jobs, table


def jobs_ds2():
    files = openneuro_files()
    table = pd.read_csv(io.BytesIO(git_checked(files["participants.tsv"])), sep="\t").set_index("participant_id")
    stem = "sub-{0}/eeg/sub-{0}_task-Sleep_acq-psg_{1}"
    return [(n, g, table.pid[f"sub-{n}"], files[stem.format(n, "eeg.edf")], files[stem.format(n, "events.tsv")])
            for g, numbers in DS2.items() for n in numbers], table


def jobs_ds1():
    files, parts = osf_files(), {}
    for path, f in files.items():
        if path.endswith("_recording.edf"):
            when = re.search(r"_(\d+-\d+-\d+_\d+-\d+-\d+)_recording", path).group(1)
            parts.setdefault(path.split("/")[1], []).append(
                (datetime.strptime(when, "%Y-%m-%d_%H-%M-%S"), f, files[path.replace("_recording.edf", "_scoring.txt")]))
    table = pd.read_csv(io.BytesIO(checked(files["metadata/participants.csv"]["url"],
                                           files["metadata/participants.csv"]["sha256"])))
    return [(s, [(e, t) for _, e, t in sorted(p, key=lambda q: q[0])]) for s, p in sorted(parts.items())], table, files


def cleaner_channel(rec, limit=500.0):
    """The channel with fewer NREM epochs that swing more than `limit` uV, then the smaller median swing. A stand-in
    for "the best-quality central channel (C3 or C4) was selected for each subject based on visual inspection" (Methods,
    Preprocessing; O12), a choice the paper does not list. Table S7 speaks against it for dataset 2."""
    return min(rec["channels"], key=lambda c: ((rec["channels"][c]["nrem_swing"] > limit).sum(),
                                               np.median(rec["channels"][c]["nrem_swing"])))


def channel_assignments(n):
    """All 2^n choices of one of two channels for n recordings, as rows of 0 and 1."""
    return (np.arange(2 ** n)[:, None] >> np.arange(n)) & 1


def match_channels(counts, mean, sem, tol=0.00051, near=0.002):
    """The channel choices under which a group's train-length table comes out as printed (O12).

    `counts` is recordings x 2 channels x lengths; `mean` and `sem` are the printed columns of Table S7. Every one of the
    2^n choices is tried. A recording without a train on the chosen channel is left out, as in P5. `tol` is half the last
    printed digit. Returns the choices whose means are all within `near` of the table (1 is the second channel), a table that
    says for each whether its means and its SEMs agree to the printed digit, and counts over all choices."""
    counts = np.asarray(counts, float)
    n, total = len(counts), counts.sum(-1, keepdims=True)
    p = np.divide(counts, total, out=np.zeros_like(counts), where=total > 0)
    terms, k = np.concatenate([p, p ** 2, total > 0], -1), counts.shape[-1]

    def sums(part):
        out = np.zeros((1, terms.shape[-1]))
        for i in part:
            out = np.concatenate([out + terms[i, 0], out + terms[i, 1]])  # recording i is bit i of the row number
        return out

    first, found = sums(range(n // 2)), []
    tally = {"choices": 2 ** n, "means agree": 0, "SEMs agree": 0, "both agree": 0, "means near": 0}
    for j, rest in enumerate(sums(range(n // 2, n))):
        t = first + rest
        with np.errstate(divide="ignore", invalid="ignore"):
            m = t[:, :k] / t[:, -1:]
            s = np.sqrt(np.maximum(t[:, k:2 * k] / t[:, -1:] - m ** 2, 0) / (t[:, -1:] - 1))
        off = np.abs(m - mean).max(1)
        a, close, b = off <= tol, off <= near, (np.abs(s - sem) <= tol).all(1)
        for key, v in zip(list(tally)[1:], (a, b, a & b, close)):
            tally[key] += int(v.sum())
        found += [((j << (n // 2)) + int(q), bool(a[q]), bool(b[q])) for q in np.flatnonzero(close)]
    bits = np.array([[(q >> i) & 1 for i in range(n)] for q, _, _ in found], int).reshape(-1, n)
    return bits, pd.DataFrame([f[1:] for f in found], columns=["means", "sems"], dtype=bool), tally


def dirichlet_cells(mean_log, n):
    """dirichlet_cell for many samples at once, by Newton's method: `mean_log` is samples x lengths, `n` the size of each.
    Returns log alphas and their variances."""
    mean_log, n = np.asarray(mean_log, float), np.broadcast_to(np.asarray(n, float), len(mean_log))
    a = np.full(mean_log.shape, 0.5)
    for _ in range(200):
        g = special.digamma(a.sum(1, keepdims=True)) - special.digamma(a) + mean_log
        q, z = -special.polygamma(1, a), special.polygamma(1, a.sum(1, keepdims=True))
        step = (g - (g / q).sum(1, keepdims=True) / (1 / z + (1 / q).sum(1, keepdims=True))) / q
        new = a - step
        new = np.where(new > 0, new, a / 4)
        done = np.abs(new / a - 1).max() < 1e-10
        a = new
        if done:
            break
    else:
        raise RuntimeError("Dirichlet fit did not converge")
    d, z = a ** 2 * special.polygamma(1, a), special.polygamma(1, a.sum(1))  # the information n (diag(d) - z a a')
    var = (1 / d + (a / d) ** 2 * (z / (1 - z * (a ** 2 / d).sum(1)))[:, None]) / n[:, None]
    return np.log(a), var


def dirichlet_choices(fixed, options, bits):
    """dirichlet_group for one fixed group against the other group under every channel choice in `bits`. `fixed` is
    subjects x lengths; `options` is recordings x 2 channels x lengths, nan where a channel has no train. Returns the
    coefficients (fixed minus other), their p-values and the other group's means, one row per choice."""
    i, k, has = np.arange(options.shape[0]), options.shape[2], ~np.isnan(options[..., 0])
    size, filled = has[i, bits].sum(1), np.where(np.isnan(options), 0, options)
    b, var = np.empty((len(bits), k)), np.empty((len(bits), k))
    for m in np.unique(size):
        w, n = size == m, len(fixed) + m
        inside = lambda p: (p * (n - 1) + 1 / k) / n  # the transformation of dirichlet_group; the data have zeros
        la, cov = dirichlet_cell(inside(fixed))
        logs = np.where(has[..., None], np.log(inside(filled)), 0)
        lb, vb = dirichlet_cells(logs[i, bits[w]].sum(1) / m, m)
        b[w], var[w] = la - lb, np.diag(cov) + vb
    return b, 2 * stats.norm.sf(np.abs(b / np.sqrt(var))), filled[i, bits].sum(1) / size[:, None]


def density_choices(cons, density, young):
    """density_model for many channel choices at once, one row per choice. Returns b and p (columns intercept, density,
    group, density x group)."""
    d, g = density - density.mean(1, keepdims=True), np.broadcast_to(np.asarray(young, float), density.shape)
    X = np.stack([np.ones_like(d), d, g, d * g], -1)
    inv = np.linalg.inv(np.einsum("nij,nik->njk", X, X))
    b = np.einsum("njk,nik,ni->nj", inv, X, cons)
    res, df = cons - np.einsum("nij,nj->ni", X, b), d.shape[1] - 4
    se = np.sqrt(np.einsum("njj->nj", inv) * (res ** 2).sum(1)[:, None] / df)
    return b, 2 * stats.t.sf(np.abs(b / se), df)


def _run(task):
    warnings.filterwarnings("ignore")
    kind, job = task
    return {1: _load_ds1, 2: _load_ds2, 3: _load_ds3}[kind](job)


def load(tasks, workers=4):
    with ProcessPoolExecutor(workers) as pool:
        return list(pool.map(_run, tasks))


# ---------------------------------------------------------------- temporal structure
def window(rec, end="main"):
    """Stage codes of the analysed epochs: lights off to the end of the night (O2)."""
    hyp = rec["hyp"].copy()
    if end == "main":
        hyp[rec["main_end"]:] = -9
    return hyp


def structure(t, delta=2.0, run=None):
    """Isolated flag per SO, train lengths and ISOIs (P4). `run`: SOs in different runs are not neighbours (O6b)."""
    t = np.asarray(t, float)
    gap = np.diff(t)
    if run is not None:
        gap = np.where(np.diff(run) == 0, gap, np.inf)
    near = gap <= delta  # isolated means more than delta from both neighbours
    consecutive = np.r_[False, near] | np.r_[near, False] if len(t) else np.zeros(0, bool)
    edges = np.flatnonzero(np.diff(np.r_[0, near.astype(int), 0]))
    return ~consecutive, edges[1::2] - edges[::2] + 1, gap[np.isfinite(gap)]


class Night:
    """One subject's SOs in the analysed stages, under one reading."""

    def __init__(self, rec, channel=None, stages="NREM", end="main", breaks="clock", table="so"):
        self.rec, self.group = rec, rec["group"]
        hyp, codes = window(rec, end), STAGES[stages]
        so = rec["channels"][channel or next(iter(rec["channels"]))][table]
        self.so = so[np.isin(so.stage, codes) & (hyp[so.epoch.astype(int)] == so.stage)]
        self.t = self.so.t.to_numpy()
        self.hyp, self.ok = hyp, np.isin(hyp, codes)
        self.minutes = self.ok.sum() * EPOCH / 60
        self.run = runs_of(self.ok) if breaks == "runs" else None

    def classify(self, delta=2.0, t=None):
        t = self.t if t is None else t
        run = None if self.run is None else self.run[(t // EPOCH).astype(int)]
        return structure(t, delta, run)

    def isolated(self, delta=2.0, t=None):
        iso = self.classify(delta, t)[0]
        return iso.mean() if len(iso) else np.nan

    def trains(self, longest, t=None):
        """Proportion of trains of each length from 2 to `longest` (nan without a train)."""
        lengths = self.classify(2.0, t)[1]
        lengths = lengths[lengths <= longest]
        count = np.bincount(lengths, minlength=longest + 1)[2:].astype(float)
        return count / count.sum() if count.sum() else np.full(longest - 1, np.nan)

    def longest(self):
        lengths = self.classify()[1]
        return int(lengths.max()) if len(lengths) else 0

    @property
    def density(self):
        return len(self.t) / self.minutes if self.minutes else np.nan

    def randomized(self, rng):
        """Markers placed at random in each stage's epochs, the count per stage kept, at least 0.5 s apart (P7)."""
        stage = self.so.stage.to_numpy().astype(int)
        epochs = {c: np.where(self.hyp == c)[0] for c in np.unique(stage)}

        def draw(codes):
            out = rng.uniform(0, EPOCH, len(codes))
            for c, e in epochs.items():
                m = codes == c
                out[m] += rng.choice(e, m.sum()) * EPOCH
            return out

        t = draw(stage)
        for _ in range(1000):
            order = np.argsort(t)
            t, stage = t[order], stage[order]
            bad = np.r_[False, np.diff(t) < 0.5]
            if not bad.any():
                return t
            t[bad] = draw(stage[bad])
        raise RuntimeError("no placement with intervals of at least 0.5 s")

    def epochs(self, how="night"):
        """SO count and consecutive proportion of every analysed epoch that has an SO (P8, O8)."""
        e = self.so.epoch.to_numpy().astype(int)
        if how == "night":
            cons = ~self.classify()[0]
        else:
            cons = ~structure(self.t, 2.0, e)[0]
        d = pd.DataFrame({"e": e, "c": cons}).groupby("e").c.agg(["size", "mean"])
        return d["size"].to_numpy(), d["mean"].to_numpy()


def architecture(rec, end="main"):
    """Sleep structure from the hypnogram (Methods, Sleep structure); TST (a) in sleep stages, (b) onset to end (O9).
    Epochs of dataset 1 marked as artifacts are left out of the EEG measures and keep their stage here."""
    hyp = rec["stages"] if "stages" in rec else window(rec, end)
    on = np.where(hyp == 2)[0][0]
    last = np.where(hyp > 0)[0][-1]
    h = hyp[on:last + 1]
    m = {f"stage {k}": (h == c).sum() / 2 for k, c in ((1, 1), (2, 2), ("REM", 4), ("SWS", 3))}
    prev, now = h[:-1], h[1:]
    sleep = np.isin(prev, (2, 3, 4))
    wakes, to1 = int((sleep & (now == 0)).sum()), int((sleep & (now == 1)).sum())
    tst_a, tst_b = (h > 0).sum() / 2, len(h) / 2
    return {"TST": tst_b, "TST in stages": tst_a, "stage 1": m["stage 1"], "stage 2": m["stage 2"], "SWS": m["stage SWS"],
            "REM": m["stage REM"], "NREM": m["stage 2"] + m["stage SWS"], "WASO": (h == 0).sum() / 2,
            "awakenings": wakes, "SFI": (wakes + to1) / (tst_b / 60),
            "stage 2 share": 100 * m["stage 2"] / (m["stage 2"] + m["stage SWS"])}


# ---------------------------------------------------------------- tests
def squeeze(y):
    """Proportions into (0, 1), as the beta regression paper the Methods cite does (O4)."""
    y = np.asarray(y, float)
    return (y * (len(y) - 1) + 0.5) / len(y)


def beta_mixed(y, X, subject):
    """T1. Beta regression (logit mean, constant precision) with a random intercept per `subject`, by maximum
    likelihood with the Laplace approximation, as glmmTMB fits it. Returns coefficients, z, p and the intercept's SD."""
    y, X = np.asarray(y, float), np.asarray(X, float)
    _, g = np.unique(subject, return_inverse=True)
    ystar, n_g = special.logit(y), g.max() + 1

    def terms(eta, phi):
        mu = np.clip(special.expit(eta), 1e-9, 1 - 1e-9)
        a, b, w = mu * phi, (1 - mu) * phi, mu * (1 - mu)
        ll = special.gammaln(phi) - special.gammaln(a) - special.gammaln(b) + (a - 1) * np.log(y) + (b - 1) * np.log1p(-y)
        d = ystar - special.digamma(a) + special.digamma(b)
        g1 = phi * w * d
        g2 = phi * w * (1 - 2 * mu) * d - (phi * w) ** 2 * (special.polygamma(1, a) + special.polygamma(1, b))
        return ll, g1, g2

    def nll(par):
        beta, phi, sd = par[:-2], np.exp(par[-2]), np.exp(par[-1])
        fixed, v = X @ beta, np.zeros(n_g)  # random intercept = sd * v, v standard normal
        for _ in range(100):
            _, g1, g2 = terms(fixed + sd * v[g], phi)
            grad = sd * np.bincount(g, g1, n_g) - v
            curv = sd ** 2 * np.bincount(g, np.minimum(g2, 0), n_g) - 1
            step = np.clip(grad / curv, -2, 2)
            v = v - step
            if np.abs(step).max() < 1e-10:
                break
        ll, _, g2 = terms(fixed + sd * v[g], phi)
        curv = 1 - sd ** 2 * np.bincount(g, g2, n_g)
        return -(ll.sum() - 0.5 * (v ** 2).sum() - 0.5 * np.log(np.maximum(curv, 1e-9)).sum())

    start = np.linalg.lstsq(X, ystar, rcond=None)[0]
    best = None
    for logphi in (1.0, 3.0):
        for logsd in (-3.0, -0.5):
            fit = optimize.minimize(nll, np.r_[start, logphi, logsd], method="L-BFGS-B",
                                    bounds=[(-20, 20)] * len(start) + [(-3, 9), (-6, 2)])
            if best is None or fit.fun < best.fun - 1e-7:
                best = fit
    k = len(start) + 1  # the SE is taken at the fitted intercept SD, which can sit at zero
    par, hess, step = best.x, np.zeros((k, k)), 1e-3

    def at(i, j, a, b):
        p = par.copy()
        p[i] += a
        p[j] += b
        return nll(p)

    for i in range(k):
        for j in range(i, k):
            hess[i, j] = hess[j, i] = (at(i, j, step, step) - at(i, j, step, -step) - at(i, j, -step, step)
                                       + at(i, j, -step, -step)) / (4 * step ** 2)
    se = np.sqrt(np.diag(np.linalg.inv(hess)))[:-1]
    z = par[:-2] / se
    return {"b": par[:-2], "z": z, "p": 2 * stats.norm.sf(np.abs(z)), "sd": float(np.exp(par[-1])),
            "phi": float(np.exp(par[-2]))}


def beta_group(y, young, subject, reading="a"):
    """T1 of a consecutive (or other) proportion on group, elderly the reference, under O4's readings."""
    ok = ~np.isnan(np.asarray(y, float))
    y, young, subject = np.asarray(y, float)[ok], np.asarray(young, float)[ok], np.asarray(subject)[ok]
    if reading == "a":
        fit = beta_mixed(squeeze(y), np.c_[np.ones(len(y)), young], subject)
    else:  # two rows per subject, the consecutive type the reference
        two = squeeze(np.r_[y, 1 - y])
        kind, g = np.r_[np.zeros(len(y)), np.ones(len(y))], np.r_[young, young]
        fit = beta_mixed(two, np.c_[np.ones(len(two)), g, kind, g * kind], np.r_[subject, subject])
    return {"b": float(fit["b"][1]), "z": float(fit["z"][1]), "p": float(fit["p"][1]), "sd": fit["sd"]}


def dirichlet_cell(P):
    """Maximum-likelihood log alphas of a Dirichlet sample and their covariance."""
    n, k = P.shape
    mean_log = np.log(P).mean(0)

    def f(la):
        a = np.exp(la)
        value = -n * (special.gammaln(a.sum()) - special.gammaln(a).sum() + ((a - 1) * mean_log).sum())
        return value, -n * a * (special.digamma(a.sum()) - special.digamma(a) + mean_log)

    fit = optimize.minimize(f, np.zeros(k), jac=True, method="BFGS", options={"gtol": 1e-6, "maxiter": 5000})
    a = np.exp(fit.x)
    info = n * (np.diag(a ** 2 * special.polygamma(1, a)) - np.outer(a, a) * special.polygamma(1, a.sum()))
    return fit.x, np.linalg.inv(info)


def dirichlet_group(P, young, dataset=None):
    """T2. Dirichlet regression, common parameterization, elderly the reference: one group coefficient per length on
    log alpha. With group (and dataset, observed the reference) the only predictors the model is saturated, so each
    cell is fitted on its own and the coefficient is a difference of log alphas. Zeros are moved inside by
    DirichletReg's own default transformation, (y(n - 1) + 1/k)/n. With `dataset`, the interaction."""
    P, young = np.asarray(P, float), np.asarray(young, bool)
    ok = ~np.isnan(P).any(1)
    P, young = P[ok], young[ok]
    n, k = P.shape
    if (P <= 0).any() or (P >= 1).any():
        P = (P * (n - 1) + 1 / k) / n
    if dataset is None:
        cells = [(1, young), (-1, ~young)]
    else:
        r = np.asarray(dataset, bool)[ok]
        cells = [(1, young & r), (-1, ~young & r), (-1, young & ~r), (1, ~young & ~r)]
    b, var = np.zeros(k), np.zeros(k)
    for sign, m in cells:
        la, cov = dirichlet_cell(P[m])
        b, var = b + sign * la, var + np.diag(cov)
    z = b / np.sqrt(var)
    return b, z, 2 * stats.norm.sf(np.abs(z))


def ols(y, columns):
    """T3. Ordinary least squares; `columns` maps names to predictors."""
    X = np.column_stack([np.ones(len(y)), *columns.values()])
    y = np.asarray(y, float)
    b, *_ = np.linalg.lstsq(X, y, rcond=None)
    res, df = y - X @ b, len(y) - X.shape[1]
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * (res @ res) / df)
    t = b / se
    table = pd.DataFrame({"b": b, "se": se, "t": t, "p": 2 * stats.t.sf(np.abs(t), df)}, index=["intercept", *columns])
    return table, df, 1 - (res @ res) / ((y - y.mean()) ** 2).sum()


def density_model(cons, density, young):
    d = np.asarray(density, float) - np.mean(density)
    g = np.asarray(young, float)
    return ols(cons, {"density": d, "group": g, "density x group": d * g})
