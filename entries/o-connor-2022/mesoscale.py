"""Load and preprocess the dual-wavelength mesoscale imaging of DANDI:000244.

The dandiset is 1.07 TB. Each run is streamed from the archive, preprocessed as it arrives, and
reduced to small summaries (connectomes, seed maps, spectra, motion). Nothing is written to disk.

Where each parameter comes from. "M" and "O" numbers are those of the claims file's header.
- Median filters, reference frame, order of the steps: Methods 5.4, Phase 2 (M1).
- Photobleach fit and violet regression: expRegression and twoWavelengthRegression in
  calcium_analysis.py, github.com/bioimagesuiteweb/bisweb at b7b5c5a (M1).
- Bands 0.008-0.2 and 0.4-4.0 Hz: Results, Functional connectivity (M3).
- Filter: Butterworth of order 10 run forward (bandpassFilt in calcium_analysis.py), reading O4 a;
  order 2 zero-phase, reading O4 b.
- Global signal: mean over the mask, removed by least squares before filtering (O5, a standard
  choice); after filtering is a variant.
- Seeds: centroids of left VISp, left SSp-bfd and the combined left RSP (Methods, Analysis methods).

Choices made here, because the paper's own inputs are not public or its method is too slow:
- Atlas: a dorsal projection of the 25 um CCFv3 annotation (O1 b). The authors' 2D atlas has no
  stated location.
- Registration: the paper aligned each dataset to the atlas by hand with an affine transform
  (Methods 5.4, Phase 4). LANDMARKS holds two points per session, read by eye from the violet
  reference image: the midline at the front edge of the cortex, and the midline at the transverse
  sinus. They set a similarity transform. The notebook draws the result for every session.
- Motion: rigid, as in the paper, but estimated by iterated linear least squares on 4 x 4 binned
  frames, in place of normalized mutual information on 16-pixel median filtered frames.
- Smoothing: OpenCV's 5-pixel median filter in place of the 4-pixel one (it has odd sizes only).
- Pixel size of the common space: 0.08 mm, about 4 raw pixels, where the paper keeps 2.
- Brain mask: the paper's were drawn by hand (Methods 5.4, Table 1) and are not public. `masks` cuts
  the violet reference image at the bright bone and cement; its bounds are an assumption.
"""
import gzip
import re
import struct
import threading
import time
import warnings
from concurrent.futures import ThreadPoolExecutor

import cv2
import h5py
import numpy as np
import remfile
import requests
import urllib3
from isal import isal_zlib
from numcodecs import Shuffle
from scipy.optimize import curve_fit
from scipy.signal import butter, sosfilt, sosfiltfilt

DANDISET, VERSION = "000244", "0.260909.1523"
API = "https://api.dandiarchive.org/api"
FS = 10.0
BANDS = {"infraslow": (0.008, 0.2), "delta": (0.4, 4.0)}
SEEDS = ("retrosplenial", "somatosensory", "visual")
DARK = 1600                    # the camera's level without light: the lowest reference values are 1615 to 1971
SPECTRUM = 5990                # frames per spectrum; a shorter run (at least 5900) is padded with zeros
MIN_PIXELS = 5                 # a region needs this many mask pixels in a session (a choice)
PX = 0.08                      # mm per pixel of the common space
NETWORKS = {                   # the nine networks of Figure 3, by CCFv3 area
    "AC": ["ACAd", "ACAv"], "PL": ["PL"], "TA": ["TEa"], "M": ["MOp", "MOs"],
    "SS": ["SSp-bfd", "SSp-ul", "SSp-ll", "SSp-m", "SSp-n", "SSp-tr", "SSp-un", "SSs"],
    "V": ["VISp", "VISl", "VISal", "VISam", "VISpm", "VISpl", "VISli", "VISpor"],
    "PPA": ["VISa", "VISrl"], "RS": ["RSPagl", "RSPd", "RSPv"],
    "A": ["AUDd", "AUDp", "AUDpo", "AUDv"]}
# (x, y) in raw pixels of the front and back midline landmarks, read by eye from run 1
LANDMARKS = {
    "PV02_awake": ((260, 110), (247, 440)), "PV03_awake": ((256, 112), (255, 445)),
    "PV04_awake": ((395, 232), (85, 243)), "PV05_awake": ((403, 262), (80, 228)),
    "SLC02_anest": ((250, 108), (249, 438)), "SLC02_awake": ((263, 118), (258, 448)),
    "SLC03_anest": ((262, 88), (270, 418)), "SLC06_anest": ((245, 95), (255, 437)),
    "SLC06_awake": ((262, 115), (272, 460)), "SLC07_anest": ((232, 122), (225, 478)),
    "SLC07_awake": ((270, 78), (265, 435)), "SLC08_awake": ((250, 100), (260, 455)),
    "SLC09_anest": ((224, 130), (222, 475)), "SLC09_awake": ((250, 95), (252, 440)),
    "SLC10_anest": ((255, 125), (255, 450)), "SLC10_awake": ((255, 112), (252, 435)),
    "SLC11_anest": ((255, 72), (248, 425)), "SLC11_awake": ((255, 72), (250, 428)),
    "SLC12_anest": ((262, 82), (262, 432)), "SLC12_awake": ((245, 82), (240, 430)),
    "SLC13_anest": ((270, 88), (260, 430)), "SLC13_awake": ((258, 88), (242, 430)),
    "SOM09_awake": ((252, 108), (258, 458)), "SOM10_awake": ((221, 125), (235, 460)),
    "SOM11_awake": ((250, 118), (255, 465)), "SOM14_awake": ((276, 92), (263, 440)),
    "SOM15_awake": ((258, 122), (252, 458)), "VIP06_awake": ((243, 95), (246, 435)),
    "VIP09_awake": ((250, 128), (250, 465)), "VIP11_awake": ((262, 118), (252, 460)),
    "VIP13_awake": ((280, 112), (272, 450)), "VIP14_awake": ((252, 105), (245, 438)),
    "VIP15_awake": ((255, 135), (262, 475))}

_local = threading.local()


def fetch(url, start=None, n=None):
    """Bytes of a URL, or of a range of it, with retries. A failure is raised."""
    if not hasattr(_local, "pool"):
        _local.pool = urllib3.PoolManager(maxsize=2, retries=False,
                                          timeout=urllib3.Timeout(connect=15, read=60))
    head = {} if start is None else {"Range": f"bytes={start}-{start + n - 1}"}
    for k in range(6):
        try:
            r = _local.pool.request("GET", url, headers=head)   # read in one piece
            if r.status in (200, 206) and (n is None or len(r.data) == n):
                return r.data
        except urllib3.exceptions.HTTPError:
            pass
        time.sleep(0.5 * 2 ** k)
    raise IOError(f"could not read {url} at {start}")


# ---------------------------------------------------------------- the archive

def assets():
    """{session: S3 URL} of the pinned version; a session is '<subject>_<awake|anest>'."""
    r = requests.get(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/",
                     params={"page_size": 200}, timeout=60)
    r.raise_for_status()

    def url(a):
        u = requests.head(f"{API}/assets/{a['asset_id']}/download/", timeout=60)
        u.raise_for_status()
        m = re.match(r"sub-(\w+)/sub-\w+_ses-(\w+)_ophys", a["path"])
        return f"{m[1]}_{m[2]}", (u.headers["location"].split("?")[0], a["size"])
    with ThreadPoolExecutor(8) as ex:
        return dict(sorted(ex.map(url, r.json()["results"])))


def session_info(url):
    """Every imaging series of a file (shape, chunks, rate, start), and its metadata."""
    f = h5py.File(remfile.File(url), "r")
    series = {}
    for n, g in f["acquisition"].items():
        m = re.fullmatch(r"onePhotonSeries_run-(\d+)_part-(\d+)_desc-(cyan|uv)wavelength", n)
        d, s = g["data"], g["starting_time"]
        series[int(m[1]), int(m[2]), m[3]] = dict(
            frames=d.shape[0], shape=d.shape[1:], chunks=d.chunks, dtype=str(d.dtype),
            unit=d.attrs["unit"], start=float(s[()]), rate=float(s.attrs["rate"]))
    plane = f["general/optophysiology/ImagingPlaneCyan"]
    return dict(series=series, subject={k: v[()].decode() for k, v in f["general/subject"].items()},
                grid_spacing=plane["grid_spacing"][()].tolist(),
                grid_unit=plane["grid_spacing"].attrs["unit"], indicator=plane["indicator"][()].decode(),
                session_start=f["session_start_time"][()].decode(),
                created=f["file_create_date"][0].decode(),
                processing=list(f["processing"]), stimulus=list(f["stimulus/presentation"]))


def complete_runs(info):
    """Full runs, in numerical order: parts 1 to 3 in both wavelengths, and at least 5900 frames
    (the paper's runs are 10 minutes, 6000 frames)."""
    k = info["series"]
    return [r for r in sorted({x[0] for x in k})
            if all((r, p, c) in k for p in (1, 2, 3) for c in ("cyan", "uv"))
            and min(sum(k[r, p, c]["frames"] for p in (1, 2, 3)) for c in ("cyan", "uv")) >= 5900]


# ---------------------------------------------------------------- reading HDF5 chunks in parallel

def _btree_address(url, dset):
    """Address of the chunk index of a dataset, from its object header (HDF5 format, version 1)."""
    parent = dset.parent
    b = fetch(url, parent.id.links.get_info(b"data").u, 4096)
    assert b[0] == 1
    blocks = [(b, 16, struct.unpack_from("<I", b, 8)[0])]
    while blocks:
        bb, p, size = blocks.pop(0)
        end = p + size
        while p + 8 <= end:
            kind, n = struct.unpack_from("<HH", bb, p)
            q = p + 8
            if kind == 8:
                assert (bb[q], bb[q + 1]) == (3, 2)
                return struct.unpack_from("<Q", bb, q + 3)[0]
            if kind == 16:
                o, l = struct.unpack_from("<QQ", bb, q)
                blocks.append((fetch(url, o, l), 0, l))
            p = q + n
    raise ValueError("no chunk index")


def chunk_table(url, dset, ex):
    """(offset in the array, address, size) of every chunk. h5py reads this index one node at a
    time, which takes minutes over a network; here a level's nodes are fetched together."""
    out, level = [], [_btree_address(url, dset)]
    while level:
        below = []
        for b in ex.map(lambda a: fetch(url, a, 4096), level):
            assert b[:4] == b"TREE"
            n, p = struct.unpack_from("<H", b, 6)[0], 24
            for _ in range(n):
                size, _f = struct.unpack_from("<II", b, p)
                off = struct.unpack_from("<3Q", b, p + 8)
                addr, = struct.unpack_from("<Q", b, p + 40)
                below.append(addr) if b[5] else out.append((off, addr, size))
                p += 48
        level = below
    return out


def _coalesce(cs, gap=100_000, most=3 * 2 ** 20):
    groups = []
    for c in sorted(cs, key=lambda c: c[1]):
        g = groups[-1] if groups else None
        if g and c[1] - g[-1][1] - g[-1][2] < gap and c[1] + c[2] - g[0][1] < most:
            g.append(c)
        else:
            groups.append([c])
    return groups


def blocks(url, dset, need, ex, only=None, table=None):
    """Yield (first frame, frames as uint16) for each time block of chunks. Only the chunks that
    hold a pixel of the image `need` are read; the rest of the frame is 0."""
    T, Y, X = dset.shape
    ct, cy, cx = dset.chunks
    todo = {}
    for c in table or chunk_table(url, dset, ex):
        (t, y, x), _, _ = c
        if need[y:y + cy, x:x + cx].any() and (only is None or t <= only < t + ct):
            todo.setdefault(t, []).append(c)

    unshuffle = Shuffle(4)

    def read(buf, group, t0):
        a0 = group[0][1]
        raw = fetch(url, a0, group[-1][1] + group[-1][2] - a0)
        for (_, y, x), a, n in group:
            v = unshuffle.decode(isal_zlib.decompress(raw[a - a0:a - a0 + n]))
            v = np.frombuffer(v, "<f4").reshape(ct, cy, cx)
            # whole numbers from 0 to 65535, kept as uint16. Chunks are padded with NaN past the
            # last frame and column, which is left out
            nt, nx = min(ct, T - t0), min(cx, X - x)
            buf[:nt, y:y + cy, x:x + nx] = v[:nt, :, :nx]

    def start(t):
        buf = np.zeros((ct, -(-Y // cy) * cy, -(-X // cx) * cx), "u2")
        return t, buf, [ex.submit(read, buf, g, t) for g in _coalesce(todo[t])]
    times = sorted(todo)
    ahead = [start(t) for t in times[:3]]
    for i in range(len(times)):
        t, buf, fut = ahead.pop(0)
        for f in fut:
            f.result()
        if i + 3 < len(times):
            ahead.append(start(times[i + 3]))
        yield t, buf[:min(ct, T - t), :Y, :X]


# ---------------------------------------------------------------- the atlas (O1 b)

ANNOTATION = ("https://download.alleninstitute.org/informatics-archive/current-release/mouse_ccf/"
              "annotation/ccf_2017/annotation_25.nrrd")
ONTOLOGY = "https://api.brain-map.org/api/v2/structure_graph_download/1.json"


def load_atlas():
    """The 2D atlas in the common space: a dorsal projection of the CCFv3 annotation.

    Each column of voxels takes the area of its first labelled voxel from above, if that is in the
    isocortex. Layers are merged into areas. Regions are the areas of the nine networks, in each
    hemisphere (left first), as '<area>-L' and '<area>-R'."""
    b = fetch(ANNOTATION)
    i = b.index(b"\n\n")
    size = [int(v) for v in re.search(rb"sizes: ([\d ]+)", b[:i])[1].split()]
    vol = np.frombuffer(gzip.decompress(b[i + 2:]), "<u4").reshape(size, order="F")
    top = np.argmax(vol > 0, 1)
    ids = np.take_along_axis(vol, top[:, None], 1)[:, 0]
    names = {}

    def walk(n, inside):
        inside = inside or n["acronym"] == "Isocortex"
        if inside:
            names[n["id"]] = re.sub(r"\d(/\d)?[ab]?$", "", n["acronym"])
        for c in n["children"]:
            walk(c, inside)
    import json
    walk(json.loads(fetch(ONTOLOGY))["msg"][0], False)
    u, inv = np.unique(ids, return_inverse=True)
    area = np.array([names.get(v, "") for v in u])[inv].reshape(ids.shape)
    mid = area.shape[1] / 2
    centre = area[:, int(mid) - 8:int(mid) + 8] != ""       # within 0.2 mm of the midline
    rows = np.flatnonzero(centre.mean(1) > 0.5)
    front, back = rows[0] * 0.025, (rows[-1] + 1) * 0.025   # mm from the front of the volume
    ap = np.arange(1.0, 10.2, PX)
    ml = np.arange(PX / 2 - 5.6, 5.6, PX)                   # mm from the midline, negative left
    lab = area[np.round(ap / 0.025).astype(int)][:, np.round(ml / 0.025 + mid - 0.5).astype(int)]
    side = np.where(ml < 0, "L", "R")
    net_of = {a: n for n, v in NETWORKS.items() for a in v}
    found = [a for v in NETWORKS.values() for a in v if (lab == a).any()]
    regions = [f"{a}-{s}" for s in "LR" for a in found]
    mask = lab != ""
    flat = lab[mask]
    fside = np.broadcast_to(side, lab.shape)[mask]
    member = np.stack([(flat == r[:-2]) & (fside == r[-1]) for r in regions])
    yy, xx = np.nonzero(mask)
    seeds = {}
    for s, areas in zip(SEEDS, (NETWORKS["RS"], ["SSp-bfd"], ["VISp"])):
        m = np.isin(flat, areas) & (fside == "L")
        cy, cx = yy[m].mean(), xx[m].mean()
        inside = np.flatnonzero(m)                          # the region's pixel nearest its centroid
        px = inside[np.argmin((yy[m] - cy) ** 2 + (xx[m] - cx) ** 2)]
        homologue = np.isin(flat, areas) & (fside == "R")
        seeds[s] = dict(pixel=int(px), region=m, homologue=homologue)
    return dict(label=lab, mask=mask, ap=ap, ml=ml, front=front, back=back, regions=regions,
                network=[net_of[r[:-2]] for r in regions], member=member, seeds=seeds,
                pix_area=flat, pix_side=fside, pix_ap=ap[yy], pix_ml=ml[xx])


def to_image(atlas, landmarks):
    """2 x 3 matrix from common-space pixel (column, row) to raw image (x, y)."""
    (ax, ay), (bx, by) = landmarks
    k = complex(bx - ax, by - ay) / (1j * (atlas["back"] - atlas["front"]))   # raw pixels per mm
    a, b = k.real * PX, k.imag * PX
    M = np.array([[a, -b, 0], [b, a, 0]])
    c0 = (0 - atlas["ml"][0]) / PX
    r0 = (atlas["front"] - atlas["ap"][0]) / PX
    M[:, 2] = np.array([ax, ay]) - M[:, :2] @ [c0, r0]
    return M


# ---------------------------------------------------------------- motion

class Rigid:
    """Rigid displacement of frames from a reference, by iterated linear least squares, with a
    gain and an offset free. Works on 4 x 4 binned images inside a mask."""

    def __init__(self, ref, mask):
        self.ref = cv2.GaussianBlur(ref.astype("f4"), (0, 0), 1.5)
        gy, gx = np.gradient(self.ref)
        h, w = ref.shape
        self.c = ((w - 1) / 2, (h - 1) / 2)
        y, x = np.mgrid[:h, :w]
        self.m = mask
        rot = gy * (x - self.c[0]) - gx * (y - self.c[1])
        A = np.stack([gx, gy, rot, self.ref, np.ones_like(self.ref)])[:, mask].astype("f8")
        self.s = np.linalg.norm(A, axis=1)
        self.P = np.linalg.pinv((A.T / self.s)).astype("f4")
        self.size = (w, h)

    def matrix(self, p):
        """reference (x, y) -> frame (x, y)"""
        c, s = np.cos(p[2]), np.sin(p[2])
        cx, cy = self.c
        return np.array([[c, -s, cx - c * cx + s * cy + p[0]], [s, c, cy - s * cx - c * cy + p[1]]])

    def __call__(self, frame, p=(0., 0., 0.), n=4):
        f = cv2.GaussianBlur(frame.astype("f4"), (0, 0), 1.5)
        p = np.array(p, float)
        for _ in range(n):
            w = cv2.warpAffine(f, self.matrix(p), self.size, flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                               borderMode=cv2.BORDER_REPLICATE)
            q = self.P @ w[self.m] / self.s
            d = q[:3] / q[3]
            p -= d
            if np.abs(d[:2]).max() < 0.005 and abs(d[2]) < 5e-5:
                break
        return p


def bin2(a):
    return cv2.resize(a, (a.shape[1] // 2, a.shape[0] // 2), interpolation=cv2.INTER_AREA)


def needed(atlas, M, margin=16):
    """The raw pixels under the atlas, with a margin for motion and filtering."""
    m = cv2.warpAffine(atlas["mask"].astype("u1"), M, (500, 512))
    return cv2.dilate(m, np.ones((2 * margin + 1,) * 2, "u1")) > 0


def _series(f, run, part, ch):
    return f[f"acquisition/onePhotonSeries_run-{run}_part-{part}_desc-{ch}wavelength/data"]


def reference(url, f, run, ex, need, tables=None):
    """Mean of the block of frames around the middle of the run's first file, per wavelength."""
    out = {}
    for ch in ("cyan", "uv"):
        d = _series(f, run, 1, ch)
        t = tables and tables[1, ch]
        out[ch] = next(iter(blocks(url, d, need, ex, d.shape[0] // 2, t)))[1].mean(0).astype("f4")
    return out


def relative_brightness(violet, M, atlas):
    """Violet brightness above the camera's dark level at each atlas pixel, over its median in five
    central areas, and the pixels inside the image, and those of them that are not saturated."""
    r, c = np.nonzero(atlas["mask"])
    x, y = M @ np.stack([c, r, np.ones(len(r))])
    inside = (x > 4) & (x < 495) & (y > 4) & (y < 507)
    v = cv2.warpAffine(cv2.blur(violet, (4, 4)), M, atlas["mask"].shape[::-1],
                       flags=cv2.WARP_INVERSE_MAP)[atlas["mask"]]
    centre = np.isin(atlas["pix_area"], ["MOp", "MOs", "SSp-ll", "RSPagl", "VISp"])
    return (v - DARK) / np.median(v[inside & centre] - DARK), inside, inside & (v < 60000)


def masks(violet, M, atlas):
    """Masks over the atlas pixels, from the violet reference image of the session's first run.

    The paper's masks were drawn by hand (Methods 5.4, Table 1) and are not deposited. "tissue"
    stands in for them. Bone, cement and skin are bright, and the surround is dark, so it takes the
    pixels from 0.25 to 1.8 times the median brightness of five central areas, opens them with a
    7-pixel disc, keeps the largest connected piece, which leaves out whatever lies beyond the bone,
    and fills its holes, which are vessels and specks. The bounds are an assumption, set by eye on
    the reference images. "strict" has an upper bound of 1.5."""
    rel, inside, unsaturated = relative_brightness(violet, M, atlas)
    out = {}
    for name, top in (("tissue", 1.8), ("strict", 1.5)):
        im = np.zeros(atlas["mask"].shape, "u1")
        im[atlas["mask"]] = inside & (rel > 0.25) & (rel < top)
        im = cv2.morphologyEx(im, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
        _, lab, st, _ = cv2.connectedComponentsWithStats(im, connectivity=4)
        im = (lab == 1 + np.argmax(st[1:, cv2.CC_STAT_AREA])).astype("u1")
        edges, _ = cv2.findContours(im, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
        cv2.drawContours(im, edges, -1, 1, -1)
        out[name] = (im[atlas["mask"]] > 0) & unsaturated
    return out


def moved(atlas, scale=1.0, back=0.0):
    """Another registration: for each atlas pixel, the atlas pixel whose signal it takes when the
    atlas is laid on the brain `scale` times larger about its centre and `back` mm further back.
    -1 where that is off the atlas."""
    mid = (atlas["front"] + atlas["back"]) / 2
    row = np.round((mid + (atlas["pix_ap"] - mid) * scale + back - atlas["ap"][0]) / PX).astype(int)
    col = np.round((atlas["pix_ml"] * scale - atlas["ml"][0]) / PX).astype(int)
    where = np.full(atlas["mask"].shape, -1)
    where[atlas["mask"]] = np.arange(atlas["mask"].sum())
    ok = (row >= 0) & (row < where.shape[0]) & (col >= 0) & (col < where.shape[1])
    out = np.full(len(row), -1)
    out[ok] = where[row[ok], col[ok]]
    return out


def pixels_used(masks, variants):
    """The atlas pixels whose series are kept: the mask, and the stricter one where it is a variant."""
    return masks["tissue"] | masks["strict"] if "strict" in variants else masks["tissue"]


def load_run(url, run, first_run, atlas, landmarks, variants, parts=(1, 2, 3), threads=12):
    """One run in the common space: {wavelength: time x pixel used}, and its motion."""
    f = h5py.File(remfile.File(url), "r")
    M = to_image(atlas, landmarks)
    need = needed(atlas, M)
    with ThreadPoolExecutor(threads) as ex, ThreadPoolExecutor(24) as small_reads:
        keys = [(part, ch) for part in parts for ch in ("cyan", "uv")]
        series = [_series(f, run, *k) for k in keys]
        with ThreadPoolExecutor(6) as six:
            tables = dict(zip(keys, six.map(lambda d: chunk_table(url, d, small_reads), series)))
        ref = reference(url, f, run, ex, need, tables)
        base = ref if run == first_run else reference(url, f, first_run, ex, need)
        # the atlas mask in 4 x 4 binned raw space
        m = cv2.warpAffine(atlas["mask"].astype("u1"), M, (500, 512))
        m4 = m[1::4, 1::4][:128, :125] > 0
        small = {c: bin2(bin2(ref[c])) for c in ref}
        # the run's reference to the session's first run, on the violet image
        shift = np.zeros(3)
        if run != first_run:
            shift = Rigid(bin2(bin2(base["uv"])), m4)(small["uv"], n=30)
        R = Rigid(small["cyan"], m4)
        out, motion, peak = {}, {}, None
        S = np.diag([0.25, 0.25, 1.0])                       # raw -> 4 x 4 binned pixel
        S[:2, 2] = -0.375
        M3 = S @ np.vstack([M, [0, 0, 1]])                   # common space -> binned, first run
        T0 = np.vstack([R.matrix(shift), [0, 0, 1]])
        size = atlas["mask"].shape[::-1]
        mask = masks(base["uv"], M, atlas)
        used, aligned = pixels_used(mask, variants), []
        for ch in ("cyan", "uv"):
            est = Rigid(small[ch], m4)
            T = sum(_series(f, run, part, ch).shape[0] for part in parts)
            X, P, p, i = np.empty((T, int(used.sum())), "f4"), np.empty((T, 3)), np.zeros(3), 0
            for part in parts:
                for _, fr in blocks(url, _series(f, run, part, ch), need, ex,
                                    table=tables[part, ch]):
                    for im in fr:
                        s = bin2(bin2(cv2.medianBlur(im, 5)).astype("f4"))
                        p = est(s, p)
                        A = np.vstack([est.matrix(p), [0, 0, 1]]) @ T0 @ M3
                        w = cv2.warpAffine(s, A[:2], size, flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP,
                                           borderMode=cv2.BORDER_REPLICATE)[atlas["mask"]]
                        X[i], P[i], i = w[used], p, i + 1
                        if ch == "cyan" and i % 20 == 0:
                            # likeness to the reference before and after, both smoothed as in Rigid
                            v = cv2.GaussianBlur(s, (0, 0), 1.5)
                            back = cv2.warpAffine(v, est.matrix(p), est.size, borderMode=cv2.BORDER_REPLICATE,
                                                  flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
                            aligned.append([np.corrcoef(z[m4], est.ref[m4])[0, 1] for z in (v, back)])
            out[ch], motion[ch] = X, P
    return out, dict(motion=motion, shift=shift, reference=ref, masks=mask, aligned=np.array(aligned))


# ---------------------------------------------------------------- temporal steps

def bleach_fit(mean):
    """expRegression: a * exp(-b x) + c with x = exp(u), u falling from 1 to -1 over the run,
    scaled to a minimum of 1."""
    x = np.exp(np.linspace(1, -1, len(mean)))

    def g(t, a, b, c):
        return a * np.exp(-b * t) + c
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        p, _ = curve_fit(g, x, mean, p0=(1, 1e-6, 1), maxfev=10000)
    y = g(x, *p)
    return y / y.min()


def regress(blue, uv, mask):
    """Photobleach correction, then violet regression (twoWavelengthRegression). Time x pixel. The
    bleach curve is fitted to the mean over the pixels of `mask`, the brain mask, as in the code.
    Overwrites its inputs. Also returned: each pixel's variance before and after the regression."""
    n = len(blue)
    if len(uv) >= n:
        uv = uv[:n]
    else:
        uv = np.concatenate([uv, np.repeat(uv[-1:], n - len(uv), 0)])
    fb, fu = (bleach_fit(a[:, mask].mean(1, dtype="f8")).astype("f4") for a in (blue, uv))
    mb, mu = blue.mean(0, dtype="f8"), uv.mean(0, dtype="f8")
    blue /= fb[:, None]
    uv /= fu[:, None]
    before = blue.var(0, dtype="f8")
    # the mean of the removed trend is added back before the slope, without intercept, is fitted
    cb, cu = mb - blue.mean(0, dtype="f8"), mu - uv.mean(0, dtype="f8")
    sbu = np.einsum("tp,tp->p", uv, blue, dtype="f8") + n * (cu * (mb - cb) + cb * (mu - cu) + cu * cb)
    suu = np.einsum("tp,tp->p", uv, uv, dtype="f8") + n * (2 * cu * (mu - cu) + cu ** 2)
    beta = (sbu / suu).astype("f4")
    uv *= beta
    blue -= uv
    return blue, beta, (fb.max(), fu.max()), np.stack([before, blue.var(0, dtype="f8")])


def bandpass(x, band, kind):
    """O4: kind 'a', order 10 forward (as bandpassFilt); 'b', order 2 forward and backward."""
    w = np.array(BANDS[band]) / (FS / 2)
    if kind == "a":
        return sosfilt(butter(10, w, "bandpass", output="sos"), x, axis=0)
    return sosfiltfilt(butter(2, w, "bandpass", output="sos"), x, axis=0)


def _filtered(x, band, kind, step=1500):
    out = np.empty(x.shape, "f4")
    for i in range(0, x.shape[1], step):
        out[:, i:i + step] = bandpass(x[:, i:i + step].astype("f8"), band, kind)
    return out


def _corr(a, X, sx=None):
    """Covariance and correlation of each column of a with each column of X."""
    a = a - a.mean(0)
    cov = (a.T @ X - a.sum(0)[:, None] * X.mean(0)) / len(X)
    sx = X.std(0) if sx is None else sx
    return cov, cov / a.std(0)[:, None] / sx


VARIANTS = ("main", "dff", "filter_b", "gsr_after", "strict", "larger", "smaller", "back")
MOVES = {"larger": dict(scale=1.05), "smaller": dict(scale=0.95), "back": dict(back=0.24)}


def region_weights(atlas, mask, frame):
    """Region x pixel weights that average each region's mask pixels; NaN rows where a region
    has fewer than MIN_PIXELS."""
    w = (atlas["member"] & mask)[:, frame].astype("f4")
    n = w.sum(1, keepdims=True)
    return np.where(n >= MIN_PIXELS, w / np.maximum(n, 1), 0).astype("f4"), n[:, 0] >= MIN_PIXELS


def seed_pixel(atlas, seed, tissue):
    """The seed region's centroid, or its nearest tissue pixel in the region where the centroid is
    not on tissue; -1 where the whole region is off it."""
    s = atlas["seeds"][seed]
    k = np.flatnonzero(s["region"] & tissue)
    if not len(k):
        return -1
    d = np.hypot(atlas["pix_ap"][k] - atlas["pix_ap"][s["pixel"]],
                 atlas["pix_ml"][k] - atlas["pix_ml"][s["pixel"]])
    return int(k[np.argmin(d)])


def summarise(x, f0, atlas, masks, variants=VARIANTS):
    """Connectomes, seed maps and spectra of one run, for each reading of O3, O4 and O5, each mask and
    each shift of the atlas. x is time x pixel used. Maps are on all atlas pixels, NaN off the mask."""
    half, used = len(atlas["regions"]) // 2, pixels_used(masks, variants)
    column = np.where(used, np.cumsum(used) - 1, -1)         # atlas pixel -> column of x
    out = {k: {} for k in ("conn", "conn_lr", "seed_r", "seed_cov", "seed_r_region", "power",
                           "has_region", "seed_offset_mm")}
    views = {}

    def view(name):
        """What a variant needs: its columns of x, its mask, region weights and seed pixels."""
        if name not in views:
            to = moved(atlas, **MOVES[name]) if name in MOVES else np.arange(len(used))
            m = masks[name if name in masks else "tissue"]
            m = (to >= 0) & m[to]
            w, ok = region_weights(atlas, m, m)
            views[name] = dict(cols=column[to[m]], mask=m, w=w, ok=ok, n=(atlas["member"] & m).sum(1),
                               at=[seed_pixel(atlas, s, m) for s in SEEDS])
        return views[name]

    def corr(ts):
        with np.errstate(all="ignore"):
            return np.corrcoef(ts.T).astype("f4")

    def to_map(v, mask):
        m = np.full((len(v), len(used)), np.nan, "f4")
        m[:, mask] = v
        return m

    def keep(name, band, y, g, beta):
        v = view(name)
        y = y[:, v["cols"]] - np.outer(g, beta[v["cols"]]).astype("f4")
        ok, half_n = v["ok"], np.where(v["ok"], v["n"], 0)
        ts = y @ v["w"].T
        ts[:, ~ok] = np.nan
        out["conn"][name, band], out["has_region"][name] = corr(ts), ok
        # O2 b: each region averaged over the hemispheres, by pixel count
        both = np.nan_to_num(ts) * half_n
        with np.errstate(all="ignore"):
            out["conn_lr"][name, band] = corr((both[:, :half] + both[:, half:]) / (half_n[:half] + half_n[half:]))
        place = np.cumsum(v["mask"]) - 1
        cov, r = _corr(y[:, place[v["at"]]], y)
        off = np.array(v["at"]) < 0                            # the seed's region is off the mask: no map
        cov[off], r[off] = np.nan, np.nan
        out["seed_cov"][name, band], out["seed_r"][name, band] = (to_map(z, v["mask"]) for z in (cov, r))
        if name == "main":
            reg = np.stack([atlas["seeds"][s]["region"][v["mask"]] for s in SEEDS]).astype("f4")
            out["seed_r_region"][name, band] = to_map(_corr(y @ reg.T, y)[1], v["mask"])

    def gsr(y, m):
        g = y[:, m].mean(1)
        g = g - g.mean()
        return g, (g @ y) / (g @ g)
    x -= x.mean(0)
    tis = masks["tissue"][used]
    whole = {k: gsr(x, masks[k][used]) for k in {"tissue", *(set(masks) & set(variants))}}
    g, beta = whole["tissue"]
    gd = (x[:, tis] / f0[tis]).mean(1)
    beta_d = (gd @ x) / (gd @ gd) / f0
    out["seed_offset_mm"] = [float(np.hypot(*(atlas[k][a] - atlas[k][atlas["seeds"][s]["pixel"]]
                                            for k in ("pix_ap", "pix_ml")))) for a, s in zip(view("main")["at"], SEEDS)]
    for band in BANDS:
        y = _filtered(x, band, "a")
        filt = lambda v, k="a": bandpass(v.astype("f8"), band, k).astype("f4")
        for name in variants:
            if name in ("main", *MOVES):
                keep(name, band, y, filt(g), beta)
            elif name in masks:                                # its own global signal too
                keep(name, band, y, filt(whole[name][0]), whole[name][1])
        if "gsr_after" in variants:
            keep("gsr_after", band, y, *gsr(y - y.mean(0), tis))
        if "dff" in variants:
            y /= f0
            keep("dff", band, y, filt(gd), beta_d)
        if "filter_b" in variants:
            y = _filtered(x, band, "b")
            keep("filter_b", band, y, filt(g, "b"), beta)
    # M9: spectra of each region, after a high-pass at 0.008 Hz (5 Hz is the Nyquist frequency)
    sos = butter(10, 0.008 / (FS / 2), "highpass", output="sos")

    def power(name, ts, ok):
        ts = sosfilt(sos, ts.astype("f8"), axis=0)[:SPECTRUM]
        ts[:, ~ok] = np.nan
        out["power"][name] = (np.abs(np.fft.rfft(ts, SPECTRUM, axis=0)) ** 2).astype("f4")

    def onto_columns(v):
        w = np.zeros((len(v["w"]), x.shape[1]), "f4")
        np.add.at(w, (slice(None), v["cols"]), v["w"])         # a moved atlas can take a pixel twice
        return w
    v = view("main")
    ok, w = v["ok"], onto_columns(v)
    wd = w / f0
    power("main", x @ w.T - np.outer(g, w @ beta), ok)
    power("dff", x @ wd.T - np.outer(gd, w @ beta_d), ok)
    power("no_gsr", x @ w.T, ok)
    for name in variants:
        if name in masks or name in MOVES:
            v, (h, b) = view(name), whole.get(name, whole["tissue"])
            w = onto_columns(v)
            power(name, x @ w.T - np.outer(h, w @ b), v["ok"])
    out["freq"] = np.fft.rfftfreq(SPECTRUM, 1 / FS)
    return out


def displacement(p):
    """Framewise displacement in mm: |dx| + |dy| + |rotation| x 4 mm, from 4 x 4 binned pixels."""
    d = np.abs(np.diff(p, axis=0))
    return (d[:, 0] + d[:, 1]) * PX + d[:, 2] * 4.0


def process(job):
    """Stream, preprocess and summarise one run. job = (session, url, run, first run, atlas, variants)."""
    cv2.setNumThreads(1)
    session, url, run, first, atlas, variants = job
    t = time.time()
    raw, info = load_run(url, run, first, atlas, LANDMARKS[session], variants)
    t_load = time.time() - t
    frames, f0, uv0 = {c: len(raw[c]) for c in raw}, raw["cyan"].mean(0), raw["uv"].mean(0)
    mask = info["masks"]
    tis = mask["tissue"][pixels_used(mask, variants)]
    glob = {c: raw[c][:, tis].mean(1) for c in raw}
    x, beta, bleach, var = regress(raw.pop("cyan"), raw.pop("uv"), tis)
    removed = float(np.median(1 - var[1, tis] / var[0, tis]))
    out = summarise(x, f0, atlas, mask, variants)
    fd = {c: displacement(info["motion"][c]) for c in ("cyan", "uv")}
    out.update(session=session, run=run, frames=frames, bleach=bleach, shift=info["shift"],
               fd_mean=float(fd["cyan"].mean()), fd_max=float(fd["cyan"].max()),
               motion=info["motion"]["cyan"], f0=f0, uv0=uv0, beta=beta, glob=glob,
               masks=mask, tissue=mask["tissue"], removed=removed, aligned=info["aligned"],
               reference=info["reference"]["uv"] if run == first else None,
               seconds=(t_load, time.time() - t))
    return out
