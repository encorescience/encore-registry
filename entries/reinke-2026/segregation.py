"""Loading, preprocessing, lateralization classes and tests for Reinke et al. (2026) on ds007172.

Where each parameter comes from. "Paper" is doi:10.3389/fpsyg.2026.1879495. "Cited study" is
Reinke, Deneke and Ocklenburg (doi:10.1080/1357650X.2025.2591660), to which the paper's Methods refer
for "exact information on all preprocessing steps"; its accepted preprint was read,
doi:10.31234/osf.io/mvpwj_v4, section 2.5 "EEG Processing". [M], [P], [H], [B], [W], [N] and [O] are
the paragraphs of the shared method in claims/reinke-2026.yaml.

- Common average reference, 1 Hz high pass, 40 Hz low pass, 50 Hz notch, epochs -300 to 800 ms,
  baseline -300 to 0 ms: paper, Data preparation ([M]).
- ICA with Fp1 and Fp2 as EOG channels: cited study, 2.5 ("FP1 and FP2 were chosen as EOG channels").
  The components were chosen "semiautomatically" there, and the manual part is not described.
  ASSUMPTION: only the automatic part is run, with the defaults of MNE-BIDS-Pipeline 1.10.1 (picard,
  at most 500 iterations, components up to 0.999999 of the variance, EOG correlation z above 3).
- Rejection: cited study, 2.5: "autorejct_local (which finds an individual peak-to-peak threshold per
  EEG channel). Channels were interpolated if fewer than five (maximally four) channels were marked as
  bad ... If more than four channels were marked as bad, the epoch was rejected". Two readings:
  "pipeline", the step as MNE-BIDS-Pipeline runs it, AutoReject(n_interpolate=[4]), in which the number
  of bad channels that rejects an epoch is cross-validated; "literal", the same per-channel thresholds
  with every epoch of more than four bad channels rejected. ASSUMPTION: "pipeline" is the main reading,
  because the claims file asks for "that pipeline's automatic peak-to-peak rejection" and the paper
  reports more than 100 valid epochs for everybody, which this reading gives for all but one participant and
  the literal one for all but about 20 (the notebook prints both counts). The cited wording is the "literal" one.
- Handedness groups: [H]. The paper gives the cut-offs (above 60, between, below -60) and not the group of a
  score of exactly 60 or -60. The groups are the ones with the paper's printed sizes (Methods, Participants:
  40 right, 31 mixed and 27 left, by sex 18 and 22, 21 and 10, 14 and 13), which are those with 60 counted as
  right and -60 as left. The notebook forms them and shows both readings.
- P1 90 to 130 ms, N1/N170 130 to 220 ms, electrodes O1/P3/P7 and O2/P4/P8: paper, Data preparation.
- ICA fitted on every second sample: a standard choice for speed on data low-passed at 40 Hz.
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import hashlib
import io
import multiprocessing
import time
import zlib
from concurrent.futures import ProcessPoolExecutor

import mne
import numpy as np
import pandas as pd
import requests
from scipy import stats

mne.set_log_level("ERROR")

DATASET, TAG = "ds007172", "1.0.0"
OSF_FILE = "https://osf.io/download/67c0501a8ab6918545bd6443/?version=1"  # osf.io/g74vq, 01_Data/Final_DF.xlsx
OSF_SHA256 = "299cf4fc59efa8568fd0e22cdaddde25d3ba5470789294e7b4fa33ecffd0434d"
TASKS = {"words": "Words", "faces": "Faces", "emotions": "Emotions"}
LEFT, RIGHT = ["O1", "P3", "P7"], ["O2", "P4", "P8"]
POST = LEFT + RIGHT
P1_WIN, N1_WIN = (0.090, 0.130), (0.130, 0.220)


def seed_of(claim, k=0):
    """Seed of a claim's generator (protocol, step 3); k = 0..4 gives the seed plus 0..4000."""
    return zlib.crc32(f"reinke-2026/{claim}".encode()) + 1000 * k


# ---------------------------------------------------------------- reading
def _get(url, tries=5):
    for i in range(tries):
        try:
            r = requests.get(url, timeout=120)
            if r.ok:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 * (i + 1))
    raise OSError(f"could not read {url}")


def list_files():
    """Files of the pinned snapshot, {filename: {size, id, url}}."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         "{ filename size annexed directory id urls } } }" % (DATASET, TAG))
    for i in range(5):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=300)
        if r.ok and r.json().get("data"):
            break
        time.sleep(3)
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(_get(files[name]["url"])), sep="\t", encoding="utf-8-sig")


def read_all_events(files, sub, task):
    """Every row of the events file, the codes that are not stimuli (9999 and above) included."""
    return read_tsv(files, f"{sub}/eeg/{sub}_task-{task}_events.tsv")


def stimuli(e):
    """Stimulus events. Each event is written twice (durations 0 and 0.002 s); one copy is kept."""
    e = e.drop_duplicates(["sample", "value"])
    return e[e.value < 9999].reset_index(drop=True)


def read_events(files, sub, task):
    return stimuli(read_all_events(files, sub, task))


def read_osf():
    """The authors' table of participants and amplitudes on the OSF, checked against its SHA-256."""
    b = _get(OSF_FILE)
    assert hashlib.sha256(b).hexdigest() == OSF_SHA256
    return pd.read_excel(io.BytesIO(b))


README_SEX = {1: "male", 2: "female"}  # tens digit of the face codes, README, Trigger description


def is_target(task, v):
    """Animal names (codes x3) and female faces. In the emotions task the README's labels of the
    open-mouth happy faces are swapped (113 and 213 are female, 123 and 223 male): with them 35% of the
    faces would be female, not the paper's 20%, and the target response follows the swapped labels
    (notebook, finding-swapped-codes)."""
    if task == "words":
        return v % 10 == 3
    if task == "emotions":
        return v % 100 in (13, 21, 22, 24)
    return (v // 10) % 10 == 2


def expression(v):
    return {1: "angry", 2: "fearful", 3: "happy", 4: "happy"}[v % 10]


# ---------------------------------------------------------------- preprocessing
def load_raw(files, sub, task):
    ch = read_tsv(files, f"{sub}/eeg/{sub}_task-{task}_channels.tsv")
    b = _get(files[f"{sub}/eeg/{sub}_task-{task}_eeg.eeg"]["url"])
    # float32, multiplexed, resolution 0.1 uV (.vhdr)
    x = np.frombuffer(b, "<f4").reshape(-1, len(ch)).T.astype(float) * 1e-7
    raw = mne.io.RawArray(x, mne.create_info(list(ch.name), float(ch.sampling_frequency[0]), "eeg"))
    raw.set_montage("standard_1020")
    return raw


def _local(y, sign):
    """O2 (b): largest local extremum strictly inside the window's neighbourhood, else the extreme."""
    z = sign * y
    i = np.where((z[1:-1] > z[:-2]) & (z[1:-1] >= z[2:]))[0] + 1
    return sign * (z[i].max() if len(i) else z[1:-1].max())


def measures(erp, times):
    """Amplitudes (uV) per electrode of one ERP (electrodes x samples)."""
    eps = 1e-6
    p = np.where((times >= P1_WIN[0] - eps) & (times <= P1_WIN[1] + eps))[0]
    n = np.where((times >= N1_WIN[0] - eps) & (times <= N1_WIN[1] + eps))[0]
    wide = lambda i: np.r_[i[0] - 1, i, i[-1] + 1]
    at = lambda y, i, j: np.isclose(y[i[j]], y[i].max())  # is the extreme at this end of the window?
    out = {"p1_at_edge": np.array([at(y, p, 0) or at(y, p, -1) for y in erp], float),
           "n1_at_edge": np.array([at(-y, n, 0) or at(-y, n, -1) for y in erp], float),
           "p1mean": erp[:, p].mean(1), "n1mean": erp[:, n].mean(1),
           "p2p_extreme": erp[:, n].min(1) - erp[:, p].max(1),
           "p2p_local": np.array([_local(y[wide(n)], -1) - _local(y[wide(p)], 1) for y in erp])}
    return out


def band_power(raw):
    """Mean power at 45 to 49 and at 60 to 100 Hz relative to 8 to 12 Hz, before any filter here."""
    f = np.fft.rfftfreq(raw.n_times, 1 / raw.info["sfreq"])
    p = (np.abs(np.fft.rfft(raw.get_data() * 1e6)) ** 2).mean(0)
    band = lambda a, b: p[(f >= a) & (f < b)].mean()
    return {"power_45_49": band(45, 49) / band(8, 12), "power_60_100": band(60, 100) / band(8, 12)}


def remove_ocular(base, eog, fp, seed):
    """Epochs without the components found from Fp1 and Fp2, baseline-corrected, and the ICA."""
    ica = mne.preprocessing.ICA(n_components=0.999999, method="picard", max_iter=500, random_state=seed)
    ica.fit(base, decim=2)
    ica.exclude, _ = ica.find_bads_eog(eog, ch_name=fp, threshold=3.0)
    return ica.apply(base.copy()).apply_baseline((None, 0)), ica


def fit_autoreject(ep, seed):
    """The rejection as MNE-BIDS-Pipeline runs it."""
    import autoreject
    return autoreject.AutoReject(n_interpolate=np.array([4]), random_state=seed, n_jobs=1, verbose=False).fit(ep)


def process(files, sub, task, seeds):
    """One recording, for each preprocessing seed: amplitudes of every reading of O2 to O4."""
    raw = load_raw(files, sub, task)
    ch = raw.ch_names
    ev = read_events(files, sub, task)
    power = band_power(raw)
    raw.notch_filter(50)
    raw.filter(1, 40)
    raw.set_eeg_reference("average")
    E = np.c_[ev["sample"], 0 * ev["sample"], ev["value"]].astype(int)
    base = mne.Epochs(raw, E, tmin=-0.3, tmax=0.8, baseline=None, preload=True)
    fp = [c for c in ("Fp1", "Fp2") if c in ch]  # sub-099, processed for its epoch count only, has no Fp1
    eog = mne.preprocessing.create_eog_epochs(raw, ch_name=fp, baseline=(None, -0.2))
    rows = [(sub, task, 0, "raw", "all", "count", k, "", v) for k, v in power.items()]
    erps = {}
    for k, seed in enumerate(seeds):
        ep, ica = remove_ocular(base, eog, fp, seed)
        for rule in ("pipeline", "literal") if k == 0 else ("pipeline",):
            if rule == "pipeline":
                ar = fit_autoreject(ep, seed)
                th = {c: ar.threshes_[c] for c in ch}
                clean, log = ar.transform(ep, return_log=True)
                X, keep = clean.get_data(), ~log.bad_epochs
                repaired = int((log.labels[keep] == 2).sum())
            else:
                X = ep.get_data()
                bad = np.ptp(X, axis=2) > np.array([th[c] for c in ch])
                keep = bad.sum(1) <= 4
                for i in np.where(keep & bad.any(1))[0]:
                    q = ep[i].copy()
                    q.info["bads"] = [ch[j] for j in np.where(bad[i])[0]]
                    X[i] = q.interpolate_bads().get_data()[0]
                X = X[keep]
                repaired = int(bad[keep].sum())
            X = X - X[:, :, ep.times <= 1e-9].mean(2, keepdims=True)
            v = ep.events[keep, 2]
            ix = [ch.index(c) for c in POST]
            tgt = np.array([is_target(task, a) for a in v])
            emo = np.array([expression(a) for a in v]) if task == "emotions" else None
            add = lambda trials, name, val: rows.append(
                (sub, task, k, rule, trials, "count", name, "", int(val)))
            add("all", "epochs", len(v))
            add("nontarget", "epochs", (~tgt).sum())
            add("all", "presented", len(ev))
            add("all", "ics_removed", len(ica.exclude))
            add("all", "interpolated", repaired)
            for trials, m in (("all", np.ones(len(v), bool)), ("nontarget", ~tgt)):
                cells = {"pooled": [m]}
                if task == "emotions":
                    cells["by_expression"] = [m & (emo == x) for x in ("happy", "angry", "fearful")]
                for avg, ms in cells.items():
                    e = np.mean([X[mm][:, ix].mean(0) for mm in ms], axis=0) * 1e6
                    for name, val in measures(e, ep.times).items():
                        rows += [(sub, task, k, rule, trials, avg, name, c, a) for c, a in zip(POST, val)]
                    if k == 0 and rule == "pipeline" and trials == "all" and avg == "pooled":
                        erps = e
    return rows, (sub, task, erps, ep.times)


def separate_steps(a):
    """Mean amplitudes at 130 to 220 ms (uV) of one recording with and without the removal of ocular
    components and with and without the repair and rejection of epochs, to tell the two steps apart.
    With both it is the main reading. A check of the preprocessing; no claim uses it."""
    files, sub, task, seed = a
    raw, ev = load_raw(files, sub, task), read_events(files, sub, task)
    raw.notch_filter(50)
    raw.filter(1, 40)
    raw.set_eeg_reference("average")
    E = np.c_[ev["sample"], 0 * ev["sample"], ev["value"]].astype(int)
    base = mne.Epochs(raw, E, tmin=-0.3, tmax=0.8, baseline=None, preload=True)
    eog = mne.preprocessing.create_eog_epochs(raw, ch_name=["Fp1", "Fp2"], baseline=(None, -0.2))
    out = {}
    for ocular, ep in (("removed", remove_ocular(base, eog, ["Fp1", "Fp2"], seed)[0]),
                       ("kept", base.copy().apply_baseline((None, 0)))):
        for reject, e in (("autoreject", fit_autoreject(ep, seed).transform(ep)), ("none", ep)):
            X = e.get_data(picks=POST)
            X = X - X[:, :, e.times <= 1e-9].mean(2, keepdims=True)
            out[(ocular, reject)] = measures(X.mean(0) * 1e6, e.times)["n1mean"]
    return pd.DataFrame(out, index=POST).T


def target_response(a):
    """Mean of Pz, CP1 and CP2 at 350 to 650 ms (where a target evokes a P3) per emotions code, with
    the hand digit dropped. A check of the code labels only; no claim uses it."""
    files, sub = a
    raw, ev = load_raw(files, sub, "emotions"), read_events(files, sub, "emotions")
    raw.filter(0.5, 30)
    raw.set_eeg_reference("average")
    E = np.c_[ev["sample"], 0 * ev["sample"], ev["value"] % 100].astype(int)
    ep = mne.Epochs(raw, E, tmin=-0.2, tmax=0.8, baseline=(None, 0), preload=True,
                    reject=dict(eeg=150e-6), picks=["Pz", "CP1", "CP2"])
    d = ep.get_data()[:, :, (ep.times > 0.35) & (ep.times < 0.65)].mean((1, 2)) * 1e6
    return pd.Series(d).groupby(ep.events[:, 2]).mean().rename(sub)


def pmap(fn, items, workers=4):
    """fn over items in worker processes started afresh, each with single-threaded linear algebra."""
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("spawn")) as ex:
        return list(ex.map(fn, items))


def process_job(a):
    try:
        return process(*a)
    except Exception as err:  # reported by the notebook, never silently dropped
        return [(a[1], a[2], -1, "", "", "error", repr(err)[:200], "", np.nan)], None


# ---------------------------------------------------------------- classes
def right_side(amp, positive=False):
    """True where the right electrodes' mean is the more negative (or, for the P1, more positive)."""
    d = amp[RIGHT].mean(axis=1) - amp[LEFT].mean(axis=1)
    return d > 0 if positive else d < 0


COLS = ["sub", "task", "seed", "rule", "trials", "avg", "measure", "channel", "value"]


def classes(people, table, peak="extreme", trials="all", avg="pooled"):
    """One row per participant: True = right, for each task and measure. `table(task, measure,
    trials, avg)` gives participants x electrodes."""
    out = people.copy()
    for t, s in (("words", "W"), ("faces", "F"), ("emotions", "E")):
        a = avg if t == "emotions" else "pooled"
        for m, suf in ((f"p2p_{peak}", "p"), ("n1mean", "m"), ("p1mean", "1")):
            out[s + suf] = right_side(table(t, m, trials, a), positive=suf == "1").reindex(out.index)
    return out


PATS = {"LRR": "TFS", "RRR": "language", "LLR": "faces", "LRL": "emotional", "LLL": "faces+emotional",
        "RLR": "faces+language", "RRL": "emotional+language", "RLL": "rTFS"}
PAT8 = list(PATS.values())
AGG = {"TFS": "TFS", "language": "1rFS", "faces": "1rFS", "emotional": "1rFS", "rTFS": "rTFS",
       "faces+emotional": "2rFS", "faces+language": "2rFS", "emotional+language": "2rFS"}
PAT4 = ["TFS", "1rFS", "2rFS", "rTFS"]
MEASURE = {"main": ("Wm", "Fp", "Ep"), "p2p": ("Wp", "Fp", "Ep"), "mean": ("Wm", "Fm", "Em"),
           "p1": ("W1", "F1", "E1")}
SIX = [("F", "L"), ("F", "M"), ("F", "R"), ("M", "L"), ("M", "M"), ("M", "R")]


def patterns(D, which="main"):
    s = D[list(MEASURE[which])].apply(lambda r: "".join("R" if v else "L" for v in r), axis=1)
    return s.map(PATS)


# ---------------------------------------------------------------- tests ([B], [W], [N])
def holm(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    a = np.maximum.accumulate((len(p) - np.arange(len(p))) * p[o])
    r = np.empty(len(p))
    r[o] = np.minimum(a, 1)
    return r


def chi_ind(tab, rng, B=10000):
    """chisq.test(tab, simulate.p.value=TRUE, B=10000): statistic, p, bias-corrected V, stdres."""
    t = np.asarray(tab, float)
    t = t[:, t.sum(0) > 0]
    t = t[t.sum(1) > 0]
    n, r, c = t.sum(), t.sum(1), t.sum(0)
    if min(t.shape) < 2:
        return dict(x2=0.0, p=1.0, V=0.0)
    e = np.outer(r, c) / n
    x2 = ((t - e) ** 2 / e).sum()
    sim = stats.random_table(r.astype(int), c.astype(int)).rvs(B, random_state=rng)
    xs = ((sim - e) ** 2 / e).sum((1, 2))
    p = (1 + (xs >= x2 * (1 - 1e-9)).sum()) / (B + 1)
    a, b = t.shape
    ph = max(0, x2 / n - (a - 1) * (b - 1) / (n - 1))
    V = np.sqrt(ph / min(a - (a - 1) ** 2 / (n - 1) - 1, b - (b - 1) ** 2 / (n - 1) - 1))
    return dict(x2=x2, p=p, V=V)


def stdres(tab):
    """Adjusted standardized residuals, chisq.test()$stdres, as a DataFrame (nan for empty columns)."""
    n, r, c = tab.values.sum(), tab.sum(1).values, tab.sum(0).values
    e = np.outer(r, c) / n
    with np.errstate(divide="ignore", invalid="ignore"):
        return pd.DataFrame((tab.values - e) / np.sqrt(e * np.outer(1 - r / n, 1 - c / n)),
                            tab.index, tab.columns)


def chi_gof(k, rng, B=10000):
    """chisq.test(k, simulate.p.value=TRUE): equal frequencies."""
    k = np.asarray(k, float)
    if k.sum() == 0:
        return 0.0, 1.0
    e = k.sum() / len(k)
    x2 = ((k - e) ** 2 / e).sum()
    xs = ((rng.multinomial(int(k.sum()), np.ones(len(k)) / len(k), B) - e) ** 2 / e).sum(1)
    return x2, (1 + (xs >= x2 * (1 - 1e-9)).sum()) / (B + 1)


def exact_gof(k):
    """Exact p of the same statistic, over every way to share n people among the patterns. [W] asks for it
    beside a simulated p close to 0.05; it decides no outcome."""
    k = np.asarray(k, int)
    n, m = int(k.sum()), len(k)
    if n == 0:
        return 1.0
    g = np.stack(np.meshgrid(*[np.arange(n + 1)] * (m - 1), indexing="ij"), -1).reshape(-1, m - 1)
    g = g[g.sum(1) <= n]
    g = np.c_[g, n - g.sum(1)]
    lf = np.r_[0, np.cumsum(np.log(np.arange(1, n + 1)))]
    p = np.exp(lf[n] - lf[g].sum(1) - n * np.log(m))
    s = (g ** 2).sum(1)  # the statistic rises with the sum of squares
    return float(p[s >= (k ** 2).sum()].sum())


def within(k4, rng):
    """[W]: omnibus over the four patterns, then the six pairs, Holm-corrected."""
    x2, p = chi_gof(k4.values, rng)
    pairs = [(a, b) for i, a in enumerate(PAT4) for b in PAT4[i + 1:]]
    pp = holm([chi_gof([k4[a], k4[b]], rng)[1] for a, b in pairs])
    return x2, p, dict(zip(pairs, pp))


def count_table(D, by, pat, cols):
    return pd.crosstab(by, pat).reindex(columns=cols, fill_value=0)


def six_label(D):
    return D.sex + D.g3


def typical(D, which="main"):
    w, f, e = MEASURE[which]
    return pd.DataFrame({"words": ~D[w].astype(bool), "faces": D[f].astype(bool),
                         "emotions": D[e].astype(bool)})


def binom18(T, g):
    """[N]: exact two-sided binomial tests against 50%, Holm over six groups by three tasks."""
    r = [(t, a + b, int(T[t][g == a + b].sum()), int((g == a + b).sum()))
         for t in T for a, b in SIX]
    d = pd.DataFrame(r, columns=["task", "group", "k", "n"])
    d["share"] = 100 * d.k / d.n
    d["p"] = [stats.binomtest(int(k), int(n), 0.5).pvalue for k, n in zip(d.k, d.n)]
    d["p_adj"] = holm(d.p)
    return d.set_index(["task", "group"])
