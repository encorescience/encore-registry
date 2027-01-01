"""One participant from the archive to the numbers the claims use, and all of them in parallel."""
import time
import traceback
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor

import mne
import numpy as np

import mmn_anat
import mmn_io
import mmn_meg

PAPER = "lopezcaballero-2023"
SEED_CHECK = ("2221A", "2218A", "2237A")  # first C, FEsz and FEAff participants: registered under five seeds
LABELS = [(h, p) for p in mmn_meg.PARCELS for h in "LR"]


def seed(claim, k=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + k


def process(files, tpl, sub):
    mne.set_log_level("ERROR")
    warnings.filterwarnings("ignore")
    t0 = time.time()
    try:
        rec = mmn_io.stream(files, sub)
        t1 = time.time()
        # the image registration samples voxels at random: its seed is that of the claim on the maps
        anat = mmn_anat.anatomy(files, tpl, sub, rec["info_raw"], seed("fig3-sources-in-auditory-cortex") % 2 ** 31)
        t2 = time.time()
        meta = {k: rec[k] for k in ("sfreq_raw", "n_raw", "stim_values", "event_times")}
        meta["codes"] = rec["events"][:, 1]
        meta["meas_date"] = str(rec["info_raw"]["meas_date"])[:10]
        av = mmn_meg.evoked(rec)
        t3 = time.time()
        src = mmn_meg.sources(av, anat, tpl, LABELS)
        extra = []
        for k in ((1000, 2000, 3000, 4000) if sub in SEED_CHECK else ()):
            other = mmn_anat.anatomy(files, tpl, sub, rec["info_raw"], (seed("fig3-sources-in-auditory-cortex") + k) % 2 ** 31)
            extra.append((mmn_meg.sources(av, other, tpl, LABELS)["tc"],
                          float(np.linalg.norm(other["rr_mri"] - anat["rr_mri"], axis=1).max())))
        mags = mne.pick_types(av["info"], meg="mag")
        out = {"sub": sub, "mag": av["evoked"][:, mags].astype(np.float32), "tc": src["tc"], "map": src["map"],
               "centers": src["centers"].mean(0), "cc": anat["cc"], "coreg_mm": anat["coreg_mm"],
               "seeds": extra, "seconds": [round(x) for x in (t1 - t0, t2 - t1, t3 - t2, time.time() - t3)], **meta}
        out.update({k: av[k] for k in ("nave", "n_events", "rank", "ica", "dropped", "bads", "move_mm", "n_pos")})
        return out
    except Exception:
        return {"sub": sub, "error": traceback.format_exc()}


def process_all(files, tpl, subs, workers=4):
    with ProcessPoolExecutor(workers, max_tasks_per_child=4, mp_context=__import__("multiprocessing").get_context("spawn")) as ex:
        out = [f.result() for f in [ex.submit(process, files, tpl, s) for s in subs]]
    bad = [o for o in out if "error" in o]
    for o in bad:
        print(o["sub"], "failed\n", o["error"])
    return {o["sub"]: o for o in out if "error" not in o}
