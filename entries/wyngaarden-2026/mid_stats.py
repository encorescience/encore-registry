"""Group statistics of Wyngaarden et al. (2026). Letters refer to the shared methods of claims/wyngaarden-2026.yaml.

- rm_anova, tukey: one-way repeated-measures ANOVA and all pairs with Tukey's HSD on the pooled error (A).
- decile_score: the reward sensitivity score of composite_scores.m (Q); MATLAB's prctile is numpy's "hazen".
- contrast: contrast of first-level estimates, two runs combined with fixed effects (F), as z.
- term, slopes: least squares models, and simple slopes at 100 moderator values with normal p (J).
- main_reading, imaging_claims: the table of the main reading and the outcome of each imaging claim on it, so that the same
  code judges every registration seed.
"""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf
from scipy import special, stats

CONDITIONS = ["LG", "SG", "N", "SL", "LL"]
COLUMN = {"LG": 0, "SG": 1, "LL": 2, "SL": 3, "HIT": 4, "MISS": 5, "N": 6}  # order of the task regressors


def weights(**w):
    v = np.zeros(7)
    for k, x in w.items():
        v[COLUMN[k]] = x
    return v


def t_to_z(t, dof):
    return -np.sign(t) * special.ndtri(special.stdtr(dof, -np.abs(t)))


def contrast(fits, w):
    """Estimate and z per voxel of contrast w; `fits` has one (betas, covariances, dof) per run."""
    c = np.stack([B @ w for B, _, _ in fits])
    v = np.stack([np.einsum("i,vij,j->v", w, C, w) for _, C, _ in fits])
    var = 1 / (1 / v).sum(0)
    cope = (c / v).sum(0) * var
    return cope, t_to_z(cope / np.sqrt(var), sum(d for *_, d in fits))


def rm_anova(Y):
    Y = np.asarray(Y, float)
    n, k = Y.shape
    resid = Y - Y.mean(0) - Y.mean(1, keepdims=True) + Y.mean()
    d1, d2 = k - 1, (k - 1) * (n - 1)
    mse = (resid ** 2).sum() / d2
    F = n * ((Y.mean(0) - Y.mean()) ** 2).sum() / d1 / mse
    return dict(F=F, df1=d1, df2=d2, p=stats.f.sf(F, d1, d2), mse=mse)


def tukey(Y, names=CONDITIONS):
    Y = np.asarray(Y, float)
    n, k = Y.shape
    a = rm_anova(Y)
    se = np.sqrt(2 * a["mse"] / n)
    half = stats.studentized_range.ppf(0.95, k, a["df2"]) / np.sqrt(2) * se
    rows = []
    for i in range(k):
        for j in range(i + 1, k):
            d = Y[:, i].mean() - Y[:, j].mean()
            p = stats.studentized_range.sf(abs(d / se) * np.sqrt(2), k, a["df2"])
            rows.append((f"{names[i]}-{names[j]}", d, d / se, p, d - half, d + half))
    return pd.DataFrame(rows, columns=["pair", "diff", "t", "p_tukey", "ci_low", "ci_high"]).set_index("pair")


def decile_score(bas, sr):
    z = lambda v: (v - v.mean()) / v.std()
    x = (z(bas) + z(sr)).sort_index()
    cuts = np.percentile(x, np.arange(10, 100, 10), method="hazen")
    d = 1 + np.searchsorted(cuts, x.values, side="right")
    return pd.Series(d - d.mean(), x.index)


def term(formula, df, name):
    r = smf.ols(formula, df).fit()
    return dict(b=r.params[name], se=r.bse[name], t=r.tvalues[name], p=r.pvalues[name]), r


def slopes(r, x, m, values):
    """Simple slope of x over the moderator m (Johnson-Neyman), 100 points over its observed range."""
    g = np.linspace(values.min(), values.max(), 100)
    V, k = r.cov_params(), f"{x}:{m}"
    s = r.params[x] + g * r.params[k]
    se = np.sqrt(V.loc[x, x] + g ** 2 * V.loc[k, k] + 2 * g * V.loc[x, k])
    return pd.DataFrame({"moderator": g, "slope": s, "se": se, "p": 2 * stats.norm.sf(np.abs(s / se))})


WEIGHTS = {c: weights(**{c: 1}) for c in CONDITIONS} | {
    "P1": weights(LG=2, LL=2, SG=-1, SL=-1, N=-2), "P2": weights(LG=3, LL=3, SG=-2, SL=-2, N=-2),
    "TPL": weights(LG=1, LL=1, SG=0.5, SL=0.5, N=-3), "LG_SG": weights(LG=1, SG=-1), "LL_SL": weights(LL=1, SL=-1)}


def aberrant_model(d, tsnr, fd, teps="TEPSc", covariates=" + teps + tsnr + fd"):
    """H2.ipynb, cell 12: LG minus SG estimate on RS, squared RS, the mean of the two TEPS scores, tSNR and FD. The squared RS term."""
    k = d[["LG_SG", "RS"]].copy()
    k["RS2"] = (k.RS - k.RS.mean()) ** 2; k["RS2"] -= k.RS2.mean()
    k["teps"] = (d.TEPSa + d[teps]) / 2
    k["tsnr"], k["fd"] = d[tsnr] - d[tsnr].mean(), d[fd] - d[fd].mean()
    return term("LG_SG ~ RS + RS2" + covariates, k, "RS2")[0]


def main_reading(results, shared, rt, traits, code, qc):
    """One row per participant in the main reading (S2, F2, mask lab): activation (a) and connectivity (c) z, the LG minus SG
    estimate, motivation measures, scores, and the MRIQC covariates as mean over runs and of the first run."""
    m, rows = shared["masks"]["lab"], {}
    for s in sorted(code["group"].Sub):
        use = sorted(results[s]["runs"]) if s in code["two_runs"] else [1]
        row = {}
        for prefix, model in (("a", "act"), ("c", "ppi")):
            fits = [results[s]["runs"][r]["fits"][model] for r in use]
            row |= {prefix + k: contrast(fits, w)[1][m].mean() for k, w in WEIGHTS.items()}
        row["LG_SG"] = contrast([results[s]["runs"][r]["fits"]["act"] for r in use], WEIGHTS["LG_SG"])[0][m].mean()
        for name in ("tsnr", "fd_mean"):
            v = [qc.loc[(s, r), name] for r in use]
            row[name + "_mean"], row[name + "_first"] = np.mean(v), v[0]
        rows[s] = row
    d = pd.DataFrame(rows).T.astype(float)
    for p in "ac":
        d[p + "LGN"], d[p + "LLN"] = d[p + "LG"] - d[p + "N"], d[p + "LL"] - d[p + "N"]
    return d.join(rt[["HS", "LGN", "LLN"]]).join(traits)


def imaging_claims(d):
    """{claim: (outcome, numbers)} of the imaging claims on the table of main_reading, by the criteria of the claims file."""
    share = lambda ok: "reproduced" if all(ok) else "partially_reproduced" if any(ok) else "not_reproduced"
    null = lambda ok: "reproduced" if all(ok) else "not_reproduced"
    agree = lambda v: v[0] if len(set(v)) == 1 else "the readings differ"
    out, Y = {}, d[["a" + c for c in CONDITIONS]]
    a, tk = rm_anova(Y), tukey(Y)
    sig = lambda pair, sign: np.sign(tk["diff"][pair]) == sign and tk.p_tukey[pair] < 0.05
    ps = lambda pairs: {"p " + k: tk.p_tukey[k] for k in pairs}
    out["fig3-vs-condition-effect"] = null([a["p"] < 0.05]), dict(F=a["F"])
    out["fig3-vs-large-gain-highest"] = share([sig(k, 1) for k in ("LG-N", "LG-SL", "LG-LL")]), ps(("LG-N", "LG-SL", "LG-LL"))
    out["fig3-vs-neutral-lowest"] = share([sig("SG-N", 1), sig("N-SL", -1), sig("N-LL", -1)]), ps(("SG-N", "N-SL", "N-LL"))
    similar = ("SG-SL", "SG-LL", "SL-LL")
    out["fig3-vs-other-incentives-similar"] = null([tk.p_tukey[k] >= 0.05 for k in similar]), ps(similar)
    v = {k: term(f"a{k} ~ RS * TEPSa", d, "RS:TEPSa")[0] for k in ("P1", "LGN", "LLN")}
    out["vs-activation-no-rs-by-tepsa"] = null([m["p"] >= 0.0167 for m in v.values()]), {"t " + k: m["t"] for k, m in v.items()}
    v = {k: aberrant_model(d, f"tsnr_{k}", f"fd_mean_{k}") for k in ("mean", "first")}
    out["vs-activation-aberrant-rs"] = agree([null([m["t"] < 0 and m["p"] < 0.05]) for m in v.values()]), {"p " + k: m["p"] for k, m in v.items()}

    designs = {"P1": ("cP1", "HS", -1), "P2": ("cP2", "HS", -1), "LGN": ("cLGN", "LGN", -1), "LLN": ("cLLN", "LLN", 1)}
    plain, held, ends = {}, {}, {}
    for k, (y, x, _) in designs.items():
        plain[k] = term(f"{y} ~ RS * {x}", d, f"RS:{x}")[0]
        held[k], r = term(f"{y} ~ TEPSa + RS * {x}", d, f"RS:{x}")
        ends[k] = slopes(r, "RS", x, d[x])
    grade = lambda k: "not_reproduced" if np.sign(plain[k]["t"]) != designs[k][2] or plain[k]["p"] >= 0.05 else "reproduced" if plain[k]["p"] < 0.0167 else "partially_reproduced"

    def slope_grade(k):
        low, high = ends[k].iloc[0], ends[k].iloc[-1]
        if k == "LLN":
            return "not_reproduced" if low.slope > 0 or low.p >= 0.05 else "reproduced" if high.p >= 0.05 else "partially_reproduced"
        ok = [low.slope > 0 and low.p < 0.05, high.slope < 0 and high.p < 0.05]
        return share(ok + [(ends[k].p >= 0.05).any()]) if any(ok) else "not_reproduced"
    for claim, ks in (("fig4-dmn-vs-hsls", ("P1", "P2")), ("suppfig1-dmn-vs-lgn", ("LGN",)), ("suppfig2-dmn-vs-lln", ("LLN",))):
        out[claim + "-interaction"] = agree([grade(k) for k in ks]), {"t " + k: plain[k]["t"] for k in ks}
        out[claim + "-slopes"] = agree([slope_grade(k) for k in ks]), {f"p {e} {k}": ends[k].p.iloc[i] for k in ks for e, i in (("low", 0), ("high", -1))}
    out["dmn-vs-interactions-hold-with-tepsa"] = share([np.sign(held[k]["t"]) == designs[k][2] and held[k]["p"] < 0.0167 for k in ("P1", "LGN", "LLN")]), {"p " + k: held[k]["p"] for k in ("P1", "LGN", "LLN")}
    six = {f"p RSxTEPSa {k}": term(f"{designs[k][0]} ~ RS * TEPSa", d, "RS:TEPSa")[0]["p"] for k in ("P1", "LGN", "LLN")}
    six |= {f"p TEPSaxRT {k}": term(f"{designs[k][0]} ~ TEPSa * {designs[k][1]}", d, f"TEPSa:{designs[k][1]}")[0]["p"] for k in ("P1", "LGN", "LLN")}
    out["dmn-vs-no-tepsa-interactions"] = null([p >= 0.0167 for p in six.values()]), six
    return out


def show_claims(d):
    for claim, (outcome, numbers) in imaging_claims(d).items():
        print(f"{claim:36s} {outcome:21s} " + ", ".join(f"{k} {v:.4f}" for k, v in numbers.items()))
