# schnabel-2018 · claims · run 49879642633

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

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; wc -l paper/*.txt; cat papers/datasets/schnabel-2018.yaml 2>/dev/null; ls targets 2>/dev/null | head; grep -rl "NHHM-1S5" --include=*.yaml . | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 150,400p claims/fouke-2025.yaml | grep -n -A20 "^checks\|^code\|^data_sources\|^outside" | head -60; python3 -c "
import json;d=json.load(open('targets/ebrains.json'))
items=d if isinstance(d,list) else d.get('datasets',d)
import re
s=json.dumps(d)
i=s.lower().find('nhhm-1s5'); print(s[i-200:i+2500])"
```

```
oi": "10.1073/pnas.2000671117", "title": "The microcircuits of striatum in silico", "relation": "IsDocumentedBy", "resource_type": "JournalArticle", "preprint": false}], "catalystneuro": []}, {"id": "nhhm-1s5", "kg_id": "476f9d47-d7b4-4ee0-a0a1-3ec075a10069", "name": "Neuronal activity elicited by figure-ground stimuli in primary visual cortex of the awake mouse", "url": "https://search.kg.ebrains.eu/instances/476f9d47-d7b4-4ee0-a0a1-3ec075a10069", "doi": "10.25493/NHHM-1S5", "published_version": "v1", "latest": true, "versions": ["10.25493/NHHM-1S5"], "released": "2020-03-18", "license": "Creative Commons Attribution 4.0 International", "description": "Figure-ground segregation is the process by which the visual system identifies image elements of figures and segregates them from the background. This dataset of electrophysiological recordings in V1 of awake mice revealed that the responses elicited by figures were stronger than those elicited by the background and even stronger at the edge between figure and background. A figural response could even be evoked in the absence of a stimulus in the V1 receptive field. Current-source-density analysis suggested that the extra activity was caused by synaptic inputs into layer 2/3. The results of the dataset were published (see related publications).", "data_descriptor": "https://data-proxy.ebrains.eu/api/v1/buckets/p4791e-ext-d000016_NeurAct-FigureGroundStim-V1_pub/ext-d000016_NeurAct-FigureGroundStim-V1_data-descriptor.pdf", "asset_count": 82, "size_gb": 1.2402, "data_standards": ["MATLAB", "MATLAB script", "no extension"], "files": [{"path": "ExamplePenetration.m", "size": 7929, "etag": "52c26b73d70de2e2374a35270eb187ab"}, {"path": "Licence (CCBY).pdf", "size": 127919, "etag": "ae9e06da3622c4bd40eb47bab3babaa7"}, {"path": "MUA_LFP", "size": 0, "etag": "d41d8cd98f00b204e9800998ecf8427e"}, {"path": "MUA_LFP/BootstrappedCSD.mat", "size": 29717, "etag": "7dc00ffa82ba86730549ad983281b2fb"}, {"path": "MUA_LFP/CSDAcrossTrials.
[... 1 more lines not kept]
```

**Agent**

Dataset is the V1 electrophysiology (MUA/LFP). Now reading the example file's tail and the paper.

**Agent calls Bash**

```bash
grep -n "^[a-z_]*:" claims/fouke-2025.yaml; grep -n "^  [a-z_]*:" claims/fouke-2025.yaml | sort -u -k2 | head -30; tail -30 claims/fouke-2025.yaml; sed -n 1,60p tools/claims_check.py
```

```
26:schema_version: 2
27:dataset:
30:paper: doi:10.1016/j.cub.2025.04.027
31:claims:
28:  archive: dandi
117:  criterion: A claim of absence, judged on the paper's test, a two-way ANOVA followed by
172:  criterion: Angular acceleration as the Methods define it (degrees per second squared), from
191:  criterion: As in Fig1-S1.ipynb, the angular velocity toward the stimulated direction (left
153:  criterion: For each fish, the mean of its median angular velocities for the rightward
83:  criterion: Over the nine whole-field stimuli (static, and the eight directions), the paper
131:  criterion: Per stimulus, ZF against DC fish-by-stimulus median speeds with Tukey's HSD on the
39:  criterion: Records are matched by the integer stimulus code. The link holds (reproduced) when
57:  criterion: Tested without stimulus names, over all 21 stimulus codes. For each fish and code
206:  criterion: The paper shows this with representative traces and a bout analysis whose bout
38:  data: with_labels
72:  depends_on:
74:  expected:
29:  id: "001453"
33:  kind: link
163:  quote: Across directional stimuli, ZF maintained higher angular acceleration than DC
[... 104 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-018-36087-8.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Full text has Methods and the supplement (Figure S1 only). The paper links no code. Checking the schema and an EBRAINS example for the header format.

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:5000])"; grep -l "archive: ebrains" claims/*.yaml | head -3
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
[... 129 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[5000:11000])"; head -40 claims/nagelhus-2023.yaml
```

```
`: the archive and the pinned identifier of the data, e.g. 'PRIDE PXD012345' or 'Zenodo doi:10.5281/zenodo.123'.",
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
    },
    "allOf": [
     {
      "not": {
       "required": [
        "quote",
        "inferred"
       ]
[... 226 more lines not kept]
```

**Agent**

The paper is complete (main text, Methods, legends, supplement Figure S1), and it links no code. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/schnabel-2018.yaml",
 "content": "# Claims for Schnabel, Bossens, Lorteije, Self, Op de Beeck & Roelfsema (2018), \"Figure-ground\n# perception in the awake mouse and neuronal activity elicited by figure-ground stimuli in primary\n# visual cortex\", Scientific Reports 8, 17800, on EBRAINS dataset 10.25493/NHHM-1S5.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-16,\n# protocol as stated in docs/protocol.md (pilot-20).\n#\n# Text read: the version of record (open access), as the Europe PMC JATS full text (PMC6290763)\n# extracted to paper/10.1038-s41598-018-36087-8.txt, with Methods, figure legends and the\n# Supplementary Information (one page, the Figure S1 learning curves, from the publisher's PDF). No\n# PDF of the main article is under paper/. The two equations of the Methods (the CSD and d') are\n# images in the article and are missing from the text; their words survive, and the criteria below\n# name the readings that the words allow.\n#\n# Code read: none. The paper links no code, and its Data Availability statement says the data are\n# available upon request. The latency fit and the cluster-based CSD test are taken from ref. 12\n# (Self et al. 2013, PNAS), which the Methods cite for both; the fitted function is not given in\n# this paper.\n#\n# The EBRAINS dataset is described on the archive as the electrophysiological recordings in V1 of\n# awake mice (figure, edge, ground and hole responses, CSD). The behavioural experiment (claims\n# beh-*) is not named there; those claims are listed because they are main findings of the paper.\n#\n# Data the paper used (as it reports them).\n# Behaviour (KU Leuven). 8 C57BL6/J mice, about 10 weeks old, food restricted; 7 learned the task,\n# 1 failed stage 1 and was excluded. Touch-screen chambers with two screens; the mouse touched the\n# screen with a circular figure. Stage 1, light or dark circles on grey; stage 2, grating circles on\n# a uniform background; stage 3, a grating figure (vertical or horizontal) on the orthogonal grating\n# (0.08 cycles/deg, 30 deg figure at an assumed 5 cm). Criterion 80% correct on two consecutive\n# sessions. Correction trials (after a first error) are excluded. Transfer tests, each with 50% old\n# and 50% new stimuli, two sessions per condition per animal; sizes 24, 18 and 12 deg; the 18 deg\n# figure at top, bottom, left or right; figure phase shifted by 180 deg. Measured variable,\n# accuracy per animal per condition.\n# Electrophysiology (Netherlands Institute for Neuroscience). 4 male adult C57BL6/J mice,\n# head-fixed, passive viewing; 29 penetrations with a 16-contact laminar probe (100 um spacing),\n# sampled at 24.4 kHz. LFP low-passed at 200 Hz; MUA envelope (MUAe) band-passed 500 to 5000 Hz,\n# rectified, low-passed at 200 Hz and sampled at 763 Hz; spikes thresholded at about 2 SD and\n# sorted with WaveClus (85 single units; 59 with edge and hole conditions). Pupil of the\n# contralateral eye tracked at 120 Hz (ISCAN). Stimuli on a 60 Hz screen at 11 cm, for 0.5 s,\n# inter-trial interval 1 to 1.5 s. Session phases, a checkerboard (for the CSD and depth), RF\n# mapping with flashed 10 deg squares, then the figure-ground displays, a 50 deg circular grating\n# figure (80% contrast, 0.075 cycles/deg) on the orthogonal background grating, the orientations\n# swapped across trials. Four conditions, 25% of trials each, figure (figure centre on the RF),\n# edge (figure shifted 25 deg, edge on the RF), ground (figure in the opposite hemifield) and grey\n# hole (a 50 deg grey disc at the figure position on the background grating). All 29 penetrations\n# had figure and ground; 21 also had edge and 22 had the hole. Trials with motion artefacts\n# (judged by eye) and trials with eye movements (z-score of the distance from the trial's median\n# eye position above 1.5) were removed, 21% of trials. MUA channels with SNR below 2 were excluded;\n# responses were baseline subtracted (200 ms before onset) and divided by the maximum response to\n# the background. Windows 0 to 80 ms (early, transient) and 80 to 300 ms (late, sustained). Depth\n# was aligned at the lower border of the layer 4 CSD sink (depth 0, the L4/L5 border); the\n# shallowest 200 um are L2/3, then 100 um of L4, and the next 400 um split evenly into L5 and L6.\n# Statistics, paired and two-sample t-tests, repeated measures ANOVAs with Greenhouse-Geisser\n# correction, Bonferroni-corrected post hoc tests; the unit of the population MUA tests is the\n# penetration (activity averaged over trials and channels).\n#\n# Method details the paper leaves open, used by several claims below (each claim names those it uses).\n# O1, MUA normalization. \"the maximum of the response to the background grating\" is (a) the maximum\n#   over time of the trial-averaged, baseline-subtracted background response within the 0 to 500 ms\n#   stimulus period, or (b) the same within 0 to 300 ms. No smoothing is stated; none is applied\n#   (a standard choice).\n# O2, channel SNR. \"visual response divided by the standard deviation of pre-stimulus activity\" is\n#   (a) the peak of the trial-averaged background response minus baseline, or (b) the mean\n#   baseline-subtracted response in the 0 to 80 ms window, each over the SD across trials of the\n#   200 ms pre-stimulus mean. The condition is not named; the background is read, as it is the\n#   normalizing condition, with all conditions pooled as the other reading.\n# O3, trial rejection. Motion artefacts were judged by eye and cannot be redone; the trials the\n#   dataset keeps are used. The eye rule is read as (a) z-scores over all samples of the session,\n#   a trial removed when any sample exceeds 1.5, or (b) z-scores within each trial.\n# O4, layer boundaries. A contact lying exactly on a boundary (100 um steps from depth 0) is placed\n#   (a) in the deeper layer or (b) in the shallower layer. Contacts outside the 700 um span are\n#   excluded. The Methods align depth on the checkerboard CSD, the Results on the CSD to the ground\n#   stimulus; the Methods are followed, the ground CSD is the variant.\n# O5, CSD formula. The equation is missing from the text. The words give the second spatial\n#   difference of the LFP with h = 0.2 mm and sigma as stated, read as\n#   CSD(x) = -sigma (phi(x+h) - 2 phi(x) + phi(x-h)) / h^2 with the contacts 200 um apart (every\n#   other contact); the variant uses neighbouring contacts (100 um).\nschema_version: 2\npaper: doi:10.1038/s41598-018-36087-8\nclaims:\n- id: beh-stage1-learning\n  statement: Seven of eight mice learned the luminance-defined figure detection of stage 1, taking\n    9.1 sessions on average (SEM 1.5); one mouse stayed near chance after 49 sessions and was\n    excluded.\n  source: Results, Behavioral task, paragraph 1; Figure S1\n  quote: Seven mice learned the task, but one animal failed to acquire the stimuli of stage 1 ...\n    These animals took 9.1 (SEM = 1.5) sessions to master the stage 1 discrimination task based on\n    luminance only\n  expected:\n  - quantity: mice that learned stage 1, of 8\n    value: 7\n    tolerance: 0\n  - quantity: mean sessions to criterion in stage 1\n    value: 9.1\n    tolerance: 1.5\n    unit: sessions\n  criterion: Sessions to criterion counted per mouse as the number of stage 1 sessions until\n    performance exceeds 80% correct on two consecutive sessions (Methods, Setup and operant\n    procedures), correction trials excluded. Whether the two criterion sessions are counted is not\n    stated; the readings are counting through the second criterion session, or through the first.\n    Reproduced when 7 mice reach criterion and the mean is within tolerance under one reading.\n- id: beh-stage2-no-cost\n  statement: Introducing grating circles in stage 2 did not change performance; accuracy was 83%\n    for the familiar luminance stimuli and 86% for the new grating stimuli, not significantly\n    different.\n  source: Results, Behavioral task, paragraph 1; Figure 1D, left\n  quote: Mean performance for the luminance-defined stimuli, which had already been introduced at an\n    earlier stage, was 83% (SEM = 1.9%) and the accuracy for the new grating stimuli was 86% (SEM =\n    2%). This difference in accuracy was not significant\n  statistics:\n  - test: paired t-test\n    statistic: t(6) = -0.942\n    p: 0.382\n    n: 7 mice\n  expected:\n  - quantity: accuracy, familiar luminance stimuli, first stage 2 sessions\n    value: 83\n    tolerance: 1.9\n    unit: percent\n  - quantity: accuracy, new grating stimuli, first stage 2 sessions\n    value: 86\n    tolerance: 2\n    unit: percent\n  criterion: A claim of absence, judged on the paper's test, a paired t-test across the 7 mice of\n    accuracy for familiar and new stimuli in the first sessions of stage 2 (40 familiar and 60 new\n    trials per mouse, Figure 1D legend), correction trials excluded. Reproduced when p >= 0.05; the\n    difference is reported either way. Which sessions make up \"the first sessions\" is not stated\n    beyond the trial counts; the readings are the first sessions in order until 40 familiar and 60\n    new trials are reached, or the first two sessions.\n- id: beh-stage3-no-immediate-transfer\n  statement: At the start of stage 3 accuracy for the new orientation-defined figure-ground stimuli\n    (61%) was lower than for the familiar stage 2 stimuli (81%).\n  source: Results, Behavioral task, paragraph 2; Figure 1D, right\n  quote: In the early sessions, the mean accuracy for the now familiar stage 2 stimuli was 81% (SEM =\n    1%) but it was only 61% (SEM = 5%) for the new grating defined stimuli (t(6) = 3.7, p = 0.01)\n  statistics:\n  - test: paired t-test\n    statistic: t(6) = 3.7\n    p: 0.01\n    n: 7 mice\n  expected:\n  - quantity: accuracy, familiar stage 2 stimuli, early stage 3 sessions\n    value: 81\n    tolerance: 1\n    unit: percent\n  - quantity: accuracy, new figure-ground stimuli, early stage 3 sessions\n    value: 61\n    tolerance: 5\n    unit: percent\n  criterion: Per mouse, accuracy for familiar and for new stimuli over the first stage 3 sessions\n    (80 familiar and 28 new trials per mouse, Figure 1D legend), correction trials excluded;\n    paired t-test across 7 mice (the test the paper names by its t(6)). Reproduced when both\n    accuracies are within tolerance and familiar exceeds new with p < 0.05.\n- id: beh-stage3-sessions-to-criterion\n  statement: Two mice reached criterion on the figure-ground stimuli after 8 mixed sessions; the\n    other five, moved to sessions with only figure-ground stimuli, reached criterion after 3.4\n    sessions on average (SD 1.3).\n  source: Results, Behavioral task, paragraph 2; Figure S1\n  quote: Two animals reached criterion performance (80% or better) after 8 sessions ... Now they did\n    reach criterion performance after an average of 3.4 sessions (SD = 1.3)\n  expected:\n  - quantity: mice reaching criterion in mixed stage 3 sessions\n    value: 2\n    tolerance: 0\n  - quantity: mean sessions to criterion with figure-ground stimuli only\n    value: 3.4\n    tolerance: 1.3\n    unit: sessions\n- id: beh-size-generalization\n  statement: Accuracy fell for smaller figures (12, 18 and 24 deg), significantly so between 12 and\n    24 deg, but stayed above chance at every size.\n  source: Results, Behavioral task, paragraph 3; Figure 1E, second graph\n  quote: The accuracy was lower for the smaller figures (one way repeated measures ANOVA, F(2,12) =\n    5.3, p = 0.022). A paired t-test revealed that accuracy with 12° figures was lower than that\n    with 24° figures (t(6) = 2.7, p = 0.035), but for each size the accuracy remained above chance\n    level (all ps < 0.01)\n  statistics:\n  - about: effect of figure size (12, 18, 24 deg)\n    test: one way repeated measures ANOVA\n    statistic: F(2,12) = 5.3\n    p: 0.022\n    n: 7 mice\n  - about: 12 deg against 24 deg\n    test: paired t-test\n    statistic: t(6) = 2.7\n    p: 0.035\n    n: 7 mice\n  - about: each size against chance\n    p: 0.01\n    p_relation: \"<\"\n  criterion: Per mouse, accuracy on the new-size trials over the two sessions per size (Methods,\n    Setup and operant procedures), correction trials excluded. A one-way repeated measures ANOVA on\n    the three sizes (Greenhouse-Geisser if sphericity fails, Methods, Statistical testing) and a\n    paired t-test of 12 against 24 deg. The test against chance is not named; the readings are a\n    one-sample t-test of the 7 accuracies against 50% (the form of the phase test, t(6)), or a\n    binomial test on the pooled trials per size. Reproduced when the ANOVA and the paired test give\n    p < 0.05 with lower accuracy for smaller figures and every size is above chance at p < 0.01\n    under one reading.\n- id: beh-position-generalization\n  statement: Figure position affected accuracy; the top position was worse than the others, but\n    accuracy stayed above chance at all four positions.\n  source: Results, Behavioral task, paragraph 4; Figure 1E, third graph\n  quote: A change of the figure position also influenced performance (F(3,18) = 12.1, p < 0.001)\n    ... Specifically, performance for the top position was lower than that for the other positions\n    (all ps < 0.025), but the accuracy was above chance for all positions (all ps < 0.01)\n  statistics:\n  - about: effect of position (top, bottom, left, right)\n    test: repeated measures ANOVA\n    statistic: F(3,18) = 12.1\n    p: 0.001\n    p_relation: \"<\"\n    n: 7 mice\n  - about: top against each other position\n    p: 0.025\n    p_relation: \"<\"\n  - about: each position against chance\n    p: 0.01\n    p_relation: \"<\"\n  criterion: Per mouse, accuracy on the displaced-figure trials over the two sessions per position,\n    correction trials excluded. A one-way repeated measures ANOVA on four positions; post hoc paired\n    t-tests of top against each other position. Whether the post hoc p-values are Bonferroni\n    corrected (Methods, Statistical testing) is not said for this test; the readings are corrected\n    and uncorrected. Chance tests as in beh-size-generalization. Reproduced when the ANOVA has\n    p < 0.001, top is lower than each other position at p < 0.025 under one reading, and every\n    position is above chance at p < 0.01.\n- id: beh-phase-generalization\n  statement: Accuracy for figures with the grating phase shifted by 180 deg was above chance and did\n    not differ significantly from accuracy with the original phase.\n  source: Results, Behavioral task, paragraph 4; Figure 1E, right\n  quote: the accuracy for the stimulus in which the phase of the figure grating was shifted by 180°\n    (Fig. 1E , right) was above chance level (t(6) = 16.9, p < 0.001) and did not significantly\n    differ from that for the stimuli with the original phase (t(6) = 1.24, p = 0.26)\n  statistics:\n  - about: shifted phase against chance\n    test: t-test\n    statistic: t(6) = 16.9\n    p: 0.001\n    p_relation: \"<\"\n    n: 7 mice\n  - about: shifted against original phase\n    test: t-test\n    statistic: t(6) = 1.24\n    p: 0.26\n    n: 7 mice\n  criterion: Per mouse, accuracy on shifted-phase and original-phase trials of the phase sessions,\n    correction trials excluded. Above chance read as a one-sample t-test against 50% across 7 mice;\n    the comparison as a paired t-test (the absence part is judged on this test). The original-phase\n    baseline is read as (a) the old-stimulus trials of the phase sessions, or (b) the baseline\n    condition of Figure 1E (last two stage 3 sessions). Reproduced when the shifted phase is above\n    50% at p < 0.001 and the paired test gives p >= 0.05 under one reading; the difference is\n    reported either way.\n- id: fig2e-example-site\n  statement: At an example layer 2/3 site, the early response (0 to 80 ms) was similar for figure,\n    ground and edge, while in the late window (80 to 300 ms) the edge response exceeded the figure\n    response, which exceeded the ground response; the hole condition gave a delayed response.\n  source: Results, V1 activity elicited by figure-ground stimuli in awake mice, paragraph 3;\n    Figure 2E\n  quote: The amplitude of the initial response was similar in the figure, ground and edge conditions\n    (time window 0–80 ms after stimulus onset, all Ps >0.05). However, after a delay the response to\n    the edge became stronger than that to the figure, which, in turn, became stronger than the\n    response to the background (time window, 80–300 ms, ANOVA F(3,195) = 22.1, p < 0.001)\n  statistics:\n  - about: early window, figure, ground and edge\n    p: 0.05\n    p_relation: \">\"\n  - about: late window, four conditions\n    test: ANOVA\n    statistic: F(3,195) = 22.1\n    p: 0.001\n    p_relation: \"<\"\n  - about: figure against ground and edge against figure, late window\n    test: post hoc tests\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni\n  criterion: The example site is at 135 um depth in L2/3 of the example penetration of Figure 2\n    (Figure 2E legend and Results). Trials are the single-trial mean MUAe in each window, after the\n    trial rejection of the Methods (O3). Late window, a one-way ANOVA across trials of the four\n    conditions (F(3,195) implies 199 trials; the trial count is a check of the site), then\n    Bonferroni post hoc tests. Early window, the paper's test is not named; read as pairwise\n    t-tests across trials (or the same ANOVA on three conditions). Reproduced when the late ANOVA\n    has p < 0.001, figure > ground and edge > figure at p < 0.05, and no early comparison of figure,\n    ground and edge reaches p < 0.05. Partially reproduced when the late results hold but an early\n    comparison is significant. Needs the example penetration to be identifiable in the dataset.\n- id: rf-size-and-centering\n  statement: MUA receptive fields averaged 29.5 deg in size, and were centred on the figure, at a\n    mean distance of 5.2 deg from the figure centre and at most 25 deg.\n  source: Results, V1 activity elicited by figure-ground stimuli in awake mice, paragraph 4;\n    Figure 3D\n  quote: The average size of the RFs of the MUA recording sites was 29.5 degree (full width at half\n    maximum of 2D Gaussians that were fitted RF profiles, see Methods). Across the population, the\n    RFs were well centered on the figure, with an average distance between the RF-center and the\n    figure center of 5.2 degrees and a largest distance of 25 degrees\n  expected:\n  - quantity: mean RF size (FWHM)\n    value: 29.5\n    tolerance: 2.95\n    unit: deg\n  - quantity: mean distance of RF centre to figure centre\n    value: 5.2\n    tolerance: 0.52\n    unit: deg\n  - quantity: largest distance of RF centre to figure centre\n    value: 25\n    tolerance: 2.5\n    unit: deg\n  criterion: A 2D Gaussian fitted to each MUA site's response map from the flashed-square mapping\n    (Methods, Visual stimuli). The size of a 2D Gaussian is not defined; the readings are the mean\n    of the FWHM along the two axes, or the FWHM of the equal-area circle (geometric mean). The sites\n    are those passing the SNR criterion (O2); whether all sites or only L2/3 sites (on which the\n    figure was placed) enter the distances is open, and both are run. Reproduced when all three\n    values are within tolerance under one reading. Needs the RF mapping data or fitted RFs.\n- id: fig3b-edge-late\n  statement: Across penetrations the edge evoked a stronger MUA response than the background in the\n    late window (80 to 300 ms) but not significantly in the early window (0 to 80 ms).\n  source: Results, V1 activity elicited by figure-ground stimuli in awake mice, paragraph 5;\n    Figure 3B, bottom\n  quote: The edge elicited a stronger response than the background in the late, sustained\n    time-window (80–300 ms) (N = 21 penetrations, paired t-test for all penetrations for which we\n    included the edge stimulus, t(20) = 13.7, p < 0.001), but not during the early window (N = 21\n    penetrations, t(20) = 2.01, p = 0.058)\n  statistics:\n  - about: edge against background, late window\n    test: paired t-test\n    statistic: t(20) = 13.7\n    p: 0.001\n    p_relation: \"<\"\n    n: 21 penetrations\n  - about: edge against background, early window\n    test: paired t-test\n    statistic: t(20) = 2.01\n    p: 0.058\n    n: 21 penetrations\n  criterion: For each of the 21 penetrations with the edge condition, the normalized MUAe (Methods,\n    Normalization and statistics; O1, O2, O3) averaged over trials and over all channels passing\n    the SNR criterion, then averaged in each window. Which channels count as \"all layers\" is open;\n    the readings are all channels passing SNR, or only those within the 700 um span assigned to\n    layers (O4). Paired t-tests across penetrations. Reproduced when edge > background in the late\n    window at p < 0.001 and the early test gives p >= 0.05 (the absence part, judged on this test);\n    partially reproduced when the late result holds and the early test reaches p < 0.05.\n- id: fig3b-figure-late\n  statement: Across penetrations the figure evoked more MUA activity than the background in the late\n    window, with no difference in the early window.\n  source: Results, V1 activity elicited by figure-ground stimuli in awake mice, paragraph 5;\n    Figure 3B, top\n  quote: the figure stimulus elicited more activity than the background during the late response\n    phase (Fig. 3B , right) but there was no difference in activity during the early response phase\n    (0–80 ms) ... (N = 29 penetrations, paired t-tests for all penetrations, early window, t(28) =\n    1.5 p = 0.144; late window, t(28) = 5.55, p < 0.001)\n  statistics:\n  - about: figure against background, early window\n    test: paired t-test\n    statistic: t(28) = 1.5\n    p: 0.144\n    n: 29 penetrations\n  - about: figure against background, late window\n    test: paired t-test\n    statistic: t(28) = 5.55\n    p: 0.001\n    p_relation: \"<\"\n    n: 29 penetrations\n  criterion: As in fig3b-edge-late, over all 29 penetrations, figure against background. Reproduced\n    when figure > background in the late window at p < 0.001 and the early test gives p >= 0.05;\n    partially reproduced when the late result holds and the early test reaches p < 0.05.\n- id: fig3e-dprime\n  statement: In the late window, MUA sites discriminated edge from background with a mean d' of 0.79\n    and figure centre from background with a mean d' of 0.31.\n  source: Results, V1 activity elicited by figure-ground stimuli in awake mice, paragraph 5;\n    Figure 3E\n  quote: During the late, sustained response phase, the average d’ for discriminating between edge\n    and background was 0.79 (Fig. 3E ) and it was 0.31 for the discrimination between the figure\n    center and background\n  expected:\n  - quantity: mean d', edge against background, 80 to 300 ms\n    value: 0.79\n    tolerance: 0.079\n  - quantity: mean d', figure against background, 80 to 300 ms\n    value: 0.31\n    tolerance: 0.031\n  criterion: Per MUA site passing SNR (O2), single-trial mean MUAe in 80 to 300 ms, d' = difference\n    of condition means over the pooled SD (Methods, d' calculation). The equation is missing from\n    the text; the pooled SD is read as (a) sqrt((s1^2 + s2^2)/2) or (b) the trial-count-weighted\n    pooled SD. The edge average is over sites of the 21 edge penetrations, the figure average over\n    sites of all 29 penetrations. The sign is edge (or figure) minus background. Reproduced when\n    both means are within tolerance under one reading (O3 readings also apply).\n- id: fig3a-hole-delayed-response\n  statement: Across penetrations the grey hole, which put no stimulus in the RF, evoked a significant\n    delayed MUA response, with a timing comparable to the figure-ground modulation.\n  source: Results, V1 activity elicited by figure-ground stimuli in awake mice, paragraph 6;\n    Figure 3A\n  quote: We also investigated this effect across the population of penetrations and indeed observed\n    a significant delayed response (N = 22 penetrations, paired t-test for all penetrations\n    including the hole stimulus, t(21) = 4.5, p < 0.001; green in Fig. 3A ) with a timing that was\n    comparable to that of the figure-ground modulation\n  statistics:\n  - test: paired t-test\n    statistic: t(21) = 4.5\n    p: 0.001\n    p_relation: \"<\"\n    n: 22 penetrations\n  criterion: Penetration-level normalized MUAe as in fig3b-edge-late, for the 22 penetrations with\n    the hole. What the paired test compares is not stated; the readings are (a) the hole response in\n    the late window (80 to 300 ms) against the pre-stimulus baseline (200 ms), (b) the hole response\n    in the late window against its early window (0 to 80 ms), (c) the hole response against the\n    background response in the late window. Reproduced when, under one reading, the hole response is\n    larger at p < 0.001. The timing is judged with the latency method of latency-visual-before-\n    modulation applied to the hole response; comparable is read as a bootstrap difference from the\n    figure-ground modulation latency with p >= 0.05; it is reported, and the claim is partially\n    reproduced when the test holds but the timing differs.\n- id: latency-visual-before-modulation\n  statement: The visual response began at 52 ms, significantly earlier than the extra activity at the\n    edge (70 ms) and the figure-ground modulation (72 ms).\n  source: Results, Analysis of latencies, paragraph 1; Figure 3C\n  quote: The average latency of the visual response was 52 ms, which was significantly earlier than\n    the extra activity elicited by the edge with an average latency of 70 ms (p < 0.01;\n    bootstrapping test, see Methods) and the figure-ground modulation with a latency of 72 ms (p <\n    0.01)\n  statistics:\n  - about: visual response against edge modulation latency\n    test: bootstrapping test\n    p: 0.01\n    p_relation: \"<\"\n    n: 20 penetrations\n  - about: visual response against figure-ground modulation latency\n    test: bootstrapping test\n    p: 0.01\n    p_relation: \"<\"\n    n: 20 penetrations\n  expected:\n  - quantity: latency of the visual response\n    value: 52\n    tolerance: 5.2\n    unit: ms\n  - quantity: latency of edge minus background\n    value: 70\n    tolerance: 7\n    unit: ms\n  - quantity: latency of figure minus background\n    value: 72\n    tolerance: 7.2\n    unit: ms\n  criterion: The 20 penetrations with the relevant conditions (Results, Analysis of latencies). On\n    the population response (mean over penetrations of the normalized penetration MUAe), a curve is\n    fitted and latency is the time it reaches 33% of its maximum (Methods, Latency estimation); the\n    function fitted is that of ref. 12 (Self et al. 2013), not given in this paper. The visual\n    response is read as the background response (or the mean of all conditions as the variant); the\n    modulations as edge minus background and figure minus background. The bootstrap resamples (a)\n    penetrations or (b) trials within penetrations, which the paper does not say; 95% CIs from the\n    bootstrap, and p as the fraction of resamples in which the order reverses. Reproduced when the\n    three latencies are within tolerance and both differences have p < 0.01 under one reading.\n- id: latency-edge-equals-figure\n  statement: The latency of the extra activity at the edge did not differ significantly from that of\n    the figure-ground modulation at the figure centre.\n  source: Results, Analysis of latencies, paragraph 1; Figure 3C\n  quote: There was no significant difference between the timing of the extra activity elicited by\n    the edge or the center of the figure (p > 0.05)\n  statistics:\n  - test: bootstrapping test\n    p: 0.05\n    p_relation: \">\"\n    n: 20 penetrations\n  depends_on:\n  - latency-visual-before-modulation\n  criterion: A claim of absence, judged on the paper's bootstrap test of the two latencies, as in\n    latency-visual-before-modulation. Reproduced when p >= 0.05 (two-sided) and not reproduced when\n    p < 0.05; the latency difference and its 95% CI are reported. The resampling unit readings are\n    those of latency-visual-before-modulation; the paper's choice is unknown, so the outcome rests\n    on the reading the author adopts if they disagree.\n- id: fig4ab-single-units\n  statement: Single units responded alike to figure and ground in the early window, the edge slightly\n    more than the ground early; in the late window both edge and figure evoked more activity than\n    the ground.\n  source: Results, Activity of single units in V1 during texture segregation, paragraph 2;\n    Figure 4A, 4B\n  quote: the initial single unit transient responses (time-window 0–80 ms after stimulus onset) were\n    similar irrespective of whether the figure or ground fell in the RF (Fig. 4A ) (N = 85, paired\n    t-test for all single units, t(84) = 1.2, p = 0.25), but we did observe that the edge elicited a\n    slightly stronger response than the background (N = 59 ... t(58) = 2.1, p = 0.04) ... Now, the\n    edge evoked more activity than the background (N = 59, paired t-test, t(58) = 5.6, p < 0.001),\n    and the figure also evoked more activity than the background (N = 85, paired t-test for all\n    single units, t(84) = 5.0, p < 0.001)\n  statistics:\n  - about: figure against ground, early window\n    test: paired t-test\n    statistic: t(84) = 1.2\n    p: 0.25\n    n: 85 single units\n  - about: edge against ground, early window\n    test: paired t-test\n    statistic: t(58) = 2.1\n    p: 0.04\n    n: 59 single units\n  - about: edge against ground, late window\n    test: paired t-test\n    statistic: t(58) = 5.6\n    p: 0.001\n    p_relation: \"<\"\n    n: 59 single units\n  - about: figure against ground, late window\n    test: paired t-test\n    statistic: t(84) = 5.0\n    p: 0.001\n    p_relation: \"<\"\n    n: 85 single units\n  criterion: Single units as the Methods define them (WaveClus clusters with distinct waveforms, no\n    more than 3% of inter-spike intervals below 3 ms, evoked response above 2 Hz, SNR above 1.5);\n    the units the dataset provides are used if sorting cannot be redone, and the count of 85 (59\n    with edge) is checked. Per unit, mean firing rate over trials in each window (Figure 4A, 4B\n    plot firing rates), paired t-tests across units. Reproduced when figure = ground early holds\n    (p >= 0.05, judged on this test), edge > ground early at p < 0.05, and edge and figure > ground\n    late at p < 0.001. Partially reproduced when the late results hold and an early result does not.\n- id: fig4cd-single-unit-hole\n  statement: The hole stimulus gave no early increase in single-unit firing but a delayed response,\n    significant in 25 of 59 units and at the population level.\n  source: Results, Activity of single units in V1 during texture segregation, paragraph 3;\n    Figure 4C, 4D\n  quote: we did not observe such an early increase in the firing rate of the single unit population\n    (N = 59, Fig. 4C,D ). However, the hole stimulus did elicit a delayed response of the single\n    units ... This delayed activation was significant for 25 of 59 single units (t-test, p < 0.05)\n    (Fig. 4D ). The response to the hole was also significant at the population level (N = 59, t(58)\n    = 3.9, p < 0.001, Fig. 4D )\n  statistics:\n  - about: hole delayed response, population of single units\n    test: t-test\n    statistic: t(58) = 3.9\n    p: 0.001\n    p_relation: \"<\"\n    n: 59 single units\n  expected:\n  - quantity: single units with a significant delayed hole response\n    value: 25\n    tolerance: 2.5\n    unit: units of 59\n  depends_on:\n  - fig4ab-single-units\n  criterion: The 59 units with the hole condition. What the t-tests compare is not stated; the\n    readings are (a) late-window (80 to 300 ms) hole rate against pre-stimulus baseline rate, (b)\n    late-window hole rate against early-window hole rate, (c) late-window hole rate against\n    late-window ground rate; per unit across trials, and across units as a paired test (or a\n    one-sample test of the differences, the same). Figure 4D plots the hole and ground responses\n    in the transient and sustained phases. The absence of an early increase has no reported test;\n    it is judged by the same comparison in the early window (0 to 80 ms) across units at p < 0.05.\n    Reproduced when, under one reading, the population test gives p < 0.001, the count is within\n    tolerance, and the early increase is not significant.\n- id: fig5a-sustained-deep\n  statement: The response to the background grating was nearly simultaneous across layers, sustained\n    most in the deep layers (especially layer 6), and more transient and later suppressed in the\n    superficial layers.\n  source: Results, The laminar profile of figure-ground modulation, paragraph 1; Figure 5A\n  quote: The transient response was nearly simultaneous across the layers and it can be seen that\n    sustained firing rate was strongest in the deep layers, especially in layer 6, whereas the\n    response in the superficial layers was more transient and suppressed thereafter\n  criterion: The paper reports no test. Normalized MUAe to the background, aligned by depth (O4)\n    and averaged per layer over penetrations. Read as (a) the late-window (80 to 300 ms) response\n    is largest in L6 and larger in L5 and L6 than in L2/3, and (b) the late-to-early window ratio is\n    lower in L2/3 than in L5 and L6; and the onset latency (33% of maximum, as in\n    latency-visual-before-modulation) differs by no more than 10 ms between layers. Reproduced when\n    (a), (b) and the onset condition hold; partially reproduced when (a) or (b) fails.\n- id: fig5b-laminar-figure-ground\n  statement: Figure-ground modulation in the late window differed across layers, weaker in layer 5\n    than in layers 2/3 and 4.\n  source: Results, The laminar profile of figure-ground modulation, paragraph 1; Figure 5B, left\n  quote: There was a main effect of layer (F(1.36, 38.1) = 6.4, p = 0.009). Post-hoc tests revealed\n    that the figure-ground modulation in layer 5 was weaker than that in layer 2/3 (p = 0.017) and\n    layer 4 (p = 0.025)\n  statistics:\n  - about: main effect of layer\n    test: repeated measures ANOVA, Greenhouse-Geisser corrected\n    statistic: F(1.36, 38.1) = 6.4\n    p: 0.009\n    n: 29 penetrations\n  - about: L5 against L2/3\n    test: post hoc test\n    p: 0.017\n    corrected: Bonferroni\n  - about: L5 against L4\n    test: post hoc test\n    p: 0.025\n    corrected: Bonferroni\n  criterion: Per penetration and layer (L2/3, L4, L5, L6 by the depth rule of the Methods; O4), the\n    mean over channels of normalized figure minus background MUAe in 80 to 300 ms (O1 to O3). A\n    one-way repeated measures ANOVA with factor layer across 29 penetrations, Greenhouse-Geisser\n    corrected; Bonferroni-corrected paired post hoc tests. A penetration with no valid channel in\n    a layer cannot enter a repeated measures ANOVA; the paper keeps 29, so the readings are to keep\n    all channels in the layer regardless of SNR when none pass, or to drop the penetration (and\n    report n). Reproduced when the layer effect has p < 0.05 and L5 < L2/3 and L5 < L4 at p < 0.05.\n- id: fig5b-laminar-edge\n  statement: Edge-ground modulation followed the same laminar pattern, stronger in layers 2/3 and 4\n    than in layers 5 and 6, and weaker in layer 6 than in layer 5.\n  source: Results, The laminar profile of figure-ground modulation, paragraph 1; Figure 5B, right\n  quote: The difference in activity elicited by the edge and the background (Fig. 5B , right panel)\n    followed the same pattern (F(1.76, 35.3) = 27.3, p < 0.001). Post-hoc tests revealed that the\n    edge-ground modulation in layer 2/3 and layer 4 was stronger than that in layers 5 and 6 (all ps\n    < 0.001), while the modulation in layer 6 was weaker than that in layer 5 (p < 0.01)\n  statistics:\n  - about: main effect of layer\n    test: repeated measures ANOVA, Greenhouse-Geisser corrected\n    statistic: F(1.76, 35.3) = 27.3\n    p: 0.001\n    p_relation: \"<\"\n    n: 21 penetrations\n  - about: L2/3 and L4 against L5 and L6\n    test: post hoc tests\n    p: 0.001\n    p_relation: \"<\"\n    corrected: Bonferroni\n  - about: L6 against L5\n    test: post hoc test\n    p: 0.01\n    p_relation: \"<\"\n    corrected: Bonferroni\n  criterion: As in fig5b-laminar-figure-ground, for edge minus background over the 21 edge\n    penetrations. Reproduced when the layer effect has p < 0.001, the four comparisons of L2/3 and\n    L4 against L5 and L6 have p < 0.001, and L6 < L5 at p < 0.01; partially reproduced when the\n    layer effect holds and some post hoc results do not.\n- id: fig5a-laminar-hole\n  statement: The delayed response to the hole occurred in all layers, weaker in layer 2/3 than in the\n    other layers.\n  source: Results, The laminar profile of figure-ground modulation, paragraph 2; Figure 5A, right\n  quote: There was a main effect of layer (F(1, 21) = 8.7, p < 0.01) with weaker activity in layer\n    2/3 than in the other layers (all ps < 0.05)\n  statistics:\n  - about: main effect of layer\n    test: repeated measures ANOVA\n    statistic: F(1, 21) = 8.7\n    p: 0.01\n    p_relation: \"<\"\n    n: 22 penetrations\n  - about: L2/3 against each other layer\n    test: post hoc tests\n    p: 0.05\n    p_relation: \"<\"\n    corrected: Bonferroni\n  criterion: Per penetration and layer, the normalized hole response (O1 to O4) in the window the\n    paper uses for delayed activity, read as (a) 80 to 300 ms, or (b) 0 to 300 ms. A repeated\n    measures ANOVA with factor layer across the 22 hole penetrations; the reported degrees of\n    freedom (1, 21) match a Greenhouse-Geisser or lower-bound correction with epsilon 1/3, so the\n    corrected F test is run and its epsilon reported. Bonferroni post hoc tests. Reproduced when,\n    under one reading, the layer effect has p < 0.01 and L2/3 is lower than each other layer at\n    p < 0.05.\n- id: fig6a-csd-feedforward\n  statement: The background grating evoked an early, strong current sink in layers 2/3 and 4,\n    followed by a sink in layer 5.\n  source: Results, The current-source density profile across the layers, paragraph 1; Figure 6A\n  quote: The visually driven response caused a strong and early sink in L2/3 and L4, which was\n    followed by another sink in L5\n  criterion: CSD from the trial-averaged LFP to the background stimulus (Methods, CSD analysis; O5),\n    aligned on depth and averaged over penetrations. Significance by cluster-based t-tests as in\n    ref. 12 (Methods; Figure 6 legend, p < 0.05), across penetrations against the pre-stimulus\n    CSD. Reproduced when a significant sink begins first in L2/3 to L4 and a later significant sink\n    appears in L5.\n- id: fig6b-figure-sink-l23\n  statement: The figure, compared with the background, caused an extra current sink in layer 2/3\n    from about 70 ms, with a source in layer 5, coinciding with the figure-ground modulation of\n    spiking; the edge-minus-background CSD was almost the same.\n  source: Results, The current-source density profile across the layers, paragraph 1; Figure 6B, 6C\n  quote: The figure caused an extra sink in L2/3 starting around 70 ms after the stimulus onset, which\n    was accompanied by a source in layer 5. The timing of this sink coincided with the effect of\n    figure-ground organization on the spiking activity. The CSD difference between edge and ground\n    was almost identical to the difference between figure center and ground\n  criterion: Figure minus background and edge minus background CSD (O5), per penetration, aligned\n    and averaged; cluster-based t-tests across penetrations (ref. 12) at p < 0.05. Reproduced when\n    the figure difference has a significant sink in L2/3 starting between 50 and 100 ms (read as\n    \"around 70 ms\"; the window is chosen here and stated as such) with a significant source in L5,\n    and the edge difference shows a sink in L2/3 in the same window. Partially reproduced when the\n    L2/3 sink holds and the L5 source does not.\n- id: fig6d-hole-csd\n  statement: The hole stimulus evoked a CSD that began with a sink in layer 5, followed by a sink in\n    layer 2/3 that moved down toward layer 5, resembling the figure-minus-ground CSD.\n  source: Results, The current-source density profile across the layers, paragraph 2; Figure 6D\n  quote: It started with a sink in layer 5 ... Interestingly, this initial sink was followed by a\n    sink in layer 2/3 that then moved down towards layer 5, resembling the difference between CSDs\n    evoked by the figure and the background\n  depends_on:\n  - fig6b-figure-sink-l23\n  criterion: Hole CSD (O5) over the 22 hole penetrations, aligned and averaged; cluster-based\n    t-tests (ref. 12) at p < 0.05. Reproduced when the earliest significant sink is in L5, a later\n    significant sink appears in L2/3, and that sink's lower edge lies deeper at later times. The\n    resemblance to Figure 6B is reported as the correlation of the two CSD maps after the L2/3 sink\n    onset; it is described, not judged.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/schnabel-2018.yaml paper/10.1038-s41598-018-36087-8.txt; grep -n "—\|rather" claims/schnabel-2018.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/schnabel-2018.yaml'))
def walk(x):
    if isinstance(x,dict):
        for v in x.values(): yield from walk(v)
    elif isinstance(x,list):
        for v in x: yield from walk(v)
    elif isinstance(x,str): yield x
print([s[:60] for s in walk(d) if ': ' in s])
print(sum('criterion' in c for c in d['claims']), sum('statistics' in c for c in d['claims']), sum('expected' in c for c in d['claims']))
E
```

```
[]
23 16 8
```

**Agent**

I wrote `claims/schnabel-2018.yaml`. The quote checker passes: 24 claims, 24 quotes, 34 statistical values, 0 problems. Nothing is committed.

**Text read:** the version of record, from the Europe PMC open-access full text (PMC6290763). It has the main text, Methods and figure legends, plus the one-page Supplementary Information (the Figure S1 learning curves). There is no PDF of the main article under `paper/`, and none was needed. The paper links no code, and its Data Availability statement says the data are "available upon request".

**Claims:** 24. All 24 have quotes and none uses `inferred`; 16 carry statistics, 8 have expected values, and 23 have criteria. The one without a criterion is settled by its expected values.
- **Behaviour (7 claims):** stage 1 learning, stage 2, stage 3 transfer, stage 3 sessions to criterion, and generalization across size, position and phase. The archive's description of the dataset covers only the V1 recordings, so these claims are probably not testable on it. The opening comment says so.
- **V1 recordings (17 claims):** the Fig 2E example recording site, RF size and centring, figure and edge against ground in the early and late windows (MUA), d′, the hole response, latencies (52, 70 and 72 ms) and the edge-versus-figure latency, single units (Fig 4A–D), the laminar profiles (sustained response, figure-ground, edge-ground, hole) and the CSD (Fig 6A–D).

**Details the paper leaves open, with the readings named:**
- **MUA normalization:** the maximum of the background response over 0–500 ms or over 0–300 ms. No smoothing is applied, as a standard choice.
- **Channel signal-to-noise ratio (SNR):** the "visual response" is either the peak or the mean over 0–80 ms. The condition is the background, or all conditions pooled.
- **Trial rejection:** motion artefacts were judged by eye, so the trials the dataset keeps are used. The eye-movement z-score is computed over the whole session or within each trial.
- **Layer boundaries:** a contact on a boundary goes to the deeper or the shallower layer. Depth is aligned on the checkerboard CSD (Methods), with the ground-stimulus CSD (Results) as the variant.
- **CSD formula:** the equation is missing from the text. Readings are a second difference over contacts 200 µm apart (h = 0.2 mm), or over neighbouring contacts.
- **d′:** the pooled SD is either the root mean square of the two SDs or the trial-weighted pooled SD.
- **Penetration averages:** all channels passing SNR, or only channels within the 700 µm span assigned to layers.
- **Hole MUA paired t-test (t(21)):** the late window against the baseline, against the hole's own early window, or against the background.
- **Single-unit hole tests:** the same three readings.
- **Latency bootstrap:** resampling penetrations or trials.
- **Laminar hole ANOVA:** the window is 80–300 ms or 0–300 ms. Its F(1, 21) implies an epsilon of 1/3.
- **Laminar ANOVAs:** a penetration with no valid channel in a layer either keeps all its channels in that layer or is dropped.
- **Behaviour:**
  - the chance test is a one-sample t-test against 50% or a binomial test
  - whether the position post hoc tests are Bonferroni-corrected
  - which sessions make up the "first sessions"
  - the baseline for the original-phase comparison
  - how sessions to criterion are counted
- **Fig 2E example site:** the test for the early window is not named; pairwise t-tests across trials are the reading.
- **Thresholds chosen here, not by the paper:** the Fig 5A comparison measures, and a 50–100 ms window for "around 70 ms" in the CSD claim. Both are stated as my choices in the claims.

**Missing from the paper that a claim needed:**
- The fitted latency function is given only in ref. 12 (Self et al. 2013), and so is the cluster-based CSD test.
- The two equations (CSD and d′) are lost as images in the text.
- No Fig 1E accuracy values appear in the text, so the generalization claims rest on their tests alone.
- No test is reported for the absence of an early single-unit hole response, or for the Fig 5A laminar description.

## End of run

13 turns, 4 minutes, $1.23 at API prices, result: success.
