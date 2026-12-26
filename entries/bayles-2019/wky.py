"""Loading and measures for SPARC dataset 372, version 1 (doi:10.26275/lcqj-dvpi), Bayles et al. 2019.

Where the parameters come from ("O1" to "O7" are the open details listed in claims/bayles-2019.yaml):

- Expression pipeline: TMM, voom, limma gene-wise linear models, empirical Bayes, FDR (Methods,
  Bioinformatics, paragraphs 2 and 3). Sex alone is in the model (O1) and the FDR is Benjamini-Hochberg
  (O2). `tmm`, `voom`, `fit` and `ebayes` are Python versions of edgeR's calcNormFactors and limma's
  voom, lmFit and eBayes with their default settings; the notebook checks them against the log2FC and
  p-values the dataset holds.
- ACh in pmol/mg: the sheets give pmol/mL. Tissue was homogenized in 300 ul (Methods, HPLC analysis:
  "All tissue was homogenized in perchloric acid (300 ul, 0.1 M)"), so pmol/mg = pmol/mL x 0.3 / mg.
- Two-way ANOVA: region within a heart, sex between hearts (O5).
- Densitometry: not described in the paper (O7). The windows here are standard choices, and the readings
  of intensity scale and band are all shown, with the effect of the other choices.
"""
import base64
import hashlib
import io
import json
import time
import urllib.parse

import docx
import fsspec
import numpy as np
import pandas as pd
import pymupdf
from scipy import ndimage, optimize, special, stats
from statsmodels.nonparametric.smoothers_lowess import lowess

BUCKET = "https://sparc-prod-aod-discover-publish50-use1.s3.amazonaws.com"
DATASET_ID, DATASET_VERSION = "372", "1"
MANIFEST_VERSION_ID = "TwR0yA4eKnkcp6EbAaCqYipCiNS6ooKV"
# Mouse results of the authors' earlier study (reference 2), SPARC dataset 208, version 4
# (doi:10.26275/etae-2vnq). The SHA-256 is the one Pennsieve lists for this file in versions 1 to 4.
MOUSE_ID, MOUSE_VERSION = "208", "4"
MOUSE_PATH = "files/derivative/Mouse_transcriptome_data.xlsx"
MOUSE_VERSION_ID = "zGP2.3CRNm0.2LBzrEq.1yoCKohVyjkk"
MOUSE_SHA256 = "15FJ4ViKcYm+trVEsjzFRTDrHO66x3GP1oycG+VQFCE="

EXPRESSION = "files/primary/pool-expression/Rat_transcriptome_Data_expression.xls"
GENE_CLASSES = "files/primary/pool-expression/Rat_transcriptome_Data_gene_class_analysis.xls"
HPLC = "files/primary/pool-neurochemistry/SPARC_Rat_Data_hplc.xlsx"
GRAPHS = "files/derivative/Rat_gene_expression_supplemental_graphs_etc..pdf"
TABLE1 = "files/derivative/Stellate_neurochemistry.docx"
TABLE2 = "files/derivative/Diff_expressed_genes_stellate_M_v_F.docx"
REPORT = "files/docs/DE_gender_RAT.pdf"
TOP100 = "files/primary/pool-expression/Rat_transcriptome_Data_Top100_FvM.xls"

SHA_READ = {}   # path -> SHA-256 (hex) of every file read, filled by `read`


def _get(dataset, path, version_id):
    url = f"{BUCKET}/{dataset}/{urllib.parse.quote(path)}?versionId={urllib.parse.quote(version_id)}"
    with fsspec.open(url, block_size=2**20) as f:
        return f.read()


_ABOUT = json.loads(_get(DATASET_ID, "manifest.json", MANIFEST_VERSION_ID))
TITLE, MANIFEST = _ABOUT["name"], {f["path"]: f for f in _ABOUT["files"]}


def read(path):
    """The bytes of a file of the pinned version, checked against the manifest's SHA-256."""
    data = _get(DATASET_ID, path, MANIFEST[path]["s3VersionId"])
    digest = hashlib.sha256(data)
    listed = MANIFEST[path].get("sha256")
    if listed and base64.b64encode(digest.digest()).decode() != listed and digest.hexdigest() != listed:
        raise ValueError(f"{path}: SHA-256 differs from the manifest")
    SHA_READ[path] = digest.hexdigest()
    return data


def read_excel(path, **kw):
    return pd.read_excel(io.BytesIO(read(path)), **kw)


# --- neurochemistry -----------------------------------------------------------

def heart(path=HPLC):
    """One row per heart sample: NE and DHPG in pmol/mg, ACh (right atrium) in pmol/mL and pmol/mg."""
    rows = []
    for name, sheet in read_excel(path, sheet_name=None, header=None).items():
        if "Stellate" in name or name == "Sheet4":
            continue
        ach = str(sheet.iloc[1, 3]).startswith("ACh")
        for r in sheet.iloc[3:].itertuples(index=False):
            v = list(r)
            rows.append((v[0], v[1], v[2], v[3] if ach else np.nan, v[4] if ach else v[3], v[5] if ach else v[4]))
    d = pd.DataFrame(rows, columns=["rat", "region", "mg", "ach_per_ml", "dhpg", "ne"])
    d[["mg", "ach_per_ml", "dhpg", "ne"]] = d[["mg", "ach_per_ml", "dhpg", "ne"]].astype(float)
    d["sex"] = d["rat"].str[0]
    d["ach"] = d["ach_per_ml"] * 0.3 / d["mg"]
    d["ne_ach"] = d["ne"] / d["ach"]
    return d


def stellate(path=HPLC):
    """One row per stellate ganglion, in pmol per ganglion as the sheet's header says."""
    s = read_excel(path, sheet_name="R & L Stellate", header=None)
    d = s.iloc[6:30, [0, 1, 10, 11, 12, 13]].copy()
    d.columns = ["rat", "side", "dhpg", "ne", "dopac", "da"]
    for c in ("ne", "dopac", "da"):
        d[c] = d[c].astype(float)
    d["side"] = d["side"].str.split().str[0]
    d["sex"] = d["rat"].str[0]
    d["ne_da"] = d["ne"] / d["da"]
    return d.reset_index(drop=True)


def two_groups(males, females):
    """Student's t-test, Welch's, and Welch only where an F test of the variances has p < 0.05 (O3)."""
    m, f = (np.asarray(v, float) for v in (males, females))
    m, f = m[~np.isnan(m)], f[~np.isnan(f)]
    ratio, a, b = m.var(ddof=1) / f.var(ddof=1), len(m) - 1, len(f) - 1
    p_var = 2 * min(stats.f.cdf(ratio, a, b), stats.f.sf(ratio, a, b))
    student = stats.ttest_ind(m, f).pvalue
    welch = stats.ttest_ind(m, f, equal_var=False).pvalue
    return {"n_M": len(m), "n_F": len(f), "mean_M": m.mean(), "sem_M": stats.sem(m), "mean_F": f.mean(),
            "sem_F": stats.sem(f), "p_student": student, "p_welch": welch, "p_F_test": p_var,
            "p_by_F_test": welch if p_var < 0.05 else student}


def mixed_anova(d, regions):
    """Two-way ANOVA of NE, region repeated within a heart, sex between hearts (balanced groups).

    Females are compared with males in each region with two error terms: `pooled`, the hearts-within-sex and
    residual sums of squares together (what Prism uses for a comparison between hearts), and `residual`. The paper
    names no correction for sphericity; `region, Greenhouse-Geisser` is the region effect with it, as a variant."""
    table = d[d.region.isin(regions)].pivot(index="rat", columns="region", values="ne")[regions]
    y, sex = table.to_numpy(), np.array([r[0] for r in table.index])
    n, k = y.shape
    grand, groups = y.mean(), [y[sex == s] for s in "MF"]
    ss_heart = k * ((y.mean(1) - grand) ** 2).sum()
    ss_sex = k * sum(len(g) * (g.mean() - grand) ** 2 for g in groups)
    ss_region = n * ((y.mean(0) - grand) ** 2).sum()
    ss_inter = sum(len(g) * ((g.mean(0) - grand) ** 2).sum() for g in groups) - ss_sex - ss_region
    ss_within = ss_heart - ss_sex
    ss_res = ((y - grand) ** 2).sum() - ss_heart - ss_region - ss_inter
    df_w, df_r = n - 2, (n - 2) * (k - 1)
    f_region, f_sex = ss_region / (k - 1) / (ss_res / df_r), ss_sex / (ss_within / df_w)
    f_inter = ss_inter / (k - 1) / (ss_res / df_r)
    effects = {"region": (f_region, k - 1, df_r, stats.f.sf(f_region, k - 1, df_r)),
               "sex": (f_sex, 1, df_w, stats.f.sf(f_sex, 1, df_w)),
               "sex x region": (f_inter, k - 1, df_r, stats.f.sf(f_inter, k - 1, df_r))}
    within = sum((g - g.mean(0)).T @ (g - g.mean(0)) for g in groups) / df_w      # covariance of the regions
    centre = np.eye(k) - 1 / k
    s = centre @ within @ centre
    eps = np.trace(s) ** 2 / ((k - 1) * (s * s).sum())
    effects["region, Greenhouse-Geisser"] = (f_region, eps * (k - 1), eps * df_r, stats.f.sf(f_region, eps * (k - 1), eps * df_r))
    rows = []
    for error, ms, df in (("pooled", (ss_within + ss_res) / (df_w + df_r), df_w + df_r),
                          ("residual", ss_res / df_r, df_r)):
        for j, region in enumerate(regions):
            m, f = groups[0][:, j], groups[1][:, j]
            t = (f.mean() - m.mean()) / np.sqrt(ms * (1 / len(m) + 1 / len(f)))
            p = 2 * stats.t.sf(abs(t), df)
            rows.append({"error": error, "region": region, "mean_M": m.mean(), "mean_F": f.mean(), "t": t, "df": df,
                         "p": p, "p_sidak": 1 - (1 - p) ** k, "p_bonferroni": min(1, k * p)})
    return effects, pd.DataFrame(rows)


# --- expression ---------------------------------------------------------------

def expression():
    d = read_excel(EXPRESSION)
    return d.loc[:, [c for c in d.columns if not str(c).startswith("Unnamed")]]


def counts(d):
    """Raw counts, genes by samples, and 1 for each male sample."""
    raw = d.filter(regex="^raw_")
    return raw.to_numpy(float), np.array([int("StM" in c) for c in raw.columns]), [c[4:] for c in raw.columns]


def tmm(x, logratio_trim=0.3, sum_trim=0.05):
    lib = x.sum(0)
    upper = np.array([np.quantile(x[:, j] / lib[j], 0.75) for j in range(x.shape[1])])
    ref = int(np.argmin(np.abs(upper - upper.mean())))
    factors = []
    for j in range(x.shape[1]):
        a, b, na, nb = x[:, j], x[:, ref], lib[j], lib[ref]
        with np.errstate(all="ignore"):
            m = np.log2((a / na) / (b / nb))
            s = (np.log2(a / na) + np.log2(b / nb)) / 2
            v = (na - a) / na / a + (nb - b) / nb / b
        ok = np.isfinite(m) & np.isfinite(s)
        m, s, v = m[ok], s[ok], v[ok]
        if np.abs(m).max() < 1e-6:
            factors.append(1.0)
            continue
        n = len(m)
        lo_m, lo_s = np.floor(n * logratio_trim) + 1, np.floor(n * sum_trim) + 1
        rm, rs = stats.rankdata(m), stats.rankdata(s)
        keep = (rm >= lo_m) & (rm <= n + 1 - lo_m) & (rs >= lo_s) & (rs <= n + 1 - lo_s)
        factors.append(2 ** (np.sum(m[keep] / v[keep]) / np.sum(1 / v[keep])))
    factors = np.array(factors)
    return factors / np.exp(np.log(factors).mean())


def fit(y, design, w=None):
    w = np.ones_like(y) if w is None else w
    inv = np.linalg.inv(np.einsum("gi,ij,ik->gjk", w, design, design))
    beta = np.einsum("gjk,gk->gj", inv, np.einsum("gi,ij,gi->gj", w, design, y))
    fitted, df = beta @ design.T, design.shape[0] - design.shape[1]
    return beta, fitted, (w * (y - fitted) ** 2).sum(1) / df, np.sqrt(np.einsum("gjj->gj", inv)), df


def voom(x, design):
    lib = x.sum(0) * tmm(x)
    y = np.log2((x + 0.5) / (lib + 1) * 1e6)
    _, fitted, s2, _, _ = fit(y, design)
    sx = y.mean(1) + np.log2(lib + 1).mean() - np.log2(1e6)
    trend = lowess(np.sqrt(np.sqrt(s2)), sx, frac=0.5, it=3, delta=0.01 * np.ptp(sx))
    ux, i = np.unique(trend[:, 0], return_index=True)
    return y, 1 / np.interp(fitted + np.log2(lib + 1) - np.log2(1e6), ux, trend[i, 1]) ** 4


def ebayes(s2, df):
    z = np.log(np.maximum(s2, 1e-5 * np.median(s2)))
    e = z - special.digamma(df / 2) + np.log(df / 2)
    v = e.var(ddof=1) - special.polygamma(1, df / 2)
    if v <= 0:
        return np.inf, np.exp(e.mean())
    y = 0.5 + 1 / v                       # inverse of the trigamma function, by Newton's method
    for _ in range(50):
        tri = special.polygamma(1, y)
        step = tri * (1 - tri / v) / special.polygamma(2, y)
        y += step
        if -step / y < 1e-8:
            break
    return 2 * y, np.exp(e.mean() + special.digamma(y) - np.log(y))


def bh(p):
    order = np.argsort(p)
    q = np.minimum.accumulate((p[order] * len(p) / np.arange(1, len(p) + 1))[::-1])[::-1]
    out = np.empty_like(q)
    out[order] = np.minimum(q, 1)
    return out


def limma(x, male, extra=None):
    """log2FC (male over female), p and FDR per gene; `extra` is an optional covariate such as the lane."""
    design = np.column_stack([np.ones(x.shape[1]), male] + ([] if extra is None else [extra])).astype(float)
    y, w = voom(x, design)
    beta, _, s2, u, df = fit(y, design, w)
    d0, s0 = ebayes(s2, df)
    post = (d0 * s0 + df * s2) / (d0 + df) if np.isfinite(d0) else np.full_like(s2, s0)
    t = beta[:, 1] / u[:, 1] / np.sqrt(post)
    p = 2 * stats.t.sf(np.abs(t), min(df + d0, df * len(s2)))
    return pd.DataFrame({"log2FC": beta[:, 1], "p": p, "fdr": bh(p)})


def log_cpm(x):
    lib = x.sum(0) * tmm(x)
    return np.log2((x + 0.5) / (lib + 1) * 1e6)


def mds(y, top):
    """limma's plotMDS with gene.selection "pairwise": the distance of two samples is the root mean square of
    their `top` largest log2 differences, then classical scaling to two dimensions."""
    n = y.shape[1]
    dist = np.zeros((n, n))
    for i in range(n):
        for j in range(i):
            sq = (y[:, i] - y[:, j]) ** 2
            dist[i, j] = dist[j, i] = np.sqrt(np.sort(sq)[-top:].mean())
    centre = np.eye(n) - 1 / n
    values, vectors = np.linalg.eigh(-0.5 * centre @ dist**2 @ centre)
    order = np.argsort(values)[::-1][:2]
    return vectors[:, order] * np.sqrt(values[order]), values[order] / values[values > 0].sum()


def grubbs(v):
    """Grubbs' statistic for the value furthest from the mean, and the two-sided 5% limit."""
    v, n = np.asarray(v, float), len(v)
    t2 = stats.t.ppf(1 - 0.05 / (2 * n), n - 2) ** 2
    return np.abs(v - v.mean()).max() / v.std(ddof=1), (n - 1) / np.sqrt(n) * np.sqrt(t2 / (n - 2 + t2))


def separating_line(points, male):
    """Whether a straight line has all males on one side and all females on the other (a linear program)."""
    sign = np.where(np.asarray(male) == 1, 1.0, -1.0)
    a = -sign[:, None] * np.column_stack([points / np.abs(points).max(), np.ones(len(points))])
    return optimize.linprog(np.zeros(3), A_ub=a, b_ub=-np.ones(len(points)), bounds=[(None, None)] * 3).status == 0


def table2():
    """Table 2 of the paper as the dataset holds it (a Word file): gene, chromosome, log2FC."""
    rows = [[c.text.strip() for c in r.cells] for r in docx.Document(io.BytesIO(read(TABLE2))).tables[0].rows]
    return pd.DataFrame({"gene": [r[0] for r in rows[1:]], "chromosome": [r[1] for r in rows[1:]],
                         "log2FC": [float(r[2]) for r in rows[1:]]})


def pdf(path):
    return pymupdf.open(stream=read(path))


def bardsley():
    """Mean expression per strain in the study of references 8 and 9 (4 Wistar and 4 SHR males), as analysed again by
    its authors in SPARC dataset 139, version 3 (doi:10.26275/6b53-usyr)."""
    data = _get("139", "files/derivative/Differential_expression/Average_per_strain.csv", "Y.eZs3ONw3OaI8jFz_XFtLFW03KttGcB")
    if base64.b64encode(hashlib.sha256(data).digest()).decode() != "4eklsSqGIo6KrObGdAqhWb5faxH6xRKdJf6UfRUCsuc=":
        raise ValueError("Bardsley file: SHA-256 differs from the archive's")
    return pd.read_csv(io.BytesIO(data), index_col=0)


def mouse_report():
    """The text of the authors' analysis report on the mouse data (SPARC dataset 208, version 4)."""
    data = _get(MOUSE_ID, "files/derivative/DiffExp_Gender.pdf", "rVFR5DtzPb7_iCs28gwcYshoghh2dRFn")
    if base64.b64encode(hashlib.sha256(data).digest()).decode() != "b9pQgnteFa406dKQ3yjDQEigRh8xtb7TpiiJO0VGi30=":
        raise ValueError("mouse report: SHA-256 differs from the archive's")
    return "\n".join(page.get_text() for page in pymupdf.open(stream=data))


def ask(url, tries=5):
    """The JSON answer of a public catalogue (a search, not data of the analysis), or None when it does not answer."""
    for k in range(tries):
        try:
            with fsspec.open(url) as f:
                return json.loads(f.read())
        except Exception:
            time.sleep(1 + k)


def mouse():
    data = _get(MOUSE_ID, MOUSE_PATH, MOUSE_VERSION_ID)
    if base64.b64encode(hashlib.sha256(data).digest()).decode() != MOUSE_SHA256:
        raise ValueError("mouse file: SHA-256 differs from the archive's")
    d = pd.read_excel(io.BytesIO(data), sheet_name="Sheet 1 Expression Data")
    d["gene"] = d["GeneId"].str.split("|").str[1]
    return d


def panel_marks(path):
    """What a deposited bar chart holds, at the full resolution of the image. A panel is the dark shape made of the axes
    and the black (male) bar with its error bar. Returned per panel: the size in pixels of the error bar above the black
    bar, the number of grey (female) bars, the share of the inside of each bar that is not of its plain tone, and the
    size of every separate dark mark within the axes, however small (an error bar, asterisks, or points)."""
    page = pymupdf.Pixmap(pymupdf.csGRAY, pymupdf.Pixmap(read(path)))
    image = np.frombuffer(page.samples, np.uint8).reshape(page.h, page.w)
    dark, n = ndimage.label(image < 60, np.ones((3, 3)))
    boxes, rows = ndimage.find_objects(dark), []
    for k, box in enumerate(boxes, 1):
        h, w = (b.stop - b.start for b in box)
        if h < 0.15 * image.shape[0] or w < 0.1 * image.shape[1]:
            continue
        frame, inside = dark[box] == k, image[box]
        columns = np.flatnonzero(frame.sum(0) > 0.1 * h)            # the axis line, then the black bar
        bar = columns[columns > columns[0] + 32]
        top = np.flatnonzero(frame[:, bar].mean(1) > 0.9)[0]
        base = h - 1 - np.flatnonzero(frame[::-1].mean(1) > 0.8)[0]
        above = np.argwhere(frame[:top - 2, bar[0]:bar[-1] + 1])
        black = frame[top + 12:base - 12, bar[12]:bar[-1] - 8]
        shapes, m = ndimage.label((inside > 100) & (inside < 200))
        greys = [(shapes == j, b) for j, b in enumerate(ndimage.find_objects(shapes), 1)
                 if b[0].stop - b[0].start > 100 and b[1].stop - b[1].start > 100]
        plain = [np.mean(np.abs(inside[b][24:-24, 24:-24].astype(int) - np.median(inside[b])) > 5) for _, b in greys]
        marks = [b for j, b in enumerate(boxes, 1) if j != k and b[0].start >= box[0].start and b[0].stop <= box[0].start + base
                 and b[1].start >= box[1].start + columns[0] and b[1].stop <= box[1].stop]
        size = lambda b: f"{b[1].stop - b[1].start}x{b[0].stop - b[0].start}"
        rows.append({"row": box[0].start, "column": box[1].start, "male error bar": "%dx%d" % tuple(np.ptp(above, axis=0)[::-1] + 1),
                     "grey bars": len(greys), "grey, not plain": max(plain, default=np.nan), "black, not plain": 1 - black.mean(),
                     "separate marks": len(marks), "their sizes": [size(b) for b in marks]})
    return pd.DataFrame(rows)


# --- Western blots ------------------------------------------------------------

# Rows of each blot image in which the band is looked for: about 60 to 75 kDa for TH and the strongest band of
# the GAPDH blot, read from the marker labels beside the images.
BAND_ROWS = {("base", "TH"): (205, 245), ("base", "GAPDH"): (262, 300),
             ("apex", "TH"): (168, 202), ("apex", "GAPDH"): (232, 276)}
HALF_LANE = 28   # half of the band width, in pixels


def blots():
    """The four blot images embedded in pages 10 and 11 (S9 and S10 Figs) of the PDF of graphs, as grey levels."""
    doc, out = pdf(GRAPHS), {}
    for page, region in ((doc[9], "base"), (doc[10], "apex")):
        parts = []
        for image in page.get_images(full=True):
            top = page.get_image_rects(image[0])[0].y0
            pix = pymupdf.Pixmap(pymupdf.csGRAY, pymupdf.Pixmap(doc, image[0]))
            parts.append((top, np.frombuffer(pix.samples, np.uint8).reshape(pix.h, pix.w).astype(float)))
        parts = [p for _, p in sorted(parts, key=lambda t: t[0])]
        out[region, "TH"], out[region, "GAPDH"] = np.vstack(parts[:2]), np.vstack(parts[2:])
    return out


def lanes(image, rows):
    """Centres of the 12 lanes (an evenly spaced comb fitted to the bands) and the row of the band in each."""
    a, b = rows
    dark = 255 - image
    profile = np.clip(dark[a:b] - np.median(dark[a - 20:a], 0), 0, None).sum(0)
    root, best = np.sqrt(profile / profile.max()), (-np.inf,)
    for pitch in np.arange(73, 79.01, 0.25):
        for first in np.arange(55, 111):
            x = first + pitch * np.arange(12)
            gaps = np.append(x - pitch / 2, x[-1] + pitch / 2)
            if x[-1] + 30 >= len(root) or gaps[-1] + 4 >= len(root):
                continue
            score = (np.mean([root[int(q) - HALF_LANE:int(q) + HALF_LANE + 1].mean() for q in x])
                     - np.mean([root[int(q) - 3:int(q) + 4].mean() for q in gaps]))
            if score > best[0]:
                best = (score, x)
    x = best[1]
    lane = np.array([dark[a:b, int(q) - HALF_LANE:int(q) + HALF_LANE + 1].mean(1) for q in x])
    strength, peak, k = lane.max(1) - np.median(lane, 1), lane.argmax(1), np.arange(12)
    strong = strength > np.median(strength)          # the band's slope across the gel, from the strong lanes
    slope, start = stats.theilslopes(peak[strong], k[strong])[:2]
    centre = np.clip(np.round(start + slope * k).astype(int), 4, b - a - 5)
    return x, np.array([a + c - 4 + int(lane[i, c - 4:c + 5].argmax()) for i, c in enumerate(centre)])


def density(image, rows, band, scale, half=HALF_LANE, widen=0, away=0, background="line"):
    """Background-corrected band volume per lane. `band` is main (the upper TH band), both, or gapdh; `scale` is
    grey (255 minus the grey level) or od (optical density). The rest is for the check of the choices: half of the
    lane's width, pixels added to each side of the band's window, pixels by which the background is read further
    out, and the background (a line between both sides, the side above only, or none)."""
    x, peak = lanes(image, rows)
    signal = 255 - image if scale == "grey" else -np.log10(np.clip(image, 1, 255) / 255)
    lo, hi = {"gapdh": (-14, 15), "main": (-6, 6), "both": (-7, 19)}[band]
    lo, hi = lo - widen, hi + widen
    above, below = (-14, 15) if band == "gapdh" else (-9, 20)   # the background is read outside all the bands
    above, below = above - away, below + away
    out = []
    for q, p in zip(x, peak):
        lane = signal[:, int(q) - half:int(q) + half + 1].mean(1)
        r = np.arange(p + lo, p + hi)
        top, bottom = np.median(lane[p + above - 5:p + above]), np.median(lane[p + below:p + below + 5])
        ground = {"line": np.interp(r, [p + above - 2, p + below + 2], [top, bottom]), "above": top, "none": 0}[background]
        out.append((lane[r] - ground).sum())
    return np.array(out)


def black(image, rows, protein):
    """Per lane, the share of the pixels in the band's window that are at grey level 0, the darkest there is."""
    x, peak = lanes(image, rows)
    lo, hi = (-14, 15) if protein == "GAPDH" else (-7, 19)
    return np.array([(image[p + lo:p + hi, int(q) - HALF_LANE:int(q) + HALF_LANE + 1] == 0).mean() for q, p in zip(x, peak)])
