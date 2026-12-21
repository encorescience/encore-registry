# rocha-2020 · claims · run 46475674539

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls paper/ claims/; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; ls paper/ claims/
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
 "file_path": "paper/10.1371-journal.pone.0232155.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; cat papers/datasets/rocha-2020.yaml; ls paper/ -la; grep -l "PHYSIONET" papers/datasets/*.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -l "archive: physionet" claims/*.yaml | head -3; f=$(grep -l "archive: physionet" claims/*.yaml | head -1); head -40 $f; grep -n "kind:\|readings\|open" claims/*.yaml | grep -v fouke | head -20; sed -n 1,80p tools/claims_check.py | grep -n "kind\|key\|field"
```

```
claims/alasfour-2024.yaml:73:# Details the paper leaves open, with the readings it allows. Criteria refer to these by
claims/alasfour-2024.yaml:154:    participant under the readings of O2. Reproduced when, under one reading, exactly five
claims/alasfour-2024.yaml:260:    readings of O5, O6, O7. Reproduced when, under one reading, high gamma in the inferior
claims/alasfour-2024.yaml:316:    observations and sums of squares under O10, with the readings of O5 to O8. The paper does
claims/alasfour-2024.yaml:354:  criterion: Band averages under the readings of O11, with O5 to O8. Reproduced when, under one
claims/alasfour-2024.yaml:430:    with O5 to O8; Participant 2 is Table 1's participant 2 under both readings of O1.
claims/alasfour-2024.yaml:579:  criterion: As fig7-non-additive (M10, O15, readings (a) and (b)), participant numbers under O1
claims/alasfour-2024.yaml:647:  kind: agent
claims/alasfour-2024.yaml:655:  - Header O4. The SD of the channel was fixed as the whole recording, called a standard choice; it can change which blocks are dropped, so the readings (whole recording, the day's recording) are now named.
claims/alasfour-2024.yaml:656:  - Header O10, anova-roi-band-effects, anova-no-interaction. The ANOVA's observations are not given (Methods 2.2); named fold accuracies and participant means as readings. The absence claim is judged on fold accuracies with type II sums of squares, marked as resting on an assumption, with the others as variants. Said that p < 0.001 for a printed 0 is this file's reading.
claims/allen-2026.yaml:10:# of the PDF were opened only to read the significance letters of Figures 1B to 1F, 2D and 2H and
claims/allen-2026.yaml:17:# reader does not open; statistics were run in GraphPad Prism v10.2.3 and R v4.3.2 (logistic
claims/allen-2026.yaml:18:# regression). Where the deposit's scripts fix a detail left open here, the author may take it
claims/allen-2026.yaml:339:  kind: finding
claims/allen-2026.yaml:466:    the 10 min exploration
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rl "archive: physionet" claims/ | head -3; sed -n 1,80p claims/alasfour-2024.yaml; grep -n "kind" tools/claims_check.py | head; ls docs; grep -n "physionet" -i docs/archives.md | head
```

```
# Claims for Alasfour & Gilja (2024), Front. Hum. Neurosci. 18:1388267, "Consistent
# spectro-spatial features of human ECoG successfully decode naturalistic behavioral states",
# on dandiset 000055 (AJILE12).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-10, protocol pilot-14 as stated in docs/protocol.md.
#
# Text read. The version of record from PubMed Central (PMC11169785), in
# paper/10.3389-fnhum.2024.1388267.txt: abstract, Introduction, Methods, Results, figure legends
# (Figures 1 to 7), Table 1, Discussion and Data availability statement. The paper has no
# supplement (PMC lists none, and the text cites none). No PDF was supplied, so the figures
# could not be read; every claim rests on the text and the legends. Values shown only in the
# figures (per-feature accuracies, confidence intervals, the finite chance level, the
# per-participant matrices and curves) are not known here.
#
# Code read. None. The paper links no analysis code and names no software or toolbox.
#
# Data the paper used. Five of the twelve AJILE12 participants (Peterson et al., 2022), 2 male
# and 3 female, numbered 1, 2, 4, 5 and 8 in Table 1, chosen as those with at least 1 h of the
# behaviours of interest, in epilepsy monitoring with ECoG placed for clinical needs.
# Post-surgical days 3 to 7 only. ECoG at 1 kHz, preprocessed as in AJILE12 (median removed,
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 440,500p docs/archives.md; grep -rn "maternal-visceral" targets/physionet.json | head; python - <<'E'
import json
d=json.load(open('targets/physionet.json'))
items = d if isinstance(d,list) else d.get('targets',d)
for t in (items if isinstance(items,list) else items.values()):
    if 'maternal-visceral' in json.dumps(t): print(json.dumps(t,indent=1)[:3000])
E
grep -rh "archive: physionet" -A2 claims/ | head
```

```
is one, describe the data.
- **In an entry.** The entry names the dataset as `zenodo:<id>/<id>` under
  `related`, and gives in the notebook header the MD5 of each file read.

## PhysioNet

- **Datasets.** A published project on PhysioNet (`physionet.org`), the MIT
  Laboratory for Computational Physiology's repository of physiological
  signals and clinical data, named by its slug:
  `https://physionet.org/content/sleep-accel/1.0.0/` is
  `PHYSIONET:sleep-accel`, in folders `physionet-sleep-accel`. Most of it is
  outside neuroscience: ECG, gait, sleep, respiration, wearables, and tables
  from clinical studies. PhysioNet also holds software, challenges and
  models, and many projects are a resource with no single paper, so the
  registry's list, `targets/physionet.json`, is built from chosen slugs by
  `tools/build_physionet_targets.py`, which reads each project's metadata
  from PhysioNet's API (`https://physionet.org/api/v1/project/published/`)
  and its files from the version's `SHA256SUMS.txt`. The API names no paper,
  and a project's page gives its papers only as prose, so give the paper's
  DOI to the builder (`<slug>=<paper DOI>`): the research paper that reports
[... 107 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rln "archive: physionet\|archive: zenodo" claims/ | head -3; grep -n "version\|doi" claims/*.yaml | grep -A0 "^claims/[a-z-]*.yaml:[0-9]*:  \(version\|doi\)" | head -5; ls schemas 2>/dev/null; grep -n "\"\|'" tools/claims_check.py | grep -i "field\|allowed\|keys" | head
```

```
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -250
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
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 250,400p schemas/claims.schema.json
```

```
},
  "$defs": {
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
[... 84 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -i "odds ratio\|confidence interval gives\|interval as tolerance\|tolerance.*interval" claims/*.yaml | head -15
```

```
claims/andrews-2024.yaml:17:# ST6; the Methods cite "Supplementary Table 2" for the ST5 odds ratios). The claims cite the
claims/andrews-2024.yaml:682:    it, with odds ratios of 10.2, 8.3, 8.4, 2.3 and 2.3; clusters 1, 2, 3, 4 and 11 were
claims/andrews-2024.yaml:717:  - {quantity: odds ratio cluster 5, value: 10.235, tolerance: 6.11}
claims/andrews-2024.yaml:718:  - {quantity: odds ratio cluster 6, value: 8.294, tolerance: 5.65}
claims/andrews-2024.yaml:719:  - {quantity: odds ratio cluster 8, value: 8.395, tolerance: 5.33}
claims/andrews-2024.yaml:720:  - {quantity: odds ratio cluster 9, value: 2.317, tolerance: 0.98}
claims/andrews-2024.yaml:721:  - {quantity: odds ratio cluster 10, value: 2.327, tolerance: 1.11}
claims/andrews-2024.yaml:725:    binomial), p adjusted by Benjamini-Hochberg over 12 clusters (Methods). An odds ratio matches
claims/andrews-2024.yaml:739:    have odds ratios within the paper's CIs; partially reproduced when 3 to 7 clusters are
claims/andrews-2024.yaml:861:  - waveform-gcl-association. The symmetric tolerances (half the CI width) did not agree with the rule that the odds ratio must fall inside ST5's asymmetric CI. The criterion now says the CI decides.
claims/andrews-2024.yaml:866:  - Checked, unchanged. Every p-value, CI, odds ratio, unit count, Table 2 percentage and S3 value against the text and supplement, and the peristimulus.py parameters (100 ms bins, 0.25 Hz, seed 42, 5 UMAP dimensions, p < 0.01/n) in the code at commit 6865bf6.
claims/asari-2009.yaml:618:    proportions and odds ratios are given either way. As the test is not the paper's, the outcome
claims/azcorra-2023.yaml:756:    are associated (Fisher exact test, odds ratio above 1, p < 0.05), (ii) more than half of
claims/clark-2024.yaml:10:# percentages, Figure 6F odds ratios, N per group in Figure 6) could not be read.
claims/clark-2024.yaml:775:  statement: The odds ratio for reward on task-anchored relative to task-independent trials was close
```

**Agent**

The paper has full text with Methods and no supplement; it links no code. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/rocha-2020.yaml",
 "content": "# Claims for Rocha, Bernardi, Matos, Kretzer, Schöffel, Goldani & Magalhães (2020), PLoS ONE\n# 15(5):e0232155, \"Maternal visceral adipose tissue during the first half of pregnancy predicts\n# gestational diabetes at the time of delivery - a cohort study\", on PhysioNet project\n# maternal-visceral-adipose (version 1.0.0, doi 10.13026/p729-7p53, the DOI the paper cites).\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-11-30, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read. The version of record from Europe PMC (PMC7192370, open access JATS), in\n# paper/10.1371-journal.pone.0232155.txt: abstract, Introduction, Methods, Results, Table 1,\n# Table 2 with footnotes, Fig 1 legend, Discussion and Data Availability. The paper has no\n# supplement (the text cites none). No PDF was supplied; the two tables are flattened in the\n# text but read unambiguously, one cell per line. Fig 1 is an ultrasound image of the method and\n# carries no result.\n#\n# Code read. None. The paper links no code; analyses were run in SPSS 23.0 for Windows\n# (Methods 2.3).\n#\n# Data the paper used. A prospective cohort of 154 pregnant women at gestational age 20 weeks or\n# less, enrolled October 2016 to December 2017 at the Murialdo Teaching Health Center, Porto\n# Alegre, Brazil; 21 were lost to follow-up, leaving 133 (Methods 2.1). Per woman, measured at\n# inclusion: maternal age, ethnicity, number of past pregnancies, gestational age at inclusion,\n# fasting glucose, pre-gravid BMI (weight before week 12, or pre-gravid weight records, and\n# height at inclusion) and VAT depth by ultrasound (mm, from the anterior aortic wall to the\n# linea alba 2 cm above the umbilicus, the mean of one measurement in inspiration and one in\n# expiration; Methods, Maternal Visceral Adipose Tissue measurement). From hospital records at\n# delivery: GDM diagnosis (abnormal GTT or GCT, fasting glucose above the IADPSG threshold, or\n# GDM recorded in the chart), type of delivery and newborn weight (Methods, Gestational\n# outcomes). The PhysioNet description lists age, previous DM, blood pressure, VAT, gestational\n# age at inclusion, number of pregnancies, first fasting glucose, pre-gestational BMI,\n# gestational age at birth, type of delivery, birth weight and GDM; it does not list ethnicity.\n# All claims use the dataset alone. No outside data are used.\n#\n# Method fixed by the paper (Methods 2.3, Table 1 and Table 2 footnotes).\n# M1 Sample. The 133 women with a delivery outcome (Methods 2.1).\n# M2 Groups. Non-obese pre-gravid BMI < 30 kg/m2 against obese BMI >= 30 (Methods 2.3); Table 1\n#    splits into < 25.0, 25.0-30.0 and >= 30 (see O1).\n# M3 Two-group tests. Student's t-test for means, Mann-Whitney for medians, Pearson's\n#    chi-square for categorical variables; significance at p < 0.05 (Methods 2.3). Past\n#    pregnancies across the three Table 1 groups by Kruskal-Wallis (Table 1 footnote $).\n# M4 ROC. A ROC curve of VAT against GDM over all 133 women picks the best cut-off (Methods 2.3;\n#    Results paragraph 3). 47 mm is the second threshold, taken from earlier studies.\n# M5 Odds ratios. Binary logistic regression of GDM on VAT dichotomised at the threshold, with\n#    95% confidence intervals (Methods 2.3). Crude: the threshold alone. Adjusted, total sample:\n#    maternal age and pre-gravid BMI (Table 2 footnote #). Adjusted, obese and non-obese\n#    subgroups and the BMI row: maternal age only (Table 2 footnote *). The interval is the one\n#    SPSS reports for Exp(B) in logistic regression, a Wald interval; this is a standard choice.\n# M6 Performance. Sensitivity, specificity, positive and negative predictive values and accuracy\n#    of the dichotomised VAT (or BMI) against GDM, in percent (Table 2 legend), from the 2 by 2\n#    table in the usual way. The 45 mm rows reproduce exactly from whole counts (total 16 of 18\n#    GDM and 72 of 115 non-GDM correctly classed; non-obese 7 of 8 and 57 of 81; obese 9 of 10\n#    and 15 of 34), which checks the group sizes of Table 1.\n#\n# Details the paper leaves open, with the readings it allows. Criteria refer to these by\n# number. An outcome that rests on one of them rests on an assumption.\n# O1 Obesity cut. Methods 2.3 say obese is BMI >= 30 and non-obese < 30; Table 1 heads its\n#    groups \"25.0-30.0\" and \">= 30\"; Results paragraph 1 says \"BMI >=30.1\" and Table 2 \"> 30.1\".\n#    Readings (a) obese when BMI >= 30.0; (b) obese when BMI > 30.0 (30.0 itself overweight, as\n#    in Table 1's middle column), the same as >= 30.1 for BMI given to one decimal. The two\n#    differ only if a woman has BMI exactly 30.0. A BMI of 25.0 is in the middle group (Table 1).\n# O2 Threshold direction. Whether a woman at exactly the threshold is VAT-positive. Readings\n#    (a) VAT >= threshold; (b) VAT > threshold (Discussion paragraph 5 says \"VAT above 45mm\";\n#    the cited study used \"VAT>47mm\"). They differ only if a VAT equals 45 or 47 mm exactly.\n# O3 BMI in the adjusted total-sample model (Table 2 footnote #). Readings (a) pre-gravid BMI\n#    as a continuous covariate; (b) obese yes or no (O1); (c) the three Table 1 categories.\n#    Maternal age is entered in years, as a continuous covariate; the paper suggests no other\n#    form.\n# O4 Tests across the three Table 1 groups. Only the past pregnancies row names its test\n#    (Kruskal-Wallis). For rows given as mean +- SD the paper names none; readings (a) one-way\n#    ANOVA; (b) Kruskal-Wallis. Percentages are compared by Pearson's chi-square (Methods 2.3).\n#    The post hoc test behind the letters a, b, c is not named; readings (a) Tukey HSD after\n#    ANOVA; (b) pairwise Student's t-tests with Bonferroni correction; for past pregnancies,\n#    (a) Dunn's test with Bonferroni correction (SPSS's pairwise comparison after\n#    Kruskal-Wallis); (b) pairwise Mann-Whitney with Bonferroni correction. For claims of\n#    absence the paper's test is not named, so one-way ANOVA is taken for rows of means (the\n#    table reports means and names Kruskal-Wallis only for its median row), as an assumption,\n#    with Kruskal-Wallis shown as a variant.\n# O5 ROC optimum. The paper does not say how the optimal point was chosen. Readings (a) the\n#    cut-off with the largest Youden index (sensitivity + specificity - 1); (b) the cut-off\n#    closest to the top left corner (0, 1). Cut-offs are the midpoints between adjacent\n#    observed VAT values (SPSS's ROC coordinates), and the paper's 45 mm may be such a\n#    midpoint rounded.\n# O6 Missing values. The paper does not say how missing values were handled; the fasting\n#    glucose means in the Results text (79.6 and 83.9 mg/dL) differ from Table 1 (79.2, 80.7,\n#    84.7), which suggests different subsets. Each analysis uses the women with the variables\n#    it needs (SPSS's default); where the dataset has missing values the counts used are\n#    reported.\n# O7 Percentiles of VAT in Table 1. The definition is not given; any standard definition is\n#    used (SPSS's default is the weighted average at (n + 1)p). With a 10% tolerance this\n#    cannot change the outcome.\n#\n# Tolerances. Counts, means and percentages use 10% of the reported value. Odds ratios use the\n# paper's own 95% CI: an OR is matched when it lies inside the paper's interval; the tolerance\n# written for each OR is its distance to the lower bound, so any value within tolerance lies\n# inside the interval. Significance of an OR (its 95% CI excluding 1) must also match the\n# paper where the claim rests on it.\nschema_version: 2\npaper: doi:10.1371/journal.pone.0232155\nclaims:\n- id: cohort-size\n  statement: Of 154 women enrolled, 21 (13%) were lost to follow-up, leaving 133 women with a\n    known delivery outcome, on whom all analyses rest.\n  source: Methods 2.1 Sample, paragraph 1\n  quote: Of the 154 women selected initially, 21 (13%) were lost to follow-up, resulting in a\n    final sample of 133 women.\n  expected:\n  - quantity: women in the final sample\n    value: 133\n    tolerance: 0\n  criterion: The number of women with a GDM outcome (M1). The tolerance is 0 because every\n    percentage of Tables 1 and 2 implies exactly 133 women (M6); a different count means the\n    dataset is not the analysed sample. Whether the dataset also holds the 21 women lost to\n    follow-up is reported. Reproduced when 133 women have a GDM outcome.\n- id: gdm-incidence\n  statement: Eighteen of the 133 women were diagnosed with gestational diabetes, an incidence of\n    13.5%.\n  source: Results, paragraph 1\n  quote: Among the 133 patients included, the authors found 18 diagnoses of gestational\n    diabetes, an incidence of 13.5%.\n  expected:\n  - quantity: women with GDM\n    value: 18\n    tolerance: 1.8\n  - quantity: GDM incidence\n    value: 13.5\n    tolerance: 1.35\n    unit: percent\n- id: gdm-obese-share\n  statement: Of the women with gestational diabetes, 55.6% were obese before pregnancy.\n  source: Results, paragraph 1\n  quote: Among cases of gestational diabetes, the presence of pre-gravid obesity (BMI ≥30.1 kg/m\n    2 ) was found in 55.6%.\n  expected:\n  - quantity: share of GDM cases with pre-gravid obesity\n    value: 55.6\n    tolerance: 5.56\n    unit: percent\n  criterion: Obesity under both readings of O1. Reproduced when, under one reading, the share is\n    within tolerance.\n  depends_on:\n  - gdm-incidence\n- id: table1-bmi-groups\n  statement: By pre-gravid BMI, 53 women were below 25.0, 36 between 25.0 and 30.0, and 44 at 30\n    or above.\n  source: Table 1, column heads; Results, paragraph 1\n  quote: The total sample (n = 133) was divided according to the pre-gravid BMI ( Table 1 ).\n  expected:\n  - quantity: women with BMI below 25.0\n    value: 53\n    tolerance: 5.3\n  - quantity: women with BMI 25.0 to 30.0\n    value: 36\n    tolerance: 3.6\n  - quantity: women with BMI 30 or above\n    value: 44\n    tolerance: 4.4\n  criterion: Group boundaries under both readings of O1. Reproduced when, under one reading, all\n    three counts are within tolerance.\n- id: sample-description\n  statement: The women were on average 26 (SD 6.2) years old, mostly Caucasian, with a median of\n    two past pregnancies, and were enrolled at about the 15th week of pregnancy.\n  source: Results, paragraph 1; Table 1\n  quote: The mean age was 26 (± 6.2) years. Most participants were Caucasian, with a past of two\n    pregnancies, and enrolled approximately during the 15 th week of pregnancy.\n  expected:\n  - quantity: mean maternal age\n    value: 26\n    tolerance: 2.6\n    unit: years\n  - quantity: SD of maternal age\n    value: 6.2\n    tolerance: 0.62\n    unit: years\n  - quantity: median number of past pregnancies\n    value: 2\n    tolerance: 0.2\n  - quantity: mean gestational age at inclusion\n    value: 15\n    tolerance: 1.5\n    unit: weeks\n  criterion: Over the 133 women (M1). Reproduced when the four values are within tolerance and\n    fewer than half of the women with a recorded ethnicity are non-Caucasian (Table 1 gives 58\n    of 133). Ethnicity is not in the PhysioNet description; if the dataset lacks it, that part\n    is reported as not testable and the rest is judged alone. Whether \"past pregnancies\"\n    counts the current one is not said; the dataset's count of pregnancies is used as given.\n- id: table1-groups-similar\n  statement: Age, ethnicity and gestational age at inclusion did not differ between the three\n    pre-gravid BMI groups.\n  source: Table 1, rows Age, Non-Caucasian and Gestational age at inclusion\n  inferred: Read from Table 1, whose P-values are 0.24, 0.341 and 0.603; no sentence states the\n    absence of a difference.\n  statistics:\n  - about: age across the three BMI groups\n    p: 0.24\n    n: 53, 36 and 44 women\n  - about: non-Caucasian share across the three BMI groups\n    p: 0.341\n    n: 53, 36 and 44 women\n  - about: gestational age at inclusion across the three BMI groups\n    p: 0.603\n    n: 53, 36 and 44 women\n  expected:\n  - quantity: mean age, BMI below 25.0\n    value: 25.6\n    tolerance: 2.56\n    unit: years\n  - quantity: mean age, BMI 25.0 to 30.0\n    value: 27.7\n    tolerance: 2.77\n    unit: years\n  - quantity: mean age, BMI 30 or above\n    value: 27.0\n    tolerance: 2.7\n    unit: years\n  - quantity: non-Caucasian, BMI below 25.0\n    value: 49.1\n    tolerance: 4.91\n    unit: percent\n  - quantity: non-Caucasian, BMI 25.0 to 30.0\n    value: 47.2\n    tolerance: 4.72\n    unit: percent\n  - quantity: non-Caucasian, BMI 30 or above\n    value: 34.1\n    tolerance: 3.41\n    unit: percent\n  - quantity: mean gestational age at inclusion, BMI below 25.0\n    value: 15.8\n    tolerance: 1.58\n    unit: weeks\n  - quantity: mean gestational age at inclusion, BMI 25.0 to 30.0\n    value: 14.9\n    tolerance: 1.49\n    unit: weeks\n  - quantity: mean gestational age at inclusion, BMI 30 or above\n    value: 15.4\n    tolerance: 1.54\n    unit: weeks\n  criterion: A claim of absence. Groups under both readings of O1. Age and gestational age by\n    one-way ANOVA (O4, an assumption; Kruskal-Wallis as a variant), the non-Caucasian share by\n    Pearson's chi-square (Methods 2.3), at p < 0.05. Reproduced when none of the three tests\n    is significant; not reproduced when any is. Group values and p-values are reported either\n    way. Ethnicity is not in the PhysioNet description; if the dataset lacks it, that test is\n    reported as not testable.\n  depends_on:\n  - table1-bmi-groups\n- id: table1-past-pregnancies\n  statement: The median number of past pregnancies differed between BMI groups (2, 1 and 2 for\n    BMI below 25.0, 25.0 to 30.0 and 30 or above), with the middle group differing from the\n    other two.\n  source: Table 1, row Past Pregnancies and footnote $\n  inferred: Read from Table 1 (medians, interquartile ranges, Kruskal-Wallis p < 0.05 and the\n    letters a, b, a); no sentence of the Results states the difference.\n  statistics:\n  - test: Kruskal-Wallis\n    p: 0.05\n    p_relation: \"<\"\n    n: 53, 36 and 44 women\n  expected:\n  - quantity: median past pregnancies, BMI below 25.0\n    value: 2\n    tolerance: 0.2\n  - quantity: median past pregnancies, BMI 25.0 to 30.0\n    value: 1\n    tolerance: 0.1\n  - quantity: median past pregnancies, BMI 30 or above\n    value: 2\n    tolerance: 0.2\n  criterion: Groups under both readings of O1; Kruskal-Wallis (Table 1 footnote $) at p < 0.05,\n    then pairwise comparisons under the readings of O4. Reproduced when, under one reading, the\n    medians are within tolerance, the Kruskal-Wallis test is significant, and the middle group\n    differs from at least one other group while the outer two do not differ. Partially\n    reproduced when the medians and the overall test hold but the pairwise pattern does not.\n  depends_on:\n  - table1-bmi-groups\n- id: fasting-glucose-by-bmi\n  statement: Fasting glucose at enrollment was higher in obese women (83.9 mg/dL) than in\n    non-obese women (79.6 mg/dL); across Table 1's three groups it rose from 79.2 to 80.7 to\n    84.7 mg/dL, the lowest and highest groups differing.\n  source: Results, paragraph 1; Table 1, row Fasting glucose\n  quote: Fasting glucose evaluated at enrollment was different between groups (79.6 mg/dL among\n    non-obese versus 83.9 mg/dL among obese women).\n  statistics:\n  - about: across the three BMI groups\n    p: 0.05\n    p_relation: \"<\"\n    n: 53, 36 and 44 women\n  expected:\n  - quantity: mean fasting glucose, non-obese (Results text)\n    value: 79.6\n    tolerance: 7.96\n    unit: mg/dL\n  - quantity: mean fasting glucose, obese (Results text)\n    value: 83.9\n    tolerance: 8.39\n    unit: mg/dL\n  - quantity: mean fasting glucose, BMI below 25.0\n    value: 79.2\n    tolerance: 7.92\n    unit: mg/dL\n  - quantity: mean fasting glucose, BMI 25.0 to 30.0\n    value: 80.7\n    tolerance: 8.07\n    unit: mg/dL\n  - quantity: mean fasting glucose, BMI 30 or above\n    value: 84.7\n    tolerance: 8.47\n    unit: mg/dL\n  criterion: Women with a fasting glucose (O6), groups under both readings of O1. Two\n    comparisons, as the paper makes both. (1) Non-obese against obese by Student's t-test (M3).\n    (2) The three groups by the readings of O4, with letters a, ab, b meaning the lowest and\n    highest groups differ and the middle differs from neither. Reproduced when, under one\n    reading, the five means are within tolerance, the obese mean is higher, and at least one of\n    the two tests gives p < 0.05. The text's obese mean (83.9) and the table's (84.7) disagree\n    in the paper; both are within each other's tolerance. Each test's result is reported.\n  depends_on:\n  - table1-bmi-groups\n- id: c-section-by-bmi\n  statement: Caesarean delivery was more common in obese women (about one third; 36.4%) than in\n    non-obese women (18%), with Table 1 giving 15.1%, 22.2% and 36.4% across the three BMI\n    groups.\n  source: Results, paragraph 1; Table 1, row C-section\n  quote: Need for C-section also differed between groups; approximately one-third of obese women\n    versus only 18% of non-obese women required the surgical procedure.\n  statistics:\n  - about: across the three BMI groups\n    test: Pearson's chi-square\n    p: 0.05\n    p_relation: \"<\"\n    n: 53, 36 and 44 women\n  expected:\n  - quantity: C-section, non-obese\n    value: 18\n    tolerance: 1.8\n    unit: percent\n  - quantity: C-section, BMI below 25.0\n    value: 15.1\n    tolerance: 1.51\n    unit: percent\n  - quantity: C-section, BMI 25.0 to 30.0\n    value: 22.2\n    tolerance: 2.22\n    unit: percent\n  - quantity: C-section, BMI 30 or above\n    value: 36.4\n    tolerance: 3.64\n    unit: percent\n  criterion: Groups under both readings of O1; Pearson's chi-square (Methods 2.3) across the\n    three groups, and across non-obese and obese, at p < 0.05. Reproduced when, under one\n    reading, the percentages are within tolerance and at least one of the two tests is\n    significant; each test's p is reported.\n  depends_on:\n  - table1-bmi-groups\n- id: birth-weight-by-bmi\n  statement: Newborn weight did not differ between the BMI groups, at about 3.2 kg.\n  source: Results, paragraph 1; Table 1, row Mean newborn weight\n  quote: Birth weight was the same between groups at approximately 3.2 kg.\n  statistics:\n  - about: across the three BMI groups\n    p: 0.247\n    n: 53, 36 and 44 women\n  expected:\n  - quantity: mean newborn weight, BMI below 25.0\n    value: 3178\n    tolerance: 317.8\n    unit: g\n  - quantity: mean newborn weight, BMI 25.0 to 30.0\n    value: 3354\n    tolerance: 335.4\n    unit: g\n  - quantity: mean newborn weight, BMI 30 or above\n    value: 3273\n    tolerance: 327.3\n    unit: g\n  criterion: A claim of absence. Women with a recorded birth weight (O6), groups under both\n    readings of O1; one-way ANOVA across the three groups (O4, an assumption; Kruskal-Wallis as\n    a variant) at p < 0.05. Reproduced when the test is not significant; not reproduced when it\n    is. Table 1 prints the means as 3.178, 3.354 and 3.273, read as grams with a thousands\n    separator (the text says about 3.2 kg). Group means and p are reported either way.\n  depends_on:\n  - table1-bmi-groups\n- id: gdm-by-bmi\n  statement: The incidence of gestational diabetes rose with pre-gravid BMI (7.5%, 11.2% and\n    22.7%), but the difference between groups was not significant.\n  source: Table 1, row GDM\n  inferred: Read from Table 1 (4, 4 and 10 cases, P = 0.08); no sentence states the comparison.\n  statistics:\n  - test: Pearson's chi-square\n    p: 0.08\n    n: 53, 36 and 44 women\n  expected:\n  - quantity: GDM, BMI below 25.0\n    value: 7.5\n    tolerance: 0.75\n    unit: percent\n  - quantity: GDM, BMI 25.0 to 30.0\n    value: 11.2\n    tolerance: 1.12\n    unit: percent\n  - quantity: GDM, BMI 30 or above\n    value: 22.7\n    tolerance: 2.27\n    unit: percent\n  criterion: A claim of absence. Groups under both readings of O1; Pearson's chi-square across\n    the three groups (Methods 2.3) at p < 0.05. Reproduced when the test is not significant;\n    not reproduced when it is. The percentages and p are reported either way. Table 1's 11.2%\n    is 4 of 36 (11.1%) as printed.\n  depends_on:\n  - table1-bmi-groups\n- id: vat-by-bmi-group\n  statement: VAT depth rose across the three BMI groups (means 37.0, 44.0 and 53.1 mm), each\n    group differing from the others.\n  source: Table 1, row VAT and the percentile rows\n  inferred: Read from Table 1 (means, SDs, percentiles, P < 0.01 and the letters a, b, c); the\n    Results text states only the two-group comparison (claim vat-obese-nonobese).\n  statistics:\n  - about: across the three BMI groups\n    p: 0.01\n    p_relation: \"<\"\n    n: 53, 36 and 44 women\n  expected:\n  - quantity: mean VAT, BMI below 25.0\n    value: 37.0\n    tolerance: 3.7\n    unit: mm\n  - quantity: mean VAT, BMI 25.0 to 30.0\n    value: 44.0\n    tolerance: 4.4\n    unit: mm\n  - quantity: mean VAT, BMI 30 or above\n    value: 53.1\n    tolerance: 5.31\n    unit: mm\n  - quantity: VAT 25th percentile, BMI below 25.0\n    value: 28.3\n    tolerance: 2.83\n    unit: mm\n  - quantity: VAT 50th percentile, BMI below 25.0\n    value: 36.7\n    tolerance: 3.67\n    unit: mm\n  - quantity: VAT 75th percentile, BMI below 25.0\n    value: 46.3\n    tolerance: 4.63\n    unit: mm\n  - quantity: VAT 25th percentile, BMI 25.0 to 30.0\n    value: 36.3\n    tolerance: 3.63\n    unit: mm\n  - quantity: VAT 50th percentile, BMI 25.0 to 30.0\n    value: 42.9\n    tolerance: 4.29\n    unit: mm\n  - quantity: VAT 75th percentile, BMI 25.0 to 30.0\n    value: 53.0\n    tolerance: 5.3\n    unit: mm\n  - quantity: VAT 25th percentile, BMI 30 or above\n    value: 40.3\n    tolerance: 4.03\n    unit: mm\n  - quantity: VAT 50th percentile, BMI 30 or above\n    value: 50.4\n    tolerance: 5.04\n    unit: mm\n  - quantity: VAT 75th percentile, BMI 30 or above\n    value: 62.9\n    tolerance: 6.29\n    unit: mm\n  criterion: Groups under both readings of O1, percentiles as in O7. The overall test and the\n    pairwise letters under the readings of O4. Reproduced when, under one reading, the means\n    and percentiles are within tolerance, the overall test gives p < 0.01, and all three pairs\n    differ at p < 0.05. Partially reproduced when the values and the overall test hold but not\n    every pair differs.\n  depends_on:\n  - table1-bmi-groups\n- id: vat-obese-nonobese\n  statement: VAT was larger in obese women (mean 5.3 cm) than in non-obese women (4.0 cm),\n    p < 0.001.\n  source: Results, paragraph 2\n  quote: VAT measured by the Armellini´s technique was significantly different between the\n    non-obese ( m = 4.0 cm) and obese ( m = 5.3 cm) groups (p < 0.001).\n  statistics:\n  - test: Student's t-test\n    p: 0.001\n    p_relation: \"<\"\n    n: 89 non-obese and 44 obese women\n  expected:\n  - quantity: mean VAT, non-obese\n    value: 40\n    tolerance: 4\n    unit: mm\n  - quantity: mean VAT, obese\n    value: 53\n    tolerance: 5.3\n    unit: mm\n  criterion: Non-obese against obese under both readings of O1; Student's t-test, as Methods 2.3\n    name it for means (M3; Welch's t-test and Mann-Whitney shown as variants). Reproduced when,\n    under one reading, both means are within tolerance and p < 0.001. Partially reproduced\n    when the means hold and 0.001 <= p < 0.05. The test is named here from Methods 2.3; the\n    Results do not name it.\n- id: vat-gdm\n  statement: Women who developed gestational diabetes had larger VAT at inclusion (mean 55.4,\n    SD 11.4 mm) than those who did not (42.5, SD 11.4 mm), a significant difference.\n  source: Results, paragraph 2\n  quote: Regarding the diabetes outcome, the authors found significantly different VAT means\n    between pregnant women with diabetes (VAT = 55.4 ±11.4mm) and non-diabetic (VAT =\n    42.5±11.4mm).\n  expected:\n  - quantity: mean VAT, GDM\n    value: 55.4\n    tolerance: 5.54\n    unit: mm\n  - quantity: SD of VAT, GDM\n    value: 11.4\n    tolerance: 1.14\n    unit: mm\n  - quantity: mean VAT, no GDM\n    value: 42.5\n    tolerance: 4.25\n    unit: mm\n  - quantity: SD of VAT, no GDM\n    value: 11.4\n    tolerance: 1.14\n    unit: mm\n  criterion: The paper gives no p and does not name the test. Student's t-test, as Methods 2.3\n    name it for comparing means of two groups (M3), at p < 0.05; Welch's t-test and Mann-Whitney\n    shown as variants. Reproduced when the four values are within tolerance and the t-test\n    gives p < 0.05.\n  depends_on:\n  - gdm-incidence\n- id: roc-optimum-45\n  statement: On the ROC curve of VAT for GDM over the whole sample, the optimal cut-off was 45 mm.\n  source: Results, paragraph 3; Methods 2.3, paragraph 2\n  quote: 45 mm, which was the optimal point of the ROC curve to discriminate high GDM risk in the\n    sample as a whole\n  expected:\n  - quantity: optimal VAT cut-off\n    value: 45\n    tolerance: 4.5\n    unit: mm\n  criterion: ROC of VAT against GDM over the 133 women (M4), the optimal point under both\n    readings of O5. Reproduced when, under one reading, the optimal cut-off is within tolerance.\n    The area under the curve is reported; the paper gives none.\n  depends_on:\n  - gdm-incidence\n- id: total-45-or\n  statement: Over the whole sample, VAT at or above 45 mm predicted GDM with a crude odds ratio of\n    13.4 (95% CI 2.9 to 61.1) and an odds ratio of 8.9 (1.9 to 42.2) adjusted for maternal age\n    and pre-gravid BMI, both significant.\n  source: Results, paragraph 4; Table 2, Total sample, VAT 45mm\n  quote: In the sample of 133 pregnant women ( Table 2 ), the 45mm threshold was better to\n    discriminate GDM risk, with significant crude and adjusted odds ratios of 13.4 (95%CI\n    2.9–61.1) and 8.9 (95%CI 1.9–42.2) respectively.\n  statistics:\n  - about: crude OR\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 2.9\n      high: 61.1\n    n: 133 women\n  - about: OR adjusted for maternal age and pre-gravid BMI\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 1.9\n      high: 42.2\n    n: 133 women\n  expected:\n  - quantity: crude OR, VAT 45 mm, total sample\n    value: 13.4\n    tolerance: 10.5\n  - quantity: adjusted OR, VAT 45 mm, total sample\n    value: 8.9\n    tolerance: 7.0\n  criterion: Logistic regression of GDM on VAT dichotomised at 45 mm (M5), direction under both\n    readings of O2; the adjusted model adds age and pre-gravid BMI under the readings of O3.\n    Reproduced when, under one reading, both ORs lie inside the paper's 95% CIs and both\n    computed CIs exclude 1. The 2 by 2 counts are reported (the paper's imply 16 of 59\n    VAT-positive and 2 of 74 VAT-negative women with GDM).\n  depends_on:\n  - gdm-incidence\n- id: threshold-45-better-than-47\n  statement: Over the whole sample the 45 mm threshold discriminated GDM risk better than the 47 mm\n    threshold from earlier studies, whose crude and adjusted odds ratios were 6.8 (2.1 to 22.1)\n    and 3.8 (1.1 to 13.5).\n  source: Results, paragraphs 3 and 4; Table 2, Total sample\n  quote: the 45mm threshold was better to discriminate GDM risk\n  statistics:\n  - about: crude OR, VAT 47 mm\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 2.1\n      high: 22.1\n    n: 133 women\n  - about: OR adjusted for maternal age and pre-gravid BMI, VAT 47 mm\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 1.1\n      high: 13.5\n    n: 133 women\n  expected:\n  - quantity: crude OR, VAT 47 mm, total sample\n    value: 6.8\n    tolerance: 4.7\n  - quantity: adjusted OR, VAT 47 mm, total sample\n    value: 3.8\n    tolerance: 2.7\n  criterion: As total-45-or, at 47 mm (M5, O2, O3). The paper does not say what \"better\" means.\n    Readings (a) the crude and the adjusted OR are both larger at 45 mm than at 47 mm; (b)\n    sensitivity and negative predictive value are both higher at 45 mm (Table 2 gives 88.9\n    against 77.8, and 97.3 against 94.0; accuracy is higher at 47 mm, 67.7 against 66.2).\n    Reproduced when the 47 mm ORs lie inside the paper's CIs and, under one reading, 45 mm is\n    better.\n  depends_on:\n  - total-45-or\n- id: accuracy-45\n  statement: The 45 mm threshold predicted GDM with 66% accuracy in the whole sample and 72% in\n    non-obese women.\n  source: Results, paragraph 4; Table 2, column Acu.\n  quote: The 45mm VAT threshold had 66% accuracy in predicting GDM in the sample as a whole and\n    72% among non-obese pre-gravid women.\n  expected:\n  - quantity: accuracy, VAT 45 mm, total sample\n    value: 66.2\n    tolerance: 6.62\n    unit: percent\n  - quantity: accuracy, VAT 45 mm, non-obese\n    value: 71.9\n    tolerance: 7.19\n    unit: percent\n  criterion: Accuracy as (true positives + true negatives) / all (M6), threshold direction under\n    both readings of O2, non-obese under both readings of O1. Reproduced when, under one\n    reading, both are within tolerance.\n  depends_on:\n  - gdm-incidence\n- id: table2-total-performance\n  statement: Over the whole sample, VAT at 45 mm had sensitivity 88.9%, specificity 62.6%,\n    positive predictive value 27.1% and negative predictive value 97.3%; at 47 mm, 77.8%, 66.1%,\n    26.9% and 94.0%, with accuracy 67.7%.\n  source: Table 2, Total sample\n  inferred: Numbers from Table 2 only; the Results text quotes only the accuracy at 45 mm.\n  expected:\n  - quantity: sensitivity, VAT 45 mm\n    value: 88.9\n    tolerance: 8.89\n    unit: percent\n  - quantity: specificity, VAT 45 mm\n    value: 62.6\n    tolerance: 6.26\n    unit: percent\n  - quantity: PPV, VAT 45 mm\n    value: 27.1\n    tolerance: 2.71\n    unit: percent\n  - quantity: NPV, VAT 45 mm\n    value: 97.3\n    tolerance: 9.73\n    unit: percent\n  - quantity: sensitivity, VAT 47 mm\n    value: 77.8\n    tolerance: 7.78\n    unit: percent\n  - quantity: specificity, VAT 47 mm\n    value: 66.1\n    tolerance: 6.61\n    unit: percent\n  - quantity: PPV, VAT 47 mm\n    value: 26.9\n    tolerance: 2.69\n    unit: percent\n  - quantity: NPV, VAT 47 mm\n    value: 94.0\n    tolerance: 9.4\n    unit: percent\n  - quantity: accuracy, VAT 47 mm\n    value: 67.7\n    tolerance: 6.77\n    unit: percent\n  criterion: M6, threshold direction under both readings of O2. Reproduced when, under one\n    reading, all values are within tolerance. The 47 mm row is not consistent with whole\n    counts in the paper (sensitivity 14 of 18 and specificity 76 of 115 give PPV 26.4 and NPV\n    95.0); the counts found are reported.\n  depends_on:\n  - gdm-incidence\n- id: nonobese-45-or\n  statement: In women not obese before pregnancy, VAT at 45 mm predicted GDM with a crude odds\n    ratio of 16.6 (95% CI 1.9 to 142.6) and an age-adjusted odds ratio of 14.4 (1.7 to 125.7).\n  source: Results, paragraph 4; Table 2, Pre-gravid Non-obese, VAT 45mm\n  quote: A similar result was obtained among pre-gravid non-obese women, with crude and adjusted\n    odds ratios of 16.6 (95%CI 1.9–142.6) and 14.4 (95%CI 1.7–125.7) respectively.\n  statistics:\n  - about: crude OR\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 1.9\n      high: 142.6\n    n: 89 non-obese women\n  - about: OR adjusted for maternal age\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 1.7\n      high: 125.7\n    n: 89 non-obese women\n  expected:\n  - quantity: crude OR, VAT 45 mm, non-obese\n    value: 16.6\n    tolerance: 14.7\n  - quantity: age-adjusted OR, VAT 45 mm, non-obese\n    value: 14.4\n    tolerance: 12.7\n  criterion: As total-45-or within the non-obese women (O1 readings), the adjusted model with\n    maternal age only (Table 2 footnote *). Reproduced when, under one reading of O1 and O2,\n    both ORs lie inside the paper's CIs and both computed CIs exclude 1. The 2 by 2 counts are\n    reported (the paper's imply 7 of 31 VAT-positive and 1 of 58 VAT-negative women with GDM).\n  depends_on:\n  - table1-bmi-groups\n- id: nonobese-47-or\n  statement: In non-obese women, VAT at 47 mm gave a significant crude odds ratio of 5.0 (95% CI\n    1.1 to 22.8), but the age-adjusted odds ratio of 4.0 (0.8 to 19.4) was not significant.\n  source: Table 2, Pre-gravid Non-obese, VAT 47mm\n  inferred: Numbers from Table 2 only; no sentence states them. Significance is read from\n    whether the interval includes 1.\n  statistics:\n  - about: crude OR\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 1.1\n      high: 22.8\n    n: 89 non-obese women\n  - about: OR adjusted for maternal age\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 0.8\n      high: 19.4\n    n: 89 non-obese women\n  expected:\n  - quantity: crude OR, VAT 47 mm, non-obese\n    value: 5.0\n    tolerance: 3.9\n  - quantity: age-adjusted OR, VAT 47 mm, non-obese\n    value: 4.0\n    tolerance: 3.2\n  criterion: As nonobese-45-or, at 47 mm. Reproduced when, under one reading of O1 and O2, both\n    ORs lie inside the paper's CIs, the crude CI excludes 1 and the adjusted CI includes 1.\n    Partially reproduced when both ORs lie inside the CIs but the significance pattern differs.\n  depends_on:\n  - table1-bmi-groups\n- id: table2-nonobese-performance\n  statement: In non-obese women, VAT at 45 mm had sensitivity 87.5%, specificity 70.4%, positive\n    predictive value 22.5% and negative predictive value 98.3%; at 47 mm, 62.5%, 75.0%, 20.0%,\n    95.2% and accuracy 73.9%.\n  source: Table 2, Pre-gravid Non-obese; Discussion, paragraph 5\n  quote: Second, pre-pregnant women with non-obese BMI who are at risk for GDM can be detected\n    using VAT above 45mm with a sensitivity of 88%.\n  expected:\n  - quantity: sensitivity, VAT 45 mm, non-obese\n    value: 87.5\n    tolerance: 8.75\n    unit: percent\n  - quantity: specificity, VAT 45 mm, non-obese\n    value: 70.4\n    tolerance: 7.04\n    unit: percent\n  - quantity: PPV, VAT 45 mm, non-obese\n    value: 22.5\n    tolerance: 2.25\n    unit: percent\n  - quantity: NPV, VAT 45 mm, non-obese\n    value: 98.3\n    tolerance: 9.83\n    unit: percent\n  - quantity: sensitivity, VAT 47 mm, non-obese\n    value: 62.5\n    tolerance: 6.25\n    unit: percent\n  - quantity: specificity, VAT 47 mm, non-obese\n    value: 75.0\n    tolerance: 7.5\n    unit: percent\n  - quantity: PPV, VAT 47 mm, non-obese\n    value: 20.0\n    tolerance: 2.0\n    unit: percent\n  - quantity: NPV, VAT 47 mm, non-obese\n    value: 95.2\n    tolerance: 9.52\n    unit: percent\n  - quantity: accuracy, VAT 47 mm, non-obese\n    value: 73.9\n    tolerance: 7.39\n    unit: percent\n  criterion: M6 within the non-obese women, under the readings of O1 and O2. Reproduced when,\n    under one reading, all values are within tolerance.\n  depends_on:\n  - table1-bmi-groups\n- id: obese-not-significant\n  statement: In women obese before pregnancy, neither the 45 mm nor the 47 mm threshold\n    significantly predicted GDM (crude odds ratios 7.1 and 7.0, age-adjusted 6.1 and 5.8, all\n    intervals including 1).\n  source: Results, paragraph 4; Table 2, Pre-gravid Obese\n  quote: In pre-gravid obese women, neither the 45mm nor the 47mm VAT threshold was significantly\n    able to predict GDM risk.\n  statistics:\n  - about: crude OR, VAT 47 mm\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 0.8\n      high: 62.0\n    n: 44 obese women\n  - about: OR adjusted for maternal age, VAT 47 mm\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 0.6\n      high: 54.1\n    n: 44 obese women\n  - about: crude OR, VAT 45 mm\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 0.8\n      high: 62.5\n    n: 44 obese women\n  - about: OR adjusted for maternal age, VAT 45 mm\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 0.7\n      high: 55.3\n    n: 44 obese women\n  expected:\n  - quantity: crude OR, VAT 47 mm, obese\n    value: 7.0\n    tolerance: 6.2\n  - quantity: age-adjusted OR, VAT 47 mm, obese\n    value: 5.8\n    tolerance: 5.2\n  - quantity: crude OR, VAT 45 mm, obese\n    value: 7.1\n    tolerance: 6.3\n  - quantity: age-adjusted OR, VAT 45 mm, obese\n    value: 6.1\n    tolerance: 5.4\n  criterion: A claim of absence, judged on the paper's test, logistic regression within the\n    obese women (M5) with the 95% CI of the OR, crude and adjusted for maternal age (Table 2\n    footnote *). Obese under reading (a) of O1, Methods 2.3's BMI >= 30, and VAT-positive under\n    reading (a) of O2 (VAT >= threshold); the other readings shown as variants. Reproduced when\n    all four CIs include 1; not reproduced when any excludes 1. The four ORs, their CIs and the\n    2 by 2 counts are reported either way.\n  depends_on:\n  - table1-bmi-groups\n- id: table2-obese-performance\n  statement: In obese women, VAT at 45 mm had sensitivity 90.0%, specificity 44.1%, positive\n    predictive value 32.1%, negative predictive value 93.8% (about 94%) and accuracy 54.5%; at\n    47 mm, 90.0%, 43.8%, 33.3%, 93.3% and 54.8%.\n  source: Table 2, Pre-gravid Obese; Discussion, paragraph 5\n  quote: Third, among obese women, a VAT<45 mm can suggest a group with low risk of GDM, with a\n    negative predictive value of 94%.\n  expected:\n  - quantity: sensitivity, VAT 45 mm, obese\n    value: 90.0\n    tolerance: 9.0\n    unit: percent\n  - quantity: specificity, VAT 45 mm, obese\n    value: 44.1\n    tolerance: 4.41\n    unit: percent\n  - quantity: PPV, VAT 45 mm, obese\n    value: 32.1\n    tolerance: 3.21\n    unit: percent\n  - quantity: NPV, VAT 45 mm, obese\n    value: 93.8\n    tolerance: 9.38\n    unit: percent\n  - quantity: accuracy, VAT 45 mm, obese\n    value: 54.5\n    tolerance: 5.45\n    unit: percent\n  - quantity: sensitivity, VAT 47 mm, obese\n    value: 90.0\n    tolerance: 9.0\n    unit: percent\n  - quantity: specificity, VAT 47 mm, obese\n    value: 43.8\n    tolerance: 4.38\n    unit: percent\n  - quantity: PPV, VAT 47 mm, obese\n    value: 33.3\n    tolerance: 3.33\n    unit: percent\n  - quantity: NPV, VAT 47 mm, obese\n    value: 93.3\n    tolerance: 9.33\n    unit: percent\n  - quantity: accuracy, VAT 47 mm, obese\n    value: 54.8\n    tolerance: 5.48\n    unit: percent\n  criterion: M6 within the obese women, under the readings of O1 and O2. Reproduced when, under\n    one reading, all values are within tolerance. The 47 mm row is not consistent with 44\n    women in the paper (accuracy 54.8% is not a whole count of 44); the counts found are\n    reported.\n  depends_on:\n  - table1-bmi-groups\n- id: bmi-or\n  statement: Pre-gravid obesity (BMI above 30.1) gave a crude odds ratio for GDM of 3.0 (95% CI\n    1.1 to 8.2), which lost significance after adjusting for maternal age (2.7, 0.96 to 7.5),\n    with sensitivity 55.6%, specificity 70.4%, positive predictive value 22.7%, negative\n    predictive value 91.0% and accuracy 68.4%.\n  source: Table 2, row Pre-gravid BMI > 30.1 kg/m2\n  inferred: Numbers from Table 2 only; no sentence of the Results states them. Significance is\n    read from whether the interval includes 1.\n  statistics:\n  - about: crude OR\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 1.1\n      high: 8.2\n    n: 133 women\n  - about: OR adjusted for maternal age\n    test: binary logistic regression\n    ci:\n      level: 0.95\n      low: 0.96\n      high: 7.5\n    n: 133 women\n  expected:\n  - quantity: crude OR, pre-gravid obesity\n    value: 3.0\n    tolerance: 1.9\n  - quantity: age-adjusted OR, pre-gravid obesity\n    value: 2.7\n    tolerance: 1.74\n  - quantity: sensitivity, pre-gravid obesity\n    value: 55.6\n    tolerance: 5.56\n    unit: percent\n  - quantity: specificity, pre-gravid obesity\n    value: 70.4\n    tolerance: 7.04\n    unit: percent\n  - quantity: PPV, pre-gravid obesity\n    value: 22.7\n    tolerance: 2.27\n    unit: percent\n  - quantity: NPV, pre-gravid obesity\n    value: 91.0\n    tolerance: 9.1\n    unit: percent\n  - quantity: accuracy, pre-gravid obesity\n    value: 68.4\n    tolerance: 6.84\n    unit: percent\n  criterion: Logistic regression of GDM on obese yes or no (M5), crude and adjusted for maternal\n    age (Table 2 footnote *), and M6, with obesity under both readings of O1. Reproduced when,\n    under one reading, both ORs lie inside the paper's CIs, the crude CI excludes 1, the\n    adjusted CI includes 1, and the five percentages are within tolerance. Partially reproduced\n    when the values hold but the significance pattern differs.\n  depends_on:\n  - table1-bmi-groups\n- id: vat-vs-bmi\n  statement: VAT at 45 mm performed better than pre-gravid BMI as a screen for GDM, with higher\n    sensitivity (89% against 55%), higher positive and negative predictive values, and similar\n    accuracy and specificity.\n  source: Discussion, paragraph 5; Table 2, Total sample VAT 45mm and Pre-gravid BMI rows\n  quote: Finally, the use of the ultrasound screening method was superior to the pre-gravid BMI,\n    with similar accuracy and specificity, but higher sensitivity, as well as positive and\n    negative predictive values.\n  expected:\n  - quantity: sensitivity, VAT 45 mm\n    value: 88.9\n    tolerance: 8.89\n    unit: percent\n  - quantity: sensitivity, pre-gravid obesity\n    value: 55.6\n    tolerance: 5.56\n    unit: percent\n  criterion: From the values of table2-total-performance and bmi-or (M6, O1, O2). The paper\n    does not say what \"similar\" means; it calls similar its own gaps of 2.2 points in accuracy\n    (66.2 against 68.4) and 7.8 points in specificity (62.6 against 70.4). Reproduced when,\n    under one reading, sensitivity, PPV and NPV are higher for VAT at 45 mm than for obesity,\n    and the absolute gaps in accuracy and specificity are no larger than the paper's widened by\n    10% (2.4 and 8.6 points). No test compares the two screens in the paper; none is run.\n  depends_on:\n  - table2-total-performance\n  - bmi-or\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/rocha-2020.yaml paper/10.1371-journal.pone.0232155.txt; python -c "
import yaml,json,jsonschema
d=yaml.safe_load(open('claims/rocha-2020.yaml'))
jsonschema.validate(d,json.load(open('schemas/claims.schema.json')))
c=d['claims'];print(len(c),sum('quote' in x for x in c),sum('statistics' in x for x in c),sum('criterion' in x for x in c))"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/rocha-2020.yaml; git status --short
```

```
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
?? claims/rocha-2020.yaml
?? scripts
```

**Agent**

I wrote `claims/rocha-2020.yaml`. The quote checker reports 26 claims, 19 quotes and 0 problems, and the file passes `schemas/claims.schema.json`. Nothing was committed.

**What I read**
- **Text:** the version of record from Europe PMC (PMC7192370, open access), in `paper/10.1371-journal.pone.0232155.txt`. That covers the Methods, Results, Tables 1 and 2 with their footnotes, the Fig 1 legend and the Discussion.
- **Supplement:** there is none; the text cites none.
- **PDF:** none was supplied. I didn't need it: the tables come through readably in the text, and Fig 1 only illustrates the measurement method.
- **Code:** the paper links none. The analysis was run in SPSS 23.

**Claims**
- 26 claims in total. 19 have quotes and 7 are marked `inferred`, being read only from Table 1 or Table 2.
- 14 claims carry statistics, 38 values in all (p-values and 95% CIs of the odds ratios).
- 25 have a criterion. The one without, `gdm-incidence`, is settled by its expected values alone.
- All claims use the dataset alone, with no outside data. They cover the cohort size, the Table 1 group comparisons, VAT by BMI group and by GDM status, the 45 mm ROC optimum, the crude and adjusted odds ratios at 45 and 47 mm in the whole sample and the obese and non-obese subgroups, the Table 2 sensitivity, specificity, predictive values and accuracy, the BMI odds ratio, and the Discussion's claim that VAT beats BMI as a screen.
- Odds ratios count as matched when they fall inside the paper's 95% CI. The written tolerance for each is its distance to the lower bound, so anything within tolerance is inside the CI. Other numbers use 10%. The sample count of 133 uses tolerance 0, because every percentage in both tables implies exactly 133 women.

**Details the paper leaves open, and the readings named**
- **O1, obesity cut:** (a) BMI ≥ 30.0, as in Methods 2.3; (b) BMI > 30.0, equivalent to the "≥30.1" and "> 30.1" printed in the Results and Table 2.
- **O2, threshold direction:** (a) VAT ≥ the threshold; (b) VAT > the threshold, matching the Discussion's "above 45mm".
- **O3, how BMI enters the adjusted whole-sample model:** (a) continuous; (b) obese or not; (c) the three Table 1 groups. Age is entered as a continuous covariate.
- **O4, tests across the three Table 1 groups (not named except Kruskal-Wallis for past pregnancies):** one-way ANOVA or Kruskal-Wallis. For the significance letters, Tukey or Bonferroni pairwise tests, and Dunn's test or pairwise Mann-Whitney for past pregnancies. For claims of no difference I took ANOVA as the paper's test; that is an assumption.
- **O5, how the ROC optimum was chosen:** (a) maximum Youden index; (b) the point closest to (0,1).
- **O6, missing values:** each analysis uses the women with the variables it needs. The two fasting-glucose means in the text don't match Table 1's.
- **O7, percentile definition:** any standard definition. It cannot change the outcome.
- **"Better" (45 mm vs 47 mm):** (a) larger odds ratios; (b) higher sensitivity and negative predictive value.
- **"Similar" (VAT vs BMI accuracy and specificity):** taken as no larger than the paper's own gaps (2.2 and 7.8 points), widened by 10%.

**Gaps for the author**
- The paper reports no p-value or named test for the VAT difference between women with and without GDM. I used Student's t-test, as Methods 2.3 names it for comparing two means.
- The paper gives no area under the ROC curve.
- The Table 2 rows at 47 mm, in the whole sample and the obese group, don't correspond to whole-number counts. The criteria ask the author to report the counts found.
- Ethnicity is not in the PhysioNet dataset description. The claims that use it say to report that part as not testable if the dataset lacks it.

## End of run

16 turns, 5 minutes, $1.41 at API prices, result: success.
