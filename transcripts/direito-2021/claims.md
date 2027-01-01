# direito-2021 · claims · run 53129343427

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; cat docs/protocol.md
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

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; wc docs/protocol.md; grep -n '^#' docs/protocol.md
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; cat schemas/claims.schema.json
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 489 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnhum.2020.578119.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers/datasets | grep -i direito; cat papers/datasets/direito-2021.yaml; grep -rl "ds004142" --include=*.yaml --include=*.md . | head; head -40 claims/abadchi-2020.yaml
```

```
direito-2021.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3389/fnhum.2020.578119
title: Directly Exploring the Neural Correlates of Feedback-Related Reward Saliency and Valence During
  Real-Time fMRI-Based Neurofeedback
datasets:
- archive: openneuro
  id: ds004142
  relation: primary
./papers/manifest.yaml
./papers/match/openneuro-ds004142.yaml
./papers/datasets/direito-2021.yaml
./transcripts/match/openneuro-ds004142/paper-match-report.md
./transcripts/match/openneuro-ds004142/paper-match.md
# Claims for Karimi Abadchi et al. (2020), "Spatiotemporal patterns of neocortical activity
# around hippocampal sharp-wave ripples", eLife, doi:10.7554/eLife.51972.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds004142.yaml; cat transcripts/match/openneuro-ds004142/paper-match-report.md; mkdir -p $TMPDIR/fig; cd $TMPDIR/fig; for i in 1 2 3 4 5 6 7 8 9; do curl -sL -m 60 -o f$i.jpg -w "%{http_code} %{content_type} %{size_download}\n" "https://www.frontiersin.org/files/Articles/578119/fnhum-14-578119-HTML/image_m/fnhum-14-578119-g00$i.jpg"; done; curl -sL -m 60 -o art.html -w "%{http_code} %{size_download}\n" https://www.frontiersin.org/articles/10.3389/fnhum.2020.578119/full
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/fig; pwd; grep -oiE '[^<>]{0,80}(supplementary|github|openneuro|zenodo)[^<>]{0,80}' art.html | sort -u | head -20; file *.jpg
```

```
/tmp/claude-1001/fig
\"function\"==typeof console.debug&&(console.debug(\"New Relic Warning: https://github.com/newrelic/newrelic-browser-agent/blob/main/docs/warning-codes.md#\".concat(e
f1.jpg: JPEG image data, Exif standard: [TIFF image data, big-endian, direntries=12, width=4624, height=3749, bps=0, PhotometricInterpretation=RGB, orientation=upper-left], baseline, precision 8, 1084x880, components 3
f2.jpg: JPEG image data, Exif standard: [TIFF image data, big-endian, direntries=12, width=3437, height=1045, bps=0, PhotometricInterpretation=RGB, orientation=upper-left], baseline, precision 8, 1084x320, components 3
f3.jpg: JPEG image data, Exif standard: [TIFF image data, big-endian, direntries=12, width=3420, height=2324, bps=0, PhotometricInterpretation=RGB, orientation=upper-left], baseline, precision 8, 1084x678, components 3
f4.jpg: JPEG image data, Exif standard: [TIFF image data, little-endian, direntries=15, width=1802, height=1144, bps=194, compression=LZW, PhotometricInterpretation=RGB, description=MATLAB Handle Graphics, orientation=upper-left], baseline, precision 8, 1084x756, components 3
f5.jpg: JPEG image data, Exif standard: [TIFF image data, little-endian, direntries=15, width=1875, height=1250, bps=194, compression=LZW, PhotometricInterpretation=RGB, description=MATLAB Handle Graphics, orientation=upper-left], baseline, precision 8, 1084x771, components 3
f6.jpg: JPEG image data, Exif standard: [TIFF image data, big-endian, direntries=14, width=5199, height=1545, bps=0, compression=LZW, PhotometricInterpretation=RGB, orientation=upper-left], baseline, precision 8, 1084x296, components 3
f7.jpg: JPEG image data, Exif standard: [TIFF image data, little-endian, direntries=15, width=3750, height=5000, bps=194, compression=LZW, PhotometricInterpretation=RGB, description=MATLAB Handle Graphics, orientation=upper-left], baseline, precision 8, 962x1339, components 3
f8.jpg: JPEG image data, Exif standard: [TIFF image data, little-endian, direntries=15, 
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f2.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f4.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f5.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f6.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f7.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f8.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f9.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig/f3.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/direito-2021.yaml <<'EOF'
# Claims for Direito et al. (2021), "Directly Exploring the Neural Correlates of Feedback-Related
# Reward Saliency and Valence During Real-Time fMRI-Based Neurofeedback", Frontiers in Human
# Neuroscience, doi:10.3389/fnhum.2020.578119.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text served by PubMed Central (PMC7893090, JATS), with its Methods, legends
# and Table 1. The text cites no supplement, and a search of the publisher's page found none. No PDF
# was supplied, so the images of Figures 1 to 9 were viewed on the publisher's site, for what only
# they show. Values called "read from the figure" are approximate and are not expected values.
#
# Code: the paper links none. It names Turbo-BrainVoyager 3.2, BrainVoyager 21.2, Psychtoolbox-3 and
# "custom MATLAB scripts" that it does not share. Nothing below is settled by code.
#
# Dataset: not opened. Seen before writing: the registry's match record and report, which say that
# ds004142 has ten subjects with one session, a T1w image, one run named loc and four named nf each.
#
# Data the paper used
# - 10 healthy volunteers (5 male, 19 to 35 years, mean 26, SD 5.25; one left-handed), one session.
# - 3T Siemens Prisma, 20-channel coil. EPI, TR 2 s, TE 30 ms, flip angle 90, 33 slices,
#   4 x 4 x 3 mm voxels. T1 MPRAGE, TR 2530 ms, TE 3.42 ms, 176 slices.
# - Run order: hMT+/V5 localizer, training, neurofeedback 1 (NF1), neurofeedback 2 (NF2), transfer.
#   Only NF1 and NF2 gave feedback.
# - Localizer: 25 blocks of 16 s (400 s). Seen motion in two (2OMS) or four (4OMS) directions and
#   imagined motion in four (4OMI), four blocks each in random order, alternating with 13 blocks of
#   a static dot (SS, baseline).
# - Imagery runs: 275 volumes, 25 blocks of 22 s (550 s). Imagery of motion in two (2OMI) or four
#   (4OMI) directions, six blocks each in random order, flanked by 13 blocks of static imagery (SI).
# - Feedback in NF1 and NF2: one vocalization (positive, neutral or negative) at 10 s and at 18 s
#   after each block onset, chosen from the percent signal change (PSC) of the target region.
#
# Shared methods, cited by the criteria as M1 to M6. "Open" marks what neither text nor figures fix.
# M1 Preprocessing (Methods, Data Processing). Slice timing correction, 3D motion correction, linear
#    trend removal and GLM-Fourier high-pass filter with 2 cycles, coregistration to the T1,
#    Talairach space, 8 mm FWHM smoothing. Open: whether target-region analyses used the smoothed
#    data. Readings: (a) smoothed, as the pipeline is described for all functional data;
#    (b) unsmoothed, as the region was drawn in native space online.
# M2 Target region (Methods, Neurofeedback Target Delineation). Localizer contrast 2OMS + 4OMS > SS,
#    balanced; map at t > 5; a 3D box placed by hand over the strongest cluster around the middle
#    temporal visual area on each side. The regions the authors drew are used if they are available.
#    If not, the box must be rebuilt, and its size and position are open. Readings of the region:
#    (a) the voxels with t > 5 inside the box; (b) every voxel in the box. For (b) the box is set so
#    that the two sides together hold about 3,030 mm3, the paper's mean volume. Centering the box on
#    the peak t near the region is a choice made here, as the paper's placement was manual.
# M3 Run GLM (Methods, Statistical Analysis). One GLM per run with condition predictors, a constant,
#    six realignment parameters and spike predictors. Open: the hemodynamic response function (the
#    software's standard two-gamma function is used); the rule that defines a spike (readings: none
#    added; a stated framewise-displacement rule); correction for serial correlation (readings:
#    (a) none; (b) an autoregressive model).
# M4 Modulation t (Results, Neurofeedback Target Modulation; Figure 4). The t of 4OMI + 2OMI > SI,
#    balanced, from M3 on the mean time course of the M2 region. The Methods print this contrast as
#    "2OMS + 4OMS > baseline" and the Figure 6 legend as "4OMI + 2OMI < SI"; imagery runs have no
#    OMS blocks and every other passage has ">", so both are read as misprints.
# M5 Block responses (Methods, Statistical Analysis). PSC of the region's mean time course against
#    the mean signal of the run's SI condition; from 2 s before to 24 s after block onset; averaged
#    over participants for 2OMI and 4OMI. Figures 5 and 7 are drawn from -2 to 12 and to 17 volumes.
#    Open: how blocks are averaged. Readings: (a) per participant, then over participants; (b) all
#    blocks pooled. The paper reports no test on these curves, so they are judged by direction.
# M6 Feedback events (Methods, Imagery Runs and Feedback Presentation). In 2OMI and 4OMI blocks the
#    cue is positive when PSC > tau, negative when PSC < 0, neutral between. Cues logged at the scan
#    are used if they are available. If not, valence is recomputed from the region's PSC at 10 s and
#    18 s and tau. Open then: the baseline of the online PSC. Readings: (a) the last SI block, as
#    the Introduction describes the group's earlier study (Sousa et al., 2016); (b) all SI volumes
#    of the run acquired so far.
#
# Open details and outcomes: where a method detail is open, every reading named is run and the
# outcome is the one they all give (protocol, step 3). Where the reading concerns what a reported
# number counts, a match under any reading is enough; the criterion says when this applies.
# Cut-offs marked "set here" are the registry's and not the paper's.
schema_version: 2
paper: doi:10.3389/fnhum.2020.578119
claims:
- id: fig2-target-identified
  statement: >-
    The localizer contrast of seen motion against a static dot identified the target region,
    hMT+/V5, on both sides in all ten participants.
  source: Discussion, paragraph 4; Results, Functional Localizer, paragraph 1; Figure 2
  quote: >-
    The localizer run allowed us to successfully identify bilateral hMT+/V5, our target region, in
    all participants
  criterion: >-
    Per participant, the map of 2OMS + 4OMS > SS at t > 5 (M1, M2, M3). Reproduced when all ten
    participants have suprathreshold voxels around the middle temporal visual area in both
    hemispheres. Partially reproduced when more than half do (set here). The paper gives no
    coordinates or outline for the area, only "bilateral occipito-temporo-parietal" and Figure 2, so
    its location is open. Readings are (a) an atlas outline of hMT+/V5; (b) the lateral
    occipito-temporal patch covered in Figure 2.
- id: text-target-volume
  statement: >-
    The neurofeedback target mask had a mean volume of 3,030 mm3 (spread 416), from 2,474 to 4,040
    mm3.
  source: Results, Functional Localizer, paragraph 2
  quote: >-
    The average volume of the neurofeedback mask was 3,030 ± 416 mm 3 (maximum of 4,040 and minimum
    of 2,474 mm 3 )
  expected:
  - quantity: mean volume of the target mask over participants
    value: 3030
    tolerance: 416
    unit: mm3
  - quantity: largest mask volume
    value: 4040
    tolerance: 404
    unit: mm3
  - quantity: smallest mask volume
    value: 2474
    tolerance: 247.4
    unit: mm3
  criterion: >-
    The tolerance of the mean is the paper's own spread, which it does not name as SD or SEM. The
    volume is taken over both hemispheres together, as the paper speaks of one mask per participant;
    the volume per hemisphere is the other reading the text allows, and a match under either is
    enough. The masks were drawn by hand, so the claim tests the authors' own masks. A mask rebuilt
    under M2 reading (b) has its size set from this number and cannot test it; one rebuilt under
    reading (a) depends on the box chosen.
- id: text-threshold-tau
  statement: >-
    The individual feedback threshold, half of the maximum percent signal change of the target
    region during motion imagery in the localizer, was 0.52 on average (spread 0.16) and ranged from
    0.34 to 0.74%.
  source: >-
    Results, Functional Localizer, paragraph 3; the range in Results, Relation Between Threshold and
    Neurofeedback Success, and Figure 6
  quote: Mean threshold τ across subjects was 0.52 ± 0.16 ... The threshold (y-axis) ranged from 0.34 to 0.74%
  expected:
  - quantity: mean threshold over participants
    value: 0.52
    tolerance: 0.16
    unit: percent signal change
  - quantity: lowest threshold
    value: 0.34
    tolerance: 0.034
    unit: percent signal change
  - quantity: highest threshold
    value: 0.74
    tolerance: 0.074
    unit: percent signal change
  criterion: >-
    The tolerance of the mean is the paper's own spread. Per participant, the PSC time course of the
    target region (M2) in the localizer, smoothed with a 3-point window, and tau as 50% of its
    maximum during 4OMI (Methods, Definition of the Feedback Presentation Threshold). Open are the
    baseline of the PSC, with readings (a) the mean of all SS volumes and (b) the last SS block; the
    volumes that count as 4OMI, with readings (a) the 16 s blocks as timed and (b) the blocks
    shifted for the hemodynamic delay; and the preprocessing, with readings (a) the online steps,
    motion correction only, as tau was set during the session, and (b) M1. A 3-point moving average
    is used for the window. Thresholds stored by the authors are used first if they are available.
  depends_on:
  - fig2-target-identified
- id: table1-condition-clusters
  statement: >-
    Across the two neurofeedback runs, brain activity differed between static, two-direction and
    four-direction imagery in 15 clusters, among them bilateral middle frontal gyrus, lentiform
    nucleus and superior temporal gyrus, right precuneus and posterior cingulate, left precentral
    gyrus, and left caudate and nucleus accumbens.
  source: Results, Neural Correlates of the Neurofeedback Training, paragraph 1; Table 1; Figure 3
  quote: >-
    Clusters associated with the proposed neurofeedback task were found bilaterally in the middle
    frontal gyrus, lentiform nucleus, superior temporal gyrus, right precuneus, right posterior
    cingulate cortex, left precentral gyrus, and left caudate and nucleus accumbens
  statistics:
  - test: single-factor within-subject ANOVA with 3 levels (SI, 2OMI, 4OMI), voxelwise F-map
    p: 0.05
    p_relation: "<"
    corrected: FDR
    n: 10 participants, both neurofeedback runs
  criterion: >-
    Whole-brain single-factor within-subject ANOVA with the levels SI, 2OMI and 4OMI on first-level
    estimates from NF1 and NF2 (M1, M3), thresholded at q(FDR) = 0.05, clusters of at least 10 voxels
    (Methods, Statistical Analysis). Figure 3 prints F(2,18), which fits one value per participant
    and condition, so the two runs are combined within participant. The voxel size of the
    10-voxel rule is open. Table 1 lists a cluster of 325 mm3, below ten acquired voxels (480 mm3),
    so the map was resampled; readings are 3 mm voxels (270 mm3) and 1 mm voxels (10 mm3). How a
    cluster is matched to Table 1 is not the paper's to say, and two rules are set here, (a) a
    surviving cluster with a voxel within 8 mm, the smoothing kernel, of the Table 1 coordinate;
    (b) a surviving cluster that overlaps the named region in an atlas. Reproduced when at least 12
    of the 15 clusters are found, partially reproduced for 8 to 11, not reproduced below 8 (set
    here). The column Table 1 calls "z-score" (8.6 to 19.1) fits the F scale of Figure 3 (7.80 to
    16.00) and is read as F; peak values are reported and not judged.
- id: fig3-reward-salience-clusters
  statement: >-
    The regions whose activity differed between the imagery conditions include parts of the reward
    and salience networks, namely the left nucleus accumbens (ventral striatum), the putamen on both
    sides and the anterior insula on both sides.
  source: >-
    Discussion, Neural Correlates of Neurofeedback, paragraph 1; Figure 3B and 3C; Table 1
  quote: >-
    The ANOVA 3-level within-subject analysis highlighted a set of clusters associated with the
    performance of the neurofeedback task including bilateral middle frontal gyrus, lentiform
    nucleus, superior temporal gyrus, insula, precuneus, right posterior cingulate cortex, left
    precentral gyrus, and left nucleus accumbens
  statistics:
  - test: single-factor within-subject ANOVA with 3 levels (SI, 2OMI, 4OMI), voxelwise F-map
    p: 0.05
    p_relation: "<"
    corrected: FDR
    n: 10 participants, both neurofeedback runs
  criterion: >-
    The map and matching rules of table1-condition-clusters, for five Table 1 clusters, which are
    left striatum (caudate, nucleus accumbens; -3, 14, -2), left putamen (-21, -4, 13), right
    thalamus/putamen (15, -7, 4), left inferior frontal/anterior insula (-48, 5, 19) and right
    precentral/inferior frontal/anterior insula (24, -13, 49). Reproduced when all five are found,
    partially reproduced when at least one striatal and one insular cluster are (set here). The
    right insular cluster has its coordinate in precentral cortex, so for it the cluster must also
    reach the inferior frontal gyrus or the anterior insula.
  depends_on:
  - table1-condition-clusters
- id: text-target-no-condition-difference
  statement: >-
    Mean activity of the target region during the neurofeedback runs did not differ significantly
    between the two- and four-direction imagery conditions (F(2, 18) = 0.527, p = 0.599).
  source: Results, Neurofeedback Target Modulation, paragraph 1
  quote: >-
    A repeated measure ANOVA determined that neurofeedback target ROI mean activity did not differ
    significantly between up-regulation conditions (2 or 4 fold motion) conditions [ F (2, 18) =
    0.527, p -value = 0.599]
  statistics:
  - test: repeated measures ANOVA
    statistic: F(2, 18) = 0.527
    p: 0.599
    n: 10 participants
  criterion: >-
    A claim of absence, judged on the paper's test, a repeated measures ANOVA over 10 participants at
    p = 0.05, the level the paper sets for the target region. The sentence names two conditions, but
    2 and 18 degrees of freedom need three levels in 10 participants, so the test is taken to have
    the levels SI, 2OMI and 4OMI, as in the paper's whole-brain ANOVA. Reproduced when it has p of
    0.05 or more, not reproduced when p is below 0.05. The comparison of 2OMI and 4OMI alone, with 1
    and 9 degrees of freedom, is shown as a variant. "Mean activity" is open, with readings (a) the
    condition estimates of the region's GLM (M3) and (b) the mean PSC over the volumes of the
    condition's blocks (M5), averaged over NF1 and NF2. The sizes of the differences are reported.
  depends_on:
  - fig2-target-identified
- id: fig4-success-declines
  statement: >-
    Modulation of the target region tended to weaken slightly over the session at group level, from
    the training run through the two neurofeedback runs to the transfer run.
  source: Results, Neurofeedback Target Modulation, paragraph 2; Figure 4
  quote: >-
    The t -tests for the contrast 4OMI + 2OMI > SI suggest a trend for a slight decrease of success
    (at group-level) throughout the experiment
  criterion: >-
    Per participant and run, the modulation t (M4), averaged over the 10 participants for each of
    the four imagery runs, as in Figure 4. The paper calls this a trend and tests nothing, so the
    means are judged by order. Reproduced when the group mean falls from each run to the next, as
    the white lines of Figure 4 do (about 1.6, 1.1, 0.5 and 0.3, read from the figure). Partially
    reproduced when only the transfer mean is below the training mean (set here). The slope over
    runs and its p-value are reported.
  depends_on:
  - fig2-target-identified
- id: text-four-of-ten-modulate
  statement: >-
    Four of the 10 participants (40%) significantly raised activity of the target region during
    motion imagery against static imagery in the neurofeedback runs.
  source: Results, Neurofeedback Target Modulation, paragraph 3; Abstract, Results
  quote: >-
    An individual analysis demonstrated that 4 participants successfully modulated the target ROI
    during the neurofeedback runs (we used a t -test 4OMI + 2OMI > SI to determine modulation
    success, p -value < 0.05)
  expected:
  - quantity: participants with significant modulation, of 10
    value: 4
    tolerance: 0.4
    unit: participants
  criterion: >-
    Per participant, the modulation t (M4) at p < 0.05. The paper does not say how the two runs
    combine into one verdict. Readings of the count are (a) NF1 and NF2 in one GLM; (b) significant
    in both runs; (c) significant in at least one run; (d) NF1 alone; (e) NF2 alone. A count of
    exactly 4 under any of them matches. Also open is the side of the test, with readings one-sided,
    as the contrast is written with ">", and two-sided, as is usual for this software. This and the
    serial correlation correction (M3) are method choices, each run. For orientation, Figure 4 shows
    t values near 6.0, 3.3, 3.3, 3.2 and 2.0 in NF1 and near 6.5, 4.0 and 2.8 in NF2 as the ones
    close to or above the threshold (read from the figure).
  depends_on:
  - fig2-target-identified
- id: fig5-response-shape
  statement: >-
    In the four participants who modulated the target region, its response to both motion imagery
    conditions rises, peaks and then falls slightly to a plateau.
  source: Results, Neurofeedback Target Modulation, paragraph 4; Figure 5
  quote: >-
    In this subset of 4 participants, the response pattern for the motion imagery conditions, i.e.,
    4OMI and 2OMI, presents an increase, reaches a peak and then a slight decrease to a plateau
  criterion: >-
    Block responses (M5) of the target region in NF1 and NF2, averaged over the participants who
    succeed under text-four-of-ten-modulate. Reproduced when, for 2OMI and for 4OMI, the highest
    value from block onset to 22 s falls after onset and before the last volume of the block, and
    the mean of the block's last four volumes lies below that peak and above the value at onset.
    Partially reproduced when this holds for one condition. The paper does not define the plateau;
    the last four volumes are set here from Figure 5, where the curves are flat from about volume 8
    to 11.
  depends_on:
  - text-four-of-ten-modulate
- id: fig5-peak-4omi-higher
  statement: >-
    In the four participants who modulated the target region, the peak response is higher for
    four-direction than for two-direction motion imagery.
  source: Results, Neurofeedback Target Modulation, paragraph 4; Figure 5
  quote: >-
    The peak for the 4OMI condition is higher than the one present for the condition 2OMI, as found
    in Sousa et al. ( 2016 )
  criterion: >-
    The curves of fig5-response-shape. Reproduced when the highest value of the averaged curve from
    block onset to 22 s is greater for 4OMI than for 2OMI. The paper reports no test, so none is
    required; the peaks (about 0.27 and 0.18%, read from Figure 5) and the number of participants
    who show the same order are reported.
  depends_on:
  - text-four-of-ten-modulate
- id: fig6-threshold-unrelated-to-success
  statement: >-
    The individual feedback threshold was not related to modulation of the target region (Pearson
    correlation 0.032 in the first and 0.229 in the second neurofeedback run, not significant).
  source: Results, Relation Between Threshold and Neurofeedback Success; Figure 6A and 6B
  quote: >-
    The Pearson correlation between neurofeedback modulation ability (as measured by the contrast of
    interest) and the individual threshold selected was 0.032 and 0.229 (non-significant, n.s.),
    first and second neurofeedback run, respectively
  criterion: >-
    A claim of absence, judged on the paper's test, the Pearson correlation over 10 participants
    between tau (text-threshold-tau) and the modulation t (M4), for NF1 and NF2 separately.
    Reproduced when neither correlation is significant, not reproduced when either is. The paper
    prints "n.s." with no p-value or level; 0.05, two-sided, is used, as 0.05 is its level
    elsewhere. The coefficients are reported beside 0.032 and 0.229 and are not expected values,
    because the finding is the absence of a relation and 10% of a coefficient near zero is no
    meaningful tolerance.
  depends_on:
  - text-threshold-tau
- id: fig7ab-putamen-active
  statement: >-
    Across all participants, the left and right putamen increase their activity during both motion
    imagery conditions in the neurofeedback runs.
  source: Results, Block-Related Responses, paragraph 1; Figure 7A and 7B
  quote: >-
    Left and right striatum ( Figures 7A,B ) (putamen) show an increase of activity during the motion
    imagery conditions
  criterion: >-
    Block responses (M5) over all 10 participants, NF1 and NF2, in the left and right putamen
    clusters. The regions are the clusters of the ANOVA (legend of Figure 7), with readings (a) the
    clusters found in table1-condition-clusters and (b) the voxels within 8 mm, the smoothing
    kernel, of the Table 1 coordinates. The paper does not say how an increase is measured. Readings
    are (a) the highest value of the curve from block onset to 22 s and (b) the mean over that
    period, each against zero, the SI mean. Reproduced when the value is above zero for 2OMI and
    4OMI in both putamina, partially reproduced when it is in one putamen only.
  depends_on:
  - table1-condition-clusters
- id: fig7ab-putamen-4omi-greater
  statement: >-
    In the left and right putamen the response is greater for four-direction than for two-direction
    motion imagery.
  source: Results, Block-Related Responses, paragraph 1; Figure 7A and 7B
  quote: >-
    Additionally, we note that the response is greater for the 4OMI condition compared to 2OMI
  criterion: >-
    The curves, regions and two measures of fig7ab-putamen-active. Reproduced when the value is
    greater for 4OMI than for 2OMI in both putamina, partially reproduced when it is in one. The
    paper reports no test; the difference per participant and a paired t-test are reported as
    information.
  depends_on:
  - table1-condition-clusters
- id: fig7cd-insula-4omi-greater
  statement: >-
    The pattern of the putamen, activity during motion imagery that is greater for four than for two
    directions, is also seen in the left and right inferior frontal and anterior insula regions, but
    is less evident there.
  source: >-
    Results, Block-Related Responses, paragraph 1; Figure 7C and 7D; the right side also in
    Discussion, Role of Context, Reward Processing, and Feedback Valence, paragraph 1
  quote: >-
    This pattern is also noticeable but less evident in areas connected to left and right anterior
    insula
  criterion: >-
    As fig7ab-putamen-active, in the two inferior frontal/anterior insula clusters. The right one
    belongs to a cluster that also covers precentral cortex (Table 1), so readings of it are (a) the
    whole cluster and (b) its part in the inferior frontal gyrus and insula. Measures of the
    response are (a) the mean from block onset to 22 s and (b) the mean from the first peak to 22 s.
    The peak is shown as a variant only, because in Figures 7C and 7D themselves the 2OMI peak is the
    higher one. Reproduced when activity is above zero for both conditions and 4OMI exceeds 2OMI on
    both sides, and the 4OMI minus 2OMI difference averaged over sides is smaller than in the
    putamen. Partially reproduced when 4OMI exceeds 2OMI on one side only (the Discussion names the
    right side alone), or on both without being smaller than in the putamen.
  depends_on:
  - table1-condition-clusters
- id: fig7ef-dmn-deactivation
  statement: >-
    The right posterior cingulate and the left middle temporal gyrus are deactivated during the
    motion imagery conditions.
  source: Results, Block-Related Responses, paragraph 1; Figure 7E and 7F
  quote: >-
    The pCG and the left middle temporal gyrus present a deactivation during the motion imagery
    conditions
  criterion: >-
    As fig7ab-putamen-active, in the right posterior cingulate and left middle temporal clusters,
    with readings of the measure (a) the lowest value of the curve from block onset to 22 s and
    (b) the mean over that period. Reproduced when the value is below zero, the SI mean, for 2OMI
    and 4OMI in both regions, partially reproduced when it is in one region only.
  depends_on:
  - table1-condition-clusters
- id: fig8-positive-stronger
  statement: >-
    Striatum and anterior insula tend to respond more strongly to positive than to negative feedback
    vocalizations.
  source: >-
    Results, Interpreting the Valence of the Feedback, paragraph 2; Figure 8A to 8D
  quote: >-
    In general, the ventral and dorsal striatum, and anterior insula tend to present stronger
    activation patterns for positive feedback cues compared to negative feedback
  criterion: >-
    Event-related responses in NF1 and NF2 to positive and negative cues (M6), from 4 s before to 16 s
    after the cue, as PSC against the average of the entire run, averaged over all participants
    (Results, Interpreting the Valence of the Feedback, paragraph 1). Only cues in 2OMI and 4OMI
    blocks count, as the panels of Figure 8 are labelled "in motion conditions". Figure 8 shows four
    of the named regions, the left and right putamen and the left and right inferior
    frontal/anterior insula, and these are judged, with the region readings of fig7ab-putamen-active
    and fig7cd-insula-4omi-greater. The ventral striatum is not plotted and has its own claim. The
    paper does not say how strength is measured. Readings are (a) the highest value from cue to 16 s
    and (b) the mean over that period. Whether events are averaged per participant first or pooled is
    open, and both are run. Reproduced when positive exceeds negative in all four regions, partially
    reproduced when it does in two or three (set here). The number of events and of participants with
    each valence is reported.
  depends_on:
  - table1-condition-clusters
- id: fig9-valence-betas
  statement: >-
    In all six regions of interest (left and right putamen, left and right inferior frontal/anterior
    insula, left middle temporal gyrus, right posterior cingulate) the mean GLM beta is higher for
    positive than for negative feedback events, and Figure 9 marks each difference with an asterisk.
  source: >-
    Figure 9A to 9F; Results, Interpreting the Valence of the Feedback, paragraph 2
  inferred: >-
    Read from the bars and asterisks of Figure 9. The text says only that the figure summarizes mean
    beta values for each region, and neither text nor legend explains the asterisks. The Discussion
    states a differential effect for putamen and insula, without the other two regions.
  criterion: >-
    A GLM with feedback event regressors on the percent-transformed time course of each region, NF1
    and NF2, giving one positive and one negative beta per participant (Results, Interpreting the
    Valence of the Feedback, paragraph 2), with the regions of fig8-positive-stronger and
    fig7ef-dmn-deactivation. The test behind the asterisks is not given. Readings are (a) a paired
    t-test over participants and (b) a fixed-effects contrast of positive against negative over all
    runs, at 0.05, the paper's level elsewhere, two-sided. Open in the GLM are the events, with
    readings (a) cues in 2OMI and 4OMI blocks, as in Figure 8, and (b) all cues, where SI blocks use
    the thresholds tau and -tau (Methods, Imagery Runs and Feedback Presentation); and the other
    predictors, with readings (a) positive, neutral and negative events only and (b) these with the
    imagery conditions. The M3 nuisance predictors are in each. Events are modelled as brief events
    at cue onset, as the paper gives no duration. Reproduced when the positive beta is higher and
    the difference significant in all six regions, partially reproduced when it is higher in all
    six but significant in fewer, or higher and significant in at least three (set here). Bars read
    from the figure, positive then negative, are about 0.06 and -0.38 (left putamen), 0.37 and 0.03
    (right putamen), 0.93 and 0.47 (left insula), 0.69 and 0.18 (right insula), 0.87 and 0.41
    (middle temporal), 0.37 and 0.08 (posterior cingulate).
  depends_on:
  - table1-condition-clusters
- id: text-ventral-striatum-valence
  statement: >-
    The left ventral striatum, like the putamen and insula, responds differently to positive and
    negative feedback, with the stronger response to positive feedback.
  source: >-
    Discussion, Role of Context, Reward Processing, and Feedback Valence, paragraph 2; no figure
    shows this region
  quote: >-
    We found that reward and punishment (positive and negative feedback) differentially impacted BOLD
    response in bilateral putamen, insula, and left ventral striatum
  criterion: >-
    The direction comes from Results, Interpreting the Valence of the Feedback, paragraph 2, which
    names the ventral striatum among regions with stronger activation for positive cues. The region is
    the left striatum (caudate, nucleus accumbens) cluster of Table 1 (-3, 14, -2), with the region
    readings of fig7ab-putamen-active. The paper shows no curve, beta or test for it, so the two
    analyses it applies to the other regions are the readings, (a) the event-related response of
    fig8-positive-stronger, positive above negative, and (b) the betas of fig9-valence-betas,
    positive above negative and significant. Reproduced when both hold, partially reproduced when
    positive is above negative in both but the betas do not differ significantly, not reproduced
    otherwise.
  depends_on:
  - table1-condition-clusters
- id: text-worse-than-previous-study
  statement: >-
    Modulation of the target region was weaker here than in the group's previous study (Sousa et al.,
    2016), with lower t-values on average and fewer successful participants (40% against 85%, and 75%
    in Banca et al., 2015).
  source: Discussion, paragraph 5
  quote: >-
    The comparison between the t -values associated with the contrast of interest between the current
    and previous study (Sousa et al., 2016 ) shows that, on average, participants performed worse
    here than in our previous study
  data: with_inputs
  criterion: >-
    Needs the t-values of Sousa et al. (2016), which this paper neither prints nor says where to
    find. Reproduced when the mean modulation t (M4) over participants here is below the mean t of
    that study for its own contrast of motion imagery against baseline. Which runs enter is open,
    with readings (a) the neurofeedback runs of each study and (b) all imagery runs of each. The
    paper reports no test. The success rates alone (the count of text-four-of-ten-modulate against
    the 85% and 75% quoted here) are reported and do not settle the claim.
  depends_on:
  - text-four-of-ten-modulate
- id: text-debriefing-distracting
  statement: >-
    In debriefing, participants indicated that feedback by vocalizations may be distracting and that
    the feedback schedule may have contributed to the limited success.
  source: Discussion, paragraph 7
  quote: >-
    Debriefing from the participants of this study identified that vocalization-based feedback may be
    distracting, and that feedback schedule may have contributed to the limited success of the
    interface
  criterion: >-
    Needs the participants' debriefing reports. The paper calls them anecdotal (Conclusion) and gives
    no questions, counts or scoring, so the claim can be judged only by reading the reports.
    Reproduced when they include participants who call the vocalizations distracting and who fault
    the feedback schedule, partially reproduced when they include one of the two.
EOF
python tools/claims_check.py claims/direito-2021.yaml paper/10.3389-fnhum.2020.578119.txt
grep -nE '—|–|[Rr]ather' claims/direito-2021.yaml
python - <<'EOF'
import yaml
c=yaml.safe_load(open('claims/direito-2021.yaml'))['claims']
ids={x['id'] for x in c}
print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')],[d for x in c for d in x.get('depends_on',[]) if d not in ids])
EOF
awk '/^## Discussion/{p=1;next} /^## /{p=0} p&&NF{print ++n": "substr($0,1,90)}' paper/*.txt; git status --short; grep -n "quote_found\|plain scalar" -r tools/*.py | head -3
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/direito-2021.yaml` with 20 claims, and the quote checker reports 0 problems. Nothing was committed.

**Text read**
- I read the full text as served by PubMed Central (PMC7893090), including the Methods, legends and Table 1.
- The text cites no supplement, and a search of the publisher's page found none. The paper links no code.
- There was no PDF, so I viewed the nine figure images on the publisher's site.
- I did not open the dataset. I did see the registry's match report, which gives its run names and counts; the file's header says so.

**Counts**

| Claims | Quotes | Inferred | With statistics | With expected values | With criteria |
|---|---|---|---|---|---|
| 20 | 19 | 1 (Figure 9) | 3 | 3 | 20 |

**Details the paper leaves open, with the readings named**
- **Target region:** it was a box placed by hand. It is read as the voxels with t > 5 inside the box, or as the whole box. The authors' own masks come first if they are available.
- **Run analysis:** the readings cover smoothed or unsmoothed data, serial correlation correction or none, and how a motion spike is defined.
- **Feedback threshold:** the PSC (percent signal change) baseline, the imagery volumes used and the preprocessing each have two readings.
- **"4 of 10 modulated":** the paper does not say how the two runs combine. The readings are joint, both, either, run 1 alone or run 2 alone, each one-sided and two-sided.
- **Whole-brain clusters:** the voxel size behind the 10-voxel rule has two readings. Matching a cluster to Table 1 uses two rules I set.
- **Response curves:** the averaging method, the region definition and the measure of "increase" or "stronger" each have two readings.
- **Feedback events:** if the cues were not logged, valence has to be recomputed, with two readings of the online baseline.
- **Figure 9:** the test behind the asterisks is not stated. It is read as a paired t-test or a fixed-effects contrast, with two readings each for the events and the other predictors.

Cut-offs for full or partial reproduction that the paper does not give are marked "set here".

**Apparent errors in the paper, noted in the file**
- F(2, 18) is reported for a comparison of two conditions, but it needs three levels. The criterion uses static, two-direction and four-direction imagery.
- The modulation contrast is misprinted in the Methods and in the Figure 6 legend.
- The "z-score" column of Table 1 looks like F values.

**Missing from the paper**
- The t-values of Sousa et al. (2016), needed for the comparison with the earlier study (`with_inputs`).
- The participants' debriefing reports.
- Any figure or test for the left ventral striatum valence effect.
- Exact p-values for the threshold correlations, which are given only as "n.s.".

## End of run

20 turns, 3 minutes, $1.16 at API prices, result: success.
