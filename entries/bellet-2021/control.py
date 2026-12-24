"""Loading and decoders for the control experiment of Bellet et al. (2024), Figshare 24311929 v1.

Follows "Decoding of deviance or change in control data" of the Methods and Figure 6.ipynb of
github.com/mebellet/PFCSequenceModels at tag v1.2 ("code" below).
"""
import io
import re
import struct
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import fsspec
import h5py
import numpy as np
import pandas as pd
import scipy.io as sio
from joblib import Parallel, delayed
from scipy.stats import ttest_ind
from sklearn.linear_model import LogisticRegression

from localglobal import Curve, auroc, fmt

R, PART, N = "reproduced", "partially_reproduced", "not_reproduced"
URL = "https://ndownloader.figshare.com/files/42690244"  # control.zip of 10.6084/m9.figshare.24311929.v1
START = np.round(np.arange(-0.1, 0.55 - 1e-9, 0.01), 2)  # 50 ms windows every 10 ms (Methods; range from code)
TIME = np.round(START + 0.05, 2)  # a window is named by its end
SOA = 0.6


class _Memory(io.RawIOBase):
    """A file over a buffer, without copying it."""

    def __init__(self, buf):
        self.buf, self.pos = memoryview(buf), 0

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        self.pos = off + (0, self.pos, len(self.buf))[whence]
        return self.pos

    def readinto(self, b):
        n = min(len(b), len(self.buf) - self.pos)
        b[:n] = self.buf[self.pos:self.pos + n]
        self.pos += n
        return n


def _range(a, b):
    for attempt in range(4):
        try:
            with fsspec.open(URL, "rb", block_size=0, headers={"Range": f"bytes={a}-{b - 1}"}) as f:
                x = f.read()
            if len(x) == b - a:
                return x
        except Exception:
            if attempt == 3:
                raise
    raise IOError("short read")


def member(info, threads=6, step=2**25):
    """One file of the archive, read as a stream of ranges and decompressed into memory."""
    h = _range(info.header_offset, info.header_offset + 30)
    a = info.header_offset + 30 + sum(struct.unpack("<HH", h[26:30]))
    b = a + info.compress_size
    out, n, d = np.empty(info.file_size, np.uint8), 0, zlib.decompressobj(-15)
    crc = 0
    starts = list(range(a, b, step))
    with ThreadPoolExecutor(threads) as ex:
        for i in range(0, len(starts), threads):
            for raw in ex.map(lambda s: _range(s, min(s + step, b)), starts[i:i + threads]):
                x = d.decompress(raw)
                out[n:n + len(x)] = np.frombuffer(x, np.uint8)
                n += len(x)
                crc = zlib.crc32(x, crc)
    if n != info.file_size or crc != info.CRC:
        raise IOError(f"{info.filename}: {n} of {info.file_size} bytes, or a wrong checksum")
    return _Memory(out)


def load():
    """Stimulus table and spike rates (stimuli x channels x windows) of both sessions."""
    with fsspec.open(URL, "rb", block_size=2**20) as f:
        files = {i.filename: i for i in zipfile.ZipFile(f).infolist() if not re.search(r"(^|/)\._|__MACOSX", i.filename)}
    tables, rates, notes = [], [], []
    for date in sorted({k.split("/")[0] for k in files}):
        rows, trial = [], 0
        for name in sorted(k for k in files if k.startswith(f"{date}/Log_StimSettings")):
            log = sio.loadmat(member(files[name]))["Log"][0, 0]["Trial"]
            for times, ids in zip(log["Stim_times"][0], log["Stim_IDs"][0]):
                for j in range(len(times[0]) if len(times) else 0):
                    rows.append((date, trial, j, str(ids[0][j][0])))
                trial += 1  # every trial has its own number, also across log files
        t = pd.DataFrame(rows, columns=["date", "trial", "item", "image"])
        with h5py.File(member(files[f"{date}/analogData.mat"]), "r") as f:
            photo = f[f["analog"]["data"][3][0]][0, :]  # photodiode, 2 kHz (code)
        on = np.flatnonzero(np.diff((photo > 8 * np.median(photo) / 0.6745).astype(int)) == 1) + 1
        notes.append(f"{date}: {len(t)} stimuli in the logs, {len(on)} photodiode pulses")
        if len(on) != len(t):
            raise ValueError(notes[-1])
        t["onset"] = on / 2000
        with h5py.File(member(files[f"{date}/PFCSpikes.mat"]), "r") as f:
            sp = f["spikesPFC"]
            r = np.zeros((len(t), sp.shape[0], len(START)), np.float32)
            for ch in range(sp.shape[0]):
                g = f[sp[ch, 0]]
                s = np.sort(g["times"][:, 0][g["waveforms"][14, :] < 0]) / 30000  # code: negative at sample 14
                for b, a in enumerate(START):
                    r[:, ch, b] = (np.searchsorted(s, t.onset + a + 0.05) - np.searchsorted(s, t.onset + a)) / 0.05
        tables.append(t)
        rates.append(r)
    t = pd.concat(tables, ignore_index=True)
    t["soa"] = np.r_[0, np.diff(t.onset)]
    t["stim"] = pd.factorize(t.image, sort=True)[0]
    t["alt"] = np.r_[1, (np.diff(t.stim) != 0).astype(int)]
    t.loc[t.item == 0, "alt"] = 1
    a = t.alt.to_numpy()
    last = np.flatnonzero(t["item"] == 3)
    t["repeats"] = -1  # of the last three items: 3 XXXX, 2 XXXY, 1 XYYZ, 0 WXYZ
    t.loc[last, "repeats"] = [3 - a[i - 2:i + 1].sum() for i in last]
    return t, np.concatenate(rates), notes


def normalise(r):
    return (r - r.mean((0, 2), keepdims=True, dtype=np.float64)) / (r.std((0, 2), keepdims=True, dtype=np.float64) + 1e-5)


def _fold(Z, train, y, test, intercept):
    prob, coef = np.empty((len(test), Z.shape[2])), np.empty((Z.shape[1], Z.shape[2]))
    for b in range(Z.shape[2]):
        m = LogisticRegression(fit_intercept=intercept, max_iter=1000).fit(Z[train, :, b], y)
        prob[:, b] = m.predict_proba(Z[test, :, b])[:, 1]
        coef[:, b] = m.coef_[0]
    return prob, coef


def decoder(t, Z, pool, y, rng, intercept, images, n_jobs=4):
    """Leaves out one of images at a time (all its presentations), balances the two classes among the
    rest of the training pool, and applies the classifier to the left-out image. All other images are
    predicted by the first classifier (code). Returns probabilities, coefficients, training size."""
    stim = t.stim.to_numpy()
    other = np.flatnonzero(~np.isin(stim, images))
    jobs = []
    for k, im in enumerate(images):
        i = np.flatnonzero(pool & (stim != im))
        c = [i[y[i] == v] for v in (0, 1)]
        n = min(map(len, c))
        tr = np.concatenate([rng.permutation(x)[:n] for x in c])
        te = np.flatnonzero(stim == im)
        jobs.append((tr, np.r_[te, other] if k == 0 else te))
    res = Parallel(n_jobs=n_jobs)(delayed(_fold)(Z, tr, y[tr], te, intercept) for tr, te in jobs)
    P = np.empty((len(t), Z.shape[2]))
    for (_, te), (p, _) in zip(jobs, res):
        P[te] = p
    return P, np.array([c for _, c in res]), len(jobs[0][0])


# ---------------------------------------------------------------- the two decoders
def masks(t):
    """Trials of each kind. Training uses intervals that round to 0.6 s at one decimal and the
    contrasts at the last item those that do at two decimals (code)."""
    a, item, rep = t.alt.to_numpy(), t["item"].to_numpy(), t.repeats.to_numpy()
    s1, s2 = np.round(t.soa.to_numpy(), 1) == SOA, np.round(t.soa.to_numpy(), 2) == SOA
    prev = np.r_[1, a[:-1]]
    return dict(last=(item == 3) & s1, dev_pool=(item == 3) & s1 & np.isin(rep, (2, 3)),
                chg_pool=((item == 1) | ((item == 2) & (prev == 1))) & s1,
                **{n: (item == 3) & s2 & (rep == k) for n, k in (("XXXX", 3), ("XXXY", 2), ("XYYZ", 1), ("WXYZ", 0))})


def deviance_decoder(t, Z, seed):
    """XXXY against XXXX at the last item, no intercept (O6 and code)."""
    k = masks(t)
    return decoder(t, Z, k["dev_pool"], t.alt.to_numpy(), np.random.default_rng(seed), False, np.unique(t.stim[k["last"]]))


def deviance_decoder_both(t, Z, seed):
    """As deviance_decoder, trained only on images that are the last item of both XXXY and XXXX chunks. The
    Methods (Decoding of deviance or change in control data) say "we only included stimuli for training
    that occured in XXXY and XXXX chunks, resulting in 757 unique images"; the code trains on every XXXY
    and XXXX chunk, and its 757 are the images at the last item of any chunk. Variant."""
    k = masks(t)
    a, b = (np.unique(t.stim[k["dev_pool"] & (t.repeats == r)]) for r in (2, 3))
    both = np.intersect1d(a, b)
    pool = k["dev_pool"] & np.isin(t.stim, both)
    info = (f"images at the last item: {t.stim[k['last']].nunique()} in any chunk, {len(a)} in XXXY, {len(b)} in XXXX, {len(both)} in both, {len(np.union1d(a, b))} in either; "
            f"{pool.sum()} of {k['dev_pool'].sum()} training chunks have an image that is in both")
    return decoder(t, Z, pool, t.alt.to_numpy(), np.random.default_rng(seed), False, both), info


def change_decoder(t, Z, seed):
    """Change against repeat at the second item, and at the third after a change; with intercept (code)."""
    k = masks(t)
    return decoder(t, Z, k["chg_pool"], t.alt.to_numpy(), np.random.default_rng(seed), True, np.unique(t.stim[k["chg_pool"]]))


def contrast(P, pos, neg, rng, thr=3.0, alpha=0.01):
    i = np.flatnonzero(pos | neg)
    a, s = auroc(pos[i].astype(float), P[i], rng)
    return Curve(TIME, a[None], s[None], thr, alpha)


def line(name, c, n=None):
    a, x = c.peak(0, 0.6)
    return f"  {name}: significant above 0.5 {fmt(c.spans(0))} s, below 0.5 {fmt(c.spans(0, below=True))} s; peak {a:.3f} at {x:.2f} s" + (f" (n {n[0]} and {n[1]})" if n else "")


def three_contrasts(t, P, seed, thr=3.0):
    k, a, rng = masks(t), t.alt.to_numpy(), np.random.default_rng(seed)
    pairs = {"XXXY against XXXX": (k["XXXY"], k["XXXX"]), "WXYZ against XXXX": (k["WXYZ"], k["XXXX"]),
             "XY against XX": (k["chg_pool"] & (a == 1), k["chg_pool"] & (a == 0))}
    c = {n: contrast(P, p, q, rng, thr) for n, (p, q) in pairs.items()}
    hit = [bool(x.spans(0)) for x in c.values()]
    return (R if all(hit) else PART if any(hit) else N), [line(n, x, [int(q.sum()) for q in pairs[n]]) for n, x in c.items()], [x.peak(0, 0.6)[0] for x in c.values()]


def against_new(t, P, seed, thr=3.0):
    k = masks(t)
    c = contrast(P, k["XXXY"], k["WXYZ"], np.random.default_rng(seed), thr)
    return (R if c.spans(0) else N), [line("XXXY against WXYZ", c, (int(k["XXXY"].sum()), int(k["WXYZ"].sum())))], [c.peak(0, 0.6)[0]], c


def change_claim(t, P, seed, thr=3.0):
    o, l, v = three_contrasts(t, P, seed, thr)
    o2, l2, v2, _ = against_new(t, P, seed + 1, thr)
    dev = "none" not in l[0].split(" s,")[0]
    return (R if dev and o2 == R else PART if dev else N), l + l2, v + v2


def declines(t, P):
    """Response to each position of WXYZ trials, 0 to 0.6 s from its onset."""
    last = np.flatnonzero(masks(t)["WXYZ"])
    w = (START >= -1e-9) & (TIME <= 0.6 + 1e-9)
    lines, out, vals = [], [], []
    x = np.stack([P[last - 3 + j][:, w] for j in range(4)], 1)  # trials x positions x windows
    for rd, v in (("(a) mean", x.mean((0, 2))), ("(b) peak", x.mean(0).max(1))):
        above, falls = (v > 0.5).all(), (np.diff(v) < 0).all()
        out.append(R if above and falls else PART if above and v[3] < v[0] else N)
        lines.append(f"  {rd} probability at positions 1 to 4: " + ", ".join(f"{q:.3f}" for q in v) + f"; all above 0.5: {above}; falls at every step: {falls} (n {len(last)})")
        vals += list(v)
    return (R if R in out else PART if PART in out else N), lines, vals, x


def diverse(t, rates, coef, curve):
    """Five lowest and five highest channels on the axis: rate to XXXY against XXXX."""
    b = np.flatnonzero(curve.above & (curve.time > 0))[:13]
    if not len(b):
        return N, ["  no significant bins to average over"], {}
    order, k = np.argsort(coef[:, :, b].mean((0, 2))), masks(t)
    x, y = (rates[k[n]][:, :, b].mean(2) for n in ("XXXY", "XXXX"))
    lines, ok, d, tv = [f"  bins {curve.time[b[0]]:.2f} to {curve.time[b[-1]]:.2f} s ({len(b)})"], [], [], []
    for nm, ch, sg in (("lowest", order[:5], -1), ("highest", order[::-1][:5], 1)):
        r = ttest_ind(x[:, ch], y[:, ch])
        hit = (sg * r.statistic > 0) & (r.pvalue < 0.01)
        ok.append(hit.any())
        d += list((x[:, ch] - y[:, ch]).mean(0))
        tv += list(r.statistic)
        lines += [f"  {nm}: channel {c} (from 0) XXXY {x[:, c].mean():.1f}, XXXX {y[:, c].mean():.1f} spikes/s, t {s:+.2f}, p {p:.2g}" for c, s, p in zip(ch, r.statistic, r.pvalue)]
    r = ttest_ind(x, y)
    lines.append(f"  all {x.shape[1]} channels at p < 0.01: {((r.pvalue < 0.01) & (r.statistic > 0)).sum()} fire more and {((r.pvalue < 0.01) & (r.statistic < 0)).sum()} less to XXXY")
    return (R if all(ok) else N), lines, {"rate difference XXXY minus XXXX (spikes/s), five lowest then five highest": d, "t value, in the same order": tv}


def diverse_split(t, Z, rates, curve, seed):
    """fig6d with separate trials for ranking and testing. The chunks of each kind are split in halves;
    the classifier (one per bin, no intercept) and the ranking come from one half, the t tests from the
    other, and the reverse. Variant."""
    b = np.flatnonzero(curve.above & (curve.time > 0))[:13]
    k, rng, y = masks(t), np.random.default_rng(seed), t.alt.to_numpy()
    halves = [np.concatenate(x) for x in zip(*[np.array_split(rng.permutation(np.flatnonzero(k[n])), 2) for n in ("XXXY", "XXXX")])]
    lines, ok = [], []
    for h in (0, 1):
        tr, te = halves[h], halves[1 - h]
        coef = np.mean([LogisticRegression(fit_intercept=False, max_iter=1000).fit(Z[tr][:, :, j], y[tr]).coef_[0] for j in b], 0)
        order, x = np.argsort(coef), rates[te][:, :, b].mean(2)
        r = ttest_ind(x[y[te] == 1], x[y[te] == 0])
        low, high = order[:5], order[::-1][:5]
        n = [int(((sg * r.statistic[c] > 0) & (r.pvalue[c] < 0.01)).sum()) for c, sg in ((low, -1), (high, 1))]
        ok.append(min(n) > 0)
        lines.append(f"  ranked on half {h + 1}, tested on the other: lowest five " + ", ".join(f"{c} (t {r.statistic[c]:+.1f})" for c in low) + f", {n[0]} fire less at p < 0.01; highest five "
                     + ", ".join(f"{c} (t {r.statistic[c]:+.1f})" for c in high) + f", {n[1]} fire more")
    return ok, lines
