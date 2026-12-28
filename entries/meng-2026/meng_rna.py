"""Transcriptomes of the cells of dandisets 000020 (version 0.210913.1639) and 000008 (version
0.211014.0809), their quality control, averages over types, regressions and differential expression.

Meng et al. (2026), iScience, doi:10.1016/j.isci.2026.117712. The dandisets hold the recordings only.

- V1: counts and metadata of the same cells at NeMO, AIBS_patchseq, transcriptome release 20200611.
  `ephys_session_id` of the metadata is the session number in the path of the NWB file.
- M1: exon counts and metadata at https://github.com/berenslab/mini-atlas, commit
  3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9. `Cell` of the metadata is `cell_id` in the NWB file.
- Contamination reference: dissociated cells of Yao et al. (2021), Smart-seq, as released by the Allen
  Institute (metadata.csv and expression_matrix.hdf5, exon counts).
- Microglia markers: class_markers.csv of https://github.com/AllenInstitute/patchseqtools, commit
  3c841b9fe8616cc0d88e4dc44b3048e8861c1687, column Macrophage (50 genes). The paper's code reads a file
  of this name and column that is not in its repository; that it is this file is an assumption.

Steps follow the paper's R code, https://github.com/johnhongyumeng/Patchseq at commit
ca91850bfbd0ca4b4c764a761e537883a707823a: workflow_RNA_QC.R, Contamination_score.Rmd,
funcs_transcriptomic.R, V1_Patchseq_analysis_pipeline.Rmd, Figure_3.Rmd and Figure_5.Rmd.
"""

from __future__ import annotations

import gzip
import io
import tarfile

import h5py
import numpy as np
import pandas as pd
import remfile
import requests
from scipy import stats

NEMO = ("https://data.nemoarchive.org/other/AIBS/AIBS_patchseq/transcriptome/scell/SMARTseq/processed/"
        "analysis/20200611/")
ATLAS = "https://raw.githubusercontent.com/berenslab/mini-atlas/3bf98a524b8e48aa8647e1b9ae8f2351d9c712c9/data/"
YAO = "https://idk-etl-prod-download-bucket.s3.amazonaws.com/aibs_mouse_ctx-hpf_smart-seq/"
YAO_ETAG = "83673b58802c92172ddd927abdc79385-209"          # the file read, last modified 2021-12-07
MARKERS = ("https://raw.githubusercontent.com/AllenInstitute/patchseqtools/"
           "3c841b9fe8616cc0d88e4dc44b3048e8861c1687/manuscript_data/class_markers.csv")

CLASSES = ("Pvalb", "Sst", "Vip", "Sncg", "Lamp5")
FAMILY = {"Kv3": ["Kcnc1", "Kcnc2", "Kcnc3", "Kcnc4"],
          "Nav": ["Scn1a", "Scn2a1", "Scn3a", "Scn5a", "Scn8a", "Scn9a", "Scn11a", "Scn1b"],
          "SK": ["Kcnn1", "Kcnn2", "Kcnn3"],
          "HVA": ["Cacna1a", "Cacna1b", "Cacna1c", "Cacna1d", "Cacna1e", "Cacna1f"],
          "LVA": ["Cacna1g", "Cacna1h", "Cacna1i"]}
ION = [g for f in FAMILY.values() for g in f]


# ---------------------------------------------------------------- reading

def _get(url: str) -> bytes:
    r = requests.get(url, timeout=300)
    r.raise_for_status()
    return r.content


def v1_metadata() -> pd.DataFrame:
    """One row per cell: session number, count column, T-type, class (first word of the T-type), layer."""
    with tarfile.open(fileobj=io.BytesIO(_get(NEMO + "20200625_patchseq_metadata_mouse.csv.tar"))) as tar:
        member = next(m for m in tar if m.name.endswith(".csv"))
        m = pd.read_csv(tar.extractfile(member))
    t = m["corresponding_AIT2.3.1_alias"].fillna("").str.strip()
    return pd.DataFrame(dict(cell=m["ephys_session_id"].astype(int), sample=m["transcriptomics_sample_id"],
                             ttype=t, cls=t.str.split().str[0].fillna(""),
                             layer=m["structure"].fillna("").str.replace("VISp", "L")))


def v1_counts(samples) -> pd.DataFrame:
    """Raw counts, genes in rows, of the given count columns. The archive (445 MB) is streamed."""
    with requests.get(NEMO + "20200513_Mouse_PatchSeq_Release_count.v2.csv.tar", stream=True, timeout=300) as r:
        r.raise_for_status()
        with tarfile.open(fileobj=r.raw, mode="r|") as tar:
            f = tar.extractfile(next(iter_csv(tar)))
            header = [c.strip('"') for c in f.readline().decode().rstrip("\r\n").split(",")][1:]
            col = pd.Index(header).get_indexer(list(samples))
            if (col < 0).any():
                raise KeyError(f"{(col < 0).sum()} cells have no counts")
            genes, rows = [], []
            for line in f:
                name, _, rest = line.partition(b",")
                genes.append(name.decode().strip('"'))
                rows.append(np.fromstring(rest, dtype=np.float32, sep=",")[col].astype(np.int32))
    return pd.DataFrame(np.array(rows), index=genes, columns=list(samples))


def iter_csv(tar):
    for m in tar:
        if m.isfile() and m.name.endswith(".csv") and not m.name.rsplit("/", 1)[-1].startswith("."):
            yield m


def m1_metadata() -> pd.DataFrame:
    m = pd.read_csv(io.BytesIO(_get(ATLAS + "m1_patchseq_meta_data.csv")), sep="\t")
    kind = {"Pvalb": "Pvalb", "Sst": "Sst", "ET": "Pyr", "IT": "Pyr", "CT": "Pyr", "NP": "Pyr"}
    return pd.DataFrame(dict(cell=m["Cell"], sample=m["Cell"], ttype=m["RNA type"], family=m["RNA family"],
                             cls=m["RNA family"].map(kind).fillna("")))


def m1_counts(samples) -> pd.DataFrame:
    c = pd.read_csv(io.BytesIO(gzip.decompress(_get(ATLAS + "m1_patchseq_exon_counts.csv.gz"))), index_col=0)
    return c[list(samples)].astype(np.int32)


def markers() -> list[str]:
    return pd.read_csv(io.BytesIO(_get(MARKERS)))["Macrophage"].dropna().tolist()


def reference_scores() -> pd.DataFrame:
    """Dissociated cells of Yao et al.: region, subclass and summed log2(CPM + 1) of the 50 markers.

    Only the marker genes are read, by range requests. Cells with 2500 to 15000 genes are kept, as in
    Contamination_score.Rmd."""
    url = YAO + "expression_matrix.hdf5"
    etag = requests.head(url, timeout=60).headers["ETag"].strip('"')
    if etag != YAO_ETAG:
        raise RuntimeError(f"the reference file has changed: {etag}")
    meta = pd.read_csv(io.BytesIO(_get(YAO + "metadata.csv")), low_memory=False)
    f0 = h5py.File(remfile.File(url), "r")
    f = f0["data"]
    names = pd.Index([n.decode() for n in f0["sample_names"][:]])
    genes = pd.Index([g.decode() for g in f0["gene_names"][:]])
    total = f["total_exon_counts"][:].astype(float)
    detected = np.diff(f["t_exon/p"][:])
    p, score = f["exon/p"][:], np.zeros(len(names))
    use = [g for g in markers() if g in genes]
    for g in use:
        k = genes.get_loc(g)
        a, b = int(p[k]), int(p[k + 1])
        if b > a:
            i = f["exon/i"][a:b].astype(int)
            score[i] += np.log2(f["exon/x"][a:b] / total[i] * 1e6 + 1)
    d = pd.DataFrame(dict(score=score, detected=detected), index=names).join(
        meta.set_index("sample_name")[["region_label", "class_label", "subclass_label"]], how="inner")
    d.attrs["markers"] = use
    return d[(d.detected > 2500) & (d.detected < 15000)]


# ---------------------------------------------------------------- quality control

def cpm(counts: pd.DataFrame) -> pd.DataFrame:
    return counts / counts.sum(axis=0) * 1e6


def contamination(counts: pd.DataFrame, ref_type: float, ref_micro: float, genes) -> pd.Series:
    """(summed log2(CPM + 1) of the markers - median in the type) / (median in microglia - the same)."""
    keep = (counts.values > 0).sum(1) >= 3
    total = counts.values[keep].sum(0)
    c = counts.loc[counts.index.isin(genes) & keep]
    s = np.log2(c / total * 1e6 + 1).sum(axis=0)
    return ((s - ref_type) / (ref_micro - ref_type)).clip(lower=0)


def basic_qc(counts, min_cells=100, genes=6600, genes_max=15000, depth=6e5, depth_max=np.inf):
    """Genes seen in `min_cells` cells, then cells by number of genes and counts (Seurat's order)."""
    x = counts.values
    k = (x > 0).sum(1) >= min_cells
    x = x[k]
    n, s = (x > 0).sum(0), x.sum(0)
    ok = (n > genes) & (n < genes_max) & (s > depth) & (s < depth_max)
    return pd.DataFrame(x[:, ok], index=counts.index[k], columns=counts.columns[ok])


def prevalent(log_cpm: pd.DataFrame, cls: pd.Series, q=0.1) -> pd.Index:
    """Genes not in the lowest tenth of the number of expressing cells, in every group of `cls`."""
    keep = np.ones(len(log_cpm), bool)
    for c in cls.unique():
        n = (log_cpm.loc[:, (cls == c).values].values > 0).sum(1)
        keep &= n >= np.quantile(n, q)
    return log_cpm.index[keep]


# ---------------------------------------------------------------- averages and regressions

def assemble(cells: pd.DataFrame, counts: pd.DataFrame, score: pd.Series, genes=6600, depth=6e5, cs=0.2,
             min_cells=100, genes_max=15000, depth_max=np.inf, group="ttype", per_class=False):
    """From cells with recordings to type averages, in the order of the paper's code: quality control of
    the count matrix, contamination score, log2(CPM + 1), join with `cells` (one row per cell with
    sample, ttype, cls, hw, dadap), prevalence filter, averages.

    The filter drops the genes in the lowest tenth of prevalence. The Methods describe one distribution over
    the cells analysed (per_class False); the paper's code (V1_Patchseq_analysis_pipeline.Rmd) filters within each cell class
    and keeps the genes that pass in all (per_class True).

    Returns a dict: passed (samples that pass the transcriptomic steps), raw (their counts), cells, log
    (log2(CPM + 1) of all genes kept in quality control), types, expr."""
    raw = basic_qc(counts, min_cells, genes, genes_max, depth, depth_max)
    if cs is not None:
        raw = raw.loc[:, (score[raw.columns] <= cs).values]
    log = np.log2(cpm(raw) + 1)
    c = cells.set_index("sample")
    c = c[c.index.isin(raw.columns)]
    keep = prevalent(log[c.index], c.cls if per_class else pd.Series("all", c.index))
    types, expr = by_type(c, log.loc[keep])
    return dict(passed=raw.columns, raw=raw, cells=c, log=log, types=types, expr=expr)


def trimmed(x, trim=0.25):
    """R's mean(x, trim = 0.25)."""
    return stats.trim_mean(x, trim, axis=0)


def by_type(cells: pd.DataFrame, log_cpm: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Trimmed means over the cells of a type. `cells` (index as the columns of log_cpm) has ttype, cls,
    hw, dadap. Returns (types: cls, n, hw, dadap; expression: types by genes, log2(trimmed CPM + 1))."""
    e = np.exp2(log_cpm[cells.index].values.T) - 1
    info, expr = {}, {}
    for t, i in cells.groupby("ttype").indices.items():
        c = cells.iloc[i]
        info[t] = dict(cls=c.cls.iloc[0], n=len(c), hw=trimmed(c.hw.values), dadap=trimmed(c.dadap.values))
        expr[t] = np.log2(trimmed(e[i]) + 1)
    return pd.DataFrame(info).T.astype(dict(n=int, hw=float, dadap=float)), pd.DataFrame(expr, index=log_cpm.index).T


def wls(y, x, w) -> tuple[float, float, float]:
    """Slope, R2 and p of a weighted regression of y on x (R: lm(y ~ x, weights = w)); w = 1 for none."""
    y, x, w = (np.asarray(q, float) for q in np.broadcast_arrays(y, x, w))
    if np.ptp(x) == 0:
        return np.nan, np.nan, np.nan
    xm, ym = np.average(x, weights=w), np.average(y, weights=w)
    sxx, sxy, syy = (w * (x - xm) ** 2).sum(), (w * (x - xm) * (y - ym)).sum(), (w * (y - ym) ** 2).sum()
    r2, df = sxy ** 2 / sxx / syy, len(y) - 2
    return sxy / sxx, r2, float(2 * stats.t.sf(np.sqrt(r2 / max(1 - r2, 1e-300) * df), df))


def regress(types: pd.DataFrame, expr: pd.DataFrame, feature: str, genes=None) -> pd.DataFrame:
    genes = list(expr.columns) if genes is None else [g for g in genes if g in expr.columns]
    out = pd.DataFrame([wls(types[feature], expr[g], types.n) for g in genes], index=genes,
                       columns=["slope", "R2", "p"]).dropna()
    out["fdr"] = bh(out.p)
    return out


def bh(p) -> np.ndarray:
    p = np.asarray(p, float)
    return stats.false_discovery_control(p) if len(p) else p


def multi(y, X: pd.DataFrame, w) -> dict:
    """Weighted multiple regression with intercept: R2, adjusted R2, p of F, coefficients and AIC as R's
    extractAIC gives it for lm (n log(RSS / n) + 2 edf). Aliased columns are dropped, as lm does."""
    w = np.asarray(w, float)
    A, names, s = np.ones((len(w), 1)), ["(Intercept)"], np.sqrt(w)
    for c in X.columns:
        B = np.column_stack([A, X[c].values.astype(float)])
        if np.linalg.matrix_rank(B * s[:, None], tol=1e-7 * np.linalg.norm(B * s[:, None], 2)) == B.shape[1]:
            A, names = B, names + [c]
    y = np.asarray(y, float)
    beta, *_ = np.linalg.lstsq(A * s[:, None], y * s, rcond=None)
    rss, tss = (w * (y - A @ beta) ** 2).sum(), (w * (y - np.average(y, weights=w)) ** 2).sum()
    n, k = len(y), A.shape[1] - 1
    r2, df = 1 - rss / tss, n - k - 1
    se = np.sqrt(np.diag(np.linalg.inv((A * w[:, None]).T @ A)) * rss / df)
    f = (r2 / k) / ((1 - r2) / df) if k else np.nan
    coef = pd.DataFrame(dict(b=beta, p=2 * stats.t.sf(np.abs(beta / se), df)), index=names)
    return dict(r2=r2, adj=1 - (1 - r2) * (n - 1) / df, p=float(stats.f.sf(f, k, df)) if k else np.nan,
                coef=coef, rss=rss, n=n, k=k, aic=n * np.log(rss / n) + 2 * (k + 1), genes=names[1:])


def step(y, X: pd.DataFrame, w) -> dict:
    """R's step(lm) as the paper calls it, with no scope, which makes it go backward: drop the term whose
    removal lowers AIC most until none does."""
    cur = multi(y, X, w)
    while cur["k"]:
        best = min((multi(y, X[[g for g in cur["genes"] if g != d]], w) for d in cur["genes"]),
                   key=lambda m: m["aic"])
        if best["aic"] >= cur["aic"] - 1e-7:
            break
        cur = best
    return cur


def partial(full: dict, y, X: pd.DataFrame, w, genes) -> dict:
    """Partial R2 of the terms `genes` in a fitted model, and the adjusted one as the Methods print it,
    1 - (1 - partial R2)(n - k_full - 1)/(n - k_reduced - 1), k without the intercept."""
    out = [g for g in full["genes"] if g in genes]
    red = multi(y, X[[g for g in full["genes"] if g not in out]], w)
    r2, n = 1 - full["rss"] / red["rss"], full["n"]
    return dict(genes=out, r2=r2, adj=1 - (1 - r2) * (n - full["k"] - 1) / (n - red["k"] - 1),
                usual=1 - (1 - r2) * (n - red["k"] - 1) / (n - full["k"] - 1),
                code=1 - (1 - r2) * (n - full["k"] - 2) / (n - red["k"] - 2)) if out else dict(genes=[])


def deseq(a: pd.DataFrame, b: pd.DataFrame, genes=None, fit_type="parametric") -> pd.DataFrame:
    """DESeq2 (pydeseq2) of b against a, raw counts with genes in rows; positive fold changes, higher in b."""
    from pydeseq2.dds import DeseqDataSet
    from pydeseq2.default_inference import DefaultInference
    from pydeseq2.ds import DeseqStats

    x = pd.concat([a, b], axis=1).T
    meta = pd.DataFrame(dict(group=["a"] * a.shape[1] + ["b"] * b.shape[1]), index=x.index)
    inf = DefaultInference(n_cpus=4)
    d = DeseqDataSet(counts=x, metadata=meta, design="~group", inference=inf, quiet=True, fit_type=fit_type)
    d.deseq2()
    s = DeseqStats(d, contrast=["group", "b", "a"], inference=inf, quiet=True)
    s.summary()
    r = s.results_df
    return r if genes is None else r.reindex(genes)


# ---------------------------------------------------------------- gene ontology

GO = "https://release.geneontology.org/2026-05-19/"


def enrich(genes, cutoff=0.01) -> pd.DataFrame:
    """Over-representation of molecular function terms, as clusterProfiler's enrichGO does by default:
    hypergeometric test against all mouse genes annotated in the ontology, terms of 10 to 500 genes,
    Benjamini-Hochberg over the terms that hold at least one of the genes.

    Annotations and ontology of one dated release (GO; MGI annotations, `NOT` left out); genes are
    matched by symbol, then by synonym."""
    parents, name, term = {}, {}, None
    for line in _get(GO + "ontology/go-basic.obo").decode().splitlines():
        if line.startswith("["):
            term = None
        elif line.startswith("id: GO:"):
            term = line[4:]
            parents[term] = []
        elif term and line.startswith("name: "):
            name[term] = line[6:]
        elif term and line.startswith("is_a: "):
            parents[term].append(line[6:16])
        elif term and line.startswith("relationship: part_of "):
            parents[term].append(line[22:32])

    def up(t, seen):
        if t not in seen:
            seen.add(t)
            for q in parents.get(t, []):
                up(q, seen)
        return seen

    sets, alias, cache = {}, {}, {}
    for line in gzip.decompress(_get(GO + "annotations/mgi.gaf.gz")).decode().splitlines():
        c = line.split("\t")
        if line.startswith("!") or c[8] != "F" or "NOT" in c[3]:
            continue
        if c[4] not in cache:
            cache[c[4]] = up(c[4], set())
        for t in cache[c[4]]:
            sets.setdefault(t, set()).add(c[2])
        for s in c[10].split("|"):
            alias.setdefault(s, c[2])
    root = sets["GO:0003674"]
    mine = {g if g in root else alias.get(g) for g in genes} & root
    rows = []
    for t, g in sets.items():
        k = len(g & mine)
        if k and 10 <= len(g) <= 500 and t != "GO:0003674":
            rows.append((t, name.get(t, t), k, len(g), stats.hypergeom.sf(k - 1, len(root), len(g), len(mine))))
    d = pd.DataFrame(rows, columns=["term", "name", "genes", "size", "p"]).sort_values("p").reset_index(drop=True)
    d["padj"] = bh(d.p)
    d.attrs.update(annotated=len(mine), background=len(root), sizes={name.get(t, t): len(g) for t, g in sets.items()})
    return d
