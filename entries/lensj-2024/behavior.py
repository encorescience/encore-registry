"""Behaviour of EBRAINS 6B00-3N8 (v1): the summary spreadsheet and the lick signal of training runs.

Performance d' follows the claims file's shared method [D], which cites Methods, Behavioral training,
of Lensjo et al. (2025). `N_CUE` is 162 trials per cue and session (Methods: 54 presentations of each
cue in each of three runs); the spreadsheet gives rates without trial counts, so using it to treat
rates of 0 and 1 is an assumption.
"""

from __future__ import annotations

import re

import numpy as np
import openpyxl
import pandas as pd
from scipy.stats import norm

import ebrains_stream as es

SUMMARY = "data/summary/behavior_summary.xlsx"
N_CUE, N_RUN = 162, 54
OSLO = re.compile("KKL|ING")       # the descriptor's laboratory prefixes; IS and AS mice are from BIDMC/HMS


def sheets() -> list[tuple]:
    """Title of every sheet of the spreadsheet, its rows and columns, and each different text in it that is not an injection."""
    wb = openpyxl.load_workbook(es.read_bytes(SUMMARY), data_only=True)
    out = []
    for ws in wb:
        text = [str(v).strip() for r in ws.iter_rows(values_only=True) for v in r if isinstance(v, str)]
        out.append((ws.title, ws.sheet_state, ws.max_row, ws.max_column, [v for v in dict.fromkeys(text) if v.lower() not in ("cno", "saline")]))
    return out


def load_table() -> pd.DataFrame:
    """One row per mouse and session of the deposited behaviour spreadsheet. The rows of a mouse carry no
    day number; their order is taken as sessions 1, 2, ..."""
    wb = openpyxl.load_workbook(es.read_bytes(SUMMARY), data_only=True)
    out = []
    for ws in wb:
        group = "hM4Di" if "hM4Di" in ws.title else "mRuby3"
        cells = [list(r) for r in ws.iter_rows(values_only=True)]
        for i, row in enumerate(cells):
            for j, v in enumerate(row):
                if v != "Animal ID":
                    continue
                assert [str(x).strip() for x in row[j + 1:j + 5]] == ["hit rate", "fa rate", "d prime", "treatment"]
                mouse = cells[i + 1][j].replace(" ", "")
                for k, r in enumerate(cells[i + 1:], 1):
                    if r[j + 1] is None:
                        break
                    out.append({"group": group, "mouse": mouse, "session": k, "hit": r[j + 1], "fa": r[j + 2],
                                "dprime_file": r[j + 3], "injection": r[j + 4].strip()})
    d = pd.DataFrame(out)
    d["site"] = np.where(d.mouse.str.contains(OSLO) | (d.group == "mRuby3"), "Oslo", "BIDMC")
    return d


def z(rate, n, edge):
    """z of a rate; 0 and 1 (i) replaced by 1/(2N) and 1 - 1/(2N), or (ii) 0.5 added to counts, 1 to N."""
    r = np.asarray(rate, float)
    r = np.clip(r, 1 / (2 * n), 1 - 1 / (2 * n)) if edge == "i" else (r * n + 0.5) / (n + 1)
    return norm.ppf(r)


def dprime(hit, fa, n=N_CUE, edge="i"):
    return z(hit, n, edge) - z(fa, n, edge)


def add_dprime(d: pd.DataFrame) -> list[str]:
    """Adds every reading of [D] and returns their names, the best supported first."""
    d["z diff (i)"] = dprime(d.hit, d.fa)
    d["z diff (ii)"] = dprime(d.hit, d.fa, edge="ii")
    # z(0.5) is 0, so the literal ratio is undefined for a false alarm rate of one half: left out.
    zf = z(d.fa, N_CUE, "i")
    d["ratio (i)"] = z(d.hit, N_CUE, "i") / np.where(zf == 0, np.nan, zf)
    d["file"] = d.dprime_file
    return ["z diff (i)", "z diff (ii)", "ratio (i)", "file"]


def lick_run(reader: es.Reader, f: dict) -> dict:
    """Licks of one training run against its trial table: the response window is the 2 s after the 3-s cue
    (Methods, Behavioral training). A lick is a rising edge of the lick signal."""
    x, t = reader.array(f, "Licking"), reader.array(f, "Licking/t")
    up = t[1:][(x[1:] > 0.5 * x.max()) & (x[:-1] <= 0.5 * x.max())] if x.max() > 1 else np.zeros(0)
    start, kind = f["trials"]["start"], f["trials"]["type"]
    n = lambda a, b: np.searchsorted(up, b) - np.searchsorted(up, a)
    window, trial = n(start + 3, start + 5), n(start, start + 5)
    out = {k: f[k] for k in ("subject", "day", "run", "injection")}
    out.update({f"rate {k}": float((window[kind == k] > 0).mean()) for k in ("Plus", "Minus", "Neutral")})
    out.update({f"n {k}": int((kind == k).sum()) for k in ("Plus", "Minus", "Neutral")})
    out.update({"licks": len(up), "licks/s run": len(up) / (t[-1] - t[0]),
                "licks/s trials": trial.sum() / (5 * len(start)),
                "first lick before 1 s": float((n(start, start + 1) > 0).mean())})
    return out
