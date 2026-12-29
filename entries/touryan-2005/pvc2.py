"""Loading and measures for CRCNS pvc-2 (unversioned), written for Touryan, Felsen and Dan (2005).

Paper: doi:10.1016/j.neuron.2005.01.029. "M1" to "M5" and "O1" to "O10" are the method items and the open
details listed at the top of claims/touryan-2005.yaml, which cite the paper. Each function says where its
parameters come from: the claims file, a passage of the paper, an assumption, or a standard choice.
"""
import io
import itertools
import re
import zipfile
import zlib
from datetime import datetime

import fsspec
import numpy as np
from scipy import io as sio
from scipy import stats
from scipy.linalg.blas import ssyrk
from scipy.ndimage import map_coordinates
from scipy.optimize import least_squares

DATASET_ID = "pvc-2"
DATASET_VERSION = "unversioned"
BASE = "https://crcnsarchive.s3-us-west-2.amazonaws.com/pvc-2/"
ROOT = "crcns-pvc2/2D_noise_natural/"

N_PIX = 144            # 12 x 12 pixels (Natural Image Ensemble)
N_FRAMES = 24000       # images per ensemble (Natural Image Ensemble)
MONITOR_FRAMES = 5     # monitor frames per image (Random Stimulus Ensemble, last paragraph); in every log too
REVISED = datetime(2004, 11, 23)  # the paper's "Revised" date (page 790)


def seed(claim, offset=0):
    """The claim's seed, as docs/protocol.md gives it."""
    return zlib.crc32(f"touryan-2005/{claim}".encode()) + offset


# --- loading ---------------------------------------------------------------------------------------------

def open_zip(name="crcns-pvc2.zip"):
    """The zip opened in place over range requests."""
    return zipfile.ZipFile(fsspec.open(BASE + name, block_size=2**20).open())


def parse_log(raw):
    """A .log file's fields. Names and values are separated by null characters (data description),
    in two files by spaces."""
    out = {}
    for line in raw.decode("latin1").splitlines():
        m = re.match(r"([^\0]+?)(?:\0+| {3,})(.*)", line)
        if m:
            out[m[1].strip()] = m[2].replace("\0", " ").strip()
    return out


def parse_spikes(raw):
    """Spike times in seconds. 828-byte header, then int32 in 0.1 ms units (fget_spk.m; data description)."""
    assert raw[:7] == b"DAN_SPK"
    return np.frombuffer(raw[828:], "<i4") / 1e4


def load_runs(z):
    """Every 2D run: folder (the cell), file, stimulus named in the log, spike times, image duration."""
    runs = []
    for name in z.namelist():
        if not (name.startswith(ROOT + "Spike_and_Log_Files/") and name.endswith(".sa0")):
            continue
        log = parse_log(z.read(name[:-4] + ".log"))
        movie = log["MovieList"].split()[1].replace(".mv", "").replace("_25hz", "")
        # Image duration from the remote refresh rate: tori.m in the data set's MATLAB files uses it "because
        # spk has been corrected by remote rr".
        runs.append(dict(cell=name.split("/")[3], file=name.split("/")[-1], movie=movie,
                         spikes=parse_spikes(z.read(name)), log=log,
                         image_s=int(log["FrameRateFactor"]) / float(log["RemoteRefreshRate"]),
                         time=datetime.strptime(log["FileTime"], "%m/%d/%Y %H:%M:%S")))
    return runs


def load_movie(z, movie):
    """A stimulus as uint8, images by pixels (y varies slowest within an image: pixel = 12 * y + x)."""
    m = sio.loadmat(io.BytesIO(z.read(f"{ROOT}Stimulus_Files/{movie}_25hz.mat")))
    return m["mov"].transpose(2, 0, 1).reshape(N_FRAMES, N_PIX), str(m["other_notes"][0])


def to_contrast(mov):
    """Images as in the Natural Image Ensemble: luminance from -1 to 1 (0 to 255 here), mean removed."""
    s = mov.astype(np.float32) / 127.5
    return s - s.mean(1, keepdims=True)


def counts(run, delay=1, n=N_FRAMES):
    """Spikes per image, for the image shown `delay` images before the one on screen at the spike.
    delay = 1 is the paper's (M1: "the natural image preceding each spike by one frame (41.8 ms)")."""
    k = np.floor(run["spikes"] / run["image_s"]).astype(int) - delay
    return np.bincount(k[(k >= 0) & (k < n)], minlength=n)




class Cell:
    """One folder's natural image runs on the given ensembles, as counts per image and repeat. The paper describes
    repeats of one ensemble per cell; the runs of a cell shown two are pooled (an assumption: they are more images of the
    same kind). `max_repeats` keeps the first runs of each ensemble only (a variant: the paper states two to four)."""

    def __init__(self, name, runs, movies, delay=1, max_repeats=None):
        self.name = name
        if max_repeats:
            runs = [r for e in sorted({r["movie"] for r in runs}) for r in [q for q in runs if q["movie"] == e][:max_repeats]]
        self.ensembles = sorted({r["movie"] for r in runs})
        self.date = min(r["time"] for r in runs)
        self.repeats = {e: np.array([counts(r, delay) for r in runs if r["movie"] == e]) for e in self.ensembles}
        self.image_s = runs[0]["image_s"]
        self.movies = movies
        self.n_runs = len(runs)
        self.rate = sum(len(r["spikes"]) for r in runs) / (N_FRAMES * self.image_s * self.n_runs)

    def data(self, keep=None):
        """Images, spikes summed over repeats and number of presentations per image, over all ensembles.
        `keep` is a mask over the 24,000 images of each ensemble."""
        keep = np.ones(N_FRAMES, bool) if keep is None else keep
        s = np.concatenate([self.movies[e][keep] for e in self.ensembles])
        n = np.concatenate([self.repeats[e].sum(0)[keep] for e in self.ensembles])
        w = np.concatenate([np.full(keep.sum(), len(self.repeats[e])) for e in self.ensembles])
        return s, n, w

    def repeat_correlation(self):
        """O4 reading (a): Pearson r of spike counts per image between repeats, averaged over pairs of repeats,
        with a two-sided p-value. For independent repeats the pair correlations are uncorrelated with each
        other and have SD 1/sqrt(images), so the mean over m pairs has SD 1/sqrt(images * m)."""
        rs = [np.corrcoef(x[i], x[j])[0, 1] for x in self.repeats.values()
              for i in range(len(x)) for j in range(i + 1, len(x))]
        if not rs:
            return np.nan, np.nan, 0
        r = float(np.mean(rs))
        return r, float(2 * stats.norm.sf(abs(r) * np.sqrt(N_FRAMES * len(rs)))), len(rs)

    def upper_bound(self, block=None):
        """Upper bound of Figure 6A (Estimation of Upper Bound): r(A, R_M) from r(R_1, R_2), the correlation of
        the averages of two halves of M repeats over all splits. For odd M, pairs of repeats (the claims file's
        reading). None when a half correlation is not positive or the cell has no repeats."""
        rs = []
        for x in self.repeats.values():
            x = x if block is None else x[:, block]
            m = len(x)
            if m < 2:
                continue
            if m % 2:
                rs += [np.corrcoef(x[i], x[j])[0, 1] for i, j in itertools.combinations(range(m), 2)]
            else:
                for h in itertools.combinations(range(m), m // 2):
                    if 0 in h:
                        rest = [i for i in range(m) if i not in h]
                        rs.append(np.corrcoef(x[list(h)].sum(0), x[rest].sum(0))[0, 1])
        r = np.mean(rs) if rs else np.nan
        return float(np.sqrt(2 / (1 + np.sqrt(1 / r**2)))) if r > 0 else np.nan


# --- spike-triggered correlation analysis (M2, M3) ----------------------------------------------------------

def second_moment(s, n):
    """(1/N) sum of S_m S_n over spikes (STC Analysis for White-Noise Stimuli)."""
    root = np.sqrt(n, dtype=np.float32)
    c = np.zeros((s.shape[1], s.shape[1]))
    for i in range(0, len(s), 2000):                    # in pieces that stay in the processor's cache
        x = s[i:i + 2000] * root[i:i + 2000, None]
        c += ssyrk(1.0, x.T, lower=1)                   # the lower triangle of x'x
    return (c + np.tril(c, -1).T) / n.sum()


class Whitening:
    """Sw = S U D and V = Vw' D U^-1 (M2). The `cutoff` fraction of 144 eigenvectors with the largest
    eigenvalues are normalized (35% is 50 of 144). The rest are "not normalized": reading "one" gives them
    D = 1, reading "continuous" gives them the value at the cutoff (O2). The zero-variance mean is dropped."""

    def __init__(self, cs, cutoff, reading):
        lam, u = np.linalg.eigh(cs)
        lam, u = lam[::-1], u[:, ::-1]
        ok = lam > 1e-6 * lam[0]                    # float32 rounding leaves the mean near 1e-8, the rest above 8e-4
        self.lam, self.u = lam[ok], u[:, ok]
        k = min(int(round(cutoff * N_PIX)), ok.sum())
        self.k = k
        beyond = {"one": 1.0, "continuous": 1 / np.sqrt(self.lam[k - 1])}.get(reading)
        if reading == "none":                       # no normalization at all (figs1-normalization-needed)
            k = 0; beyond = 1.0
        self.d = np.where(np.arange(len(self.lam)) < k, 1 / np.sqrt(self.lam), beyond)
        self.t = self.u * self.d                    # pixels to whitened space

    def eig(self, c):
        """Eigenvalues (descending) and eigenvectors of a pixel second-moment matrix in the whitened space."""
        w, v = np.linalg.eigh(self.t.T @ c @ self.t)
        return w[::-1], v[:, ::-1]

    def values(self, c):
        """The eigenvalues of `eig` alone (descending)."""
        return np.linalg.eigvalsh(self.t.T @ c @ self.t)[::-1]

    def to_pixels(self, vw):
        v = (self.t @ vw).T
        return v / np.linalg.norm(v, axis=1, keepdims=True)

    def linear_rf(self, sta):
        """STA normalized twice with the same cutoff, the linear analogue of V = Vw' D U^-1."""
        return self.t @ (self.t.T @ sta)


def control_counts(n_spikes, w, rng):
    """A random spike train: each spike assigned to a presentation uniformly at random (O3)."""
    return rng.multinomial(n_spikes, w / w.sum())


def controls(s, n, w, rng, n_control=50):
    """Second moments of 50 random spike trains with the same number of spikes (M3)."""
    return np.array([second_moment(s, control_counts(int(n.sum()), w, rng)) for _ in range(n_control)])


def n_significant(ev, control, ranks=40, sd=10, low=False):
    """The two criteria of M3. Returns the number passing both and the number passing the first alone.

    First: the eigenvalue is above the mean + 10 SD of the control eigenvalues at its rank.
    Second: the interval is the mean +/- 10 SD of the differences between neighboring eigenvalues, "but only for
    the eigenvalues that did not pass the first criterion (points between the dashed lines in Figure 2A)". When
    the difference between ranks k and k + 1 is beyond it, ranks 1 to k pass.
    `ranks` is how many of the largest eigenvalues the interval is taken over. Figure 2A, which the sentence
    points to, shows "The 40 largest eigenvalues" (legend), so 40 is one reading; None (all of them) is the other.
    When fewer than three differences are left within the window, because nearly all of its eigenvalues passed the
    first criterion, it holds no interval and all ranks are used.
    "strict" is the window of 40 without that step: with fewer than three differences nothing passes.
    `low` applies the same rule from the smallest eigenvalue up (suppressive eigenvectors, Figure 8E)."""
    if low:
        ev, control = -ev[::-1], -control[:, ::-1]
    mu, s = control.mean(0), control.std(0, ddof=1)
    above, below = ev > mu + sd * s, ev < mu - sd * s
    n1 = len(ev) if above.all() else int(np.argmin(above))
    d = ev[:-1] - ev[1:]
    inside = ~above & ~below
    use = inside[:-1] & inside[1:]
    if ranks == "strict":                # the 40 alone, without the fallback to all ranks (a variant)
        use[39:] = False
        ranks = None
    if ranks and use[:ranks - 1].sum() >= 3:
        use[ranks - 1:] = False
    if use.sum() < 3:                    # no interval at all: nothing can pass
        return 0, n1
    hi = d[use].mean() + sd * d[use].std(ddof=1)
    k = [i + 1 for i in range(min(n1, len(d))) if d[i] > hi]
    return (max(k) if k else 0), n1


# --- contrast-response functions (M4) ---------------------------------------------------------------------

def power(x, b, g, r0):
    return b * np.abs(x)**g + r0


def fit_power(x, r, weight=None):
    """r(x) = b|x|^g + r0 by least squares, b and r0 free, g from 0.05 to 10 (a numerical bound; hits are
    reported). For a given g the fit is linear, so g is found on a grid and refined."""
    w = np.ones_like(r) if weight is None else weight
    ax = np.abs(x)

    w2 = w**2 / (w**2).sum()

    def solve(g):                        # weighted regression of r on |x|^g, for every g at once
        a = ax[None]**np.asarray(g)[:, None]
        am, rm = a @ w2, r @ w2
        da, dr = a - am[:, None], r - rm
        b = (da * dr) @ w2 / (da**2 @ w2)
        return ((dr - b[:, None] * da)**2) @ w2, b, rm - b * am

    grid = np.geomspace(0.05, 10, 60)
    for _ in range(4):
        err, b, r0 = solve(grid)
        i = int(np.argmin(err))
        out = b[i], grid[i], r0[i]
        grid = np.linspace(grid[max(i - 1, 0)], grid[min(i + 1, len(grid) - 1)], 25)
    return out


def contrast_response(x, n, w, image_s, bins="width"):
    """Mean rate at each feature contrast (O5). "width": 15 equal bins from -0.08 to 0.08, as in Figure 3B;
    "number": 15 bins with equal numbers of images. Bins with fewer than 2 images are left out."""
    edges = np.linspace(-0.08, 0.08, 16) if bins == "width" else np.quantile(x, np.linspace(0, 1, 16))
    if bins == "number":
        edges[-1] += 1e-9
    i = np.digitize(x, edges) - 1
    out = []
    for b in range(15):
        m = i == b
        if m.sum() < 2:
            continue
        rate = n[m] / (w[m] * image_s)
        out.append((x[m].mean(), rate.mean(), rate.std(ddof=1) / np.sqrt(m.sum()), m.sum()))
    return np.array(out), float(np.mean((i < 0) | (i > 14)))


class CRF:
    """The fitted contrast-response function, positive and negative contrasts separately (M4). The bin around
    zero belongs to both sides, as in Figure 3B where the two fitted curves meet there."""

    def __init__(self, x, n, w, image_s, bins="width", weighted=False):
        self.points, self.outside = contrast_response(x, n, w, image_s, bins)
        self.fits = {}
        c, r, e = self.points[:, 0], self.points[:, 1], self.points[:, 2]
        middle = np.argmin(np.abs(c))
        for sign in (1, -1):
            m = (np.sign(c) == sign) | (np.arange(len(c)) == middle)
            wt = 1 / np.maximum(e[m], e[e > 0].min()) if weighted else None
            self.fits[sign] = fit_power(c[m], r[m], wt)
        self.max_contrast = float(np.abs(x).max())

    def __call__(self, x):
        return np.where(x >= 0, power(x, *self.fits[1]), power(x, *self.fits[-1]))


# --- derived tuning (M5) ----------------------------------------------------------------------------------

THETA = np.arange(0, 180, 3.0)                       # grating orientations in degrees (a plotting grid)
FREQ = np.geomspace(0.02, 0.5, 49)                   # cycles per pixel, to the Nyquist limit (a plotting grid)
_y, _x = np.mgrid[:12, :12] - 5.5
PHASES = np.arange(16) * 2 * np.pi / 16


def _axis(theta):
    """Unit vector across the bars of a grating of orientation theta (0 = horizontal bars, counterclockwise as
    displayed with y down)."""
    t = np.deg2rad(theta)
    return np.sin(t), np.cos(t)


def grating_projection(v, theta, freq):
    """Complex dot product of eigenvector(s) with a unit-amplitude grating: its real part times exp(i phase) is the
    dot product at that phase."""
    ax, ay = _axis(theta)
    arg = 2 * np.pi * freq * (ax * _x.ravel() + ay * _y.ravel())
    return v @ np.exp(1j * arg)


_P = np.array([[np.exp(2j * np.pi * f * (_axis(t)[0] * _x.ravel() + _axis(t)[1] * _y.ravel())) for f in FREQ]
               for t in THETA])                      # theta, freq, pixel


class Tuning:
    """Derived orientation and spatial frequency tuning of a cell from its first two eigenvectors (M5).
    phase: "mean" averages the response over grating phases, "best" takes the phase with the largest dot
    product. contrast: "rms" is a grating of root-mean-square contrast 0.32, "matched" scales it so that the
    largest feature contrast equals the largest measured one (O6)."""

    def __init__(self, vs, crfs, phase="mean", contrast="rms"):
        self.ori, self.sf, self.f0 = 0.0, 0.0, []
        for v, crf in zip(vs[:2], crfs[:2]):
            a = _P @ v / np.sqrt(N_PIX)              # feature contrast of a unit-amplitude grating (M4 scaling)
            i, j = np.unravel_index(np.argmax(np.abs(a)), a.shape)
            amp = 0.32 * np.sqrt(2) if contrast == "rms" else crf.max_contrast / np.abs(a[i, j])
            self.f0.append(FREQ[j])
            self.ori = self.ori + self._respond(a[:, j] * amp, crf, phase)
            self.sf = self.sf + self._respond(a[i, :] * amp, crf, phase)
        self.pref, self.sigma, self.base, self.height, self.r2 = fit_orientation(THETA, self.ori)
        self.peak_sf = FREQ[int(np.argmax(self.sf))]

    @staticmethod
    def _respond(a, crf, phase):
        if phase == "mean":
            return crf(np.real(a[:, None] * np.exp(1j * PHASES))).mean(1)
        return np.maximum(crf(np.abs(a)), crf(-np.abs(a)))

    @property
    def bandwidth(self):
        """Width at half height above the fitted baseline."""
        return 2 * np.sqrt(2 * np.log(2)) * self.sigma


def wrap(d, period=180):
    return (np.asarray(d) + period / 2) % period - period / 2


def fit_orientation(theta, r):
    """Gaussian on the 180 degree circle with an offset. Returns peak, SD, baseline, height, r squared."""
    lo, hi = r.min(), r.max()
    scale = hi - lo if hi > lo else 1.0
    y = (r - lo) / scale

    def model(p):
        return p[2] + p[3] * np.exp(-wrap(theta - p[0])**2 / (2 * p[1]**2))
    best = None
    for s0 in (10, 25):
        f = least_squares(lambda p: model(p) - y, [theta[np.argmax(r)], s0, 0, 1],
                          bounds=([-360, 2, -2, 0], [540, 90, 1, 5]))
        if best is None or f.cost < best.cost:
            best = f
    p = best.x
    return p[0] % 180, p[1], lo + p[2] * scale, p[3] * scale, 1 - 2 * best.cost / ((y - y.mean())**2).sum()


# --- spatial profiles and Gabor fits (Figure 3A) ------------------------------------------------------------

U = np.arange(-8, 8.01, 0.5)                          # pixels along the axis across the bars


def profile(v, theta, how="sum", center=None):
    """The eigenvector along the axis perpendicular to the preferred orientation (O7): "sum" sums along the
    preferred orientation, "cut" is a cut through `center`. Linear interpolation, zero outside the patch."""
    ax, ay = _axis(theta)
    bx, by = -ay, ax                                 # along the bars
    cx, cy = (0.0, 0.0) if how == "sum" else center
    t = np.arange(-8, 8.01, 0.5) if how == "sum" else np.zeros(1)
    xx = cx + U[:, None] * ax + t[None] * bx
    yy = cy + U[:, None] * ay + t[None] * by
    return map_coordinates(v.reshape(12, 12), [yy + 5.5, xx + 5.5], order=1, cval=0.0).sum(1)


def envelope_center(vs):
    """Center of the envelope: centroid of the summed squares of the eigenvectors, above a quarter of the peak
    after 3 x 3 smoothing (a standard choice)."""
    from scipy.ndimage import uniform_filter
    e = uniform_filter((np.asarray(vs)**2).sum(0).reshape(12, 12), 3)
    e = np.where(e > e.max() / 4, e, 0)
    return (e * _x).sum() / e.sum(), (e * _y).sum() / e.sum()


def gabor(u, a, u0, s, f, ph):
    return a * np.exp(-(u - u0)**2 / (2 * s**2)) * np.cos(2 * np.pi * f * (u - u0) + ph)


_LO, _HI = np.array([0, -7, 0.7, 0.02, -20]), np.array([10, 7, 8, 0.5, 20])


def _start(p):
    f = np.fft.rfftfreq(256, 0.5)
    k = f[np.argmax(np.abs(np.fft.rfft(p, 256))[:129] * (f <= 0.5))]
    e = p**2 / (p**2).sum()
    return np.clip(k, 0.05, 0.45), np.clip((e * U).sum(), -5, 5)


def fit_gabor(p):
    """Gabor fit to one profile by least squares from several starts. Returns a, u0, s, f, phase, r squared."""
    y = p / np.abs(p).max()
    f0, c0 = _start(y)
    best = None
    for s0 in (1.5, 3):
        for ph in (0, np.pi / 2, np.pi, -np.pi / 2):
            r = least_squares(lambda q: gabor(U, *q) - y, [1, c0, s0, f0, ph], bounds=(_LO, _HI))
            if best is None or r.cost < best.cost:
                best = r
    return np.append(best.x, 1 - 2 * best.cost / ((y - y.mean())**2).sum())


def fit_gabor_pair(p1, p2, fits):
    """Both profiles with one center and one width, each with its own amplitude, frequency and phase. Starts from the
    separate fits, moved to three possible centers."""
    y1, y2 = p1 / np.abs(p1).max(), p2 / np.abs(p2).max()
    lo = np.array([-7, 0.7, 0, 0.02, -60, 0, 0.02, -60]); hi = np.array([7, 8, 10, 0.5, 60, 10, 0.5, 60])

    def res(q):
        return np.r_[gabor(U, q[2], q[0], q[1], q[3], q[4]) - y1, gabor(U, q[5], q[0], q[1], q[6], q[7]) - y2]
    best = None
    (a1, u1, s1, f1, h1), (a2, u2, s2, f2, h2) = [f[:5] for f in fits]
    for c in (u1, u2, (u1 + u2) / 2):
        q0 = [c, (s1 + s2) / 2, a1, f1, h1 + 2 * np.pi * f1 * (c - u1), a2, f2, h2 + 2 * np.pi * f2 * (c - u2)]
        r = least_squares(res, np.clip(q0, lo + 1e-6, hi - 1e-6), bounds=(lo, hi))
        if best is None or r.cost < best.cost:
            best = r
    q = best.x
    return dict(f=(q[3], q[6]), phase=(q[4], q[7]), u0=q[0], s=q[1])


def phase_difference(a, b):
    """Absolute phase difference in degrees, folded to 0 to 180."""
    return float(np.abs(wrap(np.rad2deg(a - b), 360)))


# --- model cells (Figure 8, S1 and S2) ------------------------------------------------------------------------

def model_gabor(theta, freq, ph, sigma=2.0, x0=0.0, y0=0.0):
    """A unit-norm Gabor subunit on the 12 x 12 patch with its mean removed. The paper prints no parameters; the
    orientation, frequency and size used are read from the images of Figure 8A."""
    ax, ay = _axis(theta)
    u = ax * (_x - x0) + ay * (_y - y0)
    g = np.exp(-((_x - x0)**2 + (_y - y0)**2) / (2 * sigma**2)) * np.cos(2 * np.pi * freq * u + ph)
    g = g.ravel() - g.mean()
    return g / np.linalg.norm(g)


def model_rate(s, exc, sup=None, sigma=1.0, p=2.0):
    """R = sum F(k.s) / (sigma + sum F_j(k_j.s)) with F(x) = |x|^p (Figure 8A; energy model when `sup` is None).
    sigma is in units of the mean suppressive drive."""
    e = (np.abs(s @ np.array(exc).T)**p).sum(1)
    if sup is None:
        return e
    d = (np.abs(s @ np.array(sup).T)**p).sum(1)
    return e / (sigma + d / d.mean())


# --- everything the notebook needs from one cell's responses, computed once ------------------------------------

NATURAL = ("Equalpower_C1", "Equalpower_C2", "Equalpower_C3")       # one contrast for all images, as in the paper
EARLIER = ("Equalpower_B1", "Equalpower_B2", "Equalpower_B3")       # contrast varies between images
SPECTRA = [(r, c) for r in ("continuous", "one") for c in (0.35, 0.60)] + [("continuous", 1.0)]
LOW = [("continuous", 1.0), ("continuous", 0.35), ("one", 0.35)]     # Figure 8E: 100% cutoff, 35% as a variant
BLOCK = 1000                                         # validation frames (Figure 6)
SEED_STEPS = (0, 1000, 2000, 3000, 4000)             # docs/protocol.md: the claim's seed and four more


def spatiotemporal_moment(cell, lags=3):
    """Second moments of the images one, two and three frames before each spike, side by side."""
    num, den, cs, wt = 0, 0, 0, 0
    for e in cell.ensembles:
        s = cell.movies[e]
        x = np.concatenate([s[lags - 1 - k:N_FRAMES - k] for k in range(lags)], 1)
        n = cell.repeats[e].sum(0)[lags - 1:].astype(np.float32)
        num = num + ((x * n[:, None]).T @ x).astype(float)
        den += n.sum()
        m = len(cell.repeats[e])
        cs = cs + m * (x.T @ x).astype(float)
        wt += m * len(x)
    return num / den, cs / wt


def prepare(cell, full=True):
    """Moments, block sums and control spectra of one cell. `full` False leaves out what only the main cells need."""
    s, n, w = cell.data()
    cs = second_moment(s, w)
    out = dict(name=cell.name, cs=cs, c=second_moment(s, n), sta=n @ s / n.sum(), n_spikes=int(n.sum()),
               rate=cell.rate, repeats={e: len(x) for e, x in cell.repeats.items()}, date=cell.date)
    out["repeat_r"], out["repeat_p"], out["pairs"] = cell.repeat_correlation()
    ws = {k: Whitening(cs, k[1], k[0]) for k in SPECTRA}
    out["control"], out["rf_control"], out["low_control"] = [], [], []
    for step in SEED_STEPS if full else SEED_STEPS[:1]:
        cc = controls(s, n, w, np.random.default_rng(seed("fig2e-two-significant-eigenvectors", step)))
        out["control"].append({k: np.array([v.values(c) for c in cc]) for k, v in ws.items()})
    if not full:
        return out
    for step in SEED_STEPS:
        rng = np.random.default_rng(seed("fig2d-linear-rf-no-structure", step))
        st = np.array([control_counts(out["n_spikes"], w, rng) @ s / out["n_spikes"] for _ in range(50)])
        out["rf_control"].append({k: np.array([np.abs(ws[k].linear_rf(x)).max() for x in st]) for k in LOW[1:]})
        cc = controls(s, n, w, np.random.default_rng(seed("fig8e-no-suppressive-eigenvectors", step)))
        out["low_control"].append({k: np.array([ws[k].values(c) for c in cc]) for k in LOW})
    # Sums over the 24 blocks of 1000 images (of each ensemble), so that a training set is total minus block.
    k = N_FRAMES // BLOCK
    idx = np.tile(np.arange(N_FRAMES) // BLOCK, len(cell.ensembles))
    out["block"] = [dict(c=second_moment(s[idx == b], n[idx == b]) * n[idx == b].sum(), n=int(n[idx == b].sum()),
                         cs=second_moment(s[idx == b], w[idx == b]) * w[idx == b].sum(), w=int(w[idx == b].sum()),
                         sta=n[idx == b] @ s[idx == b]) for b in range(k)]
    out["w_sum"] = int(w.sum())
    out["st_c"], out["st_cs"] = spatiotemporal_moment(cell)
    return out


def leading_eigenvalues(cell, runs, delays, cutoff=0.35):
    """Mean of the two largest eigenvalues at each delay (continuous reading), for the check of the clock."""
    s, _, w = cell.data()
    wh = Whitening(second_moment(s, w), cutoff, "continuous")
    return [wh.values(second_moment(s, Cell(cell.name, runs, cell.movies, d).data()[1]))[:2].mean() for d in delays]


# --- running over cells, and the per-cell analysis -------------------------------------------------------------

_JOBS = {}


def _call(job):
    f, key, arg = job
    return f(_JOBS["cells"][key], *arg) if key is not None else f(*arg)


def _one_thread():
    from threadpoolctl import threadpool_limits
    threadpool_limits(1)


def run_parallel(jobs, cells=None, workers=4):
    """Run (function, cell name or None, extra arguments) jobs in forked processes that share the loaded images, each
    with one linear-algebra thread."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    _JOBS["cells"] = cells
    if cells:
        _JOBS["movies"] = next(iter(cells.values())).movies
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("fork"), initializer=_one_thread) as ex:
        return list(ex.map(_call, jobs))


class Analysis:
    """The paper's STC on one prepared cell for one reading of O2, one rank window and one cutoff.
    `k` fixes the number of eigenvectors in place of the significance test."""

    def __init__(self, cell, prep, reading="continuous", ranks=40, cutoff=0.35, step=0, k=None):
        self.cell, self.prep, self.name = cell, prep, prep["name"]
        self.w = Whitening(prep["cs"], cutoff, reading)
        self.ev, self.vw = self.w.eig(prep["c"])
        if k is None:
            self.control = prep["control"][step][(reading, cutoff)]
            self.k, self.k1 = n_significant(self.ev, self.control, ranks)
        else:
            self.k = k
        self.v = self.w.to_pixels(self.vw[:, :max(self.k, 1)])

    def crfs(self, bins="width", weighted=False):
        s, n, w = self.cell.data()
        return [CRF(s @ v / np.sqrt(N_PIX), n, w, self.cell.image_s, bins, weighted) for v in self.v[:self.k]]

    def tuning(self, phase="mean", contrast="rms", bins="width"):
        return Tuning(self.v[:self.k], self.crfs(bins)[:2], phase, contrast)


def lobes(p, level=0.2):
    """Whether a profile has a positive and a negative lobe, each at least `level` of the largest value."""
    q = p / np.abs(p).max()
    return bool(q.max() >= level and q.min() <= -level)


def gabor_summary(a, theta, how, pair=True):
    """Gabor fits of the first two eigenvectors of an analysis along the axis across `theta`, both phase readings."""
    center = envelope_center(a.v[:2])
    ps = [profile(v, theta, how, center) for v in a.v[:2]]
    fits = [fit_gabor(p) for p in ps]
    out = dict(name=a.name, r2=[f[5] for f in fits], f=[f[3] for f in fits], s=[f[2] for f in fits], profiles=ps,
               fits=fits)
    if pair and len(ps) == 2:
        out["shared"] = phase_difference(*fit_gabor_pair(*ps, fits)["phase"])
        mid = np.mean([f[1] for f in fits])
        out["separate"] = phase_difference(*[f[4] + 2 * np.pi * f[3] * (mid - f[1]) for f in fits])
    return out


def validate(cell, prep, k, reading="continuous", cutoff=0.35, blocks=None):
    """Figure 6: for each block of 1000 images, eigenvectors, contrast-response functions and linear RF from the
    other 23,000, and correlations of their predictions with the response averaged over repeats on the block.
    `k` (at most 2) eigenvectors are used, the number found significant on all images; count_without_block gives the
    number without the held-out images. `blocks` limits the blocks run."""
    s, n, w = cell.data()
    idx = np.tile(np.arange(N_FRAMES) // BLOCK, len(cell.ensembles))
    rate = n / w
    rows = []
    for b in range(len(prep["block"])) if blocks is None else blocks:
        blk = prep["block"][b]
        nn = prep["n_spikes"] - blk["n"]
        ww = prep["w_sum"] - blk["w"]
        c = (prep["c"] * prep["n_spikes"] - blk["c"]) / nn
        cs = (prep["cs"] * prep["w_sum"] - blk["cs"]) / ww
        wh = Whitening(cs, cutoff, reading)
        v = wh.to_pixels(wh.eig(c)[1][:, :k])
        rf = wh.linear_rf((prep["sta"] * prep["n_spikes"] - blk["sta"]) / nn)
        rf /= np.linalg.norm(rf)
        test = idx == b
        x = s @ np.vstack([v, rf]).T / np.sqrt(N_PIX)
        pred = [CRF(x[~test, i], n[~test], w[~test], cell.image_s)(x[test, i]) for i in range(k + 1)]
        rows.append((np.corrcoef(np.sum(pred[:k], 0), rate[test])[0, 1],
                     np.corrcoef(x[test, k], rate[test])[0, 1],
                     np.corrcoef(pred[k], rate[test])[0, 1], cell.upper_bound(slice(b * BLOCK, (b + 1) * BLOCK))))
    return np.array(rows)


def spatiotemporal_match(a):
    """The STC on three frames together: |correlation| of each spatial eigenvector with the best matching profile at
    the 41.8 ms frame among the same number of leading spatiotemporal eigenvectors."""
    n = N_PIX
    cs, c = a.prep["st_cs"], a.prep["st_c"]
    t = np.zeros((3 * n, 3 * a.w.t.shape[1]))
    m = a.w.t.shape[1]
    for i in range(3):                                # each frame whitened as in the spatial analysis
        t[i * n:(i + 1) * n, i * m:(i + 1) * m] = a.w.t
    ev, vw = np.linalg.eigh(t.T @ c @ t)
    v = (t @ vw[:, ::-1][:, :a.k]).T
    first = v[:, :n]                                  # the frame one before the spike
    share = (first**2).sum(1) / (v**2).sum(1)
    first = first / np.linalg.norm(first, axis=1, keepdims=True)
    r = np.abs(a.v[:a.k] @ first.T)
    q, _ = np.linalg.qr(first.T)
    return r.max(1), np.linalg.norm(a.v[:a.k] @ q, axis=1), share


def spatiotemporal_test(cell, k, reading="continuous", step=0, cutoff=0.35):
    """The full spatiotemporal analysis with its own significance test (M3 on the three frames together, 50 random spike
    trains), in place of a number of eigenvectors carried over from the spatial one. `step` is added to the claim's seed
    (one of SEED_STEPS). Returns, for the interval over 40
    and over all ranks, the number of significant eigenvectors, |correlation| of each of the first k spatial
    eigenvectors with the best matching profile at the 41.8 ms frame among them, and its projection on their span."""
    a = Analysis(cell, _JOBS["prep"][cell.name], reading, cutoff=cutoff, k=k)
    m = a.w.t.shape[1]
    t = np.zeros((3 * N_PIX, 3 * m), np.float32)
    for i in range(3):
        t[i * N_PIX:(i + 1) * N_PIX, i * m:(i + 1) * m] = a.w.t
    xs, ns, ws = [], [], []
    for e in cell.ensembles:
        s = cell.movies[e]
        xs.append(np.concatenate([s[2 - j:N_FRAMES - j] for j in range(3)], 1))
        ns.append(cell.repeats[e].sum(0)[2:])
        ws.append(np.full(N_FRAMES - 2, len(cell.repeats[e])))
    x, n, w = np.concatenate(xs), np.concatenate(ns), np.concatenate(ws)
    ev, vw = np.linalg.eigh(t.T @ second_moment(x, n) @ t)
    ev, vw = ev[::-1], vw[:, ::-1]
    rng = np.random.default_rng(seed("methods-spatiotemporal-same-profile", step))
    ctl = np.array([np.linalg.eigvalsh(t.T @ second_moment(x, control_counts(int(n.sum()), w, rng)) @ t)[::-1]
                    for _ in range(50)])
    out = {}
    for ranks in (40, None):
        q = n_significant(ev, ctl, ranks)[0]
        if q == 0:
            out[ranks] = (0, np.zeros(k), np.zeros(k))
            continue
        first = (t @ vw[:, :q]).T[:, :N_PIX]
        basis = np.linalg.svd(first, full_matrices=False)[2]
        first = first / np.linalg.norm(first, axis=1, keepdims=True)
        out[ranks] = (q, np.abs(a.v @ first.T).max(1), np.linalg.norm(a.v @ basis.T, axis=1))
    return out


# --- chance levels and variants ----------------------------------------------------------------------------------

def halves(prep):
    """Second moments of the spike-triggered images in the even and in the odd blocks of 1000 images."""
    out = []
    for h in (0, 1):
        b = prep["block"][h::2]
        out.append(sum(x["c"] for x in b) / sum(x["n"] for x in b))
    return out


def split_half(whitening, halves_, k, low=False, pixels=True):
    """How well the first k eigenvectors of one half of the images (the last k when `low`) are found again in the other:
    the mean cosine of the principal angles between the two spans, 1 when they are the same. In pixels, or in the
    whitened space where every component counts alike."""
    v = [whitening.eig(c)[1][:, ::-1 if low else 1][:, :k] for c in halves_]
    v = [whitening.to_pixels(x) if pixels else x.T for x in v]
    q = [np.linalg.qr(x.T)[0] for x in v]
    return float(np.linalg.svd(q[0].T @ q[1], compute_uv=False).mean())


def structure(a, crf, tuning, halves_):
    """The measures of fig2c and fig3a on the first two eigenvectors of an analysis, and the split-half measure."""
    g = {h: gabor_summary(a, tuning.pref, h, pair=False) for h in O7}
    out = dict(name=a.name, k=a.k, bandwidth=tuning.bandwidth, split_half=split_half(a.w, halves_, min(a.k, 2)))
    for h in O7:
        out[f"lobes_{h}"] = all(lobes(p) for p in g[h]["profiles"])
        out[f"r2_{h}"] = float(np.median(g[h]["r2"]))
        f = g[h]["f"]
        out[f"df_{h}"] = abs(f[0] - f[1]) / np.mean(f) if len(f) > 1 else np.nan
    pref = [Tuning(a.v[i:i + 1], crf[i:i + 1]).pref for i in range(min(a.k, 2))]
    out["pref_difference"] = float(np.abs(wrap(pref[0] - pref[1]))) if len(pref) > 1 else np.nan
    return out


def chance_structure(cell, k, index, n_trains=20, step=0):
    """`structure` for a cell's own spikes (first row) and for the leading k eigenvectors of random spike trains with the
    same number of spikes and the same images, which hold no receptive field."""
    prep = _JOBS["prep"][cell.name]
    s, n, w = cell.data()
    odd = (np.tile(np.arange(N_FRAMES) // BLOCK, len(cell.ensembles)) % 2).astype(bool)
    rng = np.random.default_rng([seed("fig2c-oriented-on-off-subregions", step), index])
    rows = []
    for i in range(n_trains + 1):
        if i:
            nn = control_counts(prep["n_spikes"], w, rng)
            hv = [second_moment(s[~odd], nn[~odd]), second_moment(s[odd], nn[odd])]
            p = dict(prep, c=(hv[0] * nn[~odd].sum() + hv[1] * nn[odd].sum()) / nn.sum())
        else:
            nn, hv, p = n, halves(prep), prep
        a = Analysis(cell, p, k=k)
        crf = [CRF(s @ v / np.sqrt(N_PIX), nn, w, cell.image_s) for v in a.v[:2]]
        rows.append(dict(structure(a, crf, Tuning(a.v, crf), hv), train=i))
    return rows


def count_without_block(cell, block, reading="continuous", cutoff=0.35):
    """Significant eigenvectors from the 23,000 images outside one validation block, for both intervals."""
    keep_ = np.arange(N_FRAMES) // BLOCK != block
    s, n, w = cell.data(keep_)
    wh = Whitening(second_moment(s, w), cutoff, reading)
    rng = np.random.default_rng(seed("fig6a-prediction-below-upper-bound", 1 + block))
    ctl = np.array([wh.values(c) for c in controls(s, n, w, rng)])
    ev = wh.values(second_moment(s, n))
    return {r: n_significant(ev, ctl, r)[0] for r in (40, None)}


def held_out(cell, block):
    """Figure 6 for one block with the number of eigenvectors also taken without it. None when there are none."""
    k = count_without_block(cell, block)[40]
    return k, (validate(cell, _JOBS["prep"][cell.name], min(k, 2), blocks=[block])[0] if k else None)


def count_variant(name, runs, delay=1, max_repeats=None, reading="continuous", cutoff=0.35):
    """Significant eigenvectors of a cell from other runs, another delay or fewer repeats, with the seed of the main
    count: numbers for the interval over 40 and over all ranks, the mean of the two largest eigenvalues, and whether
    its repeats are correlated (O4)."""
    cell = Cell(name, runs, _JOBS["movies"], delay, max_repeats)
    s, n, w = cell.data()
    wh = Whitening(second_moment(s, w), cutoff, reading)
    ctl = np.array([wh.values(c) for c in controls(s, n, w, np.random.default_rng(seed("fig2e-two-significant-eigenvectors")))])
    ev = wh.values(second_moment(s, n))
    r, p, _ = cell.repeat_correlation()
    return dict(cell=name, k40=n_significant(ev, ctl, 40)[0], k_all=n_significant(ev, ctl, None)[0], lead=ev[:2].mean(),
                correlated=bool(r > 0 and p < 0.05))


def simulate(images, seed_value, rate, repeats, exc, sup=None, sigma=1.0, p=2.0, conditions=(("continuous", 1.0),),
             ranks=40, image_s=5 / 119.427):
    """Poisson spikes of a model cell to one natural ensemble shown `repeats` times, and the STC on them.
    For each condition: eigenvalues, control mean and SD, counts at both ends, and the eigenvectors at both ends."""
    rng = np.random.default_rng(seed_value)
    s = images
    r = model_rate(s, exc, sup, sigma, p)
    n = rng.poisson(repeats * rate * image_s * r / r.mean())
    w = np.full(len(s), repeats)
    cs, c, cc = second_moment(s, w), second_moment(s, n), controls(s, n, w, rng)
    out = {}
    for cond in conditions:
        wh = Whitening(cs, cond[1], cond[0])
        ev, vw = wh.eig(c)
        ctl = np.array([wh.values(x) for x in cc])
        high = {q: n_significant(ev, ctl, q) for q in (ranks, None)}
        low = {q: n_significant(ev, ctl, q, low=True) for q in (ranks, None)}
        out[cond] = dict(ev=ev, mean=ctl.mean(0), sd=ctl.std(0, ddof=1), high=high, low=low,
                         top=wh.to_pixels(vw[:, :12]), bottom=wh.to_pixels(vw[:, ::-1][:, :4]))
    return out


def projection(target, vs):
    """Length of a unit vector's projection on the span of the rows of vs (0 when there are none)."""
    if len(vs) == 0:
        return 0.0
    q, _ = np.linalg.qr(np.asarray(vs).T)
    return float(np.linalg.norm(q.T @ target))


O6 = [(ph, co) for ph in ("mean", "best") for co in ("rms", "matched")]       # grating phase and contrast
O7 = ("sum", "cut")                                                           # spatial profile


def _cutoff_series(cell, prep, reading, k):
    """The first k (at most 2) eigenvectors at the cutoffs of Figure 5: preferred orientation and peak spatial
    frequency under O6, and Gabor widths under O7."""
    out = {}
    for cut in (0.60, 0.40, 0.20):
        a = Analysis(cell, prep, reading, cutoff=cut, k=k)
        crf = a.crfs()
        t = {o: Tuning(a.v, crf, *o) for o in O6}
        g = {h: gabor_summary(a, t[O6[0]].pref, h, pair=False) for h in O7}
        out[cut] = dict(v=a.v, pref={o: x.pref for o, x in t.items()}, peak={o: x.peak_sf for o, x in t.items()},
                        ori=t[O6[0]].ori, sf=t[O6[0]].sf,
                        half={h: float(np.mean(0.5 / np.array(x["f"]))) for h, x in g.items()},
                        sigma={h: float(np.mean(x["s"])) for h, x in g.items()})
    return out


def measure(cell, reading, k):
    """Everything the claims need from one cell with its first k eigenvectors at the 35% cutoff."""
    prep = _JOBS["prep"][cell.name]
    a = Analysis(cell, prep, reading, k=k)
    out = dict(name=cell.name, k=k, v=a.v, ev=a.ev)
    crf = {b: a.crfs(b) for b in ("width", "number", )}
    crf["weighted"] = a.crfs("width", weighted=True)
    out["fits"] = {b: np.array([[c.fits[s] for s in (1, -1)] for c in x]) for b, x in crf.items()}
    out["points"] = [c.points for c in crf["width"]]
    out["outside"] = [c.outside for c in crf["width"]]
    t = {o: Tuning(a.v, crf["width"], *o) for o in O6}
    out.update(pref={o: x.pref for o, x in t.items()}, bandwidth={o: x.bandwidth for o, x in t.items()},
               fit_r2=min(x.r2 for x in t.values()))
    out["gabor"] = {h: gabor_summary(a, t[O6[0]].pref, h) for h in O7}
    out["lobes"] = {h: all(lobes(p) for p in out["gabor"][h]["profiles"]) for h in O7}
    out["validation"] = validate(cell, prep, min(k, 2), reading)
    out["upper"] = cell.upper_bound()
    out["st"] = spatiotemporal_match(a)
    out["cutoffs"] = _cutoff_series(cell, prep, reading, min(k, 2))
    return out


def measure_all(combos, cells, prep):
    """measure() for each (cell, reading, k)."""
    _JOBS["prep"] = prep
    return dict(zip(combos, run_parallel([(measure, c, (r, k)) for c, r, k in combos], cells)))
