"""Runs the steps of cordfmri, sct_t2, template and inference over all participants, in four processes."""
import itertools
import multiprocessing as mp
import zlib
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import cordfmri as cf
import inference as inf
import sct_t2
import template as tp

KEY = "hemmerling-2023"
SIZES = (14, 18, 22, 26)                       # Sample size and number of fMRI runs
N_PERM = 5000                                  # Group-level analysis
WORKERS = 4
DRAWS, DRAW_PERM = 20, 1000                    # random subsets (O4, reading b); fewer permutations for time


def seed(claim, k=0):
    """The registry's seed for a claim: crc32 of "<paper>/<claim>"."""
    return zlib.crc32(f"{KEY}/{claim}".encode()) + k


def pool(f, jobs, chunk=1):
    with ProcessPoolExecutor(WORKERS, mp_context=mp.get_context("fork")) as ex:
        return list(ex.map(f, jobs, chunksize=chunk))


def _t2(job):
    who, with_t2 = job
    mask = lambda s: cf.derived("label", s, "desc-spinalcord_mask.nii.gz")
    return who, sct_t2.t2_landmarks(cf.image, mask, tp.cord_centers, tp.distance_to_line, who, with_t2)


def landmarks(people):
    have = {p[:13] for p in cf.files() if p.endswith("_T2w.nii.gz")}
    return dict(pool(_t2, [(u, [s for s in (f"{u}/ses-01", f"{u}/ses-02") if s in have]) for u in people]))


def _scan(job):
    return cf.scan(*job)


def scans(names, mvc):
    cf.highpass_matrix()
    return dict(zip(names, pool(_scan, [(s, tuple(mvc.loc[s, ["right", "left"]])) for s in names])))


def _register(job):
    t2, both = job
    ref = t2["reference"]
    mov = next(s for s in both if s != ref)
    zr, centers = tp.cord_centers(both[ref]["cord"], both[ref]["affine"])
    fit = tp.fit_height(t2["sessions"][ref], centers)
    shift, x, curve = tp.align_sessions(both[ref], both[mov])
    zm = tp.cord_centers(both[mov]["cord"])[0]
    heights = {ref: fit["slices"], mov: np.polyval(np.polyfit(zr, fit["slices"], 2), zm + shift)}
    halves = [tp.align_sessions(both[ref], both[mov], take=slice(k, None, 2))[0] for k in (0, 1)]
    offsets = tp.disc_offsets(t2["sessions"][ref], fit)
    at_disc = tp.fit_height(t2["sessions"][ref], centers, lowest=tp.DISC_Z[8])      # the penalty of the first version
    return {"reference": ref, "other": mov, "fit": fit, "shift": shift, "shifts": x, "curve": curve, "halves": halves,
            "heights": heights, "label_heights": {s: tp.label_heights(h, fit) for s, h in heights.items()},
            "disc_offsets": offsets, "disc_heights": {s: tp.disc_heights(h, offsets) for s, h in heights.items()},
            "penalty_move": at_disc["slices"] - fit["slices"]}


def register(people, t2, sc):
    """Heights of every functional slice in the template. Only one session of each participant can be placed on its T2
    image (finding "shared header"); the other is aligned to it by image content."""
    tp._template_strip()
    light = lambda s: {k: sc[s][k] for k in ("cord", "affine", "mean")}
    jobs = [(t2[u], {s: light(s) for s in (f"{u}/ses-01", f"{u}/ses-02")}) for u in people]
    return dict(zip(people, pool(_register, jobs)))


class Group:
    """Subject maps in the template: maps[model, smoothed] is (26 participants, 2 sessions, right/left, voxels) over
    the group mask, the template cord voxels that every one of the 52 scans covers (M5, O6). shift moves every slice by
    so many template voxels (0.5 mm), up when positive; heights names the set of heights to use."""

    def __init__(self, people, sc, reg, models=cf.MODELS, shift=0, heights="heights"):
        ijk, _ = tp.grid()
        covered = np.zeros(len(ijk), int)
        maps = {(m, s): np.zeros((len(people), 2, 2, len(ijk)), np.float32) for m in models for s in (0, 1)}
        tsnr = np.zeros((2, len(ijk)))
        self.level = {k: np.zeros((len(people), 2)) for k in ("scaled", "scaled_cord")}
        for i, u in enumerate(people):
            for j in (0, 1):
                s = f"{u}/ses-0{j + 1}"
                r = sc[s]
                W, c = tp.warp_matrix(r["cord"], reg[u][heights][s] + shift, r["affine"])
                covered += c
                for k in maps:
                    maps[k][i, j] = (W @ r["maps"][k]).T
                tsnr += (W @ r["tsnr"]).T / (2 * len(people))
                self.level["scaled_cord"][i, j] = np.median(r["mean"][r["cord"]])
                lo, hi = np.percentile(r["mean"], [2, 98])     # FEAT: the median of the image above a 10% threshold
                self.level["scaled"][i, j] = np.median(r["mean"][r["mean"] > lo + 0.1 * (hi - lo)])
        keep = covered == 2 * len(people)
        self.people, self.covered, self.all_ijk, self.ijk = people, covered, ijk, ijk[keep]
        self.maps = {k: v[..., keep] for k, v in maps.items()}
        self.tsnr = tsnr[:, keep]
        self.roi = tp.regions(self.ijk)
        self.nbr = {k: inf.neighbors(self.ijk, k) for k in (6, 26)}

    def data(self, model, smooth, contrast, runs="both", who=None, scaled=None):
        m = self.maps[model, smooth]
        if scaled:                             # FEAT's grand-mean scaling: each run to a mean of 10000
            m = m / self.level[scaled][:, :, None, None] * 10000
        m = m if who is None else m[list(who)]
        m = {"both": lambda: m.mean(1), "s1": lambda: m[:, 0], "s2-s1": lambda: m[:, 1] - m[:, 0]}[runs]()
        return {"R": m[:, 0], "L": m[:, 1], "RL": m[:, 0] - m[:, 1]}[contrast]


GROUP = None                                   # set before the pool starts, so that the processes share it


def _job(j):
    Y = GROUP.data(j["model"], j["smooth"], j["contrast"], j.get("runs", "both"), j.get("who"), j.get("scaled"))
    Y = -Y if j.get("negate") else Y
    t, p = inf.randomise(Y, GROUP.nbr, j["tfce"], j["perm"], j["seed"], j["sides"])
    out = {"p": p.astype(np.float32)}
    if j["sides"] == 1:
        out = {"active": np.packbits(p[0] < 0.05), "n": int((p[0] < 0.05).sum())}
    return out | {"t": t.astype(np.float32) if j["sides"] == 2 else None, "tmin": float(t.min()), "tmax": float(t.max())}


def inference(group, jobs):
    """Run a list of maps; each job is a dict (model, smooth, contrast, runs, who, tfce, perm, seed, sides)."""
    global GROUP
    GROUP = group
    inf.randomise(group.data("ideal", 0, "R")[:, :200].astype(float), {6: np.full((200, 6), -1, np.int32)}, "3d", 2, 0)
    order = sorted(range(len(jobs)), key=lambda i: -jobs[i]["perm"] * jobs[i]["sides"] * (2 if jobs[i]["tfce"] == "2d" else 1))
    done = pool(_job, [jobs[i] for i in order])
    out = [None] * len(jobs)
    for i, r in zip(order, done):
        out[i] = r
    return out


def job(model, smooth, contrast, claim, runs="both", who=None, tfce="3d", k=0, perm=N_PERM, sides=1, **more):
    return dict(model=model, smooth=smooth, contrast=contrast, runs=runs, who=who, tfce=tfce, perm=perm,
                seed=seed(claim, k), sides=sides, **more)


def subsets():
    """The random nested subsets of O4, reading (b): each draw is an order of the 26; its first n are the sample. The
    generator is the second of the claim sample-size-increases-activation."""
    rng = np.random.default_rng(seed("sample-size-increases-activation", 1))
    return [rng.permutation(26) for _ in range(DRAWS)]


COMBOS = list(itertools.product(("ideal", "mvc"), ("R", "L")))
SEEDS = (0, 1000, 2000, 3000, 4000)


def sample_jobs():
    """Every map of Sample size and number of fMRI runs that is not one of the main maps: keys (model, contrast, smooth,
    runs, n, reading), reading being "3d"/"2d" with the first n participants and a seed offset, or ("draw", i)."""
    jobs, draws = {}, subsets()
    for (m, c), s, runs, n in itertools.product(COMBOS, (0, 1), ("both", "s1"), SIZES):
        claim = "sample-size-increases-activation" if runs == "both" else "second-run-increases-activation"
        who = tuple(range(n))
        for k in SEEDS:
            jobs[m, c, s, runs, n, "3d", k] = job(m, s, c, claim, runs, who, "3d", k)
        jobs[m, c, s, runs, n, "2d", 0] = job(m, s, c, claim, runs, who, "2d", 0)
        if n < 26:
            for i, order in enumerate(draws):
                jobs[m, c, s, runs, n, "draw", i] = job(m, s, c, claim, runs, tuple(order[:n]), "3d", 0, DRAW_PERM)
    return jobs


def main_jobs():
    """Keys (model, contrast, tfce, seed offset) for the main maps, both signs; contrast RL holds R > L (positive side)
    and L > R (negative side). Variants: the 15 s blocks, FSL's HRF, and images scaled to a mean of 10000 (FEAT's rule
    on the whole image, "scaled", or on the cord, "scaled_cord")."""
    a, u, h = "group-activation-hand-grasp", "unit-mvc-dice", "aih-minimal-effect"
    jobs = {}
    for m, c in itertools.product(("ideal", "mvc"), ("R", "L", "RL")):
        for k in SEEDS:
            jobs[m, c, "3d", k] = job(m, 0, c, a, k=k, sides=2)
        jobs[m, c, "2d", 0] = job(m, 0, c, a, tfce="2d", sides=2)
    for m, c in itertools.product(("ideal_15s", "ideal_fsl", "mvc_fsl"), ("R", "L", "RL")):
        jobs[m, c, "3d", 0] = job(m, 0, c, a, sides=2)
    for k, m, c in itertools.product(("scaled", "scaled_cord"), ("ideal", "mvc"), ("R", "L", "RL")):
        jobs[m, c, k, 0] = job(m, 0, c, a, sides=2, scaled=k)
    for m, c in itertools.product(("unit_a", "unit_b", "unit_c"), ("R", "L")):
        jobs[m, c, "scaled", 0] = job(m, 0, c, u, sides=2, scaled="scaled")
    for m, c in itertools.product(("unit_a", "unit_b", "unit_c"), ("R", "L")):
        for k in SEEDS:
            jobs[m, c, "3d", k] = job(m, 0, c, u, k=k, sides=2)
        jobs[m, c, "2d", 0] = job(m, 0, c, u, tfce="2d", sides=2)
    for m, c in COMBOS:
        for k in SEEDS:
            jobs["aih", m, c, "3d", k] = job(m, 0, c, h, "s2-s1", k=k, sides=2)
        jobs["aih", m, c, "2d", 0] = job(m, 0, c, h, "s2-s1", tfce="2d", sides=2)
    return jobs


def height_jobs():
    """The maps that are made again on a Group with other slice heights: the main maps, and for the sample-size claim the
    Ideal L > 0 maps of the first 14 participants and, smoothed, of all 26. Keys as in main_jobs and sample_jobs."""
    a, n = "group-activation-hand-grasp", "sample-size-increases-activation"
    jobs = {(m, c, "3d", 0): job(m, 0, c, a, sides=2) for m in ("ideal", "mvc") for c in ("R", "L", "RL")}
    for s, size in ((0, 14), (1, 14), (1, 26)):
        jobs["ideal", "L", s, "both", size, "3d", 0] = job("ideal", s, "L", n, "both", tuple(range(size)))
    return jobs


def left_out_jobs():
    """Deactivation in %MVC L < 0 with each participant left out in turn."""
    return {i: job("mvc", 0, "L", "no-deactivation", who=tuple(j for j in range(26) if j != i), negate=True) for i in range(26)}
