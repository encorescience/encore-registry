"""Readers for the paper's public tables outside DANDI (read into memory, nothing is written).

The bucket is the public store behind the Code Ocean collection the paper names
(9cf044ce-93c7-4c7e-bfa1-5d8c37aa42ec). It has no DOI or version, so the folder names, which
carry a time stamp, and the object sizes are what identifies the files.
"""
import gzip
import io
import pickle
import re
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor

import h5py
import numba
import numpy as np
import pandas as pd
import remfile
from scipy import sparse
from scipy.stats import chi2, rankdata
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.neighbors import NearestNeighbors

from lcne_data import get

S3 = "https://aind-open-data.s3.us-west-2.amazonaws.com/"
TX = "LCNE-transcriptomics-preprocessing_2026-07-08_16-23-00/"
RETRO = "LC-NE_retrograde_soma_table_2026-07-13_18-31-14/manual_proofread_ccf_37brains.csv"
MESH = "LC_percentile_meshes_2026-07-10_21-13-43/core_mesh.obj"
H2B = "LC_H2B_trailmap_probabilities_and_point_calls/segmentation_and_quantification/"
BARSEQ = "BARseq-MAPseq-LC-NE-combined_2026-06-17_03-12-50/other_results/"
MMIDAS = "LC-mmidas-results-seed-pca_2026-07-09_10-34-00/all_mmidas_outcome_w_seed_w_pca.pkl"
GENCODE = ("https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_mouse/release_M38/"
           "gencode.vM38.annotation.gtf.gz")
BREGMA_PIR = np.array([216, 18, 228])       # 25 um voxels
MIDLINE = 227.5106275                       # LCNE_transcriptomics at 8a7168d, processing.py
SITES = ["frontal cortex", "cerebellum", "spinal cord"]


def listing(prefix, delimiter=None):
    out, token = [], None
    while True:
        q = {"list-type": 2, "prefix": prefix}
        if delimiter:
            q["delimiter"] = delimiter
        if token:
            q["continuation-token"] = token
        x = ET.fromstring(re.sub(r' xmlns="[^"]+"', "", get(S3, params=q).text, count=1))
        out += [(c.find("Key").text, int(c.find("Size").text)) for c in x.findall("Contents")]
        out += [(c.find("Prefix").text, 0) for c in x.findall("CommonPrefixes")]
        token = x.findtext("NextContinuationToken")
        if not token:
            return out


def table(key, **kw):
    return pd.read_csv(io.BytesIO(get(S3 + key).content), **kw)


def many(keys, fn, workers=16):
    with ThreadPoolExecutor(workers) as ex:
        return list(ex.map(lambda k: fn(get(S3 + k).content), keys))


# ---------------------------------------------------------------- h5ad

def _strings(d):
    return np.array([x.decode() if isinstance(x, bytes) else str(x) for x in d[()]])


def _index(g):
    k = g.attrs["_index"]
    return _strings(g[k.decode() if isinstance(k, bytes) else k])


def _column(g):
    if isinstance(g, h5py.Group):
        cat, code = _strings(g["categories"]), g["codes"][()]
        return np.where(code >= 0, cat[code], None)
    return g[()]


def _matrix(g):
    if isinstance(g, h5py.Dataset):
        return g[()]
    kind = g.attrs.get("encoding-type", "csr_matrix")
    cls = sparse.csc_matrix if "csc" in str(kind) else sparse.csr_matrix
    return cls((g["data"][()], g["indices"][()], g["indptr"][()]), shape=tuple(g.attrs["shape"]))


def h5ad(key, layers=(), obs=(), obsm=(), x=True):
    f = h5py.File(remfile.File(S3 + key), "r")
    d = {"cells": _index(f["obs"]), "genes": _index(f["var"])}
    if x:
        d["X"] = _matrix(f["X"])
    for k in layers:
        d[k] = _matrix(f["layers"][k])
    for k in obs:
        d[k] = _column(f["obs"][k])
    for k in obsm:
        d[k] = f["obsm"][k][()]
    return d


# ---------------------------------------------------------------- pseudospace

def scale(X, clip=10.0):
    X = np.asarray(X, float)
    sd = X.std(0, ddof=1)
    sd[sd == 0] = 1
    return np.clip((X - X.mean(0)) / sd, -clip, clip)


def pca_scores(X, n=10):
    X = X - X.mean(0)
    w, v = np.linalg.eigh(X.T @ X)
    w, v = w[::-1], v[:, ::-1][:, :n]
    return X @ v, w[:n] / w.sum()


def pseudospace(P, umap, deg=3, n_points=10000):
    """Methods, Pseudospace analysis; returns scores in cell order, explained variance, distances."""
    U = umap[:, :2] - umap[:, :2].mean(0)
    u = U @ np.linalg.svd(U, full_matrices=False)[2][0]
    coef = np.array([np.polyfit(u, P[:, k], deg) for k in range(P.shape[1])])
    grid = np.linspace(u.min(), u.max(), n_points)
    curve = np.array([np.polyval(c, grid) for c in coef]).T
    d, i = NearestNeighbors(n_neighbors=1).fit(curve).kneighbors(P)
    fit = curve[i[:, 0]]
    r2 = 1 - ((P - fit) ** 2).sum() / ((P - P.mean(0)) ** 2).sum()
    return (grid[i[:, 0]] - grid[0]) / (grid[-1] - grid[0]), r2, d[:, 0]


def rank_rows(X):
    X = X.toarray() if sparse.issparse(X) else np.asarray(X)
    R = rankdata(X, axis=1)
    sd = R.std(1)
    sd[sd == 0] = 1e-10
    return (R - R.mean(1)[:, None]) / sd[:, None]


def knn_transfer(ref, query, values, k, tau=1.0):
    """Softmax-weighted mean of the k nearest reference cells on rank-standardised genes."""
    d, i = NearestNeighbors(n_neighbors=k).fit(ref).kneighbors(query)
    w = np.exp(-(d - d.min(1, keepdims=True)) / tau)
    return (w * values[i]).sum(1) / w.sum(1), i, d


# ---------------------------------------------------------------- spatial axes (ML, AP, DV)

def unit(v):
    return np.asarray(v, float).ravel() / np.linalg.norm(v)


def cca_direction(F, X):
    """First CCA weight vector of the coordinates, in standardised coordinates as in scikit-learn
    (CCA with one component against a 3-column block has a closed form)."""
    F = F[:, F.std(0) > 1e-12]
    F, X = (F - F.mean(0)) / F.std(0), (X - X.mean(0)) / X.std(0)
    C = X.T @ F
    M = np.linalg.solve(X.T @ X, C @ np.linalg.lstsq(F.T @ F, C.T, rcond=1e-10)[0])
    w, v = np.linalg.eig(M)
    return unit(np.real(v[:, np.argmax(np.real(w))]))


def lda_direction(lab, X):
    return unit(LinearDiscriminantAnalysis(n_components=1).fit(X, lab).scalings_[:, 0])


def bootstrap_axis(fit, A, X, n_boot, rng):
    ax = fit(A, X)
    B = []
    for _ in range(n_boot):
        i = rng.integers(0, len(X), len(X))
        b = fit(A[i], X[i])
        B.append(b if b @ ax >= 0 else -b)
    return ax, np.array(B)


def compare_axes(bx, by, Bx, By, rng, n_pair=10000):
    """Methods, Comparison of two primary spatial axes."""
    e1 = unit(by - (by @ bx) * bx)
    A = np.array([e1, np.cross(bx, e1)])
    d = A @ by
    D = By[rng.integers(0, len(By), n_pair)] @ A.T - Bx[rng.integers(0, len(Bx), n_pair)] @ A.T
    Ci = np.linalg.inv(np.cov(D.T))
    W = float(d @ Ci @ d)
    D0 = D - D.mean(0)
    null = np.einsum("ni,ij,nj->n", D0, Ci, D0)
    return {"angle": float(np.degrees(np.arccos(np.clip(bx @ by, -1, 1)))), "W": W,
            "p_boot": float((np.sum(null >= W) + 1) / (n_pair + 1)), "p_chi2": float(chi2.sf(W, 2))}


def voxel_to_mm(p):
    """25 um CCF voxels (AP, DV, ML) to (|ML|, AP growing backwards, DV growing upwards) in mm."""
    q = (np.asarray(p, float) - BREGMA_PIR) * 0.025
    return np.c_[np.abs(q[:, 2]), q[:, 0], -q[:, 1]]


def retro_table():
    """Retrograde somata; the file's x, y, z are ML, DV, AP voxels."""
    t = table(RETRO)
    return t, voxel_to_mm(t[["z", "y", "x"]].to_numpy())


def merfish_table():
    m = h5ad(TX + "merfish/adata_mer_subset_2_2k.h5ad", obs=("mouse_name",), obsm=("spatial",))
    m["X"] = 1000 * m["X"] / m["X"].sum(1, keepdims=True)
    keep = m["spatial"][:, 1] <= 220
    for k in ("cells", "X", "mouse_name", "spatial"):
        m[k] = m[k][keep]
    m["mm"] = voxel_to_mm(m["spatial"])
    m["n_all"] = len(keep)
    return m


# ---------------------------------------------------------------- mesh

def obj_mesh(data):
    v, f = [], []
    for line in data.decode().splitlines():
        p = line.split()
        if p[:1] == ["v"]:
            v.append([float(x) for x in p[1:4]])
        elif p[:1] == ["f"]:
            f.append([int(x.split("/")[0]) - 1 for x in p[1:4]])
    return np.array(v), np.array(f)


def mesh_volume(v, f):
    a, b, c = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    return abs(np.einsum("ij,ij->i", a, np.cross(b, c)).sum() / 6)


@numba.njit(parallel=True, cache=False)
def _crossings(a, b, c, pts):
    n = np.zeros(len(pts), np.int64)
    for i in numba.prange(len(pts)):
        x, y, z = pts[i]
        for j in range(len(a)):
            d = (b[j, 0] - a[j, 0]) * (c[j, 1] - a[j, 1]) - (c[j, 0] - a[j, 0]) * (b[j, 1] - a[j, 1])
            if d == 0:
                continue
            s = ((x - a[j, 0]) * (c[j, 1] - a[j, 1]) - (c[j, 0] - a[j, 0]) * (y - a[j, 1])) / d
            if s < 0 or s > 1:
                continue
            t = ((b[j, 0] - a[j, 0]) * (y - a[j, 1]) - (x - a[j, 0]) * (b[j, 1] - a[j, 1])) / d
            if t >= 0 and s + t <= 1 and a[j, 2] + s * (b[j, 2] - a[j, 2]) + t * (c[j, 2] - a[j, 2]) > z:
                n[i] += 1
    return n


def inside(v, f, pts):
    """Parity of the crossings of a ray along the third axis with the triangles."""
    return _crossings(v[f[:, 0]], v[f[:, 1]], v[f[:, 2]], np.asarray(pts, float) + 1e-6) % 2 == 1


def nuclei():
    """Dbh+ nuclei of the 8 brains, um, reflected into one hemisphere and cropped as in the paper's code."""
    keys = [k for p, _ in listing(H2B, "/") for k, _ in listing(p + "points_ccf") if k.endswith(".npy")]
    out = []
    for k, a in zip(keys, many(keys, lambda b: np.load(io.BytesIO(b), allow_pickle=False))):
        p = a * 1000 * np.array([-1, 1, -1])
        right = p[:, 0] > 5700
        p[right, 0] = 11400 - p[right, 0]
        q = ((p[:, 1] > 9000) & (p[:, 1] < 12000) & (p[:, 0] > 3000) & (p[:, 2] > 3000)
             & ~((p[:, 2] > 4800) & (p[:, 1] > 10800)))
        out.append(pd.DataFrame(p[q], columns=["ML", "AP", "DV"]).assign(
            brain=re.search(r"_(\d{6})_", k).group(1), right=right[q]))
    return pd.concat(out, ignore_index=True)


# ---------------------------------------------------------------- gene lengths, retro-seq, cluster runs

def in_parts(url, step=4_000_000, workers=8):
    """One file in byte ranges, several at a time."""
    size = int(get(url, headers={"Range": "bytes=0-0"}).headers["Content-Range"].split("/")[1])
    with ThreadPoolExecutor(workers) as ex:
        return b"".join(ex.map(lambda a: get(url, headers={"Range": f"bytes={a}-{min(a + step, size) - 1}"}).content,
                               range(0, size, step)))


def exon_lengths():
    """Summed length of all annotated exons per gene name (Methods; GENCODE vM38)."""
    n = {}
    for line in io.BytesIO(gzip.decompress(in_parts(GENCODE, workers=2))):
        if b"\texon\t" in line:
            c = line.split(b"\t")
            m = re.search(rb'gene_name "([^"]+)"', c[8])
            if m:
                k = m[1].decode()
                n[k] = n.get(k, 0) + int(c[4]) - int(c[3]) + 1
    return n


def impute_site(ref, site, query, strict, k=10):
    """Projection target of the retro-seq neighbours of each snRNA-seq cell. strict: at least 8 of 10 agree
    (Methods); otherwise 80% of the neighbours that carry one of the three labels (code)."""
    _, i = NearestNeighbors(n_neighbors=k).fit(ref).kneighbors(query)
    n = np.array([(site[i] == s).sum(1) for s in SITES]).T
    need = np.full(len(n), 8) if strict else (0.8 * n.sum(1)).astype(int)
    ok = (n.max(1) >= need) & (n.sum(1) > 0)
    return np.where(ok, np.array(SITES)[n.argmax(1)], "none")


class _Plain(pickle.Unpickler):
    """Loads numpy arrays and plain containers, and refuses everything else a pickle may ask for."""
    def find_class(self, module, name):
        if module.split(".")[0] == "numpy" and name in ("_reconstruct", "ndarray", "dtype", "scalar", "_frombuffer"):
            return super().find_class(module, name)
        if (module, name) == ("collections", "OrderedDict"):
            return super().find_class(module, name)
        raise pickle.UnpicklingError(f"refused {module}.{name}")


class _Frame(_Plain):
    """As _Plain, and the constructors of a pandas table."""
    TABLE = {("pandas.core.frame", "DataFrame"), ("pandas.core.internals.managers", "BlockManager"),
             ("pandas._libs.internals", "_unpickle_block"), ("pandas.core.indexes.base", "_new_Index"),
             ("pandas.core.indexes.base", "Index"), ("pandas.core.indexes.range", "RangeIndex"), ("builtins", "slice")}

    def find_class(self, module, name):
        return pickle.Unpickler.find_class(self, module, name) if (module, name) in self.TABLE else super().find_class(module, name)


# the authors' table of one row per LC-NE unit, with the units they selected and their regressions
UNITS = "LC-NE-beh-ephys-summary_2026-07-12_03-45-06/features_combined_beh_all.pkl"


def author_units():
    """Session and unit names as in the NWB files; used for comparisons only."""
    t = _Frame(io.BytesIO(get(S3 + UNITS).content)).load()
    t = t.loc[:, ~t.columns.duplicated()].reset_index(drop=True)
    part = t.session.str.extract(r"behavior_([^_]+)_(.*)")
    t["ses"] = part[0] + "-" + part[1].str.replace("_", "-")
    num = lambda x: str(x).replace(".", "", 1).isdigit()
    t["unit"] = [f"{float(x):g}" if num(x) else str(x) for x in t.unit_id]
    t["selected"], t["ctx"] = t.selected.astype(bool), t.tier_1.map(lambda x: x == 1)
    return t


def mmidas_runs():
    """The deposited MMIDAS runs: PC scores, and per run the seed and the labels of each arm."""
    d = _Plain(io.BytesIO(in_parts(S3 + MMIDAS, 16_000_000))).load()
    runs = []
    for r in d["all_results"]:
        lab = np.atleast_2d(np.asarray(r["outcome"]["pred_label"][0]))
        runs.append((int(r["seed_i"]), lab))
    return np.asarray(d["pca_10"]), runs


# ---------------------------------------------------------------- MAPseq

AREA = {"olf bulb": "OLF", "AON": "OLF", "motor ctx": "Isocortex", "orb ctx": "Isocortex", "ctx 1": "Isocortex",
        "ctx 2": "Isocortex", "ctx 3": "Isocortex", "ctx": "Isocortex", "cc": "Isocortex", "hippocampus": "HPF",
        "amygdala": "CTXsp", "amyg-GPe": "CTXsp", "amyg-Gpe": "CTXsp", "CPu": "CNU", "NAc": "CNU", "septum": "CNU",
        "BNST": "CNU", "thalamus": "TH", "hypothalamus": "HY", "midbrain": "MB", "cerebellum": "CB",
        "cerebellum I": "CB", "cerebellum II": "CB", "hindbrain": "P", "medulla": "MY", "sp cord 1": "Other",
        "sp cord 2": "Other", "sp cord 3": "Other"}
SHEETS = {"780345": ("780345_2025-03-24_12-00-00/MAPseq/sampleinfo_780345.tsv",
                     "780345_2025-03-24_12-00-00/MAPseq/M295_20250729_USEthis/M295_20250721.sampleinfo.xlsx"),
          "780346": ("780346_2025-07-23_12-00-00/MAPseq/sampleinfo_780346.xlsx",)}


def _tube_regions(brain):
    """Coarse region of each barcoded primer (the number in the BC columns) of one brain."""
    book = lambda k: pd.read_excel(io.BytesIO(get(S3 + k).content), sheet_name="Sample information", skiprows=1)
    if brain == "780345":                    # region by tube in one file, primer by tube in another
        a, x = table(SHEETS[brain][0], sep="\t"), book(SHEETS[brain][1]).iloc[:108, :7]
        x.columns = ["tube", "our", "name", "site", "qc", "bc", "brain"]
        x["tube"] = pd.to_numeric(x["tube"], errors="coerce")
        x = x.dropna(subset=["tube"]).drop_duplicates("tube").set_index("tube")["bc"]
        a["bc"] = pd.to_numeric(a["usertube"], errors="coerce").map(x)
    else:
        a = book(SHEETS[brain][0]).iloc[:120, :10]
        a.columns = ["tube", "our", "name", "siteinfo", "qc", "bc", "brain", "hemisphere", "region", "notes"]
        a = a[a["siteinfo"] == "target"]
    a = a.dropna(subset=["bc"])
    return dict(zip(a["bc"].astype(int), a["region"].str.strip().map(AREA)))


def mapseq(regions):
    """Barcode counts per neuron and region (1-mismatch matches), brain, and soma DV (25 um voxels)."""
    sel = table(BARSEQ + "BARseq_780345-780346_combined/fromLCNE_combined_LCcluster_neurons_CCFv2_uid_cpm_log_clust_colData.csv")
    cut = lambda s: s.astype(str).str.replace(r"\..*$", "", regex=True)
    dv = pd.Series(sel["CCF_DV"].to_numpy(), sel["batch"].astype(str) + "|" + cut(sel["uid"]))
    out = []
    for brain, batch in (("780345", "brain3"), ("780346", "brain4")):
        m = table(BARSEQ + f"BARseq_{brain}/MapSeq_matched_projections_1_mismatch.csv")
        black = table(BARSEQ + f"BARseq_{brain}/duplicate_blacklist_informed_final.csv", header=None, skiprows=1)[0]
        n_all, m = len(m), m[~m["CellID"].isin(black)]
        reg, bc = _tube_regions(brain), [c for c in m if c.startswith("BC")]
        t = pd.DataFrame({r: m[[c for c in bc if reg.get(int(c[2:])) == r]].sum(axis=1) for r in regions}).astype(float)
        t["brain"], t["matched"] = brain, n_all
        t["DV"] = dv[~dv.index.duplicated()].reindex(batch + "|" + cut(m["CellID"])).to_numpy()
        out.append(t[t[regions].sum(axis=1) > 0])
    return pd.concat(out, ignore_index=True)


# ---------------------------------------------------------------- mixture models (one run per process)

def mixture_run(job):
    """Silhouette score and BIC of one Gaussian mixture (full covariances, best of n_init starts)."""
    from sklearn.metrics import silhouette_score
    from sklearn.mixture import GaussianMixture
    from threadpoolctl import threadpool_limits
    X, k, seed = job
    with threadpool_limits(1):
        g = GaussianMixture(k, covariance_type="full", max_iter=1000, n_init=10, random_state=seed).fit(X)
        lab = g.predict(X)
        s = silhouette_score(X, lab) if len(np.unique(lab)) > 1 else np.nan
    return k, seed, s, g.bic(X)


def silhouette(job):
    from sklearn.metrics import silhouette_score
    from threadpoolctl import threadpool_limits
    X, lab = job
    with threadpool_limits(1):
        return silhouette_score(X, lab) if len(np.unique(lab)) > 1 else np.nan
