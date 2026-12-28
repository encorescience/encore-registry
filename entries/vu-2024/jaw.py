"""Jaw movement after optogenetic stimulation, as the paper's code computes it (barJawMov.m,
barJawMov_singleFib.m and their functions combineData_stim, getStimTimes, alignDataToIdx and
getBootstrap; Zenodo doi:10.5281/zenodo.10272874, Fig07.zip and SuppFig07.zip). Used for
fig7d-ventral-not-dorsal-jaw and fig7ef-single-ventral-fiber, whose data dandiset 001084
(version 0.261211.1238) does not hold.

Every parameter below is the code's. The Methods state the same jaw velocity, the same likelihood
threshold ("greater than 0.99") and the same marker (front lower jaw)."""

import csv
import io

import numpy as np

import zenodo

LIKELIHOOD = 0.99      # combineData_stim: frames below are taken as covered by a paw
MERGE, PAD = 10, 5     # combineData_stim: paw periods up to 10 frames apart are joined, then widened by 5 frames
ARTEFACT = 0.4         # getStimTimes: Fc of the stimulated fiber above which the laser is on
SEPARATION = 4.0       # getStimTimes: stimulations closer than this (s) are dropped
WINDOW = 5.0           # barJawMov: seconds before and after the stimulation


def folders(archive, prefix):
    """{session folder: its files} for the folders of an archive whose path starts with `prefix`."""
    out = {}
    for m in zenodo.directory(archive):
        if m.startswith(prefix):
            out.setdefault(m.rsplit("/", 1)[0], []).append(m)
    return dict(sorted(out.items()))


def session(archive, files, fiber=None):
    """One session: jaw velocity (px/s) with paw periods blanked, and the stimulation onsets (frames).
    `fiber` is the stimulated fiber (from 1); without it the first fiber of stimFibers.mat is used."""
    pick = lambda text: next((f for f in files if text in f.rsplit("/", 1)[1]), None)
    behaviour = zenodo.mat(zenodo.read(archive, pick("movie1.mat")), ["timestamp", "squareSwitch"])
    fs = 1 / np.nanmean(np.diff(np.asarray(behaviour["timestamp"], float)))
    switch = np.asarray(behaviour["squareSwitch"], float)
    if fiber is None:
        fiber = int(np.atleast_1d(zenodo.mat(zenodo.read(archive, pick("stimFibers.mat")))["stimFibers"])[0])
    fc = zenodo.mat(zenodo.read(archive, pick("ROIs")), ["Fc"])["Fc"][:, fiber - 1]
    rows = list(csv.reader(io.StringIO(zenodo.read(archive, pick("_JawModel_")).decode())))
    column = {(a, b): i for i, (a, b) in enumerate(zip(rows[1], rows[2]))}
    marker = np.full((len(switch), 3), np.nan)
    table = np.array(rows[3:], float)
    k = [column["lower_jaw_front", c] for c in ("x", "y", "likelihood")]
    n = min(len(table), len(marker))
    marker[:n] = table[:n, k]
    velocity = np.r_[0, np.hypot(np.diff(marker[:, 0]), np.diff(marker[:, 1])) * fs]
    paw = marker[:, 2] < LIKELIHOOD
    velocity, periods = blank(velocity, paw)
    return dict(velocity=velocity, onsets=stimulations(fc, switch, fs), fs=fs, frames=len(switch), video=len(table),
                paw=paw.mean(), starts_covered=bool(paw[0]), fiber=fiber, plain=np.where(paw, np.nan, np.r_[
                    0, np.hypot(np.diff(marker[:, 0]), np.diff(marker[:, 1])) * fs]))


def blank(velocity, paw):
    d = np.diff(paw.astype(int))
    start, end = np.flatnonzero(d == 1), np.flatnonzero(d == -1)
    if len(start) > len(end):
        end = np.r_[end, len(paw) - 1]
    joined = np.flatnonzero(start[1:] - end[:len(start) - 1] <= MERGE)
    start, end = np.delete(start, joined + 1), np.delete(end, joined)
    out = velocity.copy()
    for a, b in zip(start, end):
        out[max(a - PAD, 0):b + PAD + 1] = np.nan
    return out, len(start)


def stimulations(fc, switch, fs):
    on = np.flatnonzero(np.diff((fc > ARTEFACT).astype(int)) == 1) + 1
    if len(on) > 1:
        gap = np.diff(on) < round(SEPARATION * fs)
        on = on[~(np.r_[gap, False] | np.r_[False, gap])]
    trigger = np.flatnonzero(np.diff(switch) == 1) + 1
    return np.array([i for i in on if len(trigger) and np.abs(i - trigger).min() < 3], int)


def join(sessions, key="velocity"):
    """Sessions of one condition, concatenated as the code does: velocity, onsets, frame rate."""
    offset = np.cumsum([0] + [s["frames"] for s in sessions])
    return (np.concatenate([s[key] for s in sessions]),
            np.concatenate([s["onsets"] + o for s, o in zip(sessions, offset)]).astype(int), sessions[0]["fs"])


def change_index(velocity, onsets, fs, complete=True):
    """(post - pre) / (pre + post) per stimulation over 5 s each side. As in the code, a trial with a
    blanked frame has no index (complete=True); otherwise blanked frames are left out of the means."""
    w = round(WINDOW * fs)
    onsets = onsets[(onsets - w >= 0) & (onsets + w < len(velocity))]
    if complete:                                           # sums of the blanked trace are NaN where a frame is
        good = np.r_[0, np.cumsum(np.isnan(velocity))]
        total = np.r_[0, np.cumsum(np.nan_to_num(velocity))]
        pre, post = (total[onsets] - total[onsets - w]) / w, (total[onsets + w + 1] - total[onsets + 1]) / w
        bad = (good[onsets] - good[onsets - w] + good[onsets + w + 1] - good[onsets + 1]) > 0
        out = (post - pre) / (pre + post)
        out[bad] = np.nan
        return out
    x = velocity[onsets[:, None] + np.arange(-w, w + 1)]
    pre, post = np.nanmean(x[:, :w], 1), np.nanmean(x[:, w + 1:], 1)
    return (post - pre) / (pre + post)


def bootstrap(velocity, n_trials, fs, rng, n=10000):
    """Mean change index of n sets of random times, 5 s or more from either end (getBootstrap)."""
    at = rng.integers(0, len(velocity) - round(10 * fs), (n, n_trials)) + round(5 * fs)
    index = np.full(at.shape, np.nan)
    w = round(WINDOW * fs)
    inside = (at - w >= 0) & (at + w < len(velocity))
    index[inside] = change_index(velocity, at[inside], fs)
    return np.nanmean(index, 1)


def bootstrap_p(velocity, n_trials, fs, mean, rng, n=5_000_000, block=100_000):
    """The null of `bootstrap` with many more draws, for a p near the threshold: the share of null means
    above `mean`, and the share at least as far from 0 on either side. The change index of every possible
    time is computed once and looked up."""
    w = round(WINDOW * fs)
    at_all = np.arange(w, len(velocity) - w)
    index = np.full(len(velocity), np.nan)
    index[at_all] = change_index(velocity, at_all, fs)
    above = beyond = 0
    for _ in range(n // block):
        at = rng.integers(0, len(velocity) - round(10 * fs), (block, n_trials)) + round(5 * fs)
        null = np.nanmean(index[at], 1)
        above += (null > mean).sum()
        beyond += (np.abs(null) >= abs(mean)).sum()
    return above / n, beyond / n
