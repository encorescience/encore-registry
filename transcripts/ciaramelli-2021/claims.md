# ciaramelli-2021 · claims · run 50856016040

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -60; ls paper/ claims/
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; ls papers/datasets/ | grep -i ciara; cat papers/datasets/ciaramelli-2021.yaml; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.67387.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text with Methods and Appendix 1 is present; no code is linked. Let me check how a recent reader-written file opens and what keys the checker expects.

**Agent calls Bash**

```bash
grep -l "written by an agent" claims/*.yaml | head -3; f=$(grep -l "written by an agent" claims/*.yaml | head -1); head -60 $f; sed -n 1,80p tools/claims_check.py
```

```
claims/alvarez-estevez-2022.yaml
claims/bakker-2025.yaml
claims/belal-2026.yaml
# Claims for Alvarez-Estevez and Rijsman (2022), PLOS ONE, doi:10.1371/journal.pone.0275530, on
# PhysioNet psg-ipa.
# Provenance: written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-03, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC9522290, JATS
# flattened to paper/10.1371-journal.pone.0275530.txt). Main text, Methods, Results, Tables 1 to
# 4, figure legends and Discussion. No PDF was supplied; Figures 1 and 2 are bar plots of the
# medians that Tables 2 and 3 print, so they were not needed. The reference list is not in the
# extracted text. The supporting files were not supplied: S1 Appendix (scoring time per
# recording and per scorer, Tables A1-A4, Figs A1-A4), S2 Appendix (kappa per recording, Tables
# B1-B8), S3 Appendix (index ICC per recording, with paired Wilcoxon and Brown-Forsythe tests,
# Tables C1-C10), S4 Appendix (correlation analyses validating the selection of recordings) and
# S5 (the scoring EDF+ annotation files, ZIP). The paper's main results are all in Tables 2 to 4
# of the main text, which aggregate over the five recordings of each task, so claims were
# written for them; the per-recording results of S1 to S3 and the selection check of S4 have no
# claims, as their numbers were not available.
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,400p claims/alvarez-estevez-2022.yaml; python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1)[:6000])"
```

```
#     the differences (d_z); (b) difference of the means over the pooled SD of the two
#     conditions (root of the mean of the two variances); (c) difference of the means over the
#     SD of the manual values. Sign manual minus semi-automatic in all.
#   - "Altogether" scoring time (n = 60 sums over the four tasks). Which recording of each task
#     is summed with which is not said. Readings: (a) each scorer's four task times summed by
#     recording position within each task, in the order the dataset lists them; (b) by the
#     selection percentile of the recording (12.5th with 12.5th and so on), if the dataset says
#     which recording had which percentile.
#   - Kappa with no events. When both scorers mark no event of a class in a recording (as can
#     happen for apneas), kappa is undefined; the paper reports n = 330 for every row. Readings:
#     (a) such pairs counted as kappa 1 (full agreement); (b) left out, with n below 330.
#   - Mini-epoch grid origin. Not stated; the grid starts at lights off, a standard choice that
#     cannot change the outcome much.
#   - Wake and sleep contexts for leg movements. Taken from the pre-filled clinical hypnogram,
#     the only hypnogram the leg movement scorers saw (Methods, Rescoring task, paragraph 5);
#     wake is stage W within TIB, sleep is N1, N2, N3 and R.
#   - Respiratory event classes. "Apnea, Hypopnea, RERA" is any of the three marked; "Apneas"
#     pools obstructive, central and mixed apneas, as the AASM apnea class does.
#   - Index definitions, where the paper gives only names. SE as TST over TIB; SOL from lights
#     off to the first epoch of any sleep stage; WASO as wake from sleep onset to lights on
[... 522 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['\$defs'],indent=1))"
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
[... 82 more lines not kept]
```

**Agent**

The full text has the Methods and Appendix 1. The paper links no code, and the source-data files are not needed for the claims because the text prints every statistic. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/ciaramelli-2021.yaml",
 "content": "# Claims for Ciaramelli, De Luca, Kwan, Mok, Bianconi, Knyagnytska, Craver, Green, Myerson and\n# Rosenbaum (2021), eLife, doi:10.7554/elife.67387, on Dryad w3r2280qf.\n# Provenance: written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-21, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access, as served by Europe PMC (PMC8331177, JATS\n# flattened to paper/10.7554-elife.67387.txt). Main text, Results, Discussion, Materials and\n# methods, Tables 1 and 2, figure legends and Appendix 1 (patient recruitment, assessment of\n# EFT, the control analysis on testing site). No PDF was supplied. Figures 1 (lesion overlap), 3\n# (group mean discounting curves), its figure supplement 1 (individual curves) and 4 (individual\n# AuCs) are plots; the text states every statistic they support, so they were not needed. The\n# source data files (Figure 3 and 4 source data, Figure 3 figure supplement 1 source data, and\n# Source data 1, \"Statistical analyses\") were not supplied; no claim rests on a number found only\n# in them. The reference list is not in the extracted text.\n#\n# Code read: none. The paper links no analysis code. Fits were made in Statistica (StatSoft) and\n# the Bayesian t-tests in JASP (Results, DD rates, paragraphs 1 and 3). Every method below comes\n# from the Results and the Materials and methods.\n#\n# Data the paper used: 12 patients with vmPFC lesions (8 men; 4 tested in Cesena, Italy, P1 to\n# P4; 8 tested at Baycrest, Toronto, P5 to P12; Table 1) and 41 healthy controls (35 men), all\n# aged 49 to 78. Four patients have lesions touching the lateral prefrontal cortex (BAs 9, 46,\n# 47; empty symbols in Figure 4); the text does not say which. Each participant did a delay\n# discounting (DD) task twice, a Standard condition first and an EFT (episodic future thinking)\n# condition at least one month later. In each condition, two delayed amounts (small, 80 euros or\n# 100 dollars; large, 1500 euros or 2000 dollars) by seven delays (1 week, 1 month, 3 months, 6\n# months, 1 year, 3 years, 10 years) form 14 blocks of six adjusting-amount choices, 84 choices\n# per condition. The first immediate amount is half the delayed amount; each adjustment is half\n# the previous one, the first being half the difference, rounded to the nearest euro or dollar;\n# the subjective value (SV) of a block is the immediate amount a seventh trial would present\n# (DD task, paragraph 2). In the EFT condition each block was preceded by a cue naming a\n# personal future event at that delay. The Standard data of the eight Canadian patients are those\n# of Mok et al. (2021) (Appendix 1, Patient recruitment). Measured variables are the choices and\n# the SVs per participant, condition, amount and delay; the group, testing site, age, education\n# and sex of each participant. The patients' EFT ability (Galton-Crovitz cue-word test, internal\n# and external details, Table 2) was compared with 11 Italian controls from Bertossi et al.\n# (2016b) and 18 Canadian controls from Kwan et al. (2016), who are not the 41 controls of the DD\n# task. Lesion maps were drawn on the MNI template in MRIcro. The Dryad record is the paper's own\n# data deposit (Data availability); which of these variables it holds is the author's to find.\n# All claims use the dataset (data: dataset); no outside data are named by the paper.\n#\n# Methods fixed by the paper:\n#   - Hyperbolic fit. SV = 1/(1+kD), SV as a fraction of the delayed amount, D in days, fitted\n#     to each participant's data by nonlinear least squares (Statistica), per condition and\n#     amount, as the ANOVA on R2 has Condition and Reward magnitude as factors (Assessment of\n#     DD rates, paragraph 1).\n#   - AuC (Myerson et al., 2001). Delays as a proportion of the maximum delay (120 months), SVs\n#     as a proportion of the delayed amount; trapezoids (x2 - x1)(y1 + y2)/2 between successive\n#     delays, summed (Assessment of DD rates, paragraph 2). One AuC per participant, condition\n#     and amount.\n#   - ANOVAs. Repeated measures, Group between subjects, Condition and Reward magnitude within;\n#     post hoc tests by Fisher's test; p < 0.05 two-tailed; partial eta squared (Statistical\n#     analyses). The site control adds Testing site (Italy, Canada) as a second between factor\n#     (Appendix 1, Results).\n#   - Inconsistent preferences. A point where the SV at a delay exceeds the SV at the preceding\n#     delay by more than 10% of the delayed amount, R2 > R1 + R/10 (Results, Consistency of\n#     preference).\n#   - Bayesian tests. Bayesian independent-samples t-tests in JASP, vmPFC against controls, on\n#     the EFT effect (AuC EFT minus AuC Standard, collapsing across amounts) and on the\n#     magnitude effect (AuC large minus AuC small, collapsing across conditions). \"Collapsing\"\n#     is the mean of the two: the controls' mean magnitude effect, 0.14, equals the difference\n#     of their mean AuCs for large and small rewards, 0.53 and 0.39 (Results, DD rates,\n#     paragraph 4).\n#\n# Details the paper leaves open, with the readings named in the criteria:\n#   - Delays in days for the hyperbolic fit. Readings: (a) 7, 30, 90, 180, 365, 1095, 3650;\n#     (b) 7, 30.44, 91.31, 182.62, 365.25, 1095.75, 3652.5.\n#   - R2 of a nonlinear fit. Readings: (a) 1 - SS residual / SS total about the mean of the\n#     seven SVs, which can be negative; (b) the squared correlation of the fitted and observed\n#     SVs. Whether k is bounded at 0 is not said; k >= 0 is the hyperbolic model's range and is\n#     used in both readings.\n#   - The AuC curve's first point. Myerson et al. (2001) start the curve at delay 0 with SV 1;\n#     the paper says only that vertical lines are drawn from each x value. Readings: (a) the\n#     point (0, 1) included; (b) the curve starting at the 1 week delay. The 1 week delay in\n#     months, 0.25 (a quarter month) or 7/30.44, is a standard choice that cannot change the\n#     outcome (it moves the AuC by under 0.001).\n#   - Fisher post hoc tests in a mixed design. Readings: (a) Fisher LSD on the cell means with\n#     the error term Statistica uses (the within-subject error for comparisons within a group,\n#     the pooled between and within error, with Satterthwaite df, for comparisons between\n#     groups); (b) uncorrected t-tests, paired within a group and independent (Student) between\n#     groups.\n#   - Sums of squares in the site control, which has two unbalanced between factors. Readings:\n#     (a) type III (Statistica's default); (b) type II. The post hoc means of that analysis\n#     (0.37 against 0.35 for patients) differ from the raw means of the main analysis, so they\n#     may be least squares means; readings are (a) least squares (unweighted marginal) means\n#     over site and (b) raw means.\n#   - The JASP prior for the Bayesian t-tests. Readings: (a) the JASP default, a Cauchy prior on\n#     effect size with scale 0.707, two-sided; (b) scale 1. BF10 (alternative over null) is\n#     reported, as the paper states.\n#   - Counting inconsistent preferences. Six successive pairs per curve (the seven delays; delay\n#     0 is not a point of the task). The group means the paper reports (0.75 and so on) are per\n#     condition; readings are (a) the mean over participants of the count per amount, averaged\n#     over the two amounts, and (b) the count summed over the two amounts.\n#   - Which four patients have lateral prefrontal damage. Not named in the text; the author\n#     takes it from the dataset where it says so, and the claims that need it are blocked\n#     otherwise.\nschema_version: 2\npaper: doi:10.7554/elife.67387\nclaims:\n- id: sample-matching\n  statement: The 12 vmPFC patients and 41 controls are matched in age (57.41 against 61.09\n    years), education (13.41 against 13.19 years) and sex (8 and 35 men).\n  source: Materials and methods, Participants, paragraph 1; Introduction, paragraph 5\n  quote: Twelve patients with lesions to vmPFC (8 males; mean age = 57.41 years, SD = 8.20 ... and\n    41 healthy controls (35 males; mean age = 61.09 years, SD = 6.58 ... matched to patients in age\n    (t 51 = 1.61; p = 0.11), education (t 51 = −0.22; p = 0.82), and gender balance (χ 2 = 2.12; p =\n    0.14)\n  statistics:\n  - about: age\n    test: independent t-test\n    statistic: t(51) = 1.61\n    p: 0.11\n    n: 12 patients and 41 controls\n  - about: education\n    test: independent t-test\n    statistic: t(51) = -0.22\n    p: 0.82\n    n: 12 patients and 41 controls\n  - about: sex\n    test: chi-square\n    statistic: chi2 = 2.12\n    p: 0.14\n    n: 12 patients and 41 controls\n  expected:\n  - quantity: patients\n    value: 12\n    tolerance: 0\n  - quantity: controls\n    value: 41\n    tolerance: 0\n  - quantity: men among patients\n    value: 8\n    tolerance: 0\n  - quantity: men among controls\n    value: 35\n    tolerance: 0\n  - quantity: patients' mean age\n    value: 57.41\n    tolerance: 5.741\n    unit: years\n  - quantity: controls' mean age\n    value: 61.09\n    tolerance: 6.109\n    unit: years\n  - quantity: patients' mean education\n    value: 13.41\n    tolerance: 1.341\n    unit: years\n  - quantity: controls' mean education\n    value: 13.19\n    tolerance: 1.319\n    unit: years\n  criterion: Counts must match exactly. Means within 10%. Reproduced when they hold and the two\n    independent t-tests (df 51) and the chi-square test on sex (Pearson, without continuity\n    correction, as the printed 2.12 is the uncorrected value for these counts) all give p >= 0.05.\n    Partially reproduced when the counts hold and some means or tests do not.\n- id: r2-condition\n  statement: Hyperbolic fits describe the EFT condition worse than the Standard condition (mean\n    R2 0.54 against 0.64), with a Group by Condition interaction at the threshold (p = 0.050)\n    that reflects the drop being in patients (0.72 to 0.41) more than in controls (0.62 to 0.58).\n  source: Materials and methods, Assessment of DD rates, paragraph 1; Results, DD rates, paragraph 1\n  quote: An ANOVA on R 2 values with Group (vmPFC patients, healthy controls), Condition (Standard,\n    EFT), and Reward magnitude (small, large) as factors confirmed a significant effect of Condition\n    (F 1,51 = 7.20, p = 0.009, partial η 2 = 0.12) reflecting the fact that R 2 values were lower\n    in the EFT condition than in the Standard condition (0.54 vs. 0.64).\n  statistics:\n  - about: Condition main effect\n    test: repeated-measures ANOVA\n    statistic: F(1,51) = 7.20, partial eta2 = 0.12\n    p: 0.009\n    n: 12 patients and 41 controls\n  - about: Group by Condition interaction\n    test: repeated-measures ANOVA\n    statistic: F(1,51) = 3.99, partial eta2 = 0.07\n    p: 0.050\n    n: 12 patients and 41 controls\n  expected:\n  - quantity: mean R2, Standard\n    value: 0.64\n    tolerance: 0.064\n  - quantity: mean R2, EFT\n    value: 0.54\n    tolerance: 0.054\n  - quantity: controls' mean R2, Standard\n    value: 0.62\n    tolerance: 0.062\n  - quantity: controls' mean R2, EFT\n    value: 0.58\n    tolerance: 0.058\n  - quantity: patients' mean R2, Standard\n    value: 0.72\n    tolerance: 0.072\n  - quantity: patients' mean R2, EFT\n    value: 0.41\n    tolerance: 0.041\n  - quantity: Condition F\n    value: 7.20\n    tolerance: 0.72\n  - quantity: Group by Condition F\n    value: 3.99\n    tolerance: 0.399\n  criterion: One fit of SV = 1/(1+kD) per participant, condition and amount, by nonlinear least\n    squares with k >= 0, on the seven SVs as fractions of the delayed amount (Assessment of DD\n    rates, paragraph 1). Group by Condition by Magnitude repeated-measures ANOVA on R2. The\n    overall means are over participants (the reported 0.64 and 0.54 are the participant-weighted\n    means of the group means). Run under the readings for delays in days and for R2 named in\n    the opening comment. Reproduced when, under one reading, the Condition effect has p < 0.05\n    with EFT lower, the interaction has p within 0.04 to 0.06 with the patients' drop larger, and\n    the means and the two F values are within tolerance. Partially reproduced when the Condition\n    effect and the direction of the interaction hold but some values do not. The other effects\n    of this ANOVA were all p > 0.09.\n- id: fig3-nonmonotonic-curves\n  statement: Discounting curves of vmPFC patients in the EFT condition are not always\n    monotonically decreasing, more so than in the other group and condition cells.\n  source: Results, DD rates, paragraph 1; Figure 3 and Figure 3 figure supplement 1\n  quote: This was especially apparent in vmPFC patients in the EFT condition whose discounting\n    curves were not always monotonically decreasing\n  criterion: Individual curves, SV against delay, one per participant, condition and amount, as\n    Figure 3 figure supplement 1 plots them. A curve is non-monotonic when the SV at any delay\n    exceeds the SV at the preceding delay. Reproduced when at least one patient's EFT curve is\n    non-monotonic and the share of non-monotonic curves is highest in patients in the EFT\n    condition of the four group and condition cells. The shares are reported in every cell.\n- id: auc-magnitude-effect\n  statement: Across groups, large rewards are discounted less steeply than small ones (main\n    effect of Reward magnitude on AuC).\n  source: Results, DD rates, paragraph 2; Figure 4\n  quote: An ANOVA on AuCs with Group (vmPFC patients, healthy controls), Condition (Standard, EFT),\n    and Reward magnitude (small, large) as factors revealed an effect of Reward magnitude (F 1,51 =\n    13.17, p = 0.0007, partial η 2 = 0.20)\n  statistics:\n  - test: repeated-measures ANOVA\n    statistic: F(1,51) = 13.17, partial eta2 = 0.20\n    p: 0.0007\n    n: 12 patients and 41 controls\n  expected:\n  - quantity: Reward magnitude F\n    value: 13.17\n    tolerance: 1.317\n  - quantity: partial eta squared\n    value: 0.20\n    tolerance: 0.02\n  criterion: AuC per participant, condition and amount as in the opening comment, under both\n    readings of the curve's first point. Group (between) by Condition by Reward magnitude\n    (within) repeated-measures ANOVA (Statistical analyses). Reproduced when, under one reading,\n    the magnitude effect has p < 0.05 with large-reward AuCs higher and F and partial eta\n    squared within tolerance; partially reproduced when only the significance and direction\n    hold.\n- id: auc-group-by-magnitude\n  statement: The magnitude effect differs between groups (Group by Reward magnitude interaction\n    on AuC).\n  source: Results, DD rates, paragraph 2; Figure 4\n  quote: qualified by a Group × Reward magnitude interaction (F 1,51 = 9.49, p = 0.003, partial η 2\n    = 0.16)\n  statistics:\n  - test: repeated-measures ANOVA\n    statistic: F(1,51) = 9.49, partial eta2 = 0.16\n    p: 0.003\n    n: 12 patients and 41 controls\n  expected:\n  - quantity: Group by Reward magnitude F\n    value: 9.49\n    tolerance: 0.949\n  - quantity: partial eta squared\n    value: 0.16\n    tolerance: 0.016\n  depends_on:\n  - auc-magnitude-effect\n  criterion: The same ANOVA as auc-magnitude-effect. Reproduced when, under one reading of the\n    curve's first point, the interaction has p < 0.05 with the controls' magnitude effect larger\n    and F and partial eta squared within tolerance; partially reproduced when only the\n    significance and direction hold.\n- id: auc-controls-magnitude\n  statement: Healthy controls discount large rewards less steeply than small rewards (the\n    magnitude effect).\n  source: Results, DD rates, paragraph 2; Figure 4\n  quote: Fisher post hoc tests showed that healthy controls discounted large rewards less steeply\n    than small rewards (i.e., magnitude effect; p < 0.0001)\n  statistics:\n  - test: Fisher post hoc\n    p: 0.0001\n    p_relation: \"<\"\n    n: 41 controls\n  depends_on:\n  - auc-group-by-magnitude\n  criterion: Controls' AuC for large against small rewards, averaged over conditions, under\n    the readings of the Fisher test and of the curve's first point named in the opening comment.\n    Reproduced when, under one reading, p < 0.0001 with large-reward AuC higher; partially\n    reproduced when p < 0.05 with that direction but not below 0.0001.\n- id: auc-patients-no-magnitude\n  statement: vmPFC patients discount large and small rewards at similar rates (no magnitude\n    effect).\n  source: Results, DD rates, paragraph 2; Figure 4\n  quote: whereas vmPFC patients discounted large and small rewards at similar rates (p = 0.76)\n  statistics:\n  - test: Fisher post hoc\n    p: 0.76\n    n: 12 patients\n  depends_on:\n  - auc-group-by-magnitude\n  criterion: A claim of absence, judged on the paper's test, the Fisher post hoc comparison of\n    the patients' AuC for large against small rewards after the three-way ANOVA (Statistical\n    analyses), at p < 0.05 two-tailed. Reproduced when the test does not find a difference;\n    not reproduced when it does. The test is run as Fisher LSD within the ANOVA (reading a of\n    the opening comment); the paired t-test (reading b) is shown as a variant. The mean\n    difference is reported.\n- id: auc-group-large\n  statement: vmPFC patients discount large rewards more steeply than controls (lower AuC).\n  source: Results, DD rates, paragraph 2; Figure 4\n  quote: Relatedly, vmPFC patients showed steeper DD than controls for the large rewards (p = 0.04)\n  statistics:\n  - test: Fisher post hoc\n    p: 0.04\n    n: 12 patients and 41 controls\n  depends_on:\n  - auc-group-by-magnitude\n  criterion: Patients against controls on AuC for large rewards, averaged over conditions, under\n    the readings of the Fisher test and of the curve's first point named in the opening comment.\n    Reproduced when, under one reading, p < 0.05 with patients lower.\n- id: auc-group-small-none\n  statement: vmPFC patients and controls do not differ in discounting of small rewards.\n  source: Results, DD rates, paragraph 2; Figure 4\n  quote: but not for the small rewards (p = 0.67)\n  statistics:\n  - test: Fisher post hoc\n    p: 0.67\n    n: 12 patients and 41 controls\n  depends_on:\n  - auc-group-by-magnitude\n  criterion: A claim of absence, judged on the paper's test, the Fisher post hoc comparison of\n    patients against controls on AuC for small rewards after the three-way ANOVA, at p < 0.05\n    two-tailed. Reproduced when the test does not find a difference; not reproduced when it\n    does. The test is run as Fisher LSD within the ANOVA (reading a); the independent t-test\n    (reading b) is shown as a variant. The mean difference is reported.\n- id: auc-eft-effect\n  statement: EFT cues reduce delay discounting (higher AuC in EFT than Standard) in both groups\n    (main effect of Condition).\n  source: Results, DD rates, paragraph 2; Figure 4; Discussion, paragraph 1\n  quote: Crucially, there was a significant effect of Condition (F 1,51 = 54.33, p < 0.0001, partial\n    η 2 = 0.52), indicating that both healthy controls and vmPFC patients had reduced DD rates in\n    the EFT compared to the Standard condition (EFT effect).\n  statistics:\n  - test: repeated-measures ANOVA\n    statistic: F(1,51) = 54.33, partial eta2 = 0.52\n    p: 0.0001\n    p_relation: \"<\"\n    n: 12 patients and 41 controls\n  expected:\n  - quantity: Condition F\n    value: 54.33\n    tolerance: 5.433\n  - quantity: partial eta squared\n    value: 0.52\n    tolerance: 0.052\n  depends_on:\n  - auc-magnitude-effect\n  criterion: The same ANOVA as auc-magnitude-effect. Reproduced when, under one reading of the\n    curve's first point, the Condition effect has p < 0.0001 with EFT AuCs higher, F and partial\n    eta squared are within tolerance, and the mean EFT minus Standard AuC is positive in each\n    group. Partially reproduced when the effect is significant with that direction but some of\n    the rest fails.\n- id: auc-no-group-by-condition\n  statement: The EFT effect does not differ between vmPFC patients and controls (no Group by\n    Condition interaction), and no other effect of the AuC ANOVA is significant.\n  source: Results, DD rates, paragraph 2\n  quote: There were no other significant effects (p > 0.07 in all cases). In particular, the Group\n    × Condition interaction was not significant (F 1,51 = 2.18, p = 0.14, partial η 2 = 0.04).\n  statistics:\n  - about: Group by Condition interaction\n    test: repeated-measures ANOVA\n    statistic: F(1,51) = 2.18, partial eta2 = 0.04\n    p: 0.14\n    n: 12 patients and 41 controls\n  - about: Group main effect, Condition by Magnitude, Group by Condition by Magnitude\n    test: repeated-measures ANOVA\n    p: 0.07\n    p_relation: \">\"\n    n: 12 patients and 41 controls\n  depends_on:\n  - auc-magnitude-effect\n  criterion: A claim of absence, judged on the paper's test, the three-way repeated-measures\n    ANOVA on AuC at p < 0.05. Reproduced when the Group by Condition interaction, the Group main\n    effect, the Condition by Magnitude interaction and the three-way interaction all have p >=\n    0.05; not reproduced when the Group by Condition interaction is significant; partially\n    reproduced when only one of the other three is. F and partial eta squared of each are\n    reported, under both readings of the curve's first point.\n- id: bayes-eft-effect\n  statement: A Bayesian t-test gives anecdotal evidence for no group difference in the EFT\n    effect (BF10 0.738; EFT minus Standard AuC 0.17, SD 0.21, in patients and 0.26, SD 0.17, in\n    controls).\n  source: Results, DD rates, paragraph 3\n  quote: Bayesian-independent samples t-tests were conducted on the EFT effect between vmPFC patients\n    and controls ... The results show a Bayes factor of 0.738.\n  statistics:\n  - test: Bayesian independent-samples t-test (JASP)\n    statistic: BF10 = 0.738\n    n: 12 patients and 41 controls\n    p: 1\n    p_relation: \"<\"\n  expected:\n  - quantity: patients' mean EFT effect\n    value: 0.17\n    tolerance: 0.021\n  - quantity: patients' SD of EFT effect\n    value: 0.21\n    tolerance: 0.021\n  - quantity: controls' mean EFT effect\n    value: 0.26\n    tolerance: 0.026\n  - quantity: controls' SD of EFT effect\n    value: 0.17\n    tolerance: 0.017\n  - quantity: Bayes factor BF10\n    value: 0.738\n    tolerance: 0.0738\n  depends_on:\n  - auc-eft-effect\n  criterion: Per participant, the mean over the two amounts of AuC EFT minus AuC Standard. A\n    Bayesian independent-samples t-test of patients against controls, under the readings of the\n    JASP prior and of the curve's first point named in the opening comment. Reproduced when,\n    under one reading, the means, SDs and BF10 are within tolerance (the patients' mean within\n    its SD over the root of 12, 0.06, is not used; 10% of the larger of mean and SD, 0.021, is\n    used for both patients' values) and BF10 is between 1/3 and 1, anecdotal evidence for the\n    null. Partially reproduced when BF10 is below 1 but outside tolerance.\n- id: bayes-magnitude-effect\n  statement: A Bayesian t-test gives strong evidence for a group difference in the magnitude\n    effect (BF10 11.52; large minus small AuC 0.01, SD 0.10, in patients and 0.14, SD 0.13, in\n    controls).\n  source: Results, DD rates, paragraph 3\n  quote: It may be contrasted with the Bayes factor for the group difference in the magnitude effect\n    ... which equals 11.52, representing strong evidence for the alternative hypothesis and against\n    the null\n  statistics:\n  - test: Bayesian independent-samples t-test (JASP)\n    statistic: BF10 = 11.52\n    n: 12 patients and 41 controls\n    p: 1\n    p_relation: \"<\"\n  expected:\n  - quantity: patients' mean magnitude effect\n    value: 0.01\n    tolerance: 0.01\n  - quantity: patients' SD of magnitude effect\n    value: 0.10\n    tolerance: 0.01\n  - quantity: controls' mean magnitude effect\n    value: 0.14\n    tolerance: 0.014\n  - quantity: controls' SD of magnitude effect\n    value: 0.13\n    tolerance: 0.013\n  - quantity: Bayes factor BF10\n    value: 11.52\n    tolerance: 1.152\n  depends_on:\n  - auc-group-by-magnitude\n  criterion: Per participant, the mean over the two conditions of AuC large minus AuC small. A\n    Bayesian independent-samples t-test of patients against controls, under the readings of the\n    JASP prior and of the curve's first point named in the opening comment. The patients' mean,\n    0.01, is printed to two decimals, so its tolerance is 0.01 (the rounding step; 10% of it\n    would be below the printing precision). Reproduced when, under one reading, the means, SDs\n    and BF10 are within tolerance; partially reproduced when BF10 is above 10 (strong evidence)\n    but some values are not within tolerance.\n- id: auc-without-lateral\n  statement: Excluding the four patients with lateral prefrontal damage, the results hold; the\n    Group by Reward magnitude interaction is stronger, controls show a magnitude effect (0.53\n    against 0.39) and patients do not (0.36 against 0.40); the EFT effect holds with no Group by\n    Condition interaction.\n  source: Results, DD rates, paragraph 4\n  quote: Again, the ANOVA yielded a Reward magnitude effect (F 1,47 = 4.80, p = 0.03, partial η 2 =\n    0.09), and, importantly, a Group × Reward magnitude interaction that was even stronger than in\n    the original ANOVA (F 1,47 = 13.32, p = 0.0006, partial η 2 = 0.22), indicating that controls\n    (0.53 vs. 0.39; p < 0.0001), but not vmPFC patients (0.36 vs. 0.40; p = 0.43), discounted large\n    rewards less than small rewards.\n  statistics:\n  - about: Reward magnitude main effect\n    test: repeated-measures ANOVA\n    statistic: F(1,47) = 4.80, partial eta2 = 0.09\n    p: 0.03\n    n: 8 patients and 41 controls\n  - about: Group by Reward magnitude interaction\n    test: repeated-measures ANOVA\n    statistic: F(1,47) = 13.32, partial eta2 = 0.22\n    p: 0.0006\n    n: 8 patients and 41 controls\n  - about: controls, large against small\n    test: Fisher post hoc\n    p: 0.0001\n    p_relation: \"<\"\n    n: 41 controls\n  - about: patients, large against small\n    test: Fisher post hoc\n    p: 0.43\n    n: 8 patients\n  - about: Condition main effect\n    test: repeated-measures ANOVA\n    statistic: F(1,47) = 33.84, partial eta2 = 0.42\n    p: 0.000001\n    n: 8 patients and 41 controls\n  - about: Group by Condition interaction\n    test: repeated-measures ANOVA\n    statistic: F(1,47) = 2.89, partial eta2 = 0.05\n    p: 0.095\n    n: 8 patients and 41 controls\n  - about: all other effects\n    test: repeated-measures ANOVA\n    p: 0.23\n    p_relation: \">\"\n    n: 8 patients and 41 controls\n  expected:\n  - quantity: controls' mean AuC, large\n    value: 0.53\n    tolerance: 0.053\n  - quantity: controls' mean AuC, small\n    value: 0.39\n    tolerance: 0.039\n  - quantity: patients' mean AuC, large\n    value: 0.36\n    tolerance: 0.036\n  - quantity: patients' mean AuC, small\n    value: 0.40\n    tolerance: 0.040\n  - quantity: Reward magnitude F\n    value: 4.80\n    tolerance: 0.48\n  - quantity: Group by Reward magnitude F\n    value: 13.32\n    tolerance: 1.332\n  - quantity: Condition F\n    value: 33.84\n    tolerance: 3.384\n  - quantity: Group by Condition F\n    value: 2.89\n    tolerance: 0.289\n  depends_on:\n  - auc-group-by-magnitude\n  - auc-eft-effect\n  criterion: The three-way ANOVA of auc-magnitude-effect on the 8 patients without lateral\n    prefrontal damage and the 41 controls (df 1,47). Which four patients are excluded must come\n    from the dataset; when it does not say, the claim is blocked, as the text does not name them.\n    Reproduced when, under one reading of the curve's first point and of the Fisher test, the\n    magnitude and Group by Magnitude effects and the Condition effect have p < 0.05 in the\n    reported directions, the Group by Condition interaction and all other effects have p >= 0.05,\n    the controls' post hoc has p < 0.0001 and the patients' has p >= 0.05, and the four means\n    and four F values are within tolerance. Partially reproduced when the pattern of\n    significance holds and some values do not.\n- id: lateral-vs-confined-magnitude\n  statement: Among patients, the magnitude effect is smaller in those with damage confined to\n    vmPFC than in those with additional lateral prefrontal damage (-0.04 against 0.10).\n  source: Results, DD rates, paragraph 4\n  quote: Note that the magnitude effect was even smaller in patients with damage confined to the\n    vmPFC than in patients with additional damage to the lateral prefrontal cortex (−0.04 vs. 0.10;\n    t (10) = −2.60; p = 0.03)\n  statistics:\n  - test: independent t-test\n    statistic: t(10) = -2.60\n    p: 0.03\n    n: 8 confined and 4 lateral patients\n  expected:\n  - quantity: mean magnitude effect, confined patients\n    value: -0.04\n    tolerance: 0.01\n  - quantity: mean magnitude effect, patients with lateral damage\n    value: 0.10\n    tolerance: 0.01\n  - quantity: t\n    value: -2.60\n    tolerance: 0.26\n  depends_on:\n  - bayes-magnitude-effect\n  criterion: The magnitude effect per patient as in bayes-magnitude-effect (mean over conditions\n    of AuC large minus AuC small); a two-tailed Student t-test with pooled variance (df 10, as\n    printed), confined against lateral. The means are printed to two decimals, so their\n    tolerance is the rounding step, 0.01. Which patients have lateral damage must come from the\n    dataset; the claim is blocked otherwise. Reproduced when, under one reading of the curve's\n    first point, both means and t are within tolerance and p < 0.05; partially reproduced when\n    p < 0.05 with the confined group lower but some values are not within tolerance.\n- id: inconsistent-preferences\n  statement: vmPFC patients make more inconsistent preferences than controls in the EFT condition\n    (1.12 against 0.61) but not in the Standard condition (0.75 against 0.94), a Group by\n    Condition interaction.\n  source: Results, Consistency of preference, paragraph 1\n  quote: An ANOVA on the number of inconsistent preferences with Group, Condition, and Reward\n    magnitude as factors revealed a significant Group × Condition interaction (F 1,51 = 5.01, p =\n    0.03, partial η 2 = 0.09).\n  statistics:\n  - about: Group by Condition interaction\n    test: repeated-measures ANOVA\n    statistic: F(1,51) = 5.01, partial eta2 = 0.09\n    p: 0.03\n    n: 12 patients and 41 controls\n  - about: Standard, patients against controls\n    test: Fisher post hoc\n    p: 0.31\n    n: 12 patients and 41 controls\n  - about: EFT, patients against controls\n    test: Fisher post hoc\n    p: 0.007\n    n: 12 patients and 41 controls\n  - about: all other effects\n    test: repeated-measures ANOVA\n    p: 0.13\n    p_relation: \">\"\n    n: 12 patients and 41 controls\n  expected:\n  - quantity: patients' mean inconsistent preferences, Standard\n    value: 0.75\n    tolerance: 0.075\n  - quantity: controls' mean inconsistent preferences, Standard\n    value: 0.94\n    tolerance: 0.094\n  - quantity: patients' mean inconsistent preferences, EFT\n    value: 1.12\n    tolerance: 0.112\n  - quantity: controls' mean inconsistent preferences, EFT\n    value: 0.61\n    tolerance: 0.061\n  - quantity: Group by Condition F\n    value: 5.01\n    tolerance: 0.501\n  criterion: Per participant, condition and amount, the number of successive delay pairs with\n    SV2 > SV1 + R/10, R the delayed amount (Results, Consistency of preference). Group by\n    Condition by Magnitude repeated-measures ANOVA on the counts. The group means under both\n    readings of the count named in the opening comment, and the post hoc tests under both\n    readings of the Fisher test. Reproduced when, under one reading, the interaction has p <\n    0.05, the EFT post hoc has p < 0.05 with patients higher, the Standard post hoc has p >=\n    0.05, all other effects have p >= 0.05, and the four means and F are within tolerance.\n    Partially reproduced when the interaction and the two post hoc results hold and some values\n    do not.\n- id: site-control\n  statement: Adding testing site (Italy, Canada) as a factor leaves the AuC results unchanged;\n    site has no effect and enters no significant interaction.\n  source: Appendix 1, Results, DD rates-control analysis on cultural effects\n  quote: Again, the ANOVA yielded a Reward magnitude effect (F 1,49 = 12.93, p = 0.0007, partial η 2\n    = 0.20) and a Group × Reward magnitude interaction (F 1,49 = 7.97, p = 0.006, partial η 2 =\n    0.13), indicating that controls (0.53 vs. 0.39; p = 0.001), but not vmPFC patients (0.37 vs.\n    0.35; p = 0.70), discounted large rewards less than small rewards.\n  statistics:\n  - about: Reward magnitude main effect\n    test: repeated-measures ANOVA with Testing site\n    statistic: F(1,49) = 12.93, partial eta2 = 0.20\n    p: 0.0007\n    n: 12 patients and 41 controls\n  - about: Group by Reward magnitude interaction\n    test: repeated-measures ANOVA with Testing site\n    statistic: F(1,49) = 7.97, partial eta2 = 0.13\n    p: 0.006\n    n: 12 patients and 41 controls\n  - about: controls, large against small\n    test: Fisher post hoc\n    p: 0.001\n    n: 41 controls\n  - about: patients, large against small\n    test: Fisher post hoc\n    p: 0.70\n    n: 12 patients\n  - about: Condition main effect\n    test: repeated-measures ANOVA with Testing site\n    statistic: F(1,49) = 45.84, partial eta2 = 0.48\n    p: 0.00001\n    n: 12 patients and 41 controls\n  - about: Group by Condition interaction\n    test: repeated-measures ANOVA with Testing site\n    statistic: F(1,49) = 1.44, partial eta2 = 0.03\n    p: 0.23\n    n: 12 patients and 41 controls\n  - about: other effects\n    test: repeated-measures ANOVA with Testing site\n    p: 0.11\n    p_relation: \">\"\n    n: 12 patients and 41 controls\n  - about: Testing site main effect and its interactions\n    test: repeated-measures ANOVA with Testing site\n    p: 0.14\n    p_relation: \">\"\n    n: 12 patients and 41 controls\n  expected:\n  - quantity: Reward magnitude F\n    value: 12.93\n    tolerance: 1.293\n  - quantity: Group by Reward magnitude F\n    value: 7.97\n    tolerance: 0.797\n  - quantity: Condition F\n    value: 45.84\n    tolerance: 4.584\n  - quantity: Group by Condition F\n    value: 1.44\n    tolerance: 0.144\n  - quantity: controls' mean AuC, large\n    value: 0.53\n    tolerance: 0.053\n  - quantity: controls' mean AuC, small\n    value: 0.39\n    tolerance: 0.039\n  - quantity: patients' mean AuC, large\n    value: 0.37\n    tolerance: 0.037\n  - quantity: patients' mean AuC, small\n    value: 0.35\n    tolerance: 0.035\n  depends_on:\n  - auc-magnitude-effect\n  criterion: Group and Testing site between, Condition and Reward magnitude within (Appendix 1,\n    Results); df 1,49. The site of each participant must come from the dataset. Run under the\n    readings named in the opening comment for the sums of squares, the post hoc means, the\n    Fisher test and the curve's first point. Reproduced when, under one reading, the magnitude,\n    Group by Magnitude and Condition effects have p < 0.05 in the reported directions, the Group\n    by Condition interaction, site and every interaction with site have p >= 0.05, the controls'\n    post hoc has p < 0.05 and the patients' p >= 0.05, and the F values and means are within\n    tolerance. Partially reproduced when the pattern of significance holds and some values do\n    not.\n- id: eft-ability-italy\n  statement: The Italian vmPFC patients produce fewer internal (episodic) details than their 11\n    controls on the cue-word test (11.45 against 25.51) but a similar number of external details\n    (11.39 against 11.96).\n  source: Materials and methods, Cognitive profile, paragraph 1; Table 2\n  quote: Post hoc Fisher tests showed that vmPFC patients produced fewer internal details (11.45 vs.\n    25.51; p = 0.004) but a similar number of external details than controls (11.39 vs. 11.96; p =\n    0.89).\n  statistics:\n  - about: Time main effect\n    test: repeated-measures ANOVA\n    statistic: F(1,13) = 14.66, partial eta2 = 0.53\n    p: 0.002\n    n: 4 patients and 11 controls\n  - about: Group main effect\n    test: repeated-measures ANOVA\n    statistic: F(1,13) = 6.16, partial eta2 = 0.32\n    p: 0.02\n    n: 4 patients and 11 controls\n  - about: Detail main effect\n    test: repeated-measures ANOVA\n    statistic: F(1,13) = 9.14, partial eta2 = 0.41\n    p: 0.009\n    n: 4 patients and 11 controls\n  - about: Group by Detail interaction\n    test: repeated-measures ANOVA\n    statistic: F(1,13) = 8.99, partial eta2 = 0.40\n    p: 0.01\n    n: 4 patients and 11 controls\n  - about: internal details, patients against controls\n    test: Fisher post hoc\n    p: 0.004\n    n: 4 patients and 11 controls\n  - about: external details, patients against controls\n    test: Fisher post hoc\n    p: 0.89\n    n: 4 patients and 11 controls\n  expected:\n  - quantity: patients' internal details\n    value: 11.45\n    tolerance: 1.145\n  - quantity: controls' internal details\n    value: 25.51\n    tolerance: 2.551\n  - quantity: patients' external details\n    value: 11.39\n    tolerance: 1.139\n  - quantity: controls' external details\n    value: 11.96\n    tolerance: 1.196\n  - quantity: details for past events, all participants\n    value: 18.19\n    tolerance: 1.819\n  - quantity: details for future events, all participants\n    value: 15.37\n    tolerance: 1.537\n  criterion: Mean internal and external details per event, averaged over trials (Appendix 1,\n    Assessment of EFT), for past and future events. Group by Time (past, future) by Detail\n    (internal, external) ANOVA, Group between (Cognitive profile). The 11 controls are those of\n    Bertossi et al. (2016b), not the DD controls; the claim needs their scores in the dataset.\n    Reproduced when, under one reading of the Fisher test, the Time, Group, Detail and Group by\n    Detail effects have p < 0.05, the internal post hoc has p < 0.05 with patients lower, the\n    external post hoc has p >= 0.05, no other effect has p < 0.05, and the means are within\n    tolerance. Partially reproduced when the Group by Detail pattern holds and some values do\n    not.\n- id: eft-ability-canada\n  statement: The Canadian vmPFC patients produce fewer internal details than their 18 controls\n    on the cue-word test (10.63 against 31.78) and not significantly fewer external details\n    (16.79 against 25.65).\n  source: Materials and methods, Cognitive profile, paragraph 1; Table 2\n  quote: The same ANOVA on the Canadian sample revealed an effect of Group (F 1,22 = 17.76, p =\n    0.0003, partial η 2 = 0.44), qualified by a significant Group × Detail interaction (F 1,22 =\n    4.72, p = 0.04, partial η 2 = 0.18), again indicating that vmPFC patients produced fewer\n    internal details (10.63 vs. 31.78; p = 0.0003) but a similar number of external details than\n    controls (16.79 vs. 25.65; p = 0.09).\n  statistics:\n  - about: Group main effect\n    test: repeated-measures ANOVA\n    statistic: F(1,22) = 17.76, partial eta2 = 0.44\n    p: 0.0003\n    n: 6 patients and 18 controls\n  - about: Group by Detail interaction\n    test: repeated-measures ANOVA\n    statistic: F(1,22) = 4.72, partial eta2 = 0.18\n    p: 0.04\n    n: 6 patients and 18 controls\n  - about: internal details, patients against controls\n    test: Fisher post hoc\n    p: 0.0003\n    n: 6 patients and 18 controls\n  - about: external details, patients against controls\n    test: Fisher post hoc\n    p: 0.09\n    n: 6 patients and 18 controls\n  expected:\n  - quantity: patients' internal details\n    value: 10.63\n    tolerance: 1.063\n  - quantity: controls' internal details\n    value: 31.78\n    tolerance: 3.178\n  - quantity: patients' external details\n    value: 16.79\n    tolerance: 1.679\n  - quantity: controls' external details\n    value: 25.65\n    tolerance: 2.565\n  criterion: As eft-ability-italy, on the Canadian patients with cue-word data (six; P5 and P10\n    have none in Table 1, which df 22 confirms) and the 18 controls of Kwan et al. (2016).\n    Reproduced when, under one reading of the Fisher test, the Group and Group by Detail effects\n    have p < 0.05, the internal post hoc has p < 0.05 with patients lower, the external post hoc\n    has p >= 0.05, no other effect has p < 0.05, and the means are within tolerance. Partially\n    reproduced when the Group by Detail pattern holds and some values do not.\n- id: lesion-overlap\n  statement: Patients' lesions overlap most in Brodmann areas 11, 10 and 32 (mean lesion volumes\n    12.50, 5.70 and 3.71 cc); lesions are bilateral in 10 patients and left-lateralized in 2.\n  source: Materials and methods, Lesion analysis, paragraph 1; Participants, paragraph 1; Figure 1\n  quote: Included patients had lesions mainly affecting Brodmann areas (BAs) 10, 11, 32, 24, and 25,\n    with the region of maximal overlap occurring in BAs 11 (M = 12.50 cc, SD = 10.79), 10 (M = 5.70\n    cc, SD = 6.46), and 32 (M = 3.71 cc, SD = 3.64)\n  expected:\n  - quantity: mean lesion volume in BA 11\n    value: 12.50\n    tolerance: 1.25\n    unit: cc\n  - quantity: mean lesion volume in BA 10\n    value: 5.70\n    tolerance: 0.57\n    unit: cc\n  - quantity: mean lesion volume in BA 32\n    value: 3.71\n    tolerance: 0.371\n    unit: cc\n  - quantity: bilateral lesions\n    value: 10\n    tolerance: 0\n  criterion: From the lesion maps on the MNI template (Lesion analysis), if the dataset holds\n    them; the Brodmann atlas used is not named, and the MRIcro Brodmann template distributed\n    with the software is the reading. Reproduced when the three volumes are within tolerance,\n    BAs 11, 10 and 32 hold the largest mean volumes, and 10 lesions are bilateral. Partially\n    reproduced when the ranking and the bilateral count hold and some volumes do not.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Two fixes before checking: the Bayes-factor claims should not carry an invented p-value, and I need to confirm my statement about the chi-square.

**Agent calls Bash**

```bash
python -c "
from scipy.stats import chi2_contingency
t=[[8,4],[35,6]]
print(chi2_contingency(t,correction=False)[:2], chi2_contingency(t,correction=True)[:2])"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    from scipy.stats import chi2_contingency
ModuleNotFoundError: No module named 'scipy'
```

**Agent calls Bash**

```bash
python -c "
a,b,c,d=8,4,35,6;n=a+b+c+d
print(n*(a*d-b*c)**2/((a+b)*(c+d)*(a+c)*(b+d)), n*(abs(a*d-b*c)-n/2)**2/((a+b)*(c+d)*(a+c)*(b+d)))"
```

```
2.120400831915296 1.0747932028738891
```

**Agent**

The chi-square checks out (uncorrected gives 2.12). Now I'll remove the invented Bayes p-values and simplify that tolerance.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ciaramelli-2021.yaml",
 "old_string": "    and controls ... The results show a Bayes factor of 0.738.\n  statistics:\n  - test: Bayesian independent-samples t-test (JASP)\n    statistic: BF10 = 0.738\n    n: 12 patients and 41 controls\n    p: 1\n    p_relation: \"<\"\n  expected:\n  - quantity: patients' mean EFT effect\n    value: 0.17\n    tolerance: 0.021",
 "new_string": "    and controls ... The results show a Bayes factor of 0.738.\n  expected:\n  - quantity: patients' mean EFT effect\n    value: 0.17\n    tolerance: 0.017"
}
```

```
The file claims/ciaramelli-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ciaramelli-2021.yaml",
 "old_string": "    under one reading, the means, SDs and BF10 are within tolerance (the patients' mean within\n    its SD over the root of 12, 0.06, is not used; 10% of the larger of mean and SD, 0.021, is\n    used for both patients' values) and BF10 is between 1/3 and 1, anecdotal evidence for the\n    null. Partially reproduced when BF10 is below 1 but outside tolerance.",
 "new_string": "    under one reading, the means, SDs and BF10 are within tolerance and BF10 is between 1/3 and\n    1, anecdotal evidence for the null (Jeffreys, as the paper cites). Partially reproduced when\n    BF10 is below 1 but outside tolerance. The paper reports a Bayes factor, no p-value."
}
```

```
The file claims/ciaramelli-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/ciaramelli-2021.yaml",
 "old_string": "    the null\n  statistics:\n  - test: Bayesian independent-samples t-test (JASP)\n    statistic: BF10 = 11.52\n    n: 12 patients and 41 controls\n    p: 1\n    p_relation: \"<\"\n  expected:",
 "new_string": "    the null\n  expected:"
}
```

```
The file claims/ciaramelli-2021.yaml has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/ciaramelli-2021.yaml paper/10.7554-elife.67387.txt; grep -nE "—|rather" claims/ciaramelli-2021.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import yaml;d=yaml.safe_load(open('claims/ciaramelli-2021.yaml'))['claims']
print(len(d),sum('statistics' in c for c in d),sum(len(c.get('statistics',[])) for c in d),sum('criterion' in c for c in d))"; git status --short
```

```
20 16 44 20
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
?? claims/ciaramelli-2021.yaml
?? scripts
```

**Agent**

I wrote `claims/ciaramelli-2021.yaml`. The quote checker passes with 0 problems.

**Text read:** the version of record (eLife, PMC8331177, from Europe PMC). That covers the main text, the Materials and methods, Tables 1 and 2, the figure legends and Appendix 1 (patient recruitment, how future thinking was assessed, and the testing-site control analysis). There was no PDF, and none was needed: the text prints every statistic the figures support. The source-data files, including Source data 1 ("Statistical analyses"), were not supplied, but no claim depends on a number found only in them. The paper links no code; its analyses were run in Statistica and JASP.

**Claims:** 20, all with quotes and all with criteria. 16 carry statistics, 44 entries in all.
- **Sample:** the patient and control groups are matched on age, education and sex.
- **Curve fits:** fits of the hyperbolic discounting formula, SV = 1/(1+kD), describe the EFT (episodic future thinking) condition worse than the Standard condition.
- **Non-monotonic curves:** patients' curves in the EFT condition do not always decrease with delay.
- **Area-under-curve ANOVA:**
  - main effect of reward size;
  - a Group by reward-size interaction;
  - controls show a size effect, patients do not (a claim of absence);
  - patients discount large rewards more steeply than controls;
  - no group difference for small rewards (absence);
  - main effect of Condition (EFT reduces discounting);
  - no Group by Condition interaction and no other effects (absence).
- **Bayes factors:** 0.738 for the EFT effect and 11.52 for the size effect. They are recorded as expected values with no statistics entry, because the paper reports no p-value for them.
- **Patients with lateral prefrontal damage:** the results with those 4 patients excluded, and a confined-versus-lateral t-test.
- **Inconsistent preferences:** a Group by Condition interaction (patients make more in the EFT condition only).
- **Testing site:** adding site as a factor changes nothing.
- **Future-thinking ability:** patients produce fewer episodic details on the cue-word test, in the Italian and in the Canadian sample.
- **Lesion overlap:** largest in Brodmann areas 11, 10 and 32.

**Details the paper leaves open, with the readings named:**
- **Delays in days** for the hyperbolic fit: 30/365-day months and years, or 30.44/365.25.
- **R2 of the nonlinear fit:** 1 − SSres/SStot, or the squared correlation of fitted and observed values (k ≥ 0 in both).
- **First point of the area-under-curve:** include the point at delay 0 with value 1 (the standard method of Myerson et al., 2001), or start at 1 week. Converting 1 week to months is a standard choice that cannot change the outcome.
- **Fisher post hoc tests:** Fisher LSD on the ANOVA's error terms, or uncorrected paired and independent t-tests.
- **Site-control ANOVA:** type III or type II sums of squares, and least-squares or raw means. Its patient means (0.37 vs 0.35) differ from the raw means of the main analysis.
- **JASP prior:** Cauchy scale 0.707 (the JASP default) or 1.
- **Inconsistent-preference counts:** averaged over the two reward sizes, or summed.

Two details are settled by the paper's own numbers. "Collapsing across" conditions means averaging: the controls' 0.14 equals 0.53 − 0.39. And the sex test is a chi-square without continuity correction: I recomputed it from the counts and got 2.12.

**Missing from the paper:**
- **The four patients with lateral prefrontal damage are not named.** Two claims depend on knowing which they are, so they are blocked unless the dataset identifies them.
- **Some claims need data the dataset may lack:** each participant's testing site, the cue-word test scores of the Italian and Canadian control groups (these come from earlier studies and are not the 41 controls of this task), and the lesion maps. Whether the dataset holds them is for the author to find.

Untracked files I did not create (shell config files, `.idea`, `.vscode`, `scripts`, `.mcp.json`) are in the working tree. I left them alone.

## End of run

17 turns, 4 minutes, $1.34 at API prices, result: success.
