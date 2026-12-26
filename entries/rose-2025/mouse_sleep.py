"""Loading of OPENNEURO:ds006366 and the sleep staging of Rose et al. (2025).

Reads the BIDS files of the pinned snapshot 1.0.1 into memory (nothing is written to disk), fetches
the published U-Sleep weights at a pinned commit, and computes, for every 4 s epoch, the predicted
stage, the EMG root mean square and the relative delta and theta power. `original_usleep` builds the
network from the published source of utime, to check the rewrite used here.

Where each parameter comes from ("METHOD S" is the opening comment of claims/rose-2025.yaml):
- 128 Hz, scaling to median 0 and IQR 1, clipping at 20 IQR, band-pass 0.3 to 35 Hz, in that order:
  METHOD S, from the Methods, "Data preprocessing". The FIR design is the default of
  mne.filter.filter_data, the call psg_utils makes for the code's setting `method: fir`.
- order="library" is a variant: psg_utils 0.1.6 and 0.1.7 (SleepStudy._load), the package the paper's
  supplement lists (Data S2), filters first, then clips, then scales.
- Labels other than the three stages: METHOD S and helper_files/correct_labels.py, which works on
  runs of equal labels.
- Windows of 11 epochs without overlap, the rest dropped, most probable stage: METHOD S, from
  experiments/misclassification_EEG_v2.py.
- Network: the USleep class of utime 1.1.7 (utime/models/usleep.py) with the build settings of
  models/usleep_EEG/hyperparameters/hparams.yaml (depth 12, kernel 9, elu, complexity factor 1.67,
  3 classes); batch normalization uses the stored moving statistics and the Keras default epsilon.
  The layer dense_classifier_out follows the published weights, which hold 6 filters; the class builds
  int(3 * sqrt(1.67)) = 3 from three classes. Six is int(5 * sqrt(1.67)), the width for
  five classes: the models were fine-tuned from a human model of five sleep stages, of which the last layer was
  replaced (Methods, "Transfer learning").
- `original_usleep`: the file utime/models/usleep.py of the utime 1.1.7 wheel on PyPI, run on the Keras 2
  interface (package tf_keras) it was written for, with that one layer given 6 filters.
- Relative power: Welch, 4 s window, Simpson's rule, over the integral of the whole spectrum
  (Methods, "Feature extraction"); bands 0.5 to 4 Hz and 6 to 10 Hz from
  experiments/misclassification_EEG_v2.py.
"""
import hashlib
import io
import json
import sys
import time
import types
import urllib.parse
import zipfile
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
PYPI = "https://files.pythonhosted.org/packages/"
WHEELS = {"utime 1.1.7": ("7b/ec/cc3985a2ca54d707f026de952e1aafdf119d3249ac39e0e365e2557e3dd4/utime-1.1.7-py3-none-any.whl",
                          "e826129365e0857c3782841692c9f83593cec030ce44e5659506d70fcb5816b0"),
          "psg_utils 0.1.6": ("d1/f7/f0be531c0ae90fe68fbedfdc535fc0ce95f03ba6ea3881643a9b48dcf56c/psg_utils-0.1.6-py3-none-any.whl",
                              "0ba4246af2ad457c82edb547cba1a719cc7d678312f7111c28a438dd7e441ae7"),
          "psg_utils 0.1.7": ("a4/d2/aa5cd169586a47f48b4f5c026a33c98e0f66ff23ef06af2073c3ba989966/psg_utils-0.1.7-py3-none-any.whl",
                              "2f376c388007d1be42da99796d462e5e6f657549d503f264e5ac4d80b80b3fa6")}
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
    wakefulness, and becomes wakefulness when it is; a 4 at the end takes its neighbour's stage, and so
    does one at the start when the end has none. When both have one, the script's index -1 gives the first
    run the stage of the last (unless the next is wakefulness), which is kept here.
    Returns 0 wake, 1 NREM, 2 REM."""
    s = np.asarray(stage, int)
    start = np.flatnonzero(np.r_[True, s[1:] != s[:-1]])
    length, v = np.diff(np.r_[start, len(s)]), s[start].copy()
    if v[-1] == 4 and len(v) > 1:
        v[-1] = v[-2]
    elif v[0] == 4 and len(v) > 1:
        v[0] = v[1]
    for i in np.flatnonzero(v == 4):
        v[i] = v[i - 1] if i < len(v) - 1 and v[i + 1] != 1 else 1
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


def wheel_text(package, name):
    """A source file of a package's wheel on PyPI, read in memory after its checksum is verified."""
    path, sha = WHEELS[package]
    b = fetch(PYPI + path)
    assert hashlib.sha256(b).hexdigest() == sha
    return zipfile.ZipFile(io.BytesIO(b)).read(name).decode()


def original_usleep(weights, windows):
    """The Keras model of utime 1.1.7 (class USleep) with the published weights, and the number of filters of
    dense_classifier_out as the class builds it and as the weights hold it.

    One thing is changed: that layer gets the width of the weights, without which they do not load. Two helpers it imports from other files of utime are replaced: the activation is passed on by name, and the
    receptive field, which is only logged, is not computed. `windows` is the batch size named in batch_shape.
    TF_USE_LEGACY_KERAS=1 must be set before TensorFlow is imported."""
    import tensorflow as tf
    mods = {n: types.ModuleType(n) for n in ("utime", "utime.utils", "utime.utils.conv_arithmetics", "utime.train",
                                             "utime.train.utils")}
    mods["utime.utils.conv_arithmetics"].compute_receptive_fields = lambda layers: [[[None]]]
    mods["utime.train.utils"].get_activation_function = lambda activation_string: activation_string
    sys.modules.update(mods)
    u = types.ModuleType("utime_usleep")
    try:
        exec(compile(wheel_text("utime 1.1.7", "utime/models/usleep.py"), "utime/models/usleep.py", "exec"), u.__dict__)
    finally:
        for n in mods:
            del sys.modules[n]
    for layer in (u.InputReshape, u.OutputReshape, u.PadStartToEvenLength, u.CropToMatch):
        layer.call = tf.autograph.experimental.do_not_convert(layer.call)      # only silences a warning
    build, width = u.USleep.create_dense_modeling, {}

    def head(self, in_, filters, complexity_factor, **k):
        width["built"] = int(filters * complexity_factor)
        width["stored"] = weights["dense_classifier_out"]["bias"].size
        return build(self, in_, width["stored"], complexity_factor=1, **k)
    u.USleep.create_dense_modeling = head
    model = u.USleep(n_classes=3, batch_shape=[windows, WINDOW, EPOCH, 1], depth=12, activation="elu", kernel_size=9,
                     dilation=1, transition_window=1, complexity_factor=1.67, no_log=True)
    named = [layer for layer in model.layers if layer.weights]
    assert {layer.name for layer in named} == set(weights)
    for layer in named:
        layer.set_weights([weights[layer.name][v.name.split("/")[-1].split(":")[0]] for v in layer.weights])
    return model, width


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
