# giancardo-2016 · claims · run 46481867221

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/ tools/; cat claims/fouke-2025.yaml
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

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; wc -l paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-srep34468.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers/datasets/ | grep -i gianc; cat papers/datasets/giancardo-2016.yaml 2>/dev/null; grep -ril nqmitcsxpd --include=*.yaml --include=*.json --include=*.md . 2>/dev/null | grep -v transcripts | head; grep -l "supplement.*not" claims/*.yaml | head
```

```
giancardo-2016.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/srep34468
title: Computer keyboard interaction as an indicator of early Parkinson’s disease
datasets:
- archive: physionet
  id: nqmitcsxpd
  relation: primary
./targets/physionet.json
./papers/match/physionet-nqmitcsxpd.yaml
./papers/manifest.yaml
./papers/datasets/giancardo-2016.yaml
claims/allen-2026.yaml
claims/alonso-2020.yaml
claims/asari-2009.yaml
claims/ashworth-2025.yaml
claims/boran-2019.yaml
claims/buccino-2020.yaml
claims/burman-2023.yaml
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/physionet-nqmitcsxpd.yaml; python -c "
import json;d=json.load(open('targets/physionet.json'))
items=d if isinstance(d,list) else d.get('targets',d)
import sys
for t in (items if isinstance(items,list) else items.values()):
  if 'nqmitcsxpd' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
"; grep -n -i "supplement" claims/alonso-2020.yaml claims/asari-2009.yaml | head
```

```
# Whether each paper PhysioNet:nqmitcsxpd names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: physionet
  id: nqmitcsxpd
date: '2026-11-30'
papers:
- doi: 10.1038/srep34468
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: The dataset holds keystroke logs from 85 subjects with and without PD, matching the paper's two cohorts (31 early PD and controls, 54 de novo PD and controls) whose typing hold times its findings rest on. The paper says it releases the datasets it used.
  evidence:
  - source: archive metadata
    quote: The neuroQWERTY MIT-CSXPD database contains keystroke logs collected from 85 subjects with and without parkinsons disease (PD).
[... 104 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B2 -A8 "ci:" claims/*.yaml | head -60; grep -n "range\|low:\|high:" claims/*.yaml | head -20; sed -n 1,80p tools/claims_check.py
```

```
claims/allen-2026.yaml-170-    test: Dunnett's T3
claims/allen-2026.yaml-171-    p: 0.015
claims/allen-2026.yaml:172:    ci:
claims/allen-2026.yaml-173-      level: 0.95
claims/allen-2026.yaml-174-      low: -0.129
claims/allen-2026.yaml-175-      high: -0.036
claims/allen-2026.yaml-176-  - about: control against acute-OA
claims/allen-2026.yaml-177-    test: Dunnett's T3
claims/allen-2026.yaml-178-    p: 0.391
claims/allen-2026.yaml-179-  - about: acute-OA against chronic-OA
claims/allen-2026.yaml-180-    test: Dunnett's T3
--
claims/allen-2026.yaml-214-    test: Dunnett's T3
claims/allen-2026.yaml-215-    p: 0.013
claims/allen-2026.yaml:216:    ci:
claims/allen-2026.yaml-217-      level: 0.95
claims/allen-2026.yaml-218-      low: -812.540
claims/allen-2026.yaml-219-      high: -240.322
claims/allen-2026.yaml-220-      unit: uatm
claims/allen-2026.yaml-221-  - about: control against chronic-OA
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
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
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[6000:11000])"
```

```
required": [
        "where"
       ]
      }
     }
    ]
   }
  },
  "checks": {
   "description": "Checks of the claims file against the paper by a second reader (docs/protocol.md, Reader, step 5), oldest first. The file is ready for an attempt when the last says so.",
   "type": "array",
   "items": {
    "type": "object",
    "additionalProperties": false,
    "required": [
     "date",
     "kind",
     "ready"
    ],
    "properties": {
[... 133 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/giancardo-2016.yaml",
 "content": "# Claims for Giancardo, Sanchez-Ferro, Arroyo-Gallego et al. (2016), Sci. Rep. 6, 34468, on\n# PhysioNet nqmitcsxpd (neuroQWERTY MIT-CSXPD).\n# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-11-30,\n# protocol pilot-20 (docs/protocol.md, Reader).\n#\n# Text read: the version of record as served by Europe PMC (PMC5050498, open access JATS,\n# flattened to paper/10.1038-srep34468.txt), with main text, Results, Discussion, Experimental\n# Procedures, Methods, figure legends and Tables 1 to 4. The Supplementary Information\n# (Figs S.1 to S.5, cited for the logistic regression models and the window-level ROC) is not in\n# the text, which holds its title only, and no PDF was available. The results the supplement is\n# cited for are stated, with their covariates, in the main text, so the claims are written from\n# it; the details the supplement would hold (the fitted logistic models) are named as open. The\n# display equations of the Methods (the window, the feature vector, the regression model) were\n# lost in extraction; their symbols are missing from the sentences around them, and what the\n# surrounding text fixes is used.\n#\n# Code: the paper links no analysis code. It names https://www.neuroqwerty.com for the Windows\n# and Macintosh versions of the key-logging software only. The archive lists Python and\n# notebook files among the dataset's contents; they were not read (readers do not open the\n# dataset's files).\n#\n# Data the paper used. 85 subjects in two cohorts recruited in Madrid.\n# - Early-PD dataset, 31 subjects, 18 early PD (Hoehn-Yahr I and II, diagnosed under 5 years,\n#   one at 6 years) and 13 healthy spouses as controls. Two clinic visits 7 to 30 days apart,\n#   levodopa withheld 18 hours before each. UPDRS-III by two blinded specialists. The clinical\n#   and motor test scores are averaged over the two visits.\n# - De-novo dataset, 54 subjects, 24 newly diagnosed drug-naive PD and 30 controls. One visit,\n#   UPDRS-III by one specialist.\n# Each visit had a UPDRS-III evaluation, single key tapping (presses in 60 s per hand, averaged\n# over hands), alternating finger tapping (two buttons about 25 cm apart, averaged over hands;\n# missing for 5 PD and 4 controls of the Early-PD dataset) and a typing test (a folk tale\n# transcribed in a word processor, about 14 minutes) during which the press and release time of\n# each key was logged. Per-subject demographics are sex, age, years of education and disease\n# duration. Typing speed is the average number of keys pressed per minute.\n#\n# Method fixed by the Methods (Signal Representation, Ensemble regression) and Fig. 1 legend.\n# Hold time (HT) is release minus press of a key; only alphanumeric keys, symbols and the space\n# bar are kept. The HT series is cut into non-overlapping 90 s windows; windows with fewer than\n# 30 (N_w/3) key presses are dropped. Per window, 7 features: the fraction of outlier HTs (more\n# than 1.5 IQR below Q1 or above Q3), the quartile skewness (Q2 - Q1)/(Q3 - Q1), the 4 bins of\n# an equally spaced normalized HT histogram from 0 to 0.5 s, and v_de, the overlap d1 - p2\n# between the release of one key and the press of the next, set to 0 when negative. Each window\n# is scored by an ensemble of 200 linear epsilon-SVR models (LibSVM), each trained on a bootstrap\n# sample of the training windows with normalized UPDRS-III as the target, C = 0.094 and\n# epsilon = 0.052 fixed; a window's nQi is the median of the 200 outputs; a subject's nQi is the\n# mean of its window scores. Cross-validation is by cohort (Fig. 4): the Early-PD scores come\n# from models trained on the De-novo dataset and the De-novo scores from models trained on the\n# Early-PD dataset; the combined dataset pools these scores without retraining.\n#\n# Outside data. C and epsilon were chosen by grid search on a separate set of 7 PD and 18\n# controls (data of reference 23 and excluded typing data). That set is not part of this\n# dataset and is not needed, as the values are given.\n#\n# Details the paper leaves open, named in the criteria that use them.\n# O1 v_de per window. Its equation is lost; readings (a) mean, (b) median of the clipped\n#    d1 - p2 over consecutive key pairs in the window.\n# O2 histogram normalization. Readings (a) bin counts over all HTs in the window, (b) over the\n#    HTs within 0 to 0.5 s.\n# O3 feature scaling before the SVR. None is stated. Readings (a) raw features, (b) features\n#    standardized with the training cohort's mean and standard deviation.\n# O4 \"normalized UPDRS scores\". Readings (a) UPDRS-III divided by its maximum possible score,\n#    (b) min-max scaled over the training subjects, (c) z-scored over the training subjects.\n#    For the Early-PD cohort the target is the UPDRS-III averaged over the two raters and two\n#    visits (Tests Performed, paragraph 5, averages clinical scores over visits).\n# O5 Early-PD subjects typed at two visits. Readings for a subject's nQi (a) mean over the\n#    windows of both sessions pooled, (b) mean of the two session means. Training on the\n#    Early-PD cohort uses the windows of both sessions.\n# O6 whether the 30-press minimum counts presses before or after the key filter, and where the\n#    first window starts (first kept key press as a standard choice).\n# O7 the bootstrap sample is of training windows (the Methods' \"l training vector and target\n#    values\"), with l equal to the number of training windows as a standard choice. Random\n#    seeds are a standard choice; the notebook runs several seeds and reports the spread.\n# O8 the logistic regression p-value. Readings (a) Wald test of the metric's coefficient,\n#    (b) likelihood-ratio test of adding the metric. Covariates as each claim states.\n# O9 the AUC confidence interval. Readings (a) DeLong, (b) stratified bootstrap percentile.\n# Tolerances. Group means use 10% of the value: the standard deviations Table 1 and Table 3\n# print are spreads over subjects, too wide to judge a mean by. AUCs use the half-width of the\n# paper's 95% CI where one is given.\nschema_version: 2\npaper: doi:10.1038/srep34468\nclaims:\n- id: fig2a-nqi-pd-vs-controls\n  statement: Subject nQi scores differ between the 42 PD subjects and the 43 controls, with PD\n    higher, significantly after adjusting for sex, age, years of education and typing speed in a\n    logistic regression (p = 0.001).\n  source: Results, paragraph 1; Figure 2a and legend\n  quote: After accounting for sex, age, years of education and typing speed (a common metric for\n    typing skills) with a logistic regression model, the difference between the two groups\n    measured with nQi are statistically significant (p-value = 0.001\n  statistics:\n  - test: logistic regression with sex, age, years of education and typing speed as covariates\n    p: 0.001\n    n: 42 PD and 43 controls\n  criterion: Subject nQi as in the opening comment, under each combination of readings O1 to O5.\n    A logistic regression of group (PD against control) on nQi, sex, age, years of education and\n    typing speed (keys per minute, Table 3 legend), with the p-value of nQi read as O8 allows.\n    Reproduced when, under a combination of readings, the nQi p-value is below 0.05 and the PD\n    median nQi exceeds the control median; the p-values are reported against the printed 0.001.\n- id: table1-nqi-means\n  statement: The mean nQi is 0.130 (SD 0.085) in PD and 0.060 (SD 0.057) in controls, a\n    difference significant by a two-sided Mann-Whitney U test (p < 0.001).\n  source: Table 1, row Avg. nQi\n  inferred: The means and the unadjusted test are only in Table 1; no sentence states them.\n  statistics:\n  - test: two-sided Mann-Whitney U test\n    p: 0.001\n    p_relation: \"<\"\n    n: 42 PD and 43 controls\n  expected:\n  - quantity: mean subject nQi, PD\n    value: 0.130\n    tolerance: 0.013\n  - quantity: mean subject nQi, controls\n    value: 0.060\n    tolerance: 0.006\n  criterion: Subject nQi under each combination of readings O1 to O5. Reproduced when, under one\n    combination, both means are within tolerance and the Mann-Whitney test gives p < 0.001.\n    Partially reproduced when the test holds but no combination puts both means in tolerance.\n    The values depend on the unknown target scale (O4); the readings are all shown.\n- id: table1-nqi-covariates-not-significant\n  statement: In the adjusted logistic model for nQi none of the covariates (sex, age, years of\n    education, typing speed) is significant.\n  source: Table 1, footnote a\n  quote: In the adjusted model for nQi, none of the co-variates reached statistical significance\n  criterion: A claim of absence, judged on the model of fig2a-nqi-pd-vs-controls at alpha 0.05\n    (the paper's threshold is not printed; 0.05 is the level its asterisks use). Reproduced when\n    no covariate has p < 0.05, not reproduced when any does; every covariate's coefficient and\n    p-value are reported. The model is in supplementary Fig. S.3, which is not in the text read.\n  depends_on:\n  - fig2a-nqi-pd-vs-controls\n- id: fig2b-denovo-vs-controls\n  statement: De-novo PD subjects differ significantly from controls in nQi, adjusting for sex,\n    age, years of education and typing speed (p = 0.022).\n  source: Results, paragraph 1; Figure 2b and legend\n  quote: These two subgroups show a statistically significant difference from the control group\n    (de-novo/controls p = 0.022, early PD/controls p = 0.003)\n  statistics:\n  - test: logistic regression with sex, age, years of education and typing skills as covariates\n    p: 0.022\n    n: 24 de-novo PD and the controls\n  criterion: As fig2a-nqi-pd-vs-controls, with the 24 de-novo PD subjects as the PD group. The\n    control group is open; Figure 2b shows a single \"controls group\". Readings (a) all 43\n    controls, (b) the 30 controls of the De-novo dataset. Reproduced when, under one reading\n    (with readings O1 to O5 and O8), nQi has p < 0.05 with de-novo PD higher.\n- id: fig2b-early-pd-vs-controls\n  statement: Early PD subjects (medicated, tested 18 hours after their last dose) differ\n    significantly from controls in nQi, adjusting for sex, age, years of education and typing\n    speed (p = 0.003).\n  source: Results, paragraph 1; Figure 2b and legend\n  quote: Both PD sub-groups are significantly different from the controls group (de-novo/controls\n    p = 0.022, early PD/controls p = 0.003)\n  statistics:\n  - test: logistic regression with sex, age, years of education and typing skills as covariates\n    p: 0.003\n    n: 18 early PD and the controls\n  criterion: As fig2b-denovo-vs-controls, with the 18 early PD subjects as the PD group, and the\n    control readings (a) all 43 controls, (b) the 13 controls of the Early-PD dataset.\n- id: fig3-nqi-auc\n  statement: nQi separates PD from controls on the combined dataset with an AUC of 0.81 (95% CI\n    0.72 to 0.88), the best of the three motor measures.\n  source: Results, paragraph 2; Figure 3\n  quote: nQi showed the best classification performance with an Area under the Receiving\n    Operating Characteristic Curve (AUC) of 0.81 (0.72–0.88 95% CI, p-value = 0.001)\n  statistics:\n  - test: logistic regression with sex, age and years of education (and typing speed) as\n      covariates\n    p: 0.001\n    ci:\n      level: 0.95\n      low: 0.72\n      high: 0.88\n    n: 42 PD and 43 controls\n  expected:\n    quantity: AUC of subject nQi, PD against controls, combined dataset\n    value: 0.81\n    tolerance: 0.08\n  criterion: The ROC of subject nQi with PD as the positive class and higher nQi as more likely\n    PD (Results, paragraph 2, reads the AUC as the probability a PD subject ranks higher).\n    Tolerance is the half-width of the paper's CI. Reproduced when, under one combination of\n    readings O1 to O5, the AUC is within tolerance; the CI is computed under each reading of O9.\n- id: table4-early-pd-auc\n  statement: Trained on the De-novo dataset and tested on the Early-PD dataset, nQi separates\n    early PD from controls with an AUC of 0.92.\n  source: Results, paragraph 4; Table 4\n  quote: We obtained the following AUC... 0.92 for the Early-PD dataset, 0.77 for the De-novo\n    dataset and 0.81 for the combined dataset\n  expected:\n    quantity: AUC of subject nQi, Early-PD dataset (18 PD, 13 controls)\n    value: 0.92\n    tolerance: 0.092\n  criterion: Models trained on the De-novo windows, scores on the Early-PD subjects, ROC as in\n    fig3-nqi-auc. Reproduced when, under one combination of readings O1 to O5, the AUC is\n    within tolerance (capped at 1).\n- id: table4-denovo-auc\n  statement: Trained on the Early-PD dataset and tested on the De-novo dataset, nQi separates\n    de-novo PD from controls with an AUC of 0.77.\n  source: Results, paragraph 4; Table 4\n  quote: We obtained the following AUC... 0.77 for the De-novo dataset\n  expected:\n    quantity: AUC of subject nQi, De-novo dataset (24 PD, 30 controls)\n    value: 0.77\n    tolerance: 0.077\n  criterion: Models trained on the Early-PD windows, scores on the De-novo subjects, ROC as in\n    fig3-nqi-auc. Reproduced when, under one combination of readings O1 to O5, the AUC is\n    within tolerance.\n- id: window-level-auc\n  statement: Taking each 90 s window independently, nQi separates PD from controls on the\n    combined dataset with an AUC of 0.79 (95% CI 0.76 to 0.82).\n  source: Results, paragraph 5 (after Fig. 4); supplementary Fig. S.5\n  quote: In this case we obtained an AUC = 0.79 (0.76–0.82 95% CI) for the nQi on the combined\n    dataset\n  statistics:\n  - ci:\n      level: 0.95\n      low: 0.76\n      high: 0.82\n  expected:\n    quantity: AUC of window nQi, PD against controls, combined dataset\n    value: 0.79\n    tolerance: 0.03\n  criterion: The ROC over all kept windows of all subjects, each window labelled with its\n    subject's group, scores from the cross-cohort models. Tolerance is the half-width of the\n    paper's CI. Reproduced when, under one combination of readings O1 to O4 and O6, the AUC is\n    within tolerance. Supplementary Fig. S.5 is not in the text read.\n- id: fig3-aft-auc\n  statement: Alternating finger tapping separates PD from controls with an AUC of 0.75 (95% CI\n    0.64 to 0.83), and contributes significantly in a logistic regression adjusting for sex,\n    age and years of education (p < 0.001).\n  source: Results, paragraph 2; Figure 3; Table 1\n  quote: alternating finger tapping had a lower performance with an AUC = 0.75 (0.64–0.83 95%\n    CI, p-value < 0.001)\n  statistics:\n  - test: logistic regression with sex, age and years of education as covariates\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.64\n      high: 0.83\n  expected:\n    quantity: AUC of alternating finger tapping, PD against controls\n    value: 0.75\n    tolerance: 0.095\n  criterion: Subject score is the mean over hands, averaged over the two Early-PD visits (Tests\n    Performed). The ROC has PD as positive and fewer presses as more likely PD. The 9 Early-PD\n    subjects without the test (Tests Performed, paragraph 2) are left out, so n is 37 PD and 39\n    controls; the paper does not say how Figure 3 treats them. Tolerance is the half-width of the\n    paper's CI. Reproduced when the AUC is within tolerance and the logistic regression p-value\n    (O8) is below 0.05.\n- id: fig3-skt-auc\n  statement: Single key tapping separates PD from controls with an AUC of 0.61 (95% CI 0.51 to\n    0.71); its adjusted p-value is printed as 0.35 in the Results and 0.035 in Table 1.\n  source: Results, paragraph 2; Figure 3; Table 1, row Avg. Single Key Tapping\n  quote: single key tapping with AUC = 0.61 (0.51–0.71 95% CI, p-value = 0.35)\n  statistics:\n  - about: adjusted p as printed in the Results\n    test: logistic regression with sex, age and years of education as covariates\n    p: 0.35\n    ci:\n      level: 0.95\n      low: 0.51\n      high: 0.71\n  - about: adjusted p as printed in Table 1\n    test: logistic regression with sex, age and years of education as covariates\n    p: 0.035\n  expected:\n    quantity: AUC of single key tapping, PD against controls\n    value: 0.61\n    tolerance: 0.10\n  criterion: Subject score is the mean over hands, averaged over the two Early-PD visits. ROC\n    with PD as positive and fewer presses as more likely PD, 42 PD and 43 controls. Tolerance is\n    the half-width of the paper's CI. Reproduced when the AUC is within tolerance. The two\n    printed adjusted p-values disagree (0.35 and 0.035); the computed p (O8) is reported and\n    the one it matches, if either, is named, as a deviation.\n- id: fig3-nqi-vs-aft-delong\n  statement: The nQi ROC curve has a higher AUC than that of alternating finger tapping (DeLong's\n    test for correlated ROC curves, p < 0.001).\n  source: Figure 3 legend\n  quote: The nQi score shows the best performance in comparison with alternating finger tapping\n    (p < 0.001) and single key tapping (p < 0.001)\n  statistics:\n  - test: DeLong's test for correlated ROC curves\n    p: 0.001\n    p_relation: \"<\"\n  depends_on:\n  - fig3-nqi-auc\n  - fig3-aft-auc\n  criterion: DeLong's test of the two correlated AUCs, on the subjects with both scores (the\n    paired test needs them). Reproduced when, under one combination of readings O1 to O5,\n    p < 0.001 with nQi higher; partially reproduced when p < 0.05 with nQi higher.\n- id: fig3-nqi-vs-skt-delong\n  statement: The nQi ROC curve has a higher AUC than that of single key tapping (DeLong's test,\n    p < 0.001).\n  source: Figure 3 legend\n  quote: The nQi score shows the best performance in comparison with alternating finger tapping\n    (p < 0.001) and single key tapping (p < 0.001)\n  statistics:\n  - test: DeLong's test for correlated ROC curves\n    p: 0.001\n    p_relation: \"<\"\n    n: 42 PD and 43 controls\n  depends_on:\n  - fig3-nqi-auc\n  - fig3-skt-auc\n  criterion: As fig3-nqi-vs-aft-delong, on all 85 subjects.\n- id: fig3-aft-vs-skt-delong\n  statement: Alternating finger tapping has a higher AUC than single key tapping (DeLong's test,\n    p = 0.008).\n  source: Figure 3 legend\n  quote: In our cohort, the former showed better performance than the latter (p = 0.008)\n  statistics:\n  - test: DeLong's test for correlated ROC curves\n    p: 0.008\n  depends_on:\n  - fig3-aft-auc\n  - fig3-skt-auc\n  criterion: DeLong's test of the two correlated AUCs on the subjects with both tests.\n    Reproduced when p < 0.05 with alternating finger tapping higher; p is reported against 0.008.\n- id: table1-aft-means\n  statement: Alternating finger tapping averages 95.37 (SD 22.01) presses in PD and 128.37 (SD\n    28.85) in controls, a difference significant by a two-sided Mann-Whitney U test (p < 0.001).\n  source: Table 1, row Avg. Alternating Finger Tapping\n  inferred: Numbers only in Table 1; no sentence states them.\n  statistics:\n  - test: two-sided Mann-Whitney U test\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: mean alternating finger tapping score, PD\n    value: 95.37\n    tolerance: 9.54\n  - quantity: mean alternating finger tapping score, controls\n    value: 128.37\n    tolerance: 12.84\n  criterion: Scores as in fig3-aft-auc, subjects without the test left out. Reproduced when both\n    means are within tolerance and the Mann-Whitney p is below 0.001.\n- id: table1-skt-means\n  statement: Single key tapping averages 162.88 (SD 24.09) presses in PD and 170.85 (SD 16.45) in\n    controls; the difference is not significant unadjusted (Mann-Whitney p = 0.08).\n  source: Table 1, row Avg. Single Key Tapping\n  inferred: Numbers only in Table 1; no sentence states them.\n  statistics:\n  - test: two-sided Mann-Whitney U test\n    p: 0.08\n    n: 42 PD and 43 controls\n  expected:\n  - quantity: mean single key tapping score, PD\n    value: 162.88\n    tolerance: 16.29\n  - quantity: mean single key tapping score, controls\n    value: 170.85\n    tolerance: 17.09\n  criterion: Scores as in fig3-skt-auc. Both means within tolerance, and, as a claim of\n    absence, the two-sided Mann-Whitney test at 0.05 does not find the difference; the p-value\n    and the difference of medians are reported either way.\n- id: table1-updrs-means\n  statement: Mean UPDRS-III is 20.6 (SD 7.7) in PD and 1.9 (SD 1.8) in controls (Mann-Whitney\n    p < 0.001), and it separates PD from controls perfectly.\n  source: Table 1, row Avg. UPDRS-III; Results, paragraph 2\n  quote: Therefore, UPDRS-III, which is based on clinical evaluations, can discriminate PD\n    subjects from controls perfectly\n  statistics:\n  - test: two-sided Mann-Whitney U test\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: mean UPDRS-III, PD\n    value: 20.6\n    tolerance: 2.06\n  - quantity: mean UPDRS-III, controls\n    value: 1.9\n    tolerance: 0.19\n  criterion: UPDRS-III per subject, averaged over raters and visits in the Early-PD dataset (O4).\n    Reproduced when both means are within tolerance, the Mann-Whitney p is below 0.001 and the\n    AUC of UPDRS-III is 1.\n- id: table2-equal-cost-cutoff\n  statement: With equal costs for false negatives and false positives, the cut-off maximizing\n    the generalized Youden index is 0.078, giving sensitivity 0.71, specificity 0.84 and\n    accuracy 0.78 (30 TP, 12 FN, 36 TN, 7 FP).\n  source: Results, paragraph 2; Table 2, row 1/1\n  quote: Assuming that the cost of misclassifying PD and controls is equal, nQi obtains 0.71/0.84\n    sensitivity/specificity and 0.78 accuracy\n  expected:\n  - quantity: cut-off on subject nQi\n    value: 0.078\n    tolerance: 0.0078\n  - quantity: sensitivity\n    value: 0.71\n    tolerance: 0.071\n  - quantity: specificity\n    value: 0.84\n    tolerance: 0.084\n  - quantity: accuracy\n    value: 0.78\n    tolerance: 0.078\n  depends_on:\n  - fig3-nqi-auc\n  criterion: On the combined subject nQi, the threshold that maximizes the generalized Youden\n    index (Table 2 legend, reference 35, not in the text read) with cost ratio 1. The index's\n    weight on specificity is open; readings (a) the cost ratio alone, (b) the cost ratio times\n    the sample's control-to-PD ratio 43/42. Reproduced when, under one reading (with O1 to O5),\n    all four values are within tolerance. The counts are reported. The cut-off depends on the\n    target scale (O4).\n- id: table2-fn-cost-double-cutoff\n  statement: When a false negative costs twice a false positive, the estimated cut-off is 0.075,\n    giving sensitivity 0.74, specificity 0.79 and accuracy 0.76 (31 TP, 11 FN, 34 TN, 9 FP).\n  source: Table 2, row 2/1\n  inferred: Numbers only in Table 2; the legend states the cost assumptions.\n  expected:\n  - quantity: cut-off on subject nQi\n    value: 0.075\n    tolerance: 0.0075\n  - quantity: sensitivity\n    value: 0.74\n    tolerance: 0.074\n  - quantity: specificity\n    value: 0.79\n    tolerance: 0.079\n  - quantity: accuracy\n    value: 0.76\n    tolerance: 0.076\n  depends_on:\n  - fig3-nqi-auc\n  criterion: As table2-equal-cost-cutoff, with false negatives costing twice false positives.\n- id: table2-fp-cost-double-cutoff\n  statement: When a false positive costs twice a false negative, the estimated cut-off is 0.105,\n    giving sensitivity 0.55, specificity 0.95 and accuracy 0.75 (23 TP, 19 FN, 41 TN, 2 FP).\n  source: Table 2, row 1/2\n  inferred: Numbers only in Table 2; the legend states the cost assumptions.\n  expected:\n  - quantity: cut-off on subject nQi\n    value: 0.105\n    tolerance: 0.0105\n  - quantity: sensitivity\n    value: 0.55\n    tolerance: 0.055\n  - quantity: specificity\n    value: 0.95\n    tolerance: 0.095\n  - quantity: accuracy\n    value: 0.75\n    tolerance: 0.075\n  depends_on:\n  - fig3-nqi-auc\n  criterion: As table2-equal-cost-cutoff, with false positives costing twice false negatives.\n- id: table3-combined-matched\n  statement: In the combined dataset (42 PD, 43 controls) PD and controls do not differ in sex\n    (18 and 26 women), age (59.0 and 60.1 years), years of education (15.2 and 15.3) or typing\n    speed (97.91 and 112.3 keys per minute); mean disease duration in PD is 2.58 years.\n  source: Table 3, Combined dataset; Table 3 legend\n  quote: With the exception of PD-specific scores (disease onset), the attributes of the control\n    and PD subjects are statistically similar (using the two-sided Mann-Whitney U test)\n  statistics:\n  - about: sex\n    test: two-sided Mann-Whitney U test\n    p: 0.11\n  - about: age\n    test: two-sided Mann-Whitney U test\n    p: 0.53\n  - about: years of education\n    test: two-sided Mann-Whitney U test\n    p: 0.98\n  - about: typing speed\n    test: two-sided Mann-Whitney U test\n    p: 0.35\n  expected:\n  - quantity: women, PD\n    value: 18\n    tolerance: 1.8\n  - quantity: women, controls\n    value: 26\n    tolerance: 2.6\n  - quantity: mean age, PD\n    value: 59.0\n    tolerance: 5.9\n    unit: years\n  - quantity: mean age, controls\n    value: 60.1\n    tolerance: 6.0\n    unit: years\n  - quantity: mean years of education, PD\n    value: 15.2\n    tolerance: 1.5\n  - quantity: mean years of education, controls\n    value: 15.3\n    tolerance: 1.5\n  - quantity: mean typing speed, PD\n    value: 97.91\n    tolerance: 9.79\n    unit: keys per minute\n  - quantity: mean typing speed, controls\n    value: 112.3\n    tolerance: 11.2\n    unit: keys per minute\n  - quantity: mean disease duration, PD\n    value: 2.58\n    tolerance: 0.26\n    unit: years\n  criterion: Typing speed is the average number of keys pressed per minute (Table 3 legend);\n    open is whether all keys or only the kept keys count and over what duration. Readings (a)\n    all key presses over the time from first to last press, (b) kept keys over the same time.\n    In the Early-PD dataset speed is averaged over the two visits. A claim of absence for each\n    attribute, judged on the two-sided Mann-Whitney test at 0.05 (sex coded 0 and 1, as the\n    legend gives one test for all attributes). Reproduced when the values are within tolerance\n    and no test finds a difference; each p-value is reported.\n- id: table3-denovo-matched\n  statement: In the De-novo dataset (24 PD, 30 controls) PD and controls do not differ in sex\n    (10 and 16 women), age (61.4 and 61.8), years of education (15.5 and 14.9) or typing speed\n    (97.2 and 110.3 keys per minute); mean disease duration is 1.60 years.\n  source: Table 3, De-novo dataset\n  inferred: Numbers only in Table 3; its legend states the comparison for all three datasets.\n  statistics:\n  - about: sex\n    test: two-sided Mann-Whitney U test\n    p: 0.40\n  - about: age\n    test: two-sided Mann-Whitney U test\n    p: 0.68\n  - about: years of education\n    test: two-sided Mann-Whitney U test\n    p: 0.55\n  - about: typing speed\n    test: two-sided Mann-Whitney U test\n    p: 0.51\n  expected:\n  - quantity: women, PD\n    value: 10\n    tolerance: 1\n  - quantity: women, controls\n    value: 16\n    tolerance: 1.6\n  - quantity: mean age, PD\n    value: 61.4\n    tolerance: 6.1\n    unit: years\n  - quantity: mean age, controls\n    value: 61.8\n    tolerance: 6.2\n    unit: years\n  - quantity: mean years of education, PD\n    value: 15.5\n    tolerance: 1.6\n  - quantity: mean years of education, controls\n    value: 14.9\n    tolerance: 1.5\n  - quantity: mean typing speed, PD\n    value: 97.2\n    tolerance: 9.7\n    unit: keys per minute\n  - quantity: mean typing speed, controls\n    value: 110.3\n    tolerance: 11.0\n    unit: keys per minute\n  - quantity: mean disease duration, PD\n    value: 1.60\n    tolerance: 0.16\n    unit: years\n  criterion: As table3-combined-matched, on the De-novo subjects.\n- id: table3-early-pd-matched\n  statement: In the Early-PD dataset (18 PD, 13 controls) PD and controls do not differ in sex\n    (8 and 10 women), age (55.9 and 56.1), years of education (14.83 and 16.2) or typing speed\n    (98.9 and 117.0 keys per minute); mean disease duration is 3.89 years.\n  source: Table 3, Early-PD dataset; Table 3 legend\n  quote: (The gender may be a confound for the Early-PD dataset by itself)\n  statistics:\n  - about: sex\n    test: two-sided Mann-Whitney U test\n    p: 0.08\n  - about: age\n    test: two-sided Mann-Whitney U test\n    p: 0.95\n  - about: years of education\n    test: two-sided Mann-Whitney U test\n    p: 0.37\n  - about: typing speed\n    test: two-sided Mann-Whitney U test\n    p: 0.48\n  expected:\n  - quantity: women, PD\n    value: 8\n    tolerance: 0.8\n  - quantity: women, controls\n    value: 10\n    tolerance: 1\n  - quantity: mean age, PD\n    value: 55.9\n    tolerance: 5.6\n    unit: years\n  - quantity: mean age, controls\n    value: 56.1\n    tolerance: 5.6\n    unit: years\n  - quantity: mean years of education, PD\n    value: 14.83\n    tolerance: 1.48\n  - quantity: mean years of education, controls\n    value: 16.2\n    tolerance: 1.6\n  - quantity: mean typing speed, PD\n    value: 98.9\n    tolerance: 9.9\n    unit: keys per minute\n  - quantity: mean typing speed, controls\n    value: 117.0\n    tolerance: 11.7\n    unit: keys per minute\n  - quantity: mean disease duration, PD\n    value: 3.89\n    tolerance: 0.39\n    unit: years\n  criterion: As table3-combined-matched, on the Early-PD subjects, typing speed averaged over the\n    two visits.\n- id: typing-duration\n  statement: Subjects typed for an average of 14 minutes (SD 2.9).\n  source: Experimental Procedures, Tests Performed, paragraph 3\n  quote: All subjects typed for an average of 14 minutes (2.9 std)\n  expected:\n    quantity: mean typing duration per typing test\n    value: 14\n    tolerance: 1.4\n    unit: minutes\n  criterion: Duration of a typing test is the time from its first to its last logged key press.\n    The unit is open; readings (a) per typing test (Early-PD subjects contribute two), (b) per\n    subject, the Early-PD sessions averaged. Reproduced when the mean is within tolerance under\n    one reading.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/giancardo-2016.yaml paper/10.1038-srep34468.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/giancardo-2016.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/giancardo-2016.yaml'));c=d['claims'];print(len(c),sum('statistics' in x for x in c),sum('criterion' in x for x in c))"; git status --short
```

```
24 17 24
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
?? claims/giancardo-2016.yaml
?? scripts
```

**Agent**

I wrote `claims/giancardo-2016.yaml`. The quote checker reports 24 claims, 18 quotes, 34 statistical values and 0 problems. Nothing is committed.

**Text read:** the version of record, open-access JATS from Europe PMC (PMC5050498). It includes the main text, Experimental Procedures, Methods, figure legends and Tables 1 to 4.
- **Supplement missing:** the text holds only the title of the Supplementary Information (Figs S.1 to S.5), and there was no PDF. I went ahead because every result the supplement is cited for is stated in the main text with its covariates: the adjusted p-values (S.3, S.4) and the window-level AUC (S.5). What only the supplement would show, the fitted logistic models, is named as open. A second reader or the user may decide this calls for a stop.
- **Equations lost:** the display equations of the Methods (window, feature vector, SVR model) were dropped when the JATS was flattened.
- **No code:** the paper links none. neuroqwerty.com offers only the key-logging software. The archive lists Python and notebook files in the dataset, but I did not open them, as the rules require.

**Claims:** 24 in all.
- 18 have quotes and 6 are marked `inferred` because their numbers appear only in Tables 1 to 3.
- 17 have statistics and all 24 have criteria.
- They cover:
  - the PD vs control nQi difference, adjusted and unadjusted, and the covariates being non-significant;
  - de-novo and early PD each vs controls;
  - AUCs for nQi, alternating tapping and single key tapping, and the three DeLong comparisons between them;
  - the cross-cohort AUCs (0.92 and 0.77) and the window-level AUC (0.79);
  - the Table 2 cut-offs;
  - mean tapping and UPDRS-III scores;
  - Table 3 cohort matching (three claims);
  - mean typing duration.

**Details left open, with the readings named:**
- **O1, v_de per window:** mean or median of the clipped overlaps.
- **O2, histogram normalization:** over all hold times in the window, or only those from 0 to 0.5 s.
- **O3, feature scaling:** raw features, or standardized on the training cohort.
- **O4, "normalized UPDRS":** divided by the maximum possible score, min-max scaled, or z-scored.
- **O5, Early-PD subjects' two typing sessions:** windows pooled, or the mean of the two session means.
- **O6, windows:** whether the 30-press minimum counts presses before or after the key filter. The first window starting at the first kept key press is a standard choice.
- **O7, bootstrap:** resampling the training windows follows the Methods. Sample size and seeds are standard choices.
- **O8, logistic regression p-value:** Wald test or likelihood-ratio test.
- **O9, AUC confidence interval:** DeLong or bootstrap.
- **Figure 2b controls:** all 43, or only the controls of the same cohort.
- **Generalized Youden index:** with or without the 43/42 prevalence weight.
- **Typing speed:** counted over all keys or only the kept keys.
- **Typing duration:** averaged per typing test or per subject.
- **Alternating tapping:** how Figure 3 handles the 9 subjects who lack the test is not said. The criterion leaves them out.

**Inconsistency in the paper:** the adjusted p-value for single key tapping is printed as 0.35 in the Results and 0.035 in Table 1. Both are recorded, and the criterion reports which one the result matches.

**Missing from the paper:**
- The supplement's models.
- Reference 35's definition of the generalized Youden index.
- The lost equations, most importantly how v_de is aggregated per window.
- The parameter-tuning set (7 PD, 18 controls) is not in the dataset. It is not needed because C = 0.094 and ε = 0.052 are given.

## End of run

14 turns, 3 minutes, $1.11 at API prices, result: success.
