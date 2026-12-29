"""Loading and measures for Brezovec et al. (2023, Current Biology) on DANDI:000727.

Nothing is written to disk. The registered GCaMP movies (157 GB compressed over nine flies) are
streamed once, by HTTP range requests, and are reduced as they arrive. Every second plane is read (about 80 GB).

Where the parameters come from
  Methods  the paper's STAR Methods. code: github.com/lukebrez/brezovec_topography, commit bc5b65c.
  Behaviour: Savitzky-Golay, 25 samples (500 ms), order 3 (Methods, Behavior Tracking); forward velocity
    is dRotLabY and rotation dRotLabZ (code, load_behavior_fictrac.py); ball diameter 9 mm.
  Supervoxels: 2000 per z-plane, Ward, spatial connectivity (Methods, Agglomerative Clustering).
  Filters: -5 to 5 s in 20 ms steps (Methods, Cross-Correlation Analysis).
  Turning: `zpos` and `zneg` are the positive and the negative part of dRotLabZ, taken as positive numbers, as in
    the code ('Z_pos', 'Z_neg'). Which of them is a right turn is settled in the notebook, not here.
Assumptions and standard choices made here are marked ASSUMPTION or STANDARD where they occur.
"""
import re, time, threading
import numpy as np, requests, h5py, remfile
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor as _PPE
import multiprocessing
from isal import isal_zlib
from threadpoolctl import threadpool_limits
from scipy.signal import savgol_filter
from scipy.ndimage import uniform_filter, gaussian_filter, label as cc_label

def ProcessPoolExecutor(n): return _PPE(n, mp_context=multiprocessing.get_context('fork'))

DANDISET, VERSION = '000727', '0.240106.0043'
FLIES = ['087', '089', '094', '097', '098', '099', '100', '101', '105']
P_GREEN = 'processing/ophys/TwoPhotonSeriesFunctionalGreenProcessed/data'
R_GREEN = 'acquisition/TwoPhotonSeriesFunctionalGreen/data'
FICTRAC = 'processing/behavior/FicTrac/SpatialSeriesRotationDeltaLabFrame'
NT, FPS, BALL_R = 3384, 50.0, 4.5           # volumes; camera rate (Hz); ball radius (mm)
SHAPE = (314, 146, 91)                      # registered movie, X Y Z, 2 um voxels
VOX = 2.0

# ---------------------------------------------------------------- reading
_loc = threading.local()

def assets():
    r = requests.get(f'https://api.dandiarchive.org/api/dandisets/{DANDISET}/versions/{VERSION}/assets/',
                     params={'page_size': 200}, timeout=60).json()['results']
    return {re.search(r'fly-(\d+)', a['path'])[1]: a['asset_id'] for a in r if a['path'].endswith('.nwb')}

def s3url(asset):
    u = f'https://api.dandiarchive.org/api/assets/{asset}/download/'
    return requests.head(u, allow_redirects=True, timeout=60).url.split('?')[0]

def get_range(url, off, size, tries=8):
    if not hasattr(_loc, 's'):
        _loc.s = requests.Session()
    for k in range(tries):
        try:
            r = _loc.s.get(url, headers={'Range': f'bytes={off}-{off+size-1}'}, timeout=40)
            if r.status_code == 206 and len(r.content) == size:
                return r.content
        except requests.RequestException:
            pass
        time.sleep(min(30, .5 * 2**k))
    raise IOError(f'range request failed: {url} {off}')

class Fly:
    """URL, chunk tables and behaviour of one fly."""
    def __init__(s, name, asset):
        s.name, s.url = name, s3url(asset)
        f = h5py.File(remfile.File(s.url), 'r')
        s.ix, s.meta = {}, {}
        for p in (P_GREEN, R_GREEN):
            d, L = f[p], []
            d.id.chunk_iter(L.append)
            s.ix[p] = ({c.chunk_offset: (c.byte_offset, c.size) for c in L}, d.shape, d.chunks, d.dtype)
            st = f[p.rsplit('/', 1)[0] + '/starting_time']
            s.meta[p] = (float(st[()]), float(st.attrs['rate']))
        s.scan_line_rate = float(f[R_GREEN.rsplit('/', 1)[0]].attrs['scan_line_rate'])
        s.anat_rate = float(f['acquisition/TwoPhotonSeriesAnatomicalGreen/starting_time'].attrs['rate'])
        s.lab = f[FICTRAC + '/data'][:]
        s.lab_attrs = {k: f[FICTRAC + '/data'].attrs[k] for k in ('unit', 'conversion')}
        s.heading = f['processing/behavior/FicTrac/SpatialSeriesAnimalHeading/data'][:, 0]
        s.subject = f['general/subject/subject_id'][()].decode()
        s.fwd = savgol_filter(s.lab[:, 1], 25, 3) * FPS * BALL_R          # mm/s
        s.rot = savgol_filter(s.lab[:, 2], 25, 3) * FPS * 180 / np.pi     # deg/s
    def chunk(s, path, offset):
        ix, _, ch, dt = s.ix[path]
        b, n = ix[offset]
        return get_range(s.url, b, n)
    def decode(s, path, raw):
        _, _, ch, dt = s.ix[path]
        return np.frombuffer(isal_zlib.decompress(raw), dt).reshape(ch)

def _fly(args):
    return Fly(*args)

def load_flies():
    """One process per fly, because h5py holds one lock while it walks the chunk tables over the network."""
    a = assets()
    with ProcessPoolExecutor(9) as ex:
        return list(ex.map(_fly, [(k, a[k]) for k in FLIES]))

# ---------------------------------------------------------------- where each registered voxel was imaged
def match_depth(fly, nframes=152):
    """Map from registered voxel (2 um grid) to raw voxel, from the activity itself.

    The files hold no slice time stamps and no warp, and the registered planes cut across the imaging
    planes. The registered movie is an interpolated copy of the raw one, so the frame-to-frame noise of a
    registered voxel matches that of the raw voxel it came from. For a grid of registered points, the raw
    voxel with the highest correlation over the first 152 volumes is found, and an affine map is fitted.
    Returns the 3 x 4 map, a quality summary, and the mean raw image of those volumes."""
    def prep(m):                                 # frame differences, 3 x 3 mean, unit norm in time
        m = np.diff(m, axis=0)
        for i in range(len(m)):
            m[i] = uniform_filter(m[i], 3)
        m -= m.mean(0); n = np.sqrt((m**2).sum(0)); n[n == 0] = np.inf
        return m / n
    zs = list(range(5, 90, 8))
    with ThreadPoolExecutor(24) as ex:
        a = list(ex.map(lambda o: fly.decode(P_GREEN, fly.chunk(P_GREEN, o))[..., 0], [(t, 0, 0, z) for z in zs for t in (0, 54, 108)]))
        def raw_plane(z):
            m = fly.decode(R_GREEN, fly.chunk(R_GREEN, (0, 0, 0, z)))[..., 0].astype('f4')
            return m.mean(0), prep(m)[:, ::2, ::2].copy()       # every second pixel is enough for the search
        g = [raw_plane(z) for z in range(49)]
    mean = np.stack([q[0] for q in g], -1)
    raw = np.stack([q[1] for q in g], -1).reshape(nframes - 1, -1); del g
    pts = np.array([(x, y, i) for x in range(20, 300, 20) for y in range(15, 140, 15) for i in range(len(zs))])
    reg = np.stack([prep(np.concatenate(a[3*i:3*i+3])[:nframes].astype('f4')) for i in range(len(zs))], -1)
    S = reg[:, pts[:, 0], pts[:, 1], pts[:, 2]]; del reg, a
    ok = (S**2).sum(0) > .5
    C, I = np.zeros(len(pts)), np.zeros((len(pts), 3))
    for i in range(0, len(pts), 100):
        c = S[:, i:i+100].T @ raw; j = c.argmax(1)
        C[i:i+100] = c.max(1); I[i:i+100] = np.stack(np.unravel_index(j, (128, 64, 49)), 1) * [2, 2, 1]
    X = np.c_[pts[:, :2], np.array(zs)[pts[:, 2]], np.ones(len(pts))]
    good = ok & (C > .6)
    for it in range(12):
        B = np.linalg.lstsq(X[good], I[good], rcond=None)[0]; e = np.abs(X @ B - I)
        good = ok & (C > .55) & (e < np.maximum([8, 8, 4], np.array([60, 40, 20]) * .6**it)).all(1)
    return B.T, dict(points=int(ok.sum()), used=int(good.sum()), sd=(X @ B - I)[good].std(0)), mean

def match_all(flies, workers=4):
    with threadpool_limits(1):
        with ProcessPoolExecutor(workers) as ex: return list(ex.map(match_depth, flies))

def mean_brain(depth):
    """Mean GCaMP image in the registered space, and a mask of it (Otsu's threshold, largest piece, filled).

    ASSUMPTION. The paper does not define its brain volume. Otsu's threshold is a standard one."""
    from scipy.ndimage import affine_transform, binary_fill_holes
    m = np.zeros(SHAPE, 'f4')
    for B, q, img in depth:
        w = affine_transform(gaussian_filter(img, (.7, .7, .4)), B[:, :3], B[:, 3], output_shape=SHAPE, order=1)
        m += (w - np.percentile(w[w > 0], 1)) / (np.percentile(w, 99) - np.percentile(w[w > 0], 1))
    m /= len(depth)
    b = gaussian_filter(m, 1.0); h, e = np.histogram(b, 256); c = (e[1:] + e[:-1]) / 2
    w, mu = np.cumsum(h), np.cumsum(h * c); T = w[-1]
    th = c[((mu[-1] * w / T - mu)**2 / (w * (T - w) + 1e-9)).argmax()]
    lab, _ = cc_label(b > th)
    return m, binary_fill_holes(lab == np.bincount(lab.ravel())[1:].argmax() + 1), th

# ---------------------------------------------------------------- behaviour at imaging times
def frame_time(fly):
    """Seconds between two planes of a volume, from the two scans' rates and the line rate.

    ASSUMPTION. The files give no slice times. A frame lasts (lines / line rate + a), a volume lasts
    (planes x frame + b), and a and b are taken to be the same for the functional (128 lines, 49 planes) and
    the anatomical scan (512 lines, 241 planes). The other reading spreads the planes evenly over the volume."""
    r = fly.scan_line_rate
    f, g = 1 / fly.meta[R_GREEN][1] - 49 * 128 / r, 1 / fly.anat_rate - 241 * 512 / r
    a = (g - f) / (241 - 49)
    return 128 / r + a, 1 / fly.meta[R_GREEN][1] / 49, f - 49 * a

def at(trace, t, scale=1.0):
    """Linear interpolation of a 50 Hz trace at times t; 0 outside the recording, as in the code."""
    i = t * FPS; k = np.floor(i).astype(int); w = i - k
    ok = (k >= 0) & (k < len(trace) - 1); k = np.where(ok, k, 0)
    return np.where(ok, (1 - w) * trace[k] + w * trace[k + 1], 0)

def acceleration(vel):
    """code, correlation_analysis.py: difference of the velocity at 10 ms, Savitzky-Golay 25 samples, order 3."""
    h = at(vel, np.arange(0, 1800, .01)); a = np.append(savgol_filter(np.diff(h), 25, 3), 0)
    return a[::2]                                             # back to 50 Hz (STANDARD: only to share the interpolation)

THR_F, THR_R = 1.8, 60.0                                      # movement threshold (Figure 5B legend)
LAGS = np.arange(-5.0, 5.56, .02)                             # 500 steps of the paper, plus room to shift by slice time
KF = ['fwd', 'zpos', 'zneg', 'fwd0', 'zpos0', 'zneg0', 'fwdI', 'zposI', 'znegI', 'accF', 'decF', 'accZ', 'decZ']
KI = ['Y', 'fwd', 'zpos', 'zneg', 'Ya', 'Ya_pos', 'Wa', 'Wb', 'Wc', 'one']
ILAG = np.arange(28) * .02

def behaviours(fly, t):
    """Every behaviour variable at times t. Velocities are clipped after interpolation (code)."""
    y, z = at(fly.fwd, t), at(fly.rot, t)
    ya, za = at(acceleration(fly.fwd), t), at(acceleration(fly.rot), t)
    p = lambda v: np.clip(v, 0, None)
    d = dict(Y=y, fwd=p(y), zpos=p(z), zneg=p(-z), Ya=ya, Ya_pos=p(ya), accF=p(ya), decF=p(-ya), accZ=p(za), decZ=p(-za))
    for k, th in (('fwd', THR_F), ('zpos', THR_R), ('zneg', THR_R)):
        on = d[k] > th; d[k + '0'] = d[k] * on; d[k + 'I'] = on.astype(float)
    sy, sz = fly.sd                                                   # per fly, as in the code
    d['Wa'] = (np.abs(y) / sy > .2).astype(float)                     # the code as it runs
    d['Wb'] = (np.hypot(y / sy, z / sz) > .2).astype(float)           # what it seems to intend
    d['Wc'] = ((np.abs(y) > THR_F) | (np.abs(z) > THR_R)).astype(float)   # the movement threshold of Figure 5B
    d['one'] = np.ones_like(y)
    return d

class Behaviour:
    """XF[k, lag, volume over flies] for the filters, XI[k, lag, volume] for instantaneous measures."""
    def __init__(s, flies):
        n = NT * len(flies)
        s.XF = np.zeros((len(KF), len(LAGS), n), 'f4'); s.XI = np.zeros((len(KI), len(ILAG), n), 'f4')
        s.dt = [frame_time(f) for f in flies]; s.sd = []
        for i, f in enumerate(flies):
            t = np.arange(NT) / f.meta[R_GREEN][1]; sl = slice(i * NT, (i + 1) * NT)
            f.sd = (at(f.fwd, t).std(), at(f.rot, t).std()); s.sd.append(f.sd)
            d = behaviours(f, t[None] + LAGS[:, None])
            for j, k in enumerate(KF): s.XF[j, :, sl] = d[k]
            d = behaviours(f, t[None] + ILAG[:, None])
            for j, k in enumerate(KI): s.XI[j, :, sl] = d[k]
        s.on = {k: float(s.XF[KF.index(k + '0')].sum() / s.XF[KF.index(k + 'I')].sum()) for k in ('fwd', 'zpos', 'zneg')}   # mean above the threshold
        nf = len(flies); x = s.XI.reshape(len(KI), len(ILAG), nf, NT)
        s.G = np.einsum('alft,blft->flab', x, x, dtype='f8', optimize=True)       # second moments per fly and lag

# ---------------------------------------------------------------- linear models
WALK = ('Wa', 'Wb', 'Wc')                                 # definitions of walking (behaviours, above)
ALPHAS = (0.1, 1.0, 10.0)                                 # scikit-learn's RidgeCV defaults, as in the code
MODELS = {'all': (0, 1, 2, 3), 'fwd': (0,), 'zpos': (1,), 'zneg': (2,), 'walk': (3,),
          'no_fwd': (1, 2, 3), 'no_zpos': (0, 2, 3), 'no_zneg': (0, 1, 3), 'no_walk': (0, 1, 2)}

def glm_scores(Gf, cf, sf, qf, n=NT):
    """R (square root of R2, 0 where R2 < 0) of every model, from second moments.

    Gf (c, fly, 5, 5) moments of fwd, zpos, zneg, walking and 1; cf (c, fly, 5) their products with the
    activity; sf, qf (c, fly) its sum and sum of squares. Returns three accuracies: fitted data (the code);
    leave one time point out, by generalised cross-validation (the closed form of leave-one-out with the mean
    leverage; 5 parameters against 30456 points); leave one fly out. The intercept is not penalised. The
    penalty is the one of 0.1, 1 and 10 with the least leave-one-out error."""
    nf = Gf.shape[1]; N = n * nf; out = {}
    G, c, s, q = Gf.sum(1), cf.sum(1), sf.sum(1), qf.sum(1); sst = q - s**2 / N
    def solve(G, c, ix, a):
        ix = list(ix) + [4]; g = G[:, ix][:, :, ix].copy(); k = len(ix)
        g[:, range(k - 1), range(k - 1)] += a
        return np.linalg.solve(g, c[:, ix][..., None])[..., 0], ix
    def sse(G, c, q, b, ix):
        return q - 2 * (b * c[:, ix]).sum(1) + np.einsum('ci,cij,cj->c', b, G[:, ix][:, :, ix], b)
    for m, ix in MODELS.items():
        E = []
        for a in ALPHAS:
            b, jx = solve(G, c, ix, a); E.append(sse(G, c, q, b, jx))
        E = np.array(E); k = E.argmin(0); e = E.min(0); p = len(ix) + 1
        eg = e / (1 - p / N)**2
        ef = np.zeros(len(G))
        for f in range(nf):
            b, jx = solve(G - Gf[:, f], c - cf[:, f], ix, 1.0); ef += sse(Gf[:, f], cf[:, f], qf[:, f], b, jx)
        r2 = 1 - np.stack([e, eg, ef]) / np.maximum(sst, 1e-9)
        out[m] = r2
    return out

def unique(r2):
    """Unique contribution of each variable: R of the full model minus R without it (Methods)."""
    R = {k: np.sqrt(np.clip(v, 0, None)) for k, v in r2.items()}
    return np.stack([R['all'] - R['no_' + k] for k in ('fwd', 'zpos', 'zneg', 'walk')], -1), \
           np.stack([R[k] for k in ('fwd', 'zpos', 'zneg', 'walk')], -1)

# ---------------------------------------------------------------- the single pass over the movies
class Pass:
    """Reads the nine registered movies, plane by plane, and keeps only reduced measures.

    Every second 2 um plane is used (4 um apart). The paper's planes are 5 um apart, so the movie, which was
    interpolated from those, is sampled more finely than it was imaged. Ward clustering runs over the
    pixels of the working mask (the code: over the whole plane, background included), with 2000 per
    plane kept as a density: the number is 2000 times the share of the plane inside the mask. It runs on a random projection of each pixel's 30456 samples to `dim` numbers, which
    keeps the squared distances Ward uses to about sqrt(2/dim), 12%. The projection is drawn from the claim's seed."""
    def __init__(s, flies, depth, beh, mask, keep3d=None, dim=128, ncl=2000, seed=0, threads=4):
        s.F, s.B, s.mask, s.k3, s.dim, s.ncl, s.th = flies, beh, mask, keep3d, dim, ncl, threads
        rng = np.random.default_rng(seed); s.n = NT * len(flies)
        s.R = (rng.standard_normal((s.n, dim)) / np.sqrt(dim)).astype('f4')
        g = np.stack(list(np.meshgrid(*[np.arange(k) for k in SHAPE], indexing='ij')) + [np.ones(SHAPE)], -1).astype('f4')
        s.src = np.stack([np.clip(g @ d[0][2].astype('f4'), 0, 48) for d in depth])       # original plane, per fly
        s.dtf = np.array([d[0] for d in beh.dt])
        s.lag = np.clip(np.rint(s.src * s.dtf[:, None, None, None] / .02), 0, 27).astype('i1')
        s.pool = ThreadPoolExecutor(48); s.cpu = ThreadPoolExecutor(threads)
        s.vox, s.sup = {}, []
        from sklearn.feature_extraction.image import grid_to_graph
        s.graph = grid_to_graph
    def fetch(s, zs):
        return {(z, i, t): s.pool.submit(f.chunk, P_GREEN, (t, 0, 0, z)) for z in zs for i, f in enumerate(s.F) for t in range(0, NT, 54)}
    def load(s, zs, fut):
        ix = {z: np.flatnonzero(s.mask[:, :, z].ravel()) for z in zs}
        B = {z: np.empty((s.n, len(ix[z])), 'f2') for z in zs}
        px = np.flatnonzero(s.mask[:, :, zs].any(2).ravel()); proj = np.zeros((len(s.F), len(px), s.dim), 'f4'); locks = [threading.Lock() for _ in s.F]
        wait, nxt = {}, {(z, i): 0 for z in zs for i in range(len(s.F))}      # chunks are added in order of time, whatever order they arrive in, so that rounding and the clusters repeat
        p3 = {z: np.zeros((len(s.F), s.k3[:, :, z].sum(), s.dim), 'f4') for z in zs} if s.k3 is not None else {}
        k3 = {z: s.k3[:, :, z].ravel()[px] for z in p3}
        def one(k):
            z, i, t = k; a = s.F[i].decode(P_GREEN, fut.pop(k).result()); m = min(54, NT - t)
            a = np.nan_to_num(a[:m].reshape(m, -1)); r = slice(i * NT + t, i * NT + t + m)
            B[z][r] = a[:, ix[z]]
            q = a[:, px].T @ s.R[r]
            with locks[i]:
                wait[z, i, t] = q
                while (z, i, nxt[z, i]) in wait:
                    q = wait.pop((z, i, nxt[z, i])); nxt[z, i] += 54
                    proj[i] += q / len(zs)
                    if z in p3: p3[z][i] += q[k3[z]]
        with threadpool_limits(1):
            list(s.cpu.map(one, list(fut)))
        return ix, B, px, proj, p3
    def voxels(s, z, ix, B):
        """per fly: sums, sums of squares, and products with behaviour at the voxel's own imaging time"""
        nf = len(s.F); K = [KI.index(k) for k in ('Y', 'fwd', 'zpos', 'zneg')]
        lg = s.lag[:, :, :, z].reshape(nf, -1)[:, ix]; out = np.zeros((6, nf, len(ix)), 'f4')
        def blk(j):
            b = B[:, j:j+1500].astype('f4')
            for i in range(nf):
                y = b[i*NT:(i+1)*NT]; out[0, i, j:j+1500] = y.sum(0); out[1, i, j:j+1500] = (y * y).sum(0)
                l = lg[i, j:j+1500]; u = np.unique(l)
                c = np.tensordot(s.B.XI[K][:, u, i*NT:(i+1)*NT], y, (2, 0))           # beh, lag, voxel
                out[2:, i, j:j+1500] = c[:, np.searchsorted(u, l), np.arange(len(l))]
        list(s.cpu.map(blk, range(0, len(ix), 1500)))
        return out
    def supervoxels(s, zs, ix, B, px, proj):
        from sklearn.cluster import AgglomerativeClustering
        nf = len(s.F)
        m2 = np.zeros(SHAPE[:2], bool); m2.ravel()[px] = True; ncl = max(2, round(s.ncl * m2.mean()))
        lab = np.full(m2.size, -1); lab[px] = AgglomerativeClustering(ncl, linkage='ward', connectivity=s.graph(*SHAPE[:2], mask=m2[..., None])).fit_predict(proj.sum(0))
        l2 = np.concatenate([lab[ix[z]] for z in zs]); src = np.concatenate([s.src[:, :, :, z].reshape(nf, -1)[:, ix[z]] for z in zs], 1)
        nin = np.bincount(l2, minlength=ncl); full = np.bincount(lab[px], minlength=ncl) * len(zs)
        keep = np.flatnonzero(nin > .5 * full); o = np.argsort(l2, kind='stable'); st = np.r_[0, np.cumsum(nin)]
        A = np.empty((len(keep), s.n), 'f4'); off = [0, len(ix[zs[0]])]
        def mean(j):
            for c in range(j, min(j + 25, len(keep))):
                v = o[st[keep[c]]:st[keep[c]+1]]; a = v[v < off[1]]; b = v[v >= off[1]] - off[1]; m = np.zeros(s.n, 'f4')
                if len(a): m += B[zs[0]][:, a].astype('f4').sum(1)
                if len(b): m += B[zs[1]][:, b].astype('f4').sum(1)
                A[c] = m / len(v)
        list(s.cpu.map(mean, range(0, len(keep), 25)))
        z0 = np.array([[np.median(src[i, o[st[c]:st[c+1]]]) for c in keep] for i in range(nf)])      # original plane (code: median)
        xy = np.stack(np.unravel_index(np.concatenate([ix[z] for z in zs]), SHAPE[:2]), 1)
        zz = np.concatenate([np.full(len(ix[z]), z) for z in zs])
        cen = np.stack([np.bincount(l2, w, ncl)[keep] / nin[keep] for w in (xy[:, 0], xy[:, 1], zz)], 1)
        A3 = A.reshape(len(keep), nf, NT); sf, qf = A3.sum(2, dtype='f8'), (A3**2).sum(2, dtype='f8')
        lg = np.clip(np.rint(z0 * s.dtf[:, None] / .02), 0, 27).astype(int)                        # fly, cluster
        ci = np.empty((len(keep), nf, len(KI)), 'f8')
        for i in range(nf):
            c = np.tensordot(A3[:, i], s.B.XI[:, :, i*NT:(i+1)*NT], (1, 2)); ci[:, i] = c[np.arange(len(keep)), :, lg[i]]
        # filters, one product per fly, then shifted by the plane's time within the volume
        nl = 500; H = np.zeros((2, len(keep), len(KF), nl), 'f4'); L = s.B.XF.shape[1]
        for i in range(nf):
            r = (A3[:, i] @ s.B.XF[:, :, i*NT:(i+1)*NT].reshape(-1, NT).T).reshape(len(keep), len(KF), L)
            for v in (0, 1):                                                                        # two readings of the slice times
                d = z0[i] * s.B.dt[i][v] / .02; k = np.floor(d).astype(int); w = (d - k)[:, None, None].astype('f4')
                g = k[:, None] + np.arange(nl)[None]
                H[v] += (1 - w) * np.take_along_axis(r, g[:, None], 2) + w * np.take_along_axis(r, g[:, None] + 1, 2)
        return dict(z=zs, lab=lab.astype('i2'), keep=keep, n=nin[keep], cen=cen, z0=z0, s=sf, q=qf, ci=ci, lg=lg.T, H=H[0], H1=H[1, :, :3]), A

    def run(s, planes=None, log=print):
        """All planes. Returns voxel sums {z: (pixel index, array)}, supervoxel records, and the mean activity of the
        functional regions (unique contribution of fwd, zpos, zneg at or above 0.01), under each definition of walking
        (WALK) and each accuracy of glm_scores: reg[walking, accuracy, region, time]."""
        Z = planes or [z for z in range(0, SHAPE[2], 2) if s.mask[:, :, z].any()]
        pairs = [(z,) for z in Z]; t0 = time.time(); nf = len(s.F)
        s.reg = np.zeros((3, 3, 3, s.n)); s.regn = np.zeros((3, 3, 3)); s.regz = np.zeros((3, 3, 3, nf)); s.p3 = {}
        nxt = s.fetch(pairs[0])
        for j, zs in enumerate(pairs):
            fut = nxt; ix, B, px, proj, p3 = s.load(zs, fut)
            nxt = s.fetch(pairs[j+1]) if j + 1 < len(pairs) else None
            for z in zs: s.vox[z] = (ix[z], s.voxels(z, ix[z], B[z]))
            for z in p3: s.p3[z] = p3[z].astype('f2')
            r, A = s.supervoxels(zs, ix, B, px, proj); del B, proj
            r['r2'] = {w: glm_scores(*glm_moments(s.B, r, w)) for w in WALK}
            for i, k in enumerate(WALK):
                u, _ = unique(r['r2'][k])                                       # accuracy, supervoxel, variable
                w = r['n'][:, None] * (u[:, :, :3] >= .01).transpose(1, 0, 2).reshape(len(A), 9).astype(float)
                s.reg[i] += (w.T.astype('f4') @ A).reshape(3, 3, -1); s.regn[i] += w.sum(0).reshape(3, 3); s.regz[i] += (w.T @ r['z0'].T).reshape(3, 3, nf)
            s.sup.append(r); del A
            if j % 5 == 0: log(f'plane {zs[0]}: {len(r["keep"])} supervoxels, {time.time()-t0:.0f} s', flush=True)
        s.pool.shutdown(); s.cpu.shutdown()
        s.reg /= np.maximum(s.regn, 1)[..., None]; s.regz /= np.maximum(s.regn, 1)[..., None]
        return s

def glm_moments(beh, r, walk):
    """Second moments for glm_scores. Velocities are divided by their standard deviation per fly (code)."""
    J = [KI.index(k) for k in ('fwd', 'zpos', 'zneg', walk, 'one')]; nf = len(beh.sd)
    sc = np.array([[1 / a, 1 / b, 1 / b, 1, 1] for a, b in beh.sd])                   # fly, variable
    f = np.arange(nf)[None]
    G = beh.G[:, :, J][:, :, :, J][f, r['lg']] * sc[None, :, :, None] * sc[None, :, None, :]
    c = r['ci'][:, :, J] * sc[None]
    return G, c, r['s'], r['q']

# ---------------------------------------------------------------- correlations from the sums
def pearson(c, s, q, bs, bq, n):
    """r from products c, activity sums s, q and behaviour sums bs, bq, over n samples."""
    d = (q - s**2 / n) * (bq - bs**2 / n)
    return np.where(d > 0, (c - s * bs / n) / np.sqrt(np.where(d > 0, d, 1)), 0)

def p_to_r(p, n):
    """|r| at which the two-sided p of a Pearson correlation is p (scipy.stats.pearsonr, as in the code)."""
    from scipy.stats import t
    x = t.isf(p / 2, n - 2); return x / np.sqrt(n - 2 + x * x)

VB = ('Y', 'fwd', 'zpos', 'zneg')
class Maps:
    """Voxel correlation maps on the planes read: r[name] (X, Y, plane), and rf[name] per fly (fly, X, Y, plane)."""
    def __init__(s, P, beh):
        s.z = np.array(sorted(P.vox)); nf = len(beh.sd); sh = (SHAPE[0], SHAPE[1], len(s.z)); one = KI.index('one')
        s.r = {k: np.zeros(sh, 'f4') for k in VB}; s.rf = {k: np.zeros((nf,) + sh, 'f4') for k in VB}
        f = np.arange(nf)[:, None]
        for j, z in enumerate(s.z):
            ix, v = P.vox[z]; v = v.astype('f8'); lg = P.lag[:, :, :, z].reshape(nf, -1)[:, ix]
            for b, k in enumerate(VB):
                i = KI.index(k); bs, bq = beh.G[f, lg, i, one], beh.G[f, lg, i, i]
                a = s.r[k][:, :, j].copy().ravel(); a[ix] = pearson(v[2+b].sum(0), v[0].sum(0), v[1].sum(0), bs.sum(0), bq.sum(0), NT * nf)
                s.r[k][:, :, j] = a.reshape(sh[:2])
                g = np.zeros((nf, a.size), 'f4'); g[:, ix] = pearson(v[2+b], v[0], v[1], bs, bq, NT); s.rf[k][:, :, :, j] = g.reshape((nf,) + sh[:2])

class Super:
    """All supervoxels as flat arrays."""
    def __init__(s, sup, beh, slim=True):
        cat = lambda k: np.concatenate([r[k] for r in sup])
        s.n, s.cen, s.s, s.q, s.ci, s.lg, s.H, s.H1 = map(cat, ('n', 'cen', 's', 'q', 'ci', 'lg', 'H', 'H1'))
        s.z0 = np.concatenate([r['z0'].T for r in sup])
        s.plane = np.concatenate([np.full(len(r['keep']), r['z'][0]) for r in sup])
        s.vol = {}; o = 0                                       # pixel -> supervoxel, per plane
        for r in sup:
            m = np.full(r['lab'].max() + 2, -1); m[r['keep']] = np.arange(len(r['keep'])) + o; o += len(r['keep'])
            s.vol[r['z'][0]] = m[r['lab']].reshape(SHAPE[:2])
        s.r2 = {w: {m: np.concatenate([r['r2'][w][m] for r in sup], 1) for m in MODELS} for w in ('Wa', 'Wb', 'Wc')}
        nf = len(beh.sd); f = np.arange(nf)[None]; one = KI.index('one'); s.r = {}
        for k in KI[:6]:
            i = KI.index(k)
            s.r[k] = pearson(s.ci[:, :, i].sum(1), s.s.sum(1), s.q.sum(1), beh.G[f, s.lg, i, one].sum(1), beh.G[f, s.lg, i, i].sum(1), NT * nf)
    def paint(s, v, planes, fill=0.0):
        """A value per supervoxel, as a volume on the planes read."""
        w = np.append(np.asarray(v, float), fill); return np.stack([w[s.vol[z]] for z in planes], -1)
    def labels(s, vol):
        """The label most of a supervoxel's pixels carry (0 when none), and the share of its pixels with it."""
        out, share = np.zeros(len(s.n), int), np.zeros(len(s.n))
        for z, ix in s.vol.items():
            k = ix.ravel() >= 0; a, b = ix.ravel()[k], vol[:, :, z].ravel()[k].astype(int)
            u, c = np.unique(a * 128 + b, return_counts=True); o = np.argsort(c, kind='stable')
            out[u[o] // 128] = u[o] % 128; share[u[o] // 128] = c[o] / s.n[u[o] // 128]
        return out, share

# ---------------------------------------------------------------- which way is a turn?
def video_yaw(name, mbytes=5, nmax=600):
    """Sideways motion of the ball in the raw camera video, against the stored yaw.

    The first megabytes of the fly's FicTrac video are decoded in memory. The shift of the middle of the ball from
    frame to frame is the peak of the phase correlation. The camera looks at the ball from the side, so when the
    near surface moves to the right of the image the ball turns counter-clockwise seen from above, and a fly on
    top of it is turning clockwise, to its right (if the image is not mirrored). Returns the shift in units of two pixels."""
    import av, io
    r = requests.get(f'https://api.dandiarchive.org/api/dandisets/{DANDISET}/versions/{VERSION}/assets/', params={'page_size': 200}, timeout=60).json()['results']
    a = [x for x in r if f'fly-{name}' in x['path'] and x['path'].endswith('.avi')][0]
    raw = get_range(s3url(a['asset_id']), 0, int(mbytes * 1e6)); fr = []
    try:
        for f in av.open(io.BytesIO(raw)).decode(video=0):
            fr.append(f.to_ndarray(format='gray')[230:500:2, 180:460:2].astype('f4'))
            if len(fr) == nmax: break
    except av.error.FFmpegError: pass
    fr = np.array(fr); w = np.hanning(fr.shape[1])[:, None] * np.hanning(fr.shape[2])[None]
    F = np.fft.rfft2((fr - fr.mean((1, 2), keepdims=True)) * w); X = F[1:] * np.conj(F[:-1]); X /= np.abs(X) + 1e-6
    c = np.fft.irfft2(X, s=fr.shape[1:]); j = c.reshape(len(c), -1).argmax(1) % fr.shape[2]
    return np.r_[0, np.where(j > fr.shape[2] // 2, j - fr.shape[2], j)]

# ---------------------------------------------------------------- temporal filters
TIME = -LAGS[:500][::-1]                                      # s; negative: the activity comes first
_x = np.arange(50); GCAMP = (1 - np.exp(-_x / 4)) * np.exp(-_x / 8)        # impulse response in 20 ms steps (code; sign as in the code)

RATE = 1.8797144377676087                                     # volumes per s, starting_time.rate of all nine files (checked in the notebook)

def notch_gain(f, Q, f0):
    """Gain at frequency f of the notch run forwards and backwards, as in clean."""
    from scipy.signal import iirnotch, freqz
    return float(np.abs(freqz(*iirnotch(f0, Q, FPS), worN=[f], fs=FPS)[1][0])**2)

def clean(H, Q=30, deconv=True, f0=RATE):
    """Filters (..., 500 lags) as the paper cleans them: notch, time flipped to run forwards, least squares
    deconvolution, Gaussian of 3 steps, first and last 5 samples set to the next one (code, deconvolution.py).
    The notch removes "a power peak in the frequency spectrum at exactly the volume imaging rate (1.8 Hz)" (Methods,
    Cross-Correlation Analysis). ASSUMPTION. That rate is 1.8797 Hz in the files, so the notch is put there; 1.8 Hz as
    printed is a variant. The code does not define its notch, and Q, its quality factor, is given nowhere. Returned
    in the order of TIME."""
    from scipy.signal import iirnotch, filtfilt
    from scipy.linalg import toeplitz
    from scipy.ndimage import gaussian_filter1d
    h = filtfilt(*iirnotch(f0, Q, FPS), H, axis=-1) if Q else np.asarray(H, float)
    h = h[..., ::-1]
    if deconv:
        T = toeplitz(np.r_[GCAMP, np.zeros(450)], np.zeros(500))
        h = gaussian_filter1d(h @ np.linalg.pinv(T).T, 3, axis=-1)
        h[..., :5] = h[..., 5:6]; h[..., -5:] = h[..., -6:-5]
    return h.astype('f4')

def width(h):
    """Full width at half maximum around the peak, in s (nan when a side does not fall to half inside the window)."""
    n, L = h.shape; k = h.argmax(1); half = h[np.arange(n), k] / 2; below = h < half[:, None]; j = np.arange(L)[None]
    a = np.where(below & (j < k[:, None]), j, -1).max(1); b = np.where(below & (j > k[:, None]), j, L).min(1)
    return np.where((a >= 0) & (b < L), (b - a - 1) * .02, np.nan)

def wmedian(v, w, q=.5):
    o = np.argsort(v); c = np.cumsum(w[o]); return v[o][np.searchsorted(c, q * c[-1])]

def mode(v, w):
    """Mode of a weighted Gaussian kernel density (Scott's rule), on the 20 ms grid."""
    from scipy.stats import gaussian_kde
    if len(v) < 3 or np.ptp(v) == 0: return float(np.median(v))
    return TIME[gaussian_kde(v, weights=w)(TIME).argmax()]

# ---------------------------------------------------------------- 5000 three-dimensional clusters of one fly
def ward3(args):
    """Ward clustering with a 3D spatial constraint of one fly's hemibrain voxels, on the random projections kept by Pass."""
    import warnings; warnings.filterwarnings('ignore')
    from sklearn.cluster import AgglomerativeClustering
    from sklearn.feature_extraction.image import grid_to_graph
    X, k, n = args
    with threadpool_limits(1):
        return AgglomerativeClustering(n, linkage='ward', connectivity=grid_to_graph(*k.shape, mask=k)).fit_predict(X.astype('f4')).astype('i2')

def cluster_flies(p3, k3, n=5000, workers=3):
    """{fly index: label per voxel}, voxels in the order of k3[:, :, planes]."""
    z = sorted(p3); k = k3[:, :, z]; o = np.zeros(k.shape, int); o[k] = np.arange(k.sum())
    def X(i):
        x = np.empty((k.sum(), p3[z[0]].shape[2]), 'f2')
        for j, a in enumerate(z): x[o[:, :, j][k[:, :, j]]] = p3[a][i]
        return x
    nf = p3[z[0]].shape[0]
    with ProcessPoolExecutor(workers) as ex:
        return k, z, list(ex.map(ward3, ((X(i), k, n) for i in range(nf))))
