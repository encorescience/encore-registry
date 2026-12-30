"""Tables that several of the 001950 claims share: per-neuron measures, outcome windows, tuning.

Code file and cell names refer to aind-beh-ephys-analysis at 971c1ca (code/beh_ephys_analysis).
"""
from concurrent.futures import ProcessPoolExecutor

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

import lcne

XYZ = ["ML", "AP", "DV"]
# centres of the 1.5 s outcome windows, s after the outcome (auc_windows.json)
CODE_WINDOWS = {False: [(c - .75, c + .75) for c in (0.736, 1.782)],
                True: [(c - .75, c + .75) for c in (1.274, 0.996)]}
BLUE, ORANGE, AQUA, INK, GREY = "#257de0", "#f47230", "#00b894", "#191919", "#c2c2c2"


def style():
    plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": GREY,
                         "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666",
                         "axes.titlesize": 10, "axes.titlecolor": INK, "font.size": 9, "lines.linewidth": 2,
                         "legend.frameon": False, "figure.dpi": 80, "axes.titlelocation": "left"})


def measures(S, U):
    """Go-cue, engagement and switch measures of every optotagged unit, and its outcome auROC peak."""
    rows = []
    for u in U.itertuples():
        s = S[u.si]
        if "T" not in s or s["T"].hit.sum() < 20:
            rows.append({})
            continue
        spk, d = s["units"].spikes[u.ui], s["T"]
        h = d[d.hit]
        r = lcne.go_measures(spk, d) | lcne.choice_measures(spk, d, u.side)
        # Methods: sliding 1 s window from the response to 2 s after it
        g, cen = h.rew.to_numpy(), np.arange(.5, 1.5 + 1e-6, .05)
        a = np.array([lcne.auroc(np.searchsorted(spk, h.t_choice + c + .5) - np.searchsorted(spk, h.t_choice + c - .5), g)
                      for c in cen])
        k = np.nanargmax(np.abs(a - .5))
        rows.append(r | {"auc_t": cen[k], "auc": a[k]})
    return pd.concat([U, pd.DataFrame(rows, index=U.index)], axis=1)


def outcome_table(S, V, windows):
    """Outcome regression in the better of two windows; `windows(tetrode)` counts from the outcome,
    or from the choice when it returns (list, "choice")."""
    rows = []
    for u in V.itertuples():
        s = S[u.si]
        w = windows(u.tt)
        h = s["T"][s["T"].hit]
        if isinstance(w, tuple):
            w, h = w[0], h.assign(t_out=h.t_choice)
        rows.append(lcne.best_window(s["units"].spikes[u.ui], h, u.side, w) if len(h) >= 20 else {})
    return pd.DataFrame(rows, index=V.index)


def outcome_tables(S, V):
    """Three settings of the windows. The Methods place them by the modes of the auROC peak times and
    give no width, so 1 s (the auROC window) and 1.5 s (the code's) are both run."""
    up, down = lcne.kde_mode(V.auc_t[V.auc > .5]), lcne.kde_mode(V.auc_t[V.auc < .5])
    out = {}
    for w in (1.0, 1.5):
        win = [(m - w / 2, m + w / 2) for m in (up, down)]
        F = outcome_table(S, V, lambda tt, win=win: (win, "choice"))
        F.attrs["ref"] = "choice"
        out[f"Methods, {w} s"] = F
    out["code, 1.5 s"] = outcome_table(S, V, CODE_WINDOWS.get)
    return out, (up, down)


def angles(F):
    return np.arctan2(F.b_q, F.b_out).to_numpy()


def choice_change(S, ok, designs, b, kind):
    """Logit of repeating the choice on the next trial (choice regression) minus the logit of the choice
    made, from the Q-model ("Q", Methods) or from the regression too ("GLM", the code); session-centred."""
    for i in ok:
        X, y, ix = designs[i]
        lo, sg, d = X @ b, 2 * y - 1, S[i]["T"]
        rep = np.r_[lo[1:] * sg[:-1], np.nan]
        q = d.pch.loc[ix].to_numpy()
        v = rep - (np.log(q / (1 - q)) if kind == "Q" else lo * sg)
        d["change_" + kind] = np.nan
        d.loc[ix, "change_" + kind] = v - np.nanmean(v)


def tuning(S, V, F):
    """Rates in the kept outcome window in six RPE bins, and choice change in eight rate bins."""
    rows = []
    for u, lo, hi in zip(V.itertuples(), F.lo, F.hi):
        s = S[u.si]
        d = s["T"]
        h = d[d.cut & d.hit]
        t = h.t_out if F.attrs.get("ref") != "choice" else h.t_choice
        r, pe = lcne.rate(s["units"].spikes[u.ui], t, lo, hi), h.pe.to_numpy()
        e = np.r_[np.linspace(pe.min(), 0, 4), np.linspace(0, pe.max(), 4)[1:]]
        k = np.clip(np.searchsorted(e, pe, side="right") - 1, 0, 5)
        m = np.array([r[k == j].mean() if (k == j).any() else np.nan for j in range(6)])
        m = (m - np.nanmean(m)) / np.nanstd(m)
        o = {f"g{j}": m[j] for j in range(6)}
        o["slope_unrewarded"] = stats.spearmanr(pe[pe < 0], r[pe < 0])[0]
        for kind in ("Q", "GLM"):
            c = h["change_" + kind].to_numpy()
            ok = np.isfinite(c)
            cz, x = lcne.z(c[ok]), r[ok]
            o["slope_" + kind] = np.polyfit(lcne.z(x), cz, 1)[0]
            q = np.unique(np.quantile(x, np.linspace(0, 1, 9)))
            kk = np.clip(np.searchsorted(q, x, side="right") - 1, 0, len(q) - 2)
            for j in range(len(q) - 1):
                o[f"{kind}{j}"] = cz[kk == j].mean() if (kk == j).any() else np.nan
        rows.append(o)
    return pd.DataFrame(rows, index=V.index)


def _pairs(job):
    spikes, go, keys = job
    lags, out = np.arange(-40, 41), []
    for a in range(len(spikes)):
        for b in range(a + 1, len(spikes)):
            # the task itself, which leaves out the tagging blocks before and after it
            lo = max(spikes[a][0], spikes[b][0], go[0] - 10)
            hi = min(spikes[a][-1], spikes[b][-1], go[-1] + 10)
            if hi - lo >= 1000:
                c = [lcne.spont_counts(x, lo, hi, go) for x in (spikes[a], spikes[b])]
                out.append((keys[a], keys[b], lcne.binned_corr(*c, lags)))
    return out


def cross_correlograms(S, Q, workers=4):
    """Correlograms of simultaneously recorded units, 50 ms bins, 2 s, without go cue to 2 s after."""
    jobs = [([S[i]["units"].spikes[k] for k in g.ui], S[i]["T"].go.to_numpy(), list(g.index))
            for i, g in Q.groupby("si") if len(g) > 1]
    with ProcessPoolExecutor(workers) as ex:
        out = [r for o in ex.map(_pairs, jobs) for r in o]
    return [r for r in out if np.isfinite(r[2]).all()]


def pair_pc1(R):
    C = np.array([r[2] for r in R])
    Z = (C - C.mean(0)) / C.std(0)
    sc, vt, ev = lcne.pca(np.r_[Z, Z[:, ::-1]])
    return sc[:len(Z), 0], C, ev[0]


def pearson(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    ok = np.isfinite(a) & np.isfinite(b)
    r = stats.pearsonr(a[ok], b[ok])
    return r[0], r[1], int(ok.sum())


def by_mouse(V, cols, how="mean"):
    g = V.groupby("mouse")[cols]
    return g.agg(how).round(2).assign(units=V.groupby("mouse").size())


def headline(S, V, F, axes):
    """The numbers of the main spiking claims for one set of units (used for the unit variants)."""
    d = V[V.T_hit.notna()]
    o = {"units": len(V), "mice": V.mouse.nunique(), "with CCF": int(V.ML.notna().sum()),
         "go-cue p<.05": (V.p_go < .05).mean(), "4h r": pearson(V.r_tonic, V.norm_resp)[0],
         "12f r": pearson(V.r_tonic, V.resp_diff)[0], "5b % of all": 100 * (d.p_hit < .05).sum() / len(V),
         "5b % of defined": 100 * (d.p_hit < .05).mean()}
    for name, y in (("5c ignore", V.T_hit), ("5g switch (a)", V.T_sw_a), ("5g switch (b)", V.T_sw_b), ("6a outcome", F.T_out)):
        r = lcne.spatial(V[XYZ], y, n_perm=2000)
        o |= {name + " R2": r["r2"], name + " p": r["p_lin"], name + " DV slope": r["coef"][2]}
        for k, a in axes.items():
            o[f"{name} r {k}"] = lcne.axis_r(V[XYZ], y, a)[0]
    th, c = angles(F), V.ctx.to_numpy()
    f = np.isfinite(th)
    o |= {"6 % outcome": 100 * (F.p_out < .05).mean(), "6f z": lcne.rayleigh(th[f])[0],
          "6f ctx p": lcne.mww_perm(th[c & f], th[~c & f], 2000)[1] if (c & f).sum() > 2 else np.nan}
    return o
