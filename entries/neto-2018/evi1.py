"""Loading and noise measures for CRCNS evi-1 (Neto et al. 2018, Front. Neurosci. 12:715).

The data set holds 15 recordings, each a tar.gz of a raw binary file of 32 channels (uint16,
samples interleaved by channel), a ReadMe.docx with the recording parameters and a
Software.docx with loading code. The files are streamed from the public CRCNS bucket and
decompressed in memory; nothing is written to disk. Each recording is reduced, as it loads, to
per-channel noise values, so only one raw recording at a time per worker is held in memory.

Where the parameters come from:

- Conversion to microvolts, (value - 32768) x 0.195 uV, is the data set's ReadMe.docx and
  Software.docx of each recording (the values are parsed from the ReadMe and checked). One
  ReadMe (amplifier2016-11-01T19_59_18) gives the type as np.int16 and no offset; its values are
  read as signed integers with offset 0, which the data's medians near 0 support.
- Filter: a third order Butterworth band-pass of 250 Hz to 95% of the Nyquist frequency,
  forward-backward (Methods, Analysis, paragraph 1), applied as scipy's butter(3, ...) and
  filtfilt to the whole recording, as the paper's code Noise32chProbe.py does (claims file,
  opening comment).
- sigma_Median = median(|x|)/0.6745 and sigma_RMS over the whole filtered recording (Methods,
  Analysis, paragraph 2; Noise32chProbe.py, through the claims file). sigma_RMS is computed as
  the root mean square, as the code does, and the standard deviation is also returned; after
  the 250 Hz high-pass the two differ by less than the printed precision.
- Electrode positions, for the Kilosort timing only (claim units-sorted): the column and order of
  each channel are read from the data set's MapElectrodes.pdf, a schematic, and scaled so that the
  vertical pitch within a column is 25 um and the columns are 20 um apart (Methods: "inter-site
  pitch of 22-25 um", A1x32-Poly3-5mm-25s-177). This is a standard choice: it sets which channels
  Kilosort treats as neighbours, and so cannot change the run time by much.
- PEDOT and pristine channel lists come from the data set's ElectrodePattern.xlsx, read live,
  and are compared with the lists of the paper's code (PEDOT_CODE, PRISTINE_CODE, from the
  claims file's opening comment).
"""

from __future__ import annotations

import hashlib
import io
import re
import tarfile

import docx
import fsspec
import numpy as np
import pandas as pd
from scipy import signal

DATASET, VERSION, DOI = "evi-1", "unversioned", "10.6080/K07M064M"   # CRCNS data sets are not versioned
BUCKET = "https://crcnsarchive.s3-us-west-2.amazonaws.com/evi-1/live/"
N_CHANNELS = 32

# Channel lists of Noise32chProbe.py and ClusterSelection32chProbe.py (claims file, opening comment).
PEDOT_CODE = [22, 29, 3, 23, 18, 4, 17, 19, 5, 16, 20, 6, 30, 21, 7, 31]
PRISTINE_CODE = [2, 9, 28, 13, 8, 27, 12, 14, 26, 11, 15, 25, 10, 1, 24, 0]


def read_doc(name: str) -> bytes:
    with fsspec.open(BUCKET + "docs/" + name) as fh:
        return fh.read()


def checksums() -> dict[str, str]:
    with fsspec.open(BUCKET + "checksums.md5", "rt") as fh:
        return {line.split()[1]: line.split()[0] for line in fh if line.strip()}


def data_summary() -> pd.DataFrame:
    """DataSummary.xlsx, one row per recording."""
    df = pd.read_excel(io.BytesIO(read_doc("DataSummary.xlsx")))
    df = df.dropna(subset=["Filename"]).reset_index(drop=True)
    region = df["Brain region /Anaesthesia"].astype(str)
    df["kind"] = np.select(
        [region.str.contains("Short"), region.str.contains("Saline"), region.str.contains("ketamine"),
         region.str.contains("urethane")], ["short", "saline", "ketamine", "urethane"], "other")
    df["region"] = np.where(region.str.contains("CA1"), "CA1", np.where(region.str.contains("M1"), "M1", ""))
    return df


def electrode_pattern() -> dict[str, list[int]]:
    """ElectrodePattern.xlsx: the PEDOT-coated and uncoated channels, in recording order."""
    df = pd.read_excel(io.BytesIO(read_doc("ElectrodePattern.xlsx")), header=None)
    out = {}
    for _, row in df.iterrows():
        label = str(row.iloc[0])
        values = [int(v) for v in row.iloc[1:] if pd.notna(v) and str(v).strip().replace(".0", "").isdigit()]
        if "PEDOT" in label:
            out["pedot"] = values
        elif "ncoated" in label:
            out["pristine"] = values
    return out


def parse_readme(raw: bytes) -> dict:
    text = "\n".join(p.text for p in docx.Document(io.BytesIO(raw)).paragraphs)
    def num(key):
        m = re.search(key + r"[^=]*=\s*([0-9][0-9 .eE+-]*)", text)
        return float(m.group(1).replace(" ", "")) if m else None
    return {"text": text, "fs": num("Sampling_frequency"), "n_channels": num("Probe_numChannels"),
            "offset": num("Probe_y_digitization"), "step": num("voltage_step_size"),
            "scale_uV": num("scale_uV"), "dtype": re.search(r"Probe_dtype\s*=\s*(\S+)", text).group(1)}


class _HashingReader:
    """A file wrapper that keeps the MD5 of everything read through it."""

    def __init__(self, fh):
        self.fh, self.md5 = fh, hashlib.md5()

    def read(self, n=-1):
        b = self.fh.read(n)
        self.md5.update(b)
        return b

    def drain(self):
        while self.read(2**22):
            pass
        return self.md5.hexdigest()


def stream_recording(name: str) -> dict:
    """Stream one recording's tar.gz; return the raw samples (n_samples x 32, uint16),
    the parsed ReadMe, the member list and the MD5 of the binary file."""
    out = {"name": name, "members": []}
    with fsspec.open(BUCKET + f"data/{name}.tar.gz", block_size=2**22) as raw_fh:
        fh = _HashingReader(raw_fh)
        with tarfile.open(fileobj=fh, mode="r|gz") as tf:
            for m in tf:
                out["members"].append((m.name, m.size))
                if m.name.endswith(".bin"):
                    buf = bytearray(m.size)
                    f = tf.extractfile(m)
                    view = memoryview(buf)
                    pos = 0
                    while pos < m.size:
                        n = f.readinto(view[pos:pos + 2**24])
                        if not n:
                            break
                        pos += n
                    out["bin_md5"] = hashlib.md5(buf).hexdigest()
                    out["bin_bytes"] = pos
                    out["buf"] = buf
                elif m.name.endswith("_ReadMe.docx"):
                    out["readme"] = parse_readme(tf.extractfile(m).read())
                elif m.name.endswith("_Software.docx"):
                    d = docx.Document(io.BytesIO(tf.extractfile(m).read()))
                    out["software_text"] = "\n".join(p.text for p in d.paragraphs)
        out["gz_md5"] = fh.drain()
    dtype = np.int16 if out["readme"]["dtype"].endswith("int16") and not out["readme"]["dtype"].endswith("uint16") else np.uint16
    raw = np.frombuffer(out.pop("buf"), dtype=dtype)
    out["raw"] = raw[: raw.size - raw.size % N_CHANNELS].reshape(-1, N_CHANNELS)
    out["trailing_values"] = int(raw.size % N_CHANNELS)
    return out


def bandpass(fs: float):
    """Third order Butterworth, 250 Hz to 0.95 x Nyquist (Methods, Analysis, paragraph 1)."""
    return signal.butter(3, [250.0, 0.95 * fs / 2], btype="bandpass", fs=fs)


def noise_per_channel(rec: dict) -> pd.DataFrame:
    """sigma_Median and sigma_RMS of each channel over the whole filtered recording, in uV."""
    p = rec["readme"]
    # A ReadMe that names np.int16 gives no offset; its values are signed and centred on 0.
    fs, offset, step_uV = p["fs"], p["offset"] or 0.0, p["step"] * p["scale_uV"]
    b, a = bandpass(fs)
    raw = rec["raw"]
    rows = []
    for ch in range(raw.shape[1]):
        x = (raw[:, ch].astype(np.float64) - offset) * step_uV
        y = signal.filtfilt(b, a, x)
        rows.append({"channel": ch, "sigma_median": float(np.median(np.abs(y)) / 0.6745),
                     "sigma_rms": float(np.sqrt(np.mean(y ** 2))), "sigma_sd": float(np.std(y)),
                     "raw_min_uV": float(x.min()), "raw_max_uV": float(x.max()),
                     "raw_median_value": float(np.median(raw[:, ch])),
                     "at_rail": int(np.sum((raw[:, ch] == np.iinfo(raw.dtype).min) | (raw[:, ch] == np.iinfo(raw.dtype).max)))})
    return pd.DataFrame(rows)


def head_raw(name: str, seconds: float, fs: float, dtype=np.uint16, offset: float = 32768) -> np.ndarray:
    """The first `seconds` of one recording as signed 16-bit values (n_samples x 32), centred by the
    ReadMe's offset. Only the start of the tar.gz is streamed."""
    n_bytes = int(seconds * fs) * N_CHANNELS * 2
    with fsspec.open(BUCKET + f"data/{name}.tar.gz", block_size=2**22) as fh:
        with tarfile.open(fileobj=fh, mode="r|gz") as tf:
            for m in tf:
                if m.name.endswith(".bin"):
                    b = tf.extractfile(m).read(n_bytes)
                    break
    x = np.frombuffer(b, dtype=dtype).astype(np.int32) - int(offset)
    return x.astype(np.int16).reshape(-1, N_CHANNELS)


def probe_geometry() -> dict:
    """Kilosort4 probe dictionary from MapElectrodes.pdf (see the module docstring)."""
    import pypdf
    parts = []
    page = pypdf.PdfReader(io.BytesIO(read_doc("MapElectrodes.pdf"))).pages[0]
    page.extract_text(visitor_text=lambda t, cm, tm, fd, fs: parts.append((t.strip(), tm[4], tm[5])) if t.strip().isdigit() else None)
    ch = np.array([int(p[0]) for p in parts])
    x, y = np.array([p[1] for p in parts]), np.array([p[2] for p in parts])
    col = np.digitize(x, [250, 300])                       # left, centre and right columns of the schematic
    centre_step = np.median(np.diff(np.sort(y[col == 1]))) # one row of the centre column, in points
    xc, yc = np.zeros(N_CHANNELS), np.zeros(N_CHANNELS)
    xc[ch], yc[ch] = col * 20.0, (y - y.min()) / centre_step * 25.0
    assert sorted(ch) == list(range(N_CHANNELS))
    return {"chanMap": np.arange(N_CHANNELS), "xc": xc, "yc": yc, "kcoords": np.zeros(N_CHANNELS), "n_chan": N_CHANNELS}


def time_kilosort(x: np.ndarray, fs: float) -> dict:
    """Run Kilosort4 on the CPU on a block of raw data (n_samples x 32, int16) and return the
    wall time and the number of clusters. Default Kilosort4 settings, with drift correction off
    (nblocks = 0) since the blocks are short. Kilosort reads a binary file, so the block is written
    to a temporary folder, with the outputs, and the folder is removed."""
    import contextlib
    import logging
    import tempfile
    import time
    import warnings
    from pathlib import Path

    import torch
    from kilosort import run_kilosort

    with tempfile.TemporaryDirectory() as d:
        x.tofile(Path(d) / "block.bin")
        logging.disable(logging.INFO)   # Kilosort4 logs every step, and draws progress bars, on the console
        t0 = time.time()
        try:
            with contextlib.redirect_stderr(io.StringIO()), warnings.catch_warnings():
                warnings.simplefilter("ignore")
                res = run_kilosort(settings={"n_chan_bin": N_CHANNELS, "fs": fs, "nblocks": 0}, probe=probe_geometry(),
                                   filename=Path(d) / "block.bin", data_dtype="int16", results_dir=Path(d) / "out",
                                   device=torch.device("cpu"), verbose_console=False)
        finally:
            wall = time.time() - t0
            logging.disable(logging.NOTSET)
        clu = res[2]   # run_kilosort returns ops, spike times, cluster of each spike, ...
    return {"seconds_of_data": x.shape[0] / fs, "samples": x.shape[0], "wall_s": wall,
            "clusters": int(len(np.unique(clu)))}


def summarise(name: str, first_seconds: float = 1.0) -> dict:
    """Stream one recording and reduce it to what the analysis uses: per-channel noise, the
    recording parameters, its size and checksum, and its first second of filtered signal on
    two channels (for the check of recordings deposited twice)."""
    rec = stream_recording(name)
    noise = noise_per_channel(rec)
    fs = rec["readme"]["fs"]
    n = int(first_seconds * fs)
    head = rec["raw"][:n, :].astype(np.float32)
    out = {k: rec[k] for k in ("name", "members", "bin_md5", "gz_md5", "bin_bytes", "readme", "software_text",
                               "trailing_values")}
    out.update(noise=noise, n_samples=rec["raw"].shape[0], duration_s=rec["raw"].shape[0] / fs, head=head)
    return out
