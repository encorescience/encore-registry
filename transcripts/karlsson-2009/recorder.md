# karlsson-2009 · recorder · run 49432026418

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py karlsson-2009; ls transcripts/karlsson-2009/; ls summaries | head; grep -n -A12 'hc-6' targets/dandisets.json
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [CRCNS:hc-6](http://crcns.org/data-sets/hc/hc-6) | [Karlsson et al. 2009](https://doi.org/10.1038/nn.2344) | 19 | 9 | 15 | 1 | [`karlsson-2009`](entries/karlsson-2009) |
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
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B2 -A12 -i 'karlsson\|hc-6' targets/dandisets.json | head -40; grep -n -m3 '^| Data' README.md; cat docs/pilot-notes/adams-2017-01.md docs/pilot-notes/alasfour-2024-01.md docs/pilot-notes/allen-2026-01.md docs/pilot-notes/alonso-2020-01.md docs/pilot-notes/alvarez-estevez-2022-01.md; cat docs/pilot-notes/knierim-2000-02.md | head -3; cat summaries/adams-2017-01.md summaries/alonso-2020-01.md
```

```
<persisted-output>
Output too large (36KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6403557f-de42-4835-93bd-19cc61d3402e/tool-results/bgcx6242s.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6403557f-de42-4835-93bd-19cc61d3402e/tool-results/bgcx6242s.txt"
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
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B3 'Karlsson' README.md | head; grep -n '^| ' README.md | head -2; cat tools/readme_row.py | head -80; cat attempts/karlsson-2009-01.yaml
```

```
<persisted-output>
Output too large (169.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/6403557f-de42-4835-93bd-19cc61d3402e/tool-results/b53ket91p.txt

Preview (first 2KB):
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
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -c attempts/karlsson-2009-01.yaml claims/karlsson-2009.yaml transcripts/karlsson-2009/*-report.md; grep -n -i 'hc-6\|hc6' targets/dandisets.json | head
```

```
170504 attempts/karlsson-2009-01.yaml
 64678 claims/karlsson-2009.yaml
  6112 transcripts/karlsson-2009/author-report.md
  4231 transcripts/karlsson-2009/author-revise-1-report.md
  2702 transcripts/karlsson-2009/author-revise-2-report.md
  3020 transcripts/karlsson-2009/claims-check-report.md
  3715 transcripts/karlsson-2009/claims-report.md
 13187 transcripts/karlsson-2009/verifier-1-report.md
  7461 transcripts/karlsson-2009/verifier-2-report.md
275610 total
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d), len(d))
items = d if isinstance(d,list) else list(d.values()) if not isinstance(list(d.values())[0],(str,int)) else []
import itertools
s=json.dumps(d)
i=s.lower().find('karlsson'); print(i, s[max(0,i-1500):i+800] if i>=0 else '')
"
```

```
<class 'dict'> 5
-1
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'));print(list(d.keys()))
for k,v in d.items():
  print(k, type(v), (len(v) if hasattr(v,'__len__') else v))
s=json.dumps(d); 
for t in ['hc-6','hc6','crcns','Frank','Loren']:
  print(t, s.find(t))
"
```

```
['schema_version', 'generated', 'source', 'counts', 'targets']
schema_version <class 'int'> 1
generated <class 'str'> 25
source <class 'str'> 32
counts <class 'dict'> 5
targets <class 'list'> 374
hc-6 -1
hc6 -1
crcns -1
Frank -1
Loren -1
```

**Agent calls Bash**

```bash
cd transcripts/karlsson-2009; for f in author-report.md author-revise-1-report.md author-revise-2-report.md claims-report.md claims-check-report.md; do echo "=== $f"; cat $f; done
```

```
=== author-report.md
I finished steps 1 to 5 and ran the handover (step 6). `tools/entry.py all` passes with 0 check errors, and the handover package is in `executed/karlsson-2009/handover/`. Nothing was committed.

**1. Outcomes (44 claims)**

| Outcome | Claims |
|---|---|
| Reproduced (16) | figs3-distinct-representations, e1-local-replay-first-run, e1-local-replay-second-run (only under the decoding on arms laid end to end), choice-point-replay (by a small margin), rest-awake-e1-replay, rest-awake-equals-e1-run, e2-remote-replay-of-e1, e2-local-replay-of-e2, ca3-gt-ca1-pairwise, ca3-ca1-awake-gt-quiescent, joint-replay-pvalues-uncorrelated, e1-pvalue-vs-e2-cells, e1-replay-direction-in-e1, joint-replay-direction-uncorrelated, rest4-replay-both-environments, first-spike-asymmetry-control |
| Reproduced, continued | no-remote-replay-outside-swr (4 candidates, 1 significant, as in the paper), rest4-independence, instability-control |
| Partially reproduced (11) | behavior-alternation, rest-awake-e1-replay-per-animal, fig3c-fewer-cells-quiescent, fig3d-pairwise-awake-gt-quiescent, decay-control, e2-immobility-cutoffs, fig4m-pairwise-e1-in-e2, rest4-e1-decline, rest1-minimal-replay, supp15-replay-low-theta, different-tetrode-control |
| Not reproduced (13) | fig3a-quiescent-less-replay, quiescent-60s-less-replay, fig3b-quiescent-higher-swr-rates, supp-table1-rest2-rest3, joint-replay-counts (8 against 24), e1-replay-direction-in-e2, rest4-pairwise-no-decline, rest4-quiescent-lower, fig5-first-cell-higher-local-rate-e2, fig5-first-cell-rest4-awake-not-quiescent, supp12-e2-replay-first-cell-rest4, supp11-five-spike-local-rate, physically-possible-trajectories |
| Blocked (1) | isolation-distance-control (data_missing: no four-channel spike features) |

The reproduced row runs over two lines, so it holds 19 claims, not 16. The totals are 19 + 11 + 13 + 1 = 44. The main negative result: quiescent replay is as frequent as awake replay (0.414 against 0.436, p = 0.58), and 
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/karlsson-2009; cat verifier-1-report.md verifier-2-report.md
```

```
**Verifier report, round 1: Karlsson & Frank (2009) on CRCNS hc-6**

**A. Outcomes**

The claims file has 44 claims. My outcomes: 15 reproduced, 10 partially reproduced, 18 not reproduced, 1 blocked.

Across the whole notebook, SWR counts match the paper closely (cell 37/40: 4656 awake and 27990 quiescent SWRs in Rests 2–3, against the paper's 5442 and 28003). So do the place-cell counts (243 against 244). Even so, candidate events are only about 35–55% of the paper's counts in every condition. Where the claims file gives a candidate count with a tolerance, I count a missed count against the claim.

| claim | outcome | reason |
|---|---|---|
| behavior-alternation | partially_reproduced | Outbound is above chance on 17 of 18 animal-days from day 2 (cell 17). Inbound is ≥0.90 on only 15 of 21 animal-days. Every E1 day 1 fails (0.81, 0.71, 0.62), so "nearly 100% on all days" fails under both readings. |
| figs3-distinct-representations | reproduced | E1–E1 overlap 0.70 against E1–E2 0.14; rank-sum p = 1.6e-87 (cell 19). |
| e1-local-replay-first-run | partially_reproduced | Main-reading fraction is 0.486, inside 0.47±0.047 under 8 of 18 readings, with z ≈ 14 (cell 21). Candidates are 214–297 against 612±61. |
| e1-local-replay-second-run | reproduced | Inside 0.424±0.042 under 8 of 18 readings, all of them location on the arms laid end to end (O3 b) (cell 23). The main reading gives 0.528, outside. No single reading fits both run 1 and run 2. |
| choice-point-replay | reproduced | Meets the criterion only nominally: 0.025 of events at the choice point against 0.021 of immobile time (10 cm zone), and 0.031 against 0.030 (20 cm) (cell 25). That is about one event above expectation, with no test; 87% of events are at the wells. |
| rest-awake-e1-replay | partially_reproduced | 0.436 (95/218), inside tolerance under 15 of 36 readings (cell 27). Candidates are 201–271 against 580±58. |
| rest-awake-e1-replay-per-animal | not_reproduced | Con (animal 1) gives 1/5, p = 0.20 
[... 142 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml;d=yaml.safe_load(open('attempts/karlsson-2009-01.yaml'))
print(list(d.keys()))
for k,v in d.items():
  if not isinstance(v,(list,dict)): print(k,':',v)
  else: print(k, type(v).__name__, len(v))
print(yaml.safe_dump({k:d[k] for k in d if k not in ('outcomes','findings','verifications','claims')}, sort_keys=False, width=200)[:6000])
"
```

```
['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'outcomes', 'findings', 'verifications']
schema_version : 3
id : karlsson-2009-01
datasets list 1
paper : doi:10.1038/nn.2344
date : 2026-12-14
entry : karlsson-2009
provenance dict 4
outcomes list 44
findings list 9
verifications list 2
schema_version: 3
id: karlsson-2009-01
datasets:
- archive: crcns
  id: hc-6
  version: unversioned
  doi: 10.6080/K0NK3BZJ
  relation: primary
paper: doi:10.1038/nn.2344
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml;d=yaml.safe_load(open('attempts/karlsson-2009-01.yaml'))
print(yaml.safe_dump(d['findings'], sort_keys=False, width=160))
for o in d['outcomes']:
  print('-', o.get('claim'), o.get('outcome'), o.get('reason',''), 'assumed' if o.get('assumed') else '', o.get('data',''))
"
```

```
- kind: metadata_error
  about: data
  severity: minor
  notebook: reproduce_karlsson_2009.ipynb
  output: finding-mirrored-track
  statement: 'In Con and Bon the track coordinates of the task files (task linearcoord) are mirrored in x with respect to the positions: the positions lie a median
    29 to 100 cm from the stored track, and 4 to 5 cm from it after mirroring about x = 320 * cmperpixel. Fra''s coordinates fit the positions as stored. The data
    description says these coordinates are not likely to be useful outside the laboratory, and does not give the frame.'
- kind: metadata_insufficient
  about: data
  severity: minor
  notebook: reproduce_karlsson_2009.ipynb
  output: finding-undocumented-epochs
  statement: Bon day 5 holds nine epochs of positions and LFP, while its task file describes seven; the two extra epochs (9054 to 10125 s and 10200 to 10862 s) have
    no type or environment.
- kind: other
  about: data
  severity: minor
  notebook: reproduce_karlsson_2009.ipynb
  output: finding-swr-artefacts
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml;d=yaml.safe_load(open('attempts/karlsson-2009-01.yaml'))
o=d['outcomes'][8]; print(list(o.keys()))
for v in d['verifications']:
  print({k:(v[k] if not isinstance(v[k],(list,dict)) else len(v[k])) for k in v})
  for k in v:
    if isinstance(v[k],list) and v[k] and isinstance(v[k][0],dict): print(k, list(v[k][0].keys()))
"
```

```
['claim', 'outcome', 'notebook', 'output', 'measured', 'notes', 'deviations', 'assumed']
{'date': '2026-12-14', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "Round 1. The executed notebook of the first run with the conclusion cells and the summary removed, the helper module replay.py and the claims file, with the paper's full text and supplements (it rendered Supplementary Fig. 2). The verifier tested r2_and_cov, track_distance, pair_points, _events, decode_event and shuffle_p on synthetic inputs and checked the bucket for the blocked claim. It had no attempt record. Its report is transcripts/karlsson-2009/verifier-1-report.md. Problems 4, 5 and 8 are answered here: rest epochs with large LFP artefacts are now excluded and the day statistics leave them out; Fra's CA2 and DG units are stated as an assumption with a CA1 and CA3 variant shown for every fraction table and pairwise claim (the 7 Hz cut does remove units, for example Bon day 6 67 to 64, so O5 is not idle); the helper's docstring now describes the speed as the data set's smooth-v column.", 'results': 44}
results ['claim', 'agrees', 'outcome', 'reason', 'response']
{'date': '2026-12-15', 'kind': 'agent', 'by': 'Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)', 'reviewed': "Round 2. The full executed notebook of the revision after round 1, with its conclusion cells and summary, the helper module replay.py, the claims file, the attempt record and the paper. Its report is transcripts/karlsson-2009/verifier-2-report.md. It agrees with all 44 outcomes. No finding in the record is rated critical, and the verifier found none should be: it checked findings 1, 2, 3, 4, 5 and 7 against cells 9, 11, 13, 5, 136 and 7 and agreed that minor is right; findings 6, 8 and 9 are about the paper. Its remaining points are answered here. The README now gives one row per claim, the candid
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml;d=yaml.safe_load(open('attempts/karlsson-2009-01.yaml'))
for v in d['verifications']:
  r=v['results']; print(sum(1 for x in r if x['agrees']), 'agree')
  for x in r:
    if not x['agrees']: print('  ', x['claim'], x['outcome'])
"; ls questions/karlsson-2009.yaml && cat questions/karlsson-2009.yaml | head -60
```

```
33 agree
   e1-local-replay-first-run partially_reproduced
   rest-awake-e1-replay partially_reproduced
   rest-awake-e1-replay-per-animal not_reproduced
   fig3c-fewer-cells-quiescent not_reproduced
   e2-remote-replay-of-e1 partially_reproduced
   e2-immobility-cutoffs not_reproduced
   fig4m-pairwise-e1-in-e2 not_reproduced
   rest4-e1-decline not_reproduced
   rest4-pairwise-no-decline partially_reproduced
   instability-control partially_reproduced
   different-tetrode-control not_reproduced
44 agree
questions/karlsson-2009.yaml
# Questions from attempt karlsson-2009-01 (author revision after verifier round 1, 2026-12-14) about
# the claims file claims/karlsson-2009.yaml. Each is asked under docs/protocol.md, "Hand over for
# verification", on a point the verifier reported. The attempt applied the criteria as written.
dataset: crcns:hc-6
paper: doi:10.1038/nn.2344
questions:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml;d=yaml.safe_load(open('attempts/karlsson-2009-01.yaml'))
for o in d['outcomes']:
  print('##', o['claim'], o['outcome']); print('MEASURED', o.get('measured')); print('NOTES', o.get('notes')); print('DEV', o.get('deviations')); print()
" > $TMPDIR/out.txt; wc -c $TMPDIR/out.txt
```

```
120614 /tmp/claude-1001/out.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/out.txt"
}
```

```
1	## behavior-alternation partially_reproduced
2	MEASURED None
3	NOTES Partially reproduced. Outbound performance is above chance (binomial p < 0.05) on 18 of 19 animal-days from the second E1 day. Inbound performance is at least 0.90 on 16 of 22 animal-days and at least 0.95 on 15; it is 0.62 to 0.81 on the first E1 day of each animal and 0.87 to 0.89 on three later days, so it is not nearly 100% on all days under either reading. A well visit is an entry within 10 cm of a well along the linear track; per-day values are printed.
4	DEV ['The days of Supplementary Fig. 2 that are in the data set are used: Con 3, Bon 8 and Fra 11 of 12 (Fra\'s experiment day 18 is not in the data set; on experiment day 9, file day 4, Fra\'s Rest 1 is typed "failed sleep" and has no positions, so that epoch is not analysed).', 'Well zones of 10 cm are a standard choice; the paper gives none.']
5	
6	## figs3-distinct-representations reproduced
7	MEASURED None
8	NOTES Reproduced. Overlap within E1 (mean 0.704, 292 cell-days) is much higher than between E1 and E2 (mean 0.142, 402 cell-days); rank-sum p = 4.7e-92, t-test p = 3.5e-165.
9	DEV ["Putative interneurons are excluded as units with a mean rate of 7 Hz or more over the day (assumption, claims file O5 b; 5 and 10 Hz shown); every clustered unit is taken as a stable cluster. Fra's units labelled CA2 or DG are included (assumption: the paper describes CA3 and CA1 recordings and does not mention these labels); the main results with CA1 and CA3 units only are shown as a variant.", 'The days of Supplementary Fig. 2 that are in the data set are used: Con 3, Bon 8 and Fra 11 of 12 (Fra\'s experiment day 18 is not in the data set; on experiment day 9, file day 4, Fra\'s Rest 1 is typed "failed sleep" and has no positions, so that epoch is not analysed).', 'E1 against E2 overlap uses the pooled E1 maps; overlap from Methods paragraph 8.']
10	
11	## e1-local-replay-first-run partially_reproduced
12	MEASURED [0.4077, 260]
13	NOTES Partially rep
[... 85 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import yaml;d=yaml.safe_load(open('attempts/karlsson-2009-01.yaml'))
for o in d['outcomes'][20:]:
  print('##', o['claim'], o['outcome']); print('NOTES', o.get('notes')); print()
"
```

```
## ca3-ca1-awake-gt-quiescent reproduced
NOTES Reproduced with same-SWR pairs, resting on the assumptions of the record. Main reading, all E1 cells: CA3 awake 0.098 against quiescent 0.024 (p = 1.8e-25), CA1 0.073 against 0.046 (p = 2.5e-17); E1-only cells give p = 9.1e-21 and 3.6e-15. With any SWR spikes within 500 ms (O7 b) the CA3 difference vanishes (all E1 cells, p = 0.30). With same-SWR pairs the criterion holds under the main reading and statistics over the day for both cell sets and under the mean-speed reading for E1-only cells; under O1 b it fails (all E1 cells, CA1 p = 0.0033; E1-only cells, CA3 p = 2.3e-09).

## joint-replay-counts not_reproduced
NOTES Not reproduced. 8 events (main reading, O1 a; 10 under O1 b) are significant for both E1 and E2, against 24 +/- 2.4; over all readings the count is 6 to 12. Run under every reading of O1, O3, O4 and O5.

## joint-replay-pvalues-uncorrelated reproduced
NOTES Reproduced. Over 50 events candidate for both tracks, R of -log10 p = -0.008, p = 0.96.

## e1-pvalue-vs-e2-cells reproduced
NOTES Reproduced. R = 0.090, p = 0.53 (n = 50).

## e1-replay-direction-in-e1 reproduced
NOTES Reproduced. 206 of 245 significant local events with the animal within 5 cm of a well move away from it (0.841), within 0.795 +/- 0.080, more than half at binomial p = 6.6e-29; the other readings give 0.824 to 0.838.

## e1-replay-direction-in-e2 not_reproduced
NOTES Not reproduced. 67 of 111 E1 replays in E2 (0.604) move away from the corresponding E1 location, more than half by the one-sided test (z p = 0.013, binomial p = 0.018); 10 cm zone: 68/112, binomial p = 0.015. The fraction is above 0.538 + 0.054.

## joint-replay-direction-uncorrelated reproduced
NOTES Reproduced, on few events. Over 8 joint events, R of the direction codes = 0.577, p = 0.13. With 8 events the test has little power.
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -40 claims/karlsson-2009.yaml; grep -n "^  *figure:\|^  *where:\|^  *location:" claims/karlsson-2009.yaml | head -50; python -c "
import yaml;d=yaml.safe_load(open('claims/karlsson-2009.yaml'));print([k for k in d if k!='claims']); print(list(d['claims'][0].keys()))
for c in d['claims']: print(c['id'], '|', c.get('source') or c.get('figure') or c.get('location'))"
```

```
# Claims for Karlsson & Frank (2009), Nature Neuroscience 12, 913-918, "Awake replay of remote
# experiences in the hippocampus", doi:10.1038/nn.2344, on CRCNS data set hc-6.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-14,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record as deposited in PubMed Central (PMC2750914, open access),
# from Europe PMC full-text XML: main text, Methods and figure legends of Figures 1 to 5. The
# supplement NIHMS113938-supplement-1.pdf (Supplementary Figures 1 to 15 with legends,
# Supplementary Table 1, Supplementary Results) and supplement-2.pdf (Supplementary Clusters
# legends), as extracted text. No PDF page could be rendered in this run, so figures were not
# read; every number below is from the text, the legends or Supplementary Table 1, whose
# extracted text is in reading order. Supplementary Figure 2 (the recording schedule per animal
# and day) is an image only, so the number of days per animal is not known from the text read.
# The CRCNS data description (paper/hc-6.data-description.txt) was read for what the deposit is
# meant to hold only; no claim comes from it.
#
# Code: the paper links no code. Analyses used "custom software written in Matlab" (Methods,
# Analysis of neural data, paragraph 1), not published with it. Every method below comes from
# the paper and its supplement.
#
[... 66 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/karlsson-2009-01.md",
 "content": "# karlsson-2009, Karlsson et al. 2009\n\nNineteen claims reproduced on the dataset, nine partially, fifteen not\nreproduced and one blocked, `isolation-distance-control`, for missing data. 42\noutcomes rest on an assumption: that the SWR tetrodes are the CA1 and CA3\ntetrodes with clustered units that day, that interneurons are units with a mean\nrate of 7 Hz or more, that Fra's units labelled CA2 and DG are included, that\nrest epochs with large artefacts are excluded, that a shuffle tying the event's\nR2 counts against the event, and the main readings of the open details. The\nfirst verification round agreed with 33 of the 44 outcomes; the author took four\nof its outcomes (`e1-local-replay-first-run` and `instability-control` as\npartially reproduced, `fig4m-pairwise-e1-in-e2` and `rest4-e1-decline` as not\nreproduced), kept five, and moved `rest-awake-e1-replay-per-animal` and\n`fig3c-fewer-cells-quiescent` to reproduced where the verifier gave not\nreproduced. The second round agreed with all 44, and nothing was proposed after\nit, so there was no third round. CRCNS keeps no versions, so the record gives\n`unversioned` with the MD5 sums of `checksums.md5`. The paper, Karlsson and\nFrank, \"Awake replay of remote experiences in the hippocampus\" (Nature\nNeuroscience 12:913-918), records CA3 and CA1 in three rats that run two\nW-tracks, E1 and E2, with sessions in a rest box between, and reports that\nduring awake SWRs place cell sequences replay the current track and, while the\nanimal is in E2, the remote E1, that awake replay is stronger than replay in\nquiescent rest, that CA3 replay is stronger than CA1, and that the first cell of\nan E1 replay in E2 has a higher local E2 firing rate than the last. The claims\nwere written from the version of record (PMC2750914) and the text of both\nsupplements, with no figure rendered; the paper links no code (custom Matlab),\nand seven details are left open (O1 to O7), among them SWR detection, the replay\nregression, which E1 map is used outside E1 and whether the two spikes of a pair\nfall in the same SWR. The dataset's Con, Bon and Fra are animals 1 to 3, as a\nrendering of Supplementary Fig. 2 confirmed, and 3, 8 and 11 of Fra's 12 days\nare used. Replay is well above 5% in every condition: the first E1 run gives 106\nof 260 candidates (0.408), below 0.47 - 0.047 under every reading, the second\nrun 0.465, awake rest 0.397 and E1 replay in E2 121 of 278 (0.435), the last\nthree within tolerance. Quiescent replay is as frequent as awake (0.378 against\n0.397, p = 0.63), and 73 of 255 E1 place cells fire at higher rates in quiescent\nthan awake SWRs, so Figures 3a and 3b are not reproduced; Figure 3c reproduces\nonly with all SWRs (p = 3.0e-11), and Figure 3d is partial, with awake R2 above\nboth quiescent values but no reading putting all three within tolerance. CA3\nexceeds CA1 (0.215 against 0.118). The pairwise R2 of E1-only cells in E2 (0.114\nagainst 0.1736), the joint replay count (8 against 24), the decline of E1 replay\nin Rest 4 (p = 0.30) and the first-cell tests of Figure 5 and Supplementary\nFigs 11 and 12 (E2 p = 0.46) are not reproduced. Candidate events are 24% to 63%\nof the paper's, while the E1 place cells (255 against 244) and the rest box SWRs\nare about as many, and several reproduced outcomes hold under few readings:\n`rest4-replay-both-environments` under 1 of 36 on 36 and 32 candidates,\n`e2-local-replay-of-e2` under 4 of 18 and `rest-awake-e1-replay-per-animal` only\nwith the arms laid end to end. Round 1 found that the shuffle test passed 0.30\nof random posteriors with 3 decoded bins because ties counted for the event,\nthat two of Fra's days were missing, that candidates were about half the\npaper's, that artefacts were not rejected, that Fra's CA2 and DG units were\nincluded without saying so, and that several claims ran only the main reading;\nin reply ties count against the event and the chance level is printed, Fra's\nexperiment day 9 was added and day 18 shown to be absent, artefact epochs were\nexcluded, a CA1 and CA3 variant was shown, every reading was run, and two\nquestions went to a reader in `questions/karlsson-2009.yaml` (the five-spike\ncomparison and the tie rule). Round 2 found sentences the outputs did not\nsupport, on Figures 3c and 3d, the different-tetrode control and the README's\ncandidate counts, streaming time and table, which were corrected. Its lead on\nthe candidate deficit, that at any speed the E1-run candidates are 561 and 587\nagainst 612 and 717, was not followed, as the rest box and E2 deficits remain at\nany speed, and the deficit is unexplained. The notebook ran in 16.5 to 19.3 min\nat first, about 15 of them streaming, with peak memory 3 GB, and 1814 s at the\nend. During development the first EEG pass took 35 min, float16 envelopes\noverflowed and Bon day 5's extra epochs broke the per-day SWR detection, all\nfixed; nothing failed in the final run.\n\nAll six findings about the data are rated minor. The spike files hold one\namplitude per spike, on the highest variance channel, not the four-channel peak\namplitudes and widths used for clustering, so the isolation distance control\ncannot be computed. In nine Fra rest epochs and one Bon epoch (day 4 Rest 3, 11\nof 18 tetrodes) large artefacts raise the ripple-band envelope SD to 3.2 to 15.3\ntimes the tetrode's median over the day, so the paper's threshold finds almost\nno SWRs there, and with statistics over the day detection is suppressed on the\nwhole day; the dataset does not mark artefacts. Fra's units carry area labels\nCA2 (7 to 24 per day) and DG (up to 2), while the paper describes CA3 and CA1\nonly, and the dataset has no cell-layer label for tetrodes or cell-type label\nfor units, both of which the paper's selection uses. Supplementary Fig. 2 shows\nFra on 12 E1 days, experiment days 7 to 18, and the dataset holds days 7 to 17\nonly; on experiment day 9 Rest 1 is typed \"failed sleep\" and its position\nrecord is empty. In Con and Bon the track coordinates of the task files are\nmirrored in x with respect to the positions, which lie a median 29 to 100 cm\nfrom the stored track and 4 to 5 cm from it after mirroring, and Bon day 5 holds\nnine epochs of positions and LFP where its task file describes seven. In the\npaper, the bin-order shuffle test takes 5% as chance, but with the rate maps\ngiven to the cells in a random order 15% to 18% of candidate events pass (21% to\n23% for events of 8 or more decoded bins), and the cell-identity shuffle the\npaper says gave similar results finds 16% to 19% significant against 39% to 43%\nfor the bin-order test; the Supplementary Fig. 11 legend's first and last cells\nare those of Figure 5, yet it prints p < 0.01 where the main text prints p <\n0.002. Six questions are put to the paper's authors: how SWRs were detected\n(the span of the envelope statistics, the cell-layer tetrodes and artefact\nrejection), how location and bin number entered the replay regression, which E1\nrun gave the place fields outside the E1 runs, how interneurons were separated\nand whether units labelled CA2 or DG were included, whether both spikes of a\npair had to fall in the same SWR, and whether a tied shuffle counted for or\nagainst the event.\n\nThe author's points on the protocol: docs/archives/crcns.md assumes zip files,\nwhile hc-6 is one tar.gz per animal that cannot be opened in place and was\nstreamed twice; developing on a subset does not work when every read streams a\n1.7 to 4.9 GB file, and reduced arrays were cached in `$TMPDIR` during\ndevelopment only; seeds are per claim while one significance test feeds many\nclaims; running every reading gives 32 or more combinations; several criteria\njudge only the fraction while `expected` also lists an event count; the rule\nfor `assumed` is unclear when the criterion says \"under one reading\"; an\nabsence claim judged on the paper's test alone has a measure with two readings\nthat disagree, and one was adopted as an assumption; it does not say whether a\nclaim whose direction holds but whose p threshold fails is partial, and partial\nwas used; and editing a markdown conclusion invalidates the run stamp, so\nwriting the conclusions cost two extra runs of 17 to 20 min.\n"
}
```

```
File created successfully at: docs/pilot-notes/karlsson-2009-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/karlsson-2009-01.md",
 "old_string": "rendering of Supplementary Fig. 2 confirmed, and 3, 8 and 11 of Fra's 12 days\nare used.",
 "new_string": "rendering of Supplementary Fig. 2 confirmed, on 3, 8 and 11 days (Fra's twelfth\nis not in the dataset)."
}
```

```
The file docs/pilot-notes/karlsson-2009-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/karlsson-2009-01.md",
 "content": "In this data, awake replay held up: place cell sequences of the first track replayed during sharp-wave ripples on that track, in the rest box and while the rats ran the second track, and CA3 replay was stronger than CA1. The claim that awake replay outdoes quiescent replay held only in part: awake ripples activated more cells and carried stronger pairwise structure, but quiescent events replayed as often, and most place cells fired more in awake ripples, the reverse of the paper. The higher local firing of the first cell in remote replay, the pairwise structure in the second track and the decline of replay in the final rest did not reproduce. The attempt found only 24% to 63% of the paper's candidate events, which points to event definitions the paper does not give. The spike-sorting controls gave mixed results, and isolation distance could not be computed from the deposited spike features.\n"
}
```

```
File created successfully at: summaries/karlsson-2009-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/karlsson-2009-01.md
```

```
152 summaries/karlsson-2009-01.md
```

**Agent calls Write**

```json
{
 "file_path": "summaries/karlsson-2009-01.md",
 "content": "Awake replay held up in this data: first-track place cell sequences replayed during ripples on that track, in the rest box and on the second track, and CA3 replay was stronger than CA1. Stronger awake than quiescent replay held only in part, as quiescent events replayed as often and most cells fired more in awake ripples, the reverse of the paper. The higher local firing of the first cell in remote replay, pairwise structure on the second track and the decline of replay in the final rest did not reproduce. The attempt found only 24% to 63% of the paper's candidate events, which points to event definitions the paper does not give. Spike-sorting controls were mixed, and isolation distance could not be computed from the deposited spike features.\n"
}
```

```
The file summaries/karlsson-2009-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/karlsson-2009-01.md; grep -n -- '—\|rather' docs/pilot-notes/karlsson-2009-01.md summaries/karlsson-2009-01.md; git status --short
```

```
128 summaries/karlsson-2009-01.md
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
?? docs/pilot-notes/karlsson-2009-01.md
?? scripts
?? summaries/karlsson-2009-01.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/karlsson-2009-01.md",
 "old_string": "Spike-sorting controls were mixed, and isolation distance could not be computed from the deposited spike features.",
 "new_string": "Spike-sorting controls were mixed, and one could not be computed from the deposited spikes."
}
```

```
The file summaries/karlsson-2009-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/karlsson-2009-01.md
```

```
126 summaries/karlsson-2009-01.md
```

**Agent calls Write**

```json
{
 "file_path": "summaries/karlsson-2009-01.md",
 "content": "Awake replay held up in this data: first-track place cell sequences replayed during ripples on that track, in the rest box and on the second track, and CA3 replay exceeded CA1. Stronger awake than quiescent replay held only in part, as quiescent events replayed as often and most cells fired more in awake ripples, the reverse of the paper. The first cell's higher local firing in remote replay, pairwise structure on the second track and the decline of replay in the final rest did not reproduce. The attempt found only 24% to 63% of the paper's candidate events, which points to event definitions the paper does not give. Spike-sorting controls were mixed, one untestable without the clustering features.\n"
}
```

```
The file summaries/karlsson-2009-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/karlsson-2009-01.md
```

```
118 summaries/karlsson-2009-01.md
```

**Agent**

The two files are written, and no other file was changed. `targets/dandisets.json` has no entry for CRCNS hc-6, so the notes leave out the CatalystNeuro sentence. Neither file is committed. Untracked dotfiles at the repo root (`.bashrc`, `.idea`, `scripts/` and others) were already there, and I left them alone.

`docs/pilot-notes/karlsson-2009-01.md`:

# karlsson-2009, Karlsson et al. 2009

Nineteen claims reproduced on the dataset, nine partially, fifteen not reproduced and one blocked, `isolation-distance-control`, for missing data. 42 outcomes rest on an assumption: that the SWR tetrodes are the CA1 and CA3 tetrodes with clustered units that day, that interneurons are units with a mean rate of 7 Hz or more, that Fra's units labelled CA2 and DG are included, that rest epochs with large artefacts are excluded, that a shuffle tying the event's R2 counts against the event, and the main readings of the open details. The first verification round agreed with 33 of the 44 outcomes; the author took four of its outcomes (`e1-local-replay-first-run` and `instability-control` as partially reproduced, `fig4m-pairwise-e1-in-e2` and `rest4-e1-decline` as not reproduced), kept five, and moved `rest-awake-e1-replay-per-animal` and `fig3c-fewer-cells-quiescent` to reproduced where the verifier gave not reproduced. The second round agreed with all 44, and nothing was proposed after it, so there was no third round. CRCNS keeps no versions, so the record gives `unversioned` with the MD5 sums of `checksums.md5`. The paper, Karlsson and Frank, "Awake replay of remote experiences in the hippocampus" (Nature Neuroscience 12:913-918), records CA3 and CA1 in three rats that run two W-tracks, E1 and E2, with sessions in a rest box between, and reports that during awake SWRs place cell sequences replay the current track and, while the animal is in E2, the remote E1, that awake replay is stronger than replay in quiescent rest, that CA3 replay is stronger than CA1, and that the first cell of an E1 replay in E2 has a higher local E2 firing rate than the last. The claims were written from the version of record (PMC2750914) and the text of both supplements, with no figure rendered; the paper links no code (custom Matlab), and seven details are left open (O1 to O7), among them SWR detection, the replay regression, which E1 map is used outside E1 and whether the two spikes of a pair fall in the same SWR. The dataset's Con, Bon and Fra are animals 1 to 3, as a rendering of Supplementary Fig. 2 confirmed, on 3, 8 and 11 days (Fra's twelfth is not in the dataset). Replay is well above 5% in every condition: the first E1 run gives 106 of 260 candidates (0.408), below 0.47 - 0.047 under every reading, the second run 0.465, awake rest 0.397 and E1 replay in E2 121 of 278 (0.435), the last three within tolerance. Quiescent replay is as frequent as awake (0.378 against 0.397, p = 0.63), and 73 of 255 E1 place cells fire at higher rates in quiescent than awake SWRs, so Figures 3a and 3b are not reproduced; Figure 3c reproduces only with all SWRs (p = 3.0e-11), and Figure 3d is partial, with awake R2 above both quiescent values but no reading putting all three within tolerance. CA3 exceeds CA1 (0.215 against 0.118). The pairwise R2 of E1-only cells in E2 (0.114 against 0.1736), the joint replay count (8 against 24), the decline of E1 replay in Rest 4 (p = 0.30) and the first-cell tests of Figure 5 and Supplementary Figs 11 and 12 (E2 p = 0.46) are not reproduced. Candidate events are 24% to 63% of the paper's, while the E1 place cells (255 against 244) and the rest box SWRs are about as many, and several reproduced outcomes hold under few readings: `rest4-replay-both-environments` under 1 of 36 on 36 and 32 candidates, `e2-local-replay-of-e2` under 4 of 18 and `rest-awake-e1-replay-per-animal` only with the arms laid end to end. Round 1 found that the shuffle test passed 0.30 of random posteriors with 3 decoded bins because ties counted for the event, that two of Fra's days were missing, that candidates were about half the paper's, that artefacts were not rejected, that Fra's CA2 and DG units were included without saying so, and that several claims ran only the main reading; in reply ties count against the event and the chance level is printed, Fra's experiment day 9 was added and day 18 shown to be absent, artefact epochs were excluded, a CA1 and CA3 variant was shown, every reading was run, and two questions went to a reader in `questions/karlsson-2009.yaml` (the five-spike comparison and the tie rule). Round 2 found sentences the outputs did not support, on Figures 3c and 3d, the different-tetrode control and the README's candidate counts, streaming time and table, which were corrected. Its lead on the candidate deficit, that at any speed the E1-run candidates are 561 and 587 against 612 and 717, was not followed, as the rest box and E2 deficits remain at any speed, and the deficit is unexplained. The notebook ran in 16.5 to 19.3 min at first, about 15 of them streaming, with peak memory 3 GB, and 1814 s at the end. During development the first EEG pass took 35 min, float16 envelopes overflowed and Bon day 5's extra epochs broke the per-day SWR detection, all fixed; nothing failed in the final run.

All six findings about the data are rated minor. The spike files hold one amplitude per spike, on the highest variance channel, not the four-channel peak amplitudes and widths used for clustering, so the isolation distance control cannot be computed. In nine Fra rest epochs and one Bon epoch (day 4 Rest 3, 11 of 18 tetrodes) large artefacts raise the ripple-band envelope SD to 3.2 to 15.3 times the tetrode's median over the day, so the paper's threshold finds almost no SWRs there, and with statistics over the day detection is suppressed on the whole day; the dataset does not mark artefacts. Fra's units carry area labels CA2 (7 to 24 per day) and DG (up to 2), while the paper describes CA3 and CA1 only, and the dataset has no cell-layer label for tetrodes or cell-type label for units, both of which the paper's selection uses. Supplementary Fig. 2 shows Fra on 12 E1 days, experiment days 7 to 18, and the dataset holds days 7 to 17 only; on experiment day 9 Rest 1 is typed "failed sleep" and its position record is empty. In Con and Bon the track coordinates of the task files are mirrored in x with respect to the positions, which lie a median 29 to 100 cm from the stored track and 4 to 5 cm from it after mirroring, and Bon day 5 holds nine epochs of positions and LFP where its task file describes seven. In the paper, the bin-order shuffle test takes 5% as chance, but with the rate maps given to the cells in a random order 15% to 18% of candidate events pass (21% to 23% for events of 8 or more decoded bins), and the cell-identity shuffle the paper says gave similar results finds 16% to 19% significant against 39% to 43% for the bin-order test; the Supplementary Fig. 11 legend's first and last cells are those of Figure 5, yet it prints p < 0.01 where the main text prints p < 0.002. Six questions are put to the paper's authors: how SWRs were detected (the span of the envelope statistics, the cell-layer tetrodes and artefact rejection), how location and bin number entered the replay regression, which E1 run gave the place fields outside the E1 runs, how interneurons were separated and whether units labelled CA2 or DG were included, whether both spikes of a pair had to fall in the same SWR, and whether a tied shuffle counted for or against the event.

The author's points on the protocol: docs/archives/crcns.md assumes zip files, while hc-6 is one tar.gz per animal that cannot be opened in place and was streamed twice; developing on a subset does not work when every read streams a 1.7 to 4.9 GB file, and reduced arrays were cached in `$TMPDIR` during development only; seeds are per claim while one significance test feeds many claims; running every reading gives 32 or more combinations; several criteria judge only the fraction while `expected` also lists an event count; the rule for `assumed` is unclear when the criterion says "under one reading"; an absence claim judged on the paper's test alone has a measure with two readings that disagree, and one was adopted as an assumption; it does not say whether a claim whose direction holds but whose p threshold fails is partial, and partial was used; and editing a markdown conclusion invalidates the run stamp, so writing the conclusions cost two extra runs of 17 to 20 min.

`summaries/karlsson-2009-01.md` (118 words):

Awake replay held up in this data: first-track place cell sequences replayed during ripples on that track, in the rest box and on the second track, and CA3 replay exceeded CA1. Stronger awake than quiescent replay held only in part, as quiescent events replayed as often and most cells fired more in awake ripples, the reverse of the paper. The first cell's higher local firing in remote replay, pairwise structure on the second track and the decline of replay in the final rest did not reproduce. The attempt found only 24% to 63% of the paper's candidate events, which points to event definitions the paper does not give. Spike-sorting controls were mixed, one untestable without the clustering features.

## End of run

28 turns, 3 minutes, $1.42 at API prices, result: success.
