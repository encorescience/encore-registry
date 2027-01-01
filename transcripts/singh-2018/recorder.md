# singh-2018 · recorder · run 53097232805

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls transcripts/singh-2018 summaries | head -50; python tools/readme_row.py singh-2018; python3 -c "
import json
d=json.load(open('targets/dandisets.json'))
def w(x):
  if isinstance(x,dict):
    if any(isinstance(v,str) and 'ds003509' in v for v in x.values()): print(json.dumps(x,indent=1))
    else:
      for k,v in x.items():
        if 'ds003509' in k: print(k,json.dumps(v,indent=1))
        else: w(v)
  elif isinstance(x,list): [w(v) for v in x]
w(d)"
```

**Agent calls Bash**

```bash
cat attempts/singh-2018-01.yaml
```

**Agent calls Bash**

```bash
cat claims/singh-2018.yaml
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/38ddfca0-ea3d-44da-86b0-bb82e6769efb/tool-results/b4fuk7tw7.txt

Preview (first 2KB):
== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

```
<persisted-output>
Output too large (146.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/38ddfca0-ea3d-44da-86b0-bb82e6769efb/tool-results/blarpzf23.txt

Preview (first 2KB):
schema_version: 3
id: singh-2018-01
datasets:
- archive: openneuro
  id: ds003509
  version: 1.1.0
  doi: 10.18112/openneuro.ds003509.v1.1.0
  relation: primary
paper: doi:10.1016/j.neuropsychologia.2018.05.020
date: 2026-12-31
entry: singh-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 34 more lines not kept]
```

```
<persisted-output>
Output too large (71.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/38ddfca0-ea3d-44da-86b0-bb82e6769efb/tool-results/bmaez6l5g.txt

Preview (first 2KB):
# Claims for Singh, Richardson, Narayanan & Cavanagh (2018), Neuropsychologia,
# doi:10.1016/j.neuropsychologia.2018.05.020, "Mid-frontal theta activity is diminished during
# cognitive control in Parkinson's disease". Data in OPENNEURO:ds003509.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md. The dataset's files were not opened; its title and README
# on the archive were read.
#
# Text read: the full text as served by PubMed Central (PMC6524769, JATS flattened), with the
# Methods, Table 1 and all figure legends. No PDF or figure image was supplied, so numbers printed
# only inside figures (the ANOVA results in Figures 7 and 8, the panels of Figure 9) are not given.
# The supplement was not supplied. It holds Table S1 (medication doses), Figure S1 (inter-trial phase
# consistency) and Figure S2 (variants of the classification). The main findings rest on the main
# text; only figs1-itpc-reduced-to-responses and figs2-classification-robust point to it.
#
# Code read: the scripts of PRED+CT accession d005, which the paper names (predictsite.com, link
# http://bit.ly/2FauZTt to a shared folder "PD Conflict Task", no version or commit). Read, from
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/singh-2018; for f in *-report.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (41.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/38ddfca0-ea3d-44da-86b0-bb82e6769efb/tool-results/b5901fsw6.txt

Preview (first 2KB):
== author-report.md
The reproduction attempt on Singh et al. (2018) is finished: of the paper's 54 claims, 42 are reproduced, 7 partially reproduced and 5 not reproduced. None is blocked. Lock, check, run and handover all succeeded, and nothing was committed.

## 1. Outcomes

I added one claim of my own, `link-rest-participants`, which checks that the two datasets hold the same people. It is reproduced.

† The outcome rests on an assumption. ‡ The outcome changes with the random seed.

| Claim | Outcome |
|---|---|
| table1-groups-matched, table1-bdi-higher-in-pd | reproduced |
| fig1b-rt-conflict, fig1b-rt-no-group-effect, fig1c-error-rates-similar, fig1d-post-error-slowing, fig1d-post-error-no-group-effect | reproduced |
| rt-no-prior-congruency-effect | **partial**: no interaction with PD, but a large effect of the previous trial |
| fig2a-rest-theta-no-difference, fig2b-baseline-theta-no-difference, fig2b-baseline-alpha-differs | reproduced |
| fig2a-rest-alpha-higher-in-pd | **not reproduced**: p = 0.066 with 50 of 56 people |
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/38ddfca0-ea3d-44da-86b0-bb82e6769efb/tool-results/b4fuk7tw7.txt"
}
```

```
1	== docs/pilot-notes/abramson-2023-01.md
2	# abramson-2023, Abramson et al. 2023
3	
4	Ten claims reproduced on the dataset, three partially and three not
5	reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
6	keeping cells, which the paper leaves open: all 12 combinations of its readings
7	were run, and where they differ the one whose counts are closest to the paper's
8	444 and 235 cells (acb) decides, as the claims file directs. Both verification
9	rounds agreed with all 16 outcomes and nothing was proposed after the second,
10	so there was no third round. It pins version 288013. The paper, Abramson,
11	Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
12	distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
13	Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
14	fixed distance, and reports that distance cells are the majority in
15	fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
16	claims were written from the version of record and the authors' code, without
17	the figure images, so counts printed only in figures are not held to a value.
18	Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
19	BK49's own dependence on session type could not. Cell type depends on session
20	type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 539 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/38ddfca0-ea3d-44da-86b0-bb82e6769efb/tool-results/b5901fsw6.txt"
}
```

```
1	== author-report.md
2	The reproduction attempt on Singh et al. (2018) is finished: of the paper's 54 claims, 42 are reproduced, 7 partially reproduced and 5 not reproduced. None is blocked. Lock, check, run and handover all succeeded, and nothing was committed.
3	
4	## 1. Outcomes
5	
6	I added one claim of my own, `link-rest-participants`, which checks that the two datasets hold the same people. It is reproduced.
7	
8	† The outcome rests on an assumption. ‡ The outcome changes with the random seed.
9	
10	| Claim | Outcome |
11	|---|---|
12	| table1-groups-matched, table1-bdi-higher-in-pd | reproduced |
13	| fig1b-rt-conflict, fig1b-rt-no-group-effect, fig1c-error-rates-similar, fig1d-post-error-slowing, fig1d-post-error-no-group-effect | reproduced |
14	| rt-no-prior-congruency-effect | **partial**: no interaction with PD, but a large effect of the previous trial |
15	| fig2a-rest-theta-no-difference, fig2b-baseline-theta-no-difference, fig2b-baseline-alpha-differs | reproduced |
16	| fig2a-rest-alpha-higher-in-pd | **not reproduced**: p = 0.066 with 50 of 56 people |
17	| fig3c-cue-erp-no-effects, fig3f-cue-theta-alpha-attenuated, fig3gh-cue-conflict-theta-both-groups, fig3ij-cue-conflict-no-interaction, fig3j-cue-conflict-theta | reproduced |
18	| fig3j-cue-theta-lower-in-pd†, fig3m-cue-conflict-topography† | reproduced |
19	| fig4c-response-erp-conflict | **not reproduced**: p = 0.23, paper 0.051 |
20	| fig4c-response-erp-no-group-effect, fig4f-response-theta-alpha-attenuated, fig4i-response-conflict-no-cluster | reproduced |
[... 430 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/singh-2018-01.yaml",
 "allow_large": true
}
```

```
1	schema_version: 3
2	id: singh-2018-01
3	datasets:
4	- archive: openneuro
5	  id: ds003509
6	  version: 1.1.0
7	  doi: 10.18112/openneuro.ds003509.v1.1.0
8	  relation: primary
9	paper: doi:10.1016/j.neuropsychologia.2018.05.020
10	date: 2026-12-31
11	entry: singh-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 2233 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/singh-2018.yaml",
 "allow_large": true
}
```

```
1	# Claims for Singh, Richardson, Narayanan & Cavanagh (2018), Neuropsychologia,
2	# doi:10.1016/j.neuropsychologia.2018.05.020, "Mid-frontal theta activity is diminished during
3	# cognitive control in Parkinson's disease". Data in OPENNEURO:ds003509.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md. The dataset's files were not opened; its title and README
6	# on the archive were read.
7	#
8	# Text read: the full text as served by PubMed Central (PMC6524769, JATS flattened), with the
9	# Methods, Table 1 and all figure legends. No PDF or figure image was supplied, so numbers printed
10	# only inside figures (the ANOVA results in Figures 7 and 8, the panels of Figure 9) are not given.
11	# The supplement was not supplied. It holds Table S1 (medication doses), Figure S1 (inter-trial phase
12	# consistency) and Figure S2 (variants of the classification). The main findings rest on the main
13	# text; only figs1-itpc-reduced-to-responses and figs2-classification-robust point to it.
14	#
15	# Code read: the scripts of PRED+CT accession d005, which the paper names (predictsite.com, link
16	# http://bit.ly/2FauZTt to a shared folder "PD Conflict Task", no version or commit). Read, from
17	# "Scripts used in manuscript", the .m files, all dated 2018-03-05: Step1_CC_PreProcess_TASK,
18	# Step1_PreProcess_REST, APPLE_PDDys_CC, the Step2_CC_* scripts, Figure2 to Figure6, FigureS1_CTL_OFF
19	# (Figure 7 of the paper), FigureS2_ON_OFF (Figure 8), FigureS3_ITPC (Figure S1),
20	# POWER_ROI_Statistics_Fig3to6, _FigS1 and _FigS2, Figures3_6_ALL_ERPs_Amplitude_Statistics, anova_rm,
[... 1178 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B12 -A25 'ds003509' targets/dandisets.json | cut -c1-600 | head -120; python3 -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),list(d)[:5] if isinstance(d,dict) else d[0])" | cut -c1-1500; cat summaries/README.md summaries/abramson-2023-01.md summaries/aerts-2018-01.md summaries/aimon-2019-01.md; grep -c . attempts/singh-2018-01.yaml; grep -c 'assumed: true' attempts/singh-2018-01.yaml; grep -c 'seed_sensitive: true' attempts/singh-2018-01.yaml; git status --short
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
# Attempt summaries

One file per attempt, `summaries/<attempt id>.md`: a paragraph of at most five sentences, written by the recorder (docs/agents/recorder.md, step 2) and shown at the top of the dataset's page.
The paper's main finding held up in this data: whether a hippocampal cell codes time or distance depends on whether the rat ran for a fixed time or a fixed distance. Time cells dominated fixed-time sessions as reported, and distance cells were the majority in fixed-distance sessions, though at 60% against the paper's 67%. The comparison with shuffled session types was not significant once long runs were truncated as the paper describes, most likely because the authors' script did not apply that limit to fixed-distance runs. The reported best threshold for separating session types was narrowly missed, and the paper leaves open how cells were selected. Three of the paper's sessions are missing from the dataset.
Most of the paper's main findings held up in this data: tuning a brain network model to each person improved its prediction of functional connectivity, and local inhibition, corrected for region size, was lower in tumor regions and higher outside them than in controls. Lower inhibition in tumor regions also went with slower reactions and, only barely, with better sustained attention. The links of global efficiency with global coupling and with inhibition outside the tumor did not reproduce, most likely because the authors' simulation program and its tuning are not available. Individual tuning gained more over average parameters than reported, and the paper leaves those averages undefined. Tumor regions were rebuilt, as the authors' lists are not deposited.
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take th
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
ls targets; grep -rlni 'ds003509' --include=* targets docs README.md | head; grep -ci openneuro targets/dandisets.json; python3 -c "
import json;d=json.load(open('targets/dandisets.json'));t=d['targets'];print(d['counts'],d['source']);print(json.dumps(t[0] if isinstance(t,list) else list(t.items())[0])[:900])"; grep -ho 'converted by CatalystNeuro[^.]*' docs/pilot-notes/* | head -3; sed -n 1,20p docs/pilot-notes/knierim-2000-02.md
```

```
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
ebrains_choices.yaml
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
zenodo.json
targets/openneuro.json
1
{'public_dandisets': 698, 'with_a_paper': 425, 'with_a_published_version': 376, 'papers': 411, 'converted_by_catalystneuro': 52} https://api.dandiarchive.org/api
{"dandiset": "000003", "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells", "published_version": "0.261122.2143", "asset_count": 101, "size_gb": 1887.65, "data_standards": ["Neurodata Without Borders (NWB)"], "species": ["Mus musculus - House mouse"], "approaches": ["behavioral approach", "electrophysiological approach"], "papers": [{"doi": "10.1016/j.neuron.2016.12.011", "title": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells", "relation": "IsDescribedBy", "resource_type": "JournalArticle", "preprint": false}], "catalystneuro": ["contributor Baker, Cody of CatalystNeuro"]}
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/singh-2018-01.md <<'EOF'
# singh-2018, Singh et al. 2018

Thirty-seven claims reproduced on the dataset, six partially and four not
reproduced; none is blocked. The two claims that also use the resting EEG of
OPENNEURO:ds003490 (`with_inputs`) are counted apart, with
`fig9-combined-classification` reproduced and `figs2-classification-robust`
partially reproduced. The five claims on ds003490 alone (`data: elsewhere`) are
left out of these counts, four reproduced and `fig2a-rest-alpha-higher-in-pd`
not reproduced, and so is the link claim `link-rest-participants`, which the
author added and which is reproduced: all 50 participants of ds003490 are in
this dataset. Of the 55 outcomes, 14 rest on an assumption and two are marked
seed sensitive. The first verification round agreed with 54 outcomes and gave
`fig4m-response-conflict-topography` as partially reproduced where the record
had not reproduced; the author kept it with the disagreement recorded. The
second round agreed with all 55 and nothing was proposed after it, so there was
no third round. It pins version 1.1.0. The paper, Singh, Richardson, Narayanan
and Cavanagh, "Mid-frontal theta activity is diminished during cognitive control
in Parkinson's disease" (Neuropsychologia,
doi:10.1016/j.neuropsychologia.2018.05.020), records EEG in a Simon task from 28
people with Parkinson's disease (PD), ON and OFF medication, and 28 controls,
and reports less theta power at Cz in PD after cues and around responses, a
smaller rise with response conflict, attenuated theta after errors that goes
with disease duration, and a classifier with 69% sensitivity and 72%
specificity. The claims were written from the full text and the authors'
scripts, without the figure images or the supplement. Every claim could be
tested, those on resting EEG with 25 and 25 of the 28 and 28 people. Theta is
lower in PD in all four contrasts (p = 0.041 for cues, 0.014 for responses,
0.030 for errors and 0.0005 for post-error trials), and OFF medication as well,
but the cue effect is found with one of the two automatic blink rules (p = 0.036
to 0.045) and just missed with the other (0.058 to 0.069). The response conflict
interaction reproduces and is fragile (p = 0.044, and 0.05 or more in 21 of 56
cases when one participant is left out); the post-error interaction holds under
all 16 readings (p = 0.0094). The correlation with disease duration is not
reproduced with the script's rule for the trial before (rho = 0.344, p = 0.073,
against 0.4) and is larger than the paper's with the trial shown just before
(rho = 0.548, p = 0.0025). `fig5ef-error-no-interaction` fails on a cluster in
the full map (p = 0.002) that is absent with the wider set of epochs the script
cleans (p = 0.10), and `fig4c-response-erp-conflict` gives p = 0.23 against
0.051. `fig4m-response-conflict-topography` hangs on one electrode (CP1, p =
0.0495) and is reproduced under all 8 readings without control 895, whose AFz is
bad. Resting alpha is higher in PD but inconclusive (p = 0.066), as the authors'
own values give p = 0.081 on the same 50 people. Among the partial outcomes, the
patients also show a significant response conflict cluster when conditions are
swapped within participants, and prior congruency has a large effect on reaction
time that does not interact with group. The combined classifier gives 65.8% of
patients and 72.6% of controls, but 12 of 16 readings reproduce it only
partially; `fig9-single-theta-classification` holds in 6 of 16 readings and only
with a range for chance chosen after both results were seen, which the record
states. Round 1 found that the rule for p-values near 0.05 was not applied to
effects that should be absent, that the choices deciding two claims had no
stated reason and that the effect of the cleaned epochs had been run for one
reading and one seed; in reply these were corrected or run in full and the
processor routines of the ICA were fixed. Round 2 found statements the outputs
did not support, among them a lowest p of 0.058 that is 0.0511, and that
participant 827 has no usable error trial ON, which five claims did not list.
The author then withdrew the explanation that processor differences had flipped
`fig4m-response-conflict-topography`. The author asked a reader no questions.
The main notebook took 40 minutes and the variant notebook 29 at first, and 32
and 16 minutes at the end. One 29-minute trial of the variant crashed on control
911 during development, which was fixed before the full runs.

The paper's resting EEG is not in ds003509 (major): it is in ds003490 of the
same laboratory for 50 of the 56 participants, neither the paper nor ds003509
points to it, and patients 801, 802 and 803 and controls 894, 908 and 8010 are
missing there. The ON recording of participant 824 has an unusable Cz, the
electrode of the paper's analyses, for the first 92 of its trials, which the
metadata do not say (major). The medication state of participant 820 is given
two ways, ON in session 1 in `participants.tsv` and the reverse in `ONOFF.mat`
and `PD_CONFLICT_VARS.xlsx`, and the data cannot settle which is right (major).
The recordings of participant 814 OFF and control 896 hold two of the four
training blocks, without a note (major). Three behaviour files are copies of
others, 803_B4 of 803_B1 and 8032_B1 and 8032_B2 of 803_B2 and 803_B3 (major;
round 2 considered critical, but one block of one person is affected and the EEG
events show it). The other findings on the data are minor. Session 1 of patient
803 has three full blocks and one broken off after 61 correct responses. The
VEOG channel holds no usable eye signal at the scale of the EEG in nearly every
recording, with a median SD above 1000 uV in 82 of 84. AFz of control 895
exceeds 200 uV in 69 of 347 epochs and dominates the group mean there. The sex
codes of patients 801, 802 and 803 are reversed in `PD_CONFLICT_VARS.xlsx`, the
files do not say for whom the response deadline was doubled, and the
`channels.tsv` files give no channel types or units. The check that events share
the EEG's clock passes in full in 65 of 83 recordings and stays open in the
other 18. In the paper's code, the values typed into the script of Figure 6 have
the group mean for participants 824 and 827 and give rho = 0.402, p = 0.034,
while the deposited sheet has -2.21 dB for 827 and gives rho = 0.329, p = 0.088;
the cluster script permutes only the first 50 of 56 maps and shuffles condition
labels between participants for paired tests; and the scripts differ from the
Methods in wavelet cycles, post-error baseline and the epochs cleaned. In the
paper, the 85% called sensitivity for resting alpha is the share of controls
classified correctly, the Abstract and the Results give the two combined values
in opposite order, and the latencies of the post-error ERP differ between the
Results and the legend of Figure 6C. The questions put to the paper's authors
are which rule or ICA weights identified the blink components, how participants
824 and 827 were handled and which session of 820 was ON, which trial counts as
the one before, how labels were shuffled in the paired tests, which latencies
were used for Figure 6C, whether the sentence on prior congruency means only the
interaction with PD, what counts as chance and whose accuracy is called
sensitivity, and what limits were meant by "few", "similar", "central" and
"highly stable".

The author's points on the protocol: findings about a second dataset that does
not list the paper have no clear home, and the missing resting recordings were
filed under ds003509; it is unclear whether every reading of a seed-sensitive
claim needs five seeds, and they were run for the adopted reading only; it does
not address choosing between a criterion's readings after seeing results, which
was disclosed for the chance level; no field exists for a variant that changes
an outcome but does not decide it, as in `fig5ef-error-no-interaction`, so it
went in the notes and the summary; changing one sentence in the notebook forces
a full rerun, which cost 70 minutes, so conclusions were drafted from cached
results and then checked against the executed copy; and for claims that use the
second dataset, `elsewhere` was used for Table 1, resting EEG and alpha alone
and `with_inputs` for the mixed classifiers.
EOF
cat > summaries/singh-2018-01.md <<'EOF'
The paper's central finding held up in this data: mid-frontal theta power was lower in people with Parkinson's disease than in controls after cues and around responses, on or off medication. Patients' smaller theta increase with response conflict also held, narrowly, as did their lower theta on trials after errors. The correlation of post-error theta with disease duration missed significance (p = 0.073), most likely because the paper does not define the preceding trial. Higher resting alpha in patients was inconclusive, as six participants' resting recordings are not public, and error-specific activity differed between groups, unlike in the paper, depending on which epochs were cleaned. A classifier combining theta and resting alpha performed about as reported, but only under some readings of the method.
EOF
wc -w summaries/singh-2018-01.md; grep -nE '—|\brather\b|\*\*' docs/pilot-notes/singh-2018-01.md summaries/singh-2018-01.md; awk 'length>80' docs/pilot-notes/singh-2018-01.md; git status --short docs summaries; python3 - <<'E'
import yaml
d=yaml.safe_load(open('attempts/singh-2018-01.yaml'))
print([o['claim'] for o in d['outcomes'] if any('827 has no usable error trial ON' in x for x in o.get('deviations',[]))])
print(sum(bool(o.get('assumed')) for o in d['outcomes']))
E
```

```
124 summaries/singh-2018-01.md
?? docs/pilot-notes/singh-2018-01.md
?? summaries/singh-2018-01.md
['fig5c-error-erp', 'fig5d-error-correct-theta-alpha-attenuated', 'fig5f-error-theta', 'fig5f-error-theta-lower-in-pd', 'fig5ef-error-no-interaction', 'fig5g-error-topography', 'fig8abc-no-medication-effect', 'fig8abc-condition-effects']
14
```

**Agent**

The notes and summary are drafted. I'm correcting one count (eight claims, not five, lacked the participant 827 deviation) and trimming the summary to under 120 words.

**Agent calls Bash**

```bash
python3 - <<'E'
p='docs/pilot-notes/singh-2018-01.md';s=open(p).read()
def r(s,a,b):
    assert s.count(a)==1,a
    return s.replace(a,b)
s=r(s,"which five claims did not list","which eight claims did not list")
s=r(s,"smaller rise with response conflict, attenuated theta after errors that goes\nwith disease duration,","smaller rise with response conflict, attenuated theta on trials after errors that\ngoes with disease duration,")
open(p,'w').write(s)
p='summaries/singh-2018-01.md';s=open(p).read()
s=r(s,"Higher resting alpha in patients was inconclusive, as six participants' resting recordings are not public, and error-specific activity differed between groups, unlike in the paper, depending on which epochs were cleaned.","Higher resting alpha in patients was inconclusive, as six participants' recordings are not public, and error-specific activity, unlike in the paper, differed between groups, depending on which epochs were cleaned.")
s=r(s,"performed about as reported, but only under some readings of the method","performed about as reported, but only under some readings")
s=r(s,"Patients' smaller theta increase with response conflict also held, narrowly, as did their lower theta on trials after errors.","Patients' smaller theta increase with response conflict held narrowly, and their lower theta after errors held.")
open(p,'w').write(s)
E
wc -w summaries/singh-2018-01.md; awk 'length>81' docs/pilot-notes/singh-2018-01.md; cat docs/pilot-notes/singh-2018-01.md summaries/singh-2018-01.md
```

```
117 summaries/singh-2018-01.md
# singh-2018, Singh et al. 2018

Thirty-seven claims reproduced on the dataset, six partially and four not
reproduced; none is blocked. The two claims that also use the resting EEG of
OPENNEURO:ds003490 (`with_inputs`) are counted apart, with
`fig9-combined-classification` reproduced and `figs2-classification-robust`
partially reproduced. The five claims on ds003490 alone (`data: elsewhere`) are
left out of these counts, four reproduced and `fig2a-rest-alpha-higher-in-pd`
not reproduced, and so is the link claim `link-rest-participants`, which the
author added and which is reproduced: all 50 participants of ds003490 are in
this dataset. Of the 55 outcomes, 14 rest on an assumption and two are marked
seed sensitive. The first verification round agreed with 54 outcomes and gave
`fig4m-response-conflict-topography` as partially reproduced where the record
had not reproduced; the author kept it with the disagreement recorded. The
second round agreed with all 55 and nothing was proposed after it, so there was
no third round. It pins version 1.1.0. The paper, Singh, Richardson, Narayanan
and Cavanagh, "Mid-frontal theta activity is diminished during cognitive control
in Parkinson's disease" (Neuropsychologia,
doi:10.1016/j.neuropsychologia.2018.05.020), records EEG in a Simon task from 28
[... 94 more lines not kept]
```

**Agent**

# singh-2018, Singh et al. 2018

Thirty-seven claims reproduced on the dataset, six partially and four not
reproduced; none is blocked. The two claims that also use the resting EEG of
OPENNEURO:ds003490 (`with_inputs`) are counted apart, with
`fig9-combined-classification` reproduced and `figs2-classification-robust`
partially reproduced. The five claims on ds003490 alone (`data: elsewhere`) are
left out of these counts, four reproduced and `fig2a-rest-alpha-higher-in-pd`
not reproduced, and so is the link claim `link-rest-participants`, which the
author added and which is reproduced: all 50 participants of ds003490 are in
this dataset. Of the 55 outcomes, 14 rest on an assumption and two are marked
seed sensitive. The first verification round agreed with 54 outcomes and gave
`fig4m-response-conflict-topography` as partially reproduced where the record
had not reproduced; the author kept it with the disagreement recorded. The
second round agreed with all 55 and nothing was proposed after it, so there was
no third round. It pins version 1.1.0. The paper, Singh, Richardson, Narayanan
and Cavanagh, "Mid-frontal theta activity is diminished during cognitive control
in Parkinson's disease" (Neuropsychologia,
doi:10.1016/j.neuropsychologia.2018.05.020), records EEG in a Simon task from 28
people with Parkinson's disease (PD), ON and OFF medication, and 28 controls,
and reports less theta power at Cz in PD after cues and around responses, a
smaller rise with response conflict, attenuated theta on trials after errors that
goes with disease duration, and a classifier with 69% sensitivity and 72%
specificity. The claims were written from the full text and the authors'
scripts, without the figure images or the supplement. Every claim could be
tested, those on resting EEG with 25 and 25 of the 28 and 28 people. Theta is
lower in PD in all four contrasts (p = 0.041 for cues, 0.014 for responses,
0.030 for errors and 0.0005 for post-error trials), and OFF medication as well,
but the cue effect is found with one of the two automatic blink rules (p = 0.036
to 0.045) and just missed with the other (0.058 to 0.069). The response conflict
interaction reproduces and is fragile (p = 0.044, and 0.05 or more in 21 of 56
cases when one participant is left out); the post-error interaction holds under
all 16 readings (p = 0.0094). The correlation with disease duration is not
reproduced with the script's rule for the trial before (rho = 0.344, p = 0.073,
against 0.4) and is larger than the paper's with the trial shown just before
(rho = 0.548, p = 0.0025). `fig5ef-error-no-interaction` fails on a cluster in
the full map (p = 0.002) that is absent with the wider set of epochs the script
cleans (p = 0.10), and `fig4c-response-erp-conflict` gives p = 0.23 against
0.051. `fig4m-response-conflict-topography` hangs on one electrode (CP1, p =
0.0495) and is reproduced under all 8 readings without control 895, whose AFz is
bad. Resting alpha is higher in PD but inconclusive (p = 0.066), as the authors'
own values give p = 0.081 on the same 50 people. Among the partial outcomes, the
patients also show a significant response conflict cluster when conditions are
swapped within participants, and prior congruency has a large effect on reaction
time that does not interact with group. The combined classifier gives 65.8% of
patients and 72.6% of controls, but 12 of 16 readings reproduce it only
partially; `fig9-single-theta-classification` holds in 6 of 16 readings and only
with a range for chance chosen after both results were seen, which the record
states. Round 1 found that the rule for p-values near 0.05 was not applied to
effects that should be absent, that the choices deciding two claims had no
stated reason and that the effect of the cleaned epochs had been run for one
reading and one seed; in reply these were corrected or run in full and the
processor routines of the ICA were fixed. Round 2 found statements the outputs
did not support, among them a lowest p of 0.058 that is 0.0511, and that
participant 827 has no usable error trial ON, which eight claims did not list.
The author then withdrew the explanation that processor differences had flipped
`fig4m-response-conflict-topography`. The author asked a reader no questions.
The main notebook took 40 minutes and the variant notebook 29 at first, and 32
and 16 minutes at the end. One 29-minute trial of the variant crashed on control
911 during development, which was fixed before the full runs.

The paper's resting EEG is not in ds003509 (major): it is in ds003490 of the
same laboratory for 50 of the 56 participants, neither the paper nor ds003509
points to it, and patients 801, 802 and 803 and controls 894, 908 and 8010 are
missing there. The ON recording of participant 824 has an unusable Cz, the
electrode of the paper's analyses, for the first 92 of its trials, which the
metadata do not say (major). The medication state of participant 820 is given
two ways, ON in session 1 in `participants.tsv` and the reverse in `ONOFF.mat`
and `PD_CONFLICT_VARS.xlsx`, and the data cannot settle which is right (major).
The recordings of participant 814 OFF and control 896 hold two of the four
training blocks, without a note (major). Three behaviour files are copies of
others, 803_B4 of 803_B1 and 8032_B1 and 8032_B2 of 803_B2 and 803_B3 (major;
round 2 considered critical, but one block of one person is affected and the EEG
events show it). The other findings on the data are minor. Session 1 of patient
803 has three full blocks and one broken off after 61 correct responses. The
VEOG channel holds no usable eye signal at the scale of the EEG in nearly every
recording, with a median SD above 1000 uV in 82 of 84. AFz of control 895
exceeds 200 uV in 69 of 347 epochs and dominates the group mean there. The sex
codes of patients 801, 802 and 803 are reversed in `PD_CONFLICT_VARS.xlsx`, the
files do not say for whom the response deadline was doubled, and the
`channels.tsv` files give no channel types or units. The check that events share
the EEG's clock passes in full in 65 of 83 recordings and stays open in the
other 18. In the paper's code, the values typed into the script of Figure 6 have
the group mean for participants 824 and 827 and give rho = 0.402, p = 0.034,
while the deposited sheet has -2.21 dB for 827 and gives rho = 0.329, p = 0.088;
the cluster script permutes only the first 50 of 56 maps and shuffles condition
labels between participants for paired tests; and the scripts differ from the
Methods in wavelet cycles, post-error baseline and the epochs cleaned. In the
paper, the 85% called sensitivity for resting alpha is the share of controls
classified correctly, the Abstract and the Results give the two combined values
in opposite order, and the latencies of the post-error ERP differ between the
Results and the legend of Figure 6C. The questions put to the paper's authors
are which rule or ICA weights identified the blink components, how participants
824 and 827 were handled and which session of 820 was ON, which trial counts as
the one before, how labels were shuffled in the paired tests, which latencies
were used for Figure 6C, whether the sentence on prior congruency means only the
interaction with PD, what counts as chance and whose accuracy is called
sensitivity, and what limits were meant by "few", "similar", "central" and
"highly stable".

The author's points on the protocol: findings about a second dataset that does
not list the paper have no clear home, and the missing resting recordings were
filed under ds003509; it is unclear whether every reading of a seed-sensitive
claim needs five seeds, and they were run for the adopted reading only; it does
not address choosing between a criterion's readings after seeing results, which
was disclosed for the chance level; no field exists for a variant that changes
an outcome but does not decide it, as in `fig5ef-error-no-interaction`, so it
went in the notes and the summary; changing one sentence in the notebook forces
a full rerun, which cost 70 minutes, so conclusions were drafted from cached
results and then checked against the executed copy; and for claims that use the
second dataset, `elsewhere` was used for Table 1, resting EEG and alpha alone
and `with_inputs` for the mixed classifiers.

---

The paper's central finding held up in this data: mid-frontal theta power was lower in people with Parkinson's disease than in controls after cues and around responses, on or off medication. Patients' smaller theta increase with response conflict held narrowly, and their lower theta after errors held. The correlation of post-error theta with disease duration missed significance (p = 0.073), most likely because the paper does not define the preceding trial. Higher resting alpha in patients was inconclusive, as six participants' recordings are not public, and error-specific activity, unlike in the paper, differed between groups, depending on which epochs were cleaned. A classifier combining theta and resting alpha performed about as reported, but only under some readings.

## End of run

13 turns, 2 minutes, $1.56 at API prices, result: success.
