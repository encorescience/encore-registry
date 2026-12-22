"""Load the figure source data of Zhao et al. (2024) (Dryad sxksn039m) and run the paper's statistics on them.

The dataset holds one MATLAB file per figure panel, with the values the panel shows. The raw LFP, the accelerometer
and the video tracking are not in it, apart from a 3 h extract of the two movement signals. Every function here takes
those per-session (or per-epoch) values as they are deposited.

Where each choice comes from:
- Test names: Results, figure legends and "Statistical analyses reproducibility" of the paper, as cited in the
  criteria of claims/zhao-2024.yaml.
- Post hoc tests: the paper names none. Tukey's test is the standard choice the criteria state (the default of
  Matlab's multcompare). For the repeated-measures ANOVA it is applied as Matlab does for a repeated-measures model,
  to paired differences with their own standard error.
- Circular Median test: a port of circ_cmtest.m and circ_median.m of CircStat, the toolbox the Methods name
  (github.com/circstat/circstat-matlab, commit 302acc161d33bdb5c432243b946b178d88c361b8).
- Behaviour codes 1 to 7: not described in the dataset's README. The order is that of `mean_Gamma` in the README
  entry for Fig5B, and it is checked in the notebook against `mean_Gamma` and `epo_n`.
- HMM step: 10 video frames, read off the epoch edges of Fig3A and Fig1G (checked in the notebook), at the 2 frames
  per second of the Methods.
- Trial HMM fit (hmm_fit, viterbi): three states, four symbols, maximum likelihood and the Viterbi sequence (Methods,
  Hidden Markov model). Baum-Welch with 20 random starts is a standard choice. It decides no outcome.
"""
import hashlib
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats
from scipy.io import loadmat

DATASET = "sxksn039m"
VERSION = "281305"
# Dryad needs a token to download, so the registry stages the pinned version's files here (docs/archives/dryad.md).
FOLDER = Path("/tmp") / "dryad" / DATASET / VERSION

FPS = 2                      # Methods, DeepLabCut tracking: video downsampled to 2 fps
STEP_FRAMES = 10             # read off the epoch edges in Fig3A.mat and Fig1D1E1G.mat
STEP_S = STEP_FRAMES / FPS

SYMBOLS = ["Lo/Lo", "Hi/Hi", "Lo/Hi", "Hi/Lo"]        # README, Fig2A2B; ACL first
STATES = ["sleep", "DMN", "exploration"]
AREAS = ["V1", "MD", "AC", "VP"]                      # order of the cells in Fig4C, Fig4E and Fig6C
GC_DIRECTIONS = ["MD>AC", "MD>VP", "AC>MD", "AC>VP", "VP>MD", "VP>AC"]            # README, Fig4G
C1_README = ["MD>V1", "AC>V1", "VP>V1", "V1>MD", "AC>MD", "VP>MD",
             "V1>AC", "MD>AC", "VP>AC", "V1>VP", "MD>VP", "AC>VP"]                # README, Fig4F
BEHAVIOURS = {1: "sleep", 2: "quiet awake", 3: "eating/drinking", 4: "grooming", 5: "nest box",
              6: "locomotion", 7: "exploring"}
FIG4_ANIMALS = ["1795"] * 6 + ["2172"] * 5 + ["1777"] * 4       # README, Fig4B: three cells, 1795, 2172, 1777
FIG2_ANIMALS = ["1777"] * 4 + ["1795"] * 6 + ["2172"] * 5       # README, Fig2A2B and Fig3F


def files():
    """Name, size and SHA-256 of every file of the version."""
    return pd.DataFrame([{"file": p.name, "bytes": p.stat().st_size,
                          "sha256": hashlib.sha256(p.read_bytes()).hexdigest()} for p in sorted(FOLDER.iterdir())])


def mat(name):
    """The variables of one file, e.g. mat("Fig4B")."""
    return {k: v for k, v in loadmat(FOLDER / f"{name}.mat").items() if not k.startswith("__")}


def flat(cells):
    """The values of a cell array's cells one after another, empty cells skipped (V1 has no data for 1795)."""
    return np.concatenate([np.asarray(c, float).ravel() for c in np.asarray(cells).ravel() if c.size])


def hmm_parameters():
    """Transition (15, 3, 3) and output (15, 3, 4) probabilities per session, in the order of FIG2_ANIMALS."""
    m = mat("Fig2A2B")
    # The cells are (animal, target), the reverse of the README's order, as their lengths 4, 6, 5 show.
    tr = np.stack([np.stack([flat(m[f"Tr_From_state{i}"][:, j]) for j in range(3)], 1) for i in (1, 2, 3)], 1)
    out = np.stack([np.stack([flat(m[f"Output_state{i}"][:, j]) for j in range(4)], 1) for i in (1, 2, 3)], 1)
    return tr, out


def time_in_state():
    """Percent of time per session and state, (15, 3), in the order of FIG2_ANIMALS."""
    cells = mat("Fig3F")["Timespent"]
    return np.stack([flat(cells[:, j]) for j in range(3)], 1)


def centroids():
    """Coupling vectors of Fig. 7c to e as complex numbers, (15 sessions, 3 areas MD/AC/VP, 3 states)."""
    m = mat("Fig7CE")
    def grid(name):
        return np.array([[complex(*c.ravel()) for c in row] for row in m[name]]).T
    return np.stack([grid(f"xycentroid{s}") for s in ("SLP", "DMN", "EXP")], 2)


# --- tests --------------------------------------------------------------------

def tukey(groups, names):
    """One-way ANOVA with Tukey's test for every pair."""
    f, p = stats.f_oneway(*groups)
    h = stats.tukey_hsd(*groups)
    pairs = pd.DataFrame([{"pair": f"{names[i]} - {names[j]}", "difference": np.mean(groups[i]) - np.mean(groups[j]),
                           "p": h.pvalue[i, j]} for i in range(len(groups)) for j in range(i + 1, len(groups))])
    return f, p, pairs


def kruskal_multcompare(groups, names):
    """Kruskal-Wallis test with Tukey-Kramer comparisons of mean ranks, as Matlab's multcompare on kruskalwallis."""
    h, p = stats.kruskal(*groups)
    ranks = stats.rankdata(np.concatenate(groups))
    n = np.array([len(g) for g in groups])
    parts = np.split(ranks, np.cumsum(n)[:-1])
    var = ranks.var(ddof=1)          # N(N+1)/12, less the correction for ties
    rows = []
    for i in range(len(groups)):
        for j in range(i + 1, len(groups)):
            d = parts[i].mean() - parts[j].mean()
            q = abs(d) / np.sqrt(var * (1 / n[i] + 1 / n[j])) * np.sqrt(2)
            rows.append({"pair": f"{names[i]} - {names[j]}", "rank difference": d,
                         "p": stats.studentized_range.sf(q, len(groups), np.inf)})
    return h, p, pd.DataFrame(rows)


def rm_anova(y):
    """Two-way repeated-measures ANOVA of y (subject, area, state): F, uncorrected p, Greenhouse-Geisser p."""
    n, a, b = y.shape
    def centred(k):                  # orthonormal contrasts
        q, _ = np.linalg.qr(np.column_stack([np.ones(k), np.eye(k)[:, :-1]]))
        return q[:, 1:]
    one = lambda k: np.ones((k, 1)) / np.sqrt(k)
    rows = []
    for name, ca, cb in (("area", centred(a), one(b)), ("state", one(a), centred(b)),
                         ("area x state", centred(a), centred(b))):
        z = y.reshape(n, -1) @ np.kron(ca, cb)
        k, mean = z.shape[1], z.mean(0)
        s = np.cov(z.T).reshape(k, k)
        f = n * (mean ** 2).sum() / np.trace(s)
        eps = np.trace(s) ** 2 / (k * (s ** 2).sum())
        rows.append({"effect": name, "F": f, "df": f"{k}, {k * (n - 1)}", "p": stats.f.sf(f, k, k * (n - 1)),
                     "p (GG)": stats.f.sf(f, k * eps, k * (n - 1) * eps)})
    return pd.DataFrame(rows).set_index("effect")


def rm_tukey(x, names):
    """Tukey comparisons of the columns of x (subject, level), each on its paired differences."""
    n, k = x.shape
    rows = []
    for i in range(k):
        for j in range(i + 1, k):
            d = x[:, i] - x[:, j]
            t = d.mean() / (d.std(ddof=1) / np.sqrt(n))
            rows.append({"pair": f"{names[i]} - {names[j]}", "difference": d.mean(),
                         "p": stats.studentized_range.sf(abs(t) * np.sqrt(2), k, n - 1)})
    return pd.DataFrame(rows)


def bimodality(x):
    """Warren-Sarle coefficient (skewness^2 + 1) / kurtosis, without and with the small-sample correction."""
    x, n = np.asarray(x, float), len(x)
    plain = (stats.skew(x) ** 2 + 1) / stats.kurtosis(x, fisher=False)
    corrected = (stats.skew(x, bias=False) ** 2 + 1) / (
        stats.kurtosis(x, bias=False) + 3 * (n - 1) ** 2 / ((n - 2) * (n - 3)))
    return plain, corrected


def wrap(a):
    return np.angle(np.exp(1j * np.asarray(a)))


def circ_mean(a):
    return np.angle(np.exp(1j * np.asarray(a)).sum())


def circ_median(a):
    """circ_median.m of CircStat."""
    b = np.mod(np.asarray(a, float), 2 * np.pi)
    d = wrap(b[:, None] - b[None, :])
    dm = np.abs((d >= 0).sum(0) - (d <= 0).sum(0))
    idx = [int(np.argmin(dm))] if len(b) % 2 else np.flatnonzero(dm == dm.min())[:2]
    med = circ_mean(b[idx])
    if abs(wrap(circ_mean(b) - med)) > abs(wrap(circ_mean(b) - med - np.pi)):
        med = med + np.pi
    return float(wrap(med))


def circ_cmtest(*groups):
    """circ_cmtest.m of CircStat: the p-value of the test for equal circular medians."""
    med = circ_median(np.concatenate(groups))
    n = np.array([len(g) for g in groups])
    m = np.array([(wrap(np.asarray(g) - med) < 0).sum() for g in groups])
    total, below = n.sum(), m.sum()
    stat = total ** 2 / (below * (total - below)) * (m ** 2 / n).sum() - total * below / (total - below)
    return float(stats.chi2.sf(stat, len(groups) - 1))


def fisher_and_paired(a, b):
    """Two variants of circ_cmtest for two areas, on the same counts of angles before the common median: Fisher's exact
    test, and an exact test paired by session (binomial on the sessions where only one area is before the median)."""
    med = circ_median(np.concatenate([a, b]))
    u, v = wrap(a - med) < 0, wrap(b - med) < 0
    table = np.array([[u.sum(), (~u).sum()], [v.sum(), (~v).sum()]])
    only_a, only_b = int((u & ~v).sum()), int((~u & v).sum())
    return {"counts": table.tolist(), "Pearson chi2": stats.chi2_contingency(table, correction=False).pvalue,
            "Fisher": stats.fisher_exact(table).pvalue,
            "paired exact": stats.binomtest(only_a, only_a + only_b).pvalue if only_a + only_b else 1.0}


def hmm_fit(symbols, rng, starts=20, iterations=300):
    """Three-state HMM by Baum-Welch, best of several random starts: log likelihood, transition, output, initial
    probabilities, and the number of starts within 0.01 of the best. States are ordered as in the paper."""
    n = len(symbols)
    a = 0.7 * np.eye(3) + 0.3 * rng.dirichlet(np.ones(3), (starts, 3))
    b, first = rng.dirichlet(np.ones(4), (starts, 3)), np.full((starts, 3), 1 / 3)
    last = np.full(starts, -np.inf)
    for _ in range(iterations):
        e = b[:, :, symbols].transpose(2, 0, 1)
        alpha, scale, gamma = np.empty((n, starts, 3)), np.empty((n, starts)), np.empty((n, starts, 3))
        for t in range(n):
            x = (np.einsum("si,sij->sj", alpha[t - 1], a) if t else first) * e[t]
            scale[t] = x.sum(1)
            alpha[t] = x / scale[t][:, None]
        beta, moves, gamma[-1] = np.ones((starts, 3)), np.zeros((starts, 3, 3)), alpha[-1]
        for t in range(n - 2, -1, -1):
            w = e[t + 1] * beta / scale[t + 1][:, None]
            moves += alpha[t][:, :, None] * a * w[:, None, :]
            beta = np.einsum("sij,sj->si", a, w)
            gamma[t] = alpha[t] * beta
        a, first = moves / moves.sum(2, keepdims=True), gamma[0] / gamma[0].sum(1, keepdims=True)
        b = np.stack([gamma[symbols == k].sum(0) for k in range(4)], 2) + 1e-12
        b /= b.sum(2, keepdims=True)
        loglik = np.log(scale).sum(0)
        if np.abs(loglik - last).max() < 1e-4:
            break
        last = loglik
    k = loglik.argmax()
    one = int(b[k][:, 0].argmax())                                         # state 1 emits Lo/Lo (Results, Fig. 2b)
    two = max((i for i in range(3) if i != one), key=lambda i: b[k][i, 3])  # state 2 emits Hi/Lo
    order = [one, two, 3 - one - two]
    return loglik[k], a[k][np.ix_(order, order)], b[k][order], first[k][order], int((loglik > loglik[k] - 0.01).sum())


def viterbi(symbols, a, b, first):
    """The most probable state sequence (1 to 3)."""
    with np.errstate(divide="ignore"):
        la, lb, d = np.log(a), np.log(b), np.log(first)
    d = d + lb[:, symbols[0]]
    back = np.zeros((len(symbols), 3), int)
    for t in range(1, len(symbols)):
        z = d[:, None] + la
        back[t], d = z.argmax(0), z.max(0) + lb[:, symbols[t]]
    path = [int(d.argmax())]
    for t in range(len(symbols) - 1, 0, -1):
        path.append(int(back[t, path[-1]]))
    return np.array(path[::-1]) + 1


def listed():
    """SHA-256 of every file as Dryad's public file list gives it for the pinned version."""
    import json
    from urllib.request import urlopen
    found, page = {}, 1
    while True:
        with urlopen(f"https://datadryad.org/api/v2/versions/{VERSION}/files?page={page}", timeout=60) as r:
            d = json.load(r)
        found |= {f["path"]: f["digest"] for f in d["_embedded"]["stash:files"]}
        if "next" not in d["_links"]:
            return found
        page += 1


def example_frames():
    """HMM state (1 to 3) and behaviour code of every video frame of the example session of Fig. 3a."""
    m = mat("Fig3A")
    ann = m["sort_ann"].astype(int)
    n = ann[:, 1].max()
    state, code = np.zeros(n, int), np.full(n, -1)
    for first, last, c in ann:
        code[first - 1:last] = c
    for k in range(3):
        for first, last in zip(m["on"].ravel()[k].ravel().astype(int), m["off"].ravel()[k].ravel().astype(int)):
            state[first - 1:last] = k + 1
    return state, code


def power(file, area, state, band):
    """Per-session band power in dB, e.g. power("Fig4B", "VP", "DMN", "G"), in the order of FIG4_ANIMALS."""
    return flat(mat(file)[f"{area}_{state}{band}"])
