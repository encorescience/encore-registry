# matran-fernandez-2017 · recorder · run 47099850114

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; python tools/readme_row.py matran-fernandez-2017; ls transcripts/matran-fernandez-2017/
```

```
<persisted-output>
Output too large (30.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1488dfac-e886-44cb-be08-637f63a1d5ce/tool-results/b0fa2ojwh.txt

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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1488dfac-e886-44cb-be08-637f63a1d5ce/tool-results/b0fa2ojwh.txt"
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
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^| Data" -A1 README.md | head; cat attempts/matran-fernandez-2017-01.yaml; python -c "
import json;d=json.load(open('targets/dandisets.json'));
import sys
items=d if isinstance(d,list) else d.get('dandisets',d)
for x in (items if isinstance(items,list) else items.values()):
  if 'ltrsvp' in json.dumps(x): print(json.dumps(x,indent=1))"
```

```
<persisted-output>
Output too large (82.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1488dfac-e886-44cb-be08-637f63a1d5ce/tool-results/btjdboi2v.txt

Preview (first 2KB):
schema_version: 3
id: matran-fernandez-2017-01
datasets:
- archive: physionet
  id: ltrsvp
  version: 1.0.0
  doi: 10.13026/c2kx0p
  relation: primary
paper: doi:10.1371/journal.pone.0178498
date: '2026-12-03'
entry: matran-fernandez-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^| Data\|^| Dataset" README.md | head -3; wc -l attempts/matran-fernandez-2017-01.yaml claims/matran-fernandez-2017.yaml transcripts/matran-fernandez-2017/*-report.md; grep -n ltrsvp -B3 -A15 targets/dandisets.json | head -40
```

```
1369 attempts/matran-fernandez-2017-01.yaml
  2442 claims/matran-fernandez-2017.yaml
    60 transcripts/matran-fernandez-2017/author-report.md
    30 transcripts/matran-fernandez-2017/author-revise-1-report.md
    27 transcripts/matran-fernandez-2017/author-revise-2-report.md
    25 transcripts/matran-fernandez-2017/claims-check-report.md
    33 transcripts/matran-fernandez-2017/claims-report.md
    60 transcripts/matran-fernandez-2017/verifier-1-report.md
    66 transcripts/matran-fernandez-2017/verifier-2-report.md
  4112 total
```

**Agent calls Bash**

```bash
cd  grep -n "ltrsvp" targets/dandisets.json | head; grep -n "reproduced |\|Reproduced" README.md | head -3; head -30 tools/readme_row.py
```

```
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
elsewhere (`with_labels`); findings that also use outside data (`with_inputs`) are shown in brackets;
findings on data in other archives (`elsewhere`) and the registry's link checks (`kind: link`) are
left out, as the README says. A deprecated attempt's row has no counts.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "ltrsvp\|matran" targets/*.json | head; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d), list(d)[:3] if isinstance(d,dict) else d[0])"
```

```
targets/physionet.json:11120:   "id": "ltrsvp",
targets/physionet.json:11122:   "url": "https://physionet.org/content/ltrsvp/1.0.0/",
targets/physionet.json:11145:    "url": "https://physionet.org/files/ltrsvp/1.0.0/SHA256SUMS.txt",
<class 'dict'> ['schema_version', 'generated', 'source']
```

**Agent calls Bash**

```bash
cd  sed -n 11110,11170p targets/physionet.json | grep -v '^\s*$' | cut -c1-300
```

```
"doi": "10.1371/journal.pone.0202125",
     "title": "Characterization and automatic classification of preterm and term uterine records",
     "relation": "given",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "ltrsvp",
   "name": "EEG Signals from an RSVP Task",
   "url": "https://physionet.org/content/ltrsvp/1.0.0/",
   "doi": "10.13026/c2kx0p",
   "published_version": "1.0.0",
   "core_doi": "",
   "versions": [
    "1.0.0"
   ],
   "version_dois": [
[... 41 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/physionet.json'))
def walk(o):
  if isinstance(o,dict):
    if o.get('id')=='ltrsvp': print({k:v for k,v in o.items() if k!='files'}); return
    for v in o.values(): walk(v)
  elif isinstance(o,list):
    for v in o: walk(v)
walk(d)"
```

```
{'id': 'ltrsvp', 'name': 'EEG Signals from an RSVP Task', 'url': 'https://physionet.org/content/ltrsvp/1.0.0/', 'doi': '10.13026/c2kx0p', 'published_version': '1.0.0', 'core_doi': '', 'versions': ['1.0.0'], 'version_dois': ['10.13026/c2kx0p'], 'resource_type': 'Database', 'access_policy': 'Open', 'dua': None, 'published': '2017-05-19', 'license': 'Open Data Commons Attribution License v1.0', 'description': 'This project contains EEG data from 11 healthy participants upon rapid presentation of images through the Rapid Serial Visual Presentation (RSVP) protocol at speeds of 5, 6, and 10 Hz.', 'asset_count': 63, 'size_gb': 0.7853, 'data_standards': ['EDF', 'no extension'], 'checksums': {'url': 'https://physionet.org/files/ltrsvp/1.0.0/SHA256SUMS.txt', 'sha256': 'd21b604579d337ae7b51eedc7910c81ac72a40c19cea066a0f2228de54e9df74'}, 'readme': False, 'code': [], 'species': [], 'approaches': [], 'keywords': ['eeg', 'imaging', 'neuroelectric'], 'papers': [{'doi': '10.1371/journal.pone.0178498', 'title': 'Towards the automated localisation of targets in rapid image-sifting by collaborative brain-computer interfaces', 'relation': 'given', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': []}
```

**Agent**

Not converted by CatalystNeuro. Now the attempt record and reports.

**Agent calls Read**

```json
{
 "file_path": "attempts/matran-fernandez-2017-01.yaml"
}
```

```
1	schema_version: 3
2	id: matran-fernandez-2017-01
3	datasets:
4	- archive: physionet
5	  id: ltrsvp
6	  version: 1.0.0
7	  doi: 10.13026/c2kx0p
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0178498
10	date: '2026-12-03'
11	entry: matran-fernandez-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 833 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/matran-fernandez-2017-01.yaml",
 "offset": 854,
 "limit": 520
}
```

```
854	  - Both cross-validation schemes and both regressor readings were run with lateral targets under the
855	    five seeds; the all-target reading, and the single-user measures of scheme (b), under the claim's
856	    seed only.
857	  assumed: true
858	  seed_sensitive: true
859	findings:
860	- kind: data_missing
861	  about: data
862	  severity: major
863	  versions:
864	  - 1.0.0
865	  notebook: reproduce_matran_fernandez_2017.ipynb
866	  output: finding-annotations-truncated
867	  statement: Every file has exactly as many annotations as one-second data records, because the recorder
868	    wrote one image annotation into each record's annotation signal, after the record's time stamp, though
869	    each record has room for more (at most 58 of its 114 bytes are used). The annotations fall behind
870	    the records (record 250 of one file holds an image shown at 60.6 s) and therefore stop after 3 to 6 of the 12
871	    bursts of each file (209 to 565 of 1200 images, 21 to 56 of 120 targets), 19 to 66% of the way into
872	    the recording. The EEG of the remaining bursts has no image onsets, and the empty Status channel does
873	    not give them either. Only 20,814 of the 74,400 images shown (62 files of 1200) are annotated, so about
[... 497 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/matran-fernandez-2017; for f in author-report.md author-revise-1-report.md author-revise-2-report.md verifier-1-report.md verifier-2-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (31.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1488dfac-e886-44cb-be08-637f63a1d5ce/tool-results/b9nrgl8bh.txt

Preview (first 2KB):
=== author-report.md
I finished steps 1 to 5 and ran the handover. Most claims are not reproduced, but the main cause is in the dataset, not the analysis: every file loses most of its image annotations, so the tests ran on about a third of the paper's trials. `entry.py all` passed on its last run: the main notebook took 1471 s and the localisation notebook 1037 s. The handover is in `executed/matran-fernandez-2017/handover/`. I did not commit anything.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| lateral-target-counts | blocked (data_missing) |
| table1-plane-counts | blocked (data_missing) |
| fig4-n2pc-peak-amplitude | not reproduced |
| fig4-n2pc-latency-shortens | reproduced (200 to 400 ms window) |
| fig5-epoch-counts-by-distance | blocked (data_missing) |
| fig5-no-refractory-effect | blocked (data_missing, depends on the counts claim; the test is shown) |
| table2-participant-auc, table2-median-auc, table2-inner-outer-agree, table2-top-quartile | not reproduced |
| table2-no-rate-difference | reproduced |
| table3-accepted-groups, table4-cbci-auc, table4-selection-smaller-groups | not reproduced |
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/1488dfac-e886-44cb-be08-637f63a1d5ce/tool-results/b9nrgl8bh.txt"
}
```

```
1	=== author-report.md
2	I finished steps 1 to 5 and ran the handover. Most claims are not reproduced, but the main cause is in the dataset, not the analysis: every file loses most of its image annotations, so the tests ran on about a third of the paper's trials. `entry.py all` passed on its last run: the main notebook took 1471 s and the localisation notebook 1037 s. The handover is in `executed/matran-fernandez-2017/handover/`. I did not commit anything.
3	
4	**1. Outcomes**
5	
6	| Claim | Outcome |
7	|---|---|
8	| lateral-target-counts | blocked (data_missing) |
9	| table1-plane-counts | blocked (data_missing) |
10	| fig4-n2pc-peak-amplitude | not reproduced |
11	| fig4-n2pc-latency-shortens | reproduced (200 to 400 ms window) |
12	| fig5-epoch-counts-by-distance | blocked (data_missing) |
13	| fig5-no-refractory-effect | blocked (data_missing, depends on the counts claim; the test is shown) |
14	| table2-participant-auc, table2-median-auc, table2-inner-outer-agree, table2-top-quartile | not reproduced |
15	| table2-no-rate-difference | reproduced |
16	| table3-accepted-groups, table4-cbci-auc, table4-selection-smaller-groups | not reproduced |
17	| decision-fusion-beats-signal-fusion, table5-gain-over-average, table6-gain-over-best, other-rates-similar | not reproduced |
18	| fig6-gain-tracks-similarity | reproduced under reading (b); seed_sensitive |
19	| fig7-model-similar-gain | reproduced under reading (b); assumed |
20	| table7-snn-localisation, snn-best-participant, table8, table9, table10 | not reproduced |
[... 229 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p claims/matran-fernandez-2017.yaml; grep -n "^- id:\|^  id:\|figure:\|location:\|central\|abstract" claims/matran-fernandez-2017.yaml | head -80
```

```
# Claims for Matran-Fernandez and Poli (2017), PLOS ONE, doi:10.1371/journal.pone.0178498, on
# PhysioNet ltrsvp.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-12-03, protocol pilot-20 as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by Europe PMC (PMC5451058, JATS
# flattened to paper/10.1371-journal.pone.0178498.txt). Introduction, Materials and methods,
# Results, Discussion, Conclusions, Tables 1 to 10 and the figure legends. The paper has no
# supplement. No PDF was supplied, so Figures 4 to 9 were not seen, only their legends and
# the sentences that cite them. The equations of the Group-member selection and Theoretical
# analysis sections are missing from the flattened text; their content is restated in the
# surrounding prose. Tables 5 and 6 mark significant cells in bold face, and the flattened
# text drops the bold, so which cells were significant is known only from the prose (all of
# Table 5; "most" of Table 6).
#
# Code read: the paper links no code. The SVM, LDA and neural network implementations, the
# grid of SVM C values and the neural network training settings are not given.
#
# Data the paper used: 11 volunteers (19 to 33 years, 4 female, 5 left-handed). EEG from 64
# ear-referenced channels, BioSemi ActiveTwo at 2048 Hz, band-pass filtered 0.15 to 28 Hz and
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 80,110p claims/matran-fernandez-2017.yaml; sed -n 2425,2442p claims/matran-fernandez-2017.yaml; grep -n "statement:" -A3 claims/matran-fernandez-2017.yaml | grep -v "^--$" | cut -c1-220 | head -120; cat transcripts/matran-fernandez-2017/claims-check-report.md | head -30
```

```
#   - The SVM C grid and the neural network training (folds, optimiser, seeds). Not given; a
#     standard choice is made and the outcome rests on it.
#   - "Median" in Tables 4 to 6. Readings: (a) over all accepted groups and the 10 outer
#     splits pooled; (b) over groups of each group's mean over splits.
#   - Percent changes in Tables 5 and 6. Readings: (a) the absolute AUC difference times 100;
#     (b) the difference relative to the reference AUC, times 100.
#   - The Bonferroni family for the Kolmogorov-Smirnov tests of Tables 5 and 6. Readings: (a)
#     all non-empty cells of the table (102); (b) the cells of one method (34); (c) the cells of
#     one row.
#   - Which targets enter the correlation and slope of Tables 7 to 10 and Figs 8 and 9 ("all
#     target images in the test set"). Readings: (a) lateral targets of the test sets; (b)
#     all targets, central ones included. The slope is the regression of predicted on real x.
#   - Which groups are formed for Tables 8 to 10. Read as all C(N, r) groups (as in the
#     Collaborative left vs right classification section). The tables stop at size 9 at every
#     rate although 5 Hz has 11 participants; the paper does not say why.
#   - How the localisation networks are cross-validated ("train (through cross-validation)",
#     "the training set of each fold"). Readings: (a) the outer 75/25 splits of the
#     classification, predictions on the outer test sets; (b) a k-fold cross-validation with
#     out-of-fold predictions, k not given.
#
[... 158 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^  assumed: true" attempts/matran-fernandez-2017-01.yaml; grep -c "seed_sensitive: true" attempts/matran-fernandez-2017-01.yaml; cat questions/matran-fernandez-2017.yaml 2>/dev/null | head -30
```

```
20
2
questions:
- claim: table2-participant-auc
  question: The criterion reads Table 2's values as the mean and SD over the 100 inner test folds
    (10 outer splits by 10 folds) and uses the paper's SD as the tolerance. Can the SDs of Table 2
    be over folds? Each inner fold holds about a tenth of a participant's training trials (about 10
    of 108 lateral trials in the paper), and fold AUCs on so few trials vary far more than 0.02 to
    0.08. Should the SD be read as one over the 10 outer splits (the SD of the per-split means of
    the inner folds), or over some other unit, and should the tolerance change with it?
  passage: 'Results, Single-user left vs right classification, paragraph 1, "These values were obtained,
    for each participant, across all test sets of the inner cross-validation loop." Table 2 gives
    each value as mean and standard deviation, with SDs of 0.02 to 0.08.'
  why: The tolerance of every one of the 31 values is the paper's SD. This attempt's fold-level SDs
    are 0.29 to 0.47 on folds of 2 to 4 trials. If the paper's SDs are over the 10 outer splits,
    the criterion compares a mean with a tolerance of a different kind, and the count of values
    within tolerance (7 of 31 here) is judged against a band that the paper's own procedure would
    not give for single folds.
```

**Agent**

The dataset was not converted by CatalystNeuro (`catalystneuro: []` in `targets/physionet.json`). Writing both files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/matran-fernandez-2017-01.md",
 "content": "# matran-fernandez-2017, Matran-Fernandez et al. 2017\n\nTwo claims reproduced, three partially, seventeen not reproduced and four\nblocked, all four for missing data. Twenty outcomes rest on an assumption,\nmost on the SVM's C grid (1e-3 to 1e3, features not scaled) and the\nlocalisation networks' training, which the paper does not give, and on\ntaking the dataset's ids in order as the paper's participants 1 to 11;\n`fig6-gain-tracks-similarity` and `fig9-best-group` are seed sensitive. The\nfirst verification round agreed with 24 of the 26 outcomes and gave\n`fig6-gain-tracks-similarity` and `fig7-model-similar-gain` as partially\nreproduced where the record had reproduced; the author took both. The second\nround agreed with all 26, and nothing was proposed after it, so there was no\nthird round. It pins version 1.0.0, the only version. The paper,\nMatran-Fernandez and Poli, \"Towards the automated localisation of targets in\nrapid image-sifting by collaborative brain-computer interfaces\" (PLOS ONE,\ndoi:10.1371/journal.pone.0178498), records EEG from 11 participants counting\nairplanes in aerial images of London shown in RSVP bursts at 5, 6 and 10 Hz,\nand reports an N2pc that is smaller at 10 Hz and peaks earlier at faster\nrates, single-user left vs right classification of targets with a linear SVM\n(median AUCs 0.72 to 0.77), collaborative BCIs that combine members at the\nsignal or decision level, reach median AUCs of 0.84 to 0.98 at 6 Hz and beat\nthe average and the best member, a model of why groups of similar members\ngain most, and neural networks that predict the target's horizontal\nposition, better in groups (correlation 0.72 for the best group). The claims\nwere written from the version of record, which has no supplement; Figures 4\nto 9 were not seen, the equations of two sections were lost in extraction,\nand the paper links no code. Every analysis ran on the trials the files\nannotate, 17 to 34% of the paper's trials per participant and rate. The N2pc\nlatency shortens with rate in the 200 to 400 ms window, though not in 170 to\n300 ms, and the verifiers called it fragile; the absence of a rate\ndifference in single-user AUC reproduces (Kruskal-Wallis p 0.447). The N2pc\npeaks are -0.86, -1.20 and -1.38 uV at 5, 6 and 10 Hz, largest at 10 Hz,\nthe reverse of the paper. 7 of 31 single-user AUCs are within the paper's\nSD, and no collaborative cell is within tolerance (cell medians 0.373 to\n0.790 against 0.84 to 0.98). The cBCIs never beat the best member, falling\n6.1 to 35.7 points below it, and decision fusion does not beat signal\nfusion. The gain over the best member tracks member similarity, and the\nmodel matches it, only under a reading the verifiers found partly circular\nor under a variant the attempt added, so both are partial. Localisation\ncorrelations are far below the paper's and highest at 10 Hz, where the\npaper's are highest at 6 Hz; the best group reaches 0.690 with slope 0.542\nin one scheme, within tolerance, but at 10 Hz and not of size 7 at 6 Hz,\nand under two of the five seeds only. Round 1 found the circular reading of\nFigs 6 and 7, that every level mismatch rests on the reduced data, that the\nclock check was inconclusive, that the annotation parser dropped a second\nannotation in a time stamp, and that the record's localisation numbers came\nfrom a development run the executed notebook did not show; in reply the\nvariants with the best member chosen by inner-loop AUC were added, the\nparser was fixed with a test on a synthetic EDF+, a fine clock scan was\nadded that can neither find nor exclude a delay of tens of ms, SC-cBCI was\nrun under the five seeds at 6 Hz, and the question of what Table 2's SDs are\ntaken over went to a reader in `questions/matran-fernandez-2017.yaml`.\nRound 2 found sentences the outputs did not support, among them the share of\ntrials given as about a third and the unannotated images as two thirds,\nwhich were corrected, and the fig9 runs it asked for under all five seeds\nmade that claim seed sensitive. The re-run for round 2 was on another\nmachine in the same locked environment and gave other network values with\nthe same seeds (scheme a mean correlations 0.024, 0.050 and 0.039 against\n-0.033, 0.017 and 0.113); no localisation outcome changed, and the cause was\nnot established. The author's run used about 4 of its 5 hours, and the\nnotebooks ran in 1471 s and 1037 s at first and about 46 and 28 min at the\nend, against the 30 and 8 min the README and `entry.yaml` state, which were\nleft as they were to avoid another run. A first parallel run died silently\nand cost 17 minutes, and a transient PhysioNet 502 error led to a retry in\nthe loader.\n\nThe annotations stop after 3 to 6 of the 12 bursts of each file (major):\nthe recorder wrote one image annotation into each one-second data record,\nthough each record has room for more (at most 58 of its 114 bytes are used),\nfell behind and ran out of records, so only 20,814 of the 74,400 images\nshown are annotated and about 72% of the trials the paper analysed cannot be\nused. The Status channel holds one constant value in every file and cannot\ngive the missing onsets. The participants' plane counts are not deposited,\nand the files hold 8 of the 64 recorded channels, without the frontal\nchannels (Fp1, F1, Fp2, F2) the paper's blink correction uses (major). The\nproject page says lateral targets are the ones included, but the annotations\nhold 900 central targets of 2069 annotated targets and 18745 non-target\nimages. Participant id 09 has a P7 channel with an SD of 658 to 3855 uV in\nall six files and a nearly flat P8 in five, and participant id 11 a nearly\nflat P8 in all six, with no bad channels marked. The file ids (02, 03, 04,\n06, 08 to 14) are not mapped to the paper's participants; taking them in\norder matches the paper's missing cells. The EDF start date of participant\nid 14 is 8 February 2014, where the others fall in February and March 2013,\nthe paper's recruitment period. In the paper, p = 6.7e-8 is given for 5 vs 6\nHz while the next sentence says those peaks do not differ, Table 1's 186.7\nplanes at 6 Hz are 77.8% of 240 where 78.8% is printed, and the abstract's\nimprovements of up to 21% for groups of size 3 appear nowhere in the\nResults. Seven questions are put to the paper's authors: the C grid and\nfeature scaling, what Table 2's SD is taken over, which split's training set\nFigs 4 and 5 use, how the localisation networks were trained and\ncross-validated, which test trials the member AUCs of Tables 5 and 6 use,\nwhich outputs the LDAs were fitted on, and the N2pc search window.\n\nThe author's points on the protocol: background processes are killed when a\ncommand ends, which its foreground rule does not say, and a first parallel\nrun was lost to it; it does not say whether to show the test of a claim\nblocked because it depends on a blocked claim, and it was shown; five seeds\nare not feasible for a fit of about 50 minutes per seed, so SC-cBCI and\nlocalisation scheme (b) were first run under the claim's seed only; `measured`\ncannot hold a missing value and was left out for three claims with empty\ncells; editing the README or `entry.yaml` changes the entry's hash and forces\nanother run; and it gives no rule for a criterion met only under a reading\nin which the measure is tied by construction to what it is tested against,\nwhich was applied as written with the problem stated.\n"
}
```

```
File created successfully at: docs/pilot-notes/matran-fernandez-2017-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/matran-fernandez-2017-01.md",
 "content": "Most of the paper's main findings did not hold up in this data, largely because the published files annotate image onsets for only 17 to 34% of the trials the paper analysed. The shorter N2pc latency at faster presentation rates held, though only in one analysis window, while the smaller N2pc at 10 Hz did not. Single-user left vs right classification scored lower than reported, and the collaborative BCIs neither reached the paper's AUCs nor beat the best group member. Neural-network localisation of targets correlated far more weakly with true position than reported, and the larger gains for groups of similar members held only in part. The behavioural plane counts could not be tested, as the dataset does not hold them.\n"
}
```

```
File created successfully at: summaries/matran-fernandez-2017-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/matran-fernandez-2017-01.md docs/pilot-notes/matran-fernandez-2017-01.md; grep -n "—\|rather" summaries/matran-fernandez-2017-01.md docs/pilot-notes/matran-fernandez-2017-01.md; git status --short
```

```
121 summaries/matran-fernandez-2017-01.md
1304 docs/pilot-notes/matran-fernandez-2017-01.md
1425 total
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
?? docs/pilot-notes/matran-fernandez-2017-01.md
?? scripts
?? summaries/matran-fernandez-2017-01.md
```

**Agent**

The summary came to 121 words and the limit is under 120, so I'm trimming it.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/matran-fernandez-2017-01.md",
 "old_string": "Neural-network localisation of targets correlated far more weakly with true position than reported, and the larger gains for groups of similar members held only in part.",
 "new_string": "Neural-network localisation of targets correlated far more weakly with true position than reported, and larger gains for groups of similar members held only in part."
}
```

```
The file summaries/matran-fernandez-2017-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/matran-fernandez-2017-01.md",
 "old_string": "held up in this data, largely because",
 "new_string": "held up in this data, mainly because"
}
```

```
<tool_use_error>String to replace not found in file.
String: held up in this data, largely because</tool_use_error>
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/matran-fernandez-2017-01.md",
 "old_string": "The behavioural plane counts could not be tested, as the dataset does not hold them.",
 "new_string": "The behavioural plane counts could not be tested, as the dataset lacks them."
}
```

```
The file summaries/matran-fernandez-2017-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/matran-fernandez-2017-01.md; cat summaries/matran-fernandez-2017-01.md
```

```
118 summaries/matran-fernandez-2017-01.md
Most of the paper's main findings did not hold up in this data, largely because the published files annotate image onsets for only 17 to 34% of the trials the paper analysed. The shorter N2pc latency at faster presentation rates held, though only in one analysis window, while the smaller N2pc at 10 Hz did not. Single-user left vs right classification scored lower than reported, and the collaborative BCIs neither reached the paper's AUCs nor beat the best group member. Neural-network localisation of targets correlated far more weakly with true position than reported, and larger gains for groups of similar members held only in part. The behavioural plane counts could not be tested, as the dataset lacks them.
```

**Agent**

# matran-fernandez-2017, Matran-Fernandez et al. 2017

Two claims reproduced, three partially, seventeen not reproduced and four
blocked, all four for missing data. Twenty outcomes rest on an assumption,
most on the SVM's C grid (1e-3 to 1e3, features not scaled) and the
localisation networks' training, which the paper does not give, and on
taking the dataset's ids in order as the paper's participants 1 to 11;
`fig6-gain-tracks-similarity` and `fig9-best-group` are seed sensitive. The
first verification round agreed with 24 of the 26 outcomes and gave
`fig6-gain-tracks-similarity` and `fig7-model-similar-gain` as partially
reproduced where the record had reproduced; the author took both. The second
round agreed with all 26, and nothing was proposed after it, so there was no
third round. It pins version 1.0.0, the only version. The paper,
Matran-Fernandez and Poli, "Towards the automated localisation of targets in
rapid image-sifting by collaborative brain-computer interfaces" (PLOS ONE,
doi:10.1371/journal.pone.0178498), records EEG from 11 participants counting
airplanes in aerial images of London shown in RSVP bursts at 5, 6 and 10 Hz,
and reports an N2pc that is smaller at 10 Hz and peaks earlier at faster
rates, single-user left vs right classification of targets with a linear SVM
(median AUCs 0.72 to 0.77), collaborative BCIs that combine members at the
signal or decision level, reach median AUCs of 0.84 to 0.98 at 6 Hz and beat
the average and the best member, a model of why groups of similar members
gain most, and neural networks that predict the target's horizontal
position, better in groups (correlation 0.72 for the best group). The claims
were written from the version of record, which has no supplement; Figures 4
to 9 were not seen, the equations of two sections were lost in extraction,
and the paper links no code. Every analysis ran on the trials the files
annotate, 17 to 34% of the paper's trials per participant and rate. The N2pc
latency shortens with rate in the 200 to 400 ms window, though not in 170 to
300 ms, and the verifiers called it fragile; the absence of a rate
difference in single-user AUC reproduces (Kruskal-Wallis p 0.447). The N2pc
peaks are -0.86, -1.20 and -1.38 uV at 5, 6 and 10 Hz, largest at 10 Hz,
the reverse of the paper. 7 of 31 single-user AUCs are within the paper's
SD, and no collaborative cell is within tolerance (cell medians 0.373 to
0.790 against 0.84 to 0.98). The cBCIs never beat the best member, falling
6.1 to 35.7 points below it, and decision fusion does not beat signal
fusion. The gain over the best member tracks member similarity, and the
model matches it, only under a reading the verifiers found partly circular
or under a variant the attempt added, so both are partial. Localisation
correlations are far below the paper's and highest at 10 Hz, where the
paper's are highest at 6 Hz; the best group reaches 0.690 with slope 0.542
in one scheme, within tolerance, but at 10 Hz and not of size 7 at 6 Hz,
and under two of the five seeds only. Round 1 found the circular reading of
Figs 6 and 7, that every level mismatch rests on the reduced data, that the
clock check was inconclusive, that the annotation parser dropped a second
annotation in a time stamp, and that the record's localisation numbers came
from a development run the executed notebook did not show; in reply the
variants with the best member chosen by inner-loop AUC were added, the
parser was fixed with a test on a synthetic EDF+, a fine clock scan was
added that can neither find nor exclude a delay of tens of ms, SC-cBCI was
run under the five seeds at 6 Hz, and the question of what Table 2's SDs are
taken over went to a reader in `questions/matran-fernandez-2017.yaml`.
Round 2 found sentences the outputs did not support, among them the share of
trials given as about a third and the unannotated images as two thirds,
which were corrected, and the fig9 runs it asked for under all five seeds
made that claim seed sensitive. The re-run for round 2 was on another
machine in the same locked environment and gave other network values with
the same seeds (scheme a mean correlations 0.024, 0.050 and 0.039 against
-0.033, 0.017 and 0.113); no localisation outcome changed, and the cause was
not established. The author's run used about 4 of its 5 hours, and the
notebooks ran in 1471 s and 1037 s at first and about 46 and 28 min at the
end, against the 30 and 8 min the README and `entry.yaml` state, which were
left as they were to avoid another run. A first parallel run died silently
and cost 17 minutes, and a transient PhysioNet 502 error led to a retry in
the loader.

The annotations stop after 3 to 6 of the 12 bursts of each file (major):
the recorder wrote one image annotation into each one-second data record,
though each record has room for more (at most 58 of its 114 bytes are used),
fell behind and ran out of records, so only 20,814 of the 74,400 images
shown are annotated and about 72% of the trials the paper analysed cannot be
used. The Status channel holds one constant value in every file and cannot
give the missing onsets. The participants' plane counts are not deposited,
and the files hold 8 of the 64 recorded channels, without the frontal
channels (Fp1, F1, Fp2, F2) the paper's blink correction uses (major). The
project page says lateral targets are the ones included, but the annotations
hold 900 central targets of 2069 annotated targets and 18745 non-target
images. Participant id 09 has a P7 channel with an SD of 658 to 3855 uV in
all six files and a nearly flat P8 in five, and participant id 11 a nearly
flat P8 in all six, with no bad channels marked. The file ids (02, 03, 04,
06, 08 to 14) are not mapped to the paper's participants; taking them in
order matches the paper's missing cells. The EDF start date of participant
id 14 is 8 February 2014, where the others fall in February and March 2013,
the paper's recruitment period. In the paper, p = 6.7e-8 is given for 5 vs 6
Hz while the next sentence says those peaks do not differ, Table 1's 186.7
planes at 6 Hz are 77.8% of 240 where 78.8% is printed, and the abstract's
improvements of up to 21% for groups of size 3 appear nowhere in the
Results. Seven questions are put to the paper's authors: the C grid and
feature scaling, what Table 2's SD is taken over, which split's training set
Figs 4 and 5 use, how the localisation networks were trained and
cross-validated, which test trials the member AUCs of Tables 5 and 6 use,
which outputs the LDAs were fitted on, and the N2pc search window.

The author's points on the protocol: background processes are killed when a
command ends, which its foreground rule does not say, and a first parallel
run was lost to it; it does not say whether to show the test of a claim
blocked because it depends on a blocked claim, and it was shown; five seeds
are not feasible for a fit of about 50 minutes per seed, so SC-cBCI and
localisation scheme (b) were first run under the claim's seed only; `measured`
cannot hold a missing value and was left out for three claims with empty
cells; editing the README or `entry.yaml` changes the entry's hash and forces
another run; and it gives no rule for a criterion met only under a reading
in which the measure is tied by construction to what it is tested against,
which was applied as written with the problem stated.

---

Most of the paper's main findings did not hold up in this data, largely because the published files annotate image onsets for only 17 to 34% of the trials the paper analysed. The shorter N2pc latency at faster presentation rates held, though only in one analysis window, while the smaller N2pc at 10 Hz did not. Single-user left vs right classification scored lower than reported, and the collaborative BCIs neither reached the paper's AUCs nor beat the best group member. Neural-network localisation of targets correlated far more weakly with true position than reported, and larger gains for groups of similar members held only in part. The behavioural plane counts could not be tested, as the dataset lacks them.

## End of run

23 turns, 2 minutes, $1.28 at API prices, result: success.
