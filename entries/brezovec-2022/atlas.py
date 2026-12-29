"""The outside data of Brezovec et al. (2023): the neuropil atlas and the hemibrain connectome, brought to the
common space (the Functional Drosophila Atlas, FDA) of DANDI:000727. Everything is read over HTTP; nothing is
written to disk.

  atlas       github.com/VirtualFlyBrain/DrosAdultBRAINdomains at commit e3c6a3c (labels of Ito et al. in JRC2018U)
  JRC2018     Bogovic et al. 2020 bridging fields: figshare file 14371574 (JRC2018U-JRC2018F) and
              10.6084/m9.figshare.11871699.v1 (JRC2018F-hemibrain), at their coarsest level (1.8 and 2.5 um)
  FDA         BIFROST, thresholded_FDA_to_JRC2018_female.h5, 10.5061/dryad.8pk0p2nx1 (Zenodo record 11235052)
  hemibrain   v1.2 synapse tables, gs://hemibrain/v1.2 (Janelia FlyEM), with their bucket generation numbers
"""
import io, time, collections, gzip
import numpy as np, requests, h5py
from concurrent.futures import ThreadPoolExecutor
from scipy.ndimage import map_coordinates

RAW = 'https://raw.githubusercontent.com/VirtualFlyBrain/DrosAdultBRAINdomains/e3c6a3c1ec505b0b33a4cc14052ba0108bb6d486/'
FIG_U = 'https://ndownloader.figshare.com/files/14371574?private_link=b7120207f38b35f1e372'
FIG_H = 'https://ndownloader.figshare.com/files/21762114'
FDA_H5 = 'https://zenodo.org/api/records/11235052/files/thresholded_FDA_to_JRC2018_female.h5/content'

class Ranges(io.RawIOBase):
    """A file over HTTP ranges, with read-ahead when it is read in order."""
    def __init__(s, url, block=1 << 20, ahead=1, keep=64, resolve=False):
        r = requests.get(url, headers={'Range': 'bytes=0-0'}, timeout=60)
        s.L = int(r.headers['Content-Range'].split('/')[1]); s.u = r.url if resolve else url; s.src = url if resolve else None
        s.bs, s.ah, s.keep, s.p, s.last = block, ahead, keep, 0, None
        s.c, s.ex = collections.OrderedDict(), ThreadPoolExecutor(max(1, ahead))
    def readable(s): return True
    def seekable(s): return True
    def tell(s): return s.p
    def seek(s, o, w=0):
        s.p = o if w == 0 else (s.p + o if w == 1 else s.L + o); return s.p
    def _get(s, i):
        for k in range(12):
            try:
                r = requests.get(s.u, headers={'Range': f'bytes={i*s.bs}-{min(s.L, (i+1)*s.bs)-1}'}, timeout=60)
                if r.status_code == 206: return r.content
                if s.src and r.status_code in (401, 403):            # a signed link that ran out (figshare's last 10 s): ask for a new one
                    r = requests.get(s.src, headers={'Range': 'bytes=0-0'}, timeout=60)
                    if r.status_code == 206: s.u = r.url; continue
            except requests.RequestException: pass
            time.sleep(4)                                   # Zenodo allows 133 requests a minute
        raise IOError(f'{s.u} block {i}')
    def _block(s, i):
        seq = s.last is not None and 0 <= i - s.last <= 2
        for j in range(i, min(i + (s.ah if seq else 1), (s.L - 1) // s.bs + 1)):
            if j not in s.c: s.c[j] = s.ex.submit(s._get, j)
        s.c.move_to_end(i); s.last = i
        while len(s.c) > s.keep + s.ah: s.c.pop(next(iter(s.c)))
        return s.c[i].result()
    def readinto(s, b):
        n, o = min(len(b), s.L - s.p), 0
        while o < n:
            i, q = divmod(s.p, s.bs); d = s._block(i)[q:q + n - o]
            b[o:o + len(d)] = d; o += len(d); s.p += len(d)
        return n

def aff(A, p):
    A = np.asarray(A).reshape(3, 4); return p @ A[:, :3].T + A[:, 3]

class Field:
    """One direction of a Saalfeld-lab displacement field. `dfield` maps points of the first space of the file's
    name to the second (displacement, then affine); `invdfield` maps back (affine, then displacement). The two
    orders are the ones for which a round trip returns to the start (checked in the notebook)."""
    def __init__(s, h5, name):
        d = h5[f'2/{name}']; s.f = d[:].astype('f4') * float(d.attrs['quantization_multiplier'])
        s.A, s.sp, s.inv = d.attrs['affine'], float(d.attrs['spacing'][0]), name.startswith('inv')
    def _d(s, p):
        c = (p / s.sp)[:, ::-1].T
        return np.stack([map_coordinates(s.f[..., k], c, order=1, mode='nearest') for k in range(3)], 1)
    def __call__(s, p):
        if s.inv: q = aff(s.A, p); return q + s._d(q)
        return aff(s.A, p + s._d(p))

def field_pair(url):
    f = h5py.File(Ranges(url, resolve=True), 'r')
    return Field(f, 'dfield'), Field(f, 'invdfield')

def read_fda_affine():
    """The affine part (4 x 4, um) of the BIFROST registration of the FDA to JRC2018F.

    ASSUMPTION. The file also holds a SynthMorph field (3 to 4 um per axis on average) and a small SyN field. They are left
    out: the field is over 7 GB, and its inverse, which the labels need, is not in the file."""
    f = h5py.File(Ranges(FDA_H5, 1 << 20, 1, 32), 'r')
    def A(g):
        p, c = f[g + '/parameters'][:].ravel().astype(float), f[g + '/fixed_parameters'][:].ravel().astype(float); M = p[:9].reshape(3, 3)
        return np.r_[np.c_[M, p[9:] + c - M @ c], [[0, 0, 0, 1]]]
    return A('affine') @ A('syn/affine')

class FDA:
    """Points between JRC2018F and the FDA, in um."""
    def __init__(s, M): s.M = M
    def from_jrc(s, p): return aff(s.M[:3], p)
    def to_jrc(s, q): return aff(np.linalg.inv(s.M)[:3], q)

# name of each label: `_R` and `_L` are the fly's sides as the atlas names them; midline regions have no side
ORIG = [*range(2, 21), *range(22, 41), *range(49, 68), *range(69, 87)]
def read_labels():
    import csv
    raw = requests.get(RAW + 'combinedIndexFiles/JRC2018U.mask130819_Compressed.nrrd', timeout=60).content
    vol = np.frombuffer(gzip.decompress(raw[raw.index(b'\n\n') + 2:]), 'u1').reshape((1210, 566, 174), order='F')
    t = [l.split('\t') for l in requests.get(RAW + 'refData/Original_Index.tsv', timeout=60).text.splitlines()[1:]]
    names = {int(r[2]): r[0] for r in t}
    return vol, {i + 1: names[o] for i, o in enumerate(ORIG)}

def labels_in_fda(vol, fda, u2f_inv, shape, vox=2.0):
    g = np.stack(np.meshgrid(*[np.arange(n) * vox for n in shape], indexing='ij'), -1).reshape(-1, 3)
    p = u2f_inv(fda.to_jrc(g)) / [.5189161, .5189161, 1.0]
    return map_coordinates(vol, p.T, order=0, mode='constant', cval=0).reshape(shape)

# ---------------------------------------------------------------- hemibrain
HB = 'https://storage.googleapis.com/hemibrain/v1.2/'
SYN = 'hemibrain-v1.2-synapse-points-with-body-roi-type-status.feather?generation=1695349336013692'
ADJ = 'exported-traced-adjacencies-v1.2.tar.gz?generation=1608664696223156'
ADJ_ALL = 'hemibrain-v1.2-all-traced-adjacencies.tar.gz?generation=1698291414127264'
GRID = np.array([2.6, 2.6, 5.0])                            # voxel of the connectome analyses (um; code)

def read_synapses(threads=8):
    """Synapse points of the hemibrain's traced bodies: body, x, y, z (8 nm voxels), pre (bool)."""
    import pyarrow as pa, pyarrow.ipc as ipc, threading
    url = HB + SYN
    n = int(requests.get(url, headers={'Range': 'bytes=0-0'}).headers['Content-Range'].split('/')[1])
    nb = ipc.open_file(Ranges(url, 1 << 18)).num_record_batches; loc = threading.local()
    def some(js):
        if not hasattr(loc, 'f'): loc.f = ipc.open_file(Ranges(url, 4 << 20, 1, 4))
        out = []
        for j in js:
            b = loc.f.get_batch(j)
            st = b.column('status'); d = st.dictionary.to_pylist()
            k = np.isin(st.indices.fill_null(-1).to_numpy(zero_copy_only=False), [i for i, v in enumerate(d) if v == 'Traced'])
            kd = b.column('kind'); pre = kd.indices.to_numpy(zero_copy_only=False) == kd.dictionary.to_pylist().index('PreSyn')
            out.append((b.column('body').to_numpy()[k], np.stack([b.column(c).to_numpy()[k] for c in 'xyz'], 1), pre[k]))
        return [np.concatenate(x) for x in zip(*out)]
    with ThreadPoolExecutor(threads) as ex:
        r = list(ex.map(some, np.array_split(np.arange(nb), nb // 12)))
    return [np.concatenate(x) for x in zip(*r)]

def synapses_to_fda(xyz, hemi_inv, fda, block=2_000_000):
    out = np.empty((len(xyz), 3), 'f4')
    def one(i): out[i:i+block] = fda.from_jrc(hemi_inv(xyz[i:i+block] * .008))
    with ThreadPoolExecutor(3) as ex: list(ex.map(one, range(0, len(xyz), block)))
    return out

# ---------------------------------------------------------------- the paper's own list of cells
# Table S1 of the paper (supplement, last page): hemibrain body IDs of the two networks. The claims file names it as
# one reading of the networks; nothing computed from the data uses it.
TABLE_S1 = dict(turning="""
    327499164 478613576 480590566 487144598 574377845 604731022 611323175 636789080 637121971
    666450841 667486204 799868224 853717974 882995659 892294329 1139909038 1140245595 1140249804
    1168915489 1262014782 1262360335 1292713151 1292713484 1355115431 1383111671 1436629378 1479618250
    1508274398 1566597156 1570343631 1572390197 1572744091 1603757560 1621802462 1621806893 1634805202
    1637171546 1655997973 1663095260 1664127054 1724823418 1728942250 1747625772 1848282011 1944507292
    5813021291 5813022547 5813022629 5813042961 5813050791 5813057263 5813069484 5813069496 5813069512
    5813071348 5813075020 5813075030 5813090530 5813125985""", forward="""
    268731005 298258513 299082033 328611004 329566174 393766777 422751191 423101189 423748579
    424767514 424918786 425790257 485585976 485934965 487144598 487187476 487925063 517872280
    518930199 519046655 550081666 550275952 612371421 612738462 613079053 635062078 641688553
    642702809 668967527 674882250 703900244 704466265 799586652 859265651 894020730 895441451
    1048172314 1048215779 1078693835 1139667240 1196854070 1640909284 1670287030 5812980746 5812981381
    5813019850 5813022234 5813022424 5813022896 5813024698 5813062858 5813105172 5901213440 5901218894""")
TABLE_S1 = {k: np.array(v.split(), 'i8') for k, v in TABLE_S1.items()}

def read_adjacency():
    """Neurons (bodyId, instance, type) and connections (pre, post, weight; summed over regions) of the traced hemibrain."""
    import tarfile, pandas as pd
    t = tarfile.open(fileobj=io.BytesIO(requests.get(HB + ADJ_ALL, timeout=300).content)); d = {}
    for m in t.getmembers():
        if m.name.endswith(('neurons.csv', 'total-connections.csv')): d['n' if m.name.endswith('neurons.csv') else 'c'] = pd.read_csv(t.extractfile(m))
    return d['n'], d['c']

DN = r'DNa|DNb|DNd|DNg|DNp|DNES|Giant_Fiber$|MDN$'          # descending neurons (code, connectome_enriched_for_DNs.py)
FRAC_T = [0, .1, .2, .3, .4, .5, .6, .7, .8, .9]            # grids of the search (code, connectome_identify_neural_network.py)
DICE_T = np.linspace(0, .1, 10)
CONN_T = [0, .01, .05, .1, .2, .3, .4, .5, .6, .8, 1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
SYN_T = [1, 5, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100, 150, 200, 300, 400, 500]

class Hemi:
    """Synapses of the named hemibrain neurons on the grid of the connectome analyses, and their connections."""
    def __init__(s, body, um, pre, neurons, conn):
        import scipy.sparse as sp
        n = neurons[neurons.instance.notna()]; n = n[n.bodyId.isin(np.unique(body))].sort_values('bodyId'); s.id = n.bodyId.to_numpy()
        s.name = n.instance.to_numpy(str); s.type = n.type.fillna('').to_numpy(str); s.dn = n.type.fillna('').str.match(DN).to_numpy()
        v = np.rint(um / GRID).astype(int); s.lo = v.min(0); s.shape = tuple(v.max(0) - s.lo + 1)      # the code crops to the synapses' box
        flat = np.ravel_multi_index((v - s.lo).T, s.shape); i = np.clip(np.searchsorted(s.id, body), 0, len(s.id) - 1); k = s.id[i] == body
        s.syn = sp.csr_matrix((np.ones(k.sum(), 'f4'), (i[k], flat[k])), shape=(len(s.id), int(np.prod(s.shape))))
        x, y, w = (conn.iloc[:, j].to_numpy() for j in range(3)); N = len(s.id)
        a, b = (np.clip(np.searchsorted(s.id, q), 0, N - 1) for q in (x, y)); k = (s.id[a] == x) & (s.id[b] == y)
        s.adj = sp.csr_matrix((w[k].astype('f8'), (a[k], b[k])), shape=(N, N))
        s.has = np.asarray(s.adj.sum(1)).ravel() + np.asarray(s.adj.sum(0)).ravel()
    def centres(s):
        return (np.stack(np.unravel_index(np.arange(int(np.prod(s.shape))), s.shape), 1) + s.lo) * GRID
    def dice(s, mask):
        """Dice score of every neuron's voxels (at least one synapse) with a mask, and the share of its synapses in it."""
        b = s.syn.copy(); b.data[:] = 1; m = mask.astype('f4')
        return 2 * (b @ m) / (np.asarray(b.sum(1)).ravel() + m.sum()), (s.syn @ m) / np.asarray(s.syn.sum(1)).ravel()
    def network_dice(s, cells, mask, cut):
        c = np.asarray(s.syn[cells].sum(0)).ravel()[cut]; m = mask[cut]
        return max(2 * (m & (c >= t)).sum() / max(1, (c >= t).sum() + m.sum()) for t in SYN_T)
    def search(s, score, mask, cut, thresholds, normalise=False):
        """Pools by a threshold on `score`, pruned by the mean number of synapses with the pool. Returns, per grid
        point, the number of cells, the network's Dice score and the cells."""
        N, D, C = [np.empty((len(thresholds), len(CONN_T)), o) for o in (int, float, object)]
        tot = np.maximum(s.has, 1)
        for i, t in enumerate(thresholds):
            p = np.flatnonzero(score >= t); A = s.adj[p][:, p]
            if normalise: A = A.multiply(1 / tot[p][None]).tocsr()
            m = (np.asarray(A.sum(0)).ravel() + np.asarray(A.sum(1)).ravel()) / 2 / max(1, len(p)); last = None
            for j, c in enumerate(CONN_T):
                q = p[m > c]; N[i, j], C[i, j] = len(q), q
                D[i, j] = D[i, j-1] if last is not None and len(q) == last else (s.network_dice(q, mask, cut) if len(q) else 0); last = len(q)
        return N, D, C
