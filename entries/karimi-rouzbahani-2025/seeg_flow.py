"""Loading, contact selection, network metrics and statistics for OpenNeuro ds004100 (v1.1.3).

Karimi-Rouzbahani & McGonigal (2025), Network Neuroscience, doi:10.1162/netn_a_00454. Everything is
streamed from the snapshot's pinned addresses; nothing is written to disk.

Where the parameters come from (claims file, M1 to M7, which cites the paper and its code
github.com/HamidKarimi-Rouzbahani/Intracranial_epilepsy_connectivity at 0ffc3fb):
- 256 Hz, 55 to 65 Hz bandstop after resampling, on the window the code cuts (the first 120 s of an
  interictal file; an ictal file from 4 s before onset to 4 s after the end): Methods, Preprocessing,
  and Pap_method_visulisation.m. The filter's design is a standard choice: a zero-phase Kaiser FIR with
  60 dB stopband and 0.75 Hz transitions, which are MATLAB bandstop's defaults as understood here.
- Three 2 s epochs per recording: Methods, Calculation of Directed Connectivity Measures.
- Contacts: good status, with coordinates; SOZ when status_description contains "soz"; non-SOZ ones from
  grey matter at 10 mm or more from contacts kept before them in file order; 30 in all, 10 random
  draws: Methods, Preprocessing, and Pap_method_visulisation.m.
- Grey matter: the Harvard-Oxford subcortical atlas (atlas 3 of mni2atlas), most probable label at the
  contact's voxel, not white matter and not unlabelled, as the code does. Here the same FSL atlas's
  maximum-probability volume (threshold 0, 1 mm) comes from TemplateFlow, pinned by object version.
- Node metrics: BCT's strengths_dir, mean_first_passage_time, clustering_coef_wd, charpath on
  distance_wei, betweenness_wei (Methods, Node Metrics).
- Bayes factors: bayesFactor's bf.ttest2 and bf.ttest (JZS prior, scale sqrt(2)/2) and bf.anova.
Choices the paper leaves open (O1 to O4 of the claims file) are kept as separate outputs.
"""
import gzip
import io
import json
import time
import zlib
from concurrent.futures import ThreadPoolExecutor

import nibabel as nib
import numpy as np
import pandas as pd
import requests
from numba import njit
from scipy.integrate import quad
from scipy.signal import fftconvolve, firwin, kaiserord, resample_poly

import pairwise as pw

DATASET, TAG = "ds004100", "1.1.3"
API = "https://openneuro.org/crn/graphql"
ATLAS = ("https://templateflow.s3.amazonaws.com/tpl-MNI152NLin6Asym/tpl-MNI152NLin6Asym_res-01_atlas-"
         "HOSPA_desc-th0_dseg.nii.gz?versionId=O.Tcu_rzLVaU4GFk0n8H.vfqK8s11tRK")
WHITE = (1, 12)               # left and right cerebral white matter in that atlas
FS = 256
N_CONTACTS, MIN_MM, N_DRAWS = 30, 10.0, 10
PAPER_KEY = "karimi-rouzbahani-2025"
MEASURES = pw.MEASURES + pw.VARIANTS
# metric names; "_t" is the value on the transposed matrix (reading b of O1)
METRICS = ["in", "out", "fpt_from", "fpt_to", "fpt_from_t", "fpt_to_t", "cc", "ecc", "ecc_t",
           "ecc_raw", "ecc_raw_t", "btw", "btw_raw"]


def seed(claim, k=0):
    return zlib.crc32(f"{PAPER_KEY}/{claim}".encode()) + k


# ------------------------------------------------------------------------------------ reading
def get(url, start=None, end=None, tries=5):
    h = {} if start is None else {"Range": f"bytes={start}-{end - 1}"}
    for k in range(tries):
        try:
            r = requests.get(url, headers=h, timeout=60)
            r.raise_for_status()
            if start is not None and len(r.content) != end - start:
                raise IOError("short read")
            return r.content
        except (requests.RequestException, IOError):
            if k == tries - 1:
                raise
            time.sleep(2 ** k)


def snapshot_files(tag=TAG):
    q = ('{ snapshot(datasetId: "%s", tag: "%s") { files(recursive: true) '
         '{ filename size directory id urls } } }' % (DATASET, tag))
    r = requests.post(API, json={"query": q}, timeout=120)
    r.raise_for_status()
    return {f["filename"]: f for f in r.json()["data"]["snapshot"]["files"] if not f["directory"]}


def read_small(files):
    """Every TSV and JSON file of the snapshot, as bytes by name."""
    names = [n for n in files if n.endswith((".tsv", ".json")) or n in ("README", "CHANGES")]
    with ThreadPoolExecutor(16) as ex:
        return dict(zip(names, ex.map(lambda n: get(files[n]["urls"][0]), names)))


def tsv(raw):
    return pd.read_csv(io.BytesIO(raw), sep="\t", encoding="utf-8-sig")


def recordings(files, small):
    """One row per EDF file, with its JSON and its events."""
    rows = []
    for n in sorted(f for f in files if f.endswith("_ieeg.edf")):
        b = n[:-len("_ieeg.edf")]
        j = json.loads(small[b + "_ieeg.json"])
        r = dict(name=n, base=b, sub=n[4:10], period="ictal" if "task-ictal" in n else "interictal",
                 run=int(n.split("run-")[1][:2]), fs=j["SamplingFrequency"],
                 duration=j["RecordingDuration"], size=files[n]["size"], id=files[n]["id"],
                 url=files[n]["urls"][0], onset=np.nan, offset=np.nan)
        if r["period"] == "ictal":
            e = tsv(small[b + "_events.tsv"])
            r["onset"] = float(e.onset[e.trial_type == "sz onset"].iloc[0])
            r["offset"] = float(e.onset[e.trial_type == "sz offset"].iloc[0]) + 1 / r["fs"]
        rows.append(r)
    return pd.DataFrame(rows)


def edf_header(url):
    h = get(url, 0, 256)
    ns = int(h[252:256])
    b = get(url, 256, 256 + 256 * ns)
    lab = [b[16 * i:16 * i + 16].decode("latin1").strip() for i in range(ns)]
    spr = np.array([int(b[216 * ns + 8 * i:216 * ns + 8 * i + 8]) for i in range(ns)])
    return dict(labels=lab, spr=spr, start=int(h[184:192]), n_records=int(h[236:244]),
                record_s=float(h[244:252]), dim=[b[96 * ns + 8 * i:96 * ns + 8 * i + 8].decode("latin1").strip()
                                                 for i in range(ns)],
                scale=(float(b[112 * ns:112 * ns + 8]) - float(b[104 * ns:104 * ns + 8])) / 65535)


def read_edf(url, hdr, t0, t1):
    """Seconds t0 to t1 (whole records of 1 s) of all data channels, in the file's unit."""
    bl = 2 * hdr["spr"].sum()
    raw = np.frombuffer(get(url, hdr["start"] + t0 * bl, hdr["start"] + t1 * bl), "<i2")
    raw = raw.reshape(t1 - t0, -1)
    n = hdr["spr"][0]
    m = len(hdr["labels"]) - 1                 # the last signal is the annotations
    assert (hdr["spr"][:m] == n).all() and hdr["record_s"] == 1.0
    return raw[:, :m * n].reshape(t1 - t0, m, n).transpose(1, 0, 2).reshape(m, -1) * hdr["scale"]


_n, _beta = kaiserord(60, 0.75 / (FS / 2))
BANDSTOP = firwin(_n | 1, [55.375, 64.625], window=("kaiser", _beta), fs=FS, pass_zero="bandstop")
PAD = 4                                        # s; the filter reaches 2.4 s


def epoch_starts(rec):
    """Start of the early, mid and late epochs, and the analysed window, in seconds."""
    if rec["period"] == "interictal":
        return [0.0, 59.0, 118.0], (0.0, 120.0)
    a, b = rec["onset"], rec["offset"]
    return [a, (a + b - 2) / 2, b - 2], (a - 4, b + 4)


def load_epochs(rec, hdr):
    """(3, channels, 512) at 256 Hz, notch filtered, reading only the seconds around each epoch;
    (3, channels), true where the stored trace is constant there; and for an interictal file the first
    epoch again with each channel's offset taken off before the filter, with that offset.

    The first interictal epoch starts at the file's first sample, as in the paper's code, so the filter
    meets a step from zero to the channel's offset there. The second version removes the step; it is used
    only to show how much the edge matters."""
    starts, (w0, w1) = epoch_starts(rec)
    fs, out, flat = int(round(rec["fs"])), [], []
    g = np.gcd(FS, fs)
    for s in starts:
        a = max(int(np.floor(s)) - PAD, int(np.floor(w0)), 0)
        b = min(int(np.ceil(s)) + 2 + PAD, int(np.ceil(w1)), hdr["n_records"])
        raw = read_edf(rec["url"], hdr, a, b)
        flat.append((raw == raw[:, :1]).all(1))
        x = resample_poly(raw, FS // g, fs // g, axis=1, window=("kaiser", 5.0))
        y = fftconvolve(x, BANDSTOP[None], mode="same", axes=1)
        k = int(round((s - a) * FS))
        out.append(y[:, k:k + 512])
        if rec["period"] == "interictal" and s == 0:
            offset = raw.mean(1, keepdims=True)
            x = resample_poly(raw - offset, FS // g, fs // g, axis=1, window=("kaiser", 5.0))
            edge = fftconvolve(x, BANDSTOP[None], mode="same", axes=1)[:, :512], offset[:, 0]
    return np.stack(out), np.stack(flat), edge if rec["period"] == "interictal" else None


# ------------------------------------------------------------------------------------ contacts
def load_atlas():
    im = nib.Nifti1Image.from_bytes(gzip.decompress(get(ATLAS)))
    return np.asarray(im.dataobj).astype(int), im.affine


def contact_table(small, recs, sub, atlas):
    """Good contacts with coordinates, in file order, with SOZ, grey-matter and distance flags.

    One SOZ list per patient, that of its first ictal recording: the lists are the same in all
    recordings of a patient but one (HUP180 interictal run 2 keeps the list before v1.1.3).
    """
    r = recs[(recs["sub"] == sub)].sort_values(["period", "run"]).iloc[0]
    ch = tsv(small[r.base + "_channels.tsv"])
    el = tsv(small[[n for n in small if n.startswith(f"sub-{sub}/") and n.endswith("electrodes.tsv")][0]])
    d = ch.merge(el[["name", "x", "y", "z"]], on="name", how="left", validate="1:1")
    d["index"] = np.arange(len(d))
    d["soz"] = d.status_description.astype(str).str.contains("soz")
    d = d[(d.status == "good") & d.x.notna()].reset_index(drop=True)
    xyz = d[["x", "y", "z"]].to_numpy(float)
    A, aff = atlas
    ijk = np.rint(nib.affines.apply_affine(np.linalg.inv(aff), xyz)).astype(int)
    inside = ((ijk >= 0) & (ijk < A.shape)).all(1)
    d["label"] = np.where(inside, A[tuple(np.clip(ijk, 0, np.array(A.shape) - 1).T)], 0)
    d["grey"] = (d.label > 0) & ~d.label.isin(WHITE)
    keep = [0]
    for i in range(1, len(d)):
        if d.soz[i] or (np.linalg.norm(xyz[keep] - xyz[i], axis=1) >= MIN_MM).all():
            keep.append(i)
    d["spaced"] = np.isin(np.arange(len(d)), keep)
    d["pool"] = d.grey & d.spaced & ~d.soz
    return d


def draw_contacts(d, rng, cap=False):
    """Positions in `d` of one draw. cap=False keeps every SOZ contact (reading a of O4);
    cap=True draws 30 from all eligible contacts when SOZ contacts number 30 or more (reading b)."""
    soz, pool = np.nonzero(d.soz)[0], np.nonzero(d["pool"])[0]
    if cap and len(soz) >= N_CONTACTS:
        return np.sort(rng.choice(np.r_[soz, pool], N_CONTACTS, replace=False))
    k = min(max(N_CONTACTS - len(soz), 0), len(pool))
    return np.sort(np.r_[soz, rng.choice(pool, k, replace=False)]).astype(int)


# ------------------------------------------------------------------------------------ node metrics
@njit(cache=True, error_model="numpy")
def _floyd(L):
    n = L.shape[0]
    D = np.where(L > 0, L, np.inf)
    for i in range(n):
        D[i, i] = 0.0
    for k in range(n):
        for i in range(n):
            a = D[i, k]
            for j in range(n):
                if a + D[k, j] < D[i, j]:
                    D[i, j] = a + D[k, j]
    return D


@njit(cache=True, error_model="numpy")
def _betweenness(L):
    """BCT betweenness_wei (Brandes) on a dense length matrix, zero meaning no link."""
    n = L.shape[0]
    BC = np.zeros(n)
    for u in range(n):
        D = np.full(n, np.inf)
        NP = np.zeros(n)
        P = np.zeros((n, n), np.bool_)
        done = np.zeros(n, np.bool_)
        order = np.empty(n, np.int64)
        D[u] = 0.0
        NP[u] = 1.0
        q = 0
        for _ in range(n):
            v, best = -1, np.inf
            for w in range(n):
                if not done[w] and D[w] < best:
                    v, best = w, D[w]
            if v < 0:
                break
            done[v] = True
            order[q] = v
            q += 1
            for w in range(n):
                if done[w] or L[v, w] <= 0:
                    continue
                d = D[v] + L[v, w]
                if d < D[w]:
                    D[w] = d
                    NP[w] = NP[v]
                    P[w, :] = False
                    P[w, v] = True
                elif d == D[w]:
                    NP[w] += NP[v]
                    P[w, v] = True
        DP = np.zeros(n)
        for k in range(q - 1, 0, -1):
            w = order[k]
            BC[w] += DP[w]
            for v in range(n):
                if P[w, v]:
                    DP[v] += (1 + DP[w]) * NP[v] / NP[w]
    return BC


@njit(cache=True, error_model="numpy")
def _mfpt(W):
    n = W.shape[0]
    P = np.empty((n, n))
    for i in range(n):
        P[i] = W[i] / W[i].sum()
    w = np.linalg.solve(np.eye(n) - P.T + 1.0, np.ones(n))
    Z = np.linalg.inv(np.eye(n) - P + np.ones((n, 1)) * w.reshape(1, n))
    M = np.empty((n, n))
    for i in range(n):
        for j in range(n):
            M[i, j] = (Z[j, j] - Z[i, j]) / w[j]
    return M


@njit(cache=True, error_model="numpy")
def _node(W, transposed):
    """The 13 METRICS of one weight matrix (source, target), zero diagonal."""
    n = W.shape[0]
    out = np.full((13, n), np.nan)
    for i in range(n):
        out[0, i] = W[:, i].sum()
        out[1, i] = W[i].sum()
    L = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if W[i, j] != 0:
                L[i, j] = 1.0 / W[i, j]
    DL, DR = _floyd(L), _floyd(W)
    if np.isfinite(DL).all():
        M = _mfpt(W)
        N = _mfpt(W.T.copy()) if transposed else M
        for i in range(n):
            out[2, i], out[3, i] = M[i].mean(), M[:, i].mean()
            out[4, i], out[5, i] = N[i].mean(), N[:, i].mean()
    for k, D in ((7, DL), (9, DR)):
        for i in range(n):
            a = b = -1.0
            for j in range(n):
                if i != j:
                    if np.isfinite(D[i, j]):
                        a = max(a, D[i, j])
                    if np.isfinite(D[j, i]):
                        b = max(b, D[j, i])
            if a >= 0:
                out[k, i] = a
            if (b if transposed else a) >= 0:
                out[k + 1, i] = b if transposed else a
    out[11], out[12] = _betweenness(L), _betweenness(W)
    S = np.cbrt(W) + np.cbrt(W.T)
    A = (W != 0).astype(np.float64)
    S3, A2 = S @ S @ S, A @ A
    for i in range(n):
        K = A[i].sum() + A[:, i].sum()
        c = S3[i, i] / 2
        out[6, i] = 0.0 if c == 0 else c / (K * (K - 1) - 2 * A2[i, i])
    return out


def node_metrics(M, gd, n_all, sel):
    """(contacts, measures, metrics) for the contacts `sel`, in absolute value (M6)."""
    out = np.empty((len(sel), len(MEASURES), len(METRICS)))
    sub = {k: v[np.ix_(sel, sel)] for k, v in M.items()}
    sub["GD"] = pw.group_delay(gd, n_all, sel)
    for m, k in enumerate(MEASURES):
        v = _node(sub[k], k in pw.SPECTRAL_T)
        out[:, m] = np.abs(v).T
    return out


def rescale(F):
    """0 to 1 over the contacts of one recording, epoch and draw (M6); axis 0 is contacts."""
    lo, hi = np.nanmin(F, 0), np.nanmax(F, 0)
    with np.errstate(invalid="ignore", divide="ignore"):
        return (F - lo) / (hi - lo)


def metrics_of_draw(M, gd, n_all, sel, good, z):
    """Absolute metrics of the contacts `sel`, and the means of the rescaled ones over SOZ (z) and the rest."""
    F = np.full((len(sel), len(MEASURES), len(METRICS)), np.nan)
    F[good[sel]] = node_metrics(M, gd, n_all, sel[good[sel]])       # without constant traces
    R = rescale(F)
    g = np.full((2,) + F.shape[1:], np.nan)
    if z.any():
        g[0] = np.nanmean(R[z], 0)
    if (~z).any():
        g[1] = np.nanmean(R[~z], 0)
    return F, g


def analyse_patient(job):
    """All epochs of one patient. job: recordings (dicts), contact table, draws {set: [positions]}.

    Sets: 'main' holds the 10 draws of the claim's seed, 's1000' to 's4000' those of the other seeds
    (the paper's 13 measures only at contact level), 'cap' reading (b) of O4. Returned per set: F, the
    absolute metrics per contact, and G, the SOZ and non-SOZ means of the rescaled ones. F_edge and G_edge
    hold, for the main draws, the early epoch of each interictal recording without the filter's edge.
    """
    import warnings
    warnings.filterwarnings("ignore", message="(Mean of empty|All-NaN)")
    d, out = job["contacts"], dict(sub=job["sub"], recs=[], F={}, G={}, F_edge=[], G_edge=[], check=[])
    soz = d.soz.to_numpy()
    union = np.unique(np.concatenate([p for s in job["draws"].values() for p in s]))
    at = {p: i for i, p in enumerate(union)}
    chan = d["index"].to_numpy()[union]

    def fetch(r):
        h = edf_header(r["url"])
        return (h,) + load_epochs(r, h)
    with ThreadPoolExecutor(4) as ex:
        loaded = ex.map(fetch, job["recs"])
        for r, (h, X, flat, edge) in zip(job["recs"], loaded):
            names = [h["labels"][c] for c in chan]
            x, flat = X[:, chan], flat[:, chan]
            x[flat] = np.random.default_rng(0).normal(size=(int(flat.sum()), x.shape[2]))   # placeholder, never used
            out["recs"].append((r["period"], r["run"]))
            c = dict(name=r["base"].split("/")[-1], labels_match=names == list(d.name.to_numpy()[union]),
                     units=sorted({h["dim"][i] for i in chan}), flat=[names[i] for i in np.nonzero(flat.any(0))[0]],
                     sd=float(np.median(x.std(2))), peak=float(np.abs(x).max()), conv=0, pairs=0, neg_di=0,
                     n_header_s=h["n_records"], hash=[zlib.crc32(np.round(e, 3).tobytes()) for e in x])
            r3 = np.min([np.abs(np.corrcoef(v)) for v in x], 0)
            if edge is not None:
                alt, offset = edge[0][chan], edge[1][chan]
                d_sd = (alt - x[0]).std(1) / x[0].std(1)
                c.update(offset=np.abs(offset[~flat[0]]), edge_sd=d_sd[~flat[0]])
                alt[flat[0]] = x[0][flat[0]]
            c["twins"] = [(names[i], names[j]) for i, j in zip(*np.nonzero(np.triu(r3, 1) > 0.9999))]
            for e in range(3):
                good = ~flat[e]
                M, gd, nconv = pw.all_measures(x[e])
                off = ~np.eye(len(union), dtype=bool)
                c["neg_di"] += int((M["DI"][off] < 0).sum())
                c["conv"] += int(nconv)
                c["pairs"] += len(union) * (len(union) - 1)
                M = pw.to_weights(M)
                for s, sets in job["draws"].items():
                    for k, p in enumerate(sets):
                        F, g = metrics_of_draw(M, gd, len(union), np.array([at[q] for q in p]), good, soz[p])
                        out["G"].setdefault(s, []).append(g.astype(np.float32))
                        keep = F if s in ("main", "cap") else F[:, :len(pw.MEASURES)]
                        out["F"].setdefault(s, []).append(keep.astype(np.float32))
            if edge is not None:
                good = ~flat[0]
                M, gd, _ = pw.all_measures(alt)
                M, f, g = pw.to_weights(M), [], []
                for p in job["draws"]["main"]:
                    a, b = metrics_of_draw(M, gd, len(union), np.array([at[q] for q in p]), good, soz[p])
                    f.append(a); g.append(b)
                out["F_edge"].append(np.array(f, np.float32)); out["G_edge"].append(np.array(g, np.float32))
            out["check"].append(c)
    nr = len(out["recs"])
    for s in out["G"]:
        out["G"][s] = np.stack(out["G"][s]).reshape(nr, 3, -1, 2, len(MEASURES), len(METRICS))
    for s in out["F"]:
        f = np.stack(out["F"][s])
        out["F"][s] = f.reshape((nr, 3, N_DRAWS) + f.shape[1:])
    out["soz"] = {s: np.array([soz[p] for p in job["draws"][s]]) for s in out["F"]}
    out["pos"] = {s: np.array(job["draws"][s]) for s in out["F"]}
    return out


def without(o, period, run):
    """A patient's results without one recording."""
    k = [i for i, r in enumerate(o["recs"]) if r != (period, run)]
    return dict(o, recs=[o["recs"][i] for i in k], check=[o["check"][i] for i in k],
                F={s: f[k] for s, f in o["F"].items()}, G={s: g[k] for s, g in o["G"].items()})


def blanked(o):
    """A patient's results as missing values, which every test leaves out."""
    return dict(o, F={s: f * np.nan for s, f in o["F"].items()}, G={s: g * np.nan for s, g in o["G"].items()})


def without_edge(o):
    """A patient's main draws with the early interictal epoch free of the filter's edge."""
    F, G, k = o["F"]["main"].copy(), o["G"]["main"].copy(), 0
    for i, (p, _) in enumerate(o["recs"]):
        if p == "interictal":
            F[i, 0], G[i, 0] = o["F_edge"][k], o["G_edge"][k]
            k += 1
    return dict(o, F=dict(o["F"], main=F), G=dict(o["G"], main=G))


def all_draws(o):
    """A patient's results with the draws of all five seeds (50) as the main set."""
    s = ["main"] + [f"s{k}" for k in SEED_STEPS[1:] if f"s{k}" in o["G"]]
    n = len(pw.MEASURES)
    return dict(o, F=dict(o["F"], main=np.concatenate([o["F"][k][..., :n, :] for k in s], 2)),
                G=dict(o["G"], main=np.concatenate([o["G"][k] for k in s], 2)),
                pos=dict(o["pos"], main=np.concatenate([o["pos"][k] for k in s])),
                soz=dict(o["soz"], main=np.concatenate([o["soz"][k] for k in s])))


def nearest_mm(job):
    """Distance from each SOZ and each non-SOZ contact of the first draw to the nearest other one of it."""
    p = job["draws"]["main"][0]
    d = job["contacts"].iloc[p]
    x = d[["x", "y", "z"]].to_numpy(float)
    D = np.linalg.norm(x[:, None] - x[None], axis=2) + np.diag([np.inf] * len(x))
    z = d.soz.to_numpy()
    return D.min(1)[z], D.min(1)[~z]


SEED_STEPS = (0, 1000, 2000, 3000, 4000)


def make_jobs(small, recs, subs, atlas, claim="fig3a-sink-five-measures"):
    """One job per patient. The contact draws are one step shared by every claim, so they take the seed
    of the first claim that uses them; the sets s1000 to s4000 repeat them under the other seeds."""
    tables = {s: contact_table(small, recs, s, atlas) for s in subs}
    jobs = [dict(sub=s, contacts=tables[s], draws={}, recs=recs[recs["sub"] == s].to_dict("records"))
            for s in subs]
    for k in SEED_STEPS:
        rng = np.random.default_rng(seed(claim, k))
        for j in jobs:
            d = j["contacts"]
            sets = [draw_contacts(d, rng) for _ in range(N_DRAWS)]
            j["random"] = bool(0 < N_CONTACTS - d.soz.sum() < d["pool"].sum())
            if k == 0 or j["random"]:
                j["draws"]["main" if k == 0 else f"s{k}"] = sets
    rng = np.random.default_rng(seed(claim, 1))
    for j in jobs:
        if j["contacts"].soz.sum() >= N_CONTACTS:
            j["draws"]["cap"] = [draw_contacts(j["contacts"], rng, cap=True) for _ in range(N_DRAWS)]
    return jobs


def analyse_all(jobs, workers=4):
    """analyse_patient over processes with one linear-algebra thread each, largest patients first."""
    import multiprocessing as mp
    from concurrent.futures import ProcessPoolExecutor
    cost = lambda j: len(j["recs"]) * (j["contacts"].soz.sum() + j["contacts"]["pool"].sum()) ** 2
    order = sorted(jobs, key=cost, reverse=True)
    with ProcessPoolExecutor(workers, mp_context=mp.get_context("spawn")) as ex:
        out = {o["sub"]: o for o in ex.map(analyse_patient, order)}
    return {j["sub"]: out[j["sub"]] for j in jobs}


# ------------------------------------------------------------------------------------ statistics
def _jzs(t, neff, df, r=np.sqrt(2) / 2):
    if not np.isfinite(t):
        return np.nan
    f = lambda g: ((1 + neff * g * r * r) ** -0.5 * (1 + t * t / ((1 + neff * g * r * r) * df)) ** (-(df + 1) / 2)
                   * (2 * np.pi) ** -0.5 * g ** -1.5 * np.exp(-1 / (2 * g)))
    h = lambda u: f(u / (1 - u)) / (1 - u) ** 2          # the half line mapped to 0..1
    return quad(h, 0, 1, limit=200)[0] / (1 + t * t / df) ** (-(df + 1) / 2)


def bf_ttest2(x, y):
    """bayesFactor bf.ttest2: BF10 of an unpaired t test, and the difference of means (x minus y)."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    x, y = x[np.isfinite(x)], y[np.isfinite(y)]
    nx, ny = len(x), len(y)
    if nx < 2 or ny < 2:
        return np.nan, np.nan
    sp = np.sqrt(((nx - 1) * x.var(ddof=1) + (ny - 1) * y.var(ddof=1)) / (nx + ny - 2))
    d = x.mean() - y.mean()
    return _jzs(d / (sp * np.sqrt(1 / nx + 1 / ny)) if sp > 0 else np.nan, nx * ny / (nx + ny), nx + ny - 2), d


def bf_ttest(x, y=0.0):
    """bayesFactor bf.ttest: BF10 of a paired (or one-sample) t test, and the mean difference."""
    v = np.asarray(x, float) - y
    v = v[np.isfinite(v)]
    if len(v) < 2 or v.std() == 0:
        return np.nan, np.nan
    return _jzs(v.mean() / (v.std(ddof=1) / np.sqrt(len(v))), len(v), len(v) - 1), v.mean()


def bf_anova(y, factors, rng, n=20000):
    """BF of the main-effects model over the intercept-only one (Rouder et al. 2012), as bf.anova:
    zero-sum coded fixed effects, one g per factor with a scaled inverse chi-square prior of scale
    1/2, integrated by Monte Carlo. factors: list of label arrays."""
    y = np.asarray(y, float)
    N, Xs = len(y), []
    for f in factors:
        lev = np.unique(f)
        D = (np.asarray(f)[:, None] == lev[None]).astype(float)
        k = len(lev)
        w, V = np.linalg.eigh(np.eye(k) - 1.0 / k)
        Xs.append(D @ V[:, 1:])
    sizes = [x.shape[1] for x in Xs]
    X = np.concatenate(Xs, 1)
    X = X - X.mean(0)
    yt = y - y.mean()
    g = 0.5 / rng.chisquare(1, size=(n, len(Xs)))
    gi = np.repeat(1 / g, sizes, axis=1)
    V = X.T @ X + gi[:, :, None] * np.eye(X.shape[1])
    b = X.T @ yt
    q = np.einsum("j,nj->n", b, np.linalg.solve(V, np.broadcast_to(b, (n, len(b)))[..., None])[..., 0])
    logp = 0.5 * np.log(gi).sum(1) - 0.5 * np.linalg.slogdet(V)[1]
    return float(np.mean(np.exp(logp - (N - 1) / 2 * np.log1p(-q / (yt @ yt)))))


def drop_outliers(v):
    """MATLAB rmoutliers: beyond three scaled median absolute deviations of the median."""
    v = np.asarray(v, float)
    v = v[np.isfinite(v)]
    m = np.median(v)
    return v[np.abs(v - m) <= 3 * 1.4826022185056018 * np.median(np.abs(v - m))]
