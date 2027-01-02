"""Loading and measures for OPENNEURO:ds004350 (snapshot 2.0.0), the executive functioning battery of
Brandmeyer & Delorme (2020).

Where the choices come from ("M" and "O" numbers are those of claims/brandmeyer-2020.yaml):

- Correct responses are hits and true negatives (Table 1; M1). A response belongs to a letter when it
  comes before the next letter and within 1500 ms ("If no spacebar was pressed within 1500 ms of the
  stimulus presentation, a new stimulus was presented", Methods, N-back Task).
- Log reaction times are base 10 of milliseconds (O1), with no further cleaning (O2).
- The GLM has every factor and interaction, and subject nested in group (M1); sums of squares are
  type III on effect-coded factors, the default of Statistica, which the paper used.
- EEG cleaning is M2. The paper removed electrodes, epochs and ICA components by eye. The dataset holds
  the lists (code/sinfo_*_020717.m): bad channels, bad sample ranges and the scalp maps of the rejected
  components. They are used here, in place of the automatic stand-in the claims file expected (O8).
- A component is removed from its scalp map a and the data covariance C. The unmixing row of an ICA
  component with uncorrelated activations is a'pinv(C) / (a'pinv(C)a), so no new ICA is needed.
- Spectra (O6, standard choices): 1 s Hann windows, half overlapping, mean power over windows,
  10*log10, mean over 30-45 Hz. Removed electrodes are interpolated with spherical splines.
- Permutation test (O7): paired t, every sign flip (exact) within a group; for the group by session
  interaction, unpaired t on post minus pre with shuffled group labels. FDR is Benjamini-Hochberg.
"""
import io
import json
import re
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import pandas as pd
import scipy.io
import scipy.signal
import scipy.stats

DATASET, VERSION = "ds004350", "2.0.0"   # openneuro:ds004350/2.0.0
SEP = "_BDFdata_Testdata-Deci"
# 2-back recordings before training that are a copy of another participant's (see the notebook)
COPIES = {(7, "pre", "NB2"): 6, (12, "pre", "NB2"): 9}
# what is left of sub-012's own 2-back before training: 184 s saved as a MATLAB file, and a 77 s BDF file
OWN_12 = ("sourcedata/GE/GE1_NB2_1BDFdata_Testdata-Deci.bdf", "sourcedata/GE/GE1_NB2_1_BDFdata_Testdata-Deci.bdf")
FS = 256


# ---------------------------------------------------------------- reading
def list_files(tag=VERSION):
    """{path: file record} of a snapshot, from OpenNeuro's GraphQL API."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size directory id urls } } }' % (DATASET, tag))
    r = urllib.request.Request("https://openneuro.org/crn/graphql",
                               json.dumps({"query": q}).encode(), {"Content-Type": "application/json"})
    with urllib.request.urlopen(r, timeout=120) as f:
        files = json.load(f)["data"]["snapshot"]["files"]
    return {x["filename"]: x for x in files if not x["directory"]}


def fetch(rec, start=None, stop=None, tries=5):
    """Bytes of a file (or a byte range of it) at its pinned address, kept in memory."""
    for k in range(tries):
        try:
            h = {} if start is None else {"Range": f"bytes={start}-{stop - 1}"}
            with urllib.request.urlopen(urllib.request.Request(rec["urls"][0].replace(" ", "%20"), headers=h),
                                        timeout=120) as f:
                b = f.read()
            if start is None and len(b) != rec["size"]:
                raise OSError("short read")
            return b
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def path(sub, ses, task, suffix="eeg.set"):
    return f"sub-{sub:03d}/ses-{ses}/eeg/sub-{sub:03d}_ses-{ses}_task-{task}_{suffix}"


def groups(files):
    p = pd.read_csv(io.BytesIO(fetch(files["participants.tsv"])), sep="\t")
    return {int(s[4:]): {"FB": "NF", "S": "sham"}[g] for s, g in zip(p.participant_id, p.group)}


def all_events(files):
    """{(sub, ses, task): events table} for the 240 recordings."""
    keys = [(s, e, t) for s in range(1, 25) for e in ("pre", "post") for t in ("NB1", "NB2", "NB3", "SART", "LG")]
    def one(k):
        return pd.read_csv(io.BytesIO(fetch(files[path(*k, "events.tsv")])), sep="\t")
    with ThreadPoolExecutor(16) as p:
        return dict(zip(keys, p.map(one, keys)))


def bdf_header(files, name):
    """Recording date, time, records and rate in the header of a source BDF file."""
    b = fetch(files[name], 0, 256)
    return dict(file=name.split("/")[-1], date=b[168:176].decode("latin1"), time=b[176:184].decode("latin1"),
                records=int(b[236:244]), channels=int(b[252:256]), checksum=files[name]["id"][-70:-50])


def _codes_to_events(sample, code):
    """An events table like the dataset's, from trigger codes (1 to 4 letters A to D, 8 the space bar; code/tasks/nback.m)."""
    value = np.array([dict(zip("1234", "ABCD")).get(str(c), "rt" if str(c) == "8" else "") for c in code])
    ok = value != ""
    return pd.DataFrame(dict(value=value[ok], sample=np.asarray(sample, float)[ok], response_type=None, stimulus=None))


def mat_struct(rec):
    """The EEGLAB structure of a source file that is named .bdf but is a MATLAB file."""
    return scipy.io.loadmat(io.BytesIO(fetch(rec)), squeeze_me=True, struct_as_record=False)["EEG"]


def mat_events(eeg):
    return _codes_to_events([e.latency for e in eeg.event], [e.type for e in eeg.event])


def bdf_events(rec):
    """Events from the trigger (last) channel of a small source BDF file with 1 s records at 256 Hz."""
    b = fetch(rec)
    n = int(b[252:256])
    d = np.frombuffer(b[256 * (n + 1):], np.uint8)
    d = d[:len(d) // (n * FS * 3) * n * FS * 3].reshape(-1, n, FS, 3)[:, -1].reshape(-1, 3)
    code = d[:, 0].astype(int)
    on = np.flatnonzero((np.diff(code, prepend=code[0]) != 0) & (code > 0))
    return _codes_to_events(on + 1, code[on])


# ---------------------------------------------------------------- trials
def nback_trials(ev, nback, limit=1500.0):
    """One row per letter: target, answered, rt (ms), from the event codes and times alone."""
    v = ev["value"].astype(str).to_numpy()
    t = ev["sample"].to_numpy(float) / FS * 1000
    stim = np.flatnonzero(np.isin(v, list("ABCD")))
    letters = v[stim]
    target = np.zeros(len(stim), bool)
    target[nback:] = letters[nback:] == letters[:-nback]
    end = np.append(t[stim[1:]], np.inf)
    rts = t[v == "rt"]
    j = np.searchsorted(rts, t[stim])
    first = np.append(rts, np.inf)[j]
    rt = np.where(first < end, first - t[stim], np.nan)
    if limit:
        rt = np.where(rt <= limit, rt, np.nan)
    d = pd.DataFrame(dict(sample=ev["sample"].to_numpy()[stim], target=target, rt=rt, answered=np.isfinite(rt),
                          stored=ev["response_type"].to_numpy()[stim], stored_target=ev["stimulus"].to_numpy()[stim] == "target"))
    d["hit"] = d.target & d.answered
    d["true_negative"] = ~d.target & ~d.answered
    d["correct"] = d.hit | d.true_negative
    return d


def sart_trials(ev):
    """One row per digit: is it a 3 (no-go), answered, rt (ms), correct."""
    v = ev["value"].astype(str).to_numpy()
    t = ev["sample"].to_numpy(float) / FS * 1000
    stim = np.flatnonzero(np.isin(v, ["target", "nontarget"]))
    nxt = np.append(v[1:], "")[stim]
    rt = np.where(nxt == "rt", np.append(t[1:], np.nan)[stim] - t[stim], np.nan)
    d = pd.DataFrame(dict(sample=ev["sample"].to_numpy()[stim], nogo=v[stim] == "target", rt=rt))
    d["answered"] = np.isfinite(rt)
    d["correct"] = d.nogo != d.answered
    return d


def lg_trials(ev):
    """One row per compound letter: attended level (from the response code), congruency, rt (ms), correct."""
    v = ev["value"].astype(str).to_numpy()
    t = ev["sample"].to_numpy(float) / FS * 1000
    stim = np.flatnonzero(np.char.startswith(v.astype("U"), "large"))
    nxt = np.append(v[1:], "")[stim]
    ok = np.char.startswith(nxt.astype("U"), "response")
    d = pd.DataFrame(dict(sample=ev["sample"].to_numpy()[stim], large=[x[5] for x in v[stim]], small=[x[-1] for x in v[stim]]))
    d["level"] = pd.Series([("global" if "Large" in n else "local") if o else None for n, o in zip(nxt, ok)], dtype=object)
    d["level"] = d.level.ffill().bfill()
    d["congruent"] = d.large == d.small
    d["answered"] = ok
    d["rt"] = np.where(ok, np.append(t[1:], np.nan)[stim] - t[stim], np.nan)
    want = np.where(d.level == "global", d.large, d.small)
    d["correct"] = ok & (np.array([n[-1:] for n in nxt]) == want)
    return d


# ---------------------------------------------------------------- GLM
class GLM:
    """Least squares with effect-coded factors, all their interactions, and subject nested in group."""

    def __init__(self, d, y, factors, subject="sub", group="group"):
        self.levels = {f: sorted(d[f].unique()) for f in factors}
        self.factors, self.group = factors, group
        n = len(d)
        cols, self.slices = [np.ones((n, 1))], {"1": slice(0, 1)}
        k = 1
        for m in sorted(range(1, 2 ** len(factors)), key=lambda m: (bin(m).count("1"), m)):
            fs = [f for i, f in enumerate(factors) if m >> i & 1]
            X = np.ones((n, 1))
            for f in fs:
                C = self._code(d[f].to_numpy(), self.levels[f])
                X = (X[:, :, None] * C[:, None, :]).reshape(n, -1)
            cols.append(X)
            self.slices[":".join(fs)] = slice(k, k + X.shape[1])
            k += X.shape[1]
        S = []
        for g in self.levels[group]:
            subs = sorted(d.loc[d[group] == g, subject].unique())
            inn = (d[group] == g).to_numpy()
            C = np.zeros((n, len(subs) - 1))
            C[inn] = self._code(d[subject].to_numpy()[inn], subs)
            S.append(C)
        cols.append(np.hstack(S))
        self.slices["subject"] = slice(k, k + cols[-1].shape[1])
        self.X, self.y = np.hstack(cols), d[y].to_numpy(float)
        self.XtXi = np.linalg.inv(self.X.T @ self.X)
        self.b = self.XtXi @ self.X.T @ self.y
        r = self.y - self.X @ self.b
        self.dfe = n - self.X.shape[1]
        self.sse = float(r @ r)
        self.mse = self.sse / self.dfe

    @staticmethod
    def _code(v, levels):
        C = np.zeros((len(v), len(levels) - 1))
        for i, l in enumerate(levels[:-1]):
            C[v == l, i] = 1
        C[v == levels[-1]] = -1
        return C

    def ss(self, term):
        s = self.slices[term]
        b = self.b[s]
        return float(b @ np.linalg.solve(self.XtXi[s, s], b)), len(b)

    def table(self):
        rows = []
        for t in self.slices:
            if t == "1":
                continue
            ss, df = self.ss(t)
            F = ss / df / self.mse
            rows.append(dict(effect=t, df=df, dfe=self.dfe, F=F, p=scipy.stats.f.sf(F, df, self.dfe),
                             partial_eta2=ss / (ss + self.sse)))
        return pd.DataFrame(rows).set_index("effect")

    def group_over_subjects(self):
        """F for group with subjects nested in group as the error term."""
        a, da = self.ss(self.group)
        b, db = self.ss("subject")
        F = a / da / (b / db)
        return F, da, db, scipy.stats.f.sf(F, da, db)

    def contrast(self, a, b):
        """Difference of two marginal means, each given as {factor: level}, by the GLM's error term."""
        def row(c):
            v = np.zeros(self.X.shape[1])
            v[0] = 1
            for t, s in self.slices.items():
                fs = t.split(":")
                if t in ("1", "subject") or any(f not in c for f in fs):
                    continue
                x = np.ones(1)
                for f in fs:
                    x = np.outer(x, self._code(np.array([c[f]]), self.levels[f])[0]).ravel()
                v[s] = x
            return v
        L = row(a) - row(b)
        est = float(L @ self.b)
        t = est / np.sqrt(self.mse * (L @ self.XtXi @ L))
        return est, t, 2 * scipy.stats.t.sf(abs(t), self.dfe)


# ---------------------------------------------------------------- the authors' cleaning lists
def cleaning_lists(files):
    """{(sub, ses, task): bad channels, bad sample ranges, maps of rejected components}, from code/sinfo_*."""
    out = {}
    for kind in ("NB", "SART", "LG"):
        txt = fetch(files[f"code/sinfo_{kind}_020717.m"]).decode("utf8", "replace")
        per = 6 if kind == "NB" else 2
        for i, e in enumerate(re.split(r"sInfo\(end\+1\)", txt)[1:]):
            d = {m[1]: m[2] for m in re.finditer(r"sInfo\(end\)\.(\w+)\s*=\s*(.*?);\s*(?=\n|\r|$|%)", e, re.S)}
            maps = [np.array(r.split(), float) for r in re.sub(r"[\[\]{}]", "", d.get("bad_comps", "")).split(";") if r.strip()]
            rng = [(int(a), int(b)) for a, b in re.findall(r"(\d+)[ ,]+(\d+)", d.get("bad_data", "")) if int(b) > int(a)]
            task = "NB" + d["nbackcond"].strip("' ") if kind == "NB" else kind
            out[i // per + 1, d["session"].strip("' "), task] = dict(
                name=d["name"].strip("' "), group=d["group"].strip("' "),
                bad={b.strip() for b in re.findall(r"'(.*?)'", d.get("bad_channels", ""))}, ranges=rng, maps=maps)
    return out


# ---------------------------------------------------------------- EEG
BANDS = {"gamma": (30, 45), "theta": (3.5, 6.5), "alpha": (9, 10), "beta": (12, 18)}
_SOS = scipy.signal.ellip(6, 0.1, 40, 1.0, "highpass", fs=FS, output="sos")   # M2: 1 Hz, elliptic, order 6


def read_set(rec):
    """Data (channels x samples, microvolts), channel names and unit-sphere positions of a .set file."""
    m = scipy.io.loadmat(io.BytesIO(fetch(rec)), squeeze_me=True, struct_as_record=False,
                         variable_names=["data", "chanlocs", "srate"])
    xyz = np.array([[c.X, c.Y, c.Z] for c in m["chanlocs"]], float)
    return m["data"], [c.labels for c in m["chanlocs"]], xyz / np.linalg.norm(xyz, axis=1)[:, None], float(m["srate"])


def map_checks(maps, xyz):
    """Does the listed channel order fit the maps? Each electrode's value is predicted from the others by spherical
    splines; the correlation of predicted and listed values, for the order used and for the map moved by one channel."""
    A = np.array(maps).T
    W = np.zeros((len(xyz), len(xyz)))
    for i in range(len(xyz)):
        o = np.arange(len(xyz)) != i
        W[i, o] = spline_matrix(xyz[o], xyz[i:i + 1])[0]
    r = lambda M: [float(np.corrcoef(a, b)[0, 1]) for a, b in zip(M.T, (W @ M).T)]
    return r(A), r(np.roll(A, 1, axis=0))


def spline_matrix(src, dst, m=4, n=50, lam=1e-5):
    """Spherical spline interpolation (Perrin et al. 1989): values at dst = matrix @ values at src."""
    k = np.arange(1, n + 1)
    coef = np.r_[0, (2 * k + 1) / (k * (k + 1.0)) ** m] / (4 * np.pi)
    g = lambda a, b: np.polynomial.legendre.legval(np.clip(a @ b.T, -1, 1), coef)
    N = len(src)
    A = np.block([[g(src, src) + lam * np.eye(N), np.ones((N, 1))], [np.ones((1, N)), np.zeros((1, 1))]])
    return (np.hstack([g(dst, src), np.ones((len(dst), 1))]) @ np.linalg.inv(A))[:, :N]


def remove_components(X, maps, keep):
    """Subtract components known by their scalp maps (rows of maps), unmixed with the covariance of X[:, keep]."""
    A = np.array(maps).T
    Ci = np.linalg.pinv(np.cov(X[:, keep]), rcond=1e-10, hermitian=True)
    return X - A @ (np.linalg.solve(A.T @ Ci @ A, A.T @ Ci) @ X)


def blink_map(X, names, keep):
    """Stand-in when the authors' maps are missing or do not fit the channels: the map of the frontal blink."""
    f = X[[names.index(c) for c in ("Fp1", "Fpz", "Fp2", "AF7", "AF8", "AF3", "AF4") if c in names]].mean(0)
    f = f - f[keep].mean()
    on = keep & (np.abs(f) > 3 * 1.4826 * np.median(np.abs(f[keep])))
    return [X[:, on] @ f[on] / (f[on] @ f[on])]


def spectra(X, starts):
    """Mean power spectrum (1 Hz bins) over 1 s Hann windows at the given first samples."""
    w = scipy.signal.windows.hann(FS, sym=False)
    P = np.zeros((X.shape[0], FS // 2 + 1))
    for c in np.array_split(np.asarray(starts), max(1, len(starts) // 200)):
        seg = X[:, c[:, None] + np.arange(FS)]
        seg = seg - seg.mean(-1, keepdims=True)
        P += (np.abs(np.fft.rfft(seg * w, axis=-1)) ** 2).sum(1)
    return 2 * P / (FS * (w ** 2).sum()) / len(starts)


def band_db(P):
    f = np.arange(P.shape[1])
    return {b: 10 * np.log10(P[:, (f >= lo) & (f <= hi)]).mean(1) for b, (lo, hi) in BANDS.items()}


def eeg_measures(job):
    """Band power per electrode of one recording, under each time range, with and without component removal."""
    rec, key, trials, clean = job
    X, names, xyz, fs = read_set(rec["like"] if "like" in rec else rec)
    if "like" in rec:             # sub-012's own 2-back: Biosemi order A1 to B32, the order of the .set files
        m = mat_struct(rec)
        X, fs = m.data[:64], float(m.srate)
    assert fs == FS and X.shape[0] == 64
    out = dict(key=key, seconds=X.shape[1] / FS, raw_mean=float(np.median(np.abs(X.mean(1)))),
               raw_ref=float(np.median(np.abs(X.mean(0)))))
    good = np.array([n not in clean["bad"] for n in names])
    gn = [n for n in names if n not in clean["bad"]]
    X = X[good].astype(float)
    X -= X.mean(1, keepdims=True)
    X -= X.mean(0)
    X = scipy.signal.sosfiltfilt(_SOS, X, axis=1)
    X -= X.mean(0)
    keep = np.ones(X.shape[1], bool)
    for a, b in clean["ranges"]:
        keep[max(a - 1, 0):b] = False
    task = key[2]
    s = trials["sample"].to_numpy(int) - 1
    step = np.diff(s, append=s[-1] + FS)
    # windows: (a) the whole task; (b) each trial from onset (2-back 0-1.5 s, as O5; other tasks 0-1 s); (c) correct trials
    csum = np.r_[0, np.cumsum(~keep)]
    clear = lambda st: st[(st >= 0) & (st + FS <= X.shape[1]) & (csum[np.clip(st + FS, 0, len(keep))] == csum[np.clip(st, 0, len(keep))])]
    off = (0, FS // 2) if task.startswith("NB") else (0,)
    win = {"a": clear(np.arange(s[0], min(s[-1] + 2 * FS, X.shape[1]) - FS, FS // 2)),
           "b": clear(np.concatenate([s + o for o in off])),
           "c": clear(np.concatenate([s[trials["correct"].to_numpy()] + o for o in off]))}
    fits = len(clean["maps"]) > 0 and all(len(m) == len(gn) for m in clean["maps"])
    Y = remove_components(X, clean["maps"] if fits else blink_map(X, gn, keep), keep)
    if fits:
        out["map_r"], out["map_r_moved"] = map_checks(clean["maps"], xyz[good])
        A = np.array(clean["maps"]).T
        act = np.linalg.lstsq(A, (X - Y)[:, keep], rcond=None)[0]     # time courses of the removed components
        front = X[[gn.index(c) for c in ("Fp1", "Fpz", "Fp2", "AF7", "AF8") if c in gn]][:, keep].mean(0)
        out["front_r"] = [float(abs(np.corrcoef(a, front)[0, 1])) for a in act]
        out["maps"] = [(gn, m) for m in clean["maps"]]
    I = np.eye(64)[:, good]
    I[~good] = spline_matrix(xyz[good], xyz[~good])
    for lab, Z in (("ica", Y), ("noica", X)):
        Z = I @ Z
        for r, st in win.items():
            if lab == "noica" and r != "a":
                continue
            P = spectra(Z, st)
            out[lab, r] = band_db(P)
            if r == "a" and task == "NB2":
                out["spectrum", lab] = (10 * np.log10(P[:, 1:101])).astype(np.float32)    # 1 to 100 Hz
        if lab == "ica":
            # evoked response, for the check of the clock: -0.2 to 1 s, 1-30 Hz, by answered or not
            B = scipy.signal.sosfiltfilt(scipy.signal.butter(4, 30, fs=FS, output="sos"), Z, axis=1)
            t = np.arange(-51, 257)
            ok = (s + t[0] >= 0) & (s + t[-1] < X.shape[1])
            ok[ok] &= np.array([keep[i + t[0]:i + t[-1]].all() for i in s[ok]])
            for v in (True, False):
                u = s[ok & (trials["answered"].to_numpy() == v)]
                e = B[:, u[:, None] + t].mean(1) if len(u) else np.full((64, len(t)), np.nan)
                out["erp", v] = (e - e[:, :51].mean(1, keepdims=True)).astype(np.float32)
                out["nerp", v] = len(u)
    out.update(names=names, xyz=xyz, n_bad=int((~good).sum()), n_maps=len(clean["maps"]), maps_fit=fits,
               lost=float((~keep).mean()), windows={r: len(v) for r, v in win.items()},
               blink=float(np.std(Y[gn.index("AF3") if "AF3" in gn else 0][keep]) / np.std(X[gn.index("AF3") if "AF3" in gn else 0][keep])))
    return out


# ---------------------------------------------------------------- permutation tests
def paired_permutation(D, chunk=4096):
    """Paired t of each column of D (subjects x electrodes) and its two-sided p over every sign flip."""
    n = len(D)
    ss = (D ** 2).sum(0)
    tval = lambda m: m / np.sqrt((ss / n - m ** 2) / (n - 1))   # the sum of squares does not change with signs
    t0 = tval(D.mean(0))
    signs = 1 - 2 * ((np.arange(2 ** n)[:, None] >> np.arange(n)) & 1)
    T = tval(signs @ D / n)
    return t0, (np.abs(T) >= np.abs(t0) - 1e-9).mean(0)


def unpaired_permutation(a, b, rng, n_perm=20000):
    """Two-sample t of each column and its two-sided p over shuffled group labels."""
    Z, na, nb = np.vstack([a, b]), len(a), len(b)
    tot, tot2 = Z.sum(0), (Z ** 2).sum(0)
    def tval(sa):
        ma, mb = sa / na, (tot - sa) / nb
        s2 = (tot2 - na * ma ** 2 - nb * mb ** 2) / (na + nb - 2)
        return (ma - mb) / np.sqrt(s2 * (1 / na + 1 / nb))
    t0 = tval(a.sum(0))
    pick = np.argsort(rng.random((n_perm, na + nb)), axis=1)[:, :na]
    L = np.zeros((n_perm, na + nb))
    np.put_along_axis(L, pick, 1, axis=1)
    return t0, (1 + (np.abs(tval(L @ Z)) >= np.abs(t0) - 1e-9).sum(0)) / (1 + n_perm)


def fdr(p):
    """Benjamini-Hochberg corrected p-values."""
    return scipy.stats.false_discovery_control(p)


def evoked_lag(E, w=(15, 160), lags=range(-60, 76)):
    """Shift (ms) that best aligns each recording's evoked response with the mean of the others, over all
    electrodes and about 60-620 ms after onset, and the correlation at that shift and at none."""
    E = E - E.mean(1, keepdims=True)
    E = E / E.std(axis=(1, 2), keepdims=True)
    a, b, out = 51 + w[0], 51 + w[1], []
    for i in range(len(E)):
        g = (E.sum(0) - E[i])[:, a:b]
        g = g - g.mean(1, keepdims=True)
        c = []
        for l in lags:
            y = E[i][:, a + l:b + l]
            y = y - y.mean(1, keepdims=True)
            c.append((g * y).sum() / np.sqrt((g ** 2).sum() * (y ** 2).sum()))
        c = np.array(c)
        out.append((lags[int(c.argmax())] / FS * 1000, c.max(), c[list(lags).index(0)]))
    return np.array(out)
