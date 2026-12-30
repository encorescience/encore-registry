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
            if v.onset:
                return np.min([self.score(f, v) for f in FORMATS], 0) if v.m9 == "a" else self.variant("sound onset as time zero", fmt)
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
    def best(self, score, n=3, ordered=True):
        """Every ordered set of the n contacts with the highest accuracy, ties giving more than one."""
        cut = np.sort(score)[::-1][n - 1]
        top = np.flatnonzero(score > cut)
        tie = np.flatnonzero(np.isclose(score, cut))
        out = []
        for extra in combinations(tie, n - len(top)):
            s = np.concatenate([top, extra]).astype(int)
            for p in permutations(s) if ordered else [tuple(s[np.argsort(-score[s], kind="stable")])]:
                if all(score[p[i]] >= score[p[i + 1]] - 1e-9 for i in range(n - 1)):
                    out.append(p)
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


def lobe_means(res, v, fmt):
    """Mean accuracy over the significant contacts of each lobe, pooled, for the six lobes, highest first."""
    s, lb = res.score(fmt, v), res.lobe(v)
    return pd.Series({f"{h} {l}": s[(lb == l) & (res.hemi == h) & (s > THRESH)].mean() for l in ("frontal", "parietal", "temporal")
                      for h in ("left", "right")}).sort_values(ascending=False)


def dots_lobes(res, v):
    """Second form of M8 (b): the left parietal lobe against the other lobes of both hemispheres, every lobe pooled in the
    same way. The median is that of all regions, pooled (M8 b)."""
    x = lobe_means(res, v, "dots")
    a, rest = x["left parietal"], x.drop("left parietal")
    med = median(res.regions(res.score("dots", v), replace(v, m8="b")))
    return rank(a > rest.max(), a > med), dict(left_parietal=a, best_other=f"{rest.idxmax()} {rest.max():.3f}", above=int((rest > a).sum()), median=med)


def dots_left_parietal(res, v):
    s = res.score("dots", v)
    par = PARIETAL + (["postcentral"] if v.postcentral else [])
    g = res.regions(s, v)
    x = res.area(s, v, par, "left", g)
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


class Points(tuple):
    """The (significant, positive) masks of one contact, with the measures the tests take from them kept, as a contact
    occurs in many of the choices among tied contacts."""

    def keep(self, key, fn):
        d = self.__dict__.setdefault("kept", {})
        if key not in d:
            d[key] = fn()
        return d[key]

    def share(self, band):
        return self.keep(band, lambda: share(*self, band))


def over_sets(res, v, fmt, test, prefer=None):
    s = res.score(fmt, v)
    seen, outs, pts_of = set(), [], {}
    sets = res.best(s, ordered=False)
    if prefer:                                     # among tied choices, those with most contacts in the named parcel
        n = [sum(res.parcel[i] == prefer for i in t) for t in sets]
        sets = [t for t, k in zip(sets, n) if k == max(n)]
    for t in sets:
        if frozenset(t) in seen:
            continue
        seen.add(frozenset(t))
        for i in t:
            if i not in pts_of:
                p = res.points(i, fmt, v)
                pts_of[i] = p if p is None else Points(p)
        pts = [pts_of[i] for i in t]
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
    def before(q):
        p = (q[0] & q[1])[BANDS["gamma"] | BANDS["theta to low beta"]]
        return p[:, TIMES < 0].sum() / max(p.sum(), 1)
    for i, q in zip(t, pts):
        g, lo, early = q.share("gamma"), q.share("theta to low beta"), q.keep("before 0 s", lambda: before(q))
        a = g[0] > 0 and g[1] > 0.5 and lo[0] > 0 and lo[1] > 0.5
        first += a
        held += a and early > 0.5
        info[res.name[i]] = f"gamma {g[0]} points, {g[1]:.2f} positive; theta to low beta {lo[0]}, {lo[1]:.2f}; positive before 0 s {early:.2f}"
    return rank(held == 3, held >= 1 or first == 3), info


def s_spoken(res, t, pts, parcels=("superiortemporal",)):
    use = [(i, p) for i, p in zip(t, pts) if res.parcel[i] in parcels]
    one, two, info = [], [], {}
    def decreases(q):
        neg = (q[0] & ~q[1])[BANDS["theta"] | BANDS["alpha"]].any(0)
        return f"{TIMES[neg].min():.2f} to {TIMES[neg].max():.2f} s, {neg.mean() * 2:.2f} s in all" if neg.any() else "none"
    for i, q in use:
        h, th, al = (q.share(b) for b in ("high-frequency broadband", "theta", "alpha"))
        one.append(h[0] > 0 and h[1] > 0.5)
        two.append(th[0] > 0 and th[1] < 0.5 and al[0] > 0 and al[1] < 0.5)
        span = q.keep("decreases", lambda: decreases(q))
        info[res.name[i]] = f"high-frequency {h[0]} points, {h[1]:.2f} positive; theta {th[0]}, {th[1]:.2f}; alpha {al[0]}, {al[1]:.2f}; decreases {span}"
    ok = lambda x: len(x) > 0 and (all(x) or sum(x) >= 2)          # readings (a) all of them, (b) at least two
    both = [a and b for a, b in zip(one, two)]
    return rank(ok(both), ok(one) or ok(two)), dict(info, superior_temporal=len(use))


def pooled(pts, band):
    k = [p.share(band) for p in pts]
    n = sum(a for a, _ in k)
    return n, sum(a * b for a, b in k if a) / n if n else np.nan


def s_arabic(res, t, pts):
    al, h = pooled(pts, "alpha"), pooled(pts, "high-frequency broadband")
    one, two = al[0] > 0 and 0 < al[1] < 1, h[0] > 0 and h[1] > 0.5
    tot = sum(p.keep("all", lambda: p[0][1:].sum()) for p in pts)
    info = {b: f"{pooled(pts, b)[0]} points ({pooled(pts, b)[0] / max(tot, 1):.2f} of all), {pooled(pts, b)[1]:.2f} positive" for b in ("theta", "alpha", "beta", "gamma", "high-frequency broadband")}
    return rank(one and two, one or two), info


def s_dots(res, t, pts):
    al, be, h = (pooled(pts, b) for b in ("alpha", "beta", "high-frequency broadband"))
    n = sum([al[0] > 0 and al[1] < 0.5, be[0] > 0 and be[1] < 0.5, h[0] > 0 and h[1] > 0.5])
    info = {b: f"{pooled(pts, b)[0]} points, {pooled(pts, b)[1]:.2f} positive" for b in ("alpha", "beta", "high-frequency broadband")}
    for i, p in zip(t, pts):
        info[res.name[i]] = ", ".join(f"{b} {p.share(b)[0]}/{p.share(b)[1]:.2f}" for b in ("alpha", "beta", "high-frequency broadband"))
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


def by_chance(res, v, fmt, parcels, hemi):
    """How easily an area passes under M8 (a), where it counts by its best label: its labels with a value, those above the
    median, and the probability that as many labels drawn at random from all with a value hold one above the median."""
    from math import comb
    g = res.regions(res.score(fmt, v), v)
    m, low = g.parcel.isin(parcels) & (g.hemi == hemi), int((g.value <= median(g)).sum())
    k = int(m.sum())
    return k, int((g.value[m] > median(g)).sum()), 1 - comb(low, k) / comb(len(g), k)


# --- every claim, for comparing whole analyses -----------------------------------------------------------------------
HESCHL = ("superiortemporal", "transversetemporal")
BORDER = "lateraloccipital bankssts fusiform inferiortemporal inferiorparietal".split()
AREAS5 = [("superiortemporal", ["superiortemporal"], "left"), ("superiortemporal", ["superiortemporal"], "right"), ("inferiorparietal", ["inferiorparietal"], "right")]
AREAS7 = [("frontal", FRONTAL, "left"), ("frontal", FRONTAL, "right"), ("parietal", PARIETAL, "left"), ("inferiortemporal", ["inferiortemporal"], "left"), ("inferiortemporal", ["inferiortemporal"], "right")]
AREAS8 = [("frontal", FRONTAL, "left"), ("frontal", FRONTAL, "right")]


def right_lower_both(res, v):
    """Both readings of fig8a-dots-right-parietal-lower; where they differ (a) is adopted, as the criterion says."""
    a, b = dots_right_lower(res, v, "a"), dots_right_lower(res, v, "b")
    return a[0], dict(significant_contacts=a[1], all_contacts=b[1], readings=f"(a) {a[0]}, (b) {b[0]}")


TESTS = {
    "fig3-significant-contact-counts": counts,
    "fig3-accuracy-above-chance": above_chance,
    "results-all-four-formats-74": all_four,
    "fig4a-left-parietal-lingual-highest": left_parietal_lingual,
    "fig4a-parietal-bilateral-left-inferior": bilateral_parietal,
    "fig4b-top-three-contacts": lambda r, v: top_three(r, v, "all formats", t_all),
    "fig4-frontoparietotemporal-network": network,
    "fig5a-beeps-temporal-parietal": lambda r, v: above_median(r, v, "beeps", AREAS5, 2),
    "fig5a-6a-left-putamen-best-subcortical": putamen_first,
    "fig6a-putamen-similar-to-superior-temporal": putamen_similar,
    "fig5b-beeps-top-three-contacts": lambda r, v: top_three(r, v, "beeps", t_beeps),
    "fig5b-beeps-spectral-features": lambda r, v: over_sets(r, v, "beeps", s_beeps),
    "fig6a-spoken-superior-temporal-best": spoken_best_cortex,
    "fig6b-spoken-top-three-contacts": lambda r, v: top_three(r, v, "spoken", t_spoken),
    "fig6b-spoken-spectral-features": lambda r, v: over_sets(r, v, "spoken", s_spoken, prefer="superiortemporal"),
    "fig7a-arabic-regions": lambda r, v: above_median(r, v, "arabic", AREAS7, 3),
    "fig7b-arabic-top-three-contacts": lambda r, v: top_three(r, v, "arabic", lambda q, t: t_arabic(q, t, BORDER)),
    "fig7b-arabic-spectral-features": lambda r, v: over_sets(r, v, "arabic", s_arabic),
    "fig8a-dots-left-parietal-best": dots_left_parietal,
    "fig8a-dots-frontal-robust": lambda r, v: above_median(r, v, "dots", AREAS8, 1),
    "fig8a-dots-right-parietal-lower": right_lower_both,
    "fig8b-dots-top-three-contacts": lambda r, v: top_three(r, v, "dots", t_dots),
    "fig8b-dots-spectral-features": lambda r, v: over_sets(r, v, "dots", s_dots),
    "fig9-theta-to-beta-well-represented": well_represented,
    "fig9-auditory-high-frequency-increases": auditory_high,
    "fig9-theta-beta-direction": direction,
    "fig9-high-frequency-highest-accuracy": high_frequency_best,
    "fig9-below-30hz-above-chance": below_30,
}


def outcomes(res, v=View(), claims=None):
    """Outcome of every claim (or those named) for the contacts in res under one view."""
    return pd.Series({c: TESTS[c](res, v)[0] for c in (claims or TESTS)})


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
