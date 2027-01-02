"""Plot style and the two plots used more than once in the notebooks on OPENNEURO:ds006253."""

import matplotlib.pyplot as plt
import numpy as np

import metardk as m

# Blue, orange and aqua can be told apart by colour-blind readers; grey is for references.
BLUE, ORANGE, AQUA, GREY, INK = "#257de0", "#f47230", "#00b894", "#9a9a9a", "#191919"
plt.rcParams.update({
    "figure.constrained_layout.use": True, "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True,
    "grid.color": "#e8e8e8", "axes.axisbelow": True, "font.size": 9, "axes.titlesize": 10, "legend.frameon": False,
    "axes.edgecolor": "#888888", "lines.linewidth": 1.8})


def region_panels(curves, sign, title, paper=None, ylabel="Coefficient"):
    """One panel per region: coefficient over time. Dots are corrected points (p < 0.05) with the expected sign,
    crosses those with the opposite sign, the triangle is the peak, a dashed line the paper's peak latency.

    curves: [(panel title, curve of regions.region_curve, predictor number)]."""
    curves = [c for c in curves if c[1] is not None]
    fig, axes = plt.subplots(1, len(curves), figsize=(2.6 * len(curves) + 0.6, 2.7), squeeze=False)
    for ax, (name, r, j) in zip(axes[0], curves):
        q, b, T = m.bh(r["p"][:, j]), r["b"][:, j], 1000 * r["T"]
        ax.axhline(0, color=GREY, lw=1)
        ax.axvline(0, color=GREY, lw=1)
        ax.plot(T, b, color=BLUE)
        s, o = (q < 0.05) & (b * sign > 0), (q < 0.05) & (b * sign < 0)
        ax.plot(T[s], b[s], "o", color=ORANGE, ms=4, label="corrected p < 0.05")
        if o.any():
            ax.plot(T[o], b[o], "x", color=INK, ms=4, label="same, opposite sign")
        k = int(np.argmax(b * sign))
        ax.plot(T[k], b[k], "v" if sign < 0 else "^", color=INK, ms=7, label="peak")
        if paper and name.split(",")[0] in paper:
            ax.axvline(paper[name.split(",")[0]], color=AQUA, ls="--", lw=1.5, label="peak in the paper")
        ax.set_title(f"{name}\n{r['n_ch']} channels, {len(r['used'])} participants")
        ax.set_xlabel("Time (ms)")
    axes[0, 0].set_ylabel(ylabel)
    seen = {l: h for ax in axes[0] for h, l in zip(*ax.get_legend_handles_labels())}
    fig.legend(seen.values(), seen.keys(), loc="outside lower center", ncols=4)
    fig.suptitle(title)
    plt.show()


def null_hist(ax, null, observed, title, xlabel):
    """Counts under shuffling, with the observed count."""
    ax.hist(null, bins=np.arange(-0.5, max(null.max(), observed) + 1.5), color=GREY)
    ax.axvline(observed, color=ORANGE, lw=2.5)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Shuffles")
