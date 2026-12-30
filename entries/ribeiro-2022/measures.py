"""Within-participant measures for every claim, computed from the output of agingcue.process_participant.

`within(r, trials)` returns one dictionary per participant: `eeg[(components, rejection)]` and `pupil[rejection]`.
components: A1 (ocular components removed), A2 (all nonbrain components removed) or "A2 refit" (A2 with a second fit of the components,
for rejection "rej" only; docstring of agingcue.py); rejection: "rej" (epochs with
artefacts left out by the rules in agingcue.py, 200 uV for the EEG), "strict" (the same with 100 uV; the pupil as in "rej") or "all"
(no epoch left out). `pupil` also has "step", with the second blink rule in place of stublinks.m. Trial sets B1/B2 and alpha settings D1/D2
are those of the claims header. Amplitudes are uV (EEG) and % of the mean diameter of the run (pupil), alpha is log10 power.
"""
import io
import json
import time
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd

from agingcue import GNG, P2P, SRT, TASKS, fetch, list_files, name, parse_trials, process_participant
from cuestats import ols, polar, skipped_columns, skipped_r


def quintiles(key):
    """Trial indices of five groups by increasing key: floor(n/5) trials each, the rest in the last (code Figure3)."""
    o = np.argsort(key, kind="stable")
    n = len(o) // 5
    return [o[i * n:(i + 1) * n] if i < 4 else o[4 * n:] for i in range(5)]


def residuals(amp, slow):
    """[Adjusted amplitudes], per column."""
    if amp.ndim == 1:
        return ols(amp, polar(slow))[1]
    return np.stack([ols(amp[:, c], polar(slow[:, c]))[1] for c in range(amp.shape[1])], 1)


def model(amp, run, trial, alpha, slow):
    """The model of Figure 10. Coefficients: run, time-on-task, alpha, cosine, sine; then R2, R2 without the sine, and n."""
    X = np.c_[run, trial, alpha, polar(slow)]
    X = X[:, [0, 1, 2, 3, 4]]
    b, _, r2 = ols(amp, X)
    return np.r_[b[:5], r2, ols(amp, X[:, :4])[2], len(amp)]


def pool(a, runs):
    return np.concatenate([a[r] for r in runs])


def within(r, trials):
    out = {"sub": r["sub"], "eeg": {}, "pupil": {}}
    col = lambda name, runs: np.concatenate([trials[i][name].to_numpy() for i in runs])
    use, rt, trial = (col(k, GNG) for k in ("use", "rt", "trial"))
    cueonly = col("use_cueonly", GNG)
    run = np.repeat([0.0, 1.0], 60)
    use_s, rt_s = col("use", SRT), col("rt", SRT)
    onset = col("onset", GNG)
    P = r.get("pupil")
    if P:
        for rej, Q in (("step", r["pupil_step"]), ("all", P), ("rej", P)):
            pa, ps, pk, inside = (pool([p[k] for p in Q], GNG) for k in ("amp", "slow", "ok", "inside"))
            pa, ps = pa * 100, ps * 100
            good = inside if rej == "all" else pk
            k = use & good
            a, s = pa[k, 0], ps[k]
            traces = pool([p["trace"] for p in Q], GNG) * 100
            tr = traces[k].mean(0)
            d = {"n": k.sum(), "mean": a.mean(), "sd": a.std(ddof=1), "trace": tr, "r": skipped_r(a, rt[k])}
            only, half = cueonly & good & ~use, np.median(onset[k])
            d["split"] = {"cue only": traces[only].mean(0), "early target": traces[k & (onset <= half)].mean(0), "late target": traces[k & (onset > half)].mean(0),
                          "onsets": [onset[k & (onset <= half)].mean(), onset[k & (onset > half)].mean()], "n": [only.sum(), (k & (onset <= half)).sum(), (k & (onset > half)).sum()]}
            e = residuals(a, s)
            d["r_adj"], d["sd_adj"] = skipped_r(e, rt[k]), e.std(ddof=1)
            d["pre"] = ols(rt[k], polar(s))[0][:2]
            d["pre_tot"] = ols(rt[k], np.c_[polar(s), trial[k]])[0][:3]
            for B, w in (("B1", k), ("B2", cueonly & good)):
                d["phase", B] = [pa[w, 0][q].mean() for q in quintiles(np.angle(ps[w]))]
            q = [pool([p[x] for p in Q], SRT) for x in ("amp", "slow", "ok", "inside")]
            k = use_s & (q[3] if rej == "all" else q[2])
            a = q[0][k, 0] * 100
            d["srt"] = [skipped_r(a, rt_s[k]), skipped_r(residuals(a, q[1][k]), rt_s[k]), k.sum()]
            out["pupil"][rej] = d
        out["pupil"]["strict"] = out["pupil"]["rej"]
    if "A1" not in r:
        return out
    fcz, c5 = r["chans"].index("FCz"), r["chans"].index("C5")
    for v in ("A1", "A2", "A2 refit"):
        R = r[v]
        amp, slow, p_erp, p_pre, alpha = (pool(R[k], GNG) for k in ("amp", "slow", "p2p_erp", "p2p_pre", "alpha"))
        out["counts", v] = {(w, uv): int((use & (pool(R[key], GNG) <= uv)).sum()) for w, key in (("-0.2 to 1.5 s", "p2p_short"), ("-0.2 to 6 s", "p2p_erp"))
                            for uv in (75, 100, 125, 150, 200, np.inf)}
        for rej, limit in P2P.items():
            if v == "A2 refit" and rej != "rej":
                continue
            ok, okp = p_erp <= limit, p_pre <= limit
            k = use & ok
            a, s, t = amp[k], slow[k], rt[k]
            d = {"n": k.sum(), "mean": a.mean(0), "sd": a.std(0, ddof=1), "r": skipped_columns(a, t)}
            e = residuals(a, s)
            d["r_adj"], d["sd_adj"] = skipped_columns(e, t), e.std(0, ddof=1)
            d["pre"] = np.array([ols(t, polar(s[:, c]))[0][:2] for c in range(59)])
            d["rt_quintiles"] = [a[q, c5].mean() for q in quintiles(t)]
            d["erp"] = pool(R["fcz"], GNG)[k].mean(0)
            d["erp_c5"] = [pool(R["c5"], GNG)[k][q].mean(0) for q in quintiles(t)]
            ks = use_s & (pool(R["p2p_erp"], SRT) <= limit)
            d["sd_srt"] = pool(R["amp"], SRT)[ks].std(0, ddof=1)
            for B, w in (("B1", k & okp), ("B2", ok & okp)):
                d["phase", B] = [amp[w, fcz][q].mean() for q in quintiles(np.angle(slow[w, fcz]))]
                for i, D in enumerate(("D1", "D2")):
                    d["model", B, D] = model(amp[w, fcz], run[w], trial[w], alpha[w, i], slow[w, fcz])
                    if P:
                        good = inside if rej == "all" else pk
                        wp = (use if B == "B1" else cueonly) & good & okp
                        d["pmodel", B, D] = model(pa[wp, 0], run[wp], trial[wp], alpha[wp, i], ps[wp])
            if P:
                k = use & ok & (inside if rej == "all" else pk)
                a, s, t = amp[k], slow[k], rt[k]
                e = residuals(a, s)
                n = k.sum()
                rs = np.zeros((3, 2, 59))                      # window, without/with adjustment, channel
                pe = np.stack([residuals(pa[k, w], ps[k]) for w in range(3)], 1)
                for w in range(3):
                    rs[w, 0] = skipped_columns(a, pa[k, w])
                    rs[w, 1] = skipped_columns(e, pe[:, w])
                r2 = np.array([ols(t, pe[:, :1])[2], np.mean([ols(t, e[:, [c]])[2] for c in range(59)]),
                               np.mean([ols(t, np.c_[pe[:, 0], e[:, c]])[2] for c in range(59)])])
                p = np.array([1, 1, 2])
                d["joint"] = {"n": n, "r": rs, "r2": r2 * 100, "r2_adjusted": (1 - (1 - r2) * (n - 1) / (n - p - 1)) * 100}
            out["eeg"][v, rej] = d
    return out


# ---------------------------------------------------------------- all participants
NO_EEG = {"sub-AB60"}                  # its *_eeg.json says the EEG is excluded for poor quality
NO_PUPIL = {"sub-AB6", "sub-AB38"}     # participants.tsv, pupil_data "No"


def analyse(sub, urls):
    """Reads one participant and returns (trials per run, measures of the recordings, within-participant measures, metadata)."""
    text = {k: fetch(u).decode() for k, u in urls.items() if not k.endswith("eeg.set")}
    trials = [parse_trials(text[f"{t}{r}_events.tsv"]) for t, r in TASKS]
    note = json.loads(text["gonogo1_eeg.json"]).get("SubjectArtefactDescription") or ""
    bad = note.split("=")[1].split() if "=" in note else []
    pos = pd.read_csv(io.StringIO(text["gonogo1_electrodes.tsv"]), sep="\t", na_values="n/a").set_index("name")[["x", "y", "z"]]
    r = process_participant(sub, {(t, k): urls[f"{t}{k}_eeg.set"] for t, k in [("passive", 1)] + TASKS},
                            {c: v.to_numpy() for c, v in pos.iterrows()}, bad, has_eeg=sub not in NO_EEG, has_pupil=sub not in NO_PUPIL)
    w = within(r, trials)
    for v in ("A1", "A2", "A2 refit"):             # single trials are no longer needed
        for k in ("amp", "slow", "fcz", "c5", "alpha"):
            r.get(v, {}).pop(k, None)
    r.pop("pupil", None)
    r.pop("pupil_step", None)
    rows = [line.split("\t") for t, k in TASKS for line in text[f"{t}{k}_events.tsv"].strip().split("\n")[1:]]
    return trials, r, w, {"labels": sorted({(x[3], x[6]) for x in rows}), "events": len(rows), "response_times": sum(x[4] != "n/a" for x in rows),
                          "note": note, "bad": bad, "radius": float(np.nanmedian(np.linalg.norm(pos.dropna(), axis=1)))}


def participant_files(files, sub):
    kinds = [(t, r, k) for t, r in TASKS for k in ("eeg.set", "events.tsv")] + [("passive", 1, "eeg.set"), ("gonogo", 1, "eeg.json"), ("gonogo", 1, "electrodes.tsv")]
    return {f"{t}{r}_{k}": name(sub, t, r, k) for t, r, k in kinds}


def run_all(files, subs, workers=4):
    t0, out = time.time(), {}
    with ProcessPoolExecutor(workers) as pool_:
        jobs = {s: pool_.submit(analyse, s, {k: files[f]["urls"][0] for k, f in participant_files(files, s).items()}) for s in subs}
        for s, j in jobs.items():
            out[s] = j.result()
    print(f"{len(out)} participants read and analysed in {(time.time() - t0) / 60:.1f} min")
    return out
