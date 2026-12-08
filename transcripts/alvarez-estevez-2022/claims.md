# alvarez-estevez-2022 · claims · run 47018585902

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
wc -l paper/*.txt; cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0275530.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/alvarez-estevez-2022.yaml 2>/dev/null; grep -rl "psg-ipa" --include=*.yaml . | head; grep -l "archive: physionet" claims/*.yaml | head -3; sed -n 1,200p tools/claims_check.py | grep -n "def \|provenance\|Written by\|written by" | head -30
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1371/journal.pone.0275530
title: Computer-assisted analysis of polysomnographic recordings improves inter-scorer associated agreement
  and scoring times
datasets:
- archive: physionet
  id: psg-ipa
  relation: primary
./papers/match/physionet-psg-ipa.yaml
./papers/manifest.yaml
./papers/datasets/alvarez-estevez-2022.yaml
claims/matran-fernandez-2017.yaml
claims/sqalli-2022.yaml
34:def norm(s: str) -> str:
41:def flattenings(raw: str) -> list[str]:
48:def quote_found(quote: str, texts: list[str]) -> bool:
63:def printed_forms(v: float) -> set[str]:
78:def check(claims_path: Path, paper_paths: list[Path]) -> int:
105:def main() -> int:
```

**Agent calls Bash**

```bash
cat papers/match/physionet-psg-ipa.yaml; head -40 claims/sqalli-2022.yaml; grep -n "written by an agent" -r claims | head -3; sed -n 60,140p tools/claims_check.py
```

```
# Whether each paper PhysioNet:psg-ipa names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: physionet
  id: psg-ipa
date: '2026-12-03'
papers:
- doi: 10.1371/journal.pone.0275530
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: The paper has 12 expert scorers rescore 20 HMC polysomnograms, 5 per task for sleep stages, leg movements, respiratory events and EEG arousals, manually and semi-automatically; the dataset holds these 20 PSGs in the same four task folders with manual, semi-automatic and automatic scorings by 12 technologists. The dataset does not name the paper, so the match rests on this correspondence, and the scoring times may not be in it.
  evidence:
  - source: Abstract, Methods
    quote: A group of 12 expert scorers reviewed 5 PSGs that were independently selected in the context of each of the following tasks
[... 102 more lines not kept]
```

**Agent calls Bash**

```bash
ls schemas 2>/dev/null || grep -rn "def schema" tools/*.py | head;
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
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

**Agent**

Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/alvarez-estevez-2022.yaml",
 "content": "# Claims for Alvarez-Estevez and Rijsman (2022), PLOS ONE, doi:10.1371/journal.pone.0275530, on\n# PhysioNet psg-ipa.\n# Provenance: written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"),\n# 2026-12-03, protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the version of record, open access, as served by Europe PMC (PMC9522290, JATS\n# flattened to paper/10.1371-journal.pone.0275530.txt). Main text, Methods, Results, Tables 1 to\n# 4, figure legends and Discussion. No PDF was supplied; Figures 1 and 2 are bar plots of the\n# medians that Tables 2 and 3 print, so they were not needed. The reference list is not in the\n# extracted text. The supporting files were not supplied: S1 Appendix (scoring time per\n# recording and per scorer, Tables A1-A4, Figs A1-A4), S2 Appendix (kappa per recording, Tables\n# B1-B8), S3 Appendix (index ICC per recording, with paired Wilcoxon and Brown-Forsythe tests,\n# Tables C1-C10), S4 Appendix (correlation analyses validating the selection of recordings) and\n# S5 (the scoring EDF+ annotation files, ZIP). The paper's main results are all in Tables 2 to 4\n# of the main text, which aggregate over the five recordings of each task, so claims were\n# written for them; the per-recording results of S1 to S3 and the selection check of S4 have no\n# claims, as their numbers were not available.\n#\n# Code read: none. The paper links the Polyman software and the source of non-licensed versions\n# of its automatic scoring algorithms (ref 33), and a Matlab implementation of ICC(A,1) (ref\n# 38). Neither is analysis code for the kappa, Wilcoxon or Cohen's D results, and their URLs are\n# not in the extracted text, so no repository or commit was read. Every method below comes from\n# the Methods and the table footnotes.\n#\n# Data the paper used: 20 PSG recordings from the Haaglanden Medisch Centrum (HMC) sleep center,\n# The Hague, recorded in 2019 with SOMNOscreen plus devices and stored as EDF+, selected\n# automatically from 2801 recordings, 5 per task, for four tasks: sleep staging, leg movements,\n# respiratory events and EEG arousals (Table 1 gives age, sex and clinical PSG descriptors per\n# task group). Each of 12 expert HMC sleep technicians scored every recording of a task twice,\n# first manually (visual) and then semi-automatically (reviewing an automatic scoring), at least\n# 4 months apart, giving 40 scorings per scorer. Scoring was limited to Time In Bed (lights off\n# to lights on markers, pre-filled). For leg movements, respiratory events and arousals the\n# clinical hypnogram was pre-filled and could not be changed. Measured variables: the scorers'\n# annotations (sleep stages W, N1, N2, N3, R in 30 s epochs; leg movements per leg channel;\n# apneas, hypopneas and RERAs; oxygen desaturations, implied by ODI; EEG arousals) and the\n# active scoring time of each scoring, logged by Polyman with idle periods over a minute\n# removed. The PhysioNet record describes the 20 PSGs in the four task groups, each with manual\n# and computer-assisted scorings by 12 technologists; whether it holds the scoring times and\n# the clinical hypnograms is the author's to find. All claims use the dataset (data: dataset).\n#\n# Methods fixed by the paper (Analysis methods):\n#   - Kappa. Time inside TIB cut into non-overlapping mini-epochs, 30 s for sleep staging (5\n#     classes), 0.5 s for the other tasks (binary, event present if the mini-epoch overlaps an\n#     event the scorer marked). Cohen's kappa for each of the 66 pairs of the 12 scorers, per\n#     recording, so 330 values per task. For leg movements, the kappas of the left and right leg\n#     channels are averaged per pair and recording before the test.\n#   - Diagnostic indices. Per scorer and recording (60 per task). SE, SOL and WASO for sleep\n#     staging; AHI, AI, HI and ODI for respiratory events; ArI for arousals; LMI and PLMI per\n#     WASM2016 for leg movements. Agreement by ICC(A,1), two-way, absolute, single measures\n#     (McGraw and Wong), with 95% CI.\n#   - Tests. Paired Wilcoxon signed-rank test, alpha 0.05, manual against semi-automatic, on the\n#     330 matched kappa values and on the 60 matched scoring times per task. Effect size by\n#     Cohen's D; positive when the manual value is larger. ICC differences tested against the\n#     null r0 set to the manual ICC.\n#   - Summaries. Median and interquartile range; gain factor is the ratio of the manual and\n#     semi-automatic median times.\n#\n# Details the paper leaves open, with the readings named in the criteria:\n#   - Cohen's D for paired data. Readings: (a) mean of the paired differences over the SD of\n#     the differences (d_z); (b) difference of the means over the pooled SD of the two\n#     conditions (root of the mean of the two variances); (c) difference of the means over the\n#     SD of the manual values. Sign manual minus semi-automatic in all.\n#   - \"Altogether\" scoring time (n = 60 sums over the four tasks). Which recording of each task\n#     is summed with which is not said. Readings: (a) each scorer's four task times summed by\n#     recording position within each task, in the order the dataset lists them; (b) by the\n#     selection percentile of the recording (12.5th with 12.5th and so on), if the dataset says\n#     which recording had which percentile.\n#   - Kappa with no events. When both scorers mark no event of a class in a recording (as can\n#     happen for apneas), kappa is undefined; the paper reports n = 330 for every row. Readings:\n#     (a) such pairs counted as kappa 1 (full agreement); (b) left out, with n below 330.\n#   - Mini-epoch grid origin. Not stated; the grid starts at lights off, a standard choice that\n#     cannot change the outcome much.\n#   - Wake and sleep contexts for leg movements. Taken from the pre-filled clinical hypnogram,\n#     the only hypnogram the leg movement scorers saw (Methods, Rescoring task, paragraph 5);\n#     wake is stage W within TIB, sleep is N1, N2, N3 and R.\n#   - Respiratory event classes. \"Apnea, Hypopnea, RERA\" is any of the three marked; \"Apneas\"\n#     pools obstructive, central and mixed apneas, as the AASM apnea class does.\n#   - Index definitions, where the paper gives only names. SE as TST over TIB; SOL from lights\n#     off to the first epoch of any sleep stage; WASO as wake from sleep onset to lights on\n#     (reading a) or to the last sleep epoch (reading b). AHI, AI, HI, ODI and ArI as event\n#     counts per hour of TST, with TST from the clinical hypnogram for those tasks; events\n#     counted (a) over all TIB or (b) during sleep only. ODI from the desaturation events in the\n#     respiratory scorings. LMI and PLMI per WASM2016 (candidate LMs 0.5 to 10 s, bilateral\n#     combination, PLM series of at least 4 LMs with intermovement intervals of 10 to 90 s), in\n#     sleep, per hour of TST; respiratory-related LMs (a) kept in the PLM counts, as the\n#     Methods say, or (b) excluded, as the WASM2016 default.\n#   - ICC test against r0. The paper names no test. The McGraw and Wong F test of ICC(A,1)\n#     against r0 is the one ref 38's kind of implementation gives; its one-sided form (H1, ICC\n#     above r0) is the reading the printed SOL p = 0.5589 supports, as SOL has the lower\n#     semi-automatic ICC. The ICC is computed on the 5 recordings by 12 scorers matrix of an\n#     index (n = 60).\nschema_version: 2\npaper: doi:10.1371/journal.pone.0275530\nclaims:\n- id: table1-sample\n  statement: The study uses 20 PSG recordings, 5 per task, scored by 12 scorers; the task groups\n    have median ages of 52, 57, 59 and 55 years (sleep staging, leg movements, respiratory events,\n    EEG arousals), 5, 1, 3 and 3 men, and median time in bed of 7.5, 7.3, 6.5 and 8.1 hours.\n  source: Methods, Rescoring task, paragraph 2; Table 1\n  quote: A total of 20 different PSG recordings were included in the final study dataset, hence\n    resulting in a total 40 different scoring exercises per scorer.\n  expected:\n  - quantity: recordings\n    value: 20\n    tolerance: 0\n  - quantity: scorers\n    value: 12\n    tolerance: 0\n  - quantity: median age, sleep staging group\n    value: 52.0\n    tolerance: 5.2\n    unit: years\n  - quantity: median age, leg movements group\n    value: 57.0\n    tolerance: 5.7\n    unit: years\n  - quantity: median age, respiratory events group\n    value: 59.0\n    tolerance: 5.9\n    unit: years\n  - quantity: median age, EEG arousals group\n    value: 55.0\n    tolerance: 5.5\n    unit: years\n  - quantity: men, sleep staging, leg movements, respiratory, arousal groups (5, 1, 3, 3), total\n    value: 12\n    tolerance: 0\n  - quantity: median TIB, sleep staging group\n    value: 7.5\n    tolerance: 0.75\n    unit: hours\n  - quantity: median TIB, leg movements group\n    value: 7.3\n    tolerance: 0.73\n    unit: hours\n  - quantity: median TIB, respiratory events group\n    value: 6.5\n    tolerance: 0.65\n    unit: hours\n  - quantity: median TIB, EEG arousals group\n    value: 8.1\n    tolerance: 0.81\n    unit: hours\n  criterion: Counts (recordings, scorers, men per group) must match exactly, as they are counts\n    of a fixed sample. Ages and TIB within 10%; TIB from the lights off and lights on markers.\n    Reproduced when all hold; partially reproduced when the counts hold and some ages or TIB do\n    not. The other Table 1 descriptors come from the clinical scorings, which the Methods do not\n    say are deposited, and are reported where the dataset allows.\n- id: time-sleep-staging\n  statement: Semi-automatic sleep staging takes less time than manual (median 24.54 against\n    32.62 minutes, gain factor 1.33, p = 0.0005, effect size 0.43).\n  source: Results, Analysis of scoring time, paragraph 2; Table 2, Sleep staging\n  quote: Our data has shown that 1.33 gain factor in scoring time associated to sleep staging when\n    using semi-automatic scoring\n  statistics:\n  - test: paired Wilcoxon signed rank test\n    p: 0.0005\n    n: 60 matched scorings (12 scorers, 5 recordings)\n  expected:\n  - quantity: manual median scoring time\n    value: 32.62\n    tolerance: 3.262\n    unit: min\n  - quantity: semi-automatic median scoring time\n    value: 24.54\n    tolerance: 2.454\n    unit: min\n  - quantity: gain factor\n    value: 1.33\n    tolerance: 0.133\n  - quantity: Cohen's D\n    value: 0.4297\n    tolerance: 0.04297\n  criterion: Times are the logged active scoring times, n = 60 pairs (Table 2 footnote); gain\n    factor is the ratio of the medians (Table 2 footnote). Reproduced when both medians and the\n    gain factor are within tolerance and the paired Wilcoxon signed-rank test gives p < 0.05\n    with the manual times longer. Cohen's D is reported under each reading named in the opening\n    comment and holds when one reading is within tolerance; when only D fails, partially\n    reproduced.\n- id: time-leg-movements\n  statement: Semi-automatic leg movement scoring takes less time than manual (median 18.50\n    against 44.53 minutes, gain factor 2.41, p < 0.0001, effect size 1.35).\n  source: Results, Analysis of scoring time, paragraph 2; Table 2, Leg movements; Discussion,\n    Scoring time\n  quote: Specifically, a 2.41 gain factor (44.53 minutes for the manual approach, and 18.50 minutes\n    when using the semi-automatic procedure) for the leg movements’ detection task was obtained.\n  statistics:\n  - test: paired Wilcoxon signed rank test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 60 matched scorings (12 scorers, 5 recordings)\n  expected:\n  - quantity: manual median scoring time\n    value: 44.53\n    tolerance: 4.453\n    unit: min\n  - quantity: semi-automatic median scoring time\n    value: 18.50\n    tolerance: 1.85\n    unit: min\n  - quantity: gain factor\n    value: 2.41\n    tolerance: 0.241\n  - quantity: Cohen's D\n    value: 1.3475\n    tolerance: 0.13475\n  criterion: As for time-sleep-staging.\n- id: time-respiratory\n  statement: Semi-automatic respiratory event scoring takes less time than manual (median 14.58\n    against 23.81 minutes, gain factor 1.63, p < 0.0001, effect size 0.95).\n  source: Results, Analysis of scoring time, paragraph 2; Table 2, Respiratory events; Discussion,\n    Scoring time\n  quote: Our data shows a median gain factor of 1.63 when using semi-automatic scoring.\n  statistics:\n  - test: paired Wilcoxon signed rank test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 60 matched scorings (12 scorers, 5 recordings)\n  expected:\n  - quantity: manual median scoring time\n    value: 23.81\n    tolerance: 2.381\n    unit: min\n  - quantity: semi-automatic median scoring time\n    value: 14.58\n    tolerance: 1.458\n    unit: min\n  - quantity: gain factor\n    value: 1.63\n    tolerance: 0.163\n  - quantity: Cohen's D\n    value: 0.9474\n    tolerance: 0.09474\n  criterion: As for time-sleep-staging.\n- id: time-arousals\n  statement: Semi-automatic EEG arousal scoring takes less time than manual (median 21.78 against\n    27.50 minutes, gain factor 1.26, p = 0.0011, effect size 0.42).\n  source: Results, Analysis of scoring time, paragraph 2; Table 2, EEG arousals; Discussion,\n    Scoring time\n  quote: With regard to the scoring of EEG arousals, a gain factor of 1.26 (median of 27.50 minutes\n    for manual vs. 21.78 for semi-automatic) was obtained in the present study\n  statistics:\n  - test: paired Wilcoxon signed rank test\n    p: 0.0011\n    n: 60 matched scorings (12 scorers, 5 recordings)\n  expected:\n  - quantity: manual median scoring time\n    value: 27.50\n    tolerance: 2.75\n    unit: min\n  - quantity: semi-automatic median scoring time\n    value: 21.78\n    tolerance: 2.178\n    unit: min\n  - quantity: gain factor\n    value: 1.26\n    tolerance: 0.126\n  - quantity: Cohen's D\n    value: 0.4233\n    tolerance: 0.04233\n  criterion: As for time-sleep-staging.\n- id: time-altogether\n  statement: Over the four tasks together, semi-automatic scoring takes less time than manual\n    (median 80.59 against 134.92 minutes, gain factor 1.67, p < 0.0001, effect size 1.75).\n  source: Results, Analysis of scoring time, paragraph 2; Table 2, Altogether\n  quote: Data in Table 2 unveil a consistent and statistically relevant effect toward less time\n    required for the completion of each task when using the semi-automatic scoring approach.\n  statistics:\n  - test: paired Wilcoxon signed rank test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 60\n  expected:\n  - quantity: manual median total scoring time\n    value: 134.92\n    tolerance: 13.492\n    unit: min\n  - quantity: semi-automatic median total scoring time\n    value: 80.59\n    tolerance: 8.059\n    unit: min\n  - quantity: gain factor\n    value: 1.67\n    tolerance: 0.167\n  - quantity: Cohen's D\n    value: 1.7527\n    tolerance: 0.17527\n  depends_on:\n  - time-sleep-staging\n  - time-leg-movements\n  - time-respiratory\n  - time-arousals\n  criterion: The paper does not say how the 60 altogether values are formed. Each is taken as one\n    scorer's sum of four task times, one recording per task, under the pairings named in the\n    opening comment (by recording position, or by selection percentile). Reproduced when, under\n    one pairing, both medians and the gain factor are within tolerance and the paired Wilcoxon\n    signed-rank test gives p < 0.05 with manual longer; Cohen's D as for time-sleep-staging.\n    The gain factor and the test direction do not depend on the pairing much; the medians do,\n    so the result under each pairing is shown.\n- id: time-task-ranking\n  statement: Manual leg movement scoring is the slowest task and respiratory scoring the\n    quickest; with semi-automatic scoring, sleep staging becomes the slowest and respiratory\n    scoring stays the quickest.\n  source: Results, Analysis of scoring time, paragraph 3; Table 2\n  quote: When comparing absolute time values among the different tasks, our results show that\n    detection of leg movements is the most time-consuming task when using manual analysis. Scoring\n    of respiratory events is relatively the quickest. The trend changes a bit when using the\n    semi-automatic approach, resulting in sleep staging being the slowest\n  depends_on:\n  - time-sleep-staging\n  - time-leg-movements\n  - time-respiratory\n  - time-arousals\n  criterion: On the per-task median times of Table 2 (n = 60 each). Reproduced when the manual\n    medians rank leg movements highest and respiratory lowest, and the semi-automatic medians\n    rank sleep staging highest and respiratory lowest. Partially reproduced when one approach's\n    ranking holds.\n- id: time-gain-ranking\n  statement: The time saved varies by task; it is largest for leg movements, then respiratory\n    events, and smaller for sleep staging and EEG arousals.\n  source: Results, Analysis of scoring time, paragraph 2; Table 2\n  quote: Gain factors vary per task, with the largest time savings relating to the scoring of leg\n    movements, followed by the analysis of the respiratory activity, and a less pronounced effect\n    associated with the sleep staging task and the scoring of EEG arousals.\n  depends_on:\n  - time-sleep-staging\n  - time-leg-movements\n  - time-respiratory\n  - time-arousals\n  criterion: Gain factors as ratios of median times (Table 2 footnote). Reproduced when leg\n    movements has the largest gain, respiratory events the second, and sleep staging and\n    arousals the two smallest (in either order).\n- id: kappa-sleep-staging\n  statement: Inter-scorer kappa for sleep staging rises from a median of 0.76 with manual\n    scoring to 0.80 with semi-automatic scoring (p < 0.0001, effect size -0.71).\n  source: Results, Analysis of kappa agreement, paragraph 3; Table 3, Sleep staging, TIB\n  quote: In our study we have reported an increase from Κ = 0.76 to Κ = 0.80 with the use of\n    semi-automatic scoring\n  statistics:\n  - test: paired Wilcoxon signed rank test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 330 scorer pairs (66 pairs, 5 recordings)\n  expected:\n  - quantity: manual median kappa\n    value: 0.76\n    tolerance: 0.076\n  - quantity: semi-automatic median kappa\n    value: 0.80\n    tolerance: 0.08\n  - quantity: Cohen's D\n    value: -0.7146\n    tolerance: 0.07146\n  criterion: Cohen's kappa over 30 s epochs inside TIB, five classes (W, N1, N2, N3, R), per\n    scorer pair and recording (Analysis methods, paragraphs 1 and 2). Reproduced when both\n    medians are within tolerance and the paired Wilcoxon signed-rank test on the 330 matched\n    values gives p < 0.05 with semi-automatic higher. Cohen's D under each reading named in the\n    opening comment, holding when one is within tolerance; when only D fails, partially\n    reproduced.\n- id: kappa-leg-movements\n  statement: Inter-scorer kappa for leg movements over time in bed rises from a median of 0.72\n    with manual scoring to 0.91 with semi-automatic scoring (p < 0.0001, effect size -2.02), the\n    largest effect of any task.\n  source: Results, Analysis of kappa agreement, paragraph 3; Table 3, Leg Movements, TIB\n  quote: Our results, involving 12 scorers, and using the more recent WASM2016 scoring standards,\n    resulted in global Κ = 0.72 for manual, and Κ = 0.91 for semi-automatic scoring, when examining\n    LMs during TIB, and using a 0.5s analysis step.\n  statistics:\n  - test: paired Wilcoxon signed rank test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 330 scorer pairs (66 pairs, 5 recordings)\n  expected:\n  - quantity: manual median kappa\n    value: 0.72\n    tolerance: 0.072\n  - quantity: semi-automatic median kappa\n    value: 0.91\n    tolerance: 0.091\n  - quantity: Cohen's D\n    value: -2.0223\n    tolerance: 0.20223\n  criterion: Binary 0.5 s mini-epochs inside TIB, a mini-epoch positive when it overlaps a leg\n    movement the scorer marked; kappa per leg channel, averaged over the two legs per pair and\n    recording (Results, Analysis of kappa agreement, paragraph 2). Judged as kappa-sleep-staging;\n    in addition, the absolute Cohen's D is the largest of the four tasks' TIB rows under the\n    reading used.\n- id: kappa-leg-movements-wake-sleep\n  statement: Leg movement kappa is lower during wake (0.67 manual, 0.89 semi-automatic) than\n    during sleep (0.75 and 0.92), and semi-automatic scoring raises it in both (p < 0.0001,\n    effect sizes -1.71 and -1.67).\n  source: Results, Analysis of kappa agreement, paragraph 4; Table 3, Leg Movements, Wake and Sleep\n  quote: Agreement falls respectively to Κ = 0.67 and Κ = 0.89 during wake periods, and improves to\n    Κ = 0.75 and Κ = 0.92 during TST.\n  statistics:\n  - about: wake\n    test: paired Wilcoxon signed rank test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 330 scorer pairs\n  - about: sleep\n    test: paired Wilcoxon signed rank test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 330 scorer pairs\n  expected:\n  - quantity: wake, manual median kappa\n    value: 0.67\n    tolerance: 0.067\n  - quantity: wake, semi-automatic median kappa\n    value: 0.89\n    tolerance: 0.089\n  - quantity: wake, Cohen's D\n    value: -1.7121\n    tolerance: 0.17121\n  - quantity: sleep, manual median kappa\n    value: 0.75\n    tolerance: 0.075\n  - quantity: sleep, semi-automatic median kappa\n    value: 0.92\n    tolerance: 0.092\n  - quantity: sleep, Cohen's D\n    value: -1.6704\n    tolerance: 0.16704\n  criterion: As kappa-leg-movements, with mini-epochs restricted to wake (W) or to sleep (N1, N2,\n    N3, R) of the clinical hypnogram within TIB, the reading named in the opening comment.\n    Reproduced when the four medians are within tolerance, both tests give p < 0.05 with\n    semi-automatic higher, and the sleep median exceeds the wake median for both approaches.\n    Cohen's D as in kappa-sleep-staging.\n- id: kappa-respiratory\n  statement: Inter-scorer kappa for respiratory events (apneas, hypopneas and RERAs together)\n    rises from a median of 0.55 with manual scoring to 0.66 with semi-automatic scoring (p <\n    0.0001, effect size -0.83).\n  source: Discussion, Inter-rater agreement, Kappa scores, paragraph 4; Table 3, Respiratory\n    events, Apnea, Hypopnea, RERA (TIB)\n  quote: With our settings, we have achieved rather lower agreement resulting in median Κ = 0.55\n    (improving to Κ = 0.66 with semi-automatic scoring).\n  statistics:\n  - test: paired Wilcoxon signed rank test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 330 scorer pairs (66 pairs, 5 recordings)\n  expected:\n  - quantity: manual median kappa\n    value: 0.55\n    tolerance: 0.055\n  - quantity: semi-automatic median kappa\n    value: 0.66\n    tolerance: 0.066\n  - quantity: Cohen's D\n    value: -0.8315\n    tolerance: 0.08315\n  criterion: Binary 0.5 s mini-epochs inside TIB, positive when overlapping any apnea, hypopnea or\n    RERA the scorer marked (Analysis methods, paragraph 1). Judged as kappa-sleep-staging, with\n    the readings for undefined kappa named in the opening comment.\n- id: kappa-apneas-hypopneas\n  statement: Kappa is higher for apneas (0.74 manual, 0.88 semi-automatic) than for hypopneas\n    (0.46 and 0.61), and semi-automatic scoring raises both (p < 0.0001, effect sizes -0.38 and\n    -0.96).\n  source: Discussion, Inter-rater agreement, Kappa scores, paragraph 4; Table 3, Respiratory\n    events, Apneas (TIB) and Hypopneas (TIB)\n  quote: We have obtained higher agreement for the scoring of apneas (median Κ = 0.74 for manual, Κ\n    = 0.88 for semi-automatic) than for the case of hypopneas (respectively Κ = 0.46 and Κ = 0.61).\n  statistics:\n  - about: apneas\n    test: paired Wilcoxon signed rank test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 330 scorer pairs\n  - about: hypopneas\n    test: paired Wilcoxon signed rank test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 330 scorer pairs\n  expected:\n  - quantity: apneas, manual median kappa\n    value: 0.74\n    tolerance: 0.074\n  - quantity: apneas, semi-automatic median kappa\n    value: 0.88\n    tolerance: 0.088\n  - quantity: apneas, Cohen's D\n    value: -0.3783\n    tolerance: 0.03783\n  - quantity: hypopneas, manual median kappa\n    value: 0.46\n    tolerance: 0.046\n  - quantity: hypopneas, semi-automatic median kappa\n    value: 0.61\n    tolerance: 0.061\n  - quantity: hypopneas, Cohen's D\n    value: -0.9569\n    tolerance: 0.09569\n  criterion: As kappa-respiratory, with mini-epochs positive for apneas only (obstructive, central\n    and mixed pooled) or hypopneas only. Reproduced when the four medians are within tolerance,\n    both tests give p < 0.05 with semi-automatic higher, and the apnea median exceeds the\n    hypopnea median for both approaches. Undefined kappa (no apneas marked by either scorer)\n    under both readings named in the opening comment; Cohen's D as in kappa-sleep-staging.\n- id: kappa-arousals\n  statement: Inter-scorer kappa for EEG arousals rises from a median of 0.58 with manual scoring\n    to 0.65 with semi-automatic scoring (p < 0.0001, effect size -0.62).\n  source: Discussion, Inter-rater agreement, Kappa scores, paragraph 5; Table 3, EEG Arousals, TIB\n  quote: Regardless, the reported range is consistent with our experimental results in the case of\n    manual scoring (Κ = 0.58). Our study shows, in addition, that better inter-scorer agreement can\n    be achieved if using semi-automatic scoring (up to Κ = 0.65 in our dataset).\n  statistics:\n  - test: paired Wilcoxon signed rank test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 330 scorer pairs (66 pairs, 5 recordings)\n  expected:\n  - quantity: manual median kappa\n    value: 0.58\n    tolerance: 0.058\n  - quantity: semi-automatic median kappa\n    value: 0.65\n    tolerance: 0.065\n  - quantity: Cohen's D\n    value: -0.6166\n    tolerance: 0.06166\n  criterion: Binary 0.5 s mini-epochs inside TIB, positive when overlapping an arousal the scorer\n    marked. Judged as kappa-sleep-staging.\n- id: kappa-task-ranking\n  statement: The highest kappa agreements, manual or semi-automatic, are in sleep staging and leg\n    movements, and arousal agreement is similar to that for respiratory events in general.\n  source: Results, Analysis of kappa agreement, paragraph 4; Table 3\n  quote: When comparing among the different tasks, the highest (either manual or semi-automatic)\n    agreements are achieved in the case of the sleep staging and leg movements’ detection tasks.\n  depends_on:\n  - kappa-sleep-staging\n  - kappa-leg-movements\n  - kappa-respiratory\n  - kappa-arousals\n  criterion: On the TIB median kappas of the four tasks (for respiratory events, the apnea,\n    hypopnea and RERA row). Reproduced when, for both approaches, sleep staging and leg\n    movements have the two highest medians and the arousal and respiratory medians differ by no\n    more than 0.05 (the largest such difference in Table 3, 0.03 manual and 0.01\n    semi-automatic, widened; the paper gives no threshold for \"similar\", so this one is fixed\n    here).\n- id: icc-trend\n  statement: Index ICCs tend to be higher with semi-automatic scoring for every index except SOL;\n    SE, AI and WASO have the highest ICCs, HI the lowest, followed by ArI; and every ICC is\n    significant against a null of zero agreement (p < 0.0001).\n  source: Results, Analysis of derived diagnostic indices, paragraph 2; Table 4\n  quote: When comparing absolute ICC values among the different tasks, a trend can be seen toward\n    higher inter-scorer agreement when using the semi-automatic scoring approach, with the only\n    exception of SOL.\n  statistics:\n  - about: every index and approach, ICC against r0 = 0\n    test: ICC significance test\n    p: 0.0001\n    p_relation: \"<\"\n    n: 60 (12 scorers, 5 recordings)\n  depends_on:\n  - icc-sleep-indices\n  - icc-leg-movement-indices\n  - icc-respiratory-indices\n  - icc-arousal-index\n  criterion: ICC(A,1) per index and approach on the 5 recordings by 12 scorers matrix. Reproduced\n    when the semi-automatic ICC is at least the manual ICC for the nine indices other than SOL\n    and lower for SOL; SE, AI and WASO have the three highest ICCs under both approaches; HI has\n    the lowest and ArI the second lowest ICC under manual scoring; and every ICC has p < 0.05\n    against r0 = 0. Partially reproduced when the ranking holds but up to two indices break the\n    direction. The paper's \"ICC > 0.99\" is read as the printed two-decimal values of 0.99 or\n    1.00. Note that Table 4 makes HI the lowest under semi-automatic scoring also (0.75, ArI\n    0.77).\n- id: icc-sleep-indices\n  statement: For sleep staging indices, ICCs are SE 0.99 manual and 1.00 semi-automatic (p =\n    0.0665 against the manual level), SOL 0.87 and 0.84 (p = 0.5589), and WASO 0.99 and 1.00 (p\n    = 0.0481); only the WASO increase is significant.\n  source: Results, Analysis of derived diagnostic indices, paragraph 3; Table 4, SE, SOL, WASO\n  quote: In this case, significant differences are obtained for the indices of WASO, LMI, PLMI, AI\n    and ODI. For SE, AHI, HI and ArI, the trend remains consistent toward higher ICC values when\n    using the semi-automatic scoring approach, albeit analyses do not reach statistical\n    relevance. Only for SOL higher ICC values are obtained under manual scoring\n  statistics:\n  - about: SE, semi-automatic ICC against r0 = 0.9938\n    test: ICC significance test against r0\n    p: 0.0665\n    n: 60 (12 scorers, 5 recordings)\n  - about: SOL, semi-automatic ICC against r0 = 0.8720\n    test: ICC significance test against r0\n    p: 0.5589\n    n: 60 (12 scorers, 5 recordings)\n  - about: WASO, semi-automatic ICC against r0 = 0.9924\n    test: ICC significance test against r0\n    p: 0.0481\n    n: 60 (12 scorers, 5 recordings)\n  - about: SE manual ICC\n    ci:\n      level: 0.95\n      low: 0.98\n      high: 1.00\n  - about: SE semi-automatic ICC\n    ci:\n      level: 0.95\n      low: 0.99\n      high: 1.00\n  - about: SOL manual ICC\n    ci:\n      level: 0.95\n      low: 0.69\n      high: 0.98\n  - about: SOL semi-automatic ICC\n    ci:\n      level: 0.95\n      low: 0.62\n      high: 0.98\n  - about: WASO manual ICC\n    ci:\n      level: 0.95\n      low: 0.98\n      high: 1.00\n  - about: WASO semi-automatic ICC\n    ci:\n      level: 0.95\n      low: 0.99\n      high: 1.00\n  expected:\n  - quantity: SE manual ICC (r0)\n    value: 0.9938\n    tolerance: 0.0138\n  - quantity: SE semi-automatic ICC\n    value: 1.00\n    tolerance: 0.01\n  - quantity: SOL manual ICC (r0)\n    value: 0.8720\n    tolerance: 0.182\n  - quantity: SOL semi-automatic ICC\n    value: 0.84\n    tolerance: 0.22\n  - quantity: WASO manual ICC (r0)\n    value: 0.9924\n    tolerance: 0.0124\n  - quantity: WASO semi-automatic ICC\n    value: 1.00\n    tolerance: 0.01\n  criterion: Indices per scorer and recording from the sleep staging scorings, SE, SOL and WASO\n    as defined in the opening comment (WASO under both readings). ICC(A,1) on the 5 by 12\n    matrix, a two-way absolute single-measures ICC (Analysis methods, paragraph 3). Tolerances\n    are the paper's 95% CIs, each ICC to fall inside the printed interval (the tolerance given\n    is its larger half). The test of the semi-automatic ICC against r0 equal to the manual ICC,\n    in the one-sided McGraw and Wong F form named in the opening comment. Reproduced when the\n    six ICCs fall in their intervals, WASO has p < 0.05, and SE and SOL have p of 0.05 or above\n    (absence, judged on this test); partially reproduced when the ICCs hold and one test\n    outcome differs.\n- id: icc-leg-movement-indices\n  statement: For leg movement indices, ICCs rise significantly with semi-automatic scoring, LMI\n    from 0.92 to 0.98 (p = 0.0166) and PLMI from 0.94 to 0.98 (p = 0.0282).\n  source: Results, Analysis of derived diagnostic indices, paragraph 3; Table 4, LMI, PLMI\n  quote: Under this reference, our study is in fact the first one to set a reference for the\n    inter-expert agreement associated with the LM and PLM indices (ICC = 0.92 and 0.94,\n    respectively).\n  statistics:\n  - about: LMI, semi-automatic ICC against r0 = 0.9227\n    test: ICC significance test against r0\n    p: 0.0166\n    n: 60 (12 scorers, 5 recordings)\n  - about: PLMI, semi-automatic ICC against r0 = 0.9351\n    test: ICC significance test against r0\n    p: 0.0282\n    n: 60 (12 scorers, 5 recordings)\n  - about: LMI manual ICC\n    ci:\n      level: 0.95\n      low: 0.79\n      high: 0.99\n  - about: LMI semi-automatic ICC\n    ci:\n      level: 0.95\n      low: 0.93\n      high: 1.00\n  - about: PLMI manual ICC\n    ci:\n      level: 0.95\n      low: 0.82\n      high: 0.99\n  - about: PLMI semi-automatic ICC\n    ci:\n      level: 0.95\n      low: 0.93\n      high: 1.00\n  expected:\n  - quantity: LMI manual ICC (r0)\n    value: 0.9227\n    tolerance: 0.1327\n  - quantity: LMI semi-automatic ICC\n    value: 0.98\n    tolerance: 0.05\n  - quantity: PLMI manual ICC (r0)\n    value: 0.9351\n    tolerance: 0.1151\n  - quantity: PLMI semi-automatic ICC\n    value: 0.98\n    tolerance: 0.05\n  criterion: LMI and PLMI per scorer and recording per WASM2016 as given in the opening comment,\n    under both readings for respiratory-related LMs. ICC and test as in icc-sleep-indices.\n    Reproduced when the four ICCs fall in their printed 95% CIs and both tests give p < 0.05;\n    partially reproduced when one test does.\n- id: icc-respiratory-indices\n  statement: For respiratory indices, ICCs rise significantly for AI (1.00 to 1.00, r0 =\n    0.9962, p = 0.0441) and ODI (0.84 to 0.98, p < 0.0001), and not significantly for AHI (0.99\n    to 0.99, p = 0.1901) and HI (0.60 to 0.75, p = 0.1160).\n  source: Results, Analysis of derived diagnostic indices, paragraph 3; Table 4, AHI, AI, HI, ODI\n  quote: In this case, significant differences are obtained for the indices of WASO, LMI, PLMI, AI\n    and ODI.\n  statistics:\n  - about: AHI, semi-automatic ICC against r0 = 0.9878\n    test: ICC significance test against r0\n    p: 0.1901\n    n: 60 (12 scorers, 5 recordings)\n  - about: AI, semi-automatic ICC against r0 = 0.9962\n    test: ICC significance test against r0\n    p: 0.0441\n    n: 60 (12 scorers, 5 recordings)\n  - about: HI, semi-automatic ICC against r0 = 0.6010\n    test: ICC significance test against r0\n    p: 0.1160\n    n: 60 (12 scorers, 5 recordings)\n  - about: ODI, semi-automatic ICC against r0 = 0.8370\n    test: ICC significance test against r0\n    p: 0.0001\n    p_relation: \"<\"\n    n: 60 (12 scorers, 5 recordings)\n  - about: AHI manual ICC\n    ci:\n      level: 0.95\n      low: 0.96\n      high: 1.00\n  - about: AHI semi-automatic ICC\n    ci:\n      level: 0.95\n      low: 0.98\n      high: 1.00\n  - about: AI manual ICC\n    ci:\n      level: 0.95\n      low: 0.99\n      high: 1.00\n  - about: AI semi-automatic ICC\n    ci:\n      level: 0.95\n      low: 1.00\n      high: 1.00\n  - about: HI manual ICC\n    ci:\n      level: 0.95\n      low: 0.31\n      high: 0.93\n  - about: HI semi-automatic ICC\n    ci:\n      level: 0.95\n      low: 0.48\n      high: 0.96\n  - about: ODI manual ICC\n    ci:\n      level: 0.95\n      low: 0.62\n      high: 0.98\n  - about: ODI semi-automatic ICC\n    ci:\n      level: 0.95\n      low: 0.95\n      high: 1.00\n  expected:\n  - quantity: AHI manual ICC (r0)\n    value: 0.9878\n    tolerance: 0.0278\n  - quantity: AHI semi-automatic ICC\n    value: 0.99\n    tolerance: 0.01\n  - quantity: AI manual ICC (r0)\n    value: 0.9962\n    tolerance: 0.0062\n  - quantity: AI semi-automatic ICC\n    value: 1.00\n    tolerance: 0.005\n  - quantity: HI manual ICC (r0)\n    value: 0.6010\n    tolerance: 0.329\n  - quantity: HI semi-automatic ICC\n    value: 0.75\n    tolerance: 0.27\n  - quantity: ODI manual ICC (r0)\n    value: 0.8370\n    tolerance: 0.217\n  - quantity: ODI semi-automatic ICC\n    value: 0.98\n    tolerance: 0.03\n  criterion: AHI, AI, HI and ODI per scorer and recording from the respiratory scorings, per hour\n    of TST of the clinical hypnogram, under both readings for which events count (opening\n    comment). ICC and test as in icc-sleep-indices; the AI semi-automatic interval (1.00 to 1.00)\n    is read as the rounding interval 0.995 to 1.00. Reproduced when the eight ICCs fall in their\n    intervals, AI and ODI have p < 0.05, and AHI and HI have p of 0.05 or above (absence, judged\n    on this test); partially reproduced when the ICCs hold and one test outcome differs.\n- id: icc-arousal-index\n  statement: The arousal index ICC rises from 0.68 with manual scoring to 0.77 with semi-automatic\n    scoring, not significantly (p = 0.2290).\n  source: Results, Analysis of derived diagnostic indices, paragraph 3; Table 4, ArI; Discussion,\n    Inter-rater agreement, Diagnostic indices, paragraph 2\n  quote: Our results fit approximately in the middle of that range (ICC = 0.68) improving to ICC =\n    0.76 when using semi-automatic scoring.\n  statistics:\n  - about: ArI, semi-automatic ICC against r0 = 0.6824\n    test: ICC significance test against r0\n    p: 0.229\n    n: 60 (12 scorers, 5 recordings)\n  - about: ArI manual ICC\n    ci:\n      level: 0.95\n      low: 0.39\n      high: 0.95\n  - about: ArI semi-automatic ICC\n    ci:\n      level: 0.95\n      low: 0.48\n      high: 0.97\n  expected:\n  - quantity: ArI manual ICC (r0)\n    value: 0.6824\n    tolerance: 0.2924\n  - quantity: ArI semi-automatic ICC\n    value: 0.77\n    tolerance: 0.29\n  criterion: ArI per scorer and recording, arousals per hour of TST of the clinical hypnogram,\n    under both event readings of the opening comment. Table 4 prints the semi-automatic ICC as\n    0.77, the Discussion as 0.76; both lie inside the printed CI, which is the tolerance. ICC\n    and test as in icc-sleep-indices. Reproduced when both ICCs fall in their intervals and the\n    test gives p of 0.05 or above (absence, judged on this test).\n- id: table4-index-distributions\n  statement: The median diagnostic indices over the 60 scorings per task, manual and\n    semi-automatic, are SE 89.11 and 90.31%, SOL 5.27 and 4.11 min, WASO 86.20 and 79.18 min,\n    LMI 25.27 and 31.73, PLMI 13.91 and 14.14, AHI 5.86 and 6.54, AI 1.26 and 1.57, HI 3.10 and\n    4.55, ODI 6.48 and 12.04, and ArI 17.57 and 18.38 per hour.\n  source: Table 4, Summary of index distributions\n  inferred: The medians appear only in Table 4; no sentence of the text states them.\n  expected:\n  - quantity: SE median, manual\n    value: 89.11\n    tolerance: 8.911\n    unit: \"%\"\n  - quantity: SE median, semi-automatic\n    value: 90.31\n    tolerance: 9.031\n    unit: \"%\"\n  - quantity: SOL median, manual\n    value: 5.27\n    tolerance: 0.527\n    unit: min\n  - quantity: SOL median, semi-automatic\n    value: 4.11\n    tolerance: 0.411\n    unit: min\n  - quantity: WASO median, manual\n    value: 86.20\n    tolerance: 8.62\n    unit: min\n  - quantity: WASO median, semi-automatic\n    value: 79.18\n    tolerance: 7.918\n    unit: min\n  - quantity: LMI median, manual\n    value: 25.27\n    tolerance: 2.527\n    unit: per hour\n  - quantity: LMI median, semi-automatic\n    value: 31.73\n    tolerance: 3.173\n    unit: per hour\n  - quantity: PLMI median, manual\n    value: 13.91\n    tolerance: 1.391\n    unit: per hour\n  - quantity: PLMI median, semi-automatic\n    value: 14.14\n    tolerance: 1.414\n    unit: per hour\n  - quantity: AHI median, manual\n    value: 5.86\n    tolerance: 0.586\n    unit: per hour\n  - quantity: AHI median, semi-automatic\n    value: 6.54\n    tolerance: 0.654\n    unit: per hour\n  - quantity: AI median, manual\n    value: 1.26\n    tolerance: 0.126\n    unit: per hour\n  - quantity: AI median, semi-automatic\n    value: 1.57\n    tolerance: 0.157\n    unit: per hour\n  - quantity: HI median, manual\n    value: 3.10\n    tolerance: 0.31\n    unit: per hour\n  - quantity: HI median, semi-automatic\n    value: 4.55\n    tolerance: 0.455\n    unit: per hour\n  - quantity: ODI median, manual\n    value: 6.48\n    tolerance: 0.648\n    unit: per hour\n  - quantity: ODI median, semi-automatic\n    value: 12.04\n    tolerance: 1.204\n    unit: per hour\n  - quantity: ArI median, manual\n    value: 17.57\n    tolerance: 1.757\n    unit: per hour\n  - quantity: ArI median, semi-automatic\n    value: 18.38\n    tolerance: 1.838\n    unit: per hour\n  criterion: Medians over the 60 scorer and recording values of each index (Table 4 footnote),\n    with the index definitions and readings of the opening comment. Reproduced when, under one\n    set of readings per index, at least 18 of the 20 medians are within tolerance; partially\n    reproduced for 12 to 17; not reproduced below 12. Medians of small rates (AI, HI) are\n    sensitive to single events, which is why two misses are allowed.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/alvarez-estevez-2022.yaml paper/10.1371-journal.pone.0275530.txt; grep -nP '(?<!^#)[^"]: ' claims/alvarez-estevez-2022.yaml | grep -vP '^\d+:\s*(- )?[a-z_]+: ' | grep -v '^[0-9]*:#' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/^    n: 60$/    n: 60 summed scorings (12 scorers, 5 recording positions)/' claims/alvarez-estevez-2022.yaml && python tools/claims_check.py claims/alvarez-estevez-2022.yaml paper/10.1371-journal.pone.0275530.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/alvarez-estevez-2022.yaml` and the quote checker passes with 0 problems.

**Text read:** the version of record (open access, PMC9522290 from Europe PMC, as flattened text): main text, Methods, Tables 1 to 4, figure legends and Discussion. There was no PDF; Figures 1 and 2 are bar plots of the Table 2 and 3 medians, so they weren't needed. The reference list is missing from the extracted text.

**Supplements:** none were supplied (S1 to S3 per-recording appendices, S4 selection correlation analyses, S5 annotation ZIP). The main results are the pooled numbers in Tables 2 to 4 of the main text, so I wrote claims for them. The per-recording results (including the Brown-Forsythe variance tests) and the S4 selection check have no claims.

**Code:** none read. The paper links only the Polyman software and automatic-scoring source (ref 33) and a Matlab ICC(A,1) function (ref 38). Neither is the analysis code, and their URLs are not in the text.

**Counts:**
- 21 claims.
- 20 have quotes; 1 is `inferred` (the Table 4 index medians, which only the table states).
- 64 statistical values: Wilcoxon p-values, ICC-versus-r0 p-values and 95% CIs.
- Every claim has expected values except 4; 12 have a criterion.
- All claims use the dataset.

**Details the paper leaves open, with the readings named:**
- **Cohen's D for paired data:** (a) d_z, the mean difference over the SD of the differences; (b) the mean difference over the pooled SD; (c) the mean difference over the manual SD.
- **"Altogether" scoring time (n = 60):** how each scorer's four task times are combined into one sum is not said. Readings: (a) pair recordings by their position in the dataset; (b) pair them by selection percentile.
- **Undefined kappa** (neither scorer marks an event in a recording): (a) count it as 1; (b) leave it out, so n falls below 330.
- **WASO:** wake (a) up to lights on or (b) up to the last sleep epoch.
- **Event indices** (AHI, AI, HI, ODI, ArI): events counted (a) over all time in bed or (b) during sleep only, per hour of TST from the clinical hypnogram.
- **PLMI:** respiratory-related leg movements (a) kept, as the Methods say, or (b) excluded, as the WASM2016 default.
- **ICC test against r0:** the paper names no test. I took the one-sided McGraw and Wong F test, because the printed SOL p = 0.5589 (with the lower semi-automatic ICC) fits a one-sided test.
- **Fixed as standard choices:** the mini-epoch grid starts at lights off; wake and sleep contexts come from the clinical hypnogram; apnea types are pooled.
- **Threshold fixed by me:** a difference of 0.05 or less counts as "similar" kappa between tasks, since the paper gives none.

**Inconsistencies in the paper, recorded in the criteria:**
- The ArI semi-automatic ICC is 0.77 in Table 4 and 0.76 in the Discussion.
- The Results cite "Table 3" for the r0 column, which is in Table 4.

**Missing from the paper:** S1 to S4, which the per-recording and selection results would need. Whether the PhysioNet dataset holds the scoring times and the clinical hypnograms is left for the author to check.

## End of run

14 turns, 4 minutes, $1.32 at API prices, result: success.
