"""Loading and measures for Cowley et al. (2024) on dandiset 000951.

Paper: Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), "Mapping model units
to visual neurons reveals population code for social behaviour", Nature,
doi:10.1038/s41586-024-07451-8. Claims: claims/cowley-2024.yaml.

Data are streamed from DANDI (remfile + h5py) at the pinned version below; nothing is written to
disk. The trained networks come from the paper's code repository, pinned at a commit
(MODEL_REPO, MODEL_COMMIT), and are read over HTTPS into memory.

Where each parameter comes from:
- FRAME_RATE = 30 Hz: Methods, Courtship experiments ("downsampled to 30 Hz"), and the files'
  starting_time rate.
- Courtship frames (courtship_mask): Methods, Courtship experiments, the four criteria and the 20-s
  centred window; the readings of the angle average (shared detail C of the claims file) are
  both implemented. Windows at the session edges are truncated (a standard choice; it touches the
  first and last 10 s of a session only).
- Velocities: the files' own forward, lateral and angular velocity series, per bin, converted to
  per second with the 30 Hz rate their descriptions give.
- Permutation tests: Methods, Statistical analysis (1,000 runs, two-sided, non-paired unless
  stated); the statistic is the difference of means or of medians (shared detail T); p is
  (k + 1) / (n + 1), a standard choice whose floor is about 0.001, as the paper's.
- Benjamini-Hochberg at alpha 0.05: Methods, Statistical analysis.
- Network input: 64 x 256 images cropped to columns 13:241 (64 x 228) and recentred by
  subtracting 255 (Methods, Description of 1-to-1 network; classes/class_stimuli.py get_x_batch),
  the 10 most recent frames with the newest in input 0 (class_stimuli.py).
- Output scaling back to mm/s and deg/s: classes/class_model.py get_predicted_output.
- Inactivation to the mean ("knockout-centered"): classes/class_model.py
  get_predicted_silencted_output, and Methods, Analysing how model LCs contribute to behaviour.
"""

import io
import json
import re
import zipfile
import pickle
import urllib.request
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile

DANDISET = "000951"
VERSION = "0.240418.2218"
API = "https://api.dandiarchive.org/api"
FRAME_RATE = 30.0

MODEL_REPO = "https://raw.githubusercontent.com/murthylab/one2one-mapping"
MODEL_COMMIT = "211e49886f74bd954866ded2474cace72187f4a6"

LC_TYPES = ['LC4', 'LC6', 'LC9', 'LC10a', 'LC10ad', 'LC10bc', 'LC10d', 'LC11', 'LC12', 'LC13',
            'LC15', 'LC16', 'LC17', 'LC18', 'LC20', 'LC21', 'LC22', 'LC24', 'LC25', 'LC26', 'LC31',
            'LPLC1', 'LPLC2']  # classes/class_model.py, model LC unit order
CONTROL = "PDB-control"
OUTPUTS = ['forward_vel', 'lateral_vel', 'angular_vel', 'prob_pfast', 'prob_pslow', 'prob_sine']

B = "processing/behavior/"
JOINTS = B + "Joint positions of head and body for male and female/"
BEHAV = B + "Male courtship behavior/"
IMAGES = B + "Reconstructed stimuli/data"


# ---------------------------------------------------------------- archive

def _get_json(url):
    with urllib.request.urlopen(url) as r:
        return json.load(r)


def list_assets():
    """All assets of the pinned version: path, size, asset_id."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        r = _get_json(url)
        out += r["results"]
        url = r["next"]
    return pd.DataFrame([{"path": a["path"], "size": a["size"], "asset_id": a["asset_id"]}
                         for a in out])


def asset_url(asset_id):
    return f"{API}/assets/{asset_id}/download/"


def open_h5(asset_id):
    return h5py.File(remfile.File(asset_url(asset_id)), "r")


def courtship_sessions(assets):
    """One row per courtship file (behavior+image.nwb): genotype, fly, date, year."""
    rows = []
    for _, a in assets.iterrows():
        if not a.path.endswith("_behavior+image.nwb"):
            continue
        subj = a.path.split("/")[0][4:]
        m = re.match(r"(.+)-fly(\d+)$", subj)
        ses = a.path.split("_ses-")[1].replace("_behavior+image.nwb", "")
        date = re.search(r"-(\d{6})-(\d{4})$", ses)
        rows.append(dict(path=a.path, asset_id=a.asset_id, size=a["size"], genotype=m.group(1),
                         fly=int(m.group(2)), session=ses, date=date.group(1),
                         year=2000 + int(date.group(1)[:2])))
    return pd.DataFrame(rows).sort_values(["genotype", "fly"]).reset_index(drop=True)


# ---------------------------------------------------------------- courtship tracks

def load_tracks(asset_id):
    """Joint positions (mm, as stored), song bits and velocities of one session.

    Positions have one more sample than the per-frame behaviour series and the images; the last
    position is dropped, so that index i of every array is image i (the notebook's clock check
    shows the reconstructed images follow positions[:n] at lag 0)."""
    with open_h5(asset_id) as f:
        pos = {k: f[JOINTS + k + "/data"][:] for k in
               ["male head position", "male body position", "female head position",
                "female body position"]}
        beh = {k: f[BEHAV + k + "/data"][:] for k in f[BEHAV].keys()}
        n_img = f[IMAGES].shape[0]
        n_labels = f[B + "Song labels/song labels/data"].shape[0]
    n = len(beh["male forward velocity"])
    out = {k.replace(" position", "").replace(" ", "_"): v[:n] for k, v in pos.items()}
    out["fwd"] = beh["male forward velocity"] * FRAME_RATE       # mm/s
    out["lat"] = beh["male lateral velocity"] * FRAME_RATE       # mm/s
    out["ang"] = beh["male angular velocity"] * FRAME_RATE       # deg/s
    out["sine"] = beh["male sine song"].astype(bool)
    out["pfast"] = beh["male Pfast song"].astype(bool)
    out["pslow"] = beh["male Pslow song"].astype(bool)
    out["n_pos"] = len(pos["male body position"])
    out["n_img"] = n_img
    out["n_labels"] = n_labels
    return out


def female_angle(t):
    """Signed angle (deg) of the female body from the male heading, at the male head (Methods,
    Courtship experiments, third criterion; Visual input reconstruction, female position). The
    sign follows the files' x-y frame; only its magnitude is used for the behavioural claims."""
    head = t["male_head"] - t["male_body"]
    to_f = t["female_body"] - t["male_head"]
    a = np.arctan2(head[:, 0] * to_f[:, 1] - head[:, 1] * to_f[:, 0],
                   head[:, 0] * to_f[:, 0] + head[:, 1] * to_f[:, 1])
    return np.degrees(a)


def _centred_mean(x, win):
    return pd.Series(x).rolling(win, center=True, min_periods=1).mean().to_numpy()


def courtship_criteria(t, window_s=20.0):
    """The four courtship criteria of the Methods (Courtship experiments), each over the 20-s
    centred window, as boolean arrays; the angle criterion under both readings of shared detail C
    (angle_a averages |angle|, angle_b averages the signed angle and takes its absolute value)."""
    win = int(round(window_s * FRAME_RATE))
    dist = np.linalg.norm(t["male_body"] - t["female_body"], axis=1)
    song = (t["sine"] | t["pfast"] | t["pslow"]).astype(float)
    ang = female_angle(t)
    vel = np.vstack([[np.nan, np.nan], np.diff(t["male_body"], axis=0)]) * FRAME_RATE
    u = t["female_body"] - t["male_body"]
    u = u / np.linalg.norm(u, axis=1, keepdims=True)
    toward = np.nansum(vel * u, axis=1)
    return dict(dist=_centred_mean(dist, win) < 5.0,
                song=_centred_mean(song, win) > 0.1,
                angle_a=_centred_mean(np.abs(ang), win) <= 45.0,
                angle_b=np.abs(_centred_mean(ang, win)) <= 45.0,
                toward=_centred_mean(toward, win) >= 4.5)


def courtship_mask(t, reading="a", window_s=20.0):
    """Courtship frames (Methods, Courtship experiments): any of the four criteria holds.
    reading a averages |angle|; reading b averages the signed angle and takes its absolute value
    (shared detail C)."""
    k = courtship_criteria(t, window_s)
    return k["dist"] | k["song"] | k["angle_" + reading] | k["toward"]


def session_measures(t):
    """Per-session measures used by the behavioural claims."""
    dist = np.linalg.norm(t["male_body"] - t["female_body"], axis=1)
    dist_head = np.linalg.norm(t["male_head"] - t["female_head"], axis=1)
    song_any = t["sine"] | t["pfast"] | t["pslow"]
    n_sine, n_pf, n_ps = t["sine"].sum(), t["pfast"].sum(), t["pslow"].sum()
    ang = female_angle(t)
    k = courtship_criteria(t)
    ca = k["dist"] | k["song"] | k["angle_a"] | k["toward"]
    cb = k["dist"] | k["song"] | k["angle_b"] | k["toward"]
    return dict(
        n_frames=len(dist), n_pos=t["n_pos"], n_img=t["n_img"], n_labels=t["n_labels"],
        nan_pos=int(sum(np.isnan(t[k]).any(axis=1).sum() for k in
                        ["male_head", "male_body", "female_head", "female_body"])),
        pos_min=float(min(np.nanmin(t[k]) for k in ["male_body", "female_body"])),
        pos_max=float(max(np.nanmax(t[k]) for k in ["male_body", "female_body"])),
        male_len=float(np.nanmedian(np.linalg.norm(t["male_head"] - t["male_body"], axis=1))),
        dist=float(np.nanmean(dist)), dist_head=float(np.nanmean(dist_head)),
        fwd=float(np.nanmean(t["fwd"])), abs_lat=float(np.nanmean(np.abs(t["lat"]))),
        abs_ang=float(np.nanmean(np.abs(t["ang"]))),
        max_abs_ang=float(np.nanmax(np.abs(t["ang"]))),
        p_sine=float(t["sine"].mean()), p_pfast=float(t["pfast"].mean()),
        p_pslow=float(t["pslow"].mean()), p_song=float(song_any.mean()),
        sine_prop_a=float(n_sine / song_any.sum()) if song_any.sum() else np.nan,
        sine_prop_b=float(n_sine / (n_sine + n_pf + n_ps)) if (n_sine + n_pf + n_ps) else np.nan,
        overlap_song=int(((t["sine"].astype(int) + t["pfast"] + t["pslow"]) > 1).sum()),
        front=float(np.nanmean(np.abs(ang) < 45.0)),
        court_a=float(ca.mean()), court_b=float(cb.mean()),
        n_court_a=int(ca.sum()), n_court_b=int(cb.sum()),
        **{f"n_crit_{name}": int(v.sum()) for name, v in k.items()},
        n_only_angle_a=int((k["angle_a"] & ~(k["dist"] | k["song"] | k["toward"])).sum()),
        n_only_angle_b=int((k["angle_b"] & ~(k["dist"] | k["song"] | k["toward"])).sum()),
        frac_ang_jump=float(np.mean(np.abs(t["ang"]) / FRAME_RATE > 90.0)),
    )


def _measures_one(aid):
    return session_measures(load_tracks(aid))


def all_session_measures(sessions, workers=8):
    """session_measures for every session, in worker processes (h5py serializes threads)."""
    with ProcessPoolExecutor(workers) as ex:
        res = list(ex.map(_measures_one, sessions.asset_id))
    return pd.concat([sessions.reset_index(drop=True), pd.DataFrame(res)], axis=1)


# ---------------------------------------------------------------- statistics

def perm_test(a, b, rng, stat="mean", n=1000):
    """Two-sided non-paired permutation test of stat(a) - stat(b)."""
    f = np.mean if stat == "mean" else np.median
    a, b = np.asarray(a, float), np.asarray(b, float)
    a, b = a[~np.isnan(a)], b[~np.isnan(b)]
    obs = f(a) - f(b)
    x = np.concatenate([a, b])
    k = 0
    for _ in range(n):
        p = rng.permutation(x)
        k += abs(f(p[:len(a)]) - f(p[len(a):])) >= abs(obs) - 1e-12
    return obs, (k + 1) / (n + 1)


def paired_perm_test(a, b, rng, n=1000, one_sided=True):
    """Paired permutation test of mean(a - b) by random sign flips; one-sided tests a > b."""
    d = np.asarray(a, float) - np.asarray(b, float)
    obs = d.mean()
    k = 0
    for _ in range(n):
        s = rng.choice([-1.0, 1.0], size=len(d))
        m = (s * d).mean()
        k += (m >= obs - 1e-12) if one_sided else (abs(m) >= abs(obs) - 1e-12)
    return obs, (k + 1) / (n + 1)


def bh(p, alpha=0.05):
    """Benjamini-Hochberg: boolean array of rejected hypotheses."""
    p = np.asarray(p)
    order = np.argsort(p)
    m = len(p)
    thr = alpha * np.arange(1, m + 1) / m
    passed = p[order] <= thr
    k = np.max(np.where(passed)[0]) + 1 if passed.any() else 0
    rej = np.zeros(m, bool)
    rej[order[:k]] = True
    return rej


# ---------------------------------------------------------------- network

def fetch_repo_file(relpath):
    """A file of the paper's code repository at the pinned commit, in memory."""
    with urllib.request.urlopen(f"{MODEL_REPO}/{MODEL_COMMIT}/{relpath}") as r:
        return r.read()


class Net:
    """The 1-to-1 network of classes/class_model.py, evaluated in numpy from the saved weights.

    The .keras files were written by Keras 2 and do not load in Keras 3, so the forward pass is
    written out here from the weights file (<kind>_model<run>.weights.h5): layer order as in
    initialize_model and make_vision_network; Conv2D and SeparableConv2D with stride 2 and 'same'
    padding (TensorFlow's convention, the extra row or column of padding at the end);
    DepthwiseConv2D (8, 29) 'valid'; batch normalization with epsilon 1e-3 at inference."""

    EPS = 1e-3

    def __init__(self, kind="KO", run=0):
        raw = fetch_repo_file(f"saved_models/{kind}_models/{kind}_model{run}.weights.h5")
        f = h5py.File(io.BytesIO(raw), "r")
        g = f["_layer_checkpoint_dependencies"]
        v = g["functional/_layer_checkpoint_dependencies"]

        def var(grp, name):
            return [grp[name]["vars"][str(i)][()] for i in range(len(grp[name]["vars"]))]

        def bnv(grp, name):
            gamma, beta, mean, var_ = var(grp, name)
            s = gamma / np.sqrt(var_ + self.EPS)
            return s.astype(np.float32), (beta - mean * s).astype(np.float32)

        self.conv0 = var(v, "conv2d")
        self.bn0 = bnv(v, "batch_normalization")
        self.sep1 = var(v, "separable_conv2d")
        self.bn1 = bnv(v, "batch_normalization_2")
        self.sep2 = var(v, "separable_conv2d_2")
        self.bn2 = bnv(v, "batch_normalization_4")
        self.dw = var(v, "depthwise_conv2d")
        self.vdense = var(v, "dense")
        self.e1 = var(g, "dense")
        self.ebn1 = bnv(g, "batch_normalization")
        self.e2 = var(g, "dense_2")
        self.ebn2 = bnv(g, "batch_normalization_2")
        self.dec = [(var(g, d), bnv(g, b)) for d, b in
                    [("dense_4", "batch_normalization_4"), ("dense_6", "batch_normalization_6"),
                     ("dense_8", "batch_normalization_8")]]
        self.out = [var(g, f"dense_{i}") for i in (10, 12, 14, 16, 18, 20)]
        self.kind, self.run = kind, run

    # -- vision network on single images (n, 64, 228) float32, recentred
    @staticmethod
    def _pad_same(x, k=3, s=2):
        n, h, w, c = x.shape

        def pads(L):
            out = -(-L // s)
            tot = max((out - 1) * s + k - L, 0)
            return tot // 2, tot - tot // 2
        return np.pad(x, ((0, 0), pads(h), pads(w), (0, 0)))

    @staticmethod
    def _patches(x, k, s):
        # x (n, H, W, c) padded -> (n, oh, ow, k, k, c)
        n, H, W, c = x.shape
        oh, ow = (H - k) // s + 1, (W - k) // s + 1
        sn, sh, sw, sc = x.strides
        return np.lib.stride_tricks.as_strided(
            x, (n, oh, ow, k, k, c), (sn, sh * s, sw * s, sh, sw, sc), writeable=False)

    def vision(self, imgs):
        x = imgs.astype(np.float32)[..., None]
        k, b = self.conv0
        p = self._patches(self._pad_same(x), 3, 2)
        x = np.einsum("nhwijc,ijco->nhwo", p, k.astype(np.float32), optimize=True) + b
        x = np.maximum(x * self.bn0[0] + self.bn0[1], 0)
        for (dk, pk, pb), bn in [(self.sep1, self.bn1), (self.sep2, self.bn2)]:
            p = self._patches(self._pad_same(x), 3, 2)
            x = np.einsum("nhwijc,ijc->nhwc", p, dk[:, :, :, 0].astype(np.float32), optimize=True)
            x = x @ pk[0, 0].astype(np.float32) + pb
            x = np.maximum(x * bn[0] + bn[1], 0)
        dk, db = self.dw   # (8, 29, 32, 1), input is exactly 8 x 29
        x = np.einsum("nijc,ijc->nc", x, dk[:, :, :, 0].astype(np.float32)) + db
        wk, wb = self.vdense
        return x @ wk + wb   # (n, 16)

    def lc_from_embed(self, emb_seq):
        """emb_seq (n, 10, 16), index 0 the newest frame -> LC responses (n, 23)."""
        x = emb_seq.reshape(len(emb_seq), -1)
        x = np.maximum((x @ self.e1[0] + self.e1[1]) * self.ebn1[0] + self.ebn1[1], 0)
        x = np.maximum((x @ self.e2[0] + self.e2[1]) * self.ebn2[0] + self.ebn2[1], 0)
        return x

    def decision(self, lc, unnormalize=True):
        """LC responses (n, 23) -> outputs (n, 6) in OUTPUTS order."""
        x = lc
        for (w, b), (s, o) in self.dec:
            x = np.maximum((x @ w + b) * s + o, 0)
        y = np.column_stack([x @ w + b for w, b in self.out])
        y[:, 3:] = 1 / (1 + np.exp(-y[:, 3:]))
        if unnormalize:   # classes/class_model.py get_predicted_output
            y[:, 0] = y[:, 0] * 0.131218 + 0.056153
            y[:, 1] = y[:, 1] * 0.065737 + 0.001365
            y[:, 2] = y[:, 2] * 6.372305 + 0.052968
        return y


def embed_frames(net, frames, batch=2048):
    """Vision-network embeddings of raw 64 x 256 uint8 frames -> (n, 16)."""
    out = []
    for i in range(0, len(frames), batch):
        x = frames[i:i + batch, :, 13:241].astype(np.float32) - 255.0
        out.append(net.vision(x))
    return np.concatenate(out)


def lag_stack(emb, targets):
    """For each target frame t, the embeddings of frames t, t-1, ..., t-9 (newest first)."""
    idx = np.asarray(targets)[:, None] - np.arange(10)[None, :]
    return emb[idx]


def _decode_png(raw):
    """Decode a PNG of the paper's repository (stimulus frames and fictive-female patches, the
    network's inputs; no figure is read)."""
    from PIL.Image import open as open_png
    return open_png(io.BytesIO(raw))


def simple_sequence(task):
    """A simple stimulus sequence of the repository (varysize, varyposition, varyrotation):
    the raw 64 x 256 frames and the parameters per frame."""
    z = zipfile.ZipFile(io.BytesIO(fetch_repo_file(f"stimuli/simple_seqs/{task}.zip")))
    P = pickle.loads(fetch_repo_file(f"stimuli/simple_seqs/{task}_stimulus_params_P.pkl"))
    n = np.asarray(P["female_rotations"]).size
    frames = np.stack([np.array(_decode_png(z.read(f"image{i}.png")).convert("L"))
                       for i in range(n)])
    return frames, {k: np.asarray(P[k]) for k in ["female_sizes", "female_positions",
                                                  "female_rotations"]}


def r2(y, yhat):
    y, yhat = np.asarray(y, float), np.asarray(yhat, float)
    return 1 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean()) ** 2)


def bce(y, p):
    p = np.clip(p, 1e-7, 1 - 1e-7)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def keras_net(net):
    """The same network as a Keras 3 model (TensorFlow backend), with the weights of `net` (a
    Net), for speed. Architecture as classes/class_model.py initialize_model and
    make_vision_network; it returns the LC responses and the vision embedding model."""
    import os
    os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
    import keras
    from keras import layers
    x_in = keras.Input((64, 228, 1))
    c0 = layers.Conv2D(32, 3, strides=2, padding="same")
    b0 = layers.BatchNormalization(epsilon=Net.EPS)
    s1 = layers.SeparableConv2D(32, 3, strides=2, padding="same")
    b1 = layers.BatchNormalization(epsilon=Net.EPS)
    s2 = layers.SeparableConv2D(32, 3, strides=2, padding="same")
    b2 = layers.BatchNormalization(epsilon=Net.EPS)
    dw = layers.DepthwiseConv2D((8, 29), padding="valid")
    de = layers.Dense(16)
    x = layers.Activation("relu")(b0(c0(x_in)))
    x = layers.Activation("relu")(b1(s1(x)))
    x = layers.Activation("relu")(b2(s2(x)))
    x = de(layers.Flatten()(dw(x)))
    vision = keras.Model(x_in, x)

    def bn_weights(sb):
        # Net stores scale and offset; as gamma=scale*sqrt(1+eps), beta=offset, mean 0, var 1
        s, o = sb
        return [s * np.sqrt(1 + Net.EPS), o, np.zeros_like(s), np.ones_like(s)]
    c0.set_weights(net.conv0)
    b0.set_weights(bn_weights(net.bn0))
    s1.set_weights(net.sep1)
    b1.set_weights(bn_weights(net.bn1))
    s2.set_weights(net.sep2)
    b2.set_weights(bn_weights(net.bn2))
    dw.set_weights(net.dw)
    de.set_weights(net.vdense)
    return vision


def embed_frames_fast(vision, frames, batch=1024):
    """As embed_frames, with the Keras model of keras_net."""
    out = []
    for i in range(0, len(frames), batch):
        x = frames[i:i + batch, :, 13:241].astype(np.float32)[..., None] - 255.0
        out.append(vision(x, training=False).numpy())
    return np.concatenate(out)


# ---------------------------------------------------------------- test frames from courtship

CHUNK = 1664    # frames per HDF5 chunk of the reconstructed images (read whole chunks)
WIN = 90        # 3-s windows (Methods, Training and test data)
LAG = 9         # the 9 earlier frames each target frame needs (10 most recent frames)


def visual_params(t):
    """Female size, position and rotation per frame from the tracks (Methods, Visual input
    reconstruction): size as the visual angle of a 4-mm sphere at the male's head, 1 = 180
    degrees; position as the angle from the male's heading / 180 degrees; rotation as the angle
    between the male-head-to-female-body direction and the female's heading (0 = facing away)."""
    d = np.linalg.norm(t["female_body"] - t["male_head"], axis=1)
    size = 2 * np.arctan(2.0 / d) / np.pi
    pos = female_angle(t) / 180.0
    v = t["female_body"] - t["male_head"]
    h = t["female_head"] - t["female_body"]
    rot = np.degrees(np.arctan2(v[:, 0] * h[:, 1] - v[:, 1] * h[:, 0],
                                v[:, 0] * h[:, 0] + v[:, 1] * h[:, 1]))
    return np.column_stack([size, pos, rot])


def sample_session(row, rng_seed, n_windows=4, reading="a", avoid_chunk=None):
    """Test windows of one session: n_windows 3-s windows whose 90 target frames are all
    courtship frames (reading a or b of shared detail C), drawn at random within one randomly
    chosen image chunk that holds enough of them, other than avoid_chunk. Returns the cropped
    frames (n_windows, 99, 64, 228), the real outputs per bin and the visual parameters at the
    target frames, and the chunk used."""
    rng = np.random.default_rng(rng_seed)
    t = load_tracks(row.asset_id)
    court = courtship_mask(t, reading)
    n = len(court)
    offs = LAG + WIN * np.arange((CHUNK - LAG) // WIN)
    good = {}
    for k in range(n // CHUNK):
        starts = [k * CHUNK + o for o in offs if court[k * CHUNK + o:k * CHUNK + o + WIN].all()]
        if len(starts) >= n_windows and k != avoid_chunk:
            good[k] = starts
    if not good:
        return None
    k = rng.choice(sorted(good))
    starts = np.sort(rng.choice(good[k], n_windows, replace=False))
    with open_h5(row.asset_id) as f:
        block = f[IMAGES][k * CHUNK:(k + 1) * CHUNK, :, 13:241]
    frames = np.stack([block[s - k * CHUNK - LAG:s - k * CHUNK + WIN] for s in starts])
    tg = (starts[:, None] + np.arange(WIN)[None, :]).ravel()
    real = np.column_stack([t["fwd"][tg] / FRAME_RATE, t["lat"][tg] / FRAME_RATE,
                            t["ang"][tg] / FRAME_RATE, t["pfast"][tg], t["pslow"][tg],
                            t["sine"][tg]]).astype(float)
    return dict(frames=frames, real=real, params=visual_params(t)[tg], targets=tg,
                n_blocks_ok=len(good), chunk=int(k))


def window_lc(net_or_vision, frames, net):
    """LC responses (n_targets, 23) for windows of cropped frames (n_win, 99, 64, 228)."""
    nw = frames.shape[0]
    flat = frames.reshape(-1, 64, 228).astype(np.float32)[..., None] - 255.0
    emb = []
    for i in range(0, len(flat), 2048):
        emb.append(net_or_vision(flat[i:i + 2048], training=False).numpy())
    emb = np.concatenate(emb).reshape(nw, LAG + WIN, 16)
    idx = (LAG + np.arange(WIN))[:, None] - np.arange(10)[None, :]
    seq = emb[:, idx, :].reshape(nw * WIN, 10, 16)
    return net.lc_from_embed(seq)


def _sample_one(args):
    row, rng_seed, n_windows, reading, avoid = args
    return sample_session(row, rng_seed, n_windows, reading, avoid)


def sample_all(sessions, seeds, n_windows, workers=8, reading="a", avoid_chunks=None):
    """sample_session for every session, in worker processes; avoid_chunks gives, per session,
    a chunk not to draw from (None for none)."""
    avoid = avoid_chunks if avoid_chunks is not None else [None] * len(sessions)
    args = [(sessions.iloc[i], int(seeds[i]), n_windows, reading, avoid[i]) for i in range(len(sessions))]
    with ProcessPoolExecutor(workers) as ex:
        return list(ex.map(_sample_one, args))


# ---------------------------------------------------------------- static fictive females

_PATCHES = {}


def fetch_patches():
    """The 361 rotated female patches of the repository (data/stripes360deg/fly<k>.png,
    k = -180..180), as PNG bytes."""
    return {k: fetch_repo_file(f"data/stripes360deg/fly{k}.png") for k in range(-180, 181)}


def _init_patches(patches):
    for k, b in patches.items():
        _PATCHES[k] = np.array(_decode_png(b))


def draw_female(width, position, k):
    """One 64 x 256 image as classes/class_reconstruct.py reconstruct_image_of_female draws it:
    the patch for rotation k shown with extent (position -+ width/2, -+0.46 width/2) on axes
    [-1, 1] x [-0.25, 0.25] in a 10 x 2.5 inch figure, saved with its bounding box and resized to
    256 x 64 with Lanczos filtering. Requires _init_patches."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import transforms
    from PIL import Image
    fig, ax = plt.subplots()
    fig.set_size_inches(10, 2.5)
    ax.set_xlim([-1, 1])
    ax.set_ylim([-0.25, 0.25])
    h = 0.46 * width
    ax.imshow(_PATCHES[k], extent=(position - width / 2, position + width / 2, -h / 2, h / 2))
    ax.set_facecolor((1, 1, 1))
    buf = io.BytesIO()
    fig.savefig(buf, bbox_inches=transforms.Bbox([[1.3, 0.3], [8.95, 2.15]]), format="png")
    plt.close("all")
    buf.seek(0)
    return np.array(_decode_png(buf.getvalue()).convert("L").resize((256, 64), Image.LANCZOS))


def _draw_batch(params):
    return np.stack([draw_female(w, p, k) for w, p, k in params])


def draw_many(params, patches, workers=4, batch=250):
    """Draw images for a list of (width, position, k) in worker processes; yields batches."""
    chunks = [params[i:i + batch] for i in range(0, len(params), batch)]
    with ProcessPoolExecutor(workers, initializer=_init_patches, initargs=(patches,)) as ex:
        for out in ex.map(_draw_batch, chunks):
            yield out
