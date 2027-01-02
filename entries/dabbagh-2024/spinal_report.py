"""Masks by segment, group tests, reliability measures, tables and plots shared by the notebooks of this entry.

Everything here follows claims/dabbagh-2024.yaml (MASKS, GROUP TEST, ICC). The C6 mask has two readings: PAM50 slices
819 to 849 (the claims file, from 02_Masks.sh) and 819 to 848, which gives the mask sizes printed in the Methods (502,
719, 5888, 6671) to within one voxel. Both are run; the second is the main one.
"""
import multiprocessing
import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import spinal_bold as sb
import spinal_data as sd

C6 = {"819-848": (819, 848), "819-849": (819, 849)}
MAIN = "819-848"
REPEATS = (0, 1000, 2000, 3000, 4000)                     # the protocol's five seeds
# Readings every BOLD claim is judged under: what goes in front of a map's name, and the C6 slices.
VARIANTS = {"main": ("", MAIN), "C6 as 819-849": ("", "819-849"), "outliers at 2 SD": ("sd2_", MAIN),
            "3 SD without zeros": ("nz_", MAIN), "4th disc as C4/C5": ("c45_", MAIN)}
# Left out in a check of every BOLD claim: in two slices of C6 on Day 2 the outline found does not follow the cord. The
# registration takes the outline of such slices from their neighbours (spinal_bold.warp).
DOUBTFUL, CHECK = "37", "without sub-37"
MEASURES = ("peak", "top 10%", "average")
BLUE, ORANGE, GREY, GREEN = "#0072B2", "#D55E00", "#888888", "#009E73"


def rng(claim, extra=0):
    return np.random.default_rng(zlib.crc32(f"dabbagh-2024/{claim}".encode()) + extra)


def coordinates():
    """PAM50 x, y, z of the stored voxels."""
    return np.argwhere(sb.voxels()).T + np.array([0, 0, sb.Z0])[:, None]


def mask(name, segment=None, c6=MAIN):
    """A mask of spinal_bold.masks() over the stored voxels, cut to a segment."""
    inside = sb.masks()[name][sb.voxels()]
    if segment:
        low, high = C6[c6] if segment == "C6" else sb.SEGMENTS[segment]
        z = coordinates()[2]
        inside = inside & (z >= low) & (z <= high)
    return inside


def measures(maps, inside):
    """Peak, mean of the voxels at or above the 90th percentile, and mean, per participant (05_StatsinPy.py)."""
    part = np.asarray(maps)[:, inside].astype(float)
    top = [row[row >= np.quantile(row, 0.9)].mean() for row in part]
    return {"peak": part.max(1), "top 10%": np.array(top), "average": part.mean(1)}


def iccs(day1, day2, inside):
    a, b = measures(day1, inside), measures(day2, inside)
    return {k: sd.icc31(a[k], b[k])["icc"] for k in MEASURES}


def within(value, paper, tolerance):
    return bool(abs(value - paper) <= tolerance + 1e-9)


def table(rows):
    """Rows of (quantity, measured, paper, tolerance)."""
    print(f"{'quantity':58s} {'measured':>9s} {'paper':>8s} {'tol.':>7s}  within")
    for name, value, paper, tolerance in rows:
        print(f"{name:58s} {value:9.3f} {paper:8.3f} {tolerance:7.3f}  {within(value, paper, tolerance)}")


def forest(ax, rows, title):
    """Measured values (points) against the paper's (diamonds) with their tolerance (bars)."""
    for i, (name, value, paper, tolerance) in enumerate(rows):
        ax.plot([paper - tolerance, paper + tolerance], [i, i], color=GREY, lw=5, alpha=0.4, solid_capstyle="butt")
        ax.plot(paper, i, "D", color=GREY, ms=5)
        ax.plot(value, i, "o", color=ORANGE, ms=6)
    ax.plot([], [], "D", color=GREY, label="paper, bar: tolerance")
    ax.plot([], [], "o", color=ORANGE, label="here")
    ax.set_yticks(range(len(rows)), [r[0] for r in rows], fontsize=7)
    ax.set_ylim(len(rows) - 0.4, -0.6)
    ax.set_title(title, fontsize=9)
    ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=2)


def days(ax, a, b, title, unit):
    """One point per participant, Day 1 against Day 2."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    low, high = np.nanmin([a, b]), np.nanmax([a, b])
    ax.plot([low, high], [low, high], color=GREY, lw=1)
    ax.plot(a, b, "o", ms=4, color=BLUE, alpha=0.7)
    ax.set(xlabel=f"Day 1 ({unit})", ylabel=f"Day 2 ({unit})")
    ax.set_title(title, fontsize=9)


def _side(values, inside, reduce, empty):
    """Values of the voxels of a mask seen from the side: `reduce` over x for each y (columns) and z (rows)."""
    _, y, z = coordinates()[:, inside]
    image = np.full((z.max() - z.min() + 1, y.max() - y.min() + 1), empty)
    for row, column in set(zip(z - z.min(), y - y.min())):
        image[row, column] = reduce(values[(z - z.min() == row) & (y - y.min() == column)])
    return image, (y.min() - .5, y.max() + .5, z.min() - .5, z.max() + .5)


def _border(ax, on, extent, **style):
    """Lines around the cells of a side view that are True."""
    from matplotlib.collections import LineCollection
    full, lines = np.pad(on, 1), []
    x0, z0 = extent[0], extent[2]
    for i, k in np.argwhere(on):
        x, z = x0 + k, z0 + i
        for (di, dk), line in {(0, -1): ((x, z), (x, z + 1)), (0, 1): ((x + 1, z), (x + 1, z + 1)),
                               (-1, 0): ((x, z), (x + 1, z)), (1, 0): ((x, z + 1), (x + 1, z + 1))}.items():
            if not full[i + 1 + di, k + 1 + dk]:
                lines.append(line)
    ax.add_collection(LineCollection(lines, **style))


def group_map(ax, panels, inside, title, limits=(0.05,)):
    """-log10 p of a group test seen from the side: the smallest p over x, for each y and z. Lines surround the places with
    a voxel below each of `limits`."""
    handle = None
    for i, (name, p) in enumerate(panels):
        image, extent = _side(p, inside, np.min, np.nan)
        handle = ax[i].imshow(-np.log10(image), origin="lower", extent=extent, vmin=0, vmax=3.7, cmap="viridis", aspect="auto")
        for limit, color in zip(limits, (ORANGE, "w")):
            with np.errstate(invalid="ignore"):
                _border(ax[i], image < limit, extent, colors=color, linewidths=2)
            ax[i].plot([], [], color=color, lw=2, label=f"p < {limit}: {int((p < limit).sum())} voxels")
        ax[i].set_title(f"{name}: smallest p {p.min():.4f}", fontsize=8)
        ax[i].set(xlabel="PAM50 y (dorsal to the left)", ylabel="PAM50 z (rostral up)")
        ax[i].legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, facecolor="#999999")
    ax[0].figure.colorbar(handle, ax=list(ax), label="-log10 p")
    ax[0].figure.suptitle(title, fontsize=9)


def overlap_map(ax, one, two, inside, title):
    """Active voxels of two days seen from the side. Each place (y and z, all x) says what it holds, so no day hides the other."""
    from matplotlib.colors import ListedColormap
    parts = [("no active voxel", "#dddddd"), ("Day 1 only", BLUE), ("Day 2 only", ORANGE), ("both days, in different voxels", "#CC79A7"), ("a voxel active on both days", "k")]
    each, extent = _side(one * 1 + two * 2, inside, lambda v: 4 if (v == 3).any() else 3 if (v == 1).any() and (v == 2).any() else v.max(), np.nan)
    ax.imshow(each, origin="lower", extent=extent, vmin=-0.5, vmax=4.5, cmap=ListedColormap([c for _, c in parts]), aspect="auto")
    for label, color in parts:
        ax.plot([], [], "s", color=color, label=label)
    ax.set(xlabel="PAM50 y (dorsal to the left)", ylabel="PAM50 z (rostral up)")
    ax.set_title(f"{title}\nvoxels: Day 1 {int(one.sum())}, Day 2 {int(two.sum())}, on both days {int((one & two).sum())}", fontsize=8)
    ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=2)


def five(claim, maps, inside):
    """The group test under the five seeds: a list of (t, uncorrected p, corrected p). `maps`: one array."""
    return [sb.group_test(np.asarray(maps)[:, inside], rng(claim, extra)) for extra in REPEATS]


def _one(job):
    return sb.uncorrected(*job)


def many(jobs, workers=4):
    """sb.uncorrected for several (maps, generator) pairs, in parallel processes."""
    with ProcessPoolExecutor(workers, mp_context=multiprocessing.get_context("fork")) as pool:
        return list(pool.map(_one, jobs))
