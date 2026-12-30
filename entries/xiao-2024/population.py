"""Population statistics for each claim, from the tables the passes return (claims C)."""
import numpy as np
import pandas as pd

import freeview as fv
from freeview import REGIONS, T25


def stack(results, get):
    """Per-unit columns of all sessions side by side; sessions without the result are skipped."""
    return np.concatenate([get(o) for o in results if get(o) is not None], axis=-1)


def region_test(cur, prev, units, gen, side="one", valid=True, n=10000):
    """Per region: neurons, monkeys, mean courses, and the bins where current is above previous and the
    reverse (sign-flip test, monkeys weighted equally, FDR 0.01 over the bins of a region). side 'one':
    one-tailed in each direction; 'two': one two-sided test, the sign giving the direction."""
    out = {}
    ok = np.isfinite(cur).all(0) & np.isfinite(prev).all(0) & valid
    reg, sub = units.region.values, units.subject.values
    kept = np.zeros(len(ok), bool)
    kept[ok] = fv.monkeys_kept(reg[ok], sub[ok])
    for r in REGIONS:
        m = kept & (reg == r)
        if not m.any():
            continue
        g = fv.by_monkey((cur - prev)[:, m].astype(np.float64), sub[m])
        obs, null = fv.signflip(g, gen, n)
        if side == "one":
            up = fv.fdr(fv.p_of(obs, null, "greater"))
            dn = fv.fdr(fv.p_of(obs, null, "less"))
        else:
            sig = fv.fdr(fv.p_of(obs, null, "two"))
            up, dn = sig & (obs > 0), sig & (obs < 0)
        out[r] = dict(n=int(m.sum()), monkeys=len(g), obs=obs, up=up, down=dn,
                      cur=fv.centre(fv.by_monkey(cur[:, m], sub[m])),
                      prev=fv.centre(fv.by_monkey(prev[:, m], sub[m])),
                      each={s: v.mean(-1) for s, v in g.items()})
    return out


def bins(mask, ts):
    """'-200 to -25' style summary of the significant bin centres."""
    t = np.asarray(ts)[mask]
    if not len(t):
        return "none"
    step = ts[1] - ts[0]
    cut = np.flatnonzero(np.diff(t) > step) + 1
    return ", ".join(f"{a[0]}" if len(a) == 1 else f"{a[0]} to {a[-1]}" for a in np.split(t, cut))


def by_region(vals, units, gen, stat=np.nanmean, n=1000, min_n=0):
    """Centre over neurons then monkeys and its bootstrap draws, per region. vals (..., n_unit)."""
    reg, sub = units.region.values, units.subject.values
    keep = fv.monkeys_kept(reg, sub)
    out = {}
    for r in REGIONS:
        m = keep & (reg == r)
        if m.sum() <= min_n:
            continue
        g = fv.by_monkey(vals[..., m], sub[m])
        out[r] = dict(n=int(m.sum()), monkeys=len(g), centre=fv.centre(g, stat), boot=fv.boot(g, gen, n, stat),
                      each={s: stat(v, axis=-1) for s, v in g.items()})
    return out


def ci(boot):
    return np.nanpercentile(boot, [2.5, 97.5], axis=0)


def corr_perm(gen, x, y, n=10000):
    x, y = (x - x.mean()) / x.std(), (y - y.mean()) / y.std()
    r = float((x * y).mean())
    null = np.concatenate([[(x[gen.permutation(len(x))] * y).mean()] for _ in range(n)])
    return r, max(float((null >= r).mean()), 1 / (n + 1))


def negative_latency(t, gen, n=1000):
    """Per region: neurons, mean latency, fraction below 0 (%), mean of the negative ones, with
    bootstrap 95% CIs (monkeys, then neurons)."""
    rows = []
    t = t[fv.monkeys_kept(t.region.values, t.subject.values)]
    for r in REGIONS:
        d = t[t.region == r]
        if not len(d):
            continue
        g = fv.by_monkey(d.lat.values, d.subject.values)
        neg = lambda v, axis=-1: 100 * np.mean(v < 0, axis=axis)
        row = dict(region=r, n=len(d), monkeys=len(g), mean=float(fv.centre(g)),
                   frac=np.mean([neg(v) for v in g.values()]), n_neg=int((d.lat < 0).sum()))
        b = fv.boot(g, gen, n)
        row["mean_ci"] = np.percentile(b, [2.5, 97.5]).round(1).tolist()
        ks, f, m = list(g), [], []
        for _ in range(n):
            v = [g[ks[k]][gen.integers(len(g[ks[k]]), size=len(g[ks[k]]))] for k in gen.integers(len(ks), size=len(ks))]
            f.append(np.mean([neg(x) for x in v]))
        row["frac_ci"] = np.percentile(f, [2.5, 97.5]).round(1).tolist()
        h = {s: v[v < 0] for s, v in g.items() if (v < 0).any()}
        if h:
            row["neg_mean"] = float(fv.centre(h))
            row["neg_ci"] = np.percentile(fv.boot(h, gen, n), [2.5, 97.5]).round(1).tolist()
        rows.append(row)
    return pd.DataFrame(rows).set_index("region")
