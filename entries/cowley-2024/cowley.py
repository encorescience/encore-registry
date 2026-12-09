"""Loading, behaviour measures and the paper's network for dandiset 000951.

Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), Nature,
doi:10.1038/s41586-024-07451-8. Claims in claims/cowley-2024.yaml.

Each courtship file (`*_behavior+image.nwb`) holds one pair: head and body (thorax) positions of
the male and female at 30 Hz, the male's forward, lateral and angular velocity per frame, per-frame
sine, Pfast and Pslow song, song labels at 60 Hz, and the reconstructed visual input of the male
(64 x 256 pixels per frame). Files are streamed from the archive at the pinned version; nothing is
written to disk.

Where the parameters come from:

- Courtship frames (claims file, shared detail C; Methods, Courtship experiments): 20-s window
  centred on the frame; thorax distance below 5 mm, song in more than 0.1 of frames, female angle
  from the male's heading (at his head) at most 45 degrees, or speed towards the female at least
  4.5 mm/s. The window mean at the session edges is taken over the frames that exist (a standard
  choice). Speed towards the female uses the male thorax velocity projected on the unit vector from
  male thorax to female thorax (claims file, shared detail C).
- Positions are read as millimetres: the files say metres, the values span about 30 (see the
  notebook's data check).
- Permutation tests: 1,000 runs, two-sided, non-paired unless stated (Methods, Statistical
  analysis); the statistic is the difference of means (reading a) or medians (reading b), claims
  file, shared detail T. p = (k + 1) / (n + 1), a standard choice.
- The network: the architecture of classes/class_model.py and the weights of saved_models/ in
  github.com/murthylab/one2one-mapping at commit REPO_COMMIT (Code availability). The weights were
  saved by Keras 2.13, which Keras 3 cannot load, so the layers are rebuilt here as class_model.py
  defines them and the weights are set from the `.weights.h5` files. Input: the 10 most recent
  frames, columns 13 to 240 of the 64 x 256 image (class_stimuli.py, `[:, 13:241]`), minus 255
  (Methods, Description of 1-to-1 network). Batchnorm epsilon 0.001 (the saved config). Movement
  outputs are z-scored; `UNZ` holds the code's constants to convert back (get_predicted_output).
- Knockout sets a unit to 0 (Methods, Knockout training); "knockout-centered" inactivation sets
  it to its mean over the frames (class_model.py, get_predicted_silencted_output; Figure 4).
"""

from __future__ import annotations

import io
import re
import zipfile
import pickle
import urllib.request

import h5py
import numpy as np
import remfile
from dandi.dandiapi import DandiAPIClient

DANDISET_ID = "000951"
DANDISET_VERSION = "0.240418.2218"
FPS = 30.0
WINDOW = 600                # 20 s at 30 Hz, Methods
LC_TYPES = ["LC4", "LC6", "LC9", "LC10a", "LC10ad", "LC10bc", "LC10d", "LC11", "LC12", "LC13",
            "LC15", "LC16", "LC17", "LC18", "LC20", "LC21", "LC22", "LC24", "LC25", "LC26", "LC31",
            "LPLC1", "LPLC2"]           # class_model.py order = model unit order
CONTROL = "PDB-control"
OUTPUTS = ["forward", "lateral", "angular", "pfast", "pslow", "sine"]   # network output order
REPO = "https://raw.githubusercontent.com/murthylab/one2one-mapping"
REPO_COMMIT = "211e49886f74bd954866ded2474cace72187f4a6"
UNZ = [(0.131218, 0.056153), (0.065737, 0.001365), (6.372305, 0.052968)]  # (sd, mean) of control
N_LAG = 10

_B = "processing/behavior/"
_J = _B + "Joint positions of head and body for male and female/"
_M = _B + "Male courtship behavior/"


# --- the archive ---------------------------------------------------------------------------------

def assets() -> list[dict]:
    """Every asset of the pinned version: path, size, streaming URL."""
    with DandiAPIClient() as client:
        ds = client.get_dandiset(DANDISET_ID, DANDISET_VERSION)
        return [{"path": a.path, "size": a.size,
                 "url": a.get_content_url(follow_redirects=1, strip_query=True)}
                for a in ds.get_assets()]


def genotype(path: str) -> str:
    """LC type or control, from the subject folder (sub-<type>-fly<n>)."""
    return re.match(r"sub-(.+)-fly\d+/", path).group(1)


def open_nwb(url: str) -> h5py.File:
    return h5py.File(remfile.File(url), "r")


# --- one courtship session ---------------------------------------------------------------------

def _window_mean(x: np.ndarray, w: int = WINDOW) -> np.ndarray:
    """Centred moving mean over w frames, over the frames that exist at the edges."""
    x = np.asarray(x, float)
    c = np.concatenate([[0.0], np.cumsum(x)])
    n = len(x)
    i = np.arange(n)
    lo = np.clip(i - w // 2, 0, n)
    hi = np.clip(i + w // 2, 0, n)
    return (c[hi] - c[lo]) / (hi - lo)


def female_angle(mh, mb, fb) -> np.ndarray:
    """Signed angle (degrees, right positive) of the female thorax from the male heading, at his head.

    Heading is thorax to head. Divided by 180 it is the female position of the reconstruction
    (class_reconstruct.py, get_position_along_circumfrence)."""
    hd = mh - mb
    rel = fb - mh
    # right of the heading is the clockwise side; in x-y coordinates seen from above that is
    # the side where cross(hd, rel) < 0 (class_reconstruct.py: orth = [hd_y, -hd_x]).
    cross = hd[:, 0] * rel[:, 1] - hd[:, 1] * rel[:, 0]
    dot = (hd * rel).sum(1)
    return -np.degrees(np.arctan2(cross, dot))


def load_session(asset: dict) -> dict:
    """Read the tracks, velocities and song of one courtship file and derive per-frame measures."""
    f = open_nwb(asset["url"])
    pos = {k: f[_J + f"{k} position/data"][:] for k in
           ("male head", "male body", "female head", "female body")}
    beh = {k: f[_M + f"male {k}/data"][:] for k in
           ("forward velocity", "lateral velocity", "angular velocity", "sine song",
            "Pfast song", "Pslow song")}
    labels = f[_B + "Song labels/song labels/data"][:]
    start = f["session_start_time"][()].decode()
    sid = f["general/subject/subject_id"][()].decode()
    n_stim = f[_B + "Reconstructed stimuli/data"].shape[0]
    f.close()
    n = len(beh["sine song"])
    mh, mb, fh, fb = (pos[k][:n] for k in ("male head", "male body", "female head", "female body"))
    dist = np.linalg.norm(fb - mb, axis=1)
    ang = female_angle(mh, mb, fb)
    # male thorax velocity (mm/s) projected on the unit vector to the female thorax
    vel = np.vstack([np.zeros((1, 2)), np.diff(pos["male body"], axis=0)])[:n] * FPS
    u = (fb - mb) / np.maximum(dist[:, None], 1e-9)
    towards = (vel * u).sum(1)
    # female rotation and size as the reconstruction defines them (class_reconstruct.py)
    hm = (mh - mb) / np.maximum(np.linalg.norm(mh - mb, axis=1, keepdims=True), 1e-9)
    om = np.stack([hm[:, 1], -hm[:, 0]], 1)
    hf = fh - fb
    hf = hf / np.maximum(np.linalg.norm(hf, axis=1, keepdims=True), 1e-9)
    rel = fb - mh
    hf2 = np.stack([(hf * hm).sum(1), (hf * om).sum(1)], 1)
    rel2 = np.stack([(rel * hm).sum(1), (rel * om).sum(1)], 1)
    rel2 /= np.maximum(np.linalg.norm(rel2, axis=1, keepdims=True), 1e-9)
    p_ = np.clip((hf2 * rel2).sum(1), -1, 1)
    p_orth = hf2[:, 0] * -rel2[:, 1] + hf2[:, 1] * rel2[:, 0]
    rotation = np.where(p_orth < 0, -1.0, 1.0) * np.degrees(np.arccos(p_))
    d_head = np.linalg.norm(rel, axis=1)
    size = 2 * np.arctan(2.0 / np.maximum(d_head, 1e-6)) / np.pi   # Methods: 4-mm sphere, 1 = 180 deg
    sine, pfast, pslow = (beh[k].astype(bool) for k in ("sine song", "Pfast song", "Pslow song"))
    song = sine | pfast | pslow
    crit = {"dist": _window_mean(dist) < 5.0,
            "song": _window_mean(song) > 0.1,
            "angle_a": _window_mean(np.abs(ang)) <= 45.0,
            "angle_b": np.abs(_window_mean(ang)) <= 45.0,
            "towards": _window_mean(towards) >= 4.5}
    court_a = crit["dist"] | crit["song"] | crit["angle_a"] | crit["towards"]
    court_b = crit["dist"] | crit["song"] | crit["angle_b"] | crit["towards"]
    # forward velocity recomputed from the head-body heading, to check the stored series
    hd = mb[1:] - mb[:-1]
    head = (mh - mb)[:-1]
    head /= np.maximum(np.linalg.norm(head, axis=1, keepdims=True), 1e-9)
    fwd_check = np.r_[(hd * head).sum(1), np.nan]
    return {
        "path": asset["path"], "url": asset["url"], "genotype": genotype(asset["path"]),
        "subject_id": sid, "start": start, "year": int(start[:4]), "n": n,
        "n_pos": len(pos["male body"]), "n_stim": n_stim, "n_labels": len(labels),
        "labels": labels, "dist": dist.astype(np.float32), "angle": ang.astype(np.float32),
        "towards": towards.astype(np.float32), "rotation": rotation.astype(np.float32),
        "size": size.astype(np.float32),
        "forward": beh["forward velocity"].astype(np.float32),
        "lateral": beh["lateral velocity"].astype(np.float32),
        "angular": beh["angular velocity"].astype(np.float32),
        "fwd_check": fwd_check.astype(np.float32),
        "sine": sine, "pfast": pfast, "pslow": pslow, "court_a": court_a, "court_b": court_b,
        "crit": crit, "pos_range": (float(min(p.min() for p in pos.values())),
                                    float(max(p.max() for p in pos.values()))),
    }


def load_sessions(asset_list: list[dict], workers: int = 4) -> list[dict]:
    """Every courtship session, sorted by path, read in parallel processes (h5py serialises threads)."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    beh = sorted((a for a in asset_list if a["path"].endswith("_behavior+image.nwb")),
                 key=lambda a: a["path"])
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        return list(ex.map(load_session, beh, chunksize=4))


def session_measures(s: dict) -> dict:
    """Per-session summaries used by the Figure 1 and Extended Data Figure 1 claims."""
    song = s["sine"] | s["pfast"] | s["pslow"]
    n_song = song.sum()
    n_types = s["sine"].sum() + s["pfast"].sum() + s["pslow"].sum()
    return {
        "path": s["path"], "genotype": s["genotype"], "year": s["year"], "frames": s["n"],
        "dist": float(s["dist"].mean()),
        "court_a": float(s["court_a"].mean()), "court_b": float(s["court_b"].mean()),
        "n_court_a": int(s["court_a"].sum()), "n_court_b": int(s["court_b"].sum()),
        "sine": float(s["sine"].mean()), "pfast": float(s["pfast"].mean()),
        "pslow": float(s["pslow"].mean()),
        "sine_prop_a": float(s["sine"].sum() / n_song) if n_song else np.nan,
        "sine_prop_b": float(s["sine"].sum() / n_types) if n_types else np.nan,
        "front": float((np.abs(s["angle"]) <= 45.0).mean()),
        "forward": float(s["forward"].mean() * FPS),
        "abs_lateral": float(np.abs(s["lateral"]).mean() * FPS),
        "abs_angular": float(np.abs(s["angular"]).mean() * FPS),
    }


# --- statistics ----------------------------------------------------------------------------------

def perm_test(x, y, rng, n=1000, stat="mean"):
    """Two-sided non-paired permutation test of x against y; returns (difference, p)."""
    f = np.mean if stat == "mean" else np.median
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[~np.isnan(x)], y[~np.isnan(y)]
    obs = f(x) - f(y)
    z = np.concatenate([x, y])
    k = 0
    for _ in range(n):
        p = rng.permutation(z)
        if abs(f(p[:len(x)]) - f(p[len(x):])) >= abs(obs) - 1e-12:
            k += 1
    return obs, (k + 1) / (n + 1)


def paired_perm_test(d, rng, n=1000, one_sided=True):
    """Paired permutation (sign-flip) test of the mean of differences d (> 0 for one-sided)."""
    d = np.asarray(d, float)
    obs = d.mean()
    flips = rng.choice([-1.0, 1.0], size=(n, len(d)))
    null = (flips * d).mean(1)
    k = (null >= obs - 1e-12).sum() if one_sided else (np.abs(null) >= abs(obs) - 1e-12).sum()
    return obs, (k + 1) / (n + 1)


def bh(p, alpha=0.05):
    """Benjamini-Hochberg: which p values are significant at FDR alpha."""
    p = np.asarray(p, float)
    order = np.argsort(p)
    m = len(p)
    thresh = alpha * np.arange(1, m + 1) / m
    passed = p[order] <= thresh
    k = np.max(np.where(passed)[0]) + 1 if passed.any() else 0
    sig = np.zeros(m, bool)
    sig[order[:k]] = True
    return sig


# --- the paper's network -------------------------------------------------------------------------

def fetch(path: str) -> bytes:
    """A file of the paper's repository at the pinned commit."""
    with urllib.request.urlopen(f"{REPO}/{REPO_COMMIT}/{path}", timeout=120) as r:
        return r.read()


def _bn(x, w, eps=1e-3):
    g, b, m, v = w
    return g * (x - m) / np.sqrt(v + eps) + b


class Net:
    """One saved network (kind KO, DO or noKO, run 0 to 9), rebuilt from its weights.

    The vision network runs in Keras; the bottleneck and decision network in numpy, so that units
    can be knocked out or held at their mean."""

    def __init__(self, kind: str, run: int):
        import keras
        from keras import layers, Input, Model
        self.name = f"{kind}_model{run}"
        f = h5py.File(io.BytesIO(fetch(f"saved_models/{kind}_models/{kind}_model{run}.weights.h5")), "r")
        P = "_layer_checkpoint_dependencies/"

        def w(name, sub=False):
            g = f[P + ("functional/" + P if sub else "") + name + "/vars"]
            return [g[str(i)][()] for i in range(len(g))]

        x0 = Input((64, 228, 1))
        x = layers.Conv2D(32, 3, strides=2, padding="same", name="c0")(x0)
        x = layers.BatchNormalization(epsilon=1e-3, name="b0")(x)
        x = layers.Activation("relu")(x)
        for i in (1, 2):
            x = layers.SeparableConv2D(32, 3, strides=2, padding="same", name=f"c{i}")(x)
            x = layers.BatchNormalization(epsilon=1e-3, name=f"b{i}")(x)
            x = layers.Activation("relu")(x)
        x = layers.DepthwiseConv2D((8, 29), padding="valid", name="dw")(x)
        x = layers.Flatten()(x)
        x = layers.Dense(16, name="emb")(x)
        self.vision = Model(x0, x)
        for mine, theirs in [("c0", "conv2d"), ("b0", "batch_normalization"),
                             ("c1", "separable_conv2d"), ("b1", "batch_normalization_2"),
                             ("c2", "separable_conv2d_2"), ("b2", "batch_normalization_4"),
                             ("dw", "depthwise_conv2d"), ("emb", "dense")]:
            self.vision.get_layer(mine).set_weights(w(theirs, sub=True))
        # Layers numbered in the order class_model.py creates them.
        self.d1, self.bn1 = w("dense"), w("batch_normalization")
        self.d2, self.bn2 = w("dense_2"), w("batch_normalization_2")
        self.dec = [(w(f"dense_{4 + 2 * i}"), w(f"batch_normalization_{4 + 2 * i}")) for i in range(3)]
        self.out = [w(f"dense_{10 + 2 * i}") for i in range(6)]
        f.close()

    def embed(self, frames: np.ndarray, batch: int = 1024) -> np.ndarray:
        """16 vision embeddings per frame; frames uint8 (n, 64, 256) as stored in the dataset."""
        out = []
        for i in range(0, len(frames), batch):
            x = frames[i:i + batch, :, 13:241].astype(np.float32)[..., None] - 255.0
            out.append(self.vision(x, training=False).numpy())
        return np.concatenate(out) if out else np.zeros((0, 16), np.float32)

    def units(self, emb: np.ndarray, idx: np.ndarray) -> np.ndarray:
        """Model LC responses (n, 23) for the samples whose most recent frame is idx."""
        x = np.concatenate([emb[idx - lag] for lag in range(N_LAG)], axis=1)   # lag 0 first
        h = np.maximum(_bn(x @ self.d1[0] + self.d1[1], self.bn1), 0)
        return np.maximum(_bn(h @ self.d2[0] + self.d2[1], self.bn2), 0)

    def units_static(self, emb: np.ndarray) -> np.ndarray:
        """Model LC responses (n, 23) to sequences of 10 identical frames, one embedding row each."""
        x = np.tile(emb, (1, N_LAG))
        h = np.maximum(_bn(x @ self.d1[0] + self.d1[1], self.bn1), 0)
        return np.maximum(_bn(h @ self.d2[0] + self.d2[1], self.bn2), 0)

    def decide(self, lc: np.ndarray) -> np.ndarray:
        """Outputs (n, 6) from model LC responses: z-scored movement, song probabilities."""
        h = lc
        for d, b in self.dec:
            h = np.maximum(_bn(h @ d[0] + d[1], b), 0)
        o = np.concatenate([h @ W + c for W, c in self.out], axis=1)
        o[:, 3:] = 1 / (1 + np.exp(-o[:, 3:]))
        return o


def unz(out: np.ndarray) -> np.ndarray:
    """Network movement outputs back to the dataset's units per frame (class_model.py constants)."""
    o = out.copy()
    for i, (sd, m) in enumerate(UNZ):
        o[:, i] = o[:, i] * sd + m
    return o


def r2(y, yhat):
    y, yhat = np.asarray(y, float), np.asarray(yhat, float)
    return 1 - np.sum((y - yhat) ** 2) / np.sum((y - y.mean()) ** 2)


def bce_perf(y, p):
    """1 minus binary cross-entropy (Methods, Linking model LC units to behaviour)."""
    p = np.clip(p, 1e-7, 1 - 1e-7)
    return 1 + np.mean(y * np.log(p) + (1 - y) * np.log(1 - p))


# --- simple sequences of the repository ------------------------------------------------------------

def _png(data) -> "PIL.Image.Image":
    """Decode a PNG of the repository's stimuli (network input, not a figure) with PIL's PNG reader."""
    from PIL.PngImagePlugin import PngImageFile
    return PngImageFile(io.BytesIO(data) if isinstance(data, bytes) else data)


def simple_sequence(task: str) -> dict:
    """Frames (320, 64, 256) uint8 and parameters of a repository simple sequence."""
    P = pickle.loads(fetch(f"stimuli/simple_seqs/{task}_stimulus_params_P.pkl"))
    z = zipfile.ZipFile(io.BytesIO(fetch(f"stimuli/simple_seqs/{task}.zip")))
    n = np.asarray(P["female_rotations"]).size
    frames = np.stack([np.array(_png(z.read(f"image{i}.png")).convert("L")) for i in range(n)])
    return {"frames": frames.astype(np.uint8), "size": np.asarray(P["female_sizes"], float).ravel(),
            "position": np.asarray(P["female_positions"], float).ravel(),
            "rotation": np.asarray(P["female_rotations"], float).ravel()}


# --- test windows and embeddings -----------------------------------------------------------------

WIN = 90                    # 3-s test windows (Methods, Training and test data)


def candidate_windows(s: dict, mask_key: str = "court_a") -> np.ndarray:
    """Starts of non-overlapping 90-frame windows (a grid from frame N_LAG) whose frames are all
    courtship frames, leaving room for the 9 earlier input frames and the velocity of each frame."""
    m = s[mask_key]
    starts = np.arange(N_LAG, s["n"] - WIN - 1, WIN)
    ok = np.array([m[a:a + WIN].all() for a in starts], bool) if len(starts) else np.zeros(0, bool)
    return starts[ok]


def draw_test_windows(sessions, rng, per_type: int, types=None, mask_key="court_a"):
    """Per genotype, draw per_type windows at random (without replacement) from all its sessions'
    candidate windows. Returns {session index: sorted starts}."""
    types = types or LC_TYPES + [CONTROL]
    chosen = {}
    for t in types:
        pool = [(i, a) for i, s in enumerate(sessions) if s["genotype"] == t
                for a in candidate_windows(s, mask_key)]
        pick = rng.choice(len(pool), size=min(per_type, len(pool)), replace=False)
        for k in pick:
            i, a = pool[k]
            chosen.setdefault(i, []).append(int(a))
    return {i: sorted(v) for i, v in chosen.items()}


_NETS: dict = {}


def _init_worker():
    import os
    os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
    import tensorflow as tf
    tf.config.threading.set_intra_op_parallelism_threads(1)
    tf.config.threading.set_inter_op_parallelism_threads(1)


def embed_windows(job):
    """Worker: read the frames of each window (9 earlier frames + 90) of one session and embed them
    with each named network. Returns {net name: (n_windows, 99, 16) float32}."""
    url, starts, nets = job
    for kind, run in nets:
        if (kind, run) not in _NETS:
            _NETS[(kind, run)] = Net(kind, run)
    f = open_nwb(url)
    d = f[_B + "Reconstructed stimuli/data"]
    frames = [d[a - (N_LAG - 1):a + WIN] for a in starts]
    f.close()
    out = {}
    for kind, run in nets:
        net = _NETS[(kind, run)]
        e = net.embed(np.concatenate(frames))
        out[f"{kind}{run}"] = e.reshape(len(starts), WIN + N_LAG - 1, 16).astype(np.float32)
    return out


def embed_all(sessions, chosen, nets, processes=4):
    """Embeddings of every chosen window, by network name and session index."""
    import multiprocessing as mp
    order = sorted(chosen, key=lambda i: -len(chosen[i]))
    jobs = [(sessions[i]["url"], chosen[i], nets) for i in order]
    with mp.get_context("spawn").Pool(processes, initializer=_init_worker) as pool:
        res = pool.map(embed_windows, jobs, chunksize=1)
    return {i: r for i, r in zip(order, res)}


def window_units(net: Net, emb: np.ndarray) -> np.ndarray:
    """Model LC responses (n_windows * 90, 23) for windows embedded as (n_windows, 99, 16)."""
    out = []
    for e in emb:
        out.append(net.units(e, np.arange(N_LAG - 1, N_LAG - 1 + WIN)))
    return np.concatenate(out)


def window_targets(s: dict, starts, shift: int) -> np.ndarray:
    """Real outputs (n_windows * 90, 6) for the frames of the windows: movement per frame at index
    t + shift of the stored series, song at frame t."""
    rows = []
    for a in starts:
        t = np.arange(a, a + WIN)
        rows.append(np.stack([s["forward"][t + shift], s["lateral"][t + shift], s["angular"][t + shift],
                              s["pfast"][t], s["pslow"][t], s["sine"][t]], 1).astype(float))
    return np.concatenate(rows)


# --- static stimuli of Figure 3c-e ----------------------------------------------------------------

PATCH_HEIGHT = 0.55   # height / width of the drawn patch, in axis units; calibrated here on the repository's
                      # simple-sequence images (class_reconstruct.py writes 0.46, which, as drawn by numpy here,
                      # does not reproduce those images)


def female_patch(angle: int) -> np.ndarray:
    """The repository's image of the fictive female at an integer rotation (data/stripes360deg), as grey
    levels composited over white."""
    rgba = np.array(_png(fetch(f"data/stripes360deg/fly{int(angle)}.png")).convert("RGBA")).astype(float) / 255
    a = rgba[..., 3:4]
    return ((rgba[..., :3] * a + (1 - a)).mean(2) * 255).astype(np.uint8)


def draw_female(patch: np.ndarray, width: float, positions) -> np.ndarray:
    """Images (n, 64, 256) of the female patch scaled to `width` axis units (2 units = 360 deg = 256 px)
    and PATCH_HEIGHT * width high, centred vertically and at each lateral position (-1 to 1), on white.
    A numpy stand-in for the matplotlib drawing of class_reconstruct.py (a standard choice; the notebook
    compares the two on the repository's sequences)."""
    from PIL import Image
    W = max(1, int(round(width * 128)))
    H = max(1, int(round(PATCH_HEIGHT * width * 128)))
    im = np.array(Image.fromarray(patch).resize((W, H), Image.LANCZOS))
    y0 = int(round(32 - H / 2))
    ys = slice(max(y0, 0), min(y0 + H, 64))
    sub = im[max(0, -y0):max(0, -y0) + (ys.stop - ys.start)]
    out = np.full((len(positions), 64, 256), 255, np.uint8)
    for n, pos in enumerate(positions):
        canvas = np.full((64, 256 * 3 + W), 255, np.uint8)
        x0 = int(round(384 + pos * 128 - W / 2))
        canvas[ys, x0:x0 + W] = np.minimum(canvas[ys, x0:x0 + W], sub)
        out[n] = canvas[:, 256:512]
    return out
