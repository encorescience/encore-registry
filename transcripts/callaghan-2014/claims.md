# callaghan-2014 · claims · run 53275252658

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^## .*[Rr]eader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls docs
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
[... 350 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper papers 2>/dev/null | head; cat papers/datasets/callaghan-2014.yaml; head -c 26000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +26001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 40 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' --data '{"query":"{dataset(id:\"ds005851\"){latestSnapshot{tag description{Name DatasetDOI ReferencesAndLinks} readme}}}"}' | head -c 6000; echo; grep -lE 'voxel-based|FWE|family-wise' claims/*.yaml | head -20; grep -il 'multiparameter\|hMRI' claims/*.yaml
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
head -60 claims/aminoff-2015.yaml; head -45 claims/ashworth-2025.yaml
```

```
# Claims for Aminoff & Tarr (2015), "Associative Processing Is Inherent in Scene Perception",
# PLOS ONE, doi:10.1371/journal.pone.0128840, on OpenNeuro dataset ds000149.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC4467091, JATS XML flattened to
# text), with the main text, figure legends and Methods, and S1 Supporting Methods (PDF: excluded
# participants, data selection, Tables S2 and S3, Figure S2). Not supplied: the images of Figures 1
# to 3, S1 Fig (right hemisphere gradient, JPG), S1 Table (list of overlapping clusters, JPG) and the
# reference list. The findings they show are stated in the Results, from which the claims are
# written; no value was read from those figures.
# Code: the paper links no analysis code. It names SPM8, MarsBaR, CARET, a robust weighted least
# squares (rWLS) method and Psychophysics Toolbox, which are general tools. So no open detail is
# settled by code.
# Seen of the dataset: no data and no listing of its files. The registry's record of the match
# between paper and dataset (papers/match/openneuro-ds000149.yaml) was read. It says that the file
# list shows fifteen subjects with two experimental runs and one localizer run each, and that runs 3
# to 6 and the learning tests are not evident. No criterion was changed for that.
#
# Data the paper used (Methods; S1 Supporting Methods).
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/callaghan-2014.yaml <<'EOF'
# Claims for Callaghan, Freund, Draganski, Anderson, Cappelletti, Chowdhury, Diedrichsen, FitzGerald,
# Smittenaar, Helms, Lutti & Weiskopf (2014), "Widespread age-related differences in the human brain
# microstructure revealed by quantitative magnetic resonance imaging", Neurobiology of Aging,
# doi:10.1016/j.neurobiolaging.2014.02.008, on OpenNeuro dataset ds005851.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md.
#
# Text read: the open access article as served by PubMed Central (PMC4024196, JATS XML flattened to
# text), with the main text, Methods, figure legends, Table 1 and the legends of Supplementary
# Figures 1 to 4. Not supplied: the images of Figures 1 to 10 and of Supplementary Figures 1 to 4, and
# the reference list. The supplement is those four figures. Their legends give the numbers used
# here; the per-region slopes and percentages drawn in the bars could not be read, and no claim
# states them.
# Code: the paper links no code. It names SPM8, "bespoke MATLAB tools", the AAL atlas and the WFU
# toolbox for SPM. So no open detail is settled by code.
# Seen of the dataset: its title ("Processed MPM qMRI aging data") and its description only, which
# says that no raw data are given and that the derivatives were warped into MNI space, smoothed with
# tissue weighting, and defaced. No file, and no list of files, was seen. No criterion was
# changed for that.
#
# Data the paper used (Methods).
# - 138 healthy volunteers, 49 of them men, 19 to 75 years (mean 46.6, SD 21), 69 on each of two 3T
#   Siemens TIM Trio scanners. Ages 35 to 55 were sampled more sparsely (Discussion).
# - One multiparameter mapping (MPM) session each: three multi-echo FLASH volumes at 1 mm (PD, T1 and MT
#   weighted) and two calibration scans. They give four maps per person: R2* (per second), R1 (per
#   second), MT saturation (percent) and effective proton density PD* (percent, white matter mean
#   scaled to 69%).
# - Grey matter (GM) probability maps for voxel-based morphometry (VBM).
# - Per person: age, gender, total intracranial volume, scanner.
# - Spinal cord area, MT and R2* over 15 slices (1.5 cm) from C2 upward. R1 and PD* were not
#   analysed in the cord.
#
# Shared methods, cited in the criteria by letter.
# M1 Maps (Methods, Age-related differences in brain microstructure). MT maps segmented by unified
#    segmentation; Dartel registration to MNI space. VBM: GM probability scaled by the Jacobian
#    determinants, smoothed at 6 mm FWHM. VBQ (the four maps): normalized without Jacobian modulation,
#    with the combined probability weighting and Gaussian smoothing of Draganski et al. (2011) at
#    3 mm FWHM, one map per tissue class.
# M2 Model (Methods, SPM analysis in the brain). Voxel-wise multiple linear regression in the general
#    linear model of SPM8 with four regressors: age, gender, total intracranial volume, scanner.
#    Open: how intracranial volume was obtained. Readings: the value recorded for each person, or
#    the sum of the GM, white matter (WM) and cerebrospinal fluid volumes of the segmentation.
#    Open, and a standard choice: a constant term is included, as SPM does by default.
# M3 Tests (same section). Voxel-wise p < 0.05 after family-wise error (FWE) correction by Gaussian
#    random field theory, GM and WM tested separately. No cluster extent is stated, so none is applied.
#    MT and R1: one-tailed t test for a decrease with age. R2* and PD*: two-tailed t test. Scanner: F test.
#    Open: how the two tails were divided. Readings: (a) each direction at FWE p < 0.05, as the
#    legends of Figures 4, 6 and 10 label the increase and decrease maps; (b) each direction at FWE
#    p < 0.025. Open: the tail of the VBM test, which the Methods do not name. Readings: one-tailed
#    for a decrease at FWE p < 0.05 (Figure 3 shows only atrophy), or the same divided in two tails.
# M4 Masks (same section). Smoothed (3 mm FWHM), Jacobian-modulated tissue maps averaged over all
#    people for GM, WM and cerebrospinal fluid; each voxel goes to its most probable class; voxels
#    where neither GM nor WM exceeds 20% are left out.
# M5 Regions (Methods, Labeled analysis in the brain). AAL atlas (116 areas); the red nucleus and
#    substantia nigra from the Brodmann atlas supplied with the WFU toolbox. The paper names no atlas
#    for white matter structures (genu, body and splenium of the corpus callosum, optic radiation,
#    superior occipitofrontal fascicle, corticospinal tract) nor for the lobes of the white matter.
#    Readings for tracts: (a) the structure identified anatomically on the cohort's mean MT map in MNI
#    space, on which the paper shows its maps; (b) the label of a published white matter atlas in MNI
#    space. Readings for lobes of white matter: (a) the lobe labels of the WFU toolbox; (b) the lobe
#    of the nearest AAL area.
# M6 A region shows an effect when it contains at least one voxel significant under M3. This is the
#    paper's own usage: areas that "contained voxels in which at least one quantitative parameter
#    showed significant age-related differences" (Results, paragraph 1). The percentage of each region
#    that is significant, by hemisphere, is reported too, as in Supplementary Figures 1 to 4.
# M7 Slopes are the age coefficients of the M2 model ("linear age dependence derived from the SPM
#    analysis", Results, on Figures 5 and 8). MT and its slopes are in the units of the MT map, in which
#    the value is itself a percentage; "% per year" is read as those units per year.
# Where M2 to M5 name readings, each is run. The outcome is the one they all give; when they differ,
# docs/protocol.md (Reader, step 3) says how it is settled.
#
# Inconsistencies in the paper, noted for the author.
# - Spinal cord area is 79.2 mm2 overall, 80.7 in men and 76.6 in women. With 49 men and 89 women the
#   two group means give 78.1. The number of people in the cord analysis is not stated.
# - Thalamic atrophy is stated in the Discussion only. The Results on VBM name frontal regions, the
#   cortex and the putamen.
# - The Results call the 116 AAL areas "cortical"; the atlas also has subcortical and cerebellar areas.
schema_version: 2
paper: doi:10.1016/j.neurobiolaging.2014.02.008
claims:
- id: all-aal-areas-affected
  statement: Age-related differences are found across the whole brain. Every one of the 116 areas of
    the AAL atlas contains voxels in which at least one quantitative parameter differs significantly
    with age.
  source: Results, paragraph 1 (before Voxel-based morphometry); Figure 2
  quote: all 116 cortical areas defined in the AAL atlas contained voxels in which at least one
    quantitative parameter showed significant age-related differences
  statistics:
  - test: voxel-wise t tests on age in a multiple linear regression (SPM8)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, Gaussian random field theory
    n: 138 volunteers
  expected:
  - quantity: AAL areas with at least one significant voxel in at least one of MT, R1, R2* and PD*
    value: 116
    tolerance: 0
    unit: areas
  criterion: Maps, model, tests, masks and regions as M1 to M6 (Methods). For each AAL area, whether any
    voxel is significant for a decrease in MT or R1 or a change in either direction in R2* or PD*.
    Figure 2 is thresholded at p < 0.001 uncorrected for display only and is not the test. Open is
    which voxels of an area count. Readings are (a) its GM-masked voxels, as in the Supplementary
    Figure legends ("gray matter masked areas defined by the AAL atlas"), and (b) all its voxels in
    the GM or the WM mask, since both were tested. Reproduced when all 116 areas qualify under one
    reading (tolerance zero, because the paper says all). Partially reproduced when at least 105 do
    (within 10%).
- id: fig3-gm-atrophy
  statement: Grey matter volume decreases with age, primarily in frontal regions, and also
    throughout the cortex and within the putamen.
  source: Results, Voxel-based morphometry; Figure 3
  quote: We identified significant age-related GM volume reductions primarily in frontal regions,
    distributed throughout the cortex and within the putamen
  statistics:
  - test: voxel-wise t test on age in a multiple linear regression (SPM8)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, Gaussian random field theory
    n: 138 volunteers
  criterion: VBM maps as M1, model M2, test M3 (GM mask, M4), regions M5 (Methods). Three parts. (1) The
    putamen has significant reductions (M6). (2) Each of the frontal, temporal, parietal and occipital
    lobes, as groups of AAL areas, has significant reductions. (3) The frontal lobe leads. The
    paper does not define "primarily"; the readings are (a) the frontal lobe holds more significant
    voxels than any other lobe, and (b) a larger percentage of its GM voxels is significant than in any
    other lobe. Reproduced when all three parts hold, the third under one reading. Partially
    reproduced when part 1 or part 2 holds and part 3 holds, or parts 1 and 2 hold without part 3.
- id: thalamus-atrophy-with-mt-decrease
  statement: The thalamus loses volume with age, and this coincides with significantly decreased MT,
    which suggests a concomitant loss of myelin.
  source: Discussion, paragraph 5 (Thalamic volume loss)
  quote: We saw significant atrophy occurring with age in our asymptomatic, healthy cohort. This was
    coincident with significantly decreased MT values, suggesting a concomitant loss of myelination
    in this structure.
  criterion: The VBM test and the MT test for a decrease with age (M1 to M4, Methods), in the AAL
    thalamus (M5). "Coincident" can be read as (a) both effects occur within the thalamus, or (b) some
    voxels of the thalamus are significant in both maps. Reproduced when both effects are present
    under M6 and coincide under one reading. Partially reproduced when only one of the two effects is
    present.
- id: table1-r2s-khalil
  statement: In participants age-matched to Khalil et al. (36.7 years, SD 13.7; 93 people), R2* is 28.32
    per second in the globus pallidus, 20.74 in the putamen, 18.75 in the caudate and 18.50 in the
    thalamus.
  source: Table 1, rows marked a, column Age-matched VBQ measure
  inferred: Numbers from Table 1 and its footnotes; no sentence states them. The Results cite the table.
  expected:
  - quantity: R2*, globus pallidus
    value: 28.32
    tolerance: 2.832
    unit: 1/s
  - quantity: R2*, putamen
    value: 20.74
    tolerance: 2.074
    unit: 1/s
  - quantity: R2*, caudate
    value: 18.75
    tolerance: 1.875
    unit: 1/s
  - quantity: R2*, thalamus
    value: 18.50
    tolerance: 1.85
    unit: 1/s
  criterion: Mean R2* per person in the AAL region (Table 1 note), both hemispheres together, then the
    group value. Tolerance is 10%, since the spread in brackets is between people and is not the
    uncertainty of the group value. Three details are open. Group value, (a) median, as the
    asymmetric ranges in brackets suggest, or (b) mean. Age matching, which must give about 93
    people, (a) ages within one SD of 36.7 years (23.0 to 50.4), or (b) the lowest ages upward
    or a wider band that gives 93 people. Voxels, (a) the region's GM-masked voxels of the
    tissue-weighted maps, or (b) all its voxels. Reproduced when all four values are within tolerance
    under one combination of readings. Partially reproduced when two or three are.
- id: table1-r2s-peran
  statement: In participants aged 20 to 41 years (58 people, matched to Peran et al.), R2* in the left and
    right hemisphere is 26.99 and 25.70 per second in the globus pallidus, 20.65 and 19.02 in the
    putamen, 17.77 and 18.72 in the caudate, 18.07 and 18.30 in the thalamus, 24.14 and 23.66 in the
    substantia nigra, and 17.39 and 16.36 in the red nucleus.
  source: Table 1, rows marked b, column Age-matched VBQ measure
  inferred: Numbers from Table 1 and its footnotes; no sentence states them. The Results cite the table.
  expected:
  - quantity: R2*, left globus pallidus
    value: 26.99
    tolerance: 2.699
    unit: 1/s
  - quantity: R2*, right globus pallidus
    value: 25.70
    tolerance: 2.57
    unit: 1/s
  - quantity: R2*, left putamen
    value: 20.65
    tolerance: 2.065
    unit: 1/s
  - quantity: R2*, right putamen
    value: 19.02
    tolerance: 1.902
    unit: 1/s
  - quantity: R2*, left caudate
    value: 17.77
    tolerance: 1.777
    unit: 1/s
  - quantity: R2*, right caudate
    value: 18.72
    tolerance: 1.872
    unit: 1/s
  - quantity: R2*, left thalamus
    value: 18.07
    tolerance: 1.807
    unit: 1/s
  - quantity: R2*, right thalamus
    value: 18.30
    tolerance: 1.83
    unit: 1/s
  - quantity: R2*, left substantia nigra
    value: 24.14
    tolerance: 2.414
    unit: 1/s
  - quantity: R2*, right substantia nigra
    value: 23.66
    tolerance: 2.366
    unit: 1/s
  - quantity: R2*, left red nucleus
    value: 17.39
    tolerance: 1.739
    unit: 1/s
  - quantity: R2*, right red nucleus
    value: 16.36
    tolerance: 1.636
    unit: 1/s
  criterion: Mean R2* per person in each region and hemisphere, then the mean over people aged 20 to 41
    (Table 1 footnotes). Regions from AAL, and the substantia nigra and red nucleus from the WFU atlas
    (Table 1 note). Tolerance is 10%, since the number in brackets is a spread between people. Open is
    which voxels are averaged. Readings are (a) the region's GM-masked voxels of the tissue-weighted
    maps, and (b) all its voxels, in whichever tissue map covers them. Reproduced when at least 11 of
    the 12 values are within tolerance under one reading (allowing one miss in twelve). Partially
    reproduced when 6 to 10 are.
- id: table1-r2s-ordidge
  statement: In participants aged 47 to 72 years (63 people, matched to Ordidge et al.), R2* in the
    substantia nigra is 26.70 per second.
  source: Table 1, row Substantia nigra marked c, column Age-matched VBQ measure
  inferred: A number from Table 1 and its footnotes; no sentence states it. The Results cite the table.
  expected:
  - quantity: R2*, substantia nigra, both sides
    value: 26.70
    tolerance: 2.67
    unit: 1/s
  criterion: As table1-r2s-peran, for both hemispheres together and people aged 47 to 72 years. Tolerance
    is 10%, since the number in brackets is a spread between people. The same two readings of the
    voxels apply. Reproduced when the value is within tolerance under one of them.
- id: table1-r2s-lower-than-literature
  statement: R2* values agree well with published values, though they are typically somewhat lower.
  source: Results, Effective transverse relaxation rate, paragraph 1; Table 1
  quote: values measured in this study showed good agreement with published values; though typically our
    values were somewhat lower
  depends_on:
  - table1-r2s-khalil
  - table1-r2s-peran
  - table1-r2s-ordidge
  data: with_inputs
  criterion: The published values are those printed in Table 1. In row order with the rows of the three
    table1 claims they are, for Khalil, 33.0, 23.7, 21.1 and 20.5; for Peran (left, right), pallidum
    35.47 and 33.99, putamen 25.06 and 24.08, caudate 24.78 and 24.66, thalamus 20.96 and 22.12,
    substantia nigra 31.78 and 31.47, red nucleus 29.67 and 27.39; for Ordidge, 37.59. In the paper all
    17 of its own values are lower. The paper makes no test and sets no bound for "good
    agreement", so the direction is judged and the agreement is described. Reproduced when more than
    half of the 17 recomputed values are below the published one ("typically"). The ratio of each
    pair is reported next to the paper's, which runs from 0.59 (left red nucleus) to 0.90 (thalamus,
    Khalil).
- id: fig4-r2s-increase-deep-nuclei
  statement: R2* increases with age in the putamen, the pallidum, the caudate nucleus and the red nucleus,
    mostly in both hemispheres, which indicates increased iron.
  source: Results, Effective transverse relaxation rate, paragraph 1; Figure 4; Figure 5
  quote: and age in the putamen, the pallidum, the caudate nucleus, the red nucleus as well as in
    extensive cortical regions, particularly in the motor cortex ( Fig. 4 ). Most age-related
    differences were seen bilaterally.
  statistics:
  - test: voxel-wise two-tailed t test on age in a multiple linear regression (SPM8)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, Gaussian random field theory
    n: 138 volunteers
  criterion: R2* maps M1, model M2, test M3 for an increase, in the GM and WM masks (M4; the Figure 4
    legend shows both analyses). Regions M5. Reproduced when all four structures show an increase
    (M6), at least three of them in both hemispheres ("most"). Partially reproduced when two or three
    of the four show it.
- id: fig4-r2s-increase-cortex
  statement: R2* increases with age in extensive cortical regions, particularly in the motor cortex.
  source: Results, Effective transverse relaxation rate, paragraph 1; Figure 4
  quote: as well as in extensive cortical regions, particularly in the motor cortex
  statistics:
  - test: voxel-wise two-tailed t test on age in a multiple linear regression (SPM8)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, Gaussian random field theory
    n: 138 volunteers
  criterion: As fig4-r2s-increase-deep-nuclei, over the cortical AAL areas in the GM mask. Two parts. (1)
    Extensive, read as significant increases (M6) in each of the frontal, temporal, parietal and
    occipital lobes; the paper gives no number. (2) Motor cortex in particular. The paper does not say
    which AAL areas this means or what the measure is. Readings of the area are (a) the precentral gyrus,
    for the "primary motor regions" of the Discussion, and (b) the precentral gyrus with the
    supplementary motor area, which Figure 5 plots. The measure is the percentage of the area's GM
    voxels that is significant, by which the Supplementary Figure 1 legend orders the regions, and the
    part holds when the motor percentage (mean of hemispheres) is in the top quarter of cortical
    areas; the quarter is a choice made here, as the paper sets no bound. Reproduced when both parts
    hold, the second under one reading. Partially reproduced when one part holds.
- id: fig5-r2s-increase-regions
  statement: Mean R2* rises with age in the grey matter of the supplementary motor cortex, caudate
    nucleus, pallidum and putamen, with similar patterns in the left and right hemisphere.
  source: Figure 5 legend
  quote: Significant increase in apparent transverse relaxation rate (R2*) in gray matter masked regions
    of the supplementary motor cortex, caudate nucleus, pallidum, and putamen as a function of age.
    Similar patterns were observed in the left (circles) and right (squares) hemisphere.
  criterion: For each AAL region and hemisphere, mean R2* per person over GM voxels (M4, M5), and its age
    coefficient in the M2 model (M7). Open is which voxels are averaged. Readings are (a) the GM voxels
    that are significant for an R2* increase, as Methods, Labeled analysis, says the reference data were
    extracted, and (b) all GM-masked voxels of the region, as the legend's wording allows. Reproduced
    when each of the eight regional means rises with age and every one of the four regions contains
    voxels significant under M3 in both hemispheres. Partially reproduced when that holds for two or
    three regions. The slopes of both hemispheres are reported, since the paper does not test their
    similarity.
- id: r2s-increase-rate-range
  statement: Across all structures, significant R2* increases range from 0.03 to 0.22 per second per year.
  source: Results, Effective transverse relaxation rate, paragraph 1; Supplementary Figure 1B
  quote: Across all structures the range of significant R 2 * increase was from 0.03 to 0.22 s −1 per
    year.
  expected:
  - quantity: smallest significant R2* increase
    value: 0.03
    tolerance: 0.003
    unit: 1/s per year
  - quantity: largest significant R2* increase
    value: 0.22
    tolerance: 0.022
    unit: 1/s per year
  criterion: Age coefficients (M7) of the R2* model where the increase is significant (M3). The unit that
    the range runs over is open. Readings are (a) AAL regions, each the mean over its significant GM
    voxels (Methods, Labeled analysis; Supplementary Figure 1B shows a rate for each region), plus the
    red nucleus; (b) AAL regions, each over all its GM-masked voxels, among regions with a significant
    increase; (c) single significant voxels. Reproduced when, under one reading, all slopes lie
    between 0.027 and 0.242, the range widened by 10% of each bound. Partially reproduced when at least
    90% of them do. The smallest and largest slopes are reported against the two expected values.
- id: suppfig1-r2s-peak-t
  statement: In the grey matter of AAL areas with a significant R2* increase, the peak t score per area
    ranges from 5.4 to 11.2.
  source: Supplementary Figure 1 legend
  quote: Parameters of the linear fit to R 2 * in gray matter masked areas defined by the AAL atlas that
    showed significant increase with age. ... The peak t score within the ROIs ranged from 5.4 to 11.2.
  expected:
  - quantity: lowest regional peak t, R2* increase
    value: 5.4
    tolerance: 0.54
  - quantity: highest regional peak t, R2* increase
    value: 11.2
    tolerance: 1.12
  criterion: R2* maps, model and test for an increase in the GM mask (M1 to M4). For each AAL area with at
    least one significant voxel, the highest t score in it. Reproduced when the lowest and the highest
    of these are both within tolerance. Partially reproduced when one is. The lowest follows from the
    FWE threshold, so the highest carries the finding.
- id: fig6-r2s-decrease
  statement: R2* also decreases with age, less widely than it increases, in the medial part of the ventral
    surface of the frontal lobe, along the superior occipitofrontal fascicle and the optic radiation,
    and at a few focal locations in the corpus callosum and the corticospinal tract.
  source: Results, Effective transverse relaxation rate, paragraph 2; Figure 6
  quote: These occurred within the medial part of the ventral surface of the frontal lobe, along the
    superior occipitofrontal fascicle, the optic radiation, and at a small number of focal locations
    within the corpus callosum and the corticospinal tract.
  statistics:
  - test: voxel-wise two-tailed t test on age in a multiple linear regression (SPM8)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, Gaussian random field theory
    n: 138 volunteers
  criterion: As fig4-r2s-increase-deep-nuclei, for a decrease, in both masks. Two parts. (1) Fewer voxels
    (GM and WM together) show a significant decrease than an increase. (2) A decrease (M6) in each of five
    places, which are the medial ventral frontal lobe, the superior occipitofrontal fascicle, the optic
    radiation, the corpus callosum and the corticospinal tract. Tracts are read as in M5. The AAL areas
    for the medial ventral frontal surface are not named; they are read as (a) the gyrus rectus and the
    medial orbital frontal areas, or (b) these with the olfactory cortex. Reproduced when part 1 holds
    and all five places show a decrease. Partially reproduced when the superior occipitofrontal fascicle
    or the optic radiation does, but part 1 or another place fails.
- id: r2s-mt-r1-decrease-coincide
  statement: Where R2* decreases with age, MT decreases too. This is seen primarily in the optic radiation
    and the superior occipitofrontal fascicle, which also show decreases in R1.
  source: Discussion, paragraph 3 (interpretation of iron content)
  quote: Our data also show that where reductions in R 2 * occurred, they were coincident with reduced MT.
    ... This pattern was seen primarily in the optic radiation and the superior occipitofrontal fascicle.
    These structures also showed significant decreases in R 1
  depends_on:
  - fig6-r2s-decrease
  - fig7-mt-decrease-white-matter
  - fig9-r1-decrease
  criterion: The significant decrease maps of R2*, MT and R1 (M1 to M4), with tracts as in M5. Two parts. (1) In
    the optic radiation and in the superior occipitofrontal fascicle, all three parameters show a
    significant decrease (M6). (2) The R2* decreases coincide with MT decreases. "Coincident" is not
    defined; the readings are (a) more than half of the voxels with an R2* decrease also have a
    significant MT decrease, and (b) every structure named in fig6-r2s-decrease that has an R2* decrease
    also has an MT decrease. Reproduced when part 1 holds in both tracts and part 2 under one reading.
    Partially reproduced when one part holds, or part 1 in one tract only.
- id: fig7-mt-decrease-white-matter
  statement: MT decreases with age extensively in white matter, particularly in frontal and parietal
    regions, and in both hemispheres in the optic radiation, the genu and body of the corpus callosum and
    portions of the corticospinal tract. This indicates demyelination.
  source: Results, MT saturation; Figure 7
  quote: Extensive significant negative correlations between MT and age were identified within WM,
    particularly in frontal and parietal regions ( Fig. 7 ). Bilateral MT reduction occurred within the
    optic radiation, the genu and body of the corpus callosum, and portions of the corticospinal tract.
  statistics:
  - test: voxel-wise one-tailed t test on age in a multiple linear regression (SPM8)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, Gaussian random field theory
    n: 138 volunteers
  criterion: MT maps M1, model M2, one-tailed test for a decrease M3, in the WM mask M4. Two parts. (1) A
    decrease (M6) in both hemispheres in the optic radiation, genu, body and corticospinal tract (M5). (2)
    Frontal and parietal white matter lead, with lobes of white matter as in M5. The paper does not
    define "particularly"; the readings are (a) these two lobes hold more significant WM voxels than the
    temporal and the occipital lobe, and (b) a larger percentage of their WM voxels is significant than in
    those lobes. Reproduced when both parts hold, the second under one reading. Partially reproduced when
    one holds.
- id: mt-decrease-cortex-thalamus
  statement: MT also decreases with age in cortical regions and in the thalamus, there at focal central
    locations and along the medial and posterior periphery.
  source: Results, MT saturation; Figure 7
  quote: Significant negative correlations were also seen in cortical regions and in the thalamus both at
    focal central locations and along the medial and posterior periphery.
  statistics:
  - test: voxel-wise one-tailed t test on age in a multiple linear regression (SPM8)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, Gaussian random field theory
    n: 138 volunteers
  criterion: As fig7-mt-decrease-white-matter, in the GM mask, with AAL regions (M5); thalamic voxels that M4
    puts in the WM mask are tested there and shown too. Reproduced when cortical areas and the thalamus
    both show a decrease (M6). Partially reproduced when one does. The position of the thalamic voxels
    (centre, medial edge, posterior edge) is shown and described, as the paper gives no bounds for it.
- id: fig8-mt-decrease-regions
  statement: Mean MT falls with age in the grey matter of Heschl's gyri, the caudate nucleus, the cerebellum
    (crus I) and the thalamus, with similar patterns in the left and right hemisphere.
  source: Figure 8 legend
  quote: Significant decrease in magnetization transfer (MT) in Heschl gyri, the caudate nucleus, cerebellum
    (crus I), and thalamus as a function of age. Similar patterns were observed in the left (circles) and
    right (squares) hemisphere.
  criterion: For each AAL region and hemisphere, mean MT per person over GM voxels (M4, M5), and its age
    coefficient in the M2 model (M7). The two readings of the voxels in fig5-r2s-increase-regions apply
    (significant voxels, or all GM-masked voxels). Reproduced when each of the eight regional means falls
    with age and every one of the four regions contains voxels significant under M3 in both
    hemispheres. Partially reproduced when that holds for two or three regions. The slopes of both
    hemispheres are reported, since the paper does not test their similarity.
- id: mt-decrease-rate-range
  statement: Significant decreases of MT with age range from 0.0013 to 0.0031 percent per year.
  source: Results, MT saturation; Supplementary Figure 2B
  quote: The significant age-dependent decrease in MT ranged from 0.0013% to 0.0031% per year.
  expected:
  - quantity: smallest significant MT decrease
    value: 0.0013
    tolerance: 0.00013
    unit: percent (MT map units) per year
  - quantity: largest significant MT decrease
    value: 0.0031
    tolerance: 0.00031
    unit: percent (MT map units) per year
  criterion: Age coefficients (M7), as absolute values, of the MT model where the decrease is significant (M3).
    The unit that the range runs over is open. Readings are (a) AAL regions, each the mean over its
    significant GM voxels (Methods, Labeled analysis; Supplementary Figure 2B shows a rate for each
    region); (b) AAL regions, each over all its GM-masked voxels, among regions with a significant
    decrease; (c) single significant voxels in GM and WM; (d) the four regions of Figure 8, which the
    preceding sentence describes. Reproduced when, under one reading, all slopes lie between 0.00117 and
    0.00341, the range widened by 10% of each bound. Partially reproduced when at least 90% of them do.
    The smallest and largest slopes are reported against the expected values.
- id: suppfig2-mt-peak-t
  statement: In the grey matter of AAL areas with a significant MT decrease, the peak t score per area ranges
    from 5.7 to 13.9.
  source: Supplementary Figure 2 legend
  quote: Parameters of the linear fit to MT in gray matter masked areas defined by the AAL atlas that showed
    significant decrease with age. ... The peak t score within the ROIs ranged from 5.7 to 13.9.
  expected:
  - quantity: lowest regional peak t, MT decrease
    value: 5.7
    tolerance: 0.57
  - quantity: highest regional peak t, MT decrease
    value: 13.9
    tolerance: 1.39
  criterion: As suppfig1-r2s-peak-t, for the MT maps and the one-tailed test for a decrease (M3). Reproduced
    when the lowest and the highest regional peak are both within tolerance. Partially reproduced when
    one is. The lowest follows from the FWE threshold, so the highest carries the finding.
- id: mt-genu-faster-than-splenium
  statement: MT falls faster with age in the genu of the corpus callosum (0.0019 percent per year) than in the
    splenium (0.0005 percent per year).
  source: Results, MT saturation, last sentence
  quote: Post hoc comparison showed that the rate of MT reduction over the course of aging was significantly
    higher in the genu than the splenium at 0.0019% and 0.0005% per year, respectively ( p = 0.008).
  statistics:
  - about: rate of MT reduction, genu against splenium
    test: post hoc comparison (test not named)
    p: 0.008
  expected:
  - quantity: rate of MT decrease in the genu
    value: 0.0019
    tolerance: 0.00019
    unit: percent (MT map units) per year
  - quantity: rate of MT decrease in the splenium
    value: 0.0005
    tolerance: 0.00005
    unit: percent (MT map units) per year
  criterion: MT maps M1, WM mask M4, model M2, genu and splenium as M5 (the paper does not say how they were
    delineated). Mean MT per person in each, and its age coefficient (M7). The post hoc test is not
    described. Readings are (a) the within-person difference, genu minus splenium, regressed on age with
    the M2 covariates; (b) one regression on both regions' values with an age by region interaction,
    values treated as independent. A two-sided p < 0.05 is used and the one-sided p is shown, as the
    paper states neither. Reproduced when the genu falls significantly faster than the splenium
    and both rates are within tolerance under one combination of readings. Partially reproduced when the
    difference is significant but a rate is outside tolerance.
- id: genu-not-splenium
  statement: Significant reductions of both MT and R1 with age are seen in the genu of the corpus callosum but not
    in the splenium.
  source: Discussion, paragraph 2; Figure 7 (axial slice z = +10) and Figure 9 (axial slice z = +11)
  quote: Significant demyelination manifesting as reductions in both MT ( Fig. 7 , axial slice, z = +10) and R
    1 ( Fig. 9 , axial slice, z = +11) can be seen in the genu but not in the splenium
  statistics:
  - test: voxel-wise one-tailed t tests on age in a multiple linear regression (SPM8)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, Gaussian random field theory
    n: 138 volunteers
  criterion: The one-tailed tests for a decrease of MT and of R1 (M1 to M3) in the WM mask, with the genu and
    splenium as M5. The absence in the splenium is judged on this test alone. The extent examined is open.
    Readings are (a) the axial slices the sentence cites (MNI z = +10 for MT, +11 for R1), and (b) the
    whole structure. The cited slices are the better supported. Reproduced when both parameters have
    significant voxels in the genu and neither has any in the splenium. Partially reproduced when that
    holds for one parameter. The number of significant voxels and the mean slope in the splenium are given
    either way.
- id: fig9-r1-decrease
  statement: R1 decreases with age primarily along the optic radiation in both hemispheres and in the genu of the
    corpus callosum.
  source: Results, Longitudinal relaxation rate; Figure 9
  quote: and age were primarily identified bilaterally along the optic radiation and in the genu of the corpus
    callosum
  statistics:
  - test: voxel-wise one-tailed t test on age in a multiple linear regression (SPM8)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, Gaussian random field theory
    n: 138 volunteers
  criterion: R1 maps M1, model M2, one-tailed test for a decrease M3, masks M4, tracts M5. Reproduced when the left
    and the right optic radiation and the genu all show a decrease (M6). Partially reproduced when one or
    two of the three do. "Primarily" is not defined and no test is given for it; the share of all
    significant voxels that lies in these structures, and the percentage of each that is significant, are
    reported beside those of the other white matter structures of M5.
- id: r1-decrease-rate-range
  statement: Significant decreases of R1 with age range from 0.0007 to 0.0016 per second per year.
  source: Results, Longitudinal relaxation rate; Supplementary Figure 3B
  quote: ranged from 0.0007 to 0.0016 s −1 per year.
  expected:
  - quantity: smallest significant R1 decrease
    value: 0.0007
    tolerance: 0.00007
    unit: 1/s per year
  - quantity: largest significant R1 decrease
    value: 0.0016
    tolerance: 0.00016
    unit: 1/s per year
  criterion: Age coefficients (M7), as absolute values, of the R1 model where the decrease is significant (M3).
    The unit that the range runs over is open. Readings are (a) AAL regions, each the mean over its
    significant GM voxels (Methods, Labeled analysis; Supplementary Figure 3B shows a rate for each
    region); (b) AAL regions, each over all its GM-masked voxels, among regions with a significant
    decrease; (c) single significant voxels in GM and WM. Reproduced when, under one reading, all slopes lie
    between 0.00063 and 0.00176, the range widened by 10% of each bound. Partially reproduced when at least
    90% of them do. The smallest and largest slopes are reported against the expected values.
- id: suppfig3-r1-grey-matter
  statement: In grey matter, R1 decreases with age mainly in the thalamus, where on average 17% of voxels are
    significant; in every other AAL area it is less than 6%. Peak t scores per area range from 5.4 to 10.9.
  source: Supplementary Figure 3 legend
  quote: Across both hemispheres, a mean of 17% of thalamus voxels had a significant negative correlation with
    age. Less than 6% of consitutent voxels were significantly correlated for the other ROIs. The peak t
    score within the ROIs ranged from 5.4 to 10.9.
  expected:
  - quantity: thalamus voxels with a significant R1 decrease, mean of hemispheres
    value: 17
    tolerance: 1.7
    unit: percent
  - quantity: lowest regional peak t, R1 decrease
    value: 5.4
    tolerance: 0.54
  - quantity: highest regional peak t, R1 decrease
    value: 10.9
    tolerance: 1.09
  criterion: R1 maps, model and one-tailed test for a decrease in the GM mask (M1 to M4). Per AAL area, the
    percentage of voxels that is significant, averaged over the two hemispheres, and the peak t. The
    denominator can be read as (a) the area's GM-masked voxels (legend, "gray matter masked areas"), or (b)
    all voxels of the AAL area. Reproduced when, under one reading, the thalamus percentage and both peak t
    values are within tolerance and every other area is below 6%. Partially reproduced when the thalamus has
    the highest percentage of all areas but another of these parts fails.
- id: fig10a-pd-decrease
  statement: Effective proton density (PD*) decreases with age in the putamen, pallidum, caudate nucleus and red
    nucleus.
  source: Results, Effective proton density; Figure 10A
  quote: We identified negative correlations between effective proton density and age in the putamen, pallidum,
    caudate nucleus, and the red nucleus
  statistics:
  - test: voxel-wise two-tailed t test on age in a multiple linear regression (SPM8)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, Gaussian random field theory
    n: 138 volunteers
  criterion: PD* maps M1, model M2, test M3 for a decrease, in the GM and WM masks (M4), regions M5. Reproduced when
    all four structures show a decrease (M6). Partially reproduced when two or three do.
- id: fig10b-pd-increase
  statement: PD* increases with age in the optic radiation and in superior regions of white matter.
  source: Results, Effective proton density; Figure 10B
  quote: We also identified positive correlations between effective proton density and age in the optic radiation
    and superior regions of white matter
  statistics:
  - test: voxel-wise two-tailed t test on age in a multiple linear regression (SPM8)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, Gaussian random field theory
    n: 138 volunteers
  criterion: As fig10a-pd-decrease, for an increase, in the WM mask, with the optic radiation as M5. "Superior regions
    of white matter" is not defined. Readings are (a) WM voxels above the body of the corpus callosum, and
    (b) the WM of the frontal and parietal lobes (M5) above that level. Reproduced when the optic radiation
    and the superior white matter both show an increase (M6). Partially reproduced when one does.
- id: suppfig4-pd-grey-matter
  statement: In grey matter, PD* changes with age are mostly decreases. No AAL area has more than 1.2% of its voxels
    with a significant increase, while some have more than 10% with a significant decrease. Peak t scores
    per area range from 5.5 to 11.8.
  source: Supplementary Figure 4 legend
  quote: The mean percentage (across hemispheres) of the ROIs with more than 10% of constituent voxels showing a
    negative correlation with age are noted. No positive correlation had more than 1.2% of consituent voxels
    showing significance. The peak t score within the ROIs ranged from 5.5 to 11.8.
  expected:
  - quantity: highest percentage of an area's voxels with a significant PD* increase
    value: 1.2
    tolerance: 0.12
    unit: percent
  - quantity: lowest regional peak t, PD* change
    value: 5.5
    tolerance: 0.55
  - quantity: highest regional peak t, PD* change
    value: 11.8
    tolerance: 1.18
  criterion: PD* maps, model and tests in both directions in the GM mask (M1 to M4). Percentages per AAL area, averaged
    over hemispheres, with the two readings of the denominator in suppfig3-r1-grey-matter. The 1.2% is an
    upper bound, so a lower value also meets it. Reproduced when, under one reading, no area exceeds 1.32%
    for increases, at least one area exceeds 10% for decreases, and both peak t values are within tolerance.
    Partially reproduced when the two percentages hold but a peak t does not.
- id: pd-decrease-overlaps-r2s-increase
  statement: There is considerable overlap between the regions that show decreased PD* and those that show increased
    R2* with age, such as the basal ganglia.
  source: Discussion, paragraph on effective proton density (PD*), before the last paragraph
  quote: there is considerable overlap between regions, such as the basal ganglia, that show decreased PD* and
    increased R 2 *
  depends_on:
  - fig4-r2s-increase-deep-nuclei
  - fig10a-pd-decrease
  criterion: The significant PD* decrease and R2* increase maps (M1 to M4) in the AAL putamen, pallidum and caudate
    (M5). The paper gives no measure of overlap. Readings are (a) regions, each of the three shows both
    effects (M6), and (b) voxels, each of the three contains voxels significant in both maps. Reproduced when
    all three qualify under one reading. Partially reproduced when one or two do. The percentage of PD*
    decrease voxels that also have an R2* increase is reported.
- id: motor-cortex-iron-not-myelin
  statement: In the motor cortex R2* increases with age, indicating more iron, with no difference in myelin content.
  source: Discussion, paragraph 3 (interpretation of iron content)
  quote: Our data are indicative of significant iron increases in the motor cortex but no differences in myelin
    content.
  depends_on:
  - fig4-r2s-increase-cortex
  criterion: The R2* test for an increase and the MT test for a decrease (M1 to M4) in the GM mask. MT is the marker
    of myelin the paper names (Conclusions), and R1, which Figure 2 also uses for myelin, is shown as a
    variant. The region is the AAL precentral gyrus, as the preceding sentence speaks of "primary motor
    regions". The absence is judged on the MT test alone. Reproduced when the region has a significant R2*
    increase and no voxel with a significant MT decrease. Not reproduced when either fails. The percentage
    of significant voxels and the mean MT slope are given either way.
- id: demyelination-with-iron-only-red-nucleus
  statement: Decreased MT together with increased R2*, which could mean iron released from damaged oligodendrocytes, is
    not prevalent and is seen only in the red nucleus.
  source: Discussion, paragraph 3 (interpretation of iron content)
  quote: the pattern of age-dependent demyelination (decreased MT) concurrent with increased iron (R 2 *) that could be
    attributed to iron release from damaged oligodendrocytes was not prevalent in our healthy cohort but was
    seen only in the red nucleus of the mid-brain
  criterion: The voxels significant both for an MT decrease and for an R2* increase (M1 to M4), in GM and WM. The
    pattern is read voxel by voxel, because the paper itself reports both effects in the caudate as a region
    (Figures 5 and 8), which a reading by region would contradict. The red nucleus is from the WFU atlas
    (M5). Reproduced when the red nucleus contains such voxels and no voxel outside it does. Partially
    reproduced when the red nucleus contains them and they also occur elsewhere but make up less than 10% of
    the voxels with an R2* increase ("not prevalent"; the 10% is a choice made here, as the paper sets no
    bound). Where the other voxels lie is reported.
- id: hippocampus-no-r2s-increase
  statement: No age-dependent increase of R2* is seen in the hippocampus, unlike in earlier region of interest studies.
  source: Discussion, paragraph 4 (iron stores in the basal ganglia)
  quote: have also been reported for the hippocampus ( Bartzokis et al., 2007; Rodrigue et al., 2013 ). We did not see
    such correlations
  criterion: A claim of absence, judged on the paper's voxel-wise test for an R2* increase (M1 to M4) in the AAL
    hippocampus (M5), left and right. Reproduced when no voxel is significant; not reproduced when any is.
    The number of significant voxels and the age slope of mean hippocampal R2* are given either way.
- id: nonlinear-mt-after-60
  statement: The fall of MT appears nonlinear, with a sharp decrease after the age of 60 in Heschl's gyri, the caudate
    nucleus, the cerebellum (crus I) and the thalamus.
  source: Figure 8 legend; Discussion, paragraph on nonlinear trajectories
  quote: There appear to be nonlinear effects and rapid decline after 60 years in all regions.
  depends_on:
  - fig8-mt-decrease-regions
  criterion: The paper sees this in the plots of Figure 8 and makes no test. The regional means are those of
    fig8-mt-decrease-regions, with its readings of the voxels. Readings of the finding are (a) the slope of MT
    on age is more negative in people older than 60 than in people of 60 or younger, and (b) a quadratic age
    term added to the M2 model is negative, so that the decline speeds up. Reproduced when one reading holds in
    direction in all four regions (mean of hemispheres). Partially reproduced when it holds in two or three.
    The p-values are shown but do not decide, since the paper gives none.
- id: nonlinear-r2s-putamen
  statement: The R2* profile of the putamen shows nonlinear age dependence early in adult life, in keeping with slower
    iron accumulation in this structure.
  source: Discussion, paragraph on nonlinear trajectories; Figure 5
  quote: Early nonlinear age-dependence is also seen in the R 2 * profile in the putamen ( Fig. 5 )
  depends_on:
  - fig5-r2s-increase-regions
  criterion: The paper sees this in the plot of Figure 5, makes no test, and does not say in which direction the
    curve bends or what ages are early. The regional mean is that of fig5-r2s-increase-regions, with its readings
    of the voxels. The reading the text allows is a departure from the straight line, tested by adding a
    quadratic age term to the M2 model. Reproduced when this term has two-sided p < 0.05 in the putamen (mean
    of hemispheres), a level the paper uses elsewhere. The direction of the curvature is reported, with a
    smoothed plot against age.
- id: scanner-negligible
  statement: Few voxels differ between the two scanners, at most less than 0.07% of the analysed volume in any map. They
    occur for R2* in GM and WM, for MT in WM, and for PD* and R1 in GM.
  source: Results, Scanner differences
  quote: A small number of voxels showed significant differences between the 2 scanners used for data acquisition. In all
    cases, these were randomly distributed across the brain and maximally encompassed less than 0.07% of the
    analyzed volume.
  statistics:
  - test: voxel-wise F test on scanner in a multiple linear regression (SPM8)
    p: 0.05
    p_relation: "<"
    corrected: family-wise error, Gaussian random field theory
    n: 69 volunteers on each scanner
  expected:
  - quantity: largest share of the analysed volume with a scanner difference
    value: 0.07
    tolerance: 0.007
    unit: percent
  - quantity: peak F, R2* in GM
    value: 31.00
    tolerance: 3.1
  - quantity: peak F, R2* in WM
    value: 27.19
    tolerance: 2.719
  - quantity: peak F, MT in WM
    value: 39.66
    tolerance: 3.966
  - quantity: peak F, PD* in GM
    value: 35.23
    tolerance: 3.523
  - quantity: peak F, R1 in GM
    value: 58.05
    tolerance: 5.805
  criterion: F test on the scanner regressor of the M2 model for each of the four maps and the VBM maps (M1), at FWE p < 0.05
    in each mask (M3, M4). The 0.07% is an upper bound, so a lower share also meets it. "Analyzed volume" can be
    read as (a) the GM and WM masks together, or (b) the mask in which the voxels lie. Reproduced when, under one
    reading, no map has a share above 0.077% and at least four of the five peak F values are within tolerance.
    Partially reproduced when the share holds and fewer peaks do. The voxel counts the paper gives (3 and 2 for
    R2*, 383 for MT, 31 for PD*, 121 and 5 for R1) are shown for comparison only, as the voxel size of the
    normalized maps is not stated. "Randomly distributed" is described from the cluster positions.
- id: scanner-no-effect-maps
  statement: No voxel differs between the scanners for MT in GM, for PD* and R1 in WM, or for grey matter volume.
  source: Results, Scanner differences
  quote: but no voxels were identified in GM. ... in the GM sub-class of the PD* maps but none in WM. ... but none in WM and
    no voxels were identified in the VBM analysis
  statistics:
  - test: voxel-wise F test on scanner in a multiple linear regression (SPM8), no significant voxel
    p: 0.05
    p_relation: ">"
    corrected: family-wise error, Gaussian random field theory
    n: 69 volunteers on each scanner
  criterion: A claim of absence, judged on the F test of scanner-negligible at FWE p < 0.05, in four analyses, which are MT in
    GM, PD* in WM, R1 in WM and VBM in GM. Reproduced when none has a significant voxel. Partially reproduced when
    two or three have none. Peak F and the number of significant voxels are given either way.
- id: spinal-cord-area
  statement: The mean cross-sectional area of the upper cervical spinal cord is 79.2 mm2 (SD 7.2).
  source: Results, Spinal cord
  quote: The measured spinal cord area was 79.2 ± 7.2 mm 2 (mean ± standard deviation).
  expected:
  - quantity: spinal cord area, mean
    value: 79.2
    tolerance: 7.92
    unit: mm2
  - quantity: spinal cord area, standard deviation
    value: 7.2
    tolerance: 0.72
    unit: mm2
  criterion: Area as in Methods, Age-related differences in the spinal cord. Region growing from the centre of C2 on the
    averaged T1-weighted volume, stopped at a 25% drop in signal, 15 slices upward, each area multiplied by the
    cosine of the through-plane angulation, then averaged. The mean tolerance is 10%, since the SD is a spread
    between people. Reproduced when both values are within tolerance. Partially reproduced when the mean is.
- id: spinal-cord-area-men-women
  statement: The spinal cord area is larger in men (80.7 mm2) than in women (76.6 mm2).
  source: Results, Spinal cord
  quote: The cord area was significantly larger in men (80.7 ± 6.1 mm 2 vs. 76.6 ± 6.9 mm 2 , p < 0.01, t score = 3.28)
  statistics:
  - test: one-tailed t test
    statistic: t = 3.28
    p: 0.01
    p_relation: "<"
  depends_on:
  - spinal-cord-area
  expected:
  - quantity: spinal cord area, men
    value: 80.7
    tolerance: 8.07
    unit: mm2
  - quantity: spinal cord area, women
    value: 76.6
    tolerance: 7.66
    unit: mm2
  criterion: One-tailed t test that the area is larger in men, threshold p < 0.05 (Methods, Age-related differences in the
    spinal cord). The model is open. Readings are (a) a linear regression on gender and age, since the section
    describes linear regression, and (b) a two-sample t test. Reproduced when men are larger at p < 0.05 and both
    means are within tolerance. Partially reproduced when only the test holds.
- id: spinal-cord-area-no-age-decrease
  statement: The spinal cord area does not decrease significantly with age.
  source: Results, Spinal cord
  quote: but did not significantly decrease with age
  statistics:
  - test: linear regression, one-tailed t test
    p: 0.05
    p_relation: ">"
  depends_on:
  - spinal-cord-area
  criterion: A claim of absence, judged on a linear regression of cord area on age with a one-tailed t test for a decrease,
    threshold p < 0.05 (Methods, Age-related differences in the spinal cord). Which other regressors were in the
    model is open. Readings are (a) age alone, (b) age with gender, and (c) the four regressors of M2. Reproduced
    when the decrease is not significant and not reproduced when it is. The slope is given either way.
- id: spinal-cord-r2s-increase
  statement: R2* in the spinal cord increases with age, by 0.031 per second per year.
  source: Results, Spinal cord
  quote: Linear regression showed a significant increase in spinal cord R 2 * with age ( p < 0.05, linear coefficient = 0.031s
    −1 per year, t score = 2.91)
  statistics:
  - test: linear regression, one-tailed t test
    statistic: t = 2.91
    p: 0.05
    p_relation: "<"
  expected:
  - quantity: age coefficient of spinal cord R2*
    value: 0.031
    tolerance: 0.0031
    unit: 1/s per year
  criterion: Mean R2* in the cord segments along the cord tract (bilaterally spanning 45 degrees posteriorly about the
    midpoint of the cord) over the 15 slices, regressed on age, with a one-tailed t test for an increase, p < 0.05
    (Methods, Age-related differences in the spinal cord). The readings of the model in
    spinal-cord-area-no-age-decrease apply. Reproduced when the increase is significant and the coefficient
    within tolerance under one of them. Partially reproduced when only the increase is significant.
- id: spinal-cord-mt-no-decrease
  statement: MT in the spinal cord does not change significantly with age.
  source: Results, Spinal cord
  quote: Linear regression showed a significant increase in spinal cord R 2 * with age ... but not MT
  statistics:
  - test: linear regression, one-tailed t test
    p: 0.05
    p_relation: ">"
  criterion: A claim of absence, judged on a linear regression of mean cord MT, from the segments of
    spinal-cord-r2s-increase, on age, with a one-tailed t test for a decrease, p < 0.05 (Methods, Age-related
    differences in the spinal cord). The readings of the model in spinal-cord-area-no-age-decrease apply.
    Reproduced when the decrease is not significant and not reproduced when it is. The slope is given either way.
- id: head-position-related-to-age
  statement: Head position in the scanner (translation in y and z, rotation about x) is systematically related to age, but
    orientation changes by only about 0.17 degrees per year, too little to explain the R2* differences.
  source: Discussion, paragraph on head position in the scanner
  quote: Head position in the scanner, specifically translation in y and z and rotation about x, was systematically related to
    age ... However, the average change in head orientation was only circa 0.17° per year.
  expected:
  - quantity: change in head orientation with age
    value: 0.17
    tolerance: 0.017
    unit: degrees per year
  criterion: The paper does not describe how position was measured or tested. The rigid-body position of each head in scanner
    coordinates relative to MNI space is the reading the text supports, as it names translations and a rotation
    about x. Each of the three is regressed on age, (a) alone or (b) with the other regressors of M2. Reproduced
    when all three are related to age at two-sided p < 0.05 (the level the paper uses elsewhere) and the slope of
    rotation about x is within tolerance under one reading. Partially reproduced when rotation about x is
    related to age but another part fails. The resulting bound on R2* (0.008 per second per year) comes from a
    published model (Bender and Klose, 2010) and is not tested.
EOF
python tools/claims_check.py claims/callaghan-2014.yaml paper/*.txt; grep -nE '—|\brather\b' claims/callaghan-2014.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/callaghan-2014.yaml'))['claims'];ids={x['id'] for x in c}
for k in('quote','inferred','statistics','criterion','expected'):print(k,sum(k in x for x in c))
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short; grep -n "Callaghan\|author" paper/*.txt | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/f.py <<'E'
import re
p='claims/callaghan-2014.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:60]); s=s.replace(a,b)
r('''# Claims for Callaghan, Freund, Draganski, Anderson, Cappelletti, Chowdhury, Diedrichsen, FitzGerald,
# Smittenaar, Helms, Lutti & Weiskopf (2014), "Widespread''','''# Claims for Callaghan et al. (2014), "Widespread''')
for i in('scanner-no-effect-maps','spinal-cord-area-no-age-decrease','spinal-cord-mt-no-decrease'):
    a=s.index('- id: '+i+'\n'); b=s.find('\n- id: ',a); b=len(s) if b<0 else b
    blk=s[a:b]; new,n=re.subn(r'  statistics:\n(?:  - .*\n|    .*\n)+','',blk,count=1); assert n==1
    s=s[:a]+new+s[b:]
a=s.index('The measure is the percentage of the area\'s GM'); b=s.index('Reproduced when both parts',a)
s=s[:a]+'''The measure is the percentage of GM voxels that is
    significant, by which the Supplementary Figure 1 legend orders the regions. The paper does not define
    "particularly"; the part is read as a larger percentage in the motor area (mean of hemispheres) than in
    each of the four lobes taken whole. '''+s[b:]
a=s.index('make up less than 10% of'); b=s.index('Where the other voxels lie',a)
s=s[:a]+'''make up less than half of
    the voxels with an R2* increase, the plain sense of "not prevalent", for which the paper sets no bound.
    '''+s[b:]
r('''  statistics:
  - test: voxel-wise one-tailed t tests on age in''','''  statistics:
  - about: decrease of MT and of R1 in the genu
    test: voxel-wise one-tailed t tests on age in''')
open(p,'w').write(s)
E
python $TMPDIR/f.py && python tools/claims_check.py claims/callaghan-2014.yaml paper/*.txt
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/callaghan-2014.yaml'))['claims']
for k in('quote','inferred','statistics','criterion','expected'):print(k,sum(k in x for x in c))
for x in c:
  if x['id'] in('fig4-r2s-increase-cortex','demyelination-with-iron-only-red-nucleus','scanner-no-effect-maps','spinal-cord-mt-no-decrease','genu-not-splenium'):print(x)
E
grep -nE '—|\brather\b' claims/callaghan-2014.yaml; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/callaghan-2014.yaml` is written and passes the quote checker with 0 problems. I did not commit anything.

**Text read**
- I read the open access article from PubMed Central (PMC4024196, JATS flattened to text). It has the main text, Methods, figure legends, Table 1 and the legends of Supplementary Figures 1 to 4.
- The paper links no code, so code settles none of the open details.
- Of the dataset I saw only its OpenNeuro title and description. The description says it holds processed maps only, with no raw data.

**Counts**

| | Claims |
|---|---|
| Total | 41 |
| With a quote | 38 |
| With an `inferred` note (Table 1 numbers) | 3 |
| With statistics | 15 |
| With expected values | 17 |
| With a criterion | 41 |

**Details the paper leaves open, with the readings named**
- **Two-tailed tests (R2\*, PD\*):** each direction at family-wise error (FWE) p < 0.05, as the figure legends suggest, or at 0.025.
- **VBM test:** its tail is not stated. The readings are one-tailed for a decrease, or two-tailed.
- **Intracranial volume:** the recorded value, or the sum of the segmented tissue volumes.
- **White matter tracts and lobes:** no atlas is named. Tracts are read from the anatomy on the mean MT map or from a published atlas. Lobes are read from the WFU toolbox labels or the nearest AAL area.
- **Slope ranges for R2\*, MT and R1:** they may run over region means of significant voxels, whole grey matter regions, or single voxels. MT also has the four Figure 8 regions as a reading.
- **Voxels behind regional means and percentages:** significant voxels only, all grey matter voxels, or all voxels of the region, as each claim allows.
- **Genu against splenium (p = 0.008):** the test is not named. The readings are the within-person difference regressed on age, or an age by region interaction.
- **Table 1, Khalil rows:** median or mean, and how the 93 age-matched people were chosen.
- **Spinal cord models:** the other regressors are not stated. For the age tests the readings are age alone, age with gender, or all four regressors.
- **Words without a definition:** "primarily", "particularly", "extensive", "coincident", "overlap", "superior regions" and "not prevalent" each have a reading in their criterion.
- **Nonlinear effects and head position:** the paper describes no test, so the criteria name readings and say so.

**For the second reader to check**
- A few cut-offs are mine, mainly for partial outcomes. Examples are 11 of 12 values for the Peran rows, 90% of slopes inside a range, and four of five peak F values.
- The three spinal cord "no effect" and scanner "no effect" claims carry no statistics, because the paper prints no p-value for them.

**Missing from the paper's supplied text**
- No figure images were supplied, main or supplementary. The per-region slopes and percentages drawn in the supplementary bars could not be read, so no claim states them.
- The voxel size of the normalized maps and the number of people in the spinal cord analysis are not given.
- The printed cord areas do not fit together. The overall mean is 79.2 mm², but the means for men and women, weighted by the full cohort, give 78.1. This is noted in the file.

## End of run

11 turns, 4 minutes, $1.35 at API prices, result: success.
