"""The meta-analysis of Srirangarajan et al. (2021): Table 2 of the paper, read from PubMed Central, and the tests its
text and Table 3 report. These claims use no data of ds003858.

Fixed effects regression of effect size on standard error is Egger's test as `regtest(model="FE")` of the R package
metafor does it (Methods, Meta-analysis): weights 1/SE^2, z from the known variances. The mixed effects variant adds a
between-study variance estimated by REML.
"""

import re
import xml.etree.ElementTree as ET

import numpy as np
import pandas as pd
from scipy import optimize, stats

import midprep as mp

PMC = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8626533"
COLS = ["study", "year", "age", "n", "brand", "field", "band", "mb", "fwhm", "voxdim", "voxel", "flip",
        "ant", "ant_se", "ant_voi", "out", "out_se", "out_voi"]
OSF_META = "https://osf.io/download/m5whe/?version=2"


def _tidy(t):
    t.columns = COLS
    t = t.map(lambda x: re.sub(r"\s+", " ", str(x)).strip() if pd.notna(x) else "")
    for c in ("year", "n", "field", "mb", "fwhm", "voxel", "flip", "ant", "ant_se", "out", "out_se"):
        t[c] = pd.to_numeric(t[c].replace("", np.nan))
    t["band"] = t.band.str.lower()
    return t


def table2():
    root = ET.fromstring(mp.get(PMC))
    for w in root.iter("table-wrap"):
        rows = [["".join(c.itertext()) for c in r if c.tag in ("td", "th")] for r in w.iter("tr")]
        if rows and len(rows[0]) == len(COLS):
            return _tidy(pd.DataFrame([r + [""] * (len(COLS) - len(r)) for r in rows[1:]]))
    raise ValueError("Table 2 not found")


def osf_table():
    import io
    return _tidy(pd.read_csv(io.BytesIO(mp.get(OSF_META)), encoding="utf-8-sig"))


def weighted_mean(d, se):
    w = 1 / se ** 2
    return float((w * d).sum() / w.sum())


def egger(d, se, mixed=False):
    d, se = np.asarray(d, float), np.asarray(se, float)
    X = np.column_stack([np.ones(len(d)), se])
    def fit(tau2):
        w = 1 / (se ** 2 + tau2)
        A = X.T @ (w[:, None] * X)
        b = np.linalg.solve(A, X.T @ (w * d))
        r = d - X @ b
        return b, np.linalg.inv(A), -0.5 * (-np.log(w).sum() + np.linalg.slogdet(A)[1] + (w * r * r).sum())
    tau2 = optimize.minimize_scalar(lambda u: -fit(u)[2], bounds=(0, 10), method="bounded").x if mixed else 0.0
    b, C, _ = fit(tau2)
    return {"slope": b[1], "se": C[1, 1] ** 0.5, "z": b[1] / C[1, 1] ** 0.5}


def regression(x, y):
    r = stats.linregress(x, y)
    return r.rvalue, r.slope / r.stderr, r.pvalue


# --- the authors' published tables of the original data (osf.io/pef8g, folder data) -------------------------

OSF = {"courses": "https://osf.io/download/dkbrz/?version=2",      # trials and VOI time courses, 18 subjects
       "summary": "https://osf.io/download/bdmgk/?version=2",      # per run condition means, SDs and d
       "group": "https://osf.io/download/rxqmy/?version=2",        # group d of Figure 3A
       "snr": "https://osf.io/download/n9d8s/?version=2"}          # per run TSNR
OSF_VOI = {"nacc": "nacc", "ains": "anteriorinsula", "v1": "v1", "m1": "motorcortexL", "mpfc": "mpfc_8mm"}


def osf(name, **kw):
    import io
    return pd.read_csv(io.BytesIO(mp.get(OSF[name])), low_memory=False, **kw)


def osf_trials():
    """The VOI time courses, with the columns the checks use."""
    t = osf("courses", usecols=["subject", "mb", "trial", "trialtype", "rt", "hit", "voi", "tr", "time", "BOLD"])
    return t[t.subject.str.startswith("sub")]


def match_subjects(ev, trials):
    """For every run of the dataset, the run of the authors' table with the most identical response times."""
    q = trials[(trials.voi == "nacc") & (trials.tr == 1)]
    theirs = {k: g.set_index("trial") for k, g in q.groupby(["subject", "mb"])}
    rows = []
    for (s, mb), e in sorted(ev.items()):
        rt = e.set_index("trial").response_time
        n = {k: int(((pd.to_numeric(g.rt, errors="coerce") - rt).abs() < 1e-4)[rt > 0].sum()) for k, g in theirs.items()}
        top = sorted(n, key=n.get, reverse=True)
        rows.append({"subject": s, "mb": mb, "hits": int((rt > 0).sum()), "osf_subject": top[0][0], "osf_mb": int(top[0][1]),
                     "same_rt": n[top[0]], "next_best": n[top[1]]})
    return pd.DataFrame(rows)
