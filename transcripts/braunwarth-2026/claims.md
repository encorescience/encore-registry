# braunwarth-2026 · claims · run 50707781436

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
 "file_path": "paper/10.3389-fnagi.2026.1756618.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/braunwarth-2026.yaml 2>/dev/null; grep -rl "qm37x" --include=*.yaml . 2>/dev/null | grep -v transcripts | head; grep -l "archive: osf" claims/*.yaml | head -3
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3389/fnagi.2026.1756618
title: 'Age differences in socio-emotional feedback processing during learning: an ERP study'
datasets:
- archive: osf
  id: qm37x
  relation: primary
./papers/manifest.yaml
./papers/match/osf-qm37x.yaml
./papers/datasets/braunwarth-2026.yaml
./papers/triage.yaml
claims/moffat-2025.yaml
```

**Agent calls Bash**

```bash
cat papers/match/osf-qm37x.yaml; grep -n -B2 -A12 "qm37x" papers/triage.yaml | head -40; head -40 claims/moffat-2025.yaml
```

```
# Whether each paper OSF:qm37x names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: osf
  id: qm37x
date: '2026-12-21'
papers:
- doi: 10.3389/fnagi.2026.1756618
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names OSF:qm37x and no other dataset.
304-    not_papers:
305-      10.31234/osf.io/p9amq: The PsyArXiv preprint of 10.1038/s41598-024-51677-5, which replaces it.
306:  osf-qm37x:
[... 52 more lines not kept]
```

**Agent**

Full text with Methods is present (no supplement referenced, no code linked). Checking the claims schema the checker expects, then writing the file.

**Agent calls Bash**

```bash
sed -n 40,80p claims/moffat-2025.yaml; grep -n "def \|required\|kind\|data\b\|'data'" tools/claims_check.py | head -60
```

```
# Methods fixed by the paper for every claim. R, brms 2.20.1 Bayesian multilevel Gaussian models,
# emmeans 1.8.8 for estimates and contrasts; traits and kinematic measures z-scored; 95% HPD
# intervals; an effect is "substantial" when its 95% HPD excludes 0 (Methods, Data analysis;
# Fig. 2 legend; Table 1 note). Tolerances: the paper's uncertainty is the 95% HPD, so each
# expected value's tolerance is the larger distance from the estimate to its HPD bounds, and
# the HPD itself is under statistics.
#
# Details the paper leaves open, used by several claims (each criterion names the ones it uses):
#   O1 priors. "Weakly informed priors" are not given. Readings: (a) brms default priors;
#      (b) Normal(0, s) on the population-level slopes with s the outcome's SD. Point estimates
#      within tolerance under either reading.
#   O2 trend. Table 1 says a trend is "<10% of HPD overlaps with 0"; Fig. 2B shades 95%, 89% and
#      50% intervals. Readings: (a) the share of the 95% HPD across 0 is under 10%; (b) the 89%
#      HPD excludes 0 while the 95% HPD does not; (c) the posterior probability of the sign
#      opposite to the estimate is under 10%. On the paper's own numbers no reading makes both
#      trait trends trends: self-esteem (95% HPD [-0.44, 3.99]) has 9.9% of its HPD across 0, an
#      89% interval reaching about -0.03 and about 6% opposite-sign mass; autistic traits
#      ([-0.83, 3.98]) has 17%, about -0.39 and about 10% (normal approximation). The Table 1
#      IPL trends meet (a) and (b).
#   O3 slope averaging. Whether a trait slope is the emtrends slope averaged over the two
[... 29 more lines not kept]
```

**Agent**

Writing the claims file now: 22 claims covering behaviour, FRN and P3b. The paper links no code and has no supplement.

**Agent calls Write**

```json
{
 "file_path": "claims/braunwarth-2026.yaml",
 "content": "# Claims for Braunwarth & Ferdinand (2026), \"Age differences in socio-emotional feedback processing\n# during learning: an ERP study\", Frontiers in Aging Neuroscience, doi:10.3389/fnagi.2026.1756618,\n# tested on OSF:qm37x.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol pilot-20 (docs/protocol.md, Reader).\n#\n# Text read: the version of record as served by Europe PMC (PMC13082964, open access JATS,\n# flattened): main text with Methods, Results, Discussion, Table 1 and the figure legends. The\n# paper has no supplement and cites none. A PsyArXiv preprint (10.31234/osf.io/yxsd5_v2) exists\n# and was not read. No PDF was supplied; no figure values are needed beyond those the text states.\n#\n# Code. The paper links no analysis code; its Data availability statement names only the OSF\n# project (doi:10.17605/OSF.IO/QM37X, the target). Analyses were run in Matlab R2023 with EEGLAB\n# v2021.1 and ERPLAB v8.30 (preprocessing) and in R 4.3.2 (statistics) (Methods, EEG recording and\n# analysis; Data analysis). Any scripts inside the dataset were not read here, as dataset files.\n#\n# Data the paper used. 26 younger adults (13 male, 13 female; mean age 22.6, SD 2.7) and 23 older\n# adults (9 male, 14 female; mean age 71.6, SD 3.6 in Table 1; the abstract gives 71.9, SD 3.60),\n# after excluding 2 younger and 4 older participants. Per participant: MWT-B and DSST scores, and\n# for older adults the MMSE. Task: a probabilistic learning task of 720 trials in four learning\n# blocks (LB1 to LB4) of 180 trials, each block with six new objects of one category to be sorted\n# to key \"c\" (black truck) or \"m\" (white truck); each object is linked to strong emotional\n# feedback (happy or disgusted face) or weak emotional feedback (the same faces morphed to 40%\n# emotion); 10% of feedback is invalid; the response window adapts between 600 and 1,500 ms.\n# Measured per trial: object, feedback condition, correct response, response, reaction time,\n# feedback valence shown. EEG: 58 active Ag/AgCl electrodes (10-20 system), ground AFz, left\n# mastoid online reference, EOG, 500 Hz; offline 0.01 to 30 Hz, linked mastoids, 250 Hz, ICA\n# (ICLabel and visual inspection), epochs -100 to 800 ms around feedback, baseline -100 to 0 ms,\n# epochs exceeding 75 microvolts rejected (Methods, EEG recording and analysis).\n#\n# Methods fixed by the paper for every claim.\n#   Behaviour. Accuracy is the relative frequency of correct responses, reaction time the mean\n#   over correct trials (Figure 2 legend, \"Mean reaction times\"), per participant, feedback\n#   condition and learning block; trials with reaction times under 100 ms are excluded (Methods,\n#   Data analysis, paragraph 1). Mixed ANOVA, Age (between) x Feedback Condition x Learning\n#   Block (within). Learning Block effects are followed up with adjacent comparisons only\n#   (LB1 vs LB2, LB2 vs LB3, LB3 vs LB4).\n#   FRN. Peak-to-peak at FCz, the negativity in the N2 window minus the positivity in the P2\n#   window: younger P2 170-230 ms, N2 230-330 ms; older P2 180-240 ms, N2 240-340 ms. A more\n#   negative value is a larger FRN.\n#   P3b. Mean amplitude 350-550 ms at Fz, Cz and Pz, both groups.\n#   ERP ANOVA. Age x Feedback Condition x Valence (x Channel for the P3b; x Learning Half for the\n#   FRN post-hoc analysis), on each participant's condition averages (Methods, Data analysis,\n#   paragraphs 2 and 3).\n#   All ANOVAs. Greenhouse-Geisser correction \"if necessary\", epsilon-corrected p with\n#   uncorrected df; partial eta squared; alpha 0.05 (Methods, Data analysis, paragraph 5).\n#   Signs. The printed t values all follow the difference first level minus second level in\n#   alphabetical order (old minus young, LB1 minus LB2, negative minus positive, strong minus weak,\n#   Cz minus Fz, Cz minus Pz, half 1 minus half 2), read from the direction each sentence states;\n#   expected t values carry those signs. This is inferred from the paper's numbers.\n#\n# Details the paper leaves open, used by several claims (each criterion names the ones it uses):\n#   O1 follow-up t-tests. The printed df and Cohen's d fix this where they can: within-group\n#      comparisons use one row per participant and level of every factor not in the comparison\n#      (paired df = participants x those levels - 1, as t(97) for blocks pooled over feedback\n#      condition, t(51) and t(45) for 26 and 23 participants over two levels, t(68) and t(91) for\n#      23 x 3 and 23 x 4 rows); between-group comparisons are Welch t-tests on the same rows\n#      (t(87) to t(96) for 98 rows); d = t / sqrt(rows) paired and t x sqrt(1/n1 + 1/n2)\n#      unpaired matches the printed d in all but the FRN half comparisons. Reading (a), these\n#      pooled rows, is the one the paper's numbers show; (b), each participant's mean over the\n#      pooled levels (df n - 1, Welch on n), is shown as a variant.\n#   O2 Bonferroni. The Methods say Bonferroni corrections were used for post-hoc tests, but the\n#      printed p values are the uncorrected ones for their t and df (t(22) = -2.30 gives p of\n#      about 0.031, printed 0.032; t(22) = -2.20, about 0.039). Readings (a) uncorrected p < 0.05,\n#      as printed; (b) Bonferroni over the comparisons of the follow-up family (three adjacent\n#      blocks; the comparisons within one age group, valence or channel set as the paragraph\n#      reports them).\n#   O3 ANOVA sums of squares. R is named, the function is not. Readings (a) type III with\n#      sum-to-zero contrasts (afex default); (b) type II (ez default). With unequal groups\n#      (26 and 23) between-group terms can differ.\n#   O4 Greenhouse-Geisser. \"If necessary\" is not defined. Readings (a) when Mauchly's test has\n#      p < 0.05; (b) always for factors with more than two levels.\n#   O5 timeouts in accuracy. Readings (a) trials without a response excluded from the\n#      denominator; (b) counted as incorrect. Invalid-feedback trials are scored against the true\n#      assignment in both.\n#   O6 FRN peaks. Readings (a) the most negative sample in the N2 window and the most positive in\n#      the P2 window of the participant's condition average; (b) ERPLAB local peaks (a sample\n#      larger than its neighbours within 3 samples on each side), with the window extreme as\n#      fallback. The text fixes the window, channel and subtraction, not the peak rule.\n#   O7 learning halves. Readings (a) the experiment's halves, LB1 and LB2 against LB3 and LB4\n#      (the behavioural \"quarters\" are the learning blocks); (b) the first and second 90 trials\n#      of each block. (a) is the one the text best supports.\n#   O8 valence of an epoch. Readings (a) the valence of the feedback shown (the epoch labels are\n#      \"strong emotional positive\" and so on); (b) the correctness of the response. (a) is the\n#      one the text supports; (b) is shown as a variant.\n#   O9 artifact rejection. \"Epochs exceeding 75 microvolts\" does not fix the rule or channels.\n#      Readings (a) absolute voltage beyond +/-75 microvolts at any EEG channel within the epoch;\n#      (b) the same on the analysed channels (FCz, Fz, Cz, Pz) only. The trial counts per\n#      condition and half in Methods, Data analysis, paragraph 3, are the check.\n#   O10 ICA. Components were removed \"semi manually\" with ICLabel and visual inspection; the\n#      choices are not given. If the dataset holds preprocessed or epoched data, those are used\n#      (reading a); otherwise (b) ICLabel with components removed when labelled eye or muscle with\n#      probability above 0.9, a standard choice stated as an assumption.\nschema_version: 2\ndataset:\n  archive: osf\n  id: qm37x\npaper: doi:10.3389/fnagi.2026.1756618\nclaims:\n- id: sample\n  statement: The final sample is 26 younger adults (mean age 22.6, SD 2.7; 13 male, 13 female) and\n    23 older adults (mean age 71.6, SD 3.6; 9 male, 14 female).\n  source: Table 1; Abstract; Methods, Participants, paragraph 1\n  inferred: The ages and sex counts are only in Table 1 (the abstract gives the older mean as 71.9,\n    SD 3.60); the group sizes are in the abstract and the df of every test.\n  expected:\n  - quantity: younger adults\n    value: 26\n    tolerance: 0\n  - quantity: older adults\n    value: 23\n    tolerance: 0\n  - quantity: younger mean age\n    value: 22.6\n    tolerance: 2.26\n    unit: years\n  - quantity: older mean age\n    value: 71.6\n    tolerance: 7.16\n    unit: years\n  criterion: Counts must match exactly; ages within tolerance. Either printed older mean (71.6 or\n    71.9) is accepted.\n- id: cognitive-tests\n  statement: Younger adults score higher than older adults on the DSST (60.7 against 41.5), and\n    older adults higher on the MWT-B (27.6 against 20).\n  source: Methods, Participants, paragraph 1; Table 1\n  quote: \"Younger adults outperformed older adults on the DSST [ t (47) = −6.76; p < 0.001, two-tailed], while older adults obtained higher values in the MWT-B [ t (46) = 8.39; p < 0.001, two-tailed]\"\n  statistics:\n  - about: DSST, older against younger\n    test: t-test, two-tailed\n    statistic: t(47) = -6.76\n    p: 0.001\n    p_relation: \"<\"\n    n: 23 older and 26 younger adults\n  - about: MWT-B, older against younger\n    test: t-test, two-tailed\n    statistic: t(46) = 8.39\n    p: 0.001\n    p_relation: \"<\"\n    n: 48 participants (df 46)\n  expected:\n  - quantity: DSST t, older minus younger\n    value: -6.76\n    tolerance: 0.676\n  - quantity: MWT-B t, older minus younger\n    value: 8.39\n    tolerance: 0.839\n  - quantity: DSST mean, older\n    value: 41.5\n    tolerance: 4.15\n  - quantity: DSST mean, younger\n    value: 60.7\n    tolerance: 6.07\n  - quantity: MWT-B mean, older\n    value: 27.6\n    tolerance: 2.76\n  - quantity: MWT-B mean, younger\n    value: 20\n    tolerance: 2.0\n  criterion: Student's t-tests (df 47 implies equal variances; the MWT-B df of 46 implies one\n    missing score). Reproduced when both differences are significant at p < 0.05 two-tailed in\n    the stated direction and the values are within tolerance.\n- id: acc-learning-block\n  statement: Accuracy increases over the four learning blocks (main effect of Learning Block).\n  source: Results, Behavioral data, Accuracies, paragraph 1; Figure 2\n  quote: \"revealed a main effect of Learning Block [ F (3, 141) = 169.36, p < 0.001\"\n  statistics:\n  - test: mixed ANOVA, main effect of Learning Block\n    statistic: F(3, 141) = 169.36, partial eta squared 0.78\n    p: 0.001\n    p_relation: \"<\"\n    n: 49 participants\n  expected:\n  - quantity: F, Learning Block\n    value: 169.36\n    tolerance: 16.94\n  criterion: The behavioural mixed ANOVA on accuracy as fixed in the header, under readings O3,\n    O4 and O5. Reproduced when the Learning Block effect has p < 0.05 with accuracy rising from\n    LB1 to LB4 and F within tolerance under one reading.\n- id: acc-feedback-condition\n  statement: Accuracy is higher after strong than after weak emotional feedback.\n  source: Results, Behavioral data, Accuracies, paragraph 1; Figure 2\n  quote: \"a main effect of Feedback Condition [ F (1, 47) = 75.32, p < 0.001, η p 2 = 0.62], revealing better learning after strong than weak emotional feedback\"\n  statistics:\n  - test: mixed ANOVA, main effect of Feedback Condition\n    statistic: F(1, 47) = 75.32, partial eta squared 0.62\n    p: 0.001\n    p_relation: \"<\"\n    n: 49 participants\n  expected:\n  - quantity: F, Feedback Condition\n    value: 75.32\n    tolerance: 7.53\n  criterion: As acc-learning-block, for the Feedback Condition effect, with strong above weak.\n- id: acc-age-interactions\n  statement: Younger adults are more accurate than older adults, and the age difference depends\n    on feedback condition and, jointly, on feedback condition and learning block.\n  source: Results, Behavioral data, Accuracies, paragraph 1\n  quote: \"there was a main effect of Age [ F (1, 47) = 19.88, p < 0.001, η p 2 = 0.30], that was qualified by interactions with Feedback Condition [ F (1, 47) = 21.32, p < 0.001\"\n  statistics:\n  - about: Age\n    test: mixed ANOVA\n    statistic: F(1, 47) = 19.88, partial eta squared 0.30\n    p: 0.001\n    p_relation: \"<\"\n  - about: Age x Feedback Condition\n    test: mixed ANOVA\n    statistic: F(1, 47) = 21.32, partial eta squared 0.31\n    p: 0.001\n    p_relation: \"<\"\n  - about: Age x Learning Block x Feedback Condition\n    test: mixed ANOVA\n    statistic: F(3, 141) = 5.14, partial eta squared 0.10\n    p: 0.002\n  expected:\n  - quantity: F, Age\n    value: 19.88\n    tolerance: 1.99\n  - quantity: F, Age x Feedback Condition\n    value: 21.32\n    tolerance: 2.13\n  - quantity: F, Age x Learning Block x Feedback Condition\n    value: 5.14\n    tolerance: 0.51\n  criterion: As acc-learning-block. Reproduced when all three effects have p < 0.05, younger\n    above older, and the F values are within tolerance under one reading of O3, O4 and O5;\n    partially reproduced when the three are significant but an F is outside tolerance.\n- id: acc-blocks-within-groups\n  statement: In each age group and feedback condition, accuracy rises significantly from LB1 to\n    LB2 and from LB2 to LB3, and does not change from LB3 to LB4.\n  source: Results, Behavioral data, Accuracies, paragraph 2\n  quote: \"In younger adults, accuracy significantly increased from LB1 to LB3 after strong as well as weak emotional feedback ... In older adults, the same pattern was found\"\n  statistics:\n  - about: younger, strong, LB1 vs LB2; LB2 vs LB3; LB3 vs LB4\n    test: paired t-tests\n    statistic: t(25) = -8.94, d = -1.75; t(25) = -2.97, d = -0.58; n.s.\n    p: 0.006\n    p_relation: \"<=\"\n    n: 26 younger adults\n  - about: younger, weak, LB1 vs LB2; LB2 vs LB3; LB3 vs LB4\n    test: paired t-tests\n    statistic: t(25) = -10.20, d = -2.00; t(25) = -3.82, d = -0.75; n.s.\n    p: 0.001\n    p_relation: \"<\"\n    n: 26 younger adults\n  - about: older, strong, LB1 vs LB2; LB2 vs LB3; LB3 vs LB4\n    test: paired t-tests\n    statistic: t(22) = -10.02, d = -2.09; t(22) = -2.30, d = -0.48; n.s.\n    p: 0.032\n    p_relation: \"<=\"\n    n: 23 older adults\n  - about: older, weak, LB1 vs LB2; LB2 vs LB3; LB3 vs LB4\n    test: paired t-tests\n    statistic: t(22) = -2.20, d = -0.46; t(22) = -2.28, d = -0.48; n.s.\n    p: 0.039\n    p_relation: \"<=\"\n    n: 23 older adults\n  - about: LB3 vs LB4, younger strong, younger weak, older strong, older weak\n    test: paired t-tests\n    p: 0.234\n    p_relation: \">=\"\n  expected:\n  - quantity: t, younger strong LB1 vs LB2\n    value: -8.94\n    tolerance: 0.89\n  - quantity: t, younger strong LB2 vs LB3\n    value: -2.97\n    tolerance: 0.30\n  - quantity: t, younger weak LB1 vs LB2\n    value: -10.20\n    tolerance: 1.02\n  - quantity: t, younger weak LB2 vs LB3\n    value: -3.82\n    tolerance: 0.38\n  - quantity: t, older strong LB1 vs LB2\n    value: -10.02\n    tolerance: 1.00\n  - quantity: t, older strong LB2 vs LB3\n    value: -2.30\n    tolerance: 0.23\n  - quantity: t, older weak LB1 vs LB2\n    value: -2.20\n    tolerance: 0.22\n  - quantity: t, older weak LB2 vs LB3\n    value: -2.28\n    tolerance: 0.23\n  criterion: Paired t-tests of per-participant accuracy between adjacent blocks within each age\n    group and feedback condition (df 25 and 22, one row per participant), readings O2 and O5.\n    Reproduced when the eight LB1-LB2 and LB2-LB3 comparisons are significant in the stated\n    direction and the four LB3-LB4 comparisons are not (the absence part judged at p < 0.05\n    uncorrected, the paper's printed test), under one reading; partially reproduced when at\n    least six of the eight increases hold. Under O2 (b) the older weak increases (p near 0.04\n    uncorrected) may fail; that reading is shown.\n- id: acc-age-by-block\n  statement: After strong emotional feedback younger adults are more accurate than older adults\n    only in LB1; after weak emotional feedback younger adults are more accurate in all four\n    blocks.\n  source: Results, Behavioral data, Accuracies, paragraph 3; Figure 2\n  quote: \"After strong emotional feedback, younger adults showed significantly higher accuracies than older adults in LB1 [ t (44) = −2.88, p = 0.006, d = −0.83]. In contrast, age differences did not reach statistical significance in LB2, LB3 or LB4 (all p -values >0.050). In the weak emotional feedback condition, younger adults consistently outperformed older adults across all learning blocks\"\n  statistics:\n  - about: strong, LB1, older against younger\n    test: Welch t-test\n    statistic: t(44) = -2.88, d = -0.83\n    p: 0.006\n  - about: strong, LB2 to LB4\n    test: Welch t-tests\n    p: 0.05\n    p_relation: \">\"\n  - about: weak, LB1 to LB4\n    test: Welch t-tests\n    statistic: t(41.1) = -3.84; t(45.3) = -5.17; t(31.8) = -4.74; t(30) = -4.81\n    p: 0.001\n    p_relation: \"<\"\n    n: 23 older and 26 younger adults\n  expected:\n  - quantity: t, strong LB1\n    value: -2.88\n    tolerance: 0.29\n  - quantity: t, weak LB1\n    value: -3.84\n    tolerance: 0.38\n  - quantity: t, weak LB2\n    value: -5.17\n    tolerance: 0.52\n  - quantity: t, weak LB3\n    value: -4.74\n    tolerance: 0.47\n  - quantity: t, weak LB4\n    value: -4.81\n    tolerance: 0.48\n  criterion: Welch t-tests of per-participant accuracy, older against younger, per feedback\n    condition and block (the fractional df show Welch), readings O2 and O5. Reproduced when the\n    five stated differences are significant with younger higher and the strong LB2 to LB4\n    differences are not significant at p < 0.05 (the paper's printed test); partially\n    reproduced when one of the eight fails.\n- id: rt-age\n  statement: Younger adults respond faster than older adults.\n  source: Results, Behavioral data, Reaction times, paragraph 1; Figure 2\n  quote: \"The ANOVA on reaction times revealed a main effect of Age, with younger adults having faster reaction times than older adults [ F (1, 47) = 46.68, p < 0.001\"\n  statistics:\n  - test: mixed ANOVA, main effect of Age\n    statistic: F(1, 47) = 46.68, partial eta squared 0.49\n    p: 0.001\n    p_relation: \"<\"\n    n: 49 participants\n  expected:\n  - quantity: F, Age\n    value: 46.68\n    tolerance: 4.67\n  criterion: The behavioural mixed ANOVA on mean correct reaction times as fixed in the header,\n    readings O3 and O4. Reproduced when the Age effect has p < 0.05, younger faster, F within\n    tolerance under one reading.\n- id: rt-learning-block\n  statement: Reaction times decrease from LB1 to LB4, with each adjacent step significant.\n  source: Results, Behavioral data, Reaction times, paragraph 1\n  quote: \"a main effect of Learning Block [ F (3, 141) = 42.07, p < 0.001, η p 2 = 0.47], with decreasing reaction times from LB1 to LB4\"\n  statistics:\n  - test: mixed ANOVA, main effect of Learning Block\n    statistic: F(3, 141) = 42.07, partial eta squared 0.47\n    p: 0.001\n    p_relation: \"<\"\n  - about: LB1 vs LB2; LB2 vs LB3; LB3 vs LB4\n    test: paired t-tests\n    statistic: t(97) = 7.79, d = 0.78; t(97) = 5.11, d = 0.52; t(97) = 2.23, d = 0.23\n    p: 0.028\n    p_relation: \"<=\"\n    n: 98 rows (49 participants x 2 feedback conditions)\n  expected:\n  - quantity: F, Learning Block\n    value: 42.07\n    tolerance: 4.21\n  - quantity: t, LB1 vs LB2\n    value: 7.79\n    tolerance: 0.78\n  - quantity: t, LB2 vs LB3\n    value: 5.11\n    tolerance: 0.51\n  - quantity: t, LB3 vs LB4\n    value: 2.23\n    tolerance: 0.22\n  criterion: As rt-age for the Learning Block effect; adjacent paired t-tests under O1 (a), one\n    row per participant and feedback condition, both age groups (df 97), with O2. Reproduced\n    when the effect and all three steps are significant with reaction times decreasing, and the\n    values are within tolerance under one reading; partially reproduced when LB3 vs LB4 alone\n    fails (it does under O2 (b) with three comparisons only if p exceeds 0.0167).\n- id: rt-feedback-condition\n  statement: Reaction times are faster after strong than weak emotional feedback in both age\n    groups, with a larger effect in older adults (Age x Feedback Condition interaction).\n  source: Results, Behavioral data, Reaction times, paragraph 1; Figure 2\n  quote: \"Resolving the interaction resulted in both age groups having significantly faster reaction times after strong than weak emotional feedback [older adults: t (91) = −8.58, p < 0.001, d = 0.89; younger adults: t (103) = −6.63, p < 0.001, d = 0.65], with a larger effect size for older than younger adults\"\n  statistics:\n  - about: Feedback Condition\n    test: mixed ANOVA\n    statistic: F(1, 47) = 64.95, partial eta squared 0.58\n    p: 0.001\n    p_relation: \"<\"\n  - about: Age x Feedback Condition\n    test: mixed ANOVA\n    statistic: F(1, 47) = 10.88, partial eta squared 0.19\n    p: 0.002\n  - about: strong against weak, older; younger\n    test: paired t-tests\n    statistic: t(91) = -8.58, d = 0.89; t(103) = -6.63, d = 0.65\n    p: 0.001\n    p_relation: \"<\"\n    n: 92 rows (23 older x 4 blocks); 104 rows (26 younger x 4 blocks)\n  expected:\n  - quantity: F, Feedback Condition\n    value: 64.95\n    tolerance: 6.50\n  - quantity: F, Age x Feedback Condition\n    value: 10.88\n    tolerance: 1.09\n  - quantity: t, older strong vs weak\n    value: -8.58\n    tolerance: 0.86\n  - quantity: t, younger strong vs weak\n    value: -6.63\n    tolerance: 0.66\n  criterion: As rt-age; paired t-tests under O1 (a), one row per participant and block (df 91\n    and 103), with O2. Reproduced when both ANOVA effects are significant, both groups are faster\n    after strong feedback, the older group's |d| exceeds the younger's, and the values are within\n    tolerance under one reading.\n- id: frn-age\n  statement: Older adults show a larger peak-to-peak FRN than younger adults.\n  source: Results, Electrophysiological data, Peak-to-peak FRN, paragraph 1; Figures 3 and 4\n  quote: \"The peak-to-peak FRN ANOVA model yielded an effect of Age, with older adults exhibiting a larger peak-to-peak FRN than younger adults [ F (1, 47) = 16.15, p < 0.001\"\n  statistics:\n  - test: mixed ANOVA, main effect of Age\n    statistic: F(1, 47) = 16.15, partial eta squared 0.25\n    p: 0.001\n    p_relation: \"<\"\n    n: 23 older and 26 younger adults\n  expected:\n  - quantity: F, Age\n    value: 16.15\n    tolerance: 1.62\n  criterion: The FRN measure and ANOVA (Age x Feedback Condition x Valence) as fixed in the\n    header, readings O3, O6, O8, O9 and O10. Reproduced when the Age effect has p < 0.05 with\n    the older FRN more negative and F within tolerance under one reading; partially reproduced\n    when significant but F outside tolerance.\n- id: frn-no-condition-effects\n  statement: The peak-to-peak FRN shows no effect other than Age, in particular no main effect of\n    Feedback Condition (p = 0.058) or of Valence and no interaction with Feedback Condition.\n  source: Results, Electrophysiological data, Peak-to-peak FRN, paragraphs 1 and 2\n  quote: \"No other effects reached significance. Importantly, neither a significant main effect for Feedback Condition ( p = 0.058) nor significant interactions with this factor were found (all p -values >0.09).\"\n  statistics:\n  - about: Feedback Condition\n    test: mixed ANOVA\n    p: 0.058\n  - about: interactions with Feedback Condition\n    test: mixed ANOVA\n    p: 0.09\n    p_relation: \">\"\n  criterion: A claim of absence, judged on the paper's test, the FRN mixed ANOVA of frn-age at\n    alpha 0.05, reading O3 (a) with O6 (a), O8 (a), O9 (a) and O10 as available. Reproduced when\n    no effect other than Age has p < 0.05; not reproduced when any does. The F and p of every\n    effect, and the Feedback Condition p (paper 0.058), are reported.\n- id: frn-halves-anova\n  statement: With Learning Half added, the FRN shows a main effect of Age, an Age x Valence\n    interaction, and an Age x Valence x Learning Half interaction.\n  source: Results, Electrophysiological data, Peak-to-peak FRN, paragraph 2; Methods, Data\n    analysis, paragraph 3\n  quote: \"Doing so revealed again the main effect of Age [ F (1, 47) = 12.77, p < 0.001, η p 2 = 0.21], an interaction between Age and Valence [ F (1, 47) = 7.80, p = 0.008, η p 2 = 0.13], and Age, Valence and Learning Half [ F (1, 47) = 21.18, p < 0.001\"\n  statistics:\n  - about: Age\n    test: mixed ANOVA\n    statistic: F(1, 47) = 12.77, partial eta squared 0.21\n    p: 0.001\n    p_relation: \"<\"\n  - about: Age x Valence\n    test: mixed ANOVA\n    statistic: F(1, 47) = 7.80, partial eta squared 0.13\n    p: 0.008\n  - about: Age x Valence x Learning Half\n    test: mixed ANOVA\n    statistic: F(1, 47) = 21.18, partial eta squared 0.31\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: F, Age\n    value: 12.77\n    tolerance: 1.28\n  - quantity: F, Age x Valence\n    value: 7.80\n    tolerance: 0.78\n  - quantity: F, Age x Valence x Learning Half\n    value: 21.18\n    tolerance: 2.12\n  - quantity: mean included trials, younger, strong positive, half 1\n    value: 130.73\n    tolerance: 17.68\n  - quantity: mean included trials, older, weak negative, half 2\n    value: 49.48\n    tolerance: 27.02\n  criterion: FRN per participant, feedback condition, valence and learning half; mixed ANOVA Age\n    x Feedback Condition x Valence x Learning Half; readings O3, O6, O7, O8, O9, O10. The trial\n    counts (tolerance the reported SD) check the epoching and rejection; all eight counts per\n    group in Methods, Data analysis, paragraph 3, are reported. Reproduced when the three\n    effects are significant and their F within tolerance under one reading; partially\n    reproduced when all three are significant but an F is outside tolerance.\n- id: frn-halves-age-differences\n  statement: In the first learning half older adults show larger FRNs than younger adults after\n    negative and positive feedback; in the second half the age difference remains for positive\n    feedback but not for negative feedback.\n  source: Results, Electrophysiological data, Peak-to-peak FRN, paragraph 2\n  quote: \"During the first learning half, older adults showed significantly larger FRN amplitudes than younger adults following both negative feedback ... In the second learning half, no significant age difference was observed for negative feedback ( p = 0.26). In contrast, for positive feedback, older adults continued to exhibit significantly larger FRN amplitudes than younger adults\"\n  statistics:\n  - about: half 1, negative; half 1, positive; half 2, positive (older against younger)\n    test: Welch t-tests\n    statistic: t(87) = -4.98, d = -1.01; t(83.9) = -4.72, d = -0.96; t(94.6) = -6.05, d = -1.22\n    p: 0.001\n    p_relation: \"<\"\n    n: 98 rows (49 participants x 2 feedback conditions)\n  - about: half 2, negative\n    test: Welch t-test\n    p: 0.26\n  expected:\n  - quantity: t, half 1 negative\n    value: -4.98\n    tolerance: 0.50\n  - quantity: t, half 1 positive\n    value: -4.72\n    tolerance: 0.47\n  - quantity: t, half 2 positive\n    value: -6.05\n    tolerance: 0.61\n  criterion: Welch t-tests of FRN, older against younger, per valence and half, under O1 (a) (one\n    row per participant and feedback condition) with O2, O6, O7, O8, O9, O10. Reproduced when the\n    three differences are significant with the older FRN more negative, within tolerance, and the\n    half 2 negative difference is not significant at p < 0.05 (the paper's test), under one\n    reading.\n- id: frn-halves-older\n  statement: In older adults the FRN after negative feedback is larger in the first than the\n    second half, with no change for positive feedback; valence does not differ in the first half,\n    and in the second half the FRN is larger after positive than negative feedback.\n  source: Results, Electrophysiological data, Peak-to-peak FRN, paragraph 3; Figure 5\n  quote: \"In older adults, FRN amplitudes were significantly larger in Learning Half 1 than in Learning Half 2 following negative feedback [ t (45) = −3.29, p = 0.002, d = −0.27]. No significant change across learning halves was observed for positive feedback ( p = 0.208). In Learning Half 1, there was no significant difference between positive and negative feedback for older adults ( p = 0.395), while this age group showed a larger FRN after positive than negative feedback in Learning Half 2\"\n  statistics:\n  - about: negative, half 1 vs half 2\n    test: paired t-test\n    statistic: t(45) = -3.29, d = -0.27\n    p: 0.002\n    n: 46 rows (23 older x 2 feedback conditions)\n  - about: positive, half 1 vs half 2\n    test: paired t-test\n    p: 0.208\n  - about: half 1, negative vs positive\n    test: paired t-test\n    p: 0.395\n  - about: half 2, negative vs positive\n    test: paired t-test\n    statistic: t(45) = 2.91, d = 0.31\n    p: 0.006\n  expected:\n  - quantity: t, negative half 1 vs half 2\n    value: -3.29\n    tolerance: 0.33\n  - quantity: t, half 2 negative vs positive\n    value: 2.91\n    tolerance: 0.29\n  criterion: Paired t-tests within older adults under O1 (a) (df 45), with O2, O6, O7, O8, O9,\n    O10. Reproduced when the two stated differences are significant in the stated direction\n    within tolerance and the two null comparisons are not significant at p < 0.05 (the paper's\n    test), under one reading; partially reproduced when one of the four fails. The printed d do\n    not equal t / sqrt(46); d is reported, not judged.\n- id: frn-halves-younger\n  statement: In younger adults the FRN after negative feedback is larger in the second than the\n    first half, with no significant change for positive feedback; valence does not differ in the\n    first half, and in the second half the FRN is larger after negative than positive feedback.\n  source: Results, Electrophysiological data, Peak-to-peak FRN, paragraph 3; Figure 5\n  quote: \"In younger adults, FRN amplitudes differed significantly across learning halves following negative feedback, with larger amplitudes in Learning Half 2 than in Learning Half 1 [ t (51) = 2.65, p = 0.011, d = 0.44]. For positive feedback, the difference did not reach significance ( p = 0.078).\"\n  statistics:\n  - about: negative, half 1 vs half 2\n    test: paired t-test\n    statistic: t(51) = 2.65, d = 0.44\n    p: 0.011\n    n: 52 rows (26 younger x 2 feedback conditions)\n  - about: positive, half 1 vs half 2\n    test: paired t-test\n    p: 0.078\n  - about: half 1, negative vs positive\n    test: paired t-test\n    p: 0.415\n  - about: half 2, negative vs positive\n    test: paired t-test\n    statistic: t(51) = -4.27, d = -0.63\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: t, negative half 1 vs half 2\n    value: 2.65\n    tolerance: 0.27\n  - quantity: t, half 2 negative vs positive\n    value: -4.27\n    tolerance: 0.43\n  criterion: As frn-halves-older, within younger adults (df 51).\n- id: p3b-age\n  statement: Older adults show larger mean P3b amplitudes than younger adults.\n  source: Results, Electrophysiological data, P3b, paragraph 1; Figures 6 and 7\n  quote: \"The P3b ANOVA model (please see Figures 6 and 7 ) yielded a significant main effect of Age [ F (1, 47) = 18.98, p < 0.001, η p 2 = 0.29], with older adults showing larger mean P3b amplitudes than younger adults.\"\n  statistics:\n  - test: mixed ANOVA, main effect of Age\n    statistic: F(1, 47) = 18.98, partial eta squared 0.29\n    p: 0.001\n    p_relation: \"<\"\n    n: 23 older and 26 younger adults\n  expected:\n  - quantity: F, Age\n    value: 18.98\n    tolerance: 1.90\n  criterion: The P3b measure and ANOVA (Age x Feedback Condition x Valence x Channel) as fixed in\n    the header, readings O3, O4, O8, O9, O10. Channel enters as a three-level factor (the\n    printed df are 2 and 94); its repeated contrast (Fz vs Cz, Cz vs Pz) is reported as well.\n    Reproduced when the Age effect is significant with older larger and F within tolerance under\n    one reading.\n- id: p3b-omnibus-effects\n  statement: The P3b ANOVA shows main effects of Valence and Channel, and interactions Age x\n    Feedback Condition, Valence x Feedback Condition, Valence x Channel, Age x Valence x Channel\n    and Age x Feedback Condition x Channel.\n  source: Results, Electrophysiological data, P3b, paragraph 1\n  quote: \"In addition, main effects for Valence [ F (1, 47) = 54.16, p < 0.001, η p 2 = 0.54] and Channel [ F (2, 94) = 25.79, p < 0.001, η p 2 = 0.35] were observed.\"\n  statistics:\n  - about: Valence; Channel\n    test: mixed ANOVA\n    statistic: F(1, 47) = 54.16; F(2, 94) = 25.79\n    p: 0.001\n    p_relation: \"<\"\n  - about: Age x Feedback Condition\n    test: mixed ANOVA\n    statistic: F(1, 47) = 7.68, partial eta squared 0.14\n    p: 0.008\n  - about: Valence x Feedback Condition\n    test: mixed ANOVA\n    statistic: F(1, 47) = 9.79, partial eta squared 0.17\n    p: 0.003\n  - about: Valence x Channel; Age x Valence x Channel\n    test: mixed ANOVA\n    statistic: F(2, 94) = 11.94; F(2, 94) = 14.67\n    p: 0.001\n    p_relation: \"<\"\n  - about: Age x Feedback Condition x Channel\n    test: mixed ANOVA\n    statistic: F(2, 94) = 3.64, partial eta squared 0.07\n    p: 0.030\n  expected:\n  - quantity: F, Valence\n    value: 54.16\n    tolerance: 5.42\n  - quantity: F, Channel\n    value: 25.79\n    tolerance: 2.58\n  - quantity: F, Age x Feedback Condition\n    value: 7.68\n    tolerance: 0.77\n  - quantity: F, Valence x Feedback Condition\n    value: 9.79\n    tolerance: 0.98\n  - quantity: F, Valence x Channel\n    value: 11.94\n    tolerance: 1.19\n  - quantity: F, Age x Valence x Channel\n    value: 14.67\n    tolerance: 1.47\n  - quantity: F, Age x Feedback Condition x Channel\n    value: 3.64\n    tolerance: 0.36\n  criterion: The ANOVA of p3b-age, same readings. Reproduced when all seven effects are\n    significant and within tolerance under one reading; partially reproduced when at least five\n    are significant.\n  inferred: The interaction F values are stated in the two sentences after the quoted one, in the\n    same paragraph.\n  depends_on:\n  - p3b-age\n- id: p3b-age-by-valence-and-condition\n  statement: Older adults have larger P3b amplitudes than younger adults at Fz, Cz and Pz, for\n    negative and positive feedback and for strong and weak emotional feedback.\n  source: Results, Electrophysiological data, P3b, paragraph 2; Figure 8A and 8B\n  quote: \"significant age-related differences were found at all three electrodes for negative and positive feedback, resulting in older adults having larger P3b amplitudes than younger adults\"\n  statistics:\n  - about: Fz negative, Fz positive, Cz negative, Cz positive, Pz negative, Pz positive\n    test: Welch t-tests, older against younger\n    statistic: t(94.60) = 5.11; t(95.80) = 6.33; t(94.80) = 3.91; t(96) = 6.32; t(78.40) = 3.16; t(95.10) = 8.48\n    p: 0.002\n    p_relation: \"<=\"\n    n: 98 rows (49 participants x 2 feedback conditions)\n  - about: strong Fz, Cz, Pz; weak Fz, Cz, Pz\n    test: Welch t-tests, older against younger\n    statistic: t(94.80) = 6.15; t(94.80) = 5.18; t(81) = 5.17; t(95.90) = 4.73; t(95.80) = 4.06; t(86.70) = 4.26\n    p: 0.001\n    p_relation: \"<\"\n    n: 98 rows (49 participants x 2 valences)\n  expected:\n  - quantity: t, Fz negative\n    value: 5.11\n    tolerance: 0.51\n  - quantity: t, Fz positive\n    value: 6.33\n    tolerance: 0.63\n  - quantity: t, Cz negative\n    value: 3.91\n    tolerance: 0.39\n  - quantity: t, Cz positive\n    value: 6.32\n    tolerance: 0.63\n  - quantity: t, Pz negative\n    value: 3.16\n    tolerance: 0.32\n  - quantity: t, Pz positive\n    value: 8.48\n    tolerance: 0.85\n  - quantity: t, strong Fz\n    value: 6.15\n    tolerance: 0.62\n  - quantity: t, strong Cz\n    value: 5.18\n    tolerance: 0.52\n  - quantity: t, strong Pz\n    value: 5.17\n    tolerance: 0.52\n  - quantity: t, weak Fz\n    value: 4.73\n    tolerance: 0.47\n  - quantity: t, weak Cz\n    value: 4.06\n    tolerance: 0.41\n  - quantity: t, weak Pz\n    value: 4.26\n    tolerance: 0.43\n  criterion: Welch t-tests of P3b mean amplitude, older against younger, per channel and valence\n    (rows per participant and feedback condition) and per channel and feedback condition (rows\n    per participant and valence), O1 (a), with O2, O8, O9, O10. Reproduced when all twelve are\n    significant with older larger and within tolerance under one reading; partially reproduced\n    when all are significant but some t outside tolerance, or ten or eleven are significant.\n  depends_on:\n  - p3b-omnibus-effects\n- id: p3b-younger\n  statement: In younger adults the P3b is parietally focused (Pz > Cz > Fz) for both valences,\n    larger after negative than positive feedback at every electrode with effect sizes growing\n    from frontal to parietal, and not modulated by emotional intensity.\n  source: Results, Electrophysiological data, P3b, paragraph 3; Discussion, Working memory\n    updating, paragraphs 3 and 4; Figure 8A\n  quote: \"In addition, P3b amplitudes were larger for negative relative to positive feedback at all electrode sites [Fz: t (51) =3.96, p < 0.001, d = 0.55; Cz: t (51) = 6.61, p < 0.001, d = 0.92; Pz t (51) = 8.37, p < 0.001, d = 1.16] with effect sizes increasing from frontal to parietal electrode sites\"\n  statistics:\n  - about: Valence; Channel; Valence x Channel\n    test: repeated-measures ANOVA, younger adults\n    statistic: F(1, 25) = 29.64; F(2, 50) = 17.29; F(2, 50) = 18.85\n    p: 0.001\n    p_relation: \"<\"\n    n: 26 younger adults\n  - about: Cz vs Pz, negative; positive\n    test: paired t-tests\n    statistic: t(51) = -4.73, d = -0.66; t(51) = -3.35, d = -0.47\n    p: 0.002\n    p_relation: \"<=\"\n  - about: Cz vs Fz, negative; positive\n    test: paired t-tests\n    statistic: t(51) = 7.04, d = 0.98; t(51) = 4.18, d = 0.58\n    p: 0.001\n    p_relation: \"<\"\n  - about: negative vs positive at Fz, Cz, Pz\n    test: paired t-tests\n    statistic: t(51) = 3.96, d = 0.55; t(51) = 6.61, d = 0.92; t(51) = 8.37, d = 1.16\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: F, Valence (younger)\n    value: 29.64\n    tolerance: 2.96\n  - quantity: F, Channel (younger)\n    value: 17.29\n    tolerance: 1.73\n  - quantity: F, Valence x Channel (younger)\n    value: 18.85\n    tolerance: 1.89\n  - quantity: t, negative vs positive at Fz\n    value: 3.96\n    tolerance: 0.40\n  - quantity: t, negative vs positive at Cz\n    value: 6.61\n    tolerance: 0.66\n  - quantity: t, negative vs positive at Pz\n    value: 8.37\n    tolerance: 0.84\n  criterion: Repeated-measures ANOVA within younger adults, Feedback Condition x Valence x\n    Channel, then paired t-tests under O1 (a) (rows per participant and feedback condition, df\n    51), with O2, O3, O4, O8, O9, O10. Reproduced when the three ANOVA effects are significant,\n    the four channel steps and three valence comparisons are significant in the stated direction\n    with |t| rising Fz < Cz < Pz, the values are within tolerance under one reading, and no effect\n    involving Feedback Condition is significant (the absence part judged on this ANOVA at p <\n    0.05, as the Discussion states it). Partially reproduced when the effects hold but an effect\n    of Feedback Condition is significant or a value is outside tolerance.\n  depends_on:\n  - p3b-age\n- id: p3b-older\n  statement: In older adults the P3b has a parietal distribution in all conditions and is larger\n    after negative than positive feedback; after negative feedback it is larger for strong than\n    weak emotional feedback, while after positive feedback the two do not differ.\n  source: Results, Electrophysiological data, P3b, paragraph 4; Figure 9\n  quote: \"After negative feedback, the mean P3b was larger after strong than weak emotional feedback [ t (68) = 5.13, p < 0.001, d = 0.62], whereas after positive feedback, no such difference was found ( p = 0.202).\"\n  statistics:\n  - about: Channel\n    test: repeated-measures ANOVA, older adults\n    statistic: F(2, 44) = 9.14, partial eta squared 0.30\n    p: 0.001\n    p_relation: \"<\"\n    n: 23 older adults\n  - about: Valence; Valence x Feedback Condition\n    test: repeated-measures ANOVA, older adults\n    statistic: F(1, 22) = 27.86; F(1, 22) = 12.25\n    p: 0.002\n    p_relation: \"<=\"\n  - about: Fz vs Cz; Cz vs Pz\n    test: paired t-tests\n    statistic: t(91) = 5.26, d = 0.55; t(91) = -4.75, d = 0.49\n    p: 0.001\n    p_relation: \"<\"\n    n: 92 rows (23 older x 2 feedback conditions x 2 valences)\n  - about: negative, strong vs weak\n    test: paired t-test\n    statistic: t(68) = 5.13, d = 0.62\n    p: 0.001\n    p_relation: \"<\"\n    n: 69 rows (23 older x 3 channels)\n  - about: positive, strong vs weak\n    test: paired t-test\n    p: 0.202\n  - about: negative vs positive, strong; weak\n    test: paired t-tests\n    statistic: t(68) = 10.2, d = 1.23; t(68) = 4.19, d = 0.50\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: F, Channel (older)\n    value: 9.14\n    tolerance: 0.91\n  - quantity: F, Valence (older)\n    value: 27.86\n    tolerance: 2.79\n  - quantity: F, Valence x Feedback Condition (older)\n    value: 12.25\n    tolerance: 1.23\n  - quantity: t, negative strong vs weak\n    value: 5.13\n    tolerance: 0.51\n  - quantity: t, strong negative vs positive\n    value: 10.2\n    tolerance: 1.02\n  - quantity: t, weak negative vs positive\n    value: 4.19\n    tolerance: 0.42\n  criterion: Repeated-measures ANOVA within older adults, Feedback Condition x Valence x Channel,\n    then paired t-tests under O1 (a) (channel steps on rows per participant, feedback condition\n    and valence, df 91; feedback and valence comparisons on rows per participant and channel,\n    df 68), with O2, O3, O4, O8, O9, O10. Reproduced when the three ANOVA effects, both channel\n    steps (Cz above Fz, Pz above Cz), the negative strong-weak difference and both valence\n    differences are significant in the stated direction within tolerance, and the positive\n    strong-weak difference is not significant at p < 0.05 (the paper's test), under one reading;\n    partially reproduced when the Valence x Feedback Condition pattern holds but another part\n    fails.\n  depends_on:\n  - p3b-age\n"
}
```

```
File created successfully at: claims/braunwarth-2026.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/braunwarth-2026.yaml paper/10.3389-fnagi.2026.1756618.txt; grep -n "—\|rather" claims/braunwarth-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

Fixing: one statistics entry per test (no `<=`), and dropping `inferred` where a quote exists.

**Agent calls Bash**

```bash
python - <<'EOF'
import re
p='claims/braunwarth-2026.yaml'
s=open(p).read()

def rep(old,new):
    global s
    assert s.count(old)==1, old[:60]
    s=s.replace(old,new)

rep('''  statistics:
  - about: younger, strong, LB1 vs LB2; LB2 vs LB3; LB3 vs LB4
    test: paired t-tests
    statistic: t(25) = -8.94, d = -1.75; t(25) = -2.97, d = -0.58; n.s.
    p: 0.006
    p_relation: "<="
    n: 26 younger adults
  - about: younger, weak, LB1 vs LB2; LB2 vs LB3; LB3 vs LB4
    test: paired t-tests
    statistic: t(25) = -10.20, d = -2.00; t(25) = -3.82, d = -0.75; n.s.
    p: 0.001
    p_relation: "<"
    n: 26 younger adults
  - about: older, strong, LB1 vs LB2; LB2 vs LB3; LB3 vs LB4
    test: paired t-tests
    statistic: t(22) = -10.02, d = -2.09; t(22) = -2.30, d = -0.48; n.s.
    p: 0.032
    p_relation: "<="
    n: 23 older adults
  - about: older, weak, LB1 vs LB2; LB2 vs LB3; LB3 vs LB4
    test: paired t-tests
    statistic: t(22) = -2.20, d = -0.46; t(22) = -2.28, d = -0.48; n.s.
    p: 0.039
    p_relation: "<="
    n: 23 older adults
  - about: LB3 vs LB4, younger strong, younger weak, older strong, older weak
    test: paired t-tests
    p: 0.234
    p_relation: ">="
''','''  statistics:
  - about: younger, strong, LB1 vs LB2
    test: paired t-test
    statistic: t(25) = -8.94, d = -1.75
    p: 0.001
    p_relation: "<"
    n: 26 younger adults
  - about: younger, strong, LB2 vs LB3
    test: paired t-test
    statistic: t(25) = -2.97, d = -0.58
    p: 0.006
    n: 26 younger adults
  - about: younger, strong, LB3 vs LB4
    test: paired t-test
    p: 0.922
  - about: younger, weak, LB1 vs LB2
    test: paired t-test
    statistic: t(25) = -10.20, d = -2.00
    p: 0.001
    p_relation: "<"
  - about: younger, weak, LB2 vs LB3
    test: paired t-test
    statistic: t(25) = -3.82, d = -0.75
    p: 0.001
    p_relation: "<"
  - about: younger, weak, LB3 vs LB4
    test: paired t-test
    p: 0.234
  - about: older, strong, LB1 vs LB2
    test: paired t-test
    statistic: t(22) = -10.02, d = -2.09
    p: 0.001
    p_relation: "<"
    n: 23 older adults
  - about: older, strong, LB2 vs LB3
    test: paired t-test
    statistic: t(22) = -2.30, d = -0.48
    p: 0.032
  - about: older, strong, LB3 vs LB4
    test: paired t-test
    p: 0.408
  - about: older, weak, LB1 vs LB2
    test: paired t-test
    statistic: t(22) = -2.20, d = -0.46
    p: 0.039
  - about: older, weak, LB2 vs LB3
    test: paired t-test
    statistic: t(22) = -2.28, d = -0.48
    p: 0.033
  - about: older, weak, LB3 vs LB4
    test: paired t-test
    p: 0.502
''')

rep('''  - about: LB1 vs LB2; LB2 vs LB3; LB3 vs LB4
    test: paired t-tests
    statistic: t(97) = 7.79, d = 0.78; t(97) = 5.11, d = 0.52; t(97) = 2.23, d = 0.23
    p: 0.028
    p_relation: "<="
    n: 98 rows (49 participants x 2 feedback conditions)
''','''  - about: LB1 vs LB2
    test: paired t-test
    statistic: t(97) = 7.79, d = 0.78
    p: 0.001
    p_relation: "<"
    n: 98 rows (49 participants x 2 feedback conditions)
  - about: LB2 vs LB3
    test: paired t-test
    statistic: t(97) = 5.11, d = 0.52
    p: 0.001
    p_relation: "<"
  - about: LB3 vs LB4
    test: paired t-test
    statistic: t(97) = 2.23, d = 0.23
    p: 0.028
''')

rep('''  - about: Fz negative, Fz positive, Cz negative, Cz positive, Pz negative, Pz positive
    test: Welch t-tests, older against younger
    statistic: t(94.60) = 5.11; t(95.80) = 6.33; t(94.80) = 3.91; t(96) = 6.32; t(78.40) = 3.16; t(95.10) = 8.48
    p: 0.002
    p_relation: "<="
    n: 98 rows (49 participants x 2 feedback conditions)
''','''  - about: Fz negative, Fz positive, Cz negative, Cz positive, Pz positive (older against younger)
    test: Welch t-tests
    statistic: t(94.60) = 5.11; t(95.80) = 6.33; t(94.80) = 3.91; t(96) = 6.32; t(95.10) = 8.48
    p: 0.001
    p_relation: "<"
    n: 98 rows (49 participants x 2 feedback conditions)
  - about: Pz negative (older against younger)
    test: Welch t-test
    statistic: t(78.40) = 3.16, d = 0.63
    p: 0.002
''')

rep('''  - about: Cz vs Pz, negative; positive
    test: paired t-tests
    statistic: t(51) = -4.73, d = -0.66; t(51) = -3.35, d = -0.47
    p: 0.002
    p_relation: "<="
''','''  - about: Cz vs Pz, negative
    test: paired t-test
    statistic: t(51) = -4.73, d = -0.66
    p: 0.001
    p_relation: "<"
  - about: Cz vs Pz, positive
    test: paired t-test
    statistic: t(51) = -3.35, d = -0.47
    p: 0.002
''')

rep('''  - about: Valence; Valence x Feedback Condition
    test: repeated-measures ANOVA, older adults
    statistic: F(1, 22) = 27.86; F(1, 22) = 12.25
    p: 0.002
    p_relation: "<="
''','''  - about: Valence
    test: repeated-measures ANOVA, older adults
    statistic: F(1, 22) = 27.86, partial eta squared 0.56
    p: 0.001
    p_relation: "<"
  - about: Valence x Feedback Condition
    test: repeated-measures ANOVA, older adults
    statistic: F(1, 22) = 12.25, partial eta squared 0.36
    p: 0.002
''')

rep('''  quote: "In addition, main effects for Valence [ F (1, 47) = 54.16, p < 0.001, η p 2 = 0.54] and Channel [ F (2, 94) = 25.79, p < 0.001, η p 2 = 0.35] were observed."''',
'''  quote: "In addition, main effects for Valence [ F (1, 47) = 54.16, p < 0.001, η p 2 = 0.54] and Channel [ F (2, 94) = 25.79, p < 0.001, η p 2 = 0.35] were observed. Further, two-way interactions between Age and Feedback Condition ... Last, interactions between Age, Valence, and Channel [ F (2, 94) = 14.67, p < 0.001, η p 2 = 0.24] and Age, Feedback Condition, and Channel [ F (2, 94) = 3.64, p = 0.030, η p 2 = 0.07] were revealed."''')
rep('''  inferred: The interaction F values are stated in the two sentences after the quoted one, in the
    same paragraph.
''','')
open(p,'w').write(s)
EOF
python tools/claims_check.py claims/braunwarth-2026.yaml paper/10.3389-fnagi.2026.1756618.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -nE '^\s*(- )?[a-z_]+: [^"].*: ' claims/braunwarth-2026.yaml; grep -nE '^\s{4,}[^-#].*: ' claims/braunwarth-2026.yaml | grep -vE '^\S+\s+(- )?[a-z_]+: ' | head; grep -c "—\|rather" claims/braunwarth-2026.yaml
```

```
0
```

**Agent calls Bash**

```bash
python -c "
import yaml;d=yaml.safe_load(open('claims/braunwarth-2026.yaml'))['claims']
print(len(d),sum('quote' in c for c in d),sum('inferred' in c for c in d),sum(len(c.get('statistics',[])) for c in d),sum('criterion' in c for c in d),sum(len(c.get('expected',[])) for c in d))"
```

```
21 20 1 67 21 82
```

**Agent**

I wrote `claims/braunwarth-2026.yaml` and the quote checker passes on it with 0 problems.

**Text read:** the version of record from Europe PMC (PMC13082964, open-access JATS, flattened). It has the main text, Methods, Table 1 and the figure legends. The paper has no supplement and cites none. It links no code: its data statement names only OSF:qm37x. The analyses were done in Matlab with EEGLAB/ERPLAB and then in R. I did not read the PsyArXiv preprint, the PDF or any files in the dataset.

**Counts:**
- 21 claims. 20 have a quote; the sample-size claim has an `inferred` note instead, because its numbers are only in Table 1.
- 67 statistics entries, 82 expected values and 21 criteria (one per claim).
- 4 behavioural claims cover accuracy, 3 cover reaction times, 5 cover the FRN, 5 cover the P3b, and 2 cover the sample and its cognitive tests.
- Tolerances are 10% of each value. The exceptions are counts (exact) and the ERP trial counts, where the reported SD is the tolerance.
- Absence claims are judged on the paper's own test: no FRN effect besides Age, no P3b effect of emotional intensity in younger adults, and the non-significant follow-up comparisons.

**Details the paper leaves open, with the readings named for each:**
- **O1, how follow-up t-tests are formed:** the printed df and Cohen's d show one row per participant for each level of the factors not being compared. That is reading (a); (b) averages each participant over those levels first and is shown as a variant. The printed d values for the FRN learning-half comparisons don't fit this formula.
- **O2, Bonferroni correction:** the Methods say it was applied, but the printed p-values are the uncorrected ones. Readings: (a) uncorrected p < 0.05; (b) Bonferroni within each family of follow-up comparisons.
- **O3, ANOVA sums of squares:** (a) type III or (b) type II. The two can differ because the groups are unequal (26 and 23).
- **O4, Greenhouse-Geisser "if necessary":** (a) applied when Mauchly's test is significant; (b) always applied for factors with more than two levels.
- **O5, timeouts in accuracy:** (a) left out of the count; (b) counted as errors.
- **O6, FRN peak picking:** (a) the window extreme; (b) the ERPLAB local peak.
- **O7, learning halves:** (a) blocks 1–2 against blocks 3–4, which the text best supports; (b) the first and second half of each block.
- **O8, epoch valence:** (a) the valence of the feedback shown; (b) whether the response was correct.
- **O9, 75 µV artifact rejection:** (a) applied to all EEG channels; (b) applied only to the analysed channels. The trial counts the paper reports serve as the check.
- **O10, ICA:** the components were removed "semi manually". Readings: (a) use preprocessed data if the dataset holds it; (b) ICLabel with a 0.9 probability threshold, stated as an assumption.

**Also noted in the file:**
- The direction of every printed t-value fits a level order of first minus second alphabetically (old minus young, negative minus positive, and so on). I inferred this from the numbers and recorded it.
- The older group's mean age is 71.6 in Table 1 but 71.9 in the abstract; the sample claim accepts either.

**Missing:** nothing that a claim needed. No figure values were required beyond those the text states.

## End of run

14 turns, 4 minutes, $1.46 at API prices, result: success.
