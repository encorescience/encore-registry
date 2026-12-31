"""Loading and measures for Hammer et al. (2015) on OpenNeuro ds002424, snapshot 1.2.0.

Letters M1 to M9 and O1 to O12 are those of claims/hammer-2015.yaml, whose opening comment cites the paper for each.
Everything is read from the archive into memory; nothing is written to disk except the registration tool's own
temporary transform files.

Where parameters come from
- Image preprocessing, steps i to vii of the paper: slice timing; realignment to the 24th image; coregistration;
  normalisation of the T1 image to the MNI305 template; 4 x 4 x 8 mm FWHM smoothing; images with more than 4 mm of
  movement (up to 9 per scan) interpolated from their neighbours and deweighted; correct trials only, onset at the
  start of the trial; 256 s high-pass filter.
- MNI305 template: canonical/avg305T1.nii of SPM8, the software the paper names.
- Standard choices that the paper leaves open (O12): slice times from the bold sidecar, reference time the middle of
  the TR, SPM8's canonical response, SPM8's grand mean scaling (scan mean 100), AR(1) prewhitening with one coefficient
  per scan, SPM8's implicit mask (80% of the scan's global mean), trilinear resampling in one step, 2 x 2 x 4 mm voxels
  (O7), SPM8's default bounding box.
- SPM8 itself (Matlab) is not used. Realignment, the GLM and the random field theory p-values are written here after
  SPM8's algorithms; coregistration and normalisation use ANTs (mutual information, affine and SyN).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ.setdefault(_v, "1")
import functools, gzip, hashlib, io, json, tempfile, time, zlib
import numpy as np, pandas as pd, requests, nibabel as nib
from scipy import ndimage as ndi, stats, special, linalg

DATASET, VERSION = "ds002424", "1.2.0"
MIRROR = f"https://raw.githubusercontent.com/OpenNeuroDatasets/{DATASET}/{VERSION}/"
SPM8 = "https://raw.githubusercontent.com/spm/spm8/29d67c03ecd49bac7daca905c734aacc15dadc78/"
TALAIRACH = "http://www.talairach.org/talairach.nii"
TALAIRACH_SHA256 = "2c8a842d9106fe0b1785c2544527187424600e587e1cc338e84462102a0fb71f"
# The paper's conditions and the dataset's task names: S = visuospatial, L/S = large/small, D/I = delayed/immediate feedback
TASKS = {"LR-noFB": "SLD", "LR-FB": "SLI", "SR-noFB": "SSD", "SR-FB": "SSI"}
CONDS = list(TASKS)
TR, REF = 2.0, 23                      # REF: the 24th image, counted from 0

# ---------------------------------------------------------------- reading
def _get(url, size=None, tries=6, **kw):
    err = None
    for k in range(tries):
        try:
            r = requests.get(url, timeout=120, **kw)
            if r.ok and (size is None or len(r.content) == size):
                return r.content
            err = f"HTTP {r.status_code}, {len(r.content)} bytes"
        except requests.RequestException as e:
            err = repr(e)
        time.sleep(1 + 2 * k)
    raise OSError(f"{url}: {err}")

@functools.cache
def files():
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) { filename size annexed directory id urls } } }'
         % (DATASET, VERSION))
    for k in range(6):
        r = requests.post("https://openneuro.org/crn/graphql", json={"query": q}, timeout=120)
        if r.ok and r.json().get("data"):
            return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}
        time.sleep(2 + 2 * k)
    raise OSError("the snapshot could not be listed")

def content(name):
    return _get(files()[name]["urls"][0], files()[name]["size"])

def git_blob(b):
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()

def ksads_bytes(ses="ses-T1"):
    """phenotype/<ses>/ksads-pl.tsv. The archive answers its pinned address with HTTP 500; the same git object is then
    read from the dataset's GitHub mirror at the snapshot's tag, and accepted only if its git hash is the listed id."""
    f = files()[f"phenotype/{ses}/ksads-pl.tsv"]
    r = requests.get(f["urls"][0], timeout=60)
    status = r.status_code
    b = r.content if r.ok and len(r.content) == f["size"] else _get(MIRROR + f["filename"], f["size"])
    assert git_blob(b) == f["id"]
    return b, status

def tsv(name):
    return pd.read_csv(io.BytesIO(content(name)), sep="\t")

def nifti(name):
    return nib.Nifti1Image.from_bytes(gzip.decompress(content(name)))

def fname(sub, cond, what="bold.nii.gz"):
    return f"{sub}/ses-T1/func/{sub}_ses-T1_task-{TASKS.get(cond, cond)}_{what}"

def events(sub, cond):
    return tsv(fname(sub, cond, "events.tsv"))

# ---------------------------------------------------------------- subjects (O1) and behaviour (M1)
# The nine DSM-IV symptoms of each kind, as the K-SADS-PL columns name them; a symptom counts at "3", threshold.
INATT = ["Careless_Mistakes", "Difficulty_Attention", "Listening", "Difficulty_Instructions", "Difficulty_Organizing",
         "Dislikes_Avoids_Tasks", "Loses_Things", "Easily_Distracted", "Forgetful"]
HYPER = ["Fidget", "Difficulty_Seated", "Runs_Excessively", "Difficulty_Playing_Quiet", "Driven_Motor",
         "Talks_Excessively", "Blurts_Answers", "Difficulty_Waiting", "Interrupts_Intrudes"]

def subjects():
    p = tsv("participants.tsv").set_index("participant_id")
    k = pd.read_csv(io.BytesIO(ksads_bytes()[0]), sep="\t", encoding="latin-1").set_index("participant_id")
    sym = k[INATT + HYPER].apply(pd.to_numeric, errors="coerce")
    a = tsv("phenotype/ses-T1/adhd-rs.tsv").set_index("participant_id")
    w = tsv("phenotype/ses-T1/wasi.tsv").set_index("participant_id")
    d = pd.DataFrame({"age": p["age_ses-T1"], "sex": p.sex, "hand": p.handedness, "dx": p.ADHD_diagnosis,
                      "summary": k["K-SADS-PL_Summary"].fillna(""), "inatt": (sym[INATT] == 3).sum(axis=1),
                      "hyper": (sym[HYPER] == 3).sum(axis=1), "missing": sym.isna().sum(axis=1),
                      "parent": pd.to_numeric(a.ADHD_Total_Raw, errors="coerce"),
                      "piq": pd.to_numeric(w.WASI_PIQ, errors="coerce")})
    d["ksads"] = d.inatt + d.hyper
    d["ntasks"] = [sum(fname(s, c) in files() and fname(s, c, "events.tsv") in files() for c in CONDS) for s in d.index]
    return d

def aprime(h, f):
    return 0.5 if h == f else 0.5 + np.sign(h - f) * ((h - f) ** 2 + abs(h - f)) / (4 * max(h, f) - 4 * h * f)

def behaviour(ev, noresp="exclude"):
    """M1 for one scan's 2-back block. noresp: O2, 'exclude' (a) or 'error' (b)."""
    e = ev[ev.trial_type == "2-back"]
    rt, ok, target = e.response_time.notna(), e.accuracy == 1, e.correct_response == 1
    use = rt if noresp == "exclude" else pd.Series(True, e.index)
    ok = ok & rt
    n_t, n_n = (use & target).sum(), (use & ~target).sum()
    h = (use & target & ok).sum() / n_t if n_t else np.nan
    f = (use & ~target & ~ok).sum() / n_n if n_n else np.nan
    hit = e.response_time[target & ok]
    fx = ev[ev.trial_type == "baseline"]
    red = fx.correct_response == 1
    return dict(hit=h, fa=f, aprime=aprime(h, f), rt=e.response_time.mean(), rt_med=e.response_time.median(),
                rt_hit=hit.mean(), rt_hit_med=hit.median(), noresp=int((~rt).sum()), ntrials=len(e), ntarget=int(target.sum()),
                fix_all=(fx.accuracy == 1).mean(), fix_red=(fx.accuracy[red] == 1).mean(),
                fix_pressed=fx.response_time[red].notna().mean(), fix_false=fx.response_time[~red].notna().mean())

# ---------------------------------------------------------------- statistics (M2, M3)
def select(d):
    """O1, reading (b): the boys who meet the criteria of the paper (Participants, paragraphs 1 and 2). `strict`: right-handed
    boys with all four tasks; ADHD with a prior diagnosis, combined type at present, 6 or more symptoms of each kind (5
    hyperactive-impulsive ones allowed, the paper's one exception), and no other ongoing disorder than the oppositional-defiant
    and tic disorders the paper names; NC with 4 or fewer of each kind and a reviewed file that names no disorder. `wide`
    drops the conditions on other disorders, prior diagnosis and review."""
    s = d.summary.str.lower()
    base = (d.sex == 1) & (d.hand == 2) & (d.ntasks == 4)
    comb = s.str.contains("combined type") & ~s.str.contains("current primarily inattentive")
    other = s.str.contains("anxiety|depression")
    ad = base & comb & (d.inatt >= 6) & (d.hyper >= 5)
    nc = base & (d.dx == 0) & (d.inatt <= 4) & (d.hyper <= 4)
    out = pd.DataFrame(index=d.index)
    out["wide"] = np.where(ad, "ADHD", np.where(nc, "NC", ""))
    out["strict"] = np.where(ad & (d.dx == 1) & ~other, "ADHD",
                             np.where(nc & ~s.str.contains("tic disorder|not reviewed"), "NC", ""))
    return out

def anova(y, group):
    """Mixed 2 x 2 x 2 ANOVA. y: boys x 4 in the order of CONDS; group: True for ADHD. Each within-subject effect is a
    contrast score per boy, so F(1, n-2) follows from it exactly; type III (unweighted group means) for unequal groups."""
    y, g = np.asarray(y, float), np.asarray(group, bool)
    L = {"": [1, 1, 1, 1], "R": [1, 1, -1, -1], "F": [-1, 1, -1, 1], "FxR": [-1, 1, 1, -1]}
    out, n1, n0 = {}, g.sum(), (~g).sum()
    df = n1 + n0 - 2
    for k, l in L.items():
        s = y @ np.array(l) / (4 if k == "" else 2)
        a, b = s[g], s[~g]
        ms = (((a - a.mean()) ** 2).sum() + ((b - b.mean()) ** 2).sum()) / df
        se = np.sqrt(ms * (1 / n1 + 1 / n0))
        for name, est in (("G" + ("x" + k if k else ""), a.mean() - b.mean()), (k, (a.mean() + b.mean()) / 2)):
            if name:
                t = est / (se if name[0] == "G" else se / 2)
                out[name] = dict(F=t * t, p=2 * stats.t.sf(abs(t), df), est=est)
    return pd.DataFrame(out).T.assign(df=df)

def bonf(p, n=4):
    return np.minimum(np.asarray(p, float) * n, 1.0)

def groups_t(y, group):
    y, g = np.asarray(y, float), np.asarray(group, bool)
    t, p = stats.ttest_ind(y[g], y[~g], axis=0)
    return pd.DataFrame({"ADHD": y[g].mean(0), "NC": y[~g].mean(0), "t": t, "p": p, "p_x4": bonf(p)}, index=CONDS)

def pairs_t(y):
    y = np.asarray(y, float)
    r = []
    for i in range(4):
        for j in range(i + 1, 4):
            t, p = stats.ttest_rel(y[:, i], y[:, j])
            r.append((CONDS[i], CONDS[j], y[:, i].mean() - y[:, j].mean(), t, p, min(4 * p, 1)))
    return pd.DataFrame(r, columns=["a", "b", "a-b", "t", "p", "p_x4"])

# ---------------------------------------------------------------- preprocessing (M4)
def shift_operator(n, dt):
    """The n x n matrix that shifts a series by dt seconds (positive: its value dt later): a Fourier phase shift on the
    series extended by a linear ramp to twice its length, as spm_slice_timing does."""
    m = 2 * n
    w = np.linspace(0, 1, m - n + 2)[1:-1]
    v = np.eye(n)
    v = np.concatenate([v, v[:, -1:] * (1 - w) + v[:, :1] * w], 1)
    ph = np.exp(2j * np.pi * np.fft.rfftfreq(m) * dt / TR)
    ph[-1] = ph[-1].real
    return np.fft.irfft(np.fft.rfft(v, axis=1) * ph, m, axis=1)[:, :n].astype("f4")

def slice_timing(x, times, ref=TR / 2):
    """Shift each slice (axis 2) of x (float32, i j k t) to time `ref` within the TR, in place."""
    for k, t in enumerate(times):
        x[:, :, k, :] = x[:, :, k, :] @ shift_operator(x.shape[3], ref - t)
    return x

def matrix(p):
    """spm_matrix for a rigid body: translations (mm) and pitch, roll, yaw (radians) about the scanner's origin."""
    x, y, z, a, b, c = p
    rx = np.array([[1, 0, 0], [0, np.cos(a), np.sin(a)], [0, -np.sin(a), np.cos(a)]])
    ry = np.array([[np.cos(b), 0, np.sin(b)], [0, 1, 0], [-np.sin(b), 0, np.cos(b)]])
    rz = np.array([[np.cos(c), np.sin(c), 0], [-np.sin(c), np.cos(c), 0], [0, 0, 1]])
    m = np.eye(4)
    m[:3, :3], m[:3, 3] = rx @ ry @ rz, (x, y, z)
    return m

def params(m):
    b = np.arcsin(np.clip(m[0, 2], -1, 1))
    return np.array([*m[:3, 3], np.arctan2(m[1, 2], m[2, 2]), b, np.arctan2(m[0, 1], m[0, 0])])

def smooth_mm(v, fwhm, vox):
    return ndi.gaussian_filter(v, np.asarray(fwhm) / 2.3548 / np.asarray(vox), mode="nearest", truncate=3)

class Aligner:
    """Least squares rigid registration to one reference volume (the method of spm_realign: 5 mm smoothing, points
    every 4 mm inside the head). A volume's matrix M takes reference world coordinates to that volume's."""
    def __init__(self, ref, aff, sep=4, fwhm=5):
        self.aff, self.inv, self.vox, self.fwhm = aff, np.linalg.inv(aff), np.sqrt((aff[:3, :3] ** 2).sum(0)), fwhm
        r = smooth_mm(ref, fwhm, self.vox)
        step = np.maximum(np.round(sep / self.vox), 1).astype(int)
        g = np.stack(np.meshgrid(*[np.arange(1, n - 1, s) for n, s in zip(ref.shape, step)], indexing="ij"), -1).reshape(-1, 3)
        val = r[tuple(g.T)]
        keep = val > 0.5 * r[r > r.mean()].mean()
        g, self.val = g[keep], val[keep]
        grad = np.stack([(r[tuple((g + e).T)] - r[tuple((g - e).T)]) / 2 for e in np.eye(3, dtype=int)], -1)
        gw = grad @ self.inv[:3, :3]
        self.x = g @ aff[:3, :3].T + aff[:3, 3]
        self.c = self.x.mean(0)
        x = self.x - self.c
        self.J = np.column_stack([gw, gw[:, 1] * x[:, 2] - gw[:, 2] * x[:, 1], gw[:, 0] * x[:, 2] - gw[:, 2] * x[:, 0],
                                  gw[:, 0] * x[:, 1] - gw[:, 1] * x[:, 0], self.val])
        self.pinv = np.linalg.pinv(self.J)
        self.C = np.eye(4); self.C[:3, 3] = self.c

    def __call__(self, vol, start=np.eye(4), iters=30):
        v = smooth_mm(vol, self.fwhm, self.vox)
        m = start.copy()
        for _ in range(iters):
            a = self.inv @ m
            s = ndi.map_coordinates(v, (self.x @ a[:3, :3].T + a[:3, 3]).T, order=1, mode="nearest")
            d = self.pinv @ (s - self.val)
            m = m @ np.linalg.inv(self.C @ matrix(d[:6]) @ np.linalg.inv(self.C))
            if np.abs(d[:3]).max() < 1e-3 and np.abs(d[3:6]).max() < 1e-5:
                break
        return m

def realign(x, aff, ref=REF):
    al = Aligner(x[..., ref], aff)
    n = x.shape[3]
    M = [None] * n
    M[ref] = np.eye(4)
    for t in list(range(ref + 1, n)):
        M[t] = al(x[..., t], M[t - 1])
    for t in range(ref - 1, -1, -1):
        M[t] = al(x[..., t], M[t + 1])
    return np.array(M)

# ---------------------------------------------------------------- normalisation (M4)
GRID = (79, 95, 34)                                       # SPM8's default bounding box at 2 x 2 x 4 mm (O7)
GAFF = np.array([[-2., 0, 0, 78], [0, 2., 0, -112], [0, 0, 4., -50], [0, 0, 0, 1]])
GVOX = np.array([2., 2., 4.])

@functools.cache
def grid_mm():
    return np.stack(np.meshgrid(*[np.arange(n) for n in GRID], indexing="ij"), -1).reshape(-1, 3) @ GAFF[:3, :3].T + GAFF[:3, 3]

@functools.cache
def spm_image(path):
    im = nib.Nifti1Image.from_bytes(_get(SPM8 + path))
    return im.get_fdata(dtype="f4"), im.affine

def at_mm(vol, aff, mm, order=1, cval=0.0):
    a = np.linalg.inv(aff)
    return ndi.map_coordinates(vol, (mm @ a[:3, :3].T + a[:3, 3]).T, order=order, mode="constant", cval=cval)

def brain_grid():
    v, a = spm_image("apriori/brainmask.nii")
    return at_mm(v, a, grid_mm()) > 0.1

def to_ants(v, aff):
    import ants
    a = np.diag([-1., -1, 1, 1]) @ aff                     # ANTs keeps world coordinates as LPS
    sp = np.sqrt((a[:3, :3] ** 2).sum(0))
    return ants.from_numpy(np.asarray(v, "f4"), origin=a[:3, 3].tolist(), spacing=sp.tolist(), direction=a[:3, :3] / sp)

LPS = np.diag([-1., -1, 1, 1])
def rigid_matrix(tx):
    """The world (RAS) matrix of an ANTs linear transform: fixed coordinates to moving coordinates."""
    import ants
    t = ants.read_transform(tx)
    p, c = np.array(t.parameters), np.array(t.fixed_parameters)
    a, b = p[:9].reshape(3, 3), p[9:]
    m = np.eye(4)
    m[:3, :3], m[:3, 3] = a, b + c - a @ c
    return LPS @ m @ LPS

def normalise(t1, aff, seed):
    """T1 to the MNI305 template (affine, then SyN). Returns, for each point of the grid, its place in the T1's world."""
    import ants
    tv, ta = spm_image("canonical/avg305T1.nii")
    bv, ba = spm_image("apriori/brainmask.nii")
    fixed, fmask = to_ants(tv, ta), to_ants(ndi.binary_dilation(bv > 0.1, iterations=2).astype("f4"), ba)
    mov = ants.resample_image(to_ants(t1, aff), (2, 2, 2), False, 0)
    mov = ants.n4_bias_field_correction(mov, shrink_factor=4, convergence={"iters": [30, 20], "tol": 1e-5})
    # Some boys lie tilted, and one start can end in a wrong place. Three head pitches are each taken through the whole
    # registration (affine at 4 mm over the whole head, then over the brain; affine at 2 mm; SyN), and the one whose result
    # best matches the template inside the brain (correlation) is kept. No functional image enters the choice.
    inside = bv > 0.5
    score = lambda im: float(np.corrcoef(ndi.gaussian_filter(im.numpy(), 1.7)[inside], tv[inside])[0, 1])
    fixed4 = ants.resample_image(fixed, (4, 4, 4), False, 0)
    mask4 = ants.resample_image_to_target(fmask, fixed4, "nearestNeighbor")
    mov4 = ants.resample_image(ants.smooth_image(mov, 1.5), (4, 4, 4), False, 0)
    cf, cm = np.array(ants.get_center_of_mass(fixed)), np.array(ants.get_center_of_mass(mov))
    tries, made = [], []
    ants.config.set_ants_deterministic(True, seed)     # antspyx ignores a seed passed to registration()
    reg = ants.registration
    coarse = dict(aff_iterations=(100, 50, 0, 0))
    with tempfile.TemporaryDirectory() as tmp:
        for deg in (-20, 0, 20):
            r = np.deg2rad(deg)
            m = 0.85 * np.array([[1, 0, 0], [0, np.cos(r), -np.sin(r)], [0, np.sin(r), np.cos(r)]])
            f = os.path.join(tmp, f"start{deg}.mat")
            ants.write_transform(ants.create_ants_transform(transform_type="AffineTransform", dimension=3, matrix=m,
                                                            center=cf, translation=cm - cf), f)
            a1 = reg(fixed4, mov4, "Affine", initial_transform=f, aff_shrink_factors=(2, 1, 1, 1), aff_smoothing_sigmas=(1, 0, 0, 0), **coarse)
            a2 = reg(fixed4, mov4, "Affine", initial_transform=a1["fwdtransforms"][0], mask=mask4, aff_shrink_factors=(1, 1, 1, 1),
                     aff_smoothing_sigmas=(0, 0, 0, 0), **coarse)
            a3 = reg(fixed, mov, "Affine", initial_transform=a2["fwdtransforms"][0], mask=fmask)
            r = reg(fixed, mov, "SyNOnly", initial_transform=a3["fwdtransforms"][0], mask=fmask, syn_metric="mattes",
                    syn_sampling=32, reg_iterations=(40, 20, 0), flow_sigma=4, total_sigma=0.5)
            made += a1["fwdtransforms"] + a2["fwdtransforms"] + a3["fwdtransforms"] + r["fwdtransforms"] + r["invtransforms"]
            tries.append((score(ants.apply_transforms(fixed, mov, r["fwdtransforms"])), deg, r["fwdtransforms"]))
    best, _, fwd = max(tries)
    gridimg = to_ants(np.zeros(GRID), GAFF)
    ijk = np.stack(np.meshgrid(*[np.arange(n) for n in t1.shape], indexing="ij"), -1)
    w = (ijk @ aff[:3, :3].T + aff[:3, 3]).astype("f4")
    # coordinate images resampled through the transform give where each grid point falls in the T1
    out = np.stack([ants.apply_transforms(gridimg, to_ants(w[..., d], aff), fwd, "linear",
                                          defaultvalue=1e4).numpy().reshape(-1) for d in range(3)], -1)
    q = dict(match=best, warped=ants.apply_transforms(gridimg, mov, fwd, "linear").numpy().reshape(-1).astype("f4"))
    for f in set(made):
        if os.path.exists(f):
            os.remove(f)
    return out, q

def coregister(epi, eaff, t1, taff, seed):
    """Rigid, mutual information. Returns the matrix from T1 world to EPI world."""
    import ants
    ants.config.set_ants_deterministic(True, seed)
    r = ants.registration(to_ants(epi, eaff), ants.resample_image(to_ants(t1, taff), (2, 2, 2), False, 0), "Rigid")
    m = np.linalg.inv(rigid_matrix(r["fwdtransforms"][0]))
    os.remove(r["fwdtransforms"][0])
    return m

# ---------------------------------------------------------------- first level (M5)
def hrf(dt):
    """SPM8's canonical response (spm_hrf with its default parameters), sum 1."""
    u = np.arange(0, 32 + dt / 2, dt)
    h = stats.gamma.pdf(u, 6) - stats.gamma.pdf(u, 16) / 6
    return h / h.sum()

MAIN = dict(dur=0.0, fix="correct", motion=False, trials="correct", oneback=True)
MODELS = {"main": {}, "O4b 2 s events": dict(dur=2.0), "O5b all fixation trials": dict(fix="all"),
          "O6b movement regressors": dict(motion=True), "all trials": dict(trials="all", fix="all"),
          "1-back not modelled": dict(oneback=False)}

def design(ev, n, rp, dur, fix, motion, trials, oneback, shift=0.0):
    dt, up = TR / 16, 16
    ok = ev.accuracy == 1
    ok &= ev.response_time.notna() | (ev.trial_type == "baseline")
    sel = {"2-back": (ev.trial_type == "2-back") & (ok | (trials == "all")),
           "fixation": (ev.trial_type == "baseline") & (ok | (fix == "all"))}
    if oneback:
        sel["1-back"] = (ev.trial_type == "1-back") & (ok | (trials == "all"))
    cols = []
    for m in sel.values():
        u = np.zeros((n + 20) * up)
        for o in ev.onset[m] + shift:
            i = int(round(o / dt)) + 10 * up
            j = i + max(int(round(dur / dt)), 1)
            u[i:j] += 1.0 if dur else 1 / dt
        c = np.convolve(u, hrf(dt))[10 * up:]
        cols.append(c[up // 2::up][:n])                    # sampled at the middle of each TR, the slice timing reference
    if motion:
        cols += list((rp - rp.mean(0)).T)
    X = np.column_stack(cols)
    k = int(np.floor(2 * n * TR / 256 + 1))                # the number of cosines of spm_filter at 256 s
    C = np.column_stack([np.cos(np.pi * (np.arange(n) + .5) * i / n) for i in range(k)])
    return np.column_stack([X, C])

def glm(Y, X, w):
    """Contrast 2-back minus fixation. Y: images x voxels; w: image weights. One AR(1) coefficient for the scan."""
    r = Y - X @ (np.linalg.pinv(X) @ Y)
    v = (r ** 2).sum(0) > 0
    rho = float((r[1:, v] * r[:-1, v]).sum() / (r[:, v] ** 2).sum())
    def white(a):
        b = a.copy(); b[1:] -= rho * a[:-1]; b[0] *= np.sqrt(1 - rho ** 2)
        return b * w[:, None]
    b = np.linalg.pinv(white(X)) @ white(Y)
    return (b[0] - b[1]).astype("f4"), rho

def scan(sub, cond):
    """One scan: read, slice timing, realignment."""
    im = nifti(fname(sub, cond))
    x, aff = np.asanyarray(im.dataobj).astype("f4"), im.affine
    x = slice_timing(x, sidecar(cond)["SliceTiming"])
    M = realign(x, aff)
    return x, aff, M

@functools.cache
def sidecar(cond):
    return json.loads(content(f"task-{TASKS[cond]}_bold.json"))

def head_movement(rp):
    """Table 1: per axis, the largest distance between two images, and the sum of squared steps over the image count."""
    return np.concatenate([np.ptp(rp, axis=0), (np.diff(rp, axis=0) ** 2).sum(0) / len(rp)])

# The registration tool samples voxels at random, so it takes a seed, from the first imaging claim (protocol, step 3).
SEED = zlib.crc32(b"hammer-2015/table4-activated-network-nc") % 2 ** 31

def subject(sub, models=MODELS, seed=SEED):
    """All of M4 and M5 for one boy: contrast maps (models x conditions x brain voxels), masks and movement."""
    t0 = time.time()
    brain = brain_grid()
    im = nifti(f"{sub}/ses-T1/anat/{sub}_ses-T1_T1w.nii.gz")
    t1, taff = im.get_fdata(dtype="f4"), im.affine
    place, q = normalise(t1, taff, seed)
    seen = (place < 9e3).all(1)[brain]
    con = np.full((len(models), 4, brain.sum()), np.nan, "f4")
    out = dict(sub=sub, move=[], rp=[], nbad=[], nvol=[], rho=[], mask=[], epi=[], shape=[])
    first = None
    for c, cond in enumerate(CONDS):
        x, aff, M = scan(sub, cond)
        n = x.shape[3]
        ref = x[..., REF].copy()
        if first is None:
            first = (Aligner(ref, aff), coregister(x.mean(3), aff, t1, taff, seed))
            S = np.eye(4)
        else:
            S = first[0](ref) if x.shape[:3] == first[2] and np.allclose(aff, first[3]) else None
            if S is None:                                    # a scan with another geometry is coregistered by itself
                S = coregister(x.mean(3), aff, t1, taff, seed) @ np.linalg.inv(first[1])
        if len(first) == 2:
            first = (*first, x.shape[:3], aff)
        rp = np.array([params(m) for m in M])
        bad = (np.abs(rp[:, :3]) > 4).any(1)                 # more than 4 mm in x, y or z from the 24th image
        pts = place @ (S @ first[1])[:3, :3].T + (S @ first[1])[:3, 3]
        ia = np.linalg.inv(aff)
        Y = np.empty((n, brain.sum()), "f4")
        glob = []
        for t in range(n):                                   # the whole bounding box, so that smoothing and the global mean are SPM8's
            a = ia @ M[t]
            vol = ndi.map_coordinates(x[..., t], (pts @ a[:3, :3].T + a[:3, 3]).T, order=1, mode="constant").reshape(GRID)
            vol = smooth_mm(vol, (4, 4, 8), GVOX).reshape(-1)
            glob.append(vol[vol > vol.mean() / 8].mean())    # spm_global
            Y[t] = vol[brain]
        good = np.flatnonzero(~bad)
        for t in np.flatnonzero(bad):                        # interpolated from the nearest images on each side
            lo, hi = good[good < t], good[good > t]
            near = [*lo[-1:], *hi[:1]]
            Y[t] = Y[near].mean(0)
        g = np.mean(glob)
        out["mask"].append((Y > 0.8 * g).all(0) & seen)
        out["epi"].append((Y.mean(0) / g).astype("f4"))
        Y *= 100 / g
        ev = events(sub, cond)
        w = np.where(bad, 0.01, 1.0)
        for k, o in enumerate(models.values()):
            con[k, c], rho = glm(Y, design(ev, n, rp, **{**MAIN, **o}), w)
            if k == 0:
                out["rho"].append(rho)
        out["move"].append(head_movement(rp)); out["rp"].append(rp); out["nbad"].append(int(bad.sum())); out["nvol"].append(n)
        out["shape"].append(x.shape)
        del x, Y
    return {**out, "con": con, "t1": q["warped"][brain], "match": q["match"], "seconds": time.time() - t0}
