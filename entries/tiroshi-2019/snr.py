"""Loading and measures for CRCNS snr-1 (Tiroshi & Goldberg 2019, PLoS Comput Biol 15:e1006782).

The data set is one file, ``snr-1/live/data.tar.gz`` (MD5 3a2d9f5d980510a8c328ee75d511e0df in the
data set's checksums.md5), streamed from the public S3 bucket ``crcnsarchive``. It holds four MATLAB
7.3 (HDF5) files. ``stream_reduced`` reads the archive once, in order, opens each member in memory
with h5py and reduces it to what the analyses use, so that no file is written to disk and only one
member is held at a time.

Data set: crcns:snr-1/unversioned, doi:10.6080/K0S75DH3.

Where each parameter comes from is said where it is defined:
  [paper] a passage of the paper (Methods unless said), quoted in the notebook;
  [claim] the criterion of the claim in claims/tiroshi-2019.yaml;
  [std]   a standard choice for a detail that cannot change a result, said to be one;
  [assumption] a choice the paper leaves open that could matter; run under each reading in the notebook.
"""
import io
import tarfile

import fsspec
import h5py
import numpy as np
from scipy import optimize, signal, stats

URL = "https://crcnsarchive.s3-us-west-2.amazonaws.com/snr-1/live/data.tar.gz"
DATASET = "crcns:snr-1/unversioned"
DOI = "10.6080/K0S75DH3"
MD5 = "3a2d9f5d980510a8c328ee75d511e0df"
FS = 20000.0  # [paper] "digitized at 20 kHz"; checked against param.xScale in the notebook

ELECTRO_DECIM = 10  # [std] block means of 10 samples (2 kHz) for 0.25-16 Hz sinusoids
ENTRAIN_DECIM = 20  # [std] 1 kHz copy of the stimulus for phases of 2.5-21 Hz cosines


# ----------------------------------------------------------------------------- reading
def _cellstr(h, ds):
    out = []
    for r in ds[()].ravel():
        v = h[r][()]
        out.append("".join(map(chr, v.ravel())) if v.dtype != np.uint64 else "")
    return out


def _param(h, g):
    p = g["param"]
    out = {}
    for k in p.keys():
        ds = p[k]
        cls = ds.attrs.get("MATLAB_class", b"")
        if cls == b"cell":
            out[k] = _cellstr(h, ds)
        elif cls == b"char":
            out[k] = "".join(map(chr, ds[()].ravel()))
        else:
            out[k] = ds[()].ravel()
    return out


def _recordings(h):
    """Every group holding 'data' and 'param', with its path split into parts."""
    found = []

    def vis(name, obj):
        if isinstance(obj, h5py.Group) and "data" in obj and "param" in obj:
            found.append(name)

    h.visititems(vis)
    return found


def _block_mean(x, n):
    m = x.shape[-1] // n
    return x[..., : m * n].reshape(x.shape[:-1] + (m, n)).mean(-1)


# ----------------------------------------------------------------------------- spikes
def spike_candidates(v, fs=FS):
    """Candidate spikes in a voltage trace: peaks of the band-passed trace (300 Hz to 3 kHz,
    2nd-order Butterworth, zero phase) [std]. Returns sample indices, peak heights and the
    noise SD estimated as MAD/0.6745 of the band-passed trace. The threshold is applied later
    (``spikes_from_candidates``) so that it can be varied. The paper says only "spikes were
    detected" (Methods, PRC estimation)."""
    sos = signal.butter(2, [300, 3000], btype="band", fs=fs, output="sos")
    hp = signal.sosfiltfilt(sos, v)
    sd = np.median(np.abs(hp - np.median(hp))) / 0.6745
    pk, pr = signal.find_peaks(hp, height=4 * sd, distance=int(0.002 * fs))
    return pk.astype(np.int64), pr["peak_heights"].astype(np.float32), float(sd)


SPIKE_REL = 0.2  # [std] see spikes_from_candidates


def spikes_from_candidates(idx, height, sd, k=None, rel=SPIKE_REL):
    """Spikes are candidates higher than ``rel`` times the 99th percentile of candidate heights
    and at least ``k`` noise SD [std]. The default, 0.2, lies in the gap between the noise
    candidates and the spikes in every recording (the notebook's spike-detection cell prints the
    candidates near it per recording); a first version used 0.5, which cut into the smaller spikes
    of several proximal recordings. The notebook shows the results under 0.2, 0.3 and 0.5."""
    if len(idx) == 0:
        return idx
    thr = rel * np.percentile(height, 99)
    if k is not None:
        thr = max(thr, k * sd)
    keep = height > thr
    return idx[keep]


def pulse_onsets(stim):
    """Light pulse onsets: upward crossings of half the stimulus maximum [std]."""
    thr = 0.5 * np.max(stim)
    return np.flatnonzero((stim[1:] > thr) & (stim[:-1] <= thr)) + 1


# ----------------------------------------------------------------------------- reduction
def _reduce_electro(h, name):
    g = h[name]
    d = g["data"][()]  # (channel, repetition, time)
    p = _param(h, g)
    ch = p["channelName"]
    i_cur, i_v, i_s = ch.index("Imemb"), ch.index("Vmemb"), ch.index("470 nm")
    return dict(
        current=_block_mean(d[i_cur], ELECTRO_DECIM).astype(np.float32),
        voltage=_block_mean(d[i_v], ELECTRO_DECIM).astype(np.float32),
        stim=_block_mean(d[i_s], ELECTRO_DECIM).astype(np.float32),
        fs=FS / ELECTRO_DECIM,
        param=p,
        n_samples=d.shape[-1],
    )


SNIP = (7.0, 9.0)  # [std] 2 s of the first section kept at full rate to show spike detection


def _reduce_barrage(h, name):
    """Cell-attached barrage recording: spike candidates and pulse onsets, plus a 1 kHz copy of the
    voltage for display and, for the first section, the full-rate voltage over ``SNIP`` (7 to 9 s,
    inside the steady state of the first repetition) to show spike detection."""
    g = h[name]
    p = _param(h, g)
    ch = p["channelName"]
    i_v, i_s = ch.index("Vmemb"), ch.index("470 nm")
    dset = g["data"]
    out = dict(param=p, n_samples=dset.shape[-1], sections=[])
    for r in range(dset.shape[1]):
        v = dset[i_v, r, :]
        s = dset[i_s, r, :]
        idx, ht, sd = spike_candidates(v)
        out["sections"].append(
            dict(cand=idx, height=ht, sd=sd, pulses=pulse_onsets(s), stim_max=float(s.max()),
                 v_1k=_block_mean(v, 20).astype(np.float32))
        )
        if r == 0:
            out["sections"][0]["v_snip"] = v[int(SNIP[0] * FS):int(SNIP[1] * FS)].astype(np.float32)
    return out


def _reduce_chr2(h, name):
    """Voltage-clamp barrage recording: the full-rate current (float32) and pulse onsets."""
    g = h[name]
    p = _param(h, g)
    ch = p["channelName"]
    i_c, i_v, i_s = ch.index("Imemb"), ch.index("Vmemb"), ch.index("470 nm")
    dset = g["data"]
    out = dict(param=p, n_samples=dset.shape[-1], sections=[])
    for r in range(dset.shape[1]):
        s = dset[i_s, r, :]
        out["sections"].append(
            dict(current=dset[i_c, r, :].astype(np.float32), pulses=pulse_onsets(s),
                 stim_max=float(s.max()), v_mean=float(np.mean(dset[i_v, r, :])))
        )
    return out


def _reduce_entrain(h, name):
    """Perforated-patch entrainment trial: spike candidates on the first voltage channel and the
    stimulus (light, or the injected current for CurrentInjection) at full rate for phases."""
    g = h[name]
    p = _param(h, g)
    ch = p["channelName"]
    cur = "CurrentInjection" in name
    i_v = ch.index("Vmemb")
    i_s = ch.index("Imemb") if cur else ch.index("470 nm")
    dset = g["data"]
    out = dict(param=p, n_samples=dset.shape[-1], sections=[])
    for r in range(dset.shape[1]):
        v = dset[i_v, r, :]
        s = dset[i_s, r, :]
        idx, ht, sd = spike_candidates(v)
        out["sections"].append(
            dict(cand=idx, height=ht, sd=sd, v_peak=v[idx].astype(np.float32),
                 stim_1k=_block_mean(s, ENTRAIN_DECIM).astype(np.float32),
                 v_1k=_block_mean(v, ENTRAIN_DECIM).astype(np.float32))
        )
        if r == 0:
            a = min(int(25 * FS), len(v) - int(2 * FS))
            out["sections"][0]["v_snip"] = v[a:a + int(2 * FS)].astype(np.float32)
            out["sections"][0]["snip_start"] = a
    return out


def stream_reduced(verbose=True):
    """Stream data.tar.gz once and return {experiment: {path: reduced recording}} with the
    experiments 'barrage', 'electro', 'chr2', 'entrain', and the member names and sizes."""
    out = {"members": []}
    with fsspec.open(URL, block_size=2**24).open() as f:
        with tarfile.open(fileobj=f, mode="r|gz") as tar:
            for m in tar:
                if not m.isfile():
                    continue
                out["members"].append((m.name, m.size))
                buf = io.BytesIO(tar.extractfile(m).read())
                with h5py.File(buf, "r") as h:
                    top = [k for k in h.keys() if not k.startswith("#")]
                    out.setdefault("top", {})[m.name] = top
                    names = _recordings(h)
                    if "Electrotonic" in m.name:
                        key, fn = "electro", _reduce_electro
                    elif "ChR2" in m.name:
                        key, fn = "chr2", _reduce_chr2
                    elif "Entrainment" in m.name:
                        key, fn = "entrain", _reduce_entrain
                    else:
                        key, fn = "barrage", _reduce_barrage
                    out[key] = {n: fn(h, n) for n in names}
                del buf
                if verbose:
                    print(f"read {m.name} ({m.size / 1e6:.0f} MB), {len(names)} recordings", flush=True)
    return out


# ----------------------------------------------------------------------------- electrotonic
def stim_segments(stim, fs):
    """Split a sinusoidal light stimulus into constant-frequency segments, using the times of its
    troughs (local minima of the 2 kHz trace, smoothed by a 5 ms mean [std]). Returns a list of
    (start, stop, frequency) in samples, start and stop at troughs, one segment per run of cycles
    whose periods agree within 4% [std] (adjacent frequencies of the sweep differ by 6% or more);
    segments outside 0.2 to 17 Hz (switching transients) are dropped."""
    k = int(0.005 * fs)
    sm = np.convolve(stim, np.ones(k) / k, mode="same")
    lo, hi = np.percentile(sm, 1), np.percentile(sm, 99)
    # troughs: minima below the lower quarter, separated by at least 25 ms (16 Hz period is 62 ms)
    tr, _ = signal.find_peaks(-sm, height=-(lo + 0.25 * (hi - lo)), distance=int(0.025 * fs))
    if len(tr) < 3:
        return []
    per = np.diff(tr) / fs
    segs = []
    start = 0
    for i in range(1, len(per) + 1):
        if i == len(per) or abs(per[i] - per[start]) > 0.04 * per[start]:
            n = i - start
            seg_per = np.median(per[start:i])
            if 0.2 <= 1.0 / seg_per <= 17:
                segs.append((int(tr[start]), int(tr[i]), 1.0 / seg_per, n))
            start = i
    return segs


SWEEP = np.array([0.25, 0.5, 0.75, 1, 1.25, 1.5, 1.75, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16])


def electro_table(E):
    """Per recording and stimulus frequency: the CCF phase lag (cycles) of the repetition-averaged
    current (reading ii(a)) and the mean of per-repetition lags (reading ii(b), circular mean), both
    with the current negated (reading i(a); i(b) gives the same lag by construction), and the
    response amplitude as half the peak-to-peak of the cycle- and repetition-averaged current
    (reading a of fig2f) and as the amplitude of the fitted sinusoid (reading b), in pA.
    Recordings are keyed by holding potential, cell, condition and file."""
    import pandas as pd

    rows = []
    for name, r in E.items():
        parts = name.split("/")
        hold, cell, cond = parts[1], parts[2], parts[3]
        fil = parts[4] if len(parts) > 4 else "File1"
        fs = r["fs"]
        segs = snr_segments = stim_segments(r["stim"][0], fs)
        for a, b, f, ncyc in segs:
            fn = SWEEP[np.argmin(np.abs(SWEEP - f))]
            if abs(fn - f) > 0.05 * fn:
                continue
            st = r["stim"][:, a:b].astype(float)
            cu = r["current"][:, a:b].astype(float)
            ph_avg, _ = ccf_phase(st.mean(0), cu.mean(0), fs, fn, sign=-1)
            per = [ccf_phase(st[k], cu[k], fs, fn, sign=-1)[0] for k in range(st.shape[0])]
            z = np.mean(np.exp(2j * np.pi * np.array(per)))
            # cycle average of the repetition-averaged current
            L = int(round(fs / fn))
            m = cu.mean(0)
            nc = len(m) // L
            cyc = m[: nc * L].reshape(nc, L).mean(0) if nc >= 1 else m
            amp_sine, _ = sine_fit(m, fs, fn)
            rows.append(dict(hold=hold, cell=cell, cond=cond, file=fil, f=fn, f_measured=f,
                             cycles=ncyc, reps=st.shape[0], phase=ph_avg,
                             phase_rep=(np.angle(z) / (2 * np.pi)) % 1.0,
                             amp_p2p=(cyc.max() - cyc.min()) / 2, amp_sine=amp_sine))
    T = pd.DataFrame(rows)
    for c in ["phase", "phase_rep"]:
        T[c] = (T[c] + 0.5) % 1.0 - 0.5  # lags in (-0.5, 0.5] cycles
    # where the sweep's segmentation split one frequency in two, keep the longest segment [std]
    T = T.sort_values("cycles", ascending=False).drop_duplicates(["hold", "cell", "cond", "file", "f"])
    return T.sort_values(["hold", "cell", "cond", "file", "f"]).reset_index(drop=True)


def cell_curves(T, files="pool"):
    """One phase and amplitude per holding potential, cell, condition and frequency. The -70 mV
    Cell6 full-field recording is in two files; ``files='pool'`` averages them (assumption: the two
    files are one cell's recording, as their times 14:34 and 14:37 and the paper's n = 6 suggest),
    ``files='File1'`` keeps the first only."""
    if files == "File1":
        T = T[T.file == "File1"]
    g = T.groupby(["hold", "cell", "cond", "f"])
    out = g[["amp_p2p", "amp_sine"]].mean()
    for c in ["phase", "phase_rep"]:
        z = g[c].apply(lambda x: np.mean(np.exp(2j * np.pi * x)))
        out[c] = np.angle(z) / (2 * np.pi)
    return out.reset_index()


def ccf_phase(stim, resp, fs, f, sign=-1):
    """Phase lag (cycles, 0 to 1) of the peak of the cross-correlation between the stimulus and
    ``sign`` times the response, over lags of one period [paper: "location of the peak in the
    cross-correlation function (CCF) between the two traces"]. sign=-1 negates the inward current
    (reading i(a) of the claim). The trough of the CCF with the current as recorded (reading i(b))
    is the same lag by construction, since the CCF with the negated current is its negative."""
    L = int(round(fs / f))
    nc = len(stim) // L
    if nc < 1:
        return np.nan, None
    s = stim[: nc * L] - stim[: nc * L].mean()
    r = sign * (resp[: nc * L] - resp[: nc * L].mean())
    # circular CCF over the whole cycles of the segment [std]
    c = np.real(np.fft.ifft(np.conj(np.fft.fft(s)) * np.fft.fft(r)))[:L] / len(s)
    lags = np.arange(L)
    return lags[np.argmax(c)] / L, c


def sine_fit(x, fs, f):
    """Amplitude and phase of the best sinusoid at frequency f (least squares)."""
    t = np.arange(len(x)) / fs
    M = np.column_stack([np.cos(2 * np.pi * f * t), np.sin(2 * np.pi * f * t), np.ones_like(t)])
    b, *_ = np.linalg.lstsq(M, x, rcond=None)
    return np.hypot(b[0], b[1]), np.arctan2(-b[1], b[0])


def cable_phase(f, tau, rho):
    """Eq 2 of the paper (case II, linear dendrite alpha=1, beta=omega*tau) plus the somatic phase
    Phi_S = arctan(2 pi f tau), in cycles: (Phi_0 + Phi_S)/2pi [paper, Results paragraph 5 and Eq 2,
    taken from the version of record's JATS XML]."""
    w = 2 * np.pi * np.asarray(f)
    a, b = 1.0, w * tau
    m = np.sqrt(a**2 + b**2)
    p = np.sqrt((m + a) / 2)
    q = np.sqrt((m - a) / 2)
    rho = max(float(rho), 1e-9)  # Phi_0 tends to 0 as rho tends to 0
    phi0 = np.arctan(q / p) - np.arctan(np.sin(rho * q) / (np.exp(rho * p) - np.cos(rho * q)))
    phis = np.arctan(w * tau)
    return (phi0 + phis) / (2 * np.pi)


def cable_phase2(f, tau_d, tau_s, rho):
    """Variant (b) of table1-cable-fit: separate dendritic and somatic time constants."""
    w = 2 * np.pi * np.asarray(f)
    a, b = 1.0, w * tau_d
    m = np.sqrt(a**2 + b**2)
    p = np.sqrt((m + a) / 2)
    q = np.sqrt((m - a) / 2)
    rho = max(float(rho), 1e-9)
    phi0 = np.arctan(q / p) - np.arctan(np.sin(rho * q) / (np.exp(rho * p) - np.cos(rho * q)))
    return (phi0 + np.arctan(w * tau_s)) / (2 * np.pi)


# ----------------------------------------------------------------------------- PRC
NBINS = 50  # [paper] "each interspike interval (ISI) was divided into 50 equally-sized bins"


def prc_regression(spikes, pulses, nbins=NBINS, trim=None):
    """PRC by multiple linear regression [paper, Methods, PRC estimation]: per ISI, pulse counts in
    50 phase bins, the grand mean count removed, ISI regressed on the 50 centred counts with an
    intercept. ``spikes`` and ``pulses`` are lists (one per repetition) of times in seconds within
    the steady-state window. ``trim=(lo, hi)`` keeps only ISIs within lo to hi times the median ISI,
    a sensitivity variant that is not in the paper. Returns (coefficients in s per pulse, intercept
    in s, number of ISIs)."""
    X, y = [], []
    allisi = np.concatenate([np.diff(s) for s in spikes if len(s) > 1])
    med = np.median(allisi)
    for sp, pu in zip(spikes, pulses):
        for a, b in zip(sp[:-1], sp[1:]):
            isi = b - a
            if trim is not None and not (trim[0] * med <= isi <= trim[1] * med):
                continue
            ph = (pu[(pu >= a) & (pu < b)] - a) / isi
            X.append(np.bincount(np.minimum((ph * nbins).astype(int), nbins - 1), minlength=nbins))
            y.append(isi)
    X = np.asarray(X, float)
    y = np.asarray(y)
    Xc = X - X.mean()
    M = np.column_stack([np.ones(len(y)), Xc])
    b, *_ = np.linalg.lstsq(M, y, rcond=None)
    return b[1:], b[0], len(y)


def triangle(phi, theta, A, C):
    """Triangle on the base 0 to 1 peaking at theta with amplitude A and offset C [paper, Methods,
    PRC estimation]."""
    phi = np.asarray(phi)
    up = A * phi / theta
    dn = A * (1 - phi) / (1 - theta)
    return np.where(phi <= theta, up, dn) + C


def fit_triangle(phi, z):
    best = None
    for th0 in np.linspace(0.3, 0.95, 14):
        try:
            p, _ = optimize.curve_fit(triangle, phi, z, p0=[th0, np.max(z), 0.0],
                                      bounds=([0.01, -1, -1], [0.999, 1, 1]))
        except RuntimeError:
            continue
        sse = np.sum((triangle(phi, *p) - z) ** 2)
        if best is None or sse < best[1]:
            best = (p, sse)
    return best[0]


# ----------------------------------------------------------------------------- PSTH model
def zhat(k, theta):
    """Fourier coefficients of the zero-offset unit triangle [paper, Eq 6 and Eq 7]."""
    k = np.asarray(k, float)
    out = np.empty(k.shape, complex)
    nz = k != 0
    out[~nz] = 0.5
    out[nz] = (np.exp(-2j * np.pi * k[nz] * theta) - 1) / (4 * np.pi**2 * theta * (1 - theta) * k[nz] ** 2)
    return out


def psth_model(t, fbase, fsteady, sigma, theta, kmax=100):
    """Eq 8 of the paper: R(t) = Fbase + H(t) (Fsteady - Fbase)/Z0 sum_k Zk exp(-[sigma^2 k^2 / 2 +
    i 2 pi k / T0] t), k from -100 to 100 [paper, Methods, PSTH estimation], t in seconds."""
    t = np.asarray(t, float)
    k = np.arange(-kmax, kmax + 1)
    Z = zhat(k, theta)
    T0 = 1.0 / fbase
    tt = np.clip(t, 0, None)[:, None]
    s = (Z[None, :] * np.exp(-(sigma**2 * k[None, :] ** 2 / 2 + 2j * np.pi * k[None, :] / T0) * tt)).sum(1).real
    return fbase + (t >= 0) * (fsteady - fbase) / 0.5 * s


# ----------------------------------------------------------------------------- entrainment
LOCK_THRESHOLD = 0.175  # [paper] "amplitude of the circular variance was larger than 0.175"


def stim_phase(stim, fs):
    """Phase of a sinusoidal stimulus in cycles, 0 at its trough, 0.5 at its peak [claim, opening
    comment; S1 Appendix "phase 0 is at the trough of the cosine"], from the analytic signal of the
    band-passed stimulus, and its frequency from the spectral peak."""
    x = stim - np.mean(stim)
    n = len(x)
    F = np.abs(np.fft.rfft(x * np.hanning(n), 16 * n))
    fr = np.fft.rfftfreq(16 * n, 1 / fs)
    f = fr[np.argmax(F)]
    sos = signal.butter(2, [0.6 * f, 1.6 * f], btype="band", fs=fs, output="sos")
    a = signal.hilbert(signal.sosfiltfilt(sos, x))
    # angle 0 at the peak of the cosine; the trough is phase 0 here
    ph = (np.angle(a) / (2 * np.pi) + 0.5) % 1.0
    return ph, f


def stim_on(stim_1k, win=500):
    """Samples (1 kHz) where the stimulus is on: 0.5 s windows whose peak-to-peak exceeds half that
    of the whole sweep [std]. Most sweeps are stimulated throughout; the 110 s sweeps begin with
    20 s without stimulus."""
    x = np.asarray(stim_1k)
    n = len(x) // win
    env = np.array([np.ptp(x[i * win:(i + 1) * win]) for i in range(n)]) / np.ptp(x)
    on = np.repeat(env > 0.5, win)
    return np.r_[on, np.repeat(on[-1:], len(x) - len(on))]


def locking_vector(phases, nbins=None):
    """Mean resultant vector of effective phases (cycles) [claim, opening comment]; with ``nbins``,
    computed from the normalized histogram of phases (reading i(b) of fig6i)."""
    phases = np.asarray(phases)
    if nbins is None:
        z = np.mean(np.exp(2j * np.pi * phases))
    else:
        h, e = np.histogram(phases, bins=nbins, range=(0, 1))
        c = (e[:-1] + e[1:]) / 2
        z = np.sum(h * np.exp(2j * np.pi * c)) / max(h.sum(), 1)
    return np.abs(z), (np.angle(z) / (2 * np.pi)) % 1.0


# ----------------------------------------------------------------------------- ChR2 kinetics
REP_S = 12.0  # [paper] "3 seconds of baseline recording followed by 9 seconds of barrage"
STEADY = (7.0, 12.0)  # [paper] steady state 4 to 9 s after barrage onset, in each 12 s repetition


def steady_mask(n, fs=FS, onset=3.0, window=STEADY):
    """Boolean mask of samples in the steady-state window of each 12 s repetition."""
    t = (np.arange(n) / fs) % REP_S
    return (t >= window[0]) & (t < window[1])


def pulse_response(current, pulses, fs=FS, pre=0.005, post=0.05, method="sta"):
    """Average current response to a light pulse in the steady-state windows, in pA, on lags from
    -pre to +post s. method='sta': pulse-triggered average with the pre-pulse mean (-5 to 0 ms)
    removed (reading i(a) of fig3c). method='deconv': linear kernel of the current on the pulse
    train, by least squares in the frequency domain (Welch cross-spectrum over 2**15-sample
    segments [std]) (reading i(b))."""
    mask = steady_mask(len(current), fs)
    pu = pulses[mask[pulses]]
    lags = np.arange(-int(pre * fs), int(post * fs))
    if method == "sta":
        pu = pu[(pu + lags[0] >= 0) & (pu + lags[-1] < len(current))]
        # stay inside the window so as not to average across its edges
        ok = mask[pu + lags[0]] & mask[pu + lags[-1]]
        pu = pu[ok]
        acc = np.zeros(len(lags))
        for k in range(0, len(pu), 5000):
            acc += current[pu[k:k + 5000, None] + lags[None, :]].sum(0)
        r = acc / len(pu)
        return lags / fs, r - r[lags < 0].mean(), len(pu)
    # deconvolution on the steady-state samples, one 5 s window at a time
    train = np.zeros(len(current))
    train[pu] = 1.0
    nseg = 2**15
    Sxy = 0
    Sxx = 0
    win = np.hanning(nseg)
    starts = np.flatnonzero(np.diff(mask.astype(int)) == 1) + 1
    if mask[0]:
        starts = np.r_[0, starts]
    for s0 in starts:
        e = s0 + int((STEADY[1] - STEADY[0]) * fs)
        x = train[s0:e] - train[s0:e].mean()
        y = current[s0:e] - current[s0:e].mean()
        for a in range(0, len(x) - nseg + 1, nseg // 2):
            X = np.fft.rfft(x[a:a + nseg] * win)
            Y = np.fft.rfft(y[a:a + nseg] * win)
            Sxy = Sxy + np.conj(X) * Y
            Sxx = Sxx + np.abs(X) ** 2
    h = np.fft.irfft(Sxy / Sxx, nseg)
    k = np.r_[h[lags[lags < 0]], h[lags[lags >= 0]]]
    return lags / fs, k - k[lags < 0].mean(), len(pu)


def double_exp(t, A, tau_rise, tau_decay):
    """Eq 9 of the paper, A(exp(-t/tau_rise) - exp(-t/tau_decay)), t from pulse onset (zero
    before it) [paper, Methods, PSTH estimation, last paragraph; form from the version of record]."""
    t = np.asarray(t)
    return np.where(t >= 0, A * (np.exp(-t / tau_rise) - np.exp(-t / tau_decay)), 0.0)


def fit_double_exp(t, r, window=0.03, min_ratio=None):
    """Least-squares fit of Eq 9 from pulse onset to ``window`` s (0.03 s a standard choice, 0.05 s
    a variant; the paper gives none). The smaller time constant is reported as tau rise. With
    ``min_ratio`` (a variant), tau decay is held at least ``min_ratio`` times tau rise, so that the
    fit cannot collapse to the alpha-function limit tau rise = tau decay with A unbounded."""
    sel = (t >= 0) & (t <= window)
    best = None
    for tr in [0.0005, 0.001, 0.002, 0.004]:
        for td in [0.003, 0.006, 0.012]:
            if td <= tr:
                continue
            a0 = r[sel].min() if r[sel].min() < -abs(r[sel].max()) else r[sel].max()
            try:
                if min_ratio is None:
                    p, _ = optimize.curve_fit(double_exp, t[sel], r[sel], p0=[a0 * 2, tr, td],
                                              bounds=([-1e4, 1e-5, 1e-5], [1e4, 0.2, 0.2]), maxfev=20000)
                    fn = double_exp
                else:
                    fn = lambda x, A, t1, k: double_exp(x, A, t1, t1 * k)
                    p, _ = optimize.curve_fit(fn, t[sel], r[sel], p0=[a0 * 2, tr, max(td / tr, min_ratio * 1.01)],
                                              bounds=([-1e4, 1e-5, min_ratio], [1e4, 0.2, 100]), maxfev=20000)
            except RuntimeError:
                continue
            sse = np.sum((fn(t[sel], *p) - r[sel]) ** 2)
            if best is None or sse < best[1]:
                best = (p, sse)
    if min_ratio is None:
        A, t1, t2 = best[0]
    else:
        A, t1, k = best[0]
        t2 = t1 * k
    return dict(A=A, tau_rise=min(t1, t2), tau_decay=max(t1, t2), sse=best[1])


def kinetics_model_free(t, r, window=0.03):
    """Model-free measures of an inward pulse response, as checks on the Eq 9 fits [std]: the time
    to peak, the 20 to 80% rise time, the time from the peak to the decay to half the peak, and
    the time constant of a single exponential fitted to the decay from the time it has fallen to
    80% of the peak to ``window`` s."""
    sel = (t >= 0) & (t <= window)
    tt, y = t[sel], -r[sel]  # inward current made positive
    k = int(np.argmax(y))
    pk = y[k]
    up = y[:k + 1]
    t20 = tt[np.argmax(up >= 0.2 * pk)]
    t80 = tt[np.argmax(up >= 0.8 * pk)]
    after = np.flatnonzero(y[k:] <= 0.5 * pk)
    t50 = tt[k + after[0]] - tt[k] if len(after) else np.nan
    a80 = np.flatnonzero(y[k:] <= 0.8 * pk)
    tau = np.nan
    if len(a80):
        j = k + a80[0]
        try:
            p, _ = optimize.curve_fit(lambda x, A, tau, c: A * np.exp(-(x - tt[j]) / tau) + c, tt[j:], y[j:],
                                      p0=[y[j], 0.005, 0.0], bounds=([0, 1e-4, -np.inf], [np.inf, 0.2, np.inf]), maxfev=20000)
            tau = p[1]
        except RuntimeError:
            pass
    return dict(t_peak=tt[k], rise_20_80=t80 - t20, half_decay=t50, tau_tail=tau)


# ----------------------------------------------------------------------------- barrage spiking
def barrage_cell(rec, fs=FS, rel=SPIKE_REL):
    """Spike and pulse times (s) of one barrage recording, split into its 12 s repetitions (times
    relative to the repetition start), pooling the recording's sections. ``rel`` is the spike
    threshold of ``spikes_from_candidates``."""
    reps = []
    for s in rec["sections"]:
        sp = spikes_from_candidates(s["cand"], s["height"], s["sd"], rel=rel) / fs
        pu = s["pulses"] / fs
        n = int(round(rec["n_samples"] / fs / REP_S))
        for k in range(n):
            a = k * REP_S
            reps.append(dict(spikes=sp[(sp >= a) & (sp < a + REP_S)] - a,
                             pulses=pu[(pu >= a) & (pu < a + REP_S)] - a))
    return reps


def prc_cell(reps, window=STEADY, trim=None):
    """PRC of one cell from the steady-state window of each repetition [paper, PRC estimation].
    Returns the raw coefficients (s per pulse), the mean ISI (s) and the number of ISIs."""
    sp = [r["spikes"][(r["spikes"] >= window[0]) & (r["spikes"] < window[1])] for r in reps]
    pu = [r["pulses"][(r["pulses"] >= window[0]) & (r["pulses"] < window[1])] for r in reps]
    coef, icpt, n = prc_regression(sp, pu, trim=trim)
    isis = np.concatenate([np.diff(s) for s in sp if len(s) > 1])
    return coef, isis.mean(), n


def fit_psth(t, rate, fbase, fsteady, window=0.05):
    """Fit sigma and theta of Eq 8 to the PSTH over the first ``window`` s after onset [paper, PSTH
    estimation: "the structure of the first 50 ms after stimulus onset"], with F_base and F_steady
    fixed at the observed rates, t in seconds (the paper's sigma unit, ms^-1/2, would make every
    k != 0 term vanish within 0.1 ms; see the notebook). Least squares on a grid (sigma 0.2 to 40,
    theta 0.30 to 0.99) refined locally [std]."""
    sel = (t >= 0) & (t <= window)
    tt, yy = t[sel], rate[sel]
    sig = np.geomspace(0.2, 40, 60)
    th = np.linspace(0.30, 0.99, 70)
    sse = np.array([[np.sum((psth_model(tt, fbase, fsteady, s, q) - yy) ** 2) for q in th] for s in sig])
    i, j = np.unravel_index(np.argmin(sse), sse.shape)
    res = optimize.minimize(lambda p: np.sum((psth_model(tt, fbase, fsteady, p[0], p[1]) - yy) ** 2),
                            [sig[i], th[j]], bounds=[(0.05, 100), (0.01, 0.995)], method="L-BFGS-B")
    return dict(sigma=res.x[0], theta=res.x[1], sse=res.fun, grid_sse=sse, grid_sigma=sig, grid_theta=th)


def fit_psth_theta(t, rate, fbase, fsteady, sigma, window=0.05):
    """Fit theta of Eq 8 alone with sigma fixed (variant of ``fit_psth``): grid over 0.30 to 0.99,
    refined by a bounded scalar search [std]."""
    sel = (t >= 0) & (t <= window)
    tt, yy = t[sel], rate[sel]
    th = np.linspace(0.30, 0.99, 70)
    sse = np.array([np.sum((psth_model(tt, fbase, fsteady, sigma, q) - yy) ** 2) for q in th])
    j = int(np.argmin(sse))
    lo, hi = th[max(j - 1, 0)], th[min(j + 1, len(th) - 1)]
    res = optimize.minimize_scalar(lambda q: np.sum((psth_model(tt, fbase, fsteady, sigma, q) - yy) ** 2),
                                   bounds=(lo, hi), method="bounded")
    return float(res.x), float(res.fun)


# ----------------------------------------------------------------------------- entrainment trials
def entrain_trials(E, fs=FS, gap_min=20.0, rel=SPIKE_REL):
    """One row per entrainment recording ('trial': a 'CellN' of the files, which are trials, not
    cells), with its stimulus frequency, the effective phases of the spikes fired while the stimulus
    is on (``stim_on``), its locking vector, its rate while stimulated (``rate``) and, where a sweep
    has more than 5 s without stimulus, the rate there (``free_rate``). Trials are
    grouped into cells by recording date and a gap of more than ``gap_min`` minutes between file
    times (assumption: the files carry no cell identifier; the grouping gives the paper's n = 6)."""
    import pandas as pd

    rows = []
    for name, r in E.items():
        cond, trial = name.split("/")[1:3]
        p = r["param"]
        d = p["fDate"]
        hh, mm, ss = (int(x) for x in p["fTime"].split(":"))
        ph_all, sp_all, nsp, dur, fr = [], [], [], 0.0, []
        free_n, free_t = 0, 0.0
        for s in r["sections"]:
            sp = spikes_from_candidates(s["cand"], s["height"], s["sd"], rel=rel)
            on = stim_on(s["stim_1k"])
            ph, f = stim_phase(s["stim_1k"][on], fs / ENTRAIN_DECIM)
            k = np.minimum((sp / ENTRAIN_DECIM).astype(int), len(on) - 1)
            idx = np.flatnonzero(on)
            pos = np.searchsorted(idx, k)
            ins = on[k]
            ph_all.append(ph[np.minimum(pos[ins], len(ph) - 1)])
            sp_all.append(sp / fs)
            nsp.append(int(ins.sum()))
            dur += on.sum() / 1000.0
            free_n += int((~ins).sum())
            free_t += (~on).sum() / 1000.0
            fr.append(f)
        phases = np.concatenate(ph_all)
        amp, arg = locking_vector(phases)
        amp20, arg20 = locking_vector(phases, nbins=20)
        rows.append(dict(cond=cond, trial=trial, date=d[6:] + d[3:5] + d[:2],
                         minutes=hh * 60 + mm + ss / 60, f=float(np.median(fr)), n_spikes=int(sum(nsp)),
                         sections=len(r["sections"]), duration=dur, rate=sum(nsp) / dur,
                         free_s=free_t, free_rate=free_n / free_t if free_t > 5 else np.nan,
                         amp=amp, phase=arg, amp20=amp20, phase20=arg20, phases=phases, spikes=sp_all))
    T = pd.DataFrame(rows).sort_values(["date", "minutes"]).reset_index(drop=True)
    new = (T.date != T.date.shift()) | (T.minutes - T.minutes.shift() > gap_min)
    T["cell"] = np.cumsum(new.values)
    return T


def bootstrap_mean_phase(ref_phase, ref_amp, n, observed, rng, nboot=100000, stat="arith"):
    """[paper, Methods, Statistics] The probability of the observed mean phase of a condition with
    n locked trials if its phases came from the reference condition, each reference phase drawn
    with probability proportional to its vector amplitude. Each resample is averaged with ``stat``,
    the kind of mean the observed value is ('arith', the arithmetic mean in cycles, or 'circ', the
    circular mean; for the amplitude-weighted circular mean 'circ' is used, as the draw with
    probability proportional to amplitude already weights the phases). The resampled means are
    centred on their own mean. Returns one-sided p (resampled means at or beyond the observed, in
    its direction from the centre), two-sided p, and the resampled means."""
    w = np.asarray(ref_amp) / np.sum(ref_amp)
    ph = np.asarray(ref_phase)
    means = np.empty(nboot)
    for a in range(0, nboot, 20000):  # in blocks, to bound memory [std]
        idx = rng.choice(len(ph), size=(min(20000, nboot - a), n), p=w)
        if stat == "arith":
            means[a:a + len(idx)] = ph[idx].mean(1)
        else:
            means[a:a + len(idx)] = (np.angle(np.exp(2j * np.pi * ph[idx]).mean(1)) / (2 * np.pi)) % 1.0
    centre = means.mean() if stat == "arith" else (np.angle(np.exp(2j * np.pi * means).mean()) / (2 * np.pi)) % 1.0
    d = np.mod(means - centre + 0.5, 1.0) - 0.5  # signed distance from the centre, in cycles
    do = (observed - centre + 0.5) % 1.0 - 0.5
    if do >= 0:
        p1 = (np.sum(d >= do) + 1) / (nboot + 1)
    else:
        p1 = (np.sum(d <= do) + 1) / (nboot + 1)
    p2 = (np.sum(np.abs(d) >= abs(do)) + 1) / (nboot + 1)
    return p1, p2, means


# ----------------------------------------------------------------------------- phase model
def tri_zero(x, theta):
    """Zero-offset unit triangle PRC peaking at theta (S1 Appendix, prc(x))."""
    x = np.mod(x, 1.0)
    return np.where(x < theta, x / theta, (1 - x) / (1 - theta))


def model_map(theta, g=7.0, f=7.0, eps=-5.0, dt=0.001, npsi=100, method="rk"):
    """S1 Appendix as given [paper, S1 Appendix]: dphi/dt = g + eps*prc(phi)*cos(2 pi (f t + psi)),
    integrated from phi = 0 until phi reaches 1 (the Poincare section PHI = 1), for psi = 0 to 1 in
    100 steps. method='rk': adaptive Runge-Kutta (scipy RK45, rtol 1e-10, steps at most DT = 0.001),
    standing for the file's METH=qual, XPPAUT's quality-controlled Runge-Kutta; method='euler':
    fixed Euler steps of DT, a variant. Returns psi, the time to reach phi = 1, and the map
    psi_{n+1} = psi_n + T_p f mod 1 (Eq 3 with T = 1/f)."""
    from scipy.integrate import solve_ivp

    psis = np.linspace(0, 1, npsi + 1)
    tp = np.empty(len(psis))
    for i, psi in enumerate(psis):
        if method == "rk":
            ev = lambda t, y: y[0] - 1.0
            ev.terminal, ev.direction = True, 1
            sol = solve_ivp(lambda t, y: [g + eps * tri_zero(y[0], theta) * np.cos(2 * np.pi * (f * t + psi))],
                            (0, 10.0), [0.0], method="RK45", rtol=1e-10, atol=1e-12, max_step=dt, events=ev)
            tp[i] = sol.t_events[0][0]
            continue
        phi, t = 0.0, 0.0
        while phi < 1.0:
            phi_new = phi + dt * (g + eps * tri_zero(phi, theta) * np.cos(2 * np.pi * (f * t + psi)))
            if phi_new >= 1.0:
                t += dt * (1.0 - phi) / (phi_new - phi)
                phi = 1.0
                break
            phi, t = phi_new, t + dt
        tp[i] = t
    return psis, tp, np.mod(psis + tp * f, 1.0)


def stable_fixed_points(psis, nxt):
    """Crossings of psi_{n+1} - psi_n (taken mod 1 into (-0.5, 0.5]) with zero, from positive to
    negative, which are the fixed points with slope below one; located by linear interpolation."""
    d = np.mod(nxt - psis + 0.5, 1.0) - 0.5
    out = []
    for i in range(len(d) - 1):
        if d[i] > 0 >= d[i + 1]:
            out.append(psis[i] + (psis[i + 1] - psis[i]) * d[i] / (d[i] - d[i + 1]))
    return out


def fit_cable(f, y, sem=None, separate=False):
    """Least-squares fit of the cable model to a mean phase curve (cycles) [claim table1-cable-fit:
    least squares a standard choice, SEM-weighted a variant; one shared tau (reading a) or separate
    dendritic and somatic time constants (reading b)]. Multiple starts [std]. Returns the parameters
    (tau in s, rho; or tau_d, tau_s, rho) and the residual sum of squares."""
    f = np.asarray(f, float)
    y = np.asarray(y, float)
    best = None
    for t0 in [0.003, 0.01, 0.03]:
        for r0 in [0.02, 0.2, 1.0, 3.0]:
            if separate:
                fn, p0, lo, hi = cable_phase2, [t0, t0, r0], [1e-4, 1e-4, 0], [0.5, 0.5, 50]
            else:
                fn, p0, lo, hi = cable_phase, [t0, r0], [1e-4, 0], [0.5, 50]
            try:
                p, _ = optimize.curve_fit(fn, f, y, p0=p0, sigma=sem, absolute_sigma=False,
                                          bounds=(lo, hi), maxfev=20000)
            except (RuntimeError, ValueError):
                continue
            w = 1.0 if sem is None else 1.0 / np.asarray(sem) ** 2
            sse = float(np.sum(w * (fn(f, *p) - y) ** 2))
            if best is None or sse < best[1]:
                best = (p, sse)
    return best
