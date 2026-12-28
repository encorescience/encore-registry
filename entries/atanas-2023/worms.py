"""Loading of the recordings, neuron classes, connectome, and shared measures for atanas-2023.

Nothing is written to disk. DANDI:000776 is streamed over HTTP. The paper's own deposit of
processed recordings, doi:10.5281/zenodo.8150515, is read into memory. The connectomes and the
neuron reference table come from the authors' repositories at pinned commits.

"Paper" below is the text in paper/10.1016-j.cell.2023.07.035.txt; "code" is
github.com/flavell-lab/AtanasKim-Cell2023 at f08dbd2, CePNEMAnalysis.jl at 69c54cd and
ConnectomePlot.jl at 9d34707.
"""
import csv
import io
import json
import re
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import h5py
import numpy as np
import rapidgzip
import remfile
import requests
from numba import njit, prange
from scipy.optimize import linear_sum_assignment, minimize
from scipy.special import i0e, i1e

import cepnem as C

DANDISET, VERSION = "000776", "0.241009.1509"
ZENODO = "8150515"
CELL = "https://raw.githubusercontent.com/flavell-lab/AtanasKim-Cell2023/f08dbd2eb85fbb97b759aa900f2bfdb05e9f14d3/"
CONN = "https://raw.githubusercontent.com/flavell-lab/ConnectomePlot.jl/9d34707bd13cb48938815e61a9e041d89a7a7629/data/"

#: recording lists, from the claims file (which took them from the code) and the code (GFP, heat)
SWF415 = """2021-05-26-07 2021-06-11-01 2021-08-04-06 2021-08-17-01 2021-08-18-01 2021-09-22-05 2021-10-26-01
2021-11-12-01 2021-11-12-05 2022-01-09-01 2022-01-17-01 2022-04-05-01 2022-04-12-04 2022-04-14-04""".split()
CONTINUOUS = SWF415[-4:]
GFP = ["2022-01-07-03", "2022-03-16-01", "2022-03-16-02"]
HEAT415 = """2021-09-06-09 2021-09-14-01 2021-09-14-05 2021-09-23-01 2021-09-30-01 2022-02-08-04 2022-02-16-01
2022-02-16-04 2022-03-15-04 2022-03-22-01 2022-04-18-04""".split()
NP_BASE = """2022-06-14-01 2022-06-14-07 2022-06-14-13 2022-06-28-01 2022-06-28-07 2022-07-15-06 2022-07-15-12
2022-07-20-01 2022-07-26-01 2022-08-02-01 2023-01-09-28 2023-01-17-01 2023-01-19-01 2023-01-19-08 2023-01-19-15
2023-01-19-22 2023-01-23-01 2023-01-23-08 2023-01-23-15 2023-01-23-21 2023-03-07-01""".split()
NP_HEAT = """2022-12-21-06 2023-01-05-01 2023-01-05-18 2023-01-06-01 2023-01-06-08 2023-01-06-15 2023-01-09-08
2023-01-09-15 2023-01-09-22 2023-01-10-07 2023-01-10-14 2023-01-13-07 2023-01-16-01 2023-01-16-08 2023-01-16-15
2023-01-16-22 2023-01-17-07 2023-01-17-14 2023-01-18-01""".split()


def rng(claim, extra=0):
    """Generator seeded from the claim (docs/protocol.md, author, step 3)."""
    return np.random.default_rng(zlib.crc32(b"atanas-2023/" + claim.encode()) + extra)


SEEDS = (0, 1000, 2000, 3000, 4000)      # added to the claim's seed (docs/protocol.md, author, step 3)


#: Chains of 150 + 150 steps in place of 300 + 500. Until verifier round 2 the four further seeds used them.
#: They call slightly more neurons encoding than full chains do (cells `chain-length`), so every seed now has
#: full chains, and these are kept for that comparison only.
SHORT = dict(n_keep=150, n_burn=150)


# ---------------------------------------------------------------- loading

def _get(url, tries=6, **kw):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=120, **kw)
            if r.ok:
                return r
            err = f"HTTP {r.status_code}"
            if r.status_code == 429:                 # too many requests: wait as long as the archive asks
                w = r.headers.get("Retry-After", ""); time.sleep(min(int(w), 90) if w.isdigit() else 60)
        except requests.RequestException as e:
            err = repr(e)
        time.sleep(2 * (k + 1))
    raise RuntimeError(f"{url}: {err}")


def zenodo_files():
    r = _get(f"https://zenodo.org/api/records/{ZENODO}").json()
    return {f["key"]: (f["size"], f["checksum"]) for f in r["files"]}


def zenodo_h5(key, chunk=16 << 20):
    """One bzip2-compressed JLD2 (HDF5) file of the deposit, opened from memory."""
    size = zenodo_files()[key][0]
    url = f"https://zenodo.org/api/records/{ZENODO}/files/{key}/content"
    buf = bytearray(size)

    def part(s):
        e = min(size, s + chunk) - 1
        for k in range(6):
            b = _get(url, headers={"Range": f"bytes={s}-{e}"}).content
            if len(b) == e - s + 1:
                buf[s:e + 1] = b
                return
        raise RuntimeError(f"{key}: incomplete range {s}")

    with ThreadPoolExecutor(12) as ex:
        list(ex.map(part, range(0, size, chunk)))
    return h5py.File(io.BytesIO(rapidgzip.IndexedBzip2File(io.BytesIO(bytes(buf)), parallelization=4).read()), "r")


def _key(k):
    return tuple(k.values()) if isinstance(k, dict) else k


def jl(f, o):
    """Julia value from JLD2: dictionaries are arrays of (first, second) pairs."""
    if isinstance(o, h5py.Reference):
        return jl(f, f[o]) if o else None
    if isinstance(o, h5py.Dataset):
        v = o[()]
        return jl(f, v) if (o.dtype == object or o.dtype.names) else (v.decode() if isinstance(v, bytes) else v)
    if isinstance(o, np.void):
        return {n: jl(f, o[n]) for n in o.dtype.names}
    if isinstance(o, np.ndarray) and (o.dtype == object or o.dtype.names):
        if o.dtype.names and set(o.dtype.names) == {"first", "second"}:
            return {_key(jl(f, x["first"])): jl(f, x["second"]) for x in o.ravel()}
        r = [jl(f, x) for x in o.ravel()]
        if r and all(isinstance(x, dict) and set(x) == {"first", "second"} for x in r):
            return {_key(x["first"]): x["second"] for x in r}
        return r
    return o.decode() if isinstance(o, bytes) else o


def jl_items(f):
    """Top-level dictionary of a JLD2 file as key -> undecoded value."""
    root = next(n for n in f if n != "_types")
    out = {}
    for r in f[f[root][()]][()] if isinstance(f[root][()], h5py.Reference) else f[root][()]:
        r = f[r][()] if isinstance(r, h5py.Reference) else r
        k = jl(f, r["first"])
        out[k.decode() if isinstance(k, bytes) else str(k)] = r["second"]
    return out


RECORDINGS = []                          # names of all recordings in the deposit's file of fits, set by load_zenodo


def load_zenodo(names, tau=False):
    """Recordings of the deposit by name, head curvature made dorsal positive with the deposit's
    own flag. `tau` adds the authors' posterior median half-decays (s), used for comparison only.
    Also returns the class matches of the deposit (used for recordings that DANDI does not hold)."""
    with zenodo_h5("analysis_dict.jld2.bz2") as f:
        it = jl_items(f)
        flag = {str(k): bool(v) for k, v in jl(f, it["θh_pos_is_ventral"]).items()}
        matches = jl(f, it["matches"])
    out = {}
    with zenodo_h5("fit_results_lite.jld2.bz2") as f:
        it = jl_items(f)
        RECORDINGS[:] = sorted(it)
        for k in names:
            pairs = f[it[k]][()]
            pairs = f[pairs][()] if isinstance(pairs, h5py.Reference) else pairs
            d = {}
            for p in pairs:
                p = f[p][()] if isinstance(p, h5py.Reference) else p
                d[jl(f, p["first"])] = p["second"]
            g = lambda n: np.asarray(jl(f, d[n]))
            s = -1.0 if flag[k] else 1.0
            rg = [(int(r["start"]) - 1, int(r["stop"])) for r in jl(f, d["ranges"])]
            out[k] = dict(name=k, F=g("trace_original"), v=g("v"), h=s * g("θh"), P=g("P"), av=s * g("ang_vel"),
                          curve=g("curve"), dt=float(g("avg_timestep")), ranges=rg, source="zenodo", h_flag=flag[k])
            if tau:
                out[k]["tau_authors"] = np.median(g("sampled_tau_vals"), 0)
    lab = {}
    for c, l in matches.items():
        for r in l:
            v = list(r.values())
            lab.setdefault(v[0], {}).setdefault(int(v[1]) - 1, str(c))
    return out, lab


def hierarchical_all(jobs):
    """hierarchical() for many (means, covs) pairs, on four processes."""
    from joblib import Parallel, delayed
    return Parallel(4)(delayed(hierarchical)(m, c) for m, c in jobs)


def load_zenodo_labels():
    """Label confidences, recording -> label string -> confidence (NeuroPAL label tables), and the names
    of all fields that the tables hold."""
    with zenodo_h5("dict_neuropal_label.jld2.bz2") as f:
        d = {k: jl(f, v) for k, v in jl_items(f).items()}
    out, fields = {}, set()
    for k, pair in d.items():
        t = out[k] = {}
        for ms in list(pair.values())[0].values():
            for m in ms:
                fields |= set(m)
                t.setdefault(str(m["label"]), []).append(float(m["confidence"]))
    return out, sorted(fields)


def zenodo_analysis(*keys):
    """Results that the authors deposited in analysis_dict.jld2.bz2, used for comparison only."""
    with zenodo_h5("analysis_dict.jld2.bz2") as f:
        it = jl_items(f)
        return [jl(f, it[k]) for k in keys]


def dandi_assets():
    r = _get(f"https://api.dandiarchive.org/api/dandisets/{DANDISET}/versions/{VERSION}/assets/?page_size=200").json()
    assert r["next"] is None
    return sorted(r["results"], key=lambda a: a["path"])


def dandi_strains():
    """Number of files per strain in the dandiset."""
    def one(a):
        with open_nwb(a) as f:
            return f["general/subject/strain"][()].decode()
    with ThreadPoolExecutor(8) as ex:
        s = list(ex.map(one, dandi_assets()))
    return {k: s.count(k) for k in sorted(set(s))}


def open_nwb(asset):
    url = _get(f"https://api.dandiarchive.org/api/assets/{asset['asset_id']}/download/", headers={"Range": "bytes=0-0"}).url
    return h5py.File(remfile.File(url), "r")


def load_dandi(assets):
    """The processed series of each NWB file (the 26 GB image stacks are not touched)."""
    def one(a):
        for k in range(5):
            try:
                with open_nwb(a) as f:
                    ca, B = f["processing/CalciumActivity"], f["processing/Behavior"]
                    s = ca["SignalRawFluor/SignalCalciumImResponseSeries"]
                    b = lambda n: B[f"{n}/{n}/data"][()]
                    d = dict(name=f["identifier"][()].decode(), path=a["path"], F=s["data"][()], t=s["timestamps"][()],
                             labels=[str(x) for x in ca["NeuronIDs/labels"].asstr()[()]], v=b("velocity"),
                             h=b("head_curvature"), P=b("pumping"), av=b("angular_velocity"), curve=b("body_curvature"),
                             tv=B["velocity/velocity/timestamps"][()], desc=f["session_description"][()].decode(),
                             units={n: B[f"{n}/{n}/data"].attrs["unit"] for n in ("velocity", "head_curvature", "pumping")},
                             strain=f["general/subject/strain"][()].decode(), sex=f["general/subject/sex"][()].decode(),
                             source="dandi", stim=None)
                    if "intervals/heat_stimulus" in f:
                        i = f["intervals/heat_stimulus"]
                        d["stim"] = (float(i["start_time"][0]), float(i["stop_time"][0]))
                    d["dt"] = float(np.median(np.diff(d["t"])))
                    return d
            except Exception as e:           # network errors of the stream; the last one is raised
                err = e
                time.sleep(2 * (k + 1))
        raise RuntimeError(f"{a['path']}: {err!r}")
    with ThreadPoolExecutor(8) as ex:
        return {d["name"]: d for d in ex.map(one, assets)}


# ---------------------------------------------------------------- neuron classes

def neuron_table():
    """Class, D/V, L/R and type of every neuron (code, NeuroPALData.jl, reference table)."""
    t = _get(CELL + "src/ANTSUN/NeuroPALData.jl/src/reference/neuron_class_all.csv").content.decode()
    return {r["neuron"]: r for r in csv.DictReader(io.StringIO(t))}


class Classes:
    """Labels to classes (paper, Handling of left/right bilateral pairs; code, class.jl, match.jl)."""
    #: classes whose left and right cells are kept apart (paper); IL1 and IL2 only in the lateral pair (code)
    LR = {"ASE", "SAAD", "IL1", "IL2"}
    #: classes sorted into D and V by their own head-curvature tuning (code, list_class_classify_dv_enc)
    BY_TUNING = {"SIA", "SMB"}

    def __init__(self, table):
        self.t = table
        self.names = sorted({r["neuron class"] for r in table.values()}, key=len, reverse=True)
        self.dv = {r["neuron class"] for r in table.values() if r["DV"] in ("D", "V")}
        self.lr = {r["neuron class"] for r in table.values() if r["LR"] in ("L", "R")}

    def split(self, label):
        """(class, D/V, L/R) with '' for a side that is absent or not known."""
        label = label.strip()
        if label in self.t:
            r = self.t[label]
            return r["neuron class"], r["DV"] if r["DV"] in "DV" else "", r["LR"] if r["LR"] in "LR" else ""
        c = next((c for c in self.names if label.startswith(c)), None)
        if c is None:
            raise KeyError(label)
        rest = label[len(c):]
        dv = rest[0] if c in self.dv and rest[:1] in ("D", "V") else ""
        lr = rest[-1] if c in self.lr and rest[-1:] in ("L", "R") else ""
        return c, dv, lr

    def name(self, label, tuning=""):
        """Class name used in the analyses, or None when the label does not settle it."""
        if not label:
            return None
        c, dv, lr = self.split(label)
        if c in self.BY_TUNING:
            return c + tuning if tuning else None
        if c in self.dv and not dv and c not in ("IL1", "IL2", "RMD", "RME"):
            return None
        if c in ("IL1", "IL2"):
            return c + (dv or lr) if (dv or lr) else None
        if c + dv in ("SAAD", "ASE"):
            return c + dv + lr if lr else None
        return c + dv

    def type(self, name):
        for s in ("", "L", "R", "DL", "VL"):
            if name + s in self.t:
                return self.t[name + s]
        return self.t.get(name[:-1] + "L", {})


def head_tuning(enc):
    """D/V by tuning (code, categorize_dorsal_ventral): 'D' when dorsal in some fit and ventral in none."""
    d = np.any([(e["h"] < .05) & (e["tuning"][:, 1, 3, 0] < .05) for e in enc], 0)
    v = np.any([(e["h"] < .05) & (e["tuning"][:, 1, 3, 1] < .05) for e in enc], 0)
    return np.where(d & ~v, "D", np.where(v & ~d, "V", ""))


# ---------------------------------------------------------------- hierarchical model

def _sph(c):
    r = np.linalg.norm(c, axis=-1)
    return np.log(r), c / r[..., None]


def hierarchical(means, covs, maxiter=20000):
    """MAP fit of the hierarchical model (paper, Hierarchical model; code, HierarchicalPosteriorModel.jl).

    means, covs: posterior mean and covariance of (c_vT, c_v, c_h, c_P, log s) per fit. The density is
    the code's; the fits' parameters are optimized in Cartesian form, which leaves it unchanged, with
    L-BFGS in place of Newton steps. With a limit of 1,000 iterations about half of the classes stopped
    short of convergence (verifier, round 1). Returns mu, sigma (exponentiated), x (Cartesian)."""
    m = np.asarray(means, float); n = len(m)
    lr, u = _sph(m[:, 1:4])
    m0 = m.mean(0); r0, u0 = _sph(m0[1:4])
    R = min(np.linalg.norm(u.mean(0)), 1 - 1e-6); k0 = R * (3 - R * R) / (1 - R * R)
    sd = lambda x: np.log(np.std(x, ddof=1) + 1e-3)
    A = np.linalg.cholesky(np.asarray(covs, float) + 1e-9 * np.eye(5))          # x = m + A y: the fits' own scales
    p0 = np.r_[m0[0], r0, np.arccos(u0[2]), np.arctan2(u0[1], u0[0]), m0[4], sd(m[:, 0]), sd(lr), np.log(k0 + 1e-3), sd(m[:, 4]), np.zeros(5 * n)]

    def f(p):
        mu, s, y = p[:5], p[5:9], p[9:].reshape(n, 5); x = m + np.einsum("nij,nj->ni", A, y)
        g = np.zeros_like(p); gx = np.zeros((n, 5))
        val = 0.0
        for i, (a, b) in ((0, (0, .3)), (1, (.1, .4)), (4, (.7, .7))):
            val += .5 * ((mu[i] - a) / b) ** 2; g[i] += (mu[i] - a) / b ** 2
        st, ct, sf, cf = np.sin(mu[2]), np.cos(mu[2]), np.sin(mu[3]), np.cos(mu[3])
        j = abs(st) / (2 * np.pi ** 2) + 1e-8
        val -= np.log(j); g[2] -= np.sign(st) * ct / (2 * np.pi ** 2) / j
        for i, a in enumerate((-1, -1, 1, -1)):
            val += .5 * (s[i] - a) ** 2; g[5 + i] += s[i] - a
        e = np.exp(np.minimum(s, 25)) + 2e-4; de = e - 2e-4
        r = np.linalg.norm(x[:, 1:4], axis=1); un = x[:, 1:4] / r[:, None]; l = np.log(r)
        for i, xi, imu, isg in ((0, x[:, 0], 0, 0), (1, l, 1, 1), (4, x[:, 4], 4, 3)):
            z = (xi - mu[imu]) / e[isg]
            val += .5 * z @ z + n * np.log(e[isg])
            g[imu] -= z.sum() / e[isg]; g[5 + isg] += (n - z @ z) / e[isg] * de[isg]
            if i == 1:
                gx[:, 1:4] += (z / e[isg] / r)[:, None] * un
            else:
                gx[:, i] += z / e[isg]
        k = e[2]; d = np.array([st * cf, st * sf, ct]); dot = un @ d
        val -= (k * (dot - 1)).sum() + n * (np.log(k) - np.log1p(-np.exp(-2 * k)))
        g[7] -= ((dot - 1).sum() + n * (1 / k - 2 * np.exp(-2 * k) / (1 - np.exp(-2 * k)))) * de[2]
        su = un.sum(0)
        g[2] -= k * su @ np.array([ct * cf, ct * sf, -st]); g[3] -= k * su @ np.array([-st * sf, st * cf, 0])
        gx[:, 1:4] -= k * (d - dot[:, None] * un) / r[:, None]
        val += .5 * (y * y).sum()
        g[9:] = (np.einsum("nji,nj->ni", A, gx) + y).ravel()
        return val, g

    r = minimize(f, p0, jac=True, method="L-BFGS-B", options=dict(maxiter=maxiter, maxfun=2 * maxiter, maxcor=20, ftol=1e-9, gtol=1e-5))
    mu, x = r.x[:5], m + np.einsum("nij,nj->ni", A, r.x[9:].reshape(n, 5))
    e = np.exp(r.x[5:9]) + 2e-4
    return dict(mu=mu, sigma=e, x=x, ok=r.success, nll=r.fun)


def variability(fit):
    """Variability index: SD of c_vT plus the circular SD of kappa (paper; code, variability.jl)."""
    k = fit["sigma"][2]
    return fit["sigma"][0] + (1 / np.sqrt(k) if k > 400 else np.sqrt(2 * (1 - i1e(k) / i0e(k))))


def intra_variability(x, animal, half):
    """Intra-dataset variability (paper): x Cartesian parameters per fit."""
    d = []
    for a in sorted(set(animal)):
        y = [x[(animal == a) & (half == j)] for j in (0, 1)]
        if len(y[0]) and len(y[1]):
            y = [z.mean(0) for z in y]
            r = [np.linalg.norm(z[1:4]) for z in y]
            d.append((abs(y[0][0] - y[1][0]), 2 * np.linalg.norm(y[0][1:4] - y[1][1:4]) / sum(r)))
    return np.mean(d, 0).sum() / np.sqrt(2) if d else np.nan


# ---------------------------------------------------------------- connectome

class Connectome:
    """Graphs from the authors' package: White et al. 1986 and the adults of Witvliet et al. 2021."""

    def __init__(self, classes):
        self.cl = classes
        g = lambda n: json.loads(_get(CONN + n).content)
        self.white, self.wit = [g("white_1986_whole.json")], [g("witvliet_2020_7.json"), g("witvliet_2020_8.json")]
        with h5py.File(io.BytesIO(_get(CONN + "connectome_diagram_pos.h5").content), "r") as f:
            self.pos = {k: self._dict(f, k) for k in ("z", "v2")}

    @staticmethod
    def _dict(f, k):
        o = f[k]
        if isinstance(o, h5py.Group):
            return {n: float(o[n][()]) for n in o}
        return {(r[0].decode() if isinstance(r[0], bytes) else r[0]): float(r[1]) for r in o[()]}

    def node(self, n, lr):
        """Neuron name to class + D/V, plus side when lr is kept; others are left out (None)."""
        try:
            c, dv, s = self.cl.split(n) if n in self.cl.t else (None, "", "")
        except KeyError:
            return None
        return None if c is None else c + dv + (s if lr else "")

    def graph(self, which, kind, lr=False, more_than=None):
        """dict (pre, post) -> synapses. Edges keep more than `more_than` synapses: 1 for White,
        2 summed over the two adults, which is 'without single-synapse edges' (code, get_graph_*)."""
        data = self.white if which == "white" else self.wit
        cut = (1 if which == "white" else 2) if more_than is None else more_than
        tot = {}
        for con in data:
            for s in con:
                if (s["typ"] == 0) != (kind == "chemical"):
                    continue
                a, b = self.node(s["pre"], lr), self.node(s["post"], lr)
                if a and b and a != b:
                    n = sum(s["syn"]) if isinstance(s["syn"], list) else s["syn"]
                    tot[a, b] = tot.get((a, b), 0) + n
        tot = {k: n for k, n in tot.items() if n > cut}
        if kind == "electrical":                     # gap junctions count in both directions
            out = {}
            for (a, b), n in tot.items():
                out[a, b] = out.get((a, b), 0) + n; out[b, a] = out.get((b, a), 0) + n
            return out
        return tot

    def both(self, which, **kw):
        g = dict(self.graph(which, "chemical", **kw))
        for k, n in self.graph(which, "electrical", **kw).items():
            g[k] = g.get(k, 0) + n
        return g


def merged(name):
    """Class name with sides merged, for the left/right merged graphs."""
    return name[:-1] if name in ("SAADL", "SAADR", "IL1L", "IL1R", "IL2L", "IL2R", "ASEL", "ASER") else name


# ---------------------------------------------------------------- penalized linear decoders

@njit(cache=True)
def _cd(G, c, lam, alpha, b, n_iter=1000, tol=1e-7):
    """Coordinate descent for 1/2 b'Gb - c'b + lam (alpha |b| + (1 - alpha)/2 b^2), unit diagonal G."""
    p = len(c); g = c - G @ b
    for it in range(n_iter):
        dm = 0.0
        for j in range(p):
            z = g[j] + G[j, j] * b[j]
            nb = np.sign(z) * max(abs(z) - lam * alpha, 0.0) / (G[j, j] + lam * (1 - alpha))
            d = nb - b[j]
            if d != 0.0:
                g -= G[:, j] * d; b[j] = nb; dm = max(dm, d * d)
        if dm < tol:
            break
    return b


@njit(parallel=True, cache=True)
def enet_paths(G, Cxy, lams, alpha):
    """Paths for many targets with one Gram matrix. Cxy: targets x p. Returns coefs, targets x lams x p."""
    M, p = Cxy.shape
    out = np.zeros((M, lams.shape[1], p))
    for m in prange(M):
        b = np.zeros(p)
        for k in range(lams.shape[1]):
            b = _cd(G, Cxy[m], lams[m, k], alpha, b)
            out[m, k] = b
    return out


def l1_decode(X, y, lams, folds=5):
    """Cross-validated accuracy 1 - MSE of L1 decoders of z-scored y (code, decode.jl): X samples x
    neurons, no intercept, contiguous fifths. Returns folds x lams."""
    y = (y - y.mean()) / y.std(); T = len(y); w = T // folds; acc = []
    for k in range(folds):
        te = np.zeros(T, bool); te[k * w:(k + 1) * w] = True
        A = X[~te]; s = A.std(0); s[s == 0] = 1; A = A / s; n = len(A)
        o = np.argsort(lams)[::-1]
        B = enet_paths(A.T @ A / n, (A.T @ y[~te] / n)[None], np.asarray(lams)[o][None], 1.0)[0]
        e = ((X[te] / s @ B.T - y[te][:, None]) ** 2).mean(0)
        r = np.empty(len(lams)); r[o] = 1 - e; acc.append(r)
    return np.array(acc)


# ---------------------------------------------------------------- model comparison over time

def error_curve(x, r, neurons, delta=200, pump=False):
    """Error of the first fit minus error of the second in sliding windows (legend of Fig. 6F; code):
    models from median parameters, pumping set to 0, one initial condition. (time, neurons)."""
    Z = (x["F"] - x["F"].mean(0)) / x["F"].std(0, ddof=1)
    out = []
    p = [np.median(q[neurons], 1) for q in r["samples"]]
    p[1] = p[1].copy(); p[1][:, C.N0] = p[0][:, C.N0]
    for q in p:
        M = C._model_medians(q[:, None].astype(float), x["v"] / C.V_STD, x["h"] / C.H_STD,
                             (x["P"] if pump else np.zeros_like(x["P"])) / C.P_STD, 0).T
        e = np.cumsum(np.vstack([np.zeros(len(neurons)), (M - Z[:, neurons]) ** 2]), 0)
        out.append((e[delta:] - e[:-delta]) / delta)
    return out[0] - out[1]            # index i covers samples i to i + delta


def rise(rec, ks, fits, delta=200):
    """Rise of the error curve, averaged over the changing neurons of the recordings ks, over the 200 points
    around the split; its largest rise and where that lies; number of neurons; the curve."""
    cur = []
    for k in ks:
        i = np.where(fits[k]["changed"])[0]
        if len(i):
            c = error_curve(rec[k], fits[k], i, delta); s0 = fits[k]["ranges"][0][1]; t = np.arange(len(c)) + delta // 2 - s0
            m = np.full((1201, c.shape[1]), np.nan); ok = np.abs(t) <= 600; m[t[ok] + 600] = c[ok]; cur.append(m)
    c = np.nanmean(np.hstack(cur), 1); g = 100; d = c[2 * g:] - c[:-2 * g]
    return d[600 - g], np.nanmax(d), int(np.nanargmax(d) + g - 600), sum(q.shape[1] for q in cur), c


# ---------------------------------------------------------------- another animal's behavior (Fig. S2D)

def pairing(rec, ks, lag=200):
    """Animals paired so that the largest cross-correlation of their behaviors, to the fourth power, is
    smallest (Methods). `lag` limits the shifts, in points; None takes every shift."""
    n = len(ks); M = np.zeros((n, n)); L = np.arange(-lag, lag + 1) if lag else np.arange(3200)
    z = lambda q: (q - q.mean()) / q.std() if q.std() > 0 else np.zeros(1600)
    F = {k: [np.fft.rfft(z(rec[k][b][:1600].astype(float)), 3200) for b in ("v", "h", "P")] for k in ks}
    for i in range(n):
        for j in range(n):
            if i != j:
                M[i, j] = max(np.abs(np.fft.irfft(p * np.conj(q), 3200)[L]).max() / 1600 for p in F[ks[i]] for q in F[ks[j]])
    M = np.maximum(M, M.T) ** 4 + 10 * np.eye(n)
    vals = np.unique(M); lo, hi = 0, len(vals) - 1       # smallest possible maximum, then smallest sum
    while lo < hi:
        mid = (lo + hi) // 2; c = (M > vals[mid]).astype(float); r, q = linear_sum_assignment(c)
        lo, hi = (lo, mid) if c[r, q].sum() == 0 else (mid + 1, hi)
    r, q = linear_sum_assignment(np.where(M > vals[lo], 1e3, M))
    return {ks[i]: ks[j] for i, j in zip(r, q)}, vals[lo] ** .25


def borrowed(rec, k, other):
    """Recording k with the behavior of another animal."""
    x = dict(rec[k], name=k + " with " + other)
    x.update({b: rec[other][b] for b in ("v", "h", "P")})
    return x


# ---------------------------------------------------------------- least-squares fits (Fig. S1F)

#: reduced models of Fig. S1F (Methods, Model degradation analysis). As in the code (model_nl10d.jl,
#: model_nl10e.jl) the velocity gain c_vT belongs to the velocity predictor and goes with it.
REDUCED = ("no velocity", "no head curvature", "no feeding", "no nonlinearity", "no EWMA", "linear")


@njit(parallel=True, cache=True)
def _ls_grid(GG, GY, yy, nn, GGt, GYt, yyt, nnt, cvts, cols, lams):
    """Best (s, c_vT) and coefficients by grid; GG: s x folds x 7 x 7 moments of the forward-gated and
    reverse-gated regressors and a constant. Returns test MSE: neurons x folds x penalties."""
    S, K = GG.shape[0], GG.shape[1]; N = GY.shape[2]; J = len(cols); out = np.empty((N, K, len(lams)))
    for n in prange(N):
        for k in range(K):
            for l in range(len(lams)):
                best = np.inf; keep = np.nan
                for i in range(S):
                    for cv in cvts:
                        q = np.sqrt(cv * cv + 1); f = (cv + 1) / q; r = (1 - cv) / q
                        A = np.zeros((J + 1, J + 1)); At = np.zeros((J + 1, J + 1)); b = np.zeros(J + 1); bt = np.zeros(J + 1)
                        T = np.zeros((J + 1, 7)); T[J, 6] = 1
                        for j in range(J):
                            T[j, cols[j]] = f; T[j, cols[j] + 3] = r
                        A = T @ GG[i, k] @ T.T / nn[k]; b = T @ GY[i, k, n] / nn[k]
                        R = A.copy(); w = lams[l] * (1 + 5 * cv * cv) / (1 + cv * cv)
                        for j in range(J):
                            R[j, j] += w + 1e-9
                        c = np.linalg.solve(R, b)
                        e = yy[k, n] / nn[k] - 2 * c @ b + c @ A @ c
                        for j in range(J):
                            e += w * c[j] ** 2
                        if e < best:
                            best = e
                            At = T @ GGt[i, k] @ T.T / nnt[k]; bt = T @ GYt[i, k, n] / nnt[k]
                            keep = yyt[k, n] / nnt[k] - 2 * c @ bt + c @ At @ c
                out[n, k, l] = keep
    return out


def reduced_models(x, lams, folds=5, trim=50):
    """Cross-validated MSE of the full and the reduced models without a residual term (Methods, MSE model
    fits): n(0) = 0, the first 50 points after each start of recording ignored, five equal segments,
    L2 penalty of the code (mse.jl). The global optimizer is replaced by a grid over s and c_vT with the
    remaining coefficients solved exactly."""
    Z = C.zscore(x["F"]); T = len(Z)
    B = np.column_stack([x["v"] / C.V_STD, x["h"] / C.H_STD, x["P"] / C.P_STD]); fw = (x["v"] >= 0)[:, None]
    X = np.hstack([B * fw, B * ~fw]); use = np.ones(T, bool)
    for a, _ in x["ranges"]:
        use[a:a + trim] = False
    seg = np.minimum(np.arange(T) * folds // T, folds - 1)
    S = np.r_[0.0, np.exp(np.arange(-1.5, 4.6, .3))]
    M = lambda s, m: (lambda D: (D.T @ D, (D.T @ Z[m]).T))(np.column_stack([(C.ewma(X, s) if s > 0 else X), np.ones(T)])[m])
    tr, te = [use & (seg != k) for k in range(folds)], [use & (seg == k) for k in range(folds)]
    mom = [[[M(s, m) for m in q] for s in S] for q in (tr, te)]
    GG, GGt = (np.array([[a[0] for a in b] for b in q]) for q in mom); GY, GYt = (np.array([[a[1] for a in b] for b in q]) for q in mom)
    yy, yyt = (np.array([(Z[m] ** 2).sum(0) for m in q]) for q in (tr, te)); nn, nnt = (np.array([m.sum() for m in q], float) for q in (tr, te))
    grid = np.linspace(-3, 3, 21); none = np.zeros(1); allc = np.array([0, 1, 2]); L = np.asarray(lams, float)
    run = lambda si, cv, cols: _ls_grid(GG[si], GY[si], yy, nn, GGt[si], GYt[si], yyt, nnt, cv, cols, L)
    e, n = slice(0, None), slice(0, 1)
    return {"full": run(e, grid, allc), "no velocity": run(e, none, np.array([1, 2])), "no head curvature": run(e, grid, np.array([0, 2])),
            "no feeding": run(e, grid, np.array([0, 1])), "no nonlinearity": run(e, none, allc), "no EWMA": run(n, grid, allc), "linear": run(n, none, allc)}


# ---------------------------------------------------------------- generalization

def cv_tests(train, n=320):
    """Test segments for the training windows of the code: a fifth of the recording each, every point
    tested once, next to but outside the training window (Methods, Cross-validation). With training on
    points 1-800, 201-1000, 401-1200, 600-1400 and 801-1600 this is the assignment with least distance."""
    from itertools import permutations
    seg = [(k * n, (k + 1) * n) for k in range(5)]
    gap = lambda a, b: 1e6 if min(a[1], b[1]) > max(a[0], b[0]) else max(b[0] - a[1], a[0] - b[1])
    cost = lambda p: sum(gap(t, seg[j]) for t, j in zip(train, p))
    p = min(permutations(range(5)), key=cost)
    return [seg[j] for j in p]


def _cv_from(x, p, tr, te):
    """1 - MSE(median fit)/MSE(training mean) of samples p (neurons, samples, 10) fitted on tr."""
    Z = C.zscore(x["F"]); a, b = min(tr[0], te[0]), max(tr[1], te[1])
    q = p[:, ::max(1, p.shape[1] // 200)].astype(float).copy()
    if a < tr[0]:                                        # the test part precedes: start from the offset
        q[..., C.N0] = q[..., C.B]
    M = C.median_model(q, x["v"][a:b], x["h"][a:b], x["P"][a:b]).T
    s = slice(te[0] - a, te[1] - a); Y = Z[te[0]:te[1]]
    return 1 - ((Y - M[s]) ** 2).mean(0) / ((Y - Z[tr[0]:tr[1]].mean(0)) ** 2).mean(0)


def cv_score(x, r, train, test, rng):
    """cv of each neuron that encodes in both halves. Splits with feeding in the test part alone are
    dropped (75th percentile of pumping 0 in training and above 0 in the test part)."""
    keep = np.array([e["all"] < .05 for e in r["enc"]]).all(0); out = []
    y = dict(x, F=x["F"][:, keep])
    for tr, te in zip(train, test):
        P = x["P"]; q = lambda w: np.percentile(P[w[0]:w[1]], 75)
        if te[1] > len(P) or (q(tr) == 0 and q(te) > 0):
            continue
        done = [p for p, w in zip(r["samples"], r["ranges"]) if tuple(w) == tuple(tr)]
        p = done[0][keep] if done else C.fit_ranges(y, [tr], rng, n_keep=200, n_burn=200, thin=1)[1][0]
        out.append(_cv_from(y, p, tr, te))
    return np.mean(out, 0) if out else np.full(keep.sum(), np.nan)


@njit(parallel=True, cache=True)
def _loglik(P, Y, v, h, pu):
    """Log likelihood of traces Y (neurons x T) for parameter sets P (neurons x sets x 10), the
    squared-exponential residual by Levinson recursion in place of a decomposition of the covariance."""
    N, K, T = P.shape[0], P.shape[1], Y.shape[1]; out = np.empty((N, K))
    for n in prange(N):
        for k in range(K):
            c = P[n, k, 0]; q = np.sqrt(c * c + 1); f = (c + 1) / q; r = (1 - c) / q
            s = 10 * np.exp(P[n, k, 5]); w = 1 / (s + 1); b = P[n, k, 6]; a = Y[n, 0]
            e = np.empty(T)
            for t in range(T):
                g = r if v[t] < 0 else f
                a = g * (P[n, k, 1] * v[t] + P[n, k, 2] * h[t] + P[n, k, 3] * pu[t]) * w + (a - b) * (1 - w) + b
                e[t] = Y[n, t] - a
            out[n, k] = _gp(e, 20 * np.exp(P[n, k, 7]), .25 * np.exp(2 * P[n, k, 8]), .015625 * np.exp(P[n, k, 9]))
    return out


@njit(cache=True)
def _gp(e, ell, s2, n2):
    """Gaussian process likelihood of a residual with kernel s2 exp(-d^2/2l^2) + n2, by
    Levinson recursion for a Toeplitz covariance (exact)."""
    T = len(e); r = np.empty(T)
    for d in range(T):
        r[d] = s2 * np.exp(-.5 * (d / ell) ** 2)
    r0 = r[0] + n2
    phi = np.zeros(T); old = np.zeros(T); var = r0; ll = -.5 * (np.log(var) + e[0] ** 2 / var)
    for t in range(1, T):
        acc = r[t]
        for j in range(1, t):
            acc -= old[j] * r[t - j]
        k = acc / var
        for j in range(1, t):
            phi[j] = old[j] - k * old[t - j]
        phi[t] = k; var *= 1 - k * k; m = 0.0
        for j in range(1, t + 1):
            m += phi[j] * e[t - j]; old[j] = phi[j]
        ll -= .5 * (np.log(var) + (e[t] - m) ** 2 / var)
        if abs(k) < 1e-7 and t > 6 * ell + 20:                # the predictor has converged
            L = t
            while L > 1 and abs(phi[L]) < 1e-7:
                L -= 1
            for u in range(t + 1, T):
                m = 0.0
                for j in range(1, L + 1):
                    m += phi[j] * e[u - j]
                ll -= .5 * (np.log(var) + (e[u] - m) ** 2 / var)
            break
    return ll


def bgi(x, r, pool, rng, n=100):
    """Bayesian Generalization Index (Methods; code, bgi.jl): log likelihood on the other half of `n`
    posterior samples against `n` control sets with every parameter drawn on its own from all neurons'
    posteriors. n(0) is set to the first point of the test data, as in the code. Halves x neurons."""
    Z = C.zscore(x["F"]); out = []
    for j in (0, 1):
        a, b = r["ranges"][1 - j]; Y = np.ascontiguousarray(Z[a:b].T); N = len(Y)
        w = x["v"][a:b] / C.V_STD, x["h"][a:b] / C.H_STD, x["P"][a:b] / C.P_STD
        s = r["samples"][j]; T = s[:, rng.choice(s.shape[1], n, replace=False)].astype(float)
        U = np.stack([pool[rng.integers(0, len(pool), (N, n)), k] for k in range(10)], -1)
        lt, lc = _loglik(T, Y, *w), _loglik(U, Y, *w)
        out.append(2 * ((lt[:, :, None] > lc[:, None]).mean((1, 2)) + .5 * (lt[:, :, None] == lc[:, None]).mean((1, 2))) - 1)
    return np.array(out)


# ---------------------------------------------------------------- decoders of behavior

@njit(parallel=True, cache=True)
def _subsets(G, c, lam, sub):
    M, p = sub.shape; out = np.empty((M, p))
    for m in prange(M):
        g = np.empty((p, p)); d = np.empty(p)
        for i in range(p):
            d[i] = c[sub[m, i]]
            for j in range(p):
                g[i, j] = G[sub[m, i], sub[m, j]]
        out[m] = _cd(g, d, lam, 1.0, np.zeros(p))
    return out


def subset_decode(X, y, lam, subsets, folds=5):
    """l1_decode at one penalty for many subsets of neurons; mean accuracy over folds per subset."""
    y = (y - y.mean()) / y.std(); T = len(y); w = T // folds; acc = []
    for k in range(folds):
        te = np.zeros(T, bool); te[k * w:(k + 1) * w] = True
        A = X[~te]; s = A.std(0); s[s == 0] = 1; A = A / s; n = len(A)
        B = _subsets(A.T @ A / n, A.T @ y[~te] / n, float(lam), subsets); E = X[te] / s
        acc.append([1 - ((E[:, q] @ b - y[te]) ** 2).mean() for q, b in zip(subsets, B)])
    return np.mean(acc, 0)


def lag_splits(n_t=1600, k=5, trim=100, gap=100, w=16):
    """Cross-validation of the code (decoding velocity, cell 16), widened so that all lags fit."""
    t = np.r_[w // 2 + trim:800 - gap - w // 2 + 1, 801 + w // 2 + trim:n_t - gap - w // 2 + 1] - 1
    m = len(t) // k; out = []
    for i in range(k):
        te = t[i * m:(i + 1) * m]
        out.append((t[(t < te[0] - gap) | (t > te[-1] + gap)], te))
    return out


def lag_decoder(X, y, lags, rng, n_shift=50, alpha=.5, n_lam=50):
    """Fig. 2D: elastic-net decoders of behavior averaged over 16 points around each lag, scored as the
    mean root MSE for circularly shifted behavior minus the root MSE. Penalty by lowest AIC on the
    training part, mixing 0.5 (code; open in the text). Returns performance per lag from the traces X
    and from the current behavior itself."""
    y = (y - y.mean()) / y.std(ddof=1); T = len(y); Y = [y]
    while len(Y) < n_shift + 1:
        s = int(rng.integers(125, 601)) * (1 if rng.random() < .5 else -1); q = np.roll(y, s)
        if abs(np.corrcoef(y, q)[0, 1]) < .2:
            Y.append(q)
    c = np.cumsum(np.vstack([np.zeros(len(Y)), np.array(Y).T]), 0); idx = np.arange(T)
    avg = np.full((T, len(Y)), np.nan); m = (idx >= 7) & (idx < T - 8); avg[m] = (c[idx[m] + 9] - c[idx[m] - 7]) / 16
    res = []
    for D in (X, y[:, None]):
        rm = np.zeros((len(lags), len(Y)))
        for tr, te in lag_splits(T):
            A, B = D[tr], D[te]; mu, sd = A.mean(0), A.std(0); sd[sd == 0] = 1; A, B = (A - mu) / sd, (B - mu) / sd; n = len(tr)
            Yt = np.stack([avg[tr + l] for l in lags], 1).reshape(n, -1); Ye = np.stack([avg[te + l] for l in lags], 1).reshape(len(te), -1)
            ym = Yt.mean(0); R = Yt - ym; G = A.T @ A / n; cxy = (A.T @ R / n).T
            lm = np.abs(cxy).max(1) / alpha; L = lm[:, None] * np.exp(np.linspace(0, np.log(1e-3), n_lam))
            W_ = enet_paths(G, np.ascontiguousarray(cxy), L, alpha)
            rss = (R ** 2).mean(0)[:, None] - 2 * np.einsum("mlp,mp->ml", W_, cxy) + np.einsum("mlp,mlp->ml", W_ @ G, W_)
            j = np.argmin(n * np.log(np.maximum(rss, 1e-12)) + 2 * (W_ != 0).sum(2), 1)
            w = W_[np.arange(len(j)), j]
            rm += (np.sqrt(((Ye - ym - B @ w.T) ** 2).mean(0))).reshape(len(lags), -1) / 5
        res.append(rm[:, 1:].mean(1) - rm[:, 0])
    return res[0], res[1]


# ---------------------------------------------------------------- simulated neurons

def simulate(x, n, rng):
    """n neurons drawn from the prior of the model on the recorded behavior of two halves, with the same
    parameters in both (Methods, Simulation-based calibration; legend of Fig. S6A)."""
    p = np.zeros((n, 10)); p[:] = rng.standard_normal((n, 10)); Y = np.zeros((1600, n))
    for a, b in ((0, 800), (800, 1600)):
        M = C._model_medians(np.ascontiguousarray(p[:, None]), x["v"][a:b] / C.V_STD, x["h"][a:b] / C.H_STD, x["P"][a:b] / C.P_STD, 0).T
        d = np.arange(b - a)
        for i in range(n):
            w = np.fft.rfft(np.exp(-.5 * (np.minimum(np.arange(16384), 16384 - np.arange(16384)) / (20 * np.exp(p[i, 7]))) ** 2)).real
            z = np.fft.irfft(np.sqrt(np.maximum(w, 0)) * np.fft.rfft(rng.standard_normal(16384)), 16384)[d]     # stationary process by circulant embedding
            Y[a:b, i] = M[:, i] + .5 * np.exp(p[i, 8]) * z + .125 * np.exp(.5 * p[i, 9]) * rng.standard_normal(b - a)
    return Y, p


def ranks(samples, truth, rng):
    """Rank (0 to 99) of the true parameter among 99 posterior samples: (halves x neurons, 10). Samples
    of log(l) lie on the sampler's grid and are spread over their grid cell first, to break ties."""
    out = []
    for s in samples:
        s = s[:, ::max(1, s.shape[1] // 99)][:, :99].astype(float)
        s[..., C.ELL0] += (rng.random(s.shape[:2]) - .5) * (C.L0[1] - C.L0[0])
        out.append((s < truth[:, None]).sum(1))
    return np.concatenate(out)


def bleach_strengths():
    """Bleaching strength per recording, from the code (CePNEM-auxiliary.ipynb, cell 21): the traces of
    both deposits are already corrected for bleaching, so it cannot be computed from them."""
    nb = json.loads(_get(CELL + "notebook/CePNEM-auxiliary.ipynb").content)
    t = next("".join(c["source"]) for c in nb["cells"] if "bleach_str = Dict(" in "".join(c["source"]))
    return {k: float(v) for k, v in re.findall(r'"(\d{4}-\d\d-\d\d-\d\d)"\s*=>\s*([\d.]+)', t)}
