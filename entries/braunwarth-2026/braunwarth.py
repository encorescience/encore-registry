"""Loading and measures for Braunwarth & Ferdinand (2026) on OSF:qm37x.

Every file is streamed from OSF Storage at the version pinned in FILES (the version and
SHA-256 given by the registry's target list, targets/osf.json), read into memory with fsspec
and checked against its SHA-256. Nothing is written to disk.

Where parameters come from:
- RT_MIN_MS = 100: "For all behavioral analyses, trials with reaction times < 100 ms were
  excluded" (paper, Methods, Data analysis, paragraph 1).
- Reaction times use correct trials only (same paragraph; Figure 2 legend).
- Learning blocks are the column `blockviertel[Block]` (1 to 4), 180 trials each (Methods, Task
  and stimuli: "720 trials, which were divided into four learning blocks").
- Feedback condition: `condition` "emotional" is strong emotional feedback and "neutral_scr" is
  weak (morphed) emotional feedback. This mapping is an assumption from the names (the weak faces
  are morphs with neutral faces, Methods, Task and stimuli); the dataset does not document it.
  The accuracy difference (strong above weak, in the paper and here) is consistent with it.
- TABLE1 holds the paper's Table 1 values, used only to reconstruct which participants form the
  final sample (the dataset does not list the exclusions). See reconstruct_sample.
- mixed_anova: split-plot ANOVA computed per within-subject effect from orthonormal contrasts
  (the univariate approach, as in R's afex and ez). Type III (sum-to-zero, unweighted group
  means) is reading O3 (a) of the claims file and type II (weighted, the within effects tested
  on the grand mean) reading O3 (b). Greenhouse-Geisser epsilon and Mauchly's test come from the
  error SSP matrix of the effect; both O4 readings are returned (p_GG and p_mauchly).
- Follow-up t-tests: readings O1 (a) (rows per participant and pooled level) and O1 (b)
  (per-participant means), O2 (a) uncorrected and (b) Bonferroni, as the claims file names them.
"""
import hashlib
import io
import itertools

import fsspec
import numpy as np
import pandas as pd
from scipy import stats

OSF = "qm37x"
PUBLISHED_VERSION = "2026-11-06T15:26:42.128973"

FILES = {
    "behav_old": dict(path="Behavioral_data/Old_behavioral.csv", url="https://osf.io/download/2yjtv/",
                      version=1, size=3904812,
                      sha256="486b1dfa02162455310992b0df51ea804ae8e04481f2f692df484cf22e5295e1"),
    "behav_young": dict(path="Behavioral_data/Young_behavioral.csv", url="https://osf.io/download/j85hv/",
                        version=1, size=4044003,
                        sha256="f962bb71e107b52ff5be85f0566d65d7c6d44f0151a8c1c72f1150ec77a999f1"),
    "cov_old": dict(path="Covariates/Covariates_old.xlsx", url="https://osf.io/download/prsd6/",
                    version=1, size=8662,
                    sha256="ede6e4fd2adeb2f81cfa242bbfeb4545ea6a5a47adbcc33d0028463636c6812f"),
    "cov_young": dict(path="Covariates/Covariates_young.xlsx", url="https://osf.io/download/g6n5m/",
                      version=1, size=8559,
                      sha256="f20811ef8eaadc021901bb96ccecde7a01c1a30d54ee9866e62371fe7d7e691e"),
    "demographics": dict(path="Demographic_Data/Demographics.xlsx", url="https://osf.io/download/7p4nq/",
                         version=1, size=36070,
                         sha256="597e2707243d41394869556ce635b9de16d4e2e0ac79543475c477577d5ea83e"),
    # One EEG file, read first in part to show what the EEG files hold, then whole to look for
    # a channel that carries the task's events.
    "eeg_301": dict(path="EEG_data/Younger_adults/301.eeg",
                    url="https://osf.io/download/68d680201b3fe172c1604420/", version=1, size=160168960,
                    sha256="69329a47739c8cfb66adc1a30641fef60a06b5de20fe3616ce66be616b15e53f"),
}

RT_MIN_MS = 100

# Paper, Table 1: mean (SD) of age, MWT and DSST, and the sex counts as printed (male, female).
TABLE1 = {
    "old": dict(age=(71.6, 3.6), mwt=(27.6, 3.1), dsst=(41.5, 8.8), sex=(9, 14), n=23),
    "young": dict(age=(22.6, 2.7), mwt=(20.0, 3.1), dsst=(60.7, 10.9), sex=(13, 13), n=26),
}


def read_bytes(key, nbytes=None):
    """Read a file (or its first nbytes) at its pinned version and check its SHA-256."""
    f = FILES[key]
    fs = fsspec.filesystem("http")
    with fs.open(f"{f['url']}?version={f['version']}", block_size=2**20, size=f["size"]) as fh:
        b = fh.read() if nbytes is None else fh.read(nbytes)
    if nbytes is None:
        got = hashlib.sha256(b).hexdigest()
        if got != f["sha256"] or len(b) != f["size"]:
            raise ValueError(f"{key}: sha256 {got} or size {len(b)} differs from the target list")
    return b


def list_osf_files(node=OSF):
    """The project's current file list from the OSF API (every provider, folders followed, every
    page), with size, current version and SHA-256, to compare with FILES and the target list."""
    import json
    import time
    import urllib.request

    def get(url):
        for attempt in range(6):
            try:
                with urllib.request.urlopen(url, timeout=60) as r:
                    return json.load(r)
            except Exception:
                time.sleep(2 + 3 * attempt)
        raise RuntimeError(f"OSF API did not answer: {url}")

    rows = []

    def walk(url):
        while url:
            d = get(url)
            for x in d["data"]:
                a = x["attributes"]
                if a["kind"] == "folder":
                    walk(x["relationships"]["files"]["links"]["related"]["href"] + "?page[size]=100")
                else:
                    rows.append(dict(provider=a["provider"], path=a["materialized_path"].lstrip("/"),
                                     size=a["size"], current_version=a.get("current_version"),
                                     sha256=(a.get("extra") or {}).get("hashes", {}).get("sha256")))
            url = d["links"].get("next")

    for p in get(f"https://api.osf.io/v2/nodes/{node}/files/")["data"]:
        walk(p["relationships"]["files"]["links"]["related"]["href"] + "?page[size]=100")
    return pd.DataFrame(rows).sort_values("path").reset_index(drop=True)


def eeg_layout_scores(b, channel_counts=range(32, 81)):
    """How smooth the samples of a headerless binary EEG file are when read as int16 or float32
    multiplexed over n channels: the median over channels of mean |first difference| / SD. A
    continuous EEG gives a low value only at the true layout. A standard check, used only to
    describe the file.

    `plausible` is the fraction of values that are finite, at most 1e5 in magnitude and either
    zero or at least 1e-3: an amplifier's samples in raw units or microvolts. A reading with few
    plausible values is not the file's format, however smooth it scores (read as float32, the
    bytes give values from 1e-39 to 1e38 and NaNs, and a few huge values make the score near 0),
    so layouts are ranked by roughness among those with plausible > 0.99, then the others."""
    out = []
    for dtype in ("<i2", "<f4"):
        x = np.frombuffer(b, dtype).astype(float)
        a = np.abs(x)
        plausible = float((np.isfinite(x) & (a <= 1e5) & ((a == 0) | (a >= 1e-3))).mean())
        x = np.nan_to_num(x, nan=0.0, posinf=0.0, neginf=0.0)
        for n in channel_counts:
            m = len(x) // n * n
            X = x[:m].reshape(-1, n)
            r = np.median(np.abs(np.diff(X, axis=0)).mean(0) / (X.std(0) + 1e-9))
            out.append(dict(dtype=dtype, channels=n, plausible=plausible, roughness=r))
    out = pd.DataFrame(out)
    out["valid"] = out.plausible > 0.99
    return out.sort_values(["valid", "roughness"], ascending=[False, True]).reset_index(drop=True)


def step_onset_alignment(x, event_ms, fs=500, n_steps=1500, bin_ms=20, gap_ms=100):
    """Whether any channel of a continuous recording carries the task's events (a trigger or
    photodiode channel standing in for missing markers). For each channel, the n_steps largest
    sample-to-sample jumps, at least gap_ms apart, are taken as candidate event times; every
    difference between a candidate and an E-Prime onset is binned (bin_ms), and the fullest
    bin's count is the number of onsets matched at one constant offset. A channel that marks
    the onsets gives about as many as there are onsets; without one the count stays near the
    background (differences / bins). A standard check, used only to describe the file; the
    parameters cannot change a result of the claims."""
    event_ms = np.asarray(event_ms, float)
    span = x.shape[0] * 1000 / fs + event_ms.max()
    bins = np.arange(-span, span + bin_ms, bin_ms)
    blk = max(1, int(gap_ms * fs / 1000))
    rows = []
    for ch in range(x.shape[1]):
        d = np.abs(np.diff(x[:, ch].astype(np.int32)))
        # largest jump in each gap_ms block, then the n_steps largest blocks not adjacent to a kept one
        nb = len(d) // blk
        blocks = d[: nb * blk].reshape(nb, blk)
        arg = blocks.argmax(1)
        peak = blocks[np.arange(nb), arg]
        kept, taken = [], np.zeros(nb + 2, bool)
        for k in np.argsort(peak)[::-1]:
            if taken[k] or taken[k + 2]:
                continue
            taken[k + 1] = True
            kept.append(k * blk + arg[k])
            if len(kept) >= n_steps:
                break
        st = np.sort(np.array(kept)) * 1000 / fs
        h, edges = np.histogram((st[:, None] - event_ms[None, :]).ravel(), bins=bins)
        i = h.argmax()
        rows.append(dict(channel=ch, steps=len(st), matched=int(h[i]), offset_s=edges[i] / 1000,
                         background=len(st) * len(event_ms) / len(h)))
    return pd.DataFrame(rows)


def load_raw_behaviour():
    """Both E-Prime exports, all rows and columns, with a `group` column."""
    out = []
    for key, grp in (("behav_young", "young"), ("behav_old", "old")):
        df = pd.read_csv(io.BytesIO(read_bytes(key)), sep=";", encoding="utf-8-sig", low_memory=False)
        df["group"] = grp
        out.append(df)
    return pd.concat(out, ignore_index=True)


def main_trials(raw):
    """The 720 learning trials per participant (rows with Running == 'Easyproc')."""
    m = raw[raw["Running"] == "Easyproc"].copy()
    t = pd.DataFrame({
        "subject": m["Subject"].astype(int),
        "group": m["group"],
        "trial": m["Easyproc.Sample"].astype(int),
        "block": m["blockviertel[Block]"].astype(int),
        "condition": m["condition"].map({"emotional": "strong", "neutral_scr": "weak"}),
        "stimulus": m["stimulus"],
        "acc": m["stimuluseasy.ACC"].astype(float),
        "rt": m["stimuluseasy.RT"].astype(float),
        "resp": m["stimuluseasy.RESP"],
        "cresp": m["stimuluseasy.CRESP"],
        "window": m["DauerE[Block]"].astype(float),
        "fbvalence": m["fbvalence"],
        "fbvalidity": m["fbvalidity"],
    })
    t["timeout"] = t["resp"].isna()
    return t.reset_index(drop=True)


def load_participants(raw):
    """Age and sex from the E-Prime exports, with MWT and DSST from the covariate sheets."""
    info = raw.groupby("Subject").agg(group=("group", "first"), age=("Age", "first"),
                                      sex=("Sex", "first"))
    cov = pd.concat([pd.read_excel(io.BytesIO(read_bytes(k))) for k in ("cov_old", "cov_young")])
    cov = cov.set_index("Subject")
    cov["mwt"] = pd.to_numeric(cov["MWT"], errors="coerce")  # "-" is a missing score
    cov["dsst"] = pd.to_numeric(cov["Digit_symbol"], errors="coerce")
    info = info.join(cov[["mwt", "dsst"]], how="left")
    info.index.name = "subject"
    return info


def sample_summary(info, ids):
    x = info.loc[list(ids)]
    return dict(n=len(x), age_mean=x.age.mean(), age_sd=x.age.std(), male=int((x.sex == "male").sum()),
                female=int((x.sex == "female").sum()), mwt_mean=x.mwt.mean(), mwt_sd=x.mwt.std(),
                mwt_n=int(x.mwt.notna().sum()), dsst_mean=x.dsst.mean(), dsst_sd=x.dsst.std())


def _table1_distance(s, t):
    """Largest absolute difference between the values rounded to one decimal, as printed."""
    pairs = [(s["age_mean"], t["age"][0]), (s["age_sd"], t["age"][1]), (s["mwt_mean"], t["mwt"][0]),
             (s["mwt_sd"], t["mwt"][1]), (s["dsst_mean"], t["dsst"][0]), (s["dsst_sd"], t["dsst"][1])]
    return max(abs(round(a, 1) - b) for a, b in pairs)


def reconstruct_sample(info, group, candidates):
    """Rank every way of excluding participants from `candidates` down to the paper's n by how
    closely the remaining sample matches Table 1 (age, MWT and DSST, mean and SD, at the printed
    precision). Sex counts are reported, not used, as the older group's are reversed in the
    data (see the notebook). Returns a DataFrame sorted by distance."""
    t = TABLE1[group]
    k = len(candidates) - t["n"]
    rows = []
    for ex in itertools.combinations(sorted(candidates), k):
        ids = [s for s in candidates if s not in ex]
        s = sample_summary(info, ids)
        rows.append(dict(excluded=ex, distance=_table1_distance(s, t), **s))
    return pd.DataFrame(rows).sort_values(["distance", "excluded"]).reset_index(drop=True)


def cell_means(trials, timeouts="exclude"):
    """Per participant, feedback condition and block: accuracy and mean correct RT.

    Trials with RT < 100 ms are excluded (paper). Timeouts have RT 0 in the files, so the rule
    removes them (reading O5 (a)); timeouts="incorrect" keeps them as errors in the accuracy
    denominator (reading O5 (b)). Reaction times never include timeouts or errors."""
    t = trials
    keep_rt = t.rt >= RT_MIN_MS
    if timeouts == "exclude":
        acc_rows = t[keep_rt]
    elif timeouts == "incorrect":
        acc_rows = t[keep_rt | t.timeout]
    else:
        raise ValueError(timeouts)
    keys = ["subject", "group", "condition", "block"]
    acc = acc_rows.groupby(keys).acc.mean().rename("acc")
    rt = t[keep_rt & (t.acc == 1)].groupby(keys).rt.mean().rename("rt")
    return pd.concat([acc, rt], axis=1).reset_index()


def _orth_contrasts(k):
    """Orthonormal contrasts for a k-level factor (columns orthogonal to the constant)."""
    c = np.eye(k) - 1.0 / k
    u, s, _ = np.linalg.svd(c)
    return u[:, : k - 1]


def mixed_anova(df, dv, subject, between, within, ss_type=3):
    """Split-plot ANOVA with one two-level between factor and any crossed within factors.

    Returns one row per effect with F, df, uncorrected p, Greenhouse-Geisser epsilon and
    corrected p, Mauchly's p, partial eta squared and the sign of the between difference.
    ss_type=3: within main effects test the unweighted mean of the group means; ss_type=2:
    the grand mean over participants (weighted). Between and between x within terms are the
    same under both."""
    levels = {w: sorted(df[w].unique()) for w in within}
    wide = df.pivot_table(index=[subject, between], columns=within, values=dv)
    if wide.isna().any().any():
        raise ValueError("missing cells")
    cols = list(itertools.product(*[levels[w] for w in within]))
    wide = wide[cols] if len(within) > 1 else wide[[c[0] for c in cols]]
    Y = wide.to_numpy()
    g = wide.index.get_level_values(between).to_numpy()
    glev = sorted(np.unique(g))
    if len(glev) != 2:
        raise ValueError("one two-level between factor is supported")
    n1, n2 = (g == glev[0]).sum(), (g == glev[1]).sum()
    N = n1 + n2
    out = []
    # Between effect on participant means over all within cells
    K = Y.shape[1]
    z = Y.mean(1) * np.sqrt(K)
    m1, m2 = z[g == glev[0]].mean(), z[g == glev[1]].mean()
    sse = ((z[g == glev[0]] - m1) ** 2).sum() + ((z[g == glev[1]] - m2) ** 2).sum()
    ssh = (m1 - m2) ** 2 / (1 / n1 + 1 / n2)
    F = ssh / (sse / (N - 2))
    out.append(dict(effect=between, df1=1, df2=N - 2, F=F, p=stats.f.sf(F, 1, N - 2), eps=1.0,
                    p_GG=stats.f.sf(F, 1, N - 2), p_mauchly=np.nan, pes=ssh / (ssh + sse),
                    diff=(m1 - m2) / np.sqrt(K), diff_of=f"{glev[0]} - {glev[1]}"))
    # Within effects and their interaction with the between factor
    for r in range(1, len(within) + 1):
        for combo in itertools.combinations(range(len(within)), r):
            mats = []
            for i, w in enumerate(within):
                k = len(levels[w])
                mats.append(_orth_contrasts(k) if i in combo else np.ones((k, 1)) / np.sqrt(k))
            C = mats[0]
            for M in mats[1:]:
                C = np.kron(C, M)
            Z = Y @ C
            q = Z.shape[1]
            mu1, mu2 = Z[g == glev[0]].mean(0), Z[g == glev[1]].mean(0)
            E = np.vstack([Z[g == glev[0]] - mu1, Z[g == glev[1]] - mu2])
            S = E.T @ E
            sse = np.trace(S)
            df2 = (N - 2) * q
            eps = np.trace(S) ** 2 / (q * np.trace(S @ S)) if q > 1 else 1.0
            if q > 1:
                Wm = np.linalg.det(S) / (np.trace(S) / q) ** q
                dfe = N - 2
                chi = -(dfe - (2 * q * q + q + 2) / (6 * q)) * np.log(Wm)
                p_m = stats.chi2.sf(chi, q * (q + 1) / 2 - 1)
            else:
                p_m = np.nan
            name = " x ".join(within[i] for i in combo)
            if ss_type == 3:
                m = (mu1 + mu2) / 2
                ssh = (m @ m) / (0.25 * (1 / n1 + 1 / n2))
            else:
                m = Z.mean(0)
                ssh = N * (m @ m)
            F = (ssh / q) / (sse / df2)
            out.append(dict(effect=name, df1=q, df2=df2, F=F, p=stats.f.sf(F, q, df2), eps=eps,
                            p_GG=stats.f.sf(F, q * eps, df2 * eps), p_mauchly=p_m,
                            pes=ssh / (ssh + sse), diff=np.nan, diff_of=""))
            d = mu1 - mu2
            ssh = (d @ d) / (1 / n1 + 1 / n2)
            F = (ssh / q) / (sse / df2)
            out.append(dict(effect=f"{between} x {name}", df1=q, df2=df2, F=F, p=stats.f.sf(F, q, df2),
                            eps=eps, p_GG=stats.f.sf(F, q * eps, df2 * eps), p_mauchly=p_m,
                            pes=ssh / (ssh + sse), diff=np.nan, diff_of=""))
    res = pd.DataFrame(out)
    # Reading O4 (b): correct whenever the factor has more than two levels (eps < 1 only then);
    # reading O4 (a): correct only when Mauchly's p < 0.05.
    res["p_O4a"] = np.where(res.p_mauchly < 0.05, res.p_GG, res.p)
    res["p_O4b"] = res.p_GG
    return res


def paired(a, b):
    """Paired t-test a - b: t, df, p, d = mean difference / SD of differences."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    t, p = stats.ttest_rel(a, b)
    d = (a - b).mean() / (a - b).std(ddof=1)
    return dict(t=t, df=len(a) - 1, p=p, d=d, n=len(a))


def welch(a, b):
    """Welch t-test a - b with Welch-Satterthwaite df; d with the pooled SD."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    r = stats.ttest_ind(a, b, equal_var=False)
    va, vb = a.var(ddof=1) / len(a), b.var(ddof=1) / len(b)
    df = (va + vb) ** 2 / (va**2 / (len(a) - 1) + vb**2 / (len(b) - 1))
    sp = np.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2))
    return dict(t=r.statistic, df=df, p=r.pvalue, d=(a.mean() - b.mean()) / sp, n=(len(a), len(b)))


def student(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    r = stats.ttest_ind(a, b, equal_var=True)
    return dict(t=r.statistic, df=len(a) + len(b) - 2, p=r.pvalue, n=(len(a), len(b)))


def sample_results(trials, ids, timeouts="exclude"):
    """The numbers the behavioural claims are judged on, for one choice of participants: the
    accuracy and RT ANOVA effects (type III and II), the accuracy block steps within groups, the
    accuracy age differences per condition and block, the RT block steps (O1 (a)) and the RT
    condition effect per group (O1 (a)), all with uncorrected p. Used to show how the outcomes
    depend on which participants are excluded (the paper does not name them)."""
    d = cell_means(trials[trials.subject.isin(ids)], timeouts)
    out = {}
    for dv in ("acc", "rt"):
        for ss in (3, 2):
            a = mixed_anova(d, dv, "subject", "group", ["condition", "block"], ss_type=ss).set_index("effect")
            for e in a.index:
                out[(dv, "F", e, ss)] = a.loc[e, "F"]
                out[(dv, "p", e, ss)] = a.loc[e, "p"]
    for g in ("young", "old"):
        for c in ("strong", "weak"):
            w = d[(d.group == g) & (d.condition == c)].pivot(index="subject", columns="block", values="acc")
            for b in (1, 2, 3):
                r = paired(w[b], w[b + 1])
                out[("acc_step", g, c, b)] = (r["t"], r["p"])
    for c in ("strong", "weak"):
        for b in (1, 2, 3, 4):
            x = d[(d.condition == c) & (d.block == b)]
            r = welch(x[x.group == "old"].acc, x[x.group == "young"].acc)
            out[("acc_age", c, b)] = (r["t"], r["p"])
    w = d.pivot_table(index=["subject", "condition"], columns="block", values="rt")
    for b in (1, 2, 3):
        r = paired(w[b], w[b + 1])
        out[("rt_step", b)] = (r["t"], r["p"])
    for g in ("old", "young"):
        w = d[d.group == g].pivot_table(index=["subject", "block"], columns="condition", values="rt")
        r = paired(w.strong, w.weak)
        out[("rt_cond", g)] = (r["t"], r["p"], r["d"])
    return out
