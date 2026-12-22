"""One function per claim on the multi-unit data. Each takes the two prepared monkeys and a seed and
returns (outcome, lines to print, measured values). The criteria are those of claims/bellet-2021.yaml;
the outcome is computed by its rule, so that it can be computed again under other seeds."""
import numpy as np
from scipy import stats
from scipy.stats import linregress, ttest_ind, ttest_rel
from sklearn.linear_model import LogisticRegression
from statsmodels.stats.multitest import multipletests

import localglobal as lg
from localglobal import LAST, SOA, Curve, auroc, fmt, sign

R, P, N = "reproduced", "partially_reproduced", "not_reproduced"
CORR = {"BH": "fdr_bh", "Holm-Sidak": "hs"}  # O1: the Methods cite the first, the code runs the second


def correct(p, how):
    return multipletests(p, method=CORR[how])[1]


def verdict(full, part):
    return R if full else P if part else N


def show(name, c, lo=-9, hi=9):
    a, t = c.peak(max(lo, 0), hi)
    s = c.sessions[:, np.argmin(abs(c.time - t))]
    return (f"  {name}: significant above 0.5 {fmt(c.spans(lo, hi))} s; peak {a:.3f} at {t:.3f} s "
            f"(sessions {s.min():.2f} to {s.max():.2f})")


# ---------------------------------------------------------------- single channels
def channel_tests(m, how, trials, end=LAST, code_bins=False):
    """tables3-s4: responsive channels, then the context test. trials: 'test', which decides (O2 as
    amended 2026-12-22), or 'all', habituation included, a variant. code_bins takes the responsiveness
    windows that the bin indices of the code (Figure 3_supplement.ipynb) come to: -0.3 to -0.025 s, and
    1.75 to 2.025 s, which starts 50 ms before the last onset."""
    t = m.mk.trials
    keep = m.k if trials == "test" else np.ones(len(t), bool)
    w = lg.CODE_WINDOWS[:2] if code_bins else ((-0.3, 0), (LAST, LAST + 0.3))
    pre, post, f3 = (lg.mean_rate(m.mk.counts, a, b) for a, b in (*w, (0, end)))
    sess, block, stim = (t[c].to_numpy() for c in ("sess", "block", "first_stim"))
    ns, nc = m.nsess, m.mk.nch
    p1, T, p2 = np.ones((ns, nc)), np.zeros((ns, nc)), np.ones((ns, nc))
    diff = np.zeros((ns, nc, 2))
    means = np.zeros((ns, nc, 2))
    for s in range(ns):
        i = (sess == s) & keep
        with np.errstate(all="ignore"):
            p1[s] = np.nan_to_num(ttest_rel(pre[i], post[i], axis=0).pvalue, nan=1.0)
            r = ttest_ind(f3[i & (block == 0)], f3[i & (block == 1)], axis=0)
        T[s], p2[s] = np.nan_to_num(r.statistic), np.nan_to_num(r.pvalue, nan=1.0)
        for b in (0, 1):
            means[s, :, b] = f3[i & (block == b)].mean(0)
            diff[s, :, b] = f3[i & (block == 1) & (stim == b)].mean(0) - f3[i & (block == 0) & (stim == b)].mean(0)
    resp = correct(p1.ravel(), how).reshape(ns, nc) < 0.01
    pc = np.ones((ns, nc))
    pc[resp] = correct(p2[resp], how)
    return dict(resp=resp, sig=resp & (pc < 0.01), T=T, diff=diff, means=means)


def context_channels(ms, seed=None):
    """tables3-s4: counts per session under each reading of O1. Test trials decide (O2); all trials are a variant."""
    exp = {"A11": (64, 12, 8, 4), "H07": (22, 6, 3, 3)}
    tol = {"A11": (6.4, 1.2, 1, 1), "H07": (2.2, 1, 1, 1)}
    lines, best, vals = [], [], {}
    for tr in ("test", "all"):
        for how in CORR:
            ok, both, v = [], [], []
            for m in ms:
                r = channel_tests(m, how, tr)
                got = [x.sum(1).mean() for x in (r["resp"], r["sig"], r["sig"] & (r["T"] < 0), r["sig"] & (r["T"] > 0))]
                ok += [abs(g - e) <= u + 1e-9 for g, e, u in zip(got, exp[m.name], tol[m.name])]
                both.append(min(got[2:]) > 0)
                v += got
                lines.append(f"  {how:10s} {tr:4s} trials, {m.name}: responsive {got[0]:.1f}, context {got[1]:.1f}, "
                             f"lower in xx {got[2]:.1f}, higher in xx {got[3]:.1f} per session")
            lines.append(f"    {sum(ok)} of 8 within tolerance" + ("" if tr == "test" else " (variant, does not decide)"))
            if tr == "test":
                best.append(verdict(all(ok), all(both)))
            vals[how, tr] = v
    return (R if R in best else P if P in best else N), lines, vals


def example_channels(ms, seed=None):
    """figs4ab: named channels, numbered from 0 or 1, under each reading of O1. Test trials decide
    (O2 as amended 2026-12-22); all trials are a variant."""
    want = {"A11": {54: "xY", 18: "xx"}, "H07": {45: "xY", 18: "xx"}}
    lines, best = [], []
    for tr in ("test", "all"):
        for how in CORR:
            res = {m.name: channel_tests(m, how, tr) for m in ms}
            for base in (0, 1):
                n, txt = 0, []
                for name, chans in want.items():
                    r = res[name]
                    for ch, d in chans.items():
                        c, sg = ch - base, 1 if d == "xY" else -1
                        good = r["sig"][:, c] & (sg * -r["T"][:, c] > 0) & (sg * r["diff"][:, c] > 0).all(1)
                        n += good.any()
                        k = np.flatnonzero(good)
                        txt.append(f"{name} ch {ch} ({d}): {len(k)} sessions" +
                                   (f", xx {r['means'][k[0], c, 0]:.1f} xY {r['means'][k[0], c, 1]:.1f} sp/s, T {r['T'][k[0], c]:.1f}" if len(k) else ""))
                lines.append(f"  {how}, {tr} trials{'' if tr == 'test' else ' (variant, does not decide)'}, from {base}: {n} of 4. " + "; ".join(txt))
                if tr == "test":
                    best.append(verdict(n == 4, n >= 2))
    return (R if R in best else P if P in best else N), lines, None


# ---------------------------------------------------------------- axes before the last onset
def stimulus(ms, seed, bal=8, thr=3.0, std_only=False):
    lines, full, part, vals = [], [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        pr = m.held_out(m.axes_before(rng, bal), 1, m.seq, True)
        y = np.where(m.time[None] > LAST + 1e-6, m.final[:, None], m.first[:, None])
        keep = {"all": np.ones(len(y), bool), "standards": m.glob == 0, "xx|xx": (m.glob == 0) & (m.local == 0)}
        c = m.curve(pr, y, rng, keep["all" if not std_only else std_only], m.time, thr)
        pk = [c.peak(k * SOA, (k + 1) * SOA) for k in range(4)]
        inn = [c.above[(m.time > k * SOA + 1e-6) & (m.time <= k * SOA + 0.3 + 1e-6)] for k in range(4)]
        full.append(all(i.all() for i in inn) and all(round(a, 1) >= 0.9 for a, _ in pk))
        part.append(all(i.any() for i in inn))
        lines.append(show(m.name, c))
        lines.append("    peak per item " + ", ".join(f"{a:.3f} at {t - k * SOA:.3f} s" for k, (a, t) in enumerate(pk)) +
                     "; significant bins of 12 in each stimulus period " + ", ".join(str(i.sum()) for i in inn))
        vals += [a for a, _ in pk]
        if not std_only:
            x = m.curve(pr, y, rng, m.local == 1, m.time, thr)
            a, t = x.peak(LAST, 2.4)
            lines.append(f"    last item on xY trials alone: significant above 0.5 {fmt(x.spans(LAST, 9))} s, peak {a:.3f} at {t - LAST:.3f} s after it")
    return verdict(all(full), all(part)), lines, vals


def context(ms, seed, bal=8, thr=3.0, std_only=False):
    lines, pre, dur, vals = [], [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        pr = m.held_out(m.axes_before(rng, bal), 0, m.seq, True)
        c = m.curve(pr, m.block, rng, m.glob == 0 if std_only else None, m.time, thr)
        b, d = m.time <= 1e-6, (m.time > 1e-6) & (m.time <= LAST + 1e-6)
        pre.append(c.above[b].all())
        dur.append(c.above[d].all())
        lines.append(show(m.name, c))
        lines.append(f"    before onset {c.above[b].sum()} of {b.sum()} bins significant, AUROC {c.auc[b].min():.3f} to {c.auc[b].max():.3f}; "
                     f"0 to 1.8 s {c.above[d].sum()} of {d.sum()} bins, AUROC {c.auc[d].min():.3f} to {c.auc[d].max():.3f}")
        vals += [c.auc[b].mean(), c.auc[d].mean()]
    return verdict(all(pre) and all(dur), all(dur) or any(p and q for p, q in zip(pre, dur))), lines, vals


# ---------------------------------------------------------------- axes after the last onset
def local_dev(ms, seed, bal=8, thr=3.0):
    lines, sig, hi, tm, vals = [], [], [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        c = m.curve(m.held_out(m.axes_after(rng, bal), 0, m.last, False), m.local, rng, thr=thr)
        a, t = c.peak(0, 1.4)
        sig.append(bool(c.spans(0)))
        hi.append(a >= 0.9)
        tm.append(abs(t - 0.2) <= 0.06 + 1e-9)
        lines.append(show(m.name, c))
        vals.append(t)
    fails = (not all(hi)) + (not all(tm))
    return verdict(all(sig) and fails == 0, all(sig) and fails == 1), lines, vals


def types_at(m, pr):
    """Session-average trajectory of each trial type, (local, global)."""
    return {(l, g): m.session_mean(pr, (m.local == l) & (m.glob == g)) for l in (0, 1) for g in (0, 1)}


NAMES = {(0, 0): "xx|xx", (0, 1): "xx|xY", (1, 0): "xY|xY", (1, 1): "xY|xx"}


def unpredicted(ms, seed):
    lines, ok, vals = [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        pr = m.held_out(m.axes_after(rng), 0, m.last, False)
        t = m.curve(pr, m.local, rng).peak(0, 1.4)[1]
        c = m.curve(pr, m.glob, rng, m.local == 1)
        tr = {k: v[np.argmin(abs(m.t_last - t))] for k, v in types_at(m, pr).items()}
        order = min(tr[1, 0], tr[1, 1]) > max(tr[0, 0], tr[0, 1])
        ok.append(bool(c.spans(0)) and order)
        lines += [show(m.name + " rare against frequent xY", c),
                  f"    projection at the peak of local decoding ({t:.3f} s): " + ", ".join(f"{NAMES[k]} {v:.2f}" for k, v in tr.items())]
        vals.append(c.peak(0, 1.4)[0])
    return verdict(all(ok), any(ok)), lines, vals


def global_dev(ms, seed, bal=8, thr=3.0):
    lines, sig, late, tm, vals = [], [], [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        ax = m.axes_after(rng, bal)
        tl = m.curve(m.held_out(ax, 0, m.last, False), m.local, rng).peak(0, 1.4)[1]
        c = m.curve(m.held_out(ax, 1, m.last, False), m.glob, rng, thr=thr)
        a, t = c.peak(0, 1.4)
        near = c.time[(c.auc >= a - 0.01)]
        sig.append(bool(c.spans(0)))
        late.append(t > tl)
        tm.append(abs(t - 0.5) <= 0.06 + 1e-9)
        lines += [show(m.name, c), f"    within 0.01 of the peak from {near.min():.3f} to {near.max():.3f} s; local peak at {tl:.3f} s"]
        vals.append(t)
    each = [a and b and c for a, b, c in zip(sig, late, tm)]
    return verdict(all(each), (all(sig) and all(late)) or any(each)), lines, vals


def biphasic(ms, seed):
    lines, first, second, vals = [], [], {"a": [], "b": []}, []
    for m in ms:
        rng = np.random.default_rng(seed)
        pr = m.held_out(m.axes_after(rng), 1, m.last, False)
        tp = m.curve(pr, m.glob, rng).peak(0, 1.4)[1]
        end = 0.3 if m.name == "A11" else 0.2
        tr = types_at(m, pr)
        win = lambda lo, hi: {k: float(v[(m.t_last > lo + 1e-6) & (m.t_last <= hi + 1e-6)].mean()) for k, v in tr.items()}
        w1 = win(0, end)
        first.append(w1[1, 1] > w1[1, 0] > max(0, w1[0, 0], w1[0, 1]))
        lines.append(f"  {m.name} 0 to {end} s: " + ", ".join(f"{NAMES[k]} {v:+.2f}" for k, v in w1.items()) + f"; first phase holds: {first[-1]}")
        for rd, (lo, hi) in {"a": (tp - 0.1, tp + 0.1), "b": (end, 1.4)}.items():
            w = win(lo, hi)
            second[rd].append(min(w[0, 1], w[1, 1]) > max(w[0, 0], w[1, 0]))
            opp = min(w[0, 1], w[1, 1]) > 0 > max(w[0, 0], w[1, 0])
            lines.append(f"    second phase ({rd}) {lo:.3f} to {hi:.3f} s: " + ", ".join(f"{NAMES[k]} {v:+.2f}" for k, v in w.items()) +
                         f"; both rare above both frequent: {second[rd][-1]}; opposite signs: {opp}")
        vals += [w1[1, 1], w1[1, 0]]
    outs = [verdict(all(first) and all(s), all(first) or all(s) or any(a and b for a, b in zip(first, s))) for s in second.values()]
    return (R if R in outs else P if P in outs else N), lines, vals


def by_sequence(ms, seed):
    lines, sig, early, vals = [], [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        pr = m.held_out(m.axes_after(rng), 1, m.last, False)
        st = {}
        for l, nm in ((1, "xY"), (0, "xx")):
            c = m.curve(pr, m.glob, rng, m.local == l)
            sp = c.spans(0)
            st[l] = sp[0][0] if sp else None
            lines.append(show(f"{m.name} rare against frequent {nm}", c))
            b = c.time <= 1e-6
            lines.append(f"    AUROC before the last onset {c.auc[b].min():.3f} to {c.auc[b].max():.3f}, significant below 0.5 {fmt(c.spans(below=True))} s")
        sig.append(st[0] is not None and st[1] is not None)
        early.append(sig[-1] and st[1] < st[0])
        lines.append(f"    first significant bin after the onset: xY {st[1]}, xx {st[0]}")
        vals += [st[1], st[0]]
    return verdict(all(sig) and all(early), all(sig)), lines, vals


def cross_condition(ms, seed):
    lines, outs, vals = [], [], []
    for balanced in (True, False):
        ok = []
        for m in ms:
            rng = np.random.default_rng(seed)
            tr = np.flatnonzero(m.local == 0)
            if balanced:
                tr = lg.balance(m.glob, tr, rng)
            te = m.local == 1
            pr = np.zeros((len(m.last), m.last.shape[2]))
            for b in range(m.last.shape[2]):
                f = LogisticRegression(fit_intercept=False, max_iter=1000).fit(m.last[tr, :, b], m.glob[tr])
                pr[te, b] = m.last[te, :, b] @ f.coef_[0]
            c = m.curve(pr, m.glob, rng, te)
            sp = c.spans(0)
            hit = any(a <= 0.5 + 1e-6 and b >= 0.3 - 1e-6 for a, b in sp)
            ok.append(hit)
            w = (c.time > 0.3 + 1e-6) & (c.time <= 0.5 + 1e-6)
            lines += [show(f"({'a' if balanced else 'b'}) {m.name}, {len(tr)} training trials", c),
                      f"    AUROC 0.3 to 0.5 s {c.auc[w].min():.3f} to {c.auc[w].max():.3f}; significant below 0.5 {fmt(c.spans(below=True))} s; overlaps 0.3 to 0.5 s: {hit}"]
            vals.append(c.peak(0.3, 0.5)[0])
        outs.append(ok)
    each = [a and b for a, b in zip(*outs)]
    return verdict(all(each), any(each)), lines, vals


def local_axis_no_global(ms, seed):
    lines, bad, vals = [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        ax = m.axes_after(rng)
        c = m.curve(m.held_out(ax, 0, m.last, False), m.glob, rng, m.local == 0)
        g = m.curve(m.held_out(ax, 1, m.last, False), m.glob, rng, m.local == 0)
        end = 0.3 if m.name == "A11" else 0.2
        begins = [s for s in c.spans() if s[0] > end + 1e-6]
        bad.append(bool(begins))
        w = c.time > end + 1e-6
        lines += [f"  {m.name} rare against frequent xx on the local axis: significant above 0.5 {fmt(c.spans())} s, below 0.5 {fmt(c.spans(below=True))} s",
                  f"    from {end} s: AUROC {c.auc[w].min():.3f} to {c.auc[w].max():.3f}; clusters above 0.5 that begin there: {fmt(begins)}; "
                  f"global axis for reference {g.auc[w].min():.3f} to {g.auc[w].max():.3f}"]
        vals.append(c.auc[w].max())
    return (N if any(bad) else R), lines, vals


def informative(ms, seed):
    """figs2: rank of the named channels by absolute coefficient. The criterion's readings (a), the
    peak bin of the variable, and (b), 0 to 1.4 s, on unit axes after the last onset. Its words leave
    open whether the absolute value is taken before averaging over folds and sessions or after; both
    are run. The stimulus axis from before the last onset, which has no bins, is a variant."""
    want = {"A11": {"global": 10, "local": 11, "stimulus": 33}, "H07": {"global": 54, "local": 19, "stimulus": 54}}
    score, pre = {}, {}
    for m in ms:
        rng = np.random.default_rng(seed)
        ax = m.axes_after(rng)
        co = np.array([lg.unit(c, 2) for c, _ in ax])  # sessions, folds, variables, channels, bins
        w = m.t_last > 1e-6
        for v, (nm, y) in enumerate((("local", m.local), ("global", m.glob), ("stimulus", m.final))):
            b = np.argmin(abs(m.t_last - m.curve(m.held_out(ax, v, m.last, False), y, rng).peak(0, 1.4)[1]))
            for rd, x in (("a", co[:, :, v][..., [b]]), ("b", co[:, :, v][..., w])):
                score[m.name, nm, rd, "abs first"] = np.abs(x).mean((0, 1, 3))
                score[m.name, nm, rd, "mean first"] = np.abs(x.mean((0, 1))).mean(1)
        c = np.array([lg.unit(c[:, 1], 1) for c, _ in m.axes_before(rng)])
        pre[m.name] = {"abs first": np.abs(c).mean((0, 1)), "mean first": np.abs(c.mean((0, 1)))}
    place = lambda x, ch: int((x > x[ch]).sum()) + 1
    lines, best = [], []
    for rd in "ab":
        for how in ("abs first", "mean first"):
            for base in (0, 1):
                rk = {(n, v): place(score[n, v, rd, how], want[n][v] - base) for n in want for v in want[n]}
                k = sum(x == 1 for x in rk.values())
                best.append(verdict(k == 6, k >= 3))
                lines.append(f"  ({rd}) {how}, numbered from {base}: {k} of 6 first; ranks " + ", ".join(f"{n} {v} {want[n][v]}: {x}" for (n, v), x in rk.items()))
    for how in ("abs first", "mean first"):
        lines.append(f"  variant, stimulus axis from before the last onset, {how}, from 0: " + ", ".join(f"{n} {want[n]['stimulus']}: rank {place(pre[n][how], want[n]['stimulus'])}, top {np.argsort(-pre[n][how])[:3].tolist()}" for n in want))
    return (R if R in best else P if P in best else N), lines, None


# ---------------------------------------------------------------- interactions (Figure S5C,D)
def moving(m):
    """Normalised rates of Figure S5 for the test trials (Methods: 50 ms window, 10 ms steps)."""
    r, t = lg.rates_moving(m.mk.counts)
    return lg.zscore(r, m.mk.trials.sess.to_numpy())[m.k], np.round(t - LAST, 4)


def interactions(ms, seed, Ys, thr=3.0):
    main, inter = {}, {}
    for m in ms:
        Y, t = Ys[m.name]
        for withint in (False, True):
            rng = np.random.default_rng(seed)
            ax = m.axes_after(rng, Y=Y, interactions=withint)
            ys = [("local", m.local), ("global", m.glob), ("stimulus", m.final)]
            if withint:
                ys += [("local x global", m.local * m.glob), ("stimulus x local", m.final * m.local), ("stimulus x global", m.final * m.glob)]
            for v, (nm, y) in enumerate(ys):
                c = m.curve(m.held_out(ax, v, Y, False), y, rng, time=t, thr=thr)
                (inter if v > 2 else main)[(m.name, nm, withint) if v < 3 else (m.name, nm)] = c
    return main, inter


def main_effects(ms, seed, Ys, thr=3.0):
    main, _ = interactions(ms, seed, Ys, thr)
    lines, sig, close, vals = [], [], [], []
    for (n, v, w), c in main.items():
        if not w:
            continue
        a, b = c.peak(0, 1.4)[0], main[n, v, False].peak(0, 1.4)[0]
        sig.append(bool(c.spans(0)))
        close.append(abs(a - b) <= 0.1 * b)
        vals.append(a)
        lines += [show(f"{n} {v}, with interactions", c), f"    peak without interactions {b:.3f}, difference {100 * (a - b) / b:+.1f}%"]
    return verdict(all(sig) and all(close), all(sig)), lines, vals


def inter_decoded(ms, seed, Ys, thr=3.0):
    _, inter = interactions(ms, seed, Ys, thr)
    k = [bool(c.spans(0)) for c in inter.values()]
    return verdict(all(k), sum(k) >= 3), [show(f"{n} {v}", c) for (n, v), c in inter.items()], [c.peak(0, 1.4)[0] for c in inter.values()]


# ---------------------------------------------------------------- context over trials (Figure 4)
def after_any(ms, seed):
    lines, ok, some, vals = [], [], [], []
    for m in ms:
        rng = np.random.default_rng(seed)
        pr = m.held_out(m.axes_before(rng), 0, m.seq, True)
        t = m.mk.trials
        prev = t.shift(1)
        good = (t.prev_completed & (prev.blockID == t.blockID) & (prev.sess == t.sess) & prev.test.eq(True)).to_numpy()[m.k]
        pl = prev.local.to_numpy()[m.k]
        res = []
        for l, nm in ((0, "xx"), (1, "xY")):
            keep = good & (pl == l)
            c = m.curve(pr, m.block, rng, keep, m.time)
            w = (c.time > 1e-6) & (c.time <= LAST + 1e-6)
            res.append(c.above[w].mean())
            n = [(keep & (m.block == b)).sum() for b in (0, 1)]
            lines += [f"  {m.name} after {nm}: {n[0]} trials in xx and {n[1]} in xY blocks; {c.above[w].sum()} of {w.sum()} bins of 0 to 1.8 s significant, AUROC {c.auc[w].min():.3f} to {c.auc[w].max():.3f}"]
            vals.append(c.auc[w].mean())
        ok.append(min(res) > 0.5)
        some.append(min(res) > 0)
    return verdict(all(ok), any(ok) or any(some)), lines, vals


def around_deviant(m, seed, isolated=False):
    """Projection on the context axis, 0 to 1.8 s, for the test trials from 3 before to 5 after each
    global deviant of the same session and block type (Figure 4.ipynb). Rows: deviants."""
    rng = np.random.default_rng(seed)
    pr = m.held_out(m.axes_before(rng), 0, m.seq, True)
    x = pr[:, (m.time > 1e-6) & (m.time <= LAST + 1e-6)].mean(1)
    n = len(x)
    c = np.flatnonzero(m.glob == 1)
    c = c[(c >= 3) & (c + 5 < n)]
    c = c[(m.sess[c - 3] == m.sess[c + 5]) & (m.block[c - 3] == m.block[c + 5])]
    if isolated:
        c = c[[m.glob[i - 3:i + 6].sum() == 1 for i in c]]
    return {b: np.array([x[c[m.block[c] == b] + k] for k in range(-3, 6)]).T for b in (0, 1)}


def weakened(ms, seed, shift=1, isolated=False):
    """Paired t test of a later trial against the deviant's own. Weaker: towards the other context."""
    lines, sig, vals = [], [], []
    for m in ms:
        d = around_deviant(m, seed, isolated)
        for b, nm in ((0, "xx"), (1, "xY")):
            r = d[b]
            t = ttest_rel(r[:, 3 + shift], r[:, 3])
            diff = (r[:, 3 + shift] - r[:, 3]).mean()
            weaker = diff > 0 if b == 0 else diff < 0
            sig.append(weaker and t.pvalue < 0.05)
            lines.append(f"  {m.name} {nm} blocks, trial {shift} minus trial 0: {diff:+.3f} (trial 0 {r[:, 3].mean():+.3f}, n {len(r)}), t {t.statistic:+.2f}, p {t.pvalue:.2g}, weaker and p < 0.05: {sig[-1]}")
            vals.append(diff)
    return sig, lines, vals


def fig4_weakened(ms, seed, isolated=False):
    sig, lines, vals = weakened(ms, seed, 1, isolated)
    return verdict(all(sig), sum(sig) >= 2), lines, vals


def fig4_restored(ms, seed, isolated=False):
    s2, l2, _ = weakened(ms, seed, 2, isolated)
    s3, l3, vals = weakened(ms, seed, 3, isolated)
    return (N if any(s3) else R), l3 + l2, vals


def habituation(ms, seed):
    lines, outs, vals = [], [], {}
    exp = {"A11": (0.0069, 0.0015), "H07": (0.0031, 0.0007)}
    w = None
    for scaled in (False, True):
        pos, near = [], []
        for m in ms:
            rng = np.random.default_rng(seed)
            ax = m.axes_before(rng)
            t = m.mk.trials
            w = (m.time > 1e-6) & (m.time <= 1.6 + 1e-6)
            d = []
            for s, (c, _) in enumerate(ax):
                a = c[:, 0]
                a = (lg.unit(a, 1) if scaled else a).mean(0)
                bl = [np.flatnonzero((t.sess == s) & (t.blockType == b))[:lg.NHAB] for b in range(4)]
                p = [m.seq_all[i][:, :, w].mean(2) @ a for i in bl]
                d.append((p[1] + p[3]) / 2 - (p[0] + p[2]) / 2)
            r = linregress(np.arange(lg.NHAB), np.mean(d, 0))
            z = r.slope / r.stderr
            pv = 2 * stats.norm.sf(abs(z))
            pos.append(r.slope > 0 and pv < 0.05)
            near.append(abs(r.slope - exp[m.name][0]) <= exp[m.name][1])
            each = [linregress(np.arange(lg.NHAB), x).slope for x in d]
            lines.append(f"  ({'b, unit length' if scaled else 'a, unscaled'}) {m.name}: slope {r.slope:.4f} per trial, 95% interval +-{1.96 * r.stderr:.4f}, Z {z:.2f}, p {pv:.2g}; positive in {sum(x > 0 for x in each)} of {len(each)} sessions; paper {exp[m.name][0]}")
            vals.setdefault(scaled, []).append(r.slope)
        outs.append(verdict(all(pos) and all(near), all(pos)))
    return (R if R in outs else P if P in outs else N), lines, vals[False]


def slope_scale(ms, seed, bal=8):
    """fig4gh: length of the unscaled context axis per session, and the slope under other scales of the
    regressors or of the difference. With regressors 0 and 1 the coefficients are twice those with -1
    and 1. None of these scales is stated by the paper or used by its code."""
    exp, lines = {"A11": (0.0069, 8.87), "H07": (0.0031, 8.65)}, []
    for m in ms:
        rng, t = np.random.default_rng(seed), m.mk.trials
        ax = [c[:, 0] for c, _ in m.axes_before(rng, bal)]
        w = (m.time > 1e-6) & (m.time <= 1.6 + 1e-6)
        d = []
        for s, a in enumerate(ax):
            p = [m.seq_all[np.flatnonzero((t.sess == s) & (t.blockType == b))[:lg.NHAB]][:, :, w].mean(2) @ a.mean(0) for b in range(4)]
            d.append((p[1] + p[3]) / 2 - (p[0] + p[2]) / 2)
        r = linregress(np.arange(lg.NHAB), np.mean(d, 0))
        n = [np.linalg.norm(a, axis=1).mean() for a in ax]
        e, z = exp[m.name]
        lines += [f"  {m.name}: length of the unscaled context axis per session (mean of ten folds) " + ", ".join(f"{x:.2f}" for x in n) + f"; mean {np.mean(n):.2f}",
                  f"    slope with regressors -1 and 1 {r.slope:.4f} ({r.slope / e:.2f} times the paper's {e}), with regressors 0 and 1 {2 * r.slope:.4f} ({2 * r.slope / e:.2f} times), "
                  f"with the difference between blocks halved {r.slope / 2:.4f} ({r.slope / 2 / e:.2f} times); Z {r.slope / r.stderr:.2f} for all three, paper {z}"]
    return lines


def context_blocks(ms, seed):
    """Context decoding with whole blocks held out, against slow drift. The axis is fitted on the xx and
    the xY block that start with one image and tested on the two that start with the other, then the
    reverse; AUROCs of the two halves are averaged. No block is in both training and test. Not in the
    paper. It is a hard test for two reasons: the axis must also generalize over the image, and in most
    sessions the blocks run xY, xx, xx, xY, so that a steady drift points one way in training and the
    other way in test, and pulls the AUROC below 0.5."""
    lines = []
    for m in ms:
        rng = np.random.default_rng(seed)
        A, S = [], []
        for s in range(m.nsess):
            a, b = [], []
            for f in (0, 1):
                tr = lg.balance(m.types, np.flatnonzero((m.sess == s) & (m.first == f)), rng)
                te = np.flatnonzero((m.sess == s) & (m.first != f))
                x = m.first3[tr]
                ax = x[m.block[tr] == 1].mean(0) - x[m.block[tr] == 0].mean(0)
                u, v = auroc(m.block[te], np.einsum("tcb,c->tb", m.seq[te], lg.unit(ax, 0)), rng)
                a.append(u)
                b.append(v)
            A.append(np.mean(a, 0))
            S.append(np.mean(b, 0))
        c = Curve(m.time, A, S)
        pre, dur = m.time <= 1e-6, (m.time > 1e-6) & (m.time <= LAST + 1e-6)
        order = [" ".join(lg.BLOCKS[b] for b in g.drop_duplicates("blockID").blockType) for _, g in m.mk.trials.groupby("sess")]
        for nm, w in (("before the sequence", pre), ("0 to 1.8 s", dur)):
            x = c.sessions[:, w].mean(1)
            t = stats.ttest_1samp(x, 0.5)
            lines.append(f"  {m.name} {nm}: {c.above[w].sum()} of {w.sum()} bins significant, AUROC {c.auc[w].min():.3f} to {c.auc[w].max():.3f}, mean {x.mean():.3f}; "
                         f"per session " + ", ".join(f"{v:.2f}" for v in x) + f"; sessions against 0.5 t {t.statistic:.2f}, p {t.pvalue:.2g}")
        lines.append(f"    order of the blocks per session: " + "; ".join(order))
    return lines


def deviance_axis(m, seed, half=0.1):
    """Held-out projections of the test trials, whole sequence, on the global axis averaged within
    half s of the peak of global decoding, rates normalised by the period after the last onset."""
    rng = np.random.default_rng(seed)
    ax = m.axes_after(rng)
    tp = m.curve(m.held_out(ax, 1, m.last, False), m.glob, rng).peak(0, 1.4)[1]
    near = abs(m.t_last - tp) <= half + 1e-6
    if m.seq_by_last is None:
        m.seq_by_last = lg.zscore(m.raw, m.mk.trials.sess.to_numpy(), m.raw[:, :, m.after])[m.k]
    pr = np.empty((len(m.seq), m.seq.shape[2]), np.float32)
    for s, (c, f) in enumerate(ax):
        i = m.sess == s
        pr[i] = lg.project_fixed(m.seq_by_last[i], c[:, 1][:, :, near].mean(2), f)
    after_std = np.r_[False, (m.glob[:-1] == 0) & (m.sess[1:] == m.sess[:-1])]
    return pr, tp, after_std, rng


def context_on_deviance(ms, seed, half=0.1, alpha=0.05):
    lines, ok, vals = [], [], []
    for m in ms:
        pr, tp, keep, rng = deviance_axis(m, seed, half)
        w = (m.time > 1e-6) & (m.time <= LAST + 1e-6)
        a, s = auroc(m.block[keep], pr[keep], rng)
        pooled = Curve(m.time[w], a[None, w], s[None][:, :, w], alpha=alpha)
        a, s = zip(*[auroc(m.block[keep & (m.sess == k)], pr[keep & (m.sess == k)], rng) for k in range(m.nsess)])
        av = Curve(m.time[w], np.array(a)[:, w], np.array(s)[:, :, w], alpha=alpha)
        hit = []
        for nm, c in (("(a) pooled", pooled), ("(b) session average", av)):
            hit.append(bool(c.spans()))
            lines.append(f"  {m.name} {nm}: significant above 0.5 {fmt(c.spans())} s ({c.above.sum()} of {len(c.time)} bins), AUROC {c.auc.min():.3f} to {c.auc.max():.3f}, mean {c.auc.mean():.3f}")
            vals.append(c.auc.mean())
        ok.append(all(hit))
    return verdict(all(ok), any(ok)), lines, vals


def rare_xx_extra(ms, seed, half=0.1):
    lines, ok, vals = [], [], []
    for m in ms:
        pr, tp, keep, _ = deviance_axis(m, seed, half)
        pk = abs(m.time - LAST - tp) <= 0.1 + 1e-6
        w = (m.time > 1e-6) & (m.time <= LAST + 1e-6)
        x = pr[keep & (m.local == 0) & (m.glob == 1)]
        y = pr[keep & (m.local == 1) & (m.glob == 0)]
        late, own, other = x[:, pk].mean(), x[:, w].mean(), y[:, pk].mean()
        ok.append(late > own and late > other)
        d, who = x[:, pk].mean(1) - x[:, w].mean(1), m.sess[keep & (m.local == 0) & (m.glob == 1)]
        t = stats.ttest_1samp(d, 0)
        each = [d[who == k].mean() for k in range(m.nsess)]
        lines.append(f"  {m.name}: xx|xY within 0.1 s of the peak ({tp:.3f} s) {late:+.3f}, its own mean over 0 to 1.8 s {own:+.3f}, xY|xY at the peak {other:+.3f} (n {len(x)} and {len(y)})")
        lines.append(f"    rare xx, peak minus own mean over trials {d.mean():+.3f}, 95% interval {d.mean() - 1.96 * stats.sem(d):+.3f} to {d.mean() + 1.96 * stats.sem(d):+.3f}, t {t.statistic:.2f}, p {t.pvalue:.2g}; "
                     f"per session " + ", ".join(f"{v:+.2f}" for v in each) + f" (above 0 in {sum(v > 0 for v in each)} of {m.nsess})")
        q = ttest_ind(x[:, pk].mean(1), y[:, pk].mean(1), equal_var=False)
        lines.append(f"    rare xx minus frequent xY at the peak {late - other:+.3f}, t {q.statistic:.2f}, p {q.pvalue:.2g}")
        vals += [late - own, late - other]
    return verdict(all(ok), any(ok)), lines, vals


# ---------------------------------------------------------------- across sessions (Figure 5)
def across(ms, seed, var, bal=8, std_only=False):
    """fig5: axes of one session applied to the others. The surrogates are built in two ways. Shared:
    one set of 100 shuffles of the labels per test session, used for the axes of all training sessions,
    as the Methods word it (Random permutation test: "we generated 100 surrogate datasets by shuffling
    the trial conditions of test trials", then averaged "for each test session the performance based on
    the decoder trained on the different possible training sessions"). Separate: new shuffles for every
    pair of sessions, as in the code (Figure 3.ipynb). The projections of one test session on several
    axes are correlated, and only shared shuffles keep that correlation in the null. The outcome returned is that of the
    shared shuffles; the last line gives both."""
    lines, ok, vals, sep = [], [], [], []
    for m in ms:
        rng, rng2 = np.random.default_rng(seed), np.random.default_rng(seed + 1)
        names = m.mk.rows.groupby(m.mk.rows.date.astype(str)).StimName.agg(lambda s: tuple(sorted(set(s))))
        pair = [names[d] for d in m.mk.dates]
        if var == "context":
            ax, Y, y, v, time = m.axes_before(rng, bal), m.seq, m.block, 0, m.time
        else:
            v = 0 if var == "local" else 1
            ax, Y, y, time = m.axes_after(rng, bal), m.last, m.local if var == "local" else m.glob, m.t_last
        keep = m.glob == 0 if std_only else np.ones(len(y), bool)
        idx = [np.flatnonzero(keep & (m.sess == s)) for s in range(m.nsess)]
        lo, hi = (0, LAST) if var == "context" else (0, 9)
        w = (time > lo + 1e-6) & (time <= hi + 1e-6)
        shuffles = [np.array([rng2.permutation(len(i)) for _ in range(lg.NPERM)]) for i in idx]
        res, proj = {}, {}
        for tr in range(m.nsess):
            a = lg.unit(ax[tr][0][0, v], 0)
            for te in range(m.nsess):
                if te != tr:
                    i = idx[te]
                    pr = np.einsum("tcb,c->tb", Y[i], a) if var == "context" else np.einsum("tcb,cb->tb", Y[i], a)
                    auc, sur = auroc(y[i], pr, rng)
                    res[tr, te] = auc, sur, auroc(y[i], pr, perms=shuffles[te])[1]
                    z = pr[:, w] - pr[:, w].mean(0)
                    proj[tr, te] = z / z.std(0)
        for same in (False, True):
            A, S, C, r = [], [], [], []
            for te in range(m.nsess):
                tr = [k for k in range(m.nsess) if k != te and (pair[k] == pair[te]) == same]
                if tr:
                    A.append(np.mean([res[k, te][0] for k in tr], 0))
                    S.append(np.mean([res[k, te][1] for k in tr], 0))
                    C.append(np.mean([res[k, te][2] for k in tr], 0))
                    r += [(proj[j, te] * proj[k, te]).mean() for n, j in enumerate(tr) for k in tr[n + 1:]]
            shared, separate = Curve(time, A, C), Curve(time, A, S)
            nm = f"{m.name}, {'same' if same else 'different'} pair ({len(A)} test sessions)"
            for how, c in (("shared shuffles", shared), ("separate shuffles", separate)):
                p = np.nanmin(np.where((c.auc > 0.5) & w, c.p, np.nan)) if (np.isfinite(c.p) & (c.auc > 0.5) & w).any() else np.nan
                lines.append(show(f"{nm}, {how}", c, lo, hi) + f"; {(c.above & w).sum()} of {w.sum()} bins; smallest cluster p above 0.5 {p:.2f}, largest t {c.t[w].max():.1f}")
            t = stats.ttest_1samp([x[w].mean() for x in A], 0.5)
            lines.append(f"    surrogate SD {shared.sur[:, w].std(0).mean():.4f} shared, {separate.sur[:, w].std(0).mean():.4f} separate; correlation between the projections of two training axes "
                         + (f"{np.mean(r):.2f} ({np.min(r):.2f} to {np.max(r):.2f} over {len(r)} pairs)" if r else "not defined (one training session each)")
                         + f"; mean AUROC of the period per test session " + ", ".join(f"{x[w].mean():.3f}" for x in A) + f", against 0.5 t {t.statistic:.2f}, p {t.pvalue:.2g}")
            if not same:
                ok.append(bool(shared.spans(lo, hi)))
                sep.append(bool(separate.spans(lo, hi)))
                vals.append(shared.peak(lo, hi)[0])
    lines.append(f"  outcome with shared shuffles {verdict(all(ok), any(ok))}, with separate shuffles {verdict(all(sep), any(sep))}")
    return verdict(all(ok), any(ok)), lines, vals


# ---------------------------------------------------------------- running a claim
def report(claim, f, data, title="", seeds=lg.SEED_STEPS, each=None, **kw):
    """Runs f under the claim's own seed and prints its lines, then its outcome under the other four
    seeds with the range of every measured value over the five. Pass seeds=(0,) when nothing is drawn,
    or for a variant. The lines that hold the text of each are printed for every seed."""
    base = lg.seed_of(claim)
    res = [f(data, base + k, **kw) for k in seeds]
    print(f"{claim}{' | ' + title if title else ''} | seed {base}: {res[0][0]}")
    print("\n".join(res[0][1]))
    if len(seeds) > 1:
        print("Outcome under the five seeds:", ", ".join(r[0] for r in res))
        print_range([r[2] for r in res])
        for k, r in zip(seeds, res):
            for x in r[1]:
                if each and each in x:
                    print(f"  seed {base + k}: {x.strip()}")
        if len({r[0] for r in res}) > 1 and not isinstance(res[0][2], dict):
            print("  measured values under each seed:", "; ".join(", ".join(f"{x:.4g}" for x in r[2]) for r in res))
    print()
    return res


def print_range(vals):
    if vals[0] is None:
        return
    if isinstance(vals[0], dict):
        for k in vals[0]:
            print(f"  {k}:", end="")
            print_range([v[k] for v in vals])
        return
    v = np.array(vals, float)
    print("  range of the measured values over the seeds:", "; ".join(f"{a:.4g} to {b:.4g}" for a, b in zip(v.min(0), v.max(0))))
