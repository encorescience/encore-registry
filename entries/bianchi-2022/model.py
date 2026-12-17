"""Runs the NEURON model of cell 203030003_R that Bianchi et al. (2022) deposited in ModelDB 266900
(the paper's Figure 5, left), read from ModelDB's GitHub mirror at a pinned commit.

The model files are code, not data: they are fetched into a temporary directory, where NEURON
compiles the mechanisms (nrnivmodl) and runs the model in a separate process, so that the two
readings of `can2.mod` below can each load their own compiled mechanisms. Nothing of the EBRAINS
dataset is written to disk.

What the model sets, from fig5_Lab1_main.hoc.hoc and ttt.ses (read, not changed): the
morphology fx_CA1_8.CNG.swc, celsius 34, a 0.028 nA holding current, the step (stim2) at
88 ms, dt 0.025 ms, tstop 800 ms, and the Table 1 parameters of cell 203030003_R. ttt.ses,
which the main file loads last, sets the step's duration to 400 ms (the main file says 500); the
laboratory 1 traces in ModelDB last 400 ms (Methods, Laboratory 1: "400-ms duration").

can2.mod (the N-type Ca2+ channel) uses a local variable `qt` in its rate procedure without
assigning it; every other mechanism of the model assigns it. Its value is then undefined, and in
NEURON 9 the model's voltage becomes NaN after two steps. Setting it to 0 also gives NaN (the
time constants become infinite). Two readings are run, each a choice the paper does not make:
"q10", qt = q10^((celsius-25)/10), the line of the model's other Ca2+ channels (cal2.mod,
cat2.mod); and "one", qt = 1, no temperature correction.

Shifts (Eq. 1 of the paper, as the mechanisms compute them): fvrun is each mechanism's `vvrun`;
the Na+ reversal potential is lowered by alphaena * fvrun_Na (na3n.mod, ena2 = ena -
alphaena*vvrun), the K+ one raised by alphaek * fvrun_K (kdrca1_3.mod, ek2 = ek + alpha*vvrun),
and the kinetics of each channel shifted by alpha_<ion> * fvrun_<ion> (sh2 = sh +
alphash1*vvrun). The Ca2+ channels share one fvrun (same B, C, F and the same voltage input);
it is read from can's `vvrun` at the soma.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path

import fsspec
import numpy as np

COMMIT = "259055e0059ebe9d2a51c3f7d63edbcac3b35bf1"
RAW = f"https://raw.githubusercontent.com/ModelDBRepository/266900/{COMMIT}/"
MODS = ["cad2", "cagk", "cal2", "calH", "can2", "car", "cat2", "flagall", "h", "kadist", "kaprox",
        "kca2", "kd", "kdrca1_3", "kmdb", "na3n", "na3ndend", "naxn", "somacar"]
FILES = [f"{m}.mod" for m in MODS] + ["cell.hoc", "fig5_Lab1_main.hoc.hoc", "proc_print_exp.hoc",
                                      "ttt.ses", "morphologies/fx_CA1_8.CNG.swc"]
QT_LINE = {"q10": "qt=q10^((celsius-25)/10)", "one": "qt=1"}
# Table 1, cell 203030003_R, as set in fig5_Lab1_main.hoc.hoc (alpha_Ca is 0.15 there and in
# Table 1); read back from the model in `simulate` to check.
ALPHA_NAMES = ["alphaena", "alpha_Na", "alphaek", "alpha_K", "alpha_Ca", "B_Na", "C_Na", "B_K",
               "C_K", "B_Ca", "C_Ca"]

RUNNER = r'''
import json, sys
import numpy as np
from neuron import h
amps = json.loads(sys.argv[1])
h.load_file("fig5_Lab1_main.hoc.hoc")
soma = h.testcell.soma[0]
out = {"params": {k: getattr(h, k) for k in %s},
       "stim2": [getattr(h.stim2, "del"), h.stim2.dur], "hold": h.stim.amp, "tstop": h.tstop,
       "dt": h.dt, "celsius": h.celsius, "Vrest": h.Vrest, "nsec": len(list(h.allsec())),
       "ena": soma.ena, "ek": soma.ek}
res = {}
for a in amps:
    h.stim2.amp = a
    rec = {"t": h._ref_t, "v": soma(0.5)._ref_v, "f_na": soma(0.5).na3._ref_vvrun,
           "f_k": soma(0.5).kdr._ref_vvrun, "f_ca": soma(0.5).can._ref_vvrun}
    vecs = {k: h.Vector().record(r) for k, r in rec.items()}
    h.run()
    for k, vec in vecs.items():
        res[f"{a}_{k}"] = np.array(vec)
np.savez(sys.argv[2], **res)
print(json.dumps(out))
''' % ALPHA_NAMES


def fetch(reading: str) -> Path:
    """Fetch the model at the pinned commit into a new temporary directory, set `qt` in
    can2.mod by the reading ("asis" leaves the file as deposited), and compile the mechanisms."""
    d = Path(tempfile.mkdtemp(prefix=f"modeldb266900_{reading}_"))
    (d / "morphologies").mkdir()
    for f in FILES:
        with fsspec.open(RAW + f, "rb") as src:
            (d / f).write_bytes(src.read())
    if reading != "asis":
        can = (d / "can2.mod").read_text()
        anchor = "LOCAL a, b, qt,i"
        assert can.count(anchor) == 1 and "qt=" not in can.replace(" ", "")
        (d / "can2.mod").write_text(can.replace(anchor, anchor + "\n        " + QT_LINE[reading]))
    nrnivmodl = Path(sys.executable).parent / "nrnivmodl"
    r = subprocess.run([str(nrnivmodl) if nrnivmodl.exists() else "nrnivmodl", "."], cwd=d,
                       capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stdout[-2000:] + r.stderr[-2000:])
    return d


def simulate(d: Path, amps: list[float]) -> tuple[dict, dict]:
    """Run the model at each step amplitude (nA): the facts it was run with, and per amplitude
    t (ms), the somatic v (mV) and fvrun of Na+, K+ and Ca2+ channels at the soma."""
    (d / "runner.py").write_text(RUNNER)
    npz = d / "out.npz"
    r = subprocess.run([sys.executable, "runner.py", json.dumps(amps), str(npz)], cwd=d,
                       capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stdout[-3000:] + r.stderr[-3000:])
    facts = json.loads(r.stdout.strip().splitlines()[-1])
    z = np.load(npz)
    res = {a: {k: z[f"{a}_{k}"] for k in ("t", "v", "f_na", "f_k", "f_ca")} for a in amps}
    return facts, res


def nernst_split(c_in: float, c_out: float, dE: float, z: int = 1, celsius: float = 35.0) -> tuple[float, float]:
    """Concentrations after a reversal potential shift dE (mV), with the sum of internal and
    external concentration kept fixed (claims file, fig8 criterion, reading (a))."""
    k = 8.314 * (273.15 + celsius) / (z * 96485.0) * 1000.0  # mV
    ratio = (c_out / c_in) * np.exp(dE / k)  # new c_out / c_in
    total = c_in + c_out
    new_in = total / (1.0 + ratio)
    return new_in, total - new_in
