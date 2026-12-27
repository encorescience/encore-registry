"""Loading and measures for Zenodo record 2621302 (Uhlmann et al. 2020, doi:10.1002/hbm.24958).

Where the parameters come from:

- Column codes: the record's readme.pdf (agency 0 active, 1 passive; hand identity 0 own, 1 other).
- Psychometric fit, ANOVA, voxel threshold (u = 3.185 in the files, 3.19 in the paper), 83 voxels,
  18-neighbour clusters, the 8 mm rule for finding a reported cluster: the claims file
  (claims/uhlmann-2020.yaml, opening comment), which cites the paper's Methods.
- Local maxima: a voxel at least as high as its 18 neighbours. `spaced_maxima` keeps the highest
  three more than 8 mm apart, SPM's default table, which is the layout of the paper's tables
  (standard choice).
- AAL atlas: Tzourio-Mazoyer et al. 2002, as the paper cites, in the "AAL for SPM12" release
  (ROI_MNI_V4). The paper does not state the release. AAL2 (ROI_MNI_V5) is compared with it
  region by region in the notebook, and every region an outcome uses has the same voxels in both.
- `agency_from_baselines`: not a method of the paper. In one general linear model with one error covariance
  for all voxels, the T of a difference of two contrasts is a fixed linear combination of their Ts. Its two
  coefficients are fitted to the deposited maps, and the fit's error shows whether the relation holds.
"""

import gzip
import hashlib
import io
import os
import time
import zipfile

for _name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_name, "1")

import aiohttp
import fsspec
import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage, stats

RECORD = "2621302"  # zenodo:2621302/2621302, DOI 10.5281/zenodo.2621302
URL = f"https://zenodo.org/api/records/{RECORD}/files/{{}}/content"
MD5 = {
    "1_preparatory_session.zip": "0482fe6b41e7742b23eff8904ebf9874",
    "2_fMRI_session.zip": "868822ab798fa0b04e87fa42b853f827",
    "3_questionnaire_data.zip": "f11f42bee37d29fd25fbeeb9bbb3adf3",
}
AAL_COMMIT = "6611840216c2ef5358bf856852357265687a12a5"
AAL_URL = f"https://raw.githubusercontent.com/muschellij2/aal/{AAL_COMMIT}/"

CONDITIONS = ["actSelf", "pasSelf", "actOther", "pasOther"]
CODES = {(0, 0): "actSelf", (1, 0): "pasSelf", (0, 1): "actOther", (1, 1): "pasOther"}
WEIGHTS = {
    "agency": [1, -1, 1, -1],
    "hand identity": [1, 1, -1, -1],
    "agency x hand identity": [1, -1, -1, 1],
    "agency, self": [1, -1, 0, 0],
    "agency, other": [0, 0, 1, -1],
}
NEIGHBOURS = ndimage.generate_binary_structure(3, 2)  # 18-connectivity, SPM's


def read_bytes(url, tries=5):
    """The whole file. A failed request is repeated, as the hosts refuse some when busy; the last failure is raised."""
    for left in reversed(range(tries)):
        try:
            with fsspec.open(url, block_size=2**20) as f:
                return f.read()
        except (OSError, aiohttp.ClientError):
            if not left:
                raise
            time.sleep(10)


def open_zip(key):
    """A zip of the record, read whole into memory, its MD5 checked against the record's."""
    content = read_bytes(URL.format(key))
    found = hashlib.md5(content).hexdigest()
    if found != MD5[key]:
        raise ValueError(f"{key}: MD5 {found}, the record gives {MD5[key]}")
    return zipfile.ZipFile(io.BytesIO(content))


def readme_lines():
    """The text of the record's readme.pdf, which defines the columns, line by line."""
    import pypdf
    pages = pypdf.PdfReader(io.BytesIO(read_bytes(URL.format("readme.pdf")))).pages
    return [line.strip() for page in pages for line in page.extract_text().splitlines()]


def load():
    """Every table, T map and eigenvariate file of the record, by short name."""
    prep, fmri, quest = (open_zip(k) for k in MD5)
    csv = lambda z, name: pd.read_csv(z.open(name))
    d = {
        "raw_prep": csv(prep, "behavioral_raw_data_preparatory_session.txt"),
        "fits_prep": csv(prep, "PF_thresholds_slopes_preparatory_session.txt").set_index("subjectID"),
        "raw_fmri": csv(fmri, "behavioral_data/behavioral_raw_data_fMRI_session.txt"),
        "fits_fmri": csv(fmri, "behavioral_data/PF_thresholds_slopes_fMRI_session.txt").set_index("subjectID"),
        "questionnaire": csv(quest, "hand_identity_questionnaire.txt").set_index("subjectID"),
        "maps": {}, "eigenvariates": {}, "files": fmri.namelist() + prep.namelist() + quest.namelist(),
    }
    for name in fmri.namelist():
        short = name.split("/")[-1].rsplit(".", 1)[0]
        if name.endswith(".nii"):
            image = nib.Nifti1Image.from_bytes(fmri.read(name))
            d["maps"][short] = {"t": np.asarray(image.dataobj, float), "affine": image.affine,
                                "description": image.header["descrip"].item().decode()}
        elif "/eigenvariates/" in name and name.endswith(".txt"):
            e = csv(fmri, name).set_index("subjectID")
            e.columns = CONDITIONS  # the precuneus file spells the same four columns out
            d["eigenvariates"][short] = e
    return d


# --- behaviour ----------------------------------------------------------------

def effect(table, name):
    """F(1, n - 1), p, partial omega squared and mean contrast of one within-subject effect.

    `table` has one row per participant and the columns CONDITIONS. For a 2 x 2 repeated-measures
    ANOVA each F is the square of the one-sample t of the contrast. Partial omega squared is
    (F - 1) / (F + n), the claims file's formula (n = 23)."""
    w = np.array(WEIGHTS[name], float)
    contrast = table[CONDITIONS].to_numpy(float) @ w
    t, p = stats.ttest_1samp(contrast, 0)
    n = len(contrast)
    scale = 1 if "self" in name or "other" in name else 2
    return {"F": t**2, "p": p, "partial omega2": (t**2 - 1) / (t**2 + n), "mean difference": contrast.mean() / scale}


def anova(table, names=("agency", "hand identity", "agency x hand identity")):
    return pd.DataFrame({n: effect(table, n) for n in names}).T


def sem(x):
    return np.std(x, ddof=1, axis=0) / np.sqrt(len(x))


def fits(table, suffix):
    """The deposited thresholds ('Th') or slopes ('Sl'), one column per condition."""
    out = table[[c + suffix for c in CONDITIONS]].copy()
    out.columns = CONDITIONS
    return out


def counts(raw, keep_excluded=False):
    """Yes answers and valid trials at each delay, for the 23 participants of the final sample."""
    valid = raw[((raw.excludedTrials == 0) | keep_excluded) & (raw.subjectID != 24)]
    out = {}
    for (s, a, h), g in valid.groupby(["subjectID", "agency", "handIdentity"]):
        n = g.groupby("delay").delayResponse.agg(["sum", "size"])
        out[s, CODES[a, h]] = tuple((float(d), int(k), int(m)) for d, k, m in n.itertuples())
    return out


def fit_one(rows, reading):
    """One Psignifit 4 fit. Reading 'a': both asymptotes free, default priors. 'b': both fixed at 0."""
    import warnings
    import psignifit
    fixed = {"fixed_parameters": {"gamma": 0.0, "lambda": 0.0}} if reading == "b" else {}
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        r = psignifit.psignifit(np.array(rows, float), experiment_type="yes/no", sigmoid="norm", **fixed)
    e = r.parameter_estimate
    mid, sd = e["threshold"], e["width"] / (2 * stats.norm.ppf(0.95))  # the width is 5% to 95% of the sigmoid
    # The delay at which the whole function, asymptotes included, is .50, and its derivative there.
    span = 1 - e["gamma"] - e["lambda"]
    z = stats.norm.ppf((0.5 - e["gamma"]) / span)
    return {"threshold": mid + sd * z, "midpoint": mid, "sd": sd, "slope": span * stats.norm.pdf(z) / sd,
            "gamma": e["gamma"], "lambda": e["lambda"]}


def refit(tables, jobs=4):
    """Refits of all count tables under both readings; equal tables are fitted once."""
    from joblib import Parallel, delayed
    unique = sorted({(rows, r) for t in tables.values() for rows in t.values() for r in "ab"})
    done = dict(zip(unique, Parallel(jobs)(delayed(fit_one)(*u) for u in unique)))
    rows = [{"session": k, "reading": r, "subjectID": s, "condition": c, **done[x, r]}
            for k, t in tables.items() for (s, c), x in t.items() for r in "ab"]
    return pd.DataFrame(rows), len(unique)


def wide(refits, session, reading, value):
    x = refits[(refits.session == session) & (refits.reading == reading)]
    return x.pivot(index="subjectID", columns="condition", values=value)[CONDITIONS]


# --- maps ---------------------------------------------------------------------

def load_aal(like, release="V4"):
    """AAL labels on the grid of a T map (both grids are 2 mm with voxel centres that coincide).
    Release V4 is the 2002 parcellation in the SPM12 toolbox; V5 is AAL2 (Rolls et al. 2015)."""
    image = nib.Nifti1Image.from_bytes(gzip.decompress(read_bytes(AAL_URL + f"inst/extdata/ROI_MNI_{release}.nii.gz")))
    names = {}
    for line in read_bytes(AAL_URL + f"data-raw/ROI_MNI_{release}.txt").decode().splitlines():
        if line.strip():
            _, name, code = line.split("\t")
            names[int(code)] = name
    shape = like["t"].shape
    index = np.vstack([np.indices(shape).reshape(3, -1), np.ones(np.prod(shape))])
    q = (np.linalg.inv(image.affine) @ like["affine"] @ index)[:3]
    if not np.allclose(q, np.rint(q)):
        raise ValueError("the grids do not coincide")
    q = np.rint(q).astype(int)
    if (q < 0).any() or (q >= np.array(image.shape)[:, None]).any():
        raise ValueError("the T map reaches outside the atlas")
    codes = np.asarray(image.dataobj)[tuple(q)].reshape(shape)
    label = np.vectorize(lambda v: names.get(int(v), "unlabelled"))(codes)
    return label.astype(object), sorted(names.values())


def mni(map_, ijk):
    return tuple(int(v) for v in np.rint(map_["affine"][:3, :3] @ np.asarray(ijk) + map_["affine"][:3, 3]))


def voxel(map_, xyz):
    return tuple(int(v) for v in np.rint(np.linalg.inv(map_["affine"]) @ np.array([*xyz, 1]))[:3])


def clusters(map_, structure=NEIGHBOURS):
    """Clusters of a thresholded map, largest first: mask, size, local maxima (MNI, T) by falling T."""
    t = np.nan_to_num(map_["t"])
    labels, n = ndimage.label(t > 0, structure)
    peak = (ndimage.maximum_filter(t, footprint=NEIGHBOURS) == t) & (t > 0)
    out = []
    for c in range(1, n + 1):
        mask = labels == c
        maxima = sorted(((mni(map_, i), float(t[tuple(i)])) for i in np.argwhere(mask & peak)), key=lambda m: -m[1])
        out.append({"mask": mask, "size": int(mask.sum()), "maxima": maxima})
    return sorted(out, key=lambda c: -c["size"])


def agency_from_baselines(maps, where):
    """a, b and the largest error of T(passive over active) = a T(passive) - b T(active), least squares over `where`."""
    x = np.column_stack([maps["pas-baseline"][where], -maps["act-baseline"][where]])
    y = maps["passive-active"][where]
    (a, b), *_ = np.linalg.lstsq(x, y, rcond=None)
    return a, b, np.abs(x @ [a, b] - y).max()


def spaced_maxima(cluster, distance=8, number=3):
    kept = []
    for xyz, t in cluster["maxima"]:
        if all(np.linalg.norm(np.subtract(xyz, k)) > distance for k, _ in kept):
            kept.append((xyz, t))
    return kept[:number]


def find(map_, found, xyz):
    """The cluster that holds the reported peak voxel or has a local maximum within 8 mm of it, with
    the nearest local maximum (MNI, T, distance in mm)."""
    v = voxel(map_, xyz)
    for number, c in enumerate(found):
        near = min(((np.linalg.norm(np.subtract(m, xyz)), m, t) for m, t in c["maxima"]))
        if c["mask"][v] or near[0] <= 8:
            return {"cluster": number, "size": c["size"], "peak": c["maxima"][0][0], "peak T": c["maxima"][0][1],
                    "nearest maximum": near[1], "T": near[2], "distance": near[0]}
    return None


# --- the paper's printed tables, for comparison only -----------------------------

# Contrast | region as printed | hemisphere | x y z | T | voxels (on the first row of a cluster).
# Table 1, Table 2 and Supplementary Table 2. Self > Other is left out: its map is not deposited.
REPORTED = """
passive-active|Precuneus|R|18 -48 42|6.79|29552
passive-active|Superior frontal gyrus|L|-8 34 44|6.57|
passive-active|Superior parietal lobule|R|18 -46 58|6.41|
passive-active|Superior temporal gyrus|R|44 -16 -6|5.51|321
passive-active|Superior temporal gyrus|R|52 0 -8|4.12|
passive-active|Cerebellum lobule VIII|R|20 -58 -50|4.07|124
passive-active|Postcentral gyrus|R|62 -8 22|3.78|178
passive-active|Postcentral gyrus|R|62 -10 32|3.65|
passive-active|Postcentral gyrus|R|54 -10 36|3.52|
other-self|Hippocampus|L|-14 -6 -18|4.40|140
other-self|Middle temporal gyrus|R|64 -42 -2|3.98|179
other-self|Middle temporal gyrus|R|70 -32 -4|3.95|
other-self|Middle temporal gyrus|L|-56 -46 -10|3.73|87
other-self|Middle temporal gyrus|L|-62 -38 -4|3.51|
other-self|Inferior temporal gyrus|L|-52 -54 -14|3.43|
interaction_agency_x_hand_identity|Middle frontal gyrus|L|-46 24 44|4.71|243
interaction_agency_x_hand_identity|Middle frontal gyrus|L|-34 22 50|3.71|
interaction_agency_x_hand_identity|Middle frontal gyrus|L|-38 18 44|3.60|
interaction_agency_x_hand_identity|Superior frontal gyrus|L|-12 26 60|4.38|269
interaction_agency_x_hand_identity|Superior frontal gyrus|L|-14 42 48|4.03|
interaction_agency_x_hand_identity|Superior frontal gyrus|L|-8 34 42|3.49|
interaction_agency_x_hand_identity|Middle temporal gyrus|R|64 -20 -18|4.17|89
interaction_agency_x_hand_identity|Middle temporal gyrus|R|64 -10 -20|3.56|
interaction_agency_x_hand_identity|Superior temporal gyrus|R|64 -4 -10|3.34|
interaction_agency_x_hand_identity|Superior frontal gyrus|R|10 30 62|3.98|106
interaction_agency_x_hand_identity|Superior frontal gyrus|R|18 26 62|3.85|
interaction_agency_x_hand_identity|Superior frontal gyrus|R|14 36 58|3.49|
interaction_agency_x_hand_identity|Angular gyrus|L|-42 -68 50|3.95|367
interaction_agency_x_hand_identity|Angular gyrus|L|-44 -60 34|3.67|
interaction_agency_x_hand_identity|Angular gyrus|L|-50 -70 34|3.48|
interaction_agency_x_hand_identity|Angular gyrus|R|58 -62 30|3.82|173
interaction_agency_x_hand_identity|Angular gyrus|R|52 -64 42|3.77|
interaction_agency_x_hand_identity|Inferior parietal lobule|R|62 -50 38|3.68|
interaction_agency_x_hand_identity|Precuneus|L|-2 -56 34|3.75|155
interaction_agency_x_hand_identity|Precuneus|L|0 -64 42|3.60|
interaction_agency_x_hand_identity|Precuneus|R|8 -54 36|3.43|
interaction_agency_x_hand_identity|Medial frontal gyrus|R|4 54 -14|3.71|98
act-baseline|Middle occipital gyrus|L|-22 -98 10|13.42|17699
act-baseline|Middle occipital gyrus|L|-44 -76 -2|13.41|
act-baseline|Superior occipital gyrus|L|-12 -96 4|13.24|
act-baseline|Postcentral gyrus|L|-54 -22 50|13.25|5641
act-baseline|Precentral gyrus|L|-42 -22 64|12.77|
act-baseline|Precentral gyrus|L|-28 -22 74|11.64|
act-baseline|Precentral gyrus|R|48 8 30|7.93|1942
act-baseline|Inferior frontal gyrus|R|50 10 18|6.61|
act-baseline|Middle frontal gyrus|R|44 -2 56|5.92|
act-baseline|Thalamus|L|-20 -28 -2|7.64|924
act-baseline|Thalamus|R|20 -28 0|6.42|
act-baseline|Thalamus|L|-6 -20 -10|4.40|
act-baseline|Insula|L|-40 -2 12|6.83|271
act-baseline|Rolandic operculum|R|48 -22 20|6.36|1443
act-baseline|Postcentral gyrus|R|48 -22 20|6.28|
act-baseline|Inferior parietal lobule|R|34 -44 48|5.08|
act-baseline|Precentral gyrus|L|-60 8 26|4.93|192
act-baseline|Precentral gyrus|L|-52 2 46|4.42|
act-baseline|Precentral gyrus|L|-58 8 34|4.17|
act-baseline|Insula|L|-34 16 6|4.25|112
act-baseline|Insula|L|-28 26 0|3.83|
pas-baseline|Postcentral gyrus|L|-52 -22 52|15.81|11493
pas-baseline|Postcentral gyrus|L|-46 -26 60|15.66|
pas-baseline|Precentral gyrus|L|-40 -12 62|12.95|
pas-baseline|Middle temporal gyrus|R|46 -70 -2|14.99|20814
pas-baseline|Middle occipital gyrus|L|-48 -72 2|14.67|
pas-baseline|Calcarine sulcus|L|-10 -92 0|14.02|
pas-baseline|Superior temporal gyrus|R|60 -32 22|9.17|7209
pas-baseline|Rolandic operculum|R|46 -26 22|8.83|
pas-baseline|Inferior frontal gyrus|R|50 8 28|8.57|
pas-baseline|Thalamus|L|-14 -20 6|7.71|898
pas-baseline|Thalamus|L|-18 -28 0|7.49|
pas-baseline|Pallidum|L|-22 -8 4|4.22|
pas-baseline|Insula|R|34 24 4|6.87|405
pas-baseline|Thalamus|R|18 -28 2|5.97|373
pas-baseline|Thalamus|R|12 -18 6|5.15|
"""

# The AAL names that a printed region name can stand for.
PRINTED_TO_AAL = {
    "Precuneus": ["Precuneus"], "Superior frontal gyrus": ["Frontal_Sup", "Frontal_Sup_Medial"],
    "Superior parietal lobule": ["Parietal_Sup"], "Superior temporal gyrus": ["Temporal_Sup"],
    "Cerebellum lobule VIII": ["Cerebelum_8"], "Postcentral gyrus": ["Postcentral"], "Hippocampus": ["Hippocampus"],
    "Middle temporal gyrus": ["Temporal_Mid"], "Inferior temporal gyrus": ["Temporal_Inf"],
    "Middle frontal gyrus": ["Frontal_Mid"], "Angular gyrus": ["Angular"], "Inferior parietal lobule": ["Parietal_Inf"],
    "Medial frontal gyrus": ["Frontal_Med_Orb", "Frontal_Sup_Medial"], "Middle occipital gyrus": ["Occipital_Mid"],
    "Superior occipital gyrus": ["Occipital_Sup"], "Precentral gyrus": ["Precentral"],
    "Inferior frontal gyrus": ["Frontal_Inf_Oper", "Frontal_Inf_Tri", "Frontal_Inf_Orb"], "Thalamus": ["Thalamus"],
    "Insula": ["Insula"], "Rolandic operculum": ["Rolandic_Oper"], "Calcarine sulcus": ["Calcarine"],
    "Pallidum": ["Pallidum"],
}


def reported():
    rows = []
    for line in REPORTED.strip().splitlines():
        contrast, region, side, xyz, t, size = line.split("|")
        rows.append({"contrast": contrast, "region": region, "side": side, "xyz": tuple(int(v) for v in xyz.split()),
                     "T": float(t), "voxels": int(size) if size else None})
    return pd.DataFrame(rows)
