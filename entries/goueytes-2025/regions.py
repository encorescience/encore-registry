"""Channel selection, permutation tests and region models for OPENNEURO:ds006253 (Goueytes et al. 2025).

Builds on metardk.py, whose docstring says what "Method A" to "Method I" and "the code" are. Call
`setup(files, beh, data)` once; the functions that take a participant or a model then run in worker
processes that share the loaded high gamma with the parent (fork), so nothing is copied.
"""

import io
import multiprocessing as mp
from concurrent.futures import ProcessPoolExecutor

import numpy as np
import pandas as pd
import scipy.stats as st
from scipy.signal import resample

import metardk as m

WORKERS = 4
MIN_COM = 10        # correct CoM trials a participant needs (code, 03c; "not <10" in Methods, Changes of Mind)
N_DRAWS = 50        # CoM-like times per trial (Methods, Changes of Mind); the code draws 100
CONF_SUBS = [s for s in m.SUBS if s not in m.NO_CONF]
G = {}


def setup(files, beh, data):
    G.update(files=files, data=data, beh={s: beh[beh["sub"] == s].reset_index(drop=True) for s in m.SUBS})


def pmap(f, jobs, chunksize=1):
    """Ordered map over worker processes forked from this one."""
    with ProcessPoolExecutor(WORKERS, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(f, jobs, chunksize=chunksize))


def trials(sub, com=0, errors=False, **kw):
    """Trial numbers of Method A. com: 0 without, 1 only, None with changes of mind."""
    b = G["beh"][sub]
    k = m.keep(b, **kw).to_numpy() & (G["data"][sub]["left"] >= 2)
    if com is not None:
        k &= (b.com == com).to_numpy()
    if not errors:
        k &= (b.correct == 1).to_numpy()
    return np.flatnonzero(k)


def signal(sub, channels):
    d = G["data"][sub]
    return d["X"][[d["names"].index(c) for c in channels]]


# --- Channel statistics (Methods E and F, and the confidence correlations) -------------------------
def channel_stats(sub):
    """Per kept channel: correlation of slope and DT for each trial set, and of HGA with confidence."""
    d = G["data"][sub]
    ch = d["ch"][d["ch"].kept].reset_index(drop=True)
    X, b = d["X"], G["beh"][sub]
    for name, kw in dict(main={}, norule=dict(conf_rule=False), dt6=dict(dt_max=6.0), errors=dict(errors=True)).items():
        if len(trials(sub, None, True, **{k: v for k, v in kw.items() if k != "errors"})) < m.MIN_TRIALS:
            continue
        tr = trials(sub, **kw)
        dt = b.dt.to_numpy()[tr]
        s = np.stack([np.diagonal(m.slope_table(X[i:i + 1], tr, dt)[0]) for i in range(len(ch))])
        y = np.broadcast_to(dt, s.shape)
        ch[f"r_{name}"], ch[f"p_ea_{name}"] = m.rank_cor(s, y)
        ch[f"pear_{name}"], ch[f"p_pear_{name}"] = m.pear_cor(s, y)
        if name != "main":
            continue
        ch["n_trials"] = len(tr)
        # Supplementary Figure S14: mean HGA in the 100 ms around DT (26 samples each side, SI_fig14).
        h = m.epochs(X, dt, 26.5 / m.FS, 26.5 / m.FS, tr).mean(2)
        r, p2 = m.rank_cor(h, y)
        ch["r14"], ch["p14"] = r, np.where(r > 0, p2 / 2, 1 - p2 / 2)
        conf = b.conf.to_numpy()[tr]
        for w, (lo, hi) in dict(pre=(0.4, 0.0), post=(0.0, 0.4)).items():
            h = m.epochs(X, dt, lo, hi, tr).mean(2)
            c = np.broadcast_to(conf, h.shape)
            ch["rc_" + w], ch["pc_" + w] = m.rank_cor(h, c)
            ch["pear_c_" + w], ch["p_pear_c_" + w] = m.pear_cor(h, c)
            ch["rd_" + w], ch["pd_" + w] = m.rank_cor(h, y)
    if "r_main" not in ch:
        return None
    return ch


def channel_table():
    c = pd.concat([t for t in pmap(channel_stats, m.SUBS) if t is not None], ignore_index=True)
    c["conf_sub"] = ~c["sub"].isin(m.NO_CONF)
    c["inside"] = c.roi_atlas.notna() & ~c.white & ~c.removed
    c["outside"] = c.roi_atlas.isna() & ~c.white
    return c


def is_ea(c, trialset="main", pearson=False):
    a, p = ("pear", "p_pear") if pearson else ("r", "p_ea")
    return (c[f"{p}_{trialset}"] < 0.05) & (c[f"{a}_{trialset}"] < 0)


def is_conf(c, window, pearson=False):
    a, p = ("pear_c", "p_pear_c") if pearson else ("rc", "pc")
    return c.conf_sub & (c[f"{p}_{window}"] < 0.05) & (c[f"{a}_{window}"] > 0)


# --- Permutation tests (Method G) ------------------------------------------------------------------
def _permute(job):
    """Which channels of a participant are selected after each shuffle, (shuffle, channel), and for the
    EA kinds the share of shuffles whose correlation is at least as negative as the observed one.

    One shuffle serves all channels of a participant, as in the code. For 'ea_window' the trials have 2.5 s
    of signal after the stimulus, so that any shuffled DT lies inside the recording (func.py,
    read_sub_data_permu)."""
    sub, names, kind, seed, n = job
    X, b = signal(sub, names), G["beh"][sub]
    tr = trials(sub)
    if kind == "ea_window":
        tr = tr[G["data"][sub]["left"][tr] >= m.DT_MAX]
    dt = b.dt.to_numpy()[tr]
    rng = np.random.default_rng([seed, int(sub[4:])])
    perm = np.stack([rng.permutation(len(tr)) for _ in range(n)])
    i = np.arange(len(tr))
    hit = np.zeros((n, len(X)), bool)
    own = np.full(len(X), np.nan)
    if kind in ("ea_window", "ea_fixed"):
        y = np.broadcast_to(st.rankdata(dt), (n, len(tr)))
        for c in range(len(X)):
            T = m.slope_table(X[c:c + 1], tr, dt)[0]
            if kind == "ea_window":       # the shuffled DT also ends the fitted window
                s = T[i, perm]
            else:
                s = np.broadcast_to(np.diagonal(T), (n, len(tr)))
            r, p = m.pear_cor(st.rankdata(s, axis=1), np.take_along_axis(y, perm, 1))
            hit[:, c] = (p < 0.05) & (r < 0)
            r0 = m.rank_cor(np.diagonal(T), dt)[0]
            own[c] = (np.sum(r <= r0) + 1) / (n + 1)
    else:
        lo, hi = dict(pre=(0.4, 0.0), post=(0.0, 0.4))[kind]
        h = st.rankdata(m.epochs(X, dt, lo, hi, tr).mean(2), axis=1)
        c = st.rankdata(b.conf.to_numpy()[tr])[perm]
        h, c = [(z - z.mean(1, keepdims=True)) / np.linalg.norm(z - z.mean(1, keepdims=True), axis=1, keepdims=True)
                for z in (h, c)]
        r = c @ h.T
        t = r * np.sqrt((len(tr) - 2) / (1 - r**2))
        hit = (r > 0) & (2 * st.t.sf(np.abs(t), len(tr) - 2) < 0.05)
    return hit, own


def permute(table, kind, seed, n=m.N_PERM):
    """Selected channels per shuffle, (shuffle, row of table), and each row's own one-sided p."""
    subs = [s for s in m.SUBS if s in set(table["sub"])]
    if kind in ("pre", "post"):
        subs = [s for s in subs if s in CONF_SUBS]
    out, own = np.zeros((n, len(table)), bool), np.full(len(table), np.nan)
    for s, (h, o) in zip(subs, pmap(_permute, [(s, list(table.ch[table["sub"] == s]), kind, seed, n) for s in subs])):
        at = np.flatnonzero(table["sub"] == s)
        out[:, at], own[at] = h, o
    return out, own


def p_count(null, observed):
    return (np.sum(null >= observed) + 1) / (len(null) + 1)


# --- Accuracy per channel -------------------------------------------------------------------------
def _accuracy(job):
    """Hga ~ Accuracy per channel and time point 0 to 400 ms after DT, gamma GLM with log link.

    With one binary predictor the fit has a closed form: the coefficient is the log of the ratio of the
    two means, the dispersion is Pearson's. Returns the coefficient and p for the observed labels (row 0)
    and for n shuffles, (1 + n, channel, time), corrected over time per channel (Benjamini-Hochberg)."""
    sub, names, seed, n = job
    X, b = signal(sub, names), G["beh"][sub]
    tr = trials(sub, errors=True)
    acc = b.correct.to_numpy(float)[tr]
    w = (m.MOVE_T >= 0) & (m.MOVE_T < 0.4)
    h = m.to64(m.epochs(X, b.dt.to_numpy()[tr], *m.MOVE_EPOCH, tr))[:, :, w]
    rng = np.random.default_rng([seed, int(sub[4:])])
    L = np.stack([acc] + [rng.permutation(acc) for _ in range(n)])
    f = h.transpose(1, 0, 2).reshape(len(tr), -1)
    b1, _, p = glm2(L @ np.ones_like(f), L @ f, L @ f**2, (1 - L) @ np.ones_like(f), (1 - L) @ f, (1 - L) @ f**2)
    q = st.false_discovery_control(p.reshape(len(L), len(X), -1), axis=2)
    return b1.reshape(q.shape), q, int((acc == 0).sum()), len(tr)


def glm2(n1, s1, ss1, n0, s0, ss0):
    """Gamma GLM, log link, one binary predictor, from counts, sums and sums of squares. Wald z, as statsmodels."""
    m1, m0 = s1 / n1, s0 / n0
    chi = ss1 / m1**2 - n1 + ss0 / m0**2 - n0
    b = np.log(m1 / m0)
    se = np.sqrt(chi / (n1 + n0 - 2) * (1 / n1 + 1 / n0))
    return b, se, 2 * st.norm.sf(np.abs(b / se))


def accuracy(table, seed, n=m.N_PERM):
    """Per channel of table, whether it is higher for correct (or error) trials: one corrected time point
    (reading a) or a run of five (reading b), observed and under each shuffle."""
    subs = [s for s in m.SUBS if s in set(table["sub"])]
    out = {(k, r): np.zeros((n + 1, len(table)), bool) for k in ("correct", "error") for r in "ab"}
    rows = {}
    for s, (b, q, ne, nt) in zip(subs, pmap(_accuracy, [(s, list(table.ch[table["sub"] == s]), seed, n) for s in subs])):
        at = np.flatnonzero(table["sub"] == s)
        rows[s] = (ne, nt)
        for k, sig in (("correct", (q < 0.05) & (b > 0)), ("error", (q < 0.05) & (b < 0))):
            out[k, "a"][:, at] = sig.any(2)
            out[k, "b"][:, at] = np.lib.stride_tricks.sliding_window_view(sig, 5, axis=2).all(3).any(2)
    return out, rows


# --- Velocity ---------------------------------------------------------------------------------------
def align(length, click):
    """For each trial, the velocity row it belongs to, when a file has more rows than the trial table.

    Rows stay in order; the pairing that minimises the summed difference between the row's length and the
    trial's click time (each at most 1 s) is found by dynamic programming."""
    n, N = len(click), len(length)
    d = np.minimum(np.abs(click[:, None] - length[None]), 1)
    C = np.full((n + 1, N + 1), np.inf)
    C[0] = 0
    take = np.zeros((n + 1, N + 1), bool)
    for i in range(1, n + 1):
        for j in range(i, N + 1):
            a, b = C[i - 1, j - 1] + d[i - 1, j - 1], C[i, j - 1]
            C[i, j], take[i, j] = (a, True) if a <= b else (b, False)
    i, j, out = n, N, []
    while i:
        if take[i, j]:
            out.append(j - 1)
            i -= 1
        j -= 1
    return np.array(out[::-1])


def load_velocity(sub):
    """Mouse speed, one row per trial at 60 Hz from the stimulus to the click: (values, row per trial)."""
    v = pd.read_csv(io.BytesIO(m.get_bytes(G["files"][m.vel_path(sub)]["urls"][0]))).to_numpy(float)
    click = G["beh"][sub].click.to_numpy()
    length = (~np.isnan(v)).sum(1) / 60
    row = np.arange(len(click)) if len(v) == len(click) else align(length, click)
    return dict(v=v, length=length, row=row)


def velocity64(sub, tr, kind, by_row=False):
    """Velocity at 64 Hz as the code makes it (04a): first 2 s after the stimulus, gaps and times after the
    click set to 0, aligned to the stimulus or to DT, z-scored over the trials `tr`."""
    d = G["vel"][sub]
    v = np.nan_to_num(d["v"][(np.arange(len(d["row"])) if by_row else d["row"])[tr], :120])
    v = resample(v, 128, axis=1)
    if kind == "move":
        out = np.zeros((len(tr), 64))
        for k, dt in enumerate(G["beh"][sub].dt.to_numpy()[tr]):
            i = np.arange(64) + int(dt * 64) - 32
            ok = (i >= 0) & (i < 128)
            out[k, ok] = v[k, i[ok]]
        v = out
    sd = v.std(0)
    return (v - v.mean(0)) / np.where(sd > 0, sd, 1)


# --- Region models (Method H) -----------------------------------------------------------------------
def region_curve(spec):
    """One region model per time point.

    spec: channels [(participant, channel)], preds (names of trial variables; 'coh' is z-scored per
    participant; 'vel' is the speed at the time point; 'a:b' is a product), kind 'stim' or 'move',
    errors, keep (arguments of metardk.keep), subs, by_row (velocity by row number), wide (every sample from
    0.2 s after the stimulus, or after the start of the movement window, as 04a).
    Returns coefficients and Wald p per time point and predictor."""
    kind, preds = spec["kind"], spec["preds"]
    Y, base, vel, ch, so, used = [], [], [], [], [], []
    k = 0
    for s in m.SUBS:
        names = [c for p, c in spec["channels"] if p == s]
        if not names or s not in spec.get("subs", m.SUBS):
            continue
        tr = trials(s, errors=spec.get("errors", False), **spec.get("keep", {}))
        if len(tr) <= 10:
            continue
        b = G["beh"][s]
        dt = b.dt.to_numpy()[tr]
        X = signal(s, names)
        e = m.epochs(X, 0 * dt, *m.STIM_EPOCH, tr) if kind == "stim" else m.epochs(X, dt, *m.MOVE_EPOCH, tr)
        h = m.to64(e)
        x = {p: b[p].to_numpy(float)[tr] for p in ("dt", "conf", "correct", "coh")}
        x["coh"] = st.zscore(x["coh"])
        v = velocity64(s, tr, kind, spec.get("by_row", False)) if "vel" in preds else None
        used.append((s, len(names), len(tr)))
        for j in range(len(names)):
            Y.append(h[j])
            base.append(np.column_stack([x[p] for p in ("dt", "conf", "correct", "coh")]))
            vel.append(v)
            ch += [k] * len(tr)
            so.append(s)
            k += 1
    if k < 2:
        return None
    Y, base, ch = np.concatenate(Y), np.concatenate(base), np.array(ch)
    V = np.concatenate(vel) if "vel" in preds else None
    idx = m.fdr_window(kind)
    if spec.get("wide"):
        idx = np.arange(44, 160) if kind == "stim" else np.arange(6, 64)
    col = dict(dt=0, conf=1, correct=2, coh=3)
    B, P = [], []
    for i in idx:
        def get(p):
            return V[:, i - 32 if kind == "stim" else i] if p == "vel" else base[:, col[p]]
        D = np.column_stack([np.prod([get(q) for q in p.split(":")], axis=0) for p in preds])
        b_, _, p_ = m.gamma_glmm(Y[:, i], D, ch, so)
        B.append(b_)
        P.append(p_)
    T = (m.STIM_T if kind == "stim" else m.MOVE_T)[idx]
    return dict(T=T, idx=idx, b=np.array(B), p=np.array(P), n_ch=k, used=used, n=len(Y))


def effect(r, sign, j=0, window=None):
    """What a curve shows: corrected points with the expected sign, when, and the peak (Method H)."""
    if r is None:
        return dict(n_ch=1, sig=False, skipped=True)
    at = np.isin(r["idx"], window) if window is not None else np.ones(len(r["idx"]), bool)
    b, p, T = r["b"][at, j] * sign, r["p"][at, j], r["T"][at]
    q = m.bh(p)
    s = (q < 0.05) & (b > 0)
    run = best = 0
    for x in s:
        run = run + 1 if x else 0
        best = max(best, run)
    k = int(np.argmax(b))
    return dict(n_ch=r["n_ch"], n_sub=len(r["used"]), n_obs=r["n"], sig=bool(s.any()), points=int(s.sum()), run=best,
                first_ms=1000 * T[s][0] if s.any() else np.nan, last_ms=1000 * T[s][-1] if s.any() else np.nan,
                peak_ms=1000 * T[k], peak_coef=sign * b[k], peak_q=q[k], min_q=q.min(),
                opposite=int(((q < 0.05) & (b < 0)).sum()), failed=int((~np.isfinite(p)).sum()), skipped=False)


def channels_of(table, filing="roi"):
    """{region: [(participant, channel)]}. filing 'roi' moves hand-checked channels to the insula."""
    return {r: list(table.loc[table[filing] == r, ["sub", "ch"]].itertuples(index=False, name=None)) for r in m.ROIS}


def window_mean(spec, lo, hi):
    """Rows for a model of HGA averaged over samples lo to hi (SI_r1): participant, channel, hga, dt, conf."""
    rows = []
    for s in m.SUBS:
        names = [c for p, c in spec["channels"] if p == s]
        if not names or s not in CONF_SUBS:
            continue
        tr = trials(s)
        b = G["beh"][s]
        dt = b.dt.to_numpy()[tr]
        X = signal(s, names)
        e = m.epochs(X, 0 * dt, *m.STIM_EPOCH, tr) if spec["kind"] == "stim" else m.epochs(X, dt, *m.MOVE_EPOCH, tr)
        h = resample(np.asarray(e, float), e.shape[2] // 8, axis=2)[:, :, lo:hi].mean(2)
        for j, c in enumerate(names):
            rows.append(pd.DataFrame(dict(sub=s, ch=f"{s} {c}", hga=h[j], dt=dt, conf=b.conf.to_numpy()[tr])))
    return pd.concat(rows, ignore_index=True)


# --- Changes of mind (Methods, Changes of Mind; 03c) ------------------------------------------------
def com_counts():
    return pd.DataFrame([dict(sub=s, com=len(trials(s, 1, True)), com_correct=len(trials(s, 1)),
                              no_com_correct=len(trials(s))) for s in m.SUBS]).set_index("sub")


def _com(job):
    """Sums per channel of a participant at 64 Hz around the movement: CoM trials at CoM onset, trials
    without CoM at CoM-like times, and trials without CoM at DT."""
    sub, names, seed, draws, kde = job
    b = G["beh"][sub]
    X = signal(sub, names)
    left = G["data"][sub]["left"]
    tc, tn = trials(sub, 1, True), trials(sub)
    times = b.com_rel.to_numpy()[trials(sub, 1)]
    rng = np.random.default_rng([seed, int(sub[4:])])
    if kde:
        k = st.gaussian_kde(times)
        sd = np.sqrt(k.covariance[0, 0])

        def draw(n):
            return rng.choice(times, n) + sd * rng.standard_normal(n)
    else:
        def draw(n):
            return rng.normal(times.mean(), times.std(), n)

    def sums(e):
        h = m.to64(e)
        ok = np.isfinite(h[0, :, 0])
        h = h[:, ok]
        return np.stack([np.full((len(h), 64), ok.sum(), float), h.sum(1), (h**2).sum(1)]), int((~ok).sum())

    a, lost = sums(m.epochs(X, np.maximum(b.com_rel.to_numpy()[tc], 0), *m.MOVE_EPOCH, tc))
    c, _ = sums(m.epochs(X, b.dt.to_numpy()[tn], *m.MOVE_EPOCH, tn))
    d, fixed = 0, 0
    for _ in range(draws):
        t = draw(len(tn))
        while (t <= 0).any():
            t[t <= 0] = draw(int((t <= 0).sum()))
        late = left[tn] - t < 0.5          # a window past the end of the recording: 0.6 s, as the code
        fixed += int(late.sum())
        t[late] = 0.6
        d = d + sums(m.epochs(X, t, *m.MOVE_EPOCH, tn))[0]
    return dict(sub=sub, names=names, com=a, like=d, move=c, n_com=len(tc), lost=lost, n=len(tn),
                fixed=fixed / (draws * len(tn)))


def com_sums(table, subs, seed, draws=N_DRAWS, kde=False):
    jobs = [(s, list(table.ch[table["sub"] == s]), seed, draws, kde) for s in subs if (table["sub"] == s).any()]
    return pmap(_com, jobs)


def com_region(sums, channels):
    """The two comparisons for a set of channels."""
    tot = {k: 0 for k in ("com", "like", "move")}
    n, rows = 0, []
    for r in sums:
        at = [i for i, c in enumerate(r["names"]) if (r["sub"], c) in channels]
        if at:
            n += len(at)
            rows.append((r["sub"], len(at), r["n_com"] - r["lost"]))
            for k in tot:
                tot[k] = tot[k] + r[k][:, at].sum(1)
    if not n:
        return None
    w = m.fdr_window("move")
    out = dict(n_ch=n, rows=rows, T=m.MOVE_T)
    for k in tot:
        N, S, SS = tot[k]
        out["mean_" + k], out["sem_" + k] = S / N, np.sqrt((SS / N - (S / N) ** 2) / N)
    for k in ("like", "move"):
        b, _, p = glm2(*tot["com"], *tot[k])
        q = np.ones(64)
        q[w] = m.bh(p[w])
        out["b_" + k], out["q_" + k] = b, q
    before = (m.MOVE_T >= -0.4) & (m.MOVE_T <= 0)
    for k in tot:
        out["slope_" + k] = np.polyfit(m.MOVE_T[before], out["mean_" + k][before], 1)[0]
    pre = w[m.MOVE_T[w] < 0]
    out["c1"] = bool((out["q_like"][pre] < 0.05).any() and out["slope_com"] > 0)
    out["c2i"] = not (out["q_move"][pre] < 0.05).any()
    out["c2ii"] = bool(out["slope_com"] > 0 and out["slope_move"] > 0)
    return out
