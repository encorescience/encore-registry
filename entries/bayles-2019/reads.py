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
import re
import resource
import time
import urllib.request
import zlib
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

import mappy
import numpy as np

STUDY = "PRJNA505849"
RUNS = (f"https://www.ebi.ac.uk/ena/portal/api/filereport?accession={STUDY}&result=read_run"
        "&fields=run_accession,read_count,base_count,library_name,fastq_ftp,fastq_bytes,fastq_md5&format=json")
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
            with urllib.request.urlopen(urllib.request.Request(here, headers=headers), timeout=120) as answer:
                if first is not None and "html" in answer.headers.get("Content-Type", ""):
                    if k >= 3:       # a page in place of the file, four times: the server does not have it now
                        raise FileNotFoundError(url)
                    raise OSError(f"{here}: a page came in place of the file")
                return answer.read()
        except FileNotFoundError:
            raise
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
    """The header of the first read of each library, the first `n` pairs of each library whose two files the archive
    serves, and the positions of those libraries in the table."""
    def one(url):
        try:
            return first_reads(url, n)
        except FileNotFoundError:
            return None

    with ThreadPoolExecutor(3) as pool:
        got = list(pool.map(one, [u for r in table for u in r["fastq_ftp"].split(";")]))
    mates = list(zip(got[::2], got[1::2]))
    kept = [k for k, (a, b) in enumerate(mates) if a and b]
    headers = [(a or b)[0] for a, b in mates]
    return headers, [p for k in kept for p in zip(mates[k][0][1], mates[k][1][1])], kept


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


# --- a second block of reads, from the middle of each file ----------------------
# A gzip file cannot be read from its middle in the usual way: a block of it copies text from the 32 KB before it.
# `resync` finds the start of a deflate block in the bytes fetched and decompresses from there with a window of zero
# bytes, so every character copied from before the start comes out as a zero byte, and every other one is right.
# Zeros in a read are given to the aligner as N. The first tenth of the text, where most are, is left out.

WINDOW = b"\0" * 32768
MAX_UNKNOWN = 8      # bases of a mate that may be unknown; a standard choice, its effect is shown in the notebook


def resync(data):
    bits = np.unpackbits(np.frombuffer(data, np.uint8), bitorder="little")
    n = len(bits) - 13
    field = lambda i, k: sum(bits[i + j:n + i + j].astype(np.int32) << j for j in range(k))
    starts = np.flatnonzero((field(0, 3) == 4) & (field(3, 5) <= 29) & (field(8, 5) <= 29))   # not last, dynamic codes
    for s in starts:
        for size in (4000, len(data)):
            piece = np.packbits(bits[s:s + 8 * size], bitorder="little").tobytes()
            try:
                text = zlib.decompressobj(-15, zdict=WINDOW).decompress(piece)
            except zlib.error:
                break
            if len(text) < 1000 or set(text) - set(range(32, 127)) - {0, 10}:
                break
        else:
            return text
    raise ValueError("no block found")


def _records(url, run, flowcell, mate, at, size):
    """The reads in `size` bytes from `at`: {spot number modulo 100000: (x and y, bases)}, zeros where unknown, and
    how many headers agree on this numbering, with the count for the next best one."""
    text = resync(fetch("https://" + url, at, at + size))
    text = text[len(text) // 10:]
    either = lambda s: b"".join(b"[" + (b"\\" if c in b"+./:-" else b"") + bytes([c]) + b"\0]" for c in s.encode())
    pattern = re.compile(either(f"@{run}.") + b"([\\d\0]{8})" + either(f" {flowcell}:") + b"[\\d\0]{4}" + either(":")
                         + b"([\\d:\0]{7,13})" + either(f"/{mate}\n") + b"([ACGTN\0]{100})" + either("\n+\n"))
    found = [m.groups() for m in pattern.finditer(text)]
    # Where its last digit is unknown the pattern can start a few characters early, which moves the digits to the
    # right. Such a header gives a different first number for each read, a header read right always the same one, so
    # the most common first number is taken. The ten-thousands digit is known only once it has changed: when few
    # headers agree, twice as much is read.
    votes = Counter((int(s[3:]) - i) % 10**5 for i, (s, _, _) in enumerate(found) if b"\0" not in s[3:])
    (first, agree), (_, other) = (votes.most_common(2) + [(None, 0)] * 2)[:2]
    if agree < 50 or agree < 5 * other:
        if size > 4_000_000:
            raise ValueError(f"{run}: spot numbers not found")
        return _records(url, run, flowcell, mate, at, 2 * size)
    return {(first + i) % 10**5: (xy, bases) for i, (_, xy, bases) in enumerate(found)}, (agree, other)


def _same(one, two, both):
    """Share of the known characters of x and y that are the same in the two mates."""
    pairs = [(c, d) for k in both if len(one[k][0]) == len(two[k][0]) for c, d in zip(one[k][0], two[k][0]) if c and d]
    return float(np.mean([c == d for c, d in pairs])) if pairs else 0.0


def middle(run, flowcell, n, size=1_200_000):
    """`n` pairs from the middle of a run (unknown bases as N), and checks on how they were read."""
    urls, sizes = run["fastq_ftp"].split(";"), [int(b) for b in run["fastq_bytes"].split(";")]
    name, per_spot = run["run_accession"], sizes[1] / int(run["read_count"])
    one, agree1 = _records(urls[0], name, flowcell, 1, sizes[0] // 2, size)
    two, agree2 = _records(urls[1], name, flowcell, 2, sizes[1] // 2, size)
    ahead = (next(iter(one)) - next(iter(two)) + 50000) % 10**5 - 50000
    # Mate 2 of the same spots lies `ahead` spots away in its file, give or take a multiple of 100000.
    for turn in sorted(range(-8, 9), key=lambda k: abs(ahead + k * 10**5)):
        at = sizes[1] // 2 + round((ahead + turn * 10**5) * per_spot)
        two, agree2 = _records(urls[1], name, flowcell, 2, at, size)
        both = sorted(set(one) & set(two))
        if _same(one, two, both) > 0.95:
            break
    else:
        raise ValueError(f"{name}: mates not found")
    few = [k for k in both if max(one[k][1].count(b"\0"), two[k][1].count(b"\0")) <= MAX_UNKNOWN]
    pairs = [tuple(m[k][1].replace(b"\0", b"N").decode() for m in (one, two)) for k in few[:n]]
    return pairs, {"pairs read": len(both), "at most 8 unknown": len(few), "headers that agree": min(agree1[0], agree2[0]), "next best numbering": max(agree1[1], agree2[1]),
                   "mates agree on x and y": _same(one, two, both)}


def middle_sample(table, flowcells, n):
    with ThreadPoolExecutor(6) as pool:
        got = list(pool.map(lambda job: middle(*job, n), zip(table, flowcells)))
    return [p for pairs, _ in got for p in pairs], [checks for _, checks in got]
