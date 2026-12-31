"""Load OPENNEURO:ds001226 (BTC_preop) and run the methods of Aerts et al. (2018), eNeuro 5(3).

Everything is read into memory from the snapshot named below; nothing is written to disk. "M1" to
"M8" and "O1" to "O7" are the method blocks and open details in claims/aerts-2018.yaml, which cite
the paper and its code. "The code" is github.com/haerts/The-Virtual-Brain-Tumor-Patient at commit
0e720ab. Where neither settles a detail, the docstring says ASSUMPTION or standard choice.
"""
import gzip
import io
import json
import re
import urllib.request
import zipfile
import zlib
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numba as nb
import numpy as np
import pandas as pd
import scipy.io as sio
from nibabel.affines import apply_affine
from scipy import ndimage, optimize, stats
from scipy.interpolate import RBFInterpolator

DATASET, TAG = "ds001226", "5.0.1"  # openneuro:ds001226/5.0.1
F4 = np.float32
IU = np.triu_indices(68, 1)
# The Desikan-Killiany atlas in MNI space: FreeSurfer aparc+aseg labels of the MNI152NLin2009cAsym
# template, from TemplateFlow, pinned by its S3 object version.
ATLAS_URL = ("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/"
             "tpl-MNI152NLin2009cAsym_res-01_seg-aparcaseg_dseg.nii.gz?versionId=GiN4UR.E3ZDBXbPCkYyAoWs.s8.5WtEm")
# A second volume of the same atlas (thicker labels), used as a variant.
ATLAS2_URL = ("https://raw.githubusercontent.com/neurodata/neuroparc/5a5e7469671e65cb58087c47b69d0edb71dc2966/"
              "atlases/label/Human/Desikan_space-MNI152NLin6_res-1x1x1.nii.gz")
REGIONS = [1000 + k for k in range(1, 36) if k != 4] + [2000 + k for k in range(1, 36) if k != 4]


# ---------------------------------------------------------------- files
def list_files():
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed directory id urls } } }' % (DATASET, TAG))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json", "User-Agent": "python"})
    files = json.load(urllib.request.urlopen(request))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in files if not f["directory"]}


def fetch(url, first=None, tries=4):
    headers = {"Range": f"bytes=0-{first}"} if first else {}
    for k in range(tries):
        try:
            return urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=180).read()
        except OSError:
            if k == tries - 1:
                raise


def read(files, name, first=None):
    return fetch(files[name]["urls"][0], first)


def participants(files):
    t = pd.read_csv(io.BytesIO(read(files, "participants.tsv")), sep="\t")
    t.columns = [c.strip() for c in t.columns]
    t.index = t.participant_id.str.replace("sub-", "")
    kind = t["tumor type & grade"]
    t["group"] = np.where(kind == "none", "CON", np.where(kind.str.startswith("Meningioma"), "MEN", "GLI"))
    t["lesion_cm3"] = t["tumor size (cub cm)"].astype(float)
    t["male"] = (t.sex == "M").astype(float)
    t["TR"] = t["fmri TR"].astype(int)
    return t


def connectomes(files, subjects):
    """Deposited SC (thresholded at 5, divided by 75,000), region time series, FC, areas, voxel counts, centres."""
    def one(s):
        base = f"derivatives/TVB/sub-{s}/ses-preop/"
        fc = sio.loadmat(io.BytesIO(read(files, base + "FC.mat")))
        sc = sio.loadmat(io.BytesIO(read(files, base + "SCthrAn.mat")))["SCthrAn"]
        z = zipfile.ZipFile(io.BytesIO(read(files, base + "SC.zip")))
        text = {i.filename: z.read(i).decode() for i in z.infolist()}
        table = fc["ROI_ID_table"]
        rows = {int(r[1]): r for r in table}
        name = next(k for k in fc if k.endswith("ROIts_DK68"))
        centres = [l.split() for l in text["centres.txt"].splitlines() if l.strip()]
        return dict(series_name=name, ts=fc[name], fc_file=fc["FC_cc_DK68"], TR=float(fc["TR"].squeeze()), SC=sc,
                    weights=np.array([l.split() for l in text["weights.txt"].splitlines() if l.strip()], float),
                    area=np.array(text["areas.txt"].split(), float), tract_bytes=len(text["tract_lengths.txt"]),
                    voxels=np.array([rows[r][2] for r in REGIONS]), names=[c[0] for c in centres],
                    centres=np.array([c[1:] for c in centres], float))
    out = dict(zip(subjects, ThreadPoolExecutor(8).map(one, subjects)))
    for c in out.values():
        c["fcz"] = np.arctanh(np.corrcoef(c["ts"].T)[IU])
        c["scv"] = c["SC"][IU]
        c["strength"] = c["SC"].sum(0)
    return out


# ---------------------------------------------------------------- tumor masks and tumor regions
def mask_files(files):
    """One row per deposited mask: the folder's subject, the file name's subject, space and checksum."""
    rows = []
    for name, f in files.items():
        m = re.match(r"derivatives/(\w+)/sub-(\w+)/.*sub-(\w+)_space_(\w+)_label-tumor.nii$", name)
        if m:
            rows.append(dict(tree=m[1], folder=m[2], file=m[3], space=m[4], md5=f["id"].split("--")[1][:12], path=name))
    return pd.DataFrame(rows).sort_values(["file", "space", "folder"]).reset_index(drop=True)


def load_masks(files, table):
    """Masks by the subject in the FILE name (the notebook shows that the folder names are wrong)."""
    paths = table.drop_duplicates(["file", "space"])

    def one(row):
        im = nib.Nifti1Image.from_bytes(read(files, row.path))
        return (row.file, row.space), (np.asarray(im.dataobj).astype(F4), im.affine)
    return dict(ThreadPoolExecutor(4).map(one, paths.itertuples()))


def t1_grid(files, s):
    head = read(files, f"sub-{s}/ses-preop/anat/sub-{s}_ses-preop_T1w.nii.gz", 20000)
    h = nib.Nifti1Header.from_fileobj(io.BytesIO(zlib.decompressobj(31).decompress(head)[:352]))
    return h.get_data_shape()[:3], h.get_best_affine()


def canonical(shape, affine):
    """The affine after reordering and flipping the axes to R, A, S, so that two storage orders compare equal."""
    return affine @ nib.orientations.inv_ornt_aff(nib.io_orientation(affine), shape)


def load_atlas(url=ATLAS_URL):
    im = nib.Nifti1Image.from_bytes(gzip.decompress(fetch(url)))
    a = np.asarray(im.dataobj).round().astype(int)
    if url == ATLAS2_URL:
        # Its label file: 1 and 36 are white matter, then the FreeSurfer regions 1 to 34 in order, with the corpus
        # callosum (4) and without the insula (35), so this atlas has 66 of the 68 regions.
        lut = np.zeros(71, int)
        lut[2:36], lut[37:71] = 1001 + np.arange(34), 2001 + np.arange(34)
        a = lut[a]
    ijk = np.argwhere(np.isin(a, REGIONS))
    return dict(label=np.searchsorted(REGIONS, a[tuple(ijk.T)]), xyz=apply_affine(im.affine, ijk))


def overlap(mask, atlas, xyz, threshold):
    data, affine = mask
    v = ndimage.map_coordinates(data, apply_affine(np.linalg.inv(affine), xyz).T, order=1)
    out = np.zeros(68, bool)
    out[np.unique(atlas["label"][v > threshold])] = True
    return out


_moved = {}


def individual_parcellation(centres, atlas, t1mask):
    """Atlas voxels moved into a subject's T1 by a thin-plate spline through the 68 region centres of the
    subject's own FreeSurfer parcellation (SC.zip, centres.txt). ASSUMPTION: the parcellations are not
    deposited, and this stands in for them. The centres are in FreeSurfer's surface coordinates, whose
    origin is the center of the T1 volume. smoothing=300 mm2 lets a center be off by a few mm."""
    key = (centres.tobytes(), len(atlas["label"]))
    if key in _moved:  # the same for every threshold
        return _moved[key]
    have = np.unique(atlas["label"])
    c, centres = np.array([atlas["xyz"][atlas["label"] == k].mean(0) for k in have]), centres[have]
    data, affine = t1mask
    origin = apply_affine(affine, np.array(data.shape) / 2)
    _moved[key] = RBFInterpolator(c, centres, kernel="thin_plate_spline", smoothing=300)(atlas["xyz"]) + origin
    return _moved[key]


def parcellation_error(centres, atlas):
    """Leave-one-out check of the spline of individual_parcellation: each region center predicted from the 67
    others. Distances in mm for the spline and for an affine fit, one per region."""
    c = np.array([atlas["xyz"][atlas["label"] == k].mean(0) for k in range(68)])
    spline, affine = np.empty(68), np.empty(68)
    for k in range(68):
        rest = np.arange(68) != k
        spline[k] = np.linalg.norm(RBFInterpolator(c[rest], centres[rest], kernel="thin_plate_spline", smoothing=300)(c[[k]])[0] - centres[k])
        A = np.linalg.lstsq(np.c_[c[rest], np.ones(67)], centres[rest], rcond=None)[0]
        affine[k] = np.linalg.norm(np.r_[c[k], 1] @ A - centres[k])
    return spline, affine


def tumor_regions(people, con, masks, atlas, threshold=0.5, glioma="individual"):
    """M3. MEN: mask in MNI space on the MNI atlas. GLI: mask in T1 space on the individual parcellation
    (glioma="individual") or, as a variant, the MNI mask as for MEN (glioma="mni"). The deposited masks are
    interpolated (values 0 to 1, with small non-zero values far away), so a voxel counts as tumor above
    `threshold`; 0.5 is the standard choice for a resampled binary mask, and others are shown."""
    out = {}
    for s in people.index[people.group != "CON"]:
        if people.group[s] == "GLI" and glioma == "individual":
            xyz = individual_parcellation(con[s]["centres"], atlas, masks[s, "T1"])
            out[s] = overlap(masks[s, "T1"], atlas, xyz, threshold)
        else:
            out[s] = overlap(masks[s, "MNI"], atlas, atlas["xyz"], threshold)
    return out


# ---------------------------------------------------------------- covariates from the raw scans
def _rigid(p):
    rx, ry, rz = p[3:]
    a, b, c = np.cos([rx, ry, rz])
    d, e, f = np.sin([rx, ry, rz])
    m = np.eye(4)
    m[:3, :3] = (np.array([[c, -f, 0], [f, c, 0], [0, 0, 1]]) @ np.array([[b, 0, e], [0, 1, 0], [-e, 0, b]])
                 @ np.array([[1, 0, 0], [0, a, -d], [0, d, a]]))
    m[:3, 3] = p[:3]
    return m


def motion(files, s):
    """O7. Mean relative and mean absolute displacement (mm) of the resting-state scan. A rigid registration of
    each volume to the middle one, as MCFLIRT does, and Jenkinson's RMS deviation over an 80 mm sphere, the
    formula MCFLIRT reports. MCFLIRT itself is not in this environment; the notebook compares the relative
    displacement with the deposited MRIQC values."""
    im = nib.Nifti1Image.from_bytes(gzip.decompress(read(files, f"sub-{s}/ses-preop/func/sub-{s}_ses-preop_task-rest_bold.nii.gz")))
    data = np.asarray(im.dataobj, dtype=F4)
    n, zoom = data.shape[3], np.array(im.header.get_zooms()[:3], float)
    centre = (np.array(data.shape[:3]) - 1) / 2
    smooth = lambda v: ndimage.gaussian_filter(v, 1.0)
    ref = smooth(data[..., n // 2])
    keep = np.zeros(ref.shape, bool)
    keep[2:-2:2, 2:-2:2, 2:-2:2] = True
    ijk = np.argwhere(keep & (ref > 0.4 * np.percentile(ref, 98)))
    x = (ijk - centre) * zoom
    r = ref[tuple(ijk.T)]
    g = np.stack([(np.gradient(ref, axis=k) / zoom[k])[tuple(ijk.T)] for k in range(3)], 1)
    jac = np.c_[g, np.cross(x, g), r]
    pinv = np.linalg.pinv(jac)
    current, transforms = np.eye(4), []
    for t in list(range(n // 2, n)) + list(range(n // 2 - 1, -1, -1)):
        if t == n // 2 - 1:
            current = np.eye(4)
        v = smooth(data[..., t])
        for _ in range(8):
            y = ndimage.map_coordinates(v, ((x @ current[:3, :3].T + current[:3, 3]) / zoom + centre).T, order=1, mode="nearest")
            step = pinv @ (y - r)
            current = current @ np.linalg.inv(_rigid(step[:6]))
            if np.abs(step[:3]).max() < 0.002 and np.abs(step[3:6]).max() < 3e-5:
                break
        transforms.append((t, current.copy()))
    m = [a for _, a in sorted(transforms, key=lambda q: q[0])]

    def rms(a, b):
        d = a @ np.linalg.inv(b) - np.eye(4)
        return np.sqrt(80 ** 2 / 5 * np.trace(d[:3, :3].T @ d[:3, :3]) + d[:3, 3] @ d[:3, 3])
    return dict(relative=np.mean([rms(m[k + 1], m[k]) for k in range(n - 1)]),
                absolute=np.mean([rms(a, np.eye(4)) for a in m]), volumes=n)


def dwi_white_matter_signal(files, s):
    """Mean raw signal in white matter at b = 0 and b = 2800, from the first volumes of the diffusion scan.
    White matter is taken as the 5% of brain voxels brightest at b = 2800, where it is the brightest tissue."""
    base = f"sub-{s}/ses-preop/dwi/sub-{s}_ses-preop_acq-AP_dwi"
    b = np.array(read(files, base + ".bval").split(), float)
    raw = zlib.decompressobj(31).decompress(read(files, base + ".nii.gz", 5_000_000))
    h = nib.Nifti1Header.from_fileobj(io.BytesIO(raw[:352]))
    shape, start = h.get_data_shape(), int(h["vox_offset"])
    size = int(np.prod(shape[:3]))
    k0, k28 = int(np.argmin(b)), int(np.flatnonzero(b == 2800)[0])
    vol = lambda k: np.frombuffer(raw, h.get_data_dtype(), size, start + k * size * h.get_data_dtype().itemsize).astype(float)
    v0, v28 = vol(k0), vol(k28)
    brain = v0 > 0.25 * np.percentile(v0, 98)
    wm = brain & (v28 > np.percentile(v28[brain], 95))
    return dict(b0=v0[wm].mean(), b2800=v28[wm].mean(), shells=str(sorted(set(b.astype(int)))), directions=len(b))


# ---------------------------------------------------------------- the simulator (M2, O1)
@nb.njit(fastmath=True, inline="always")
def _exp(x):
    x = min(max(x, F4(-40)), F4(40)) * F4(1 / 64)
    p = F4(1) + x * (F4(1) + x * (F4(.5) + x * (F4(1 / 6) + x * (F4(1 / 24) + x * (F4(1 / 120) + x * F4(1 / 720))))))
    for _ in range(6):
        p = p * p
    return p


@nb.njit(fastmath=True, nogil=True, error_model="numpy")
def _couple(C, S, g):
    for j in range(S.size):
        t, c = F4(0), C[j]
        for k in range(S.size):
            t += c[k] * S[k]
        g[j] = t


@nb.njit(fastmath=True, nogil=True, error_model="numpy")
def simulate(SC, G, J, noise, seed, T_ms, burn_ms, TR, nsub=1, sigma=0.01):
    """Reduced Wong-Wang model (Deco et al. 2014) with the constants of TVBii.c: J_NMDA 0.15, w_plus 1.4, I_0
    0.382, sigma 0.01. Noise sigma*sqrt(dt)*N(0,1) on both gating variables, which are kept in 0 to 1, as in the
    group's published simulator (BrainModes/fast_tvb, commit 28ac4b7). nsub Euler steps per ms (the C code has
    10; 1 is used for speed, and the notebook compares them), no delays, Balloon-Windkessel BOLD (5 ms steps) sampled
    every TR ms. Returns per region the mean excitatory rate (Hz), the mean input current (nA), and the BOLD."""
    N = SC.shape[0]
    dt, sq = F4(1.0 / nsub), F4(sigma * np.sqrt(1.0 / nsub))
    C = SC * F4(G * 0.15)
    SE, SI, g = np.full(N, F4(.001)), np.full(N, F4(.001)), np.zeros(N, F4)
    rate, current, ar, ai, av = np.zeros(N), np.zeros(N), np.zeros(N, F4), np.zeros(N, F4), np.zeros(N, F4)
    x, f, v, q = np.zeros(N, F4), np.ones(N, F4), np.ones(N, F4), np.ones(N, F4)
    B = np.zeros((T_ms // TR if TR > 0 else 0, N), F4)
    ib, state = 0, np.uint64(seed) * np.uint64(2654435761) + np.uint64(12345)
    span = np.uint64(noise.size - 1 - 2 * N)
    lr, md, ka, y = F4(np.log(0.66)), F4(.005), F4(1 / .65), F4(1 / .41)
    it, ir = F4(1 / .98), F4(1 / .34)
    k1, k2, k3, c0 = F4(7 * .34), F4(2), F4(2 * .34 - .2), F4(100 / .34 * .02)
    for ts in range(T_ms):
        for _ in range(nsub):
            _couple(C, SE, g)
            state = state * np.uint64(6364136223846793005) + np.uint64(1442695040888963407)
            o = int((state >> np.uint64(33)) % span)
            n1, n2 = noise[o:o + N], noise[o + N:o + 2 * N]
            for j in range(N):
                Ie = F4(.382) + F4(.21) * SE[j] + g[j] - J[j] * SI[j]
                u = F4(310) * Ie - F4(125)
                d = F4(1) - _exp(F4(-.16) * u)
                d = d if d != F4(0) else F4(1e-6)
                rE = u / d
                w = F4(615) * (F4(.2674) + F4(.15) * SE[j] - SI[j]) - F4(177)
                e = F4(1) - _exp(F4(-.087) * w)
                e = e if e != F4(0) else F4(1e-6)
                si = SI[j] + sq * n1[j] + dt * (F4(-.1) * SI[j] + F4(.001) * w / e)
                se = SE[j] + sq * n2[j] + dt * (F4(-.01) * SE[j] + (F4(1) - SE[j]) * F4(.000641) * rE)
                SI[j], SE[j] = min(max(si, F4(0)), F4(1)), min(max(se, F4(0)), F4(1))
                ar[j] += rE
                ai[j] += Ie
        if ts % 1000 == 999 or ts == burn_ms - 1 or ts == T_ms - 1:
            if ts >= burn_ms:
                for j in range(N):
                    rate[j] += ar[j]
                    current[j] += ai[j]
            ar[:] = F4(0)
            ai[:] = F4(0)
        if TR > 0:
            for j in range(N):
                av[j] += SE[j]
            if ts % 5 == 4:
                for j in range(N):
                    xn = x[j] + md * (av[j] * F4(.2) - ka * x[j] - y * (f[j] - F4(1)))
                    vo = v[j]
                    vv = vo * vo * vo * np.sqrt(np.sqrt(np.sqrt(vo)))  # v ** (1 / 0.32)
                    v[j] = vo + md * it * (f[j] - vv)
                    q[j] = q[j] + md * it * (f[j] * (F4(1) - _exp(lr / f[j])) * ir - vv * q[j] / vo)
                    f[j] = f[j] + md * xn
                    x[j] = xn
                    av[j] = F4(0)
            if ts % TR == TR - 1 and ib < B.shape[0]:
                for j in range(N):
                    B[ib, j] = c0 * (k1 * (F4(1) - q[j]) + k2 * (F4(1) - q[j] / v[j]) + k3 * (F4(1) - v[j]))
                ib += 1
    n = (T_ms - burn_ms) * nsub
    return rate / n, current / n, B


GS = np.round(0.01 + 0.015 * np.arange(200), 3)  # M2
BURN = 10_000
DURATION = {2100: 420_000, 2400: 480_000}  # M2, TVBii_run.sh


def noise_table(seed):
    """262,144 standard normals; each step of a simulation reads 136 consecutive ones from a random place."""
    return np.random.default_rng(seed).standard_normal(2 ** 18, dtype=F4)


def fcz(bold, last=180):
    """Upper triangle of the Fisher z FC of the last 180 volumes (PSE.m)."""
    return np.arctanh(np.corrcoef(bold[-last:].T)[IU])


@nb.njit(fastmath=True, nogil=True, error_model="numpy")
def _deco(SC, Gs, noise, seed, window, limit):
    N = SC.shape[0]
    J, out, used, open_ = np.ones(N, F4), np.empty((Gs.size, N)), np.zeros(Gs.size), np.zeros(Gs.size)
    for i in range(Gs.size):
        for it in range(limit):
            _r, current, _b = simulate(SC, Gs[i], J, noise, seed + it, window, 1000, 0)
            off = 0
            for j in range(N):
                d = current[j] - 125 / 310 + 0.026
                if abs(d) > 0.005:
                    off += 1
                    J[j] = max(J[j] + (F4(0.02) if d > 0 else F4(-0.02)), F4(0))
            if off == 0:
                break
        out[i], used[i], open_[i] = J, it + 1, off
    return out, used, open_


def tune(SC, noise, seed, rule="current", Gs=GS, nsub=1, limit=10_000):
    """Feedback inhibition control: J_i for every G. Two readings of O1, on the same equations:
    rule="current", O1 (a): the published algorithm of Deco et al. (2014), whom the Methods cite. Windows of 10 s
      (the first second dropped); a region whose mean input current is more than 0.005 nA from b/a - 0.026 nA
      (without noise, about 3 Hz) has its J_i moved by 0.02; repeated until every region is within. J_i starts at
      1 at the lowest G, and each further G starts from the J_i of the one before, as they grow with G ("J_i is
      increased until the population has this average firing rate", Methods). ASSUMPTION: the windows are the 10 s
      of Deco et al. At most `limit` windows are run per G; the default is the 10,000 iterations of
      TVBii_run.sh (M2). At high G hundreds to thousands are needed, since every region has to be within the
      margin in the same window. Returns the windows used and the regions still off target at each G.
      Always in steps of 1 ms.
    rule="rate", O1 (b): the target of TVBii.c, a mean rate of 3.0631 Hz in every region, reached by damped
      Newton steps from the noise-free solution J = 1 + 0.75 G * in-strength, on 26 values of G, with linear
      interpolation between them. The step includes the coupling between regions, M below, without which J_i
      overshoots at high G and the rates leave the target. At most 8 rounds of 120 s, until every region is
      within 0.12 Hz, the best round kept; above G = 1.8, two more rounds as long as the simulations themselves.
      So with the paper's 200 values of G, J is interpolated at 174 of them; the notebook shows the rates at both.
      When Gs goes beyond the paper's range, J is tuned at each of its values. nsub: Euler steps per ms."""
    SC = np.ascontiguousarray(SC, dtype=F4)
    if rule == "current":
        return _deco(SC, Gs, noise, seed, 10_000, limit)
    grid = np.asarray(Gs) if Gs[-1] > GS[-1] else np.unique(np.r_[GS[::8], GS[-1]])
    excess, Js, off = 0.75 * SC.sum(0), [], []  # excess is (J - 1) / G
    gain = 70.0  # Hz per nA of a region near 3 Hz, with its noise; dS_E/dr = 0.0448 and dS_I/dr = 0.0044 there

    def step(J, G, T_ms, damp):
        miss = simulate(SC, G, J.astype(F4), noise, seed, T_ms, BURN, 0, nsub)[0] - 3.0631
        M = np.diag(1 - gain * 0.21 * 0.0448 + gain * 0.0044 * J) - gain * 0.15 * 0.0448 * G * SC
        if miss.mean() > 2:  # the network has jumped to its high-activity state: more inhibition everywhere
            return np.abs(miss).max(), J * 1.01 + 0.02
        return np.abs(miss).max(), np.maximum(J + damp * (M @ np.clip(miss, -1.5, 3)) / 4.5, 0.05)
    for G in grid:
        J, best = 1 + G * excess, (np.inf, None)
        for _ in range(8):
            miss, new = step(J, G, 120_000, 0.6)
            best = min(best, (miss, J), key=lambda b: b[0])
            if miss < 0.12:
                break
            J = new
        J = best[1]
        if G > 1.8:
            best = (np.inf, None)
            for _ in range(3):  # the third round only measures
                miss, new = step(J, G, 420_000, 0.6)
                best = min(best, (miss, J), key=lambda b: b[0])
                J = new
            J = best[1]
        excess = (J - 1) / G if G > 0.2 else excess
        Js.append(J)
        off.append(best[0])
    Js = np.array(Js)
    return np.array([np.interp(Gs, grid, Js[:, k]) for k in range(68)]).T, np.interp(Gs, grid, off), np.zeros(len(Gs))


def sweep(SC, J, noise, seed, TR, Gs=GS, T_ms=None, nsub=1):
    """Simulated FC (Fisher z, upper triangle) and mean rates for every G."""
    SC = np.ascontiguousarray(SC, dtype=F4)
    fc, rates = np.empty((len(Gs), len(IU[0])), F4), np.empty((len(Gs), 68), F4)
    for i, G in enumerate(Gs):
        r, _c, b = simulate(SC, G, J[i].astype(F4), noise, seed, T_ms or DURATION[TR], BURN, TR, nsub)
        fc[i], rates[i] = fcz(b), r
    return fc, rates


def corr_rows(a, v):
    a = a - a.mean(1, keepdims=True)
    v = v - v.mean()
    return (a @ v) / np.sqrt((a ** 2).sum(1) * (v ** 2).sum())


def mean_connectome(con, people):
    return np.mean([con[s]["SC"] for s in people.index[people.group == "CON"]], axis=0)  # PSE.m


def run_model(con, people, seed, rule="rate", step=1, extras=True, pool=4, Gs=None, nsub=1):
    """Tuning and parameter exploration for every subject (M2, M3) and, with extras, the simulations behind
    Figure 2 (O4 to O6) and the comparison of repetition times. The seed gives the noise table and the draws.
    Gs: other values of G than every step-th of the paper's. nsub: Euler steps per ms (rule "rate" only)."""
    noise, Gs = noise_table(seed), GS[::step] if Gs is None else Gs
    simulate(np.eye(68, dtype=F4), 1.0, np.ones(68, F4), noise, 1, 100, 10, 50)  # compile once
    TR = people["TR"]
    average = mean_connectome(con, people)
    jobs = [(s, con[s]["SC"]) for s in people.index] + ([("average", average)] if extras else [])
    _deco(np.eye(68, dtype=F4), Gs[:1], noise, 1, 2000, 1)
    tuned = dict(zip([j[0] for j in jobs], ThreadPoolExecutor(pool).map(lambda j: tune(j[1], noise, seed, rule, Gs, nsub), jobs)))
    J = {s: t[0] for s, t in tuned.items()}

    def explore(s):
        fc, rates = sweep(con[s]["SC"], J[s], noise, seed, TR[s], Gs, nsub=nsub)
        fits = corr_rows(fc.astype(float), con[s]["fcz"])
        k = 1 + int(np.argmax(fits[1:]))  # PSE.m skips the first G
        return dict(fits=fits, k=k, G=Gs[k], fit=fits[k], J=J[s][k], rates=rates, fc=fc[k])
    best = dict(zip(people.index, ThreadPoolExecutor(pool).map(explore, people.index)))
    out = dict(tuned=tuned, windows={s: t[1] for s, t in tuned.items()}, unconverged={s: t[2] for s, t in tuned.items()}, seed=seed, rule=rule, step=step, Gs=Gs, best=best,
               G=pd.Series({s: b["G"] for s, b in best.items()}), fit=pd.Series({s: b["fit"] for s, b in best.items()}),
               J=np.array([best[s]["J"] for s in people.index]))
    if not extras:
        return out
    cons = people.index[people.group == "CON"]
    Gc = out["G"][cons].mean()
    Jc_one = np.mean([np.median(best[s]["J"]) for s in cons])
    Jc_region = np.mean([best[s]["J"] for s in cons], axis=0)
    cont = lambda a: np.ascontiguousarray(a, dtype=F4)

    def one_fit(s, SC, G, J_):
        return np.corrcoef(fcz(simulate(cont(SC), G, np.broadcast_to(np.asarray(J_, F4), 68).copy(), noise, seed, DURATION[TR[s]], BURN, TR[s], nsub)[2]), con[s]["fcz"])[0, 1]

    def subject_extras(s):
        SC, b, d = con[s]["SC"], best[s], {}
        d["A: one J"] = one_fit(s, SC, Gc, Jc_one)
        d["A: J per region"] = one_fit(s, SC, Gc, Jc_region)
        d["A: J retuned"] = one_fit(s, SC, Gc, [np.interp(Gc, Gs, J[s][:, k]) for k in range(68)])
        d["B: median J"] = one_fit(s, average, b["G"], np.median(b["J"]))
        d["B: J per region"] = one_fit(s, average, b["G"], b["J"])
        d["D"] = b["fit"]
        f = lambda T_ms, tr: simulate(cont(SC), b["G"], b["J"].astype(F4), noise, seed, T_ms, BURN, tr, nsub)[2]
        own = DURATION[TR[s]]
        x21, x24, y21, y24 = f(420_000, 2100), f(480_000, 2400), f(own, 2100), f(own, 2400)
        d["TR: tied"] = np.corrcoef(fcz(x21), fcz(x24))[0, 1]
        d["TR: own duration"] = np.corrcoef(fcz(y21), fcz(y24 if len(y24) >= 200 else y24[20:], 180))[0, 1]
        return d
    extra = pd.DataFrame(dict(zip(people.index, ThreadPoolExecutor(pool).map(subject_extras, people.index)))).T

    def chunk(a):
        tr, part = a
        return tr, part, sweep(average, J["average"][part], noise, seed, tr, Gs[part], nsub=nsub)[0]
    parts = [(tr, np.arange(len(Gs))[i::pool]) for tr in (2100, 2400) for i in range(pool)]
    fc = {tr: np.empty((len(Gs), len(IU[0]))) for tr in (2100, 2400)}
    for tr, part, f in ThreadPoolExecutor(pool).map(chunk, parts):
        fc[tr][part] = f
    top = {tr: pd.Series({s: corr_rows(fc[tr], con[s]["fcz"]).max() for s in people.index}) for tr in fc}
    extra["C: own TR"] = np.where(TR == 2100, top[2100], top[2400])
    extra["C: 2.1 s"], extra["C: 2.4 s"] = top[2100], top[2400]
    out.update(extra=extra, Gc=Gc, Jc_one=Jc_one)
    return out


def restrict(run, top):
    """The same run with the optimal G sought only among the values up to `top` (without the extras)."""
    n, best = int((run["Gs"] <= top + 1e-9).sum()), {}
    for s, b in run["best"].items():
        k = 1 + int(np.argmax(b["fits"][1:n]))
        best[s] = dict(b, k=k, G=run["Gs"][k], fit=b["fits"][k], J=run["tuned"][s][0][k])
    keep = {k: v for k, v in run.items() if k not in ("extra", "Gc", "Jc_one")}
    return dict(keep, best=best, Gs=run["Gs"][:n], G=pd.Series({s: b["G"] for s, b in best.items()}),
                fit=pd.Series({s: b["fit"] for s, b in best.items()}), J=np.array([b["J"] for b in best.values()]))


# ---------------------------------------------------------------- graph metrics and corrected scores (M5, M6)
def global_efficiency(W):
    """efficiency_wei of the Brain Connectivity Toolbox: mean inverse shortest path, lengths 1 / weight."""
    with np.errstate(divide="ignore"):
        d = np.where(W > 0, 1 / np.where(W > 0, W, 1), np.inf)
    np.fill_diagonal(d, 0)
    for k in range(len(d)):
        d = np.minimum(d, d[:, [k]] + d[[k], :])
    return (1 / d[~np.eye(len(d), dtype=bool)]).mean()


@nb.njit
def _louvain(W, perms):
    """Louvain modularity maximization as in community_louvain.m (gamma 1). perms: random orders to visit nodes."""
    n = W.shape[0]
    s = W.sum()
    gamma_mod = np.empty((n, n))
    k = W.sum(0)
    for i in range(n):
        for j in range(n):
            gamma_mod[i, j] = (W[i, j] - k[i] * k[j] / s) / s
    label, B, used, q0 = np.arange(n), gamma_mod.copy(), 0, -np.inf
    while True:
        m = B.shape[0]
        c = np.arange(m)
        H = B.copy()
        moved = True
        while moved:
            moved = False
            order = np.argsort(perms[used % perms.shape[0]][:m])
            used += 1
            for u in order:
                a = c[u]
                best, target = 1e-10, a
                for v in range(m):
                    if v != a:
                        dq = H[u, v] - H[u, a] + B[u, u]
                        if dq > best:
                            best, target = dq, v
                if target != a:
                    c[u] = target
                    for i in range(m):
                        H[i, target] += B[i, u]
                        H[i, a] -= B[i, u]
                    moved = True
        ids = np.unique(c)
        new = np.searchsorted(ids, c)
        for i in range(n):
            label[i] = new[label[i]]
        r = len(ids)
        B2 = np.zeros((r, r))
        for i in range(m):
            for j in range(m):
                B2[new[i], new[j]] += B[i, j]
        q = 0.0
        for i in range(r):
            q += B2[i, i]
        if q - q0 <= 1e-10:
            return label, q
        q0, B = q, B2


def modules(W, seed, runs=100):
    """100 runs: the partitions and their Q."""
    rng = np.random.default_rng(seed)
    done = [_louvain(W, rng.random((60, 68))) for _ in range(runs)]
    return np.array([d[0] for d in done]), np.array([d[1] for d in done])


def participation(W, c):
    k = W.sum(1)
    safe = np.where(k > 0, k, 1)
    p = 1 - sum((W[:, c == m].sum(1) / safe) ** 2 for m in np.unique(c))
    return np.where(k > 0, p, 0)  # as in participation_coef.m, 0 for a region with no links


def graph_metrics(con, people, seed):
    rows = {}
    for i, s in enumerate(people.index):
        W = con[s]["SC"]
        M, Q = modules(W, seed + i * 7919)
        top = M[Q.argmax()]
        together = np.mean([(m[:, None] == m[None])[IU] for m in M], axis=0)
        in_top = (top[:, None] == top[None])[IU]
        rows[s] = {"Eglob": global_efficiency(W), "Q": Q.max(), "PC": participation(W, top).mean(),
                   "modules": len(np.unique(top)), "distinct_Q": len(np.unique(Q.round(8))),
                   "stability (a) all pairs": 100 * together.mean(), "stability (b) pairs in a module": 100 * together[in_top].mean(),
                   "stability (c) usual state": 100 * np.maximum(together, 1 - together).mean()}
    return pd.DataFrame(rows).T


def residual_z(y, covariates, people):
    """Residuals of a linear model on the covariates, z-scored with the controls' mean and SD (n - 1)."""
    X = pd.DataFrame({"one": 1.0, **covariates}, index=people.index)
    ok = y.notna() & X.notna().all(axis=1)
    beta = np.linalg.lstsq(X[ok].values, y[ok].values, rcond=None)[0]
    r = pd.Series(np.nan, people.index)
    r[ok] = y[ok].values - X[ok].values @ beta
    c = r[people.group == "CON"]
    return (r - c.mean()) / c.std()


def corrected_scores(people):
    """M6. Motivation is 1000 / mean MOT latency."""
    p = people.apply(pd.to_numeric, errors="coerce")
    cov = dict(motivation=1000 / p.MOT_latency_mean, STAI=p.STAI, male=p.male, age=p.age, lesion=p.lesion_cm3)
    names = {"RTI": "RTI_fiveRT", "RVP": "RVP_A", "SOC": "SOC_prob_minmoves", "SSP": "SSP_spanlength"}
    return pd.DataFrame({k: residual_z(p[v], cov, people) for k, v in names.items()})


def corrected_metrics(people, metrics, motion_mm, dwi=None):
    """M5. dwi is the diffusion intensity normalization factor; None leaves it out."""
    cov = dict(age=people.age.astype(float), male=people.male, hand=people.handedness.astype(float), lesion=people.lesion_cm3,
               motion=motion_mm, TR=(people["TR"] == 2400).astype(float), STAI=people.STAI.astype(float))
    if dwi is not None:
        cov["dwi"] = dwi
    return pd.DataFrame({k: residual_z(metrics[k], cov, people) for k in ("Eglob", "Q", "PC")})


# ---------------------------------------------------------------- statistics (M4, M7, M8)
def parameters(J, people, tumor, size=None, intercept=False):
    """Median J over all, tumor and non-tumor regions (M3), of the residuals on region size when given (M4)."""
    rows = {}
    for i, s in enumerate(people.index):
        j = J[i].astype(float)
        if size is not None:
            X = np.c_[size[s], np.ones(68)] if intercept else size[s][:, None].astype(float)
            j = j - X @ np.linalg.lstsq(X, j, rcond=None)[0]
        t = tumor.get(s, np.zeros(68, bool))
        rows[s] = dict(brain=np.median(j), tumor=np.median(j[t]) if t.any() else (np.nan if s in tumor else np.median(j)),
                       non=np.median(j[~t]))
    return pd.DataFrame(rows).T


def by_group(v, people):
    return [v[people.group == g].dropna().values for g in ("CON", "MEN", "GLI")]


def ols(y, X):
    """Coefficient, t, p and type 3 eta squared (lsr etaSquared) of each predictor of a multiple regression."""
    ok = y.notna() & X.notna().all(axis=1)
    A, b = np.c_[np.ones(ok.sum()), X[ok].values], y[ok].values
    inv = np.linalg.inv(A.T @ A)
    beta = inv @ A.T @ b
    df = len(b) - A.shape[1]
    s2 = ((b - A @ beta) ** 2).sum() / df
    t = beta / np.sqrt(s2 * np.diag(inv))
    out = pd.DataFrame(dict(b=beta, t=t, p=2 * stats.t.sf(abs(t), df), eta2=t ** 2 * s2 / ((b - b.mean()) ** 2).sum()), index=["one", *X.columns]).iloc[1:]
    out.attrs.update(df=df, n=len(b))
    return out


def censored(y, X, top):
    """Maximum likelihood regression for a y that cannot exceed `top` (Tobit): values at `top` count as "top or
    higher". Coefficients, the p of each by likelihood ratio, and the p of all of them together. A check of
    this attempt, not a method of the paper."""
    y, X = np.asarray(y, float), pd.DataFrame(X).astype(float)
    at = y >= top - 1e-9
    Z = (X - X.mean()) / X.std()

    def fit(cols):
        A = np.c_[np.ones(len(y)), Z[cols].values]

        def loss(q):
            m, s = A @ q[:-1], np.exp(q[-1])
            return -(stats.norm.logpdf(y[~at], m[~at], s).sum() + stats.norm.logsf(top, m[at], s).sum())
        q = np.r_[np.linalg.lstsq(A, y, rcond=None)[0], np.log(y.std())]
        for _ in range(3):
            res = optimize.minimize(loss, q, method="Nelder-Mead", options=dict(maxiter=20000, maxfev=20000, xatol=1e-7, fatol=1e-9))
            q = res.x
        return res.fun, q
    cols = list(X)
    full, q = fit(cols)
    out = pd.DataFrame({"b": q[1:-1] / X.std().values, "p": [stats.chi2.sf(2 * (fit([k for k in cols if k != c])[0] - full), 1) for c in cols]}, index=cols)
    out.attrs.update(n_at_top=int(at.sum()), p_all=stats.chi2.sf(2 * (fit([])[0] - full), len(cols)))
    return out
