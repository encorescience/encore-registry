"""Running the readings of a claim and applying its criterion.

`grid` decodes sessions under readings; `verdict` applies the rule of the protocol (Reader, step 3; Author, step
1.6): the outcome is the one all readings give; when they differ it is that of the base reading, marked as resting
on an assumption. The base reading is the first the claims file lists for every open detail."""
import os
import zlib
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

import numpy as np

import decode as de

PAPER = "farrokhi-2020"
FULL, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"


def seeds(claim):
    s = zlib.crc32(f"{PAPER}/{claim}".encode())
    return [s, s + 1000, s + 2000, s + 3000, s + 4000]


def _one(job):
    tag, key, d, kw = job
    return tag, key, de.run(key, d, **kw)


def _pick(d, kw):
    """Only the features the reading needs, so that they alone are sent to the worker."""
    lp = de.features(d, {**de.BASE, **(kw.get("reading") or {})})
    return {**{k: v for k, v in d.items() if k != "lp40"}, "lp": lp}


def grid(D, jobs, workers=4):
    """jobs: (tag, session key, keyword arguments of decode.run). Returns {tag: {key: (scores, info)}}."""
    for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
        os.environ[v] = "1"                          # read by the spawned workers
    out = {}
    with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as ex:
        for tag, key, r in ex.map(_one, [(t, k, _pick(D[k], kw), kw) for t, k, kw in jobs], chunksize=2):
            out.setdefault(tag, {})[key] = r
    return out


def table(res, method, measure="r", hand=None, feat="main", paradigm=None):
    """Sessions x directions, in session order."""
    m = 0 if measure == "r" else 1
    rows = []
    for k in sorted(res, key=lambda k: (k[0], int(k[1].split("(S")[1][:-1]))):
        if paradigm and k[0] != paradigm:
            continue
        h = hand or {"Ipsilateral": "Right_Wrist", "Contralateral": "Left_Wrist"}[k[0]]
        rows.append([res[k][0][feat, method, h, d][m] for d in de.DIRS])
    return np.array(rows)


def units(a, unit):
    """O6: (a) each session and direction is a value; (b) one value per session."""
    return a.ravel() if unit == "a" else a.mean(1)


def pvals(tabs, unit="a", test="a"):
    """First table against each other one. O7: (a) Friedman then Tukey-Kramer, (b) pairwise rank-sum."""
    v = [units(t, unit) for t in tabs]
    if test == "a":
        return list(de.tukey_friedman(np.array(v).T)[1][0, 1:])
    return [de.rank_sum(v[0], x) for x in v[1:]]


def verdict(claim, f, runs, stat=(("a", "a"),), base="base"):
    """f(result, unit, test) -> (outcome, text). `runs`: {reading: result}. Statistical readings are varied on the
    base decoding, decoding readings under the first statistical one."""
    rows = [(f"{base} | unit {u}, test {t}" if len(stat) > 1 else base,) + f(runs[base], u, t) for u, t in stat]
    rows += [(n,) + f(r, *stat[0]) for n, r in runs.items() if n != base]
    for n, o, txt in rows:
        print(f"{n:34s} {o:21s} {txt}")
    outs = {o for _, o, _ in rows}
    print(f"==> {claim}: {rows[0][1]}" + ("" if len(outs) == 1 else f"  (rests on the base reading; readings give {sorted(outs)})"))
    return rows[0][1], len(outs) > 1


def within(got, want, tol):
    return np.abs(np.asarray(got) - np.asarray(want)) <= np.asarray(tol) + 1e-9
