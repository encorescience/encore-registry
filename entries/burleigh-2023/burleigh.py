"""Loading and measures for OpenNeuro ds004393 (Burleigh et al. 2023, doi:10.1093/scan/nsac063).

Everything is read into memory from the addresses OpenNeuro gives for snapshot 1.0.4. Where a choice
comes from is said at each function: "claims file" means the criterion or Method R, S, F or M of
claims/burleigh-2023.yaml, which cites the paper; "data" means what the files themselves show.
"""
import gzip
import hashlib
import io
import json
import re
import time
import urllib.error
import urllib.request
import zlib
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numba as nb
import numpy as np
import pandas as pd
from scipy import ndimage as ndi
from scipy import signal, stats

import feat_lite as fl

DATASET, VERSION = "ds004393", "1.0.4"
PHASES = {"ImAcq": "imagery", "VisAcq": "visual"}
# Trial codes, from the dataset's README. They hold as written in both phases (shown in the notebook).
CODES = {1: "CS+ shock", 2: "view CS+", 3: "imagine CS+", 4: "view CS-", 5: "imagine CS-"}
# Left out of the ratings and SCR: the only four whose removal gives Supplementary Table S2 (shown in the notebook).
EXCLUDED = (5, 7, 19, 28)
NOT_ANALYSED = 27                     # README: technical issues with the shock
DUMMIES = 3                           # Methods, Image acquisition; README
# Two sets whose events file is missing but whose SCR triggers match another person's sequence in all 72 trials.
RECOVERED = {(26, "VisAcq"): 19, (29, "ImAcq"): 18}
TEMPLATE = "https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-02_"
OVERLAP = "https://neurovault.org/media/images/5138/conj-thresholdinputs.nii.gz"   # NeuroVault image 437564
AGENT = {"User-Agent": "research-client"}


# ---------------------------------------------------------------- files
def fetch(request, use, timeout=120, tries=5):
    """use(response) of a request, tried again when the connection fails."""
    for k in range(tries):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as f:
                return use(f)
        except urllib.error.HTTPError as e:
            if e.code in (403, 404):
                raise
            err = e
        except Exception as e:
            err = e
        time.sleep(1 + 2 * k)
    raise err


def get(url):
    return fetch(urllib.request.Request(url, headers=AGENT), lambda f: f.read())


def snapshot(version=VERSION):
    """{path: {size, id, urls}} of a snapshot."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed id urls } } }'
         % (DATASET, version))
    r = urllib.request.Request("https://openneuro.org/crn/graphql", json.dumps({"query": q}).encode(),
                               {"Content-Type": "application/json", **AGENT})
    return {x["filename"]: x for x in fetch(r, json.load)["data"]["snapshot"]["files"]}


def status(url):
    """HTTP status of an address, without reading the file."""
    try:
        return fetch(urllib.request.Request(url, headers=AGENT, method="HEAD"), lambda f: f.status, timeout=60)
    except urllib.error.HTTPError as e:
        return e.code


def nifti_shape(url):
    """Shape and voxel size from a compressed NIfTI's header, reading its first bytes only."""
    r = urllib.request.Request(url, headers={**AGENT, "Range": "bytes=0-4095"})
    h = nib.Nifti1Header(zlib.decompressobj(31).decompress(fetch(r, lambda f: f.read(), timeout=60))[:348])
    return h.get_data_shape(), tuple(float(round(z, 2)) for z in h.get_zooms())


def nifti(url):
    return nib.Nifti1Image.from_bytes(gzip.decompress(get(url)))


def participants(files):
    p = pd.read_csv(io.BytesIO(get(files["participants.tsv"]["urls"][0])), sep="\t")
    p.index = p.participant_ID.str[-2:].astype(int)
    p.index.name = "sub"
    p["order"] = np.where(p.Set_1 == "ImAcq", "imagery first", "visual first")
    return p


def events(files):
    """All events files in one table: sub, task, run, onset, duration, trial_type."""
    names = sorted(n for n in files if n.endswith("_events.tsv"))
    with ThreadPoolExecutor(16) as ex:
        raw = list(ex.map(lambda n: get(files[n]["urls"][0]), names))
    out = []
    for n, b in zip(names, raw):
        m = re.match(r"sub-(\d+)/func/.*task-(\w+?)_run-(\d+)", n)
        d = pd.read_csv(io.BytesIO(b), sep="\t")
        d.insert(0, "run", int(m[3]))
        d.insert(0, "task", m[2])
        d.insert(0, "sub", int(m[1]))
        d["trial"] = range(1, len(d) + 1)
        out.append(d)
    return pd.concat(out, ignore_index=True)


def run_events(ev, sub, task, run, recovered=True):
    """Acquisition events of a run, or None when the dataset holds none (an 8-trial habituation file in its place)."""
    src = RECOVERED.get((sub, task), sub) if recovered else sub
    e = ev[(ev["sub"] == src) & (ev.task == task) & (ev.run == run)]
    return e if len(e) == 12 else None


def set_aside(tt):
    """First and last CS- trials of the run (claims file, Method F and S2). In the files these are imagine CS-
    trials (code 5) in both phases, the run's first and last trials."""
    out = np.zeros(len(tt), bool)
    q = np.flatnonzero(tt == 5)
    out[[q[0], q[-1]]] = True
    return out


# ---------------------------------------------------------------- statistics
def paired(a, b):
    """Paired t-test (claims file, Method R) on people with both values."""
    q = pd.concat([a, b], axis=1).dropna().values
    d = q[:, 0] - q[:, 1]
    t, p = stats.ttest_1samp(d, 0)
    return dict(n=len(d), mean_a=q[:, 0].mean(), mean_b=q[:, 1].mean(), diff=d.mean(), t=t, p=p, d=t / np.sqrt(len(d)))


def within_anova(X, names):
    """Repeated measures ANOVA with two-level factors. X is (people, 2, 2, ...); each effect is a one-sample
    t-test of its contrast, F = t squared, which is the same test. Returns F, p and the mean contrast
    (first level minus second)."""
    k, rows = X.ndim - 1, []
    for bits in range(1, 2 ** k):
        on = [bool(bits >> j & 1) for j in range(k)]
        c = X
        for j in range(k - 1, -1, -1):
            c = c[..., 0] - c[..., 1] if on[j] else c.mean(-1)
            # the last axis is reduced each time
        t, p = stats.ttest_1samp(c, 0)
        rows.append(dict(effect=" x ".join(n for n, o in zip(names, on) if o), F=t ** 2, df=len(X) - 1, p=p, contrast=c.mean()))
    return pd.DataFrame(rows).set_index("effect")


def order_anova(X, order):
    """Mixed ANOVA, CS type and percept within and order between: the four terms with order, each the
    unpaired t-test (F = t squared) of a within-person contrast between the two orders."""
    rows = []
    for name, c in (("order", X.mean((1, 2))), ("order x CS", X[:, 0].mean(1) - X[:, 1].mean(1)),
                    ("order x percept", X[:, :, 0].mean(1) - X[:, :, 1].mean(1)),
                    ("order x CS x percept", X[:, 0, 0] - X[:, 0, 1] - X[:, 1, 0] + X[:, 1, 1])):
        t, p = stats.ttest_ind(c[order == "imagery first"], c[order == "visual first"])
        rows.append(dict(effect=name, F=t ** 2, df=len(c) - 2, p=p))
    return pd.DataFrame(rows).set_index("effect")


def bf10(t, n, r=.707):
    """Default Bayes factor of a paired t-test with a Cauchy prior (Rouder et al. 2009), two-sided."""
    from scipy.integrate import quad
    v = n - 1

    def f(g):
        return ((1 + n * g * r ** 2) ** -.5 * (1 + t ** 2 / ((1 + n * g * r ** 2) * v)) ** (-(v + 1) / 2)
                * (2 * np.pi) ** -.5 * g ** -1.5 * np.exp(-1 / (2 * g)))
    return quad(f, 0, np.inf, limit=200)[0] / (1 + t ** 2 / v) ** (-(v + 1) / 2)


# ---------------------------------------------------------------- skin conductance
SCR_HZ = 2000
# Trigger channels of the SCR files, which their sidecar calls unused (shown in the notebook):
# column 3 rises at the cue of CS+ trials with shock, 4 of other CS+ trials, 5 of CS- trials, 7 at the shock.
TRIGGER_GROUP = {1: 2, 2: 3, 3: 3, 4: 4, 5: 4}
# The paper names no filter. Burleigh et al. (2022, doi:10.1177/09567976221086513), its experiment with the same
# trial structure, recorder and scoring rule, does ("Skin conductance monitoring"): "The whole time series was
# preprocessed with a band-pass filter employing a first-order Butterworth filter and cutoff frequencies of 5 Hz and
# 0.01 Hz, respectively ... Finally, the size of the time-series signal was reduced to 100 Hz." It is the assumed
# filter. It does not say if the filter ran forwards only. The source it cites for the filter does (Bush et al. 2018,
# doi:10.1038/s41598-018-33621-6, Methods): "a first-order, unidirectional Butterworth band-pass filter (5 Hz low pass and
# 0.033 Hz high pass) was applied in this analysis", in place of the two-way filter of their earlier work. So the main
# reading runs the filter forwards only (FORWARD). Forwards and backwards (BAND) was the main reading until the third
# verification round and is shown as a variant. Only the direction is taken from Bush et al. (2018). Their pipeline also
# has a median filter before the band-pass, the 0.033 Hz high-pass and z-scores, which Burleigh et al. (2022) do not name
# and which are not run here.
FORWARD = "band-pass 0.01 to 5 Hz, forwards only"
BAND = "the same, in both directions"
# A forwards filter needs a starting level. FORWARD takes off the mean of the first second. Bush et al. (2018) name
# "zero-centering" before the band-pass, and took off the mean of the first 10 ms in an earlier pipeline
# (doi:10.3389/fnhum.2018.00262). Both, and none, are compared.
STARTS = {FORWARD: 1., "forwards only, less the first 10 ms": .01, "forwards only, nothing taken off": 0.}
# Greening et al. (2022, doi:10.1038/s41598-022-05019-y), from the same group and recorded in a scanner, "detrended and
# smoothed with a median filter over 50 samples" at 1 kHz, but scored other windows. It is shown: 50 ms here too.
FILTERS = (FORWARD, BAND, "50 ms median", "none", "10 ms means", "low-pass 5 Hz", "low-pass 1 Hz", "1 s moving mean")
UPPER = (.5, 1, 2, 3, 5, 10, 20)      # upper cut-offs tried, Hz, with everything else as in FORWARD or BAND


def band(upper, forwards=False):
    """Name of the band-pass with this upper cut-off, run both ways or forwards only."""
    if upper == 5:
        return FORWARD if forwards else BAND
    return f"band-pass 0.01 to {upper:g} Hz" + (", forwards only" if forwards else "")


def scr_name(sub, task, run):
    return f"sub-{sub:02d}/func/sub-{sub:02d}_task-{task}_run-{run:02d}_recording-scr_physio.tsv.gz"


def _rises(x):
    return np.flatnonzero(np.diff((x > 2.5).astype(int)) == 1) + 1


def scr_run(arg):
    """Read one SCR file; returns its triggers, a 20 Hz copy, and each trial's measure under every reading."""
    sub, task, run, url, ev = arg
    d = pd.read_csv(io.BytesIO(gzip.decompress(get(url))), header=None).values
    x, up = d[:, 0], {c: _rises(d[:, c]) for c in range(1, 7)}
    cue = np.sort(np.r_[up[2], up[3], up[4]])
    group = np.array([2 if q in up[2] else 3 if q in up[3] else 4 for q in cue])
    out = dict(sub=sub, task=task, run=run, seconds=len(x) / SCR_HZ, cue=cue / SCR_HZ, group=group, shock=up[6] / SCR_HZ,
               low=x.min(), high=x.max(), trace=x[:len(x) // 100 * 100].reshape(-1, 100).mean(1).astype("f4"),
               start=hashlib.md5(x[:60000].tobytes()).hexdigest(), segment=None, trials=None,
               psd=signal.welch(x, SCR_HZ, nperseg=10 * SCR_HZ)[1][:1201].astype("f4"))      # every 0.1 Hz to 120 Hz
    if ev is None:
        return out
    tt = ev.trial_type.values
    want = np.array([TRIGGER_GROUP[c] for c in tt])
    seg = [j for j in range(0, len(cue) - 11, 12) if np.array_equal(group[j:j + 12], want)]
    if not seg:                                            # the recording belongs to another run
        return out
    out["segment"] = seg[-1] // 12
    if seg[-1]:                                            # a joined file: keep this run only, so that no filter runs over
        cut = cue[seg[-1]] - 2 * SCR_HZ                    # the jump between recordings (the first cue is 2 s into a run)
        x, cue = x[cut:], cue - cut
    gabor = cue[seg[-1]:seg[-1] + 12] + 2 * SCR_HZ         # the Gabor or imagery epoch starts 2 s after the cue (data)
    y = x[:len(x) // 20 * 20].reshape(-1, 20).mean(1)      # 100 Hz
    low = {f: signal.sosfiltfilt(signal.butter(2, f, fs=100, output="sos"), y) for f in (1, 5)}
    fast = x - np.interp(np.arange(len(x)), np.arange(len(y)) * 20 + 9.5, low[1])          # what the 1 Hz filter removes
    sig = {"none": (x, SCR_HZ), "10 ms means": (y, 100), "low-pass 1 Hz": (low[1], 100), "low-pass 5 Hz": (low[5], 100),
           "1 s moving mean": (np.convolve(y, np.ones(100) / 100, "same"), 100), "above 1 Hz only": (fast, SCR_HZ)}
    sig["50 ms median"] = ndi.median_filter(signal.detrend(x[:len(x) // 4 * 4].reshape(-1, 4).mean(1)), 25)[::5], 100
    for f in UPPER:
        sos = signal.butter(1, (.01, f), "bandpass", fs=SCR_HZ, output="sos")
        sig[band(f)] = signal.sosfiltfilt(sos, x)[::20], 100
        for name, head in STARTS.items() if f == 5 else ((band(f, True), 1.),):
            sig[name] = signal.sosfilt(sos, x - (x[:int(head * SCR_HZ)].mean() if head else 0))[::20], 100
    rows = []
    for k, q in enumerate(gabor):
        row = dict(sub=sub, task=task, run=run, trial=k + 1, code=tt[k], aside=False, recovered=(sub, task) in RECOVERED)
        for name, (s, hz) in sig.items():
            for onset, shift in (("epoch", 0), ("cue", -2)):
                a = int(round((q / SCR_HZ + shift) * hz))
                row[name, onset] = s[a + hz:a + 6 * hz].max() - s[a:a + hz].mean()      # claims file, Method S
            # the same measure from the shock (4 s after the epoch onset), and in the quiet end of each trial
            # (9 to 15 s after it, before the next cue at 16 s), to compare filters without using any claim's trials
            for what, shift in (("shock", 4), ("quiet", 9)):
                a = int(round((q / SCR_HZ + shift) * hz))
                v = s[a:a + 6 * hz]
                row[name, what] = v[hz:].max() - v[:hz].mean() if len(v) == 6 * hz and (what == "quiet" or tt[k] == 1) else np.nan
        rows.append(row)
    for r, a in zip(rows, set_aside(tt)):
        r["aside"] = a
    out["trials"] = rows
    return out


def scr_cells(trials, filt, onset="epoch", drop_ends=True, root_first=True, recovered=False, exclude=EXCLUDED):
    """Mean SCR per person, phase, percept and CS type (claims file, Method S, readings S1 to S4)."""
    d = trials[(trials.code != 1) & ~trials["sub"].isin(exclude)]
    if drop_ends:
        d = d[~d.aside]
    if not recovered:
        d = d[~d.recovered]
    v = d[(filt, onset)].values
    v = np.where(v > .02, v, 0)
    d = pd.DataFrame(dict(sub=d["sub"].values, v=np.sqrt(v) if root_first else v,
                          cell=[f"{t} {CODES[c]}" for t, c in zip(d.task, d.code)]))
    m = d.groupby(["sub", "cell"]).v.mean().unstack()
    return m if root_first else np.sqrt(m)


# ---------------------------------------------------------------- imaging
class Space:
    """Template, brain mask and regions in the 2 mm MNI space of FSL (TemplateFlow's MNI152NLin6Asym)."""

    def __init__(self):
        t = nifti(TEMPLATE + "T1w.nii.gz")
        self.affine, self.t1 = t.affine, t.get_fdata().astype("f4")
        self.brain = self.load("desc-brain_mask.nii.gz") > 0
        self.cortex = self.load("atlas-HOCPA_desc-th25_dseg.nii.gz").astype(int)          # Harvard-Oxford, 25%
        sub = self.load("atlas-HOSPA_desc-th50_dseg.nii.gz").astype(int)                  # Harvard-Oxford, 50%
        self.amygdala = (sub == 10) | (sub == 20)
        names = pd.read_csv(io.BytesIO(get(TEMPLATE.replace("_res-02_", "_atlas-HOCPA_dseg.tsv"))), sep="\t")
        self.names = dict(zip(names["index"], names["name"]))
        o = nifti(OVERLAP)
        self.overlap = self.to_grid(o.get_fdata(), o.affine)
        lab, n = ndi.label(self.overlap > 0, np.ones((3, 3, 3)))
        sizes = np.bincount(lab.ravel())[1:]
        self.ain = lab == 1 + np.argmax(sizes)              # the right aIn cluster of the overlap map
        self.overlap_sizes = sorted(sizes.tolist(), reverse=True)
        self.x = self.mm(np.argwhere(np.ones(self.brain.shape, bool)))[:, 0].reshape(self.brain.shape)

    def to_grid(self, a, affine):
        """Put a 2 mm map stored in another axis order on this grid (no interpolation)."""
        v = np.rint(np.c_[self.mm(np.argwhere(np.ones(self.t1.shape, bool))), np.ones(self.t1.size)] @ np.linalg.inv(affine).T)
        v = v[:, :3].astype(int)
        ok = ((v >= 0) & (v < a.shape)).all(1)
        out = np.zeros(self.t1.size, a.dtype)
        out[ok] = a[tuple(v[ok].T)]
        return out.reshape(self.t1.shape)

    def load(self, name):
        i = nifti(TEMPLATE + name)
        return self.to_grid(np.asarray(i.dataobj), i.affine) if hasattr(self, "t1") else i.get_fdata()

    def mm(self, vox):
        return np.c_[vox, np.ones(len(vox))] @ self.affine[:3].T

    def voxel(self, mm):
        return tuple(np.rint(np.linalg.inv(self.affine) @ np.r_[mm, 1])[:3].astype(int))


def bold_name(sub, task, run, kind="task"):
    return f"sub-{sub:02d}/func/sub-{sub:02d}_task-{task}_acq-{kind}_run-{run:02d}_bold.nii.gz"


MODELS = ("main", "brief events", "motion regressors", "temporal derivatives",     # claims file, F1 to F3
          "motion and derivatives")     # shown only: the nuisance model of Greening et al. (2022), which the paper follows
COLUMNS = ("view CS+", "imagine CS+", "view CS-", "imagine CS-", "CS+ shock", "first and last CS-")
CONTRASTS = {"imagine": [0, 1, 0, -1, 0, 0], "view": [1, 0, -1, 0, 0, 0]}           # CS+ minus CS-
OCC_BOX = np.array([(x, y, z) for x in range(-50, 51, 4) for y in range(-102, -58, 4) for z in range(-18, 27, 4)], float)


def design(onsets, tt, T, model, motion=None):
    aside = set_aside(tt)
    groups = [tt == 2, tt == 3, tt == 4, (tt == 5) & ~aside, tt == 1, aside]
    dur = .1 if model == "brief events" else 4.0
    X = [fl.regressor(onsets[g], dur, T) for g in groups]
    if model in ("temporal derivatives", "motion and derivatives"):
        X += [fl.regressor(onsets[g], dur, T, derivative=True) for g in groups]
    if model in ("motion regressors", "motion and derivatives"):
        X += list(motion.T)
    return np.stack(X, 1)


def space_mm(M, pts):
    return pts @ M[:3, :3].T + M[:3, 3]


def sample_view(vol, M):
    return fl.sample(vol, M, VIEW.reshape(-1, 3)).reshape(VIEW.shape[:3])


SHIFTS = {f"{d:+d} mm {n}": tuple(d * (k == a) for k in range(3)) for a, n in enumerate("xyz") for d in (-1, 1)}
VIEW = np.stack(np.meshgrid(np.arange(-78, 79, 3), np.arange(-111, 79, 3), (-16, 4), indexing="ij"), -1)     # mm, for the registration plots


def process_person(jobs):
    """Both phases of a person. The imagery phase's functional grid is also used to read the visual phase (M5)."""
    out, grid = [], None
    for job in jobs:
        out.append(process(job, grid))
        grid = out[-1]["grid"]
    return out


def process(arg, other_grid=None):
    """One person and phase: preprocess the acquisition runs, fit every model per run, combine the runs with
    fixed effects in standard space, and read single-trial estimates in the ROIs (claims file, Methods F and M)."""
    sub, task, urls, ev, space = arg
    began = time.time()
    brain = np.argwhere(space.brain)
    mm = space.mm(brain)
    roi_mm = {"aIn": space.mm(np.argwhere(space.ain)), "amygdala": space.mm(np.argwhere(space.amygdala))}
    roi_mm |= {f"{r}, {k}": roi_mm[r] + np.array(d) for r in ("aIn", "amygdala") for k, d in SHIFTS.items()}
    sums = {m: [np.zeros((len(mm), 2)), np.zeros((len(mm), 2))] for m in MODELS}
    valid = np.ones(len(mm), bool)
    trials, qc, box, fir = [], [], [], []
    G = ref = None
    for run, url in urls:
        im = nib.Nifti1Image.from_bytes(gzip.decompress(get(url)))
        raw = np.asarray(im.dataobj)
        digest = hashlib.md5(raw.tobytes()).hexdigest()
        D = raw[..., DUMMIES:].astype("f4")
        T = D.shape[3]
        mask = fl.brain_mask(D.mean(3))
        R = fl.Rigid(D[..., T // 2], mask)
        tight = mask
        every = np.argwhere(np.ones(mask.shape, bool))
        par = np.empty((T, 6))
        mid, fits = T // 2, {T // 2: np.eye(4)}
        for k in [*range(mid, T), *range(mid - 1, -1, -1)]:  # from the middle outwards, each from its neighbour's fit
            near_k = k if k == mid else k - 1 if k > mid else k + 1
            M = fits[k] = R.fit(D[..., k], start=fits[near_k], iterations=40)
            par[k] = R.parameters(M)
            D[..., k] = fl.sample(D[..., k], M, every).reshape(mask.shape)
        mean = D.mean(3)
        # analysis mask: one voxel wider than the brain mask, above 10% of its intensity, as FEAT's is
        mask = ndi.binary_dilation(tight) & (mean > .1 * np.percentile(mean[tight], 98))
        if G is None:                                      # first run of the phase: registration to the template
            G = fl.register(mean, tight, im.affine, space.t1, space.brain, space.affine)
            ref, ref_affine = fl.Rigid(mean, tight), im.affine
            ref_mask = tight
            to_run = np.eye(4)
            # M5: the acquired voxels whose centre falls in the aIn map, as template mm. Read there, they are the
            # person's own functional voxels (up to the small motion between runs).
            own = space_mm(np.linalg.inv(G) @ im.affine, every)
            v = np.rint(space_mm(np.linalg.inv(space.affine), own)).astype(int)
            ok = ((v >= 0) & (v < space.ain.shape)).all(1)
            ok[ok] = space.ain[tuple(v[ok].T)]
            grid = roi_mm["aIn, functional space"] = own[ok]
            if other_grid is not None:
                roi_mm["aIn, functional space of the imagery phase"] = other_grid
            look = sample_view(mean, np.linalg.inv(im.affine) @ G)
        else:
            to_run = ref.fit(mean, start=np.linalg.inv(im.affine) @ ref_affine)
        A = to_run @ np.linalg.inv(ref_affine) @ G         # template mm to this run's voxels
        sigma = fl.FWHM / 2.3548 / fl.VOX
        weight = ndi.gaussian_filter(mask.astype("f4"), sigma)[mask]
        Y = np.stack([ndi.gaussian_filter(np.where(mask, D[..., k], 0), sigma)[mask] / weight for k in range(T)])
        Y *= 10000 / Y.mean()                              # grand-mean scaling
        level = Y.mean(0)
        H = fl.highpass_matrix(T, fl.HP_SIGMA / fl.TR).astype("f4")
        Y = H @ (Y - level)
        onsets, tt = ev[run].onset.values, ev[run].trial_type.values
        motion = H @ (par - par.mean(0))
        cover = fl.sample(mask, A, mm)
        valid &= cover > .5
        for m in MODELS:
            X = H @ design(onsets, tt, T, m, motion)
            C = np.array([c + [0] * (X.shape[1] - 6) for c in CONTRASTS.values()], float)
            pe = np.linalg.pinv(X) @ Y
            W, nf = fl.whitening(Y - X @ pe, mask)
            cope, var = fl.gls(Y, X, C, W, nf)
            vol = np.zeros(mask.shape, "f4")
            for j in range(2):
                vol[mask] = cope[:, j]
                c = fl.sample(vol, A, mm) / np.maximum(cover, .5)
                vol[mask] = var[:, j]
                s = np.maximum(fl.sample(vol, A, mm) / np.maximum(cover, .5), 1e-6)
                sums[m][0][:, j] += c / s
                sums[m][1][:, j] += 1 / s
            if m == "main":
                pc = np.zeros((6, len(OCC_BOX)))
                bc = fl.sample(mask, A, OCC_BOX)
                for j in range(6):
                    vol[mask] = 100 * pe[j] / level
                    pc[j] = np.where(bc > .5, fl.sample(vol, A, OCC_BOX) / np.maximum(bc, .5), np.nan)
                box.append(pc)
                pole = np.abs(OCC_BOX[:, 0]) <= 16
                pole &= (OCC_BOX[:, 1] <= -82) & (np.abs(OCC_BOX[:, 2]) <= 10)
                series = []
                for k in range(T):
                    vol[mask] = 100 * Y[k] / level
                    series.append(np.mean(fl.sample(vol, A, OCC_BOX[pole & (bc > .5)])))
                fir.append(np.array(series))
        # single trials (M1), in voxels near the ROIs
        near = np.zeros(mask.shape, bool)
        for p in roi_mm.values():
            q = np.rint(np.c_[p, np.ones(len(p))] @ A.T)[:, :3].astype(int)
            q = q[((q >= 0) & (q < mask.shape)).all(1)]
            near[tuple(q.T)] = True
        near = ndi.binary_dilation(near, np.ones((3, 3, 3)), iterations=2) & mask
        Yr = Y[:, near[mask]]
        each = np.stack([fl.regressor(onsets[[k]], 4.0, T) for k in range(12)], 1)
        X = H @ each
        W, nf = fl.whitening(Yr - X @ (np.linalg.pinv(X) @ Yr), near)
        est = {"all trials": fl.gls(Yr, X, np.eye(12), W, nf)}
        groups = [tt == c for c in (1, 2, 3, 4, 5)]
        b, s = [], []
        for k in range(12):
            others = [each[:, g & (np.arange(12) != k)].sum(1) for g in groups if (g & (np.arange(12) != k)).any()]
            X = H @ np.stack([each[:, k]] + others, 1)
            u, w = fl.gls(Yr, X, np.eye(1, X.shape[1]), W, nf)
            b.append(u[:, 0])
            s.append(w[:, 0])
        est["one trial"] = np.stack(b, 1), np.stack(s, 1)
        pat = {}
        cov = {r: fl.sample(near, A, p) for r, p in roi_mm.items()}
        for name, (u, w) in est.items():
            for what, val in (("pe", u), ("t", u / np.sqrt(w))):
                for r, p in roi_mm.items():
                    if "," in r and (name, what) != ("all trials", "pe"):       # variants of the main model only
                        continue
                    o = np.empty((12, len(p)), "f4")
                    for k in range(12):
                        vol = np.zeros(mask.shape, "f4")
                        vol[near] = val[:, k]
                        o[k] = np.where(cov[r] > .25, fl.sample(vol, A, p) / np.maximum(cov[r], .25), 0)
                    pat[name, what, r] = o
        trials.append(dict(run=run, code=tt, aside=set_aside(tt), pat=pat))
        mmpar = par * np.r_[50, 50, 50, fl.VOX, fl.VOX, fl.VOX]
        qc.append(dict(sub=sub, task=task, run=run, volumes=raw.shape[3], slices=raw.shape[2], tr=float(im.header.get_zooms()[3]),
                       md5=digest, max_shift_mm=np.abs(par[:, 3:]).max() * fl.VOX,
                       mean_fd_mm=np.abs(np.diff(mmpar, axis=0)).sum(1).mean(), brain_voxels=int(mask.sum())))
    fe = {}
    for m in MODELS:
        with np.errstate(divide="ignore", invalid="ignore"):
            fe[m] = (np.where(valid[:, None], sums[m][0] / sums[m][1], 0).astype("f4"),
                     np.where(valid[:, None], 1 / sums[m][1], 0).astype("f4"))
    on = fl.sample(ref_mask, np.linalg.inv(ref_affine) @ G, mm) > .5
    warped = ref_mask.sum() * fl.VOX ** 3 * abs(np.linalg.det(np.linalg.inv(G)[:3, :3])) / 8      # in 2 mm voxels
    return dict(sub=sub, task=task, fe=fe, valid=valid, trials=trials, qc=qc, occ=np.mean(box, 0), fir=fir, grid=grid, look=look,
                dice=2 * on.sum() / (len(mm) + warped),
                seconds=time.time() - began)


# ---------------------------------------------------------------- cross-classification
@nb.njit(cache=False)
def _svm(K, y, C):
    """C-SVM on a precomputed kernel (maximal violating pair, as in LIBSVM). Returns alpha * y, the offset, and how
    far the offset can move to either side without loss. That is zero unless every vector is at a bound: the offset
    is then fixed only to a range, of which LIBSVM takes the middle."""
    n = len(y)
    a, g = np.zeros(n), -np.ones(n)
    up = lo = 0.0
    for _ in range(5000):
        i = j = -1
        up, lo = -np.inf, np.inf
        for k in range(n):
            v = -y[k] * g[k]
            if (y[k] > 0 and a[k] < C) or (y[k] < 0 and a[k] > 0):
                if v > up:
                    up, i = v, k
            if (y[k] > 0 and a[k] > 0) or (y[k] < 0 and a[k] < C):
                if v < lo:
                    lo, j = v, k
        if up - lo < 1e-3:
            break
        q = max(K[i, i] + K[j, j] - 2 * K[i, j], 1e-12)
        d = (up - lo) / q
        d = min(d, C - a[i] if y[i] > 0 else a[i])
        d = min(d, a[j] if y[j] > 0 else C - a[j])
        a[i] += y[i] * d
        a[j] -= y[j] * d
        for k in (i, j):                    # exactly on a bound when it is reached, as in LIBSVM. A rounding error
            if a[k] < 1e-10 * C:            # short of it would count as a free vector and move the offset to one end
                a[k] = 0.0                  # of its range when every vector is at a bound
            elif a[k] > C * (1 - 1e-10):
                a[k] = C
        for k in range(n):
            g[k] += y[k] * d * (K[k, i] - K[k, j])
    free = ((a > 0) & (a < C)).any()
    return a * y, (up + lo) / 2, 0.0 if free else max(0.0, (lo - up) / 2)


@nb.njit(parallel=True, cache=False)
def _accuracies(K, Kt, Y, yt, C, end):
    out = np.empty(len(Y))
    for p in nb.prange(len(Y)):
        w, mid, slack = _svm(K, Y[p], C)
        b = mid + end * slack
        hit = 0
        for t in range(len(yt)):
            s = b
            for k in range(len(w)):
                s += w[k] * Kt[t, k]
            hit += (s > 0) == (yt[t] > 0)
        out[p] = hit / len(yt)
    return out


def kernels(X, Xt):
    """Linear kernels and PyMVPA's default cost, 1 / (mean norm of the training samples) squared (claims file, M4)."""
    X, Xt = X.astype(float), Xt.astype(float)
    return X @ X.T, Xt @ X.T, 1 / np.mean(np.sqrt((X ** 2).sum(1))) ** 2


def patterns(res, roi, percept, estimate="all trials", scaling="z per run"):
    """Trials (people's 12 CS+ and 12 CS-) by voxels for one person, phase and percept, and labels +1 and -1."""
    X, y = [], []
    plus, minus = (3, 5) if percept == "imagine" else (2, 4)
    for r in res["trials"]:
        p = r["pat"][estimate, "t" if scaling == "t value" else "pe", roi]
        if scaling == "z per run":
            sd = p.std(0)
            p = (p - p.mean(0)) / np.where(sd > 0, sd, 1)
        q = ((r["code"] == plus) | (r["code"] == minus)) & ~r["aside"]
        X.append(p[q])
        y.append(np.where(r["code"][q] == plus, 1., -1.))
    return np.concatenate(X), np.concatenate(y)


def _choose(X, y, select, top):
    """Voxels used: all, or the `top` of a signal taken from the training trials only (claims file, M3)."""
    if not select:
        return np.arange(X.shape[1])
    d = X[y > 0].mean(0) - X[y < 0].mean(0)
    s = {"difference": np.abs(d), "positive difference": d, "size of mean": np.abs(X.mean(0))}[select]
    return np.argsort(-s, kind="stable")[:top]


def crossclassify(pairs, rng, permutations=10000, select=None, top=300, end=0):
    """Train on the first and test on the second set of each person. Group mean accuracy and P from permuted
    training labels and a bootstrap over people (claims file, Method M; Stelzer et al. 2013). `end` = -1 or 1 puts the offset at
    the lower or upper end of its range where it has one, for the real and the permuted labels alike; `ranges` counts
    the people it has one for with the real labels."""
    acc, null, ranges = [], [], 0
    for (X, y), (Xt, yt) in pairs:
        keep = _choose(X, y, select, top)
        X, Xt = X[:, keep], Xt[:, keep]
        K, Kt, C = kernels(X, Xt)
        ranges += _svm(K, y, C)[2] > 0
        acc.append(_accuracies(K, Kt, y[None], yt, C, end)[0])
        if permutations:
            null.append(_accuracies(K, Kt, rng.permuted(np.tile(y, (permutations, 1)), axis=1), yt, C, end))
    acc = np.array(acc)
    if not permutations:
        return dict(acc=acc, mean=acc.mean(), ranges=ranges)
    null = np.array(null)
    group = np.zeros(permutations)
    for row in null:
        group += row[rng.integers(0, permutations, permutations)]
    group /= len(null)
    return dict(acc=acc, mean=acc.mean(), ranges=ranges, p=float((group >= acc.mean() - 1e-12).mean()), null_mean=null.mean(),
                null95=float(np.quantile(group, .95)), group=group)


# ---------------------------------------------------------------- group maps
def group_map(results, space, task, contrast, model="main", sign=1, recovered=False, roi=None, outliers=True, minus=None):
    """Group test of a CS+ minus CS- contrast (claims file, Method F): z map and its clusters.

    `contrast` is "imagine" or "view". `minus` = (task, contrast) tests the paired difference within people.
    `roi` masks before thresholding. `sign` = -1 tests CS- above CS+."""
    j = list(CONTRASTS)
    by = {(r["sub"], r["task"]): r for r in results if recovered or (r["sub"], r["task"]) not in RECOVERED}
    people = [s for s, t in by if t == task and (minus is None or (s, minus[0]) in by)]
    Y, V, ok = [], [], np.ones(int(space.brain.sum()), bool)
    for s in people:
        c, v = (a[:, j.index(contrast)].astype(float) for a in by[s, task]["fe"][model])
        ok &= by[s, task]["valid"]
        if minus:
            c2, v2 = (a[:, j.index(minus[1])].astype(float) for a in by[s, minus[0]]["fe"][model])
            c, v = c - c2, v + v2
            ok &= by[s, minus[0]]["valid"]
        Y.append(c)
        V.append(v)
    if roi is not None:
        ok &= roi[space.brain]
    mask = np.zeros(space.brain.shape, bool)
    mask[space.brain] = ok
    z, res, share = fl.group_mean(sign * np.array(Y)[:, ok], np.array(V)[:, ok], outliers)
    cl, kmin, fwhm = fl.clusters(z, res, mask, space.affine)
    vol = np.zeros(mask.shape, "f4")
    vol[mask] = z
    return dict(people=people, n=len(people), z=vol, mask=mask, clusters=cl, kmin=kmin, fwhm_mm=fwhm * 2, outlier_share=share)


def significant(g):
    return [c for c in g["clusters"] if c["p"] < fl.CLUSTER_P]


def regions(space, voxels, side=None, least=1):
    """Harvard-Oxford cortical labels (maximum probability, 25%) of a set of voxels: {name: voxels}."""
    m = voxels if side is None else voxels & ((space.x > 0) if side == "right" else (space.x < 0))
    n = np.bincount(space.cortex[m], minlength=49)
    return {space.names[i]: int(n[i]) for i in np.argsort(-n) if i and n[i] >= least}


def match(space, g, mm, labels, side=None):
    """The two matching rules of Method F: (a) a significant cluster that holds the printed peak or has a local
    maximum within 10 mm of it; (b) a significant cluster with voxels in one of the named regions."""
    a, b, near = False, 0, np.inf
    top = (g["z"] == ndi.maximum_filter(g["z"], size=3)) & (g["z"] > fl.Z_THRESHOLD)
    for c in significant(g):
        a |= bool(c["voxels"][space.voxel(mm)])
        pk = np.argwhere(top & c["voxels"])
        if len(pk):
            near = min(near, np.linalg.norm(space.mm(pk) - np.array(mm), axis=1).min())
        b += sum(v for k, v in regions(space, c["voxels"], side).items() if any(k.startswith(q) for q in labels))
    return dict(peak=bool(a or near <= 10), nearest_mm=near, region_voxels=b, found=bool(a or near <= 10 or b > 0))
