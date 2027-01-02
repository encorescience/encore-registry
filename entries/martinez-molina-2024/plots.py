"""Small plotting helpers shared by the notebooks. Colours: the first three stay apart for color-blind readers."""
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import LinearSegmentedColormap

BLUE, ORANGE, AQUA, GREY, INK = "#257de0", "#f47230", "#00b894", "#b5b5b5", "#191919"
DIV = LinearSegmentedColormap.from_list("div", [BLUE, "#eeeeee", ORANGE])
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#999999", "font.size": 9,
                     "axes.titlesize": 9.5, "axes.titlelocation": "left", "legend.frameon": False, "figure.constrained_layout.use": True})


def differences(ax, results, paper=None, tol=None, ylabel=""):
    """One dot per participant or session for each reading, with the mean, its 95% interval and the paper's value."""
    rng = np.random.default_rng(0)                     # places the dots sideways only
    if paper is not None:
        if tol is not None:
            ax.axhspan(paper - tol, paper + tol, color=AQUA, alpha=.15, lw=0, label="paper's value and tolerance")
        ax.axhline(paper, color=AQUA, lw=2)
    ax.axhline(0, color="#999999", lw=.8)
    for i, r in enumerate(results.values()):
        ax.scatter(i + rng.uniform(-.17, .17, len(r["x"])), r["x"], s=16, color=BLUE, alpha=.55, lw=0, label="one unit" if i == 0 else None)
        ax.errorbar(i + .3, r["mean"], yerr=[[r["mean"] - r["lo"]], [r["hi"] - r["mean"]]], fmt="o", color=INK, ms=6, lw=2, label="mean, 95% CI" if i == 0 else None)
    ax.set_xticks(range(len(results)), [f"{k}\np = {r['p']:.2g}" for k, r in results.items()])
    ax.set_ylabel(ylabel)
    ax.legend(fontsize=7.5)


def intervals(ax, rows, xlabel="", null=0.0):
    """rows: (label, mean, low, high, paper value or None, tolerance or None), drawn from the top."""
    for i, (lab, m, lo, hi, pv, tol) in enumerate(rows):
        if pv is not None:
            ax.barh(i, 2 * (tol or 0), left=pv - (tol or 0), height=.62, color=AQUA, alpha=.18, lw=0, label="paper's value and tolerance" if i == 0 else None)
            ax.plot([pv, pv], [i - .31, i + .31], color=AQUA, lw=2)
        ax.plot([lo, hi], [i, i], color=BLUE, lw=2)
        ax.plot(m, i, "o", color=BLUE, ms=6, label="this attempt, mean and 95% interval" if i == 0 else None)
    ax.axvline(null, color="#999999", lw=.8)
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.set_ylim(len(rows) - .4, -.6)
    ax.set_xlabel(xlabel)
    ax.legend(fontsize=7.5)
