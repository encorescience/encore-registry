"""Head model and inverse operator on a template head, giving one 68 x 60 matrix per channel array.

Outside input: MNE's fsaverage template (surfaces, three-shell boundary meshes, Desikan-Killiany labels), fetched by
mne.datasets.fetch_fsaverage from osf.io/3bxqt (version 2) and osf.io/7ve8g (version 4) with MNE's own checksums. The paper used
Brainstorm's "standard template MRI" [Methods, Source Estimation], without naming it.
"""
import prep                                                       # sets the thread limits first
import tempfile, pathlib
import numpy as np


def roi_operators(arrays, montage_pos, ico=3, snr=3.0, subjects_dir=None, solver="openmeeg"):
    """{array: {'flip': W, 'mean': W, 'simulated': test on simulated sources, 'centre': region centres}}, labels. W (68 x 60) turns average-referenced EEG into 68 region signals.
    Three-shell OpenMEEG model [Methods, Source Estimation], conductivities 1 : 0.0125 : 1 (Brainstorm's default); eLORETA
    [Methods]; sources constrained to the cortical normal [O3, Brainstorm's default]; identity noise covariance and
    regularisation 1/9 (SNR 3) [O3, default]. The boundary meshes have 642 vertices each [standard]. 'flip' is the sign-aligned mean over the region's sources [O3 a], 'mean' the
    plain mean [O3 b]. fsaverage's ico-5 surface has 20484 sources, where the paper has 15,000 [standard]."""
    import mne
    mne.set_log_level("ERROR")
    sd = pathlib.Path(subjects_dir or tempfile.mkdtemp())
    mne.datasets.fetch_fsaverage(subjects_dir=sd)
    b = sd / "fsaverage" / "bem"
    bem = mne.make_bem_solution(mne.make_bem_model("fsaverage", ico=ico, conductivity=(1.0, 0.0125, 1.0), subjects_dir=sd),
                                solver=solver)
    src = mne.read_source_spaces(b / "fsaverage-ico-5-src.fif")
    labels = [l for l in mne.read_labels_from_annot("fsaverage", "aparc", subjects_dir=sd) if "unknown" not in l.name]
    union = sorted({n for names in arrays.values() for n in names})
    # colin27_1005 positions are in the template's MRI frame; "fsaverage" is MNE's stored alignment for them
    mk = lambda nm: mne.create_info(list(nm), prep.FS, "eeg").set_montage("colin27_1005")
    fwd_all = mne.make_forward_solution(mk(union), trans="fsaverage", src=src, bem=bem, eeg=True, meg=False, mindist=5.0)
    out = {}
    for key, names in arrays.items():
        info = mk(names)
        fwd = mne.pick_channels_forward(fwd_all, names, ordered=True)
        fwd = mne.convert_forward_solution(fwd, surf_ori=True, force_fixed=True, use_cps=True)
        raw = mne.io.RawArray(np.eye(60), info, first_samp=0)
        raw.set_eeg_reference("average", projection=True)
        cov = mne.make_ad_hoc_cov(raw.info, std=dict(eeg=1.0))
        inv = mne.minimum_norm.make_inverse_operator(raw.info, fwd, cov, fixed=True, depth=None)
        stc = mne.minimum_norm.apply_inverse_raw(raw, inv, 1.0 / snr ** 2, method="eLORETA", pick_ori=None)
        kw = dict(labels=labels, src=inv["src"], return_generator=False)
        out[key] = {"flip": mne.extract_label_time_course(stc, mode="mean_flip", **kw),
                    "mean": mne.extract_label_time_course(stc, mode="mean", **kw), "nsrc": fwd["nsource"]}
        # Test on simulated sources: each region active alone (all its sources, sign-aligned), projected to the electrodes and back
        G = fwd["sol"]["data"]; G = G - G.mean(0); S = np.zeros((60, len(labels))); centre = np.zeros((len(labels), 3))
        for q, l in enumerate(labels):
            h = 0 if l.hemi == "lh" else 1; v = inv["src"][h]["vertno"]; m = np.flatnonzero(np.isin(v, l.vertices))
            S[:, q] = G[:, m + h * inv["src"][0]["nuse"]] @ mne.label_sign_flip(l, inv["src"]); centre[q] = inv["src"][h]["rr"][v[m]].mean(0) * 1000
        out[key].update(simulated=out[key]["flip"] @ S, centre=centre)      # estimated region x active region; centres in mm
    return out, [l.name for l in labels]


def _child(q, *a):
    q.put(roi_operators(*a))


def roi_operators_threaded(arrays, montage_pos, threads=4, **kw):
    """roi_operators in a fresh process that may use `threads` threads (the rest of the entry uses one per process)."""
    import os, multiprocessing as mp
    keys = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS")
    old = {k: os.environ.get(k) for k in keys}
    try:
        os.environ.update({k: str(threads) for k in keys})
        ctx = mp.get_context("spawn"); q = ctx.Queue()
        p = ctx.Process(target=_child, args=(q, arrays, montage_pos)); p.start()
        r = q.get(timeout=1200); p.join()
    finally:
        os.environ.update({k: v for k, v in old.items() if v is not None})
    return r
