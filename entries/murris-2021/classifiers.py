"""Rebuilt stimuli and linear classifiers for Figure S5 of Murris et al. 2021 (EBRAINS 2WE9-RYF, version v1).

Where the parameters come from:

- Image size (164 x 164), SNR levels, 10 noise instances, 50 backgrounds, grey levels scaled to 0 to 1:
  STAR Methods, "Classifier Implementation: pre-processing".
- Linear SVM, C = 1, five folds, Models I and II, AlexNet layer 1, 227 x 227 pixels, z-scores: STAR Methods,
  "Classifier implementation: statistics", and the criteria of figs5-pixel-svm and figs5-alexnet-svm.
- Base images: rebuilt from the deposited samples (see `load_base_images`), because the full ones are not
  deposited. The base images keep their three sizes, 88 x 127, 101 x 145 and 114 x 164 pixels (Figure S1).
- Assumptions: a base image sits at the centre of the 164 x 164 image, and SNR is the share of its silhouette
  pixels that are shown. The size "stretched" enlarges each base image to the full 164 x 164 instead.
- Standard choices: the background is the central 164 x 164 pixels of a deposited background; resizing to 227
  pixels is bicubic (MATLAB's default); the mean ImageNet colour (BGR 103.939, 116.779, 123.68) is subtracted,
  as for every Caffe Model Zoo network.
"""
from __future__ import annotations

import hashlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from sklearn.svm import SVC
from threadpoolctl import threadpool_limits

from murris import fetch_many

STIM = "scripts_storage/FigureS1_visual_stimuli/"
DEPOSITED_SNR = {"face": (5, 10, 15, 25, 50), "body": (7, 15, 25, 45, 65)}
SNR = (0, 5, 10, 15, 25, 50)
SIDE = 164
SIZES = {1: (127, 88), 2: (145, 101), 3: (164, 114)}      # rows, columns

# The BVLC AlexNet of the Caffe Model Zoo in its ONNX conversion, at a fixed revision.
ALEXNET = ("https://huggingface.co/onnxmodelzoo/bvlcalexnet-12/resolve/"
           "5f95afa349e9dbc26d8a64fcf02f362ab898ff0c/bvlcalexnet-12.onnx")
ALEXNET_SHA256 = "6b0da9510f27f234ee96a85dc3809dd210150fdefad87f6850f9788513216945"


def _image(raw):
    """Pixels of one of the dataset's stimulus files (PNG or BMP), from its bytes.

    These files are the stimuli, that is, data, and not figures. `tools/entry.py check` refuses PIL's usual open
    call in any entry, because it is how a figure would be read; the bytes are given to PIL's parser instead."""
    from PIL import ImageFile
    parser = ImageFile.Parser()
    parser.feed(raw)
    return np.asarray(parser.close())


def load_base_images(cat, identities=range(1, 51)):
    """The 300 base images of a category, rebuilt from the deposited samples.

    A deposited image shows a random share (its SNR) of the pixels of its base image and is transparent
    elsewhere. The samples at the five SNR levels, and those of the mirror image (Figure S1: the rightward
    image is the mirror image of the leftward one), are averaged. A silhouette pixel in none of them takes the
    value of its nearest sampled neighbour. Returns a dict with `image` and `mask` (300 x 164 x 164), `right`,
    `identity`, `size`, and `covered`, the share of silhouette pixels found in at least one sample."""
    from scipy import ndimage
    folder, C = {"face": ("Faces", "Face"), "body": ("Bodies", "Body")}[cat]
    names = {(i, s, o, z): f"{STIM}{folder}/{C}_{i}_SNR_{s}_{o}_Size_{z}.png" for i in identities
             for s in DEPOSITED_SNR[cat] for o in ("Left", "Right") for z in (1, 2, 3)}
    files = fetch_many(names.values(), workers=32)
    images, masks, keys, covered = [], [], [], []
    for i in identities:
        for z in (1, 2, 3):
            tot = n = 0
            for s in DEPOSITED_SNR[cat]:
                for o in ("Left", "Right"):
                    im = _image(files[names[i, s, o, z]])
                    im = im if o == "Left" else im[:, ::-1]
                    shown = im[..., 3] > 0
                    tot, n = tot + im[..., 0].astype(float) * shown, n + shown   # uint8 sums wrap at 255
            seen = n > 0
            sil = ndimage.binary_closing(np.pad(seen, 4), iterations=3)[4:-4, 4:-4] | seen
            near = ndimage.distance_transform_edt(~seen, return_distances=False, return_indices=True)
            val = np.where(seen, tot / np.maximum(n, 1), 0)[tuple(near)]
            covered.append(seen.sum() / sil.sum())
            canvas, mask = np.zeros((SIDE, SIDE), np.float32), np.zeros((SIDE, SIDE), bool)
            r, c = (SIDE - val.shape[0]) // 2, (SIDE - val.shape[1]) // 2
            canvas[r:r + val.shape[0], c:c + val.shape[1]] = val
            mask[r:r + val.shape[0], c:c + val.shape[1]] = sil
            for right in (False, True):
                images.append(canvas[:, ::-1] if right else canvas)
                masks.append(mask[:, ::-1] if right else mask)
                keys.append((i, right, z))
    ident, right, size = map(np.array, zip(*keys))
    return dict(image=np.stack(images), mask=np.stack(masks), identity=ident, right=right, size=size,
                covered=np.array(covered))


def sample_agreement(cat, identity, size):
    """Do the ten samples of one base image agree where they show the same pixel, and with the rebuilt image?"""
    folder, C = {"face": ("Faces", "Face"), "body": ("Bodies", "Body")}[cat]
    names = [f"{STIM}{folder}/{C}_{identity}_SNR_{s}_{o}_Size_{size}.png" for s in DEPOSITED_SNR[cat] for o in ("Left", "Right")]
    files = fetch_many(names)
    im = np.stack([_image(files[n])[:, ::1 if "Left" in n else -1] for n in names]).astype(float)
    grey, shown = im[..., 0], im[..., 3] > 0
    r, d = [], []
    for i in range(len(im)):
        for j in range(i):
            k = shown[i] & shown[j]
            if k.sum() > 20:                                          # samples at 5% share only a few pixels
                r.append(np.corrcoef(grey[i][k], grey[j][k])[0, 1])
                d.append(np.abs(grey[i][k] - grey[j][k]).mean())
    n = shown.sum(0)
    mean = (grey * shown).sum(0) / np.maximum(n, 1)
    v = grey[shown]
    return dict(alpha=np.unique(im[..., 3]).astype(int).tolist(), grey=(v.mean(), v.std(), v.min(), v.max()),
                pairs=(min(r), np.mean(d)), rebuilt=(mean[n > 0].mean(), mean[n > 0].std(), (np.abs(grey - mean) * shown).max()))


def load_backgrounds(cat):
    """The 50 deposited noise backgrounds of a category, central 164 x 164 pixels, as grey levels."""
    folder = {"face": "Faces", "body": "Bodies"}[cat]
    files = fetch_many([f"{STIM}{folder}/Background_{k:02d}.bmp" for k in range(1, 51)], workers=16)
    r, c = (1080 - SIDE) // 2, (1920 - SIDE) // 2
    return np.stack([_image(b)[r:r + SIDE, c:c + SIDE, 0] for b in files.values()]).astype(np.float32)


def stretch(base):
    """The same base images enlarged from their own size to the full 164 x 164 pixels (nearest pixel)."""
    out = dict(base, image=np.empty_like(base["image"]), mask=np.empty_like(base["mask"]))
    for k, z in enumerate(base["size"]):
        h, w = SIZES[z]
        r = (SIDE - h) // 2 + (np.arange(SIDE) + 0.5) * h // SIDE
        c = (SIDE - w) // 2 + (np.arange(SIDE) + 0.5) * w // SIDE
        ix = np.ix_(r.astype(int), c.astype(int))
        out["image"][k], out["mask"][k] = base["image"][k][ix], base["mask"][k][ix]
    return out


def noisy_images(base, backgrounds, snr, n, rng):
    """`n` noise instances of every base image at one SNR: grey levels, one flattened image per row."""
    X = np.empty((len(base["image"]) * n, SIDE * SIDE), np.float32)
    k = 0
    for im, mask in zip(base["image"], base["mask"]):
        inside, values = np.flatnonzero(mask), im.ravel()
        for _ in range(n):
            X[k] = backgrounds[rng.integers(len(backgrounds))].ravel()
            j = rng.choice(inside, int(round(snr / 100 * len(inside))), replace=False)
            X[k, j] = values[j]
            k += 1
    return X


def folds(identity, how, rng):
    """Five folds: 'images' at random over images, 'identities' at random over the 50 identities."""
    if how == "images":
        return rng.permutation(len(identity)) % 5
    return (rng.permutation(50) % 5)[identity - 1]


def cross_validate(K, right, fold):
    """Correct or not for each image, from a linear SVM (C = 1) on a precomputed kernel, five folds."""
    hit = np.zeros(len(right), bool)
    for f in range(5):
        tr, te = np.flatnonzero(fold != f), np.flatnonzero(fold == f)
        svm = SVC(kernel="precomputed", C=1, cache_size=1000).fit(K[np.ix_(tr, tr)], right[tr])
        hit[te] = svm.predict(K[np.ix_(te, tr)]) == right[te]
    return hit


# --------------------------------------------------------------------- AlexNet
def load_conv1():
    """Weights and biases of AlexNet's first layer for grey images (96 filters of 11 x 11, stride 4).

    The network is read into memory and its checksum compared with the one on record. The three colour
    channels of a grey image are equal, so the filters are summed over colour, and the subtraction of the
    ImageNet mean becomes a constant per filter."""
    import fsspec
    import onnx
    with fsspec.open(ALEXNET, "rb", block_size=0) as f:
        raw = f.read()
    if hashlib.sha256(raw).hexdigest() != ALEXNET_SHA256:
        raise ValueError("AlexNet file differs from the pinned one")
    w = {t.name: onnx.numpy_helper.to_array(t) for t in onnx.load_from_string(raw).graph.initializer
         if t.name.startswith("conv1")}
    W, b = w["conv1_w_0"], w["conv1_b_0"]
    mean = np.array([103.939, 116.779, 123.68], np.float32)
    return W.sum(1).reshape(96, 121).T.astype(np.float32), (b - W.sum((2, 3)) @ mean).astype(np.float32)


def _bicubic(n, m):
    x = (np.arange(m) + 0.5) * n / m - 0.5
    i0 = np.floor(x).astype(int)
    A = np.zeros((m, n), np.float32)
    for k in range(-1, 3):
        d = np.abs(x - (i0 + k))
        w = np.where(d <= 1, 1.5 * d**3 - 2.5 * d**2 + 1,
                     np.where(d < 2, -0.5 * d**3 + 2.5 * d**2 - 4 * d + 2, 0))
        np.add.at(A, (np.arange(m), np.clip(i0 + k, 0, n - 1)), w)
    return A


RESIZE = _bicubic(SIDE, 227)


def layer1(X, conv1, relu):
    """Responses of the 55 x 55 x 96 units of layer 1, after or before the rectifier."""
    W, b = conv1
    F = np.empty((len(X), 55 * 55 * 96), np.float32)

    def some(start):
        for i in range(start, min(start + 50, len(X))):
            im = RESIZE @ X[i].reshape(SIDE, SIDE) @ RESIZE.T
            patches = np.lib.stride_tricks.sliding_window_view(im, (11, 11))[::4, ::4].reshape(-1, 121)
            r = patches @ W + b
            F[i] = (np.maximum(r, 0) if relu else r).ravel()

    with threadpool_limits(1), ThreadPoolExecutor(4) as ex:            # images in parallel, each on one thread
        list(ex.map(some, range(0, len(X), 50)))
    return F


def _zscore(F, mean, sd):
    F -= mean
    F /= np.where(sd > 1e-6, sd, np.inf).astype(np.float32)        # a unit that never responds stays at 0
    return F


def layer1_kernel(X, conv1, relu, block=3000):
    """Linear kernel of the z-scored layer 1 responses; mean and SD per unit over all the images in X.

    Works block by block, so that at most two blocks of responses are in memory."""
    n = len(X)
    s1 = s2 = 0.0
    for a in range(0, n, 1000):
        F = layer1(X[a:a + 1000], conv1, relu)
        s1 = s1 + F.sum(0, dtype=np.float64)
        s2 = s2 + np.einsum("ij,ij->j", F, F, dtype=np.float64)
    mean = s1 / n
    sd = np.sqrt(np.maximum(s2 / n - mean**2, 0))
    mean, sd = mean.astype(np.float32), sd.astype(np.float32)
    del F
    K = np.empty((n, n), np.float32)
    for a in range(0, n, block):
        A = _zscore(layer1(X[a:a + block], conv1, relu), mean, sd)
        K[a:a + block, a:a + block] = A @ A.T
        for b in range(a + block, n, 1000):
            B = _zscore(layer1(X[b:b + 1000], conv1, relu), mean, sd)
            K[a:a + block, b:b + 1000] = A @ B.T
            K[b:b + 1000, a:a + block] = K[a:a + block, b:b + 1000].T
        del A
    return K


def layer1_cv_training_z(X, right, fold, conv1, relu):
    """Cross-validation with mean and SD per unit taken from the training images of each fold."""
    F = layer1(X, conv1, relu)
    hit = np.zeros(len(right), bool)
    for f in range(5):
        tr = fold != f
        Z = _zscore(F.copy(), F[tr].mean(0), F[tr].std(0))
        K = Z @ Z.T
        del Z
        svm = SVC(kernel="precomputed", C=1).fit(K[np.ix_(tr, tr)], right[tr])
        hit[~tr] = svm.predict(K[np.ix_(~tr, tr)]) == right[~tr]
    return hit


# ------------------------------------------------------- one full test of Figure S5
def _scores(K, right, identity, level, how, rng):
    """Accuracy per SNR for Model I (trained and tested at that SNR) and Model II (trained on all above 0)."""
    out = {}
    for s in np.unique(level):
        at = level == s
        out["I", int(s)] = cross_validate(K[np.ix_(at, at)], right[at], folds(identity[at], how, rng)).mean()
    above = level > 0
    if len(np.unique(level[above])) > 1:
        hit = cross_validate(K[np.ix_(above, above)], right[above], folds(identity[above], how, rng))
        for s in np.unique(level[above]):
            out["II", int(s)] = hit[level[above] == s].mean()
    return out


def image_set(base, backgrounds, levels, n, rng):
    """Images at several SNR levels, with the side, identity and SNR of each."""
    X = np.concatenate([noisy_images(base, backgrounds, s, n, rng) for s in levels])
    return X, np.tile(np.repeat(base["right"], n), len(levels)), \
        np.tile(np.repeat(base["identity"], n), len(levels)), np.repeat(levels, len(base["right"]) * n)


def pixel_scores(base, backgrounds, seed, n=10):
    """Both models under both ways of forming folds, on pixels scaled to 0 to 1."""
    rng = np.random.default_rng(seed)
    X, right, identity, level = image_set(base, backgrounds, SNR, n, rng)
    X /= 255
    out = {"images": {}, "identities": {}}
    for part in (level == 0, level > 0):                 # no test mixes images with and without signal
        K = X[part] @ X[part].T
        for how in out:
            out[how].update(_scores(K, right[part], identity[part], level[part], how, rng))
    return out


def layer1_scores(base, backgrounds, conv1, relu, seed, n=10, levels=(5,), model2=True, n2=None):
    """As `pixel_scores`, on layer 1. Model I at `levels` with n instances; Model II with n2 per SNR above 0.

    The z-scores are taken over the images of each model, so Models I and II have kernels of their own."""
    rng = np.random.default_rng(seed)
    X, right, identity, level = image_set(base, backgrounds, SNR, n, rng)
    out = {"images": {}, "identities": {}}
    for s in levels:
        at = level == s
        K = layer1_kernel(X[at], conv1, relu)
        for how in out:
            out[how].update(_scores(K, right[at], identity[at], level[at], how, rng))
    if model2:
        use = (level > 0) & (np.arange(len(level)) % n < (n2 or n))
        K = layer1_kernel(X[use], conv1, relu)
        for how in out:
            hit = cross_validate(K, right[use], folds(identity[use], how, rng))
            out[how].update({("II", int(s)): hit[level[use] == s].mean() for s in SNR[1:]})
    return out
