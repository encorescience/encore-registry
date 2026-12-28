# cui-2013 · recorder · run 51719827784

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; ls summaries | tail -5; for f in $(ls -t summaries/* | head -3); do echo "== $f"; cat $f; done; head -3 docs/pilot-notes/knierim-2000-02.md | cut -c1-300; python tools/readme_row.py cui-2013; ls -la transcripts/cui-2013 attempts/cui-2013*; git status --short
```

**Agent calls Bash**

```bash
cat attempts/cui-2013-01.yaml; grep -n -B5 -A25 'mt-1"' targets/dandisets.json
```

**Agent calls Bash**

```bash
cat claims/cui-2013.yaml
```

```
<persisted-output>
Output too large (39.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/44459d50-2599-47d5-949a-f6dd4a3a0c96/tool-results/boqaodyqq.txt

Preview (first 2KB):
== docs/pilot-notes/adams-2017-01.md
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
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/cui-2013/author-report.md; for f in transcripts/cui-2013/*-report.md; do case $f in */author-report.md) ;; *) echo "== $f"; cat $f;; esac; done
```

```
<persisted-output>
Output too large (99KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/44459d50-2599-47d5-949a-f6dd4a3a0c96/tool-results/bclsooc5q.txt

Preview (first 2KB):
schema_version: 3
id: cui-2013-01
datasets:
- archive: crcns
  id: mt-1
  version: unversioned
  doi: 10.6080/K0X63JTX
  relation: primary
paper: doi:10.1523/jneurosci.0203-13.2013
date: 2026-12-22
entry: cui-2013
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 40 more lines not kept]
```

```
<persisted-output>
Output too large (57.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/44459d50-2599-47d5-949a-f6dd4a3a0c96/tool-results/bx6o7y3jh.txt

Preview (first 2KB):
# Claims for Cui, Liu, Khawaja, Pack & Butts (2013), J Neurosci 33(42):16715-16728, on CRCNS mt-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
# files; only its description on crcns.org (paper/mt-1.data-description.txt) was read.
#
# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF), with
# the PDF. The paper refers to no supplement. The extraction garbles symbols ("=", "<", ">", "+/-",
# minus and Greek letters print as one replacement glyph); they were read from the rendered PDF
# pages, and quotes are cut around them. Values said to be read from a figure are approximate.
# Code read: none. The paper links no code and gives no data location. The dataset's description
# lists Matlab demonstration functions; they are files of the dataset and were not opened.
#
# Data the paper used (Methods, Electrophysiology; Visual stimuli; Data analyses).
# - Two adult rhesus macaques, M1 and M2 (one female, one male), fixating within 2 degrees of a
#   point. 102 well-isolated single units in area MT, 63 (M1) and 18 (M2) on single electrodes and
#   21 (M1) on a multisite linear array. 94 units kept.
[... 9 more lines not kept]
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/44459d50-2599-47d5-949a-f6dd4a3a0c96/tool-results/bh9fqlvml.txt

Preview (first 2KB):
The attempt on Cui et al. (2013) is finished: of 29 claims, 7 are reproduced, 6 partially reproduced, 7 not reproduced and 9 blocked. Both notebooks ran cleanly in the locked environment, `check` reports 0 errors, and the handover is written. Nothing is committed.

## 1. Outcomes

"Split" marks outcomes that change across the five random splits.

| Claim | Outcome | Main result (paper's value in brackets) |
|---|---|---|
| methods-recordings | Partial | 84 files, 73 at 60 Hz, median 18.0 min; 18 units and all repeats absent |
| methods-exclusions | Blocked, data_missing | |
| methods-fixational-eye-movements | Blocked, data_missing | |
| subunit-formulation-equivalent | Reproduced | p = 0.95 |
| fig2h-preferred-direction | Blocked, data_missing | |
| fig3-example-neuron | Blocked, metadata_insufficient | |
| fig4a, fig4b, fig4c | Blocked, data_missing | |
| suppression-improves-most | Partial | 88% of units improve (86%); split between types differs |
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/44459d50-2599-47d5-949a-f6dd4a3a0c96/tool-results/boqaodyqq.txt"
}
```

```
1	== docs/pilot-notes/adams-2017-01.md
2	# adams-2017, Adams et al. 2017
3	
4	Three claims reproduced on the dataset and seven not reproduced; the four
5	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
6	`with_inputs`) are counted apart, with one reproduced and three not
7	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
8	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
9	`table3-analysis-subset`, that a PD participant with an empty Impact field
10	counts as Mild, and `individual-features-unreliable` and
11	`under-400-words-sufficient`, on the readings and cleaning used where the
12	criterion fixes only the evaluation scheme. The first verification round
13	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
14	the record had not reproduced; the author took it. The second round agreed
15	with all 15, and nothing was proposed after it, so there was no third round.
16	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
17	detection of early Parkinson's Disease using multiple characteristics of
18	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
19	time and latency features from keystrokes that 217 people with and without
20	PD logged at home with the Tappy app, passes them through LDA and an
[... 536 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/44459d50-2599-47d5-949a-f6dd4a3a0c96/tool-results/bh9fqlvml.txt"
}
```

```
1	The attempt on Cui et al. (2013) is finished: of 29 claims, 7 are reproduced, 6 partially reproduced, 7 not reproduced and 9 blocked. Both notebooks ran cleanly in the locked environment, `check` reports 0 errors, and the handover is written. Nothing is committed.
2	
3	## 1. Outcomes
4	
5	"Split" marks outcomes that change across the five random splits.
6	
7	| Claim | Outcome | Main result (paper's value in brackets) |
8	|---|---|---|
9	| methods-recordings | Partial | 84 files, 73 at 60 Hz, median 18.0 min; 18 units and all repeats absent |
10	| methods-exclusions | Blocked, data_missing | |
11	| methods-fixational-eye-movements | Blocked, data_missing | |
12	| subunit-formulation-equivalent | Reproduced | p = 0.95 |
13	| fig2h-preferred-direction | Blocked, data_missing | |
14	| fig3-example-neuron | Blocked, metadata_insufficient | |
15	| fig4a, fig4b, fig4c | Blocked, data_missing | |
16	| suppression-improves-most | Partial | 88% of units improve (86%); split between types differs |
17	| best-model-likelihood-gain | Reproduced, split | 15.2, 8.7, 7.4% (14.6, 11.9, 15.8) |
18	| fig5a-both-components-add | Partial | Both beat either alone; sizes differ |
19	| fig5b-circular-variance | Partial | NS-Sup 0.96 (0.95); the other two too low |
20	| fig5c-suppression-delayed | Not reproduced | Lags 11 and 49 ms (12.6, 25.5); reproduced with a 600 ms kernel |
[... 429 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/cui-2013-01.yaml"
}
```

```
1	schema_version: 3
2	id: cui-2013-01
3	datasets:
4	- archive: crcns
5	  id: mt-1
6	  version: unversioned
7	  doi: 10.6080/K0X63JTX
8	  relation: primary
9	paper: doi:10.1523/jneurosci.0203-13.2013
10	date: 2026-12-22
11	entry: cui-2013
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1458 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/cui-2013.yaml"
}
```

```
1	# Claims for Cui, Liu, Khawaja, Pack & Butts (2013), J Neurosci 33(42):16715-16728, on CRCNS mt-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dataset's data or
4	# files; only its description on crcns.org (paper/mt-1.data-description.txt) was read.
5	#
6	# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF), with
7	# the PDF. The paper refers to no supplement. The extraction garbles symbols ("=", "<", ">", "+/-",
8	# minus and Greek letters print as one replacement glyph); they were read from the rendered PDF
9	# pages, and quotes are cut around them. Values said to be read from a figure are approximate.
10	# Code read: none. The paper links no code and gives no data location. The dataset's description
11	# lists Matlab demonstration functions; they are files of the dataset and were not opened.
12	#
13	# Data the paper used (Methods, Electrophysiology; Visual stimuli; Data analyses).
14	# - Two adult rhesus macaques, M1 and M2 (one female, one male), fixating within 2 degrees of a
15	#   point. 102 well-isolated single units in area MT, 63 (M1) and 18 (M2) on single electrodes and
16	#   21 (M1) on a multisite linear array. 94 units kept.
17	# - Continuous optic flow, a random-dot field whose velocity field is a random combination of six
18	#   components (horizontal and vertical translation, expansion, rotation, two shears), each
19	#   low-pass filtered Gaussian noise (cutoff 2 or 5 Hz). For 84 units (M1), shown in an aperture of
20	#   8 to 20 degrees moving slowly around the receptive field; for 18 units (M2), full screen or a
[... 914 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o,p=''):
    if isinstance(o,dict):
        if any(isinstance(v,str) and v.lower() in('mt-1','crcns:mt-1') for v in o.values()): print(p,json.dumps(o,indent=1)[:4000])
        for k,v in o.items():
            if 'mt-1'==k.lower() or k.lower()=='crcns:mt-1': print(p,k,json.dumps(v,indent=1)[:4000])
            w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
grep -n -i 'mt-1\|K0X63JTX' targets/dandisets.json | head; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])
def w(o,p=''):
    if isinstance(o,dict):
        if 'mt-1' in json.dumps([v for v in o.values() if not isinstance(v,(dict,list))]): print(p,json.dumps(o,indent=1)[:3000])
        for k,v in o.items(): 
            if 'mt-1' in k: print(p,k,json.dumps(v)[:3000])
            w(v,p+'/'+k)
    elif isinstance(o,list):
        for i,v in enumerate(o): w(v,p+'/'+str(i))
w(d)
E
ls targets; grep -rln '"mt-1"\|CRCNS:mt-1\|crcns/mt-1' targets | head
git diff --stat; git log --diff-filter=A --name-only --format= -- docs/pilot-notes | grep -v '^$' | head -n 8; grep -l -i 'crcns' docs/pilot-notes/*.md | head -20
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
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
targets/crcns.json
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cat > docs/pilot-notes/cui-2013-01.md <<'E'
# cui-2013, Cui et al. 2013

Seven claims reproduced on the dataset, six partially, seven not reproduced and
nine blocked, eight for missing data and one, `fig3-example-neuron`, for
insufficient metadata, as the paper does not name the unit. Every tested claim
but `methods-recordings` rests on assumptions about the fit, and ten outcomes
are marked as sensitive to the seed, which sets the random split into fitted
and held-out segments. The first verification round agreed with all 29 outcomes
but was not blind, as the author's outcome table and summary had been left in
the notebook it was given. The second round also agreed with all 29, and
nothing was proposed after it, so there was no third round. CRCNS mt-1 is
recorded as `unversioned`. The paper, Cui, Liu, Khawaja, Pack and Butts (J
Neurosci 33(42):16715-16728), fits models of excitation with
direction-selective (DS-Sup) and non-direction-selective (NS-Sup) suppression
to the responses of 102 macaque MT units to continuous optic flow, and reports
that suppression improves the prediction for 81 of 94 units, that the two kinds
differ in tuning, delay and position, that DS-Sup is antagonistic, orthogonal or
opponent to excitation, and that models with suppression (ES) differ from the
excitation-only motion-opponency (MO) model under complex flow and decode the 3D
velocity of an object better. The claims were written from the version of
record; the paper has no supplement and links no code, and the penalty
strengths, the zero of the likelihood and the noise in the decoder are among the
details left open. The fits use 68 distinct responses of monkey M1. Suppression
improves 0.88 of the units against the paper's 0.862, but the shares with both
components, only DS-Sup and only NS-Sup (0.40, 0.24, 0.24) are outside
tolerance. The gains of the best model (15.2, 8.7 and 7.4%) match under one of
eight ways to compute the percentage. Opponent DS-Sup overlaps excitation most
(0.44 against 0.25 and 0.30) on every split. NS-Sup lies farther out than DS-Sup
(1.75 against 1.18, p = 0.0022) on two of five splits, and is not significantly
more dispersed on any. NS-Sup is nearly untuned for direction (circular variance
0.96), but the medians for excitation and DS-Sup are too low unless the other
parts of the model are refined in turn. The delays behind excitation are 11.3 ms
for DS-Sup and 73.8 ms for NS-Sup, against 12.6 and 25.5; with 40 lags no way of
taking the peak reproduces the claim on any split. Antagonistic units are 8 of
43 where the paper has 23 of 55. The two models' outputs correlate at 0.932 for
translation only and 0.607 without translation, the second just outside
tolerance, and `fig7b-dssup-drives-divergence` and the partial
`fig7c-mo-follows-translation` hold on the first split only. The ES model
predicts the correlation with flow better for 1 of 6 components. It decodes
better on all three axes only when response noise is assumed;
`fig8c-nssup-no-further-gain` is not reproduced with the sum of each kernel as
its gain and would be with its peak, and the decoding gain is largest for the
opponent units, where the paper finds none, though there are only 4 antagonistic
ones. The loss of accuracy off centre reproduces but is close to built in. The
claims on random-dot tuning and on the repeated 5-s segment, among them the
explained variance of Figure 4A, could not be tested. Round 1 found that latency
was timed on the positive lobe of kernels whose main lobe can be negative, that
the fit can miss NS-Sup when antagonistic DS-Sup is present, and that many
outcomes change with the split; in reply latency was taken at the largest lobe
and a notebook of checks was added, in which the model with both components is
selected in 1 of 8 such simulated responses, so `fig6a-antagonistic-with-nssup`
is weak evidence against the paper. Round 2 found decoding numbers and
statements that the outputs contradicted, which were corrected, and that the
size of the errors does not support the summed gain, which the record now says.
An early full run was cut off by the tool's one-hour limit, as the notebooks
loaded numpy before the thread limits were set; the final run of the first
version took 55 minutes, and the three notebooks took 42, 33 and 45 min in the
second revision. A few sentences were corrected after that run, with no change
of code.

The 21 multisite files, Cell64 to Cell84, hold only five distinct responses, as
the files of a recording are identical (7, 1, 5, 5 and 3 files) and nothing says
which channel is the unit each file stands for, so 16 of the 84 units cannot be
analysed (critical). In Cell6 the spike times in `spkt` are on another clock than
the stimulus, which starts 57,504 frames (960.3 s) into them; the correlation
with `spkbinned` is 0.03 without the offset and 0.999 with it, and `spkbinned`
is aligned (critical). Cell33 and Cell34, given as two units, hold the same
3,903 spikes after their stimuli end (critical). The dataset holds 84 of the
paper's 102 units: the 18 units of monkey M2, the repeats of the 5-s segment for
20 units and the random-dot direction, speed and size tuning are absent, and no
field says which units had repeats (major). Cell77 and its copies Cell78 to
Cell81 are not one well isolated unit, with 215,916 spikes in 18 minutes and 17%
of the intervals at 1 ms or less (major). `GetVelField.m`, the script that
rebuilds the stimulus, flips the grid from top to bottom but not the vertical
velocity, so in its output a pure expansion becomes a shear (major). The minor
findings are that eye position is at 60 or 75 Hz where the Methods give 500 Hz,
so microsaccades cannot be detected; that `spkbinned` and `eyeloc` have one
sample per stimulus frame, where the description says 25-ms bins; that Cells 6,
11, 13, 14 and 15 show one stimulus block twice; that `opticflows` has no stated
unit, and the low translation in Cell16 to Cell25 (SD 0.7 deg/s) is unexplained;
and that in 18 files 11 to 70% of the spikes come after the stimulus ends. In
the paper, the described components of the MO model give 278 parameters where the
Methods say 307, and the Discussion says that most cells have both suppressive
components where the Results give 33 of 94. Eight questions are put to the
paper's authors: the penalty strengths, the zero and reference of the likelihood
percentages, the function of Eq. 4, the range of the temporal kernel, the
measures and group boundaries of Figure 5, the simulated flow of Figure 7, the
noise and testing of the Figure 8 decoder, and whether kernels or speed tunings
were bounded in sign.

The author's points on the protocol: the handover removes only the result cells
and the summary, so the discussion in `fit_readings.ipynb`, some notes and the
printed outcome labels still showed the author's conclusions; some criteria
accept a match under any reading while the protocol says to adopt the
best-supported one, and each claim's criterion was followed with the first
reading's values given too; many claims share the same fits, and the seed of
`suppression-improves-most` was used for all of them; the criterion of
`fig5f-group-counts` asks for random picks among multisite units where the files
allow only one per recording; the entry's hash covers the README, so editing it
forces a full re-run, which the protocol does not say; and the fouke-2025
example uses bold labels, which the author's instructions exclude.
E
cat > summaries/cui-2013-01.md <<'E'
The paper's main findings on suppression in area MT held up only in part in this data. Adding suppression improved the predicted response of 88% of units, and models with suppression decoded simulated 3D object motion better, though only with assumed response noise. Opponent suppression overlapped excitation, and models with and without suppression diverged under complex optic flow, slightly more than reported. The reported suppression delays, the predominance of antagonistic suppression and better prediction of responses to individual flow components did not reproduce; the paper leaves key fitting details open, and the data hold only 68 distinct responses. The gain in explained variance could not be tested because the repeated stimulus segments are not in the dataset.
E
wc -w summaries/cui-2013-01.md docs/pilot-notes/cui-2013-01.md; grep -n -i 'rather\|—\|\*\*' summaries/cui-2013-01.md docs/pilot-notes/cui-2013-01.md; awk 'length>82' docs/pilot-notes/cui-2013-01.md; git status --short docs summaries attempts claims entries
```

```
117 summaries/cui-2013-01.md
1254 docs/pilot-notes/cui-2013-01.md
1371 total
?? docs/pilot-notes/cui-2013-01.md
?? summaries/cui-2013-01.md
```

**Agent**

I wrote the notes and the summary as two new files, and changed nothing else. `targets/dandisets.json` has no entry for CRCNS mt-1, so there was no `catalystneuro` field to read, and I left out the sentence about conversion. I also left out the paper's title, because none of the named sources I read gives it.

**`docs/pilot-notes/cui-2013-01.md`**

# cui-2013, Cui et al. 2013

Seven claims reproduced on the dataset, six partially, seven not reproduced and
nine blocked, eight for missing data and one, `fig3-example-neuron`, for
insufficient metadata, as the paper does not name the unit. Every tested claim
but `methods-recordings` rests on assumptions about the fit, and ten outcomes
are marked as sensitive to the seed, which sets the random split into fitted
and held-out segments. The first verification round agreed with all 29 outcomes
but was not blind, as the author's outcome table and summary had been left in
the notebook it was given. The second round also agreed with all 29, and
nothing was proposed after it, so there was no third round. CRCNS mt-1 is
recorded as `unversioned`. The paper, Cui, Liu, Khawaja, Pack and Butts (J
Neurosci 33(42):16715-16728), fits models of excitation with
direction-selective (DS-Sup) and non-direction-selective (NS-Sup) suppression
to the responses of 102 macaque MT units to continuous optic flow, and reports
that suppression improves the prediction for 81 of 94 units, that the two kinds
differ in tuning, delay and position, that DS-Sup is antagonistic, orthogonal or
opponent to excitation, and that models with suppression (ES) differ from the
excitation-only motion-opponency (MO) model under complex flow and decode the 3D
velocity of an object better. The claims were written from the version of
record; the paper has no supplement and links no code, and the penalty
strengths, the zero of the likelihood and the noise in the decoder are among the
details left open. The fits use 68 distinct responses of monkey M1. Suppression
improves 0.88 of the units against the paper's 0.862, but the shares with both
components, only DS-Sup and only NS-Sup (0.40, 0.24, 0.24) are outside
tolerance. The gains of the best model (15.2, 8.7 and 7.4%) match under one of
eight ways to compute the percentage. Opponent DS-Sup overlaps excitation most
(0.44 against 0.25 and 0.30) on every split. NS-Sup lies farther out than DS-Sup
(1.75 against 1.18, p = 0.0022) on two of five splits, and is not significantly
more dispersed on any. NS-Sup is nearly untuned for direction (circular variance
0.96), but the medians for excitation and DS-Sup are too low unless the other
parts of the model are refined in turn. The delays behind excitation are 11.3 ms
for DS-Sup and 73.8 ms for NS-Sup, against 12.6 and 25.5; with 40 lags no way of
taking the peak reproduces the claim on any split. Antagonistic units are 8 of
43 where the paper has 23 of 55. The two models' outputs correlate at 0.932 for
translation only and 0.607 without translation, the second just outside
tolerance, and `fig7b-dssup-drives-divergence` and the partial
`fig7c-mo-follows-translation` hold on the first split only. The ES model
predicts the correlation with flow better for 1 of 6 components. It decodes
better on all three axes only when response noise is assumed;
`fig8c-nssup-no-further-gain` is not reproduced with the sum of each kernel as
its gain and would be with its peak, and the decoding gain is largest for the
opponent units, where the paper finds none, though there are only 4 antagonistic
ones. The loss of accuracy off centre reproduces but is close to built in. The
claims on random-dot tuning and on the repeated 5-s segment, among them the
explained variance of Figure 4A, could not be tested. Round 1 found that latency
was timed on the positive lobe of kernels whose main lobe can be negative, that
the fit can miss NS-Sup when antagonistic DS-Sup is present, and that many
outcomes change with the split; in reply latency was taken at the largest lobe
and a notebook of checks was added, in which the model with both components is
selected in 1 of 8 such simulated responses, so `fig6a-antagonistic-with-nssup`
is weak evidence against the paper. Round 2 found decoding numbers and
statements that the outputs contradicted, which were corrected, and that the
size of the errors does not support the summed gain, which the record now says.
An early full run was cut off by the tool's one-hour limit, as the notebooks
loaded numpy before the thread limits were set; the final run of the first
version took 55 minutes, and the three notebooks took 42, 33 and 45 min in the
second revision. A few sentences were corrected after that run, with no change
of code.

The 21 multisite files, Cell64 to Cell84, hold only five distinct responses, as
the files of a recording are identical (7, 1, 5, 5 and 3 files) and nothing says
which channel is the unit each file stands for, so 16 of the 84 units cannot be
analysed (critical). In Cell6 the spike times in `spkt` are on another clock than
the stimulus, which starts 57,504 frames (960.3 s) into them; the correlation
with `spkbinned` is 0.03 without the offset and 0.999 with it, and `spkbinned`
is aligned (critical). Cell33 and Cell34, given as two units, hold the same
3,903 spikes after their stimuli end (critical). The dataset holds 84 of the
paper's 102 units: the 18 units of monkey M2, the repeats of the 5-s segment for
20 units and the random-dot direction, speed and size tuning are absent, and no
field says which units had repeats (major). Cell77 and its copies Cell78 to
Cell81 are not one well isolated unit, with 215,916 spikes in 18 minutes and 17%
of the intervals at 1 ms or less (major). `GetVelField.m`, the script that
rebuilds the stimulus, flips the grid from top to bottom but not the vertical
velocity, so in its output a pure expansion becomes a shear (major). The minor
findings are that eye position is at 60 or 75 Hz where the Methods give 500 Hz,
so microsaccades cannot be detected; that `spkbinned` and `eyeloc` have one
sample per stimulus frame, where the description says 25-ms bins; that Cells 6,
11, 13, 14 and 15 show one stimulus block twice; that `opticflows` has no stated
unit, and the low translation in Cell16 to Cell25 (SD 0.7 deg/s) is unexplained;
and that in 18 files 11 to 70% of the spikes come after the stimulus ends. In
the paper, the described components of the MO model give 278 parameters where the
Methods say 307, and the Discussion says that most cells have both suppressive
components where the Results give 33 of 94. Eight questions are put to the
paper's authors: the penalty strengths, the zero and reference of the likelihood
percentages, the function of Eq. 4, the range of the temporal kernel, the
measures and group boundaries of Figure 5, the simulated flow of Figure 7, the
noise and testing of the Figure 8 decoder, and whether kernels or speed tunings
were bounded in sign.

The author's points on the protocol: the handover removes only the result cells
and the summary, so the discussion in `fit_readings.ipynb`, some notes and the
printed outcome labels still showed the author's conclusions; some criteria
accept a match under any reading while the protocol says to adopt the
best-supported one, and each claim's criterion was followed with the first
reading's values given too; many claims share the same fits, and the seed of
`suppression-improves-most` was used for all of them; the criterion of
`fig5f-group-counts` asks for random picks among multisite units where the files
allow only one per recording; the entry's hash covers the README, so editing it
forces a full re-run, which the protocol does not say; and the fouke-2025
example uses bold labels, which the author's instructions exclude.

**`summaries/cui-2013-01.md`**

The paper's main findings on suppression in area MT held up only in part in this data. Adding suppression improved the predicted response of 88% of units, and models with suppression decoded simulated 3D object motion better, though only with assumed response noise. Opponent suppression overlapped excitation, and models with and without suppression diverged under complex optic flow, slightly more than reported. The reported suppression delays, the predominance of antagonistic suppression and better prediction of responses to individual flow components did not reproduce; the paper leaves key fitting details open, and the data hold only 68 distinct responses. The gain in explained variance could not be tested because the repeated stimulus segments are not in the dataset.

## End of run

12 turns, 1 minutes, $1.19 at API prices, result: success.
