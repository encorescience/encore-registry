"""Loading, selection and regression for OPENNEURO:ds006253 (Goueytes et al. 2025).

Where a parameter comes from is given next to it. "Method A" to "Method I" are
the shared methods in the opening comment of claims/goueytes-2025.yaml, which
cite the paper (doi:10.1038/s41467-025-61744-8) and its code
(gitlab.com/nfaivre/meta_rdk_public at commit
4c3c988e42e806398381a059e947b43f9f5c262f, "the code" below).

Everything is streamed from the pinned snapshot into memory. The high-gamma
files are Python pickles. They are read with an unpickler that accepts numpy
arrays and nothing else, so that a file cannot run code.
"""

import io
import json
import pickle
import re
import zlib
from concurrent.futures import ProcessPoolExecutor

import numba as nb
import numpy as np
import pandas as pd
import requests
import scipy.stats as st
from scipy.optimize import minimize
from scipy.signal import resample

DATASET, TAG = "ds006253", "1.0.3"
GRAPHQL = "https://openneuro.org/crn/graphql"
PAPER = "goueytes-2025"

# --- Parameters -----------------------------------------------------------
FS = 512            # Hz, of the deposited high gamma (README; checked against each file)
DS = 64             # Hz, for region models (Methods, Channel selection, paragraph 2)
DT_MIN, DT_MAX = 0.1, 2.5   # s, Methods, Behavioural analyses (Method A)
STIM_EPOCH = (0.5, 2.0)     # s before and after the stimulus (cf.py, window_stim)
MOVE_EPOCH = (0.5, 0.5)     # s around the decision time (Methods, Trial segmentation)
STIM_FDR = (0.2, 1.0)       # s, Methods, Generalised mixed-effects linear models (Method B)
MOVE_FDR = (-0.4, 0.4)      # s, same passage
MIN_TRIALS = 50     # trials a participant needs for high-gamma analyses (code, Method A)
N_PERM = 1000       # Methods, Evidence accumulation-candidate channels (Method G)
KEEP_S = 7.0        # s after the stimulus kept in memory (a memory choice, longer than any window used)

# The 21 participants of the paper (Table S3). sub-11 is in the dataset and not in the paper.
SUBS = [f"sub-{i:02d}" for i in (*range(1, 11), *range(12, 15), *range(16, 24))]
# Left out of confidence analyses (Methods, Participants; named in cf.py, subs_conf).
NO_CONF = ["sub-05", "sub-16", "sub-20", "sub-21"]
# Race model (Model/config.m, sel_pat).
MODEL_SUBS = [f"sub-{i:02d}" for i in (1, 2, 3, 4, 6, 7, 8, 9, 10, 12, 13, 18, 19, 22, 23)]

# Regions, MarsAtlas labels (Supplementary Table S1; Method D).
ROIS = {
    "Visual": ["VCcm", "VCrm", "Cu"],
    "Parietal": ["SPC", "SPCm", "IPCd"],
    "pSMA": ["PMdl", "PMdm"],
    "dlPFC": ["Pfrdli", "Pfrdls"],
    "IFC": ["PFrvl", "PMrv"],
    "OFC": ["OFCv", "OFCvm", "OFCvl"],
    "Insula": ["Insula"],
}
ROI_OF = {lab: r for r, labs in ROIS.items() for lab in labs}
# All MarsAtlas labels (Analysis/mars_atlas_ref.csv in the code).
MARS = set("""VCcm VCl VCs Cu VCrm ITCm ITCr MTCc STCc STCr MTCr IPCv IPCd SPC SPCm PCm Sv Sdl Sdm
ICC PCC MCC ACC Mv Mdl Mdm PMrv PMdl PMdm PFcdl PFcdm PFrvl Pfrdli Pfrdls PFrd PFrm OFCvl OFCv OFCvm
PFCvm Insula""".split())
# Channels checked by hand against the MRI (cf.py, AI_el and RM_el; Methods, Channel selection).
TO_INSULA = {"sub-01": ["q01-q02", "q02-q03", "z05-z06"], "sub-05": ["xp04-xp05", "xp03-xp04", "xp05-xp06"],
             "sub-16": ["q01-q02"], "sub-02": ["q03-q04"], "sub-10": ["xp04-xp05", "xp05-xp06"],
             "sub-19": ["xp05-xp06", "xp06-xp07", "qp01-qp02"], "sub-22": ["qp01-qp02", "qp02-qp03"]}
REMOVED = {"sub-03": ["sp01-sp02"], "sub-07": ["y05-y06"], "sub-16": ["y02-y03", "y03-y04", "r06-r07"],
           "sub-19": ["yp04-yp05"], "sub-23": ["zp07-zp08"]}
# Trials marked as artifacts, numbered from 1 (Analysis/subject_ids.txt in the code; Method A).
BAD = {
    1: "10,12,16,26,54,68,78,98,194,195",
    2: "2,4,63,68,94,100,104,111,131,133,134,163,164,172,173,184,191,202",
    3: "11,17,33,34,38,50,60,93,97,113,127,170,198,242,278,300",
    4: "",
    5: "24,25,39,73,84,115,116,122,136,138,145,146,192,202,217,254,280,283,289",
    6: "48,117,226",
    7: "5,18,50,55,59,80,96,116,121,139,145,155,169,174,199,206,232,235,238,242,249,274",
    8: "5,38,44,54,58,61,71,73,146,157,161,176,179,248,256,293",
    9: "27,29,44,92,97,117,148,158,184,187,207,208,221,242,243,267,274,275,298",
    10: "10,120,146,183,238",
    12: "78,95,130,165,186,199,200,201,206,211,215,238,244,245,255",
    13: "33,35,36,39,44,75,86,87,93,94,99,107,112,113,136,137,139,143,146,152,163,166,173,174,178,184",
    14: "7,11,15,27,32,82,84,89,105,115,138,154,199,205",
    16: "62,68,79,130,178,179,264",
    17: "15,16,25,38,47,86,137,168,171,177,226,256,286",
    18: "5,14,18,20,34,38,41,50,59,71,83,88,91,97,110,114,115,130,133,135,140,151,155,159,160,166,172,173,"
        "176,185,190,195,221,223,226,234,243,245,248,251,257,261,268,269,271,275,289,299",
    19: "5,16,24,28,31,33,37,39,43,58,62,65,74,75,77,83,86,97,103,105,106,110,114",
    20: "15,16,18,26,31,32,33,34,37,41,42,47,61,65,71,75,89,100,111,113,123,130,131,139,140,141,142,143,147,"
        "148,149,151,154,156,157,158,159,168,173,175,176,179,186,195,196,198,201,202,205,208,213,215,216,220,"
        "234,235,239,240,249,254,256,265,267,268,274,275,276,283,287,288,290,293,295,297,298",
    21: "5,23,25,26,39,45,47,54,59,67,69,71,90,92,93,102,106,111,115,119,121,139,145,151,159,161,172,190,196,"
        "202,203,216,220,228,236,245,252,259,284,287,291,296",
    22: "5,6,8,14,34,121,128,131,152,180,197,224,238,253,266,285",
    23: "8,30,43,59,84,99,100,106,107,140,189,197,202,205,234,253,263,273,274,277,279,289,300",
}


def seed(claim, k=0):
    """The seed the protocol gives a claim, plus k."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + k


# --- Files ----------------------------------------------------------------
def list_files(tag=TAG):
    """{filename: {size, id, urls}} of a snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         "{ filename size annexed directory id urls } } }" % (DATASET, tag))
    r = requests.post(GRAPHQL, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def get_bytes(url):
    for attempt in range(5):
        try:
            r = requests.get(url, timeout=120)
            r.raise_for_status()
            return r.content
        except requests.RequestException:
            if attempt == 4:
                raise


def beh_path(sub):
    return f"derivatives/beh/{sub}/ses-01/{sub}_beh.csv"


def hga_path(sub):
    return f"derivatives/hga/{sub}/ses-01/{sub}_smhga.pickle"


def vel_path(sub):
    return f"derivatives/velocities/{sub}/ses-01/{sub}_vel.csv"


def load_behaviour(files, subs=SUBS):
    """One row per trial. dt is the decision time (movement onset minus stimulus onset)."""
    out = []
    for s in subs:
        b = pd.read_csv(io.BytesIO(get_bytes(files[beh_path(s)]["urls"][0])), index_col=0)
        b["sub"], b["i"] = s, np.arange(len(b))
        b["dt"] = b.mv_onset - b.stim_onset
        b["click"] = b.rt1
        b["com"] = (b.ch_mind != 0).astype(int)
        b["com_rel"] = np.where(b.com == 1, b.rt_chmind - b.stim_onset, np.nan)
        bad = {int(x) - 1 for x in BAD.get(int(s[4:]), "").split(",") if x}
        b["artifact"] = b.i.isin(bad)
        out.append(b)
    return pd.concat(out, ignore_index=True)


def keep(b, dt_max=DT_MAX, conf_rule=True, artifacts=False):
    """Trials of Method A before errors and CoM are removed (func.py, good_trial_index)."""
    k = (b.dt > DT_MIN) & (b.dt <= dt_max) & (b.correct != 99)
    if conf_rule:
        k &= b.conf > 0.5
    if not artifacts:
        k &= ~b.artifact
    return k


def load_anatomy(files, sub):
    """The anatomy table: comma or tab separated, two lines before the header."""
    p = [f for f in files if f.startswith(f"derivatives/anat/{sub}/")][0]
    t = get_bytes(files[p]["urls"][0]).decode("utf8", "replace")
    sep = "\t" if t.splitlines()[2].count("\t") > 3 else ","
    a = pd.read_csv(io.StringIO(t), header=2, sep=sep)
    a = a[a.contact.notna()].copy()
    a["contact"] = a.contact.astype(str).str.lower()
    return a.drop_duplicates("contact").set_index("contact")


class _Numpy(pickle.Unpickler):
    """Accepts numpy arrays only."""
    ok = {("numpy.core.numeric", "_frombuffer"), ("numpy._core.numeric", "_frombuffer"), ("numpy", "dtype"),
          ("numpy", "ndarray"), ("numpy.core.multiarray", "_reconstruct"),
          ("numpy._core.multiarray", "_reconstruct"), ("numpy.core.multiarray", "scalar"),
          ("numpy._core.multiarray", "scalar"), ("_codecs", "encode")}

    def find_class(self, module, name):
        if (module, name) not in self.ok:
            raise pickle.UnpicklingError(f"refused {module}.{name}")
        return super().find_class(module.replace("numpy.core", "numpy._core"), name)


def read_hga(files, sub):
    """The high-gamma file, streamed into memory."""
    for attempt in range(4):
        try:
            with requests.get(files[hga_path(sub)]["urls"][0], stream=True, timeout=120) as r:
                r.raise_for_status()
                return _Numpy(io.BufferedReader(r.raw, 2**22)).load()
        except (requests.RequestException, EOFError, OSError, pickle.UnpicklingError, ValueError):
            if attempt == 3:
                raise


def _tests(x, t_axis, trials, median_dt):
    """One-sided tests that activity after the stimulus exceeds the baseline, per channel.

    x is (channel, trial, time). Post window 200 ms to the median decision time, cut at the
    2 s where the code's epoch ends. Readings of Method E: a, b and c; 'paired' is reading a
    with a paired test (the code's is a two-sample test), b2 is b two-sided."""
    post = (t_axis >= 0.2) & (t_axis <= min(median_dt, STIM_EPOCH[1]))
    m_post = np.nanmean(x[:, trials][:, :, post], axis=2)
    out = {}
    for name, lo, hi in (("a", -0.5, 0.0), ("b", -0.5, -0.1), ("c", -0.5, 0.1)):
        pre = (t_axis >= lo) & (t_axis < hi)
        m_pre = np.nanmean(x[:, trials][:, :, pre], axis=2)
        if name == "b":
            out["b"] = st.mannwhitneyu(m_post, m_pre, axis=1, alternative="greater").pvalue
            out["b2"] = st.mannwhitneyu(m_post, m_pre, axis=1, alternative="two-sided").pvalue
        else:
            out[name] = st.ttest_ind(m_post, m_pre, axis=1, alternative="greater").pvalue
        if name == "a":
            out["paired"] = st.ttest_rel(m_post, m_pre, axis=1, alternative="greater").pvalue
    return out


def load_subject(files, sub, beh):
    """Channel table and high gamma of one participant.

    Kept in memory: channels with a MarsAtlas label that respond under any reading or trial set,
    from 0.5 s before to KEEP_S after the stimulus, float32, NaN after the end of a trial."""
    b = beh[beh["sub"] == sub].reset_index(drop=True)
    d = read_hga(files, sub)
    fs = float(d["fsample"])
    names = [str(c) for c in d["ch_names"]]
    an = load_anatomy(files, sub)
    rows = []
    for j, c in enumerate(names):
        if c == "marker":
            continue
        p, q = c.split("-")
        lab = str(an.MarsAtlas.get(c, "")) if c in an.index else ""
        # A pair across a removed contact (op03-op05) has no row of its own. The code drops it.
        mid = f"{p[:-2]}{int(p[-2:]) + 1:02d}"
        lab_mid = str(an.MarsAtlas.get(mid, "")) if not lab else ""
        gw = [str(an.GreyWhite.get(k, "missing")) for k in (p, q)]
        rows.append(dict(sub=sub, ch=c, j=j, label=lab[2:], label_mid=lab_mid[2:], mni=an.MNI.get(c, None),
                         white=gw[0] == gw[1] == "WhiteMatter", gw="/".join(gw)))
    ch = pd.DataFrame(rows)
    ch["mars"] = ch.label.isin(MARS)
    ch["roi_atlas"] = ch.label.map(ROI_OF)
    ch["removed"] = ch.ch.isin(REMOVED.get(sub, []))
    ch["roi"] = np.where(ch.ch.isin(TO_INSULA.get(sub, [])) & ch.roi_atlas.notna(), "Insula", ch.roi_atlas)
    dur = np.array([t[-1] for t in d["time"]])
    t0 = np.array([t[0] for t in d["time"]])
    on = (b.stim_onset - b.trial_onset).to_numpy()
    n0, n1 = int(STIM_EPOCH[0] * FS), int(KEEP_S * FS)
    sel = ch.mars.to_numpy()
    jj = ch.j.to_numpy()[sel]
    X = np.full((len(jj), len(b), n0 + n1), np.nan, np.float32)
    lo_neg = 0
    vmin, vmax = np.inf, -np.inf
    for k in range(len(b)):
        c0 = int(on[k] * FS) - n0       # as func.py, select_window_index
        tr = d["trial"][k][jj]
        d["trial"][k] = None
        vmin, vmax = min(vmin, tr.min()), max(vmax, tr.max())
        lo_neg += int(c0 < 0)
        seg = tr[:, max(c0, 0):c0 + n0 + n1]
        X[:, k, max(-c0, 0):max(-c0, 0) + seg.shape[1]] = seg
    del d
    t_axis = (np.arange(n0 + n1) - n0) / FS
    resp = {}
    left = dur - on
    sets = {"main": keep(b), "norule": keep(b, conf_rule=False), "dt6": keep(b, dt_max=6.0)}
    any_resp = np.zeros(len(jj), bool)
    trialsets = {}
    for nm, k in sets.items():
        k = (k.to_numpy()) & (left >= 2)     # 2 s of signal after the stimulus (func.py)
        trialsets[nm] = k
        if k.sum() < MIN_TRIALS:
            p = {r: np.ones(len(jj)) for r in ("a", "b", "b2", "c", "paired")}
        else:
            p = _tests(X, t_axis, np.flatnonzero(k), b.dt[k].median())
        for r, v in p.items():
            full = np.full(len(ch), np.nan)
            full[sel] = v
            resp[f"p_{r}_{nm}"] = full
            any_resp |= v < 0.05
    ch = pd.concat([ch, pd.DataFrame(resp)], axis=1)
    ch["kept"] = False
    ch.loc[np.flatnonzero(sel)[any_resp], "kept"] = True
    info = dict(sub=sub, fs=fs, n_channels=len(names), n_trials_file=len(dur), n_trials_beh=len(b), time0=t0.max(),
                neg_start=lo_neg, vmin=float(vmin), vmax=float(vmax),
                max_len_diff=float(np.max(np.abs(dur[:len(b)] - (b.trial_offset - b.trial_onset)))),
                **{f"n_{k}": int(v.sum()) for k, v in trialsets.items()})
    return dict(sub=sub, ch=ch, X=X[any_resp], names=list(ch.ch[ch.kept]), left=left, info=info)


_ARGS = None


def _job(sub):
    return load_subject(_ARGS[0], sub, _ARGS[1])


def _init(files, beh):
    global _ARGS
    _ARGS = (files, beh)


def load_all(files, beh, subs=SUBS, workers=3):
    """All participants, a few files at a time (each holds up to 1.2 GB while it is read)."""
    with ProcessPoolExecutor(workers, initializer=_init, initargs=(files, beh)) as ex:
        return {r["sub"]: r for r in ex.map(_job, subs)}


# --- Epochs ---------------------------------------------------------------
def epochs(X, centre, before, after, trials):
    """(channel, trial, time) at 512 Hz around `centre` seconds after the stimulus, one value per trial.

    X starts 0.5 s before the stimulus. Times that were not recorded are NaN."""
    n0, a, b = int(STIM_EPOCH[0] * FS), int(before * FS), int(after * FS)
    out = np.full((X.shape[0], len(trials), a + b), np.nan, np.float32)
    for k, (tr, c) in enumerate(zip(trials, centre)):
        lo = n0 + int(c * FS) - a
        s = X[:, tr, max(lo, 0):max(lo + a + b, 0)]
        out[:, k, max(-lo, 0):max(-lo, 0) + s.shape[1]] = s
    return out


def to64(e):
    """Resampled from 512 to 64 Hz (scipy.signal.resample) and made absolute, as the code does."""
    return np.abs(resample(np.asarray(e, float), e.shape[-1] * DS // FS, axis=-1))


STIM_T = np.arange(int(sum(STIM_EPOCH) * DS)) / DS - STIM_EPOCH[0]
MOVE_T = np.arange(int(sum(MOVE_EPOCH) * DS)) / DS - MOVE_EPOCH[0]


def fdr_window(kind):
    """Sample indices corrected together (func.py: int((window + bound) * 64), end left out)."""
    before, (lo, hi) = (STIM_EPOCH[0], STIM_FDR) if kind == "stim" else (MOVE_EPOCH[0], MOVE_FDR)
    return np.arange(int((before + lo) * DS), int((before + hi) * DS))


# --- Channel selection ----------------------------------------------------
def slope_table(X, trials, dts):
    """Slope of a line fitted to each trial from the stimulus to each of `dts` (Method F).

    Returns (channel, trial, dt). The diagonal is the observed slope of each trial; the other
    columns are what a shuffled decision time gives, which the permutation test reads off."""
    n0 = int(STIM_EPOCH[0] * FS)
    n = np.array([int((d + STIM_EPOCH[0]) * FS) - n0 for d in dts])
    y = np.asarray(X[:, trials, n0:n0 + n.max()], float)
    i = np.arange(y.shape[2])
    sy = np.cumsum(y, axis=2)[:, :, n - 1]
    siy = np.cumsum(y * i, axis=2)[:, :, n - 1]
    sxx = n * (n**2 - 1) / 12
    return ((siy - (n - 1) / 2 * sy) / sxx * FS).astype(np.float32)


def rank_cor(a, b):
    """Spearman correlation over the last axis, and its two-sided p (the t approximation of scipy)."""
    ra, rb = st.rankdata(a, axis=-1), st.rankdata(b, axis=-1)
    return pear_cor(ra, rb)


def pear_cor(a, b):
    a = a - a.mean(-1, keepdims=True)
    b = b - b.mean(-1, keepdims=True)
    r = (a * b).sum(-1) / np.sqrt((a**2).sum(-1) * (b**2).sum(-1))
    n = a.shape[-1]
    t = r * np.sqrt((n - 2) / np.maximum(1 - r**2, 1e-300))
    return r, 2 * st.t.sf(np.abs(t), n - 2)


# --- Mixed models ---------------------------------------------------------
# A reimplementation of what lme4's glmer computes for a Gamma family with a log link and
# intercepts for (1|a/b): the Laplace approximation with the dispersion taken as deviance/n,
# and Wald standard errors from the curvature of the deviance. With this link the iterative
# weights are all 1, so the random effects depend on the data through one sum per channel.
@nb.njit(cache=True, fastmath=True)
def _gdev(par, nth, y, X, ch, sub_of, nc, ns, n_c, sumlog):
    n, p = X.shape
    A = np.zeros(nc)
    sx = 0.0
    for i in range(n):
        e = 0.0
        for k in range(p):
            e += X[i, k] * par[nth + k]
        sx += e
        A[ch[i]] += y[i] * np.exp(-e)
    tc = par[0]
    ts = par[1] if nth == 2 else 0.0
    v = np.zeros(nc)
    u = np.zeros(ns)
    # penalised iterations on v (channel) and u (participant)
    for it in range(200):
        num = np.zeros(ns)
        den = np.ones(ns)
        g = np.empty(nc)
        h = np.empty(nc)
        for c in range(nc):
            r = A[c] * np.exp(-(tc * v[c] + ts * u[sub_of[c]]))
            w = max(r, 0.5 * n_c[c])     # a safe curvature; the solution does not depend on it
            g[c] = r - n_c[c]
            h[c] = w
        gs = np.zeros(ns)
        for c in range(nc):
            s = sub_of[c]
            gv = tc * g[c] - v[c]
            hv = tc * tc * h[c] + 1.0
            hc = tc * ts * h[c]
            num[s] += ts * g[c] - hc * gv / hv
            den[s] += ts * ts * h[c] - hc * hc / hv
        mx = 0.0
        du = np.empty(ns)
        for s in range(ns):
            du[s] = (num[s] - u[s]) / den[s]
            mx = max(mx, abs(du[s]))
        for c in range(nc):
            s = sub_of[c]
            dv = (tc * g[c] - v[c] - tc * ts * h[c] * du[s]) / (tc * tc * h[c] + 1.0)
            mx = max(mx, abs(dv))
            v[c] += dv
        for s in range(ns):
            u[s] += du[s]
        if mx < 1e-10:
            break
    dev = -2.0 * sumlog + 2.0 * sx - 2.0 * n
    pen = 0.0
    for c in range(nc):
        b = tc * v[c] + ts * u[sub_of[c]]
        dev += 2.0 * (n_c[c] * b + A[c] * np.exp(-b))
        pen += v[c] ** 2
    for s in range(ns):
        pen += u[s] ** 2
    # log determinant of L'Z'ZL + I
    ld = 0.0
    dd = np.ones(ns)
    for c in range(nc):
        hv = tc * tc * n_c[c] + 1.0
        ld += np.log(hv)
        dd[sub_of[c]] += ts * ts * n_c[c] - (tc * ts * n_c[c]) ** 2 / hv
    for s in range(ns):
        ld += np.log(dd[s])
    return dev, pen + ld


def gamma_glmm(y, X, ch, sub_of):
    """Gamma mixed model with log link, y ~ 1 + X + (1|participant/channel).

    X: (n, p) without the intercept. ch: channel number per row. sub_of: participant per channel.
    With one participant the model is y ~ 1 + X + (1|channel), as the code does (Method H).
    Returns coefficients, standard errors and Wald p values, without the intercept."""
    from scipy.special import gammaln
    y = np.maximum(np.asarray(y, float), 1e-12)
    X = np.asarray(X, float).reshape(len(y), -1)
    ch = np.unique(ch, return_inverse=True)[1].astype(np.int64)
    sub_of = np.unique(np.asarray(sub_of), return_inverse=True)[1].astype(np.int64)
    n, nc, ns = len(y), ch.max() + 1, sub_of.max() + 1
    nth = 2 if ns > 1 else 1
    n_c = np.bincount(ch).astype(float)
    mu, sd = X.mean(0), X.std(0)
    Z = np.column_stack([np.ones(n), (X - mu) / sd])
    sumlog = np.log(y).sum()

    def f(par):
        dev, rest = _gdev(par, nth, y, Z, ch, sub_of, nc, ns, n_c, sumlog)
        if not np.isfinite(dev) or dev <= 0:
            return 1e12
        k = n / dev
        # -2 log likelihood of the Gamma with shape k; sum(log mu) + sum(y/mu) = (dev/2 + n + sumlog)
        ll = (k - 1) * sumlog - k * (dev / 2 + n + sumlog) + n * k * np.log(k) - n * gammaln(k)
        return -2 * ll + 2 + rest

    b0 = np.linalg.lstsq(Z, np.log(y), rcond=None)[0]
    b0[0] = np.log(y.mean())
    best = None
    for start in (0.3, 1.0):
        r = minimize(f, np.r_[np.full(nth, start), b0], method="BFGS", options=dict(gtol=1e-4))
        if best is None or r.fun < best.fun - 1e-6:
            best = r
        if r.success or r.status == 2:
            break
    par = best.x.copy()
    m = len(par)

    def hess(par):
        h = 2e-3
        H = np.empty((m, m))
        g = np.empty(m)
        f0 = f(par)
        E = np.eye(m) * h
        for a in range(m):
            fp, fm = f(par + E[a]), f(par - E[a])
            g[a] = (fp - fm) / (2 * h)
            H[a, a] = (fp - 2 * f0 + fm) / h**2
            for b in range(a):
                H[a, b] = H[b, a] = (f(par + E[a] + E[b]) - f(par + E[a] - E[b]) - f(par - E[a] + E[b])
                                     + f(par - E[a] - E[b])) / (4 * h**2)
        return g, H

    for _ in range(3):                     # Newton steps to the optimum
        g, H = hess(par)
        try:
            step = np.linalg.solve(H, g)
        except np.linalg.LinAlgError:
            break
        new = par - step
        if np.abs(step).max() > 0.5 or f(new) > f(par) + 1e-9:
            break
        par = new
        if np.abs(step).max() < 1e-5:
            break
    g, H = hess(par)
    try:
        V = 2 * np.linalg.inv(H)
    except np.linalg.LinAlgError:
        V = np.full((m, m), np.nan)
    se = np.sqrt(np.where(np.diag(V) > 0, np.diag(V), np.nan))[nth + 1:] / sd
    b = par[nth + 1:] / sd
    return b, se, 2 * st.norm.sf(np.abs(b / se))


def binom_glmm(y, x, g):
    """Binomial mixed model with logit link, y ~ 1 + x + (1|g), Laplace approximation, Wald tests (as glmer)."""
    y = np.asarray(y, float)
    x = np.asarray(x, float)
    g = np.unique(g, return_inverse=True)[1]
    G = g.max() + 1
    mu, sd = x.mean(), x.std()
    z = (x - mu) / sd

    def f(par):
        th, a, b = par
        eta0 = a + b * z
        u = np.zeros(G)
        for _ in range(100):
            p = 1 / (1 + np.exp(-(eta0 + th * u[g])))
            gr = th * np.bincount(g, y - p, G) - u
            h = th**2 * np.bincount(g, p * (1 - p), G) + 1
            u += gr / h
            if np.abs(gr / h).max() < 1e-10:
                break
        eta = eta0 + th * u[g]
        p = 1 / (1 + np.exp(-eta))
        ll = (y * eta - np.logaddexp(0, eta)).sum()
        return -2 * ll + (u**2).sum() + np.log(th**2 * np.bincount(g, p * (1 - p), G) + 1).sum()

    r = minimize(f, [0.3, np.log(y.mean() / (1 - y.mean())), 0.0], method="BFGS")
    par, m, h = r.x, 3, 1e-3
    H = np.empty((m, m))
    E = np.eye(m) * h
    for a in range(m):
        for b in range(m):
            H[a, b] = (f(par + E[a] + E[b]) - f(par + E[a] - E[b]) - f(par - E[a] + E[b])
                       + f(par - E[a] - E[b])) / (4 * h**2)
    se = np.sqrt(np.diag(2 * np.linalg.inv(H)))[2] / sd
    b = par[2] / sd
    return b, se, 2 * st.norm.sf(abs(b / se))


def bh(p):
    """Benjamini-Hochberg corrected p values."""
    return st.false_discovery_control(np.where(np.isfinite(p), p, 1.0))
