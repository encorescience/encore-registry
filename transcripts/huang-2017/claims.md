# huang-2017 · claims · run 49154255785

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/ tools/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 157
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
[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat paper/tes-1.data-description.txt; wc -c paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.18834.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.18834.txt",
 "offset": 169,
 "limit": 215
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "archive: crcns" claims/*.yaml | head -3; grep -A3 "^dataset:" $(grep -l "archive: crcns" claims/*.yaml | head -1); ls papers/datasets/ | grep -i huang; cat papers/datasets/huang-2017.yaml 2>/dev/null; sed -n 1,60p tools/claims_check.py
```

```
claims/bruno-2017.yaml
claims/deweese-2004.yaml
claims/eyherabide-2008.yaml
dataset:
  archive: crcns
  id: apl-1
  doi: 10.6080/K0SN074B
huang-2017.yaml
huang-2025.yaml
zhuang-2025.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.7554/elife.18834
title: Measurements and models of electric fields in the in vivo human brain during transcranial electric
  stimulation
datasets:
- archive: crcns
  id: tes-1
  relation: primary
"""Check a claims file against the full text of its paper.
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1))" | head -200; sed -n 1,30p claims/bruno-2017.yaml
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
[... 210 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['\$defs'],indent=1)); print([k for k in d['properties']])"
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

**Agent calls Write**

```json
{
 "file_path": "claims/huang-2017.yaml",
 "content": "# Claims for Huang, Liu, Lafon, Friedman, Dayan, Wang, Bikson, Doyle, Devinsky & Parra (2017),\n# eLife 6:e18834, \"Measurements and models of electric fields in the in vivo human brain during\n# transcranial electric stimulation\", doi:10.7554/elife.18834, on CRCNS data set tes-1\n# (doi:10.6080/K0XW4GQ1).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-13,\n# protocol as stated in docs/protocol.md (Reader), version pilot-20.\n#\n# Text read: the version of record (PMC5370189, open access), JATS XML flattened to text under\n# paper/: main text, Materials and methods, the legends of Figures 1 to 9, of Figure 8, figure\n# supplement 1 and of Figure 5, source data 1 (animations), and Table 1. The paper has no other\n# supplementary file. No PDF was supplied. The text of the Figure 2 legend lacks its panel A (the\n# P014 montages), so the positions of the P014 montages B to D are not given in words.\n# The published correction (eLife 2018, doi:10.7554/eLife.35178) was not supplied and was not\n# read. The data set's descriptor says its voltages were updated to follow that correction, so\n# numbers recorded here are those of the original version of record and may differ from the\n# corrected ones. The descriptor (paper/tes-1.data-description.txt) was read only to know what\n# the data set holds; no claim comes from it.\n#\n# Code: the paper links no analysis code. Models were built with SPM8, ScanIP v4.2 and Abaqus\n# v6.11 and fitted with Matlab's Pattern Search (Methods, Computational current-flow models).\n#\n# Data the paper used (Methods, Human subjects and intracranial recording setup; Voltage and\n# projected electric field measurements). Ten epilepsy patients, P03 to P011 and P014 (P012 and\n# P013 enrolled but excluded). Subdural grids (8 x 8, 10 mm spacing, 2.3 mm contacts), strips\n# (1 x 8 or 12) and depth electrodes (1 x 8 or 12, 5 mm spacing, mostly around hippocampus),\n# referenced to a subgaleal strip. 1380 electrodes recorded, 1205 used after removing electrodes\n# with 60 Hz interference or clipping (per subject, used/recorded, P03 118/124, P04 112/124, P05\n# 118/124, P06 117/124, P07 78/80, P08 116/120, P09 184/250, P010 101/124, P011 111/118, P014\n# 150/192). Stimulation was sinusoidal through 2 x 2 cm pads at Fpz and Oz (mid-line montage);\n# P014 had four montages (P014A to P014D). Except for the frequency test, magnitudes come from\n# 1 Hz stimulation at 0.25 to 1 mA, from fitting a sinusoid per electrode, divided by the current\n# to correspond to 1 mA. Mean and SD per electrode over sessions where more than one session\n# exists (all but P04 and the last two P014 montages). Recorded at 512 Hz, 0.16 to 250 Hz band.\n# For each subject a finite element model from the pre-op MRI registered to the post-op MRI;\n# electrode coordinates from pre- and post-op MRI. The data set's descriptor says it holds 14\n# individuals and 1846 electrodes, more than the paper's ten, with MRIs, segmentations, electrode\n# MNI and voxel coordinates and one fitted voltage magnitude per electrode (NaN when discarded),\n# and \"Corrected\" files for P03, P08, P09 and P014 whose occipital stimulation electrode was moved\n# after publication. Raw recordings and model predictions are not in it.\n#\n# Methods used in the criteria, from the paper. Projected electric field (Methods, Voltage and\n# projected electric field measurements) is the voltage difference between an electrode and the\n# closest electrode on the same grid or strip within 10 mm (cortical) or 5 mm (depth), divided by\n# their distance, in V/m. Validation (Methods, Validation criteria) is the Pearson r between\n# recorded and predicted values, and the slope s of the least-squares fit with prediction as the\n# independent and measurement as the dependent variable, after subtracting the mean across\n# electrodes from both. Model comparisons are pairwise t-tests over subjects (Figures 8 and 9);\n# for slopes the test is on |s - 1|. The degrees of freedom the paper reports fix the unit: t(12)\n# is 13 subject-montages (P03 to P011 and P014A to P014D), t(10) the same without P04 and P06,\n# t(89) the 90 cross-subject comparisons. Literature conductivities (S/m) are GM 0.276, WM\n# 0.126, CSF 1.65, skull 0.01, scalp 0.465, air 2.5e-14, gel 0.3, electrode 5.9e7, spongiosa\n# 0.02865, compacta 0.0064, drain and electrode strips below 1e-14 (Methods, Conductivity\n# optimization). Optimal conductivities minimize Equation 1 (mean square error of mean-subtracted\n# projected fields) over scalp, skull and brain conductivity with CSF fixed at 1.65 and GM/WM fixed\n# at 2.19, by Pattern Search stopped after 300 evaluations, on the realistic model (RM).\n#\n# Details the paper leaves open, used in several criteria. (1) Whether the paper's p-values come\n# from one- or two-sided tests; read as two-sided, the usual default. (2) Whether t-tests on\n# correlations use r or Fisher's z of r; both readings are named. (3) Which inter-electrode\n# distance divides the voltage difference, the localized coordinates or the nominal spacing (10 mm\n# grids and strips, 5 mm depth); both readings are named. (4) Whether each electrode contributes\n# its own pair, so mutual closest pairs count twice, or each pair counts once; both are named\n# (the reported N of 45 for P03, against 118 usable electrodes, may help decide). (5) Whether the\n# data set's original or \"Corrected\" files are used; the paper's results predate the correction,\n# so the original files are the main reading and the corrected files a variant. (6) Pattern\n# Search starting point and bounds; literature values as the start is the standard choice, named\n# as an assumption.\nschema_version: 2\npaper: doi:10.7554/elife.18834\nclaims:\n- id: electrode-counts\n  statement: Of 1380 intracranial electrodes recorded in the ten subjects, 1205 were usable after\n    discarding those with strong 60 Hz interference or clipping, with the per-subject counts the\n    Methods list.\n  source: Methods, Voltage and projected electric field measurements, paragraph 1\n  quote: In total we were able to use 1205 electrodes among a total of 1380 electrodes\n  expected:\n  - quantity: usable electrodes, ten subjects\n    value: 1205\n    tolerance: 0\n    unit: electrodes\n  - quantity: recorded electrodes, ten subjects\n    value: 1380\n    tolerance: 0\n    unit: electrodes\n  criterion: Usable electrodes are those with a voltage value (not discarded); per subject the\n    counts are P03 118/124, P04 112/124, P05 118/124, P06 117/124, P07 78/80, P08 116/120, P09\n    184/250, P010 101/124, P011 111/118, P014 150/192 (Methods). The counts are exact, so the\n    tolerance is zero. The paper does not say how P014's four montages are counted; readings are\n    (a) electrodes usable in any montage, (b) electrodes usable in P014A, (c) electrodes usable in\n    every montage. Reproduced when the totals and at least eight of the ten subject counts match\n    under one reading; partially reproduced when the recorded totals match but usable counts\n    differ, which the correction of the data (see the opening comment) could explain, and the\n    difference is reported.\n- id: fig3a-linear-with-intensity\n  statement: Intracranial voltages increase linearly with stimulation intensity up to 1 mA in P03,\n    with some channels saturating above 1.5 mA because of the clinical amplifier's range.\n  source: Results, Intracranial voltage recordings, paragraph 1; Figure 3A\n  quote: Voltage recordings at multiple intracranial recording locations are linear with\n    stimulation intensity up to 1 mA in this subject\n  criterion: The paper shows this in a figure and gives no measure of linearity. Open, with\n    readings (a) a straight line through the origin fits each electrode's magnitude against\n    current from 0.25 to 1 mA with R squared above 0.95 for at least 90% of electrodes, (b) the\n    1 mA-calibrated magnitudes from sessions at different currents agree within the 0.11 mV\n    precision the paper reports. Needs magnitudes at several currents for P03; the data set's\n    descriptor lists one calibrated value per electrode.\n- id: fig3b-frequency-drop\n  statement: Recorded voltage magnitude drops modestly with stimulation frequency, by about 25% at\n    100 Hz, which the authors attribute to the recording equipment (confirmed in saline); the\n    tissue gain is uniform from 1 to 10 Hz.\n  source: Results, Intracranial voltage recordings, paragraph 1; Figure 3B\n  quote: A modest drop in magnitude was observed with increasing frequency (25% at 100 Hz;\n    Figure 3B ), which we ascribe to a non-uniform gain across frequencies for the measurement\n    equipment and electrodes as confirmed with recording of voltages in saline\n  expected:\n    quantity: drop in voltage magnitude at 100 Hz relative to 1 Hz\n    value: 25\n    tolerance: 2.5\n    unit: percent\n  criterion: The drop is 1 minus the ratio of the 100 Hz to the 1 Hz magnitude, for P03. Open is\n    how it is summarized across electrodes; readings are the mean and the median of per-electrode\n    drops, and the drop of the electrode-averaged magnitude. Needs magnitudes at several\n    frequencies, which the data set's descriptor does not list.\n- id: fig3c-stability\n  statement: Repeated measurements minutes apart are stable; the variability sets a precision of\n    plus or minus 0.11 mV for 1 mA stimulation (SD pooled across electrodes and subjects).\n  source: Results, Intracranial voltage recordings, paragraph 1; Figure 3C\n  quote: the variability observed here sets the lower limit in precision one can expect to ±0.11\n    mV for 1 mA stimulation (standard deviation pooled across electrodes and subjects\n  expected:\n    quantity: pooled SD of repeated voltage measurements, calibrated to 1 mA\n    value: 0.11\n    tolerance: 0.011\n    unit: mV\n  criterion: Per electrode, the SD across sessions of the 1 mA-calibrated magnitude, for all\n    subjects with more than one session (all but P04 and the last two P014 montages). Pooling is\n    open; readings are (a) the square root of the mean variance, (b) the mean SD, (c) the median\n    SD. Needs per-session values, which the data set's descriptor does not list.\n- id: voltage-correlation\n  statement: Recorded voltages correlate closely with those predicted by the calibrated\n    individual models in every subject, r = 0.94 plus or minus 0.04 (mean and SD across\n    subjects).\n  source: Results, Measurements and predictions of electric field, paragraph 1; Figure 5D\n  quote: The same is true for all subjects resulting in high Pearson correlation coefficients, r =\n    0.94 ± 0.04\n  expected:\n  - quantity: mean across subjects of Pearson r, recorded against predicted voltage\n    value: 0.94\n    tolerance: 0.04\n  criterion: For each subject the realistic model (RM) with individually optimized conductivities\n    (Methods, Conductivity optimization), the potential at the brain mesh node closest to each\n    electrode, mean across electrodes subtracted from recorded and predicted values, Pearson r.\n    Tolerance is the SD across subjects the paper reports. Open is whether P014's four montages\n    count as four values or one; readings are ten subjects (P014A only, or the P014 montages\n    averaged) and 13 subject-montages. Reproduced when the mean r is within tolerance under one\n    reading.\n- id: fig5e-p03-field-correlation\n  statement: For P03 the measured and predicted projected electric fields correlate with r = 0.86\n    (p = 1e-14, N = 45 pairs), lower than for the raw potentials.\n  source: Results, Measurements and predictions of electric field, paragraph 1; Figure 5E\n  quote: As expected, the correlation of predicted and measured electric fields is lower than for\n    the raw potentials (here r = 0.86, p = 10 −14 , N = 45)\n  statistics:\n  - test: Pearson correlation\n    statistic: r = 0.86\n    p: 1.0e-14\n    n: 45 electrode pairs in P03\n  expected:\n  - quantity: Pearson r, measured against predicted projected field, P03\n    value: 0.86\n    tolerance: 0.086\n  - quantity: electrode pairs, P03\n    value: 45\n    tolerance: 4.5\n    unit: pairs\n  criterion: Projected fields as in the opening comment, for P03 with the optimized-conductivity\n    RM (Figure 5E is the best fit, Results, Model calibration). Readings for the distance and for\n    the counting of pairs are those listed in the opening comment (details 3 and 4). Reproduced\n    when r and N are within tolerance and p < 0.001 under one reading. The pair count can be\n    checked from the recordings alone.\n- id: field-correlation-per-subject\n  statement: Across the ten subjects the correlation of measured and predicted projected fields\n    with individually optimized models is r = 0.81 plus or minus 0.09, and with the median\n    conductivities r = 0.78 plus or minus 0.10.\n  source: Results, Measurements and predictions of electric field, paragraph 1; Discussion, Model\n    validation, paragraph 2; Figure 8B\n  quote: The individualized models at 1 mm 3 resolution provide predictions that correlated with\n    measured electric field intensities ( r = 0.81 ± 0.09) across the ten subjects ( Figure 8B\n    ) ... Indeed, when using a single set of values (median) we find similar performance ( r =\n    0.78 ± 0.10)\n  expected:\n  - quantity: mean r across subjects, optimal conductivities\n    value: 0.81\n    tolerance: 0.09\n  - quantity: mean r across subjects, median conductivities\n    value: 0.78\n    tolerance: 0.1\n  criterion: Pearson r of mean-subtracted projected fields per subject (Methods, Validation\n    criteria), RM with each subject's optimal conductivities, and RM with the median of the\n    optimal conductivities across P03 to P011 and P014. Tolerances are the SDs the paper reports.\n    Readings for P014 are ten subjects or 13 subject-montages (Figure 8 plots P014A to P014D);\n    readings for pairs as in the opening comment. Reproduced when both means are within\n    tolerance under one reading.\n- id: fig5fg-pooled-correlation\n  statement: Pooling all subjects, measured and predicted projected fields correlate with r = 0.86\n    for cortical electrodes (p = 1e-118, N = 405) and r = 0.88 for depth electrodes (p = 1e-54, N\n    = 164).\n  source: Results, Measurements and predictions of electric field, paragraph 1; Figure 5F and 5G\n  quote: When collapsing all recordings across subjects ( Figure 5F/G ) we find correlation between\n    measured and predicted field projections of r = 0.86 ( p = 10 −118 , N = 405) and r = 0.88 (p =\n    10 −54 , N = 164) for cortical and depth electrodes respectively\n  statistics:\n  - about: cortical electrodes\n    test: Pearson correlation\n    statistic: r = 0.86\n    p: 1.0e-118\n    n: 405 cortical electrode pairs, all subjects\n  - about: depth electrodes\n    test: Pearson correlation\n    statistic: r = 0.88\n    p: 1.0e-54\n    n: 164 depth electrode pairs, all subjects\n  expected:\n  - quantity: pooled r, cortical\n    value: 0.86\n    tolerance: 0.086\n  - quantity: pooled r, depth\n    value: 0.88\n    tolerance: 0.088\n  - quantity: cortical pairs\n    value: 405\n    tolerance: 40.5\n    unit: pairs\n  - quantity: depth pairs\n    value: 164\n    tolerance: 16.4\n    unit: pairs\n  criterion: Mean-subtracted projected fields from each subject's optimized-conductivity RM,\n    pooled over subjects. Open beyond details 3 and 4 of the opening comment is which P014\n    montages enter; readings are P014A only and all four montages. Reproduced when both r and\n    both N are within tolerance and both p < 1e-10 under one reading; partially reproduced when\n    the r values hold and the N values do not. The pair counts can be checked from the\n    recordings alone.\n- id: depth-fields-as-strong\n  statement: Measured field projections in depth electrodes are nearly as strong as in cortical\n    electrodes, with SDs across electrodes of 0.059 V/m (cortical) and 0.065 V/m (depth).\n  source: Results, Measurements and predictions of electric field, paragraph 1; Figure 5F and 5G\n  quote: Note also that the measured field projections in depth electrodes are nearly as strong as\n    in cortical electrodes ( Figure 5F vs. Figure 5G ; standard deviation of measured field\n    projections across electrodes are 0.059 V/m and 0.065 V/m, respectively)\n  expected:\n  - quantity: SD of measured projected field, cortical electrodes pooled over subjects\n    value: 0.059\n    tolerance: 0.0059\n    unit: V/m\n  - quantity: SD of measured projected field, depth electrodes pooled over subjects\n    value: 0.065\n    tolerance: 0.0065\n    unit: V/m\n  criterion: From the recordings alone. Projected fields as in the opening comment, at 1 mA,\n    pooled over the ten subjects; the SD over all cortical pairs and over all depth pairs. Open\n    are details 3 to 5 of the opening comment, whether each subject's mean field is subtracted\n    before pooling (Methods, Validation criteria, subtracts it for comparisons), and which P014\n    montages enter (P014A only, or all four). Reproduced when both SDs are within tolerance under\n    one reading; partially reproduced when the depth SD is at least 90% of the cortical SD but a\n    value is out of tolerance.\n- id: fig6a-max-field-midline\n  statement: With calibrated models, maximal field intensity in the brain for the mid-line montage\n    is 0.28 plus or minus 0.06 V/m at 1 mA across the ten subjects, so 0.56 V/m at 2 mA.\n  source: Results, Estimated stimulation magnitude across the brain, paragraph 1; Figure 6A\n  quote: Maximal field intensities for the mid-line configuration ( Figure 1 ) are 0.28 V/m ± 0.06\n    V/m across the ten subjects ( Figure 6A )\n  expected:\n    quantity: mean across subjects of maximal field magnitude, mid-line montage, 1 mA\n    value: 0.28\n    tolerance: 0.06\n    unit: V/m\n  criterion: Field magnitude in every 1 mm3 brain voxel of each subject's RM with optimal\n    conductivities, maximum per subject, mean across subjects (P014A for P014). Tolerance is the\n    reported SD. Open is which voxels form the brain; readings are gray and white matter, and\n    gray matter only. Reproduced when the mean is within tolerance under one reading.\n- id: p014-lateral-montages\n  statement: For P014 montages away from the mid-line, maximum field on cortex at 1 mA is 0.25 V/m\n    (fronto-lateral) and 0.10 V/m (lateral occipital).\n  source: Results, Estimated stimulation magnitude across the brain, paragraph 1; Figure 2A and\n    6A\n  quote: maximum intensity on cortex for 1 mA stimulation was 0.25 V/m and 0.10 V/m at the\n    fronto-lateral and lateral occipital locations respectively\n  expected:\n  - quantity: maximum cortical field, P014 fronto-lateral montage\n    value: 0.25\n    tolerance: 0.025\n    unit: V/m\n  - quantity: maximum cortical field, P014 lateral occipital montage\n    value: 0.1\n    tolerance: 0.01\n    unit: V/m\n  criterion: Maximum field magnitude over cortical (gray matter) voxels in P014's optimized RM for\n    each montage. The text does not say which of P014B to P014D is fronto-lateral or lateral\n    occipital (the Figure 2A legend is missing from the text); readings take each montage's\n    electrode positions from the data set's segmentation. Reproduced when both values are within\n    tolerance.\n- id: max-field-08-at-2ma\n  statement: Across the three configurations tested, maximum cortical field is 0.38 plus or minus\n    0.09 V/m at 1 mA, so about 0.8 V/m at 2 mA, and the 95th percentile is 0.14 plus or minus 0.02\n    V/m.\n  source: Results, Estimated stimulation magnitude across the brain, paragraph 1; Discussion,\n    Stimulation intensity; Figure 6A\n  quote: For the three configurations tested here, maximum field intensities in cortical locations\n    was 0.38 V/m ± 0.09 V/m, again for 1 mA ... Figure 6A also reports the 95th percentile (0.14\n    V/m ± 0.02 V/m)\n  expected:\n  - quantity: maximum cortical field, three configurations, 1 mA\n    value: 0.38\n    tolerance: 0.09\n    unit: V/m\n  - quantity: 95th percentile of field magnitude, 1 mA\n    value: 0.14\n    tolerance: 0.02\n    unit: V/m\n  criterion: Tolerances are the reported SDs. The paper does not name the three configurations or\n    the sample of the 95th percentile. Readings for the maximum are (a) P014's three off-midline\n    montages B to D, (b) the three clinical montages simulated on P03 (M1-SO, C3-C4, Cz-Oz), (c)\n    all montages of Figure 6A. Readings for the 95th percentile are (a) the ten mid-line subjects,\n    (b) all entries of Figure 6A. Voxels as in fig6a-max-field-midline. Reproduced when both\n    values are within tolerance under one reading each.\n- id: prediction-error-maxima\n  statement: Measurements vary by about 0.05 V/m around a given prediction and maximal recorded\n    values are about 50% of maximal predicted values, giving a prediction error of about 0.10 V/m\n    for maximal intensities.\n  source: Results, Estimated stimulation magnitude across the brain, paragraph 2\n  quote: Maximal recorded values at intracranial electrode locations are about 50% of the maximal\n    predicted values across the entire brain ... this suggests that prediction error for maximal\n    field intensities is in the order of 0.10 V/m\n  expected:\n  - quantity: ratio of maximal recorded to maximal predicted field\n    value: 0.5\n    tolerance: 0.05\n  - quantity: spread of measurements around a prediction\n    value: 0.05\n    tolerance: 0.005\n    unit: V/m\n  criterion: Approximate figures read from Figures 5E, 5F and 6A. The ratio is the largest absolute\n    measured projected field pooled over subjects over the largest predicted brain field, read as\n    (a) pooled maxima, (b) the mean of per-subject ratios. The spread is the SD of residuals of\n    measured against predicted projected field, read in P03 (Figure 5E) or pooled.\n- id: fig6c-deep-field\n  statement: Deep brain areas can see fields comparable to the cortical surface; at normalized\n    distance 0.25 from the brain centre, maximal field is 0.21 plus or minus 0.04 V/m for the ten\n    subjects with the mid-line montage.\n  source: Results, Estimated stimulation magnitude across the brain, paragraph 3; Figure 6B and 6C\n  quote: approximately midway between the center of the brain and the cortical surface\n    (normalized distance 0.25) field magnitude were 0.21 ± 0.04 V/m for these 10 subjects with the\n    mid-line montage\n  expected:\n    quantity: mean across subjects of maximal field at normalized distance 0.25\n    value: 0.21\n    tolerance: 0.04\n    unit: V/m\n  criterion: Distance from MNI [0,0,0] with each coordinate divided by the brain diameter in that\n    MNI dimension (Figure 6B legend); maximum field among brain voxels at distance 0.25, per\n    subject, optimized RM. Open is the width of the distance bin; a bin of 0.01 is a standard\n    choice, with 0.02 and 0.05 as readings. Reproduced when the mean is within tolerance under one\n    reading.\n- id: fig7-literature-slopes\n  statement: Models with literature conductivities give close estimates of magnitude; measured\n    fields are 72% of predicted in P03 (s = 0.72), and across subjects s = 0.83 plus or minus 0.24\n    for voltage and 0.68 plus or minus 0.21 for field.\n  source: Results, Model calibration, paragraph 1; Figure 7B; Figure 8C and 8D\n  quote: as indicated by the slope s = 0.72 of the best linear fit of the measured versus predicted\n    field projections shown in Figure 7B . This is true for all subjects (for voltage: s = 0.83 ±\n    0.24; for field: s = 0.68 ± 0.21\n  expected:\n  - quantity: slope, P03 field, literature conductivities\n    value: 0.72\n    tolerance: 0.072\n  - quantity: mean slope across subjects, voltage\n    value: 0.83\n    tolerance: 0.24\n  - quantity: mean slope across subjects, field\n    value: 0.68\n    tolerance: 0.21\n  criterion: RM with the literature conductivities of the Methods; slope of measured on predicted\n    after mean subtraction (Methods, Validation criteria). Readings for subjects are ten or 13\n    subject-montages; for pairs as in the opening comment. Reproduced when all three are within\n    tolerance under one reading.\n- id: optimal-conductivities\n  statement: The medians of the individually optimized conductivities are 0.03 S/m for bone, 0.29\n    for skin, 0.38 for white matter and 0.82 for gray matter, differing from the literature values\n    but in similar proportions.\n  source: Results, Model calibration, paragraph 2; Figure 8E to 8G\n  quote: The median of the optimal conductivities are 0.03 ± 0.01 S/m for bone, 0.29 ± 0.10 S/m\n    for skin, 0.38 ± 0.05 S/m for white matter and 0.82 S/m for gray matter\n  expected:\n  - quantity: median optimal bone conductivity\n    value: 0.03\n    tolerance: 0.01\n    unit: S/m\n  - quantity: median optimal skin conductivity\n    value: 0.29\n    tolerance: 0.1\n    unit: S/m\n  - quantity: median optimal white matter conductivity\n    value: 0.38\n    tolerance: 0.05\n    unit: S/m\n  - quantity: median optimal gray matter conductivity\n    value: 0.82\n    tolerance: 0.082\n    unit: S/m\n  criterion: Equation 1 minimized per subject by pattern search over scalp, skull and brain\n    conductivity, CSF 1.65 S/m, GM/WM ratio 2.19, 300 evaluations, on the RM (Methods,\n    Conductivity optimization). Tolerances are the paper's estimation uncertainty (median\n    Cramer-Rao bound); gray matter has none, so 10%. Open are the starting point and bounds of\n    the search (opening comment, detail 6) and whether the median is over ten subjects or 13\n    subject-montages. Reproduced when all four medians are within tolerance under one reading;\n    partially reproduced when at least two are.\n- id: median-better-distribution\n  statement: Models with the median optimal conductivities predict the field distribution\n    significantly better than models with literature conductivities.\n  source: Results, Model calibration, paragraph 2; Figure 8B\n  quote: Compared to models using literature conductivities, the models with median values across\n    subjects give significantly better accuracy in terms of predicting the electric field\n    distribution (pairwise t-test: t (12) = 2.36, p = 0.04, Figure 8B )\n  statistics:\n  - test: pairwise t-test\n    statistic: t(12) = 2.36\n    p: 0.04\n    n: 13 subject-montages\n  criterion: Per subject-montage (13, from t(12)), Pearson r of projected fields for the median\n    and the literature RM; paired t-test, two-sided. Readings are the test on r and on Fisher's z\n    of r. Reproduced when median r exceeds literature r with p < 0.05 under one reading.\n- id: median-magnitude-not-different\n  statement: Magnitude accuracy of median-conductivity models is not significantly different from\n    that of literature-conductivity models.\n  source: Results, Model calibration, paragraph 2; Figure 8D\n  quote: but the magnitude is not significantly different ( t (12) = 1.51, p = 0.16, Figure 8D ).\n    Note that for magnitude, the t-test was performed on the absolute distance of slope s to slope\n    of 1\n  statistics:\n  - test: pairwise t-test on the absolute distance of slope s to 1\n    statistic: t(12) = 1.51\n    p: 0.16\n    n: 13 subject-montages\n  criterion: A claim of absence, judged on the paper's test. Per subject-montage the field slope s\n    for median and literature RM; paired two-sided t-test on |s - 1|. Reproduced when p >= 0.05,\n    not reproduced when p < 0.05; the mean difference is reported either way.\n- id: individual-anatomy-matters\n  statement: Predicting a subject's recordings with other subjects' models at co-registered\n    electrode locations gives significantly worse correlations than the subject's own model.\n  source: Results, Relative merit of various model refinements, paragraph 1\n  quote: Correlation of recordings with these predictions using a different head model is\n    significantly worse as compared to predicting values from the correct individual model\n    (t-test on the difference between correlations: t (89) = 5.60, p = 10 −7 )\n  statistics:\n  - test: t-test on the difference between correlations\n    statistic: t(89) = 5.60\n    p: 1.0e-7\n    n: 90 comparisons (10 subjects, each against the other 9)\n  criterion: For each of the ten subjects and each of the other nine, the other subject's\n    literature-conductivity RM read at the subject's electrodes co-registered through MNI\n    coordinates; r of projected fields; difference from the own-model r; one-sample t-test of\n    the 90 differences against zero, two-sided. Open is how predictions are read at co-registered\n    locations; readings are the nearest brain node to the MNI coordinate, and the projected field\n    computed from voltages at the nearest nodes. Reproduced when own-model r is higher with p <\n    0.001 under one reading.\n- id: extended-fov-better\n  statement: Extending the field of view to the neck (RM) gives significantly better predictions\n    than the truncated model (RMcut) for both field magnitude and distribution.\n  source: Results, Relative merit of various model refinements, paragraph 1; Figure 9B\n  quote: This extended FOV gives significantly better predictions as compared to the original FOV,\n    in terms of the electric field magnitudes ( t (10) = 6.17, p = 10 -4 ) and electric field\n    distributions ( t (10) = 2.63, p = 0.03; Figure 9B , comparing RMcut vs. RM)\n  statistics:\n  - about: magnitude, |s - 1|\n    test: pairwise t-test\n    statistic: t(10) = 6.17\n    p: 0.0001\n    n: 11 subject-montages (P04 and P06 excluded)\n  - about: distribution, r\n    test: pairwise t-test\n    statistic: t(10) = 2.63\n    p: 0.03\n    n: 11 subject-montages (P04 and P06 excluded)\n  criterion: RM and RMcut with literature conductivities, 11 subject-montages without P04 and P06;\n    paired two-sided t-tests on |s - 1| and on r (or Fisher's z of r) of projected fields.\n    Reproduced when both favour RM at p < 0.05; partially reproduced when one does.\n- id: csf-matters-for-magnitude\n  statement: Removing CSF from the intact model does not significantly change the field\n    distribution accuracy but significantly worsens magnitude accuracy.\n  source: Results, Relative merit of various model refinements, paragraph 1; Figure 9B\n  quote: This did not significantly affect the distribution of estimated electric fields ( Figure\n    9B , comparing correlations for IM vs. IM-CSF, t (12) = 1.78, p = 0.10), but did deteriorate\n    the accuracy in predicting the magnitude of electric fields (comparing slopes, t (12) = 4.39,\n    p = 10 −4 )\n  statistics:\n  - about: distribution, r, IM against IM-CSF\n    test: pairwise t-test\n    statistic: t(12) = 1.78\n    p: 0.1\n    n: 13 subject-montages\n  - about: magnitude, |s - 1|, IM against IM-CSF\n    test: pairwise t-test\n    statistic: t(12) = 4.39\n    p: 0.0001\n    n: 13 subject-montages\n  criterion: IM and IM-CSF (CSF merged with brain, eyeballs with scalp) with literature\n    conductivities; paired two-sided t-tests over 13 subject-montages. The absence part is judged\n    on the paper's test on r alone; Fisher's z is shown as a variant. Reproduced when the r test\n    gives p >= 0.05 and the |s - 1| test gives p < 0.05 with IM-CSF worse; partially reproduced\n    when one holds.\n- id: three-layer-skull-no-gain\n  statement: A three-compartment skull does not reliably improve magnitude estimates and gives a\n    worse field distribution than the homogeneous-skull realistic model.\n  source: Results, Relative merit of various model refinements, paragraph 1; Figure 9B\n  quote: Incorporating heterogeneous conductivities for various bone compartments does not appear\n    to provide a reliable improvement on magnitude estimates (RM vs. RM + 3skull: t (12) = 1.72, p\n    = 0.11), and it seems to give worse prediction on the electric field distribution ( Figure 9B\n    , RM vs. RM + 3skull: t (12) = 2.35, p = 0.04)\n  statistics:\n  - about: magnitude, |s - 1|\n    test: pairwise t-test\n    statistic: t(12) = 1.72\n    p: 0.11\n    n: 13 subject-montages\n  - about: distribution, r\n    test: pairwise t-test\n    statistic: t(12) = 2.35\n    p: 0.04\n    n: 13 subject-montages\n  criterion: RM and RM+3skull (spongiosa 0.02865, compacta 0.0064 S/m) with literature\n    conductivities; paired two-sided t-tests over 13 subject-montages. The spongiosa threshold\n    was set by hand per subject and is not reported; the data set's segmentation may or may not\n    hold it. Reproduced when |s - 1| gives p >= 0.05 and r is lower for RM+3skull with p < 0.05.\n- id: dti-no-advantage\n  statement: In the three subjects with DTI (P06, P07, P09), adding anisotropic conductivity by any\n    of four conversion methods gives no obvious advantage.\n  source: Results, Relative merit of various model refinements, paragraph 1; Figure 9\n  quote: Three data points are not sufficient for a statistical comparison, but there does not\n    appear to be an obvious advantage to using DTI\n  criterion: The paper reports no test. Open; the reading named is that no DTI variant raises r\n    of projected fields over RM by more than 0.05 in at least two of the three subjects. Needs\n    DTI scans, which the data set's descriptor does not list.\n- id: calibrated-magnitude-unbiased\n  statement: After calibration, overall field magnitudes are predicted with a single set of\n    parameters across subjects without a bias, s = 0.84 plus or minus 0.31.\n  source: Discussion, Model validation, paragraph 2; Figure 8D\n  quote: After calibrating the models the overall magnitudes of electric field were predicted with\n    a single set of parameters across all subjects without a bias ( s = 0.84 ± 0.31)\n  expected:\n    quantity: mean slope across subjects, median-conductivity models, field\n    value: 0.84\n    tolerance: 0.31\n  criterion: Field slope s per subject for the RM with median optimal conductivities, mean across\n    subjects. The paper calls a single set of parameters across subjects, which is read as the\n    median conductivities; tolerance is the reported SD. Readings for subjects are ten or 13\n    subject-montages. Reproduced when the mean is within tolerance.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/huang-2017.yaml paper/10.7554-elife.18834.txt; grep -nE "—|rather|[^ ]: [^ ]" claims/huang-2017.yaml | grep -v "^\s*[0-9]*:\s*#" | grep -vE "^[0-9]+:\s*-? ?[a-z_]+: " | head
```

Result: not kept, because it reads the paper's text.

**Agent**

The YAML fails to parse because some quotes contain a colon followed by a space. I'll cut those quotes at the colons with "...".

**Agent calls Bash**

```bash
cd claims && python - <<'EOF'
p='huang-2017.yaml'; s=open(p).read()
reps=[("(for voltage: s = 0.83 ±\n    0.24; for field: s = 0.68 ± 0.21","(for voltage ... s = 0.83 ±\n    0.24; for field ... s = 0.68 ± 0.21"),
("(pairwise t-test: t (12) = 2.36","(pairwise t-test ... t (12) = 2.36"),
("correlations: t (89) = 5.60","correlations ... t (89) = 5.60"),
("RM + 3skull: t (12) = 1.72","RM + 3skull ... t (12) = 1.72"),
("RM + 3skull: t (12) = 2.35","RM + 3skull ... t (12) = 2.35")]
for a,b in reps:
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
EOF
cd .. && python tools/claims_check.py claims/huang-2017.yaml paper/10.7554-elife.18834.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -nE "—|rather" claims/huang-2017.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/huang-2017.yaml'))
print(sum('statistics' in c for c in d['claims']), sum(len(c.get('statistics',[])) for c in d['claims']), sum('criterion' in c for c in d['claims']))"; git status --short
```

```
8 12 24
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
?? .zshrc
?? claims/huang-2017.yaml
?? scripts
```

**Agent**

I wrote `claims/huang-2017.yaml`, and the quote checker passes it: 24 claims, 24 quotes, 12 statistical values, 0 problems.

**Text read:** the version of record (PMC5370189), flattened from the publisher's XML. It includes the main text, Methods, all figure legends, the legend of the one figure supplement (Figure 8, figure supplement 1) and Table 1. The paper has no other supplementary file and links no analysis code. There was no PDF, and none was needed.

**Claims:** 24, all with quotes. 8 claims carry 12 statistics entries (Pearson correlations and paired t-tests), and all 24 have a criterion. Only two can be tested from the recordings alone: the electrode counts, and the spread of measured fields in depth versus cortical electrodes (SD 0.059 against 0.065 V/m). The pair counts in two other claims (N = 45 for P03; 405 cortical and 164 depth pooled) can also be checked from the recordings. Every model-based claim needs the head models rebuilt from the dataset's segmentations, because no model predictions are deposited. The claims on voltage linearity, frequency drop, session stability and DTI need data the dataset's description does not list.

**Details the paper leaves open, and the readings named:**
- **Distance between paired electrodes:** the localized coordinates, or the nominal spacing (10 mm for grids and strips, 5 mm for depth).
- **Counting pairs:** each electrode contributes its own pair, or each pair counts once.
- **Subject P014 (four electrode montages):** counted as ten subjects (montage A only, or the four averaged), or as 13 subject-montages. The paper's t(12) and t(10) imply 13 and 11 subject-montages.
- **Which data files:** the dataset's original files as the main reading, with its "Corrected" files as a variant.
- **t-tests on correlations:** on r itself or on Fisher's z of r. One- or two-sided is not stated; I assumed two-sided.
- **Conductivity fitting:** the start and bounds of the Pattern Search are not given; I assumed the literature values as the start.
- **Brain voxels for the maximum field:** gray and white matter, or gray matter only.
- **"Three configurations" (0.38 V/m) and the sample for the 95th percentile:** three readings are listed for each.
- **Distance bin for the depth result (0.21 V/m at normalized distance 0.25):** 0.01, 0.02 or 0.05.
- **Summaries the paper does not define:** how the frequency drop, the stability SD, linearity and the DTI comparison are summarized. Readings are given for each.

**Missing from the paper:**
- **The correction notice:** the published correction (doi:10.7554/eLife.35178) was not supplied. The dataset's description says its voltages were updated to follow that correction. The expected values are therefore those of the original paper and may differ from the corrected data.
- **Figure 2A legend:** the text has no panel A legend, so it does not say which of P014's montages is fronto-lateral and which is lateral occipital.
- **Skull threshold:** the per-subject threshold separating the two bone layers in the three-layer skull model is not reported.

I did not commit anything. The working tree also shows untracked files I did not create (`.bashrc`, `.idea`, `scripts` and others); I left them alone.

## End of run

14 turns, 3 minutes, $1.28 at API prices, result: success.
