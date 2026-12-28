"""Loading and measures for Perrenoud et al. (2022), Dryad 37pvmcvp1, version 184668.

Where each parameter comes from: "criterion" is the claim's criterion in claims/perrenoud-2022.yaml, which cites the
paper's Methods and its Matlab code (Zenodo 10.5281/zenodo.6723946, Script1 to Script6 and Utilities.zip).

- Parameters, their order and the z-scores (`load_matrix`, `zscore`): criterion (header of the claims file; Script1
  loads columns 1 to 22 and 24 to 25, leaving VIP out; Matlab `zscore`, sample SD, a constant column gives zeros).
- Ward tree, Thorndike count, size order, k-means from the Ward centroids (`thorndike`, `ward_labels`, `kmeans`,
  `cluster_cells`): criterion (Script1, ClusterDist, SortClusterBySize). `kmeans` runs the batch phase only, Matlab's
  default and the claims file's detail K; `online=True` adds the online phase, a variant.
- Silhouettes (`silhouette`): criterion, squared Euclidean distance, the default of Matlab's `silhouette`, which
  Script1 and Script2 call without naming a distance. `squared=False` is Euclidean distance, a variant.
- Tests (`association`, `pca_perm_test`, `pc1_angle_test`, `mahalanobis_test`, `cc_projection`): criterion
  (AssociationTest, PCAPermTest, PCAAngleTest, CentroidMahalDistTest, CCAxeProjection).
- Seeds: zlib.crc32 of "<paper key>/<claim id>" plus 0, 1000, 2000, 3000 and 4000 (docs/protocol.md, Author, step 3);
  the seeds of the Matlab code (1984 and 1949) do not carry over to another generator.
- Added after verification round 1, all checks beside the claims' own tests: `workbook_blocks` (the workbook's own sums, means
  and percentages), `scramble_blocks` (many runs of Script1's scrambling), `relabel_test` and `split_calibration` (how
  Script6's two resampling tests behave when there is no difference). Their draw counts are standard choices.
- Histology (`load_histology`): bins 0 to 31 run from the outer blade (cg sup) through the outer and inner hilus to the
  inner blade (cg inf), the order of the Fig 1 legend; the depth rows of each table run the same way, because the
  workbook's own "sub CG" cells name rows 6-7 of the blade above and 0-1 of the blade below.
"""
import hashlib
import re
import zlib
from pathlib import Path

import numpy as np
import openpyxl
import pandas as pd
from scipy.cluster.hierarchy import cut_tree, linkage
from scipy.spatial.distance import cdist
from scipy.stats import norm

PAPER = "perrenoud-2022"
DATASET, VERSION = "37pvmcvp1", "184668"
# Dryad files are staged here before a run (docs/archives/dryad.md); they are read in place.
FOLDER = Path("/") / "tmp" / "dryad" / DATASET / VERSION
SHA256 = {
    "CellCounts_Histology.xlsx": "5b56efbfd16b913de30d359a2b469a2b26eba995856b7dbe55ad334c067f0b48",
    "Input_Matrix_Cortex300.xlsx": "be2ccf6e9a5c235d5803720bfd427742e734688317b08c39e033667eb2b7686b",
    "Input_Matrix_Hilus.xlsx": "8ced726d7049e0bf4f7ecaa4f4855883007b0f9805110a1328e13596278c5852",
    "README.txt": "8721c87a432fb44e31aafb177aa780e59bfae38f46b1bc88eeda3345fdf051af",
}
EPHYS = ["RMP", "Rm", "tau_m", "Cm", "Sag", "Delay", "Asat", "tau_sat", "Csat", "msat", "A1", "D1", "AHP", "tAHP",
         "AmpRed", "DurInc"]
MOLECULAR = ["VGluT1", "GAD", "NOS1", "PV", "CR", "NPY", "SOM", "CCK"]
PARAMETERS = EPHYS + MOLECULAR  # the 24 parameters, in the code's order (loaded columns 1 to 24)
FILE_COLUMNS = EPHYS + ["VGluT1", "GAD", "NOS1", "PV", "CR", "NPY", "VIP", "SOM", "CCK"]
# The significant set hard-coded in Script2: loaded columns 1 to 6, 11, 13, 15, 16, and 17, 21, 22, 23.
CODE_SIGNIFICANT = [PARAMETERS[i - 1] for i in (1, 2, 3, 4, 5, 6, 11, 13, 15, 16, 17, 21, 22, 23)]


def seeds(claim):
    base = zlib.crc32(f"{PAPER}/{claim}".encode())
    return [base + k for k in (0, 1000, 2000, 3000, 4000)]


# --- loading ------------------------------------------------------------------

def check_files():
    """Whether each file has the SHA-256 that Dryad's file list gives for the pinned version."""
    return {n: hashlib.sha256((FOLDER / n).read_bytes()).hexdigest() == d for n, d in SHA256.items()}


def workbook(name):
    return openpyxl.load_workbook(FOLDER / name, data_only=True)


def load_matrix(which):
    """The cell by parameter table ("Hilus" or "Cortex300"), and the column labels as the file writes them."""
    sheet = workbook(f"Input_Matrix_{which}.xlsx").worksheets[0]
    rows = list(sheet.iter_rows(max_col=1 + len(FILE_COLUMNS), values_only=True))
    table = pd.DataFrame([r[1:] for r in rows[1:]], columns=FILE_COLUMNS, index=[r[0] for r in rows[1:]])
    return table.apply(pd.to_numeric, errors="coerce"), list(rows[0][1:])


FIRST_BIN = {"cg sup": 0, "hilus sup": 8, "hilus inf": 16, "cg inf": 24}
MARKERS = ["NeuN", "CR", "PV", "SOM", "NPY", "NOS1", "VIP"]


def _columns(marker, counts):
    pair = ["hilus inf", "hilus sup"]
    four = ["cg inf", "cg sup"] + pair
    if counts and marker in ("CR", "NeuN"):
        keys = [("GFP", r) for r in pair] + [("marker", r) for r in pair]
    elif marker == "CR":  # density sheet: all CR cells, then CR cells with GFP
        keys = [("GFP", r) for r in four] + [("all CR", r) for r in pair] + [("marker", r) for r in pair]
    else:
        keys = [("GFP", r) for r in four] + [("marker", r) for r in four]
    return {2 + i: k for i, k in enumerate(keys)}


def load_histology():
    """Every per-slice table of the workbook, one row per bin. `sheet` is "count" (the "X %" sheets) or "density"
    (cells/mm2). `used` is False for the tables below the summaries: further slices, not in the workbook's own sums."""
    book, out = workbook("CellCounts_Histology.xlsx"), []
    for marker in MARKERS:
        for counts in (True, False):
            rows = [list(r) + [None] * 12 for r in book[f"{marker} %" if counts else marker].iter_rows(values_only=True)]
            tables = [i for i, r in enumerate(rows) if isinstance(r[0], str) and re.match(r"br\d", r[0])]
            seen = set()
            if counts:
                counted = {re.match(r"(br\d+)_([cmr])", rows[i][0]).groups() for i in tables}
            for i in tables:
                label = rows[i][0].strip()
                mouse, position = re.match(r"(br\d+)_([cmr])", label).groups()
                start = next(j for j in range(i + 1, i + 4) if rows[j][1] == 0)
                for depth in range(8):
                    assert rows[start + depth][1] == depth
                    for column, (kind, region) in _columns(marker, counts).items():
                        out.append((marker, "count" if counts else "density", i + 1, label, mouse, position,
                                    (mouse, position) in counted - seen, kind, region, FIRST_BIN[region] + depth,
                                    rows[start + depth][column]))
                seen.add((mouse, position))
    table = pd.DataFrame(out, columns="marker sheet row label mouse position used kind region bin value".split())
    table["value"] = pd.to_numeric(table.value)
    table["layer"] = np.where(table.region.str.startswith("cg"), "GCL", "hilus")
    return table


def workbook_blocks(table):
    """The workbook's own summary blocks beside the parsed tables as deposited: "sum c/m/r" on the "X %" sheets and
    "mean c/m/r" on the density sheets, one row per cell of a block (`aside` marks the GCL NeuN densities, which no
    claim uses and the workbook sets to 0); and its own percentages."""
    book, used, cells, percents = workbook("CellCounts_Histology.xlsx"), table[table.used], [], []
    for marker in MARKERS:
        for sheet, name, word, how in (("count", f"{marker} %", "sum", "sum"), ("density", marker, "mean", "mean")):
            rows = [list(r) + [None] * 12 for r in book[name].iter_rows(values_only=True)]
            for position in "cmr":
                i, j = next((i, j) for i, r in enumerate(rows) for j, v in enumerate(r) if v == f"{word} {position}")
                start = next(k for k in range(i, i + 5) if all(isinstance(v, (int, float)) for v in rows[k][j + 1:j + 3]))
                x = used[(used.marker == marker) & (used.sheet == sheet) & (used.position == position)]
                parsed = x.groupby(["kind", "region", "bin"]).value.agg(how)
                for column, (kind, region) in _columns(marker, sheet == "count").items():
                    aside = (marker, sheet, kind, region[:2]) == ("NeuN", "density", "marker", "cg")
                    for depth in range(8):
                        cells.append((marker, sheet, position, kind, region, depth, rows[start + depth][j + column],
                                      parsed[kind, region, FIRST_BIN[region] + depth], aside))
            if sheet == "count":
                for r in rows[:8]:
                    k = next((k for k, v in enumerate(r) if v == "total" and k > 10), None)
                    if k is not None:
                        percents.append((marker, *[v for v in r[k + 1:k + 4] if isinstance(v, (int, float))]))
    cells = pd.DataFrame(cells, columns="marker sheet position kind region depth workbook parsed aside".split())
    return cells.assign(workbook=pd.to_numeric(cells.workbook)), percents


# --- clustering ---------------------------------------------------------------

def zscore(x, mean=None, sd=None):
    x = np.asarray(x, float)
    mean = x.mean(0) if mean is None else mean
    sd = x.std(0, ddof=1) if sd is None else sd
    return np.divide(x - mean, sd, out=np.zeros_like(x), where=sd > 1e-12)


def thorndike(tree, kmax=10):
    """ClusterDist: for k = 2 to kmax, the shorter branch below the (k-1)th highest node."""
    n = len(tree) + 1
    height = lambda node: tree[int(node) - n, 2] if node >= n else 0.0
    return pd.Series({k: tree[-(k - 1), 2] - max(height(tree[-(k - 1), 0]), height(tree[-(k - 1), 1]))
                      for k in range(2, kmax + 1)})


def ward_labels(tree, k, by_size=True):
    raw = cut_tree(tree, k)[:, 0]
    if by_size:
        order = np.argsort(np.bincount(raw), kind="stable")
        raw = np.argsort(order)[raw]
    return raw + 1


def kmeans(z, start, online=False, batches=100):
    """Matlab's kmeans on squared Euclidean distance from given centroids: a batch phase, then (with `online`) single
    moves that each lower the summed distance, taken in turn. Labels from 1."""
    centres, k = np.array(start, float), len(start)
    labels = None
    for _ in range(batches):
        d = cdist(z, centres, "sqeuclidean")
        new = d.argmin(1)
        if labels is not None:  # a tie leaves the cell where it is
            stay = d[np.arange(len(z)), labels] <= d.min(1)
            new[stay] = labels[stay]
        if labels is not None and (new == labels).all():
            break
        labels = new
        centres = np.array([z[labels == j].mean(0) if (labels == j).any() else centres[j] for j in range(k)])
    if online:
        last, n = -1, len(z)
        for _ in range(100 * n):
            size = np.bincount(labels, minlength=k)
            cost = cdist(z, centres, "sqeuclidean") * (size / (size + 1))
            own = labels, np.arange(n)
            s = size[labels]
            now = ((z - centres[labels]) ** 2).sum(1) * np.divide(s, s - 1, out=np.zeros(n), where=s > 1)
            cost[np.arange(n), labels] = now
            movers = np.flatnonzero(cost.min(1) < now - 1e-12)
            if not len(movers):
                break
            i = movers[np.argmin((movers - last - 1) % n)]
            labels[i], last = cost[i].argmin(), i
            centres = np.array([z[labels == j].mean(0) for j in range(k)])
    return labels + 1


def silhouette(z, labels, squared=True):
    d = cdist(z, z, "sqeuclidean" if squared else "euclidean")
    groups = np.unique(labels)
    member = (labels[:, None] == groups[None]).astype(float)
    size, total = member.sum(0), d @ member
    own = member.astype(bool)
    n_own = size[own.argmax(1)]
    a = np.divide(total[own], n_own - 1, out=np.zeros(len(z)), where=n_own > 1)
    b = np.where(own, np.inf, total / size).min(1)
    s = (b - a) / np.maximum(a, b)
    s[n_own == 1] = 1.0  # as Matlab: a cell alone in its cluster has silhouette 1
    return s


def cluster_cells(z, k=None, online=False, by_size=True):
    """Ward, the Thorndike count unless k is given, k-means from the Ward centroids."""
    tree = linkage(z, "ward")
    curve = thorndike(tree)
    k = int(curve.idxmax()) if k is None else k
    ward = ward_labels(tree, k, by_size)
    start = np.array([z[ward == j].mean(0) for j in range(1, k + 1)])
    return dict(tree=tree, curve=curve, k=k, ward=ward, start=start, labels=kmeans(z, start, online))


# --- tests --------------------------------------------------------------------

def association(marks):
    """AssociationTest: p of the difference in the rate of each column between cells with and without each row marker."""
    out = pd.DataFrame(np.nan, index=marks.columns, columns=marks.columns)
    for a in marks:
        with_a, without = marks[marks[a] == 1], marks[marks[a] == 0]
        if len(with_a) and len(without):
            p = marks.mean()
            se = np.sqrt(p * (1 - p) * (1 / len(with_a) + 1 / len(without)))
            for b in marks:
                if b != a and se[b] > 0:
                    out.loc[a, b] = 2 * norm.sf(abs(with_a[b].mean() - without[b].mean()) / se[b])
    return out


def explained(z):
    """PCA percent explained, over the min(n - 1, p) components that Matlab's pca returns."""
    s = np.linalg.svd(z - z.mean(0), compute_uv=False)[: min(len(z) - 1, z.shape[1])] ** 2
    return 100 * s / s.sum()


TIE = 1e-9  # permuted values within this fraction of the observed one are the same value, apart by rounding only


def pca_perm_test(x, seed, draws=10000):
    """PCAPermTest: the variance of the percents explained, against each column permuted on its own. p is the fraction of
    permuted values above the observed (criterion; `>` in the code). With few cells and yes-or-no markers many permutations
    give the observed value itself; compared without a tolerance, rounding decides which of these ties count."""
    rng, z = np.random.default_rng(seed), zscore(x)
    keep = min(len(z) - 1, z.shape[1])
    null = np.empty(draws)
    for start in range(0, draws, 1000):
        m = min(1000, draws - start)
        block = rng.permuted(np.broadcast_to(z, (m, *z.shape)), axis=1)
        s = np.linalg.svd(block, compute_uv=False)[:, :keep] ** 2
        null[start:start + m] = (100 * s / s.sum(1, keepdims=True)).var(1, ddof=1)
    observed = explained(z).var(ddof=1)
    return observed, null, float((null > observed + TIE * observed).mean())


def pca(z):
    """Coefficients (columns) and fraction explained."""
    _, s, vt = np.linalg.svd(z - z.mean(0), full_matrices=False)
    return vt.T, s ** 2 / (s ** 2).sum()


def to_reference(reference, test):
    reference, test = np.asarray(reference, float), np.asarray(test, float)
    mean, sd = reference.mean(0), reference.std(0, ddof=1)
    return zscore(reference), zscore(test, mean, sd)


def pc1_angle_test(reference, test, seed, draws=10000):
    """PCAAngleTest: |cosine| of the two first components, against subsamples of the reference."""
    rng = np.random.default_rng(seed)
    zr, zt = to_reference(reference, test)
    axis = pca(zr)[0][:, 0]
    observed = abs(axis @ pca(zt)[0][:, 0])
    null = np.empty(draws)
    for start in range(0, draws, 1000):
        m = min(1000, draws - start)
        pick = np.array([rng.choice(len(zr), len(zt), replace=False) for _ in range(m)])
        block = zr[pick]
        block = block - block.mean(1, keepdims=True)
        first = np.linalg.eigh(block.transpose(0, 2, 1) @ block)[1][:, :, -1]
        null[start:start + m] = np.abs(first @ axis)
    return observed, null, float((null < observed).mean())


def mahalanobis_test(reference, test, seed, draws=10000):
    """CentroidMahalDistTest: distance of the test centroid from the reference centroid, in the reference covariance,
    against the centroids of as many reference cells drawn without replacement."""
    rng = np.random.default_rng(seed)
    zr, zt = to_reference(reference, test)
    inverse = np.linalg.inv(np.cov(zr, rowvar=False))
    distance = lambda c: np.sqrt(np.einsum("...i,ij,...j", c, inverse, c))
    null = distance(np.array([zr[rng.choice(len(zr), len(zt), replace=False)].mean(0) for _ in range(draws)]))
    observed = float(distance(zt.mean(0)))
    return observed, null, float((null > observed).mean())


def relabel_test(reference, test, statistic, seed, draws=2000):
    """A check, not in the paper: the statistic ("distance" or "cosine") when the labels cortex and hilus are dealt out at
    random over the pooled cells, group sizes kept, so that observed and null values are computed the same way.
    p = (1 + draws at least as extreme) / (1 + draws): large for the distance, small for the cosine."""
    rng, x, n = np.random.default_rng(seed), np.vstack([np.asarray(reference, float), np.asarray(test, float)]), len(reference)

    def value(order):
        zr, zt = to_reference(x[order[:n]], x[order[n:]])
        if statistic == "cosine":
            return abs(pca(zr)[0][:, 0] @ pca(zt)[0][:, 0])
        c = zt.mean(0)
        return np.sqrt(c @ np.linalg.pinv(np.cov(zr, rowvar=False)) @ c)

    observed = float(value(np.arange(len(x))))
    null = np.array([value(rng.permutation(len(x))) for _ in range(draws)])
    extreme = (null >= observed).sum() if statistic == "distance" else (null <= observed).sum()
    return observed, null, float((1 + extreme) / (1 + draws))


def split_calibration(reference, size, test, seed, splits=200, draws=300):
    """A check, not in the paper: p-values of `test` (`mahalanobis_test` or `pc1_angle_test`) when `size` cells of the
    reference itself play the hilar sample and the rest stay the reference. An exact test gives p < 0.05 in 5%.
    With 300 draws the smallest p above 0 is 0.0033, so p = 0 means only that no null value lies beyond the observed one."""
    rng, out = np.random.default_rng(seed), []
    for _ in range(splits):
        i = rng.permutation(len(reference))
        rest, taken = reference.iloc[i[size:]], reference.iloc[i[:size]]
        if (rest.std() > 0).all():
            out.append(test(rest, taken, int(rng.integers(2 ** 32)), draws)[2])
    return np.array(out)


def cc_projection(reference, test):
    """CCAxeProjection: both samples on the axis joining their centroids, scaled to put the centroids at 0 and 1."""
    zr, zt = to_reference(reference, test)
    axis = zt.mean(0)
    return zr @ axis / (axis @ axis), zt @ axis / (axis @ axis)


# --- histology: fractions and copied tables -------------------------------------

# Tables that repeat another slice's table (shown in the notebook's `finding-copied-slices` cell), as (marker, label).
# Each slice is counted once. The table left out is the one whose counts and densities do not give a smooth series of
# bin areas; for VIP the two tables are identical in both sheets, and the later one is left out.
COPIES = [("VIP", "br3_c"), ("NeuN", "br9_c"), ("SOM", "br9_c"), ("CR", "br2_c")]
# Count table whose GFP and marker columns are exchanged (the notebook's `finding-swapped-columns` cell).
SWAPPED = ("PV", "br7_r")


def swap_back(x):
    """The rows of a count table with GFP and marker exchanged."""
    return x.assign(kind=x.kind.map({"GFP": "marker", "marker": "GFP"}))


def slices(table, marker, sheet, deposited=False):
    """The slices used for one marker: without the copied tables and with the swapped table put right, or, with
    `deposited`, as the workbook has them."""
    x = table[(table.marker == marker) & (table.sheet == sheet) & table.used & table.value.notna()]
    if not deposited:
        x = x[~x.label.isin([label for m, label in COPIES if m == marker])]
        if sheet == "count" and marker == SWAPPED[0]:
            wrong = x.label == SWAPPED[1]
            x = pd.concat([x[~wrong], swap_back(x[wrong])])
    return x


def ratio(x, by=None, top="marker", bottom="GFP"):
    """Sum of one kind of cell over the sum of another, for all rows or per group."""
    keys = ["kind"] if by is None else [by, "kind"]
    s = x.groupby(keys).value.sum()
    return s[top] / s[bottom] if by is None else (s.xs(top, level="kind") / s.xs(bottom, level="kind"))


def fractions(table, marker, layer=None, deposited=False, top="marker", bottom="GFP"):
    """Percent under the claims' pooling readings: (a) pooled counts, (b) mean over mice, (c) ratio of summed
    densities; and the workbook's own (d), the mean over the three slice positions of the pooled count ratio."""
    x, d = slices(table, marker, "count", deposited), slices(table, marker, "density", deposited)
    if layer:
        x, d = x[x.layer == layer], d[d.layer == layer]
    return pd.Series({"a pooled": ratio(x, None, top, bottom), "b mice": ratio(x, "mouse", top, bottom).mean(),
                      "c densities": ratio(d, None, top, bottom),
                      "d positions (workbook)": ratio(x, "position", top, bottom).mean()}) * 100


def profile(table, marker, kind, deposited=False):
    """Mean density per bin over mice and slices (cells/mm2)."""
    d = slices(table, marker, "density", deposited)
    return d[d.kind == kind].groupby("bin").value.mean()


def scramble(z, start, observed, seed, online=False, draws=1000):
    """Script1's scrambling: for each parameter, the 95th percentile of the mean silhouette over `draws` permutations
    of that parameter, less the observed one (negative is significant), for squared Euclidean and Euclidean distances."""
    rng, out = np.random.default_rng(seed), np.empty((z.shape[1], 2))
    for p in range(z.shape[1]):
        values = np.empty((draws, 2))
        for i in range(draws):
            x = z.copy()
            x[:, p] = rng.permutation(x[:, p])
            labels = kmeans(x, start, online)
            values[i] = [silhouette(x, labels, sq).mean() for sq in (True, False)]
        out[p] = np.quantile(values, 0.95, axis=0) - observed
    out[np.abs(out) < 1e-12] = 0.0
    return out


def scramble_blocks(z, start, observed, column, seed, blocks, draws=1000):
    """`blocks` separate runs of Script1's scrambling of one parameter (batch phase, squared Euclidean silhouettes): the 95th
    percentile less the observed mean silhouette in each run, and over all draws together."""
    rng, values = np.random.default_rng(seed), np.empty(blocks * draws)
    for i in range(len(values)):
        x = z.copy()
        x[:, column] = rng.permutation(x[:, column])
        values[i] = silhouette(x, kmeans(x, start)).mean()
    return np.quantile(values.reshape(blocks, draws), 0.95, axis=1) - observed, float(np.quantile(values, 0.95) - observed)
