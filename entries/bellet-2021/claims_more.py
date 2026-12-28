"""Claims on the serial position decoder, the participation ratio and the isolated neurons, with the
criteria of claims/bellet-2021.yaml. Same form as claims_mua.py."""
import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from scipy.stats import f as fdist
from scipy.stats import ttest_rel
from sklearn.linear_model import LogisticRegression

import localglobal as lg
from claims_mua import CORR, N, P, R, channel_tests, correct, verdict
from localglobal import LAST, SOA, sign


# ---------------------------------------------------------------- serial position
def _fit_position(X4):
    """X4: trials x channels x 4 items. Multinomial, L2 with C = 1, no intercept (O6)."""
    n = len(X4)
    return LogisticRegression(fit_intercept=False, max_iter=1000).fit(
        np.moveaxis(X4, 2, 1).reshape(n * 4, -1), np.tile(np.arange(4), n)).coef_


def _softmax(s):
    s = s - s.max(-1, keepdims=True)
    e = np.exp(s)
    return e / e.sum(-1, keepdims=True)


def position_decoder(m, seed, n_jobs=4, all_trials=False, long_window=False):
    """Held-out probability of each position (trials x bins x 4) and the coefficients per session and
    fold. Features: mean activity 100 to 400 ms after each onset (Methods); long_window takes 575 ms
    and all_trials adds habituation, as the code does (V4)."""
    rng = np.random.default_rng(seed)
    Y = m.seq_all if all_trials else m.seq
    t = m.mk.trials if all_trials else m.trials
    sess, local = t.sess.to_numpy(), t.local.to_numpy()
    dur = 0.575 if long_window else 0.3
    F = np.stack([Y[:, :, (m.time > k * SOA + 0.1 + 1e-6) & (m.time <= k * SOA + 0.1 + dur + 1e-6)].mean(2) for k in range(4)], 2)
    jobs = []
    for s in range(m.nsess):
        idx = np.flatnonzero(sess == s)
        for te in lg.folds_of(len(idx), rng):
            tr = np.setdiff1d(np.arange(len(idx)), te)
            jobs.append((s, idx[te], idx[tr][local[idx[tr]] == 0]))
    co = Parallel(n_jobs=n_jobs)(delayed(_fit_position)(F[tr]) for _, _, tr in jobs)
    prob = np.empty((len(Y), Y.shape[2], 4), np.float32)
    for (_, te, _), c in zip(jobs, co):
        prob[te] = _softmax(np.einsum("tcb,kc->tbk", Y[te], c))
    return prob, np.array(co).reshape(m.nsess, 10, 4, -1), sess, local, F


def _session_mean(prob, sess, mask, ns):
    return np.array([prob[mask & (sess == s)].mean(0) for s in range(ns)])


def position(ms, seed, dec=None, **kw):
    lines, above, ends, vals = [], [], [], []
    for m in ms:
        prob, _, sess, local, _ = dec[m.name] if dec else position_decoder(m, seed, **kw)
        for l, nm in ((0, "xx"), (1, "xY")):
            a = _session_mean(prob, sess, local == l, m.nsess)
            v = [a[:, (m.time > k * SOA + 0.1 + 1e-6) & (m.time <= k * SOA + 0.4 + 1e-6), k].mean(1) for k in range(4)]
            w = [x.mean() for x in v]
            lines.append(f"  {m.name} {nm} trials: probability of the shown position, items 1 to 4: " +
                         ", ".join(f"{x.mean():.3f} ({x.min():.2f} to {x.max():.2f})" for x in v))
            if l == 0:
                above.append(min(w) > 0.25)
                ends.append((min(w[0], w[3]) > max(w[1], w[2]), min(w[0], w[3]) > 0.25))
                vals += w
    return verdict(all(above) and all(e[0] for e in ends), any(above) or all(e[1] for e in ends)), lines, vals


def reactivation(ms, seed, dec=None, **kw):
    lines, vals, res = [], [], {"a": [], "b": []}
    for m in ms:
        prob, _, sess, local, _ = dec[m.name] if dec else position_decoder(m, seed, **kw)
        for rd, (lo, hi) in {"a": (0, 0.3), "b": (0.1, 0.4)}.items():
            w = (m.time > LAST + lo + 1e-6) & (m.time <= LAST + hi + 1e-6)
            y, x = (_session_mean(prob, sess, local == l, m.nsess)[:, w, 0].mean(1) for l in (1, 0))
            t = ttest_rel(y, x)
            res[rd].append((y - x).mean() > 0)
            vals.append((y - x).mean())
            lines.append(f"  {m.name} ({rd}) {lo * 1000:.0f} to {hi * 1000:.0f} ms: probability of position 1 {y.mean():.3f} on xY, {x.mean():.3f} on xx, "
                         f"difference {(y - x).mean():+.3f}, positive in {(y > x).sum()} of {m.nsess} sessions, t {t.statistic:.2f}, p {t.pvalue:.2g}")
    return verdict(any(all(v) for v in res.values()), any(any(v) for v in res.values())), lines, vals


def aborted_rates(m):
    """Rates of the aborted trials, normalised by the completed trials of their session."""
    if not hasattr(m, "_ab"):
        r, _ = lg.rates_gauss(m.mk.aborted_counts)
        s, sa = m.mk.trials.sess.to_numpy(), m.mk.aborted.sess.to_numpy()
        for k in range(m.nsess):
            q = m.raw[s == k]
            r[sa == k] = (r[sa == k] - q.mean((0, 2), dtype=np.float64)[:, None]) / (q.std((0, 2), dtype=np.float64)[:, None] + 1e-5)
        m._ab = r
    return m._ab


def incomplete(ms, seed, dec=None, **kw):
    """figs3-last-item-incomplete-trials. The two windows of the criterion decide. The thirds of 0 to 900
    ms, the last of which follows the next onset of completed trials, only describe where they differ."""
    lines, vals, hits = [], [], {"a": [], "b": []}
    for m in ms:
        prob, co, sess, local, _ = dec[m.name] if dec else position_decoder(m, seed, **kw)
        ab, tab = aborted_rates(m), m.mk.aborted
        sa, li = tab.sess.to_numpy(), tab.last_item.to_numpy()
        pa = np.empty((len(ab), ab.shape[2], 4), np.float32)
        for k in range(m.nsess):  # mean over the ten fold decoders
            pa[sa == k] = np.mean([_softmax(np.einsum("tcb,kc->tbk", ab[sa == k], c)) for c in co[k]], 0)
        full = _session_mean(prob, sess, local == 0, m.nsess)
        for rd, (lo, hi) in {"a": (0, 0.6), "b": (0.3, 0.9)}.items():
            row, txt = [], []
            for stop in range(3):
                w = (m.time > stop * SOA + lo + 1e-6) & (m.time <= stop * SOA + hi + 1e-6)
                ss = [k for k in range(m.nsess) if ((sa == k) & (li == stop)).any()]
                x = np.array([pa[(sa == k) & (li == stop)][:, w, 3].mean() for k in ss])
                y = full[ss][:, w, 3].mean(1)
                row.append(x.mean() > y.mean())
                vals.append(x.mean() - y.mean())
                txt.append(f"item {stop + 1} (n {(li == stop).sum()}) {x.mean():.3f} against {y.mean():.3f}, higher in {(x > y).sum()} of {len(ss)} sessions")
            hits[rd].append(row)
            lines.append(f"  {m.name} ({rd}) {lo * 1000:.0f} to {hi * 1000:.0f} ms after the last shown onset, probability of position 4, aborted against completed: " + "; ".join(txt))
        for stop in range(3):
            ss = [k for k in range(m.nsess) if ((sa == k) & (li == stop)).any()]
            x = np.mean([pa[(sa == k) & (li == stop)][:, :, 3].mean(0) for k in ss], 0)
            y = full[ss][:, :, 3].mean(0)
            third = [(m.time > stop * SOA + a + 1e-6) & (m.time <= stop * SOA + a + 0.3 + 1e-6) for a in (0, 0.3, 0.6)]
            lines.append(f"    {m.name}, stop after item {stop + 1}, by thirds: " + ", ".join(f"{a} to {a + 300} ms {x[w].mean():.3f} against {y[w].mean():.3f}" for a, w in zip((0, 300, 600), third)))
    full = any(all(all(r) for r in v) for v in hits.values())
    part = any(any(all(r) for r in v) or all(any(r) for r in v) for v in hits.values())
    return verdict(full, part), lines, vals


# ---------------------------------------------------------------- participation ratio
PR_PAPER = {"A11": [73, 72, 72, 74, 74, 72, 74, 72], "H07": [74, 73, 69, 69, 70, 70, 67, 66]}
SUBSPACES = ["stimulus", "context", "local", "global", "item 1", "item 2", "item 3", "item 4"]


def _pr_b(M):
    v = M.var(0, ddof=1)
    return 100 * v.sum() ** 2 / (v ** 2).sum() / M.shape[1]


def _pr_a_data(m, s, F):
    """The arrays one session's permutations need, so that a worker process gets no more."""
    i = m.sess == s
    return m.first[i], m.block[i], m.local[i], m.glob[i], m.final[i], m.types[i], m.first3[i], m.last[i], F[i]


def _pr_a_session(first, block, local, glob, final, types, first3, last, F, bl, bg, seed):
    """Coefficients of all subspaces on one balanced sample of the test trials of a session, and on
    100 permutations of its trials. Channels x 8, permutations x channels x 8."""
    rng = np.random.default_rng(seed)
    i = lg.balance(types, np.arange(len(types)), rng)
    xx = i[local[i] == 0]
    n = len(xx)
    items = np.moveaxis(F[xx], 2, 1).reshape(4 * n, -1)

    def ols(X, Y):
        return (np.linalg.pinv(np.column_stack((X, np.ones(len(X))))) @ Y)[:-1]

    def coefs(p, q):
        pre = ols(np.column_stack((sign(first[p]), sign(block[p]))), first3[i])
        X = np.column_stack((sign(local[p]), sign(glob[p]), sign(final[p])))
        loc, glo = ols(X, last[i, :, bl])[0], ols(X, last[i, :, bg])[1]
        it = LogisticRegression(fit_intercept=False, max_iter=1000).fit(items, q).coef_
        return np.vstack((pre, loc, glo, it)).T

    y = np.tile(np.arange(4), n)
    return coefs(i, y), np.array([coefs(rng.permutation(i), rng.permutation(y)) for _ in range(100)])


def participation(ms, seed, dec, dec_code, reading_a=True, n_jobs=4):
    """participation-ratio, readings (a) and (b) of O3. (a) takes the item features of the Methods (300
    ms, test trials; dec). (b) is the code's measure, and takes the item coefficients the code takes,
    those of its own decoder (575 ms, all completed trials; dec_code). Responsive channels are those of
    tables3-s4-context-channels, on test trials, for both."""
    fits = {}
    for m in ms:
        rng = np.random.default_rng(seed)
        pre, post = m.axes_before(rng), m.axes_after(rng)
        c = [m.curve(m.held_out(post, v, m.last, False), y, rng) for v, y in ((0, m.local), (1, m.glob))]
        w = m.t_last > 1e-6
        bins = [[int(np.argmax(np.where(w, x.sessions[s], 0))) for x in c] for s in range(m.nsess)]
        pv = None
        if reading_a:
            res = Parallel(n_jobs=n_jobs)(delayed(_pr_a_session)(*_pr_a_data(m, s, dec[m.name][4]), *bins[s], seed + 1 + s) for s in range(m.nsess))
            pv = [(np.abs(q) > np.abs(t)).mean(0) for t, q in res]
        fits[m.name] = pre, post, bins, pv
    lines, outs, vals = [], [], {}
    for how in CORR:  # responsive sites under each reading of O1, test trials
        B, A = {}, {}
        for m in ms:
            resp = channel_tests(m, how, "test")["resp"]
            pre, post, bins, pv = fits[m.name]
            co, b, codeglob = dec_code[m.name][1], [], []
            for s in range(m.nsess):
                k = resp[s]
                M = [pre[s][0][:, 1], pre[s][0][:, 0], post[s][0][:, 0, :, bins[s][0]], post[s][0][:, 1, :, bins[s][1]]] + [co[s][:, j] for j in range(4)]
                b.append([_pr_b(x[:, k]) for x in M])
                codeglob.append(_pr_b(post[s][0][:, 1, :, bins[s][0]][:, k]))
            B[m.name] = np.mean(b, 0)
            lines.append(f"  (b) {how}, {m.name}: " + ", ".join(f"{n} {x:.0f} [{e}]" for n, x, e in zip(SUBSPACES, B[m.name], PR_PAPER[m.name])) +
                         f"; global at the local peak bin, as the code: {np.mean(codeglob):.0f}")
            if reading_a:
                A[m.name] = np.mean([100 * (correct(p[k].ravel(), how).reshape(-1, 8) < 0.05).mean(0) for p, k in zip(pv, resp)], 0)
                lines.append(f"  (a) {how}, {m.name}: " + ", ".join(f"{n} {x:.0f} [{e}]" for n, x, e in zip(SUBSPACES, A[m.name], PR_PAPER[m.name])))
        for rd, V in (("a", A), ("b", B)):
            if V:
                got = np.concatenate([V["A11"], V["H07"]])
                exp = np.array(PR_PAPER["A11"] + PR_PAPER["H07"])
                k = int((np.abs(got - exp) <= 0.1 * exp).sum())
                outs.append(verdict(k == 16, k >= 8))
                lines.append(f"    ({rd}) {how}: {k} of 16 within 10%")
                vals[rd, how] = got
    return (R if R in outs else P if P in outs else N), lines, vals


def participation_code(ms, seed, bal=8, code_bins=False):
    """Measure (b) with the code's inputs. Figure 3_supplement.ipynb loads the coefficients of the code's
    own item decoder (V4: all completed trials, 575 ms) and takes the responsive channels from all
    completed trials. Every combination of these two with those of participation is given. bal=4 (V2)
    and code_bins (its responsiveness windows) complete the code's choices. The regression coefficients
    are drawn as in participation."""
    exp, fits, lines, outs, vals = np.array(PR_PAPER["A11"] + PR_PAPER["H07"]), {}, [], {}, {}
    for m in ms:
        rng = np.random.default_rng(seed)
        pre, post = m.axes_before(rng, bal), m.axes_after(rng, bal)
        w = m.t_last > 1e-6
        bins = []
        for v, y in ((0, m.local), (1, m.glob)):
            pr = m.held_out(post, v, m.last, False)
            bins.append([int(np.argmax(np.where(w, lg.auroc(y[m.sess == s], pr[m.sess == s]), 0))) for s in range(m.nsess)])
        items = {"300 ms, test trials": position_decoder(m, seed)[1], "575 ms, all trials (V4)": position_decoder(m, seed, all_trials=True, long_window=True)[1]}
        fits[m.name] = pre, post, bins, items
    for dec in ("300 ms, test trials", "575 ms, all trials (V4)"):
        for tr in ("test", "all"):
            for how in CORR:
                got = []
                for m in ms:
                    pre, post, bins, items = fits[m.name]
                    resp = channel_tests(m, how, tr, code_bins=code_bins)["resp"]
                    got.append(np.mean([[_pr_b(x[:, resp[s]]) for x in [pre[s][0][:, 1], pre[s][0][:, 0], post[s][0][:, 0, :, bins[0][s]], post[s][0][:, 1, :, bins[1][s]]]
                                         + [items[dec][s][:, j] for j in range(4)]] for s in range(m.nsess)], 0))
                got = np.concatenate(got)
                hit = np.abs(got - exp) <= 0.1 * exp
                outs[dec, tr, how] = verdict(hit.all(), hit.sum() >= 8)
                vals[dec, tr, how] = got
                lines.append(f"  item decoder {dec}; responsive on {tr} trials, {how}: {hit.sum()} of 16 within 10%; monkey A " + " ".join(f"{x:.0f}" for x in got[:8]) + ", monkey H " + " ".join(f"{x:.0f}" for x in got[8:])
                             + "; outside: " + (", ".join(f"{'AH'[i // 8]} {SUBSPACES[i % 8]}" for i in np.flatnonzero(~hit)) or "none"))
    return outs, lines, vals


# ---------------------------------------------------------------- isolated neurons
EFFECTS = ["stimulus", "local", "global", "local x global", "stimulus x local", "stimulus x global"]


def load_units(name="A11"):
    """Mean rates of the isolated neurons of every completed trial, per session."""
    d = lg.read_table(f"{name}_stims_spikes_dataframe_SU_classical.pkl")
    t, _ = lg.trial_table(d.drop(columns=["PFC_SU", "Channel"]))
    out = []
    for s, g in t.groupby("sess"):
        def rate(rows, lo, hi):
            x = [[np.frombuffer(u) if isinstance(u, bytes) else np.asarray(u, float).ravel() for u in d.PFC_SU.iloc[r]] for r in rows]
            return np.array([[((u >= lo) & (u < hi)).sum() / (hi - lo) for u in r] for r in x])
        w = lg.CODE_WINDOWS
        out.append(dict(date=g.date.iloc[0], trials=g.reset_index(drop=True), pre=rate(g.r0, -0.3, 0), post=rate(g.r3, 0, 0.3),
                        resp=rate(g.r3, 0, 1.0), channels=list(d.Channel.iloc[g.r3.iloc[0]]), code_pre=rate(g.r0, *w[0]),
                        code_post=rate(g.r3, w[1][0] - LAST, w[1][1] - LAST), code_resp=rate(g.r3, w[2][0] - LAST, w[2][1] - LAST)))
    return out


def anova2(Y, st, lo, gl):
    """Type II ANOVA of each column of Y with the three pairwise interactions: p values, neurons x 6
    in the order of EFFECTS. An effect is adjusted for every term that does not contain it."""
    v = [sign(st), sign(lo), sign(gl)]
    T = dict(s=v[0], l=v[1], g=v[2], lg=v[1] * v[2], sl=v[0] * v[1], sg=v[0] * v[2])

    def rss(names):
        X = np.column_stack([np.ones(len(Y))] + [T[k] for k in names])
        return ((Y - X @ (np.linalg.pinv(X) @ Y)) ** 2).sum(0)

    full = rss(["s", "l", "g", "lg", "sl", "sg"])
    df = len(Y) - 7
    pairs = [(["l", "g", "lg"], "s"), (["s", "g", "sg"], "l"), (["s", "l", "sl"], "g"),
             (["s", "l", "g", "sl", "sg"], "lg"), (["s", "l", "g", "lg", "sg"], "sl"), (["s", "l", "g", "lg", "sl"], "sg")]
    F = np.array([(rss(a) - rss(a + [b])) / (full / df) for a, b in pairs]).T
    return fdist.sf(F, 1, df)


def with_code_bins(units):
    """The neurons with rates in the windows that the code's bin indices come to (variant)."""
    return [dict(u, pre=u["code_pre"], post=u["code_post"], resp=u["code_resp"]) for u in units]


def responsive_neurons(units):
    """Corrected p of the responsiveness test of every neuron, in the criterion's windows and the code's."""
    lines = []
    for how in CORR:
        for nm, us in (("windows of the criterion", units), ("windows of the code", with_code_bins(units))):
            p = [correct(ttest_rel(u["pre"], u["post"], axis=0).pvalue, how) for u in us]
            lines.append(f"  {how}, {nm}: {[int((x < 0.05).sum()) for x in p]} responsive, {sum(int((x < 0.05).sum()) for x in p)} in all")
            if how == "Holm-Sidak":
                lines += [f"    {u['date']}: " + ", ".join(f"ch {c} {x:.2g}{'' if x < 0.05 else ' (no)'}" for c, x in zip(u["channels"], q)) for u, q in zip(us, p)]
    return lines


def selectivity(units, seed, k=100):
    """P values per reading of O1, with subsampling (Methods) and on all test trials (the values the
    code's Figure 2D is drawn from), and the shares per session."""
    out = {}
    for how in CORR:
        rng = np.random.default_rng(seed)
        keep, Y, D = [], [], []
        for u in units:
            i = correct(ttest_rel(u["pre"], u["post"], axis=0).pvalue, how) < 0.05
            t = u["trials"]
            q = t.test.to_numpy()
            keep.append(i)
            Y.append(u["resp"][q][:, i])
            D.append([t[c].to_numpy()[q] for c in ("StimID", "local", "glob")])
        ps = np.zeros((sum(map(sum, keep)), 6))
        for _ in range(k):
            pv = []
            for y, d in zip(Y, D):
                dev, std = np.flatnonzero(d[2] == 1), np.flatnonzero(d[2] == 0)
                i = np.r_[dev, rng.permutation(std)[:len(dev)]]
                pv.append(anova2(y[i], *[x[i] for x in d]))
            pv = np.vstack(pv)
            ps += correct(np.nan_to_num(pv, nan=1.0).ravel(), how).reshape(pv.shape) / k
        al = np.vstack([anova2(y, *d) for y, d in zip(Y, D)])
        al = correct(np.nan_to_num(al, nan=1.0).ravel(), how).reshape(al.shape)
        who = np.repeat(np.arange(len(units)), [i.sum() for i in keep])
        for nm, q in (("subsampled", ps), ("all test trials", al)):
            g = q < 0.01
            inter, nmain = g[:, 3:].any(1), g[:, :3].sum(1)
            share = lambda x: 100 * np.mean([x[who == s].mean() for s in np.unique(who)])
            out[how, nm] = dict(n=[int(i.sum()) for i in keep],
                                types=[share(inter), share(~inter & (nmain > 1)), share(~inter & (nmain == 1)), share(~inter & (nmain == 0))],
                                parts=[share(g[:, 4]), share(g[:, 3]), share(g[:, 5])] + [share(~inter & (nmain == 1) & g[:, j]) for j in range(3)])
    return out


def types(units, seed):
    exp, tol = np.array([28, 4, 33, 35]), np.array([2.8, 1.5, 3.3, 3.5])
    lines, outs, v = [], [], {}
    for (how, nm), r in selectivity(units, seed).items():
        k = int((np.abs(np.array(r["types"]) - exp) <= tol).sum())
        lines.append(f"  {how}, {nm}: {sum(r['n'])} neurons ({r['n']} per session); non-linear mixed {r['types'][0]:.1f}, linear mixed {r['types'][1]:.1f}, "
                     f"classical {r['types'][2]:.1f}, not selective {r['types'][3]:.1f}%; {k} of 4 within tolerance" + ("" if nm == "subsampled" else " (variant)"))
        if nm == "subsampled":
            outs.append(verdict(k == 4, k >= 2))
        v[how, nm] = r["types"]
    return (R if R in outs else P if P in outs else N), lines, v


def variables(units, seed):
    exp, tol = np.array([27, 8, 3, 13, 19, 2]), np.array([2.7, 1.5, 1.5, 1.5, 1.9, 1.5])
    names = ["stimulus x local", "local x global", "stimulus x global", "stimulus alone", "local alone", "global alone"]
    lines, outs, v = [], [], {}
    for (how, nm), r in selectivity(units, seed).items():
        x = np.array(r["parts"])
        a, b = x[0] > max(x[1], x[2]), min(x[3], x[4]) > x[5]
        out = [n for n, g, e, t in zip(names, x, exp, tol) if abs(g - e) > t]
        lines.append(f"  {how}, {nm}: " + ", ".join(f"{n} {g:.1f} [{e}]" for n, g, e in zip(names, x, exp)) +
                     f"%; interactions ordered: {a}; classical ordered: {b}; outside tolerance: {', '.join(out) or 'none'}" + ("" if nm == "subsampled" else " (variant)"))
        if nm == "subsampled":
            outs.append(verdict(a and b, a or b))
        v[how, nm] = r["parts"]
    return (R if R in outs else P if P in outs else N), lines, v
