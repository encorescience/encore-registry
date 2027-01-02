"""The criteria of the claims file, applied to one set of source values.

The notebook shows each claim's test in its own section, under the adopted reading and the registration's
own seed. `judge` applies the same criteria to other values: another reading of O1 and O4, or another seed
of the image registration. It returns one row per claim that rests on source values.
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import scipy.sparse as sp
from scipy import stats

import mmn_stats as S
from mmn_meg import PARCELS, TIMES, WINDOWS

IFG = {"44, 45": ["44", "45"], "with neighbours": ["44", "45", "47l", "p47r", "IFSa", "IFSp", "IFJa", "IFJp"]}
# Table 3, printed means and SDs: (FEsz pitch, FEsz duration, C pitch, C duration)
TABLE3 = {("A1", "L"): (0.28, 0.20, 0.30, 0.15, 0.32, 0.16, 0.47, 0.32), ("A1", "R"): (0.27, 0.15, 0.46, 0.33, 0.33, 0.19, 0.51, 0.32),
          ("MBelt", "L"): (0.20, 0.10, 0.22, 0.10, 0.26, 0.16, 0.29, 0.18), ("MBelt", "R"): (0.28, 0.18, 0.38, 0.222, 0.32, 0.16, 0.44, 0.18),
          ("LBelt", "L"): (0.26, 0.16, 0.28, 0.13, 0.27, 0.12, 0.41, 0.26), ("LBelt", "R"): (0.28, 0.18, 0.47, 0.34, 0.34, 0.20, 0.51, 0.31),
          ("PBelt", "L"): (0.28, 0.18, 0.30, 0.14, 0.28, 0.18, 0.43, 0.26), ("PBelt", "R"): (0.28, 0.17, 0.28, 0.17, 0.32, 0.17, 0.32, 0.17)}
CLINICAL = ["panss_total", "panss_pos", "panss_neg", "psych2scan", "med2scan", "cpz"]
ORDER = [(0, "L"), (0, "R"), (1, "L"), (1, "R")]  # deviant and hemisphere, as the paper lists them


class Surface:
    """Smoothing and peaks on the template cortex."""

    def __init__(self, tpl):
        self.lab, n_lh = tpl["labels"], tpl["n_lh"]
        self.hemi = np.array(["L"] * n_lh + ["R"] * (len(self.lab) - n_lh))
        self.cortex = self.lab != "none"
        tri = np.concatenate(tpl["tris"])
        e = np.concatenate([tri[:, [0, 1]], tri[:, [1, 2]], tri[:, [2, 0]]])
        adj = sp.coo_matrix((np.ones(2 * len(e)), (np.r_[e[:, 0], e[:, 1]], np.r_[e[:, 1], e[:, 0]])), shape=(len(self.lab),) * 2).tocsr()
        adj.data[:] = 1
        adj = adj + sp.eye(len(self.lab))
        self.avg = sp.diags(1 / np.asarray(adj.sum(1)).ravel()) @ adj
        # 10 mm FWHM as repeated averaging over neighbours (FreeSurfer's relation between FWHM and iterations)
        self.mni = np.concatenate(tpl["rr"])
        area = 0.5 * np.linalg.norm(np.cross(self.mni[tri[:, 1]] - self.mni[tri[:, 0]], self.mni[tri[:, 2]] - self.mni[tri[:, 0]]), axis=1).sum() / len(self.lab)
        self.n_iter = int(1.14 * 4 * np.pi * (10 / 2.355) ** 2 / (7 * area) + 0.5)

    def smooth(self, x):
        for _ in range(self.n_iter):
            x = self.avg @ x
        return x

    def strongest(self, m, h):
        """Parcel of the largest vertex, its index, and the parcel with the largest mean."""
        k = np.flatnonzero((self.hemi == h) & self.cortex)
        v = k[m[k].argmax()]
        means = pd.Series(m[k]).groupby(self.lab[k]).mean()
        return self.lab[v], v, means.idxmax(), means


def _graded(n, full, part):
    return "reproduced" if n >= full else "partially reproduced" if n >= part else "not reproduced"


def _yes(ok):
    return "reproduced" if ok else "not reproduced"


def judge(res, G, people, surf, reading=(0, 0, "a")):
    """Rows of (claim, the values it is judged on, outcome). `res` needs the keys "tc" and "map"."""
    a, b, _ = reading
    rows = []

    def add(claim, value, outcome):
        rows.append({"claim": claim, "value": value, "outcome": outcome})

    def v(g, d, parcel="A1"):
        return S.log_values(res, G[g], d, parcel, reading)

    # maps (Figure 3)
    maps = {(g, d): surf.smooth(np.mean([res[s]["map"][a, b, d] for s in G[g]], 0)) for g in ("C", "FEsz") for d in (0, 1)}
    top = [surf.strongest(m, h) for m in maps.values() for h in "LR"]
    n = [sum(t[i] in PARCELS for t in top) for i in (0, 2)]
    add("fig3-sources-in-auditory-cortex", f"{n[0]} and {n[1]} of 8 maps", _graded(max(n), 8, 4))
    add("sources-same-location", f"{n[0]} and {n[1]} of 8 maps", _yes(max(n) == 8))
    low = [sum(m[(surf.hemi == h) & np.isin(surf.lab, ps)].mean() < min(m[(surf.hemi == h) & (surf.lab == p)].mean() for p in PARCELS)
               for m in maps.values() for h in "LR") for ps in IFG.values()]
    add("no-frontal-sources", f"{low[0]} and {low[1]} of 8 maps", _yes(min(low) == 8))

    # parcel means (Table 3, Figure 4a)
    raw = {(p, h, g, d): S.raw_values(res, G[g], d, p, a, b)[:, k] for p in PARCELS for k, h in enumerate("LR") for g in ("FEsz", "C") for d in (0, 1)}
    mean = {p: np.mean([x.mean() for k, x in raw.items() if k[0] == p]) for p in PARCELS}
    best = max(mean, key=mean.get)
    add("a1-largest-source-activity", f"{best} {mean[best]:.3f}", _yes(best == "A1"))
    post, pre, hit = TIMES >= 0, TIMES <= 0, [0, 0]
    for g in ("C", "FEsz"):
        for d in (0, 1):
            for h in "LR":
                w = np.abs(np.mean([res[s]["tc"][a, b, d, S.column("A1", h)] for s in G[g]], 0))
                t, clear, x = TIMES[post][w[post].argmax()], w[post].max() > w[pre].max(), (0.11, 0.16)[d]
                lo, hi = WINDOWS[S.DEV[d]]
                hit[0] += clear and abs(t - x) <= 0.1 * x + 1e-9
                hit[1] += clear and lo - 1e-9 <= t <= hi + 1e-9
    add("fig4a-a1-source-peaks", f"{hit[0]} and {hit[1]} of 8", _graded(max(hit), 8, 4))
    for claim, ps, full, part in (("table3-a1-means", PARCELS[:1], 8, 4), ("table3-belt-means", PARCELS[1:], 22, 11)):
        n = [0, 0]
        for (p, h), t in TABLE3.items():
            for i, (g, d) in enumerate((("FEsz", 0), ("FEsz", 1), ("C", 0), ("C", 1))):
                if p in ps and not (p == "PBelt" and h == "R" and d == 1):
                    x = raw[p, h, g, d]
                    for j, y in enumerate((x.mean(), np.log10(x).mean())):
                        n[j] += abs(y - t[2 * i]) <= t[2 * i + 1] / np.sqrt(26)
        add(claim, f"{max(n)} of {full}", _graded(max(n), full, part))

    # group tests
    def t(con, pat, d, h):
        return S.ttest(v(con, d)[:, "LR".index(h)], v(pat, d)[:, "LR".index(h)])
    A = {(pat, d, p): S.anova(v("C", d, p), v(pat, d, p)) for pat in ("FEsz", "FEP") for d in (0, 1) for p in (PARCELS if pat == "FEsz" else PARCELS[:1])}
    r = A["FEsz", 0, "A1"]["group"]
    add("a1-pmmn-group-trend", f"p {r['p']:.3f}", _yes(r["p"] >= 0.05))
    q = [t("C", "FEsz", 0, h) for h in "LR"]
    add("fig4b-a1-pmmn-per-hemisphere", f"p {q[0]['p']:.3f}, {q[1]['p']:.3f}", _yes(min(x["p"] for x in q) >= 0.05))
    r = A["FEsz", 1, "A1"]
    add("a1-dmmn-reduced", f"p {r['group']['p']:.3f}", _yes(r["group"]["p"] < 0.05 and r["group"]["sign"] > 0))
    add("a1-dmmn-no-interaction", f"p {r['interaction']['p']:.3f}", _yes(r["interaction"]["p"] >= 0.05))

    def reduced(r, d, tol):
        if not (r["p"] < 0.05 and r["t"] > 0):
            return "not reproduced"
        return "reproduced" if abs(r["d"] - d) <= tol else "partially reproduced"
    left, right = t("C", "FEsz", 1, "L"), t("C", "FEsz", 1, "R")
    add("fig4b-a1-dmmn-left-reduced", f"p {left['p']:.3f}, d {left['d']:.3f}", reduced(left, 0.61, 0.061))
    add("fig4b-a1-dmmn-right-not-reduced", f"p {right['p']:.3f}", _yes(right["p"] >= 0.05))
    for d, claim in ((0, "belt-pmmn-no-difference"), (1, "belt-dmmn-no-difference")):
        ps = [A["FEsz", d, p]["group"]["p"] for p in PARCELS[1:]]
        add(claim, "p " + ", ".join(f"{x:.3f}" for x in ps), _yes(min(ps) >= 0.05))

    # affective patients and the full sample
    m = {g: np.array([v(g, d)[:, "LR".index(h)].mean() for d, h in ORDER]) for g in ("C", "FEsz", "FEAff")}
    ds = np.abs([t("C", "FEAff", d, h)["d"] for d, h in ORDER])
    within = (np.abs(ds - (0.13, 0.29, 0.01, 0.11)) <= (0.05, 0.029, 0.05, 0.05)).sum()
    near = (np.abs(m["FEAff"] - m["C"]) < np.abs(m["FEsz"] - m["FEAff"])).all()
    add("fig5-affective-like-controls", f"{within} of 4 d within", "reproduced" if within == 4 else "partially reproduced" if near else "not reproduced")
    ds = np.array([t("FEAff", "FEsz", d, h)["d"] for d, h in ORDER])
    within = (np.abs(ds - (0.57, 0.84, 0.76, 0.27)) <= (0.057, 0.084, 0.076, 0.027)).sum()
    lowest = ((m["FEsz"] < m["C"]) & (m["FEsz"] < m["FEAff"])).all()
    add("fig5-fesz-below-affective", f"{within} of 4 d within", "not reproduced" if not lowest else "reproduced" if within == 4 else "partially reproduced")
    ps = [A["FEP", 0, "A1"]["group"]["p"]] + [t("C", "FEP", 0, h)["p"] for h in "LR"]
    add("fep-a1-pmmn-trend", "p " + ", ".join(f"{x:.3f}" for x in ps), _yes(min(ps) >= 0.05))
    r = A["FEP", 1, "A1"]["group"]
    add("fep-a1-dmmn-reduced", f"p {r['p']:.3f}", _yes(r["p"] < 0.05 and r["sign"] > 0))
    r = t("C", "FEP", 1, "L")
    add("fep-a1-dmmn-left-reduced", f"p {r['p']:.3f}, d {r['d']:.3f}", reduced(r, 0.53, 0.053))
    r = t("C", "FEP", 1, "R")
    add("fep-a1-dmmn-right-not-reduced", f"p {r['p']:.3f}", _yes(r["p"] >= 0.05))
    add("dmmn-effect-above-scalp-meta-analysis", f"d {left['d']:.3f}", _yes(left["d"] > 0.47))
    x, y = v("C", 1)[:, 0], v("FEsz", 1)[:, 0]
    share, ovl = np.mean((y >= x.min()) & (y <= x.max())), 2 * stats.norm.cdf(-abs(left["d"]) / 2)
    add("dmmn-overlap-with-controls", f"{share:.3f}, {ovl:.3f}", _yes(share > 0.5))

    # clinical measures (Table 4)
    c = table4(res, G, people, reading)
    k = c[(c.measure == "psych2scan") & (c.A1 == "R")].set_index("group")
    ok = [abs(k.rho[g] - x) <= 0.1 * abs(x) and k.p[g] < 0.05 for g, x in (("FEP", -0.408), ("FEsz", -0.447))]
    part = (k.rho < 0).all() and (k.p < 0.05).any()
    add("table4-right-a1-duration-of-illness", f"rho {k.rho['FEP']:.3f}, {k.rho['FEsz']:.3f}", "reproduced" if all(ok) else "partially reproduced" if part else "not reproduced")
    # over the 32 tests of the table, the eight on volumes counted at p = 1
    adj = S.bh(np.r_[c.p, np.ones(8)])[:len(c)][((c.measure == "psych2scan") & (c.A1 == "R")).to_numpy()]
    add("table4-duration-correlation-not-fdr", "adjusted p " + ", ".join(f"{x:.3f}" for x in adj), _yes(adj.min() >= 0.05))
    o = c[c.measure != "psych2scan"]
    add("table4-other-clinical-no-correlation", f"{(o.p >= 0.05).sum()} of 20", _yes((o.p >= 0.05).sum() > 10))
    z = c[c.measure == "cpz"]
    add("cpz-no-correlation", f"smallest p {z.p.min():.3f}", _yes(z.p.min() >= 0.05))
    return pd.DataFrame(rows).set_index("claim")


def key_tests(res, G, reading=(0, 0, "a")):
    """p of the group tests that lie nearest to 0.05."""
    out = {}
    for name, d, pat, p in (("A1 pMMN, FEsz", 0, "FEsz", "A1"), ("A1 dMMN, FEsz", 1, "FEsz", "A1"), ("left A1 dMMN, FEsz", 1, "FEsz", 0), ("right A1 dMMN, FEsz", 1, "FEsz", 1),
                            ("MBelt dMMN, FEsz", 1, "FEsz", "MBelt"), ("LBelt dMMN, FEsz", 1, "FEsz", "LBelt"), ("PBelt dMMN, FEsz", 1, "FEsz", "PBelt"),
                            ("A1 dMMN, FEP", 1, "FEP", "A1"), ("left A1 dMMN, FEP", 1, "FEP", 0)):
        x, y = (S.log_values(res, G[g], d, p if isinstance(p, str) else "A1", reading) for g in ("C", pat))
        out[name] = S.anova(x, y)["group"]["p"] if isinstance(p, str) else S.ttest(x[:, p], y[:, p])["p"]
    return out


def plot_key_tests(by_seed):
    fig, ax = plt.subplots(figsize=(8, 3.6))
    names = list(next(iter(by_seed.values())))
    for i, (seed, t) in enumerate(by_seed.items()):
        ax.plot([t[n] for n in names], np.arange(len(names)) + 0.15 * i - 0.15, "osD^"[i], color=("#0072B2", "#E69F00", "#009E73", "#CC79A7")[i], ms=6, label=f"seed: {seed}")
    ax.axvline(0.05, color="k", ls=":", label="0.05")
    ax.set_xscale("log")
    ax.set_xticks([0.02, 0.05, 0.1, 0.2], ["0.02", "0.05", "0.1", "0.2"])
    ax.minorticks_off()
    ax.set_yticks(range(len(names)), names)
    ax.invert_yaxis()
    ax.set(xlabel="p (log scale), patients against C", title="Group tests nearest to 0.05 by seed of the image registration")
    ax.legend(fontsize=8, loc="center left", bbox_to_anchor=(1, 0.5))
    fig.tight_layout()


def spearman(res, G, people, g, h, col, reading=(0, 0, "a"), d=1, parcel="A1"):
    x = S.log_values(res, G[g], d, parcel, reading)[:, "LR".index(h)]
    c = people.loc[G[g], col].to_numpy(float)
    k = np.isfinite(c) & np.isfinite(x)
    q = stats.spearmanr(x[k], c[k])
    return float(q.statistic), float(q.pvalue), int(k.sum())


def table4(res, G, people, reading=(0, 0, "a"), cols=CLINICAL):
    """Table 4 without its two rows of volumes."""
    return pd.DataFrame([{"group": g, "A1": h, "measure": c, **dict(zip(("rho", "p", "n"), spearman(res, G, people, g, h, c, reading)))}
                         for g in ("FEP", "FEsz") for h in "LR" for c in cols])
