"""Marker genes in the raw Patch-seq reads (NeMO), counted by k-mers; no alignment, nothing written.

The gene sequences are read from one fixed assembly (GRCm39, UCSC mm39) at fixed coordinates, those of the
gene bodies in Ensembl release 116, with the repeats UCSC marks in lower case. Each is checked against a
hash, so that a sequence served with other repeats stops the run and cannot change a count.
"""
import hashlib
import io
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import requests

from lcne_data import get

NEMO = ("https://data.nemoarchive.org/bican/grant/BICAN_Neuromodulation/aibs/transcriptome/nuclei/"
        "SMARTSeqSC/house_mouse/demultiplexed_fastq/")
MANIFEST = "col-s96tk9a_cohen_lcne_pseq_t_manifest.txt"
UCSC = "https://api.genome.ucsc.edu/getData/sequence"
MARKERS = ["Dbh", "Th", "Slc6a2", "Slc18a2"]
CONTROLS = ["Slc6a3", "Slc6a4", "Tph2", "Hdc"]    # dopamine, serotonin and histamine neurons
GENES = {      # chromosome, start (from 0), end, and the start of the sha256 of the soft-masked sequence
    "Dbh": ("chr2", 27055244, 27074212, "33acb2f86df0a586"), "Th": ("chr7", 142443465, 142484865, "7c90f57608176968"),
    "Slc6a2": ("chr8", 93686706, 93728295, "3e270e6df9c91f92"), "Slc18a2": ("chr19", 59249237, 59284695, "f630ab453bc25ca3"),
    "Slc6a3": ("chr13", 73684865, 73726801, "f07c0adf41382813"), "Slc6a4": ("chr11", 76888902, 76923169, "ef2aa38cf3dedc63"),
    "Tph2": ("chr10", 114914545, 115020927, "5514f9ed46664cd9"), "Hdc": ("chr2", 126435557, 126461318, "99fc312fda6da418")}
REPEATS = "Dbh, repeats kept"                     # a variant that shows what masking the repeats does
K = 31
_code = np.full(256, 255, np.uint8)
_code[[65, 67, 71, 84]] = [0, 1, 2, 3]


def kmers(s, rows=None):
    """Codes of all K-mers of an array of base codes (n x length); 255 marks a base to avoid."""
    s = np.atleast_2d(s)
    n = s.shape[1] - K + 1
    h = np.zeros((len(s), n), np.uint64)
    bad = np.zeros((len(s), n), bool)
    for j in range(K):
        b = s[:, j:j + n]
        h = (h << np.uint64(2)) | (b & 3).astype(np.uint64)
        bad |= b == 255
    return h, ~bad


def gene_kmers(symbol, repeats=False):
    """K-mers of both strands of the gene body (exons and introns), without repeats (soft-masked) unless asked."""
    chrom, start, end, sha = GENES[symbol]
    s = get(UCSC, params={"genome": "mm39", "chrom": chrom, "start": start, "end": end}).json()["dna"]
    if hashlib.sha256(s.encode()).hexdigest()[:16] != sha:
        raise ValueError(f"the sequence served for {symbol} is not the pinned one")
    c = _code[np.frombuffer((s.upper() if repeats else s).encode(), np.uint8)]
    rc = np.where(c == 255, 255, 3 - (c & 3))[::-1].astype(np.uint8)
    return np.unique(np.concatenate([h[ok] for h, ok in map(kmers, (c, rc))]))


def polite(url, **kw):
    """The archive answers 429 when asked too fast: wait as long as it says, then go on."""
    for _ in range(8):
        r = requests.get(url, timeout=120, **kw)
        if r.status_code != 429:
            r.raise_for_status()
            return r
        time.sleep(min(float(r.headers.get("Retry-After", 10)), 60))
    r.raise_for_status()


def manifest():
    return pd.read_csv(io.BytesIO(get(NEMO + MANIFEST).content), sep="\t")


def chunks(row, step=2_000_000):
    """Base codes of the reads of a gzipped FASTQ file, `step` compressed bytes at a time."""
    url = NEMO + row["library_aliquot_name"] + "/" + row["filename"]
    size, at, rest, d = int(row["size"]), 0, b"", zlib.decompressobj(31)
    while at < size:
        raw = polite(url, headers={"Range": "bytes=%d-%d" % (at, min(at + step, size) - 1)}).content
        at += step
        while raw:                           # a file may hold several gzip members
            rest += d.decompress(raw)
            raw = d.unused_data
            if d.eof:
                d = zlib.decompressobj(31)
        lines = rest.split(b"\n")
        n = (len(lines) - 1) // 4 * 4
        rest = b"\n".join(lines[n:])
        seq = [x for x in lines[1:n:4] if len(x) >= K]
        L = max(map(len, seq), default=0)
        if L:
            yield _code[np.frombuffer(b"".join(x.ljust(L, b"N") for x in seq), np.uint8)].reshape(-1, L)


def count(rows, sets, need=MARKERS):
    """Reads that share at least 5 K-mers with each gene, read on through the files of one library
    until every gene in `need` has been seen or the files end."""
    out = dict.fromkeys(sets, 0) | {"library": rows[0]["library_aliquot_nhash_id"], "reads": 0, "all_read": True}
    for row in rows:
        for r in chunks(row):
            h, ok = kmers(r)
            out["reads"] += len(r)
            for g, s in sets.items():
                i = np.minimum(np.searchsorted(s, h), len(s) - 1)
                out[g] += int((((s[i] == h) & ok).sum(1) >= 5).sum())
            if all(out[g] for g in need):
                return out | {"all_read": False}
    return out


def survey(genes=MARKERS + CONTROLS, workers=2):
    sets = {g: gene_kmers(g) for g in genes} | {REPEATS: gene_kmers("Dbh", repeats=True)}
    lib = [g.sort_values("filename").to_dict("records") for _, g in manifest().groupby("library_aliquot_nhash_id")]
    with ThreadPoolExecutor(workers) as ex:
        return pd.DataFrame(ex.map(lambda r: count(r, sets), lib))
