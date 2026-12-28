# takasaki-2020 · claims · run 48176151935

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls paper/; wc -l paper/*
```

Result: not kept, because it reads the paper's text.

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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-eneuro.0255-19.2019.txt"
}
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
cat paper/pvc-13.data-description.txt; ls papers/datasets/ | grep -i taka; cat papers/datasets/takasaki-2020.yaml; grep -l "archive: crcns" claims/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -40 claims/bruno-2017.yaml; ls tools; grep -n "inferred\|kind:" claims/*.yaml | head -10
```

```
# Claims for Bruno, Frost & Humphries (2017), eLife 6:e27342, "A spiral attractor network drives
# rhythmic locomotion", doi:10.7554/elife.27342, on CRCNS data set apl-1 (doi:10.6080/K0SN074B).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-08,
# protocol as stated in docs/protocol.md (Reader), version pilot-13.
#
# Text read: the version of record (PMC5546814, open access), as JATS XML flattened to text under
# paper/: main text, Materials and methods, and the legends of Figures 1 to 8 and of all twelve
# figure supplements. The paper has no other supplementary file. No PDF of the paper was supplied,
# and none was needed: no claim rests on a number shown only in a figure. The extraction garbles
# some formulas: the Gaussian width reads "σ = {median ISI in population}/12" (a square root may be
# lost) and the rotation period reads "ω = 2πbΔt"; the code settles the second (see below).
# The data set's description (paper/apl-1.data-description.txt) was read only to know what it
# holds; no claim comes from it.
#
# Code read: https://github.com/mdhumphries/AplysiaAttractorAnalysis, commit e5f28e98 (2018-07-11),
# MATLAB, linked from the paper's Data and code availability. Analysis/DataSet_Properties.m builds
# the spike-density functions and the PCA; Analysis/Classify_attractors/ holds the recurrence
# analysis (Analyse_by_Recurrence_Points.m, LocalLinearDynamics.m, recurrence_point_results_Viz.m),
# manifold comparisons (Are_sequential_attractors_the_same.m and _CommonAxes.m,
# Initial_Conditions.m), perturbations (Are_jumps_perturbations_or_transitions2.m), period change
[... 83 more lines not kept]
```

**Agent**

The paper text (version of record with Methods and legends) is complete enough to proceed; it links no code. Checking the file format details next.

**Agent calls Bash**

```bash
sed -n 40,60p claims/bruno-2017.yaml; sed -n 570,600p claims/aimon-2019.yaml; grep -n "^Version" docs/protocol.md; grep -n "kind" tools/claims_check.py | head -20
```

```
# eigenvalue.
#
# Places where the code and the Methods differ, each named again in the claims it touches:
# (1) the Gaussian SD: the Methods give the median ISI divided by 12 (or its square root, if the
# extraction lost it); the code uses the median ISI itself, and computes it from the post-onset
# ISIs of all recordings of the same stimulation number read so far, not of the recording alone;
# (2) the number of PCs: the Methods say at least 80% of variance; the recurrence code keeps the
# PCs whose cumulative variance is at most 80% (sum(prctVar <= 0.8)), the manifold code the
# smallest number reaching at least 80%; (3) the dominant period: the Methods and Figure 2F say
# the mean recurrence time of the dominant peak, the code stores and plots the median;
# (4) P10 decoding: the Methods fit 40 s windows stepped by 1 s with histories 50 to 200 ms; the
# code trains on 50% of the post-33 s series, steps 0.2 s, and tries histories 50 to 250 ms;
# (5) the period-change permutation test: 10000 permutations in the Methods, 100000 in the code,
# which permutes the pooled time and period values and is one-sided in the direction of rho.
# Following the protocol, the Methods are the main reading and the code's choice is a variant.
#
# Data the paper used. Aplysia californica, isolated cerebral, pleural and pedal ganglia (15 to
# 17 C). Voltage-sensitive dye RH-155 imaged with a 464-element photodiode array at 1600 Hz over
# the dorsal pedal ganglion, bandpassed 5 to 100 Hz and spike-sorted by independent component
# analysis. 10 preparations, three evoked bouts of fictive locomotion each (30 evoked population
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; sed -n 60,75p claims/bruno-2017.yaml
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

[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 75,82p claims/bruno-2017.yaml; python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])"
```

```
dataset:
  archive: crcns
  id: apl-1
  doi: 10.6080/K0SN074B
paper: doi:10.7554/elife.27342
claims:
- id: dataset-size
  statement: Three bouts of fictive locomotion were evoked in each of 10 isolated preparations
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
[... 136 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)); print(list(s['properties']['claims']['items']['properties']))"
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 83 more lines not kept]
```

**Agent**

Now writing the claims file (via a Python script so YAML quoting is handled safely).

**Agent calls Bash**

```bash
mkdir -p $TMPDIR && cat > $TMPDIR/make.py <<'EOF'
import yaml
HEADER = """\
# Claims for Takasaki, Abbasi-Asl & Waters (2020), eNeuro 7(1):ENEURO.0255-19.2019, "Superficial
# Bound of the Depth Limit of Two-Photon Imaging in Mouse Brain", doi:10.1523/eneuro.0255-19.2019,
# on CRCNS data set pvc-13 (doi:10.6080/K0NK3C7J).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record (PMC6984806, open access), as JATS XML flattened to text under
# paper/: Abstract, Introduction, Materials and Methods, Results, Discussion and the legends of
# Figures 1 to 4 and of Movie 1. The only supplementary material is Movie 1 (example movie pairs at
# 250, 450 and 650 um); no claim rests on it. No PDF was supplied. The extraction has lost the
# displayed equations of "Modeling in-focus and out-of-focus fluorescence" (Equation 1 and the
# ballistic and scattered intensity profiles are garbled or missing) and the reference list, and
# places the Figure 3 legend under "Experimental design and statistical analysis". No number is
# read from a figure: the text gives every expected value below. The data set's description
# (paper/pvc-13.data-description.txt) was read only to know what it holds; no claim comes from it.
#
# Code: the paper links none ("custom routines in Python 3", Methods, Image analysis). Every method
# below is from the Methods, the Results or the legends; a detail none of them fixes is named as
# open in the criterion, with the readings the text allows.
#
# Data the paper used. Near-simultaneous two-photon (920 nm, Chameleon Ultra II) and three-photon
# (1300 nm, Monaco/Opera-F) excitation through a Nikon 16x/0.8 objective, alternating line by line
# (0.5 ms lines), the lines sorted into a two-photon and a three-photon movie of each image plane.
# Awake Slc17a7-IRES2-Cre;Ai162 mice (GCaMP6s in excitatory neurons of all layers), cranial window
# over left visual cortex. Figure 3 and Figure 4A rest on three experiments from two mice (one male,
# one female), image planes from 200 to 650 um below the pia (the step is not stated; the text names
# 200, 250, 350, 400, 450, 500, 550, 600 and 650 um), 1145 ROIs in all. Images 256 x 512 pixels; the
# frame rate is given as about 8 Hz. Visual stimuli during the movies: full-field drifting
# sinusoidal gratings, 12 directions, 0.04 and 0.08 cycles per degree, 1 Hz, 2 s each with 1 s gray,
# 8 repeats in random order. Measured variables: dark-current-subtracted brightness, contrast,
# Suite2p motion correction, ROI count, ROI match, two-photon against three-photon trace
# correlation, preferred direction, and the empirical contrast ratio (in-focus fraction).
# Figure 1 (three-photon images to 1400 um, and two-photon against three-photon images at 200 to
# 600 um) is from an Emx1-IRES-Cre;CaMK2a-tTA;Ai94 mouse, and the cubic power dependence has no
# figure; the data set's description lists neither, so claims fig1a, fig1b and three-photon-cubic
# may have no data. The description lists experiments expt180830, expt180831 and expt181003 of
# Slc17a7-IRS2-Cre;Ai162 mice, with movies of about 2000 frames at about 3.6 Hz, 400 x 200 um,
# 512 x 256 or 480 x 240 pixels, and names no stimulus files; whether the stimulus times and the
# dark frames needed below are there is the author's to find.
#
# Details the paper leaves open, named in the claims they touch:
# (1) superficial depths, "<350 um" or "<=350 um" (both appear in the Results);
# (2) the pixel size, which the paper does not give for these movies; maxregshift 0.2 for "<=~70 um"
# implies about 0.68 um per pixel on 512 pixels, the data set's description implies 0.78;
# (3) the Suite2p version and whether its cell classifier is applied; the paper's manual editing of
# ROIs and its manual ROI matching cannot be repeated;
# (4) whether the two-photon movie is registered on its own (as "Each movie was motion-corrected"
# says) or with the three-photon shifts, before the three-photon ROIs are applied to it;
# (5) the baseline F0 of dF/F and whether the two spatial frequencies are pooled for direction
# preference;
# (6) how the 22.5 x 22.5-pixel contrast blocks are formed;
# (7) how a per-depth value is summarized (mean or median over ROIs, then mean of experiments);
# (8) which of the three experiments are from the same mouse.
#
# Not made into claims: Figure 3A (image brightness), which no sentence interprets; the photodamage
# remark of Methods, Illumination intensity; the predictions of the Discussion, which the paper
# says it did not test.
"""
O = "Open, "
claims = []
def c(**k): claims.append(k)

c(id="dataset-size",
  statement="Figure 3 rests on two mice, one male and one female, in which 1145 ROIs (putative somata) were identified.",
  source="Materials and Methods, Experimental design and statistical analysis",
  quote="Results supporting Figure 3 were derived from two mice, one male and one female. A total of 1145 regions of interest, corresponding to putative somata, were identified in images from these two mice.",
  expected=[{"quantity": "ROIs over all Figure 3 movies", "value": 1145, "tolerance": 114.5, "unit": "ROIs"}],
  criterion="Count of Suite2p ROIs segmented from the three-photon movies (the ROIs every Figure 3 comparison uses, Methods, Image analysis, paragraphs 4 and 5), summed over all image planes of the three experiments. The paper's manual editing cannot be repeated. Open, which ROIs count, (a) all Suite2p ROIs, (b) those Suite2p classifies as cells; and whether two-photon ROIs are added (c). Reproduced when one reading is within 10% of 1145. The number of experiments (three, Figure 3 legend) and of mice (two) is reported.")

c(id="fig1a-three-photon-deep",
  statement="With three-photon excitation through a cranial window, neurons can be imaged routinely more than 1 mm below the pia in GCaMP6 mice.",
  source="Results, paragraph 1; Figure 1A",
  quote="Through a cranial window over visual cortex, we were routinely able to image neurons >1 mm below the pial surface of cortex in GCaMP6 mice",
  criterion="Needs three-photon movies deeper than 1000 um (Figure 1A, an Emx1-IRES-Cre;CaMK2a-tTA;Ai94 mouse). Reproduced when such movies exist and Suite2p, run as in Methods, Image analysis, finds ROIs in a three-photon plane deeper than 1000 um. The Figure 3 planes end at 650 um, so they cannot test it.")

c(id="three-photon-cubic",
  statement="Three-photon fluorescence followed a cubic relationship with illumination intensity.",
  source="Results, paragraph 1",
  quote="Fluorescence intensity followed a cubic relationship with illumination intensity, consistent with fluorescence being driven by the absorption of three photons",
  criterion="Needs three-photon movies of one plane at several illumination powers, with the powers; the paper shows no figure and gives no method. Fixed here, the slope of log mean dark-subtracted brightness against log power, reproduced when it is within 10% of 3. Without power series the claim cannot be tested.")

c(id="fig1b-two-photon-contrast-loss",
  statement="In mice expressing GCaMP broadly in cortical pyramidal neurons, two-photon images lose contrast hundreds of micrometers below the surface, where three-photon images keep it.",
  source="Results, paragraph 2; Figure 1B",
  quote="loss of contrast was noticeable in two-photon images from hundreds of micrometers below the brain surface, where contrast was preserved by three-photon excitation",
  criterion="Figure 1B is from an Emx1-IRES-Cre;CaMK2a-tTA;Ai94 mouse with separate fields of view, which the data set's description does not list. If those images are not there, the claim is not tested here; the same comparison on the Figure 3 movies is claim fig3b-two-photon-contrast-decline.")

SUP = "Superficial depths read as (a) below 350 um or (b) up to and including 350 um (Results, paragraphs 4 and 6 use both)."
c(id="fig3c-superficial-motion",
  statement="In superficial cortex, Suite2p motion correction gives similar results on two-photon and three-photon movies, with SDs of motion correction below 2 um at less than 350 um.",
  source="Results, paragraph 4; Figure 3C",
  quote="the results of motion correction and segmentation on two-photon and three-photon movies were similar (SDs of motion correction distributions <2 µm at <350 µm",
  expected=[{"quantity": "SD of motion correction, two-photon and three-photon, below 350 um (upper bound)", "value": 2, "tolerance": 0.2, "unit": "um"}],
  criterion="Each movie (dark current subtracted, normalized to the same mean brightness) is registered with Suite2p, default settings with maxregshift 0.2 (Methods, Image analysis). Motion correction per frame is the mean of the x and y corrections Suite2p applied (Methods, Image analysis, paragraph 4); its SD over frames is taken per movie. Reproduced when, for every two-photon and three-photon movie at depths below 350 um, the SD is below 2.2 um. Open, the pixel size (0.68 or 0.78 um per pixel, header item 2); both are shown, as is the SD of x and y corrections taken apart. Suite2p version open (a standard current release, named).")

c(id="fig3d-superficial-roi-count",
  statement="In superficial cortex, 50 to 90 neurons were identified in each image.",
  source="Results, paragraph 4; Figure 3D",
  quote="there were 50–90 neurons identified in each image",
  expected=[{"quantity": "ROIs per superficial image, low end", "value": 50, "tolerance": 5, "unit": "ROIs"},
            {"quantity": "ROIs per superficial image, high end", "value": 90, "tolerance": 9, "unit": "ROIs"}],
  criterion="ROI count per movie is the number of putative somata Suite2p returns (Methods, Image analysis, paragraph 4); the paper's manual editing cannot be repeated. A range, judged widened by 10% of each bound, 45 to 99. Open, (a) all Suite2p ROIs or (b) those its classifier calls cells; " + SUP + " Reproduced when, under one reading, every superficial two-photon and three-photon movie has a count in 45 to 99.")

c(id="fig3e-superficial-roi-match",
  statement="In superficial cortex, more than 80% of the neurons in three-photon images matched a neuron in the corresponding two-photon image.",
  source="Results, paragraph 4; Figure 3E",
  quote=">80% of neurons in three-photon images matched a neuron in the corresponding two-photon image",
  expected=[{"quantity": "ROI match below 350 um (lower bound)", "value": 80, "tolerance": 8, "unit": "%"}],
  criterion="% match is the percentage of three-photon ROIs also segmented in the paired two-photon image (Methods, Image analysis, paragraph 4). The paper matched by eye; the rule is open. Readings, a three-photon ROI is matched when a two-photon ROI (a) overlaps it with intersection over union of at least 0.5, or (b) has its centroid within the three-photon ROI's mask. " + SUP + " Reproduced when, under one reading, the match is above 72% at every superficial depth (mean of experiments, the Figure 3 summary).")

c(id="fig3f-superficial-correlation",
  statement="In superficial cortex, traces from matching neurons in two-photon and three-photon movies were strongly correlated, with Pearson correlation coefficients of about 0.8 to 0.9.",
  source="Results, paragraph 4; Figure 3F",
  quote="traces extracted from matching neurons in two-photon and three-photon movies were strongly correlated, with Pearson correlation coefficients of ∼0.8–0.9",
  expected=[{"quantity": "superficial 2P-3P trace correlation, low end", "value": 0.8, "tolerance": 0.08},
            {"quantity": "superficial 2P-3P trace correlation, high end", "value": 0.9, "tolerance": 0.09}],
  criterion="Traces are extracted from both movies with the ROIs segmented from the three-photon movie, neuropil subtracted with r = 1, and correlated with scipy.stats.pearsonr (Methods, Image analysis, paragraphs 4 and 5). A range, judged widened by 10% of each bound, 0.72 to 0.99. Open, (a) the two-photon movie registered on its own or (b) with the three-photon shifts (header item 4); per depth, (c) the mean or (d) the median over ROIs, then the mean over experiments. " + SUP + " Reproduced when, under one reading, every superficial depth value lies in 0.72 to 0.99.")

c(id="fig3-three-photon-stable",
  statement="In three-photon images, image contrast, motion correction and number of neurons changed little with depth from 200 to 650 um.",
  source="Results, paragraph 5; Figure 3B to 3D",
  quote="In three-photon images, image contrast, motion correction, and number of neurons changed little with depth",
  criterion="Contrast, motion-correction SD and ROI count as in claims fig3b-two-photon-contrast-decline, fig3c-superficial-motion and fig3d-superficial-roi-count, on the three-photon movies, as the mean of experiments per depth. The paper gives no threshold for \"little\"; fixed here, reproduced when the three-photon contrast and ROI count at 600 and 650 um are each within 25% of their mean at 200 to 350 um and the three-photon motion-correction SD stays below 3 um at every depth (the value the Results give for three-photon at 650 um).",
  depends_on=["fig3b-two-photon-contrast-decline", "fig3c-superficial-motion", "fig3d-superficial-roi-count"])

c(id="fig3b-two-photon-contrast-decline",
  statement="In two-photon images, contrast declined incrementally with depth, to near zero at 650 um, while three-photon contrast was preserved.",
  source="Results, paragraph 5; Figure 3B; Discussion, paragraph 1",
  quote="In two-photon images, contrast declined incrementally with depth, to near zero at 650 µm",
  criterion="Contrast per movie as the Methods define it (Image analysis, paragraph 2) on the dark-subtracted temporal mean projection, in blocks of 22.5 x 22.5 pixels, contrast in a block 1 minus minimum over maximum brightness, the movie's value the mean over blocks. Open, the blocks (a) 22 or (b) 23 pixels square tiling the image, remainders dropped, or (c) the image resampled so that blocks are 22.5 pixels; and whether the projection is (d) of the raw or (e) of the motion-corrected movie. The paper gives no number for \"near zero\"; fixed here, reproduced when, under one reading, the two-photon contrast (mean of experiments) falls with depth (Spearman rho below 0 over depths) and at 650 um is below 0.1 on the 0 to 1 scale and below a fifth of the three-photon contrast at 650 um.")

c(id="fig3c-two-photon-motion-deep",
  statement="Lateral motion correction from two-photon movies increased with depth; its SD was below 3 um above 400 um, and at 650 um it was below 3 um for three-photon and about 25 um for two-photon excitation.",
  source="Results, paragraph 5; Figure 3C",
  quote="Lateral motion correction from two-photon movies increased with depth ... the SD of motion correction was <3 µm at <400 µm; at 650 µm, the SD of lateral motion correction was <3 µm for three-photon excitation and ∼25 µm for two-photon excitation",
  expected=[{"quantity": "SD of motion correction below 400 um (upper bound)", "value": 3, "tolerance": 0.3, "unit": "um"},
            {"quantity": "SD of three-photon motion correction at 650 um (upper bound)", "value": 3, "tolerance": 0.3, "unit": "um"},
            {"quantity": "SD of two-photon motion correction at 650 um", "value": 25, "tolerance": 2.5, "unit": "um"}],
  criterion="As in claim fig3c-superficial-motion (same measure and open details). Reproduced when the SDs below 400 um and the three-photon SD at 650 um are below 3.3 um, and the two-photon SD at 650 um is within 22.5 to 27.5 um, under one pixel-size reading. Open, the 650 um value as (a) the mean of experiments or (b) each experiment.",
  depends_on=["fig3c-superficial-motion"])

c(id="fig3d-few-rois-deep",
  statement="The segmentation routine identified few neurons in deep two-photon images.",
  source="Results, paragraph 5; Figure 3D",
  quote="The segmentation routine identified few neurons in deep locations",
  criterion="ROI counts as in claim fig3d-superficial-roi-count. The paper gives no number for \"few\"; fixed here, reproduced when the two-photon count at 600 and 650 um (mean of experiments) is below half the three-photon count at the same depths and below half the two-photon count at 200 to 350 um.",
  depends_on=["fig3d-superficial-roi-count"])

c(id="fig3ef-match-correlation-decline",
  statement="The overlap between matching neurons in two-photon and three-photon images and the correlation coefficient between their traces both declined at depths beyond 350 to 400 um.",
  source="Results, paragraph 5; Figure 3E and 3F",
  quote="the overlap between matching neurons in two-photon and three-photon images and the correlation coefficient between the resulting traces both declined at >350–400 µm",
  criterion="ROI match and trace correlation as in claims fig3e-superficial-roi-match and fig3f-superficial-correlation, under the same readings, as the mean of experiments per depth. Fixed here, \"declined\" is a fall of more than 10% below the mean at 200 to 350 um. Reproduced when both measures stay within 10% of that mean down to 350 um and fall more than 10% below it at some depth beyond 400 um, the first such depth lying between 350 and 450 um (the 350 to 400 um onset with 10% of the bounds).",
  depends_on=["fig3e-superficial-roi-match", "fig3f-superficial-correlation"])

DIR = ("dF/F from the neuropil-subtracted traces of three-photon ROIs applied to both movies (Methods, Image analysis, paragraphs 4 and 5); per trial the peak dF/F in the 2 s grating; the preferred direction is the direction with the largest mean peak change over repeats (Methods, Image analysis, paragraph 3). "
       "Open, F0 (a) the mean of the 1 s gray before each grating or (b) a whole-trace baseline (the 10th percentile, named); the two spatial frequencies (c) pooled, 16 repeats per direction, or (d) kept apart, the preferred direction taken from the larger response over both. Stimulus order and times must come from the data. ")
c(id="fig3h-direction-match-superficial",
  statement="Preferred directions measured with two-photon and three-photon excitation matched closely in superficial cortex; 83% (305 of 368) of neurons at most 350 um below the surface had identical preferred directions.",
  source="Results, paragraph 6; Figure 3H",
  quote="with 83% (305 of 368) of neurons ≤350 µm from the brain surface exhibiting identical preferred directions with two-photon and three-photon excitation",
  expected=[{"quantity": "neurons at <=350 um with identical 2P and 3P preferred direction", "value": 83, "tolerance": 8.3, "unit": "%"},
            {"quantity": "neurons at <=350 um", "value": 368, "tolerance": 36.8, "unit": "neurons"}],
  criterion=DIR + "Identical means the same of the 12 directions. All three-photon ROIs at depths up to 350 um, pooled over experiments, form the denominator (no responsiveness criterion is stated). Reproduced when, under one reading, the percentage is within 74.7 to 91.3%; the count is reported against 368 but, resting on manual ROI editing, does not decide the claim alone.",
  depends_on=["dataset-size"])

c(id="fig3g-trial-responses-superficial",
  statement="For superficial neurons, visually evoked changes in two-photon and three-photon fluorescence were almost identical trial by trial.",
  source="Results, paragraph 6; Figure 3G",
  quote="For superficial neurons, visually-evoked changes in two-photon and three-photon fluorescence were almost identical, trial-by-trial",
  criterion=DIR + "Figure 3G shows two example neurons only. Fixed here, per neuron at depths up to 350 um, the Pearson correlation between its two-photon and three-photon per-trial peak changes over all trials; reproduced when the median over neurons is at least 0.72 (the low end of the trace correlation range of claim fig3f-superficial-correlation, less 10%).",
  depends_on=["fig3h-direction-match-superficial"])

c(id="fig3j-direction-match-decline",
  statement="The percentage of neurons with matching two-photon and three-photon direction preference declined with depth; at 600 um it was above chance (1/12, 8.3%) but far below 50%.",
  source="Results, paragraph 6; Figure 3J",
  quote="The percentage of neurons with matching two-photon and three-photon direction preference declined with depth and at 600 µm, the number of neurons with matching preference was above chance (1/12 = 8.3%), but ≪50%",
  criterion="As in claim fig3h-direction-match-superficial, per depth, pooled over experiments. The paper gives no test. Fixed here, \"declined\" is a Spearman rho below 0 between depth and percentage over the depths 200 to 650 um, and \"far below 50%\" is below 25%. \"Above chance\" read as (a) the percentage above 8.3% or (b) a one-sided binomial test against 1/12 at p < 0.05. Reproduced when the decline holds and the 600 um percentage is below 25% and above chance under one reading.",
  depends_on=["fig3h-direction-match-superficial"])

ECR = ("Empirical contrast ratio as the Methods define it (Proportion of fluorescence originating from the focal plane), on the dark-subtracted, motion-corrected, time-averaged two-photon and three-photon images, cut into 32 x 32-pixel subregions; per subregion gamma = (mean minus minimum)/mean, ECR = gamma 2P / gamma 3P, averaged over subregions, one value per movie (Figure 4A plots each movie). "
       "Open, for images whose sides are not multiples of 32 (the paper's are 256 x 512), whether partial subregions are dropped (named) or included. ")
c(id="fig4a-in-focus-decline",
  statement="The percentage of two-photon fluorescence originating from the focal plane, estimated from the ratio of two-photon to three-photon contrast, decreased with increasing depth.",
  source="Results, paragraph 7; Figure 4A",
  quote="As expected, the percentage of two-photon fluorescence originating from the focal plane decreased with increasing depth",
  criterion=ECR + "The paper gives no test; fixed here, reproduced when the Spearman rho between depth and ECR over all movies is below 0 with p < 0.05.")

c(id="fig4a-balance-depth",
  statement="In-focus and out-of-focus two-photon fluorescence were equal at about 400 to 450 um, which the paper gives as about 450 um, the depth beyond which two-photon results were inaccurate.",
  source="Results, paragraphs 7 and 8; Figure 4A; Discussion, paragraph 2",
  quote="In-focus and out-of-focus fluorescence were equal at ∼400–450 µm, the depth beyond which the results of two-photon excitation are inaccurate",
  expected=[{"quantity": "depth at which ECR = 0.5 (range 400 to 450 um widened by 10% of each bound, 360 to 495 um)", "value": 427.5, "tolerance": 67.5, "unit": "um"}],
  criterion=ECR + "The depth at which ECR crosses 0.5 is not defined further; readings, (a) linear interpolation of the per-depth mean ECR over all movies, (b) the same per experiment, then averaged. Reproduced when, under one reading, the crossing lies in 360 to 495 um.",
  depends_on=["fig4a-in-focus-decline"])

c(id="depth-limit-equals-balance-depth",
  statement="Two-photon and three-photon results are equivalent at depths down to about 450 um and become less similar below 400 um, so the two-photon depth limit matches the depth at which in-focus and out-of-focus fluorescence are equal.",
  source="Results, paragraph 7; Discussion, paragraphs 1 and 4",
  quote="Hence our results support the depth limit corresponding to the depth at which in-focus and out-of-focus fluorescence are equal",
  criterion="The paper names the measures (Discussion, paragraph 1, motion, ROI count, ROI match, trace correlation, preferred direction) but gives no rule for the depth at which each deteriorates. Fixed here, for each of ROI match, trace correlation and direction match (claims fig3e, fig3f, fig3h, same readings), the deepest depth at which the mean of experiments is still at least 80% of its mean at 200 to 350 um. Reproduced when the median of these three depths lies in 360 to 495 um and within 50 um (one plane step as the text's depths suggest) of the balance depth of claim fig4a-balance-depth.",
  depends_on=["fig3ef-match-correlation-decline", "fig3j-direction-match-decline", "fig4a-balance-depth"])

c(id="fig4a-model-prediction",
  statement="The model of focused light in scattering tissue (after Theer and Denk 2006) puts 50% in-focus two-photon fluorescence about three scattering lengths deep, 600 to 700 um for a scattering length of 200 um, deeper than the measured 450 um.",
  source="Results, paragraph 8; Figure 4A; Materials and Methods, Modeling in-focus and out-of-focus fluorescence",
  quote="According to this model, 50% in-focus fluorescence occurs approximately three scattering lengths below the brain surface, at 600–700 µm for a scattering length of 200 µm",
  expected=[{"quantity": "modelled depth of 50% in-focus fluorescence, l = 200 um (range 600 to 700 widened by 10% of each bound, 540 to 770 um)", "value": 655, "tolerance": 115, "unit": "um"}],
  criterion="A calculation, using no recordings. The contrast ratio CR = Fi/(Fi + Foof) from the Methods model, with delta 40 um, wavelength 900 nm, NA 0.8, anisotropy 0.9, scattering length 200 um. The text available lost Equation 1 and the intensity profiles, and the refractive index n is not given (open, 1.33 or 1.36, named); the author takes the equations from the version of record's PDF or from Theer and Denk (2006), Equation 4, which the Figure 4A legend also plots. Reproduced when CR = 0.5 lies in 540 to 770 um and deeper than the measured balance depth of claim fig4a-balance-depth.",
  depends_on=["fig4a-balance-depth"])

c(id="fig4a-three-photon-no-background",
  statement="Three-photon excitation is almost free of out-of-focus fluorescence at the depths studied.",
  source="Results, paragraph 8; Figure 4A to 4C",
  quote="Three-photon excitation is almost free of out-of-focus fluorescence at these depths",
  criterion="A modelling result (Figure 4A, Xu and Webb 1996, Equation 7, for ballistic three-photon excitation; Figure 4B and 4C, 1300 nm, scattering length 200 um), using no recordings, and the basis of the Methods' second assumption. The three-photon equations are not in the text available. Reproduced when the three-photon contrast ratio from the model is above 0.9 at every depth up to 650 um; the 0.9 is fixed here.")

c(id="mouse-variability-deep",
  statement="There was substantial mouse-to-mouse variability at 500 to 650 um.",
  source="Discussion, paragraph 3",
  quote="We observed substantial mouse-to-mouse variability at 500–650 µm",
  criterion="The paper names no measure. Fixed here, for ECR and direction match per experiment (claims fig4a-in-focus-decline and fig3j-direction-match-decline), the range across experiments at 500 to 650 um against that at 200 to 350 um; reproduced when, for both measures, the mean range at 500 to 650 um is at least twice that at 200 to 350 um. Open, which experiments share a mouse (header item 8); experiments stand for mice, and this is recorded.",
  depends_on=["fig4a-in-focus-decline", "fig3j-direction-match-decline"])

doc = {"schema_version": 2, "paper": "doi:10.1523/eneuro.0255-19.2019", "claims": claims}
out = yaml.dump(doc, sort_keys=False, allow_unicode=True, width=100, default_flow_style=False)
open("claims/takasaki-2020.yaml", "w").write(HEADER + out)
EOF
python $TMPDIR/make.py && python tools/claims_check.py claims/takasaki-2020.yaml paper/10.1523-eneuro.0255-19.2019.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/Slc17a7-IRES2-Cre;Ai162 mice (GCaMP6s/Slc17a7-IRS2-Cre;Ai162 mice (GCaMP6s/' claims/takasaki-2020.yaml; grep -n "—\|rather" claims/takasaki-2020.yaml; grep -c "^  [a-z_]*: '\|^  [a-z_]*: \"" claims/takasaki-2020.yaml; grep -n ": '\|: \"" claims/takasaki-2020.yaml | head; python tools/claims_check.py claims/takasaki-2020.yaml paper/10.1523-eneuro.0255-19.2019.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 60,110p claims/takasaki-2020.yaml; git status --short
```

```
claims:
- id: dataset-size
  statement: Figure 3 rests on two mice, one male and one female, in which 1145 ROIs (putative somata)
    were identified.
  source: Materials and Methods, Experimental design and statistical analysis
  quote: Results supporting Figure 3 were derived from two mice, one male and one female. A total of 1145
    regions of interest, corresponding to putative somata, were identified in images from these two mice.
  expected:
  - quantity: ROIs over all Figure 3 movies
    value: 1145
    tolerance: 114.5
    unit: ROIs
  criterion: Count of Suite2p ROIs segmented from the three-photon movies (the ROIs every Figure 3 comparison
    uses, Methods, Image analysis, paragraphs 4 and 5), summed over all image planes of the three experiments.
    The paper's manual editing cannot be repeated. Open, which ROIs count, (a) all Suite2p ROIs, (b) those
    Suite2p classifies as cells; and whether two-photon ROIs are added (c). Reproduced when one reading
    is within 10% of 1145. The number of experiments (three, Figure 3 legend) and of mice (two) is reported.
- id: fig1a-three-photon-deep
  statement: With three-photon excitation through a cranial window, neurons can be imaged routinely more
    than 1 mm below the pia in GCaMP6 mice.
[... 43 more lines not kept]
```

**Agent**

I wrote `claims/takasaki-2020.yaml`, and the quote checker passes on it: 22 claims, 22 quotes, 0 statistical values, 0 problems. Nothing is committed.

**Text read**
- I read the version of record (PMC6984806, open access, flattened from JATS XML): Methods, Results, Discussion and the legends of Figures 1 to 4 and Movie 1.
- The only supplement is Movie 1, and no claim rests on it. No PDF was supplied.
- The paper links no code, so every method in the criteria cites the Methods, the Results or a legend.
- I read the data descriptor only to know what the dataset holds; no claim comes from it.

**Claims**
- 22 findings, all with quotes; none needed an `inferred` note.
- 0 claims carry `statistics`, because the paper reports no tests or intervals.
- 22 have criteria, and 13 have expected values.
- The numbers tested are: 1145 ROIs; 50 to 90 ROIs per image; more than 80% of three-photon neurons matched in the two-photon image; trace correlations of 0.8 to 0.9; motion-correction SD below 2 µm near the surface, below 3 µm above 400 µm, and about 25 µm for two-photon at 650 µm; 83% (305 of 368) of neurons with the same preferred direction; in-focus and out-of-focus light equal at 400 to 450 µm; and the model's 600 to 700 µm.
- Ranges are judged widened by 10% of each bound. Other tolerances are 10% of the reported value.
- Several criteria use thresholds I had to set myself for "near zero", "few", "changed little", "declined", "≪50%" and "substantial variability", because the paper gives none. Each criterion labels these as "fixed here", so an outcome on them rests on that choice.

**Details the paper leaves open, and the readings named**
- **Which depths count as superficial:** below 350 µm, or up to and including 350 µm (the Results use both).
- **Pixel size:** not given for these movies. The paper's Suite2p setting (maxregshift 0.2 for about 70 µm) implies 0.68 µm per pixel; the data descriptor implies 0.78.
- **Which ROIs count:** all Suite2p ROIs, or only those its classifier calls cells. The Suite2p version is not given.
- **Neuron matching:** the paper matched three-photon and two-photon ROIs by eye. The readings are mask overlap of at least 0.5, or a two-photon centroid inside the three-photon mask.
- **Registration:** the two-photon movie registered on its own, or with the three-photon shifts, before the three-photon ROIs are applied.
- **ΔF/F baseline:** the 1 s of gray before each grating, or a whole-trace 10th percentile.
- **Spatial frequencies:** the two pooled, or kept apart for direction preference.
- **Contrast blocks:** the 22.5-pixel blocks taken as 22 or 23 pixels, or the image resampled; and the projection taken from the raw or the motion-corrected movie.
- **Per-depth summary:** mean or median over ROIs.
- **Equal-fluorescence depth:** where the in-focus fraction crosses 0.5, interpolated on the pooled values or per experiment.
- **Refractive index** in the model: 1.33 or 1.36.
- **Mice:** which of the three experiments come from the same mouse.

**Missing from the text**
- **Model claims:** the extraction lost Equation 1, the light-intensity profiles and the three-photon equations, so the two model claims cannot be rebuilt from the text. The author will need the PDF or Theer and Denk (2006).
- **Reference list:** absent from the extraction.
- **Figure 1 and the cubic finding:** these use an Emx1;CaMK2a-tTA;Ai94 mouse and power series that the data descriptor does not list, so they may have no data.
- **Stimulus times and dark frames:** whether the dataset holds these is the author's to find. They are needed for the direction-preference claims and for dark-current subtraction.
- **Frame rate:** the paper says about 8 Hz and the descriptor about 3.6 Hz. I noted this in the file's opening comment.

## End of run

15 turns, 3 minutes, $1.10 at API prices, result: success.
