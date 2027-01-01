"""The stimuli and the predictors of Gaston et al. (2023), Methods, Predictors for neural data.

Outside sources, each pinned:
- word recordings and forced alignments of the Massive Auditory Lexical Decision database (Tucker et al. 2019),
  University of Alberta, doi:10.7939/r3-v0jr-rr12 (MALD1_rw.zip) and doi:10.7939/r32n4zz8j (words.zip);
- stimulus and probe tables of the paper, https://osf.io/u56ea/ ;
- SUBTLEX-US word counts (Brysbaert & New 2009), github.com/words/subtlex-word-frequencies at a commit;
- CMU Pronouncing Dictionary 0.7b (Weide 1994), github.com/Alexir/CMUdict at a commit.
"""
import hashlib
import io
import json
import multiprocessing
import pickle
import re
import wave
import zipfile
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import numpy as np
import pandas as pd
from numba import njit
from scipy.signal import lfilter
from scipy.signal.windows import gaussian

from meg import AUDIOBOOK, files, get, read_text

ERA = "https://ualberta.scholaris.ca/server/api/core/bitstreams/%s/content"
MALD_WAV = (ERA % "bc2dfd53-0a66-4baa-b682-f37e463d7973", 1114689099, "d334cc24e264cfb10789b3a867a41ced")
MALD_GRID = (ERA % "71874084-4afc-4346-8b5c-198fbf079039", 10464955, "236583b872057bdc44be2b89cbbb2545")
OSF_ITEMS, OSF_PROBES = "https://osf.io/download/xthmu/", "https://osf.io/download/j7ufc/"
SUBTLEX = ("https://raw.githubusercontent.com/words/subtlex-word-frequencies/"
           "1b16b4c1f14be2c06549a7af5e609d3d4b03f17e/index.json")
CMU = "https://raw.githubusercontent.com/Alexir/CMUdict/19b353184ea5fe46ba8b833e7ed2cd7e1d0bf9fa/cmudict-0.7b"
SILENCE = ("sp", "sil", "", "spn", "<eps>")
PREDICTORS = [f"spectrogram {i}" for i in range(8)] + [f"onsets {i}" for i in range(8)] + \
    ["word onset", "phoneme onset", "surprisal", "entropy"]
WORD, PHONEME, SURPRISAL, ENTROPY = 16, 17, 18, 19


def tables():
    items = pd.read_csv(io.BytesIO(get(OSF_ITEMS).content), sep="\t", keep_default_na=False)
    probes = pd.read_csv(io.BytesIO(get(OSF_PROBES).content), sep="\t", keep_default_na=False)
    return items, probes


def alignments(words):
    """{word: [(start, stop, phone)]} from the MALD TextGrids (short text format, first tier)."""
    b = get(MALD_GRID[0]).content
    assert hashlib.md5(b).hexdigest() == MALD_GRID[2]
    z = zipfile.ZipFile(io.BytesIO(b))
    out = {}
    for w in words:
        L = z.read(f"fixed-words/{w.upper()}.TextGrid").decode("utf8").splitlines()
        n = int(L[11])
        iv = [(float(L[12 + 3 * i]), float(L[13 + 3 * i]), L[14 + 3 * i].strip('"')) for i in range(n)]
        out[w] = [x for x in iv if x[2] not in SILENCE]
    return out


# --- cohort model ---------------------------------------------------------------------------------------------

def lexicon_sources():
    freq = {}
    for d in json.loads(get(SUBTLEX).content):
        freq[d["word"].upper()] = max(freq.get(d["word"].upper(), 0), d["count"])
    cmu = defaultdict(set)
    for line in get(CMU).content.splitlines():
        m = re.match(rb"^([\w']+)(?:\(\d\))?  ([\w ]+)$", line)
        if m:
            cmu[m[1].decode()].add(m[2].decode())
    return freq, cmu


class Cohorts:
    """"a dictionary was created combining frequency information from SUBTLEX with pronunciations ... from the CMU
    Pronouncing Dictionary, adding any pronunciations for stimuli that were missing". Each word counts once in a
    cohort, with its full frequency (claims file, D3)."""

    def __init__(self, freq, cmu, extra, strip=True):
        self.strip = strip
        lex = {w: {self.key(p.split()) for p in ps} for w, ps in cmu.items() if w in freq}
        for w, phones in extra:
            lex.setdefault(w.upper(), set()).add(self.key(phones))
        members = defaultdict(set)
        for w, ps in lex.items():
            for p in ps:
                for i in range(len(p) + 1):
                    members[p[:i]].add(w)
        self.total, self.entropy = {}, {}
        for k, ws in members.items():
            f = np.array([freq.get(w, 1) for w in ws], float)   # 1, the smallest count, for a word not in SUBTLEX
            q = f / f.sum()
            self.total[k], self.entropy[k] = f.sum(), -(q * np.log2(q)).sum()

    def key(self, phones):
        return tuple(re.sub(r"\d", "", p) if self.strip else p for p in phones)

    def values(self, phones):
        """Surprisal of each phoneme given those before it, and entropy of the cohort after it, in bits."""
        k = self.key(phones)
        s = [np.log2(self.total[k[:i]] / self.total[k[:i + 1]]) for i in range(len(k))]
        return np.array(s), np.array([self.entropy[k[:i + 1]] for i in range(len(k))])


# --- acoustic predictors --------------------------------------------------------------------------------------

def erb_space(low, high, n):
    q, b = 9.26449, 24.7      # Glasberg and Moore, as in Heeris (2013), gammatone.filters
    f = np.arange(1, n + 1) / n
    return (-q * b + np.exp(f * (np.log(low + q * b) - np.log(high + q * b))) * (high + q * b))[::-1]


def erb_coefficients(fs, cf):
    """make_erb_filters of Heeris (2013), the gammatone library the Methods cite."""
    T = 1 / fs
    B = 1.019 * 2 * np.pi * (cf / 9.26449 + 24.7)
    arg = 2 * cf * np.pi * T
    vec = np.exp(2j * arg)
    rp, rn = np.sqrt(3 + 2 ** 1.5), np.sqrt(3 - 2 ** 1.5)
    ks = [np.cos(arg) + s * np.sin(arg) for s in (rp, -rp, rn, -rn)]
    ga = np.exp(1j * arg - B * T)
    gain = np.abs(np.prod([vec - ga * k for k in ks])
                  * (T * np.exp(B * T) / (-1 / np.exp(B * T) + 1 + vec * (1 - np.exp(B * T)))) ** 4)
    return [np.array([T, -T * np.exp(-B * T) * k]) for k in ks], \
        np.array([1, -2 * np.cos(arg) / np.exp(B * T), np.exp(-2 * B * T)]), gain


@njit(fastmath=True)
def _power(x, n_out, step, width):
    out = np.empty(n_out, np.float32)
    for i in range(n_out):
        a = int(round(i * step))
        s = 0.0
        for v in x[a:a + width]:
            s += v * v
        out[i] = np.sqrt(s / width)
    return out


def gammatone(x, fs, n=256, low=20, high=5000):
    """"A gammatone spectrogram ... with 256 channels regularly spaced in equivalent rectangular bandwidth space between
    20 and 5000 Hz", at 1000 Hz with 10 ms windows, as gammatone_bank of TRF-Tools does it (its defaults)."""
    width = int(round(0.010 * fs))
    n_out = int(len(x) / fs * 1000)
    x = np.concatenate([x, np.zeros(width + 2)])
    out = np.empty((n, n_out), np.float32)
    for i, cf in enumerate(erb_space(low, high, n)):
        zs, p, gain = erb_coefficients(fs, cf)
        y = x
        for z in zs:
            y = lfilter(z, p, y)
        out[i] = _power(y / gain, n_out, fs / 1000, width)
    return out


def edge_detector(g, c):
    """trftools.neural._edge_detector.edge_detector at the commit the claims file names."""
    lag = np.arange(40)
    out = np.zeros(g.shape, np.float32)
    for w, t in zip(np.diff(gaussian(11, 2)), np.linspace(3, 5, 10)):
        x = lfilter((np.exp(-lag / t) * lag / t ** 2).astype(g.dtype), np.ones(1, g.dtype), g, axis=1).clip(0)
        out += w * (2 / (1 + np.exp(-x / c)) - 1 if c else x)
    return out.clip(0)


# D4: (a) amplitude as the filterbank returns it; (b) raised to 0.6. Edge detector with C = 30, and for the single words
# also C = 0 (no saturation), the default of the toolbox, on (a).
SCALES = {"linear": 1.0, "power": 0.6}


def _word_acoustics(args):
    word, data = args
    with wave.open(io.BytesIO(data)) as f:
        fs, ch, width = f.getframerate(), f.getnchannels(), f.getsampwidth()
        x = np.frombuffer(f.readframes(f.getnframes()), "<i2").reshape(-1, ch).mean(1)
    assert width == 2
    g = gammatone(x, fs)
    out = {"duration": len(x) / fs, "envelope": np.sqrt((g ** 2).mean(0))}
    for k, e in SCALES.items():
        s = g ** e
        out[k] = (s.reshape(8, 32, -1).sum(1).astype(np.float32),
                  edge_detector(s, 30).reshape(8, 32, -1).sum(1).astype(np.float32))
    out["unsaturated"] = (out["linear"][0], edge_detector(g, 0).reshape(8, 32, -1).sum(1).astype(np.float32))
    return word, out


def word_acoustics(words, n_workers=4):
    """Spectrogram and onset spectrogram of every recording at 1000 Hz, in 8 bands."""
    url, size, md5 = MALD_WAV
    step = 2 ** 26
    with ThreadPoolExecutor(6) as ex:
        parts = list(ex.map(lambda a: get(url, headers={"Range": f"bytes={a}-{min(a + step, size) - 1}"}).content,
                            range(0, size, step)))
    b = b"".join(parts)
    del parts
    assert hashlib.md5(b).hexdigest() == md5
    z = zipfile.ZipFile(io.BytesIO(b))
    names = {n.rsplit("/", 1)[-1].upper(): n for n in z.namelist()}
    jobs = [(w, z.read(names[f"{w.upper()}.WAV"])) for w in words]
    z.close()
    del b
    with ProcessPoolExecutor(n_workers, mp_context=multiprocessing.get_context("spawn")) as ex:
        return dict(ex.map(_word_acoustics, jobs, chunksize=10))


def assemble(n, t0, word_times, words, ac, align, coh, scale):
    """Predictors (20 x n samples at 100 Hz) for a recording that starts at t0 (s). Probe trials are silence."""
    X = np.zeros((20, n))
    fine = np.zeros((16, n * 10))
    for t, w in zip(word_times, words):
        a = int(round((t - t0) * 1000))
        s, o = ac[w][scale]
        e = min(a + s.shape[1], n * 10)
        fine[:8, a:e] += s[:, :e - a]
        fine[8:, a:e] += o[:, :e - a]
        su, en = coh.values([p[2] for p in align[w]])
        i = np.round((t - t0 + np.array([p[0] for p in align[w]])) * 100).astype(int)
        X[WORD, i[0]] += 1
        np.add.at(X[PHONEME], i[1:], 1)
        np.add.at(X[SURPRISAL], i, su)
        np.add.at(X[ENTROPY], i, en)
    # each 100 Hz sample is the mean of the 10 ms around it
    fine = np.pad(fine, ((0, 0), (5, 5)))[:, :n * 10]
    X[:16] = fine.reshape(16, n, 10).mean(2)
    return X


# --- the audiobook --------------------------------------------------------------------------------------------

def audiobook_grid(k):
    """Words of a segment as [(word, [(start, phone)])], from its TextGrid (Montreal Forced Aligner)."""
    tiers = re.split(r"item \[\d+\]:", read_text(f"stimuli/{k}.TextGrid", AUDIOBOOK))[1:]
    words, phones = [[(float(a), float(b), c) for a, b, c in
                      re.findall(r'xmin = ([\d.]+)\s+xmax = ([\d.]+)\s+text = "(.*?)"', t)] for t in tiers]
    phones = [p for p in phones if p[2] not in SILENCE]
    out, i = [], 0
    for a, b, w in words:
        inside = []
        while i < len(phones) and (phones[i][0] + phones[i][1]) / 2 < b:
            inside.append((phones[i][0], phones[i][2]))
            i += 1
        if inside:
            out.append((w.upper(), inside))
    return out, words[-1][1]


class _Stub:
    def __setstate__(self, state):
        self.__dict__.update(state if isinstance(state, dict) else {"state": state})


class _Unpickler(pickle.Unpickler):
    """Reads the arrays of the archive's Eelbrain objects without Eelbrain."""

    def find_class(self, module, name):
        if module.split(".")[0] in ("numpy", "builtins", "_codecs"):
            return super().find_class(module, name)
        return type(name, (_Stub,), {})


def audiobook_acoustics(k):
    """The archive's gammatone spectrogram of a segment (256 channels, 20 to 5000 Hz, 1000 Hz), scaled and binned as for
    the single words, at 100 Hz."""
    o = _Unpickler(io.BytesIO(get(files(AUDIOBOOK)[f"stimuli/{k}-gammatone1000.pickle"][0]).content)).load()
    g = np.maximum(o.x, 0).astype(np.float32)
    info = (g.shape, float(o.dims[0].values[0]), float(o.dims[0].values[-1]), o.dims[1].tstep)
    del o
    out = {}
    for name, e in SCALES.items():
        s = g ** np.float32(e)
        fine = np.concatenate([x.reshape(8, 32, -1).sum(1) for x in (s, edge_detector(s, 30))])
        out[name] = _to_100hz(fine)
    return k, info, out


def _to_100hz(fine):
    n = -(-fine.shape[1] // 10)
    fine = np.pad(fine, ((0, 0), (5, 15)))[:, :n * 10]
    return fine.reshape(len(fine), n, 10).mean(2)


def audiobook_rows(grid, n, cohorts):
    """Word onsets, phoneme onsets, surprisal and entropy of a segment (4 x n)."""
    X = np.zeros((4, n))
    for w, ph in grid:
        su, en = cohorts.values([p[1] for p in ph])
        i = np.minimum(np.round(np.array([p[0] for p in ph]) * 100).astype(int), n - 1)
        X[0, i[0]] += 1
        np.add.at(X[1], i[1:], 1)
        np.add.at(X[2], i, su)
        np.add.at(X[3], i, en)
    return X
