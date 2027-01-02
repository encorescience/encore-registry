"""Loading, preprocessing and statistics for OPENNEURO:ds003969 (Braboszcz et al. 2017).

Where the parameters come from (M1 to M9 are the method notes at the top of claims/braboszcz-2017.yaml):

- Subjects (M1). The 64 subjects are named in the authors' Zenodo record (doi:10.5281/zenodo.57911),
  file mw_medit_combined_parieto_occip_Gamma_correl_exp.csv. Subject numbers map to the dataset's
  sub-xxx by their order in code/prepare_for_bids.m (see `subject_map`).
- Preprocessing (M3, "Data processing and artifact rejection"). Right mastoid reference, 1024 to 256 Hz,
  1 Hz high-pass IIR filter of order 6. The electrodes removed by hand, the time spans rejected by
  pop_rejcont with limits adjusted by eye, and the components removed by eye are not in the paper, but the
  authors' preprocessed EEGLAB files on Zenodo record them (kept channels, boundary events, ICA weights,
  reject.gcompreject). `authors_record` reads them and `process` applies them to the dataset's raw files.
  No sample of the authors' EEG is used in a result.
- The right mastoid is EXG6: participants.tsv of sub-031 says "exg6 (mastoide droite)".
- High-pass: order 6 elliptic filter run forwards and backwards, with the ripple (0.0025 dB) and attenuation
  (40 dB) of EEGLAB's iirfilt: standard choices for what the paper leaves out. Resampling filter: the default
  of MATLAB's resample (Kaiser, beta 5, n 10), which is also scipy's.
- Epochs in which a kept electrode passes 2 mV are left out (`LIMIT`). This is this attempt's rule, needed
  for stretches in which the amplifier saturates on many electrodes (sub-054 med2); the results without it are
  kept as `full_all` (log of the mean) and `log_all` (mean of the log), for components as `comp_all` and `comp_log_all`.
  The notebook's main reading of fig4d-gamma-correlates-with-experience uses `full_all` for the meditators, as the
  paper states no limit and the authors' power for VIP7 matches only without one.
- Electrodes at the amplifier's rail (Fp1 in every file, others in some) are kept when the authors kept them.
  The variant `live` interpolates them instead.
- Spectra (M4). 1 s epochs without overlap inside each uninterrupted stretch, Hanning window, |FFT|^2,
  mean over epochs, 10*log10 (`full`), or the mean over epochs of the log (`log`).
- Variant without the authors' record (`auto`): pop_rejcont at the paper's limits, bad electrodes found
  automatically (robust z above 4 on low or high frequency power, this attempt's rule), no ICA. It uses the
  dataset alone and is shown as a variant only.
- Permutation tests (M6) follow FieldTrip: triangulation neighbours (Delaunay on the projected layout, and
  on it compressed in x and in y), maxsum, cluster-forming p 0.05, 2000 resamples.
- Skipped correlation (M8): a port of skipped_correlation.m of the Robust Correlation toolbox the paper cites
  (github.com/CPernet/Robust-Correlations, commit f521c6f, the first upload of the toolbox's functions) and of the
  part of LIBRA's mcdcov.m it calls: the reweighted MCD centre, h = floor((n + 5) / 2), 1000 bootstrap samples of
  the data left after removing outliers. bivariate_outliers.m of later versions finds outliers in the same way.
"""
import collections, concurrent.futures as cf, io, json, re, tarfile, time, urllib.request, warnings, zlib
import numpy as np, pandas as pd, scipy.io, scipy.linalg, scipy.signal, scipy.sparse, scipy.sparse.csgraph, scipy.spatial, scipy.stats as st

DATASET, TAG = "ds003969", "1.0.0"
ZENODO = "https://zenodo.org/api/records/57911/files/%s/content"
TAR_SIZE = 6326134905  # size of EEG_datasets.tar.gz as listed by the Zenodo API
EEG = ("Fp1 AF7 AF3 F1 F3 F5 F7 FT7 FC5 FC3 FC1 C1 C3 C5 T7 TP7 CP5 CP3 CP1 P1 P3 P5 P7 P9 PO7 PO3 O1 Iz Oz "
       "POz Pz CPz Fpz Fp2 AF8 AF4 AFz Fz F2 F4 F6 F8 FT8 FC6 FC4 FC2 FCz Cz C2 C4 C6 T8 TP8 CP6 CP4 CP2 P2 P4 "
       "P6 P8 P10 PO8 PO4 O2").split()
GROUPS = ["CTR", "HYT", "ISY", "VIP"]
BIDS_GROUP = {"CTR": "ctr", "HYT": "htr", "ISY": "sny", "VIP": "vip"}
CODE_PREFIX = {"CTR": "CTR", "HYT": "HTR", "ISY": "SNY", "VIP": "VIP"}
SHEET_PREFIX = {"CTR": "CTR", "HYT": "HT", "ISY": "SNY", "VIP": "VIP"}
TASK = {"MED": "med2", "IMW": "think2", "BRE": "med1breath"}
FREQS = np.arange(1, 129)  # Hz, 1 Hz bins of a 1 s epoch at 256 Hz
# M5. Parieto-occipital: (a) marked in Fig 4A, (b) every P, PO, O and Iz, (c) PO and O. Frontal: (a), (b).
PO_A = "CP1 CPz P7 P5 P3 P1 Pz P2 P10 PO7 PO3 POz PO4 PO8 O1 Oz O2".split()
PO_B = [e for e in EEG if re.fullmatch(r"(P|PO|O)(z|\d+)|Iz", e)]
PO_C = [e for e in EEG if re.fullmatch(r"(PO|O)(z|\d+)", e)]
FR_A = [e for e in EEG if re.fullmatch(r"(Fp|AF|F)(z|\d+)", e)]
FR_B = [e for e in EEG if re.fullmatch(r"(Fp|AF|F|FC)(z|\d+)", e)]
POST = {"a": PO_A, "b": PO_B, "c": PO_C}
FRONT = {"a": FR_A, "b": FR_B}


def seed(claim, k=0):
    return zlib.crc32(f"braboszcz-2017/{claim}".encode()) + k


SEEDS = [0, 1000, 2000, 3000, 4000]


# ---------------------------------------------------------------- reading
def fetch(url, rng=None, tries=6):
    h = {"User-Agent": "python"}
    if rng:
        h["Range"] = f"bytes={rng[0]}-{rng[1] - 1}"
    for k in range(tries):
        try:
            b = urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=120).read()
            if rng is None or len(b) == rng[1] - rng[0]:
                return b
            err = IOError(f"short read {len(b)}")
        except Exception as e:
            err = e
        time.sleep(2 * (k + 1))
    raise err


def snapshot_files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, TAG))
    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                               {"Content-Type": "application/json", "User-Agent": "python"})
    d = json.load(urllib.request.urlopen(r, timeout=120))["data"]["snapshot"]["files"]
    return {x["filename"]: x for x in d if not x["directory"]}


def zenodo(name):
    return fetch(ZENODO % name)


def subject_map(files):
    """Original ID (HYT13) -> sub-xxx. prepare_for_bids.m writes one participant per ID with four files, in
    the order of its info table; within a group the participants.tsv rows follow the ID numbers."""
    p = pd.read_csv(io.BytesIO(fetch(files["participants.tsv"]["urls"][0])), sep="\t")
    code = fetch(files["code/prepare_for_bids.m"]["urls"][0]).decode(errors="replace")
    ids = collections.defaultdict(set)
    for f in re.findall(r"'Spontaneous_Med1breath/([^']+)\.bdf'", code):
        m = re.match(r"([A-Za-z]+)(\d+)", f)
        ids[m[1].upper()].add(int(m[2]))
    out = {}
    for g in GROUPS:
        rows = p[p.group == BIDS_GROUP[g]].participant_id.tolist()
        n = sorted(ids[CODE_PREFIX[g]])
        assert len(n) == len(rows), (g, len(n), len(rows))
        out.update({f"{g}{k}": r for k, r in zip(n, rows)})
    return p.set_index("participant_id"), out


def bdf_header(b):
    n = int(b[252:256]); off = lambda o, w, i: b[256 + n * o + w * i:256 + n * o + w * i + w].decode("latin1").strip()
    return dict(n=n, head=int(b[184:192]), records=int(b[236:244]), dur=float(b[244:252]),
                date=b[168:176].decode(), time=b[176:184].decode(), labels=[off(0, 16, i) for i in range(n)],
                unit=[off(96, 8, i) for i in range(n)],
                scale=[(float(off(112, 8, i)) - float(off(104, 8, i))) / (float(off(128, 8, i)) - float(off(120, 8, i)))
                       for i in range(n)], spr=int(off(216, 8, 0)))


def read_bdf(url, labels):
    """The named channels of a BDF file in microvolts (channels x samples, float32) and the sampling rate."""
    b = fetch(url); h = bdf_header(b)
    a = np.frombuffer(b, "u1", offset=h["head"]); nr = a.size // (h["n"] * h["spr"] * 3)
    a = a[:nr * h["n"] * h["spr"] * 3].reshape(nr, h["n"], h["spr"], 3)
    out = np.empty((len(labels), nr * h["spr"]), "f4")
    for k, l in enumerate(labels):
        i = h["labels"].index(l); x = a[:, i].reshape(-1, 3).astype("i4")
        out[k] = ((x[:, 0] << 8 | x[:, 1] << 16 | x[:, 2] << 24) >> 8) * h["scale"][i]
    return out, h["spr"] / h["dur"]


class RangeReader(io.RawIOBase):
    """Sequential reader of one large file by parallel range requests, in memory."""
    def __init__(s, url, size, n=12, chunk=2**24):
        s.url, s.size, s.chunk, s.n = url, size, chunk, n
        s.ex = cf.ThreadPoolExecutor(n); s.q = collections.deque(); s.next = 0; s.buf = b""; s.pos = 0; s.fill()

    def fill(s):
        while len(s.q) < s.n + 4 and s.next < s.size:
            s.q.append(s.ex.submit(fetch, s.url, (s.next, min(s.next + s.chunk, s.size)), 10)); s.next += s.chunk

    def readable(s):
        return True

    def read(s, n=-1):
        out = []
        while n > 0:
            if s.pos >= len(s.buf):
                if not s.q:
                    break
                s.buf = s.q.popleft().result(); s.pos = 0; s.fill()
            b = s.buf[s.pos:s.pos + n]; s.pos += len(b); n -= len(b); out.append(b)
        return b"".join(out)


def authors_record(b):
    """What the authors' EEGLAB .set file says was kept and removed (no EEG samples are in it)."""
    E = scipy.io.loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)["EEG"]
    lab = [str(c.labels) for c in np.atleast_1d(E.chanlocs)]
    ev = []
    for e in (np.atleast_1d(E.event) if np.size(E.event) else []):
        d = np.ravel(getattr(e, "duration", 0))
        if str(e.type) == "boundary" and d.size:
            ev.append((float(e.latency), float(d[0])))
    gc = np.flatnonzero(np.atleast_1d(E.reject.gcompreject))
    ci = np.atleast_1d(E.icachansind) - 1
    W = np.atleast_2d(E.icaweights) @ np.atleast_2d(E.icasphere)
    return dict(nbchan=int(E.nbchan), pnts=int(E.pnts), srate=float(E.srate), kept=[lab[i] for i in ci],
                labels=lab, cuts=ev, W=W, gc=gc)


def stream_records(also=()):
    """Yield (name, kind, content) from the authors' tar.gz: every .set, and the .fdt files named in `also`."""
    tf = tarfile.open(fileobj=RangeReader(ZENODO % "EEG_datasets.tar.gz", TAR_SIZE), mode="r|gz", bufsize=2**20)
    for m in tf:
        nm = m.name.split("/")[-1]
        if nm.endswith(".set"):
            yield nm[:-4], "set", tf.extractfile(m).read()
        elif nm.endswith(".fdt") and nm[:-4] in also:
            yield nm[:-4], "fdt", tf.extractfile(m).read()


def parse_name(nm):
    """HT13_09012010_think2 -> (HYT13, IMW)."""
    m = re.match(r"(CTR|HT|SNY|VIP)0*(\d+)_\d+_(\w+)", nm)
    g = {v: k for k, v in SHEET_PREFIX.items()}[m[1]]
    c = {"think2": "IMW", "medit": "MED", "breath2": "MED", "breath": "BRE"}[m[3]]
    return f"{g}{m[2]}", c


# ---------------------------------------------------------------- preprocessing
def _sphere():
    import mne
    pos = mne.channels.make_standard_montage("biosemi64").get_positions()["ch_pos"]
    X = np.array([pos[e] for e in EEG]); return X / np.linalg.norm(X, axis=1, keepdims=True)


def interpolation(kept, pos):
    """64 x kept matrix: kept electrodes as they are, removed ones by spherical splines (Perrin 1989, m 4)."""
    k = [EEG.index(e) for e in kept]
    def g(x):
        n = np.arange(1, 51); c = np.r_[0, (2 * n + 1) / (n**4 * (n + 1.)**4)] / (4 * np.pi)
        return np.polynomial.legendre.legval(np.clip(x, -1, 1), c)
    A = np.block([[g(pos[k] @ pos[k].T) + 1e-5 * np.eye(len(k)), np.ones((len(k), 1))],
                  [np.ones((1, len(k))), np.zeros((1, 1))]])
    G = (np.c_[g(pos @ pos[k].T), np.ones(64)] @ np.linalg.pinv(A))[:, :-1]
    G[k] = np.eye(len(k)); return G


RAIL = 257000  # uV; the BDF range is +-262144 uV


def prepare(url):
    """64 electrodes re-referenced to the right mastoid, at 256 Hz, 1 Hz high-pass; the sampling
    rate of the file; and the share of time each electrode, and the reference last, is at the amplifier's rail."""
    x, fs = read_bdf(url, EEG + ["EXG6"]); q = int(round(fs / 256)); y = []
    rail = (np.abs(x) > RAIL).mean(1)
    sos = scipy.signal.ellip(6, .0025, 40, 1 / 128, "high", output="sos")
    for k in range(64):
        d = (x[k] - x[64]).astype("f8"); d = scipy.signal.resample_poly(d - d[0], 1, q, padtype="edge")
        y.append(scipy.signal.sosfiltfilt(sos, d - d.mean()).astype("f4"))
    return np.array(y), fs, rail


def kept_stretches(rec, n):
    """(start, stop) in the 256 Hz recording of each stretch the authors kept, from the boundary events."""
    cut = [(int(l + .5), int(round(d))) for l, d in rec["cuts"]]
    edges = [0] + [c for c, _ in cut] + [rec["pnts"]]; shift = np.r_[0, np.cumsum([d for _, d in cut])].astype(int)
    out = [(a + s, min(b + s, n)) for a, b, s in zip(edges[:-1], edges[1:], shift)]
    return [(a, b) for a, b in out if b - a >= 256]


WIN = np.hanning(256).astype("f4")


def epochs(y, stretches, limit=None):
    """1 s epochs (channels x epochs x 256) under a Hanning window, and which of them stay below `limit` uV."""
    s0 = np.concatenate([np.arange(a, b - 255, 256) for a, b in stretches]).astype(int)
    e = np.stack([y[:, s:s + 256] for s in s0], 1); ok = np.abs(e).max((0, 2)) <= (limit or np.inf)
    return e * WIN, ok


def cross(e):
    """Real part of the mean cross-spectrum over epochs (128 x ch x ch). The mean power of any linear
    combination P of the channels is the diagonal of P C P'."""
    C = np.zeros((128, len(e), len(e)), "f4")
    for i in range(0, e.shape[1], 60):
        f = np.fft.rfft(e[:, i:i + 60], axis=-1)[..., 1:].astype("c8").transpose(2, 0, 1)
        C += (f @ f.conj().transpose(0, 2, 1)).real
    return C / e.shape[1]


def mean_log(e, P):
    """Mean over epochs of the log power (dB) of the combinations P of the channels."""
    out = np.zeros((len(P), 128)); P = P.astype("f4")
    for i in range(0, e.shape[1], 60):
        out += (10 * np.log10(np.abs(np.fft.rfft(np.tensordot(P, e[:, i:i + 60], 1), axis=-1)[..., 1:])**2 + 1e-12)).sum(1)
    return out / e.shape[1]


def power(C, P):
    return np.einsum("ij,fjk,ik->if", P, C, P, optimize=True)


def rejcont(y):
    """pop_rejcont (EEGLAB) with the paper's settings: 1 s epochs every 0.5 s, 8 contiguous epochs, 17 dB in
    0-10 Hz and 14 dB in 35-128 Hz above the mean log spectrum, averaged over electrodes."""
    s = np.arange(0, y.shape[1] - 255, 128); S = np.zeros((127, len(s)))
    for ch in y:
        p = 10 * np.log10(np.abs(np.fft.rfft(ch[s[:, None] + np.arange(256)], axis=1)[:, 1:128])**2 + 1e-12).T
        S += (p - p.mean(1, keepdims=True)) / len(y)
    f = np.arange(1, 128); bad = (S[f <= 10].max(0) > 17) | (S[f >= 35].max(0) > 14)
    R = [[a, a + 255] for a in s[bad]]; gap = 8 / 2 * 256 + 1; M = []
    for r in R:
        if M and r[0] - M[-1][1] <= gap:
            M[-1][1] = r[1]; M[-1][2] += 1
        else:
            M.append(r + [1])
    M = [(max(0, a - 64), min(y.shape[1], b + 64)) for a, b, k in M if k > 1]
    e = [0] + [v for r in M for v in r] + [y.shape[1]]
    return [(a, b) for a, b in zip(e[::2], e[1::2]) if b - a >= 256]


def auto_bad(C):
    P = np.einsum("fii->if", C); out = np.zeros(64, bool)
    for lo, hi in [(2, 30), (60, 110)]:
        v = np.log10(P[:, lo - 1:hi].mean(1)); z = (v - np.median(v)) / (1.4826 * np.median(np.abs(v - np.median(v))))
        out |= np.abs(z) > 4
    return out


_POS = None


LIMIT = 2000  # uV, see the docstring


def process(name, url, rec):
    """All spectra of one recording (power unless named log). Returns small arrays only."""
    global _POS
    if _POS is None:
        _POS = _sphere()
    y, fs, rail = prepare(url); k = [EEG.index(e) for e in rec["kept"]]
    e, ok = epochs(y[k], kept_stretches(rec, y.shape[1]), LIMIT); C0 = cross(e) if not ok.all() else None
    A = np.linalg.pinv(rec["W"]); gc = rec["gc"]; P = np.eye(len(k)) - A[:, gc] @ rec["W"][gc]; G = interpolation(rec["kept"], _POS)
    U = rec["W"][gc] * np.sqrt((A[:, gc]**2).mean(0))[:, None]  # component activity in uV RMS over the scalp
    none = np.zeros((0, 128)); comp_log_all = mean_log(e, U) if len(gc) else none
    log_all = None if ok.all() else mean_log(e, G @ P); peak = float(np.abs(y[k]).max()); e = e[:, ok]; C = cross(e); C0 = C if C0 is None else C0
    log = mean_log(e, G @ P); miss = np.full((64, 128), np.nan); miss[k] = power(C, P)
    live = [i for i in range(len(k)) if rail[k[i]] < .5]; GL = interpolation([rec["kept"][i] for i in live], _POS)  # variant without electrodes at the rail
    # variant from the dataset alone
    ea, oka = epochs(y, rejcont(y)); Ca = cross(ea); bad = auto_bad(Ca); ka = np.flatnonzero(~bad)
    auto = power(Ca[:, ka][:, :, ka], interpolation([EEG[i] for i in ka], _POS))
    return dict(name=name, fs=fs, seconds=y.shape[1] / 256, recorded=rec["pnts"] / 256 + sum(d for _, d in rec["cuts"]) / 256,
                n_epochs=int(ok.sum()), n_over=int((~ok).sum()), peak=peak, rail=rail, kept=rec["kept"], gc=gc,
                full=power(C, G @ P), full_all=power(C0, G @ P), live=power(C, GL @ P[live]), miss=miss, log=log, log_all=log if log_all is None else log_all, noica=power(C, G),
                comp=power(C, U) if len(gc) else none, comp_log=mean_log(e, U) if len(gc) else none,
                comp_all=power(C0, U) if len(gc) else none, comp_log_all=comp_log_all,
                maps=(G @ A[:, gc]).T, auto=auto, auto_bad=[EEG[i] for i in np.flatnonzero(bad)], auto_epochs=ea.shape[1])


# ---------------------------------------------------------------- statistics
def neighbours():
    """FieldTrip's triangulation method."""
    X = _sphere(); th = np.arccos(X[:, 2]); ph = np.arctan2(X[:, 1], X[:, 0]); p = np.c_[th * np.cos(ph), th * np.sin(ph)]
    N = np.zeros((64, 64), bool)
    for sc in [(1, 1), (.5, 1), (1, .5)]:
        for t in scipy.spatial.Delaunay(p * sc).simplices:
            for a in t:
                N[a, t] = True
    np.fill_diagonal(N, False); return N, p


def _tmaps(A, B, paired, rng, n):
    """Observed t and n resampled t maps, with missing values left out electrode by electrode."""
    if paired:
        D = A - B; m = np.isfinite(D); D = np.where(m, D, 0); s = np.r_[np.ones((1, len(D))), rng.choice([-1., 1.], (n, len(D)))]
        k = m.sum(0); mu = s @ D / k; sd = np.sqrt(((D**2).sum(0) / k - mu**2) * k / (k - 1)); df = k - 1
        return mu / (sd / np.sqrt(k)), np.broadcast_to(df, mu.shape)
    X = np.r_[A, B]; m = np.isfinite(X); c = np.nanmean(X, 0); X = np.where(m, X - c, 0); base = np.r_[np.ones(len(A)), np.zeros(len(B))]
    L = np.array([base] + [rng.permutation(base) for _ in range(n)]); R = 1 - L
    n1, n2 = L @ m, R @ m; m1, m2 = L @ X / n1, R @ X / n2
    ss = L @ X**2 - n1 * m1**2 + R @ X**2 - n2 * m2**2; df = n1 + n2 - 2
    return (m1 - m2) / np.sqrt(ss / df * (1 / n1 + 1 / n2)), df


def cluster_test(A, B, N, rng, paired=False, n=2000, null=False):
    """Cluster permutation test of A against B (subjects x electrodes). Each p is the share of resamples whose
    largest cluster of the same sign is at least as large: p < 0.05 is reading (a) of M6 (0.05 per tail),
    p < 0.025 reading (b). Returns observed t and the clusters (sign, p, electrode indices); with `null`, also the
    smaller of the two one-tail p of every resample, the distribution of that p when there is no effect."""
    T, df = _tmaps(np.asarray(A, float), np.asarray(B, float), paired, rng, n)
    S = np.where(np.abs(T) > st.t.ppf(.975, df), np.sign(T), 0).astype(int); R, E = T.shape
    a, b = np.nonzero(np.triu(N)); r, e = np.nonzero((S[:, a] == S[:, b]) & (S[:, a] != 0))  # neighbours of one sign, in every resample
    G = scipy.sparse.coo_matrix((np.ones(len(r)), (r * E + a[e], r * E + b[e])), (R * E, R * E))
    lab = scipy.sparse.csgraph.connected_components(G, directed=False)[1]; w = np.bincount(lab, np.abs(T).ravel() * (S.ravel() != 0))[lab].reshape(R, E)
    mx = {s: np.where(S == s, w, 0)[1:].max(1) for s in (1, -1)}; lab = lab[:E]; out = []
    for k in np.unique(lab[S[0] != 0]):
        el = np.flatnonzero(lab == k); s, q = int(S[0, el[0]]), w[0, el[0]]
        out.append(dict(sign=s, p=(1 + (mx[s] >= q - 1e-9).sum()) / (n + 1), el=el, mass=q))
    out = sorted(out, key=lambda c: c["p"])
    if null:
        return T[0], out, np.min([(v[None] >= v[:, None] - 1e-9).mean(1) for v in mx.values()], 0)
    return T[0], out


def perm_maxt(A, B, rng, paired=False, n=2000):
    """Permutation t test over bins (or one value), corrected by the largest |t|."""
    T, _ = _tmaps(np.asarray(A, float).reshape(len(A), -1), np.asarray(B, float).reshape(len(B), -1), paired, rng, n)
    return T[0], (1 + (np.abs(T[1:]).max(1)[:, None] >= np.abs(T[0])).sum(0)) / (n + 1)


def welch_anova(groups):
    """One-way Welch ANOVA, as WRS2 t1way with tr=0. Returns F, df1, df2, p."""
    n = np.array([len(g) for g in groups]); m = np.array([np.mean(g) for g in groups]); v = np.array([np.var(g, ddof=1) for g in groups])
    w = n / v; k = len(n); mu = (w * m).sum() / w.sum(); L = ((1 - w / w.sum())**2 / (n - 1)).sum()
    F = (w * (m - mu)**2).sum() / (k - 1) / (1 + 2 * (k - 2) / (k**2 - 1) * L); df2 = (k**2 - 1) / (3 * L)
    return F, k - 1, df2, st.f.sf(F, k - 1, df2)


def explanatory(groups):
    """Explanatory effect size for means (no trimming): sqrt(variance of means / variance of pooled values)."""
    m = [np.mean(g) for g in groups]; return float(np.sqrt(min(1, np.var(m, ddof=1) / np.var(np.concatenate(groups), ddof=1))))


def bwtrim(Y, g):
    """WRS2 bwtrim with tr=0 (Johansen's Welch-James test). Returns {effect: (F, df1, df2, p)}."""
    Y = np.asarray(Y, float); u = sorted(set(g)); J, K = len(u), Y.shape[1]; gr = [Y[np.asarray(g) == a] for a in u]
    mu = np.concatenate([x.mean(0) for x in gr]); V = scipy.linalg.block_diag(*[np.cov(x.T) / len(x) for x in gr]); out = {}
    d = lambda q: np.c_[np.eye(q - 1), np.zeros(q - 1)] - np.c_[np.zeros(q - 1), np.eye(q - 1)]
    for nm, C in (("group", np.kron(d(J), np.ones((1, K)))), ("condition", np.kron(np.ones((1, J)), d(K))), ("interaction", np.kron(d(J), d(K)))):
        I = np.linalg.inv(C @ V @ C.T); a = 0; k = len(C)
        for j, x in enumerate(gr):
            Q = np.zeros((J * K, J * K)); Q[range(j * K, j * K + K), range(j * K, j * K + K)] = 1
            M = V @ C.T @ I @ C @ Q; a += (np.trace(M @ M) + np.trace(M)**2) / (len(x) - 1) / 2
        F = (C @ mu) @ I @ (C @ mu) / (k + 2 * a - 6 * a / (k + 2)); df2 = k * (k + 2) / (3 * a)
        out[nm] = (F, k, df2, st.f.sf(F, k, df2))
    return out


def mixed_anova(Y, g):
    """Classical mixed ANOVA, two within levels (subjects x 2), group g between. Unequal n: for the within
    terms the unweighted group means (type III). Returns {effect: (F, df1, df2, p)}."""
    Y = np.asarray(Y, float); g = np.asarray(g); u = sorted(set(g)); N, k = len(Y), len(u); out = {}
    def oneway(v):
        gr = [v[g == a] for a in u]; n = np.array([len(x) for x in gr]); m = np.array([x.mean() for x in gr])
        sse = sum(((x - x.mean())**2).sum() for x in gr); mse = sse / (N - k)
        return (n * (m - v.mean())**2).sum() / (k - 1) / mse, (m.mean())**2 / ((1 / n).sum() / k**2) / mse
    f, _ = oneway(Y.mean(1)); out["group"] = (f, k - 1, N - k, st.f.sf(f, k - 1, N - k))
    fi, fc = oneway(Y[:, 0] - Y[:, 1])
    out["condition"] = (fc, 1, N - k, st.f.sf(fc, 1, N - k)); out["interaction"] = (fi, k - 1, N - k, st.f.sf(fi, k - 1, N - k))
    return out


def ranksum(a, b):
    """Two-sided Wilcoxon rank-sum p by the normal approximation with the correction for ties and for continuity,
    as MATLAB's ranksum does for samples of this size."""
    return float(st.mannwhitneyu(a, b, alternative="two-sided", method="asymptotic").pvalue)


def _mcd_center(X, rng, starts=500):
    """`center` of LIBRA's mcdcov (FastMCD) as the toolbox calls it: h = floor((n + 2p + 1) / 2), data scaled by median
    and MAD, 500 random starts, the smallest determinant; then the mean of the points whose squared robust distance,
    scaled so that its h-th value is the chi2 quantile h/n, is at most the 97.5% quantile (the reweighted centre)."""
    med = np.median(X, 0); mad = st.median_abs_deviation(X, 0, scale="normal"); Z = (X - med) / mad
    n, p = Z.shape; h = (n + 2 * p + 1) // 2; best = np.inf
    dist = lambda c, S: np.einsum("ij,jk,ik->i", Z - c, np.linalg.inv(S + 1e-12 * np.eye(p)), Z - c)
    for _ in range(starts):
        i = rng.choice(n, p + 1, replace=False)
        for _ in range(50):
            j = np.sort(np.argsort(dist(Z[i].mean(0), np.cov(Z[i].T)), kind="stable")[:h])
            if np.array_equal(i, j):
                break
            i = j
        o = np.linalg.det(np.cov(Z[i].T))
        if o < best:
            best, sub = o, i
    d = dist(Z[sub].mean(0), np.cov(Z[sub].T)); d = d / (np.sort(d)[h - 1] / st.chi2.ppf(h / n, p))
    return Z[d <= st.chi2.ppf(.975, p)].mean(0) * mad + med


def skipped(x, y, rng, n=1000):
    """Skipped Pearson correlation (Pernet et al. 2013), ported from the toolbox (see the docstring at the top).
    Bivariate outliers: every point is projected on the line from the MCD centre through each point, and is out when a
    projected distance passes the median by sqrt(chi2(0.975, 2)) interquartile ranges (ideal fourths). Then Pearson r,
    and a percentile CI from n bootstrap samples of the points that are left. Returns r, CI, indices of outliers."""
    x, y = np.asarray(x, float), np.asarray(y, float); ok = np.isfinite(x) & np.isfinite(y); x, y = x[ok], y[ok]
    X = np.c_[x, y]; D = X - _mcd_center(X, rng); out = np.zeros(len(x), bool); gval = np.sqrt(st.chi2.ppf(.975, 2)); m = len(x)
    j = int(m / 4 + 5 / 12); w = m / 4 + 5 / 12 - j
    for d in D:
        if (d**2).sum() == 0:
            continue
        v = np.abs(D @ d) / np.sqrt((d**2).sum()); s = np.sort(v)
        q1 = (1 - w) * s[j - 1] + w * s[j]; q2 = (1 - w) * s[m - j] + w * s[m - j - 1]
        out |= v > np.median(v) + gval * (q2 - q1)
    a, b = x[~out], y[~out]; i = rng.integers(0, len(a), (n, len(a))); za, zb = a[i], b[i]
    za = za - za.mean(1, keepdims=True); zb = zb - zb.mean(1, keepdims=True)
    r = np.sort((za * zb).sum(1) / np.sqrt((za**2).sum(1) * (zb**2).sum(1))); low = round(.05 * n / 2)
    return np.corrcoef(a, b)[0, 1], r[[low - 1, n - low - 1]], np.flatnonzero(out)


def fig3_bin(args):
    """Cluster tests over electrodes at one frequency for several pairs of groups, read at one electrode:
    the smallest p of a cluster that holds the electrode, or 1 (M6)."""
    X, pairs, el, sd = args; N = neighbours()[0]; rng = np.random.default_rng(sd); out = []
    for a, b in pairs:
        cl = cluster_test(X[a], X[b], N, rng)[1]; out.append(min([c["p"] for c in cl if el in c["el"]], default=1.))
    return out


# ---------------------------------------------------------------- independent components
TEMPORAL = {"left": "F7 FT7 T7 TP7 FC5 C5 CP5 F5 AF7 P7 P9".split(), "right": "F8 FT8 T8 TP8 FC6 C6 CP6 F6 AF8 P8 P10".split()}


def components(R):
    """One row per component the authors flagged for removal, from each subject's MED recording (the ICA is per
    subject). `slope` is mean dB at 60-110 Hz minus mean dB at 5-20 Hz; `peak` the electrode of largest weight."""
    rows = []; maps = []
    for (i, c), v in R.items():
        if c == "MED":
            for j, (w, p) in enumerate(zip(v["maps"], v["comp"])):
                d = 10 * np.log10(p); maps.append(w)
                rows.append(dict(id=i, group=i[:3], j=j, slope=d[59:110].mean() - d[4:20].mean(), peak=EEG[int(np.abs(w).argmax())]))
    return pd.DataFrame(rows), np.array(maps)


def eye_cluster(D, maps, th=.8):
    """Corrmap's procedure (Viola et al. 2009): correlate every map with a template map, keep the best of each
    subject with |r| at or above `th`, average them into a new template, and repeat once. The template is the
    component closest to a smooth frontal map centred on Fpz. The threshold 0.8 is Corrmap's usual choice, an
    assumption, as the paper gives none."""
    pos = _sphere(); t = np.exp(-4 * np.arccos(np.clip(pos @ pos[EEG.index("Fpz")], -1, 1))**2)
    cor = lambda t: np.array([np.corrcoef(t, x)[0, 1] for x in maps]); t = maps[np.abs(cor(t)).argmax()]
    for _ in range(2):
        r = cor(t); a = np.abs(r); s = [q.index[a[q.index].argmax()] for _, q in D.groupby("id", sort=False)]; s = [k for k in s if a[k] >= th]
        t = np.mean([np.sign(r[k]) * maps[k] / np.sqrt((maps[k]**2).mean()) for k in s], 0)
    return s


def muscle_by_slope(D, slope=0):
    """Variant: "spectrum dominated by high frequency activity" (Results, muscular and ocular artifacts) taken as
    `slope` > 0, and the map's peak over the temporal scalp of one side; the steepest one per side and subject."""
    return [q.slope.idxmax() for side in TEMPORAL for _, q in D[(D.slope > slope) & D.peak.isin(TEMPORAL[side])].groupby("id", sort=False)]


# Subjects with a temporal muscle component in the paper's cluster, by side and group (CTR, HYT, ISY, VIP), from Results,
# "Analysis of muscular and ocular artifactual activity", paragraph 2. They choose components and enter no test.
MUSCLE_COUNTS = {"left": (2, 3, 5, 2), "right": (4, 3, 3, 8)}


def muscle_clusters(D, maps, eye=()):
    """Temporal muscle components by Corrmap's procedure, the paper's method, with the template and the threshold it
    does not give set by the counts it prints. Every component that peaks over the temporal scalp of a side is tried as
    the template, with thresholds 0.40 to 0.94 in steps of 0.02, without the eye components. For each side the clusters
    closest to MUSCLE_COUNTS (sum of absolute differences over groups) are kept. Returns every pair of a left and a right
    one, best first: closest to 24 subjects, then to 30 components, then the higher thresholds. This is an assumption."""
    ids = D.id.values; g = D.group.values; Z = maps - maps.mean(1, keepdims=True); Z = Z / np.linalg.norm(Z, axis=1, keepdims=True)
    U = maps / np.sqrt((maps**2).mean(1, keepdims=True)); own = [np.flatnonzero(ids == i) for i in dict.fromkeys(ids)]; best = {}
    for side, want in MUSCLE_COUNTS.items():
        found = {}
        for t0 in np.flatnonzero(D.peak.isin(TEMPORAL[side])):
            for th in np.arange(40, 95, 2) / 100:
                t = maps[t0]
                for _ in range(2):
                    r = Z @ (t - t.mean()) / np.linalg.norm(t - t.mean()); a = np.abs(r); sel = [w[a[w].argmax()] for w in own]; sel = [int(k) for k in sel if a[k] >= th]
                    if not sel:
                        break
                    t = (np.sign(r[sel])[:, None] * U[sel]).mean(0)
                if sel and not set(sel) & set(eye):
                    d = sum(abs(int((g[sel] == q).sum()) - n) for q, n in zip(GROUPS, want)); k = tuple(sel)
                    found[k] = max(found.get(k, (-d, 0, "")), (-d, th, f"{ids[t0]} {D.peak[t0]}"))
        top = max(v[0] for v in found.values()); best[side] = [(k, *v) for k, v in found.items() if v[0] == top]
    out = [dict(idx=list(l[0]) + [k for k in r[0] if k not in l[0]], left=len(l[0]), right=len(r[0]), off=-l[1] - r[1], th=(l[2], r[2]), template=(l[3], r[3])) for l in best["left"] for r in best["right"]]
    return sorted(out, key=lambda c: (abs(len(set(ids[c["idx"]])) - 24), abs(len(c["idx"]) - 30), -sum(c["th"])))


# ---------------------------------------------------------------- questionnaires (sourcedata)
RELAX = ["Felt Inner Peace", "More patient and calm", "Felt Well", "Breathing was comfortable"]
HINDER = ["Difficulty to Relax", "Awareness wandering", "Felt drowsy", "Bored", "Felt Relieved"]
OTHER = ["Depth of Meditation", "Thought density"]
POST_SHEET = {"CTR": ("CTR.xls", "Post-session"), "HYT": ("HT.xls", "Feuille13"), "ISY": ("SNY.xls", "Post-session"), "VIP": ("VIP.xls", "Post-session")}
_BOOK = {}


def sheet(files, book, name):
    if book not in _BOOK:
        b = io.BytesIO(fetch(files["sourcedata/" + book]["urls"][0]))
        _BOOK[book] = pd.read_excel(b, sheet_name=None, header=None, engine="odf" if book.endswith("ods") else "xlrd")
    return _BOOK[book][name]


def items(t, group, names=RELAX + HINDER + OTHER):
    """The named items of a sheet by subject, as numbers, with the block each row is about where given."""
    h = [str(x) for x in t.iloc[1]]; d = pd.DataFrame({n: pd.to_numeric(t.iloc[2:, [j for j, x in enumerate(h) if x.startswith(n)][0]], errors="coerce")
                                                     for n in names if any(x.startswith(n) for x in h)})
    d.insert(0, "id", [str(s).strip().replace(SHEET_PREFIX[group], group, 1) for s in t.iloc[2:, 0].ffill()]); return d


def post_session(files, ids):
    """Ratings after each block, one row per subject and block ("Meditation", "Thinking")."""
    out = []
    for g, (b, s) in POST_SHEET.items():
        t = sheet(files, b, s); d = items(t, g); d.insert(1, "block", t.iloc[2:, 3].astype(str).str.strip().values); out.append(d)
    d = pd.concat(out); d = d[d.id.isin(ids) & d.block.isin(["Meditation", "Thinking"])]
    return d.drop_duplicates(["id", "block"]).set_index(["id", "block"]).sort_index()


def habitual_depth(files, ids):
    """Habitual depth of meditation as written in "Meditation Practice Bkgrnd"."""
    out = {}
    for g, (b, _) in POST_SHEET.items():
        t = sheet(files, b, "Meditation Practice Bkgrnd"); j = [j for j, x in enumerate(t.iloc[1]) if str(x).startswith("Depth of medit")][0]
        out.update({str(s).strip().replace(SHEET_PREFIX[g], g, 1): v for s, v in zip(t.iloc[2:, 0], t.iloc[2:, j])})
    return pd.Series({i: out.get(i) for i in ids})
