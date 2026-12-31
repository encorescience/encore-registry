"""Loading and first-level analysis for OpenNeuro ds000203 (Stephan-Otto et al. 2017, PLoS ONE,
doi:10.1371/journal.pone.0169551): encoding (run-01) and recall (run-02) fMRI of 26 participants.

Everything is read into memory from the pinned snapshot 00001; nothing is written to disk.

Where the parameters come from:

- Methods, "fMRI data preprocessing": realignment to the first image, transformation to SRI24 space
  with an EPI template as target, 8 mm smoothing, no slice-timing correction.
- Methods, "fMRI data analysis": four event types set by the response at recall, canonical HRF with
  its time derivative, six motion parameters, 200 s high-pass filter, AR(1).
- Results, paragraph 2: missed responses are not modelled.
- Methods, "fMRI data acquisition": the first seven volumes of each run were discarded. See
  DROP_VOLUMES.
- The claims file: the 3 mm grid, the readings O1 (event duration 0 or 3.5 s) and O2 (SRI24 or MNI
  template).
- Assumption, EVENT_SHIFT: the event times are used 4 s earlier than the files give them, as if two
  volumes were missing before the first stored one. The images fit events of 3.5 s best there, and
  impulses 1 to 3 s earlier (the notebook's cell `finding-event-clock`), so the size of the shift is
  not settled, and it is not the best one for the impulse model that decides. The analysis with other
  shifts, and with the times as given, is run as well.
- Assumption, DROP_VOLUMES: five, which with the two taken as missing makes the seven of the Methods.
  A variant keeps the paper's 263 volumes.
- Standard choices that cannot change a result: SPM8's defaults, named in spmlike.py.
"""

from __future__ import annotations

import os

os.environ.setdefault("OMP_NUM_THREADS", "1")       # one thread per process: runs go in parallel
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import gzip
import io
import json
import tarfile
import time
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor
from multiprocessing import get_context

import nibabel as nib
import numpy as np
import pandas as pd

import spmlike as spm

DATASET, SNAPSHOT = "ds000203", "00001"             # openneuro:ds000203/00001
TASK = "visualimageryfalsememory"
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 27)]
TR = 2.0
STIMULUS_S = 3.5                                    # Methods, Encoding and Recall
SMOOTHING_MM = 8.0
HIGHPASS_S = 200.0
EVENT_SHIFT = -4.0                                  # seconds added to the files' onsets (assumption)
DROP_VOLUMES = 5                                    # with the two missing ones, the seven of the Methods
CONDITIONS = {"hit": "PP", "omiss": "PW", "cor_rejec": "WW", "false_alarm": "WP"}
DESIGNS = {"impulse": (EVENT_SHIFT, 0.0), "3.5 s": (EVENT_SHIFT, STIMULUS_S),
           "impulse, times as given": (0.0, 0.0), "3.5 s, times as given": (0.0, STIMULUS_S)}
# Impulse models at other event shifts (s), fitted in SRI24 space only, to show what the shift decides.
OTHER_SHIFTS = (-6.0, -5.0, -3.0, -2.0)
SHIFT_DESIGNS = {f"impulse, {s:+.0f} s": (s, 0.0) for s in OTHER_SHIFTS}
KEPT_VOLUMES = 263                                  # Methods: 270 collected, the first seven discarded

# The grid of the paper's printed SRI24 coordinates: x = 3k, y = 3k + 2, z = 3k + 2 mm.
GRID = [np.arange(-78, 79, 3.0), np.arange(-112, 78, 3.0), np.arange(-70, 87, 3.0)]
GRID_AFFINE = np.array([[3, 0, 0, -78], [0, 3, 0, -112], [0, 0, 3, -70], [0, 0, 0, 1.0]])
GRID_SHAPE = tuple(len(a) for a in GRID)

SPM_TEMPLATES = f"https://raw.githubusercontent.com/spm/spm8/{spm.SPM8_COMMIT}/templates/"
SPM_PRIORS = SPM_TEMPLATES.replace("templates/", "apriori/")
SRI24_COMMIT = "1910b84536976ba5c72498ac19a6ebca40d8d943"
SRI24_FILES = f"https://raw.githubusercontent.com/muschellij2/sri24/{SRI24_COMMIT}/inst/extdata/"
AAL_ARCHIVE = "https://www.gin.cnrs.fr/wp-content/uploads/aal_for_SPM12.tar.gz"
# The atlas files put 0 at the image corner; the paper's coordinates have an origin inside the
# brain. This offset (mm) is the one at which the atlas gives the paper's printed peaks the labels
# the paper gives them most often (37 of 41; the notebook shows the count).
SRI24_ORIGIN = np.array([-120.0, 130.0, 68.0])


# ---------------------------------------------------------------------------------------------
# Reading
# ---------------------------------------------------------------------------------------------
def fetch(url, tries=6):
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(url, timeout=120) as response:
                return response.read()
        except Exception:
            if attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))


def list_files():
    """filename -> {size, id, urls} for the pinned snapshot."""
    query = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             '{ filename size annexed id urls } } }' % (DATASET, SNAPSHOT))
    request = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": query}).encode(),
                                     {"Content-Type": "application/json"})
    listing = json.loads(fetch(request))["data"]["snapshot"]["files"]
    return {f["filename"]: f for f in listing if f["urls"]}


def run_name(subject, run, kind):
    return f"{subject}/func/{subject}_task-{TASK}_run-{run}_{kind}"


def read_participants(files):
    table = pd.read_csv(io.BytesIO(fetch(files["participants.tsv"]["urls"][0])), sep="\t", na_values=[" "])
    return table.set_index("participant_id")


def read_events(files):
    """(subject, run) -> events table."""
    keys = [(s, r) for s in SUBJECTS for r in ("01", "02")]
    with ThreadPoolExecutor(8) as pool:
        raw = list(pool.map(lambda k: fetch(files[run_name(*k, "events.tsv")]["urls"][0]), keys))
    return {k: pd.read_csv(io.BytesIO(b), sep="\t") for k, b in zip(keys, raw)}


def nifti(raw):
    return nib.Nifti1Image.from_bytes(gzip.decompress(raw) if raw[:2] == b"\x1f\x8b" else raw)


def read_header(files, subject, run):
    """The NIfTI header of a run, from the first bytes of the file."""
    request = urllib.request.Request(files[run_name(subject, run, "bold.nii.gz")]["urls"][0], headers={"Range": "bytes=0-4095"})
    start = zlib.decompressobj(31).decompress(fetch(request))
    return nib.Nifti1Header.from_fileobj(io.BytesIO(start[:348]), check=False)


def read_bold(files, subject, run):
    image = nifti(fetch(files[run_name(subject, run, "bold.nii.gz")]["urls"][0]))
    return np.asanyarray(image.dataobj).astype(np.float32), image.affine


# ---------------------------------------------------------------------------------------------
# Templates and atlases
# ---------------------------------------------------------------------------------------------
def load_templates():
    """The two normalisation targets (O2) and their label maps on the 3 mm grid.

    MNI: SPM8's EPI template and the AAL labels of Tzourio-Mazoyer et al. SRI24: the SRI24 atlas has
    no EPI image, so SPM8's EPI template is moved into SRI24 space by normalising SPM8's grey matter
    map to the SRI24 grey matter map (`sn` maps SRI24 positions to MNI). Labels are the TZO
    parcellation. The regularisation of 10 for this one warp was chosen by how well the two label
    maps then overlap, before any result was computed."""
    epi, grey = nifti(fetch(SPM_TEMPLATES + "EPI.nii")), nifti(fetch(SPM_PRIORS + "grey.nii"))
    sri_grey = nifti(fetch(SRI24_FILES + "pbmap_GM.nii.gz"))
    tzo = nifti(fetch(SRI24_FILES + "tzo116plus.nii.gz"))
    names = {}
    for line in fetch(SRI24_FILES + "SRI24-tzo116plus.txt").decode().splitlines():
        part = line.split()
        if len(part) > 1 and part[0].isdigit():
            names[int(part[0])] = part[1]
    data = lambda image: np.asanyarray(image.dataobj).astype(float).reshape(image.shape[:3])

    axes = [np.arange(-90, 91, 2.0), np.arange(-126, 91, 2.0), np.arange(-68, 85, 2.0)]
    affine = np.diag([2.0, 2.0, 2.0, 1.0]); affine[:3, 3] = [a[0] for a in axes]
    grid = np.stack(np.meshgrid(*axes, indexing="ij")).reshape(3, -1)
    target = _read_at(spm.smooth(data(sri_grey), 8.0, sri_grey.affine), sri_grey.affine, grid + SRI24_ORIGIN[:, None])
    target = target.reshape([len(a) for a in axes])
    sn = spm.normalise(data(grey), grey.affine, target, affine, fwhm_source=0.0, sep=8.0, reg=10.0, prior="imni")
    epi_sri = _read_at(data(epi), None, spm.warp_grid(sn, axes).reshape(3, -1)).reshape(target.shape)
    # Rounded, so that differences of 1e-12 between machines or thread counts do not reach the fits.
    epi_sri = np.round(epi_sri, 6)

    fine = np.stack(np.meshgrid(*GRID, indexing="ij")).reshape(3, -1)
    sri_labels = _labels_at(data(tzo), tzo.affine, fine + SRI24_ORIGIN[:, None])
    with tarfile.open(fileobj=io.BytesIO(fetch(AAL_ARCHIVE)), mode="r:gz") as archive:
        member = {m.name.split("/")[-1]: m for m in archive.getmembers()}
        aal = nib.Nifti1Image.from_bytes(archive.extractfile(member["ROI_MNI_V4.nii"]).read())
        aal_names = {}
        for line in archive.extractfile(member["ROI_MNI_V4.txt"]).read().decode("latin-1").splitlines():
            part = line.split()
            if len(part) >= 3:
                aal_names[int(part[2])] = part[1]
    return {"SRI24": {"template": epi_sri, "affine": affine, "labels": sri_labels.reshape(GRID_SHAPE), "names": names, "sn": sn},
            "MNI": {"template": data(epi), "affine": epi.affine, "names": aal_names,
                    "labels": _labels_at(data(aal), aal.affine, fine).reshape(GRID_SHAPE)}}


def _read_at(volume, affine, mm):
    vox = mm if affine is None else spm.apply(np.linalg.inv(affine), mm)
    ok = spm.inside(vox, volume.shape)
    out = np.zeros(mm.shape[1])
    out[ok] = spm.sample(volume, vox[:, ok])
    return out


def _labels_at(volume, affine, mm):
    vox = np.round(spm.apply(np.linalg.inv(affine), mm)).astype(int)
    ok = spm.inside(vox, volume.shape)
    out = np.zeros(mm.shape[1], int)
    out[ok] = volume[tuple(vox[:, ok])]
    return out


def sri24_to_mni(templates, mm):
    """MNI positions (mm) of 3 x N SRI24 positions, through the template warp."""
    sn = templates["SRI24"]["sn"]
    mni_affine = templates["MNI"]["affine"]           # SPM's templates and priors share a grid
    return np.concatenate([spm.apply(mni_affine, spm.warp_grid(sn, [[p] for p in point]).reshape(3, 1))
                           for point in np.asarray(mm, float).T], 1)


# ---------------------------------------------------------------------------------------------
# One run, from the archive to condition estimates
# ---------------------------------------------------------------------------------------------
def design(events, shift, duration, n_scans, drop):
    """[(event type, canonical and derivative columns)] for the scans kept, and the trial counts.
    Missed responses are not modelled."""
    out, counts = [], {}
    for label, name in CONDITIONS.items():
        onsets = events.onset[events.event_type == label].values
        counts[name] = len(onsets)
        if len(onsets):
            out.append((name, spm.event_regressors(onsets + shift, duration, n_scans, TR)[drop:]))
    return out, counts


def process_run(files, events, templates, subject, run, designs=None, drop=DROP_VOLUMES):
    """Realign, normalise to each template, smooth and fit each design. Returns, per template, the
    voxels analysed (SPM's implicit mask: above 0.8 of the global mean in every volume) and the
    canonical estimates of each event type in percent of the global mean. `drop` is the number of
    stored volumes left out at the start; None leaves out as many as keep the paper's 263 (DROP_VOLUMES
    in the one run with fewer)."""
    designs = designs or {**DESIGNS, **SHIFT_DESIGNS}
    data, affine = read_bold(files, subject, run)
    n_all = data.shape[3]
    if drop is None:
        drop = n_all - KEPT_VOLUMES if n_all >= KEPT_VOLUMES else DROP_VOLUMES
    head = data.mean(3)
    head = head > 0.8 * spm.spm_global(head)
    signal = data[head].mean(0)                      # of all stored volumes, for the quality check
    data = data[..., drop:]
    motion = spm.realign(data, affine)
    inverse = np.linalg.inv(affine)
    transforms = [inverse @ spm.spm_matrix(p) @ affine for p in motion]
    mean = np.zeros(data.shape[:3])
    grid = np.stack(np.meshgrid(*[np.arange(n) for n in data.shape[:3]], indexing="ij")).reshape(3, -1).astype(float)
    for t in range(0, data.shape[3], 4):             # mean of the realigned series, every fourth volume
        mean += _read_at(data[..., t], None, spm.apply(transforms[t], grid)).reshape(mean.shape)
    confounds = motion - motion.mean(0)
    result = {"subject": subject, "run": run, "n_volumes": n_all, "dropped": drop, "motion_mm": float(np.ptp(motion[:, :3], axis=0).max()),
              "signal": 100 * signal / np.median(signal),
              "spaces": {}}
    fits = {name: design(events[subject, run], *spec, n_all, drop) for name, spec in designs.items()}
    result["trials"] = next(iter(fits.values()))[1]
    for space, target in templates.items():
        sn = spm.normalise(mean, affine, target["template"], target["affine"])
        positions = spm.warp_grid(sn, GRID).reshape(3, -1)
        series = np.empty((data.shape[3], positions.shape[1]), np.float32)
        level = np.empty(data.shape[3])
        for t in range(data.shape[3]):
            vol = _read_at(data[..., t], None, spm.apply(transforms[t], positions)).reshape(GRID_SHAPE)
            vol = spm.smooth(vol.astype(np.float32), SMOOTHING_MM, GRID_AFFINE)
            level[t] = spm.spm_global(vol)
            series[t] = vol.ravel()
        mask = (series > 0.8 * level[:, None]).all(0)
        y = series[:, mask] * (100 / level.mean())
        entry = {"voxels": np.flatnonzero(mask), "fit": sn["correlation"], "betas": {}, "ar": {},
                 "mean": (series.mean(0) / level.mean()).astype(np.float16)}
        for name, (columns, _) in fits.items():
            if name in SHIFT_DESIGNS and space != "SRI24":
                continue
            beta, _, ar, _ = spm.fit_first_level(y.astype(float), columns, confounds, TR, HIGHPASS_S)
            entry["betas"][name], entry["ar"][name] = beta, ar
        result["spaces"][space] = entry
    return result


_shared = {}


def _worker(key):
    return process_run(_shared["files"], _shared["events"], _shared["templates"], *key, **_shared["options"])


def process_all(files, events, templates, keys, processes=4, **options):
    """process_run over (subject, run) keys in parallel processes; options go to process_run."""
    _shared.update(files=files, events=events, options=options, templates={
        s: {k: t[k] for k in ("template", "affine")} for s, t in templates.items()})
    with get_context("fork").Pool(processes) as pool:
        return {(r["subject"], r["run"]): r for r in pool.imap_unordered(_worker, keys)}


# ---------------------------------------------------------------------------------------------
# Do the images share the clock of the events?
# ---------------------------------------------------------------------------------------------
SHIFTS = np.arange(-16, 17, 1.0)


def clock_curve(files, events, subject, run, more, less, shifts=SHIFTS):
    """T as a function of a shift of all event times, for two questions asked of one run.

    "contrast": T between two sets of event types (pictures against words at encoding; "with
    picture" against "without picture" answers at recall). It varies from trial to trial without a
    pattern, so, unlike the response to any event, it cannot repeat at the trial interval.
    "all trials": T of all answered trials together against the baseline. This response is much
    stronger, and the varied trial intervals (5.4 to 8.0 s) tell a shift from the same shift plus one trial.

    Both are fitted with events of 3.5 s, the time an item was shown, and again ("..., impulse") with
    impulses. An event of 3.5 s has its middle 1.75 s after its onset, so the best shift of an impulse
    is later by about that much, and the shift found depends on how long the response is taken to last.

    Voxels: the posterior 30% of the head in native space, smoothed by 8 mm; the value is the mean T
    of the 100 highest voxels at each shift, which is above zero by selection, so only its peak
    against the other shifts means something."""
    data, affine = read_bold(files, subject, run)
    motion, mean = spm.realign(data, affine), data.mean(3)
    mask = mean > 0.8 * spm.spm_global(mean)
    y_mm = spm.apply(affine, np.argwhere(mask).T.astype(float))[1]
    back = y_mm < np.percentile(y_mm, 30)
    y = np.stack([spm.smooth(data[..., t], SMOOTHING_MM, affine)[mask][back] for t in range(data.shape[3])]).astype(float)
    n = len(y)
    q = np.linalg.qr(np.hstack([motion, spm.highpass_basis(n, TR, HIGHPASS_S), np.ones((n, 1))]))[0]
    y -= q @ (q.T @ y)
    table = events[subject, run]
    out = {}
    questions = (("contrast", (more, less), np.array([1.0, -1.0])), ("all trials", ([*more, *less],), np.array([1.0])))
    for (name, sets, c), duration in ((q_, d) for d in (STIMULUS_S, 0.0) for q_ in questions):
        values = []
        for shift in shifts:
            x = np.stack([spm.event_regressors(table.onset[table.event_type.isin(kinds)] + shift, duration, n, TR)[:, 0]
                          for kinds in sets], 1)
            x -= q @ (q.T @ x)
            pinv = np.linalg.pinv(x)
            beta = pinv @ y
            variance = ((y - x @ beta) ** 2).sum(0) / (n - q.shape[1] - x.shape[1])
            t = (c @ beta) / np.sqrt(variance * (c @ pinv @ pinv.T @ c))
            values.append(np.sort(t)[-100:].mean())
        out[name if duration else name + ", impulse"] = np.array(values)
    return out


def _clock_worker(key):
    return clock_curve(_shared["files"], _shared["events"], *key)


def clock_curves(files, events, run, more, less, processes=4):
    """clock_curve for every participant: for each question, participants x shifts."""
    _shared.update(files=files, events=events)
    with get_context("fork").Pool(processes) as pool:
        curves = pool.map(_clock_worker, [(s, run, more, less) for s in SUBJECTS], chunksize=1)
    return {k: pd.DataFrame([c[k] for c in curves], index=SUBJECTS, columns=SHIFTS) for k in curves[0]}


# ---------------------------------------------------------------------------------------------
# Does the normalisation find a known deformation?
# ---------------------------------------------------------------------------------------------
def normalisation_test(template, affine, seed, size_mm=4.0):
    """Deforms SPM8's EPI template by a known affine and smooth warp, resamples it on the grid of the
    study's images with noise, normalises it with spm.normalise, and returns the distance (mm) between
    where each brain voxel of the template should be read and where it is read: before (the affine and
    warp left in, centres of mass matched) and after.

    The affine has a turn of up to 6 degrees, a shift of up to 10 mm and zooms of up to 10%; the warp
    is a sum of the lowest 4 x 4 x 4 cosines with an sd of `size_mm` per axis in the brain; the noise has
    an sd of 5% of the mean. These sizes are choices of this check and enter no result."""
    rng = np.random.default_rng(seed)
    p = np.concatenate([rng.uniform(-10, 10, 3), rng.uniform(-0.1, 0.1, 3), rng.uniform(0.9, 1.1, 3), np.zeros(3)])
    m = spm.spm_matrix(p)                            # template mm to source mm, before the warp
    shape = np.array(template.shape)
    vox = np.stack(np.meshgrid(*[np.arange(n) for n in shape], indexing="ij")).reshape(3, -1).astype(float)
    mm = spm.apply(affine, vox)
    brain = template.ravel() > 0.8 * spm.spm_global(template)
    basis = [spm.dct_basis(n, 4) for n in shape]
    warp = np.stack([np.einsum("abc,ia,jb,kc->ijk", rng.normal(size=(4, 4, 4)), *basis, optimize=True).ravel() for _ in range(3)])
    warp *= size_mm / warp[:, brain].std(1, keepdims=True)
    truth = spm.apply(m, mm + warp)                  # source position of each template voxel
    # The source image at y is the template at the x with truth(x) = y, found by fixed-point steps.
    src_affine = np.array([[3.75, 0, 0, -120], [0, 3.75, 0, -135], [0, 0, 5.0, -60], [0, 0, 0, 1.0]])
    src_shape = (64, 64, 26)
    grid = np.stack(np.meshgrid(*[np.arange(n) for n in src_shape], indexing="ij")).reshape(3, -1).astype(float)
    target = spm.apply(np.linalg.inv(m), spm.apply(src_affine, grid))
    x, inverse = target.copy(), np.linalg.inv(affine)
    for _ in range(30):
        at = np.clip(spm.apply(inverse, x), 0, shape[:, None] - 1.001)
        x = target - np.stack([spm.sample(w.reshape(template.shape), at) for w in warp])
    image = _read_at(template, affine, x).reshape(src_shape)
    image = image + rng.normal(0, 0.05 * spm.spm_global(template), src_shape)
    sn = spm.normalise(image, src_affine, template, affine)
    axes = [affine[i, i] * np.arange(n) + affine[i, 3] for i, n in enumerate(shape)]
    found = spm.apply(src_affine, spm.warp_grid(sn, axes).reshape(3, -1))
    in_view = spm.inside(spm.apply(np.linalg.inv(src_affine), truth), src_shape) & brain
    offset = (truth - mm)[:, in_view].mean(1, keepdims=True)
    return (np.linalg.norm((mm + offset - truth)[:, in_view], axis=0), np.linalg.norm((found - truth)[:, in_view], axis=0),
            mm[:, in_view], sn["correlation"])
