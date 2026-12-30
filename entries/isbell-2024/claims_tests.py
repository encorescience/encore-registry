"""The tests of claims/isbell-2024.yaml, applied to the per-trial measures of oddball.process.

A `reading` is a dict: pipeline, tones ('a1' or 'a2'), channels ('b1' all scalp, 'b2' the cluster, or 'b3' the 19
channels that the paper's .erp files record), sample ('S1' or 'S2'), and bad ('rule', 'code4', or 'not visual', which
leaves the rule out of the visual task). `table` gives one row per participant; the functions below it give
the numbers and outcome of each claim, by the criterion's own rule."""
import numpy as np
import pandas as pd
from scipy import stats

from oddball import CLUSTER, CODE_BAD, SCALP, TESTED, UNSHIFTED, seed

ADOPTED = dict(pipeline="main", tones="a1", channels="b1", sample="S1", bad="rule")
DPRIME = dict(low=0.005, missing="error", late="as given")


def trial_mask(r, reading):
    """Accepted trials of one recording, and the cluster channels used (criterion, steps 6 to 8)."""
    m, t, task = r["runs"][reading["pipeline"]], r["trials"], r["task"]
    cl = [SCALP.index(c) for c in CLUSTER[task]]
    test = {"b1": list(range(len(SCALP))), "b2": cl, "b3": [SCALP.index(c) for c in TESTED]}[reading["channels"]]
    rare = t["rare"].to_numpy()
    use = np.ones(len(t), bool) & m["inside"]
    if task == "auditory":
        if reading["tones"] == "a1":
            use &= rare | ~t["after_rare"].to_numpy()
    else:                                                    # correct, 200 to 1000 ms after the shifted code
        rt = t["rt"] + (20 if reading["pipeline"] in UNSHIFTED.values() else 0)
        use &= ((t["response"] == "S201") & (rt >= 200) & (rt <= 1000)).to_numpy()
    bad = []
    # share of frequent trials beyond +/-200 uV per channel, z over the tested channels (IDEA_MMN_08_1)
    loss = (m["absmax"][use & ~rare][:, test] > 200).mean(0) * 100
    if loss.std() > 0 and not (reading["bad"] == "not visual" and task == "visual"):
        z = (loss - loss.mean()) / loss.std(ddof=1)
        bad = [test[i] for i in np.flatnonzero((loss > 10) & (z >= 3.29))]
    if reading["bad"] == "code4" and task == "auditory":     # within the cluster, the code's four instead
        bad = [i for i in bad if i not in cl] + ([SCALP.index(CODE_BAD[r["id"]])] if r["id"] in CODE_BAD else [])
    keep = [c for c in test if c not in bad]
    ok = use & (m["absmax"][:, keep].max(1) <= 200) & (m["p2p"][:, keep].max(1) <= 125) & ~m["eog"]
    return ok, rare, [c for c in cl if c not in bad], [SCALP[c] for c in bad]


def rejections(r, reading):
    """Trials of one recording rejected by each criterion (a trial can fail several), and the channels at fault."""
    m = r["runs"][reading["pipeline"]]
    none = {**r, "runs": {reading["pipeline"]: {**m, "absmax": m["absmax"] * 0, "p2p": m["p2p"] * 0,
                                                "eog": m["eog"] & False}}}
    use = trial_mask(none, reading)[0]                              # the trials that are candidates
    ok, _, _, bad = trial_mask(r, reading)
    test = {"b1": SCALP, "b2": CLUSTER[r["task"]], "b3": TESTED}[reading["channels"]]
    keep = [SCALP.index(c) for c in test if c not in bad]
    over = ((m["absmax"][:, keep] > 200) | (m["p2p"][:, keep] > 125))[use]
    by = {SCALP[c]: int(n) for c, n in zip(keep, over.sum(0)) if n}
    return dict(candidates=int(use.sum()), accepted=int((ok & use).sum()), scalp=int(over.any(1).sum()),
                **{k: int(v[use].sum()) for k, v in m["eye"].items()},
                channels=" ".join(f"{k}:{v}" for k, v in sorted(by.items(), key=lambda t: -t[1])[:5]))


def bsme(a, b, rng, n=10000):
    """SD over n bootstrap resamples of the trials of each condition of mean(a) - mean(b), per column."""
    out = np.zeros((n, a.shape[1]))
    for x, s in ((a, 1), (b, -1)):
        w = rng.multinomial(len(x), np.full(len(x), 1 / len(x)), size=n)
        out += s * (w @ x) / len(x)
    return out.std(0, ddof=1)


def scores(r, reading, boot_seed=None):
    ok, rare, cl, bad = trial_mask(r, reading)
    s = r["runs"][reading["pipeline"]]["score"].astype(float)[:, cl]
    f, q = s[ok & ~rare], s[ok & rare]
    d = dict(n_freq=len(f), n_rare=len(q), bad=",".join(bad))
    if min(len(f), len(q)) < 2:
        return d
    d.update(freq=f.mean(), rare=q.mean(), diff=q.mean() - f.mean())
    for name, x in (("freq", f), ("rare", q)):
        d[f"asme_{name}"] = x.mean(1).std(ddof=1) / np.sqrt(len(x))
        one = x.std(0, ddof=1) / np.sqrt(len(x))
        d[f"asme_{name}_single"] = one.mean()
        d.update({f"asme_{name}_{SCALP[c]}": v for c, v in zip(cl, one)})
    if boot_seed is not None:
        b = bsme(np.c_[q.mean(1), q], np.c_[f.mean(1), f], np.random.default_rng(boot_seed))
        d["bsme"], d["bsme_single"] = b[0], b[1:].mean()
    return d


def dprime(t, low=0.005, missing="error", late="as given"):
    """d' from the responses (criterion of dprime-performance)."""
    correct, wrong = (t["response"] == "S201").to_numpy(), (t["response"] == "S202").to_numpy()
    keep = np.ones(len(t), bool)
    if late == "left out":
        keep &= ~((correct | wrong) & ~t["rt"].between(200, 1000).to_numpy())
    if missing == "left out":
        keep &= correct | wrong
    rare = t["rare"].to_numpy()
    hit, fa = correct[keep & rare].mean(), 1 - correct[keep & ~rare].mean()
    adj = lambda p: 0.995 if p == 1 else low if p == 0 else p
    return stats.norm.ppf(adj(hit)) - stats.norm.ppf(adj(fa)), hit, fa


def table(R, Q, reading=ADOPTED, boot_offset=0, boot=True, dp=DPRIME):
    """One row per participant of the questionnaire table Q, with the ERP scores of the sample asked for."""
    out = Q.copy().set_index("participant_id")
    for task, k in (("auditory", "mmn"), ("visual", "p3b")):
        rows = {}
        for sub in out.index:
            r = R.get((sub, task))
            if r is None or reading["pipeline"] not in r["runs"]:
                continue
            if reading["sample"] == "S1" and not out.at[sub, f"s1_{k}"]:
                continue
            if reading["sample"] == "S2" and not out.at[sub, "s2"]:
                continue
            bs = seed("erp-data-quality", boot_offset) + int(sub[4:]) * 10 + (k == "p3b") if boot else None
            rows[sub] = scores(r, reading, bs)
            if k == "p3b":
                rows[sub]["dprime"], rows[sub]["hit"], rows[sub]["fa"] = dprime(r["trials"], **dp)
        d = pd.DataFrame.from_dict(rows, orient="index")
        if reading["sample"] == "S2":
            # Assumptions, not rules the paper states in this form. The paper leaves out participants for
            # "participant performance" (Methods, Participants) without a threshold; its OSF table says "Accuracy at
            # or below chance", taken here as at most half of the rare stimuli correct. It leaves out aSME outliers
            # that also show no discernible evoked potential; nobody looks at plots here, so every aSME outlier goes.
            # reading["s2_rules"] turns either off.
            rules = reading.get("s2_rules", ("hit", "asme"))
            if k == "p3b" and "hit" in rules:
                d = d[d.hit > 0.5]
            d = d.dropna(subset=["diff"])
            if "asme" in rules:
                z = lambda c: np.abs((d[c] - d[c].mean()) / d[c].std())
                d = d[(z("asme_freq") <= 3.29) & (z("asme_rare") <= 3.29)]
        out = out.join(d.rename(columns=lambda c: c if c == "dprime" else f"{k}_{c}"))
    has = out[["mmn_diff", "p3b_diff"]].notna()
    out["n_tasks"] = has.sum(1)
    return out


# ---------------------------------------------------------------- tests
def corr(a, b):
    ok = a.notna() & b.notna()
    r, p = stats.pearsonr(a[ok], b[ok])
    return dict(r=r, p=p, n=int(ok.sum()))


def ols(y, *xs):
    """Ordinary least squares with an intercept: B, SE, p and beta per predictor, and R2."""
    d = pd.concat([y, *xs], axis=1).dropna().to_numpy(float)
    Y, X = d[:, 0], np.c_[np.ones(len(d)), d[:, 1:]]
    b, *_ = np.linalg.lstsq(X, Y, rcond=None)
    e, df = Y - X @ b, len(Y) - X.shape[1]
    se = np.sqrt(np.diag(np.linalg.inv(X.T @ X)) * (e @ e) / df)
    p = 2 * stats.t.sf(np.abs(b / se), df)
    beta = b[1:] * X[:, 1:].std(0, ddof=1) / Y.std(ddof=1)
    return dict(B=b[1:], se=se[1:], p=p[1:], beta=beta, R2=1 - (e @ e) / ((Y - Y.mean()) ** 2).sum(), n=len(Y))


REP, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"
near = lambda v, target, tol: int(abs(v - target) <= tol)   # int, so that two can be added


def absence(ps, partial=True):
    """Outcome of a claim of absence from its p-values: none significant, one, or more."""
    k = sum(p < 0.05 for p in ps)
    return REP if k == 0 else PART if (partial and k == 1) else NOT


def three(value, target, tol, p, sign):
    if near(value, target, tol) and p < 0.05:
        return REP
    return PART if np.sign(value) == sign and p < 0.05 else NOT


def two_of(B, target, tol, p):
    """Criterion of the P3b regressions: positive, within tolerance and significant."""
    if B <= 0:
        return NOT
    k = near(B, target, tol) + int(p < 0.05)
    return {2: REP, 1: PART, 0: NOT}[k]


def evaluate(T, edu="parent_edu"):
    """Outcome and measured values of every claim that rests on the per-participant table T (one reading)."""
    out = {}
    mmn, p3b = T["mmn_diff"], T["p3b_diff"]
    E, S = T[edu], T["ses"]
    t = stats.ttest_1samp(mmn.dropna(), 0)
    m = mmn.mean()
    out["mmn-amplitude"] = (REP if near(m, -2.18, 0.22) else PART if m < 0 and t.pvalue < 0.05 else NOT, [m])
    f, q = T["mmn_freq"].mean(), T["mmn_rare"].mean()
    k = near(f, 0.70, 0.15) + near(q, -1.45, 0.20)
    out["mmn-condition-amplitudes"] = (REP if k == 2 else PART if k == 1 or (q < 0 < f) else NOT, [f, q])
    t = stats.ttest_1samp(p3b.dropna(), 0)
    m = p3b.mean()
    out["p3b-amplitude"] = (REP if near(m, 5.94, 0.59) else PART if m > 0 and t.pvalue < 0.05 else NOT, [m])
    f, q = T["p3b_freq"].mean(), T["p3b_rare"].mean()
    k = near(f, 6.34, 0.63) + near(q, 12.30, 1.23)
    out["p3b-condition-amplitudes"] = (REP if k == 2 else PART if k == 1 or q > f else NOT, [f, q])
    v = [T[c].mean() for c in ("mmn_n_freq", "mmn_n_rare", "p3b_n_freq", "p3b_n_rare")]
    k = sum(near(a, b, c) for a, b, c in zip(v, (191.14, 68.56, 149.47, 33.13), (19.1, 6.9, 14.9, 3.3)))
    out["artifact-free-trial-counts"] = (REP if k == 4 else PART if k >= 2 else NOT, v)
    if "mmn_bsme" in T:
        for tag, name in (("", "erp-data-quality"), ("_single", "erp-data-quality (single channels)")):
            v = [T[c + tag].mean() for c in ("mmn_bsme", "p3b_bsme", "mmn_asme_freq", "mmn_asme_rare",
                                             "p3b_asme_freq", "p3b_asme_rare")]
            k = sum(near(a, b, c) for a, b, c in zip(v, (1.16, 1.72, 0.61, 1.02, 0.87, 1.75),
                                                     (0.12, 0.17, 0.06, 0.10, 0.09, 0.18)))
            out[name] = (REP if k == 6 else PART if k >= 3 else NOT, v)
            if not tag and "p3b_asme_freq_Pz" in T:           # diagnosis: the paper's visual aSME column is Pz
                w = v[:4] + [T["p3b_asme_freq_Pz"].mean(), T["p3b_asme_rare_Pz"].mean()]
                j = sum(near(a, b, c) for a, b, c in zip(w, (1.16, 1.72, 0.61, 1.02, 0.87, 1.75),
                                                         (0.12, 0.17, 0.06, 0.10, 0.09, 0.18)))
                out["erp-data-quality (visual aSME at Pz)"] = (REP if j == 6 else PART if j >= 3 else NOT, w)
            c = corr(T["mmn_bsme" + tag], T["p3b_bsme" + tag])
            out["mmn-p3b-data-quality-correlation" + (" (single channels)" if tag else "")] = (
                three(c["r"], 0.31, 0.031, c["p"], 1), [c["r"], c["p"], c["n"]])
            cs = [corr(T[a + tag], b) for a in ("mmn_bsme", "p3b_bsme") for b in (E, S)]
            out["ses-data-quality-null" + (" (single channels)" if tag else "")] = (
                absence([c["p"] for c in cs]), [x for c in cs for x in (c["r"], c["p"])])
    d = T["dprime"].mean()
    out["dprime-performance"] = (REP if near(d, 3.42, 0.34) else NOT, [d])
    c = corr(E, p3b)
    out["p3b-parent-education-correlation"] = (three(c["r"], 0.26, 0.026, c["p"], 1), [c["r"], c["p"], c["n"]])
    a, b = ols(p3b, E), ols(p3b, E, S)
    out["p3b-parent-education-step1"] = (two_of(a["B"][0], 0.21, 0.09, a["p"][0]),
                                         [a["B"][0], a["R2"], a["se"][0], a["p"][0], a["beta"][0]])
    out["p3b-parent-education-step2"] = (two_of(b["B"][0], 0.27, 0.10, b["p"][0]),
                                         [b["B"][0], b["se"][0], b["p"][0], b["beta"][0], b["R2"]])
    out["p3b-subjective-ses-null"] = (absence([b["p"][1]], False),
                                      [b["B"][1], b["se"][1], b["p"][1], b["beta"][1], b["R2"] - a["R2"]])
    a, b = ols(mmn, E), ols(mmn, E, S)
    out["mmn-parent-education-null"] = (NOT if a["p"][0] < 0.05 else PART if b["p"][0] < 0.05 else REP,
                                        [a["B"][0], a["se"][0], a["p"][0], b["B"][0], b["se"][0], b["p"][0],
                                         corr(E, mmn)["r"]])
    out["mmn-subjective-ses-null"] = (absence([b["p"][1]], False),
                                      [b["B"][1], b["se"][1], b["p"][1], b["R2"] - a["R2"]])
    for name, pairs in (("subjective-ses-erp-zero-order-null", ((S, mmn), (S, p3b))),
                        ("age-gender-null", ((T.age, mmn), (T.gender, mmn), (T.age, p3b), (T.gender, p3b))),
                        ("participant-education-null", ((T.own_edu, mmn), (T.own_edu, p3b))),
                        ("ses-dprime-null", ((E, T.dprime), (S, T.dprime))),
                        ("p3b-dprime-null", ((p3b, T.dprime),))):
        cs = [corr(*x) for x in pairs]
        out[name] = (absence([c["p"] for c in cs], name != "p3b-dprime-null"),
                     [x for c in cs for x in (c["r"], c["p"])])
    c = corr(mmn, p3b)
    out["mmn-p3b-correlation"] = (three(c["r"], -0.26, 0.026, c["p"], -1), [c["r"], c["p"], c["n"]])
    out["robust-to-dprime-outlier"] = outlier(T, edu)
    return out


def outlier_effects(T, edu="parent_edu"):
    E, S, P, M, D = T[edu], T["ses"], T["p3b_diff"], T["mmn_diff"], T["dprime"]
    a, b = ols(P, E), ols(P, E, S)
    v = {"B parent education, Step 1": (a["B"][0], a["p"][0]), "B parent education, Step 2": (b["B"][0], b["p"][0]),
         "B subjective SES, Step 2": (b["B"][1], b["p"][1])}
    for n, x, y in (("r P3b, parent education", P, E), ("r P3b, subjective SES", P, S), ("r P3b, MMN", P, M),
                    ("r P3b, d'", P, D), ("r d', parent education", D, E), ("r d', subjective SES", D, S)):
        c = corr(x, y)
        v[n] = (c["r"], c["p"])
    return v


def outlier(T, edu="parent_edu"):
    """Outcome, then the lowest z of d', the number below -3.29, and whether the effects hold without the lowest."""
    V = T[T["p3b_diff"].notna()]
    z = (V.dprime - V.dprime.mean()) / V.dprime.std()
    n = int((z < -3.29).sum())
    U = T.copy()
    U.loc[z.idxmin(), ["p3b_diff", "dprime"]] = np.nan
    a, b = outlier_effects(T, edu), outlier_effects(U, edu)
    same = all((a[k][1] < 0.05) == (b[k][1] < 0.05)
               and (np.sign(a[k][0]) == np.sign(b[k][0]) or (k.startswith("r") and a[k][1] >= 0.05)) for k in a)
    return (REP if n == 1 and same else PART if same else NOT, [float(z.min()), n, float(same)])
