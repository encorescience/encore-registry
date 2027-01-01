"""The three simulated models of Mazor et al. (2020), Appendices 9 to 11 and simulation/simulations.mlx.

Each returns, for 35 simulated participants, the linear and quadratic coefficients (M10) of the model's quantity
against six levels of confidence, for the responses yes, no, clockwise and anticlockwise. The Appendices give the
values; what they leave to the code (six equal-count bins, taken separately for yes and no, 200 trials per task) is
as the claims' criteria say.
"""
import numpy as np
from scipy.stats import norm

from detconf import quadratic

PEOPLE, TRIALS, BLOCK = 35, 200, 40


def level(x):
    """Six equal-count levels (MATLAB's prctile and discretize)."""
    edges = np.percentile(x, 100 / 6 * np.arange(7), method="hazen")
    return np.clip(np.searchsorted(edges, x, side="right"), 1, 6)


def curve(value, conf, which):
    with np.errstate(all="ignore"):
        return [np.nanmean(value[which & (conf == k)]) if np.any(which & (conf == k) & ~np.isnan(value)) else np.nan
                for k in range(1, 7)]


def coefficients(value_det, conf_det, yes, value_dis, conf_dis, cw):
    return [quadratic(curve(*a)) for a in ((value_det, conf_det, yes), (value_det, conf_det, ~yes),
                                           (value_dis, conf_dis, cw), (value_dis, conf_dis, ~cw))]


def split_levels(x_yes, x_no, yes):
    conf = np.empty(len(yes), int)
    conf[yes], conf[~yes] = level(x_yes[yes]), level(x_no[~yes])
    return conf


def llr(x, m1, s1, m0, s0):
    return norm.logpdf(x, m1, s1) - norm.logpdf(x, m0, s0)


def static(rng, signal_sd=2.0):
    """Appendix 9. The quantity is the absolute log likelihood ratio."""
    out = []
    for _ in range(PEOPLE):
        x = rng.normal(rng.integers(0, 2, TRIALS) - .5, 1)
        cw = x > 0
        s = rng.integers(0, 2, TRIALS)
        y = rng.normal(1.3 * s, np.where(s == 1, signal_sd, 1))
        c = np.median(y)
        yes = y > c
        out.append(coefficients(np.abs(llr(y, 1.3, signal_sd, 0, 1)), split_levels(y - c, c - y, yes), yes,
                                np.abs(llr(x, .5, 1, -.5, 1)), level(np.abs(x)), cw))
    return np.array(out)


GRID = np.arange(500, -501, -1) / 100


def criterion(a, b, rule):
    """Where the two estimated distributions are equally likely. "rightmost" is the right-hand crossing (Appendix 10),
    "minimum" the grid point of the smallest absolute ratio (the code)."""
    v = llr(GRID, a.mean(), a.std(ddof=1), b.mean(), b.std(ddof=1))
    if rule == "rightmost":
        i = np.flatnonzero(np.diff(np.sign(v)) != 0)
        if len(i):
            return GRID[i[0]]
    return GRID[np.abs(v).argmin()]


def _follow(rng, x, first1, first0, rule):
    """Criterion shifts, ratios and responses when beliefs rest on the last five samples given each label."""
    a, b = list(first1), list(first0)
    n = len(x)
    c, ratio, resp = np.empty(n), np.empty(n), np.empty(n, bool)
    for i in range(n):
        a5, b5 = np.array(a[-5:]), np.array(b[-5:])
        ratio[i] = llr(x[i], a5.mean(), a5.std(ddof=1), b5.mean(), b5.std(ddof=1))
        c[i] = criterion(a5, b5, rule)
        resp[i] = x[i] > c[i]
        (a if resp[i] else b).append(x[i])
    shift = np.full(n, np.nan)
    shift[:-1] = np.abs(np.diff(c))
    shift[BLOCK - 1::BLOCK] = np.nan                     # no shift is counted across blocks
    return shift, ratio, resp


def dynamic(rng, sds=(2.0, 1.0), start=(1.3, 2.0), rule="rightmost", signed=False):
    """Appendix 10. The quantity is the shift of the criterion after the trial."""
    out = []
    for _ in range(PEOPLE):
        x = rng.normal(rng.integers(0, 2, TRIALS) - .5, 1)
        dis = _follow(rng, x, rng.normal(.5, 1, 5), rng.normal(-.5, 1, 5), rule)
        s = rng.integers(0, 2, TRIALS)
        y = rng.normal(1.3 * s, np.where(s == 1, *sds))
        det = _follow(rng, y, rng.normal(*start, 5), rng.normal(0, 1, 5), rule)
        yes = det[2]
        conf = split_levels(det[1], -det[1], yes) if signed else split_levels(np.abs(det[1]), np.abs(det[1]), yes)
        out.append(coefficients(det[0], conf, yes, dis[0], level(np.abs(dis[1])), dis[2]))
    return np.array(out)


def attention(rng, dis_means=(.5, 2.0)):
    """Appendix 11. The quantity is onTask, the belief that one was attending."""
    def mix(on, x, low, high):
        return np.log(on * norm.pdf(x, high) + (1 - on) * norm.pdf(x, low))
    out = []
    for _ in range(PEOPLE):
        res = []
        for task in ("discrimination", "detection"):
            on_state = rng.integers(0, 2, TRIALS)
            on = rng.beta(1 + on_state, 2 - on_state)
            s = rng.integers(0, 2, TRIALS)
            low, high = dis_means if task == "discrimination" else (.5, 2.0)
            size = np.where(on_state == 1, high, low)
            if task == "discrimination":
                x = rng.normal(np.where(s == 1, size, -size), 1)
                r = mix(on, x, low, high) - mix(on, x, -low, -high)
                res += [on, level(np.abs(r)), r > 0]
            else:
                x = rng.normal(np.where(s == 1, size, 0), 1)
                r = mix(on, x, low, high) - norm.logpdf(x)
                res += [on, split_levels(np.abs(r), np.abs(r), r > 0), r > 0]
        out.append(coefficients(*res[3:], *res[:3]))
    return np.array(out)
