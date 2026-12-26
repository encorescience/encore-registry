"""Load and analyse the single-nucleus RNA-seq of Linde et al. 2025 (GEO GSE312941).

Sources of the parameters.
- Filters and clustering: version of record of the paper (doi:10.1038/s42003-026-11079-x), Methods,
  Single-nucleus RNA sequencing: minimum cell size 2,610 to 3,470 UMIs, mitochondrial fraction at most
  0.51 to 0.62%, doublets removed, log-normalisation, 2,000 variable genes, 27 principal components, Leiden
  at resolution 0.8, clusters under 0.3% of nuclei removed. The preprint says only "default parameters in
  Trailmaker".
- Assumptions, because Trailmaker is a web service: one cutoff per filter for all four samples (2,610 UMIs
  and 0.62%, whose medians match the published ones), Scrublet in place of its doublet score, Harmony in
  place of reciprocal PCA, and no gene-against-UMI regression filter.
- Differential expression, proportion tests, Pdgfc rule and GO test: the authors' code,
  github.com/cxnby/PV_glia at commit 09df25d (seurat_preprocess_population_analysis, cellchat_pnn).
- CellChat: a port of CellChat 1.6.1 (github.com/sqjin/CellChat at commit e4f6862, R/modeling.R and
  R/utilities.R) with the settings of the authors' script cellchat_pnn (triMean, defaults otherwise).
- Cluster names: rules on the marker genes of Figure 4b. The genes and which cluster is high or low in them are
  the figure's; the cutoffs are an assumption, since the paper names clusters by hand and gives no value
  (Methods: markers "were cross-referenced with established cell type-specific markers"). They were set on the gaps
  between clusters. The three that divide the excitatory neurons of layers 2 to 5 by Rorb are varied in the notebook.
- To make the clusters depend little on the processor (standard choices): exact neighbours in place of approximate ones, one Harmony
  thread, and rounding of the components (1e-4), the Harmony coordinates and the graph weights (1e-3). The
  notebook compares the clusters under two sets of processor instructions; other machines are not tested.
"""
import gzip
import hashlib
import io
import multiprocessing
import os
import re
import urllib.request
import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
import requests
import scipy.sparse as sp
import scipy.stats as ss

GEO = "https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM9357nnn/"
SAMPLES = {"GSM9357285": "WT_PPC", "GSM9357286": "WT_som-ctx", "GSM9357287": "KO_PPC", "GSM9357288": "KO_som-ctx"}
CELLCHAT = "https://raw.githubusercontent.com/sqjin/CellChat/e4f68625b074247d619c2e488d33970cc531e17c/data/CellChatDB.mouse.rda"
GO = "https://release.geneontology.org/2025-10-10/"
MIN_UMI, MAX_MT, N_GENES = 2610, 0.62, 56884
LOGFC, ALPHA, MIN_PCT = 0.26, 0.05, 0.1


def seed(claim, k=0):
    return zlib.crc32(f"linde-2025/{claim}".encode()) + 1000 * k


def fetch(url):
    r = requests.get(url, timeout=120)
    r.raise_for_status()
    return r.content


class _Hashed(io.RawIOBase):
    """A response read as a stream, with the MD5 of the bytes that passed."""

    def __init__(self, response):
        self.response, self.md5 = response, hashlib.md5()

    def readable(self):
        return True

    def readinto(self, buffer):
        data = self.response.read(len(buffer))
        self.md5.update(data)
        buffer[: len(data)] = data
        return len(data)


def read_sample(gsm):
    """Counts of the barcodes with at least MIN_UMI UMIs, streamed; the matrix is never whole in memory."""
    base = f"{GEO}{gsm}/suppl/{gsm}_{SAMPLES[gsm]}_"
    meta = pd.read_csv(io.BytesIO(gzip.decompress(fetch(base + "cell_metadata.csv.gz"))))
    genes = pd.read_csv(io.BytesIO(gzip.decompress(fetch(base + "all_genes.csv.gz"))))
    keep = np.where(meta.tscp_count.values >= MIN_UMI)[0]
    new = np.full(len(meta) + 1, -1, np.int32)
    new[keep + 1] = np.arange(len(keep))
    raw = _Hashed(urllib.request.urlopen(base + "count_matrix.mtx.gz"))
    stream = gzip.GzipFile(fileobj=io.BufferedReader(raw, 1 << 20))
    for _ in range(3):
        stream.readline()
    parts = []
    for chunk in pd.read_csv(stream, sep=" ", header=None, dtype=np.int32, chunksize=4_000_000):
        v = chunk.values
        row = new[v[:, 0]]
        parts.append((row[row >= 0], v[row >= 0, 1] - 1, v[row >= 0, 2]))
    r, c, v = [np.concatenate(x) for x in zip(*parts)]
    X = sp.csr_matrix((v.astype(np.float32), (r, c)), shape=(len(keep), len(genes)))
    assert np.array_equal(np.asarray(X.sum(1)).ravel(), meta.tscp_count.values[keep])
    return X, genes.gene_name.astype(str).values, len(meta), raw.md5.hexdigest()


def clean_sample(gsm):
    import anndata as ad
    import scanpy as sc

    X, names, n_barcodes, md5 = read_sample(gsm)
    umi = np.asarray(X.sum(1)).ravel()
    mt = 100 * np.asarray(X[:, np.array([g.lower().startswith("mt-") for g in names])].sum(1)).ravel() / umi
    a = ad.AnnData(X)
    a.var_names = names
    a.var_names_make_unique()
    a.obs_names = [f"{SAMPLES[gsm]}_{i}" for i in range(a.n_obs)]
    a.obs["sample"], a.obs["genotype"] = SAMPLES[gsm], SAMPLES[gsm][:2]
    a.obs["umi"], a.obs["mt"], a.obs["genes"] = umi, mt, np.diff(X.indptr)
    a = a[mt <= MAX_MT].copy()
    n_mt = a.n_obs
    sc.pp.scrublet(a, random_state=seed("fig4ab-cell-types"), expected_doublet_rate=0.06)
    a = a[~a.obs.predicted_doublet.astype(bool)].copy()
    row = dict(sample=SAMPLES[gsm], barcodes=n_barcodes, umi_ok=X.shape[0], mt_ok=n_mt, singlets=a.n_obs, md5=md5)
    return a, row


def load():
    """All four samples, two at a time, and the table of what each filter dropped."""
    import anndata as ad

    with ProcessPoolExecutor(2) as pool:
        out = list(pool.map(clean_sample, SAMPLES))
    return ad.concat([a for a, _ in out]), pd.DataFrame([r for _, r in out])


def embed(a):
    import harmonypy
    import scanpy as sc

    s = seed("fig4ab-cell-types")
    sc.pp.normalize_total(a, target_sum=1e4)
    sc.pp.log1p(a)
    sc.pp.highly_variable_genes(a, n_top_genes=2000, batch_key="sample")
    b = a[:, a.var.highly_variable].copy()
    sc.pp.scale(b, max_value=10)
    sc.tl.pca(b, n_comps=27, random_state=s)
    pca = np.round(b.obsm["X_pca"].astype(float), 4) + 0.0
    z = np.asarray(harmonypy.run_harmony(pca, b.obs, "sample", random_state=s % 2**31, verbose=False, ncores=1).Z_corr)  # its seed is a signed integer
    a.obsm["Z"] = np.round((z if z.shape[0] == a.n_obs else z.T).astype(float), 3) + 0.0
    sc.pp.neighbors(a, use_rep="Z", n_neighbors=20, metric="cosine", random_state=s, transformer="sklearn")
    graph = a.obsp["connectivities"]
    graph.data = np.round(graph.data.astype(float), 3)


def kernels():
    """The processor families whose OpenBLAS kernels this process uses."""
    from threadpoolctl import threadpool_info

    return sorted({i["architecture"] for i in threadpool_info() if i.get("architecture")})


def _labels(a, n_seeds):
    embed(a)
    return kernels(), [cluster(a, k)[2].astype(str) for k in range(n_seeds)]


def start_on_other_kernels(a, family="Nehalem", n_seeds=5):
    """Repeat `embed` and `cluster` on a copy of the raw counts in a new process, held to the instructions of an older processor."""
    old = dict(os.environ)
    os.environ.update(OPENBLAS_CORETYPE=family, NUMBA_CPU_NAME=family.lower(), NPY_DISABLE_CPU_FEATURES="X86_V3 X86_V4 AVX512_ICL AVX512_SPR",
                      PYTHONWARNINGS="ignore")  # read when the new process imports the libraries
    try:
        return ProcessPoolExecutor(1, mp_context=multiprocessing.get_context("spawn")).submit(_labels, a.copy(), n_seeds)
    finally:
        os.environ.clear()
        os.environ.update(old)


MARKERS = ("Snap25 Slc17a7 Gad1 Cux2 Satb2 Rorb Fezf2 Tle4 Foxp2 Tshz2 Pvalb Sst Vip Reln Pdgfra Anln Mbp Mog Opalin "
           "Enpp6 Aqp4 Cx3cr1 P2ry12 Pecam1 Flt1 Vtn Foxc1 Dcn Col1a1").split()


def name_cluster(m, low=0.5, high=2.0, deep=1.5):
    """A cell type from a cluster's mean log-normalised expression of the marker genes of Figure 4b.

    The paper's "Layer 5a IT" is high in Cux2 and low in Rorb there, and its "Layer 2/3 IT" has both. `low` and
    `high` are the Rorb cutoffs between layers 5a and 2/3 and between 2/3 and 4 in clusters high in Cux2, and `deep`
    the one between layers 5/6 IT and 4 in clusters low in Cux2.
    """
    if m.Slc17a7 >= 0.2 and m.Gad1 < 0.2:
        if m.Tshz2 >= 2.5 and m.Satb2 >= 1.5:
            return "Corticospinal"
        if m.Tle4 >= 1.5:
            return "L6 CT" if m.Foxp2 >= 1.5 else "L5b PT" if m.Fezf2 >= 0.2 else "Atypical exc"
        if m.Fezf2 >= 0.12:
            return "Deep ET"
        if m.Cux2 >= 1.2:
            return "L4 sensory" if m.Rorb >= high else "L2/3 IT" if m.Rorb >= low else "L5a IT"
        return "L4 sensory" if m.Rorb >= deep else "L5/6 IT"
    if m.Gad1 >= 0.8:
        return "PV" if m.Pvalb >= 0.3 else "SST" if m.Sst >= 0.3 else "VIP"
    if m.Aqp4 >= 0.5:
        return "Astrocytes"
    if m.Dcn >= 0.5:
        return "Leptomeningeal"
    if m.Pdgfra >= 1:
        return "OPC"
    if m.Mog >= 1:
        return "Newly mature oligo" if m.Opalin >= 0.5 else "Myelinating oligo"
    if m.Cx3cr1 >= 1:
        return "Microglia"
    if m.Flt1 >= 2:
        return "Endothelial"
    return "Other non-neuronal"


def cluster(a, k=0, resolution=0.8):
    """Leiden clusters under seed k, those under 0.3% dropped: the name of each nucleus, the table of clusters, the clusters."""
    import scanpy as sc

    sc.tl.leiden(a, resolution=resolution, random_state=seed("fig4ab-cell-types", k), flavor="igraph", n_iterations=2,
                 directed=False, key_added="tmp")
    lab = a.obs.pop("tmp").astype(str).values
    size = pd.Series(lab).value_counts()
    means = pd.DataFrame(a[:, MARKERS].X.toarray(), columns=MARKERS).groupby(lab).mean()
    small = size.index[size < 0.003 * a.n_obs]
    names = {c: "dropped" if c in small else name_cluster(means.loc[c]) for c in size.index}
    table = means.assign(n=size, name=pd.Series(names)).sort_values("n", ascending=False)
    return np.array([names[c] for c in lab]), table, lab


def rename(table, lab, **cutoffs):
    """The names of the nuclei under other cutoffs of `name_cluster`."""
    names = {c: "dropped" if table.name[c] == "dropped" else name_cluster(table.loc[c], **cutoffs) for c in table.index}
    return np.array([names[c] for c in lab]).astype(object)


def prop_test(x, n):
    """R's prop.test for two samples, with its continuity correction."""
    return ss.chi2_contingency([[x[0], n[0] - x[0]], [x[1], n[1] - x[1]]], correction=True)[1]


def proportions(types, ko):
    keep = types != "dropped"
    t = pd.crosstab(types[keep], np.where(ko[keep], "KO", "Ctrl"))
    n = t.sum()
    out = 100 * t / n
    out["p"] = [prop_test(t.loc[i, ["Ctrl", "KO"]].values, n[["Ctrl", "KO"]].values) for i in t.index]
    return t, out


def deg(X, ko, names):
    """KO against control: Seurat FindMarkers with a Wilcoxon test, 10% detection and Bonferroni over all genes."""
    n1, n0 = ko.sum(), (~ko).sum()
    A, B = X[ko], X[~ko]
    detected = np.maximum(np.asarray((A > 0).mean(0)).ravel(), np.asarray((B > 0).mean(0)).ravel()) >= MIN_PCT
    ea, eb = A.expm1(), B.expm1()
    fc = np.log2((np.asarray(ea.sum(0)).ravel() + 1) / n1) - np.log2((np.asarray(eb.sum(0)).ravel() + 1) / n0)
    use = np.where(detected & (np.abs(fc) >= LOGFC) & np.array([not g.startswith("ENSMUSG") for g in names]))[0]
    p = np.ones(len(use))
    C = X.tocsc()
    for start in range(0, len(use), 500):
        d = C[:, use[start: start + 500]].toarray().astype(float)
        p[start: start + 500] = ss.mannwhitneyu(d[ko], d[~ko], axis=0, method="asymptotic")[1]
    out = pd.DataFrame(dict(gene=names[use], log2fc=fc[use], p=p, padj=np.minimum(p * N_GENES, 1)))
    return out.assign(sig=out.padj < ALPHA)


def load_go():
    """Biological-process terms with their genes, over is_a and part_of, from a dated GO release."""
    obo, gaf = fetch(GO + "ontology/go-basic.obo"), fetch(GO + "annotations/mgi.gaf.gz")
    parent, label = {}, {}
    for block in obo.decode().split("[Term]")[1:]:
        if "is_obsolete: true" in block or "namespace: biological_process" not in block:
            continue
        i = re.search(r"\nid: (GO:\d+)", block).group(1)
        label[i] = re.search(r"\nname: (.+)", block).group(1)
        parent[i] = re.findall(r"\n(?:is_a:|relationship: part_of) (GO:\d+)", block)
    up = {}

    def above(i):
        if i not in up:
            up[i] = {i}.union(*[above(j) for j in parent[i] if j in parent])
        return up[i]

    genes = {}
    for line in gzip.decompress(gaf).decode().splitlines():
        f = line.split("\t")
        if line[0] != "!" and f[8] == "P" and "NOT" not in f[3] and f[4] in parent:
            for t in above(f[4]):
                genes.setdefault(t, set()).add(f[2])
    return label, genes, hashlib.md5(obo).hexdigest(), hashlib.md5(gaf).hexdigest()


def enrich(hits, label, genes, universe=None):
    """Hypergeometric test of clusterProfiler's enrichGO: terms of 10 to 500 genes, Benjamini-Hochberg."""
    from statsmodels.stats.multitest import multipletests

    every = set().union(*genes.values())
    universe = every if universe is None else every & set(universe)
    hits = set(hits) & universe
    rows = []
    for t, g in genes.items():
        g = g & universe
        k = len(g & hits)
        if 10 <= len(g) <= 500 and k:
            rows.append((label[t], k, len(g), (k / len(hits)) / (len(g) / len(universe)),
                         ss.hypergeom.sf(k - 1, len(universe), len(g), len(hits))))
    out = pd.DataFrame(rows, columns=["term", "genes", "size", "fold", "p"])
    return out.assign(padj=multipletests(out.p, method="fdr_bh")[1]).sort_values("p").reset_index(drop=True)


def load_cellchat():
    import rdata

    raw = fetch(CELLCHAT)
    db = rdata.conversion.convert(rdata.parser.parse_data(raw))["CellChatDB.mouse"]
    parts = lambda t, k: {str(i): [str(x) for x in r if isinstance(x, str) and x] for i, r in  # noqa: E731
                          zip(t.index, t[[c for c in t.columns if k in c]].values)}
    return db["interaction"].astype(str), parts(db["complex"], "subunit"), parts(db["cofactor"], "cofactor"), hashlib.md5(raw).hexdigest()


def _probability(avg, pairs, plan):
    """Communication probability, pairs x senders x receivers, from genes x groups means (Kh 0.5, n 1)."""
    def level(units):
        with np.errstate(divide="ignore"):
            return np.stack([avg[u[0]] if len(u) == 1 else np.exp(np.log(avg[u]).mean(0)) for u in units])

    L, R = level(plan["L"]), level(plan["R"])
    for i, u in plan["A"]:
        R[i] = R[i] * np.prod(1 + avg[u], 0)
    for i, u in plan["I"]:
        R[i] = R[i] / np.prod(1 + avg[u], 0)
    lr = L[:, :, None] * R[:, None, :]
    P = lr / (0.5 + lr)
    for i, u in plan["agonist"]:
        f = np.prod(1 + avg[u] / (0.5 + avg[u]), 0)
        P[i] *= np.outer(f, f)
    for i, u in plan["antagonist"]:
        f = np.prod(0.5 / (0.5 + avg[u]), 0)
        P[i] *= np.outer(f, f)
    return P


def _trimean(D, labels, groups):
    return np.stack([np.percentile(D[labels == g], [25, 50, 50, 75], axis=0).mean(0) for g in groups], 1)


def cellchat(X, names, labels, groups, db, rng, nboot=100, watch=("PTPRM_PTPRM", "NEGR1_NEGR1", "CADM1_CADM1")):
    """CellChat 1.6.1 on one genotype: probabilities of the pairs, set to 0 where the permutation p is 0.05 or more.

    Second, for the pairs in `watch`, the probability before that filter and its permutation p.
    """
    inter, complexes, cofactor, _ = db
    where = {g: i for i, g in enumerate(names)}
    unit = lambda g: [g] if g in where else complexes.get(g, [g])  # noqa: E731
    signal = {u for c in ("ligand", "receptor") for g in inter[c] for u in unit(g)} | {g for v in cofactor.values() for g in v}
    signal = sorted(g for g in signal if g in where)
    D = X[:, [where[g] for g in signal]].toarray().astype(float)
    at = {g: i for i, g in enumerate(signal)}
    over = set()
    for g in groups:
        k = labels == g
        up = np.log(np.expm1(D[k]).mean(0) + 1) > np.log(np.expm1(D[~k]).mean(0) + 1)
        p = ss.mannwhitneyu(D[k], D[~k], axis=0, method="asymptotic")[1]
        over |= {signal[i] for i in np.where(up & (p < 0.05))[0]}
    ok = lambda g: g in over if g in where else (g in complexes and all(u in at for u in complexes[g])  # noqa: E731
                                                 and any(u in over for u in complexes[g]))
    pairs = inter[[ok(l) and ok(r) for l, r in zip(inter.ligand, inter.receptor)]]
    idx = lambda gs: [at[u] for u in gs if u in at]  # noqa: E731
    plan = dict(L=[idx(unit(g)) for g in pairs.ligand], R=[idx(unit(g)) for g in pairs.receptor])
    for key, col in dict(A="co_A_receptor", I="co_I_receptor", agonist="agonist", antagonist="antagonist").items():
        plan[key] = [(i, idx(cofactor[c])) for i, c in enumerate(pairs[col]) if c in cofactor and idx(cofactor[c])]
    used = sorted({j for key in ("L", "R") for u in plan[key] for j in u} | {j for k in ("A", "I", "agonist", "antagonist") for _, u in plan[k] for j in u})
    back = {j: i for i, j in enumerate(used)}
    for key in ("L", "R"):
        plan[key] = [[back[j] for j in u] for u in plan[key]]
    for key in ("A", "I", "agonist", "antagonist"):
        plan[key] = [(i, [back[j] for j in u]) for i, u in plan[key]]
    D = D[:, used] / D.max()
    P = _probability(_trimean(D, labels, groups), pairs, plan)
    above = np.zeros(P.shape)
    for _ in range(nboot):
        above += _probability(_trimean(D, rng.permutation(labels), groups), pairs, plan) > P
    seen = {n: (P[i].copy(), above[i] / nboot) for i, n in enumerate(pairs.interaction_name) if n in watch}
    P[(above / nboot >= 0.05)] = 0
    return dict(zip(pairs.interaction_name, P)), seen


def compare(ko, wt, groups):
    """KO minus control: the summed strength between groups, and each pair's probability as a long table."""
    zero = np.zeros((len(groups),) * 2)
    names = sorted(set(ko) | set(wt))
    d = np.stack([ko.get(n, zero) - wt.get(n, zero) for n in names])
    strength = pd.DataFrame(d.sum(0), index=groups, columns=groups)
    i, s, r = np.nonzero(d)
    pairs = pd.DataFrame(dict(pair=np.array(names)[i], sender=np.array(groups)[s], receiver=np.array(groups)[r], change=d[i, s, r]))
    return strength, pairs


def gene_stats(X, ko, names, genes):
    """Fold change, detection and p of named genes, without the filters of `deg`."""
    at = [int(np.where(names == g)[0][0]) for g in genes]
    d = X[:, at].toarray().astype(float)
    n1, n0 = ko.sum(), (~ko).sum()
    fc = np.log2((np.expm1(d[ko]).sum(0) + 1) / n1) - np.log2((np.expm1(d[~ko]).sum(0) + 1) / n0)
    p = ss.mannwhitneyu(d[ko], d[~ko], axis=0, method="asymptotic")[1]
    return pd.DataFrame({"log2fc": fc, "Ctrl detected": (d[~ko] > 0).mean(0), "KO detected": (d[ko] > 0).mean(0), "p": p,
                         "Bonferroni p": np.minimum(p * N_GENES, 1)}, index=genes)


def _one_genotype(job):
    X, names, labels, groups, db, s = job
    return cellchat(X, names, labels, groups, db, np.random.default_rng(s))


def cellchat_ko_minus_ctrl(X, ko, names, labelings, db, seeds):
    """CellChat per genotype for each labelling and its seed, three processes at a time; groups need 10 nuclei in both.

    One tuple per labelling: `compare`'s two tables, and {pair: {genotype: (probability, permutation p)}} of the watched pairs.
    """
    jobs, groups = [], []
    for labels, s in zip(labelings, seeds):
        g = [x for x in sorted(set(labels) - {"dropped"}) if min((ko & (labels == x)).sum(), (~ko & (labels == x)).sum()) >= 10]
        groups.append(g)
        for k in (ko, ~ko):
            m = k & np.isin(labels, g)
            jobs.append((X[m], names, labels[m], g, db, s))
    with ProcessPoolExecutor(3) as pool:
        out = list(pool.map(_one_genotype, jobs))
    frame = lambda x, g: pd.DataFrame(x, index=g, columns=g)  # noqa: E731
    tables = []
    for i, g in enumerate(groups):
        (k, k_seen), (c, c_seen) = out[2 * i], out[2 * i + 1]
        seen = {n: {t: tuple(frame(x, g) for x in w[n]) for t, w in (("Ctrl", c_seen), ("KO", k_seen)) if n in w} for n in set(k_seen) | set(c_seen)}
        tables.append((*compare(k, c, g), seen))
    return tables
