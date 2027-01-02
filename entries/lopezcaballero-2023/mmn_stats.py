"""The paper's tests (claims file, "Group tests"; Method, "Statistical analysis")."""
import numpy as np
from scipy import stats

from mmn_meg import PARCELS, TIMES, WINDOWS
from mmn_run import LABELS

DEV = ["pitch", "duration"]
SENSORS = ["all 306", "magnetometers"]
VALUES = ["|difference|", "difference of |x|", "normal"]
# O1 and O4 with the magnitude of the difference: the only combinations whose values are all positive
LOG_READINGS = [(0, 0, "a"), (0, 0, "b"), (1, 0, "a"), (1, 0, "b")]


def reading_name(r):
    return f"{SENSORS[r[0]]}, {VALUES[r[1]]}, log of the {'mean' if r[2] == 'a' else 'time course'}"


def window(d):
    lo, hi = WINDOWS[DEV[d]]
    return (TIMES >= lo - 1e-9) & (TIMES <= hi + 1e-9)


def column(d_parcel, hemi):
    return LABELS.index((hemi, d_parcel))


def raw_values(res, subs, d, parcel, a=0, b=0):
    """Mean dSPM over the window, participants x (left, right)."""
    j = [column(parcel, h) for h in "LR"]
    return np.array([res[s]["tc"][a, b, d][j][:, window(d)].mean(1) for s in subs], float)


def log_values(res, subs, d, parcel, reading=(0, 0, "a")):
    a, b, order = reading
    if order == "a":
        v = raw_values(res, subs, d, parcel, a, b)
        return np.log10(np.where(v > 0, v, np.nan))
    j = [column(parcel, h) for h in "LR"]
    x = np.array([res[s]["tc"][a, b, d][j][:, window(d)] for s in subs], float)
    return np.log10(np.where(x > 0, x, np.nan)).mean(2)


def ttest(x, y):
    """Student's t of x against y, two-sided, and d = t sqrt(1/n1 + 1/n2)."""
    t, p = stats.ttest_ind(x, y)
    return {"t": float(t), "df": len(x) + len(y) - 2, "p": float(p), "d": float(t * np.sqrt(1 / len(x) + 1 / len(y)))}


def d_interval(d, n1, n2):
    se = np.sqrt((n1 + n2) / (n1 * n2) + d ** 2 / (2 * (n1 + n2)))
    return d - 1.96 * se, d + 1.96 * se


def anova(x, y):
    """Repeated measures ANOVA, hemisphere (two levels) within and group between: with two levels the
    group effect is the t test on the mean over hemispheres, the interaction that on their difference."""
    out = {}
    for k, f in (("group", lambda v: v.mean(1)), ("interaction", lambda v: v[:, 0] - v[:, 1])):
        r = ttest(f(x), f(y))
        F = r["t"] ** 2
        out[k] = {"F": F, "df": r["df"], "p": r["p"], "eta2": F / (F + r["df"]), "sign": np.sign(r["t"])}
    return out


def bh(p):
    """Benjamini-Hochberg adjusted p values."""
    p = np.asarray(p, float)
    o = np.argsort(p)
    q = p[o] * len(p) / np.arange(1, len(p) + 1)
    out = np.empty(len(p))
    out[o] = np.minimum(np.minimum.accumulate(q[::-1])[::-1], 1)
    return out
