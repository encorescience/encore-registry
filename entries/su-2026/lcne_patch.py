"""Patch-seq recordings (dandiset 001893): spike waveform at rheobase, membrane time constant, sweep and cell quality."""
import io
import re
import time
import warnings

import numpy as np
import pandas as pd
import requests
from ipfx import subthresh_features as sf
from scipy import stats

from lcne_data import PATCH, asset_url, get, open_nwb

RHEO = ("X3LP_Rheo_DA_0", "X5LP_Rheo_DA_0")
FROZEN = ("https://raw.githubusercontent.com/AllenNeuralDynamics/LCNE-patchseq-figures/79fa20a/code/data/"
          "LCNE_patchseq_S14_cell_table.csv")
RATE = 50000                                 # Hz, every current-clamp sweep used here


def side_table(asset_list, name):
    a = [a for a in asset_list if a["path"].endswith(name)][0]
    return pd.read_csv(io.BytesIO(get(asset_url(*PATCH, a["asset_id"])).content), sep="\t")


def _scaled(d, k):
    return (d[()].astype(float) * float(d.attrs.get("conversion", 1)) + float(d.attrs.get("offset", 0))) * k


def spike_peaks(v, th=-10.0):
    """Voltage maximum between paired upward and downward crossings of th (mV)."""
    up = np.flatnonzero((v[1:] > th) & (v[:-1] < th)) + 1
    dn = np.flatnonzero((v[1:] < th) & (v[:-1] > th)) + 1
    while len(up) and len(dn) and dn[0] < up[0]:
        dn = dn[1:]
    return np.array([a + np.argmax(v[a:b + 1]) for a, b in zip(up, dn)], int)


def load_cell(a):
    err = None
    for k in range(4):
        try:
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                return _cell(a)
        except (OSError, requests.RequestException) as e:
            err = repr(e)
            time.sleep(2 ** k)
    return {"path": a["path"], "error": err}


def _main_pulse(i):
    """First and last sample and amplitude of the longest stretch away from the holding command."""
    edge = max(1, len(i) // 20)
    base = np.nanmedian(np.r_[i[:edge], i[-edge:]])
    on = np.r_[False, ~np.isclose(i, base, atol=1e-6, rtol=0) & np.isfinite(i), False].astype(int)
    s, e = np.flatnonzero(np.diff(on) == 1), np.flatnonzero(np.diff(on) == -1)
    if not len(s):
        return None
    j = np.argmax(e - s)
    return s[j], e[j], np.nanmedian(i[s[j]:e[j]]) - base, base


def _tau(L):
    """IPFX long-square analysis: exponential fits averaged over hyperpolarizing sweeps, and input resistance."""
    L = list({round(x[0]["amp"], 3): x for x in L}.values())   # one sweep per amplitude, the last
    if not L:
        return np.nan, 0, np.nan
    peak = np.median([x[0]["peak_t"] for x in L])
    ts = []
    for r, t, v, i, s, e in L:
        try:
            ts.append(sf.time_constant(t, v, i, s, e, peak, 0.1, 0.1) * 1e3)
        except Exception:
            ts.append(np.nan)
    try:
        R = sf.input_resistance(*[[x[k] for x in L] for k in (1, 3, 2, 4, 5)])
    except Exception:
        R = np.nan
    return (np.nanmean(ts) if np.isfinite(ts).any() else np.nan), int(np.isfinite(ts).sum()), R


def sweep_rule(q, R):
    """Methods, Patch-seq recordings: bridge balance, bias current and noise of a sweep.

    A limit is applied where the file holds the value: a missing one does not fail the sweep.
    """
    return {"bridge": np.logical_not((q["bridge"] >= 20) | (q["bridge"] >= .15 * R)),
            "bias": np.logical_not(abs(q["bias"]) > 100), "noise 1.5 ms": q["rms_s"] < .07, "noise 500 ms": q["rms_l"] < .5}


def _cell(a):
    m = re.search(r"(sub-\d+)_ses-(\d+)", a["path"])
    out = {"sub": m[1], "ses": m[2]}
    sweeps, sub_thr = [], []
    with open_nwb(*PATCH, a["asset_id"]) as f:
        text = lambda x: x.decode() if isinstance(x, bytes) else str(x)
        for k in sorted(f["acquisition"]):
            g = f["acquisition"][k]
            if text(g.attrs["neurodata_type"]) != "CurrentClampSeries":
                continue
            lab = text(g.attrs.get("stimulus_description", ""))
            low = "SubThresh" in lab
            stim = "stimulus/presentation/data_%05d_DA0" % int(g.attrs["sweep_number"])
            if (lab not in RHEO and not low) or stim not in f:
                continue
            i, hz = _scaled(f[stim]["data"], 1e12), float(g["starting_time"].attrs["rate"])
            p = _main_pulse(i)
            if p is None:
                continue
            s, e, amp, base = p
            if (e - s) / hz < .8 or (low and not -100 < amp < 0):
                continue
            v = _scaled(g["data"], 1e3)
            b = v[max(0, s - int(.5 * hz)):s]
            r = {"sweep": int(g.attrs["sweep_number"]), "lab": lab, "hz": hz, "amp": amp,
                 "bridge": float(g["bridge_balance"][0]) if "bridge_balance" in g else np.nan,
                 "bias": float(g["bias_current"][0]) if "bias_current" in g else np.nan,
                 "rms_l": b.std(), "rms_s": v[s - int(.0015 * hz):s].std()}
            pk = spike_peaks(v)
            m = (e - s) // 2                             # clock check: second half of the step, and as much before it
            r["during"], r["before"] = v[e - m:e].mean() - b.mean(), v[max(0, s - m):s].mean() - b.mean()
            r["pulse_s"], r["rest_s"], r["spikes_rest"] = (e - s) / hz, (len(v) - e + s) / hz, int(((pk < s) | (pk >= e)).sum())
            if low:
                bad = np.flatnonzero(np.isnan(v))        # an aborted sweep ends in NaN
                stop = bad[0] if len(bad) else len(v)
                if not len(pk) and stop > e + 50:
                    x = (r, np.arange(stop) / hz, v[:stop], (i - base)[:stop], s / hz, e / hz)
                    r["peak_t"] = x[1][sf.voltage_deflection(*x[1:], "min")[1]]
                    sub_thr.append(x)
            else:
                r["spikes"] = int(((pk >= s) & (pk < e)).sum())
                n0, n1 = round(.005 * hz), round(.01 * hz)
                w = [v[p - n0:p + n1] for p in pk if p - n0 >= 0 and p + n1 <= len(v)]
                if r["spikes"] and w:
                    r["wave"] = np.mean(w, 0).astype("f4")
            sweeps.append(r)
        out["tau_all"], out["sweeps_all"], out["R"] = _tau(sub_thr)
        good = [x for x in sub_thr if all(sweep_rule(x[0], out["R"]).values())]
        out["tau_rule"], out["sweeps_rule"], _ = _tau(good)
        out["tau_strict"] = _tau([x for x in good if np.isfinite(x[0]["bridge"] + x[0]["bias"])])[0]
        out["seal"], out["access"] = _lab_notebook(f["general/labnotebook"])
    out["sweeps"] = pd.DataFrame(sweeps)
    return out


def _lab_notebook(g):
    """Seal resistance (GOhm, largest) and access resistance (MOhm, last) entered by the user of MIES."""
    g = g[list(g)[0]]
    keys = [x.decode() if isinstance(x, bytes) else str(x) for x in g["numericalKeys"][0]]
    val = g["numericalValues"][()]
    def entries(name):
        x = np.concatenate([val[:, j].ravel() for j, k in enumerate(keys) if k.startswith("USER_") and name in k and "QC" not in k] or [[]])
        return x[np.isfinite(x)]
    s, a = entries("seal resistance max"), entries("Smoke access resistance")
    return (s.max() / 1e9 if len(s) else np.nan), (a[-1] / 1e6 if len(a) else np.nan)


def rheobase(sweeps):
    """Per cell the rheobase sweep of lowest absolute amplitude with a spike during the pulse."""
    s = sweeps[sweeps.lab.isin(RHEO) & (sweeps.spikes > 0)]
    return s.assign(a=s.amp.abs()).sort_values(["a", "sweep"]).groupby("ses").first()


def waveform_pc1(W):
    """Min-max normalized over -2 to 4 ms, cut to -3 to 6 ms, centred, first component by SVD."""
    X = np.stack(W.to_numpy())
    t = np.arange(X.shape[1]) / RATE * 1e3 - 5
    n, k = (t >= -2 - 1e-9) & (t <= 4 + 1e-9), (t >= -3 - 1e-9) & (t <= 6 + 1e-9)
    X = ((X - X[:, n].min(1, keepdims=True)) / np.ptp(X[:, n], axis=1)[:, None])[:, k]
    u, s, v = np.linalg.svd(X - X.mean(0), full_matrices=False)
    return pd.Series(u[:, 0] * s[0], index=W.index), s[0] ** 2 / (s ** 2).sum(), t[k], X


def welch(x, g, a, b):
    p, q = x[g == a].dropna(), x[g == b].dropna()
    r = stats.ttest_ind(p, q, equal_var=False)
    return (f"{a} n={len(p)} mean {p.mean():.3f} s.d. {p.std():.3f} vs {b} n={len(q)} mean {q.mean():.3f} s.d. {q.std():.3f}: "
            f"t={r.statistic:.2f} df={r.df:.1f} p={r.pvalue:.2g}")
