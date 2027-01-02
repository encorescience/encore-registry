"""Small plotting helpers (colours that color-blind readers can tell apart)."""
import numpy as np
import matplotlib.pyplot as plt
BLUE, ORANGE, GREEN, GREY = "#0072B2", "#E69F00", "#009E73", "#777777"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False, "font.size": 9})


def groups(ax, data, title, ylabel):
    """Box plot with every person's value; data: {label: values}."""
    v = [np.asarray(x)[np.isfinite(x)] for x in data.values()]
    ax.boxplot(v, showfliers=False, widths=0.5, medianprops=dict(color="k"))
    for i, (x, c) in enumerate(zip(v, (BLUE, ORANGE, GREEN, GREY))):
        ax.plot(i + 1 + np.linspace(-.18, .18, len(x)), x, "o", ms=3, color=c, alpha=.7)
    ax.set_xticks(range(1, len(v) + 1), [f"{k}\n(n={len(x)})" for k, x in zip(data, v)]); ax.set_title(title, fontsize=9); ax.set_ylabel(ylabel)


def scatter(ax, sets, title, xlabel, ylabel):
    """Residual scatter with fits; sets: {label: (x, y)}."""
    for (k, (x, y)), c in zip(sets.items(), (ORANGE, BLUE)):
        ax.plot(x, y, "o", ms=4, color=c, alpha=.8, label=k); b = np.polyfit(x, y, 1); u = np.array([x.min(), x.max()]); ax.plot(u, np.polyval(b, u), color=c)
    ax.set_title(title, fontsize=9); ax.set_xlabel(xlabel); ax.set_ylabel(ylabel); ax.legend(fontsize=7)
