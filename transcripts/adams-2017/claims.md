# adams-2017 · claims · run 47004393605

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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0188226.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/adams-2017.yaml; head -40 claims/giancardo-2016.yaml; grep -rn "tappy" -i papers/ datasets/ 2>/dev/null | head; sed -n 1,80p tools/claims_check.py
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0188226
title: High-accuracy detection of early Parkinson's Disease using multiple characteristics of finger movement
  while typing
datasets:
- archive: physionet
  id: tappy
  relation: primary
# Claims for Giancardo, Sanchez-Ferro, Arroyo-Gallego et al. (2016), Sci. Rep. 6, 34468, on
# PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD).
# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-11-30,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC5050498, open access JATS,
# flattened to paper/10.1038-srep34468.txt), with main text, Results, Discussion, Experimental
# Procedures, Methods, figure legends and Tables 1 to 4. The Supplementary Information
# (Figs S.1 to S.5, cited for the logistic regression models and the window-level ROC) is not in
# the text, which holds its title only, and no PDF was available. The results the supplement is
# cited for are stated, with their covariates, in the main text, so the claims are written from
[... 114 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])"; ls datasets 2>/dev/null | grep -i -E "tappy|nqmit"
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
[... 128 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));p=s['properties']['claims']['items']['properties'];print(json.dumps({k:p[k] for k in p if k not in ('id','statement','source','kind','quote','inferred','expected','statistics','criterion','depends_on','data')},indent=1));print(json.dumps(s['\$defs'],indent=1))"
```

```
{
 "where": {
  "description": "For a claim with data `elsewhere`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
  "type": "string",
  "minLength": 1
 },
 "datasets": {
  "description": "Only when the paper is tested on more than one dataset: the folder names of those this claim rests on.",
  "type": "array",
  "items": {
   "type": "string"
  },
  "minItems": 1
 }
}
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
[... 97 more lines not kept]
```

**Agent**

The paper has no supplement and links no code. The display equations were lost in extraction, including Eq 2 (the weighted combination); I'll name it as open. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/adams-2017.yaml",
 "content": "# Claims for Adams (2017), PLoS ONE 12(11), e0188226, on PhysioNet tappy (Tappy Keystroke Data).\n# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-12-03,\n# protocol pilot-20 (docs/protocol.md, Reader).\n#\n# Text read: the version of record as served by Europe PMC (PMC5708704, open access JATS,\n# flattened to paper/10.1371-journal.pone.0188226.txt), with Introduction, Materials and\n# methods, Results and discussion, Conclusion, Tables 1 to 9 and the figure legends. The paper\n# has no supplement. No PDF was available. The two display equations (Eq 1, the n-tuple\n# sequence, and Eq 2, the weighted combination of probabilities) were lost in extraction; the\n# sentences around Eq 2 say it is a weighted mean of the Hold and Latency probabilities with\n# Wt = 1.2 on Latency, and its exact form is named as open below. Figs 1 to 9 are images; Fig 3\n# (the keyboard area captured) is described in the text only.\n#\n# Code: the paper links no code. Features were extracted by a custom VB.NET application with the\n# Math.NET Numerics library, and the classification used Python and scikit-learn with default\n# parameters (Materials and methods, Data analysis and Data reliability and cross-validation);\n# neither program is published.\n#\n# Data the paper used.\n# - Group A, the Tappy cohort (the dataset). 217 participants who installed the Tappy keylogger on\n#   a Windows PC between July 2016 and March 2017 and typed normally over an extended period.\n#   Per keystroke (Table 1) the timestamp, hold time (key down to key up, ms), latency (key down\n#   to next key down, ms) and flight time (latency minus hold time), with the hand (left, right,\n#   or space, S) and keyboard column of the key; numeric keys and the characters typed are not\n#   recorded. Latency pairs are LL, LR, RL, RR, and LS, RS, SL, SR for the space key. Per\n#   participant (Table 2) PD yes or no, diagnosis year, tremors, sidedness, UPDRS, impact (Mild,\n#   Medium, Severe), medication (levodopa, MAO-B inhibitor, dopamine agonist, other), birth year\n#   and gender. The analysis subset keeps participants with at least 2000 keystrokes, PD only of\n#   Mild impact, and none taking levodopa; 53 participants, 20 PD and 33 controls.\n# - Group B, the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd; Giancardo et al., the\n#   paper's ref 26), 85 subjects, of whom 50 (Mild severity, UPDRS-III below 20, not taking\n#   levodopa, at least 500 keystrokes) were used as an independent test set, 12 PD and 38\n#   controls. Its timings were converted to Tappy's (left or right hand, hold time, latency),\n#   with numeric, navigation and punctuation keys removed (Table 6).\n#\n# Method fixed by the paper (Materials and methods; Tables 1, 4, 5).\n# - 27 features per participant (Table 4). Hold group, 9 features: mean, standard deviation,\n#   skewness and kurtosis of the hold time of left-hand keys and of right-hand keys, and the mean\n#   difference between left and right. Latency group, 18 features: mean, standard deviation,\n#   skewness and kurtosis of the LR, RL, LL and RR latencies, and the mean difference between LR\n#   and RL and between LL and RR. Space-key pairs are treated separately (Table 1) and enter no\n#   feature.\n# - Pre-processing: an n by 27 array, missing values filled by mean imputation, values scaled to\n#   0 to 1, then linear discriminant analysis applied to each group separately (with two classes,\n#   one component per group).\n# - Eight scikit-learn classifiers with default parameters, each fitted to the Hold and to the\n#   Latency group (Table 5): SVC, MLP, logistic regression, random forest, NuSVC, decision tree,\n#   k-nearest neighbours, quadratic discriminant analysis. Per group the predicted probabilities\n#   of the eight are averaged; the two group means are combined as a weighted mean with Wt = 1.2\n#   on Latency; P_PD at or above 0.5 is classified PD. SVC and NuSVC need probability=True to give\n#   probabilities, which the method requires.\n# - Group A evaluation: a random 0.65 to 0.35 train and test split, and 10-fold cross-validation\n#   whose results are averaged. Group B: the classifier trained on all 53 Group A participants.\n#\n# Details the paper leaves open, used by the criteria below.\n# - O1, evaluation scheme for Group A (could change the outcome). Table 7 classifies all 53\n#   participants, while the text names both a 65:35 split and 10-fold CV. Readings: (a) 10-fold\n#   stratified CV over all 53 (scikit-learn's default for classifiers), out-of-fold\n#   probabilities, pre-processing fitted inside each training fold; (b) as (a) with imputation,\n#   scaling and LDA fitted once on all 53 before the folds, the order in which the Pre-processing\n#   section describes them; (c) one random 65:35 split, the model fitted on the 65% and\n#   probabilities computed for all 53; (d) as (c) with metrics on the 35% test set only.\n# - O2, Eq 2 (could change the outcome). Readings: (a) P_PD = (H + 1.2 L) / 2.2, a weighted mean,\n#   where H and L are the mean probabilities of the Hold and Latency groups; (b) P_PD = (H + 1.2 L)\n#   / 2.\n# - O3, scikit-learn defaults. The version is not given; the paper dates from 2017. Readings: (a)\n#   current defaults; (b) version 0.19 defaults (for example logistic regression with liblinear,\n#   random forest with 10 trees).\n# - O4, latencies above 800 ms, which Table 1 calls a pause in typing. Readings: (a) dropped\n#   before the latency features; (b) kept.\n# - O5, the mean differences (Hold left minus right, LR minus RL, LL minus RR). Readings: (a)\n#   signed; (b) absolute.\n# - O6, the keystroke count for inclusion (2000 for Group A, 500 for Group B). Readings: (a) all\n#   recorded keystrokes; (b) keystrokes left after the exclusions (for Group B, after removing\n#   numeric, navigation and punctuation keys, which Table 6 says leaves counts at the lower end).\n# - O7, Group B visits. The early-PD cohort of nqmitcsxpd typed at two visits. Readings: (a) the\n#   first visit; (b) both visits pooled per subject.\n# - O8, Group B key mapping. Fig 3 is not in the text, which fixes five columns per hand without\n#   numeric keys, and E, D and C as left column 3. Reading: the standard touch-typing split (left\n#   Q to T, A to G, Z to B; right Y to P, H to the semicolon, N to the slash), space separate.\n# - O9, Group B scaling and LDA. Readings: (a) imputation, scaling and LDA fitted on Group A and\n#   applied to Group B; (b) scaling fitted on each group separately, LDA fitted on Group A.\n# - Standard choices that cannot change the outcome in principle: skewness and kurtosis as\n#   Math.NET computes them (bias-corrected sample skewness and excess kurtosis); random seeds\n#   (seed 0, with the spread over seeds 0 to 9 shown as a variant); fold order without shuffling.\nschema_version: 2\npaper: doi:10.1371/journal.pone.0188226\nclaims:\n- id: table3-all-participants\n  statement: The complete Tappy cohort had 217 participants, 162 with PD and 55 without; of the PD\n    participants 68 were of Mild, 70 of Medium and 24 of Severe severity.\n  source: Materials and methods, Data analysis, paragraph 1; Table 3, All Participants\n  quote: The complete dataset comprised 217 participants (termed 'Group A')\n  expected:\n  - quantity: participants in the complete dataset\n    value: 217\n    tolerance: 21.7\n  - quantity: participants with PD\n    value: 162\n    tolerance: 16.2\n  - quantity: participants without PD\n    value: 55\n    tolerance: 5.5\n  - quantity: PD participants of Mild severity\n    value: 68\n    tolerance: 6.8\n- id: table3-analysis-subset\n  statement: Keeping participants with at least 2000 keystrokes, PD participants of Mild severity\n    only, and none taking levodopa leaves an analysis subset of 53, 20 with PD and 33 controls (26\n    male, 27 female; of the PD participants 10 with tremors, sidedness left 7, right 8, none 5).\n  source: Materials and methods, Data analysis, paragraph 1 and its list; Table 3, Analysis Subset\n  quote: This produced an analysis subset of 53 participants (including both PD and non-PD)\n  expected:\n  - quantity: participants in the analysis subset\n    value: 53\n    tolerance: 5.3\n  - quantity: PD participants in the subset\n    value: 20\n    tolerance: 2\n  - quantity: controls in the subset\n    value: 33\n    tolerance: 3.3\n  - quantity: male participants in the subset\n    value: 26\n    tolerance: 2.6\n  - quantity: PD participants with tremors in the subset\n    value: 10\n    tolerance: 1\n  criterion: The three filters of Data analysis are applied, with the keystroke count read as in\n    O6 (a) and (b). The eligibility age of 50 to 80 on the website is not among the analysis\n    filters and is not applied. Reproduced when, under one reading, the counts are all within\n    tolerance.\n- id: table7-fig6-group-a\n  statement: On the Group A analysis subset the ensemble classified all 20 PD and all 33 control\n    participants correctly, with sensitivity, specificity and accuracy of 100% and an AUC of 1.00.\n  source: Results and discussion, Group A Participants, paragraph 1; Table 7; Fig 6\n  quote: The machine learning ensemble was run on the Group A datasets (using 65% of the data for\n    training and 35% for testing) and achieved a classification accuracy of 100% compared to the\n    participants' true disease status ... and an area under the curve (AUC) of 100%\n  depends_on:\n  - table3-analysis-subset\n  expected:\n  - quantity: sensitivity\n    value: 100\n    tolerance: 10\n    unit: percent\n  - quantity: specificity\n    value: 100\n    tolerance: 10\n    unit: percent\n  - quantity: accuracy\n    value: 100\n    tolerance: 10\n    unit: percent\n  - quantity: AUC\n    value: 1.0\n    tolerance: 0.1\n  criterion: The features, pre-processing, eight classifiers and combination as fixed in the\n    opening comment, from Materials and methods and Tables 4 and 5. Sensitivity, specificity and\n    accuracy as Table 7 defines them, with P_PD at or above 0.5 as PD; AUC of P_PD against true\n    status. The paper leaves open the evaluation scheme (O1 a to d), Eq 2 (O2 a, b), the\n    scikit-learn defaults (O3 a, b), pauses (O4 a, b) and the mean differences (O5 a, b); every\n    combination is run. Reproduced when, under one combination, all four values are within\n    tolerance.\n- id: fig7-group-a-probabilities\n  statement: The ensemble's PD probabilities differ significantly between Group A participants\n    predicted as PD and those predicted as non-PD (Welch's F(1, 12.224) = 86.71, p < 0.001).\n  source: Results and discussion, Group A Participants, paragraph 2; Fig 7\n  quote: There was a significant difference between them at the p < 0.01 level [Welch's F(1,\n    12.224) = 86.71, p < 0.001]\n  statistics:\n  - test: one-way ANOVA, Welch\n    statistic: Welch's F(1, 12.224) = 86.71\n    p: 0.001\n    p_relation: \"<\"\n    n: 53 participants, 20 predicted PD and 33 predicted non-PD\n  depends_on:\n  - table7-fig6-group-a\n  expected:\n  - quantity: Welch F\n    value: 86.71\n    tolerance: 8.67\n  criterion: A Welch one-way ANOVA of P_PD from table7-fig6-group-a, under each of its readings.\n    The text groups participants by predicted class and the Fig 7 legend by PD and non-PD; both\n    groupings are run (they coincide when every participant is classified correctly). Reproduced\n    when, under one reading, p < 0.01 and F is within tolerance; partially reproduced when p <\n    0.01 but F is outside it.\n- id: latency-better-than-hold\n  statement: On Group A the Latency feature group classifies participants with a higher accuracy\n    than the Hold group.\n  source: Materials and methods, Classification, paragraph 3\n  quote: The predicted classifications for the Latency feature group had a higher overall accuracy\n    than that for the Hold group\n  depends_on:\n  - table7-fig6-group-a\n  criterion: The accuracy of the Hold group's mean probability (at or above 0.5 as PD) against\n    that of the Latency group's, each the mean of the eight classifiers, under the readings of\n    table7-fig6-group-a (O1, O3, O4, O5; O2 does not enter). Reproduced when the Latency accuracy\n    is higher under the reading that reproduces table7-fig6-group-a, or under every reading when\n    none does. The paper reports no test.\n- id: ensemble-better-than-single-models\n  statement: Single classifiers differed in their accuracy, and accuracy increased as they were\n    combined into the meta-classifier, so that the ensemble of all eight models was optimal.\n  source: Materials and methods, Classification, paragraph 1; Data reliability and\n    cross-validation, paragraph 3\n  quote: even though there was a significant difference between models in their classification\n    accuracy of individual participants, the accuracy increased as the models were combined with\n    others into a meta-classifier ... optimum results were achieved by including all 8 ML models\n    in both the 'Hold' and 'Latency' meta-classifiers\n  depends_on:\n  - table7-fig6-group-a\n  criterion: Each of the eight classifiers alone, applied to both groups and combined by Eq 2, is\n    compared with the eight-model ensemble, under the readings of table7-fig6-group-a. Reproduced\n    when the ensemble's accuracy is at least that of every single model and above their mean.\n    The paper names no test for the \"significant difference\" between models; it is not tested.\n- id: lda-improves-accuracy\n  statement: Including LDA as a pre-processing step significantly improved classification\n    accuracy.\n  source: Materials and methods, Data reliability and cross-validation, paragraph 3\n  quote: There was a significant improvement in accuracy by including LDA as a pre-processing step\n  depends_on:\n  - table7-fig6-group-a\n  criterion: The pipeline of table7-fig6-group-a is run with and without the LDA step (without it,\n    the 9 and 18 scaled features of each group go to the classifiers), under its readings.\n    Reproduced when the accuracy with LDA is higher than without under the reading that\n    reproduces table7-fig6-group-a, or under every reading when none does. The paper names no\n    test for \"significant\"; the difference in accuracy is reported.\n- id: weight-1-2-optimal\n  statement: A weight of 1.2 on the Latency group gave the optimum result among the weights tried.\n  source: Materials and methods, Data reliability and cross-validation, paragraph 3\n  quote: The outcome of the testing was that optimum results were achieved by including all 8 ML\n    models ... and using a weighting value of 1.2 for 'Latency'\n  depends_on:\n  - table7-fig6-group-a\n  criterion: The paper does not give the weights it tried. Readings are (a) Wt from 0.5 to 2.0 in\n    steps of 0.1 and (b) Wt from 1.0 to 2.0 in steps of 0.1, each under the readings of\n    table7-fig6-group-a. Reproduced when no weight gives a higher accuracy than Wt = 1.2 (ties\n    allowed) under the reading that reproduces table7-fig6-group-a; the AUC at each weight is\n    reported.\n- id: individual-features-unreliable\n  statement: Individual keystroke features were not a reliable indicator of PD, so the\n    classification used combinations of many features.\n  source: Materials and methods, Strategy, paragraph 2\n  quote: Preliminary analysis had identified that individual features were not a reliable\n    indicator\n  depends_on:\n  - table7-fig6-group-a\n  criterion: The paper gives neither the preliminary analysis nor a measure of reliability.\n    Readings are (a) each of the 27 scaled features alone through the eight-model mean-probability\n    classifier, (b) each feature alone through default logistic regression, both with the\n    evaluation scheme that reproduces table7-fig6-group-a (or O1 a when none does). Reproduced\n    when, under both readings, no single feature reaches the accuracy of the full ensemble;\n    the best single-feature accuracy is reported.\n- id: group-b-subset\n  statement: Of the 85 subjects of the neuroQWERTY MIT-CSXPD dataset, 50 had Mild severity, did not\n    take levodopa and had at least 500 keystrokes, 12 with PD and 38 controls.\n  source: Materials and methods, Results validation using an independent dataset, paragraph 1;\n    Table 6; Table 8\n  quote: A subset of this Group B data, comprising 50 participants (those with just Mild severity,\n    not taking Levodopa, and with at least 500 keystrokes) was used to validate the accuracy of\n    the ML predictions\n  data: elsewhere\n  where: PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD)\n  expected:\n  - quantity: Group B participants\n    value: 50\n    tolerance: 5\n  - quantity: Group B PD participants\n    value: 12\n    tolerance: 1.2\n  - quantity: Group B controls\n    value: 38\n    tolerance: 3.8\n  criterion: Mild severity is UPDRS-III below 20 (Table 6). Not taking levodopa read from the\n    dataset's medication records. The keystroke count read as in O6 (a) and (b). Reproduced when,\n    under one reading, all three counts are within tolerance.\n- id: table8-fig8-group-b\n  statement: Trained on all of Group A and applied to the 50 Group B subjects, the ensemble\n    classified 11 of 12 PD and 36 of 38 controls correctly, with sensitivity 92%, specificity 95%,\n    accuracy 94% and an AUC of 0.97.\n  source: Results and discussion, Group B Participants, paragraph 1; Table 8; Fig 8\n  quote: The predicted classifications for the independent dataset, Group B, were also calculated,\n    in this case using the entire Group A data as the training set. This achieved an accuracy of\n    94% compared to the participants' true disease status ... and an AUC of 97%\n  data: with_inputs\n  depends_on:\n  - table3-analysis-subset\n  - group-b-subset\n  expected:\n  - quantity: sensitivity\n    value: 92\n    tolerance: 9.2\n    unit: percent\n  - quantity: specificity\n    value: 95\n    tolerance: 9.5\n    unit: percent\n  - quantity: accuracy\n    value: 94\n    tolerance: 9.4\n    unit: percent\n  - quantity: AUC\n    value: 0.97\n    tolerance: 0.097\n  criterion: The pipeline of table7-fig6-group-a fitted on all 53 Group A participants and applied\n    to the Group B subset of group-b-subset, with Group B keystrokes converted as in O8 and\n    features computed as for Group A. Open details O2, O3, O4, O5, O7 and O9 are run in every\n    combination. Reproduced when, under one combination, all four values are within tolerance.\n- id: fig9-group-b-probabilities\n  statement: The ensemble's PD probabilities differ significantly between the Group B subjects with\n    and without PD (Welch's F(1, 18.465) = 57.80, p < 0.001).\n  source: Results and discussion, Group B Participants, paragraph 2; Fig 9\n  quote: A one-way ANOVA showed a significant difference between the classification probabilities\n    at the p < 0.01 level [Welch's F(1, 18.465) = 57.80, p < 0.001]\n  statistics:\n  - test: one-way ANOVA, Welch\n    statistic: Welch's F(1, 18.465) = 57.80\n    p: 0.001\n    p_relation: \"<\"\n    n: 50 Group B subjects\n  data: with_inputs\n  depends_on:\n  - table8-fig8-group-b\n  expected:\n  - quantity: Welch F\n    value: 57.8\n    tolerance: 5.78\n  criterion: A Welch one-way ANOVA of P_PD from table8-fig8-group-b, under each of its readings.\n    Which groups are compared is not said for Group B, where predicted and true classes differ;\n    readings are (a) true status, as the Fig 9 legend labels PD and non-PD, and (b) predicted\n    class, as for Group A. Reproduced when, under one reading, p < 0.01 and F is within\n    tolerance; partially reproduced when p < 0.01 but F is outside it.\n- id: table9-better-than-clinicians\n  statement: In both groups the classifier's sensitivity (92 to 100%) and specificity (95 to 100%)\n    exceed those of non-specialist clinicians (74% and 79%), and its specificity exceeds that of\n    specialists (65%), the clinician values taken from Schrag et al.\n  source: Results and discussion, Comparison of detection accuracy with existing diagnostic\n    techniques, paragraph 1; Table 9\n  quote: the ML results not only significantly outperformed non-specialist clinicians, but had a\n    much lower false positive rate compared to PD specialists\n  data: with_inputs\n  depends_on:\n  - table7-fig6-group-a\n  - table8-fig8-group-b\n  criterion: The clinician values are those printed in Table 9 (from the paper's ref 45). Using\n    the sensitivity and specificity of the readings that reproduce table7-fig6-group-a and\n    table8-fig8-group-b, reproduced when, in both groups, sensitivity exceeds 74%, specificity\n    exceeds 79% and specificity exceeds 65%; partially reproduced when this holds in one group.\n    The paper names no test for \"significantly\"; none is run.\n- id: under-400-words-sufficient\n  statement: Less than 400 words of typing is enough for reliable detection.\n  source: Conclusion, paragraph 3\n  quote: Less than 400 words of typing is needed for reliable detection\n  depends_on:\n  - table7-fig6-group-a\n  criterion: The paper reports no analysis behind this sentence and gives no conversion of words to\n    keystrokes. The amounts it does use are its inclusion thresholds; readings are (a) 2000\n    keystrokes, the Group A threshold (about 5 keystrokes a word), and (b) 500 keystrokes, the\n    Group B threshold. The pipeline of table7-fig6-group-a is run on the 53 participants with\n    each participant's features computed from their first N keystrokes only (N from the reading),\n    under the reading of O1 to O5 that reproduces table7-fig6-group-a (or O1 a, O2 a, O3 a, O4 a,\n    O5 a when none does). Reproduced when, under one reading of N, sensitivity, specificity and\n    accuracy are within the tolerances of table7-fig6-group-a; the values are reported for both.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/adams-2017.yaml paper/10.1371-journal.pone.0188226.txt; grep -n -E "—|rather" claims/adams-2017.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/adams-2017.yaml`. The quote checker reports 14 claims, 14 quotes, 2 statistical values and 0 problems.

**Text read:** the version of record from Europe PMC (PMC5708704, open-access JATS), with main text, Methods, Tables 1 to 9 and the figure legends. The paper has no supplement and links no code: the feature extractor (VB.NET with Math.NET) and the scikit-learn pipeline were never published. No PDF was available.

**Claims:** 14, all with quotes. Two have statistics, the Welch ANOVAs for Group A (F(1, 12.224) = 86.71) and Group B (F(1, 18.465) = 57.80), both p < 0.001. Twelve have criteria; the two Table 3 cohort-count claims are judged on their expected values alone.
- **Group A, the Tappy dataset:**
  - The full cohort: 217 participants, 162 PD and 55 without.
  - The analysis subset: 53 participants, 20 PD and 33 controls.
  - The classification result: 100% sensitivity, specificity and accuracy, AUC 1.00.
  - The Welch ANOVA on the predicted probabilities.
  - Latency features more accurate than Hold features.
  - The ensemble better than single models.
  - LDA improving accuracy.
  - Wt = 1.2 being the best weight.
  - Single features not being reliable.
  - "Less than 400 words" being enough.
- **Group B, neuroQWERTY on PhysioNet nqmitcsxpd:**
  - The subset of 50 (12 PD, 38 controls) is marked `data: elsewhere`.
  - The classification result (92%, 95%, 94%, AUC 0.97) and its Welch ANOVA are marked `with_inputs`.
  - The comparison with clinicians in Table 9 is also `with_inputs`.

**Details left open, with the readings named for each:**
- **O1, how Group A was evaluated.** Table 7 classifies all 53, but the text names both a 65:35 split and 10-fold cross-validation. Readings:
  - 10-fold CV with pre-processing fitted inside each fold;
  - 10-fold CV with pre-processing fitted once on all 53;
  - a 65:35 split with predictions for all 53;
  - a 65:35 split scored on the test 35% only.
- **O2, Eq 2, which was lost in extraction.** Readings: (H + 1.2L)/2.2 or (H + 1.2L)/2.
- **O3, scikit-learn defaults.** Readings: current defaults or those of version 0.19.
- **O4, latencies over 800 ms.** Readings: dropped or kept.
- **O5, the left/right difference features.** Readings: signed or absolute.
- **O6, the keystroke count used for the 2000 and 500 thresholds.** Readings: all recorded keystrokes or those left after exclusions.
- **O7, Group B's two visits.** Readings: first visit only or both pooled.
- **O8, Group B key-to-hand mapping.** Fig 3 is not in the text; the reading named is the standard touch-typing split.
- **O9, Group B scaling and LDA.** Readings: fitted on Group A, or scaling fitted per group.
- **Per-claim gaps:**
  - The Group B Welch ANOVA could group subjects by true or by predicted status.
  - The grid of weights tried is not given; two grids are named.
  - "Individual features unreliable" has no stated measure; two single-feature readings are named.
  - "400 words" has no supporting analysis; it is read as 2000 or 500 keystrokes, the two inclusion thresholds.
  - The paper claims "significant" differences between models, for LDA and against clinicians without naming a test; none is tested.

**Missing from the paper:** no supplement, no code, and the two display equations were lost from the text. Nothing a claim needed is missing beyond these, and each gap is named as open.

## End of run

11 turns, 3 minutes, $1.01 at API prices, result: success.
