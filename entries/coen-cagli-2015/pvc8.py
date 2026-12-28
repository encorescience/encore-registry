"""Loading and measures for CRCNS pvc-8 (Kohn & Coen-Cagli 2015), used to test
Coen-Cagli, Kohn & Schwartz (2015), "Flexible gating of contextual influences
in natural vision", Nature Neuroscience 18, 1648-1655 (doi:10.1038/nn.4128).

Where each parameter comes from is said beside it:
  [claim]   the claim's criterion in claims/coen-cagli-2015.yaml
  [paper]   a passage of the paper (section named), taken under author step 1.6
  [data]    the data set's description or its script main_LoadAndParse.m
  [assumed] an assumption, with the reason
  [standard] a standard choice for a detail that cannot change a result

Data set: crcns:pvc-8/unversioned (doi:10.6080/K0SB43P8). The files are streamed from the
public S3 bucket into memory (no disk copy).
"""
import io
import zlib

import fsspec
import numpy as np
import scipy.io as sio

BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-8/live/"
SESSIONS = list(range(1, 11))
# [data] "session 01 from animal 1; 02-07 from animal 2; session 08-10 from animal 3"
ANIMAL = {1: 1, 2: 2, 3: 2, 4: 2, 5: 2, 6: 2, 7: 2, 8: 3, 9: 3, 10: 3}
N_NAT = 540            # [data] first 540 images natural, alternating small, large
PX_PER_DEG = 50 / 1.04  # [paper] Visual stimuli: "50 pixels (1.04 degrees)"
# [paper] Characterization of neuronal responses: "a window 50 to 150 ms following
# stimulus onset"; spontaneous: "the last 50 ms of the blank screen following each image".
RESP_WIN = (50, 150)
SPONT_MS = 50


def url(name):
    return BASE + name


def read_mat(session):
    """Stream one session's .mat file into memory; return it loaded, with its MD5 and CRC-32."""
    import hashlib
    with fsspec.open(url(f"data/{session:02d}.mat"), block_size=2**22) as f:
        buf = f.read()
    return sio.loadmat(io.BytesIO(buf)), hashlib.md5(buf).hexdigest(), zlib.crc32(buf)


def checksums():
    """The data set's checksums.md5 as {path: md5}."""
    with fsspec.open(url("checksums.md5"), "rt") as f:
        return {ln.split()[1]: ln.split()[0] for ln in f if ln.strip()}


def zip_listing():
    """Members of pvc-8/kohn_data.zip with size and CRC-32, read in place over range requests."""
    import zipfile
    with fsspec.open(BASE.replace("live/", "kohn_data.zip"), block_size=2**20) as f:
        return {i.filename: (i.file_size, i.CRC) for i in zipfile.ZipFile(f).infolist()}


def load_session(session, keep_images=False, psth_bin=10):
    """Reduce one session to what the analyses use.

    Returns a dict with, for every channel of the file:
      resp   [neuron, stim, trial] spike counts 50-150 ms after onset
      spont  [neuron, stim, trial] spike counts in the last 50 ms of the blank
      psth   [neuron, stim, bin] trial-summed counts in `psth_bin` ms bins from onset
             to the end of the blank (for the clock check)
      indcent, rf_spatial, rf_tuning, p_homog as in the file
      images (uint8, [stim, 320, 320]) when keep_images
    """
    m, md5, crc = read_mat(session)
    rt = m["resp_train"]
    bl = m["resp_train_blk"]
    T = rt.shape[-1]
    full = np.concatenate([rt, bl], axis=-1)
    del rt, bl
    a, b = RESP_WIN
    resp = full[..., a:b].sum(-1, dtype=np.int16)
    spont = full[..., -SPONT_MS:].sum(-1, dtype=np.int16)
    nb = full.shape[-1] // psth_bin
    psth = full[..., : nb * psth_bin].sum(2, dtype=np.int32).reshape(
        full.shape[0], full.shape[1], nb, psth_bin).sum(-1)
    out = dict(session=session, animal=ANIMAL[session], md5=md5, crc32=crc, T_stim=T, T_blank=full.shape[-1] - T,
               resp=resp, spont=spont, psth=psth,
               indcent=m["INDCENT"].ravel().astype(bool),
               rf_spatial=m["RF_SPATIAL"], rf_tuning=m["RF_TUNING"], p_homog=m["P_HOMOG"])
    imgs = np.stack(list(m["images"][0])).astype(np.uint8)
    out["image_hash"] = [zlib.crc32(x.tobytes()) for x in imgs]
    if keep_images:
        out["images"] = imgs
    del full, m
    return out


# ---- grating sets -----------------------------------------------------------
# [data] main_LoadAndParse.m: after the 540 natural images come 128 gratings for spatial
# frequency tuning [4 phases, 4 orientations, 8 s.f.], 64 for orientation tuning
# [4 phases, 16 orientations] and 224 for size tuning [4 phases, 2 categories
# (1 = circular patch, 2 = annulus), 7 sizes, 4 orientations], in MATLAB (column-major)
# order. The notebook shows (cell finding-size-order) that in sessions 01-07 the size set
# is stored as [2 categories, 7 sizes, 4 phases, 4 orientations] instead, by matching its
# images pixel for pixel with those of sessions 08-10.
SF_IDX = N_NAT + np.arange(128).reshape((4, 4, 8), order="F")
ORI_IDX = N_NAT + 128 + np.arange(64).reshape((4, 16), order="F")


def size_idx(session):
    """Stimulus indices of the size set as [phase, category, size, orientation]."""
    base = N_NAT + 192
    if ANIMAL[session] == 3:
        return base + np.arange(224).reshape((4, 2, 7, 4), order="F")
    k = np.arange(224).reshape((2, 7, 4, 4), order="F")  # [cat, size, phase, ori]
    return base + k.transpose(2, 0, 1, 3)


# [data] main_LoadAndParse.m: xsf = 2.^[-2:.7:3.5] cycles/deg; orientation
# xori = 90:-11.25:-78.75 deg; sizes round(2.^[-1.56:.7:2.64]*48) pixels.
SF_CPD = 2.0 ** np.arange(-2, 3.5 + 1e-9, 0.7)
ORI16_DEG = np.arange(90, -78.75 - 1e-9, -11.25)
SIZE_PX = np.round(2.0 ** np.arange(-1.56, 2.64 + 1e-9, 0.7) * 48)


# ---- responses and the response criterion ---------------------------------------
def rates(d, neurons):
    """Firing rates (spikes/s): response [n, stim, trial] and spontaneous [n, stim, trial]."""
    R = d["resp"][neurons].astype(float) / ((RESP_WIN[1] - RESP_WIN[0]) / 1000)
    S = d["spont"][neurons].astype(float) / (SPONT_MS / 1000)
    return R, S


def responsive(R, S, sd="spont", spont="pooled"):
    """Images whose small version drives the neuron [n, 270] (bool).

    [paper] Characterization: "only those images with R small at least 1 standard
    deviation above the spontaneous rate". [claim] fig1-mean-mr: the SD is (a) that of
    the spontaneous rate across trials (sd="spont") or (b) that of the small-image
    response across trials (sd="resp"). The spontaneous rate is pooled over every blank of
    the session (spont="pooled"; one rate per neuron, as the dashed line of Fig. 1a), or
    taken after that image's own presentations (spont="image"), the header's open question.
    """
    Rs = R[:, 0:N_NAT:2]
    m = Rs.mean(-1)
    if spont == "pooled":
        mu = S.mean((1, 2))[:, None]
        s_sd = S.std((1, 2), ddof=1)[:, None]
    else:
        Si = S[:, 0:N_NAT:2]
        mu = Si.mean(-1)
        s_sd = Si.std(-1, ddof=1)
    thr = mu + (s_sd if sd == "spont" else Rs.std(-1, ddof=1))
    return m >= thr


def mr_matrix(R, zero="drop"):
    """MR = R_large / R_small per neuron and natural image [n, 270].

    [claim] fig1-mean-mr: R_large of 0 is (e) dropped (NaN) or (f) set to one spike in
    20 trials (0.5 spikes/s at the 100 ms window: 1 / 20 / 0.1 s).
    """
    Rs = R[:, 0:N_NAT:2].mean(-1)
    Rl = R[:, 1:N_NAT:2].mean(-1)
    if zero == "drop":
        Rl = np.where(Rl > 0, Rl, np.nan)
    else:
        Rl = np.where(Rl > 0, Rl, 1.0 / R.shape[-1] / ((RESP_WIN[1] - RESP_WIN[0]) / 1000))
    with np.errstate(divide="ignore", invalid="ignore"):
        return Rl / Rs


# ---- statistics ---------------------------------------------------------------
# [paper] Statistical analysis: geometric means, tests on logarithms; 68% bootstrap
# intervals with 10,000 resamples; bootstrap t-tests with 25,000 resamples, paired and
# one-sided except Figs 6b and 7e (unpaired, two-sided); the null distributions built as
# the passage describes.
def gmean(x):
    x = np.asarray(x, float)
    x = x[np.isfinite(x) & (x > 0)]
    return float(np.exp(np.log(x).mean())) if len(x) else np.nan


def boot_ci_gmean(x, rng, n=10000, level=0.68):
    lx = np.log(np.asarray(x, float))
    lx = lx[np.isfinite(lx)]
    idx = rng.integers(0, len(lx), size=(n, len(lx)))
    mb = np.exp(lx[idx].mean(1))
    q = (1 - level) / 2
    return float(np.quantile(mb, q)), float(np.quantile(mb, 1 - q))


def _t(x):
    return x.mean(-1) / (x.std(-1, ddof=1) / np.sqrt(x.shape[-1]))


def boot_paired_t(diff, rng, n=25000, alternative="less", chunk=5000):
    """Bootstrap paired t-test of mean(diff) against 0 (Methods, Statistical analysis).

    alternative "less": H1 mean < 0; "greater": H1 mean > 0; "two-sided".
    """
    d = np.asarray(diff, float)
    d = d[np.isfinite(d)]
    t0 = _t(d)
    c = d - d.mean()
    ts = []
    for k in range(0, n, chunk):
        m = min(chunk, n - k)
        ts.append(_t(c[rng.integers(0, len(c), size=(m, len(c)))]))
    ts = np.concatenate(ts)
    if alternative == "less":
        p = np.mean(ts <= t0)
    elif alternative == "greater":
        p = np.mean(ts >= t0)
    else:
        p = np.mean(np.abs(ts) >= abs(t0))
    return float(t0), float(p)


def _welch(a, b):
    return (a.mean(-1) - b.mean(-1)) / np.sqrt(a.var(-1, ddof=1) / a.shape[-1] + b.var(-1, ddof=1) / b.shape[-1])


def boot_unpaired_t(a, b, rng, n=25000, chunk=5000):
    """Bootstrap unpaired two-sided t-test (Methods, Statistical analysis): each sample is
    centred on its own mean, the two are pooled, and two surrogates are drawn from the pool."""
    a = np.asarray(a, float); b = np.asarray(b, float)
    t0 = _welch(a, b)
    pool = np.concatenate([a - a.mean(), b - b.mean()])
    ts = []
    for k in range(0, n, chunk):
        m = min(chunk, n - k)
        sa = pool[rng.integers(0, len(pool), size=(m, len(a)))]
        sb = pool[rng.integers(0, len(pool), size=(m, len(b)))]
        ts.append(_welch(sa, sb))
    ts = np.concatenate(ts)
    return float(t0), float(np.mean(np.abs(ts) >= abs(t0)))


def seed(paper_key, claim_id, k=0):
    """[protocol] Seed of a claim's generator: zlib.crc32(b"<paper>/<claim>") (+k)."""
    return zlib.crc32(f"{paper_key}/{claim_id}".encode()) + k


# ---- steerable pyramid filters ---------------------------------------------------
# [data] RF_TUNING holds, per centred neuron, the pyramid parameters of the filters the
# paper's fit chose: (scale, orientation bandwidth, transition width, preferred orientation);
# "orientation bandwidth" 1, 2, 3 = pyramids with 4, 8, 16 orientations; "transition width"
# 1-4 = {0.5, 1, 2, 3} as the last input to buildSCFpyramid. pyrtools' SteerablePyramidFreq
# (is_complex=True) is the Python port of buildSCFpyramid.
# [assumed] "scale" s is the pyramid level counted from 1 at the finest band, as MATLAB's
# spyrBand indexes it (pyrtools level s - 1). With transition width 1-2 this gives peak
# frequencies near 1/8-1/11, 1/16-1/23 and 1/32-1/46 cycles/pixel for s = 2, 3, 4, the
# nearest to the paper's 1/12, 1/24 and 1/48 (Methods, Model fitting) of the readings
# s - 1 and s; the notebook prints the peak frequencies.
# [assumed] preferred orientation k = 1..4 is the pyramid band (k - 1) * (order + 1) / 4,
# i.e. 0, 45, 90, 135 deg in pyramid order (Methods: "preferred orientations of 0, 45, 90,
# or 135 degrees"); the notebook checks this mapping against the mirrored one by how well
# each predicts the small-image responses.
TWIDTH = {1: 0.5, 2: 1.0, 3: 2.0, 4: 3.0}
ORDER = {1: 3, 2: 7, 3: 15}
HEIGHT = 5
# [claim] fig2-standard-model: surround centres at 0.75 filter diameters from the RF
# centre, 0.5 and 0.9 as variants. [standard] filter diameter = twice the radius that
# holds 90% of the filter's energy (a definition the paper does not give).
SURR_DIST = (0.5, 0.75, 0.9)
N_SURR = 8


def _pyr(img, order, tw):
    import pyrtools as pt
    return pt.pyramids.SteerablePyramidFreq(img, height=HEIGHT, order=order, twidth=tw,
                                            is_complex=True).pyr_coeffs


def filter_geometry(order, tw, size=320):
    """Peak frequency (cycles/pixel) and diameter (pixels) of band 0 at each level."""
    x = np.zeros((size, size)); x[size // 2, size // 2] = 1.0
    c = _pyr(x, order, tw)
    out = {}
    for lev in range(HEIGHT):
        b = c[(lev, 0)]
        n = b.shape[0]
        F = np.abs(np.fft.fftshift(np.fft.fft2(np.real(b))))
        ky, kx = np.unravel_index(F.argmax(), F.shape)
        f = np.hypot(ky - n // 2, kx - n // 2) / n / 2 ** lev
        e = np.abs(b) ** 2
        yy, xx = np.mgrid[:n, :n]
        r = np.hypot(yy - n / 2, xx - n / 2).ravel() * 2 ** lev
        o = np.argsort(r)
        cum = np.cumsum(e.ravel()[o]) / e.sum()
        out[lev] = dict(freq=float(f), diam=float(2 * r[o][np.searchsorted(cum, 0.9)]))
    return out


def filter_outputs(images, configs, levels=range(HEIGHT)):
    """Complex quadrature outputs at the image centre and at the surround positions.

    images: [n, 320, 320] uint8; configs: iterable of (bandwidth code, transition code).
    Returns {(bw, tw, lev): dict(center=[n, nb] complex over all nb bands,
                                 surround=[n, len(SURR_DIST), 8, nb] complex)}.
    Surround positions are on a clock face (Methods, Standard normalization model), read
    by bilinear interpolation of the level's coefficient map ([standard]).
    """
    from scipy.ndimage import map_coordinates
    out = {}
    for bw, tw in configs:
        order = ORDER[bw]
        geo = filter_geometry(order, TWIDTH[tw])
        nb = order + 1
        res = {lev: (np.zeros((len(images), nb), complex),
                     np.zeros((len(images), len(SURR_DIST), N_SURR, nb), complex)) for lev in levels}
        ang = np.arange(N_SURR) * 2 * np.pi / N_SURR
        for i, im in enumerate(images):
            c = _pyr(im.astype(float) - 116.0, order, TWIDTH[tw])
            for lev in levels:
                s = 2 ** lev
                ctr = 160 / s
                ys = np.array([[ctr + dd * geo[lev]["diam"] * np.sin(a) / s for a in ang] for dd in SURR_DIST])
                xs = np.array([[ctr + dd * geo[lev]["diam"] * np.cos(a) / s for a in ang] for dd in SURR_DIST])
                for b in range(nb):
                    m = c[(lev, b)]
                    res[lev][0][i, b] = m[int(ctr), int(ctr)]
                    re = map_coordinates(m.real, [ys.ravel(), xs.ravel()], order=1)
                    imv = map_coordinates(m.imag, [ys.ravel(), xs.ravel()], order=1)
                    res[lev][1][i, :, :, b] = (re + 1j * imv).reshape(len(SURR_DIST), N_SURR)
        for lev in levels:
            out[(bw, tw, lev)] = dict(center=res[lev][0], surround=res[lev][1], geo=geo[lev])
    return out


def neuron_energies(fo, tuning, animal, mirror=False, level_offset=1, dist=1):
    """E_RF, E_k, E_s and the surround drive for the 270 small and 270 large images.

    fo: filter_outputs over [the 540 natural images of sessions 01-07, then the 270 large
    images of sessions 08-10 (125 px window)]. tuning: the neuron's RF_TUNING row.
    [paper] Standard normalization model: E_RF is the quadrature energy (square root of the
    sum of squares of the pair) of the RF filter; E_k pools four pairs at 0, 45, 90, 135 deg
    at the RF; E_s pools 8 pairs on a clock face, all at the orientation that dominates the
    image inside the RF. [paper] Supplementary Fig. 1 text: pools are L2 norms ("square
    root of the sum of squared filter outputs"). [claim] fig2-standard-model: the dominant
    orientation is the one of the four with the largest quadrature energy at the RF. [paper]
    Fig. 3 legend: surround drive is the root mean square of the surround filter outputs.
    """
    s, bw, tw, o = (int(v) for v in tuning)
    lev = s - level_offset
    f = fo[(bw, tw, lev)]
    nb = ORDER[bw] + 1
    b4 = np.arange(4) * nb // 4
    k = (o - 1) if not mirror else (-(o - 1)) % 4
    rows_small = np.arange(0, N_NAT, 2)
    rows_large = np.arange(1, N_NAT, 2) if animal != 3 else N_NAT + np.arange(270)
    out = {}
    for name, rows in (("small", rows_small), ("large", rows_large)):
        c = np.abs(f["center"][rows][:, b4])          # [img, 4]
        dom = c.argmax(1)
        sur = np.abs(f["surround"][rows, dist][:, :, b4])  # [img, 8, 4]
        sur_dom = sur[np.arange(len(rows)), :, dom]        # [img, 8]
        out[name] = dict(E_rf=c[:, k], E_k=np.sqrt((c ** 2).sum(1)),
                         E_s=np.sqrt((sur_dom ** 2).sum(1)),
                         drive=np.sqrt((sur_dom ** 2).mean(1)), dom=dom)
    return out


# ---- normalization models ----------------------------------------------------------
# [paper] Standard normalization model, eq. (1): R = alpha (E_RF / (sigma + beta E_k +
# gamma E_s))^n. Flexible model: E_s multiplied by a gate, 1 when the image's probability
# of homogeneity exceeds 0.5 and 0 otherwise. [paper] Model fitting: maximum likelihood with
# Gaussian spike-count variability whose variance scales with the mean, which "amounts to
# minimizing the sum of squared errors between the predicted and measured responses,
# weighted by the inverse variances"; the variances are taken from the measured mean
# counts, so the scale factor of the variance cancels from the fit. [standard] a mean
# count of 0 is given the variance of one spike in 20 trials (FLOOR), and parameters are
# fitted in log space from a fixed grid of starts.
FLOOR = 1.0 / 20
# [standard] bounds on the log parameters (alpha, sigma, beta, gamma, n), with the energies
# scaled to the neuron's median E_RF: sigma 0.01-100, beta and gamma 1e-4 to 1e4, n 0.05-6.
# Without a floor on sigma, a fit with sigma = beta = 0 predicts unbounded responses when
# the gate removes the surround term (one neuron gave a prediction quality of -7e13).
LB = np.log([1e-8, 1e-2, 1e-4, 1e-4, 0.05])
UB = np.log([1e8, 1e2, 1e4, 1e4, 6.0])


def _predict(p, X, kind):
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        a, s, b, g, n = (np.exp(np.clip(v, -50, 50)) for v in p)
        Erf, Ek, Es, gate = X
        if kind == "center":
            mu = a * Erf ** n
        else:
            if kind == "nosurround":
                g = 0.0
            mu = a * (Erf / (s + b * Ek + g * gate * Es)) ** n
    return np.nan_to_num(mu, nan=1e6, posinf=1e6)


def _fit(X, m, kind, starts):
    from scipy.optimize import least_squares
    w = 1.0 / np.sqrt(np.maximum(m, FLOOR) / 20)
    best = None
    for p0 in starts:
        r = least_squares(lambda p: (m - _predict(p, X, kind)) * w, np.clip(p0, LB, UB),
                          bounds=(LB, UB), method="trf", x_scale=1.0, max_nfev=400)
        if best is None or r.cost < best.cost:
            best = r
    return best.x, best.cost


def _starts(m):
    lm = np.log(max(m.mean(), 1e-2))
    return [np.array([lm, 0.0, 0.0, g, n]) for g in (-2.0, 0.0) for n in (0.0, 0.7)]


def surround_variants(fo, tuning, animal, rows, dist=1):
    """E_s for the surround variants (1)-(4) of Supplementary Fig. 1 [paper, Supplementary
    Fig. 1 text]: (1) RF orientation and spatial frequency, fixed across images; (2) RF
    orientation, 3 spatial frequencies; (3) RF spatial frequency, 4 orientations; (4) 4
    orientations and 3 spatial frequencies; each an L2 pool over 8 positions.
    [assumed] the 3 spatial frequencies are the RF's pyramid level and its two neighbours,
    each read at 0.75 of its own filter diameter.
    """
    s, bw, tw, o = (int(v) for v in tuning)
    lev = s - 1
    nb = ORDER[bw] + 1
    b4 = np.arange(4) * nb // 4
    k = o - 1
    out = {}
    def pool(levs, bands):
        acc = 0.0
        for L in levs:
            sur = np.abs(fo[(bw, tw, L)]["surround"][rows, dist][:, :, b4[bands]])
            acc = acc + (sur ** 2).sum((1, 2))
        return np.sqrt(acc)
    levs3 = [L for L in (lev - 1, lev, lev + 1) if 0 <= L < HEIGHT]
    out["v1"] = pool([lev], [k])
    out["v2"] = pool(levs3, [k])
    out["v3"] = pool([lev], [0, 1, 2, 3])
    out["v4"] = pool(levs3, [0, 1, 2, 3])
    return out


def cross_validate(models, m, pid, large, warm=True):
    """Leave-one-pair-out cross-validation (Methods, Model comparison).

    models: {name: (model kind, X)} with X = (E_RF, E_k, E_s, gate) over the stacked small
    and large responses. For every held-out pair the parameters are refit on the other
    pairs (filters fixed, as in the paper), and the held-out responses are scored by the
    normalized log-likelihood ratio (L - L_null) / (L_oracle - L_null), with L_null from the
    training-set mean (see prediction_quality). Returns, per model, the squared-error terms
    over held-out pairs [pair, (small, large)] in units of the factor-1 variance, the full
    fit's parameters and its cost (half the weighted sum of squares).
    warm=True (used for every model) starts each refit from the full fit, which saw the
    held-out pair: a local optimiser could then stay near parameters that fit it. warm=False
    starts each refit from the fixed grid of starts computed on the training pairs alone
    (_starts(m[tr])), with no information from the held-out pair; it costs several times
    more, so the notebook runs it on a random sample of neurons (check_warm_start) to show
    the size of the leakage.
    """
    npair = pid.max() + 1
    var1 = np.maximum(m, FLOOR) / 20       # variance of the trial mean with factor 1
    out = {}
    for name, (kind, X) in models.items():
        p_full, cost = _fit(X, m, kind, _starts(m))
        se_m = np.zeros((npair, 2)); se_n = np.zeros((npair, 2))
        blowup = 0
        for j in range(npair):
            tr = pid != j
            te = ~tr
            p, _ = _fit(tuple(x[tr] for x in X), m[tr], kind, [p_full] if warm else _starts(m[tr]))
            mu = _predict(p, tuple(x[te] for x in X), kind)
            blowup += int((mu > 10 * m.max()).any())
            order = np.argsort(large[te])  # small first, then large
            se_m[j] = ((m[te] - mu) ** 2 / var1[te])[order]
            se_n[j] = ((m[te] - m[tr].mean()) ** 2 / var1[te])[order]
        # a held-out prediction above 10 times the neuron's largest mean count marks the
        # model's cross-validation as failed ([standard]; reported, and left out of means)
        out[name] = dict(se_model=se_m, se_null=se_n, params=np.exp(p_full), cost=cost,
                         failed=blowup > 0,
                         pred_full=_predict(p_full, X, kind))
    return out


def prediction_quality(cv, name, fano=1.0, oracle="plain", score="large", average="pairs"):
    """Prediction quality from cross_validate output under one reading.

    Log-likelihood terms are -se / (2 * fano); the oracle has se 0 ("plain") or the
    expected sampling error of the mean, 1 per response in units of its variance
    ("sampling"). average "pairs": mean over held-out pairs of the per-pair ratio (the
    claim's reading); "pooled": ratio of the summed terms (a variant).
    """
    cols = [1] if score == "large" else [0, 1]
    sm = cv[name]["se_model"][:, cols].sum(1)
    sn = cv[name]["se_null"][:, cols].sum(1)
    Lm, Ln = -sm / (2 * fano), -sn / (2 * fano)
    Lo = np.zeros_like(Lm) if oracle == "plain" else -0.5 * len(cols) * np.ones_like(Lm)
    if average == "pairs":
        with np.errstate(divide="ignore", invalid="ignore"):
            q = (Lm - Ln) / (Lo - Ln)
        return float(np.nanmean(q[np.isfinite(q)]))
    return float((Lm.sum() - Ln.sum()) / (Lo.sum() - Ln.sum()))


def image_rows(animal):
    """Rows of the filter_outputs image stack for the 270 small and 270 large images."""
    small = np.arange(0, N_NAT, 2)
    large = np.arange(1, N_NAT, 2) if animal != 3 else N_NAT + np.arange(270)
    return small, large


_FO = None  # filter outputs, set by run_models and inherited by forked workers


def fit_neuron(job):
    """Fit and cross-validate every model of one neuron.

    job: dict(tuning, animal, ms, ml (mean counts per trial for the 270 small and large
    images), ps, pl (probabilities of homogeneity), pairs (image indices used), gates_random
    (one (shuffled, Bernoulli) pair of random gates over the stacked responses per seed:
    the claim's seed and the seed plus 1000 to 4000), variants (bool: also run the
    surround variants and distances of Supplementary Fig. 1 and the claim's distance
    variants)).
    Models: standard, flexible (gate P > 0.5 [paper, Flexible normalization model]),
    nosurround (gamma = 0) and center (numerator only) [claim sel-126-modulated,
    supp-fig1-center-model], random gates [claim supp-fig3-random-gating], the probability
    itself as gate [claim supp-fig2a-probabilities-bimodal].
    """
    fo = _FO
    pairs = job["pairs"]
    small, large_rows = image_rows(job["animal"])
    out = {}
    for di, dname in ((1, ""), (0, "_d0.5"), (2, "_d0.9")):
        if dname and not job["variants"]:
            continue
        e = neuron_energies(fo, job["tuning"], job["animal"], dist=di)
        Erf = np.concatenate([e["small"]["E_rf"][pairs], e["large"]["E_rf"][pairs]])
        sc = np.median(Erf) if np.median(Erf) > 0 else 1.0  # [standard] scale, absorbed by sigma
        Ek = np.concatenate([e["small"]["E_k"][pairs], e["large"]["E_k"][pairs]]) / sc
        Es = np.concatenate([e["small"]["E_s"][pairs], e["large"]["E_s"][pairs]]) / sc
        Erf = Erf / sc
        P = np.concatenate([job["ps"][pairs], job["pl"][pairs]])
        m = np.concatenate([job["ms"][pairs], job["ml"][pairs]])
        pid = np.concatenate([np.arange(len(pairs))] * 2)
        lg = np.concatenate([np.zeros(len(pairs), bool), np.ones(len(pairs), bool)])
        one = np.ones_like(P)
        flex = (P > 0.5).astype(float)
        models = {"standard" + dname: ("standard", (Erf, Ek, Es, one)),
                  "flexible" + dname: ("standard", (Erf, Ek, Es, flex))}
        if not dname and not job.get("check_only"):
            models.update({
                "nosurround": ("nosurround", (Erf, Ek, Es, one)),
                "center": ("center", (Erf, Ek, Es, one)),
                "prob": ("standard", (Erf, Ek, Es, P)),
            })
            for k, (gs, gb) in enumerate(job["gates_random"]):
                models[f"random_shuffle_s{k}"] = ("standard", (Erf, Ek, Es, gs))
                models[f"random_bern_s{k}"] = ("standard", (Erf, Ek, Es, gb))
            if job["variants"]:
                rows = np.concatenate([small[pairs], large_rows[pairs]])
                sv = surround_variants(fo, job["tuning"], job["animal"], rows, dist=di)
                for v, Ev in sv.items():
                    models["standard_" + v] = ("standard", (Erf, Ek, Ev / sc, one))
                    models["flexible_" + v] = ("standard", (Erf, Ek, Ev / sc, flex))
        out.update(cross_validate(models, m, pid, lg))
        if job.get("check_only"):
            # standard and flexible model with refits from the fixed grid (no leakage)
            cold = cross_validate({k: models[k] for k in ("standard", "flexible")}, m, pid, lg, warm=False)
            return {"standard": out["standard"], "flexible": out["flexible"],
                    "standard_grid": cold["standard"], "flexible_grid": cold["flexible"]}
        if not dname:
            out["_m"] = m
            out["_drive_large"] = e["large"]["drive"]
    return out


def run_models(fo, jobs, processes=3):
    """Run fit_neuron over jobs in forked worker processes (each limited to one BLAS thread)."""
    import multiprocessing as mp
    global _FO
    _FO = fo
    ctx = mp.get_context("fork")
    with ctx.Pool(processes) as pool:
        return pool.map(fit_neuron, jobs, chunksize=1)


def grating_sets(Rm, session):
    """Mean responses [n, 956] to the three grating sets of a session, in the canonical layout:
    sf [n, phase, ori(4), sf(8)], ori [n, phase, ori(16)], size [n, phase, cat(2), size(7), ori(4)]."""
    return dict(sf=Rm[:, SF_IDX], ori=Rm[:, ORI_IDX], size=Rm[:, size_idx(session)])


def grating_mr(G, reading="a", phase="mean"):
    """MR for the preferred grating [claim fig1b-grating-correlation].

    The preferred orientation and spatial frequency are those of the largest phase-averaged
    response in the spatial-frequency set (1 deg gratings; as main_LoadAndParse.m finds them).
    reading "a": small = that 1 deg grating, large = the 6.25 deg size-set grating at the
    preferred orientation (1 cyc/deg); "b43" / "b71": small = the size-set grating of 43 px
    (0.89 deg) or 71 px (1.48 deg), large = the 6.25 deg one, both at the preferred orientation.
    phase "mean": responses averaged over the 4 phases; "best": the phase with the largest
    small-grating response. Returns (MR, small response, large response).
    """
    n = G["sf"].shape[0]
    sfm = G["sf"].mean(1).reshape(n, -1)
    k = sfm.argmax(1)
    o, f = np.unravel_index(k, (4, 8))
    ii = np.arange(n)
    if reading == "a":
        small = G["sf"][ii, :, o, f]          # [n, phase]
    else:
        small = G["size"][ii, :, 0, 2 if reading == "b43" else 3, o]
    large = G["size"][ii, :, 0, 6, o]
    if phase == "mean":
        s, l = small.mean(1), large.mean(1)
    else:
        p = small.argmax(1)
        s, l = small[ii, p], large[ii, p]
    with np.errstate(divide="ignore", invalid="ignore"):
        return l / s, s, l


def f1_f0(G):
    """F1/F0 over the 4 phases of the sf-set grating with the largest phase-averaged response
    [paper, Supplementary Fig. 6 legend]. The phases are in 90 deg steps (the notebook shows
    it), so the first harmonic is |sum_k r_k exp(-i pi k / 2)| / 2 and F0 the mean."""
    n = G["sf"].shape[0]
    sfm = G["sf"].mean(1).reshape(n, -1)
    o, f = np.unravel_index(sfm.argmax(1), (4, 8))
    r = G["sf"][np.arange(n), :, o, f]
    f1 = np.abs((r * np.exp(-1j * np.pi * np.arange(4) / 2)).sum(1)) / 2
    with np.errstate(divide="ignore", invalid="ignore"):
        return f1 / r.mean(1)
