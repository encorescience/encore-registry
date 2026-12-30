"""Layer activations of the two ImageNet-trained networks of Taylor et al. (2025), Supplement G: ResNet-50 1.5
(torchvision's IMAGENET1K_V2 weights) and CORnet-Z (the weights at the address the supplement gives). The four networks the
authors trained on letters are not public outside their GIN repository's RDMs, which refused access in the first two author runs
(authors_repo.py reads them for the fourth notebook when the server answers).

As in Supplement G: each letter at the centre of a 224 x 224 image, equal colour channels, normalised with the ImageNet mean
and standard deviation (a letter taller than the image is cut at both ends, as centred drawing would do); activations of the 16 residual blocks and of V1, V2, V4 and IT; 1 minus Pearson correlation. The
layers are written out here from the published architectures. The files are read into memory and checked against the hash that
their names carry.
"""
import hashlib
import io
import pickle

import numpy as np
import requests

RESNET = "https://download.pytorch.org/models/resnet50-11ad3fa6.pth"
CORNET = "https://s3.amazonaws.com/cornet-models/cornet_z-5c427c9c.pth"
I, J = np.array([(i, j) for i in range(30) for j in range(i)]).T


class _Stub:
    """Stands for every object of the file that is not a tensor; it does nothing."""
    def __init__(self, *a, **k): pass
    def __setstate__(self, s): pass
    def __setitem__(self, k, v): pass


class _Reader(pickle.Unpickler):
    """Reads the tensors of PyTorch's format from before version 1.6 and calls no code that the file names."""
    def find_class(self, module, name):
        if (module, name) == ("collections", "OrderedDict"):
            return dict
        if (module, name) == ("torch._utils", "_rebuild_tensor_v2"):
            return lambda storage, offset, size, stride, *a: (storage, offset, tuple(size))
        return {"FloatStorage": "<f4", "LongStorage": "<i8"}.get(name, _Stub) if module == "torch" else _Stub

    def persistent_load(self, pid):
        return pid[2], pid[1]                                       # key and type of the storage


def _old_format(data):
    import torch
    f = io.BytesIO(data)
    for _ in range(3):                                              # magic number, protocol, system
        _Reader(f).load()
    d, keys = _Reader(f).load(), _Reader(f).load()
    d = d.get("state_dict", d)
    kind = {v[0][0]: v[0][1] for v in d.values()}
    store = {}
    for k in keys:
        n = int(np.frombuffer(f.read(8), "<i8")[0])
        t = np.dtype(kind.get(k, "<f4"))                            # a storage no weight uses is skipped as 32-bit floats
        store[k] = np.frombuffer(f.read(n * t.itemsize), t)
    return {k: torch.from_numpy(store[s[0]][o:o + int(np.prod(z))].reshape(z).copy()) for k, (s, o, z) in d.items()}


def weights(url):
    import torch
    r = requests.get(url, timeout=300)
    r.raise_for_status()
    assert hashlib.sha256(r.content).hexdigest().startswith(url.split("-")[-1][:8])
    if r.content[:2] == b"PK":
        d = torch.load(io.BytesIO(r.content), map_location="cpu", weights_only=True)
    else:
        d = _old_format(r.content)
    return {k.removeprefix("module."): v for k, v in d.get("state_dict", d).items()}


def images(letters):
    import torch
    x = np.zeros((len(letters), 224, 224), "f4")
    for k, a in enumerate(letters):
        c = max(a.shape[0] - 224, 0)                                # j is 234 pixels tall at font size 250: its ends are cut
        a = a[c // 2:a.shape[0] - (c - c // 2)]
        y0, x0 = (224 - a.shape[0]) // 2, (224 - a.shape[1]) // 2
        x[k, y0:y0 + a.shape[0], x0:x0 + a.shape[1]] = a
    x = torch.from_numpy(x)[:, None].repeat(1, 3, 1, 1)
    mean, sd = torch.tensor([0.485, 0.456, 0.406]), torch.tensor([0.229, 0.224, 0.225])
    return (x - mean[:, None, None]) / sd[:, None, None]


def resnet50(w, x):
    import torch.nn.functional as F
    bn = lambda y, n: F.batch_norm(y, w[n + ".running_mean"], w[n + ".running_var"], w[n + ".weight"], w[n + ".bias"])
    y = F.max_pool2d(F.relu(bn(F.conv2d(x, w["conv1.weight"], stride=2, padding=3), "bn1")), 3, 2, 1)
    out = {}
    for layer, blocks in enumerate((3, 4, 6, 3), 1):
        for b in range(blocks):
            n, s = f"layer{layer}.{b}.", 2 if layer > 1 and b == 0 else 1
            z = F.relu(bn(F.conv2d(y, w[n + "conv1.weight"]), n + "bn1"))
            z = F.relu(bn(F.conv2d(z, w[n + "conv2.weight"], stride=s, padding=1), n + "bn2"))   # version 1.5: stride here
            z = bn(F.conv2d(z, w[n + "conv3.weight"]), n + "bn3")
            if b == 0:
                y = bn(F.conv2d(y, w[n + "downsample.0.weight"], stride=s), n + "downsample.1")
            y = F.relu(y + z)
            out[f"{layer}.{b}"] = y
    out["fc"] = F.linear(y.mean((2, 3)), w["fc.weight"], w["fc.bias"])
    return out


def cornet_z(w, x):
    import torch.nn.functional as F
    out = {}
    for area, k, s in (("V1", 7, 2), ("V2", 3, 1), ("V4", 3, 1), ("IT", 3, 1)):
        x = F.max_pool2d(F.relu(F.conv2d(x, w[area + ".conv.weight"], w[area + ".conv.bias"], stride=s, padding=k // 2)), 3, 2, 1)
        out[area] = x
    return out


def layer_rdms(letters):
    """{network: {layer: 435 correlation distances}}"""
    import torch
    torch.set_num_threads(1)
    out = {}
    with torch.no_grad():
        x = images(letters)
        for name, url, net in (("ResNet-50", RESNET, resnet50), ("CORnet-Z", CORNET, cornet_z)):
            acts = net(weights(url), x)
            acts.pop("fc", None)
            out[name] = {k: 1 - np.corrcoef(v.reshape(30, -1).numpy().astype("f8"))[I, J] for k, v in acts.items()}
    return out
