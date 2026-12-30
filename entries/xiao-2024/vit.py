"""Image features and per-neuron linear models of Fig. 6b (claim fig6b-models-predict-free-viewing).

- Images: the paper's OSF deposit (sde8m), a zip in two parts whose members are stored without compression, so each
  image is read with one range request and checked against its CRC.
- Patches (Methods, Computational model; script_cache_stim_grid_repr): 4 x 4 dva around the fixation, on a grid of
  1-dva steps, padded with gray (128), resampled to 384 x 384 pixels.
- Features: timm vit_large_patch16_384, output of blocks.13.attn.qkv averaged over tokens, 3,072 numbers. The Methods
  do not say how pixel values are scaled. The code passes values from 0 to 1: get_preprocessor_by_model_name
  (lib/modeling/models.py) builds the model's own normalisation but never adds it. This follows the code.
  The network runs in bfloat16 for speed (a choice made here; the notebook compares it with float32).
- Models (script_5a, lib/cross_val_pred.py): features and responses standardised over fixations, Ridge with alpha 1e5,
  five folds over images with the code's list of similar images kept in one fold, r of pooled held-out predictions.
"""
import struct
import threading
import time
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np

import freeview as fv

PARTS = (("https://osf.io/download/kcfmg/?version=1", 4294967296),     # Stimuli.z01
         ("https://osf.io/download/s3567/?version=1", 1819054419))     # Stimuli.zip
MODEL, REVISION = "timm/vit_large_patch16_384.augreg_in21k_ft_in1k", "1a0edc93ef27935b955ce67a344087b140f85d47"
SIZE, GRAY = 384, 128
_LOCK = threading.Lock()


_STORE = {}


def _store(part, fresh=False):
    """The storage address OSF's download link leads to, asked for once and kept: OSF limits how often it is asked."""
    with _LOCK:
        if fresh or part not in _STORE:
            q = urllib.request.Request(PARTS[part][0], headers={"Range": "bytes=0-0"})
            with urllib.request.urlopen(q, timeout=120) as r:
                _STORE[part] = r.geturl()
        return _STORE[part]


def _range(part, a, b, tries=6):
    """Bytes a to b (exclusive) of a part of the archive; a failed request is retried after a wait, then raised."""
    size = PARTS[part][1]
    for k in range(tries):
        try:
            q = urllib.request.Request(_store(part, fresh=k > 1), headers={"Range": f"bytes={a}-{min(b, size) - 1}"})
            with urllib.request.urlopen(q, timeout=120) as r:
                if r.status != 206:
                    raise OSError("no range answer from the storage of the archive")
                raw = r.read()
            break
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(5 * 2 ** k)
    return raw + (_range(part + 1, 0, b - size) if b > size else b"")


def image_index():
    """file name -> (part, offset of its header, size, CRC), from the archive's central directory."""
    n = PARTS[1][1]
    size, start = struct.unpack("<II", _range(1, n - 22, n)[12:20])
    raw, i, out = _range(1, start, start + size), 0, {}
    while i < len(raw):
        h = struct.unpack("<IHHHHHHIIIHHHHHII", raw[i:i + 46])
        out[raw[i + 46:i + 46 + h[10]].decode()] = h[13], h[16], h[8], h[7]
        i += 46 + h[10] + h[11] + h[12]
    return out


def read_image(index, name):
    """A stimulus as an (h, w, 3) uint8 array, red first, without alpha. The stimuli are input data of the models, not
    figures of the paper."""
    import cv2
    part, start, size, crc = index[name]
    raw = _range(part, start, start + size + 1024)
    a = 30 + sum(struct.unpack("<HH", raw[26:30]))
    raw = raw[a:a + size]
    if zlib.crc32(raw) != crc:
        raise ValueError(f"{name}: CRC differs")
    im = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_COLOR | cv2.IMREAD_IGNORE_ORIENTATION)
    if im is None:
        raise ValueError(f"{name}: cannot be decoded")
    return im[:, :, ::-1].copy()


def read_images(names):
    index = image_index()
    with ThreadPoolExecutor(8) as ex:
        return dict(zip(names, ex.map(lambda n: read_image(index, n), names)))


def patch(im, size_dva, x, y, width=4):
    """The patch `width` dva wide centred on (x, y) dva from the image centre (y up), SIZE x SIZE pixels."""
    import cv2
    u = (np.arange(SIZE) + .5) / SIZE * width - width / 2
    px = im.shape[1] / size_dva[0] * (x + u + size_dva[0] / 2)
    py = im.shape[0] / size_dva[1] * (-y + u + size_dva[1] / 2)
    m1, m2 = np.meshgrid(px.astype(np.float32), py.astype(np.float32))
    out = cv2.remap(im.astype(np.float32), m1, m2, interpolation=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT,
                    borderValue=(GRAY,) * 3)
    return np.round(out).astype(np.uint8)


def load_model():
    import timm
    return timm.create_model(f"hf-hub:{MODEL}@{REVISION}", pretrained=True).eval()


def features(model, patches, dtype=None, batch=8, label=None):
    """blocks.13.attn.qkv averaged over tokens, (n, 3072); the blocks after it are not run."""
    import torch
    out, t = [], time.time()
    with torch.inference_mode():
        for a in range(0, len(patches), batch):
            x = torch.from_numpy(np.stack(patches[a:a + batch])).permute(0, 3, 1, 2).float() / 255
            x = x.to(dtype) if dtype is not None else x
            x = model.norm_pre(model._pos_embed(model.patch_embed(x)))
            for b in model.blocks[:13]:
                x = b(x)
            b = model.blocks[13]
            out.append(b.attn.qkv(b.norm1(x)).float().mean(1).numpy())
            if label and (a // batch) % 100 == 99:
                print(f"{label}: {a + batch} of {len(patches)} patches, {(time.time() - t) / 60:.1f} min", flush=True)
    return np.concatenate(out)


def standardize(x):
    s = x.std(0)
    return (x - x.mean(0)) / np.where(s == 0, 1, s)


def folds(groups, gen, n=5):
    """Group k-fold over images in a shuffled order (cv_split_by_image)."""
    from sklearn.model_selection import GroupKFold
    o = gen.permutation(len(groups))
    return [(o[a], o[b]) for a, b in GroupKFold(n).split(o, groups=np.asarray(groups)[o])]


def cv_r(X, Y, splits, alpha=1e5):
    """r between responses and pooled held-out predictions, per column of Y."""
    from sklearn.linear_model import Ridge
    X, Y = standardize(X.astype(np.float64)), standardize(Y.astype(np.float64))
    pred = np.zeros_like(Y)
    for a, b in splits:
        pred[b] = Ridge(alpha=alpha).fit(X[a], Y[a]).predict(X[b]).reshape(len(b), -1)
    with np.errstate(all="ignore"):
        return (standardize(pred) * Y).mean(0) / np.where(Y.std(0) > 0, 1, np.nan)


def normalised(r, ceiling):
    """Methods: r divided by return-fixation self-consistency (values <= 0 left out), clipped to 0 to 1, squared."""
    with np.errstate(all="ignore"):
        return np.where(ceiling > 0, np.clip(r / ceiling, 0, 1) ** 2, np.nan)


def similar_images():
    """image -> the image that stands for its group (db/similar_images.txt)."""
    rows = [line.split("\t") for line in fv.code_archive()["db/similar_images.txt"].decode().splitlines()]
    return {v.strip(): r[0].strip() for r in rows for v in r[1:]}
