"""Loading and measures for Mayama et al. (arXiv 2510.04084) on dandiset 001611.

Each NWB file holds one session (256 trials) of one experiment: the detected
spikes of every recorded electrode (a `units` row per electrode), the trial
table with the hidden source states `s` (256 x 2) and observations `o`
(256 x 32), and the electrode table. The experiment and session are named in
the file's `identifier` (`EXP27_SESSION001`).

Where each parameter comes from:

- Times. The trial table and the spike times are in milliseconds, although
  the files label them as seconds (checked in the notebook's data-check
  section); this module works in milliseconds.
- Evoked response: spike count from 10 to 300 ms after the trial's start time
  (claims file, M1; Methods 5.3). The window is taken as 10 <= t < 300 ms, a
  standard choice for a half-open bin that can move at most a spike that falls
  exactly on a bound (spike times are on a 0.05 ms grid).
- The stimulation time is taken to be the trial `start_time`; the notebook
  checks this against the evoked response.
- PSTH: 1 ms bins from 0 to 1000 ms after the trial start, per state, averaged
  over trials, sessions and electrodes (claims file, fig2b-psth-peak, after
  Fig2b.py of the paper's code, which plots bins 10 to 979).
- Preferring electrodes: reading (a) the Methods 5.3 rule (mean response over
  all (1,0) trials minus all (0,1) trials, > 0 or < 0); reading (b) the code's
  rule in Fig2c-d.py (also drop electrodes whose session mean over all trials
  is 0 in any session). Claims file, M2.
- FEP quantities: a transcription of Fig3.py of the paper's code at commit
  17fdaeeb (claims file, M3): lambda = 3000, eps = 1e-6, phi from sessions 1
  to 10 then the previous session.
- IQR: numpy percentiles 25 and 75 with linear interpolation, as utils.iqr of
  the paper's code (claims file, M4).
- Meta-analysis: a transcription of utils.forest_plot (claims file, M8).
"""
from __future__ import annotations

import hashlib
import json
import re
import urllib.request
from concurrent.futures import ProcessPoolExecutor

import h5py
import numpy as np
import remfile
import scipy.stats as st

DANDISET = "001611"
VERSION = "0.260611.0634"
API = "https://api.dandiarchive.org/api"

N_SESSIONS = 100
N_TRIALS = 256
N_OBS = 32
WIN = (10.0, 300.0)      # ms, evoked-response window (M1)
PSTH_MS = 1000           # 1 ms bins, 0 to 1000 ms (Fig2b.py)


def _get_json(url):
    with urllib.request.urlopen(url, timeout=120) as r:
        return json.loads(r.read())


def list_assets():
    """All assets of the pinned version, with experiment and session parsed
    from the path's subject and later from each file's identifier."""
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        page = _get_json(url)
        out += page["results"]
        url = page["next"]
    return out


def version_info():
    return _get_json(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/info/")


def asset_s3_url(asset_id):
    """The S3 URL the archive redirects an asset's download to."""
    meta = _get_json(f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/{asset_id}/")
    for u in meta["contentUrl"]:
        if "s3" in u and "amazonaws" in u:
            return u
    return meta["contentUrl"][0]


def open_nwb(asset_id):
    return h5py.File(remfile.File(asset_s3_url(asset_id)), "r")


def _str(x):
    return x.decode() if isinstance(x, bytes) else str(x)


def read_header(asset_id):
    """Identifier, metadata and array shapes, without reading the spikes."""
    with open_nwb(asset_id) as f:
        e = f["general/extracellular_ephys/electrodes"]
        u = f["units"]
        tr = f["intervals/trials"]
        return dict(
            identifier=_str(f["identifier"][()]),
            session_description=_str(f["session_description"][()]),
            session_start_time=_str(f["session_start_time"][()]),
            subject_id=_str(f["general/subject/subject_id"][()]),
            subject_description=_str(f["general/subject/description"][()]),
            n_electrodes=int(e["id"].shape[0]),
            n_stim_electrodes=int(np.sum(e["group_name"][:].astype(str) == "stim_array")),
            n_units=int(u["id"].shape[0]),
            n_spikes=int(u["spike_times"].shape[0]),
            n_trials=int(tr["id"].shape[0]),
            spike_times_unit_label=_str(u["spike_times"].attrs.get("description", "")),
            start_time_label=_str(tr["start_time"].attrs.get("description", "")),
        )


def parse_identifier(ident):
    m = re.match(r"EXP(\d+)_SESSION(\d+)", ident)
    return int(m.group(1)), int(m.group(2))


def read_session(asset_id, psth=True):
    """Reduce one session to what the analysis uses.

    Returns per-electrode evoked counts (n_units x 256), the per-electrode
    PSTH summed over the trials of each state (n_units x 4 x 1000) when asked,
    the trial table, the unit channel ids and electrode positions, and a few
    checks (sortedness, spike-time range, a hash of the spike times)."""
    with open_nwb(asset_id) as f:
        ident = _str(f["identifier"][()])
        tr = f["intervals/trials"]
        start = tr["start_time"][:]
        stop = tr["stop_time"][:]
        s = tr["s"][:].astype(np.int8)
        o = tr["o"][:].astype(np.int8)
        u = f["units"]
        ch = u["channel_id"][:]
        idx = u["spike_times_index"][:].astype(np.int64)
        spk = u["spike_times"][:]
        e = f["general/extracellular_ephys/electrodes"]
        eid = e["id"][:]
        ex, ey = e["x"][:], e["y"][:]
        egroup = e["group_name"][:].astype(str)
        sst = _str(f["session_start_time"][()])
    n = len(ch)
    bounds = np.concatenate([[0], idx])
    unit_of_spike = np.repeat(np.arange(n), np.diff(bounds))
    # trial of each spike: the last trial start at or before it
    k = np.searchsorted(start, spk, side="right") - 1
    ok = k >= 0
    dt = np.full(spk.shape, np.nan)
    dt[ok] = spk[ok] - start[k[ok]]
    state = s[:, 0] * 1 + s[:, 1] * 2
    inwin = ok & (dt >= WIN[0]) & (dt < WIN[1])
    counts = np.zeros((n, N_TRIALS), dtype=np.int32)
    np.add.at(counts, (unit_of_spike[inwin], k[inwin]), 1)
    out = dict(
        identifier=ident, session_start_time=sst, start=start, stop=stop, s=s, o=o,
        channel_id=ch, counts=counts.astype(np.uint16),
        n_spikes=len(spk), spk_min=float(spk.min()), spk_max=float(spk.max()),
        unsorted_units=int(sum(np.any(np.diff(spk[bounds[i]:bounds[i + 1]]) < 0) for i in range(n))),
        spike_hash=hashlib.md5(spk.tobytes()).hexdigest(),
        counts_hash=hashlib.md5(counts.tobytes()).hexdigest(),
        elec_xy=np.stack([ex[np.searchsorted(eid, ch)], ey[np.searchsorted(eid, ch)]], 1),
        unit_group=egroup[np.searchsorted(eid, ch)],
        stim_xy=np.stack([ex[egroup == "stim_array"], ey[egroup == "stim_array"]], 1),
        # spikes before the first trial and after the last trial's 1 s
        n_pre=int(np.sum(~ok)),
        # spikes 0 to 10 ms after the start (stimulation artefact period)
    )
    if psth:
        inp = ok & (dt >= 0) & (dt < PSTH_MS)
        b = np.floor(dt[inp]).astype(np.int64)
        h = np.zeros((n, 4, PSTH_MS), dtype=np.float32)
        np.add.at(h, (unit_of_spike[inp], state[k[inp]], b), 1)
        out["psth_sum"] = h
        # spikes in shifted windows, for the timing check: counts in
        # [10, 300) ms after start + shift for shifts of -500..+500 ms, summed
        # over electrodes, per trial
        shifts = np.arange(-400, 401, 50)
        sh = np.zeros((len(shifts), N_TRIALS), dtype=np.int64)
        allspk = np.sort(spk)
        for j, d in enumerate(shifts):
            lo = np.searchsorted(allspk, start + d + WIN[0])
            hi = np.searchsorted(allspk, start + d + WIN[1])
            sh[j] = hi - lo
        out["shift_counts"] = sh
        out["shifts"] = shifts
    return out


def read_experiment(asset_ids, psth=True):
    """Read the 100 sessions of one experiment and stack them in order of the
    session number in their identifier. Per-electrode PSTHs are summed over
    sessions as they are read, to keep memory low."""
    sessions = []
    psth_sum = None
    for a in asset_ids:
        d = read_session(a, psth=psth)
        if psth:
            h = d.pop("psth_sum")
            if psth_sum is None:
                psth_sum, ch_psth = h.astype(np.float64), tuple(d["channel_id"])
            elif tuple(d["channel_id"]) == ch_psth:
                psth_sum += h
            else:
                psth_sum = np.nan * psth_sum
        sessions.append(d)
    sessions.sort(key=lambda d: parse_identifier(d["identifier"])[1])
    chs = [tuple(d["channel_id"]) for d in sessions]
    same_channels = all(c == chs[0] for c in chs)
    ch0 = np.array(chs[0])
    # align every session to the first session's channels (identical when same_channels)
    counts = np.zeros((len(sessions), N_TRIALS, len(ch0)), dtype=np.uint16)
    for i, d in enumerate(sessions):
        pos = {c: j for j, c in enumerate(d["channel_id"])}
        for j, c in enumerate(ch0):
            if c in pos:
                counts[i, :, j] = d["counts"][pos[c]]
    ex = dict(
        identifiers=[d["identifier"] for d in sessions],
        session_start_times=[d["session_start_time"] for d in sessions],
        channel_id=ch0, same_channels=same_channels,
        same_xy=all(np.array_equal(d["elec_xy"], sessions[0]["elec_xy"]) for d in sessions),
        same_stim_xy=all(np.array_equal(d["stim_xy"], sessions[0]["stim_xy"]) for d in sessions),
        n_units=[len(d["channel_id"]) for d in sessions],
        unit_groups=sorted(set(np.concatenate([d["unit_group"] for d in sessions]))),
        elec_xy=sessions[0]["elec_xy"], stim_xy=sessions[0]["stim_xy"],
        counts=counts,
        s=np.stack([d["s"] for d in sessions]), o=np.stack([d["o"] for d in sessions]),
        start=np.stack([d["start"] for d in sessions]), stop=np.stack([d["stop"] for d in sessions]),
        n_spikes=np.array([d["n_spikes"] for d in sessions]),
        spk_range=np.array([[d["spk_min"], d["spk_max"]] for d in sessions]),
        unsorted_units=np.array([d["unsorted_units"] for d in sessions]),
        spike_hash=[d["spike_hash"] for d in sessions],
        counts_hash=[d["counts_hash"] for d in sessions],
        n_pre=np.array([d["n_pre"] for d in sessions]),
    )
    if psth:
        ex["psth_sum"] = psth_sum.astype(np.float32)
        ex["psth_trials"] = np.array([[np.sum(d["s"][:, 0] + 2 * d["s"][:, 1] == k) for k in range(4)] for d in sessions]).sum(0)
        ex["shift_counts"] = np.stack([d["shift_counts"] for d in sessions])
        ex["shifts"] = sessions[0]["shifts"]
    return ex


def read_all(groups, workers=6, psth=True):
    """Read every experiment; `groups` maps an experiment key to its asset ids."""
    keys = list(groups)
    with ProcessPoolExecutor(workers) as pool:
        res = list(pool.map(read_experiment, [groups[k] for k in keys], [psth] * len(keys)))
    return dict(zip(keys, res))


# ---------------------------------------------------------------- measures

def states_of(s):
    """State code 0..3 = s1 + 2 s2, as in the paper's code: 0=(0,0), 1=(1,0), 2=(0,1), 3=(1,1)."""
    return s[..., 0].astype(int) + 2 * s[..., 1].astype(int)


def preferring(counts, state, reading="a"):
    """s(1)- and s(2)-preferring electrodes (M2). counts: sessions x trials x
    electrodes; state: sessions x trials. Reading (a) Methods 5.3; (b) the
    rule of Fig2c-d.py, which also needs every session mean > 0."""
    r = counts.astype(np.float64)
    m10 = r[state == 1].mean(0)
    m01 = r[state == 2].mean(0)
    diff = m10 - m01
    keep = np.ones(r.shape[2], bool)
    if reading == "b":
        sess_mean = r.mean(1)
        keep = (sess_mean.min(0) > 0) & (sess_mean.mean(0) > 0)
    s1 = np.where((diff > 0) & keep)[0]
    s2 = np.where((diff < 0) & keep)[0]
    return s1, s2


def kld(counts, state):
    """Per session and electrode Poisson KLD of (1,0) against (0,1) (Methods
    5.4, Fig2c-d.py). Electrodes with a zero lambda in any session are dropped
    (Fig2c-d.py). Returns sessions x kept electrodes, and the kept indices."""
    r = counts.astype(np.float64)
    nses = r.shape[0]
    l10 = np.stack([r[i, state[i] == 1].mean(0) for i in range(nses)])
    l01 = np.stack([r[i, state[i] == 2].mean(0) for i in range(nses)])
    bad = (l10 == 0) | (l01 == 0)
    with np.errstate(divide="ignore", invalid="ignore"):
        k = l10 * np.log(l10 / l01) - l10 + l01
    valid = np.where(~bad.any(0))[0]
    return k[:, valid], valid


def logit(x):
    return np.log(x / (1 - x))


def sig(x):
    return 1 / (1 + np.exp(-x))


def iqr(X, axis=0):
    return np.percentile(X, 75, axis=axis) - np.percentile(X, 25, axis=axis)


def fep(counts, state, obs, s1, s2, lambda_value=3000, eps=1e-6):
    """Bayesian surprise, accuracy and VFE per session, trial and source, as in
    Fig3.py of the paper's code (claims file, M3). `state` and `obs` are those
    of one session (the code uses a single sequence for all sessions; the
    notebook checks that every session of an experiment has the same one)."""
    nses, ntr, _ = counts.shape
    r = counts.astype(np.float64)
    ens = np.zeros((nses, ntr, 2))
    ens[:, :, 0] = r[:, :, s1].mean(2)
    ens[:, :, 1] = r[:, :, s2].mean(2)
    x = ens.copy()
    for k in range(4):
        x_init = x[0, state == k, :].mean(0)
        x[:, state == k, :] -= x_init
    trend = x.mean(1)
    trend -= trend[0, :]
    x -= trend[:, None, :]
    x -= x.mean((0, 1))
    x /= x.std((0, 1))
    x = np.clip(x / 2 + 0.5, 0, 1)
    phi1 = np.zeros((nses, 2))
    phi0 = np.zeros((nses, 2))
    init = 10
    phi1[:init] = np.log(x[:init].mean((0, 1)))
    phi1[init:] = np.log(x[init - 1:-1].mean(1))
    phi0[:init] = np.log(1 - x[:init].mean((0, 1)))
    phi0[init:] = np.log(1 - x[init - 1:-1].mean(1))
    o = obs.astype(np.float64)
    hebb1 = np.ones((2, N_OBS)) * lambda_value / 2
    hebb0 = np.ones((2, N_OBS)) * lambda_value / 2
    home1 = np.ones((2, N_OBS)) * lambda_value
    home0 = np.ones((2, N_OBS)) * lambda_value
    BS = np.zeros((nses, ntr, 2))
    ACC = np.zeros((nses, ntr, 2))
    for i in range(nses):
        w1 = logit(hebb1 / home1)
        w0 = logit(hebb0 / home0)
        hebb1 = hebb1 + x[i].T @ o
        hebb0 = hebb0 + (1 - x[i]).T @ o
        home1 = home1 + x[i].T @ np.ones((ntr, N_OBS))
        home0 = home0 + (1 - x[i]).T @ np.ones((ntr, N_OBS))
        xs = np.vstack((x[i].T, (1 - x[i]).T))
        os_ = np.vstack((o.T, (1 - o).T))
        ws = np.hstack((np.vstack((sig(w1), sig(w0))), np.vstack((1 - sig(w1), 1 - sig(w0)))))
        bsm = xs * (np.log(xs + eps) - np.stack((phi1[i], phi0[i])).reshape((4, 1)))
        BS[i, :, 0] = bsm[0] + bsm[2]
        BS[i, :, 1] = bsm[1] + bsm[3]
        am = xs * (np.log(ws + eps) @ os_)
        ACC[i, :, 0] = am[0] + am[2]
        ACC[i, :, 1] = am[1] + am[3]
    return dict(BS=BS, ACC=ACC, VFE=BS - ACC, ens=ens, x=x)


def network_iqr(ens, state):
    """Session network IQR (M4, Fig3.py): IQR of each source's ensemble mean
    count over each state's trials, averaged over the 4 states and 2 sources."""
    v = np.stack([iqr(ens[:, state == k, :], axis=1) for k in range(4)], 1)
    return v.mean((1, 2))


def meta_rho(rho, n=100):
    """Random-effects meta-analysis of Spearman correlations, as
    utils.forest_plot of the paper's code (Methods 5.10)."""
    rho = np.asarray(rho, float)
    K = len(rho)
    z = 0.5 * np.log((1 + rho) / (1 - rho))
    var = (1 + rho ** 2 / 2) / (n - 3)
    return _dl(z, var, back=np.tanh)


def meta_beta(beta, se):
    """Random-effects pooling of coefficients, as utils.forest_plot_beta."""
    return _dl(np.asarray(beta, float), np.asarray(se, float) ** 2, back=lambda v: v)


def _dl(z, var, back):
    K = len(z)
    w = 1 / var
    zfe = np.sum(w * z) / np.sum(w)
    Q = np.sum(w * (z - zfe) ** 2)
    I2 = max(0.0, (Q - (K - 1)) / Q) * 100
    tau2 = max(0.0, (Q - (K - 1)) / (np.sum(w) - np.sum(w ** 2) / np.sum(w)))
    wr = 1 / (var + tau2)
    zre = np.sum(wr * z) / np.sum(wr)
    se = np.sqrt(1 / np.sum(wr))
    p = 2 * st.norm.sf(abs(zre / se))
    return dict(est=float(back(zre)), lo=float(back(zre - 1.96 * se)), hi=float(back(zre + 1.96 * se)),
                p=float(p), Q=float(Q), I2=float(I2), tau2=float(tau2), K=K)


def group_assets(assets, gap_hours=1.0):
    """Group the assets into experiments: per subject, sessions in order of the
    start time in the file name, split where two sessions start more than
    `gap_hours` apart (a session lasts 256 s, plus 244 s of rest). The notebook
    checks the groups against the EXP number in each file's identifier."""
    from datetime import datetime
    rows = []
    for a in assets:
        m = re.match(r"sub-(\d+)/sub-\d+_ses-(\d{8}T\d{6})_ecephys\.nwb", a["path"])
        rows.append((m.group(1), datetime.strptime(m.group(2), "%Y%m%dT%H%M%S"), a["asset_id"], a["path"]))
    rows.sort()
    groups, cur, prev = {}, None, None
    for sub, t, aid, path in rows:
        if prev is None or sub != prev[0] or (t - prev[1]).total_seconds() > gap_hours * 3600:
            cur = f"sub-{sub}_{t:%Y%m%dT%H%M}"
            groups[cur] = []
        groups[cur].append(aid)
        prev = (sub, t)
    return groups


# ---------------------------------------------------------------- PhiR (timing only)

TAUS = [1, 2, 4, 8, 16, 32, 64]   # ms, Methods 5.8


def spike_series(asset_id, electrodes_channel_ids, n_bins=290):
    """1 ms spike counts from 10 to 300 ms after each trial start for the given
    electrodes (by channel id): electrodes x 256 x 290 (Methods 5.7)."""
    with open_nwb(asset_id) as f:
        start = f["intervals/trials/start_time"][:]
        s = f["intervals/trials/s"][:]
        ch = f["units/channel_id"][:]
        idx = f["units/spike_times_index"][:].astype(np.int64)
        spk = f["units/spike_times"][:]
    bounds = np.concatenate([[0], idx])
    pos = {c: j for j, c in enumerate(ch)}
    out = np.zeros((len(electrodes_channel_ids), N_TRIALS, n_bins), dtype=np.int16)
    for i, c in enumerate(electrodes_channel_ids):
        t = spk[bounds[pos[c]]:bounds[pos[c] + 1]]
        k = np.searchsorted(start, t, side="right") - 1
        ok = k >= 0
        d = t[ok] - start[k[ok]] - WIN[0]
        m = (d >= 0) & (d < n_bins)
        np.add.at(out[i], (k[ok][m], np.floor(d[m]).astype(int)), 1)
    return out, states_of(s)


def _mi(p):
    """Mutual information of joint tables p[..., a, b] (natural log), as
    utils.mutual_information."""
    px = p.sum(-1, keepdims=True)
    py = p.sum(-2, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        r = p / (px * py)
        t = np.where(p > 0, p * np.log(np.where(p > 0, r, 1)), 0.0)
    return t.sum((-1, -2))


def phi_r_matrix(series, tau):
    """Pairwise PhiR at scale tau, as calculate_pairwise_Phi_R in Fig4.py of
    the paper's code, vectorised: the 16 joint counts of (from_x, from_y,
    to_x, to_y) of every pair come from one Gram matrix of the binary
    indicators. series: electrodes x stimulated trials x 290."""
    n = series.shape[0]
    cs = np.zeros(series.shape[:2] + (series.shape[2] + 1,), dtype=np.float64)
    cs[:, :, 1:] = np.cumsum(series, 2)
    values = cs[:, :, tau:] - cs[:, :, :-tau]
    med = np.median(values, axis=(1, 2), keepdims=True)
    fr = ((cs[:, :, tau:-tau] - cs[:, :, :-2 * tau]) > med).reshape(n, -1).astype(np.float32)
    to = ((cs[:, :, 2 * tau:] - cs[:, :, tau:-tau]) > med).reshape(n, -1).astype(np.float32)
    N = fr.shape[1]
    A = np.vstack([fr, to, fr * to])
    G = (A @ A.T).astype(np.float64)
    F, T, B = slice(0, n), slice(n, 2 * n), slice(2 * n, 3 * n)
    sF, sT, sB = fr.sum(1).astype(np.float64), to.sum(1).astype(np.float64), (fr * to).sum(1).astype(np.float64)
    # single-electrode joint of (from, to): p[a, c]
    one = np.ones(n)
    # E[1{fx=a, tx=c} 1{fy=b, ty=d}] from inclusion-exclusion on the moments
    # indicators: I(f=1,t=1)=ft, I(1,0)=f-ft, I(0,1)=t-ft, I(0,0)=1-f-t+ft
    coef = {(1, 1): (0, 0, 0, 1), (1, 0): (0, 1, 0, -1), (0, 1): (0, 0, 1, -1), (0, 0): (1, -1, -1, 1)}
    # moment matrix M[u][v] for u, v in (1, f, t, ft)
    S = [N * np.ones((n, n)), None, None, None]
    sums = [None, sF, sT, sB]
    blocks = [None, F, T, B]
    M = [[None] * 4 for _ in range(4)]
    for u in range(4):
        for v in range(4):
            if u == 0 and v == 0:
                M[u][v] = N * np.ones((n, n))
            elif u == 0:
                M[u][v] = np.broadcast_to(sums[v][None, :], (n, n))
            elif v == 0:
                M[u][v] = np.broadcast_to(sums[u][:, None], (n, n))
            else:
                M[u][v] = G[blocks[u], blocks[v]]
    cnt = np.zeros((n, n, 2, 2, 2, 2))   # [x, y, fx, fy, tx, ty]
    for (fx, tx), cx in coef.items():
        for (fy, ty), cy in coef.items():
            acc = np.zeros((n, n))
            for u in range(4):
                if cx[u] == 0:
                    continue
                for v in range(4):
                    if cy[v] == 0:
                        continue
                    acc += cx[u] * cy[v] * M[u][v]
            cnt[:, :, fx, fy, tx, ty] = acc
    # code's state coding: from_bin = from_x + 2 from_y, rows = from, cols = to
    tpm = cnt.transpose(0, 1, 3, 2, 5, 4).reshape(n, n, 4, 4)  # [fy, fx] -> index fx + 2 fy
    row = tpm.sum(-1)
    from_prob = row / row.sum(-1, keepdims=True)
    with np.errstate(divide="ignore", invalid="ignore"):
        tp = np.where(row[..., None] > 0, tpm / row[..., None], 0.25)
    p = from_prob[..., None] * tp
    whole = _mi(p)
    p4 = p.reshape(n, n, 2, 2, 2, 2)  # [fy, fx, ty, tx]
    mi_x = _mi(p4.sum((2, 4)))   # from_x vs to_x
    mi_y = _mi(p4.sum((3, 5)))   # from_y vs to_y
    mi_xy = _mi(p4.sum((2, 5)))  # from_x vs to_y
    mi_yx = _mi(p4.sum((3, 4)))  # from_y vs to_x
    phi = whole - mi_x - mi_y + np.minimum(np.minimum(mi_x, mi_y), np.minimum(mi_xy, mi_yx))
    np.fill_diagonal(phi, 0)
    return phi


def phi_r_pair_loop(series, tau, i, j):
    """The paper's per-pair computation (Fig4.py), for checking phi_r_matrix."""
    n_obs = series.shape[2]
    cs = np.zeros(series.shape[:2] + (n_obs + 1,))
    cs[:, :, 1:] = np.cumsum(series, 2)
    values = cs[:, :, tau:] - cs[:, :, :-tau]
    med = np.median(values, axis=(1, 2), keepdims=True)
    fr = ((cs[:, :, tau:-tau] - cs[:, :, :-2 * tau]) > med) * 1
    to = ((cs[:, :, 2 * tau:] - cs[:, :, tau:-tau]) > med) * 1
    fb = fr[i] + fr[j] * 2
    tb = to[i] + to[j] * 2
    h = np.bincount((fb * 4 + tb).ravel(), minlength=16)
    tpm = h.reshape(4, 4).astype(float)
    rs = tpm.sum(1)
    fp = rs / rs.sum()
    tpm[rs != 0] /= rs[rs != 0, None]
    tpm[rs == 0] += 0.25
    p = fp.reshape(4, 1) * tpm
    whole = _mi(p)
    p4 = p.reshape(2, 2, 2, 2)
    a = _mi(p4.sum((1, 3))); b = _mi(p4.sum((0, 2))); c = _mi(p4.sum((1, 2))); d = _mi(p4.sum((0, 3)))
    return whole - a - b + min(a, b, c, d)
