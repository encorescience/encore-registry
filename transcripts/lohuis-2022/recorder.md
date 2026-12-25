# lohuis-2022 · recorder · run 50160947667

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py lohuis-2022; ls transcripts/lohuis-2022/; wc -c attempts/lohuis-2022-01.yaml claims/lohuis-2022.yaml transcripts/lohuis-2022/*
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
| [EBRAINS:Q8R8-24V](https://search.kg.ebrains.eu/instances/ba41de6c-1b30-4f48-89c4-a6eb47b2c549) | [Lohuis et al. 2022](https://doi.org/10.1523/jneurosci.2150-21.2022) | 5 | 4 | 1 | 15 | [`lohuis-2022`](entries/lohuis-2022) |
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
claims-check-report.md
claims-check.md
claims-report.md
claims.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/adams-2017-01.md docs/pilot-notes/aimon-2019-01.md docs/pilot-notes/alasfour-2024-01.md docs/pilot-notes/allen-2026-01.md docs/pilot-notes/alonso-2020-01.md; grep -n -m3 "Reproduced\|| Dataset" README.md; ls summaries | head; cat summaries/adams-2017-01.md summaries/alonso-2020-01.md
```

```
<persisted-output>
Output too large (37.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/97ae6d0e-7235-4b8a-b8ae-34f3684ff079/tool-results/b727jn1j6.txt

Preview (first 2KB):
# adams-2017, Adams et al. 2017

Three claims reproduced on the dataset and seven not reproduced; the four
claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
`with_inputs`) are counted apart, with one reproduced and three not
reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
`table3-analysis-subset`, that a PD participant with an empty Impact field
counts as Mild, and `individual-features-unreliable` and
`under-400-words-sufficient`, on the readings and cleaning used where the
criterion fixes only the evaluation scheme. The first verification round
agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
the record had not reproduced; the author took it. The second round agreed
with all 15, and nothing was proposed after it, so there was no third round.
It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
detection of early Parkinson's Disease using multiple characteristics of
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/97ae6d0e-7235-4b8a-b8ae-34f3684ff079/tool-results/b727jn1j6.txt"
}
```

```
1	# adams-2017, Adams et al. 2017
2	
3	Three claims reproduced on the dataset and seven not reproduced; the four
4	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
5	`with_inputs`) are counted apart, with one reproduced and three not
6	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
7	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
8	`table3-analysis-subset`, that a PD participant with an empty Impact field
9	counts as Mild, and `individual-features-unreliable` and
10	`under-400-words-sufficient`, on the readings and cleaning used where the
11	criterion fixes only the evaluation scheme. The first verification round
12	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
13	the record had not reproduced; the author took it. The second round agreed
14	with all 15, and nothing was proposed after it, so there was no third round.
15	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
16	detection of early Parkinson's Disease using multiple characteristics of
17	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
18	time and latency features from keystrokes that 217 people with and without
19	PD logged at home with the Tappy app, passes them through LDA and an
20	ensemble of eight scikit-learn classifiers, and reports 100% sensitivity,
[... 497 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/lohuis-2022-01.yaml
```

```
<persisted-output>
Output too large (48.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/97ae6d0e-7235-4b8a-b8ae-34f3684ff079/tool-results/bzta5cup8.txt

Preview (first 2KB):
schema_version: 3
id: lohuis-2022-01
datasets:
- archive: ebrains
  id: q8r8-24v
  version: v1.0
  doi: 10.25493/Q8R8-24V
  relation: primary
paper: doi:10.1523/jneurosci.2150-21.2022
date: 2026-12-17
entry: lohuis-2022
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 36 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/lohuis-2022; for f in author-report.md verifier-1-report.md author-revise-1-report.md verifier-2-report.md author-revise-2-report.md; do echo "=== $f"; cat $f; done; cd ../..; python -c "
import json;d=json.load(open('targets/dandisets.json'))
it=d if isinstance(d,list) else d.get('dandisets',d)
import sys
for e in (it if isinstance(it,list) else it.values()):
  if 'Q8R8' in json.dumps(e) or 'lohuis' in json.dumps(e).lower(): print(json.dumps(e,indent=1))
"
```

```
=== author-report.md
I've finished steps 1 to 5 and the handover for lohuis-2022, and the entry check passes. The clean run of the notebook takes 432 s, and the handover package is in `executed/lohuis-2022/handover/`. Nothing is committed and the claims file is unchanged. Of the 25 claims, 11 were tested and 14 are blocked.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| behavior-reaction-times | reproduced (334.6 and 437.8 ms) |
| behavior-lateralized-licks | not reproduced (no reading gets near 10.5% and 14.9%) |
| fig1a-performance-increases-with-change | blocked, data_missing |
| fig1e-more-responsive-in-trained | partially reproduced (naive-mouse visual fraction is 6.5% or 5.6%, against 5 ± 0.5%) |
| fig1e-chi2-tests | reproduced, but only under one reading (reading a, r = 1) |
| fig1f-modulation-amplitude | reproduced |
| fig2-no-laterality | partially reproduced (5 of the 6 significant tests hold; laterality BF 0.37 to 0.55) |
| fig3-encoding-model-fit, fig3d, fig3e, fig3h | blocked, too_large (about 51 min per seed, 4.2 h for the five seeds) |
| fig4-decoding-sessions, table1-decoding-accuracy, fig4i | blocked, too_large (about 21 h) |
| fig5-tca-components | partially reproduced, seed-sensitive |
| fig6-ppc-silencing-effective | blocked, data_missing (40 PPC units in the dataset, against 134 in the paper) |
| fig7a-v1-inactivation-impairs-vision | partially reproduced, rests on an assumption |
| fig7a-ppc, fig7d, fig7f, fig8, fig9d-h, fig10 | blocked, data_missing |
[... 220 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -B3 -A15 "q8r8" targets/dandisets.json | head -60
```

```
(Bash completed with no output)
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/97ae6d0e-7235-4b8a-b8ae-34f3684ff079/tool-results/bzta5cup8.txt"
}
```

```
1	schema_version: 3
2	id: lohuis-2022-01
3	datasets:
4	- archive: ebrains
5	  id: q8r8-24v
6	  version: v1.0
7	  doi: 10.25493/Q8R8-24V
8	  relation: primary
9	paper: doi:10.1523/jneurosci.2150-21.2022
10	date: 2026-12-17
11	entry: lohuis-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 750 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -c "lohuis\|ba41de6c\|ebrains" targets/dandisets.json; head -c 600 targets/dandisets.json; echo; head -60 claims/lohuis-2022.yaml; grep -n "^- id:\|^  id:\|figure:\|location:" claims/lohuis-2022.yaml | head -80
```

```
0
{
 "schema_version": 1,
 "generated": "2026-12-08T09:25:19+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 691,
  "with_a_paper": 374,
  "with_a_published_version": 325,
  "papers": 387,
  "converted_by_catalystneuro": 52
 },
 "targets": [
  {
   "dandiset": "000003",
   "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
   "published_version": "0.261122.2143",
   "asset_count": 101,
   "size_gb": 1887.65,
   "data_standards": [
[... 89 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,64p claims/lohuis-2022.yaml; grep -n -A4 "^  statement:\|^  location:\|^  abstract\|^  central" claims/lohuis-2022.yaml | grep -v "^--$" | head -200
```

```
#   paper and not restated. Readings: (a) maximum likelihood on trial counts; (b) least squares on
#   response rates.
schema_version: 2
paper: doi:10.1523/jneurosci.2150-21.2022
claims:
66:  statement: Trained mice respond quickly, with a median reaction time of 324 ms across all auditory
67-    hits and 407 ms across all visual hits.
68-  source: Materials and Methods, Audiovisual change detection task, paragraph 3
69-  quote: median reaction time was 324 ms across all auditory hits and 407 ms across all visual hits
70-  expected:
85:  statement: Mice lateralized their licks well, with 10.5% errors at the visual lick spout and 14.9%
86-    errors at the auditory lick spout.
87-  source: Results, paragraph 1 (end, page 7)
88-  quote: Mice lateralized their licks well, with occasional licks to the incorrect spout (10.5%
89-    errors at the visual lick spout, 14.9% errors at the auditory lick spout)
107:  statement: Trained mice selectively report orientation and frequency changes, and their hit rate
108-    increases with the amount of change.
109-  source: Results, paragraph 1; Figure 1A
110-  quote: Trained animals selectively reported both orientation and frequency changes and performance
111-    increased as a function of the amount of change
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -m2 -B2 "^| Dataset\|^|.*Paper.*|" README.md | head; grep -n "lohuis" README.md; cat docs/pilot-notes/knierim-2000-02.md | head -5
```

```
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
The conversion was redone (`mcnaughton2000-to-nwb` at commit `7346882`) and
the draft re-uploaded on 2026-10-14, and the attempt pins `draft`. Three
```

**Agent calls Bash**

```bash
sed -n 1,40p tools/readme_row.py | grep -n -i "reproduc\|block\|column\|header"
```

```
28:COLUMNS = ("reproduced", "partially_reproduced", "not_reproduced", "blocked")
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/lohuis-2022-01.md",
 "content": "# lohuis-2022, Oude Lohuis et al. 2022\n\nFive claims reproduced on the dataset, four partially, one not reproduced and\n15 blocked, seven as too large to run and eight for missing data. One outcome,\n`fig7a-v1-inactivation-impairs-vision`, rests on an assumption: the procedure\nof the authors' MATLAB script deposited in the dataset,\n`PsychometricCurves_V1PPC_Inhibition.m`, which the paper does not describe. The\nfirst verification round agreed with 23 of the 25 outcomes and gave\n`fig5-tca-components` and `fig9b-history-predicts-choice` as not reproduced\nwhere the record had partially reproduced; the author kept both as partial and\nrecorded the disagreement. The second round agreed with all 25, accepting\npartial for both, and nothing was proposed after it, so there was no third\nround. It pins v1.0, the only published version. The paper, Oude Lohuis,\nMarchesi, Pennartz and Olcese, \"Functional (ir)Relevance of Posterior Parietal\nCortex during Audiovisual Change Detection\" (J Neurosci 42(26):5229-5245),\nrecords PPC neurons in mice trained to report visual and auditory changes at two\nlick spouts (MST) and in noncontingently exposed mice (NE), and reports that\ntraining raises the fraction of neurons responding to visual changes, that PPC\nencodes stimuli, reward and history in mixed form and that its population\nactivity decodes the change and the decision, while optogenetic PPC\ninactivation leaves detection, reaction times, psychometric performance,\nhistory effects and conflict choices unchanged and V1 inactivation impairs\nvisual detection. The claims were written from the version of record, which has\nno supplement; its PDF could not be rendered, so values shown only in figure\npanels were not read, and the paper links no code, so the deposited MATLAB code\nwas read for method details. Reaction times reproduce (334.6 and 437.8 ms) but\nthe lick errors at each spout do not (23.9% and 18.4% against 10.5% and 14.9%).\nWith 428 MST and 214 NE neurons against the paper's 453 and 218 (the session and\nmouse counts match, and the cause of the shortfall was not found), the visual\nincrease holds under every reading and the NE visual fraction is outside\ntolerance under every reading (6.5% against 5 +/- 0.5%); the Figure 1E\nchi-square tests hold only at prior r = 1, where the auditory increase has p =\n0.028 (0.16 at r = 0.707); and Figure 2 holds for five of its six chi-square\nresults, with laterality BF 0.37 to 0.55. In the tensor decomposition visual\ncomponents appear in only 25% to 33% of sessions under the claim's seed, and\nthe whole criterion is met only under some other seeds. V1 inactivation lowers\nvisual d' under every reading, and with response rates of 0 and 1 set to 1/50\nand 49/50, as the deposited script does, the auditory factors stay from 0.155\nto 0.643 under both session selections, both fits and both priors; the maximal\nchange Cohen's d is below tolerance under every reading (0.882 to 1.041). In the\nchoice model, on 18016 trials (about 31% of the paper's 58652), sensory history\nstays below BF 3 under every seed and reading and none of the five Cohen's d is\nwithin tolerance, while the Figure 9C weight signs all hold. The encoding model\nof Figure 3 is blocked at about 51 minutes per seed and 4.2 hours for five, and\nthe decoding of Figure 4 and Table 1 at about 21 hours; observed decoding\nmedians and the PPC silencing of the four deposited sessions are shown as\ninformation. Round 1 found that the V1 session selection and fit differed from\nthe deposited script, that the choice model's convergence and elastic net were\nunverified, that the 31% share was not stated beside the result, and that the\nblocks of Table 1 and Figure 6 were broader than needed; in reply the script's\nrate step and selection were added, which moved\n`fig7a-v1-inactivation-impairs-vision` from partially reproduced to reproduced,\nthe notebook printed scikit-learn 1.10.0 and 0 convergence warnings in 20160\nfits, and the partial results were added. Round 2 found sentences the outputs\ndid not support, among them finding counts of eleven claims and 31 sessions\nthat should be eight and 23, which were corrected. The author asked a reader no\nquestions. The author's session took about 2 h 20 min (16:45 to 19:02 UTC), and\nthe notebook ran in 432 s at first and 825 s at the end. One exploratory command\nhung for an hour on numerical integration in the d' fit and was killed by its\ntimeout, after which the integration was replaced with a fixed grid, and the\nscikit-learn solver was non-deterministic until its random state was fixed.\n\nThe dataset holds the trained mice's ChangeDetectionConflict sessions and not\nthe BehaviorConflict sessions that the deposited script reads (major): none of\nthe trained mice's psychometric sessions is in it, and of the PPC inactivation\nexperiments it holds 4 sessions with photostimulated trials (mice 2009, 2011,\n2013), against 15 sessions in Figures 7 and 10 and 9 psychometric sessions in\nFigure 8, with 40 PPC units against the 134 of Figure 6, so eight claims cannot\nbe tested. The t_unit field of 147 of 186 session tables says s while t_start\nand t_stop hold microseconds (minor). Mice 2037, 2044 and 2045 (23 sessions, 16\nwith spikes) are in none of the cohorts the documentation lists, and five of\ntheir sessions carry an Experiment value, ChangeDetectionConflict2, that it\ndoes not describe (minor). The files do not state the sampling rate of the mean\nwaveforms, taken as 32 kHz. In the paper, the Figure 9B legend gives the trial\nnumber model Cohen's d 0.67 with BF 41.92 and the sensory history model d 1.34\nwith BF 4.10, which look swapped, and the Results say choice was not influenced\nby sensory history. The Statistics section does not give the prior scale of the\nBayesian t-tests, the Methods do not describe how d' is fitted for Figure 7A,\nand the paper does not say which 19 V1 sessions enter Figure 7A, where the\ndataset has 25 after the exclusions and the deposited script selects 28. One\nquestion is put to the paper's authors: which prior scale was used, whether the\ndeposited script is the pipeline of Figure 7A, and which sessions it uses.\n\nThe author's points on the protocol: the claims file names shared readings\nwhile only some criteria accept a match under one reading, and step 1.6 with an\nassumption was applied to `fig7a-v1-inactivation-impairs-vision`; it does not\nsay whether the five-seed rule counts towards the time limit, and all five were\ncounted; it does not say whether holding 4 of the 15 sessions a claim needs is\na deviation or missing data, and those claims were blocked as `data_missing`;\nit does not cover code deposited in the dataset when the paper links none,\nwhich was treated as the paper's code; editing only conclusion text changes the\nentry's hash and forces a full re-run, which is part of why Figure 3 was not\nrun; and `too_large` needs a timed estimate while preparation runs may not\nsupply a number in the record, so the timings were recorded as estimates only.\n"
}
```

```
File created successfully at: docs/pilot-notes/lohuis-2022-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/lohuis-2022-01.md",
 "old_string": "the auditory factors stay from 0.155\nto 0.643",
 "new_string": "the auditory factors range from 0.155\nto 0.643"
}
```

```
The file docs/pilot-notes/lohuis-2022-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/lohuis-2022-01.md",
 "content": "In this data, the rise with training in posterior parietal (PPC) neurons that respond to visual changes held up, and so did the loss of visual detection when V1 is silenced, the latter under the analysis of the authors' deposited script. The paper's central result, that silencing PPC leaves detection, reaction times and choices unchanged, could not be tested, as the dataset holds 4 of the 15 PPC inactivation sessions. The encoding and decoding analyses of PPC activity were too large to run in the time allowed. Choice depended on trial number and the current stimulus but not on sensory history, which the paper's own text also says, and tensor components for visual trials appeared in too few sessions. Reaction times matched, while lick errors at each spout did not.\n"
}
```

```
File created successfully at: summaries/lohuis-2022-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/lohuis-2022-01.md; grep -c "—\|rather" summaries/lohuis-2022-01.md docs/pilot-notes/lohuis-2022-01.md; git status --short
```

```
130 summaries/lohuis-2022-01.md
summaries/lohuis-2022-01.md:0
docs/pilot-notes/lohuis-2022-01.md:0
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
?? docs/pilot-notes/lohuis-2022-01.md
?? scripts
?? summaries/lohuis-2022-01.md
```

**Agent**

Trim to under 120 words.

**Agent calls Write**

```json
{
 "file_path": "summaries/lohuis-2022-01.md",
 "content": "In this data, the rise with training in posterior parietal (PPC) neurons responding to visual changes held up, and so did the loss of visual detection when V1 is silenced, the latter under the authors' deposited analysis script. The paper's central result, that silencing PPC leaves detection, reaction times and choices unchanged, could not be tested, as the dataset holds 4 of the 15 PPC inactivation sessions. The encoding and decoding analyses were too large to run in the time allowed. Choice depended on trial number and the current stimulus but not on sensory history, as the paper's own text also says, and visual tensor components appeared in too few sessions. Reaction times matched; lick errors at each spout did not.\n"
}
```

```
The file summaries/lohuis-2022-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/lohuis-2022-01.md
```

```
121 summaries/lohuis-2022-01.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/lohuis-2022-01.md",
 "old_string": "were too large to run in the time allowed.",
 "new_string": "were too large to run."
}
```

```
The file summaries/lohuis-2022-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

I wrote both files and committed nothing. `targets/dandisets.json` lists DANDI datasets only and has no entry for this EBRAINS dataset, so the notes don't say whether CatalystNeuro converted it. In the heading I used the first author's full surname, Oude Lohuis, as the claims file gives it; the README row says "Lohuis et al.". Some untracked dotfiles at the repository root (`.bashrc`, `.mcp.json`, `scripts` and others) were already there before I started, and I left them alone.

`docs/pilot-notes/lohuis-2022-01.md`:

# lohuis-2022, Oude Lohuis et al. 2022

Five claims reproduced on the dataset, four partially, one not reproduced and
15 blocked, seven as too large to run and eight for missing data. One outcome,
`fig7a-v1-inactivation-impairs-vision`, rests on an assumption: the procedure
of the authors' MATLAB script deposited in the dataset,
`PsychometricCurves_V1PPC_Inhibition.m`, which the paper does not describe. The
first verification round agreed with 23 of the 25 outcomes and gave
`fig5-tca-components` and `fig9b-history-predicts-choice` as not reproduced
where the record had partially reproduced; the author kept both as partial and
recorded the disagreement. The second round agreed with all 25, accepting
partial for both, and nothing was proposed after it, so there was no third
round. It pins v1.0, the only published version. The paper, Oude Lohuis,
Marchesi, Pennartz and Olcese, "Functional (ir)Relevance of Posterior Parietal
Cortex during Audiovisual Change Detection" (J Neurosci 42(26):5229-5245),
records PPC neurons in mice trained to report visual and auditory changes at two
lick spouts (MST) and in noncontingently exposed mice (NE), and reports that
training raises the fraction of neurons responding to visual changes, that PPC
encodes stimuli, reward and history in mixed form and that its population
activity decodes the change and the decision, while optogenetic PPC
inactivation leaves detection, reaction times, psychometric performance,
history effects and conflict choices unchanged and V1 inactivation impairs
visual detection. The claims were written from the version of record, which has
no supplement; its PDF could not be rendered, so values shown only in figure
panels were not read, and the paper links no code, so the deposited MATLAB code
was read for method details. Reaction times reproduce (334.6 and 437.8 ms) but
the lick errors at each spout do not (23.9% and 18.4% against 10.5% and 14.9%).
With 428 MST and 214 NE neurons against the paper's 453 and 218 (the session and
mouse counts match, and the cause of the shortfall was not found), the visual
increase holds under every reading and the NE visual fraction is outside
tolerance under every reading (6.5% against 5 +/- 0.5%); the Figure 1E
chi-square tests hold only at prior r = 1, where the auditory increase has p =
0.028 (0.16 at r = 0.707); and Figure 2 holds for five of its six chi-square
results, with laterality BF 0.37 to 0.55. In the tensor decomposition visual
components appear in only 25% to 33% of sessions under the claim's seed, and
the whole criterion is met only under some other seeds. V1 inactivation lowers
visual d' under every reading, and with response rates of 0 and 1 set to 1/50
and 49/50, as the deposited script does, the auditory factors range from 0.155
to 0.643 under both session selections, both fits and both priors; the maximal
change Cohen's d is below tolerance under every reading (0.882 to 1.041). In the
choice model, on 18016 trials (about 31% of the paper's 58652), sensory history
stays below BF 3 under every seed and reading and none of the five Cohen's d is
within tolerance, while the Figure 9C weight signs all hold. The encoding model
of Figure 3 is blocked at about 51 minutes per seed and 4.2 hours for five, and
the decoding of Figure 4 and Table 1 at about 21 hours; observed decoding
medians and the PPC silencing of the four deposited sessions are shown as
information. Round 1 found that the V1 session selection and fit differed from
the deposited script, that the choice model's convergence and elastic net were
unverified, that the 31% share was not stated beside the result, and that the
blocks of Table 1 and Figure 6 were broader than needed; in reply the script's
rate step and selection were added, which moved
`fig7a-v1-inactivation-impairs-vision` from partially reproduced to reproduced,
the notebook printed scikit-learn 1.10.0 and 0 convergence warnings in 20160
fits, and the partial results were added. Round 2 found sentences the outputs
did not support, among them finding counts of eleven claims and 31 sessions
that should be eight and 23, which were corrected. The author asked a reader no
questions. The author's session took about 2 h 20 min (16:45 to 19:02 UTC), and
the notebook ran in 432 s at first and 825 s at the end. One exploratory command
hung for an hour on numerical integration in the d' fit and was killed by its
timeout, after which the integration was replaced with a fixed grid, and the
scikit-learn solver was non-deterministic until its random state was fixed.

The dataset holds the trained mice's ChangeDetectionConflict sessions and not
the BehaviorConflict sessions that the deposited script reads (major): none of
the trained mice's psychometric sessions is in it, and of the PPC inactivation
experiments it holds 4 sessions with photostimulated trials (mice 2009, 2011,
2013), against 15 sessions in Figures 7 and 10 and 9 psychometric sessions in
Figure 8, with 40 PPC units against the 134 of Figure 6, so eight claims cannot
be tested. The t_unit field of 147 of 186 session tables says s while t_start
and t_stop hold microseconds (minor). Mice 2037, 2044 and 2045 (23 sessions, 16
with spikes) are in none of the cohorts the documentation lists, and five of
their sessions carry an Experiment value, ChangeDetectionConflict2, that it
does not describe (minor). The files do not state the sampling rate of the mean
waveforms, taken as 32 kHz. In the paper, the Figure 9B legend gives the trial
number model Cohen's d 0.67 with BF 41.92 and the sensory history model d 1.34
with BF 4.10, which look swapped, and the Results say choice was not influenced
by sensory history. The Statistics section does not give the prior scale of the
Bayesian t-tests, the Methods do not describe how d' is fitted for Figure 7A,
and the paper does not say which 19 V1 sessions enter Figure 7A, where the
dataset has 25 after the exclusions and the deposited script selects 28. One
question is put to the paper's authors: which prior scale was used, whether the
deposited script is the pipeline of Figure 7A, and which sessions it uses.

The author's points on the protocol: the claims file names shared readings
while only some criteria accept a match under one reading, and step 1.6 with an
assumption was applied to `fig7a-v1-inactivation-impairs-vision`; it does not
say whether the five-seed rule counts towards the time limit, and all five were
counted; it does not say whether holding 4 of the 15 sessions a claim needs is
a deviation or missing data, and those claims were blocked as `data_missing`;
it does not cover code deposited in the dataset when the paper links none,
which was treated as the paper's code; editing only conclusion text changes the
entry's hash and forces a full re-run, which is part of why Figure 3 was not
run; and `too_large` needs a timed estimate while preparation runs may not
supply a number in the record, so the timings were recorded as estimates only.

`summaries/lohuis-2022-01.md` (117 words):

In this data, the rise with training in posterior parietal (PPC) neurons responding to visual changes held up, and so did the loss of visual detection when V1 is silenced, the latter under the authors' deposited analysis script. The paper's central result, that silencing PPC leaves detection, reaction times and choices unchanged, could not be tested, as the dataset holds 4 of the 15 PPC inactivation sessions. The encoding and decoding analyses were too large to run. Choice depended on trial number and the current stimulus but not on sensory history, as the paper's own text also says, and visual tensor components appeared in too few sessions. Reaction times matched; lick errors at each spout did not.

## End of run

19 turns, 2 minutes, $1.02 at API prices, result: success.
