"""The criterion of each claim of claims/o-connor-2022.yaml, as code.

Each function in CLAIMS takes a connectivity.Study and a connectivity.Reading and returns the outcome
that the criterion gives, with the numbers behind it as a short text. All three notebooks use them, so that
a claim is judged in one way on both sets of runs. "M" and "O" numbers are those of the claims file's
header. The thresholds (how many maps, comparisons or groups) are the criteria's own.

An outcome printed as "x / y" is what two readings within a criterion give.
"""
import zlib
from functools import lru_cache

import numpy as np
import pandas as pd
from scipy import stats

import connectivity as cn
from connectivity import AWAKE, BASE, FAMILY, GROUPS, MEASURES, NETS, reading, welch
from mesoscale import BANDS, SEEDS

INTER = AWAKE[1:]
D, U = np.eye(9, dtype=bool), np.triu_indices(9, 1)


def grade(full, part):
    return "reproduced" if full else "partially reproduced" if part else "not reproduced"


def both(o):
    return o[0] if o[0] == o[1] else " / ".join(o)


def claim_seed(claim):
    return zlib.crc32(f"o-connor-2022/{claim}".encode())


def each(study, readings, f):
    """Print a claim's outcome under every reading."""
    for name, change in readings.items():
        o, text = f(study, reading(**change))
        print(f"{name:47s} {o:22s} {text}")


# ---------------------------------------------------------------- connectomes, Figure 3

def within_between(study, R):
    """The three readings of what an observation is."""
    cell = {}
    for g in GROUPS:
        for b in BANDS:
            t, n = study.network_table(R, b, g), study.networks(R, b, g)
            cell[g, b] = (t[D], t[U], n[:, D].ravel(), n[:, U[0], U[1]].ravel())

    def pool(i):
        return np.concatenate([c[i] for c in cell.values()])
    return welch(pool(0), pool(1)), welch(pool(2), pool(3)), {k: welch(c[0], c[1]) for k, c in cell.items()}


def fig3_within(study, R):
    a, b, c = within_between(study, R)
    t = [a["t"], b["t"]] + [x["t"] for x in c.values()]
    ok = [x["p"] < .05 and x["diff"] > 0 for x in (a, b)] + [x["p"] < .05 and x["diff"] > 0 for x in c.values()]
    near = [abs(x - 26.73) <= 2.673 and k for x, k in zip(t, ok)]
    return grade(any(near[:2]) or all(near[2:]), all(ok)), (
        f"T (a) {a['t']:.1f} (df {a['df']:.0f}, p {a['p']:.2g}, n {a['n']}), (b) {b['t']:.1f}, "
        f"(c) {min(t[2:]):.1f} to {max(t[2:]):.1f} (largest p {max(x['p'] for x in c.values()):.2g})")


def similarity(study, R):
    v = {(g, b): study.network_table(R, b, g)[np.triu_indices(9)] for g in GROUPS for b in BANDS}
    pairs = [((g, b), (h, b)) for b in BANDS for i, g in enumerate(GROUPS) for h in GROUPS[i + 1:]]
    pairs += [((g, "infraslow"), (g, "delta")) for g in GROUPS]
    out = []
    for x, y in pairs:
        ok = np.isfinite(v[x]) & np.isfinite(v[y])
        (r, p), (rs, ps) = stats.pearsonr(v[x][ok], v[y][ok]), stats.spearmanr(v[x][ok], v[y][ok])
        out.append(dict(a=" ".join(x), b=" ".join(y), n=ok.sum(), r=r, p=p, rho=rs, p_rho=ps))
    return pd.DataFrame(out)


def fig3_similar(study, R):
    t = similarity(study, R)
    n = [((t.r > 0) & (t.p < .05)).sum(), ((t.rho > 0) & (t.p_rho < .05)).sum()]
    return both([grade(x == 25, x >= 13) for x in n]), (
        f"positive at p < 0.05: Pearson {n[0]}, Spearman {n[1]} of 25; smallest r {t.r.min():.2f}, median {t.r.median():.2f}")


def lower_within(study, R):
    rows = []
    for g in GROUPS:
        for b in BANDS:
            w = pd.Series(np.diag(study.network_table(R, b, g)), NETS)
            other = w.drop(["SS", "V"]).mean()
            rows.append(dict(group=g, band=b, SS=w.SS, V=w.V, others=other, both=bool(w.SS < other and w.V < other),
                             networks=int(w.notna().sum())))
    return pd.DataFrame(rows)


def fig3_lower(study, R):
    n = lower_within(study, R).both.sum()
    return grade(n == 10, n >= 6), f"both lower in {n} of 10"


COMPARE = [("SLC awake", "SLC anest")] + [(a, b) for i, a in enumerate(AWAKE) for b in AWAKE[i + 1:]]


def band_effect(study, R):
    w = {(g, b): np.diag(study.network_table(R, b, g)) for g in GROUPS for b in BANDS}
    a = {g: np.nanmean(w[g, "infraslow"]) - np.nanmean(w[g, "delta"]) for g in GROUPS}
    d = {x: [np.nanmean(np.abs(w[x[0], b] - w[x[1], b])) for b in BANDS] for x in COMPARE}
    return a, d


def suppfig1(study, R):
    a, d = band_effect(study, R)
    n, m = sum(v > 0 for v in a.values()), sum(v[0] > v[1] for v in d.values())
    return both([grade(n == 5, n >= 3), grade(m == 7, m >= 4)]), (
        f"(a) higher in {n} of 5 groups, by {min(a.values()):.2f} to {max(a.values()):.2f}; (b) larger in {m} of 7 comparisons")


# ---------------------------------------------------------------- seed maps, Figures 4 and 5

def ranges(study, R):
    rows = []
    for s in SEEDS:
        for g in GROUPS:
            v = [study.seed_map(R, b, s, g) for b in BANDS]
            v = [x[np.isfinite(x)] for x in v]
            rows.append(dict(seed=s, group=g, **{f"{b} max-min": np.ptp(x) for b, x in zip(BANDS, v)},
                             **{f"{b} 95-5": np.subtract(*np.percentile(x, [95, 5])) for b, x in zip(BANDS, v)}))
    return pd.DataFrame(rows)


def fig4_range(study, R):
    t = ranges(study, R)
    n = [(t[f"infraslow {k}"] > t[f"delta {k}"]).sum() for k in ("max-min", "95-5")]
    return both([grade(x == 15, x >= 8) for x in n]), f"larger in the infra-slow band: (a) {n[0]}, (b) {n[1]} of 15"


def diff_map(study, R, band, seed, a="SLC awake", b="SLC anest", kind="r"):
    return study.seed_map(R, band, seed, a, kind) - study.seed_map(R, band, seed, b, kind)


def bilateral(study, R, groups, diffs):
    rows = []
    for s in SEEDS:
        for b in BANDS:
            for g in groups:
                rows.append(dict(seed=s, band=b, map=g, **study.bilateral(R, study.seed_map(R, b, s, g), s)))
            if diffs:
                r, p = study.symmetry(diff_map(study, R, b, s), s)
                rows.append(dict(seed=s, band=b, map="difference", r=r, p=p, symmetric=r > 0 and p < .05))
    t = pd.DataFrame(rows)
    t["holds"] = t.symmetric & (t.peaks if not diffs else t.peaks.fillna(True).astype(bool))
    return t


def fig4_bilateral(study, R):
    t = bilateral(study, R, ("SLC awake", "SLC anest"), True)
    d = t["map"] == "difference"
    return grade(t.holds.all(), t.holds.sum() > 9), (
        f"{t.holds.sum()} of 18 maps; smallest r, state maps {t.r[~d].min():.2f}, difference maps {t.r[d].min():.2f}")


def fig5_bilateral(study, R):
    t = bilateral(study, R, AWAKE, False)
    return grade(t.holds.all(), t.holds.sum() > 12), (
        f"{t.holds.sum()} of 24 maps; peaks {t.peaks.sum()}, symmetric {t.symmetric.sum()}; smallest r {t.r.min():.2f}")


def places(study, R, band, seed, names=("seed", "homologue", "anterior", "visual")):
    d, a = diff_map(study, R, band, seed), study.seed_map(R, band, seed, "SLC anest")
    return pd.DataFrame([dict(seed=seed, band=band, place=n, awake=study.at(R, a + d, seed, n), anest=study.at(R, a, seed, n),
                              diff=study.at(R, d, seed, n)) for n in names])


def like_retrosplenial(study, R, band, seed):
    """Three signs: seed and homologue negative, anterior positive where the anesthetized map is negative."""
    t = places(study, R, band, seed).set_index("place")
    return [bool(t["diff"].seed < 0), bool(t["diff"].homologue < 0),
            bool(t["diff"].anterior > 0 and t.anest.anterior < 0)], t["diff"]


def _three(d):
    return f"seed {d.seed:+.3f} homologue {d.homologue:+.3f} anterior {d.anterior:+.3f}"


def fig4_retrosplenial(study, R):
    s = {b: like_retrosplenial(study, R, b, "retrosplenial") for b in BANDS}
    n = [all(v[0]) for v in s.values()]
    return grade(all(n), any(n)), "; ".join(f"{b} {v[0]} {_three(v[1])}" for b, v in s.items())


def fig4_somatosensory_infraslow(study, R):
    s, d = like_retrosplenial(study, R, "infraslow", "somatosensory")
    return grade(sum(s) == 3, sum(s) == 2), f"{s} {_three(d)}"


def fig4_somatosensory_delta(study, R):
    t = places(study, R, "delta", "somatosensory").set_index("place")
    share = {b: float(np.mean(v[np.isfinite(v)] < 0)) for b in BANDS for v in [diff_map(study, R, b, "somatosensory")]}
    d = t["diff"]
    c = [d.anterior < 0, d.visual > 0, share["delta"] > share["infraslow"]]
    return grade(all(c), c[0] and c[1]), (
        f"{[bool(x) for x in c]} anterior {d.anterior:+.3f} visual {d.visual:+.3f} (anesthetized {t.anest.visual:+.3f}) "
        f"share negative: delta {share['delta']:.2f}, infra-slow {share['infraslow']:.2f}; seed {d.seed:+.3f}")


def fig4_visual(study, R):
    s, d = like_retrosplenial(study, R, "delta", "visual")
    rr = {}
    for seed in ("visual", "retrosplenial"):
        a, b = (study.region_values(diff_map(study, R, k, seed)) for k in BANDS)
        ok = np.isfinite(a) & np.isfinite(b)
        rr[seed] = stats.pearsonr(a[ok], b[ok])[0]
    order = rr["visual"] < rr["retrosplenial"]
    return grade(all(s) and order, all(s)), (
        f"{s} {_three(d)}; bands' difference maps correlate {rr['visual']:.2f} (visual), {rr['retrosplenial']:.2f} (retrosplenial)")


def covariance(study, R):
    out = []
    for s in SEEDS:
        for b in BANDS:
            r, c = diff_map(study, R, b, s), diff_map(study, R, b, s, kind="cov")
            own = study.seed_regions(s)
            v, w = study.region_values(r), study.region_values(c)
            ok = np.isfinite(v) & np.isfinite(w) & ~own
            rr, p = stats.pearsonr(v[ok], w[ok])
            state = []
            for g in ("SLC awake", "SLC anest"):
                x, y = (study.region_values(study.seed_map(R, b, s, g, k)) for k in ("r", "cov"))
                q = np.isfinite(x) & np.isfinite(y)
                state.append(stats.pearsonr(x[q], y[q])[0])
            cm = np.array(list(study.by_mouse(R, b, s, "seed", "cov").values()))
            out.append(dict(seed=s, band=b, r=rr, p=p, seed_diff_corr=study.at(R, r, s, "seed"),
                            seed_diff_cov=study.at(R, c, s, "seed"),
                            cov_awake=study.at(R, study.seed_map(R, b, s, "SLC awake", "cov"), s, "seed"),
                            mice_cov_higher_awake=f"{(cm > 0).sum()} of {len(cm)}", r_awake=state[0], r_anest=state[1]))
    return pd.DataFrame(out)


def suppfig2(study, R):
    t = covariance(study, R)
    q = t[(t.seed == "somatosensory") & (t.band == "infraslow")].iloc[0]
    alike = (t.r > 0) & (t.p < .05)
    c = [bool(q.seed_diff_corr < 0 and q.seed_diff_cov > 0), bool(alike.all())]
    return grade(all(c), any(c)), (f"[inverts, similar] {c}; maps similar {alike.sum()} of 6, smallest r {t.r.min():.2f}; "
                                   f"seed cov {q.seed_diff_cov:+.3g} against {q.cov_awake:.3g} awake")


def type_places(study, R, band, seed="retrosplenial"):
    """Interneuron minus SLC, averaged over each place."""
    base = study.seed_map(R, band, seed, "SLC awake")
    rows = {}
    for g in INTER:
        d = study.seed_map(R, band, seed, g) - base
        rows[g] = {n: study.at(R, d, seed, n) for n in ("seed", "homologue", "posterior", "anterior")}
        rows[g]["where SLC is negative"] = float(np.nanmean(d[base < 0]))
    return pd.DataFrame(rows).T


def _types(t, *names):
    return "; ".join(f"{g} " + " ".join(f"{n[:4]} {t.loc[g, n]:+.3f}" for n in names) for g in t.index)


def fig5_alike(study, R):
    t = type_places(study, R, "infraslow")
    signs = (t.posterior > 0) & (t.anterior < 0)
    small = (t.seed.abs() < t.posterior.abs()) & (t.seed.abs() < t.anterior.abs())
    return grade((signs & small).all(), signs.sum() >= 2), (
        f"both signs: {[g for g in t.index if signs[g]]}; least at the seed: {[g for g in t.index if small[g]]}; "
        + _types(t, "posterior", "anterior", "seed"))


def fig5_delta(study, R):
    t, o = type_places(study, R, "delta"), []
    for remote in ("where SLC is negative", "anterior"):
        c = {"SOM": t.posterior.SOM > 0 and t.anterior.SOM < 0,
             **{g: t.seed[g] < 0 and t[remote][g] > 0 for g in ("PV", "VIP")}}
        o.append((grade(all(c.values()), (c["SOM"] and (c["PV"] or c["VIP"])) or (c["PV"] and c["VIP"])), [g for g in c if c[g]]))
    return both([o[0][0], o[1][0]]), (
        f"met, remote (a): {o[0][1]}, (b): {o[1][1]}; SOM post {t.posterior.SOM:+.3f} ante {t.anterior.SOM:+.3f}; "
        + "; ".join(f"{g} seed {t.seed[g]:+.3f} remote {t['where SLC is negative'][g]:+.3f} / {t.anterior[g]:+.3f}" for g in ("PV", "VIP")))


def likeness(study, R, band, seed):
    m = {g: study.seed_map(R, band, seed, g) for g in INTER}
    ok = np.all([np.isfinite(v) for v in m.values()], 0)
    out = {}
    for a, b in (("PV", "VIP"), ("PV", "SOM"), ("SOM", "VIP")):
        x, y = m[a][ok], m[b][ok]
        out[f"{a}-{b}"] = (float(np.sqrt(np.mean((x - y) ** 2))), float(np.corrcoef(x, y)[0, 1]))
    rms = out["PV-VIP"][0] < min(out["PV-SOM"][0], out["SOM-VIP"][0])
    cor = out["PV-VIP"][1] > max(out["PV-SOM"][1], out["SOM-VIP"][1])
    return out, rms, cor


def fig5_som(study, R):
    order, signs, text = {"rms": [], "corr": []}, [], []
    for b in BANDS:
        _, a, c = likeness(study, R, b, "retrosplenial")
        order["rms"].append(bool(a)), order["corr"].append(bool(c))
        for g in ("PV", "VIP"):
            d = study.seed_map(R, b, "retrosplenial", "SOM") - study.seed_map(R, b, "retrosplenial", g)
            la, po = (study.at(R, d, "retrosplenial", n) for n in ("lateral anterior", "posterior"))
            signs += [la < 0, po > 0]
            text.append(f"{b[:5]} SOM-{g} {la:+.2f} {po:+.2f}")
    return both([grade(all(v) and all(signs), all(v)) for v in order.values()]), (
        f"PV and VIP closest [infra-slow, delta]: rms {order['rms']}, corr {order['corr']}; lateral anterior and posterior: "
        + ", ".join(text))


def suppfig34(study, R):
    v = [likeness(study, R, b, s)[1:] for s in ("somatosensory", "visual") for b in BANDS]
    n = [sum(x[k] for x in v) for k in (0, 1)]
    return both([grade(x == 4, x >= 2) for x in n]), f"PV and VIP closest: rms {n[0]}, corr {n[1]} of 4"


# ---------------------------------------------------------------- graphs, Figure 6

def test(study, R, a, b, measure, band, pct=60):
    row = "wake" if "SLC anest" in (a, b) else "type"
    return cn.compare(study.graphs(R, band, pct, (a, b)), a, b, measure, FAMILY[R.family][row])


@lru_cache(None)
def random_graphs(n, count, seed, community, path, nets):
    return cn.random_measures(n, count, 60, np.random.default_rng(seed), community, path, np.array(nets))


def against_random(study, R, count, seed):
    """M8. `count` random connectomes; O6's readings of the family are kept."""
    k = study.nodes(R)
    ctrl = random_graphs(int(k.sum()), count, seed, R.community, R.path, tuple(study.net[:len(k)][k]))
    rows = []
    for b in BANDS:
        d = study.graphs(R, b)
        for g in GROUPS:
            for m in MEASURES:
                w = welch(d[m][d.group == g], ctrl[m], FAMILY[R.family]["wake" if g == "SLC anest" else "type"])
                rows.append(dict(band=b, group=g, measure=m, data=d[m][d.group == g].mean(), random=ctrl[m].mean(), **w))
    return pd.DataFrame(rows)


def most_runs(study):
    return max(len(study.select(BASE, g)) for g in GROUPS)


def fig6_random(study, R):
    a = against_random(study, R, most_runs(study), claim_seed("fig6-differ-from-random"))
    n = (a.p_corr <= .05).sum()
    out = [" ".join(x) for x in a[a.p_corr > .05][["band", "group", "measure"]].values]
    return grade(n == 40, n > 20), f"{n} of 40 significant" + (f"; not: {out}" if len(out) <= 4 else "")


def wake(study, R, band, pct=60):
    return pd.DataFrame([dict(measure=m, **test(study, R, "SLC awake", "SLC anest", m, band, pct))
                         for m in MEASURES]).set_index("measure")


def _list(t, keep):
    return ", ".join(f"{m} {t['diff'][m]:+.3f} (p {t.p_corr[m]:.2g})" for m in t.index if keep[m]) or "none"


def fig6_wake_infraslow(study, R):
    t = wake(study, R, "infraslow")
    s = t.p_corr <= .05
    return grade(not s.any(), False), "differ: " + _list(t, s)


WANT = {"efficiency": 1, "transitivity": -1, "modularity": -1, "cpl": -1}


def fig6_wake_delta(study, R):
    t = wake(study, R, "delta")
    sig = t.p_corr <= .05
    way = np.sign(t["diff"]) == pd.Series(WANT)
    return grade((sig & way).all(), (sig & way).sum() >= 2 and not (sig & ~way).any()), (
        f"as stated: {_list(t, sig & way)}; the other way: {_list(t, sig & ~way)}; direction as stated {way.sum()} of 4")


SOM_WANT = {"efficiency": -1, "transitivity": 1, "cpl": 1}


def som(study, R):
    return pd.DataFrame([dict(band=b, partner=g, measure=m, want=w, **test(study, R, "SOM", g, m, b))
                         for b in BANDS for g in ("SLC awake", "PV", "VIP") for m, w in SOM_WANT.items()])


def fig6_som(study, R):
    t = som(study, R)
    way, sig, slc = np.sign(t["diff"]) == t.want, t.p_corr <= .05, t.partner == "SLC awake"
    return grade(way.all() and (sig & slc).sum() == 6, (way & slc).sum() == 6 and (sig & slc).sum() >= 3), (
        f"direction as stated {way.sum()} of 18, against SLC {(way & slc).sum()} of 6; significant against SLC "
        f"{(sig & way & slc).sum()}, against PV and VIP {(sig & way & ~slc).sum()} of 12")


def modularity(study, R):
    return pd.DataFrame([dict(band=b, group=g, partner=h, **test(study, R, g, h, "modularity", b))
                         for b in BANDS for g in ("PV", "VIP") for h in ("SLC awake", "SOM")])


def fig6_modularity(study, R):
    t = modularity(study, R)
    low, sig = t["diff"] < 0, t.p_corr <= .05
    return grade((low & sig).all(), low.all()), (
        f"lower {low.sum()} of 8 (PV {low[t.group == 'PV'].sum()}, VIP {low[t.group == 'VIP'].sum()} of 4), significantly "
        f"{(low & sig).sum()}; significantly higher {(~low & sig).sum()}")


def pv_vip(study, R, a="PV", b="VIP"):
    return pd.DataFrame([dict(band=k, measure=m, **test(study, R, a, b, m, k)) for k in BANDS for m in MEASURES])


def fig6_similar(study, R):
    t = pv_vip(study, R)
    s = t[t.p_corr <= .05]
    return grade(s.empty, False), "differ: " + (", ".join(
        f"{b} {m} {d:+.3f} (p {p:.2g})" for b, m, d, p in s[["band", "measure", "diff", "p_corr"]].values) or "none")


def trend(study, R):
    todo = [(b, g, "SOM") for b in BANDS for g in ("PV", "VIP")] + [("delta", g, "SLC awake") for g in ("PV", "VIP")]
    return pd.DataFrame([dict(band=b, group=g, partner=h, **test(study, R, g, h, "transitivity", b)) for b, g, h in todo])


def fig6_trend(study, R):
    t = trend(study, R)
    low, sig = t["diff"] < 0, t.p_corr <= .05
    return grade(low.all(), low.sum() >= 4), (
        f"lower {low.sum()} of 6: than SOM {low[:4].sum()} of 4, than SLC in delta {low[4:].sum()} of 2; significantly lower "
        f"{(low & sig).sum()}, significantly higher {(~low & sig).sum()}")


def dependent(study, R):
    return {b: {f"{g} {'>' if w['diff'] > 0 else '<'} {h[:3]} {m} (p {w['p_corr']:.2g})": (g, h, m)
                for g in ("PV", "VIP") for h in ("SOM", "SLC awake") for m in ("cpl", "efficiency")
                for w in [test(study, R, g, h, m, b)] if w["p_corr"] <= .05} for b in BANDS}


def fig6_band(study, R):
    d = dependent(study, R)
    a, b = (set(v.values()) for v in d.values())
    return grade(bool(a | b) and a != b, False), "; ".join(f"{k}: {sorted(v) or 'none'}" for k, v in d.items())


TRENDS = ([("SLC awake", "SLC anest", m, "delta") for m in MEASURES]
          + [("SOM", g, m, b) for b in BANDS for g in ("SLC awake", "PV", "VIP") for m in SOM_WANT]
          + [(g, h, "modularity", b) for b in BANDS for g in ("PV", "VIP") for h in ("SLC awake", "SOM")])


def trends(study, R):
    rows = []
    for a, b, m, k in TRENDS:
        w = {p: test(study, R, a, b, m, k, p) for p in (60, 50, 40)}
        rows.append(dict(a=a, b=b, measure=m, band=k, significant=w[60]["p_corr"] <= .05,
                         **{f"d{p}": x["diff"] for p, x in w.items()},
                         kept=np.sign(w[60]["diff"]) == np.sign(w[50]["diff"]) == np.sign(w[40]["diff"])))
    return pd.DataFrame(rows)


def suppfig67(study, R):
    t = trends(study, R)
    s = t[t.significant] if t.significant.any() else t
    return grade(s.kept.all(), s.kept.mean() > .5), (
        f"significant at the 60th: {t.significant.sum()} of 30, sign kept at 50th and 40th in "
        f"{t.kept[t.significant].sum()}; of all 30, kept in {t.kept.sum()}")


PCTS = (40, 50, 60, 70, 80, 90)


def pieces(study, R):
    """Connected components: of the group mean connectomes, and of each run's."""
    mean, runs = {}, {p: [] for p in PCTS}
    value = np.abs if R.strength == "abs" else np.asarray
    for b in BANDS:
        mats = study.matrices(cn.replace(R, strength="abs"), b)
        for g in GROUPS:
            C = value(np.tanh(np.mean([cn.fisher(c) for h, _, c, _ in mats if h == g], 0)))
            mean[g, b] = [cn.components(C, p) for p in PCTS]
        for _, _, c, _ in mats:
            for p in PCTS:
                runs[p].append(cn.components(value(c), p))
    return pd.DataFrame(mean, index=PCTS).T, pd.DataFrame(runs)


def suppfig8(study, R):
    m, r = pieces(study, R)

    def verdict(n):
        low, high = np.asarray(n)[:3], np.asarray(n)[3:]
        return grade((low == 1).all() and (high > 1).any(), low[2] > 1 and (high > 1).any())
    whole = [int((m[p] == 1).sum()) for p in PCTS[:3]]
    split = int((m[[70, 80, 90]] > 1).any(axis=1).sum())
    a = grade(whole == [10, 10, 10] and split == 10, whole[2] < 10 and split > 0)
    return both([a, verdict(r.median())]), (
        f"(a) whole at the 40th, 50th, 60th {whole} of 10, split at a higher one {split}; (b) median "
        f"{r.median().astype(int).tolist()}, share of runs split at the 60th {(r[60] > 1).mean():.2f}")


# ---------------------------------------------------------------- spectra, Figure 7

def band_of(study, band):
    f = study.runs[0]["freq"]
    return (f >= BANDS[band][0]) & (f <= BANDS[band][1])


def level(study, g, band, R=BASE, **k):
    """Normalized power of each run, averaged over a band."""
    return study.spectra(R, g, **k)[:, band_of(study, band)].mean(1)


def fig7a_infraslow(study, R, **k):
    a, b = level(study, "SLC awake", "infraslow", R, **k), level(study, "SLC anest", "infraslow", R, **k)
    d = b.mean() - a.mean()
    return grade(d < 0, False), (
        f"awake {a.mean():.3f}, anesthetized {b.mean():.3f}; difference {d:+.3f}, "
        f"{d / np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2):+.2f} SD over runs; Welch p {welch(b, a)['p']:.2g}")


def biphasic(study, R, width=.1, **k):
    """Stretches of one sign of anesthetized minus awake. One narrower than the smoothing is not counted
    as a flip or a return (a choice: it is within what the smoothing blurs)."""
    f = study.runs[0]["freq"]
    d = study.spectra(R, "SLC anest", **k).mean(0) - study.spectra(R, "SLC awake", **k).mean(0)
    s = cn.sign_runs(cn.smooth(d, f, width), f, *BANDS["delta"])
    wide = [x for x in s if x[2] - x[1] >= width]
    signs = [x[0] for x in wide]
    up = 1 in signs
    return grade(up and -1 in signs[signs.index(1):], up), wide, len(s) - len(wide)


def fig7a_delta(study, R, **k):
    o, s, n = biphasic(study, R, **k)
    return o, f"{[('+' if a > 0 else '-', b, c) for a, b, c in s]}; narrower stretches {n}"


SPREAD = {"smaller": min, "pooled": lambda a, b: np.sqrt((a ** 2 + b ** 2) / 2), "larger": max}


def cell_types(study, R, sd="smaller", **k):
    """`sd` names whose standard deviation over runs a pair's infra-slow means are held against, which the
    criterion ("within one standard deviation across scans of each other") does not say. The smaller of the two
    asks that each mean lie in the other's band, "of each other", and is the assumed reading. With the larger,
    one mean in the other's band is enough."""
    d = {g: level(study, g, "delta", R, **k).mean() for g in AWAKE}
    low = max(d["SOM"], d["VIP"]) < min(d["PV"], d["SLC awake"])
    near = abs(d["SOM"] - d["VIP"]) < min(abs(d[a] - d[b]) for a in ("SOM", "VIP") for b in ("PV", "SLC awake"))
    i = {g: level(study, g, "infraslow", R, **{**k, "norm": "low"}) for g in AWAKE}   # O15 (b) sets these equal
    apart = [f"{a} {b}" for n, a in enumerate(AWAKE) for b in AWAKE[n + 1:]
             if abs(i[a].mean() - i[b].mean()) > SPREAD[sd](i[a].std(ddof=1), i[b].std(ddof=1))]
    return low, near, apart, d, i


def fig7b(study, R, **k):
    low, near, apart, d, i = cell_types(study, R, **k)
    return grade(low and near and not apart, low and (near or not apart)), (
        f"SOM and VIP lowest in delta {bool(low)}, close {bool(near)}; over 1 SD apart in infra-slow {apart}; delta "
        + " ".join(f"{g} {v:.3g}" for g, v in d.items()) + "; infra-slow " + " ".join(f"{g} {v.mean():.2f}" for g, v in i.items()))


CLAIMS = {
    "fig3-within-above-between": fig3_within,
    "fig3-connectomes-similar": fig3_similar,
    "fig3-somatosensory-visual-lower-within": fig3_lower,
    "suppfig1-within-higher-infraslow": suppfig1,
    "fig4-range-greater-infraslow": fig4_range,
    "fig4-seed-maps-bilateral": fig4_bilateral,
    "fig4-retrosplenial-anesthesia": fig4_retrosplenial,
    "fig4-somatosensory-anesthesia-infraslow": fig4_somatosensory_infraslow,
    "fig4-somatosensory-anesthesia-delta": fig4_somatosensory_delta,
    "fig4-visual-anesthesia": fig4_visual,
    "suppfig2-covariance": suppfig2,
    "fig5-seed-maps-bilateral": fig5_bilateral,
    "fig5-interneurons-differ-alike-infraslow": fig5_alike,
    "fig5-interneurons-delta": fig5_delta,
    "fig5-som-distinct-from-pv-vip": fig5_som,
    "suppfig3-4-som-distinct": suppfig34,
    "fig6-differ-from-random": fig6_random,
    "fig6-wakefulness-infraslow-no-change": fig6_wake_infraslow,
    "fig6-wakefulness-delta": fig6_wake_delta,
    "fig6-som-distinct": fig6_som,
    "fig6-pv-vip-lower-modularity": fig6_modularity,
    "fig6-pv-vip-similar": fig6_similar,
    "fig6-pv-vip-transitivity-trend": fig6_trend,
    "fig6-pv-vip-band-dependent": fig6_band,
    "suppfig6-7-threshold-trends": suppfig67,
    "suppfig8-disjoint-above-60": suppfig8,
    "fig7a-wakefulness-infraslow": fig7a_infraslow,
    "fig7a-wakefulness-delta-biphasic": fig7a_delta,
    "fig7b-cell-types": fig7b,
}
GRAPH_PAIRS = [("SLC awake", "SLC anest")] + [(a, b) for a, b in COMPARE[1:]]
