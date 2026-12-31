"""Loading OpenNeuro ds003012 (double auction task) and the bidding models of Martinez-Saito et al. (2019).

Every file is read into memory from the address OpenNeuro gives for snapshot 1.0.4, which is pinned to that
snapshot. Parameters come from the claims file (which cites the paper and its code), from the passage named beside
them, or are said to be an assumption or a standard choice.
"""
import io
import os
import re
import time
import zlib

import numpy as np
import pandas as pd
import requests
from numba import njit
from requests.adapters import HTTPAdapter
from scipy import optimize, stats
from urllib3.util import Retry

DATASET, TAG = "ds003012", "1.0.4"
KEY = "martinez-saito-2019"
MARKETS = ["SC", "NC", "BC"]
LOG_MARKET = {"UG": "NC", "RC": "SC", "PC": "BC"}  # codes in code/task-doubleauction.pcl
EXCLUDED = ["sub-05", "sub-20"]  # README of the dataset: excluded for excessive head motion
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 30)]
KEPT = [s for s in SUBJECTS if s not in EXCLUDED]
TR = 2.28
INIT_CODE = {"SC": 4.959574, "NC": 5.131915, "BC": 6.554348}  # src/main.py, initial preferred bids (47 subjects)

_sessions = {}


def get(url, **kw):
    """GET with retries, on a session of this process's own (a connection must not be shared across a fork)."""
    s = _sessions.get(os.getpid())
    if s is None:
        s = _sessions[os.getpid()] = requests.Session()
        s.mount("https://", HTTPAdapter(pool_maxsize=32, max_retries=Retry(6, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])))
    for i in range(5):
        try:
            r = s.get(url, timeout=600, **kw)
            r.raise_for_status()
            return r.content
        except requests.exceptions.RequestException:
            if i == 4:
                raise
            time.sleep(2 ** i)


def seed(claim, k=0):
    return zlib.crc32(f"{KEY}/{claim}".encode()) + k


def list_files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, TAG))
    r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=300)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def fetch(files, name, first=None):
    """Bytes of one file (or its first `first` bytes), from its snapshot-pinned address."""
    h = {} if first is None else {"Range": f"bytes=0-{first - 1}"}
    b = get(files[name]["urls"][0], headers=h)
    if first is None and len(b) != files[name]["size"]:
        raise IOError(f"{name}: {len(b)} bytes read, {files[name]['size']} listed")
    return b


def procevents(files):
    """The authors' behavioural table (derivatives/), one row per subject, block and market."""
    b = fetch(files, "derivatives/task-doubleauction_procevents.tsv")
    return pd.read_csv(io.BytesIO(b), sep="\t", index_col=0).reset_index(drop=True)


def pulse_interval(text):
    """Seconds between scanner pulses by the clock of the log: slope of a line through the pulses it holds (the first 90)."""
    rows = [l.split("\t") for l in text.split("\n")]
    p = np.array([int(r[4]) for r in rows if len(r) > 4 and r[2] == "Pulse"]) / 1e4
    return float(np.polyfit(np.arange(len(p)), p, 1)[0])


def scan_clock(T):
    """Trials with their times in scanner time, volumes x TR. The log's clock ran 0.12% slow in three sessions (imaging
    notebook, finding-log-clock), so its times are multiplied by TR over the pulse interval it measured."""
    T = T.copy(); c = ["t_market", "t_lot", "t_scale", "first", "confirm", "miss", "t_out"]
    T[c] = T[c].mul(TR / T.pulse_interval, axis=0)
    return T


def log_trials(files, sub):
    """Trials of one subject from the Presentation log in sourcedata/, times in s from the first scanner pulse.

    `scale` is the onset of the bid slider, the start of the CHOICE stage. The log does not record it. By
    code/task-doubleauction.pcl it is the market onset plus dur_tr1, drawn once per block; the outcome follows at
    dur_tr1 + delay_tr1 unless the bid comes later than that, and the next market follows the 6 s outcome by
    delay_tr1. So dur_tr1 is the outcome's delay less delay_tr1, or the delay of the "Miss" screen of a lost trial.
    """
    text = fetch(files, f"sourcedata/{sub}/func/{sub}_task-doubleauction_events.tsv").decode("utf8", "replace")
    rows = [l.rstrip("\r").split("\t") for l in text.split("\n")]
    rows = [r for r in rows if len(r) > 5 and r[2] in ("Picture", "Response", "Nothing")]
    t0 = next(int(r[4]) for r in rows if r[3] == "main_pulse")
    interval = pulse_interval(text)
    trials, cur = [], None
    for r in rows:
        t, code = (int(r[4]) - t0) / 1e4, r[3]
        if r[2] == "Picture":
            if code in LOG_MARKET:
                cur = dict(sub=sub, block=len(trials) // 3 + 1, market=LOG_MARKET[code], t_market=t, t_out=np.nan,
                           bid=np.nan, confirm=np.nan, first=np.nan, miss=np.nan, t_lot=np.nan, resp=[])
                trials.append(cur)
            elif code.lower() in ("win", "loss"):
                cur.update(t_lot=t, won=code.lower() == "win")
            elif code.startswith("Your"):
                n = {k: float(v) for k, v in re.findall(r"(\w+): ([\d.]+)", code)}
                cur.update(t_out=t, bid=n["Your_decision"], b2=n.get("Proposer2", np.nan),
                           s1=n.get("Responder", n.get("Responder1", np.nan)), s2=n.get("Responder2", np.nan))
            elif code == "Miss":
                cur["miss"] = t
        elif r[2] == "Response" and cur is not None and np.isnan(cur["t_out"]):
            cur["resp"].append(t)
            if code == "3":
                cur["confirm"] = t
    T = pd.DataFrame(trials).assign(pulse_interval=interval)
    # in five blocks the lottery was due after the trial had ended (its delay is at least dur_tr1), so its screen was
    # never shown: those trials have no LOTTERY event (t_lot is NaN)
    T["won"] = T.won.astype("boolean").fillna(T.t_out.notna()).astype(bool)
    nxt = T.t_market.shift(-1).where(T.block.shift(-1) == T.block)
    T["gap"] = nxt - T.t_out - 6.0068
    for b, g in T.groupby("block"):
        d = np.nanmin(np.r_[(g.t_out - g.t_market).min() - g.gap.min(), (g.miss - g.t_market).min()])
        T.loc[g.index, "dur"] = d
        T.loc[g.index, "delay"] = g.gap.min()
    T["t_scale"] = T.t_market + T.dur
    # first button press once the slider is on
    T["first"] = [next((x for x in r if x >= s - 0.05), np.nan) for r, s in zip(T.resp, T.t_scale)]
    ask = np.fmin(T.s1, T.s2)
    ok = (T.bid >= ask) & (T.b2.isna() | (T.bid >= T.b2))
    T["accepted"] = np.where(T.bid.isna(), np.nan, ok.astype(float))  # ties with the rival are settled below
    return T.drop(columns=["resp", "gap"])


def trials(files, P, sub):
    """Log trials with the outcome of the authors' table (a tie with the rival buyer is settled by chance)."""
    T = log_trials(files, sub)
    p = P[P.participant_id == sub].set_index(["block_n", "snb"])
    T["accepted_table"] = [float(p.out_bool.get((b, m), np.nan)) if isinstance(p.out_bool.get((b, m), np.nan), (bool, np.bool_))
                           else np.nan for b, m in zip(T.block, T.market)]
    T["bid_table"] = [p.bid.get((b, m), np.nan) for b, m in zip(T.block, T.market)]
    T["disagree"] = (T.accepted != T.accepted_table) & T.bid.notna()
    T["accepted"] = T.accepted_table.where(T.accepted_table.notna(), T.accepted)
    T["reward"] = np.where(T.bid.isna(), np.nan, np.where(T.accepted == 1, 10 - T.bid, 0.0))
    return T


# ---------------------------------------------------------------- models (claims file, header M and table1-dl-beats-rl)
def arrays(D):
    """Bids, outcomes, market index, subject index and the restart flag, in the order played."""
    subs = {s: i for i, s in enumerate(pd.unique(D["sub"]))}
    return (D.bid.to_numpy(float), D.accepted.fillna(0).to_numpy(float), D.market.map({m: i for i, m in enumerate(MARKETS)}).to_numpy(np.int64),
            D["sub"].map(subs).to_numpy(np.int64), D.block.to_numpy(np.int64), len(subs))


@njit(cache=False)
def dl_path(kind, par, bid, acc, mk, sb, bl, ns, init):
    """Preferred bid before each trial and log10 density of each bid.

    kind 0: leptokurtic, delta rule A += alpha (bid - A) (dr_lepkurnudger7_agent), reading M1
    kind 1: leptokurtic, delta rule as printed A += alpha (r - A), reading M2
    kind 2: Gaussian, A += alpha (bid - A) after an acceptance only (dr_gausnudger1_agent)
    kind 3: Gaussian, rule as printed A += alpha (r - A)
    kind 4: naive leptokurtic, up by n_up after a rejection, down by n_down after an acceptance
    """
    n = len(bid); A = np.zeros((ns, 3)); prev = np.ones((ns, 3)); pb = np.empty(n); ll = np.zeros(n)
    seen = np.zeros((ns, 3), np.int64)
    for i in range(n):
        s, m = sb[i], mk[i]
        if not seen[s, m]:
            A[s, m] = init[m]; seen[s, m] = 1
        a = A[s, m]; pb[i] = a
        if np.isnan(bid[i]):
            continue
        d = bid[i] - a; r = 10 - bid[i] if acc[i] else 0.0
        if kind <= 1:
            al, sa, sr, s0, k = par
            if prev[s, m]:
                sc, w = (sa, 2 * (1 - k)) if d <= 0 else (s0, 2 * k)
            else:
                sc, w = (sr, 2 * (1 - k)) if d >= 0 else (s0, 2 * k)
            ll[i] = np.log(max(w, 1e-300) / (2 * sc)) - abs(d) / sc
            A[s, m] = a + al * (d if kind == 0 else r - a)
        elif kind <= 3:
            al, sg = par
            ll[i] = -0.5 * np.log(2 * np.pi) - np.log(sg) - 0.5 * (d / sg) ** 2
            if kind == 3:
                A[s, m] = a + al * (r - a)
            elif acc[i]:
                A[s, m] = a + al * d
        else:
            up, dn, sa, sr = par
            sc = sa if prev[s, m] else sr
            ll[i] = -np.log(2 * sc) - abs(d) / sc
            A[s, m] = a - dn if acc[i] else a + up
        prev[s, m] = acc[i]
    return pb, ll / np.log(10)


def beta_prior(init, nb):
    """Initial action values: 10 c Beta(mean init/10, precision 2^2), c = 4 (beta_distB with bdb 2, bdc 4 in the code)."""
    B = np.linspace(0, 10, nb)
    out = np.empty((3, nb))
    for i, m in enumerate(MARKETS):
        u = init[i] * 0.1; k = 2.0 ** 2
        out[i] = 4 * 10 * stats.beta.pdf(B, k * u, k * (1 - u), loc=-1e-4, scale=10 + 2e-4)
    return out


@njit(cache=False)
def rl_ll(cf, par, bid, acc, mk, sb, ns, Q0):
    """log10 choice probability of each bid. cf 0: model-free; cf 1: counterfactual (dr_unilatupd_agent)."""
    al, be = par; n = len(bid); nb = Q0.shape[1]; Q = np.empty((ns, 3, nb)); ll = np.zeros(n)
    for s in range(ns):
        Q[s] = Q0
    for i in range(n):
        if np.isnan(bid[i]):
            continue
        q = Q[sb[i], mk[i]]
        # np.rint rounds halves to even, as Python's round in the code
        j = int(np.floor(bid[i] * 10 + 1e-6)) if nb == 101 else int(np.rint(bid[i]))
        mx = q.max(); z = 0.0
        for v in q:
            z += np.exp(be * (v - mx))
        ll[i] = (be * (q[j] - mx) - np.log(z)) / np.log(10)
        if nb == 11:
            ll[i] += np.log10(0.2) if (bid[i] >= 9.5 or bid[i] < 0.5) else np.log10(0.1)
        r = 10 - bid[i] if acc[i] else 0.0
        if cf == 0:
            q[j] += al * (r - q[j])
        elif acc[i]:
            for v in range(j, nb):
                q[v] += al * (10.0 - v * 10 / (nb - 1) - q[v])
        else:
            for v in range(0, j + 1):
                q[v] += al * (0 - q[v])
    return ll


# start values and bounds: src/optimization.py; a lower bound of 0 on a scale is replaced by 0.001 (log of 0)
MODELS = {
    "Leptokurtic DL with delta rule": dict(kind=("dl", 0), x0=[0.1, 1, 1, 1, 0.1], b=[(0, 1)] + [(1e-3, 10)] * 3 + [(0, 1)]),
    "Leptokurtic DL, printed rule (M2)": dict(kind=("dl", 1), x0=[0.1, 1, 1, 1, 0.1], b=[(0, 1)] + [(1e-3, 10)] * 3 + [(0, 1)]),
    "Gaussian DL with delta rule": dict(kind=("dl", 2), x0=[0.1, 1], b=[(0, 1), (1e-3, 10)]),
    "Gaussian DL, printed rule (M2)": dict(kind=("dl", 3), x0=[0.1, 1], b=[(0, 1), (1e-3, 10)]),
    "Leptokurtic naive DL": dict(kind=("dl", 4), x0=[1, 1, 1, 1], b=[(-10, 10)] * 2 + [(1e-3, 10)] * 2),
    "Counterfactual RL": dict(kind=("rl", 1, 101), x0=[0.2, 1], b=[(0, 1), (0.01, 10)]),
    "Model-free RL, coarse bids": dict(kind=("rl", 0, 11), x0=[0.2, 1], b=[(0, 1), (0.01, 10)]),
    "Model-free RL": dict(kind=("rl", 0, 101), x0=[0.2, 1], b=[(0, 1), (0.01, 10)]),
}


def model_ll(name, par, arr, init):
    bid, acc, mk, sb, bl, ns = arr
    k = MODELS[name]["kind"]; par = np.asarray(par, float)
    if k[0] == "dl":
        return dl_path(k[1], par, bid, acc, mk, sb, bl, ns, init)[1]
    return rl_ll(k[1], par, bid, acc, mk, sb, ns, beta_prior(init, k[2]))


def fit(name, D, init, rng):
    """Yoked fixed-effects fit: L-BFGS-B in basin hopping, 10 hops, T = 10, step 0.1 (Methods; src/optimization.py).

    The likelihood has kinks (absolute deviations) and is almost flat in alpha, so where a fit stops depends on rounding, and
    OpenBLAS rounds differently with the kernels it picks for each processor. The notebooks set OPENBLAS_CORETYPE to Haswell,
    which every processor with AVX2 can run, before numpy loads, so that the parameters are the same wherever they run."""
    arr, spec = arrays(D), MODELS[name]
    lo, hi = np.array(spec["b"]).T

    def nll(p):
        v = -model_ll(name, np.clip(p, lo, hi), arr, init).sum()
        return v if np.isfinite(v) else 1e10

    r = optimize.basinhopping(nll, spec["x0"], niter=10, T=10, stepsize=0.1, rng=rng,
                              minimizer_kwargs=dict(method="L-BFGS-B", bounds=spec["b"]))
    par = np.clip(r.x, lo, hi)
    per = pd.Series(-model_ll(name, par, arr, init)).groupby(D["sub"].to_numpy()).sum()
    n = len(par)
    return dict(model=name, par=par, nll=per.mean(), per=per, k=n, bic=2 * per.mean() + n / 27 * np.log10(60),
                bic_k_full=2 * per.mean() + n * np.log10(60))


def fit_at_alpha(alpha, D, init):
    """Leptokurtic DL with delta rule with alpha held and the other four parameters fitted (Nelder-Mead from the start the
    code gives, no random draw). It shows how sharply the bids fix alpha; no claim's fit uses it."""
    name = "Leptokurtic DL with delta rule"; arr = arrays(D)

    def nll(q):
        ok = min(q[:3]) > 1e-3 and 0 < q[3] < 1
        return -model_ll(name, np.r_[alpha, q], arr, init).sum() if ok else 1e10
    r = optimize.minimize(nll, [1, 1, 1, 0.1], method="Nelder-Mead", options=dict(xatol=1e-6, fatol=1e-8, maxiter=4000, maxfev=4000))
    return dict(par=np.r_[alpha, r.x], bic=2 * r.fun / arr[-1] + 5 / 27 * np.log10(60))


# ---------------------------------------------------------------- simulations (claims fig2b-dl-learns-faster, dl-simulation-resembles-human-bids)
def opponents(D):
    """Lowest ask and rival bid of each trial the subject played (no rival: -1; a trial lost to the lottery: played 0)."""
    ask = np.fmin(D.s1, D.s2).to_numpy(float); b2 = D.b2.fillna(-1).to_numpy(float)
    return ask, b2, D.bid.notna().to_numpy(np.int64)


@njit(cache=False)
def sim_dl(rng, par, ask, b2, play, mk, sb, bl, ns, init, nrep, after_acc_only):
    """DL agent (rule M1). Preferred bid, drawn bid and payoff by trial, market and session, averaged over repeats.

    Draws as in play_dr_nudger: side by the odds 1-k and k, size from an exponential. after_acc_only: the preferred bid
    moves only after an acceptance (dr_lepkurnudger6_agent, the committed simulation script)."""
    al, sa, sr, s0, k = par
    P = np.zeros((ns, 3, 24)); S = np.zeros((ns, 3, 24)); R = np.zeros((ns, 3, 24))
    for _ in range(nrep):
        A = np.zeros((ns, 3)); prev = np.ones((ns, 3))
        for s in range(ns):
            A[s] = init
        for i in range(len(ask)):
            s, m, t = sb[i], mk[i], bl[i] - 1
            a = A[s, m]; sg = 1.0 if prev[s, m] else -1.0
            if rng.random() < k:
                b = a + sg * s0 * rng.standard_exponential()
            else:
                b = a - sg * (sa if prev[s, m] else sr) * rng.standard_exponential()
            P[s, m, t] += a; S[s, m, t] += b
            if not play[i]:
                continue
            ok = b >= ask[i] and b > b2[i]
            if ok:
                R[s, m, t] += 10 - b
            if ok or not after_acc_only:
                A[s, m] = a + al * (b - a)
            prev[s, m] = 1.0 if ok else 0.0
    return P / nrep, S / nrep, R / nrep


@njit(cache=False)
def sim_rl(rng, par, Q0, ask, b2, play, mk, sb, bl, ns, nrep, cf, script):
    """RL agent. Bid of highest value, drawn bid, payoff and height of the value maximum. cf: counterfactual update,
    else model-free. script: a BC bid is accepted at the lower of the ask and the rival bid (play_avf)."""
    al, be = par; nb = Q0.shape[1]; st = 10.0 / (nb - 1)
    P = np.zeros((ns, 3, 24)); S = np.zeros((ns, 3, 24)); R = np.zeros((ns, 3, 24)); H = np.zeros((ns, 3, 24)); c = np.empty(nb)
    for _ in range(nrep):
        Q = np.empty((ns, 3, nb))
        for s in range(ns):
            Q[s] = Q0
        for i in range(len(ask)):
            s, m, t = sb[i], mk[i], bl[i] - 1; q = Q[s, m]; mx = q.max(); z = 0.0
            for v in range(nb):
                z += np.exp(be * (q[v] - mx)); c[v] = z
            j = min(int(np.searchsorted(c, rng.random() * z, side="right")), nb - 1); b = j * st
            P[s, m, t] += q.argmax() * st; S[s, m, t] += b; H[s, m, t] += mx
            if not play[i]:
                continue
            if script and m == 2:
                ok = b >= min(ask[i], b2[i])
            else:
                ok = b >= ask[i] and b > b2[i]
            r = 10 - b if ok else 0.0; R[s, m, t] += r
            if not cf:
                q[j] += al * (r - q[j])
            elif ok:
                for v in range(j, nb):
                    q[v] += al * (10.0 - v * st - q[v])
            else:
                for v in range(0, j + 1):
                    q[v] += al * (0 - q[v])
    return P / nrep, S / nrep, R / nrep, H / nrep


def script_prior(uv, peak):
    """Prior of fp[15] over 11 bins: one Beta per market (mean u/10, precision 2^v), scaled so the highest peak is `peak`."""
    B = np.linspace(0, 10, 11)
    f = [lambda x, k=2.0 ** v, u=u: stats.beta.pdf(x, k * u / 10, k * (1 - u / 10), loc=-1e-4, scale=10 + 2e-4) for u, v in uv]
    top = max(g(np.linspace(0, 10, 10001)).max() for g in f)
    return np.array([g(B) * peak / top for g in f])
