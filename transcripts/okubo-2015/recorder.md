# okubo-2015 · recorder · run 52219738943

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5); do echo "== $f"; cat $f; done; echo; echo ==== ; python tools/readme_row.py okubo-2015; ls -la transcripts/okubo-2015 summaries | head -60; wc attempts/okubo-2015-01.yaml claims/okubo-2015.yaml transcripts/okubo-2015/*report.md
```

**Agent calls Bash**

```bash
cat attempts/okubo-2015-01.yaml
```

**Agent calls Bash**

```bash
cat claims/okubo-2015.yaml; grep -n -B3 -A25 'am-3"' targets/dandisets.json
```

```
<persisted-output>
Output too large (40.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e279bc79-e573-4eeb-853e-b9874b57aaba/tool-results/b2sf0dpne.txt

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
Output too large (69.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e279bc79-e573-4eeb-853e-b9874b57aaba/tool-results/b0ptq2am2.txt

Preview (first 2KB):
# Claims for Okubo, Mackevicius, Payne, Lynch & Fee (2015), "Growth and splitting of neural
# sequences in songbird vocal development", Nature 528, 352-357, doi:10.1038/nature15741, tested on
# CRCNS am-3 ("Single-unit extracellular recordings of projection neurons in the premotor cortical
# area HVC of juvenile male zebra finches during singing").
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-09,
# protocol pilot-14 as stated in docs/protocol.md.
#
# Text read. The version of record (paper/10.1038-nature15741.txt, extracted from the publisher's
# PDF): main text, figure legends, Methods and the legends of Extended Data Figures 1 to 10. The
# Supplementary Information is the model code (read, below) and Supplementary Videos 1 and 2
# (not supplied; no claim rests on them alone). The PDF could not be rendered in this run (no PDF
# renderer installed), so figures were read only from their legends and the Results sentences
# that cite them. In Fig. 1f, Fig. 1g and Extended Data Fig. 1c the extracted text shows the
# significance stars but not which stage each belongs to; the claims that use them say so.
#
# Code. The paper's Supplementary Information holds HVCModelCode (MATLAB, by E. Mackevicius,
[... 10 more lines not kept]
```

```
<persisted-output>
Output too large (107.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e279bc79-e573-4eeb-853e-b9874b57aaba/tool-results/bbub4nb1o.txt

Preview (first 2KB):
schema_version: 3
id: okubo-2015-01
datasets:
- archive: crcns
  id: am-3
  version: unversioned
  doi: 10.6080/K01N7Z2Z
  relation: primary
paper: doi:10.1038/nature15741
date: '2026-11-09'
entry: okubo-2015
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 32 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/e279bc79-e573-4eeb-853e-b9874b57aaba/tool-results/b2sf0dpne.txt"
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
[... 572 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 attempts/okubo-2015-01.yaml
```

```
schema_version: 3
id: okubo-2015-01
datasets:
- archive: crcns
  id: am-3
  version: unversioned
  doi: 10.6080/K01N7Z2Z
  relation: primary
paper: doi:10.1038/nature15741
date: '2026-11-09'
entry: okubo-2015
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-14
  runner:
[... 416 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 attempts/okubo-2015-01.yaml | head -c 29000
```

```
ble-detection rule).
  - The dataset's labels are Latin letters; a to e are read as alpha to epsilon and capitals as the adult syllables,
    following the Methods' labelling scheme (Syllable classification and labelling).
  - The 8 pairs are not listed in the paper. Used here, bird 1 beta/gamma and B/D, bird 2 alpha/beta, bird 4 b/d
    and c/d, bird 5 a/b (assumed by analogy with bird 2's bout-onset differentiation), bird 6 every pair of its
    labels in turn (its pair is not given); bird 3 cannot be paired. That makes 7 pairs, against 8.
  - Bird 3's syllables carry no labels in the dataset (one neuron of 19 has them).
  assumed: true
- claim: all-birds-shared-decrease
  outcome: reproduced
  notebook: reproduce_okubo_2015.ipynb
  output: claim:all-birds-shared-decrease
  notes: Double-detection rule. Boundary reading (a), CMH P = 5.2e-05 (8.0e-05 with continuity correction), pooled
    shared fraction 0.314 early and 0.210 late; reading (b), P = 3.0e-06 (5.0e-06), 0.378 and 0.178. Unadjusted
    P = 1.2e-07; margin rule 1.3e-04. Paper P = 3e-6. The CMH P is below 0.05 in all 22 changed settings of the
    rule.
  deviations:
  - The paper adjusted the shared/specific test interval by visual inspection 'if necessary to avoid the same burst
    being detected twice (that is, being associated with an offset of one syllable and an onset of the next syllable)'
    (Methods, Shared and specific neurons); this cannot be repeated. Assumed here, as the rule closest to that passage
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58001 attempts/okubo-2015-01.yaml | head -c 29000
```

```
015.ipynb
  output: claim:model-ed10ad-bout-onset
  notes: Iteration 600, 51 neurons specific to the bout-onset syllable, 39 to later syllables, 0 shared; shared
    fraction 0.60 at iteration 130.
  deviations:
  - The model runs on a Python port of the paper's MATLAB code (hvcmodel.py) with NumPy's generator and the code's
    seeds; MATLAB's random numbers cannot be reproduced, so no run is identical to the published figures.
- claim: model-ed10eh-motif
  outcome: not_reproduced
  notebook: reproduce_okubo_2015.ipynb
  output: claim:model-ed10eh-motif
  notes: 'Reading (a) (alternating run''s counts and thresholds, seed 9038): at iteration 2,500 the three seed groups
    have 32, 11 and 17 specific neurons and none participates in all three, but 13 participate in two (shared fraction
    0.18), so the daughter sequences are not non-overlapping. Reading (b), RunHVC_split_intoThree.m of github.com/emackev/HVCModelCode
    at commit 05dc96b (seed 210): 9, 8 and 27 specific and 18 in two groups (0.29); the script''s own raster classes
    count the same 18 as shared by two. Of five further seeds, two runs of reading (a) separate fully (seeds 4 and
    5) and none of reading (b) (4 to 33 in two groups). A threshold of more than one firing changes the counts by
    at most one neuron. In both readings the groups get 4, 3 and 3 pulses per iteration, as in the GitHub script.'
  deviations:
  - The model runs on a Python port of the paper's MATLAB code (hvcmodel.py) with NumPy's generator and the code's
[... 401 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +87001 attempts/okubo-2015-01.yaml
```

```
and disagrees with ed2qr-pairs-independent; it also disputes the blocked reason of ed5-shared-acoustic-difference.
    It found no misreading of the paper in the claims file that changes an outcome, so no question was added for
    a reader. In reply, its text corrections were made, the sensitivity check of the double-detection rule and the
    listings it asked for were added, and the notebook was re-run; every number it reviewed is unchanged. Report
    in transcripts/okubo-2015/verifier-2-report.md.
  results:
  - claim: counts-neurons-birds
    agrees: true
    outcome: reproduced
    reason: '"I agree with 41 of the 42 stated outcomes." The report gives no further reason for this claim.'
    response: No change of outcome.
  - claim: ed1a-stage-age
    agrees: true
    outcome: reproduced
    reason: Agrees. The summary's "a stage, 'young adult' ..., that the paper counts as motif" is "an inference
      from matching counts. The record says correctly that the paper does not define the stage."
    response: No change of outcome. The summary now says the paper does not define the stage and that counting it
      as motif gives the paper's number.
  - claim: fig1-subsong-locking
    agrees: true
[... 320 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/readme_row.py | head -80; grep -n "| Dataset" -B12 -A3 README.md | cut -c1-600; cat summaries/README.md; for f in abramson-2023 aimon-2019 aksenov-2026 adams-2017 agarwal-2018; do cat summaries/$f-01.md; echo; done; python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/okubo-2015-01.yaml'));c=yaml.safe_load(open('claims/okubo-2015.yaml'))
d={x['id']:x for x in c['claims']}
for o in a['outcomes']:
  x=d[o['claim']];print(o['claim'],o['outcome'],o.get('blocked_by',''),'ASSUMED' if o.get('assumed') else '',{k:v for k,v in x.items() if k in('data','kind','with_inputs','with_labels','added_by')})
E
python - <<'E'
import json
t=json.load(open('targets/dandisets.json'))
def w(o):
  if isinstance(o,dict):
    if 'am-3' in [str(v) for v in o.values()] or 'CRCNS:am-3' in [str(v) for v in o.values()]: print(json.dumps(o,indent=1)[:3000])
    for k,v in o.items():
      if 'am-3' in str(k): print(k,json.dumps(v)[:3000])
      w(v)
  elif isinstance(o,list):
    for v in o:w(v)
w(t)
E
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
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/okubo-2015; for f in claims-report claims-check-report author-report answer-report author-answers-report author-revise-1-report; do echo "=== $f"; cat $f.md; done
```

**Agent calls Bash**

```bash
cd transcripts/okubo-2015; for f in author-revise-2-report author-revise-3-report verifier-2-report verifier-3-report; do echo "=== $f"; cat $f.md; done
```

```
=== claims-report
I've written `claims/okubo-2015.yaml` with 42 claims. The quote checker reports no problems: every quote matches the paper word for word and all 21 statistical values were found in the text. Nothing was committed.

**Text read.** The version of record (`paper/10.1038-nature15741.txt`): main text, figure legends, Methods and the legends of Extended Data Figs 1–10. The Supplementary Information is the model code (`paper/10.1038-nature15741.code.m`), which I read; its two videos were not supplied, and no claim rests on them alone. No code for analysing the recordings is linked, so every data method comes from the Methods and legends. The model code agrees with the Methods. Where the Methods leave something open for the model, the code settles it and I followed it: the participation thresholds, the iterations shown in Fig. 5c and 5d, and the random seed.

**Counts.**
- 42 claims, all with a quote and none marked `inferred`.
- 14 claims carry statistics (21 entries); all 42 have a criterion.
- 34 claims are on the recordings: 4 of them use the adult stage and are marked `with_inputs`, and 30 use the dataset alone.
- 8 claims are on the model and are marked `elsewhere`.

**Details the paper leaves open, with the readings named:**
- **Syllable locking:** the smoothing kernel (a 20-bin moving average, as a standard choice); whether shifted spikes wrap around the window (circular shift, or shift from a wider window); and, in stages with several syllable types, whether syllables are pooled or each type is tested separately.
- **Rhythmicity:** the bin widths of the inter-burst-interval histogram and the autocorrelation (1 ms smoothed over 20 bins, or 10 ms); and whether the cepstrum comes from the mean spectrum or from each window.
- **Shared/specific neurons:** whether to align to syllable onset or offset (each figure's own choice, the other as a variant). The paper's visual adjustment of the analysis window can't be repeated exactly.
- **Fig. 2c latencies:*
[... 179 more lines not kept]
```

```
/bin/bash: line 1: cd: transcripts/okubo-2015: No such file or directory
=== author-revise-2-report
The round-2 revision of `okubo-2015-01` is finished: no outcome changed, and one change is proposed for a third round. The final clean run passed in 1,019 s with 0 check errors. Every number the verifier reviewed is unchanged; only added outputs, timings and warning line numbers differ. Nothing is committed.

## Outcomes
- **Totals:** still 23 reproduced, 9 partially reproduced, 6 not reproduced and 4 blocked.
- **Proposed change:** `ed2qr-pairs-independent`, from partially reproduced to not reproduced. The verifier's argument holds: both medians miss tolerance and the criterion has no partial condition. A new shuffle test also finds 6 of the 10 pairs more dependent than chance.
- **Blocked reason corrected:** `ed5-shared-acoustic-difference` is now `other` instead of `not_runnable`, because the acoustic features were never computed.

## Added
- **Sensitivity of the double-detection rule:** I changed its settings 22 ways and counted how often each criterion stays met.

| Claim | Criterion met (of 22) |
|---|---|
| `ed4j-bias` | 22 |
| `fig3h-bird1-shared-decrease` | 19 |
| `fig4i-bird2-shared-decrease` | 17 |
| `fig3g-bird1-shared-specific` | 15 |

- **Where the rule fails:** `fig3g`, `fig3h` and `fig4i` all fail when only 10 or 15 ms either side of the burst is cut out. `ed5-shared-ra-x-proportion` is also fragile to the rule.
[... 204 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/okubo-2015/verifier-1-report.md; ls questions/okubo* transcripts/okubo-2015
```

**Agent calls Bash**

```bash
head -c 28000 claims/okubo-2015.yaml
```

```
Exit code 2
cat: transcripts/okubo-2015/verifier-1-report.md: No such file or directory
ls: cannot access 'questions/okubo*': No such file or directory
ls: cannot access 'transcripts/okubo-2015': No such file or directory
```

```
Exit code 1
head: cannot open 'claims/okubo-2015.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
tail -c +28001 claims/okubo-2015.yaml | head -c 29000
```

**Agent calls Bash**

```bash
tail -c +57001 claims/okubo-2015.yaml
```

```
Exit code 1
tail: cannot open 'claims/okubo-2015.yaml' for reading: No such file or directory
```

```
tail: cannot open 'claims/okubo-2015.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
cd  && cat transcripts/okubo-2015/verifier-1-report.md; ls questions | grep okubo; grep -n 'am-3' targets/dandisets.json | cut -c1-300; python - <<'E'
import json
t=json.load(open('targets/dandisets.json'))
def w(o,p=''):
  if isinstance(o,dict):
    if any(isinstance(v,str) and v.endswith('am-3') for v in o.values()): print(p,json.dumps(o,indent=1)[:3000])
    for k,v in o.items():
      if k.endswith('am-3'): print(k,json.dumps(v)[:3000])
      w(v,p+'/'+k)
  elif isinstance(o,list):
    for i,v in enumerate(o):w(v,p+f'/{i}')
w(t)
E
```

```
# Verifier report, round 1: Okubo et al. 2015 on CRCNS am-3

**Overall:** of the 42 claims in the claims file, I find 19 reproduced, 11 partially reproduced, 8 not reproduced and 4 blocked.

**How I checked:**
- I read all the notebook outputs, `hvc.py`, `hvcmodel.py` and the Methods passages each method relies on.
- I listed the am-3 bucket over S3 (`am-3/live/`). It holds no adult recordings. For each bird there is only a raw archive (sound and voltage), plus `Analysis_files.tar.gz`.
- I tested the helper functions on synthetic data:
  - `shift_test` on Poisson spikes gives a false-positive rate of 0.03 (wide reading) and 0.05 (circular).
  - `type_test(adjust=True)` gives 0.03.
  - `rhythmicity` calls 0 of 30 random-burst trains rhythmic. On trains with a 170 ms period it calls 30 of 30 rhythmic and returns a period of 174 ms.
- I checked the bout-onset parameters of the model port against the MATLAB code; they agree.

## A. Outcomes

| claim | outcome | reason |
|---|---|---|
| counts-neurons-birds | reproduced | The juvenile part, which is what the criterion judges: 1,116 neurons (expected 1,117), 32 birds, 210 HVCp (expected 211) (cell 11). The 32 adult neurons are not in the archive. |
| ed1a-stage-age | reproduced | Per-neuron reading: ρ = 0.615; medians 48, 58, 62 and 73 dph match exactly (cell 13). Counting the list's "young adult" as motif gives 378 motif neurons, the paper's number. |
| fig1-subsong-locking | not_reproduced | 39 subsong neurons, but 25 (wide shift) or 27 (circular shift) are locked against 19 ± 1.9 (cell 15). |
[... 74 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/okubo-2015.yaml
```

```
# Claims for Okubo, Mackevicius, Payne, Lynch & Fee (2015), "Growth and splitting of neural
# sequences in songbird vocal development", Nature 528, 352-357, doi:10.1038/nature15741, tested on
# CRCNS am-3 ("Single-unit extracellular recordings of projection neurons in the premotor cortical
# area HVC of juvenile male zebra finches during singing").
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-09,
# protocol pilot-14 as stated in docs/protocol.md.
#
# Text read. The version of record (paper/10.1038-nature15741.txt, extracted from the publisher's
# PDF): main text, figure legends, Methods and the legends of Extended Data Figures 1 to 10. The
# Supplementary Information is the model code (read, below) and Supplementary Videos 1 and 2
# (not supplied; no claim rests on them alone). The PDF could not be rendered in this run (no PDF
# renderer installed), so figures were read only from their legends and the Results sentences
# that cite them. In Fig. 1f, Fig. 1g and Extended Data Fig. 1c the extracted text shows the
# significance stars but not which stage each belongs to; the claims that use them say so.
#
# Code. The paper's Supplementary Information holds HVCModelCode (MATLAB, by E. Mackevicius,
# 2015-07-18), supplied as paper/10.1038-nature15741.code.m. It reproduces Fig. 5a-d and
# Extended Data Fig. 10a-d: the binary network (HVCIter), the alternating and bout-onset training
# schedules, and the plotting, with seed 9038 (alternating) and 1009
# (bout-onset). Its comment points to github.com/emackev/HVCModelCode
[... 427 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 claims/okubo-2015.yaml | head -c 29000
```

```
ng and 104 protosyllable-stage neurons
  expected:
  - quantity: subsong neurons with latencies (locked)
    value: 19
    tolerance: 1.9
  - quantity: protosyllable-stage neurons with latencies (locked)
    value: 104
    tolerance: 10.4
  - quantity: fraction before onset, subsong
    value: 63
    tolerance: 6.3
    unit: '%'
  - quantity: fraction before onset, protosyllable stage
    value: 43
    tolerance: 4.3
    unit: '%'
  criterion: Neurons locked to syllable onsets in each stage (header). OPEN, the latency unit;
    readings (a) one latency per neuron, the time of its histogram peak (the n are neurons, and
    12/19 = 63% and 45/104 = 43% fit whole neurons), (b) all burst times of these neurons within
    the histogram window, pooled. Rank-sum test on the two samples (Methods, Statistics, Figure
[... 511 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57001 claims/okubo-2015.yaml
```

```
criterion: A claim of absence. OPEN, the denominator; readings (a) the shared and specific neurons
    of the 8 pairs, by cell type (24 HVCRA and 120 HVCX shared neurons, Methods, acoustic
    analysis), (b) all juvenile neurons of the cell type in birds 1 to 6. Chi-square 2 x 2 (cell
    type, shared or not) without continuity correction (header). Reproduced when the test finds
    no difference at P < 0.05; the fractions are reported against 19% and 28% under each reading.
  depends_on:
  - all-birds-shared-specific
- id: ed2mo-ra-x-similar
  statement: HVCRA and HVCX neurons develop alike; of 14 comparisons of locking, rhythmicity and
    period across stages, only the motif-stage period differs between cell types.
  source: Extended Data Fig. 2m-o
  quote: Of the 14 comparisons between HVCRA and HVCX neurons shown in panels m–o, only the period of
    HVC rhythm (panel o) during the motif stage showed significant difference between the cell
    types (P < 0.05 with Bonferroni correction)
  statistics:
  - about: motif-stage period, HVCRA against HVCX
    test: chi-square test (Methods, Statistics, Extended Data Fig. 2m-o)
    p: 0.05
    p_relation: <
    corrected: Bonferroni
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la targets; grep -rnil 'okubo\|am-3\b' targets docs/pilot-notes | head; grep -n -i -A25 'am-3\b\|nature15741' targets/dandisets.json | cut -c1-400 | head -60; head -c 900 targets/dandisets.json; for f in $(grep -l 'crcns\|CRCNS' docs/pilot-notes/*.md | head -40); do grep -n 'CatalystNeuro' $f | head -1; done; git status --short | head
```

```
total 13876
drwxr-xr-x  2 runner runner    4096 Dec 28 03:50 .
drwxr-xr-x 19 runner runner    4096 Dec 28 03:51 ..
-rw-r--r--  1 runner runner  237365 Dec 28 03:50 contributors.yaml
-rw-r--r--  1 runner runner  102352 Dec 28 03:50 crcns.json
-rw-r--r--  1 runner runner  327650 Dec 28 03:50 dandisets.json
-rw-r--r--  1 runner runner   45619 Dec 28 03:50 description_papers.yaml
-rw-r--r--  1 runner runner  225038 Dec 28 03:50 dryad.json
-rw-r--r--  1 runner runner  708887 Dec 28 03:50 ebrains.json
-rw-r--r--  1 runner runner   20966 Dec 28 03:50 ebrains_choices.yaml
-rw-r--r--  1 runner runner   57052 Dec 28 03:50 figshare.json
-rw-r--r--  1 runner runner  641343 Dec 28 03:50 openneuro.json
-rw-r--r--  1 runner runner 7420531 Dec 28 03:50 osf.json
-rw-r--r--  1 runner runner 2437669 Dec 28 03:50 physionet.json
-rw-r--r--  1 runner runner    2620 Dec 28 03:50 pilot.yaml
-rw-r--r--  1 runner runner   62640 Dec 28 03:50 reuse.yaml
-rw-r--r--  1 runner runner    1778 Dec 28 03:50 reuse_datasets.json
-rw-r--r--  1 runner runner 1611235 Dec 28 03:50 sparc.json
-rw-r--r--  1 runner runner  267659 Dec 28 03:50 zenodo.json
targets/contributors.yaml
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'min\b\|minutes\|GB' entries/okubo-2015/README.md | head; python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/okubo-2015-01.yaml'))
print([k for k in a]); print({k:v for k,v in a.items() if k not in('outcomes','findings','verifications','inputs')})
for f in a['findings']: print({k:v for k,v in f.items() if k!='statement'})
E
```

```
4:sequences in songbird vocal development", on [CRCNS am-3](https://doi.org/10.6080/K01N7Z2Z), which holds the spike
31:- `reproduce_okubo_2015.ipynb`: the analysis, under 20 minutes; the longest single step, about a third of it, is the
['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications']
{'schema_version': 3, 'id': 'okubo-2015-01', 'datasets': [{'archive': 'crcns', 'id': 'am-3', 'version': 'unversioned', 'doi': '10.6080/K01N7Z2Z', 'relation': 'primary'}], 'paper': 'doi:10.1038/nature15741', 'date': '2026-11-09', 'entry': 'okubo-2015', 'provenance': {'kind': 'agent', 'accountable': {'name': 'CatalystNeuro'}, 'agent': {'harness': 'Claude Code', 'model': 'claude-opus-5-5', 'protocol': 'pilot-14'}, 'runner': {'platform': 'GitHub Actions', 'url': 'https://github.com/catalystneuro/encore/actions/runs/42684624949'}}}
{'kind': 'metadata_error'}
{'kind': 'identifier_missing'}
{'kind': 'metadata_insufficient'}
{'kind': 'metadata_insufficient'}
{'kind': 'metadata_insufficient'}
{'kind': 'data_missing'}
{'kind': 'methods_unavailable'}
{'kind': 'methods_unavailable'}
{'kind': 'methods_unavailable'}
{'kind': 'code_mismatch'}
```

**Agent**

The sources are read, so I'm writing the two files now. `targets/dandisets.json` has no entry for this CRCNS dataset, so the notes make no conversion statement.

**Agent calls Bash**

```bash
cat > docs/pilot-notes/okubo-2015-01.md <<'E'
# okubo-2015, Okubo et al. 2015

Fourteen claims reproduced on the dataset, six partially and six not
reproduced, and three blocked, two for insufficient metadata and one
(`ed5-shared-acoustic-difference`) as `other`, because the acoustic features
were not computed in this attempt. The five claims that also use the paper's
adult neurons (`with_inputs`) are counted apart, with two reproduced, two
partially and one blocked for missing data, and so are the eight on the
paper's network model (`data: elsewhere`), with seven reproduced and one not.
Seventeen outcomes rest on an assumption, 12 of them on a rule that replaces
the paper's adjustment of test windows by eye. The first verification round
agreed with 38 of the 42 outcomes and gave the other four as not reproduced
where the record had partially reproduced; the author took two, kept
`ed2qr-pairs-independent`, and with a revised window rule changed
`fig4i-bird2-shared-decrease` to reproduced. The second round agreed with 41,
still disputing `ed2qr-pairs-independent`; the author then proposed not
reproduced, and a third round reviewed that one claim and agreed. The dataset
is recorded as `unversioned`. The paper, Okubo, Mackevicius, Payne, Lynch and
Fee, "Growth and splitting of neural sequences in songbird vocal development"
(Nature 528, 352-357), records 1,149 HVC projection neurons in 35 zebra
finches, and reports that bursts become locked to syllables and rhythmic as
song develops, that a protosequence grows in the protosyllable stage, and that
it splits as new syllables emerge, with neurons shared between two syllables
giving way to neurons specific to one. The claims were written from the
version of record without the figure images and from the model code in its
supplement; no code for analysing the recordings is linked. Comparisons with
the adult stage, the motif strategy of birds 3 and 4 and the acoustic
difference between shared syllables could not be tested. After the 5 s singing
rule 1,116 juvenile neurons remain, against 1,117. In bird 1 there are 41
beta-specific, 44 gamma-specific and 22 shared neurons early (paper 41, 42 and
22) and 10 shared and 93 specific late (P = 0.029), and in bird 2 the shared
neurons fall from 22 to 4 (P = 0.00049); over birds 1, 2 and 4 the decrease
has P = 5.2e-05 or 3.0e-06. These counts need the window rule, as without an
adjustment bird 1 has 32 shared neurons early. The rule was revised after round
1, when the first version's results were known, and in 22 changed settings the
criteria of `fig3g-bird1-shared-specific`, `fig3h-bird1-shared-decrease` and
`fig4i-bird2-shared-decrease` stay met in 15, 19 and 17, and all three fail
with a cut-out of 10 or 15 ms in place of 25 ms. Shared neurons keep similar
latencies in most pairs, but bird 1's late r is 0.765, bird 2's early r 0.842
and bird 4's b2/d1 r 0.339 (P = 0.37), all below the paper's. Locking and
rhythmicity rise across the four juvenile stages, but more neurons than
reported are locked in subsong (25 of 39 against 19), rhythmic in the
protosyllable stage (87 of 135 against 70) and active after bouts (218 against
149). The protosequence covers more than 90% of the protosyllable in all three
birds, while peak latencies span it only in bird 2, a condition stricter than
the paper's sentence. `fig4-bird2-before-beta` reproduces on its counts, but
the 4 bout-onset neurons all belong to the protosequence, where the paper
calls them a different subset, and the reading that gives 4 moves the pre-bout
total of all birds to 91, against 187. Similar proportions of shared HVCRA and
HVCX neurons (P = 0.062) hold under one of two denominators, the other giving
P = 0.018. The model, ported to Python, splits its chain in two as reported,
but in the motif strategy 13 or 18 neurons stay in two of the three groups.
Round 1 also found that syllable time was misaligned across neurons in the
coverage analysis, and that the GitHub model code had not been run; both were
addressed. Round 2 found ten sentences the outputs did not support, which were
corrected, and asked for the sensitivity check of the window rule. The author
asked a reader no questions. The author's run took about 1 h 30 min, and the
notebook ran in 925 s at first and 1,143 s at the end. No run failed; only the
entry check failed at first. The second revision ran on `claude-opus-5-6`,
while the record names `claude-opus-5-5`.

The 32 adult neurons of 3 birds, a reanalysis of earlier recordings, are not in
the dataset, whose descriptor says it holds juvenile birds only, and were not
found elsewhere on CRCNS, so every comparison with the adult stage is limited
to the juvenile stages. Bird 3, one of the two motif-strategy birds, has
syllable labels in only one of its 19 neurons (148 labelled syllables), so its
shared-neuron and phase analyses cannot be repeated. The descriptor does not
give the naming of the labels, which are Latin letters where the paper uses
Greek ones for juvenile syllables, and does not say which segments of bird 4
are phase segments: its protosyllable-stage `a` syllables last about 140 ms,
where the paper has 70 ms. `EventTimes` and `EventIsSelected` hold two rows per
file, with nearly identical spike times (about 0.1 ms apart) and slightly
different selections, and the descriptor does not say what they are; row 0 was
used. The neuron list assigns 66 neurons of bird 1 (90 to 112 dph) to a stage
"young adult" that the paper does not define, and the stage counts match the
paper's only when these are counted as motif. Two rows of the list share the
name to3563_2013-02-25_HVCp-1 with different file ranges, and the archive has
one file under it, so one of the two neurons is missing or merged (1,126 rows,
1,125 files). For the motif strategy the Methods raise wmax from 1 to 2, while
the script in the GitHub repository (commit 05dc96b) sets it to 3, and the
supplement's code holds no such run. Three questions are put to the paper's
authors: how the test windows were adjusted, and whether the adjusted windows
or the list of neurons and their classes could be published; which 8 syllable
pairs, which 20 syllables of the coverage analysis and which early/late
boundaries were used; and how the shift test treats spikes moved past
+/- 0.5 s, how the smoothing and histogram bins were set, and which peak of the
syllable-onset histogram removes a pre-bout neuron as syllable-related.

The author's points on the protocol: the archive guide describes CRCNS data as
zip files where am-3 uses `.tar.gz`, which was streamed into memory; the lock
step writes a `python` field into `entry.yaml` that the entry schema rejects,
and the line was removed; the entry check requires the word "unversioned" in
the notebook or a helper, which the docs do not mention; blocked outcomes that
name a notebook must have a tagged cell, so three cells were tagged; there is
no rule for a method the paper performed by eye, which was treated as an
assumption with both readings shown; the line between partially and not
reproduced is left to judgement, and partially was used when the effect held
and some expected values matched; some criteria judge only a subset of the
expected values, and the values outside tolerance were given in the notes; and
a pickle of derived results per neuron, never raw data, was kept for
development only.
E
cat > summaries/okubo-2015-01.md <<'E'
The paper's central finding largely held up in this data: as new syllables emerge, neurons in the song area HVC are either shared between two syllables or specific to one, and the shared fraction then falls. This relies on a fixed rule standing in for test windows the authors adjusted by eye. Syllable locking and rhythmic bursting rose across juvenile stages, but more neurons were locked in subsong and rhythmic in the protosyllable stage than reported, most likely because the paper leaves details of its tests open. Splitting in birds that learn the whole motif at once could not be tested, as one bird's syllables are unlabelled. The network model split one chain into two, but not cleanly into three.
E
wc -w summaries/okubo-2015-01.md; wc docs/pilot-notes/okubo-2015-01.md; grep -nP '—|–|\brather\b|\*\*' docs/pilot-notes/okubo-2015-01.md summaries/okubo-2015-01.md; awk 'length>80' docs/pilot-notes/okubo-2015-01.md; git status --short docs summaries attempts claims entries
python - <<'E'
import yaml
a=yaml.safe_load(open('attempts/okubo-2015-01.yaml'))
o=a['outcomes'];print(sum(bool(x.get('assumed')) for x in o), sum('DOUBLE_SETTINGS' in str(x['deviations']) for x in o))
for v in a['verifications']: print([(r['claim'],r['outcome']) for r in v['results'] if not r['agrees']])
E
```

```
120 summaries/okubo-2015-01.md
 101 1239 7330 docs/pilot-notes/okubo-2015-01.md
?? docs/pilot-notes/okubo-2015-01.md
?? summaries/okubo-2015-01.md
17 12
[('fig1f-rhythmic-protosyllable', 'not_reproduced'), ('ed2qr-pairs-independent', 'not_reproduced'), ('fig4i-bird2-shared-decrease', 'not_reproduced'), ('model-ed10eh-motif', 'not_reproduced')]
[('ed2qr-pairs-independent', 'not_reproduced')]
[]
```

**Agent calls Bash**

```bash
sed -i 's/This relies on a fixed rule standing in for test windows the authors adjusted by eye\./This relies on a fixed rule replacing the authors'"'"' adjustment of test windows by eye./; s/largely held up/mostly held up/; s/in the song area HVC are either shared/in HVC are either shared/; s/The network model split one chain/The model split one chain/' summaries/okubo-2015-01.md; wc -w summaries/okubo-2015-01.md; cat summaries/okubo-2015-01.md
```

```
115 summaries/okubo-2015-01.md
The paper's central finding mostly held up in this data: as new syllables emerge, neurons in HVC are either shared between two syllables or specific to one, and the shared fraction then falls. This relies on a fixed rule replacing the authors' adjustment of test windows by eye. Syllable locking and rhythmic bursting rose across juvenile stages, but more neurons were locked in subsong and rhythmic in the protosyllable stage than reported, most likely because the paper leaves details of its tests open. Splitting in birds that learn the whole motif at once could not be tested, as one bird's syllables are unlabelled. The model split one chain into two, but not cleanly into three.
```

**Agent**

I wrote both files, `docs/pilot-notes/okubo-2015-01.md` and `summaries/okubo-2015-01.md` (115 words), and committed nothing. `targets/dandisets.json` has no entry for CRCNS am-3, so there is no `catalystneuro` field to read and the notes say nothing about a conversion.

# okubo-2015, Okubo et al. 2015

Fourteen claims reproduced on the dataset, six partially and six not
reproduced, and three blocked, two for insufficient metadata and one
(`ed5-shared-acoustic-difference`) as `other`, because the acoustic features
were not computed in this attempt. The five claims that also use the paper's
adult neurons (`with_inputs`) are counted apart, with two reproduced, two
partially and one blocked for missing data, and so are the eight on the
paper's network model (`data: elsewhere`), with seven reproduced and one not.
Seventeen outcomes rest on an assumption, 12 of them on a rule that replaces
the paper's adjustment of test windows by eye. The first verification round
agreed with 38 of the 42 outcomes and gave the other four as not reproduced
where the record had partially reproduced; the author took two, kept
`ed2qr-pairs-independent`, and with a revised window rule changed
`fig4i-bird2-shared-decrease` to reproduced. The second round agreed with 41,
still disputing `ed2qr-pairs-independent`; the author then proposed not
reproduced, and a third round reviewed that one claim and agreed. The dataset
is recorded as `unversioned`. The paper, Okubo, Mackevicius, Payne, Lynch and
Fee, "Growth and splitting of neural sequences in songbird vocal development"
(Nature 528, 352-357), records 1,149 HVC projection neurons in 35 zebra
finches, and reports that bursts become locked to syllables and rhythmic as
song develops, that a protosequence grows in the protosyllable stage, and that
it splits as new syllables emerge, with neurons shared between two syllables
giving way to neurons specific to one. The claims were written from the
version of record without the figure images and from the model code in its
supplement; no code for analysing the recordings is linked. Comparisons with
the adult stage, the motif strategy of birds 3 and 4 and the acoustic
difference between shared syllables could not be tested. After the 5 s singing
rule 1,116 juvenile neurons remain, against 1,117. In bird 1 there are 41
beta-specific, 44 gamma-specific and 22 shared neurons early (paper 41, 42 and
22) and 10 shared and 93 specific late (P = 0.029), and in bird 2 the shared
neurons fall from 22 to 4 (P = 0.00049); over birds 1, 2 and 4 the decrease
has P = 5.2e-05 or 3.0e-06. These counts need the window rule, as without an
adjustment bird 1 has 32 shared neurons early. The rule was revised after round
1, when the first version's results were known, and in 22 changed settings the
criteria of `fig3g-bird1-shared-specific`, `fig3h-bird1-shared-decrease` and
`fig4i-bird2-shared-decrease` stay met in 15, 19 and 17, and all three fail
with a cut-out of 10 or 15 ms in place of 25 ms. Shared neurons keep similar
latencies in most pairs, but bird 1's late r is 0.765, bird 2's early r 0.842
and bird 4's b2/d1 r 0.339 (P = 0.37), all below the paper's. Locking and
rhythmicity rise across the four juvenile stages, but more neurons than
reported are locked in subsong (25 of 39 against 19), rhythmic in the
protosyllable stage (87 of 135 against 70) and active after bouts (218 against
149). The protosequence covers more than 90% of the protosyllable in all three
birds, while peak latencies span it only in bird 2, a condition stricter than
the paper's sentence. `fig4-bird2-before-beta` reproduces on its counts, but
the 4 bout-onset neurons all belong to the protosequence, where the paper
calls them a different subset, and the reading that gives 4 moves the pre-bout
total of all birds to 91, against 187. Similar proportions of shared HVCRA and
HVCX neurons (P = 0.062) hold under one of two denominators, the other giving
P = 0.018. The model, ported to Python, splits its chain in two as reported,
but in the motif strategy 13 or 18 neurons stay in two of the three groups.
Round 1 also found that syllable time was misaligned across neurons in the
coverage analysis, and that the GitHub model code had not been run; both were
addressed. Round 2 found ten sentences the outputs did not support, which were
corrected, and asked for the sensitivity check of the window rule. The author
asked a reader no questions. The author's run took about 1 h 30 min, and the
notebook ran in 925 s at first and 1,143 s at the end. No run failed; only the
entry check failed at first. The second revision ran on `claude-opus-5-6`,
while the record names `claude-opus-5-5`.

The 32 adult neurons of 3 birds, a reanalysis of earlier recordings, are not in
the dataset, whose descriptor says it holds juvenile birds only, and were not
found elsewhere on CRCNS, so every comparison with the adult stage is limited
to the juvenile stages. Bird 3, one of the two motif-strategy birds, has
syllable labels in only one of its 19 neurons (148 labelled syllables), so its
shared-neuron and phase analyses cannot be repeated. The descriptor does not
give the naming of the labels, which are Latin letters where the paper uses
Greek ones for juvenile syllables, and does not say which segments of bird 4
are phase segments: its protosyllable-stage `a` syllables last about 140 ms,
where the paper has 70 ms. `EventTimes` and `EventIsSelected` hold two rows per
file, with nearly identical spike times (about 0.1 ms apart) and slightly
different selections, and the descriptor does not say what they are; row 0 was
used. The neuron list assigns 66 neurons of bird 1 (90 to 112 dph) to a stage
"young adult" that the paper does not define, and the stage counts match the
paper's only when these are counted as motif. Two rows of the list share the
name to3563_2013-02-25_HVCp-1 with different file ranges, and the archive has
one file under it, so one of the two neurons is missing or merged (1,126 rows,
1,125 files). For the motif strategy the Methods raise wmax from 1 to 2, while
the script in the GitHub repository (commit 05dc96b) sets it to 3, and the
supplement's code holds no such run. Three questions are put to the paper's
authors: how the test windows were adjusted, and whether the adjusted windows
or the list of neurons and their classes could be published; which 8 syllable
pairs, which 20 syllables of the coverage analysis and which early/late
boundaries were used; and how the shift test treats spikes moved past
+/- 0.5 s, how the smoothing and histogram bins were set, and which peak of the
syllable-onset histogram removes a pre-bout neuron as syllable-related.

The author's points on the protocol: the archive guide describes CRCNS data as
zip files where am-3 uses `.tar.gz`, which was streamed into memory; the lock
step writes a `python` field into `entry.yaml` that the entry schema rejects,
and the line was removed; the entry check requires the word "unversioned" in
the notebook or a helper, which the docs do not mention; blocked outcomes that
name a notebook must have a tagged cell, so three cells were tagged; there is
no rule for a method the paper performed by eye, which was treated as an
assumption with both readings shown; the line between partially and not
reproduced is left to judgement, and partially was used when the effect held
and some expected values matched; some criteria judge only a subset of the
expected values, and the values outside tolerance were given in the notes; and
a pickle of derived results per neuron, never raw data, was kept for
development only.

---

The paper's central finding mostly held up in this data: as new syllables emerge, neurons in HVC are either shared between two syllables or specific to one, and the shared fraction then falls. This relies on a fixed rule replacing the authors' adjustment of test windows by eye. Syllable locking and rhythmic bursting rose across juvenile stages, but more neurons were locked in subsong and rhythmic in the protosyllable stage than reported, most likely because the paper leaves details of its tests open. Splitting in birds that learn the whole motif at once could not be tested, as one bird's syllables are unlabelled. The model split one chain into two, but not cleanly into three.

## End of run

24 turns, 2 minutes, $1.48 at API prices, result: success.
