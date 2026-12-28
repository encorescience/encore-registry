"""The Hodgkin-Huxley neuron of Meng et al. (2026), iScience, doi:10.1016/j.isci.2026.117712, Figure 7.

Equations, parameters and protocol are those of the Methods ("Computational modeling") as coded in
HHmodel/HH_Model_2.ipynb of https://github.com/johnhongyumeng/Patchseq at commit
ca91850bfbd0ca4b4c764a761e537883a707823a (cell 4): Brian2, exponential Euler, 0.01 ms, 2 s with a
step from 0.5 to 1.5 s. The step is added to the holding current: 2 uA/cm2 on -1 (low holding voltage),
1.4 on -0.4 (high). Many parameter sets run as the neurons of one group. Membrane area is 1 cm2.

This helper reads no dataset. The entry's other helpers read DANDI:000020 at 0.210913.1639 and
DANDI:000008 at 0.211014.0809.
"""

from __future__ import annotations

import numpy as np

import meng_ephys as me

DEFAULT = dict(gNa=35.0, gK=9.0, gCaL=0.1, gCaT=0.05, gAhp=3.0)          # mS/cm2
LOW, HIGH = dict(hold=-1.0, step=2.0), dict(hold=-0.4, step=1.4)         # uA/cm2
DT = 0.01                                                                # ms

EQS = """
dv/dt = (-Ina - Ik - IL - ICaL - ICaT - Iahp + Iapp)/(1*uF) : volt
Iapp = (hold + step*int(t >= 500*ms)*int(t < 1500*ms))*uA : amp
Ina = gNa*msiemens*m**3*h*(v - 65*mV) : amp
Ik = gK*msiemens*n**4*(v + 80*mV) : amp
IL = 0.1*msiemens*(v + 55*mV) : amp
ICaL = gCaL*msiemens*mca*(v - 120*mV) : amp
ICaT = gCaT*msiemens*int(v > -60*mV)*h_T*(v - 120*mV) : amp
Iahp = gAhp*msiemens*Ca/(Ca + 30*umolar)*(v + 80*mV) : amp
m = alpha_m/(alpha_m + beta_m) : 1
alpha_m = 1/exprel(-(v + 25*mV)/(10*mV))/ms : Hz
beta_m = 4*exp(-(v + 50*mV)/(18*mV))/ms : Hz
dh/dt = 5*(alpha_h*(1 - h) - beta_h*h) : 1
alpha_h = 0.07*exp(-(v + 48*mV)/(20*mV))/ms : Hz
beta_h = 1/(exp(-(v + 18*mV)/(10*mV)) + 1)/ms : Hz
dn/dt = 5*(alpha_n*(1 - n) - beta_n*n) : 1
alpha_n = 0.1/exprel(-(v + 24*mV)/(10*mV))/ms : Hz
beta_n = 0.125*exp(-(v + 34*mV)/(80*mV))/ms : Hz
mca = 1/(1 + exp(-(v + 20*mV)/(9*mV))) : 1
dh_T/dt = (1 - h_T)/(100*ms)*int(v <= -60*mV) - h_T/(5*ms)*int(v > -60*mV) : 1
dCa/dt = -0.002*umolar/(ms*uA)*ICaL - Ca/(200*ms) : mmolar
gNa : 1
gK : 1
gCaL : 1
gCaT : 1
gAhp : 1
hold : 1
step : 1
"""


def simulate(runs: list[dict]) -> np.ndarray:
    """Voltage (mV), one row per run, every 0.01 ms from 0 to 2 s. A run gives the parameters that differ
    from DEFAULT and the current (LOW or HIGH)."""
    import brian2 as b2

    b2.start_scope()
    b2.defaultclock.dt = DT * b2.ms
    g = b2.NeuronGroup(len(runs), EQS, method="exponential_euler")
    for k in (*DEFAULT, "hold", "step"):
        setattr(g, k, np.array([{**DEFAULT, **LOW, **r}[k] for r in runs]))
    v0 = -55.0                                      # start values of the notebook: rest at EL
    ah, bh = 0.07 * np.exp(-(v0 + 58) / 20), 1 / (np.exp(-0.1 * (v0 + 28)) + 1)
    an, bn = 0.1 / (np.exp(-(v0 + 34) / 10) - 1), 0.125 * np.exp(-(v0 + 44) / 80)
    g.v, g.h, g.n, g.h_T, g.Ca = v0 * b2.mV, ah / (ah + bh), an / (an + bn), 0.0, 0.1 * b2.umolar
    mon = b2.StateMonitor(g, "v", record=True)
    net = b2.Network(g, mon)
    net.run(2 * b2.second, namespace={})
    return np.asarray(mon.v / b2.mV)


def measure(v: np.ndarray) -> dict:
    """Half-width (ms), dAdap and the test of the fast component for one run.

    "methods": first spike left out of the fits, half-width averaged over the other spikes; "notebook":
    first spike kept, half-width of the last spike, detection of the notebook."""
    on, off, out = int(500 / DT), int(1500 / DT), dict(holding=float(v[int(499 / DT)]))
    for name, rule in (("methods", "methods"), ("notebook", "code")):
        t, w = me.find_spikes(v, DT / 1000, on, off, rule)
        out[f"n_{name}"] = len(t)
        if len(t) < 10:
            out[f"hw_{name}"] = out[f"dadap_{name}"] = np.nan
            continue
        out[f"hw_{name}"] = float(w[1:].mean() if name == "methods" else w[-1])
        s = t[1:] if name == "methods" else t
        x, y = s[:-1], 1 / np.diff(s)
        one, two = me.fit_bounded(x, y)
        if name == "methods":
            one = me.fit_one_free(x, y)
        a, b, c = one
        out[f"dadap_{name}"] = 1 - (a + b * np.exp(-c)) / (a + b)
        out[f"fit_{name}"] = dict(x=x, y=y, one=one, two=two)
        if two is not None:
            f1, f2 = a + b * np.exp(-c * x), me._both(two[:5], x)
            out[f"b1_{name}"], out[f"p_{name}"] = two[0], two[5]
            out[f"rms_{name}"] = float(np.sqrt(np.mean((f1 - f2) ** 2)) / y.mean())
    return out
