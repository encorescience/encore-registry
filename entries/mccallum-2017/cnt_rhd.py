"""Read the Intan recordings of SPARC dataset 48 (McCallum et al. 2017), version 1.

The files are streamed from the public S3 bucket of the archive, each at the object version that the
manifest of the pinned dataset version names, and reduced as they are read: the mean of each set of
eight amplifier channels, the trigger input and the timestamps are kept. The layout of the .rhd files
follows read_Intan_RHD2000_file.m, which is in the dataset (files/code).
"""
import base64
import json
import struct

import fsspec
import numpy as np

BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/48/"
MANIFEST = BUCKET + "manifest.json?versionId=k.ftBMEsIwYcB685s3xm_pGGv9XryuGJ"


def manifest():
    """Every file of version 1, keyed by path."""
    with fsspec.open(MANIFEST) as f:
        return {e["path"]: e for e in json.load(f)["files"]}


def url(entry):
    return BUCKET + entry["path"] + "?versionId=" + entry["s3VersionId"]


def sha256_hex(entry):
    return base64.b64decode(entry["sha256"]).hex()


def read_bytes(entry):
    """A small file, whole."""
    with fsspec.open(url(entry)) as f:
        return f.read()


def _header(f):
    def rd(fmt):
        v = struct.unpack("<" + fmt, f.read(struct.calcsize("<" + fmt)))
        return v[0] if len(v) == 1 else v

    def qstring():
        n = rd("I")
        return "" if n == 0xFFFFFFFF else f.read(n).decode("utf-16-le")

    assert rd("I") == 0xC6912702, "not an Intan RHD2000 file"
    h = {"version": rd("hh"), "sample_rate": rd("f")}
    (h["dsp_enabled"], h["dsp_cutoff_hz"], h["lower_hz"], h["upper_hz"], *_) = rd("hffffff")
    h["notch_mode"] = rd("h")
    rd("ff")
    h["notes"] = [qstring() for _ in range(3)]
    h["n_temp"] = rd("h") if h["version"] >= (1, 1) else 0
    h["board_mode"] = rd("h") if h["version"] >= (1, 3) else 0
    kinds = {0: "amplifier", 1: "aux", 2: "supply", 3: "adc", 4: "din", 5: "dout"}
    h["channels"] = {k: [] for k in kinds.values()}
    for _ in range(rd("h")):
        qstring(), qstring()
        enabled, n, _n_amp = rd("hhh")
        if not (enabled and n):
            continue
        for _ in range(n):
            ch = {"native": qstring(), "custom": qstring()}
            ch["native_order"], _co, kind, on, ch["chip_channel"], ch["stream"] = rd("hhhhhh")
            rd("hhhh")
            ch["impedance_ohm"], ch["impedance_phase"] = rd("ff")
            if on:
                h["channels"][kinds[kind]].append(ch)
    h["data_start"] = f.tell()
    return h


def read_rhd(entry, seconds=None):
    """One recording: header, mean of amplifiers 0 to 7 (B) and 8 to 15 (A) in microvolts, the
    analog input in volts, and the timestamps in samples. `seconds` reads only the start."""
    with fsspec.open(url(entry), block_size=2**20) as f:
        h = _header(f)
        c = {k: len(v) for k, v in h["channels"].items()}
        dt = [("t", "<i4", 60), ("amp", "<u2", (c["amplifier"], 60))]
        if c["aux"]:
            dt.append(("aux", "<u2", (c["aux"], 15)))
        if c["supply"]:
            dt.append(("supply", "<u2", (c["supply"],)))
        if h["n_temp"]:
            dt.append(("temp", "<i2", (h["n_temp"],)))
        if c["adc"]:
            dt.append(("adc", "<u2", (c["adc"], 60)))
        if c["din"]:
            dt.append(("din", "<u2", 60))
        if c["dout"]:
            dt.append(("dout", "<u2", 60))
        dt = np.dtype(dt)
        n_blocks, h["bytes_over"] = divmod(entry["size"] - h["data_start"], dt.itemsize)
        if seconds is not None:
            n_blocks = min(n_blocks, int(seconds * h["sample_rate"] / 60))
        order = [ch["native_order"] for ch in h["channels"]["amplifier"]]
        ib = [i for i, o in enumerate(order) if o < 8]
        ia = [i for i, o in enumerate(order) if o >= 8]
        out = {k: [] for k in ("t", "B", "A", "adc")}
        ss = np.zeros((c["amplifier"], c["amplifier"]))  # channel products, for the correlation
        s = np.zeros(c["amplifier"])
        done, step = 0, 20000  # 60 s at a time
        while done < n_blocks:
            k = min(step, n_blocks - done)
            b = np.frombuffer(f.read(k * dt.itemsize), dt)
            amp = 0.195 * (b["amp"].transpose(1, 0, 2).reshape(c["amplifier"], -1).astype("f4") - 32768)
            ss += amp.astype("f8") @ amp.T.astype("f8")
            s += amp.sum(1, dtype="f8")
            out["B"].append(amp[ib].mean(0))
            out["A"].append(amp[ia].mean(0) if ia else np.zeros(k * 60, "f4"))
            raw = b["adc"][:, 0].reshape(-1).astype("f4")
            out["adc"].append(152.59e-6 * (raw - 32768) if h["board_mode"] == 1 else 50.354e-6 * raw)
            out["t"].append(b["t"].reshape(-1).copy())
            done += k
    rec = {k: np.concatenate(v) for k, v in out.items()}
    n = rec["t"].size
    cov = ss / n - np.outer(s / n, s / n)
    sd = np.sqrt(np.diag(cov))
    rec["channel_sd"], rec["channel_corr"] = sd, cov / np.outer(sd, sd)
    rec["header"], rec["fs"] = h, h["sample_rate"]
    rec["duration"] = n / h["sample_rate"]
    return rec
