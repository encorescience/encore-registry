"""Statistics for the claims of Ntoumanis et al. (2024). The letters are those of the shared methods in
the opening comment of claims/ntoumanis-2024.yaml, which cites the paper or its code for each.
"""
import zlib
import numpy as np
from scipy import stats as st

KEY = "ntoumanis-2024"
OFFSETS = (0, 1000, 2000, 3000, 4000)


def seed(claim, k=0):
    return zlib.crc32(f"{KEY}/{claim}".encode()) + k


def bh(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = np.minimum.accumulate((p[o]*len(p)/np.arange(1, len(p) + 1))[::-1])[::-1]
    out = np.empty(len(p)); out[o] = np.minimum(q, 1)
    return out


def holm(p):
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = np.maximum.accumulate(p[o]*(len(p) - np.arange(len(p))))
    out = np.empty(len(p)); out[o] = np.minimum(q, 1)
    return out


# ---- D, E: temporal intersubject correlation
def pairwise(ts):
    """ts [subject, time, roi] -> Pearson matrices [roi, subject, subject]."""
    z = ts - ts.mean(1, keepdims=True)
    z = z/np.linalg.norm(z, axis=1, keepdims=True)
    return np.einsum("itr,jtr->rij", z, z, optimize=True)


def fisher(R):
    """Fisher z with the diagonal set to 0, so that it drops out of the sums below."""
    Z = np.arctanh(np.clip(R, -0.999999, 0.999999))
    i = np.arange(Z.shape[-1])
    Z[..., i, i] = 0
    return Z


def pair_mean(Z, C):
    """Mean of Z over pairs, weighted by the counts C [draw, subject]: [roi, draw]. A pair of one
    participant with itself has weight 0."""
    num = np.stack([((C @ z)*C).sum(1) for z in Z.astype(float)])
    den = C.sum(1)**2 - (C**2).sum(1)
    return num/den


def isc_bootstrap(R, rng, n=10000):
    """Whole-sample ISC and its one-tailed bootstrap P (D)."""
    Z, N = fisher(R), R.shape[-1]
    obs = np.tanh(pair_mean(Z, np.ones((1, N))))[:, 0]
    C = rng.multinomial(N, np.ones(N)/N, size=n).astype(float)
    boot = np.tanh(pair_mean(Z, C))
    return obs, (1 + (boot - obs[:, None] >= obs[:, None]).sum(1))/(n + 1)


def group_null(R, persuaded, rng, n=10000):
    """ISC of the unpersuaded minus the persuaded pairs, and the same under n permutations of the group
    labels: the difference [roi], the null [roi, n], and the ISC of each group."""
    Z, g = fisher(R), np.asarray(persuaded, float)
    m = lambda C: np.tanh(pair_mean(Z, C))
    u, p = m(1 - g[None])[:, 0], m(g[None])[:, 0]
    G = np.stack([rng.permutation(g) for _ in range(n)])
    return u - p, m(1 - G) - m(G), u, p


def isc_groups(R, persuaded, rng, n=10000):
    """The group difference and its two-tailed subject-wise permutation P (D)."""
    d, null, u, p = group_null(R, persuaded, rng, n)
    return d, (1 + (np.abs(null) >= np.abs(d)[:, None] - 1e-12).sum(1))/(n + 1), u, p


def subject_isc(R):
    """Median of each participant's correlations with all others (E): [roi, subject]."""
    R = R.copy()
    i = np.arange(R.shape[-1])
    R[..., i, i] = np.nan
    return np.nanmedian(R, axis=-1)


# ---- F: intersubject functional connectivity
def isfc(ts):
    """ts [subject, time, roi] of one group -> [subject, roi of the participant, roi of the others]."""
    z = lambda a: (a - a.mean(0))/np.linalg.norm(a - a.mean(0), axis=0)
    tot = ts.sum(0)
    return np.stack([z(x).T @ z((tot - x)/(len(ts) - 1)) for x in ts])


def isfc_tests(ts, persuaded):
    """t and P under F1, F2 and F3, unpersuaded minus persuaded. The group of each participant is the
    one the average is taken over (code, cells 32 to 34)."""
    U, P = isfc(ts[~persuaded]), isfc(ts[persuaded])
    k = ts.shape[2]
    t1, p1 = st.ttest_ind(U, P)
    pairs = [(i, j) for i in range(k) for j in range(i)]
    f2 = [st.ttest_ind(np.r_[U[:, i, j], U[:, j, i]], np.r_[P[:, i, j], P[:, j, i]]) for i, j in pairs]
    f3 = [st.ttest_ind((U[:, i, j] + U[:, j, i])/2, (P[:, i, j] + P[:, j, i])/2) for i, j in pairs]
    return dict(t1=t1, p1=p1, q1=bh(p1.ravel()).reshape(k, k), h1=holm(p1.ravel()).reshape(k, k),
                pairs=pairs, t2=np.array([a.statistic for a in f2]), q2=bh([a.pvalue for a in f2]),
                t3=np.array([a.statistic for a in f3]), q3=bh([a.pvalue for a in f3]),
                mean_u=U.mean(0), mean_p=P.mean(0))


# ---- G: intersubject representational similarity
def isrsa(R, behavior, rng, n=10000):
    """Spearman r over pairs of the ISC matrix R with a behavioural similarity matrix, and the share of
    permutations of participants whose r exceeds it (one-sided, G)."""
    N = len(R)
    i, j = np.tril_indices(N, -1)
    z = lambda a: (a - a.mean())/np.linalg.norm(a - a.mean())
    a = z(st.rankdata(R[i, j]))
    B = np.zeros((N, N))
    B[i, j] = B[j, i] = z(st.rankdata(behavior[i, j]))
    obs = a @ B[i, j]
    null = np.empty(n)
    for k in range(n):
        q = rng.permutation(N)
        null[k] = a @ B[q[i], q[j]]
    return obs, (null > obs).mean()


# ---- K: shared response model and spatial intersubject correlation
def srm(X, k=100, n_iter=10, rng=None, deterministic=False):
    """Shared response model (Chen et al. 2015), X [subject][voxel, time]; returns the maps W. EM as in
    BrainIAK for the probabilistic form, whose package needs MPI and a compiler (written again here).
    Every map lies in the span of its participant's data (at most T - 1 dimensions), so the fit runs on
    those coordinates, which gives the same maps faster."""
    U, Xr, V = [], [], np.array([x.shape[0] for x in X])
    T = X[0].shape[1]
    for x in X:
        x = x - x.mean(1, keepdims=True)
        e, v = np.linalg.eigh((x.T @ x).astype(np.float64))
        e, v = e[::-1][:T - 1], v[:, ::-1][:, :T - 1]
        q = np.sqrt(np.maximum(e, 1e-12))
        U.append((x @ v)/q)
        Xr.append(q[:, None]*v.T)
    X = np.stack(Xr)                                        # [subject, dimension, time]
    W = np.linalg.qr(rng.standard_normal((len(X), X.shape[1], k)))[0]
    lift = lambda W: [u @ w for u, w in zip(U, W)]
    project = lambda W: W.transpose(0, 2, 1) @ X            # [subject, k, time]

    def maps(S):
        u, _, v = np.linalg.svd(X @ S.T, full_matrices=False)
        return u @ v

    if deterministic:
        for _ in range(n_iter):
            W = maps(project(W).mean(0))
        return lift(W)
    tr = (X**2).sum((1, 2))
    rho2, Sig, Y = np.ones(len(X)), np.eye(k), project(W)
    for _ in range(n_iter):
        post = np.linalg.inv(np.linalg.inv(Sig) + np.eye(k)*(1/rho2).sum())
        S = post @ np.tensordot(1/rho2, Y, 1)
        W = maps(S)
        Y = project(W)
        Sig = post + S @ S.T/T
        rho2 = np.maximum((tr - 2*(Y*S).sum((1, 2)) + T*np.trace(Sig))/(T*V), 1e-6)
    return lift(W)


def align(X, k=100, rng=None, groups=None, deterministic=False, same_half=False):
    """Fit on each half of the window and apply to the other (Methods, Spatial ISC). X [subject, voxel,
    time]; returns [subject, k, time]. With `same_half`, also the maps applied to the half they were
    fitted on, which overfits and serves as a diagnosis. The first half has 104 TRs with 207 or 208
    volumes, as the Methods say, and 102 with 204."""
    N, _, T = X.shape
    h = (T + 1)//2
    out, inn = np.empty((N, k, T), np.float32), np.empty((N, k, T), np.float32)
    a, b = slice(0, h), slice(h, T)
    for g in ([np.ones(N, bool)] if groups is None else groups):
        ix = np.flatnonzero(g)
        for fit, app in ((a, b), (b, a)):
            W = srm([X[i][:, fit] for i in ix], k, rng=rng, deterministic=deterministic)
            for i, w in zip(ix, W):
                out[i][:, app] = w.T @ X[i][:, app]
                inn[i][:, fit] = w.T @ X[i][:, fit]
    return (out, inn) if same_half else out


def spatial_z(X):
    """X [subject, feature, time] -> Fisher z of the pattern correlation of each pair, per TR:
    [time, subject, subject], diagonal 0."""
    z = X - X.mean(1, keepdims=True)
    z = z/np.maximum(np.linalg.norm(z, axis=1, keepdims=True), 1e-12)
    z = np.ascontiguousarray(z.transpose(2, 0, 1))
    return fisher(z @ z.transpose(0, 2, 1))


def loo_spatial(X, persuaded, rng, n=5000):
    """K2: pattern correlation of each participant with the mean of the others of the group, averaged over
    TRs and participants: the unpersuaded minus the persuaded, and its two-tailed permutation P. The
    group means are formed again under every permutation, from the products between participants."""
    z = np.ascontiguousarray((X - X.mean(1, keepdims=True)).transpose(2, 0, 1)).astype(float)
    G = z @ z.transpose(0, 2, 1)                                       # [TR, subject, subject]
    g = np.asarray(persuaded, float)
    C = np.stack([g] + [rng.permutation(g) for _ in range(n)])

    def level(C):
        out = np.zeros(len(C))
        for q in G:
            own, A = np.diag(q), C @ q
            rest = (A*C).sum(1)[:, None] - 2*A + own                   # squared norm of the sum of the others
            r = (A - own)/np.sqrt(np.maximum(own*rest, 1e-12))
            out += (r*C).sum(1)/C.sum(1)
        return out/len(G)
    d = level(1 - C) - level(C)
    return d[0], (1 + (np.abs(d[1:]) >= abs(d[0]) - 1e-12).sum())/(n + 1)


# ---- B: behaviour
def rm_anova(Y):
    """One-way repeated measures ANOVA, Y [subject, condition]: F, dfs, P, generalized eta squared and
    the Greenhouse-Geisser epsilon with its P."""
    n, k = Y.shape
    m = Y.mean()
    ssc = n*((Y.mean(0) - m)**2).sum()
    sss = k*((Y.mean(1) - m)**2).sum()
    sse = ((Y - m)**2).sum() - ssc - sss
    d1, d2 = k - 1, (k - 1)*(n - 1)
    F = (ssc/d1)/(sse/d2)
    S = np.cov(Y.T)
    H = np.eye(k) - 1/k
    e = np.trace(H @ S @ H)**2/((k - 1)*((H @ S @ H)**2).sum())
    return dict(F=F, df=(d1, d2), p=st.f.sf(F, d1, d2), ges=ssc/(ssc + sss + sse), eps=e,
                p_gg=st.f.sf(F, d1*e, d2*e))
