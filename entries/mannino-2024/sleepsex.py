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
- `MAIN`: the readings adopted where the paper leaves a method open (an assumption). K2 (bs() with df = 3 or 5) and N2
  (glmmTMB's nbinom1) are the ones whose sex by day p-values are closest to the paper's Table 1; the notebook shows this
  before any claim. Table 1 cannot separate the other choices: minutes summed from the deposited whole minutes (the
  column made for a count model), A1 (each sex contrast adjusted within its own day and hour, nearer to the p-values
  printed for daily REM-like sleep) and E1 (d by emmeans' eff_size, the package the paper names). Every claim is shown
  under every reading.
- Percentages: the deposited decimal columns, in which the authors had already moved 0 and 1 inside the interval
  (an assumption; Z1 and Z2 on the raw percentages are the claims file's readings, and are shown).
- `NO_COHORT`: the model that gives the twelve p-values of the paper's Table 1 (no cohort intercept, bout lengths of 0
  kept). It matches the paper's sex contrasts only in part. It is not the model of the Methods, decides no outcome, and
  is shown beside the readings.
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
README_SHA256 = "24ea9ebb7e6dd220f80ec757faf4ab2b0207047791ef7dd1ac1f87a1b6f2f903"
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

NO_COHORT = {"percent": dict(K="K2", N="", zeros="Zdep", re="animal"), "bout": dict(K="K2", N="N2", zeros="bouts0", re="animal"),
           "minutes": dict(K="", N="N2", zeros="sumround", re="animal")}
VARIANTS = ("bouts0", "no4", "no123", "aligned")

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


def readme() -> str:
    raw = DATA_PATH.with_name("README.md").read_bytes()
    if hashlib.sha256(raw).hexdigest() != README_SHA256:
        raise ValueError("the README differs from the one read for this version")
    return raw.decode()


def modelled(d: pd.DataFrame, measure: str, state: str, zeros: str) -> pd.DataFrame:
    """The rows of the table that a fit used."""
    if measure == "bout" and zeros != "bouts0":
        d = d[d[BOUT[state]] > 0]
    return d[~d.Cohort.isin({"no4": [4], "no123": [1, 2, 3]}.get(zeros, []))]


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
    for t in ("fit", "sex", "days", "means", "cohorts", "animals"):
        m[t] = pd.concat([a[f"daily_{t}"], b[f"hourly_{t}"]], ignore_index=True)
        m[t][["K", "N"]] = m[t][["K", "N"]].fillna("")
    # Bout lengths without overdispersion drive the dispersion to its limit (0 for nbinom1, infinity for nbinom2).
    # The fit is then a Poisson model, and d, a difference divided by that dispersion, is not defined.
    f = m["fit"]
    f["at_limit"] = (f.measure == "bout") & np.where(f.N == "N2", f.sigma < 1e-4, f.sigma > 1e5)
    key = ["measure", "state"] + READING
    lim = m["sex"][key].merge(f[key + ["at_limit"]], on=key, how="left").at_limit.to_numpy()
    m["sex"]["dE1"] = m["sex"].dE1.where(~lim)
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
    return re == "nested" and zeros not in VARIANTS


def hour_rule(h: pd.DataFrame, claim: str, p: str) -> dict:
    """The claims file's hour pattern rule on one fit (24 hours by 2 days), with p-values from column `p`."""
    _, _, sign, differ, similar = HOURS[claim]
    d, s = h[h.ZT.isin(differ)], h[h.ZT.isin(similar)]
    hit = (d[p] < .05) & (np.sign(d.est) == sign)
    against = (d[p] < .05) & (np.sign(d.est) == -sign)
    ok = s[p] >= .05
    a, b = hit.mean(), (ok.mean() if len(s) else 1.0)
    out = "reproduced" if a >= .9 and b >= .9 else "partially_reproduced" if a >= .5 else "not_reproduced"
    return dict(differ=f"{hit.sum()}/{len(d)}", similar=f"{ok.sum()}/{len(s)}", sign_right=f"{(np.sign(d.est) == sign).sum()}/{len(d)}",
                opposite=f"{against.sum()}/{len(d)}", outcome=out)


def hour_table(m: dict, claim: str) -> pd.DataFrame:
    """The rule under every reading, and under the variants (marked)."""
    measure, state = HOURS[claim][:2]
    out = []
    for r, h in rows(m["sex"], measure, state).groupby(READING):
        for a in ("A1", "A2"):
            main = dict(zip(READING, r)) == MAIN[measure] and a == "A1"
            kind = "adopted" if main else "reading" if is_criterion(measure, r[2], r[3]) else "variant"
            if measure == "percent" and r[2] in ("Z1", "Z2"):
                kind = "reading, raw %"
            out.append(dict(kind=kind, fit=label(r), tukey=a, **hour_rule(h, claim, "p" + a)))
    order = {"adopted": 0, "reading": 1, "reading, raw %": 2, "variant": 3}
    return pd.DataFrame(out).sort_values("kind", key=lambda k: k.map(order), kind="stable").reset_index(drop=True)


def hour_line(m: dict, measure: str, state: str, reading: dict, p: str = "pA1") -> pd.DataFrame:
    """Female minus male (link scale) with its p-value at each hour, one column per day."""
    h = rows(m["sex"], measure, state, **reading)
    f = {d: g.astype({"ZT": int}).set_index("ZT").sort_index() for d, g in h.groupby("day")}
    return pd.DataFrame({f"{d} {n}": g[c].round(3 if n == "F-M" else 4) for d, g in f.items() for n, c in (("F-M", "est"), ("p", p))})


def significant(m: dict, measure: str, state: str, reading: dict, p: str = "pA1") -> pd.DataFrame:
    """The hours with p < 0.05, by day and by the sex that has more."""
    h = rows(m["sex"], measure, state, **reading)
    h = h[h[p] < .05].astype({"ZT": int}).sort_values("ZT")
    zt = lambda q: ", ".join(map(str, q.ZT)) or "none"
    return pd.DataFrame([{"day": d, "females higher at ZT": zt(q[q.est > 0]), "females lower at ZT": zt(q[q.est < 0])}
                         for d in ("A", "B") for q in [h[h.day == d]]])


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


# --- the rules of the other model claims, so that every claim can be judged under any model -----------------------------

D_HOURLY = {"total": (.11, .011), "NREM": (.10, .01), "REM": (.01, .005), "WAKE": (.10, .01)}
D_BOUT = {"total": (.01, .005), "NREM": (.02, .005), "REM low": (.15, .015), "REM": (.28, .028), "WAKE": (.01, .005)}
D_DAILY = {"REM low": (1.72, .172), "REM": (2.23, .223), "sleep": (.06, .006), "WAKE": (.07, .007)}


def effect_rule(claim: str, v: dict) -> str:
    """The criteria of the three effect size claims, on the measured |d| (NaN where there is none)."""
    tol = {"hourly": D_HOURLY, "bout": D_BOUT, "daily": D_DAILY}[claim]
    if all(abs(v[k] - x) <= t for k, (x, t) in tol.items()):
        return "reproduced"
    if claim == "hourly":                 # a state without a significant hour has no d, so none above 0.20
        part = not any(v[k] > .2 for k in tol)
    elif claim == "bout":                 # an undefined d for REM-like sleep does not exceed the others
        part = max(v["total"], v["NREM"], v["WAKE"]) <= .2 and v["REM"] > max(v["total"], v["NREM"], v["WAKE"])
    else:
        part = v["REM low"] > .8 and v["sleep"] <= .2 and v["WAKE"] <= .2
    return "partially_reproduced" if part else "not_reproduced"


def dark_rule(part1: bool, larger: int) -> str:
    return ["not_reproduced", "partially_reproduced", "reproduced"][int(part1) + int(larger >= 3)]


def judge(m: dict, percent: dict, bout: dict, minutes: dict, p: str) -> dict[str, str]:
    """The outcome of every claim about the sex contrasts if these fits decided it (d by E1; dark period by G3)."""
    out = {}
    def fit(measure, state):
        read = {"percent": percent, "bout": bout, "minutes": minutes}[measure]
        if measure == "bout" and state == "WAKE":       # no hour without a bout, so the zeros do not matter
            read = {**read, "zeros": "drop0"}
        return rows(m["sex"], measure, state, **read)
    for claim, (measure, state, *_) in HOURS.items():
        out[claim] = hour_rule(fit(measure, state), claim, p)["outcome"]
    for claim, state, sign in (("fig3a-total-sleep-minutes", "total", -1), ("fig3b-nrem-minutes", "NREM", -1),
                               ("fig3c-rem-minutes", "REM", 1), ("fig3d-wake-minutes", "WAKE", 1)):
        q = fit("minutes", state)
        out[claim] = ["not_reproduced", "partially_reproduced", "reproduced"][int(((q[p] < .05) & (np.sign(q.est) == sign)).sum())]
    for claim, measure in (("hourly", "percent"), ("bout", "bout")):
        v = {}
        for s in STATES:
            q = fit(measure, s); e = q[q[p] < .05].dE1.abs(); v[s], v[f"{s} low"] = e.max(), e.min()
        out[{"hourly": "hourly-percent-effect-sizes", "bout": "fig5-bout-effect-sizes"}[claim]] = effect_rule(claim, v)
    e = {s: fit("minutes", s).dE1.abs() for s in STATES}
    out["fig3-daily-effect-sizes"] = effect_rule("daily", {"REM low": e["REM"].min(), "REM": e["REM"].max(),
                                                          "sleep": max(e["total"].max(), e["NREM"].max()), "WAKE": e["WAKE"].max()})
    counts = {s: g3(fit("bout", s), p) for s in STATES}
    light, dark = g3(fit("percent", "total"), p)
    out["dark-period-largest-differences (G3)"] = dark_rule(dark > light, sum(b > a for a, b in counts.values()))
    return out


def g3(h: pd.DataFrame, p: str) -> tuple[int, int]:
    """Tests with p < 0.05 in the light and in the dark."""
    return int((h[h.ZT < 12][p] < .05).sum()), int((h[h.ZT >= 12][p] < .05).sum())
