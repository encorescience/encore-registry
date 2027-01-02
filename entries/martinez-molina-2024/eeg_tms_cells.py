"""EEG analysis of the TMS sessions, as notebook cells in the percent format (jupytext). NOT RUN TO THE END.

Its run was stopped for time, so the EEG claims are blocked and entry.yaml lists no EEG notebook. To run it, turn it into
a notebook (jupytext --to ipynb) and list that in entry.yaml. Cells tagged claim:<id> hold the test of each claim."""

# %% [markdown]
# # Martinez-Molina et al. (2024): EEG of the TMS sessions
#
# **Paper.** Martinez-Molina MP, Valdebenito-Oyarzo G, Soto-Icaza P, Zamorano F, Figueroa-Vargas A, Carvajal-Paredes P, Stecher X, Salinas C, Valero-Cabré A, Polania R, Billeke P (2024). Lateral prefrontal theta oscillations causally drive a computational mechanism underlying conflict expectation and adaptation. *Nature Communications*. [doi:10.1038/s41467-024-54244-8](https://doi.org/10.1038/s41467-024-54244-8). The claims file `claims/martinez-molina-2024.yaml` was written from the version of record in PubMed Central (PMC11564697), its supplement and its code.
#
# **Dataset.** [OpenNeuro ds005571](https://openneuro.org/datasets/ds005571/versions/1.0.1), snapshot 1.0.1 ([doi:10.18112/openneuro.ds005571.v1.0.1](https://doi.org/10.18112/openneuro.ds005571.v1.0.1)), the most recent published one. The paper cites 1.0.0. The two hold the same 641 files and differ only in `CHANGES` and `dataset_description.json`, so every result holds for both. Files are read at the address the snapshot gives for each, which names one version of the file.
#
# **Outside data.** The paper's behavioural tables and code, Zenodo [10.5281/zenodo.13919426](https://doi.org/10.5281/zenodo.13919426) (commit 64662a1ce415015ba73f51a576e87b0f6e5eae2e).
#
# This notebook is prepared for the electrode-level EEG claims of Experiment 3. Its full run, expected to take about 20 minutes, was stopped when the time of the author run ended. A later run can list and execute it.
#
# | Claim | Data | Status |
# |---|---|---|
# | fig4a-theta-tms-over-sham | dataset | blocked, `too_large`: the run was stopped for time |
# | fig4b-theta-over-arrhythmic-trend | dataset | blocked, `too_large`: the run was stopped for time |
# | fig4c-theta-sfg-over-ifj | dataset | blocked, `too_large`: the run was stopped for time |
# | fig5a-expectation-theta | dataset | blocked, `too_large`: the run was stopped for time |
# | fig5b-expectation-pac | dataset | blocked, `too_large`: the run was stopped for time |
# | fig5c-theta-tms-expectation-power | dataset | blocked, `too_large`: the run was stopped for time |
# | fig5d-theta-tms-expectation-sfg-over-ifj | dataset | blocked, `too_large`: the run was stopped for time |
# | tms-no-pac-modulation | dataset | blocked, `too_large`: the run was stopped for time |
# | fig4a-source-right-lateral-pfc | dataset | blocked, `data_unreadable`: the T1 and T2 images cannot be read |
# | fig4-conjunction-near-fmri-site | dataset | blocked, `data_unreadable`: the T1 and T2 images cannot be read |
# | fig5a-source-right-lateral-pfc | dataset | blocked, `data_unreadable`: the T1 and T2 images cannot be read |
# | fig5cd-alpha-right-frontolateral-source | dataset | blocked, `data_unreadable`: the T1 and T2 images cannot be read |

# %%
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
import time
import warnings
import zlib

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

import behaviour as B
import data
import ddm
import eeg
import plots

warnings.filterwarnings("ignore")
pd.set_option("display.width", 220)
pd.set_option("display.max_rows", 100)


def seed(claim, k=0):
    return zlib.crc32(f"martinez-molina-2024/{claim}".encode()) + 1000 * k


tms = data.tms().sort_values(["sub", "site", "onset"], kind="stable").reset_index(drop=True)
tms["go"], tms["block"] = tms.value == data.GO, tms.site
tms = B.gng_table(tms)

# %% [markdown]
# ## Data check

# %% tags=["sanity"]
import re
rows = []
for s, t in data.sessions():
    h = data.read(f"{s}/eeg/{s}_task-{data.NAMES[t]}_eeg.vhdr").decode("utf8", "replace")
    g = tms[(tms["sub"] == s) & (tms.site == t)]
    rows.append(dict(sub=s, site=t, channels=int(re.search(r"NumberOfChannels=(\d+)", h)[1]), Hz=1e6 / float(re.search(r"SamplingInterval=(\d+)", h)[1]), fmt=re.search(r"BinaryFormat=(\w+)", h)[1],
                     unit=",".join(sorted({m.split(",")[2] + " " + m.split(",")[3] for m in re.findall(r"^Ch\d+=(.*)$", h, re.M)})), minutes=g.samples.iloc[0] / data.SFREQ / 60, runs=g.run.nunique(), stimuli=len(g), recorded=int(g.recorded.sum()),
                     first_pulse_s=g.first_pulse.min()))
h = pd.DataFrame(rows)
print(h.round(1).to_string(index=False))
print(f"{len(h)} sessions, {h['sub'].nunique()} participants, {(h.groupby('sub').size() == 2).sum()} with both sites; the paper: 24 participants, two sessions each, 64 channels, 5000 Hz")
print(f"stimuli whose EEG marker lies more than 2 ms away: {(tms.marker_gap[tms.recorded] > 10).sum()} of {tms.recorded.sum()}")

# %% [markdown]
# ### Findings about the data shown in this notebook

# %% tags=["finding-electrodes"]
# Channel names and electrode positions; no plot: names and file counts show it
names = {k: eeg.channel_names(*k) for k in data.sessions()}
odd = {k: [c for c in v if c.strip().isdigit()] for k, v in names.items()}
print("channels named by a number only:", pd.Series([",".join(v) for v in odd.values()]).value_counts().to_dict(), "sessions")
print("FCz, the recording reference of the paper, among the channels:", sum("FCz" in v for v in names.values()), "sessions")
pos = sorted(f for f in data.files() if f.endswith("_electrodes.tsv"))
print(f"electrode positions are given for {len(pos)} of {len(names)} sessions:", [p.split("/")[-1] for p in pos])

# %% [markdown]
# ## First level
#
# The analysis follows the claims file (EEG-POST, EEG-GO, CLUSTER). The docstring of `eeg.py` lists what comes from the paper and the rules that stand in for the paper's manual steps. Expectation is Ex of M3(seq) with the learning rates of the TMS fit, sampled with the seed used in `behaviour_msit_tms.ipynb`. The choices that the paper leaves open are run as readings: the reference (E7, average or mastoids), where clusters are formed (E2, chart of ten frontal electrodes, or all electrodes), the statistic (E3, z or log p) and how sessions are pooled (E5). A further variant takes the TMS condition from the delivered pulses.
#
# The main reading is the chart (Figures 4 and 5 show it, and the claims file judges fig4b on it) with the average reference, the usual choice where source analysis and scalp maps follow, as in the paper. It uses 5000 permutations under five seeds. The null models of the first level are drawn once. Tests over all electrodes use 400 permutations.

# %%
t0 = time.time()
ST = "fig3d-tms-expectation-slows-rt"                          # the learning rates of the TMS fit, as in behaviour_msit_tms.ipynb
mf = B.tms_model(B.fifth_runs(tms))
alpha = B.alpha_mode(mf, ddm.run({0: (mf, seed(ST), B.TMS_START)}, draws=800, tune=600)[0])
tms["ex"] = B.expectation(tms, alpha)
base = seed("fig4a-theta-tms-over-sham")
R = eeg.run([(s, t, g.reset_index(drop=True), base + i) for i, ((s, t), g) in enumerate(tms.groupby(["sub", "site"]))])
info = pd.DataFrame([r["info"] for r in R])
info["bad"] = info.bad.map(" ".join)
print(info.rename(columns={"eye": "eye components", "tms": "TMS components", "post": "runs kept", "go": "Go trials kept"}).to_string(index=False))
k = np.array([[int(x) for x in v.split("/")] for v in info.go])
print(f"Go trials kept {k[:, 0].sum() / k[:, 1].sum():.1%}; {time.time() - t0:.0f} s")
two = eeg.Second(R)
del R

# %%
F, TP, TG = eeg.FREQ, eeg.T_POST, eeg.T_GO
AREF = ("average", "mastoid")
chart = {"4a": ("post", "theta", "SFG", "fig4a-theta-tms-over-sham"), "4b": ("post", "theta-notheta", "SFG", "fig4b-theta-over-arrhythmic-trend"), "4c": ("post", "theta", "diff", "fig4c-theta-sfg-over-ifj"),
         "5a sessions": ("go", "Ex", "sessions", "fig5a-expectation-theta"), "5a means": ("go", "Ex", "mean", "fig5a-expectation-theta"),
         "5c": ("go", "Ex*theta", "SFG", "fig5c-theta-tms-expectation-power"), "5d": ("go", "Ex*theta", "diff", "fig5d-theta-tms-expectation-sfg-over-ifj")}
jobs = {}
for c, (w, r, how, cl) in chart.items():
    for ref in AREF:
        for k in range(5 if ref == "average" else 1):
            jobs[c, ref, "chart", k] = ("chart", (w, r, ref), how, 0, seed(cl, k), "z", 5000, False)
        jobs[c, ref, "log p", 0] = ("chart", (w, r, ref), how, 0, seed(cl), "logp", 5000, False)
        jobs[c, ref, "electrodes", 0] = ("full", (w, r, ref), how, None, seed(cl), "z", 400, True)
        if not c.startswith("5a"):
            jobs[c, ref, "pulse labels", 0] = ("chart", (w, r + " (pulses)", ref), how, 0, seed(cl), "z", 5000, False)
        else:
            jobs[c, ref, "right frontal", 0] = ("chart", (w, r, ref), how, 1, seed(cl), "z", 5000, False)
pac = {"Ex sessions": ("Ex", "sessions"), "Ex means": ("Ex", "mean"), "Ex*TMS SFG": ("Ex*TMS", "SFG"), "Ex*TMS IFJ": ("Ex*TMS", "IFJ"), "Ex*TMS SFG-IFJ": ("Ex*TMS", "diff"),
       "Ex*theta SFG": ("Ex*theta", "SFG"), "Ex*theta IFJ": ("Ex*theta", "IFJ"), "Ex*theta SFG-IFJ": ("Ex*theta", "diff")}
for c, (r, how) in pac.items():
    cl = "fig5b-expectation-pac" if r == "Ex" else "tms-no-pac-modulation"
    for filt in ("wavelet", "hilbert"):
        for ref in AREF:
            for k in range(5 if (filt, ref) == ("wavelet", "average") else 1):
                jobs["PAC", c, filt, ref, "central", k] = ("pac", (filt, r, ref), how, 0, seed(cl, k), "z", 5000, False)
            jobs["PAC", c, filt, ref, "electrodes", 0] = ("pac", (filt, r, ref), how, None, seed(cl), "z", 400, True)
t0 = time.time()
res = two.tests(jobs)
print(f"{len(jobs)} cluster tests, {time.time() - t0:.0f} s")
frontal = [two.names.index(c) for c in eeg.FRONTAL]


def describe(c, windows, times):
    """Every reading of one contrast: the cluster that reaches into each window, and every cluster with corrected p < 0.05."""
    out = []
    for key, r in ((k, res[k]) for k in jobs):
        if key[0] != c:
            continue
        sp = key[2] == "electrodes"
        tt = times[::2] if sp else times
        row = dict(reference=key[1], reading=key[2], seed=key[3], n=r["n"])
        for n, (fr, tr) in windows.items():
            for sg, sn in ((1, "pos"), (-1, "neg")):
                o = eeg.overlap(r, F, tt, fr, tr, sg, frontal if sp else None)
                row[f"{n} {sn} p"] = o["p"] if o else None
                row[f"{n} {sn} bins"] = o["bins"] if o else 0
        row["clusters under 0.05 (sign, bins, p)"] = "; ".join(f"{'+' if k['sign'] > 0 else '-'} {k['bins']} {k['p']:.3g}" for k in r["clusters"] if k["p"] < .05) or "none"
        out.append(row)
    t = pd.DataFrame(out)
    print(t.to_string(index=False, na_rep="none"))
    return t


def draw(c, windows, times, title, xlabel, pval):
    w, rg, how, _ = chart[c]
    fig, ax = plt.subplots(1, 3, figsize=(12.5, 3.3), width_ratios=[1.2, 1.2, 1])
    for a, ref in zip(ax, AREF):
        r = res[c, ref, "chart", 0]
        z = r["z"][..., 0]
        im = a.pcolormesh(times, F, z, cmap=plots.DIV, vmin=-4, vmax=4, shading="nearest")
        for k in r["clusters"]:
            if k["p"] < .05:
                a.contour(times, F, (r["lab"][..., 0] == k["label"]) * 1., [.5], colors="k", linewidths=1.5)
        for (fr, tr) in windows.values():
            a.add_patch(plt.Rectangle((tr[0], fr[0]), tr[1] - tr[0], fr[1] - fr[0], fill=False, ec=plots.AQUA, lw=2))
        a.set_xlabel(xlabel)
        a.set_title(f"{ref} reference; |z| up to {np.abs(z).max():.1f}")
    ax[0].set_ylabel("frequency (Hz)")
    fig.colorbar(im, ax=ax[1], label="signed-rank z")
    rng = np.random.default_rng(0)                             # places the dots sideways only
    for i, ref in enumerate(AREF):
        N = two.stack("chart", (w, rg, ref), how, 0)[:, 0]
        for j, (n, (fr, tr)) in enumerate(windows.items()):
            v = N[:, (F >= fr[0]) & (F <= fr[1])][:, :, (times >= tr[0] - 1e-6) & (times <= tr[1] + 1e-6)].mean((1, 2))
            x = i * (len(windows) + .6) + j
            ax[2].scatter(x + rng.uniform(-.2, .2, len(v)), v, s=16, color=(plots.BLUE, plots.ORANGE)[i], alpha=.6, lw=0)
            ax[2].plot([x - .3, x + .3], [v.mean()] * 2, color=plots.INK, lw=2)
            ax[2].text(x, ax[2].get_ylim()[0], "", ha="center")
    ax[2].set_xticks([i * (len(windows) + .6) + j for i in range(2) for j in range(len(windows))], [f"{ref}\n{n}" for ref in AREF for n in windows], fontsize=7.5)
    ax[2].axhline(0, color="#999999", lw=.8)
    ax[2].set_ylabel("beta / SE, mean of the window")
    ax[2].set_title("One dot per participant or session")
    fig.suptitle(f"{title}. Green box: the paper's window (corrected p {pval}); black outline: cluster with corrected p < 0.05", fontsize=9.5)
    plt.show()


W4 = {"theta": ((4, 7), (.3, .6))}
W5 = {"theta": ((4, 7), (0, 1)), "alpha": ((8, 12), (.25, .45))}

# %% [markdown]
# ## After the last pulse, before the first Go (Figure 4)

# %% [markdown]
# ### fig4a-theta-tms-over-sham
#
# > After theta TMS over the SFG and before the first Go stimulus, frontal theta power is higher than after sham.

# %% tags=["claim:fig4a-theta-tms-over-sham"]
t = describe("4a", W4, TP)
draw("4a", W4, TP, "Theta TMS against sham, SFG, frontal electrodes", "time after the last pulse (s)", "0.04")

# %% [markdown]
# The cells above have not been run to the end in a committed run, so no conclusion is drawn here.

# %% [markdown]
# ### fig4b-theta-over-arrhythmic-trend
#
# > Against arrhythmic TMS over the SFG, theta TMS shows the same tendency to higher theta power, but it does not survive cluster correction.

# %% tags=["claim:fig4b-theta-over-arrhythmic-trend"]
t = describe("4b", W4, TP)
draw("4b", W4, TP, "Theta against arrhythmic TMS, SFG, frontal electrodes", "time after the last pulse (s)", "0.14")

# %% [markdown]
# The cells above have not been run to the end in a committed run, so no conclusion is drawn here.

# %% [markdown]
# ### fig4c-theta-sfg-over-ifj
#
# > Theta power after theta TMS is higher when the SFG is stimulated than when the IFJ is.

# %% tags=["claim:fig4c-theta-sfg-over-ifj"]
t = describe("4c", W4, TP)
draw("4c", W4, TP, "Theta TMS against sham, SFG minus IFJ, frontal electrodes", "time after the last pulse (s)", "< 0.001")

# %% [markdown]
# The cells above have not been run to the end in a committed run, so no conclusion is drawn here.

# %% [markdown]
# ## Around the Go stimulus (Figure 5)

# %% [markdown]
# ### fig5a-expectation-theta
#
# > Under sham, frontal theta power after the Go stimulus increases with conflict expectation.

# %% tags=["claim:fig5a-expectation-theta"]
W5A = {"theta": ((4, 6), (.3, .55))}
for c in ("5a sessions", "5a means"):
    print(c)
    t = describe(c, W5A, TG)
draw("5a sessions", W5A, TG, "Effect of expectation, all sessions, frontal electrodes", "time after the Go (s)", "< 0.001")

# %% [markdown]
# The cells above have not been run to the end in a committed run, so no conclusion is drawn here.

# %% [markdown]
# ### fig5b-expectation-pac
#
# > Conflict expectation goes with stronger phase-amplitude coupling between delta/theta phase and alpha/beta amplitude after the Go stimulus, over right central electrodes.

# %% tags=["claim:fig5b-expectation-pac"]
central = [two.names.index(c) for c in eeg.RIGHT_CENTRAL]


def describe_pac(cs):
    out = []
    for key, r in ((k, res[k]) for k in jobs):
        if key[0] == "PAC" and key[1] in cs:
            sp = key[4] == "electrodes"
            o = {n: eeg.overlap(r, eeg.PH, eeg.AM, (3, 5), (8, 12), 1, ch) for n, ch in (("positive in window", None), ("at right central", central if sp else None))}
            out.append(dict(contrast=key[1], filter=key[2], reference=key[3], electrodes=key[4], seed=key[5], n=r["n"]) | {n + " p": v["p"] if v else None for n, v in o.items()}
                       | {"clusters under 0.05 (sign, bins, p)": "; ".join(f"{'+' if k['sign'] > 0 else '-'} {k['bins']} {k['p']:.3g}" for k in r["clusters"] if k["p"] < .05) or "none"})
    t = pd.DataFrame(out)
    print(t.to_string(index=False, na_rep="none"))
    return t


def draw_pac(cs, title):
    fig, ax = plt.subplots(1, len(cs), figsize=(3.1 * len(cs) + 1, 3), sharey=True)
    for a, (c, filt, ref) in zip(ax, cs):
        r = res["PAC", c, filt, ref, "central", 0]
        im = a.pcolormesh(range(len(eeg.PH)), range(len(eeg.AM)), r["z"][..., 0].T, cmap=plots.DIV, vmin=-4, vmax=4)
        a.add_patch(plt.Rectangle((.5, -.5), 3, 3, fill=False, ec=plots.AQUA, lw=2))
        a.set_xticks(range(len(eeg.PH)), [f"{v:g}" for v in eeg.PH])
        a.set_yticks(range(len(eeg.AM)), [f"{v:g}" for v in eeg.AM])
        a.set_xlabel("phase frequency (Hz)")
        a.set_title(f"{c}\n{filt}, {ref}; |z| up to {np.abs(r['z']).max():.1f}", fontsize=8.5)
    ax[0].set_ylabel("amplitude frequency (Hz)")
    fig.colorbar(im, ax=ax[-1], label="signed-rank z")
    fig.suptitle(title, fontsize=9.5)
    plt.show()


t = describe_pac(("Ex sessions", "Ex means"))
draw_pac([("Ex sessions", f, r) for f in ("wavelet", "hilbert") for r in AREF], "Expectation and coupling, right central electrodes. Green box: the paper's bands (positive, corrected p 0.04)")

# %% [markdown]
# The cells above have not been run to the end in a committed run, so no conclusion is drawn here.

# %% [markdown]
# ### fig5c-theta-tms-expectation-power
#
# > Theta TMS over the SFG adds to the modulation of frontolateral theta and alpha power by expectation (positive interaction of expectation and theta stimulation).

# %% tags=["claim:fig5c-theta-tms-expectation-power"]
t = describe("5c", W5, TG)
draw("5c", W5, TG, "Expectation x theta TMS, SFG, frontal electrodes", "time after the Go (s)", "< 0.001")

# %% [markdown]
# The cells above have not been run to the end in a committed run, so no conclusion is drawn here.

# %% [markdown]
# ### fig5d-theta-tms-expectation-sfg-over-ifj
#
# > The interaction of expectation and theta stimulation in theta and alpha power is larger for TMS over the SFG than over the IFJ.

# %% tags=["claim:fig5d-theta-tms-expectation-sfg-over-ifj"]
t = describe("5d", W5, TG)
draw("5d", W5, TG, "Expectation x theta TMS, SFG minus IFJ, frontal electrodes", "time after the Go (s)", "< 0.001")

# %% [markdown]
# The cells above have not been run to the end in a committed run, so no conclusion is drawn here.

# %% [markdown]
# ### tms-no-pac-modulation
#
# > TMS does not change the relation between phase-amplitude coupling and conflict expectation.

# %% tags=["claim:tms-no-pac-modulation"]
t = describe_pac([c for c in pac if "TMS" in c or "theta" in c])
draw_pac([(c, "wavelet", "average") for c in ("Ex*TMS SFG", "Ex*TMS IFJ", "Ex*theta SFG", "Ex*theta IFJ")], "TMS and the relation of coupling to expectation, right central electrodes (the paper: no effect)")

# %% [markdown]
# The cells above have not been run to the end in a committed run, so no conclusion is drawn here.

# %% [markdown]
# ## Claims on sources, blocked
#
# fig4a-source-right-lateral-pfc, fig4-conjunction-near-fmri-site, fig5a-source-right-lateral-pfc and fig5cd-alpha-right-frontolateral-source need each participant's cortex and head model. The paper builds them from the individual T1 and T2 images (Methods, EEG source estimation), and none of these images can be read from the snapshot (`fmri_msit.ipynb`, `finding-anatomy-unreadable`). The electrode positions are given for three of 45 sessions only. Brainstorm and DUNEuro, which the paper uses, are not Python packages and cannot be held in the locked environment either. A template head would answer another question than the criterion asks, as the claims are about which gyrus holds a cluster. So the claims are blocked as `data_unreadable`.

# %% [markdown]
# ## Summary
#
# Every claim of this notebook is recorded as blocked: the electrode-level ones as `too_large`, because the run was stopped for time, and the source-level ones as `data_unreadable`.
