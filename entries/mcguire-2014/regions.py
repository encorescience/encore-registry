"""Regions, map claims and region-level analyses for McGuire et al. (2014), ds003772. Peaks are those printed in Tables 1
and 2 (MNI, mm); the 15 mm matching distance is that of the header of claims/mcguire-2014.yaml."""
import io, zlib
import numpy as np
import pandas as pd
from concurrent.futures import ThreadPoolExecutor
from scipy import ndimage as ndi, stats

import model as M
import prep

KEY = "mcguire-2014"
def seed(claim, k=0):
    return zlib.crc32(f"{KEY}/{claim}".encode()) + k

CPP_POS = {"L calcarine": (-12, -81, 6), "R calcarine": (21, -60, 6), "PCC": (-6, -42, 48), "L occipital": (-12, -96, 24)}
CPP_NEG = {"L lat. occipital": (-27, -96, -6), "R lat. occipital": (33, -93, -3)}
RU_POS = {"posterior parietal": (6, -60, 66), "L cerebellum": (-27, -42, -42), "R cerebellum": (30, -45, -48),
          "R aPFC": (33, 60, 18), "R SFG": (30, 3, 66), "R lat. occipital": (33, -90, 6), "R occipitotemporal": (57, -60, -3),
          "L lat. occipital": (-30, -93, 12), "L occipitotemporal": (-48, -63, -3), "R IFJ": (54, 12, 39), "L aPFC": (-36, 57, 18)}
RU_NEG = {"vmPFC": (0, 60, 0), "L MTL": (-21, -24, -12), "R MTL": (24, -21, -15), "PCC": (-3, -48, 36)}
REW_POS = {"R ventral striatum": (6, 9, 0), "L ventral striatum": (-6, 12, -3)}
COMMON = {"R parietal": (33, -69, 30), "L parietal": (-30, -93, 15), "R insula": (33, 21, 6), "DMFC": (3, 18, 51),
          "L insula": (-30, 18, 6), "R lat. PFC": (48, 12, 33), "PCC": (3, -27, 27)}
COMMON_NEG = {"R post. insula 1": (48, -6, -6), "R post. insula 2": (63, 0, 6)}
NAMES = list(COMMON)
RANK = {"reproduced": 2, "partially_reproduced": 1, "not_reproduced": 0}


def atlases(G):
    """Harvard-Oxford labels (25% threshold, left and right apart) on the group mask, as named boolean masks."""
    tsv = lambda n: pd.read_csv(io.BytesIO(prep.fetch(prep.TF.replace("_res-02_", "_") + n)), sep="\t").set_index("index")["name"]
    out = {}
    for a in ("HOCPAL", "HOSPA"):
        v, aff = prep.template_file(f"atlas-{a}_desc-th25_dseg.nii.gz"); g = prep.on_grid(v, aff)[G.mask]
        for i, n in tsv(f"atlas-{a}_dseg.tsv").items():
            out[n] = g == i
    def pick(*keys, side=""):
        return np.any([m for n, m in out.items() if n.startswith(side) and any(k in n for k in keys)], 0)
    near = lambda a, mm=6: _dilate(G, a, mm)
    sfg = {s: pick("Superior Frontal Gyrus", side=s) for s in ("Left", "Right")}
    mfg = {s: pick("Middle Frontal Gyrus", side=s) for s in ("Left", "Right")}
    return {"visual": pick("Intracalcarine", "Occipital Pole", "Lateral Occipital", "Occipital Fusiform", "Lingual", "Cuneal"),
            # the atlas has no sulci; the superior frontal sulcus is where its two gyri come within 6 mm of each other
            "SFS L": (sfg["Left"] & near(mfg["Left"])) | (mfg["Left"] & near(sfg["Left"])),
            "SFS R": (sfg["Right"] & near(mfg["Right"])) | (mfg["Right"] & near(sfg["Right"])),
            "ventral striatum": pick("Accumbens"), "MTL": pick("Hippocampus", "Amygdala", "Parahippocampal"),
            "STG": pick("Superior Temporal Gyrus"), "L lat. PFC": pick("Middle Frontal Gyrus", "Inferior Frontal Gyrus", side="Left"),
            "DMFC": pick("Juxtapositional", "Paracingulate", "Cingulate Gyrus, anterior") |
                    (pick("Superior Frontal Gyrus") & (np.abs(G.xyz[:, 0]) <= 15)),
            "cingulate": pick("Paracingulate", "Cingulate Gyrus, anterior"), "all": out}


def _dilate(G, a, mm):
    v = np.zeros(G.mask.shape, bool); v[G.mask] = a
    return (ndi.distance_transform_edt(~v) * 3 <= mm)[G.mask]


def sphere(G, peak, mm):
    return np.linalg.norm(G.xyz - np.array(peak, float), axis=1) <= mm + 1e-6


# --- map claims ----------------------------------------------------------------
def found(G, k, peaks, sign, names=None):
    return {n: G.near(k, p, sign)[0] > 0 for n, p in peaks.items() if names is None or n in names}


def _inside(k, mask, sign):
    return bool((sign * k[mask] > 0).any())


def judge_fig3_cpp(G, A, K):
    k = K["cpp"]; f = found(G, k, COMMON, 1)
    r = {"visual": _inside(k, A["visual"], 1), "DMFC": f["DMFC"], "PCC": f["PCC"],
         "SFS": _inside(k, A["SFS L"], 1) and _inside(k, A["SFS R"], 1), "insulae": f["R insula"] and f["L insula"],
         "-VS": _inside(k, A["ventral striatum"], -1), "-MTL": _inside(k, A["MTL"], -1), "-STG": _inside(k, A["STG"], -1),
         "-L PFC": _inside(k, A["L lat. PFC"], -1)}
    n = sum(r.values()); return ("reproduced" if n == 9 else "partially_reproduced" if r["visual"] and n > 4.5 else "not_reproduced"), r


def judge_fig3_ru(G, A, K):
    k = K["ru"]; f = found(G, k, COMMON, 1); p = found(G, k, RU_POS, 1); m = found(G, k, RU_NEG, -1)
    r = {"parietal": p["posterior parietal"], "cerebellum": p["L cerebellum"] and p["R cerebellum"], "DMFC": f["DMFC"],
         "ant.+lat. PFC": (p["R aPFC"] or p["L aPFC"]) and (p["R IFJ"] or f["R lat. PFC"]),
         "SFS": p["R SFG"] and _inside(k, A["SFS L"], 1), "insulae": f["R insula"] and f["L insula"],
         "-vmPFC": m["vmPFC"], "-MTL": m["L MTL"] and m["R MTL"]}
    n = sum(r.values()); return ("reproduced" if n == 8 else "partially_reproduced" if r["parietal"] and n > 4 else "not_reproduced"), r


def judge_fig3_rew(G, A, K):
    k = K["rew"]; f = found(G, k, COMMON, 1); v = {s: G.near(k, REW_POS[s + " ventral striatum"], 1, side=s)[0] > 0 for s in "LR"}
    r = {"VS": v["L"] and v["R"], "DMFC": f["DMFC"], "insulae": f["R insula"] and f["L insula"], "parietal": f["R parietal"] and f["L parietal"]}
    n = sum(r.values()); return ("reproduced" if n == 4 else "partially_reproduced" if r["VS"] and n > 1 else "not_reproduced"), r


def conj(G, K, name):
    s = {"cpp": [(1, "cpp"), (1, "cpp-ru"), (1, "cpp-rew")], "ru": [(1, "ru"), (-1, "cpp-ru"), (1, "ru-rew")],
         "rew": [(1, "rew"), (-1, "cpp-rew"), (-1, "ru-rew")], "all": [(1, "cpp"), (1, "ru"), (1, "rew")]}[name[:-1]]
    return G.conjunction([g * K[m] for g, m in s], 1 if name[-1] == "+" else -1)


def judge_cpp_pos(G, A, K):
    r = found(G, conj(G, K, "cpp+"), CPP_POS, 1); c = r["L calcarine"] or r["R calcarine"]
    return ("reproduced" if c and r["PCC"] else "partially_reproduced" if c else "not_reproduced"), r


def judge_cpp_neg(G, A, K):
    r = found(G, conj(G, K, "cpp-"), CPP_NEG, -1); n = sum(r.values())
    return ["not_reproduced", "partially_reproduced", "reproduced"][n], r


def judge_ru_pos(G, A, K):
    r = found(G, conj(G, K, "ru+"), RU_POS, 1)
    cb = r["L cerebellum"] and r["R cerebellum"]; lo = r["R lat. occipital"] or r["L lat. occipital"]; ap = r["R aPFC"] or r["L aPFC"]
    o = "reproduced" if r["posterior parietal"] and cb and lo and ap else \
        "partially_reproduced" if r["posterior parietal"] and (r["L cerebellum"] or r["R cerebellum"] or lo or ap) else "not_reproduced"
    return o, r


def judge_ru_neg(G, A, K):
    r = found(G, conj(G, K, "ru-"), RU_NEG, -1)
    return ("reproduced" if all(r.values()) else "partially_reproduced" if r["vmPFC"] or (r["L MTL"] and r["R MTL"]) else "not_reproduced"), r


def judge_rew(G, A, K):
    k = conj(G, K, "rew+"); r = {n: G.near(k, p, 1, side=n[0])[0] > 0 for n, p in REW_POS.items()}
    r["negative cluster"] = bool((conj(G, K, "rew-") != 0).any()); n = r["R ventral striatum"] + r["L ventral striatum"]
    return ("reproduced" if n == 2 and not r["negative cluster"] else "partially_reproduced" if n else "not_reproduced"), r


def judge_three(G, A, K):
    r = found(G, conj(G, K, "all+"), COMMON, 1); n = sum(r.values())
    return ("reproduced" if n == 7 else "partially_reproduced" if n >= 4 and r["DMFC"] else "not_reproduced"), r


def judge_three_neg(G, A, K):
    r = found(G, conj(G, K, "all-"), COMMON_NEG, -1)
    return ("reproduced" if any(r.values()) else "not_reproduced"), r


def judge_residual(G, A, k):
    """fig6a: positive clusters in DMFC; two separate ones, one superior and one rostral, inferior and cingulate."""
    t, full = G.clusters(np.where(k > 0, k, 0)); cl = []
    for c in t.itertuples():
        w = (full == c.label) & A["DMFC"]
        if w.any():
            q = w & (k == k[w].max())
            cl.append(dict(voxels=int(c.voxels), in_dmfc=int(w.sum()), peak_t=round(float(k[w].max()), 2), xyz=G.xyz[q][0].astype(int).tolist(),
                           com=G.xyz[w].mean(0), cing=bool((w & A["cingulate"]).any())))
    two = any(a["com"][2] > b["com"][2] and b["com"][1] > a["com"][1] and b["cing"] for a in cl for b in cl if a is not b)
    for c in cl: c["com"] = c["com"].round().astype(int).tolist()
    return ("reproduced" if two else "partially_reproduced" if cl else "not_reproduced"), cl


CONTRASTS = {"cpp": (1, 0, 0), "ru": (0, 1, 0), "rew": (0, 0, 1), "cpp-ru": (1, -1, 0), "cpp-rew": (1, 0, -1), "ru-rew": (0, 1, -1)}


def corrected_maps(G, main, reading, need, sd, thr=None):
    i = M.MAP_READINGS.index(reading)
    return {n: G.corrected(np.tensordot(np.array(CONTRASTS[n], np.float32), main[:, i], (0, 1)), sd, thr)[1] for n in need}


def run_maps(G, A, main, claim, need, judge, base, show=True):
    """One map claim: every reading under the claim's seed, four more seeds for the three HRFs with O1a, O6a and O9a, and the
    two-sided cluster-defining threshold as a variant for the same readings."""
    res = {}
    for r in M.MAP_READINGS:
        res[r] = judge(G, A, corrected_maps(G, main, r, need, seed(claim)))
    t = pd.DataFrame([dict(reading=" ".join(r), outcome=o, **{k: ("yes" if v else "-") for k, v in f.items()}) for r, (o, f) in res.items()])
    sub = [r for r in M.MAP_READINGS if r[0] + r[2] + r[3] == "aaa"]
    best = lambda rs, sd, thr=None: {r: judge(G, A, corrected_maps(G, main, r, need, sd, thr))[0] for r in rs}
    top = max((o for o, _ in res.values()), key=RANK.get)
    seeds = [max((res[r][0] for r in sub), key=RANK.get)] + [max(best(sub, seed(claim, k)).values(), key=RANK.get) for k in (1000, 2000, 3000, 4000)]
    strict = best(sub, seed(claim), stats.t.isf(.0005, G.n - 1))
    adopted = base if res[base][0] == top else next(r for r in M.MAP_READINGS if res[r][0] == top)
    if show:
        # readings that give the same row are printed once
        g = t.drop(columns="reading").assign(n=1).groupby(list(t.columns[1:]), sort=False).n.sum().reset_index()
        print("readings (O1 HRF O6 O9) by what they find, n = number of the", len(t), "readings\n" + g.to_string(index=False))
        print("outcome counts:", t.outcome.value_counts().to_dict(), "| by HRF:", {h: pd.Series([res[r][0] for r in res if r[1] == h]).value_counts().to_dict() for h in M.HRF}); print("base reading", " ".join(base), "->", res[base][0])
        print("best outcome:", top, "| adopted reading:", " ".join(adopted))
        print("best outcome over the", len(sub), "readings with O1a, O6a and O9a, five seeds:", seeds)
        print("the same readings with a two-sided cluster-defining p < 0.001:", pd.Series(strict).value_counts().to_dict())
    return dict(outcome=top, adopted=adopted, table=t, seeds=seeds)


def peak_table(G, main, reading, k, peaks, sign, columns=("cpp", "ru", "rew")):
    """For printed peaks: t of each effect at the peak itself, and the surviving voxels of map k within 15 mm."""
    i = M.MAP_READINGS.index(reading); T = [M.tmap(main[:, i, j]) for j in range(3)]; out = []
    for n, p in peaks.items():
        at = np.flatnonzero((G.xyz == np.array(p)).all(1)); v, d, t = G.near(k, p, sign)
        out.append(dict(region=n, peak=p, **{"t_" + c: (round(float(T[j][at[0]]), 2) if len(at) else None) for j, c in enumerate(columns)},
                        surviving_within_15mm=v, nearest_mm=round(d, 1), top_t=t))
    return pd.DataFrame(out).round(2)


# --- region-level --------------------------------------------------------------
class Regions:
    """Mean time courses of regions, and first-level pieces kept per participant."""
    def __init__(self, d, Y, motion, G):
        self.G, self.Y, self.subs = G, Y, sorted(Y)
        self.F = {s: M.First(d[d["sub"] == s], motion[s]) for s in self.subs}
        self.index = {s: d.index[d["sub"] == s] for s in self.subs}

    def each(self, fn):
        with ThreadPoolExecutor(4) as p:
            return list(p.map(fn, self.subs))

    def series(self, masks):
        """{participant: (904, regions)}; masks is a list, or a function of the participant that gives one."""
        def one(s):
            m = masks(s) if callable(masks) else masks
            return np.column_stack([self.Y[s][:, w].astype(np.float32).mean(1) for w in m]).astype(float)
        return dict(zip(self.subs, self.each(one)))


def best_reading(table, base):
    """Outcome of a claim judged 'under one reading': the best over the rows; adopted is the base row when it attains it."""
    top = max(table.outcome, key=RANK.get)
    ok = table[table.outcome == top]
    return top, (base if (ok.reading == base).any() else ok.reading.iloc[0])


def ppi(f, target, physio, o1="a", standard=True):
    """Figure S5 regression for one participant. target (trials, regions); physio (trials, 2): CPP region, RU region.
    Returns coefficients of CPPxCPPregion, CPPxRUregion, RUxCPPregion, RUxRUregion per target region."""
    k = ~f.nuis; x = f.x[k]; z = lambda v: (v - v.mean(0)) / v.std(0, ddof=1)
    c, u = z(x["cpp_" + o1].to_numpy()), z(x["ru_" + o1].to_numpy()); P = z(physio[k]); T = target[k]
    T = z(T) if standard else T
    A = np.column_stack([c * P[:, 0], c * P[:, 1], u * P[:, 0], u * P[:, 1], c, u, P, np.ones(len(x)), x.rew, x.X, np.abs(x.X - 150), x.delta])
    return np.linalg.lstsq(A, T, rcond=None)[0][:4]


def tents(f, large):
    """Movie S1: 13 tent functions every 2.5 s from 0 to 30 s for the trials in `large`, 13 for the other valid trials."""
    lag = np.concatenate([(np.arange(prep.NVOL) * prep.TR + prep.TR / 2)[:, None] - np.where(f.x.run == r + 1, f.x.onset, np.inf)[None] for r in range(4)])
    use = [large & ~f.nuis, ~large & ~f.nuis]
    return np.column_stack([np.clip(1 - np.abs(lag[:, w] - 2.5 * j) / 2.5, 0, None).sum(1) for w in use for j in range(13)])
