"""Loading and measures for SPARC dataset 208, version 4 (doi:10.26275/etae-2vnq).

Bayles, Olivas, Denfeld, Woodward, Fei, Gao & Habecker (2018), Scientific Reports,
doi:10.1038/s41598-018-27306-3.

Files are read from the public S3 bucket at the object versions listed in the manifest of version 4,
and checked against the manifest's size and SHA-256 (some entries give no SHA-256). Nothing is written to disk.

Where the methods come from:

- `low_count`: Methods, Bioinformatics, paragraph 1 (no more than 0.2 CPM in at least 7 of 12 samples).
- `tmm`: Methods, Bioinformatics, paragraph 2, names TMM. This is edgeR's calcNormFactors with its
  defaults (reference sample by upper quartile, 30% trim of M, 5% trim of A, factors with product 1).
- `voom_limma`: Methods, Bioinformatics, paragraph 2, names voom and limma with empirical Bayes
  moderation. This is limma's voom (lowess span 0.5, 3 iterations), lmFit with one coefficient per
  sex, contrasts.fit and eBayes, all with their defaults. It is a port, checked in the notebook against
  the p-value the authors deposited for every gene.
- False discovery rate: Benjamini and Hochberg. The dataset's report, DiffExp_Gender.pdf, section 2.3,
  names it.
- `log_cpm`: edgeR's cpm(log=TRUE, prior.count=2), the log-CPM limma's plotMDS computes from counts.
  A standard choice; the notebook also shows voom's log-CPM.
- `mds`: limma's plotMDS. The number of genes is a reading named in the claims file.
- `OUTLIER_COLORS`: the red font colours of the neurochemistry workbook, whose sheet 'Mouse atria' says
  "RED text = outlier".
"""

from __future__ import annotations

import base64
import hashlib
import io
import itertools
import json

import fsspec
import numpy as np
import openpyxl
import pandas as pd
from scipy import special, stats
from statsmodels.nonparametric.smoothers_lowess import lowess

DATASET_ID, DATASET_VERSION = "208", "4"
BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com"
MANIFEST_VERSION = "mijmgTUlDtq8m_vhF.az3sqbLOk7UOfD"
TRANSCRIPTOME = "files/derivative/Mouse_transcriptome_data.xlsx"
NEUROCHEMISTRY = "files/derivative/Neurochem_data_individual_mice.xlsx"
REPORT = "files/derivative/DiffExp_Gender.pdf"
SAMPLES = [f"sFST{i}" for i in range(1, 7)] + [f"sMST{i}" for i in range(1, 7)]
MALE = np.array([s.startswith("sMST") for s in SAMPLES])
OUTLIER_COLORS = {"FFC00000", "FF9C0006", "FFFF0000"}
_files: dict = {}
_manifest: dict = {}


def manifest() -> dict:
    """Path to manifest entry, for every file of version 4."""
    if not _manifest:
        url = f"{BUCKET}/{DATASET_ID}/manifest.json?versionId={MANIFEST_VERSION}"
        with fsspec.open(url, block_size=2**20) as f:
            _manifest.update({e["path"]: e for e in json.loads(f.read())["files"]})
    return _manifest


def sha256_base64(data: bytes) -> str:
    return base64.b64encode(hashlib.sha256(data).digest()).decode()


def read(path: str) -> io.BytesIO:
    """One file of the pinned version, in memory, checked against the size and, where the manifest gives one, the SHA-256."""
    if path not in _files:
        entry = manifest()[path]
        with fsspec.open(f"{BUCKET}/{DATASET_ID}/{path}?versionId={entry['s3VersionId']}", block_size=2**20) as f:
            data = f.read()
        if len(data) != entry["size"] or entry.get("sha256", sha256_base64(data)) != sha256_base64(data):
            raise ValueError(f"size or checksum of {path} differs from the manifest")
        _files[path] = data
    return io.BytesIO(_files[path])


def sha256_hex(path: str) -> str:
    return hashlib.sha256(read(path).getvalue()).hexdigest()


# --- expression ---------------------------------------------------------------

def load_expression() -> pd.DataFrame:
    """Sheet 1: one row per retained gene, with `gene` (symbol) and `ensembl` added."""
    d = pd.read_excel(read(TRANSCRIPTOME), sheet_name="Sheet 1 Expression Data")
    d[["ensembl", "gene"]] = d.GeneId.str.split("|", n=1, expand=True)
    d["Chromosome"] = d.Chromosome.astype(str)
    return d


def raw_counts(d: pd.DataFrame) -> np.ndarray:
    return d[[f"{s}.rawCount" for s in SAMPLES]].to_numpy(float)


def deposited_cpm(d: pd.DataFrame) -> np.ndarray:
    return d[[f"{s}.normalizedCPM" for s in SAMPLES]].to_numpy(float)


def effective_library_sizes(counts: np.ndarray, cpm: np.ndarray) -> np.ndarray:
    """Library size times TMM factor of each sample, from normalized CPM = count / size * 1e6."""
    return (counts * cpm).sum(0) / (cpm * cpm).sum(0) * 1e6


def low_count(counts: np.ndarray, cpm: float = 0.2, samples: int = 7) -> np.ndarray:
    """Genes the paper's filter removes, with CPM from raw library sizes."""
    return (counts / counts.sum(0) * 1e6 <= cpm).sum(1) >= samples


def tmm(counts: np.ndarray, ref: int | None = None) -> np.ndarray:
    """edgeR's TMM normalization factors."""
    counts = counts[counts.sum(1) > 0]
    lib, n = counts.sum(0), counts.shape[1]
    if ref is None:
        upper = np.quantile(counts, 0.75, axis=0) / lib
        ref = int(np.argmin(np.abs(upper - upper.mean())))
    factors = np.ones(n)
    r, nr = counts[:, ref], lib[ref]
    for j in range(n):
        if j == ref:
            continue
        o, no = counts[:, j], lib[j]
        with np.errstate(divide="ignore", invalid="ignore"):
            m = np.log2((o / no) / (r / nr))
            a = (np.log2(o / no) + np.log2(r / nr)) / 2
            v = (no - o) / no / o + (nr - r) / nr / r
        ok = np.isfinite(m) & np.isfinite(a)
        m, a, v = m[ok], a[ok], v[ok]
        k = len(m)
        lo_m, lo_a = np.floor(k * 0.3) + 1, np.floor(k * 0.05) + 1
        rm, ra = stats.rankdata(m), stats.rankdata(a)
        keep = (rm >= lo_m) & (rm <= k + 1 - lo_m) & (ra >= lo_a) & (ra <= k + 1 - lo_a)
        factors[j] = 2 ** (np.sum(m[keep] / v[keep]) / np.sum(1 / v[keep]))
    return factors / np.exp(np.log(factors).mean())


def _trigamma_inverse(x: float) -> float:
    y = 0.5 + 1 / x
    for _ in range(50):
        t = special.polygamma(1, y)
        step = t * (1 - t / x) / special.polygamma(2, y)
        y += step
        if -step / y < 1e-8:
            break
    return float(y)


def voom_limma(counts: np.ndarray, eff: np.ndarray, male: np.ndarray = MALE) -> pd.DataFrame:
    """limma-voom, males against females: log2FC (positive is higher in males), p and FDR per gene."""
    y = np.log2((counts + 0.5) / (eff + 1) * 1e6)
    groups = [~male, male]
    n = len(male)
    fit = np.empty_like(y)
    for g in groups:
        fit[:, g] = y[:, g].mean(1, keepdims=True)
    sd = np.sqrt(((y - fit) ** 2).sum(1) / (n - 2))
    x = y.mean(1) + np.mean(np.log2(eff + 1)) - np.log2(1e6)
    trend = lowess(np.sqrt(sd), x, frac=0.5, it=3, delta=0.01 * np.ptp(x))
    tx, first = np.unique(trend[:, 0], return_index=True)
    w = np.interp(np.log2(2**fit * (eff + 1) / 1e6), tx, trend[first, 1]) ** -4

    means, inverse, rss = [], [], 0
    for g in groups:
        wg = w[:, g]
        mean = (wg * y[:, g]).sum(1) / wg.sum(1)
        rss = rss + (wg * (y[:, g] - mean[:, None]) ** 2).sum(1)
        means.append(mean)
        inverse.append(1 / wg.sum(1))
    df = n - 2
    s2 = rss / df
    z = np.log(np.maximum(s2, 1e-5 * np.median(s2)))
    e = z - special.digamma(df / 2) + np.log(df / 2)
    spread = e.var(ddof=1) - special.polygamma(1, df / 2)
    d0 = 2 * _trigamma_inverse(spread)
    s0 = np.exp(e.mean() + special.digamma(d0 / 2) - np.log(d0 / 2))
    posterior = (df * s2 + d0 * s0) / (df + d0)
    log2fc = means[1] - means[0]
    t = log2fc / np.sqrt(posterior * (inverse[0] + inverse[1]))
    p = 2 * stats.t.sf(np.abs(t), min(df + d0, df * len(s2)))
    return pd.DataFrame({"log2FC": log2fc, "p": p, "fdr": stats.false_discovery_control(p)})


def log_cpm(counts: np.ndarray, eff: np.ndarray, prior: float = 2) -> np.ndarray:
    scaled = prior * eff / eff.mean()
    return np.log2((counts + scaled) / (eff + 2 * scaled) * 1e6)


def mds(y: np.ndarray, top: int) -> np.ndarray:
    """plotMDS: distances are the root mean square of the `top` largest log2 differences of each pair."""
    n = y.shape[1]
    d = np.zeros((n, n))
    for i, j in itertools.combinations(range(n), 2):
        d[i, j] = d[j, i] = np.sqrt(np.sort((y[:, i] - y[:, j]) ** 2)[-top:].mean())
    c = np.eye(n) - 1 / n
    values, vectors = np.linalg.eigh(-0.5 * c @ d**2 @ c)
    order = np.argsort(values)[::-1][:2]
    return vectors[:, order] * np.sqrt(values[order])


# --- neurochemistry -----------------------------------------------------------

# Column of each quantity, by sheet, as its two header rows give them (checked in the notebook).
_COLUMNS = {
    "Mouse atria": {"mg": 3, "DHPG": 5, "NE": 6, "ACh": 7},
    "Mouse Stellate": {"DHPG": 5, "NE": 6, "DOPAC": 7, "DA": 8, "ACh": 9},
    "mouse L-R ventricle": {"mg": 3, "DHPG": 6, "NE": 7, "ACh": 8},
}


def load_neurochemistry() -> pd.DataFrame:
    """One row per value: tissue, side, sex, mouse, what, value, entry (as written), red (marked outlier)."""
    book = openpyxl.load_workbook(read(NEUROCHEMISTRY), data_only=True)
    rows = []
    for sheet, columns in _COLUMNS.items():
        ws = book[sheet]
        for r in range(1, ws.max_row + 1):
            animal, sample = ws.cell(r, 1).value, ws.cell(r, 2).value
            if not (isinstance(animal, str) and " Mouse " in animal):
                continue
            sex, _, number = animal.split()
            side, tissue = sample.split()
            for what, c in columns.items():
                cell = ws.cell(r, c)
                color = cell.font.color
                rows.append({
                    "tissue": tissue, "side": side, "sex": sex, "mouse": int(number), "what": what,
                    "entry": cell.value, "cell": f"{sheet}!{cell.coordinate}",
                    "red": color is not None and color.type == "rgb" and color.rgb in OUTLIER_COLORS})
    d = pd.DataFrame(rows)
    d["value"] = pd.to_numeric(d.entry, errors="coerce")
    return d


READINGS = {
    "all": "all values present (note O6 of the claims file)",
    "marked": "without the values the workbook marks as outliers (used for the outcome)",
    "table1": "also without ACh and NE of male mouse 3 in the right atrium, as Table 1 implies for ACh and may imply for NE",
}


def values(d: pd.DataFrame, tissue: str, side: str, sex: str, what: str, reading: str = "marked") -> pd.Series:
    """One group's values, indexed by mouse; values left out under `reading` are missing."""
    g = d[(d.tissue == tissue) & (d.side == side) & (d.sex == sex) & (d.what == what)].set_index("mouse")
    v = g.value.copy()
    if reading != "all":
        v[g.red] = np.nan
    if reading == "table1" and (tissue, side, sex) == ("Atria", "Right", "Male") and what in ("NE", "ACh"):
        v[3] = np.nan
    return v


def t_unpaired(a: pd.Series, b: pd.Series) -> float:
    """Student's t-test, two-sided, equal variances."""
    return float(stats.ttest_ind(a.dropna(), b.dropna()).pvalue)


def t_paired(a: pd.Series, b: pd.Series) -> float:
    both = pd.concat([a, b], axis=1, keys=["a", "b"]).dropna()
    return float(stats.ttest_rel(both.a, both.b).pvalue)


def shared_measurements(d: pd.DataFrame, tolerance: float = 1e-9) -> pd.DataFrame:
    """Pairs of samples whose two catecholamine ratios agree to `tolerance`, so that one is a multiple of the other.

    Heart: DHPG/NE, compared as amounts (pmol/mg times mg). Stellate: DOPAC/DA and NE/DA, in pmol/ganglion.
    """
    w = d.pivot(index=["tissue", "side", "sex", "mouse"], columns="what", values="value").reset_index()
    out = []
    for heart in (False, True):
        g = w[(w.tissue != "Stellate") == heart]
        names = ["DHPG", "NE"] if heart else ["NE", "DOPAC", "DA"]
        for (_, a), (_, b) in itertools.combinations(g.iterrows(), 2):
            scale = [a[k] * (a.mg if heart else 1) / (b[k] * (b.mg if heart else 1)) for k in names]
            if np.ptp(scale) < tolerance:
                ach = a.ACh * (a.mg if heart else 1) / (b.ACh * (b.mg if heart else 1))
                name = lambda s: f"{s.sex} mouse {s.mouse}, {s.side} {s.tissue}"
                out.append({"sample 1": name(a), "sample 2": name(b), "compared": ", ".join(names),
                            "ratio 1/2": float(np.mean(scale)), "spread of ratios": float(np.ptp(scale)), "ACh ratio 1/2": ach})
    return pd.DataFrame(out)
