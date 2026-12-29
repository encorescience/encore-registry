"""Loading and measures for CRCNS ofc-2 (unversioned), the recordings of Kepecs et al. (2008).

The data set is one gzipped tar file. It is streamed once, member by member, and nothing is written to
disk. Where a parameter comes from is said beside it: "criterion" is the claims file
(claims/kepecs-2008.yaml), which cites the paper; "paper" is a passage taken from the paper by this
attempt (docs/protocol.md, Author, step 1.6); "assumption" and "standard choice" are what they say.

Units of the files, checked in the notebook: `TrialStart` is in seconds on the recording's clock, the
other event times are in seconds from `TrialStart`, and spike times (`TS`) are in units of 0.1 ms.
"""

import hashlib
import io
import tarfile
import zlib

import fsspec
import numpy as np
import pandas as pd
from scipy import stats
from scipy.io import loadmat

DATASET = "crcns:ofc-2/unversioned"
URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/ofc-2/live/"
PAPER = "kepecs-2008"
MIXTURES = np.array([0, 32, 44, 56, 68, 100])  # % A, criterion (Figure 1b); a 50/50 stimulus of one session is left out
MIXED = np.array([32, 44, 56, 68])
WINDOW = 0.4       # s after choice port entry, criterion RATE (Methods, Behavioural task; Figure 2a legend)
N_SHUFFLES = 200   # criterion PERM (Methods Summary)
ALPHA = 0.05       # criterion PERM
SEED_STEPS = (0, 1000, 2000, 3000, 4000)  # docs/protocol.md, "Say how much the seed matters"


def seed(claim, step=0):
    """The protocol's seed for a claim."""
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + step


# --- loading -------------------------------------------------------------------------------------

class _Hashed:
    """A file read from start to end, whose MD5 is computed on the way."""

    def __init__(self, f):
        self.f, self.md5 = f, hashlib.md5()

    def read(self, n=-1):
        block = self.f.read(n)
        self.md5.update(block)
        return block


def published_md5():
    with fsspec.open(URL + "checksums.md5").open() as f:
        return dict(line.split()[::-1] for line in f.read().decode().splitlines() if line.strip())


def load():
    """Every session: {name: {rat, trials (DataFrame of TrialEvents2), events (of TrialEvents),
    units {label: spike times in s}}}, and the MD5 of the archive as read.

    A unit's label follows the paper's names: Sc6_2.mat of N1/040709 is N1-040709-6.2."""
    sessions = {}
    f = _Hashed(fsspec.open(URL + "data.tar.gz", block_size=2**22, cache_type="readahead").open())
    with tarfile.open(fileobj=f, mode="r|gz") as tar:
        for member in tar:
            if not member.name.endswith(".mat"):
                continue
            _, rat, date, name = member.name.split("/")
            d = loadmat(io.BytesIO(tar.extractfile(member).read()), squeeze_me=True)
            s = sessions.setdefault(f"{rat}-{date}", {"rat": rat, "units": {}})
            if name.startswith("TrialEvents"):
                table = pd.DataFrame({k: np.asarray(v, float) for k, v in d.items() if not k.startswith("__")})
                s["trials" if name == "TrialEvents2.mat" else "events"] = table
            else:
                tetrode, cluster = name[2:-4].split("_")
                s["units"][f"{rat}-{date}-{tetrode}.{cluster}"] = np.atleast_1d(d["TS"]).astype(float) / 1e4
    while f.read(2**20):
        pass
    sessions = dict(sorted(sessions.items()))
    for s in sessions.values():
        s["units"] = dict(sorted(s["units"].items()))
    return sessions, f.md5.hexdigest()


# --- trials and rates ----------------------------------------------------------------------------

def delays(trials):
    """Time from choice port entry to the opening of the water valve on correct trials that have one."""
    d = (trials.WaterValveOn - trials.WaterPokeIn)[trials.Correct == 1]
    return d[d.notna()]


def first_reward(trials, how="shortest"):
    """The first possible time of reward of a session.

    shortest: the shortest delay over rewarded trials (criterion RATE), over delays above 0, as a valve
        that opens before the entry it follows is a wrong record.
    programmed: the 5th percentile of the delays above 0, less 0.05 s, rounded to 0.1 s: the start of the
        uniform distribution the delays were drawn from, which single early trials do not move. A variant.
    """
    d = delays(trials)
    d = d[d > 0]
    return d.min() if how == "shortest" else round(np.percentile(d, 5) - 0.05, 1)


def sides(trials):
    """The port chosen, 1 or 2 (ChoiceDir). For an error trial without one, the side its Error label implies."""
    implied = (3 - trials.OdorCategory).where(trials.Error == 1)
    return trials.ChoiceDir.fillna(implied).to_numpy()


def unsided(trials):
    """Trials marked Error for which the files give no choice side (ChoiceDir). In most of them the water valve
    of the rewarded side opened, so the label looks wrong (the notebook's finding on error labels)."""
    return (trials.Error == 1) & trials.ChoiceDir.isna()


def rewarded_errors(trials):
    """The `unsided` trials of a mixture with a correct side in which the valve of that side opened: rewarded
    correct choices by the valve, marked Error (the notebook's finding on error labels)."""
    return unsided(trials) & (trials.WaterValveID == trials.OdorCategory) & (trials.OdorRatio != 50)


def judged(trials, errors="filed"):
    """(correct, error, side chosen) of every trial, as arrays, under a treatment of the error labels.

    filed: as in the files. sided: error trials without a choice side (`unsided`) are neither correct nor
    error. relabelled: the `rewarded_errors` are correct choices of the rewarded side; the others stay as filed.
    """
    correct, error = (trials.Correct == 1).to_numpy(), (trials.Error == 1).to_numpy()
    side = sides(trials).copy()
    if errors == "sided":
        error = error & ~unsided(trials).to_numpy()
    if errors == "relabelled":
        m = rewarded_errors(trials).to_numpy()
        correct, error = correct | m, error & ~m
        side[m] = trials.OdorCategory.to_numpy()[m]
    return correct, error, side


def rates(session, pairs="one", leave="stay", window="shortest", length=WINDOW, errors="filed"):
    """RATE of every unit on every usable trial of a session: (trials table, units x trials rates, spike counts).

    Usable: marked Correct or Error, one of the six mixtures, a valve time (if any) after the entry.
    pairs: "one" keeps the first odour pair (OdorPairID 1), "all" both. Paper: one pair is described
        ("a binary mixture of two pure odorants", Methods, Behavioural task), and only with "one" does the number
        of units with more than 5 error trials for each of 32/68 and 68/32 come near the paper's 310.
    errors: "filed" takes the Error label as it is in the files, a choice (the count of 310 is met as well with
        "relabelled", and not with "sided"); "sided"
        leaves out the error trials without a choice side, and "relabelled" counts those that were rewarded as
        correct (`judged`), variants run for every claim on neurons. The first reward is taken as filed in all.
    leave: what is done when the rat leaves before the window ends (criterion RATE, OPEN):
        "stay" (a) spikes up to the exit over the time in the port; "full" (b) the full window; "drop" (c).
    window: "shortest" or "programmed" (first_reward), at most `length`; or "censored": `length` s in every
        session, cut on each trial at its own valve opening; or a number of seconds.
    Spikes during or after the valve opening never count (criterion; Methods Summary).
    """
    t = session["trials"]
    valve = t.WaterValveOn - t.WaterPokeIn
    stay = t.WaterPokeOut - t.WaterPokeIn
    if isinstance(window, str):
        w = length if window == "censored" else min(length, first_reward(t, window))
    else:
        w = window
    duration = np.minimum(w, valve.fillna(np.inf))
    if leave == "stay":
        duration = np.minimum(duration, stay)
    correct, error, side = judged(t, errors)
    ok = (correct | error) & t.OdorRatio.isin(MIXTURES) & ~(valve <= 0) & (duration > 0)
    if pairs == "one":
        ok &= t.OdorPairID == 1
    if leave == "drop":
        ok &= stay >= w
    index = np.flatnonzero(ok)
    start = (t.TrialStart + t.WaterPokeIn).to_numpy()[index]
    keep = np.isfinite(start)
    index, start = index[keep], start[keep]
    duration = duration.to_numpy()[index]
    counts = np.array([np.searchsorted(ts, start + duration) - np.searchsorted(ts, start)
                       for ts in session["units"].values()])
    table = pd.DataFrame({"trial": index, "mix": t.OdorRatio.to_numpy()[index].astype(int),
                          "correct": correct[index], "side": side[index],
                          "duration": duration})
    return table, counts / duration, counts


def rate_tables(sessions, **options):
    """`rates` for every session."""
    return {name: rates(s, **options) for name, s in sessions.items()}


# --- outcome preference --------------------------------------------------------------------------

def index_and_p(rate, group, rng=None, n_shuffles=N_SHUFFLES):
    """2 x (ROC area - 0.5) of `rate` (units x trials), positive when it is higher where `group` is True,
    equal rates counting one half (criterion OP), with its two-sided and one-sided permutation P
    (criterion PERM). Every unit has its own shuffles. NaN when a group is empty."""
    n1, n0 = int(group.sum()), int((~group).sum())
    k = len(rate)
    if n1 == 0 or n0 == 0:
        return np.full(k, np.nan), np.full(k, np.nan), np.full(k, np.nan)
    ranks = stats.rankdata(rate, axis=1)

    def area(rank_sum):
        return 2 * (rank_sum - n1 * (n1 + 1) / 2) / (n1 * n0) - 1

    observed = area(ranks[:, group].sum(1))
    if rng is None:
        return observed, None, None
    two, one = np.empty(k), np.empty(k)
    labels = np.tile(group.astype(float), (n_shuffles, 1))
    for i in range(k):
        shuffled = area(rng.permuted(labels, axis=1) @ ranks[i])
        two[i] = (np.abs(shuffled) >= abs(observed[i]) - 1e-12).mean()
        one[i] = (np.sign(observed[i]) * shuffled >= abs(observed[i]) - 1e-12).mean()
    return observed, two, one


def preference(tables, mixtures, rng, tail="two"):
    """OP and its P for every unit, over the trials of `mixtures`; NaN where a unit has no such trials or no
    correct or no error trials. Columns: unit, rat, session, op, p, errors (error trials used)."""
    rows = []
    for name, (t, rate, _) in tables.items():
        m = t.mix.isin(mixtures).to_numpy()
        correct = t.correct.to_numpy()[m]
        op, two, one = index_and_p(rate[:, m], correct, rng)
        p = two if tail == "two" else one
        rows += [(u, name.split("-")[0], name, a, b, int((~correct).sum()), int(m.sum()))
                 for u, a, b in zip(UNITS[name], op, p)]
    return pd.DataFrame(rows, columns=["unit", "rat", "session", "op", "p", "errors", "trials"]).set_index("unit")


def difficulty(tables, rng, tail="two"):
    """DI: the same index between correct trials of the pure odours (positive) and of the mixtures."""
    rows = []
    for name, (t, rate, _) in tables.items():
        m = t.correct.to_numpy()
        di, two, one = index_and_p(rate[:, m], ~t.mix.isin(MIXED).to_numpy()[m], rng)
        rows += list(zip(UNITS[name], di, two if tail == "two" else one))
    return pd.DataFrame(rows, columns=["unit", "di", "p"]).set_index("unit")


UNITS = {}  # session name -> unit labels, in the order of the rows of `rates`; filled by `name_units`


def name_units(sessions):
    UNITS.clear()
    UNITS.update({name: list(s["units"]) for name, s in sessions.items()})


def signs(op):
    """Units significantly negative, and significantly positive."""
    return op.index[(op.p < ALPHA) & (op.op < 0)], op.index[(op.p < ALPHA) & (op.op > 0)]


def one_unit(tables, unit):
    """Trials table, rates and spike counts of one unit."""
    name = unit.rsplit("-", 1)[0]
    t, rate, counts = tables[name]
    i = UNITS[name].index(unit)
    return t, rate[i], counts[i]


# --- population curves ---------------------------------------------------------------------------

def curves(tables, units, norm="max"):
    """Mean RATE by mixture and outcome of each unit, divided by its maximum over the conditions plotted
    (criterion NORM (a)) or by its mean over them (b). Correct at the six mixtures and error at the four
    mixed ones (criterion fig4g-population-pattern). Columns c0..c100, e32..e68; NaN without trials."""
    rows = {}
    for u in units:
        t, r, _ = one_unit(tables, u)
        mix, ok = t.mix.to_numpy(), t.correct.to_numpy()
        row = {f"c{m}": r[(mix == m) & ok].mean() if ((mix == m) & ok).any() else np.nan for m in MIXTURES}
        row |= {f"e{m}": r[(mix == m) & ~ok].mean() if ((mix == m) & ~ok).any() else np.nan for m in MIXED}
        rows[u] = row
    c = pd.DataFrame(rows).T
    scale = c.max(axis=1) if norm == "max" else c.mean(axis=1)
    return c.div(scale.where(scale > 0), axis=0)


def pattern(c, sign=1):
    """The three parts of the model's pattern on the mean curves (criterion fig4g-population-pattern; sign -1
    for the opposite pattern of positive units): sizes, each of which must be above 0."""
    m = sign * c.mean()
    near, easy = [44, 56], [32, 68]
    gap = {k: m[f"e{k}"] - m[f"c{k}"] for k in MIXED}
    return {"near minus pure, correct": m[["c44", "c56"]].mean() - m[["c0", "c100"]].mean(),
            "smallest error minus correct": min(gap.values()),
            "gap 32,68 minus gap 44,56": np.mean([gap[k] for k in easy]) - np.mean([gap[k] for k in near])}


def accuracy_by_rate(tables, units, bins=14):
    """Accuracy (%) in equal-width bins of each unit's RATE divided by its maximum (criterion
    fig4h-accuracy-by-rate): units x bins, NaN for empty bins."""
    out = []
    for u in units:
        t, r, _ = one_unit(tables, u)
        b = np.minimum((r / r.max() * bins).astype(int), bins - 1)
        ok = t.correct.to_numpy()
        out.append([100 * ok[b == k].mean() if (b == k).any() else np.nan for k in range(bins)])
    return np.array(out)


def split_accuracy(t, counts, median_over="all", ties="drop"):
    """Accuracy (%) by mixture on trials with low and with high spike counts (criterion
    suppfig2a-example-beyond-stimulus): trials with at least one spike, against the median count over all
    trials or within the mixture; trials at the median dropped, or counted low or high."""
    m = counts > 0
    mix, ok, n = t.mix.to_numpy()[m], t.correct.to_numpy()[m], counts[m]
    low, high = {}, {}
    for k in MIXTURES:
        here = mix == k
        reference = np.median(n) if median_over == "all" and len(n) else (np.median(n[here]) if here.any() else np.nan)
        below = here & ((n <= reference) if ties == "low" else (n < reference))
        above = here & ((n >= reference) if ties == "high" else (n > reference))
        low[k] = 100 * ok[below].mean() if below.any() else np.nan
        high[k] = 100 * ok[above].mean() if above.any() else np.nan
    return pd.DataFrame({"low": low, "high": high})


# --- regression on outcome history (Methods, Multiple linear regression analysis) ----------------

LAGS = 4
TERMS = ["S", "C"] + [f"{side}{k}" for k in range(LAGS) for side in "LR"]


def design(session, table, outcome="rewarded", stimulus="distance", past="choice", received="correct",
           errors="filed"):
    """Design matrix (trials x terms, without the constant) for the trials of `table`, and which rows have
    three past trials. Outcome terms carry a minus sign (criterion suppfig5a-example-history).

    outcome: (a) "rewarded" 1 for a rewarded trial on that side, else 0; (b) "signed" 1 or -1 on the chosen side.
    stimulus: (i) "distance" of the mixture from 50% A; (ii) "accuracy" for the stimulus.
    past: lags count trials with a "choice", or "all" trials (without a choice the outcome is 0).
    received: "correct", a correct choice counts as rewarded; or "water", only when the valve opened, which
        differs where the data set withholds water on correct trials. A variant for the lagged terms.
    errors: the treatment of the error labels (`judged`), for the lagged terms too: with "sided" an error trial
        without a side is no past outcome, with "relabelled" a rewarded one is a past reward.
    """
    t = session["trials"]
    correct, error, side = judged(t, errors)
    chosen = np.isfinite(side) & (correct | error)
    good = correct | ((t.OdorRatio == 50) & (t.ChoiceRewarded == 1)).to_numpy()  # 50/50: rewarded or not
    water = good & t.WaterValveOn.notna().to_numpy()
    order = np.flatnonzero(chosen) if past == "choice" else np.arange(len(t))
    position = {trial: i for i, trial in enumerate(order)}

    def terms(trial, lag):
        win = good[trial] if lag == 0 or received == "correct" else water[trial]
        value = (1.0 if win else (0.0 if outcome == "rewarded" else -1.0)) if chosen[trial] else 0.0
        return (-value, 0.0) if side[trial] == 1 else (0.0, -value)

    if stimulus == "distance":
        s = np.abs(table.mix.to_numpy() - 50.0) / 50
    else:
        s = table.mix.map(table.groupby("mix").correct.mean()).to_numpy()
    rows, ok = [], []
    for trial in table.trial:
        i = position[trial]
        ok.append(i >= LAGS - 1)
        rows.append(sum((terms(order[i - k], k) for k in range(LAGS)), ()) if i >= LAGS - 1 else (0.0,) * (2 * LAGS))
    x = np.column_stack([s, table.side.to_numpy() - 1.5, np.array(rows)])
    return x, np.array(ok)


def _outside(z, *others):
    """What is left of each matrix after projection on the columns of z (by SVD, as the Methods fit)."""
    u, d, _ = np.linalg.svd(z, full_matrices=False)
    q = u[:, d > d[0] * 1e-10]
    return [o - q @ (q.T @ o) for o in others]


def coefficients(x, y, rng, n_shuffles=1000):
    """Least-squares coefficients of the terms and two-sided permutation P, each from shuffling the trial order
    of its own column 1,000 times and refitting (criterion). A column with no variation of its own gets 0 and 1."""
    n = len(y)
    b, p = np.zeros(x.shape[1]), np.ones(x.shape[1])
    for j in range(x.shape[1]):
        z = np.column_stack([np.delete(x, j, axis=1), np.ones(n)])
        shuffled = rng.permuted(np.tile(x[:, j], (n_shuffles, 1)), axis=1).T
        xr, yr, sr = _outside(z, x[:, j], y, shuffled)
        if (xr @ xr) < 1e-9 * n:
            continue
        b[j] = xr @ yr / (xr @ xr)
        null = (yr @ sr) / np.maximum((sr**2).sum(0), 1e-12)
        p[j] = (np.abs(null) >= abs(b[j]) - 1e-12).mean()
    return b, p


def t_test(x, y):
    """Two-sided P of each coefficient by the usual t-test of least squares, which allows for the correlation
    between terms. Not the paper's test: a reference for `coefficients`."""
    z = np.column_stack([x, np.ones(len(y))])
    keep = np.ptp(z, axis=0) > 0
    keep[-1] = True
    z = z[:, keep]
    inverse = np.linalg.pinv(z.T @ z)
    b = inverse @ z.T @ y
    df = len(y) - np.linalg.matrix_rank(z)
    se = np.sqrt(((y - z @ b) ** 2).sum() / df * np.diag(inverse))
    p = np.ones(x.shape[1] + 1)
    p[keep] = 2 * stats.t.sf(np.abs(b) / np.maximum(se, 1e-12), df)
    return p[:-1]


def history_gain(x, y, rng, error="squared", how="shuffle", n_shuffles=1000):
    """The full model against the one without the outcomes at lags 1 to 3 (criterion
    history-model-comparison): (reduction of the mean prediction error, % of the reduced model's, P).

    how: (1) "shuffle": the past outcomes' rows are shuffled together, 1,000 times, and the full model
        refitted; P is the share of shuffles with an error as low. (2) "swap": the two models' errors are
        swapped at random within trials; P is the share with a mean difference as large."""
    past = [TERMS.index(f"{side}{k}") for k in (1, 2, 3) for side in "LR"]
    z = np.column_stack([np.delete(x, past, axis=1), np.ones(len(y))])
    measure = np.square if error == "squared" else np.abs
    yr, block = _outside(z, y, x[:, past])
    reduced = measure(yr)
    full = measure(yr - block @ np.linalg.lstsq(block, yr, rcond=1e-10)[0])
    gain = 100 * (reduced.mean() - full.mean()) / reduced.mean() if reduced.mean() > 0 else 0.0
    if how == "swap":
        d = reduced - full
        flips = rng.integers(0, 2, (n_shuffles, len(d))) * 2 - 1
        return gain, ((flips @ d) >= d.sum() - 1e-12).mean()
    u, s, _ = np.linalg.svd(z, full_matrices=False)
    q = u[:, s > s[0] * 1e-10]
    order = rng.permuted(np.tile(np.arange(len(y)), (n_shuffles, 1)), axis=1)
    b = x[:, past][order]                                       # shuffles x trials x 6
    b = b - q @ (q.T @ b)
    turned = b.transpose(0, 2, 1)                               # shuffles x 6 x trials
    gram = turned @ b + 1e-9 * np.eye(len(past))
    w = np.linalg.solve(gram, (turned @ yr)[..., None])
    null = measure(yr - (b @ w)[..., 0]).mean(1)
    return gain, (null <= full.mean() + 1e-12).mean()


# --- the decision models -------------------------------------------------------------------------

def confidence_model(mixtures, sd_stimulus, sd_boundary, rng, n=200_000):
    """The model of the Methods (Confidence model): s = ln(A/B) + noise, b = noise, d = |s - b|. Returns the
    mixture, whether A was chosen, whether that was correct (either choice at 50% A at random) and d."""
    mix = np.repeat(np.asarray(mixtures, float), n)
    s = np.log(mix / (100 - mix)) + sd_stimulus * rng.standard_normal(len(mix))
    b = sd_boundary * rng.standard_normal(len(mix))
    a = s >= b
    correct = np.where(mix == 50, rng.random(len(mix)) < 0.5, a == (mix > 50))
    return mix, a, correct, np.abs(s - b)


def race_model(rng, n=100_000, threshold=100.0, limit=0.2, batch=5_000):
    """The race of the Supplementary Information: mean ~ U(-0.2, 0.2), s.d. 1, steps of 1; positive samples
    add to the evidence for, the size of negative ones to the evidence against, until one sum reaches the
    threshold, where it is set to the threshold ("at decision time ... = theta"). Returns the mean, whether "+"
    won, and the distance between the sums over the threshold."""
    out = []
    for _ in range(n // batch):
        mean = rng.uniform(-limit, limit, batch)
        up, down = np.zeros(batch), np.zeros(batch)
        live = np.ones(batch, bool)
        while live.any():
            x = mean[live] + rng.standard_normal(live.sum())
            up[live] += np.maximum(x, 0)
            down[live] += np.maximum(-x, 0)
            live = (up < threshold) & (down < threshold)
        plus = up >= threshold
        out.append((mean, plus, np.abs(np.minimum(up, threshold) - np.minimum(down, threshold)) / threshold))
    return tuple(np.concatenate(v) for v in zip(*out))


# --- one unit's regressions, for a process pool ----------------------------------------------------

def fit_unit(job):
    """(session, table, rate, design options, generator, tests) -> dict with the results of the tests asked:
    "coef" (coefficients, P), "t" (P of the t-test) and any of ("squared"|"absolute", "shuffle"|"swap") pairs
    (gain %, P).

    The option `null` makes data without an effect, to see how often a test is significant by chance: "rates"
    shuffles the rates over trials, so that no term has an effect; "past" shuffles the rows of the lagged
    outcomes together, so that only they have none."""
    session, table, rate, options, rng, tests = job
    options = dict(options)
    null = options.pop("null", None)
    x, ok = design(session, table, **options)
    x, y = x[ok], rate[ok]
    if null == "rates":
        y = rng.permutation(y)
    if null == "past":
        x = np.column_stack([x[:, :4], x[rng.permutation(len(x)), 4:]])  # S, C, L0, R0 | L1 ... R3
    out = {"n": len(y)}
    for test in tests:
        out[test] = (coefficients(x, y, rng) if test == "coef" else t_test(x, y) if test == "t"
                     else history_gain(x, y, rng, *test))
    return out


# --- repeated units --------------------------------------------------------------------------------

def shared_spikes(session, within=1.5e-4):
    """For each pair of units of a session, the fraction of the smaller train's spikes that lie within 0.15 ms
    (one step of the files' 0.1 ms clock) of a spike of the larger: (smaller, larger, fraction, sizes)."""
    units, rows = session["units"], []
    names = list(units)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            small, large = sorted((a, b), key=lambda u: len(units[u]))
            x, y = units[small], units[large]
            j = np.clip(np.searchsorted(y, x), 1, len(y) - 1)
            near = np.minimum(np.abs(y[j] - x), np.abs(y[j - 1] - x)) < within
            rows.append((small, large, near.mean(), len(x), len(y)))
    return pd.DataFrame(rows, columns=["smaller", "larger", "shared", "spikes smaller", "spikes larger"])
