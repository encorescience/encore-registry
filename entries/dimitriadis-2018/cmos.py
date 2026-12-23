"""Reading and processing the paper's acute CMOS (NeuroSeeker) recordings, and one recording of the
passive 128-channel probe, for the noise claims of Dimitriadis et al. (2018).

These recordings are not in CRCNS hdr-1. The .nsk files are in the Google Drive folder that the paper's
page http://www.kampff-lab.org/cmos-scanning/ linked (id 1wsrT5e6lV4uCLWPWtazVD20dvoavmb05; the page is
kept by the Internet Archive, copy of 2020-02-01). The passive recording is in CRCNS spe-2.

Where each parameter comes from:
- File format (.nsk). A sample is one packet of 501 big-endian 32-bit words: a synchronization word, 20
  counters, and 480 words of three 10-bit values, lowest bits first, for channels 0 to 1439; a value is
  multiplied by 1.2/1023 V. Packet size and scale are in the headers ElectrodePacket.h and
  NeuroseekerConstants.h of github.com/kampff-lab/bonsai.neuroseeker at commit 83dd99d; the order of the
  values was read from the function getElectrodePacketFromChain of the library in that repository, and the
  notebook confirms it with the LFP channels listed in each recording's "Read Me.docx".
- Processing (`authors_processing`). The paper (Methods, Analysis) says "filtered with a band-pass of
  500-3,500 Hz and saved in binary format using a Bonsai interface", and for the external reference "we
  subtracted the median signal within each group across the recording electrodes". The files deposited are
  the raw .nsk files, with the Bonsai workflow that makes the processed ones ("Save Data to
  Binary_external.bonsai" and "_internal.bonsai"). Its steps are repeated here: running baseline (alpha
  0.1, buffers of 500 samples), low-pass 3500 Hz (FIR, kernel length 60), high-pass 500 Hz (FIR, kernel
  length 40), median of each group of 120 channels (external reference only), multiplication by 1171.87
  and rounding to int16. The FIR design is that of FrequencyFilter.cs in github.com/bonsai-rx/bonsai,
  tag 2.3 (commit 70e9b72).
- Gain. `gain_statement` reads it from "Information about the dataset.docx" in the same folder. The raw
  values themselves do not show it.
- Noise, its 5 s window at seven tenths of the file, and the electrode lists: Noise1344chs.py in
  github.com/georgedimitriadis/themeaningofbrain at commit f138cf5, as the claims' criteria say.
"""
import ast
import re
import tarfile
import time

import numpy as np
import requests
from isal import igzip
from scipy import ndimage, signal

from ultradense import docx_text

FS = 20000
PACKET = 2004
VOLTS_PER_BIT = 1.2 / 1023
WORKFLOW_SCALE = 1171.87
LEAD = 40000             # samples read before the 5 s, for the filters and the running baseline to settle

# Google Drive file ids, listed from the folder on 2026-12-22 (last modified 2018-01-30).
NSK = {
    "18_18_41": dict(id="1zTqLV-brE-TI0OEKbUp19tYUKuV9GiPY", groups_on=2, reference="external"),
    "18_40_36": dict(id="1pcd6aGAoGh17cSQHqQqIj9plcYe-bJi6", groups_on=12, reference="external"),
    "18_26_30": dict(id="1VIWBOLeDm2kxbhKw7ABUGomgdVK-HfV9", groups_on=10, reference="external"),
    "17_58_26": dict(id="1kdmOCNe2IqZzY-O9Yj0886mqS50APnyz", groups_on=10, reference="internal"),
}
SPE2_VERSION = "unversioned"                 # CRCNS publishes no versions of spe-2
SPE2_URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/spe-2/live/data/2015_08_28_Pair_2_2.tar.gz"
SPE2_FILE = "amplifier2015-08-28T20_15_45.bin"

LFP = np.arange(9, 1440, 20)
REFERENCE = np.concatenate([np.arange(g * 120 + 56, g * 120 + 64) for g in range(12)])
AP = np.setdiff1d(np.arange(1440), np.concatenate([LFP, REFERENCE]))
AP_G1_G2 = AP[AP < 240]                      # the code's 212 electrodes
AP_IN_BRAIN = AP[(AP < 1150)]                # groups 1 to 10 without channels 1150 to 1199 (code)


def _get(file_id, first, last):
    for attempt in range(8):
        r = requests.get("https://drive.usercontent.google.com/download",
                         params=dict(id=file_id, export="download", confirm="t"),
                         headers={"Range": f"bytes={first}-{last}"}, timeout=300)
        if r.status_code == 206:
            return r
        if "Quota exceeded" in r.text[:3000]:   # Google limits how much of a file is served in a day
            raise OSError(f"Google Drive's daily quota for {file_id} is used up; try again later")
        time.sleep(5 * (attempt + 1))           # it answers 503 now and then
    raise OSError(f"Google Drive answered {r.status_code} for {file_id}")


FOLDER = "1wsrT5e6lV4uCLWPWtazVD20dvoavmb05"
ABOUT = "1wqY24Jl1i5H1GC8fZyveGYjH_UVOJ3N_"       # "Information about the dataset.docx"
CODE = ("https://raw.githubusercontent.com/georgedimitriadis/themeaningofbrain/f138cf5/ExperimentSpecificCode/"
        "_2018_2019_Neuroseeker_Paper/_2018_Neuroseeker_paper_JN/Noise1344chs.py")


def drive_listing(folder=FOLDER):
    """Names and ids in a folder of the Google Drive deposit."""
    r = requests.get("https://drive.google.com/embeddedfolderview", params=dict(id=folder), timeout=120)
    r.raise_for_status()
    return {name: i for i, name in re.findall(r'id="entry-([^"]+)".*?flip-entry-title">(.*?)<', r.text, re.S)}


def gain_statement():
    """The sentence of the deposit's own description that gives the gain."""
    text = docx_text(_get(ABOUT, 0, 10 ** 7).content)
    return next(s.strip() for s in re.split(r"(?<=\.) ", text) if "gain was" in s)


def code_electrodes():
    """The two electrode selections of Noise1344chs.py, worked out from the lists written in it (which
    count channels from 1, except one range that the script does not shift)."""
    r = requests.get(CODE, timeout=120)
    r.raise_for_status()
    selections, lists = [], {}
    for line in r.text.splitlines():
        found = re.match(r"(OFF|lfp|ref|OUT)channels\s*=\s*np\.(array|arange)\((.*)\)\s*$", line)
        if found:
            name, kind, inside = found.groups()
            values = ast.literal_eval(f"({inside})" if kind == "arange" else inside)
            lists[name] = np.arange(*values) if kind == "arange" else np.array(values)
        elif line.startswith("channels_idx_bad"):
            shift = {k: 1 if f"{k}channels-1" in line else 0 for k in lists}
            selections.append(np.setdiff1d(np.arange(1440), np.concatenate([lists[k] - shift[k] for k in lists])))
    return selections


def nsk_info(name):
    """Size in bytes, length in samples and last-modified date of a recording."""
    r = _get(NSK[name]["id"], 0, 0)
    size = int(r.headers["Content-Range"].split("/")[1])
    return dict(bytes=size, samples=size // PACKET, left_over=size % PACKET, modified=r.headers["Last-Modified"])


def read_nsk(name, start, count):
    """Raw values, channels x samples (int16, 0 to 1023), and the first counter of each packet."""
    r = _get(NSK[name]["id"], start * PACKET, (start + count) * PACKET - 1)
    words = np.frombuffer(r.content, ">u4").reshape(count, 501)
    if (words[:, 1:21] >> 30 != 3).any() or (words[:, 21:] >> 30 != 0).any():
        raise ValueError("packet status bits are not as expected")
    data = words[:, 21:]
    values = np.stack([data & 1023, (data >> 10) & 1023, (data >> 20) & 1023], axis=-1)
    return values.reshape(count, 1440).T.astype(np.int16), words[:, 1] & 0x3FFFFFFF


def bonsai_kernel(cutoff, length, kind):
    """The kernel of Bonsai's FrequencyFilter: a windowed sinc (Blackman), inverted for a high-pass."""
    i = np.arange(length + 1)
    n = i - length / 2
    w = 2 * np.pi * cutoff / FS
    k = np.where(n == 0, w, np.sin(w * n) / np.where(n == 0, 1, n))
    k = k * (0.42 - 0.5 * np.cos(2 * np.pi * i / length) + 0.08 * np.cos(4 * np.pi * i / length))
    k = k / k.sum()
    if kind == "high":
        k = -k
        k[length // 2] += 1
    return k


def authors_processing(raw, reference, scale=WORKFLOW_SCALE, buffer=500, subtract_median=None):
    """The deposited Bonsai workflow on raw values (channels x samples). Returns int16, as saved."""
    x = raw.astype(np.float32) * np.float32(VOLTS_PER_BIT)
    x = x[:, :x.shape[1] // buffer * buffer]
    means = x.reshape(len(x), -1, buffer).mean(axis=2)
    acc = means[:, 0].copy()
    for b in range(means.shape[1]):
        acc = 0.9 * acc + 0.1 * means[:, b]
        x[:, b * buffer:(b + 1) * buffer] -= acc[:, None]
    for cutoff, length, kind in ((3500, 60, "low"), (500, 40, "high")):
        x = ndimage.convolve1d(x, bonsai_kernel(cutoff, length, kind).astype(np.float32), axis=1)
    if subtract_median is None:
        subtract_median = reference == "external"
    if subtract_median:
        for g in range(len(x) // 120):
            block = x[g * 120:(g + 1) * 120]
            block -= np.sort(block, axis=0)[60]
    return np.rint(x * scale).astype(np.int16)


def butterworth_processing(raw, reference, scale=WORKFLOW_SCALE):
    """Variant: a third-order Butterworth band-pass of 500 to 3500 Hz, forward and backward."""
    sos = signal.butter(3, [500, 3500], "bandpass", fs=FS, output="sos")
    x = np.empty(raw.shape, np.float32)
    for g in range(len(raw) // 120):
        block = signal.sosfiltfilt(sos, raw[g * 120:(g + 1) * 120] * VOLTS_PER_BIT, axis=1)
        x[g * 120:(g + 1) * 120] = block - np.median(block, axis=0) if reference == "external" else block
    return x * np.float32(scale)


def noise(x):
    """The Methods' sigma of each trace, median(|signal| / 0.6745)."""
    return np.array([np.median(np.abs(trace.astype(float))) for trace in x]) / 0.6745


def rms(x):
    """Root mean square of each trace about its mean, the variant named in the claims' convention M1."""
    return x.astype(float).std(axis=1)


def slow_share(raw):
    """Share of each channel's raw variance that is left in its means over 40 samples (2 ms), so at low
    frequency. AP channels were high-passed at 500 Hz on the probe, and LFP channels low-passed."""
    x = raw[:, :raw.shape[1] // 40 * 40].astype(np.float32)
    total = x.var(axis=1)
    return np.divide(x.reshape(len(x), -1, 40).mean(2).var(axis=1), total, out=np.zeros(len(x)), where=total > 0)


def read_passive(samples, skip=0):
    """`samples` samples from sample `skip` of the passive 128-channel recording, in uV
    (30 kHz, unsigned 16-bit with zero at 32768, 0.195 uV per bit: Noise1344chs.py)."""
    with requests.get(SPE2_URL, stream=True, timeout=300) as r:
        tar = tarfile.open(fileobj=igzip.IGzipFile(fileobj=r.raw), mode="r|", bufsize=1 << 20)
        for member in tar:
            if member.name.endswith(SPE2_FILE):
                f = tar.extractfile(member)
                left = skip * 256
                while left:
                    left -= len(f.read(min(left, 1 << 24)))
                values = np.frombuffer(f.read(samples * 256), "<u2").reshape(-1, 128).T
                return (values.astype(float) - 32768) * 0.195, member.size
    raise FileNotFoundError(SPE2_FILE)


def bandpass_passive(x, low, high):
    b, a = signal.butter(3, [low, high], "bandpass", fs=30000)
    return signal.filtfilt(b, a, x, axis=1)


# Channel ranges of the regions, read from Figure 1A (group labels c, h and t beside the shaft).
FIG1_REGIONS = {"cortex": (921, 1150), "hippocampus": (423, 811), "thalamus": (0, 423)}


def row_of(channel):
    """Row of an electrode counted from the tip: four columns, staggered numbering by eights."""
    return (channel // 8) * 2 + channel % 2


def noise_job(name):
    """Noise of one recording over the 5 s from seven tenths of the file, under each processing."""
    info, spec = nsk_info(name), NSK[name]
    start = int(info["samples"] / 10 * 7)
    raw, counter = read_nsk(name, start - LEAD, LEAD + 100500)
    electrodes = AP_G1_G2 if spec["groups_on"] in (2, 12) else AP_IN_BRAIN
    raw = raw[:(electrodes.max() // 120 + 1) * 120]         # whole groups, as the median needs them
    used = slice(LEAD, LEAD + 100000)
    out = dict(name=name, groups=spec["groups_on"], reference=spec["reference"], electrodes=len(electrodes),
               minutes=info["samples"] / FS / 60, left_over=info["left_over"], modified=info["modified"],
               counter_steps=np.unique(np.diff(counter)).tolist(), raw_range=(int(raw.min()), int(raw.max())))
    x = authors_processing(raw, spec["reference"])[:, used].copy()
    sigma = noise(x[electrodes])
    out["noise"], out["sem"] = sigma.mean(), sigma.std(ddof=1) / np.sqrt(len(sigma))
    out["rms"] = rms(x[electrodes]).mean()
    out["slow"] = slow_share(raw[:, used])
    out["gain 1000"] = out["noise"] * 1000 / WORKFLOW_SCALE
    y = authors_processing(raw, spec["reference"], subtract_median=spec["reference"] != "external")[:, used]
    out["median step reversed"] = noise(y[electrodes]).mean()
    y = butterworth_processing(raw, spec["reference"])[:, used]
    out["Butterworth"] = noise(y[electrodes]).mean()
    if name == "18_26_30":
        out["figure1"] = {region: figure1_region(x, *limits) for region, limits in FIG1_REGIONS.items()}
    return out


def figure1_region(x, first, last):
    """Electrodes with events in a region, and the separate sources among them.

    An event is a local minimum below a multiple of sigma. Events within 15 samples and 8 rows are one,
    given to the deepest electrode. A source is an electrode with 5 or more events that lies 8 or more
    rows from any source with more events; its mean waveform is taken on the electrodes within 8 rows."""
    channels = AP[(AP >= first) & (AP < last)]
    v = x[channels].astype(np.float32)
    sigma = noise(v)
    z = v / sigma[:, None].astype(np.float32)
    lowest = (z[:, 1:-1] <= z[:, :-2]) & (z[:, 1:-1] < z[:, 2:])
    counts = {k: ((z[:, 1:-1] < -k) & lowest).sum(1) for k in (5, 6, 7, 8, 10, 12)}
    rows = row_of(channels)
    t, c = np.nonzero((z < -7).T)
    events = []
    for q in np.argsort(z[c, t]):
        if not any(abs(t[q] - t2) <= 15 and abs(rows[c[q]] - rows[c2]) <= 8 for t2, c2 in events):
            events.append((t[q], c[q]))
    by_electrode = {}
    for time_, e in events:
        if 30 < time_ < v.shape[1] - 30:
            by_electrode.setdefault(e, []).append(time_)
    sources = []
    for e, times in sorted(by_electrode.items(), key=lambda item: -len(item[1])):
        if len(times) < 5 or any(abs(rows[e] - rows[s["electrode"]]) < 8 for s in sources):
            continue
        near = np.flatnonzero(np.abs(rows - rows[e]) <= 8)
        mean = np.mean([v[near][:, i - 20:i + 21] for i in times], axis=0)
        sources.append(dict(electrode=e, channel=int(channels[e]), events=len(times), near=near, mean=mean,
                            spread=int((-mean.min(1) > sigma[near]).sum()), trough=float(-v[e, times].mean())))
    centre = events[0][0] if events else 1000
    centre = min(max(centre, 1000), v.shape[1] - 1000)
    show = [s["electrode"] for s in sources][:6]
    show = sorted(set(show + [e + 1 for e in show if e + 1 < len(channels)]))
    return dict(channels=len(channels), counts=counts, events=len(events), sources=sources,
                traces=v[show, centre - 1000:centre + 1000], shown=channels[show])


def passive_job(_=None):
    """The passive probe's noise over its first 100,000 samples, all 128 channels."""
    x, size = read_passive(100_000)
    wide = noise(bandpass_passive(x, 500, 0.95 * 15000))
    narrow = noise(bandpass_passive(x, 500, 3500))
    return dict(name=SPE2_FILE, minutes=size / 256 / 30000 / 60, noise=wide.mean(),
                sem=wide.std(ddof=1) / np.sqrt(128), narrow=narrow.mean(),
                rms=rms(bandpass_passive(x, 500, 0.95 * 15000)).mean())
