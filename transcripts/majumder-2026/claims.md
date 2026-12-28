# majumder-2026 · claims · run 52221380815

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; git log --oneline -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper claims; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150; ls; ls docs schema* 2>/dev/null
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 147 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -80; wc paper/*.txt; cat schemas/claims.schema.json; ls queue targets questions; grep -rl "001848\|majumder" --include=*.yaml --include=*.json --include=*.md . 2>/dev/null | grep -v node_modules | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la claims/majumder* paper; git show --stat HEAD | head -30; cat papers/datasets/majumder-2026.yaml papers/match/001848.yaml; wc transcripts/majumder-2026/*; cat transcripts/majumder-2026/claims-report.md | head -150
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-74869-1.txt",
 "limit": 620
}
```

Result: not kept, because it reads the paper's text.

```
ls: cannot access 'claims/majumder*': No such file or directory
paper:
total 15608
drwxr-xr-x  2 runner runner     4096 Dec 28 04:27 .
drwxr-xr-x 20 runner runner     4096 Dec 28 04:27 ..
-rw-r--r--  1 runner runner 15771690 Dec 28 04:27 10.1038-s41467-026-74869-1.supp-41467_2026_74869_MOESM1_ESM.pdf
-rw-r--r--  1 runner runner   196831 Dec 28 04:27 10.1038-s41467-026-74869-1.txt
commit 4bd7a3575a98bc23d91a5d85e61e57a36ef07b57
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Tue Dec 8 20:20:38 2026 +0000

    Agent run on majumder-2026: claims (success)
    
    Run: https://github.com/encorescience/encore-registry/actions/runs/48150784752
    
    Account: unverified

 .github/ISSUE_TEMPLATE/author-response.yml         |    88 +
 .github/ISSUE_TEMPLATE/outside-attempt.yml         |    39 +
 .github/ISSUE_TEMPLATE/outside-run.yml             |    22 +
[... 68 more lines not kept]
```

**Agent**

The supplement that stopped the previous run is now present as a PDF. I'll read everything.

**Agent calls Bash**

```bash
grep -n '^#\|^Introduction\|^Results\|^Methods\|^Discussion\|^References\|Data availability' paper/*.txt | head -120; pdfinfo paper/*.pdf | head -20; pdftotext -layout paper/*.pdf $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; echo $TMPDIR; which pdftotext; python -c "import fitz"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-74869-1.txt",
 "limit": 270
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p code && cd code && git clone https://github.com/inagaki-lab/Majumder_et_al repo 2>&1 | tail -3; cd repo && git log -3 --format='%H %ad %s' && git ls-files | head -200
```

```
Cloning into 'repo'...
b9a84be50bbcfe06989e48e4cdf03c27d449387f Sun Jul 5 12:05:33 2026 -0400 Add files via upload
4620f546af7e3f453cc7125bc940124a281eac64 Wed May 20 10:41:13 2026 -0400 Create README.md
23ba85c99d4e609d64df5dce99ea17ecfb737932 Wed May 20 10:36:03 2026 -0400 Add files via upload
README.md
Two_attarctors_model.m
plotNWBdata.m
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-74869-1.txt",
 "offset": 289,
 "limit": 142
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat $TMPDIR/code/repo/README.md; wc $TMPDIR/code/repo/*; cat $TMPDIR/code/repo/plotNWBdata.m
```

```
Code usd for the models in Majumder et al
    1     9    42 /tmp/claude-1001/code/repo/README.md
  309   741  8539 /tmp/claude-1001/code/repo/Two_attarctors_model.m
  233   613  6208 /tmp/claude-1001/code/repo/plotNWBdata.m
  543  1363 14789 total
function [] = plotNWBdata()
% code to plot data in https://dandiarchive.org/dandiset/001848
% modified the original code to plot NWB data @ https://neurodatawithoutborders.github.io/matnwb/tutorials/html/basicUsage.html
% modified by Hidehiko  7/5/2026



% add matnwb to your path 
addpath('matnwb-main');


nwb = nwbRead('MI91_03032022_ALM.nwb');
plot_cell_id = 6;


[... 202 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '431,1100p' paper/*.txt | cut -c1-1500
```

**Agent calls Bash**

```bash
sed -n '1100,1900p' paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1900,2480p' paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '460,760p' paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '760,1100p' paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1,309p' $TMPDIR/code/repo/Two_attarctors_model.m; curl -s https://api.dandiarchive.org/api/dandisets/001848/versions/draft/ | python -c "
import json,sys; d=json.load(sys.stdin); print(d.get('name')); print(d.get('description')); print(d.get('version'))"; for f in armstrong-2026 bennett-2024; do sed -n 1,90p claims/$f.yaml; done
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-74869-1.txt",
 "offset": 270,
 "limit": 19
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41467-026-74869-1.supp-41467_2026_74869_MOESM1_ESM.pdf",
 "pages": "17-26"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i -E "pdf|mupdf|fitz|pillow|yaml|jsonschema"; which mutool gs pdftoppm; git log --format='%h %s' -3; grep -l "pilot-20" claims/*.yaml | head
```

```
fastjsonschema            2.22.3
jsonschema                4.26.0
jsonschema-specifications 2025.9.1
PyYAML                    6.0.5
4bd7a357 Agent run on majumder-2026: claims (success)
claims/adams-2017.yaml
claims/alvarez-estevez-2022.yaml
claims/bhogal-2017.yaml
claims/blasing-2022.yaml
claims/escalona-vargas-2015.yaml
claims/giancardo-2016.yaml
claims/gow-2017.yaml
claims/ihmig-2020.yaml
claims/jager-2018.yaml
claims/matran-fernandez-2017.yaml
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -m venv v >/dev/null 2>&1; v/bin/pip install -q pymupdf 2>&1 | tail -2; mkdir -p pg; cat > r.py <<'E'
import fitz,sys
d=fitz.open(sys.argv[1])
for p in (17,18,19,22,23,24,25,3): d[p-1].get_pixmap(dpi=130).save(f"{sys.argv[2]}/p{p}.png")
E
v/bin/python -I r.py paper/*.pdf pg; ls -la pg
```

**Agent calls Bash**

```bash
sed -n 1,140p claims/jager-2018.yaml; ls claims/checks 2>/dev/null
```

Result: not kept, because it reads the paper's text.

```
Exit code 2
# Claims for Jager et al. (2018), "Characterization and automatic classification of preterm and
# term uterine records", PLoS ONE, doi:10.1371/journal.pone.0202125, tested on PhysioNet tpehgt.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-03, protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record, open access, as served by Europe PMC (PMC6112643, JATS
# flattened to text): main text, Methods, figure legends and Tables 1 to 11. The equations for
# sample entropy, median frequency and peak amplitude are lost in the flattened text; their
# definitions are taken from the prose around them. The supplement is six figures (S1 to S6, TIF)
# and two text files of one example interval (S1, S2 File); only their captions are in the text,
# and no claim rests on them. No PDF was available and none was needed: the tables read cleanly,
# except the second "53 non-pregnant / 53 preterm" header of Table 6, which the Results show is
# the non-pregnant against term block. The paper links no code.
#
# Data the paper used. (1) The Term-Preterm EHG DataSet with Tocogram (TPEHGT DS), deposited as
# PhysioNet tpehgt (doi:10.13026/C2166R): 26 30-min records of pregnant women (13 preterm records
# from eight pregnancies, 13 term records from ten pregnancies) and 5 30-min records of
# non-pregnant women. Each record holds three bipolar abdominal EHG signals, S1 (E2-E1, top
# electrodes), S2 (E2-E3, left electrodes) and S3 (E4-E3, lower electrodes), and an external
[... 121 more lines not kept]
```

**Agent**

Figure pages render. I'll read the ones that carry panel numbers.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p17.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p19.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p22.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p23.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p24.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p25.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/w && cat > $TMPDIR/w/head.txt <<'E'
# Claims for Majumder et al. (2026), "Complementary roles of cell-type-specific plasticity in shaping
# neocortical dynamics for learning action timing", Nature Communications,
# doi:10.1038/s41467-026-74869-1, tested on DANDI:001848.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-28,
# protocol as stated in docs/protocol.md.
#
# Text read. The version of record, open access, as served by Europe PMC (PMC13473605, JATS
# flattened): main text, figure legends, Methods, Data and Code availability; and its Supplementary
# Information (41467_2026_74869_MOESM1_ESM.pdf, 40 pages, extracted into the same text file) with
# Supplementary Figures 1 to 14 and Supplementary Tables 1 to 3. Pages 17, 19 and 22 to 25 of the
# supplement's PDF were rendered to read values printed inside Supplementary Figures 9, 10, 12, 13
# and 14; a value taken that way is said to be printed in the panel. The PDF of the main article was
# not supplied, so p-values printed only inside main-figure panels (Fig. 3n to 3p left, 5g, 5i to
# 5k, 6b to 6d) were not read and are named where they are missing. The Reporting Summary, the Peer
# Review file and the Source Data file were not supplied.
#
# Code read. https://github.com/inagaki-lab/Majumder_et_al at commit b9a84be5 (2026-07-05; the paper
# also cites Zenodo doi:10.5281/zenodo.20314082). It holds two MATLAB files only.
# Two_attarctors_model.m is the two-attractor model of Fig. 4e to 4h. plotNWBdata.m is an example that
# plots one unit of one NWB file of the dandiset. It holds no code for the regression, the modes, the
# bootstrap, PCA or opto-tagging, so those details rest on the Methods, legends and Table 3.
#
# Data the paper used. Task: a cue (3 kHz, 0.6 s) starts a delay; the first lick after the delay
# (within a 3 s answer epoch) is rewarded, an earlier lick aborts the trial. Cue association (2 to 3
# sessions, delay 0.1 s, 15% no-cue trials), then delay training (about 6 daily sessions, delay raised
# in 0.1 s steps, 5% no-cue trials), or expert sessions at a constant delay.
# (1) ALM silicon-probe recordings (64-channel, two shanks), which the paper says are in DANDI:001848:
#     58 mice, 14,906 units passing quality metrics, 12,427 putative pyramidal. Control (no paAIP2) 30
#     mice in training plus 5 expert mice; paAIP2 with blue light on delay-training days 1 to 3 in
#     PTupper (6 mice), PTlower (7) or IT (10) neurons. The opto-tagging mice (12 PTupper, 8 PTlower,
#     ChrimsonR) were recorded over the first six days of delay training. A separate set of 4 expert
#     mice with ALM paAIP2 (20 sessions, 716 units) is used in Supplementary Fig. 3g to 3o.
#     Variables needed per session: mouse, condition, training day, cue time, delay, first lick time,
#     no-cue and no-lick flags, spike times, spike width, opto-tag label.
# (2) Behaviour without recording (Figs. 1 and 2), which the paper says is in its Source Data file, not
#     on DANDI. Those claims are data elsewhere.
# (3) Slice physiology, glutamate uncaging, histology and videography. No archive is named for them
#     beyond the Source Data file for Figs. 1 and 2.
#
# Methods shared by the criteria, all from the paper.
# M1 Units (Methods, Extracellular recording analysis). Single units with ISI false positive rate
#    < 0.2, no time bin with AUC < 0.7, rate >= 0.1 spikes/s. Putative pyramidal = spike width > 0.5
#    ms; fast-spiking = < 0.35 ms. All neural claims use pyramidal units unless they say otherwise.
# M2 Days (Fig. 1c legend; Supplementary Table 3). Day 0 is the last day of cue association; days 1 to
#    6 are delay-training sessions; stages are day 0, days 1-2, 3-4, 5-6 and expert.
# M3 Trials. Lick time is the first lick after the cue (Methods, Behavioral analysis). plotNWBdata.m
#    keeps, per unit, trials flagged GoodTrials with a cue onset, between the unit's first and last
#    such trial. Lick-time bins are 0.15 to 1.35 s in 0.15 s steps (Methods); plotNWBdata.m includes
#    the lower edge, excludes the upper and draws a bin at its centre. No-lick trials are cue trials
#    with no lick in the delay and answer epochs. No-cue trials are never cue trials.
# M4 PSTH (Methods). Per cell and bin, 10 randomly drawn trials; a bin with fewer than 10 is left out;
#    100 ms causal boxcar. Grand averages use bins present in more than two thirds of the cells (Fig.
#    3b-f legend). plotNWBdata.m instead uses all trials, at least 30 per bin, and 50 ms (a variant).
# M5 Task modulation (Methods). Two-sided signed-rank test, p < 0.05, of the rate from 0.05 s after the
#    cue to the first lick against 0 to 1 s before the cue, in 100 randomly drawn cue trials. The sign
#    of the change makes a cell positively or negatively modulated.
# M6 PSTH cue response (Methods; Fig. 3g legend). Rate at 0.2 s after the cue in the M4 grand average
#    of positively modulated cells, minus the mean rate 0 to 0.5 s before the cue. A line is fitted to
#    this against lick time; its intercept, slope, and the lick time at which it meets the no-lick
#    cue response ("maximum possible lick time") are the measures.
# M7 Regression (Methods, Regression analyses). Per cell, cue response = rate 0.05 to 0.2 s after the
#    cue minus rate 0 to 1 s before it, regressed on lick time (s) and trial number (scaled 0 to 1),
#    both mean-centred, over trials with licks 0.1 to 2 s after the cue. Coefficients come from the
#    fit to all trials: beta0 (bias), beta-lick-time, beta-trial. A cell encodes a variable when,
#    over 20-fold cross-validation, dropping that regressor worsens the held-out RMSE (one-sided
#    t-test across folds, alpha 0.05).
# M8 Hierarchical bootstrap (Methods, Statistics and PSTH paragraph). Animals, then sessions, then
#    cells resampled with replacement, 1000 iterations; two-sided p is twice the smaller tail of the
#    bootstrap difference. The factor of two is read from Table 3, where the floor is "<0.002" for
#    1000 iterations and "<0.0002" for 10000. The seed is free, a standard choice.
# M9 Wasserstein permutation (Methods, Regression analyses). Area between the two groups' empirical
#    CDFs of a coefficient over task-modulated cells; animal labels permuted, > 1000 iterations; p is
#    the share of permuted distances at least as large as the observed one.
# M10 Modes (Methods, Lick-time-predictive and invariant modes). Per session 10 cue trials per lick bin
#    are set aside for projection. From the rest, w = beta-lick-time (M7) over neurons, normalised, is
#    the predictive mode; the mean baseline-subtracted cue response vector, normalised and
#    orthogonalised to it (Gram-Schmidt), is the invariant mode. Projections have the mean 0 to 0.5 s
#    before the cue subtracted and are scaled per session so that in the 0.15 to 0.30 s bin the value
#    at 0.15 s after the cue (invariant) or at the lick (predictive) is 1. Neurons are from days 1 to
#    3. Resampling as M8. Activity explained is the squared projection over the summed squares of all
#    neurons.
# M11 State angle and amplitude (Methods; Fig. 4d legend). In the plane (invariant x, predictive y),
#    from the baseline state (mean at cue onset over cue trials) to the state 0.2 s after the cue;
#    amplitude is its length, angle is taken to the vector from baseline to the lick state (activity
#    at the lick in no-cue trials). Two_attarctors_model.m gives the sign, atan2(det([u;v]),dot(u,v))
#    with u the 0.2 s state and v the lick state, positive when u lies toward the invariant axis.
# M12 PCA (Methods). Cells by time matrix of trial-averaged rates for one lick bin, 0.1 s before the
#    cue to 0.1 s after the lick, 50 ms causal boxcar, Z-scored; bootstrap over animals and cells, 500
#    cells drawn per iteration; measures are variance explained by PC1, PCs needed for 90% of
#    variance, and participation ratio (sum of eigenvalues squared over sum of squared eigenvalues).
# M13 Behaviour (Methods, Behavioral analysis; Table 3). Per session, the last 100 cue trials between
#    the first run of 5 consecutive cue trials with licks and 20 trials before the last run of 3
#    consecutive no-response trials; median first lick time and CV without no-response trials, and
#    the no-response rate. If a mouse reached 1.8 s before day 6, its last session is repeated.
#    Groups compared per day by a two-sided bootstrap of the mean over mice, 10000 iterations.
#
# Details the paper and its code leave open, with the readings allowed.
# O1 Seeds and random trial draws (M4, M5, M10). Standard choice, several seeds, spread shown.
# O2 t-test of M7. (a) Paired across folds; (b) two-sample. The Methods print "larger in the full
#    model"; encoding requires the reduced model's RMSE to be the larger one, so that direction is
#    used. Folds are random (standard choice).
# O3 Cells counted for the encoding proportions of Fig. 3l, 3m and Supplementary Fig. 9. (a) All
#    pyramidal cells, as the n of Fig. 5i shows for that panel; (b) task-modulated cells, as Fig. 3n
#    to 3p state and as the Methods say ("further analyzed").
# O4 Unit of the Kruskal-Wallis tests. (a) Cells; (b) sessions; (c) animals.
# O5 Permuting animal labels in M9 when an animal has cells in both groups, as across days. (a) Each
#    animal-by-stage set is a unit and its label is permuted; (b) labels are swapped within animal.
#    Between manipulation groups the question does not arise.
# O6 Cells and sessions entering the modes. The n of 2135 control, 384 PTupper, 253 PTlower and 510 IT
#    cells is below the pyramidal counts of days 1 to 3 (3933, 826, 986, 741) and no rule is given.
#    (a) Pyramidal cells of sessions with at least 10 trials in each plotted bin (0.15 to 0.75 s) and
#    in no-lick trials; (b) the same, task-modulated cells only. The count reached is reported
#    against the printed n, and the reading nearer to it is the better supported.
# O7 Activity explained as one number (55.1%, Fig. 5j, 5k, 6e, 6f). Neither the window nor the trial
#    type is given. (a) Mean over time from cue to lick and over the lick bins; (b) summed squares
#    over that window before the ratio; (c) at 0.5 s before the lick in the 0.60 to 0.75 s bin, as
#    Supplementary Fig. 13d and 13e. Rates enter (i) as they are, as the Methods word it, or (ii)
#    with baseline subtracted, as the projections are.
# O8 Control group of Fig. 6. (a) All control mice in training, as the n of 2135 shared with Fig. 4
#    shows; (b) the 10 control mice of Supplementary Fig. 13a, if they can be told apart.
# O9 Level for significance stars. Table 3 divides alpha = 0.01 by the number of comparisons, the
#    legends mark * at p < 0.05 after Bonferroni. Criteria use 0.05 over the number of comparisons,
#    since 0.012 and 0.006 (4 comparisons, Fig. 3l) would not pass 0.01/4.
# O10 Number of comparisons in Fig. 5g and 5i to 5k. (a) 2, each PT type against untagged; (b) 3, with
#    PTupper against PTlower.
# O11 Lick time given to a bin in the line fits (M6, M11). plotNWBdata.m uses the bin centre, followed
#    here; the mean lick time of the drawn trials is a variant.
#
# Inconsistencies in the paper, recorded so that the author can name them.
# - Units: the Methods give 14,906 units; the Table 3 rows sum to 11,203 + 947 + 1111 + 835 = 14,096.
#   The PTlower row (430, 330, 381) sums to 1141, not 1111. The pyramidal rows sum to 12,427 as said.
# - Mice: Table 1 lists 8 mice for Figs. 3 and 4 and 5 for PTupper in Fig. 6; the text and Table 3
#   give 30 (with the 20 opto-tagging mice, 28) and 6.
# - Positively and negatively modulated cells printed in Supplementary Fig. 10b and 10e (667 + 1254,
#   548 + 991, 322 + 565, expert 491 + 729) equal Table 3's task-modulated counts for days 1-2 (1921)
#   only; days 5-6 give 887 against 1040 and expert 1220 against 1149.
# - The Results name recursive feature elimination for cell selection; the Methods describe M7.
# - Supplementary Fig. 12a's legend panel labels opto-tagged groups as paAIP2.
# - Table 3 titles the p-values of Supplementary Fig. 13a as "Supplementary Fig. 12a".
# - Fig. 1c, M1 group: Table 3 gives no p-values for it, and Table 1 lists no light-off M1 mice.
E
cat > $TMPDIR/w/build.py <<'E'
import yaml,sys
SD="Source Data file of the paper, Nature Communications, doi:10.1038/s41467-026-74869-1 (the paper gives no archive accession for the behavioural data)"
C=[]
def c(id,statement,source,quote=None,stats=None,expected=None,criterion=None,data=None,where=None,dep=None,inferred=None):
    d=dict(id=id,statement=statement,source=source)
    if quote: d['quote']=quote
    if inferred: d['inferred']=inferred
    if stats: d['statistics']=stats
    if data: d['data']=data
    if where: d['where']=where
    if dep: d['depends_on']=dep
    if expected: d['expected']=expected
    if criterion: d['criterion']=criterion
    C.append(d)
def s(p,rel=None,about=None,test=None,corr=None,n=None,ci=None):
    d={}
    if about: d['about']=about
    if test: d['test']=test
    if p is not None: d['p']=p
    if rel: d['p_relation']=rel
    if corr: d['corrected']=corr
    if ci: d['ci']=ci
    if n: d['n']=n
    return d
def e(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u: d['unit']=u
    return d
B="two-sided bootstrap of the mean"
HB="two-sided hierarchical bootstrap"
KW="Kruskal-Wallis test"
BF="Bonferroni"
def src(**k): return dict(data='elsewhere',where=SD,**k)

# ---------------- behaviour
c("fig1b-delay-learning","Mice learn to delay their first lick over delay training; the lick time reaches 1.36 s (SEM 0.11) in six days (34 mice).",
 "Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 1; Fig. 1b; Supplementary Fig. 1",
 "mice learned to delay lick timing within and across sessions (Fig. 1b and Supplementary Fig. 1 ; lick time reached 1.36 ± 0.11 s, mean ± SEM, in 6 days of delay training, n = 34 mice)",
 expected=[e("mean lick time on day 6 of delay training",1.36,0.11,"s")],
 criterion="Per mouse, the median first lick time of day 6 as in M13; the mean over mice. The tolerance is the paper's SEM. Which mice form the 34 is not said (open). Readings are (a) every mouse without a manipulation that was trained for six days; (b) only those trained without recording.",**src())
c("figs1f-withholding-movement","The delay in lick time is mainly explained by withholding of the tongue and jaw movement after the cue, with orofacial kinematics changing little.",
 "Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 1; Supplementary Fig. 1b to 1f and Supplementary Fig. 2",
 "the delayed lick timing after training was mainly reflected in the withholding of both jaw and tongue movement (Supplementary Fig. 1f ), while the kinematics of orofacial movements (tongue, jaw, and nose) did not change significantly during delay training",
 criterion="From DeepLabCut traces, jaw onset is the first time after the cue the normalised trajectory passes 0.15 and tongue onset the first detection of the tongue (Methods, Videography analysis). First against last 100 trials of a session (Supplementary Fig. 1b-f legend). Reproduced when the change in tongue protrusion onset accounts for more than half of the change in lick time in control mice (n = 7). The paper prints no test for the kinematics.")
c("fig1c-alm-paaip2-blocks-learning","Blue light on ALM during delay training blocks learning in mice expressing paAIP2 in ALM; their median lick times are shorter than those of light-off mice on days 2 and 3.",
 "Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 3; Fig. 1c, second column; Supplementary Table 3",
 "AAV-mediated bilateral paAIP2 expression in ALM blocked learning when blue light was delivered throughout delay training",
 [s(.4956,None,"day 0, light off against on",B,None,"6 light-off and 6 light-on mice"),s(.6526,None,"day 1",B),s(.0002,"<","day 2",B),s(.0002,"<","day 3",B)],
 criterion="Per day, light on against light off by M13, alpha 0.05/4 (Table 3). Reproduced when the light-on mean is lower with p < 0.0125 on days 2 and 3 and day 0 does not differ. Partially reproduced when only one of days 2 and 3 passes.",**src())
c("fig1c-light-alone-no-effect","In mice without paAIP2, blue light on ALM does not alter learning.",
 "Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 3; Fig. 1c, first column; Supplementary Table 3",
 "Control mice without paAIP2 expression learned new lick timing regardless of blue light illumination of ALM",
 [s(.7710,None,"day 0, light off against on",B,None,"6 light-off and 7 light-on mice"),s(.3610,None,"day 1",B),s(.3246,None,"day 2",B),s(.0424,None,"day 3, not significant at 0.05/4",B)],
 criterion="Absence, judged on the paper's test (M13, alpha 0.05/4 = 0.0125, Table 3). Reproduced when no day from 0 to 3 passes; not reproduced when any does. The difference of means is reported.",**src())
c("fig1c-m1-no-block","The same paAIP2 manipulation in M1 does not block learning.",
 "Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 3; Fig. 1c, third column",
 "Similar manipulation in the adjacent cortical area, M1 (AP 0.0 mm ML 1.5 mm from Bregma 3 ), did not block learning (Fig. 1c , third column)",
 criterion="The comparison is open, since Table 3 gives no test for M1 and Table 1 lists only 4 light-on M1 mice. Readings, by M13 at 0.05/4, are (a) M1 light on against control light off; (b) M1 light on against control light on; (c) M1 light on against ALM light on, where M1 lick times should be longer. For (a) and (b), reproduced when no day passes; for (c), when M1 is longer on day 3. The readings are reported together and the claim is judged on their agreement.",**src())
c("figs1k-after-reward-light","Restricting the blue light to 1 s after each reward still blocks learning in mice expressing paAIP2 in ALM.",
 "Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 3; Supplementary Fig. 1k",
 "when illumination was restricted to only 1 s following each reward, reducing total light exposure to <30% of that in the full-session condition, learning was still blocked",
 [s(.05,"<",None,"bootstrap",BF,"4 mice in the after-reward condition")],
 criterion="After-reward light on against ALM paAIP2 light off, per day, by M13 with Bonferroni over the days (0.05/4 as in Fig. 1c, whose format the panel shares). Reproduced when the after-reward mean lick time is lower at that level on day 3.")
c("figs1gi-variability-unchanged","paAIP2 manipulations do not change the coefficient of variation of lick time, in ALM as a whole or in any cell type.",
 "Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 3; Supplementary Fig. 1g to 1i; Supplementary Table 3",
 "during the light-on conditions, mice continued licking after the cue without a change in the coefficient of variation (CV) of lick time or the total number of trials performed compared to control",
 [s(.1090,None,"CV, ALM, day 0",B,None,"6 light-off and 6 light-on mice"),s(.5972,None,"CV, ALM, day 1",B),s(.1934,None,"CV, ALM, day 2",B),s(.9450,None,"CV, ALM, day 3",B)],
 criterion="Absence, judged on the paper's test, the CV of first lick time (standard deviation over mean, last 100 cue trials) light on against off per day by M13, at Bonferroni 0.05 over the number of comparisons (Table 3 does not print the number for this panel; 4 days, as in Fig. 1c, is the reading used). Reproduced when no group and day passes. The number of trials is reported beside it by the same test on medians; Table 3 itself lists low p-values there for PTupper day 2 (< 0.0002) and PTlower day 2 (0.0028), with the control lower.")
c("figs1j-weber","The standard deviation of lick time grows linearly with its mean, with similar slopes for control and ALM paAIP2 mice during learning (0.49 and 0.53).",
 "Supplementary Fig. 1j",
 "The slope of the fitted line: 0.49 (0.43 - 0.56), 0.53 (0.45-0.64), and 1.00 (0.77-1.35), mean (5 - 95 % confidence interval, bootstrap)",
 [s(None,None,"slope, control during learning","bootstrap",ci=dict(level=.9,low=.43,high=.56)),s(None,None,"slope, ALM paAIP2 light on during learning","bootstrap",ci=dict(level=.9,low=.45,high=.64)),s(None,None,"slope, expert","bootstrap",ci=dict(level=.9,low=.77,high=1.35))],
 [e("slope, control during learning",.49,.07),e("slope, ALM paAIP2 light on",.53,.11),e("slope, expert",1.0,.35)],
 "Least-squares line of the standard deviation on the mean of first lick time over the first and last 100 trials of each session (legend). Tolerances are the wider arm of each printed 5 to 95% interval.")
c("fig1d-cue-association","ALM paAIP2 manipulation does not interfere with cue association.",
 "Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 4; Fig. 1d",
 "The ALM paAIP2 manipulation did not interfere with the cue association",
 [s(.571,None,"cue trials with against without light","two-sided rank sum test",None,"3 light-on and 5 light-off mice")],
 criterion="Absence, judged on the paper's test, a two-sided rank sum test over mice on the second day of cue association. The value per mouse is not named (open); the readings are (a) the median first lick time in cue trials, (b) the mean. Reproduced when p > 0.05 under the median, the measure M13 uses; the other is a variant.",**src())
c("fig1e-expert-execution","In expert mice, ALM paAIP2 manipulation does not change lick time.",
 "Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 4; Fig. 1e",
 "in expert mice trained for two weeks with a constant delay at 1.5 s (Methods), paAIP2 manipulation did not alter the distribution of lick timing",
 [s(.117,None,"100 trials before against 100 after light onset","bootstrap",None,"20 sessions from 4 mice")],
 criterion="Absence, judged on the paper's test, a bootstrap of the lick time in the 100 trials before against the 100 after the onset of blue light within a session. Reproduced when p > 0.05. The median lick time per block is used, as in Supplementary Fig. 3j and 3k.",**src())
c("figs3-expert-spiking-unperturbed","paAIP2 manipulation in expert mice does not change ongoing ALM spike rates or cue responses.",
 "Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 4; Supplementary Fig. 3g to 3o",
 "In vivo electrophysiological recording of ALM in expert mice confirmed that paAIP2 manipulation does not directly perturb ongoing spiking dynamics during behavior",
 [s(.43,None,"spike rate before against during the 1 s light pulse","two-sided signed rank test",None,"647 pyramidal neurons, 20 sessions, 4 mice"),s(.93,None,"cue response before against after light onset","two-sided signed rank test",None,"357 task-modulated neurons")],
 criterion="Absence, judged on the paper's tests (Supplementary Fig. 3i and 3n legends). (1) Per pyramidal neuron, mean rate in the 1 s before against the 1 s during each blue pulse. (2) Per task-modulated neuron, rate 100 to 150 ms after the cue minus baseline, before against after light onset. Two-sided signed-rank tests over neurons; reproduced when both have p > 0.05. The trials taken before and after are open; the 100 trials on each side, as in Supplementary Fig. 3j, are the main reading and all trials the other.")
c("fig1f-camk2a-cko","Knocking out CaMKII-alpha in adult ALM leaves cue association intact and prevents mice from delaying their lick.",
 "Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 5; Fig. 1f; Supplementary Table 3",
 "These mice learned cue association, yet were unable to delay lick timing",
 [s(.8570,None,"day 0, knockout against control",B,None,"6 and 6 mice"),s(.0440,None,"day 1",B),s(.0028,None,"day 2",B),s(.0062,None,"day 3",B)],
 criterion="Per day, knockout against control by M13, alpha 0.05/4 (Table 3). Reproduced when the knockout mean is lower with p < 0.0125 on days 2 and 3 and day 0 does not differ. Partially reproduced when one of the two passes.",**src())
c("fig2c-pt-required","paAIP2 manipulation of PT neurons in ALM, and of the PTupper or PTlower subtype alone, blocks delay learning.",
 "Results, Synaptic plasticity proteins in PT but not other glutamatergic cell types are required to learn new lick timing, paragraph 2; Fig. 2c; Supplementary Table 3",
 "paAIP2 manipulation of PT neurons in ALM completely blocked delay learning without affecting the variability of cue-triggered lick, similar to the bulk manipulation across cell types",
 [s(.0002,"<","PT (both types), day 3",B,None,"5 light-off and 4 light-on mice"),s(.0002,"<","PTupper, day 3",B,None,"6 light-off and 10 light-on mice"),s(.0002,"<","PTlower, day 3",B,None,"6 light-off and 6 light-on mice"),s(.0048,None,"PT (both types), day 2",B),s(.0126,None,"PTupper, day 2",B),s(.0022,None,"PTlower, day 2",B)],
 criterion="Per group and day, light on against off by M13, alpha 0.05/4 (Table 3). Reproduced when the light-on mean is lower with p < 0.0125 on day 3 in all three groups; partially reproduced when in one or two.",**src())
c("fig2c-it-ct-not-required","paAIP2 manipulation of IT (layer 2/3 or 5) or CT neurons does not block learning.",
 "Results, Synaptic plasticity proteins in PT but not other glutamatergic cell types are required to learn new lick timing, paragraph 2; Fig. 2c; Supplementary Table 3",
 "paAIP2 manipulations in IT (layer 2/3 and 5 IT neurons) or CT neurons did not block learning, despite a larger number of manipulated neurons",
 [s(.9398,None,"IT layer 2/3, day 3",B,None,"6 light-off and 6 light-on mice"),s(.8474,None,"IT layer 5, day 3",B,None,"8 light-off and 10 light-on mice"),s(.0608,None,"CT, day 3",B,None,"6 light-off and 7 light-on mice")],
 criterion="Absence, judged on the paper's test (M13, alpha 0.05/4, Table 3). Reproduced when no day from 1 to 3 passes in any of the three groups; not reproduced when any does.",**src())
c("figs6-manipulated-counts","About 2,700 PT, 5,464 IT and 4,601 CT neurons per animal express paAIP2.",
 "Results, Synaptic plasticity proteins in PT but not other glutamatergic cell types are required to learn new lick timing, paragraph 2; Supplementary Fig. 6",
 "observed 2,700 ± 208 manipulated PT neurons per animal (mean ± SEM; see Supplementary Fig. 6 ). In contrast ... (5464 ± 622 manipulated IT neurons/animal and 4601 ± 714 manipulated CT neurons/animal, mean ± SEM",
 expected=[e("manipulated PT neurons per animal",2700,208),e("manipulated IT neurons per animal",5464,622),e("manipulated CT neurons per animal",4601,714)])
c("fig2e-sltp-blocked","Glutamate uncaging enlarges spines of both PT and IT neurons persistently, and blue light on paAIP2 blocks this structural LTP in both.",
 "Results, Synaptic plasticity proteins in PT but not other glutamatergic cell types are required to learn new lick timing, paragraph 4; Fig. 2e; Supplementary Fig. 4c, 4e and 4f",
 "exposure to blue light (0.5 mW/mm 2 , 0.25 Hz) during glutamate uncaging blocked this sLTP in both PT and IT cells",
 [s(.002,"<","sustained phase, IT light on against off",B,None,"13 light-on and 14 light-off"),s(.002,None,"sustained phase, PT light on against off",B,None,"12 light-on and 12 light-off")],
 criterion="Spine volume change 15 to 20 min after uncaging (sustained phase, Supplementary Fig. 4c legend), light on against off, two-sided bootstrap of the mean. Reproduced when it is lower with light on at p < 0.05 after Bonferroni in both cell types.",**src())
c("fig2g-crispr-ko","CRISPR/Cas9 knockout of CaMKII-alpha in PTupper neurons blocks delay learning, with no effect on cue association; knockout in IT neurons does not affect learning.",
 "Results, Synaptic plasticity proteins in PT but not other glutamatergic cell types are required to learn new lick timing, paragraph 5; Fig. 2g; Supplementary Table 3",
 "PT upper -specific knockout of CaMKIIα blocked delay learning without any effect on cue association, whereas IT-specific knockout did not affect learning",
 [s(.2756,None,"PTupper, day 0",B,None,"7 and 7 mice"),s(.0004,None,"PTupper, day 3",B),s(.0002,"<","PTupper, day 6",B),s(.4296,None,"IT (layer 5), day 6",B,None,"5 and 5 mice")],
 criterion="Knockout against control per day by M13, alpha 0.05/7 (Table 3). Reproduced when PTupper knockout is lower at that level on day 6 and does not differ on day 0, and no IT day passes. Partially reproduced when only the PTupper or only the IT part holds.",**src())
c("fig2h-cofilin-ptupper","Light inactivation of Cofilin in PTupper neurons blocks learning, against both no light and light on unconjugated SuperNova.",
 "Results, Synaptic plasticity proteins in PT but not other glutamatergic cell types are required to learn new lick timing, paragraph 6; Fig. 2h; Supplementary Table 3",
 "PT upper -specific expression of Cofilin-SuperNova and orange light illumination (595 nm, 0.75 mW, 1 min every 10 min) during the delay training blocked learning without affecting cue-triggered licks",
 [s(.0002,"<","light off against on, day 6",B,None,"7 light-off and 6 light-on mice"),s(.0002,"<","Cofilin-SN against unconjugated SN, light on, day 6",B,None,"6 and 6 mice")],
 criterion="Per day by M13, alpha 0.05/14 (Table 3). Reproduced when Cofilin-SN light on is lower than both comparison groups at that level on day 6 (Fig. 2h marks a day only when both comparisons pass).",**src())
c("fig2h-cofilin-it-ct","Inactivating Cofilin in IT or CT neurons does not affect learning.",
 "Results, Synaptic plasticity proteins in PT but not other glutamatergic cell types are required to learn new lick timing, paragraph 6; Fig. 2h; Supplementary Table 3",
 "manipulating Cofilin in IT or CT neurons did not affect learning",
 [s(.4750,None,"IT (layer 5), light off against on, day 6",B,None,"5 light-off and 7 light-on mice"),s(.8820,None,"CT, light off against on, day 6",B,None,"6 light-off and 7 light-on mice"),s(.7214,None,"IT, Cofilin-SN against unconjugated, day 6",B),s(.9074,None,"CT, Cofilin-SN against unconjugated, day 6",B)],
 criterion="Absence, judged on the paper's test (M13, alpha 0.05/14, Table 3). Reproduced when no day passes for both comparisons in either cell type, the rule Fig. 2h uses for its star; any single comparison that passes is reported.",**src())
c("fig2j-pt-cortexwide-cko","Knocking out CaMKII-alpha in PT neurons across the neocortex prevents mice from increasing the delay.",
 "Results, Synaptic plasticity proteins in PT but not other glutamatergic cell types are required to learn new lick timing, paragraph 7; Fig. 2j; Supplementary Table 3",
 "PT CaMKIIα cKO mice failed to learn to increase the delay",
 [s(.0015,None,"PT knockout against control, day 3",B,None,"7 knockout and 11 control mice"),s(.0012,None,"PT knockout against control, day 5",B),s(.0001,None,"PT knockout against control, day 6",B),s(.0006,None,"PT against IT knockout, day 6",B,None,"7 and 7 mice")],
 criterion="Per day by M13, alpha 0.05/21 (Table 3), after leaving out mice whose maximum difference between cue and no-cue lick CDFs on days 1 to 3 is below 0.3 (Methods, Tamoxifen induction). Reproduced when the PT knockout mean is lower than control at that level on day 6.",**src())
c("fig2j-it-cortexwide-cko","Knocking out CaMKII-alpha in most IT neurons across the neocortex does not prevent learning.",
 "Results, Synaptic plasticity proteins in PT but not other glutamatergic cell types are required to learn new lick timing, paragraph 7; Fig. 2j; Supplementary Table 3",
 "IT CaMKIIα cKO mice were still able to learn to delay lick timing despite the cortex-wide loss of CaMKIIα in major IT neurons",
 [s(.0545,None,"IT knockout against control, day 3",B,None,"7 knockout and 11 control mice"),s(.004,None,"IT knockout against control, day 6, not significant at 0.05/21",B)],
 criterion="Absence, judged on the paper's test (M13, alpha 0.05/21, Table 3, same exclusion as the PT claim). Reproduced when no day passes; not reproduced when any does. The size and sign of the day 6 difference are reported.",**src())
c("figs3-4-excitability-spines","paAIP2 with blue light does not change the excitability of PTupper neurons, their spine density or their spine volume.",
 "Results, CaMKII activity in ALM is necessary to learn new lick timing, paragraph 2; Supplementary Fig. 3a to 3f and 4g to 4i",
 "blocks the induction of synaptic plasticity under blue light 43 without a significant difference in the excitability of neurons (Supplementary Fig. 3a-f ) 45 , spine density along the dendrites, or average spine volumes",
 [s(.97,None,"action potentials at 400 pA","two-sided ranksum test",None,"13 stimulated and 12 unstimulated cells"),s(.123,None,"action potential threshold","two-sided ranksum test"),s(.398,None,"action potential half-width","two-sided ranksum test"),s(.780,None,"time to first half-width","two-sided ranksum test")],
 criterion="Absence, judged on the paper's tests, two-sided rank-sum tests over cells for the four slice measures and a two-sided hierarchical bootstrap for spine density and volume. Reproduced when all have p > 0.05.")

# ---------------- neural, learning
c("recording-counts","ALM recordings hold 8,251 putative pyramidal neurons from 30 control mice in training, 1,623 from 5 expert mice, and 826, 986 and 741 from mice with paAIP2 in PTupper (6 mice), PTlower (7) and IT (10) neurons.",
 "Results, Evolution of ALM dynamics during delay learning, paragraphs 1 (counts of control and expert mice), and Distinct influence of cell-type plasticity manipulations on ALM dynamics, paragraph 2; Supplementary Table 3",
 "(8251 putative pyramidal neurons, 30 mice; with rigorous spike-sorting quality control to minimize potential confounds from recording drifts; Fig. 3 , Supplementary Fig. 7 and 8 ). For comparison, we also recorded from expert mice trained for at least one week at a constant delay (0.75 or 1 s; 1,623 pyramidal neurons, 5 mice) ... 6, 7, and 10 mice, 826, 986, and 741 putative pyramidal neurons, respectively",
 expected=[e("pyramidal neurons, control mice in training",8251,825.1),e("pyramidal neurons, expert mice",1623,162.3),e("pyramidal neurons, PTupper paAIP2",826,82.6),e("pyramidal neurons, PTlower paAIP2",986,98.6),e("pyramidal neurons, IT paAIP2",741,74.1),e("control mice in training",30,3),e("expert mice",5,.5),e("PTupper paAIP2 mice",6,.6),e("PTlower paAIP2 mice",7,.7),e("IT paAIP2 mice",10,1)],
 criterion="Units by M1, groups by condition. The per-day counts of Supplementary Table 3 (control pyramidal 2000, 1204, 1363, 1366, 771, 836, 711 for days 0 to 6) are reported beside the counts found.")
c("figs9a-task-modulated-stable","The proportion of task-modulated neurons stays similar across learning stages, about three quarters of pyramidal neurons.",
 "Results, Evolution of ALM dynamics during delay learning, paragraph 2; Supplementary Fig. 9a to 9c; Supplementary Table 3",
 "remained similar (Supplementary Fig. 9a–c and Supplementary Table 3 ). Thus, the overall proportion of the task-modulated population was conserved throughout training",
 criterion="Absence, judged on the paper's comparison of each stage with day 0 by M8 at 0.05/4, cells classed by M5. Reproduced when no stage differs from day 0. The Kruskal-Wallis test across stages, which the panel prints as p = 0.032 for all modulated cells (0.74 positive, 0.12 negative), is reported under O4 and does not decide, since the paper calls the proportion stable with that value. Table 3 gives 1529 of 2000 cells on day 0 and 1149 of 1623 in experts, reported for comparison.")
c("fig3ce-cue-response-predicts-lick","During delay training, later licks follow weaker cue responses, and cue responses are weakest in trials without a lick.",
 "Results, Evolution of ALM dynamics during delay learning, paragraph 4; Fig. 3c to 3e",
 "during delay training, later licks were preceded by weaker cue responses, followed by slow ramping that converged on a similar pre-lick activity level ... In trials when animals failed to lick, cue response was even weaker and decayed to baseline",
 criterion="For days 1-2, 3-4 and 5-6, positively modulated cells (M5), PSTHs by M4, cue response by M6. Reproduced when in each of the three stages the cue response falls with lick time (fitted slope below 0) and the no-lick cue response is below that of every lick bin; partially reproduced when that holds in one or two stages. Bootstrap intervals (M8) are reported.")
c("fig3i-slope-days12","On days 1 and 2, delaying the lick by one second goes with an average fall of 11.4 spikes/s (SEM 1.7) in the cue response.",
 "Results, Evolution of ALM dynamics during delay learning, paragraph 5; Fig. 3g and 3i",
 "During the first two days, delaying licking by one second was associated with an average reduction of 11.4 ± 1.7 spikes per second (mean ± SEM) in the cue response (linear regression; ‘slope’ in Fig. 3gi; cue response is defined as spike rate at 200 ms after cue minus baseline)",
 expected=[e("slope of cue response on lick time, days 1-2",-11.4,1.7,"spikes/s per s")],
 criterion="Slope of M6 for days 1-2, as the mean over the M8 bootstrap (the point estimate on all cells is reported too). The tolerance is the paper's SEM. Bin position as O11.")
c("fig3i-slope-flattens","The slope of cue response against lick time moves toward zero with training, differing from days 1-2 by days 5-6 and in experts.",
 "Results, Evolution of ALM dynamics during delay learning, paragraph 5; Fig. 3i; Supplementary Table 3",
 "As training progressed, this slope approached zero, indicating that delayed licking was associated with progressively smaller changes in cue response",
 [s(.836,None,"days 1-2 against 3-4",HB),s(.002,"<","days 1-2 against 5-6",HB),s(.002,"<","days 1-2 against expert",HB)],
 criterion="Slopes by M6, compared with days 1-2 by M8 at 0.05/3. Reproduced when the slope is closer to zero at that level for both days 5-6 and expert; partially reproduced when for one.",dep=["fig3i-slope-days12"])
c("fig3h-intercept-falls","The predicted cue response at zero lick time (Y-intercept) falls over training.",
 "Results, Evolution of ALM dynamics during delay learning, paragraph 5; Fig. 3h; Supplementary Table 3",
 "the Y-intercept of the regression line decreased over training",
 [s(.064,None,"days 1-2 against 3-4",HB),s(.004,None,"days 1-2 against 5-6",HB),s(.002,"<","days 1-2 against expert",HB)],
 criterion="Intercepts by M6, compared with days 1-2 by M8 at 0.05/3. Reproduced when the intercept is lower at that level for both days 5-6 and expert; partially reproduced when for one.")
c("fig3j-max-lick-time-grows","The maximum possible lick time, where the regression line meets the no-lick cue response, grows from days 1-2 to days 5-6.",
 "Results, Evolution of ALM dynamics during delay learning, paragraph 5; Fig. 3j; Supplementary Table 3",
 "the slope progressively decreased too, expanding the dynamic range of possible lick times (Fig. 3g, j ; where the regression line meets the no-lick level)",
 [s(.304,None,"days 1-2 against 3-4",HB),s(.002,"<","days 1-2 against 5-6",HB)],
 criterion="Maximum possible lick time by M6, days 1-2 against 5-6 by M8 at 0.05/2. Reproduced when it is longer on days 5-6 at that level. Experts are left out, as in the paper, for too few no-lick trials.")
c("figs10c-prelick-invariant","Spike rate at lick onset does not depend on lick time in training and its intercept does not change across days.",
 "Results, Evolution of ALM dynamics during delay learning, paragraph 5; Supplementary Fig. 10c",
 "spike rate at the lick onset remained stable and was not modulated by lick timing",
 [s(.05,">","intercept across days",KW),s(.05,"<","slope, expert against days 1-2",HB,BF)],
 criterion="Rate at lick onset minus mean rate 0 to 0.5 s before the cue (Methods), fitted against lick time as in M6. Absence, judged on the paper's tests. Reproduced when the intercept does not differ across stages (Kruskal-Wallis p > 0.05) and the slope of days 3-4 and 5-6 does not differ from days 1-2 by M8 at 0.05/3. The unit of the Kruskal-Wallis test on a population intercept is open; (a) intercepts fitted per session, (b) per animal. The expert slope is reported.")
c("fig3f-expert-cue-response","In expert mice cue responses are weaker than during delay training and hardly depend on lick time.",
 "Results, Evolution of ALM dynamics during delay learning, paragraph 6; Fig. 3f, 3h and 3i",
 "cue responses were weaker than during delay training, and their correlation with lick timing became minimal",
 criterion="By M6. Reproduced when the expert intercept is lower than on days 1-2 (M8, 0.05/3) and the expert slope is closest to zero of the four stages.",dep=["fig3h-intercept-falls","fig3i-slope-flattens"])
c("fig3f-expert-temporal-scaling","In experts, activity between cue and lick is similar across lick times once time is scaled, except for licks before 0.3 s; earlier in training scaling does not align it.",
 "Results, Evolution of ALM dynamics during delay learning, paragraph 6; Fig. 3b to 3f, bottom",
 "temporal scaling (stretching or compressing activity between cue and lick to normalize the temporal axis) revealed similar activity regardless of lick time (except for licks before 0.3 s ... during earlier stages of learning, temporal scaling failed to align activity patterns",
 criterion="Spike times later than 0.1 s after the cue are scaled by (1 - 0.1)/(lick time - 0.1), earlier ones left (Methods), and PSTHs made by M4 with hierarchical-bootstrap SEM. The paper judges the match by eye. Two readings of similar are allowed by what it plots, (a) the SEM bands of the bins above 0.3 s overlap through most of the scaled cue-to-lick interval, (b) the slope of the warped cue response at 0.2 s on lick time has a bootstrap 95% interval that includes 0. Reproduced when experts meet the reading and days 1-2 do not.")
c("fig3l-lick-time-encoding","The proportion of neurons whose cue response encodes lick time is at chance on day 0, rises in delay training and returns toward chance in experts.",
 "Results, Encoding of lick time across learning stages in individual neurons, paragraph 2; Fig. 3l; Supplementary Table 3",
 "Neurons that significantly predicted upcoming lick time were at chance level during cue association, nearly doubled during the first two days of training, and then declined back toward chance levels in expert mice",
 [s(.0076,None,"across stages",KW),s(.012,None,"day 0 against 1-2",HB),s(.006,None,"day 0 against 3-4",HB),s(.052,None,"day 0 against 5-6",HB),s(.824,None,"day 0 against expert",HB)],
 criterion="Proportions by M7 under readings O2 and O3, Kruskal-Wallis under O4, stages against day 0 by M8 at 0.05/4 (O9). Reproduced when days 1-2 exceed day 0 at that level and experts do not differ from day 0; partially reproduced when the order holds without the significance of days 1-2. Chance is 0.05. The ratio of days 1-2 to day 0 is reported against \"nearly doubled\".")
c("fig3m-trial-encoding-stable","The proportion of neurons encoding trial number stays stable across learning stages.",
 "Results, Encoding of lick time across learning stages in individual neurons, paragraph 3; Fig. 3m; Supplementary Table 3",
 "The proportion of neurons encoding trial number remained stable across learning stages",
 [s(.444,None,"across stages",KW),s(.252,None,"day 0 against 1-2",HB),s(.132,None,"day 0 against 3-4",HB),s(.282,None,"day 0 against 5-6",HB),s(.896,None,"day 0 against expert",HB)],
 criterion="Absence, judged on the paper's tests (M7; Kruskal-Wallis with p > 0.05, then M8 against day 0 at 0.05/4). Reproduced when neither finds a difference. The unit of the Kruskal-Wallis test is open (O4); sessions, the unit at which a proportion is defined, is the main reading.")
c("fig3n-bias-decays","The baseline level of the cue response (bias, beta0) decays across training.",
 "Results, Encoding of lick time across learning stages in individual neurons, paragraph 2; Fig. 3n; Supplementary Table 3",
 "the default level of cue responses (bias or β 0 ) gradually decayed across sessions",
 [s(.0031,None,"across stages",KW),s(.076,None,"day 0 against 1-2",HB),s(.094,None,"day 0 against 3-4",HB),s(.006,None,"day 0 against 5-6",HB),s(.002,None,"day 0 against expert",HB)],
 criterion="Mean beta0 (M7) over task-modulated cells per stage, against day 0 by M8 at 0.05/4 (Fig. 3n, right). Reproduced when it is lower at that level for both days 5-6 and expert; partially reproduced when for one. The Wasserstein tests of the left panel (M9) are reported; their printed p-values are in the panel only and were not read.")
c("fig3o-lick-time-coefficient-shrinks","The spread of the lick-time coefficient across cells (median absolute deviation) shrinks over training.",
 "Results, Encoding of lick time across learning stages in individual neurons, paragraph 2; Fig. 3o; Supplementary Table 3",
 "The magnitude of β lick time , reflecting how strongly cue responses change as a function of lick time, also decreased during delay training, as evidenced by the progressively narrower cumulative distribution and a reduction in median absolute deviation (MAD; Fig. 3o )",
 [s(1.6e-7,None,"across stages",KW),s(.002,"<","day 0 against 1-2",HB),s(.002,"<","day 0 against 3-4",HB),s(.002,"<","day 0 against 5-6",HB),s(.002,"<","day 0 against expert",HB)],
 criterion="MAD of beta-lick-time (M7) over task-modulated cells per stage. Reproduced when the MAD is lower than on day 0 in every later stage (M8, 0.05/4) and falls from days 1-2 to 3-4 to 5-6; partially reproduced when only one of these holds. The distributions of days 1-2 and 5-6 are also compared by M9 under O5 (Supplementary Fig. 10i prints p = 0.0001 for the model without motion energy).")
c("fig3o-shuffle-control","Shuffling the trial order of cue responses gives smaller regression coefficients than the data.",
 "Methods, Regression analyses, paragraph 1; Fig. 3o, dashed line",
 "we shuffled the trial order of cue responses, which yielded significantly smaller coefficients, implying that cue responses carry genuine predictive information about lick time and trial number",
 criterion="M7 with the trial order of cue responses shuffled within cell. The paper names no test for this comparison; it plots the shuffle against each distribution and compares distributions by M9 and spreads by M8. Reproduced when the MAD of beta-lick-time in the data exceeds that of the shuffle by M8 at p < 0.05 for delay-training days, and the same for beta-trial.",dep=["fig3o-lick-time-coefficient-shrinks"])
c("fig3p-trial-coefficient-expert","The magnitude of the trial-number coefficient is smaller in expert mice than at the start of training.",
 "Results, Encoding of lick time across learning stages in individual neurons, paragraph 3; Fig. 3p; Supplementary Table 3",
 "the magnitude of β trial is smaller in expert mice (Fig. 3m, p ; black trace vs others)",
 [s(.0082,None,"across stages",KW),s(.256,None,"day 0 against 1-2",HB),s(.228,None,"day 0 against 3-4",HB),s(.08,None,"day 0 against 5-6",HB),s(.002,"<","day 0 against expert",HB)],
 criterion="Beta-trial (M7) over task-modulated cells. The legend says the format is that of Fig. 3n, whose bar is a mean, while the claim is about magnitude, as the MAD of Fig. 3o; the readings are (a) the MAD and (b) the mean of the absolute value. Reproduced when the expert value is lower than day 0 by M8 at 0.05/4.")
c("figs10i-motion-energy","The shrinking of the lick-time coefficient over training persists when tongue, jaw and nose motion energy are added as regressors.",
 "Results, Encoding of lick time across learning stages in individual neurons, paragraph 2; Supplementary Fig. 10f to 10i",
 "This reconfiguration in cue response persisted even when including orofacial motion energy, calculated over the same window as spike rate, as a regressor",
 [s(.0006,None,"beta-lick-time distribution, days 1-2 against 5-6, model with motion energy","Wasserstein two-sample permutation test"),s(.0001,None,"same, model without motion energy","Wasserstein two-sample permutation test")],
 criterion="M7 with three more regressors, the summed squared vertical and horizontal velocity of tongue, jaw and nose 0.05 to 0.2 s after the cue (Methods). Reproduced when the beta-lick-time distributions of days 1-2 and 5-6 differ by M9 (p < 0.05) and the MAD is lower on days 5-6. Needs the videography tracking. The p-values are printed in the panel.")
c("figs9e-cv-stable","The across-trial coefficient of variation of cue responses does not change significantly across training stages.",
 "Results, Encoding of lick time across learning stages in individual neurons, paragraph 4; Supplementary Fig. 9e",
 "the CV of cue responses did not change significantly across training stages, showing only a trend toward being highest in expert animals",
 criterion="Absence, judged on the paper's test, a Kruskal-Wallis test across stages, which the panel prints as p = 0.47, with no stage differing from day 0 by M8 at 0.05/4. Per cell, CV is the standard deviation over the mean of the M7 cue response across trials. Reproduced when p > 0.05. Cells as O3, unit of the test as O4; (b), task-modulated cells, and cells as the unit are the main reading, since a CV is defined per cell.")
c("figs9-baseline-prelick","Baseline and pre-lick activity show no change in level over training and no lick-time encoding above chance, though both include cells that encode trial number.",
 "Results, Encoding of lick time across learning stages in individual neurons, paragraph 5; Supplementary Fig. 9f to 9m",
 "Similar regression analyses of baseline spike rate and pre-lick activity (100 ms before lick minus baseline) did not reveal a change in bias or an above-chance proportion of cells encoding lick time over training, although both included cells that encoded trial number",
 criterion="M7 with the response replaced by the rate 0 to 1 s before the cue, or by the rate 0 to 0.1 s before the lick minus baseline. Reproduced when, for both, the mean level does not differ across stages (Kruskal-Wallis p > 0.05; the panels print 0.14 and 0.69), the 95% bootstrap interval of the proportion encoding lick time is not wholly above 0.05 in any stage, and the proportion encoding trial number is above 0.05. The panel for pre-lick activity marks days 1-2 to 5-6 as higher than day 0 (Kruskal-Wallis p = 0.01), which is a comparison with day 0 and not with chance; it is reported.")
c("figs10d-population-correlation","ALM population activity is highly correlated across time points after the cue, between trials with different lick times.",
 "Results, Evolution of ALM population activity, paragraph 1; Supplementary Fig. 10d",
 "Pearson’s correlations of ALM population activity were high across time points after the cue, indicating that a similar population of neurons",
 criterion="Control neurons of days 1 to 3 (n = 3018), cells by time matrices for the 0.45 to 0.6 s bin and the 0.3 to 0.45, 0.6 to 0.75, 0.75 to 0.9 and 0.9 to 1.05 s bins (M4), Pearson's correlation across cells for every pair of times (Methods; legend). The paper gives no threshold for high. The comparison its panels show is used. Reproduced when, for all four pairs, the mean correlation between times after the cue and before the lick exceeds the mean correlation between those times and pre-cue times.")

# ---------------- modes
c("fig4a-predictive-mode","Along the predictive mode activity jumps after the cue by an amount that is larger for earlier licks, then builds to a common level before the lick; in no-lick trials the response is weaker and decays.",
 "Results, Evolution of ALM population activity, paragraph 2; Fig. 4a",
 "Projections onto this mode showed a transient increase immediately after the cue, with response amplitude predicting subsequent lick time, consistent with the mode’s definition (Fig. 4a ). This transient was followed by a gradual buildup of activity that converged to a consistent level before lick initiation. In no-lick trials, the cue response was weaker, and activity decayed back to baseline",
 criterion="M10 on control mice, days 1 to 3, bins from 0.15 to 0.75 s, cells under O6. Reproduced when (1) the projection at 0.2 s after the cue falls with lick time (slope below 0 in at least 95% of M8 iterations), (2) the spread across bins is smaller at the lick than at 0.2 s after the cue, and (3) the no-lick projection at 0.2 s is below every lick bin's. Partially reproduced when (1) holds with one of the others.")
c("fig4b-invariant-mode","Along the invariant mode the cue response varies little with lick time, and activity attenuates and stays sustained, without ramping to the lick.",
 "Results, Evolution of ALM population activity, paragraph 3; Fig. 4b",
 "Projections of ALM activity onto this invariant mode revealed a cue response with minimal amplitude variation across trials with different lick times, consistent with the definition of the mode (Fig. 4b ). Notably, unlike the predictive mode , activity along this invariant mode did not ramp toward the lick but instead attenuated yet remained sustained after the cue",
 criterion="M10 as for the predictive mode. Reproduced when (1) the range across lick bins of the projection at 0.2 s after the cue is smaller than along the predictive mode, and (2) for bins from 0.45 s on, the projection at the lick is below its cue peak and above baseline (0), by M8 95% intervals. Partially reproduced when one holds.",dep=["fig4a-predictive-mode"])
c("figs12-two-modes-variance","The two modes together account for over half of population activity (55.1%).",
 "Results, Evolution of ALM population activity, paragraph 4; Supplementary Fig. 12c and 12d",
 "accounted for over half of the population activity (mean: 55.1%; 95% CI: 47.5–62.6; proportion of squared sum activity explained",
 [s(None,None,"activity explained by both modes","hierarchical bootstrap",ci=dict(level=.95,low=47.5,high=62.6,unit="%"))],
 [e("activity explained by the two modes",55.1,7.6,"%")],
 "Sum of the activity explained by the two modes (M10), as the mean over M8 iterations, under the readings of O7 and O6. The cells are open too, since the passage follows Fig. 4 (control, 2135 cells) and cites Supplementary Fig. 12 (untagged, 2042 cells); both are run. The tolerance is the wider arm of the printed 95% interval.")
c("figs13de-uncued-licks","Spontaneous licks without a cue reach the lick state without the strong early activity along either mode that cued licks show.",
 "Results, Evolution of ALM population activity, paragraph 5; Fig. 4c; Supplementary Fig. 13d and 13e",
 "Spontaneous licks without cues (uncued licks) also reached the lick-initiation state, but via trajectories lacking a strong cue-driven activity at the trial onset",
 [s(.001,"<","activity explained by the predictive mode, cued against uncued licks","hierarchical bootstrap"),s(.001,None,"activity explained by the invariant mode, cued against uncued licks","hierarchical bootstrap")],
 criterion="Activity explained by each mode (M10) at 0.5 s before the lick, cued trials with licks at 0.60 to 0.75 s against first licks in no-cue trials, by the one-sided bootstrap of the legend (null, cued similar to or smaller than uncued). Reproduced when p < 0.05 for both modes; partially reproduced for one. The p-values are printed in the panels. Rates as O7 (i) or (ii).")
c("fig4d-angle-amplitude","In the plane of the two modes, the state 0.2 s after the cue turns away from the lick state and shrinks in amplitude as lick time gets later.",
 "Results, Evolution of ALM population activity, paragraph 7; Fig. 4d",
 "cue-evoked responses in later-lick trials are smaller in amplitude and deviate in angle from the lick-initiation state",
 [s(.001,"<","slope of angle on lick time greater than 0","hierarchical bootstrap",None,"2135 cells"),s(.001,"<","slope of amplitude on lick time less than 0","hierarchical bootstrap",None,"2135 cells")],
 criterion="M11 on control mice, days 1 to 3, bins from 0.15 to 0.75 s, cells under O6. The p-value is the share of M8 iterations with a slope of the wrong sign. Reproduced when p < 0.05 for a rising angle and for a falling amplitude; partially reproduced for one.",dep=["fig4a-predictive-mode","fig4b-invariant-mode"])
c("fig4eh-two-attractor-model","A two-dimensional model with a baseline and a lick attractor reproduces the ALM pattern; smaller cue inputs, turned away from the lick state, give later licks, and too weak an input gives none.",
 "Results, Evolution of ALM population activity, paragraphs 6 and 7; Fig. 4e to 4h",
 "the amplitude and angle of the cue response in this subspace critically determine the subsequent ramping dynamics and the timing and occurrence of the lick (Fig. 4g, h )",
 data="elsewhere",where="GitHub inagaki-lab/Majumder_et_al, Two_attarctors_model.m at commit b9a84be5 (Zenodo doi:10.5281/zenodo.20314082)",
 criterion="Simulation with the parameters of Two_attarctors_model.m (Euler step 1 ms, 3 s, input 0.2 s, inputs reduced in steps of 22.5 from 220 with the angle turned by 0.01 pi per step). Lick time is when the predictive-axis state passes 99% of the lick attractor (Methods; code). Reproduced when lick time rises as amplitude falls and as the angle at 0.2 s grows, and the weakest input returns to baseline.")
c("figs13h-model-angle-limits-lick-time","In the model, turning the cue input away from the lick state lengthens the maximum possible lick time.",
 "Results, Distinct influence of cell-type plasticity manipulations on ALM dynamics, paragraph 5; Supplementary Fig. 13h",
 "the reduced angular change limits the ability to generate late licks (Supplementary Fig. 13h ), as lick timing depends solely on amplitude and cannot be delayed once it falls below the threshold required to cross the saddle point",
 data="elsewhere",where="GitHub inagaki-lab/Majumder_et_al, Two_attarctors_model.m at commit b9a84be5 (Zenodo doi:10.5281/zenodo.20314082)",
 criterion="The model of Fig. 4 with input angles 0, 0.075 pi and 0.15 pi from the lick direction (printed in Supplementary Fig. 13h) and the input amplitude varied; lick time at 99% of the lick state. The longest lick time before the input fails to cross the saddle is read for each angle. Reproduced when it rises with the angle. The repository's script holds other angles, so the sweep is set from the figure; the amplitude step is a standard choice, fine enough to find the threshold.",dep=["fig4eh-two-attractor-model"])

# ---------------- opto-tagging
c("fig5-tagged-counts","Opto-tagging finds 149 putative PTupper neurons among 2,988 cells of 12 mice and 108 putative PTlower neurons among 2,460 cells of 8 mice.",
 "Results, Dissociable activity patterns of PT subtypes during delay learning, paragraph 2; Methods, Opto-tagging; Fig. 5c and 5f",
 "we identified 149 putative PT upper neurons (out of 2,988 recorded cells; n = 12 mice), and 108 putative PT lower neurons (out of 2460 recorded cells; n = 8 mice) over the first six days of delay training",
 expected=[e("tagged PTupper neurons",149,14.9),e("cells recorded in PTupper mice",2988,298.8),e("tagged PTlower neurons",108,10.8),e("cells recorded in PTlower mice",2460,246)],
 criterion="Tagging criteria from the Methods, light-evoked rate in the 5 ms after pulse onset with Poisson probability <= 0.0001 given the 1 s before, median first-spike latency < 10 ms, and waveform correlation > 0.85 between evoked and preceding spikes. They need the light-pulse times and waveforms; if the dataset holds only labels, the labels are counted and that is said.")
c("fig5g-pt-more-modulated","A larger proportion of both PTupper and PTlower neurons than of untagged neurons is task-modulated.",
 "Results, Dissociable activity patterns of PT subtypes during delay learning, paragraph 3; Fig. 5g",
 "the proportion of task-modulated PT neurons exceeded that of simultaneously recorded untagged putative pyramidal neurons",
 criterion="M5 on 5191 untagged, 149 PTupper and 108 PTlower neurons (Fig. 5 legend), each PT type against untagged by M8 at p < 0.05 after Bonferroni (O10). Reproduced when both are higher at that level; partially reproduced when one is. The p-values are printed in the panel only and were not read.",dep=["fig5-tagged-counts"])
c("fig5h-pt-patterns","PTupper neurons show a transient cue response and then attenuated, sustained activity until the lick, while PTlower neurons ramp up from cue to lick.",
 "Results, Dissociable activity patterns of PT subtypes during delay learning, paragraph 4; Fig. 5h",
 "PT upper neurons exhibit a transient cue response followed by attenuated but sustained activity until the lick, resembling the invariant mode (Fig. 5h , middle, and see Fig. 4b ). In contrast, PT lower neurons exhibited a ramping increase in spike rate from cue to lick, resembling the predictive mode",
 criterion="M4 grand averages of positively modulated PTupper (n = 33) and PTlower (n = 32) neurons with M8 SEM. The paper gives no measure for this panel; its definitions of cue response (rate at 0.2 s after the cue) and pre-lick activity (0 to 0.1 s before the lick), both minus baseline, are used, in bins from 0.45 s on. Reproduced when pre-lick activity is above the cue response in PTlower and not above it in PTupper; partially reproduced when one holds. M8 intervals are reported.",dep=["fig5-tagged-counts"])
c("fig5i-ptlower-encode-lick-time","A higher proportion of PTlower neurons than of PTupper or untagged neurons encodes lick time in the cue response.",
 "Results, Dissociable activity patterns of PT subtypes during delay learning, paragraph 5; Fig. 5i",
 "a higher proportion of PT lower neurons encoded lick timing from the cue compared to PT upper or untagged cells",
 criterion="M7 on all untagged, PTupper and PTlower neurons (n = 5191, 149, 108), readings of O2. PTlower against each of the others by M8 at p < 0.05 after Bonferroni (O10). Reproduced when PTlower is higher in both comparisons; partially reproduced when in one. The p-values are printed in the panel only and were not read.",dep=["fig5-tagged-counts"])
c("fig5jk-modes-in-pt","The predictive mode explains almost none of PTupper activity and the invariant mode almost none of PTlower activity.",
 "Results, Dissociable activity patterns of PT subtypes during delay learning, paragraph 5; Fig. 5j and 5k; Supplementary Fig. 12c and 12d",
 "The variance explained by the predictive and invariant mode was near zero in PT upper and PT lower neurons, respectively",
 criterion="Modes defined within each group's own pseudo-population (Supplementary Fig. 12c legend, \"their own predictive mode\"), by M10; activity explained under O7. Reproduced when the predictive mode explains less in PTupper than in PTlower, and the invariant mode less in PTlower than in PTupper, by M8 at p < 0.05 after Bonferroni (O10). Partially reproduced when one holds. Near zero has no number in the text; the medians are reported. Groups are 2042 untagged, 78 PTupper and 68 PTlower cells in Supplementary Fig. 12, against 5191, 149 and 108 in the Fig. 5 legend. The p-values of Fig. 5j and 5k are in the panels only and were not read.",dep=["fig5-tagged-counts"])
c("figs12a-ptlower-low-dimensional","PTlower neurons need fewer principal components than untagged neurons to explain 80% of the variance.",
 "Supplementary Fig. 12a",
 "PT lower neurons require significantly fewer PCs to explain 80% of the variance (two-sided hierarchical bootstrap)",
 [s(.002,"<","untagged against PTlower",HB)],
 criterion="M12 on the untagged, PTupper and PTlower pseudo-populations, counting PCs for 80% of the variance. Reproduced when PTlower needs fewer than untagged by M8 at p < 0.05. The number of cells per draw is open, as 500 (Methods) exceeds the tagged groups; groups are matched to the smallest one, or not matched. The lick bin is open too; the three bins of Supplementary Fig. 14 are the readings. The panel prints p < 0.002 for PTlower and 0.098 for PTupper.",dep=["fig5-tagged-counts"])

# ---------------- manipulations with recording
c("figs13a-behaviour-in-recordings","In the recorded mice too, paAIP2 in PTupper or PTlower neurons blocks learning by day 3, and in IT neurons it does not.",
 "Results, Distinct influence of cell-type plasticity manipulations on ALM dynamics, paragraph 2; Supplementary Fig. 13a; Supplementary Table 3 (headed Supplementary Fig. 12a)",
 "Replicating the results of Fig. 2 , PT but not IT manipulation blocked learning even during recording",
 [s(.0002,"<","control against PTupper, day 3",B,None,"10 and 6 mice"),s(.0008,None,"control against PTlower, day 3",B,None,"10 and 7 mice"),s(.9172,None,"control against IT, day 3",B,None,"10 and 10 mice"),s(.0056,None,"control against PTupper, day 2",B),s(.0002,"<","control against PTlower, day 2",B)],
 criterion="M13 on the recorded sessions, each group against control per day, alpha 0.05/12 (Table 3). Reproduced when on day 3 PTupper and PTlower are lower than control at that level and IT is not different; partially reproduced when one PT type passes and IT does not differ. Control mice as O8.")
c("figs9r-proportions-unchanged","On day 3 of paAIP2 manipulation the proportions of task-modulated, lick-time encoding and trial-encoding neurons, and the size and CV of the cue response, do not differ between conditions.",
 "Results, Distinct influence of cell-type plasticity manipulations on ALM dynamics, paragraph 3; Supplementary Fig. 9n to 9r",
 "The proportion of task-modulated neurons remained unchanged across manipulation conditions, even on the third day of training with paAIP2 manipulation",
 [s(.05,">","mean cue response across conditions",KW),s(.05,">","CV of cue response across conditions",KW)],
 criterion="Absence, judged on the paper's test, a Kruskal-Wallis test across control, PTupper, PTlower and IT on day 3 for each of the five measures (M5, M7; the panels print p = 0.45 cue response, 0.73 CV, 0.51 lick-time cells, 0.38 trial cells, 0.83 task-modulated). Reproduced when all have p > 0.05. The unit of the test is O4; cells for the two per-cell measures and sessions for the three proportions are the main reading. Control as O8.")
c("fig6c-ptlower-lick-time-coefficient","Blocking plasticity in PTlower neurons keeps the lick-time coefficient large on day 3; its distribution differs from control, unlike with PTupper or IT manipulation.",
 "Results, Distinct influence of cell-type plasticity manipulations on ALM dynamics, paragraph 3; Fig. 6c",
 "the relationship between cue responses and lick timing, β lick time , was significantly different in the PT lower paAIP2 condition (Fig. 6c , magenta line). ... In contrast, this magnitude of β lick time remained high in PT lower paAIP2 condition on the third day of training",
 [s(.05,"<","PTlower paAIP2 against control, day 3","two-sided Wasserstein two-sample permutation test",BF)],
 criterion="Beta-lick-time (M7) over task-modulated cells of day 3, each condition against control by M9, p < 0.05 after Bonferroni over 3 comparisons. Reproduced when PTlower differs from control with a larger spread (MAD, as Fig. 3o) and PTupper and IT do not differ; partially reproduced when PTlower differs with a larger spread and another condition does too. Control as O8. The exact p-values are printed in the panel only and were not read; the bound is the legend's threshold for the star.")
c("fig6d-trial-coefficient-similar","The trial-number coefficient is similar across manipulation conditions on day 3.",
 "Results, Distinct influence of cell-type plasticity manipulations on ALM dynamics, paragraph 4; Fig. 6d",
 "The β trial was similar across conditions",
 criterion="Absence, judged on the paper's test, beta-trial (M7) over task-modulated cells of day 3, each condition against control by M9 at p < 0.05 after Bonferroni over 3 comparisons. Reproduced when none differs. Control as O8. The p-values are printed in the panel only and were not read.")
c("fig6e-predictive-mode-preserved","Activity along the predictive mode is preserved under paAIP2 manipulation of PTupper, PTlower or IT neurons.",
 "Results, Distinct influence of cell-type plasticity manipulations on ALM dynamics, paragraph 5; Fig. 6e; Supplementary Fig. 13b",
 "Projections along the predictive mode were preserved across conditions",
 [s(.94,None,"PTupper paAIP2 against control",HB,None,"384 and 2135 cells"),s(.874,None,"PTlower paAIP2 against control",HB,None,"253 and 2135 cells"),s(.724,None,"IT paAIP2 against control",HB,None,"510 and 2135 cells")],
 criterion="Absence, judged on the paper's test, activity explained by each condition's own predictive mode (M10, days 1 to 3) against control by M8 at 0.05/3. Reproduced when none differs. The window and rates are open (O7) and the cells (O6); (a) with (i) is the main reading, being the closest to the Methods' wording, and the others are shown. Control as O8 (a).")
c("fig6f-invariant-mode-reduced","Activity along the invariant mode is reduced when plasticity is blocked in PTupper neurons, not in PTlower or IT neurons.",
 "Results, Distinct influence of cell-type plasticity manipulations on ALM dynamics, paragraph 5; Fig. 6f; Supplementary Fig. 13c",
 "projections along the invariant mode were selectively reduced in the PT upper paAIP2 condition",
 [s(.012,None,"PTupper paAIP2 against control",HB,None,"384 and 2135 cells"),s(.282,None,"PTlower paAIP2 against control",HB,None,"253 and 2135 cells"),s(.682,None,"IT paAIP2 against control",HB,None,"510 and 2135 cells")],
 criterion="Activity explained by each condition's own invariant mode (M10, days 1 to 3) against control by M8 at 0.05/3, under O6 and O7. Reproduced when PTupper is lower at that level and PTlower and IT do not differ; partially reproduced when PTupper is lower and another condition differs too. Control as O8 (a).")
c("fig6h-ptupper-angle-flat","With plasticity blocked in PTupper neurons, the angle of the cue response in the two-mode plane does not change with lick time, unlike in controls.",
 "Results, Distinct influence of cell-type plasticity manipulations on ALM dynamics, paragraph 5; Fig. 6g and 6h",
 "we measured the angle of the cue response in the 2D subspace (as in Fig. 4d ), which did not differ across lick times in the PT upper paAIP2 condition, unlike in controls",
 criterion="M11 in PTupper paAIP2 mice, days 1 to 3 (384 cells), with the one-sided bootstrap of the legend (null, slope of angle on lick time below 0). Reproduced when p >= 0.05 for PTupper and p < 0.05 for control; not reproduced when PTupper passes. The PTupper p-value is printed in the panel only and was not read. Cells as O6.",dep=["fig4d-angle-amplitude"])
c("figs13g-ptlower-it-angle","With plasticity blocked in PTlower or IT neurons, the angle of the cue response still increases with lick time.",
 "Supplementary Fig. 13f and 13g",
 "Quantification of activity state location 0.2 s after cue onset in the 2D plot for conditions shown in f. The angle increases as lick time becomes later",
 [s(.049,None,"PTlower paAIP2, slope of angle on lick time","hierarchical bootstrap"),s(.002,None,"IT paAIP2, slope of angle on lick time","hierarchical bootstrap")],
 criterion="M11 in PTlower and IT paAIP2 mice, days 1 to 3, by the one-sided bootstrap of the legend. Reproduced when p < 0.05 with a rising angle in both; partially reproduced for one. The p-values are printed in the panel. Cells as O6.",dep=["fig4d-angle-amplitude"])
c("fig6i-it-dimensionality","Blocking plasticity in IT neurons lowers the variance explained by the first principal component of ALM activity and raises its dimensionality, against control and both PT conditions.",
 "Results, Distinct influence of cell-type plasticity manipulations on ALM dynamics, paragraph 7; Fig. 6i; Supplementary Fig. 14b to 14j",
 "the IT paAIP2 condition showed significantly reduced variance explained by the first principal component and increased dimensionality",
 [s(.01,"<","variance explained by PC1, IT against each other condition, licks at 0.3 to 0.45 s",HB),s(.002,"<","PCs for 90% of variance, IT against each other condition, licks at 0.3 to 0.45 s",HB),s(.002,"<","participation ratio, IT against each other condition, licks at 0.3 to 0.45 s",HB)],
 criterion="M12 for days 1 to 3 (Supplementary Table 3 lists the manipulation recordings on these days), licks at 0.3 to 0.45 s, with 0.45 to 0.6 s as the paper's second bin. Reproduced when IT has lower PC1 variance and needs more PCs for 90% than control, PTupper and PTlower, by a two-sided bootstrap at 0.05/3, in the first bin; partially reproduced when it holds against control only. The cells are open, (a) all pyramidal cells with at least 10 trials in the bin, (b) task-modulated cells only. The end of the window for a trial average is the bin centre plus 0.1 s (standard choice). Control as O8 (a).")
c("figs14-fast-spiking-similar","Putative GABAergic (fast-spiking) neurons show activity similar to pyramidal neurons, with cue responses that weaken for later licks.",
 "Discussion, paragraph 10; Supplementary Fig. 14k to 14r",
 "The activity of putative GABAergic neurons (fast-spiking neurons) was similar to that of pyramidal neurons",
 criterion="Units with spike width < 0.35 ms and positive task modulation (M5), PSTHs by M4, cue response by M6, per stage. The paper shows grand averages only, so its pyramidal measure is applied. Reproduced when in days 1-2, 3-4 and 5-6 the cue response falls with lick time (slope below 0) and the no-lick response is below every lick bin, as for pyramidal cells; partially reproduced when in one or two stages. The panels print 157, 172, 105 and 99 (expert) cells.",dep=["fig3ce-cue-response-predicts-lick"])

out=open(sys.argv[1],encoding='utf-8').read()+yaml.safe_dump(dict(schema_version=2,paper="doi:10.1038/s41467-026-74869-1",claims=C),sort_keys=False,width=98,allow_unicode=True)
open(sys.argv[2],'w',encoding='utf-8').write(out)
print(len(C),sum('statistics' in x for x in C),sum('criterion' in x for x in C),sum('expected' in x for x in C),sum('quote' in x for x in C),sum(x.get('data')=='elsewhere' for x in C))
E
python $TMPDIR/w/build.py $TMPDIR/w/head.txt claims/majumder-2026.yaml && python tools/claims_check.py claims/majumder-2026.yaml paper/*.txt; grep -nE '—|\brather\b|\bactually\b' claims/majumder-2026.yaml; awk 'length>100' claims/majumder-2026.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat .github/workflows/papers.yml | head -64; grep -rn "claims_check" tools .github --include=*.py --include=*.yml --include=*.sh | head
cat > $TMPDIR/r2.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1])
d[22].get_pixmap(dpi=400,clip=pymupdf.Rect(280,240,450,300)).save(sys.argv[2]+"/g.png")
d[22].get_pixmap(dpi=300,clip=pymupdf.Rect(200,390,300,515)).save(sys.argv[2]+"/de.png")
E
$TMPDIR/v/bin/python -I $TMPDIR/r2.py paper/*.pdf $TMPDIR/pg
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/g.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/de.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/r3.py <<'E'
import pymupdf,sys
d=pymupdf.open(sys.argv[1]);k=72/130
def f(p,x0,y0,x1,y1,n,dpi=330): d[p-1].get_pixmap(dpi=dpi,clip=pymupdf.Rect(x0*k,y0*k,x1*k,y1*k)).save(f"{sys.argv[2]}/{n}.png")
f(23,580,510,840,620,"a1"); f(23,420,830,560,1070,"a2"); f(19,390,950,760,1010,"a3"); f(22,150,130,310,290,"a4"); f(17,160,130,900,300,"a5",300); f(17,160,740,900,890,"a6",300); f(17,160,350,900,680,"a7",300)
E
$TMPDIR/v/bin/python -I $TMPDIR/r3.py paper/*.pdf $TMPDIR/pg
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/a1.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/a2.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/a3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/a4.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/a5.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/a6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/a7.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/w/patch.py <<'E'
import re,sys
d=sys.argv[1]
b=open(d+'/build.py').read(); h=open(d+'/head.txt').read()
def r(t,a,x,n=1):
    assert t.count(a)>=1,a
    return t.replace(a,x)
# paragraph numbers in the section that starts at Reconfiguration of ALM dynamics
b=b.replace("Results, Evolution of ALM dynamics during delay learning, paragraphs 1 (counts of control and expert mice), and Distinct","Results, Reconfiguration of ALM dynamics during learning, paragraph 2 (control and expert mice), and Distinct")
b=re.sub(r"Results, Evolution of ALM dynamics during delay learning, paragraph (\d)",lambda m:f"Results, Reconfiguration of ALM dynamics during learning, paragraph {int(m[1])+1}",b)
b=r(b,"about three quarters of pyramidal neurons","between about two thirds and three quarters of pyramidal neurons (Supplementary Table 3)")
b=r(b,''' "remained similar (Supplementary Fig. 9a–c''',''' "the proportion of task-modulated cells, defined as those whose activity significantly increased or decreased relative to pre-cue baseline during the task period (from cue to first lick), remained similar (Supplementary Fig. 9a–c''')
b=r(b,''' criterion="Absence, judged on the paper's comparison of each stage''',''' [s(.032,None,"task-modulated cells across stages; no stage differs from day 0 in the panel",KW),s(.74,None,"positively modulated cells across stages",KW),s(.12,None,"negatively modulated cells across stages",KW)],
 criterion="Absence, judged on the paper's comparison of each stage''')
b=r(b,''' criterion="Absence, judged on the paper's test, a Kruskal-Wallis test across stages, which''',''' [s(.47,None,"across stages",KW)],
 criterion="Absence, judged on the paper's test, a Kruskal-Wallis test across stages, which''')
b=r(b,''' criterion="M7 with the response replaced''',''' [s(.14,None,"mean baseline activity across stages",KW),s(.07,None,"baseline, lick-time encoding cells across stages",KW),s(.69,None,"mean pre-lick activity across stages",KW),s(.01,None,"pre-lick, lick-time encoding cells across stages",KW)],
 criterion="M7 with the response replaced''')
b=r(b,'''[s(.05,">","mean cue response across conditions",KW),s(.05,">","CV of cue response across conditions",KW)]''','''[s(.83,None,"proportion of task-modulated cells",KW),s(.51,None,"proportion encoding lick time",KW),s(.38,None,"proportion encoding trial number",KW),s(.45,None,"mean cue response",KW),s(.73,None,"CV of cue response",KW)]''')
b=r(b,'(the paper gives no archive accession for the behavioural data)','(source data for Figs. 1 and 2 and the behavioural data; the paper gives no archive accession for them)')
b=b.replace("Supplementary Table","\0").replace("Table 3","Supplementary Table 3").replace("Table 1","Supplementary Table 1").replace("\0","Supplementary Table")
h=r(h,"# Methods shared by the criteria, all from the paper.","# \"Table 1\" and \"Table 3\" in this comment are the Supplementary Tables of those numbers.\n#\n# Methods shared by the criteria, all from the paper.")
h=r(h,"#     ChrimsonR) were recorded over the first six days of delay training. A separate set","#     ChrimsonR) were recorded over the first six days of delay training and are among the 30, since\n#     35 + 6 + 7 + 10 = 58. A separate set")
h=r(h,"give 30 (with the 20 opto-tagging mice, 28) and 6.","give 30 and 6. The 8 with the 20 opto-tagging mice make 28.")
open(d+'/build.py','w').write(b); open(d+'/head.txt','w').write(h)
E
python $TMPDIR/w/patch.py $TMPDIR/w && python $TMPDIR/w/build.py $TMPDIR/w/head.txt claims/majumder-2026.yaml; python tools/claims_check.py claims/majumder-2026.yaml paper/*.txt; grep -nE '—|\brather\b|\bactually\b|genuinely' claims/majumder-2026.yaml; grep -n "Reconfiguration of ALM" claims/majumder-2026.yaml; git status --short; sed -n 150,215p claims/majumder-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
import re,os
p=os.environ['TMPDIR']+'/w/build.py'; b=open(p).read()
for i in ("figs1k-after-reward-light","figs1gi-variability-unchanged","figs1j-weber"):
    k=b.index(f'c("{i}"'); e=b.index('\nc("',k+5)
    blk=b[k:e]; assert blk.endswith('")')
    b=b[:k]+(blk[:-1]+(',**src())'))+b[e:]
open(p,'w').write(b)
E
python $TMPDIR/w/build.py $TMPDIR/w/head.txt claims/majumder-2026.yaml; python tools/claims_check.py claims/majumder-2026.yaml paper/*.txt
grep -nE "^  +(- )?[a-z_]+: ['\"]" claims/majumder-2026.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/majumder-2026.yaml')); ids=[c['id'] for c in d['claims']]
assert len(set(ids))==len(ids)
for c in d['claims']:
    assert all(x in ids for x in c.get('depends_on',[]))
    for k in('statement','source','quote','criterion'):
        if ': ' in c.get(k,''): print(c['id'],k)
E
rm -rf $TMPDIR/v $TMPDIR/pg $TMPDIR/code; git diff --stat HEAD -- claims papers questions | tail -1
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/majumder-2026.yaml` with 65 claims. All 65 quotes match the paper's text. The checker still exits non-zero, because three p-values are printed only inside supplement figure panels: 0.69 and 0.38 (Supp. Fig. 9) and 0.049 (Supp. Fig. 13g). I confirmed all three by reading zoomed renders of those pages. I did not commit anything or look at the dataset's files.

**Text and code read**
- **Paper:** the version of record (Europe PMC, PMC13473605), with main text, legends and Methods.
- **Supplement:** Supplementary Figs. 1–14 and Tables 1–3. This is the file the previous run lacked.
- **Code:** `inagaki-lab/Majumder_et_al` at commit `b9a84be5`. It holds only the attractor model and an example script that plots one unit. It has nothing for the regression, modes, bootstrap, PCA or opto-tagging, so those methods rest on the Methods, legends and Supplementary Table 3.

**Counts**

| Item | Claims |
|---|---|
| Quote | 65 |
| Statistics | 42 |
| Criterion | 64 (the other is settled by its expected values) |
| Expected values | 7 |
| Data `elsewhere` | 20 (18 on the paper's Source Data file, 2 on the model code) |

**Details the paper leaves open** (the general ones are O1–O11 in the file's opening comment)
- **Encoding test:** the t-test across folds may be paired or two-sample. The Methods also print its direction backwards, so I used the only direction that means encoding.
- **Encoding proportions:** all pyramidal cells or only task-modulated ones.
- **Kruskal-Wallis unit:** cells, sessions or animals.
- **Permutation test across days:** permute each animal-by-stage set, or swap labels within an animal.
- **Cells entering the modes:** no rule explains the 2135, 384, 253 and 510 cells. The readings are all pyramidal cells or task-modulated cells, in sessions with enough trials.
- **"Activity explained":** three readings of the time window and trials, each with raw or baseline-subtracted rates.
- **Control group in Fig. 6:** all control mice in training, or the 10 in Supp. Fig. 13a.
- **Significance level:** the table divides 0.01 by the number of comparisons, while the legends use 0.05. I used 0.05.
- **Fig. 5 comparisons:** two or three.
- **Standard choices with variants:** random seeds and trial draws, and the lick time assigned to each bin.
- **Single claims:** readings are named in the criterion for the M1 comparison, the 34 mice in Fig. 1b, the measure for Fig. 3p, cell matching in Supp. Fig. 12a, and the PCA cells. The paper gives no measure for the time-scaling result (Fig. 3f) or the PT activity patterns (Fig. 5h). I built those criteria from its own plots and definitions, so the second reader should look at them closely.

**Missing from what was supplied**
- **Main-article PDF:** p-values printed only in the panels of Figs. 3n–p (left), 5g, 5i–k, 6b–d and 6h (PT upper) were not read. The affected claims say so.
- **Other files:** the Source Data file, Reporting Summary and Peer Review file were not supplied.
- **M1 control (Fig. 1c):** the paper itself gives no p-values for it.

The opening comment also lists inconsistencies within the paper. For example, the Methods give 14,906 units, but the rows of Supplementary Table 3 sum to 14,096.

## End of run

45 turns, 7 minutes, $3.10 at API prices, result: success.
