"""Read the snRNA-seq count matrices of GEO GSE222558, the paper's deposit (Data availability), into memory.

The two samples are the Cell Ranger outputs GSM6926026 (male) and GSM6926027 (female). GEO has no version
numbers, so each matrix is pinned by its SHA-256.
"""
import gzip
import hashlib
import io

import numpy as np
import requests
import scipy.io
import scipy.sparse

SAMPLES = {"GSM6926026": ("SampleM2", "c9df775e3c0ea458bfccef060e04404b6608e5500474d6a93673c686f824cd37"), "GSM6926027": ("SampleF2", "0cfb831655fc95add66d87ae0b8ade9cf736728b8d8456c7c581a19864c2510f")}


def _get(url):
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    return r.content


def load():
    """{sample: genes by nuclei count matrix}, and the gene names."""
    out = {}
    for gsm, (name, sha) in SAMPLES.items():
        base = f"https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM6926nnn/{gsm}/suppl/{gsm}_{name}_"
        raw = _get(base + "matrix.mtx.gz")
        got = hashlib.sha256(raw).hexdigest()
        if got != sha:
            raise ValueError(f"{gsm}: the matrix on GEO has changed (SHA-256 {got})")
        genes = np.array([line.split("\t")[1] for line in gzip.decompress(_get(base + "features.tsv.gz")).decode().splitlines()])
        out[gsm] = scipy.sparse.csr_matrix(scipy.io.mmread(io.BytesIO(gzip.decompress(raw))))
    return out, genes
