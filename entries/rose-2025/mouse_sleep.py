"""Loading of OPENNEURO:ds006366 and the sleep staging of Rose et al. (2025).

Reads the BIDS files of the pinned snapshot 1.0.1 into memory (nothing is written to disk), fetches
the published U-Sleep weights at a pinned commit, and computes, for every 4 s epoch, the predicted
stage, the EMG root mean square and the relative delta and theta power.

Where each parameter comes from ("METHOD S" is the opening comment of claims/rose-2025.yaml):
- 128 Hz, scaling to median 0 and IQR 1, clipping at 20 IQR, band-pass 0.3 to 35 Hz, in that order:
  METHOD S, from the Methods, "Data preprocessing". The FIR design is the default of
  mne.filter.filter_data, the call psg_utils makes for the code's setting `method: fir`.
- order="library" is a variant: psg_utils 0.1.7 (SleepStudy._load), the package the paper's
  supplement lists (Data S2), filters first, then clips, then scales.
- Labels other than the three stages: METHOD S and helper_files/correct_labels.py, which works on
  runs of equal labels.
- Windows of 11 epochs without overlap, the rest dropped, most probable stage: METHOD S, from
  experiments/misclassification_EEG_v2.py.
- Network: the USleep class of utime 1.1.7 (utime/models/usleep.py) with the build settings of
  models/usleep_EEG/hyperparameters/hparams.yaml (depth 12, kernel 9, elu, complexity factor 1.67,
  3 classes); batch normalization uses the stored moving statistics and the Keras default epsilon.
- Relative power: Welch, 4 s window, Simpson's rule, over the integral of the whole spectrum
  (Methods, "Feature extraction"); bands 0.5 to 4 Hz and 6 to 10 Hz from
  experiments/misclassification_EEG_v2.py.
"""
import io
import json
import time
import urllib.parse
from concurrent.futures import ThreadPoolExecutor

import h5py
import mne
import numpy as np
import pandas as pd
import requests
from scipy import signal
from scipy.integrate import simpson

DATASET, TAG = "ds006366", "1.0.1"          # openneuro:ds006366/1.0.1
GRAPHQL = "https://openneuro.org/crn/graphql"
CODE = "https://raw.githubusercontent.com/laulaurose/usleep-mouse/4e4d5dde55627632f5816e76a40bdd683f3c19b7/"
WEIGHTS = {"EEG": "models/usleep_EEG/model/@epoch_938_val_dice_0.88000.h5",
           "EMG": "models/usleep_EMG/model/@epoch_569_val_dice_0.66130.h5"}
FS, EPOCH, WINDOW = 128, 512, 11            # Hz; samples per 4 s epoch; epochs per model input
STAGES = ["wake", "NREM", "REM"]
mne.set_log_level("ERROR")


def fetch(url, tries=5):
    """The bytes at a URL, tried again on a network error."""
    for i in range(tries):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if i == tries - 1:
                raise
            time.sleep(2 * (i + 1))


def list_files(tag=TAG):
    """The snapshot's files as a table: filename, size, id (checksum) and pinned url."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, tag))
    r = requests.post(GRAPHQL, json={"query": q}, timeout=120)
    r.raise_for_status()
    f = pd.DataFrame(r.json()["data"]["snapshot"]["files"])
    f["url"] = f.urls.str[0]
    return f.drop(columns="urls").set_index("filename")


def read_text(files, name):
    return fetch(files.url[name]).decode("utf-8")


def read_tsv(files, name):
    return pd.read_csv(io.StringIO(read_text(files, name)), sep="\t")


def recordings(files):
    """One row per EDF file, with its subject, run and laboratory."""
    lab = read_tsv(files, "participants.tsv").set_index("participant_id").lab
    edf = [f for f in files.index if f.endswith("_eeg.edf")]
    t = pd.DataFrame({"edf": edf})
    t["subject"] = t.edf.str[:7]
    t["run"] = t.edf.str.extract(r"_run-(\d+)_", expand=False).astype(int)
    t["lab"] = t["subject"].map(lab)
    t["events"] = t.edf.str.replace("_eeg.edf", "_events.tsv")
    t["mb"] = files["size"][t.edf].values / 1e6
    return t.sort_values(["subject", "run"]).reset_index(drop=True)


def edf_header(b):
    n = int(b[252:256])
    out, p = {"records": int(b[236:244]), "record_s": float(b[244:252]), "bytes": int(b[184:192])}, 256
    for key, w in [("label", 16), ("transducer", 80), ("unit", 8), ("pmin", 8), ("pmax", 8), ("dmin", 8),
                   ("dmax", 8), ("prefilter", 80), ("samples", 8), ("reserved", 32)]:
        out[key] = [b[p + i * w:p + (i + 1) * w].decode("latin1").strip() for i in range(n)]
        p += n * w
    return out


def read_edf(b):
    """Signals of an EDF file held in memory: {channel: volts}, and the header."""
    h = edf_header(b)
    ns = [int(s) for s in h["samples"]]
    raw = np.frombuffer(b, "<i2", offset=h["bytes"]).reshape(h["records"], sum(ns))
    sig, start = {}, 0
    for i, name in enumerate(h["label"]):
        if "Annotations" not in name:
            lo, hi, dlo, dhi = (float(h[k][i]) for k in ("pmin", "pmax", "dmin", "dmax"))
            assert ns[i] / h["record_s"] == FS
            sig[name] = (raw[:, start:start + ns[i]].ravel() - dlo) * (hi - lo) / (dhi - dlo) + lo
        start += ns[i]
    return sig, h


def relabel(stage):
    """correct_labels.py: a run of label 4 takes the previous stage when the next run is not
    wakefulness, and becomes wakefulness when it is; a 4 at either end takes its neighbour's stage.
    Returns 0 wake, 1 NREM, 2 REM."""
    s = np.asarray(stage, int)
    start = np.flatnonzero(np.r_[True, s[1:] != s[:-1]])
    length, v = np.diff(np.r_[start, len(s)]), s[start].copy()
    if v[-1] == 4 and len(v) > 1:
        v[-1] = v[-2]
    elif v[0] == 4 and len(v) > 1:
        v[0] = v[1]
    for i in np.flatnonzero(v == 4):
        v[i] = v[i - 1] if 0 < i < len(v) - 1 and v[i + 1] != 1 else 1
    return np.repeat(v, length) - 1


def preprocess(x, order="methods"):
    """Scale, clip and band-pass one channel (see the module's docstring for the order)."""
    def scale(v):
        q = np.percentile(v, [25, 50, 75])
        return (v - q[1]) / (q[2] - q[0])

    def band(v):
        return mne.filter.filter_data(v.astype(np.float64), FS, 0.3, 35, method="fir")

    if order == "methods":
        return band(np.clip(scale(x), -20, 20)).astype(np.float32)
    x = band(x)
    lim = 20 * np.subtract(*np.percentile(x, [75, 25]))
    return scale(np.clip(x, -lim, lim)).astype(np.float32)


def load_weights(model):
    """The published weights of UsleepEEG or UsleepEMG, {layer: {variable: array}}."""
    f = h5py.File(io.BytesIO(fetch(CODE + urllib.parse.quote(WEIGHTS[model]))), "r")
    w = {}

    def visit(name, obj):
        if hasattr(obj, "shape"):
            layer, var = name.split("/")[-2:]
            w.setdefault(layer, {})[var.split(":")[0]] = obj[()]
    f.visititems(visit)
    return w


class USleep:
    """The USleep network of utime 1.1.7, written as plain TensorFlow operations on [batch, time, 1, channel]."""
    depth = 12

    def __init__(self, weights):
        import tensorflow as tf
        self.tf = tf
        self.w = {k: {n: tf.constant(a) for n, a in v.items()} for k, v in weights.items()}
        self.used = set()
        self.run = tf.function(self.forward, reduce_retracing=True)

    def conv(self, x, name, act):
        self.used.add(name)
        w = self.w[name]
        return act(self.tf.nn.conv2d(x, w["kernel"], 1, "SAME") + w["bias"])

    def bn(self, x, name):
        self.used.add(name)
        w = self.w[name]
        return self.tf.nn.batch_normalization(x, w["moving_mean"], w["moving_variance"], w["beta"], w["gamma"], 1e-3)

    def forward(self, x):
        tf, elu = self.tf, self.tf.nn.elu
        n = x.shape[1]
        x = tf.reshape(x, [-1, n * x.shape[2], 1, x.shape[3]])
        skip = []
        for i in range(self.depth):
            x = self.bn(self.conv(x, f"encoder_L{i}_conv1", elu), f"encoder_L{i}_BN1")
            x = tf.pad(x, [[0, 0], [x.shape[1] % 2, 0], [0, 0], [0, 0]])
            skip.append(x)
            x = tf.nn.max_pool2d(x, (2, 1), (2, 1), "VALID")
        x = self.bn(self.conv(x, "bottom_conv1", elu), "bottom_BN1")
        for i in range(self.depth):
            res = skip[-1 - i]
            x = tf.repeat(x, 2, axis=1)
            x = self.bn(self.conv(x, f"upsample_L{i}_conv1", elu), f"upsample_L{i}_BN1")
            d = max(0, x.shape[1] - res.shape[1])
            s = d // 2 + d % 2
            x = tf.concat([res, x[:, s:s + res.shape[1]]], -1)
            x = self.bn(self.conv(x, f"upsample_L{i}_conv2", elu), f"upsample_L{i}_BN2")
        x = self.conv(x, "dense_classifier_out", tf.nn.tanh)
        x = tf.nn.avg_pool2d(x, (EPOCH, 1), (EPOCH, 1), "VALID")
        x = self.conv(x, "sequence_conv_out_1", elu)
        x = self.conv(x, "sequence_conv_out_2", tf.nn.softmax)
        return x[:, :, 0, :]

    def predict(self, x, batch=128):
        """Stage probabilities [epochs, 3] of one preprocessed channel; the last partial window is dropped."""
        n = len(x) // EPOCH // WINDOW
        x = x[:n * WINDOW * EPOCH].reshape(n, WINDOW, EPOCH, 1).astype(np.float32)
        p = [self.run(self.tf.constant(x[i:i + batch])).numpy() for i in range(0, n, batch)]
        return np.concatenate(p).reshape(-1, 3)


def relative_power(x, bands):
    """Relative power of each 4 s epoch of a preprocessed channel in each (low, high) band."""
    f, p = signal.welch(x.reshape(-1, EPOCH), FS, nperseg=EPOCH)
    total = simpson(p, dx=f[1], axis=1)
    return [simpson(p[:, (f >= lo) & (f <= hi)], dx=f[1], axis=1) / total for lo, hi in bands]


def confusion(true, pred):
    """Counts, manual stage in rows and predicted stage in columns (wake, NREM, REM)."""
    return np.bincount(3 * np.asarray(true) + np.asarray(pred), minlength=9).reshape(3, 3)


def read_recording(files, rec):
    """One recording: channels in volts, EDF header and events table."""
    sig, h = read_edf(fetch(files.url[rec.edf]))
    return sig, h, read_tsv(files, rec.events)


def stream(files, recs, ahead=3):
    """Yield (row, channels, header, events) for each recording, reading up to `ahead` files in advance."""
    rows = list(recs.itertuples())
    with ThreadPoolExecutor(ahead) as pool:
        pending = [pool.submit(read_recording, files, r) for r in rows[:ahead]]
        for i, r in enumerate(rows):
            out = pending[i].result()
            pending[i] = None
            if i + ahead < len(rows):
                pending.append(pool.submit(read_recording, files, rows[i + ahead]))
            yield (r, *out)


def stage_recording(sig, events, models, plan):
    """Every epoch of one recording that is evaluated, as a table for each order of preprocessing.
    `plan` names the EEG channels to run for each order, {"methods": ("EEG2", "EEG1"), ...}.

    Columns: label (as filed), true (after relabel), p_<channel>_<stage> (probabilities of UsleepEEG on
    an EEG channel, of UsleepEMG on the EMG), rms (of the preprocessed EMG), delta_<channel> and
    theta_<channel> (relative power of the preprocessed EEG)."""
    out = {}
    for order, channels in plan.items():
        n = len(events) // WINDOW * WINDOW
        t = {"epoch": np.arange(n), "label": events.stage.to_numpy()[:n], "true": relabel(events.stage)[:n]}
        for ch in (*channels, "EMG"):
            x = preprocess(sig[ch], order)[:n * EPOCH]
            p = models["EMG" if ch == "EMG" else "EEG"].predict(x)
            t.update({f"p_{ch}_{s}": p[:, i] for i, s in enumerate(STAGES)})
            if ch == "EMG":
                t["rms"] = np.sqrt(np.mean(np.square(x.reshape(n, EPOCH), dtype=np.float64), axis=1))
            else:
                t[f"delta_{ch}"], t[f"theta_{ch}"] = relative_power(x, [(0.5, 4), (6, 10)])
        out[order] = pd.DataFrame(t).astype({c: np.float32 for c in t if c not in ("epoch", "label", "true")})
    return out


def predicted(t, source):
    """Most probable stage (0 wake, 1 NREM, 2 REM) from "EEG2", "EEG1" or "EMG"; "EEG1+EEG2" sums the two."""
    p = sum(t[[f"p_{c}_{s}" for s in STAGES]].to_numpy() for c in source.split("+"))
    return p.argmax(1)
