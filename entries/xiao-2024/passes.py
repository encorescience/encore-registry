"""The two passes over the sessions. Pass one needs no latency: scale, design, eye movements, unit
stability, time courses, bootstraps for the latency estimates, trial-level self-consistency. Pass two
uses the latencies of all sessions: visually selective neurons, gaze specificity, precision, match
control, face neurons."""
import hashlib
import io
import re
import time
import warnings

import numba
import numpy as np
import scipy.fft as sfft
import pandas as pd

import freeview as fv
from freeview import T10, T25, self_consistency, sample_pairs

EDGE4C = np.arange(-100, 1551, 50)      # script_3a: bin centres (ms), 200-ms bins
EDGE1G = np.arange(-500, 2000, 50)      # script_3b
T_STIM = np.arange(-200, 376, 25)       # script_2c window, Methods step
T_STIM10 = np.arange(-200, 375, 10)


def edges(t0, centres, width=50):
    """First ms of the `width`-ms bins centred on t0 + centres."""
    return np.round(np.asarray(t0)).astype(np.int64)[:, None] + np.asarray(centres)[None] - width // 2


def count_spikes(s, specs, units=None):
    """Counts of every unit in several sets of bins, reading each unit once (a recording can last 7 h, so
    the units are never held together). specs: (first ms of each bin, width), or (event times, width, first ms of the window
    after the event for each unit). Returns the count
    arrays (*bins, n_unit) as uint8 (no bin is longer than 200 ms), the stability flags and the spikes per unit."""
    units = np.arange(len(s.names)) if units is None else units
    n = s.duration
    lohi = [(np.clip(q[0], 0, n), np.clip(q[0] + q[1], 0, n)) if len(q) == 2 else q for q in specs]
    out = [np.empty((*q[0].shape, len(units)), np.uint8) for q in specs]
    stab, total = np.zeros((len(units), 2), bool), np.zeros(len(units), int)
    for k, u in enumerate(units):
        c = s.cumulative(u)
        stab[k], total[k] = fv.stability(c), c[-1]
        for o, q in zip(out, lohi):
            if len(q) == 3:                    # window set by the unit's latency
                a = np.round(q[0] + q[2][k]).astype(np.int64)
                q = np.clip(a, 0, n), np.clip(a + q[1], 0, n)
            o[..., k] = c[q[1]] - c[q[0]]
    return out, stab, total


def boot_courses(gen, R, pairs, M, n_boot=200):
    """r of units and hierarchy groups, (1 + n_boot, n_time, n_node); draw 0 is the data. Rows of R that
    no pair uses are left out."""
    used, p = np.unique(pairs, return_inverse=True)
    p = p.reshape(pairs.shape)
    X = R[used].astype(np.float32) @ M
    shape = X.shape[1:]
    W = fv.bootstrap_weights(gen, n_boot, len(p))
    r, b = self_consistency(X.reshape(len(X), -1), p, W)
    return np.concatenate([r[None], b]).reshape(n_boot + 1, *shape)


def latency_fix(gen, R, ts, p_cur, p_prev, nd, parent, M):
    if min(len(p_cur), len(p_prev)) < 2:
        return None
    cur, prev = boot_courses(gen, R, p_cur, M), boot_courses(gen, R, p_prev, M)
    lat, cl = fv.hierarchy(ts.astype(float), (cur - prev).astype(float), parent, 100.)
    return fv.summarise_latency(nd, lat, cl, peak(ts, prev[0]), peak(ts, cur[0]))


def latency_stim(gen, R, ts, p, nd, parent, M):
    d = boot_courses(gen, R, p, M)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        pk = np.nanmax(d, axis=1, keepdims=True)
    lat, cl = fv.hierarchy(ts.astype(float), (d - pk / 2).astype(float), parent, 100.)
    t = peak(ts, d[0])
    return fv.summarise_latency(nd, lat, cl, t, t)


def peak(ts, r):
    ok = np.isfinite(r).any(0)
    return np.where(ok, ts[np.argmax(np.where(np.isfinite(r), r, -np.inf), axis=0)], np.nan)


@numba.njit(cache=True)
def _trial_flags(st, x, y, trial, b0, b1, tidx, tst, lo2, hi2, nbin, ntp):
    """flag[trial pair, bin]: any two fixations of the two trials that overlap the bin and lie lo..hi
    apart. tidx: rank of the trial among the trials of its image."""
    flag = np.zeros((ntp, nbin), np.bool_)
    for g in range(len(st) - 1):
        nt = tst[g + 1] - tst[g]
        base = 0
        for h in range(g):
            m = tst[h + 1] - tst[h]
            base += m * (m - 1) // 2
        for i in range(st[g], st[g + 1]):
            for j in range(i + 1, st[g + 1]):
                if trial[i] == trial[j]:
                    continue
                d = (x[i] - x[j]) ** 2 + (y[i] - y[j]) ** 2
                if d < lo2 or d > hi2:
                    continue
                a, b = min(tidx[i], tidx[j]), max(tidx[i], tidx[j])
                k = base + a * nt - a * (a + 1) // 2 + (b - a - 1)
                for t in range(max(b0[i], b0[j]), min(b1[i], b1[j]) + 1):
                    flag[k, t] = True
    return flag


def full_trials(s, dur):
    """Complete trials (script_3a) with a selected fixation, by image, and their selected fixations."""
    f = s.fix.iloc[s.fsel]
    f = f[f.trial.isin(s.pres.trial.values[s.dur100 == dur])]
    return f, f.drop_duplicates("trial").sort_values(["image", "trial"])


def trial_level(gen, f, tr, R):
    """Fig. 4c (script_3a): r over pairs of complete trials, per 200-ms bin, for trial pairs of one image
    in which some two fixations overlapping the bin are within 1 dva ('return'), over 8 dva apart
    ('distant'), or for all of them ('same')."""
    nb = len(EDGE4C)
    out = np.full((3, nb, R.shape[2]), np.nan, np.float32)
    npair = np.zeros((3, nb), int)
    if len(tr) < 2:
        return out, npair
    images, tg = np.unique(tr.image.values, return_inverse=True)
    tst = np.r_[0, np.cumsum(np.bincount(tg))]
    rank = np.arange(len(tr)) - tst[tg]
    A, B = [], []
    for g in range(len(images)):
        i, j = np.triu_indices(tst[g + 1] - tst[g], 1)
        A.append(i + tst[g])
        B.append(j + tst[g])
    tp = np.stack([np.concatenate(A), np.concatenate(B)], 1)
    if len(tp) < 2:
        return out, npair
    where = pd.Series(np.arange(len(tr)), tr.trial.values)
    f = f.assign(ti=where.loc[f.trial].values).sort_values("ti", kind="stable")
    fg = tg[f.ti.values]
    st = np.searchsorted(fg, np.arange(len(images) + 1))
    # overlap as in the code: start < bin end and stop >= bin start
    e0, e1 = EDGE4C - 100, EDGE4C + 100
    a, b = f.trial_t.values, (f.trial_t + f.dur).values
    b0 = np.searchsorted(e1, a, side="right")
    b1 = np.searchsorted(e0, b, side="right") - 1
    arg = (st.astype(np.int64), f.x.values, f.y.values, f.ti.values, b0, b1, rank[f.ti.values], tst)
    p = fv.subsample(tp, gen)
    out[1] = self_consistency(R.reshape(len(R), -1), p).reshape(nb, -1)
    npair[1] = len(tp)
    for c, (lo, hi) in ((0, (0., 1.)), (2, (8.0000001, 1e9))):
        flag = _trial_flags(*arg, lo ** 2, hi ** 2, nb, len(tp))
        for t in range(nb):
            q = tp[flag[:, t]]
            npair[c, t] = len(q)
            if len(q) > 1:
                out[c, t] = self_consistency(R[:, t], fv.subsample(q, gen))
    return out, npair


def unit_table(name, units, st, spikes):
    return pd.DataFrame({"session": name, "unit": units, "stable": st[:, 0], "stable_code": st[:, 1],
                         "spikes": spikes})


def pass_one(row, name, lag, arrays, k, extra=0, fine=False, events=None):
    """One session: a dict of tables. arrays: bank -> array id (the code's table); k: session
    number; extra: added to every seed; fine: latencies also from the code's 10-ms steps; events: the session's
    digital events (fv.ttl_events), which mark the trials with a fixation dot."""
    s = fv.Session(row, lag)
    f = s.fix
    out = dict(session=name, subject=row["subject"], start=row["start"], identifier=s.identifier,
               species=s.species, duration=s.duration / 1e3, n_fix_file=s.n_fix_file,
               n_fix=len(f), n_fix_sel=len(s.fsel), n_sacc=s.sacc.shape[1], n_multi=s.n_multi,
               im_w=s.im_dva[0], im_h=s.im_dva[1], mode_dur=s.mode_duration(), n_pres=len(s.pres),
               max_dur=float((s.pres.t1 - s.pres.t0).max()), n_images=len(np.unique(f.image)),
               images=np.unique(s.files[np.unique(s.pres.image)]))
    out["hash"] = hashlib.md5(np.r_[s.pres.t0.values, f.sx.values[:200]].round(3).tobytes()).hexdigest()
    # model inputs of Fig. 6b: distinct image patches centred on fixations, on a 1-dva grid
    g = f.iloc[s.fsel]
    q = pd.DataFrame({"f": [s.files[i][-36:-4] for i in g.file], "x": fv.grid_patch(g.x, s.im_dva[0]),
                      "y": fv.grid_patch(g.y, s.im_dva[1])}).drop_duplicates()
    out["n_zeroth"], out["n_places"] = int(g.zeroth.sum()), len(s.pres[["x", "y"]].round(1).drop_duplicates())
    dot = s.trials.trial[fv.dot_trials(events, s.trials)].values
    out["n_trials"], out["n_dot"] = f.trial.nunique(), int(np.isin(f.trial.unique(), dot).sum())
    out["patches"] = pd.util.hash_pandas_object(q, index=False).values
    # Fig. 1c-e: sums per session, so that a monkey's mean is over all its fixations or saccades
    nz = ~f.zeroth.values
    b = np.flatnonzero(f.prev.values >= 0)
    a = f.prev.values[b]
    sd, ss = (f.t0.values[b] - f.t1.values[a]), np.hypot(f.x.values[b] - f.x.values[a],
                                                         f.y.values[b] - f.y.values[a])
    lg = f.dur.values >= 100
    both = lg[a] & lg[b]
    out["eye"] = [nz.sum(), f.dur.values[nz].sum(), len(b), sd.sum(), ss.sum(),
                  (nz & lg).sum(), f.dur.values[nz & lg].sum(), both.sum(), sd[both].sum(), ss[both].sum()]
    if s.sacc.shape[1] < 2:
        _, st, spikes = count_spikes(s, [])
        out["units"] = unit_table(name, s.names, st, spikes)
        return out
    # spike counts of all units in every set of bins this pass needs
    A, B = s.sacc
    t0 = f.t0.values
    z = s.fsel[f.zeroth.values[s.fsel]]
    specs = {"25": (edges(t0[B], T25), 50), "10": (edges(t0[B], T10), 50), "stim": (edges(t0[z], T_STIM), 50)}
    if fine:
        specs["stim10"] = edges(t0[z], T_STIM10), 50
    full = s.dur100 == out["mode_dur"]
    if out["mode_dur"] == 1500:
        ft, tr4 = full_trials(s, 1500)
        specs["4c"] = edges(tr4.t0 - tr4.trial_t, EDGE4C, 200), 200
        specs["1g"] = edges(s.pres.t0.values[full], EDGE1G, 200), 200
    if name == "Pa200515":
        specs["3e"] = edges(t0[B], [-100, 100], 200), 200
    C, st, spikes = count_spikes(s, list(specs.values()))
    out["units"] = unit_table(name, s.names, st, spikes)
    keep = np.flatnonzero(st.any(1))
    out["kept"] = keep
    if not len(keep):
        return out
    C = {q: v if len(keep) == len(s.names) else v[..., keep] for q, v in zip(specs, C)}
    names = s.names[keep]
    if "1g" in C:                             # Fig. 1g, spikes per s in 200-ms bins, mean over trials
        out["psth"] = C.pop("1g").mean(0, dtype=np.float32) * 5
    # self-consistency time courses
    gen = fv.rng("fig3h-gaze-specific-dynamics", extra, k)
    X = {c: (f.x.values[i], f.y.values[i]) for c, i in (("cur", B), ("prev", A))}
    im, tr = f.image.values[B], f.trial.values[B]
    R25, R10 = C["25"], C["10"]
    flat = lambda R, p: self_consistency(R.reshape(len(R), -1), p).reshape(R.shape[1:])
    pairs, out["n_pairs"] = {}, {}
    tc = {}
    for c, o in (("cur", "prev"), ("prev", "cur")):
        for w, tag in (("any", ""), ("same", "_within"), ("different", "_between")):
            p, n = sample_pairs(gen, im, *X[c], within=1, other=X[o], far=4, trial=tr, which=w)
            pairs[c + tag], out["n_pairs"][c + tag] = p, n
            tc[c + tag] = flat(R25, p)
        tc[c + "10"] = flat(R10, pairs[c])
    out["tc"] = tc
    # latency: bootstrapped crossing on the unit hierarchy
    nd, parent, M = fv.nodes(names, arrays)
    gen = fv.rng("fig5ab-latency", extra, k)
    t = latency_fix(gen, R25, T25, pairs["cur"], pairs["prev"], nd, parent, M)
    if t is not None:
        out["lat"] = t.assign(session=name)
    if fine and t is not None:
        out["lat10"] = latency_fix(gen, R10, T10, pairs["cur"], pairs["prev"], nd, parent, M).assign(session=name)
    # image-onset latency (script_2c, script_2u2): zeroth fixations, half the peak, upward crossing. Trials with a
    # fixation dot are left out unless every trial had one (script_2c); 'stim_all' keeps them
    zt = f.trial.values[z]
    free = np.ones(len(z), bool) if out["n_dot"] == out["n_trials"] else ~np.isin(zt, dot)
    for key, use, stream in (("stim", free, 0), ("stim_all", np.ones(len(z), bool), 1)):
        if key == "stim_all" and (fine or extra):
            continue                          # the variant is only reported by 01_claims.ipynb
        gen = fv.rng("fig5c-fixation-faster-than-image", extra + stream, k)
        i = np.flatnonzero(use)
        p, n = sample_pairs(gen, f.image.values[z[i]], f.x.values[z[i]], f.y.values[z[i]], within=1)
        out["n_pairs"][{"stim": "zeroth_free", "stim_all": "zeroth"}[key]] = n
        if n >= 2:
            out[key] = latency_stim(gen, C["stim"], T_STIM, i[p], nd, parent, M).assign(session=name)
            if fine and key == "stim":
                out["stim10"] = latency_stim(gen, C["stim10"], T_STIM10, i[p], nd, parent, M).assign(session=name)
    if out["mode_dur"] == 1500:
        out["sc4c"], out["n4c"] = trial_level(fv.rng("fig4c-no-integration", extra, k), ft, tr4, C["4c"])
    if name == "Pa200515":                    # Fig. 3e example neuron
        gen = fv.rng("fig3e-example-neuron", extra)
        u = list(names).index("4a")
        r2 = C["3e"][..., u]
        out["ex3e"] = []
        for c, o in (("cur", "prev"), ("prev", "cur")):
            for far in (0, 4):
                p, n = sample_pairs(gen, im, *X[c], within=1, other=X[o], far=far)
                out["ex3e"].append((c, far, n, *self_consistency(r2, p)))
    return out


# ---------------------------------------------------------------- pass two
THRES = [.25, .5, 1, 2, 4, 8, 16]                     # Summary/Fig 4a
FACE = ("face", "primate_face")                       # script_1a face_cats
CATS = [("Non", "Non"), ("Non", "Face"), ("Face", "Non"), ("Face", "Face")]


def pair_r(R, p):
    return self_consistency(R, p)


def split_pairs(n0, n1, limit=10000):
    """How lib/self_consistency.py divides at most 2 * limit pairs between two conditions of n0 <= n1
    pairs: the smaller one shrinks with the square root of its size."""
    n = n0 + n1
    if n <= 2 * limit:
        return n0, n1
    k = min(int(round(2 + (limit - 2) / (n / 2 - 2) ** .5 * (n0 - 2) ** .5)), n0)
    return k, 2 * limit - k


def perm_units(gen, R, p0, p1, units, step=32):
    out = np.full(R.shape[1], np.nan)
    for a in range(0, len(units), step):
        v = units[a:a + step]
        f0, f1 = (fv.feats(R[q[:, 0]][:, v], R[q[:, 1]][:, v]) for q in (p0, p1))
        out[v] = fv.perm_two_conditions_p(gen, f0, f1, paired=False)[1]
    return out


def tests_3bc(gen, R, p_ret, p_same, n_ret, n_same, diff=True):
    """(return r, its P, same-image r, P of the difference as the code tests it, P of the difference with up
    to 10,000 pairs per condition). The code's test is run on every unit, since its P values are
    corrected over all of them; the other on units that can pass the selection."""
    r, rs = pair_r(R, p_ret), pair_r(R, p_same[:fv.MAX_PAIRS])
    p = fv.perm_partner_p(gen, R[p_ret[:, 0]], R[p_ret[:, 1]])
    if not diff:
        return r, p, rs, np.full(len(r), np.nan), np.full(len(r), np.nan)
    a, b = split_pairs(n_ret, n_same)
    q0 = p_ret[gen.permutation(len(p_ret))[:a]]
    code = perm_units(gen, R, q0, p_same[:b], np.flatnonzero(np.isfinite(r)))
    even = perm_units(gen, R, p_ret, p_same[:fv.MAX_PAIRS], np.flatnonzero((r >= .1) & (p < .05)))
    return r, p, rs, code, even


def pass_two(row, name, lag, k, units, lat, rf, face, extra=0):
    """units: names in file order kept by either stability rule; lat: reading -> latency per unit;
    rf: (n_unit, 3) RF centre and size of the code; face: mask of units on face-patch arrays."""
    s = fv.Session(row, lag)
    idx = pd.Index(s.names).get_indexer(units)
    f, F = s.fix, s.fsel
    out = dict(session=name, units=np.array(units), n_pairs={})
    if len(F) < 2 or s.sacc.shape[1] < 2:
        return out
    A, B = s.sacc
    t0 = np.round(f.t0.values)
    reads = list(lat)
    specs = [(t0[F], 200, np.asarray(lat[q])) for q in reads]
    specs += [(edges(t0[B], T25), 50)]
    C, _, _ = count_spikes(s, specs, idx)
    W, R25 = dict(zip(reads, C)), C[-1]
    im, x, y, tr = (f[c].values[F] for c in ("image", "x", "y", "trial"))
    z = f.zeroth.values[F]
    # Fig. 3b, 3c: return pairs and pairs on the same image
    gen = fv.rng("fig3b-visually-selective", extra, k)
    p_ret, out["n_pairs"]["return"] = sample_pairs(gen, im, x, y, within=1)
    p_same, out["n_pairs"]["same"] = sample_pairs(gen, im, x, y, n=2 * fv.MAX_PAIRS)
    p_same = p_same[gen.permutation(len(p_same))]
    if len(p_ret) < 2:
        return out
    gen = fv.rng("fig3c-gaze-specific", extra, k)
    out["t3"] = {q: tests_3bc(gen, W[q], p_ret, p_same, *(out["n_pairs"][c] for c in ("return", "same")), q != "c") for q in reads}
    # Extended Data Fig. 2b, 2c
    gen = fv.rng("ed2bc-zeroth-vs-nonzeroth", extra, k)
    P = {}
    for tag, m in (("0", z), ("1", ~z)):
        g = np.flatnonzero(m)
        for c, w in (("ret", 1), ("same", np.inf)):
            q, _ = sample_pairs(gen, im[g], x[g], y[g], within=w)
            P[c + tag] = g[q]
    out["ed2"] = {q: np.stack([pair_r(W[q], P[c]) for c in ("ret0", "ret1", "same0", "same1")]) for q in reads if q != "c"}
    # Fig. 4a: all pairs (as Fig. 3b), and the code's pairs (decorrelated, across presentations)
    gen = fv.rng("fig4a-spatial-precision", extra, k)
    plain = [sample_pairs(gen, im, x, y, within=w)[0] for w in THRES]
    pos = np.searchsorted(F, B)
    deco = [pos[sample_pairs(gen, im[pos], x[pos], y[pos], within=w, trial=tr[pos], which="different",
                             other=(f.x.values[A], f.y.values[A]), far=4)[0]] for w in THRES]
    out["prec"] = {q: np.stack([[pair_r(W[q], p) for p in ps] for ps in (plain, deco)]) for q in reads if q != "c"}
    # Fig. 5h, 5i: return pairs against pairs of match saccades
    gen = fv.rng("fig5hi-no-individual-feature-prediction", extra, k)
    xy = dict(sx=f.x.values[A], sy=f.y.values[A], ex=f.x.values[B], ey=f.y.values[B])
    src, _ = sample_pairs(gen, f.image.values[B], xy["ex"], xy["ey"], within=1)
    cand = np.flatnonzero(np.any([(out["t3"][q][0] >= .1) & (out["t3"][q][1] < .05) for q in reads], axis=0))
    out["m5"] = {}
    X25 = np.moveaxis(R25[..., cand], 2, 0)          # one block per unit, read once
    for tag in ("closer",):               # without that condition: match_seeds, for V2 and V4
        p0, p1 = fv.match_pairs(gen, src, f.image.values[B], **xy)
        out["n_pairs"]["match_" + tag] = len(p0)
        obs, pv = (np.full((len(T25), len(units)), np.nan, np.float32) for _ in range(2))
        r0, r1 = obs.copy(), obs.copy()
        if len(p0) > 1:
            for v, X in zip(cand, X25):
                f0, f1 = (fv.feats(X[q[:, 0]], X[q[:, 1]]) for q in (p0, p1))
                obs[:, v], pv[:, v] = fv.perm_two_conditions_p(gen, f0, f1, paired=True)
                r0[:, v] = fv.r_from_sums(*f0.sum(1, dtype=float), len(p0))
                r1[:, v] = fv.r_from_sums(*f1.sum(1, dtype=float), len(p1))
        out["m5"][tag] = dict(diff=obs, p=pv, r=r0, match=r1)
    if face.any() and np.isfinite(rf[face]).all(1).any():
        out["face"] = face_pass(s, name, k, np.flatnonzero(face & np.isfinite(rf).all(1)), idx, lat, rf, extra)
    return out


def match_seeds(row, name, lag, k, units, extras):
    """Fig. 5h, 5i for given units of one session under several seeds, on the 25-ms grid; under the first also on the
    code's 10-ms grid ('p10') and with matches that may start further apart than the templates ('pany'): P, the share of defined null draws, and how many matched pairs, distinct template saccades and
    distinct match saccades there were. The pairs under a seed are those of pass_two."""
    s = fv.Session(row, lag)
    f = s.fix
    out = dict(session=name, units=np.array(units))
    if s.sacc.shape[1] < 2:
        return out
    A, B = s.sacc
    t0 = f.t0.values[B]
    (R25, R10), _, _ = count_spikes(s, [(edges(t0, T25), 50), (edges(t0, T10), 50)], pd.Index(s.names).get_indexer(units))
    xy = dict(sx=f.x.values[A], sy=f.y.values[A], ex=f.x.values[B], ey=f.y.values[B])
    image = f.image.values[B]
    for e in extras:
        gen = fv.rng("fig5hi-no-individual-feature-prediction", e, k)
        src, _ = sample_pairs(gen, image, xy["ex"], xy["ey"], within=1)
        p0, p1 = fv.match_pairs(gen, src, image, **xy)
        out[f"n{e}"] = len(p0), len(np.unique(p0)), len(np.unique(p1))
        if len(p0) < 2:
            continue
        runs = [(f"p{e}", R25, p0, p1)]
        if e == extras[0]:
            runs += [("p10", R10, p0, p1), ("pany", R25, *fv.match_pairs(gen, src, image, **xy, closer=False))]
        for tag, R, a, b in runs:
            v = [fv.perm_two_conditions_p(gen, *(fv.feats(R[q[:, 0], :, u], R[q[:, 1], :, u]) for q in (a, b)),
                                          paired=True, share=True) for u in range(len(units))]
            out[tag], out[tag + "_share"] = np.stack([x[1] for x in v], 1), np.stack([x[2] for x in v], 1)
    return out


# ---------------------------------------------------------------- face categories (script_1a, script_1b)
def decode_mask(raw):
    """A binary ROI mask of the paper's code, stored as a PNG or JPEG file. The masks are input data (which
    pixels of an image show a face), not figures. The first (red) channel is used, as in lib/roi_utils.py."""
    import cv2
    m = cv2.imdecode(np.frombuffer(raw, np.uint8), cv2.IMREAD_UNCHANGED)
    return m if m.ndim == 2 else m[:, :, 2].copy()


class Rois:
    """Distance in pixels from an RF position to the face and other ROIs of the paper's code, with the
    masks scaled to the shown image size as in lib/roi_utils.py."""

    def __init__(self, im_px):
        self.im_px = np.asarray(im_px)
        self.masks, self.boxes = {}, {}
        root = "db/ROIs/Stimuli/"
        for path, raw in fv.code_archive().items():
            if not path.startswith(root):
                continue
            rest = path[len(root):]
            if "/" in rest:
                cat, fn = rest.split("/")
                self.masks.setdefault(fn.rsplit(".", 1)[0], {})[cat] = raw
            elif rest.endswith(".csv"):
                for r in pd.read_csv(io.BytesIO(raw)).itertuples():
                    self.boxes.setdefault(r.Filename, {})[rest[:-4]] = (r.x, r.y, r.w, r.h, r.W, r.H)

    def distance(self, fn, rel_px):
        """{category: distance of each position (n, 2; px from the image centre, up positive)}."""
        import cv2
        from PIL import Image
        xy = np.round(rel_px * (1, -1) + self.im_px / 2)
        out = {}
        for cat, raw in self.masks.get(fn.rsplit(".", 1)[0], {}).items():
            m = np.array(Image.fromarray(decode_mask(raw)).resize(tuple(int(v) for v in self.im_px))) > 127
            d = cv2.distanceTransform((~m).astype(np.uint8), cv2.DIST_L2, cv2.DIST_MASK_PRECISE)
            q = np.clip(xy, 0, self.im_px - 1).astype(int)
            off = np.hypot(*(xy - q).T)          # beyond the image: distance to its edge added (upper bound)
            out[cat] = d[q[:, 1], q[:, 0]] + off if m.any() else np.full(len(xy), np.inf)
        for cat, (a, b, w, h, W, H) in self.boxes.get(fn, {}).items():
            if cat not in out:
                sc = self.im_px / (W, H)
                lo = np.array([a, b]) * sc
                hi = lo + np.array([w, h]) * sc
                out[cat] = np.maximum(np.maximum(lo - xy, xy - hi), 0).max(1)   # the box grows on each side
        return out


def subset_sums(gen, X, n0, n_perm=10000):
    """Sums of random subsets of n0 rows of X, (n_perm, n_col)."""
    n = len(X)
    X = X.astype(np.float64)
    if n < 100:
        I = (gen.random((n_perm, n)).argsort(1) < n0).astype(np.float64)
        return I @ X
    F_, out = sfft.rfft(X, axis=0), []
    for _ in range(fv._orders(n, n_perm)):
        s = np.zeros(n)
        s[gen.choice(n, n0, replace=False)] = 1
        out.append(sfft.irfft(F_ * np.conj(sfft.rfft(s))[:, None], n, axis=0))
    return np.concatenate(out)[:n_perm]


def fsi(a, b):
    with np.errstate(all="ignore"):
        return np.where(a + b > 0, (a - b) / (a + b), np.nan)


def mannwhitney_greater(x, y):
    """One-tailed P (x > y) per column for integer counts, normal approximation with tie and continuity
    corrections, as scipy.stats.mannwhitneyu(method='asymptotic')."""
    from scipy.stats import norm
    n0, n1 = len(x), len(y)
    U, below, tie = 0., np.zeros(x.shape[1:]), 0.
    for v in range(int(max(x.max(), y.max())) + 1):
        a, b = (x == v).sum(0, dtype=float), (y == v).sum(0, dtype=float)
        U = U + a * (below + b / 2)
        below = below + b
        tie = tie + (a + b) ** 3 - (a + b)
    n = n0 + n1
    sd = np.sqrt(n0 * n1 / 12 * ((n + 1) - tie / (n * (n - 1))))
    with np.errstate(all="ignore"):
        return np.where(sd > 0, norm.sf((U - n0 * n1 / 2 - .5) / sd), 1.)


def wilcoxon_greater(x, y):
    """One-tailed signed-rank P (x > y) per column for paired integer counts, zeros dropped, normal
    approximation, as scipy.stats.wilcoxon(method='approx')."""
    from scipy.stats import norm
    d = x.astype(np.int16) - y.astype(np.int16)
    n, W, tie = np.zeros(d.shape[1:]), 0., 0.
    for v in range(1, int(np.abs(d).max()) + 1):
        a, b = (d == v).sum(0, dtype=float), (d == -v).sum(0, dtype=float)
        t = a + b
        W = W + a * (n + (t + 1) / 2)
        tie = tie + t ** 3 - t
        n = n + t
    sd = np.sqrt(n * (n + 1) * (2 * n + 1) / 24 - tie / 48)
    with np.errstate(all="ignore"):
        return np.where(sd > 0, norm.sf((W - n * (n + 1) / 4) / sd), 1.)


@numba.njit(cache=True)
def _match_one(src, dst, g, sx, sy, ex, ey, far2, rnd):
    """For each saccade in src, a random one in dst on the same image, starting within 1 dva and ending
    at least sqrt(far2) away; -1 when there is none (reservoir sampling)."""
    out = np.full(len(src), -1, np.int64)
    q = 0
    for i in range(len(src)):
        a, n = src[i], 0
        for m in dst:
            if g[m] != g[a] or (sx[m] - sx[a]) ** 2 + (sy[m] - sy[a]) ** 2 > 1:
                continue
            if (ex[m] - ex[a]) ** 2 + (ey[m] - ey[a]) ** 2 < far2:
                continue
            n += 1
            q = (q * 1103515245 + 12345 + rnd[i]) % 2147483648
            if (q >> 8) % n == 0:
                out[i] = m
    return out


def face_pass(s, name, k, fu, idx, lat, rf, extra):
    """Face categories, FSI, and responses across saccades for the units on face-patch arrays (fu: their
    places among the units of the pass). The ROIs are dilated by the RF size r ('1sd', the Methods) or by
    r / 2 ('half', the code). Nonface fixations come from every image of the folder that has ROIs, or, in
    '1sd, face images', from images that contain a face (Methods, Face-specific analysis)."""
    f, F = s.fix, s.fsel
    A, B = s.sacc
    base = pd.Series(s.files).str.rsplit("/", n=1)
    ok_dir = (base.str[0] == "Stimuli").values           # the only folder with ROIs in db/ROIs
    fn = base.str[1].values
    has = ok_dir[f.file.values]
    out = dict(units=fu, n_fix=int(has[F].sum()))
    if has[F].sum() < 10:
        return out
    t0 = np.round(f.t0.values)
    reads = [q for q in lat if q in "ab"]
    C, _, _ = count_spikes(s, [(t0[F], 150, np.asarray(lat[q])[fu]) for q in reads]
                           + [(edges(t0[B], T10c), 50), (edges(t0[A], T10c), 50)], idx[fu])
    W, RB, RA = dict(zip(reads, C)), C[-2], C[-1]
    # distances from each RF position to the ROIs: all fixations that are selected or follow a selected one
    rois = Rois(s.im_px)
    groups, gi = np.unique(rf[fu], axis=0, return_inverse=True)
    gi = gi.ravel()
    nf, ng = len(f), len(groups)
    dface, dany = np.full((ng, nf), np.inf, np.float32), np.full((ng, nf), np.inf, np.float32)
    xy = f[["x", "y"]].values
    by = pd.Series(np.arange(nf)[has]).groupby(f.file.values[has])
    for im, rows in by:
        rows = rows.values
        rel = np.concatenate([np.round((xy[rows] + g[:2]) * s.ppd) for g in groups])
        for cat, d in rois.distance(fn[im], rel).items():
            d = d.reshape(ng, -1)
            dany[:, rows] = np.minimum(dany[:, rows], d)
            if cat in FACE:
                dface[:, rows] = np.minimum(dface[:, rows], d)
    nxt = np.full(nf, -1)
    h = np.flatnonzero(f.prev.values >= 0)
    nxt[f.prev.values[h]] = h
    z = f.zeroth.values
    size = np.hypot(xy[B, 0] - xy[A, 0], xy[B, 1] - xy[A, 1])
    big = size >= 4
    image = f.image.values
    nu = len(fu)
    withface = np.zeros(nf, bool)                    # images with a face ROI (Methods)
    withface[np.isfinite(dface).any(0)] = True
    for tag, half in (("1sd", 1.), ("half", .5), ("1sd, face images", 1.)):
        dil = np.round(s.ppd.mean() * groups[:, 2] * half)[:, None]
        face, non = dface <= dil, ~(dany <= dil)
        if "images" in tag:
            non &= withface
        nface = np.zeros_like(face)
        nface[:, nxt >= 0] = face[:, nxt[nxt >= 0]]
        res = dict(fsi=np.full((len(reads), 2, nu), np.nan), p=np.full((len(reads), nu), np.nan),
                   n=np.zeros((2, 2, nu), int), psth=np.full((2, 4, len(T10c), nu), np.nan, np.float32),
                   n_sacc=np.zeros((2, 4, nu), int), p_un=np.full((len(T10c), nu), np.nan),
                   p_ma=np.full((2, len(T10c), nu), np.nan), n_match=np.zeros(nu, int),
                   match=np.full((2, len(T10c), nu), np.nan, np.float32))
        gen = fv.rng("fig2b-few-fsi-differ", extra, k)
        # saccades: not from a zeroth fixation, both fixations face or nonface, on images with a large
        # saccade that involves a face (script_1a)
        fa, na = face.any(0), non.all(0)
        use = has[A] & ~z[A]
        c = use & (fa[A] | na[A]) & (fa[B] | na[B])
        c &= np.isin(image[A], np.unique(image[A][c & big & (fa[A] | fa[B])]))
        for g in range(ng):
            u = np.flatnonzero(gi == g)
            sel = [has[F] & face[g][F] & ~nface[g][F], has[F] & non[g][F]]
            R = [[m & z[F], m & ~z[F]] for m in sel]
            for i in range(2):
                for j in range(2):
                    res["n"][i, j, u] = R[i][j].sum()
            if min(R[i][j].sum() for i in range(2) for j in range(2)) >= 1:
                for q, rd in enumerate(reads):
                    X = W[rd][:, u]
                    m = [[X[R[i][j]].mean(0) for j in range(2)] for i in range(2)]
                    o = [fsi(m[0][j], m[1][j]) for j in range(2)]
                    res["fsi"][q, 0, u], res["fsi"][q, 1, u] = o
                    nul = []
                    for i in range(2):
                        Y = np.concatenate([X[R[i][0]], X[R[i][1]]]).astype(float)
                        n0 = int(R[i][0].sum())
                        S = subset_sums(gen, Y, n0)
                        nul.append((S / n0, (Y.sum(0) - S) / (len(Y) - n0)))
                    d = fsi(nul[0][1], nul[1][1]) - fsi(nul[0][0], nul[1][0])
                    v = np.isfinite(d)
                    with np.errstate(invalid="ignore"):
                        ge = (v & (np.abs(d) >= np.abs(o[1] - o[0]) - 1e-9)).sum(0)
                    res["p"][q, u] = np.where(np.isfinite(o[1] - o[0]),
                                              np.maximum(ge / np.maximum(v.sum(0), 1), 1 / (v.sum(0) + 1)), np.nan)
            cat = np.where(non[g], 0, np.where(face[g], 1, -9))
            sc = np.where(c, cat[A] * 2 + cat[B], -9)
            for b_, m in enumerate((np.ones(len(A), bool), big)):
                for q in range(4):
                    v = np.flatnonzero((sc == q) & m)
                    res["n_sacc"][b_, q, u] = len(v)
                    if len(v):
                        res["psth"][b_, q][:, u] = RB[v][..., u].mean(0) * 20
            nn, nfa = np.flatnonzero(sc == 0), np.flatnonzero(sc == 1)
            u = u[np.nanmax(res["fsi"][:, 0][:, u], axis=0, initial=-1) >= .2]
            if not len(u) or min(len(nn), len(nfa)) < 1:
                continue
            res["p_un"][:, u] = mannwhitney_greater(RB[nfa][..., u], RB[nn][..., u])
            m = _match_one(nfa, nn, image[A], xy[A, 0], xy[A, 1], xy[B, 0], xy[B, 1], 16.,
                           gen.integers(0, 2 ** 31, len(nfa)))
            v, m = nfa[m >= 0], m[m >= 0]
            res["n_match"][u] = len(v)
            if len(v) >= 2:
                X = RB[v][..., u]
                res["match"][0][:, u], res["match"][1][:, u] = X.mean(0) * 20, RB[m][..., u].mean(0) * 20
                res["p_ma"][0][:, u] = wilcoxon_greater(X, RB[m][..., u])      # both around fixation 2
                res["p_ma"][1][:, u] = wilcoxon_greater(X, RA[m][..., u])      # script_1b's alignment
        out[tag] = res
    return out


T10c = np.arange(-375, 376, 10)                       # script_1a time points


# ---------------------------------------------------------------- the eye tracker and its delay
def tracker_name(asset):
    """The description of the eye tracker in a _behavior file, read without downloading the file."""
    import h5py
    import remfile
    for k in range(5):
        try:
            with h5py.File(remfile.File(f"{fv.API}/assets/{asset}/download/"), "r") as f:
                return f["general/devices/eye_tracker/description"][()].decode()
        except OSError:
            if k == 4:
                raise
            time.sleep(2 ** k)


def fixation_courses(row, bank_array, ms):
    """The summed firing of each array around the selected nonzeroth fixations, at the times the files give (no delay
    subtracted), in 20-ms windows centred on `ms` and divided by its mean: (number of fixations, {array: course})."""
    s = fv.Session(row, 0)
    t = np.round(s.fix.t0.values[s.sacc[1]]).astype(int)
    out = {}
    for u, name in enumerate(s.names):
        c = s.cumulative(u)
        x = np.array([(c[t + a + 10] - c[t + a - 10]).mean() for a in ms])
        a = bank_array.get((int(re.match(r"\d+", name)[0]) - 1) // 32)
        out[a] = out.get(a, 0) + x
    return len(t), {a: x / x.mean() for a, x in out.items()}
