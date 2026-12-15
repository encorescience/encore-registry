"""Loading for EBRAINS dataset 10.25493/1CC5-0BE (v1), the macaque fMRI of Erb et al. (2019).

Erb, Armendariz, De Martino, Goebel, Vanduffel & Formisano (2019), "Homology and Specificity of
Natural Sound-Encoding in Human and Monkey Auditory Cortex", Cerebral Cortex 29(9), 3636-3650,
doi:10.1093/cercor/bhy243.

The dataset (Knowledge Graph id 889aefd8-70ca-4f12-a6c1-fe844bbab084, version v1, the only one)
holds a data descriptor (PDF) and one zip per monkey (m1.zip, m2.zip, m3.zip), each holding
uncompressed NIfTI-1 files of functional runs, named
`mX_<YYMMDD>_run<NN>_<sequence>_<volumes>_d<series>.nii`. The `.file-segments/` objects the data
proxy also lists are the object store's segments of the same three zips. Every file is streamed
from the EBRAINS data proxy with fsspec and read in memory; nothing is written to disk. A zip
member is read from its start, so reading a header or the first volume costs only the first
megabytes of the member.

Nothing here takes a method parameter from the paper: no claim could be tested on this dataset
(the files hold no stimulus timing or sound identities), so the module only lists, parses and
reads the files for the data checks. The name parsing follows the data descriptor ("YYYY
describes the run sequence used in each acquisition"); reading the number after the sequence as
the run's volume count is checked against each header.
"""

from __future__ import annotations

import io
import json
import re
import urllib.request
import zipfile

import fsspec
import nibabel as nib
import numpy as np
import pandas as pd

DATASET_DOI = "10.25493/1CC5-0BE"
DATASET_ID = "1CC5-0BE"
DATASET_VERSION = "v1"
KG_ID = "889aefd8-70ca-4f12-a6c1-fe844bbab084"
PROXY = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
MONKEYS = ("m1", "m2", "m3")
DESCRIPTOR = "DataDescriptor-MonkeyAuditory.pdf"

NAME = re.compile(r"(m\d)/\1_(\d{6})_run(\d+)_(train\d|test\d)_(\d+)_d(\d+)\.nii$")


def list_objects() -> pd.DataFrame:
    """Every object the data proxy lists for the dataset, with its size in bytes."""
    with urllib.request.urlopen(f"{PROXY}?limit=500") as r:
        objects = json.load(r)["objects"]
    return pd.DataFrame([{"name": o["name"], "bytes": o["bytes"]} for o in objects])


def open_zip(monkey: str, block_size: int = 2**21) -> zipfile.ZipFile:
    """The monkey's zip, opened as a stream over HTTP range requests."""
    return zipfile.ZipFile(fsspec.open(f"{PROXY}/{monkey}.zip", block_size=block_size).open())


def zip_members(monkey: str) -> pd.DataFrame:
    """Every member of the monkey's zip (from the zip's central directory only)."""
    z = open_zip(monkey)
    return pd.DataFrame([{"monkey": monkey, "member": i.filename, "size": i.file_size,
                          "compressed": i.compress_size, "crc32": i.CRC, "is_dir": i.is_dir()}
                         for i in z.infolist()])


def parse_name(member: str) -> dict | None:
    """The fields of a run's name, or None when it does not match. The monkey in the file name
    must be the zip folder's."""
    m = NAME.search(member)
    if not m:
        return None
    return {"monkey": m[1], "date": m[2], "run": int(m[3]), "sequence": m[4],
            "volumes_in_name": int(m[5]), "series": int(m[6])}


def read_descriptor_text() -> str:
    """The text of the data descriptor PDF, read in memory."""
    from pypdf import PdfReader
    with fsspec.open(f"{PROXY}/{DESCRIPTOR}").open() as f:
        reader = PdfReader(io.BytesIO(f.read()))
    return "\n".join(p.extract_text() for p in reader.pages)


def survey(monkey: str) -> list[dict]:
    """For each run of the monkey: its header fields and its first volume (as float32).

    Reads the 352-byte NIfTI header and the first volume of each member; the rest of the member
    is not decompressed.
    """
    z = open_zip(monkey)
    out = []
    for info in z.infolist():
        if not info.filename.endswith(".nii"):
            continue
        with z.open(info) as g:
            hb = g.read(352)
            h = nib.Nifti1Header.from_fileobj(io.BytesIO(hb))
            nx, ny, nz = (int(x) for x in h["dim"][1:4])
            g.seek(int(h["vox_offset"]))
            vol0 = np.frombuffer(g.read(nx * ny * nz * int(h["bitpix"]) // 8), h.get_data_dtype())
        out.append({
            "member": info.filename, "size": info.file_size, "crc32": info.CRC,
            "dim": tuple(int(x) for x in h["dim"][1:5]),
            "voxel_mm": tuple(float(np.round(x, 4)) for x in h["pixdim"][1:4]),
            "tr_s": float(np.round(h["pixdim"][4], 4)), "xyzt_units": int(h["xyzt_units"]),
            "datatype": str(h.get_data_dtype()), "vox_offset": float(h["vox_offset"]),
            "scl_slope": float(h["scl_slope"]), "db_name": bytes(h["db_name"]).decode("latin-1"),
            "descrip": bytes(h["descrip"]).decode("latin-1").strip("\x00"),
            "qform_code": int(h["qform_code"]), "sform_code": int(h["sform_code"]),
            "affine": np.round(h.get_best_affine(), 3),
            "extension_bytes": int(h["vox_offset"]) - 352,
            "vol0": vol0.astype(np.float32),
            **(parse_name(info.filename) or {}),
        })
    return out


def load_run(monkey: str, member: str) -> np.ndarray:
    """One whole run as an int16 array (x, y, z, t), read in memory (about 150 to 180 MB)."""
    z = open_zip(monkey, block_size=2**23)
    img = nib.Nifti1Image.from_bytes(z.read(member))
    return np.asarray(img.dataobj)
