"""Loading, differential expression and enrichment for the rat stellate ganglion RNAseq of SPARC:139.

Bardsley et al. (2018), Scientific Reports, doi:10.1038/s41598-018-26651-7.

The dataset holds the results of the paper's analysis: mean normalised counts per strain, the
DESeq2 table, and the GO and KEGG enrichment tables. The counts of each sample are in the paper's
GEO deposit, GSE110197, as Salmon `quant.sf` files. Everything is read into memory; nothing is
written to disk.

Where the methods and parameters come from:

- Salmon output summarised to genes with tximport 1.4.0, DESeq2 1.16.1, Wistar against SHR, BH
  adjusted p < 0.05: Methods, Differential Expression Analysis. R is not available in the entry's
  locked environment, so `gene_counts` and `deseq2` follow the source code of those two versions
  (`summarizeToGene.R`; `core.R`, `results.R`) for a design with two groups. The notebook compares
  the result with the deposited DESeq2 table. DESeq2's defaults apply where the paper is silent.
- enrichGO and enrichKEGG of clusterProfiler 3.4.4, BH correction, `simplify` at 0.7 on the
  adjusted p-value: Methods, Gene ontology and KEGG analysis. `enrich` and `simplify` follow the
  source of clusterProfiler 3.4.4, DOSE 3.2.0 and GOSemSim 2.2.0 (Wang similarity). Gene sets of 10
  to 500 genes are that version's default (claims file, D5).
- GO annotation: org.Rn.eg.db 3.4.1, the rat annotation package of Bioconductor 3.5, the release that
  holds DESeq2 1.16.1, tximport 1.4.0 and clusterProfiler 3.4.4. The paper does not name the release
  (claims file, D4); the notebook shows that its gene counts are those in the deposited GO tables.
  The GO graph for `simplify` is the one inside GOSemSim 2.2.0.
- KEGG annotation: the rat pathways in EGSEAdata 1.4.0 (Bioconductor 3.5), downloaded from KEGG on
  7 March 2017 according to that package. It is the dated release nearest to the paper that was found.
- RefSeq transcripts are mapped to gene symbols with org.Rn.eg.db 3.4.1. The paper does not say
  which table it used.
"""

from __future__ import annotations

import base64
import gzip
import hashlib
import io
import json
import sqlite3
import tarfile
from xml.etree import ElementTree

import aiohttp
import fsspec
import numpy as np
import pandas as pd
import rdata
from scipy import stats
from scipy.special import digamma, gammaln, polygamma
from statsmodels.nonparametric.smoothers_lowess import lowess

DATASET, VERSION = "sparc:139", "3"
BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com/139/"
MANIFEST_VERSION = "qBXFwE4Wq19Cegz5PzYDmIBkpIYHYIEJ"

GEO_URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE110nnn/GSE110197/suppl/GSE110197_RAW.tar"
BIOC = "https://bioconductor.org/packages/3.5/data/"
GEO_MATRIX_URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE110nnn/GSE110197/matrix/GSE110197_series_matrix.txt.gz"
ORG_URL = BIOC + "annotation/src/contrib/org.Rn.eg.db_3.4.1.tar.gz"
# The next release (Bioconductor 3.6, Entrez Gene of 6 November 2017), read only for its gene names.
ORG_NEXT_URL = "https://bioconductor.org/packages/3.6/data/annotation/src/contrib/org.Rn.eg.db_3.5.0.tar.gz"
GOSEMSIM_URL = "https://bioconductor.org/packages/3.5/bioc/src/contrib/GOSemSim_2.2.0.tar.gz"
KEGG_URL = BIOC + "experiment/src/contrib/EGSEAdata_1.4.0.tar.gz"
# Later releases of the package, read only to see whether they hold a later KEGG.
KEGG_LATER_URLS = {
    "1.8.0": "https://bioconductor.org/packages/3.7/data/experiment/src/contrib/EGSEAdata_1.8.0.tar.gz",
    "1.14.0": "https://bioconductor.org/packages/3.10/data/experiment/src/contrib/EGSEAdata_1.14.0.tar.gz"}
# Full text of the authors' data descriptor (doi:10.1038/sdata.2018.123), read only to look for qRT-PCR data.
DESCRIPTOR_URLS = (
    "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6018517&rettype=xml",
    "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6018517/fullTextXML")
ENA_URL = ("https://www.ebi.ac.uk/ena/portal/api/filereport?accession=SRP132271&result=read_run"
           "&fields=run_accession,sample_title,read_count&format=json")

SAMPLES = ["Wistar1", "Wistar2", "Wistar3", "Wistar4", "SHR1", "SHR2", "SHR3", "SHR4"]
IS_SHR = np.array([s.startswith("SHR") for s in SAMPLES])

MIN_DISP = 1e-8   # DESeq2's lower bound for a dispersion

HASHES: dict[str, str] = {}   # SHA-256 of what was read, filled in as it is read


# ---------------------------------------------------------------- reading

def manifest() -> dict[str, dict]:
    """The pinned version's file list, by path."""
    with fsspec.open(f"{BUCKET}manifest.json?versionId={MANIFEST_VERSION}", block_size=2**20) as f:
        return {x["path"]: x for x in json.load(f)["files"]}


def read_bytes(path: str, files: dict[str, dict]) -> bytes:
    """One file of the dataset, checked against the manifest's SHA-256."""
    with fsspec.open(f"{BUCKET}{path}?versionId={files[path]['s3VersionId']}", block_size=2**20) as f:
        data = f.read()
    digest = hashlib.sha256(data)
    if base64.b64encode(digest.digest()).decode() != files[path]["sha256"]:
        raise ValueError(f"{path}: checksum differs from the manifest")
    HASHES[path] = digest.hexdigest()
    return data


def read_csv(path: str, files: dict[str, dict]) -> pd.DataFrame:
    return pd.read_csv(io.BytesIO(read_bytes(path, files)), index_col=0)


def _download(url: str, **options) -> bytes:
    with fsspec.open(url, block_size=2**20, **options) as f:
        data = f.read()
    HASHES[url] = hashlib.sha256(data).hexdigest()
    return data


def geo_quant() -> dict[str, pd.DataFrame]:
    """Salmon's quant.sf of each sample, from the paper's GEO deposit; `attrs` holds the file's accession."""
    out = {}
    with tarfile.open(fileobj=io.BytesIO(_download(GEO_URL))) as tar:
        for member in tar.getmembers():
            name = member.name.split("_")[1].split("quant")[0]
            text = gzip.decompress(tar.extractfile(member).read())
            out[name] = pd.read_csv(io.BytesIO(text), sep="\t", index_col=0)
            out[name].attrs["accession"] = member.name.split("_")[0]
    return {s: out[s] for s in SAMPLES}


def geo_records() -> pd.DataFrame:
    """GEO's own record of each sample (title and strain), by accession, from the series matrix."""
    rows = [line.split("\t") for line in gzip.decompress(_download(GEO_MATRIX_URL)).decode().splitlines()
            if line.startswith("!Sample_")]

    def values(key, start=""):
        return next(v for k, *v in ([x.strip('"') for x in r] for r in rows) if k == key and v[0].startswith(start))

    return pd.DataFrame({"title": values("!Sample_title"),
                         "strain": [x.removeprefix("strain: ") for x in values("!Sample_characteristics_ch1", "strain: ")]},
                        index=values("!Sample_geo_accession"))


def ena_reads() -> pd.DataFrame:
    """Read pairs per run of SRP132271, as the archive counts them."""
    d = pd.DataFrame(json.loads(_download(ENA_URL))).sort_values("run_accession", ignore_index=True)
    # The service returns the runs in any order, so the hash is that of the sorted table.
    HASHES[ENA_URL] = hashlib.sha256(d.to_csv(index=False).encode()).hexdigest()
    d["read_count"] = d.read_count.astype(int)
    d["sample"] = d.sample_title.str.replace(r".*_16_(\w+)_(\d)$", r"\1\2", regex=True)
    return d


def _member(url: str, wanted: str) -> bytes:
    with tarfile.open(fileobj=io.BytesIO(_download(url)), mode="r|gz") as tar:
        for member in tar:
            if member.name.endswith(wanted):
                return tar.extractfile(member).read()
    raise KeyError(wanted)


def _sqlite(url: str, wanted: str) -> sqlite3.Connection:
    db = sqlite3.connect(":memory:")
    db.deserialize(_member(url, wanted))
    return db


def load_org(url: str = ORG_URL) -> sqlite3.Connection:
    return _sqlite(url, "org.Rn.eg.sqlite")


def load_go_graph() -> pd.DataFrame:
    """GOSemSim's table of GO terms and their parents (go_id, Term, Ontology, relationship, parent)."""
    return rdata.read_rda(io.BytesIO(_member(GOSEMSIM_URL, "data/gotbl.rda")))["gotbl"]


def kegg_sets(url: str = KEGG_URL) -> dict[str, set[str]]:
    """Rat KEGG pathways as {'rno04713 Circadian entrainment': Entrez ids}."""
    raw = rdata.read_rda(io.BytesIO(_member(url, "data/kegg.pathways.rda")))
    sets = raw["kegg.pathways"]["rat"]["kg.sets"]
    return {str(k): {str(g) for g in v} for k, v in sets.items()}


def descriptor() -> ElementTree.Element | None:
    """The data descriptor's article, from NCBI or else Europe PMC; None when neither answers in time."""
    limit = {"timeout": aiohttp.ClientTimeout(total=30)}
    for url in DESCRIPTOR_URLS * 2:
        try:
            article = ElementTree.fromstring(_download(url, client_kwargs=limit))
        except (OSError, ElementTree.ParseError, aiohttp.ClientError):
            continue
        if article.find(".//body") is not None:
            return article
    return None


# ---------------------------------------------------------------- counts and DESeq2

def refseq_symbols(org: sqlite3.Connection) -> pd.Series:
    d = pd.read_sql("select accession, symbol from refseq join gene_info using (_id)", org)
    return d.drop_duplicates("accession").set_index("accession").symbol


def gene_counts(quant: dict[str, pd.DataFrame], symbols: pd.Series):
    """tximport (countsFromAbundance = 'no'): rounded counts and average transcript lengths by gene."""
    genes = pd.Series(quant[SAMPLES[0]].index).map(symbols).to_numpy()
    keep = pd.notna(genes)
    g = genes[keep]

    def by_gene(column):
        return pd.DataFrame({s: column(q)[keep].groupby(g).sum() for s, q in quant.items()})

    counts, tpm = by_gene(lambda q: q.NumReads), by_gene(lambda q: q.TPM)
    length = by_gene(lambda q: q.TPM * q.EffectiveLength) / tpm
    simple = pd.concat([q.EffectiveLength for q in quant.values()], axis=1).mean(axis=1)[keep].groupby(g).mean()
    geometric = np.exp(np.log(length).mean(axis=1)).fillna(simple)
    length = length.apply(lambda c: c.fillna(geometric))
    return counts.round(), length, int((~keep).sum())


def _size_factors(x: np.ndarray) -> np.ndarray:
    ok = (x > 0).all(axis=1)
    logs = np.log(x[ok])
    return np.exp(np.median(logs - logs.mean(axis=1, keepdims=True), axis=0))


def norm_factors(counts: np.ndarray, length: np.ndarray) -> np.ndarray:
    """estimateSizeFactors with the average transcript lengths as offsets."""
    nm = length / np.exp(np.log(length).mean(axis=1, keepdims=True))
    nf = nm * _size_factors(counts / nm)
    return nf / np.exp(np.log(nf).mean(axis=1, keepdims=True))


def _log_posterior(log_alpha, y, mu, cells, prior_mean, prior_var, slope=False):
    """Cox-Reid adjusted negative binomial log likelihood of each gene, or its slope in log dispersion."""
    alpha = np.exp(log_alpha)[:, None]
    r, w = 1 / alpha, 1 / (1 / mu + alpha)
    if slope:
        cr = 0.5 * sum((w[:, c] ** 2).sum(1) / w[:, c].sum(1) for c in cells)
        ll = r[:, 0] ** 2 * (digamma(r) + np.log1p(mu * alpha) - mu * alpha / (1 + mu * alpha)
                             - digamma(y + r) + y / (mu + r)).sum(1)
        out = (ll + cr) * alpha[:, 0]
        return out if prior_mean is None else out - (log_alpha - prior_mean) / prior_var
    cr = -0.5 * sum(np.log(w[:, c].sum(1)) for c in cells)
    out = (gammaln(y + r) - gammaln(r) - y * np.log(mu + r) - r * np.log1p(mu * alpha)).sum(1) + cr
    return out if prior_mean is None else out - 0.5 * (log_alpha - prior_mean) ** 2 / prior_var


def _fit_dispersion(y, mu, cells, start, prior_mean=None, prior_var=None, tol=1e-6, maxit=100):
    """fitDisp of DESeq2's C++ code: a line search over log dispersion from `start`.

    The search is copied step for step, since where it stops for genes with almost no dispersion
    decides which genes enter the trend and the prior. Returns the estimates, whether each search
    converged, and whether it raised the likelihood.
    """
    n = len(y)
    a = np.log(start)

    def at(rows, x, slope=False):
        return _log_posterior(x, y[rows], mu[rows], cells, None if prior_mean is None else prior_mean[rows],
                              prior_var, slope)

    every = np.arange(n)
    lp, slope = at(every, a), at(every, a, True)
    first = lp.copy()
    kappa, accepted, steps = np.ones(n), np.zeros(n, int), np.zeros(n, int)
    active = np.ones(n, bool)
    for _ in range(maxit):
        i = np.flatnonzero(active)
        if not len(i):
            break
        steps[i] += 1
        propose = a[i] + kappa[i] * slope[i]
        kappa[i] = np.where(propose < -30, (-30 - a[i]) / slope[i], kappa[i])
        kappa[i] = np.where(propose > 10, (10 - a[i]) / slope[i], kappa[i])
        to = a[i] + kappa[i] * slope[i]
        new = at(i, to)
        good = new >= lp[i] + kappa[i] * 1e-4 * slope[i] ** 2
        kappa[i[~good]] /= 2
        i, to, new = i[good], to[good], new[good]
        accepted[i] += 1
        a[i] = to
        small = new - lp[i] < tol
        lp[i[small]] = new[small]
        stop = small | (to < np.log(1e-9))
        active[i[stop]] = False
        i, new = i[~stop], new[~stop]
        lp[i] = new
        slope[i] = at(i, a[i], True)
        kappa[i] = np.minimum(kappa[i] * 1.1, 1)
        kappa[i[accepted[i] % 5 == 0]] /= 2
    return np.exp(a), steps < maxit, lp >= first + np.abs(first) / 1e6


def _grid_dispersion(y, mu, cells, prior_mean=None, prior_var=None):
    """The fallback for searches that did not converge: a grid, then a finer one around its best point."""
    low, high = np.full(len(y), np.log(1e-8)), np.full(len(y), np.log(max(10, y.shape[1])))
    for _ in range(2):
        grid = np.linspace(low, high, 20)
        f = np.array([_log_posterior(g, y, mu, cells, prior_mean, prior_var) for g in grid])
        best = grid[f.argmax(0), np.arange(len(y))]
        step = (high - low) / 19
        low, high = best - step, best + step
    return np.exp(best)


def _gamma_fit(x, y, start):
    """glm(y ~ x, family = Gamma(link = 'identity')) by iteratively reweighted least squares."""
    b = np.array(start, float)
    for _ in range(50):
        mu = b[0] + b[1] * x
        w = 1 / mu**2
        X = np.column_stack([np.ones_like(x), x])
        new = np.linalg.solve(X.T @ (w[:, None] * X), X.T @ (w * y))
        done = np.abs(new - b).max() < 1e-9
        b = new
        if done:
            break
    return b


def _dispersion_trend(means, disps):
    coef = np.array([0.1, 1.0])
    for _ in range(12):
        resid = disps / (coef[0] + coef[1] / means)
        good = (resid > 1e-4) & (resid < 15)
        new = _gamma_fit(1 / means[good], disps[good], coef)
        if (new <= 0).any():
            raise RuntimeError("parametric dispersion fit failed")
        change = (np.log(new / coef) ** 2).sum()
        coef = new
        if change < 1e-6:
            return coef
    raise RuntimeError("dispersion fit did not converge")


def _wald(y, nf, alpha, shr):
    """nbinomWaldTest without a prior: natural-log effect of SHR, its standard error, mu and hat values."""
    X = np.column_stack([np.ones(len(shr)), shr.astype(float)])
    ridge = np.eye(2) * 1e-6 / np.log(2) ** 2
    start = np.log(y / nf + 0.1)
    beta = start @ np.linalg.pinv(X).T
    a = alpha[:, None]
    old, active = np.full(len(y), np.nan), np.ones(len(y), bool)

    def moments(b, rows):
        mu = np.maximum(nf[rows] * np.exp(b @ X.T), 0.5)
        w = mu / (1 + a[rows] * mu)
        return mu, w, np.einsum("gi,ij,ik->gjk", w, X, X)

    for _ in range(100):
        rows = np.flatnonzero(active)
        if not len(rows):
            break
        mu, w, xwx = moments(beta[rows], rows)
        z = np.log(mu / nf[rows]) + (y[rows] - mu) / mu
        beta[rows] = np.linalg.solve(xwx + ridge, np.einsum("gi,ij->gj", w * z, X)[:, :, None])[:, :, 0]
        mu, _, _ = moments(beta[rows], rows)
        dev = -2 * stats.nbinom.logpmf(y[rows], 1 / a[rows], 1 / (1 + a[rows] * mu)).sum(1)
        done = np.abs(dev - old[rows]) / (np.abs(dev) + 0.1) < 1e-8
        old[rows] = dev
        active[rows[done]] = False
    mu, w, xwx = moments(beta, np.arange(len(y)))
    inv = np.linalg.inv(xwx + ridge)
    se = np.sqrt((inv @ xwx @ inv)[:, 1, 1])
    hat = w * np.einsum("ij,gjk,ik->gi", X, inv, X)
    return beta[:, 1], se, mu, hat


def _max_cooks(y, nf, mu, hat, shr):
    """The largest Cook's distance of each gene (cells of 4: trim 1/4, scale 1.86)."""
    norm = y / nf
    var = []
    for cell in (shr, ~shr):
        x = norm[:, cell]
        sq = (x - stats.trim_mean(x, 0.25, axis=1)[:, None]) ** 2
        var.append(1.86 * stats.trim_mean(sq, 0.25, axis=1))
    m = norm.mean(1)
    disp = np.maximum((np.max(var, axis=0) - m) / m**2, 0.04)[:, None]
    return ((y - mu) ** 2 / (mu + disp * mu**2) / 2 * hat / (1 - hat) ** 2).max(1)


def bh(p: np.ndarray) -> np.ndarray:
    """Benjamini-Hochberg adjusted p-values; NaN stays NaN and is not counted."""
    p = np.asarray(p, float)
    out = np.full(len(p), np.nan)
    ok = ~np.isnan(p)
    out[ok] = stats.false_discovery_control(p[ok]) if ok.any() else []
    return out


def filtered_bh(base_mean: np.ndarray, p: np.ndarray, alpha: float) -> tuple[np.ndarray, float]:
    """results(): BH after independent filtering on the mean count, optimised for `alpha`."""
    theta = np.linspace((base_mean == 0).mean(), 0.95, 50)
    cuts = np.quantile(base_mean, theta)
    padj = [bh(np.where(base_mean >= c, p, np.nan)) for c in cuts]
    rejected = np.array([(q < alpha).sum() for q in padj], float)
    j = 0
    if rejected.max() > 10:
        fit = lowess(rejected, theta, frac=1 / 5, it=3, delta=0.01 * np.ptp(theta), return_sorted=False)
        some = rejected > 0
        above = rejected > fit.max() - np.sqrt(((rejected - fit)[some] ** 2).mean())
        j = int(np.argmax(above)) if above.any() else 0
    return padj[j], float(cuts[j])


def _trend(y, nf, cells):
    """Gene-wise dispersions and the parametric trend, for a design with one mean per cell of samples."""
    norm, df = y / nf, y.shape[1] - len(cells)
    base = norm.mean(1)
    mean = np.empty_like(norm)
    for c in cells:
        mean[:, c] = norm[:, c].mean(1)[:, None]
    mu = np.maximum(mean * nf, 0.5)
    low, top = MIN_DISP, max(10, y.shape[1])
    # Started from the smaller of a rough and a moment estimate.
    floor = np.maximum(mean, 1)
    rough = np.maximum((((norm - floor) ** 2 - floor) / floor**2).sum(1) / df, 0)
    moments = (norm.var(1, ddof=1) - (1 / nf.mean(0)).mean() * base) / base**2
    start = np.clip(np.minimum(rough, moments), low, top)
    gene, converged, raised = _fit_dispersion(y, mu, cells, start)
    gene = np.where(raised, np.minimum(gene, top), start)
    again = ~converged & (gene > 10 * low)
    if again.any():
        gene[again] = _grid_dispersion(y[again], mu[again], cells)
    gene = np.clip(gene, low, top)
    use = gene > 100 * low
    return base, mu, gene, _dispersion_trend(base[use], gene[use])


def deseq2(counts: pd.DataFrame, length: pd.DataFrame) -> pd.DataFrame:
    """DESeq2 1.16.1, ~ strain, SHR against Wistar: base mean, unshrunken log2 fold change, Wald test."""
    y, nf = counts.to_numpy(), norm_factors(counts.to_numpy(), length.to_numpy())
    some = y.sum(1) > 0
    y, nf, shr = y[some], nf[some], IS_SHR
    cells = (shr, ~shr)
    base, mu, gene, coef = _trend(y, nf, cells)
    trend = coef[0] + coef[1] / base
    resid = np.log(gene) - np.log(trend)
    var_log = stats.median_abs_deviation(resid[gene >= 100 * MIN_DISP], scale="normal") ** 2
    prior_var = max(var_log - polygamma(1, (len(shr) - 2) / 2), 0.25)

    begin = np.where(gene > 0.1 * trend, gene, trend)
    final, converged, _ = _fit_dispersion(y, mu, cells, begin, np.log(trend), prior_var)
    if not converged.all():
        x = ~converged
        final[x] = _grid_dispersion(y[x], mu[x], cells, np.log(trend[x]), prior_var)
    final = np.clip(final, MIN_DISP, max(10, len(shr)))
    outlier = resid > 2 * np.sqrt(var_log)
    final[outlier] = gene[outlier]

    beta, se, fitted, hat = _wald(y, nf, final, shr)
    p = 2 * stats.norm.sf(np.abs(beta / se))
    cooks = _max_cooks(y, nf, fitted, hat, shr) > stats.f.ppf(0.99, 2, len(shr) - 2)
    p[cooks] = np.nan

    out = pd.DataFrame(np.nan, index=counts.index, columns=["baseMean", "log2FC_mle", "stat", "pvalue"])
    out["baseMean"] = 0.0
    out.loc[some] = np.column_stack([base, beta / np.log(2), beta / se, p])
    out.attrs.update(trend=coef.tolist(), prior_var=float(prior_var), cooks_removed=int(cooks.sum()))
    return out


# ---------------------------------------------------------------- transformations for the PCA

def normalised(counts: pd.DataFrame, length: pd.DataFrame) -> pd.DataFrame:
    return counts / norm_factors(counts.to_numpy(), length.to_numpy())


def vst(counts: pd.DataFrame, length: pd.DataFrame) -> pd.DataFrame:
    """varianceStabilizingTransformation, blind to strain (DESeq2's default), parametric trend."""
    norm = normalised(counts, length)
    some = (counts.sum(axis=1) > 0).to_numpy()
    y, nf = counts.to_numpy(), norm_factors(counts.to_numpy(), length.to_numpy())
    a, b = _trend(y[some], nf[some], (np.ones(y.shape[1], bool),))[3]
    return np.log2((1 + b + 2 * a * norm + 2 * np.sqrt(a * norm * (1 + b + a * norm))) / (4 * a))


def _weighted_quantile(x, w, q):
    order = np.argsort(x)
    x, w = x[order], w[order] * len(x) / w.sum()
    return np.interp(1 + (len(x) - 1) * q, np.cumsum(w), x)


def rlog(counts: pd.DataFrame, length: pd.DataFrame) -> pd.DataFrame:
    """rlogTransformation, blind to strain: sample effects shrunk towards each gene's mean."""
    some = (counts.sum(axis=1) > 0).to_numpy()
    y = counts.to_numpy()[some]
    nf = norm_factors(counts.to_numpy(), length.to_numpy())[some]
    n = y.shape[1]
    base, _, _, coef = _trend(y, nf, (np.ones(n, bool),))
    disp = coef[0] + coef[1] / base
    lfc = np.log2(y / nf + 0.5) - np.log2(base + 0.5)[:, None]
    weight = np.repeat(1 / (1 / base + disp), n)
    prior_sd = _weighted_quantile(np.abs(lfc).ravel(), weight, 0.95) / stats.norm.ppf(0.975)
    ridge = np.r_[1e-6, np.full(n, 1 / prior_sd**2)] / np.log(2) ** 2
    X = np.column_stack([np.ones(n), np.eye(n)])
    beta = np.zeros((len(y), n + 1))
    beta[:, 0] = np.log(base)
    for _ in range(100):
        mu = nf * np.exp(beta @ X.T)
        w = mu / (1 + disp[:, None] * mu)
        z = np.log(mu / nf) + (y - mu) / mu
        xwx = np.einsum("gi,ij,ik->gjk", w, X, X) + np.diag(ridge)
        new = np.linalg.solve(xwx, np.einsum("gi,ij->gj", w * z, X)[:, :, None])[:, :, 0]
        done = np.abs(new - beta).max() < 1e-6
        beta = beta + np.clip(new - beta, -2, 2)
        if done:
            break
    out = np.zeros(counts.shape)
    out[some] = beta @ X.T / np.log(2)
    return pd.DataFrame(out, index=counts.index, columns=counts.columns)


def pca(values: pd.DataFrame, top: int | None = 500) -> tuple[np.ndarray, np.ndarray]:
    """plotPCA: the most variable genes, centred, not scaled. Percent variance and sample scores."""
    x = values.to_numpy()
    if top is not None:
        x = x[np.argsort(-x.var(axis=1), kind="stable")[:top]]
    x = x - x.mean(axis=1, keepdims=True)
    u, d, _ = np.linalg.svd(x.T, full_matrices=False)
    return 100 * d**2 / (d**2).sum(), u * d


# ---------------------------------------------------------------- enrichment

def go_sets(org: sqlite3.Connection, ontology: str) -> dict[str, set[str]]:
    """GO term -> Ensembl gene ids, with the genes of its descendants (GOALL of org.Rn.eg.db)."""
    d = pd.read_sql(f"select distinct go_id, ensembl_id from go_{ontology}_all join ensembl using (_id)", org)
    return d.groupby("go_id").ensembl_id.agg(set).to_dict()


def ensembl_symbols(org: sqlite3.Connection) -> pd.DataFrame:
    return pd.read_sql("select ensembl_id, symbol, gene_id from ensembl join gene_info using (_id) "
                       "join genes using (_id)", org)


def enrich(genes: set[str], sets: dict[str, set[str]], universe: set[str] | None = None,
           smallest: int = 10, largest: int = 500) -> pd.DataFrame:
    """enricher_internal of DOSE 3.2.0: one-sided hypergeometric test of every set the genes touch."""
    background = set().union(*sets.values())
    if universe is not None:
        background &= universe
    query = genes & set().union(*sets.values())
    drawn = len(query)
    rows = []
    for term, members in sets.items():
        members = members & background
        hit = query & members
        if hit and smallest <= len(members) <= largest:
            rows.append((term, len(hit), drawn, len(members), len(background),
                         stats.hypergeom.sf(len(hit) - 1, len(background), len(members), drawn), hit))
    d = pd.DataFrame(rows, columns=["term", "count", "query", "size", "background", "pvalue", "genes"])
    d["padj"] = bh(d.pvalue.to_numpy())
    pi0 = min(1.0, (d.pvalue >= 0.05).mean() / 0.95)   # qvalue(lambda = 0.05)
    d["qvalue"] = d.padj * pi0
    return d.sort_values("pvalue", kind="stable").set_index("term")


class WangSimilarity:
    """Semantic similarity of two GO terms (GOSemSim, measure 'Wang'; is_a 0.8, part_of 0.6, other 0.7)."""

    WEIGHT = {"is_a": 0.8, "part_of": 0.6}

    def __init__(self, graph: pd.DataFrame, ontology: str):
        d = graph[graph.Ontology == ontology.upper()]
        self.parents = {k: list(zip(v.parent, v.relationship.map(self.WEIGHT).fillna(0.7)))
                        for k, v in d.groupby("go_id")}
        self.cache: dict[str, dict[str, float]] = {}

    def values(self, term: str) -> dict[str, float]:
        """The contribution of each ancestor; the first path found to an ancestor counts, as in getSV."""
        if term not in self.cache:
            sv, level = {term: 1.0}, [term]
            while level:
                reached = []
                for t in level:
                    for parent, weight in self.parents.get(t, []):
                        reached.append(parent)
                        sv.setdefault(parent, weight * sv[t])
                level = list(dict.fromkeys(reached))
            sv["all"] = 0.0
            self.cache[term] = sv
        return self.cache[term]

    def __call__(self, a: str, b: str) -> float:
        x, y = self.values(a), self.values(b)
        shared = x.keys() & y.keys()
        return sum(x[t] + y[t] for t in shared) / (sum(x.values()) + sum(y.values()))


def simplify(result: pd.DataFrame, similarity: WangSimilarity, cutoff: float = 0.7) -> pd.DataFrame:
    """Drop a term when a term more similar to it than `cutoff` has a lower adjusted p-value; ties stay."""
    dropped = set()
    for t in result.index:
        near = [u for u in result.index if u == t or similarity(t, u) > cutoff]
        lowest = min(result.padj[u] for u in near)
        dropped |= {u for u in near if result.padj[u] != lowest}
    return result[~result.index.isin(dropped)]
