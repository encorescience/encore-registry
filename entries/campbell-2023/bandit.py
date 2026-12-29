"""Three-armed bandit with alcohol cues: OpenNeuro ds004595, snapshot 1.0.0 (openneuro:ds004595/1.0.0).

Loads the snapshot's files into memory from their pinned addresses, rebuilds the trials, the POMDP
of the paper and the P3 amplitudes. Where a parameter comes from is said beside it. "Code" is the
authors' own code, which the paper says is deposited with the data (folder code/ of the snapshot).
"""
import io
import json
import time
import urllib.request

import numpy as np
import pandas as pd
import scipy.io
from scipy import optimize, signal, stats

DATASET, TAG = "ds004595", "1.0.0"
QUERY = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed id urls } } }' % (DATASET, TAG))
_files = {}


def _open(req, tries=5):
    for k in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(3 * (k + 1))


def files():
    """The snapshot's files: name -> {size, id, url}; the url is pinned to the snapshot."""
    if not _files:
        req = urllib.request.Request("https://openneuro.org/crn/graphql",
                                     data=json.dumps({"query": QUERY}).encode(),
                                     headers={"Content-Type": "application/json"})
        for f in json.loads(_open(req))["data"]["snapshot"]["files"]:
            if f["urls"]:
                _files[f["filename"]] = dict(size=f["size"], id=f["id"], url=f["urls"][0])
    return _files


def get(name):
    return _open(files()[name]["url"].replace(" ", "%20"))


def table(name, **kw):
    b = io.BytesIO(get(name))
    return pd.read_excel(b, **kw) if name.endswith("xlsx") else pd.read_csv(b, **kw)


# ---------------------------------------------------------------------------- behaviour
# LOX_IDXs of code/BEH_EXPLAIN.m: the place (1 left, 2 right, 3 up) of stimuli A, B and C
PLACE = {101: "LRU", 102: "LUR", 103: "RLU", 104: "RUL", 105: "ULR", 106: "URL"}
BUTTON = {2: "R", 3: "L", 4: "U"}  # code/BEH_EXPLAIN.m
SPLIT_CODES = ("sub-026", "sub-027", "sub-028")  # wrongTriggerGroup of GC_Bandit_Step1_EEG_CLEANUP.m


def trial_events(sub, participants):
    """Cue onset (s), cue code, response code, response time and feedback code of the 350 trials."""
    e = table(f"{sub}/eeg/{sub}_task-ThreeArmedBandit_events.tsv", sep="\t", dtype={"value": str})
    rows = []
    v, o = e.value.astype(str).tolist(), e.onset.tolist()
    high = {}
    if sub in SPLIT_CODES:  # each code was split into S (low four bits) and R (high four bits)
        for vi, oi in zip(v, o):
            if vi.startswith("R"):
                high[round(oi, 4)] = int(vi[1:])
    for vi, oi in zip(v, o):
        if vi.startswith("S"):
            rows.append((oi, int(vi[1:]) + 16 * high.get(round(oi, 4), 0)))
    on, code = np.array([r[0] for r in rows]), np.array([r[1] for r in rows])
    c = np.where((code >= 101) & (code <= 106))[0]
    return pd.DataFrame(dict(onset=on[c], cue=code[c], resp=code[c + 1], rt=on[c + 1] - on[c],
                             fb=code[c + 2]))


def load_trials():
    """The deposited trial table (code/Model/model_dat_aud_bandit.csv), Trial counted from 0."""
    return table("code/Model/model_dat_aud_bandit.csv").sort_values(["PID", "Trial"])


def insertions(g):
    """One row per novel insertion and lag (-1 pre, 0 insertion, 1 post, up to 4) of a subject.

    nov: the inserted image was chosen. The best alternative is the familiar image with the highest
    reward probability and the worst the one with the lowest (Methods, Evaluating Assumptions of
    the General Linear Model). When both familiar images share a probability (tie), four readings
    of the claims file: a left out (NaN), b ranked by the reward rate observed so far (the mean of
    the Beta posterior, (rewards + 1)/(choices + 2), the IEV of the model; an exact tie counts
    half to each), c either is best, d either is both best and worst.
    e: always ranked by the model's action value, as code/Model/novelty_choice_reclassify.m does
    (filled in by add_q_rank).
    """
    ids = g[["stimA_ID", "stimB_ID", "stimC_ID"]].to_numpy()
    p = g[["stimA_p", "stimB_p", "stimC_p"]].to_numpy()
    ch, fb = g.chosen_ID.to_numpy(), g.chosen_fb.to_numpy()
    n = len(g)
    ins = np.where((ids[1:] != ids[:-1]).any(1))[0] + 1
    rows = []
    for i in ins:
        k = int(np.where(ids[i] != ids[i - 1])[0][0])
        f = [q for q in range(3) if q != k]
        tie = p[i][f[0]] == p[i][f[1]]
        for lag in range(-1, 5):
            j = i + lag
            if j >= n or (lag > 0 and (ids[j] != ids[i]).any()):
                continue
            c = ch[j]
            fam = [float(c == ids[i][q]) for q in f]
            r = dict(PID=g.PID.iloc[0], ins=i, trial=j, lag=lag, alc=int(ids[i][k] >= 200), tie=tie,
                     resp=c != 0, nov=float(c == ids[i][k]), chosen_alc=np.nan if c == 0 else int(c >= 200))
            if not tie:
                hi = 0 if p[i][f[0]] > p[i][f[1]] else 1
                for t in "abcd":
                    r["best_" + t], r["worst_" + t] = fam[hi], fam[1 - hi]
            else:
                rate = []
                for q in f:
                    s = ch[:j] == ids[i][q]
                    rate.append((fb[:j][s].sum() + 1) / (s.sum() + 2))
                r["best_a"] = r["worst_a"] = np.nan
                if rate[0] == rate[1]:
                    r["best_b"] = r["worst_b"] = sum(fam) / 2
                else:
                    hi = int(rate[1] > rate[0])
                    r["best_b"], r["worst_b"] = fam[hi], fam[1 - hi]
                r["best_c"], r["worst_c"] = sum(fam), 0.0
                r["best_d"] = r["worst_d"] = sum(fam)
            rows.append(r)
    return pd.DataFrame(rows)


# ---------------------------------------------------------------------------- POMDP
# Port of code/Model/mdpChoice_appx_ratio_v3_PDPorSER.m as called by hogeveen_fitmdp_aud_v2.m:
# discount 0.9, novelty rate 0.05, prior one reward in two choices, the value function fitted by the
# authors (betav in mdpNovelty0_-5_150_3_2_0.900_5_2_0.mat) on second-order products of B-splines.
_PAIRS = [(i, j) for i in range(6) for j in range(i + 1, 6)]
_KEEP = [1, 4, 5, 8, 9, 10]  # the columns of the 12-column spline basis that are ever non-zero


def load_value_function():
    m = scipy.io.loadmat(io.BytesIO(get("code/Model/mdpNovelty0_-5_150_3_2_0.900_5_2_0.mat")),
                         variable_names=["betav"])
    b = m["betav"].ravel()
    return b[0], [b[1 + 144 * k:1 + 144 * (k + 1)].reshape(12, 12)[np.ix_(_KEEP, _KEEP)]
                  for k in range(15)]


def _basis(x, hi):
    u = x / hi
    ok = ((u >= 0) & (u < 1)).astype(float)
    return np.stack([ok, ok * (1 - u), ok * u, ok * (1 - u) ** 2, 2 * ok * u * (1 - u), ok * u ** 2], -1)


def _utility(vf, P, N):
    X = [_basis(P[..., i], 1.0) for i in range(3)] + [_basis(N[..., i], 150.0) for i in range(3)]
    out = np.full(P.shape[:-1], vf[0])
    for (i, j), b in zip(_PAIRS, vf[1]):
        out += np.einsum("...a,ab,...b->...", X[i], b, X[j])
    return out


def pomdp(vf, cho, rew, new, discount=0.9, novelty=0.05):
    """IEV and FEV of the three options on every trial."""
    n = len(cho)
    R, N = np.zeros((n, 3)), np.zeros((n, 3))
    r, c = np.ones(3), np.full(3, 2.0)
    for t in range(n):
        r[new[t]], c[new[t]] = 1, 2
        R[t], N[t] = r, c
        r[cho[t]] += rew[t]
        c[cho[t]] += 1
    iev, fev = R / N, np.zeros((n, 3))
    for a in range(3):
        for w in (0, 1):
            r1, n1 = R.copy(), N.copy()
            r1[:, a] += w
            n1[:, a] += 1
            pw = iev[:, a] if w else 1 - iev[:, a]
            fev[:, a] += pw * (1 - novelty) * _utility(vf, r1 / n1, n1)
            for s in range(3):
                r2, n2 = r1.copy(), n1.copy()
                r2[:, s], n2[:, s] = 1, 2
                fev[:, a] += pw * novelty / 3 * _utility(vf, r2 / n2, n2)
    return iev, discount * fev


def _softmax(v):
    v = np.exp(v - v.max(1, keepdims=True))
    return v / v.sum(1, keepdims=True)


def _mle(F, cho):
    i = np.arange(len(cho))

    def f(b):
        p = _softmax(F @ b)
        return -np.log(p[i, cho]).sum(), -(F[i, cho] - (p[..., None] * F).sum(1)).sum(0)
    o = optimize.minimize(f, np.zeros(F.shape[-1]), jac=True, method="BFGS", options=dict(gtol=1e-5))
    return o.x, o.fun, np.abs(o.jac).max() < 1e-3


def model_subject(vf, g):
    """Fit the weights of IEV and BONUS for non-alcohol and alcohol images (code/Model/
    noveltyMDPfloats_aud.m: softmax with unit inverse temperature, IEV less 0.5 and BONUS each
    divided by its SD over trials and options, trials without a response dropped). The likelihood
    is convex, so one start replaces the code's 20 random ones.

    Reading (a) joint: four weights in one fit, as the code does. Reading (b) separate: two weights
    fitted per cue type on the trials whose chosen image is of that type.
    """
    g = g[g.chosen_ID != 0]
    ids = g[["stimA_ID", "stimB_ID", "stimC_ID"]].to_numpy()
    cho = (ids == g.chosen_ID.to_numpy()[:, None]).argmax(1)
    new = ids != np.roll(ids, 1, 0)
    alc = g[["stimA_cdn", "stimB_cdn", "stimC_cdn"]].to_numpy()
    iev, fev = pomdp(vf, cho, g.chosen_fb.to_numpy(), new)
    bonus = fev - fev.mean(1, keepdims=True)
    E, B = (iev - 0.5) / iev.std(ddof=1), bonus / bonus.std(ddof=1)
    F = np.stack([E * (1 - alc), B * (1 - alc), E * alc, B * alc], -1)
    b, nll, ok = _mle(F, cho)
    sep, ok2 = [], True
    typ = alc[np.arange(len(cho)), cho]
    for a in (0, 1):
        s, _, o2 = _mle(np.stack([E, B], -1)[typ == a], cho[typ == a])
        sep += list(s)
        ok2 &= o2
    # best, worst and novel option of each trial, by action value (novelty_choice_reclassify.m)
    Q, nov = iev + fev, -1
    order = np.full((len(cho), 3), -1)
    for t in range(len(cho)):
        if new[t].sum() == 1:
            nov = int(np.where(new[t])[0][0])
        if nov >= 0:
            f = sorted((k for k in range(3) if k != nov), key=lambda k: -Q[t, k])
            order[t] = [f[0], f[1], nov]
    drop = np.where(new.any(1))[0]
    since = np.array([t - drop[drop <= t].max() for t in range(len(cho))])
    if drop[-1] == len(cho) - 1:  # the code keeps counting on the last trial
        since[-1] = since[-2] + 1

    def curves(p, matlab=False):
        """Mean curves of the three options. matlab: where a lag has one trial, nanmean of its one
        row averages over the options, so that all three get one value (noveltyMDPfloats_aud.m)."""
        A, C = [], []
        for k in range(21):
            s = (since == k) & (order[:, 0] >= 0)
            if s.any():
                a = np.take_along_axis(p[s], order[s], 1)
                c = (cho[s][:, None] == order[s]).astype(float)
                if matlab and (since == k).sum() == 1:
                    a, c = np.full((1, 3), a.mean()), np.full((1, 3), c.mean())
                A.append(a.mean(0))
                C.append(c.mean(0))
        return np.array(A).ravel(), np.array(C).ravel()
    P = _softmax(F @ b)
    Pcode = _softmax(np.stack([E, B], -1) @ b[:2])  # evalfit() uses the non-alcohol weights for all
    onehot = np.eye(3)[cho]
    fitc = {}
    for nm, p in (("fitted", P), ("code", Pcode)):
        A, C = curves(p)
        fitc[f"a_pearson_{nm}"] = np.corrcoef(A, C)[0, 1]
        fitc[f"a_spearman_{nm}"] = stats.spearmanr(A, C)[0]
        fitc[f"b_pearson_{nm}"] = np.corrcoef(p.ravel(), onehot.ravel())[0, 1]
        fitc[f"b_spearman_{nm}"] = stats.spearmanr(p.ravel(), onehot.ravel())[0]
    fitc["deposited"] = np.corrcoef(*curves(Pcode, matlab=True))[0, 1]
    return dict(joint=b, sep=np.array(sep), nll=nll, ok=ok, ok_sep=ok2, fit=fitc, n=len(cho), iev=iev, fev=fev,
                trials=g.Trial.to_numpy(), order=order, cho=cho)


def add_q_rank(ins, models):
    """Reading e: the best and worst familiar image by action value, on trials with a response."""
    out = {}
    for pid, m in models.items():
        for t, o, c in zip(m["trials"], m["order"], m["cho"]):
            out[(pid, t)] = (float(c == o[0]), float(c == o[1]))
    k = [out.get((a, b), (0.0, 0.0)) for a, b in zip(ins.PID, ins.trial)]
    ins["best_e"], ins["worst_e"] = np.array(k).T
    return ins


# ---------------------------------------------------------------------------- EEG
FS = 500
NOT_EEG = ["Empty", "EKG", "AudioOutput"]
EYES, MASTOIDS = ["Above Eye", "Below Eye"], ["Left Mastoid", "Right Mastoid"]
CPZ = (-32.9279, 0.0, 78.363)  # position given in GC_Bandit_Step1_EEG_CLEANUP.m
# channels the authors added by eye to the bad ones, by original id (code/APPLE_GC_Bandit.m);
# its channel 16 of the 60 is Oz in the order of the files without eye and mastoid channels
BY_EYE = {10615: ["O2"], 10624: ["O2"], 10625: ["O1", "Pz"], 10634: ["O1"], 10636: ["Pz"]}
WINDOWS = {"P3a": ("FCz", 350, 530), "P3b": ("POz", 230, 430)}  # Methods, EEG Data Preprocessing
BASELINES = {"200": -200, "500": -500}  # code: -200 to 0 ms; the epoch's whole pre-stimulus part


# Six recordings name the eye and mastoid channels, and two others, after the cap's standard layout.
# The authors' code takes these channels by their number (EyeChannels = [5 27], MastoidChannels =
# [10 21]) in every subject, so they are renamed by number here; the notebook checks the eyes.
RENAME = {"FT9": "Below Eye", "FT10": "Above Eye", "TP9": "Left Mastoid", "TP10": "Right Mastoid",
          "EOG": "Empty", "SCR": "EKG"}


# rules for the blink components, and the one adopted (process_eeg)
RULES = ("veog", "template", "both", "list")
RULE = "both"


def _spline(pos_from, pos_to, m=4, terms=50, reg=1e-5):
    """Spherical spline interpolation matrix (Perrin et al. 1989). The small ridge is MNE's default;
    without one the weights of neighbouring channels grow large and add noise."""
    a = pos_from / np.linalg.norm(pos_from, axis=1, keepdims=True)
    b = pos_to / np.linalg.norm(pos_to, axis=1, keepdims=True)
    n = np.arange(1, terms + 1)
    c = np.concatenate([[0], (2 * n + 1) / (n ** m * (n + 1) ** m)]) / (4 * np.pi)

    def g(x):
        return np.polynomial.legendre.legval(np.clip(x, -1, 1), c)
    k = len(a)
    G = np.zeros((k + 1, k + 1))
    G[:k, :k], G[:k, k], G[k, :k] = g(a @ a.T) + reg * np.eye(k), 1, 1
    H = np.hstack([g(b @ a.T), np.ones((len(b), 1))])
    return (H @ np.linalg.pinv(G))[:, :k]


def read_eeg(sub, n_channels, start, stop):
    """Seconds start to stop of a recording (samples by channels, microvolts), by a range request."""
    f = files()[f"{sub}/eeg/{sub}_task-ThreeArmedBandit_eeg.fdt"]
    a, b = (int(t * FS) * n_channels * 4 for t in (start, stop))
    req = urllib.request.Request(f["url"], headers={"Range": f"bytes={a}-{b - 1}"})
    return np.frombuffer(_open(req), "<f4").reshape(-1, n_channels).astype(float)


def _z(x):
    return (x - x.mean()) / x.std(ddof=1)


def process_eeg(sub, pid, onsets, listed=()):
    """P3 amplitudes of the 350 trials of a subject, with the rejected channels and epochs.

    Methods, EEG Data Preprocessing and Analysis: band-pass 0.1 to 20 Hz, ICA to remove blinks,
    average reference, bad electrodes and epochs removed, epochs from -500 to 1000 ms, baseline
    correction. The paper rejected by eye and does not list what it removed. ASSUMPTION: automatic
    rules modelled on the authors' APPLE script stand in for that: channels with a z above 3 of
    the distance-corrected variance or above 5 of the kurtosis, with the channels the script adds
    by name, are interpolated; epochs with a z above 3 of deviation, variance or range are dropped
    (FASTER). Components are removed by the two rules of the same script, both together (`both`):
    those whose correlation with the vertical eye channel, and those whose map's correlation with a
    frontopolar template, has a z above 3, or the most correlated one when none has. The eye
    channel alone (`veog`), used in the first version of this entry, left the blinks in two
    recordings; `both` was chosen on what is left of the blinks, before any claim was run with it.
    `list` removes the component numbers of the authors' code/BANDIT_ICAs.xlsx, which count the
    components of their own decompositions. Every rule's amplitudes are returned. ICA (Picard, extended, orthogonal) starts
    from the identity, as EEGLAB's runica does, so nothing is random.
    """
    from picard import picard
    pre = f"{sub}/eeg/{sub}_task-ThreeArmedBandit_"
    ch = table(pre + "channels.tsv", sep="\t").name.replace(RENAME).tolist()
    el = table(pre + "electrodes.tsv", sep="\t").set_index("name")
    raw = np.frombuffer(get(pre + "eeg.fdt"), "<f4").reshape(-1, len(ch))
    lo, hi = max(int((onsets[0] - 10) * FS), 0), min(int((onsets[-1] + 10) * FS), len(raw))
    use = [i for i, c in enumerate(ch) if c not in NOT_EEG]
    names = [ch[i] for i in use]
    x = np.ascontiguousarray(raw[lo:hi, use].T)
    del raw
    x -= x.mean(1, keepdims=True)
    # Filters are linear, so the artefact steps run on data at 100 Hz, and the band-pass at the
    # full rate is applied at the end, to the two channels that are measured.
    d = signal.resample_poly(x, 1, 5, axis=1)
    d = signal.sosfiltfilt(signal.butter(2, [0.1, 20], "bandpass", fs=FS / 5, output="sos"), d, axis=1)
    veog = d[names.index(EYES[0])] - d[names.index(EYES[1])]
    r_eye = np.corrcoef(veog, d[names.index("Fp1")] - d.mean(0))[0, 1]
    # recover the reference CPz, average reference, drop eyes and mastoids, average reference again
    names.append("CPz")
    k = [i for i, c in enumerate(names) if c not in EYES + MASTOIDS]
    R = np.eye(len(names)) - 1 / len(names)
    R = R[k] - R[k].mean(0)
    R = R[:, :-1]  # the recorded CPz is zero
    d, names = R @ d, [names[i] for i in k]
    pos = np.array([CPZ if c == "CPz" else [float(el.loc[c, a]) for a in "xyz"] for c in names])
    # bad channels, referenced to FCz
    ref = names.index("FCz")
    y = d - d[ref]
    other = [i for i in range(len(names)) if i != ref]
    u = pos / np.linalg.norm(pos, axis=1, keepdims=True)
    dist = np.arccos(np.clip(u[other] @ u[ref], -1, 1))
    lv = np.log(y[other].var(1))
    zv = _z(lv - np.polyval(np.polyfit(dist, lv, 2), dist))
    zk = _z(stats.kurtosis(y[other], axis=1))
    # FCz is the reference of this step, as in the authors' script (ref_chan = 36), so the rule cannot
    # flag it. The same rule with POz as the reference says whether it would.
    q = names.index("POz")
    oth = [i for i in range(len(names)) if i != q]
    yq, dq = d[oth] - d[q], np.arccos(np.clip(u[oth] @ u[q], -1, 1))
    lq = np.log(yq.var(1))
    z_fcz = (_z(lq - np.polyval(np.polyfit(dq, lq, 2), dq))[oth.index(ref)],
             _z(stats.kurtosis(yq, axis=1))[oth.index(ref)])
    bad = sorted({names[other[i]] for i in np.where((np.abs(zv) > 3) | (zk > 5))[0]}
                 | set(BY_EYE.get(pid, [])))
    T = np.eye(len(names))
    if bad:
        b = [names.index(c) for c in bad]
        g = [i for i in range(len(names)) if i not in b]
        T[b] = 0
        T[np.ix_(b, g)] = _spline(pos[g], pos[b])
    T = T - T.mean(0)
    d = T @ d
    # epochs
    s0 = np.round(np.asarray(onsets) * FS).astype(int) - lo
    e5 = (s0 // 5)[:, None] + np.arange(-50, 100)
    ep = d[:, e5]  # channels, trials, samples
    m = ep.mean(2)
    crit = [np.abs(m - m.mean(1, keepdims=True)).mean(0), ep.var(2).mean(0), np.ptp(ep, axis=2).mean(0)]
    good = ~np.any([np.abs(_z(c)) > 3 for c in crit], axis=0)
    # ICA on the kept epochs, from -500 to 2000 ms
    seg = np.unique(((s0[good] // 5)[:, None] + np.arange(-50, 200)).ravel())
    seg = seg[seg < d.shape[1]]
    z = d[:, seg]
    z = z - z.mean(1, keepdims=True)
    rank = len(names) - 1 - len(bad)
    w, V = np.linalg.eigh(np.cov(z))
    w, V = w[::-1][:rank], V[:, ::-1][:, :rank]
    K = (V / np.sqrt(w)).T
    _, W, S = picard(K @ z, ortho=True, extended=True, whiten=False, centering=False,
                     w_init=np.eye(rank), max_iter=300, tol=1e-4)
    U = W @ K
    A = np.linalg.pinv(U)
    power = (A ** 2).sum(0) * S.var(1)
    order = np.argsort(-power)  # EEGLAB numbers components by the variance they project
    r = np.array([abs(np.corrcoef(s, veog[seg])[0, 1]) for s in S])
    # the frontopolar template of the authors' script: a Gaussian of 30 mm around the most anterior sites
    front = np.where(pos[:, 0] > pos[:, 0].max() - 1e-6)[0]
    near = np.mean([np.exp(-((pos - pos[i]) ** 2).sum(1) / (2 * 30 ** 2)) for i in front], 0)
    q = np.array([np.corrcoef(A[:, k], near)[0, 1] for k in range(A.shape[1])])

    def pick(v):
        far = np.where(np.abs(_z(v)) > 3)[0]
        return far if len(far) else np.array([np.abs(v).argmax()])
    removed = {"veog": pick(r), "template": pick(q)}
    removed["both"] = np.union1d(removed["veog"], removed["template"])
    removed["list"] = order[[k - 1 for k in listed]] if listed else np.array([], int)
    # the mean response at the blinks, before and after: the peaks of Fp1 above six robust SDs, less
    # the level 500 to 300 ms before them
    fp = d[names.index("Fp1")]
    mad = 1.4826 * np.median(np.abs(fp - np.median(fp)))
    pk = signal.find_peaks(fp - np.median(fp), height=6 * mad, distance=50)[0]
    pk = pk[(pk > 60) & (pk < len(fp) - 60)]

    def at_blinks(y):
        w = y[pk[:, None] + np.arange(-50, 51)].mean(0) if len(pk) else np.full(101, np.nan)
        return float(w[50] - w[:21].mean())
    rows, C = [], {}
    for rule, out in removed.items():
        clean = np.eye(len(names)) - A[:, out] @ U[out]
        C[rule] = clean @ T @ R
        rows.append(dict(PID=pid, rule=rule, n_ic=len(out), rank=[int(np.where(order == k)[0][0]) + 1 for k in out],
                         **{f"{c} {w}": at_blinks(m[names.index(c)] if w == "before" else m[names.index(c)] @ d)
                            for c in ("Fp1", "FCz", "POz") for w, m in (("before", d), ("after", clean))}))
    # amplitudes at 500 Hz
    res = pd.DataFrame(dict(PID=pid, trial=np.arange(len(s0)), good=good))
    tm = np.arange(-250, 501) * 2
    sos = signal.butter(2, [0.1, 20], "bandpass", fs=FS, output="sos")
    erp = {}
    for comp, (site, t1, t2) in WINDOWS.items():
        for rule in RULES:
            s = signal.sosfiltfilt(sos, C[rule][names.index(site)].astype("f4") @ x)
            e = s[s0[:, None] + np.arange(-250, 501)]
            for bn, b0 in BASELINES.items():
                base = e[:, (tm >= b0) & (tm <= 0)].mean(1, keepdims=True)
                res[f"{comp}_{bn}" + ("" if rule == RULE else "_" + rule)] = (e - base)[:, (tm >= t1) & (tm <= t2)].mean(1)
                if bn == "200" and rule == RULE:
                    erp[comp] = (e - base).astype("f4")
    info = dict(PID=pid, bad=bad, n_bad_epochs=int((~good).sum()), r_ic=float(r.max()), r_eye=float(r_eye),
                z_fcz=z_fcz, n_blinks=len(pk), blinks=rows)
    return res, info, erp


def _job(a):
    t = time.time()
    r = process_eeg(*a)
    r[1]["seconds"] = time.time() - t
    return r
