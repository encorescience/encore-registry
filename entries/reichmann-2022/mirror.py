"""Loading and tests for the mirror aggression zebrafish data of EBRAINS VTP5-8J9.

Reichmann, Pilic, Trajanoski & Norton (2022), BMC Biology, doi:10.1186/s12915-022-01298-z.

The EBRAINS dataset (version v1, doi:10.25493/VTP5-8J9, Knowledge Graph id
fe3da318-c8aa-4c83-ba64-1f0c74b00700) holds the paired-end FASTQ files of the 48 RNAseq samples
and four sample sheets, read anonymously through the EBRAINS data proxy. The paper's behavioural
and morphometric values are in its Additional file 2 (publisher supplementary file
12915_2022_1298_MOESM2_ESM.xlsx), streamed from the publisher. Nothing is written to disk.

Where the parameters come from:

- Two-group tests are two-sided Mann-Whitney U tests and two-factor tests are two-way ANOVAs
  (phenotype by sex) followed by Tukey post hoc tests when the interaction is significant, at
  P < 0.05 (Methods, Statistics: "Group differences between the two groups were assessed by
  the Mann-Whitney U test. Group differences for analysis with 2 factors (mirror aggression
  phenotype and sex) were assessed by two-way ANOVA followed by main effect analysis or Tukey
  post hoc test in case of a significant interaction term"). Correlations are Pearson's (same
  passage).
- Whether the Mann-Whitney P is exact or from the normal approximation is not stated (SPSS 26
  and Prism 6 offer both). `mwu` uses scipy's default (exact for samples under 8 without ties)
  and also returns the asymptotic P with tie correction; this is a standard choice, and the
  notebook shows both where they could differ.
- The two-way ANOVA uses type II sums of squares. With n = 6 in each cell (balanced) types I,
  II and III give the same F, so this choice cannot change a result.
- Reads per compressed byte, used only for a timing estimate, come from the first
  `HEAD_BYTES` of a file: a standard choice for an estimate that decides no outcome.
"""

from __future__ import annotations

import io
import time
import zlib
from urllib.parse import quote

import fsspec
import numpy as np
import pandas as pd
import requests
import statsmodels.formula.api as smf
from scipy import stats
from statsmodels.stats.anova import anova_lm
from statsmodels.stats.multicomp import pairwise_tukeyhsd

KG_ID = "fe3da318-c8aa-4c83-ba64-1f0c74b00700"
DOI = "10.25493/VTP5-8J9"
VERSION = "v1"
PROXY = f"https://data-proxy.ebrains.eu/api/v1/public/datasets/{KG_ID}"
ADDITIONAL_FILE_2 = ("https://static-content.springer.com/esm/art%3A10.1186%2Fs12915-022-01298-z/"
                     "MediaObjects/12915_2022_1298_MOESM2_ESM.xlsx")
HEAD_BYTES = 2**16
ALPHA = 0.05


def url(path: str) -> str:
    return f"{PROXY}/{quote(path)}"


def list_files() -> pd.DataFrame:
    """Every object of the dataset version, with its size in bytes."""
    r = requests.get(PROXY, params={"limit": 500}, timeout=60)
    r.raise_for_status()
    objs = r.json()["objects"]
    return pd.DataFrame({"path": [o["name"] for o in objs], "bytes": [o["bytes"] for o in objs]})


def read_csv(path: str) -> pd.DataFrame:
    """A sample sheet (semicolon separated, decimal comma)."""
    with fsspec.open(url(path), "rb") as f:
        return pd.read_csv(io.BytesIO(f.read()), sep=";", decimal=",")


def fastq_samples(files: pd.DataFrame) -> pd.DataFrame:
    """One row per sample: batch, sample name, and the paths and sizes of read 1 and read 2."""
    fq = files[files.path.str.endswith(".fq.gz")].copy()
    fq["batch"] = np.where(fq.path.str.startswith("raw_data/"), 1, 2)
    fq["sample"] = fq.path.str.split("/").str[-2]
    fq["read"] = fq.path.str.extract(r"_([12])\.fq\.gz$")[0].astype(int)
    wide = fq.pivot_table(index=["batch", "sample"], columns="read", values=["path", "bytes"],
                          aggfunc="first")
    wide.columns = [f"{a}_{b}" for a, b in wide.columns]
    return wide.reset_index()


def fastq_head(path: str, nbytes: int = HEAD_BYTES) -> list[tuple[str, str, str]]:
    """The complete records (header, sequence, quality) in the first `nbytes` of a file."""
    with fsspec.open(url(path), "rb", block_size=nbytes) as f:
        raw = f.read(nbytes)
    text = zlib.decompressobj(31).decompress(raw).decode()
    lines = text.split("\n")
    n = (len(lines) - 1) // 4
    return [(lines[4 * i], lines[4 * i + 1], lines[4 * i + 3]) for i in range(n)]


def time_stream(path: str, nbytes: int) -> dict:
    """Stream and decompress the first `nbytes` of a file; reads counted and seconds taken."""
    t0 = time.time()
    d = zlib.decompressobj(31)
    lines = 0
    got = 0
    with fsspec.open(url(path), "rb", block_size=2**22) as f:
        while got < nbytes:
            b = f.read(2**22)
            if not b:
                break
            got += len(b)
            while b:  # the files hold several gzip members one after another
                lines += d.decompress(b).count(b"\n")
                b = d.unused_data if d.eof else b""
                if d.eof:
                    d = zlib.decompressobj(31)
    return {"compressed_bytes": got, "reads": lines // 4, "seconds": time.time() - t0}


def fastq_scan(path: str) -> dict:
    """Stream and decompress a whole file; reads counted, read lengths tallied, seconds taken."""
    t0 = time.time()
    d = zlib.decompressobj(31)
    lengths: dict[int, int] = {}
    rest = b""
    line_no = 0  # index of the next line within the file
    got = 0
    with fsspec.open(url(path), "rb", block_size=2**22) as f:
        while True:
            b = f.read(2**22)
            if not b:
                break
            got += len(b)
            out = []
            while b:  # the files hold several gzip members one after another
                out.append(d.decompress(b))
                b = d.unused_data if d.eof else b""
                if d.eof:
                    d = zlib.decompressobj(31)
            lines = (rest + b"".join(out)).split(b"\n")
            rest = lines.pop()
            first = (1 - line_no) % 4  # sequence lines are those with index 1 modulo 4
            for n in map(len, lines[first::4]):
                lengths[n] = lengths.get(n, 0) + 1
            line_no += len(lines)
    if rest:
        line_no += 1
    return {"compressed_bytes": got, "reads": line_no // 4, "lengths": lengths,
            "seconds": time.time() - t0}


def additional_file_2() -> dict[str, pd.DataFrame]:
    """Every sheet of the paper's Additional file 2, streamed from the publisher."""
    with fsspec.open(ADDITIONAL_FILE_2, "rb") as f:
        data = f.read()
    return pd.read_excel(io.BytesIO(data), sheet_name=None)


def column(df: pd.DataFrame, name: str) -> np.ndarray:
    return df[name].dropna().to_numpy(dtype=float)


def mwu(a, b) -> dict:
    """Two-sided Mann-Whitney U of a against b, with the scipy default and the asymptotic P."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    r = stats.mannwhitneyu(a, b, alternative="two-sided")
    ra = stats.mannwhitneyu(a, b, alternative="two-sided", method="asymptotic")
    return {"n_a": len(a), "n_b": len(b), "mean_a": a.mean(), "mean_b": b.mean(),
            "sem_a": stats.sem(a), "sem_b": stats.sem(b), "U": r.statistic, "p": r.pvalue,
            "p_asymptotic": ra.pvalue,
            # effect size: rank-biserial correlation, positive when a tends to be larger
            "rank_biserial": 2 * r.statistic / (len(a) * len(b)) - 1}


def long_four(df: pd.DataFrame) -> pd.DataFrame:
    """A sheet with columns such as 'HAZ male' or 'LAZf' to long form (value, pheno, sex)."""
    rows = []
    for c in df.columns:
        name = str(c).replace(" ", "")
        pheno = name[:3]
        sex = "f" if name[3:].lower().startswith("f") else "m"
        for v in df[c].dropna():
            rows.append({"value": float(v), "pheno": pheno, "sex": sex, "group": pheno + sex})
    return pd.DataFrame(rows)


def anova2(long: pd.DataFrame) -> pd.DataFrame:
    """Two-way ANOVA, phenotype by sex, with F, degrees of freedom and P per term."""
    model = smf.ols("value ~ C(pheno) * C(sex)", data=long).fit()
    t = anova_lm(model, typ=2)
    t["df_resid"] = model.df_resid
    return t.rename(index={"C(pheno)": "phenotype", "C(sex)": "sex",
                           "C(pheno):C(sex)": "interaction"})


def tukey(long: pd.DataFrame) -> pd.DataFrame:
    """Tukey HSD over the four phenotype and sex groups."""
    res = pairwise_tukeyhsd(long["value"], long["group"])
    return pd.DataFrame(res._results_table.data[1:], columns=res._results_table.data[0])


def pearson(x, y) -> dict:
    r = stats.pearsonr(np.asarray(x, float), np.asarray(y, float))
    return {"n": len(x), "r": r.statistic, "p": r.pvalue}
