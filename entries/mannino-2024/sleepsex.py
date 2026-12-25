"""Loading and measures for the mouse sleep data of Dryad dataset 76hdr7t39, version 349471.

Mannino, Green, Murphy, Donohue, Opp & Rowe (2024), Scientific Reports, doi:10.1038/s41598-024-70996-1.

The dataset is one table, a row per mouse, day (`Timepoint` A or B) and hour (`ZT`), with the percentage of the hour,
the mean bout length (s) and the minutes in total sleep (two-state algorithm), NREM, REM-like sleep and WAKE
(three-state algorithm). Dryad files need a token, so the registry stages them (docs/archives/dryad.md); they are read
in place, in memory, and checked against the SHA-256 that Dryad's public file list gives.

Where the parameters come from:

- Models: models.R (glmmTMB and emmeans, the paper's software), simulate.R and power.R, whose headers cite the
  passages. They run in an R environment built from r-environment.txt, which pins every package by its MD5.
- `HOURS` and `hour_rule`: the hours each claim names and the 90% and 50% limits of the claims file's hour pattern rule.
- `MAIN`: the readings adopted where the paper leaves a method open (an assumption). K2 (bs() with df = 3 or 5), N2
  (glmmTMB's nbinom1), minutes summed from the deposited whole minutes, and A1 (each sex contrast adjusted within its own
  day and hour). They are the ones whose sex by day p-values agree with the paper's Table 1; the notebook shows this
  before any claim, and every claim is shown under every reading.
- Percentages: the deposited decimal columns, in which the authors had already moved 0 and 1 inside the interval.
"""

from __future__ import annotations

import hashlib
import io
import os
import subprocess
import tempfile
import urllib.request
import zlib
from pathlib import Path

import numpy as np
import pandas as pd

DATASET, VERSION = "76hdr7t39", "349471"
DATA_FILE = "Sex_Differences_Sleep_Data.csv"
SHA256 = "2ef6fbbf0f9f9fb8c2a846a479deaa704c81e6fd9400c07f88740ace856c2292"
DATA_PATH = Path("/", "tmp", "dryad", DATASET, VERSION, DATA_FILE)      # where the registry stages Dryad's files

MICROMAMBA = ("https://github.com/mamba-org/micromamba-releases/releases/download/2.10.0-0/micromamba-linux-64",
              "443d1d661dae658b6759b11202ab3f914678e4a0fff571d27c0d574182d1b520")
BETAPASS = (("https://cran.r-project.org/src/contrib/BetaPASS_1.1-2.tar.gz",
             "https://cran.r-project.org/src/contrib/Archive/BetaPASS/BetaPASS_1.1-2.tar.gz"),
            "0f1dd0ddd7f86e1aeb0d75ba7a5e9d368d3aa4d8f413aec020b40fb984e5a2ef")
CORES = 4

STATES = ["total", "NREM", "REM", "WAKE"]
PREFIX = {"total": "", "NREM": "nREM_", "REM": "REM_", "WAKE": "WAKE_"}
PCT = {"total": "percent_sleep", "NREM": "nREM_percent_sleep", "REM": "REM_percent_sleep", "WAKE": "WAKE_percent"}
DEC = {"total": "percent_sleepdec", "NREM": "nREM_percent_sleepdec", "REM": "REM_percent_sleepdec", "WAKE": "WAKE_percent_dec"}
BOUT = {s: p + "mean_bout" for s, p in PREFIX.items()}
MINUTES = {s: p + "total_min" for s, p in PREFIX.items()}

MAIN = {"percent": dict(K="K2", N="", zeros="Zdep", re="nested"), "bout": dict(K="K2", N="N2", zeros="drop0", re="nested"),
        "minutes": dict(K="", N="N2", zeros="sumround", re="nested")}

_h = lambda a, b: list(range(a, b + 1))
# claim: measure, state, sign of female minus male, the hours that differ, the hours that are similar
HOURS = {
    "fig1a-total-sleep-percent": ("percent", "total", -1, _h(0, 4) + _h(15, 23), _h(5, 14)),
    "fig1b-nrem-percent": ("percent", "NREM", -1, _h(0, 23), []),
    "fig1c-rem-percent": ("percent", "REM", 1, _h(0, 11), _h(12, 23)),
    "fig1d-wake-percent": ("percent", "WAKE", 1, _h(0, 4) + _h(14, 23), _h(5, 13)),
    "fig5a-total-sleep-bouts": ("bout", "total", -1, _h(0, 11) + _h(17, 22), _h(12, 16)),
    "fig5b-nrem-bouts": ("bout", "NREM", -1, _h(0, 22), [23]),
    "fig5c-rem-bouts (W1)": ("bout", "REM", 1, _h(12, 16), _h(0, 11) + _h(17, 23)),
    "fig5c-rem-bouts (W2)": ("bout", "REM", 1, _h(12, 17), _h(0, 11) + _h(18, 23)),
    "fig5d-wake-bouts": ("bout", "WAKE", 1, _h(12, 15) + _h(17, 21) + [23], _h(0, 11) + [16, 22]),
}


def seeds(claim: str) -> list[int]:
    """The claim's seed and the four more the protocol asks for (docs/protocol.md, Author, step 3)."""
    s = zlib.crc32(f"mannino-2024/{claim}".encode())
    return [s + k for k in (0, 1000, 2000, 3000, 4000)]


def load() -> pd.DataFrame:
    raw = DATA_PATH.read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA256:
        raise ValueError("the file differs from the one Dryad lists for this version")
    d = pd.read_csv(io.BytesIO(raw))
    d["period"] = np.where(d.ZT < 12, "light", "dark")       # from ZT; `LD Cycle` is wrong in three rows
    return d


# --- R ---------------------------------------------------------------------------------------------------------------

def _fetch(urls, sha256: str, to: Path) -> Path:
    for url in ([urls] if isinstance(urls, str) else urls):
        try:
            blob = urllib.request.urlopen(url, timeout=300).read()
        except OSError:
            continue
        if hashlib.sha256(blob).hexdigest() == sha256:
            to.write_bytes(blob)
            return to
    raise RuntimeError(f"could not fetch {urls} with the pinned SHA-256")


class REnvironment:
    """R with the entry's pinned packages, in a temporary directory that goes when `close` is called."""

    def __init__(self):
        self._tmp = tempfile.TemporaryDirectory(prefix="mannino-r-")
        self.root = Path(self._tmp.name)
        mm = _fetch(*MICROMAMBA, self.root / "micromamba")
        mm.chmod(0o755)
        self.env = {**os.environ, "MAMBA_ROOT_PREFIX": str(self.root / "mamba"), "OMP_NUM_THREADS": "1",
                    "OPENBLAS_NUM_THREADS": "1", "TZ": "UTC"}
        self._run(mm, "create", "-y", "-q", "-p", self.root / "r", "--file", Path("r-environment.txt").resolve())
        self.lib = self.root / "lib"
        self.lib.mkdir()
        self._run(self.root / "r/bin/R", "CMD", "INSTALL", "-l", self.lib, _fetch(*BETAPASS, self.root / "BetaPASS_1.1-2.tar.gz"))

    def _run(self, *cmd) -> str:
        r = subprocess.run([str(c) for c in cmd], env=self.env, capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(f"{cmd[0]} failed:\n{r.stdout[-2000:]}\n{r.stderr[-4000:]}")
        return r.stdout

    def versions(self) -> str:
        return self._run(self.root / "r/bin/Rscript", "-e", 'cat(R.version.string, "\\n"); for (p in c("glmmTMB", "TMB", '
                         '"emmeans", "MASS", "betareg")) cat(p, as.character(packageVersion(p)), "\\n")')

    def tables(self, script: str, *args) -> dict[str, pd.DataFrame]:
        """Run one of the entry's R scripts; its CSV outputs as frames. `args` may hold {out}, {data}, {cores}, {lib}."""
        with tempfile.TemporaryDirectory(dir=self.root) as out:
            fill = dict(out=out, data=DATA_PATH, cores=CORES, lib=self.lib)
            self._run(self.root / "r/bin/Rscript", script, *[str(a).format(**fill) for a in args])
            return {p.stem: pd.read_csv(p, dtype={"seed": str}) for p in sorted(Path(out).glob("*.csv"))}

    def close(self):
        self._tmp.cleanup()


def fit_models(r: REnvironment) -> dict[str, pd.DataFrame]:
    """Every reading of the hourly and the daily models: frames `fit`, `sex`, `days`, `means` and `cohorts`."""
    a, b = (r.tables("models.R", kind, "{data}", "{out}", "{cores}") for kind in ("daily", "hourly"))
    m = {}
    for t in ("fit", "sex", "days", "means", "cohorts"):
        m[t] = pd.concat([a[f"daily_{t}"], b[f"hourly_{t}"]], ignore_index=True)
        m[t][["K", "N"]] = m[t][["K", "N"]].fillna("")
    return m


# --- readings and rules -----------------------------------------------------------------------------------------------

READING = ["K", "N", "zeros", "re"]


def rows(t: pd.DataFrame, measure: str, state: str | None = None, **reading) -> pd.DataFrame:
    q = t[t.measure == measure]
    if state:
        q = q[q.state == state]
    for k, v in reading.items():
        q = q[q[k] == v]
    return q


def label(reading) -> str:
    return " ".join(x for x in reading if x)


def is_criterion(measure: str, zeros: str, re: str) -> bool:
    """Whether a fit is one of the claims file's readings; the others are variants."""
    return re == "nested" and zeros not in ("bouts0", "no4")


def hour_rule(h: pd.DataFrame, claim: str, p: str) -> dict:
    """The claims file's hour pattern rule on one fit (24 hours by 2 days), with p-values from column `p`."""
    _, _, sign, differ, similar = HOURS[claim]
    d, s = h[h.ZT.isin(differ)], h[h.ZT.isin(similar)]
    hit = (d[p] < .05) & (np.sign(d.est) == sign)
    ok = s[p] >= .05
    a, b = hit.mean(), (ok.mean() if len(s) else 1.0)
    out = "reproduced" if a >= .9 and b >= .9 else "partially_reproduced" if a >= .5 else "not_reproduced"
    return dict(differ=f"{hit.sum()}/{len(d)}", similar=f"{ok.sum()}/{len(s)}", sign_right=f"{(np.sign(d.est) == sign).sum()}/{len(d)}",
                outcome=out)


def hour_table(m: dict, claim: str) -> pd.DataFrame:
    """The rule under every reading, and under the variants (marked)."""
    measure, state = HOURS[claim][:2]
    out = []
    for r, h in rows(m["sex"], measure, state).groupby(READING):
        for a in ("A1", "A2"):
            main = dict(zip(READING, r)) == MAIN[measure] and a == "A1"
            kind = "adopted" if main else "reading" if is_criterion(measure, r[2], r[3]) else "variant"
            if measure == "percent" and r[2] in ("Z1", "Z2"):
                kind = "raw column"
            out.append(dict(kind=kind, fit=label(r), tukey=a, **hour_rule(h, claim, "p" + a)))
    order = {"adopted": 0, "reading": 1, "raw column": 2, "variant": 3}
    return pd.DataFrame(out).sort_values("kind", key=lambda k: k.map(order), kind="stable").reset_index(drop=True)


def hour_line(m: dict, measure: str, state: str, reading: dict, p: str = "pA1") -> pd.DataFrame:
    """Female minus male (link scale) with its p-value at each hour, one column per day."""
    h = rows(m["sex"], measure, state, **reading)
    f = {d: g.astype({"ZT": int}).set_index("ZT").sort_index() for d, g in h.groupby("day")}
    return pd.DataFrame({f"{d} {n}": g[c].round(3 if n == "F-M" else 4) for d, g in f.items() for n, c in (("F-M", "est"), ("p", p))})


def cohen(d: pd.DataFrame, column: str, by: list[str]) -> pd.DataFrame:
    """E2: female minus male mean of the observed values over their pooled standard deviation."""
    g = d.groupby(by + ["Sex"])[column].agg(["mean", "var", "count"]).unstack("Sex")
    f, m = (g.xs(s, axis=1, level="Sex") for s in ("F", "M"))
    sp = np.sqrt(((f["count"] - 1) * f["var"] + (m["count"] - 1) * m["var"]) / (f["count"] + m["count"] - 2))
    return ((f["mean"] - m["mean"]) / sp).rename("dE2").reset_index()


def daily(d: pd.DataFrame) -> pd.DataFrame:
    """Minutes per mouse and day, summed over ZT from the whole minutes per hour."""
    return (d.groupby(["Cohort", "animal_ID", "Sex", "Timepoint"])[[MINUTES[s] + "_round" for s in STATES]].sum()
            .set_axis(STATES, axis=1).reset_index())


def cohort_table(m: dict, measure: str) -> pd.DataFrame:
    """Cohorts whose random intercept has a 95% interval (mode +- 1.96 conditional SD) without 0, by state and fit."""
    c = rows(m["cohorts"], measure).copy()
    c["z"] = c["mode"] / c["sd"]
    out = []
    for r, h in c.groupby(["state"] + READING):
        s = h[h.z.abs() > 1.96].sort_values("cohort")
        out.append(dict(state=r[0], fit=label(r[1:]), n=len(s), above=", ".join(f"{int(x.cohort)}" for x in s.itertuples() if x.z > 0),
                        below=", ".join(f"{int(x.cohort)}" for x in s.itertuples() if x.z < 0),
                        largest=f"cohort {int(h.loc[h.z.idxmax(), 'cohort'])}, z = {h.z.max():.1f}"))
    return pd.DataFrame(out)
