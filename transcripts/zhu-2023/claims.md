# zhu-2023 · claims · run 48228166266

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
sed -n 1,80p tools/claims_check.py; wc -l paper/*.txt; head -30 paper/*.txt; ls -t claims | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt",
 "offset": 30,
 "limit": 200
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt",
 "offset": 30,
 "limit": 90
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt",
 "offset": 120,
 "limit": 80
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt",
 "offset": 200,
 "limit": 80
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41593-023-01453-x.txt",
 "offset": 280,
 "limit": 300
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/zhu-2023.yaml 2>/dev/null; ls papers | head; grep -rl "000572" --include=*.yaml . 2>/dev/null | grep -v transcripts | head; ls questions 2>/dev/null | grep zhu
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41593-023-01453-x
title: Activity map of a cortico-cerebellar loop underlying motor planning
datasets:
- archive: dandi
  id: '000572'
  relation: primary
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
./targets/description_papers.yaml
./papers/match/000572.yaml
./papers/manifest.yaml
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/match/000572.yaml; grep -n -A12 "000572" targets/description_papers.yaml | head -40
```

```
# Whether each paper DANDI:000572 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dandi
  id: '000572'
date: '2026-12-09'
papers:
- doi: 10.1038/s41593-023-01453-x
  relation: IsDescribedBy
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names DANDI:000572 and no other dataset.
114:  "000572":
115-    - doi: 10.1038/s41593-023-01453-x
116-      title: "Activity map of a cortico-cerebellar loop underlying motor planning"
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
curl -s https://api.dandiarchive.org/api/dandisets/000572/versions/0.230826.0140/info/ | python -c "import json,sys;d=json.load(sys.stdin);m=d.get('metadata',d);print(m.get('name'));print(m.get('description'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1))" | head -250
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
python -c "import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1))"; head -40 claims/zynudheen-2026.yaml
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
[... 122 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 40,140p claims/zynudheen-2026.yaml
```

```
#      ms (chosen here, not from the paper); the outcome is the one they all give.
#   R. The response test. (a) the mean of the baseline-corrected rate over 0 to 0.4 s exceeds 5
#      sigma (Methods 2.9.2, "its mean firing rate after stimulus onset"); (b) the rate crosses 5
#      sigma at any time in 0 to 0.4 s (Figure 2E and 2.9.2, "Units that never crossed the
#      response threshold"). Sigma is the standard deviation over -0.4 to 0 s of the trial-averaged,
#      baseline-corrected rate; its computation from single trials is a variant.
#   A. The AUC window. (a) 0 to 0.4 s after stimulus onset (Methods 2.9.4); (b) 0.4 s starting at
#      the threshold crossing (Figure 2 legend). Positive part of the rate only ("AUC of the
#      positive rate response").
schema_version: 2
dataset:
  archive: dandi
  id: "002133"
paper: doi:10.3389/fphys.2026.1898182
claims:
- id: methods-units-bees
  statement: Spike sorting gave 140 units, potential MBONs, from 43 bees.
  source: Methods, Spike sorting, paragraph 1; Figure 3A legend
  quote: In total, we extracted 140 units from 43 animal preparations.
  expected:
[... 81 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "claims/zhu-2023.yaml",
 "content": "# Claims for Zhu, Hasanbegović, Liu, Gao & Li (2023), Nature Neuroscience, \"Activity map of a\n# cortico-cerebellar loop underlying motor planning\", doi:10.1038/s41593-023-01453-x, on dandiset\n# 000572.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-09,\n# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).\n#\n# Text read. The version of record, as the open access JATS text from Europe PMC (PMC10620095):\n# main text, Methods, the legends of Figures 1 to 8 and of Extended Data Figures 1 to 10. The\n# Supplementary information is a Reporting Summary only; the Source Data files (Excel, at the\n# article page) were not read. No PDF was available, so no figure was opened and no number below\n# is read from a figure; values shown only in figures are named as such.\n#\n# Code read. None. The Code availability statement says \"Custom codes are available from the\n# corresponding authors upon request.\" Every method detail below is from the Methods or the\n# figure legends, and details they leave open are named in the criteria.\n#\n# Data the paper used, as it reports them. 66 mice (older than P60, both sexes). Electrophysiology:\n# 41 L7-cre x Ai32 mice (ChR2 in Purkinje cells), 64-channel Cambridge NeuroTech H2 probes (2\n# shanks, 25 um spacing), Intan at 20 kHz; cerebellar recordings in the left hemisphere, 1,366\n# single units from 36 mice, 271 sessions, 542 penetrations, unit positions in Allen CCFv3 from\n# DiI/DiR tracks; 244 of the units are identified Purkinje cells with simple (SS) and complex (CS)\n# spikes. ALM recordings (both hemispheres, Kilosort2 and Phy) during photostimulation of the right\n# cerebellum. Two Sim1_KJ18-cre x Ai32 mice: ALM photostimulation with cerebellar recordings in\n# naive, awake mice (Extended Data Fig. 2e-i). Behaviour: delayed response task; trial starts with\n# pole movement onset; sample epoch 1.3 s, delay epoch 1.3 s, auditory go cue (3.4 kHz, 0.1 s);\n# answer window 1.5 s; trial types 'lick right' and 'lick left' by instructed direction; outcomes\n# correct, error, early lick, ignore; licks and reaction times; side and bottom videos at 200 or\n# 294 Hz. Optogenetics: 4 x 4 grid over the left cerebellum (4 mice), a posterior vermis spot\n# (lobule VII; 6 or 7 mice, see fig4a-mapping-counts), a four-spot session design (5 mice), and\n# photostimulation during cerebellar (Fig. 5) and ALM (Fig. 6) recordings; photostimulus 40 Hz\n# near-sinusoid, 0.4 s plus 0.1 s ramp, in the first 500 ms of an epoch. Anatomy (19 C57BL/6J\n# mice): AAV1 anterograde tracing from right ALM (7 mice; 3 more with AAV1-cre and Cre-dependent\n# tdTomato in the pons), rabies tracing of Purkinje cells via VM thalamus and fastigial nucleus (5\n# mice) and via VAL thalamus and dentate nucleus (4 mice); annotated mossy fiber terminals and\n# Purkinje cells in CCF. The dandiset's archive description is \"An activity map of the cerebellar\n# cortex during a delayed response task\"; which of these parts it holds is for the author to find.\n# Outside data named by the paper: the MouseLight database (ml-neuronbrowser.janelia.org) and the\n# Source Data files at the article page (Figs. 1e,h, 3b,e-g, 4b,d, 7d; Extended Data Figs. 1c,h,i,\n# 2c,h,i, 3d,g,j, 4b, 6a, 7d, 8b-f).\n#\n# Methods common to the neural claims, from the Methods (Behavior; Selectivity; Registration of\n# units to CCF; Definition of lobules and sub-lobules; Definition of input-dominant,\n# output-dominant and conjunction regions). Time zero is pole movement onset; sample epoch 0 to 1.3\n# s, delay 1.3 to 2.6 s, go cue at 2.6 s; baseline the 500 ms before the sample epoch. A neuron is\n# selective in an epoch when its spike counts in that epoch differ between 'lick right' and 'lick\n# left' correct trials (two-tailed t-test, P < 0.01). Preference is set from 15 'lick right' and 15\n# 'lick left' correct trials, and selectivity is the spike rate of the preferred minus the\n# non-preferred trial type on the remaining correct trials; a neuron's delay selectivity is that\n# difference averaged over the delay epoch. Population time courses use a 200 ms averaging window\n# (Fig. 2e legend). Units are assigned to lobules by Allen Reference Atlas annotation of their CCF\n# coordinates; SIM, Crus 1 and Crus 2 are split at 2.5, 3.2 and 2.7 mm lateral from the midline.\n# Conjunction regions are medial SIM, medial Crus 1, medial Crus 2 and lobule VII; input-dominant\n# regions lateral SIM, lateral Crus 1, lateral Crus 2 and PRM; output-dominant regions COPY,\n# lobules II to VI and VIII to X; lobule I, PFL and FL are excluded (the Statistics section also\n# lists lobules II and III as excluded for not being sampled). Open details, shared by the claims\n# that use them (each criterion says which):\n#   W. The response epoch's length is not given. Readings: (a) 1.3 s from go cue onset, as long as\n#      the sample and delay epochs; (b) 1.5 s from go cue onset, the answer window of Methods,\n#      Behavior.\n#   T. Which trials enter the significance test. Readings: (a) all correct trials of the neuron;\n#      (b) only the trials left after the 15 + 15 used to set preference. The 15 + 15 trials are\n#      drawn at random (a standard choice; the Methods do not say how they are chosen), and a\n#      neuron with fewer than 16 correct trials of a type has no selectivity value.\n#   E. Whether early lick trials count as correct trials in neural analyses. Readings: (a)\n#      excluded, as in the performance calculation of the Methods; (b) included when the first lick\n#      after the go cue is correct.\n#   M. The CCF midline for the sub-lobule thresholds is the standard one, 5.7 mm from the left edge\n#      of the 11.4 mm wide CCFv3 volume; this is a standard choice.\nschema_version: 2\npaper: doi:10.1038/s41593-023-01453-x\nclaims:\n- id: methods-recording-yield\n  statement: The cerebellar activity map holds 1,366 single units from 36 mice, recorded in 271\n    sessions over 542 penetrations, all in the left hemisphere.\n  source: Methods, Spike sorting, paragraph 2; Results, An activity map of the cerebellar cortex,\n    paragraph 2; Figure 2c legend; Extended Data Figure 4g legend\n  quote: In total, we obtained 1,366 single units from 36 mice across 271 sessions\n  expected:\n  - quantity: cerebellar single units\n    value: 1366\n    tolerance: 136.6\n  - quantity: mice with cerebellar units\n    value: 36\n    tolerance: 3.6\n  - quantity: sessions\n    value: 271\n    tolerance: 27.1\n  - quantity: penetrations\n    value: 542\n    tolerance: 54.2\n  criterion: Count the cerebellar single units recorded during the task, the mice and the\n    sessions that contribute them, and the distinct penetrations where the dataset records them;\n    the ALM units and the units from the Sim1_KJ18-cre mice are counted apart. The hemisphere of\n    each unit is reported.\n- id: methods-expert-performance\n  statement: Mice recorded during behaviour were expert, with a performance of 78.55% ± 6.83% (mean\n    ± s.d. across mice).\n  source: Methods, Electrophysiology, paragraph 4\n  quote: 'All electrophysiology recordings in behaving mice were performed in well-trained expert\n    mice (performance: 78.55% ± 6.83%, mean ± s.d. across mice)'\n  expected:\n  - quantity: performance, mean across mice\n    value: 78.55\n    tolerance: 6.83\n    unit: percent correct\n  criterion: Performance is the fraction of correct choices among trials without early licks and\n    without ignores (Methods, Performance calculation), in control (non-photostimulation) trials,\n    first per mouse over all its recording sessions, then the mean and s.d. across mice. The\n    tolerance is the reported s.d. Whether the paper took the mean over mice from pooled trials or\n    from per-session values is open; readings (a) pooled trials per mouse, (b) mean of session\n    performances per mouse.\n- id: methods-anatomy-counts\n  statement: The tracing data comprise 28,292 annotated mossy fiber terminals, 4,328 Purkinje cells\n    labeled from the fastigial nucleus and 2,254 labeled from the dentate nucleus; 134, 82 and 32\n    of them, and 13 of the 1,366 units (14 of 542 penetrations), fall past the end of the CCF\n    template.\n  source: Methods, Alignment to CCF, paragraph 2; Methods, Registration of units to CCF\n  quote: This encompassed a small number of mossy fiber terminals (134/28,292) and Purkinje cells\n    (82/4,328 for retrograde labeling from the fastigial nucleus, 32/2,254 for labeling from the\n    dentate nucleus\n  expected:\n  - quantity: annotated mossy fiber terminals\n    value: 28292\n    tolerance: 2829.2\n  - quantity: Purkinje cells labeled via the fastigial nucleus\n    value: 4328\n    tolerance: 432.8\n  - quantity: Purkinje cells labeled via the dentate nucleus\n    value: 2254\n    tolerance: 225.4\n  - quantity: units registered to the last template section\n    value: 13\n    tolerance: 1.3\n  criterion: Counts of annotated terminals and cells across the 7, 5 and 4 mice, and of units\n    whose CCF position is on the last coronal section of the template, where the dataset holds\n    them.\n- id: fig1e-alm-input-divergent\n  statement: ALM inputs to the cerebellar cortex (mossy fiber terminals from AAV1 tracing in 7\n    mice) are divergent, mainly targeting the hemispheres and the posterior vermis, with a\n    topography consistent across injections.\n  source: Results, Divergent and convergent connectivity of cerebellar cortex with the ALM,\n    paragraphs 2 and 3; Figure 1e; Extended Data Figure 1c,d\n  quote: The ALM provided divergent inputs to the cerebellar cortex, primarily targeting the\n    hemispheres and posterior vermal regions\n  criterion: Normalized mossy fiber density per lobule as in the Methods (Normalized mossy fiber\n    projection density), per mouse, both hemispheres combined. Reproduced when the hemispheric\n    lobules (SIM, Crus 1, Crus 2, PRM, COPY) and posterior vermal lobules (VI to IX) carry the\n    highest mean densities, and at least five lobules exceed the input threshold of 1e-11 used in\n    the Methods, so that the input is spread over many lobules. The per-lobule values are shown\n    only in Figure 1e; where the author can read them there, they are compared.\n- id: ed1h-contralateral-stronger\n  statement: Each ALM hemisphere innervates both cerebellar hemispheres, more strongly the\n    contralateral one.\n  source: Results, Divergent and convergent connectivity of cerebellar cortex with the ALM,\n    paragraph 3; Figure 1e; Extended Data Figure 1h\n  quote: Each hemisphere of the ALM innervated both hemispheres of the cerebellar cortex, although\n    the projections were stronger in the contralateral hemisphere\n  criterion: Normalized mossy fiber density computed per hemisphere (Methods, Normalized mossy\n    fiber projection density, last sentence of paragraph 1; Extended Data Fig. 1h uses the 3\n    AAV1-cre mice, Fig. 1e the 7 AAV1 mice). Reproduced when both hemispheres hold terminals in\n    every mouse and the contralateral (left) hemisphere's total density exceeds the ipsilateral in\n    the mean over mice. The paper reports no test.\n- id: ed1eg-cre-control-similar\n  statement: Labeling only ALM-recipient pontine neurons (AAV1-cre in ALM, Cre-dependent tdTomato\n    in the pons, 3 mice) gives an input topography similar to the AAV1 tracing.\n  source: Results, Divergent and convergent connectivity of cerebellar cortex with the ALM,\n    paragraph 3; Extended Data Figure 1e-g,i\n  quote: The resulting input topography was similar\n  criterion: Per-lobule normalized densities (both hemispheres combined) of the two experiments,\n    mean over mice, compared as in Extended Data Fig. 1i. The paper gives no measure of\n    similarity; readings (a) Pearson correlation across lobules, (b) Spearman correlation across\n    lobules. Reproduced when the correlation is positive and significant (P < 0.05) under one\n    reading.\n- id: ed2-mouselight-divergent\n  statement: Of 21 MouseLight pontine neurons with cerebellar axons, 8 lie in ALM-recipient pons;\n    each sends divergent mossy fibers to several cerebellar lobules, and 7 of the 8 innervate both\n    conjunction and input-dominant regions.\n  source: Results, Divergent and convergent connectivity of cerebellar cortex with the ALM,\n    paragraph 3; Methods, Analysis of pontine neuron reconstruction from the MouseLight database;\n    Extended Data Figure 2a-d; Discussion, paragraph 3\n  quote: In total, 8 pontine neurons were located in ALM-recipient pons (of 21)\n  data: with_inputs\n  expected:\n  - quantity: MouseLight pontine neurons with cerebellar axons\n    value: 21\n    tolerance: 2.1\n  - quantity: neurons in ALM-recipient pons\n    value: 8\n    tolerance: 0.8\n  - quantity: of these, neurons innervating both conjunction and input-dominant regions\n    value: 7\n    tolerance: 0.7\n  criterion: The MouseLight NeuronBrowser query of the Methods (soma in 'pons'; axon in\n    'cerebellum', threshold 'any'); ALM-recipient pons from the paper's two-colour ALM injections\n    (Extended Data Fig. 2a), which the author needs from the dataset or must block on; axon\n    endings assigned to lobules by CCF annotation. Reproduced when the counts are within\n    tolerance and each of the 8 neurons has axon in at least two lobules. The MouseLight database\n    has grown since 2023, so the count of 21 may differ for that reason, which is reported.\n- id: ed2ei-functional-alm-input\n  statement: Photostimulating ALM pyramidal-tract neurons changes cerebellar firing more in input\n    regions, in line with mossy fiber density; the effect size and the fraction of responsive\n    neurons differ between conjunction, input-dominant and output-dominant regions.\n  source: Results, Divergent and convergent connectivity of cerebellar cortex with the ALM,\n    paragraph 3; Extended Data Figure 2e-i\n  quote: The light-evoked activity in different cerebellar regions was correlated with the density\n    of mossy fiber terminals\n  statistics:\n  - about: normalized firing rate change, three regions\n    test: Kruskal-Wallis one-way ANOVA\n    statistic: H(2) = 33.51\n    p: 5.28e-8\n    n: 202 conjunction, 113 input-dominant and 78 output-dominant neurons from 2 mice\n  - about: conjunction against input-dominant\n    test: post hoc pair-wise Mann-Whitney U test\n    p: 0.0137\n  - about: conjunction against output-dominant\n    test: post hoc pair-wise Mann-Whitney U test\n    p: 6.3769e-6\n  - about: input-dominant against output-dominant\n    test: post hoc pair-wise Mann-Whitney U test\n    p: 6.6871e-8\n  - about: fraction of responsive neurons, conjunction against input region\n    test: chi-squared test\n    statistic: Χ2(1) = 19.4713\n    p: 1.021e-5\n  - about: fraction of responsive neurons, conjunction against output region\n    test: chi-squared test\n    statistic: Χ2(1) = 24.7457\n    p: 6.541e-7\n  - about: fraction of responsive neurons, input against output region\n    test: chi-squared test\n    statistic: Χ2(1) = 59.682\n    p: 1.115e-14\n  expected:\n  - quantity: conjunction region neurons\n    value: 202\n    tolerance: 20.2\n  - quantity: input-dominant region neurons\n    value: 113\n    tolerance: 11.3\n  - quantity: output-dominant region neurons\n    value: 78\n    tolerance: 7.8\n  criterion: Sim1_KJ18-cre x Ai32 mice, awake and not in a task; 20 Hz pulse trains (455 ms) in\n    two-thirds of trials at 1.5 or 4 mW average power (Methods, ALM photostimulation). Effect size\n    per neuron is the firing rate during the photostimulation window divided by the rate in\n    control trials in the same window (Extended Data Fig. 2i legend). Open details. The window\n    is (a) the 455 ms pulse train, or (b) 500 ms from the first pulse. The power for the effect\n    size is not stated; readings (a) both powers pooled, (b) 4 mW only. A neuron's significant\n    change has no named test; readings (a) two-tailed t-test on spike counts, P < 0.01 (the\n    Methods' selectivity test), (b) Mann-Whitney U test, P < 0.05 (the Methods' ramping test);\n    proportions use 4 mW. Post hoc tests two-sided, uncorrected, as no correction is named.\n    Reproduced when, under one reading, the Kruskal-Wallis test and all three pairwise\n    Mann-Whitney tests and chi-squared tests have P < 0.05, and the ordering of median effect size\n    across the three regions follows the ordering of their mossy fiber density (Extended Data Fig.\n    2h, Figure 3b). Partially reproduced when the Kruskal-Wallis test holds but some pairwise test\n    does not.\n- id: fig1h-output-purkinje\n  statement: Purkinje cells projecting to the ALM-projecting thalamus through the fastigial\n    nucleus (5 mice) lie throughout the vermis and in parts of Crus 1/2 and simplex.\n  source: Results, Divergent and convergent connectivity of cerebellar cortex with the ALM,\n    paragraph 5; Figure 1h\n  quote: Labeled Purkinje cells were prevalent throughout the vermal regions, and also notably in\n    parts of Crus 1/2 and the simplex lobule\n  criterion: Normalized Purkinje cell density per lobule, left hemisphere only, per mouse (Methods,\n    Normalized mossy fiber projection density and Purkinje cell density). Reproduced when the\n    vermal lobules (II to X) and SIM, Crus 1 and Crus 2 exceed the output threshold of 1e-11 in\n    the mean over mice and PRM does not, as the Methods' region lists imply.\n- id: ed3ab-vm-projecting-caudal-fn\n  statement: Fastigial neurons projecting to VM thalamus (the rabies starter cells) lie in the\n    caudal fastigial nucleus.\n  source: Results, Divergent and convergent connectivity of cerebellar cortex with the ALM,\n    paragraph 4; Extended Data Figure 3a,b\n  quote: VM-projecting neurons were localized to the caudal portion of the fastigial nucleus\n  criterion: Starter cell positions in CCF, 5 mice pooled. Reproduced when more than half of the\n    starter cells lie posterior to the antero-posterior midpoint of the fastigial nucleus in the\n    Allen annotation. The paper gives no measure; the midpoint split is a reading chosen here for\n    \"caudal portion\".\n- id: ed3fj-dentate-distinct\n  statement: Rabies tracing via VAL thalamus and the dentate nucleus (4 mice) labels a Purkinje\n    cell pattern distinct from the fastigial pathway, located more laterally.\n  source: Results, Divergent and convergent connectivity of cerebellar cortex with the ALM,\n    paragraph 4; Extended Data Figures 3f-j and 7a\n  quote: In contrast, retrograde rabies tracing from thalamic ventral-anterior-lateral nucleus and\n    the dentate nucleus produced a distinct pattern of Purkinje cell labeling\n  criterion: Per-lobule normalized Purkinje cell density for the two pathways (Extended Data Fig.\n    3j) and the mediolateral distance of labeled cells from the midline. Reproduced when the mean\n    mediolateral distance of DN-pathway cells exceeds that of FN-pathway cells and the lobule\n    with the highest density differs between the pathways. No test is reported.\n- id: fig3b-input-output-misaligned\n  statement: Cerebellar regions giving outputs to the ALM are largely misaligned with those\n    receiving ALM inputs, but medial SIM, medial Crus 1, medial Crus 2 and lobule VII have both\n    (conjunction regions).\n  source: Results, Divergent and convergent connectivity of cerebellar cortex with the ALM,\n    paragraph 5; Figure 3b; Methods, Definition of input-dominant, output-dominant and\n    conjunction regions\n  quote: Interestingly, the cerebellar regions providing outputs to the ALM were largely\n    misaligned with the cerebellar regions receiving ALM inputs. Nevertheless, patches of\n    cerebellar regions exhibited a conjunction of input and output labeling\n  depends_on:\n  - fig1e-alm-input-divergent\n  - fig1h-output-purkinje\n  criterion: Per lobule and sub-lobule (thresholds of the Methods; opening comment, M), the mean\n    over mice of normalized mossy fiber density (both hemispheres) and of normalized Purkinje cell\n    density (left hemisphere), each against the threshold 1e-11. Reproduced when the\n    classification gives the Methods' lists (conjunction medial SIM, medial Crus 1, medial Crus\n    2, lobule VII; input-dominant lateral SIM, lateral Crus 1, lateral Crus 2, PRM;\n    output-dominant COPY, II to VI, VIII to X; neither lobule I, PFL, FL) for at least 17 of the\n    20 lobules and sub-lobules, and partially reproduced for 14 to 16.\n- id: fig2e-selective-counts\n  statement: Few neurons are trial-type selective during the sample epoch (42 of 1,366), more\n    during the delay (134) and many during the response epoch (402).\n  source: Results, An activity map of the cerebellar cortex, paragraph 2; Figure 2e\n  quote: Neurons with significant selectivity were sparse during the sample epoch (42/1,366),\n    increased in number during the delay epoch (134/1,366) and became widespread across the\n    cerebellar cortex during the motor response (402/1,366\n  depends_on:\n  - methods-recording-yield\n  expected:\n  - quantity: sample-selective neurons\n    value: 42\n    tolerance: 4.2\n  - quantity: delay-selective neurons\n    value: 134\n    tolerance: 13.4\n  - quantity: response-selective neurons\n    value: 402\n    tolerance: 40.2\n  criterion: The selectivity test of the opening comment, correct trials, per epoch, over the\n    1,366 units, under readings W, T and E. Reproduced when, under one combination of readings,\n    all three counts are within tolerance; partially reproduced when the order sample < delay <\n    response holds but a count is outside tolerance.\n- id: ed4c-preference-counts\n  statement: Among neurons selective in any epoch, 248 prefer 'lick right' and 289 prefer 'lick\n    left', and neurons of the two preferences are spatially intermingled.\n  source: Results, An activity map of the cerebellar cortex, paragraph 2; Extended Data Figure\n    4b,c\n  quote: Neurons preferring ‘lick right’ or ‘lick left’ were spatially intermingled\n  depends_on:\n  - fig2e-selective-counts\n  expected:\n  - quantity: lick right preferring neurons\n    value: 248\n    tolerance: 24.8\n  - quantity: lick left preferring neurons\n    value: 289\n    tolerance: 28.9\n  criterion: Counts from Extended Data Fig. 4c legend. A neuron selective in several epochs with\n    different preferences must be counted once; the paper does not say by which epoch. Readings\n    (a) the preference in the first epoch in which it is selective, (b) the epoch of its largest\n    selectivity. Intermingling, for which no test is given, is judged as both preferences present\n    among the selective neurons of every region group (conjunction, input-dominant,\n    output-dominant) in each epoch with at least 10 selective neurons. Reproduced when both\n    counts are within tolerance under one reading and the intermingling holds.\n- id: fig2e-selectivity-dynamics\n  statement: Sample-epoch selectivity emerges during the stimulus and fades in the delay;\n    delay selectivity ramps up through the delay to a maximum just before the response, and\n    delay-selective neurons cluster in hotspots in Crus 1/2, simplex and lobule VII.\n  source: Results, An activity map of the cerebellar cortex, paragraph 3; Figure 2e\n  quote: Sample epoch selectivity emerged during the sensory stimulus but dissipated during the\n    delay epoch ... Selectivity ramped up throughout the delay, reaching a maximum just before the\n    motor response\n  depends_on:\n  - fig2e-selective-counts\n  criterion: Population selectivity (mean over neurons, 200 ms window) of sample-selective and of\n    delay-selective neurons, each with preference set in its own epoch (opening comment). The\n    paper gives no test. Reproduced when (1) for sample-selective neurons, the mean selectivity\n    in the last 500 ms of the delay is below half its peak in the sample epoch; (2) for\n    delay-selective neurons, the mean in the last 500 ms of the delay exceeds the mean in the\n    first 500 ms, and the peak within the delay falls in its last 300 ms; (3) the fraction of\n    delay-selective units is higher in medial SIM, medial Crus 1, medial Crus 2 and lobule VII\n    together than in the other sampled lobules together. The 500 ms windows follow the Methods'\n    ramping window (\"last 500 ms of the delay epoch\"); the half-peak and 300 ms bounds are\n    readings chosen here for \"dissipated\" and \"just before\". Partially reproduced when two of\n    the three hold.\n- id: fig2e-response-collapse\n  statement: Preparatory activity collapses at the response epoch; many delay-selective neurons\n    invert their trial-type preference, others become selective only in the response, and\n    response selectivity is widespread across the cerebellar cortex.\n  source: Results, An activity map of the cerebellar cortex, paragraph 3; Figure 2d,e; Extended\n    Data Figure 4b-d\n  quote: 'Preparatory activity collapsed during the response epoch (Fig. 2e ): many neurons\n    inverted their trial-type preference'\n  depends_on:\n  - fig2e-selective-counts\n  criterion: For delay-selective neurons, the selectivity with delay-epoch preference, averaged\n    over the response epoch (reading W), against its mean over the last 500 ms of the delay;\n    among delay-selective neurons also selective in the response epoch, the number whose\n    response-epoch preference is opposite. Reproduced when the response-epoch value is below the\n    late-delay value, at least a quarter of the delay-and-response-selective neurons invert\n    (a reading of \"many\" chosen here; the paper gives no number), and response-selective neurons\n    are found in at least two thirds of the sampled lobules. The counts and fractions are\n    reported in full.\n- id: ed4fg-ramping\n  statement: Most delay-selective neurons show ramping activity, and most ramping neurons ramp\n    up.\n  source: Results, An activity map of the cerebellar cortex, paragraph 4; Extended Data Figure\n    4e-g; Methods, Ramping activity\n  quote: Most neurons showing selectivity during the delay epoch also exhibited ramping activity\n    ... The majority of neurons exhibited ramp-up activity\n  depends_on:\n  - fig2e-selective-counts\n  criterion: Delay activity is the spike rate in the delay epoch minus the rate in the 500 ms\n    baseline, per trial type. A neuron ramps when delay activity in one trial type differs from 0\n    (Mann-Whitney U test, P < 0.05), and it ramps up or down by whether its rate in the last 500\n    ms of the delay is above or below baseline for the trial type with the larger change\n    (Methods). Open is the Mann-Whitney comparison; readings (a) delay-epoch rates against\n    baseline rates across trials, (b) a signed-rank test of per-trial differences against 0\n    (named here as the paired analogue). The population is (a) the delay-selective neurons, or\n    (b) all neurons with a trial-type preference in any epoch (Extended Data Fig. 4g). Reproduced\n    when, under one reading, more than half of the population ramps and more than half of the\n    ramping neurons ramp up.\n- id: ed5-movement-not-explaining\n  statement: Ongoing orofacial movements, predicted from video, do not explain delay-epoch\n    selectivity or ramping; selectivity persists in the residual activity of the 128\n    delay-selective neurons with video.\n  source: Results, An activity map of the cerebellar cortex, paragraph 4; Extended Data Figure 5;\n    Methods, Video data analysis\n  quote: Video analysis shows that ongoing movements could not explain the trial-type selectivity\n    nor the ramping activity during the delay epoch\n  depends_on:\n  - fig2e-selective-counts\n  expected:\n  - quantity: delay-selective neurons with video\n    value: 128\n    tolerance: 12.8\n  - quantity: of these, in conjunction regions\n    value: 70\n    tolerance: 7\n  - quantity: of these, in input-dominant regions\n    value: 19\n    tolerance: 1.9\n  - quantity: of these, in output-dominant regions\n    value: 39\n    tolerance: 3.9\n  criterion: Methods, Convolutional autoencoder and Generalized linear model. Per session, a\n    convolutional autoencoder (two residual blocks of three convolutional layers, then linear\n    layers of 128 and 32 outputs; frames at 120 x 112 pixels; 20,000 iterations, L2\n    regularization) gives a 32-dimensional embedding per frame; per unit, a Poisson GLM with L1\n    penalty on the embedding predicts the spike rate in frame-sized bins, fitted at lags of up to\n    five frames each way on 80% of trials, the lag with the best held-out R2 kept. The residual\n    (actual minus predicted rate) gives delay selectivity as in the opening comment. Open, and\n    taken here as standard choices with the outcome checked against them, are the kernel sizes\n    and widths of the convolutional layers, the camera view used (readings side, bottom, both\n    stacked), the penalty weights, and the link (\"logistic link function with Poisson spiking\n    statistics\"; readings exponential link with Poisson likelihood, logistic link). Reproduced\n    when the mean residual delay selectivity over the 128 neurons is above 0 (two-tailed t-test\n    against 0, P < 0.05, the test of the Results for Figure 7b) and at least half the size of the\n    selectivity of the actual rates, and residual ramping is found in the majority of the\n    neurons that ramp on actual rates (claim ed4fg-ramping). The \"at least half\" bound is a reading\n    chosen here.\n- id: ed6a-fraction-conjunction\n  statement: A higher fraction of neurons in conjunction regions is selective during the delay\n    than in input-dominant and output-dominant regions.\n  source: Results, Preparatory activity is enriched in regions with conjunction of ALM input-output\n    connectivity, paragraph 3; Extended Data Figure 6a\n  quote: A higher fraction of neurons in the conjunction regions exhibited trial-type selectivity\n    during the delay epoch compared to the input-dominant and output-dominant regions\n  statistics:\n  - test: chi-squared test, conjunction against input-dominant and output-dominant regions\n    statistic: Χ2(1) = 7.392\n    p: 0.007\n  depends_on:\n  - fig2e-selective-counts\n  criterion: Delay-selective and non-selective units in conjunction regions against the\n    input-dominant and output-dominant regions pooled (a 2 x 2 table, df 1), regions as in the\n    opening comment, units in excluded lobules left out. Open is the Yates continuity correction;\n    readings with and without it. Reproduced when, under one reading of W, T, E and Yates, P <\n    0.05 and the conjunction fraction is higher; the statistic is compared with 7.392.\n- id: fig3c-selectivity-conjunction\n  statement: Among delay-selective neurons, selectivity is stronger in conjunction regions (73\n    neurons) than in input-dominant (20) and output-dominant (41) regions.\n  source: Results, Preparatory activity is enriched in regions with conjunction of ALM input-output\n    connectivity, paragraph 3; Figure 3c; Extended Data Figure 6a\n  quote: Among the selective neurons, the conjunction regions also exhibited stronger selectivity\n    compared to the input-dominant and output-dominant regions\n  statistics:\n  - about: three regions\n    test: Kruskal-Wallis one-way ANOVA\n    statistic: H(2) = 12.02\n    p: 0.0025\n  - about: conjunction against input-dominant\n    test: post hoc Mann-Whitney U test\n    p: 0.0013\n  - about: conjunction against output-dominant\n    test: post hoc Mann-Whitney U test\n    p: 0.027\n  depends_on:\n  - fig2e-selective-counts\n  expected:\n  - quantity: delay-selective neurons in conjunction regions\n    value: 73\n    tolerance: 7.3\n  - quantity: delay-selective neurons in input-dominant regions\n    value: 20\n    tolerance: 2\n  - quantity: delay-selective neurons in output-dominant regions\n    value: 41\n    tolerance: 4.1\n  criterion: Per delay-selective neuron, its delay selectivity (opening comment). Kruskal-Wallis\n    across the three regions, then two-sided Mann-Whitney U tests, uncorrected as the paper\n    names no correction. The group sizes are printed two ways, 73, 20 and 41 (Figure 3c legend,\n    and the sum of the lobule counts of Figure 3e-g and Extended Data Fig. 6b-e) and 71, 22 and\n    40 (Extended Data Fig. 6a legend); both are readings of the expected counts. Reproduced when,\n    under one reading of W, T and E, the Kruskal-Wallis P < 0.05, the conjunction median is the\n    highest, and both post hoc tests have P < 0.05; partially reproduced when the Kruskal-Wallis\n    test holds and one post hoc test does.\n- id: fig3e-medial-vs-lateral\n  statement: In Crus 1, Crus 2 and simplex, the medial (conjunction) portion shows stronger delay\n    selectivity than the lateral (input-dominant) portion; delay-selective neuron counts are\n    medial/lateral Crus 1 12/9, SIM 17/2, Crus 2 29/3, with lobule IV/V 15, PRM 6, VI 11, VII 15,\n    VIII 12 and IX 3.\n  source: Results, Preparatory activity is enriched in regions with conjunction of ALM input-output\n    connectivity, paragraph 3; Figure 3e-g; Extended Data Figure 6b-e\n  quote: For Crus 1/2 and simplex that showed distinct patterns of ALM connectivity within lobule,\n    the medial portions with conjunctive input–output connectivity exhibited stronger delay epoch\n    selectivity than the lateral portions\n  depends_on:\n  - fig2e-selective-counts\n  expected:\n  - quantity: delay-selective neurons, medial Crus 1\n    value: 12\n    tolerance: 1.2\n  - quantity: delay-selective neurons, lateral Crus 1\n    value: 9\n    tolerance: 0.9\n  - quantity: delay-selective neurons, medial SIM\n    value: 17\n    tolerance: 1.7\n  - quantity: delay-selective neurons, lateral SIM\n    value: 2\n    tolerance: 0.2\n  - quantity: delay-selective neurons, medial Crus 2\n    value: 29\n    tolerance: 2.9\n  - quantity: delay-selective neurons, lateral Crus 2\n    value: 3\n    tolerance: 0.3\n  - quantity: delay-selective neurons, lobule IV/V\n    value: 15\n    tolerance: 1.5\n  - quantity: delay-selective neurons, PRM\n    value: 6\n    tolerance: 0.6\n  - quantity: delay-selective neurons, lobule VI\n    value: 11\n    tolerance: 1.1\n  - quantity: delay-selective neurons, lobule VII\n    value: 15\n    tolerance: 1.5\n  - quantity: delay-selective neurons, lobule VIII\n    value: 12\n    tolerance: 1.2\n  - quantity: delay-selective neurons, lobule IX\n    value: 3\n    tolerance: 0.3\n  criterion: Sub-lobules by the Methods' thresholds (opening comment, M). No test is reported; the\n    lateral groups are small. Reproduced when the mean delay selectivity of selective neurons is\n    higher in the medial than the lateral portion in all three lobules, partially in two. Counts\n    of 2 and 3 have a tolerance below one neuron, so they hold only when exact; a count off by one\n    is reported as such.\n- id: ed6g-voxel-product\n  statement: Over 100 um voxels, the fraction of delay-selective neurons and their selectivity\n    amplitude are better predicted by the product of input and output connectivity than by\n    either alone.\n  source: Results, Preparatory activity is enriched in regions with conjunction of ALM input-output\n    connectivity, paragraph 4; Extended Data Figure 6f,g; Methods, Definition of input-dominant,\n    output-dominant and conjunction regions, paragraph 3\n  quote: Both measures of preparatory activity were better predicted by the product of input and\n    output connectivity than either connectivity alone\n  depends_on:\n  - fig2e-selective-counts\n  - fig3b-input-output-misaligned\n  criterion: The cerebellar cortex in CCF tiled into 100 x 100 x 100 um voxels; per voxel, input\n    as its mossy fiber terminals over all terminals, output as its labeled Purkinje cells over\n    all labeled cells, all mice pooled; preparatory activity as the fraction of its units that\n    are delay-selective and their mean selectivity; voxels with 5 or more units; Pearson\n    correlation, two-sided (Methods; Extended Data Fig. 6g legend). Open details. The voxel grid\n    origin is the CCF origin (a standard choice). The mossy fiber terminals, labeled in both\n    hemispheres while units and labeled Purkinje cells are in the left, are read (a) left\n    hemisphere only, (b) both hemispheres mirrored onto the left. Reproduced when, for both\n    measures, the product's correlation is significant (P < 0.05) and higher than that of input\n    alone and of output alone; partially reproduced for one measure. The r values are shown only\n    in the figure.\n- id: ed7d-dentate-no-localization\n  statement: When output regions are defined by the dentate pathway, delay selectivity is not\n    localized to the conjunction regions.\n  source: Results, Preparatory activity is enriched in regions with conjunction of ALM input-output\n    connectivity, paragraph 5; Extended Data Figure 7b-e; Methods, Definition of lobules and\n    sub-lobules and Definition of input-dominant, output-dominant and conjunction regions,\n    paragraph 2\n  quote: Yet, when the output regions were defined by the dentate pathway, the delay epoch\n    selectivity was no longer localized to the conjunction regions\n  statistics:\n  - about: as printed in the Results\n    test: Kruskal-Wallis one-way ANOVA\n    statistic: H(2) = 1.61\n    p: 0.447\n  - about: as printed in the Extended Data Figure 7d legend\n    test: Kruskal-Wallis one-way ANOVA\n    statistic: H(2) = 2.84\n    p: 0.2416\n    n: 63, 30 and 3 delay-selective neurons in conjunction, input and output regions\n  depends_on:\n  - fig2e-selective-counts\n  criterion: A claim of absence, judged on the paper's test, a Kruskal-Wallis test of delay\n    selectivity across the three DN-defined regions at P < 0.05. Regions from the Methods,\n    sub-lobule thresholds SIM, Crus 1, Crus 2 and PRM at 2.2, 2.2, 1.7 and 2.2 mm; conjunction\n    lateral SIM, Crus 1, Crus 2, PRM; input-dominant medial SIM, Crus 1, Crus 2, PRM and lobule\n    VII; output-dominant lobules IX to X, COPY, PFL, FL; lobule IV to V excluded; lobules VI and\n    VIII, in no list, excluded. The group sizes are printed as 63, 30, 3 (Extended Data Fig. 7d)\n    and 55, 38, 3 (Extended Data Fig. 7e). Reproduced when P >= 0.05; not reproduced when P <\n    0.05 with the conjunction regions highest. The H, the P and the medians are reported.\n- id: fig4a-mapping-counts\n  statement: The optogenetic map tested 16 grid spots in 4 mice (153 sessions, 57,502 trials,\n    1,520 ± 161 photostimulation trials per spot) and a posterior vermis spot in a separate\n    experiment (31 sessions, 11,398 trials, 4,782 photostimulation trials).\n  source: Results, Conjunction regions are required for motor planning of directional licking,\n    paragraph 1; Figure 4a legend; Methods, Mice\n  quote: 4 mice, 153 sessions, 57,502 trials, 1,520 ± 161 photostimulation trials per spot, mean ±\n    s.d.\n  expected:\n  - quantity: grid mapping sessions\n    value: 153\n    tolerance: 15.3\n  - quantity: grid mapping trials\n    value: 57502\n    tolerance: 5750.2\n  - quantity: photostimulation trials per grid spot, mean\n    value: 1520\n    tolerance: 161\n  - quantity: posterior spot sessions\n    value: 31\n    tolerance: 3.1\n  - quantity: posterior spot trials\n    value: 11398\n    tolerance: 1139.8\n  - quantity: posterior spot photostimulation trials\n    value: 4782\n    tolerance: 478.2\n  criterion: Counts from the dataset's behavioural sessions with photostimulation. The number of\n    mice for the posterior spot is printed as 6 (Results; Methods, Mice) and 7 (Figure 4a and c,\n    Extended Data Figure 8 legends); both are readings, and the count found is reported. Whether\n    the trial counts include early lick and ignore trials is open; readings with and without.\n    The tolerance for photostimulation trials per spot is the reported s.d.\n- id: fig4c-sample-little-effect\n  statement: Photostimulating most cerebellar regions during the sample epoch does not change\n    task performance significantly.\n  source: Results, Conjunction regions are required for motor planning of directional licking,\n    paragraph 2; Figure 4b,c; Extended Data Figure 8b\n  quote: During the sample epoch, photostimulation of most cerebellar regions did not induce\n    significant changes in task performance\n  depends_on:\n  - fig4a-mapping-counts\n  criterion: A claim of absence, judged on the paper's test (Methods, Performance calculation and\n    significance testing). Per spot and trial type, performance change (photostimulation minus\n    control, powers pooled); a hierarchical bootstrap resampling mice, sessions per mouse and\n    trials per session with replacement, 1,000,000 times; P is the fraction of resamples whose\n    change has the opposite sign; one-tailed alpha 0.025 with Benjamini-Hochberg over the 16 grid\n    spots; the posterior spot at alpha 0.025 alone, as it was a separate experiment. Reproduced\n    when, of the 34 spot and trial-type tests, the sample epoch gives significant changes at no\n    more than 8 of the 17 spots (most spots unaffected). The paper found one (spot 9, lick left,\n    P = 0.00125); the spots found are reported.\n- id: fig4c-delay-spots\n  statement: Delay-epoch photostimulation of parts of Crus 1/2, simplex and the posterior vermis\n    significantly reduces performance; most spots bias licking to the left (worse 'lick right'\n    performance), while the posterior vermis lowers performance in both trial types.\n  source: Results, Conjunction regions are required for motor planning of directional licking,\n    paragraph 2; Figure 4b,c; Extended Data Figure 8b\n  quote: A significant performance decrease was induced in parts of Crus 1/2, simplex lobule and\n    posterior vermis (Fig. 4c ), which coincided with the regions enriched in preparatory activity\n  statistics:\n  - about: lick right, delay epoch, spot 15\n    test: bootstrap, one-sided, Benjamini-Hochberg adjusted\n    p: 0.00059\n  - about: lick right, delay epoch, spot 10\n    test: bootstrap, one-sided, Benjamini-Hochberg adjusted\n    p: 0.00027\n  - about: lick right, delay epoch, spot 12\n    test: bootstrap, one-sided, Benjamini-Hochberg adjusted\n    p: 0.00025\n  - about: lick right, delay epoch, spot 9\n    test: bootstrap, one-sided, Benjamini-Hochberg adjusted\n    p: 0.00265\n  - about: lick right, delay epoch, spot 17 (posterior vermis)\n    test: bootstrap, one-sided\n    p: 0.00621\n  - about: lick left, delay epoch, spot 17 (posterior vermis)\n    test: bootstrap, one-sided\n    p: 2.0e-5\n  depends_on:\n  - fig4a-mapping-counts\n  criterion: The bootstrap of fig4c-sample-little-effect, for delay-epoch photostimulation. Spot\n    numbers as in Extended Data Fig. 8a,b, which the dataset must allow to be matched to grid\n    positions (posterior 0 to 3 mm, lateral 0 to 3 mm from lambda, 1 mm spacing); the numbering\n    is shown only in the figure. Reproduced when the 'lick right' performance decrease is\n    significant at at least four of spots 9, 10, 12, 15 and 17, at no more than two other\n    spots, and spot 17 also decreases 'lick left' performance significantly; partially\n    reproduced when two or three of the five spots hold.\n- id: fig4c-response-left-bias\n  statement: Response-epoch photostimulation of most cerebellar regions biases licking to the\n    left, lowering 'lick right' and raising 'lick left' performance.\n  source: Results, Conjunction regions are required for motor planning of directional licking,\n    paragraph 3; Figure 4c; Extended Data Figure 8b\n  quote: During the response epoch, photoactivation of most cerebellar regions biased lick\n    direction to the left, resulting in decreased performance in the ‘lick right’ trials and\n    increased performance in the ‘lick left’ trials\n  depends_on:\n  - fig4a-mapping-counts\n  criterion: The bootstrap of fig4c-sample-little-effect, response-epoch photostimulation. The\n    paper found a significant 'lick right' decrease at 12 spots (2, 3, 5, 7, 8, 9, 10, 11, 12,\n    14, 15, 17) and a 'lick left' change at 6 (3, 5, 7, 8, 12, 15), the direction of which is\n    stated in the Results as an increase. Reproduced when the 'lick right' decrease is significant\n    at more than half of the 17 spots and the significant 'lick left' changes are increases;\n    partially reproduced when the 'lick right' decrease is significant at 6 to 8 spots.\n- id: ed8cd-reaction-ignore\n  statement: Response-epoch photostimulation lengthens reaction time and blocks licking on some\n    trials, raising the ignore rate.\n  source: Results, Conjunction regions are required for motor planning of directional licking,\n    paragraph 3; Extended Data Figure 8c,d\n  quote: Photoactivation also increased the reaction time of the first lick (Extended Data Fig. 8d\n    ). In some trials, photoactivation blocked licking response altogether, resulting in increased\n    ignore rate\n  statistics:\n  - about: ignore rate, spot 10\n    test: bootstrap\n    p: 0.002\n  - about: ignore rate, spot 15\n    test: bootstrap\n    p: 0.004\n  - about: ignore rate, spot 7\n    test: bootstrap\n    p: 0.001\n  - about: ignore rate, spot 8\n    test: bootstrap\n    p: 0.0012\n  - about: ignore rate, spot 14\n    test: bootstrap\n    p: 0.0011\n  depends_on:\n  - fig4a-mapping-counts\n  criterion: Reaction time from go cue onset to first lickport contact, over trials without early\n    licks or ignores; ignore rate over all trials; trial types pooled (Methods, Performance\n    calculation). The legend does not say which epoch's photostimulation the panels show; the\n    Results place them with the response epoch, the reading used, with all epochs shown as a\n    variant. Significance by the bootstrap of fig4c-sample-little-effect. Reproduced when the\n    reaction time change is positive at more than half of the spots and the ignore rate rises\n    significantly at at least three of spots 7, 8, 10, 14 and 15.\n- id: fig4d-conjunction-strongest\n  statement: Delay-epoch photostimulation of conjunction regions affects upcoming lick direction\n    more than photostimulation of input-dominant, output-dominant or outside regions.\n  source: Results, Conjunction regions are required for motor planning of directional licking,\n    paragraph 4; Figure 4d\n  quote: Photostimulation of the conjunction regions induced the strongest effect on upcoming lick\n    direction\n  statistics:\n  - about: four spot groups\n    test: Kruskal-Wallis one-way ANOVA\n    statistic: H(3) = 13.22\n    p: 0.0041\n    n: 5 conjunction, 3 input-dominant, 5 output-dominant and 4 outside spots\n  - about: conjunction against input-dominant\n    test: post hoc pair-wise Mann-Whitney U test\n    p: 0.034\n  - about: conjunction against output-dominant\n    test: post hoc pair-wise Mann-Whitney U test\n    p: 0.016\n  - about: conjunction against outside regions\n    test: post hoc pair-wise Mann-Whitney U test\n    p: 0.016\n  depends_on:\n  - fig4a-mapping-counts\n  criterion: Per spot, the change in 'lick right' performance under delay-epoch photostimulation,\n    all powers pooled; spots grouped as in Figure 4d (5 conjunction including the posterior\n    spot, 3 input-dominant, 5 output-dominant, 4 outside the cerebellum), a grouping the paper\n    shows only in the figure from the CCF alignment of the grid. Open details. A spot's change\n    is (a) from all its trials pooled, or (b) the mean of per-mouse changes. The Mann-Whitney\n    tests are (a) exact or (b) asymptotic, two-sided, uncorrected. Reproduced when, under one\n    reading, the Kruskal-Wallis P < 0.05 with the conjunction group's mean change the most\n    negative and all three post hoc tests have P < 0.05; partially reproduced when the\n    Kruskal-Wallis test holds and one or two post hoc tests do.\n- id: ed8e-side-by-side\n  statement: Tested in the same sessions (5 mice, 42 sessions), delay-epoch photostimulation of\n    either conjunction region (medial Crus 1/2, lobule VII) reduces performance more than of the\n    input-dominant (lateral simplex) or output-dominant (lobules IV/V) region.\n  source: Results, Conjunction regions are required for motor planning of directional licking,\n    paragraph 4; Extended Data Figure 8e; Methods, Cerebellar photostimulation, paragraph 3\n  quote: Delay epoch perturbation of either conjunction region induced stronger reduction in task\n    performance than the input-dominant or output-dominant region\n  statistics:\n  - about: lick right trials, as printed in the legend without naming spots\n    test: bootstrap\n    p: 0.017\n  - about: lick right trials, as printed in the legend without naming spots\n    test: bootstrap\n    p: 0.006\n  - about: lick left trials, as printed in the legend without naming the spot\n    test: bootstrap\n    p: 0.012\n  expected:\n  - quantity: mice\n    value: 5\n    tolerance: 0.5\n  - quantity: sessions\n    value: 42\n    tolerance: 4.2\n  criterion: Four spots at 1.5 mW in the first 500 ms of the sample or delay epoch, on 50% of\n    trials (Methods). Per spot, delay-epoch performance change by trial type, with the bootstrap\n    of fig4c-sample-little-effect (no Benjamini-Hochberg over 16 spots, as only four are tested;\n    the legend does not say whether a correction over the four was made, so the result is shown\n    both with and without one). Reproduced when the 'lick right' decrease for each conjunction\n    spot exceeds that for each of the two other spots and both conjunction spots are significant\n    in 'lick right' trials; partially reproduced when one conjunction spot meets this.\n- id: ed8f-dentate-misaligned\n  statement: The regions whose delay-epoch photostimulation affects performance do not match ALM\n    input-output connectivity through the dentate nucleus.\n  source: Results, Conjunction regions are required for motor planning of directional licking,\n    paragraph 4; Extended Data Figure 8f\n  quote: Finally, the cerebellar regions affecting task performance were misaligned with its ALM\n    input–output connectivity via the dentate nucleus\n  statistics:\n  - about: four spot groups, DN-defined\n    test: Kruskal-Wallis one-way ANOVA\n    statistic: H(3) = 10.81\n    p: 0.0128\n    n: 3 conjunction, 4 input-dominant, 5 no-connectivity and 4 outside spots\n  - about: input-dominant against no-connectivity\n    test: post hoc Mann-Whitney U test\n    p: 0.032\n  - about: input-dominant against outside\n    test: post hoc Mann-Whitney U test\n    p: 0.029\n  depends_on:\n  - fig4d-conjunction-strongest\n  criterion: As fig4d-conjunction-strongest, with spots grouped by DN-defined connectivity as in\n    Extended Data Fig. 8f (shown only in the figure). Reproduced when the Kruskal-Wallis P < 0.05,\n    the group with the most negative mean change is the DN input-dominant group (not the DN\n    conjunction group), and the two post hoc tests have P < 0.05.\n- id: fig5c-cerebellar-selectivity-abolished\n  statement: A transient perturbation of Purkinje cells in conjunction regions early in the delay\n    persistently abolishes delay selectivity of the recorded cerebellar neurons (88 neurons).\n  source: Results, Conjunction regions maintain preparatory activity, paragraph 1; Figure 5b,c;\n    Methods, Selectivity, paragraph 2\n  quote: Across the population, delay epoch selectivity was persistently abolished by transiently\n    perturbing the conjunction regions\n  expected:\n  - quantity: delay-selective neurons tested in all conditions\n    value: 88\n    tolerance: 8.8\n  criterion: Recordings in conjunction regions with photostimulation (0.8 to 1.2 mW) in the first\n    500 ms of the sample or delay epoch on 10 to 20% of trials. Neurons with significant delay\n    selectivity and more than 3 trials in every condition (Figure 5c legend); selectivity from\n    correct and error trials grouped by instructed type (Methods, Selectivity, paragraph 2). Open\n    details. Whether delay selectivity for inclusion is tested on control trials only (reading\n    a) or on all trials (b); how preference is set here, (a) by the 15 + 15 split of control\n    trials, (b) on all control trials with selectivity also on all of them. The paper gives no\n    test; selectivity is judged after the photostimulus ends (1.8 s to 2.6 s), against 0 by the\n    two-tailed t-test across neurons that the Results use for Figure 7b, and against control by\n    a paired two-tailed t-test (named here). Reproduced when, under one reading, late-delay\n    selectivity in delay-photostimulation trials is not above 0 at P < 0.05 or is below a quarter\n    of the control value, and is significantly lower than control.\n- id: fig6b-alm-activity-changes\n  statement: Perturbing any of the four cerebellar regions, including the input-dominant lateral\n    simplex, changes ALM activity.\n  source: Results, Conjunction regions maintain preparatory activity, paragraph 2; Figure 6b\n  quote: Perturbing all cerebellar regions produced activity changes in the ALM\n  criterion: ALM units, both hemispheres pooled, photostimulation of the right cerebellum (1.0 to\n    1.5 mW) in the first 500 ms of the delay on 20% of trials. Per unit and condition, spike counts\n    in the photostimulation window against the same window in control trials; the paper names no\n    test, readings (a) two-tailed t-test, P < 0.01 (its selectivity test), (b) Mann-Whitney U\n    test, P < 0.05 (its ramping test). Reproduced when, for each of the four conditions, the\n    fraction of units with a significant change exceeds the false-positive rate of the test\n    (binomial test, P < 0.05).\n- id: fig6c-alm-selectivity-conjunction\n  statement: A transient perturbation of the conjunction regions (medial Crus 1/2, lobule VII)\n    early in the delay persistently reduces ALM selectivity, while ALM selectivity recovers rapidly\n    after perturbing the input-dominant (lateral simplex) or output-dominant (lobule IV/V)\n    region.\n  source: Results, Conjunction regions maintain preparatory activity, paragraph 2; Figure 6c\n  quote: A transient perturbation in the conjunction regions during the early delay epoch\n    persistently reduced trial-type selectivity in ALM (Fig. 6c ). In contrast, selectivity rapidly\n    recovered after perturbations in the input-dominant or output-dominant regions\n  expected:\n  - quantity: ALM neurons, lobule IV/V condition\n    value: 213\n    tolerance: 21.3\n  - quantity: ALM neurons, lateral simplex condition\n    value: 250\n    tolerance: 25\n  - quantity: ALM neurons, medial Crus 1/2 condition\n    value: 314\n    tolerance: 31.4\n  - quantity: ALM neurons, lobule VII condition\n    value: 203\n    tolerance: 20.3\n  criterion: Per condition, ALM neurons with significant delay selectivity and more than 3 trials\n    in control and that photostimulation condition (Figure 6c legend), both hemispheres pooled;\n    selectivity from correct and error trials by instructed type (Methods, Selectivity, paragraph\n    2), with the inclusion and preference readings of fig5c-cerebellar-selectivity-abolished. The\n    paper gives no test. The late-delay window is (a) 1.8 to 2.6 s, after the photostimulus, or\n    (b) the last 500 ms of the delay (the Methods' ramping window). Per condition, late-delay\n    selectivity in photostimulation trials divided by control, and a paired two-tailed t-test\n    against control (named here). Reproduced when, under one reading, both conjunction\n    conditions are significantly reduced, both other conditions are not, and both conjunction\n    ratios are below both other ratios; partially reproduced when the ratio ordering holds but a\n    test does not.\n- id: methods-purkinje-count\n  statement: 244 of the 1,366 cerebellar units are identified Purkinje cells (SS and CS from one\n    cell), 103 in conjunction, 74 in input-dominant and 67 in output-dominant regions.\n  source: Results, Preparatory activity is maintained by Purkinje cell simple spikes but not\n    complex spikes, paragraph 2; Methods, Purkinje cell spike sorting; Figure 7d legend\n  quote: In total, we obtained 244 clearly distinguishable Purkinje cell units of 1,366 recorded\n    units\n  depends_on:\n  - methods-recording-yield\n  expected:\n  - quantity: identified Purkinje cells\n    value: 244\n    tolerance: 24.4\n  - quantity: Purkinje cells in conjunction regions\n    value: 103\n    tolerance: 10.3\n  - quantity: Purkinje cells in input-dominant regions\n    value: 74\n    tolerance: 7.4\n  - quantity: Purkinje cells in output-dominant regions\n    value: 67\n    tolerance: 6.7\n  criterion: Count the units that carry both SS and CS (as the dataset marks Purkinje cells), and\n    assign them to regions as in the opening comment.\n- id: fig7b-ss-selectivity\n  statement: In conjunction-region Purkinje cells with significant SS delay selectivity (19), SS\n    are selective during the delay in correct trials and their selectivity reverses in error\n    trials, tracking the actual lick direction.\n  source: Results, Preparatory activity is maintained by Purkinje cell simple spikes but not\n    complex spikes, paragraph 2; Figure 7b\n  quote: In correct trials, SS exhibited robust selectivity during the delay epoch ... In error\n    trials where mice licked to the direction opposite to that instructed by the sensory stimulus,\n    SS selectivity was reversed\n  statistics:\n  - about: SS delay selectivity, correct trials\n    test: two-tailed t-test against 0\n    p: 0.001\n    p_relation: \"<\"\n    n: 19 Purkinje cells\n  - about: SS delay selectivity, error trials\n    test: two-tailed t-test against 0\n    p: 0.023\n    n: 19 Purkinje cells\n  depends_on:\n  - methods-purkinje-count\n  expected:\n  - quantity: conjunction-region Purkinje cells with significant SS delay selectivity\n    value: 19\n    tolerance: 1.9\n  criterion: Purkinje cells in conjunction regions with significant SS delay selectivity (opening\n    comment). Preference from SS delay activity in 15 + 15 correct trials; selectivity on the\n    remaining correct trials and on error trials, by instructed type. The minimum number of error\n    trials is not given; readings (a) at least one error trial of each type, (b) more than 3, as\n    in the Figure 5 and 6 legends. Reproduced when, under one reading, correct-trial selectivity\n    is positive with P < 0.05 and error-trial selectivity is negative with P < 0.05; partially\n    reproduced when only the correct-trial test holds.\n- id: fig7b-cs-no-selectivity\n  statement: CS activity of the same Purkinje cells does not distinguish trial type in correct or\n    error trials.\n  source: Results, Preparatory activity is maintained by Purkinje cell simple spikes but not\n    complex spikes, paragraph 2; Figure 7b\n  quote: In contrast, CS activity did not distinguish trial type in either correct or error trials\n  statistics:\n  - about: CS delay selectivity, correct trials\n    test: two-tailed t-test against 0\n    p: 0.162\n  - about: CS delay selectivity, error trials\n    test: two-tailed t-test against 0\n    p: 0.439\n  depends_on:\n  - fig7b-ss-selectivity\n  criterion: A claim of absence, judged on the paper's test. CS delay selectivity of the cells of\n    fig7b-ss-selectivity, with the preference set by SS, in correct and in error trials; a\n    two-tailed t-test against 0 across cells at P < 0.05. Reproduced when neither test is\n    significant; not reproduced when either is. Means and P values are reported.\n- id: ed9b-few-cs-selective\n  statement: Few Purkinje cells show significant trial-type selectivity in CS activity, fewer\n    than in SS activity.\n  source: Results, Preparatory activity is maintained by Purkinje cell simple spikes but not\n    complex spikes, paragraph 2; Extended Data Figure 9b\n  quote: few Purkinje cells exhibited significant trial-type selectivity in CS activity\n  depends_on:\n  - methods-purkinje-count\n  criterion: Over all 244 Purkinje cells, per epoch, the fraction with significant selectivity\n    (two-tailed t-test on spike counts, P < 0.01) in CS and in SS. The fractions are shown only in\n    the figure. Reproduced when the CS fraction is lower than the SS fraction in each epoch, and\n    the delay-epoch CS fraction is below 5%, a reading of \"few\" chosen here as five times the\n    nominal false-positive rate of the test; the fractions are reported.\n- id: fig7c-six-cs-types\n  statement: Clustering CS activity profiles gives six Purkinje cell response types (transients\n    at epoch transitions, at trial start, build-up before the response, modulation during the\n    response).\n  source: Results, Preparatory activity is maintained by Purkinje cell simple spikes but not\n    complex spikes, paragraph 3; Figure 7c; Methods, Clustering of Purkinje cell response types\n  quote: We tested a range of cluster numbers (1–20), and 6 clusters produced the largest\n    Silhouette score (Euclidean distance); therefore, we clustered Purkinje cells into six response\n    types\n  depends_on:\n  - methods-purkinje-count\n  expected:\n  - quantity: number of CS response types\n    value: 6\n    tolerance: 0\n  criterion: CS PSTHs in correct trials, both trial types pooled, z-scored against the pre-sample\n    baseline, in 200 ms bins downsampled to 102 bins; PCA; k-means on the top six PC scores; the\n    number of clusters with the largest Euclidean silhouette score over 2 to 20 (silhouette is\n    undefined for one). Open details. The PSTH span and the downsampling are not given;\n    readings (a) the trial from the baseline to the end of the response epoch, resampled to 102\n    points by linear interpolation, (b) the same span in finer bins so that 102 bins result.\n    k-means initialization is k-means++ with many restarts (a standard choice). The tolerance is 0\n    because the claim is the count; reproduced when 6 gives the largest silhouette under one\n    reading, partially reproduced when 6 is within 0.02 of the largest.\n- id: fig7c-cs-correct-error-same\n  statement: No CS response type differs between correct and error trials.\n  source: Results, Preparatory activity is maintained by Purkinje cell simple spikes but not\n    complex spikes, paragraph 3; Figure 7c; Extended Data Figure 9d,e\n  quote: The activity of all response types did not differentiate between correct and error trials\n  depends_on:\n  - fig7c-six-cs-types\n  criterion: The paper reports no test. Per response type, the mean z-scored CS PSTH in correct\n    and in error trials; per cell, the mean z-scored CS rate in each epoch (sample, delay,\n    response with reading W) for correct minus error trials, tested against 0 across the cells of\n    the type by a two-tailed t-test (the test the Results use for Figure 7b) with Bonferroni\n    correction over types and epochs (named here). Reproduced when no type and epoch differs.\n    Extended Data Fig. 9e notes that clusters 5 and 6 differ in the response epoch in step with\n    licking; such differences are reported and do not count against the claim when they occur\n    only there.\n- id: fig7d-cs-types-not-localized\n  statement: CS response types are not localized to the conjunction regions.\n  source: Results, Preparatory activity is maintained by Purkinje cell simple spikes but not\n    complex spikes, paragraph 3; Figure 7d\n  quote: Distinct CS response types were also not localized to the conjunction regions\n  statistics:\n  - test: chi-squared test\n    statistic: Χ2(10) = 10.893\n    p: 0.366\n    n: 103 conjunction, 74 input-dominant and 67 output-dominant Purkinje cells\n  depends_on:\n  - fig7c-six-cs-types\n  criterion: A claim of absence, judged on the paper's test, a chi-squared test of the six types\n    by three regions (df 10) at P < 0.05. Reproduced when P >= 0.05; not reproduced when P < 0.05.\n    The statistic and the table are reported.\n"
}
```

```
File created successfully at: claims/zhu-2023.yaml (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/zhu-2023.yaml paper/10.1038-s41593-023-01453-x.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n ": .*: " claims/zhu-2023.yaml | grep -v "^[0-9]*:#" | head; grep -n " #" claims/zhu-2023.yaml | grep -v "^[0-9]*:#" | head; grep -n "—\|rather" claims/zhu-2023.yaml
```

```
382:  quote: 'Preparatory activity collapsed during the response epoch (Fig. 2e ): many neurons
```

**Agent calls Bash**

```bash
grep -nE "^ {4,}[^-#].*: " claims/zhu-2023.yaml | grep -vE "^[0-9]+: +(- )?[a-z_]+: " | head
```

```
100:    mice (performance: 78.55% ± 6.83%, mean ± s.d. across mice)'
```

**Agent**

I wrote `claims/zhu-2023.yaml`. The quote checker reports two problems, and neither is a wrong quote. It could not find two Extended Data Fig. 2i p-values, 6.3769 × 10⁻⁶ and 6.6871 × 10⁻⁸, because the text prints them with a space before the minus sign. I confirmed both by reading the legend. Nothing was committed.

**Text read.** The version of record, as the open-access full text from Europe PMC (PMC10620095). It includes the main text, Methods, and the legends of Figures 1 to 8 and Extended Data Figures 1 to 10. The only supplement is a Reporting Summary. The Source Data spreadsheets were not read. There was no PDF, so every value shown only in a figure is named as such. The paper has no code to read: it says code is "available from the corresponding authors upon request."

**Claims.** There are 41, and all 41 have a quote, so none needed an "inferred" note.
- 15 claims record statistics (39 p-values in total).
- 27 claims have expected values with tolerances.
- All 41 have a criterion.
- 5 are claims of absence, judged on the paper's own test: Extended Data Fig. 7d, the sample-epoch photostimulation, the complex-spike selectivity, the complex-spike types by region, and complex spikes in correct versus error trials.
- One claim needs outside data: the MouseLight neuron reconstructions (`data: with_inputs`).

**Details the paper leaves open, with the readings named:**
- **Response epoch length:** 1.3 s, or the 1.5 s answer window.
- **Trials in the selectivity test:** all correct trials, or only those left after the 15 + 15 used to set preference. How those 30 are chosen is also unstated.
- **Early-lick trials:** excluded, as in the performance calculation, or included.
- **Group sizes printed two ways:**
  - Figure 3c gives 73/20/41 delay-selective neurons by region; Extended Data Fig. 6a gives 71/22/40.
  - Extended Data Fig. 7: the Results print H = 1.61, P = 0.447; the legend prints H = 2.84, P = 0.2416, with 63/30/3 or 55/38/3 neurons.
  - The posterior vermis experiment used 6 mice (Results, Methods) or 7 (legends).
- **Chi-squared test:** with or without the Yates correction. Mann–Whitney tests: exact or asymptotic.
- **Photostimulation effect per spot:** trials pooled, or the mean over mice. The spot-to-region grouping appears only in Figure 4d and Extended Data Fig. 8f.
- **Voxel analysis:** mossy fiber terminals from the left hemisphere only, or both hemispheres mirrored onto the left.
- **Extended Data Fig. 2:** the photostimulation window, the laser power used, and the per-neuron test (the paper's t-test at P < 0.01, or its Mann–Whitney at P < 0.05).
- **Ramping test:** the Mann–Whitney form (delay rates against baseline rates, or per-trial differences against 0), and the neuron population it covers.
- **Figures 5c, 6b and 6c have no reported test.** I named a window and a test for each. They are the paper's own t-test against 0 and a paired t-test named here.
- **Video model:** layer sizes, camera view, penalty weights and link function are not given.
- **Complex-spike clustering:** the PSTH time span and how it was reduced to 102 bins are not given.
- **Error-trial minimum** for the Figure 7b analysis: at least 1 per type, or more than 3.
- **Wording thresholds I set myself:** "many", "few", "dissipated" and "just before" have no number in the paper. Each criterion says where I chose the threshold.

**Missing from the paper.**
- **No code**, so nothing could settle the open details above.
- **Figure-only values.** The per-lobule densities, the voxel correlations, the fractions in Extended Data Fig. 9b, and the spot numbering and grouping appear only in figures, and I had no PDF to read them. The criteria that rest on them say so.
- **Which data the dandiset holds.** Its description covers the cerebellar activity map. Whether it also holds the tracing, ALM, video or photostimulation data is for the author to check.

## End of run

21 turns, 6 minutes, $2.38 at API prices, result: success.
