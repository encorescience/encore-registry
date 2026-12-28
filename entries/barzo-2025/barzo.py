"""Loading and feature extraction for dandiset 001281 (Barzo et al. 2025, eLife 13:RP100390).

Each NWB file of the dandiset holds one cell: CurrentClampSeries `Vm_<n>` in acquisition and
CurrentClampStimulusSeries `Stim_<n>` in stimulus, one pair per sweep of the step protocol, and the
patient's age, sex, surgical procedure and brain region in the Subject.

Where each parameter comes from (C = the claim's criterion or the claims file header, which cite
the paper; P = a passage of the paper, author step 1.6; A = an assumption; S = a standard choice
for a detail that cannot change a result):

- Voltage. The stored `conversion` of the Vm series is 1e-12 while the values are already in volts
  (resting values near -0.07). The raw values are used as volts and multiplied by 1000 for mV
  (finding, notebook cell `finding-vm-conversion`).
- Steps. The step is where the stimulus differs from its first sample; that first sample is the
  holding current, the step amplitude is the difference (P, Table 4 "Resting Vm": a holding
  current was used in some recordings and the resting potential is compensated for it).
- Baseline: mean of the pre-step part of the sweep, excluding the last 1 ms before onset (S).
- Steady state: mean of the last 100 ms of the step (C, O2 "the last 100 ms of the step is used
  as a standard choice").
- Smoothing for peak deflection and the 63% crossing: 1 ms running mean centred on each sample
  (S; a trailing mean would delay the crossing by about 0.5 ms).
- Series resistance is not in the files. `rs_est` is the voltage 0.1 to 0.3 ms after the onset
  of the -100 pA step, over the current: the drop across an uncompensated series resistance. It
  is a rough estimate made here (A), used only for a variant of the 331-cell set.
- Resting Vm (C, O1 b): pre-step baseline minus holding current times input resistance. Readings
  computed: `vrest_first` (first sweep of the protocol, the one closest to break-in, A), and
  `vrest_mean` (mean over all sweeps); `vrest_first_raw` without the holding correction.
- Input resistance (C, O2): `rin_a` mean over hyperpolarizing steps of dV_ss / I; `rin_b`
  slope of the steady-state deflection (each sweep against its own baseline, so that drift
  between sweeps does not enter) against I over the same steps; `rin_c` dV_ss / I on the -100 pA step
  alone (P, Results, Age-dependent differences in intrinsic subthreshold membrane properties,
  paragraph 2: "Input resistance, tau and sag ratio were measured on voltage deflections elicited
  by injecting negative (-100 pA) current steps into the cells").
- Tau (C, O3): `tau_a` time from step onset to 63% of the steady-state deflection, averaged
  over hyperpolarizing steps; `tau_b` single exponential fitted from step onset to the time of
  the peak deflection (window capped at 200 ms, S), averaged; `tau_a100`, `tau_b100` the same
  on the -100 pA step alone (P, the Results passage cited for `rin_c`); `tau_c`, `tau_c100` as
  `tau_a` with the series-resistance jump (`rs_est`, below) taken out of the deflection (A).
- Sag ratio on the -100 pA step (C, O4): `sag_a` (peak - ss)/peak deflection, `sag_b`
  (peak - ss)/ss deflection, `sag_c` Vpeak/Vss - 1 in mV; `sag_ac`, `sag_bc` as `sag_a`, `sag_b`
  with the series-resistance jump (`rs_est`) taken out of the deflection (A: the traces are not
  bridge balanced, and input resistance matches Table 1 only with the jump taken out).
- APs (C, O5): counted at upward crossings of 0 mV inside the step (S, named in the claims file);
  threshold where dV/dt first exceeds 20 mV/ms (`_t20`) or 10 mV/ms (`_t10`), searched back
  over at most 5 ms before the peak (S).
- Rheobase: smallest step with at least one AP (P, Table 4). `rheo_any`, `lat_any`: rheobase and
  latency when fast events that stay below 0 mV also count (`spike_events`; a check, S);
  `n_small` the number of such events per cell.
- Half-width: width at half of the threshold-to-peak amplitude (P, Table 4); `hw_all` mean over
  all APs (O6 a), `hw_rheo` first AP of the rheobase step (O6 b).
- Up-stroke: maximum dV/dt between threshold and peak, mean over all APs (P, Table 4).
- Amplitude: peak minus threshold, mean over all APs (P, Table 4).
- F-I slope (C, O7): rate = APs / step duration; `fi_a` steps from rheobase up, `fi_b` all
  depolarizing steps with zeros below rheobase. Linear least squares, Hz/pA.
- Latency: step onset to the threshold of the first AP of the rheobase step (P, Table 4; the
  threshold as the AP time is S).
- Adaptation (C, O8): mean over consecutive ISI pairs of (ISI[n+1]-ISI[n])/(ISI[n+1]+ISI[n]);
  `adapt_a` averaged over sweeps with >= 3 APs, `adapt_b` on the highest step with >= 3 APs.
- Burst (C, burst-firing-fraction): first ISI < 10 ms; `isi1_min` the shortest first ISI over all
  steps (reading a, inf when no step has two APs), `isi1_first3` the first ISI on the first step
  with >= 3 APs (reading b); the 10 ms limit is applied in the notebook.
"""
import io
import re
import time

import h5py
import numpy as np
import requests
from scipy.optimize import curve_fit

DANDISET = "001281"
VERSION = "0.251110.1752"
API = "https://api.dandiarchive.org/api"

GROUPS = ["infant", "early childhood", "late childhood", "adolescence",
          "young adulthood", "middle adulthood", "late adulthood"]


def age_group(age):
    """Age groups of the Results, paragraph 1 (claims file header): <1, 1-6, 7-12, 13-19,
    20-39, 40-59, >=60 years."""
    if age < 1:
        return GROUPS[0]
    for lim, g in [(7, 1), (13, 2), (20, 3), (40, 4), (60, 5)]:
        if age < lim:
            return GROUPS[g]
    return GROUPS[6]


def parse_age(s):
    """ISO 8601 duration such as 'P62.0Y' or 'P0.2822Y', in years."""
    m = re.fullmatch(r"P([\d.]+)Y", s)
    if m is None:
        raise ValueError(f"unparsed age {s!r}")
    return float(m.group(1))


def list_assets():
    url = f"{API}/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=1000"
    out = []
    while url:
        r = requests.get(url, timeout=60)
        r.raise_for_status()
        j = r.json()
        out += j["results"]
        url = j["next"]
    return out


def open_asset(asset_id):
    """Stream one NWB file into memory (one HTTP request, nothing written to disk) and open it
    with h5py."""
    url = f"{API}/assets/{asset_id}/download/"
    for attempt in range(4):
        try:
            r = requests.get(url, timeout=300)
            r.raise_for_status()
            return h5py.File(io.BytesIO(r.content), "r")
        except Exception:
            if attempt == 3:
                raise
            time.sleep(5 * (attempt + 1))


def _s(x):
    return x.decode() if isinstance(x, bytes) else x


def read_meta(h):
    g = h["general"]
    sub = g["subject"]
    desc = _s(sub["description"][()])
    m = re.fullmatch(r"Disease: (\S+) Brain Region: (.+)", desc)
    return dict(subject_id=_s(sub["subject_id"][()]), age_str=_s(sub["age"][()]),
                age=parse_age(_s(sub["age"][()])), sex=_s(sub["sex"][()]),
                disease=m.group(1), region_raw=m.group(2), session_id=_s(g["session_id"][()]),
                start=_s(h["session_start_time"][()]), n_processing=len(h["processing"]),
                n_analysis=len(h["analysis"]),
                vm_conversion=float(h["acquisition"][next(iter(h["acquisition"]))]["data"].attrs["conversion"]),
                **_free_text(h))


def _free_text(h):
    """The free-text and amplifier fields that could hold a soma depth, a break-in potential or a
    series resistance (verifier, round 1): the slice and experiment descriptions, the electrode
    description, and the bias current, bridge balance and capacitance compensation of the
    first Vm series, with its description and comments."""
    g = h["general"]
    a = h["acquisition"][next(iter(h["acquisition"]))]
    out = dict(slices=_s(g["slices"][()]) if "slices" in g else None,
               experiment_description=_s(g["experiment_description"][()]) if "experiment_description" in g else None,
               electrode_description=_s(g["intracellular_ephys/Micropipette/description"][()])
               if "intracellular_ephys/Micropipette/description" in g else None,
               vm_description=_s(a.attrs.get("description")), vm_comments=_s(a.attrs.get("comments")))
    for k in ["bias_current", "bridge_balance", "capacitance_compensation"]:
        out[k] = float(a[k][()]) if k in a else None
    return out


def read_sweeps(h):
    """List of sweeps: dict(v=mV array, rate=Hz, hold=pA, amp=pA, on=index, off=index)."""
    keys = sorted(h["acquisition"], key=lambda k: int(k.split("_")[1]))
    sweeps = []
    for k in keys:
        a = h["acquisition"][k]
        v = a["data"][:] * 1000.0  # values are volts (see module docstring)
        rate = float(a["starting_time"].attrs["rate"])
        st = h["stimulus/presentation/" + k.replace("Vm", "Stim")]["data"][:] * 1e12  # pA
        hold = st[0]
        nz = np.nonzero(np.abs(st - hold) > 0.5)[0]
        if len(nz):
            amp = float(np.median(st[nz[0]:nz[-1] + 1]) - hold)
            on, off = int(nz[0]), int(nz[-1]) + 1
        else:
            amp, on, off = 0.0, None, None
        sweeps.append(dict(v=v, rate=rate, hold=float(hold), amp=round(amp, 1), on=on, off=off,
                           name=k))
    # the 0 pA sweep has no step in its stimulus: give it the step window of the others
    ons = [s["on"] for s in sweeps if s["on"] is not None]
    offs = [s["off"] for s in sweeps if s["off"] is not None]
    for s in sweeps:
        if s["on"] is None and ons:
            s["on"], s["off"] = int(np.median(ons)), int(np.median(offs))
    return sweeps


def _smooth(v, n):
    """Trailing running mean over n samples (each value uses only earlier samples)."""
    if n <= 1:
        return v
    c = np.cumsum(np.concatenate([[0.0], v]))
    out = np.empty_like(v)
    out[n - 1:] = (c[n:] - c[:-n]) / n
    out[:n - 1] = c[1:n] / np.arange(1, n)
    return out


def detect_aps(v, rate, on, off, thr_dvdt):
    """APs inside the step: 0 mV upward crossings, peak, threshold, half-width, up-stroke."""
    dt = 1000.0 / rate  # ms
    dvdt = np.gradient(v, dt)
    end = min(len(v) - 1, off + int(2e-3 * rate))
    seg = v[on:end]
    up = np.nonzero((seg[:-1] < 0) & (seg[1:] >= 0))[0] + on
    down = np.nonzero((v[:-1] >= 0) & (v[1:] < 0))[0]
    aps = []
    prev_peak = on
    for u in up:
        d = down[down > u]
        stop = d[0] + 1 if len(d) else min(len(v), u + int(3e-3 * rate))
        pk = u + int(np.argmax(v[u:stop]))
        lo = max(prev_peak, pk - int(5e-3 * rate), 1)
        imax = lo + int(np.argmax(dvdt[lo:pk + 1]))
        below = np.nonzero(dvdt[lo:imax] < thr_dvdt)[0]
        th = lo + below[-1] + 1 if len(below) else lo
        vth, vpk = v[th], v[pk]
        amp = vpk - vth
        half = vth + amp / 2
        # half-width with linear interpolation on both flanks
        i1 = th + np.nonzero(v[th:pk + 1] >= half)[0][0]
        x1 = (i1 - 1) + (half - v[i1 - 1]) / (v[i1] - v[i1 - 1]) if v[i1] != v[i1 - 1] else i1
        after = np.nonzero(v[pk:min(len(v), pk + int(10e-3 * rate))] < half)[0]
        if len(after):
            i2 = pk + after[0]
            x2 = (i2 - 1) + (v[i2 - 1] - half) / (v[i2 - 1] - v[i2])
            hw = (x2 - x1) * dt
        else:
            hw = np.nan
        aps.append(dict(t_th=(th - on) * dt, t_pk=(pk - on) * dt, vth=vth, amp=amp, hw=hw,
                        up=float(np.max(dvdt[th:pk + 1]))))
        prev_peak = pk
    return aps


def spike_events(v, rate, on, off, thr_dvdt=20.0):
    """Fast rising events inside the step, to check what counting APs at 0 mV misses (verifier,
    round 1): runs where dV/dt, on a 0.2 ms running mean, exceeds `thr_dvdt`, merged when under
    1 ms apart, kept when the voltage rises by at least 10 mV from the start of the run to its
    peak within 1 ms after it (S). Runs that start in the first 2 ms of the step, the jump across
    the series resistance at the onset, are left out. Returns (start time in ms from onset, peak in
    mV) per event."""
    n = max(1, int(round(2e-4 * rate)))
    half = (n - 1) // 2
    vs = _smooth(v, n)
    vs = np.concatenate([vs[half:], np.full(half, vs[-1])])
    dt = 1000.0 / rate
    end = min(len(v) - 1, off + int(2e-3 * rate))
    dvdt = np.gradient(vs[on:end], dt)
    above = np.concatenate([[False], dvdt > thr_dvdt, [False]])
    starts = np.nonzero(~above[:-1] & above[1:])[0]
    stops = np.nonzero(above[:-1] & ~above[1:])[0]
    gap = int(1e-3 * rate)
    runs = []
    for a, b in zip(starts, stops):
        if runs and a - runs[-1][1] < gap:
            runs[-1][1] = b
        else:
            runs.append([a, b])
    out = []
    for a, b in runs:
        if a * dt < 2 or on + a >= off:
            continue
        pk = float(np.max(v[on + a:min(len(v), on + b + gap)]))
        if pk - vs[on + a] >= 10:
            out.append((a * dt, pk))
    return out


def _expfit(t, v):
    f = lambda t, c, a, tau: c + a * np.exp(-t / tau)
    try:
        p, _ = curve_fit(f, t, v, p0=(v[-1], v[0] - v[-1], 10.0), maxfev=5000)
        return p[2] if 0 < p[2] < 500 else np.nan
    except Exception:
        return np.nan


def cell_features(sweeps):
    out = {}
    rate = sweeps[0]["rate"]
    n1 = max(1, int(1e-3 * rate))
    hyper, base_all = [], []
    for s in sweeps:
        v, on, off = s["v"], s["on"], s["off"]
        base = float(np.mean(v[:max(on - n1, 1)]))
        s["base"] = base
        base_all.append(base)
        if s["amp"] < 0:
            ss = float(np.mean(v[off - int(0.1 * s["rate"]):off]))
            # running mean centred on each sample, so that a crossing found on it is not delayed
            half = (n1 - 1) // 2
            vs = _smooth(v, n1)
            vs = np.concatenate([vs[half:], np.full(half, vs[-1])])
            w = vs[on + n1:off - n1]
            ipk = int(np.argmin(w))
            peak = float(w[ipk])
            dss = ss - base
            dt = 1000.0 / s["rate"]
            # tau (a): first crossing of 63% of the steady-state deflection
            cross = np.nonzero(vs[on:off] - base <= 0.63 * dss)[0]
            tau_a = cross[0] * dt if len(cross) and dss < 0 else np.nan
            # tau (b): exponential fit from onset to the peak deflection (<= 200 ms)
            stop = on + n1 + min(ipk, int(0.2 * s["rate"]))
            if stop - on > 5 * n1:
                tt = np.arange(stop - on) * dt
                tau_b = _expfit(tt, v[on:stop])
            else:
                tau_b = np.nan
            # voltage jump 0.1 to 0.3 ms after onset: the drop across the uncompensated series
            # resistance, before the membrane has charged (a rough estimate, S)
            j0 = on + max(1, int(np.ceil(1e-4 * s["rate"])))
            j1 = on + max(2, int(np.ceil(3e-4 * s["rate"])) + 1)
            jump = float(np.mean(v[j0:j1])) - base
            # clock check: voltage change over the 1 ms after the stimulus onset, and over the
            # 1 ms after a false onset 20 ms earlier
            onset_dv = float(np.mean(v[on:on + n1]) - np.mean(v[on - n1:on]))
            fo = on - int(0.02 * s["rate"])
            false_dv = float(np.mean(v[fo:fo + n1]) - np.mean(v[fo - n1:fo])) if fo > n1 else np.nan
            # tau (c): as (a), with the series-resistance jump taken out of the deflection
            cross = np.nonzero(vs[j0:off] - base - jump <= 0.63 * (dss - jump))[0]
            tau_c = (j0 - on + cross[0]) * dt if len(cross) and dss < jump else np.nan
            # sag ratios (a) and (b) with the series-resistance jump taken out of the deflection (A)
            sag_ac = (peak - ss) / (peak - base - jump) if peak - base < jump else np.nan
            sag_bc = (peak - ss) / (dss - jump) if dss < jump else np.nan
            hyper.append(dict(amp=s["amp"], base=base, ss=ss, peak=peak, dss=dss, tau_a=tau_a,
                              sag_ac=sag_ac, sag_bc=sag_bc,
                              tau_b=tau_b, jump=jump, tau_c=tau_c, onset_dv=onset_dv,
                              false_dv=false_dv))
    hyper_ok = [x for x in hyper if x["dss"] < 0]
    out["n_sweeps"] = len(sweeps)
    out["n_hyper"] = len(hyper)
    out["hold"] = sweeps[0]["hold"]
    out["rate"] = rate
    out["step_ms"] = (sweeps[0]["off"] - sweeps[0]["on"]) * 1000.0 / rate
    out["amps"] = ",".join(f"{s['amp']:g}" for s in sweeps)
    if hyper_ok:
        out["rin_a"] = float(np.mean([x["dss"] / x["amp"] for x in hyper_ok])) * 1000.0  # mV/pA -> MOhm
        if len({x["amp"] for x in hyper_ok}) >= 2:
            # deflection of each sweep from its own baseline, so that drift between sweeps does not
            # enter the slope
            out["rin_b"] = float(np.polyfit([x["amp"] for x in hyper_ok], [x["dss"] for x in hyper_ok], 1)[0]) * 1000.0
        else:
            out["rin_b"] = np.nan
        out["tau_a"] = float(np.nanmean([x["tau_a"] for x in hyper_ok]))
        out["tau_c"] = float(np.nanmean([x["tau_c"] for x in hyper_ok]))
        out["tau_b"] = float(np.nanmean([x["tau_b"] for x in hyper_ok])) if np.isfinite([x["tau_b"] for x in hyper_ok]).any() else np.nan
        m100 = [x for x in hyper_ok if abs(x["amp"] + 100) < 1]
        if m100:
            x = m100[0]
            dpk = x["peak"] - x["base"]
            out["sag_a"] = (x["peak"] - x["ss"]) / dpk
            out["sag_b"] = (x["peak"] - x["ss"]) / x["dss"]
            out["sag_c"] = x["peak"] / x["ss"] - 1
            out["sag_ac"] = x["sag_ac"]
            out["sag_bc"] = x["sag_bc"]
            out["rin_c"] = x["dss"] / x["amp"] * 1000.0
            out["rs_est"] = x["jump"] / x["amp"] * 1000.0
            out["tau_a100"] = x["tau_a"]
            out["tau_b100"] = x["tau_b"]
            out["tau_c100"] = x["tau_c"]
            out["onset_dv"] = x["onset_dv"]
            out["false_dv"] = x["false_dv"]
        else:
            for k in ["sag_a", "sag_b", "sag_c", "sag_ac", "sag_bc", "rin_c", "tau_a100", "tau_b100", "rs_est", "tau_c100",
                      "onset_dv", "false_dv"]:
                out[k] = np.nan
    else:
        for k in ["rin_a", "rin_b", "rin_c", "tau_a", "tau_b", "tau_a100", "tau_b100", "sag_a",
                  "sag_b", "sag_c", "sag_ac", "sag_bc", "rs_est", "tau_c", "tau_c100", "onset_dv", "false_dv"]:
            out[k] = np.nan
    rin = out["rin_a"]
    hold = sweeps[0]["hold"]
    out["vrest_first_raw"] = base_all[0]
    out["vrest_mean_raw"] = float(np.mean(base_all))
    corr = hold * rin / 1000.0 if np.isfinite(rin) else 0.0  # pA * MOhm = uV
    out["vrest_first"] = base_all[0] - corr
    out["vrest_mean"] = float(np.mean(base_all)) - corr
    out["base_range"] = float(np.max(base_all) - np.min(base_all))
    # fast events that never reach 0 mV, and the rheobase and latency when they count as APs
    ev = [(s["amp"], spike_events(s["v"], s["rate"], s["on"], s["off"])) for s in sweeps if s["amp"] > 0]
    out["n_events"] = sum(len(e) for _, e in ev)
    out["n_small"] = sum(sum(pk < 0 for _, pk in e) for _, e in ev)
    out["n_small_sweeps"] = sum(any(pk < 0 for _, pk in e) for _, e in ev)
    with_ev = sorted((a, e) for a, e in ev if e)
    out["rheo_any"] = with_ev[0][0] if with_ev else np.nan
    out["lat_any"] = with_ev[0][1][0][0] if with_ev else np.nan
    # suprathreshold
    for thr, sfx in [(20.0, "_t20"), (10.0, "_t10")]:
        dep = [s for s in sweeps if s["amp"] > 0]
        per = []
        for s in dep:
            aps = detect_aps(s["v"], s["rate"], s["on"], s["off"], thr)
            per.append((s["amp"], aps, (s["off"] - s["on"]) / s["rate"]))
        sup = [p for p in per if len(p[1])]
        allaps = [a for p in per for a in p[1]]
        r = {}
        if not sup:
            r.update(rheo=np.nan, hw_all=np.nan, hw_rheo=np.nan, up=np.nan, ampl=np.nan,
                     fi_a=np.nan, fi_b=np.nan, lat=np.nan, adapt_a=np.nan, adapt_b=np.nan,
                     isi1_min=np.nan, isi1_first3=np.nan, n_aps=0, thr=np.nan)
        else:
            rheo_amp, rheo_aps, _ = min(sup, key=lambda p: p[0])
            r["rheo"] = rheo_amp
            r["n_aps"] = len(allaps)
            r["hw_all"] = float(np.nanmean([a["hw"] for a in allaps]))
            r["hw_rheo"] = rheo_aps[0]["hw"]
            r["up"] = float(np.mean([a["up"] for a in allaps]))
            r["ampl"] = float(np.mean([a["amp"] for a in allaps]))
            r["thr"] = float(np.mean([a["vth"] for a in allaps]))
            r["lat"] = rheo_aps[0]["t_th"]
            I = np.array([p[0] for p in per])
            f = np.array([len(p[1]) / p[2] for p in per])
            ka = I >= rheo_amp
            r["fi_a"] = float(np.polyfit(I[ka], f[ka], 1)[0]) if len(set(I[ka])) >= 2 else np.nan
            r["fi_b"] = float(np.polyfit(I, f, 1)[0]) if len(set(I)) >= 2 else np.nan
            ad = []
            for amp, aps, _ in per:
                if len(aps) >= 3:
                    isi = np.diff([a["t_pk"] for a in aps])
                    ad.append((amp, float(np.mean((isi[1:] - isi[:-1]) / (isi[1:] + isi[:-1])))))
            r["adapt_a"] = float(np.mean([x[1] for x in ad])) if ad else np.nan
            r["adapt_b"] = max(ad)[1] if ad else np.nan
            isi1 = [np.diff([a["t_pk"] for a in aps])[0] for amp, aps, _ in per if len(aps) >= 2]
            r["isi1_min"] = float(min(isi1)) if isi1 else np.inf
            three = [aps for amp, aps, _ in sorted(per, key=lambda p: p[0]) if len(aps) >= 3]
            r["isi1_first3"] = float(three[0][1]["t_pk"] - three[0][0]["t_pk"]) if three else np.nan
        for k, x in r.items():
            out[k + sfx] = x
    return out


def is_flat(v):
    return np.ptp(v) < 0.5 and abs(np.mean(v)) < 5


def process_asset(asset):
    h = open_asset(asset["asset_id"])
    meta = read_meta(h)
    sweeps = read_sweeps(h)
    # sweeps holding a flat trace near 0 mV (an empty second channel stored as sweeps in some
    # files; finding `finding-flat-sweeps`) are left out
    flat = [s for s in sweeps if is_flat(s["v"])]
    sweeps = [s for s in sweeps if not is_flat(s["v"])]
    feats = cell_features(sweeps)
    feats["n_flat"] = len(flat)
    # fingerprint for duplicate checks: the -100 pA response on a 1 ms grid (first 800 ms)
    fp = None
    for s in sweeps:
        if abs(s["amp"] + 100) < 1:
            step = max(1, int(round(s["rate"] / 1000)))
            fp = s["v"][s["on"]:s["on"] + 800 * step:step].astype(np.float32)
            break
    h.close()
    return dict(path=asset["path"], asset_id=asset["asset_id"], **meta, **feats), fp


def extract_all(assets, workers=6):
    """Features of every cell, and the -100 pA fingerprints, streamed with a few threads."""
    from concurrent.futures import ThreadPoolExecutor
    import pandas as pd
    with ThreadPoolExecutor(workers) as ex:
        res = list(ex.map(process_asset, assets))
    df = pd.DataFrame([r for r, _ in res])
    fps = {r["path"]: fp for r, fp in res}
    df["group"] = df["age"].map(age_group)
    return df, fps


# ---- statistics (claims file header M2, M3) ----

def kruskal(df, col, groups=GROUPS):
    """Kruskal-Wallis across the age groups (M2); returns (H, p, n)."""
    from scipy.stats import kruskal as kw
    xs = [df.loc[df["group"] == g, col].dropna().values for g in groups]
    xs = [x for x in xs if len(x)]
    H, p = kw(*xs)
    return float(H), float(p), int(sum(len(x) for x in xs))


def dunn(df, col, adjust=None, groups=GROUPS):
    """Post-hoc Dunn test (M2), p-values unadjusted (O9 a) or Bonferroni over all pairs (O9 b)."""
    import scikit_posthocs as sp
    d = df[["group", col]].dropna()
    d = d[d["group"].isin(groups)]
    m = sp.posthoc_dunn(d, val_col=col, group_col="group", p_adjust=adjust)
    return m.reindex(index=groups, columns=groups)


def mw(x, y):
    from scipy.stats import mannwhitneyu
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[np.isfinite(x)], y[np.isfinite(y)]
    if len(x) == 0 or len(y) == 0:
        return np.nan
    return float(mannwhitneyu(x, y, alternative="two-sided").pvalue)


def ttest(x, y):
    from scipy.stats import ttest_ind
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[np.isfinite(x)], y[np.isfinite(y)]
    if len(x) < 2 or len(y) < 2:
        return np.nan
    return float(ttest_ind(x, y).pvalue)


def m3(x, y):
    """Pairwise test chosen as in the Statistics section (M3): two-sample t-test when both
    samples pass the Lilliefors normality test at p >= 0.05, Mann-Whitney otherwise. Samples of
    fewer than 4 values are taken as not normal (Lilliefors needs 4)."""
    from statsmodels.stats.diagnostic import lilliefors
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[np.isfinite(x)], y[np.isfinite(y)]
    if len(x) == 0 or len(y) == 0:
        return np.nan, "none"
    normal = all(len(z) >= 4 and np.ptp(z) > 0 and lilliefors(z)[1] >= 0.05 for z in (x, y))
    return (ttest(x, y), "t") if normal else (mw(x, y), "MW")
