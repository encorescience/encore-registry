"""Network side of the Lu & Ku (2023) attempt: VGG-Face and untrained VGG-16 activations, the Fatigue and
Sharpening models, and the similarity with the EEG.

Where each parameter comes from (M and O numbers are those of the header of claims/lu-2023.yaml):

- layers: the even layers 2 to 16 with the pooling of Figure S1A; layers 6, 8, 12 and 14 after the ReLU (O8,
  Equation 1 orders activations down to zero), layer 16 has none.
- weights: VGG-Face of Parkhi et al. (2015), the paper's reference 50, in Albanie's PyTorch port vgg_face_dag, read
  from a Hugging Face repository at a commit. The notebook prints its SHA-256. ASSUMPTION (O9): the paper names no port.
- images: the 450 bitmaps of the dataset (stimuli/), stretched to 224 x 224 (bilinear), grey repeated in three
  channels, the port's channel means subtracted. ASSUMPTION (O9), checked by the claim layer2-pca-307.
- untrained network: VGG-16 with torchvision's initialisation (He normal by fan out, linear layers normal with sd
  0.01, zero biases) and dropout left on, applied once per image. ASSUMPTION (O9): the paper says "left untrained and
  initialized with random weights". Its Figure S2B is grainy at layers 14 and 16 and not before, which this gives and
  the same network in evaluation mode does not. Variants: evaluation mode; PyTorch's plain layer initialisation.
- Fatigue and Sharpening: Methods, "Repetition suppression simulations in DCNN" (Equations 1 and 2) and "Modified
  DCNN RDMs" (0.9; 0.5 and 0.05), with the readings O5 to O8. ASSUMPTION (O8): layer 16, which has negative values,
  is ranked by absolute value, because ranking by signed value gives a Sharpening RDM unlike Figure S3B.
- PCA to over 95% of the variance, 1 - Pearson r, average within conditions, Spearman over 36 cells, trained minus
  untrained: Methods, "DCNN RDMs", "Modified DCNN RDMs", "RSA between EEG and DCNNs" (M6, M7).
  The Methods mention no scaling of the nodes before the PCA, and none is adopted. Variant "O7d": each node divided by
  its standard deviation over the vectors, a common step before scikit-learn's PCA, with which layer 2 keeps a number
  of components within tolerance of the paper's 307.
"""
import hashlib
import io
import pickle
from collections import OrderedDict
from concurrent.futures import ThreadPoolExecutor

import numpy as np
from PIL import Image
from scipy import stats
from threadpoolctl import threadpool_limits

import facerep_eeg as fe

HF_REPO = "KenjieDec/Time-Travel-Rephotography_vgg_face_dag"
HF_COMMIT = "ce9845a20cb9eebb00ac79bd4a7cdba14e37b8c2"
WEIGHTS = f"https://huggingface.co/{HF_REPO}/resolve/{HF_COMMIT}/vgg_face_dag.pt"
MEAN = np.array([129.186279296875, 104.76238250732422, 93.59396362304688], np.float32)   # the port's own, RGB
LAYERS = [2, 4, 6, 8, 10, 12, 14, 16]
CONVS = [("conv1_1", 3, 64), ("conv1_2", 64, 64), ("conv2_1", 64, 128), ("conv2_2", 128, 128),
         ("conv3_1", 128, 256), ("conv3_2", 256, 256), ("conv3_3", 256, 256), ("conv4_1", 256, 512),
         ("conv4_2", 512, 512), ("conv4_3", 512, 512), ("conv5_1", 512, 512), ("conv5_2", 512, 512),
         ("conv5_3", 512, 512)]
FCS = [("fc6", 25088, 4096), ("fc7", 4096, 4096), ("fc8", 4096, 2622)]
POOL_AFTER = {"conv1_2", "conv2_2", "conv3_3", "conv4_3", "conv5_3"}


class _Unpickler(pickle.Unpickler):
    """Reads a PyTorch (pre-1.6 format) state dict without PyTorch; only the classes below are allowed."""

    def __init__(self, f, stores):
        super().__init__(f)
        self.stores = stores

    def find_class(self, module, name):
        if name == "OrderedDict":
            return OrderedDict
        if name == "_rebuild_tensor_v2":
            return lambda store, offset, size, stride, *_: (store, offset, size)
        if name == "FloatStorage":
            return "FloatStorage"
        raise pickle.UnpicklingError(f"{module}.{name}")

    def persistent_load(self, pid):
        self.stores[pid[2]] = pid[4]
        return pid[2]


def trained_weights():
    raw = fe.fetch(WEIGHTS)
    digest = hashlib.sha256(raw).hexdigest()
    f, stores = io.BytesIO(raw), {}
    for _ in range(3):
        pickle.load(f)
    state = _Unpickler(f, stores).load()
    keys = pickle.load(f)
    data = {}
    for k in keys:
        n = int(np.frombuffer(f.read(8), "<i8")[0])
        data[k] = np.frombuffer(raw, "<f4", n, f.tell())
        f.seek(4 * n, 1)
    w = {name: data[s][o:o + int(np.prod(size))].reshape(size).copy() for name, (s, o, size) in state.items()}
    return w, digest


def random_weights(seed, kind="vgg"):
    """kind 'layer': PyTorch's default for Conv2d and Linear. 'vgg': torchvision's VGG (He normal by fan out for
    convolutions, normal with sd 0.01 for the others, biases zero)."""
    rng = np.random.default_rng(seed)
    w = {}
    for name, a, b in CONVS + FCS:
        shape = (b, a, 3, 3) if name.startswith("conv") else (b, a)
        fan_in = int(np.prod(shape[1:]))
        if kind == "layer":
            u = 1 / np.sqrt(fan_in)
            w[name + ".weight"] = ((rng.random(shape, np.float32) * 2 - 1) * u).astype(np.float32)
            w[name + ".bias"] = ((rng.random(b, np.float32) * 2 - 1) * u).astype(np.float32)
        else:
            sd = np.sqrt(2 / (b * 9)) if name.startswith("conv") else 0.01
            w[name + ".weight"] = (rng.standard_normal(shape, np.float32) * sd).astype(np.float32)
            w[name + ".bias"] = np.zeros(b, np.float32)
    return w


STAGES = {2: ["conv1_1", "conv1_2"], 4: ["conv2_1", "conv2_2"], 6: ["conv3_1", "conv3_2"], 8: ["conv3_3", "conv4_1"],
          10: ["conv4_2", "conv4_3"], 12: ["conv5_1", "conv5_2"], 14: ["conv5_3", "fc6"], 16: ["fc7", "fc8"]}


def _stage(w, names, threads):
    """One step from an even layer to the next, giving the layer before and after its ReLU (both pooled)."""
    import onnx  # noqa: F401
    import onnxruntime as ort
    from onnx import TensorProto, helper, numpy_helper
    ort.set_default_logger_severity(4)
    nodes, x, spatial = [], "x", names[0] != "fc7"
    for name in names:
        if name.startswith("conv"):
            nodes.append(helper.make_node("Conv", [x, name + ".weight", name + ".bias"], [name], pads=[1] * 4,
                                          kernel_shape=[3, 3]))
        else:
            if spatial:
                nodes.append(helper.make_node("Flatten", [x], ["flat"]))
                x, spatial = "flat", False
            nodes.append(helper.make_node("Gemm", [x, name + ".weight", name + ".bias"], [name], transB=1))
        nodes.append(helper.make_node("Relu", [name], [name + "r"]))
        x, pre = name + "r", name
        if name in POOL_AFTER:
            for a in (x, pre):
                nodes.append(helper.make_node("MaxPool", [a], [a + "p"], kernel_shape=[2, 2], strides=[2, 2]))
            x, pre = x + "p", pre + "p"
    outs = [pre, x]
    graph = helper.make_graph(nodes, "stage", [helper.make_tensor_value_info("x", TensorProto.FLOAT, None)],
                              [helper.make_tensor_value_info(o, TensorProto.FLOAT, None) for o in outs],
                              [numpy_helper.from_array(w[f"{n}.{k}"], f"{n}.{k}") for n in names for k in ("weight", "bias")])
    model = helper.make_model(graph, opset_imports=[helper.make_opsetid("", 13)], ir_version=8)
    opt = ort.SessionOptions()
    opt.intra_op_num_threads = threads
    return ort.InferenceSession(model.SerializeToString(), opt, providers=["CPUExecutionProvider"]), outs


def layers(w, x, both=False, batch=15, threads=4, dropout=None, start=2):
    """Yields (layer, images x nodes, the same before the ReLU if `both`) for the even layers, one layer in memory at a
    time. Layer 16 has no ReLU.
    dropout: a generator, to run the two fully connected layers with VGG's dropout (0.5) left on, as a network does
    in PyTorch unless it is put in evaluation mode (see random_weights). start: the first layer to compute, x being
    then the output of the one before."""
    for l in LAYERS:
        if l < start:
            continue
        if l == 16 and dropout is not None:
            h = np.maximum(x @ w["fc7.weight"].T + w["fc7.bias"], 0)
            h *= 2 * (dropout.random(h.shape, np.float32) < 0.5)
            yield 16, h @ w["fc8.weight"].T + w["fc8.bias"], None
            return
        sess, (pre, post) = _stage(w, STAGES[l], threads)
        nxt, raw = None, None
        for b in range(0, len(x), batch):
            get = [pre] if l == 16 else ([post, pre] if both else [post])
            r = sess.run(get, {"x": x[b:b + batch]})
            if nxt is None:
                nxt = np.empty((len(x), *r[0].shape[1:]), np.float32)
                raw = np.empty_like(nxt) if both and l != 16 else None
            nxt[b:b + batch] = r[0]
            if raw is not None:
                raw[b:b + batch] = r[1]
        if l == 14 and dropout is not None:
            nxt *= 2 * (dropout.random(nxt.shape, np.float32) < 0.5)
        x = nxt
        yield l, nxt.reshape(len(nxt), -1), None if raw is None else raw.reshape(len(nxt), -1)


def read_bitmap(raw):
    """Grey levels of an uncompressed 8-bit bitmap. The bitmaps are the stimuli, the network's input data, and not a
    figure; they are decoded from their bytes because `tools/entry.py check` takes any image reader for a figure."""
    start, header, width, height = (int(np.frombuffer(raw, "<i4", 1, o)[0]) for o in (10, 14, 18, 22))
    bits, compression = int(np.frombuffer(raw, "<u2", 1, 28)[0]), int(np.frombuffer(raw, "<i4", 1, 30)[0])
    assert raw[:2] == b"BM" and bits == 8 and compression == 0 and height > 0
    palette = np.frombuffer(raw, np.uint8, start - 14 - header, 14 + header).reshape(-1, 4)
    assert (palette[:, :3] == palette[:, :1]).all()                       # grey palette
    row = (width + 3) // 4 * 4                                            # rows are padded to four bytes
    rows = np.frombuffer(raw, np.uint8, row * height, start).reshape(height, row)
    return palette[rows[::-1, :width], 0]                                 # stored from the bottom row up


def stimuli(files):
    """The 450 images in the order familiar, unfamiliar, scrambled (Methods, DCNN RDMs), as grey arrays."""
    names = [f"stimuli/{k}{i:03d}.bmp" for k in "fus" for i in range(1, 151)]
    with ThreadPoolExecutor(16) as ex:
        raw = list(ex.map(lambda n: fe.fetch(files[n]["urls"][0]), names))
    return names, [read_bitmap(r) for r in raw]


def to_input(images, how="stretch"):
    out = np.empty((len(images), 3, 224, 224), np.float32)
    for k, im in enumerate(images):
        p = Image.fromarray(im)
        if how == "stretch":
            p = p.resize((224, 224), Image.BILINEAR)
        else:       # the short side to 256, then the central 224 x 224
            s = 256 / min(p.size)
            p = p.resize((round(p.size[0] * s), round(p.size[1] * s)), Image.BILINEAR)
            a, b = (p.size[0] - 224) // 2, (p.size[1] - 224) // 2
            p = p.crop((a, b, a + 224, b + 224))
        out[k] = np.asarray(p, np.float32)[None] - MEAN[:, None, None]
    return out


def n_components(eig, share=0.95):
    """Components, largest first, until they hold over `share` of the variance (scikit-learn's rule)."""
    eig = np.clip(eig, 0, None)
    return int(np.searchsorted(np.cumsum(eig) / eig.sum(), share, side="right") + 1)


def pca_rdm(gram, fit=None):
    """1 - r between the PCA scores of all vectors, from their matrix of inner products (the scores do not need
    the components). fit: the rows the PCA is fitted on (all by default)."""
    n = len(gram)
    fit = np.arange(n) if fit is None else fit
    m = gram[:, fit].mean(1)
    g = gram - m[:, None] - m[None] + gram[np.ix_(fit, fit)].mean()
    val, vec = np.linalg.eigh(g[np.ix_(fit, fit)])
    val, vec = val[::-1], vec[:, ::-1]
    k = n_components(val)
    if k < 2:           # vectors of one number have no correlation: the RDM is undefined
        return np.full((n, n), np.nan), k
    scores = g[:, fit] @ (vec[:, :k] / np.sqrt(val[:k]))
    return 1 - np.corrcoef(scores), k


def compress(rdm):
    """Averages the 150 x 150 blocks to 9 x 9 in the order FN, FI, FD, UN, UI, UD, SN, SI, SD, diagonal zero. rdm rows:
    the 450 images new, then immediate, then delayed."""
    idx = [np.arange(150) + 150 * f + 450 * p for f in range(3) for p in range(3)]
    out = np.array([[rdm[np.ix_(a, b)].mean() for b in idx] for a in idx])
    np.fill_diagonal(out, 0)
    return out


def ranks(x, by_abs=False, threads=4):
    """Rank of each node within its image (0 = largest), and the number of active nodes (nonzero) per image."""
    r = np.empty(x.shape, np.int32)

    def one(k):
        v = np.abs(x[k]) if by_abs else x[k]
        o = np.argsort(-v)      # ties (zeros) keep any order: they are not changed
        r[k, o] = np.arange(len(o), dtype=np.int32)
    with ThreadPoolExecutor(threads) as ex:
        list(ex.map(one, range(len(x))))
    return r, (x != 0).sum(1)


def modify(x, r, active, n_all, model, strength, by="meaning", count="active"):
    """Equation 1 (fatigue) or 2 (sharpening) for one repetition condition, on any subset of the nodes (columns) of x
    with their ranks r. strength: 0.5 (immediate) or 0.05 (delayed). by 'meaning' (O5 a): 90% of the nodes attenuated,
    largest coefficient `strength`; 'symbol' (O5 b): coefficient 0.9, `strength` of the nodes. count (O6): n is the
    'active' (nonzero) nodes of the image or 'all' nodes. Zeros stay zero either way."""
    n = (active if count == "active" else np.full(len(x), n_all))[:, None].astype(np.float32)
    if model == "fatigue":
        coef, part = (strength, 0.9) if by == "meaning" else (0.9, strength)
        bn = np.float32(part) * n
        f = r * (np.float32(coef) / bn)
        f += np.float32(1 - coef)
        return x * np.where(r + 1 <= bn, f, np.float32(1))
    return x * (r + 1 < np.float32(1 - strength) * n)


def model_grams(x, r, active, wanted, chunk=25000):
    """Inner products of the 1350 vectors (450 new, 450 immediate, 450 delayed), about the mean of the new ones, for
    each (model, options) in wanted. The nodes are taken in chunks, which are summed. Option `scaled` (O7d): each node
    is first centred and divided by its standard deviation over the 1350 vectors; constant nodes are left out."""
    mean, n_all = x.mean(0), x.shape[1]
    grams = [np.zeros((1350, 1350)) for _ in wanted]

    def job(c):
        a, b = c, min(c + chunk, n_all)
        xs, rs = x[:, a:b], r[:, a:b].astype(np.float32)
        out = []
        xc = xs - mean[a:b]
        for model, kw in wanted:
            kw = dict(kw)
            scaled = kw.pop("scaled", False)
            p = np.concatenate([xc] + [modify(xs, rs, active, n_all, model, s, **kw) - mean[a:b] for s in (0.5, 0.05)])
            if scaled:
                p -= p.mean(0)
                sd = p.std(0)
                p = p[:, sd > 0] / sd[sd > 0]
            out.append(p @ p.T)
        return out
    with ThreadPoolExecutor(4) as ex, threadpool_limits(1):
        starts = list(range(0, n_all, chunk))
        for b in range(0, len(starts), 4):
            for res in ex.map(job, starts[b:b + 4]):
                for g, q in zip(grams, res):
                    g += q
    return grams


# Readings of the open details (O5 to O8). The first two are the adopted ones.
READINGS = OrderedDict([
    ("main", {}),
    ("O5b coefficient 0.9", dict(by="symbol")),
    ("O6b all nodes", dict(count="all")),
    ("O5b and O6b", dict(by="symbol", count="all")),
    ("O7b PCA on new", {}),
    ("O7d nodes standardised", dict(scaled=True)),
    ("O8 other rank, layer 16", {}),
    ("O8 before ReLU", {}),
])
MODELS = ["fatigue", "sharpening"]
SHOWN = ("main", "O5b coefficient 0.9", "O6b all nodes", "O7d nodes standardised", "O8 other rank, layer 16")
SORTED = np.concatenate([np.arange(0, 150, 5) + 150 * f + 450 * p for f in range(3) for p in range(3)])


def layer_rdms(layer, x, readings, pre=None):
    """{(model, reading): 9 x 9 RDM} for one layer of one network, component counts, the 450 x 450 RDM, and every fifth
    row and column of each 1350 x 1350 RDM named in SHOWN, sorted as in Figure S3 (face type, then presentation)."""
    out, comps, shown = {}, {}, {}

    def one(x, by_abs, names):
        r, active = ranks(x, by_abs)
        wanted, use = [], []
        for m in MODELS:
            for name in names:
                kw = READINGS[name]
                if m == "sharpening" and "by" in kw:
                    continue            # O5 concerns the Fatigue model only
                if (m, kw) not in wanted:
                    wanted.append((m, kw))
                use.append((m, name, wanted.index((m, kw))))
        grams = model_grams(x, r, active, wanted)
        for m, name, g in use:
            d, k = pca_rdm(grams[g], np.arange(450) if name.startswith("O7b") else None)
            out[m, name] = compress(d)
            comps[m, name] = k
            if name in SHOWN:
                shown[m, name] = d[np.ix_(SORTED, SORTED)].astype(np.float32)
        rdm450, k = pca_rdm(grams[0][:450, :450])
        comps.setdefault("450", k)
        return rdm450

    order = [n for n in ("main", "O7b PCA on new", "O7d nodes standardised", "O5b coefficient 0.9", "O6b all nodes", "O5b and O6b") if n in readings]
    first = one(x, layer == 16, order)
    if layer == 16 and "O8 other rank, layer 16" in readings:
        one(x, False, ["O8 other rank, layer 16"])
    if pre is not None:
        one(pre, False, ["O8 before ReLU"])
    return out, comps, first, shown


def network_rdms(w, x, readings=("main",), dropout=None, keep=()):
    """All even layers of one network. Returns {(layer, mode, model, reading): 9 x 9}, component counts, the kept
    450 x 450 RDMs and, for the same layers as the first, the thinned 1350 x 1350 ones. mode: 'plain', and for an untrained network also 'dropout' (layers 14 and 16 with dropout on)."""
    rdms, comps, big, thin = {}, {}, {}, {}
    pre_wanted = "O8 before ReLU" in readings
    l12 = None

    def add(l, mode, a, pre=None):
        o, c, r, t = layer_rdms(l, a, readings, pre)
        thin.update({(l, mode, *k): v for k, v in t.items()})
        rdms.update({(l, mode, *k): v for k, v in o.items()})
        comps.update({(l, mode, k): v for k, v in c.items()})
        if l in keep:
            big[l, mode] = r.astype(np.float32)

    for l, a, pre in layers(w, x, both=pre_wanted):
        if l == 12:
            l12 = a.reshape(len(a), 512, 14, 14)
        add(l, "plain", a, pre)
        del a, pre
    if dropout is not None:
        for l, a, _ in layers(w, l12, dropout=dropout, start=14):
            add(l, "dropout", a)
    return rdms, comps, big, thin


UPPER = np.triu_indices(9, 1)


def similarity(acc, rdm9):
    """Spearman correlation between the 36 decoding accuracies (last axis, order of fe.PAIRS) and the network's."""
    r = stats.rankdata(acc, axis=-1)
    r = r - r.mean(-1, keepdims=True)
    q = stats.rankdata(rdm9[UPPER])
    q = q - q.mean()
    return (r @ q) / np.sqrt((r ** 2).sum(-1) * (q ** 2).sum())
