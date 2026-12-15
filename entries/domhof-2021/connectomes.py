"""Loading and graph measures for Domhof, Jung, Eickhoff & Popovych (2021), Network Neuroscience 5(3).

Data are streamed from the EBRAINS data proxy (docs/archives/ebrains.md) into memory:

- EBRAINS:3PMM-FPW v1.2 (KG id 2a52e7c3-9aad-49db-bb71-4ed0208ae7cb), one zip per parcellation with
  ``1StructuralConnectivity/<sbj>/Counts.csv``, ``Lengths.csv`` and
  ``2FunctionalConnectivity/<sbj>/EmpCorrFC_<session>.csv``.
- EBRAINS:F9DP-WCQ v1.0 (KG id 164b7564-1730-4b51-9c98-308005b620dd), one zip per parcellation with
  ``<sbj>/rfMRI_<session>_BOLD.tsv`` (1200 x N).

The graph measures follow the paper's code, jugit.fz-juelich.de/inm7/public/parcellation-modelling
at commit 92db808 (1GeneralCode/4AnalysisScripts/GraphTheoreticalAnalysis/GraphTheoryMetrics.py and
LouvainFunctions.py), as the claims file's opening comment cites them:

- Diagonals of SC, PL and FC are set to 0 (GraphAnalysis.py).
- Degree: row sum; SC raw counts, FC arctanh of the positive elements (degree_gamma_fit). Gamma
  fitted with scipy.stats.gamma.fit(floc=0) on the nonzero degrees.
- Closeness centrality of PL: 1 / mean weighted shortest path length, PL as edge length, gamma fit
  as above (closeness_centrality_fit). Unreachable pairs are NaN and left out of the means, and
  isolated nodes are dropped, as in the code (closeness_centrality_fit sets infinite paths to NaN,
  takes 1 / np.nanmean and fits the non-NaN values). Characteristic path length = nanmean of the shortest paths, global efficiency =
  nanmean of their inverses; for FC the edge length is 1 / arctanh(positive FC). The code uses
  NetworkX Dijkstra; scipy.sparse.csgraph Dijkstra gives the same shortest paths (standard choice,
  checked against NetworkX in the notebook).
- Clustering: networkx.average_clustering with weights (Onnela form, weights over the largest
  weight), written here in matrix form and checked against NetworkX in the notebook.
- Modularity: the code's modified_louvain, a deterministic Louvain (nodes in index order, ties to
  the lowest community label) maximizing the Rubinov & Sporns (2011) signed modularity, on the raw
  SC counts and the raw signed FC. Written here with the change in modularity in its simplified
  closed form (2 k_in / nu - 2 Sigma_tot k / nu^2, the code's expression after its Sigma_in terms
  cancel); this can only differ from the code on exact floating point ties (standard choice).
  The Q* returned is, as in the code, the one optimize_modularity returns for the last level,
  Q_star_calc(A_compressed, coms), on the compressed matrix. For signed FC this differs from Q* of
  the same partition on the original FC (positive and negative weights net out in the compression);
  the notebook runs the code itself on test matrices and reports the variant on the original FC.
- rho_SC,FC: Pearson correlation of the upper triangles (k = 1) of SC counts and FC
  (determine_similarity).
"""

import io
import zipfile

import fsspec
import numpy as np
from scipy import stats
from scipy.sparse.csgraph import shortest_path

PROXY = "https://data-proxy.ebrains.eu/api/v1/public/datasets/"
KG_CONNECTOMES = "2a52e7c3-9aad-49db-bb71-4ed0208ae7cb"  # EBRAINS:3PMM-FPW v1.2
KG_BOLD = "164b7564-1730-4b51-9c98-308005b620dd"  # EBRAINS:F9DP-WCQ v1.0

# The 19 parcellations in the order of Table 1 (atlas index 1 to 19), as zip names in both datasets.
ATLASES = [
    "031-MIST", "056-MIST", "103-MIST", "167-MIST",
    "038-CraddockSCorr2Level", "056-CraddockSCorr2Level", "108-CraddockSCorr2Level",
    "160-CraddockSCorr2Level",
    "079-Shen2013", "156-Shen2013",
    "100-Schaefer17Networks", "200-Schaefer17Networks",
    "048-HarvardOxfordMaxProbThr0", "096-HarvardOxfordMaxProbThr0",
    "070-DesikanKilliany", "086-EconomoKoskinas", "092-AALV2", "150-Destrieux", "210-Brainnetome",
]
SESSIONS = ["REST1-LR", "REST1-RL", "REST2-LR", "REST2-RL"]

# The 14 per-subject measures of build_paper_dataset (DatasetBuilders.py), after 1/N.
MEASURES = [
    "SC degree shape", "SC degree scale", "SC modularity", "SC clustering",
    "PL closeness shape", "PL closeness scale", "PL efficiency", "PL char. path length",
    "FC degree shape", "FC degree scale", "FC modularity", "FC clustering", "FC char. path length",
    "rho SC,FC",
]


def file_url(kg_id, name):
    return PROXY + kg_id + "/" + name


def list_files(kg_id):
    """The data proxy's listing of a dataset version (name and bytes of each object)."""
    import json

    with fsspec.open(PROXY + kg_id + "?limit=500", "rb") as f:
        return [(o["name"], o.get("bytes")) for o in json.load(f)["objects"]]


def read_zip(kg_id, atlas, tries=6):
    """Read a whole zip into memory and return a ZipFile on the bytes. The data proxy now and then
    answers a request for an existing file with an error, so a failed read is retried, waiting 15, 30,
    60, ... seconds."""
    import time

    for k in range(tries):
        try:
            with fsspec.open(file_url(kg_id, atlas + ".zip"), "rb", block_size=2**24) as f:
                data = f.read()
            return zipfile.ZipFile(io.BytesIO(data))
        except Exception as e:  # network errors of any kind
            if k == tries - 1:
                raise
            print(f"read of {atlas}.zip failed ({type(e).__name__}); retrying")
            time.sleep(15 * 2**k)


def parse_matrix(raw):
    """A whitespace separated text matrix (square or T x N) as a float array."""
    lines = raw.split(b"\n")
    lines = [ln for ln in lines if ln.strip()]
    ncol = len(lines[0].split())
    vals = np.array(b" ".join(lines).split(), dtype=float)
    return vals.reshape(-1, ncol)


def subjects_in(z, prefix):
    names = {n.split("/")[2] for n in z.namelist() if n.startswith(prefix) and n.count("/") >= 3}
    return sorted(n for n in names if n)


def load_connectomes(z, atlas):
    """SC counts, PL and the four session FCs of every subject, as arrays (S, N, N) and (S, 4, N, N)."""
    sbj = subjects_in(z, atlas + "/1StructuralConnectivity/")
    sc = np.stack([parse_matrix(z.read(f"{atlas}/1StructuralConnectivity/{s}/Counts.csv")) for s in sbj])
    pl = np.stack([parse_matrix(z.read(f"{atlas}/1StructuralConnectivity/{s}/Lengths.csv")) for s in sbj])
    fc = np.stack([
        np.stack([parse_matrix(z.read(f"{atlas}/2FunctionalConnectivity/{s}/EmpCorrFC_{ses}.csv"))
                  for ses in SESSIONS])
        for s in sbj
    ])
    return sbj, sc, pl, fc


def zero_diag(A):
    A = np.array(A, dtype=float)
    np.fill_diagonal(A, 0.0)
    return A


# ---------------------------------------------------------------- graph measures (paper's code)


def fc_weights(FC):
    """arctanh of the positive FC elements (the code's np.arctanh(np.abs(mat * (mat > 0))))."""
    return np.arctanh(np.abs(FC * (FC > 0)))


def gamma_fit(values):
    """Shape and scale of scipy's gamma fit with loc fixed at 0 (degree_gamma_fit)."""
    k, _, theta = stats.gamma.fit(values, floc=0)
    return k, theta


def degrees(A):
    return A.sum(axis=-1)


def shortest_paths(L):
    """Weighted shortest path lengths with L as edge lengths; zero or infinite entries are no edge.
    Returns an N x N array with NaN on the diagonal and for unreachable pairs."""
    W = np.where(np.isfinite(L), L, 0.0)
    D = shortest_path(W, method="D", directed=False)
    D[~np.isfinite(D)] = np.nan
    np.fill_diagonal(D, np.nan)
    return D


def path_measures(L):
    """Closeness centralities (finite ones), characteristic path length and global efficiency."""
    D = shortest_paths(L)
    with np.errstate(invalid="ignore", divide="ignore"):
        cc = 1.0 / np.nanmean(D, axis=1)
    cc = cc[np.isfinite(cc)]
    return cc, np.nanmean(D), np.nanmean(1.0 / D)


def closeness_nx(L):
    """Variant, not the code's: networkx.closeness_centrality(G, distance='weight') (Wasserman-Faust
    form), 1 / mean over reachable nodes scaled by (n_r - 1) / (n - 1), 0 for isolated nodes. Returns
    the closeness of every node and the number of isolated nodes."""
    D = shortest_paths(L)
    n = D.shape[0]
    reach = np.isfinite(D).sum(axis=1)
    s = np.nansum(D, axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        cc = np.where(reach > 0, reach / s * reach / (n - 1), 0.0)
    return cc, int((reach == 0).sum())


def clustering(A):
    """networkx.average_clustering(G, weight='weight') for a symmetric matrix with zero diagonal."""
    m = A.max()
    if m <= 0:
        return 0.0
    W = np.cbrt(A / m)
    tri = np.einsum("ij,jk,ki->i", W, W, W)
    d = (A != 0).sum(axis=1)
    with np.errstate(invalid="ignore", divide="ignore"):
        c = np.where(d > 1, tri / (d * (d - 1.0)), 0.0)
    return float(c.mean())


def _optimize_modularity(A):
    """One level of the code's optimize_modularity, starting from singletons. Returns Q and labels."""
    n = A.shape[0]
    Ap = A * (A > 0)
    An = -A * (A < 0)
    nup, nun = Ap.sum(), An.sum()
    wneg = nun / (nup + nun)
    sp, sn = Ap.sum(axis=1), An.sum(axis=1)
    coms = np.arange(n)
    idx = np.arange(n)
    while True:
        old = coms.copy()
        for i in range(n):
            others = idx != i
            c_o = coms[others]
            present = np.unique(coms)
            dq = np.zeros(n)
            if nup > 0:
                kin = np.bincount(c_o, weights=Ap[others, i], minlength=n)
                tot = np.bincount(c_o, weights=sp[others], minlength=n)
                dq += 2 * kin / nup - 2 * tot * sp[i] / nup**2
            if nun > 0:
                kin = np.bincount(c_o, weights=An[others, i], minlength=n)
                tot = np.bincount(c_o, weights=sn[others], minlength=n)
                dq -= (2 * kin / nun - 2 * tot * sn[i] / nun**2) * wneg
            dqp = dq[present] - dq[coms[i]]
            coms[i] = present[np.argmax(dqp)]
        if (coms == old).all():
            break
    _, lab = np.unique(coms, return_inverse=True)
    return lab


def signed_modularity(A, lab):
    """Rubinov & Sporns (2011) Q* (the code's Q_star_calc)."""
    H = np.eye(lab.max() + 1)[lab]

    def q(B):
        nu = B.sum()
        if nu == 0:
            return 0.0, 0.0
        s = B.sum(axis=1)
        hs = H.T @ s
        return (np.trace(H.T @ B @ H) - hs @ hs / nu) / nu, nu

    qp, nup = q(A * (A > 0))
    qn, nun = q(-A * (A < 0))
    return qp - qn * nun / (nup + nun)


def modularity(A):
    """The code's modified_louvain: repeated optimize_modularity on the compressed matrix until the
    partition no longer changes. Returns Q* and the node labels."""
    n = A.shape[0]
    coms = np.arange(n)
    while True:
        C = coms.max() + 1
        H = np.eye(C)[coms]
        Ac = H.T @ A @ H
        lab = _optimize_modularity(Ac)
        new = lab[coms]
        if (new == coms).all():
            return signed_modularity(Ac, lab), coms
        coms = new


def rho_sc_fc(sc, fc):
    iu = np.triu_indices(sc.shape[0], k=1)
    return np.corrcoef(sc[iu], fc[iu])[0, 1]


def subject_measures(sc, pl, fcs):
    """All measures of one subject: SC and PL measures, the four session FC measures, rho per
    session, and the raw distributions (SC degrees, PL closeness, FC degrees) for the data sheet."""
    sc, pl = zero_diag(sc), zero_diag(pl)
    out = {}
    d = degrees(sc)
    k, th = gamma_fit(d[d != 0])
    out["SC degree shape"], out["SC degree scale"] = k, th
    out["SC modularity"] = modularity(sc)[0]
    out["SC clustering"] = clustering(sc)
    cc, cpl, ge = path_measures(pl)
    k, th = gamma_fit(cc)
    out["PL closeness shape"], out["PL closeness scale"] = k, th
    out["PL efficiency"], out["PL char. path length"] = ge, cpl
    # Variant (verifier round 1): NetworkX closeness, gamma fitted on its nonzero values.
    cnx, n_iso = closeness_nx(pl)
    k, th = gamma_fit(cnx[cnx > 0])
    out["_pl_closeness_nx_shape"], out["_pl_closeness_nx_scale"] = k, th
    out["_pl_isolated"] = n_iso
    ses = {m: [] for m in MEASURES[8:]}
    fc_mod_orig = []
    fc_deg = []
    for FC in fcs:
        FC = zero_diag(FC)
        W = fc_weights(FC)
        d = degrees(W)
        fc_deg.append(d)
        k, th = gamma_fit(d[d != 0])
        ses["FC degree shape"].append(k)
        ses["FC degree scale"].append(th)
        q, labs = modularity(FC)
        ses["FC modularity"].append(q)
        # Variant (verifier round 1): Q* of the final partition on the original FC, not the compressed one.
        fc_mod_orig.append(signed_modularity(FC, labs))
        ses["FC clustering"].append(clustering(W))
        with np.errstate(divide="ignore"):
            _, cpl_fc, _ = path_measures(1.0 / W)
        ses["FC char. path length"].append(cpl_fc)
        ses["rho SC,FC"].append(rho_sc_fc(sc, FC))
    for m, v in ses.items():
        out[m] = np.array(v)
    out["_sc_degrees"] = degrees(sc)
    out["_pl_closeness"] = cc
    out["_fc_degrees"] = np.concatenate(fc_deg)
    out["_fc_modularity_orig"] = np.array(fc_mod_orig)
    return out


def _work(args):
    return subject_measures(*args)


def atlas_measures(sc, pl, fc, workers=3):
    """Measures of every subject of one atlas, in parallel over subjects."""
    from concurrent.futures import ProcessPoolExecutor

    jobs = [(sc[s], pl[s], fc[s]) for s in range(sc.shape[0])]
    if workers > 1:
        with ProcessPoolExecutor(workers) as ex:
            res = list(ex.map(_work, jobs, chunksize=4))
    else:
        res = [_work(j) for j in jobs]
    return res


# ---------------------------------------------------------------- group level (paper's figure code)


def subject_session_matrix(res, n_parcels):
    """The 800 x 15 matrix of build_paper_dataset for one atlas: 1/N, the 8 SC and PL measures
    repeated over the four sessions, the 5 FC measures and rho per session (subject-major)."""
    rows = []
    for r in res:
        for j in range(4):
            row = [1.0 / n_parcels] + [r[m] for m in MEASURES[:8]] + [r[m][j] for m in MEASURES[8:]]
            rows.append(row)
    return np.array(rows)


def bonferroni_r(n_vars=17, n_obs=19, alpha=0.05):
    """Correlation bound of maxima_measure_correlations: two-sided alpha Bonferroni corrected over
    the n_vars (n_vars - 1) / 2 pairs, n_obs - 2 degrees of freedom."""
    n_tests = n_vars * (n_vars - 1) // 2
    df = n_obs - 2
    t = stats.t.ppf(alpha / 2 / n_tests, df)
    return abs(t / np.sqrt(t**2 + df)), n_tests


def r2_line(x, y):
    """R2 of a least squares line, as the squared Pearson correlation."""
    return np.corrcoef(x, y)[0, 1] ** 2


def granularity_residuals(N, y):
    """y minus the least squares fit a/N + b (np.polyfit on 1/N, as regress_granularities)."""
    c = np.polyfit(1.0 / N, y, 1)
    return y - (c[0] / N + c[1])


def pca(X):
    """between_atlas_correlations: z-score columns with the population SD, SVD; returns the
    fraction of variance per component, the scores (U S) and the loadings (rows of V^T)."""
    Z = (X - X.mean(axis=0)) / X.std(axis=0)
    U, s, Vt = np.linalg.svd(Z)
    S = np.zeros(Z.shape)
    np.fill_diagonal(S, s)
    return s**2 / (s**2).sum(), U @ S, Vt
