"""Loading, ground truth, valve-event network and functional indices for Wajdan et al. (2025),
"Deep neural network valve detection for accelerometer based cardiac monitoring", tested on
PhysioNet cardiac-accel-canine-porcine 1.0.0 (doi:10.13026/5xmr-zd88), read from
https://physionet.org/files/cardiac-accel-canine-porcine/1.0.0/.

Where each parameter comes from is said where it is set:
- [claim] the claim's criterion in claims/wajdan-2025.yaml;
- [paper] a passage of the paper, quoted or cited;
- [ref8] the code of the paper's reference 8, the "previously developed deep learning model"
  (Methods, Automatic detection of valve events), which the dataset's page links:
  github.com/TheInterventionCentre/aortic-valve-event-detection at commit
  1b2db42e6607bdb5894d139d4efd57ccf1c6e657. This paper links no code; using reference 8's
  code for what the Methods leave open is an assumption (the Methods say "The model
  architecture remained identical for both aortic and mitral valve event detection");
- [assumption] a choice the paper leaves open, with the reason;
- [standard] a standard choice for a detail that cannot change a result.
"""
import hashlib
import io
import json
import os
from concurrent.futures import ThreadPoolExecutor

# Training gave different numbers on different processors (verifier, round 2): PyTorch and MKL
# choose their vector code by the processor. These pin it to AVX2 for every process that
# imports this module before torch, which the training workers do [standard: cannot change a
# result's meaning, only its last bits; the notebook prints the settings].
os.environ.setdefault("ATEN_CPU_CAPABILITY", "avx2")
os.environ.setdefault("MKL_CBWR", "AVX2,STRICT")
os.environ.setdefault("ONEDNN_MAX_CPU_ISA", "AVX2")

import fsspec
import numpy as np

SLUG = "cardiac-accel-canine-porcine"
VERSION = "1.0.0"
BASE = f"https://physionet.org/files/{SLUG}/{VERSION}/"
SUMS_SHA256 = "db75455c7d54bdf34100adeb47adaa59c32955fce6e8fe1b006be56ba7dfa01c"  # target list
FS = 500.0  # every file says sample_rate 500 (checked in the notebook)
MS = 1000.0 / FS


def read_bytes(path, tries=6):
    """One file of the version, whole; transient server errors are retried with a growing wait."""
    import time
    for k in range(tries):
        try:
            with fsspec.open(BASE + path, "rb", block_size=2**20) as fh:
                return fh.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def http_get(url, tries=6):
    """GET with retries of transient errors (reference 8's files, the project page)."""
    import time
    import requests
    for k in range(tries):
        try:
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            return r
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(5 * (k + 1))


def file_list():
    """Every file of the version, with its SHA-256, from SHA256SUMS.txt (checked against the
    SHA-256 the registry's target list gives for it)."""
    b = read_bytes("SHA256SUMS.txt")
    assert hashlib.sha256(b).hexdigest() == SUMS_SHA256, "SHA256SUMS.txt differs"
    out = {}
    for line in b.decode().splitlines():
        if line.strip():
            h, p = line.split(maxsplit=1)
            out[p.strip()] = h
    return out


def read_record(path, sha):
    """Read one JSON recording whole, check its SHA-256, return arrays as float64."""
    b = read_bytes(path)
    ok = hashlib.sha256(b).hexdigest() == sha
    d = json.loads(b)
    rec = {k: v for k, v in d.items() if not isinstance(v, list)}
    for k in ("acc_x", "acc_y", "acc_z", "lvp", "ecg"):
        if k in d:
            rec[k] = np.asarray(d[k], dtype=float)
    rec["path"] = path
    rec["sha_ok"] = ok
    p = path.split("/")
    rec["series"], rec["animal"], rec["folder"] = p[1], p[2], p[3] if len(p) > 4 else ""
    return rec


def load_all(workers=8):
    sums = file_list()
    paths = sorted(p for p in sums if p.endswith(".json"))
    with ThreadPoolExecutor(workers) as ex:
        recs = list(ex.map(lambda p: read_record(p, sums[p]), paths))
    return recs, sums


# ----------------------------------------------------------------------------------------------
# Ground truth
# ----------------------------------------------------------------------------------------------
def dpdt(lvp):
    """dP/dt in mmHg/s by first difference, no smoothing [claim, fig5 reading (4)]."""
    d = np.diff(lvp) * FS
    return np.append(d, d[-1])


def aortic_events(lvp, min_dist_ms=250, rel_height=0.4):
    """AVO = dP/dt max, AVC = dP/dt min of each beat [paper, Methods, Determination of ground
    truth: "maximum and minimum points of the rate of change of LV pressure"].
    Beats are found as peaks of dP/dt above rel_height of its 99.5th percentile, at least
    min_dist_ms apart; AVC is the dP/dt minimum between consecutive AVOs [standard; checked
    against reference 8's labels in the notebook]."""
    from scipy.signal import find_peaks
    d = dpdt(lvp)
    dist = int(min_dist_ms / MS)
    hi = np.percentile(d, 99.5)
    avo, _ = find_peaks(d, height=rel_height * hi, distance=dist)
    # AVC: the dP/dt minimum between this AVO and the next one
    avc = []
    for i, a in enumerate(avo):
        nxt = avo[i + 1] if i + 1 < len(avo) else len(d)
        avc.append(a + int(np.argmin(d[a:nxt])) if nxt - a > 2 else -1)
    avc = np.array(avc)
    keep = avc > 0
    return avo, avc, keep


def _first_cross(x, start, stop, level, up=True):
    """First index in [start, stop) where x crosses level going up (or down)."""
    seg = x[start:stop]
    if up:
        idx = np.where((seg[:-1] < level) & (seg[1:] >= level))[0]
    else:
        idx = np.where((seg[:-1] > level) & (seg[1:] <= level))[0]
    return start + idx[0] + 1 if len(idx) else None


def _last_cross(x, start, stop, level, up=True):
    seg = x[start:stop]
    if up:
        idx = np.where((seg[:-1] < level) & (seg[1:] >= level))[0]
    else:
        idx = np.where((seg[:-1] > level) & (seg[1:] <= level))[0]
    return start + idx[-1] + 1 if len(idx) else None


def micor(lvp, avo, avc, levels="a", diagonal="a", distance="raw", mvo_ref="a"):
    """MICOR end-diastole (MVC) and MVO from LVP [paper, Figure 4 legend; claim
    fig5-micor-validation, readings (1) to (6)].

    Cycle k runs from the upstroke of beat k to the upstroke of beat k+1 (AVO to AVO).
    levels: 'a' the 25% levels of each cycle's own range (peak and minimum of the cycle);
            'b' lower level from the first cycle, upper level from the next one.
    diagonal: 'a' from the lower-level crossing on the upstroke of beat k to the upper-level
              crossing on the upstroke of beat k+1 [claim, reading (2a)];
              'b' from the lower to the upper crossing on the same upstroke (k+1)
              [claim, reading (2b)];
              'c' from the lower-level down-crossing in the relaxation of beat k to the
              upper-level crossing on the upstroke of beat k+1 [assumption: a third reading
              of "connecting the bottom quadrant of the first beat's LVP trace to the top
              quadrant of the subsequent beat's trace", added in the notebook as a variant].
    distance: 'raw' perpendicular distance in ms and mmHg; 'scaled' with both axes scaled to
              the window between the two ends [claim, reading (3)].
    The point furthest below the diagonal is MVC: the diastolic trace lies below the chord
    [assumption: the furthest point on the diastolic side; an unsigned distance would pick
    the systolic peak in reading (2a)].
    mvo_ref: 'a' MVO is the first point after AVC of beat k where LVP falls to the pressure of
             the MVC that starts beat k; 'b' to that of the next MVC (beat k+1) [claim (6)].
    Returns arrays mvc (index of MVC before beat k+1's AVO) and mvo (after beat k's AVC),
    aligned so that mvc[k] precedes avo[k+1] and mvo[k] follows avc[k]; -1 where not found.
    """
    n = len(avo)
    mvc = -np.ones(n, int)  # mvc[k+1] = end-diastole before avo[k+1]; mvc[0] from the start
    for k in range(n - 1):
        a0, a1 = avo[k], avo[k + 1]
        a2 = avo[k + 2] if k + 2 < n else len(lvp)
        c0 = lvp[a0:a1]
        c1 = lvp[a1:a2]
        if levels == "a":
            lo_k = c0.min() + 0.25 * (c0.max() - c0.min())
            hi_k = c0.max() - 0.25 * (c0.max() - c0.min())
            lo_n = c1.min() + 0.25 * (c1.max() - c1.min())
            hi_n = c1.max() - 0.25 * (c1.max() - c1.min())
        else:
            lo_k = lo_n = c0.min() + 0.25 * (c0.max() - c0.min())
            hi_k = hi_n = c1.max() - 0.25 * (c1.max() - c1.min())
        # upstroke of beat k+1: search backwards from its AVO / forwards to its peak
        pk1 = a1 + int(np.argmax(c1[: max(1, int(150 / MS))]))
        start_up1 = a1 - int(250 / MS)
        up_hi = _first_cross(lvp, max(start_up1, a0), pk1 + 1, hi_n, up=True)
        if up_hi is None:
            continue
        if diagonal == "a":
            start_up0 = a0 - int(250 / MS)
            s = _last_cross(lvp, max(start_up0, 0), a0 + int(100 / MS), lo_k, up=True)
        elif diagonal == "b":
            s = _last_cross(lvp, max(start_up1, a0), up_hi, lo_n, up=True)
        else:
            pk0 = a0 + int(np.argmax(c0))
            s = _first_cross(lvp, pk0, a1, lo_k, up=False)
        e = up_hi
        if s is None or e - s < 3:
            continue
        t = np.arange(s, e + 1) * MS
        p = lvp[s:e + 1]
        if distance == "scaled":
            tt = (t - t[0]) / (t[-1] - t[0])
            pp = (p - p.min()) / (p.max() - p.min() + 1e-9)
        else:
            tt, pp = t - t[0], p
        x0, y0, x1, y1 = tt[0], pp[0], tt[-1], pp[-1]
        # signed distance, positive below the chord
        dist = ((x1 - x0) * (y0 - pp) - (x0 - tt) * (y1 - y0)) / np.hypot(x1 - x0, y1 - y0)
        j = int(np.argmax(dist))
        if dist[j] <= 0:
            continue
        mvc[k + 1] = s + j
    mvo = -np.ones(n, int)
    for k in range(n):
        if avc[k] < 0:
            continue
        if mvo_ref == "a":
            ref = mvc[k]
        else:
            ref = mvc[k + 1] if k + 1 < n else -1
        if ref < 0:
            continue
        stop = avo[k + 1] if k + 1 < n else len(lvp)
        level = lvp[ref]
        idx = np.where(lvp[avc[k]:stop] <= level)[0]
        if len(idx):
            mvo[k] = avc[k] + idx[0]
    return mvc, mvo


def ground_truth(lvp, **readings):
    """All four events, as sorted sample indices, for one recording."""
    avo, avc, keep = aortic_events(lvp)
    mvc, mvo = micor(lvp, avo, np.where(keep, avc, -1), **readings)
    return dict(AVO=avo, AVC=avc[keep], MVC=mvc[mvc >= 0], MVO=mvo[mvo >= 0],
                beats=dict(avo=avo, avc=avc, mvc=mvc, mvo=mvo))


# ----------------------------------------------------------------------------------------------
# Network [ref8: network_zoo/multihead_rnn_v3_1d.py, unet_encoder_1d.py,
# multihead_attention_encoder.py; config/config_default_m_json.yaml with the settings of
# train_cross_validation_with_different_seeds.py: k = 1, maxpool, batchNorm, lr 1e-3]
# ----------------------------------------------------------------------------------------------
import math

import torch
from torch import nn

ENC_CHS = (32, 64, 64, 128)  # [ref8] enc_chs at k = 1 [paper: "scaling factor k = 1"]
RNN_HIDDEN = 128             # [ref8]
HEADS = 8                    # [ref8] transformer_num_heads
DX = 8                       # patch stride in samples: 16 ms [paper: "16 ms stride"]
FOV = 68                     # receptive field in samples: 136 ms [paper: "136 ms receptive field"]


class Block(nn.Module):
    def __init__(self, cin, cout):
        super().__init__()
        self.seq = nn.Sequential(
            nn.Conv1d(cin, cout, 3, bias=False), nn.BatchNorm1d(cout), nn.LeakyReLU(inplace=True),
            nn.Conv1d(cout, cout, 3, bias=False), nn.BatchNorm1d(cout), nn.LeakyReLU(inplace=True))
        self.res = nn.Conv1d(cin, cout, 1)

    def forward(self, x):
        return self.seq(x) + self.res(x[:, :, 2:-2])


class Head(nn.Module):
    def __init__(self, cin, inter, nout):
        super().__init__()
        self.h = nn.Sequential(nn.Conv1d(cin, inter, 1), nn.LeakyReLU(inplace=True),
                               nn.Dropout(0.5), nn.Conv1d(inter, nout, 1))

    def forward(self, x):
        return self.h(x)


class ValveNet(nn.Module):
    """CNN encoder (136 ms windows, 16 ms stride), bidirectional GRU, multi-head
    self-attention with sinusoidal positional encoding; three output heads (CNN, RNN,
    attention), each giving per window a confidence and a location for each event and the
    species (auxiliary task) [paper, Methods; ref8]. Outputs pass through a sigmoid."""

    def __init__(self, n_events=2):
        super().__init__()
        chs = (1,) + ENC_CHS
        self.blocks = nn.ModuleList([Block(chs[i], chs[i + 1]) for i in range(len(ENC_CHS))])
        self.pool = nn.MaxPool1d(2, 2)
        nout = 2 * n_events + 1
        c = ENC_CHS[-1]
        self.out_cnn = Head(c, c, nout)
        self.rnn_init = nn.Parameter(torch.rand(2, 1, RNN_HIDDEN) * 2 - 1)  # uniform [paper]
        self.rnn = nn.GRU(c, RNN_HIDDEN, 1, bidirectional=True)
        self.out_rnn = Head(2 * RNN_HIDDEN, c, nout)
        pe = torch.zeros(4000, 2 * RNN_HIDDEN)
        pos = torch.arange(0, 4000).float().unsqueeze(1)
        div = torch.exp(torch.arange(0, 2 * RNN_HIDDEN, 2).float() * (-math.log(10000.0) / (2 * RNN_HIDDEN)))
        pe[:, 0::2] = torch.sin(pos * div)
        pe[:, 1::2] = torch.cos(pos * div)
        self.register_buffer("pe", pe.unsqueeze(1))
        self.att = nn.MultiheadAttention(2 * RNN_HIDDEN, HEADS)
        self.att_drop = nn.Dropout(0.5)
        self.out_att = Head(2 * RNN_HIDDEN, c, nout)
        self.n_events = n_events
        for m in self.modules():  # [paper: He for convolutions, Xavier for attention]
            if isinstance(m, nn.Conv1d):
                nn.init.kaiming_normal_(m.weight, nonlinearity="leaky_relu")
        nn.init.xavier_uniform_(self.att.in_proj_weight)
        nn.init.xavier_uniform_(self.att.out_proj.weight)

    def forward(self, x):  # x: (batch, samples)
        y = x.unsqueeze(1)
        for i, b in enumerate(self.blocks):
            y = b(y)
            if i < len(self.blocks) - 1:
                y = self.pool(y)
        cnn = self.out_cnn(y)
        h0 = self.rnn_init.repeat(1, y.shape[0], 1)
        r, _ = self.rnn(y.permute(2, 0, 1), h0)
        rnn = self.out_rnn(r.permute(1, 2, 0))
        a = r + self.pe[: r.shape[0]]
        z, _ = self.att(a, a, a)
        z = a + self.att_drop(z)
        att = self.out_att(z.permute(1, 2, 0))
        return {"cnn": torch.sigmoid(cnn), "rnn": torch.sigmoid(rnn), "att": torch.sigmoid(att)}


def n_windows(n):
    """Number of output windows for an input of n samples (valid convolutions)."""
    for i in range(len(ENC_CHS)):
        n = n - 4
        if i < len(ENC_CHS) - 1:
            n = n // 2
    return n


def valid_length(n):
    """Largest length <= n for which every pooling step divides evenly [ref8 validNetworkConfig]."""
    while True:
        m, ok = n, True
        for i in range(len(ENC_CHS)):
            m -= 4
            if i < len(ENC_CHS) - 1:
                if m % 2:
                    ok = False
                m //= 2
        if ok and m > 0:
            return n
        n -= 1


def patch_targets(events, n_samples):
    """Per window ii, covering samples [ii*DX, ii*DX+FOV): confidence 1 when exactly one event
    lies inside and its location as a fraction of the window [ref8 dataset_json.py]; two
    events in one window (not possible at 136 ms for one event type) give confidence 0."""
    nw = n_windows(n_samples)
    conf = np.zeros(nw, np.float32)
    loc = np.zeros(nw, np.float32)
    for ii in range(nw):
        lo, hi = ii * DX, ii * DX + FOV
        inside = events[(events > lo) & (events < hi)]
        if len(inside) == 1:
            conf[ii] = 1
            loc[ii] = (inside[0] - lo) / FOV
    return conf, loc


def acc_magnitude(rec):
    """[paper: acceleration_magnitude = sqrt(ax^2 + ay^2 + az^2)]"""
    return np.sqrt(rec["acc_x"] ** 2 + rec["acc_y"] ** 2 + rec["acc_z"] ** 2)


def make_sample(mag, events, species, rng, seg_samples=1500, augment=True):
    """A random 3 s segment [paper: "randomly sampling 3 s input segments"], time-warped by a
    factor in 0.8 to 1.2 and magnitude-scaled by a gain in 0.8 to 1.2 [paper; ref8
    augmentation.py: the warp rescales the sample interval and the signal is re-interpolated
    to 2 ms]."""
    if augment:
        w = rng.uniform(0.8, 1.2)
        n = len(mag)
        new_t = np.arange(0, (n - 1) * w, 1.0)
        mag = np.interp(new_t, np.arange(n) * w, mag)
        events = [e * w for e in events]
        mag = mag * rng.uniform(0.8, 1.2)
    n = len(mag)
    start = int(rng.integers(0, max(1, n - seg_samples - 1)))
    x = mag[start:start + seg_samples]
    if len(x) < seg_samples:
        x = np.pad(x, (0, seg_samples - len(x)))
    tg = []
    for ev in events:
        e = np.asarray(ev, float) - start
        tg.append(patch_targets(e[(e > 0) & (e < seg_samples)], seg_samples))
    return x.astype(np.float32), tg, float(species == "dog")


def loss_fn(out, targets, species):
    """[ref8 config]: per head, 0.1 * BCE of confidence + 1.0 * L1 of location weighted by
    the target confidence, for each event; 0.05 * BCE of species on the RNN and attention
    heads."""
    total = 0.0
    bce = nn.functional.binary_cross_entropy
    for head in ("cnn", "rnn", "att"):
        o = out[head]
        for j, (conf, loc) in enumerate(targets):
            total = total + 0.1 * bce(o[:, 2 * j], conf)
            total = total + (torch.abs(o[:, 2 * j + 1] - loc) * conf).mean()
        if head != "cnn":
            sp = species[:, None].expand_as(o[:, -1])
            total = total + 0.05 * bce(o[:, -1], sp)
    return total


def batches(items, rng, batch=32, augment=True):
    """items: list of (mag, [event arrays], species). One sample per recording per epoch
    [ref8: the dataset has one item per file]."""
    order = rng.permutation(len(items))
    for i in range(0, len(order), batch):
        xs, tgs, sps = [], [], []
        for k in order[i:i + batch]:
            x, tg, sp = make_sample(*items[k], rng=rng, augment=augment)
            xs.append(x); tgs.append(tg); sps.append(sp)
        X = torch.from_numpy(np.stack(xs))
        T = [(torch.from_numpy(np.stack([t[j][0] for t in tgs])),
              torch.from_numpy(np.stack([t[j][1] for t in tgs]))) for j in range(len(tgs[0]))]
        yield X, T, torch.tensor(sps, dtype=torch.float32)


def train_net(train_items, val_items, seed, n_events=2, epochs=250, patience=None, log=None):
    """AdamW, lr 1e-3, weight decay 1e-4, batch 32 [paper]; keep the weights with the lowest
    validation loss [paper: "Early stopping was performed based on validation loss"; ref8
    trains 250 epochs and keeps the best]. The validation loss is computed on fixed 3 s
    segments without augmentation, drawn once with the seed."""
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    net = ValveNet(n_events)
    opt = torch.optim.AdamW(net.parameters(), lr=1e-3, weight_decay=1e-4)
    vrng = np.random.default_rng(seed + 1)
    val_b = list(batches(val_items, vrng, batch=64, augment=False))
    best, best_state, best_ep, since = np.inf, None, -1, 0
    for ep in range(epochs):
        net.train()
        for X, T, S in batches(train_items, rng):
            opt.zero_grad()
            loss = loss_fn(net(X), T, S)
            loss.backward()
            opt.step()
        net.eval()
        with torch.no_grad():
            vl = float(np.mean([loss_fn(net(X), T, S).item() for X, T, S in val_b]))
        if vl < best:
            best, best_ep, since = vl, ep, 0
            best_state = {k: v.detach().clone() for k, v in net.state_dict().items()}
        else:
            since += 1
        if log is not None:
            log.append((ep, vl))
        if patience is not None and since >= patience:
            break
    net.load_state_dict(best_state)
    net.eval()
    return net, best_ep


# ----------------------------------------------------------------------------------------------
# Post-processing and scoring [paper, Methods, Automatic detection, paragraph 3; ref8
# post_processing/post_processing_v2.py and utils.py]
# ----------------------------------------------------------------------------------------------
from scipy.signal.windows import tukey

DENSITY_WIN = 29      # samples, 58 ms [paper: "60 ms moving average"; ref8 trigDensityWinSize 29]
ACCEPT = 0.4          # [paper: "score < 0.4" excluded]
MERGE_MS = 300        # [paper: "within 300 ms ... keeping only the highest-scoring"]
DETECT_MS = 40        # [paper: correct "within 40 ms of the true event"]
BORDER_MS = 300       # [ref8 uncertainBorderWidth: events within 300 ms of either end not scored]
TEST_MS = 15000       # [ref8 test config seq_length_in_ms 15000: first 15 s of each recording]


def predict(net, mag):
    """Per-window outputs of the attention head for a whole test sequence [ref8 output_head
    'att']; locations clipped to 0 to 1."""
    n = valid_length(len(mag))
    with torch.no_grad():
        o = net(torch.from_numpy(mag[:n].astype(np.float32))[None])["att"][0].numpy()
    return o, n


def _density(pixels, confs, nx):
    w = tukey(DENSITY_WIN, 0.8)
    w = w / w.sum()
    dens, _ = np.histogram(pixels, bins=nx, range=(0, nx - 1), weights=2 * (np.asarray(confs) - 0.5))
    return np.convolve(dens, w, mode="same")


def _regions(dens):
    """Centre of mass and score of each run of non-zero density [ref8
    calculate_confidence_from_prediction_density]."""
    nz = np.nonzero(dens > 1e-12)[0]
    out = []
    if len(nz) == 0:
        return np.array([]), np.array([])
    splits = np.where(np.diff(nz) > 1)[0] + 1
    for run in np.split(nz, splits):
        c = dens[run]
        area = c.sum()
        com = (run * c).sum() / area
        std = (c * (run - com) ** 2).sum() / area
        out.append((int(com), area / max(np.sqrt(std + 0.1), 3)))
    a = np.array(out)
    return a[:, 0], a[:, 1]


def _merge_close(px, sc, lim):
    """Detections closer than lim keep only the highest score [ref8 remove_close_predictions]."""
    if len(px) == 0:
        return px, sc
    order = np.argsort(px)
    px, sc = px[order], sc[order]
    keep_px, keep_sc = [], []
    group = [0]
    for i in range(1, len(px) + 1):
        if i < len(px) and px[i] - px[i - 1] < lim:
            group.append(i)
            continue
        j = group[int(np.argmax(sc[group]))]
        keep_px.append(px[j]); keep_sc.append(sc[j])
        group = [i]
    return np.array(keep_px), np.array(keep_sc)


def detect(out, n_events):
    """Event times (samples) for each event channel."""
    nx = out.shape[1] * DX + FOV
    res = []
    for j in range(n_events):
        conf = out[2 * j]
        loc = np.clip(out[2 * j + 1], 0, 1)
        sel = conf > 0.5
        px = (np.arange(len(conf)) * DX + loc * FOV)[sel]
        dens = _density(px, conf[sel], nx)
        cpx, csc = _regions(dens)
        keep = csc > ACCEPT
        p, s = _merge_close(cpx[keep], csc[keep], MERGE_MS / MS)
        res.append(p)
    return res


def score(det, lab, n):
    """Scoring of one event type in one sequence of n samples [ref8 getErrors]: labels within
    BORDER_MS of either end are not scored. Matching readings [claim detection-pooled (1)]:
    'nearest' (ref8 and reading b): a label is detected when its nearest detection is within
    40 ms; 'one2one' (reading a): each label takes the nearest unused detection within 40 ms.
    A false detection is a detection whose nearest label is more than 40 ms away (reading a
    of table1 (1)); 'extra' adds detections within 40 ms of a label that another detection
    already matched (reading b)."""
    lab = np.asarray(lab, float)
    det = np.asarray(det, float)
    inb = (lab * MS > BORDER_MS) & (lab * MS < n * MS - BORDER_MS)
    lab_s = lab[inb]
    r = dict(n=len(lab_s))
    if len(det) == 0:
        r.update(found=0, err=[], found121=0, err121=[], false=0, false_extra=0)
        return r
    d = np.array([det[np.argmin(np.abs(det - l))] - l for l in lab_s]) * MS
    ok = np.abs(d) < DETECT_MS
    r["found"], r["err"] = int(ok.sum()), list(d[ok])
    used = set()
    e121 = []
    for l in lab_s:
        cand = [(abs(x - l), i) for i, x in enumerate(det) if i not in used and abs(x - l) * MS < DETECT_MS]
        if cand:
            _, i = min(cand)
            used.add(i)
            e121.append((det[i] - l) * MS)
    r["found121"], r["err121"] = len(e121), e121
    detb = det[(det * MS > BORDER_MS) & (det * MS < n * MS - BORDER_MS)]
    if len(lab) == 0:
        r["false"] = r["false_extra"] = len(detb)
        return r
    far = np.array([np.min(np.abs(lab - x)) * MS > DETECT_MS for x in detb])
    r["false"] = int(far.sum())
    # extra: detections near a label that are not the one matched one-to-one
    used_pos = set(det[i] for i in used)
    r["false_extra"] = int(far.sum() + sum(1 for x in detb if not np.min(np.abs(lab - x)) * MS > DETECT_MS and x not in used_pos))
    return r


# ----------------------------------------------------------------------------------------------
# Beats, estimated LVP, displacement and indices
# ----------------------------------------------------------------------------------------------
PHASE_PTS = 100  # points per phase in the normalised reference [standard: the reference is
                 # resampled to every beat, so this only sets the interpolation grid]


def beats_from_events(mvc, avo, avc, mvo):
    """Beats from one MVC to the next, holding exactly one AVO, AVC and MVO in that order
    [paper: "MVC events were used to segment the signal into heartbeats"; "Only those beats
    where all four events were detected ... were used"]. Returns rows (mvc, avo, avc, mvo,
    next_mvc) in samples."""
    mvc = np.sort(np.asarray(mvc).astype(int))
    out = []
    for a, b in zip(mvc[:-1], mvc[1:]):
        sel = [np.asarray(x)[(np.asarray(x) > a) & (np.asarray(x) < b)] for x in (avo, avc, mvo)]
        if all(len(s) == 1 for s in sel):
            o, c, m = (int(s[0]) for s in sel)
            if a < o < c < m < b:
                out.append((int(a), o, c, m, int(b)))
    return np.array(out, int).reshape(-1, 5)


def phase_normalise(x, beat):
    """x over one beat resampled to PHASE_PTS points per phase (four phases)."""
    segs = []
    for i in range(4):
        s, e = beat[i], beat[i + 1]
        t = np.linspace(s, e, PHASE_PTS, endpoint=False)
        segs.append(np.interp(t, np.arange(len(x)), x))
    return np.concatenate(segs)


def reference_trace(beat_traces, norm="peak"):
    """Average of phase-normalised baseline beats, each with its amplitude normalised to 1
    [paper, Estimating left ventricle pressure trace]. norm 'peak' divides by the beat's
    peak; 'minmax' maps minimum to 0 and peak to 1 [claim fig8 reading (2)]."""
    rows = []
    for tr in beat_traces:
        if norm == "peak":
            rows.append(tr / tr.max())
        else:
            rows.append((tr - tr.min()) / (tr.max() - tr.min()))
    return np.mean(rows, axis=0)


def estimate_beat(ref, beat, peak):
    """The reference scaled to the beat's measured peak and its four phases stretched to the
    beat's events (linear interpolation [claim, standard]). Returns the estimate on the
    samples beat[0] .. beat[4]-1."""
    n = beat[4] - beat[0]
    knots_t = []
    knots_v = []
    for i in range(4):
        t = np.linspace(beat[i], beat[i + 1], PHASE_PTS, endpoint=False) - beat[0]
        knots_t.append(t)
        knots_v.append(ref[i * PHASE_PTS:(i + 1) * PHASE_PTS])
    t = np.concatenate(knots_t)
    v = np.concatenate(knots_v)
    t = np.append(t, n)
    v = np.append(v, ref[0])
    return np.interp(np.arange(n), t, v) * peak


def displacement(acc_g, beat):
    """Velocity (m/s) and displacement (mm) over one beat from MVC to the next MVC [paper,
    Peak early systolic velocity and Post-systolic displacement]: beat mean of acceleration
    subtracted, trapezoidal integration, beat mean of velocity subtracted, integrated again,
    displacement zero at MVC. Acceleration in g times 9.81 [claim fig9]."""
    a = acc_g[beat[0]:beat[4]] * 9.81
    a = a - a.mean()
    dt = 1 / FS
    v = np.concatenate([[0], np.cumsum((a[1:] + a[:-1]) / 2 * dt)])
    v = v - v.mean()
    d = np.concatenate([[0], np.cumsum((v[1:] + v[:-1]) / 2 * dt)])
    return v, d * 1000.0


def loop_area(disp, pres):
    """Area of the closed pressure-displacement loop by the shoelace formula [claim, standard]."""
    x, y = np.append(disp, disp[0]), np.append(pres, pres[0])
    return 0.5 * abs(np.sum(x[:-1] * y[1:] - x[1:] * y[:-1]))


def indices(acc_y_g, beat, pres_est, sign=1.0, vsign=None):
    """Vpeak (m/s), PSD (mm), PDLA (mmHg mm) and Eff for one beat [paper, Methods;
    claim fig10]. sign flips y so that systolic displacement increases [paper, PSD: "defined
    positive and negative sensor-directions so that normal systolic circumferential displacement
    had increasing values"]; the flip is of the sensor direction, so it applies to the velocity
    (Vpeak) as well, unless vsign is given (reading 6c: displacement flipped, velocity as
    recorded)."""
    v, d = displacement(acc_y_g, beat)
    v, d = v * (sign if vsign is None else vsign), d * sign
    rel = lambda s: s - beat[0]
    vpk = v[: int(150 / MS)].max()
    c = rel(beat[2])
    c100 = min(c + int(100 / MS), len(d) - 1)
    psd = d[c100] - d[c]
    pdla = loop_area(d, pres_est)
    eff_a = pdla / np.sum(np.abs(d))            # claim reading (4a): cumsum(|d|) at its end
    eff_b = pdla / np.sum(np.abs(np.diff(d)))   # claim reading (4b): path length
    eff_a250 = pdla / np.sum(np.abs(d[::2]))    # (4a) with the sum taken at 250 Hz, a pig recording rate
    return dict(vpeak=vpk, psd=psd, pdla=pdla, eff_a=eff_a, eff_b=eff_b, eff_a250=eff_a250,
                disp_end_systole=d[c])


def ba_repeated(diff, subject):
    """Limits of agreement with multiple observations per subject when the true value varies
    [paper, Statistical analysis, reference 16: Bland and Altman 2007]: total variance =
    within-subject variance + between-subject variance of the subject means, from a one-way
    ANOVA. Returns (mean, lower, upper, sd_total)."""
    import pandas as pd
    df = pd.DataFrame({"d": diff, "s": subject})
    g = df.groupby("s")["d"]
    m = g.size().values
    n, k = m.sum(), len(m)
    mean = df.d.mean()
    ss_w = ((df.d - g.transform("mean")) ** 2).sum()
    ss_b = (m * (g.mean().values - mean) ** 2).sum()
    ms_w = ss_w / (n - k)
    ms_b = ss_b / (k - 1)
    div = (n ** 2 - (m ** 2).sum()) / ((k - 1) * n)
    s2_b = max((ms_b - ms_w) / div, 0.0)
    sd = np.sqrt(s2_b + ms_w)
    return mean, mean - 1.96 * sd, mean + 1.96 * sd, sd


# ----------------------------------------------------------------------------------------------
# Cross-validation in parallel processes
# ----------------------------------------------------------------------------------------------
EV = ["MVC", "MVO", "AVO", "AVC"]


def _fold_job(args):
    """Train one fold's network in a worker process (one thread) and return the test-fold
    detections."""
    torch.set_num_threads(1)
    torch.backends.mkldnn.enabled = False   # convolutions through ATen, not oneDNN (see the top)
    torch.use_deterministic_algorithms(True)
    tr_items, va_items, test_items, seed, epochs, patience = args
    vlog = []
    net, best_ep = train_net(tr_items, va_items, seed=seed, n_events=4, epochs=epochs, patience=patience, log=vlog)
    det = {}
    for key, mag in test_items:
        out, n = predict(net, mag)
        d = dict(zip(EV, detect(out, 4)))
        d["n"] = n
        det[key] = d
    return det, best_ep, vlog


def run_cv(items, animal_of, fold_of, splits, seed, epochs, skip_train=(), workers=4, only=None, patience=None):
    """Six-fold cross-validation [ref8 parse_data_paths]: each split is the test fold once, the
    split before it validates, the other four train. items: path -> (acc magnitude, [event
    arrays], species). Fold i uses seed + i. Test sequences are the first TEST_MS of each
    recording. Returns detections by path and a log per fold, with the validation loss of every
    epoch under "val_loss"."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    jobs, meta = [], []
    paths = sorted(items)
    for i, test in enumerate(splits):
        if only is not None and test not in only:
            continue
        val = splits[i - 1]
        tr = [items[p] for p in paths if fold_of[animal_of[p]] not in (test, val) and p not in skip_train]
        va = [items[p] for p in paths if fold_of[animal_of[p]] == val and p not in skip_train]
        te = [(p, items[p][0][: int(TEST_MS / MS)]) for p in paths if fold_of[animal_of[p]] == test]
        jobs.append((tr, va, te, seed + i, epochs, patience))
        meta.append(dict(test=test, val=val, train_recordings=len(tr), val_recordings=len(va), test_recordings=len(te), seed=seed + i))
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        res = list(ex.map(_fold_job, jobs))
    detections = {}
    for m, (det, best_ep, vlog) in zip(meta, res):
        m["best_epoch"] = best_ep
        m["epochs_run"] = len(vlog)
        m["val_loss"] = [v for _, v in vlog]
        detections.update(det)
    return detections, meta


# ----------------------------------------------------------------------------------------------
# Scoring tables
# ----------------------------------------------------------------------------------------------
def score_table(recs, gt_by_path, detections, exclude=()):
    import pandas as pd
    rows = []
    for r in recs:
        p = r["path"]
        if p not in detections or p in exclude:
            continue
        n = detections[p]["n"]
        g = gt_by_path[p]
        for e in EV:
            lab = g[e][g[e] < n]
            s = score(detections[p][e], lab, n)
            rows.append(dict(path=p, animal=r["animal"], species=r["animal_species"], intervention=r["intervention"], event=e,
                             events=s["n"], found=s["found"], found121=s["found121"], false=s["false"],
                             false_extra=s["false_extra"], err=s["err"], err121=s["err121"]))
    return pd.DataFrame(rows)


def summarise(df, keys):
    """Detection summary per group: true detection % under matching readings (1b) nearest
    (`true_pct`) and (1a) one-to-one (`true121_pct`), false detection % under readings (a)
    and (b), mean absolute error, SD of absolute and of signed errors, and ref8's RMS."""
    import pandas as pd

    def agg(g):
        err = np.concatenate([np.asarray(x, float) for x in g.err]) if len(g) else np.array([])
        err121 = np.concatenate([np.asarray(x, float) for x in g.err121]) if len(g) else np.array([])
        ev = g.events.sum()
        return pd.Series(dict(animals=g.animal.nunique(), sequences=g.path.nunique(), events=ev,
                              true_pct=100 * g.found.sum() / ev, true121_pct=100 * g.found121.sum() / ev,
                              false_pct=100 * g.false.sum() / ev, false_extra_pct=100 * g.false_extra.sum() / ev,
                              mae=np.mean(np.abs(err)) if len(err) else np.nan,
                              sd_abs=np.std(np.abs(err), ddof=1) if len(err) > 1 else np.nan,
                              sd_signed=np.std(err, ddof=1) if len(err) > 1 else np.nan,
                              rms_ref8=np.sqrt(np.mean(err ** 2)) if len(err) else np.nan,
                              mae121=np.mean(np.abs(err121)) if len(err121) else np.nan))
    d = df.copy()
    d["grp_animal"] = d["animal"]
    keys = [k if k != "animal" else "grp_animal" for k in keys]
    return d.groupby(keys)[["path", "animal", "events", "found", "found121", "false", "false_extra", "err", "err121"]].apply(agg)


# ----------------------------------------------------------------------------------------------
# Estimated LVP against measured (fig8, fig9)
# ----------------------------------------------------------------------------------------------
def baseline_traces(recs, gt_by_path, exclude=()):
    """Phase-normalised ground-truth baseline beats per animal (baseline and baseline(cc))."""
    out = {}
    for r in recs:
        if r["intervention"] not in ("baseline", "baseline(cc)") or r["path"] in exclude:
            continue
        g = gt_by_path[r["path"]]
        for b in beats_from_events(g["MVC"], g["AVO"], g["AVC"], g["MVO"]):
            out.setdefault(r["animal"], []).append(phase_normalise(r["lvp"], b))
    return out


def detected_beats(det, g, correct):
    """Beats from the network's events; with correct=True only beats whose four events each lie
    within 40 ms of a ground-truth event of the same type [claim fig8 reading (4b)]."""
    bts = beats_from_events(det["MVC"], det["AVO"], det["AVC"], det["MVO"])
    if correct and len(bts):
        ok = [all(len(g[e]) and np.min(np.abs(g[e] - x)) * MS < DETECT_MS
                  for e, x in zip(("MVC", "AVO", "AVC", "MVO"), b[:4])) for b in bts]
        bts = bts[np.array(ok, bool)]
    return bts


def lvp_beats(recs, gt_by_path, detections, fold_of, splits, exclude=()):
    """Per detected beat and reading: the difference trace estimated minus measured LVP, and the
    loop areas with estimated and measured LVP."""
    import pandas as pd
    base = baseline_traces(recs, gt_by_path, exclude)
    refs = {("all", nm): reference_trace([t for a in base for t in base[a]], nm) for nm in ("peak", "minmax")}
    for f_i, f in enumerate(splits):
        excl = (f, splits[f_i - 1])
        for nm in ("peak", "minmax"):
            refs[(f, nm)] = reference_trace([t for a in base if fold_of[a] not in excl for t in base[a]], nm)
    rows = []
    for r in recs:
        p = r["path"]
        if p not in detections or p in exclude:
            continue
        for correct in (False, True):
            for b in detected_beats(detections[p], gt_by_path[p], correct):
                meas = r["lvp"][b[0]:b[4]]
                _, disp = displacement(r["acc_y"], b)
                pm = loop_area(disp, meas)
                for nm in ("peak", "minmax"):
                    for which in ("all", "fold"):
                        ref = refs[("all", nm)] if which == "all" else refs[(fold_of[r["animal"]], nm)]
                        est = estimate_beat(ref, b, meas.max())
                        rows.append(dict(path=p, animal=r["animal"], species=r["animal_species"], intervention=r["intervention"],
                                         correct=correct, norm=nm, baselines=which, beat=tuple(b), diff=est - meas,
                                         pdla_est=loop_area(disp, est), pdla_meas=pm))
    return pd.DataFrame(rows), sum(len(v) for v in base.values()), len(base), refs


def agreement_table(bs):
    """Limits of agreement under fig8 readings (4) beats, (2) normalisation, (3) baselines,
    (5) unit and (6) subject."""
    import pandas as pd
    rows = []
    for (correct, nm, which), g in bs.groupby(["correct", "norm", "baselines"]):
        for unit in ("sample", "beat"):
            if unit == "sample":
                d = np.concatenate(g["diff"].values)
                subj = {"animal": np.concatenate([[a] * len(x) for a, x in zip(g.animal, g["diff"])]),
                        "recording": np.concatenate([[p] * len(x) for p, x in zip(g.path, g["diff"])])}
            else:
                d = np.array([x.mean() for x in g["diff"]])
                subj = {"animal": g.animal.values, "recording": g.path.values}
            for sname, s in subj.items():
                m, lo, hi, sd = ba_repeated(d, s)
                rows.append(dict(beats="correct (4b)" if correct else "detected (4a)", norm=nm, baselines=which,
                                 unit=unit, subject=sname, n_beats=len(g), mean=m, lower=lo, upper=hi))
    return pd.DataFrame(rows)


def pdla_table(bs):
    """r, mean difference and 2 SD of loop area with estimated against measured LVP, per beat
    or per recording mean [claim fig9 reading (1)]."""
    import pandas as pd
    from scipy import stats
    rows = []
    for (correct, nm, which), g in bs.groupby(["correct", "norm", "baselines"]):
        for unit in ("beat", "recording"):
            h = g if unit == "beat" else g.groupby("path")[["pdla_est", "pdla_meas"]].mean()
            dlt = h.pdla_est - h.pdla_meas
            rows.append(dict(beats="correct (4b)" if correct else "detected (4a)", norm=nm, baselines=which, unit=unit,
                             n=len(h), r=stats.pearsonr(h.pdla_est, h.pdla_meas)[0], mean_diff=dlt.mean(),
                             two_sd=2 * dlt.std(ddof=1), pdla_meas_median=h.pdla_meas.median()))
    return pd.DataFrame(rows)


# ----------------------------------------------------------------------------------------------
# Table 3
# ----------------------------------------------------------------------------------------------
IDX = ["vpeak_cm_s", "psd", "pdla", "eff_a", "eff_b", "eff_a250"]


def rec_number(path):
    """Recording number in the file name after the animal identifier (MKCMS0517 in folder
    MKCMS05 -> 17), used to order an animal's recordings [assumption: numbers follow the order
    of recording]; -1 where the name holds no number beyond the identifier (AP105)."""
    animal = path.split("/")[2]
    name = path.split("/")[-1].split("_")[0]
    rest = name[len(animal):] if name.startswith(animal) else ""
    return int(rest) if rest.isdigit() else -1


def recording_indices(r, det, ref, sign, vsign=None):
    """Mean over the recording's beats with all four events detected [paper: "Only those beats
    where all four events were detected"] of Vpeak, PSD, PDLA (estimated LVP), Eff (both
    readings), and of Pmax and dP/dt max from the measured LVP."""
    import pandas as pd
    out = []
    dp = dpdt(r["lvp"])
    for b in beats_from_events(det["MVC"], det["AVO"], det["AVC"], det["MVO"]):
        meas = r["lvp"][b[0]:b[4]]
        ix = indices(r["acc_y"], b, estimate_beat(ref, b, meas.max()), sign=sign, vsign=vsign)
        ix["pmax"] = meas.max()
        ix["dpdt_max"] = dp[b[0]:b[4]].max()
        out.append(ix)
    if not out:
        return None
    m = pd.DataFrame(out).mean()
    m["vpeak_cm_s"] = m["vpeak"] * 100
    m["n_beats"] = len(out)
    return m


def index_table(recs, detections, ref, exclude_dups):
    """Per pig recording, under PSD sign readings (6a) y as recorded, (6b) y flipped per
    animal when its baseline displacement at AVC (end of ejection) is negative, and (6c) the
    displacement flipped as in (6b) with the velocity, and so Vpeak, as recorded."""
    import pandas as pd
    pig = [r for r in recs if r["animal_species"] == "pig" and r["path"] in detections]
    sign_b = {}
    for a in sorted({r["animal"] for r in pig}):
        v = [recording_indices(r, detections[r["path"]], ref, 1.0) for r in pig
             if r["animal"] == a and r["intervention"] in ("baseline", "baseline(cc)")]
        v = [x for x in v if x is not None]
        if v:
            sign_b[a] = -1.0 if np.mean([x.disp_end_systole for x in v]) < 0 else 1.0
    rows = []
    for r in pig:
        for sg in ("6a", "6b", "6c"):
            s = 1.0 if sg == "6a" else sign_b.get(r["animal"], 1.0)
            v = recording_indices(r, detections[r["path"]], ref, s, vsign=1.0 if sg == "6c" else None)
            if v is not None:
                rows.append(dict(path=r["path"], animal=r["animal"], intervention=r["intervention"],
                                 number=rec_number(r["path"]), sign=sg, dup=r["path"] in exclude_dups, **v.to_dict()))
    return pd.DataFrame(rows), sign_b


def series_table(tab3, animals, conds, sign, exclude_dups=True):
    """Per animal, one recording per condition; conds: name -> (interventions, 'first'|'last')
    by recording number [claim: maximum effect read as the last recording]. Animals missing a
    condition are left out."""
    import pandas as pd
    rows = []
    for a in animals:
        vals = {}
        for name, (ivs, how) in conds.items():
            g = tab3[(tab3.animal == a) & tab3.intervention.isin(ivs) & (tab3.sign == sign)]
            if exclude_dups:
                g = g[~g.dup]
            if len(g) == 0:
                break
            g = g.sort_values("number")
            vals[name] = g.iloc[-1] if how == "last" else g.iloc[0]
        else:
            for name, x in vals.items():
                rows.append(dict(animal=a, cond=name, path=x.path, **{k: x[k] for k in IDX + ["pmax", "dpdt_max", "n_beats"]}))
    return pd.DataFrame(rows)


def compare(t, a, b, col):
    """Two-tailed paired t-test of condition b against a over animals [paper, Statistical
    analysis]."""
    from scipy import stats
    w = t.pivot(index="animal", columns="cond", values=col)
    res = stats.ttest_rel(w[b], w[a])
    return dict(n=len(w), mean_a=w[a].mean(), sd_a=w[a].std(ddof=1), mean_b=w[b].mean(),
                sd_b=w[b].std(ddof=1), t=res.statistic, p=res.pvalue)
