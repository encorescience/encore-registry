"""Loading and measures for Liao & Kleinfeld (2023) on DANDI:000540.

Where each parameter comes from:

- The column layout of the 36-column table, the EMG channel of each rat, the
  session names (d: head and torso sensors, h: head sensor only) and the
  processing steps marked "code" are from the authors' analysis code,
  https://github.com/Rhythm-n-Rodents/CURBIO_SL_DK at commit
  876c6f1b0108b4490869f44f76e19ba4ea8867b8 (README and Scripts/), which the
  dandiset's description links. The NWB files carry no column names.
- The sensor delay of 0.0095 s, applied to columns 9 to 35, is from the code
  (every figure script calls SM_data_time_shift(data, 9:35, 0.0095, 2000)).
- The usable samples are the dandiset's behavioral booleans: column 3
  ("Usable AND Head-Torso") for d sessions and column 1 ("Usable") for h
  sessions, as the figure scripts choose them.
- Inspiration onsets follow sniffutil_getrespinflections_findpeaks.m and
  sniffutil_getxpct_risetimes.m (code; STAR Methods, "Data analysis": the 10%
  rise time from a trough of the Hilbert-transformed thermocouple signal).
- A sniff cycle belongs to a state when every sample from its onset to the
  next onset is usable and in the state (SM_breathingBevConstraint.m, code;
  claims file, opening comment S, reading a). Foraging is head pitch below
  -16.5 degrees, rearing above 43.5 degrees (Figure 1F; code).
- Spectra and coherence are multitaper estimates as in Chronux coherencyc with
  trialave (STAR Methods name Chronux), over non-overlapping segments of
  usable samples (SM_seg4Chronux_alwbool_normfunc.m, code). The confidence
  level is Chronux's: sqrt(1 - p**(1/(dof - 1))) with dof = 2 * tapers *
  segments and p = 0.05.
- Signals are kept at 500 Hz (every fourth sample of the 2 kHz table). The
  envelopes, breathing and movement signals were low-passed at 50 Hz or less
  by the authors, so nothing above 250 Hz is lost; onset times are then
  resolved to 2 ms. This is a standard choice for speed.
"""

import hashlib
import io
import json
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import pandas as pd
import remfile
from scipy import signal as ss

DANDISET = "000540"
VERSION = "0.230515.0530"
CODE_REPO = "https://github.com/Rhythm-n-Rodents/CURBIO_SL_DK"
CODE_COMMIT = "876c6f1b0108b4490869f44f76e19ba4ea8867b8"
API = "https://api.dandiarchive.org/api"

RATE_TABLE = 2000          # Hz, data_36columns starting_time rate
DEC = 4                    # keep every 4th sample
RATE = RATE_TABLE // DEC   # 500 Hz
SHIFT = round(0.0095 * RATE_TABLE)  # 19 samples at 2 kHz (code)
FORAGE_MAX, REAR_MIN = -16.5, 43.5  # degrees (Figure 1F)

# 0-based columns of the 36-column table (code README, "Details of the data format")
COL = dict(time=0, emg1=2, emg2=3, emg3=4, emg4=5, hyaw=8, hpitch=9, hroll=10,
           tyaw=17, hyvel=26, hpvel=27, hrvel=28, htyvel=32, breath=35)

# The channel the figure scripts use per muscle: (rat, 1-based column, session type);
# figure_5_B.m (neck) and figure_5_D.m (orofacial)
FIG5_CHANNELS = {
    "SM": [("SLR110", 4, "d"), ("SLR111", 4, "d"), ("SLR114", 4, "h"), ("SLR119", 3, "h"), ("SLR122", 4, "h"), ("SLR123", 6, "h"), ("SLR124", 6, "h")],
    "CM": [("SLR107", 3, "h"), ("SLR108", 3, "d"), ("SLR110", 3, "d"), ("SLR111", 3, "d"), ("SLR119", 4, "h"), ("SLR122", 5, "h"), ("SLR123", 3, "h"), ("SLR124", 3, "h")],
    "CT": [("SLR096", 3, "h"), ("SLR097", 6, "h"), ("SLR102", 5, "d"), ("SLR103", 5, "d"), ("SLR105", 5, "d"), ("SLR106", 5, "d"), ("SLR119", 5, "h"),
           ("SLR120", 4, "h"), ("SLR121", 4, "h"), ("SLR122", 6, "h"), ("SLR123", 4, "h")],
    "SP": [("SLR094", 5, "h"), ("SLR096", 5, "h"), ("SLR097", 5, "h"), ("SLR112", 3, "d"), ("SLR113", 3, "d"), ("SLR115", 4, "h"), ("SLR119", 6, "h"),
           ("SLR120", 5, "h"), ("SLR121", 5, "h"), ("SLR124", 4, "h")],
    "BC": [("SLR112", 5, "d"), ("SLR113", 6, "d"), ("SLR115", 6, "h"), ("SLR120", 6, "h"), ("SLR121", 6, "h"), ("SLR123", 5, "h"), ("SLR124", 5, "h")],
    "DN": [("SLR116", 5, "h"), ("SLR117", 5, "h"), ("SLR120", 3, "h"), ("SLR121", 3, "h"), ("SLR122", 3, "h"), ("SLR099", 6, "h"), ("SLR100", 4, "h")],
    "VI": [("SLR116", 3, "h"), ("SLR117", 3, "h"), ("SLR099", 3, "h"), ("SLR125", 3, "h"), ("SLR126", 3, "h")],
    "NL": [("SLR099", 4, "h"), ("SLR125", 5, "h"), ("SLR126", 5, "h")],
}

# EMG channel of columns 3 to 6 per rat (code README, Appendix)
EMG_MAP = {
    "SLR094": "RSP RSP LSP LSP", "SLR096": "RCT RSP LSP LCT", "SLR097": "RCT RSP LSP LCT",
    "SLR099": "LVI LNL RNL RDN", "SLR100": "LNS LDN RDN RDN", "SLR102": "RCT RCT LCT LCT",
    "SLR103": "RCT RCT LCT LCT", "SLR105": "RCT RCT LCT LCT", "SLR106": "RCT RCT LCT LCT",
    "SLR107": "LCM N/A N/A RCM", "SLR108": "LCM N/A RCM N/A", "SLR110": "LCM LSM RCM RSM",
    "SLR111": "LCM LSM RCM RSM", "SLR112": "RSP RBC LBC LSP", "SLR113": "RSP LSP RBC LBC",
    "SLR114": "RSM RSM LSM LSM", "SLR115": "RSP LSP RBC LBC", "SLR116": "LVI RVI LDN RDN",
    "SLR117": "LVI RVI LDN RDN", "SLR119": "LSM LCM LCT LSP", "SLR120": "LDN LCT LSP LBC",
    "SLR121": "LDN LCT LSP LBC", "SLR122": "LDN LSM LCM LCT", "SLR123": "LCM LCT LBC LSM",
    "SLR124": "LCM LSP LBC LSM", "SLR125": "LVI RVI LNL RNL", "SLR126": "LVI RVI LNL RNL",
}
EMG_MAP = {k: v.split() for k, v in EMG_MAP.items()}
NECK = ["SM", "CM", "CT", "SP", "BC"]
FACE = ["VI", "NL", "DN"]


def _get(url):
    with urllib.request.urlopen(url) as r:
        return r.read()


def list_assets():
    """All assets of the pinned version, from the DANDI API."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        page = json.loads(_get(url))
        out += page["results"]
        url = page["next"]
    return out


def session_table():
    """One row per NWB file, with the code's session name (d or h and index)."""
    names = pd.read_csv(io.BytesIO(_get(
        f"https://raw.githubusercontent.com/Rhythm-n-Rodents/CURBIO_SL_DK/{CODE_COMMIT}/nwb2mat/nwb_filenames.csv")))
    assets = [a for a in list_assets() if a["path"].endswith(".nwb")]
    rows = []
    for a in assets:
        sub = a["path"].split("/")[0][4:]
        obj = a["path"].split("_obj-")[1].split("_")[0] if "_obj-" in a["path"] else "<NONE>"
        date = a["path"].split("_ses-")[1][:8]
        rows.append(dict(subject=sub, obj=obj, date=date, path=a["path"], asset_id=a["asset_id"], size=a["size"]))
    df = pd.DataFrame(rows)
    names = names.rename(columns={"subject_id": "subject", "nwb_object_id": "obj"})
    names["date"] = names["session_start_time"].str.replace("-", "")
    df = df.merge(names[["subject", "obj", "date", "session_id"]], on=["subject", "obj", "date"], how="left")
    df["rec"] = df["session_id"].str.split("_").str[-1]
    df["rec_type"] = df["rec"].str[0]
    return df.sort_values(["subject", "rec_type", "path"]).reset_index(drop=True)


def s3_url(asset_id):
    req = urllib.request.Request(f"{API}/assets/{asset_id}/download/", headers={"Range": "bytes=0-0"})
    with urllib.request.urlopen(req) as r:
        return r.url


def _parse_pairs(s):
    return [x.strip() for x in s.split("|") if x.strip()]


def _range(url, a, b):
    req = urllib.request.Request(url, headers={"Range": f"bytes={a}-{b - 1}"})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                out = r.read()
            if len(out) == b - a:
                return out
        except OSError:
            if attempt == 4:
                raise
    raise IOError(f"short read {url} {a} {b}")


def read_contiguous(url, ds, threads=16, step=16 * 2 ** 20):
    """Read an uncompressed, contiguous HDF5 dataset with parallel HTTP range
    requests on its byte range (streamed into memory; nothing is written)."""
    off, nb = ds.id.get_offset(), ds.id.get_storage_size()
    parts = [(off + i, off + min(i + step, nb)) for i in range(0, nb, step)]
    with ThreadPoolExecutor(threads) as ex:
        bufs = list(ex.map(lambda p: _range(url, *p), parts))
    return np.frombuffer(b"".join(bufs), dtype=ds.dtype).reshape(ds.shape)


def load_session(row):
    """Stream one NWB file and reduce it to what the analyses use (500 Hz)."""
    url = s3_url(row["asset_id"])
    f = h5py.File(remfile.File(url), "r")
    ds = f["processing/data_36columns/data_36columns/data_36columns/data"]
    assert ds.chunks is None and ds.compression is None
    d = read_contiguous(url, ds)
    b = f["processing/behavioral_booleans/analysis/analysis/data"][:]
    n_raw = d.shape[0]
    # sensor delay (code): columns 9..35 (1-based) advanced by 19 samples
    n = n_raw - SHIFT
    b = b[:n].astype(bool)
    use = b[:, 2] if row["rec_type"] == "d" else b[:, 0]
    out = {k: (d[SHIFT:, c] if 8 <= c < 35 else d[:n, c])[::DEC].astype(np.float32)
           for k, c in COL.items() if not (k.startswith("emg") and row["subject"] not in EMG_MAP)}
    out["breath_md5"] = hashlib.md5(np.ascontiguousarray(d[:, 35]).tobytes()).hexdigest()
    out["col_std"] = d.std(axis=0)
    del d
    out["use"] = use[::DEC]
    out["use0"] = b[::DEC, 0]  # "Usable" alone; the EMG figure scripts use it for d sessions too
    out["n_raw"] = n_raw
    out["n_bool"] = b.shape[0] + SHIFT
    out["notes"] = f["general/notes"][()].decode()
    out["stimulus"] = f["general/stimulus"][()].decode()
    out["subject_description"] = f["general/subject/description"][()].decode()
    out["weight"] = f["general/subject/weight"][()].decode()
    out["ellipse"] = f["acquisition/ImageSeries"].attrs.get("comments", "")
    out["video_rate"] = float(f["acquisition/ImageSeries/starting_time"].attrs["rate"])
    out["table_rate"] = float(f["processing/data_36columns/data_36columns/data_36columns/starting_time"].attrs["rate"])
    out["dlc"] = f["processing/torso_dlc/torso_dlc/torso_dlc/data"][:] if "processing/torso_dlc" in f else None
    rs = f["processing/raw_sensor_data/raw_sensor_data/raw_sensor_data/data"]
    out["raw_sensor_shape"] = rs.shape
    lc = f["processing/raw_labchart_data/raw_labchart_data/raw_labchart_data"]
    out["labchart_rate"] = float(lc["starting_time"].attrs["rate"])
    out["labchart_unit"] = lc["data"].attrs["unit"]
    pct = f["processing/signal_percentiles/processing/processing/data"][:]
    out["pct"] = {p[0].decode(): float(p[1]) for p in pct}
    out.update({k: row[k] for k in ["subject", "rec", "rec_type", "path"]})
    f.close()
    return out


def load_all(table, workers=2, progress=None):
    """Load every row of the table, in parallel threads; returns a list of dicts."""
    rows = table.to_dict("records")
    with ThreadPoolExecutor(workers) as ex:
        res = []
        for i, r in enumerate(ex.map(load_session, rows)):
            res.append(r)
            if progress and (i + 1) % progress == 0:
                print(f"loaded {i + 1}/{len(rows)}", flush=True)
    return res


def video_annotations(s):
    """(video boundary start, end), list of unusable (start, end) frames, trials."""
    parts = _parse_pairs(s["notes"])[1:]
    vb, bad = None, []
    for p in parts:
        name, a, b = [x.strip() for x in p.split(",")]
        if name == "Video Boundary":
            vb = (int(a), int(b))
        else:
            bad.append((name, int(a), int(b)))
    trials = []
    for p in _parse_pairs(s["stimulus"])[1:]:
        v = p.split(",")
        if v[0].strip() != "nan":
            trials.append([float(x) for x in v])
    return vb, bad, np.array(trials).reshape(-1, 6)


# ---------------------------------------------------------------- breathing

def inspiration_onsets(br):
    """Onsets (sample indices) and peaks, as sniffutil_getrespinflections_findpeaks.m
    and sniffutil_getxpct_risetimes.m (10% rise time) do (code)."""
    br = np.asarray(br, float)
    reset = np.diff(np.angle(ss.hilbert(-br)))
    rp = np.flatnonzero(reset < -np.pi)
    valleys = np.array([rp[i] + np.argmin(br[rp[i]:rp[i + 1] + 1]) for i in range(len(rp) - 1)], int)
    peaks = np.array([valleys[i] + np.argmax(br[valleys[i]:valleys[i + 1] + 1]) for i in range(len(valleys) - 1)], int)
    v = valleys[:-1]
    thr = br[v] + 0.1 * (br[peaks] - br[v])
    onsets = np.array([v[i] + np.argmax(br[v[i]:peaks[i] + 1] >= thr[i]) for i in range(len(v))], int)
    return onsets, peaks


def cycles(onsets, allowed):
    """Cycles (onset, length) whose every sample is allowed (SM_breathingBevConstraint.m)."""
    on = onsets[:-1]
    ln = np.diff(onsets)
    cs = np.concatenate([[0], np.cumsum(~allowed)])
    ok = (on + ln < len(allowed)) & (cs[np.minimum(on + ln + 1, len(allowed))] - cs[on] == 0)
    return on[ok], ln[ok]


# ---------------------------------------------------------------- spectra

def segments(allowed, seglen):
    """Start indices of non-overlapping all-allowed segments, scanning as
    SM_seg4Chronux_alwbool_normfunc.m does (code)."""
    starts = []
    cs = np.concatenate([[0], np.cumsum(~allowed)])
    cur, n = 0, len(allowed)
    while cur <= n - seglen:
        if not allowed[cur]:
            cur += 1
            continue
        if cs[cur + seglen] - cs[cur] == 0:
            starts.append(cur)
            cur += seglen
        else:
            bad = np.flatnonzero(~allowed[cur:cur + seglen])
            cur = cur + bad[-1] + 1
    return np.array(starts, int)


_TAPERS = {}


def tapers(n, nw, k):
    key = (n, nw, k)
    if key not in _TAPERS:
        _TAPERS[key] = ss.windows.dpss(n, nw, k) * np.sqrt(RATE)  # Chronux scaling
    return _TAPERS[key]


def taper_ffts(x, nw, k, nfft):
    """x: (segments, n). Returns (segments, k, nfft//2+1) tapered FFTs."""
    x = x - x.mean(axis=1, keepdims=True)
    t = tapers(x.shape[1], nw, k)
    return np.fft.rfft(x[:, None, :] * t[None], n=nfft, axis=-1) / RATE


def zscore_rows(a):
    """Each segment minus its mean, over its SD (normTime 'after', devideStd true; code)."""
    a = a - a.mean(axis=1, keepdims=True)
    sd = a.std(axis=1, ddof=1, keepdims=True)
    return a / np.where(sd > 0, sd, 1)


class CrossSpec:
    """Accumulates trial-averaged multitaper auto and cross spectra (Chronux
    coherencyc, trialave=1) over segments from any number of sessions."""

    def __init__(self, seconds, halfband, k):
        self.n = int(round(seconds * RATE))
        self.nw = seconds * halfband
        self.k = k
        self.nfft = 2 ** int(np.ceil(np.log2(self.n)))
        self.f = np.fft.rfftfreq(self.nfft, 1 / RATE)
        self.s1 = 0.0
        self.s2 = 0.0
        self.s12 = 0.0
        self.m = 0

    def add(self, x, y, starts, y_points=False):
        """y_points: y is a 0/1 train of events (inspiration onsets), entered as a
        point process, mean-subtracted per segment and not z-scored, as Chronux
        coherencycpb treats binned spike counts (claims file, opening comment C,
        reading b)."""
        if len(starts) == 0:
            return
        idx = starts[:, None] + np.arange(self.n)[None]
        X = taper_ffts(zscore_rows(np.asarray(x, float)[idx]), self.nw, self.k, self.nfft)
        yy = np.asarray(y, float)[idx]
        Y = taper_ffts(yy if y_points else zscore_rows(yy), self.nw, self.k, self.nfft)
        self.s1 = self.s1 + (np.abs(X) ** 2).sum((0, 1))
        self.s2 = self.s2 + (np.abs(Y) ** 2).sum((0, 1))
        self.s12 = self.s12 + (np.conj(X) * Y).sum((0, 1))  # Chronux: S12 = conj(J1) J2
        self.m += len(starts)

    def result(self):
        """Coherence magnitude, phase, frequencies, confidence level, segments."""
        c = self.s12 / np.sqrt(self.s1 * self.s2)
        dof = 2 * self.k * self.m
        confc = np.sqrt(1 - 0.05 ** (1 / (dof - 1))) if self.m else np.nan
        return dict(C=np.abs(c), phi=np.angle(c), f=self.f, confC=confc, n=self.m,
                    S1=self.s1 / max(self.k * self.m, 1), S2=self.s2 / max(self.k * self.m, 1))


def onset_train(onsets, n):
    """0/1 train with a 1 at each inspiration onset (claims file, opening comment C, reading b)."""
    t = np.zeros(n, np.float32)
    t[onsets[onsets < n]] = 1
    return t


def find_peaks_rule(x, height, prominence):
    """Peaks with a minimum height and prominence (matlab findpeaks; Methods)."""
    p, _ = ss.find_peaks(x, height=height, prominence=prominence)
    return p


def phase_in_cycle(ev, on, ln):
    """Phase (radians, 0..2pi) of each event in the cycle that contains it, NaN
    when none does (SM_target_phaseInCob.m, code)."""
    ev = np.asarray(ev)
    i = np.searchsorted(on, ev, side="right") - 1
    ph = np.full(len(ev), np.nan)
    ok = i >= 0
    ok[ok] &= ev[ok] < on[i[ok]] + ln[i[ok]]
    ph[ok] = 2 * np.pi * (ev[ok] - on[i[ok]]) / ln[i[ok]]
    return ph


def triggered(x, events, half, allowed):
    """Event-triggered snippets (events, 2*half+1), kept when every sample is
    allowed (SM_etat_routine.m, code)."""
    ev = np.asarray(events)
    ev = ev[(ev > half) & (ev < len(x) - half - 1)]
    if len(ev) == 0:
        return np.zeros((0, 2 * half + 1))
    cs = np.concatenate([[0], np.cumsum(~allowed)])
    ok = cs[ev + half + 1] - cs[ev - half] == 0
    ev = ev[ok]
    return np.asarray(x, float)[ev[:, None] + np.arange(-half, half + 1)[None]]


def circmean(a):
    return np.angle(np.nanmean(np.exp(1j * np.asarray(a))))


def wrap(a):
    """Wrap to (-pi, pi]."""
    return -((-np.asarray(a) + np.pi) % (2 * np.pi) - np.pi)
