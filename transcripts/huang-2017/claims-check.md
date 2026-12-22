# huang-2017 · claims-check · run 49155121772

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls paper/; cat claims/huang-2017.yaml; grep -n "Reader" -A40 docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "claims/huang-2017.yaml"
}
```

```
1	# Claims for Huang, Liu, Lafon, Friedman, Dayan, Wang, Bikson, Doyle, Devinsky & Parra (2017),
2	# eLife 6:e18834, "Measurements and models of electric fields in the in vivo human brain during
3	# transcranial electric stimulation", doi:10.7554/elife.18834, on CRCNS data set tes-1
4	# (doi:10.6080/K0XW4GQ1).
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-13,
6	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
7	#
8	# Text read: the version of record (PMC5370189, open access), JATS XML flattened to text under
9	# paper/: main text, Materials and methods, the legends of Figures 1 to 9, of Figure 8, figure
10	# supplement 1 and of Figure 5, source data 1 (animations), and Table 1. The paper has no other
11	# supplementary file. No PDF was supplied. The text of the Figure 2 legend lacks its panel A (the
12	# P014 montages), so the positions of the P014 montages B to D are not given in words.
13	# The published correction (eLife 2018, doi:10.7554/eLife.35178) was not supplied and was not
14	# read. The data set's descriptor says its voltages were updated to follow that correction, so
15	# numbers recorded here are those of the original version of record and may differ from the
16	# corrected ones. The descriptor (paper/tes-1.data-description.txt) was read only to know what
17	# the data set holds; no claim comes from it.
18	#
19	# Code: the paper links no analysis code. Models were built with SPM8, ScanIP v4.2 and Abaqus
20	# v6.11 and fitted with Matlab's Pattern Search (Methods, Computational current-flow models).
[... 538 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/huang-2017.yaml paper/10.7554-elife.18834.txt; wc -l paper/*.txt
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
cd  grep -n -i "toleran\|threshold\|open\|reading" docs/protocol.md | head -60
```

```
25:comes from the paper. Where the paper leaves a method open, the choice made is
48:`paper/`: the main text, the Methods, and the supplement. Read the text; open
63:open and the code settles it, follow the code and say so. Where they disagree,
71:Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
85:     reader check the statement against the paper without opening it. For a
91:     then a reading of the paper, and the note says what it was
100:     numbers the attempt must match, with tolerances, stay in `expected`.
101:     Record only tests whose result is the finding. A significance threshold
106:   - `expected`: each reported number the claim rests on, with a tolerance.
110:     widened by 10% of each bound. Give the reason for any other tolerance.
116:     readings the paper's text plausibly allows, before the analysis. The
118:     notebook shows every reading, the notes say which ones match, and the
122:     bins, thresholds, what a measure is compared with) is taken from the
125:     treating a detail as open.
130:     is chosen), the criterion names the readings the paper's text allows,
133:     adopts the reading the paper best supports, as an assumption, or blocks
138:     criterion names the test and threshold the paper used. The claim is
141:     several readings does not apply: absence is judged on the paper's test
179:the paper's and are results, not thresholds; that every part of every
219:1. List the dataset's files and read its metadata from the archive. Open a
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 70,
 "limit": 125
}
```

```
70	
71	Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
72	says which text was read (the version of record or a preprint version, and the
73	supplement), and describes the data the paper used: the subjects, sessions,
74	conditions and measured variables, as the paper reports them, so that the
75	author can find them in the dataset.
76	
77	   - One claim per finding, at the level of a figure panel or a reported
78	     number when the full text is available. Cover the paper's main findings,
79	     including those the dataset cannot test.
80	   - `statement`: the finding in words. `source`: where the paper shows it,
81	     precise enough to find without searching: a figure panel, or a section
82	     and paragraph ("Results, Place fields, paragraph 3").
83	   - `quote`: the sentence at `source` that states the finding, copied word
84	     for word from the full text, cut with "..." where it runs long. It lets a
85	     reader check the statement against the paper without opening it. For a
86	     finding shown only in a figure, quote the legend or the sentence of the
87	     Results that cites the panel.
88	   - `inferred`: every finding has a quote or, when no sentence of the paper
89	     states it (numbers only in a table, a result spread over several
[... 105 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
from scipy import stats
for t,df in [(2.36,12),(1.51,12),(5.60,89),(6.17,10),(2.63,10),(1.78,12),(4.39,12),(1.72,12),(2.35,12)]:
  print(t,df,2*stats.t.sf(t,df),stats.t.sf(t,df))
from math import *
for r,n in [(0.86,45),(0.86,405),(0.88,164)]:
  t=r*sqrt((n-2)/(1-r*r)); print(r,n,2*stats.t.sf(t,n-2))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy import stats
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
python3 -c "
from math import *
def sf(t,df):
  # numeric integration of t pdf
  c=gamma((df+1)/2)/(sqrt(df*pi)*gamma(df/2))
  N=200000; hi=t+200; h=(hi-t)/N; s=0
  for i in range(N+1):
    x=t+i*h; w=1 if i in(0,N) else (4 if i%2 else 2)
    s+=w*c*(1+x*x/df)**(-(df+1)/2)
  return s*h/3
for t,df in [(2.36,12),(1.51,12),(5.60,89),(6.17,10),(2.63,10),(1.78,12),(4.39,12),(1.72,12),(2.35,12)]:
  p=sf(t,df); print(t,df,'two',2*p,'one',p)
"
```

```
2.36 12 two 0.03605132313003092 one 0.01802566156501546
1.51 12 two 0.1569176332526366 one 0.0784588166263183
5.6 89 two 2.35415563511316e-07 one 1.17707781755658e-07
6.17 10 two 0.00010551646570720316 one 5.275823285360158e-05
2.63 10 two 0.02516215262192602 one 0.01258107631096301
1.78 12 two 0.10038912230961637 one 0.050194561154808186
4.39 12 two 0.0008807066955779053 one 0.00044035334778895263
1.72 12 two 0.11109238853094017 one 0.055546194265470084
2.35 12 two 0.03671266181387752 one 0.01835633090693876
```

**Agent calls Bash**

```bash
cd  grep -l "^checks:" claims/*.yaml | head -3; f=$(grep -l "^checks:" claims/*.yaml | head -1); sed -n '/^checks:/,$p' $f | head -30
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/aksenov-2026.yaml
checks:
- date: 2026-12-03
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header O1, table7-fig6-group-a. Added reading (e), metrics computed per fold and averaged over the ten folds, which "results from the ten k-folds were then averaged to produce a single estimation" (Data reliability and cross-validation, paragraph 1) allows; the criterion now names O1 a to e.
  - Header O3. Reading (b) named only version 0.19, released after the data collection ended (March 2017); it now names the 2017 releases 0.18 or 0.19.
  - Header O7. The reading asserted from outside the paper that the early-PD cohort of nqmitcsxpd typed at two visits; the paper says nothing of visits. Restated as the open treatment of a subject with more than one recording.
  - Header O8. The mapping put the semicolon and slash among the right-hand keys, while Table 6 says punctuation keys were removed from Group B. The mapping now covers letter keys only, punctuation dropped.
  - Header, standard choices. Folds were fixed as formed without shuffling, called unable to change the outcome; fold assignment can change it, and Pre-processing paragraph 2 says the data were separated randomly. Folds and split are now drawn at random with the stated seeds.
  - table3-all-participants. The statement gives Medium 70 and Severe 24 but expected lacked them; added (Table 3, 10%).
  - table3-analysis-subset. The statement gives 27 female and sidedness 7, 8 and 5 but expected lacked them; added (Table 3, 10%).
  - ensemble-better-than-single-models, lda-improves-accuracy, weight-1-2-optimal. Source cited Data reliability and cross-validation paragraph 3, which is ambiguous with the bulleted list; now the paragraph after the list.
  - abstract-two-groups-combined. Added. The abstract's headline result (96% sensitivity, 97% specificity, AUC 0.98 over both groups) had no claim; how the groups are combined is not said, so mean and p
[... 3 more lines not kept]
```

**Agent**

Now applying edits. Header detail (1) first: the paper's own t/df/p pairs settle two-sided.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "# Details the paper leaves open, used in several criteria. (1) Whether the paper's p-values come\n# from one- or two-sided tests; read as two-sided, the usual default. (2)",
 "new_string": "# Details the paper leaves open, used in several criteria. (1) Sidedness of the t-tests is not\n# stated, but the reported pairs fix it: two-sided p for t(12) = 2.36, 1.51, 1.78, 1.72 and 2.35 is\n# 0.036, 0.157, 0.100, 0.111 and 0.037, for t(10) = 6.17 and 2.63 it is 1.1e-4 and 0.025, and for\n# t(89) = 5.60 it is 2.4e-7, all matching the printed p; one-sided values do not. The exception is\n# t(12) = 4.39, printed p = 10^-4, whose two-sided p is 9e-4 (one-sided 4e-4). (2)"
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "every montage. Reproduced when the totals and at least eight of the ten subject counts match\n    under one reading; partially reproduced when the recorded totals match but usable counts\n    differ, which the correction of the data (see the opening comment) could explain, and the\n    difference is reported.",
 "new_string": "every montage. Reproduced when the totals and all ten subject counts match under one reading;\n    partially reproduced when the recorded counts match but usable counts differ, with each\n    difference reported (the post-publication correction of the data, see the opening comment,\n    may bear on it)."
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "  criterion: The paper shows this in a figure and gives no measure of linearity. Open, with\n    readings (a) a straight line through the origin fits each electrode's magnitude against\n    current from 0.25 to 1 mA with R squared above 0.95 for at least 90% of electrodes, (b) the",
 "new_string": "  criterion: The paper shows this in a figure and gives no measure of linearity. Open, with\n    readings (a) a straight line through the origin fits each electrode's magnitude against\n    current from 0.25 to 1 mA with R squared above 0.95 for at least 90% of electrodes (both\n    thresholds are this file's choice, not the paper's), (b) the"
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "the counting of pairs are those listed in the opening comment (details 3 and 4). Reproduced\n    when r and N are within tolerance and p < 0.001 under one reading. The pair count can be\n    checked from the recordings alone.",
 "new_string": "the counting of pairs are those listed in the opening comment (details 3 and 4). Reproduced\n    when r and N are within tolerance under one reading; p follows from r and N and is reported.\n    The pair count can be checked from the recordings alone."
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "montages enter; readings are P014A only and all four montages. Reproduced when both r and\n    both N are within tolerance and both p < 1e-10 under one reading; partially reproduced when",
 "new_string": "montages enter; readings are P014's mid-line montage only and all four montages. Reproduced\n    when both r and both N are within tolerance under one reading (p follows from r and N and is\n    reported); partially reproduced when"
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "    montages enter (P014A only, or all four). Reproduced when both SDs are within tolerance under\n    one reading; partially reproduced when the depth SD is at least 90% of the cortical SD but a\n    value is out of tolerance.",
 "new_string": "    montages enter (P014's mid-line montage only, or all four). Reproduced when both SDs are\n    within tolerance under one reading; the ratio of depth to cortical SD is reported."
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "    conductivities, maximum per subject, mean across subjects (P014A for P014). Tolerance is the",
 "new_string": "    conductivities, maximum per subject, mean across subjects, with P014's mid-line montage. The\n    text does not say which of P014A to P014D is the mid-line one (the Figure 2A legend is\n    missing); P014A is the likely reading, to be confirmed from the stimulation electrode\n    positions in the data set's segmentation. Tolerance is the"
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "  criterion: Maximum field magnitude over cortical (gray matter) voxels in P014's optimized RM for\n    each montage. The text does not say which of P014B to P014D is fronto-lateral or lateral\n    occipital (the Figure 2A legend is missing from the text); readings take each montage's\n    electrode positions from the data set's segmentation. Reproduced when both values are within\n    tolerance.",
 "new_string": "  criterion: Maximum field magnitude over cortical (gray matter) voxels in P014's optimized RM for\n    each montage. The text names three montages besides the mid-line one but gives values for two\n    locations, and does not say which montage is fronto-lateral or lateral occipital (the Figure\n    2A legend is missing from the text); readings take each montage's electrode positions from\n    the data set's segmentation, and each off-midline montage is tried against each value.\n    Reproduced when both values are within tolerance for distinct montages."
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "  criterion: Approximate figures read from Figures 5E, 5F and 6A. The ratio is the largest absolute\n    measured projected field pooled over subjects over the largest predicted brain field, read as\n    (a) pooled maxima, (b) the mean of per-subject ratios. The spread is the SD of residuals of\n    measured against predicted projected field, read in P03 (Figure 5E) or pooled.",
 "new_string": "  criterion: Approximate figures read from Figures 5E, 5F and 6A. The ratio is the largest absolute\n    measured projected field of cortical electrodes (Figure 5F) over the largest predicted brain\n    field (Figure 6A), read as (a) pooled maxima, (b) the mean of per-subject ratios. The spread\n    is that of measured around predicted projected field in P03 (Figure 5E, optimized RM), as\n    the paper cites; the measure of spread is open, read as the SD of residuals about the\n    identity line and about the fitted line."
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "readings are ten subjects (P014A only, or the P014 montages\n    averaged)",
 "new_string": "readings are ten subjects (P014's mid-line montage only, or the\n    P014 montages averaged)"
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "subject-montages. Reproduced when all four medians are within tolerance under one reading;\n    partially reproduced when at least two are.",
 "new_string": "subject-montages. Since gray matter is tied to white matter by the fixed ratio 2.19, the two\n    are not independent. Reproduced when all four medians are within tolerance under one reading;\n    partially reproduced when some but not all are, naming which."
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "    the 90 differences against zero, two-sided. Open is how predictions are read at co-registered\n    locations; readings are the nearest brain node to the MNI coordinate, and the projected field\n    computed from voltages at the nearest nodes. Reproduced when own-model r is higher with p <\n    0.001 under one reading.",
 "new_string": "    the 90 differences against zero, two-sided. Open is how predictions are read at co-registered\n    locations; readings are the nearest brain node to the MNI coordinate, and the projected field\n    computed from voltages at the nearest nodes. P014 enters with its mid-line montage (ten\n    subjects, 90 comparisons). Reproduced when own-model r is higher with p < 0.05, the level\n    the paper treats as significant elsewhere (p = 0.04 and 0.03), under one reading."
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "    gives p >= 0.05 and the |s - 1| test gives p < 0.05 with IM-CSF worse; partially reproduced\n    when one holds.",
 "new_string": "    gives p >= 0.05 and the |s - 1| test gives p < 0.05 with IM-CSF worse; partially reproduced\n    when one holds. The printed p = 10^-4 for t(12) = 4.39 does not match the two-sided p of\n    about 9e-4 (opening comment, detail 1); the attempt compares t and the p it computes, and\n    either p is below 0.05."
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "  statement: A three-compartment skull does not reliably improve magnitude estimates and gives a\n    worse field distribution than the homogeneous-skull realistic model.",
 "new_string": "  statement: A three-compartment skull does not reliably improve magnitude estimates and appears\n    to give a worse field distribution than the homogeneous-skull realistic model."
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/huang-2017.yaml",
 "old_string": "  criterion: The paper reports no test. Open; the reading named is that no DTI variant raises r\n    of projected fields over RM by more than 0.05 in at least two of the three subjects. Needs",
 "new_string": "  criterion: The paper reports no test and gives no margin. Open; the reading named is that no DTI\n    variant raises r of projected fields over RM (literature conductivities, as for all model\n    comparisons) by more than 0.05 in at least two of the three subjects; the 0.05 margin and the\n    two-of-three rule are this file's choice, not the paper's. Needs"
}
```

```
The file claims/huang-2017.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat >> claims/huang-2017.yaml <<'EOF'
- id: peak-under-electrodes
  statement: For the montages tested, the strongest fields are predicted under the stimulating
    electrodes (for example under the occipital electrode), with hot spots also in mid-brain areas
    next to the highly conducting ventricles.
  source: Results, Estimated stimulation magnitude across the brain, paragraph 1; Figure 2C and
    2D; Discussion, paragraph 1
  quote: strongest electric fields are achieved under the stimulating electrodes (e.g. under the
    occipital electrode, Figure 2C/D )
  criterion: Shown in figures only; the paper gives no measure. Optimized RM per subject (Figure 2
    shows calibrated models), field magnitude over brain voxels. Open, with reading (a) the voxel
    of maximal field lies in the cortex nearest one of the two stimulation pads, taken as within 2
    cm (the pad size) of the cortical point closest to the pad centre, and reading (b) the voxels
    above the 95th percentile lie mostly (more than half) within that region; the 2 cm radius and
    the majority rule are this file's choice, not the paper's. Reproduced when a reading holds in
    every mid-line subject, partially reproduced when it holds in most; the deep hot spots are
    covered by fig6c-deep-field.
checks:
- date: 2026-12-13
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - Header, detail 1. Sidedness was assumed two-sided as a default; the paper's own t, df and p pairs show it (two-sided p matches every printed p but one), so the detail is now settled from the paper, and the one mismatch (t(12) = 4.39 printed as p = 10^-4, two-sided 9e-4) is named.
  - electrode-counts. Reproduction required eight of ten subject counts, a threshold not in the paper and at odds with a zero tolerance on exact counts; now all ten, with differences reported.
  - fig3a-linear-with-intensity. Reading (a) used R squared 0.95 and 90% of electrodes without saying they are not the paper's; now labelled as this file's choice.
  - fig5e-p03-field-correlation. Required p < 0.001, a threshold not in the paper; p follows from r and N, so it is now reported and not a condition.
  - fig5fg-pooled-correlation. Same for the made-up p < 1e-10. P014A replaced by P014's mid-line montage, since the text does not say which letter is the mid-line one.
  - depth-fields-as-strong. The partial outcome rested on a made-up 90% ratio; removed, the ratio is reported. P014A replaced as above.
  - voltage-correlation, fig6a-max-field-midline. P014A was taken as the mid-line montage without support in the text; the criterion now says the letter is not given and names P014A as the likely reading to confirm from electrode positions.
  - p014-lateral-montages. The paper lists three off-midline montages but two values; the criterion now says so and tries each montage against each value.
  - prediction-error-maxima. The paper reads the spread from Figure 5E (P03) only; the pooled reading was not in the text and is dropped. The measured maximum now comes from cortical electrodes (Figure 5F), as the paper cites. Spread measure named as open.
  - optimal-conductivities. Partial outcome at two of four medians was an invented cut; now some but not all, naming which. Noted that gray and white matter are tied by the ratio 2.19.
  - individual-anatomy-matters. Required p < 0.001, not the paper's; now p < 0.05, the level the paper uses elsewhere. P014 montage named.
  - csf-matters-for-magnitude. Added the mismatch between t(12) = 4.39 and its printed p.
  - three-layer-skull-no-gain. The statement said the 3-skull model gives a worse distribution; the paper says it seems to; softened to appears to.
  - dti-no-advantage. The 0.05 margin and two-of-three rule are now labelled as this file's choice; model conductivities named.
  - peak-under-electrodes. Added. The paper's Discussion lists peak fields under the stimulation electrodes among its main findings (Figure 2C/D) and no claim covered it.
  - Open. Which of P014A to P014D is the mid-line, fronto-lateral and lateral occipital montage; the Figure 2A legend is missing from the text and no PDF was supplied.
  - Open. Whether t-tests on correlations use r or Fisher's z, the inter-electrode distance used, and how pairs are counted (header details 2 to 4) are not settled by the text; both readings stay named.
  - Open. The published correction (doi:10.7554/eLife.35178) was not read; numbers are from the original version of record.
  - Open. Thresholds in the readings of fig3a-linear-with-intensity, dti-no-advantage and peak-under-electrodes are choices for findings shown only in figures; they are labelled as such.
EOF
python tools/claims_check.py claims/huang-2017.yaml paper/10.7554-elife.18834.txt; grep -n -- "—\|rather" claims/huang-2017.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n '/^checks:/,$p' claims/huang-2017.yaml | grep -n "^  - .*: " ; grep -nE "^    [^ ].*: " claims/huang-2017.yaml | head; git status --short
```

```
82:    value: 1205
83:    tolerance: 0
84:    unit: electrodes
86:    value: 1380
87:    tolerance: 0
88:    unit: electrodes
120:    quantity: drop in voltage magnitude at 100 Hz relative to 1 Hz
121:    value: 25
122:    tolerance: 2.5
123:    unit: percent
 M claims/huang-2017.yaml
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
?? .vscode
?? .zprofile
[... 2 more lines not kept]
```

**Agent**

The checker reports `claims/huang-2017.yaml: 25 claims, 25 quotes, 12 statistical values, 0 problems`. I made the corrections below and added a new claim. Nothing is committed.

**Changes, by claim**
- **Opening comment, detail 1:** The file assumed the t-tests were two-sided by default. The paper's own t, df and p values show it: two-sided p matches every printed p except one. That one is t(12) = 4.39, printed as p = 10^-4, where the two-sided p is about 9e-4. The comment now says so.
- **electrode-counts:** It needed only 8 of the 10 per-subject counts to match, a cut the paper never makes, even though the tolerance on exact counts is zero. It now needs all ten.
- **fig5e-p03-field-correlation, fig5fg-pooled-correlation:** Dropped the invented p thresholds (p < 0.001 and p < 1e-10). p follows from r and N, so it is now reported, not required.
- **depth-fields-as-strong:** Removed a partial outcome that rested on an invented 90% ratio.
- **voltage-correlation, fig6a-max-field-midline, fig5fg-pooled-correlation, depth-fields-as-strong:** These treated P014A as P014's mid-line montage. The text never says which letter that is. They now say "P014's mid-line montage", with P014A named as the likely reading in voltage-correlation and fig6a-max-field-midline, to be confirmed from the electrode positions.
- **p014-lateral-montages:** The paper has three off-midline montages but gives only two values. The criterion now tries each montage against each value.
- **prediction-error-maxima:** The paper reads the spread from Figure 5E (P03) only, so I dropped the pooled reading. The measured maximum now comes from cortical electrodes (Figure 5F), as the paper cites. How the spread is measured is named as open.
- **optimal-conductivities:** Replaced an invented "two of four" partial cut. Also noted that gray and white matter are not independent, because their ratio is fixed at 2.19.
- **individual-anatomy-matters:** p < 0.001 became p < 0.05, the level the paper uses elsewhere. The criterion now says which P014 montage enters.
- **csf-matters-for-magnitude:** Noted the t/p mismatch above.
- **three-layer-skull-no-gain:** The statement now says "appears to give" a worse distribution. The paper says "seems to".
- **fig3a-linear-with-intensity, dti-no-advantage:** The invented thresholds are now labelled as this file's choice, not the paper's.
- **peak-under-electrodes (new):** The paper's Discussion lists the strongest fields under the stimulating electrodes (Figure 2C/D) as a main finding, and no claim covered it.

**What remains open**
- Which of P014A to P014D is the mid-line, fronto-lateral and lateral occipital montage. The text lacks panel A of the Figure 2 legend, and no PDF was supplied.
- Three method details the paper doesn't fix, so both readings stay named: whether the t-tests use r or Fisher's z of r, which inter-electrode distance divides the voltage difference, and how electrode pairs are counted.
- The published correction (doi:10.7554/eLife.35178) was not available. All numbers are from the original version of record.
- The thresholds in readings for three findings shown only in figures (fig3a-linear-with-intensity, dti-no-advantage, peak-under-electrodes) are this file's choices, labelled as such.

**Ready:** yes. The `checks` entry is recorded with `ready: true`.

## End of run

28 turns, 3 minutes, $1.20 at API prices, result: success.
