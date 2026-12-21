# cross-2024 · claims · run 50733514472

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
 "limit": 156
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
[... 136 more lines not kept]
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
 "file_path": "paper/10.1038-s41598-024-72659-7.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd paper; wc -l *.txt; sed -n '139,400p' 10.1038-s41598-024-72659-7.txt | cut -c1-6000
```

```
5079 10.1038-s41598-024-72659-7.txt
The final result to consider from the ToM network concerns the opposite pattern: greater responses to synchronous than asynchronous movements. Portions of both the dorsal and ventral medial prefrontal cortex (dmPFC and vmPFC; centered on the midline) showed this response profile. We return to Shamay-Tsoory and colleagues’ model for maintaining forms of interpersonal alignment, including movement synchrony 17 . When individuals engage in a high degree of movement synchrony, a collection of brain regions implicated in reward processing (including the ventromedial prefrontal cortex; vmPFC) come online, ostensibly in response to the pleasantness or enjoyment brought about by not having fallen out of sync with the other person. The role for prefrontal cortex (including dorsomedial and ventromedial portions) when engaging in movement synchrony and experiencing the social reward has been further corroborated by recent work involving brain imaging with fNIRS 50 – 52 . Our data are among the first to show that watching synchronous dyadic movements enhances the engagement of these regions compared to asynchronous movement. However, as we discuss in the following paragraph, our data do not enable us to conclude that enjoyment ratings (which can be thought of as one measure of the reward value observers derive from these movements) predict responses within the dorsal and ventral portions of the mPFC (see also Fig. 5 ). As such, it is possible these portions of the mPFC are performing another role than encoding the reward value for observers, or the relationship between movement synchrony, self-reported enjoyment, and mPFC engagement is more subtle, nuanced, or complex than what we can capture with the present study.

## Ratings of togetherness predict activity in AON, but only for asynchronous movements

The final set of results to consider concerns the correlations between the behavioural evaluations of movement enjoyment and togetherness, a
[... 257 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; awk 'NR>=400' 10.1038-s41598-024-72659-7.txt | tr '\n' '|' | sed 's/ |/|/g' | fold -w 4000 | head -c 60000
```

```
<persisted-output>
Output too large (39KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ba08f3c-cdcd-4cbc-86ae-3210defd9bd0/tool-results/b629bouo9.txt

Preview (first 2KB):
1.64 sid|0.91 sid||0.44 year|0.02 year|ICC|0.85|0.60|N|105 sid|105 sid||2 year|2 year|Observations|420|420|Marginal R2 /|Conditional R2|0.073 / 0.861|0.369 / 0.751|||Supplementary Table 1b. Behavioural experiment – Posthoc tests for liking and togetherness linear mixed models.||Contrast (liking)|estimate|SE|df|t.ratio|p.value|(gaze.c-0.5 sync.c-0.5) - (gaze.c0.5 sync.c-0.5)|-0.0763|0.0839915|318.0272|-0.9090107|0.8000602|(gaze.c-0.5 sync.c-0.5) - (gaze.c-0.5 sync.c0.5)|-0.8004|0.0839915|318.0272|-9.5294935|0.0000000|(gaze.c-0.5 sync.c-0.5) - gaze.c0.5 sync.c0.5|-0.9120|0.0839915|318.0272|-10.8580476|0.0000000|(gaze.c0.5 sync.c-0.5) - (gaze.c-0.5 sync.c0.5)|-0.7240|0.0839915|318.0272|-8.6204829|0.0000000|(gaze.c0.5 sync.c-0.5) - gaze.c0.5 sync.c0.5|-0.8356|0.0839915|318.0272|-9.9490369|0.0000000|(gaze.c-0.5 sync.c0.5) - gaze.c0.5 sync.c0.5|-0.1116|0.0839915|318.0272|-1.3285541|0.5454079||Contrast (togetherness)|estimate|SE|df|t.ratio|p.value|(gaze.c-0.5 sync.c-0.5) - (gaze.c0.5 sync.c-0.5)|-0.3745|0.1097206|63.1579|-3.413214|0.0060448|(gaze.c-0.5 sync.c-0.5) - (gaze.c-0.5 sync.c0.5)|-0.9905|0.1097206|63.1579|-9.027473|0.0000000|(gaze.c-0.5 sync.c-0.5) - gaze.c0.5 sync.c0.5|-1.4045|0.1097206|63.1579|-12.800692|0.0000000|(gaze.c0.5 sync.c-0.5) - (gaze.c-0.5 sync.c0.5)|-0.6160|0.1097206|63.1579|-5.614259|0.0000028|(gaze.c0.5 sync.c-0.5) - gaze.c0.5 sync.c0.5|-1.0300|0.1097206|63.1579|-9.387478|0.0000000|(gaze.c-0.5 sync.c0.5) - gaze.c0.5 sync.c0.5|-0.4140|0.1097206|63.1579|-3.773219|0.0019842|||||=== page 2 ===|Supplementary Table 2a.  fMRI experiment – Statistical estimates from the linear mixed effects model, separately|for liking and togetherness ratings.|| |liking|togetherness|Predictors|Estimates|CI|Statistic|p|Estimates|CI|Statistic|p|(
[... 2 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ba08f3c-cdcd-4cbc-86ae-3210defd9bd0/tool-results/b629bouo9.txt"
}
```

```
1	1.64 sid|0.91 sid||0.44 year|0.02 year|ICC|0.85|0.60|N|105 sid|105 sid||2 year|2 year|Observations|420|420|Marginal R2 /|Conditional R2|0.073 / 0.861|0.369 / 0.751|||Supplementary Table 1b. Behavioural experiment – Posthoc tests for liking and togetherness linear mixed models.||Contrast (liking)|estimate|SE|df|t.ratio|p.value|(gaze.c-0.5 sync.c-0.5) - (gaze.c0.5 sync.c-0.5)|-0.0763|0.0839915|318.0272|-0.9090107|0.8000602|(gaze.c-0.5 sync.c-0.5) - (gaze.c-0.5 sync.c0.5)|-0.8004|0.0839915|318.0272|-9.5294935|0.0000000|(gaze.c-0.5 sync.c-0.5) - gaze.c0.5 sync.c0.5|-0.9120|0.0839915|318.0272|-10.8580476|0.0000000|(gaze.c0.5 sync.c-0.5) - (gaze.c-0.5 sync.c0.5)|-0.7240|0.0839915|318.0272|-8.6204829|0.0000000|(gaze.c0.5 sync.c-0.5) - gaze.c0.5 sync.c0.5|-0.8356|0.0839915|318.0272|-9.9490369|0.0000000|(gaze.c-0.5 sync.c0.5) - gaze.c0.5 sync.c0.5|-0.1116|0.0839915|318.0272|-1.3285541|0.5454079||Contrast (togetherness)|estimate|SE|df|t.ratio|p.value|(gaze.c-0.5 sync.c-0.5) - (gaze.c0.5 sync.c-0.5)|-0.3745|0.1097206|63.1579|-3.413214|0.0060448|(gaze.c-0.5 sync.c-0.5) - (gaze.c-0.5 sync.c0.5)|-0.9905|0.1097206|63.1579|-9.027473|0.0000000|(gaze.c-0.5 sync.c-0.5) - gaze.c0.5 sync.c0.5|-1.4045|0.1097206|63.1579|-12.800692|0.0000000|(gaze.c0.5 sync.c-0.5) - (gaze.c-0.5 sync.c0.5)|-0.6160|0.1097206|63.1579|-5.614259|0.0000028|(gaze.c0.5 sync.c-0.5) - gaze.c0.5 sync.c0.5|-1.0300|0.1097206|63.1579|-9.387478|0.0000000|(gaze.c-0.5 sync.c0.5) - gaze.c0.5 sync.c0.5|-0.4140|0.1097206|63.1579|-3.773219|0.0019842|||||=== page 2 ===|Supplementary Table 2a.  fMRI experiment – Statistical estimates from the linear mixed effects model, separately|for liking and togetherness ratings.|| |liking|togetherness|Predictors|Estimates|CI|Statistic|p|Estimates|CI|Statistic|p|(Intercept)|2.58|2.46 – 2.69|43.70|<0.001|2.73|2.59 – 2.88|37.83|<0.001|Synchrony|0.63|0.49 – 0.77|8.97|<0.001|1.01|0.86 – 1.16|13.36|<0.001|Gaze Direction|0.13|-0.01 – 0.27|1.91|0.059|0.39|0.24 – 0.54|5.21|<0.001|Age|-0.08|-0.20 –
[... 6 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/5ba08f3c-cdcd-4cbc-86ae-3210defd9bd0/tool-results/b629bouo9.txt",
 "offset": 8
}
```

```
8	1.30|3.55|0.001|0.19|-0.20, 0.57|0.98|0.330|1.29|0.91, 1.67|6.73|<0.001|1.84|1.43, 2.26|8.83|<0.001|3.33|2.56, 4.11|8.55|<0.001|0.47|0.12, 0.82|2.65|0.010|gaze.c|0.16|-0.04, 0.35|1.61|0.112|0.12|-0.07, 0.31|1.30|0.196|0.05|-0.13, 0.22|0.55|0.585|0.09|-0.14, 0.31|0.77|0.444|0.06|-0.23, 0.34|0.39|0.694|0.03|-0.13, 0.18|0.33|0.743|sync.c|0.07|-0.17, 0.31|0.60|0.552|0.01|-0.22, 0.24|0.13|0.899|-0.33|-0.54, -0.12|-3.09|0.003|-0.04|-0.31, 0.23|-0.30|0.763|-0.21|-0.56, 0.14|-1.20|0.233|-0.15|-0.33, 0.04|-1.56|0.122|sync.c:gaze.c|0.15|-0.19, 0.49|0.87|0.387|0.09|-0.25, 0.43|0.53|0.598|0.14|-0.17, 0.44|0.88|0.382|-0.03|-0.43, 0.36|-0.16|0.875|-0.07|-0.58, 0.44|-0.27|0.787|0.13|-0.14, 0.40|0.95|0.348|togetherness.c|-0.04|-0.18, 0.09|-0.62|0.535|0.01|-0.12, 0.15|0.22|0.828|0.12|-0.00, 0.24|1.99|0.051|0.10|-0.05, 0.26|1.33|0.187|0.15|-0.05, 0.35|1.46|0.149|0.08|-0.02, 0.19|1.53|0.131|togetherness.c:gaze.c|-0.06|-0.23, 0.11|-0.69|0.493|-0.08|-0.25, 0.08|-1.01|0.318|-0.08|-0.23, 0.07|-1.03|0.309|0.09|-0.11, 0.28|0.90|0.370|0.02|-0.23, 0.26|0.12|0.903|-0.08|-0.21, 0.06|-1.16|0.249|togetherness.c:sync.c|-0.14|-0.33, 0.04|-1.58|0.119|-0.08|-0.26, 0.10|-0.89|0.379|-0.17|-0.33, -0.01|-2.09|0.040|-0.03|-0.24, 0.17|-0.33|0.740|-0.10|-0.37, 0.16|-0.78|0.441|-0.20|-0.34, -0.05|-2.74|0.008|togetherness.c:sync.c:gaze.c|-0.16|-0.51, 0.18|-0.94|0.350|-0.07|-0.41, 0.27|-0.42|0.674|0.06|-0.25, 0.38|0.40|0.689|-0.21|-0.61, 0.19|-1.04|0.300|0.07|-0.44, 0.59|0.28|0.778|0.05|-0.22, 0.33|0.38|0.702|Random Effects|σ2|0.05|0.05|0.04|0.07|0.11|0.03|τ00|1.07 sid|0.70 sid|0.70 sid|0.82 sid|2.96 sid|0.60 sid|ICC|0.95|0.94|0.95|0.92|0.96|0.95|N|20 sid|20 sid|20 sid|20 sid|20 sid|20 sid|Observations|80|80|80|80|80|80|Marginal R2 / |Conditional R2|0.004 / 0.955|0.006 / 0.936|0.026 / 0.947|0.013 / 0.926|0.006 / 0.964|0.015 / 0.951||||||=== page 19 ===|Supplementary Table 8a. Linear mixed models for TOM responses with liking x synchrony x gaze direction included as fixed effects in the model.|| |dMPFC|left S
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls papers/datasets/ | grep -i cross; cat papers/datasets/cross-2024.yaml 2>/dev/null; grep -rl "byje6" --include=*.yaml . | head; python tools/claims_check.py --help 2>&1 | head -20
```

```
cross-2024.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41598-024-72659-7
title: Mutual gaze and movement synchrony boost observers’ enjoyment and perception of togetherness when
  watching dance duets
datasets:
- archive: osf
  id: byje6
  relation: primary
./papers/manifest.yaml
./papers/match/osf-byje6.yaml
./papers/datasets/cross-2024.yaml
./papers/triage.yaml
Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat papers/match/osf-byje6.yaml; grep -n -B2 -A10 "byje6" papers/triage.yaml | head -40; ls schemas; python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1)[:6000])"
```

```
# Whether each paper OSF:byje6 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: osf
  id: byje6
date: '2026-12-21'
papers:
- doi: 10.1038/s41598-024-72659-7
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names OSF:byje6 and no other dataset.
285-    not_papers:
286-      10.31234/osf.io/9j5sx_v3: The PsyArXiv preprint of 10.1016/j.bpsgos.2025.100645, which replaces it.
287:  osf-byje6:
[... 216 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d['\$defs'],indent=1)); print(json.dumps(d['properties'].get('checks',{}),indent=1)[:800])"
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
[... 123 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in $(grep -L "^dataset:" claims/*.yaml | head -3); do echo "== $f"; head -40 $f; done
```

```
== claims/adams-2017.yaml
# Claims for Adams (2017), PLoS ONE 12(11), e0188226, on PhysioNet tappy (Tappy Keystroke Data).
# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-12-03,
# protocol pilot-20 (docs/protocol.md, Reader).
#
# Text read: the version of record as served by Europe PMC (PMC5708704, open access JATS,
# flattened to paper/10.1371-journal.pone.0188226.txt), with Introduction, Materials and
# methods, Results and discussion, Conclusion, Tables 1 to 9 and the figure legends. The paper
# has no supplement. No PDF was available. The two display equations (Eq 1, the n-tuple
# sequence, and Eq 2, the weighted combination of probabilities) were lost in extraction; the
# sentences around Eq 2 say it is a weighted mean of the Hold and Latency probabilities with
# Wt = 1.2 on Latency, and its exact form is named as open below. Figs 1 to 9 are images; Fig 3
# (the keyboard area captured) is described in the text only.
#
# Code: the paper links no code. Features were extracted by a custom VB.NET application with the
# Math.NET Numerics library, and the classification used Python and scikit-learn with default
# parameters (Materials and methods, Data analysis and Data reliability and cross-validation);
# neither program is published.
#
# Data the paper used.
[... 103 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/cross-2024.yaml",
 "content": "# Claims for Cross, Darda, Moffat, Muñoz, Humphries & Kirsch (2024), Scientific Reports 14,\n# \"Mutual gaze and movement synchrony boost observers' enjoyment and perception of togetherness\n# when watching dance duets\", doi:10.1038/s41598-024-72659-7, on OSF:byje6 (\"Double Dance\").\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-21,\n# protocol as stated in docs/protocol.md (Reader), version pilot-20.\n#\n# Text read: the version of record, open access, as served by Europe PMC (PMC11473960, JATS\n# flattened to paper/10.1038-s41598-024-72659-7.txt), with Introduction, Results, Discussion,\n# Methods and the legends of Figures 1 to 5. The supplement (41598_2024_72659_MOESM1_ESM.pdf,\n# Supplementary Tables 1a to 11, the whole-brain text and Appendix A, the dance experience scoring)\n# was read from the text extracted into the same file. No PDF of the main paper was supplied, so\n# Figures 2, 4 and 5 were read from their legends and the Results only. The Methods say separate\n# analyses of the 2012 and 2023 behavioural samples are in the Supplementary Materials; the\n# supplement holds no such analysis (claim beh-years-similar).\n#\n# Code: the paper links none apart from the OSF project itself (\"all raw data and scripts used for\n# analyses are available online\", Methods, Open science statement). The scripts are files of the\n# dataset, so they were not read here. Analysis in R 4.2.2, lme4 1.1-31 for the mixed models and\n# emmeans 1.8.2 for post hoc tests, Tukey HSD for multiple comparisons, alpha 0.05; fMRI in SPM8\n# with the MarsBaR toolbox.\n#\n# Data the paper used, as it reports them.\n# - Behavioural experiment. 2012, in person, 50 recruited, 48 kept (one did not finish, one gave\n#   no age); 2023, online via Qualtrics, 80 recruited, 57 completed and passed catch trials. Pooled\n#   sample 105 (the Sample size section says 106; Supplementary Table 11 gives 48 ages and 49\n#   dance scores for 2012). Covariates age, dance experience (composite score, Supplementary\n#   Appendix A) and year (2012 or 2023).\n# - fMRI experiment, 2012, Bangor. 22 recruited, 19 kept according to the Methods; every model in\n#   Supplementary Tables 2 and 4 to 9 reports N = 20 participants and 80 observations.\n# - Stimuli. 60 videos of 7 s, two expert dancers, in a 2 x 2 design; synchrony (synchronous, or one\n#   dancer lagged by 2 s) by gaze direction (facing toward, or facing away), 15 per condition.\n# - Ratings. Q1 \"How much did you like watching the video?\", Q2 \"Would you enjoy watching it again\n#   in the future?\" (enjoyment); Q3 \"To what extent are the dancers working in a pair?\", Q4 \"To\n#   what extent do you think the dancers are aware of each other?\" (togetherness). Behavioural,\n#   8-point scale, all four questions per video, each video played twice; enjoyment is the mean of\n#   Q1 and Q2, togetherness of Q3 and Q4. fMRI, 4-point button box with the direction (1 to 4 low\n#   to high, or high to low) counterbalanced across participants; half answered Q1 and Q3, half\n#   Q2 and Q4; two runs, each video twice per run.\n# - fMRI. 3 T Philips, 30 axial slices, TR 2000 ms, TE 30 ms, 3 mm voxels, 409 to 450 volumes,\n#   four dummy scans per run dropped. SPM8 realign and unwarp, slice timing (reference slice 15),\n#   MNI normalisation at 3 mm, 8 mm smoothing, 128 s high pass. First-level GLM with eight\n#   regressors (four conditions, fixation, response, test video, test response).\n# - ROIs. 10 mm spheres at the MNI coordinates of Supplementary Table 10 (the text says Table 3);\n#   19 AON ROIs (from the action observation meta-analysis, ref 74) and 9 ToM ROIs (Jacoby et al.,\n#   False Belief > False Photo, ref 76). Parameter estimates per condition against baseline,\n#   extracted with MarsBaR; the tables give them as percent signal change.\n#\n# Method fixed by the paper and its supplement.\n# - Models (Methods, Data analysis). rating ~ 1 + gaze*synchrony + dance + age + year + (1|sID) for\n#   the behavioural ratings; the same without year for the fMRI ratings and for each ROI response;\n#   then each ROI model with the three-way interaction rating x synchrony x gaze (enjoyment, then\n#   togetherness). Gaze and synchrony coded +0.5 (facing toward, synchronous) and -0.5; age and\n#   dance experience mean-centred. The supplementary tables show 420 observations for 105\n#   behavioural participants and 80 for 20 fMRI participants, so each model is fitted to one value\n#   per participant and condition (the mean over that condition's videos and repeats).\n# - Variance explained is the marginal R2 of Supplementary Tables 1a and 2a (0.073, 0.369, 0.455,\n#   0.637 against the 7.30%, 36.90%, 45.5% and 63.7% of the Results).\n# - Post hoc tests with emmeans, Tukey corrected.\n#\n# Details the paper leaves open, with the readings each claim names.\n# - Year. The Methods put year in the fixed effects; Supplementary Table 1a lists it as a random\n#   intercept (tau00 year 0.44 and 0.02, N year 2) and shows no fixed estimate for it. Readings\n#   (a) year fixed, (b) year a random intercept. Both are run for the behavioural claims.\n# - The p-values of fixed effects. lme4 gives none; the paper does not say how they were computed.\n#   Readings (a) Satterthwaite t tests (lmerTest), (b) Kenward-Roger, (c) Wald tests on the normal\n#   distribution. The post hoc df (318.03, 63.16) are emmeans' Kenward-Roger defaults.\n# - \"Post hoc tests\" for a main effect. Readings (a) the emmeans contrast of one factor averaged over\n#   the other; (b) the pairwise contrasts of the four cells, Tukey corrected. The fMRI enjoyment gaze\n#   post hoc p = 0.067 appears in no pairwise row of Supplementary Table 2b, which favours (a).\n# - fMRI response direction. The ratings must be put on one scale (1 low, 4 high) for participants\n#   with the reversed mapping; whether the deposited ratings already are is the author's to find.\n# - Centring of ratings in the three-way ROI models (liking.c, togetherness.c). Readings (a) grand\n#   mean over all participant-condition values, (b) within participant.\n# - The Fig. 5 post hoc tests. Readings (a) emmeans slopes (emtrends) of the rating within each\n#   condition of the fitted three-way model, (b) Pearson correlations between rating and ROI\n#   response across participants within each condition cell, as the Fig. 5 legend's \"correlations\n#   matrix\" suggests.\n# - Supplementary Table 1b's togetherness block is identical, row for row, to that of Table 2b and\n#   has the fMRI model's df (63.16), so the behavioural togetherness post hoc values are not printed;\n#   only the Results sentence reports them.\nschema_version: 2\npaper: doi:10.1038/s41598-024-72659-7\nclaims:\n- id: beh-enjoyment-synchrony\n  statement: In the behavioural experiment synchrony has a main effect on enjoyment ratings, with\n    synchronous dyads enjoyed more than asynchronous ones (estimate 0.82 on the 8-point scale).\n  source: Results, Behavioural experiment, Enjoyment ratings, paragraph 1; Figure 2; Supplementary\n    Tables 1a and 1b\n  quote: The model predicting enjoyment showed a main effect of synchrony (red bars in left panels\n    of Fig. 2 ) ... Post hoc tests revealed that enjoyment was greater when dyads moved synchronously\n    compared to when dyads moved asynchronously ( p < 0.001\n  statistics:\n  - about: synchrony fixed effect\n    test: linear mixed effects model\n    statistic: t = 13.84\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.70\n      high: 0.93\n    n: 105 participants, 420 observations\n  - about: post hoc, synchronous against asynchronous\n    test: emmeans post hoc, Tukey corrected\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: synchrony estimate, enjoyment\n    value: 0.82\n    tolerance: 0.12\n    unit: rating points (1 to 8)\n  criterion: Model and coding as in the Methods (Data analysis) and Supplementary Table 1a, on\n    participant by condition means of the mean of Q1 and Q2. Reproduced when the synchrony\n    estimate is positive, within its 95% CI, with p < 0.001, under year fixed or year random\n    (opening comment) and any of the p-value readings. The post hoc contrast is run under both\n    readings of \"post hoc\" and reported.\n- id: beh-enjoyment-no-gaze\n  statement: In the behavioural experiment gaze direction has no significant effect on enjoyment,\n    nor does its interaction with synchrony.\n  source: Results, Behavioural experiment, Enjoyment ratings, paragraph 1; Supplementary Table 1a\n  quote: The main effect of gaze direction, the interaction between synchrony and gaze direction\n    and remaining predictors (i.e., age and dance experience) were not statistically significant\n  statistics:\n  - about: gaze fixed effect\n    test: linear mixed effects model\n    statistic: t = 1.59\n    p: 0.113\n    ci:\n      level: 0.95\n      low: -0.02\n      high: 0.21\n  - about: synchrony x gaze interaction\n    test: linear mixed effects model\n    statistic: t = 0.30\n    p: 0.766\n    ci:\n      level: 0.95\n      low: -0.20\n      high: 0.27\n  criterion: A claim of absence, judged on the paper's test, the fixed effects of the enjoyment\n    model of Supplementary Table 1a at alpha 0.05. Reproduced when neither the gaze effect nor the\n    interaction has p < 0.05; not reproduced when either does. Estimates and p-values are reported\n    under each year and p-value reading.\n- id: beh-enjoyment-covariates\n  statement: In the behavioural enjoyment model the year of data collection has a significant\n    main effect, while age and dance experience do not.\n  source: Results, Behavioural experiment, Enjoyment ratings, paragraph 1; Supplementary Table 1a\n  quote: and a main effect of the year in which data were collected ( p s < 0.05). The main effect\n    of gaze direction, the interaction between synchrony and gaze direction and remaining predictors\n    (i.e., age and dance experience) were not statistically significant\n  statistics:\n  - about: year\n    test: linear mixed effects model\n    p: 0.05\n    p_relation: \"<\"\n  - about: age\n    test: linear mixed effects model\n    statistic: t = 0.67\n    p: 0.505\n  - about: dance experience\n    test: linear mixed effects model\n    statistic: t = 0.91\n    p: 0.361\n  criterion: Year is a fixed effect in the Methods but a random intercept in Supplementary Table\n    1a, which reports no test of it. Under reading (a), year fixed, the year effect must have p <\n    0.05. Under reading (b), year random, the paper gives no test; a likelihood ratio test of the\n    year intercept against a model without it is reported as a variant, not as the paper's test.\n    Age and dance are judged as absence on the table's fixed effects at alpha 0.05. Reproduced\n    when the year effect is significant under (a) and neither age nor dance is; partially\n    reproduced when only one of the two parts holds.\n- id: beh-togetherness-main-effects\n  statement: In the behavioural experiment togetherness ratings show main effects of synchrony and\n    gaze direction and their interaction, synchronous and facing dyads being rated more together.\n  source: Results, Behavioural experiment, Togetherness ratings, paragraph 1; Figure 2; Supplementary\n    Table 1a\n  quote: The model predicting togetherness showed a significant effect of the interaction between\n    synchrony and gaze direction, as well as main effects of synchrony and gaze direction, such that\n    synchronous and facing dyads were rated higher on togetherness\n  statistics:\n  - about: synchrony\n    test: linear mixed effects model\n    statistic: t = 22.06\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 1.53\n      high: 1.83\n  - about: gaze direction\n    test: linear mixed effects model\n    statistic: t = 9.00\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.54\n      high: 0.84\n  - about: synchrony x gaze interaction\n    test: linear mixed effects model\n    statistic: t = 2.44\n    p: 0.015\n    ci:\n      level: 0.95\n      low: 0.07\n      high: 0.67\n    n: 105 participants, 420 observations\n  expected:\n  - quantity: synchrony estimate, togetherness\n    value: 1.68\n    tolerance: 0.15\n    unit: rating points (1 to 8)\n  - quantity: gaze estimate, togetherness\n    value: 0.69\n    tolerance: 0.15\n    unit: rating points (1 to 8)\n  - quantity: synchrony x gaze estimate, togetherness\n    value: 0.37\n    tolerance: 0.30\n    unit: rating points (1 to 8)\n  criterion: Model and coding as in the Methods and Supplementary Table 1a, on participant by\n    condition means of the mean of Q3 and Q4. Reproduced when all three estimates are positive,\n    within their 95% CIs and have p < 0.05, under one year reading and one p-value reading\n    (opening comment); partially reproduced when the two main effects hold and the interaction\n    does not.\n- id: beh-togetherness-posthoc\n  statement: Behavioural togetherness ratings are highest for synchronous dyads facing each other\n    and lowest for asynchronous dyads facing away, each differing from all other conditions.\n  source: Results, Behavioural experiment, Togetherness ratings, paragraph 1; Figure 2\n  quote: Post hoc tests revealed that ratings of togetherness were highest when dyads moved\n    synchronously and faced toward each other compared to all other conditions, and lowest when\n    dyads moved asynchronously and faced away from each other (all p s < 0.001, corrected for\n    multiple comparisons\n  statistics:\n  - test: emmeans pairwise post hoc, Tukey corrected\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Tukey\n  criterion: Pairwise contrasts of the four condition means with emmeans from the togetherness model\n    of beh-togetherness-main-effects, Tukey corrected (Methods, Open science statement). The\n    behavioural values are not printed (opening comment, Table 1b). Reproduced when synchronous\n    facing exceeds each of the other three and asynchronous away is below each of the other three,\n    all six contrasts with corrected p < 0.001; partially reproduced when the order holds with\n    every corrected p < 0.05 but some p >= 0.001.\n- id: beh-togetherness-covariates\n  statement: In the behavioural togetherness model age is a significant predictor (the text says\n    positive; Supplementary Table 1a prints a negative estimate), and dance experience is not.\n  source: Results, Behavioural experiment, Togetherness ratings, paragraph 1; Supplementary Table 1a\n  quote: and a main effect of age whereby age positively predicted togetherness ratings (all p s <\n    0.05). We did not find compelling evidence that dance experience was associated with ratings of\n    togetherness ( p = 0.528\n  statistics:\n  - about: age\n    test: linear mixed effects model\n    statistic: t = -2.34\n    p: 0.020\n    ci:\n      level: 0.95\n      low: -0.48\n      high: -0.04\n  - about: dance experience\n    test: linear mixed effects model\n    statistic: t = -0.63\n    p: 0.528\n  expected:\n  - quantity: age estimate, togetherness (Supplementary Table 1a)\n    value: -0.26\n    tolerance: 0.22\n  criterion: Fixed effects of the togetherness model. The text and the table disagree on the sign\n    of age, and the table's age estimate (-0.26 per centred unit) is too large for years on a 1 to\n    8 scale, so age may have been scaled; the units are open. Reproduced when age has p < 0.05 and\n    dance has p >= 0.05 (absence, on the paper's test); the sign of age is reported against both\n    the text (positive) and the table (negative), and the claim is partially reproduced if age is\n    significant with a sign matching only one of them.\n- id: beh-variance-explained\n  statement: The behavioural enjoyment model explains 7.30% of the variance and the togetherness\n    model 36.90%.\n  source: Results, Behavioural experiment, Enjoyment ratings and Togetherness ratings; Supplementary\n    Table 1a (marginal R2)\n  quote: The model explained 7.30% of the variance in the data. ... The model explained 36.90% of\n    the variance in the data.\n  expected:\n  - quantity: marginal R2, enjoyment\n    value: 0.073\n    tolerance: 0.0073\n  - quantity: marginal R2, togetherness\n    value: 0.369\n    tolerance: 0.0369\n  - quantity: conditional R2, enjoyment\n    value: 0.861\n    tolerance: 0.0861\n  - quantity: conditional R2, togetherness\n    value: 0.751\n    tolerance: 0.0751\n  criterion: Nakagawa marginal and conditional R2 of the models of beh-enjoyment-synchrony and\n    beh-togetherness-main-effects, as Supplementary Table 1a reports them. Reproduced when the two\n    marginal values are within tolerance under one year reading; conditional values are reported.\n  depends_on:\n  - beh-enjoyment-synchrony\n  - beh-togetherness-main-effects\n- id: beh-years-similar\n  statement: Analysed separately, the 2012 and 2023 behavioural samples show no major differences\n    in results or demographics.\n  source: Methods, Sample size justification, paragraph 1\n  quote: Separate analyses of the two datasets reveal no major differences in results or\n    demographics (see Supplementary Materials )\n  criterion: The supplement holds no separate analysis, so the comparison is fixed here from the\n    paper's models. The enjoyment and togetherness models of the Methods, without year, fitted to\n    each year's sample. Reproduced when every effect significant in the pooled model (synchrony\n    for enjoyment; synchrony, gaze and their interaction for togetherness) has the same sign in\n    both years and p < 0.05 in each, and no effect is significant with opposite signs. Age and\n    dance experience by year are reported against Supplementary Table 11 (2012 age 20.56, SD 3.18;\n    2023 age 28.91, SD 7.95; dance 8.69 and 8.37), whose ages differ by 8 years, so \"no major\n    differences in demographics\" is reported, not judged.\n- id: fmri-enjoyment-synchrony\n  statement: In the fMRI sample synchrony has a main effect on enjoyment ratings, synchronous dyads\n    being enjoyed more than asynchronous ones.\n  source: Results, fMRI experiment, Enjoyment ratings, paragraph 1; Figure 2; Supplementary Tables 2a\n    and 2b\n  quote: For enjoyment ratings, the model showed a main effect of synchrony ... Post hoc tests\n    revealed greater ratings of enjoyment when dyads moved synchronously compared to when they moved\n    asynchronously ( p < 0.001\n  statistics:\n  - about: synchrony fixed effect\n    test: linear mixed effects model\n    statistic: t = 8.97\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.49\n      high: 0.77\n    n: 20 participants, 80 observations (Methods say 19)\n  - about: post hoc, synchronous against asynchronous\n    test: emmeans post hoc\n    p: 0.001\n    p_relation: \"<\"\n  expected:\n  - quantity: synchrony estimate, fMRI enjoyment\n    value: 0.63\n    tolerance: 0.14\n    unit: rating points (1 to 4)\n  criterion: The model of the Methods without year (fMRI data analysis, Behavioural data), on\n    participant by condition means of the one enjoyment question each participant answered, with\n    ratings put on a 1 low to 4 high scale. Run with the 19 participants of the Methods and with\n    all 20 the tables report, if 20 are present. Reproduced when, under one of them, the estimate\n    is positive, within its CI, with p < 0.001.\n- id: fmri-enjoyment-gaze-trend\n  statement: In the fMRI sample gaze direction has only a marginal effect on enjoyment (p = 0.059;\n    post hoc p = 0.067), and the interaction, age and dance experience are not significant.\n  source: Results, fMRI experiment, Enjoyment ratings, paragraph 1; Supplementary Table 2a\n  quote: Ratings were numerically, but not significantly, greater when dyads faced toward each\n    other, relative to facing away from each other ( p = 0.067\n  statistics:\n  - about: gaze fixed effect\n    test: linear mixed effects model\n    statistic: t = 1.91\n    p: 0.059\n    ci:\n      level: 0.95\n      low: -0.01\n      high: 0.27\n  - about: post hoc, facing toward against away\n    test: emmeans post hoc\n    p: 0.067\n  - about: synchrony x gaze\n    test: linear mixed effects model\n    statistic: t = -1.02\n    p: 0.310\n  - about: age\n    test: linear mixed effects model\n    statistic: t = -1.40\n    p: 0.165\n  - about: dance experience\n    test: linear mixed effects model\n    statistic: t = 1.56\n    p: 0.124\n  expected:\n  - quantity: gaze estimate, fMRI enjoyment\n    value: 0.13\n    tolerance: 0.14\n    unit: rating points (1 to 4)\n  criterion: A claim of absence, judged on the paper's test at alpha 0.05, in the model of\n    fmri-enjoyment-synchrony. Reproduced when the gaze effect is positive with p >= 0.05 and the\n    interaction, age and dance all have p >= 0.05; not reproduced when any reaches p < 0.05. The\n    gaze p and the post hoc p (reading (a), the averaged contrast) are reported against 0.059 and\n    0.067.\n  depends_on:\n  - fmri-enjoyment-synchrony\n- id: fmri-enjoyment-togetherness-correlation\n  statement: In the fMRI sample enjoyment ratings correlate positively with togetherness ratings\n    when all other variables are controlled for.\n  source: Results, fMRI experiment, Enjoyment ratings, paragraph 1\n  quote: An exploratory analysis conducted during the review process showed that ratings of\n    enjoyment were positively correlated with ratings of togetherness ( p < 0.001), when controlling\n    for all other variables.\n  statistics:\n  - test: exploratory analysis, method not named\n    p: 0.001\n    p_relation: \"<\"\n  criterion: The paper does not say how this was tested. Readings (a) togetherness added as a fixed\n    predictor to the fMRI enjoyment model (synchrony, gaze, their interaction, age, dance, random\n    participant intercept); (b) a partial correlation of the participant by condition enjoyment\n    and togetherness values controlling for synchrony, gaze, age and dance. Reproduced when the\n    association is positive with p < 0.001 under every reading run; partially reproduced when it is\n    positive with p < 0.05.\n- id: fmri-togetherness-main-effects\n  statement: In the fMRI sample togetherness ratings show main effects of synchrony and gaze\n    direction, higher for synchronous and facing dyads, with no interaction.\n  source: Results, fMRI experiment, Togetherness ratings, paragraph 1; Figure 2; Supplementary Table\n    2a\n  quote: Post hoc tests revealed that ratings of togetherness were higher when dyads moved\n    synchronously compared to when dyads moved asynchronously ( p < 0.001). Further, ratings of\n    togetherness were greater when dyads faced toward each other than when they faced away ( p <\n    0.001\n  statistics:\n  - about: synchrony\n    test: linear mixed effects model\n    statistic: t = 13.36\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.86\n      high: 1.16\n  - about: gaze direction\n    test: linear mixed effects model\n    statistic: t = 5.21\n    p: 0.001\n    p_relation: \"<\"\n    ci:\n      level: 0.95\n      low: 0.24\n      high: 0.54\n  - about: synchrony x gaze\n    test: linear mixed effects model\n    statistic: t = 0.26\n    p: 0.795\n  expected:\n  - quantity: synchrony estimate, fMRI togetherness\n    value: 1.01\n    tolerance: 0.15\n    unit: rating points (1 to 4)\n  - quantity: gaze estimate, fMRI togetherness\n    value: 0.39\n    tolerance: 0.15\n    unit: rating points (1 to 4)\n  criterion: Model as in fmri-enjoyment-synchrony, on the one togetherness question each\n    participant answered. Reproduced when both estimates are positive, within tolerance, with p <\n    0.001, the post hoc contrasts (both readings) have p < 0.001, and the interaction has p >= 0.05\n    (absence, the paper's test). Partially reproduced when the main effects hold and one other part\n    does not.\n- id: fmri-togetherness-covariates\n  statement: In the fMRI togetherness model age and dance experience are significant predictors;\n    the text says age negative and dance positive, while Supplementary Table 2a prints age not\n    significant and dance negative.\n  source: Results, fMRI experiment, Togetherness ratings, paragraph 1; Supplementary Table 2a\n  quote: as well as age and dance experience (all p s < 0.05). Here we observed that age predicted\n    togetherness ratings negatively, whereas dance experience positively predicted togetherness\n    ratings.\n  statistics:\n  - about: age (Supplementary Table 2a)\n    test: linear mixed effects model\n    statistic: t = 1.37\n    p: 0.174\n  - about: dance experience (Supplementary Table 2a)\n    test: linear mixed effects model\n    statistic: t = -2.35\n    p: 0.022\n  criterion: Fixed effects of the model of fmri-togetherness-main-effects. The text and table\n    disagree. Reproduced as the text states when age has p < 0.05 and a negative estimate and dance\n    has p < 0.05 and a positive estimate; partially reproduced when the result matches Supplementary\n    Table 2a instead (age p >= 0.05, dance negative with p < 0.05) or only one of the two text\n    statements holds. Estimates, signs and p-values are reported for both covariates.\n  depends_on:\n  - fmri-togetherness-main-effects\n- id: fmri-variance-explained\n  statement: The fMRI enjoyment model explains 45.5% of the variance and the togetherness model\n    63.7%.\n  source: Results, fMRI experiment, Enjoyment ratings and Togetherness ratings; Supplementary Table\n    2a (marginal R2)\n  quote: The model explained 45.5% of the variance in the data. ... The model explained 63.7% of the\n    variance in the data.\n  expected:\n  - quantity: marginal R2, fMRI enjoyment\n    value: 0.455\n    tolerance: 0.0455\n  - quantity: marginal R2, fMRI togetherness\n    value: 0.637\n    tolerance: 0.0637\n  criterion: Nakagawa marginal R2 of the two fMRI rating models, as Supplementary Table 2a. Reproduced\n    when both are within tolerance with 19 or with 20 participants.\n  depends_on:\n  - fmri-enjoyment-synchrony\n  - fmri-togetherness-main-effects\n- id: aon-gaze\n  statement: In the AON, responses are higher when dyads face toward each other than away in left\n    IFG, right SPL, and bilateral IPL, SI, STS, LOC and dPMC.\n  source: Results, Imaging results, Action observation network ROIs, paragraph 1; Figure 4;\n    Supplementary Tables 4a to 4d\n  quote: Our analyses revealed a main effect of gaze direction in the left IFG, right SPL, and\n    bilaterally in the IPL, SI, STS, LOC, and dPMC (all p s < 0.05) such that responses in these ROIs\n    were higher when dyads faced toward each other compared to when they faced away\n  statistics:\n  - {about: left IFG, test: linear mixed effects model, statistic: t = 2.51, p: 0.014}\n  - {about: left IPL, test: linear mixed effects model, statistic: t = 4.37, p: 0.001, p_relation: \"<\"}\n  - {about: left SI, test: linear mixed effects model, statistic: t = 4.03, p: 0.001, p_relation: \"<\"}\n  - {about: left STS, test: linear mixed effects model, statistic: t = 3.28, p: 0.002}\n  - {about: left lateral occipital, test: linear mixed effects model, statistic: t = 3.71, p: 0.001,\n    p_relation: \"<\"}\n  - {about: left dPMC, test: linear mixed effects model, statistic: t = 2.78, p: 0.007}\n  - {about: right IPL, test: linear mixed effects model, statistic: t = 2.32, p: 0.023}\n  - {about: right SI, test: linear mixed effects model, statistic: t = 3.38, p: 0.001}\n  - {about: right SPL, test: linear mixed effects model, statistic: t = 2.20, p: 0.031}\n  - {about: right STS, test: linear mixed effects model, statistic: t = 2.85, p: 0.006}\n  - {about: right lateral occipital, test: linear mixed effects model, statistic: t = 2.19, p: 0.032}\n  - {about: right dPMC, test: linear mixed effects model, statistic: t = 2.05, p: 0.044}\n  criterion: Per AON ROI (the 19 of Supplementary Table 10, 10 mm spheres), percent signal change per\n    participant and condition from the first-level GLM (Methods, ROI analyses), fitted with ROI\n    response ~ gaze*synchrony + age + dance + (1|sID), no correction across ROIs (none is stated).\n    Reproduced when at least 10 of the 12 named ROIs have a positive gaze estimate with p < 0.05;\n    partially reproduced for 6 to 9. Gaze effects in the other 7 AON ROIs are reported (the tables\n    show none). If the dataset holds extracted ROI values, they are used; otherwise the extraction\n    is redone from the images, and either way the source is stated.\n- id: aon-synchrony\n  statement: In the AON, left IPL and right SI respond more to synchronous than asynchronous dyads,\n    and left SMA and right STS more to asynchronous dyads.\n  source: Results, Imaging results, Action observation network ROIs, paragraph 1; Figure 4;\n    Supplementary Tables 4a to 4d\n  quote: We found a main effect of synchrony in the left IPL ( p = 0.018) and right SI ( p < 0.001),\n    whereby responses were greater when dyads moved synchronously compared to when they moved\n    asynchronously. We found the opposite pattern of responses in left SMA ( p = 0.039) and right STS\n    ( p = 0.002)\n  statistics:\n  - {about: left IPL, test: linear mixed effects model, statistic: t = 2.43, p: 0.018}\n  - {about: right SI, test: linear mixed effects model, statistic: t = 4.05, p: 0.001, p_relation: \"<\"}\n  - {about: left SMA, test: linear mixed effects model, statistic: t = -2.10, p: 0.039}\n  - {about: right STS, test: linear mixed effects model, statistic: t = -3.22, p: 0.002}\n  criterion: Models as in aon-gaze. Reproduced when all four ROIs have a synchrony effect of the\n    stated sign with p < 0.05; partially reproduced for two or three. The synchrony effects of the\n    other AON ROIs are reported.\n  depends_on:\n  - aon-gaze\n- id: aon-age-right-sts\n  statement: Age positively predicts the response in the AON right STS.\n  source: Results, Imaging results, Action observation network ROIs, paragraph 1; Supplementary Table\n    4d\n  quote: Age positively predicted the response in the right STS ( p = 0.027).\n  statistics:\n  - test: linear mixed effects model\n    statistic: t = 2.26\n    p: 0.027\n  criterion: Model as in aon-gaze. Reproduced when the age estimate in right STS is positive with p\n    < 0.05.\n  depends_on:\n  - aon-gaze\n- id: aon-lifg-interaction\n  statement: Only in left IFG do synchrony and gaze interact; there, facing toward exceeds facing\n    away for synchronous dyads but not for asynchronous ones.\n  source: Results, Imaging results, Action observation network ROIs, paragraph 1; Figure 4;\n    Supplementary Table 4a\n  quote: The interaction between synchrony and gaze direction was significant only in left IFG ( p\n    = 0.028). Post hoc tests suggested that the effect of gaze direction (facing toward > facing away)\n    was significant only when dyads were moving synchronously ( p = 0.001) but not when dyads were\n    moving asynchronously ( p = 0.85\n  statistics:\n  - about: synchrony x gaze, left IFG\n    test: linear mixed effects model\n    statistic: t = 2.25\n    p: 0.028\n    ci:\n      level: 0.95\n      low: 0.03\n      high: 0.49\n  - about: facing toward against away, synchronous\n    test: emmeans post hoc\n    p: 0.001\n  - about: facing toward against away, asynchronous\n    test: emmeans post hoc\n    p: 0.85\n  expected:\n  - quantity: synchrony x gaze estimate, left IFG\n    value: 0.26\n    tolerance: 0.23\n    unit: percent signal change\n  criterion: Model as in aon-gaze. The post hoc is the gaze contrast within each synchrony level\n    (emmeans), Tukey corrected; whether the correction spans two contrasts or all six pairs is open,\n    and both are run. Reproduced when the left IFG interaction is positive with p < 0.05, the gaze\n    contrast is positive with p < 0.05 in synchronous and p >= 0.05 in asynchronous, and no other\n    AON ROI has an interaction with p < 0.05; partially reproduced when the left IFG part holds and\n    another ROI also shows an interaction.\n  depends_on:\n  - aon-gaze\n- id: tom-gaze-right-sts\n  statement: In the ToM network, only the right STS shows a gaze effect, responding more when dyads\n    face toward each other.\n  source: Results, Imaging results, Theory of Mind Network ROIs, paragraph 1; Figure 4;\n    Supplementary Table 5b\n  quote: Results showed a main effect of gaze direction in the right STS such that the response was\n    higher when dyads faced toward each other relative to away ( p = 0.025\n  statistics:\n  - test: linear mixed effects model\n    statistic: t = 2.29\n    p: 0.025\n  criterion: Per ToM ROI (the 9 of Supplementary Table 10), the model of aon-gaze. Reproduced when\n    right STS has a positive gaze effect with p < 0.05; the gaze effects of the other 8 ToM ROIs are\n    reported (left TPJ p = 0.057 in the table).\n- id: tom-synchrony\n  statement: In the ToM network vmPFC and dmPFC respond more to synchronous than asynchronous dyads,\n    and the right TPJ more to asynchronous dyads.\n  source: Results, Imaging results, Theory of Mind Network ROIs, paragraph 1; Figure 4;\n    Supplementary Tables 5a and 5b\n  quote: We found a main effect of synchrony, whereby responses in the vmPFC ( p = 0.048) and dmPFC (\n    p = 0.049) were greater when dyads moved synchronously compared to asynchronously. In the right\n    TPJ, the response was greater when dyads moved asynchronously compared to synchronously ( p =\n    0.004).\n  statistics:\n  - {about: vmPFC, test: linear mixed effects model, statistic: t = 2.01, p: 0.048}\n  - {about: dmPFC, test: linear mixed effects model, statistic: t = 2.00, p: 0.049}\n  - {about: right TPJ, test: linear mixed effects model, statistic: t = -2.96, p: 0.004}\n  criterion: Models as in tom-gaze-right-sts. Reproduced when all three ROIs show the stated sign\n    with p < 0.05; partially reproduced when right TPJ holds and one of the two prefrontal ROIs\n    does. The vmPFC and dmPFC p-values lie just under 0.05, so the p of each under every p-value\n    reading is reported.\n  depends_on:\n  - tom-gaze-right-sts\n- id: tom-no-interaction-covariates\n  statement: In the ToM network no ROI shows an effect of age or dance experience, or a synchrony by\n    gaze interaction.\n  source: Results, Imaging results, Theory of Mind Network ROIs, paragraph 1; Supplementary Tables\n    5a and 5b\n  quote: No other main effects (i.e., age and dance experience) emerged, nor did the interaction\n    between synchrony and gaze direction reach significance within any of the ToM network ROIs.\n  criterion: A claim of absence, on the paper's test, the age, dance and interaction terms of each\n    of the 9 ToM models at alpha 0.05, uncorrected. Reproduced when none has p < 0.05; not\n    reproduced when any does, with the ROI and term named.\n  depends_on:\n  - tom-gaze-right-sts\n- id: aon-enjoyment-no-interaction\n  statement: The three-way interaction of enjoyment, synchrony and gaze direction predicts none of\n    the AON responses.\n  source: Results, Imaging results, Link between ROI responses and enjoyment and togetherness\n    ratings, paragraph 2; Supplementary Tables 6a to 6d\n  quote: We found that the interaction between enjoyment, synchrony, and gaze direction did not\n    predict any of the AON responses (all p values > 0.05\n  criterion: A claim of absence. Per AON ROI, the model of aon-gaze with the three-way interaction\n    of the centred enjoyment rating (fMRI, per participant and condition), synchrony and gaze;\n    Supplementary Tables 6a to 6d show gaze, liking, synchrony and all their interactions and no\n    age or dance terms, so readings (a) without and (b) with age and dance (as the Methods say\n    \"the same models with an added 3-way interaction\") are run, each with both centring readings.\n    Reproduced when no AON ROI has a three-way term with p < 0.05 under the paper's test; not\n    reproduced when any does.\n  depends_on:\n  - aon-gaze\n  - fmri-enjoyment-synchrony\n- id: aon-togetherness-asynchronous\n  statement: Togetherness interacts with synchrony in predicting responses in bilateral IFG, IPL\n    and dPMC, left LOC and right STS, and many AON responses rise with togetherness ratings only for\n    asynchronous dyads.\n  source: Results, Imaging results, Link between ROI responses and enjoyment and togetherness\n    ratings, paragraph 2; Figure 5; Supplementary Tables 7a to 7d\n  quote: The interaction between togetherness and synchrony predicted responses in bilateral IFG,\n    IPL and dPMC, and left LOC and right STS (all p values < 0.05; Supplementary Tables 7 a–d). Post\n    hoc analyses suggested that many of the AON ROI responses were positively predicted by\n    togetherness ratings, but only in the asynchronous condition and not the synchronous condition\n  statistics:\n  - {about: left IFG, test: linear mixed effects model, statistic: t = -2.06, p: 0.043}\n  - {about: left IPL, test: linear mixed effects model, statistic: t = -2.03, p: 0.046}\n  - {about: left lateral occipital, test: linear mixed effects model, statistic: t = -2.27, p: 0.026}\n  - {about: left dPMC, test: linear mixed effects model, statistic: t = -2.44, p: 0.017}\n  - {about: right IFG, test: linear mixed effects model, statistic: t = -2.68, p: 0.009}\n  - {about: right IPL, test: linear mixed effects model, statistic: t = -2.72, p: 0.008}\n  - {about: right STS, test: linear mixed effects model, statistic: t = -2.09, p: 0.040}\n  - {about: right dPMC, test: linear mixed effects model, statistic: t = -2.74, p: 0.008}\n  criterion: Models as in aon-enjoyment-no-interaction with togetherness in place of enjoyment, with\n    the same readings. Part one, the togetherness by synchrony term negative with p < 0.05 in at\n    least 6 of the 8 ROIs listed (right IFG is the \"right IFG\" of Table 10, not \"right IFG 2\").\n    Part two, the post hoc under both Fig. 5 readings (opening comment); the togetherness slope or\n    correlation positive with p < 0.05 for asynchronous dyads, and not for synchronous ones, in more\n    than half of those ROIs. Reproduced when both parts hold under one reading; partially reproduced\n    when part one alone holds.\n  depends_on:\n  - aon-gaze\n  - fmri-togetherness-main-effects\n- id: tom-enjoyment-left-tpj\n  statement: In the left TPJ the three-way interaction of enjoyment, synchrony and gaze direction is\n    significant, the response being marginally weaker with higher enjoyment only for synchronous\n    dyads facing each other.\n  source: Results, Imaging results, Link between ROI responses and enjoyment and togetherness\n    ratings, paragraph 3; Figure 5; Supplementary Table 8a\n  quote: For the ToM regions, the three-way interaction between enjoyment, synchrony, and gaze\n    direction predicted responses in the left TPJ ( p = 0.034; Supplementary Tables 8 a, b). Post hoc\n    tests revealed that the response in the left TPJ was marginally weaker the more highly\n    participants rated their enjoyment of the dancers, but only when dancers moved synchronously and\n    faced toward each other ( p = 0.052\n  statistics:\n  - about: enjoyment x synchrony x gaze, left TPJ\n    test: linear mixed effects model\n    statistic: t = -2.17\n    p: 0.034\n    ci:\n      level: 0.95\n      low: -0.58\n      high: -0.02\n  - about: enjoyment slope, synchronous facing toward\n    test: post hoc\n    p: 0.052\n  criterion: Models as in aon-enjoyment-no-interaction, per ToM ROI. Reproduced when the left TPJ\n    three-way term is negative with p < 0.05, no other ToM ROI has p < 0.05 for it, and the post hoc\n    (both Fig. 5 readings) gives a negative enjoyment slope or correlation in synchronous facing\n    toward with p < 0.10 and p >= 0.05 in the other three cells; partially reproduced when the\n    three-way term holds alone.\n  depends_on:\n  - tom-gaze-right-sts\n  - fmri-enjoyment-synchrony\n- id: tom-togetherness-left-tp\n  statement: In the left temporal pole the three-way interaction of togetherness, synchrony and gaze\n    direction is significant, the response rising with togetherness only for asynchronous dyads\n    facing each other.\n  source: Results, Imaging results, Link between ROI responses and enjoyment and togetherness\n    ratings, paragraph 3; Figure 5; Supplementary Table 9a\n  quote: The three-way interaction between togetherness, synchrony, and gaze direction predicted\n    responses in the left TP ( p = 0.047; Supplementary Tables 9 a, b). Post hoc tests suggested\n    that response in the left TP was stronger the more highly the dancers were rated as being\n    together, but only when dancers were moving asynchronously and facing toward each other ( p =\n    0.049\n  statistics:\n  - about: togetherness x synchrony x gaze, left TP\n    test: linear mixed effects model\n    statistic: t = -2.03\n    p: 0.047\n    ci:\n      level: 0.95\n      low: -0.86\n      high: -0.01\n  - about: togetherness slope, asynchronous facing toward\n    test: post hoc\n    p: 0.049\n  criterion: Models as in aon-togetherness-asynchronous, per ToM ROI. Reproduced when the left TP\n    three-way term is negative with p < 0.05, no other ToM ROI has p < 0.05 for it, and the post hoc\n    (both Fig. 5 readings) gives a positive togetherness slope or correlation in asynchronous facing\n    toward with p < 0.05 and p >= 0.05 in the other three cells; partially reproduced when the\n    three-way term holds alone.\n  depends_on:\n  - tom-gaze-right-sts\n  - fmri-togetherness-main-effects\n- id: wholebrain-synchrony\n  statement: In the whole brain, synchronous more than asynchronous dyads engage the right\n    occipital (calcarine) and parahippocampal gyri and right IPL, and asynchronous more than\n    synchronous engage the right TPJ, right middle frontal gyrus and right precuneus.\n  source: Supplementary Materials, Whole-brain analyses, paragraph 1; Supplementary Table 3 (A)\n  quote: In a whole-brain analysis, we found a main effect of synchrony (synchronous>asynchronous)\n    in the right occipital and parahippocampal gyri as well as the right IPL. The inverse contrast\n    (asynchronous > synchronous) revealed clusters in the right temporoparietal junction, right\n    middle frontal gyrus, and right precuneus.\n  statistics:\n  - about: right calcarine cluster, 87 voxels, peak 18 -94 1\n    test: group one-sample t-test, cluster-level FWE\n    statistic: t = 5.13\n    p: 0.036\n    corrected: FWE\n  criterion: First-level GLM and preprocessing as in the Methods (SPM8; eight regressors); the\n    synchronous > asynchronous contrast per participant, a group one-sample t-test, voxel threshold\n    p < 0.001, extent 10 voxels, cluster-level FWE (Methods, Whole-brain analyses). Supplementary\n    Table 3 marks only the calcarine cluster as FWE significant (parahippocampal p = 0.785, IPL p =\n    0.684) and lists no asynchronous > synchronous clusters, so the judgement is on the calcarine\n    cluster. Reproduced when a cluster with FWE p < 0.05 covers the right calcarine gyrus within 10\n    mm of 18 -94 1; the other clusters named, and the inverse contrast, are reported at the\n    uncorrected threshold.\n- id: wholebrain-gaze\n  statement: In the whole brain, dyads facing toward more than away engage a bilateral network of\n    frontal, premotor, parietal and temporo-occipital cortex; nothing survives for facing away more\n    than toward.\n  source: Supplementary Materials, Whole-brain analyses, paragraph 1; Supplementary Table 3 (B)\n  quote: A main effect of gaze direction (facing toward>facing away) was found in a bilateral\n    network within frontal, premotor, parietal and temporo-occipital cortices.  No clusters emerged\n    for the inverse (facing away > facing toward)\n  statistics:\n  - about: left supramarginal gyrus/IPL cluster, 690 voxels, peak -48 -31 34\n    test: group one-sample t-test, cluster-level FWE\n    statistic: t = 10.16\n    p: 0.001\n    p_relation: \"<\"\n    corrected: FWE\n  - about: right SPL cluster, 489 voxels, peak 21 -52 58\n    test: group one-sample t-test, cluster-level FWE\n    statistic: t = 7.14\n    p: 0.001\n    p_relation: \"<\"\n    corrected: FWE\n  - about: left SFG cluster, 103 voxels\n    test: group one-sample t-test, cluster-level FWE\n    statistic: t = 7.02\n    p: 0.004\n    corrected: FWE\n  - about: left MTG cluster, 304 voxels\n    test: group one-sample t-test, cluster-level FWE\n    statistic: t = 6.77\n    p: 0.001\n    p_relation: \"<\"\n    corrected: FWE\n  - about: left precentral gyrus cluster, 116 voxels\n    test: group one-sample t-test, cluster-level FWE\n    statistic: t = 5.56\n    p: 0.002\n    corrected: FWE\n  criterion: As in wholebrain-synchrony, for facing toward > facing away and its inverse. Reproduced\n    when FWE-significant clusters lie within 10 mm of at least four of the five FWE peaks of Table 3\n    (B), spanning both hemispheres, and no cluster survives FWE for facing away > toward; partially\n    reproduced for two or three peaks.\n  depends_on:\n  - wholebrain-synchrony\n- id: wholebrain-no-interaction\n  statement: In the whole brain no cluster shows the synchrony by gaze interaction, in either\n    direction.\n  source: Supplementary Materials, Whole-brain analyses, paragraph 1; Supplementary Table 3\n  quote: No clusters emerged for the inverse (facing away > facing toward), for the interaction\n    (synchronous (facing toward>facing away) > asynchronous (facing toward > facing away)) or for its\n    inverse.\n  criterion: A claim of absence, on the paper's test, the interaction contrast at voxel p < 0.001,\n    10 voxels, cluster-level FWE. Reproduced when no cluster survives in either direction; not\n    reproduced when one does, with its size and peak reported.\n  depends_on:\n  - wholebrain-synchrony\n- id: wholebrain-parametric-ratings\n  statement: In parametric whole-brain models, left angular gyrus engagement increases with liking\n    and left superior temporal gyrus engagement with togetherness.\n  source: Supplementary Materials, Whole-brain analyses, paragraph 2; Supplementary Table 3\n  quote: Engagement of the left angular gyrus increased with increase in ratings of liking, and\n    engagement of the left superior temporal gyrus increased with increase in ratings of togetherness\n  statistics:\n  - about: left angular gyrus/IPL, liking, peak -42 -61 43\n    test: parametric modulation, cluster-level FWE\n    statistic: t = 4.36\n    p: 0.473\n    corrected: FWE\n  - about: left superior temporal gyrus/IPL, togetherness, peak -60 -40 22\n    test: parametric modulation, cluster-level FWE\n    statistic: t = 3.87\n    p: 0.792\n    corrected: FWE\n  criterion: The parametric model is described only as \"a parametric analysis including the ratings\n    of liking and togetherness in the model\"; how the ratings enter the first-level GLM\n    (modulators of the condition regressors, one per rating, orthogonalised or not) is open. Neither\n    peak survives FWE in Table 3, so the claim is judged at the uncorrected threshold the\n    supplement reports. Reproduced when a positive effect of liking at voxel p < 0.001 lies within\n    10 mm of -42 -61 43 and of togetherness within 10 mm of -60 -40 22, under one reading.\n  depends_on:\n  - wholebrain-synchrony\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python tools/claims_check.py claims/cross-2024.yaml paper/10.1038-s41598-024-72659-7.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n "—\|rather" claims/cross-2024.yaml; python - <<'E'
import yaml
d=yaml.safe_load(open('claims/cross-2024.yaml'))
def walk(x,path=''):
    if isinstance(x,dict):
        for k,v in x.items(): walk(v,path+'.'+str(k))
    elif isinstance(x,list):
        for i,v in enumerate(x): walk(v,path+f'[{i}]')
    elif isinstance(x,str) and ': ' in x: print(path,x[:80])
walk(d)
c=d['claims'];print(len(c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))
E
```

```
29 23 29 9
```

**Agent**

I've written `claims/cross-2024.yaml`, and the quote checker passes it: 29 claims, 29 quotes, 98 statistical values, 0 problems. The file has no em dashes, no "rather", and no ": " inside a plain scalar. Nothing is committed.

**Text read**
- **Paper:** the version of record from Europe PMC (PMC11473960, open access), including the Methods and the legends of Figures 1 to 5.
- **Supplement:** MOESM1, Supplementary Tables 1a to 11, the whole-brain text and Appendix A, the dance experience scoring.
- **Figures:** there was no PDF of the main paper, so I read Figures 2, 4 and 5 from their legends and the Results only.
- **Code:** the only scripts the paper points to are inside the OSF:byje6 project itself. They are files of the dataset, so I did not read them. The opening comment notes the R, lme4, emmeans and SPM8/MarsBaR versions the Methods give.

**Claims**
- 29 claims, all quoted: 8 on the behavioural ratings, 6 on the fMRI ratings, 11 on the regions of interest and 4 on the whole-brain analysis.
- 23 have statistics, all 29 have a criterion, and 9 have expected values, with tolerances taken from the supplementary 95% CIs or set at 10% for the R² values.

**Details the paper leaves open, with the readings named**
- **Year in the behavioural models:** the Methods make it a fixed effect, but Supplementary Table 1a fits it as a random intercept and prints no test of it. Readings: fixed, or random. The paper's "main effect of year" can only be tested under the fixed reading.
- **How the p-values of fixed effects were computed:** Satterthwaite, Kenward-Roger, or Wald.
- **What "post hoc" means for a main effect:** the contrast of one factor averaged over the other, or Tukey pairwise contrasts of the four cells. The fMRI gaze p = 0.067 appears in no pairwise row, which points to the averaged contrast.
- **The Figure 5 post hoc tests:** slopes of the rating within each condition from the fitted model, or correlations between rating and ROI response within each condition.
- **Centring of ratings in the three-way ROI models:** over the whole sample, or within each participant.
- **Whether the three-way ROI models include age and dance:** the Methods say "the same models" (which include them), but the tables show no age or dance terms. Both are run.
- **How the enjoyment–togetherness correlation was controlled:** togetherness as a predictor in the enjoyment model, or a partial correlation.
- **The whole-brain rating analysis:** how the ratings enter the first-level model is not described.
- **fMRI rating direction:** half the participants used a reversed 1 to 4 button mapping. Whether the deposited ratings are already on one scale is left to the author.
- **fMRI sample size:** the Methods say 19 participants; every supplementary table says 20. Both are run.

**Where the paper contradicts itself (recorded in the claims)**
- **Age and dance in the togetherness models:** the text says age predicts behavioural togetherness positively, but Table 1a prints −0.26. For the fMRI sample, the text says age is negative and dance positive, but Table 2a shows age not significant (p = 0.174) and dance negative (p = 0.022).
- **Behavioural togetherness post hoc:** the togetherness block of Table 1b is a copy of Table 2b's fMRI block (same rows, df 63.16). So the behavioural post hoc values are printed nowhere, and the text's "all ps < 0.001" stands unsupported.
- **Smaller slips:** the text cites Supplementary Table 3 for the ROI coordinates, which are in Table 10. The behavioural sample is given as both 106 and 105.

**Missing from the paper**
- The Methods say separate analyses of the 2012 and 2023 samples are in the supplement; they are not there. For claim `beh-years-similar` I fixed the test from the paper's own model, fitted to each year separately.
- Figures 2, 4 and 5 were not seen.
- The whole-brain table marks only the calcarine cluster as surviving correction for synchrony, and lists no clusters for the asynchronous > synchronous contrast the text describes. The claim is judged on what the table supports.

## End of run

17 turns, 4 minutes, $1.73 at API prices, result: success.
