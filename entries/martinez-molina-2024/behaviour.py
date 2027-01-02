"""Trial tables and models of the paper's three behavioural analyses, from the claims file (RT-MSIT, RT-TMS, BAYES).

Choices the claims file and the paper leave open, each run or stated in the notebook:
- pOE (Equation 1) is an error on the previous Go stimulus (no response), pCE one on the previous Nogo;
- the learning rate of the TMS fit is estimated on the fifth run of each sub-block (Methods) with Q carried from one fifth
  run to the next and started again at each session, as BEHAVIOR_TMS_models_.R does by passing only those trials."""
import numpy as np
import pandas as pd
from scipy import stats

import ddm


def first_of(*cols):
    f = np.zeros(len(cols[0]), bool)
    for c in cols:
        c = np.asarray(c)
        f |= np.r_[True, c[1:] != c[:-1]]
    return f


def paired(x, label=""):
    """Two-sided Wilcoxon signed-rank test of differences x, with the mean and its t-based 95% interval."""
    x = np.asarray(x, float)
    x = x[np.isfinite(x)]
    n, m = len(x), x.mean()
    h = stats.t.ppf(.975, n - 1) * x.std(ddof=1) / np.sqrt(n)
    p = stats.wilcoxon(x).pvalue
    print(f"{label:58s} n {n:3d}  mean {m:7.3f} [{m - h:7.3f}, {m + h:7.3f}]  median {np.median(x):7.3f}  p {p:.3g}")
    return dict(n=n, mean=m, lo=m - h, hi=m + h, median=float(np.median(x)), p=float(p), x=x)


# --- MSIT -------------------------------------------------------------------

def msit_table(d, acc="Acu", seq="trial", val="value"):
    d = d.copy()
    d["acc"], d["pos"], d["conflict"] = d[acc], d[seq], (d[val] == 12) * 1.
    early, late = d.pos < 3, (d.pos > 2) & (d.pos < 6)
    d["part"] = np.where(early, "early", np.where(late, "late", ""))
    d["level"] = np.where((early & (d.conflict == 0)) | (late & (d.conflict == 1)), "higher",
                          np.where((early & (d.conflict == 1)) | (late & (d.conflict == 0)), "lower", ""))
    return d.reset_index(drop=True)


def rt_by_expectation(d, correct_only=False, within=None):
    q = d[(d.rt > 100) & (d.level != "")]
    q = q[q.acc == 1] if correct_only else q
    q = q if within is None else q[q.conflict == within]
    m = q.groupby(["sub", "level"]).rt.median().unstack()
    return m.higher - m.lower


def accuracy_late_early(d, conflict, all_trials=False):
    q = d[((d.rt > 100) | all_trials) & (d.part != "") & (d.conflict == conflict)]
    m = q.groupby(["sub", "part"]).acc.mean().unstack()
    return m.late - m.early


MSIT_START = dict(b0=3.0, v=3.0)


def msit_model(d, which, q0=0.5, alpha=None, nonconflict_only=False, pcnf=False, tau=(0, 100)):
    """M0, M1, M2, M3seq, M3Q or M4 (Equation 14) for the MSIT. alpha: fixed learning rate per participant."""
    f = first_of(d["sub"])
    o = np.ones(len(d))
    perr = np.r_[0, 1 - d.acc.to_numpy()[:-1]] * ~f
    prev = np.r_[0, d.conflict.to_numpy()[:-1]] * ~f
    gate = (1 - d.conflict.to_numpy()) if nonconflict_only else o
    c = prev if pcnf else d.conflict.to_numpy()
    F = {"M0": np.c_[o, c, perr], "M1": np.c_[o, d.pos, c, perr],
         "M2": np.c_[o, 1 - (1 - q0) ** (d.pos - 1), c, perr]}.get(which, np.c_[o, gate, c, perr])
    names = ["b0", "b2", "b3"] if which == "M0" else ["b0", "b1", "b2", "b3"]
    rt = np.where(d.acc == 1, 1, -1) * d.rt.to_numpy() / 1000
    kw = dict(conf=d.conflict.to_numpy(), first=f, nseq=d.pos.to_numpy(), q0=q0, tau=tau)
    if alpha is not None:
        F = np.c_[o, ddm.learned_q(d["sub"].map(alpha).to_numpy(), d.conflict.to_numpy(), f, q0), c, perr]
        return ddm.Model(d["sub"], rt, d.rt > 100, F, names, **kw)
    if which in ("M0", "M1", "M2"):
        return ddm.Model(d["sub"], rt, d.rt > 100, F, names, **kw)
    return ddm.Model(d["sub"], rt, d.rt > 100, F, names, isex=[0, 1, 0, 0], ver={"M3seq": "seq", "M3Q": "Q", "M4": "mix"}[which], **kw)


def alpha_mean(model, p, floor=0.015):
    """Posterior mean of each participant's learning rate, values below 0.015 set to it (model_msit_.R; F4)."""
    return dict(zip(model.subjects, np.maximum(p["alpha_s"].mean(0), floor)))


# --- Go-Nogo ----------------------------------------------------------------

GNG_START = dict(b0=100.0, v=0.25)
LOG_START = dict(b0=5.8, v=0.1)      # the sampler refuses a start where a gradient is exactly zero


def gng_zenodo(z, replication=False):
    """Experiment 1 (Behavioral_GNG.csv) or its replication. Q starts at a participant's first trial (R code)."""
    if replication:
        d = pd.DataFrame(dict(sub=z.SU, go=z.value == 10, rt=z.rt, seq=z.seq * (z.value == 10)))
    else:
        d = pd.DataFrame(dict(sub=z.SU, go=z.est == 1, rt=z.rt))
    d["block"] = 0
    return gng_table(d)


def gng_late_early(d):
    """Per participant, late minus early: median RT; accuracy of a Nogo after 3 to 5 against 1 or 2 Go; accuracy by the R code."""
    ok = (d.rt > 40) & (d.rt < 1500)
    q = d[d.go & ok]
    m = q.assign(p=np.where(q.seq < 3, 0, np.where(q.seq < 6, 1, 2))).groupby(["sub", "p"]).rt.median().unstack()
    n = np.r_[0, d.seq.to_numpy()[:-1]]
    g = d[~d.go & ~d["first"] & (n > 0)].assign(p=np.where(n < 3, 0, np.where(n < 6, 1, 2))[(~d.go & ~d["first"] & (n > 0)).to_numpy()])
    a = 1 - g.groupby(["sub", "p"]).err.mean().unstack()
    c = d[ok & (d.seq < 6)]
    c = 1 - c.assign(p=(c.seq > 2) * 1).groupby(["sub", "p"]).err.mean().unstack()
    return m[1] - m[0], a[1] - a[0], c[1] - c[0]


def gng_table(d):
    """d: sub, block (a change starts Q and the sequence again), go, rt (negative: no response), and seq if given."""
    d = d.reset_index(drop=True)
    d["first"] = first_of(d["sub"], d["block"])
    if "seq" not in d:
        s, seq = 0, []
        for g, f in zip(d.go, d["first"]):
            s = 0 if not g else (1 if f else s + 1)
            seq.append(s)
        d["seq"] = seq
    d["err"] = np.where(d.go, ~(d.rt > 0), d.rt > 0)
    pe, pn = np.r_[False, d.err.to_numpy()[:-1]] & ~d["first"], np.r_[False, ~d.go.to_numpy()[:-1]]
    d["pCE"], d["pOE"], d["pE"] = pe & pn, pe & ~pn, pe
    d["fit"] = d.go & (d.rt > 40) & (d.rt < 1500) & ~d["first"]
    nx = np.r_[~d.go.to_numpy()[1:] & ~d["first"].to_numpy()[1:] & np.isfinite(d.rt.to_numpy()[1:]), False]
    d["acc_next"] = np.where(nx & d.fit, np.r_[~d.err.to_numpy()[1:], False] * 1., -1.)
    return d


def gng_model(d, which, tau=(10, 100), joint=False, code_errors=False, q0=0.25, lognormal=False):
    """M0, M1, M2, M3seq, M3Q or M4 for the Go-Nogo task; joint adds Equations 6 to 9."""
    o = np.ones(len(d))
    e = [d.pCE, d.pE if code_errors else d.pOE]
    ex = {"M1": d.seq, "M2": 1 - (1 - q0) ** np.maximum(d.seq - 1, 0)}.get(which, o)
    F = np.c_[(o, *e)] if which == "M0" else np.c_[(o, ex, *e)]
    names = ["b0", "b2", "b3"] if which == "M0" else ["b0", "b1", "b2", "b3"]
    kw = dict(conf=~d.go * 1., first=d["first"], nseq=np.maximum(d.seq, 1), q0=q0, tau=(0.001, 10) if lognormal else tau, lognormal=lognormal)
    if which not in ("M0", "M1", "M2"):
        kw.update(isex=[0, 1, 0, 0], ver={"M3seq": "seq", "M3Q": "Q", "M4": "mix"}[which])
    if joint:
        kw.update(acc=d.acc_next, G=np.c_[o, o], gnames=["a0", "a1"], incc=[0, 1, 1, 1])
    return ddm.Model(d["sub"], d.rt.fillna(-99), d.fit, F, names, **kw)


# --- TMS --------------------------------------------------------------------

TMS_START = dict(b0=120.0, v=0.23)
TMS_BETAS = ["b0", "b1 Ex", "b2 pCE", "b3 pOE", "b4 Ex*TMS", "b5 Ex*TMStheta", "b6 Ex*TMSsfg", "b7 Ex*TMStheta*sfg",
             "b8 TMS", "b9 TMStheta", "b10 TMSsfg", "b11 TMStheta*sfg"]
TMS_ACC = ["a0", "a1", "a2 TMS", "a3 TMStheta", "a4 TMSsfg", "a5 TMStheta*sfg"]


def late_early(d, cond="cond", upper=True, by=("sub", "site")):
    """Median RT of late minus early Go stimuli per participant, site and TMS condition (RT-TMS)."""
    q = d[d.go & (d.rt > 40) & (d.rt < 1500)]
    q = q.assign(part=np.where(q.seq < 3, "early", np.where((q.seq < 6) | (not upper), "late", "")))
    m = q[q.part != ""].groupby([*by, *([cond] if cond else []), "part"]).rt.median().unstack()
    return m.late - m.early


def tms_model(d, cond="cond", alpha=None, joint=False, tau=(1, 200)):
    """Equation 10, or with joint Equations 11 to 13. alpha None: the M3(seq) learning rates are sampled."""
    o, A = np.ones(len(d)), (d.site == "SFG") * 1.
    T, H = (d[cond] != 50) * 1., (d[cond] == 51) * 1.
    F = np.c_[o, o, d.pCE, d.pOE, T, H, T * A, H * A, T, H, T * A, H * A]
    isex = np.array([0, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0], bool)
    kw = dict(conf=~d.go * 1., first=d["first"], nseq=np.maximum(d.seq, 1), q0=0.25, tau=tau)
    if alpha is None:
        kw.update(isex=isex, ver="seq")
    else:
        F[:, isex] *= expectation(d, alpha)[:, None]
    if joint:
        kw.update(acc=d.acc_next, G=np.c_[o, o, T, H, T * A, H * A], gnames=TMS_ACC, incc=[0, *[1] * 7, 0, 0, 0, 0])
    return ddm.Model(d["sub"], d.rt.fillna(-99), d.fit, F, TMS_BETAS, **kw)


def expectation(d, alpha):
    """Ex of M3(seq) for every trial (Equations 3 and 4), given a learning rate per participant."""
    Q = ddm.learned_q(d["sub"].map(alpha).to_numpy(), ~d.go.to_numpy() * 1., d["first"].to_numpy(), 0.25)
    return 1 - (1 - Q) ** np.maximum(d.seq.to_numpy() - 1, 0)


def fifth_runs(d):
    q = d[d.run_in_block == 5].reset_index(drop=True)
    q["first"] = first_of(q["sub"], q["site"])
    return q


def alpha_mode(model, p):
    """Posterior mode of each participant's learning rate (B1, as the R code)."""
    g = np.linspace(0, 1, 1001)
    return {s: float(g[np.argmax(stats.gaussian_kde(a)(g))]) for s, a in zip(model.subjects, p["alpha_s"].T)}
