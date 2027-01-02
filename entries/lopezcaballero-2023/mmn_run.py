"""One participant from the archive to the numbers the claims use, and all of them in parallel."""
import os
import queue
import threading
import time
import traceback
import warnings
import zlib
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

import mne
import numpy as np

import mmn_anat
import mmn_io
import mmn_meg

PAPER = "lopezcaballero-2023"
MAPS = "fig3-sources-in-auditory-cortex"  # the claim whose seed the image registration takes
LABELS = [(h, p) for p in mmn_meg.PARCELS for h in "LR"]


def seed(claim, k=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + k


def registration_seed(k=0):
    return seed(MAPS, k) % 2 ** 31


def process(files, tpl, sub, own=True):
    """One participant. With own=False only the averages are made, for sources under other seeds."""
    mne.set_log_level("ERROR")
    warnings.filterwarnings("ignore")
    t0 = time.time()
    try:
        rec = mmn_io.stream(files, sub)
        t1 = time.time()
        info_raw = rec["info_raw"]
        meta = {k: rec[k] for k in ("sfreq_raw", "n_raw", "stim_values", "event_times")}
        meta["codes"] = rec["events"][:, 1]
        meta["meas_date"] = str(info_raw["meas_date"])[:10]
        # how the file types the electrodes near the eyes (061, 062) and for the heart (063)
        meta["electrode_types"] = tuple(t for n, t in zip(info_raw["ch_names"], info_raw.get_channel_types())
                                        if not n.startswith("MEG") and n[-3:] in ("061", "062", "063"))
        out = {"sub": sub, **meta}
        if own:
            # the image registration samples voxels at random: its seed is that of the claim on the maps
            anat = mmn_anat.anatomy(files, tpl, sub, info_raw, registration_seed())
        t2 = time.time()
        av = mmn_meg.evoked(rec, check=own)
        t3 = time.time()
        mags = mne.pick_types(av["info"], meg="mag")
        if own:
            src = mmn_meg.sources(av, anat, tpl, LABELS)
            fine = mmn_meg.sources(av, anat, tpl, LABELS, "accurate", adopted_only=True)["tc"]
            out.update({"tc": src["tc"], "map": src["map"], "tc_accurate": fine, "centers": src["centers"].mean(0), "cc": anat["cc"],
                        "coreg_mm": anat["coreg_mm"], "rr_mri": anat["rr_mri"].astype(np.float32), "rr_head": anat["rr"], "dig_mri": anat["dig_mri"]})
        out["mag"] = av["evoked"][:, mags].astype(np.float32)
        out["av"] = {k: av[k] for k in ("info", "evoked", "cov", "rank")}
        out["info_raw"] = info_raw
        out["seconds"] = [round(x) for x in (t1 - t0, t2 - t1, t3 - t2, time.time() - t3)]
        out.update({k: av[k] for k in ("nave", "n_events", "rank", "ica", "drop", "dropped", "coupling", "heart", "bads", "move_mm", "n_pos", "pos")})
        return out
    except Exception:
        return {"sub": sub, "error": traceback.format_exc()}


def reseeded(files, tpl, sub, info_raw, av, k):
    """Source values (magnitude of the difference) with the registration under the claim's seed plus k."""
    mne.set_log_level("ERROR")
    warnings.filterwarnings("ignore")
    try:
        anat = mmn_anat.anatomy(files, tpl, sub, info_raw, registration_seed(k))
        src = mmn_meg.sources(av, anat, tpl, LABELS, adopted_only=True)
        return {"sub": sub, "tc": src["tc"], "map": src["map"], "rr_mri": anat["rr_mri"].astype(np.float32)}
    except Exception:
        return {"sub": sub, "error": traceback.format_exc()}


def _again(files, tpl, sub, rr):
    mne.set_log_level("ERROR")
    warnings.filterwarnings("ignore")
    from threadpoolctl import threadpool_info
    av = mmn_meg.evoked(mmn_io.stream(files, sub), check=False)
    src = mmn_meg.sources(av, {"rr": rr}, tpl, LABELS, adopted_only=True)
    return {"tc": src["tc"], "mag": av["evoked"][:, mne.pick_types(av["info"], meg="mag")], "ica": av["ica"], "pos": av["pos"],
            "kernel": sorted({i["architecture"] for i in threadpool_info() if i["internal_api"] == "openblas"})}


def other_kernel(files, tpl, res, subs, kernel="Sandybridge"):
    """The participants again, on the same cortex, with the linear algebra of another processor type."""
    own = os.environ["OPENBLAS_CORETYPE"]
    os.environ["OPENBLAS_CORETYPE"] = kernel  # new processes read it when they load OpenBLAS
    try:
        with ProcessPoolExecutor(4, mp_context=get_context("spawn")) as ex:
            return dict(zip(subs, ex.map(_again, [files] * len(subs), [tpl] * len(subs), subs, [res[s]["rr_head"] for s in subs])))
    finally:
        os.environ["OPENBLAS_CORETYPE"] = own


def process_all(files, tpl, subs, seeds=(), own=True):
    """{participant: results}, and the same under each further seed: {k: {participant: source values}}.

    Four processes read recordings, and a fifth, which needs little memory, fills the time they wait for
    the network with registrations. A registration waits for its recording, whose averages it uses.
    """
    spawn = get_context("spawn")
    first, later = queue.Queue(), queue.Queue()
    for s in subs:
        first.put(s)
    res, other, bad, left = {}, {k: {} for k in seeds}, [], [len(subs)]
    lock = threading.Lock()

    def work(pool, reads):
        while True:
            try:
                s = first.get_nowait() if reads else None
            except queue.Empty:
                s = None
            if s is not None:
                r = pool.submit(process, files, tpl, s, own).result()
                with lock:
                    if "error" in r:
                        bad.append(r)
                    else:
                        res[s] = r
                        for k in seeds:
                            later.put((s, k))
                    left[0] -= 1
                continue
            try:
                s, k = later.get(timeout=1)
            except queue.Empty:
                if left[0] == 0:
                    return
                continue
            r = pool.submit(reseeded, files, tpl, s, res[s]["info_raw"], res[s]["av"], k).result()
            with lock:
                if "error" in r:
                    bad.append(r)
                else:
                    other[k][s] = r

    with ProcessPoolExecutor(4, max_tasks_per_child=8, mp_context=spawn) as big, ProcessPoolExecutor(1, mp_context=spawn) as small:
        ts = [threading.Thread(target=work, args=(big, True)) for _ in range(4)] + [threading.Thread(target=work, args=(small, False))]
        for t in ts:
            t.start()
        for t in ts:
            t.join()
    for o in bad:
        print(o["sub"], "failed\n", o["error"])
    for r in res.values():
        del r["av"], r["info_raw"]
    keep = [s for s in subs if s in res]
    return {s: res[s] for s in keep}, {k: {s: v[s] for s in keep if s in v} for k, v in other.items()}
