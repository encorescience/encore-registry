"""Load the MID task of OpenNeuro ds004920 (snapshot 1.1.3) and the outside inputs of Wyngaarden et al. (2026).

Everything is read into memory from the address OpenNeuro gives for the file in the pinned snapshot.
Reaction times are only in the task logs (sourcedata/sub-*/run-*_output.mat). Condition codes come from
sourcedata/timing/run1.mat and run2.mat; 1 to 5 are Large Gain, Large Loss, Small Gain, Small Loss and
Neutral (code/generate_RTs.ipynb, cell 2, of the paper's repository; the notebook checks it against the
events files).
"""
import io
import re
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from scipy import ndimage
from scipy.io import loadmat

from mid_fmri import GRID_AFFINE, GRID_SHAPE, MODELS, fetch, nifti

DATASET, VERSION = "ds004920", "1.1.3"
GITHUB = "https://raw.githubusercontent.com/DVS-Lab/"
CODE = GITHUB + "istart-mid-clean/e546e42c7f30e50c6e9a97d669fb35f4d2de2f18/"
LAB_MASK = GITHUB + "istart-mid/b401995a113d51e9f092a32f6840baa124b81408/masks/seed-VS.nii.gz"
LAB_MASK_THR5 = GITHUB + "istart-sharedreward/cfea792cea2e2270376141d30212e55ef59dac45/masks/seed-VS_thr5.nii.gz"
ATLAS = "https://git.fmrib.ox.ac.uk/fsl/data_atlases/-/raw/b3ad6133f723052d8295c48c68bbc8ab05961874/Striatum/"
TEMPLATE = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin2009cAsym/tpl-MNI152NLin2009cAsym_res-02_"
CODES = {1: "LG", 2: "LL", 3: "SG", 4: "SL", 5: "N"}
EVENT_NAMES = {"Large_gain": "LG", "Small_gain": "SG", "Large_loss": "LL", "Small_loss": "SL", "Neutral": "N",
               "ConHit": "HIT", "ConMiss": "MISS"}


def list_files(version=VERSION):
    """{path: {size, id, url}} of every file of a snapshot."""
    query = ('query { snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
             "{ filename size annexed id urls } } }" % (DATASET, version))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": query}, timeout=300)
    r.raise_for_status()
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0] if f["urls"] else None)
            for f in r.json()["data"]["snapshot"]["files"]}


def read_many(files, names):
    with ThreadPoolExecutor(12) as pool:
        return dict(zip(names, pool.map(lambda n: fetch(files[n]["url"]), names)))


def table(files, name):
    t = pd.read_csv(io.BytesIO(fetch(files[name]["url"])), sep="\t")
    t["participant_id"] = t.participant_id.str.replace("sub-", "")
    return t.set_index("participant_id")


def task_logs(files):
    """Trials of every MID log (one row per trial) and the logs whose fields differ in length."""
    order = {}
    for run in (1, 2):
        cond = loadmat(io.BytesIO(fetch(files[f"sourcedata/timing/run{run}.mat"]["url"])))["run"]["cond"][0, 0]
        order[run] = [CODES[int(str(np.ravel(x)[0]))] for x in np.ravel(cond)]
    names = sorted(n for n in files if re.fullmatch(r"sourcedata/sub-\d+/run-\d_output.mat", n))
    rows, uneven = [], {}
    for name, content in read_many(files, names).items():
        sub, run = re.search(r"sub-(\d+)/run-(\d)", name).groups()
        log = loadmat(io.BytesIO(content))["output"]
        log = {k: np.ravel(log[k][0, 0]).astype(float) for k in log.dtype.names}
        n = len(log["RT"])
        if len(log["outcome"]) != n:
            uneven[sub, int(run)] = {k: len(v) for k, v in log.items()}
            log["outcome"] = np.full(n, np.nan)  # the missing outcome cannot be placed
        for i in range(n):
            rows.append((sub, int(run), i, order[int(run)][i], log["trial_starts"][i], log["target_starts"][i],
                         log["RT"][i], log["outcome"][i]))
    return pd.DataFrame(rows, columns=["sub", "run", "trial", "cond", "cue", "target", "rt", "hit"]), uneven


def event_tables(files):
    names = sorted(n for n in files if re.search(r"task-mid_run-\d_events.tsv$", n))
    out = {}
    for name, content in read_many(files, names).items():
        sub, run = re.search(r"sub-(\d+)_task-mid_run-(\d)", name).groups()
        out[sub, int(run)] = pd.read_csv(io.BytesIO(content), sep="\t")
    return out


def events_from_log(trials):
    """{regressor: (onsets, durations)} of one run, as in the events files: anticipation from cue to
    target, and a 1 s outcome (hit or miss) that starts 1 s after the target's onset."""
    ev = {c: (g.cue.values, (g.target - g.cue).values) for c, g in trials.groupby("cond")}
    for name, flag in (("HIT", 1), ("MISS", 0)):
        t = trials.target[trials.hit == flag].values + 1
        ev[name] = (t, np.ones(len(t)))
    return ev


def events_from_table(t):
    return {v: (t.onset[t.trial_type == k].values, t.duration[t.trial_type == k].values)
            for k, v in EVENT_NAMES.items()}


def questionnaires(files):
    """BAS and BIS items, SPSRQ and TEPS items. Loads the three tables; scoring is in `scores`."""
    p = "phenotype/"
    return dict(bas=table(files, p + "behavioral_inhibition_scale_behavioral_activation_scale.tsv"),
                spsrq=table(files, p + "sensitivity_to_punishment_sensitivity_to_reward_questionnaire.tsv"),
                teps=table(files, p + "temporal_experience_of_pleasure_scale.tsv"),
                audit=table(files, p + "alcohol_use_disorder_identification_test.tsv"))


# BAS items by column. The scale's scoring key (Carver & White 1994: BAS 3 4 5 7 9 10 12 14 15 18 20 21 23,
# fillers 1 6 11 17) gives these columns when the fillers are dropped and the order kept. The sidecar's
# labels would give 8 to 20 (see the finding on the labels).
BAS_COLUMNS = [2, 3, 4, 5, 7, 8, 9, 11, 12, 14, 16, 17, 19]
BIS_COLUMNS = [1, 6, 10, 13, 15, 18, 20]
BAS_BY_SIDECAR = list(range(8, 21))
# TEPS subscales of Gard et al. (2006), identified by the item texts in the sidecar: 10 anticipatory, 8 consummatory.
TEPS_A = [1, 4, 6, 8, 10, 11, 13, 15, 16, 18]
TEPS_C = [2, 3, 5, 7, 9, 12, 14, 17]


def subscale(t, prefix, items):
    """Sum of the items; one missing item is replaced by the mean of the others, as the lab's totals do."""
    return t[[f"{prefix}{i}" for i in items]].mean(axis=1) * len(items)


def scores(q):
    d = pd.DataFrame(dict(bas=subscale(q["bas"], "bisbas_", BAS_COLUMNS),
                          bas_sidecar=subscale(q["bas"], "bisbas_", BAS_BY_SIDECAR),
                          sr=subscale(q["spsrq"], "spsrq_", range(2, 49, 2))))  # reward items are the even ones
    full = q["teps"].notna().all(axis=1)
    d["TEPSa"] = subscale(q["teps"], "score_teps_q", TEPS_A).where(full)
    d["TEPSc"] = subscale(q["teps"], "score_teps_q", TEPS_C).where(full)
    d["TEPSc9"] = d.TEPSc + q["teps"].score_teps_q6  # the lab's total: item 6 counted in both subscales
    return d


def rt_measures(trials, floor, drop=()):
    """Median RT per participant and condition over trials with rt > floor, pooled over runs, and the
    motivation measures (claims file, R): HS quadratic coefficient, LGN and LLN differences, average."""
    t = trials[trials.rt > floor]
    if drop:
        t = t[[(s, r) not in drop for s, r in zip(t["sub"], t.run)]]
    m = t.groupby(["sub", "cond"]).rt.median().unstack()[["LG", "SG", "N", "SL", "LL"]]
    m["HS"] = [np.polyfit([2, 1, 0, -1, -2], row, 2)[0] for row in m.values]
    m["LGN"], m["LLN"] = m.LG - m.N, m.LL - m.N
    m["AVG"] = m[["LG", "SG", "N", "SL", "LL"]].mean(axis=1)
    return m


def paper_code():
    """What is read from the paper's repository: run counts, the 49 scored participants, its QC table and group table."""
    text = lambda n: fetch(CODE + n).decode("utf-8", "replace")
    listed = re.findall(r"sub-(\d+)/L([12])_", text("code/gen_zstats.sh"))
    scored = re.search(r"subjects = \[(.*?)\]", text("code/composite_scores.m"), re.S)[1]
    qc = pd.read_csv(io.StringIO(text("derivatives/OutlierRuns.tsv")), sep="\t")
    qc["sub"] = qc.Sub.str[4:]
    group = pd.read_excel(io.BytesIO(fetch(CODE + "code/total_df_n46.xlsx")))
    group["Sub"] = group.Sub.str[4:]
    totals = pd.read_excel(io.BytesIO(fetch(CODE + "code/ISTART-ALL-Combined-042122.xlsx")))[["ID", "BISBAS_BAS", "SPSRWD"]]
    totals["ID"] = totals.ID.astype(str)
    return dict(two_runs={s for s, k in listed if k == "2"}, listed=sorted({s for s, _ in listed}), scored=re.findall(r"\d{4}", scored),
                qc=qc.set_index(["sub", "run"]), group=group.copy(), totals=totals.set_index("ID"))


def shared_inputs():
    """Template, tissue maps, network maps and ventral striatum masks on the grid of the paper's fMRIPrep
    output, which is the grid of the lab's network maps and of its mask (65 x 77 x 65, 3 mm)."""
    get = lambda u: nib.as_closest_canonical(nifti(fetch(u)))
    ijk = np.indices(GRID_SHAPE).reshape(3, -1).T
    world = nib.affines.apply_affine(GRID_AFFINE, ijk)

    def onto(img):
        v = nib.affines.apply_affine(np.linalg.inv(img.affine), world).T
        return ndimage.map_coordinates(np.nan_to_num(img.get_fdata()), v, order=1).reshape(GRID_SHAPE)

    def label(name, value):
        img = get(ATLAS + name)
        return onto(nib.Nifti1Image((np.asarray(img.dataobj) == value).astype("float32"), img.affine)) >= 0.5

    def same_grid(url):
        img = nifti(fetch(url))
        assert img.shape == GRID_SHAPE and np.allclose(img.affine, GRID_AFFINE)
        return np.nan_to_num(img.get_fdata())

    head, mask = get(TEMPLATE + "T1w.nii.gz"), get(TEMPLATE + "desc-brain_mask.nii.gz")
    gm, wm, csf = (onto(get(TEMPLATE + f"label-{k}_probseg.nii.gz")) for k in ("GM", "WM", "CSF"))
    masks = {"lab": same_grid(LAB_MASK) > 0, "lab_thr5": same_grid(LAB_MASK_THR5) > 0,
             "atlas": label("striatum-structural-2mm.nii.gz", 1),
             "limbic_thr25": label("striatum-con-label-thr25-3sub-2mm.nii.gz", 1),
             "limbic_thr50": label("striatum-con-label-thr50-3sub-2mm.nii.gz", 1)}
    union = np.any(list(masks.values()), axis=0)
    brain = (onto(mask) > 0.5) | union
    nets = np.stack([same_grid(CODE + f"masks/networkmasks/nan_rPNAS_2mm_net000{k}.nii.gz") for k in range(10)], -1)
    # noise voxels for aCompCor: eroded white matter, and ventricular CSF away from the brain's edge
    noise = ndimage.binary_erosion(wm > 0.95) | ((csf > 0.9) & (gm < 0.05) & ndimage.binary_erosion(brain, iterations=3))
    at = np.argwhere(union)
    box = tuple(slice(a, b) for a, b in zip(at.min(0) - 4, at.max(0) + 5))
    z = int(np.median(np.argwhere(masks["lab"])[:, 2]))  # an axial slice through the ventral striatum, for the registration check
    row = np.full(GRID_SHAPE, -1)
    row[brain] = np.arange(brain.sum())
    return dict(head=(head.get_fdata(dtype="float32"), head.affine), head_mask=(mask.get_fdata(dtype="float32"), mask.affine),
                points=nib.affines.apply_affine(GRID_AFFINE, np.argwhere(brain)), brain=brain, nets=nets[brain],
                slice_z=z, slice_points=nib.affines.apply_affine(GRID_AFFINE, np.argwhere(np.ones(GRID_SHAPE[:2] + (1,))) + [0, 0, z]),
                noise=noise[brain], box_mask=brain[box], box_rows=row[box][brain[box]], vs_rows=row[union],
                vs_in_box=np.flatnonzero(union[box][brain[box]]), masks={k: v[union] for k, v in masks.items()})


def job(files, sub, events, seeds, models=MODELS, check_fieldmap=False):
    """Addresses and events of one participant's MID runs, for mid_fmri.process_subject."""
    url = lambda n: files[n]["url"]
    f, a = f"sub-{sub}/func/sub-{sub}_task-mid_run-", f"sub-{sub}/fmap/sub-{sub}_acq-bold_"
    runs = {r: dict(bold=url(f"{f}{r}_bold.nii.gz"), json=url(f"{f}{r}_bold.json"), sbref=url(f"{f}{r}_sbref.nii.gz"), events=ev)
            for r, ev in events.items()}
    return dict(sub=sub, runs=runs, t1=url(f"sub-{sub}/anat/sub-{sub}_T1w.nii.gz"), phase=url(a + "phasediff.nii.gz"),
                phase_json=url(a + "phasediff.json"), mag=url(a + "magnitude1.nii.gz"), seeds=list(seeds), models=list(models),
                check_fieldmap=check_fieldmap)
