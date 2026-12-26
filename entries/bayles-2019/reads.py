"""Reads of SRA PRJNA505849 (Bayles et al. 2019, "Data Availability"), streamed from the European Nucleotide
Archive, and a mapping rate for a sample of them.

The paper aligned with STAR (v020201, two-pass) to Rnor_6 (Methods, Bioinformatics, paragraph 1). STAR is not a
Python package and its index of the rat genome needs more memory than the runner has, so the sample is aligned with
minimap2 (`mappy`, preset splice:sr, for spliced short reads) to the same assembly, one piece of a chromosome at a
time. A pair counts as mapped as in STAR's defaults: the matched bases of the two mates on one piece are at least
0.66 of their summed length (outFilterMatchNminOverLread). It is uniquely mapped when each mate has a single best
locus (within one matched base, close to STAR's outFilterMultimapScoreRange of 1).
The rat dataset is SPARC 372 version 1; the genome is Ensembl's Rnor_6.0 in the public iGenomes bucket.
"""
import json
import resource
import time
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import mappy
import numpy as np

STUDY = "PRJNA505849"
RUNS = (f"https://www.ebi.ac.uk/ena/portal/api/filereport?accession={STUDY}&result=read_run"
        "&fields=run_accession,read_count,base_count,library_name,fastq_ftp,fastq_md5&format=json")
GENOME = ("https://ngi-igenomes.s3.amazonaws.com/igenomes/Rattus_norvegicus/Ensembl/Rnor_6.0/"
          "Sequence/WholeGenomeFasta/genome.fa")
MIN_MATCHED = 0.66
PIECE = 9e7      # bases per piece of genome, to bound the memory of an index (about 2 GB)


def fetch(url, first=None, last=None, tries=10):
    headers = {} if first is None else {"Range": f"bytes={first}-{last}"}
    for k in range(tries):
        try:
            # The archive's file server refuses https connections now and then, while http works: take turns.
            here = url.replace("https://ftp.", "http://ftp.") if k % 2 else url
            return urllib.request.urlopen(urllib.request.Request(here, headers=headers), timeout=120).read()
        except Exception as error:     # wait and ask again
            problem = error
            time.sleep(1 + k)
    raise problem


def runs():
    """The 12 runs, males then females, in the order of their library names."""
    table = json.loads(fetch(RUNS))
    return sorted(table, key=lambda r: (not r["library_name"].startswith("Male"), r["library_name"]))


def first_reads(url, n):
    """The first `n` reads of a gzipped FASTQ file, and the header of the first one."""
    text = zlib.decompressobj(31).decompress(fetch("https://" + url, 0, 110 * n)).split(b"\n")
    reads = [text[i].decode() for i in range(1, 4 * n, 4)]
    if len(text) < 4 * n:
        raise ValueError("too few reads in the bytes fetched")
    return text[0].decode(), reads


def sample(table, n):
    urls = [u for r in table for u in r["fastq_ftp"].split(";")]
    with ThreadPoolExecutor(3) as pool:
        got = list(pool.map(lambda u: first_reads(u, n), urls))
    pairs = [p for i in range(0, len(got), 2) for p in zip(got[i][1], got[i + 1][1])]
    return [got[i][0] for i in range(0, len(got), 2)], pairs


def _piece(job):
    offset, bases, width, start, stop, pairs = job
    text = fetch(GENOME, offset + (start // bases) * width + start % bases,
                 offset + ((stop - 1) // bases) * width + (stop - 1) % bases)
    index = mappy.Aligner(seq=text.replace(b"\n", b"").decode(), preset="splice:sr", n_threads=1)
    best, loci = np.zeros((len(pairs), 2), np.int32), np.zeros((len(pairs), 2), np.int32)
    for i, pair in enumerate(pairs):
        for mate in (0, 1):
            matched = [h.mlen for h in index.map(pair[mate])]
            if matched:
                best[i, mate] = max(matched)
                loci[i, mate] = sum(m >= max(matched) - 1 for m in matched)
    return best, loci, resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1e6


def align(pairs, workers=3):
    """Per pair: the largest fraction of its bases matched on one piece, and the number of best loci per mate."""
    jobs = []
    for line in fetch(GENOME + ".fai").decode().strip().split("\n"):
        length, offset, bases, width = map(int, line.split("\t")[1:5])
        k = max(1, round(length / PIECE))
        jobs += [(offset, bases, width, length * i // k, length * (i + 1) // k, pairs) for i in range(k)]
    total, top = np.zeros(len(pairs)), np.zeros((len(pairs), 2))
    loci, memory = np.zeros((len(pairs), 2)), 0
    with ProcessPoolExecutor(workers) as pool:
        for best, n, used in pool.map(_piece, jobs):
            total, memory = np.maximum(total, best.sum(1)), max(memory, used)
            loci = np.where(best > top + 1, n, np.where(np.abs(best - top) <= 1, loci + n, loci))
            top = np.maximum(top, best)
    return total / np.array([len(a) + len(b) for a, b in pairs]), loci, len(jobs), memory
