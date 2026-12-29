# panichello-2024 · claims · run 51888394064

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -80; wc paper/*.txt; cat tools/claims_check.py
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
grep -n '^#' docs/protocol.md; awk '/^## .*[Rr]eader/{p=1} /^## /&&!/[Rr]eader/{p=0} p' docs/protocol.md; ls -la paper; ls claims | head -80; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py; grep -rl -i "panichello\|kkwh70sct" --include=* . 2>/dev/null | grep -v '^./.git/' | head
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

[... 100 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/panichello-2024.yaml papers/match/dryad-kkwh70sct.yaml; grep -n -A12 -i "kkwh70sct" targets/dryad.json | cut -c1-1500; cat schemas/claims.schema.json; ls papers
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41586-024-08139-9
title: Intermittent rate coding and cue-specific ensembles support working memory
datasets:
- archive: dryad
  id: kkwh70sct
  relation: primary
# Whether each paper Dryad:kkwh70sct names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dryad
  id: kkwh70sct
date: '2026-12-26'
papers:
- doi: 10.1038/s41586-024-08139-9
  relation: primary_article
  checks:
    text: true
    title_in_text: true
[... 383 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 48000 paper/*.txt | tail -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 72000 paper/*.txt | tail -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 96000 paper/*.txt | tail -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 120000 paper/*.txt | tail -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 144000 paper/*.txt | tail -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +144001 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +173001 paper/*.txt | head -c 29000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd "$TMPDIR" && git clone -q https://github.com/panichem/SingleTrialDynamics code 2>&1 | tail -3; cd code && git log -3 --format='%H %ad %s' && git ls-files | head -200 && cat README* | head -100
```

```
06492ac8a5fe90315723722c2cde40f0f8b83a65 Mon Aug 19 08:00:16 2024 -0700 Create LICENSE
464b9b68e0bd0145fe89eb5de18f2d146cb3c0e6 Sun Aug 18 16:26:22 2024 -0700 Update README.md
5c094793aebb6027e51428b0fdcc60892e9f97d1 Sun Aug 18 16:26:04 2024 -0700 Update README.md
LICENSE
README.md
bmm/bmmFit.m
bmm/bmmFit_1.m
bmm/bmmPDF.m
bmm/bmmPDF_1.m
bmm/ll_bmmPDF.m
bmm/ll_bmmPDF_1.m
ccgs/analyze_ccgs.m
ccgs/jitter.m
ccgs/xcorr_gm.m
clust/clusterMassOneSampZ.m
clust/getClust.m
task/taskCode.m
# SingleTrialDynamics

This repository contains the custom behavioral and analysis functions supporting Panichello, Jonikaitis, Oh, Zhu, Trepka, & Moore, 2024.
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +202001 paper/*.txt; cd "$TMPDIR/code"; for f in bmm/*.m ccgs/*.m clust/*.m; do echo "=== $f"; cat $f; done; wc -l task/taskCode.m; which pdftoppm; ls ../../ 2>/dev/null | head -2
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip list 2>/dev/null | grep -i -E "pymupdf|pdf"; which pdftoppm mutool; ls claims/*.yaml | wc -l; tail -40 claims/adams-2017.yaml
```

```
560
  data: with_inputs
  depends_on:
  - table7-fig6-group-a
  - table8-fig8-group-b
  expected:
  - quantity: sensitivity over both groups
    value: 96
    tolerance: 9.6
    unit: percent
  - quantity: specificity over both groups
    value: 97
    tolerance: 9.7
    unit: percent
  - quantity: AUC over both groups
    value: 0.98
    tolerance: 0.098
  criterion: The 103 subjects and 32 with PD are the two analysis subsets (53 and 50; 20 and 12,
    Tables 7 and 8). The paper does not say how the two groups' results are combined. Readings are
    (a) the mean of the Group A and Group B values (Tables 7 and 8 give 96, 97.5 and 0.985); (b)
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41586-024-08139-9.supp2.pdf",
 "pages": "11-19"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n -i -E "angle|theta|loc|cue|delay|targ|prop|45|MGS|MTS|rand" "$TMPDIR/code/task/taskCode.m" | head -120
```

```
31:opts.sampleAngles = deg2rad(0:45:315);%(2*pi/8):(2*pi/8):(2*pi); %[0 deg2rad(180)];
40:opts.delay1range = [.4 .4]; %[1.7 3.5];
42:opts.delay2range = [1.4 1.6];
43:opts.targetDelay = .1;
46:opts.targetHoldTime = 0.000;
56:opts.pMGS = 1;
58:opts.angLocStart = 30;
59:opts.angLocWindow = 100;
60:opts.angLocTemp = .9;
66:opts.interRewardDelay = 160;
84:opts.Encodes.CUE_ON = 12;
85:opts.Encodes.DELAY_START = 13;
86:opts.Encodes.TARGET_ON = 14;
87:opts.Encodes.TARGET_ACQUIRED = 15;
102:bhv.filename = sprintf('./data/mgs/%s_%s_00_bhv.mat', bhv.monkey, bhv.date);
106:    bhv.filename = sprintf('./data/mgs/%s_%s_%02.0f_bhv.mat', bhv.monkey, bhv.date, count);
167:el.calibrationtargetsize = 2;
214:    tempTrial = struct('stopCondition',nan, 'delay1',nan,'delay2',nan, ...
219:        'targetOnset_onsetTime', nan, 'targetAcquiredOnset_onsetTime', nan, ...
223:        'responseCoordinate', nan, 'responseAngle', nan,'angError',nan,'isMGS',nan);
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat .github/workflows/papers.yml | grep -n -i "claims" | head -30; head -90 claims/adams-2017.yaml
```

```
4:# Starts one reader run: the paper match, the claims, their check, or the answers to an author's
28:        options: [paper-match, claims, claims-check, answer]
# Claims for Adams (2017), PLoS ONE 12(11), e0188226, on PhysioNet tappy (Tappy Keystroke Data).
# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-12-03,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC5708704, open access JATS,
# flattened to paper/10.1371-journal.pone.0188226.txt), with Introduction, Materials and
# methods, Results and discussion, Conclusion, Tables 1 to 9 and the figure legends. The paper
# has no supplement. No PDF was available. The two display equations (Eq 1, the n-tuple
# sequence, and Eq 2, the weighted combination of probabilities) were lost in extraction; the
# sentences around Eq 2 say it is a weighted mean of the Hold and Latency probabilities with
# Wt = 1.2 on Latency, and its exact form is named as open below. Figs 1 to 9 are images; Fig 3
# (the keyboard area captured) is described in the text only.
#
# Code: the paper links no code. Features were extracted by a custom VB.NET application with the
# Math.NET Numerics library, and the classification used Python and scikit-learn with default
# parameters (Materials and methods, Data analysis and Data reliability and cross-validation);
# neither program is published.
#
[... 72 more lines not kept]
```

**Agent**

`pdftoppm` is missing, so I'll look for another way to view the reprinted figures inside the sandbox.

**Agent calls Bash**

```bash
python -c "
for m in ('fitz','pypdfium2','pypdf','pdfplumber','PIL','pikepdf'):
    try: __import__(m); print(m,'ok')
    except Exception as e: print(m,'no')"; which gs convert inkscape chromium google-chrome firefox soffice qpdf; pip install -q --target "$TMPDIR/pylib" pypdfium2 pillow 2>&1 | tail -2; ls "$TMPDIR/pylib" | head
```

```
fitz no
pypdfium2 no
pypdf no
pdfplumber no
PIL no
pikepdf no
/usr/bin/chromium
/usr/bin/google-chrome
/usr/bin/firefox
PIL
bin
pillow-13.0.0.dist-info
pillow.libs
pypdfium2
pypdfium2-5.16.0.dist-info
pypdfium2_cfg
pypdfium2_cli
pypdfium2_raw
```

**Agent calls Bash**

```bash
mkdir -p "$TMPDIR/pg"; PYTHONPATH="$TMPDIR/pylib" python -c "
import pypdfium2 as p,os,sys
d=p.PdfDocument('paper/10.1038-s41586-024-08139-9.supp2.pdf')
for i in (11,14,15,16,17,18,19,21,27,28):
    d[i-1].render(scale=1.5).to_pil().convert('RGB').save(os.environ['TMPDIR']+'/pg/p%d.png'%i)
"; ls $TMPDIR/pg; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p14.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p15.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p16.png"
}
```

Result: no output.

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
 "file_path": "/tmp/claude-1001/pg/p18.png"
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
 "file_path": "/tmp/claude-1001/pg/p21.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p27.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p28.png"
}
```

Result: no output.

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

Result: no output.

**Agent calls WebFetch**

```json
{
 "url": "https://www.mathworks.com/help/stats/fitclinear.html",
 "prompt": "Quote the defaults for Learner, Lambda ('auto'), Regularization, Solver (by number of predictors), Prior, FitBias."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.mathworks.com/help/stats/signrank.html",
 "prompt": "Quote the default for 'method' (exact vs approximate) by sample size."
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

Defaults confirmed. Writing the claims file.

**Agent calls Bash**

```bash
cat > claims/panichello-2024.yaml <<'EOF'
# Claims for Panichello, Jonikaitis, Oh, Zhu, Trepka and Moore (2024), Nature, "Intermittent rate
# coding and cue-specific ensembles support working memory", tested on DRYAD kkwh70sct.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record from PubMed Central (PMC11634780, JATS flattened to
# paper/10.1038-s41586-024-08139-9.txt), with main text, Methods, Extended Data legends, the
# Reporting Summary and the Peer Review File. No PDF of the article was available, so the plots of
# Figs 1 to 6 were not seen. The Peer Review File PDF reprints panels of Extended Data Figs 2, 4,
# 5, 6, 7 and 10 as Figs R2 to R15; pages 11, 14 to 19, 21, 27 and 28 were viewed. A value called
# "read off the plot" below is approximate and is context, never a target.
# Of the dataset, only the title was read for its content; the registry's own listing of the target
# also showed its file count, total size, file format and the name of one file. No file was opened,
# and nothing below rests on that listing.
#
# Code read: https://github.com/panichem/SingleTrialDynamics, commit 06492ac. It holds functions,
# not scripts that make the figures: task/taskCode.m (the MGS task), clust/clusterMassOneSampZ.m
# (On states), bmm/ (beta mixtures) and ccgs/ (CCGs and jitter). The classifier, tuning, population
# rate, regression, dPCA, Manhattan distance and joint selectivity code is not there.
#
# Data the paper used. Three adult male rhesus monkeys (A, H, J), 25 sessions (10, 8 and 7, from
# the panel titles of Fig R4B), one Neuropixels NHP probe with 384 channels per session in lateral
# prefrontal cortex (areas 8 and 9/46), sorted with Kilosort3 into single and multi-units; units
# with fewer than 1,000 spikes in the session excluded; 8,225 units. (Statistics and
# reproducibility prints 8,255; the main text, legends and Reporting Summary print 8,225.) Task: a
# 50 ms cue at one of eight locations 45 degrees apart, a delay of 1,400 to 1,600 ms, then fixation
# offset (the go cue) and a saccade, on interleaved match-to-sample (MTS) and memory-guided saccade
# (MGS) trials; monkey J did MGS only. Task types are pooled. Variables needed: spike times
# relative to cue onset, cue location, task, correct or not, reaction time, fixation offset, unit
# depth on the probe, eye position at 1 kHz, LFP and the raw action potential band.
#
# Method fixed by the paper, called by name below.
# - RATES (Data preprocessing): correct trials only; spikes convolved with a 100 ms boxcar and
#   sampled every 10 ms. The memory delay is 500 to 1,400 ms after cue onset everywhere.
# - DECODER (Classification of cue location): rates z-scored across trials per unit and time point;
#   for each test trial and time point a logistic regression is trained on the other trials of the
#   same and the opposite (180 degrees) cue location, subsampled to equal counts; all units of the
#   session. Accuracy is the proportion of test trials classified correctly; confidence is the
#   probability given to the correct label. The paper names MATLAB's fitclinear and no options, so
#   its documented defaults hold (ridge penalty, lambda 1/n for n training trials, unpenalised
#   bias).
# - STATES (Labelling of On and Off states; clusterMassOneSampZ.m): the DECODER repeated 50 times
#   with training labels shuffled; each trial's confidence is z-scored at each time point by its
#   own 50 null values. Points beyond 1.96 form clusters whose mass is the sum of z; the null mass
#   comes, as in the code, from treating each shuffle in turn as the data and taking its largest
#   absolute cluster mass. Clusters above the 95th percentile are On states when positive and
#   "confidently incorrect" when negative. Off states are runs of at least five time points (50 ms)
#   with P > 0.20.
# - SPLIT (Tuning curves; Results): a session's units are randomly halved, STATES come from one
#   half, the measure from the other half, then the halves are swapped, so every unit is held out
#   once.
# - CCG (CCG analysis; ccgs/): 1 ms binary spike trains in the delay; pairs of units with mean
#   rates above 1 Hz; one CCG per pair and cue location, lags -100 to 100 ms, divided by the
#   geometric mean of the two spike counts, minus the same quantity from the expected 25 ms
#   jittered trains (jitter.m). Significant when the peak is at a non-zero lag within 10 ms and
#   exceeds the mean of the baseline (lags of absolute value between 50 and 100 ms) by more than 7
#   of its standard deviations.
# - MANHATTAN (Manhattan distance): graphs of significant CCGs per cue location; for each pair of
#   locations the number of edges that differ; averaged over the 28 pairs; z-scored per session
#   against 50 analyses with cue labels shuffled between the two locations compared (25 for On and
#   Off). For On and Off, spikes outside the state are set to zero first.
# - SIGN-RANK: two-sided Wilcoxon signed-rank test at 0.05 (Statistics; two-sided unless stated).
#   P = 1.2e-5 is what the normal approximation, MATLAB's default above 15 values, gives when all
#   25 sessions fall on one side, so that approximation is used.
#
# Details the paper leaves open, with the readings its text allows. Criteria name them by number.
# - O1, boxcar alignment. (a) centred on the sample; (b) covering the preceding 100 ms.
# - O2, the Off threshold, P > 0.20. (a) one-sided, z below 0.84, the direction of the P-values
#   clusterMassOneSampZ.m returns and of "z-values falling below"; (b) two-sided, absolute z below
#   1.28.
# - O3, the time span in which states are found and counted. "From the cue period until the end of
#   the memory delay" is (a) 0 to 1,400 ms; (b) 0 ms to each trial's fixation offset.
# - O4, the trials behind Fig 4b and 4c. n = 1,653 trials over 25 sessions is about 66 a session,
#   and the paper does not say how they were chosen. (a) trials of each session's preferred cue
#   location (greatest mean delay confidence, as defined under Population firing rates and used in
#   Fig 3a); (b) all correct trials.
# - O5, the CCG peak. (a) the maximum over all lags from -100 to 100 ms must lie within 10 ms of
#   zero; (b) the maximum within 10 ms of zero is taken. Under both a peak at lag zero is excluded.
# - O6, the span of the 1 Hz criterion. (a) the memory delay over all trials; (b) the memory delay
#   at the cue location analysed; (c) the whole recording.
# - O7, the label shuffle in MANHATTAN ("we shuffled the cue location labels within each pair of
#   neurons"). (a) one permutation of trials applied to all neuron pairs; (b) an independent
#   permutation for each neuron pair. In both, each pair keeps its two spike trains together (Peer
#   Review File, page 30).
# - O8, denominators for proportions of units. (a) all units of the session; (b) units passing the
#   1 Hz criterion of the CCG analysis.
# - O9, the time point "immediately after fixation offset". (a) the first 10 ms sample at or after
#   it; (b) the first sample whose 100 ms boxcar lies wholly after it.
# - O10, classifiers for error trials, which the preprocessing excludes but Extended Data Fig 2b
#   needs. (a) trained on correct trials, tested on the error trials; (b) trained on all trials.
# Standard choices the paper does not fix: random seeds, the trials drawn when subsampling, the
# random halves of SPLIT, and one shuffle or many for a null tuning function.
# Where a criterion names several open details, (a) of each is run together as the base and each
# other reading is run by changing that detail alone.
#
# Tolerances: 10% of the value, or the paper's printed plus-or-minus where that is larger. The
# printed spreads are not named; for state counts and durations (n in the thousands) they are the
# size of standard errors and narrower than the variation from random subsampling and shuffling,
# so 10% is used there.
#
# Not given a claim: the three example neurons of Fig 1c and the example trials of Figs 3b and 4a,
# which illustrate and are not identified in the text.
schema_version: 2
paper: doi:10.1038/s41586-024-08139-9
claims:
- id: recording-yield
  statement: In 25 sessions the recordings gave 8,225 single and multi-units, a mean of 329 per
    session.
  source: Results, High-density recordings from prefrontal cortex, paragraph 2
  quote: Our Neuropixels recordings ( n = 25 sessions) typically yielded hundreds of single and
    multi-units in each session (mean, 329 ± 46; n = 8,225 total
  expected:
  - quantity: units in total
    value: 8225
    tolerance: 822.5
  - quantity: mean units per session
    value: 329
    tolerance: 46
  - quantity: sessions
    value: 25
    tolerance: 0
  criterion: Units are counted after the paper's exclusion of units with fewer than 1,000 spikes in
    the session (Data preprocessing). Reproduced when all three values are within tolerance. The
    number of sessions is a count and must match exactly.
- id: fig1b-performance
  statement: All three monkeys performed the MTS and MGS tasks well, and incorrect trials were rare.
  source: Results, Main, last paragraph; Figure 1b; Methods, Data preprocessing
  quote: All three monkeys achieved excellent performance (Fig. 1b ).
  criterion: Proportion correct per session and task (Fig 1b), averaged over each monkey's sessions.
    The paper prints no value and no threshold for excellent. Reproduced when, for every monkey and
    task it performed, the mean proportion correct is at least 0.73, the lowest bar of Extended Data
    Fig 2b (monkey H, MGS, Off; read off the plot in Peer Review File Fig R6). Two readings of the
    denominator are allowed, (a) completed trials, correct and incorrect; (b) all trials on which a
    cue was shown, including fixation breaks. The Methods list fixation breaks apart from incorrect
    responses, which supports (a).
- id: delay-selective-units
  statement: On average 44% of the units in a session have cue-specific activity in the memory delay.
  source: Results, High-density recordings from prefrontal cortex, paragraph 1
  quote: we observed a substantial proportion of prefrontal neurons with cue-specific memory delay
    activity (mean, 44% per session)
  expected:
    quantity: mean percentage of units per session selective in the delay
    value: 44
    tolerance: 4.4
    unit: percent
  criterion: A unit is selective when a one-way ANOVA of its firing rate from 500 to 1,400 ms after
    cue onset on cue location (eight levels, correct trials) has P < 0.05 (Functional subtyping).
    The percentage is taken per session and averaged over the 25 sessions. Reproduced when it is
    within tolerance.
- id: edfig1-functional-class-distance
  statement: Units selective to several task components tend to lie closer together than units
    selective to only one.
  source: Results, High-density recordings from prefrontal cortex, paragraph 2; Extended Data Fig. 1
  quote: neurons selective to multiple task components (for example, visuomotor neurons) tended to be
    more closely spaced than those selective to only one
  criterion: Units are classed by one-way ANOVAs on cue location (P < 0.05) in the visual (0 to 300 ms
    after cue), memory (500 to 1,400 ms after cue) and motor (100 to 300 ms after fixation offset)
    epochs, giving seven classes (Functional subtyping). Mean distance between units of a class,
    divided by the session's mean distance over all pairs, is averaged over sessions, the diagonal
    of Extended Data Fig 1. The paper gives no test and no number. Reproduced when the mean of the
    four multi-component diagonal values is below the mean of the three single-component ones, and
    not reproduced otherwise. Distance along the probe or in the two probe dimensions is open and
    both are run; the seven values are reported.
- id: fig2c-accuracy-across-sessions
  statement: Across sessions, the accuracy of decoding the cue location from its opposite is above
    chance throughout the memory delay.
  source: Results, High-density recordings from prefrontal cortex, paragraph 3; Figure 2c
  quote: Across recording sessions, mean classification accuracy was significantly above chance
    throughout the memory delay (all P < 0.001, sign-rank)
  statistics:
  - test: sign-rank
    p: 0.001
    p_relation: "<"
    n: 25 sessions
  criterion: DECODER accuracy per session and time point. SIGN-RANK of the 25 session accuracies
    against 0.5 at each time point from 500 to 1,400 ms. Reproduced when every time point has mean
    accuracy above 0.5 and P < 0.001; partially reproduced when every time point is above 0.5 with P
    < 0.05. O1 is open and both readings are run.
- id: fig2c-accuracy-each-session
  statement: In each session, mean decoding accuracy over the memory delay is above chance, ranging
    from 59 to 89% across sessions.
  source: Results, High-density recordings from prefrontal cortex, paragraph 3; Figure 2c
  quote: for each individual session, mean classification across the memory delay exceeded chance
    performance (all P < 0.001, sign-rank), with accuracies ranging from 59 to 89%
  statistics:
  - test: sign-rank
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: lowest session accuracy
    value: 59
    tolerance: 5.9
    unit: percent
  - quantity: highest session accuracy
    value: 89
    tolerance: 8.9
    unit: percent
  criterion: DECODER accuracy averaged over 500 to 1,400 ms, per session. The unit of the
    within-session test is not stated; the readings are (a) trials, each trial's accuracy averaged
    over the delay against 0.5; (b) time points of the delay, the session's accuracy at each against
    0.5. Reproduced when, under one reading, all 25 sessions are above 0.5 with P < 0.001 and both
    ends of the range are within tolerance; partially reproduced when the tests hold and the range
    does not.
- id: fig2d-accuracy-by-location
  statement: Decoding accuracy over the memory delay is similar across the eight cue locations, 67 to
    74%, and above chance at each.
  source: Results, High-density recordings from prefrontal cortex, paragraph 3; Figure 2d
  quote: classification accuracy was similar across cue locations (range, 67–74%, all P < 0.001,
    sign-rank)
  statistics:
  - test: sign-rank
    p: 0.001
    p_relation: "<"
    n: 25 sessions
  expected:
  - quantity: lowest cue location mean accuracy
    value: 67
    tolerance: 6.7
    unit: percent
  - quantity: highest cue location mean accuracy
    value: 74
    tolerance: 7.4
    unit: percent
  criterion: DECODER accuracy averaged over 500 to 1,400 ms for the trials of each cue location, per
    session, then averaged over sessions. The paper tests each location against chance and does not
    test for differences between them; similar is its description of the range. Reproduced when
    every location's mean lies in the range widened by the tolerances (60.3 to 81.4%) and every
    location has P < 0.001 (SIGN-RANK over sessions against 0.5); partially reproduced when only one
    of the two holds.
- id: edfig2a-confidence-reaction-time
  statement: In each monkey, decoder confidence is related to reaction time on correct trials.
  source: Results, Stability of cue information in firing rates, paragraph 1; Extended Data Fig. 2a
  quote: In each monkey, classifier confidence correlated with reaction time on correct trials
  criterion: For each session, a linear regression of reaction time (ms) on DECODER confidence with
    cue location and task (MTS or MGS) as co-regressors; the coefficient is averaged over a monkey's
    sessions with a 95% confidence interval (Extended Data Fig 2a legend). The sign is not printed
    for confidence; Extended Data Fig 2c gives faster responses for On states, so a negative
    coefficient is expected. The time of the confidence value is open. Readings are (a) at the onset
    of the response phase, fixation offset, as the Discussion says ("single-trial confidence at the
    onset of the behavioural response phase predicted behaviour"); (b) the mean over the memory
    delay. How the interval is formed is open; across sessions is used, as the legend averages across
    sessions. Reproduced when, under one reading, the coefficient is negative and its interval
    excludes zero in all three monkeys; partially reproduced when that holds in two.
- id: fig3-confidence-lapses
  statement: On single trials decoder confidence does not persist through the memory delay; it lapses
    to chance, often several times, in every session.
  source: Results, Stability of cue information in firing rates, paragraph 2; Figure 3a and 3b; Extended
    Data Fig. 3
  quote: On the contrary, we found that confidence failed to persist through the memory delay on single
    trials. Instead, lapses in classifier confidence were evident throughout the memory delay and
    across trials within each recording session ... confidence often returned to chance multiple times
    during the memory delay
  criterion: The paper shows this with single-trial plots; its own measure of a return to chance is
    the Off state of STATES, which is used here. Off states overlapping 500 to 1,400 ms are counted
    on each trial of each session's preferred cue location (Fig 3a, Extended Data Fig 3). Reproduced
    when in every one of the 25 sessions more than half the trials have at least one Off state in the
    delay and, over all trials, the median number is at least two; partially reproduced when only the
    first holds. O2 is open and both readings are run.
- id: edfig4-microsaccades
  statement: Decoder confidence in the memory delay is not affected by microsaccades, including those
    directed to the cued location.
  source: Results, Stability of cue information in firing rates, paragraph 2; Extended Data Fig. 4
  quote: Lapses in confidence were not associated with microsaccades
  criterion: Microsaccades are peaks in eye speed of at least 10 degrees per second and at least 50 ms
    apart, from eye position smoothed with a Gaussian of 4.75 ms (Analysis of microsaccades).
    DECODER confidence in the delay is averaged from 100 ms before to 100 ms after each peak, for all
    microsaccades (8,910 in the paper) and for those within 20 degrees of the cued location. A claim
    of absence for which the paper reports no test, only the mean with its 95% confidence interval.
    Judged on that display. Reproduced when, for both sets, the interval across microsaccades at
    every lag overlaps the interval at lag zero; not reproduced when any lag differs. The largest
    change in confidence is reported; in Peer Review File Fig R7 the traces stay near 0.58.
- id: edfig5-two-state-model
  statement: A mixture of two beta distributions describes delay confidence better than one beta
    distribution, in 19 of 25 sessions.
  source: Results, Stability of cue information in firing rates, last paragraph; Extended Data Fig. 5c
  quote: the cross-validated, two-state model outperformed the single-state model in 19 of 25 recording
    sessions ... This asymmetry in model performance was significant across recording sessions ( χ 2
    (1) = 7, P = 0.009)
  statistics:
  - test: chi-squared
    statistic: χ2(1) = 7
    p: 0.009
    n: 25 sessions
  expected:
    quantity: sessions in which the two-state model is better
    value: 19
    tolerance: 1.9
  criterion: For each session and cue location, DECODER confidence at all delay time points is fitted
    with one beta and with a mixture of two betas by maximum likelihood, using fourfold
    cross-validation over trials; held-out log likelihood in base 2 is divided by the number of
    trials, the two model scores are subtracted, and the difference is averaged over cue locations
    (Mixture modelling of confidence). The fit follows bmm/bmmFit.m and bmmFit_1.m, with densities on
    0.01-wide bins, a mode and concentration parameterisation, one concentration shared by the two
    components, and five random starts. The Methods write separate alpha and beta for each component,
    so a mixture with free concentrations is the Methods' form and the main result, and the code's
    shared concentration is the variant. The printed chi-squared agrees with 19 against 6 sessions
    tested against an equal split (6.76, P = 0.009), so that test is used. Reproduced when the
    two-state model is better in more sessions with P < 0.05 and the count is at least 17, the
    tolerance's lower end; a larger count also reproduces the claim. Partially reproduced when it is
    better in more than half the sessions without meeting both conditions.
- id: edfig5b-component-modes
  statement: The two components of the mixture have average modes of about 0.66 and 0.53 in
    confidence, the lower one near chance.
  source: Extended Data Fig. 5b; numbers from the Peer Review File, page 27
  quote: the average modal confidence values for the On and Off distributions were 0.66 (+/- 0.05) and
    0.53 (+/- 0.07)
  depends_on:
  - edfig5-two-state-model
  expected:
  - quantity: average mode of the upper component
    value: 0.66
    tolerance: 0.066
    unit: probability
  - quantity: average mode of the lower component
    value: 0.53
    tolerance: 0.07
    unit: probability
  criterion: Modes of the two components of the two-state fit per session and cue location, averaged.
    The legend calls the average proportion-weighted. Readings are (a) each component's mode weighted
    by its mixing proportion across cue locations and sessions; (b) weighted across cue locations
    within a session, then averaged over sessions. Whether the fit is to all trials or the training
    folds is not said; all trials are used. Reproduced when both are within tolerance under one
    reading.
- id: edfig5-gaussian-mixture
  statement: The advantage of the two-state model holds with mixtures of Gaussians.
  source: Results, Stability of cue information in firing rates, last paragraph; Methods, Mixture
    modelling of confidence, last paragraph; Peer Review File, page 26
  quote: Similar results were obtained when using mixtures of Gaussians
  statistics:
  - test: chi-squared
    p: 0.001
    p_relation: "<"
    n: 25 sessions
  criterion: The analysis of edfig5-two-state-model with one Gaussian against a mixture of two. The
    statistic is from the Peer Review File, which says the two-state log-likelihood was larger in each
    of the 25 sessions. Reproduced when the two-state model is better in more sessions with P < 0.05
    by the same chi-squared test. Equal or free variances of the components are open and both are run.
- id: fig4b-states-per-trial
  statement: From the cue to the end of the delay a trial has a mean of 2.35 On states (median 2) and
    3.74 Off states (median 4).
  source: Results, Coordinated, intermittent rate-coding of memoranda, paragraph 1; Figure 4b
  quote: During each trial, we observed a mean of 2.35 ± 0.04 (median, 2.0) On states and a mean of
    3.74 ± 0.04 (median, 4.0) Off states from the cue period until the end of the memory delay
  expected:
  - quantity: mean On states per trial
    value: 2.35
    tolerance: 0.235
  - quantity: mean Off states per trial
    value: 3.74
    tolerance: 0.374
  criterion: STATES with all units of the session. Reproduced when both means are within tolerance
    under one combination of the readings of O2, O3 and O4; partially reproduced when one is. Here the
    readings of these three are crossed, because the count depends on all of them together. The paper
    has n = 1,653 trials with 3,890 On and 6,174 Off states, which gives the printed means. The
    medians are reported.
- id: fig4c-state-durations
  statement: On states last 192.4 ms on average (median 150) and Off states 146.1 ms (median 100).
  source: Results, Coordinated, intermittent rate-coding of memoranda, paragraph 1; Figure 4c
  quote: The mean duration of On states was 192.4 ± 2.1 ms (median, 150), and the mean duration of Off
    states was 146.1 ± 1.7 ms (median, 100)
  expected:
  - quantity: mean On duration
    value: 192.4
    tolerance: 19.24
    unit: ms
  - quantity: mean Off duration
    value: 146.1
    tolerance: 14.61
    unit: ms
  depends_on:
  - fig4b-states-per-trial
  criterion: Durations of the states counted in fig4b-states-per-trial, pooled over trials and
    sessions (n = 3,890 On and 6,174 Off in the legend), each the number of 10 ms samples times 10 ms.
    Reproduced when both means are within tolerance under one combination of O2, O3 and O4; partially
    reproduced when one is. The medians are reported.
- id: confidently-incorrect-rare
  statement: Periods with confidence significantly below the null are rare, 0.11 per trial.
  source: Results, Coordinated, intermittent rate-coding of memoranda, paragraph 1
  quote: Periods in which confidence was significantly below the null (confidently incorrect) were rare
    (mean, 0.11 ± 0.01 per trial)
  expected:
    quantity: mean confidently incorrect periods per trial
    value: 0.11
    tolerance: 0.011
  depends_on:
  - fig4b-states-per-trial
  criterion: Significant clusters of negative z in STATES, on the trials of fig4b-states-per-trial (O3
    and O4). Reproduced when the mean is within tolerance under one reading; partially reproduced
    when it is outside but such periods are fewer per trial than both On and Off states, which keeps
    the finding that they are rare.
- id: edfig2b-state-predicts-accuracy
  statement: Trials in which the decoder is On at the go cue are more often correct than trials in
    which it is Off, in all three monkeys.
  source: Results, Coordinated, intermittent rate-coding of memoranda, paragraph 1; Extended Data Fig.
    2b
  quote: State (On or Off) at the time of the go cue predicted behavioural performance and reaction
    times in all three animals
  criterion: Proportion correct by state immediately after fixation offset, with binomial 95%
    confidence intervals, pooled over a monkey's sessions, for MTS (A, H) and MGS (A, H, J) (Extended
    Data Fig 2b). O2, O9 and O10 are open. The paper prints no test. Reproduced when the proportion is
    higher for On than Off in all five monkey and task groups; partially reproduced when it is in
    three or four. Read off the plot in Peer Review File Fig R6, On against Off is about 0.96 and 0.93
    (A, MTS), 0.93 and 0.78 (H, MTS), 0.98 and 0.94 (A, MGS), 0.93 and 0.73 (H, MGS), 0.99 and 0.95
    (J, MGS); the values found are reported beside these.
- id: edfig2c-state-predicts-reaction-time
  statement: On states at the go cue go with faster reaction times than Off states in all three
    monkeys.
  source: Results, Coordinated, intermittent rate-coding of memoranda, paragraph 1; Extended Data Fig.
    2c
  quote: Negative values indicate that On states are associated with reduced reaction times.
  criterion: Per session, a linear regression of reaction time (ms) on state (On 1, Off 0) immediately
    after fixation offset, with cue location and task as co-regressors; coefficients are averaged over
    a monkey's sessions, with a bootstrap over sessions (Extended Data Fig 2c legend). O2 and O9 are
    open. Trials are the correct ones (Data preprocessing). Reproduced when the mean coefficient is
    negative and the 95% bootstrap interval is below zero in all three monkeys; partially reproduced
    when that holds in two. Read off the plot in Peer Review File Fig R5, the coefficients are about
    -37 (A), -15 (H) and -12 ms (J).
- id: edfig6a-off-states-carry-no-code
  statement: Decoders trained on Off states do not decode held-out Off states above chance; only
    decoders trained and tested on On states do.
  source: Results, Coordinated, intermittent rate-coding of memoranda, paragraph 1; Extended Data Fig.
    6a; Peer Review File, page 18
  quote: classifiers trained only on Off states and tested on held-out Off states did not perform
    reliably above chance (Extended Data Fig. 6a ), suggesting that Off states reflect time periods
    with no reliable information
  criterion: As DECODER, with only trials labelled Off (or On) at a time point entering the training
    set or held out as test; test confidence averaged over 500 to 1,400 ms, per session (Classification
    of cue location, cross-state). The test is not named for this panel; SIGN-RANK over sessions
    against 0.5, the paper's test for other session means, is used. The finding for Off is a claim of
    absence. Reproduced when training on Off and testing on Off is not significantly above 0.5 and
    training and testing on On is; not reproduced when Off to Off is significantly above 0.5;
    partially reproduced when Off to Off is not above chance and On to On is not either. O2 is taken
    at reading (a), with (b) as a variant. Off to On and On to Off are reported.
- id: edfig6b-no-lfp-phase-relation
  statement: The phase of the local field potential from 4 to 60 Hz does not predict On and Off
    states.
  source: Results, Coordinated, intermittent rate-coding of memoranda, paragraph 1; Extended Data Fig.
    6b
  quote: we were not able to identify any predictive relationship between the phase of the local field
    potential along a range of frequency bands and On and Off states
  criterion: LFP filtered 2 to 200 Hz, notched at 60 Hz and transformed with Morlet wavelets (Data
    preprocessing). Per session, channel and frequency, the absolute angular difference between the
    circular mean phases at On and Off onsets in the delay, z-scored by 1,000 permutations of the
    labels and averaged over channels, then tested against zero over sessions with a cluster-corrected
    randomization test (Phase-state relationships). A claim of absence. Reproduced when no frequency
    cluster is significant at 0.05; not reproduced when one is. The wavelet width and frequency
    spacing are not given.
- id: edfig6c-background-noise
  statement: Background noise in the recording does not differ between On and Off states.
  source: Results, Coordinated, intermittent rate-coding of memoranda, paragraph 1; Extended Data Fig.
    6c
  quote: Background noise did not differ across On and Off states (p = 0.339, sign-rank).
  statistics:
  - test: sign-rank
    p: 0.339
    n: 25 sessions
  criterion: Noise is the median of the absolute action potential band signal (0.3 to 10 kHz) divided
    by 0.6745 in each state, averaged over On and over Off states per session (Standard deviation of
    background noise). A claim of absence. Reproduced when SIGN-RANK over sessions has P of at least
    0.05; not reproduced otherwise.
- id: fig4d-tuning-by-state
  statement: Held-out units are tuned to the remembered location during On states and hardly at all
    during Off states, a significant interaction of cue location and state.
  source: Results, Coordinated changes in memory selectivity and firing rates during On and Off states,
    paragraph 1 after the Fig. 4 legend; Figure 4d
  quote: During On states, held-out neurons were strongly tuned to the location of the remembered cue
    ... By contrast, during Off states, spatial tuning was virtually eliminated ... there was a
    significant interaction between cue location and state (On or Off) on firing rates (two-way
    repeated measures analysis of variance (ANOVA), P < 0.001)
  statistics:
  - about: interaction of cue location and state on firing rate
    test: two-way repeated measures ANOVA
    p: 0.001
    p_relation: "<"
    n: 8,225 held-out units
  criterion: SPLIT; per held-out unit, mean z-scored delay firing rate for each cue location over On and
    over Off samples; aligned to the location where the sum of the On and Off functions is greatest;
    null functions from shuffled cue labels, aligned in the same way, subtracted (Tuning curves).
    Two-way repeated measures ANOVA with units as subjects and location relative to preferred (eight
    levels) and state as factors. Units lacking a value in a cell are left out and counted. Reproduced
    when the interaction has P < 0.001 and the average tuning function has a larger peak to trough
    range during On than Off; partially reproduced when the direction holds with P < 0.05. The paper
    does not say if the ANOVA is on the null-subtracted functions; both are run. O2 is open and both
    readings are run.
- id: fig4d-variance-explained
  statement: Cue location explains 8.2% of firing rate variance during On states and 0.7% during Off
    states, about 12 times less.
  source: Results, Coordinated changes in memory selectivity and firing rates during On and Off states,
    paragraph 1 after the Fig. 4 legend
  quote: Whereas cue location explained an average of 8.2% of variance in firing rate during On states,
    it explained only 0.7% during Off states, a 12-fold decrease
  expected:
  - quantity: variance explained by cue location, On
    value: 8.2
    tolerance: 0.82
    unit: percent
  - quantity: variance explained by cue location, Off
    value: 0.7
    tolerance: 0.07
    unit: percent
  depends_on:
  - fig4d-tuning-by-state
  criterion: How the variance explained is computed is not stated. Readings are (a) for each held-out
    unit, eta squared of a one-way ANOVA of its single-trial delay rate (mean over the trial's On, or
    Off, samples) on cue location, averaged over units, following "an average of"; (b) as (a) with the
    average for shuffled cue labels subtracted, as the Methods do for tuning functions; (c) eta squared
    of cue location over units in the aligned, null-subtracted tuning functions, for each state.
    Reproduced when both values are within tolerance under one reading; partially reproduced when
    under one reading the On value is at least 10.8 times the Off value (12 less 10%) without both
    being within tolerance.
- id: fig4e-on-rates-above-baseline
  statement: During On states in the delay, held-out units fire above their spontaneous level, which
    averages 5.8 Hz before the cue.
  source: Results, Coordinated changes in memory selectivity and firing rates during On and Off states,
    paragraph 2 after the Fig. 4 legend; Figure 4e
  quote: During On states, held-out neurons exhibited firing rates above spontaneous levels (mean 5.8 ±
    0.4 Hz precue baseline) during the memory delay ( P < 0.001, sign-rank; Fig. 4e )
  statistics:
  - test: sign-rank
    p: 0.001
    p_relation: "<"
    n: 25 sessions
  expected:
    quantity: mean precue baseline firing rate
    value: 5.8
    tolerance: 0.58
    unit: Hz
  criterion: SPLIT; firing rate averaged over held-out units and over trials of the preferred cue
    location (greatest mean delay confidence), normalised by the mean and standard deviation of the
    session's average time series from -400 to 0 ms, using only delay samples labelled On (Population
    firing rates). SIGN-RANK over the 25 sessions against zero. Reproduced when On is above zero with P
    < 0.001 and the baseline is within tolerance; partially reproduced when On is above zero with P <
    0.05 only. How the two held-out halves are joined is open. Readings are (a) the two halves'
    normalised values averaged per session; (b) all units pooled before normalising. The baseline
    average is taken (a) over units or (b) over sessions.
- id: fig4e-off-rates-at-baseline
  statement: During Off states in the delay, firing rates do not differ from spontaneous levels.
  source: Results, Coordinated changes in memory selectivity and firing rates during On and Off states,
    paragraph 2 after the Fig. 4 legend; Figure 4e
  quote: during Off states, firing rates were statistically indistinguishable from spontaneous levels (
    P = 0.192)
  statistics:
  - test: sign-rank
    p: 0.192
    n: 25 sessions
  criterion: The measure of fig4e-on-rates-above-baseline for delay samples labelled Off. A claim of
    absence. Reproduced when SIGN-RANK over sessions against zero has P of at least 0.05; not
    reproduced otherwise. Judged with the halves averaged per session and O2 reading (a); the other
    readings are shown as variants. The mean difference from baseline is reported.
- id: fig4e-off-below-on
  statement: Firing rates in the delay are lower during Off than On states.
  source: Results, Coordinated changes in memory selectivity and firing rates during On and Off states,
    paragraph 2 after the Fig. 4 legend; Figure 4e
  quote: during Off states, firing rates were statistically indistinguishable from spontaneous levels (
    P = 0.192) and significantly lower than On states ( P = 0.001)
  statistics:
  - test: sign-rank
    p: 0.001
    n: 25 sessions
  criterion: The measures of the two claims above, paired by session. Reproduced when Off is below On
    with P < 0.05 by SIGN-RANK. O2 and the joining of halves are open and each reading is run.
- id: edfig7-tuning-each-monkey
  statement: The loss of spatial tuning from On to Off states is present in each of the three monkeys.
  source: Methods, Statistics and reproducibility; Extended Data Fig. 7, top
  quote: Key findings and brain–behaviour relationships were evident in each of the three animals
  depends_on:
  - fig4d-tuning-by-state
  criterion: The tuning functions of fig4d-tuning-by-state for each monkey's units. The paper prints no
    test per monkey. Reproduced when in each monkey the interaction of location and state has P < 0.05
    and the peak at the preferred location is higher during On than Off; partially reproduced in two
    of three. Read off the plot in Peer Review File Fig R2, the On peaks are about 0.40 (A), 0.15 (H)
    and 0.22 (J), and the Off values there are near zero.
- id: ccg-prevalence
  statement: Significant low-latency CCGs occur in 1.36% of neuronal pairs, from a mean of 52,314 pairs
    per session, 12,740 in all.
  source: Results, Cue-specific neuronal ensembles during memory delay, paragraphs 1 and 2 (after the
    Fig. 5 legend)
  quote: we leveraged the Neuropixels recordings to measure functional connections among the very large
    numbers of simultaneously recorded neuronal pairs (mean, 52,314 ± 11,252 pairs per session) ... we
    observed CCGs with low-latency, suprathreshold peaks (‘significant CCGs’) of this type in 1.36 ±
    0.22% of neuronal pairs, which totalled 12,740 significant CCGs across all sessions
  expected:
  - quantity: mean pairs per session
    value: 52314
    tolerance: 11252
  - quantity: mean percentage of pairs with a significant CCG
    value: 1.36
    tolerance: 0.22
    unit: percent
  - quantity: significant CCGs in total
    value: 12740
    tolerance: 1274
  criterion: CCG. How the eight cue conditions enter the percentage is not stated. Readings are (a) the
    percentage per cue location, averaged over the eight and then over sessions, with the total being
    the average over locations of the number of significant CCGs; (b) pairs significant at one or more
    locations; (c) one CCG per pair over all trials. Reproduced when all three values are within
    tolerance under one reading together with one reading of O5 and one of O6; these are crossed here,
    because the count depends on all of them together. Partially reproduced when the percentage alone
    is within tolerance.
- id: ccg-distance
  statement: The probability of a significant CCG falls with the distance between the two units.
  source: Results, Cue-specific neuronal ensembles during memory delay, paragraph 2; Peer Review File
    Fig. R11
  quote: the probability of observing a significant CCG decreased with the distance between neurons ( r
    (39) = −0.42, P = 0.007)
  statistics:
  - test: correlation
    statistic: r(39) = -0.42
    p: 0.007
  expected:
    quantity: correlation of connection probability with distance
    value: -0.42
    tolerance: 0.042
  depends_on:
  - ccg-prevalence
  criterion: Pairs are binned by distance along the probe in 100 micrometre bins from 0 to the length of
    the probe (dot spacing in Fig R11, which shows 39 dots); the proportion connected is found per
    session and bin and averaged over sessions, and correlated (Pearson) with bin centre. Connected
    means (a) a significant CCG at one or more cue locations, which the plotted values of about 3 to 8%
    favour; (b) the proportion per location averaged over the eight. Reproduced when r is negative with
    P < 0.05 and within tolerance under one reading; partially reproduced when it is negative with P <
    0.05 but outside. O5 and O6 are open.
- id: fig5d-example-session
  statement: In an example session the connectivity maps for the 0 and 180 degree cues differ more than
    shuffled data, z = 2.85.
  source: Figure 5c and 5d
  quote: Comparison of this metric to a null distribution derived from condition-shuffled data
    (grey-outlined bars) yielded a z -score (in this case, z = 2.85)
  expected:
    quantity: z of the Manhattan distance, 0 against 180 degrees, example session
    value: 2.85
    tolerance: 0.285
  criterion: The paper does not name the session, so a match cannot be tied to it. MANHATTAN is run for
    this one pair of locations in every session and the values are reported. A session within
    tolerance is not evidence that it is the one shown, so the claim can be settled only if the
    session can be identified.
- id: fig5f-manhattan-delay
  statement: Over the whole memory delay, the ensembles of functionally connected units differ between
    remembered locations more than chance predicts.
  source: Results, Cue-specific neuronal ensembles during memory delay, paragraph 2; Figure 5f
  quote: Across sessions, mean Manhattan distance was significantly greater than that predicted by
    chance ( P < 0.001, sign-rank
  statistics:
  - test: sign-rank, two-sided
    p: 0.000012
    n: 25 sessions
  criterion: MANHATTAN over the whole delay, 50 shuffles. Reproduced when the mean z over sessions is
    above zero with P < 0.001 by SIGN-RANK; partially reproduced when it is above zero with P < 0.05.
    O5, O6 and O7 are open and each reading is run.
- id: fig5f-manhattan-on
  statement: During On states alone, the ensembles do not differ between remembered locations more than
    chance.
  source: Results, Cue-specific neuronal ensembles during memory delay, paragraph 3; Figure 5f
  quote: Manhattan distance was not significantly greater than chance during On states ( P = 0.129,
    sign-rank
  statistics:
  - test: sign-rank, two-sided
    p: 0.129
    n: 25 sessions
  criterion: MANHATTAN with spikes outside On states set to zero, 25 shuffles; states from STATES with
    all units, since no split is described for this analysis. A claim of absence. Reproduced when
    SIGN-RANK over sessions against zero has P of at least 0.05; not reproduced when P < 0.05 with a
    mean above zero. Judged with reading (a) of O2, O5, O6 and O7; the other readings are shown as
    variants. The mean z is reported.
- id: fig5f-manhattan-off
  statement: During Off states alone, when firing rates carry almost no cue information, the ensembles
    still differ between remembered locations more than chance.
  source: Results, Cue-specific neuronal ensembles during memory delay, paragraph 3; Figure 5f
  quote: during Off states, when spatial tuning was virtually absent and firing rates transitioned to
    spontaneous levels (Fig. 4d,e ), Manhattan distance was significantly greater than chance ( P <
    0.001, sign-rank)
  statistics:
  - test: sign-rank, two-sided
    p: 0.000025
    n: 25 sessions
  criterion: As fig5f-manhattan-on, with spikes outside Off states set to zero. Reproduced when the mean
    z is above zero with P < 0.001 by SIGN-RANK; partially reproduced when it is above zero with P <
    0.05. O2, O5, O6 and O7 are open and each reading is run.
- id: edfig7-manhattan-each-monkey
  statement: In each monkey the ensembles are cue-specific over the whole delay and during Off states,
    and not significantly so during On states.
  source: Extended Data Fig. 7, bottom; significance marks from Peer Review File Fig. R2
  inferred: The pattern per monkey is read from the significance marks of the plot; the text says only
    that key findings were evident in each animal.
  statistics:
  - about: whole delay, monkey A
    test: sign-rank
    p: 0.01
    p_relation: "<"
  - about: whole delay, monkey H
    test: sign-rank
    p: 0.01
    p_relation: "<"
  - about: whole delay, monkey J
    test: sign-rank
    p: 0.05
    p_relation: "<"
  - about: Off states, monkey A
    test: sign-rank
    p: 0.01
    p_relation: "<"
  - about: Off states, monkey H
    test: sign-rank
    p: 0.05
    p_relation: "<"
  - about: Off states, monkey J
    test: sign-rank
    p: 0.05
    p_relation: "<"
  depends_on:
  - fig5f-manhattan-delay
  - fig5f-manhattan-on
  - fig5f-manhattan-off
  criterion: The session z-scores of the three Fig 5f claims, tested per monkey (10, 8 and 7 sessions)
    with the two-sided signed-rank test, exact at these sizes as MATLAB's default. The panel does not
    name its test; sign-rank is that of Fig 5f. Reproduced when the whole-delay and Off means are above
    zero with P < 0.05 in all three monkeys and no monkey has P < 0.05 above zero for On; partially
    reproduced when the whole-delay and Off effects hold in at least two monkeys.
- id: edfig9a-pair-firing-rates
  statement: The geometric mean firing rate of pairs differs across the eight cue locations, but not
    among locations 1 to 4 or among 5 to 8.
  source: Methods, Firing-rate-matched control; Extended Data Fig. 9a
  quote: The geometric mean firing rate of pairs of units varied significantly across the eight cue
    locations (one-way ANOVA, P = 0.002; Fig. 6a ). Geometric mean firing rates were statistically
    indistinguishable, however, across cue locations 1–4 ( P = 0.332) and 5–8 ( P = 0.884)
  statistics:
  - about: all eight locations
    test: one-way ANOVA
    p: 0.002
  - about: locations 1 to 4
    test: one-way ANOVA
    p: 0.332
  - about: locations 5 to 8
    test: one-way ANOVA
    p: 0.884
  criterion: Geometric mean of the two units' delay firing rates at each location, averaged over a
    session's pairs, for the pairs of the CCG analysis. One-way ANOVA on location with sessions as
    observations, as the figure's lines are sessions. The normalisation is not described; readings are
    (a) division by the session's mean over locations; (b) z-score within session. The numbering of
    locations is not defined in the text; taskCode.m numbers them 1 to 8 from 0 to 315 degrees in 45
    degree steps, which is followed. Reproduced when the ANOVA over eight has P < 0.05 and both ANOVAs
    over four have P of at least 0.05, under reading (a); partially reproduced when only the first
    holds. Reading (b) is shown as a variant, since two of the three parts claim absence.
- id: edfig9b-matched-delay-and-off
  statement: With the comparison confined to cue locations matched in firing rate, the ensembles remain
    cue-specific over the whole delay and during Off states.
  source: Results, Cue-specific neuronal ensembles during memory delay, paragraphs 2 and 3; Extended
    Data Fig. 9b
  quote: This effect remained significant when confined to a comparison of firing-rate-matched conditions
    ( P < 0.001, sign-rank ... This pattern of effects remained when confined to comparisons of
    firing-rate-matched conditions ( P = 0.062 and 0.001 for On and Off states, respectively, sign-rank
  statistics:
  - about: whole delay
    test: sign-rank
    p: 0.001
    p_relation: "<"
    n: 25 sessions
  - about: Off states
    test: sign-rank
    p: 0.001
    n: 25 sessions
  criterion: MANHATTAN averaged over the 12 pairs of locations within 1 to 4 and within 5 to 8 only
    (Firing-rate-matched control; numbering as in edfig9a-pair-firing-rates). Reproduced when the mean
    z is above zero with P < 0.05 by SIGN-RANK both for the whole delay and for Off states; partially
    reproduced for one of them. O2, O5, O6 and O7 are open and each reading is run.
- id: edfig9b-matched-on
  statement: With firing rates matched, the ensembles are not significantly cue-specific during On
    states.
  source: Results, Cue-specific neuronal ensembles during memory delay, paragraph 3; Extended Data Fig.
    9b
  quote: This pattern of effects remained when confined to comparisons of firing-rate-matched conditions
    ( P = 0.062 and 0.001 for On and Off states, respectively, sign-rank
  statistics:
  - about: On states
    test: sign-rank
    p: 0.062
    n: 25 sessions
  criterion: As edfig9b-matched-delay-and-off, for On states. A claim of absence. Reproduced when
    SIGN-RANK has P of at least 0.05; not reproduced when P < 0.05 with a mean above zero. Judged with
    reading (a) of O2, O5, O6 and O7; the other readings are shown as variants. The mean z is reported.
- id: fig6b-cross-temporal-generalization
  statement: Decoders trained on the cue-evoked response generalize across the whole memory delay, a
    stable memory code.
  source: Results, Cue-specific neuronal ensembles during memory delay, last paragraph (after the Fig. 6
    legend); Figure 6b
  quote: the trial-averaged performance of classifiers trained on cue-evoked responses successfully
    generalized across the entire memory delay
  statistics:
  - test: cluster-mass test
    p: 0.001
    p_relation: "<"
    corrected: cluster mass, multiple comparisons
    n: 25 sessions
  criterion: DECODER with the classifiers of each time point trained on half the trials and tested at
    every time point on the other half (Classification of cue location, cross-temporal); accuracy
    averaged over sessions; above-chance region by a cluster-mass test at P < 0.001. The cluster test's
    form is not described; sign flips of session accuracy minus 0.5 with a per-point threshold of 1.96,
    the threshold used for states, are used. The evoked response is 0 to 400 ms after cue (Fig 6c and
    Joint selectivity). Readings of trained on cue-evoked responses are (a) accuracy averaged over
    training times from 0 to 400 ms; (b) at least one training time from 0 to 400 ms. Reproduced when,
    under one reading, accuracy is in the above-chance region at every test time from 500 to 1,400 ms;
    partially reproduced when it is at more than half of them.
- id: edfig10a-dpca-variance
  statement: In demixed PCA of the delay, cue location explains 29.3% of population variance, time 9.3%
    and their interaction 4.5%, so the code is mostly stable.
  source: Extended Data Fig. 10a; numbers from the Peer Review File, page 13
  quote: Across sessions, cue explained 29.3% of population variance, while the interaction of cue and
    time explained 4.5% (Fig. S12a, Fig. R4a, below). Time-varying signals unrelated to mnemonic coding
    explained 9.3% of population variance
  expected:
  - quantity: variance explained by cue
    value: 29.3
    tolerance: 2.93
    unit: percent
  - quantity: variance explained by time
    value: 9.3
    tolerance: 0.93
    unit: percent
  - quantity: variance explained by cue and time interaction
    value: 4.5
    tolerance: 0.45
    unit: percent
  criterion: dPCA of RATES from 500 to 1,400 ms per session, as in the paper's ref 50 (Kobak et al.
    2016), with marginalisations cue, time and their interaction; percentages averaged over sessions.
    The number of components, the regularisation and the denominator are not given, and the three
    values sum to 43%, so they are not shares of the trial-averaged signal alone. Readings are (a)
    share of total variance of trial-averaged rates explained by the components of each
    marginalisation; (b) the same with a further noise part from single-trial variability in the
    denominator. The components number (i) 20, the default of the dPCA authors' toolbox, or (ii) all
    available. Reproduced when all three are within tolerance under one reading; partially reproduced
    when cue explains more than time and time more than the interaction, the order the finding rests
    on.
- id: edfig10bc-dpca-first-component
  statement: In 21 of 25 sessions the leading dPCA component carries the cue in a time-invariant way; in
    the other 4 it is a cue-invariant ramp and the second component carries the cue.
  source: Extended Data Fig. 10b and 10c
  quote: For 21 of the 25 total experimental sessions, the dPCA component explaining the most variance in
    the data encoded the cue in a time-invariant manner. The largest component from the remaining 4
    sessions was a cue-invariant ramp unrelated to mnemonic coding; for these sessions (C), the second
    component captured time-invariant information about the cue.
  depends_on:
  - edfig10a-dpca-variance
  expected:
    quantity: sessions whose leading component belongs to the cue marginalisation
    value: 21
    tolerance: 2.1
  criterion: From the dPCA of edfig10a-dpca-variance, the marginalisation of the component with the most
    variance. Reproduced when the leading component is of the cue marginalisation in a number of
    sessions within tolerance, and in the other sessions it is of the time marginalisation with a cue
    component second; partially reproduced when only the count holds.
- id: edfig10d-single-unit-anova
  statement: In the delay, 67% of units have a significant effect of cue location, 29% of time and 7.6%
    of their interaction.
  source: Extended Data Fig. 10d; Methods, Single-neuron ANOVA; numbers from the Peer Review File, page
    13
  quote: We observed a significant effect of cue in 67% of neurons, time in 29%, and their interaction in
    7.6% (an average of 25 neurons per session)
  expected:
  - quantity: units with an effect of cue
    value: 67
    tolerance: 6.7
    unit: percent
  - quantity: units with an effect of time
    value: 29
    tolerance: 2.9
    unit: percent
  - quantity: units with an interaction
    value: 7.6
    tolerance: 0.76
    unit: percent
  criterion: Per unit, RATES downsampled to 100 ms steps from 500 to 1,400 ms, modelled with cue location,
    time and their interaction (Single-neuron ANOVA, which prints "firing rate" where the legend has
    time). The Peer Review File says the model is of trial-averaged rates, but an ANOVA with one value
    per cell leaves nothing to test the interaction with, so single trials are the main reading (a);
    (b) trial-averaged rates with time as a continuous regressor, which leaves residual degrees of
    freedom. The threshold is P < 0.05, as in the paper's other unit ANOVAs. Reproduced when all three
    are within tolerance under one reading; partially reproduced when only the order cue, time,
    interaction holds.
- id: fig6c-proportions-of-pairs
  statement: For a given cue location, 1.47% of pairs respond preferentially to it in the evoked response
    and 1.4% have a significant CCG for it in the delay.
  source: Results, Cue-specific neuronal ensembles during memory delay, last paragraph; Figure 6c
  quote: when considering any single cue location, 1.47 ± 0.4% of neuronal pairs responded preferentially
    to that cue location shortly after cue onset (average percentage across the eight possible cue
    locations). In addition, an average of 1.4 ± 0.2% of neuronal pairs exhibited significant CCGs to
    that cue location during memory delay
  depends_on:
  - ccg-prevalence
  expected:
  - quantity: pairs jointly selective for a given cue location
    value: 1.47
    tolerance: 0.4
    unit: percent
  - quantity: pairs with a significant CCG for a given cue location
    value: 1.4
    tolerance: 0.2
    unit: percent
  criterion: A unit is selective when a one-way ANOVA of its rate from 0 to 400 ms after cue on cue
    location has P < 0.05, and it prefers the location of its greatest mean rate; a pair is jointly
    selective when both prefer the same location (Joint selectivity). Percentages are per location,
    averaged over the eight and over sessions. Reproduced when both are within tolerance, partially
    reproduced when one is, under one reading of O5, O6 and O8, the last read here for pairs, (a) all
    pairs of the session or (b) pairs of units above 1 Hz.
- id: fig6d-joint-selectivity-connectivity
  statement: Pairs that respond in the evoked period to a cue and have a significant CCG for the same cue
    in the delay are 2.5 times more frequent than independence predicts.
  source: Results, Cue-specific neuronal ensembles during memory delay, last paragraph; Figure 6d
  quote: we found that pairs showing spiking responses and significant CCGs to the same cue were observed
    2.5 times more than expected ( P < 0.001, sign-rank; Fig. 6d )
  statistics:
  - test: sign-rank, two-sided
    p: 0.000012
    n: 25 sessions
  depends_on:
  - fig6c-proportions-of-pairs
  expected:
    quantity: observed over expected proportion of jointly selective and connected pairs
    value: 2.5
    tolerance: 0.25
  criterion: The proportion of pairs both jointly selective and connected for a cue location, divided by
    the product of the two proportions of fig6c-proportions-of-pairs, per session, tested over sessions
    against 1 by SIGN-RANK (the legend prints "versus one-sided", read as against one). The order of
    averaging is open. Readings are (a) the ratio per location, averaged over locations; (b) the
    proportions averaged over locations first, then the ratio. Reproduced when the mean over sessions
    is within tolerance and above 1 with P < 0.001 under one reading; partially reproduced when it is
    above 1 with P < 0.05. O5, O6 and O8 are open.
- id: unit-participation
  statement: Overall 55% of units have a cue-specific evoked response, 81% take part in a cue-specific
    functional connection and 10.4% take part in a pair that is both jointly selective and connected.
  source: Results, Cue-specific neuronal ensembles during memory delay, last paragraph
  quote: Overall, 55% of neurons showed a cue-specific evoked response, 81% were involved in a
    cue-specific functional connection and 10.4% were involved in such jointly selective and connected
    pairs.
  depends_on:
  - fig6c-proportions-of-pairs
  expected:
  - quantity: units with a cue-specific evoked response
    value: 55
    tolerance: 5.5
    unit: percent
  - quantity: units in at least one significant CCG
    value: 81
    tolerance: 8.1
    unit: percent
  - quantity: units in a jointly selective and connected pair
    value: 10.4
    tolerance: 1.04
    unit: percent
  criterion: Selectivity and connection as in fig6c-proportions-of-pairs. A unit takes part in a
    cue-specific connection when it is in a significant CCG at (a) one or more cue locations; (b) at
    least one but not all eight locations for the same pair. The percentage is (i) over all units
    pooled, as "Overall" suggests, or (ii) the mean over sessions. O5, O6 and O8 are open. Reproduced
    when all three values are within tolerance under one reading, partially reproduced when two are.
EOF
python tools/claims_check.py claims/panichello-2024.yaml paper/10.1038-s41586-024-08139-9.txt
grep -n -P "—|\brather\b" claims/panichello-2024.yaml; awk 'length>104' claims/panichello-2024.yaml
python -c "
import yaml;c=yaml.safe_load(open('claims/panichello-2024.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')])
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The file checks clean. One detail came from memory, the dPCA toolbox's component count, so I'm checking it at the source.

**Agent calls Bash**

```bash
cd "$TMPDIR"; for f in dpca_demo.m dpca.m; do echo "== $f"; curl -sfL https://raw.githubusercontent.com/machenslab/dPCA/master/matlab/$f | grep -n -i -E "numcomp|dpca\(.*[0-9]+|lambda'" | head -14; done
```

Result: the fetched text is not kept.

**Agent**

It's the demo's value; the function has no default. Correcting that wording.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/panichello-2024.yaml';s=open(p).read()
a="""denominator. The components number (i) 20, the default of the dPCA authors' toolbox, or (ii) all
    available."""
b="""denominator. The components number (i) 20, as in the demo script of the dPCA authors' toolbox
    (machenslab/dPCA, matlab/dpca_demo.m; the function itself has no default), or (ii) all available,
    with the toolbox's default regularisation of zero."""
assert s.count(a)==1
open(p,'w').write(s.replace(a,b))
E
python tools/claims_check.py claims/panichello-2024.yaml paper/10.1038-s41586-024-08139-9.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/panichello-2024.yaml` with 44 claims. The checker reports 0 problems. I did not commit or push anything.

**Text read**
- I read the version of record (PMC11634780): main text, Methods, Extended Data legends, Reporting Summary and Peer Review File.
- I viewed ten Peer Review File pages, which reprint some Extended Data panels.
- I read the paper's GitHub code at commit 06492ac. It covers the On-state clustering, beta mixtures, cross-correlograms (CCGs) and the task. It has no code for the decoder, tuning, demixed PCA (dPCA), regressions, Manhattan distance or joint selectivity.
- I opened no dataset files. A search of the registry's own target list did show me the dataset's file count, size, format and one file name. The file's opening comment says so, and no claim rests on it.

**Counts**

| Field | Claims |
|---|---|
| Quote | 43 |
| Inferred note instead of a quote (Extended Data Fig. 7, per-monkey Manhattan distance) | 1 |
| Statistics | 20 |
| Expected values | 20 |
| Criterion | 44 |

**Shared open details, with the readings named**
- **O1, boxcar alignment:** centred, or covering the preceding 100 ms.
- **O2, Off threshold (P > 0.20):** one-sided or two-sided.
- **O3, span for counting states:** 0 to 1,400 ms, or up to fixation offset.
- **O4, trials behind the state counts:** the preferred cue location only, or all correct trials. The paper's 1,653 trials is only about 66 per session.
- **O5, CCG peak:** the maximum over all lags, or only within 10 ms.
- **O6, 1 Hz rate criterion:** measured over the delay, the delay at that cue location, or the whole recording.
- **O7, Manhattan label shuffle:** one permutation for all pairs, or one per pair.
- **O8, denominators:** all units, or only those above 1 Hz.
- **O9, "immediately after fixation offset":** the first sample after it, or the first whose boxcar lies wholly after it.
- **O10, error trials:** decoders trained on correct trials only, or on all trials.

**Open details within single claims**
- **Decoding and behaviour:** the unit of the within-session accuracy test, and when confidence is taken for the reaction-time regression.
- **Firing rates:** how variance explained is computed, and how the held-out halves are joined.
- **CCGs:** how the eight cues enter the 1.36% of pairs.
- **dPCA:** the number of components and the variance denominator.

For claims of absence, the outcome is judged on one stated reading and the others are shown as variants.

**Missing or unclear in the paper**
- There was no article PDF, so I did not see Figs 1 to 6 or some Extended Data panels.
- No performance value is printed for Fig. 1b. The 0.73 threshold in that criterion is my choice, read off a reprinted plot.
- No test is printed for the microsaccade, state-accuracy, state-reaction-time or unit-distance findings. Their criteria use the direction of the effect or the paper's intervals.
- The example session with z = 2.85 is not identified, so that claim may not be testable.
- The paper prints both 8,225 and 8,255 units. I used 8,225, which appears throughout the main text.
- The dPCA, single-unit ANOVA and mixture-mode numbers appear only in the Peer Review File.

## End of run

38 turns, 5 minutes, $2.31 at API prices, result: success.
