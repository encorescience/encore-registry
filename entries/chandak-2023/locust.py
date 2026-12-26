"""Loading and measures for Chandak & Raman (2023) on Figshare 22656154, version 1.

The deposit is one zip, `Figure_Codes.zip`, that holds the data and the authors' MATLAB and Python
code. `Deposit` streams it into memory. Where a parameter comes from is said beside each function:
"criterion" is the claims file (claims/chandak-2023.yaml), "Methods" the paper, and a file name in
backquotes the authors' code in the zip. MATLAB indices are 1-based; the slices here are 0-based.
"""

from __future__ import annotations

import io
import zipfile
import zlib

import fsspec
import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import signal, stats

ARTICLE, VERSION = "22656154", "1"
FILE_ID = "40248628"
MD5 = "ab33503b4ea535e7293d84450bd6c73c"
URL = f"https://ndownloader.figshare.com/files/{FILE_ID}"

# Decreasing innate preference, the order of `Figure2/valence_data.mat`; the first five are
# appetitive and the last four unappetitive (criterion, fig1c-preference-classes).
ODORS = ["hex10", "hex", "iaa", "two_oct", "hxa", "two_hep", "ani", "hex01", "msal", "lcar", "euc",
         "gua", "chex", "bza", "ger", "etha", "apin", "one_oc3", "neem", "gar", "cit", "lin"]
APP, UNAPP, NONAPP = np.arange(5), np.arange(18, 22), np.arange(5, 22)
XLSX_NAME = {"two_oct": "2oct", "two_hep": "2hep", "one_oc3": "1oc3"}

# 50 ms bins; odor at 10 to 14 s (`Figure10/Fig10.m`: "time bins 201 through 280").
ON, OFF = slice(200, 280), slice(280, 360)
BASE2, BASE4 = slice(160, 200), slice(120, 200)

PARADIGMS = ["hexon", "bzaon", "citon", "iaaon", "hexoff_05s", "hexoff_2s", "hexoff_4s",
             "bzaoff_05s", "bzaoff_2s", "bzaoff_4s"]
TEST = {"hex": 0, "bza": 1, "cit": 2, "iaa": 3}  # rows of the palp arrays (`Figure5/Fig5_code.m`)
FPS = 30


def seed(claim: str, k: int = 0) -> int:
    """The protocol's seed for a claim (author, step 3), plus k."""
    return zlib.crc32(f"chandak-2023/{claim}".encode()) + k


SEED_STEPS = (0, 1000, 2000, 3000, 4000)


class Deposit:
    def __init__(self):
        with fsspec.open(URL, block_size=2**20) as f:
            self.raw = f.read()
        self.zip = zipfile.ZipFile(io.BytesIO(self.raw))

    def names(self):
        return [i.filename for i in self.zip.infolist()
                if not i.is_dir() and "__MACOSX" not in i.filename]

    def read(self, name: str) -> bytes:
        return self.zip.read(name)

    def text(self, name: str) -> str:
        return self.read(name).decode("latin1")

    def mat(self, name: str) -> dict:
        return sio.loadmat(io.BytesIO(self.read(name)), squeeze_me=True)

    def spikes(self) -> np.ndarray:
        """Spike counts, odorant x PN x trial x 50 ms bin."""
        m = self.mat("Figure2/89_PNs_array_data.mat")
        return np.stack([m[o].astype(float) for o in ODORS])

    def palps(self) -> dict:
        """Palp separation, one array of test odorant x locust x frame per training paradigm."""
        d = self.mat("Figure5/alldata.mat")["data"]
        return {p: np.asarray(d[p].item(), float) for p in PARADIGMS}

    def por(self):
        """Innate responses: score by odorant and locust, trial number of each, sex, and the raw
        trial-by-locust scores (`Figure1/Figure1_code.m`, sheet ranges B2:AA23, B25:AA46, B47:AA47)."""
        s = pd.read_excel(io.BytesIO(self.read("Figure1/POR_data.xlsx")), header=None)
        raw = s.iloc[1:23, 1:27].to_numpy(float)
        order = s.iloc[24:46, 1:27].to_numpy(str)
        sex = s.iloc[46, 1:27].to_numpy(str)
        score, trial = np.full((22, 26), np.nan), np.zeros((22, 26), int)
        for i, o in enumerate(ODORS):
            for loc in range(26):
                k = np.flatnonzero(order[:, loc] == XLSX_NAME.get(o, o))
                assert len(k) == 1, (o, loc, k)
                score[i, loc], trial[i, loc] = raw[k[0], loc], k[0] + 1
        return score, trial, sex, raw

    def vapor(self) -> pd.DataFrame:
        """POR count and vapor pressure (mm Hg) of 18 odorants (`Figure1_code.m`, range G52:H69)."""
        s = pd.read_excel(io.BytesIO(self.read("Figure1/POR_data.xlsx")), header=None)
        return s.iloc[51:69, [6, 7]].astype(float).set_axis(["count", "mmHg"], axis=1).reset_index(drop=True)


# ---------------------------------------------------------------- MATLAB equivalents

def smooth(x, n, axis=-1):
    """filtfilt(ones(1,n), n, x) with MATLAB's edge length, 3*(n-1)."""
    return signal.filtfilt(np.ones(n) / n, [1.0], x, axis=axis, padlen=3 * (n - 1))


def moving_average(x, n, axis=-1):
    """Centred moving average over n points (Methods, Dimensionality reduction, "three-point moving
    average"), over the points there are at the two ends (standard choice)."""
    one = np.ones(x.shape[axis])
    f = lambda v: np.convolve(v, np.ones(n), "same") / np.convolve(one, np.ones(n), "same")
    return np.apply_along_axis(f, axis, x)


def r_of(x, y):
    return stats.pearsonr(np.asarray(x, float), np.asarray(y, float))


# ---------------------------------------------------------------- PN response classes

def classify(spk, reading, skip_silent=False):
    """ON, OFF and inhibited, each odorant x PN (criterion, fig2d-responses-follow-valence).

    a: baseline mean and s.d. (2 s, 40 bins) of each trial. b: of all 400 baseline bins of the
    odorant's ten trials. In both a trial counts when its peak bin exceeds mean + 6.5 s.d., and
    five of ten trials are needed (Methods). A baseline s.d. of 0 is used as it is, so in (a) one spike
    after a silent baseline passes; skip_silent=True leaves such trials out of the count.
    code: `Figure2/get_in_ex.m`. Trials smoothed forwards and backwards with five bins, baseline mean
    and s.d. of the trial-averaged trace, the trial average must also pass, and more than five trials
    are needed.
    """
    def one(window):
        if reading == "code":
            x = smooth(np.concatenate([spk[..., BASE2], spk[..., window]], -1), 5)
            base, resp = x[..., :40].mean(2), x[..., 40:]
            m, s = base.mean(-1), base.std(-1, ddof=1)
            top = resp.mean(2).max(-1)
            exc = (top - m > 6.5 * s) & ((resp.max(-1) - m[..., None] > 6.5 * s[..., None]).sum(-1) > 5)
            inh = (~(top - m > 6.5 * s)) & (top - m < 2 * s) & (resp.mean((2, 3)) < m) & \
                ((resp.mean(-1) < m[..., None]).sum(-1) > 5)
            return exc, inh
        b, resp = spk[..., BASE2], spk[..., window]
        if reading == "a":
            m, s = b.mean(-1), b.std(-1, ddof=1)
        else:
            m = np.repeat(b.mean((2, 3))[..., None], 10, 2)
            s = np.repeat(b.reshape(*b.shape[:2], -1).std(-1, ddof=1)[..., None], 10, 2)
        exc = ((resp.max(-1) > m + 6.5 * s) & ((s > 0) | (not skip_silent))).sum(-1) >= 5
        inh = ((resp.max(-1) <= m + 2 * s) & (resp.mean(-1) < m)).sum(-1) >= 5
        return exc, inh
    on, inh = one(ON)
    off, _ = one(OFF)
    return {"on": on, "off": off, "inh": inh}


# ---------------------------------------------------------------- leave-one-odorant-out regression

def gd_fit(X, Y, W, lr=0.04, steps=100, mask=None, mse=False):
    """Full-batch gradient descent on logistic(X W), many models at once (one per column).

    X samples x inputs with the bias first, Y samples x models, W inputs x models, mask as W.
    The step is the one of `SupplementaryFigure2/Fig_code.m`, 2*lr*X'(p-y)/n, which leaves out the
    derivative of the logistic function; mse=True includes it, for the cost the Methods name.
    """
    n = len(X)
    W = W if mask is None else W * mask
    for _ in range(steps):
        p = 1 / (1 + np.exp(-(X @ W)))
        e = p - Y
        if mse:
            e = e * p * (1 - p)
        G = X.T @ e * (2 * lr / n)
        W = W - (G if mask is None else G * mask)
    return W


def design(x_train, *x_tests):
    """z-score with the training mean and s.d. (`Fig_code.m`), inputs that never vary set to 0, and
    a column of ones first."""
    m, s = x_train.mean(0), x_train.std(0, ddof=1)
    s = np.where(s > 0, s, np.inf)
    return [np.c_[np.ones(len(x)), (x - m) / s].astype(np.float32) for x in (x_train, *x_tests)]


# ---------------------------------------------------------------- ensemble measures

def pca(x):
    """PCA of bins x PNs by the covariance matrix (Methods, Dimensionality reduction). Each component's
    sign makes its largest coefficient positive, the convention of MATLAB's `pca`, which the authors'
    code calls. Returns the scores and the fraction of variance of each component."""
    x = x - x.mean(0)
    w, v = np.linalg.eigh(np.cov(x.T))
    w, v = w[::-1], v[:, ::-1]
    v = v * np.sign(v[np.abs(v).argmax(0), np.arange(v.shape[1])])
    return x @ v, w / w.sum()


def angles(v):
    n = v / np.linalg.norm(v, axis=1, keepdims=True)
    return np.degrees(np.arccos(np.clip(n @ n.T, -1, 1)))


def net_angle(v, app, non):
    """Mean angle to the non-appetitive minus mean angle to the appetitive vectors, leaving out the
    vector itself (Figure 9c legend)."""
    a = angles(v)
    return np.array([a[i, [j for j in non if j != i]].mean() - a[i, [j for j in app if j != i]].mean()
                     for i in range(len(v))])


def separable(a, b):
    """Whether a plane separates two sets of points (a feasible linear program)."""
    from scipy.optimize import linprog
    m = np.r_[np.c_[-a, -np.ones(len(a))], np.c_[b, np.ones(len(b))]]
    return linprog(np.zeros(m.shape[1]), A_ub=m, b_ub=-np.ones(len(m)), bounds=(None, None)).status == 0


# ---------------------------------------------------------------- palp-opening responses

def longest_run(b):
    out, run = np.zeros(b.shape[:-1], int), np.zeros(b.shape[:-1], int)
    for t in range(b.shape[-1]):
        run = np.where(b[..., t], run + 1, 0)
        out = np.maximum(out, run)
    return out


def responsive(x, window, consecutive=False):
    """Responsive locusts, test odorant x locust, on separation above the 2 s baseline mean.

    Above 6.5 s.d. of the baseline and above 1.5 for at least 30 frames (Methods, Responsive
    locusts). window: "4s" of odor or "8s", odor and 4 s after it (criterion); "end", from odor onset
    to the last frame, 9.9 s, as in `Figure5/Get_responsive_locusts.ipynb`; or "code", that notebook
    line by line: also from onset to the end, but with the 6.5 s.d. threshold cut to a whole number,
    the two conditions counted apart, and more than 30 frames.
    """
    base = x[..., :60]
    d, sd = x - base.mean(-1, keepdims=True), base.std(-1)
    if window == "code":
        w = d[..., 60:]
        return ((w > (6.5 * sd).astype(int)[..., None]).sum(-1) > 30) & ((w > 1.5).sum(-1) > 30)
    w = d[..., 60:{"4s": 180, "8s": 300, "end": x.shape[-1]}[window]]
    ok = (w > 6.5 * sd[..., None]) & (w > 1.5)
    return (longest_run(ok) if consecutive else ok.sum(-1)) >= 30


def latency(x, keep, above_baseline):
    """Seconds from odor onset to half of the peak separation (Supplementary Figure 4 legend)."""
    y = x[keep]
    if above_baseline:
        y = y - y[:, :60].mean(1, keepdims=True)
    return np.argmax(y[:, 60:] > 0.5 * y[:, 60:].max(1, keepdims=True), 1) / FPS


def mean_palp(x):
    """Mean trace as the authors plot it (`Figure7/Figure7_code.m`): each locust above its baseline,
    cut at 0, averaged, smoothed forwards and backwards with eight frames."""
    y = np.maximum(x - x[:, :60].mean(1, keepdims=True), 0)
    return smooth(y.mean(0), 8)


# ---------------------------------------------------------------- sparse map from PNs to palps

SIX = ["hexon", "iaaon", "bzaon", "citon", "hexoff_05s", "bzaoff_05s"]
SHOW = ["hex", "iaa", "bza", "cit"]
STORED = dict(zip(SIX, ["hon", "ion", "bon", "ccon", "hof", "bof"]))  # `Figure7/Figure7_code.m`


def lasso_maps(mean_spk, palps, unit, above_baseline, keep=None):
    """The six Lasso models (criterion, fig7): 100 ms bins from 2 s before to 8 s after odor onset,
    alpha 0.01. unit: "Hz", "per 100 ms", or "per 50 ms", which `Get_weights_and_indices.ipynb` uses.
    Returns weights (model x PN), R and p (model x test odorant in the order of SHOW), and the
    correlations computed the authors' way (`Figure7_code.m`)."""
    from sklearn.linear_model import Lasso
    order = sorted(TEST, key=TEST.get)
    x = np.stack([mean_spk[ODORS.index(o)][:, 160:360] for o in order]).reshape(4, -1, 100, 2).sum(-1)
    x = x * {"Hz": 10, "per 100 ms": 1, "per 50 ms": 0.5}[unit]
    x = x.transpose(0, 2, 1).reshape(400, -1)
    if keep is not None:
        x = x[:, keep]
    w, r, p, ra = [], [], [], []
    for c in SIX:
        y = palps[c].mean(1)[:, :300].reshape(4, 100, 3).mean(-1)
        if above_baseline:
            y = y - y[:, :20].mean(1, keepdims=True)
        m = Lasso(alpha=0.01, max_iter=200000).fit(x, y.ravel())
        h = m.predict(x)
        w.append(m.coef_)
        q = [r_of(h.reshape(4, 100)[TEST[o]], y[TEST[o]]) for o in SHOW]
        r.append([a.statistic for a in q])
        p.append([a.pvalue for a in q])
        g, row = np.maximum(np.convolve(h, np.ones(6) / 6, "valid"), 0), []
        for o in SHOW:
            z = np.r_[np.zeros(5), g[TEST[o] * 100:TEST[o] * 100 + 95]]
            row.append(r_of(mean_palp(palps[c][TEST[o]])[:300:3], np.maximum(z - z[:10].mean(), 0))[0])
        ra.append(row)
    return np.array(w), np.array(r), np.array(p), np.array(ra)


# ---------------------------------------------------------------- Hebbian network

FOUR = ["hex", "iaa", "bza", "cit"]


def pn_responds(mean_spk, odor, base):
    """Peak ON bin above mean + 6.5 s.d. of pre-stimulus bins (Figure 10c legend)."""
    m = mean_spk[ODORS.index(odor)]
    return m[:, ON].max(1) - m[:, base].mean(1) > 6.5 * m[:, base].std(1, ddof=1)


def ensemble1(mean_spk, rank):
    """The half of the PNs with more response to hexanol than to benzaldehyde: the top 44 of 89
    (`Fig10.m`: 45 and 44)."""
    f = (lambda o: mean_spk[ODORS.index(o)][:, ON].mean(1)) if rank == "mean" else \
        (lambda o: mean_spk[ODORS.index(o)][:, ON].max(1))
    d = np.round(f("hex") - f("bza"), 9)
    e = np.zeros(len(d), bool)
    e[np.argsort(d, kind="stable")[(len(d) + 1) // 2:]] = True
    return e, d


def hebbian(mean_spk, rank, base, threshold, update, scale, output, delta=0.25):
    """The network of the Methods (criterion, fig10de). Whether hex, iaa, bza and cit give a POR
    before learning, after hexanol and after benzaldehyde training, as three strings of 0 and 1."""
    n = mean_spk.shape[-1]
    x = np.concatenate([mean_spk[ODORS.index(o)] for o in FOUR], 1) * scale
    on = np.zeros((4, n), bool)
    on[:, ON] = True
    y1, y2 = on.copy(), on.copy()
    y1[2:], y2[:2] = False, False
    inv = np.linalg.pinv(x.T)
    w1, w2 = inv @ y1.ravel(), inv @ y2.ravel()
    if threshold == "code":  # `Fig10.m`: weights divided by their sum, threshold 0.05 above the maximum
        w1 = w1 / w1.sum()
    top = (w1 @ x).max()
    t1 = {"just above": top * (1 + 1e-9), "10% above": 1.1 * top, "code": top + 0.05}[threshold]
    d2 = w2 @ x
    t2 = d2.max() / 2

    def fire(v, t):
        return {"input": np.where(v > t, v, 0), "excess": np.maximum(v - t, 0), "binary": (v > t) * 1.0}[output]
    e1, _ = ensemble1(mean_spk, rank)
    out = []
    for o in (None, "hex", "bza"):
        w = w1
        if o:
            seen = x[:, FOUR.index(o) * n + np.arange(n)[ON]]
            w = w1 + delta * getattr(seen, update)(1) * (pn_responds(mean_spk, o, base) & e1)
        por = (fire(w @ x, t1) > fire(d2, t2)).reshape(4, n).any(1)
        out.append("".join(str(int(v)) for v in por))
    return out


# ---------------------------------------------------------------- files in other formats

def spike_times(text):
    """A tab-separated table of spike times in s, one column per trial (`Figure2/.../text/*.txt`)."""
    rows = [r.split("\t") for r in text.replace("\r\n", "\n").replace("\r", "\n").split("\n") if r.strip()]
    out = np.full((len(rows), max(map(len, rows))), np.nan)
    for i, r in enumerate(rows):
        for j, v in enumerate(r):
            if v.strip():
                out[i, j] = float(v)
    return out


def jcamp(text):
    """Wavenumber and absorbance of a JCAMP-DX file with (X++(Y..Y)) data."""
    import re
    head = dict(re.findall(r"##([^=]+)=[ \t]*(.*)", text))
    fx, fy, dx = (float(head[k]) for k in ("XFACTOR", "YFACTOR", "DELTAX"))
    x, y = [], []
    for line in text.split("##XYDATA")[1].split("\n", 1)[1].split("##END")[0].splitlines():
        v = [float(a) for a in re.findall(r"[-+]?\d+\.?\d*(?:[eE][-+]?\d+)?", line)]
        if v:
            x += [v[0] * fx + i * dx for i in range(len(v) - 1)]
            y += [a * fy for a in v[1:]]
    return np.array(x), np.array(y)
