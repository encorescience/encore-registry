"""Run the Belal et al. (2026) NEURON model with the paper's own code.

The model is fetched at run time from GitHub, vernonclarke/msNEURON_Belal2026 at
commit 003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4 (Zenodo doi:10.5281/zenodo.20705696),
into a temporary directory. Its mechanisms (mechanisms/single3) are compiled with
`nrnivmodl` from the installed `neuron` wheel.

Each simulation is run by executing the source of the cells of the paper's own
simulation notebook (`simulations/<name>.ipynb`), which run `settings.py`, build the
cell with `master_functions.cell_build` (`MSN_builder3.py`, `params_*MSN3.json`) and
call `master_functions.msNEURONsim`. Only these changes are made to the cell source,
each by exact string replacement that fails loudly if the text is not found:

- `%run -i settings.py` becomes `exec` of the file (IPython magic is not available).
- The figure code of the morphology cell is cut (everything from its `width` line).
- The loop over the paper's whole grid is replaced by a loop over the single run
  asked for (one Delta t, one N_GLUT, or one current step).
- `sim_time` passed to `msNEURONsim` can be shortened (see `sim_time` in a job).
  The simulation is identical up to that time; the paper's measures look at the
  trace from the glutamate onset on, so a shorter trace can only matter if the
  peak falls after the cut. The notebook states the value used.
- Recording-only flags (`record_3D`, `record_mechs`, `record_path_dend`, `save`,
  ...) are switched off. They select what is stored, not what is simulated.
- After `msNEURONsim` returns, the somatic and dendritic voltages are captured and
  the rest of the loop body (plots, pickling) is skipped.

Each job runs in a fresh process (multiprocessing "spawn", one task per child) so
that NEURON state never carries over between runs.
"""

import io
import json
import os
import re
import shutil
import subprocess
import sys
import time
import zipfile
from pathlib import Path

COMMIT = "003dbfe8c3abc06c1f49f6d1afd431094dd4bfd4"
ZIP_URL = f"https://codeload.github.com/vernonclarke/msNEURON_Belal2026/zip/{COMMIT}"

RECORD_FLAGS_OFF = [
    "record_3D", "record_3D_mechs", "record_3D_Ca", "record_Ca", "record_currents",
    "record_branch", "record_mechs", "record_path_dend", "record_path_spines",
    "record_all_spines", "record_3D_impedance", "save", "Nsim_save", "Nsim_plot",
    "showplot",
]


def fetch_model(dest):
    """Download the repository at COMMIT into `dest`, compile mechanisms, return its path."""
    import requests

    r = requests.get(ZIP_URL, timeout=300)
    r.raise_for_status()
    with zipfile.ZipFile(io.BytesIO(r.content)) as z:
        z.extractall(dest)
    repo = Path(dest) / f"msNEURON_Belal2026-{COMMIT}"
    mech = repo / "mechanisms" / "single3"
    nrnivmodl = shutil.which("nrnivmodl") or str(Path(sys.executable).parent / "nrnivmodl")
    out = subprocess.run([nrnivmodl], cwd=mech, capture_output=True, text=True)
    if out.returncode != 0 or not (mech / "x86_64").exists():
        raise RuntimeError("nrnivmodl failed:\n" + out.stdout[-2000:] + out.stderr[-2000:])
    return str(repo), len(r.content)


def _cells(repo, notebook):
    nb = json.load(open(Path(repo) / "simulations" / notebook))
    return ["".join(c["source"]) for c in nb["cells"]]


def _replace(src, old, new):
    if old not in src:
        raise RuntimeError(f"text not found in paper's cell: {old!r}")
    return src.replace(old, new)


class _Done(Exception):
    pass


def _patch_run_cell(src, loop_old, loop_new):
    """Loop over the requested run only, capture voltages, skip the rest of the body."""
    src = _replace(src, loop_old, loop_new)
    src = _replace(src, "msNEURONsim(sim_time = sim_time,", "msNEURONsim(sim_time = _SIM_TIME,")
    m = re.search(r"\n([ \t]*)update_(data_)?dictionary\(", src)
    if m is None:
        raise RuntimeError("update_data_dictionary call not found")
    ind = m.group(1)
    hook = (f"\n{ind}_CAPTURE(locals())\n{ind}raise _Done()\n")
    return src[: m.start()] + hook + src[m.start():]


# Job layouts of the paper's simulation notebooks: which cell holds the settings,
# the morphology (cell coordinates), the GABA site sampling, and the run loop.
LAYOUT = {
    # Figure 4c-d and S4c-d (fast GABA, subthreshold): settings cell 2,
    # morphology cell 3, site search cell 4, sampling cell 5, run loop cell 6.
    "sim225xx downsample.ipynb": dict(settings=2, coords=3, pre=[4, 5], run=6,
                                      loop=("for ii in tqdm(list(range(Nsims))):", "for ii in _RUN:")),
    # Figure S2a-b (fast GABA, N_GLUT varied): same cell layout.
    "sim261xx downsample.ipynb": dict(settings=2, coords=3, pre=[4, 5], run=6,
                                      loop=("for sim in tqdm(sim_list):", "for sim in _RUN:")),
    # Figure S2c-d (slow GABA, N_GLUT varied): sampling cell 4, run loop cell 5.
    "sim271xx downsample.ipynb": dict(settings=2, coords=3, pre=[4], run=5,
                                      loop=("for sim in tqdm(sim_list):", "for sim in _RUN:")),
    # Figure S3a-b (fast GABA, N_GABA varied): settings cell 2, morphology cell 4,
    # glutamate sites cell 5, run list cell 7, GABA site sampling cell 9, run loop cell 11.
    "sim241x downsample.ipynb": dict(settings=2, coords=4, pre=[5, 7, 9], run=11,
                                     loop=("for sim in tqdm(sim_list):", "for sim in _RUN:")),
    # Figure S1 (current steps): settings cell 1, morphology cell 2,
    # protocol cell 3, run loop cell 4.
    "passive tune downsample.ipynb": dict(settings=1, coords=2, pre=[3], run=4,
                                          loop=("for ii in tqdm(range(Nsims)):", "for ii in _RUN:")),
}


def _soma_impedance_only(ns):
    """Switch on the paper's impedance recording (record_3D_impedance, as sim241x cell 2
    sets it for sims 2410 and 2418) but keep only the somatic location. The impedance is
    computed as in msNEURONsim (Impedance.compute(freq, 1) every ds_imp * dt ms after
    burn_time); only the dendritic locations, which the claim does not use, are not stored."""
    import master_functions as mf

    full = mf.setup_impedance_measurements

    def soma_only(cell):
        locs, coords, dends, dists = full(cell)
        keep = [i for i, d in enumerate(dends) if d.startswith("soma")]
        return [locs[i] for i in keep], [coords[i] for i in keep], [dends[i] for i in keep], [dists[i] for i in keep]

    mf.setup_impedance_measurements = soma_only
    ns["record_3D_impedance"] = True


def run_job(job):
    """Run one simulation. `job` keys: repo, notebook, sim, cell_type, run (list with
    one loop item: an index into timing_range, a sim id with N_GLUT letter, or an
    index into current_step_range), sim_time (ms, or None for the paper's value),
    current (pA, passive tune only), impedance (True to record the somatic impedance), label."""
    t0 = time.time()
    repo = job["repo"]
    os.chdir(repo)
    sys.path.insert(0, repo)
    cells = _cells(repo, job["notebook"])
    lay = LAYOUT[job["notebook"]]
    ns = {"sim": job["sim"], "cell_type": job["cell_type"], "__name__": "__belal__"}

    s = cells[lay["settings"]]
    s = _replace(s, "%run -i settings.py", "exec(open('settings.py').read())")
    if job["notebook"].startswith("passive"):
        # the paper's cell fixes cell_type='ispn'; the job sets it (dSPN in Figure S1a-f)
        s = _replace(s, "cell_type='ispn'\n# cell_type='ispn'\n", "")
    exec(s, ns)
    for f in RECORD_FLAGS_OFF:
        ns[f] = False
    if job.get("current") is not None:
        ns["current_step_range"] = [job["current"]]

    c = cells[lay["coords"]]
    c = c[: c.index("\nwidth")]
    exec(c, ns)
    for i in lay["pre"]:
        # figure lines only (cell 9 of sim241x draws the morphology)
        exec("\n".join(l for l in cells[i].split("\n") if "fig_morphology" not in l), ns)
    if job.get("impedance"):
        _soma_impedance_only(ns)

    captured = {}

    def capture(loc):
        captured.update({k: loc.get(k) for k in [
            "vsoma", "vdend", "timing", "gaba", "glut", "num_gluts", "num_gabas",
            "glut_time", "gaba_time", "stim_time", "scale_factors", "g_GABA",
            "gaba_tau1", "gaba_tau2", "step_current", "step_start", "step_duration",
            "dend_glut", "dend_gaba", "glutamate_locations", "v_init", "imp_all_3D", "burn_time"]})

    ns["_CAPTURE"] = capture
    ns["_Done"] = _Done
    ns["_RUN"] = job["run"]
    ns["_SIM_TIME"] = job["sim_time"] if job.get("sim_time") else ns["sim_time"]
    paper_sim_time = ns["sim_time"]
    r = _patch_run_cell(cells[lay["run"]], *lay["loop"])
    import contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        try:
            exec(r, ns)
        except _Done:
            pass
    if "vsoma" not in captured:
        raise RuntimeError(f"no simulation output for {job['label']}")
    import numpy as np
    out = {k: v for k, v in captured.items()}
    out["vsoma"] = np.asarray(out["vsoma"], dtype=float)
    out["vdend"] = np.asarray(out["vdend"], dtype=float)
    out["deltat"] = ns["deltat"]
    out["sim_time"] = ns["_SIM_TIME"]
    out["paper_sim_time"] = paper_sim_time
    out["label"] = job["label"]
    out["seconds"] = time.time() - t0
    import resource
    out["maxrss_mb"] = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
    return out


def run_jobs(jobs, workers=3):
    """Run jobs in fresh spawned processes, longest first; return results by label."""
    import multiprocessing as mp

    order = sorted(jobs, key=lambda j: -j["cost"])
    ctx = mp.get_context("spawn")
    with ctx.Pool(workers, maxtasksperchild=1) as pool:
        res = pool.map(run_job, order, chunksize=1)
    return {r["label"]: r for r in res}

