"""From a 250 Hz recording to averages, and from averages to dSPM values per HCP-MMP parcel.

Method, "MEG acquisition and processing" and "MEG source localization" give the steps. What they
leave open is marked "assumption" (it could change a result) or "standard choice".
"""
import mne
import numpy as np
from mne.forward import _concatenate_coils, _create_meg_coils
from picard import picard
from scipy.signal import butter, find_peaks, sosfiltfilt
from scipy.spatial import ConvexHull

from mmn_io import SFREQ

TMIN, TMAX = -0.05, 0.3
N_PRE, N_POST = 12, 75  # samples at 250 Hz: -48 to 300 ms
TIMES = np.arange(-N_PRE, N_POST + 1) / SFREQ
WINDOWS = {"pitch": (0.07, 0.17), "duration": (0.11, 0.21)}  # Method, "Statistical analysis"
REJECT = 2.5e-12  # T, "Epochs with MEG signal exceeding +-2.5 pT were discarded"; magnetometers
LOOSE, SNR = 0.4, 3.0  # the paper's loose constraint; Brainstorm's default SNR
DEPTH_EXP, DEPTH_LIMIT = 0.5, 10.0  # Brainstorm's default depth weighting
REG = 0.1  # Brainstorm's default noise covariance regularisation
ORIGIN = (0.0, 0.0, 0.04)  # m, head coordinates: MaxFilter's default expansion origin
PARCELS = ["A1", "MBelt", "LBelt", "PBelt"]


def head_positions(rec):
    """Head position every five seconds from the continuous head position coils; None if they were off."""
    try:
        locs = mne.chpi.compute_chpi_locs(rec["info_raw"], rec["chpi"], t_step_max=1.0, too_close="info")
        pos = mne.chpi.compute_head_pos(rec["info_raw"], locs, dist_limit=0.01, gof_limit=0.95)
    except (RuntimeError, ValueError):
        return None
    # standard choice: a position more than 30 mm from the median is a failed fit, not a movement
    pos = pos[np.linalg.norm(pos[:, 4:7] - np.median(pos[:, 4:7], 0), axis=1) < 0.03]
    return pos if len(pos) > 5 else None


def maxwell(rec):
    """Temporal SSS with movement correction (the paper used MaxFilter, whose calibration files for this
    scanner are not in the dataset, so none are applied)."""
    meg = mne.pick_types(rec["info"], meg=True, exclude=[])
    raw = mne.io.RawArray(rec["data"][meg].astype(np.float64), mne.pick_info(rec["info"], meg), verbose="error")
    bads = [b for b in rec["info_raw"]["bads"] if b.startswith("MEG")]  # sensors the recording's own header marks
    raw.info["bads"] = list(bads)
    chk = raw.copy().crop(0, min(raw.times[-1], 120.0))
    noisy, flat = mne.preprocessing.find_bad_channels_maxwell(chk, h_freq=40.0, duration=10.0, min_count=6,
                                                             limit=7.0, origin=ORIGIN, bad_condition="warning",
                                                             verbose="error")
    bads = sorted(set(bads) | set(noisy) | set(flat))
    del chk
    raw.info["bads"] = bads
    pos = head_positions(rec)
    move = None
    if pos is not None:
        pos = pos.copy()
        pos[:, 0] = np.clip(pos[:, 0], raw.first_time, raw.times[-1])
        move = float(np.percentile(np.linalg.norm(pos[:, 4:7] - np.median(pos[:, 4:7], 0), axis=1), 95) * 1000)
    sss = mne.preprocessing.maxwell_filter(raw, st_duration=10.0, head_pos=pos, origin=ORIGIN, bad_condition="warning", verbose="error")
    return sss, {"bads": bads, "move_mm": move, "n_pos": 0 if pos is None else len(pos), "pos": pos}


def zero_phase(x, cutoff, kind, order):
    """Butterworth filter run forwards and backwards, which doubles its slope."""
    return sosfiltfilt(butter(order, cutoff, kind, fs=SFREQ, output="sos"), x, axis=1)


def remove_artefacts(x, aux, rank):
    """Remove at most one independent component each for blinks, horizontal eye movements and the heart.

    The paper used AMICA and chose the components by eye (no rule given). Here picard, which starts from
    the identity and so draws no random number, and the component most correlated with each electrode.
    """
    m = x.mean(1, keepdims=True)
    u, s, _ = np.linalg.svd(np.cov(x[:, ::4]))
    n = min(rank, int((s > s[0] * 1e-10).sum()))
    wh = u[:, :n].T / np.sqrt(s[:n])[:, None]
    z = wh @ (x - m)
    _, w, y = picard(zero_phase(z, 1.0, "high", 2)[:, ::2], ortho=True, extended=True, whiten=False, centering=False, w_init=np.eye(n),
                     max_iter=100, tol=1e-4, fun="tanh", verbose=False)
    src = w @ z
    a = np.linalg.pinv(w @ wh)
    drop, info = [], {}
    for kind, sig in aux.items():
        c = np.array([np.corrcoef(sig, zero_phase(q[None], [1.0, 15.0] if kind != "ecg" else [5.0, 35.0], "band", 2)[0])[0, 1]
                      for q in src])
        k = int(np.argmax(np.abs(c)))
        info[kind] = (k, float(abs(c[k])))
        if abs(c[k]) > 0.25 and k not in drop:  # standard choice: clearly the same signal
            drop.append(k)
    return x - a[:, drop] @ src[drop], info, drop


def coupling(x, aux):
    """Largest absolute correlation of any sensor of x with each electrode, in the electrode's band."""
    out = {}
    for kind, sig in aux.items():
        y = zero_phase(x, [1.0, 15.0] if kind != "ecg" else [5.0, 35.0], "band", 2)[:, ::2]
        s = sig[::2] - sig[::2].mean()
        y = y - y.mean(1, keepdims=True)
        out[kind] = float(np.abs(y @ s / np.sqrt((y ** 2).sum(1) * (s ** 2).sum())).max())
    return out


def heart_rate(sig):
    """Beats per minute from the peaks of the band-passed heart electrode, to check what it records."""
    z = np.abs(sig - np.median(sig))
    k, _ = find_peaks(z, height=0.4 * np.percentile(z, 99.5), distance=int(0.4 * SFREQ))
    return float(60 * SFREQ / np.median(np.diff(k)))


def evoked(rec, check=True):
    """Averages per condition, noise covariance and rejection counts for one recording. `check` adds how
    strongly the sensors follow the eye and heart electrodes before and after the removal."""
    sss, meta = maxwell(rec)
    aux = pick_aux(rec)
    picks = mne.pick_types(sss.info, meg=True, exclude=[])
    info = mne.pick_info(sss.info, picks)
    rank = int(sss.info["proc_history"][0]["max_info"]["sss_info"]["nfree"])
    x = zero_phase(sss.get_data(picks), 0.5, "high", 1)  # 12 dB/oct in total
    del sss, rec["data"]
    scale = np.where(np.array(info.get_channel_types()) == "mag", 1e12, 1e11 / 2)[:, None]
    mags = mne.pick_types(info, meg="mag")
    before = coupling(x[mags] * 1e12, aux) if check else None
    x, ica, drop = remove_artefacts(x * scale, aux, rank)
    after = coupling(x[mags], aux) if check else None
    x = zero_phase(x / scale, 20.0, "low", 2)  # 24 dB/oct in total
    ev = rec["events"]
    ok = (ev[:, 0] >= N_PRE) & (ev[:, 0] + N_POST < x.shape[1])
    ev = ev[ok]
    idx = ev[:, 0][:, None] + np.arange(-N_PRE, N_POST + 1)
    keep, sums, cov, ncov = np.zeros(len(ev), bool), {}, np.zeros((len(x),) * 2), 0
    for i in range(len(ev)):
        e = x[:, idx[i]]
        e = e - e[:, :N_PRE + 1].mean(1, keepdims=True)
        if np.abs(e[mags]).max() > REJECT:
            continue
        keep[i] = True
        c = int(ev[i, 1])
        s = sums.setdefault(c, [0, 0.0])
        s[0] += 1
        s[1] = s[1] + e
        b = e[:, :N_PRE + 1]
        cov += b @ b.T
        ncov += N_PRE
    av = {c: s[1] / s[0] for c, s in sums.items()}
    return {"info": info, "evoked": np.stack([av[c] for c in (1, 2, 3)]), "nave": [sums[c][0] for c in (1, 2, 3)],
            "n_events": [int((rec["events"][:, 1] == c).sum()) for c in (1, 2, 3)], "cov": cov / ncov,
            "rank": rank - len(drop), "ica": ica, "drop": drop, "dropped": len(drop), "coupling": (before, after),
            "heart": heart_rate(aux["ecg"]) if "ecg" in aux else np.nan, **meta}


def pick_aux(rec):
    """The electrodes near the eyes (061, 062) and for the heart (063).

    Only some files type these channels as EOG and ECG; the numbers are the same in those that do, and
    the sidecars do not describe them, so the numbers are used for all files (standard choice: the
    subtraction of averages removes most of what is not locked to the tones).
    """
    out = {}
    for i, n in enumerate(rec["info"]["ch_names"]):
        for num, kind, band in (("061", "eye 061", (1.0, 15.0)), ("062", "eye 062", (1.0, 15.0)), ("063", "ecg", (5.0, 35.0))):
            if n.endswith(num) and not n.startswith("MEG"):
                q = zero_phase(rec["data"][[i]], list(band), "band", 2)[0]
                if np.std(q) > 0:
                    out[kind] = q
    return out


# ---------------------------------------------------------------- forward and inverse

def sphere_fits(coils, hull_pts, hull_n, da):
    """One sphere per sensor fitted to the inner skull (overlapping spheres, Huang et al. 1999): points
    count by how strongly volume currents through them reach the sensor."""
    out = []
    for rmag, cosmag, w in coils:
        r0, n0 = rmag.mean(0), (cosmag * np.sign(w)[:, None]).sum(0)
        wt = 0.0
        for p, c, k in zip(rmag, cosmag, w):
            d = p - hull_pts
            wt = wt + k * (np.cross(d, hull_n) @ c) / np.linalg.norm(d, axis=1) ** 3
        wt = np.abs(wt) * da
        wt = wt / wt.sum()
        a = np.c_[2 * hull_pts, np.ones(len(hull_pts))]
        sol = np.linalg.lstsq(a * np.sqrt(wt)[:, None], (hull_pts ** 2).sum(1) * np.sqrt(wt), rcond=None)[0]
        out.append(sol[:3])
    return np.array(out)


def sarvas(rr, coil, center):
    """Field of unit dipoles (x, y, z) at rr in a sphere, at one coil: array of 3 x len(rr)."""
    rmag, cosmag, w = coil
    q0 = rr - center
    out = np.zeros((3, len(rr)))
    for p, n, k in zip(rmag, cosmag, w):
        r = p - center
        a = r - q0
        an, rn = np.linalg.norm(a, axis=1), np.linalg.norm(r)
        ar = a @ r
        f = an * (rn * an + rn ** 2 - q0 @ r)
        g1 = an ** 2 / rn + ar / an + 2 * an + 2 * rn
        g2 = an + 2 * rn + ar / an
        gn = g1 * (r @ n) - g2 * (q0 @ n)         # gradient of F along the coil normal
        # (Q x r0) . n = Q . (r0 x n);  (Q x r0) . r = Q . (r0 x r)
        out += k * 1e-7 * (np.cross(q0, n) / f[:, None] - np.cross(q0, r) * (gn / f ** 2)[:, None]).T
    return out


def coil_list(info, accuracy="normal"):
    """Integration points (head coordinates), normals and weights of each sensor. The number of points is a
    standard choice (MNE's "normal"); the notebook shows the results with "accurate" as a variant."""
    cs = _create_meg_coils(info["chs"], accuracy, info["dev_head_t"])
    return [(c["rmag"], c["cosmag"], c["w"]) for c in cs]


def normals(rr, tris):
    n = np.zeros_like(rr)
    f = np.cross(rr[tris[:, 1]] - rr[tris[:, 0]], rr[tris[:, 2]] - rr[tris[:, 0]])
    for k in range(3):
        np.add.at(n, tris[:, k], f)
    return n / (np.linalg.norm(n, axis=1, keepdims=True) + 1e-30)


def inner_skull(rr, gap=0.004):
    """Evenly spread points on the cortex's convex hull moved out by 4 mm (standard choice)."""
    c = rr.mean(0)
    h = ConvexHull(rr - c)
    i = np.arange(1500) + 0.5
    ph, th = np.arccos(1 - 2 * i / 1500), np.pi * (1 + 5 ** 0.5) * i
    u = np.c_[np.cos(th) * np.sin(ph), np.sin(th) * np.sin(ph), np.cos(ph)]
    den = u @ h.equations[:, :3].T
    with np.errstate(divide="ignore", invalid="ignore"):
        d = np.where(den > 1e-9, -h.equations[:, 3] / den, np.inf)
    k = d.argmin(1)
    dist = d.min(1)
    n = h.equations[k, :3]
    pts = c + u * dist[:, None] + n * gap
    da = dist ** 2 / np.maximum((u * n).sum(1), 0.2)
    return pts, n, da


def gain(info, rr, nn, accuracy="normal"):
    """Lead field (sensors x vertices x 3) in each vertex's frame: two tangential axes, then the normal."""
    coils = coil_list(info, accuracy)
    pts, n, da = inner_skull(rr)
    cen = sphere_fits(coils, pts, n, da)
    g = np.stack([sarvas(rr, c, o) for c, o in zip(coils, cen)])  # sensors x 3 x vertices
    helper = np.where(np.abs(nn[:, [2]]) < 0.9, [[0, 0, 1.0]], [[1.0, 0, 0]])
    t1 = np.cross(nn, helper)
    t1 /= np.linalg.norm(t1, axis=1, keepdims=True)
    fr = np.stack([t1, np.cross(nn, t1), nn], 1)  # vertices x 3 x 3
    return np.einsum("skv,vjk->svj", g, fr, optimize=True), cen


def inverse(g, cov, info, rank, picks):
    """dSPM kernel, vertices x 3 x sensors. The noise level is that of single trials (not divided by the
    number of averages): Brainstorm's file values, and the scale of Table 3 (values near 0.3)."""
    ty = np.array(info.get_channel_types())[picks]
    c = cov[np.ix_(picks, picks)].copy()
    sc = np.ones(len(picks))
    for t in np.unique(ty):
        k = ty == t
        sc[k] = 1 / np.sqrt(np.mean(np.diag(c)[k]))
    c = c * sc[:, None] * sc[None]
    for t in np.unique(ty):
        k = np.flatnonzero(ty == t)
        c[k, k] += REG * np.mean(np.diag(c)[k])
    # keep the subspace that Maxwell filtering and the artefact removal left
    full = cov[np.ix_(picks, picks)] * sc[:, None] * sc[None]
    w, v = np.linalg.eigh(full)
    v = v[:, ::-1][:, :min(rank, len(picks) - 1)]
    cw, cv = np.linalg.eigh(v.T @ c @ v)
    wh = (cv / np.sqrt(cw)).T @ v.T * sc[None]
    lw = np.einsum("ws,svj->wvj", wh, g[picks], optimize=True)
    d = (lw ** 2).sum((0, 2))
    dw = d ** -DEPTH_EXP
    dw = np.minimum(dw, dw.min() * DEPTH_LIMIT ** 2)
    r = dw[:, None] * np.array([LOOSE, LOOSE, 1.0])[None]
    nv = lw.shape[1]
    L = lw.reshape(len(wh), nv * 3)
    LR = L * r.ravel()[None]
    gram = LR @ L.T
    f = len(wh) / np.trace(gram)
    k = f * LR.T @ np.linalg.inv(f * gram + np.eye(len(wh)) / SNR ** 2)
    k = k.reshape(nv, 3, len(wh))
    nn = np.sqrt((k ** 2).sum((1, 2)))
    return np.einsum("vjw,ws->vjs", k / nn[:, None, None], wh, optimize=True)


def sources(av, anat, tpl, labels, accuracy="normal", adopted_only=False):
    """Parcel time courses and window-mean maps for every reading of O1 to O3.

    Output "tc": sensors (all, magnetometers) x reading x deviant (pitch, duration) x parcel x time;
    "map": the same without time, per vertex, averaged over the deviant's window. With `adopted_only` the
    value of a vertex is the magnitude of the difference alone.
    """
    rr = anat["rr"]
    nn = normals(rr, np.concatenate(tpl["tris"]))
    g, cen = gain(av["info"], rr, nn, accuracy)
    n_lh = tpl["n_lh"]
    hemi = np.array(["L"] * n_lh + ["R"] * (len(rr) - n_lh), object)
    masks = np.stack([(hemi == h) & (tpl["labels"] == p) for h, p in labels]).astype(np.float64)
    masks /= masks.sum(1, keepdims=True)
    sets = {"all 306": np.arange(len(av["info"]["ch_names"])), "magnetometers": mne.pick_types(av["info"], meg="mag")}
    w = np.stack([(TIMES >= WINDOWS[d][0] - 1e-9) & (TIMES <= WINDOWS[d][1] + 1e-9) for d in ("pitch", "duration")])
    nb = 1 if adopted_only else 3
    tc = np.zeros((2, nb, 2, len(labels), len(TIMES)), np.float32)
    mp = np.zeros((2, nb, 2, len(rr)), np.float32)
    flip = np.zeros((len(labels), len(rr)))
    for j, m in enumerate(masks):  # Brainstorm flips opposed normals before averaging signed values
        k = m > 0
        u = np.linalg.svd(nn[k], full_matrices=False)[2][0]
        flip[j, k] = m[k] * np.sign(nn[k] @ u)
    for a, picks in enumerate(sets.values()):
        ker = inverse(g, av["cov"], av["info"], av["rank"], picks)
        if adopted_only:
            for d in (0, 1):
                diff = np.einsum("vjs,st->vjt", ker, (av["evoked"][d + 1] - av["evoked"][0])[picks], optimize=True)
                v = np.sqrt((diff ** 2).sum(1))
                tc[a, 0, d], mp[a, 0, d] = masks @ v, v[:, w[d]].mean(1)
            continue
        s = [np.einsum("vjs,st->vjt", ker, av["evoked"][c][picks], optimize=True) for c in range(3)]
        mag = [np.sqrt((q ** 2).sum(1)) for q in s]
        for d in (0, 1):
            diff = s[d + 1] - s[0]
            vals = (np.sqrt((diff ** 2).sum(1)), mag[d + 1] - mag[0], diff[:, 2])
            for b, v in enumerate(vals):
                tc[a, b, d] = (flip if b == 2 else masks) @ v
                mp[a, b, d] = v[:, w[d]].mean(1)
    return {"tc": tc, "map": mp, "centers": cen}
