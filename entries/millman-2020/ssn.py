"""Runs of the paper's stabilized supralinear network (SSN) model, Figure 5.

The model is the paper's own code, SSN_flexible_size.py of github.com/AllenInstitute/Contrast_Analysis
at commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585 (claims file, `where`), fetched at that commit and
run unchanged, with two shims: `np.float` and `np.int`, removed from NumPy since the code was
written, are set to the builtins they aliased. Its printing is silenced.

Where parameters come from:
- Inputs 0 to 80 a.u. in steps of 0.1, stimulus directions 0, 30, 60, 90, -60, -30, get_W and
  init_net defaults: code run_main_condition. VIP-to-SST scales 0 to 1.5 in 16 steps: code
  VIP_SST_scale. PV/(PV+SST) ratios 0 to 1 in 21 steps: code PV_SST_ratio, which steps the input by
  0.01; here by 0.1, as run_main_condition and VIP_SST_scale do (a choice for run time; the ratio
  grid, which locates the bifurcation, is the code's).
- E-E stability. The code at this commit plots a stability matrix but holds no function that
  computes it. It is computed here from the Methods (Stabilized supralinear network model): for a
  spatially homogeneous perturbation (n = 0) the E-E element of the linear response matrix is
  g_E W_EE G_EE(0), with g_E = 2 k I the gain of the rectified quadratic at the steady-state input I
  of the 0-degree pyramidal cell, W_EE the code's W[0, 0], and G_EE(0) the summed connection
  profile, which the code normalises to the same value for every cell (normed_sum in
  get_connection_matrix); E-E stability is that element minus 1 (an assumption on how the flattened
  formula of the Methods reads, stated in the notebook, which also runs three other readings of G_EE(0)).
- Finer grids of VIP-to-SST scales (1.01 to 1.09) and PV ratios (0.70 to 0.99 in steps of 0.01) are
  not in the code; they locate the critical scale and tell a jump of the rates from a steep change.
- A run diverges when a rate is not finite or above 1e6 (a standard choice).
"""

import contextlib
import io
import types
import urllib.request

import numpy as np

COMMIT = "2994d41e793a06b293a0e8fcecd6722ad2fd3585"
URL = f"https://raw.githubusercontent.com/AllenInstitute/Contrast_Analysis/{COMMIT}/SSN_flexible_size.py"
INPUTS = np.linspace(0.0, 80.0, 801)
_MOD = None


def code():
    """The paper's module, fetched once per process."""
    global _MOD
    if _MOD is None:
        np.float = float
        np.int = int
        src = urllib.request.urlopen(URL, timeout=120).read().decode()
        mod = types.ModuleType("SSN_flexible_size")
        exec(compile(src, "SSN_flexible_size.py", "exec"), mod.__dict__)
        _MOD = mod
    return _MOD


def normed_sum():
    """The summed connection profile every row is normalised to (code get_connection_matrix)."""
    d = np.arange(180).astype(float)
    d = np.where(d > 90, 180 - d, d)
    return (np.exp(-.5 * d ** 2 / 30.0 ** 2) / 30. * 30.).sum()


def run(vip_scale=1.0, pv_ratio=None, ori=0, inputs=INPUTS):
    """Steady-state rates and currents of the 0-degree cell of each type over the inputs.

    Returns dict with rates (inputs x 4: Pyr, PV, Sst, Vip), pyramidal currents (inputs x 5:
    external, from Pyr, PV, Sst, Vip), total pyramidal input, E-E stability, and divergence flags.
    """
    m = code()
    W = m.get_W(vip_scale=vip_scale)
    if pv_ratio is not None:  # code PV_SST_ratio
        s = W[0, 1] + W[0, 2]
        W[0, 1] = pv_ratio * s
        W[0, 2] = (1.0 - pv_ratio) * s
    net = m.init_net()
    with contextlib.redirect_stdout(io.StringIO()) as out, np.errstate(all="ignore"):
        rates, currents = m.single_run(net, W, inputs, stimulus_oris=[ori])
    r = np.array(m.extract_rates(rates[0])).T
    pc, _, _, _ = m.extract_currents(currents[0])
    total = pc.sum(axis=1)
    k = 0.04
    stability = W[0, 0] * normed_sum() * 2 * k * np.clip(total, 0, None) - 1.0
    diverged = ~np.isfinite(r).all(axis=1) | (np.nan_to_num(r, nan=np.inf) > 1e6).any(axis=1)
    not_steady = out.getvalue().count("Did not reach steady state")
    pop = np.array(m.extract_population_rates(rates[0])).T
    return dict(vip_scale=vip_scale, pv_ratio=pv_ratio, ori=ori, rates=r, pop_rates=pop, pyr_currents=pc,
                total=total, stability=stability, diverged=diverged, not_steady=not_steady,
                w_vip_sst=W[2, 3] * normed_sum(), W=W)


def run_kw(kw):
    return run(**kw)
