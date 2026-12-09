"""Loading and electrophysiological features for dandiset 001281.

Barzo, Szocs, Toth et al. (2025), eLife 13:RP100390, doi:10.7554/elife.100390, "Electrophysiology
and morphology of human cortical supragranular pyramidal cells in a wide age range".

Each NWB file holds one layer 2/3 pyramidal cell: current-clamp sweeps (`Vm_<n>`, volts) and their
current steps (`Stim_<n>`, amperes), and the patient's age, sex and a description with the
disease (surgical procedure) and brain region. Files are streamed from the archive at the pinned
version; nothing is written to disk.

Where the parameters come from (the claims file's header names the methods M1 to M6 and the open
details O1 to O10):

- 800 ms steps from -100 pA in 20 pA increments: Methods, Data analysis. Step onset and offset are
  read from each sweep's stimulus; the step amplitude is the stimulus value during the step.
- Feature definitions: Table 4 of the paper (Methods, "Examined electrophysiological
  properties"), claims file M5.
- Resting Vm, O1. The files store no break-in potential and no holding current (bias_current is
  NaN), so reading (b) is used: the mean of the pre-step baseline (0 to step onset) over all
  sweeps of the cell, with no holding-current correction (an assumption: the stimulus series are
  0 outside the steps).
- Input resistance, O2: (a) mean over hyperpolarizing steps of the steady-state deflection over
  the current; (b) the slope of the steady-state deflection against current over those steps.
  Steady state is the last 100 ms of the step (the claims file's standard choice).
- Tau, O3: (a) time from step onset to 63% of the steady-state deflection, per hyperpolarizing
  step, averaged; (b) a single exponential fitted from step onset to the peak deflection, per
  step, averaged.
- Sag ratio, O4, on the -100 pA step: (a) (peak - ss) / peak deflection; (b) (peak - ss) / ss
  deflection; (c) peak potential / steady-state potential - 1. Peak is the most negative value of
  the trace smoothed over 1 ms (`SMOOTH_MS`, a standard choice that cannot change the outcome).
- AP detection, O5: spikes are upward crossings of 0 mV during the step (the claims file's
  standard choice); the threshold (onset) is where dV/dt, going back from its maximum before the
  peak, first falls below 20 mV/ms (reading a) or 10 mV/ms (reading b).
- AP half-width, O6: (a) mean over all APs of the cell; (b) the first AP of the rheobase step.
  Width at half the threshold-to-peak amplitude, by linear interpolation.
- Up-stroke: mean over all APs of max dV/dt between onset and peak. Amplitude: mean over all APs
  of peak minus threshold (Table 4).
- F-I slope, O7: firing rate is APs per step duration; (a) steps from rheobase up; (b) all
  depolarizing steps, zero rates included. Least-squares line, Hz/pA.
- First AP latency: step onset to the threshold of the first AP on the rheobase step (Table 4).
- Adaptation, O8: (a) mean over sweeps with at least three APs of the mean over consecutive ISI
  pairs of (ISI(n+1) - ISI(n)) / (ISI(n+1) + ISI(n)); (b) the same on the highest step with three
  or more APs.
- Burst (burst-firing-fraction, readings named in the claim): first ISI under 10 ms (a) on any
  suprathreshold step; (b) on the rheobase step or the first step with at least three APs.
"""

from __future__ import annotations

import hashlib
import re

import h5py
import numpy as np
import remfile
import requests

DANDISET_ID = "001281"
DANDISET_VERSION = "0.251110.1752"
API = "https://api.dandiarchive.org/api"

AGE_GROUPS = ["infant", "early childhood", "late childhood", "adolescence",
              "young adulthood", "middle adulthood", "late adulthood"]
# Results, first paragraph: infant <1 y, early childhood 1-6 y, late childhood 7-12 y,
# adolescence 13-19 y, young adulthood 20-39 y, middle adulthood 40-59 y, late adulthood >=60 y.
# Ages are given in the files with one decimal of a year, so the bounds are 1, 7, 13, 20, 40, 60.
AGE_BOUNDS = [1, 7, 13, 20, 40, 60]

SS_WINDOW_S = 0.100       # steady state: last 100 ms of the step (claims file O2, standard choice)
SMOOTH_MS = 1.0           # smoothing for the sag peak and tau crossing (standard choice)
DVDT_THRESHOLDS = {"a": 20.0, "b": 10.0}   # mV/ms, O5
SPIKE_CROSS_MV = 0.0      # spike counting, O5 standard choice
BURST_ISI_MS = 10.0       # burst-firing-fraction readings


def age_group(age_years: float) -> str:
    return AGE_GROUPS[int(np.searchsorted(AGE_BOUNDS, age_years, side="right"))]


def parse_age(iso: str) -> float:
    """ISO 8601 age (P62.0Y, P0.25Y, P83D, P3M) in years."""
    m = re.fullmatch(r"P([\d.]+)([YMWD])", iso.strip())
    if m is None:
        raise ValueError(f"unreadable age {iso!r}")
    value, unit = float(m.group(1)), m.group(2)
    return value / {"Y": 1, "M": 12, "W": 52.1775, "D": 365.25}[unit]


def list_assets() -> list[dict]:
    url = f"{API}/dandisets/{DANDISET_ID}/versions/{DANDISET_VERSION}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        j = r.json()
        out += j["results"]
        url = j["next"]
    return sorted(out, key=lambda a: a["path"])


def asset_url(asset: dict) -> str:
    return f"{API}/assets/{asset['asset_id']}/download/"


def open_file(asset: dict) -> h5py.File:
    return h5py.File(remfile.File(asset_url(asset)), "r")


def _str(x) -> str:
    v = x[()]
    return v.decode() if isinstance(v, bytes) else str(v)


def read_cell(asset: dict) -> dict:
    """Read one file: metadata and every sweep (voltage in mV, step in pA, timing)."""
    with open_file(asset) as h:
        subj = h["general/subject"]
        desc = _str(subj["description"])
        m = re.match(r"Disease:\s*(.*?)\s*Brain Region:\s*(.*)$", desc)
        cell = {
            "path": asset["path"],
            "subject_id": _str(subj["subject_id"]),
            "age_iso": _str(subj["age"]),
            "sex": _str(subj["sex"]),
            "description": desc,
            "disease": m.group(1) if m else None,
            "region": m.group(2) if m else None,
            "session_id": _str(h["general/session_id"]),
            "session_start": _str(h["session_start_time"]),
            "sweeps": [],
        }
        acq = h["acquisition"]
        stim = h["stimulus/presentation"]
        names = sorted(acq, key=lambda s: int(s.split("_")[-1]))
        for name in names:
            ds = acq[name]["data"]
            sname = name.replace("Vm", "Stim")
            v = ds[:]
            s = stim[sname]["data"][:]
            rate = float(acq[name]["starting_time"].attrs["rate"])
            cell["sweeps"].append({
                "name": name,
                "v_mv": v * 1e3,           # the values are volts; see the conversion finding
                "conversion": float(ds.attrs["conversion"]),
                "unit": ds.attrs["unit"],
                "stim_pa": s * 1e12,
                "stim_conversion": float(stim[sname]["data"].attrs["conversion"]),
                "rate": rate,
                "rate_stim": float(stim[sname]["starting_time"].attrs["rate"]),
                "bias_current": float(acq[name]["bias_current"][()]) if "bias_current" in acq[name] else np.nan,
            })
    cell["age_years"] = parse_age(cell["age_iso"])
    cell["group"] = age_group(cell["age_years"])
    return cell


def step_window(stim_pa: np.ndarray) -> tuple[int, int, float] | None:
    """Onset and offset index of the step and its amplitude (pA); None for a 0 pA sweep."""
    nz = np.flatnonzero(np.abs(stim_pa - stim_pa[0]) > 0.5)
    if nz.size == 0:
        return None
    on, off = int(nz[0]), int(nz[-1]) + 1
    amp = float(np.median(stim_pa[on:off]) - stim_pa[0])
    return on, off, amp


def _smooth(x: np.ndarray, n: int) -> np.ndarray:
    if n <= 1:
        return x
    k = np.ones(n) / n
    return np.convolve(x, k, mode="same")


def detect_aps(v: np.ndarray, rate: float, on: int, off: int, dvdt_thr: float) -> list[dict]:
    """APs during the step: 0 mV upward crossings, threshold by dV/dt (O5)."""
    dt_ms = 1e3 / rate
    seg = v[on:off]
    up = np.flatnonzero((seg[:-1] < SPIKE_CROSS_MV) & (seg[1:] >= SPIKE_CROSS_MV))
    if up.size == 0:
        return []
    dvdt = np.gradient(v) / dt_ms
    aps = []
    max_back = int(3.0 / dt_ms)        # search 3 ms back from the 0 mV crossing for the onset
    for k, c in enumerate(up):
        c = c + on
        nxt = up[k + 1] + on if k + 1 < up.size else off
        # peak: maximum between the crossing and the next crossing (or 3 ms)
        stop = min(nxt, c + int(3.0 / dt_ms), len(v))
        p = c + int(np.argmax(v[c:stop]))
        lo = max(on, c - max_back, aps[-1]["peak_i"] + 1 if aps else on)
        if p - lo < 2:
            continue
        imax = lo + int(np.argmax(dvdt[lo:p + 1]))
        i = imax
        while i > lo and dvdt[i] >= dvdt_thr:
            i -= 1
        thr_i = i + 1 if dvdt[i] < dvdt_thr else i
        thr_i = min(thr_i, imax)   # an event whose dV/dt never reaches the threshold
        thr_v, peak_v = v[thr_i], v[p]
        amp = peak_v - thr_v
        half = thr_v + amp / 2
        # half-width by linear interpolation on the rising and falling sides
        r = np.flatnonzero(v[thr_i:p + 1] >= half)
        hw = np.nan
        if r.size:
            ri = thr_i + r[0]
            t_up = ri - 1 + (half - v[ri - 1]) / (v[ri] - v[ri - 1]) if v[ri] != v[ri - 1] else ri
            fall_stop = min(len(v), p + int(5.0 / dt_ms))
            f = np.flatnonzero(v[p:fall_stop] < half)
            if f.size:
                fi = p + f[0]
                t_dn = fi - 1 + (v[fi - 1] - half) / (v[fi - 1] - v[fi])
                hw = (t_dn - t_up) * dt_ms
        aps.append({
            "thr_i": thr_i, "peak_i": p, "thr_t_ms": (thr_i - on) * dt_ms,
            "threshold": thr_v, "peak": peak_v, "amplitude": amp, "half_width": hw,
            "upstroke": float(np.max(dvdt[thr_i:p + 1])),
        })
    return aps


def _adapt_index(isi: np.ndarray) -> float:
    return float(np.mean((isi[1:] - isi[:-1]) / (isi[1:] + isi[:-1])))


def _exp_tau(t_ms: np.ndarray, y: np.ndarray) -> float:
    from scipy.optimize import curve_fit
    if len(t_ms) < 10:
        return np.nan
    a0, c0 = y[0] - y[-1], y[-1]
    try:
        with np.errstate(all="ignore"):
            p, _ = curve_fit(lambda t, a, tau, c: a * np.exp(-t / tau) + c, t_ms, y,
                             p0=(a0, max(t_ms[-1] / 3, 1.0), c0), maxfev=5000)
    except Exception:
        return np.nan
    return float(p[1]) if 0 < p[1] < 500 else np.nan


def cell_features(cell: dict) -> dict:
    """All features of one cell under every reading; see the module docstring."""
    sweeps = cell["sweeps"]
    rates = {sw["rate"] for sw in sweeps}
    out = {k: cell[k] for k in ("path", "subject_id", "age_iso", "age_years", "group", "sex",
                                "description", "disease", "region", "session_id")}
    out["n_sweeps"] = len(sweeps)
    out["rate"] = sorted(rates)[0] if len(rates) == 1 else np.nan
    out["conversion"] = sweeps[0]["conversion"]
    out["bias_current_all_nan"] = bool(np.all(np.isnan([sw["bias_current"] for sw in sweeps])))
    sweep_hashes = [hashlib.sha1(np.ascontiguousarray(sw["v_mv"]).tobytes()).hexdigest()
                    for sw in sweeps]
    out["vm_hash"] = hashlib.sha1("".join(sweep_hashes).encode()).hexdigest()
    out["sweep_hashes"] = sweep_hashes

    base, hyper, depol, amps, durations = [], [], [], [], []
    for sw in sweeps:
        w = step_window(sw["stim_pa"])
        v, rate = sw["v_mv"], sw["rate"]
        if w is None:
            base.append(float(np.mean(v[: int(0.010 * rate)])))
            continue
        on, off, amp = w
        amps.append(round(amp))
        durations.append((off - on) / rate)
        b = float(np.mean(v[:on]))
        base.append(b)
        rec = {"sw": sw, "on": on, "off": off, "amp": amp, "base": b}
        (hyper if amp < 0 else depol).append(rec)
    out["amps_pa"] = sorted(set(amps))
    out["step_ms"] = float(np.median(durations)) * 1e3 if durations else np.nan
    out["onset_ms"] = (hyper or depol)[0]["on"] / (hyper or depol)[0]["sw"]["rate"] * 1e3 if (hyper or depol) else np.nan
    out["resting_vm"] = float(np.mean(base))

    # subthreshold, hyperpolarizing steps
    rin_a, defl, cur, tau_a, tau_b = [], [], [], [], []
    for r in hyper:
        v, rate, on, off = r["sw"]["v_mv"], r["sw"]["rate"], r["on"], r["off"]
        ss = float(np.mean(v[off - int(SS_WINDOW_S * rate):off])) - r["base"]
        defl.append(ss)
        cur.append(r["amp"])
        rin_a.append(ss / r["amp"] * 1e3)          # mV / pA = GOhm, * 1e3 = MOhm
        vs = _smooth(v, max(1, int(SMOOTH_MS * 1e-3 * rate)))
        d = vs[on:off] - r["base"]
        target = 0.63 * ss
        hit = np.flatnonzero(d <= target)
        tau_a.append(hit[0] / rate * 1e3 if hit.size else np.nan)
        pk = int(np.argmin(d))
        t = np.arange(pk + 1) / rate * 1e3
        tau_b.append(_exp_tau(t[::10], v[on:on + pk + 1][::10]))
    out["rin_a"] = float(np.mean(rin_a)) if rin_a else np.nan
    out["rin_b"] = float(np.polyfit(cur, defl, 1)[0] * 1e3) if len(cur) >= 2 else np.nan
    out["tau_a"] = float(np.nanmean(tau_a)) if tau_a else np.nan
    out["tau_b"] = float(np.nanmean(tau_b)) if np.any(np.isfinite(tau_b)) else np.nan
    out["n_hyper"] = len(hyper)

    m100 = [r for r in hyper if abs(r["amp"] + 100) < 1]
    out["has_minus100"] = bool(m100)
    if m100:
        r = m100[0]
        v, rate, on, off = r["sw"]["v_mv"], r["sw"]["rate"], r["on"], r["off"]
        vs = _smooth(v, max(1, int(SMOOTH_MS * 1e-3 * rate)))
        vpk = float(np.min(vs[on:off]))
        vss = float(np.mean(v[off - int(SS_WINDOW_S * rate):off]))
        pk, ss = vpk - r["base"], vss - r["base"]
        out["sag_a"] = (pk - ss) / pk
        out["sag_b"] = (pk - ss) / ss
        out["sag_c"] = vpk / vss - 1
        # clock check: the response to the -100 pA step starts at the step onset of the stimulus
        n2 = int(0.002 * rate)
        out["defl_pre_mv"] = float(np.mean(v[on - n2:on]) - np.mean(v[:on - n2]))
        out["defl_post_mv"] = float(np.mean(v[on + n2 // 2:on + n2 + n2 // 2]) - r["base"])
        hit10 = np.flatnonzero(vs[on - n2:off] - r["base"] <= 0.1 * ss)
        out["lag10_ms"] = (hit10[0] - n2) / rate * 1e3 if hit10.size else np.nan
    else:
        out["sag_a"] = out["sag_b"] = out["sag_c"] = np.nan

    # suprathreshold, depolarizing steps in increasing order
    depol.sort(key=lambda r: r["amp"])
    for key, thr in DVDT_THRESHOLDS.items():
        per_sweep = []
        for r in depol:
            aps = detect_aps(r["sw"]["v_mv"], r["sw"]["rate"], r["on"], r["off"], thr)
            per_sweep.append((r, aps))
        all_aps = [a for _, aps in per_sweep for a in aps]
        firing = [(r, aps) for r, aps in per_sweep if aps]
        out[f"n_aps_{key}"] = len(all_aps)
        if not firing:
            for f in ("rheobase", "hw_all", "hw_first", "upstroke", "amplitude", "latency",
                      "fi_a", "fi_b", "adapt_a", "adapt_b", "burst_a", "burst_b", "threshold"):
                out[f"{f}_{key}"] = np.nan
            continue
        r0, aps0 = firing[0]
        out[f"rheobase_{key}"] = r0["amp"]
        out[f"hw_all_{key}"] = float(np.nanmean([a["half_width"] for a in all_aps]))
        out[f"hw_first_{key}"] = float(aps0[0]["half_width"])
        out[f"upstroke_{key}"] = float(np.mean([a["upstroke"] for a in all_aps]))
        out[f"amplitude_{key}"] = float(np.mean([a["amplitude"] for a in all_aps]))
        out[f"threshold_{key}"] = float(np.mean([a["threshold"] for a in all_aps]))
        out[f"latency_{key}"] = float(aps0[0]["thr_t_ms"])
        rates_hz = [(r["amp"], len(aps) / ((r["off"] - r["on"]) / r["sw"]["rate"])) for r, aps in per_sweep]
        above = [(a, f) for a, f in rates_hz if a >= r0["amp"]]
        out[f"fi_a_{key}"] = float(np.polyfit(*zip(*above), 1)[0]) if len(above) >= 2 else np.nan
        out[f"fi_b_{key}"] = float(np.polyfit(*zip(*rates_hz), 1)[0]) if len(rates_hz) >= 2 else np.nan
        ad = []
        for r, aps in per_sweep:
            if len(aps) >= 3:
                isi = np.diff([a["thr_i"] for a in aps]) / r["sw"]["rate"] * 1e3
                ad.append(_adapt_index(isi))
        out[f"adapt_a_{key}"] = float(np.mean(ad)) if ad else np.nan
        out[f"adapt_b_{key}"] = ad[-1] if ad else np.nan
        first_isi = [np.diff([a["thr_i"] for a in aps][:2])[0] / r["sw"]["rate"] * 1e3
                     for r, aps in per_sweep if len(aps) >= 2]
        out[f"burst_a_{key}"] = bool(first_isi and min(first_isi) < BURST_ISI_MS)
        three = [(r, aps) for r, aps in per_sweep if len(aps) >= 3]
        b = False
        for r, aps in ([(r0, aps0)] if len(aps0) >= 2 else []) + three[:1]:
            isi1 = (aps[1]["thr_i"] - aps[0]["thr_i"]) / r["sw"]["rate"] * 1e3
            b = b or isi1 < BURST_ISI_MS
        out[f"burst_b_{key}"] = b
        out[f"max_rate_{key}"] = max(f for _, f in rates_hz)
    return out


def process(asset: dict) -> dict:
    """Stream one file and return its features; the sweeps are dropped once measured."""
    return cell_features(read_cell(asset))


def load_all(workers: int = 12):
    """Features of every cell of the pinned version, as a DataFrame (one row per file).

    Files are streamed in parallel processes; each holds one file's sweeps at a time (under 0.4
    GB). Streaming is network-bound, so more workers than CPUs are used."""
    import concurrent.futures as cf

    import pandas as pd
    assets = list_assets()
    with cf.ProcessPoolExecutor(workers) as ex:
        rows = list(ex.map(process, assets))
    return pd.DataFrame(rows).sort_values("path").reset_index(drop=True)


# ---------------------------------------------------------------------------------------------
# Statistics (claims file M2, M3, O9)

def kruskal(df, col: str, groups=AGE_GROUPS):
    """Kruskal-Wallis across the age groups (M2); cells with no value are left out."""
    from scipy.stats import kruskal as kw
    samples = [df.loc[df.group == g, col].dropna().to_numpy() for g in groups]
    samples = [s for s in samples if len(s)]
    return kw(*samples)


def dunn(df, col: str, adjust: str | None = None, groups=AGE_GROUPS):
    """Post-hoc Dunn test p-values (M2), unadjusted (O9 a) or Bonferroni over all pairs (O9 b)."""
    import scikit_posthocs as sp
    d = df[df.group.isin(groups)].dropna(subset=[col])
    p = sp.posthoc_dunn(d, val_col=col, group_col="group", p_adjust=adjust)
    present = [g for g in groups if g in p.index]
    return p.loc[present, present]


def pairwise(x, y, test: str = "M3"):
    """Two-group test: "t" (two-sample t-test), "mw" (Mann-Whitney, two-sided), or "M3": the
    t-test when the Lilliefors test does not reject normality in either group (p >= 0.05), the
    Mann-Whitney test otherwise (Methods, Statistics). Returns (test used, p)."""
    from scipy.stats import mannwhitneyu, ttest_ind
    from statsmodels.stats.diagnostic import lilliefors
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[np.isfinite(x)], y[np.isfinite(y)]
    if len(x) < 2 or len(y) < 2:
        return test, np.nan
    if test == "M3":
        normal = all(len(s) >= 4 and lilliefors(s)[1] >= 0.05 for s in (x, y))
        test = "t" if normal else "mw"
    if test == "t":
        return "t", float(ttest_ind(x, y).pvalue)
    return "mw", float(mannwhitneyu(x, y, alternative="two-sided").pvalue)
