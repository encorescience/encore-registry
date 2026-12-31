"""Loading and imaging pipeline for OpenNeuro ds000001 1.0.0 (Schonberg et al. 2012, balloon task).

Where each choice comes from ("Method F" and "Method B" are the readings named in the opening comment of
claims/schonberg-2012.yaml, which cite the paper; "FEAT" is the script featlib.tcl of FSL 4.1.6 itself):

- Software: FSL 4.1.6 (paper, Image preprocessing: "conducted using FSL 4.1.6 software tools"), the amd64 build
  of Debian 6, unpacked from archive.debian.org and checked against the SHA256 of each package (PACKAGES).
  FSL works on files, so each run is read into memory from the archive and its intermediate images go to a
  temporary directory that is deleted when the run is done. No dataset file is saved as downloaded.
- Preprocessing (`preprocess`): the first two volumes dropped, MCFLIRT, BET, 5 mm smoothing, highpass sigma
  50 s, FLIRT EPI to T2 inplane to MPRAGE to MNI (paper, Image preprocessing). Command order, thresholds,
  SUSAN, grand-mean scaling to 10000, and degrees of freedom of the three FLIRT steps (3, 6, 12) are the
  defaults of FEAT in FSL 4.1.6: standard choices, not stated in the paper.
- First level (`design`, `first_level`): Method F. Double-gamma HRF, temporal derivatives, RT regressors
  orthogonalised to their average regressor, FILM prewhitening with FEAT's options (-sa -ms 5).
- Runs combined by fixed effects; group by FLAME 1 with outlier de-weighting (`group`); clusters at Z > 2.3,
  corrected p < 0.05 by random field theory (paper, fMRI Analysis).
- Onsets are timed from the first acquired volume: 4 s are taken off after dropping two volumes (reading F5,
  settled in the notebook by `lag_scan`). The model "F5 0 s" times them from the first kept volume, as a check.
"""
import concurrent.futures as cf
import gzip
import hashlib
import io
import json
import lzma
import os
import shutil
import subprocess
import tarfile
import tempfile
import time
import urllib.request
from pathlib import Path

import nibabel as nib
import numpy as np
import pandas as pd
from scipy import ndimage

DATASET, TAG = "ds000001", "1.0.0"
TASK = "task-balloonanalogrisktask"
SUBJECTS = [f"sub-{i:02d}" for i in range(1, 17)]
RUNS = [1, 2, 3]
TR, N_DROP, HP_SIGMA_S, FWHM = 2.0, 2, 50.0, 5.0   # paper: Image preprocessing and registration
Z_THRESH, P_THRESH = 2.3, 0.05                     # paper: fMRI Analysis

DEB = "http://archive.debian.org/debian/pool/"
NEURO = "http://neuro.debian.net/debian/pool/non-free/f/fsldata/"
PACKAGES = {
    DEB + "non-free/f/fsl/fsl-4.1_4.1.6-4_amd64.deb":
        "0d5725216ff9f6c81562460f9c2540911d2114579d784bb51d6af024087518c2",
    DEB + "main/n/newmat/libnewmat10ldbl_1.10.4-5_amd64.deb":
        "420f894ddbe496055b7cbf5caedc368a50a0314bcdcdc775642c387ed718de98",
    DEB + "main/n/nifticlib/libnifti2_2.0.0-1_amd64.deb":
        "f2c65d3a1126b1dbc4d12312ddd059c7ce89c9ce0472930b5462c86202f11732",
    DEB + "main/libp/libpng/libpng12-0_1.2.44-1+squeeze4_amd64.deb":
        "f06e29ef81734bddbd024f7800c18793969c784b9a03d31d02c0b6fd4433ddca",
    DEB + "main/libg/libgd2/libgd2-noxpm_2.0.36~rc1~dfsg-5_amd64.deb":
        "4c1ce4577f895f66785f2ceb7061f5f0d67c1069d494e1359521aa3fb7edb49a",
    DEB + "main/libg/libgdchart-gd2/libgdchart-gd2-noxpm_0.11.5-7_amd64.deb":
        "55b39d13635ce898bdbe3924c643b304590f6d1c532dcab64a52a8b8d98a25cc",
    DEB + "main/libj/libjpeg6b/libjpeg62_6b1-1_amd64.deb":
        "5af1da2301c795c156917913b2d02a09ce2b7255f103202f20874c785ed755ff",
    NEURO + "fsl-mni152-templates_5.0.7-2_all.deb":
        "8c046964acbdfad79b97bd979d8164148454f316b977c90cd093e92e5d4ec4dc",
    NEURO + "fsl-harvard-oxford-atlases_5.0.7-2_all.deb":
        "235a9be15b8061caf2ab9caaaab41ffacaf025232b0507259f660218a01249b4",
}


# ---------------------------------------------------------------- reading
def fetch(url, tries=6, data=None, headers=None):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, data=data, headers={"User-Agent": "Mozilla/5.0", **(headers or {})})
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def snapshot_files(tag=TAG):
    """The snapshot's file list: name -> size, id (checksum) and the pinned url."""
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size annexed directory id urls } } }' % (DATASET, tag))
    raw = fetch("https://openneuro.org/crn/graphql", data=json.dumps({"query": q}).encode(),
                headers={"Content-Type": "application/json"})
    return {f["filename"]: f for f in json.loads(raw)["data"]["snapshot"]["files"] if not f["directory"]}


def bold_name(sub, run):
    return f"{sub}/func/{sub}_{TASK}_run-{run:02d}_bold.nii.gz"


def load_events(files):
    """All events files as one table, with subject and run."""
    keys = [(s, r) for s in SUBJECTS for r in RUNS]
    with cf.ThreadPoolExecutor(8) as ex:
        raw = list(ex.map(lambda k: fetch(files[bold_name(*k).replace("_bold.nii.gz", "_events.tsv")]["urls"][0]), keys))
    out = []
    for (s, r), b in zip(keys, raw):
        d = pd.read_csv(io.BytesIO(b), sep="\t")
        d.insert(0, "run", r)
        d.insert(0, "sub", s)
        out.append(d)
    return pd.concat(out, ignore_index=True)


def load_image(entry):
    return nib.Nifti1Image.from_bytes(gzip.decompress(fetch(entry["urls"][0])))


def build_trials(ev):
    """Trials rebuilt from the events: pumps follow each other while their demeaned number rises by one, and a
    cash-out or explosion closes a reward trial (a cash-out with no pump before it is a trial of zero pumps).
    Gives per trial the pumps that expanded the balloon (n), the end, its demeaned number and the mean pump RT."""
    rows = []
    for (s, r), g in ev.sort_values(["sub", "run", "onset"], kind="stable").groupby(["sub", "run"]):
        cur = None
        for t in g.itertuples():
            k = t.trial_type
            if k in ("pumps_demean", "control_pumps_demean"):
                v = getattr(t, k)
                if cur is None or cur["kind"] != k or not np.isclose(v - cur["last"], 1, atol=.01):
                    if cur:
                        rows.append(cur)
                    cur = dict(sub=s, run=r, kind=k, n=0, first=v, end="none", t0=t.onset, rts=[])
                cur["n"] += 1
                cur["last"], cur["t_last"] = v, t.onset
                cur["rts"].append(t.response_time)
            else:
                if cur is None or cur["kind"] != "pumps_demean":
                    if cur:
                        rows.append(cur)
                    cur = dict(sub=s, run=r, kind="pumps_demean", n=0, first=np.nan, last=np.nan, t0=t.onset, rts=[])
                cur.update(end=k.split("_")[0], end_demean=getattr(t, k), end_rt=t.response_time, t_end=t.onset)
                rows.append(cur)
                cur = None
        if cur:
            rows.append(cur)
    T = pd.DataFrame(rows)
    T["kind"] = T.kind.map({"pumps_demean": "reward", "control_pumps_demean": "control"})
    return T


# ---------------------------------------------------------------- FSL
class FSL:
    """FSL 4.1.6, unpacked under a temporary directory."""

    def __init__(self, root):
        self.root = Path(root)
        self.bin = self.root / "usr/lib/fsl/4.1"
        self.mni = self.root / "usr/share/data/fsl-mni152-templates"
        self.atlas = self.root / "usr/share/data/harvard-oxford-atlases"
        self.env = {"FSLDIR": str(self.root / "usr/share/fsl/4.1"), "FSLOUTPUTTYPE": "NIFTI", "PATH": "/usr/bin:/bin",
                    "LC_ALL": "C", "LD_LIBRARY_PATH": ":".join(map(str, [self.bin, self.root / "usr/lib", self.root / "lib"]))}

    def __call__(self, cmd, cwd):
        prog, *args = [str(c) for c in (cmd.split() if isinstance(cmd, str) else cmd)]
        p = subprocess.run([str(self.bin / prog), *args], cwd=cwd, env=self.env, capture_output=True, text=True)
        if p.returncode:
            raise RuntimeError(f"{prog} {args}: {p.stdout[-800:]} {p.stderr[-800:]}")
        return p.stdout


def _deb_payload(b):
    """The data archive of a .deb (an ar archive)."""
    pos = 8
    while pos < len(b):
        name, size = b[pos:pos + 16].decode().strip().rstrip("/"), int(b[pos + 48:pos + 58])
        body = b[pos + 60:pos + 60 + size]
        if name.startswith("data.tar"):
            return {"gz": gzip.decompress, "xz": lzma.decompress}[name.split(".")[-1]](body)
        pos += 60 + size + size % 2
    raise ValueError("no data archive in package")


def install_fsl(root):
    for url, sha in PACKAGES.items():
        b = fetch(url)
        assert hashlib.sha256(b).hexdigest() == sha, url
        tarfile.open(fileobj=io.BytesIO(_deb_payload(b))).extractall(root, filter="tar")
    return FSL(root)


# ---------------------------------------------------------------- first level: preprocessing
def save(arr, like, path, dtype="float32"):
    h = like.header.copy()
    h.set_data_dtype(dtype)
    h["scl_slope"], h["scl_inter"] = 1, 0
    nib.save(nib.Nifti1Image(np.asarray(arr, dtype), like.affine, h), path)


def structural(fsl, files, sub, d):
    """BET of the inplane T2 and the MPRAGE, and their registrations to each other and to MNI152 2 mm."""
    d = Path(d)
    for src, dst in [("inplaneT2", "initial_highres"), ("T1w", "highres")]:
        im = load_image(files[f"{sub}/anat/{sub}_{src}.nii.gz"])
        save(np.asarray(im.dataobj), im, d / f"{dst}_head.nii")
        fsl(f"bet2 {dst}_head {dst} -f 0.5", d)
    s = "-cost corratio -searchrx -90 90 -searchry -90 90 -searchrz -90 90 -interp trilinear"
    fsl(f"flirt -ref highres -in initial_highres -omat ih2h.mat -dof 6 {s}", d)
    fsl(f"flirt -ref {fsl.mni}/MNI152_T1_2mm_brain -in highres -out highres2standard -omat h2s.mat -dof 12 {s}", d)


def preprocess(fsl, files, sub, run, d, sd):
    """FEAT's prestats and registration for one run. Leaves filtered_func_data, mask, mc.par and ef2s.mat in d."""
    d = Path(d)
    im = load_image(files[bold_name(sub, run)])
    a = np.asarray(im.dataobj)
    info = dict(sub=sub, run=run, slices=a.shape[2], volumes=a.shape[3],
                first_volumes=(a[..., :4].mean((0, 1, 2)) / a[..., 4:].mean()).round(4).tolist())
    save(a[..., N_DROP:], im, d / "pre.nii")
    del a
    nv = im.shape[3] - N_DROP
    fsl(f"fslroi pre example_func {nv // 2} 1", d)
    fsl(f"mcflirt -in pre -out mcf -mats -plots -refvol {nv // 2} -rmsrel -rmsabs", d)
    os.rename(d / "mcf.par", d / "mc.par")
    fsl("fslmaths mcf -Tmean mean_func", d)
    fsl("bet2 mean_func mask -f 0.3 -n -m", d)
    os.rename(d / "mask_mask.nii", d / "mask.nii")
    fsl("fslmaths mcf -mas mask bet", d)
    p2, p98 = map(float, fsl("fslstats bet -p 2 -p 98", d).split())
    fsl(f"fslmaths bet -thr {p2 + .1 * (p98 - p2)} -Tmin -bin mask -odt char", d)
    med = float(fsl("fslstats mcf -k mask -p 50", d))
    fsl("fslmaths mask -dilF mask", d)
    fsl("fslmaths mcf -mas mask thresh", d)
    fsl("fslmaths thresh -Tmean mean_func", d)
    bt = (med - p2) * .75
    fsl(f"susan thresh {bt} {FWHM / 2.355} 3 1 1 mean_func {bt} smooth", d)
    fsl(f"fslmaths smooth -mas mask -mul {10000 / med} -bptf {HP_SIGMA_S / TR} -1 filtered_func_data", d)
    fsl(f"flirt -ref {sd}/initial_highres -in example_func -omat ef2ih.mat -cost corratio -dof 6 "
        f"-schedule {fsl.env['FSLDIR']}/etc/flirtsch/sch3Dtrans_3dof -searchrx -90 90 -searchry -90 90 "
        "-searchrz -90 90 -interp trilinear", d)
    M = [np.loadtxt(p) for p in (d / "ef2ih.mat", Path(sd) / "ih2h.mat", Path(sd) / "h2s.mat")]
    np.savetxt(d / "ef2s.mat", M[2] @ M[1] @ M[0])
    par = np.loadtxt(d / "mc.par")
    info["max_translation_mm"] = float(np.abs(par[:, 3:]).max())
    info["max_rotation_deg"] = float(np.degrees(np.abs(par[:, :3]).max()))
    for f in ("pre", "mcf", "bet", "thresh", "smooth", "smooth_usan_size"):
        (d / f"{f}.nii").unlink(missing_ok=True)
    return info


# ---------------------------------------------------------------- first level: model
EVS = ["pump_avg", "pump_par", "pump_rt", "cash_avg", "cash_par", "cash_rt",
       "expl_avg", "expl_par", "ctrl_avg", "ctrl_par", "ctrl_rt"]          # rt is orthogonalised to avg
CONTRASTS = {                      # Method F contrasts; each negative is read from the same fit
    "pump_par-ctrl_par": {"pump_par": 1, "ctrl_par": -1}, "pump_avg-ctrl_avg": {"pump_avg": 1, "ctrl_avg": -1},
    "pump_rt-ctrl_rt": {"pump_rt": 1, "ctrl_rt": -1}, "pump_par": {"pump_par": 1}, "ctrl_par": {"ctrl_par": 1},
    "cash_par": {"cash_par": 1}, "cash_avg": {"cash_avg": 1}, "cash_rt": {"cash_rt": 1},
    "expl_par": {"expl_par": 1}, "expl_avg": {"expl_avg": 1},
    "cash_avg_F4b": {"cash_avg": 1}, "expl_avg_F4b": {"expl_avg": 1}}      # completed per run in run_contrasts
MODELS = {                         # one detail changed at a time, as Method F asks
    "main": {}, "F2b": {"motion": True}, "F3b": {"end_duration": "pump"}, "F7b": {"split": True},
    "deposited": {"fixed": True}, "F5 0 s": {"shift": 0.0}}


def durations(ev, model):
    """Fixed durations (s) of the average and parametric regressors, from the RTs of all participants."""
    opt = MODELS[model]
    if opt.get("fixed"):           # the constant in the dataset's own duration column
        c = float(ev.duration.iloc[0])
        return dict(pump=c, ctrl=c, cash=c, expl=c)
    rt = {k: ev.response_time[ev.trial_type == f"{v}_demean"].mean()
          for k, v in dict(pump="pumps", ctrl="control_pumps", cash="cash").items()}
    both = ev.response_time[ev.trial_type.isin(["pumps_demean", "control_pumps_demean"])].mean()
    pump, ctrl = (rt["pump"], rt["ctrl"]) if opt.get("split") else (both, both)
    return dict(pump=pump, ctrl=ctrl, cash=both if opt.get("end_duration") else rt["cash"], expl=both)


def run_contrasts(trials, sub, run):
    """CONTRASTS with F4b completed: demeaning by the participant's mean instead of the run's moves the average
    estimate by minus (run mean - participant mean) times the parametric one, and leaves the latter as it is."""
    C = {k: dict(v) for k, v in CONTRASTS.items()}
    for e, end in (("cash", "cash"), ("expl", "explode")):
        t = trials[(trials["sub"] == sub) & (trials.end == end)]
        C[f"{e}_avg_F4b"][f"{e}_par"] = -(t.n[t.run == run].mean() - t.n.mean())
    return C


def design(fsl, ev, trials, sub, run, model, d, nvol, shift=None):
    """Writes EV files and an fsf, and has FSL's feat_model build design.mat and design.con.
    Onsets are moved by `shift` seconds, by default the model's own: -4 s but for the model "F5 0 s"."""
    d = Path(d)
    if shift is None:
        shift = MODELS[model].get("shift", -N_DROP * TR)
    g = ev[(ev["sub"] == sub) & (ev.run == run)]
    dur = durations(ev, model)
    empty = []
    for i, name in enumerate(EVS, 1):
        kind, what = name.split("_")
        tt = dict(pump="pumps_demean", ctrl="control_pumps_demean", cash="cash_demean", expl="explode_demean")[kind]
        e = g[g.trial_type == tt]
        w = e[tt].to_numpy() if what == "par" else np.ones(len(e))
        if not np.abs(w).max() > .01:      # every event at the same pump number: nothing to modulate
            empty.append(name)
        length = e.response_time.fillna(dur[kind]).to_numpy() if what == "rt" else np.full(len(e), dur[kind])
        np.savetxt(d / f"ev{i}.txt", np.c_[e.onset.to_numpy() + shift, length, w], fmt="%.4f")
    n, C = len(EVS), run_contrasts(trials, sub, run)
    s = {"level": 1, "tr": TR, "npts": nvol, "ndelete": 0, "evs_orig": n, "evs_real": 2 * n, "evs_vox": 0,
         "ncon_orig": len(C), "ncon_real": len(C), "nftests_orig": 0, "nftests_real": 0, "critical_z": 5.3,
         "noise": .66, "noisear": .34, "temphp_yn": 1, "templp_yn": 0, "paradigm_hp": 2 * HP_SIGMA_S,
         "version": 5.98, "constcol": 0, "con_mode": "real", "con_mode_old": "real", "analysis": 7,
         "filtering_yn": 1, "stats_yn": 1, "poststats_yn": 1, "multiple": 1, "inmelodic": 0, "motionevs": 0}
    for i, name in enumerate(EVS, 1):
        s.update({f"evtitle{i}": f'"{name}"', f"shape{i}": 3, f"convolve{i}": 3, f"convolve_phase{i}": 0,
                  f"tempfilt_yn{i}": 1, f"deriv_yn{i}": 1, f"custom{i}": f'"{d}/ev{i}.txt"'})
        for j in range(n + 1):
            s[f"ortho{i}.{j}"] = int(name.endswith("_rt") and (j == 0 or j == i - 2))
    for c, (cname, w) in enumerate(C.items(), 1):
        s[f"conpic_real.{c}"], s[f"conname_real.{c}"] = 1, f'"{cname}"'
        for i, name in enumerate(EVS):
            s[f"con_real{c}.{2 * i + 1}"], s[f"con_real{c}.{2 * i + 2}"] = w.get(name, 0), 0
    (d / "design.fsf").write_text("".join(f"set fmri({k}) {v}\n" for k, v in s.items()))
    fsl("feat_model design" + (" mc.par" if MODELS[model].get("motion") else ""), d)
    return empty


def read_mat(path):
    return np.loadtxt(io.StringIO(Path(path).read_text().split("/Matrix")[1]))


def read_contrasts(path):
    return np.atleast_2d(read_mat(path))


def film(d, thresh=1000.0, ms=5.0):
    """The computation of FSL 4.1.6's film_gls with FEAT's options (-sa -ms 5), over all voxels at once.

    The program forms a time x time projection matrix for every voxel and takes about four minutes a run. This
    does the same steps with arrays: residuals of ordinary least squares; their raw autocorrelation, smoothed
    within tissue (SUSAN on the middle volume) up to lag sqrt(volumes) and Tukey-tapered; prewhitening of data
    and design by that spectrum; least squares again. The imaging notebook compares it with the program's output."""
    d = Path(d)
    im = nib.load(d / "filtered_func_data.nii")
    Y = np.asarray(im.dataobj, "f4")
    X = read_mat(d / "design.mat")
    used = np.abs(X).max(0) > 1e-8
    X = X[:, used]
    n, p = X.shape
    ref = Y[..., n // 2 - 1].astype("f8")
    mean = Y.mean(-1)
    mask = (mean > thresh) & (Y.var(-1) > 1e-10)
    y = (Y[mask].astype("f8") - Y[mask].astype("f8").mean(1, keepdims=True))        # voxels x time
    del Y
    r = y - (y @ X) @ np.linalg.pinv(X.T @ X) @ X.T
    M, nz = int(2 * np.sqrt(n)) // 2, 2 ** int(np.ceil(np.log2(n)))
    ac = np.fft.irfft(np.abs(np.fft.rfft(r, nz, axis=1)) ** 2, nz, axis=1)[:, :M]
    ac /= (n - 1 - np.arange(M)) * r.var(1, ddof=1, keepdims=True)
    # threshold for "same tissue": a third of the spread of the middle volume above its mode
    v = ref[mask]
    bins = max(len(v) // 200, 1)
    h = np.bincount(np.clip(((v - v.min()) * bins / np.ptp(v)).astype(int), 0, bins - 1), minlength=bins)
    mode = (np.argmax(h[:-1]) + 1) * np.ptp(v) / bins + v.min()
    bt = int(np.sqrt(((v[v > mode] - mode) ** 2).sum() / len(v))) // 3
    zoom = np.array(im.header.get_zooms()[:3], float)
    R = np.ceil(ms * 2 / zoom).astype(int)
    pad = [(q, q) for q in R]
    inside = np.pad(np.ones(mask.shape), pad)
    refp = np.pad(ref, pad)
    A = np.zeros(mask.shape + (M - 1,))
    A[mask] = ac[:, 1:]
    A = np.pad(A, pad + [(0, 0)])
    ix = np.argwhere(mask) + R
    num, den = np.zeros((len(ix), M - 1)), np.zeros(len(ix))
    for off in np.ndindex(*(2 * R + 1)):
        o = np.array(off) - R
        j = tuple((ix + o).T)
        w = np.exp(-((o * zoom) ** 2).sum() / (2 * ms ** 2)) * np.exp(-((refp[j] - v) / bt) ** 2) * inside[j]
        num += w[:, None] * A[j]
        den += w
    ac[:, 1:] = num / den[:, None]
    ac *= .5 * (1 + np.cos(np.pi * np.arange(1, M + 1) / M))
    full = np.zeros((len(ac), nz))
    full[:, :M] = ac
    full[:, -(M - 1):] = ac[:, :0:-1]
    S = np.abs(np.fft.rfft(full, axis=1).real)
    del full, A, num
    S[:, 0] = np.inf                                       # the constant is removed
    F = 1 / np.sqrt(S)
    F /= np.sqrt((2 * (F ** 2).sum(1) - F[:, -1] ** 2) / nz)[:, None]
    yw = np.fft.irfft(np.fft.rfft(y, nz, axis=1) * F, nz, axis=1)[:, :n]
    xm = X.mean(0)
    Xf = np.fft.rfft((X - xm).T, nz, axis=1)
    C = read_contrasts(d / "design.con")[:, :len(used)]
    lost = np.abs(C[:, ~used]).sum(1) > 0
    C = C[:, used]
    cope, var = np.zeros((len(C), len(y))), np.zeros((len(C), len(y)))
    for i in range(0, len(y), 1000):
        q = slice(i, i + 1000)
        Xw = np.fft.irfft(Xf[None] * F[q, None], nz, axis=2)[..., :n] + xm[:, None]     # voxels x EV x time
        G = np.linalg.inv(Xw @ Xw.transpose(0, 2, 1))
        B = (G @ (Xw @ yw[q][..., None]))[..., 0]
        res = yw[q] - (B[:, None] @ Xw)[:, 0]
        s2 = (res ** 2).sum(1) / (n - p)
        cope[:, q] = C @ B.T
        var[:, q] = np.einsum("ci,vij,cj->cv", C, G, C, optimize=True) * s2
    out = np.zeros((2, len(C)) + mask.shape, "f4")
    out[0][:, mask], out[1][:, mask] = cope, var
    out[:, lost] = 0
    return out, float(n - len(used))


def first_level(fsl, d, program=False):
    """FILM and the contrasts for the design in d: name -> (cope, varcope) in native space, and the dof. With
    program=True, FSL's own film_gls and contrast_mgr are run in place of `film`."""
    d = Path(d)
    if not program:
        out, dof = film(d)
        return {c: out[:, i] for i, c in enumerate(CONTRASTS)}, dof
    shutil.rmtree(d / "stats", ignore_errors=True)
    fsl("film_gls -rn stats -sa -ms 5 filtered_func_data design.mat 1000", d)
    fsl("contrast_mgr stats design.con", d)
    out = {}
    for c, name in enumerate(CONTRASTS, 1):
        out[name] = [np.asarray(nib.load(d / f"stats/{k}{c}.nii").dataobj, "f4") for k in ("cope", "varcope")]
    dof = float((d / "stats/dof").read_text())
    shutil.rmtree(d / "stats")
    return out, dof


class ToStandard:
    """Trilinear resampling to MNI152 2 mm through a FLIRT matrix (what `flirt -applyxfm` does; compared with it
    in the notebook)."""

    def __init__(self, fsl, d):
        ref, src = nib.load(fsl.mni / "MNI152_T1_2mm_brain.nii.gz"), nib.load(Path(d) / "example_func.nii")

        def vox2fsl(im):                   # FLIRT's scaled-voxel coordinates, x flipped for neurological storage
            S = np.diag([*im.header.get_zooms()[:3], 1.0])
            if np.linalg.det(im.affine[:3, :3]) > 0:
                S = S @ np.array([[-1, 0, 0, im.shape[0] - 1], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.0]])
            return S
        M = np.linalg.inv(vox2fsl(src)) @ np.linalg.inv(np.loadtxt(Path(d) / "ef2s.mat")) @ vox2fsl(ref)
        self.brain = np.asarray(nib.load(fsl.mni / "MNI152_T1_2mm_brain_mask.nii.gz").dataobj) > 0
        ijk = np.c_[np.argwhere(self.brain), np.ones(self.brain.sum())]
        self.xyz = (M @ ijk.T)[:3]
        self.shape = self.brain.shape

    def __call__(self, vol, order=1):
        return ndimage.map_coordinates(np.asarray(vol, "f4"), self.xyz, order=order, mode="constant", cval=0)


SHIFTS = [-10, -8, -6, -4, -2, 0, 2, 4]


def lag_scan(fsl, ev, trials, sub, run, d, nvol):
    """Variance explained (mean over brain voxels, %) by the main model without derivatives when the onsets are
    moved by each of SHIFTS seconds against the kept volumes: -4 is timing from the first acquired volume, 0 from
    the first kept one (reading F5)."""
    d = Path(d)
    Y = np.asarray(nib.load(d / "filtered_func_data.nii").dataobj, "f4")
    y = Y[np.asarray(nib.load(d / "mask.nii").dataobj) > 0]
    y = y - y.mean(1, keepdims=True)
    y = y[y.var(1) > 0]
    out = []
    for s in SHIFTS:
        design(fsl, ev, trials, sub, run, "main", d, nvol, shift=s)
        q = np.linalg.svd(read_mat(d / "design.mat")[:, ::2], full_matrices=False)
        U = q[0][:, q[1] > 1e-6 * q[1][0]].astype("f4")
        out.append(float((((y @ U) ** 2).sum(1) / (y ** 2).sum(1)).mean() * 100))
    return out


def subject_level(fsl, files, ev, trials, sub, models, tmp):
    """One participant: structurals, three runs, every model. Writes to tmp the fixed-effects cope and varcope of
    each model and contrast inside the MNI brain mask (NaN where a run has no data), and returns their file, the
    degrees of freedom, per-run information and the MPRAGE and mean EPI in MNI space."""
    out, info = {}, []
    with tempfile.TemporaryDirectory(dir=tmp) as top:
        sd = Path(top) / "anat"
        sd.mkdir()
        structural(fsl, files, sub, sd)
        h2s = np.asarray(nib.load(sd / "highres2standard.nii").dataobj, "f4")
        acc = {m: {c: [] for c in CONTRASTS} for m in models}
        masks, epi = [], []
        for run in RUNS:
            t0 = time.time()
            d = Path(top) / f"run{run}"
            d.mkdir()
            inf = preprocess(fsl, files, sub, run, d, sd)
            std = ToStandard(fsl, d)
            mask = np.asarray(nib.load(d / "mask.nii").dataobj) > 0
            masks.append(std(mask, order=0) > .5)
            inf["t_pre"] = time.time() - t0
            inf["lag_r2"] = lag_scan(fsl, ev, trials, sub, run, d, inf["volumes"] - N_DROP)
            epi.append(std(np.asarray(nib.load(d / "example_func.nii").dataobj)))
            for m in models:
                empty = design(fsl, ev, trials, sub, run, m, d, inf["volumes"] - N_DROP)
                res, dof = first_level(fsl, d)
                for c, (cope, var) in res.items():
                    needs = {k for k, w in run_contrasts(trials, sub, run)[c].items() if w}
                    if needs & set(empty):
                        continue           # contrast not estimable in this run: combined over the others
                    acc[m][c].append((std(cope), std(var), dof))
                inf[f"dof_{m}"] = dof
            inf["empty"], inf["seconds"] = empty, time.time() - t0
            info.append(inf)
            shutil.rmtree(d)
        mask = np.all(masks, 0)
        for m in models:
            for c, runs in acc[m].items():
                cope, var = np.array([r[0] for r in runs]), np.array([r[1] for r in runs])
                ok = mask & (var > 0).all(0)
                w = 1 / np.where(var > 0, var, np.inf)
                sw = np.where(ok, w.sum(0), np.nan)
                out[m, c] = np.stack([(w * cope).sum(0) / sw, 1 / sw]).astype("f4"), sum(r[2] for r in runs)
    path = Path(tmp) / f"{sub}.npy"
    np.save(path, np.stack([out[m, c][0] for m in models for c in CONTRASTS]))
    index = {k: (i, v[1]) for i, (k, v) in enumerate(out.items())}
    return dict(sub=sub, path=str(path), index=index, info=info, t1=h2s[std.brain], epi=np.array(epi), mask=mask)


# ---------------------------------------------------------------- group level
def group_data(subjects, model, contrast):
    """Participants x (cope, varcope) x voxels of the MNI brain mask, and the voxels every participant has."""
    X = np.stack([np.load(s["path"], mmap_mode="r")[s["index"][model, contrast][0]] for s in subjects])
    return X, np.isfinite(X).all((0, 1))


def participants(subjects, model, contrast, sign, where, brain):
    """Each participant's mean estimate (sign times cope) over the voxels of the 3D mask `where`."""
    X, ok = group_data(subjects, model, contrast)
    m = ok & where[brain]
    return sign * X[:, 0][:, m].mean(1)


def group(fsl, subjects, model, contrast, tmp, outliers=True):
    """FLAME 1 over the participants with outlier de-weighting (flame1.py), then FSL's smoothest and cluster for
    both signs, as FEAT runs them."""
    from flame1 import flame1
    brain_im = nib.load(fsl.mni / "MNI152_T1_2mm_brain_mask.nii.gz")
    brain = np.asarray(brain_im.dataobj) > 0
    X, ok = group_data(subjects, model, contrast)
    X = X[..., ok]
    mask = np.zeros(brain.shape, bool)
    mask[brain] = ok
    f = flame1(X[:, 0], X[:, 1], outliers)
    z, cope = np.zeros(brain.shape, "f4"), np.zeros(brain.shape, "f4")
    z[mask], cope[mask] = f["z"], f["cope"]
    with tempfile.TemporaryDirectory(dir=tmp) as d:
        d = Path(d)
        res4d = np.zeros(brain.shape + (len(X),), "f4")
        res4d[mask] = (X[:, 0] - f["cope"]).T
        save(res4d, brain_im, d / "res4d.nii")
        save(mask, brain_im, d / "mask.nii", "uint8")
        sm = dict(l.split()[:2] for l in fsl(f"smoothest -d {len(X) - 1} -m mask -r res4d", d).splitlines() if l.strip())
        res = dict(z=z, cope=cope, mask=mask, dlh=float(sm["DLH"]), volume=int(float(sm["VOLUME"])),
                   resels=float(sm["RESELS"]), outlier_voxels=int((f["share"] > 0).sum()))
        for sign, name in ((1, "pos"), (-1, "neg")):
            save(z * sign * mask, brain_im, d / "z.nii")
            (d / "lmax.txt").unlink(missing_ok=True)
            base = f"cluster -i z -t {Z_THRESH} -d {sm['DLH']} --volume={sm['VOLUME']} --connectivity=26 --mm "
            txt = fsl(base + f"-p {P_THRESH} -o idx --olmax=lmax.txt -n 100000", d)
            res[name] = np.asarray(nib.load(d / "idx.nii").dataobj).astype("i2")
            T = pd.read_csv(io.StringIO(txt), sep="\t").iloc[:, :8]
            res[name + "_table"] = T
            L = np.zeros((0, 5))
            if res[name].any():
                L = np.array([list(map(float, l.split()[:5])) for l in (d / "lmax.txt").read_text().splitlines()[1:]
                              if l.strip()])
            res[name + "_max"] = L                                   # cluster, z, x, y, z (mm)
            allc = pd.read_csv(io.StringIO(fsl(base + "-p 1000", d)), sep="\t")
            res[name + "_minp"] = min(float(allc["P"].min()), 1.0) if len(allc) else 1.0
            res[name + "_zmax"] = float((z * sign)[mask].max())
    return res


# ---------------------------------------------------------------- matching to Table 2 (details C and R)
_G = np.stack(np.meshgrid(np.arange(91), np.arange(109), np.arange(91), indexing="ij"), -1)
MM = np.stack([90 - 2 * _G[..., 0], -126 + 2 * _G[..., 1], -72 + 2 * _G[..., 2]], -1)      # MNI152 2 mm grid


def near(xyz, mm=10.0):
    return ((MM - np.array(xyz)) ** 2).sum(-1) <= mm ** 2


def peak(res, sign, xyz):
    """Detail C: (a) the coordinate is in a significant cluster, or (b) a local maximum of one is within 10 mm.
    zmax10 is the largest z of significant voxels within 10 mm (claim table2-peak-z)."""
    i, j, k = (90 - xyz[0]) // 2, (xyz[1] + 126) // 2, (xyz[2] + 72) // 2
    c = int(res[sign][i, j, k])
    L = res[sign + "_max"]
    dist = np.sqrt(((L[:, 2:5] - np.array(xyz)) ** 2).sum(1)) if len(L) else np.array([np.inf])
    sig = (res[sign] > 0) & near(xyz)
    s = 1 if sign == "pos" else -1
    size = int((res[sign] == (c or (int(L[dist.argmin(), 0]) if dist.min() <= 10 else -1))).sum())
    return dict(a=c > 0, b=bool(dist.min() <= 10), found=bool(c > 0 or dist.min() <= 10), nearest_max=float(dist.min()),
                z_at=float(s * res["z"][i, j, k]), zmax10=float((s * res["z"])[sig].max()) if sig.any() else np.nan,
                zmax10_any=float((s * res["z"])[near(xyz)].max()), size=size)


class Atlas:
    """Harvard-Oxford maximum-probability labels at the 25% threshold (detail R)."""

    def __init__(self, fsl):
        import xml.etree.ElementTree as ET
        self.masks = {}
        for kind, stem in (("Cortical", "cort"), ("Subcortical", "sub")):
            v = np.asarray(nib.load(fsl.atlas / f"HarvardOxford/HarvardOxford-{stem}-maxprob-thr25-2mm.nii.gz").dataobj)
            for l in ET.parse(fsl.atlas / f"HarvardOxford-{kind}.xml").getroot().iter("label"):
                self.masks[l.text.strip()] = v == int(l.get("index")) + 1

    def find(self, *parts):
        """Union of the labels whose names contain any of the parts."""
        names = [n for n in self.masks if any(p in n for p in parts)]
        assert names, parts
        return np.any([self.masks[n] for n in names], 0)

    def count(self, res, sign, *parts):
        """Significant voxels in the labels, left and right."""
        m = self.find(*parts) & (res[sign] > 0)
        return int((m & (MM[..., 0] < 0)).sum()), int((m & (MM[..., 0] > 0)).sum())


PP, PA, PR = "pump_par-ctrl_par", "pump_avg-ctrl_avg", "pump_rt-ctrl_rt"
TABLE2 = [  # contrast, sign, region, coordinate, Z, cluster size: Table 2, as the claims file lists it
    (PP, "pos", "R ant insula", (32, 20, 2), 4.06, 1531), (PP, "pos", "L ant insula", (-30, 14, -8), 3.9, 635),
    (PP, "pos", "dACC", (6, 8, 46), 3.55, 991), (PP, "pos", "intracalc/lingual", (2, -78, 0), 4.11, 499),
    (PP, "pos", "R FP/MFG", (36, 44, 26), 3.31, 439), (PP, "neg", "vmPFC", (4, 20, -16), 4.25, 1867),
    (PP, "neg", "L OFC/temp pole", (-36, 18, -34), 3.66, 633), (PP, "neg", "R temp pole", (34, 14, -36), 3.33, 358),
    (PA, "pos", "R frontal", (42, 52, 8), 5.23, 33072), (PA, "pos", "L MFG", (-52, 22, 38), 3.97, 477),
    (PA, "neg", "L fusiform", (-20, -72, -8), 5.47, 44807), (PA, "neg", "L SFG", (-24, 20, 44), 4.71, 943),
    (PR, "pos", "R occ pole", (28, -94, 2), 5.05, 2401), (PR, "pos", "L occ pole", (-26, -94, -2), 4.91, 1577),
    ("cash_par", "pos", "ACC", (6, 28, 28), 3.65, 349), ("cash_par", "pos", "lingual", (2, -86, -2), 4.02, 17636),
    ("cash_par", "pos", "postcentral", (-54, -14, 22), 3.64, 317),
    ("cash_avg", "pos", "occ fusiform", (-38, -62, -20), 6.73, 107468),
    ("cash_rt", "pos", "L occipital", (-30, -88, -2), 5.43, 16504), ("cash_rt", "pos", "R occipital", (38, -84, -8), 5.2, 5230),
    ("cash_rt", "pos", "L hippocampus", (-22, -28, -6), 3.61, 1357), ("cash_rt", "pos", "L precentral", (-46, -2, 34), 3.5, 543),
    ("expl_par", "pos", "ant cingulate", (0, 24, 28), 4.01, 1993), ("expl_par", "pos", "lingual", (4, -80, -12), 5.12, 17434),
    ("expl_par", "pos", "cingulate", (0, -14, 34), 3.74, 1266), ("expl_par", "pos", "R insula", (36, 10, 0), 3.28, 799),
    ("expl_par", "pos", "L cerebellum", (-12, -64, -42), 3.92, 540), ("expl_par", "pos", "R SPL", (24, -56, 50), 3.04, 285),
    ("expl_avg", "pos", "L occ fusiform", (-26, -86, -12), 6.61, 32785), ("expl_avg", "pos", "R precentral", (48, 6, 24), 4.77, 8465),
    ("expl_avg", "pos", "L precentral", (-48, 0, 38), 4.41, 1721), ("expl_avg", "pos", "L insula", (-30, 16, -8), 4.48, 1642),
    ("expl_avg", "neg", "vmPFC", (-6, 38, -12), 3.61, 504)]

OCCIPITAL = ("Occipital", "Intracalcarine", "Cuneal", "Lingual", "Supracalcarine")
PARIETAL = ("Superior Parietal", "Supramarginal", "Angular", "Parietal Operculum")
FRONTAL = ("Frontal Pole", "Superior Frontal", "Middle Frontal", "Inferior Frontal", "Precentral", "Frontal Medial",
           "Juxtapositional", "Subcallosal", "Paracingulate", "Frontal Orbital")
TEMPORAL = ("Temporal", "Heschl", "Parahippocampal")
ACC = ("Cingulate Gyrus, anterior", "Paracingulate")


def evaluate(R, atlas):
    """The claims' criteria on the group results R (contrast -> result). Returns claim -> (outcome, details)."""
    P = {(c, s, n): peak(R[c], s, xyz) for c, s, n, xyz, _, _ in TABLE2}
    n = lambda c, s, *parts: atlas.count(R[c], s, *parts)
    f = lambda c, s, name: P[c, s, name]["found"]
    both, either = (lambda v: min(v) > 0), (lambda v: max(v) > 0)
    grade = lambda full, part: "reproduced" if full else "partially_reproduced" if part else "not_reproduced"
    absent = lambda c, s: ("not_reproduced" if (R[c][s] > 0).any() else "reproduced",
                           dict(clusters=int(R[c][s].max()), zmax=R[c][s + "_zmax"], min_cluster_p=R[c][s + "_minp"]))
    out = {}
    q = {k: f(PP, "pos", k) for k in ("R ant insula", "L ant insula", "dACC", "R FP/MFG")}
    out["fig3a-parametric-risk-regions"] = grade(all(q.values()), sum(q.values()) >= 2), q
    out["fig3a-vmpfc-decrease"] = grade(f(PP, "neg", "vmPFC"), False), P[PP, "neg", "vmPFC"]
    a = f(PP, "neg", "L OFC/temp pole"), f(PP, "neg", "R temp pole")
    b = n(PP, "neg", "Hippocampus", "Amygdala", "Parahippocampal")
    out["fig3a-temporal-decrease"] = grade(all(a) or both(b), any(a) or either(b)), dict(peaks_LR=a, mtl_voxels_LR=b)
    v = peak(R["pump_par"], "neg", (4, 20, -16))
    q = dict(vmPFC_peak=v["found"], vmPFC_voxels=n("pump_par", "neg", "Frontal Medial", "Subcallosal"),
             PCC_voxels=n("pump_par", "neg", "Cingulate Gyrus, posterior"))
    vm = v["found"] or either(q["vmPFC_voxels"])
    out["vmpfc-decrease-vs-baseline"] = grade(vm and either(q["PCC_voxels"]), vm), q
    q = {"insula": both(n(PA, "pos", "Insular")), "dACC": either(n(PA, "pos", *ACC)), "caudate": both(n(PA, "pos", "Caudate")),
         "lOFC": either(n(PA, "pos", "Frontal Orbital")), "frontal poles": both(n(PA, "pos", "Frontal Pole")),
         "occipital": either(n(PA, "pos", *OCCIPITAL)), "parietal": either(n(PA, "pos", *PARIETAL))}
    pk = f(PA, "pos", "R frontal")
    out["fig3b-average-pumps"] = grade(pk and all(q.values()), sum(q.values()) >= 4), {"R frontal peak": pk, **q}
    q = {"L fusiform": f(PA, "neg", "L fusiform"), "L SFG": f(PA, "neg", "L SFG"),
         "PCC": either(n(PA, "neg", "Cingulate Gyrus, posterior")), "frontal": either(n(PA, "neg", *FRONTAL)),
         "parietal": either(n(PA, "neg", *PARIETAL, "Postcentral", "Precuneous")), "temporal": either(n(PA, "neg", *TEMPORAL))}
    out["fig3b-average-control-dmn"] = grade(all(q.values()), q["PCC"] and (q["L fusiform"] or q["L SFG"])), q
    q = f(PR, "pos", "R occ pole"), f(PR, "pos", "L occ pole")
    out["pumps-rt-occipital"] = grade(all(q), any(q)), dict(R=q[0], L=q[1])
    out["pumps-rt-no-negative"] = absent(PR, "neg")
    q = {k: f("cash_par", "pos", k) for k in ("ACC", "lingual", "postcentral")}
    q["planum temporale"] = either(n("cash_par", "pos", "Planum Temporale"))
    q["precuneus"] = either(n("cash_par", "pos", "Precuneous"))
    out["cash-parametric"] = grade(all(q.values()), q["ACC"] or q["lingual"]), q
    out["cash-parametric-no-negative"] = absent("cash_par", "neg")
    q = {"cingulate": either(n("cash_avg", "pos", "Cingulate Gyrus")), "insula": both(n("cash_avg", "pos", "Insular")),
         "striatum": either(n("cash_avg", "pos", "Caudate", "Putamen"))}
    out["fig4a-cash-average"] = grade(all(q.values()), sum(q.values()) == 2), q
    out["cash-average-no-negative"] = absent("cash_avg", "neg")
    q = {k: f("cash_rt", "pos", k) for k in ("L occipital", "R occipital", "L hippocampus", "L precentral")}
    r = {"insula": both(n("cash_rt", "pos", "Insular")), "MFG": either(n("cash_rt", "pos", "Middle Frontal")),
         "dACC": either(n("cash_rt", "pos", *ACC))}
    out["fig4b-cash-rt"] = grade(q["L occipital"] and q["R occipital"] and q["L hippocampus"] and all(r.values()),
                                 (q["L occipital"] or q["R occipital"]) and any(r.values())), {**q, **r}
    out["cash-rt-no-negative"] = absent("cash_rt", "neg")
    q = {"ACC peak": f("expl_par", "pos", "ant cingulate"), "PCC (a) peak": f("expl_par", "pos", "cingulate"),
         "PCC (b) atlas": either(n("expl_par", "pos", "Cingulate Gyrus, posterior")),
         "R IFG (a) peak": f("expl_par", "pos", "R insula"), "R IFG (b) atlas": n("expl_par", "pos", "Inferior Frontal")[1] > 0}
    t = q["ACC peak"], q["PCC (a) peak"] or q["PCC (b) atlas"], q["R IFG (a) peak"] or q["R IFG (b) atlas"]
    out["fig5a-explosion-parametric"] = grade(all(t), sum(t) == 2), q
    out["explosion-parametric-no-negative"] = absent("expl_par", "neg")
    q = {"insula": both(n("expl_avg", "pos", "Insular")), "ACC": either(n("expl_avg", "pos", *ACC)),
         "parietal": either(n("expl_avg", "pos", *PARIETAL)), "SFG": either(n("expl_avg", "pos", "Superior Frontal"))}
    out["fig5b-explosion-average"] = grade(all(q.values()), sum(q.values()) >= 2), q
    v = P["expl_avg", "neg", "vmPFC"]
    sizes = np.bincount(R["expl_avg"]["neg"].ravel())[1:]
    big = int(sizes.max()) if len(sizes) else 0
    out["fig5b-explosion-vmpfc-negative"] = grade(v["found"] and v["size"] >= big, v["found"]), {**v, "largest_cluster": big}
    acc = atlas.find("Accumbens")
    wide = acc | (atlas.find("Caudate", "Putamen") & (MM[..., 2] < 0))
    E = R["expl_avg"]
    q = {f"{k}_{s}": int(((E[s] > 0) & m).sum()) for k, m in (("accumbens", acc), ("wider", wide)) for s in ("pos", "neg")}
    q.update(voxels=int((acc & E["mask"]).sum()), mean_estimate=float(E["cope"][acc & E["mask"]].mean()),
             zmin=float(E["z"][acc & E["mask"]].min()), zmax=float(E["z"][acc & E["mask"]].max()))
    out["explosion-no-ventral-striatum"] = ("not_reproduced" if q["accumbens_pos"] + q["accumbens_neg"] else "reproduced"), q
    ok = [abs(P[c, s, k]["zmax10"] - z) <= .1 * z for c, s, k, _, z, _ in TABLE2]
    out["table2-peak-z"] = grade(all(ok), sum(ok) >= 17), dict(within=sum(ok), of=len(ok),
                                                               found=sum(p["found"] for p in P.values()))
    return out, P


# ---------------------------------------------------------------- tables for the notebook
REGIONS = {      # claim -> contrast, sign, region, Harvard-Oxford labels: the regions each criterion matches under R
    "fig3a-temporal-decrease": [(PP, "neg", "hippocampus, amygdala, parahippocampal", ("Hippocampus", "Amygdala", "Parahippocampal"))],
    "vmpfc-decrease-vs-baseline": [("pump_par", "neg", "frontal medial, subcallosal", ("Frontal Medial", "Subcallosal")),
                                   ("pump_par", "neg", "posterior cingulate", ("Cingulate Gyrus, posterior",))],
    "fig3b-average-pumps": [(PA, "pos", "insula", ("Insular",)), (PA, "pos", "anterior or paracingulate", ACC),
                            (PA, "pos", "caudate", ("Caudate",)), (PA, "pos", "frontal orbital", ("Frontal Orbital",)),
                            (PA, "pos", "frontal pole", ("Frontal Pole",)), (PA, "pos", "occipital", OCCIPITAL),
                            (PA, "pos", "parietal", PARIETAL)],
    "fig3b-average-control-dmn": [(PA, "neg", "posterior cingulate", ("Cingulate Gyrus, posterior",)), (PA, "neg", "frontal", FRONTAL),
                                  (PA, "neg", "parietal", PARIETAL + ("Postcentral", "Precuneous")), (PA, "neg", "temporal", TEMPORAL)],
    "cash-parametric": [("cash_par", "pos", "planum temporale", ("Planum Temporale",)), ("cash_par", "pos", "precuneus", ("Precuneous",))],
    "fig4a-cash-average": [("cash_avg", "pos", "cingulate", ("Cingulate Gyrus",)), ("cash_avg", "pos", "insula", ("Insular",)),
                           ("cash_avg", "pos", "caudate or putamen", ("Caudate", "Putamen"))],
    "fig4b-cash-rt": [("cash_rt", "pos", "insula", ("Insular",)), ("cash_rt", "pos", "middle frontal", ("Middle Frontal",)),
                      ("cash_rt", "pos", "anterior or paracingulate", ACC)],
    "fig5a-explosion-parametric": [("expl_par", "pos", "posterior cingulate", ("Cingulate Gyrus, posterior",)),
                                   ("expl_par", "pos", "inferior frontal", ("Inferior Frontal",))],
    "fig5b-explosion-average": [("expl_avg", "pos", "insula", ("Insular",)), ("expl_avg", "pos", "anterior or paracingulate", ACC),
                                ("expl_avg", "pos", "parietal", PARIETAL), ("expl_avg", "pos", "superior frontal", ("Superior Frontal",))]}


def peak_table(R, subjects, brain, contrast, sign, rows=None):
    """Table 2 peaks of a contrast against the main model: detail C (a, b), sizes, and the participants whose mean
    estimate within 10 mm of the coordinate has the sign of the effect."""
    out = []
    for c, s, name, xyz, z, k in TABLE2:
        if (c, s) != (contrast, sign) or (rows and name not in rows):
            continue
        p = peak(R[c], s, xyz)
        v = participants(subjects, "main", c, 1 if s == "pos" else -1, near(xyz), brain)
        out.append(dict(region=name, xyz=xyz, found=p["found"], in_cluster=p["a"], nearest_max_mm=round(p["nearest_max"], 1),
                        z_at_xyz=round(p["z_at"], 2), z_max_10mm=round(p["zmax10"], 2), paper_z=z, voxels=p["size"],
                        paper_voxels=k, subjects_same_sign=f"{(v > 0).sum()}/{len(v)}",
                        subject_median=round(float(np.median(v)), 1), subject_range=f"{v.min():.1f} to {v.max():.1f}"))
    return pd.DataFrame(out)


def region_table(R, subjects, brain, atlas, claim):
    """Regions matched under detail R for a claim: significant voxels left and right, in the main model."""
    out = []
    for c, s, name, parts in REGIONS.get(claim, []):
        m = atlas.find(*parts)
        l, r = atlas.count(R[c], s, *parts)
        v = participants(subjects, "main", c, 1 if s == "pos" else -1, m, brain)
        out.append({"region": name, "contrast": ("" if s == "pos" else "minus ") + c, "significant voxels L": l, "R": r,
                    "region voxels": int(m.sum()), "subjects same sign (region mean)": f"{(v > 0).sum()}/{len(v)}",
                    "subject range": f"{v.min():.1f} to {v.max():.1f}"})
    return pd.DataFrame(out)


def uncorrected(res, sign, xyz, heights=(2.3, 2.0, 1.64)):
    """What lies at a coordinate before any correction for extent: z there, the largest z within 10 mm, and for each
    height the voxels of the largest cluster (26 neighbours) that reaches within 10 mm of it."""
    z = (1 if sign == "pos" else -1) * res["z"]
    m = near(xyz)
    i, j, k = (90 - xyz[0]) // 2, (xyz[1] + 126) // 2, (xyz[2] + 72) // 2
    out = {"z at xyz": round(float(z[i, j, k]), 2), "largest z 10 mm": round(float(z[m & res["mask"]].max()), 2)}
    for t in heights:
        lab, _ = ndimage.label(z > t, np.ones((3, 3, 3)))
        n = np.bincount(lab.ravel())
        out[f"voxels z>{t}"] = int(max((n[c] for c in np.unique(lab[m]) if c), default=0))
    return out


def coverage(subjects, places, brain):
    """Per participant and place (3D mask): share of its brain-mask voxels with data in all three runs, and the
    middle EPI volume's mean intensity there over its median in the brain (mean of the runs); low is signal loss."""
    out = {}
    for name, m in places.items():
        v = m[brain]
        out[name, "share with data"] = [float(s["mask"][v].mean()) for s in subjects]
        out[name, "EPI signal"] = [float(np.mean([e[v].mean() / np.median(e[s["mask"]]) for e in s["epi"]])) for s in subjects]
    return pd.DataFrame(out, index=[s["sub"] for s in subjects])


def show_map(R, contrast, background, cuts, title):
    """Significant clusters over the MNI152 brain: orange positive, blue negative. cuts: list of (axis, mm)."""
    import matplotlib.pyplot as plt
    from matplotlib.colors import LinearSegmentedColormap
    warm = LinearSegmentedColormap.from_list("w", ["#8f3205", "#f47230", "#ffe3d1"])
    cold = LinearSegmentedColormap.from_list("c", ["#0b3a73", "#257de0", "#d6e8ff"])
    res = R[contrast]
    z = res["z"]
    top = max(3.0, np.abs(z[(res["pos"] > 0) | (res["neg"] > 0)]).max(initial=0))
    fig, ax = plt.subplots(1, len(cuts), figsize=(2.6 * len(cuts) + 1.2, 3), layout="constrained")
    for a, (axis, mm) in zip(ax, cuts):
        i = {"x": (90 - mm) // 2, "y": (mm + 126) // 2, "z": (mm + 72) // 2}[axis]
        t = lambda v: (np.take(v, i, "xyz".index(axis))[::-1] if axis != "x" else np.take(v, i, 0)).T
        a.imshow(t(background), cmap="gray", origin="lower", vmax=background.max() * 1.1)
        for s, k, cm in (("pos", 1, warm), ("neg", -1, cold)):
            h = a.imshow(np.ma.masked_where(t(res[s]) == 0, t(k * z)), cmap=cm, origin="lower", vmin=Z_THRESH, vmax=top)
            if a is ax[-1]:
                fig.colorbar(h, ax=ax, shrink=.7, pad=.01, label=f"z, {'positive' if k > 0 else 'negative'}")
        a.set_title(f"{axis} = {mm} mm" + ("" if axis == "x" else " (left is left)"), fontsize=8)
        a.axis("off")
    fig.suptitle(title, fontsize=10)
    plt.show()
    print(f"{contrast}: z in the plotted significant voxels, positive {_rng(z[res['pos'] > 0])}, negative {_rng(-z[res['neg'] > 0])}; "
          f"{int((res['pos'] > 0).sum())} and {int((res['neg'] > 0).sum())} voxels; colours run from {Z_THRESH} to {top:.2f}")


def _rng(v):
    return f"{v.min():.2f} to {v.max():.2f}" if len(v) else "none"
