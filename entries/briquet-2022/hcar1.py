"""Loading and measures for Zenodo record 6372562 (Briquet et al. 2022, HCAR1).

The files are streamed from the record, whose id pins the version, and each is checked against the
MD5 the archive gives. M1 to M8 and O1 to O11 are the methods and open details listed in the header
of claims/briquet-2022.yaml, which cites the paper for each.

Where the parameters come from
- One sample t test against 100, paired t test, alpha 0.05: M1, M2, M4, M5 (Methods, Experimental
  design; figure legends).
- K-S test: M3 (legends). What it is run on is open (O1); `ks_readings` runs each reading.
- One-way ANOVA: M8. Its form is open (O3); `anova_readings` runs each reading. The post hoc test is
  open (O4); `posthoc` runs each one named there.
- qRT-PCR: `rel_quantity` is the deposited worksheets' own formula, 2^-Cq per gene, HCAR1 divided by
  GAPDH, times 10,000. `rel_quantity_m7` rescales to the lowest Cq of each gene first (Methods,
  qRT-PCR), with the efficiency of 1 that the worksheets use.
- Image regions, smoothing and thresholds: chosen by eye here, only to put numbers beside the
  inspection of the images (O11). They are not the paper's and decide nothing alone.
"""
import hashlib
import io
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

import fsspec
import numpy as np
import openpyxl
import requests
import tifffile
from scipy import ndimage, stats

RECORD = "6372562"  # zenodo:6372562/6372562, doi 10.5281/zenodo.6372562
API = f"https://zenodo.org/api/records/{RECORD}"


def _retry(call, tries=20, wait=8):
    """Zenodo limits requests per minute (HTTP 429), so wait and ask again."""
    for i in range(tries):
        try:
            return call()
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(wait)


def listing():
    def get():
        r = requests.get(API, timeout=60)
        r.raise_for_status()
        return {f["key"]: f for f in r.json()["files"]}
    return _retry(get)


def load(files):
    """Every file of the record in memory, each checked against its MD5."""
    def one(key):
        def get():
            with fsspec.open(f"{API}/files/{quote(key)}/content", block_size=2**20) as f:
                return f.read()
        data = _retry(get)
        if "md5:" + hashlib.md5(data).hexdigest() != files[key]["checksum"]:
            raise ValueError(f"MD5 differs: {key}")
        return data
    with ThreadPoolExecutor(2) as pool:
        return dict(zip(files, pool.map(one, files)))


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


class Record:
    def __init__(self):
        self.files = listing()
        self.data = load(self.files)

    def key(self, prefix, ext=".xlsx"):
        keys = sorted(k for k in self.files if k.startswith(prefix) and k.endswith(ext))
        return keys[0]

    def rows(self, prefix):
        book = openpyxl.load_workbook(io.BytesIO(self.data[self.key(prefix)]), data_only=True)
        return [[c.value for c in r] for r in book.worksheets[0].iter_rows()]

    def columns(self, prefix):
        """The numeric columns of a table of values per cell, left to right."""
        cols = [[v for v in c if is_num(v)] for c in zip(*self.rows(prefix))]
        return [np.array(c, float) for c in cols if len(c) > 2]

    def csv_numbers(self, prefix):
        """All numbers of the CSV copy (semicolons; decimal points or commas)."""
        text = self.data[self.key(prefix, ".csv")].decode("utf-8", "replace")
        out = []
        for cell in text.replace("\r", "").replace("\n", ";").split(";"):
            try:
                out.append(float(cell.strip().replace(",", ".")))
            except ValueError:
                pass
        return np.array(out)

    def image(self, prefix):
        """An image of the dataset (the data of Figures 2 and 3, not a figure of results)."""
        with tifffile.TiffFile(io.BytesIO(self.data[self.key(prefix, ".tif")])) as t:
            return t.asarray()

    def curves(self, prefix):
        """Cumulative distributions: x (ms), baseline and 3Cl-HBA curves (points by cells)."""
        rows = self.rows(prefix)
        last = [i for i, r in enumerate(rows) if r[1] == 1 and r[2] == 2][-1]
        a = np.array([[0 if v is None else v for v in r] for r in rows[last + 1:]], float)
        m = (a.shape[1] - 1) // 2
        return a[:, 0], a[:, 1:m + 1], a[:, m + 1:]


# ---------------------------------------------------------------- statistics
def one_sample(v, mu=100.0):
    v = np.asarray(v, float)
    return dict(n=len(v), mean=v.mean(), sd=v.std(ddof=1), p=stats.ttest_1samp(v, mu).pvalue)


def paired(b, d):
    return dict(n=len(b), base=b.mean(), base_sd=b.std(ddof=1), drug=d.mean(), drug_sd=d.std(ddof=1),
                change_pct=100 * (d.mean() / b.mean() - 1), p=stats.ttest_rel(b, d).pvalue,
                p_wilcoxon=stats.wilcoxon(b, d).pvalue, shapiro_p=stats.shapiro(b - d).pvalue)


def event_count(curve, largest=3000):
    """Smallest n for which every value of a cumulative curve is a whole number of n-ths.

    A curve over n intervals has only values k/n, printed to 7 digits, so n (or a divisor of it) can
    be read back. The tolerance allows for that rounding."""
    for n in range(1, largest):
        if np.abs(curve * n - np.round(curve * n)).max() < n * 6e-7:
            return n
    raise ValueError("no count found")


def ks_readings(x, base, drug):
    """The K-S test under each reading of O1.

    (a) intervals of all cells pooled. The intervals are not deposited; their counts per 100 ms bin
        are rebuilt from the curves. D is taken at the bin edges, so it is a lower bound on the D of
        the raw intervals. P is the asymptotic one.
    (b1) the points of the curve averaged over cells; (b2) the points of every cell's curve pooled."""
    nb = np.array([event_count(c) for c in base.T])
    nd = np.array([event_count(c) for c in drug.T])
    pb, pd_ = base @ nb / nb.sum(), drug @ nd / nd.sum()
    d = np.abs(pb - pd_).max()
    en = np.sqrt(nb.sum() * nd.sum() / (nb.sum() + nd.sum()))
    b1 = stats.ks_2samp(base.mean(1), drug.mean(1))
    b2 = stats.ks_2samp(base.ravel(), drug.ravel(), method="asymp")
    return dict(counts=(nb, nd), pooled=(pb, pd_), D_a=d, p_a=stats.kstwobign.sf(d * en),
                median_base=np.interp(.5, pb, x), median_drug=np.interp(.5, pd_, x),
                D_b1=b1.statistic, p_b1=b1.pvalue, D_b2=b2.statistic, p_b2=b2.pvalue)


def _rm(x):
    n, k = x.shape
    g = x.mean()
    ss_c = n * ((x.mean(0) - g) ** 2).sum()
    ss_e = ((x - g) ** 2).sum() - ss_c - k * ((x.mean(1) - g) ** 2).sum()
    return ss_c / (k - 1), ss_e / ((n - 1) * (k - 1))


def anova_readings(x):
    """One-way ANOVA over the columns of x (cells by conditions), each reading of O3."""
    n, k = x.shape
    ms_c, ms_e = _rm(x)
    f = ms_c / ms_e
    h = np.eye(k) - 1 / k
    t = h @ np.cov(x.T) @ h
    eps = np.trace(t) ** 2 / ((k - 1) * (t ** 2).sum())
    o = stats.f_oneway(*x.T)
    return dict(F_rm=f, p_a=stats.f.sf(f, k - 1, (n - 1) * (k - 1)), gg_eps=eps,
                p_b_gg=stats.f.sf(f, eps * (k - 1), eps * (n - 1) * (k - 1)),
                F_ordinary=o.statistic, p_c_ordinary=o.pvalue)


def _dunnett2(t, df):
    """Two-sided Dunnett P for two comparisons with one control (correlation 0.5), by quadrature."""
    z = np.linspace(-8, 8, 1601)
    s = np.sqrt(stats.chi2.ppf((np.arange(2000) + .5) / 2000, df) / df)
    c = abs(t) * s[:, None] * np.sqrt(2)
    inside = (stats.norm.cdf(c - z) - stats.norm.cdf(-c - z)) ** 2 * stats.norm.pdf(z)
    return max(0.0, 1 - inside.sum(1).mean() * (z[1] - z[0]))


def posthoc(x, names=("baseline", "3Cl-HBA", "washout")):
    """Repeated measures post hoc P values with the pooled error, each test named in O4."""
    n, k = x.shape
    _, ms_e = _rm(x)
    df = (n - 1) * (k - 1)
    out = []
    for i, j in ((0, 1), (1, 2), (0, 2)):
        t = (x[:, i].mean() - x[:, j].mean()) / np.sqrt(2 * ms_e / n)
        out.append({"pair": f"{names[i]} vs {names[j]}",
                    "dunnett": _dunnett2(t, df) if 1 in (i, j) else np.nan,
                    "tukey": stats.studentized_range.sf(abs(t) * np.sqrt(2), k, df),
                    "bonferroni": min(1, 3 * 2 * stats.t.sf(abs(t), df))})
    return out


# ---------------------------------------------------------------- qRT-PCR
def rel_quantity(ref_cq, cq):
    return 1e4 * 2.0 ** (np.asarray(ref_cq) - np.asarray(cq))


def rel_quantity_m7(ref_cq, cq):
    ref_cq, cq = np.asarray(ref_cq), np.asarray(cq)
    return 2.0 ** (cq.min() - cq) / 2.0 ** (ref_cq.min() - ref_cq)


def cq_table(rec, prefix):
    """(sample, reference Cq, HCAR1 Cq, block) for each sample; a sheet may hold two blocks."""
    out = []
    for r in rec.rows(prefix):
        for c in range(len(r) - 3):
            if isinstance(r[c], str) and is_num(r[c + 1]) and is_num(r[c + 3]) and r[c + 1] > 5:
                out.append((r[c].strip(), r[c + 1], r[c + 3], 1 if c < 6 else 2))
    return out


# ---------------------------------------------------------------- images
def box_stats(channel, boxes, bright=100):
    """Mean and share of bright pixels in boxes (x0, y0, x1, y1)."""
    return {n: (channel[y0:y1, x0:x1].mean(), (channel[y0:y1, x0:x1] > bright).mean())
            for n, (x0, y0, x1, y1) in boxes.items()}


def labelled_cells(red, marker, sigma, threshold, area, box):
    """mRFP blobs inside a box, with the marker's mean in the blob and in a ring around it."""
    smooth = ndimage.gaussian_filter(red.astype(float), sigma)
    lab, n = ndimage.label(smooth > threshold)
    out = []
    for i, sl in enumerate(ndimage.find_objects(lab), 1):
        size = (lab[sl] == i).sum()
        if not area[0] < size < area[1]:
            continue
        pad = 15 * sigma
        big = tuple(slice(max(0, s.start - pad), s.stop + pad) for s in sl)
        m = lab[big] == i
        cy, cx = ndimage.center_of_mass(m)
        cy, cx = cy + big[0].start, cx + big[1].start
        if not (box[0] <= cx < box[2] and box[1] <= cy < box[3]):
            continue
        ring = (ndimage.binary_dilation(m, iterations=10 * sigma)
                & ~ndimage.binary_dilation(m, iterations=5 * sigma // 2))
        inside, around = marker[big][m].mean(), marker[big][ring].mean()
        out.append(dict(x=int(cx), y=int(cy), pixels=int(size), marker_in_cell=inside,
                        marker_around=around, ratio=inside / around))
    return out
