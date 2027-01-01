# mascalchi-2018 · claims · run 52878597748

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls . paper claims | head -60; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0200258.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper; wc docs/protocol.md claims/fouke-2025.yaml tools/claims_check.py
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

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 330
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 310 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; cd paper; file *.doc; which antiword catdoc libreoffice soffice; strings -n 6 *.doc | head -80; strings -el -n 6 *.doc | head -60
```

```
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
      "required": [
[... 406 more lines not kept]
```

**Agent calls Bash**

```bash
ls papers targets queue questions | head -40; grep -rl "ds001378\|mascalchi-2018" papers targets queue questions docs summaries claims 2>/dev/null | head
```

```
ls: cannot access 'papers': No such file or directory
ls: cannot access 'targets': No such file or directory
ls: cannot access 'queue': No such file or directory
ls: cannot access 'questions': No such file or directory
```

**Agent**

The earlier `cd` left me in `paper/`, so I'm going back to the repo root to check the registry's record of this paper and a recent paper-first claims file.

**Agent calls Bash**

```bash
cd  && cat papers/datasets/mascalchi-2018.yaml; grep -n -B2 -A8 "mascalchi-2018" papers/keys.yaml | head -40; grep -rl "ds001378" --include=*.yaml --include=*.md --include=*.json . --exclude-dir=node_modules | head; grep -L "^dataset:" claims/*.yaml | head -5; ls claims/mascalchi* ; f=$(grep -L "^dataset:" claims/*.yaml | head -1); head -60 $f
```

**Agent calls Bash**

```bash
cd  && curl -sS -m 30 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{dataset(id:\"ds001378\"){latestSnapshot{tag description{Name Authors ReferencesAndLinks DatasetDOI} readme}}}"}'
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0200258
title: Histogram analysis of DTI-derived indices reveals pontocerebellar degeneration and its progression
  in SCA2
datasets:
- archive: openneuro
  id: ds001378
  relation: primary
558-  10.1371/journal.pone.0195309: moriguchi-2018
559-  10.1371/journal.pone.0196503: tso-2018
560:  10.1371/journal.pone.0200258: mascalchi-2018
561-  10.1371/journal.pone.0202125: jager-2018
562-  10.1371/journal.pone.0210941: martinez-conde-2019
563-  10.1371/journal.pone.0214364: novak-2019
564-  10.1371/journal.pone.0218133: bayles-2019
565-  10.1371/journal.pone.0231517: ihmig-2020
566-  10.1371/journal.pone.0232155: rocha-2020
567-  10.1371/journal.pone.0234695: maffei-2020
568-  10.1371/journal.pone.0255894: garavaglia-2021
[... 73 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

The dataset's description confirms it holds the T1 and DTI scans. The figures may settle some details, so I'll read Figures 1 to 3 on the publisher's site before writing.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/figs && for i in 1 2 3; do curl -sSL -m 60 -o $TMPDIR/figs/g$i.png "https://journals.plos.org/plosone/article/figure/image?size=large&id=10.1371/journal.pone.0200258.g00$i"; done; file $TMPDIR/figs/*; echo $TMPDIR
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/g3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/mascalchi-2018.yaml <<'EOF'
# Claims for Mascalchi et al. (2018), "Histogram analysis of DTI-derived indices reveals
# pontocerebellar degeneration and its progression in SCA2", PLOS ONE, doi:10.1371/journal.pone.0200258.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC6042729, JATS flattened to text), with
# the Methods, Table 1 and the legends, and the supplement S1 Appendix (gray and white matter
# segmentation). No PDF was supplied, so Figures 1, 2 and 3 were read as images on the publisher's
# site. S1 Fig (an example segmentation in one patient) was not supplied and not seen; no claim
# rests on it. The dataset was not looked at beyond its title and description on OpenNeuro
# ("SCA2 Diffusion Tensor Imaging", which repeats the subjects and the MRI protocol).
#
# Code: the paper links no code. It names FreeSurfer 5.3, FSL 5.0.8, CAMINO, DTI-TK 2.3.1 and
# "in-house Bash shell scripts", which are not shared. Nothing below is settled by code.
#
# Data the paper used
# - 9 patients with genetically determined SCA2 (3 women, 6 men; 48.7 +/- 12.9 years) and 16 healthy
#   controls (7 women, 9 men; 50.3 +/- 18.8 years).
# - Each examined twice on one 1.5 T Philips Intera, patients 3.6 +/- 0.7 years apart (range 2.2 to
#   4.0), controls 3.3 +/- 1.0 years apart (range 1.9 to 4.7). So 50 sessions.
# - Each session: sagittal 3D T1 (1 mm slices, 160 slices) and axial diffusion-weighted EPI
#   (128 x 128, 50 slices of 3 mm, 15 directions at b = 1000 s/mm2 and a b = 0 image, 3 excitations).
# - Clinical data, patients only: number of triplets in the longer allele (40.6 +/- 1.4), disease
#   duration at baseline (12.8 +/- 7.3 years), IACRS (17.2 +/- 4.3 at baseline, 21.3 +/- 6.1 at
#   follow-up) and ICARS (39.7 +/- 14.3, then 44.3 +/- 14.5).
# - The rates of change need each subject's own time between the two examinations.
# All of these are the paper's own recordings; the paper uses no outside data.
#
# Shared methods, cited by the criteria as M1 to M7. A detail marked "open" is fixed by neither the
# text, the legends, the figures nor the supplement. For each, the first reading is the main one;
# the others are run one at a time, with everything else at its main reading.
#
# M1 Regions (Methods, Gray and white matter segmentation; S1 Appendix; Figure 1). FreeSurfer 5.3 on
#    the T1 image. Cerebrum is the union of the cerebral GM and WM masks; brainstem-cerebellum is the
#    union of the GM and WM masks of brainstem and cerebellum. Surfaces were inspected and corrected
#    by hand, and brainstem and cerebellum were edited by hand (S1 Appendix); the edits are not
#    described well enough to repeat, so an automatic segmentation is a deviation to record.
#    Open: which labels make up cerebral GM. Readings: (a) cortex, cerebral WM and the deep gray
#    nuclei, as S1 Appendix speaks of "subcortical WM and deep GM volumetric structures"; (b) cortex
#    and cerebral WM only. Ventricles are neither GM nor WM and are left out.
# M2 Diffusion processing (Methods, DTI processing). Head motion and eddy current correction with
#    FSL FDT by an affine transformation to the b0 image; BET; gradient directions rotated by the
#    rotational part of that transformation; tensor fit by RESTORE in CAMINO.
#    Open: the BET threshold and the noise level given to RESTORE. The paper prints neither. The
#    BET default is a standard choice. For RESTORE the readings are (a) a noise level estimated from
#    the subject's own images; (b) an ordinary linear or weighted fit, as a check that the
#    outlier rejection does not decide the outcome.
# M3 Indices (Methods, DTI processing). MD is the mean of the three eigenvalues (the paper says
#    proportional to the trace), FA the normalized standard deviation of the eigenvalues, AD the
#    largest eigenvalue, RD the mean of the other two, MO the mode of anisotropy, from -1 to 1.
#    Diffusivities are in 10^-3 mm2/s.
# M4 Regions to diffusion space (Methods, Histogram analysis, paragraph 1). Segmentations taken from
#    FreeSurfer space to native T1 space; the T1 image registered to the b0 image with FSL FLIRT,
#    12 degrees of freedom; that transformation applied to the segmentations.
#    Open: how the masks are interpolated. Readings: (a) nearest neighbour; (b) trilinear, kept
#    at 0.5 or more. The FLIRT cost function is not given; its default is a standard choice.
# M5 Histogram and its three metrics (Methods, Histogram analysis, paragraph 2; legend of Figure 3;
#    Figures 2 and 3). For each subject, session, region and index, the voxel counts are divided by
#    the total number of voxels in the region. Peak location is the most frequent value and peak
#    height the histogram's value there. The median is that of the data sample, so of the voxel
#    values, not of the bins.
#    Bins: the legend of Figure 3 gives widths of 0.05 x 10^-3 mm2/s for MD, AD and RD, 0.03 for FA
#    and 0.08 for MO. Their placement is read from Figures 2 and 3 and Table 1: bins centered on
#    equally spaced points that include both ends of 0 to 5 (MD, AD, RD), 0 to 1 (FA) and -1 to 1
#    (MO), the MO end bins being about half height. 100 points give the printed locations 0.71,
#    0.76, 0.81, 0.91, 0.96, 1.01 and 1.11; 34 points give 0.09, 0.12 and 0.18; 25 points give 0.92.
#    This is a reading of the printed values, not a statement of the paper. Values beyond the ends
#    are open; counting them in the end bins is a standard choice and cannot move a peak.
#    Open: whether voxels of the region with no diffusion value (zero, outside the brain mask) are
#    counted. Readings: (a) all voxels of the region, as "normalized over the total number of voxels"
#    says and as the bumps at FA = 0 and MO = 0 in the controls of Figure 3b suggest; (b) only voxels
#    with a tensor.
# M6 Group tests (Methods, Data analysis). Mann-Whitney test of SCA2 patients against controls, on
#    the baseline value or on the rate of change, which is the follow-up value minus the
#    baseline value, divided by the time to follow-up in years. "For each test, the Holm-Bonferroni
#    correction for multiple comparisons was applied (significance threshold of 0.05)". The paper
#    prints p < 0.001 for its significant results; the threshold that decides is 0.05 after
#    correction, and whether p < 0.001 is also met is reported.
#    Open: one-sided or two-sided. "Any difference" is read as two-sided. Exact or approximate
#    p-values are not stated; exact where there are no ties is a standard choice.
#    Open: the family of the correction. Readings: (a) the 30 comparisons of one analysis (5 indices,
#    3 metrics, 2 regions), baseline and rate of change apart; (b) the 15 comparisons of one region in
#    one analysis; (c) all 60 comparisons made with the Mann-Whitney test.
# M7 Standardised response mean (Methods, Data analysis). The paper names it (SRM) and gives no
#    formula. It is by its usual definition the mean change divided by the standard deviation of the
#    change, over the 9 patients. Open: the change used. Readings: (a) follow-up minus baseline;
#    (b) the rate of change per year. The sample standard deviation (n - 1) is a standard choice.
#
# Expected values and tolerances. Table 1 prints medians with the interquartile range in brackets.
# The tolerance is that printed range, the paper's own stated spread. For a peak location whose
# printed range is smaller than one histogram bin (0.05 x 10^-3 mm2/s, or 0.03 for FA), the tolerance
# is one bin, as a location is known no better than that. SRM values have no stated spread, so 10%.
schema_version: 2
paper: doi:10.1371/journal.pone.0200258
claims:
- id: baseline-bc-diffusivity-medians
  statement: At baseline, the median values of MD, AD and RD in the brainstem-cerebellum are higher
    in SCA2 patients (1.11, 1.30 and 1.03 x 10^-3 mm2/s) than in controls (0.80, 1.00 and 0.70).
  source: Results, paragraph on baseline differences (after Figure 3); Table 1, Brainstem-cerebellum
  quote: In particular, median values of MD/AD/RD and FA/MO were significantly (p<0.001) higher and
    lower, respectively, in SCA2 patients than controls
  statistics:
  - about: MD, AD and RD medians, each SCA2 against controls
    test: Mann Whitney test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 9 SCA2 patients and 16 controls
  expected:
  - {quantity: "MD median, controls", value: 0.80, tolerance: 0.03, unit: 10^-3 mm2/s}
  - {quantity: "MD median, SCA2", value: 1.11, tolerance: 0.12, unit: 10^-3 mm2/s}
  - {quantity: "AD median, controls", value: 1.00, tolerance: 0.05, unit: 10^-3 mm2/s}
  - {quantity: "AD median, SCA2", value: 1.30, tolerance: 0.12, unit: 10^-3 mm2/s}
  - {quantity: "RD median, controls", value: 0.70, tolerance: 0.03, unit: 10^-3 mm2/s}
  - {quantity: "RD median, SCA2", value: 1.03, tolerance: 0.11, unit: 10^-3 mm2/s}
  criterion: Regions, indices and medians as in M1 to M5, tests as in M6 (Methods, Data analysis).
    Each value is the median over the subjects of a group. Reproduced when, for all three
    indices, the corrected Mann-Whitney test has p < 0.05 with SCA2 higher and all six values are
    within tolerance. Partially reproduced when all three tests hold but a value is out of
    tolerance, or when one or two of the tests hold. The open details of M1, M2, M4, M5 and M6
    are run as listed there.
- id: baseline-bc-fa-median
  statement: At baseline, the median value of FA in the brainstem-cerebellum is lower in SCA2
    patients (0.14) than in controls (0.20).
  source: Results, paragraph on baseline differences (after Figure 3); Table 1, Brainstem-cerebellum
  quote: In particular, median values of MD/AD/RD and FA/MO were significantly (p<0.001) higher and
    lower, respectively, in SCA2 patients than controls
  statistics:
  - test: Mann Whitney test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 9 SCA2 patients and 16 controls
  expected:
  - {quantity: "FA median, controls", value: 0.20, tolerance: 0.02}
  - {quantity: "FA median, SCA2", value: 0.14, tolerance: 0.02}
  criterion: As for baseline-bc-diffusivity-medians (M1 to M6), for FA. Reproduced when the
    corrected Mann-Whitney test has p < 0.05 with SCA2 lower and both values are within
    tolerance; partially reproduced when only the test holds.
- id: baseline-bc-mo-median
  statement: At baseline, the median value of MO in the brainstem-cerebellum is lower in SCA2
    patients (0.19) than in controls (0.41).
  source: Results, paragraph on baseline differences (after Figure 3); Table 1, Brainstem-cerebellum
  quote: In particular, median values of MD/AD/RD and FA/MO were significantly (p<0.001) higher and
    lower, respectively, in SCA2 patients than controls
  statistics:
  - test: Mann Whitney test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 9 SCA2 patients and 16 controls
  expected:
  - {quantity: "MO median, controls", value: 0.41, tolerance: 0.11}
  - {quantity: "MO median, SCA2", value: 0.19, tolerance: 0.13}
  criterion: As for baseline-bc-diffusivity-medians (M1 to M6), for MO. Reproduced when the
    corrected Mann-Whitney test has p < 0.05 with SCA2 lower and both values are within
    tolerance; partially reproduced when only the test holds.
- id: baseline-bc-diffusivity-peak-locations
  statement: At baseline, the histogram peak locations of MD, AD and RD in the brainstem-cerebellum
    are at higher values in SCA2 patients (0.91, 1.11 and 0.81 x 10^-3 mm2/s) than in controls
    (0.71, 0.91 and 0.63).
  source: Results, paragraph on baseline differences (after Figure 3); Table 1, Brainstem-cerebellum;
    Figure 3b
  quote: Also, peak location values of MD/AD/RD and FA were significantly (p<0.001) higher and lower,
    respectively, in SCA2 patients than controls
  statistics:
  - about: MD, AD and RD peak locations, each SCA2 against controls
    test: Mann Whitney test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 9 SCA2 patients and 16 controls
  expected:
  - {quantity: "MD peak location, controls", value: 0.71, tolerance: 0.05, unit: 10^-3 mm2/s}
  - {quantity: "MD peak location, SCA2", value: 0.91, tolerance: 0.1, unit: 10^-3 mm2/s}
  - {quantity: "AD peak location, controls", value: 0.91, tolerance: 0.05, unit: 10^-3 mm2/s}
  - {quantity: "AD peak location, SCA2", value: 1.11, tolerance: 0.18, unit: 10^-3 mm2/s}
  - {quantity: "RD peak location, controls", value: 0.63, tolerance: 0.05, unit: 10^-3 mm2/s}
  - {quantity: "RD peak location, SCA2", value: 0.81, tolerance: 0.13, unit: 10^-3 mm2/s}
  criterion: Peak location as in M5, with the bin widths of the Figure 3 legend, and tests as in M6.
    Reproduced when, for all three indices, the corrected Mann-Whitney test has p < 0.05 with
    SCA2 higher and all six values are within tolerance. Partially reproduced when all three
    tests hold but a value is out of tolerance, or when one or two of the tests hold. The open
    details of M1, M2, M4, M5 and M6 are run as listed there.
- id: baseline-bc-fa-peak-location
  statement: At baseline, the histogram peak location of FA in the brainstem-cerebellum is at a lower
    value in SCA2 patients (0.12) than in controls (0.18).
  source: Results, paragraph on baseline differences (after Figure 3); Table 1, Brainstem-cerebellum;
    Figure 3b
  quote: Also, peak location values of MD/AD/RD and FA were significantly (p<0.001) higher and lower,
    respectively, in SCA2 patients than controls
  statistics:
  - test: Mann Whitney test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 9 SCA2 patients and 16 controls
  expected:
  - {quantity: "FA peak location, controls", value: 0.18, tolerance: 0.03}
  - {quantity: "FA peak location, SCA2", value: 0.12, tolerance: 0.03}
  criterion: As for baseline-bc-diffusivity-peak-locations (M1 to M6), for FA. Reproduced when the
    corrected Mann-Whitney test has p < 0.05 with SCA2 lower and both values are within
    tolerance; partially reproduced when only the test holds.
- id: baseline-bc-fa-peak-height
  statement: At baseline, the histogram peak of FA in the brainstem-cerebellum is higher in SCA2
    patients (0.20) than in controls (0.15).
  source: Results, paragraph on baseline differences (after Figure 3); Table 1, Brainstem-cerebellum;
    Figure 3b
  quote: Peak height values of FA and MD/AD/RD/MO were significantly (p<0.001) higher and lower,
    respectively, in SCA2 patients than controls
  statistics:
  - test: Mann Whitney test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 9 SCA2 patients and 16 controls
  expected:
  - {quantity: "FA peak height, controls", value: 0.15, tolerance: 0.02, unit: fraction of voxels}
  - {quantity: "FA peak height, SCA2", value: 0.20, tolerance: 0.03, unit: fraction of voxels}
  criterion: Peak height as in M5, with the 0.03 bin width of the Figure 3 legend, and the test as in
    M6. Reproduced when the corrected Mann-Whitney test has p < 0.05 with SCA2 higher and both
    values are within tolerance; partially reproduced when only the test holds.
- id: baseline-bc-diffusivity-mo-peak-heights
  statement: At baseline, the histogram peaks of MD, AD, RD and MO in the brainstem-cerebellum are
    lower in SCA2 patients (0.07, 0.06, 0.07 and 0.07) than in controls (0.14, 0.11, 0.12 and 0.09).
  source: Results, paragraph on baseline differences (after Figure 3); Table 1, Brainstem-cerebellum;
    Figure 3b
  quote: Peak height values of FA and MD/AD/RD/MO were significantly (p<0.001) higher and lower,
    respectively, in SCA2 patients than controls
  statistics:
  - about: MD, AD, RD and MO peak heights, each SCA2 against controls
    test: Mann Whitney test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 9 SCA2 patients and 16 controls
  expected:
  - {quantity: "MD peak height, controls", value: 0.14, tolerance: 0.02, unit: fraction of voxels}
  - {quantity: "MD peak height, SCA2", value: 0.07, tolerance: 0.02, unit: fraction of voxels}
  - {quantity: "AD peak height, controls", value: 0.11, tolerance: 0.02, unit: fraction of voxels}
  - {quantity: "AD peak height, SCA2", value: 0.06, tolerance: 0.01, unit: fraction of voxels}
  - {quantity: "RD peak height, controls", value: 0.12, tolerance: 0.02, unit: fraction of voxels}
  - {quantity: "RD peak height, SCA2", value: 0.07, tolerance: 0.01, unit: fraction of voxels}
  - {quantity: "MO peak height, controls", value: 0.09, tolerance: 0.02, unit: fraction of voxels}
  - {quantity: "MO peak height, SCA2", value: 0.07, tolerance: 0.01, unit: fraction of voxels}
  criterion: Peak height as in M5, with the bin widths of the Figure 3 legend, and tests as in M6. The
    abstract prints a diffusivity unit after these values, but a normalized histogram's height is a
    fraction of voxels (Figures 2 and 3). Reproduced when, for all four indices, the corrected
    Mann-Whitney test has p < 0.05 with SCA2 lower and all eight values are within tolerance.
    Partially reproduced when all four tests hold but a value is out of tolerance, or when one to
    three of the tests hold. The open details of M1, M2, M4, M5 and M6 are run as listed there.
- id: baseline-bc-mo-peak-location-same
  statement: At baseline, the peak location of MO in the brainstem-cerebellum does not differ between
    SCA2 patients and controls (0.92 in both), the only one of its 15 metrics without a difference.
  source: Table 1, Brainstem-cerebellum, MO peak location
  inferred: Read from Table 1, where this is the only baseline brainstem-cerebellum row without the
    asterisk of a significant difference; no sentence states it, the Results only leave MO out of
    the list of peak locations that differ.
  expected:
  - {quantity: "MO peak location, controls", value: 0.92, tolerance: 0.08}
  - {quantity: "MO peak location, SCA2", value: 0.92, tolerance: 0.08}
  criterion: A claim of absence, judged on the paper's test, the Mann-Whitney test at 0.05 after
    Holm-Bonferroni correction (M6), on the peak location of MO (M5, bin width 0.08). Reproduced
    when the test is not significant and both group medians are within one bin of 0.92 (the
    printed interquartile range is 0.00, less than a bin). Not reproduced when the test is
    significant. The size of the difference is given either way.
- id: baseline-cerebrum-no-difference
  statement: At baseline, no histogram metric of any DTI-derived index differs between SCA2 patients
    and controls in the cerebrum; the differences are confined to the brainstem-cerebellum.
  source: Results, paragraph on baseline differences (after Figure 3); Table 1, Cerebrum
  quote: At baseline, significant differences between SCA2 patients and controls were confined to
    brainstem-cerebellum.
  criterion: A claim of absence, judged on the paper's test, the Mann-Whitney test at 0.05 after
    Holm-Bonferroni correction (M6), for the 15 baseline metrics of the cerebrum (5 indices by
    median, peak location and peak height). Reproduced when none is significant; not reproduced
    when any is. The family of the correction is open (M6, readings a to c), and so is the
    make-up of cerebral GM (M1, readings a and b); each is run, and the outcome is the one they
    all give. The group medians are shown beside those of Table 1, without deciding the outcome.
    The differences in the brainstem-cerebellum are judged in their own claims.
- id: fig3b-mo-negative-values
  statement: In the brainstem-cerebellum the MO histogram of SCA2 patients is higher than that of
    controls at negative values of MO, a shift from linear towards planar anisotropy.
  source: Discussion, paragraph 4; Figure 3b, MO panel
  quote: In case of MO, the peak height is reduced, and the histogram values are higher for negative
    values of MO, meaning that the mode of anisotropy tends to change from linear anisotropy (MO = 1)
    to planar anisotropy (MO = -1).
  criterion: The paper reports no test. The group histogram is the median over subjects, bin by bin,
    of the normalized histograms of MO (legend of Figure 3; M5, bin width 0.08). Reproduced when
    the SCA2 group histogram is above that of the controls in every bin that lies wholly below
    0, as Figure 3b shows. Partially reproduced when that fails in some bins but the sum over
    those bins is still higher in SCA2. Figure 3 does not say which examination it shows; its
    peaks agree with the baseline columns of Table 1, so baseline is the main reading and
    follow-up is the other. The peak height is judged in baseline-bc-diffusivity-mo-peak-heights.
- id: followup-same-pattern
  statement: The differences of the histogram metrics between SCA2 patients and controls seen at
    baseline are also present at follow-up, with FA shifted to lower values and MD, AD and RD
    to higher values.
  source: Discussion, paragraph 4
  quote: The modifications of the histogram metrics and distribution of DTI-derived indexes in SCA2
    patients, as compared to control subjects, at baseline (and follow-up) are in line with the
    general features of DTI changes in neurodegenerative diseases
  criterion: The paper prints no values and no test for follow-up, so the claim is judged on
    direction. For the 14 brainstem-cerebellum metrics that differ at baseline in Table 1
    (all but MO peak location), the group medians at follow-up are compared (M1 to M5).
    Reproduced when all 14 differ in the direction Table 1 gives for baseline; partially
    reproduced when 8 to 13 do, which is more than half; not reproduced otherwise. The corrected
    Mann-Whitney tests of M6 at follow-up are shown as well, without deciding the outcome.
- id: rate-bc-md-median
  statement: The median value of MD in the brainstem-cerebellum rises faster in SCA2 patients (0.010
    x 10^-3 mm2/s per year) than in controls (-0.003), so it tracks the progression of the disease.
  source: Results, paragraph on rates of change (second after Figure 3); Table 1, Brainstem-cerebellum,
    Rate of change
  quote: The rate of change of MD median values was significantly (p<0.001) higher (i.e., increased)
    in SCA2 patients than controls in the brainstem-cerebellum
  statistics:
  - test: Mann Whitney test
    p: 0.001
    p_relation: "<"
    corrected: Holm-Bonferroni
    n: 9 SCA2 patients and 16 controls
  expected:
  - {quantity: "MD median rate of change, controls", value: -0.003, tolerance: 0.006, unit: 10^-3 mm2/s per year}
  - {quantity: "MD median rate of change, SCA2", value: 0.010, tolerance: 0.014, unit: 10^-3 mm2/s per year}
  criterion: Rate of change per subject and its test as in M6 (Methods, Data analysis), on the MD
    median of M5. Each value is the median over the subjects of a group. Reproduced when the
    corrected Mann-Whitney test has p < 0.05 with SCA2 higher and both values are within
    tolerance; partially reproduced when only the test holds. The tolerances are wide, so the
    values alone never carry the claim. The family of the correction can decide this claim (M6,
    readings a to c); each is run, and the uncorrected p-value is shown. The other open details of
    M1, M2, M4 and M5 are run as listed there.
- id: rate-other-metrics-no-difference
  statement: No other histogram metric changes at a different rate in SCA2 patients and controls,
    neither the other metrics in the brainstem-cerebellum nor any metric in the cerebrum.
  source: Results, paragraph on rates of change (second after Figure 3); Table 1, Rate of change
  quote: No other significant difference in rates of change of histogram metrics of MD and other
    DTI-derived indices between SCA2 patients and controls was found.
  criterion: A claim of absence, judged on the paper's test, the Mann-Whitney test at 0.05 after
    Holm-Bonferroni correction (M6), for the rates of change of the 29 metrics other than the MD
    median of the brainstem-cerebellum, which stays in the family of the correction. Reproduced
    when none is significant; not reproduced when any is. The family is open (M6, readings a to
    c); each is run, and the outcome is the one they all give. The group medians are shown
    beside those of Table 1, without deciding the outcome.
- id: rate-clinical-no-correlation
  statement: In SCA2 patients the rates of change of the histogram metrics do not correlate with
    disease duration, number of triplets, or the rate of change of the IACRS or ICARS scores.
  source: Results, paragraph on correlations (third after Figure 3)
  quote: No significant correlation between the rate of change of histogram metrics of DTI-derived
    indices and disease duration, number of triplets or rate of change of the IACRS or ICARS scores
    was observed.
  criterion: A claim of absence, judged on the paper's test, the Pearson coefficient over the 9
    patients at 0.05 after Holm-Bonferroni correction (Methods, Data analysis). The rates of
    the 30 metrics (5 indices, 3 metrics, 2 regions) are each correlated with the number of
    triplets in the longer allele, the disease duration at baseline, and the rates of change of
    IACRS and ICARS. Reproduced when none is significant; not reproduced when any is. The family
    of the correction is open. The readings are (a) all 120 correlations; (b) the 60 of one region;
    (c) the 30 with one clinical variable. Each is run, and the outcome is the one they all give.
    A metric that does not change in any patient has no coefficient and is left out, and is named.
    The largest coefficients and their uncorrected p-values are given either way.
- id: srm-bc-md-median
  statement: The standardised response mean of the MD median in the brainstem-cerebellum of SCA2
    patients is 1.2.
  source: Results, last paragraph
  quote: The SRM of the median MD in cerebellum-brainstem was intermediate (SRM = 1.2) between that of
    ICARS (SRM = 1.0) and IACRS (SRM = 1.3).
  expected:
  - {quantity: "SRM of the MD median, brainstem-cerebellum, SCA2", value: 1.2, tolerance: 0.12}
  criterion: SRM as in M7 over the 9 patients, on the MD median of M5. The paper gives no formula. The
    readings are (a) the change from baseline to follow-up; (b) the rate of change per year.
    Reproduced when the value is within tolerance under either.
- id: srm-md-between-clinical-scales
  statement: The sensitivity to change of the MD median lies between those of the two clinical
    scales, ICARS (SRM 1.0) and IACRS (SRM 1.3).
  source: Results, last paragraph
  quote: The SRM of the median MD in cerebellum-brainstem was intermediate (SRM = 1.2) between that of
    ICARS (SRM = 1.0) and IACRS (SRM = 1.3).
  depends_on:
  - srm-bc-md-median
  expected:
  - {quantity: "SRM of ICARS, SCA2", value: 1.0, tolerance: 0.1}
  - {quantity: "SRM of IACRS, SCA2", value: 1.3, tolerance: 0.13}
  criterion: SRM as in M7 over the same 9 patients, for the ICARS and IACRS scores at the two
    examinations, with the same reading (change, or rate per year) for all three measures.
    Reproduced when, under either reading, both scale values are within tolerance and the SRM of
    the MD median lies between them. Partially reproduced when only the order holds.
EOF
python tools/claims_check.py claims/mascalchi-2018.yaml paper/10.1371-journal.pone.0200258.txt
grep -niE "\brather\b|—" claims/mascalchi-2018.yaml
python - <<'EOF'
import yaml,numpy as np
c=yaml.safe_load(open('claims/mascalchi-2018.yaml'))['claims']
for k in('quote','statistics','criterion','expected'):print(k,sum(k in x for x in c))
print(np.linspace(0,5,100)[[12,13,14,15,16,18,19,20,22]].round(3),np.linspace(0,1,34)[[3,4,6]].round(3),np.linspace(-1,1,25)[23])
EOF
git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

All quotes pass. Counting the Discussion's paragraphs again, two sources should say paragraph 5, not 4. I'm fixing those and labelling one cut-off as my own, then re-running the check.

**Agent calls Bash**

```bash
sed -i 's/source: Discussion, paragraph 4/source: Discussion, paragraph 5/; s/reproduced when 8 to 13 do, which is more than half; not reproduced otherwise. The corrected/reproduced when 8 to 13 do (more than half, a cut-off set here, not by the paper); not\n    reproduced otherwise. The corrected/' claims/mascalchi-2018.yaml
python tools/claims_check.py claims/mascalchi-2018.yaml paper/10.1371-journal.pone.0200258.txt
grep -n "Discussion, paragraph\|cut-off" claims/mascalchi-2018.yaml
python -c "
import yaml
c=yaml.safe_load(open('claims/mascalchi-2018.yaml'))['claims']
for k in('quote','inferred','statistics','criterion','expected'):print(k,sum(k in x for x in c))
print([round(i*5/99,3) for i in (12,13,14,15,16,18,19,20,22)],[round(i/33,3) for i in (3,4,6)],1-2/24)"
git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mascalchi-2018.yaml` with 16 claims, and the quote checker reports 0 problems. Nothing is committed.

## Text read
- **Main text:** the full text as served by PubMed Central (PMC6042729), with Methods, Table 1 and legends.
- **Supplement:** S1 Appendix, on segmentation.
- **Figures:** no PDF was supplied, so I read Figures 1 to 3 as images on the publisher's site.
- **Dataset:** I read only its title and README on OpenNeuro.
- **Code:** the paper links none. Its "in-house Bash shell scripts" are not shared.

## Claims
All 16 have a criterion, 15 have quotes, 8 have statistics and 11 have expected values. The one without a quote is the lack of a difference in MO (mode of anisotropy) peak location; it is marked `inferred` from Table 1.

| Claims | Number |
|---|---|
| Baseline differences in the brainstem-cerebellum | 7 |
| Baseline absences (MO peak location, whole cerebrum) | 2 |
| MO histogram shape; same pattern at follow-up | 2 |
| Rates of change (MD median differs, the others do not) | 2 |
| No correlation with clinical data | 1 |
| Standardised response mean (SRM) | 2 |

Tolerances are the interquartile ranges in Table 1. They are one histogram bin where the range of a peak location is smaller than that, and 10% for the SRM values.

## Details the paper leaves open
Each reading is run separately.
- **Holm-Bonferroni family, group tests:** the 30 comparisons of one analysis, the 15 of one region, or all 60. This could decide the MD rate-of-change claim.
- **Holm-Bonferroni family, correlations:** 120, 60 per region, or 30 per clinical variable.
- **Cerebral gray matter:** with or without the deep nuclei.
- **Voxels with no diffusion value:** counted or left out. Figure 3b suggests they were counted.
- **Mask interpolation:** nearest neighbour, or trilinear kept at 0.5 or more.
- **RESTORE noise level:** estimated from each subject's images, with an ordinary fit as a check.
- **SRM formula:** the usual definition, on the total change or the yearly rate.
- **Examination shown in Figure 3:** baseline or follow-up.
- **Standard choices, stated as such:** two-sided and exact tests, BET threshold, FLIRT cost function, and values beyond the histogram ends.

Two points for the second reader:
- **Bin positions are my inference.** The legend gives only bin widths; I placed the bins from the figure axes and the peak locations printed in Table 1.
- **One cut-off is mine.** The paper gives no numbers or test for follow-up, so that claim is judged on direction. "Partially reproduced" at 8 to 13 of 14 metrics is my choice, and the file says so.

## Missing from the paper
- **Manual edits:** the hand corrections to the segmentations are not described well enough to repeat.
- **Subject-level data:** the text gives no per-subject scan intervals or clinical scores. The rate, correlation and SRM claims need them from the dataset.
- **S1 Fig:** this example segmentation was not supplied; no claim rests on it.

## End of run

19 turns, 3 minutes, $1.16 at API prices, result: success.
