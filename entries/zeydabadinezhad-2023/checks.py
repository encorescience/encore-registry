"""Shared by the two robustness notebooks: the samples, the claims' expected AUC values, and the checks that
verification round 1 asked for. The pipeline itself is in egg.py. Choices made here, none of them the paper's:
- 30 trees in the forests inside the selectors where many selections are run (null and nested selection), for speed;
- the search space of the tuned forest (the paper gives none);
- 0.25 Hz either side of each line removed when the stimulation line is taken out (egg.preprocess)."""
import warnings
import zlib

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy import stats
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import StratifiedKFold, train_test_split

import egg

F = egg.FEATURES
LEFT_OUT = "59-21-10-Hz-2"                      # the second 10 Hz session of 59-21, as in the authors' notebooks
NAMED = {10: ["SmEn", "RMS", "MVN", "SVDEn", "Variance", "LL", "Mode", "DP", "Median", "Mean"],       # Fig 2
         30: ["PFD", "PrEn", "DF", "ApEn", "DP", "BP2", "MF", "Complexity", "LZ", "SmEn", "SpEn"]}      # Fig 4
SET_CLAIM = {10: "fig2-selected-set-10hz", 30: "fig4-selected-set-30hz"}
AUC_CLAIM = {10: "fig3-auc-selected-10hz", 30: "fig5-auc-selected-30hz"}
EXPECTED = {10: {"selected": .71, "other": .60, "all": .63, "random": .60, "shuffled": .49},            # claims file
            30: {"selected": .74, "other": .60, "all": .67, "random": .62, "shuffled": .50}}
AMPLITUDE = ["RMS", "LL", "Mean", "Variance", "Mode", "Median"]
ENTROPY_FREQUENCY = ["ApEn", "SmEn", "PrEn", "SVDEn", "SpEn", "MVN", "DF", "DP", "PMMP", "BP1", "BP2", "BP3", "CFP", "MF", "MPF"]


def seed_of(claim, k=0):
    return zlib.crc32(f"zeydabadinezhad-2023/{claim}".encode()) + k


def table():
    t = pd.concat([egg.label(t, s) for s, t in egg.feature_tables().items()], ignore_index=True)
    return t[(t.session != LEFT_OUT) & t.kept].reset_index(drop=True)


def by_scenario(t):
    return {f: (d[F].to_numpy(float), d.vns.to_numpy(), d.animal.to_numpy(), d.session.to_numpy())
            for f, d in ((f, t[(t.freq == f) & t.kept]) for f in (10, 30))}


def select_many(jobs):
    """jobs: {key: (X, y, seed, options)}. Returns {key: result of egg.select}."""
    out = Parallel(egg.N_JOBS, batch_size=1)(delayed(egg.select)(X, y, F, s, **kw) for X, y, s, kw in jobs.values())
    return dict(zip(jobs, out))


def score(f, data, own, other, k=0, n=30, **kw):
    X, y, a = data[f][:3]
    return egg.resampled(X, y, F, {"selected": own, "other": other, "all": F}, seed_of(AUC_CLAIM[f], k), n, animals=a, **kw)


def p_at(statistic, n):
    """p of a two-sample KS statistic if it had come from n values against n (asymptotic)."""
    return float(stats.kstwobign.sf(statistic * np.sqrt(n / 2)))


def judge(f, r):
    """Means, KS tests and what the criteria of the AUC claims say of one set of resamples."""
    m = {c: v.auc.mean() for c, v in r.items()}
    ok = {c: abs(m[c] - e) <= 0.1 * e + 1e-9 for c, e in EXPECTED[f].items() if c in m}
    ks = {c: stats.ks_2samp(r["selected"].auc, r[c].auc) for c in ("random", "shuffled")}
    tests = all(ks[c].pvalue < 0.05 and m["selected"] > m[c] for c in ks)
    word = lambda full, part: "reproduced" if full else "partial" if part else "not"
    return {**m, "KS random": ks["random"].statistic, "p": ks["random"].pvalue, "n": len(r["selected"]),
            "AUC claim": word(tests and ok["selected"] and ok["random"] and ok["shuffled"], tests),
            "improves": word(ok["selected"] and ok["all"] and m["selected"] > m["all"], m["selected"] > m["all"]),
            "other set lower": m["other"] < m["selected"]}


def show(rows):
    print(pd.DataFrame(rows).T.to_string(float_format=lambda v: f"{v:.3f}" if abs(v) >= .001 or v == 0 else f"{v:.0e}"))


def set_line(f, s):
    share = lambda group: f"{100 * np.mean([x in group for x in s]):.0f} %"
    return (f"{len(s)} features, {len(set(s) & set(NAMED[f]))} of the paper's {len(NAMED[f])}, {share(AMPLITUDE)} amplitude, "
            f"{share(ENTROPY_FREQUENCY)} entropy or frequency: {' '.join(s)}")


def _auc(X, y, cols, tr, te, seed):
    return roc_auc_score(y[te], egg.make_classifier("rf", seed).fit(X[tr][:, cols], y[tr]).predict_proba(X[te][:, cols])[:, 1])


def select_and_score(X, y, seed, shuffle, orders=5, trees=30):
    """The paper's scheme from start to end: select on all samples, then cross-validate on the same samples, against
    all features and as many random ones. With shuffle, the labels are permuted first, so that nothing can be found."""
    warnings.simplefilter("ignore")
    rng = np.random.default_rng(seed)
    y = rng.permutation(y) if shuffle else y
    s = [F.index(x) for x in egg.select(X, y, F, seed, trees=trees)["weights"]["set"]]
    out = {"selected": [], "all": [], "random": []}
    for _ in range(orders):
        o = rng.permutation(len(y)); sets = {"selected": s, "all": list(range(len(F))), "random": rng.choice(len(F), len(s), replace=False)}
        for tr, te in StratifiedKFold(5).split(X, y[o]):
            for c, cols in sets.items():
                out[c].append(_auc(X, y, cols, o[tr], o[te], int(rng.integers(2**31))))
    return {"size": len(s), **{c: np.mean(v) for c, v in out.items()}}


def nested_fold(X, y, other, seed, i, trees=30):
    """One training and test split: features selected on the training part alone, scored on the test part."""
    warnings.simplefilter("ignore")
    rng = np.random.default_rng([seed, i // 5]); o = rng.permutation(len(y))
    tr, te = list(StratifiedKFold(5).split(X, y[o]))[i % 5]; tr, te = o[tr], o[te]
    s = [F.index(x) for x in egg.select(X[tr], y[tr], F, seed + i, trees=trees)["weights"]["set"]]
    sets = {"selected in the fold": s, "other scenario's set": [F.index(x) for x in other], "all": list(range(len(F))),
            "random": rng.choice(len(F), len(s), replace=False)}
    return {"size": len(s), **{c: np.mean([_auc(X, y, v, tr, te, j) for j in range(3)]) for c, v in sets.items()}}


def training_set(X, y, seed):
    """Claims file O7a: the stratified 80 % that the Methods train on, and the 20 % left."""
    return train_test_split(np.arange(len(y)), test_size=0.2, stratify=y, random_state=seed)


def tuned_forest(X, y, features, seed, trials=24):
    """O8b with an assumed search space, searched at random (Optuna is a more efficient search of the same kind)."""
    rng = np.random.default_rng(seed); A = X[:, [F.index(x) for x in features]]; o = rng.permutation(len(y))
    space = [{"n_estimators": int(rng.choice([100, 200, 300])), "max_depth": [None, 2, 4, 6, 8, 12][rng.integers(6)],
              "min_samples_leaf": int(rng.integers(1, 9)), "max_features": ["sqrt", 0.2, 0.5, 1.0][rng.integers(4)]} for _ in range(trials)]
    folds = list(StratifiedKFold(5).split(A, y[o]))
    s = Parallel(egg.N_JOBS)(delayed(egg.cv_scores)(A[o], y[o], folds, p, seed % 2**31) for p in space)
    s = [v[:, 0].mean() for v in s]
    return space[int(np.argmax(s))], max(s), np.median(s)


def by_group(X, y, features, group, seed, n=30):
    """Out-of-fold scores of the forest trained on all sessions, AUC within the samples of each group."""
    A = X[:, [F.index(x) for x in features]]

    def one(i):
        rng = np.random.default_rng([seed, i]); o = rng.permutation(len(y)); p = np.zeros(len(y))
        for tr, te in StratifiedKFold(5).split(A, y[o]):
            p[o[te]] = egg.make_classifier("rf", int(rng.integers(2**31))).fit(A[o[tr]], y[o[tr]]).predict_proba(A[o[te]])[:, 1]
        return {g: roc_auc_score(y[group == g], p[group == g]) for g in np.unique(group)}
    return pd.DataFrame(Parallel(egg.N_JOBS)(delayed(one)(i) for i in range(n)))
