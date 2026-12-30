"""The criteria of claims/rockhill-2024.yaml, applied to the results of numbers_seeg.participant.

A run of the tests is described by `View`: a seed (0 to 4), a reading of M5 (inter-trial window, "a" or "b"), of M8 (value
of an area, "a" each label by itself, "b" cortex and white matter pooled), of M9 (all formats, "a" lowest accuracy, "b"
all trials together), of M11 (significant points, "a" one-sample cluster test, "b" two-sample cluster test, "b05" the
same at alpha 0.05, "c" image above 0.025) and of the parietal lobe (with or without postcentral). The defaults are the
readings the claims file calls best supported. Lobes, bands and rules are those of M8, M11 and the criteria.
Band edges are taken as 4 <= theta < 8 <= alpha < 13 <= beta <= 30 < gamma (standard choice).
"""
from dataclasses import dataclass, replace
from itertools import combinations, permutations

import numpy as np
import pandas as pd

from numbers_seeg import FORMATS, FREQS, IGNORE, THRESH, TIMES

FRONTAL = ("superiorfrontal rostralmiddlefrontal caudalmiddlefrontal parsopercularis parstriangularis parsorbitalis "
           "lateralorbitofrontal medialorbitofrontal precentral paracentral frontalpole").split()
PARIETAL = "superiorparietal inferiorparietal supramarginal precuneus".split()
TEMPORAL = ("superiortemporal middletemporal inferiortemporal bankssts fusiform transversetemporal entorhinal temporalpole "
            "parahippocampal").split()
R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
F = np.concatenate([[np.nan], FREQS])              # row 0 is the voltage, in no band
BANDS = {"theta": (F >= 4) & (F < 8), "alpha": (F >= 8) & (F < 13), "beta": (F >= 13) & (F <= 30), "gamma": F > 30,
         "high-frequency broadband": (F >= 70) & (F <= 150), "theta to low beta": (F >= 4) & (F <= 20),
         "4 to 30 Hz": (F >= 4) & (F <= 30), "other": (F < 4) | (F > 30)}


@dataclass(frozen=True)
class View:
    seed: int = 0
    m5: str = "a"
    m8: str = "a"
    m9: str = "a"
    m11: str = "a"
    postcentral: bool = False
    onset: bool = False                            # variant: auditory formats with time zero at the sound's onset


class Results:
    def __init__(self, contacts):
        self.c = contacts
        self.acc = np.stack([q["acc"] for q in contacts])             # contacts x seeds x M5 readings x (4 formats, all)
        self.label = np.array([q["label"] for q in contacts])
        self.sub = np.array([q["sub"] for q in contacts], dtype=object)
        self.name = np.array([q["name"] for q in contacts], dtype=object)
        self.used = np.array([lab != "none" and not any(k in lab.lower() for k in IGNORE) for lab in self.label])
        self.pooled = np.array([lab[4:] if lab.startswith("ctx-") else lab[3:] if lab.startswith("wm-") else lab for lab in self.label])
        self.parcel = np.array([p[3:] if p[:3] in ("lh-", "rh-") else p for p in self.pooled])
        self.hemi = np.array(["left" if p.startswith(("lh-", "Left")) else "right" if p.startswith(("rh-", "Right")) else "" for p in self.pooled])
        self.maps = {}

    def score(self, fmt, v):
        a = self.acc[:, v.seed, "ab".index(v.m5)]
        if fmt == "all formats":
            return a[:, :4].min(1) if v.m9 == "a" else (a[:, 4] if v.seed == 0 else np.full(len(a), np.nan))
        if v.onset and fmt in ("spoken", "beeps"):
            return self.variant("sound onset as time zero", fmt)
        return a[:, FORMATS.index(fmt)]

    def variant(self, key, fmt):
        return np.array([q["variants"][key, fmt] for q in self.c])

    def lobe(self, v, arabic=False):
        par = PARIETAL + (["postcentral"] if v.postcentral and not arabic else [])
        d = {**{p: "frontal" for p in FRONTAL}, **{p: "parietal" for p in par}, **{p: "temporal" for p in TEMPORAL}}
        return np.array([d.get(p, "other") for p in self.parcel])

    # --- M8
    def regions(self, score, v):
        """Value (mean accuracy of significant contacts), significant contacts and contacts of every region."""
        key = self.label if v.m8 == "a" else self.pooled
        d = pd.DataFrame(dict(region=key, parcel=self.parcel, hemi=self.hemi, s=score, sub=self.sub))[self.used]
        g = d.groupby("region").agg(parcel=("parcel", "first"), hemi=("hemi", "first"), contacts=("s", "size"))
        sig = d[d.s > THRESH].groupby("region").s.agg(["mean", "size"])
        g["value"], g["significant"] = sig["mean"], sig["size"]
        g["participants"] = d[d.s > THRESH].groupby("region")["sub"].nunique()
        return g.dropna(subset="value").sort_values("value", ascending=False)

    def area(self, score, v, parcels, hemi, regions=None):
        """An area's value: M8 (a) its highest label, M8 (b) the mean over its significant contacts pooled."""
        g = self.regions(score, v) if regions is None else regions
        m = g.parcel.isin(parcels) & (g.hemi == hemi)
        if not m.any():
            return np.nan
        return g.value[m].max() if v.m8 == "a" else np.average(g.value[m], weights=g.significant[m])

    def count(self, score, parcels, hemi):
        m = self.used & np.isin(self.parcel, parcels) & (self.hemi == hemi)
        return int((score[m] > THRESH).sum()), int(m.sum()), len(set(self.sub[m]))

    # --- M10
    def best(self, score, n=3):
        """Every ordered set of the n contacts with the highest accuracy, ties giving more than one (at most 60000)."""
        cut = np.sort(score)[::-1][n - 1]
        top = np.flatnonzero(score > cut)
        tie = np.flatnonzero(np.isclose(score, cut))
        out = []
        for extra in combinations(tie, n - len(top)):
            s = np.concatenate([top, extra]).astype(int)
            for p in permutations(s):
                if all(score[p[i]] >= score[p[i + 1]] - 1e-9 for i in range(n - 1)):
                    out.append(p)
            if len(out) >= 60000:
                break
        return out

    def show(self, i, score):
        return f"sub-{self.sub[i]} {self.name[i]} ({self.label[i]}) {score[i]:.3f}"

    # --- M11
    def points(self, i, fmt, v):
        """(significant, positive) masks, 51 x 501, of one contact."""
        if v.onset and fmt in ("spoken", "beeps"):
            fmt += ", sound onset"
        it = self.c[i]["items"].get((v.seed, v.m5, fmt))
        if it is None or it[v.m11] is None:
            return None
        shape = (51, len(TIMES))
        return tuple(np.unpackbits(it[k], count=shape[0] * shape[1]).reshape(shape).astype(bool) for k in (v.m11, "positive"))

    def feature_maps(self, fmt, v):
        """Figure 9: contacts in which a point is significant, those where it is positive, summed accuracy."""
        key = (fmt, v.seed, v.m5, v.m11, v.onset)
        if key not in self.maps:
            s = self.score(fmt, v)
            m = np.zeros((3, 51, len(TIMES)))
            for i in np.flatnonzero(s > THRESH):
                sig, pos = self.points(i, fmt, v)
                m[0] += sig
                m[1] += sig & pos
                m[2] += sig * s[i]
            self.maps[key] = m
        return self.maps[key]


def rank(ok, partial):
    return R if ok else P if partial else N


def best_outcome(outs):
    return R if R in outs else P if P in outs else N


def median(g):
    return g.value.median()


# --- regions ---------------------------------------------------------------------------------------------------------
def left_parietal_lingual(res, v):
    g = res.regions(res.score("all formats", v), v)
    par = PARIETAL + (["postcentral"] if v.postcentral else [])
    isl, isp = (g.hemi == "left") & (g.parcel == "lingual"), (g.hemi == "left") & g.parcel.isin(par)
    s = res.score("all formats", v)
    a, b = res.area(s, v, ["lingual"], "left", g), res.area(s, v, par, "left", g)
    rest = g.value[~(isl | isp)].max()
    return rank(a > rest and b > rest, a > median(g) and b > median(g)), dict(lingual=a, left_parietal=b, best_other=rest, median=median(g))


def bilateral_parietal(res, v):
    s = res.score("all formats", v)
    par = PARIETAL + (["postcentral"] if v.postcentral else [])
    g = res.regions(s, v)
    L, Rr = res.count(s, par, "left"), res.count(s, par, "right")
    x = res.area(s, v, ["inferiorparietal"], "left", g)
    one, two = L[0] > 0 and Rr[0] > 0, x > median(g)
    return rank(one and two, one or two), dict(left=L, right=Rr, left_inferiorparietal=x, median=median(g))


def above_median(res, v, fmt, areas, partial):
    s = res.score(fmt, v)
    g = res.regions(s, v)
    val = {f"{h} {n}": res.area(s, v, p, h, g) for n, p, h in areas}
    n = sum(x > median(g) for x in val.values())
    return rank(n == len(areas), n >= partial), dict(val, median=median(g))


def putamen_first(res, v):
    out, info = [], {}
    for fmt in ("beeps", "spoken"):
        g = res.regions(res.score(fmt, v), v)
        g = g[~g.index.str.startswith(("ctx-", "wm-", "lh-", "rh-"))]
        out.append(len(g) > 0 and g.index[0] == "Left-Putamen")
        info[fmt] = [f"{k} {r.value:.3f} ({r.significant:.0f}/{r.contacts})" for k, r in g.iterrows()]
    return rank(all(out), any(out)), info


def putamen_similar(res, v):
    s = res.score("spoken", v)
    p = res.area(s, v, ["Left-Putamen"], "left")
    st = [res.area(s, v, ["superiortemporal"], h) for h in ("left", "right")]
    n = sum(abs(p - x) <= 0.1 * x for x in st)
    return rank(n == 2, n == 1), dict(putamen=p, left_superiortemporal=st[0], right_superiortemporal=st[1])


def spoken_best_cortex(res, v, parcels=("superiortemporal",)):
    s = res.score("spoken", v)
    g = res.regions(s, v)
    pre = ("ctx-", "wm-") if v.m8 == "a" else ("lh-", "rh-")
    c = g[g.index.str.startswith(pre)]
    val = [res.area(s, v, parcels, h, g) for h in ("left", "right")]
    rest = c.value[~c.parcel.isin(parcels)]
    return rank(min(val) > rest.max(), min(val) > median(g)), dict(left=val[0], right=val[1], best_other=f"{rest.idxmax()} {rest.max():.3f}",
                                                                 above_right=int((rest > val[1]).sum()), above_left=int((rest > val[0]).sum()), median=median(g))


def dots_left_parietal(res, v, lobes=False):
    s = res.score("dots", v)
    par = PARIETAL + (["postcentral"] if v.postcentral else [])
    g = res.regions(s, v)
    x = res.area(s, v, par, "left", g)
    if lobes:                                     # second form of M8 (b): against the other lobes of both hemispheres
        lb = res.lobe(v)
        rest = pd.Series({f"{h} {l}": s[(lb == l) & (res.hemi == h) & (s > THRESH)].mean() for l in ("frontal", "parietal", "temporal")
                          for h in ("left", "right") if (l, h) != ("parietal", "left")})
    else:
        rest = g.value[~(g.parcel.isin(par) & (g.hemi == "left"))]
    return rank(x > rest.max(), x > median(g)), dict(left_parietal=x, best_other=f"{rest.idxmax()} {rest.max():.3f}", above=int((rest > x).sum()), median=median(g))


def dots_right_lower(res, v, which="a"):
    s, lb = res.score("dots", v), res.lobe(v)
    m = lambda h: (lb == "parietal") & (res.hemi == h) & ((s > THRESH) if which == "a" else True)
    a, b = s[m("left")].mean(), s[m("right")].mean()
    return R if b < a else N, dict(left=a, right=b, n=(int(m("left").sum()), int(m("right").sum())))


# --- best contacts ---------------------------------------------------------------------------------------------------
def top_three(res, v, fmt, test):
    s = res.score(fmt, v)
    sets = res.best(s)
    outs = [test(res, t) for t in sets]
    k = outs.index(best_outcome(outs))
    by = {o: len({frozenset(t) for t, x in zip(sets, outs) if x == o}) for o in (R, P, N) if o in outs}
    return outs[k], dict(choices_by_outcome=by, contacts=[res.show(i, s) for i in sets[k]], choices=len({frozenset(t) for t in sets}), idx=sets[k])


def t_all(res, t):
    want = [("lingual", "left"), ("fusiform", "right"), ("superiorfrontal", None)]
    hit = lambda i, w: res.used[i] and res.parcel[i] == w[0] and (w[1] is None or res.hemi[i] == w[1])
    return rank(all(hit(i, w) for i, w in zip(t, want)), sum(any(hit(i, w) for i in t) for w in want) >= 2)


def t_beeps(res, t, parcels=("superiortemporal",)):
    h = [res.hemi[i] for i in t if res.parcel[i] in parcels]
    return rank(sorted(h) == ["left", "right", "right"], len(h) >= 2)


def t_spoken(res, t, parcels=("superiortemporal",)):
    n = sum(res.parcel[i] in parcels and res.hemi[i] == "left" for i in t)
    return rank(n == 3, n == 2)


def t_arabic(res, t, border=("lateraloccipital",)):
    groups = [set(border), {"middletemporal"}, {"superiorparietal"}]
    n = max(sum(res.parcel[i] in g for i, g in zip(p, groups)) for p in permutations(t))
    return rank(n == 3, n == 2)


def t_dots(res, t):
    near = "superiorparietal inferiorparietal supramarginal precuneus postcentral lateraloccipital cuneus".split()
    m = [i for i in t if res.parcel[i] in near]
    return rank(len(m) == 3 and any(res.parcel[i] == "superiorparietal" for i in m) and len({res.hemi[i] for i in m}) == 2, len(m) >= 2)


# --- spectral features -----------------------------------------------------------------------------------------------
def share(sig, pos, band):
    """Significant points of a band and the share of them that are positive."""
    m = sig[BANDS[band]]
    return int(m.sum()), (pos[BANDS[band]][m].mean() if m.any() else np.nan)


def over_sets(res, v, fmt, test, prefer=None):
    s = res.score(fmt, v)
    seen, outs = set(), []
    sets = res.best(s)
    if prefer:                                     # among tied choices, those with most contacts in the named parcel
        n = [sum(res.parcel[i] == prefer for i in t) for t in sets]
        sets = [t for t, k in zip(sets, n) if k == max(n)]
    for t in sets:
        if frozenset(t) in seen:
            continue
        seen.add(frozenset(t))
        pts = [res.points(i, fmt, v) for i in t]
        if any(p is None for p in pts):
            outs.append((N, dict(note="a best contact is below the threshold")))
            continue
        o, info = test(res, t, pts)
        outs.append((o, dict(info, contacts=[res.show(i, s) for i in t], choices=len(seen))))
    k = [o for o, _ in outs].index(best_outcome([o for o, _ in outs]))
    outs[k][1].update(choices=len(seen), choices_by_outcome={o: sum(x == o for x, _ in outs) for o in (R, P, N) if any(x == o for x, _ in outs)})
    return outs[k]


def s_beeps(res, t, pts):
    held, first, info = 0, 0, {}
    for i, (sig, pos) in zip(t, pts):
        g, lo = share(sig, pos, "gamma"), share(sig, pos, "theta to low beta")
        b = BANDS["gamma"] | BANDS["theta to low beta"]
        p = (sig & pos)[b]
        early = p[:, TIMES < 0].sum() / max(p.sum(), 1)
        a = g[0] > 0 and g[1] > 0.5 and lo[0] > 0 and lo[1] > 0.5
        first += a
        held += a and early > 0.5
        info[res.name[i]] = f"gamma {g[0]} points, {g[1]:.2f} positive; theta to low beta {lo[0]}, {lo[1]:.2f}; positive before 0 s {early:.2f}"
    return rank(held == 3, held >= 1 or first == 3), info


def s_spoken(res, t, pts, parcels=("superiortemporal",)):
    use = [(i, p) for i, p in zip(t, pts) if res.parcel[i] in parcels]
    one, two, info = [], [], {}
    for i, (sig, pos) in use:
        h, th, al = (share(sig, pos, b) for b in ("high-frequency broadband", "theta", "alpha"))
        one.append(h[0] > 0 and h[1] > 0.5)
        two.append(th[0] > 0 and th[1] < 0.5 and al[0] > 0 and al[1] < 0.5)
        neg = (sig & ~pos)[BANDS["theta"] | BANDS["alpha"]].any(0)
        span = f"{TIMES[neg].min():.2f} to {TIMES[neg].max():.2f} s, {neg.mean() * 2:.2f} s in all" if neg.any() else "none"
        info[res.name[i]] = f"high-frequency {h[0]} points, {h[1]:.2f} positive; theta {th[0]}, {th[1]:.2f}; alpha {al[0]}, {al[1]:.2f}; decreases {span}"
    ok = lambda x: len(x) > 0 and (all(x) or sum(x) >= 2)          # readings (a) all of them, (b) at least two
    both = [a and b for a, b in zip(one, two)]
    return rank(ok(both), ok(one) or ok(two)), dict(info, superior_temporal=len(use))


def pooled(pts, band):
    k = [share(*p, band) for p in pts]
    n = sum(a for a, _ in k)
    return n, sum(a * b for a, b in k if a) / n if n else np.nan


def s_arabic(res, t, pts):
    al, h = pooled(pts, "alpha"), pooled(pts, "high-frequency broadband")
    one, two = al[0] > 0 and 0 < al[1] < 1, h[0] > 0 and h[1] > 0.5
    tot = sum(p[0][1:].sum() for p in pts)
    info = {b: f"{pooled(pts, b)[0]} points ({pooled(pts, b)[0] / max(tot, 1):.2f} of all), {pooled(pts, b)[1]:.2f} positive" for b in ("theta", "alpha", "beta", "gamma", "high-frequency broadband")}
    return rank(one and two, one or two), info


def s_dots(res, t, pts):
    al, be, h = (pooled(pts, b) for b in ("alpha", "beta", "high-frequency broadband"))
    n = sum([al[0] > 0 and al[1] < 0.5, be[0] > 0 and be[1] < 0.5, h[0] > 0 and h[1] > 0.5])
    info = {b: f"{pooled(pts, b)[0]} points, {pooled(pts, b)[1]:.2f} positive" for b in ("alpha", "beta", "high-frequency broadband")}
    for i, p in zip(t, pts):
        info[res.name[i]] = ", ".join(f"{b} {share(*p, b)[0]}/{share(*p, b)[1]:.2f}" for b in ("alpha", "beta", "high-frequency broadband"))
    return rank(n == 3, n == 2), info


# --- feature maps (Figure 9) -----------------------------------------------------------------------------------------
def well_represented(res, v):
    info, n = {}, 0
    for f in FORMATS:
        m = res.feature_maps(f, v)[0]
        q = m / max(m[1:].max(), 1)
        a, b = q[BANDS["4 to 30 Hz"]].mean(), q[BANDS["other"]].mean()
        n += a > b
        info[f] = f"4 to 30 Hz {a:.3f}, other {b:.3f}, contacts at the peak {m[1:].max():.0f}"
    return rank(n == 4, n >= 2), info


def auditory_high(res, v):
    info, inc, full = {}, [], []
    for f in ("spoken", "beeps", "arabic", "dots"):
        m = res.feature_maps(f, v)
        q = m[0] / max(m[0][1:].max(), 1)
        h = BANDS["high-frequency broadband"]
        n = m[0][h].sum()
        pos = m[1][h].sum() / n if n else np.nan
        a, b = q[h].mean(), q[BANDS["4 to 30 Hz"]].mean()
        info[f] = f"70 to 150 Hz map {a:.3f}, {pos:.2f} positive; 4 to 30 Hz map {b:.3f}"
        if f in ("spoken", "beeps"):
            inc.append(n > 0 and pos > 0.5)
            full.append(n > 0 and pos > 0.5 and a < b)
    return rank(all(full), all(inc) or any(full)), info


def positive_share(m, band):
    with np.errstate(invalid="ignore", divide="ignore"):
        return (m[1] / m[0])[BANDS[band]]


def direction(res, v):
    info, one = {}, True
    for f in FORMATS:
        m = res.feature_maps(f, v)
        th, be = (np.nanmean(positive_share(m, b)) if m[0][BANDS[b]].any() else np.nan for b in ("theta", "beta"))
        info[f] = f"theta {th:.2f}, beta {be:.2f} positive"
        if f != "spoken":
            one &= th > 0.5 and be > 0.5
        else:
            y = positive_share(m, "beta")
            has = ~np.isnan(y).all(0)
            y, t = np.nanmean(y[:, has], 0), TIMES[has]
            cuts = [c for c in TIMES[(TIMES >= -0.75) & (TIMES <= 0.75)] if (t < c).any() and (t >= c).any()
                    and y[t < c].mean() > 0.5 and y[t >= c].mean() < 0.5]
            two = th > 0.5 and len(cuts) > 0
            info["spoken beta"] = f"cuts with an increase before and a decrease after: {len(cuts)}" + (f", {cuts[0]:.2f} to {cuts[-1]:.2f} s" if cuts else "") + \
                f"; share by quarter of the window " + " ".join(f"{y[(t >= a) & (t < a + 0.5)].mean():.2f}" if ((t >= a) & (t < a + 0.5)).any() else "none" for a in (-1, -0.5, 0, 0.5))
    return rank(one and two, one or two), info


def band_accuracy(res, f, v):
    m = res.feature_maps(f, v)
    out = {}
    for b in ("theta", "alpha", "beta", "high-frequency broadband"):
        k = m[:, BANDS[b]].reshape(3, -1)
        use = k[0] > 0
        if b.startswith("high"):
            use &= k[1] > 0.5 * k[0]
        out[b] = (k[2][use] / k[0][use]).mean() if use.any() else np.nan
    return out


def high_frequency_best(res, v):
    d = pd.DataFrame({f: band_accuracy(res, f, v) for f in FORMATS})
    h, low = d.loc["high-frequency broadband"], d.drop("high-frequency broadband")
    each = (h > low.max()).values & ~low.isna().any().values
    mean = h.mean() > low.mean(axis=1).max()
    return rank(mean and each.all(), mean or each.sum() >= 2), dict(d.round(3).to_dict(), mean=d.mean(axis=1).round(3).to_dict())


def below_30(res, v):
    d = pd.DataFrame({f: band_accuracy(res, f, v) for f in FORMATS}).drop("high-frequency broadband")
    ok = d > THRESH
    return rank(ok.values.all(), ok.all(axis=1).sum() == 2 or ok.all().sum() in (2, 3)), d.round(3).to_dict()


# --- counts (Figure 3) -----------------------------------------------------------------------------------------------
PAPER = dict(zip(FORMATS, (360, 342, 962, 781)))      # Results, SVM classifier accuracy, paragraph 1 (expected values)


def judge_counts(n, total):
    """The criterion of fig3-significant-contact-counts on counts n (a dict by format)."""
    a = {f: abs(n[f] - PAPER[f]) <= 0.1 * PAPER[f] for f in FORMATS}
    b = {f: abs(n[f] / total - PAPER[f] / 2567) <= 0.1 * PAPER[f] / 2567 for f in FORMATS}
    k = max(sum(a.values()), sum(b.values()))
    order = min(n["spoken"], n["beeps"]) > max(n["arabic"], n["dots"])
    return rank(k == 4, k >= 2 or order), dict(n, matches_as_count=[f for f in a if a[f]], matches_as_fraction=[f for f in b if b[f]], auditory_above_visual=order)


def counts(res, v):
    return judge_counts({f: int((res.score(f, v) > THRESH).sum()) for f in FORMATS}, len(res.c))


def above_chance(res, v):
    from scipy import stats
    n, info = 0, {}
    for f in FORMATS:
        s = res.score(f, v)
        t = stats.ttest_1samp(s, 0.5)
        n += t.pvalue < 0.001 and s.mean() > 0.5
        info[f] = f"mean {s.mean():.4f}, t {t.statistic:.1f}, p {t.pvalue:.1e}"
    return rank(n == 4, n >= 2), info


def all_four(res, v, scores=None):
    s = np.stack([res.score(f, v) for f in FORMATS] if scores is None else scores)
    n = int((s > THRESH).all(0).sum())
    a, b = abs(n - 74) <= 7.4, abs(n / len(res.c) - 74 / 2567) <= 0.1 * 74 / 2567
    return rank(a or b, False), dict(contacts=n, fraction=n / len(res.c), as_count=a, as_fraction=b)


def network(res, v, any_format=False):
    s = np.stack([res.score(f, v) > THRESH for f in FORMATS])
    m, lb = (s.any(0) if any_format else s.all(0)), res.lobe(v)
    n = {l: int((m & (lb == l)).sum()) for l in ("frontal", "parietal", "temporal")}
    base = np.isin(lb, list(n)).mean()
    one, two = min(n.values()) > 0, sum(n.values()) > 0.5 * m.sum()
    return rank(one and two, one or two), dict(n, contacts=int(m.sum()), share=sum(n.values()) / max(m.sum(), 1), share_of_all_contacts=base,
                                               participants=dict(pd.Series(res.sub[m]).value_counts()))


# --- running a claim over its readings and the five seeds ------------------------------------------------------------
OUT = {}


def _short(x):
    if isinstance(x, (float, np.floating)):
        return round(float(x), 3)
    if isinstance(x, dict):
        return {str(k): _short(y) for k, y in x.items() if k != "idx"}
    if isinstance(x, (tuple, list)):
        return [_short(y) for y in x]
    return x.item() if isinstance(x, np.generic) else x


def _seed_values(infos):
    """One line per measured value: its range over the five seeds, or the five values where it is not a number."""
    flat = []
    for info in infos:
        d = {}
        for k, x in _short(info).items():
            if isinstance(x, dict):
                d.update({f"{k}, {j}": y for j, y in x.items()})
            elif isinstance(x, list):
                d.update({f"{k} {j + 1}": y for j, y in enumerate(x)})
            else:
                d[k] = x
        flat.append(d)
    lines = []
    for k in dict.fromkeys(k for d in flat for k in d):
        v = [d.get(k) for d in flat]
        if all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in v):
            lines.append(f"    {k}: {min(v)} to {max(v)}" if np.isfinite(v).all() else f"    {k}: {v}")
        else:
            lines.append(f"    {k}: " + (str(v[0]) + " in all five" if all(x == v[0] for x in v) else " | ".join(str(x) for x in v)))
    return lines


def sweep(res, claim, test, vary=(), quiet=False, **kw):
    """Prints and returns the outcome under the adopted readings, under each combination of the open readings, and under
    the five seeds. The final code's alpha of 0.05 (M11 b05) is a variant and does not count as a reading."""
    from itertools import product
    opts = dict(m5=("a", "b"), m8=("a", "b"), m9=("a", "b"), m11=("a", "b", "c", "b05"), postcentral=(False, True))
    main = test(res, View(), **kw)
    rows = []
    for combo in product(*[opts[k] for k in vary]):
        d = dict(zip(vary, combo))
        if d.get("m5") == "b" and d.get("m11") in ("b", "b05"):     # the two-sample test is run with M5 (a) only
            continue
        rows.append((d, test(res, View(**d), **kw)[0]))
    seeds = [test(res, View(seed=k), **kw) for k in range(5)]
    print(f"{claim}: {main[0]}")
    for k, x in _short(main[1]).items():
        print(f"    {k}: {x}")
    if rows:
        print("  every reading:")
        for d, o in rows:
            print("    " + ", ".join(f"{k} {x}" for k, x in d.items()) + f": {o}")
    print("  five seeds:", ", ".join(o for o, _ in seeds))
    if not quiet:
        print("  values under the five seeds (range, or one per seed):")
        print("\n".join(_seed_values([i for _, i in seeds])))
    differ = len({o for d, o in rows if d.get("m11") != "b05"} | {main[0]}) > 1
    if not quiet:
        OUT[claim] = dict(outcome=main[0], readings_differ=differ, seed_sensitive=len({o for o, _ in seeds}) > 1)
    return main, rows, seeds
