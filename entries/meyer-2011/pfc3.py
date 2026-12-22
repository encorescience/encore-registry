"""Loading and measures for the prefrontal recordings of CRCNS pfc-3.

Meyer, Qi, Stanford & Constantinidis (2011), J Neurosci 31:6266-6276,
doi:10.1523/jneurosci.6798-10.2011. Data set crcns:pfc-3/unversioned, doi:10.6080/K0ZW1HVD.

`data.tar.gz` holds one MATLAB file per neuron and stimulus set, with spike times per trial.
`SummaryDatabase.xlsx` gives the area (dorsal, ventral) and training stage of the neurons it lists,
and in its sheet TaskResponses two lists of neuron numbers, CUE and DELAY. Both are streamed and
nothing is written to disk.

Where each parameter comes from
- Windows: 1 s of fixation before the first stimulus, 0.5 s stimulus, 1.5 s delay (paper, Methods,
  "Stimulus presentation in pretraining phase" and "Data analysis").
- Responsive: paired t test against fixation, p < 0.05, increases (Methods, "Data analysis";
  Results, "Visual responses", paragraph 1). Readings resp-any, resp-pooled, resp-best: claims file.
- Selective: one-way ANOVA over nine locations or eight shapes, p < 0.05; SI = (Max - Min)/(Max +
  Min) of the mean rates per stimulus (Methods, "Data analysis").
- Correct trials only (Methods, "Only trials that resulted in correct behavioral responses to the
  task are presented in this paper"). ASSUMPTION: every trial in the files is a correct one, since no
  field gives the outcome of a trial.
- stable-cut: ANOVA of the fixation rate over successive blocks, p < 0.05, then the longest run of
  blocks without an effect (claims file, opening comment). The size of a block is not in the paper.
  ASSUMPTION: a block is as many successive correct trials as the set has stimuli, about one
  presentation of each; blocks of twice that size are the variant "cut2".
- A neuron recorded with two sets of one kind: the first set is used (standard choice; about 90
  neurons of 2446). `Data(keep="last")` uses the last one instead. Extra shapes of the sets FEATURE10 and FEATURE20 are left out ("eight shapes").
"""
import io
import itertools
import tarfile
import urllib.request
from multiprocessing import Pool

import numpy as np
import pandas as pd
import scipy.io as sio
from scipy import special, stats

BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pfc-3/live/"
ALPHA = 0.05
SHAPES = {1: "circle", 2: "diamond", 3: "H", 4: "number sign", 5: "plus", 6: "square",
          7: "triangle", 8: "inverted Y"}  # data description, "Feature task"
EPOCHS = {"c": 0.5, "d": 1.5, "e": 1.5}  # first stimulus, first delay, second delay (s)


# ---------------------------------------------------------------- loading

def fetch(name):
    return urllib.request.urlopen(BASE + name).read()


def load_summary():
    """The neurons listed in SummaryDatabase.xlsx, one row per listed file, and the two lists."""
    book = pd.read_excel(io.BytesIO(fetch("SummaryDatabase.xlsx")), sheet_name=None)
    rows = pd.concat([v.assign(sheet=k) for k, v in book.items() if "Set" in k], ignore_index=True)
    rows["task"] = rows.Task.str.strip()
    rows["area"] = rows.Area.str.strip()
    rows["key"] = rows.Filename.str.strip().str.upper() + "_" + rows.Neuron.astype(str)
    rows["monkey"] = rows.key.str[:3]
    rows["session"] = rows.key.str[:6]
    rows["neuron"] = rows.session + "_" + rows.Neuron.astype(str)
    rows["stage"] = rows.sheet.str.split("_").str[0].map({"Pre": "pre", "SPtrain": "spatial", "Post": "all"})
    rows["kind"] = np.where(rows.task.str.startswith("SPATIAL"), "sp", "fe")
    # The digit after FEATURE is the location of the set; sets 10 and 20 are at the fovea (9).
    loc = rows.task.str.extract(r"FEATURE(\d+)")[0].astype(float)
    rows["loc"] = loc.where(loc < 10, 9).where(loc.notna())
    lists = {c: set(book["TaskResponses"][c].dropna().astype(int)) for c in ("CUE", "DELAY")}
    return rows, lists


def add_feature_files(rows, trials):
    """Add the feature sets of the neurons listed after spatial training, which the sheets leave out.

    They are the files of the same session and neuron number with eight stimuli. Their location is unknown.
    """
    known = rows[rows.stage == "spatial"].drop_duplicates("neuron").set_index("neuron")
    keys = pd.Series(trials.key.cat.categories)
    k = pd.DataFrame(dict(key=keys, neuron=keys.str[:6] + "_" + keys.str.split("_").str[2], digit=keys.str[7]))
    k = k[k.neuron.isin(known.index) & (k.digit == "2")]
    extra = known.loc[k.neuron].reset_index().assign(key=k.key.to_numpy(), kind="fe", task="not listed", loc=np.nan)
    return pd.concat([rows, extra], ignore_index=True)


def _parse(item):
    """One MATLAB file: per trial, times and spike counts in the epochs."""
    name, blob = item
    mat = sio.loadmat(io.BytesIO(blob), squeeze_me=True, struct_as_record=False)
    out = dict(file=name, key=name[:-4].upper(), rows=None, note="")
    data = mat.get("MatData")
    if "err_log" in mat:
        out["note"] = "; ".join(str(getattr(e, "err", e)) for e in np.atleast_1d(mat["err_log"]))
    if not hasattr(data, "_fieldnames"):
        return out
    rows = []
    for c, block in enumerate(np.atleast_1d(data.__dict__["class"]), 1):
        for tr in np.atleast_1d(block.ntr):
            if not hasattr(tr, "_fieldnames"):
                continue
            ts = np.atleast_1d(np.asarray(tr.TS, float)).ravel()
            get = lambda f: float(getattr(tr, f)) if np.size(getattr(tr, f, [])) == 1 else np.nan
            cue, sample = get("Cue_onT"), get("Sample_onT")
            n = lambda a, b: int(np.count_nonzero((ts >= a) & (ts < b)))
            rows.append((c, get("trialnum"), cue, sample, get("Target_onT"), get("Reward_onT"), get("IsMatch"),
                         get("fix"), get("cuerate"), get("cuedelay"), len(ts), float((np.diff(ts) < 0).any()),
                         n(cue - 1, cue), n(cue, cue + 0.5), n(cue + 0.5, cue + 2.0), n(sample + 0.5, sample + 2.0),
                         hash(ts.tobytes()) & 0xFFFFFFFFFFFF if len(ts) >= 3 else np.nan))
    if rows:
        out["rows"] = np.array(rows, float)
    return out


COLUMNS = ["cl", "trialnum", "cue", "sample", "target", "reward", "match", "fix_file", "cue_file", "delay_file",
           "spikes", "unsorted", "n_f", "n_c", "n_d", "n_e", "hash"]


def _members():
    with urllib.request.urlopen(BASE + "data.tar.gz") as r, tarfile.open(fileobj=r, mode="r|gz") as tar:
        for m in tar:
            if m.isfile():
                yield m.name.split("/")[-1], tar.extractfile(m).read()


def load_trials(processes=4):
    """All trials of all files (about 40 s), and the files without trials with the text they hold."""
    keys, arrays, empty = [], [], {}
    with Pool(processes, initializer=_quiet) as pool:
        for o in pool.imap(_parse, _members(), chunksize=20):
            if o["rows"] is None:
                empty[o["file"]] = o["note"]
            else:
                keys.append(o["key"])
                arrays.append(o["rows"])
    t = pd.DataFrame(np.vstack(arrays), columns=COLUMNS)
    t.insert(0, "key", pd.Categorical.from_codes(np.repeat(np.arange(len(keys)), [len(a) for a in arrays]), keys))
    return t, empty


def _quiet():
    np.seterr(all="ignore")


# ---------------------------------------------------------------- statistics

def _t_up(d):
    """Two-sided paired t test on differences, returned as p when the mean is above 0, else 1."""
    n = len(d)
    if n < 2 or d.mean() <= 0:
        return 1.0
    s = d.std(ddof=1)
    return float(2 * special.stdtr(n - 1, -d.mean() / (s / np.sqrt(n)))) if s > 0 else 1.0


def _anova(x, g):
    """One-way ANOVA p value of x over groups g; 1 when it cannot be computed."""
    _, g = np.unique(g, return_inverse=True)
    n = np.bincount(g)
    k, tot = len(n), len(x)
    if k < 2 or tot <= k:
        return 1.0
    m = np.bincount(g, x) / n
    sw = ((x - m[g]) ** 2).sum()
    sb = (n * (m - x.mean()) ** 2).sum()
    if sw <= 0:
        return 1.0
    return float(special.fdtrc(k - 1, tot - k, (sb / (k - 1)) / (sw / (tot - k))))


def stable_trials(fix, size):
    """Indices kept: all when the fixation rate does not differ over blocks, else the longest stable run."""
    n = max(len(fix) // size, 1)
    block = np.minimum(np.arange(len(fix)) // size, n - 1)
    if n < 2 or _anova(fix, block) >= ALPHA:
        return np.arange(len(fix))
    for length in range(n - 1, 0, -1):
        best = None
        for a in range(n - length + 1):
            idx = np.flatnonzero((block >= a) & (block < a + length))
            p = _anova(fix[idx], block[idx])
            if p >= ALPHA and (best is None or p > best[0]):
                best = (p, idx)
        if best:
            return best[1]
    return np.arange(len(fix))


def _measure(args):
    """All measures of one file for one treatment of unstable trials."""
    key, kind, stab, a = args
    cl, f, soa, cue = a[:, 0], a[:, 2], a[:, 6], a[:, 7]
    keep = (cue >= 0.999) & (soa > 1.9)  # a full fixation period and a full first delay
    a = a[keep][np.argsort(a[keep, 1], kind="stable")]
    out = dict(key=key, stab=stab, n_file=len(keep), n_window=int(keep.sum()))
    if len(a) < 10:
        return out
    if stab != "all":
        a = a[stable_trials(a[:, 2], len(np.unique(a[:, 0])) * (2 if stab == "cut2" else 1))]
    out["n_stable"] = len(a)
    a = a[a[:, 0] <= (9 if kind == "sp" else 8)]
    cl, f = a[:, 0].astype(int), a[:, 2]
    classes = np.unique(cl)
    out.update(n=len(a), classes=len(classes), fix=f.mean(), f_p=_anova(f, cl))  # f_p: selectivity before the stimulus
    for e, col in (("c", 3), ("d", 4), ("e", 5)):
        x = a[:, col] / EPOCHS[e]
        d = x - f
        means = np.array([x[cl == k].mean() for k in classes])
        out[e + "_any"] = min(_t_up(d[cl == k]) for k in classes)
        out[e + "_pooled"] = _t_up(d)
        out[e + "_best"] = _t_up(d[cl == classes[means.argmax()]])
        if e == "e":
            continue
        out[e + "_p"] = _anova(x, cl)
        out[e + "_si"] = (means.max() - means.min()) / (means.max() + means.min()) if means.max() > 0 else np.nan
        out[e + "_all"] = means.mean()
        out[e + "_m"] = dict(zip(classes.tolist(), means))
    best = max(out["c_m"], key=out["c_m"].get)
    worst = min(out["c_m"], key=out["c_m"].get)
    out.update(best=best, worst=worst, c_hi=out["c_m"][best], c_lo=out["c_m"][worst], d_hi=out["d_m"][best],
               f_hi=f[cl == best].mean())
    return out


def measure_files(trials, listed, stabs=("cut", "all", "cut2"), processes=4):
    """Measures of every listed file, for each treatment of unstable trials."""
    listed = listed.drop_duplicates("key").set_index("key")
    t = trials[trials.key.isin(listed.index)].copy()
    t["soa"] = t["sample"] - t.cue
    cols = ["cl", "trialnum", "n_f", "n_c", "n_d", "n_e", "soa", "cue"]
    jobs = [(k, listed.kind[k], s, g[cols].to_numpy()) for k, g in t.groupby("key", observed=True) for s in stabs]
    with Pool(processes, initializer=_quiet) as pool:
        m = pd.DataFrame(pool.map(_measure, jobs, chunksize=50))
    return m.join(listed[["neuron", "Neuron", "monkey", "session", "stage", "kind", "loc", "task"]], on="key")


def without_response(trials, listed, rng):
    """The trials of the listed files with Poisson spike counts at each file's mean fixation rate.

    Such neurons respond to nothing, so the share a responsiveness test selects is its false-positive rate.
    """
    t = trials[trials.key.isin(listed.key)].copy()
    rate = t.groupby("key", observed=True).n_f.transform("mean").to_numpy(float)
    for col, seconds in (("n_f", 1.0), ("n_c", EPOCHS["c"]), ("n_d", EPOCHS["d"]), ("n_e", EPOCHS["e"])):
        t[col] = rng.poisson(rate * seconds).astype(float)
    return t


def pool_sessions(trials, listed):
    """All units of a session summed, for the sets listed for it: one record per session and area.

    An illustration of a multiunit record: the files do not say which electrode a unit came from.
    Only trials that every unit of the session has are used.
    """
    one = listed.drop_duplicates("key").copy()
    one["file"] = one.key.str[:8]
    one = one.drop_duplicates("file").set_index("file")
    area = listed.groupby("session").area.agg(lambda x: "+".join(sorted(set(x))))
    t = trials.assign(file=trials.key.astype(str).str[:8])
    t = t[t.file.isin(one.index)]
    units = t.groupby("file").key.nunique()
    g = t.groupby(["file", "trialnum", "cl"]).agg(units=("key", "size"), cue=("cue", "first"), sample=("sample", "first"),
                                                  **{c: (c, "sum") for c in ("n_f", "n_c", "n_d", "n_e")}).reset_index()
    g = g[g.units == g.file.map(units)]
    g["key"] = pd.Categorical(g.file)
    rows = one.assign(key=one.index, neuron=one.session, area=one.session.map(area))
    return g, rows


def neuron_table(files, listed, stab, keep="first"):
    """One row per listed neuron, the first (or last) set of each kind side by side (columns sp_..., fe_...)."""
    areas = listed.groupby("neuron").area.agg(lambda x: "+".join(sorted(set(x))))
    base = listed.drop_duplicates("neuron").set_index("neuron")[["Neuron", "monkey", "session", "stage"]]
    base["area"] = areas
    f = files[(files.stab == stab) & files.classes.notna()].sort_values("key")
    for kind in ("sp", "fe"):
        g = f[f.kind == kind].drop_duplicates("neuron", keep=keep).set_index("neuron")
        base = base.join(g.drop(columns=["stab", "Neuron", "monkey", "session", "stage", "kind"]).add_prefix(kind + "_"))
        base[kind] = base[kind + "_c_p"].notna()
    return base


def chi2(k1, n1, k2, n2, yates=False):
    """Chi-square test p value of a 2 x 2 table of k of n in two groups."""
    t = np.array([[k1, n1 - k1], [k2, n2 - k2]], float)
    if (t.sum(0) == 0).any() or (t.sum(1) == 0).any():
        return np.nan
    return float(stats.chi2_contingency(t, correction=yates)[1])


def ttest(a, b, welch=False):
    return float(stats.ttest_ind(a, b, equal_var=not welch)[1]) if min(len(a), len(b)) > 1 else np.nan


def anova2(y, a, b, kind):
    """Two-way ANOVA with interaction, sums of squares of type 2 or 3: p of a, of b, of a x b."""
    a, b = np.where(a, 1.0, -1.0), np.where(b, 1.0, -1.0)
    cols = {"a": a, "b": b, "ab": a * b}
    rss = lambda names: float(np.sum((y - (X := np.column_stack([np.ones(len(y))] + [cols[n] for n in names]))
                                      @ np.linalg.lstsq(X, y, rcond=None)[0]) ** 2))
    full, df = rss(["a", "b", "ab"]), len(y) - 4
    pairs = {"a": (["b"], ["a", "b"]), "b": (["a"], ["a", "b"])} if kind == 2 else \
        {"a": (["b", "ab"], ["a", "b", "ab"]), "b": (["a", "ab"], ["a", "b", "ab"])}
    pairs["ab"] = (["a", "b"], ["a", "b", "ab"])
    return [float(special.fdtrc(1, df, (rss(s) - rss(l)) / (full / df))) for s, l in pairs.values()]


# ---------------------------------------------------------------- selections and readings

AXES = dict(resp=["any", "pooled", "best"], stab=["cut", "all"], count=["all", "both"], base=["either", "set"],
            pre=["same", "four"], test=["student", "welch"], corr=[False, True], delay=["first", "either"],
            avg=["all", "best"])
MAIN = {k: v[0] for k, v in AXES.items()} | {"area": "drop"}


class Data:
    """Selections under a reading `c`, a dict over AXES.

    `area` says what is done with neurons listed under both areas: drop, dorsal or ventral.
    `resp` may also be "list": the neurons in the data set's own CUE and DELAY lists.
    """

    def __init__(self, files, listed, lists, keep="first"):
        self.tables = {s: neuron_table(files, listed, s, keep) for s in ("cut", "all", "cut2")}
        self.lists, self.cache, self.names = lists, {}, {}

    def table(self, c):
        k = (c["stab"], c["resp"], c["count"], c["delay"], c["area"])
        if k not in self.cache:
            t = self.tables[c["stab"]].copy()
            t = t[(t.sp & t.fe) if c["count"] == "both" else (t.sp | t.fe)]
            both = t.area == "dorsal+ventral"
            t = t[~both] if c["area"] == "drop" else t.assign(area=t.area.where(~both, c["area"]))
            for e in "cd":
                for s in ("sp", "fe"):
                    if c["resp"] == "list":
                        t[f"{s}_{e}_resp"] = t.Neuron.isin(self.lists["CUE" if e == "c" else "DELAY"]) & t[s]
                    else:
                        r = t[f"{s}_{e}_{c['resp']}"] < ALPHA
                        if e == "d" and c["delay"] == "either":
                            r |= t[f"{s}_e_{c['resp']}"] < ALPHA
                        t[f"{s}_{e}_resp"] = r
                t[e + "_resp"] = t[f"sp_{e}_resp"] | t[f"fe_{e}_resp"]
            self.cache[k] = t
        return self.cache[k]

    def group(self, c, stage, area=None, monkeys=None):
        """Neurons of a stage and area. Before training, pre-same keeps EL and AD unless told otherwise."""
        k = (c["stab"], c["resp"], c["count"], c["delay"], c["area"], stage, area, tuple(monkeys or ()))
        if k not in self.cache:
            t = self.table(c)
            keep = t.stage == stage
            if area:
                keep &= t.area == area
            if monkeys:
                keep &= t.monkey.isin(monkeys)
            self.cache[k] = t[keep]
            self.names[id(self.cache[k])] = k
        return self.cache[k]

    def base(self, t, c, e, s):
        """Neurons a selectivity share or mean SI is taken over: responsive, and recorded with set s."""
        k = (self.names.get(id(t)), c["base"], e, s)  # selections made by group() are kept, others are not
        if k in self.cache:
            return self.cache[k]
        out = t[t[s] & (t[e + "_resp"] if c["base"] == "either" else t[f"{s}_{e}_resp"])]
        if k[0]:
            self.cache[k] = out
        return out


def pct(k, n):
    return 100 * k / n if n else np.nan


def ok(value, expected, tol):
    return bool(abs(value - expected) <= tol + 1e-9)


def run_grid(axes, fn, **fixed):
    """fn(c) under every combination of the named axes; the first combination is the main reading."""
    rows = []
    for combo in itertools.product(*axes.values()):
        c = MAIN | fixed | dict(zip(axes, combo))
        c["main"] = all(v == ax[0] for v, ax in zip(combo, axes.values()))
        rows.append(dict(zip(axes, combo)) | fn(c))
    return pd.DataFrame(rows)


NAMES = {2: "reproduced", 1: "partially reproduced", 0: "not reproduced"}


def report(axes, fn, listed=True, show=4):
    """Print the main reading, the best-matching readings and the variants; return the grid.

    fn returns `status` (2, 1, 0: what the criterion says for that combination) and the values.
    The variants (the data set's own list of responsive neurons, and neurons with two areas counted
    as dorsal or as ventral) are shown and do not decide.
    """
    fmt = lambda d: d.to_string(index=False, float_format=lambda v: f"{v:.3g}")
    g = run_grid(axes, fn)
    n = g.status.value_counts()
    print(f"{len(g)} combinations of readings: " + ", ".join(f"{NAMES[s]} in {n.get(s, 0)}" for s in (2, 1, 0)))
    print("\nMain reading:\n" + fmt(g.iloc[:1]))
    top = g[g.status == g.status.max()]
    if len(g) > 1:
        print(f"\nBest status ({NAMES[g.status.max()]}), first {min(show, len(top))} of {len(top)}:\n" + fmt(top.head(show)))
        num = g.drop(columns=list(axes)).select_dtypes("number").drop(columns="status")
        print("\nRange over all combinations:\n" + num.agg(["min", "max"]).to_string(float_format=lambda v: f"{v:.3g}"))
    if listed:
        v = run_grid({k: (["list"] if k == "resp" else a) for k, a in axes.items()}, fn)
        print(f"\nVariant, the data set's own CUE and DELAY lists as the responsive neurons "
              f"(best status {NAMES[v.status.max()]}, {(v.status == v.status.max()).sum()} of {len(v)}):\n"
              + fmt(v.sort_values("status", ascending=False, kind="stable").head(1)))
    for area in ("dorsal", "ventral"):
        v = run_grid(axes, fn, area=area)
        print(f"Variant, neurons listed under both areas counted as {area}: best status {NAMES[v.status.max()]} "
              f"({(v.status == v.status.max()).sum()} combinations), main reading {NAMES[v.status.iloc[0]]}")
    print(f"\nOutcome by the criterion: {NAMES[g.status.max()]}")
    return g
