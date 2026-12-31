"""Loading and measures for OpenNeuro ds005863 (Isbell et al. 2024), auditory and visual oddball.

Everything is read from the pinned snapshot 2.0.0 into memory. Where a parameter comes from:

- "criterion": the claim's criterion in claims/isbell-2024.yaml, which cites the Methods and the OSF scripts.
- "erp files": the paper's averaged .erp files on OSF, whose history records the calls that made them.
- "code": the paper's scripts on OSF (https://osf.io/43h75/), read for a detail the criterion names but
  does not spell out. The script is named beside the parameter.
- "assumption" / "standard choice": said where it is made.

One recording is processed by `process`, which returns per-trial numbers (window means, artifact measures,
responses), so that every reading of trial selection and artifact channels is applied afterwards, cheaply.
"""
import io
import json
import os
import time
import warnings
import zlib
from types import SimpleNamespace

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import mne
import numpy as np
import pandas as pd
import requests
from scipy.signal import firwin, oaconvolve

mne.set_log_level("ERROR")

DATASET, VERSION = "ds005863", "2.0.0"
PAPER = "isbell-2024"
OSF_TABLE = "https://osf.io/download/xkmzt/?version=1"  # ChildhoodSESAdultERPs_FinalDataset.csv
OSF_SHA256_START = "474912a73348"
FS = 500

CHANNELS = ("Fp1 Fz F3 F7 HEL FC5 FC1 C3 T7 LM CP5 CP1 Pz P3 P7 O1 Oz O2 P4 P8 RM CP6 CP2 C4 HER VER "
            "FC6 FC2 F4 F8 Fp2").split()
EYE, MASTOID = ["HEL", "HER", "VER"], ["LM", "RM"]
SCALP = [c for c in CHANNELS if c not in EYE + MASTOID]          # 26 recorded scalp channels
PRE_ICA = [c for c in SCALP if c not in ("Fp1", "Fp2")]          # criterion, step 3
CLUSTER = {"auditory": ["Fz", "F3", "F4", "FC1", "FC2", "C3", "C4"], "visual": ["Pz", "P3", "P4"]}
WINDOW = {"auditory": (125, 225), "visual": (300, 600)}          # ms, criterion
# The 19 channels the paper tested for artifacts, as the processing history in its .erp files on OSF records them
# (pop_artextval and pop_artmwppth, 'Channel', [2 3 6:8 11:14 16:19 22:24 27:29]); see read_erpsets.
TESTED = "Fz F3 FC5 FC1 C3 CP5 CP1 Pz P3 O1 Oz O2 P4 CP6 CP2 C4 FC6 FC2 F4".split()
CODE_BAD = {"COCOA_033": "C3", "COCOA_052": "C4", "COCOA_076": "Fz", "COCOA_079": "FC1"}  # IDEA_MMN_08_6
TIMES = np.arange(-100, 400) * 1000 / FS                         # 500 samples, -200 to 798 ms
IX = {c: i for i, c in enumerate(CHANNELS)}


def seed(claim, extra=0):
    return zlib.crc32(f"{PAPER}/{claim}".encode()) + extra


# ---------------------------------------------------------------- archive
def _get(url, tries=6):
    for i in range(tries):
        try:
            r = requests.get(url, timeout=120)
            if r.ok:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(2 ** i)
    raise RuntimeError(f"could not read {url}")


def list_files():
    """The snapshot's files: name -> size, id (checksum) and pinned url."""
    q = ('{snapshot(datasetId:"%s",tag:"%s"){files(recursive:true){filename size directory id urls}}}'
         % (DATASET, VERSION))
    for i in range(6):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        if r.ok and r.json().get("data"):
            break
        time.sleep(2 ** i)
    return {f["filename"]: dict(size=f["size"], id=f["id"], url=f["urls"][0])
            for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def read_tsv(files, name):
    return pd.read_csv(io.BytesIO(_get(files[name]["url"])), sep="\t")


def read_osf_table():
    """The paper's analysis table on OSF, for its participant ids and exclusion flags."""
    import hashlib
    b = _get(OSF_TABLE)
    digest = hashlib.sha256(b).hexdigest()
    assert digest.startswith(OSF_SHA256_START), digest
    return pd.read_csv(io.BytesIO(b), encoding="utf-8-sig"), digest


def read_erpsets():
    """The paper's averaged .erp files on OSF, one per participant and task, read for what they record of the
    paper's own processing: the bins, the channels tested for artifacts, and the trials accepted. Their
    amplitudes and errors are set beside the ones computed here and enter no outcome. Returns a table with one
    row per file and the sha256 over all files in the order of their names."""
    import hashlib
    import re
    from concurrent.futures import ThreadPoolExecutor
    from scipy.io import loadmat
    api = "https://api.osf.io/v2/nodes/43h75/files/osfstorage/"

    def ls(url):
        while url:
            j = json.loads(_get(url))
            yield from j["data"]
            url = j["links"].get("next")

    def walk(url):
        for d in ls(url):
            if d["attributes"]["kind"] == "folder":
                yield from walk(d["relationships"]["files"]["links"]["related"]["href"])
            elif d["attributes"]["name"].endswith(".erp"):
                yield d["attributes"]["name"], d["links"]["download"]

    names = sorted(walk(api))
    with ThreadPoolExecutor(8) as ex:
        blobs = list(ex.map(lambda f: _get(f[1]), names))
    rows = []
    for (name, _), b in zip(names, blobs):
        E = loadmat(io.BytesIO(b), squeeze_me=True, struct_as_record=False)["ERP"]
        text = "\n".join(str(h) for h in E.history)
        spec = re.search(r"pop_artextval\( EEG , 'Channel', \[([^\]]*)\]", text).group(1)
        ch = [i for p in spec.split() for i in (range(int(p.split(":")[0]), int(p.split(":")[-1]) + 1))]
        task = "auditory" if "TONE" in name else "visual"
        rare, freq = (0, 1) if task == "auditory" else (2, 3)      # visual: the bins of correct trials
        a, b2 = WINDOW[task]
        w = (np.asarray(E.times) >= a) & (np.asarray(E.times) <= b2)
        labels = [str(c.labels) for c in E.chanlocs]
        row = dict(ID=name.rsplit("_", 1)[0], task=task, bins=" | ".join(str(s).strip() for s in E.bindescr),
                   tested=" ".join(labels[i - 1] for i in ch), n_freq=int(E.ntrials.accepted[freq]),
                   n_rare=int(E.ntrials.accepted[rare]))
        dq = E.dataquality[2]                                      # ERPLAB's aSME in windows of 100 ms
        k = [i for i, (s, e) in enumerate(np.atleast_2d(dq.times)) if s >= a - 25 and e <= b2 + 25 and s < b2]
        for c in (*CLUSTER[task], "Cluster"):
            for lab, bin_ in (("freq", freq), ("rare", rare)):
                i = labels.index(c)
                row[f"amp_{lab}_{c}"] = float(E.bindata[i, w, bin_].mean())
                row[f"sem_{lab}_{c}"] = float(E.binerror[i, w, bin_].mean())
                row[f"asme100_{lab}_{c}"] = float(dq.data[i][k][:, bin_].mean())
        row["wave"] = np.stack([E.bindata[labels.index("Cluster"), ::5, b] for b in (freq, rare)])
        rows.append(row)
    return pd.DataFrame(rows), hashlib.sha256(b"".join(blobs)).hexdigest()


# ---------------------------------------------------------------- questionnaire
YEARS = {  # Appendix A of S1 Text; keys are the starts of the dataset's lower-case labels
    "less than 1st grade": 0, "1st, 2nd, 3rd, or 4th grade": 4, "5th or 6th grade": 6, "7th or 8th grade": 8,
    "9th grade": 9, "10th grade": 10, "11th grade": 11, "12th grade, no diploma": 11,
    "high school graduate": 12, "some college credit": 13, "1 or more years of college": 13,
    "associate degree": 14, "bachelor's degree": 16, "master's degree": 18, "professional school degree": 19,
    "doctorate degree": 20}


def years(label):
    if not isinstance(label, str):
        return np.nan
    hit = [v for k, v in YEARS.items() if label.strip().lower().startswith(k)]
    if len(hit) != 1:
        raise ValueError(label)
    return float(hit[0])


def questionnaire(P):
    """Age, gender, education and childhood SES per participant.

    parent_edu: the highest level of any reported parent or legal guardian (Methods, Objective childhood
    family SES). Siblings and cousins are not parents or guardians and are left out. parent_edu_all counts
    every adult listed.
    """
    out = P[["participant_id", "IDEAID", "Date"]].copy()
    out["age"] = P.Age
    out["gender"] = P.Gender.str.strip().str.lower().map({"female": 0.0, "male": 1.0})  # Table 2 note
    out["own_edu"] = P.Highest_Edu.map(years)
    edu = np.array([[years(v) for v in P[f"Adult{k}_Edu"]] for k in range(1, 5)]).T
    who = np.array([[str(v).lower() for v in P[f"Adult{k}"]] for k in range(1, 5)]).T
    peer = np.char.find(who.astype(str), "sister") >= 0
    peer |= np.char.find(who.astype(str), "brother") >= 0
    peer |= np.char.find(who.astype(str), "cousin") >= 0
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        out["parent_edu"] = np.nanmax(np.where(peer, np.nan, edu), axis=1)
        out["parent_edu_all"] = np.nanmax(edu, axis=1)
    out["ses"] = P.Subjective_SES.astype(float)
    out["wrong_adults"] = [any("not usable" in w for w in row) for row in who]
    return out


# ---------------------------------------------------------------- events
def trials(ev, task):
    """One row per analysed stimulus: sample, rare, and for the visual task the response."""
    v = ev["value"].astype(str).str.replace(" ", "", regex=False).to_numpy()
    s = ev["sample"].to_numpy().astype(int)
    if task == "auditory":
        keep = np.isin(v, ["S70", "S80"])                       # the 15 opening tones are S180
        tone = np.isin(v, ["S70", "S80", "S180"])
        prev, last = np.array([""] * len(v), dtype=object), ""
        for i in range(len(v)):
            prev[i] = last
            if tone[i]:
                last = v[i]
        return pd.DataFrame(dict(sample=s[keep], rare=v[keep] == "S70", after_rare=prev[keep] == "S70"))
    stim = np.array([len(x) == 3 and x[1] in "12345" and x[2] in "12345" for x in v])
    rows = []
    for i in np.flatnonzero(stim):
        code, rt = "", np.nan
        for j in range(i + 1, len(v)):
            if stim[j]:
                break
            if v[j] in ("S201", "S202"):
                # response times count from the stimulus code after its 20 ms shift (criterion)
                code, rt = v[j], (s[j] - s[i]) * 1000 / FS - 20
                break
        rows.append((s[i], v[i][1] == v[i][2], v[i][1], code, rt))
    d = pd.DataFrame(rows, columns=["sample", "rare", "block", "response", "rt"])
    return d.iloc[practice(d):].reset_index(drop=True)


def practice(d):
    """Number of practice trials at the start: the first run of trials before the first long break, when that
    run has 10 trials (criterion: 10 practice trials come first). Some files start after the practice."""
    gap = np.flatnonzero(np.diff(d["sample"].to_numpy()) > 3 * FS)
    return 10 if len(gap) and gap[0] == 9 else 0


# ---------------------------------------------------------------- continuous data
def read_eeg(files, stem):
    """31 channels x samples in uV, referenced to Cz as recorded."""
    hdr = _get(files[stem + "_eeg.vhdr"]["url"]).decode("utf-8", "replace")
    info = [l.split("=", 1)[1].split(",") for l in hdr.split("[Channel Infos]")[1].split("[")[0].splitlines()
            if l.startswith("Ch")]
    assert [i[0] for i in info] == CHANNELS and "IEEE_FLOAT_32" in hdr and "SamplingInterval=2000" in hdr
    assert all(i[3].strip() in ("µV", "uV") for i in info)
    x = np.frombuffer(_get(files[stem + "_eeg.eeg"]["url"]), "<f4").reshape(-1, len(CHANNELS)).T
    return x.astype(np.float64) * np.array([float(i[2]) for i in info])[:, None]


def bandpass(x, kind):
    """0.1 to 40 Hz Hamming FIR of pop_eegfiltnew: transition band 0.1 Hz, order 16500 at 500 Hz.
    'methods': 0.1 and 40 Hz are the -6 dB points. 'code': they are passband edges, -6 dB at 0.05 and 40.05."""
    cut = {"methods": (0.1, 40.0), "code": (0.05, 40.05)}[kind]
    h = firwin(16501, cut, fs=FS, window="hamming", pass_zero=False)
    n = len(h) // 2
    pad = np.concatenate([np.repeat(x[:, :1], n, 1), x, np.repeat(x[:, -1:], n, 1)], axis=1)
    return oaconvolve(pad, h[None], mode="valid", axes=1)


def _sliding_p2p(x, win, step):
    starts = np.arange(0, x.shape[-1] - win + 1, step)
    return starts, np.stack([np.ptp(x[..., s:s + win], axis=-1) for s in starts], -1)


def clean_for_ica(x, samples):
    """Samples kept for ICA (criterion, step 3): no-event stretches and 300 uV windows removed."""
    n = x.shape[1]
    keep = np.ones(n, bool)
    s = np.unique(samples)
    buf, gap = 3 * FS, 6 * FS
    edges = np.concatenate([[-buf], s, [n + buf]])
    for a, b in zip(edges[:-1], edges[1:]):
        if b - a >= gap:
            keep[max(a + buf, 0):max(b - buf, 0)] = False
    y = x[[IX[c] for c in PRE_ICA]][:, keep]
    starts, p2p = _sliding_p2p(y, 250, 25)
    over = p2p > 300
    lost = np.zeros((len(PRE_ICA), y.shape[1]), bool)
    for c, k in zip(*np.nonzero(over)):
        lost[c, starts[k]:starts[k] + 250] = True
    pct = lost.mean(1) * 100
    z = (pct - pct.mean()) / pct.std(ddof=1) if pct.std() > 0 else np.zeros_like(pct)
    bad = (pct > 10) & (z >= 3.29)
    idx = np.flatnonzero(keep)
    keep[idx[lost[~bad].any(0)]] = False
    return keep, [c for c, b in zip(PRE_ICA, bad) if b]


# ---------------------------------------------------------------- ICA and ICLabel
def whiten(y, rank):
    """Whitening matrix (rank x channels) of centred data, by its largest `rank` principal components."""
    w, v = np.linalg.eigh(np.cov(y))
    return (v[:, ::-1][:, :rank] / np.sqrt(w[::-1][:rank])).T


def block_size(n):
    return int(np.ceil(min(5 * np.log(n), 0.3 * n)))        # runica's default


def fit_ica(y, rank, rng_seed, settings="mne"):
    """Extended infomax ICA, the algorithm of pop_runica(EEG, 'extended', 1) (IDEA_MMN_04, IDEA_P3b_04), with
    runica's block size and its stop at a weight change of 1e-6 (up to 32 channels) or 512 steps. See
    fast_infomax.py. It is not runica in every setting:
    - settings="mne" (the main version) takes the learning rate and annealing step of mne's port, 0.01 / log(p^2)
      and 0.9, on data whitened to unit variance;
    - settings="runica" (variant `runica`) takes those of runica.m for extended ICA, 0.00065 / log(channels) and
      0.98, on data sphered to twice unit variance, as runica.m does after its own PCA step.
    Returns the unmixing (components x channels) and mixing matrices and the log of the fit. The random draws are
    the order of the samples and those of the kurtosis estimate."""
    from fast_infomax import infomax
    y = y - y.mean(1, keepdims=True)
    white = whiten(y, rank)
    how = {}
    if settings == "runica":
        white, how = 2 * white, dict(l_rate=0.00065 / np.log(len(y)), anneal_step=0.98)
    W, steps, restarts, ok = infomax((white @ y).T, block_size(y.shape[1]), seed=rng_seed, **how)
    unmix = W @ white
    return unmix, np.linalg.pinv(unmix), dict(steps=steps, restarts=restarts, converged=ok)


def fit_mne(y, rank, rng_seed, settings="mne"):
    """The same fit by mne.preprocessing.infomax, to check fast_infomax."""
    from mne.preprocessing import infomax
    y = y - y.mean(1, keepdims=True)
    white = whiten(y, rank)
    W = infomax((white @ y).T, extended=True, block=block_size(y.shape[1]), w_change=1e-6, max_iter=512,
                random_state=int(rng_seed) % 2**32)
    unmix = W @ white
    return unmix, np.linalg.pinv(unmix), {}


def _locations(names):
    """EEGLAB polar positions. Scalp: the 10-05 positions. The paper's position file is not deposited, so
    mastoids are put at TP9 and TP10, the lateral eye electrodes at AF9 and AF10 and the one below the right
    eye 5 cm under Fp2's level (standard choices; a variant uses the scalp channels alone)."""
    from mne_icalabel.iclabel._utils import _mne_to_eeglab_locs
    pos = mne.channels.make_standard_montage("standard_1005").get_positions()["ch_pos"]
    alias = {"LM": "TP9", "RM": "TP10", "HEL": "AF9", "HER": "AF10"}
    ch = {c: np.array([0.030, 0.080, -0.050]) if c == "VER" else pos[alias.get(c, c)] for c in names}
    raw = mne.io.RawArray(np.zeros((len(names), 10)), mne.create_info(list(names), FS, "eeg"))
    raw.set_montage(mne.channels.make_dig_montage(ch, coord_frame="head"))
    return _mne_to_eeglab_locs(raw, list(names))


_LOC, _NET = {}, {}


def iclabel(act, mixing, names, topo_names=None):
    """ICLabel probabilities (components x 7: brain, muscle, eye, heart, line, channel, other).

    As ICLabel's own feature extractor does, the maps are re-referenced to the average of the ICA channels."""
    from mne_icalabel.iclabel import features as F
    from mne_icalabel.iclabel.network import run_iclabel
    topo_names = tuple(topo_names or names)
    if topo_names not in _LOC:
        _LOC[topo_names] = _locations(topo_names)
    rd, th = _LOC[topo_names]
    maps = (mixing - mixing.mean(0))[[list(names).index(c) for c in topo_names]]
    k = maps.shape[1]
    topo = np.zeros((32, 32, 1, k), np.float32)
    for i in range(k):
        t = np.nan_to_num(F._topoplotFast(maps[:, i], rd.copy(), th * np.pi / 180))
        topo[:, :, 0, i] = t / np.abs(t).max()
    key = id(act)
    if _NET.get("key") != key:
        inst = mne.io.RawArray(np.zeros((1, act.shape[1])), mne.create_info(1, FS, "eeg"))
        ica = SimpleNamespace(n_components_=k)
        _NET.update(key=key, feats=(F._eeg_rpsd(inst, ica, act), F._eeg_autocorr_welch(inst, ica, act)))
    psd, ac = _NET["feats"]
    return np.asarray(run_iclabel(topo * 0.99, psd * 0.99, ac * 0.99, backend="onnx"))


def eye_components(p, rule):
    brain, eye = p[:, 0], p[:, 2]
    if rule == "methods":                                   # Methods: eye >= 80% and brain < 5%
        return np.flatnonzero((eye >= 0.80) & (brain < 0.05))
    b, e = np.round(brain * 100), np.round(eye * 100)       # IDEA_MMN_05 and 06_a
    return np.flatnonzero((e >= 95) | ((e >= 80) & (b <= 5)))


# ---------------------------------------------------------------- epochs and artifacts
def _epochs(sig, starts):
    idx = starts[:, None] + np.arange(-100, 400)
    e = sig[..., idx]
    return e - e[..., :100].mean(-1, keepdims=True)         # -200 to 0 ms baseline


def _span(a, b):
    return slice(int(round((a + 200) * FS / 1000)), int(round((b + 200) * FS / 1000)))


def _p2p_flag(e, thr, win, step, span=(-200, 800)):
    return (_sliding_p2p(e[..., _span(*span)], win * FS // 1000, step * FS // 1000)[1] > thr).any(-1)


def _step_flag(e, thr, win, step, span=(-200, 800)):
    y, n = e[..., _span(*span)], win * FS // 1000
    out = np.zeros(e.shape[:-1], bool)
    for s in range(0, y.shape[-1] - n + 1, step * FS // 1000):
        a, b = y[..., s:s + n // 2].mean(-1), y[..., s + n // 2:s + n].mean(-1)
        out |= np.abs(a - b) > thr
    return out


def measure(x, unmix, mixing, act, ica_ix, drop, tr, task, waves, shift=10):
    """Remove components, epoch, and return per-trial measures (criterion, steps 5 to 8)."""
    st = tr["sample"].to_numpy() + shift                    # codes shifted 20 ms (10 samples) later
    ok = (st - 100 >= 0) & (st + 400 <= x.shape[1])
    st = np.where(ok, st, 200)
    e = _epochs(x, st)                                      # channels x trials x time
    veog0, heog0 = e[IX["VER"]] - e[IX["Fp2"]], e[IX["HER"]] - e[IX["HEL"]]
    if len(drop):
        e = e.copy()
        e[ica_ix] -= np.einsum("ck,knt->cnt", mixing[:, drop], _epochs(act[drop], st))
    veog, heog = e[IX["VER"]] - e[IX["Fp2"]], e[IX["HER"]] - e[IX["HEL"]]
    scalp = e[[IX[c] for c in SCALP]]
    out = dict(inside=ok, absmax=np.abs(scalp).max(-1).T.astype("f4"), p2p=np.ptp(scalp, axis=-1).T.astype("f4"))
    eye = {"blink, corrected": _p2p_flag(veog, 150, 200, 50), "saccade, corrected": _step_flag(heog, 64, 100, 10)}
    if task == "visual":
        eye["blink at onset, uncorrected"] = _p2p_flag(veog0, 150, 175, 10, (-25, 225))
        eye["saccade at onset, uncorrected"] = _step_flag(heog0, 32, 100, 10, (-50, 250))
    out["eye"], out["eog"] = eye, np.any(list(eye.values()), axis=0)
    a, b = WINDOW[task]
    w = slice(int(np.floor((a + 200) / 2 + 0.5)), int(np.floor((b + 200) / 2 + 0.5)) + 1)
    out["score"] = scalp[..., w].mean(-1).T.astype("f4")    # trials x 26 scalp channels
    if waves:                                               # cluster channels, every fifth sample, for plots
        c = scalp[[SCALP.index(k) for k in CLUSTER[task]]]
        out["wave"] = c[..., ::5].transpose(1, 0, 2).astype("f4")
    return out


PIPELINES = {  # name: (filter, ICA channels, component rule, seed offset); `runica` differs in the ICA's settings
    "main": ("methods", "all", "methods", 0),
    "filter": ("code", "all", "methods", 0),
    "ica29": ("methods", "nomast", "methods", 0),
    "code": ("code", "nomast", "code", 0),
    "runica": ("methods", "all", "methods", 0),
    "seed1000": ("methods", "all", "methods", 1000), "seed2000": ("methods", "all", "methods", 2000),
    "seed3000": ("methods", "all", "methods", 3000), "seed4000": ("methods", "all", "methods", 4000)}


# Variants without the 20 ms shift of the visual codes: pipeline -> name of the variant. The auditory codes are shifted
# in both. The paper's .erp files show that its visual epochs were not shifted (the notebook compares the waveforms).
UNSHIFTED = {"main": "noshift", "code": "as run"}


def process(files, sub, task, pipelines=("main",), fitter=fit_ica):
    """All per-trial measures of one recording under the named pipelines, with a log of what was removed."""
    stem = f"{sub}/eeg/{sub}_task-{task}oddball"
    ev = read_tsv(files, stem + "_events.tsv")
    tr = trials(ev, task)
    raw = read_eeg(files, stem)
    res = dict(sub=sub, task=task, trials=tr, seconds=raw.shape[1] / FS, sd_uv=float(np.median(raw.std(1))),
               runs={}, log={})
    ref = raw - (raw[IX["LM"]] + raw[IX["RM"]]) / 2         # step 1
    coded = ev["sample"].to_numpy()[ev["value"].astype(str).str.match(r"S\s*\d")]
    claim = "mmn-amplitude" if task == "auditory" else "p3b-amplitude"
    done = {}
    for kind in ("methods", "code"):
        names = [p for p in pipelines if PIPELINES[p][0] == kind]
        if not names:
            continue
        x = bandpass(ref, kind)
        keep, bad = clean_for_ica(x, coded)
        for p in names:
            _, chans, rule, off = PIPELINES[p]
            use = [c for c in CHANNELS if chans == "all" or c not in MASTOID]
            ix = [IX[c] for c in use]
            unmix, mixing, fit = fitter(x[ix][:, keep], len(use) - (chans == "all"), seed(claim, off),
                                       "runica" if p == "runica" else "mne")
            act = unmix @ x[ix]
            prob = iclabel(act, mixing, use)
            drop = eye_components(prob, rule)
            res["runs"][p] = measure(x, unmix, mixing, act, ix, drop, tr, task, p in UNSHIFTED)
            if p in UNSHIFTED:                              # the same data with the visual codes left where they are
                q = UNSHIFTED[p]
                res["runs"][q] = (res["runs"][p] if task == "auditory" else
                                  measure(x, unmix, mixing, act, ix, drop, tr, task, True, shift=0))
            res["log"][p] = dict(kept=float(keep.mean()), bad_pre=bad, dropped=len(drop), **fit)
            if p == "main":                                 # same decomposition, other component rules
                d2 = eye_components(prob, "code")
                res["runs"]["rule"] = measure(x, unmix, mixing, act, ix, d2, tr, task, False)
                d3 = eye_components(iclabel(act, mixing, use, SCALP), "methods")
                res["runs"]["topo"] = measure(x, unmix, mixing, act, ix, d3, tr, task, False)
                res["log"]["rule"], res["log"]["topo"] = dict(dropped=len(d2)), dict(dropped=len(d3))
            _NET.clear()
    return res


def _job(args):
    files, sub, task, pipelines = args
    return process(files, sub, task, pipelines)


def compare_fits(args):
    """One recording under both infomax implementations: components removed, and the largest difference between
    the two in any trial's cluster score (uV)."""
    files, sub, task = args
    a, b = (process(files, sub, task, fitter=f) for f in (fit_ica, fit_mne))
    ix = [SCALP.index(c) for c in CLUSTER[task]]
    d = [r["runs"]["main"]["score"][:, ix].mean(1) for r in (a, b)]
    return dict(sub=sub, task=task, removed_compiled=a["log"]["main"]["dropped"],
                removed_mne=b["log"]["main"]["dropped"], median_abs_diff_uv=float(np.median(np.abs(d[0] - d[1]))),
                mean_diff_uv=float((d[0] - d[1]).mean()))


def pool_map(fn, items, workers=4):
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        return list(ex.map(fn, items))


def process_all(files, jobs, pipelines=("main",), workers=4):
    """`process` for [(sub, task), ...] in parallel, largest recordings first; pipelines may be a function of the
    job. Returns {(sub, task): result}."""
    size = lambda j: -files[f"{j[0]}/eeg/{j[0]}_task-{j[1]}oddball_eeg.eeg"]["size"]
    jobs = sorted(jobs, key=size)
    need = lambda j: {k: v for k, v in files.items() if k.startswith(f"{j[0]}/eeg/{j[0]}_task-{j[1]}")}
    out = pool_map(_job, [(need(j), *j, pipelines(j) if callable(pipelines) else tuple(pipelines))
                          for j in jobs], workers)
    return {(r["sub"], r["task"]): r for r in out}
