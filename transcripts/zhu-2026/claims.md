# zhu-2026 · claims · run 51842573156

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
```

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

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims tools; wc paper/*.txt; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 25,
 "limit": 175
}
```

```
25	comes from the paper. Where the paper leaves a method open, the choice made is
26	stated as an assumption, and the outcome is marked as resting on it.
27	
28	Reader runs are made with the [Paper run](../.github/workflows/papers.yml)
29	workflow (roles `claims`, `claims-check` and `answer`), the only runs that
30	write the claims file. The other runs are made with the
31	[Agent run](../.github/workflows/attempt.yml) workflow, one role at a time:
32	`author`, `author-answers` when a reader answered a question on the claims
33	file, `verifier-1`, `author-revise-1`, `verifier-2`, `author-revise-2`, and,
34	when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
35	transcript and final report are kept in
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
[... 155 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls tools | head -50; ls claims/zhu* ; grep -rl 7m0cfxq94 --include=* . 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.103255.1.txt",
 "limit": 110
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.103255.1.txt",
 "offset": 111
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/dryad-7m0cfxq94.yaml papers/datasets/zhu-2026.yaml; grep -n -B5 -A40 'elife.103255' papers/manifest.yaml; cat transcripts/match/dryad-7m0cfxq94/paper-match-report.md; python - <<'E'
import json
d=json.load(open('targets/dryad.json'))
s=json.dumps(d); i=s.find('7m0cfxq94'); print(s[max(0,i-1500):i+3000])
E
```

```
# Whether each paper Dryad:7m0cfxq94 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dryad
  id: 7m0cfxq94
date: '2026-12-25'
papers:
- doi: 10.7554/elife.103255
  relation: primary_article
  checks:
    text: false
  verdict: primary
  by: agent
  reason: The paper names this dataset as the deposit of all its raw data. The four border ownership session files and the CRF and nCRF cross-correlogram files listed by the archive fit the paper's four Neuropixels recordings in macaque V1 and its two stimulus conditions.
  evidence:
  - source: Data availability
    quote: All raw data generated as part of this study are deposited at https://doi.org/10.5061/dryad.7m0cfxq94
  - source: Results
    quote: recorded across the four recording sessions during CRF and nCRF stimulation
  - source: archive metadata
[... 63 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,200p tools/claims_check.py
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

[... 93 more lines not kept]
```

**Agent**

The main text and Methods are complete. The three supplementary files (tables) aren't included, but the main text prints the numbers they support. Next, the paper's code.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code && cd $TMPDIR/code && git clone -q https://github.com/szhu-007/zhu_v1_interlaminar-signal-flow repo 2>&1 | tail -3; cd repo && git log --format='%H %ad %s' | head; find . -path ./.git -prune -o -type f -printf '%s %p\n'
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; python -c "
from scipy.stats import chi2_contingency as c
import numpy as np
a=np.array([28,48,19,28]);n=np.array([144,212,114,99]);print(c([a,n-a]),a.sum(),n.sum(),a/n)"
```

```
7df0a2a9703785e801fed8da69ae15ff22c68c6c Thu Jan 1 23:08:40 2026 -0800 Update README with DOI for Zhu et al. 2024
95df7a6425f6f64374ca33398c927c0f9b243438 Thu Jan 1 13:50:32 2026 -0800 Enhance README with function and figure descriptions
02729ee1375928cdca20753b03ad04c9d8fabb30 Thu Jan 1 13:35:08 2026 -0800 Add files via upload
7cd9619ee927553e77d7d228c2b5a51ab550252a Wed Dec 31 19:32:34 2025 -0800 Delete bo_modulation_index.m
b3be22172efc78f9134be267a3b77a36beab29af Wed Dec 31 19:31:16 2025 -0800 Add files via upload
832204834283dfdb8c72d67153014ee0da0906ac Wed Dec 31 19:11:08 2025 -0800 Add files via upload
fe39e4f0c6859a57387f3fb58bcd5571e00cfdd5 Mon Sep 9 14:45:05 2024 -0700 Initial commit
2035 ./Figure 2/bo_modulation_index.m
909 ./README.md
2872 ./Figure 3/CCG calculation/analyze_ccgs.m
2648 ./Figure 3/CCG calculation/ccg_to_attributes_V1.m
1595 ./Figure 3/CCG calculation/jitter.m
718 ./Figure 3/CCG calculation/get_significant_ccgs.m
4788 ./Figure 4/CCG_CRF_vs_nCRF.m
2248 ./Figure 5/CCG_asym_vs_bo.m
35149 ./LICENSE
Shell cwd was reset to
```

```
Exit code 1
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
  "description": "Draft. To be revised after the pilot.",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "schema_version",
    "paper",
    "claims"
  ],
  "properties": {
    "schema_version": {
      "const": 2
    },
    "dataset": {
      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
      "type": "object",
      "additionalProperties": false,
[... 326 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/code/repo && for f in README.md "Figure 2/bo_modulation_index.m" "Figure 3/CCG calculation/"*.m "Figure 4/CCG_CRF_vs_nCRF.m" "Figure 5/CCG_asym_vs_bo.m"; do echo "=== $f"; cat "$f"; echo; done; git log --stat --format='%h %s' | head -40; git show 7cd9619 | head -80
```

```
=== README.md
# Zhu_V1_interlaminar-signal-flow
This repository contains the custom analysis functions supporting Zhu, Oh, Trepka, Chen & Moore, 2024 https://doi.org/10.7554/eLife.103255.

./Figure 2/bo_modulation_index.m plot boder ownership modulation index, for each recording session, the histogram and scatter plot of individual neuron against its recorded cortical depth.

./Figure 3/CCG calculation is the function used to compute the firing-rate normalized and jitter corrected CCGs for each neuronal pair in each recording session, during CRF(grating,ori) and nCRF (border ownership) stimulation conditions. 

./Figure 4/CCG_CRF_vs_nCRF.m is the key comparison used in Figure 3D and Figure 4, to compare the interlaminar CCG asymmetry shift between CRF and nCRF stimulation conditions.

./Figure 5/CCG_asym_vs_bo.m is used in Figure 5, to demonstrate the dependence of nCRF modulation on interlaminar signal flow.

=== Figure 2/bo_modulation_index.m
clear all
close all
clc

data_path='path_to_the_dataset';
colorlabel_layer=brewermap(12,'Paired');
colorlabel_layer=colorlabel_layer([10,4,3,8,2],:);
[... 487 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
a=[28,48,19,28];n=[144,212,114,99]
def chi(a,n):
    p=sum(a)/sum(n);return sum((x-m*p)**2/(m*p*(1-p)) for x,m in zip(a,n))
print(chi(a,n),sum(a),sum(n),133/621)
print(274+1187+560+302,210+1226+382+300,1099+2402+2174+1262,7956+11431+17780+4592,447+2750+839+790,2473+11823+6998+7136)
E
grep -n '"data"' -A25 schemas/claims.schema.json | head -40; head -60 claims/zhu-2023.yaml
```

```
4.777362510508705 123 569 0.214170692431562
2323 2118 6937 41759 4826 28430
138:          "data": {
139-            "description": "What the claim's test uses: the dataset alone (`dataset`, the default); the dataset with names for its own codes taken from elsewhere (`with_labels`), which counts as the dataset; the dataset with other data from elsewhere (`with_inputs`), which is counted apart; or data the paper deposited in another public archive, which the dataset does not hold (`elsewhere`), counted apart from both. Outside sources that a test uses are listed under `inputs` in the attempt.",
140-            "enum": [
141-              "dataset",
142-              "with_labels",
143-              "with_inputs",
144-              "elsewhere"
145-            ]
146-          },
147-          "where": {
148-            "description": "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
149-            "type": "string",
150-            "minLength": 1
151-          },
152-          "datasets": {
153-            "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
154-            "type": "array",
155-            "items": {
[... 82 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/zhu-2026.yaml <<'EOF'
# Claims for Zhu, Oh, Trepka, Chen & Moore, eLife, "Dependence of contextual modulation in macaque
# V1 on interlaminar signal flow", doi:10.7554/elife.103255.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, as JATS text from Europe PMC (PMC12774416): main text, Methods,
# and the legends of Figures 1 to 5, Figure 1-figure supplement 1 and Figure 4-figure supplement 1.
# Not available to this run: Supplementary files 1 to 3 (tables: selective neurons per recording;
# CCG asymmetries per recording; the GLMs), of which the text gives only the titles, and any PDF or
# figure image. The main numbers of files 1 and 3 are printed in the Results. The numbers of file 2
# and of Figure 4-figure supplement 1 are not, so the claims on them carry no expected values.
#
# Code read. https://github.com/szhu-007/zhu_v1_interlaminar-signal-flow, commit
# 7df0a2a9703785e801fed8da69ae15ff22c68c6c. It holds bo_modulation_index.m (Figure 2E: histogram,
# sign test and depth plot of a stored index), analyze_ccgs.m, jitter.m, ccg_to_attributes_V1.m and
# get_significant_ccgs.m (CCGs, their jitter correction and selection), CCG_CRF_vs_nCRF.m (Figures 3D
# and 4) and CCG_asym_vs_bo.m (Figure 5, regressions and GLMs). It does not hold the code that
# computes the ownership index, its ANOVA, the CCG smoothing, the asymmetry, the pair indices, the
# orientation tuning, the choice of trials, or the values passed as `flag` (time window, jitter
# window, number of SDs). The figure scripts load these quantities ready made.
# The dataset's files, its README included, were not looked at.
#
# Data the paper used, as it reports them. Two adult male rhesus macaques (M1, 13 kg; M2, 8 kg),
# anesthetized (isoflurane, N2O) and paralyzed. Four Neuropixels 3A penetrations (384 channels),
# nearly perpendicular to V1: pen1 and pen2 in M1 (opercular surface, 4 to 6 degrees eccentricity),
# pen3 and pen4 in M2 (calcarine sulcus, 6 to 10 degrees). Kilosort 3 and Phy. Neurons with a
# significant visual response (paired t test against the preceding blank, 0.01) are kept, for each
# type of stimulation: 677 for CRF stimulation (159, 181, 210, 127 for pen1 to pen4) and 621 for
# nCRF stimulation (142, 179, 152, 148). Laminar compartments 5/6, 4C, 4A/B and 2/3, from current
# source density and histology. Conditions:
#   CRF stimulation: drifting Gabor gratings, 1.5 dva, 36 directions, 1 s, 5 or 10 repeats, 0.25 s
#   blank, four spatial frequencies, one or both eyes; optimal eye and frequency chosen offline.
#   nCRF stimulation (border ownership): white or black squares, 8x8 dva (also 4x4, not used for the
#   ownership index), one border in the CRFs, four orientations in 45 degree steps, two local
#   contrasts (LC1, LC2) by two object sides (Side 1 bottom-left edge, Side 2 top-right edge), 1 s,
#   10 or 20 repeats, 0.5 s blank.
#   CRF mapping in some sessions: 10x10 array over 4x4 dva, 0.2 s gratings of 0.4 dva, 15 repeats.
# Measured variables: spike times, depth and compartment of each neuron, and derived from them the
# ownership and local contrast indices and the cross-correlograms (CCGs) of neuron pairs.
#
# Methods common to several claims, and the details left open. The criteria refer to these by name.
#
# INDEX (Methods, Modulation index for border ownership). R is the mean spike rate from 0.05 to 0.5 s
# after stimulus onset, no baseline subtracted, for each local contrast and side. Ownership index =
# (mean of LC1 and LC2 for Side 1, minus the same for Side 2) / Rmax, at the one orientation optimal
# for the recording's population. Rmax is the neuron's largest response over the four conditions and
# four orientations. Positive favours Side 1. 8x8 dva objects only.
#   Open, O1, how the population's optimal orientation is chosen. Readings: (a) the border
#   orientation nearest the orientation most neurons prefer to the gratings (Results, Columnar
#   organization, speaks of a column in which "most neurons preferred an orientation of 135°");
#   (b) the border orientation with the largest population mean response to the ownership stimuli.
#   It matters only when the index is computed from spikes; the paper's code takes it as stored.
#
# ANOVA (same section; Figure 2E legend; Results, Nonclassical RF stimulation, paragraph 2). Per
# neuron, a two-factor ANOVA (MATLAB anovan) with object side and local contrast, and their
# interaction; ownership is significant when the main effect of side has p < 0.05
# (bo_modulation_index.m uses the first column of the stored p-values).
#   Open, O2, the observations. The text says "average spike rates for each condition" and "mean
#   spike counts for each condition"; four condition means leave no error term beside an
#   interaction, so the one workable reading is one value per trial (rate in 0.05 to 0.5 s; count
#   and rate give the same test). The sums of squares type is not stated; MATLAB's default (type
#   III) is used, a standard choice that changes nothing when repeats are balanced.
#
# CCG (Methods, Cross-correlograms). Spikes 0.25 to 1 s after stimulus onset, in 1 ms bins (the
# indexing of ccg_to_attributes_V1.m, 201 lags from -100 to 100 ms), binary per bin (analyze_ccgs.m);
# pairs with a geometric mean rate above 0.5 spikes/s; coincidences normalised for overlap and by the
# geometric mean rate; the CCG of jittered trains (25 ms window, expected value over all jitters,
# jitter.m) subtracted; smoothed with (0.05, 0.25, 0.4, 0.25, 0.05). Significant when the peak
# lies within 10 ms of zero and exceeds the mean of the flanks (50 to 100 ms on both sides) by 7 SD
# of the flanks. In the code the peak is the maximum over all 201 lags, so a CCG whose maximum is
# beyond 10 ms is not significant.
#   Peak lag (PL): lag of the peak, positive when reference j leads target k. Asymmetry: sum of the
#   CCG over [0, 13] ms minus its sum over [-13, 0] ms, positive when j leads k. For the four key
#   combinations the reference is in the input compartment (4C or 4A/B) and the target in the
#   feedback/horizontal compartment FHi (2/3 or 5/6), written input-FHi; negative means FHi leads.
#   Note on sign: analyze_ccgs.m stores the lag at which j leads by 100 ms in the first column, and
#   ccg_to_attributes_V1.m flips the sign (100 - column + 1). The orientation of a CCG array must
#   be settled against the definition above before an asymmetry is computed from it.
#   Open, O3, the trials that enter a CCG. The text says only "during either CRF (Gabor gratings) or
#   nCRF (border ownership) stimulation conditions". Readings for CRF: all 36 directions at the
#   optimal eye and spatial frequency (Methods, Visual stimulation). Readings for nCRF: (a) all
#   8x8 dva presentations, four orientations; (b) all presentations, 4x4 included; (c) 8x8 at the
#   population's optimal orientation.
#   Open, O4, the PSTH that the jitter preserves. Readings: (a) over all trials given, pooled, as
#   jitter.m does with the one trials matrix it is passed; (b) within each stimulus condition.
#   O3 and O4 matter only when CCGs are computed from spikes. The paper's figure scripts start from
#   stored significant CCGs with their asymmetry, peak and pair indices.
#   Also not stated: get_significant_ccgs.m requires a minimum flank SD (flag.sig_min_std) whose
#   value is given nowhere; zero (any positive SD) is the standard choice.
#
# TESTS (Methods, Statistical tests; code). Sign test (MATLAB signtest) against a zero median;
# two-sided Wilcoxon rank-sum (ranksum, 'tail', 'both') between CRF and nCRF CCGs; ordinary least
# squares (fitlm). No correction for multiple comparisons is reported. The 0.05 level is stated for
# the ANOVA and used in the Figure 2 legend; the paper does not restate it for the other tests, and it
# is used for them here.
#
# TOLERANCES. 10% of the reported value, but never less than half a unit of the last printed digit,
# since a smaller one would ask for more than the paper prints. Median peak lags have 0.25 ms, as
# lags are whole milliseconds and their medians move in steps of 0.5 ms.
#
# Two places where the paper's printed numbers disagree with each other, named in the claims they
# touch: the selective fraction of pen4 (fig2e-bown-fraction) and the total of CRF pairs in the four
# key combinations (fig4-interlaminar-pair-counts).
schema_version: 2
paper: doi:10.7554/elife.103255
claims:
- id: fig1c-crfs-overlap
  statement: In these nearly perpendicular penetrations the classical receptive fields of V1 neurons
    largely overlap across cortical depth.
  source: Results, Classical RF stimulation in single V1 columns, paragraph 1; Figure 1C
  quote: As a result of the nearly perpendicular penetrations, the visual CRFs of V1 neurons were
    largely overlapping across the cortical depth
  criterion: CRF outlines as in Methods, Receptive field mapping (mean spike count 0.05 to 0.25 s
    after onset on the 10x10 grid, interpolated to 40x40, Gaussian smoothing with sigma 2, contour at
    80% of the maximum, neurons with one contour region only), stacked by depth as in Figure 1C (71
    neurons of one example). The paper shows the overlap and gives no measure of it or threshold for
    "largely". That is open, and the text offers no reading that fixes a number, so without a
    defensible measure the claim is methods_underspecified; the outlines are to be shown.
- id: fig1d-orientation-column
  statement: Neurons across cortical depth prefer very similar grating orientations in each recording;
    the modal pairwise difference in preferred orientation is 5, 5, 1 and 1 degrees for pen1 to pen4.
  source: Results, Classical RF stimulation in single V1 columns, paragraph 2; Figure 1D
  quote: The modal pairwise difference in preferred orientation between neurons across layers was near
    zero ( pen1 =5°; pen2 =5°; pen3 =1°; pen4 =1°)
  expected:
  - quantity: modal pairwise difference in preferred orientation, pen1
    value: 5
    tolerance: 0.5
    unit: degrees
  - quantity: modal pairwise difference in preferred orientation, pen2
    value: 5
    tolerance: 0.5
    unit: degrees
  - quantity: modal pairwise difference in preferred orientation, pen3
    value: 1
    tolerance: 0.5
    unit: degrees
  - quantity: modal pairwise difference in preferred orientation, pen4
    value: 1
    tolerance: 0.5
    unit: degrees
  criterion: Methods, Single neuron properties during CRF stimulation. Spike rate 0.1 to 1 s after
    onset averaged for each of 18 orientations, smoothed with a Hanning window (half-width at
    half-height 20 degrees), fitted with the von Mises function given there; the preferred
    orientation is the peak of the fit; neurons with R2 > 0.7; all pairs within a recording. The bin
    in which the mode is taken is open. Readings are (a) differences rounded to whole degrees and
    (b) the centre of the fullest bin of a histogram, with bins of 2 degrees or of 10 degrees, the
    widths whose first centres are the printed 1 and 5. Whether differences are signed is not said;
    absolute differences folded to 0 to 90 degrees are used, as the printed values are positive.
    Reproduced when the four modes are within tolerance under one reading; partially reproduced when
    they are for some of the recordings only.
- id: fig2cd-example-neurons
  statement: Four example V1 neurons are selective for border ownership and for local contrast; three
    respond more to Side 1 (neurons 1, 2 and 4) and one to Side 2 (neuron 3), and neuron 4 prefers Side
    1 at both local contrasts.
  source: Results, Nonclassical RF stimulation and border ownership, paragraph 3; Figure 2C and 2D
  quote: Three of the neurons responded more vigorously to borders belonging to the lower-left side of
    object (Side 1; p<10–14, 10–10, 10–3 for neurons 1, 2, and 4, respectively), while one neuron
    responded more vigorously to the border belonging to the upper-right side of the object (Side 2;
    p=0.014, neuron 3). Furthermore, one of the neurons showed a consistent preference for Side 1
    across both LCs (neuron 4).
  statistics:
  - about: object side, neuron 1
    test: two-factor ANOVA
    p: 1.0e-14
    p_relation: "<"
  - about: object side, neuron 2
    test: two-factor ANOVA
    p: 1.0e-10
    p_relation: "<"
  - about: object side, neuron 4
    test: two-factor ANOVA
    p: 1.0e-3
    p_relation: "<"
  - about: object side, neuron 3
    test: two-factor ANOVA
    p: 0.014
  criterion: ANOVA and INDEX as in the header. The paper does not identify the four neurons (no
    recording or unit is named), which is open. The reading the text allows is that they are among
    the 621 neurons. Reproduced when four different neurons can be found with the printed side
    effects (p < 1e-14, p < 1e-10 and p < 1e-3 with a positive index, p = 0.014 to the printed
    digits with a negative one), the third of them responding more to Side 1 at both LC1 and LC2, and
    each with a main effect of local contrast at p < 0.05, two preferring LC1 and two LC2 (Results,
    same paragraph). A match found this way shows that such neurons exist, not that they are the ones
    drawn, and is to be marked so.
- id: fig2e-bown-fraction
  statement: Of 621 V1 neurons, 133 (21.4%) respond differently to identical borders that belong to
    opposite sides of an object (28.2, 27.9, 18.4 and 8.4% for pen1 to pen4), in anesthetized animals.
  source: Results, Nonclassical RF stimulation and border ownership, paragraph 4; Figure 2E
  quote: Across the 621 neurons recorded in four sessions, we found that 133 neurons (21.4% overall;
    pen1 =28.2%; pen2 =27.9%; pen3 =18.4%; pen4 =8.4%) responded differently to identical borders yet
    belonging to opposite sides of the object
  expected:
  - quantity: neurons with significant border ownership, all recordings
    value: 133
    tolerance: 13.3
    unit: neurons
  - quantity: fraction with significant border ownership, all recordings
    value: 21.4
    tolerance: 2.14
    unit: percent
  - quantity: fraction with significant border ownership, pen1
    value: 28.2
    tolerance: 2.82
    unit: percent
  - quantity: fraction with significant border ownership, pen2
    value: 27.9
    tolerance: 2.79
    unit: percent
  - quantity: fraction with significant border ownership, pen3
    value: 18.4
    tolerance: 1.84
    unit: percent
  - quantity: fraction with significant border ownership, pen4
    value: 8.4
    tolerance: 0.84
    unit: percent
  criterion: Fraction of the visually responsive neurons whose main effect of object side has p < 0.05
    (ANOVA in the header). The printed pen4 value does not fit the other numbers. With the printed
    sizes (142, 179, 152, 148), the first three fractions are 40, 50 and 28 neurons, which leaves 15 of
    133 for pen4, or 10.1% of 148; no whole number of 148 neurons gives 8.4%, while 15 of 179 (the size
    of pen2) does. Readings for pen4 are (a) the fraction of its own neurons is 8.4%, as printed, and
    (b) its count divided by 179 is 8.4%. Reproduced when the overall count and fraction and the first
    three fractions are within tolerance and pen4 is under (a) or (b); partially reproduced when the
    overall values are and a recording's is not.
- id: bown-all-compartments
  statement: Neurons with border ownership are found in every laminar compartment, input layer 4C
    included (5/6 19.4%, 4C 22.6%, 4A/B 16.7%, 2/3 28.3%), and their proportion does not depend on the
    compartment.
  source: Results, Nonclassical RF stimulation and border ownership, paragraph 4
  quote: "Neurons with Bown were found within all cortical laminar compartments, including input layer 4 C
    (5/6: 28/144=19.4%; 4 C: 48/212=22.6%; 4 A/B: 19/114=16.7%; 2/3: 28/99=28.3%; Supplementary file 1 ),
    and the proportion was independent of laminar compartment ( χ 2 (3)=4.78, p=0.19, chi-square test of
    homogeneity)"
  statistics:
  - test: chi-square test of homogeneity
    statistic: chi2(3) = 4.78
    p: 0.19
    n: 144, 212, 114 and 99 neurons in 5/6, 4C, 4A/B and 2/3
  expected:
  - quantity: fraction with border ownership, layers 5/6
    value: 19.4
    tolerance: 1.94
    unit: percent
  - quantity: fraction with border ownership, layer 4C
    value: 22.6
    tolerance: 2.26
    unit: percent
  - quantity: fraction with border ownership, layers 4A/B
    value: 16.7
    tolerance: 1.67
    unit: percent
  - quantity: fraction with border ownership, layers 2/3
    value: 28.3
    tolerance: 2.83
    unit: percent
  - quantity: chi-square statistic, 3 degrees of freedom
    value: 4.78
    tolerance: 0.478
  depends_on:
  - fig2e-bown-fraction
  criterion: Significant neurons (ANOVA in the header) counted by compartment and compared with a
    chi-square test of homogeneity on the 4 by 2 table (Methods, Statistical tests). The absence of a
    dependence is judged on that test at 0.05 alone, and it is reproduced when p is 0.05 or more and
    every compartment holds significant neurons; not reproduced when p < 0.05. If the test agrees but
    a fraction is outside its tolerance, partially reproduced. The printed counts
    sum to 569 neurons and 123 significant ones, not 621 and 133, so 52 neurons are in none of the
    four compartments. The paper does not say where they lie; the code has a fifth label, WM.
- id: bown-local-contrast-dependence
  statement: Most neurons with border ownership also depend on local contrast (96, 15.5% of all
    neurons), and ownership independent of local contrast is rare (37, 6.0%).
  source: Results, Nonclassical RF stimulation and border ownership, paragraph 4
  quote: "Of all V1 neurons, 96 (15.5%) exhibited Bown depending on the LC (5/6: 11.1%; 4 C: 17.9%; 4 A/B:
    14.0%; 2/3: 20.2%), while 37 (6.0%) showed significant effects independent of local contrast (5/6:
    8.3%; 4 C: 4.7%; 4 A/B: 2.6%; 2/3: 8.1%)"
  expected:
  - quantity: neurons with border ownership that depends on local contrast
    value: 96
    tolerance: 9.6
    unit: neurons
  - quantity: neurons with border ownership independent of local contrast
    value: 37
    tolerance: 3.7
    unit: neurons
  - quantity: fraction of all neurons, dependent on local contrast
    value: 15.5
    tolerance: 1.55
    unit: percent
  - quantity: fraction of all neurons, independent of local contrast
    value: 6.0
    tolerance: 0.6
    unit: percent
  depends_on:
  - fig2e-bown-fraction
  criterion: Among neurons with a significant main effect of side, a neuron depends on local contrast
    when the main effect of the Local Contrast factor has p < 0.05 and is independent of it otherwise.
    That is the Methods' rule ("Whether they were invariant to local contrast was determined by the
    main effect of the Local Contrast factor"). The split by the side by contrast interaction is
    shown as a variant, because the Results describe the first group as selective "for only one local
    contrast". Reproduced when both counts are within tolerance; partially reproduced when
    they are not but the dependent group is still the larger. The fractions by compartment in the
    quote are reported alongside.
- id: fig2e-unimodal-continuum
  statement: In each recording the border ownership index is distributed as one continuum, generally
    unimodal, with the significant neurons at its tails and not as a separate group.
  source: Results, Columnar organization of border ownership selectivity; Figure 2E
  quote: We found that in each of the four recordings, the distributions of Bown modulation generally
    appeared unimodal, with neurons exhibiting Bown falling at the distribution tails
  depends_on:
  - fig2e-bown-fraction
  criterion: INDEX in the header, per recording, as a histogram with the edges of bo_modulation_index.m
    (-1.05 to 1.05 in steps of 0.1), significant neurons marked. The paper judges the shape by eye
    ("appeared") and names no test of unimodality and no definition of the tails, so both are open.
    The readings the text allows are (a) the histogram of each recording rises to one peak and falls,
    with no second peak formed by the significant neurons, and (b) the significant neurons lie further
    from the recording's median index than the others do (larger median absolute distance). Reproduced
    when (a) and (b) hold in all four recordings; partially reproduced when they hold in some. The
    outcome rests on this assumption.
- id: fig2e-shared-side-preference
  statement: Within a recording, neurons across cortical depth tend to prefer the same side of the
    object; the median ownership index differs from zero in each (0.14, 0.08, -0.18 and 0.10 for pen1
    to pen4).
  source: Results, Columnar organization of border ownership selectivity; Figure 2E
  quote: "That is, for each recording, the Bown modulation index differed significantly from 0 (Median
    modulation index: pen1 =0.14, p<10–12; pen2 =0.08, p=0.04; pen3 =–0.18, p<10–15; pen4 =0.10, p<10–5,
    sign test against zero-median)"
  statistics:
  - about: pen1
    test: sign test against zero median
    p: 1.0e-12
    p_relation: "<"
    n: 142 neurons
  - about: pen2
    test: sign test against zero median
    p: 0.04
    n: 179 neurons
  - about: pen3
    test: sign test against zero median
    p: 1.0e-15
    p_relation: "<"
    n: 152 neurons
  - about: pen4
    test: sign test against zero median
    p: 1.0e-5
    p_relation: "<"
    n: 148 neurons
  expected:
  - quantity: median border ownership index, pen1
    value: 0.14
    tolerance: 0.014
  - quantity: median border ownership index, pen2
    value: 0.08
    tolerance: 0.008
  - quantity: median border ownership index, pen3
    value: -0.18
    tolerance: 0.018
  - quantity: median border ownership index, pen4
    value: 0.10
    tolerance: 0.01
  criterion: INDEX in the header, over all visually responsive neurons of a recording, significant or
    not (bo_modulation_index.m takes the median and the sign test over every neuron). Reproduced when
    the four medians are within tolerance and each sign test has p < 0.05; partially reproduced when
    the tests and signs hold but a median is outside tolerance, or when they hold in some recordings
    only. The rule for the optimal orientation (O1) is open; its readings are run when the index is
    computed from spikes.
- id: fig3ab-lag-distance-and-order
  statement: In the example recording during CRF stimulation, peak lags generally grow with the
    distance between the neurons of a pair, and layer 4 neurons tend to lead superficial neurons.
  source: Results, Interlaminar cross-correlations among neurons, paragraph 3; Figure 3A and 3B
  quote: These examples illustrate the tendency of CCGs to corroborate the circuitry within V1 columns
    under CRF conditions in that (1) PLs generally increase with larger distances between pairs, and
    (2) layer 4 neurons tend to lead superficial neurons
  criterion: The paper illustrates this with eight CCGs of pen1 and gives no test in that place. Part
    (2) is judged on the sign tests of fig3d-pl-crf (4C-2/3 and 4A/B-2/3 median peak lag above zero, p <
    0.05). Part (1) is open, as neither the pairs, the measure of the trend nor a test is named. The
    readings are (a) the eight drawn pairs, which the paper does not identify, and (b) all significant
    CCGs of pen1 during CRF stimulation, absolute peak lag increasing with the difference in depth. A
    positive rank correlation at p < 0.05 is the standard choice for (b), not the paper's. Reproduced
    when (1) under (b) and (2) hold; partially reproduced when one does. The outcome rests on this
    assumption.
  depends_on:
  - fig3d-pl-crf
- id: significant-ccg-fraction
  statement: The share of neuron pairs with a significant CCG is nearly the same during CRF (6937 of
    41,759, 16.6%) and nCRF stimulation (4826 of 28,430, 17.0%).
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 1
  quote: "Of those, we found that 6937 (16.6%) and 4826 (17.0%) of the CCGs were significant (CRF: pen1 :
    1099/7956=13.8%, pen2 : 2402/11431=21.0%, pen3 : 2174/17780=12.2%, pen4 : 1262/4592=27.5%; nCRF: pen1 :
    447/2473=18.1%, pen2 : 2750/11823=23.3%, pen3 : 839/6998=12.0%, pen4 : 790/7136=11.1%). Notably, the
    proportion of significant connections was nearly identical under the two stimulus conditions"
  expected:
  - quantity: significant CCGs, CRF stimulation, all recordings
    value: 6937
    tolerance: 693.7
    unit: pairs
  - quantity: significant CCGs, nCRF stimulation, all recordings
    value: 4826
    tolerance: 482.6
    unit: pairs
  - quantity: fraction of CCGs significant, CRF stimulation
    value: 16.6
    tolerance: 1.66
    unit: percent
  - quantity: fraction of CCGs significant, nCRF stimulation
    value: 17.0
    tolerance: 1.7
    unit: percent
  criterion: CCG in the header, over all pairs of simultaneously recorded neurons with a geometric mean
    rate above 0.5 spikes/s, whatever their compartments. No test of the two fractions is reported, so
    "nearly identical" is judged by the two expected fractions. Reproduced when both fractions are
    within tolerance. The counts need the pairs whose CCG is not significant as well, or the spike
    trains; the trials used (O3) and the jitter's PSTH (O4) are open and their readings are run when
    CCGs are computed from spikes. The counts per recording in the quote are reported alongside.
- id: fig3d-pl-crf
  statement: In pen1 during CRF stimulation, neurons in the input compartments lead those in layers 2/3
    (median peak lag 2 ms for 4C-2/3 and for 4A/B-2/3) and are simultaneous with those in layers 5/6
    (0 ms for both).
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 3; Figure
    3D
  quote: "During CRF stimulation, the timing of spikes within compartments 4C and 4A/B generally preceded,
    or was simultaneous with, spikes within FHi compartments (CRF: 4C-2/3 PL = 2ms, p<10–7; 4A/B-2/3 PL =
    2ms, p<10–28; 4C-5/6 PL = 0ms, p=0.52; 4 A/B-5/6 PL = 0ms, p=0.64; Sign test against zero-median)"
  statistics:
  - about: 4C-2/3
    test: sign test against zero median
    p: 1.0e-7
    p_relation: "<"
  - about: 4A/B-2/3
    test: sign test against zero median
    p: 1.0e-28
    p_relation: "<"
  - about: 4C-5/6
    test: sign test against zero median
    p: 0.52
  - about: 4A/B-5/6
    test: sign test against zero median
    p: 0.64
  expected:
  - quantity: median peak lag, pen1, CRF, 4C-2/3
    value: 2
    tolerance: 0.25
    unit: ms
  - quantity: median peak lag, pen1, CRF, 4A/B-2/3
    value: 2
    tolerance: 0.25
    unit: ms
  - quantity: median peak lag, pen1, CRF, 4C-5/6
    value: 0
    tolerance: 0.25
    unit: ms
  - quantity: median peak lag, pen1, CRF, 4A/B-5/6
    value: 0
    tolerance: 0.25
    unit: ms
  criterion: Significant CCGs of pen1 (CCG in the header), input compartment as reference. Reproduced
    when the four medians are within tolerance, the sign test has p < 0.05 for both pairings with 2/3
    and p of 0.05 or more for both with 5/6. Partially reproduced when that holds for the pairings
    with 2/3 only or for those with 5/6 only.
- id: fig3d-pl-ncrf
  statement: In pen1 during nCRF stimulation, neurons in the input compartments no longer lead; they
    lag or are simultaneous with those in the FHi compartments (median peak lag 0 ms, and -2.5 ms for
    4C-5/6), with no median that differs significantly from zero.
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 3; Figure
    3D
  quote: "Specifically, during nCRF stimulation, the timing of spikes within compartments 4C and 4A/B
    lagged or was simultaneous with spikes within FHi compartments (nCRF: 4C-2/3 PL = 0 ms, p=0.80;
    4A/B-2/3 PL = 0 ms, p=0.70; 4C-5/6 PL = -2.5 ms, p=0.11; 4A/B-5/6 PL = 0 ms, p=0.56; Sign test against
    zero median)"
  statistics:
  - about: 4C-2/3
    test: sign test against zero median
    p: 0.80
  - about: 4A/B-2/3
    test: sign test against zero median
    p: 0.70
  - about: 4C-5/6
    test: sign test against zero median
    p: 0.11
  - about: 4A/B-5/6
    test: sign test against zero median
    p: 0.56
  expected:
  - quantity: median peak lag, pen1, nCRF, 4C-2/3
    value: 0
    tolerance: 0.25
    unit: ms
  - quantity: median peak lag, pen1, nCRF, 4A/B-2/3
    value: 0
    tolerance: 0.25
    unit: ms
  - quantity: median peak lag, pen1, nCRF, 4C-5/6
    value: -2.5
    tolerance: 0.25
    unit: ms
  - quantity: median peak lag, pen1, nCRF, 4A/B-5/6
    value: 0
    tolerance: 0.25
    unit: ms
  criterion: Significant CCGs of pen1 (CCG in the header), input compartment as reference. The absence
    of a lead is judged on the paper's sign test at 0.05. Reproduced when none of the four has p <
    0.05 and the medians are within tolerance; partially reproduced when no test is significant but a
    median is outside tolerance; not reproduced when any test is significant.
- id: fig3d-asymmetry-pen1
  statement: In pen1 CCG asymmetries differ between CRF and nCRF stimulation in all four interlaminar
    combinations, each shifted during nCRF stimulation in favour of neurons in the FHi compartments
    (shifts of the median of -0.04, -0.051, -0.034 and -0.04).
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 3; Figure
    3D, bottom row
  quote: "In each case, the distribution of asymmetries during nCRF stimulation shifted to favor neurons in
    FHi laminar compartments, when compared to CRF stimulation (4C-2/3: CRF Asym = 0.036, nCRF Asym =
    –0.004, Δ =–0.04, p<10–6; 4A/B-2/3: CRF Asym = 0.046, nCRF Asym = –0.005, Δ =–0.051, p<10–11; 4C-5/6:
    CRF Asym = –0.010, nCRF Asym = –0.044, Δ =–0.034, p=0.0015; 4A/B-5/6: CRF Asym = 0.012, nCRF Asym =
    –0.028, Δ =–0.04, p<10–5; Wilcoxon rank-sum test)"
  statistics:
  - about: 4C-2/3, CRF against nCRF
    test: Wilcoxon rank-sum test
    p: 1.0e-6
    p_relation: "<"
  - about: 4A/B-2/3, CRF against nCRF
    test: Wilcoxon rank-sum test
    p: 1.0e-11
    p_relation: "<"
  - about: 4C-5/6, CRF against nCRF
    test: Wilcoxon rank-sum test
    p: 0.0015
  - about: 4A/B-5/6, CRF against nCRF
    test: Wilcoxon rank-sum test
    p: 1.0e-5
    p_relation: "<"
  expected:
  - quantity: median asymmetry, pen1, 4C-2/3, CRF
    value: 0.036
    tolerance: 0.0036
  - quantity: median asymmetry, pen1, 4C-2/3, nCRF
    value: -0.004
    tolerance: 0.0005
  - quantity: median asymmetry, pen1, 4A/B-2/3, CRF
    value: 0.046
    tolerance: 0.0046
  - quantity: median asymmetry, pen1, 4A/B-2/3, nCRF
    value: -0.005
    tolerance: 0.0005
  - quantity: median asymmetry, pen1, 4C-5/6, CRF
    value: -0.010
    tolerance: 0.001
  - quantity: median asymmetry, pen1, 4C-5/6, nCRF
    value: -0.044
    tolerance: 0.0044
  - quantity: median asymmetry, pen1, 4A/B-5/6, CRF
    value: 0.012
    tolerance: 0.0012
  - quantity: median asymmetry, pen1, 4A/B-5/6, nCRF
    value: -0.028
    tolerance: 0.0028
  criterion: Significant CCGs of pen1 (CCG in the header), input compartment as reference; two-sided
    Wilcoxon rank-sum test of CRF against nCRF asymmetries for each combination, as in
    CCG_CRF_vs_nCRF.m. Reproduced when every test has p < 0.05 with a lower nCRF median and the
    medians are within tolerance; partially reproduced when the four shifts hold but a median is
    outside tolerance, or when fewer than four hold.
- id: fig4-interlaminar-pair-counts
  statement: Over all recordings the four interlaminar combinations hold 2573 significant pairs during
    CRF stimulation and 2118 during nCRF stimulation.
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 4
  quote: Across all recordings, we identified a total of 2573 and 2118 significant neuronal pairs from the
    four interlaminar combinations during CRF ( pen1 =274; pen2 =1187; pen3 =560; pen4 =302) or nCRF
    stimulation ( pen1 =210; pen2 =1226; pen3 =382; pen4 =300)
  expected:
  - quantity: significant interlaminar pairs, CRF stimulation, all recordings
    value: 2573
    tolerance: 257.3
    unit: pairs
  - quantity: significant interlaminar pairs, nCRF stimulation, all recordings
    value: 2118
    tolerance: 211.8
    unit: pairs
  criterion: Significant CCGs (CCG in the header) between one neuron in 4C or 4A/B and one in 2/3 or
    5/6. The printed CRF counts per recording sum to 2323, not 2573, while the nCRF counts do sum to
    2118. Readings for CRF are (a) the total 2573 and (b) the four counts, 274, 1187, 560 and 302 (total
    2323), each within 10%. Reproduced when the nCRF total is within tolerance and CRF agrees under
    (a) or (b); partially reproduced when only one stimulus condition agrees. State which reading
    matches, since a total between the two would pass both.
- id: fig4-asymmetry-4c-23
  statement: Over all recordings, the CCG asymmetry of 4C-2/3 pairs is lower during nCRF than CRF
    stimulation (median 0.012 against 0.028), a shift in favour of layers 2/3.
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 4; Figure 4
  quote: "the distribution of asymmetries during nCRF stimulation shifted to favor neurons in FHi laminar
    compartments, when compared to CRF stimulation (4C-2/3: CRF Asym = 0.028, nCRF Asym = 0.012, Δ
    =–0.016, p<10–9"
  statistics:
  - test: Wilcoxon rank-sum test
    p: 1.0e-9
    p_relation: "<"
  expected:
  - quantity: median asymmetry, 4C-2/3, CRF
    value: 0.028
    tolerance: 0.0028
  - quantity: median asymmetry, 4C-2/3, nCRF
    value: 0.012
    tolerance: 0.0012
  criterion: Significant CCGs of all four recordings pooled (CCG in the header), 4C as reference;
    two-sided Wilcoxon rank-sum test as in CCG_CRF_vs_nCRF.m. Reproduced when p < 0.05 with the lower
    median during nCRF stimulation and both medians are within tolerance; partially reproduced when
    the shift holds and a median is outside tolerance.
- id: fig4-asymmetry-4ab-23
  statement: Over all recordings, the CCG asymmetry of 4A/B-2/3 pairs is lower during nCRF than CRF
    stimulation (median 0.022 against 0.038), a shift in favour of layers 2/3.
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 4; Figure 4
  quote: "the distribution of asymmetries during nCRF stimulation shifted to favor neurons in FHi laminar
    compartments, when compared to CRF stimulation ... 4A/B-2/3: CRF Asym = 0.038, nCRF Asym = 0.022, Δ
    =–0.016, p<10–9"
  statistics:
  - test: Wilcoxon rank-sum test
    p: 1.0e-9
    p_relation: "<"
  expected:
  - quantity: median asymmetry, 4A/B-2/3, CRF
    value: 0.038
    tolerance: 0.0038
  - quantity: median asymmetry, 4A/B-2/3, nCRF
    value: 0.022
    tolerance: 0.0022
  criterion: As fig4-asymmetry-4c-23, with 4A/B as reference and 2/3 as target.
- id: fig4-asymmetry-4c-56
  statement: Over all recordings, the CCG asymmetry of 4C-5/6 pairs is lower during nCRF than CRF
    stimulation (median -0.047 against -0.033), a shift in favour of layers 5/6.
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 4; Figure 4
  quote: "the distribution of asymmetries during nCRF stimulation shifted to favor neurons in FHi laminar
    compartments, when compared to CRF stimulation ... 4C-5/6: CRF Asym = –0.033, nCRF Asym = –0.047, Δ
    =–0.014, p<10–5"
  statistics:
  - test: Wilcoxon rank-sum test
    p: 1.0e-5
    p_relation: "<"
  expected:
  - quantity: median asymmetry, 4C-5/6, CRF
    value: -0.033
    tolerance: 0.0033
  - quantity: median asymmetry, 4C-5/6, nCRF
    value: -0.047
    tolerance: 0.0047
  criterion: As fig4-asymmetry-4c-23, with 4C as reference and 5/6 as target.
- id: fig4-asymmetry-4ab-56
  statement: Over all recordings, the CCG asymmetry of 4A/B-5/6 pairs is lower during nCRF than CRF
    stimulation (median -0.05 against -0.018), a shift in favour of layers 5/6.
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 4; Figure 4
  quote: "the distribution of asymmetries during nCRF stimulation shifted to favor neurons in FHi laminar
    compartments, when compared to CRF stimulation ... 4A/B-5/6: CRF Asym = –0.018, nCRF Asym = –0.05, Δ
    =–0.032, p<10–20"
  statistics:
  - test: Wilcoxon rank-sum test
    p: 1.0e-20
    p_relation: "<"
  expected:
  - quantity: median asymmetry, 4A/B-5/6, CRF
    value: -0.018
    tolerance: 0.0018
  - quantity: median asymmetry, 4A/B-5/6, nCRF
    value: -0.05
    tolerance: 0.005
  criterion: As fig4-asymmetry-4c-23, with 4A/B as reference and 5/6 as target.
- id: asymmetry-shift-each-recording
  statement: The shift of CCG asymmetry in favour of the FHi compartments during nCRF stimulation is
    consistent across the individual recordings.
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 4;
    Supplementary file 2
  quote: This observation was consistent across individual recording sessions ( Supplementary file 2 )
  depends_on:
  - fig4-asymmetry-4c-23
  - fig4-asymmetry-4ab-23
  - fig4-asymmetry-4c-56
  - fig4-asymmetry-4ab-56
  criterion: The analysis of the Figure 4 claims within each recording. Supplementary file 2, which holds
    the values, was not available to this reader, and the text does not say what counts as consistent.
    Readings are (a) the nCRF median is below the CRF median in every combination of every recording
    (16 comparisons), and (b) it is so in every recording when its four combinations are pooled.
    Reproduced when (a) or (b) holds; partially reproduced when neither does but the shift is found
    in more than half of the 16 comparisons. The rank-sum p-value of each comparison is shown.
- id: fig4s1a-peak-lag-shift
  statement: The same shift in favour of the FHi compartments is seen over all recordings when peak lags
    are compared instead of asymmetries.
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 4; Figure
    4-figure supplement 1A
  quote: Notably, we observed a similar pattern when instead of asymmetry, we compared CCG peak lags (
    Figure 4—figure supplement 1A )
  criterion: Significant CCGs (7 SD) of all recordings pooled (CCG in the header), peak lag, two-sided
    Wilcoxon rank-sum test of CRF against nCRF for each of the four combinations (Methods, Statistical
    tests). The shifts and p-values are printed in the figure only and were not read. Reproduced when
    all four tests have p < 0.05 with nCRF lags lower; partially reproduced when some do. Lower is
    judged by the medians, as the legend does; lags are whole milliseconds, so if two medians tie, by
    the mean rank that the test itself compares, which is not the paper's wording.
- id: fig4s1b-all-pairs-shift
  statement: The same shift of asymmetry is seen when all pairs of the four combinations are compared,
    significant or not (15,920 during CRF and 11,263 during nCRF stimulation).
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 4; Figure
    4-figure supplement 1B
  quote: when we compared the total number of both significant and nonsignificant pairs (CRF = 15,920; nCRF
    = 11,263; Figure 4—figure supplement 1B )
  expected:
  - quantity: interlaminar pairs, significant or not, CRF stimulation
    value: 15920
    tolerance: 1592
    unit: pairs
  - quantity: interlaminar pairs, significant or not, nCRF stimulation
    value: 11263
    tolerance: 1126.3
    unit: pairs
  criterion: CCG in the header without the significance step, asymmetry, two-sided Wilcoxon rank-sum
    test for each of the four combinations. The medians and p-values are printed in the figure only and
    were not read. Reproduced when both counts are within tolerance and all four tests have p < 0.05
    with a lower nCRF median; partially reproduced when the shift holds in some combinations or
    the counts do not agree. It needs the CCGs of pairs that are not significant, or the spike trains,
    in which case the readings of O3 and O4 are run.
- id: fig4s1cd-stricter-criterion
  statement: The same shift is seen, in peak lag and in asymmetry, when a CCG must exceed 10 SD of the
    noise to count as significant.
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 4; Figure
    4-figure supplement 1C and 1D
  quote: when we compared CCGs with a more stringent significance criterion (10 SDs) in the combined
    dataset ( Figure 4—figure supplement 1C–D )
  criterion: CCG in the header with 10 SD in place of 7, all recordings pooled; peak lag (C) and asymmetry
    (D), two-sided Wilcoxon rank-sum test of CRF against nCRF for each of the four combinations. The
    medians and p-values are printed in the figure only and were not read. Reproduced when all eight
    tests have p < 0.05 with nCRF lower (ties of median peak lag as in fig4s1a-peak-lag-shift);
    partially reproduced when some do.
- id: fig5a-bown-vs-asymmetry
  statement: Over all recordings, pairs with lower CCG asymmetry (more flow from FHi to input layers)
    have a larger border ownership index (slope -0.32).
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 6; Figure 5A
  quote: "we observed a negative relationship between the Bown modulation index and CCG asymmetry across the
    population and within individual sessions (linear regression: population slope (β)=–0.32, p<10–27"
  statistics:
  - about: slope over all recordings
    test: linear regression
    p: 1.0e-27
    p_relation: "<"
  expected:
  - quantity: slope of pair ownership index on CCG asymmetry, all recordings
    value: -0.32
    tolerance: 0.032
  criterion: Significant CCGs during nCRF stimulation in the four interlaminar combinations, input
    compartment as reference, all recordings pooled. The pair's index is the geometric mean of the
    absolute ownership indices of its neurons (INDEX in the header; Methods, Relationship between Bown
    modulation and interlaminar signal flow). Ordinary least squares of the pair index on asymmetry
    (fitlm). Reproduced when the slope is within tolerance and has p < 0.05; partially reproduced when
    it is negative with p < 0.05 but outside tolerance. CCG_asym_vs_bo.m fits every row of the stored
    table without selecting the four combinations; if the table holds other pairs, that fit is a
    variant and the Methods' selection is the main result.
- id: fig5a-bown-vs-asymmetry-sessions
  statement: The slope of the border ownership index on CCG asymmetry is negative in each recording
    (-0.52, -0.06, -0.25 and -0.20 for pen1 to pen4), and significant in all but pen2.
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 6; Figure 5A
  quote: "individual sessions: pen1 =–0.52, p<10–5; pen2 =–0.06, p=0.14; pen3 =–0.25, p<10–4; pen4 =–0.20,
    p=0.008"
  statistics:
  - about: slope, pen1
    test: linear regression
    p: 1.0e-5
    p_relation: "<"
  - about: slope, pen2
    test: linear regression
    p: 0.14
  - about: slope, pen3
    test: linear regression
    p: 1.0e-4
    p_relation: "<"
  - about: slope, pen4
    test: linear regression
    p: 0.008
  expected:
  - quantity: slope of pair ownership index on CCG asymmetry, pen1
    value: -0.52
    tolerance: 0.052
  - quantity: slope of pair ownership index on CCG asymmetry, pen2
    value: -0.06
    tolerance: 0.006
  - quantity: slope of pair ownership index on CCG asymmetry, pen3
    value: -0.25
    tolerance: 0.025
  - quantity: slope of pair ownership index on CCG asymmetry, pen4
    value: -0.20
    tolerance: 0.02
  criterion: The regression of fig5a-bown-vs-asymmetry within each recording. Reproduced when the four
    slopes are within tolerance, with p < 0.05 for pen1, pen3 and pen4 and not for pen2; partially
    reproduced when all four are negative but a value or a p-value disagrees.
- id: fig5b-lc-vs-asymmetry
  statement: Over all recordings the local contrast index has the opposite relation, increasing with CCG
    asymmetry (slope 0.46).
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 6; Figure 5B
  quote: "the LC index was positively correlated with CCG asymmetry across the population (linear
    regression: population slope (β)=0.46, p<10–28"
  statistics:
  - about: slope over all recordings
    test: linear regression
    p: 1.0e-28
    p_relation: "<"
  expected:
  - quantity: slope of pair local contrast index on CCG asymmetry, all recordings
    value: 0.46
    tolerance: 0.046
  criterion: As fig5a-bown-vs-asymmetry, with the local contrast (LC) index. The Figure 5 legend defines
    it as the difference in responses to borders of opposite contrast polarity over the maximum
    response; no formula is given. The reading the text allows is the ownership formula with the
    factors exchanged (mean of the two sides for LC1 minus the same for LC2, over Rmax, same window and
    orientation), and the geometric mean of the absolute values for a pair ("A similar calculation was
    performed for LC (pair)"). Reproduced when the slope is within tolerance and has p < 0.05;
    partially reproduced when it is positive with p < 0.05 but outside tolerance.
- id: fig5b-lc-inconsistent-sessions
  statement: The relation of the local contrast index to CCG asymmetry is not consistent across
    recordings, with a negative slope in pen1 (-0.30) and positive ones in pen2 to pen4 (0.33, 0.23 and
    0.14).
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 6
  quote: "this relationship was not consistent across sessions (individual sessions: pen1 =–0.30, p=0.09;
    pen2 =0.33, p<10–5; pen3 =0.23, p=0.006; pen4 =0.14, p=0.04)"
  statistics:
  - about: slope, pen1
    test: linear regression
    p: 0.09
  - about: slope, pen2
    test: linear regression
    p: 1.0e-5
    p_relation: "<"
  - about: slope, pen3
    test: linear regression
    p: 0.006
  - about: slope, pen4
    test: linear regression
    p: 0.04
  expected:
  - quantity: slope of pair local contrast index on CCG asymmetry, pen1
    value: -0.30
    tolerance: 0.03
  - quantity: slope of pair local contrast index on CCG asymmetry, pen2
    value: 0.33
    tolerance: 0.033
  - quantity: slope of pair local contrast index on CCG asymmetry, pen3
    value: 0.23
    tolerance: 0.023
  - quantity: slope of pair local contrast index on CCG asymmetry, pen4
    value: 0.14
    tolerance: 0.014
  criterion: The regression of fig5b-lc-vs-asymmetry within each recording. Reproduced when the four
    slopes are within tolerance, with p < 0.05 for pen2, pen3 and pen4 and not for pen1; partially
    reproduced when the signs are as printed (pen1 negative, the others positive) but a value or a
    p-value disagrees.
- id: glm-bown-asymmetry
  statement: With interlaminar combination and recording in the model, CCG asymmetry still predicts the
    magnitude of border ownership modulation (coefficient -0.16; R2 0.11).
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 6;
    Supplementary file 3
  quote: "for Bown modulation, this analysis confirmed that the magnitude of modulation was reliably
    predicted by interlaminar information flow, independent of variations across interlaminar
    combinations and recording sessions (GLM: coefficient = –0.16 p=1.1*10–6; R2=0.11)"
  statistics:
  - about: coefficient of CCG asymmetry
    test: GLM
    p: 1.1e-6
  expected:
  - quantity: coefficient of CCG asymmetry, ownership model
    value: -0.16
    tolerance: 0.016
  - quantity: R2 of the ownership model
    value: 0.11
    tolerance: 0.011
  criterion: The data of fig5a-bown-vs-asymmetry. Pair ownership index on asymmetry, interlaminar
    combination and recording, main effects only with an intercept, the last two categorical (Methods,
    equation; CCG_asym_vs_bo.m, fitlm, so a linear model with normal errors). Pairs outside the four
    combinations have no combination in the code and drop out of the fit. Reproduced when the
    coefficient of asymmetry is within tolerance with p < 0.05 and R2 is within tolerance; partially
    reproduced when the coefficient is negative with p < 0.05 but a value is outside tolerance. The
    text does not say whether R2 is the ordinary or the adjusted one, both of which fitlm prints; both
    are readings.
- id: glm-lc-asymmetry
  statement: With interlaminar combination and recording in the model, CCG asymmetry does not reliably
    predict local contrast modulation (coefficient -0.04, p = 0.30; R2 0.27).
  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 6;
    Supplementary file 3
  quote: "For LC modulation, this analysis indicated that the magnitude of LC modulation was not reliably
    predicted by interlaminar information flow (GLM: coefficient = –0.04, p=0.30; R2=0.27; Supplementary
    file 3 )"
  statistics:
  - about: coefficient of CCG asymmetry
    test: GLM
    p: 0.30
  expected:
  - quantity: coefficient of CCG asymmetry, local contrast model
    value: -0.04
    tolerance: 0.005
  - quantity: R2 of the local contrast model
    value: 0.27
    tolerance: 0.027
  criterion: The model of glm-bown-asymmetry with the pair's LC index (fig5b-lc-vs-asymmetry). The
    absence of an effect is judged on the model's test of the asymmetry coefficient at 0.05.
    Reproduced when p is 0.05 or more, and not reproduced when p < 0.05; if the test agrees but the
    coefficient or R2 (ordinary or adjusted) is outside tolerance, partially reproduced.
EOF
python tools/claims_check.py claims/zhu-2026.yaml paper/10.7554-elife.103255.1.txt; grep -nPi '—|\brather\b' claims/zhu-2026.yaml; awk 'length>112' claims/zhu-2026.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/zhu-2026.yaml'))['claims'];ids={c['id'] for c in d}
print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')],[x for c in d for x in c.get('depends_on',[]) if x not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/zhu-2026.yaml` with 28 claims. The file passes the schema and all 28 quotes are found word for word. The checker still reports one problem: it can't parse the p-value printed as "1.1*10 –6" (`glm-bown-asymmetry`). I confirmed that value by reading, and the checker exits non-zero because of it.

## Text and code read
- **Paper:** the version of record (Europe PMC JATS, PMC12774416), covering the main text, Methods and all legends.
- **Code:** `szhu-007/zhu_v1_interlaminar-signal-flow`, commit `7df0a2a`. It starts from stored indices and stored significant cross-correlograms (CCGs). It has no code for the ownership index, its ANOVA, the CCG smoothing or the asymmetry.

## Claims

| Total | Quotes | Statistics | Criteria | Expected values |
|---|---|---|---|---|
| 28 | 28 | 16 | 28 | 21 |

## Missing from the paper text
- **Supplementary files 1 to 3:** only their titles are present. I went ahead because the Results print the main numbers of files 1 and 3.
- **Supplementary file 2 and Figure 4 supplement 1:** the per-recording asymmetries and the figure's shifts and p-values are not in the text. Four claims are therefore judged on direction and test only: `asymmetry-shift-each-recording`, `fig4s1a-peak-lag-shift`, `fig4s1b-all-pairs-shift` (which also has expected pair counts) and `fig4s1cd-stricter-criterion`.

## Printed numbers that disagree
- **CRF interlaminar pairs:** the total is given as 2573, but the four recordings sum to 2323. Both are readings. 2323 also falls within 10% of 2573, so the author must state which one matches.
- **pen4 ownership fraction:** 8.4% is impossible with 148 neurons. The other numbers imply 15 neurons, which is 10.1% of 148 or 8.4% of 179 (pen2's size). The readings are the printed value and the count over 179.
- **Laminar counts:** they sum to 569 neurons and 123 selective ones, not 621 and 133. The file notes this.

## Details left open, with the readings named
- **Population's optimal orientation:** the one nearest the grating preference, or the one with the largest mean response to the ownership stimuli.
- **ANOVA observations:** one value per trial is the only workable reading. The sums of squares type is not stated, so MATLAB's default is used.
- **Trials in nCRF CCGs:** all 8x8 objects, all objects including 4x4, or 8x8 at the optimal orientation.
- **PSTH kept by the jitter correction:** pooled over trials, or within each condition.
- **Minimum flank SD:** the code requires one but gives no value, so zero is used.
- **Mode of orientation differences:** whole degrees, or bins of 2 or 10 degrees.
- **Example neurons:** they are not identified, so a match shows only that such neurons exist.
- **"Unimodal" and lag growing with distance:** the paper names no test. The readings are stated, and the outcomes are marked as resting on an assumption.
- **"Consistent" across recordings:** all 16 comparisons shift, or each recording shifts when pooled.
- **LC index:** no formula is given, so the ownership formula is used with side and contrast exchanged.
- **GLM R²:** ordinary or adjusted.
- **Receptive field overlap (Figure 1C):** no measure and no usable reading, so it is likely `methods_underspecified`.
- **0.05 level:** the paper states it only for the ANOVA and in the Figure 2 legend. It is applied to the other tests as a convention.

I did not look at the dataset's files or its README, and nothing was committed.

## End of run

15 turns, 4 minutes, $1.58 at API prices, result: success.
