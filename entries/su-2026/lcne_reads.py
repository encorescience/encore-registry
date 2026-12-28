"""Marker genes in the raw Patch-seq reads (NeMO), counted by k-mers; no alignment, nothing written."""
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
ENSEMBL = "https://rest.ensembl.org/"
MARKERS = ["Dbh", "Th", "Slc6a2", "Slc18a2"]
CONTROLS = ["Slc6a3", "Slc6a4", "Tph2", "Hdc"]    # dopamine, serotonin and histamine neurons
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


def gene_kmers(symbol):
    """K-mers of both strands of the gene body (exons and introns), without repeats (soft-masked)."""
    head = {"Content-Type": "application/json"}
    g = get(ENSEMBL + "lookup/symbol/mus_musculus/" + symbol, headers=head).json()
    s = get(ENSEMBL + "sequence/id/" + g["id"], headers=head,
            params={"type": "genomic", "mask": "soft"}).json()["seq"]
    c = _code[np.frombuffer(s.encode(), np.uint8)]
    rc = np.where(c == 255, 255, 3 - (c & 3))[::-1].astype(np.uint8)
    out = []
    for x in (c, rc):
        h, ok = kmers(x)
        out.append(h[ok])
    return np.unique(np.concatenate(out)), g["id"], len(s)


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
    sets = {g: gene_kmers(g)[0] for g in genes}
    lib = [g.sort_values("filename").to_dict("records") for _, g in manifest().groupby("library_aliquot_nhash_id")]
    with ThreadPoolExecutor(workers) as ex:
        return pd.DataFrame(ex.map(lambda r: count(r, sets), lib))
