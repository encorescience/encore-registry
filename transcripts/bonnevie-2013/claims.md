# bonnevie-2013 · claims · run 51874402017

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; head -30 paper/*.txt | cut -c1-1500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py; grep -rn "bonnevie" --include=* . -l | grep -v '^./.git/' | head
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
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
awk '/^#+ .*[Rr]eader/{p=1} p' docs/protocol.md | head -c 28000; grep -n '^#' docs/protocol.md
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
[... 450 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; grep -n -B3 -A12 bonnevie papers/keys.yaml; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.3311.txt",
 "limit": 900
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.3311.txt",
 "offset": 901,
 "limit": 800
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.3311.txt",
 "offset": 1701,
 "limit": 800
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls papers/datasets | grep -i bonn; cat papers/datasets/bonnevie-2013.yaml 2>/dev/null; ls datasets 2>/dev/null | grep -i bk3j; grep -rl bk3j9kd6d --include=*.yaml --include=*.md --include=*.json . 2>/dev/null | head
```

```
total 17260
drwxr-xr-x  2 runner runner    4096 Dec 26 01:16 .
drwxr-xr-x 20 runner runner    4096 Dec 26 01:17 ..
-rw-r--r--  1 runner runner 8325004 Dec 26 01:16 10.1038-nn.3311.pdf
-rw-r--r--  1 runner runner 9242607 Dec 26 01:16 10.1038-nn.3311.supp.pdf
-rw-r--r--  1 runner runner   93185 Dec 26 01:16 10.1038-nn.3311.txt
bonnevie-2013.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/nn.3311
datasets:
- archive: dryad
  id: bk3j9kd6d
  relation: primary
./targets/dryad.json
./papers/triage.yaml
./papers/datasets/bonnevie-2013.yaml
./papers/manifest.yaml
```

**Agent calls Bash**

```bash
grep -n -B5 -A25 bk3j9kd6d targets/dryad.json | cut -c1-3000; grep -n -A12 -B2 bk3j9kd6d papers/triage.yaml papers/manifest.yaml | cut -c1-1500; head -90 claims/bouchard-2013.yaml
```

```
4953-    }
4954-   ],
4955-   "catalystneuro": []
4956-  },
4957-  {
4958:   "id": "bk3j9kd6d",
4959-   "name": "During hippocampal inactivation, grid cells maintain synchrony, even when the grid pattern is lost",
4960:   "url": "https://datadryad.org/dataset/doi:10.5061/dryad.bk3j9kd6d",
4961:   "doi": "10.5061/dryad.bk3j9kd6d",
4962-   "published_version": "41436",
4963-   "version_number": 4,
4964-   "published": "2019-10-31",
4965-   "license": "https://spdx.org/licenses/CC0-1.0.html",
4966-   "asset_count": 2,
4967-   "size_gb": 3.6472,
4968-   "data_standards": [
4969-    "PDF",
4970-    "zip"
4971-   ],
4972-   "files": [
[... 135 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && python -c "
import fitz
d=fitz.open('$OLDPWD/paper/10.1038-nn.3311.pdf')
for i in (1,2,3,4,5,6): d[i].get_pixmap(dpi=130).save(f'p{i+1}.png')
" 2>&1 || (which pdftoppm && pdftoppm -r 130 -png "$OLDPWD/paper/10.1038-nn.3311.pdf" p); ls $TMPDIR; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-nn.3311.pdf",
 "pages": "5-7"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 90,260p claims/bouchard-2013.yaml
```

```
#   it gives one; reasons for any other are given in the claim. Counts of subjects are exact.
# - Outside data. The paper relies on none and deposited nothing elsewhere; every claim
#   uses the dataset alone (data: dataset, the default).
# - Readings. Where a claim lists readings of a reported number, it matches if it matches
#   under any of them. Where a claim lists readings of a method detail, its outcome is the one
#   all readings give, and it is methods_underspecified when they differ.
schema_version: 2
dataset:
  archive: dandi
  id: "000019"
paper: doi:10.1038/nature11911
claims:
- id: data-composition
  statement: Three subjects with high-density ECoG (two left, one right hemisphere) read aloud CV
    syllables made of 18 or 19 consonants followed by /a/, /i/ or /u/, each CV produced 15 to
    100 times, with the microphone recorded with the ECoG at 3052 Hz.
  source: Methods, Subjects and Experimental Task, and Data acquisition and Signal Processing;
    Supplementary Table 1
  quote: Three native English speaking human subjects underwent chronic implantation of a
    high-density, subdural electrocortigraphic (ECoG) array over the left hemisphere (two
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 4984,5030p targets/dryad.json | cut -c1-2500; which mutool gs convert pdftotext magick; mkdir -p $TMPDIR/v && pip install -q --target $TMPDIR/v pymupdf 2>&1 | tail -2; cd $TMPDIR && PYTHONPATH=$TMPDIR/v python -c "
import fitz
d=fitz.open('paper/10.1038-nn.3311.pdf')
print(len(d))
for i in (3,4,5,6,10): d[i].get_pixmap(dpi=110).save(f'p{i+1}.png')
p=d[10]; p.get_pixmap(dpi=220,clip=fitz.Rect(300,40,p.rect.width,400)).save('eq.png')
s=fitz.open('paper/10.1038-nn.3311.supp.pdf'); print(len(s))
"; ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/eq.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

**Agent**

The full text, Methods and supplement are all there, so I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/bonnevie-2013.yaml <<'EOF'
# Claims for Bonnevie, Dunn, Fyhn, Hafting, Derdikman, Kubie, Roudi, Moser & Moser (2013), "Grid
# cells require excitatory drive from the hippocampus", Nature Neuroscience 16, 309-317.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol pilot-20 as stated in docs/protocol.md.
#
# Text read. The version of record, all of it (main text, figure legends, Online Methods), and its
# supplement PDF (Supplementary Figures 1 to 8 with their legends), as extracted to text. Pages 4 to
# 7 and 11 of the PDF were opened to see Figures 3 to 8 and equations 1 and 2, which the text
# garbles. Supplementary Videos 1 and 2 (illustrations of the model) were not supplied; no claim
# rests on them.
#
# Code. The paper links no code. The archive's record of the dataset names the code of a later paper
# (Almog et al.); it is not this paper's code and was not read. Every method below is from the
# Methods (M), the Results (R), the legends or the supplement (S).
#
# Data the paper describes. Eight male Long-Evans rats (the supplement names 11468, 11488, 11553,
# 12048, 12099, 12100, 12138, 12160) foraging in a square box, 100 cm wide for six rats and 150 cm
# for 5 of the 11 experiments with two rats. Four tetrodes in the superficial medial entorhinal
# cortex (MEC layer II or III) or parasubiculum of every rat; in four rats also tetrodes in dorsal
# CA1, in the other four in the contralateral MEC. One experiment is 20 min of baseline (two 10-min
# blocks), bilateral infusion of muscimol in the dorsal hippocampus, up to 160 min of recording
# (10-min blocks with breaks, or three 30-min blocks), and two 10-min blocks 6 h or 24 h later. Two
# to ten experiments per rat. Variables are spike times of sorted units, the positions of two head
# LEDs at 50 Hz, and local EEG at 4,800 Hz. The dataset's title and the registry's note that it was
# collected for this paper were read; its files were not looked at.
#
# The paper's counts do not agree with each other. It reports 273 MEC-parasubiculum cells, but its
# classes (126 grid, 26 head-direction, 7 border, 14 other) add to 173, S Fig. 2 counts 113 + 64 =
# 177, and 222 cells were shuffled. Tests on all grid cells have 142 degrees of freedom (143 cells),
# which is the 119 nondirectional grid cells of the directional tests plus the 24 conjunctive ones.
#
# SHARED DEFINITIONS, named by letter in the criteria.
# A. Time. T0 is the end of the muscimol infusion (R, Loss of grid structure). Data are analysed in
#    10-min blocks (M, Spike sorting and rate maps); a 30-min recording is cut in three. A cell counts
#    in the blocks in which it was recorded, as cells were lost with time (M, same place).
#    Experiments are left out if rates were not reduced to 10% within 30 min (M, Data collection,
#    n = 3); the paper does not say whose rates. OPEN; readings (a) the hippocampal cells', where
#    recorded, (b) no further exclusion, the deposited experiments taken as those that passed.
# B. A value "between T30 and T160". OPEN; readings (a) the mean, per cell, of its values in the
#    10-min blocks that start at T30 or later and end by T160, (b) one value per cell from all its
#    data in T30-T160 taken together. (a) is best supported ("Data were analyzed separately for
#    blocks of 10 min"; S Fig. 7, "averaged across the entire post-infusion trial").
# C. The baseline value. Grid scores use the first 10-min block where the text says so. Elsewhere
#    OPEN; readings (a) the first block, (b) the mean of the two blocks, (c) one value from the whole
#    20 min. Cells are always classified on the whole 20 min (Fig. 2b and 4d legends).
# D. Rate map (M, Spike sorting and rate maps). One LED; epochs with speed 2.5 to 100 cm/s; path
#    smoothed with a 21-sample boxcar; 2.5 cm bins; spike and time maps smoothed separately with a
#    quasi-Gaussian 5 x 5 kernel, then divided. The kernel's weights are not printed, and are those
#    of ref. 28, which the Methods cite for it. Which LED is not said; the one tracked more
#    completely is a standard choice.
# E. Grid score (M, Analysis of grid cells). Cells with more than 100 spikes in the baseline.
#    Spatial autocorrelogram of the smoothed map; central peak radius at the first local minimum of
#    correlation against distance, or the first value below 0.2, whichever is first; samples with the
#    central peak removed and an outer radius growing by 2.5 cm from 10 cm beyond the peak's radius
#    to 10 cm less than the box width; for each, the smallest difference between any correlation at
#    rotations of 60 and 120 degrees and any at 30, 90 and 150; the score is the largest of these.
#    Grid spacing is the radius of the sample that gives the score. Whether the 100-spike rule also
#    holds for blocks after infusion is OPEN; readings (a) baseline only, as written, (b) every
#    block. Undefined scores (no spikes) are left out of means and reported.
# F. Grid cell (M, same place; S Fig. 5). Grid score of the baseline above the 95th percentile of
#    scores from shuffled data, 400 shifts per cell of the whole spike train by 20 s to the trial's
#    length less 20 s, wrapped, pooled over all shuffled cells. The paper prints that percentile as
#    0.184 and the 50th as -0.169 (R, Loss of grid structure). OPEN, which cells are pooled ("222
#    grid cells" in M, "222 shuffled cells" of the entire sample in S Fig. 5); all MEC-parasubiculum
#    cells with more than 100 baseline spikes is best supported. The threshold is recomputed; the
#    printed 0.184 is the second reading.
# G. Directional tuning (M, Analysis of head-direction cells). Head direction from the two LEDs;
#    rate in 3-degree bins, smoothed with a mean window of five bins on each side; the length of the
#    mean vector of this tuning function, and its direction as the preferred direction. Directional
#    (head-direction, HD) cells exceed the 95th percentile of the pooled shuffles, made as in F. The
#    value is not printed; the red line of Fig. 4b lies near 0.18. Conjunctive cells pass F and G;
#    nondirectional grid cells pass F only.
# H. Mean firing rate. Spikes over time in the block. OPEN, whether the speed limits of D apply;
#    readings (a) they do, as M states them for all data, (b) all of the block.
# I. Spatial coherence (M). Correlation between the rate of each bin and the mean rate of its eight
#    neighbours, over visited bins, in unsmoothed maps. No Fisher transform is mentioned; r is used.
#
# RULES. Tests are two-tailed Student's t-tests unless said otherwise (M, Statistics). The paper
# states no significance level; 0.05 is the standard choice, used only where it prints no threshold.
# Outcome rule. The paper gives no rule for judging a repeat, so this one is the file's. Reproduced
# when every expected value is within its tolerance and every test named gives the paper's result (p
# below its printed bound, or below 0.05 when p is printed exactly), in the paper's direction.
# Partially reproduced when the tests and directions hold but a value is out of tolerance. Not
# reproduced otherwise. Claims of absence follow their own criterion.
# Tolerances are the paper's s.e.m. or confidence interval where it gives one, otherwise 10%.
# Readings. Where a reported number can be read in several ways, it matches if it does under any of
# them. Where a method detail is open, every reading is run, and the outcome is the one they all
# give; if they differ, the best supported reading, where one is named, is adopted as an assumption.
# Outside data. The paper relies on none and deposited none elsewhere in its text; every claim is
# data: dataset, the default.
schema_version: 2
paper: doi:10.1038/nn.3311
claims:
- id: cell-sample
  statement: The MEC-parasubiculum sample was classified before inactivation into 126 grid cells, 26
    head-direction cells, 7 border cells and 14 others; the grid cells had a mean grid score of 0.90
    and a mean spacing of 64.2 cm, and 24 of them were also directional.
  source: Results, Entorhinal cell sample, paragraph 1; Supplementary Figure 5
  quote: We classified these cells as grid cells (n = 126), head-direction cells (n = 26), border cells
    (n = 7) or other (n = 14) on the basis of the cells' firing patterns before inactivation of the
    hippocampus ... The average rotational symmetry, or grid score8,27,28, of the cells that passed
    the criterion for grid cells was 0.90 ± 0.03 (mean ± s.e.m. of 20 min of baseline; grid spacing,
    64.2 ± 2.1 cm (mean ± s.e.m.)). Twenty-four of the grid cells and six of the border cells also
    passed the criterion for headdirection cells
  expected:
  - quantity: grid cells
    value: 126
    tolerance: 12.6
  - quantity: head-direction cells
    value: 26
    tolerance: 2.6
  - quantity: grid cells that are also directional
    value: 24
    tolerance: 2.4
  - quantity: mean grid score of grid cells, 20-min baseline
    value: 0.9
    tolerance: 0.03
  - quantity: mean grid spacing
    value: 64.2
    tolerance: 2.1
    unit: cm
  criterion: Cells classified on the 20-min baseline by opening comment D to G. The number of grid
    cells has two readings, 126 as printed, or the 143 that the later tests use (t142), with the same
    10% tolerance; it matches under either. OPEN, the 26 head-direction cells; readings (a) directional
    cells that are neither grid nor border cells, (b) directional cells that are not grid cells. The
    border and "other" counts are reported and not judged, as border classification has open parts of
    its own (claim suppfig8-border-cells). Outcome rule of the opening comment.
- id: fig1cd-ca1-silenced
  statement: Muscimol rapidly silenced dorsal CA1; within 20 min 79% of 82 recorded principal cells,
    all place cells, fired at less than 1% of their baseline rate.
  source: Results, Hippocampal inactivation, paragraph 1; Figure 1b-d
  quote: Within 20 min, the rates had dropped to less than 1% of the baseline rate in 79% of the recorded
    cells
  expected:
  - quantity: share of CA1 cells below 1% of baseline rate within 20 min
    value: 79
    tolerance: 7.9
    unit: "%"
  - quantity: CA1 cells recorded
    value: 82
    tolerance: 8.2
  criterion: CA1 principal cells recorded before and after infusion; the mean rate (opening comment H)
    of each block over its 20-min baseline rate, and the share of cells below 1%. OPEN, "within 20 min";
    readings (a) the block that ends at 20 min, (b) any block that starts before 20 min. OPEN, the
    zero of time; readings (i) the start of infusion (Fig. 1c legend), (ii) its end (R, Loss of grid
    structure). The number matches if it does under any reading. Outcome rule of the opening comment.
- id: fig1c-ca1-recovery
  statement: When the rats were retested 6 h or 24 h after infusion, CA1 firing rates had returned to
    baseline values.
  source: Results, Loss of grid structure, last sentence; Figure 1c
  quote: When we retested the rats 6 h or 24 h after infusion, the CA1 firing rates had returned to
    baseline values
  criterion: The paper names no test. Mean rate (opening comment H) of the CA1 cells of claim
    fig1cd-ca1-silenced in the 6 h or 24 h blocks against baseline, by the paper's default for
    two conditions, a paired two-tailed t-test (M, Statistics). A claim of absence; reproduced when
    p is 0.05 or more, not reproduced when below. The mean ratio to baseline and its s.e.m. are
    given either way.
  depends_on:
  - fig1cd-ca1-silenced
- id: suppfig4-behaviour
  statement: Inactivation changed behaviour only a little; mean running speed fell from 19.3 to 14.2
    cm/s, the time not moving rose from 22.4% to 32.1%, and coverage fell from 85.7% to 77.5% of bins.
  source: Supplementary Figure 4 legend; Results, Hippocampal inactivation, paragraph 1
  quote: Mean running speed decreased gradually from 19.3 cm/s before the infusion to 14.2 cm/s 30-160
    min after the infusion. The proportion of time when the rat did not move (instantaneous speed < 5
    cm/s) increased from 22.4 % to 32.1 % of the trial time ... The coverage was only weakly affected
    by the inactivation (decrease from 85.7% to 77.5 % of the bins)
  expected:
  - quantity: mean running speed, baseline
    value: 19.3
    tolerance: 1.93
    unit: cm/s
  - quantity: mean running speed, 30-160 min
    value: 14.2
    tolerance: 1.42
    unit: cm/s
  - quantity: time below 5 cm/s, baseline
    value: 22.4
    tolerance: 2.24
    unit: "%"
  - quantity: time below 5 cm/s after infusion
    value: 32.1
    tolerance: 3.21
    unit: "%"
  - quantity: bins visited, baseline
    value: 85.7
    tolerance: 8.57
    unit: "%"
  - quantity: bins visited after infusion
    value: 77.5
    tolerance: 7.75
    unit: "%"
  criterion: Per 10-min block (S Fig. 4 legend), from the path smoothed as in opening comment D, with no
    speed limits, as time below 5 cm/s is measured; bins of 2.5 cm. OPEN, how blocks are averaged
    ("mean ± S.E.M. for all animals"); readings (a) over experiments, (b) over rats after averaging
    each rat's experiments. OPEN, the window of the last two measures after infusion; 30-160 min, the
    window given for speed, is best supported, and all blocks after infusion is the other reading.
    Outcome rule of the opening comment; no test is reported.
- id: suppfig1-distance-no-effect
  statement: The reduction in hippocampal firing rate did not depend on the distance between cannula and
    tetrodes, which averaged 0.17 cm over 18 experiments.
  source: Supplementary Figure 1 legend
  quote: There was no significant correlation between the reduction in firing rate (percentage of baseline)
    and the distance between cannula and tetrodes (r=0.13, P=0.61)
  statistics:
  - test: correlation of rate reduction with cannula-tetrode distance
    statistic: r = 0.13
    p: 0.61
    n: 18 experiments
  criterion: A claim of absence. Correlation over experiments between the hippocampal rate as a
    percentage of baseline and the cannula-tetrode distance measured in the histology. Pearson's r is
    taken, as the paper names no other. Reproduced when p is 0.05 or more, not reproduced when below; r
    is given either way. OPEN, the blocks the reduction is measured in; readings (a) T30-T160 by B(a),
    (b) the first block after infusion. It needs a distance per experiment, which the paper does not
    print.
- id: suppfig3-muscimol-spread
  statement: In four separate anaesthetized rats, fluorophore-conjugated muscimol infused by the same
    protocol stayed within the hippocampus at 20 and 60 min, apart from backflow along the cannula.
  source: Supplementary Figure 3 legend; Online Methods, Data collection and hippocampal inactivation, last
    paragraph
  quote: Note that diffusion remains within the hippocampus at both latencies, except for some backflow
    through the cannula tract
  criterion: Judged on images of the sections, which the paper shows and does not quantify. Reproduced when,
    in every hemisphere (four at 20 min, four at 60 min), label outside the hippocampus is confined to
    the cannula tract. The paper gives no threshold for label and names no deposit of the images.
- id: fig2b-grid-criterion-loss
  statement: Of the cells that passed the grid-cell criterion at baseline, 54.9% passed it between 10 and
    20 min after infusion and 25.2% between 30 and 160 min.
  source: Results, Loss of grid structure, paragraph 1; Figure 2b
  quote: among the MEC-parasubiculum cells that passed the grid-cell criterion in the baseline trial, 54.9%
    passed the criterion between T10 and T20, and 25.2% passed between T30 and T160
  expected:
  - quantity: baseline grid cells passing the criterion, T10-T20
    value: 54.9
    tolerance: 5.49
    unit: "%"
  - quantity: baseline grid cells passing the criterion, T30-T160
    value: 25.2
    tolerance: 2.52
    unit: "%"
  criterion: Baseline grid cells (opening comment F); their grid scores (E) in each block against the same
    threshold. OPEN, the denominator; readings (a) baseline grid cells recorded in the block (54.9% is
    not a whole number of 143 cells), (b) all baseline grid cells, as the Fig. 2b legend says.
    OPEN, the T30-T160 share; readings (i) cells whose T30-T160 score (B, both readings) passes, (ii)
    the mean over blocks of the share passing in each. The numbers match if they do under any
    reading. Outcome rule of the opening comment.
  depends_on:
  - cell-sample
- id: fig2c-grid-score-drop
  statement: Mean grid scores fell from 0.84 before infusion to 0.39 between 20 and 30 min and 0.13
    between 30 and 160 min, a significant reduction in every block after infusion.
  source: Results, Loss of grid structure, paragraph 1; Figure 2c
  quote: The grid scores of these cells dropped from an average of 0.84 ± 0.03 before the infusion (first 10
    min of baseline) to 0.39 ± 0.04 between T20 and T30 and to 0.13 ± 0.02 between T30 and T160 (Fig. 2c).
    The scores were significantly reduced for all trial blocks (t > 6.2, P < 0.001; paired t-test)
  statistics:
  - test: paired t-test, each block against baseline
    statistic: t > 6.2
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: mean grid score, first 10 min of baseline
    value: 0.84
    tolerance: 0.03
  - quantity: mean grid score, T20-T30
    value: 0.39
    tolerance: 0.04
  - quantity: mean grid score, T30-T160
    value: 0.13
    tolerance: 0.02
  criterion: Grid scores (opening comment E) of the baseline grid cells (F) in the first baseline block,
    T20-T30 and T30-T160 (B). Paired two-tailed t-tests of each block after infusion against the first
    baseline block, each to give p < 0.001. OPEN, whether "all trial blocks" are the 10-min blocks up to
    T160 (best supported, as Fig. 2c plots them) or the two intervals named. Outcome rule of the
    opening comment.
  depends_on:
  - cell-sample
- id: fig2c-above-chance-until-40
  statement: The mean grid score stayed above the 95th percentile of the shuffled distribution (0.184) until
    30 to 40 min after infusion, and then stayed slightly above its 50th percentile.
  source: Results, Loss of grid structure, paragraph 1; Figure 2c
  quote: the mean score remained above the 95th percentile value for the shuffled distribution (0.184) until
    30–40 min after infusion (Fig. 2c) ... with final values remaining slightly above the average (50th
    percentile) of the shuffled distribution (–0.169)
  expected:
  - quantity: 95th percentile of shuffled grid scores
    value: 0.184
    tolerance: 0.0184
  - quantity: 50th percentile of shuffled grid scores
    value: -0.169
    tolerance: 0.0169
  criterion: Mean grid score per 10-min block of the baseline grid cells, against both percentiles of the
    pooled shuffles (opening comment F). OPEN, "until 30–40 min"; readings (a) the T30-T40 block is the
    last above 0.184, (b) it is the first below. Reproduced when the first block at or below the 95th
    percentile is T30-T40 or T40-T50, every later mean is above the 50th percentile, and both percentiles
    are within tolerance; partially reproduced when a percentile is out of tolerance only. A later
    block that rises above the 95th percentile again is reported and does not change the outcome.
  depends_on:
  - cell-sample
- id: grid-loss-similar-across-layers
  statement: The loss of grid structure between 30 and 160 min did not differ between MEC layer II, MEC
    layer III and the parasubiculum.
  source: Results, Loss of grid structure, paragraph 1
  quote: The grid scores continued to decrease after this in layers II and III of the MEC, as well as in the
    parasubiculum (grid scores of 0.16 ± 0.24, 0.12 ± 0.03 and 0.10 ± 0.03, respectively, between T30 and
    T160; F2,142 = 1.18, P = 0.31; one-way analysis of variance)
  statistics:
  - test: one-way analysis of variance over layer II, layer III and parasubiculum
    statistic: F(2, 142) = 1.18
    p: 0.31
  expected:
  - quantity: mean grid score T30-T160, MEC layer II
    value: 0.16
    tolerance: 0.03
  - quantity: mean grid score T30-T160, MEC layer III
    value: 0.12
    tolerance: 0.03
  - quantity: mean grid score T30-T160, parasubiculum
    value: 0.1
    tolerance: 0.03
  criterion: A claim of absence, judged on the paper's test, a one-way analysis of variance of the
    T30-T160 grid scores (opening comment B, E) of baseline grid cells over the three regions. Reproduced
    when p is 0.05 or more, not reproduced when below; the three means are reported against the
    expected values and do not decide. Layer II is given ± 0.24, eight times the others and
    probably a misprint, so its tolerance is the s.e.m. of the other two. The region of each cell is
    from the paper's histology and must come with the data.
  depends_on:
  - cell-sample
- id: grid-score-recovery
  statement: Grid scores had recovered (0.71) when the rats were retested 6 h or 24 h after infusion.
  source: Results, Loss of grid structure, last sentence; Figure 2c
  quote: the CA1 firing rates had returned to baseline values (Fig. 1), and the grid scores (0.71 ± 0.04) had
    recovered
  expected:
  - quantity: mean grid score, 6 h or 24 h after infusion
    value: 0.71
    tolerance: 0.04
  criterion: Grid scores (opening comment E) of the baseline grid cells recorded again at 6 h or 24 h.
    OPEN, the span; readings (a) the first of the two 10-min blocks, (b) the mean of both, (c) one
    map over the 20 min, as in the Fig. 2a example. The number matches if it does under any. The paper
    prints no test, so its value decides.
  depends_on:
  - cell-sample
- id: fig3b-dynamic-autocorrelation
  statement: Grid patterns did not reappear in spike-triggered autocorrelation maps; their grid scores fell
    after infusion with time windows of 10 s (0.16 to -0.08) and 60 s (0.26 to -0.11).
  source: Results, Grids do not reappear in dynamic correlation maps, paragraph 1; Figure 3a, b
  quote: The decrease in grid scores was apparent with time windows of 10 s (from 0.16 ± 0.02 to –0.08 ± 0.01
    between T30 and T160; t142 = 10.2, P < 0.001) and 60 s (from 0.26 ± 0.03 to –0.11 ± 0.01; t142 = 12.6, P <
    0.001)
  statistics:
  - about: 10-s window, baseline against T30-T160
    test: t-test
    statistic: t(142) = 10.2
    p: 0.001
    p_relation: "<"
  - about: 60-s window, baseline against T30-T160
    test: t-test
    statistic: t(142) = 12.6
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: grid score, 10-s window, baseline
    value: 0.16
    tolerance: 0.02
  - quantity: grid score, 10-s window, T30-T160
    value: -0.08
    tolerance: 0.01
  - quantity: grid score, 60-s window, baseline
    value: 0.26
    tolerance: 0.03
  - quantity: grid score, 60-s window, T30-T160
    value: -0.11
    tolerance: 0.01
  criterion: For each spike, all later spikes of the cell within the window are placed relative to the
    position of that spike, and summed over spikes (R, same paragraph). OPEN, the normalization; readings
    (a) divided by the time spent at each relative position in the same windows, a rate map (best
    supported, as the Fig. 3c legend speaks of the firing rate at all relative locations visited), (b)
    spike counts alone. OPEN, bins and smoothing; those of opening comment D are the only ones the paper
    gives. Grid score as in E on this map. Paired t-test (142 degrees of freedom on 143 cells) of
    baseline (C) against T30-T160 (B). Outcome rule of the opening comment.
  depends_on:
  - cell-sample
- id: dynamic-autocorrelation-pass-rate
  statement: Between 30 and 160 min only 2.1% of the cells passed the grid-cell criterion in dynamic maps
    with a 10-s window, and 9.1% with a 60-s window.
  source: Results, Grids do not reappear in dynamic correlation maps, paragraph 1
  quote: with the 60-s window, 9.1% of the cells passed the criterion
  expected:
  - quantity: cells passing, 10-s window
    value: 2.1
    tolerance: 0.7
    unit: "%"
  - quantity: cells passing, 60-s window
    value: 9.1
    tolerance: 0.91
    unit: "%"
  criterion: The maps and scores of claim fig3b-dynamic-autocorrelation, T30-T160 (opening comment B). OPEN,
    the threshold; readings (a) the 95th percentile of dynamic-map scores of shuffled data for the same
    window, shuffled as in F (best supported, as Fig. 3b draws its own 95th percentile line, near
    0.11), (b) that of the regular maps, 0.184. The numbers match if they do under any reading. The
    tolerance of the first is one cell in 143, as 10% is less than one cell. Outcome rule of the opening
    comment.
  depends_on:
  - fig3b-dynamic-autocorrelation
- id: fig3c-crosscorrelation-coherence
  statement: Peaks in spike-triggered cross-correlation maps of simultaneously recorded grid cells, with a
    1-s window, were substantially diminished; their spatial coherence fell from 0.62 to 0.32.
  source: Results, Grids do not reappear in dynamic correlation maps, paragraph 2; Figure 3c
  quote: the first-order spatial autocorrelation, or spatial coherence, of the cross-correlogram decreased
    from 0.62 ± 0.01 (mean ± s.e.m.) during baseline to 0.32 ± 0.01 between T30 and T160; t854 = 28.9, P <
    0.001
  statistics:
  - test: t-test, baseline against T30-T160
    statistic: t(854) = 28.9
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: coherence of 1-s cross-correlograms, baseline
    value: 0.62
    tolerance: 0.01
  - quantity: coherence of 1-s cross-correlograms, T30-T160
    value: 0.32
    tolerance: 0.01
  criterion: For every pair of baseline grid cells recorded together, the second cell's spikes within 1 s
    after each spike of the first, placed relative to it, within 30 cm of the origin (Fig. 3c legend).
    Normalization and bins have the readings of claim fig3b-dynamic-autocorrelation. OPEN, the pairs;
    readings (a) each unordered pair once, (b) both orders. Coherence as in opening comment I, on
    unsmoothed maps. Paired t-test over pairs (854 degrees of freedom, 855 pairs) of baseline (C) against
    T30-T160 (B). Outcome rule of the opening comment.
  depends_on:
  - cell-sample
- id: fig3d-crosscorrelation-stability
  statement: The 1-s cross-correlation maps became unstable; their correlation with the first baseline block
    was 0.50 for the second baseline block, 0.27 at 20 to 30 min and 0.14 at 30 to 160 min, no higher than
    with windows of 10 s or 60 s (0.15 each).
  source: Results, Grids do not reappear in dynamic correlation maps, paragraph 2; Figure 3d
  quote: clear decrease in stability of the cross-correlograms (pixel-by-pixel correlation, 0.50 ± 0.01 for
    baseline trial 1 compared to baseline trial 2; 0.27 ± 0.01 for baseline compared to between T20 and T30
    and 0.14 ± 0.01 for baseline compared to between T30 and T160 ... The remaining stability between T30 and
    T160 was not stronger with a 1-s window than with longer windows (10-s window, 0.15 ± 0.01; 60 s window,
    0.15 ± 0.01; same number of pixels)
  expected:
  - quantity: correlation, baseline block 1 with block 2, 1-s window
    value: 0.5
    tolerance: 0.01
  - quantity: correlation, baseline with T20-T30, 1-s window
    value: 0.27
    tolerance: 0.01
  - quantity: correlation, baseline with T30-T160, 1-s window
    value: 0.14
    tolerance: 0.01
  - quantity: correlation, baseline with T30-T160, 10-s window
    value: 0.15
    tolerance: 0.01
  - quantity: correlation, baseline with T30-T160, 60-s window
    value: 0.15
    tolerance: 0.01
  criterion: Pixel-by-pixel Pearson correlation of each pair's maps (claim fig3c-crosscorrelation-coherence)
    with that of the first 10-min baseline block (Fig. 3d legend), over pixels both maps cover, the same
    30 cm radius for every window ("same number of pixels"). OPEN, whether the maps are smoothed;
    readings (a) smoothed as in opening comment D, (b) unsmoothed. The paper reports no test. Reproduced
    when all five values are within tolerance and the 1-s value at T30-T160 is not above the 10-s and
    60-s values by more than the 0.01 s.e.m.; partially reproduced when the order baseline above T20-T30
    above T30-T160 and this comparison hold but a value is out of tolerance.
  depends_on:
  - fig3c-crosscorrelation-coherence
- id: fig4d-cells-become-directional
  statement: Most grid cells that were not directional at baseline became so after inactivation, 32 of 43 in
    MEC layer II (74%), 25 of 37 in layer III (68%) and 32 of 39 in the parasubiculum (82%).
  source: Results, Increased directional tuning, paragraph 1; Figure 4a, d
  quote: Thirty-two of 43 nondirectional grid cells (74%) became directional in MEC layer II, 25 out of 37
    cells (68%) became directional in MEC layer III and 32 out of 39 cells (82%) became directional in the
    parasubiculum
  expected:
  - quantity: nondirectional grid cells becoming directional, layer II
    value: 74
    tolerance: 7.4
    unit: "%"
  - quantity: nondirectional grid cells becoming directional, layer III
    value: 68
    tolerance: 6.8
    unit: "%"
  - quantity: nondirectional grid cells becoming directional, parasubiculum
    value: 82
    tolerance: 8.2
    unit: "%"
  criterion: Nondirectional grid cells (opening comment F, G) whose mean vector length passes the
    directional threshold after infusion. OPEN, when a cell "became directional"; readings (a) its
    T30-T160 value passes (B, both readings), (b) it passes in at least one block of T30-T160, (c) in at
    least one block at any time after infusion. The shares match if all three do under one reading.
    Without the region of each cell, the pooled share (89 of 119, 75%, within 7.5) is judged and the
    outcome is at most partial. Outcome rule of the opening comment.
  depends_on:
  - cell-sample
- id: fig4b-vector-length-increase
  statement: The mean vector length of grid cells that were nondirectional at baseline rose from 0.10 to 0.25
    between 30 and 160 min.
  source: Results, Increased directional tuning, paragraph 1; Figure 4b
  quote: The length of the mean firing-rate vector of these cells increased from 0.10 ± 0.01 (mean ± s.e.m.)
    during the baseline trial to 0.25 ± 0.01 during the inactivation period (T30–T160; t118 = 12.8, P <
    0.001
  statistics:
  - test: t-test, baseline against T30-T160
    statistic: t(118) = 12.8
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: mean vector length, baseline
    value: 0.1
    tolerance: 0.01
  - quantity: mean vector length, T30-T160
    value: 0.25
    tolerance: 0.01
  criterion: Mean vector length (opening comment G) of all nondirectional grid cells (118 degrees of freedom
    is all 119 of them, not only those that became directional), baseline (C) against T30-T160 (B), paired
    t-test. Outcome rule of the opening comment.
  depends_on:
  - cell-sample
- id: fig4c-directional-cells-less-affected
  statement: Cells that were directional at baseline changed less, their mean vector length rising from 0.41
    to 0.49.
  source: Results, Increased directional tuning, paragraph 1; Figure 4c
  quote: The directional tuning of cells that satisfied the criterion for head-direction cells in the baseline
    trial was less affected (0.41 ± 0.03 during baseline; 0.49 ± 0.03 between T30 and T160; t54 = 4.86, P <
    0.001
  statistics:
  - test: t-test, baseline against T30-T160
    statistic: t(54) = 4.86
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: mean vector length, baseline
    value: 0.41
    tolerance: 0.03
  - quantity: mean vector length, T30-T160
    value: 0.49
    tolerance: 0.03
  criterion: All cells directional at baseline (opening comment G), whether or not they are also grid or
    border cells ("all cells with direction modulation", Fig. 4c legend; 55 cells). Baseline (C) against
    T30-T160 (B), paired t-test. "Less affected" requires the mean increase to be smaller than that of
    claim fig4b-vector-length-increase; the paper compares the two without a test. Outcome rule of the
    opening comment.
  depends_on:
  - fig4b-vector-length-increase
- id: directional-increase-in-weakly-tuned
  statement: Among cells directional at baseline, the increase was confined to those weakly tuned at the
    outset (bottom quartile 0.25 to 0.41, top quartile 0.67 to 0.68).
  source: Results, Increased directional tuning, paragraph 1
  quote: the increase in tuning was confined to cells with weak direction tuning at the outset (bottom
    quartile, from 0.25 to 0.41; top quartile, from 0.67 to 0.68)
  expected:
  - quantity: bottom quartile, baseline
    value: 0.25
    tolerance: 0.025
  - quantity: bottom quartile, T30-T160
    value: 0.41
    tolerance: 0.041
  - quantity: top quartile, baseline
    value: 0.67
    tolerance: 0.067
  - quantity: top quartile, T30-T160
    value: 0.68
    tolerance: 0.068
  criterion: The cells of claim fig4c-directional-cells-less-affected, in quartiles of baseline mean vector
    length ("at the outset"), with the mean of each quartile at baseline (C) and T30-T160 (B). No test is
    reported. Reproduced when the four means are within tolerance; partially reproduced when the bottom
    quartile rises more than the top one but a mean is out of tolerance.
  depends_on:
  - fig4c-directional-cells-less-affected
- id: directional-cells-preferred-direction
  statement: The preferred direction of cells directional at baseline was only moderately stable, changing by
    48.8 degrees between baseline and T30 and 44.0 degrees between T30 and the end, and this drift was not
    larger than that between baseline and recovery (36.6 degrees).
  source: Results, Increased directional tuning, paragraph 1
  quote: absolute change in preferred firing direction, 48.8° ± 17.6° (circular mean angle ± 99% confidence
    interval)) and between T30 and the end of the trial (44.0° ± 18.6°). The directional drift during the
    inactivation was not significantly larger, however, than between baseline and recovery 6 h or 24 h after
    muscimol infusion (36.6° ± 20.1°; F1,99 = 0.50, P > 0.50; Watson-Williams two-sample test for circular
    data)
  statistics:
  - about: drift during inactivation against drift from baseline to recovery
    test: Watson-Williams two-sample test
    statistic: F(1, 99) = 0.50
    p: 0.5
    p_relation: ">"
  expected:
  - quantity: absolute change, baseline to T30
    value: 48.8
    tolerance: 17.6
    unit: degrees
  - quantity: absolute change, T30 to end of trial
    value: 44.0
    tolerance: 18.6
    unit: degrees
  - quantity: absolute change, baseline to recovery
    value: 36.6
    tolerance: 20.1
    unit: degrees
  criterion: Preferred direction (opening comment G) of the cells of claim
    fig4c-directional-cells-less-affected; circular mean over cells of the absolute change. OPEN, the
    block meant by "T30"; readings (a) T30-T40, (b) T20-T30. The end is the cell's last block after
    infusion. The baseline has the readings of C. The last part is a claim of absence, on the paper's
    Watson-Williams test. OPEN, which drift is "during the inactivation"; readings (i) T30 to the end
    (best supported by the words), (ii) baseline to T30. Reproduced when the three values are within
    tolerance and the test gives p of 0.05 or more; partially reproduced when only a value is out; not
    reproduced when the test finds a larger drift during inactivation.
  depends_on:
  - fig4c-directional-cells-less-affected
- id: new-directional-preferences-less-stable
  statement: Grid cells that developed directional tuning had less stable preferred directions (a change of
    68.8 degrees) than cells directional at baseline.
  source: Results, Increased directional tuning, paragraph 1
  quote: the directional preferences were even less stable than for the cells that were directional in the
    baseline trial (change in preferred direction from first to last 10-min trial block with significant
    directional tuning, 68.8° ± 14.9°; F1,153 = 7.63, P < 0.02; Watson-Williams two-sample test)
  statistics:
  - test: Watson-Williams two-sample test
    statistic: F(1, 153) = 7.63
    p: 0.02
    p_relation: "<"
  expected:
  - quantity: absolute change, first to last directional block
    value: 68.8
    tolerance: 14.9
    unit: degrees
  criterion: Nondirectional grid cells with at least two 10-min blocks after infusion that pass the
    directional threshold (opening comment G); absolute change of preferred direction from the first to
    the last such block, circular mean over cells. OPEN, the change of the baseline-directional cells it is
    compared with; readings (a) T30 to the end, (b) baseline to T30, both from claim
    directional-cells-preferred-direction, (c) first to last directional block after infusion, the
    measure used for the new cells. Watson-Williams test at p < 0.02. OPEN, the blocks counted; readings
    (i) all after infusion, (ii) T30-T160 only. Outcome rule of the opening comment.
  depends_on:
  - fig4d-cells-become-directional
  - directional-cells-preferred-direction
- id: fig5a-grid-cell-rate-drop
  statement: Firing rates of grid cells fell after inactivation and levelled off at 58.0% of baseline between
    30 and 160 min.
  source: Results, Contribution of firing rate, paragraph 1; Figure 5a
  quote: The decrease in firing rates leveled off at 58.0% ± 4.1% of baseline (mean rate for T30–T160 ± s.e.m.;
    t142 = 10.3, P < 0.001; paired t-test)
  statistics:
  - test: paired t-test, baseline against T30-T160
    statistic: t(142) = 10.3
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: grid cell rate T30-T160 as a share of baseline
    value: 58.0
    tolerance: 4.1
    unit: "%"
  criterion: Mean rates (opening comment H) of all baseline grid cells at baseline (C) and T30-T160 (B).
    OPEN, the percentage; readings (a) the mean over cells of each cell's ratio (best supported, as it has
    an s.e.m. over cells), (b) the ratio of the mean rates; it matches under either. OPEN, what the paired
    test compares; readings (i) normalized rates against 100%, (ii) rates in Hz. Outcome rule of the
    opening comment.
  depends_on:
  - cell-sample
- id: rate-and-grid-minimum-at-40-min
  statement: Grid structure and firing rate reached their minimum at about the same time, about 40 min after
    infusion.
  source: Results, Contribution of firing rate, paragraph 1; Figures 1c, d and 5a
  quote: reached minimal values at approximately the same time, ~40 min after muscimol infusion
  criterion: The paper reads this from the time courses and gives no measure. The measure here is the
    file's. Per 10-min block, the mean rate (opening comment H) and the mean grid score (E) of baseline
    grid cells; the time each levels off is the first block whose mean is within one s.e.m. (of that
    block) of the mean of the T30-T160 blocks or below it. Reproduced when both blocks start between T20
    and T50 and are at most one block apart; partially reproduced when one of them does; not
    reproduced otherwise. The block with the lowest mean is reported for both.
  depends_on:
  - fig2c-grid-score-drop
  - fig5a-grid-cell-rate-drop
- id: rate-drop-similar-across-groups
  statement: The rate reduction did not differ between directional and nondirectional grid cells (71.1% and
    55.3% of baseline), between MEC and parasubiculum (57.7% and 58.4%), or between MEC layers II and III
    (65.9% and 47.7%).
  source: Results, Contribution of firing rate, paragraph 1; Figure 5a
  quote: There was no significant difference in rate change between directional and nondirectional grid cells
    (71.1% ± 11.0% and 55.3% ± 4.4%, respectively, of baseline between T30 and T160; t141 = 1.4; P > 0.10;
    independent-samples t-test Fig. 5a), and we found similar decreases for grid cells in the MEC and
    parasubiculum (57.7% ± 5.5% and 58.4% ± 5.6%, respectively; t141 = 0.08) and in layers II and III of the
    MEC (65.9% ± 7.9% and 47.7% ± 7.1%, respectively; t94 = 1.7, independent-samples t-test)
  statistics:
  - about: directional against nondirectional grid cells
    test: independent-samples t-test
    statistic: t(141) = 1.4
    p: 0.1
    p_relation: ">"
  expected:
  - quantity: directional grid cells, share of baseline rate
    value: 71.1
    tolerance: 11.0
    unit: "%"
  - quantity: nondirectional grid cells, share of baseline rate
    value: 55.3
    tolerance: 4.4
    unit: "%"
  - quantity: MEC grid cells, share of baseline rate
    value: 57.7
    tolerance: 5.5
    unit: "%"
  - quantity: parasubiculum grid cells, share of baseline rate
    value: 58.4
    tolerance: 5.6
    unit: "%"
  - quantity: layer II grid cells, share of baseline rate
    value: 65.9
    tolerance: 7.9
    unit: "%"
  - quantity: layer III grid cells, share of baseline rate
    value: 47.7
    tolerance: 7.1
    unit: "%"
  criterion: Claims of absence on the paper's independent-samples t-tests of each cell's normalized rate
    (claim fig5a-grid-cell-rate-drop, reading a). Reproduced when all three give p of 0.05 or more, not
    reproduced when any is below. The six means are reported against the expected values and do not
    decide. The paper prints no p for the last two (t141 = 0.08, t94 = 1.7). When the data do not name
    each cell's region, only the first test is judged and the outcome is at most partial.
  depends_on:
  - fig5a-grid-cell-rate-drop
- id: fig5b-rate-predicts-grid-loss
  statement: Across experiments the lowest grid scores went with the largest rate reductions (r = 0.49).
  source: Results, Contribution of firing rate, paragraph 1; Figure 5b, left
  quote: The lowest grid scores during muscimol infusion were associated with the largest rate reductions (Fig.
    5b; correlation between the grid score between T30 and T160 and the proportional decrease in mean firing
    rate of all simultaneously recorded grid cells (r) = 0.49, P < 0.01)
  statistics:
  - test: correlation of grid score with proportional rate change
    statistic: r = 0.49
    p: 0.01
    p_relation: "<"
  expected:
  - quantity: correlation of grid score with normalized rate, T30-T160
    value: 0.49
    tolerance: 0.049
  criterion: Rate is relative to baseline (Fig. 5b legend), so r is positive when grid scores are lowest where
    the rate fell most. Normalized rate (claim fig5a-grid-cell-rate-drop) averaged over the grid cells
    recorded together. OPEN, the unit; readings (a) experiments, with the grid score averaged over the same
    cells (best supported by the Fig. 5b legend, "mean values for all simultaneously recorded grid cells
    are shown"), (b) cells, each with its own grid score and its experiment's rate. Pearson's r, as no
    other is named. Outcome rule of the opening comment, with p < 0.01.
  depends_on:
  - fig2c-grid-score-drop
  - fig5a-grid-cell-rate-drop
- id: fig5b-rate-predicts-directionality
  statement: The decrease in firing rate also predicted the increase in directional tuning (r = -0.45).
  source: Results, Contribution of firing rate, paragraph 1; Figure 5b, right
  quote: The decrease in firing rate was also predictive of the increase in directional tuning or mean vector
    length (r = –0.45, P = 0.02
  statistics:
  - test: correlation of mean vector length with proportional rate change
    statistic: r = -0.45
    p: 0.02
  expected:
  - quantity: correlation of mean vector length with normalized rate, T30-T160
    value: -0.45
    tolerance: 0.045
  criterion: As claim fig5b-rate-predicts-grid-loss, with mean vector length (opening comment G) at T30-T160
    in place of the grid score, and its readings of the unit. OPEN, the measure; readings (a) the mean
    vector length after inactivation, as Fig. 5b plots it (best supported), (b) its increase from
    baseline. OPEN, the cells; readings (i) all grid cells, as in Fig. 5b, (ii) nondirectional grid cells.
    Outcome rule of the opening comment.
  depends_on:
  - fig5a-grid-cell-rate-drop
- id: suppfig7-grid-loss-by-rate-quartile
  statement: Where rates fell least (upper quartile) the mean grid score was 0.26, above the 95th percentile of
    the shuffled data, and 19 of 39 cells still passed the grid criterion; where they fell most (bottom
    quartile) it was 0.05 and 1 of 22 cells passed.
  source: Results, Contribution of firing rate, paragraph 1; Supplementary Figure 7
  quote: the grid scores dropped to an average of 0.26 ± 0.06, which was above the 95th percentile of grid
    scores after shuffling (Supplementary Fig. 7a). On average, 19 of the 39 grid cells recorded in this
    subset of trials continued to pass the 95th percentile grid-cell criterion. In trials with more
    substantial rate decrements (bottom quartile), the grid scores dropped to 0.05 ± 0.02 (Supplementary
    Fig. 7b), and only 1 of the 22 cells passed the grid-cell criterion
  expected:
  - quantity: mean grid score, upper quartile
    value: 0.26
    tolerance: 0.06
  - quantity: mean grid score, bottom quartile
    value: 0.05
    tolerance: 0.02
  - quantity: share of cells passing, upper quartile (19 of 39)
    value: 48.7
    tolerance: 4.87
    unit: "%"
  - quantity: share of cells passing, bottom quartile (1 of 22)
    value: 4.5
    tolerance: 4.5
    unit: "%"
  criterion: OPEN, what the quartiles divide; readings (a) experiments, by the normalized rate of their grid
    cells at T30-T160 (best supported, as the text says "trials" and 39 and 22 cells are unequal), (b)
    cells, by their own normalized rate ("upper quartile of the cell sample", S Fig. 7 legend). Grid scores
    at T30-T160 (opening comment B). OPEN, the count that passes; readings (i) cells whose T30-T160 score
    passes, (ii) the mean over blocks of the number passing ("On average"). The numbers match if they do
    under any reading. The upper quartile's mean must also exceed the 95th percentile of F. The last
    tolerance is one cell in 22. Partially reproduced when the upper quartile's mean exceeds that
    percentile and the bottom's does not, but a value is out of tolerance; otherwise as in the
    outcome rule of the opening comment.
  depends_on:
  - fig2c-grid-score-drop
  - fig5a-grid-cell-rate-drop
- id: hd-cell-rate-marginal-drop
  statement: The firing rate of cells that were head-direction tuned at baseline fell only marginally, a
    difference seen in the absolute rate and not in the normalized rate.
  source: Results, Contribution of firing rate, paragraph 1; Figure 5a, right
  quote: there was only a marginal drop in the firing rate of cells that were head-direction tuned in the
    baseline trial (absolute rate, t25 = 2.3, P = 0.03; rate normalized to baseline, t25 = 1.4, P = 0.18
  statistics:
  - about: absolute rate, baseline against after inactivation
    test: t-test
    statistic: t(25) = 2.3
    p: 0.03
  - about: rate normalized to baseline
    test: t-test
    statistic: t(25) = 1.4
    p: 0.18
  criterion: The 26 head-direction cells of claim cell-sample (25 degrees of freedom), with its readings.
    Rates (opening comment H) at baseline (C) and T30-T160 (B), the window of the other rate tests, as none
    is given here. A paired t-test of absolute rates, and a one-sample t-test of normalized rates against
    100%. Reproduced when the first gives p < 0.05 with a lower rate after infusion and the second, a
    claim of absence, gives p of 0.05 or more; partially reproduced when neither is significant; not
    reproduced when the normalized rate falls significantly. The mean ratio is given either way.
  depends_on:
  - cell-sample
- id: fig5cd-downsampling-control
  statement: Low spike counts do not explain the changes; downsampling baseline data to the rates seen after
    infusion lowered grid scores only marginally and left mean vector lengths nearly unaffected.
  source: Results, Contribution of firing rate, paragraph 2; Figure 5c, d
  quote: When we downsampled the rate maps from the baseline trial to the spike frequencies of the trials after
    infusion, the grid scores dropped only marginally (Fig. 5c,d). The increase in directional modulation with
    reduced rate was also not an artifact of poor sampling, as the mean vector lengths of the grid cells were
    nearly unaffected by downsampling to the rates after infusion
  criterion: Random sampling of the spikes of 10-min baseline blocks to mean rates of 2, 1.5, 1, 0.5 and 0.1
    Hz, with grid score and mean vector length for each cell (M, Spike sorting and rate maps). The rate
    after infusion is 1.3 Hz (Fig. 5d). OPEN, cells already below a target rate; readings (a) kept with all
    their spikes, (b) left out at that rate. OPEN, the block; readings (i) the first, (ii) both, averaged.
    The paper gives no measure of "marginally"; the rule here is the file's, that at 1.5 and at 1 Hz, the
    rates on each side of 1.3 Hz, the mean change from the full data is less than 10% of the full value.
    Reproduced when it holds for the grid score and the mean vector length at both rates; partially
    reproduced when it fails but both changes are less than half the change after muscimol (claims
    fig2c-grid-score-drop and fig4b-vector-length-increase); not reproduced otherwise.
  depends_on:
  - fig2c-grid-score-drop
  - fig4b-vector-length-increase
- id: fig6b-coherence-drops-above-chance
  statement: The spatial coherence of grid cells fell from 0.60 to 0.31 after infusion but stayed above the
    chance value of 0.20.
  source: Results, Remaining nonperiodic spatial firing, paragraph 1; Figure 6b
  quote: Muscimol infusion caused a significant drop in the spatial coherence (first-order spatial
    autocorrelation) of the firing fields (from 0.60 ± 0.02 during baseline to 0.31 ± 0.01 between T30 and
    T160; t142 = 16.5, P < 0.001; paired t-test), but the values generally remained higher than the chance
    value obtained for coherence in the shuffled data (0.20; t142 = 7.7, P < 0.001 between T30 and T160;
    single-sample t-test
  statistics:
  - about: baseline against T30-T160
    test: paired t-test
    statistic: t(142) = 16.5
    p: 0.001
    p_relation: "<"
  - about: T30-T160 against the chance value
    test: single-sample t-test
    statistic: t(142) = 7.7
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: spatial coherence, baseline
    value: 0.6
    tolerance: 0.02
  - quantity: spatial coherence, T30-T160
    value: 0.31
    tolerance: 0.01
  - quantity: chance value of coherence, shuffled data
    value: 0.2
    tolerance: 0.02
  criterion: Coherence (opening comment I) of baseline grid cells at baseline (C) and T30-T160 (B), with the
    two tests named. The chance value is the 50th percentile of the shuffled distribution (Fig. 6b
    legend), shuffled as in F. OPEN, the data shuffled; readings (a) the baseline trials, as for F, (b) the
    T30-T160 data. Outcome rule of the opening comment.
  depends_on:
  - cell-sample
- id: map-correlation-with-baseline
  statement: Rate maps after infusion still resembled the baseline map more than shuffled data did (r = 0.22 at
    20 to 30 min and 0.11 at 30 to 160 min).
  source: Results, Remaining nonperiodic spatial firing, paragraph 1
  quote: This correlation was significantly larger than the correlation between the data after infusion and the
    shuffled baseline data (T20–T30, r = 0.22 ± 0.02; t142 = 9.60, P < 0.001; T30–T160, r = 0.11 ± 0.01; t142 =
    7.45, P < 0.001; paired t-test)
  statistics:
  - about: T20-T30, against shuffled baseline
    test: paired t-test
    statistic: t(142) = 9.60
    p: 0.001
    p_relation: "<"
  - about: T30-T160, against shuffled baseline
    test: paired t-test
    statistic: t(142) = 7.45
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: map correlation with baseline, T20-T30
    value: 0.22
    tolerance: 0.02
  - quantity: map correlation with baseline, T30-T160
    value: 0.11
    tolerance: 0.01
  criterion: Bin-by-bin Pearson correlation of each grid cell's smoothed rate map (opening comment D) after
    infusion with its baseline map (C), over bins visited in both, against its correlation with maps of the
    same baseline after the shuffle of F. OPEN, the shuffled value per cell; readings (a) the mean over
    its 400 shuffles, (b) one shuffle. (a) is best supported, as F makes 400 per cell. T30-T160 by B.
    Paired t-tests over cells. Outcome rule of the opening comment.
  depends_on:
  - cell-sample
- id: fig6c-within-trial-stability
  statement: Spatial stability, the correlation of rate maps from the first and second half of a block, fell
    from 0.61 to 0.18 but stayed above chance.
  source: Results, Remaining nonperiodic spatial firing, paragraph 1; Figure 6c
  quote: Rate-map correlations between the first and second half of the trial block decreased from 0.61 ± 0.02
    during baseline to 0.18 ± 0.01 between T30 and T160, which was still above the chance value (t142 = 14.3, P
    < 0.001
  statistics:
  - about: T30-T160 against the chance value
    test: t-test
    statistic: t(142) = 14.3
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: spatial stability, baseline
    value: 0.61
    tolerance: 0.02
  - quantity: spatial stability, T30-T160
    value: 0.18
    tolerance: 0.01
  criterion: Bin-by-bin Pearson correlation of the smoothed maps (opening comment D) of the two halves of a
    trial (Fig. 6 legend) for baseline grid cells, over bins visited in both. Chance is 0 (Fig. 6 legend).
    Under B(a) the halves are those of each 10-min block ("first and second half of the trial block"),
    which is best supported; under B(b) those of the T30-T160 data. OPEN, the test against chance;
    readings (i) one-sample against 0, (ii) paired against each cell's value with shuffled spikes, as the
    next claim's test is called paired. Outcome rule of the opening comment.
  depends_on:
  - cell-sample
- id: spatial-modulation-in-lowest-grid-scores
  statement: Spatial modulation persisted in the quartile of grid cells with the lowest grid scores during
    inactivation (coherence 0.30, stability 0.15, both above chance).
  source: Results, Remaining nonperiodic spatial firing, paragraph 1
  quote: The spatial modulation persisted when we restricted the analysis to the grid cells with the lowest grid
    scores during the inactivation (bottom quartile of grid scores between T30 and T160; spatial coherence,
    0.30 ± 0.03; t35 = 3.7, P = 0.001
  statistics:
  - about: spatial coherence against chance
    test: single-sample t-test
    statistic: t(35) = 3.7
    p: 0.001
  - about: spatial stability against chance
    test: paired t-test
    statistic: t(35) = 6.7
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: spatial coherence, lowest quartile
    value: 0.3
    tolerance: 0.03
  - quantity: spatial stability, lowest quartile
    value: 0.15
    tolerance: 0.02
  criterion: The quarter of baseline grid cells (36 of 143) with the lowest T30-T160 grid scores (opening
    comment B, E); their T30-T160 coherence and stability, measured and tested against chance as in claims
    fig6b-coherence-drops-above-chance and fig6c-within-trial-stability, with those claims' readings.
    Outcome rule of the opening comment.
  depends_on:
  - fig2c-grid-score-drop
  - fig6b-coherence-drops-above-chance
  - fig6c-within-trial-stability
- id: suppfig8-border-cells
  statement: The few border cells in the sample (7) kept their firing along walls; their border scores did not
    fall significantly after inactivation.
  source: Supplementary Figure 8 legend; Results, Remaining nonperiodic spatial firing, paragraph 1
  quote: There was no significant decrease in wallassociated activity after inactivation of the hippocampus
  criterion: Border score and criterion as in the S Fig. 8 legend. Fields are neighbouring pixels above 0.3
    times the peak rate covering at least 200 square centimetres, on an adaptively smoothed map; the score
    is the longest stretch of a wall touched by one field less the mean distance of the field from the
    nearest wall, over their sum (ref. 10); border cells exceed the 95th percentile of shuffles made as in
    opening comment F, on the baseline. The parameters of the adaptive smoothing are not given; they are
    left to "ref. 28 and 44", and the paper's list has no ref. 44, so ref. 28's are taken. OPEN, whether
    border cells that also pass the grid criterion count; readings (a) they do, (b) they do not. A claim of
    absence whose test is not named. The paired two-tailed t-test of M, Statistics, baseline (C) against
    T30-T160 (B), is the paper's default. Reproduced when it does not find a decrease at p < 0.05, not
    reproduced when it does. The change is given for every cell, as the sample is small.
- id: fig7c-strong-theta-modulation-drops
  statement: The share of grid cells with a strong theta peak, spectral power at 6 to 11 Hz at least three times
    the mean power at 1 to 125 Hz, fell from 86% to 49%.
  source: Results, Preserved theta activity, paragraph 2; Figure 7c
  quote: The number of grid cells with a peak in the theta frequency band, defined as those cells for which the
    spectral power in the 6–11 Hz band was at least threefold greater than the mean power in the 1–125 Hz
    band, decreased from 86% during baseline to 49% during muscimol infusion (T30–T160; Z = 6.73, P < 0.001;
    binomial test)
  statistics:
  - test: binomial test
    statistic: Z = 6.73
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: grid cells with threefold theta power, baseline
    value: 86
    tolerance: 8.6
    unit: "%"
  - quantity: grid cells with threefold theta power, T30-T160
    value: 49
    tolerance: 4.9
    unit: "%"
  criterion: FFT power spectrum of each baseline grid cell's spike-train autocorrelation (M, Theta rhythm and
    modulation), at baseline and T30-T160. OPEN, power "in the 6–11 Hz band"; readings (a) its peak, the word
    M uses, (b) its mean. OPEN, the autocorrelogram; lags to 500 ms as Fig. 7c shows them, bins of 5 ms,
    which resolve 125 Hz without being given, and the zero-lag bin removed are standard choices; with the
    mean of the autocorrelogram (i) subtracted or (ii) kept. Spikes pooled over T30-T160 (B(b), best
    supported here by the Fig. 7c legend) or per block (B(a)). The shares match if they do under any
    reading. The Z is close to that of a two-sample test of proportions on about 143 cells, which is
    used. M defines a theta peak otherwise (the 6-11 Hz peak above the 2-6 Hz peak); the Results give the
    definition behind these numbers, and that of M is a variant. Outcome rule of the opening comment.
  depends_on:
  - cell-sample
- id: weak-theta-modulation-preserved
  statement: Nearly all grid cells stayed at least moderately theta modulated, the share with theta power at or
    above the mean power at 1 to 125 Hz changing only from 98% to 97%.
  source: Results, Preserved theta activity, paragraph 2
  quote: the number of grid cells with theta power identical to or greater than the mean power between 1 Hz and
    125 Hz (still large enough to appear as a peak in the theta region) was only reduced from 98% to 97% (Z =
    0.39, P = 0.35; binomial test)
  statistics:
  - test: binomial test
    statistic: Z = 0.39
    p: 0.35
  expected:
  - quantity: grid cells with theta power at or above the mean, baseline
    value: 98
    tolerance: 9.8
    unit: "%"
  - quantity: grid cells with theta power at or above the mean, T30-T160
    value: 97
    tolerance: 9.7
    unit: "%"
  criterion: Measured as in claim fig7c-strong-theta-modulation-drops, with its readings and a ratio of 1 in
    place of 3. A claim of absence, on the same test of proportions, one-tailed for a decrease, as the
    printed P of 0.35 is the one-tailed value for Z = 0.39. Reproduced when p is 0.05 or more and both
    shares are within tolerance; partially reproduced when a share is out of tolerance; not reproduced
    when the test finds a decrease.
  depends_on:
  - fig7c-strong-theta-modulation-drops
- id: fig7d-eeg-theta-power-reduced
  statement: Theta activity still predominated in the entorhinal EEG after inactivation, at lower power; both
    absolute theta power and theta power relative to the 1 to 125 Hz band fell significantly.
  source: Results, Preserved theta activity, paragraph 2; Figure 7a, b, d
  quote: The inactivation caused a significant reduction in the absolute power of the theta frequency band in EEG
    readings from the MEC (baseline compared to after muscimol infusion, t29 = 3.56, P = 0.001; paired t-test),
    as could be expected when the mean firing rate decreases. This reduction was slower and smaller when the
    theta power was normalized by the power across the entire 1–125 Hz frequency band (baseline compared to
    after muscimol infusion, t30 = 6.31, P < 0.001, paired t-test
  statistics:
  - about: absolute theta power
    test: paired t-test
    statistic: t(29) = 3.56
    p: 0.001
  - about: theta power normalized by 1-125 Hz power
    test: paired t-test
    statistic: t(30) = 6.31
    p: 0.001
    p_relation: "<"
  criterion: FFT power spectrum of the MEC EEG at baseline (C) and T30-T160 (B). OPEN, the theta band;
    readings (a) 6-11 Hz, as in the Results, (b) the filter of M, passband 6-10 Hz and stopbands 5 and 11 Hz.
    OPEN, theta power; readings (i) the mean over the band, (ii) its peak. OPEN, the relative power;
    readings (1) over the mean power at 1-125 Hz, (2) over the summed power. The 2,000 to 4,000% of Fig. 7d
    rules out (2) as a scale, and is above what the mean of the band could reach over the mean of
    1-125 Hz, so (ii) with (1) is best supported. OPEN, the unit of the test; readings (x) one EEG per
    experiment, (y) every EEG recorded. Paired t-tests. Reproduced when both measures fall with p < 0.05 and
    theta still predominates, judged by the paper's measure for cells, theta power above the mean at 1-125
    Hz, in the mean over EEGs at T30-T160; partially reproduced when one of the two falls significantly and
    theta predominates; not reproduced otherwise. "Slower and smaller" is reported as the percentage
    change of each measure per block and does not decide, as the paper gives no comparison.
- id: theta-frequency-decrease
  statement: The peak theta frequency fell slightly after infusion, from 8.1 to 7.8 Hz in the EEG and from 8.4 to
    8.1 Hz in the spiking of individual neurons.
  source: Results, Preserved theta activity, paragraph 2; Figure 7e
  quote: There was a slight decrease in the peak frequency in the theta band of spectra on the basis of field EEG
    readings (before infusion, 8.1 ± 0.09 Hz (mean ± s.e.m.); after infusion, 7.8 ± 0.07 Hz; t29 = 3.03, P =
    0.005; paired t-test) or interspike intervals of individual neurons (before infusion, 8.4 ± 0.09 Hz; after
    infusion, 8.1 ± 0.08 Hz; t139 = 2.92, P < 0.005; paired t-test)
  statistics:
  - about: EEG peak theta frequency
    test: paired t-test
    statistic: t(29) = 3.03
    p: 0.005
  - about: peak theta frequency of individual neurons
    test: paired t-test
    statistic: t(139) = 2.92
    p: 0.005
    p_relation: "<"
  expected:
  - quantity: EEG peak theta frequency, before
    value: 8.1
    tolerance: 0.09
    unit: Hz
  - quantity: EEG peak theta frequency, after
    value: 7.8
    tolerance: 0.07
    unit: Hz
  - quantity: neurons' peak theta frequency, before
    value: 8.4
    tolerance: 0.09
    unit: Hz
  - quantity: neurons' peak theta frequency, after
    value: 8.1
    tolerance: 0.08
    unit: Hz
  criterion: Frequency of the highest power in the theta band of the EEG spectrum (claim
    fig7d-eeg-theta-power-reduced) and of the spectrum of the spike-time autocorrelation of each grid cell
    (claim fig7c-strong-theta-modulation-drops), with those claims' readings, at baseline (opening comment C)
    and T30-T160 (B). The spectra are zero-padded to 0.1 Hz or finer, a standard choice, as the
    differences are of 0.3 Hz and 500 ms of lags alone resolves 1 to 2 Hz. Paired t-tests over EEGs and
    over cells. Outcome rule of the opening comment.
  depends_on:
  - cell-sample
- id: fig7e-cells-faster-than-eeg
  statement: Individual grid cells oscillated at a higher theta frequency than the EEG recorded with them, before
    (by 0.30 Hz, 89 of 140 cells) and after infusion (by 0.35 Hz, 95 of 136 cells).
  source: Results, Preserved theta activity, paragraph 2; Figure 7e
  quote: the peak theta frequency of the autocorrelograms from individual cells was higher than that of the
    simultaneously recorded local EEG, both in the baseline data (89 out of 140 cells; frequency difference,
    0.30 ± 0.08 Hz; t139 = 3.71, P < 0.001; paired t-test) and after muscimol infusion (95 out of 136 cells;
    frequency difference, 0.35 ± 0.06 Hz; t135 = 6.07, P < 0.001, paired t-test; T30–T160)
  statistics:
  - about: baseline, cells against EEG
    test: paired t-test
    statistic: t(139) = 3.71
    p: 0.001
    p_relation: "<"
    n: 140 cells
  - about: T30-T160, cells against EEG
    test: paired t-test
    statistic: t(135) = 6.07
    p: 0.001
    p_relation: "<"
    n: 136 cells
  expected:
  - quantity: frequency difference, baseline
    value: 0.3
    tolerance: 0.08
    unit: Hz
  - quantity: frequency difference, T30-T160
    value: 0.35
    tolerance: 0.06
    unit: Hz
  - quantity: share of cells faster than the EEG, baseline (89 of 140)
    value: 63.6
    tolerance: 6.36
    unit: "%"
  - quantity: share of cells faster than the EEG, T30-T160 (95 of 136)
    value: 69.9
    tolerance: 6.99
    unit: "%"
  criterion: Peak frequencies as in claim theta-frequency-decrease, each cell's less that of the EEG recorded
    with it. OPEN, the EEG of a cell when several were recorded; readings (a) that of its own tetrode or
    hemisphere ("local EEG"; best supported), (b) the mean over the experiment's EEGs. Paired t-tests over
    cells. The Fig. 7e legend gives grey to the cells and black to the EEG, but the black trace is the
    higher one; the text and the legend's own note are followed. Outcome rule of the opening comment.
  depends_on:
  - theta-frequency-decrease
- id: cell-eeg-difference-unaltered
  statement: The difference in theta frequency between cells and EEG was not altered by the infusion.
  source: Results, Preserved theta activity, paragraph 2; Figure 7e
  quote: The frequency difference was not altered by muscimol infusion (Z = 1.1, binomial test; t143 = 1.1, paired
    t-test)
  criterion: A claim of absence on the paper's two tests of the values of claim fig7e-cells-faster-than-eeg. A
    paired t-test over cells of the difference at baseline against T30-T160, and a two-sample test of
    proportions of the share of cells faster than the EEG (the form of claim
    fig7c-strong-theta-modulation-drops). The paper prints no p. Reproduced when both give p of 0.05 or
    more, not reproduced when either is below. The mean change is given either way. The paper's 143
    degrees of freedom are more than the 140 and 136 cells it names; every cell with both values is used.
  depends_on:
  - fig7e-cells-faster-than-eeg
- id: fig8b-model-excitatory-drive
  statement: In an attractor network with inhibitory connections only, strong external drive gives grid patterns
    with weak directional tuning, and lowering the drive abolishes the grid pattern and increases
    directional tuning.
  source: Results, Computational model, paragraph 2; Figure 8b, c
  quote: For large enough hippocampal inputs, the network showed grid-cell activity through the generation and
    translation of a grid pattern ... when the hippocampal ... input was small and the firing rates in the
    MEC were therefore low. In this latter regime, firing was determined primarily by the headdirectional
    input, resulting in an increased length of the mean firing-rate ... vector
  criterion: Equations 1 and 2 of M, Computational model, with α = 1, W0 = -0.015, l = 2, g = 1, R = 25 and N =
    128, periodic boundaries, 1-ms steps, a hexagonal initial pattern, and speed (m/s) and head direction from
    10-min recorded paths; 50 random neurons from each of nine paths (Fig. 8b legend) at each I from 0 to 6;
    grid score and mean vector length as in opening comment E and G, on the simulated rates. OPEN, the
    time constant τ, which is not in the list of constants; M says "As in ref. 31" (Couey et al. 2013), whose
    value is taken. OPEN, the preferred directions, printed as kπ/2 with k = 1, 2, 3; readings (a) four
    directions, k = 0 to 3, in 2 x 2 tiles, the scheme of refs. 30 and 31 it cites (best supported), (b) three
    as printed. OPEN, the initial pattern; any hexagonal pattern of the network's own spacing is a standard
    choice, and settling it at strong drive is one. OPEN, which nine paths; any nine baseline blocks in the
    100-cm box, a standard choice. The paper prints no values, and Fig. 8b read by eye gives grid scores near
    1.35 at full drive and 0 at the weakest, and vector lengths near 0.08 and 0.5. Reproduced when, at I = 6
    against I = 0.5 (the two cases of Fig. 8c), the mean grid score over the 450 neurons is above the
    experimental 95th percentile (0.184) at I = 6 and below it at I = 0.5, and the mean vector length is higher
    at I = 0.5; partially reproduced when only one of the two measures behaves so. This threshold is the
    file's use of the paper's own criterion. The network is simulated, so only the paths come from the
    dataset.
EOF
python tools/claims_check.py claims/bonnevie-2013.yaml paper/10.1038-nn.3311.txt
grep -n "—\|–" claims/bonnevie-2013.yaml | head -40; grep -niw rather claims/bonnevie-2013.yaml
python - <<'E'
import yaml
d=yaml.safe_load(open('claims/bonnevie-2013.yaml'));c=d['claims'];ids=[x['id'] for x in c]
print(len(c),len(set(ids)),*[sum(k in x for x in c) for k in('quote','statistics','expected','criterion')])
print([(x['id'],y) for x in c for y in x.get('depends_on',[]) if y not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/by the headdirectional$/by the head-directional/' claims/bonnevie-2013.yaml
python tools/claims_check.py claims/bonnevie-2013.yaml paper/10.1038-nn.3311.txt; grep -n "—" claims/bonnevie-2013.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/bonnevie-2013.yaml`. It passes `claims_check.py` with 0 problems. Nothing is committed.

**Text read**
- I read the version of record in full: main text, legends, Online Methods and Supplementary Figures 1 to 8.
- I opened PDF pages 4 to 7 and 11 for figures and equations the text garbles.
- The paper links no code. The dataset record names code for a later paper (Almog et al.), which I did not read.

**Counts**
- There are 41 claims. All have a quote and a criterion, 23 have statistics and 31 have expected values. All use `data: dataset`.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| T30–T160 value | mean of 10-min blocks (best supported); pooled data |
| Baseline value | first block; mean of both blocks; whole 20 min |
| Shuffle threshold | recomputed; printed 0.184 |
| Speed filter on firing rates | applied; not applied |
| 100-spike rule | baseline only; every block |
| Excluded experiments | hippocampal rate rule; deposited set as is |
| Cells passing the grid criterion | recorded cells or all cells as denominator; per cell or per block |
| "Became directional" | T30–T160 value; any block in T30–T160; any block after infusion |
| Preferred-direction drift | which block "T30" means; which comparison drift |
| Dynamic maps | divided by time spent, or counts; pair order; smoothing |
| Rate correlations and quartiles | experiments (best supported); cells |
| Downsampling | low-rate cells kept or dropped; one or both blocks |
| Chance values for coherence, stability and map correlation | data shuffled; form of the test |
| Theta | peak or mean power; band edges; normalization; which EEG |
| Border cells | those also passing the grid criterion counted or not |
| Model preferred directions | four (best supported); three as printed |

Smaller choices are named in each criterion. Where the paper gives no rule for judging a result (the outcome rule, "marginally", "~40 min", the model comparison), the file says the rule is its own.

**Missing from the paper**
- **Model:** the time constant τ is not given, so the file points to ref. 31 (Couey et al.).
- **Smoothing:** the rate-map kernel weights are left to ref. 28. The adaptive smoothing for border scores cites a "ref. 44" that is not in the reference list.
- **Not printed:** the directional threshold, cannula-tetrode distances per experiment, and P values for three of the no-difference comparisons.
- **Supplementary Videos 1 and 2:** not supplied; no claim rests on them.
- **Needed from the data:** four claims use the region of each cell or the histology.

**Inconsistencies in the paper, noted in the file**
- **Cell counts:** 273 cells are reported but the classes add to 173. 126 grid cells are reported but the tests use 143.
- **Layer II grid score:** the s.e.m. of ±0.24 is probably a misprint, so I used ±0.03 as the tolerance.
- **Figure 7e:** the legend's colours appear to be swapped.

## End of run

21 turns, 6 minutes, $2.11 at API prices, result: success.
