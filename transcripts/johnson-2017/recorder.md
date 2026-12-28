# johnson-2017 · recorder · run 48036655294

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py johnson-2017; ls transcripts/johnson-2017/; cat attempts/johnson-2017-01.yaml
```

```
<persisted-output>
Output too large (81.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ba514d3-8fc7-44f2-a32a-aa07fb301327/tool-results/bbfbf4j4b.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [CRCNS:pfc-5](http://crcns.org/data-sets/pfc/pfc-5/about-pfc-5) | [Johnson et al. 2017](https://doi.org/10.1016/j.cub.2017.05.046) | 11 | 3 | 7 | 1 | [`johnson-2017`](entries/johnson-2017) |
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
[... 53 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ba514d3-8fc7-44f2-a32a-aa07fb301327/tool-results/bbfbf4j4b.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/alasfour-2024-01.md
3	docs/pilot-notes/allen-2026-01.md
4	docs/pilot-notes/alonso-2020-01.md
5	docs/pilot-notes/alvarez-estevez-2022-01.md
6	| [CRCNS:pfc-5](http://crcns.org/data-sets/pfc/pfc-5/about-pfc-5) | [Johnson et al. 2017](https://doi.org/10.1016/j.cub.2017.05.046) | 11 | 3 | 7 | 1 | [`johnson-2017`](entries/johnson-2017) |
7	answer-report.md
8	answer.md
9	author-answers-report.md
10	author-answers.md
11	author-report.md
12	author-revise-1-report.md
13	author-revise-1.md
14	author-revise-2-report.md
15	author-revise-2.md
16	author-revise-3-report.md
17	author-revise-3.md
18	author.md
19	claims-check-report.md
20	claims-check.md
[... 690 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ba514d3-8fc7-44f2-a32a-aa07fb301327/tool-results/bbfbf4j4b.txt",
 "offset": 711
}
```

```
711	      partially_reproduced is not taken, and the disagreement is recorded here. Codings B and S1 are now
712	      shown; both give a condition effect (p = 0.022 and 0.004 with hemifield 0/1).
713	  - claim: erp-lesioned-maintenance
714	    agrees: true
715	    outcome: reproduced
716	    reason: 'Cell 27, coding A: a negative cluster (p = 0.006) holds F5-F7-FC5-FT7-C3-C5-T7 with opposite
717	      signs (controls -0.33, patients 0.52). A positive cluster (p = 0.014) holds P6-P8-P10-PO8 with patients
718	      lower. Both fall at 750-890 ms. Under coding B nothing passes (p = 0.070). This depends on the segment
719	      clock (problem 1: no posterior evoked response between 0 and 400 ms, first significant point at
720	      656 ms; if the segment starts about 550 ms before the stimulus, the clusters fall in encoding, not
721	      maintenance).'
722	    response: 'Added the clock checks the verifier asked for: the trial tables'' epoch columns (fixed
723	      offsets, 1900 ms and 1400 ms plus the jitter), the patients'' lateralised posterior ERP by hemifield
724	      (no point passes; largest |t| 2.60 against 4.14) and single-trial decoding of the hemifield (no
725	      100 ms window significant in either task segment). The clock could not be established from the data;
726	      this is stated in the notebook, the notes, a deviation and a finding. Coding S1 is now run (smallest
727	      p 0.808). Outcome unchanged, resting on the hemifield coding and on the Methods'' definition of
728	      the segments.'
729	  - claim: erp-processing-interaction
730	    agrees: true
[... 394 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; echo ===; head -5 docs/pilot-notes/knierim-2000-02.md; ls summaries | head; python -c "
import json;d=json.load(open('targets/dandisets.json'))
it = d if isinstance(d,list) else d.get('dandisets', d)
import sys
s=json.dumps(d)
" ; grep -n "pfc-5" -A15 targets/dandisets.json | head -40
```

```
<persisted-output>
Output too large (35KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ba514d3-8fc7-44f2-a32a-aa07fb301327/tool-results/bjrz608cv.txt

Preview (first 2KB):
=== adams-2017-01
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
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ba514d3-8fc7-44f2-a32a-aa07fb301327/tool-results/bjrz608cv.txt"
}
```

```
1	=== adams-2017-01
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
[... 486 more lines not kept]
```

**Agent**

I've read the five most recent notes and the attempt record. Next: the dataset entry, the claims file and the reports.

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'))
items = d if isinstance(d,list) else list(d.values()) if isinstance(d,dict) else d
def walk(x):
  if isinstance(x,dict):
    if 'pfc-5' in json.dumps(x) and len(json.dumps(x))<3000: print(json.dumps(x,indent=1)); return True
    for v in x.values():
      if walk(v): return True
  elif isinstance(x,list):
    for v in x:
      if walk(v): return True
walk(d)"; cat summaries/adams-2017-01.md summaries/alonso-2020-01.md; wc -l claims/johnson-2017.yaml transcripts/johnson-2017/*report.md
```

```
The paper's main finding, near-perfect detection of early Parkinson's disease from keystroke timing, did not hold up in this data. On the 53 Tappy participants the classifier was at chance with pre-processing kept inside the cross-validation folds, and its best accuracy, 83%, came only when test participants entered the fitting; the paper does not say how it evaluated the model. On the neuroQWERTY test set no reading came near the reported AUC of 0.97, though the paper's subset could not be formed without medication records. The cohort counts reproduced, and the tests on predicted probabilities matched only because they group participants by those predictions. Minor claims on latency features, LDA, weighting and short typing samples did not reproduce.
In simulations of the deposited models, the paper's central result held in part: frequency rose with temperature as stated and 36 of 38 models stayed triphasic, but duty cycles and phases did not stay approximately constant in example models. The shift from A to KCa current at burst end, hysteresis on temperature ramps and a model's need for KCa only at high temperature reproduced. The reorganized currentscapes, the high-temperature crash with PD silenced, and quiescence at both temperatures after removing H did not, in tests resting on a spike threshold and burst bounds the paper does not give. Slow time scales in crashed networks could not be tested, as three of their five models are not in the deposit.
  664 claims/johnson-2017.yaml
    6 transcripts/johnson-2017/answer-report.md
   20 transcripts/johnson-2017/author-answers-report.md
   76 transcripts/johnson-2017/author-report.md
   24 transcripts/johnson-2017/author-revise-1-report.md
   25 transcripts/johnson-2017/author-revise-2-report.md
   11 transcripts/johnson-2017/author-revise-3-report.md
   17 transcripts/johnson-2017/claims-check-report.md
   40 transcripts/johnson-2017/claims-report.md
   58 transcripts/johnson-2017/verifier-1-report.md
   60 transcrip
[... 2 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "pfc-5|pfc5",
 "path": "targets/dandisets.json",
 "output_mode": "content",
 "-C": 12
}
```

```
No matches found
```

**Agent calls Bash**

```bash
cd transcripts/johnson-2017; for f in author-report.md author-answers-report.md answer-report.md author-revise-1-report.md author-revise-2-report.md author-revise-3-report.md verifier-1-report.md verifier-2-report.md verifier-3-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (41.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ba514d3-8fc7-44f2-a32a-aa07fb301327/tool-results/bsz0c28x3.txt

Preview (first 2KB):
=== author-report.md
I've finished steps 1 to 6 for `entries/johnson-2017` on CRCNS pfc-5. All 22 claims were tested and none is blocked: 10 reproduced, 4 partially reproduced, 8 not reproduced. `entry.py all` passes (0 errors, notebook ran in 27 min) and the handover is built in `executed/johnson-2017/handover/`. Nothing is committed.

**1. Outcomes** ("assumed" means the outcome rests on a choice the paper leaves open)

| claim | outcome | assumed |
|---|---|---|
| cohort-and-trials | reproduced: 187.3 trials; lesioned hemifield 94.4 ± 21.1 [55–119]; intact 93.0 ± 22.1 [51–120] | |
| demographics-matched | reproduced | |
| patient-factors-no-effect | reproduced (smallest p = 0.106) | |
| table-s1-patient-accuracy | partially reproduced: 20 of 28 values within 0.02 | |
| accuracy-patients-impaired | partially reproduced: linear model p = 7.6e-4; F not 16.77 under any reading | yes |
| patients-above-chance | reproduced: t = 14.13 | |
| accuracy-no-hemifield-condition-effect | reproduced (linear model) | yes |
| erp-lesioned-maintenance | reproduced: p = 0.006 anterior, p = 0.014 over P6/P8/P10/PO8 | yes |
| erp-processing-interaction | not reproduced (p = 0.294) | |
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6ba514d3-8fc7-44f2-a32a-aa07fb301327/tool-results/bsz0c28x3.txt"
}
```

```
1	=== author-report.md
2	I've finished steps 1 to 6 for `entries/johnson-2017` on CRCNS pfc-5. All 22 claims were tested and none is blocked: 10 reproduced, 4 partially reproduced, 8 not reproduced. `entry.py all` passes (0 errors, notebook ran in 27 min) and the handover is built in `executed/johnson-2017/handover/`. Nothing is committed.
3	
4	**1. Outcomes** ("assumed" means the outcome rests on a choice the paper leaves open)
5	
6	| claim | outcome | assumed |
7	|---|---|---|
8	| cohort-and-trials | reproduced: 187.3 trials; lesioned hemifield 94.4 ± 21.1 [55–119]; intact 93.0 ± 22.1 [51–120] | |
9	| demographics-matched | reproduced | |
10	| patient-factors-no-effect | reproduced (smallest p = 0.106) | |
11	| table-s1-patient-accuracy | partially reproduced: 20 of 28 values within 0.02 | |
12	| accuracy-patients-impaired | partially reproduced: linear model p = 7.6e-4; F not 16.77 under any reading | yes |
13	| patients-above-chance | reproduced: t = 14.13 | |
14	| accuracy-no-hemifield-condition-effect | reproduced (linear model) | yes |
15	| erp-lesioned-maintenance | reproduced: p = 0.006 anterior, p = 0.014 over P6/P8/P10/PO8 | yes |
16	| erp-processing-interaction | not reproduced (p = 0.294) | |
17	| erp-intact-none | reproduced | |
18	| baseline-spectral-interaction | reproduced: p = 0.004 over AF3/F3/F5 | |
19	| baseline-no-group-effect | partially reproduced: no cluster, but 476 points with uncorrected p < 0.05 | |
20	| power-anterior-theta-controls | reproduced: maximum Z 3.74 in processing | yes |
[... 307 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "johnson\|pfc\|K0ZC811B" targets/dandisets.json | head; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d), len(d)); x=d if isinstance(d,list) else list(d.items())[:1]; print(json.dumps(x[0] if isinstance(d,list) else x, indent=1)[:1500])"
```

```
883:   "name": "Polymer probe recordings from hippocampus (LFP), OFC, NAc, and mPFC",
2374:   "name": "Novel-familiar-novel WTrack (CA1-PFC)",
8537:   "name": "'Theta-paced stimulation of the thalamic nucleus reuniens entrains mPFC-HPC oscillations and facilitates the acquisition of extinction memories' data",
8553:     "title": "Theta-paced stimulation of the thalamic nucleus reuniens entrains mPFC-HPC oscillations and facilitates the acquisition of extinction memories",
<class 'dict'> 5
[
 [
  "schema_version",
  1
 ]
]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'));print(list(d.keys())); [print(k, type(v), len(v) if hasattr(v,'__len__') else v) for k,v in d.items()]"; grep -n -i "crcns" targets/dandisets.json | head -5; ls targets
```

```
['schema_version', 'generated', 'source', 'counts', 'targets']
schema_version <class 'int'> 1
generated <class 'str'> 25
source <class 'str'> 32
counts <class 'dict'> 5
targets <class 'list'> 304
contributors.yaml
crcns.json
dandisets.json
description_papers.yaml
dryad.json
ebrains.json
figshare.json
openneuro.json
osf.json
physionet.json
pilot.yaml
reuse.yaml
reuse_datasets.json
sparc.json
[... 1 more lines not kept]
```

**Agent**

The dataset isn't in `targets/dandisets.json`; it's a CRCNS dataset, so I'll check `targets/crcns.json`.

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/crcns.json'))
for t in d['targets']:
  if 'pfc-5' in json.dumps(t): print(json.dumps(t,indent=1))"
```

```
{
 "id": "pfc-5",
 "name": "64-channel human scalp EEG from 14 unilateral PFC patients and 20 healthy controls performing a lateralized visuospatial working memory task.",
 "url": "http://crcns.org/data-sets/pfc/pfc-5/about-pfc-5",
 "doi": "10.6080/K0ZC811B",
 "published_version": null,
 "asset_count": 69,
 "size_gb": 20.47,
 "data_standards": [
  "compressed archives"
 ],
 "species": [
  "Human"
 ],
 "approaches": [
  "electroencephalography"
 ],
 "papers": [
  {
   "doi": "10.1016/j.cub.2017.05.046",
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -40 claims/johnson-2017.yaml; grep -n -E "^\s*- id:|^\s+(source|location|figure|where|statement):" claims/johnson-2017.yaml | head -120
```

```
# Claims for Johnson, Dewar, Solbakk, Endestad, Meling & Knight (2017), Current Biology 27,
# 1829-1835, "Bidirectional Frontoparietal Oscillatory Systems Support Working Memory",
# doi:10.1016/j.cub.2017.05.046, on CRCNS data set pfc-5 (doi:10.6080/K0ZC811B).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-09,
# protocol as stated in docs/protocol.md (Reader), version pilot-14.
#
# Text read: the version of record with its supplemental information, as supplied under paper/
# (PDF extracted to text): main text (Results, Discussion), figure legends 1 to 4, STAR Methods
# (pages e1 to e4), and the supplement (legends of Figures S1 to S4, Tables S1 to S3, read from
# the text). The PDF could not be rendered in this run, so the figures themselves were not read:
# the channel list of the Figure 2 cluster (the PFC region of interest of the PSI analysis) and
# the time courses of Figures 2 to 4 are known only from the text and legends. The extraction
# garbles symbols: "3" stands for the multiplication sign, "/" for an arrow, "%" for less than
# or equal, "R" for greater than or equal, "jZj" for |Z|, and a replacement character for the
# minus sign in exponents. Quotes keep the extracted characters. The CRCNS data descriptor
# (paper/pfc-5.data-description.txt) was read only to know what the data set holds; no claim or
# method comes from it.
#
# Code. The paper's Key Resources Table and Data and Software Availability say the custom MATLAB
# code is deposited with the data at CRCNS (http://crcns.org). By the data descriptor it is the
[... 86 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/johnson-2017.yaml",
 "offset": 40,
 "limit": 64
}
```

```
40	# removal, ICA, channel interpolation, manual trial rejection (on average 187 trials per
41	# subject kept). Then the surface Laplacian, swapping of channels across the midline for the 7
42	# right-lesioned patients and 10 randomly chosen controls, so that the lesion is on the left, and
43	# three segments per trial: pretrial baseline (550 to 50 ms before the start screen), encoding
44	# and maintenance (1500 ms from first stimulus onset; the second stimulus ends at 400 ms), and
45	# active processing (900 ms from the offset of the test prompt). Measured variables: accuracy,
46	# ERPs, baseline power spectra, task-induced power, and phase slope index (PSI) between channels.
47	# "Lesioned visual hemifield" trials are those whose stimuli went to the hemifield contralateral
48	# to the lesion (Table S1 note).
49	#
50	# Methods shared by the EEG claims below, from STAR Methods (Spectral Decomposition; Phase Slope
51	# Index; Statistical Bootstrapping; Cluster-Based Permutation Testing), fixed for every criterion
52	# that cites "the shared methods":
53	# - Correct trials only, except the baseline spectra (all trials). Each visual hemifield is
54	#   analysed separately.
55	# - Power, per subject: time-frequency representations at each frequency 1 to 40 Hz with a
56	#   Hanning-tapered window of 3 cycles (3/f), 10 ms steps, segments zero-padded to 7500 ms. The
57	#   baseline power of all correct trials and time points is pooled per channel and frequency;
58	#   r values are drawn and averaged (r = the subject's trial count), 1000 times; the mean task
59	#   power is Z scored on that distribution.
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml;d=yaml.safe_load(open('claims/johnson-2017.yaml'))
for c in d['claims']: print(c['id'],'|',c['statement'].replace(chr(10),' '))"
```

```
cohort-and-trials | The study has 14 unilateral PFC patients and 20 age- and education-matched controls; after cleaning, subjects kept on average 187 trials, 94 +- 21 (55 to 119) in the lesioned and 93 +- 22 (51 to 120) in the intact visual hemifield.
demographics-matched | Controls do not differ from patients in age or education, nor in variance.
patient-factors-no-effect | In patients, no lesion or demographic factor (lesion hemisphere, etiology, size, years since lesion, age, gender, education, IQ) nor visual hemifield or condition has a significant effect on accuracy, which permits pooling the patients into one group.
table-s1-patient-accuracy | Each patient's accuracy in the lesioned and intact visual hemifield is as Table S1 lists, from 0.65 to 0.98.
accuracy-patients-impaired | PFC patients are less accurate than controls (mean +- SD 0.87 +- 0.08 against 0.95 +- 0.03), a group effect with p < 7 x 10^-5 in the mixed-effects model with group as the only fixed effect.
patients-above-chance | Despite the impairment, patients perform well above the 0.5 chance rate.
accuracy-no-hemifield-condition-effect | Accuracy does not differ between visual hemifield presentations or between conditions.
erp-lesioned-maintenance | For stimuli presented to the lesioned visual hemifield, patients show attenuated positive ERPs in posterior channels and reversed-polarity signals in lesioned-hemisphere anterior channels early in maintenance.
erp-processing-interaction | At active processing, for lesioned-hemifield stimuli, ERPs show a group by hemisphere interaction without a group main effect; patients have enhanced signal in lesioned-hemisphere anterior channels 100 ms after the test prompt, relative to the intact homologs.
erp-intact-none | None of the ERP group effects is seen when stimuli are presented to the intact visual hemifield.
baseline-spectral-interaction | In the pretrial baseline, patients have higher raw power between 6 and 18 Hz in lesioned-hemisphere anterior chann
[... 11 more lines not kept]
```

**Agent**

I have everything I need. Writing both files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/johnson-2017-01.md",
 "content": "# johnson-2017, Johnson et al. 2017\n\nEleven claims reproduced, three partially, seven not reproduced and one,\n`power-anterior-theta-controls`, blocked for another reason: the deposited\nsegments have no buffers, so no valid 2 to 7 Hz Z against the baseline can be\nformed. Six outcomes rest on an assumption: `erp-lesioned-maintenance`,\n`erp-intact-none` and `power-lowtheta-interaction` on the descriptor's\nhemifield coding (coding A), the first also on the Methods' segment clock and\nthe third also on padded windows and the 3 to 4 Hz band mean;\n`accuracy-no-hemifield-condition-effect` on fitglme being given the data's raw\ncodes; `psi-alphabeta-bottomup` on Nolte's PSI; and\n`psi-alphabeta-no-group-effect` on Nolte's PSI and the claims file's clustering\nreadings. The first verification round agreed with 18 of the 22 outcomes; the\nauthor took its reproduced for `accuracy-patients-impaired`, its blocked for\n`power-anterior-theta-controls` and its reproduced for\n`psi-alphabeta-no-group-effect`, and moved\n`accuracy-no-hemifield-condition-effect` from reproduced to not reproduced\nwhere the verifier had given partially reproduced, as that criterion has no\npartial level. The second round agreed with 21 and held that claim reproduced\non the paper's test with the data's codes; the author proposed that change,\nand a third round reviewed that one claim and agreed. CRCNS data sets are not\nversioned, and the files under `pfc-5/live/` are pinned by the MD5 sums the\nnotebook prints. The paper, Johnson, Dewar, Solbakk, Endestad, Meling and\nKnight, \"Bidirectional Frontoparietal Oscillatory Systems Support Working\nMemory\" (Current Biology 27, 1829-1835), records 64-channel scalp EEG from 14\npatients with unilateral lateral PFC lesions and 20 controls in a lateralised\nvisuospatial working memory task, and reports that patients are less accurate,\nthat their ERPs and low-theta (3 to 4 Hz) power differ over the lesioned\nhemisphere, and, with the phase slope index (PSI), that delta-theta flow runs\nfrom parieto-occipital cortex to PFC at encoding and from PFC back in controls\nbut not in patients during maintenance and active processing, while alpha-beta\nflow runs bottom-up throughout, unaffected by the lesions. The claims were\nwritten from the version of record and its supplement, whose figures could not\nbe rendered; the paper's MATLAB code is deposited with the data, and seven\ndetails are left open (O1 to O7). The cohort, the trial counts (187.3 per\nsubject, to the trial under coding A), the demographics, the patient factors\nand above-chance accuracy reproduce. The impairment reproduces in the binomial\nlogit model (F(1,202) = 25.83, p = 8.5e-7), though not with the paper's F of\n16.77, and Table S1 matches in 20 of 28 values, only under a coding that\ncontradicts the paper's own note. The ERP maintenance clusters (p = 0.006 and\n0.014), the intact-hemifield nulls and the baseline interaction (p = 0.004, the\npaper's value) reproduce under coding A; the processing ERP interaction does\nnot (smallest p = 0.294). Low-theta power at processing gives p = 0.040 in the\nlesioned hemifield and 0.134 in the intact one, and the posterior alpha-beta\ndecreases do not appear. With Nolte's PSI, the only reading whose Z is close to\ncalibrated, no delta-theta claim reproduces and the alpha-beta Z never passes\n-1.96; the literal code of psianalysis.m meets the alpha-beta criterion (median\nabout -23), but its sign does not follow which channel leads. Round 1 found\nthat the data argue against the segment clock (no posterior response before\n656 ms), that only Nolte's PSI is calibrated, that padded windows bias\nlow-frequency Z upward, that the per-seed PSI test is uncorrected across seeds,\nthat the accuracy model's raw codes make condition a simple effect, and that\nthe 0.60 PSI scripts were not read; in reply clock checks, a PSI calibration, a\nmeasure of the padding bias and the missing codings and variants were added,\nand four outcomes changed. Round 2 found sentences the outputs did not support,\non which patients match Table S1, ctrl08's trial table and the PSI Z spread,\nwhich were corrected, and asked that the clock be marked as an assumption for\n`erp-lesioned-maintenance`, which it now is. No question was put to a reader,\nand the answer runs changed nothing. The author's clean run took 27.3 min, with\npeak memory 3.4 GB, as each run streams about 20 GB, and the revisions ran in\n36.5, 29 and 36 min. The first full development pass failed after 18 min on the\ntwo-block subjects, the full binomial accuracy model did not converge, and an\nattempt to locate the derived trials in the raw .bdf recordings to settle the\nclock was stopped without a reliable match.\n\npsianalysis.m computes the cross-spectrum without a complex conjugate, in both\ndeposited versions, so its normalised cross-spectrum depends on channel A only\nthrough its sign and is not the phase slope index of Nolte et al. (2008) that\nthe Methods cite; run as written (or with the conjugate) its Z has an sd of 33\nto 104 on white noise and on trial-shuffled surrogates (36 to 106 on the\ndata), with 79 to 94% of pairs beyond 1.96, and this literal code reproduces\nthe paper's alpha-beta PSI pattern. psianalysis_ver_0_60.m, the PSI code\ndeposited at publication, has no loop over time and cannot produce the PSI time\ncourses of Figures 3 and 4. The deposited segments are 500, 1500 and 900 ms\nlong with no buffers, so FieldTrip's 3/f windows give no baseline power below\n7 Hz, no 3 to 4 Hz power in processing and no delta-theta PSI in any segment;\nwhether the analyses ran on longer segments or let windows run into the zero\npadding is the one question put to the paper's authors. Whether the segments\nshare the trial tables' clock could not be established: the stimulus hemifield\ncannot be decoded from either task segment (mean AUC 0.486 to 0.534), nor the\nprevious or next trial's, the posterior ERP departs from zero only at 656 ms,\nand the pretrial segment, before the start screen, decodes the hemifield\nslightly above chance (mean AUC 0.534 to 0.554). The descriptor calls\ntrialinfo column 3 the intact (1) and lesioned (2) hemifield, but it equals the\ntrial table's left/right column in every trial of every subject, and the docs\nsummary file, whose patient values are Table S1's, gives the lesioned-hemifield\naccuracy as that of hemifield 1 in 9 of 14 patients, against the paper's note;\nthe ERP and baseline results reproduce under the descriptor's coding and not\nunder the left/right one. The processing segment holds the trials in another\norder than the other segments in all 34 subjects, which the descriptor does not\nsay, and erp_compute.m and tfr_compute.m select its trials with the encoding\nsegment's indices, so they average processing trials of the wrong accuracy and\nhemifield; with the code's selection the processing ERP gives a group main\neffect (p = 0.036) that the matched trials do not (p = 0.636). The per-seed PSI\ntest of psi_stat_group.m tests each of the 64 seeds with no correction across\nseeds and finds at least one significant cluster in 38 of 40 tests with the\ngroup labels shuffled. The channel order differs in 13 subjects, where an\ninterpolated channel is moved to the end; six subjects recorded in two blocks\nhave trial tables whose trial numbers overlap, so derived trials can be linked\nonly by trial number with response time (6369 of 6369), and for pfc10 to pfc13\nthe docs summary and Table S1 accuracies do not match the two tables\n(differences up to 0.098); which 10 controls were swapped across the midline is\nnot recorded; the pretrial fsample field reads 255.64 Hz in 33 subjects; and\nthe descriptor gives 6 male patients where the docs summary file and the paper\ngive 5. In the paper, the accuracy model on numeric codes tests each main\neffect where the other code is 0; with centred predictors condition differs\n(linear F(1,200) = 7.55, p = 0.007; binomial logit F = 50.46, p < 0.001), the\nsubject means being 0.879, 0.956 and 0.922 in the identity, spatial and\ntemporal conditions.\n\nThe author's points on the protocol: `entry.py lock` writes `python: \"3.13\"`\ninto `entry.yaml`, which the entry schema rejects, and the line was deleted;\narchives.md covers zips only, while pfc-5 is tar.gz, so each file was streamed\nwith urllib; there is no rule for code that is wrong, as opposed to code that\ndisagrees with the Methods, and Methods first was applied with the literal code\nas a variant; absence claims are to be judged on the paper's test, but that\ntest's clustering was itself open; it does not say which wins when an expected\nvalue fails but the criterion's condition passes; the suggested clock check\nassumes trial-level decoding is available, and here it was inconclusive and\nrecorded as not established; trusting the data cannot settle a conflict between\ntwo of the data set's own documents, and the descriptor's coding was adopted as\nan assumption; and the under-10-minute target cannot be met when each run\nstreams about 20 GB and caching between runs is not allowed.\n"
}
```

```
File created successfully at: docs/pilot-notes/johnson-2017-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/johnson-2017-01.md",
 "content": "The patients' accuracy deficit held up in this data, but the paper's central directional connectivity findings did not. With the phase slope index the Methods cite, neither the delta-theta lead of prefrontal over parieto-occipital cortex in controls, lost in patients, nor the parieto-occipital alpha-beta lead appeared; the deposited code omits a complex conjugate, so it does not compute that index. Reduced frontal low-theta power in patients during active processing reproduced for lesioned-hemifield stimuli only. Most supplementary ERP, baseline and behavioural claims held, under a hemifield coding and segment timing the data could not confirm, and anterior theta in controls could not be tested, as the segments lack buffers.\n"
}
```

```
File created successfully at: summaries/johnson-2017-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/johnson-2017-01.md; grep -n -i "rather\|—\|\*\*" docs/pilot-notes/johnson-2017-01.md summaries/johnson-2017-01.md; git status --short
```

```
108 summaries/johnson-2017-01.md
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
?? docs/pilot-notes/johnson-2017-01.md
?? scripts
?? summaries/johnson-2017-01.md
```

**Agent**

I wrote both files and changed nothing else. The other untracked files in the working tree (`.bashrc`, `.idea`, `scripts` and so on) were already there and are not from this run.

`targets/dandisets.json` has no entry for this dataset. The CRCNS entry is in `targets/crcns.json`, and its `catalystneuro` field is empty, so the notes don't open with the CatalystNeuro sentence.

`docs/pilot-notes/johnson-2017-01.md`:

# johnson-2017, Johnson et al. 2017

Eleven claims reproduced, three partially, seven not reproduced and one, `power-anterior-theta-controls`, blocked for another reason: the deposited segments have no buffers, so no valid 2 to 7 Hz Z against the baseline can be formed. Six outcomes rest on an assumption: `erp-lesioned-maintenance`, `erp-intact-none` and `power-lowtheta-interaction` on the descriptor's hemifield coding (coding A), the first also on the Methods' segment clock and the third also on padded windows and the 3 to 4 Hz band mean; `accuracy-no-hemifield-condition-effect` on fitglme being given the data's raw codes; `psi-alphabeta-bottomup` on Nolte's PSI; and `psi-alphabeta-no-group-effect` on Nolte's PSI and the claims file's clustering readings. The first verification round agreed with 18 of the 22 outcomes; the author took its reproduced for `accuracy-patients-impaired`, its blocked for `power-anterior-theta-controls` and its reproduced for `psi-alphabeta-no-group-effect`, and moved `accuracy-no-hemifield-condition-effect` from reproduced to not reproduced where the verifier had given partially reproduced, as that criterion has no partial level. The second round agreed with 21 and held that claim reproduced on the paper's test with the data's codes; the author proposed that change, and a third round reviewed that one claim and agreed. CRCNS data sets are not versioned, and the files under `pfc-5/live/` are pinned by the MD5 sums the notebook prints. The paper, Johnson, Dewar, Solbakk, Endestad, Meling and Knight, "Bidirectional Frontoparietal Oscillatory Systems Support Working Memory" (Current Biology 27, 1829-1835), records 64-channel scalp EEG from 14 patients with unilateral lateral PFC lesions and 20 controls in a lateralised visuospatial working memory task, and reports that patients are less accurate, that their ERPs and low-theta (3 to 4 Hz) power differ over the lesioned hemisphere, and, with the phase slope index (PSI), that delta-theta flow runs from parieto-occipital cortex to PFC at encoding and from PFC back in controls but not in patients during maintenance and active processing, while alpha-beta flow runs bottom-up throughout, unaffected by the lesions. The claims were written from the version of record and its supplement, whose figures could not be rendered; the paper's MATLAB code is deposited with the data, and seven details are left open (O1 to O7). The cohort, the trial counts (187.3 per subject, to the trial under coding A), the demographics, the patient factors and above-chance accuracy reproduce. The impairment reproduces in the binomial logit model (F(1,202) = 25.83, p = 8.5e-7), though not with the paper's F of 16.77, and Table S1 matches in 20 of 28 values, only under a coding that contradicts the paper's own note. The ERP maintenance clusters (p = 0.006 and 0.014), the intact-hemifield nulls and the baseline interaction (p = 0.004, the paper's value) reproduce under coding A; the processing ERP interaction does not (smallest p = 0.294). Low-theta power at processing gives p = 0.040 in the lesioned hemifield and 0.134 in the intact one, and the posterior alpha-beta decreases do not appear. With Nolte's PSI, the only reading whose Z is close to calibrated, no delta-theta claim reproduces and the alpha-beta Z never passes -1.96; the literal code of psianalysis.m meets the alpha-beta criterion (median about -23), but its sign does not follow which channel leads. Round 1 found that the data argue against the segment clock (no posterior response before 656 ms), that only Nolte's PSI is calibrated, that padded windows bias low-frequency Z upward, that the per-seed PSI test is uncorrected across seeds, that the accuracy model's raw codes make condition a simple effect, and that the 0.60 PSI scripts were not read; in reply clock checks, a PSI calibration, a measure of the padding bias and the missing codings and variants were added, and four outcomes changed. Round 2 found sentences the outputs did not support, on which patients match Table S1, ctrl08's trial table and the PSI Z spread, which were corrected, and asked that the clock be marked as an assumption for `erp-lesioned-maintenance`, which it now is. No question was put to a reader, and the answer runs changed nothing. The author's clean run took 27.3 min, with peak memory 3.4 GB, as each run streams about 20 GB, and the revisions ran in 36.5, 29 and 36 min. The first full development pass failed after 18 min on the two-block subjects, the full binomial accuracy model did not converge, and an attempt to locate the derived trials in the raw .bdf recordings to settle the clock was stopped without a reliable match.

psianalysis.m computes the cross-spectrum without a complex conjugate, in both deposited versions, so its normalised cross-spectrum depends on channel A only through its sign and is not the phase slope index of Nolte et al. (2008) that the Methods cite; run as written (or with the conjugate) its Z has an sd of 33 to 104 on white noise and on trial-shuffled surrogates (36 to 106 on the data), with 79 to 94% of pairs beyond 1.96, and this literal code reproduces the paper's alpha-beta PSI pattern. psianalysis_ver_0_60.m, the PSI code deposited at publication, has no loop over time and cannot produce the PSI time courses of Figures 3 and 4. The deposited segments are 500, 1500 and 900 ms long with no buffers, so FieldTrip's 3/f windows give no baseline power below 7 Hz, no 3 to 4 Hz power in processing and no delta-theta PSI in any segment; whether the analyses ran on longer segments or let windows run into the zero padding is the one question put to the paper's authors. Whether the segments share the trial tables' clock could not be established: the stimulus hemifield cannot be decoded from either task segment (mean AUC 0.486 to 0.534), nor the previous or next trial's, the posterior ERP departs from zero only at 656 ms, and the pretrial segment, before the start screen, decodes the hemifield slightly above chance (mean AUC 0.534 to 0.554). The descriptor calls trialinfo column 3 the intact (1) and lesioned (2) hemifield, but it equals the trial table's left/right column in every trial of every subject, and the docs summary file, whose patient values are Table S1's, gives the lesioned-hemifield accuracy as that of hemifield 1 in 9 of 14 patients, against the paper's note; the ERP and baseline results reproduce under the descriptor's coding and not under the left/right one. The processing segment holds the trials in another order than the other segments in all 34 subjects, which the descriptor does not say, and erp_compute.m and tfr_compute.m select its trials with the encoding segment's indices, so they average processing trials of the wrong accuracy and hemifield; with the code's selection the processing ERP gives a group main effect (p = 0.036) that the matched trials do not (p = 0.636). The per-seed PSI test of psi_stat_group.m tests each of the 64 seeds with no correction across seeds and finds at least one significant cluster in 38 of 40 tests with the group labels shuffled. The channel order differs in 13 subjects, where an interpolated channel is moved to the end; six subjects recorded in two blocks have trial tables whose trial numbers overlap, so derived trials can be linked only by trial number with response time (6369 of 6369), and for pfc10 to pfc13 the docs summary and Table S1 accuracies do not match the two tables (differences up to 0.098); which 10 controls were swapped across the midline is not recorded; the pretrial fsample field reads 255.64 Hz in 33 subjects; and the descriptor gives 6 male patients where the docs summary file and the paper give 5. In the paper, the accuracy model on numeric codes tests each main effect where the other code is 0; with centred predictors condition differs (linear F(1,200) = 7.55, p = 0.007; binomial logit F = 50.46, p < 0.001), the subject means being 0.879, 0.956 and 0.922 in the identity, spatial and temporal conditions.

The author's points on the protocol: `entry.py lock` writes `python: "3.13"` into `entry.yaml`, which the entry schema rejects, and the line was deleted; archives.md covers zips only, while pfc-5 is tar.gz, so each file was streamed with urllib; there is no rule for code that is wrong, as opposed to code that disagrees with the Methods, and Methods first was applied with the literal code as a variant; absence claims are to be judged on the paper's test, but that test's clustering was itself open; it does not say which wins when an expected value fails but the criterion's condition passes; the suggested clock check assumes trial-level decoding is available, and here it was inconclusive and recorded as not established; trusting the data cannot settle a conflict between two of the data set's own documents, and the descriptor's coding was adopted as an assumption; and the under-10-minute target cannot be met when each run streams about 20 GB and caching between runs is not allowed.

`summaries/johnson-2017-01.md`:

The patients' accuracy deficit held up in this data, but the paper's central directional connectivity findings did not. With the phase slope index the Methods cite, neither the delta-theta lead of prefrontal over parieto-occipital cortex in controls, lost in patients, nor the parieto-occipital alpha-beta lead appeared; the deposited code omits a complex conjugate, so it does not compute that index. Reduced frontal low-theta power in patients during active processing reproduced for lesioned-hemifield stimuli only. Most supplementary ERP, baseline and behavioural claims held, under a hemifield coding and segment timing the data could not confirm, and anterior theta in controls could not be tested, as the segments lack buffers.

## End of run

19 turns, 3 minutes, $1.41 at API prices, result: success.
