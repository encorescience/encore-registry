"""Loading and measures for DANDI:001069 (Connolly et al. 2024, doi:10.1371/journal.pone.0307906).

The files hold raw traces only: no seizure times, no pattern labels, and every electrode location is
"unknown". What the paper's analysis needs beyond the traces is rebuilt here, and each rebuilt part is
an ASSUMPTION of this entry, marked as such below:

- marks: `mark` finds seizures with an explicit rule. The paper marked them by hand "based on
  electrophysiological signal" (Methods 2.5.1) and gives no rule.
- electrodes and rings: `layout` reads them from the channel numbers. The paper describes two electrodes
  of 12 contacts, 4 rings of 3 segments (Methods 2.4).
- which electrode is in the hippocampus (HPC) and which in the substantia nigra (SN): `HPC_PARITY`.

From the paper or the claims file (items M1 to M7 of the criterion of fig2e-hpc-power-onset): the
bipolar signal, the periods, the spectra, the bands and the tests. No random numbers are drawn.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

from multiprocessing import get_context

import h5py
import numpy as np
import remfile
import requests
from scipy import integrate, signal, special, stats

DANDISET_ID = "001069"
DANDISET_VERSION = "0.240621.2139"
API = "https://api.dandiarchive.org/api"

FS = 2000                                   # Hz, Methods 2.4; checked against the files' clock times in the notebook
BANDS = {"1-7": (1, 7), "8-12": (8, 12), "13-25": (13, 25)}      # Hz, Methods 2.5.3
PERIODS = ["pre-ictal", "onset", "offset", "post-ictal"]
PERIOD_S = 3.0                              # s, Methods 2.5.3 and claims item M2
WIN_S, SHIFT_S = 1.0, 0.25                  # s, Methods 2.5.3
TAPERS = {"3/5": (3, 5), "2/3": (2, 3)}     # time-bandwidth / tapers, claims item M3
PAD_S = 4.0                                 # s kept on each side of a mark: a period plus half a window

# ASSUMPTION. sub-KP (male, 9 channels) is NHP 1 and sub-Dory (female, 30 neural channels) is NHP 2: only
# NHP 2 had a chronic lead and ECoG contacts (Methods 2.2), and only sub-Dory has channels beyond 33 to 56.
ANIMAL = {"KP": "NHP 1", "Dory": "NHP 2"}
# ASSUMPTION. Parity of the channel numbers of the HPC electrode, chosen because that electrode has the
# larger ictal signal (penicillin was injected in the HPC). The notebook shows how well that holds, and runs
# the exchanged assignment too.
HPC_PARITY = {"KP": 1, "Dory": 0}
# Contact on which seizures are marked. sub-KP: chan39, the odd-numbered contact that is usable in all four
# recordings. sub-Dory: chan5, the contact outside the two electrodes whose signal grows most in the seizures in
# five of its six recordings.
MARK_ON = {"KP": "chan39", "Dory": "chan5"}

# ASSUMPTION: the marking rule. RMS of the 5-45 Hz signal in 0.25 s bins; a bin is active above
# `threshold` times the recording's median bin; active bins separated by at most `gap` s are joined; a
# seizure is a joined run of at least `shortest` s with at least 70% active bins. The variants show how the
# results depend on it. chan5 may be a contact of the chronic HPC lead or an ECoG contact over SI: nothing in
# the files tells them apart.
MARKING = {"main": dict(threshold=4.0, shortest=10.0), "threshold 2": dict(threshold=2.0, shortest=10.0),
           "threshold 3": dict(threshold=3.0, shortest=10.0), "threshold 6": dict(threshold=6.0, shortest=10.0),
           "shortest 5 s": dict(threshold=4.0, shortest=5.0)}
# The main marks with every start moved this many seconds earlier, in case the rule marks a gradual start late.
EARLIER = (1, 2, 3, 4, 5)
BIN_S, GAP_S, MIN_ACTIVE = 0.25, 0.75, 0.70
LIVE_R = 0.5                                # correlation that joins two contacts of an electrode (`live_contacts`)


def assets():
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=100"
    reply = requests.get(url, timeout=60)
    reply.raise_for_status()
    return sorted(reply.json()["results"], key=lambda a: a["path"])


def open_nwb(asset):
    return h5py.File(remfile.File(f"{API}/assets/{asset['asset_id']}/download/"), "r")


def text(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def number(name):
    return int(name[4:])


def at_limit(x):
    """1 where an int16 sample is at the limit of the converter."""
    return ((x == 32767) | (x <= -32767)).astype(np.uint8)


def ring(name):
    """Ring 0 to 3 of a contact of a 12-contact electrode: channels 33 to 56, odd and even numbers being the
    two electrodes, three consecutive contacts of an electrode per ring (ASSUMPTION; sub-KP stores one channel
    in six, one per ring, and correlation falls with ring distance)."""
    return (number(name) - 33) // 6


def mark(trace, fs, threshold, shortest):
    """Seizures of one trace as (start s, end s) and the active fraction of each candidate run."""
    sos = signal.butter(3, [5, 45], "bandpass", fs=fs, output="sos")
    x = signal.sosfiltfilt(sos, trace)
    n = int(BIN_S * fs)
    rms = np.sqrt((x[: len(x) // n * n].reshape(-1, n) ** 2).mean(1))
    active = np.flatnonzero(rms > threshold * np.median(rms))
    if not len(active):
        return [], []
    runs = np.split(active, np.flatnonzero((np.diff(active) - 1) * BIN_S > GAP_S) + 1)
    events, sparse = [], []
    for run in runs:
        start, end = run[0] * BIN_S, (run[-1] + 1) * BIN_S
        if end - start >= shortest:
            fraction = len(run) / (run[-1] - run[0] + 1)
            (events if fraction >= MIN_ACTIVE else sparse).append((float(start), float(end), float(fraction)))
    return events, sparse


def live_contacts(corr, names, parity):
    """Contacts of one electrode that record tissue: the largest group joined by |r| >= LIVE_R."""
    idx = [i for i, c in enumerate(names) if c.startswith("chan") and number(c) >= 33 and number(c) % 2 == parity]
    left, best = set(idx), []
    while left:
        group, todo = set(), [left.pop()]
        while todo:
            a = todo.pop()
            group.add(a)
            near = [b for b in left if abs(corr[a, b]) >= LIVE_R]
            left -= set(near)
            todo += near
        best = max(best, sorted(group), key=len)
    return best


def load_recording(asset):
    """Stream one file and reduce it to its marks, contact statistics and the traces around each mark."""
    f = open_nwb(asset)
    series = f["acquisition/ElectricalSeries"]
    data = series["data"]
    electrodes = f["general/extracellular_ephys/electrodes"]
    names = [text(c) for c in electrodes["channel_name"][:]]
    neural = [i for i, c in enumerate(names) if c.startswith("chan")]
    scale = data.attrs["conversion"] * (series["channel_conversion"][:] if "channel_conversion" in series
                                        else np.ones(len(names)))
    n = data.shape[0]
    x = np.empty((n, len(neural)), np.int16)
    step = data.chunks[0]
    for s in range(0, n, step):
        x[s:s + step] = data[s:s + step][:, neural]
    names_n = [names[i] for i in neural]
    uv = (scale[neural] * 1e6).astype(np.float64)

    slow = np.concatenate([x[s:s + 200000][: len(x[s:s + 200000]) // 20 * 20].reshape(-1, 20, x.shape[1]).mean(1)
                           for s in range(0, n, 200000)])                     # 100 Hz
    blocks = [np.corrcoef(np.diff(slow[s:s + 10000], axis=0).T) for s in range(0, len(slow) - 1000, 10000)]
    corr = np.nanmedian(blocks, 0)
    count, total, square = n, np.zeros(x.shape[1]), np.zeros(x.shape[1])
    kept, total_kept, square_kept = np.zeros(x.shape[1]), np.zeros(x.shape[1]), np.zeros(x.shape[1])
    for s in range(0, n, 200000):
        b = x[s:s + 200000].astype(np.float64)
        total += b.sum(0)
        square += (b ** 2).sum(0)
        inside = at_limit(x[s:s + 200000]) == 0
        kept += inside.sum(0)
        total_kept += (b * inside).sum(0)
        square_kept += (b ** 2 * inside).sum(0)
    mean = total / count
    sd = np.sqrt(square / count - mean ** 2)
    sd_kept = np.sqrt(square_kept / kept - (total_kept / kept) ** 2)          # without the samples at the ADC limit

    subject = text(f["general/subject/subject_id"][()])
    trace = slow[:, names_n.index(MARK_ON[subject])]
    marks = {k: mark(trace, 100, **v) for k, v in MARKING.items()}
    for k in EARLIER:
        marks[f"start {k} s earlier"] = [(start - k, end, a) for start, end, a in marks["main"][0]], []
    cuts, extracts = {}, {}
    pad = int(PAD_S * FS)
    for events, _ in marks.values():
        for start, end, _ in events:
            if start < PAD_S or end + PAD_S > n / FS:
                continue
            for t in (start, end):
                c = int(t * FS)
                cuts[t] = x[c - pad:c + pad].copy()
            own = x[int((start - PERIOD_S) * FS):int((end + PERIOD_S) * FS)].astype(np.float64)
            extracts[(start, end)] = (own.mean(0), own.std(0))
    return dict(
        path=asset["path"], session=text(f["general/session_id"][()]), subject=subject, animal=ANIMAL[subject],
        sex=text(f["general/subject/sex"][()]), start=text(f["session_start_time"][()]), minutes=n / FS / 60,
        rate=float(series["starting_time"].attrs["rate"]), unit=text(data.attrs["unit"]), all_names=names,
        names=names_n, uv=uv, uv_range=(float((x.min(0) * uv).min()), float((x.max(0) * uv).max())),
        clipped=dict(zip(names_n, (count - kept).astype(int).tolist())), sd_kept=sd_kept,
        locations=sorted({text(v) for v in electrodes["location"][:]}),
        electrode_columns=[text(c) for c in electrodes.attrs["colnames"]],
        electrode_groups=sorted(k for k in f["general/extracellular_ephys"] if k != "electrodes"),
        acquisition=sorted(f["acquisition"]), processing=sorted(f["processing"]), intervals="intervals" in f,
        session_description=text(f["session_description"][()]),
        corr=corr, mean=mean, sd=sd, marks=marks, cuts=cuts, extracts=extracts, slow=slow.astype(np.float32))


def load_all(processes=4):
    todo = sorted(assets(), key=lambda a: -a["size"])
    with get_context("fork").Pool(processes) as pool:
        out = pool.map(load_recording, todo, chunksize=1)
    return sorted(out, key=lambda r: (r["animal"], r["session"]))


def rings_used(rec, parity, live_only=True):
    """Contacts (column indices) of the top and bottom ring of an electrode: the outermost rings that have a
    live contact, or, with live_only False, rings 0 and 3 with every stored contact."""
    if live_only:
        idx = live_contacts(rec["corr"], rec["names"], parity)
    else:
        idx = [i for i, c in enumerate(rec["names"]) if number(c) >= 33 and number(c) % 2 == parity]
    rings = [ring(rec["names"][i]) for i in idx]
    return ([i for i, r in zip(idx, rings) if r == min(rings)], [i for i, r in zip(idx, rings) if r == max(rings)])


def bipolar(cut, rec, mean, sd, pair):
    """Claims item M1: each contact normalized, a ring's contacts averaged, bottom ring subtracted from top."""
    top, bottom = ((((cut[:, c].astype(np.float64)) - mean[c]) / sd[c]).mean(1) for c in pair)
    return top - bottom


def tapered(x, taper):
    """Chronux mtfftc: DPSS tapers times sqrt(Fs), FFT padded to the next power of two (pad = 0), over Fs."""
    nw, k = TAPERS[taper]
    n = x.shape[-1]
    w = signal.windows.dpss(n, nw, k) * np.sqrt(FS)
    nfft = 2 ** int(np.ceil(np.log2(n)))
    freq = np.fft.rfftfreq(nfft, 1 / FS)
    keep = freq <= 30
    return freq[keep], np.fft.rfft(x[..., None, :] * w, nfft, axis=-1)[..., keep] / FS


def period_windows(cut, first, windows):
    """1 s windows of a period that begins `first` s from the mark. windows: "inside" (9, wholly inside the
    3 s) or "centre" (12, centres in the 3 s), claims item M4."""
    starts = np.arange(0, 2.01, SHIFT_S) if windows == "inside" else np.arange(0, 3, SHIFT_S) - WIN_S / 2
    i0 = [int(round((PAD_S + first + s) * FS)) for s in starts]
    return np.stack([cut[i:i + int(WIN_S * FS)] for i in i0])


def coherence_floor(taper):
    """Mean coherence magnitude of two independent Gaussian signals with K tapers, gamma(3/2) gamma(K) /
    gamma(K + 1/2): the squared magnitude is then Beta(1, K - 1) distributed."""
    k = TAPERS[taper][1]
    return float(special.gamma(1.5) * special.gamma(k) / special.gamma(k + 0.5))


def spectra(a, b, taper, windows):
    """Band means for the four periods from the bipolar traces around the start and the end mark.
    a, b: (trace at start, trace at end) of two signals. Returns power a, power b, coherence, each [4, 3]."""
    out = np.empty((3, 4, 3))
    for p, (which, first) in enumerate([(0, -PERIOD_S), (0, 0.0), (1, -PERIOD_S), (1, 0.0)]):
        freq, ja = tapered(period_windows(a[which], first, windows), taper)
        _, jb = tapered(period_windows(b[which], first, windows), taper)
        sa, sb = (np.abs(ja) ** 2).mean(1), (np.abs(jb) ** 2).mean(1)
        coh = np.abs((np.conj(ja) * jb).mean(1)) / np.sqrt(sa * sb)
        for k, (lo, hi) in enumerate(BANDS.values()):
            m = (freq >= lo) & (freq <= hi)
            out[:, p, k] = sa[:, m].mean(), sb[:, m].mean(), coh[:, m].mean()
    return out


def traces(recordings, marking="main", norm="recording", hpc="electrode", swap=(), live_only=True):
    """One row per seizure: animal, session, start, end, and the HPC and the SN signal, each as the pair of
    traces around the start and the end mark. swap: the animals for which the HPC and SN electrodes are
    exchanged. hpc="lead": chan5 stands for the chronic lead of NHP 2 (ASSUMPTION: it is the contact
    outside the two 12-contact electrodes that shows the seizures most clearly, and it could be an ECoG contact instead)."""
    for rec in recordings:
        parity = HPC_PARITY[rec["subject"]]
        parity = 1 - parity if rec["animal"] in swap else parity
        pair_h, pair_s = rings_used(rec, parity, live_only), rings_used(rec, 1 - parity, live_only)
        for start, end, _ in rec["marks"][marking][0]:
            if (start, end) not in rec["extracts"]:
                continue
            mean, sd = (rec["mean"], rec["sd"]) if norm == "recording" else rec["extracts"][(start, end)]
            cuts = rec["cuts"][start], rec["cuts"][end]
            sn = [bipolar(c, rec, mean, sd, pair_s) for c in cuts]
            if hpc == "lead" and rec["animal"] == "NHP 2":
                i = rec["names"].index("chan5")
                h = [(c[:, i].astype(np.float64) - mean[i]) / sd[i] for c in cuts]
            else:
                h = [bipolar(c, rec, mean, sd, pair_h) for c in cuts]
            yield rec["animal"], rec["session"], start, end, h, sn


def measure(recordings, taper="3/5", windows="inside", **choices):
    """One row per seizure: animal, session, start, end, and HPC power, SN power and coherence [3, 4, 3].
    choices: the arguments of `traces`."""
    return [(*row, spectra(h, sn, taper, windows)) for *row, h, sn in traces(recordings, **choices)]


def mismatched_coherence(recordings, taper="3/5"):
    """Coherence [seizure, 4, 3] per animal of the HPC signal of each seizure with the SN signal of the next
    seizure of that animal: a floor for signals with these spectra that do not share a source in time."""
    rows = list(traces(recordings))
    out = {}
    for animal in ("NHP 1", "NHP 2"):
        own = [r for r in rows if r[0] == animal]
        out[animal] = np.stack([spectra(a[4], b[5], taper, "inside")[2] for a, b in zip(own, own[1:] + own[:1])])
    return out


# --- tests (claims items M6 and M7) ---------------------------------------------------------------------

def dunnett_p(q, m, df):
    """Two-sided p of Dunnett's test for |q|, m comparisons with one control in a balanced design, by
    numerical integration (scipy's own function draws random numbers). df = inf for ranks."""
    z = np.linspace(-9, 9, 1201)
    phi = stats.norm.pdf(z)

    def inside(c):
        c = np.sqrt(2) * np.atleast_1d(c)[:, None]
        return integrate.simpson(phi * (special.ndtr(z + c) - special.ndtr(z - c)) ** m, x=z, axis=1)
    q = abs(q)
    if np.isinf(df):
        return float(np.clip(1 - inside(q)[0], 0, 1))
    s = np.linspace(1e-6, 1 + 8 / np.sqrt(2 * df), 401)
    dens = stats.chi.pdf(s * np.sqrt(df), df) * np.sqrt(df)
    return float(np.clip(1 - integrate.simpson(dens * inside(q * s), x=s), 0, 1))


def friedman(values):
    """values [seizure, 4]: Friedman p, and against pre-ictal the p of Dunnett's test on within-seizure
    ranks and on values, and of Tukey's test on ranks (the variant named in the legends)."""
    n, k = values.shape
    ranks = stats.rankdata(values, axis=1)
    diff = ranks.mean(0)[1:] - ranks.mean(0)[0]
    se = np.sqrt(k * (k + 1) / (6 * n))
    resid = values - values.mean(1, keepdims=True) - values.mean(0) + values.mean()
    df = (n - 1) * (k - 1)
    dv = values.mean(0)[1:] - values.mean(0)[0]
    sev = np.sqrt(2 * (resid ** 2).sum() / df / n)
    return dict(friedman=float(stats.friedmanchisquare(*values.T).pvalue), direction=np.sign(diff), change=dv,
                ranks=np.array([dunnett_p(d / se, k - 1, np.inf) for d in diff]),
                values=np.array([dunnett_p(d / sev, k - 1, df) for d in dv]),
                tukey=np.array([float(stats.studentized_range.sf(abs(d) / se * np.sqrt(2), k, np.inf)) for d in diff]))


SIGNALS = ["HPC", "SN", "HPC/SN"]
_recordings = None


def _one(setting):
    rows = measure(_recordings, **setting)
    out = {}
    for animal in ("NHP 1", "NHP 2"):
        x = np.stack([r[4] for r in rows if r[0] == animal])
        for s, name in enumerate(SIGNALS):
            for b, band in enumerate(BANDS):
                out[animal, name, band] = dict(friedman(x[:, s, :, b]), means=x[:, s, :, b].mean(0),
                                               sem=stats.sem(x[:, s, :, b], axis=0), n=len(x))
    return out


def run(recordings, settings, processes=4):
    """`measure` and `friedman` for each setting (a dict of measure's arguments), in parallel."""
    global _recordings
    _recordings = recordings
    with get_context("fork").Pool(processes) as pool:
        return pool.map(_one, settings, chunksize=1)
