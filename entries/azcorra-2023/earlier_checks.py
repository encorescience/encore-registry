"""Reader for earlier_findings.ipynb: what one file of DANDI:001038 holds that the findings of the attempt before this
one were about. It uses the ports of the paper's MATLAB code in photometry.py, whose docstring gives their sources.
Nothing is written to disk: each file is streamed, reduced to a few numbers and texts, and dropped."""
import numpy as np

import photometry as P

COLUMNS = ("coordinates", "cross_correlation_with_acceleration", "normalized_fluorescence", "baseline_fluorescence",
           "running_time_in_s", "has_isosbestic_artifacts", "signal_to_noise_ratio")


def peak_cc(acc, x, run):
    """Peak absolute cross-correlation with acceleration over running, lags of 0.5 s (exclusionCriteria_allFigs.m)."""
    return float(np.abs(P.running_cc(acc, x, run, np.ones(len(x), bool), 50)).max())


def read_file(f, asset):
    """One file: the texts that describe its variables, and one row per fiber."""
    s = P.load_traces(f)
    n = s["dff"].shape[1]
    loc = P.text(f[P.TABLE + "location"])[:n]
    sub = {k: f["general/subject/" + k][()].decode() for k in ("subject_id", "age")}
    texts = {c: str(f[P.TABLE + c].attrs["description"]) for c in COLUMNS if P.TABLE + c in f}
    texts["columns"] = tuple(sorted(f[P.TABLE[:-1]]))
    texts["dF/F series"] = f"{f[P.DFF].attrs['description']} [unit {f[P.DFF + '/data'].attrs['unit']}]"
    texts["Events"] = str(f["processing/behavior/Events"].attrs["description"]) if "processing/behavior/Events" in f else None
    run = P.run_mask(s["v"], None)
    coord, snr = f[P.TABLE + "coordinates"][:], f[P.TABLE + "signal_to_noise_ratio"][:]
    cc, flag = f[P.TABLE + "cross_correlation_with_acceleration"][:], f[P.TABLE + "has_isosbestic_artifacts"][:]
    fibers = []
    for i in range(n):
        x, iso = s["dff"][:, i], s["iso"][:, i]
        r = dict(path=asset["path"], fiber=i, subject=sub["subject_id"], group=P.SUBTYPES[sub["subject_id"].split("-")[0]],
                 location=loc[i], c0=coord[i, 0], c1=coord[i, 1], c2=coord[i, 2], snr=snr[i], cc=cc[i],
                 run_s=f[P.TABLE + "running_time_in_s"][i], flag=flag[i], flag_first=flag[0],
                 dff_max=float(np.nanmax(x)), cc_405=np.nan, cc_470=np.nan)
        if snr[i] > P.SNR_MIN and run.sum() > P.RUN_MIN * P.HZ:
            r["cc_405"], r["cc_470"] = peak_cc(s["a"], iso, run), peak_cc(s["a"], x, run)
        fibers.append(r)
    out = dict(path=asset["path"], session=f["general/session_id"][()].decode(), **sub, texts=texts, fibers=fibers,
               norm_shape=f[P.TABLE + "normalized_fluorescence"].shape, base_shape=f[P.TABLE + "baseline_fluorescence"].shape,
               rows=len(f[P.TABLE + "location"]), wheel=None, events=None)
    if "processing/behavior/Events" in f:
        kind = P.text(f["processing/behavior/Events/event_type"])
        out["events"] = {k: int((kind == k).sum()) for k in ("Reward", "RewardAll", "AirPuff", "Light")}
    if s["acc_on"] is not None:  # stored onsets, and recomputed ones without 5 s after consumed or after all rewards
        on, pk = P.select_acc_dec(s["a"])
        stored = (set(np.flatnonzero(s["acc_on"])), set(np.flatnonzero(s["dec_on"])))
        out["wheel"] = {}
        for which in ("Reward", "RewardAll"):
            keep = P.exclude_after(np.ones(len(s["v"]), bool), P.stim_vector(s, which))[on] if len(on) else np.zeros(0, bool)
            for name, st, side in (("acc", stored[0], pk > 0), ("dec", stored[1], pk < 0)):
                mine = set(on[keep & side])
                out["wheel"][which, name] = (len(st), len(mine), len(mine - st), len(st - mine))
    return out
