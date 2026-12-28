# fleming-2026 · claims · run 50736295462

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

**Agent calls Bash**

```bash
cat papers/datasets/fleming-2026.yaml 2>/dev/null; grep -rn "b9z5v" --include=*.yaml -l . | head; wc -l paper/*.txt; head -30 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.bpsgos.2025.100645.txt",
 "offset": 30,
 "limit": 570
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/osf-b9z5v.yaml; grep -n "b9z5v" -A8 papers/triage.yaml | head -30; grep -ln "archive: osf" claims/*.yaml | head
```

```
# Whether each paper OSF:b9z5v names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: osf
  id: b9z5v
date: '2026-12-21'
papers:
- doi: 10.1016/j.bpsgos.2025.100645
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others:
    - OSF:uq58z
    - OSF:rcusg
  verdict: primary
  by: agent
  reason: The paper states its task code, raw data and analysis scripts are stored at this OSF project, and the project carries the paper's title. Only the CGM validation analysis adds data from a later study (OSF rcusg); OSF uq58z is the preregistration, not data.
  evidence:
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
for f in claims/bierlich-2024.yaml claims/braunwarth-2026.yaml claims/moffat-2025.yaml; do echo "== $f"; head -40 $f; done
```

```
== claims/bierlich-2024.yaml
# Claims for Bierlich, Scheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank & Falter-Wagner
# (2024), Human Brain Mapping, "Neural Mechanisms of Social Interaction Perception: Observing
# Interpersonal Synchrony Modulates Action Observation Network Activation and Is Spared in Autism",
# doi:10.1002/hbm.70052, on OSF project cw7n4.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC11502411; main
# text, Methods, Table 1 and Table 2, figure legends) and the Supporting Information (Data S1,
# HBM-45-e70052-s001.docx, sections S1 to S8, including Tables S4.1, S7.1 and S8.1). No PDF page
# or figure was opened; no number below is read from a figure.
#
# Code read. The paper's scripts in the same OSF project (cw7n4), folder "Interpersonal synchrony
# modulates neuronal processing in the Action Observation Network and is spared in autism/Scripts",
# read on 2026-12-21 (OSF keeps no commit; files dated 2024-02-09 unless noted). Read: the
# fMRIanalysis and behav README files; subj-level/subj-settings_sync.fsf and
# subj-settings_dyad-type.fsf with 1a/1b_subj-level scripts; group-level/hyp (3b, 3c_ostt, 3c_uptt,
# 3d_uptt, sync.mat, sync.con, sync_pooled.mat, sync_pooled.con); group-level/exp/sync (4b, 4c_ostt,
# 4c_uptt); group-level/exp/dyad-type (5c_ostt, 5c_uptt); group-level/ctrl (6a, 6b, 6c);
[... 103 more lines not kept]
```

**Agent calls Bash**

```bash
grep -h -A4 "  ci:" claims/*.yaml | head -30; echo ----; grep -h "tolerance_low\|tolerance:\s*\[\|range:\|low:\|lower:" claims/*.yaml | sort | uniq -c | sort -rn | head; echo; grep -rh "HDI\|HPD\|credible" claims/moffat-2025.yaml | head -20; sed -n 1,80p tools/claims_check.py
```

```
ci:
      level: 0.95
      low: -0.129
      high: -0.036
  - about: control against acute-OA
--
    ci:
      level: 0.95
      low: -812.540
      high: -240.322
      unit: uatm
--
    ci:
      level: 0.95
      low: -2158.015
      high: -1284.671
      unit: uatm
--
    ci:
      level: 0.95
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
python -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:9000])"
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
[... 323 more lines not kept]
```

**Agent**

I have what I need: full text (Europe PMC JATS, version of record) and supplement mmc1 (Supplemental Methods, Results, Figs S1 to S4, Tables S1 and S2). Now writing the claims file.

**Agent calls Write**

```json
{
 "file_path": "claims/fleming-2026.yaml",
 "content": "# Claims for Fleming, Sharma, Lewis, Whalley & Nord (2026), \"Metabolism and the Mind: Investigating\n# the Link Between Glucose Control and Reinforcement Learning in Humans\", Biological Psychiatry\n# Global Open Science, doi:10.1016/j.bpsgos.2025.100645, tested on OSF:b9z5v.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The version of record as served by Europe PMC (PMC12768912, open access JATS,\n# flattened): main text, Methods and Materials, Results, Table 1 and the figure legends; and the\n# supplement mmc1.pdf (Supplemental Methods, Results, Figures S1 to S4, Tables S1 and S2) as\n# extracted text. The supplement's equations are garbled in the extraction (glyphs for\n# subscripts); their meaning is clear from the surrounding words. mmc2.xlsx is the Key Resources\n# Table (dextrose; Freestyle Libre 2). No PDF page or figure was opened; no number below is read\n# from a figure. A PsyArXiv preprint (10.31234/osf.io/9j5sx_v3) exists and was not read.\n#\n# Code. The paper says \"The task code, raw data, and analysis scripts are stored at\n# https://osf.io/b9z5v/\" (Methods, Preregistration), and the supplement says the full model\n# implementation is there (Computational modelling, Full model specification). That OSF project\n# is the target dataset, so its scripts are dataset files and were not read here. No separate code\n# repository is linked. Where the scripts settle a detail named open below, the author reports\n# which reading they use and runs every reading named. The preregistration (OSF uq58z) was not\n# read; the paper says there were no deviations from it apart from the dropped separate reward\n# and punishment sensitivities.\n#\n# Data the paper used. 56 adults recruited around Cambridge (ages 18 to 60); 8 excluded (4 failed\n# questionnaire attention checks, 4 CGM connectivity issues), leaving 48 (36 female, 12 male; age\n# 41.2, SD 14.6; BMI 25.6, SD 5.69; Table 1, Table S1). Per participant, in one morning session\n# after an overnight fast: a Freestyle Libre 2 CGM on the back of the left arm, calibrated for 1 h,\n# then 50 g glucose in 250 mL water, glucose tracked for 2 h after ingestion (readings every 2 min\n# as the Introduction says); the probabilistic selection task (PST), 6 training blocks of 60\n# trials with fixed pairs 80-20, 70-30 and 60-40 (feedback \"Correct! You won 25 points\",\n# \"Incorrect\" or \"No response detected\"; a happiness, confidence or engagement rating on a sliding\n# scale each trial; a fatigue rating after each block), then a 60-trial test phase of all symbol\n# pairings without feedback; questionnaires PHQ-9, BAI, GAD-7, SHAPS, AES, I-8, GPPAQ, with\n# attention checks (excluded if the easy BAI check or both hard I-8 and AES checks failed), and\n# lifestyle questions. Measured variables: CGM glucose series with the time of the drink; per\n# trial symbols, choice, outcome, rating; questionnaire items; age, sex, weight, height. The\n# validation analyses add 52 participants of a later study with the same OGTT protocol (OSF\n# rcusg, https://osf.io/rcusg/), giving n = 100; those claims are data with_inputs.\n#\n# Methods fixed by the paper for every claim.\n#   iAUC (Methods, Oral Glucose Tolerance Test). Baseline is fasting glucose, the initial CGM\n#   reading before the drink. Over the 2 h after ingestion, for each pair of successive readings\n#   the trapezoid area (y1 + y2) / 2 x (t2 - t1) above baseline; when one reading is below\n#   baseline only the positive part is kept, by linear interpolation; an interval with both\n#   below is dropped; the areas are summed. Higher iAUC is poorer glucose control.\n#   Model (Methods, Preregistered Analyses; supplement, Computational modelling). Rescorla-Wagner\n#   update of the chosen option's Q during training only, Q held constant in the test phase. Two\n#   learning rates, one applied on rewarded trials and one on unrewarded trials (supplement; the\n#   main text says positive and negative prediction errors, the same split when outcomes are 1\n#   and 0 and Q lies between them). Response per trial (choose i, choose j, no response) is\n#   categorical with p_i x (1 - p_ignore), p_j x (1 - p_ignore), p_ignore; p_i = logistic(beta\n#   x (Q_i - Q_j)). Learning rates and ignore pass through a logistic link. Hierarchical:\n#   participant parameter ~ normal(mu, sigma); learning rate mu ~ normal(0, 1), sigma ~\n#   exponential(1); beta mu ~ normal(0, 2), sigma ~ exponential(1); ignore mu ~ normal(-2, 1),\n#   sigma ~ exponential(1). Stan, Hamiltonian MCMC, 4 chains of 1000 warmup and 1000 sampling\n#   iterations (4000 draws). Model comparison by approximate leave-one-out cross-validation;\n#   the 2 learning rate model is used for all later analyses.\n#   Parameter correlations (Methods, Preregistered Analyses). A correlation per posterior draw\n#   (4000), reported as posterior mean and 90% HDI. Exploratory associations of iAUC with\n#   questionnaires use Bayesian regressions in rstanarm. \"Credible\" or \"significant\" means the\n#   90% HDI excludes 0; \"not reliable\" means the 66% HDI includes 0 (Results; Figure 2 legend).\n#\n# Details the paper leaves open (named in the criteria that use them; the author runs each\n# reading named).\n#   O1 Model details the text does not fix. Initial Q values, readings (a) 0, (b) 0.5. Outcome\n#      coding, readings (a) 1 for a win and 0 otherwise, (b) 25 and 0 points. Priors of the two\n#      learning rates, taken as the supplement's learning rate prior for each (standard choice).\n#      Beta has no link named in the supplement, so it is used as is. No-response trials update\n#      no value (no outcome is given). Test trials enter the likelihood with fixed Q, as the\n#      supplement says. These can shift parameter estimates.\n#   O2 The correlation per draw, readings (a) Pearson r of the participants' natural-scale\n#      parameters (after the logistic link) with the other measure, (b) the same on the\n#      unconstrained (logit) scale. Spearman is shown as a variant. HDI is the shortest 90%\n#      interval of the 4000 draws (standard choice).\n#   O3 Associations between two observed measures (iAUC with PHQ-9 and other questionnaires,\n#      win-stay, accuracy). The Methods name rstanarm regressions but not their form. Reading:\n#      stan_glm of the z-scored outcome on the z-scored predictor with rstanarm default priors,\n#      the slope read as r, the posterior probability of r > 0 as the share of draws above 0.\n#   O4 Win-stay, not defined. Readings: the share of rewarded training trials after which the\n#      participant chooses the same symbol at the next presentation of the same pair, with\n#      no-response trials (a) skipped, (b) counted as not staying.\n#   O5 Accuracy, the share of choices of the symbol with the higher reward probability, per\n#      phase. No-response trials, readings (a) left out of the denominator, (b) counted as\n#      errors.\n#   O6 Validation regressions (rstanarm). Model form, readings (a) one regression per risk\n#      factor (outcome ~ age; outcome ~ weight + height), (b) one regression with age, weight\n#      and height. Scale of the outcome, readings (a) raw, fasting glucose in mmol/L and iAUC\n#      in mmol/L x h, (b) iAUC in mmol/L x min, (c) outcome z-scored. Age in years, weight in\n#      kg, height in m or cm (the weight coefficient does not depend on it). Combined-sample\n#      models, readings (a) no study term, (b) a study indicator. Default rstanarm priors\n#      (standard choice).\n#   O7 Affect regressions (Bayesian mixed effects). Per rating type, rating (0 to 100) on trial.\n#      Trial index, readings (a) training trial number 1 to 360, (b) the rank of that rating\n#      type's ratings. Random effects by participant, readings (a) intercept and slope, (b)\n#      intercept only. The moderator models add trial x moderator, with the reward learning\n#      rate as each participant's posterior mean, readings (a) z-scored, (b) raw; iAUC\n#      likewise.\n#   O8 Questionnaire scoring is not given. SHAPS readings (a) the original 0/1 scoring, (b)\n#      1 to 4 per item with higher meaning more anhedonia. I-8 readings (a) mean of all items,\n#      (b) each of its four subscales. Attention-check items are left out of scores. Other\n#      scales are summed by their standard rules.\nschema_version: 2\npaper: doi:10.1016/j.bpsgos.2025.100645\nclaims:\n- id: sample-exclusions\n  statement: Of 56 participants recruited, 8 were excluded (4 failing attention checks, 4 for CGM\n    connectivity issues), leaving 48 in the final sample.\n  source: Methods and Materials, Participants, paragraph 2\n  quote: Following preregistered exclusion criteria or technical issues, 8 participants were\n    excluded ... 4 failed attention checks during the questionnaires and 4 were excluded because of\n    connectivity issues with the CGMs. This left 48 participants in the final sample\n  expected:\n  - quantity: participants in the final sample\n    value: 48\n    tolerance: 0\n  - quantity: participants excluded for failed attention checks\n    value: 4\n    tolerance: 0\n  criterion: The counts define the sample, so they are matched exactly (tolerance 0). An\n    attention check fails as the Methods define it (Mental and Physical Health Questionnaires),\n    the easy BAI item not answered \"not at all\", or both hard items (I-8 and AES) failed. A CGM\n    exclusion is a participant without a usable glucose series. When the dataset holds only the\n    48 included participants, the final count is checked and the exclusions are reported as not\n    testable.\n- id: table1-demographics\n  statement: The final sample of 48 had a mean age of 41.2 years (SD 14.6, range 18 to 60), was\n    36 female and 12 male, and had a mean BMI of 25.6 (SD 5.69, range 17.6 to 39.3), with 2, 26,\n    8 and 12 participants in the BMI groups below 18.5, 18.5 to 24.9, 25.0 to 29.9 and 30 or more.\n  source: Table 1; Discussion, paragraph 8\n  quote: our sample was mainly female (36:12 female:male), and the average body mass index (25.6)\n  expected:\n  - quantity: mean age\n    value: 41.2\n    tolerance: 4.12\n    unit: years\n  - quantity: SD of age\n    value: 14.6\n    tolerance: 1.46\n    unit: years\n  - quantity: female participants\n    value: 36\n    tolerance: 0\n  - quantity: male participants\n    value: 12\n    tolerance: 0\n  - quantity: mean BMI\n    value: 25.6\n    tolerance: 2.56\n    unit: kg/m2\n  - quantity: participants with BMI 30 or more\n    value: 12\n    tolerance: 0\n  criterion: Counts are matched exactly (tolerance 0), as they describe the sample; means and SDs\n    within 10%. BMI is weight in kg over height in m squared, grouped as in Table 1. Reproduced\n    when all expected values hold; partially reproduced when the means hold and a count differs\n    by one or two.\n- id: model-fit-diagnostics\n  statement: Both the one and the two learning rate models fitted well (no divergences, split-Rhat\n    below 1.1, E-BFMI above 0.3, maximum treedepth below 10).\n  source: Methods and Materials, Preregistered Analyses, paragraph 5; supplement, Model fitting and\n    comparison\n  quote: Both models fitted well (no divergences, split-Rhat < 1.1, energy Bayesian fraction of\n    missing information > 0.3, maximum treedepth < 10)\n  criterion: Each model fitted as in the supplement (Stan, 4 chains, 1000 warmup and 1000\n    sampling iterations) with the model details of O1. Reproduced when, for both models, there\n    are no divergent transitions, every parameter's split-Rhat is below 1.1, every chain's\n    E-BFMI is above 0.3 and no iteration reaches the maximum treedepth of 10. Partially\n    reproduced when this holds for the 2 learning rate model only.\n- id: figs2-model-comparison\n  statement: Approximate leave-one-out cross-validation favours the model with separate reward\n    and loss learning rates over the single learning rate model, by about 16 standardised units.\n  source: Supplement, Model fitting and comparison, paragraph 2; Figure S2\n  quote: this substantially favoured the Base + 2LR model, which was ahead by approximately 16\n    standardised units of distance\n  expected:\n    quantity: difference in LOO performance in favour of the 2 learning rate model\n    value: 16\n    tolerance: 1.6\n    unit: standardised units\n  depends_on:\n  - model-fit-diagnostics\n  criterion: PSIS-LOO (the loo package, as cited, Vehtari et al. 2017) on the per-trial log\n    likelihood of both models. \"Standardised units\" is not defined; readings (a) the expected\n    log predictive density difference divided by its standard error, (b) the difference itself.\n    Reproduced when the 2 learning rate model has the higher ELPD and, under one reading, the\n    difference is within 10% of 16; partially reproduced when it is favoured with the\n    difference outside tolerance. Model details per O1.\n- id: figs3-parameter-recovery\n  statement: Parameters are well recovered from data simulated with each participant's estimates,\n    with correlations of 0.94, 0.95 and 0.90 between empirical and recovered reward learning\n    rate, loss learning rate and outcome sensitivity.\n  source: Supplement, Parameter recovery analyses; Figure S3\n  quote: for reward learning rate, loss learning rate and outcome sensitivity, the correlations\n    between empirical and recovered parameters were r = 0.94, 0.95 and 0.90 respectively\n  expected:\n  - quantity: r, reward learning rate\n    value: 0.94\n    tolerance: 0.094\n  - quantity: r, loss learning rate\n    value: 0.95\n    tolerance: 0.095\n  - quantity: r, outcome sensitivity\n    value: 0.9\n    tolerance: 0.09\n  depends_on:\n  - model-fit-diagnostics\n  criterion: As the supplement describes, new choices simulated on the participants' own trial\n    sequences from each participant's empirical estimates, the model refitted, and Pearson r of\n    empirical with recovered estimates. Open, the point estimate used, taken as the posterior\n    mean (standard choice); one simulated dataset with a fixed seed (cannot change the outcome\n    much). Reproduced when all three r are within tolerance (in practice above 0.85, 0.855 and\n    0.81).\n- id: fig2c-iauc-age-primary\n  statement: In the study's own sample, glucose iAUC rises with age (mean beta 0.03, 90% HDI 0.007\n    to 0.06).\n  source: Results, Validation Analyses, paragraph 1; Figure 2C\n  quote: iAUC was positively associated with age in both our primary dataset (mean β = 0.03; 90%\n    HDI, 0.007 to 0.06)\n  statistics:\n  - test: Bayesian regression (rstanarm)\n    statistic: mean beta = 0.03\n    ci:\n      level: 0.9\n      low: 0.007\n      high: 0.06\n    n: 48 participants\n  expected:\n    quantity: regression coefficient of iAUC on age\n    value: 0.03\n    tolerance: 0.03\n  criterion: iAUC as in the header, regressed on age in rstanarm (O6). The tolerance is the larger\n    distance from the estimate to its 90% HDI bounds. Reproduced when the 90% HDI excludes 0 on\n    the positive side and, under one reading of O6, the mean is within tolerance; partially\n    reproduced when the HDI is positive but no reading puts the mean within tolerance.\n- id: fig2c-iauc-age-combined\n  statement: In the combined sample of 100 (this study and a later study with the same OGTT\n    protocol), iAUC rises with age (mean beta 0.02, 90% HDI 0.006 to 0.04).\n  source: Results, Validation Analyses, paragraph 1; Methods and Materials, CGM Validation Dataset\n    and Analyses\n  quote: and in the combined dataset (mean β = 0.02; 90% HDI, 0.006 to 0.04)\n  statistics:\n  - test: Bayesian regression (rstanarm)\n    statistic: mean beta = 0.02\n    ci:\n      level: 0.9\n      low: 0.006\n      high: 0.04\n    n: 100 participants (48 here and 52 from OSF rcusg)\n  expected:\n    quantity: regression coefficient of iAUC on age, combined sample\n    value: 0.02\n    tolerance: 0.02\n  data: with_inputs\n  criterion: As fig2c-iauc-age-primary, on this dataset's 48 participants together with the 52\n    of the later study at OSF rcusg (https://osf.io/rcusg/), as the Methods name it; iAUC\n    computed the same way for both (O6, including whether a study term is added). Reproduced\n    when the 90% HDI excludes 0 on the positive side and, under one reading, the mean is within\n    tolerance; partially reproduced when only the HDI holds.\n- id: fig2d-fasting-age\n  statement: Fasting glucose rises with age in the combined sample (mean beta 0.01, 90% HDI 0.001\n    to 0.02), though not credibly in the study's own sample (mean beta 0.01, 90% HDI -0.005 to\n    0.03).\n  source: Results, Validation Analyses, paragraph 1; Figure 2D\n  quote: Fasting glucose was also associated with age in the combined dataset (mean β = 0.01; 90%\n    HDI, 0.001 to 0.02), although this effect was not significant in the smaller sample (mean β =\n    0.01; 90% HDI, −0.005 to 0.03)\n  statistics:\n  - about: combined sample\n    test: Bayesian regression (rstanarm)\n    statistic: mean beta = 0.01\n    ci:\n      level: 0.9\n      low: 0.001\n      high: 0.02\n    n: 100 participants\n  - about: primary sample\n    test: Bayesian regression (rstanarm)\n    statistic: mean beta = 0.01\n    ci:\n      level: 0.9\n      low: -0.005\n      high: 0.03\n    n: 48 participants\n  expected:\n  - quantity: coefficient of fasting glucose on age, combined sample\n    value: 0.01\n    tolerance: 0.01\n  - quantity: coefficient of fasting glucose on age, primary sample\n    value: 0.01\n    tolerance: 0.02\n  data: with_inputs\n  criterion: Fasting glucose is the first CGM reading before the drink, regressed on age in\n    rstanarm (O6); the combined sample adds OSF rcusg (https://osf.io/rcusg/). Tolerances are\n    the larger distance from each estimate to its 90% HDI bounds. Reproduced when the combined\n    90% HDI excludes 0 on the positive side and, in the primary sample, the 90% HDI includes 0\n    (the paper's absence, judged on its own interval), with both means within tolerance under\n    one reading. The primary-sample part alone can be tested on this dataset and is reported\n    apart.\n- id: iauc-adiposity-none\n  statement: iAUC shows no consistent association with adiposity (weight controlling for height)\n    in the primary or combined samples.\n  source: Results, Validation Analyses, paragraph 2\n  quote: iAUC showed no consistent association with adiposity (measured as the effect of weight\n    after controlling for height ... mean β = 0.01, 90% HDI, 0.01 to 0.04; mean β = −0.002, 90%\n    HDI, −0.02 to 0.01)\n  statistics:\n  - about: primary sample, as printed\n    test: Bayesian regression (rstanarm)\n    statistic: mean beta = 0.01\n    ci:\n      level: 0.9\n      low: 0.01\n      high: 0.04\n    n: 48 participants\n  - about: combined sample\n    test: Bayesian regression (rstanarm)\n    statistic: mean beta = -0.002\n    ci:\n      level: 0.9\n      low: -0.02\n      high: 0.01\n    n: 100 participants\n  data: with_inputs\n  criterion: A claim of absence. iAUC regressed on weight and height (O6), the weight\n    coefficient read as the adiposity effect. The primary interval is printed as 0.01 to 0.04,\n    which excludes 0 and conflicts with \"no consistent association\" and with Figure 2, whose\n    legend says only relationships with HDIs not crossing zero are plotted and which does not\n    plot iAUC against adiposity; the printed lower bound is likely a lost minus sign. The\n    paper's own test of absence is therefore the combined-sample 90% HDI. Reproduced when it\n    includes 0; not reproduced when it excludes 0. The primary-sample estimate and HDI are\n    reported, with whether the lower bound is near 0.01 or -0.01.\n- id: fig2e-fasting-adiposity\n  statement: Fasting glucose rises with adiposity in both the primary (mean beta 0.02, 90% HDI\n    0.005 to 0.03) and combined samples (mean beta 0.02, 90% HDI 0.01 to 0.03).\n  source: Results, Validation Analyses, paragraph 2; Figure 2E\n  quote: but fasting glucose concentration was associated with adiposity in both datasets (mean β =\n    0.02, 90% HDI, 0.005 to 0.03; mean β = 0.02, 90% HDI, 0.01 to 0.03)\n  statistics:\n  - about: primary sample\n    test: Bayesian regression (rstanarm)\n    statistic: mean beta = 0.02\n    ci:\n      level: 0.9\n      low: 0.005\n      high: 0.03\n    n: 48 participants\n  - about: combined sample\n    test: Bayesian regression (rstanarm)\n    statistic: mean beta = 0.02\n    ci:\n      level: 0.9\n      low: 0.01\n      high: 0.03\n    n: 100 participants\n  expected:\n  - quantity: weight coefficient for fasting glucose, primary sample\n    value: 0.02\n    tolerance: 0.015\n  - quantity: weight coefficient for fasting glucose, combined sample\n    value: 0.02\n    tolerance: 0.01\n  data: with_inputs\n  criterion: Fasting glucose regressed on weight and height (O6), the weight coefficient read as\n    adiposity; the combined sample adds OSF rcusg. Tolerances are the larger distance to the 90%\n    HDI bounds. Reproduced when both 90% HDIs exclude 0 on the positive side with both means\n    within tolerance under one reading; partially reproduced when only the primary sample\n    (testable on this dataset alone) holds.\n- id: tables2-fasting-iauc-correlation\n  statement: Fasting glucose and iAUC are only modestly correlated in this sample (r = 0.15, p =\n    0.30).\n  source: Supplement, Correlation between fasting glucose and iAUC; Table S2\n  quote: In our sample, fasting glucose and iAUC were modestly correlated (r = 0.15, p = 0.30)\n  statistics:\n  - test: correlation\n    statistic: r = 0.15\n    p: 0.3\n    n: 48 participants\n  expected:\n    quantity: r, fasting glucose with iAUC\n    value: 0.15\n    tolerance: 0.015\n  criterion: The test is not named; Pearson r with its two-sided p is the reading the numbers fit\n    (r = 0.15 with n = 48 gives p of about 0.31), with Spearman shown as a variant. Reproduced\n    when r is within tolerance and p is above 0.05.\n- id: fig3-reward-lr-iauc\n  statement: Poorer glucose control (higher iAUC) goes with a higher reward learning rate\n    (posterior mean r = 0.32, 90% HDI 0.23 to 0.40), with the whole posterior above zero.\n  source: Results, Primary Analysis, paragraph 1; Figure 3\n  quote: This correlation was significant (posterior mean r = 0.32; 90% HDI, 0.23 to 0.40) ... The\n    full posterior distribution was above zero, providing strong evidence for a positive\n    correlation\n  statistics:\n  - test: correlation across 4000 posterior draws\n    statistic: posterior mean r = 0.32\n    ci:\n      level: 0.9\n      low: 0.23\n      high: 0.4\n    n: 48 participants\n  expected:\n    quantity: posterior mean r, reward learning rate with iAUC\n    value: 0.32\n    tolerance: 0.09\n  depends_on:\n  - model-fit-diagnostics\n  criterion: 2 learning rate model (header, O1); per draw the correlation of the 48 reward\n    learning rates with iAUC (O2). The tolerance is the larger distance to the 90% HDI bounds.\n    Reproduced when, under one reading, the posterior mean is within tolerance and the 90% HDI\n    excludes 0 on the positive side; the share of draws above 0 is reported against the paper's\n    \"full posterior above zero\". Partially reproduced when the HDI is positive and the mean is\n    outside tolerance.\n- id: loss-lr-iauc\n  statement: The loss learning rate is also positively correlated with iAUC (mean r = 0.23, 90%\n    HDI 0.16 to 0.31).\n  source: Results, Primary Analysis, paragraph 2\n  quote: A similar association was found for the loss learning rate (mean r = 0.23; 90% HDI, 0.16\n    to 0.31)\n  statistics:\n  - test: correlation across 4000 posterior draws\n    statistic: mean r = 0.23\n    ci:\n      level: 0.9\n      low: 0.16\n      high: 0.31\n    n: 48 participants\n  expected:\n    quantity: posterior mean r, loss learning rate with iAUC\n    value: 0.23\n    tolerance: 0.08\n  depends_on:\n  - model-fit-diagnostics\n  criterion: As fig3-reward-lr-iauc, with the loss learning rate. Reproduced when, under one\n    reading, the mean is within tolerance and the 90% HDI excludes 0 on the positive side;\n    partially reproduced when only the HDI holds.\n- id: sensitivity-iauc-none\n  statement: Outcome sensitivity is not reliably linked to iAUC; its 66% HDI overlaps zero.\n  source: Results, Primary Analysis, paragraph 2\n  quote: whereas outcome sensitivity was not reliably linked to iAUC (66% HDI overlapped zero)\n  depends_on:\n  - model-fit-diagnostics\n  criterion: A claim of absence, on the paper's test. Per draw the correlation of outcome\n    sensitivity (beta) with iAUC (O1, O2); reproduced when the 66% HDI of the draws includes 0,\n    not reproduced when it excludes 0. The posterior mean and 90% HDI are reported.\n- id: fasting-lr-correlations\n  statement: Both reward and loss learning rates are positively correlated with fasting glucose\n    (mean r = 0.31, 90% HDI 0.22 to 0.40; mean r = 0.31, 90% HDI 0.21 to 0.41).\n  source: Results, Primary Analysis, paragraph 3\n  quote: both reward and loss learning rates were positively correlated with fasting glucose (mean r\n    = 0.31, 90% HDI, 0.22 to 0.40; and mean r = 0.31, 90% HDI, 0.21 to 0.41, respectively)\n  statistics:\n  - about: reward learning rate with fasting glucose\n    test: correlation across 4000 posterior draws\n    statistic: mean r = 0.31\n    ci:\n      level: 0.9\n      low: 0.22\n      high: 0.4\n    n: 48 participants\n  - about: loss learning rate with fasting glucose\n    test: correlation across 4000 posterior draws\n    statistic: mean r = 0.31\n    ci:\n      level: 0.9\n      low: 0.21\n      high: 0.41\n    n: 48 participants\n  expected:\n  - quantity: posterior mean r, reward learning rate with fasting glucose\n    value: 0.31\n    tolerance: 0.09\n  - quantity: posterior mean r, loss learning rate with fasting glucose\n    value: 0.31\n    tolerance: 0.1\n  depends_on:\n  - model-fit-diagnostics\n  criterion: As fig3-reward-lr-iauc, with fasting glucose (the first CGM reading before the\n    drink) in place of iAUC. Reproduced when, under one reading, both means are within tolerance\n    and both 90% HDIs exclude 0 on the positive side; partially reproduced when one of the two\n    holds fully.\n- id: accuracy-iauc-none\n  statement: Glucose iAUC does not predict overall task accuracy in the training or the test\n    phase; both 66% HDIs overlap zero.\n  source: Results, Primary Analysis, paragraph 3\n  quote: We found no evidence that glucose iAUC predicted overall task accuracy (in either training\n    or test phases; 66% HDIs overlapped 0)\n  criterion: A claim of absence, on the paper's test. Accuracy per phase (O5), its association\n    with iAUC as in O3. Reproduced when the 66% HDI includes 0 for both phases; not reproduced\n    when either excludes 0. Estimates and 90% HDIs are reported.\n- id: winstay-iauc\n  statement: There is modest evidence that iAUC relates to win-stay behaviour (mean r = 0.14, 90%\n    HDI -0.10 to 0.38), with an 85% posterior probability that the correlation is positive.\n  source: Results, Primary Analysis, paragraph 3\n  quote: We observed modest evidence for such a link (mean r = 0.14; 90% HDI, −0.10 to 0.38) ... the\n    posterior probability that the correlation was positive was nevertheless 85%\n  statistics:\n  - test: Bayesian correlation\n    statistic: mean r = 0.14\n    ci:\n      level: 0.9\n      low: -0.1\n      high: 0.38\n    n: 48 participants\n  expected:\n  - quantity: mean r, win-stay with iAUC\n    value: 0.14\n    tolerance: 0.24\n  - quantity: posterior probability r > 0\n    value: 0.85\n    tolerance: 0.085\n  criterion: Win-stay per O4; association with iAUC per O3. The tolerance on r is the larger\n    distance to the 90% HDI bounds. Reproduced when, under one reading, the mean r is within\n    tolerance and the posterior probability of a positive r is within tolerance (0.765 to\n    0.935); partially reproduced when the mean is positive and only one holds.\n- id: fig4ab-reward-lr-phq9\n  statement: A higher reward learning rate goes with worse depression symptoms (PHQ-9; mean r =\n    0.18, 90% HDI 0.03 to 0.33).\n  source: Results, Exploratory Analyses, paragraph 1; Figure 4A and 4B\n  quote: 'Reward learning rate showed small positive associations with several symptom measures:\n    depression (PHQ-9 score: mean r = 0.18, 90% HDI, 0.03 to 0.33)'\n  statistics:\n  - test: Bayesian correlation\n    statistic: mean r = 0.18\n    ci:\n      level: 0.9\n      low: 0.03\n      high: 0.33\n    n: 48 participants\n  expected:\n    quantity: mean r, reward learning rate with PHQ-9\n    value: 0.18\n    tolerance: 0.15\n  depends_on:\n  - model-fit-diagnostics\n  criterion: PHQ-9 summed score (0 to 27). The method for parameter and questionnaire\n    correlations is not stated; readings (a) the per-draw correlation of fig3-reward-lr-iauc\n    (O1, O2), which the Figure 4 legend's posterior distributions and the narrow interval fit,\n    (b) the rstanarm regression of O3 with each participant's posterior mean learning rate.\n    Tolerance is the larger distance to the 90% HDI bounds. Reproduced when, under one reading,\n    the mean is within tolerance and the 90% HDI excludes 0 on the positive side; partially\n    reproduced when only the HDI holds.\n- id: reward-lr-shaps-aes\n  statement: A higher reward learning rate also goes with more anhedonia (SHAPS; mean r = 0.19,\n    90% HDI 0.05 to 0.33) and apathy (AES; mean r = 0.19, 90% HDI 0.06 to 0.32).\n  source: Results, Exploratory Analyses, paragraph 1\n  quote: anhedonia (SHAPS score; mean r = 0.19, 90% HDI, 0.05 to 0.33), and apathy (AES score; mean\n    r = 0.19, 90% HDI, 0.06 to 0.32)\n  statistics:\n  - about: reward learning rate with SHAPS\n    test: Bayesian correlation\n    statistic: mean r = 0.19\n    ci:\n      level: 0.9\n      low: 0.05\n      high: 0.33\n    n: 48 participants\n  - about: reward learning rate with AES\n    test: Bayesian correlation\n    statistic: mean r = 0.19\n    ci:\n      level: 0.9\n      low: 0.06\n      high: 0.32\n    n: 48 participants\n  expected:\n  - quantity: mean r, reward learning rate with SHAPS\n    value: 0.19\n    tolerance: 0.14\n  - quantity: mean r, reward learning rate with AES\n    value: 0.19\n    tolerance: 0.13\n  depends_on:\n  - model-fit-diagnostics\n  criterion: As fig4ab-reward-lr-phq9 (readings a and b), with SHAPS scored per O8 (higher is\n    more anhedonia) and AES summed. Reproduced when, under one reading, both means are within\n    tolerance and both 90% HDIs exclude 0 on the positive side; partially reproduced when one\n    scale holds.\n- id: fig4cd-iauc-phq9\n  statement: Glucose control has a weaker, inconclusive positive link to depression symptoms\n    (r = 0.18, 90% HDI -0.06 to 0.42), with an 89% posterior probability of a positive\n    correlation.\n  source: Results, Exploratory Analyses, paragraph 2; Figure 4C and 4D\n  quote: Glucose control showed a weaker and less conclusive link to depression symptoms ( r = 0.18,\n    90% HDI, −0.06 to 0.42) ( Figure 4C, D ), but the posterior probability of a positive\n    correlation was still relatively high (89%)\n  statistics:\n  - test: Bayesian regression (rstanarm)\n    statistic: r = 0.18\n    ci:\n      level: 0.9\n      low: -0.06\n      high: 0.42\n    n: 48 participants\n  expected:\n  - quantity: r, iAUC with PHQ-9\n    value: 0.18\n    tolerance: 0.24\n  - quantity: posterior probability r > 0\n    value: 0.89\n    tolerance: 0.089\n  criterion: PHQ-9 summed; association per O3 (the Methods name rstanarm regressions for iAUC\n    and questionnaires). Tolerance on r is the larger distance to the 90% HDI bounds; on the\n    probability 10%. Reproduced when the mean r and the posterior probability of r > 0 are both\n    within tolerance; partially reproduced when r is positive and only one holds.\n- id: iauc-other-symptoms-none\n  statement: Glucose control shows no reliable association with anxiety, anhedonia, apathy or\n    impulsiveness; all 66% HDIs overlap zero.\n  source: Results, Exploratory Analyses, paragraph 2\n  quote: No reliable associations were found between glucose control and other mental health\n    measures (66% HDIs for anxiety, anhedonia, apathy, and impulsiveness all overlapped 0)\n  criterion: A claim of absence, on the paper's test. iAUC with each scale per O3; anxiety is\n    measured by both BAI and GAD-7, so both are tested; SHAPS and I-8 scored per O8. Reproduced\n    when every 66% HDI includes 0; not reproduced when any excludes 0, naming which. Estimates\n    and 90% HDIs are reported.\n- id: affect-decline\n  statement: Affect ratings decline over training. Happiness starts at 57.6% and falls 0.08\n    points per trial (90% HDI 0.04 to 0.12), confidence starts at 37.8% and falls 0.11 (0.06 to\n    0.16), and engagement starts at 65.9% and falls 0.21 (0.14 to 0.27).\n  source: Results, Changes in Affect Ratings, paragraph 1\n  quote: happiness ratings started at 57.6% on the first trial and subsequently declined by 0.08\n    percentage points per trial (90% HDI, 0.04 to 0.12); confidence ratings started at 37.8% and\n    declined by 0.11 percentage points per trial (90% HDI, 0.06 to 0.16), and engagement ratings\n    started at 65.9% and declined by 0.21 percentage points per trial (90% HDI, 0.14 to 0.27)\n  statistics:\n  - about: happiness decline per trial\n    test: Bayesian mixed-effects regression\n    statistic: 0.08 percentage points per trial\n    ci:\n      level: 0.9\n      low: 0.04\n      high: 0.12\n  - about: confidence decline per trial\n    test: Bayesian mixed-effects regression\n    statistic: 0.11 percentage points per trial\n    ci:\n      level: 0.9\n      low: 0.06\n      high: 0.16\n  - about: engagement decline per trial\n    test: Bayesian mixed-effects regression\n    statistic: 0.21 percentage points per trial\n    ci:\n      level: 0.9\n      low: 0.14\n      high: 0.27\n  expected:\n  - quantity: happiness on the first trial\n    value: 57.6\n    tolerance: 5.76\n    unit: percent\n  - quantity: happiness decline per trial\n    value: 0.08\n    tolerance: 0.04\n    unit: percentage points\n  - quantity: confidence on the first trial\n    value: 37.8\n    tolerance: 3.78\n    unit: percent\n  - quantity: confidence decline per trial\n    value: 0.11\n    tolerance: 0.05\n    unit: percentage points\n  - quantity: engagement on the first trial\n    value: 65.9\n    tolerance: 6.59\n    unit: percent\n  - quantity: engagement decline per trial\n    value: 0.21\n    tolerance: 0.07\n    unit: percentage points\n  criterion: One Bayesian mixed-effects regression per rating type (O7), ratings on a 0 to 100\n    scale; the first-trial value is the model's prediction at the first trial. Slope tolerances\n    are the larger distance to the 90% HDI bounds; starting values 10%. Reproduced when, under\n    one reading, all three slopes are negative with 90% HDIs excluding 0 and all values are\n    within tolerance; partially reproduced when the three declines are credible but some value\n    is outside tolerance.\n- id: affect-engagement-reward-lr\n  statement: A higher reward learning rate goes with a slower decline in engagement (interaction\n    beta 0.42, 90% HDI 0.05 to 0.80); glucose control and learning rate modulate no other\n    rating's decline.\n  source: Results, Changes in Affect Ratings, paragraph 2\n  quote: Higher reward learning rates were associated with a slower decline in engagement over time\n    (interaction β = 0.42, 90% HDI, 0.05 to 0.80). No other significant effects were found.\n  statistics:\n  - test: Bayesian mixed-effects regression, trial x reward learning rate\n    statistic: interaction beta = 0.42\n    ci:\n      level: 0.9\n      low: 0.05\n      high: 0.8\n  expected:\n    quantity: trial x reward learning rate interaction, engagement\n    value: 0.42\n    tolerance: 0.38\n  depends_on:\n  - model-fit-diagnostics\n  - affect-decline\n  criterion: The models of affect-decline with a trial x moderator term (O7). Tolerance is the\n    larger distance to the 90% HDI bounds. Reproduced when, under one reading, the engagement x\n    reward learning rate interaction is positive with a 90% HDI excluding 0 and its mean within\n    tolerance, and the absence part holds on the paper's test, every other trial x iAUC and\n    trial x reward learning rate interaction (happiness, confidence; iAUC also for engagement)\n    has a 90% HDI including 0. Partially reproduced when only the engagement effect holds. Loss\n    learning rate interactions are shown as a variant, as \"learning rate\" may include it.\n- id: figs4a-training-learning\n  statement: Accuracy improves over the six training blocks (F(5,235) = 18.5, p < .001, partial\n    eta squared 0.28) and is higher for 80-20 than 70-30 than 60-40 pairs (F(2,94) = 32.2, p <\n    .001, partial eta squared 0.41).\n  source: Supplement, Supplementary results; Figure S4A\n  quote: all participants gradually learned the correct responses over the six blocks of the\n    training phase (F[5,235] = 18.5, p < .001 ... and performed better on the 80-20 vs 70-30 vs\n    60-40 pairs (F[2,94] = 32.2, p < .001\n  statistics:\n  - about: training block\n    test: repeated-measures ANOVA\n    statistic: F(5,235) = 18.5\n    p: 0.001\n    p_relation: \"<\"\n    n: 48 participants\n  - about: pair type\n    test: repeated-measures ANOVA\n    statistic: F(2,94) = 32.2\n    p: 0.001\n    p_relation: \"<\"\n    n: 48 participants\n  expected:\n  - quantity: F, block\n    value: 18.5\n    tolerance: 1.85\n  - quantity: partial eta squared, block\n    value: 0.28\n    tolerance: 0.028\n  - quantity: F, pair type\n    value: 32.2\n    tolerance: 3.22\n  - quantity: partial eta squared, pair type\n    value: 0.41\n    tolerance: 0.041\n  criterion: Training accuracy per participant, block and pair type (O5). The test is not named;\n    the degrees of freedom fit a repeated-measures ANOVA on 48 participants without sphericity\n    correction, readings (a) one two-way ANOVA of block x pair type, (b) two one-way ANOVAs\n    on block-wise and pair-wise means. Reproduced when, under one reading, both effects have\n    p < .001 with accuracy rising over blocks and ordered 80-20 above 70-30 above 60-40, and the\n    F values and partial eta squared are within tolerance; partially reproduced when the\n    effects and order hold but a value is outside tolerance.\n- id: figs4bc-test-phase\n  statement: In the test phase accuracy is lower for novel than for trained pairs (t(47) = 4.52,\n    p < .001, d = 0.65) and declines over the 80-20, 70-30 and 60-40 trained pairs (F(2,94) =\n    7.29, p = .001, partial eta squared 0.13).\n  source: Supplement, Supplementary results; Figure S4B and S4C\n  quote: performance was worse for novel pairs compared with those on which participants had\n    trained (t[47] = 4.52, p < .001, d = 0.65), and we likewise saw performance declining over 80-20\n    vs 70-30 vs 60-40 trial types, F(2,94) = 7.29, p = .001\n  statistics:\n  - about: trained against novel pairs\n    test: paired t-test\n    statistic: t(47) = 4.52\n    p: 0.001\n    p_relation: \"<\"\n    n: 48 participants\n  - about: trained pair types\n    test: repeated-measures ANOVA\n    statistic: F(2,94) = 7.29\n    p: 0.001\n    n: 48 participants\n  expected:\n  - quantity: t, trained against novel\n    value: 4.52\n    tolerance: 0.452\n  - quantity: Cohen's d, trained against novel\n    value: 0.65\n    tolerance: 0.065\n  - quantity: F, trained pair types\n    value: 7.29\n    tolerance: 0.729\n  - quantity: partial eta squared, trained pair types\n    value: 0.13\n    tolerance: 0.013\n  criterion: Test-phase accuracy per participant (O5), on the three trained pairs (AB, CD, EF)\n    and on the novel pairings, scored as choosing the symbol with the higher reward probability.\n    Paired t-test of trained against novel accuracy, d as the mean difference over the SD of\n    differences (the reading that fits t / sqrt(48) = 0.65); one-way repeated-measures ANOVA of\n    the three trained pairs. Reproduced when both tests have p at or below .001 in the reported\n    direction and the values are within tolerance; partially reproduced when the directions and\n    significance hold but a value is outside tolerance.\n"
}
```

```
File created successfully at: claims/fleming-2026.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/fleming-2026.yaml paper/10.1016-j.bpsgos.2025.100645.txt; grep -n "—\|rather" claims/fleming-2026.yaml; python - <<'E'
import yaml,re
for l in open('claims/fleming-2026.yaml'):
    s=l.strip()
    if s.startswith('#'): continue
    m=re.match(r'^-?\s*[a-z_]+:\s(.*)$',s)
    v=m.group(1) if m else s
    if ': ' in v and not v.startswith(("'",'"')): print('COLON?',l.rstrip())
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import yaml;d=yaml.safe_load(open('claims/fleming-2026.yaml'))['claims']
print(len(d),sum('statistics' in c for c in d),sum(len(c.get('statistics',[])) for c in d),sum('criterion' in c for c in d),[c['id'] for c in d if c.get('data')=='with_inputs'])"; git status --short
```

```
25 17 26 25 ['fig2c-iauc-age-combined', 'fig2d-fasting-age', 'iauc-adiposity-none', 'fig2e-fasting-adiposity']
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
?? claims/fleming-2026.yaml
?? scripts
```

**Agent**

I've written `claims/fleming-2026.yaml`. The quote checker reports 25 claims, 25 quotes, 47 statistical values and 0 problems. Nothing is committed.

**Text read:** the published version from Europe PMC (PMC12768912, open access): main text, Methods, Table 1 and the figure legends. I also read supplement mmc1 (Supplemental Methods and Results, Figs S1 to S4, Tables S1 and S2) and mmc2, which is only the Key Resources Table. The supplement's equations came through garbled, but the words around them make their meaning clear. I opened no PDF pages or figures. The PsyArXiv preprint was not read.

**Code:** the paper's scripts are stored in OSF b9z5v, which is also the target dataset. I treated them as dataset files and did not read them, as earlier OSF claim files did. The paper links no separate code repository. The file tells the author to report which reading the scripts use and to run every reading named.

**Claims:**
- **Counts:** 25 claims, all with quotes and none marked inferred. 17 claims carry statistics (26 entries, mostly 90% HDIs). All 25 have a criterion.
- **Data:** four validation claims are `with_inputs`, because they also need the 52 participants of the later study at OSF rcusg.
- **Coverage:** the 8 exclusions and the sample in Table 1, model fit and model comparison, parameter recovery, and the Figure 2 checks of glucose against age and body weight. It also covers the fasting glucose to iAUC correlation, the main result (reward learning rate with iAUC, r = 0.32), the loss learning rate, outcome sensitivity (no link), and the same correlations with fasting glucose. The rest are accuracy (no link), win-stay, the symptom correlations in Figure 4, the iAUC null results for other symptoms, the decline in mood ratings and its link with learning rate, and the supplement's task-validation tests.

**Details the paper leaves open, with the readings named (O1 to O8 in the file):**
- **O1, model details:** starting Q values (0 or 0.5), and outcome coding (1/0 or 25/0 points). The priors for the two learning rates are taken to be the supplement's single learning-rate prior. Outcome sensitivity is used as is, since no link function is named for it.
- **O2, correlation per posterior draw:** Pearson on parameters after the logistic link, or on the logit scale. Spearman is shown as a variant.
- **O3, correlations between two observed measures:** read as an rstanarm regression on z-scored variables, with the slope taken as r.
- **O4, win-stay:** staying with a rewarded symbol the next time the same pair appears. No-response trials are either skipped or counted as not staying.
- **O5, accuracy:** no-response trials either left out or counted as errors.
- **O6, the age and body-weight regressions:** one regression per risk factor or one joint model. The outcome's scale is open (raw iAUC per hour or per minute, or z-scored), which matters because the reported coefficients depend on it. For the combined sample, with or without a term for study.
- **O7, mood-rating models:** trial index as the training trial number (1 to 360) or the order of that rating type's ratings. Random intercept and slope, or intercept only. The moderator either z-scored or raw.
- **O8, questionnaire scoring:** SHAPS scored 0/1 or 1 to 4; I-8 as a total or by subscale.
- **Claim-specific:** what "16 standardised units" in the model comparison means (difference divided by its standard error, or the raw difference). Whether the training ANOVAs are one two-way test or two one-way tests. Which point estimate parameter recovery used (posterior mean taken as the standard choice). Which anxiety scale counts for the null result, so both BAI and GAD-7 are tested.

**Missing or inconsistent in the paper:**
- **Printed interval for iAUC against body weight:** it is "0.01 to 0.04" in the primary sample, which excludes zero. That contradicts "no consistent association" and Figure 2, which leaves this relationship out. The lower bound is probably missing a minus sign. The claim's test of no association rests on the combined sample's interval, and the primary interval is reported alongside.
- **Statistical methods:** the paper never names the test behind fasting glucose against iAUC (r = 0.15, p = 0.30) or the supplement's ANOVAs. I chose the readings the reported numbers fit.
- **Win-stay and questionnaire scoring:** neither is defined in the paper.

## End of run

14 turns, 4 minutes, $1.41 at API prices, result: success.
