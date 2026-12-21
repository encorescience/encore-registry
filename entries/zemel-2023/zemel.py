"""Loading and measures for Zemel et al. (2023), eLife 12:e81992, on Dryad doi:10.5061/dryad.1zcrjdfvs.

The Dryad version read is 245933, the only published version (2023-07-26). Dryad downloads need a
token, so the files are staged before the run in /tmp/dryad/1zcrjdfvs/245933/ and read there, in
place (docs/archives.md, "Dryad"). Their SHA-256 digests are checked against Dryad's public file
list by `check_dryad_files`.

The dataset is one workbook, dryad_raw_data_jun_19_2023.xlsx, with one sheet per figure panel and a
sheet for Table 1. It holds per-cell (or per-segment, per-spine, per-gene) summary values, no
traces. Cells, segments and spines carry no identifiers; a row is one cell within its sheet.

Where each parameter comes from is said beside it: the claim's criterion (claims/zemel-2023.yaml,
which cites the paper), a passage of the paper (taken under protocol, Author, step 1.6), an
assumption (said to be one, with why), or a standard choice that cannot change a result.
"""
import hashlib
from functools import lru_cache
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
import requests
from scipy import stats

DRYAD_ID = "1zcrjdfvs"
DRYAD_VERSION = "245933"
DRYAD_DOI = "10.5061/dryad.1zcrjdfvs"
# Where tools/stage_files.py puts the pinned version's files before a run (docs/archives.md, "Dryad").
DRYAD_DIR = Path("/tmp") / "dryad" / DRYAD_ID / DRYAD_VERSION
WORKBOOK = DRYAD_DIR / "dryad_raw_data_jun_19_2023.xlsx"
DRYAD_FILES_API = f"https://datadryad.org/api/v2/versions/{DRYAD_VERSION}/files"

# Current levels of the 1 s steps, from the column headers of the Fig.3B, 3D, 5 and 8 sheets
# (0 to 500 pA in 100 pA steps; the claims file's open detail D said the deposit decides).
CURRENTS = np.array([0, 100, 200, 300, 400, 500])


# ---------------------------------------------------------------- archive

def dryad_file_list():
    """Dryad's public file list of the pinned version: name -> (size, sha256)."""
    r = requests.get(DRYAD_FILES_API, timeout=60)
    r.raise_for_status()
    return {f["path"]: (f["size"], f["digest"]) for f in r.json()["_embedded"]["stash:files"]}


def check_dryad_files():
    """Compare each staged file with Dryad's listed size and SHA-256; return a table."""
    rows = []
    for name, (size, digest) in dryad_file_list().items():
        p = DRYAD_DIR / name
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        rows.append(dict(file=name, size=size, staged_size=p.stat().st_size, sha256=digest,
                         matches=(h == digest and p.stat().st_size == size)))
    return pd.DataFrame(rows)


# ---------------------------------------------------------------- reading

@lru_cache(maxsize=1)
def _book():
    wb = openpyxl.load_workbook(WORKBOOK, read_only=True, data_only=True)
    out = {ws.title: [list(r) for r in ws.iter_rows(values_only=True)] for ws in wb.worksheets}
    wb.close()
    return out


def sheet_names():
    return list(_book())


def raw(sheet):
    """The sheet's rows as lists, as stored (README: empty entries are the string "null")."""
    return _book()[sheet]


def _num(v):
    if v is None or isinstance(v, str):  # "null" (README) or a label
        return np.nan
    return float(v)


def header_rows(sheet):
    """Number of leading rows holding text (labels) and no numbers."""
    n = 0
    for r in raw(sheet):
        vals = [v for v in r if v is not None and v != "null"]
        if vals and all(isinstance(v, str) for v in vals):
            n += 1
        else:
            break
    return n


def grid(sheet, header_rows, ncols=None):
    """Numeric body of a sheet below `header_rows` rows, first `ncols` columns, as a 2D array.
    Rows that are empty in those columns are dropped."""
    rows = raw(sheet)[header_rows:]
    ncols = ncols or max(len(r) for r in rows)
    a = np.array([[_num(v) for v in (r + [None] * ncols)[:ncols]] for r in rows], float)
    return a[~np.all(np.isnan(a), axis=1)]


def two_groups(sheet, header_rows=1, cols=(0, 1)):
    """Two columns of per-cell values (RA, AId), NaNs removed."""
    a = grid(sheet, header_rows, max(cols) + 1)
    return [a[:, c][~np.isnan(a[:, c])] for c in cols]


def fi_by_group(sheet):
    """An F-I sheet (Fig.3B, 3D and the drug sheets): 12 columns alternating two groups
    (RA/AId or pre/post) over the six current levels. Returns two arrays, cells x 6, each with
    the rows that are complete for that group."""
    a = grid(sheet, 2, 12)
    g0, g1 = a[:, 0::2], a[:, 1::2]
    return g0[~np.isnan(g0).any(1)], g1[~np.isnan(g1).any(1)]


def paired_cols(sheet):
    """A before/after sheet with columns half-width control, drug, repolarization control, drug.
    Returns a dict of arrays; rows are cells."""
    a = grid(sheet, 2, 4)
    return dict(hw_pre=a[:, 0], hw_post=a[:, 1], rep_pre=a[:, 2], rep_post=a[:, 3])


TABLE1_VARS = ["AP#", "Thresh", "Amp", "HW", "Max Depol", "Max Repol", "Peak", "AHP",
               "Time Constant", "Capacit", "Input Res"]


def table1():
    """Table1 sheet in long form: temp (24 or 40), region (RA/AId), var, row, value, unit as
    in the header. Units are converted to those of the paper's Table 1: V to mV for threshold
    and amplitude at 24 C, s to ms for the time constant, F to pF for the capacitance."""
    r = raw("Table1")
    temps, names, regions = r[0], r[1], r[2]
    recs = []
    for j, (t, n, g) in enumerate(zip(temps, names, regions)):
        if n is None:
            continue
        unit = n[n.find("(") + 1:n.find(")")] if "(" in n else ""
        var = n.split(" (")[0].strip()
        for i, row in enumerate(r[3:]):
            v = _num(row[j] if j < len(row) else None)
            if np.isnan(v):
                continue
            recs.append(dict(temp=int(t.split()[0]), region=g, var=var, unit=unit, row=i, raw=v))
    d = pd.DataFrame(recs)
    scale = {"V": 1e3, "s": 1e3, "F": 1e12}
    d["value"] = d["raw"] * d["unit"].map(scale).fillna(1.0)
    d["unit_paper"] = d["unit"].map({"V": "mV", "s": "ms", "F": "pF"}).fillna(d["unit"])
    return d


def t1(var, temp, region):
    d = table1()
    s = d[(d["var"] == var) & (d.temp == temp) & (d.region == region)]
    return s.set_index("row")["value"]


# ---------------------------------------------------------------- statistics

def mean_sem(x):
    x = np.asarray(x, float)
    return x.mean(), x.std(ddof=1) / np.sqrt(len(x))


def ttest(a, b, equal_var=True):
    """Two-tailed unpaired t-test (Student's when equal_var, else Welch's); t is a - b."""
    r = stats.ttest_ind(a, b, equal_var=equal_var)
    return float(r.statistic), float(r.pvalue)


def mwu(a, b, method="auto"):
    """Two-tailed Mann-Whitney U test. U is reported as the smaller of the two U values, as Prism
    reports it. `method` is scipy's ("auto": the normal approximation with ties or more than 8
    values per group; "exact": the exact distribution, which ignores ties)."""
    r = stats.mannwhitneyu(a, b, alternative="two-sided", method=method)
    u1 = float(r.statistic)
    return min(u1, len(a) * len(b) - u1), float(r.pvalue)


def paired(pre, post):
    """Two-tailed paired t-test of post against pre; t has the sign of post - pre."""
    r = stats.ttest_rel(post, pre)
    return float(r.statistic), float(r.pvalue)


def pct_change(pre, post):
    """Open detail B of the claims file: (a) mean over cells of 100 (post - pre) / pre, with its
    SEM; (b) 100 (mean post - mean pre) / mean pre."""
    pre, post = np.asarray(pre, float), np.asarray(post, float)
    per = 100 * (post - pre) / pre
    m, s = mean_sem(per)
    return dict(a=m, a_sem=s, b=100 * (post.mean() - pre.mean()) / pre.mean())


def two_way_anova(y, a, b):
    """Ordinary two-way ANOVA with interaction (type II sums), as the claims file reads the
    F(5, 438)-style degrees of freedom. The Figure 3 designs are unbalanced (39 and 36, 13 and 12
    cells), so type II and type III sums differ for the main effects; the interaction term, the
    one the claims judge, is the same under both. Returns a table with df, F and p per term."""
    import statsmodels.api as sm
    import statsmodels.formula.api as smf
    d = pd.DataFrame(dict(y=y, a=pd.Categorical(a), b=pd.Categorical(b)))
    m = smf.ols("y ~ C(a) * C(b)", d).fit()
    t = sm.stats.anova_lm(m, typ=2)
    t["df_resid"] = m.df_resid
    return t.rename(columns={"PR(>F)": "p"})


def tukey_within_levels(y, group, level):
    """Tukey's HSD over all group x level cell means (the legends' "Tukey's post hoc"), keeping
    the comparisons of the two groups within each level. Whether Prism's family was all cell
    means or the comparisons within each level is not said; all cell means is the more
    conservative family (a choice, shown as such)."""
    from statsmodels.stats.multicomp import pairwise_tukeyhsd
    lab = np.array([f"{g}|{l}" for g, l in zip(group, level)])
    r = pairwise_tukeyhsd(np.asarray(y, float), lab)
    t = pd.DataFrame(r.summary().data[1:], columns=r.summary().data[0])
    t[["g1", "l1"]] = t.group1.str.split("|", expand=True)
    t[["g2", "l2"]] = t.group2.str.split("|", expand=True)
    t = t[(t.l1 == t.l2) & (t.g1 != t.g2)].copy()
    return t[["l1", "g1", "g2", "meandiff", "p-adj"]].rename(columns={"l1": "level"})


def _gg_epsilon(X):
    """Greenhouse-Geisser epsilon for a within factor; X is subjects x levels."""
    k = X.shape[1]
    if k < 3:
        return 1.0
    S = np.cov(X, rowvar=False)
    # Orthonormal contrasts (Helmert) for the k levels.
    C = np.zeros((k, k - 1))
    for j in range(1, k):
        C[:j, j - 1] = 1.0
        C[j, j - 1] = -j
        C[:, j - 1] /= np.linalg.norm(C[:, j - 1])
    M = C.T @ S @ C
    return float(np.trace(M) ** 2 / ((k - 1) * np.trace(M @ M)))


def rm_oneway(X):
    """Repeated measures one-way ANOVA on X (subjects x conditions), with the Greenhouse-Geisser
    correction that the fractional degrees of freedom of the legends show. Returns F, df1, df2
    (uncorrected), epsilon, p uncorrected and p corrected."""
    X = np.asarray(X, float)
    n, k = X.shape
    gm = X.mean()
    ss_cond = n * ((X.mean(0) - gm) ** 2).sum()
    ss_subj = k * ((X.mean(1) - gm) ** 2).sum()
    ss_err = ((X - gm) ** 2).sum() - ss_cond - ss_subj
    df1, df2 = k - 1, (k - 1) * (n - 1)
    F = (ss_cond / df1) / (ss_err / df2)
    eps = _gg_epsilon(X)
    return dict(F=F, df1=df1, df2=df2, eps=eps, df1_gg=eps * df1, df2_gg=eps * df2,
                p=float(stats.f.sf(F, df1, df2)), p_gg=float(stats.f.sf(F, eps * df1, eps * df2)))


def rm_twoway_drug_current(pre, post):
    """Repeated measures two-way ANOVA, drug (pre, post) by current (six levels), both within
    cells, as the Figure 5 and 8 legends name it. With two drug levels the interaction is the
    one-way repeated measures ANOVA over current of the per-cell differences post - pre, the
    current main effect that of the per-cell means over drug, and the drug main effect a paired
    test of the per-cell means over current. Each term is given with and without the
    Greenhouse-Geisser correction (claims file, open detail C)."""
    pre, post = np.asarray(pre, float), np.asarray(post, float)
    n = len(pre)
    inter = rm_oneway(post - pre)
    # The interaction and current SS of the two-way design are twice those of the one-way on
    # differences / means over half; F is unchanged by that scaling.
    curr = rm_oneway((pre + post) / 2)
    d = (post - pre).mean(1)
    t = d.mean() / (d.std(ddof=1) / np.sqrt(n))
    drug = dict(F=t ** 2, df1=1, df2=n - 1, eps=1.0, df1_gg=1, df2_gg=n - 1,
                p=float(stats.f.sf(t ** 2, 1, n - 1)), p_gg=float(stats.f.sf(t ** 2, 1, n - 1)))
    return pd.DataFrame(dict(interaction=inter, current=curr, drug=drug)).T


def rm_twoway_tukey_500(pre, post):
    """Paired comparison of pre against post at each current level with the error term of the
    drug x current cells (Prism's Tukey/Sidak in a two-way RM design pools the cell errors);
    here a paired t-test per level, Bonferroni over six levels, a stand-in that is shown as one."""
    out = []
    for j, c in enumerate(CURRENTS):
        t, p = paired(pre[:, j], post[:, j])
        out.append(dict(current=c, t=t, p=p, p_bonf=min(1, 6 * p)))
    return pd.DataFrame(out)


# ---------------------------------------------------------------- morphology

def split_branches(dist, dens):
    """Fig1-SuppFig.1E holds (distance, density) pairs for every branch, stacked with no branch
    identifier. A new branch starts where the distance decreases (an assumption read from the
    values: within a run the distance increases at every row)."""
    dist, dens = np.asarray(dist, float), np.asarray(dens, float)
    ok = ~np.isnan(dist)
    dist, dens = dist[ok], dens[ok]
    starts = np.r_[0, np.where(np.diff(dist) < 0)[0] + 1]
    ends = np.r_[starts[1:], len(dist)]
    return [(dist[s:e], dens[s:e]) for s, e in zip(starts, ends)]


def binned_profile(branches, width=10.0, max_dist=None):
    """Average density per distance bin over all points of all branches (bin width 10 um, the
    claim's standard plotting choice), and the number of branches contributing to each bin."""
    d = np.concatenate([b[0] for b in branches])
    v = np.concatenate([b[1] for b in branches])
    bid = np.concatenate([np.full(len(b[0]), i) for i, b in enumerate(branches)])
    top = max_dist or d.max()
    edges = np.arange(0, top + width, width)
    k = np.digitize(d, edges) - 1
    rows = []
    for i in range(len(edges) - 1):
        m = k == i
        rows.append(dict(lo=edges[i], hi=edges[i + 1], mean=v[m].mean() if m.any() else np.nan,
                         n_points=int(m.sum()), n_branches=len(np.unique(bid[m]))))
    return pd.DataFrame(rows)


def local_maxima(y):
    """Indices of local maxima of a profile (ends excluded), NaNs skipped. A run of equal values
    counts once, at its first index, and only when it is higher than the values on both sides."""
    y = np.asarray(y, float)
    idx = np.where(~np.isnan(y))[0]
    z = y[idx]
    starts = np.r_[0, np.where(np.diff(z) != 0)[0] + 1]   # runs of equal values
    v = z[starts]
    return [int(idx[starts[i]]) for i in range(1, len(v) - 1) if v[i] > v[i - 1] and v[i] > v[i + 1]]


# ---------------------------------------------------------------- comparative genomics (data elsewhere)

EFETCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"

# RefSeq proteins, pinned by accession.version. Human: KCNC1 isoform 1 (585 aa, Kv3.1b), KCNC2 isoform
# Kv3.2a, KCNC3 isoform 1, KCNC4 isoform a. Zebra finch (GCF_003957565.2): KCNC1 (GeneID 100144433)
# isoform X2 (585 aa, the Kv3.1b-length isoform), KCNC2 isoform X1, KCNC4 isoform X1, and
# LOC115491734 (annotated KCNC1, the paper's KCNC3) isoforms X1 (.1, the version of Annotation
# Release 106; .2 is later) and X2.
HUMAN = {"KCNC1": "NP_001106212.1", "KCNC2": "NP_631874.1", "KCNC3": "NP_004968.2", "KCNC4": "NP_004969.2"}
FINCH = {"KCNC1": "XP_002197869.2", "KCNC2": "XP_030115852.4", "KCNC4": "XP_030111648.3",
         "LOC115491734": "XP_041568942.1"}
FINCH_KCNC3_OTHER = ["XP_041568942.2", "XP_041568943.1"]
FINCH_KCNC1_OTHER = ["XP_012429562.1", "XP_012429561.1", "XP_072785797.1", "XP_030129714.1", "XP_030129715.1"]


def fetch_proteins(accessions):
    """Protein sequences from NCBI E-utilities, by accession.version; a failed request is an error."""
    from Bio import SeqIO
    import io
    r = requests.get(EFETCH, params=dict(db="protein", id=",".join(accessions), rettype="fasta", retmode="text"),
                     timeout=120)
    r.raise_for_status()
    seqs = {rec.id: str(rec.seq) for rec in SeqIO.parse(io.StringIO(r.text), "fasta")}
    missing = set(accessions) - set(seqs)
    if missing:
        raise RuntimeError(f"NCBI returned no sequence for {sorted(missing)}")
    return seqs


def align_identity(a, b, mode):
    """Percent identity of a pairwise alignment with BLOSUM62. `local`: Smith-Waterman with BLAST's
    default protein gap costs (existence 11, extension 1, so a gap of length k costs 11 + k; in
    Biopython's terms open -12, extend -1), identities over the aligned length, the reading
    closest to the BLAST alignments the Methods name; `global`: Needleman-Wunsch with EMBOSS
    needle's defaults (open 10, extend 0.5), identities over the alignment length and over the
    shorter sequence. Returns identity, alignment score and the aligned start and end in `a`."""
    from Bio.Align import PairwiseAligner, substitution_matrices
    go, ge = (12, 1) if mode == "local" else (10, 0.5)
    al = PairwiseAligner(mode=mode, substitution_matrix=substitution_matrices.load("BLOSUM62"),
                         open_gap_score=-go, extend_gap_score=-ge)
    aln = al.align(a, b)[0]
    s1, s2 = aln[0], aln[1]
    ident = sum(x == y and x != "-" for x, y in zip(s1, s2))
    start, end = int(aln.aligned[0][0][0]), int(aln.aligned[0][-1][1])
    return dict(identity=100 * ident / len(s1), identity_shorter=100 * ident / min(len(a), len(b)),
                score=float(aln.score), aligned_len=len(s1), a_start=start + 1, a_end=end)


# The KCNC1L test. The Methods (Comparative genomics) start from "all genes annotated as KCNCs" in
# RefSeq and assign orthology by "the top-scoring reciprocal cross-species alignments"; the gene
# search and the best-match assignment below follow those two steps. Synteny and the gap inspection
# are not repeated. The three KCNC1L loci are those the Figure 7, figure supplement 1 legend names.
ESEARCH = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
ESUMMARY = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi"
ELINK = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/elink.fcgi"
KCNC1L_LOCI = {"Calypte anna": "103535180", "Falco peregrinus": "101916395", "Strigops habroptila": "115612452"}
# The legend's other KCNC1L loci: unannotated in chicken and mallard, annotated as KCNC3-like in the rest.
KCNC1L_LEGEND_OTHER = {"chicken": "121110537", "mallard": "119717969", "swan goose": "125184401",
                       "downy woodpecker": "104306393", "little egret": "104122410", "common cuckoo": "104054307",
                       "hoatzin": "104336283", "golden eagle": "115333930", "bald eagle": "104834773",
                       "northern goshawk": "126050308", "saker falcon": "102060204", "gyrfalcon": "119157422"}


def _eutils(url, **params):
    """One E-utilities request (JSON); a failed request is an error. Paced under NCBI's 3 per second."""
    import time
    time.sleep(0.4)
    r = requests.get(url, params=dict(retmode="json", **params), timeout=120)
    r.raise_for_status()
    return r.json()


def kv3_genes(organism):
    """Current NCBI Gene records of `organism` whose name has "potassium" and "subfamily C" (the
    Kv3/KCNC genes and loci annotated as KCNC-like): a table of gene id, symbol and description."""
    ids = _eutils(ESEARCH, db="gene", retmax=100,
                  term=f'"{organism}"[orgn] AND potassium[title] AND "subfamily C"[title] AND alive[prop]'
                  )["esearchresult"]["idlist"]
    if not ids:
        return pd.DataFrame(columns=["gene", "symbol", "description", "chromosome"])
    d = _eutils(ESUMMARY, db="gene", id=",".join(ids))["result"]
    return pd.DataFrame([dict(gene=i, symbol=d[i]["name"], description=d[i]["description"],
                              chromosome=d[i]["chromosome"]) for i in d["uids"]])


def gene_summaries(gene_ids):
    """NCBI Gene name, description, organism and status (live, secondary or discontinued) of each id."""
    d = _eutils(ESUMMARY, db="gene", id=",".join(gene_ids))["result"]
    status = {"": "live", "0": "live", "1": "secondary", "2": "discontinued"}  # NCBI gives "" for a live record
    return pd.DataFrame([dict(gene=i, symbol=d[i]["name"], description=d[i]["description"],
                              organism=d[i]["organism"]["scientificname"], status=status[str(d[i]["status"])])
                         for i in d["uids"]])


def longest_refseq_protein(gene_id):
    """The longest RefSeq protein of a gene, as (accession.version, sequence); None for a gene with
    no protein (a non-coding transcript)."""
    links = _eutils(ELINK, dbfrom="gene", db="protein", id=gene_id, linkname="gene_protein_refseq")
    ids = [i for ls in links["linksets"] for db in ls.get("linksetdbs", []) for i in db["links"]]
    if not ids:
        return None
    from Bio import SeqIO
    import io
    import time
    time.sleep(0.4)
    r = requests.get(EFETCH, params=dict(db="protein", id=",".join(ids), rettype="fasta", retmode="text"),
                     timeout=120)
    r.raise_for_status()
    recs = list(SeqIO.parse(io.StringIO(r.text), "fasta"))
    if len(recs) != len(ids):
        raise RuntimeError(f"NCBI returned {len(recs)} of {len(ids)} proteins of gene {gene_id}")
    best = max(recs, key=lambda rec: (len(rec.seq), rec.id))
    return best.id, str(best.seq)


def local_score(a, b):
    """Smith-Waterman score with BLOSUM62 and BLAST's gap costs, as in `align_identity`."""
    from Bio.Align import PairwiseAligner, substitution_matrices
    al = PairwiseAligner(mode="local", substitution_matrix=substitution_matrices.load("BLOSUM62"),
                         open_gap_score=-12, extend_gap_score=-1)
    return float(al.score(a, b))
