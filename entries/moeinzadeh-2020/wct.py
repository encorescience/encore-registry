"""Loading and measures for the Wilson Central Terminal ECG Database (PhysioNet wctecgdb).

The dataset is read at a pinned version, 1.0.1 (DOI 10.13026/f73z-an96), from PhysioNet's open
bucket. Every record is a WFDB header (.hea) and a signal file (.dat) with 37 signals at 800 Hz:
18 raw signals (suffix "-Raw"), 18 cleaned ones and the cleaned WCT. Each file is read whole into
memory, its SHA-256 is checked against the version's SHA256SUMS.txt, and the record is parsed with
the wfdb package (pn_dir="wctecgdb/<version>"). Nothing is written to disk.

Where each parameter comes from:

- Lead reconstruction, I = LA - RA, II = LL - RA, III = LL - LA, Vi = UVi - WCT, and the raw WCT
  as the mean of LA-raw, RA-raw and LL-raw: the claims file (table4-correlation), from the
  paper's Introduction and Glossary (Equations (1), (3), (4)).
- Pearson correlation over the whole segment: the claims file (a standard choice it names).
- Sprague and Geers metric, M = sqrt(sum p^2 / sum m^2) - 1, P = arccos(sum m p /
  sqrt(sum m^2 sum p^2)) / pi, C = sqrt(M^2 + P^2), m recorded, p reconstructed: the claims file
  (table4-sprague-geers), from the paper's refs 15 and 16.
- Three beats, peak to peak, relative to lead II: the paper, Section 4, paragraph 3 ("We measured
  the peak to peak amplitudes of limbs' potential for three beats and reported the results in
  respect to lead II") and the Figure 6 legend ("The average of three peak to peak amplitudes").
  The first three complete beats of a segment, and the full-cycle window from the midpoint of the
  preceding RR interval to the midpoint of the following one: the claims file.
- QRS window of R - 60 ms to R + 60 ms (reading (ii) of the claims file): an assumption; the
  paper gives no QRS width. 120 ms is the usual upper limit of a normal QRS duration.
- R peak detection on cleaned lead II (`r_peaks`): a standard choice (a band-pass 5 to 20 Hz
  energy detector with a 250 ms refractory period), checked in the notebook against wfdb's GQRS
  and, beat by beat, by `beat_check`.
- Beat check (`beat_check`, used only for a variant): a beat is kept when its lead II QRS (R +-
  60 ms) correlates at 0.8 or more with the segment's median QRS and the RR intervals before and
  after it are 0.7 to 1.5 times the segment's median RR. Standard choices for rejecting T waves
  detected as R, ectopic beats and pauses; the paper says only "three beats".
- PR baseline for the WCT polarity, the median from R - 110 ms to R - 60 ms, which ends where the
  assumed QRS window starts: a standard choice. R - 100 to R - 50 ms is run as a variant.
- P and T wave windows (`pt_waves`): standard choices, stated there; the claims file gives the
  rule (largest deflection in lead II's P or T window above three times the SD of the WCT in the
  TP segment).
"""

import hashlib
import re
from concurrent.futures import ThreadPoolExecutor

import fsspec
import numpy as np
import wfdb
from scipy import signal as sps

SLUG = "wctecgdb"
VERSION = "1.0.1"
DOI = "10.13026/f73z-an96"
# physionet.org/files/<slug>/<version>/ redirects to this bucket; the runner could not reach
# physionet.org itself, so the bucket is read directly, at the same versioned paths.
BUCKET = "https://physionet-open.s3.amazonaws.com/"
FS = 800

LIMB = ["I", "II", "III"]
PRECORDIAL = ["V1", "V2", "V3", "V4", "V5", "V6"]
LEADS = LIMB + PRECORDIAL


def url(path, version=VERSION):
    return f"{BUCKET}{SLUG}/{version}/{path}"


def read_bytes(path, version=VERSION):
    with fsspec.open(url(path, version), block_size=2**20) as f:
        return f.read()


def checksums(version=VERSION):
    """The version's SHA256SUMS.txt as {path: sha256}, and the SHA-256 of the file itself."""
    raw = read_bytes("SHA256SUMS.txt", version)
    sums = {}
    for line in raw.decode().splitlines():
        if line.strip():
            digest, path = line.split(" ", 1)
            sums[path.strip()] = digest
    return sums, hashlib.sha256(raw).hexdigest()


def parse_comments(comments):
    """Age, sex, diagnosis and the reconstructed-precordials flag from the header comments."""
    out = {"age": None, "sex": None, "diagnosis": None, "reconstructed": [], "comments": comments}
    for c in comments:
        c = c.replace("\xa0", " ").strip()
        key, _, value = c.partition(":")
        key, value = key.strip().lower(), value.strip()
        if key == "age":
            out["age"] = float(value) if value else None
        elif key == "sex":
            out["sex"] = value
        elif key.startswith("diagnosis"):
            out["diagnosis"] = re.sub(r"\s+", " ", value)
        elif key.startswith("reconstruct"):
            out["reconstructed"] = [s.strip() for s in value.split(",") if s.strip()]
    return out


def _load_one(record, version, sums):
    hea = read_bytes(record + ".hea", version)
    dat = read_bytes(record + ".dat", version)
    rec = wfdb.rdrecord(record, pn_dir=f"{SLUG}/{version}", physical=False)
    d = rec.d_signal
    same_bytes = bool(np.array_equal(d, np.frombuffer(dat, "<i2").reshape(-1, rec.n_sig)))
    gain = np.asarray(rec.adc_gain, float)
    base = np.asarray(rec.baseline, float)
    x = ((d - base) / gain).astype(np.float32)
    info = parse_comments(rec.comments)
    patient, seg = record.split("/")
    return {
        "record": record, "patient": int(patient.replace("patient", "")),
        "seg": int(seg.replace("seg", "")), "fs": rec.fs, "n": rec.sig_len,
        "names": list(rec.sig_name), "units": list(rec.units), "gain": gain, "baseline": base,
        "x": x, "hea_sha_ok": hashlib.sha256(hea).hexdigest() == sums.get(record + ".hea"),
        "dat_sha_ok": hashlib.sha256(dat).hexdigest() == sums.get(record + ".dat"),
        "wfdb_matches_bytes": same_bytes,
        "hea_utf8": _is_utf8(hea), **info,
    }


def _is_utf8(b):
    try:
        b.decode("utf-8")
        return True
    except UnicodeDecodeError:
        return False


def load_all(version=VERSION, workers=8, records=None):
    """Every record of the version, in RECORDS order, as a list of dicts (signals in mV, float32)."""
    wfdb.io.download.set_db_index_url(BUCKET)
    sums, _ = checksums(version)
    if records is None:
        records = read_bytes("RECORDS", version).decode().split()
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda r: _load_one(r, version, sums), records))


def sig(rec, name):
    """One signal by name; raw signals are named with "-raw" as in the paper, "-Raw" in files."""
    names = [n.lower() for n in rec["names"]]
    return rec["x"][:, names.index(name.lower())].astype(np.float64)


def reconstruct(rec, lead, raw=False):
    """Recorded and reconstructed lead (Equations (1) and (4)); raw WCT = mean of raw limbs."""
    s = "-raw" if raw else ""
    g = lambda n: sig(rec, n + s)
    if lead == "I":
        p = g("LA") - g("RA")
    elif lead == "II":
        p = g("LL") - g("RA")
    elif lead == "III":
        p = g("LL") - g("LA")
    else:
        wct = (g("LA") + g("RA") + g("LL")) / 3 if raw else sig(rec, "WCT")
        p = g("U" + lead) - wct
    return g(lead), p


def pearson(m, p):
    m = m - m.mean()
    p = p - p.mean()
    return float((m * p).sum() / np.sqrt((m * m).sum() * (p * p).sum()))


def sprague_geers(m, p):
    """Sprague and Geers M, P, C with m the recorded and p the reconstructed signal."""
    smm, spp, smp = (m * m).sum(), (p * p).sum(), (m * p).sum()
    M = np.sqrt(spp / smm) - 1
    P = np.arccos(np.clip(smp / np.sqrt(smm * spp), -1, 1)) / np.pi
    return float(M), float(P), float(np.sqrt(M * M + P * P))


def r_peaks(lead2, fs=FS):
    """R peaks of cleaned lead II: band-pass 5 to 20 Hz, squared derivative, 120 ms moving
    average, peaks at least 250 ms apart above 30% of the median of the energy's maxima over
    each second; each peak is then moved to the largest absolute deviation of lead II (from its
    median) within 80 ms."""
    b, a = sps.butter(2, [5 / (fs / 2), 20 / (fs / 2)], "band")
    y = sps.filtfilt(b, a, lead2)
    e = np.convolve(np.diff(y, prepend=y[0]) ** 2, np.ones(int(0.12 * fs)) / int(0.12 * fs), "same")
    per_second = [e[i:i + fs].max() for i in range(0, len(e) - fs + 1, fs)]
    pk, _ = sps.find_peaks(e, distance=int(0.25 * fs), height=0.3 * np.median(per_second))
    w = int(0.08 * fs)
    dev = np.abs(lead2 - np.median(lead2))
    out = []
    for k in pk:
        lo, hi = max(0, k - w), min(len(lead2), k + w + 1)
        out.append(lo + int(np.argmax(dev[lo:hi])))
    return np.unique(np.array(out, int))


def beat_check(lead2, r, fs=FS):
    """For each R peak: whether the beat passes the check (see the module docstring), the
    correlation of its QRS with the segment's median QRS, and the RR before and after it over the
    median RR. The first and last peaks have no RR on one side and never pass."""
    w = int(0.06 * fs)
    rr = np.diff(r) / np.median(np.diff(r))
    inside = [k - w >= 0 and k + w < len(lead2) for k in r]
    tmpl = np.median(np.stack([lead2[k - w:k + w] for k, ok in zip(r, inside) if ok]), 0)
    rows = []
    for i, k in enumerate(r):
        rc = pearson(lead2[k - w:k + w], tmpl) if inside[i] else np.nan
        before = rr[i - 1] if i > 0 else np.nan
        after = rr[i] if i < len(r) - 1 else np.nan
        ok = bool(inside[i] and rc >= 0.8 and 0.7 <= before <= 1.5 and 0.7 <= after <= 1.5)
        rows.append((ok, rc, before, after))
    return rows


def beat_windows(r, n, kind, fs=FS, count=3, valid=None, half_qrs_ms=60):
    """Windows of the first `count` complete beats: 'cycle' from the midpoint of the preceding RR
    interval to the midpoint of the following one; 'qrs' R - 60 ms to R + 60 ms (`half_qrs_ms`).
    A beat is complete when it has a preceding and a following R peak (and, for 'qrs', the window
    fits). With `valid` (one boolean per peak), only beats marked valid are used."""
    out = []
    h = int(half_qrs_ms / 1000 * fs)
    for k in range(1, len(r) - 1):
        if valid is not None and not valid[k]:
            continue
        if kind == "cycle":
            lo, hi = (r[k - 1] + r[k]) // 2, (r[k] + r[k + 1]) // 2
        else:
            lo, hi = r[k] - h, r[k] + h
        if lo >= 0 and hi < n:
            out.append((lo, hi + 1))
        if len(out) == count:
            break
    return out


def p2p(x, windows):
    return np.array([x[lo:hi].max() - x[lo:hi].min() for lo, hi in windows])


def amplitude_ratios(rec, kind, names=("WCT", "RA", "LA", "LL"), checked=False, half_qrs_ms=60,
                     prep=None):
    """Per segment: peak to peak of each signal over the first three complete beats, the ratio
    to lead II as (x) mean over mean and (y) mean of per-beat ratios, and the absolute values.
    Variants: `checked` uses only beats that pass `beat_check`; `half_qrs_ms` sets the QRS window;
    `prep` is applied to every signal (lead II too) before measuring."""
    ii = sig(rec, "II")
    r = r_peaks(ii)
    valid = [b[0] for b in beat_check(ii, r)] if checked else None
    win = beat_windows(r, len(ii), kind, valid=valid, half_qrs_ms=half_qrs_ms)
    if len(win) < 3:
        return None
    prep = prep or (lambda x: x)
    pii = p2p(prep(ii), win)
    out = {"n_beats": len(win), "II_pp": float(pii.mean())}
    for nm in names:
        pp = p2p(prep(sig(rec, nm)), win)
        out[f"{nm}_pp"] = float(pp.mean())
        out[f"{nm}_x"] = float(pp.mean() / pii.mean())
        out[f"{nm}_y"] = float(np.mean(pp / pii))
    return out


def wct_polarity(rec, fs=FS, base_ms=(110, 60)):
    """Positive and negative QRS peaks of the WCT relative to the PR baseline (median of R - 110
    to R - 60 ms, `base_ms`), in lead II's QRS window (R +- 60 ms), averaged over the first three
    complete beats. Returns (positive, negative) in mV, or None when fewer than three beats."""
    ii, w = sig(rec, "II"), sig(rec, "WCT")
    r = r_peaks(ii)
    win = beat_windows(r, len(ii), "qrs")
    if len(win) < 3:
        return None
    pos, neg = [], []
    for lo, hi in win:
        rr = lo + int(0.06 * fs)
        base = np.median(w[rr - int(base_ms[0] / 1000 * fs): rr - int(base_ms[1] / 1000 * fs)])
        seg = w[lo:hi] - base
        pos.append(seg.max())
        neg.append(-seg.min())
    return float(np.mean(pos)), float(np.mean(neg))


def polarity_class(pos, neg, threshold):
    """Neutral when the smaller peak is at least `threshold` of the larger; else the larger's sign."""
    if min(pos, neg) >= threshold * max(pos, neg):
        return "neutral"
    return "positive" if pos > neg else "negative"


def pt_waves(rec, fs=FS, names=("WCT", "II"), other_peaks=None):
    """P and T waves in the beat-averaged signal, aligned on lead II's R peaks (standard choices):
    the template runs from R - 0.45 RR to R + 0.55 RR (RR the median interval); the TP segment is
    its first 60 ms; lead II's P wave is its largest deflection from the TP mean between
    max(R - 300 ms, TP end) and R - 80 ms, and its T wave the largest between R + 150 ms and the
    template's end. The window of each wave is its peak +- 40 ms (P) or +- 80 ms (T). In each
    window the largest deflection of a signal from its TP mean is compared with three times the
    SD of the signal's template in the TP segment, and, as variants, with three times the SD
    across beats of the signal's mean level in the TP segment, that SD over the square root of the
    number of beats (the noise of the average), and three times the SD of the single beats' TP
    samples about the template (pooled over beats). `tp_gap_ms` is the time from the end
    of the TP segment to the start of lead II's P window (negative when they overlap). With
    `other_peaks` (sample indices), the signals other than lead II are averaged at those times in
    place of lead II's R peaks, keeping lead II's windows: a null with no alignment to the beats."""
    ii = sig(rec, "II")
    r = r_peaks(ii)
    if len(r) < 3:
        return None
    rr = int(np.median(np.diff(r)))
    pre, post = int(0.45 * rr), int(0.55 * rr)
    keep = [k for k in r if k - pre >= 0 and k + post < len(ii)]
    if len(keep) < 2:
        return None
    tp = (0, int(0.06 * fs))
    t_axis = np.arange(-pre, post)
    p_lo = max(-int(0.30 * fs), -pre + tp[1])
    p_hi = -int(0.08 * fs)
    t_lo, t_hi = int(0.15 * fs), post
    if p_lo >= p_hi or t_lo >= t_hi:
        return None
    out = {"rr_ms": rr / fs * 1000, "beats": len(keep)}
    tmpl = {}
    for nm in set(names) | {"II"}:
        x = sig(rec, nm)
        at = keep if (other_peaks is None or nm == "II") else [k for k in other_peaks if k - pre >= 0 and k + post < len(ii)]
        beats = np.stack([x[k - pre:k + post] for k in at])
        tmpl[nm] = (beats.mean(0), beats)
    m2 = tmpl["II"][0] - tmpl["II"][0][tp[0]:tp[1]].mean()
    pm = (t_axis >= p_lo) & (t_axis < p_hi)
    tm = (t_axis >= t_lo) & (t_axis < t_hi)
    p_peak = t_axis[pm][np.argmax(np.abs(m2[pm]))]
    t_peak = t_axis[tm][np.argmax(np.abs(m2[tm]))]
    pw = (t_axis >= p_peak - int(0.04 * fs)) & (t_axis <= p_peak + int(0.04 * fs))
    tw = (t_axis >= t_peak - int(0.08 * fs)) & (t_axis <= t_peak + int(0.08 * fs))
    out["p_peak_ms"], out["t_peak_ms"] = p_peak / fs * 1000, t_peak / fs * 1000
    out["tp_gap_ms"] = ((p_peak - int(0.04 * fs)) - (-pre + tp[1])) / fs * 1000
    for nm in names:
        m, beats = tmpl[nm]
        base = m[tp[0]:tp[1]].mean()
        sd_tmpl = m[tp[0]:tp[1]].std()
        sd_beats = beats[:, tp[0]:tp[1]].mean(1).std()
        sd_pooled = (beats[:, tp[0]:tp[1]] - m[tp[0]:tp[1]]).std()
        sd_mean = sd_beats / np.sqrt(len(beats))
        p_def = np.abs(m[pw] - base).max()
        t_def = np.abs(m[tw] - base).max()
        out.update({f"{nm}_P": p_def, f"{nm}_T": t_def, f"{nm}_sdTP": sd_tmpl,
                    f"{nm}_sdTPbeats": sd_beats, f"{nm}_sdTPpooled": sd_pooled,
                    f"{nm}_sdTPmean": sd_mean})
    return out


# The project page of 1.0.1 as kept by the Internet Archive; physionet.org did not answer from the
# runner. Read only to print the release notes.
NOTES_URL = "http://web.archive.org/web/20261106155720/https://physionet.org/content/wctecgdb/1.0.1/"


def release_notes():
    """The "Release Notes" paragraph of the archived 1.0.1 project page, as plain text."""
    import html
    import urllib.request
    page = urllib.request.urlopen(NOTES_URL, timeout=60).read().decode("utf-8", "replace")
    page = re.sub(r"<script.*?</script>|<style.*?</style>", " ", page, flags=re.S)
    text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", page)))
    start = text.find("Release Notes We")
    return text[start:text.find("Acknowledgements", start)].strip()
