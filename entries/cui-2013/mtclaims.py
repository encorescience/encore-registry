"""The criteria of claims/cui-2013.yaml applied to a set of fits (mtsim.Pop).

Each function returns the outcome the criterion gives and prints, when asked, every reading it names.
`k` is the number added to the claim's seed (0, 1000 to 4000), which also numbers the split of the fits."""
from concurrent.futures import ProcessPoolExecutor
from multiprocessing import get_context

import numpy as np
from scipy.stats import mannwhitneyu, ranksums, spearmanr, ttest_1samp, ttest_ind, ttest_rel, wilcoxon

import mtsim as S
from mtflow import seed_of

REP, PART, NOT = "reproduced", "partially_reproduced", "not_reproduced"
f2 = lambda x: np.array2string(np.atleast_1d(np.asarray(x, float)), precision=2, suppress_small=True)


def within(x, v, t):
    return bool(np.all(np.abs(np.asarray(x) - np.asarray(v)) <= np.asarray(t) + 1e-12))


def wil(a, b):
    ok = np.isfinite(a) & np.isfinite(b)
    return float(wilcoxon(a[ok], b[ok]).pvalue)


def tpair(a, b):
    return float(ttest_rel(a, b, nan_policy="omit").pvalue)


def improves_most(P, show=False):
    x, v = P.fractions(), np.array([0.862, 0.351, 0.309, 0.202])
    hit = np.abs(x - v) <= 0.1 * v
    if show:
        n = P.ok.sum()
        print(f"units kept {n}; improved {round(x[0]*n)}, both {round(x[1]*n)}, only DS-Sup {round(x[2]*n)}, only NS-Sup {round(x[3]*n)}")
        print("fractions", f2(x), "paper", f2(v), "within 10%", hit)
    return (REP if hit.all() else PART if hit[0] else NOT), x


REFS = (("mo", "E"), ("both", "E"), ("mo", "free"), ("both", "free"))


def best_gain(P, show=False):
    v, t = np.array([14.6, 11.9, 15.8]), np.array([3.2, 5.3, 9.1])
    best, val = 0, None
    for z, r in REFS:
        if r == "free" and not np.isfinite(P.free).all():
            continue
        g = P.gain(z, r)
        for nme, f in (("median", np.median), ("mean", np.mean)):
            x = np.array([f(g[P.ok & (P.best == b), b - 1]) for b in (3, 1, 2)])
            h = int((np.abs(x - v) <= t).sum())
            if h > best:
                best, val = h, x
            if show:
                print(f"zero O1 {'a' if z=='mo' else 'b'}, reference O2 {'a' if r=='E' else 'b'}, {nme:6}: both, DS, NS = {f2(x)} %, within tolerance {h} of 3")
    return (REP if best == 3 else PART if best == 2 else NOT), val


def both_add(P, show=False):
    v = np.array([12.4, 12.1, 20.7])
    L = P.L[P.both]
    p = [wil(L[:, 3], L[:, 1]), wil(L[:, 3], L[:, 2])]
    test = max(p) < 0.05 and np.median(L[:, 3] - L[:, 1]) > 0 and np.median(L[:, 3] - L[:, 2]) > 0
    ok, val = False, None
    for z, r in REFS:
        if r == "free" and not np.isfinite(P.free).all():
            continue
        g = P.gain(z, r)[P.both]
        x = g.mean(0)
        val = x if val is None else val
        ok |= within(x, v, 0.1 * v)
        if show:
            print(f"zero O1 {'a' if z=='mo' else 'b'}, reference O2 {'a' if r=='E' else 'b'}: mean DS, NS, both = {f2(x)} %, median {f2(np.median(g, 0))} %")
    if show:
        print(f"n = {len(L)}; both against DS-Sup only p = {p[0]:.2g}, against NS-Sup only p = {p[1]:.2g} (Wilcoxon signed-rank)")
    return (REP if ok and test else PART if test else NOT), val


def equivalent(P, show=False):
    y = P.L[P.ok, 0]
    out = None
    for q in ("eq4signed", "eq4rect"):
        if q not in P.R[0]["llx"]:
            continue
        x = np.array([r["llx"][q] for r in P.R])[P.ok]
        p = float(ranksums(x, y).pvalue)
        out = p if out is None else out
        if show:
            print(f"{q}: rank-sum p = {p:.2f}; median LLx Eq. 3 {np.median(y):.4f}, Eq. 4 {np.median(x):.4f} bits/spike; median paired difference {np.median(y-x):.4f}, signed-rank p = {wil(x, y):.2g}; n = {len(y)}")
    return (REP if out > 0.05 else NOT), out


def circular_variance(P, show=False, read=("fixed", 12)):
    v = np.array([0.66, 0.72, 0.95])
    I = np.flatnonzero(P.both)
    out = None
    for key in P.R[0]["cv"]:
        c = np.array([P.R[i]["cv"][key] for i in I])
        x = np.nanmedian(c, 0)
        p, pt = wil(c[:, 1], c[:, 2]), tpair(c[:, 1], c[:, 2])
        test = p < 0.05 and np.nanmedian(c[:, 2] - c[:, 1]) > 0
        o = REP if test and within(x, v, 0.1 * v) else PART if test else NOT
        if key == read:
            out = (o, x)
        if show:
            print(f"{key[0]:10} {key[1]:2} tents: median E, DS, NS = {f2(x)}; DS against NS p = {p:.2g} (t test {pt:.2g}); E against DS p = {wil(c[:,0], c[:,1]):.2g}; {o}")
    return out


def delayed(P, show=False, all_readings=False):
    """Main reading: the lobe of largest absolute value of each kernel, whatever its sign. The others: the largest
    positive value; the same within 300 ms; and the main reading in the units whose three main lobes have the sign
    of their component."""
    v, t = np.array([12.6, 25.5]), np.array([4.0, 6.9])
    ok = (P.signs() > 0).all(1)
    T = {"largest lobe": P.latencies(), "largest positive value": P.latencies("positive"), "positive, within 300 ms": P.latencies("positive", 13),
         "largest lobe, signs as named": P.latencies()[ok]}
    out = {}
    for nme, L in T.items():
        d = L[:, 1:] - L[:, :1]
        pw = [wil(L[:, 0], L[:, 1]), wil(L[:, 1], L[:, 2])]
        pt = [tpair(L[:, 0], L[:, 1]), tpair(L[:, 1], L[:, 2])]
        order = np.median(d[:, 0]) > 0 and np.median(L[:, 2] - L[:, 1]) > 0
        val = within(d.mean(0), v, t) or within(np.median(d, 0), v, t)
        test = order and max(pw) < 0.05
        o = REP if test and val else PART if test else NOT
        out[nme] = (o, np.r_[np.median(d, 0), pw])  # the two lags, then the two p values
        if show:
            print(f"{nme}: n = {len(L)}; median latency E, DS, NS = {f2(np.median(L, 0))} ms; after E, median {f2(np.median(d, 0))}, mean {f2(d.mean(0))} ms;")
            print(f"   E against DS p = {pw[0]:.2g} (t {pt[0]:.2g}), DS against NS p = {pw[1]:.2g} (t {pt[1]:.2g}); {o}")
    return out if all_readings else out["largest lobe"]


def component_table(P):
    """Per unit with both components: b, kernel range, net effect and main-lobe sign of each component, and latencies."""
    import pandas as pd
    rows = []
    for i in np.flatnonzero(P.both):
        q = dict(unit=P.cells[i])
        for n, c in zip(("E", "DS", "NS"), P.comps(i)):
            q.update({f"{n} b": c.b, f"{n} kmin": c.k.min(), f"{n} kmax": c.k.max(), f"{n} ksum": c.k.sum(), f"{n} sign": S.main_sign(c),
                      f"{n} lat": S.latency(c.k), f"{n} lat+": S.latency(c.k, "positive")})
        q.pop("NS b")
        rows.append(q)
    return pd.DataFrame(rows)


def spatial(P, which, show=False):
    """which 0: distance from the excitatory centre (Figure 5D); 1: dispersion (Figure 5E)."""
    out = None
    for norm in (True, False):
        for scale in (True, False):
            s = P.spatial(norm, scale)
            a, b = s[:, 2 * which], s[:, 2 * which + 1]
            p, q = wil(a, b), tpair(a, b)
            up = np.nanmedian(b - a) > 0
            o = REP if up and p < 0.05 else NOT
            out = (o, np.array([np.nanmedian(a), np.nanmedian(b), p])) if out is None else out
            if show:
                print(f"weights {'normalised' if norm else 'raw       '}, {'in receptive field sizes' if scale else 'unscaled'}: median DS {np.nanmedian(a):.2f}, NS {np.nanmedian(b):.2f}; NS farther in {int(np.nansum(b > a))} of {len(a)}; p = {p:.2g} (t test {q:.2g})")
    return out


GROUPS = ("antagonistic", "orthogonal", "opponent")


def group_counts(P, show=False):
    v = np.array([0.418, 0.309, 0.273])
    G = P.groups()
    g = np.digitize(G[:, 1], [45, 135])
    a = np.bincount(g, minlength=3) / len(G)
    opp = (g == 2) & (G[:, 2] >= 0.34)
    b = np.array([(g == 0).sum(), (g == 1).sum(), opp.sum()]) / len(G)
    h = np.histogram(G[:, 1], np.arange(0, 181, 30))[0]
    outer = min(h[0], h[5]) > h[1:5].max()
    o = REP if within(a, v, 0.1 * v) or within(b, v, 0.1 * v) else PART if outer else NOT
    if show:
        print(f"n = {len(G)}; (a) antagonistic, orthogonal, opponent = {np.bincount(g, minlength=3)}, fractions {f2(a)}; (b) {f2(b)}; paper {f2(v)}")
        print("direction difference in 30-degree bins:", h, "; both outer bins above every inner bin:", bool(outer))
        for lim in (0.1, 0.3, 0.5):
            u = G[:, 6] >= lim
            print(f"   units whose two tunings both have b >= {lim}: {u.sum()}, groups {np.bincount(g[u], minlength=3)}, fractions {f2(np.bincount(g[u], minlength=3) / u.sum())}, bins {np.histogram(G[u, 1], np.arange(0, 181, 30))[0]}")
    return o, a


def opponent_overlaps(P, show=False):
    G = P.groups()
    g = np.digitize(G[:, 1], [45, 135])
    m = np.array([np.nanmedian(G[g == j, 2]) for j in range(3)])  # NaN: DS-Sup weights all zero
    n = int(m[2] > m[0]) + int(m[2] > m[1])
    if show:
        print("median overlap:", dict(zip(GROUPS, m.round(2))), f"; opponent against the rest, Mann-Whitney U p = {mannwhitneyu(G[g == 2, 2], G[g < 2, 2]).pvalue:.2g}")
    return (NOT, PART, REP)[n], m


def antagonistic_nssup(P, show=False):
    G = P.groups()
    A = G[G[:, 1] < 45]
    n, ns, far = len(A), int(A[:, 3].sum()), int((A[:, 5] > A[:, 4]).sum())
    if show:
        print(f"{n} antagonistic units; NS-Sup also in the best model in {ns}; farther than DS-Sup in {far}: (a) {far}/{n}, (b) {far}/{ns}")
    return (REP if far > n / 2 or (ns and far > ns / 2) else NOT), np.array([far / n, far / max(ns, 1)])


FLOW = ("trans-x", "trans-y", "expansion", "rotation", "shear 1", "shear 2")


def flow_errors(P, show=False):
    out, I = None, np.flatnonzero(P.both)
    for data in ("test", "all"):
        for lag in ("peak", "kernel", "zero"):
            F = np.stack([P.R[i]["flow"][data, lag] for i in I])
            e = np.abs(F[:, 1:3] - F[:, :1])
            p = np.array([wil(e[:, 0, c], e[:, 1, c]) for c in range(6)])
            w = (p < 0.05) & (np.median(e[:, 0] - e[:, 1], 0) > 0)
            n = int(w.sum())
            o = REP if n == 6 else PART if n >= 3 else NOT
            out = (o, np.array([n])) if out is None else (out[0], np.r_[out[1], n])
            if show:
                print(f"{'held-out segments' if data == 'test' else 'all data'}, lag '{lag}': median error MO {f2(np.median(e[:, 0], 0))}, ES {f2(np.median(e[:, 1], 0))}, p {f2(p)}; ES better at p < 0.05 in {n} of 6; {o}")
    if show:
        for lag in ("peak", "kernel", "zero"):
            for k in ("pearson", "shift"):
                p = np.stack([P.R[i]["flow"]["p", lag][k] for i in I])
                print(f"measured correlation at p < 0.05 on all data, lag '{lag}', p from {'independent bins' if k == 'pearson' else 'circular shifts  '}: units per component {(p < 0.05).sum(0)}; with any of the four nontranslational ones {(p[:, 2:] < 0.05).any(1).sum()} of {len(I)}, with Bonferroni over the four {(p[:, 2:] < 0.0125).any(1).sum()}")
    return out


def simulate(P, k, claim="fig7b-mo-es-diverge"):
    """The simulation of Figure 7B and 7C under every reading, stacked over units."""
    out, I = {}, np.flatnonzero(P.both)
    for mix in ("power", "amplitude"):
        for gain in ("sum", "peak"):
            for ext in ("grid", "aperture"):
                rng = np.random.default_rng(seed_of(claim, k))
                M = [S.flow_simulation(P.R[i]["models"], P.R[i]["top"], P.R[i]["sd"], P.R[i]["diam"], rng, mix, gain, ext) for i in I]
                for o in ("rate", "signal"):
                    key = (mix, gain, ext, o)
                    out[key] = {m: np.array([x[o, m] for x in M]) for m in ("ESN", "ES", "EN")}
                    out[key].update({("t", m): np.array([x[o, "trans", m] for x in M]) for m in S.KEYS})
    return out


# The reading adopted for the simulations (assumption): fraction of power (the axis of Figure 7B), stimulus
# held constant, output the firing rate, and stimuli within the unit's aperture, as every optic flow stimulus
# the Methods describe for these units was; on the whole grid the gradients give speeds far above those the
# speed tuning was fitted on.
MAIN = ("power", "sum", "aperture", "rate")


def _rho(x):
    f = np.tile(S.FRACS, (len(x), 1))
    return spearmanr(f.ravel(), x.ravel(), nan_policy="omit")


def diverge(sim, show=False):
    v, t = np.array([0.91, 0.67, -0.38]), np.array([0.06, 0.06, 0.038])
    res = []
    for key, c in sim.items():
        r = _rho(c["ESN"])
        x = np.array([np.nanmean(c["ESN"][:, 0]), np.nanmean(c["ESN"][:, 10]), r[0]])
        o = REP if within(x, v, t) else PART if r[0] < 0 and r[1] < 0.05 else NOT
        res.append((o, x))
        if show:
            print(f"{'/'.join(key):28} r at 0 = {x[0]:.3f}, at 1 = {x[1]:.3f}, rho = {x[2]:.3f} (p = {r[1]:.1g}); {o}")
    best = [r for r in res if r[0] == REP]
    return best[0] if best else res[list(sim).index(MAIN)]


def dssup_drives(sim, show=False):
    res = []
    for key, c in sim.items():
        r = _rho(c["ES"])
        for vs in ("ESN", "ES"):
            for paired in (True, False):
                n = 0
                for j in range(1, 11):
                    a, b = c["EN"][:, j], c[vs][:, j]
                    p = tpair(a, b) if paired else ttest_ind(a, b, nan_policy="omit").pvalue
                    n += int(p < 0.05 and np.nanmean(a) > np.nanmean(b))
                o = REP if n == 10 and abs(r[0] + 0.36) <= 0.036 else PART if n > 5 else NOT
                res.append((key, vs, paired, o, n, r[0]))
        if show:
            q = {(x[1], x[2]): x[4] for x in res[-4:]}
            print(f"{'/'.join(key):28} DS-Sup only rho = {r[0]:.3f}; NS-Sup only above full ES at {q['ESN', True]} (unpaired {q['ESN', False]}), above DS-Sup only at {q['ES', True]} (unpaired {q['ES', False]}) of 10 levels; mean |DS only - full| {np.nanmean(np.abs(np.nanmean(c['ES'] - c['ESN'], 0))):.3f}")
    x = [x for x in res if x[0] == MAIN and x[1] == "ESN" and x[2]][0]
    return x[3], np.array([x[5], x[4]])


def follows_translation(sim, show=False, read=MAIN):
    out = None
    for key, c in sim.items():
        for r, nme in enumerate(("preferred direction", "multiple", "mean of two")):
            q = {}
            for m in ("ESN", "ES", "EN"):
                a, b = c["t", "E"][:, r, 1:5], c["t", m][:, r, 1:5]
                p = np.array([tpair(a[:, j], b[:, j]) for j in range(4)])
                pu = np.array([ttest_ind(a[:, j], b[:, j]).pvalue for j in range(4)])
                up = a.mean(0) > b.mean(0)
                q[m] = (int(((p < 0.05) & up).sum()), int((p < 0.05).sum()), int(((pu < 0.05) & up).sum()), int((pu < 0.05).sum()))
            o = [NOT if q["ESN"][z] < 4 else REP if q["ES"][z] == 4 and q["EN"][z + 1] == 0 else PART for z in (0, 2)]
            if key == read and r == 0:
                d = np.nanmean(c["t", "E"][:, 0] - c["t", "ESN"][:, 0], 0)
                out = (o[0], d)
            if show and key[3] == "rate":
                print(f"{'/'.join(key):26} {nme:19}: levels (of 10, 20, 30, 40%) MO above ES {q['ESN'][0]}, above DS only {q['ES'][0]}, different from NS only {q['EN'][1]}; {o[0]} (unpaired {q['ESN'][2]}, {q['ES'][2]}, {q['EN'][3]}; {o[1]})")
    if show:
        print("MO minus ES at 0 to 90%, main reading:", f2(out[1][:10]))
        g = sim[read[:2] + ("grid",) + read[3:]]
        print("MO minus ES at 0 to 90%, stimuli on the whole grid:", f2(np.nanmean(g["t", "E"][:, 0, :10] - g["t", "ESN"][:, 0, :10], 0)))
    return out


DEC = "fig8c-es-decodes-better"


def decoding(P, k, gains=("sum", "peak"), offsets=(0.0, 5.0, 10.0), many=0, claim=DEC):
    """Signals of all model copies for the training motions, other motions, and displaced objects."""
    rng = np.random.default_rng(seed_of(claim, k))
    V, V2 = S.motions(rng), S.motions(rng)
    D = dict(V=V, V2=V2, G={}, k=k)
    if many:
        D["G"]["sum", "flip"] = S.population_clones(P, V, 0.0, "sum", flip=True)
    for g in gains:
        for off in offsets if g == "sum" else (0.0,):
            D["G"][g, off] = S.population_clones(P, V, off, g)
        D["G"][g, "test"] = S.population_clones(P, V2, 0.0, g)
    if many:
        D["Vm"] = S.motions(rng, many)
        D["G"]["sum", "many"] = S.population_clones(P, D["Vm"], 0.0, "sum")
    I = list(np.flatnonzero(P.both))
    G = P.groups()
    gr = np.digitize(G[:, 1], [45, 135])
    D["units"] = [[I.index(int(u)) for u in G[(gr == j) & (G[:, 3] == 1), 0]] for j in range(3)]
    return D


def _errors(D, gain, reading, claim, share=True, units=None, own=False, add=0):
    """Errors of the decoder. The cells come from the claim's generator and the Poisson counts from its second one (seed + 1).
    own=True takes the counts from the first one too. add moves both seeds."""
    rng = np.random.default_rng(seed_of(claim, D["k"]) + add)
    noise = None if own else np.random.default_rng(seed_of(claim, D["k"]) + add + 1)
    if reading == "many":
        return S.decode(D["G"]["sum", "many"], D["Vm"], rng, "heldout", units, share=share, G2=D["G"]["sum", "test"], V2=D["V2"])
    kw = dict(G2=D["G"][gain, "test"], V2=D["V2"]) if reading in ("heldout", "noiseheld") else {}
    if reading == "flip":
        return S.decode(D["G"]["sum", "flip"], D["V"], rng, "noise", units, share=share, noise=noise)
    if reading in ("noiseheld", "win0.25", "win4", "nrep3", "nrep30"):
        kw.update({"win0.25": dict(win=0.25), "win4": dict(win=4.0), "nrep3": dict(nrep=3), "nrep30": dict(nrep=30)}.get(reading, {}))
        reading = "noise"
    return S.decode(D["G"][gain, 0.0], D["V"], rng, reading, units, share=share, noise=noise, **kw)


_D = None


def _job(a):
    return _errors(_D, *a[0], **a[1])


def _all_errors(D, jobs):
    """_errors for each of jobs (arguments, keywords), in four processes that share D. Every job has its own generators, so
    the numbers are those of one process."""
    global _D
    _D = D
    with ProcessPoolExecutor(4, mp_context=get_context("fork")) as ex:
        return list(ex.map(_job, jobs))


READ = (("sum", "noise"), ("sum", "heldout"), ("sum", "train"), ("peak", "noise"), ("peak", "heldout"), ("sum", "many"),
        ("sum", "noiseheld"), ("peak", "noiseheld"), ("sum", "win0.25"), ("sum", "win4"), ("sum", "nrep3"), ("sum", "nrep30"), ("sum", "flip"))
NAMES = {"noise": "(b) training motions with Poisson noise", "heldout": "(a) held-out motions", "train": "(c) training motions, no noise",
         "many": "variant: fitted on 1000 motions, held-out test", "noiseheld": "variant: Poisson noise, tested on held-out motions with noise",
         "win0.25": "variant of (b): counts in 0.25 s", "win4": "variant of (b): counts in 4 s", "nrep3": "variant of (b): 3 repeats per motion",
         "nrep30": "variant of (b): 30 repeats per motion", "flip": "variant of (b): vertical axis reversed as in GetVelField.m"}


def es_decodes(D, show=False):
    out = None
    jobs = [(g, r, share) for g, r in (READ if show else READ[:1]) if r not in ("many", "flip") or "Vm" in D for share in ((True, False) if show and r == "noise" else (True,))]
    E = _all_errors(D, [((g, r, DEC, share), {}) for g, r, share in jobs]) if show else [_errors(D, g, r, DEC, share) for g, r, share in jobs]
    for (g, r, share), e in zip(jobs, E):
        p = np.array([ttest_ind(e[:, 0, c], e[:, 2, c]).pvalue for c in range(3)])
        pp = np.array([ttest_rel(e[:, 0, c], e[:, 2, c]).pvalue for c in range(3)])
        n = int(((p < 0.05) & (e[:, 2].mean(0) < e[:, 0].mean(0))).sum())
        o = (NOT, PART, PART, REP)[n]
        out = (o, np.r_[e[:, 0].mean(0), e[:, 2].mean(0)]) if out is None else out
        if show:
            print(f"{NAMES[r]}, gain {g}, {'one draw for all models' if share else 'own draw per model'}: error vx, vy, vz (%)\n    MO {f2(e[:, 0].mean(0))}, DS only {f2(e[:, 1].mean(0))}, full ES {f2(e[:, 2].mean(0))}; p unpaired {f2(p)}, paired {f2(pp)}; {o}")
    return out


def draws_check(D, n=20):
    """fig8c-es-decodes-better and fig8c-nssup-no-further-gain in the adopted reading under other draws of cells and counts, for
    both ways a constant motion can drive the kernels, and with the counts taken from the generator of the cells."""
    t = lambda e, a: (np.array([ttest_ind(e[:, a, c], e[:, 2, c]).pvalue for c in range(3)]), 100 * (1 - e[:, 2].mean(0) / e[:, a].mean(0)))
    e = _errors(D, "sum", "noise", DEC, own=True)
    for a, nme in ((0, "MO"), (1, "DS only")):
        p, r = t(e, a)
        print(f"counts from the generator of the cells, gain sum: full ES error lower than {nme} by {f2(r)} %, p {np.round(p, 3)}")
    for g in ("sum", "peak"):
        E = _all_errors(D, [((g, "noise", DEC), dict(add=2 * j)) for j in range(n)])
        for a, nme in ((0, "MO"), (1, "DS only")):
            p, r = map(np.array, zip(*(t(e, a) for e in E)))
            low = (p < 0.05) & (r > 0)
            print(f"{n} draws, gain {g}: full ES error lower than {nme} by {f2(r.min(0))} to {f2(r.max(0))} % (vx, vy, vz); lower at p < 0.05 in {low.sum(0)} draws, in all three dimensions in {low.all(1).sum()}, in none in {(~low.any(1)).sum()}")


def nssup_gain(D, show=False):
    out = None
    jobs = [(g, r) for g, r in (READ if show else READ[:1]) if r not in ("many", "flip") or "Vm" in D]
    E = _all_errors(D, [((g, r, DEC), {}) for g, r in jobs]) if show else [_errors(D, g, r, DEC) for g, r in jobs]
    for (g, r), e in zip(jobs, E):
        p = np.array([ttest_ind(e[:, 1, c], e[:, 2, c]).pvalue for c in range(3)])
        red = 100 * (1 - e[:, 2].mean(0) / e[:, 1].mean(0))
        n = int(((p < 0.05) & (red > 0)).sum())
        out = ((NOT if n else REP), red) if out is None else out
        if show:
            print(f"{NAMES[r]}, gain {g}: full ES error lower than DS only by {f2(red)} % (vx, vy, vz), p {f2(p)}")
    return out


def gain_by_type(D, show=False, claim="fig8d-gain-depends-on-type"):
    out = None
    jobs = [(g, r) for g, r in (READ if show else READ[:1]) if r not in ("many", "flip") or "Vm" in D]
    todo = [(g, r, j) for g, r in jobs for j in range(3) if D["units"][j]]
    args = [((g, r, claim), dict(units=D["units"][j])) for g, r, j in todo]
    E = dict(zip(todo, _all_errors(D, args) if show else [_errors(D, *a, **k) for a, k in args]))
    for g, r in jobs:
        pos, red = [], []
        for j in range(3):
            if not D["units"][j]:
                pos.append(np.zeros(3, bool)); red.append(np.full(3, np.nan))
                continue
            e = E[g, r, j]
            x = 100 * (e[:, 0] - e[:, 2]) / np.maximum(e[:, 0], 1e-9)
            p = np.array([ttest_1samp(x[:, c], 0).pvalue for c in range(3)])
            pos.append((p < 0.05) & (x.mean(0) > 0)); red.append(x.mean(0))
            if show and r not in ("train",):
                print(f"{NAMES[r]}, gain {g}, {GROUPS[j]:12} ({len(D['units'][j])} units): reduction {f2(x.mean(0))} %, p {f2(p)}; pooled over dimensions {x.mean():.1f} %, p = {ttest_1samp(x.ravel(), 0).pvalue:.2g}")
        both = pos[0].all() and pos[1].all()
        o = REP if both and not pos[2].any() else PART if both else NOT
        out = (o, np.array(red)) if out is None else out
        if show and r != "train":
            print("   ", o)
    return out


def off_centre(D, show=False, claim="decoding-degrades-off-center"):
    """Reading 1: decoder fitted at the centre, tested off centre; reading 2: fitted and tested off centre."""
    res, gen = {}, lambda j=0: np.random.default_rng(seed_of(claim, D["k"]) + j)
    base = S.decode(D["G"]["sum", 0.0], D["V"], gen(), "noise", noise=gen(1))
    for mode in ("centre", "moved"):
        ok = True
        for off in (5.0, 10.0):
            if mode == "centre":
                e = S.decode(D["G"]["sum", 0.0], D["V"], gen(), "noise", G2=D["G"]["sum", off], V2=D["V"], noise=gen(1))
            else:
                e = S.decode(D["G"]["sum", off], D["V"], gen(), "noise", noise=gen(1))
            p = np.array([[ttest_ind(e[:, q, c], base[:, q, c]).pvalue for c in range(3)] for q in (0, 2)])
            up = e.mean(0)[[0, 2]] > base.mean(0)[[0, 2]]
            ok &= bool(((p < 0.05) & up).all())
            if show:
                print(f"decoder fitted {'at the centre' if mode == 'centre' else 'off centre  '}, object {off:.0f} deg away: MO {f2(e[:, 0].mean(0))} against {f2(base[:, 0].mean(0))}; ES {f2(e[:, 2].mean(0))} against {f2(base[:, 2].mean(0))}; worse at p < 0.05 in {int(((p < 0.05) & up).sum())} of 6")
        res[mode] = ok
    return (REP if any(res.values()) else NOT), res


def evaluate(a):
    """Outcomes and values of all claims for one split: a = (fits, k). Used for the four extra seeds, and for
    the claim's own seed with some responses left out."""
    import warnings
    warnings.simplefilter("ignore", RuntimeWarning)
    R, k = a
    P = S.Pop(R)
    out = {"suppression-improves-most": improves_most(P),
           "best-model-likelihood-gain": best_gain(P), "fig5a-both-components-add": both_add(P),
           "fig5c-suppression-delayed": delayed(P),
           "fig5d-nssup-farther": spatial(P, 0), "fig5e-nssup-more-dispersed": spatial(P, 1),
           "fig5f-group-counts": group_counts(P), "fig5f-opponent-overlaps": opponent_overlaps(P),
           "fig6a-antagonistic-with-nssup": antagonistic_nssup(P), "fig7a-flow-correlations": flow_errors(P)}
    sim = simulate(P, k)
    out["fig7b-mo-es-diverge"] = diverge(sim)
    out["fig7b-dssup-drives-divergence"] = dssup_drives(sim)
    out["fig7c-mo-follows-translation"] = follows_translation(sim)
    D = decoding(P, k, gains=("sum",))
    out["fig8c-es-decodes-better"] = es_decodes(D)
    out["fig8c-nssup-no-further-gain"] = nssup_gain(D)
    out["fig8d-gain-depends-on-type"] = gain_by_type(D)
    out["decoding-degrades-off-center"] = off_centre(D)
    if "cv" in R[0]:  # these two need fits made with tents and eq4
        out["subunit-formulation-equivalent"] = equivalent(P)
        out["fig5b-circular-variance"] = circular_variance(P)
        out["cv alternated"] = circular_variance(P, read=("alternated", 12))
    out["latency"] = delayed(P, all_readings=True)
    out["null"] = P.cells[P.null].tolist()
    return k, out
