"""Pairwise NBLAST (Costa et al. 2016, the paper's reference 90) between hemibrain skeletons, streamed from
gs://hemibrain/v1.2. The paper started from a finished matrix of all pairs, which it does not provide.

STANDARD choices, as in nat.nblast and navis: points about 1 um apart (here one skeleton node per 1 um cube), tangents
from the 5 nearest points, the FCWB scoring matrix (navis repository at the commit below), forward score divided by
the query's score against itself. ASSUMPTION, for speed: the best 200 candidates of each query are found with 100 evenly spaced points of it and
only those are scored with all points."""
import io, tarfile, requests, warnings
import numpy as np
from isal import igzip
from scipy.spatial import cKDTree
from atlas import HB, Ranges
from flywalk import ProcessPoolExecutor
SKEL = 'hemibrain-v1.2-skeletons.tar.gz?generation=1639589182002999'
SMAT = 'https://raw.githubusercontent.com/navis-org/navis/ddefee8cd13eaffbe8166e829dd76b91d76013e1/navis/nbl/score_mats/smat_fcwb.csv'

def _parse(items):
    out = []
    for b, raw in items:
        t = raw[raw.rindex(b'\n#') + 1:] if b'\n#' in raw else raw
        if t[:1] == b'#': t = t[t.index(b'\n') + 1:]
        with warnings.catch_warnings():
            warnings.simplefilter('ignore'); a = np.fromstring(t.decode(), sep=' ')
        p = a[:len(a) // 7 * 7].reshape(-1, 7)[:, 2:5] * .008                      # um
        p = p[np.unique(np.floor(p).astype(int), axis=0, return_index=True)[1]]
        if len(p) < 6: continue
        n = p[cKDTree(p).query(p, k=5)[1]]; n = n - n.mean(1, keepdims=True)
        v = np.linalg.eigh(np.einsum('nki,nkj->nij', n, n))[1][:, :, 2]
        out.append((b, p.astype('f4'), v.astype('f4')))
    return out

def read_dotprops(ids, workers=3):
    """{body: (points, tangents)} of the wanted bodies, read in one pass over the archive."""
    want, out, jobs, batch, size = set(int(i) for i in ids), {}, [], [], 0
    with ProcessPoolExecutor(workers) as ex:
        f = tarfile.open(fileobj=igzip.GzipFile(fileobj=io.BufferedReader(Ranges(HB + SKEL, 8 << 20, 10, 4), 1 << 20)), mode='r|', bufsize=1 << 20)
        def drain(n):
            while len(jobs) > n:
                for b, p, v in jobs.pop(0).result(): out[b] = (p, v)
        for m in f:
            if not m.name.endswith('.swc'): continue
            b = int(m.name.rsplit('/', 1)[1][:-4])
            if b not in want: continue
            batch.append((b, f.extractfile(m).read())); size += m.size
            if size > 20e6: jobs.append(ex.submit(_parse, batch)); batch, size = [], 0; drain(8)
        jobs.append(ex.submit(_parse, batch)); drain(0)
    return out

def score_matrix():
    import csv
    r = list(csv.reader(io.StringIO(requests.get(SMAT, timeout=60).text)))[1:]
    return np.array([float(x[0].strip('([)]').split(',')[1]) for x in r]), np.array([[float(v) for v in x[1:]] for x in r])

def _score(q, t, tree, edges, M):
    d, i = tree.query(q[0]); a = np.abs((q[1] * t[1][i]).sum(1))
    return M[np.minimum(np.searchsorted(edges, d), len(M) - 1), np.clip(np.ceil(a * M.shape[1]).astype(int) - 1, 0, M.shape[1] - 1)]

def _some(js):
    T, ids, Q, sub, start, edges, M = _some.g; o = []
    for j in js:
        t = T[ids[j]]; s = _score(sub, t, cKDTree(t[0]), edges, M); o.append(np.add.reduceat(s, start))
    return np.array(o, 'f4')

def _full(k):
    T, ids, Q, cand, edges, M = _full.g; q = T[Q[k]]
    tq = cKDTree(q[0]); f = lambda a, b, t: _score(a, b, t, edges, M).sum() / (len(a[0]) * M[0, -1])
    return np.array([(f(q, T[ids[j]], cKDTree(T[ids[j]][0])), f(T[ids[j]], q, tq)) for j in cand[k]])

def nblast_top(T, queries, n=200, points=100, workers=4):
    """For each query, its candidate bodies and their scores (query to candidate, candidate to query), the query left out.
    The paper does not say whether its matrix held the one-way scores or the mean of both, so both can be read from this."""
    edges, M = score_matrix(); ids = np.array(sorted(T)); S = [np.unique(np.linspace(0, len(T[q][0]) - 1, points).astype(int)) for q in queries]
    sub = tuple(np.concatenate([T[q][a][s] for q, s in zip(queries, S)]) for a in (0, 1)); ln = np.array([len(s) for s in S]); start = np.r_[0, np.cumsum(ln)[:-1]]
    _some.g = (T, ids, queries, sub, start, edges, M)
    with ProcessPoolExecutor(workers) as ex: C = np.concatenate(list(ex.map(_some, np.array_split(np.arange(len(ids)), 200)))) / ln
    cand = [[j for j in np.argsort(-C[:, k])[:n + 1] if ids[j] != q][:n] for k, q in enumerate(queries)]
    _full.g = (T, ids, queries, cand, edges, M)
    with ProcessPoolExecutor(workers) as ex: F = list(ex.map(_full, range(len(queries))))
    return [(ids[np.array(c)], f) for c, f in zip(cand, F)]
