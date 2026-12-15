# ciliberti-2018 · recorder · run 49453238888

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py ciliberti-2018; ls transcripts/ciliberti-2018/; grep -n -A8 '"hc-19\|ciliberti' targets/dandisets.json | head -40
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [CRCNS:hc-19](http://crcns.org/data-sets/hc/hc-19) | [Ciliberti et al. 2018](https://doi.org/10.7554/elife.36275) | 21 | 8 | 5 | 3 | [`ciliberti-2018`](entries/ciliberti-2018) |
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
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/adams-2017-01.md docs/pilot-notes/alasfour-2024-01.md docs/pilot-notes/allen-2026-01.md docs/pilot-notes/alonso-2020-01.md docs/pilot-notes/alvarez-estevez-2022-01.md; grep -n "| Dataset\|^| ---\|^|---" README.md | head; grep -n -i -B3 -A10 'hc-19' targets/dandisets.json | head -40; ls -la transcripts/ciliberti-2018/
```

```
<persisted-output>
Output too large (35.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/79eb3c95-83fe-4195-92ee-022358a943a0/tool-results/bwxnibz5w.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/79eb3c95-83fe-4195-92ee-022358a943a0/tool-results/bwxnibz5w.txt"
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
[... 482 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B2 "^| Dataset\|^| Data" README.md | head; head -c 600 targets/dandisets.json; echo; python -c "
import json;d=json.load(open('targets/dandisets.json'))
it=d if isinstance(d,list) else d.get('dandisets',d)
import sys
items = it.items() if isinstance(it,dict) else enumerate(it)
for k,v in items:
    if 'hc-19' in json.dumps(v) or 'hc-19' in str(k): print(k, json.dumps(v,indent=1))
"
```

```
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
    "Neurodata Without Borders (NWB)"
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "hc-19" targets/ | head; grep -n "readme_row\|^| " README.md | head -5; sed -n 1,60p tools/readme_row.py
```

```
targets/crcns.json:3321:   "id": "hc-19",
targets/crcns.json:3323:   "url": "http://crcns.org/data-sets/hc/hc-19",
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
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 3310,3350p targets/crcns.json; cat attempts/ciliberti-2018-01.yaml
```

```
<persisted-output>
Output too large (80.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/79eb3c95-83fe-4195-92ee-022358a943a0/tool-results/bna1gfjen.txt

Preview (first 2KB):
    {
     "doi": "10.1152/jn.00907.2006",
     "title": "Developmental Modulation of the Temporal Relationship Between Brain and Behavior",
     "relation": "IsDescribedBy",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "hc-19",
   "name": "Extracellular recordings from rat hippocampal area CA1 during rest and exploration of a 3-arm maze along with results of real-time and offline detection of hippocampal replay content.",
   "url": "http://crcns.org/data-sets/hc/hc-19",
   "doi": "10.6080/K0PN93T4",
   "published_version": null,
[... 54 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -l attempts/ciliberti-2018-01.yaml claims/ciliberti-2018.yaml; python -c "
import yaml;r=yaml.safe_load(open('attempts/ciliberti-2018-01.yaml'))
print([k for k in r])
for o in r['outcomes']: print(o['claim'], o['outcome'], o.get('blocked_by',''), o.get('assumed',''))
"
```

```
1531 attempts/ciliberti-2018-01.yaml
  1451 claims/ciliberti-2018.yaml
  2982 total
['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'outcomes', 'findings', 'inputs', 'verifications']
fig1c-compression-run-decoding blocked other 
fig1d-compression-map-changes blocked other 
fig1e-added-latency partially_reproduced  True
figs1-2-stress-test-scaling blocked data_missing 
figs1-3-run1-decoding reproduced  
figs1-4-few-laps not_reproduced  
reference-burst-counts reproduced  
reference-burst-durations reproduced  
table1-bursts-per-epoch reproduced  
run2-bursts-at-reward partially_reproduced  
online-hits-in-bursts reproduced  
fig2a-detections-after-onset reproduced  
table2-out-of-burst-rate reproduced  
run2-false-positives-moving reproduced  
fig2bd-detected-bursts-higher-scores reproduced  True
replay-fraction partially_reproduced  
[... 21 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/ciliberti-2018-01.yaml"
}
```

```
1	schema_version: 3
2	id: ciliberti-2018-01
3	datasets:
4	- archive: crcns
5	  id: hc-19
6	  version: unversioned
7	  doi: 10.6080/K0PN93T4
8	  relation: primary
9	paper: doi:10.7554/elife.36275
10	date: 2026-12-14
11	entry: ciliberti-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 972 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/ciliberti-2018-01.yaml",
 "offset": 993,
 "limit": 540
}
```

```
993	  - claim: fig4b-for-fdr
994	    agrees: false
995	    outcome: not_reproduced
996	    reason: >-
997	      Cell 49: 3 of 6 under every reading. Median FOR is 0.151 against 0.11, and REST FOR is about 0.05 against 0.02. (Problem 2) The paper's reading of the split rule (the full event's bias max lower than the halves') was never run; it bears on the split-event scoring behind this claim.
998	    response: >-
999	      Kept as partially_reproduced: FDR exceeds FOR in both epoch types and the three FDR values are within
1000	      tolerance, while the FOR values are not; the criterion gives no rule for a partial outcome, so the
1001	      protocol's general one is applied. The new split readings give 2 or 3 of 6. The disagreement is
1002	      recorded.
1003	  - claim: table3-performance-per-epoch
1004	    agrees: true
1005	    outcome: not_reproduced
1006	    reason: >-
1007	      Cell 51: 23-25 of 42 (seeds give up to 28); 34 needed. (Problem 2) The paper's reading of the split rule (the full event's bias max lower than the halves') was never run; it bears on the split-event scoring behind this claim.
1008	    response: No change of outcome; 25 of 42 under the new main reading, 15 to 25 under the others.
1009	  - claim: fig4b-unbiased-measures-above-chance
1010	    agrees: false
1011	    outcome: not_reproduced
1012	    reason: >-
[... 520 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/ciliberti-2018; cat author-report.md author-revise-1-report.md author-revise-2-report.md
```

```
The entry is written, locked and checked (0 errors), and both notebooks run clean from a fresh environment. The handover files are in `executed/ciliberti-2018/handover/`. Of the 37 claims, 18 are reproduced, 8 partially reproduced, 4 not reproduced and 7 blocked.

**1. Outcomes**

| Claim | Outcome |
|---|---|
| reference-burst-counts, reference-burst-durations, table1-bursts-per-epoch | reproduced |
| run2-bursts-at-reward | reproduced (only bursts whose start has a tracked position) |
| online-hits-in-bursts, fig2a-detections-after-onset, table2-out-of-burst-rate, run2-false-positives-moving | reproduced |
| content-accuracy, table2-content-accuracy-per-epoch | reproduced |
| fig4cd-detection-latency, latency-replay-bursts, latency-long-bursts, table2-latency-per-epoch | reproduced |
| fig1e-added-latency | reproduced (session 1 only, assumed) |
| fig4b-sensitivity-specificity | reproduced (assumed) |
| figs5-3-window-tradeoff, figs1-3-run1-decoding, figs6-2-mua-sharpness-separation | reproduced |
| replay-fraction, fig2bd-detected-bursts-higher-scores, fig4b-for-fdr, fig4b-unbiased-measures-above-chance, figs5-thresholds-tradeoff, table4-run2-lower-mua | partially reproduced |
| table1-replay-per-epoch, table3-performance-per-epoch, table4-rest-suboptimal, figs5-accuracy-latency-unaffected, figs1-4-few-laps | not reproduced |
| figs1-2-stress-test-scaling | blocked: data_missing |
| fig6a-tetrodes-improve-detection, fig6a-latency-and-nonburst, figs6-1-sensitivity-drives-mcc, fig6bc-run-decoding-weak-predictor | blocked: too_large (about 68 min estimated) |
| fig1c-compression-run-decoding, fig1d-compression-map-changes | blocked: other (compressed decoder not reimplemented) |

[... 92 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/ciliberti-2018; cat verifier-1-report.md verifier-2-report.md claims-report.md claims-check-report.md
```

```
**A. Outcomes** (37 claims in the claims file. My outcomes: 16 reproduced, 5 partially reproduced, 9 not reproduced, 7 blocked.)

| claim | outcome | reason |
|---|---|---|
| fig1c-compression-run-decoding | blocked (other) | The compressed KDE was not implemented. The data needed (RUN1 spikes and position) are in PreprocessedDatasets, so the claim is testable. |
| fig1d-compression-map-changes | blocked (other) | Same as fig1c. The stored posteriors and bursts are present. |
| fig1e-added-latency | partially_reproduced | Cell 66: median 1.125 ms and 95th percentile 2.156 ms are within tolerance, but only for session 1 (511 detections). The criterion pools all three sessions; Events.nev for sessions 2 and 3 is said to be only in the 13–15 GB raw tars. |
| figs1-2-stress-test-scaling | blocked (data_missing) | The archive listing (filelist.txt, S3) has only 3 raw tars, 3 video tars, 3 falcon_files tars, PreprocessedDatasets and docs. There are no stress-test files at the top level (see C for the falcon tars). |
| figs1-3-run1-decoding | reproduced | Decoding cell 6: median error 6.2–7.7 cm in RUN1 under both splits and both error readings, and 6.4–7.9 cm in RUN2, all below 10 cm. |
| figs1-4-few-laps | not_reproduced | Decoding cell 8: with at most 5 laps per arm, the best RUN2 in-arm error is 12.08, 15.05 and 12.59 cm, all above 10 cm. |
| reference-burst-counts | reproduced | Cell 18, span of 750 bins: 3463 / 1319 / 2144, all within tolerance. |
| reference-burst-durations | reproduced | Cell 21, span of 750 bins: 9 of 9 within tolerance. |
| table1-bursts-per-epoch | reproduced | Cell 23: 18 of 18, and the RUN2 rate is above the REST rate in every session. |
| run2-bursts-at-reward | partially_reproduced | Cell 26: 0.676 of bursts with known position, but only 0.374 of all bursts. Position is unknown for 975 of 2185 bursts, so the denominator decides the outcome. |
| online-hits-in-bursts | reproduced | Cell 29: 2123 hits, 0.874 inside; REST 755 / 0.921; RUN2 1368
[... 171 more lines not kept]
```

**Agent**

I have the reports. Now reading the claims file for the paper description and which findings are central.

**Agent calls Bash**

```bash
cd  sed -n 1,40p claims/ciliberti-2018.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/ciliberti-2018.yaml'))
print([k for k in d])
for c in d['claims']: print('-',c['id'],'|',c.get('figure') or c.get('source') or c.get('location'),'|',c.get('data'),'|',' '.join(str(c.get('statement','')).split())[:220])
"
```

```
# Claims for Ciliberti, Michon & Kloosterman (2018), eLife 7:e36275, doi:10.7554/eLife.36275, on
# CRCNS data set hc-19 (doi:10.6080/K0PN93T4).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read: the version of record, PMC6207426 (open access), as supplied under paper/ (JATS XML
# from Europe PMC, flattened): Results, Discussion, Materials and methods, the legends of Figures
# 1 to 6 and of their figure supplements (Figure 1, supplements 1 to 4; Figure 3, supplement 1;
# Figure 5, supplements 1 to 3; Figure 6, supplements 1 and 2), and Tables 1 to 4. The paper has no
# separate supplementary text; its figure supplements are figures whose legends are in the text.
# No PDF was supplied, so no value was read from a figure; values shown only in figures are not
# recorded. One cell of Table 1 is garbled in the text ("68b) F", dataset 2 REST, replay bursts);
# it is read as 68, since the totals the Results give (1238 replay bursts, 244 in REST) fix it.
# The equations of the Methods (Bayes' rule, the likelihood, the MCC and the Fisher z standard
# error) are lost in the flattened text; their content is restated in words in the Methods and in
# the analysis code.
#
# Code read: the offline analysis code the paper links, bitbucket.org/kloostermannerflab/
# ciliberti_elife2018_realtimereplay, read from its archived copy at
# github.com/elifesciences-publications/Ciliberti_Elife2018_RealTimeReplay, commit d29a411
[... 58 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 40,75p claims/ciliberti-2018.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/ciliberti-2018.yaml'));print(d['paper'])"; cat docs/pilot-notes/knierim-2000-02.md | head -3; grep -rn "runtime\|minutes" entries/ciliberti-2018/entry.yaml | head
```

```
# ("datasets" 1 to 3; the code's sessions are 2017-08-23, 24 and 25, and dataset 2, the one used
# for Figure 5 and Figure 6, is 2017-08-24 in the code, so the datasets are numbered by date).
# Each session is RUN1 (15 to 20 min on a 3-arm maze, called prerun), REST (10 to 20 min in a
# sleep box, called sleep) and RUN2 (called postrun). Maze arms 90 cm long, 8 cm wide, with a
# 50 cm central platform and 20 x 20 cm distal reward platforms. RUN1 trains the encoding model;
# online replay detection ran live in REST and RUN2, with no feedback stimulation. The measured
# variables are spike times and peak amplitudes per tetrode (no spike sorting), the linearized
# position and speed, the online detection TTL events (Events.nev) with their content labels
# (Falcon output, sink_replay), the Falcon logs and saved posteriors, and the offline reference
# bursts (candidate_events.p). The CRCNS description (paper/hc-19.data-description.txt) lists
# these files for the three sessions. The stress tests used artificial spikes from test boards
# (Figure 1, supplement 2); whether their recordings are in hc-19 is the author's to find.
#
# Shared method, from the Methods unless stated.
# - Decoding. Clusterless Bayesian decoder on spike peak amplitudes (Kloosterman et al. 2014),
#   uniform prior, compressed kernel density estimates with bandwidths 8 cm (position) and 30 uV
#   (amplitude), on a 1D grid of the three arms with 2.15 cm spacing, from spikes and positions at
#   speed > 8.5 cm/s. Compression threshold 1.8 to 2 for the online model; 1 to 1.3 for the
#   offline reference decoding. Position is distance from the central platform along the arm
#   centre line; speed is the Gaussian smoothed gradient of it (0.2 s bandwidth).
[... 23 more lines not kept]
```

**Agent**

Notes and summary drafted from the records. Writing both files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/ciliberti-2018-01.md",
 "content": "# ciliberti-2018, Ciliberti et al. 2018\n\n21 claims reproduced, 8 partially, 5 not reproduced and 3 blocked: one,\n`figs1-2-stress-test-scaling`, for missing data, and `fig1c-compression-run-decoding`\nand `fig1d-compression-map-changes` as `other`, because the paper's compressed\nkernel density estimator was not reimplemented. Eight outcomes rest on an\nassumption, among them `fig1e-added-latency`, on the Falcon time stamp marking\nthe first sample of its bin, and `fig4b-sensitivity-specificity` and\n`figs5-thresholds-tradeoff`, on the rule for splitting long bursts. The first\nverification round agreed with 30 of the 37 outcomes. It gave\n`fig1e-added-latency` and `run2-bursts-at-reward` as partially reproduced where\nthe record had reproduced, and the author took both; it gave `replay-fraction`,\n`fig4b-for-fdr`, `fig4b-unbiased-measures-above-chance` and\n`table4-run2-lower-mua` as not reproduced and `figs5-3-window-tradeoff` as\npartially reproduced, and the author kept partially reproduced and reproduced,\nas these criteria give no rule for a partial outcome. The second round agreed\nwith all 37, and nothing was proposed after it, so there was no third round.\nCRCNS does not version its data sets, so the attempt pins `unversioned`. The\npaper, Ciliberti, Michon and Kloosterman, \"Real-time classification of\nexperience-related ensemble spiking patterns for closed-loop applications\"\n(eLife 7:e36275), decodes hippocampal replay content live with a clusterless\nBayesian decoder running in Falcon on tetrodes in CA1 of one rat, over three\nsessions of maze running (RUN1, RUN2) and rest (REST), and compares the online\ndetections with an offline reference set of 3506 bursts. The claims were\nwritten from the version of record and the paper's analysis code at commit\nd29a411; no PDF was supplied, so no value was read from a figure. The burst\ncounts, durations and rates reproduce with a detrending span of 750 samples of\n1 ms, the 2123 online hits and the 1854 inside bursts match the paper exactly,\nand the 12 per-epoch detection latencies equal Table 2's to the hundredth. The\nadded latency has a median of 1.000 ms and a 95th percentile of 1.750 ms,\nlower than the paper's, so it is partial. Content accuracy reproduces (median\n0.922), and so do sensitivity and specificity, with a thin margin (0.707\nagainst a lower bound of 0.702). The replay labels recomputed from the stored\nposteriors give more replay in REST than the paper (0.216 against 0.185) and\nfewer joint events (0.140 against 0.258) under every reading tried, and the\nclaims built on them fail: Table 1's replay counts (6 of 12), Table 3 (25 of\n42), Table 4 (7 of 30), with FOR higher than the paper's in every epoch. Models\nfrom at most 5 laps per arm decode RUN2 with median errors of 12.08 cm or\nmore, and the relative latency moves by more than 10% along the threshold\nsweeps. Of the Figure 6 claims, the rise in MCC from 10 to 14 tetrodes is\nsmaller than from 1 to 10, and run decoding error and MCC correlate at -0.670\nin REST and -0.625 in RUN2, beyond the claim's |r| < 0.5. Round 1 found that\nthe random model of Figure 2 misread the legend, that the Methods' split rule\nhad not been run, that `fig1e-added-latency` used session 1 only, that bursts\nwith no position had not been placed, that the 20 ms threshold was scaled for\n10 ms bins, and that the four Figure 6 claims, then blocked as too large to\nrun, could be run; in reply each was done, which moved\n`fig2bd-detected-bursts-higher-scores` and `figs5-thresholds-tradeoff` to\nreproduced, and a new notebook tested the Figure 6 claims on 579 subsets under\nfive seeds. Round 2 found sentences the outputs did not support, among them\nthe Falcon member counts, the loading time and that all latencies matched\nexactly, which were corrected, and in reply an output of label diagnostics was\nadded, which narrows the cause of the label difference without finding it. The\nfirst run took 6.5 min for the main notebook and 16 min for the decoding\nnotebook; after round 1 the three notebooks took about 23, 16 and 12 min, and\nloading the data took 818 s in the reviewed run and 1949 to 1970 s in the\nlater runs. Nothing failed in the final run; during development the online\ngrids of sessions 1 and 3, of 253 and 252 bins, were garbled until each file's\nheader was parsed.\n\nThe paper's replay labels are not in the data set, so the REST excess and the\nmissing joint events could not be traced burst by burst, and two questions on\nhow the labels were made remain with the authors. The preprocessed REST epochs\nof all three sessions hold a single video sample, with no position or speed,\nthough the descriptor lists them (minor). Events.nev, with the detection TTLs,\nis in the preprocessed archive for session 1 only; for sessions 2 and 3 it is\nonly inside the raw Neuralynx archives (14.2 and 12.5 GB), as are the\ninfo.yaml files with the epochs (minor). Session 1 has two Falcon REST runs,\nsleep1 and sleep2, which the descriptor does not mention; only sleep2 lies in\nthe REST epoch, and Events.nev holds 116 detection TTLs from sleep1 (minor).\nThe linear position is missing in 28 to 39% of the RUN1 and RUN2 video\nsamples, and 975 of the 2185 RUN2 bursts start without one, with no word on\nwhen it is missing (minor). The stress-test recordings are not in hc-19: no\nmember of the three Falcon archives (457, 361 and 348 members) names them. In\nthe paper, the detrending span is \"7.5 s (750 samples)\" for a 1 ms histogram,\nand the deposited parameters and the recomputed durations both point to 750\nsamples of 1 ms. Three questions are put to the paper's authors: the split\nrule for long bursts and the line fit's normalisation, the arm bins of the\nstored posteriors and the bias max shuffle, and, for Table 4, which live MCC,\nwhich N and whether the test is one- or two-sided.\n\nThe author's points on the protocol: the time rule names only `too_large` for\nclaims cut by time, so fig1c and fig1d, not started for lack of time, were\nrecorded as `other`; `docs/archives/crcns.md` describes zip files where hc-19\nholds tar.gz archives, which must be streamed up to the member needed, about\n20 min for each raw archive; the five-seed rule is costly when one random step,\nhere the replay labels, feeds many claims, and one cell re-runs the label-based\nvalues under all five seeds; and the clock check suggests decoding the task\nvariable from shifted labels, where TTLs were checked against Falcon's own\ndetection records instead.\n"
}
```

```
File created successfully at: docs/pilot-notes/ciliberti-2018-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/ciliberti-2018-01.md",
 "old_string": "posteriors give more replay in REST than the paper (0.216 against 0.185) and\nfewer joint events (0.140 against 0.258) under every reading tried, and the\nclaims built on them fail:",
 "new_string": "posteriors give more replay in REST than the paper (0.216 against 0.185 under\nevery reading) and fewer joint events (0.140 against 0.258 under the main\nreading, and none of the four split readings within tolerance), and the\nclaims built on them fail:"
}
```

```
The file docs/pilot-notes/ciliberti-2018-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/ciliberti-2018-01.md",
 "content": "Most of the paper's findings on the live system hold up in this data: the online hits, the added latency within 2.2 ms, a detection latency of about 50 ms, content accuracy, sensitivity and specificity, and the higher replay scores of detected bursts. The findings that rest on which reference bursts contain replay do not: recomputed labels give more replay in rest and fewer joint events, so the per-epoch performance tables and the gain from retuning thresholds in rest do not reproduce, and the paper's labels are not deposited to trace why. The gain from recording more tetrodes holds in part. The effect of compressing the decoding model was not tested, as the agent did not reimplement the compressed decoder, and the stress tests are not in the dataset.\n"
}
```

```
File created successfully at: summaries/ciliberti-2018-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/ciliberti-2018-01.md docs/pilot-notes/ciliberti-2018-01.md docs/pilot-notes/a*.md; grep -n -i "rather\|—\|\*\*" summaries/ciliberti-2018-01.md docs/pilot-notes/ciliberti-2018-01.md; git status --short
```

```
129 summaries/ciliberti-2018-01.md
  1085 docs/pilot-notes/ciliberti-2018-01.md
  1134 docs/pilot-notes/adams-2017-01.md
  1255 docs/pilot-notes/alasfour-2024-01.md
  1196 docs/pilot-notes/allen-2026-01.md
  1459 docs/pilot-notes/alonso-2020-01.md
   984 docs/pilot-notes/alvarez-estevez-2022-01.md
   392 docs/pilot-notes/amjad-2025-01.md
   860 docs/pilot-notes/amjad-2025-02.md
  1022 docs/pilot-notes/andreassen-2022-01.md
  1650 docs/pilot-notes/andrews-2024-01.md
  1204 docs/pilot-notes/arbabi-2023-02.md
  1519 docs/pilot-notes/armstrong-2026-01.md
  1130 docs/pilot-notes/asari-2009-01.md
  1312 docs/pilot-notes/asari-2009-02.md
  1767 docs/pilot-notes/ashworth-2025-01.md
  1340 docs/pilot-notes/athalye-2023-01.md
  1101 docs/pilot-notes/azcorra-2023-01.md
 20539 total
?? .bash_profile
[... 12 more lines not kept]
```

**Agent**

The summary is 129 words, over the 120 limit, so I'm cutting it. (The other untracked files in `git status` were already there; I didn't create them.)

**Agent calls Write**

```json
{
 "file_path": "summaries/ciliberti-2018-01.md",
 "content": "Most of the paper's findings on the live system hold up in this data: the online hits, the added latency within 2.2 ms, a detection latency of about 50 ms, content accuracy, sensitivity and specificity, and the higher replay scores of detected bursts. The findings that rest on which bursts contain replay do not: recomputed labels give more replay in rest and fewer joint events, so the per-epoch performance tables and the gain from retuning rest thresholds fail, and the paper's labels are not deposited to trace why. The gain from more tetrodes holds in part. Model compression was not tested, as the agent did not reimplement the compressed decoder, and the stress tests are not in the dataset.\n"
}
```

```
The file summaries/ciliberti-2018-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/ciliberti-2018-01.md
```

```
119 summaries/ciliberti-2018-01.md
```

**Agent**

# ciliberti-2018, Ciliberti et al. 2018

21 claims reproduced, 8 partially, 5 not reproduced and 3 blocked: one, `figs1-2-stress-test-scaling`, for missing data, and `fig1c-compression-run-decoding` and `fig1d-compression-map-changes` as `other`, because the paper's compressed kernel density estimator was not reimplemented. Eight outcomes rest on an assumption, among them `fig1e-added-latency`, on the Falcon time stamp marking the first sample of its bin, and `fig4b-sensitivity-specificity` and `figs5-thresholds-tradeoff`, on the rule for splitting long bursts. The first verification round agreed with 30 of the 37 outcomes. It gave `fig1e-added-latency` and `run2-bursts-at-reward` as partially reproduced where the record had reproduced, and the author took both; it gave `replay-fraction`, `fig4b-for-fdr`, `fig4b-unbiased-measures-above-chance` and `table4-run2-lower-mua` as not reproduced and `figs5-3-window-tradeoff` as partially reproduced, and the author kept partially reproduced and reproduced, as these criteria give no rule for a partial outcome. The second round agreed with all 37, and nothing was proposed after it, so there was no third round. CRCNS does not version its data sets, so the attempt pins `unversioned`. The paper, Ciliberti, Michon and Kloosterman, "Real-time classification of experience-related ensemble spiking patterns for closed-loop applications" (eLife 7:e36275), decodes hippocampal replay content live with a clusterless Bayesian decoder running in Falcon on tetrodes in CA1 of one rat, over three sessions of maze running (RUN1, RUN2) and rest (REST), and compares the online detections with an offline reference set of 3506 bursts. The claims were written from the version of record and the paper's analysis code at commit d29a411; no PDF was supplied, so no value was read from a figure. The burst counts, durations and rates reproduce with a detrending span of 750 samples of 1 ms, the 2123 online hits and the 1854 inside bursts match the paper exactly, and the 12 per-epoch detection latencies equal Table 2's to the hundredth. The added latency has a median of 1.000 ms and a 95th percentile of 1.750 ms, lower than the paper's, so it is partial. Content accuracy reproduces (median 0.922), and so do sensitivity and specificity, with a thin margin (0.707 against a lower bound of 0.702). The replay labels recomputed from the stored posteriors give more replay in REST than the paper (0.216 against 0.185 under every reading) and fewer joint events (0.140 against 0.258 under the main reading, and none of the four split readings within tolerance), and the claims built on them fail: Table 1's replay counts (6 of 12), Table 3 (25 of 42), Table 4 (7 of 30), with FOR higher than the paper's in every epoch. Models from at most 5 laps per arm decode RUN2 with median errors of 12.08 cm or more, and the relative latency moves by more than 10% along the threshold sweeps. Of the Figure 6 claims, the rise in MCC from 10 to 14 tetrodes is smaller than from 1 to 10, and run decoding error and MCC correlate at -0.670 in REST and -0.625 in RUN2, beyond the claim's |r| < 0.5. Round 1 found that the random model of Figure 2 misread the legend, that the Methods' split rule had not been run, that `fig1e-added-latency` used session 1 only, that bursts with no position had not been placed, that the 20 ms threshold was scaled for 10 ms bins, and that the four Figure 6 claims, then blocked as too large to run, could be run; in reply each was done, which moved `fig2bd-detected-bursts-higher-scores` and `figs5-thresholds-tradeoff` to reproduced, and a new notebook tested the Figure 6 claims on 579 subsets under five seeds. Round 2 found sentences the outputs did not support, among them the Falcon member counts, the loading time and that all latencies matched exactly, which were corrected, and in reply an output of label diagnostics was added, which narrows the cause of the label difference without finding it. The first run took 6.5 min for the main notebook and 16 min for the decoding notebook; after round 1 the three notebooks took about 23, 16 and 12 min, and loading the data took 818 s in the reviewed run and 1949 to 1970 s in the later runs. Nothing failed in the final run; during development the online grids of sessions 1 and 3, of 253 and 252 bins, were garbled until each file's header was parsed.

The paper's replay labels are not in the data set, so the REST excess and the missing joint events could not be traced burst by burst, and two questions on how the labels were made remain with the authors. The preprocessed REST epochs of all three sessions hold a single video sample, with no position or speed, though the descriptor lists them (minor). Events.nev, with the detection TTLs, is in the preprocessed archive for session 1 only; for sessions 2 and 3 it is only inside the raw Neuralynx archives (14.2 and 12.5 GB), as are the info.yaml files with the epochs (minor). Session 1 has two Falcon REST runs, sleep1 and sleep2, which the descriptor does not mention; only sleep2 lies in the REST epoch, and Events.nev holds 116 detection TTLs from sleep1 (minor). The linear position is missing in 28 to 39% of the RUN1 and RUN2 video samples, and 975 of the 2185 RUN2 bursts start without one, with no word on when it is missing (minor). The stress-test recordings are not in hc-19: no member of the three Falcon archives (457, 361 and 348 members) names them. In the paper, the detrending span is "7.5 s (750 samples)" for a 1 ms histogram, and the deposited parameters and the recomputed durations both point to 750 samples of 1 ms. Three questions are put to the paper's authors: the split rule for long bursts and the line fit's normalisation, the arm bins of the stored posteriors and the bias max shuffle, and, for Table 4, which live MCC, which N and whether the test is one- or two-sided.

The author's points on the protocol: the time rule names only `too_large` for claims cut by time, so fig1c and fig1d, not started for lack of time, were recorded as `other`; `docs/archives/crcns.md` describes zip files where hc-19 holds tar.gz archives, which must be streamed up to the member needed, about 20 min for each raw archive; the five-seed rule is costly when one random step, here the replay labels, feeds many claims, and one cell re-runs the label-based values under all five seeds; and the clock check suggests decoding the task variable from shifted labels, where TTLs were checked against Falcon's own detection records instead.

---

Most of the paper's findings on the live system hold up in this data: the online hits, the added latency within 2.2 ms, a detection latency of about 50 ms, content accuracy, sensitivity and specificity, and the higher replay scores of detected bursts. The findings that rest on which bursts contain replay do not: recomputed labels give more replay in rest and fewer joint events, so the per-epoch performance tables and the gain from retuning rest thresholds fail, and the paper's labels are not deposited to trace why. The gain from more tetrodes holds in part. Model compression was not tested, as the agent did not reimplement the compressed decoder, and the stress tests are not in the dataset.

---

hc-19 is a CRCNS dataset, so its entry is in `targets/crcns.json`, not `targets/dandisets.json`. Its `catalystneuro` field is empty, so the findings paragraph does not open with the CatalystNeuro sentence.

## End of run

20 turns, 2 minutes, $1.23 at API prices, result: success.
