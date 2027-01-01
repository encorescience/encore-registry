# pisauro-2017 · claims · run 52939193752

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper tools; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/claims_check.py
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

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 24,
 "limit": 176
}
```

```
24	the paper before anyone analyses the data, and every method the analysis uses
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
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; which pdftotext
```

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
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
[... 334 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +24001 paper/*.txt | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +48001 paper/*.txt | head -c 3500; grep -n -i "code\|github\|supplementary" paper/*.txt | cut -c1-300
```

Result: not kept, because it reads the paper's text.

**Agent**

The Methods are in the text. Next, the rest of the legends and the supplement PDF.

**Agent calls Bash**

```bash
sed -n '169,188p' paper/*.txt; python3 -c "import pypdf" ; python3 -c "import fitz"; which mutool pdftoppm; git log --oneline | head -3; ls papers; cat papers/datasets/pisauro-2017.yaml; grep -rn -A12 "ds002734" papers/*.yaml targets* 2>/dev/null | cut -c1-600 | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-ncomms15808.supp-ncomms15808-s1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement is complete. The main text drops equations 1 and 2; the supplement gives equation 1. I'll check the peer review file for method details and try the open-access copy for equation 2.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-ncomms15808.supp-ncomms15808-s2.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/x; curl -sSL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5472767/fullTextXML" -o $TMPDIR/x/p.xml; ls -l $TMPDIR/x; grep -o '<disp-formula.\{0,1500\}' $TMPDIR/x/p.xml | head -c 5000
```

**Agent calls Bash**

```bash
curl -sSL -m 60 -A "Mozilla/5.0" https://www.nature.com/articles/ncomms15808 -o $TMPDIR/n.html; ls -l $TMPDIR/n.html; grep -n -i 'Equ2\|mathjax-tex' $TMPDIR/n.html | cut -c1-1500 | head -20
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

The equations are images, so I'll fetch those and Figure 2 in parallel with short timeouts. The main-text figures aren't under `paper/`, and Figure 2c's r value may only appear in the figure.

**Agent calls Bash**

```bash
cd $TMPDIR; grep -o '[^"]*media.springernature[^" ]*' n.html | grep -i 'Fig\|Equ' | sort -u | head -20
B=https://cdn.ncbi.nlm.nih.gov/pmc/blobs/9bd7/5472767
curl -sSL -m 20 $B/3a467e147fd0/ncomms15808-m2.jpg -o m2.jpg &
curl -sSL -m 20 $B/640434b61410/ncomms15808-m1.jpg -o m1.jpg &
wait; file m1.jpg m2.jpg
```

```
//media.springernature.com/lw381/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Equ3_HTML.gif
//media.springernature.com/lw402/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Equ1_HTML.gif
//media.springernature.com/lw447/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Equ2_HTML.gif
//media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Fig1_HTML.jpg
//media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Fig1_HTML.jpg?as=webp
//media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Fig2_HTML.jpg
//media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Fig2_HTML.jpg?as=webp
//media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Fig3_HTML.jpg
//media.springernature.com/lw685/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Fig3_HTML.jpg?as=webp
https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Fig1_HTML.jpg
https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Fig1_HTML.jpg
https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Fig2_HTML.jpg
https://media.springernature.com/lw1200/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808_Fig3_HTML.jpg
https://media.springernature.com/m685/springer-static/image/art%3A10.1038%2Fncomms15808/Med
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; U=https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fncomms15808/MediaObjects/41467_2017_Article_BFncomms15808
for i in 1 2 3; do curl -sSL -m 20 ${U}_Fig${i}_HTML.jpg -o f$i.jpg & done; wait; file f1.jpg f2.jpg f3.jpg
```

```
f1.jpg: JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, progressive, precision 8, 946x358, components 3
f2.jpg: JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, progressive, precision 8, 946x253, components 3
f3.jpg: JPEG image data, JFIF standard 1.01, aspect ratio, density 1x1, segment length 16, progressive, precision 8, 946x882, components 3
Shell cwd was reset to
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/m2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f2.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f3.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
sed -n 1,12p targets/openneuro.json | cut -c1-300; ls claims | head -50; grep -ln "FEAT\|FLAME" claims/*.yaml | head
```

```
{
 "schema_version": 1,
 "archive": "openneuro",
 "generated": "2026-12-28T16:22:09+00:00",
 "source": "https://openneuro.org/crn/graphql, chosen by hand (tools/build_openneuro_targets.py)",
 "note": "BIDS datasets whose metadata names a paper in PubMed Central, chosen by hand, favouring the smaller ones. The first three, one each of scalp EEG, intracranial EEG and fMRI, were chosen to test the pipeline on OpenNeuro. ds004504 names five papers; it keeps the one research paper in PubMed 
 "counts": {
  "with_a_paper": 161
 },
 "targets": [
  {
   "id": "ds002778",
abadchi-2020.yaml
abramson-2023.yaml
adams-2017.yaml
aerts-2018.yaml
agarwal-2018.yaml
aimon-2019.yaml
aksenov-2026.yaml
alagapan-2016.yaml
[... 51 more lines not kept]
```

**Agent**

I now have everything the Methods rest on, including equation 2, read from the publisher's image. Writing the claims file.

**Agent calls Bash**

```bash
cat > claims/pisauro-2017.yaml <<'EOF'
# Claims for Pisauro, Fouragnan, Retzler & Philiastides (2017), "Neural correlates of evidence
# accumulation during value-based decisions revealed via simultaneous EEG-fMRI",
# Nat. Commun. 8, 15808.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC5472767, JATS flattened to
# text), main text, Methods and legends; the Supplementary Information PDF (Supplementary Figures
# 1 to 5, Supplementary Tables 1 and 2, Supplementary Methods); and the published Peer Review
# File, used only where it settles a method the paper leaves unclear, and cited there. The
# flattened text drops the equations and the main figures. Equation 1 was read from the
# supplement (Supplementary Fig. 1a and Supplementary Table 2), and equation 2 and Figures 1 to 3
# from the images of the open-access article (PMC and nature.com).
#
# Code: none is linked. The paper says that data and code are available from the corresponding
# author upon request. No code was read, so no choice below is settled by code.
#
# Not seen: the dataset's data and files. Its archive title is "Evidence Accumulation in
# Value-Based decisions", which names the main (value-based) task.
#
# Data the paper used
# - Main experiment, value-based (VB) task: 24 subjects took part, 3 were removed for excessive
#   head movement, 21 analysed (8 males, 13 females, 18 to 31 years, mean 22). The paper gives
#   no movement threshold and does not identify the removed subjects.
# - Before scanning each subject rated 80 snack items from -5 to 5 in steps of 1. In the scanner
#   they chose the preferred of two items (left or right button) within 1.25 s of onset, after a
#   2 to 4 s fixation. Value difference (VD) between the items was 1, 2, 3 or 4. 400 trials (100
#   per VD level) in two blocks of 200, interleaved. A correct response is a choice of the item
#   rated higher. Trials with no response in 1.25 s were lost trials and excluded.
# - EEG, simultaneous with fMRI: 64 scalp electrodes, 5 kHz, hardware band-pass 0.016 to 250 Hz.
# - fMRI: 3T Philips Achieva, two runs of 317 volumes (first ten discarded), TR 2.5 s, TE 40 ms,
#   40 slices, 3 mm voxels; an MPRAGE T1 image (1 mm) and a B0 map.
# - Reward-based (RB) task: simultaneous EEG and fMRI in the same 21 participants, 2 blocks of
#   170 trials (described in Fouragnan et al. 2015, Nat. Commun. 6, 8107).
# - Control EEG experiment outside the scanner: 8 other subjects, one block of 100 trials of
#   passive viewing and one of perceptual (size) decisions on the same item pairs.
#
# Methods shared by several criteria, each from the paper
# - MODEL (Methods, Sequential sampling modelling; Supplementary Table 2; equation 2):
#   EA(t+1) = EA(t) + (lambda EA(t) + k VD) dt + N(0, sigma), dt = 0.001 s, noise added per step
#   with no further scaling, decision at |EA| > 1 (+1 correct, -1 error), RT = decision time +
#   nDT. For each participant the grid lambda 2.5 to 7.5 in steps of 0.5, k 0.02 to 0.4 in steps
#   of 0.02, sigma 0.003 to 0.024 in steps of 0.003, nDT 0.1 to 0.6 s in steps of 0.05 is searched
#   with 5,000 simulations per VD level for the set that maximises
#   LL = sum over VD of log KS(RT data, RT model)
#      + sum over VD of log exp(-((accuracy data - accuracy model) / 0.1)^2),
#   where KS is the P value of the two-sample Kolmogorov-Smirnov test, error RTs are given a
#   negative sign and pooled with correct RTs, and accuracies are proportions.
#   Open: whether simulated trials slower than the 1.25 s response limit are kept. Readings:
#   (M1) all are kept, as the text mentions no limit; (M2) they are dropped, as lost trials are
#   from the data. The random seed is not given (a standard choice).
# - MODEL EA PROFILE (Methods, same section): simulated trials of the best set, time-locked to
#   the decision, from -1.25 s, averaged with missing early samples left out. The text averages
#   "all the simulated trials", but Supplementary Fig. 1c shows averages that end at +1, which
#   trials ending at -1 would prevent. Readings: (P1) error trials are sign-flipped; (P2) only
#   correct trials are averaged. Its alignment with the response-locked EEG is also open.
#   Readings: (L1) the model's decision is placed 100 ms before the response, which is the motor
#   time the Methods fix and what the shaded windows of Supplementary Fig. 1c and 1d suggest;
#   (L2) the model's decision is placed at the response.
# - EEG PRE-PROCESSING (Methods, EEG pre-processing; Eye-movement artifact removal): gradient
#   template subtraction over 80 volumes, 10 ms median filter, 0.5 to 40 Hz non-causal band-pass,
#   removal of four ballistocardiogram principal components found below 4 Hz, removal of eye
#   components from a calibration run. Trials in which more than ten electrodes have an average
#   amplitude above 2 s.d. from the grand mean across electrodes (-700 to 200 ms around the
#   response) are excluded.
# - BEST ELECTRODE: for each participant the electrode of the centroparietal cluster whose average
#   response-locked trace correlates best with that participant's model EA profile.
# - DECISION WINDOW of a trial (Methods, fMRI analyses; Fig. 3a): from nDT - 100 ms after stimulus
#   onset to 100 ms before the response, nDT being the participant's fitted value.
# - GLM (Methods, fMRI pre-processing; fMRI analyses; Fig. 3a): FSL FEAT; motion correction,
#   slice-timing correction, high-pass above 100 s, 8 mm FWHM smoothing, B0 unwarping,
#   registration to MNI by a six-parameter transform to the T1 image then FNIRT (10 mm warp).
#   Four regressors convolved with a double-gamma HRF: EEG (the raw EEG time series of the best
#   electrode in each trial's decision window, zero elsewhere), VSTIM (unmodulated stick at
#   stimulus onset), VD (stick at stimulus onset scaled by VD), RT (stick at the response scaled
#   by RT). Run level with FILM, runs combined by fixed effects, subjects by FLAME 1. The design
#   is given as T x 4, so no motion or derivative regressors are added.
#   Open: whether VD and RT amplitudes are demeaned. Readings: (G1) as they are, as the text says
#   nothing of demeaning; (G2) demeaned within run. How the EEG series is resampled before
#   convolution is not given (a standard choice).
# - MAP THRESHOLD (Methods, Resampling procedure): |Z| > 2.57 and clusters of at least 76 voxels.
#   The 76 comes from 100 permutations of the regressor amplitudes and is used as printed. The
#   voxel size it refers to is not given. Readings: (V1) 2 mm MNI voxels, the FSL standard;
#   (V2) the 3 mm voxels acquired.
# - PEAK MATCH: the paper gives no rule for when a peak agrees with a tabulated one. 8 mm, the
#   smoothing FWHM of the Methods, is used as the tolerance on position.
# - SIGNIFICANCE: where the paper names no threshold for a test, 0.05 two-tailed is used, the level
#   its Methods use for electrodes (EEG data analysis) and maps (Resampling procedure).
#
# Inconsistencies inside the paper, to keep in mind
# - Supplementary Table 1 lists a pMFC cluster for VSTIM (positive), though the Results say that
#   the pMFC cluster was not observed in the other regressors.
# - Supplementary Table 1 lists no vmPFC cluster for VD, though the Results say that vmPFC was
#   modulated by VD; vmPFC is listed for RT (negative).
# - Supplementary Table 1 lists three clusters for the EEG regressor; the text discusses one.
# - The degrees of freedom 83 for 84 points (21 participants by 4 levels) is one more than a
#   Pearson correlation has.
#
# Not written as claims: the parameter recovery analysis (Supplementary Fig. 5c to 5f), which is a
# check on simulated data, and the lack of correlation between VD and the items' size, luminance
# or contrast (Methods), for which no measure or value is given.
schema_version: 2
paper: doi:10.1038/ncomms15808
claims:
- id: fig1b-accuracy-increases-with-vd
  statement: Choice accuracy (choosing the item rated higher) increases with the value difference
    between the two items.
  source: Results, Model-based EEG reveals process of EA, paragraph 1; Figure 1b, bottom
  quote: On average, accuracy (choosing the item with the highest rating) increased and reaction
    times (RT) decreased as the VD of the items increased ( Fig. 1b ; accuracy
  statistics:
  - test: two-tailed t-test on subject-specific linear regression coefficients
    statistic: t(20) = 15.7
    p: 0.001
    p_relation: "<"
    n: 21 participants
  expected:
  - quantity: t statistic of the accuracy on VD regression coefficients
    value: 15.7
    tolerance: 1.57
  criterion: >-
    Methods, Stimuli and behavioural task. For each participant a linear regression of accuracy on
    VD (1 to 4), lost trials excluded, then a two-tailed one-sample t-test of the 21 coefficients
    against zero. The paper does not say what the regression is run on. Readings: (a) single trials
    (correct 1, error 0); (b) the four mean accuracies per VD level. Reproduced when, under one
    reading, the coefficients are positive with P < 0.05 (SIGNIFICANCE, opening comment) and t is
    within tolerance. Partially reproduced when the test holds but t is outside tolerance.
- id: fig1b-rt-decreases-with-vd
  statement: Reaction times decrease as the value difference between the two items increases.
  source: Results, Model-based EEG reveals process of EA, paragraph 1; Figure 1b, top
  quote: accuracy (choosing the item with the highest rating) increased and reaction times (RT)
    decreased as the VD of the items increased ... t (20)=−3.95, P <0.001
  statistics:
  - test: two-tailed t-test on subject-specific linear regression coefficients
    statistic: t(20) = -3.95
    p: 0.001
    p_relation: "<"
    n: 21 participants
  expected:
  - quantity: t statistic of the RT on VD regression coefficients
    value: -3.95
    tolerance: 0.395
  criterion: >-
    Methods, Stimuli and behavioural task. For each participant a linear regression of RT on VD (1
    to 4), lost trials excluded, then a two-tailed one-sample t-test of the 21 coefficients against
    zero. The paper does not say what the regression is run on. Readings: (a) single trials; (b)
    the four mean RTs per VD level. Correct and error trials are both used, as the Methods exclude
    only lost trials. Reproduced when, under one reading, the coefficients are negative with P <
    0.05 (SIGNIFICANCE, opening comment) and t is within tolerance. Partially reproduced when the
    test holds but t is outside tolerance.
- id: suppfig2d-mean-rt-value-task
  statement: The mean reaction time in the value-based task is 772 ms (plus or minus 20 ms).
  source: Supplementary Figure 2d, legend
  inferred: The number is printed only in the legend of Supplementary Figure 2d ("<RT> = 772 ± 20 ms
    for VB task"), in the supplement PDF; no sentence of the main text states it.
  expected:
  - quantity: mean RT in the value-based task, over participants
    value: 772
    tolerance: 20
    unit: ms
  criterion: >-
    The mean over the 21 participants of each participant's mean RT, lost trials excluded (Methods,
    Stimuli and behavioural task). The legend does not say how the mean is formed; the other reading
    is the mean over all trials pooled. The tolerance is the paper's own spread, whose kind (s.e.m.
    or s.d.) it does not name. Reproduced when the value is within tolerance under one reading.
- id: methods-lost-trials-rare
  statement: Trials without a response within 1.25 s were extremely rare, less than 1% of all
    trials.
  source: Methods, Stimuli and behavioural task, paragraph 2
  quote: There was no cost for lost trials and overall these were extremely rare (<1% of all trials)
  criterion: >-
    The number of trials without a response within 1.25 s of stimulus onset divided by all trials
    presented, pooled over the 21 participants ("of all trials"). Reproduced when it is below 1%;
    the bound is the paper's.
- id: suppfig1-model-fits-behaviour
  statement: A leaky accumulation-to-bound model fitted to each participant reproduces mean
    accuracy (r = 0.96) and mean reaction time (r = 0.91) across participants and VD levels.
  source: Results, Model-based EEG reveals process of EA, paragraph 2; Figure 1b; Supplementary
    Figure 1a to 1c
  quote: We fitted a dynamical sequential sampling model (SSM) (that assumes a leaky
    accumulation-to-bound process) 25 to the behavioural data of each individual participant
    (accuracy ... r =0.96, t (83)=31.0, P <0.001; RT
  statistics:
  - about: accuracy, data against model
    test: correlation
    statistic: r = 0.96, t(83) = 31.0
    p: 0.001
    p_relation: "<"
    n: 21 participants by 4 VD levels
  - about: RT, data against model
    test: correlation
    statistic: r = 0.91, t(83) = 19.9
    p: 0.001
    p_relation: "<"
    n: 21 participants by 4 VD levels
  expected:
  - quantity: correlation of accuracy between data and model
    value: 0.96
    tolerance: 0.096
  - quantity: correlation of mean RT between data and model
    value: 0.91
    tolerance: 0.091
  criterion: >-
    MODEL as in the opening comment (Methods, Sequential sampling modelling; equation 2;
    Supplementary Table 2), with readings M1 and M2 on slow simulated trials. For the best set of
    each participant, the average accuracy and average RT of data and model are correlated over all
    participants and VD levels (Methods, "for all participants and VD levels"). Average RT is over
    correct and error trials, as the Methods exclude only lost trials; the coefficient is taken as
    Pearson's, since none is named. Reproduced when both correlations are within tolerance and
    significant at P < 0.05 under one reading of M.
- id: supptable2-model-parameters
  statement: The fitted model parameters average 4.69 for the leak lambda, 0.20 for k, 0.01 for
    sigma and 0.29 s for the non-decision time.
  source: Supplementary Table 2, last row
  inferred: Numbers from Supplementary Table 2; no sentence states them.
  depends_on:
  - suppfig1-model-fits-behaviour
  expected:
  - quantity: mean lambda over participants
    value: 4.69
    tolerance: 0.469
  - quantity: mean k over participants
    value: 0.2
    tolerance: 0.02
  - quantity: mean sigma over participants (0.0146 from the table's 21 rows, printed as 0.01)
    value: 0.0146
    tolerance: 0.00146
  - quantity: mean non-decision time over participants
    value: 0.29
    tolerance: 0.029
    unit: s
  criterion: >-
    MODEL as in the opening comment, with readings M1 and M2. The mean over the 21 participants of
    each best-fitting parameter. The printed mean of sigma (0.01) is rounded to one digit, so the
    mean of the 21 printed rows is used. Reproduced when all four means are within tolerance under
    one reading; partially reproduced when two or three are.
- id: suppmethods-leaky-model-lowest-bic
  statement: Models that add a threshold parameter, replace the leak by a threshold, or drop the
    leak do not fit behaviour better than the leaky model, which has the lowest BIC (696.53, against
    709.31 for the boundary, 741.49 for the joint and 836.42 for the core model).
  source: Methods, Sequential sampling modelling, last paragraph; Supplementary Methods, Alternative
    SSM models
  quote: we also tested alternative SSM models ... However, these alternative models did not provide a
    better fit to the data compared to our original model
  depends_on:
  - suppfig1-model-fits-behaviour
  expected:
  - quantity: BIC of the leaky model, summed over participants
    value: 696.53
    tolerance: 69.65
  - quantity: BIC of the boundary model, summed over participants
    value: 709.31
    tolerance: 70.93
  - quantity: BIC of the joint model, summed over participants
    value: 741.49
    tolerance: 74.15
  - quantity: BIC of the core model, summed over participants
    value: 836.42
    tolerance: 83.64
  criterion: >-
    Supplementary Methods, Alternative SSM models. Three further models are fitted as in MODEL
    (opening comment, readings M1 and M2) on the same grids: boundary (threshold theta in place of
    lambda), joint (lambda and theta) and core (neither), with theta in 0.5 to 1.5. BICs are summed
    over participants (Peer Review File, second reply to Reviewer 3, point 2). Open: the step of
    theta, for which the paper gives no value (0.1 is used as a plain choice, with 0.05 shown as a
    variant), and the number of observations in the BIC penalty. Readings of the latter: (a) the
    participant's trials; (b) the eight fitted terms of equation 2. Reproduced when the leaky model
    has the lowest summed BIC and the four values are within tolerance under one reading. Partially
    reproduced when the leaky model has the lowest BIC but values are outside tolerance.
- id: fig1c-centroparietal-cluster
  statement: One cluster of nine midline centroparietal electrodes shows EEG activity before the
    response that follows the accumulation profile predicted by the model.
  source: Results, Model-based EEG reveals process of EA, paragraph 2; Methods, EEG data analysis,
    paragraph 1; Figure 1c, inset
  quote: This analysis led to the identification of a cluster of nine midline centroparietal
    electrodes
  depends_on:
  - suppfig1-model-fits-behaviour
  expected:
  - quantity: electrodes in the cluster
    value: 9
    tolerance: 0.9
  criterion: >-
    Methods, EEG data analysis. EEG PRE-PROCESSING and MODEL EA PROFILE as in the opening comment
    (readings P1, P2, L1, L2). Each participant's average response-locked trace at each electrode is
    regressed on that participant's model EA profile from 600 to 100 ms before the response; the
    coefficients are tested over participants with a one-sample two-sided t-test at 0.05 Bonferroni
    corrected for the number of EEG electrodes; clusters need at least three significant
    neighbouring electrodes. Open: how neighbours are defined (adjacent positions of the 10-20 cap
    layout are used, a standard choice). Reproduced when, under one reading, there is a positive
    cluster over the midline centroparietal scalp (Figure 1c, inset) and it has nine electrodes.
    Partially reproduced when there is such a cluster of another size.
- id: fig1c-cluster-correlation
  statement: Across participants and the electrodes of the centroparietal cluster, the average EEG
    trace correlates with the model-predicted accumulation profile at r = 0.68 on average.
  source: Results, Model-based EEG reveals process of EA, paragraph 2; Figure 1c
  quote: the activity of which correlated significantly with the model predictions ( r =0.68±0.15, t
    (188)=30.9, P <0.001, average correlation across all subjects and electrodes in the cluster
  statistics:
  - test: t-test on correlations
    statistic: r = 0.68 ± 0.15, t(188) = 30.9
    p: 0.001
    p_relation: "<"
    n: 21 participants by 9 electrodes
  depends_on:
  - fig1c-centroparietal-cluster
  expected:
  - quantity: mean correlation over participants and cluster electrodes
    value: 0.68
    tolerance: 0.15
  criterion: >-
    Methods, EEG data analysis, paragraph 2. For each participant and cluster electrode, the
    correlation of the average response-locked trace with the participant's model EA profile, 600 to
    100 ms before the response (readings P1, P2, L1, L2 of the opening comment), then the mean over
    all participants and electrodes, tested against zero by a t-test over these values, as the 188
    degrees of freedom (21 by 9 values) show. The tolerance is the spread the paper states.
    Reproduced when, under one reading, the mean is within tolerance and P < 0.05. The electrodes
    are those of fig1c-centroparietal-cluster.
- id: suppfig1e-best-electrode-correlation
  statement: At each participant's best electrode of the cluster, the average EEG trace correlates
    with the model-predicted accumulation profile at r = 0.90 on average.
  source: Results, Model-based EEG reveals process of EA, paragraph 2; Supplementary Figure 1e
  quote: r =0.90±0.07, t (20)=61.9, P <0.001, average correlation across subject-specific electrodes
    exhibiting the highest correlation with their corresponding model-predicted accumulation profile
  statistics:
  - test: t-test on correlations
    statistic: r = 0.90 ± 0.07, t(20) = 61.9
    p: 0.001
    p_relation: "<"
    n: 21 participants
  depends_on:
  - fig1c-centroparietal-cluster
  expected:
  - quantity: mean correlation at the best electrode, over participants
    value: 0.9
    tolerance: 0.07
  criterion: >-
    Methods, EEG data analysis, paragraph 2. BEST ELECTRODE as in the opening comment; its
    correlation with the participant's model EA profile, 600 to 100 ms before the response (readings
    P1, P2, L1, L2), averaged over participants and tested against zero by a t-test. The tolerance
    is the spread the paper states. Reproduced when, under one reading, the mean is within tolerance
    and P < 0.05. The electrode is chosen on the same correlation, so the value is biased upwards by
    construction, as the paper's is.
- id: fig2a-slower-accumulation-slow-trials
  statement: At the best electrodes, accumulation activity rises more slowly on average in trials
    with long than with short reaction times.
  source: Results, Model-based EEG reveals process of EA, paragraph 3; Figure 2a
  quote: the accumulation activity of these electrodes was, on average, modulated by response times
    (slower accumulation for longer RTs)
  depends_on:
  - suppfig1e-best-electrode-correlation
  criterion: >-
    Figure 2 legend. Response-locked activity of each participant's BEST ELECTRODE, averaged over
    fast and slow trials split at the median RT, per participant (as Supplementary Figure 3a says
    for its split), then over participants. The measure is the linear slope of the average trace, as
    in Figure 2c. Its window is not stated for Figure 2; 600 to 100 ms before the response is used,
    the window of the Methods (EEG data analysis) for average traces. The paper gives no test for
    this finding and states it "on average", so it is judged on the direction. Reproduced when the
    slope of the average over participants is larger for fast than for slow trials. A paired t-test
    over participants is shown and does not decide.
- id: fig2b-slower-accumulation-difficult-trials
  statement: At the best electrodes, accumulation activity rises more slowly on average in
    difficult (small VD) than in easy trials.
  source: Results, Model-based EEG reveals process of EA, paragraph 3; Figure 2b
  quote: modulated by response times (slower accumulation for longer RTs) and task difficulty (slower
    accumulation in more difficult trials)
  depends_on:
  - suppfig1e-best-electrode-correlation
  criterion: >-
    As fig2a-slower-accumulation-slow-trials, with easy and hard trials "defined in terms of the
    median item value difference" (Figure 2 legend), which for four equally frequent levels puts VD 3
    and 4 against VD 1 and 2. The paper gives no test and states the finding "on average".
    Reproduced when the slope of the average over participants, 600 to 100 ms before the response, is
    larger for easy than for hard trials. A paired t-test over participants is shown and does not
    decide.
- id: fig2ab-rt-modulation-larger-than-vd
  statement: The modulation of accumulation activity is more pronounced along the RT than along the
    VD dimension.
  source: Results, Model-based EEG reveals process of EA, paragraph 3; Figure 2a and 2b
  quote: These modulations were more pronounced along the RT dimension compared to the VD dimension
  depends_on:
  - fig2a-slower-accumulation-slow-trials
  - fig2b-slower-accumulation-difficult-trials
  criterion: >-
    The paper gives no measure or test beyond the traces of Figure 2. With the slopes of the two
    claims it depends on, reproduced when the fast minus slow slope difference of the average over
    participants exceeds the easy minus hard difference, both taken 600 to 100 ms before the
    response. A paired t-test over participants is shown and does not decide.
- id: fig2ab-common-boundary
  statement: Accumulation activity approaches a common level at the time of decision for fast and
    slow trials and for easy and hard trials.
  source: Results, Model-based EEG reveals process of EA, paragraph 3; Figure 2a and 2b
  quote: slower accumulation in more difficult trials) while approaching a common boundary at time of
    decision
  depends_on:
  - fig2a-slower-accumulation-slow-trials
  - fig2b-slower-accumulation-difficult-trials
  criterion: >-
    The paper names no test for this, only the traces of Figure 2, so it is judged on what they
    show, which is that the traces of the two conditions converge. For each split, the absolute
    difference between the two average traces at the time of decision is compared with the largest
    absolute difference 600 to 100 ms before the response. Readings of the time of decision: (a) the
    response, time zero in Figure 2; (b) the 50 ms window centred 100 ms before the response, the
    offset of accumulation in the legend of Supplementary Figure 3e. Reproduced when, for both
    splits, the difference at decision is the smaller one under both readings. When the readings
    differ, the author decides as the protocol says. The size of the differences is reported.
- id: fig2c-slope-predicts-accuracy
  statement: Participants with steeper average accumulation slopes are more accurate on the task (r
    = 0.53).
  source: Results, Model-based EEG reveals process of EA, paragraph 3; Figure 2c (r printed in the
    panel)
  quote: participants with higher average accumulation rates exhibited better overall performance
    (higher accuracy) on the task
  depends_on:
  - suppfig1e-best-electrode-correlation
  expected:
  - quantity: percentage bend correlation of average EEG slope and accuracy
    value: 0.53
    tolerance: 0.053
  criterion: >-
    Figure 2c legend. For each participant the linear slope of the average response-locked trace over
    all trials at the BEST ELECTRODE, correlated over the 21 participants with overall accuracy by
    Wilcox's percentage bend correlation, with a 95% bootstrap confidence interval. Open: the slope
    window (600 to 100 ms before the response is used, the window of the Methods for average traces)
    and the bend constant (0.2, the usual default of the method; 0.1 is shown as a variant).
    Reproduced when r is within tolerance and the bootstrap interval excludes zero. Partially
    reproduced when r is positive and the interval excludes zero but r is outside tolerance.
- id: suppfig2b-no-accumulation-passive-viewing
  statement: When participants passively view the same item pairs, the centroparietal electrodes no
    longer show accumulation-like activity.
  source: Results, Model-based EEG reveals process of EA, paragraph 4; Supplementary Figure 2a and 2b
  quote: the same sensors capturing a gradual build-up of activity in the value task, no longer
    exhibited accumulation-like dynamics
  criterion: >-
    A claim of absence for which the paper names no test; it rests on the traces of Supplementary
    Figure 2b, from the separate EEG experiment with 8 other subjects. Supplementary Methods,
    Perceptual task and Passive Viewing: trials and the nine cluster electrodes are averaged,
    stimulus-locked and response-locked, the latter by assuming the mean RT of the perceptual task.
    Reproduced when the linear slope of the response-locked average over participants, 600 to 100 ms
    before the assumed response, does not differ from zero by a two-sided t-test over participants
    at 0.05. The test is not the paper's, so an outcome rests on an assumption; the slope is
    reported beside those of the value-based and perceptual tasks.
- id: suppfig2c-accumulation-perceptual-task
  statement: When participants judge which item is larger, the same electrodes show accumulation
    activity comparable to that in value-based choices.
  source: Results, Model-based EEG reveals process of EA, paragraph 4; Supplementary Figure 2c and 2d
  quote: when ... we asked participants to perform perceptual judgments (that is, which item is
    larger) we found accumulation activity comparable to that observed during value-based choices
  criterion: >-
    The paper names no test; it rests on the traces of Supplementary Figure 2c and 2d, from the
    separate EEG experiment with 8 other subjects. Supplementary Methods, Perceptual task and Passive
    Viewing: response-locked average over trials and the nine cluster electrodes. Reproduced when the
    linear slope of the average trace, 600 to 100 ms before the response, is positive by a two-sided
    t-test over participants at 0.05. The test is not the paper's, so an outcome rests on an
    assumption. The slope and peak are reported beside those of the value-based task.
- id: suppfig3a-slopes-weakly-predict-rt
  statement: Single-trial slopes of the accumulating EEG activity are only weakly related to
    reaction times (r = -0.13).
  source: Results, EEG-informed fMRI reveals source of EA, paragraph 2
  quote: the slopes of this accumulating activity were not strongly predictive of individual RTs ( r
    =−0.13, P <0.005)
  statistics:
  - test: correlation of single-trial EEG slope and RT
    statistic: r = -0.13
    p: 0.005
    p_relation: "<"
    n: trials of 21 participants
  depends_on:
  - suppfig1e-best-electrode-correlation
  expected:
  - quantity: correlation of single-trial slope and RT, all trials
    value: -0.13
    tolerance: 0.013
  criterion: >-
    Methods, EEG data analysis and fMRI analyses. For each trial the linear slope of the EEG at the
    BEST ELECTRODE in the DECISION WINDOW of the opening comment ("trial-specific time windows").
    Open: how trials are combined. Readings: (a) a correlation within each participant, averaged over
    participants and tested by a t-test against zero, as the paper does for its other correlations;
    (b) one correlation over all trials pooled, as Supplementary Figure 3a plots them. Open: the
    scale of RT. Readings: (c) log RT, the axis of Supplementary Figure 3a and the reply to Reviewer
    1, minor point 6, in the Peer Review File; (d) RT, as the Results word it. Reproduced when, under
    one combination, r is within tolerance and negative at P < 0.05. Partially reproduced when r is
    negative at P < 0.05 and weaker than -0.3 in size but outside tolerance; the paper sets no bound
    for "not strongly", and 0.3 is a conventional one.
- id: suppfig3a-short-long-rt-slopes
  statement: The relation between single-trial slopes and reaction times is absent in short-RT trials
    (r = -0.06, P = 0.95) and present in long-RT trials (r = -0.21, P < 0.001).
  source: Results, EEG-informed fMRI reveals source of EA, paragraph 2; Supplementary Figure 3a
  quote: Correlating separately short and long RT trial groups in our task (by a medial split on RTs)
    with the individual trial slopes of our EEG activity led to the same observation ( r =−0.06, P
    =0.95, for short RTs; r =−0.21, P <0.001; for long RTs)
  statistics:
  - about: short-RT trials
    test: correlation of single-trial EEG slope and RT
    statistic: r = -0.06
    p: 0.95
  - about: long-RT trials
    test: correlation of single-trial EEG slope and RT
    statistic: r = -0.21
    p: 0.001
    p_relation: "<"
  depends_on:
  - suppfig3a-slopes-weakly-predict-rt
  expected:
  - quantity: correlation of slope and RT, short-RT trials
    value: -0.06
    tolerance: 0.006
  - quantity: correlation of slope and RT, long-RT trials
    value: -0.21
    tolerance: 0.021
  criterion: >-
    Slopes and correlations as in suppfig3a-slopes-weakly-predict-rt, with its readings (a) to (d),
    on trials split at each participant's median RT (Supplementary Figure 3a legend). The absence in
    short-RT trials is judged on the paper's own test, the P value of the correlation, at 0.05, under
    the combination that suppfig3a-slopes-weakly-predict-rt adopts; the others are shown. Reproduced
    when the short-RT correlation is not significant, the long-RT correlation is negative and
    significant, and both values are within tolerance. Partially reproduced when the two tests hold
    but a value is outside tolerance.
- id: suppfig3b-no-serial-autocorrelation
  statement: Single-trial slopes are not explained by the slopes of the preceding four trials (mean
    R2 = 0.019).
  source: Results, EEG-informed fMRI reveals source of EA, paragraph 2; Supplementary Figure 3b
  quote: further confirmed by the absence of a serial autocorrelation in slopes across neighbouring
    trials
  depends_on:
  - suppfig1e-best-electrode-correlation
  expected:
  - quantity: mean R2 of the four-trial autoregression, over participants
    value: 0.019
    tolerance: 0.0019
  criterion: >-
    Supplementary Figure 3b legend. For each participant a linear autoregression predicts the slope
    of a trial (slopes as in suppfig3a-slopes-weakly-predict-rt) from the slopes of the past four
    trials; R2 is averaged over participants. The paper names no test or threshold; it calls the
    explained variance minimal. The finding is that R2 is small, so it is reproduced when the mean R2
    is at most 0.0209, the reported value plus its tolerance. The model with six past trials is
    shown, as the legend reports no change. How the first trials of a block and excluded trials are
    treated is not given; sequences are not carried across blocks or gaps, a standard choice.
- id: suppfig3b-slopes-independent-of-alpha
  statement: Single-trial slopes are independent of pre-stimulus alpha power, an index of attention
    (mean R2 = 0.008).
  source: Results, EEG-informed fMRI reveals source of EA, paragraph 2; Supplementary Figure 3b
  quote: the slopes of our accumulating EEG activity were independent from trial-by-trial fluctuations
    in attention, as indexed by pre-stimulus EEG power in the α-band
  depends_on:
  - suppfig1e-best-electrode-correlation
  expected:
  - quantity: mean R2 of slope on pre-stimulus alpha power, over participants
    value: 0.008
    tolerance: 0.0008
  criterion: >-
    Supplementary Figure 3b legend. For each participant a linear regression of the slope on alpha
    power in the same trial: complex Morlet wavelet, squared absolute values averaged over the 500 ms
    before stimulus onset, at the participant's peak frequency within 8 to 12 Hz, in the
    occipitoparietal sensor with the highest alpha power; R2 averaged over participants. Open: the
    number of wavelet cycles (a standard choice, 7, with 5 shown as a variant). The paper names no
    test or threshold; it calls the explained variance minimal. Reproduced when the mean R2 is at
    most 0.0088, the reported value plus its tolerance.
- id: fig3c-pmfc-tracks-eeg-accumulation
  statement: BOLD activity in a cluster of the posterior-medial frontal cortex (pMFC) correlates
    positively with the EEG-derived regressor of evidence accumulation, over and above stimulus
    onset, VD and RT (peak Z = 3.71 at MNI 8, 2, 40).
  source: Results, EEG-informed fMRI reveals source of EA, paragraph 3; Figure 3c; Supplementary
    Table 1, EEG clusters (positive correlation)
  quote: we found a cluster in pMFC that was uniquely covarying with the variability ... in our
    EEG-derived predictor ( Z >2.57, cluster corrected using a resampling procedure
  statistics:
  - test: FLAME 1 mixed-effects group analysis
    statistic: peak Z = 3.71
    p: 0.05
    p_relation: "<"
    corrected: cluster size of at least 76 voxels at |Z| > 2.57, from a resampling procedure
    n: 21 participants
  depends_on:
  - suppfig1-model-fits-behaviour
  - suppfig1e-best-electrode-correlation
  expected:
  - quantity: peak Z of the pMFC cluster
    value: 3.71
    tolerance: 0.371
  criterion: >-
    GLM and MAP THRESHOLD as in the opening comment (readings G1, G2, V1, V2). Reproduced when, under
    one reading, a positive cluster of the EEG regressor survives |Z| > 2.57 with at least 76 voxels,
    has a voxel within 8 mm of MNI (8, 2, 40) (PEAK MATCH), and has a peak Z within tolerance.
    Partially reproduced when such a cluster survives but its peak Z is outside tolerance. The
    Discussion places the cluster on the medial surface of the juxtapositional lobule cortex,
    extending ventrally to the cingulate cortex; the overlap with both is reported.
- id: supptable1-other-eeg-clusters
  statement: The EEG-derived regressor also correlates positively with activity in the left lingual
    gyrus (Z = 3.51 at -20, -72, -2) and left precentral gyrus (Z = 3.34 at -44, -14, 50), and has
    no significant negative clusters.
  source: Supplementary Table 1, EEG clusters
  inferred: Numbers from Supplementary Table 1; no sentence states them, and the main text discusses
    only the pMFC cluster.
  depends_on:
  - fig3c-pmfc-tracks-eeg-accumulation
  expected:
  - quantity: peak Z, left lingual gyrus
    value: 3.51
    tolerance: 0.351
  - quantity: peak Z, left precentral gyrus
    value: 3.34
    tolerance: 0.334
  criterion: >-
    Same map as fig3c-pmfc-tracks-eeg-accumulation. Reproduced when, under one reading, both regions
    have a surviving positive cluster with a voxel within 8 mm of the printed peak and a peak Z
    within tolerance, and no negative cluster survives. Partially reproduced when one region does, or
    when both do but a Z is outside tolerance or a negative cluster survives.
- id: results-pmfc-specific-to-eeg-regressor
  statement: In the pMFC cluster the EEG-derived regressor explains more than each of the stimulus,
    value-difference and RT regressors, and the cluster is not found in their maps.
  source: Results, EEG-informed fMRI reveals source of EA, paragraph 4
  quote: our pMFC cluster was not observed in the remaining fMRI regressors, indicating that our
    electrophysiologically derived predictor offered additional explanatory power than what was
    already conferred by our stimulus and behaviourally derived regressors (paired t- tests, all P
    <0.05)
  statistics:
  - about: EEG regressor against each of the other three, in pMFC
    test: paired t-tests
    p: 0.05
    p_relation: "<"
    n: 21 participants
  depends_on:
  - fig3c-pmfc-tracks-eeg-accumulation
  criterion: >-
    The regression coefficients of the four regressors of the GLM are averaged over the voxels of the
    group pMFC cluster for each participant and the EEG coefficient is compared with each other one by
    a paired t-test, as the Methods (fMRI analyses, last paragraph) describe for the boundary
    regressor. Open: the scale of the regressors, on which a comparison of coefficients depends.
    Readings: (a) coefficients of the regressors as built; (b) coefficients of regressors scaled to
    the same height. Reproduced when all three tests give P < 0.05 with the EEG coefficient higher
    under both readings. Whether a cluster of the other maps overlaps the pMFC cluster is reported
    and does not decide, because the paper's own Supplementary Table 1 lists a pMFC cluster for VSTIM
    (MNI -6, -4, 54, Z = 3.81).
- id: methods-pmfc-without-vd-rt-regressors
  statement: With the RT and VD regressors removed from the model, the pMFC is the only activation of
    the EEG-derived regressor.
  source: Methods, fMRI analyses, paragraph 2
  quote: The only activation we found in the EEG-informed regressor was the one capturing accumulation
    dynamics as in the main analysis (that is, pMFC) with a marginal improvement in the statistical
    significance of the area
  depends_on:
  - fig3c-pmfc-tracks-eeg-accumulation
  criterion: >-
    The GLM of the opening comment with the EEG and VSTIM regressors only (Methods, "we also removed
    the RT and VD regressors from the GLM design"), at the MAP THRESHOLD. Reproduced when, under one
    reading, a positive cluster with a voxel within 8 mm of MNI (8, 2, 40) survives and no other
    cluster of the EEG regressor does. Partially reproduced when the pMFC cluster survives together
    with others. The peak Z is compared with that of the full model and reported.
- id: suppfig3cd-pmfc-short-and-long-rt
  statement: The EEG-derived regressor predicts pMFC activity in short-RT trials alone and in long-RT
    trials alone, with overlapping clusters.
  source: Results, EEG-informed fMRI reveals source of EA, paragraph 3; Supplementary Figure 3c and 3d
  quote: the EEG variability in short RT trials (those in which the rate of EA is entirely decoupled
    from the RTs as indicated above) continued to be predictive of activity in the pMFC
  depends_on:
  - fig3c-pmfc-tracks-eeg-accumulation
  criterion: >-
    Supplementary Figure 3c and 3d legend. The EEG regressor is split into separate predictors for
    trials below and above each participant's median RT. Open: how the two enter the model. Readings:
    (a) both in one GLM with the other three regressors; (b) one GLM per trial group. At the MAP
    THRESHOLD, reproduced when, under one reading, each predictor has a surviving positive cluster
    that overlaps the pMFC cluster of fig3c-pmfc-tracks-eeg-accumulation, and the two overlap each
    other there (the conjunction of Supplementary Figure 3d, taken as the overlap of the two
    thresholded maps, since the paper does not define it). Partially reproduced when the short-RT
    predictor, which the main text rests on, has such a cluster and the rest fails.
- id: suppfig3e-eeg-better-than-boundary
  statement: The EEG regressor that carries the full accumulation dynamics predicts pMFC activity
    better than a regressor of single-trial decision boundaries (t(20) = 4.21).
  source: Methods, fMRI analyses, paragraph 3; Supplementary Figure 3e
  quote: our original regressor was a significantly better predictor of the fMRI signal in the pMFC
    than the boundary regressor ( t (20)=4.21, P <0.001; paired t -test comparison of the β
    coefficients in pMFC
  statistics:
  - test: paired t-test of the regression coefficients in pMFC
    statistic: t(20) = 4.21
    p: 0.001
    p_relation: "<"
    n: 21 participants
  depends_on:
  - fig3c-pmfc-tracks-eeg-accumulation
  expected:
  - quantity: t statistic, EEG against boundary coefficients in pMFC
    value: 4.21
    tolerance: 0.421
  criterion: >-
    Methods, fMRI analyses, paragraph 3, and Supplementary Figure 3e legend. The boundary of a trial
    is the EEG amplitude at the offset minus that at the onset of accumulation, each averaged in a 50
    ms window centred there, onset and offset being the ends of the DECISION WINDOW. It is added to
    the GLM as a separate parametric predictor. Coefficients averaged over the pMFC cluster are
    compared by a paired t-test over participants. Open: the time at which the boundary predictor is
    placed. Readings: (a) at stimulus onset, as VD is; (b) at the response, as RT is; (c) over the
    decision window. Open: the scale of the regressors. Readings: (d) as built; (e) scaled to the
    same height. Reproduced when, under one combination, the EEG coefficient is higher with P < 0.05
    and t is within tolerance. Partially reproduced when the test holds under most combinations but t
    is outside tolerance.
- id: fig3d-ppi-vmpfc-striatum
  statement: The pMFC shows a negative task-dependent coupling, scaled by VD in the decision period,
    with a cluster in the ventromedial prefrontal cortex and one in the striatum.
  source: Results, pMFC functional coupling and task-general EA, paragraph 1; Figure 3d
  quote: This analysis revealed a significant negative coupling (by VD in the decision period) between
    the pMFC and two clusters in the vmPFC and the striatum
  statistics:
  - test: psychophysiological interaction, FLAME 1 mixed-effects group analysis
    p: 0.05
    p_relation: "<"
    corrected: cluster size of at least 76 voxels at |Z| > 2.57, from a resampling procedure
    n: 21 participants
  depends_on:
  - fig3c-pmfc-tracks-eeg-accumulation
  criterion: >-
    Methods, Extracting time-series data and PPI analysis. Seed: for each participant, the overlap of
    the group pMFC cluster with that participant's second-level map at P < 0.05 uncorrected and more
    than 10 voxels, projected back to functional space, mean time series (PHY). PSY: a boxcar from
    stimulus onset to response with height VD, zero otherwise. The interaction is their product.
    MAP THRESHOLD as in the opening comment. Open: what else the model holds. Readings: (a) PSY, PHY
    and their product only; (b) these with the four regressors of the main GLM. Open: how the product
    is formed. Readings: (c) from the convolved PSY and the measured seed signal, the FSL practice;
    (d) after deconvolving the seed. The paper prints no peak coordinates; Figure 3d shows the vmPFC
    cluster on the slice x = 14 and the striatal one on x = 24. Reproduced when, under one
    combination, a negative cluster survives in each of vmPFC and striatum. Partially reproduced when
    one does. The atlas used to name the clusters is not stated, so their coordinates and labels are
    reported.
- id: results-vmpfc-striatum-modulated-by-vd
  statement: The vmPFC and the striatum are modulated by VD in the task.
  source: Results, pMFC functional coupling and task-general EA, paragraph 1; Supplementary Table 1,
    Value Difference clusters (positive correlation)
  quote: both of which have repeatedly been implicated in valuation 34 36 37 38 and were indeed
    modulated by VD in our task
  expected:
  - quantity: peak Z of VD, left dorsal striatum (MNI -30, -10, 0)
    value: 3.11
    tolerance: 0.311
  - quantity: peak Z of VD, right dorsal striatum (MNI 30, -2, 2)
    value: 2.72
    tolerance: 0.272
  depends_on:
  - suppfig1e-best-electrode-correlation
  criterion: >-
    The VD regressor of the GLM at the MAP THRESHOLD (opening comment). Supplementary Table 1 lists
    the dorsal striatum on both sides but no vmPFC cluster for VD; its nearest rows are the
    dorsomedial prefrontal (-10, 62, 22) and lateral orbitofrontal cortex (56, 36, -2 and -50, 28,
    -4). Readings for vmPFC: (a) a surviving VD cluster in ventromedial prefrontal cortex in the map;
    (b) a significant mean VD coefficient (one-sample t-test, P < 0.05) in the vmPFC cluster of
    fig3d-ppi-vmpfc-striatum. Reproduced when the striatum has a surviving positive cluster with a
    voxel within 8 mm of each printed peak and Z within tolerance, and vmPFC is modulated under one
    reading. Partially reproduced when only the striatum or only vmPFC is.
- id: supptable1-vd-map
  statement: VD correlates negatively with activity in the paracingulate cortex, occipital fusiform
    gyrus and anterior insula, and positively with lateral and dorsomedial prefrontal cortex,
    lateral orbitofrontal cortex, dorsal striatum, amygdala, superior temporal and angular gyrus.
  source: Supplementary Table 1, Value Difference clusters; Results, EEG-informed fMRI reveals source
    of EA, paragraph 4
  inferred: The regions and peaks are listed only in Supplementary Table 1; the Results say in general
    terms that these regressors exposed areas associated with value processing and task difficulty.
  depends_on:
  - suppfig1e-best-electrode-correlation
  criterion: >-
    The VD regressor of the GLM at the MAP THRESHOLD (opening comment; readings G1, G2, V1, V2). The
    peaks are, negative, (2, 10, 54), (-26, -64, -10), (-36, 20, 8), (36, 18, 4), and positive, (-32,
    20, 42), (-10, 62, 22), (56, 36, -2), (-50, 28, -4), (-30, -10, 0), (30, -2, 2), (-26, -10, -14),
    (-62, -46, 24), (-56, -52, 44). A peak is matched when a surviving cluster of the same sign has a
    voxel within 8 mm (PEAK MATCH). The paper has no rule for a whole table, so the protocol's 10%
    is applied to the count. Reproduced when at least 12 of the 13 are matched under one reading;
    partially reproduced when at least 7 are. The table's Z of 2.44 at (-50, 28, -4) is below the
    paper's own threshold of 2.57.
- id: supptable1-rt-map
  statement: RT correlates positively with activity in occipitotemporal cortex, anterior insula,
    superior frontal and precentral gyrus, thalamus and lateral prefrontal cortex, and negatively
    with medial prefrontal cortex including vmPFC, lateral occipital and postcentral cortex, middle
    temporal gyrus and precuneus.
  source: Supplementary Table 1, RT clusters; Results, EEG-informed fMRI reveals source of EA,
    paragraph 4
  inferred: The regions and peaks are listed only in Supplementary Table 1; the Results say in general
    terms that these regressors exposed areas associated with task difficulty and motor execution.
  depends_on:
  - suppfig1e-best-electrode-correlation
  criterion: >-
    The RT regressor of the GLM at the MAP THRESHOLD (opening comment; readings G1, G2, V1, V2). The
    peaks are, negative, (-2, 62, 24), (-2, 46, 0), (-40, -74, 42), (42, -20, 54), (-60, -6, -18),
    (60, -4, -14), (-4, -22, 54), (-6, -52, 36), and positive, (38, -52, -22), (-42, -48, -12), (-36,
    -88, -4), (42, -78, -6), (4, -70, -8), (44, 20, -2), (-34, 24, 4), (24, -4, 72), (-16, -2, 74),
    (-32, -6, 62), (-2, -28, 30), (50, -36, 6), (-12, -24, 10), (8, -16, 10), (46, 46, 14), (-44, 42,
    18), (10, -26, -26). A peak is matched when a surviving cluster of the same sign has a voxel
    within 8 mm (PEAK MATCH). The paper has no rule for a whole table, so the protocol's 10% is
    applied to the count. Reproduced when at least 23 of the 25 are matched under one reading;
    partially reproduced when at least 13 are.
- id: supptable1-vstim-map
  statement: Stimulus onset correlates positively with activity in the occipital pole on both sides,
    pMFC and left precentral gyrus, and negatively with superior temporal, inferior and lateral
    frontal, precuneus, posterior cingulate and dorsomedial prefrontal regions.
  source: Supplementary Table 1, VSTIM clusters; Results, EEG-informed fMRI reveals source of EA,
    paragraph 4
  inferred: The regions and peaks are listed only in Supplementary Table 1; the Results say in general
    terms that these regressors exposed areas associated with stimulus processing.
  depends_on:
  - suppfig1e-best-electrode-correlation
  criterion: >-
    The VSTIM regressor of the GLM at the MAP THRESHOLD (opening comment; readings G1, G2, V1, V2).
    The peaks are, negative, (60, -36, 36), (-60, -38, 36), (58, 18, 6), (10, -82, 44), (0, -58, 66),
    (-38, -80, 34), (48, 48, 18), (-46, 36, -4), (-38, -14, -6), (3, -36, 40), (2, 38, 38), (44, -16,
    -10), and positive, (-28, -78, -8), (26, -78, -10), (-6, -4, 54), (-40, -22, 56). A peak is
    matched when a surviving cluster of the same sign has a voxel within 8 mm (PEAK MATCH). The paper
    has no rule for a whole table, so the protocol's 10% is applied to the count. Reproduced when at
    least 15 of the 16 are matched under one reading; partially reproduced when at least 8 are.
- id: suppfig4b-accumulation-reward-task
  statement: In a separate probabilistic reward-based task with the same participants, the same best
    electrodes show a comparable build-up of EEG activity before the response.
  source: Results, pMFC functional coupling and task-general EA, paragraph 2; Supplementary Figure 4b
  quote: Using this new dataset we found a comparable build-up of activity in the EEG
  depends_on:
  - suppfig1e-best-electrode-correlation
  criterion: >-
    Supplementary Figure 4b legend. Reward-based task (2 blocks of 170 trials, same 21 participants),
    response-locked average over all trials at each participant's best electrode from the value-based
    task. The paper names no test. The measure is the linear slope of the average trace from 600 to
    100 ms before the response, the interval shaded in the figure. Reproduced when the slope of the
    average over participants is positive and differs from zero by a two-sided t-test over
    participants at 0.05. The test is not the paper's, so an outcome rests on an assumption.
- id: suppfig4c-pmfc-reward-task
  statement: In the reward-based task the EEG-derived accumulation regressor also predicts activity in
    the pMFC, in a cluster that overlaps the one of the value-based task.
  source: Results, pMFC functional coupling and task-general EA, paragraph 2; Supplementary Figure 4c
  quote: we found a comparable build-up of activity in the EEG ( Supplementary Fig. 4b ) that was also
    predictive of fMRI responses in the pMFC
  depends_on:
  - fig3c-pmfc-tracks-eeg-accumulation
  - suppfig4b-accumulation-reward-task
  criterion: >-
    Supplementary Figure 4c legend, "the same EEG-informed fMRI analysis as in the VB task" on the
    reward-based task, at the MAP THRESHOLD (opening comment). Open: the non-decision time that sets
    the decision window, since no model fit is reported for this task (the participant's value from
    the value-based task is the only one the paper gives). Open: what stands for VD, which this task
    does not define. Readings: (a) no VD regressor; (b) the difference in learned value between the
    two symbols, from a learning model the paper does not specify. Reproduced when, under one
    reading, a positive cluster of the EEG regressor survives and overlaps the pMFC cluster of
    fig3c-pmfc-tracks-eeg-accumulation.
EOF
python tools/claims_check.py claims/pisauro-2017.yaml paper/10.1038-ncomms15808.txt
grep -n -i 'rather\|—' claims/pisauro-2017.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/pisauro-2017.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')],[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The checker finds no problems. Two small tightenings: one vague rule and one missing dependency.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/pisauro-2017.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("Partially reproduced when the test holds under most combinations but t\n    is outside tolerance.","Partially reproduced when the test holds under a combination but t is\n    outside tolerance under all.")
r("  depends_on:\n  - suppfig1e-best-electrode-correlation\n  criterion: >-\n    The VD regressor of the GLM at the MAP THRESHOLD (opening comment). Supp","  depends_on:\n  - suppfig1e-best-electrode-correlation\n  - fig3d-ppi-vmpfc-striatum\n  criterion: >-\n    The VD regressor of the GLM at the MAP THRESHOLD (opening comment). Supp")
open(p,'w').write(s)
E
python tools/claims_check.py claims/pisauro-2017.yaml paper/10.1038-ncomms15808.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/pisauro-2017.yaml` with 34 claims. The quote and schema checker reports 0 problems. Nothing was committed.

**Text read**
- I read the version of record (PMC5472767): main text, Methods and legends.
- I read the full Supplementary Information PDF: Figures 1 to 5, Tables 1 and 2, and the Supplementary Methods.
- I used the Peer Review File only where the file cites it for a method detail.
- The paper links no code (available on request), so none was read.
- While looking up the archive title, a search of `targets/openneuro.json` also showed me the dataset's modality tag (`mri`) and subject count (22). I did not use either in any claim.

**Counts**

| Item | Claims |
|---|---|
| Quote | 28 |
| `inferred` note (supplement tables or legend only) | 6 |
| Statistics | 11 (13 p-values) |
| Expected values | 18 |
| Criterion | 34 |

**Details the paper leaves open, with the readings named**
- **Behavioural regressions:** run on single trials or on the four level means.
- **Mean reaction time (RT):** mean of participant means, or all trials pooled.
- **Model fit:** simulated trials slower than 1.25 s are kept or dropped.
- **Model accumulation profile:**
  - Error trials are sign-flipped, or only correct trials are averaged.
  - The decision is placed 100 ms before the response, or at the response.
- **BIC:** the number of observations is the trials or the eight fitted terms. The step of the threshold parameter is also not given.
- **Common boundary:** level at the response, or in a 50 ms window 100 ms before it.
- **Slope against RT:** averaged within participants or pooled, with log or raw RT.
- **fMRI model:** VD (value difference) and RT regressors demeaned or not, and the 76-voxel threshold in 2 mm or 3 mm voxels.
- **Coefficient comparisons:** regressors as built or scaled to equal height. The boundary regressor is placed at stimulus, response or decision window.
- **Short and long RT predictors:** in one model or two.
- **PPI (connectivity) analysis:** with or without the main regressors, and with or without deconvolution.
- **vmPFC modulated by VD:** a cluster in the VD map, or the mean coefficient in the PPI cluster.
- **Reward-based task:** no VD regressor, or a learned-value difference.

**Rules that are mine, not the paper's**
- Peaks match within 8 mm (the smoothing width), and whole-table claims need about 90% of peaks matched.
- Where the paper names no test, I supplied one or judged on direction. This covers Figure 2a and 2b, passive viewing, the perceptual task and the reward-task build-up. The criteria say so.
- The weak slope-RT claim uses a conventional bound of 0.3 for partial reproduction.

**Missing from the supplied files**
- The text drops the equations and main figures. I read equation 2 and Figures 1 to 3 from the open-access images. Equation 1 is in the supplement. The r = 0.53 in Figure 2c is printed only in the figure.
- The paper gives no coordinates for the PPI clusters, no head-movement threshold and no identity for the three excluded subjects.

**Inconsistencies in the paper, noted in the file**
- Supplementary Table 1 lists a pMFC cluster for stimulus onset, although the text says there was none in the other regressors.
- The same table has no vmPFC cluster for VD, although the text says there was modulation.
- The table lists three EEG clusters, but the text discusses one.

## End of run

25 turns, 5 minutes, $2.55 at API prices, result: success.
