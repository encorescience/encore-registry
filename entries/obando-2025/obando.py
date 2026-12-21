"""Loading and measures for OSF:w46ev, the data and code of Masis Obando, Musslick and Cohen (2025),
"Learning expectations shape cognitive control allocation", PNAS 122, doi:10.1073/pnas.2416720122.

Every file is streamed from OSF Storage at the version pinned in PINS (path: file id, version, size
in bytes, sha256), and its sha256 is checked against the pin. Nothing is written to disk.

Where each parameter comes from:
- Trial and participant selection (`build_trials`, `exclusion_counts`) follows the paper's code
  create_hddmdata.ipynb, which the paper's Data Availability links (OSF w46ev): signal detection
  trials count when 200 ms < RT < 500 ms; t0 is the mean of those trials over all of them (the SI
  Methods, Baseline signal detection task, gives 310 ms); test trials count when the response came
  before 2500 ms and RT - t0 > 0; participants need at least 30 signal detection trials and 300
  test trials (SI Methods, Participant exclusions).
- The trial covariate (`block_trial_num`) is trial / 100 within a block (hddmdata_funcs.py,
  add_block_trial_num), with Block 1 trial 200 set to 2 as linear_regressions.ipynb does; the
  inferred final threshold is intercept + 2 x slope (linear_regressions.ipynb, b1_a_final).
- A participant's Block 1 estimate is the posterior mean of the participant's coefficient
  (plot_hddm_funcs.py, add_block1_col). Block 2 regressors are mean-centred over participants
  (linear_regressions.ipynb, centered_data; the Block 2 HDDM fits use patsy center()).
- `hdi` is the 89% high-density interval the SI figures use (shortest interval holding 89% of the
  samples, as arviz.hdi computes it).
- The EVCL-LDDM (`run_model` and the optimizers) follows the paper's Methods (Eqs. 1 to 11) as coded
  in model_reduction.py (compute_timecourse_zpolicy, greedy_zpol, descriptive_zpol) and
  model_funcs.py (calc_z0_max_for_A_w0, calc_DT_ER): D = 1.3 s, T0 = 0.3 s, Dp = 0, q = 0.67,
  thresholds optimized with a bounded scalar search on (0.01, 10). It is rewritten here in numpy
  (the original uses torch tensors for the same arithmetic).
"""
import hashlib
import io
import json
import time

import fsspec
import numpy as np
import pandas as pd
import requests
from scipy.optimize import minimize_scalar

OSF_GUID = "w46ev"
PUBLISHED_VERSION = "2025-10-14T06:30:37.975811"
MAIN_CSV = "data/evcl1-pilot9-allcoh_197subj.csv"
PILOT_CSV = "data/evcl1-pilot8-allcoh_393subj.csv"
HDDM_IN = "hddmdata/hddmdata_evcl1_pilot9_16bins_DT_permissive_subj_criteria_df.csv"
HDDM_B1 = "hddmdata/hddmdata_evcl1_pilot9_16bins_b1_a_v_slope_int_DT_permissive_subj_criteria_df.csv"
TRACE = "hddmfits/traces/hddm_evcl1-pilot9_reg_{}_traces.csv"
STATS = "hddmfits/stats/hddm_evcl1-pilot9_reg_{}_stats.csv"
CONDITIONS = ["signal5-noise", "signal10-noise", "signal15-noise"]
COH = {"signal5-noise": 5, "signal10-noise": 10, "signal15-noise": 15}

READS = {}  # path -> (version, sha256) of every file read, for the notebook header
_CACHE = {}  # files under 50 MB, other than the raw files, are kept once read


def _retry(fn, tries=8):
    """OSF answers bursts of requests with 429 Too Many Requests; wait and try again."""
    for k in range(tries):
        try:
            return fn()
        except Exception as e:  # noqa: BLE001
            if k == tries - 1:
                raise
            time.sleep(min(60, 2 ** (k + 1)))


def read_bytes(path):
    """Stream one pinned file into memory and check its sha256 (docs/archives/osf.md)."""
    if path in _CACHE:
        return _CACHE[path]
    fid, version, size, sha = PINS[path]
    url = f"https://osf.io/download/{fid}/?version={version}"

    def get():
        with fsspec.filesystem("http").open(url, block_size=2**20, size=size) as fh:
            return fh.read()

    b = _retry(get)
    got = hashlib.sha256(b).hexdigest()
    if got != sha:
        raise ValueError(f"{path}: sha256 {got} differs from the pin {sha}")
    READS[path] = (version, sha)
    if size < 50e6 and not path.startswith("rawdata/"):
        _CACHE[path] = b
    return b


def read_csv(path, **kw):
    return pd.read_csv(io.BytesIO(read_bytes(path)), **kw)


def read_json(path):
    return json.loads(read_bytes(path))


def api_listing():
    """Every file in the project's OSF Storage at its current version, from the OSF API v2."""
    out = []

    def walk(url):
        while url:
            r = _retry(lambda: requests.get(url, timeout=60).json())
            for it in r["data"]:
                a = it["attributes"]
                if a["kind"] == "folder":
                    walk(it["relationships"]["files"]["links"]["related"]["href"] + "?page[size]=100")
                else:
                    out.append(dict(path=a["materialized_path"].lstrip("/"), size=a["size"],
                                    version=a["current_version"],
                                    sha256=a["extra"]["hashes"]["sha256"]))
            url = r["links"].get("next")

    walk(f"https://api.osf.io/v2/nodes/{OSF_GUID}/files/osfstorage/?page[size]=100")
    return pd.DataFrame(out)


# ---------------------------------------------------------------- trials and participants

def trial_tables(csv):
    """Signal detection and test trials of the combined CSV, RT in ms as recorded (-1 or NaN when
    no response)."""
    sdt = csv[csv.trial_identity == "signal_detection_stimulus"].copy()
    tt = csv[csv.trial_identity == "test_stimulus"].copy()
    return sdt, tt


def exclusion_counts(csv, sdt_reading="code", tt_reading="code"):
    """Participants excluded by the SI rule (fewer than 30 of 50 signal detection trials, then
    fewer than 300 of 400 test trials) under a reading of "completed".

    sdt_reading: "code" 200 < RT < 500 ms (create_hddmdata.ipynb); "response" any response
    (RT > 0); "presented" every trial shown.
    tt_reading: "code" response with RT - t0 > 0 and RT < 2500 ms (create_hddmdata.ipynb);
    "response" any response (RT > 0); "presented" every trial shown.
    """
    sdt, tt = trial_tables(csv)
    subjects = sorted(csv.subject.unique())
    t0 = sdt[(sdt.rt > 200) & (sdt.rt < 500)].rt.mean()
    if sdt_reading == "code":
        s_ok = sdt[(sdt.rt > 200) & (sdt.rt < 500)]
    elif sdt_reading == "response":
        s_ok = sdt[sdt.rt > 0]
    else:
        s_ok = sdt
    if tt_reading == "code":
        t_ok = tt[(tt.rt > t0) & (tt.rt < 2500)]
    elif tt_reading == "response":
        t_ok = tt[tt.rt > 0]
    else:
        t_ok = tt
    n_s = s_ok.groupby("subject").size().reindex(subjects, fill_value=0)
    n_t = t_ok.groupby("subject").size().reindex(subjects, fill_value=0)
    keep1 = n_s[n_s >= 30].index
    keep2 = [s for s in keep1 if n_t[s] >= 300]
    cond = csv.drop_duplicates("subject").set_index("subject").condition
    return dict(n_total=len(subjects), excluded_sdt=len(subjects) - len(keep1),
                excluded_tt=len(keep1) - len(keep2), n_kept=len(keep2),
                by_condition={c: int((cond[keep2] == c).sum()) for c in CONDITIONS},
                kept=list(keep2), t0_ms=t0)


def build_trials(csv):
    """The analysed test trials, rebuilt from the combined CSV as create_hddmdata.ipynb builds
    them: included participants only, responses with 0 < DT and RT < 2.5 s, DT = RT - t0 in
    seconds, t0 the mean valid signal detection time over all trials (0.30992 s)."""
    ex = exclusion_counts(csv)
    sdt, tt = trial_tables(csv)
    t0 = ex["t0_ms"] / 1000
    d = tt[tt.subject.isin(ex["kept"]) & (tt.rt > 0) & (tt.rt < 2500)].copy()
    d["rt_s"] = (d.rt.round(3)) / 1000
    d["dt"] = d.rt_s - t0
    d = d[d.dt > 0].copy()
    d["correct"] = (d.correct.astype(str) == "True").astype(int)
    d["trial_num"] = d.trial_num.astype(int)
    d["block"] = np.where(d.trial_num <= 200, 1, 2)
    d["block_trial"] = np.where(d.block == 1, d.trial_num, d.trial_num - 200)
    d["coherence"] = d.condition.map(COH) / 100  # Block 1 coherence of the participant
    d["coh_pct"] = d.condition.map(COH)
    return d[["subject", "condition", "coherence", "coh_pct", "trial_num", "block",
              "block_trial", "rt_s", "dt", "correct", "motion_coherence", "motion_orientation",
              "key_press", "coherent_direction"]].reset_index(drop=True), t0


TRIAL_SCALES = {
    # reading of the trial covariate (claims file header, O1); "d" is the paper code's
    "d": lambda k: k / 100,
    "a": lambda k: k / 200,
    "b": lambda k: (k - 1) / 199,
}


def hdi(x, prob=0.89):
    """Shortest interval holding `prob` of the samples (as arviz.hdi)."""
    x = np.sort(np.asarray(x))
    n = len(x)
    k = int(np.floor(prob * n))
    widths = x[k:] - x[: n - k]
    i = int(np.argmin(widths))
    return x[i], x[i + k]


def post(trace, col, prob=0.89):
    """Posterior mean and HDI of one trace column."""
    lo, hi = hdi(trace[col].values, prob)
    return dict(mean=trace[col].mean(), lo=lo, hi=hi)


def subject_means(trace, coeff, subj_ids):
    """Posterior mean of each participant's coefficient (plot_hddm_funcs.py, add_block1_col)."""
    return pd.Series({s: trace[f"{coeff}_subj.{float(s)}"].mean() for s in subj_ids})


# ---------------------------------------------------------------- EVCL-LDDM (model_reduction.py)

class Task:
    """Timing of the task in the model: D the response-to-stimulus interval, T0 the non-decision
    time, Dp an error penalty delay (model_reduction.py: D = 1.3, T0 = 0.3, Dp = 0)."""

    def __init__(self, D=1.3, T0=0.3, Dp=0.0, q=0.67):
        self.D, self.T0, self.Dp, self.q = D, T0, Dp, q


def _ddm(A, ci, co, w, z):
    zbar = z / (A * w)
    snr = A**2 * w**2 / (ci**2 * w**2 + co**2)
    er = 1 / (1 + np.exp(2 * zbar * snr))
    dt = zbar * np.tanh(zbar * snr)
    return zbar, snr, er, dt


def _opc_target(er, task):
    q = task.q
    if er >= 0.5:  # as greedy_zpol and descriptive_zpol: only an error rate of 0.5 or more is reset
        er = 0.499
    return (1 + q) * (((1 / er - q / (1 - er)) / np.log((1 - er) / er) + (1 - q) / (1 - 2 * er))
                      ** (-1)) * (task.D + task.Dp + task.T0)


def run_model(A, ci, co, w0, z0, lr, dt, nsteps, policy, discount=1.0, gamma=None, task=None):
    """compute_timecourse_zpolicy of model_reduction.py: error rate, decision time, reward rate,
    skill w, cumulative reward and threshold at each of `nsteps` steps of `dt` trials."""
    task = task or Task()
    if gamma is None:
        gamma = 1.1891 / 10000 if policy == "descriptive" else 1.1891 / 2
    ER, DT, RR, W, RT, Z = (np.zeros(nsteps) for _ in range(6))
    w, z, rtot = w0, z0, 0.0
    for t in range(nsteps):
        zbar, snr, er, d = _ddm(A, ci, co, w, z)
        tt = d + task.D + task.T0 + task.Dp * er
        rr = (1 - er - task.q * er) / tt
        ER[t], DT[t], RR[t], W[t], RT[t], Z[t] = er, d, rr, w, rtot, z
        if t < nsteps - 1:
            w_next = w + lr * er * ((A * d) + 1.0 / (1 + co**2 / (w**2 * ci**2))
                                    * (-z / w - A * d)) / tt * dt
            rtot = rtot + (discount ** (dt * t)) * rr * dt
            if policy == "constant":
                z_next = z
            elif policy == "descriptive":
                target = _opc_target(er, task)
                z_next = max(0.01, z + gamma * (-z + target / (1 / (A * w) * np.tanh(zbar * snr)))
                             / tt * dt)
            else:  # greedy and sophisticated greedy
                target = _opc_target(er, task)
                z_next = (target * A * w) / np.tanh(zbar * snr)
            w, z = w_next, z_next
    return dict(ER=ER, DT=DT, RR=RR, w=W, Rtot=RT, z=Z)


def optimal_z0(A, ci, co, w0, lr, dt, nsteps, policy, discount=1.0, task=None):
    """calc_z0_max_for_A_w0 of model_funcs.py: the starting threshold that maximizes cumulative
    reward (policy "constant", the EVCL policy, or "sophgreedy") or the initial reward rate
    ("greedy")."""
    if policy == "greedy":
        f = lambda z: -run_model(A, ci, co, w0, z, lr, dt, nsteps, policy, discount, task=task)["RR"][0]
    else:
        f = lambda z: -np.max(run_model(A, ci, co, w0, z, lr, dt, nsteps, policy, discount,
                                        task=task)["Rtot"])
    return minimize_scalar(f, method="bounded", bounds=(0.01, 10)).x


def dt_er(A, w0, ci, co, z):
    """calc_DT_ER of model_funcs.py: the decision time at threshold z (Eq. 5)."""
    abar = A**2 * w0**2 / (ci**2 * w0**2 + co**2)
    zbar = z / (A * w0)
    return zbar * np.tanh(zbar * abar)


# Table S8 parameters: A and u(0) per condition, the shared ci, co and learning rate, dt and
# Nsteps; the Block 1 starting thresholds z0 are not in Table S8 and come from the qualitative fit
# in model_v_data_plots.ipynb (z015 = 1.07, z010 = 1.08, z05 = 0.98).
TABLE_S8 = dict(A={5: 0.62, 10: 0.67, 15: 1.13}, w0={5: 0.07, 10: 0.32, 15: 0.37},
                z0={5: 0.98, 10: 1.08, 15: 1.07}, ci=0.96, co=1.05, lr=0.03, dt=25, nsteps=8)


# ---------------------------------------------------------------- the paper's own code

def notebook_cells(path):
    """The code cells of one of the project's notebooks: (index, source, stored text output)."""
    nb = json.loads(read_bytes(path))
    out = []
    for i, c in enumerate(nb["cells"]):
        if c["cell_type"] != "code":
            continue
        txt = []
        for o in c.get("outputs", []):
            t = o.get("text") or o.get("data", {}).get("text/plain") or []
            txt.append("".join(t))
        out.append((i, "".join(c["source"]), "\n".join(txt)))
    return out


class _TorchStandIn:
    """The few torch calls model_reduction.py makes (exp, tanh, ones, zeros, tensor, max), done in
    numpy, so that the paper's own model code can run here without torch. The arithmetic is the
    same; torch would compute it in float32 (the code's stored outputs are float32)."""
    exp = staticmethod(np.exp)
    tanh = staticmethod(np.tanh)

    @staticmethod
    def ones(n):
        return np.ones(n)

    @staticmethod
    def zeros(n):
        return np.zeros(n)

    @staticmethod
    def tensor(x):
        return np.asarray(x, dtype=float)

    @staticmethod
    def max(a, b):
        return np.maximum(a, b)


def original_model():
    """Run the paper's model_reduction.py and model_funcs.py (as model_v_data_plots.ipynb does with
    execfile) with numpy in place of torch; returns their namespace (run_model,
    calc_z0_max_for_A_w0, calc_DT_ER, ...). Only the torch import lines are removed."""
    ns = dict(np=np, pd=pd, minimize_scalar=minimize_scalar, torch=_TorchStandIn,
              Variable=lambda x, requires_grad=False: x)
    for path in ("model_reduction.py", "model_funcs.py"):
        src = read_bytes(path).decode()
        src = "\n".join(l for l in src.splitlines()
                        if not l.startswith(("import torch", "from torch")))
        exec(compile(src, path, "exec"), ns)
    ns["numpify"] = lambda x: np.vstack([np.atleast_1d(np.asarray(t, dtype=float)) for t in x])
    return ns


# Pinned files: path -> (OSF file id, version, size in bytes, sha256), from the registry's target
# list (targets/osf.json), checked against the OSF API on 2026-12-21.
PINS = {
    'data/evcl1-pilot9-allcoh_197subj.csv': ('67f062e1b5a6ab19926ddd6e', 1, 42966817,
        '941860d6ad2fab205b2306c61c3390327468aee6595b916425f38f7d153508d3'),
    'data/evcl1-pilot8-allcoh_393subj.csv': ('67f062f482af687e938b809e', 1, 85780211,
        'e39cc243d7340a5b599287e986ab9ef34e7945d9264a3e43d4b418f63e846e11'),
    'hddmdata/hddmdata_evcl1_pilot9_16bins_DT_permissive_subj_criteria_df.csv': ('67f0634b00426af8c7cf73e4', 1, 11861883,
        '8cffb55af9f9ecc576d62945d75640823d5aba757e37575cc03660b2e3b6c082'),
    'hddmdata/hddmdata_evcl1_pilot9_16bins_b1_a_v_slope_int_DT_permissive_subj_criteria_df.csv': ('67f063530965ecfea2cf74a0', 1, 26188759,
        '3d8b6ac6d6cce09fc644b211c31f67cd9817f7f9259e5e481683d5ef5add8fa7'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_angle_DT_fixedtheta_order_allcoh_stats.csv': ('67f063c9509f36d86fcf72ce', 1, 126578,
        '6ae050a86b7153911c90ba246dc2980fdfeeaa8b9128d8a2acaac76ad71467d5'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_angle_fixedtheta_block2_DT_uncenteredtrials_b1finalthresh_b1drift_stats.csv': ('67f063c96e8a17a435cf6ede', 1, 258468,
        '34d47ac6ba33794e1a290c2f1f4fa1cb582cbcf5c6e2cee3a2ce8d80650609d7'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_angle_fixedtheta_block2_DT_uncenteredtrials_b1finalthresh_b1drift_vartheta_stats.csv': ('67f063cb1ba88aae01829fcb', 1, 399704,
        '7c683aeae7a4c36a3d8f32ddbf3a7066da5e1014b03474891e299f5437988f6c'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_angle_fixedtheta_s10_block1_DT_uncenteredtrials_stats.csv': ('67f063ce82af687e938b812d', 1, 62541,
        'ba4eaf424047d43e15bc524b16051f380e42fa6397f4468935aef3b48430fe29'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_angle_fixedtheta_s15_block1_DT_uncenteredtrials_stats.csv': ('67f063ce82af687e938b812f', 1, 63223,
        '6ab9a9705ef4dfd9fd22414973fd21588067953c2f016ec68220cda71adaca4c'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_angle_fixedtheta_s5_block1_DT_uncenteredtrials_stats.csv': ('67f063cbb4dd270f5482a8a1', 1, 72732,
        'e74f1c099cb961d2e804bfb23a84eb16753da46ca1569f5bce0ea8835c0d447a'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_100trials_in_block2_HDDMnn_stats.csv': ('67f063d80965ecfea2cf74e2', 1, 231569,
        '4ee5f5fe2ebc1d102996d3b45cf7b1b62cd2b475c85f6b5db3dead30aa129d4b'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_10trials_in_block2_HDDMnn_stats.csv': ('67f063d2dc0eeec2cbb256e7', 1, 233052,
        '239064d7732047ae28ba21fefa3e406ea8e6fd0a85ba0059733aabed0e751f9c'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_125trials_in_block2_HDDMnn_stats.csv': ('67f063da00bcc1f051829ac8', 1, 231727,
        '0bd1fbcfc31359c9002795018560ca32457a3e93a6fafd164a72e0cdcb585ae1'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_150trials_in_block2_HDDMnn_stats.csv': ('67f063db82af687e938b8138', 1, 231676,
        '1c9c3a0d1833868b9c82c3bf1312fa4fbaad5b349bce731518417991877df629'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_15trials_in_block2_HDDMnn_stats.csv': ('67f063d3923b1eee92b2511c', 1, 230984,
        '5340619db7be1fe98d8063519214bc4ab03b9082748eb561ee757183de1f14e3'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_175trials_in_block2_HDDMnn_stats.csv': ('67f063deb12e6f5c56b2513b', 1, 231552,
        'ee527618f366c4185ab9a478f697c230be4886882b1f36b21ce721fb382b48f5'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_200trials_in_block2_HDDMnn_stats.csv': ('67f063dee15877176f8b817d', 1, 231959,
        '190a2fdb8c533de576cf1150443dab9e0d68d42b3f1853d0f572f72a18ea7d29'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_35trials_in_block2_HDDMnn_stats.csv': ('67f063d496710dbcf282993e', 1, 232981,
        '45aed01f9d5e2ab9731376a34facc24b0e2ee0dcff437f2d6b71fe2bcfc1a39e'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_50trials_in_block2_HDDMnn_stats.csv': ('67f063d6923b1eee92b2511e', 1, 232112,
        '1bc4c0f941ac5b64d91ac244a2b07718a99eeccc43c7208b105f468b16db4f08'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_5trials_in_block2_HDDMnn_stats.csv': ('67f063d0a6696430348b80eb', 1, 233554,
        'ba346bd8635033b911c7afe27c42b672aa4b3f1d88ddc3f1b885f843c7664552'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_75trials_in_block2_HDDMnn_stats.csv': ('67f063d882af687e938b8135', 1, 232835,
        '23da88f1228e263dde689e16cd22314349c1e85e219b70346e835ea420d989e9'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_nointeraction_HDDMnn_stats.csv': ('67f063e0e15877176f8b8181', 1, 196381,
        'b2fbccbd8dc9b85e151ef0b8d9ec45094d541eb6a2313445ea3972e394b20814'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_s10_block1_DT_uncenteredtrials_stats.csv': ('67f063e3a6696430348b80f5', 1, 31090,
        'ad8a5f63ea6a1f27567ce829070b7ac28038e3c590b2247bffdde4080e3224a3'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_s15_block1_DT_uncenteredtrials_stats.csv': ('67f063e500426af8c7cf74ce', 1, 31634,
        '82bbf2c5aaf0f2fb6c232601098308455da89a61516087d7d163f1766be5b103'),
    'hddmfits/stats/hddm_evcl1-pilot9_reg_ddm_s5_block1_DT_uncenteredtrials_stats.csv': ('67f063e10965ecfea2cf74e7', 1, 36143,
        '3cbe1bcf3c000969e011edee245afd0fed976d1d2cf9c14efe1600486eea3a14'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_angle_DT_fixedtheta_order_allcoh_traces.csv': ('67f0640f0965ecfea2cf7500', 1, 25326987,
        '1e5f8b678191466faff26c7ecb1996fd3177b73f511b29ddb8d4f30a9c966f3e'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_angle_fixedtheta_block2_DT_uncenteredtrials_b1finalthresh_b1drift_traces.csv': ('67f06436b12e6f5c56b2518f', 1, 75877345,
        '521cdc27dd86713591f52d6e596dc7b0af7e9a417381d8ab12ec79182530c53e'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_angle_fixedtheta_block2_DT_uncenteredtrials_b1finalthresh_b1drift_vartheta_traces.csv': ('67f0646d2656c7570ab259f0', 1, 113674282,
        '360628d8261c2a2dc93874a432f7053f13fdc9f89e79cf407740a5aab316275c'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_angle_fixedtheta_s10_block1_DT_uncenteredtrials_traces.csv': ('67f0645996710dbcf2829962', 1, 18479681,
        '7e250103e8e48da8ff74fe471b9588b08bef7e94d8221247b16c1d1ec63e6ae6'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_angle_fixedtheta_s15_block1_DT_uncenteredtrials_traces.csv': ('67f0646de15877176f8b81a4', 1, 18783987,
        '4206c292a135f603ccfea1d150060842aaae5dfffeb486f793e63a1cacc57bc3'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_angle_fixedtheta_s5_block1_DT_uncenteredtrials_traces.csv': ('67f06449b12e6f5c56b2519f', 1, 21607556,
        '1610adcc957a6e6eec9ad78f6887e40941c6def9354b39d9553d9520be47759d'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_100trials_in_block2_HDDMnn_traces.csv': ('67f06559b2867b70b96dddc3', 1, 67395340,
        '5b54da1c3f8036f4b8318ec753efeecf001eae22ecc4bfbcc46affe15ef0c401'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_10trials_in_block2_HDDMnn_traces.csv': ('67f064aa2c6a0b9bf1b25c4f', 1, 67871600,
        '86465fa7c6acc6a74a758b384116ec2b657e6da5131ab58de56ae8ef2c68a457'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_125trials_in_block2_HDDMnn_traces.csv': ('67f06558509f36d86fcf7367', 1, 67414446,
        '96216f8e8ef824eb4aad4e002e44d7f16f6a3eb3551349df87966815d8e33ec2'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_150trials_in_block2_HDDMnn_traces.csv': ('67f06596e15877176f8b81f1', 1, 67411876,
        '259b67beec8fdba1c6065d557cb5f7922f70897466142530288b389f1d7b861b'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_15trials_in_block2_HDDMnn_traces.csv': ('67f064e5a6696430348b815a', 1, 67595233,
        '80b11a7ecea12260207a73310cccbc8da9ae3efcd45b193ab06b74508bdd6ac1'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_175trials_in_block2_HDDMnn_traces.csv': ('67f06597923b1eee92b251f1', 1, 67272231,
        '19c6bc675b397d6765add65147afb9730365e11d71f01800eb389d708b569272'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_200trials_in_block2_HDDMnn_traces.csv': ('67f065cfb2867b70b96dde95', 1, 67471014,
        'ea408ee6a5901560d14e2aab307fb53f139b4620912aac8844cb80af27ca828c'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_35trials_in_block2_HDDMnn_traces.csv': ('67f064e5b5a6ab19926ddf85', 1, 67445970,
        'cb44b885ad1d12326fd03892b364789a185013c062d8d6f2c811a5d1b4dc5183'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_50trials_in_block2_HDDMnn_traces.csv': ('67f06521b12e6f5c56b2525c', 1, 67523628,
        '1621869f17485a5364731e2eb903fc8296441d1a2c189bc0409555fa693fcac9'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_5trials_in_block2_HDDMnn_traces.csv': ('67f064aadc0eeec2cbb2571f', 1, 67795468,
        '448af87d2e705a41806e98c2b8e83bf5593b18cba09b9bef5a6c5d442641c837'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_75trials_in_block2_HDDMnn_traces.csv': ('67f06521dc0eeec2cbb25734', 1, 67450012,
        'a2c0ec1b8ddd24ad4cfdb26863592f5964c23f0cffac819ce8016997499910d2'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_HDDMnn_traces.csv': ('67f065cf923b1eee92b25218', 1, 67568752,
        'e131015c9afaf2b407473e7bb2a72e08efbfb24e6b4e27347bf5f182efb68238'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_block2_DT_uncenteredtrials_b1finalthresh_b1drift_t0smallerdefaults_nointeraction_HDDMnn_traces.csv': ('67f065fd24b06fc06e829958', 1, 57786001,
        '3baeaeef31b7f2231a54365f4360d854aa35ee957de90bb58a58261c8766a6c7'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_s10_block1_DT_uncenteredtrials_traces.csv': ('67f065ece9419016c28b80df', 1, 9204993,
        'fec5fa246b480a11de7ff39abe5718a91d9642a3378da405b7a8c2b90b5552ea'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_s15_block1_DT_uncenteredtrials_traces.csv': ('67f065f5b5a6ab19926de073', 1, 9366023,
        'db5200b50218d753893264b82d02fc623188834576a25b046a9488c8a792f03d'),
    'hddmfits/traces/hddm_evcl1-pilot9_reg_ddm_s5_block1_DT_uncenteredtrials_traces.csv': ('67f065e1c80a039bc56dde1d', 1, 10777752,
        '90e3c18274e59e98f6f12e64ff8fa61404e7023e103253ba605d1ffd8f04438b'),
    'rawdata/06jv8uf7q4cxyv5ls3e2cwrt.json': ('67f066876e8a17a435cf6fcf', 1, 888272,
        '38b3188289d5968d38de92bf6b2f5812b89e2330c3c205b7ec4f97e847cc36ed'),
    'rawdata/088ra19httios522j5owbdbx.json': ('67f066b5e15877176f8b829a', 1, 873367,
        'bff8f7b9721d2ed33bb70f53e70ba7bb6fdaae3e0415c829248590f8b594eb65'),
    'rawdata/09w1fgb1xmu3pq8q2ecvw4v4.json': ('67f066a1e9419016c28b8110', 1, 875890,
        'a6209929bcbf654c957b64ee349f7ce90755ab3eda3b349762c4d6524bd9e0e3'),
    'rawdata/0crjlimjoqfo3uq9djl0qh9z.json': ('67f06660990e1ea10f8299ba', 1, 877394,
        '17eb8ca35310101526a29ce54db92da6af372ba0655fe70a3101b0e735b77fa0'),
    'rawdata/0cvwk12gj42paoueol6dw6b0.json': ('67f0666019c6f39c60b25965', 1, 880666,
        '8ddd3253b6936bfd108799b45e1c24d4c6d4729ed80f29ba6b2516721a72b438'),
    'rawdata/0iekh3rvrf00824xee2u3hh2.json': ('67f066650965ecfea2cf7676', 1, 882480,
        '60734d13aae882c63e2d3ee6fc1efe6f499290dd4dd46e1b7c6a506bd21da1e4'),
    'rawdata/0r3doy6eyet47h0xfin0s8m9.json': ('67f06665e15877176f8b826b', 1, 880684,
        '21c51f736705f75c153c1d82012b8d6dda57e3260523377d395e3cdfd706324f'),
    'rawdata/1gtejrmroezufloatuztfhgm.json': ('67f066680965ecfea2cf7682', 1, 882131,
        '8b2351c2d2eb0e8c9c37fc0fc58549ca622fa87a877465288366667ebe54aa2e'),
    'rawdata/1v4j55dnw3c5n4rvrlflyg52.json': ('67f0666824b06fc06e829984', 1, 884394,
        'b960f4123a0d317dc851c2c9f9947ef99f849ed88565ac57e2167588e6fff396'),
    'rawdata/1z7h3f6qknrjsb02ly0bgtzo.json': ('67f0666bdc0eeec2cbb257a5', 1, 880980,
        '665380c6ab124f1055945fd5c32620e8948ee69cd9dcc3422d7a80a02a2f83b1'),
    'rawdata/2dmfx23d8n90oy3n349oo89x.json': ('67f0666a0965ecfea2cf7686', 1, 879904,
        '74b5b5a74a1e1825c9e537dd0b116d81d0fb2b4874ba370543cb45bec0846da2'),
    'rawdata/2k9xsuaqh0gp4j2h1ikw9ij0.json': ('67f0666e24b06fc06e829988', 1, 885850,
        '4d1a595880afa9b2641d44945303590bd79101dacfdd4027e391e62a7a830d74'),
    'rawdata/2snkdpjga8ylxlg13mwyhbxy.json': ('67f0666d82af687e938b829b', 1, 876739,
        'ce501c09da0009a75c97f11ea99b731e0e4b84fb0acecb3eb860b3412dffc7e3'),
    'rawdata/2xvxxw0vj4ktx1kmoawnis7q.json': ('67f0666fb12e6f5c56b25317', 1, 883918,
        '64c7e1aa98d02a2a721b7d5d5f5b33c812d73d91f5c399554188760c2b05d1a1'),
    'rawdata/32v79k9dlxk806ajtghyaqqg.json': ('67f066a4b5a6ab19926de0d6', 1, 885858,
        '1911ce993b58e62307f0e92128cd535eba7ae019b310745c0b480f8804acdcec'),
    'rawdata/37pki3qutigj8himkj6f0tvz.json': ('67f066a9c80a039bc56dde67', 1, 885739,
        '08f55fce3f4d2f35ddde07ababab3b135304d38cb736722a876032045d0b5142'),
    'rawdata/38upefa0qnx6thaqa5rnxu10.json': ('67f066a7a6696430348b8260', 1, 889334,
        'b894643e31de32c77d1659fe6453d24d2be788517470e91281d5650de4f924ab'),
    'rawdata/3mm6kn93xg2qhv5ul6cuaodb.json': ('67f06672b5a6ab19926de0ae', 1, 883787,
        'da7b0b12a80f914bd1ac9af8f442dd4acabfc1df428f0a837e1ca172532fc1f2'),
    'rawdata/40dx5xc6dqeq00emzs0ahzp9.json': ('67f066a900426af8c7cf766e', 1, 882561,
        'c4c74902f944815ef92392626231536878c296bb4a13ea7398ca4cf9bcd84929'),
    'rawdata/40mvsjpa0zsnmnfqs4iqacco.json': ('67f066aeb12e6f5c56b25344', 1, 877972,
        'e1e4fd8fb923a98cad885bc98c52000a7742e091aef4876b50c1927de36e6bbf'),
    'rawdata/44eeys71b8akhhgcut27upt7.json': ('67f066abc80a039bc56dde69', 1, 876955,
        'a7dece95358ec183528b5af5de0ea843ad249d6e7650de5d9964b45dd909a28c'),
    'rawdata/4fwq7gq8arkbkof0oos3re1z.json': ('67f06672923b1eee92b2527f', 1, 880486,
        'fca1f071cb591461eaf484e65ab2af092bd009638895e3d47a42d27d3baea3ee'),
    'rawdata/4mnf34oq7nyjglgh74mksrgk.json': ('67f0667582af687e938b829f', 1, 880645,
        'b565d3b89adee8f129ae8691cc86c423010c0b651a895d343446cd740adfabfa'),
    'rawdata/4oxfjdfclwrpq5las488ocsy.json': ('67f066750965ecfea2cf7694', 1, 885136,
        '2240255adef792bb874158b50ee801e859c93d7fc3a4f6ed471f3dff69546192'),
    'rawdata/4q6ss05p8jrjh4v8sznt2h38.json': ('67f0667ab5a6ab19926de0b1', 1, 880487,
        '89989969b73bc643dbf4e22d062c7f66719098d9e8175e55cb36589090f739d2'),
    'rawdata/4qmvj54ptk42whp8qanb373l.json': ('67f06679923b1eee92b25284', 1, 878886,
        'ec63d94a5484c269d9e0d9a240c8674d39c004799137a2bbadf4691014915ba1'),
    'rawdata/54fwfh9tn42geeq4c5tu61ox.json': ('67f066aeb12e6f5c56b25346', 1, 874807,
        'ff7f2c00823172dab88178c95378106819f6b11e4599feeac32ee31abd6f8e31'),
    'rawdata/5cc9kzy1tbf47bfg2yoy5nas.json': ('67f0667be15877176f8b8283', 1, 880573,
        '9b41d6a4c8139743e86b89989407989f27d06ab70dbd5899658307969c98e22b'),
    'rawdata/5eeelfqck0ypfass36zu3if4.json': ('67f0667eb5a6ab19926de0c1', 1, 881492,
        'e472c039d18d9045e0384ef83acf5c7e3153a2227ee4a47729cc96baff332ec3'),
    'rawdata/5ihmchphzqzsb5wtgexf7jv5.json': ('67f0667eb2867b70b96ddef9', 1, 880614,
        'f79f0f3b7e30a704eb40fab7493c230eebbe76c60a91cfebaeeea2c12ef73f34'),
    'rawdata/5jz5zjwiotocen6r4dyddtts.json': ('67f0668182af687e938b82a1', 1, 883641,
        'c8cc8df69759488869e358324612c8b1b24bccb3ddf83bbe683c3f650f8b19b0'),
    'rawdata/5zuzkzwo4l60ld5ht4zsp3ah.json': ('67f06681990e1ea10f8299c8', 1, 886742,
        'c430995665cb7f2fc01497c4420d88890746e372308d81e0785bd566c16f34f3'),
    'rawdata/6br3lqvjt8xfdg255hbd9x1v.json': ('67f0668500426af8c7cf765b', 1, 885988,
        '37d4ecde357507b0db13d7cd715444b9b3e8594ff72311bd756a3b66113f4dfe'),
    'rawdata/6drtc368q6p36rt9qjsr1ydm.json': ('67f06686c80a039bc56dde56', 1, 880861,
        'c8574afbbb527f5bd025e464309d40f3a8042eb54492469b9a417a7d9da30518'),
    'rawdata/73r2imzqh2hzgiq07xyoxmx0.json': ('67f066b082af687e938b82b2', 1, 882438,
        '544c81c22461502c495e35b6e0b74ac055f7e189e3888a9adb5eb8b168f610a4'),
    'rawdata/73z4ycqugb9j8xzrh1tcpmfx.json': ('67f066b20965ecfea2cf76c9', 1, 880802,
        '82c99972f317c89a24dc88c00d111502ef9c36c11b82556b65a7cd6af7ac812a'),
    'rawdata/74fd9z2mpgv5pqdu3qk41tli.json': ('67f066b6b2867b70b96ddf1a', 1, 881137,
        '2e14b6a9d052ce7150daa00f3f5823817997c2466514c0ebfdb514d164f083ca'),
    'rawdata/7b6xmqgo1ilbolzbhfuj4pkx.json': ('67f06689990e1ea10f8299cc', 1, 874110,
        '20111cfd8de44fb7b069d1a210f7eebc4985c5c7f994d70a0b112b260584ba7c'),
    'rawdata/7iz00hy44gavvzda0k2sfhd5.json': ('67f0668aa6696430348b824e', 1, 887134,
        '6c1cb209fb7d3629063f10a18e6f88a93fa1e9fb3bd700ce2370ee055e9f1d92'),
    'rawdata/7to8kidbzq23d99mmzqmpano.json': ('67f0668c0965ecfea2cf76a1', 1, 878441,
        'c11f70e9ac180da6c2e561b13c1905e22b56f7c6b291d5a6996532970e0068d4'),
    'rawdata/7yp9fyrpdejyhzcz57z8vziy.json': ('67f0668cdc0eeec2cbb257a9', 1, 889430,
        'e87d010cf8d5bcc9fa854a783c7d7bf44cf54b1dcd027fefdf547c8ace6fa686'),
    'rawdata/8amxbhcwnopisn5jwnncqnms.json': ('67f0668fc80a039bc56dde5e', 1, 883304,
        'bc2e175cbc8aa3550fe22ecdd99979f911968a8a49bf6143f8ba90ad7b4b4ead'),
    'rawdata/8bkdi2u31ut6zkrpi9r49sg6.json': ('67f06691923b1eee92b2529b', 1, 879917,
        'f518f1bdf8944954b17a6a3e9e52ee7e4c42bea52991d088d99a0384168bd122'),
    'rawdata/8d48lx4pvwoc6diltkvq89hh.json': ('67f06691923b1eee92b25299', 1, 883143,
        'd12bc6176433e3b7a5dc16f7064245eb8da871efd690f1da7571716707cfd0dc'),
    'rawdata/8py9393nthuln0ghswjha0wn.json': ('67f06693509f36d86fcf73f0', 1, 884242,
        '351508a42a75c879b176c7df6462762c9030b2b931005741f991982674199c33'),
    'rawdata/8sbx1dm1cun024zrs2hdf2ff.json': ('67f06695923b1eee92b2529e', 1, 879728,
        '4ddbd5df9cffecc7c0a92c09a7bb37996bd8e70835084493e93ce4d14f530479'),
    'rawdata/8zq9lze7uvgu7hwf8p3o79u3.json': ('67f0669696710dbcf28299c3', 1, 880597,
        'dbec08ac6b9fd4934dee0f23fc6c3ba2e3b595763c4be4fa7d9f0579969c732d'),
    'rawdata/9b7erdfsegy1a2vr7pvmf8j8.json': ('67f0669a923b1eee92b252a1', 1, 881468,
        '6e1c7c35f2544575f9f8cc3e59436f2fa29fe46a7f3e085cd54dfd9bf08f4953'),
    'rawdata/9c6coub55bafuk8s5ps5uopj.json': ('67f06698509f36d86fcf73f2', 1, 880534,
        '89f838adb6d6f5f923a16b50a4453230c6c70d898b2f7b9711cb7d1b40e4ace6'),
    'rawdata/9fd1g7yxbpbnao6s159zq48u.json': ('67f0669bdc0eeec2cbb257ad', 1, 889662,
        'f19506563572dbd8cb406f5e64612656ccb647f538ce5aecdde80f9f80808547'),
    'rawdata/9gz4eqmndoviisiqhwkpcdch.json': ('67f0669de9419016c28b810e', 1, 885108,
        '675fe9068349f18aa75492b12b16516efc7c07297ec91585c61b95a2a60bec22'),
    'rawdata/9mlt3gnpx12zdsdflyjro11e.json': ('67f0669ec80a039bc56dde64', 1, 878963,
        '6025f1186c0f47870f23f5c2ddb1a518e4eef5dacf5ab5d1321ed5508b10df88'),
    'rawdata/9qsc1p0vqv2uokr9hf2y3yzr.json': ('67f0669fa6696430348b825a', 1, 881748,
        'bd60f149cca4c5c1c5959f761608efda7a30aaee801433b15ffc42f3a8e8fd5b'),
    'rawdata/9xu86phfgvot2kc85kgrrp4a.json': ('67f066a4b12e6f5c56b25333', 1, 889576,
        'd5db6285ccf515a6ca89fc996306aa7dbda7e4f8d9d227b802763cf149570aa0'),
    'rawdata/ahspczrz3pcrf3f592fb2a4h.json': ('67f066ba82af687e938b82b6', 1, 883349,
        '68148b93f077597218b8d4a3a9f5f15e9067cb28de9233fd22de3a7cba8445ca'),
    'rawdata/ahugmuumh5ffbrj7cxmo4732.json': ('67f066bd19c6f39c60b2597e', 1, 882942,
        'c994c180486b88d35b5fcd6cf4d1f55914c231537d267e3b615ff57fe6320626'),
    'rawdata/b4n7x4kase6o1pl9mk91cqpc.json': ('67f066bc82af687e938b82b8', 1, 886212,
        'bd277eb7a0a2964d572823b221856615ae2b9fca0cd7dc59eb2cfcc004eb8004'),
    'rawdata/b6pdj1teq8jtn6lwp3g32nwr.json': ('67f066bfb5a6ab19926de0de', 1, 880985,
        '23fe118af41e844e45eaa1ffa8b551688fe008ae0b1bc353dc82a03abc50a8cb'),
    'rawdata/bcctsf6ijq6c6zshy5602abq.json': ('67f066c2990e1ea10f8299f4', 1, 886696,
        'a5f20322b418842fb896d7408b939e88f1e3ef54cc9bbbe4e82e1147a4c83dc0'),
    'rawdata/bk44w98062gksah2lmpa02y7.json': ('67f066c26e8a17a435cf6fe6', 1, 894935,
        'a98794ae0c591b0ac8f8f1866db5287b60fe8cc6d62d7b20ca3e99a419c66545'),
    'rawdata/bxq60gi4vihtc5lg0ylq3bdx.json': ('67f066c524b06fc06e8299a6', 1, 880305,
        '1a796b735d75132e7424d631cb18319439c4f543a48df2598c67fe25eff1fd17'),
    'rawdata/bxwf1zmycjd6awjj569zvcig.json': ('67f066c86e8a17a435cf6fea', 1, 872634,
        'f5b338335411aec58ba683c26acea13ccfb700d8e29cc738cc92772b03c516a9'),
    'rawdata/c63a9vyo7h2d579qylp4id69.json': ('67f066cd0965ecfea2cf76d6', 1, 872092,
        '8d8fcc1bd35c378f6e73e68833255beb1eabd3b1cb614927837bd258e7d90347'),
    'rawdata/c6iwd3c91bnsu2l03vymrjcd.json': ('67f066c7509f36d86fcf7408', 1, 883949,
        '1481dae865bc6d87d24fe79afb112592292284aedc6cfda1b838bb4e8d9ffec1'),
    'rawdata/cihs1q4pgdaznobo9nbu8bm4.json': ('67f066cde15877176f8b82ae', 1, 878644,
        '1395923a3a615254d52c913e3ebe9b5bc244de08f7ad962379894d0b1d2494f8'),
    'rawdata/csr6tagb4h8h3ii31itlu146.json': ('67f066d0e15877176f8b82b0', 1, 880911,
        'd71ba222617f31a1f23ea238e07c6400d11f53872c30698d96fb173aba72afd4'),
    'rawdata/ctg4z27pccxcq3er542yrhgn.json': ('67f066cf82af687e938b82be', 1, 886169,
        'bccf06bd5542711e5109f119b8f98ad70ca9b5b590c69f29aabeb8991eab23fe'),
    'rawdata/dexx0s4fz8vsit24nbfhgrhi.json': ('67f066d5b2867b70b96ddf35', 1, 886201,
        '3fe7b1da6f5e68e3051d7509a911dde69856d670f94af450f7b65a56ee17faf2'),
    'rawdata/dh5vdij3dcft7j24l602hutr.json': ('67f066d300426af8c7cf7685', 1, 880461,
        '4f8cdb42728352ed583fe6a21ce96c9b6e4404cd9c3354899abfa6840a8733de'),
    'rawdata/ditx4zhbvb97xuusbcopch1x.json': ('67f066d925bb231e738298ff', 1, 889286,
        '27c978c7b12932335faf344a228eb748325cc10ec02c14f72f351e2d7caf91ec'),
    'rawdata/dlxdb3mincjyf3e9ab7nudah.json': ('67f066d8b2867b70b96ddf37', 1, 878985,
        '24ab0b61d78b0af5361721a9b09791388b32b62b3e84f503fb8c70fed843ccbc'),
    'rawdata/dtm6x6rho9u4n3nexg40kjdj.json': ('67f066dac80a039bc56dde6d', 1, 880633,
        'd6d660c0411e8ec5c854b5c14e6ffb5e36a89e84a714cc718560e679adb9a711'),
    'rawdata/e0nunhn9yyck8ogzctm1o3hi.json': ('67f066dcb2867b70b96ddf3b', 1, 882694,
        'd760ba8284db640c33dd548563ad6fc06d85b4f7cfc3c1b8c552b4b7065f3481'),
    'rawdata/e6ivynwn2yumu12620ke070d.json': ('67f066dce15877176f8b82bb', 1, 879675,
        'b038e4b48a48ab68693fff6a21e509c33c19e3a36aacfe3855d150ece41fb8e2'),
    'rawdata/e8ypa56th3bamkjz1ywjb1ho.json': ('67f066e1b5a6ab19926de0f9', 1, 880730,
        'f4dd8a2224d36a3b922113a57c74ae70b22e08141b2c648c8cf586c671c2588b'),
    'rawdata/ebfb2hruhq7ekfz5k63oj7bc.json': ('67f066dfe15877176f8b82bf', 1, 880065,
        '0d51071db387c11e964949d177c67b8b04c298add3c65af658291d71b7607a96'),
    'rawdata/eo2d8z9bls4bd877812twm3c.json': ('67f066e119c6f39c60b2599f', 1, 891557,
        'dd290689e43ddabe1ee7db637fb9ce0dcf39d161d143e555c41470ae6e76a95a'),
    'rawdata/f7w3cvcyog5fzu69q2qlhvvj.json': ('67f066e482af687e938b82cc', 1, 880742,
        'cf7d91dd54c1d385b985b66d9878c944a5dc751c68c41a2b1469f8aedf5948a6'),
    'rawdata/ffbt9tsn52d83sdmgpthgpdk.json': ('67f066e400426af8c7cf768a', 1, 880161,
        '27cf87728c8046fcc078e59632345e5f868de20a81c7ddb56569a84ba9a94051'),
    'rawdata/fj2zu2hvak8plttxxdvl05ug.json': ('67f066e719c6f39c60b259a3', 1, 886523,
        '47148344c2b063cb2cc76a9962ff2bdda66a09fd6f6525b1e5d7251aab51ef45'),
    'rawdata/fsf45fhjemy4f6iciuxi18jc.json': ('67f066e982af687e938b82cf', 1, 881055,
        '51e2c8cd76b7743dd5cd3288a7808d6fb062ce101505eef7797c2b08a9972b1b'),
    'rawdata/fu9hwtskszehlced4xvmftn3.json': ('67f066eaa6696430348b82a1', 1, 901223,
        'af018b29ec912864eb4ca371155512e94b6efd4cd78524442cd65a60ea7853df'),
    'rawdata/fyhi9txt27hbecz2t6eck5o1.json': ('67f066edc80a039bc56dde71', 1, 874064,
        '269ed6a0124566a03515847e4d7a89b45b646aed4425c0004d092189545f5f5d'),
    'rawdata/g2lhxgkk4mzytp6j33ieucgs.json': ('67f066eca6696430348b82a3', 1, 878806,
        '192f2819521cdee306ba2aac6c479b650e2b6e51f4d2060153fc609680468709'),
    'rawdata/g67xpwwqkhlvextro28y1cig.json': ('67f066f2b2867b70b96ddf4c', 1, 882827,
        '4cd48c9c6d9af00f279c51043a46e7d9dd1523126163a6abd997f7028a9bd36b'),
    'rawdata/g6mubbdae2cevsn1vusetou6.json': ('67f066eee15877176f8b82d4', 1, 885967,
        'e40804c1a2c5914a399716a3fa4196b7440c633c2c23a25c451f438ca9088020'),
    'rawdata/g8y5bq9htdj5wq64g1ys4xjb.json': ('67f066f424b06fc06e8299b6', 1, 879600,
        '9b392a9b47b29ecf4199fe14a6730283da3ebdc30b1257ce09faad08bfcd0fdd'),
    'rawdata/g8yf4g988o18rysnoykml8nv.json': ('67f066f0a6696430348b82a5', 1, 885649,
        '207e2d9ba15fa502fe9380bd9d29da7f57856df1b35454e8ae9594907fb3614e'),
    'rawdata/gcfdd9zg6e43yx4l79i19q24.json': ('67f066f5b2867b70b96ddf4e', 1, 883061,
        'eb5b510e0cc9dcfbf77f32e0314cbe2dd691b1c92577b85636ee59e6bf4dd662'),
    'rawdata/gfkiwy0aw0ciwxmclj7tv4t0.json': ('67f066f60965ecfea2cf7716', 1, 888640,
        '71a621bdbbc4cce8287aed5e31b488e0a3973419d280fb60308d55ef4e284e9a'),
    'rawdata/gh1fztvs535vxtuuibjdqpg1.json': ('67f066fa6421e5e3536de275', 1, 880979,
        'be703159d1ef16f2007c29a842bf24eab4d663f5d684db801c4e7a1a749f7e24'),
    'rawdata/gnmd4xm56wd62agq5ufmw14o.json': ('67f066f91ba88aae0182a028', 1, 886104,
        'ffeb89e654a178101d4c4e8335f6258394f7194e20a3f9e03e9e1568bfdb758c'),
    'rawdata/gogy9ar5zxiv6gdncdpx88y8.json': ('67f066fe6e8a17a435cf6ffd', 1, 889367,
        '5a74b38b3b1d2113e19fa21a5c7d8ce296778d4268766eba0c16e3b152a2b402'),
    'rawdata/gu91rj5o9ezz1b88w385fqsx.json': ('67f066fe82af687e938b82e7', 1, 882200,
        'a9c55e284aa10f09297f9779e065e85bab4ecabc9e312a83123e33a98c0d76bd'),
    'rawdata/guoqep4n87nybotrxvplec4f.json': ('67f067020965ecfea2cf771c', 1, 874535,
        'a062907ade9e050564de934c84e7c4926dd1a22b4ec9a56d99e648665b819e2e'),
    'rawdata/gw4wqltic1l9uu1gnjgojdtc.json': ('67f06702923b1eee92b252cb', 1, 890339,
        'f22dfd6b0f09ce8219ea13d9c4dedb13a06b3b6b24d939bfe8a196e614ab6987'),
    'rawdata/gxi253aq6lhl3h4sflaay6os.json': ('67f0670582af687e938b82e9', 1, 887901,
        'b7a85cec40dfd5b2131e63d71f6e9643c7b96f3caea703ab22edbf298351e1d5'),
    'rawdata/hdb2gwnat2gnjwi1hc2clpa0.json': ('67f06705e15877176f8b82da', 1, 882174,
        '920335cdf96578bf67860f7484671c3ceafbc02311e6ae0f78cf529fd8a031aa'),
    'rawdata/hhjc0rnlsilq0tbkjmrkt1jy.json': ('67f0670ab2867b70b96ddf75', 1, 886434,
        'fccc465bda4eae79de008dd1dcc332a0c60ed4627ad5b31e9e749c0f4f831988'),
    'rawdata/hhkwal196t480wdh0uyxn6ul.json': ('67f0670aa6696430348b82be', 1, 875811,
        '10b0b9be01c5bcbd552c2f1903c8f544221ed70cb9adf3f658cc0e0d561299eb'),
    'rawdata/hhuzl8mnclnu129q191f5hl6.json': ('67f0670de15877176f8b82dc', 1, 883988,
        'bc90293681a159e549d42e57ba08d3932ada92355998dad818c0a2a502dd9bb4'),
    'rawdata/hw2r743fve574rse9lf9v2bn.json': ('67f0670d509f36d86fcf7418', 1, 880201,
        'cecd0227294dd13228582262269e133a70940da0c5b2a0bfb550f339920eaf7d'),
    'rawdata/hzvba6t9nov3zfl8u0w5l7cy.json': ('67f06713923b1eee92b252cf', 1, 880994,
        '8cba5f6ba4f7d80106eaba9797b1ffa203cd0fe60badedc6bef243c14935dcc3'),
    'rawdata/i204ef6tjvqma41l7qz8xdli.json': ('67f06711990e1ea10f829a1d', 1, 875147,
        '6f68ed976bbcd8fae26c0001acfa171f96510c021811526c1bf8b55ae28f60b3'),
    'rawdata/ibmw3wm9e6ke3zmjip4l6y40.json': ('67f06716c80a039bc56dde88', 1, 873594,
        'dadeac0c7835fbd86767b71963aa538e2576fb8abb451228f18e41d7fd9f890d'),
    'rawdata/iev0q7et7heutci1my6a0y7e.json': ('67f06719b12e6f5c56b253cd', 1, 888624,
        '67a5e5cf8faaaf23e127d6f1b5929979093ce527e2d5751b5580d13f5f084c28'),
    'rawdata/itx3i3qwx87hglb0dsolka95.json': ('67f0671b509f36d86fcf7430', 1, 880644,
        '86fa3f52edb58bd7c7ea1f684df53c936c183792d10cb4847c353bea7786069e'),
    'rawdata/j0yo86uvtwtq7nmiq2u2mgw4.json': ('67f0671c0965ecfea2cf772d', 1, 883030,
        '3ba520478ea5200f877b6c6412c7ef11cdb705858583d4f075f0b6c9b1af4d43'),
    'rawdata/j24oobr6fe5142ojk30i3sj0.json': ('67f06721b12e6f5c56b253d7', 1, 879416,
        '50356ef1b73e2f42f2fc39239bd3bad9efed0b6dd021de62532c2ec0f9680aeb'),
    'rawdata/j7lhffe0iwmo4x561mnp4szq.json': ('67f0671fb12e6f5c56b253d5', 1, 887691,
        'e18decbd4ea17e5c9a0e39617d19c6b7a27ad5a6f69c71f7173e622e5a40ea84'),
    'rawdata/j8dwtm5sehhshj9e1v9onzlo.json': ('67f0671e25bb231e73829918', 1, 881992,
        '206cd5d1cc32c638672f505cb2687ac02fec792e25991894b27df0524b431acd'),
    'rawdata/jo1y4t71vmqutnktwnki8dd3.json': ('67f06721923b1eee92b252d7', 1, 883100,
        'e18899bf2dc4d61fd9a78968fe6fe077fb86015cd10323746e2bc5092bbe995b'),
    'rawdata/jq1rwohczyc0gwohxo3hinme.json': ('67f06724923b1eee92b252db', 1, 882741,
        'fbeba2bcb94fc9eacf3139d7bd7dea5d2f01ecf4213803a922c0d823ea8f405f'),
    'rawdata/kau308gjeo05chffmoqug151.json': ('67f06725e15877176f8b82ec', 1, 881139,
        '01e8daf390d367a9597b9215f0eac10c5087164dd76f9c29aeebfd32204e8431'),
    'rawdata/kotyc9s8gowpzxgsx4fvmbw0.json': ('67f06729923b1eee92b252dd', 1, 893000,
        'c63adeaad91af972d6af76a87284053e60786a16a1ef5653ad0597d1ceb30376'),
    'rawdata/kv8hib6ed0o601uw9lkaee2o.json': ('67f0672782af687e938b8310', 1, 889355,
        '03a1ed6d19a69388d38fdff6175fd864c98db273026a3b2d9a6cd067a28fd3ae'),
    'rawdata/kwsixqu454h53tdhzqcvzqwq.json': ('67f0672aa6696430348b82c5', 1, 881086,
        'c64aee51a2c3214f677b04886db01a7ba2fcf69df5db1b7d49acb46e45b0622d'),
    'rawdata/kxq8k8ztv5q0btlg1khlm8ar.json': ('67f0672e00426af8c7cf76a5', 1, 882797,
        '57a2ddb5d9b36abe607af5921265d21b344cf1f76a34a41cdf25b7a07637c8f3'),
    'rawdata/l0yr93a7pnhx1g0oas10kh2n.json': ('67f06730990e1ea10f829a2c', 1, 885549,
        'f7fc79c4336b525b190eb9439b3594fafadbe2125ae226aa0c2f7ad52cd7dc4d'),
    'rawdata/l6ex35nr6c2sej74jfdxf2t0.json': ('67f067300965ecfea2cf7730', 1, 885929,
        '1ba24b55f685bc62d1a1df695d3f71fc1e04429f662d1ae0473aace42765cb71'),
    'rawdata/l8yy2tfrk1q44af7z50q36j5.json': ('67f06736923b1eee92b252e4', 1, 883458,
        '01a8d02fb2d84738b8100eca2e8a96493c2f4c1c517f2d412f57fde18882ebe9'),
    'rawdata/lgu2bkgocnxjp0g90njt25av.json': ('67f06733b2867b70b96ddf82', 1, 886080,
        '16e9da3f4d3dca87226b7a5bb870ca20328c75df2c53ad418e24ca447a8276d8'),
    'rawdata/li450ttmeg9u6ymds4ciyfct.json': ('67f06735b2867b70b96ddf84', 1, 885694,
        '2af429f2ecfd78bcad65ccdcb0ec5abedc40e9d8fd3aee8cd6f30636ed3f349f'),
    'rawdata/m8or71jrs2dmf1fw9gk1jg9l.json': ('67f06738509f36d86fcf7434', 1, 889548,
        '0907c5bcca4d8886573192afcd9bb74d346515a1eb0760b20a96441f0c9adcc8'),
    'rawdata/m94fn6mecrf9wzbnzkhe80z0.json': ('67f0673a82af687e938b8318', 1, 886245,
        'd71f3556face6836e5138dee3660b5fd45679696ba905cd5ad44520b15ff4228'),
    'rawdata/mc872k03ulgi7z565121gzb4.json': ('67f0673bdc0eeec2cbb257d2', 1, 884296,
        '599402470b705b203bf452f64bd2ed303cc092a29527147b8316504058269344'),
    'rawdata/mnbw0wo9romn14uqnrwexu9h.json': ('67f0673ea6696430348b82c7', 1, 875752,
        '5384bf5a40ec95f1f16db75f09b52056972c21d801e5c06632db1926c707e807'),
    'rawdata/mwotm1m2l04mnrglf19zp3bs.json': ('67f06740b5a6ab19926de15f', 1, 884079,
        'c524a39a677946a28330d1a88bafff4d122d19c1ec63eee947d2dd8e824399e1'),
    'rawdata/n2g2azausl30rocz9llq23hy.json': ('67f06740a6696430348b82ca', 1, 882777,
        'ab811075e7ebf3a70a031d25a74bef32fca9ac4ae63511531af8a5f72a5c093d'),
    'rawdata/nd29nwvkqgar1vj2u631f8zr.json': ('67f06743a6696430348b82cc', 1, 883681,
        '19af78d4a3248a5ae696db8a29054f5953bb94950e7a814ceb8210fcbe14d0bf'),
    'rawdata/nhuuklvnb6l1gktvyjx7uehd.json': ('67f06744e9419016c28b813c', 1, 886507,
        '25082fef9dd8c9e349555894d98a0c64ca2e055b2a6980c2a6554dcb24767bf7'),
    'rawdata/nlwrjymqijz72aa62zjsn61e.json': ('67f0674696710dbcf28299d6', 1, 886672,
        '28ac6ffa0d3a8df9b18084ae9343a9436b15b6d9263b633f4479affbddfe13b9'),
    'rawdata/nn5mim8vpyknys40cz98evt2.json': ('67f0674624b06fc06e8299e1', 1, 880503,
        '7be4a6ae8e1d41e59dd4bc2a0fa05f4ec30b24c243de67422cc6a4be6f9d555e'),
    'rawdata/npzvxmo1y4xcx043gqbby97s.json': ('67f0674b82af687e938b8329', 1, 892994,
        '115290da2c0032a174a080975d8120a1c9eb34469b35d4a291908585f19383de'),
    'rawdata/nqu8uhtak1rdkqx3jjfwtbdb.json': ('67f0674982af687e938b8327', 1, 880616,
        '7a894c47dd8eed5f9e3bf66d9b4ab22e80788929d2064262ec516f13ab1c5fe6'),
    'rawdata/o6bz7juqx58vwsgjltkvt6g5.json': ('67f0674bb12e6f5c56b253e9', 1, 879378,
        'fd21726910e57a0e30b2873807cc4a67bc85d019a85a2c2845dd557d2dbf5717'),
    'rawdata/otcv9u2ws8ygsar680sdjb55.json': ('67f0674edc0eeec2cbb257d9', 1, 881578,
        '649a314f6763239f639bb96155ef69b2a84ae9a4e5ea3c6d93b3e860fe471c8e'),
    'rawdata/p09leedwtg3qtyrr06gxjmpg.json': ('67f067541ba88aae0182a045', 1, 889497,
        '6f3cffa2f690570f09477b4a4e1599a0ef8a37d6a0f4572300dd7202697ac1b7'),
    'rawdata/p3j95kwei7j9ulm7zgvhm8lq.json': ('67f0674fe9419016c28b8140', 1, 882213,
        '8907e5937641c96019b442b1673cf6c839f310ca48e3d9762724b0a18c6738ad'),
    'rawdata/p5duttdrqp5d5tg5joo3724v.json': ('67f067510965ecfea2cf7745', 1, 883766,
        '84f124571f250cea06c803e04d8d8f14cc6a0f3a65d523581eeb402120dfea31'),
    'rawdata/p9fsqwbfds82vb5ed7qyg2au.json': ('67f06752e9419016c28b8142', 1, 883984,
        'd07ca9375c0e540182383b5cbec9a47ec814e32ca70c35cdb2f44a2eed512c7b'),
    'rawdata/p9wqoj9pl7fm7h8mi5vjela3.json': ('67f06755a6696430348b82d5', 1, 879809,
        'b7eda75af3daf266f00247c2fa2809099db3ed2ea9feaa9731dac570c95dbb65'),
    'rawdata/poq7do1dhkh54nkuy0h5ejgh.json': ('67f0675725bb231e73829926', 1, 881463,
        '79bfed417593506f5d337136d21a7049333355d2453e5dfd39c4d6ffc94123e4'),
    'rawdata/q1gil3eb9mky0p1g8czpjqcu.json': ('67f0675882af687e938b832d', 1, 875449,
        '5ece10f5006cecdd8ce782cbb9a62154362d0acd971c671039699ad35d0c60c7'),
    'rawdata/q1r1u0hcovnh0wcrlkvruxjd.json': ('67f0675c990e1ea10f829a41', 1, 880837,
        '8c98e8be3784206f4f86a2a9c21f262e635f4a8a55ccbf4fa44e73e373ae524a'),
    'rawdata/qkrs061pi4djk9aiz75s6h74.json': ('67f0675a19c6f39c60b259ab', 1, 886268,
        '5aa4b202d46a686cca755a24a3f1cc8f12767e4dbaa10246c908d07b8395d208'),
    'rawdata/qvm6i1b96idnhrf858b3g0nf.json': ('67f0675eb2867b70b96ddf95', 1, 885602,
        '27fd6400475eafcec035bdf111fce728a8f3fa49f1bf4cf9df5adffd1b0f94a6'),
    'rawdata/qy057chjnxv9i2w3ye4x1u5s.json': ('67f0676000426af8c7cf76bc', 1, 900825,
        'f3a00895bcc66437274e6277cc0a358559f3b1ac1b9068ba6c7be159080e4aa8'),
    'rawdata/qyv5s2a8oj3297mi1pla42r9.json': ('67f0676225bb231e7382992d', 1, 880141,
        'd736a9b58c9196e105c5d524a627547ddb6e223cda9bf9ff4e80d4ecd1a06f51'),
    'rawdata/r9of7gsftdefz0f58iqwtqih.json': ('67f0676182af687e938b8331', 1, 884269,
        'dc2acd8a5fd2b001c2568a79566c4d02ed8c71605060ec08001b38fbed0c24f7'),
    'rawdata/rjzv2mqluk4h7gykyoqyhoft.json': ('67f06764509f36d86fcf743f', 1, 884597,
        'acdcbdf76c5ad3e17df99cdbd44bdd378474e4a9e90a230dd34ec47c5ee7e15b'),
    'rawdata/rnngcecdqjvouphaeagxy4rh.json': ('67f067640965ecfea2cf774a', 1, 885025,
        'a5487a14cbaba27028ca1e68fcb9ae76f53942119b2edf042ce62e904020325f'),
    'rawdata/s17qka3rhf8fddjcdlwuokhq.json': ('67f06766e9419016c28b814c', 1, 888404,
        '2e549f14724c821e8e7389426bb2f4cc5f06dd3b1e8029cb3337665b451a1876'),
    'rawdata/sh9g8echhfepgo1enqpo1qbf.json': ('67f06767923b1eee92b252f0', 1, 896188,
        'f32cbed9d249503139cd6dc797a104c65ce80aabd4f06dd692bbc20bbf1b5cc8'),
    'rawdata/sitbwfexhf4uct76fiivss5w.json': ('67f067696421e5e3536de2bb', 1, 881708,
        '4b135e487ddc24b5fac91fdb020366925239816987f33cbb3cdc4af70ebfcdb6'),
    'rawdata/sxqic2sa410ngtgt9c9j54ex.json': ('67f0676ab12e6f5c56b253fa', 1, 886678,
        '56629c14ccef38f805b3b6a2388f79ebbcd4e96de9c65f8897180a804c91e645'),
    'rawdata/sygr9sc90vgevh3sapdak85f.json': ('67f0676c00426af8c7cf76c3', 1, 889953,
        'caecb9225b97097d291c281bcfd538a661bedc900f5d8530491f6cefb41ba5c0'),
    'rawdata/t0tfh3llm76u352qruc5yjm9.json': ('67f0676d96710dbcf28299dd', 1, 881479,
        '7c77a156908c70bc1570c98a0edcd1cbf9fd5b521304580b802d25dd221ee6a2'),
    'rawdata/t61ourtuq2r003mm9jqfve41.json': ('67f0676e96710dbcf28299df', 1, 894548,
        'b661861c1ff535f1eec0af745504909e9309f34197fd045412a14bd3987da336'),
    'rawdata/tbhydqj6h1ntepqtq1o5l0j3.json': ('67f0676f24b06fc06e8299f4', 1, 881152,
        'e12358e84004c877746560d16f1c61331cce03afe6ee4cb6d4c5f52d35b41de2'),
    'rawdata/tpgjza4vog256t7s66h51dt1.json': ('67f0677182af687e938b8335', 1, 881426,
        '7dff4b05bb2784f70a676b700ef719459dbb24c98be01f3d28c51622989c2c61'),
    'rawdata/twazbnubcl8jxiscjtoh54cb.json': ('67f0677296710dbcf28299e1', 1, 881273,
        'fca8e3ed04cb7c7a216b4830849a7227937f68848b468d46ef6cdb0b3d8efe4d'),
    'rawdata/tzwys0sbbiwkuohpu87omn1p.json': ('67f06773b5a6ab19926de198', 1, 886228,
        '1296890ba67b9960d833e8c68e4c1cafd575be33c9ab9fb40b46ddb8c15f8eca'),
    'rawdata/u2sq06ias65i1osfhedqcjit.json': ('67f06774990e1ea10f829a4b', 1, 880855,
        '422413bb19685c1cb6920ba6e2e175d08c783a7a6b7d53d67b4e11e8d5535d2b'),
    'rawdata/u6d1wreqjj41xglbcfbpckia.json': ('67f0677696710dbcf28299e3', 1, 887713,
        'e414ec477d3211311e08c6c78e1826069b820d99b9c89ca47d1f188f3e9860b1'),
    'rawdata/u6x9psv4ipczxcg4s1h0v0ed.json': ('67f06777b12e6f5c56b25400', 1, 888916,
        'c256905b94afd862ee713d66b6b1c9d8e29f829a8c93301e891d1bc47ccb42e6'),
    'rawdata/ukwy4i1v01eul5uo2u2xtvz3.json': ('67f06779509f36d86fcf7442', 1, 882224,
        '80551f27b10ead31893db19cbe68af1629f9e20d68f4fe082022fc12a2513724'),
    'rawdata/ul24ydj3wodka5764uto1tge.json': ('67f0677cdc0eeec2cbb257e5', 1, 883595,
        'af9c7d15186ded2826a0e90c05b95a7673420531b854ab6ca397bab0253d024d'),
    'rawdata/uqbq00ezxs9c6sv9ik7d263r.json': ('67f0677b0965ecfea2cf7756', 1, 882314,
        '27d55c0835da4e0dbfdbc27f26f6516313ce855fcf99082e70579447b94586ec'),
    'rawdata/v9ysn8c0s2l7hp5yyy5xmtfk.json': ('67f0677db12e6f5c56b25402', 1, 880453,
        '90f3645b3f996b161ceb78d398c6eb5718724606f4613c7ec3cbf2ad30318692'),
    'rawdata/voc1t8renjf9yqoa1ddgf9ae.json': ('67f0677f990e1ea10f829a4d', 1, 893293,
        '3758d53255f3b1b2307bef6364b12088fb6e028ce9bafe604d0afd1f68859b17'),
    'rawdata/w30818c7wxprb7btcbkmyvav.json': ('67f0677f96710dbcf28299e9', 1, 875810,
        'd82e515c5804d91771577fab5b47fa885673640a8ba08f9b8e2f3828d5478275'),
    'rawdata/wd25op65a8rln1wpazqzix3o.json': ('67f067820965ecfea2cf775b', 1, 879338,
        '3b3a9960e08946c196eed226933d26ee73e821034ab98f7ffc55dd855eeaf46a'),
    'rawdata/wd7vgdp1pag7nz2qhp0ebjnq.json': ('67f067816e8a17a435cf701a', 1, 883321,
        'ea0892a8e7cd02d2a1900bf6491e91c2c35e89522df99635c7abbee0c38d5999'),
    'rawdata/wjagyqh32y3drzd8jifbl3c7.json': ('67f0678482af687e938b834d', 1, 893892,
        '3c113f4d2d8dd241cb2b9f59d9bcd273d25cbe212c21503f217a83559b652421'),
    'rawdata/wld0hp7j46kga1so7mcgbxue.json': ('67f06784c80a039bc56ddea7', 1, 881186,
        'ba2b9d2037ec45ec1c8d004c9319f58740b2aa08f79702821611579b49768eb8'),
    'rawdata/wn2jjn7hdohmmm4uod08yy8w.json': ('67f067880965ecfea2cf775e', 1, 886523,
        '09d80ddda1288f538c604bd7735b8fa12a741b826efaacb66c711ac46590dd44'),
    'rawdata/wnccwtpoqo8v67yj2d6bp69e.json': ('67f0678882af687e938b8350', 1, 889871,
        'd6f816f9960b5dc9cb4dfcaf746d98f5c8baa26fdabe4b7f187ae2a40fc6d25d'),
    'rawdata/xfhle768b2j3oishdbx8ffhg.json': ('67f0678b96710dbcf2829a05', 1, 894830,
        '340d1441976323219350c70621ee63575dd6804a115b3699e1306a4e1f5744d9'),
    'rawdata/xgz951iqtuwjp8f9dzgnj8nd.json': ('67f0678ce15877176f8b8318', 1, 877676,
        '9c94e646e2076f5ce031f0986b333762708d54f0d8349fbaf0e09297f494cd08'),
    'rawdata/xj4sl4m1ucb88uwd5zqmseop.json': ('67f0678e1ba88aae0182a04d', 1, 877257,
        '9dd153d7fc82bbc97cbd954ecf2ff25cb05bb11141b68a5311b96c75064a2e15'),
    'rawdata/y15h4yvpy5wfj0dohxxueeh3.json': ('67f0678f00426af8c7cf76c9', 1, 889407,
        '48e2b0dcb313d36c3aaf9bb50732bbfff087b1ebc1b17c1e301e160dacf52bab'),
    'rawdata/yfs5anm9ullytss42xdnr881.json': ('67f06791b5a6ab19926de1e9', 1, 880242,
        'fa2afb8d497fd9f412f8e714f8c45217ed78858059d61b0a9ce363ebdee37cea'),
    'rawdata/ylrl9h7boxacige2tjae1ygn.json': ('67f0679224b06fc06e829a04', 1, 889057,
        'cfbb66f4132cec1bfa1cd4a8c6fce6253fd0c737375c4fe28a2466b608e9446f'),
    'rawdata/ym7vdmry5vqy0rhtuia7d58l.json': ('67f06793990e1ea10f829a72', 1, 880996,
        '7de35f3e06748e30ee46bd7d955a17232702736a8a74411459324aea3f0c3c9f'),
    'rawdata/ymc8yr8ytvpxun55b06j2snq.json': ('67f0679525bb231e73829944', 1, 880816,
        'a81f09ea491ee221f0ccfa964f1993f1d1eae9790e27d4c60f61ac5b3705f721'),
    'rawdata/yn73x8n75otecqosl7toy6m1.json': ('67f06795b12e6f5c56b25448', 1, 883095,
        '6b52815540b944900182997afe204769dff1335b1704327dd71caac783594cd7'),
    'rawdata/ypmp38hwehtic3tshwzt9a86.json': ('67f06798c80a039bc56ddea9', 1, 882672,
        '92f10bca3a4dd421a7d9af24d15102e06d9de854c9d928e7856c80798ae9a365'),
    'rawdata/yx1k2zmhvgdxvg3bk0tlomw4.json': ('67f06797509f36d86fcf744f', 1, 888394,
        '2bfddf5b912d8757303039c5e98861eedd9d325ad90fc4e93f51d048b6e9f36d'),
    'rawdata/zc0zsr38qzv1tr9soi9sjc6x.json': ('67f0679b96710dbcf2829a07', 1, 880135,
        '683afb7f8187c2cf46eb016f9395e3a7c615f3856ece8c37a2dd1e346d0f38ec'),
    'rawdata/zcvyqunw5tihv6ecexo3uj12.json': ('67f0679adc0eeec2cbb257eb', 1, 879066,
        '759beeb82679ebca070653c4d914139275d25ec206791e1a3439bb1033ad27dd'),
    'rawdata/zfp143khu6ldbz1g3y3z6oo3.json': ('67f0679d82af687e938b835c', 1, 886134,
        '1b79c95ee400f36209abccc5df657185720d1da183323f6c24fc699afb126f8a'),
    'rawdata/zmvavmd2ksfra3y28dp2b1dg.json': ('67f0679f509f36d86fcf7451', 1, 889456,
        '5da35f91b5a6c878998ec62880f110d93f98caa38e062e373114cfab1da38610'),
    'rawdata/zn4m699ltsm9kqhp95qorbv6.json': ('67f067a100426af8c7cf76d6', 1, 892859,
        '0f82ae306d99ca7988eef2dff325f3fc9fc03c20eafdd86d8a37991fc195ddfb'),
    'rawdata/ztm84vi61bwajla5pyrrcmnr.json': ('67f067a5990e1ea10f829a78', 1, 882304,
        '90f6b7c03b2c64f3ab108e60842b942b791d47c490edc03b8c60ffe5bbbd05fe'),
    'rawdata/zv9s1wpp2x41cvavcjup6anb.json': ('67f067a3509f36d86fcf7453', 1, 882265,
        '040b7dc7da1ad39f3815090705afe47f6a9efad10c3421cbbfff24f279680687'),
    'rawdata/zznbkiblwsjfwlx1ide7a8m4.json': ('67f067a6990e1ea10f829a7a', 1, 878610,
        '84a09a326901cd064779546d08058742c4cddb57dbbce8c8c95dcdf3b7449c12'),
    'fit_hddm_angle_fixedtheta_block1.ipynb': ('67f06841990e1ea10f829aa7', 1, 32093,
        'e24f1345031dd978b865ec4f0d3bc8e85ecc0468718d5ea1affa56888d0a7186'),
    'fit_hddm_angle_fixedtheta_block2.ipynb': ('67f0684100426af8c7cf7713', 1, 44596,
        '68c615bc11b6d71b8d4cfb9ceca231adb227c649e7254f7a8e49bd9141753ca8'),
    'fit_hddm_angle_fixedtheta_cohandtrial_block1.ipynb': ('67f06843c80a039bc56ddf27', 1, 40890,
        '074723a1ebe037a4808cff91bbabf54c9fcb8fef6891e752db1626c7a2faa22b'),
    'fit_hddm_angle_vartheta_block2.ipynb': ('67f06845b12e6f5c56b254e1', 1, 45702,
        '05b4c49c3e048db42324fc76a78b30f1da3a9642e8fbc9a44dc3860724777d1f'),
    'fit_hddm_ddm_1thruXtrials_block2.ipynb': ('67f06846b5a6ab19926de2c4', 1, 45136,
        '2541e69f9dbb1dd4bb0d33127a429ff4d9c21d057ece086ca03d35ce5cb79515'),
    'fit_hddm_ddm_25trials_block2.ipynb': ('67f0684924b06fc06e829a56', 1, 44813,
        '8322015d1c28d6ba04928965f64f57a25b83699221ceaeca6196782849941f48'),
    'fit_hddm_ddm_nointeraction_block2.ipynb': ('67f0684db5a6ab19926de2c7', 1, 45186,
        '97964cd80fc2202dd444317f612b0e5d0da975b476cb968324d156b2fc1b2973'),
    'model_funcs.py': ('67f0686a82af687e938b83fb', 1, 14008,
        '2973a458a779f336a1b7b2226ad40cce51c9663bab9e09234d14dd07c75488b1'),
    'model_reduction.py': ('67f0686cb2867b70b96de057', 1, 11589,
        'c991d313cfb58e3102ed5f33c195ff1bb41c41b5f2907d41495bf6caaa781879'),
    'model_v_data_plots.ipynb': ('67f0686fe9419016c28b818c', 1, 1077218,
        '675bdf0ad2cb0ddf8ea7638d7af58f0de8bea093beec3a9a4e1ee94cf9c2a7eb'),
}
