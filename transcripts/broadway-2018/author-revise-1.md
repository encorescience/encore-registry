# broadway-2018 · author-revise-1 · run 52962912537

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/broadway-2018/verifier-1-report.md; ls -R entries/broadway-2018 paper | head -80; ls transcripts/broadway-2018 questions tools
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d253d267-9e00-449c-96b7-7c2a99904b5a/tool-results/bpp4rqn7w.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Thu Dec 31 12:31:26 UTC 2026
## A. Outcomes

These are judged on the `Placebo_Sessions.mat` drug order (`mat`) and readings a, b and c of O1. The claims file holds 33 claims. I get 24 reproduced, 3 partially reproduced, 6 not reproduced and 0 blocked.

† marks claims whose stated direction reverses, or whose outcome changes, under the drug order of `participants.tsv` (problem 1).

| Claim | Outcome | Reason |
|---|---|---|
| ospan-final-sample | reproduced | Cell 19: 64.963 / 11.315, N = 25, 67.760 / 5.349, range 54–75. All within tolerance. |
| k-condition-main-effect | reproduced | Cell 21: F = 48.9–63.1, all corrected pairs p ≤ .007, and the three means are within tolerance under a, b and c. |
| distractor-decrement | reproduced | Cell 23: −0.126 to −0.134, corrected p = .002–.007. |
| table1-k-condition-by-drug † | reproduced | Cell 25: 6 of 6 means within tolerance and cabergoline higher in every condition. Under `tsv`, only 2–4 means fit and the order flips. |
| k-no-drug-main-effect | reproduced | Cell 27: p = .259–.489. |
| k-no-condition-by-drug | reproduced | Cell 29: F < 1, p ≥ .704. |
| dprime-same-results † | partially_reproduced | Cell 31: 8 of 9 tests match under a, b and c with both O4 corrections. Ospan with placebo KΔ is significant (p = .018–.043), unlike the paper. |
| omnibus-condition-drug-ospan | reproduced | Cell 33: p = .004–.005. |
| omnibus-ancova-condition-by-drug | reproduced | Cell 35, raw Ospan (assumption O2a): Condition x Drug p = .004–.006, others ≥ .80. With z-scored Ospan, p = .60–.85 and condition is significant. |
| filtering-condition-drug-ospan | reproduced | Cell 37: three-way p = .001; Condition x Drug (z-scored) p = .36–.72. |
| load-no-interactions | reproduced | Cell 39: all p ≥ .55. |
[... 546 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d253d267-9e00-449c-96b7-7c2a99904b5a/tool-results/bpp4rqn7w.txt"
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
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/broadway-2018; cat entry.yaml README.md
```

```
schema_version: 1
name: broadway-2018
type: reproduction
title: Cabergoline, working memory span and distractors (Broadway et al. 2018)
description: Tests the behavioural findings of Broadway, Frank and Cavanagh (2018) on OpenNeuro dataset
  ds003519, which holds the visuospatial working memory task of 27 people under cabergoline and
  placebo. It scores capacity K from the trigger codes, recovers the trial order of each session from
  the task code to find probes on a distractor, and tests how working memory span moderates the drug
  effect. The EEG recordings are not used, as the paper reports behaviour only.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_broadway_2018.ipynb
  title: Reproducing Broadway et al. (2018) from ds003519
  runtime_minutes: 2
helpers:
- vswm.py
related:
- id: openneuro:ds003519/1.1.0
  relation: uses_data
[... 68 more lines not kept]
```

**Agent calls Bash**

```bash
cat questions/broadway-2018.yaml; grep -rl broadway-2018 --include=* . 2>/dev/null | grep -v '^./.git/' | head -20; cat entries/broadway-2018/vswm.py
```

```
Exit code 1
cat: questions/broadway-2018.yaml: No such file or directory
./vswm.py
./reproduce_broadway_2018.ipynb
./README.md
./entry.yaml
cat: entries/broadway-2018/vswm.py: No such file or directory
```

**Agent calls Bash**

```bash
cd entries/broadway-2018; python - <<'E'
import json
nb=json.load(open('reproduce_broadway_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    if c['cell_type']=='code':
        for o in c['outputs']:
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[]))
            print('--- OUT\n'+t[:3500])
E
```

```
<persisted-output>
Output too large (58.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d253d267-9e00-449c-96b7-7c2a99904b5a/tool-results/btna58dal.txt

Preview (first 2KB):
/bin/bash: line 1: cd: entries/broadway-2018: No such file or directory

##### [0] markdown
# Reproducing Broadway et al. (2018) from ds003519

Paper: Broadway JM, Frank MJ, Cavanagh JF (2018). Dopamine D2 agonist affects visuospatial working memory distractor interference depending on individual differences in baseline working memory span. *Cognitive, Affective, & Behavioral Neuroscience*. [doi:10.3758/s13415-018-0584-6](https://doi.org/10.3758/s13415-018-0584-6). The claims file was written from the full text in PubMed Central (PMC6686845).

Dataset: [OPENNEURO:ds003519](https://openneuro.org/datasets/ds003519/versions/1.1.0), snapshot 1.1.0, DOI 10.18112/openneuro.ds003519.v1.1.0. The paper cites no version. 1.1.0 is the newest, and it differs from the only other one, 1.0.0, in `CHANGES` and `dataset_description.json` alone (shown below).

What it holds: EEG and trigger codes of the visuospatial working memory task for 27 people in two sessions, the task code with its trial list, and spreadsheets with Ospan. The paper reports behaviour only, so the EEG is not read. Nothing comes from outside the dataset.

How K is scored here: from the trigger codes, by the claims file's methods M1 to M8 and its readings O1 to O5. Two things are not in the events files and are worked out below: which negative probes lay on a distractor, and which session was the drug, on which the dataset's files disagree.

No random numbers are drawn for any result. The random numbers in the search for each session's trial order repeat those of the task code.

All 33 claims of `claims/broadway-2018.yaml` are tested and none is blocked. They are the headings of the sections below.
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat vswm.py; cat ../../questions/broadway-2018.yaml
```

```
"""Loading and measures for the visuospatial working memory task of OPENNEURO:ds003519.

Reads snapshot 1.1.0 from OpenNeuro into memory (nothing is written to disk). Methods are those of
Broadway et al. (2018), cited through the letters M1 to M8 and O1 to O5 of the claims file
(claims/broadway-2018.yaml).

What the task's own code (stimuli/McNabb WM/WM.m, in the dataset) fixes and is used here:
- `lptwrite(888, type)`: trigger 1 = Condition 3, 2 = Condition 3+2, 3 = Condition 5.
- `lptwrite(888, 100+in)`: 101 = probe on a target, 100 = probe elsewhere.
- `201` is sent for a correct answer and `200` for an error; nothing is sent without an answer.
- `T=Shuffle([1:150])` orders the trial list (SequenceWM.mat) and the onset jitter (DELAY) alike.
"""
import io

import numba
import numpy as np
import pandas as pd
import requests
import scipy.io as sio
from scipy import stats
[... 398 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_broadway_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
E
wc -c $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt; ls ../../executed/broadway-2018
```

```
62951 /tmp/claude-1001/nb.txt

##### [0] markdown cell-000 None
# Reproducing Broadway et al. (2018) from ds003519

Paper: Broadway JM, Frank MJ, Cavanagh JF (2018). Dopamine D2 agonist affects visuospatial working memory distractor interference depending on individual differences in baseline working memory span. *Cognitive, Affective, & Behavioral Neuroscience*. [doi:10.3758/s13415-018-0584-6](https://doi.org/10.3758/s13415-018-0584-6). The claims file was written from the full text in PubMed Central (PMC6686845).

Dataset: [OPENNEURO:ds003519](https://openneuro.org/datasets/ds003519/versions/1.1.0), snapshot 1.1.0, DOI 10.18112/openneuro.ds003519.v1.1.0. The paper cites no version. 1.1.0 is the newest, and it differs from the only other one, 1.0.0, in `CHANGES` and `dataset_description.json` alone (shown below).

What it holds: EEG and trigger codes of the visuospatial working memory task for 27 people in two sessions, the task code with its trial list, and spreadsheets with Ospan. The paper reports behaviour only, so the EEG is not read. Nothing comes from outside the dataset.

How K is scored here: from the trigger codes, by the claims file's methods M1 to M8 and its readings O1 to O5. Two things are not in the events files and are worked out below: which negative probes lay on a distractor, and which session was the drug, on which the dataset's files disagree.

No random numbers are drawn for any result. The random numbers in the search for each session's trial order repeat those of the task code.

All 33 claims of `claims/broadway-2018.yaml` are tested and none is blocked. They are the headings of the sections below.

| Claim | Status |
|---|---|
| ospan-final-sample | tested |
[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 $TMPDIR/nb.txt | head -c 29500
```

```
ova-condition-by-drug']
def omni2(r, cov="os"):
    a = v.rm_anova(r.K, cov=getattr(r, cov))
    others = [a.p[k] for k in ("condition", "drug", "condition x Ospan", "drug x Ospan")]
    p = a.p["condition x drug"]
    return graded(p < .05 and min(others) >= .05, p < .05), {"F CxD": a.F["condition x drug"], "p CxD": p, "p condition": others[0], "p drug": others[1], "p cond x O": others[2], "p drug x O": others[3], "p Ospan": a.p["Ospan"]}
print("O2 (a), raw Ospan, decides:")
show("omnibus-ancova-condition-by-drug", omni2, "all")
print("\nO2 (b), z-scored Ospan, shown only:")
show("omnibus-ancova-condition-by-drug", lambda r: omni2(r, "z"), "all", variant="z-scored Ospan, shown only")
print("paper: F(2, 22) = 4.475, p = .023; all other effects p > .802")

##### [44] markdown cell-044 None
**Result: reproduced.** With raw Ospan the Condition x Drug interaction has F(2, 22) = 6.47, p = .006, and the other four within-person terms have p of .846 or more under (a). With z-scored Ospan, as the text says, the interaction has p = .669 and the effect of condition is significant.

##### [45] markdown cell-045 None
### filtering-condition-drug-ospan

> For Condition 3 against Condition 3+2 (distractor filtering), WM span moderates the effect of cabergoline on K, while the Condition x Drug interaction is not significant.

[... 490 more lines not kept]
```

**Agent calls Bash**

```bash
cat ../../attempts/broadway-2018-01.yaml | head -c 29500
```

```
schema_version: 3
id: broadway-2018-01
datasets:
- archive: openneuro
  id: ds003519
  version: 1.1.0
  doi: 10.18112/openneuro.ds003519.v1.1.0
  relation: primary
paper: doi:10.3758/s13415-018-0584-6
date: '2026-12-31'
entry: broadway-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
  runner:
[... 462 more lines not kept]
```

**Agent calls Bash**

```bash
cat ../../attempts/broadway-2018-01.yaml | tail -c +29501|head -c 29500
```

```
shuffle, exactly
    for 46 of the 50 sessions used and from the errors and the onset jitter for 3 more; one trial of sub-008
    stays open and is run both ways.
  - Run on 22 people, where the paper has 20.
  - The task code WM.m scores an unanswered target probe as -1 in the hit count, which the Methods do
    not say. This is shown as a variant (`task`) and does not decide.
- claim: table4-fa-in-cabergoline-unique
  outcome: reproduced
  notebook: reproduce_broadway_2018.ipynb
  output: claim:table4-fa-in-cabergoline-unique
  measured:
  - 0.211
  - 0.175
  assumed: true
  notes: Changes in R squared of .211 (F = 8.602, p = .009) and .175 (F = 6.918, p = .016), N = 22, under
    (a), and .201 and .175 with the open trial on a distractor. Under b and c they are significant but
    smaller (.129 to .162). The simple correlation is not significant (fig5a-fa-in-cabergoline-kdeltadd),
    so the unique variance appears only once Ospan is in the model. The match to the printed values is
    not evidence that the same probes were used; the paper's exact F values come from the 12 probes not
    on a distractor. With the order of participants.tsv neither change is significant.
[... 134 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 29000 ../../claims/broadway-2018.yaml
```

```
# Claims for Broadway et al. (2018), "Dopamine D2 agonist affects visuospatial working
# memory distractor interference depending on individual differences in baseline working memory
# span", doi:10.3758/s13415-018-0584-6, on OpenNeuro dataset ds003519.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC6686845, JATS XML flattened to text), with
# the Method, Results, figure legends and Tables 1 to 4. The text names no supplement of its own. Not
# supplied: the images of Figures 1 to 5 and the reference list. No value was read from a figure;
# every number below is printed in the text, a legend or a table.
# Code: the paper links no code and no data. It names E-Prime and Psychophysics Toolbox for the tasks
# and no statistics software, so no open detail is settled by code.
# Seen of the dataset: the registry's match record (papers/match/openneuro-ds003519.yaml) and its entry
# in targets/openneuro.json, which prints the title, 27 subjects, two sessions and a summary of file
# names. No file of the dataset was opened. No criterion was changed for what was seen.
#
# Data the paper used (Method; Results, Ospan).
# - 30 healthy people took part (12 female); 3 did not complete the study because of adverse reactions
#   to cabergoline; 2 of the other 27 were excluded as low Ospan outliers. Final N = 25 (age 18 to 26,
#   M = 20.56, SD = 2.256, 12 female).
[... 468 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +57400 $TMPDIR/nb.txt; date -u; ls ../../executed/broadway-2018; sed -n '/^- id: fig4-partial/,$p' ../../claims/broadway-2018.yaml | grep -v '^  - \|^    ' | head -5; sed -n '/id: fa-in-subsample/,/id: fa-in-no-drug/p;/id: table4-fa-in-cab/,$p' ../../claims/broadway-2018.yaml
```

```
Errors under cabergoline add .211 to R squared beyond Ospan and errors under placebo (p = .009) and .175 beyond Ospan (p = .016) under (a), both within tolerance. Under (b) and (c) both are significant with .129 to .162, outside tolerance. With the drug order of participants.tsv neither is significant.

##### [121] markdown cell-121 None
### table4-fa-in-placebo-not-unique

> FA-in errors under placebo explain no significant further variance in KΔDD beyond Ospan or FA-in errors under cabergoline.

(Results, Distractor-location encoding, paragraph 3; Table 4, models 1.2 and 2.3)

##### [122] code cell-122 ['claim:table4-fa-in-placebo-not-unique']
def t4p(q):
    a, b = v.r2_change(q.DD, [q.z], q.r.P), v.r2_change(q.DD, [q.z, q.r.C], q.r.P)
    return absent(a[4], b[4]), {"N": len(q.r), "dR2 model 1.2": a[0], "F 1.2": a[1], "p 1.2": a[4], "dR2 model 2.3": b[0], "F 2.3": b[1], "p 2.3": b[4]}
show("table4-fa-in-placebo-not-unique", t4p, "all", fa)
print("paper: model 1.2 dR2 .07, F(1, 17) = 1.70, p = .21; model 2.3 dR2 .11, F(1, 16) = 4.03, p = .06")

##### [123] markdown cell-123 None
**Result: reproduced.** Errors under placebo add .004 to R squared beyond Ospan (p = .729) and .040 beyond Ospan and errors under cabergoline (p = .218) under (a). No reading is significant. With the drug order of participants.tsv both are.

##### [124] code cell-124 None
[... 178 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; grep -ln '^verifications' attempts/*.yaml | head -400 | tail -3; ls schemas* 2>/dev/null; f=$(grep -ln 'protocol: pilot-20' $(grep -ln '^verifications' attempts/*.yaml) | tail -1); echo $f; sed -n '/^verifications/,$p' $f | head -90; ls docs docs/agents; git status --short
```

```
attempts/lee-2025-01.yaml
attempts/lee-2026-01.yaml
attempts/lefebvre-2008-01.yaml
attempt.schema.json
claims.schema.json
entry.schema.json
paper-match.schema.json
record.schema.json
attempts/zynudheen-2026-01.yaml
verifications:
- date: '2026-12-12'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: The first executed notebook with the conclusion cells and the summary removed, the helper
    module and the claims file, with the paper's full text. The verifier tested the Friedman, Tukey-Kramer
    on ranks, contrast, categorise and band_counts helpers on synthetic data and the kernel's actual
    standard deviation. It had no attempt record and took the claims from the claims file. Its report is
    transcripts/zynudheen-2026/verifier-1-report.md.
  results:
  - claim: methods-units-bees
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; python - <<'E'
import json
nb=json.load(open('executed/broadway-2018/reproduce_broadway_2018.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code' and i in (3,6,8,12,14,94,95,98):
        print('#####',i)
        for o in c['outputs']:
            print((''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])))[:6500])
E
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
FileNotFoundError: [Errno 2] No such file or directory: 'executed/broadway-2018/reproduce_broadway_2018.ipynb'
```

**Agent calls Bash**

```bash
pwd; ls executed/broadway-2018; cat > $TMPDIR/dump.py <<'E'
import json,sys
nb=json.load(open('executed/broadway-2018/reproduce_broadway_2018.ipynb'))
want=set(map(int,sys.argv[1].split(',')))
for i,c in enumerate(nb['cells']):
    if c['cell_type']=='code' and i in want:
        print('#####',i,c['metadata'].get('tags'))
        for o in c['outputs']:
            print((''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])))[:9000])
E
python $TMPDIR/dump.py 3,6,8,12,14,37,94,95,98,126
```

```
reproduce_broadway_2018.ipynb
result.json
##### 3 ['sanity']
People: 27  sessions: 54  trials per session: [150]
Ospan, same in Drug Study Quex.xlsx and NSF_Metadata.xlsx: True ; range 29 to 75 (possible 0 to 75)
Ids of the questionnaire tables agree with participants.tsv on sex and age: True True

Trials by condition trigger (1 = 3 red, 2 = 3 red + 2 yellow, 3 = 5 red) and probe (1 = on a target):
target  -1.0   0.0   1.0
type                    
-1.0       0    10    13
 1.0       1  1346  1341
 2.0       0  1343  1347
 3.0       2  1350  1347 
(-1 = trigger missing)

Array to probe (s), paper about 1 + 2 s: {'min': 3.03, '50%': 3.044, 'max': 3.074}
Response time (s), deadline 4 s: {'min': 0.308, '50%': 0.938, 'max': 3.994}
Trials with no answer: 73 in 19 sessions; largest {('sub-009', 1): 19, ('sub-006', 2): 18, ('sub-006', 1): 7}
Distinct _eeg.fdt files: 54 of 54
[... 238 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/agents/author-revise.md; python tools/entry.py --help; grep -n '"verifications"' -A60 schemas/attempt.schema.json | head -110; ls scripts 2>/dev/null | head
```

```
You are the author of the reproduction attempt `{attempt}` (entry `entries/{entry}`) in the reproduction registry, checked out in the current directory. An independent verifier has reviewed it; its round-{round} report is `{report}`. Follow docs/protocol.md, step 6 ("Hand over for verification") and the rules it refers to.

For each point in the report: fix what it found, or say why not. Add any output it asked for. Where it disagrees with an outcome, either change the outcome and say why, or keep it and record the disagreement. In round 2, no outcome may change: if you find one should, keep the verified outcome and write the change under `proposed` on that outcome (the new `outcome`, `blocked_by` if blocked, and a `reason`), with the analysis behind it shown in the notebook. A third verification round reviews proposed changes. Re-run the entry with `python tools/entry.py all entries/{entry}` and make every conclusion match the new numbers. Record the round under `verifications` in the attempt record: for each claim, whether the verifier agreed, the outcome it would give, its reason in its own words (quote or closely paraphrase the report, do not add to it), and what you changed in reply under `response`. In round 2 the verifier also reviews each finding rated `critical`: record what it said under the round's `findings` (the finding's number in the record's `findings`, from 1, whether it agreed, the severity it would give where it differs, and its reason in its own words). Where it did not agree, change the finding's `severity` to the verifier's, or keep it and record why under `response`. Keep the record's findings in their order and add any new one at the end, so that the numbers still point at the same findings. Do not commit or push: the workflow commits your changes.

The paper's full text is under `paper/`: read it to understand the claims. The claims file, which a reader wrote from the paper and a second reader checked, decides what is tested and how: do not 
[... 133 more lines not kept]
```

**Agent**

All the verifier's outcomes match mine, so the work is outputs and wording. The main open item is the drug order, so I'm opening the files the verifier listed.

**Agent calls Bash**

```bash
export UV_CACHE_DIR=$TMPDIR/uvc; which uv python; uv venv -q --python 3.13 $TMPDIR/env && uv pip install -q --python $TMPDIR/env/bin/python -r entries/broadway-2018/requirements.lock.txt; echo rc $?
cat > $TMPDIR/look.py <<'E'
import sys,io; sys.path.insert(0,'entries/broadway-2018')
import vswm as v, pandas as pd, scipy.io as sio, numpy as np
f=v.list_files()
for n,x in f.items():
    if not n.startswith('sub-') : print(x['size'],n)
print([n for n in f if n.startswith('sub-001')])
R="code/Resources for All Drug Subjs/"
print(v.read(f,'README').decode(errors='replace'))
print(v.read_tsv(f,'participants.tsv').head(6).to_string())
E
$TMPDIR/env/bin/python $TMPDIR/look.py
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
rc 0
27 CHANGES
869 README
338 dataset_description.json
284 .gitattributes
426 participants.json
945 participants.tsv
917 stimuli/McNabb WM/SequenceWM.mat
10893 stimuli/McNabb WM/WM.m
1174 code/CC_Quex.mat
19568 code/NSF_Metadata.xlsx
3654 code/Resources for All Drug Subjs/BP_AFFECT.m
26142 code/Resources for All Drug Subjs/BP_Affect.xlsx
23309 code/Resources for All Drug Subjs/Blinks.xlsx
460 code/Resources for All Drug Subjs/DR_Genes.mat
16888 code/Resources for All Drug Subjs/Drug Study Quex.xlsx
237 code/Resources for All Drug Subjs/Placebo_Sessions.mat
934 code/Resources for All Drug Subjs/Quex_DRUG.mat
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/look2.py <<'E'
import sys,io; sys.path.insert(0,'entries/broadway-2018')
import vswm as v, pandas as pd, scipy.io as sio, numpy as np
pd.set_option('display.width',250,'display.max_columns',60,'display.max_colwidth',60)
f=v.list_files()
R="code/Resources for All Drug Subjs/"
rd=lambda n:io.BytesIO(v.read(f,n))
print(v.read(f,'participants.json').decode())
for n in ["code/CC_Quex.mat",R+"DR_Genes.mat",R+"Placebo_Sessions.mat",R+"Quex_DRUG.mat"]:
    m=sio.loadmat(rd(n),simplify_cells=True); print('==',n)
    for k,x in m.items():
        if not k.startswith('__'): print(k,np.shape(x)); print(np.array2string(np.asarray(x),threshold=300,max_line_width=200) if not isinstance(x,dict) else x)
for n in ["code/NSF_Metadata.xlsx",R+"Blinks.xlsx",R+"BP_Affect.xlsx",R+"Drug Study Quex.xlsx"]:
    for s,d in pd.read_excel(rd(n),sheet_name=None,header=None).items():
        print('==',n,s,d.shape); print(d.iloc[:8 if 'NSF' not in n else 32,:].to_string())
import openpyxl
for n in ["code/NSF_Metadata.xlsx",R+"Blinks.xlsx",R+"BP_Affect.xlsx",R+"Drug Study Quex.xlsx"]:
    wb=openpyxl.load_workbook(rd(n))
    for ws in wb:
        for row in ws.iter_rows():
            for c in row:
                if c.comment: print('COMMENT',n,ws.title,c.coordinate,c.comment.text)
print(v.read(f,R+'BP_AFFECT.m').decode(errors='replace'))
E
$TMPDIR/env/bin/python $TMPDIR/look2.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/look3.py <<'E'
import sys,io; sys.path.insert(0,'entries/broadway-2018')
import vswm as v
f=v.list_files()
t=v.read(f,"stimuli/McNabb WM/WM.m").decode(errors='replace').splitlines()
for i,l in enumerate(t): print(i,l)
e=v.read_tsv(f,'sub-001/ses-01/eeg/sub-001_ses-01_task-VisualWorkingMemory_events.tsv'); print(e.head(14).to_string())
E
$TMPDIR/env/bin/python $TMPDIR/look3.py
```

```
{
  "participant_id": {
    "Description": "unique participant identifier"
  },
  "Original_ID": {
    "Description": "participant identifier from recording"
  },
  "sex": {
    "Description": "sex of the participant"
  },
  "age": {
    "Description": "age of the participant"
  },
  "sess1_Drug": {
    "Description": "Drug in session 1"
  },
  "sess2_Drug": {
    "Description": "Drug in session 2"
  }
}
[... 247 more lines not kept]
```

```
0 %%%% Anne Collins
1 %%%% LNCC, Brown University
2 %%%% juillet 2010
3 %%%% projet: apprentissage d'une structure hierarchique de type contextes,
4 %%%% TS.
5 %%%% Tache de WM de Baier et al 2010
6 %%%%
7 %%%% Re-edited by JFC 02/03/2012 to do with EEG
8 
9 clear all;
10 
11 % % get the subject number for data storage
12 subject_number = input('Enter the subject number :\n','s');  %
13 
14 sujet=subject_number;
15 
16 % Initialize joystick
17 JoyMEX('init',0);
18 
19 % % % Initialize port, set to 0
[... 363 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/look4.py <<'E'
import sys,io; sys.path.insert(0,'entries/broadway-2018')
import vswm as v, pandas as pd, scipy.io as sio, numpy as np
from scipy import stats
pd.set_option('display.width',250,'display.max_columns',60,'display.max_colwidth',60,'display.max_rows',300)
f=v.list_files()
R="code/Resources for All Drug Subjs/"
rd=lambda n:io.BytesIO(v.read(f,n))
nsf=pd.read_excel(rd("code/NSF_Metadata.xlsx"),header=None)
print(nsf[nsf[0].isin(range(300,340))|nsf[0].isin(range(400,440))].drop(columns=[3]).to_string()); print(nsf.tail(5).to_string())
print(nsf[3].dropna().tail(12).tolist())
b=pd.read_excel(rd(R+"Blinks.xlsx"),header=None); print(b.iloc[25:].to_string())
q=sio.loadmat(rd(R+"Quex_DRUG.mat"),simplify_cells=True)
print([k for k in q]); np.set_printoptions(suppress=True,linewidth=220,precision=2); print(q['Quex'][:6])
people=v.read_tsv(f,'participants.tsv')
bp=pd.read_excel(rd(R+"BP_Affect.xlsx")); bp.columns=[str(c).strip() for c in bp.columns]; bp=bp.set_index('Participant').apply(pd.to_numeric,errors='coerce')
g1=bp.DrugGuess.reindex(people.Original_ID).to_numpy(); g2=bp.DrugGuess.reindex(people.Original_ID+100).to_numpy()
s1=(people.sess1_Drug=='Cab').to_numpy()
drug=np.where(s1,g1,g2); pl=np.where(s1,g2,g1)
print('guess tsv drug',np.nanmean(drug),'placebo',np.nanmean(pl),stats.ttest_rel(drug,pl,nan_policy='omit'), np.isnan(drug-pl).sum(), stats.wilcoxon((drug-pl)[~np.isnan(drug-pl)]))
bb=b.iloc[1:].copy(); 
for c1,c2,n in ((3,14,'R1'),(8,19,'R2')):
    x=pd.to_numeric(bb.set_index(0)[c1],errors='coerce').reindex(people.Original_ID).to_numpy(float); y=pd.to_numeric(bb.set_index(0)[c2],errors='coerce').reindex(people.Original_ID).to_numpy(float)
    d=np.where(s1,x-y,y-x); print(n,np.nanmean(d),stats.ttest_1samp(d[~np.isnan(d)],0),(~np.isnan(d)).sum())
print(b[11].dropna().tolist())
E
$TMPDIR/env/bin/python $TMPDIR/look4.py
```

**Agent calls Bash**

```bash
grep -n -i 'guess\|blind\|blink\|expectan\|order\|counterbal\|session' paper/*.txt | cut -c1-900 | head -20; grep -n -i 'missed\|omission\|no response\|respon' paper/*.txt | cut -c1-500 | head; grep -n -A6 -i 'FA-in' paper/*.txt | cut -c1-1200 | head -60
```

```
Exit code 1
      0       1   2   4   5    6    7    8       9      10
81   401    Male  23  10  37  NaN  NaN  NaN     NaN    NaN
82   302    Male  30   0  39  NaN  NaN  NaN     NaN    NaN
83   403  Female  24   4  13  NaN  NaN  NaN     NaN    NaN
84   304    Male  19   8  35  NaN  NaN  NaN     NaN    NaN
85   305  Female  19   5  39  NaN  NaN  NaN     NaN    NaN
86   306  Female  24   3  36    2   68   72  5 4.5"    118
87   307    Male  19   7  36    1   71   74  5' 10"    140
88   308    Male  23  10  38    2   52   66   6' 2"    210
89   309    Male  23   0  35    1   63   70  174 cm  62 kg
90   310  Female  18   1  36    1   68   70    5'5"    117
91   311    Male  19   7  38    2   57   66    6'1"    180
92   312  Female  18   2  34  NaN   36   59      5'    135
93   313  Female  19   0  39    1   75   75    5'4"    135
94   314    Male  19   4  39  NaN   39   61   5' 8"    160
95   315    Male  18   5  38    1   72   73    5'5"    120
96   316    Male  20   0  39    1   61   69    5'8"    150
97   317    Male  18   2  19    2   37   59    6'1"    185
98   318    Male  18   4  37    2   64   71   5'11"    170
[... 91 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json
P='entries/broadway-2018/reproduce_broadway_2018.ipynb'
nb=json.load(open(P)); C=nb['cells']; by={c['id']:c for c in C}
src=lambda i:''.join(by[i]['source'])
def put(i,s): by[i]['source']=s.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); put(i,s.replace(a,b))
def after(i,new,kind,s,tags=None):
    k=next(n for n,c in enumerate(C) if c['id']==i)
    c=dict(cell_type=kind,id=new,metadata=({'tags':tags} if tags else {}),source=s.splitlines(True))
    if kind=='code': c.update(execution_count=None,outputs=[])
    C.insert(k+1,c); by[new]=c

rep('cell-004','used = ["participants.tsv",','used = ["README", "participants.tsv",')
rep('cell-004','RES + "BP_AFFECT.m"]','RES + "BP_AFFECT.m",\n        RES + "Quex_DRUG.mat", RES + "DR_Genes.mat", RES + "Blinks.xlsx", "code/CC_Quex.mat"]')
rep('cell-008','one = events[("sub-001", 1)]','''one = events[("sub-001", 1)]
gap = events["sub-016", 1]
j = np.flatnonzero(raw["sub-016", 1].target.isna())[0]
row = gap.index[(gap.onset == raw["sub-016", 1].stim[j])][0]
print(f"Raw rows around a missing probe trigger (sub-016 session 1, trial {j + 1}):\\n" + gap.loc[row - 3:row + 4, ["onset", "trial_type", "value"]].to_string())
k = next(k for k, t in raw.items() if t.type.isna().any())
print(f"Raw rows at a missing first array trigger ({k[0]} session {k[1]}):\\n" + events[k].loc[:5, ["onset", "trial_type", "value"]].to_string())''')
rep('cell-014','Three files give the order' if False else 'print("\\nBP_AFFECT.m, the authors\' script:','''readme = v.read(files, "README").decode(errors="replace")
print("\\nREADME, signed by an author:", readme[readme.index("Subjects had IDs"):readme.index("Task included")].strip())
print("\\nBP_AFFECT.m, the authors' script:''')
after('cell-014','cell-014b','code','''raw_nsf = nsf["DRUG SESSION"].reindex(people.Original_ID).astype(int)
print("NSF_Metadata.xlsx, column 'DRUG SESSION' as stored, by Original_ID:\\n", raw_nsf.to_dict())
print("Rows that have a value in it:", int(nsf["DRUG SESSION"].notna().sum()), "; same number as the placebo session of Placebo_Sessions.mat in", int((raw_nsf.to_numpy() == people.placebo_mat).sum()), "of 27")
print("Placebo_Sessions.mat as stored:\\n", placebo_sessions.tolist())

print("\\nDo the other files hold a session or drug code?")
for n in (RES + "Quex_DRUG.mat", RES + "DR_Genes.mat", "code/CC_Quex.mat"):
    m = sio.loadmat(io.BytesIO(v.read(files, n)), simplify_cells=True)
    for k, x in m.items():
        if not k.startswith("__"):
            print(f"{n.split('/')[-1]}: {k} {np.shape(x)}", list(x) if "HDR" in k else "first row " + str(np.round(np.asarray(x, float)[0], 2).tolist()))
q = sio.loadmat(io.BytesIO(v.read(files, RES + "Quex_DRUG.mat")), simplify_cells=True)["Quex"]
print("Quex_DRUG.mat columns equal to the Ospan of Drug Study Quex.xlsx:", [i for i in range(q.shape[1]) if np.array_equal(q[:, i], quex[OSPAN].reindex(q[:, 0]).to_numpy(float))])
for name, d in pd.read_excel(io.BytesIO(v.read(files, RES + "Blinks.xlsx")), sheet_name=None, header=None).items():
    print(f"Blinks.xlsx, {name} {d.shape}:", [str(x) for x in d.iloc[0].dropna()] if len(d) else "empty")

print("\\nBP_Affect.xlsx, 'DrugGuess' (did you think you were given a drug? 0 to 4), which BP_AFFECT.m compares between sessions:")
g = np.array([bp.DrugGuess.loc[people.Original_ID].to_numpy(), bp.DrugGuess.loc[people.Original_ID + 100].to_numpy()])
for lab, col in (("Placebo_Sessions.mat", "placebo_mat"), ("participants.tsv", "placebo_tsv")):
    one = (people[col] == 1).to_numpy()
    d, p = np.where(one, g[1], g[0]), np.where(one, g[0], g[1])
    r = stats.ttest_rel(d, p)
    print(f"  order of {lab}: drug session {d.mean():.2f}, placebo session {p.mean():.2f}, t(26) = {r.statistic:.2f}, p = {r.pvalue:.3f}")
''')
put('cell-015','''The two tables of the dataset that name the drug session (participants.tsv, NSF_Metadata.xlsx) say the opposite of the file that names the placebo session (Placebo_Sessions.mat), for all 27 people. At least one of them is wrong.

The evidence on which order is true points both ways, and the question is open:

- For participants.tsv: the README, signed by an author of the paper, says of a person's two visits "If he got cab first we indicated that in the Sess1_Drug column". NSF_Metadata.xlsx agrees with it, if its column "DRUG SESSION" holds the number of the session with the drug. The file has no legend for that column. Its number is the one that Placebo_Sessions.mat gives for the placebo session in all 27 people.
- For Placebo_Sessions.mat: the authors' script BP_AFFECT.m takes placebo from it, and the paper's Table 1 is matched with it, for each drug, to three decimals with the task code's score. With the order of participants.tsv the values of cabergoline and placebo are exchanged. This shows which order the paper used, not which is true.
- Neither: blood pressure, heart rate and symptoms do not differ between the sessions. People's own guess of having had the drug is higher in the drug session of Placebo_Sessions.mat, but not significantly. Quex_DRUG.mat, DR_Genes.mat, CC_Quex.mat and Blinks.xlsx hold questionnaires, genes, blink counts and times after the drug or placebo, and no drug code.

Assumption: the outcomes below use the order of Placebo_Sessions.mat, because they test the paper's own analysis. Every table also gives the result with the order of participants.tsv. If participants.tsv is right, the paper's drug and placebo are exchanged, and every claim about the direction of the drug effect is reversed. A result below that names a direction of the drug effect is therefore conditional on this order. Only the authors can settle it.''')
after('cell-016','cell-016b','markdown','''Where a claim must hold under every reading of O1 and the readings disagree, the outcome is that of reading (a). This is an assumption of this attempt, not a rule of the claims file. Reading (a) is preferred because Table 1 fits a denominator of 25 trials (O1) and the task code counts only a pressed yes as a false alarm. It decides one claim, `table2-ospan-other-cells`.

The next cell prints the values per person behind the tests: K in each cell, the decrement under reading (a) and under the task code's score, and the unanswered trials by person, drug, condition and probe type.''')
after('cell-016b','cell-016c','code','''A, T = runs["mat", "a"], runs["mat", "task"]
names_c = {(c, d): f"{v.CONDS[c]}{d}" for c, d in v.CELLS}
print("Per person, order of Placebo_Sessions.mat (P placebo, C cabergoline). K by reading (a); KD = K 3+2 minus K 3:")
per = A.K.rename(columns=lambda c: c).copy()
per.columns = ["K " + names_c[c] for c in v.CELLS]
per.insert(0, "Ospan", A.os)
for lab, r in (("a", A), ("task", T)):
    per[f"KD P {lab}"], per[f"KD C {lab}"] = r.D.P, r.D.C
print(per.round(2).to_string())
print("\\nK by the task code's score:")
print(T.K.set_axis([names_c[c] for c in v.CELLS], axis=1).round(2).to_string())
miss = pd.concat({k: t[t.correct.isna()] for k, t in A.sessions.items()}, names=["person", "drug", "trial"]).reset_index()
print("\\nUnanswered trials of the 25 people by person, drug, condition and probe (1 = on a target):", len(miss))
print(miss.assign(condition=miss.type.map(v.CONDS), probe=miss.target.astype(int)).pivot_table(index=["person", "drug"], columns=["condition", "probe"], values="trial", aggfunc="count", fill_value=0).to_string())
chg = (T.D - A.D)[["P", "C"]]
big = chg.abs().max(axis=1).sort_values(ascending=False)
print("\\nPeople whose KD changes between the two scorings:", {k: {d: round(chg.loc[k, d], 2) for d in "PC"} for k in big.index[big > 1e-9]})
print("Ospan with KD under placebo, leaving out one person at a time, r (p):")
for lab, r in (("a", A), ("task", T)):
    x = {s: v.pearson(r.os.drop(s), r.D.P.drop(s)) for s in r.os.index}
    lo, hi = min(x, key=lambda s: x[s][0]), max(x, key=lambda s: x[s][0])
    print(f"  {lab}: all 25 {v.pearson(r.os, r.D.P)[0]:.3f}; lowest {x[lo][0]:.3f} ({x[lo][1]:.3f}) without {lo}; highest {x[hi][0]:.3f} ({x[hi][1]:.3f}) without {hi}; p < .05 in {sum(p < .05 for _, p in x.values())} of 25")
''')
rep('cell-095','b = fa["mat", "off+task 8:out"]','b, c_ = fa["mat", "off+task 8:out"], fa["mat", "off+task 8:in"]')
rep('cell-095','"NOT on a distractor, task score": table3(b)}','"NOT on it, task score, 8:out": table3(b), "NOT on it, task score, 8:in": table3(c_)}')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')
E
head -c 300 entries/broadway-2018/reproduce_broadway_2018.ipynb; git diff --stat; python $TMPDIR/edit.py; git diff --stat; time python tools/entry.py all entries/broadway-2018 2>&1 | tail -15; python - <<'E'
import json
nb=json.load(open('executed/broadway-2018/reproduce_broadway_2018.ipynb'))
for c in nb['cells']:
    if c['id'] in('cell-004','cell-008','cell-014','cell-014b','cell-016c','cell-095','cell-126') or 'error' in str([o.get('output_type') for o in c.get('outputs',[])]):
        print('#####',c['id'])
        for o in c['outputs']: print(''.join(o.get('text',[])) or str(o)[:1500])
E
```

```
{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "cell-000",
   "metadata": {},
   "source": [
    "# Reproducing Broadway et al. (2018) from ds003519\n",
    "\n",
    "Paper: Broadway JM, Frank MJ, Cavanagh JF (2018). Dopamine D2 agonist affects visuospatial working memory distractor interfe .../broadway-2018/reproduce_broadway_2018.ipynb    | 100 +++++++++++++++++++--
 1 file changed, 93 insertions(+), 7 deletions(-)
Installed kernelspec registry-broadway-2018 in executed/broadway-2018/.venv/share/jupyter/kernels/registry-broadway-2018
0 error(s)
pass  reproduce_broadway_2018.ipynb  (98 s)

real	1m53.350s
user	5m39.665s
sys	0m3.920s
##### cell-004
21ee5a7ecda5d5cb5179185e3bd8c22e7319bfcb README
[... 303 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
import json
nb=json.load(open('executed/broadway-2018/reproduce_broadway_2018.ipynb'))
for c in nb['cells']:
    if c['id'] in('cell-055','cell-067','cell-070','cell-076','cell-091','cell-082','cell-104','cell-107','cell-113','cell-116','cell-119','cell-122','cell-101','cell-110','cell-061'):
        print('#####',c['id'])
        for o in c['outputs']: print(''.join(o.get('text',[])) or str(o)[:1500])
E
```

```
##### cell-055

p of paired t tests, high = above 68 (decides):
drug order   O1  smallest of six  low 3  low 3+2  low 5  high 3  high 3+2  high 5  low mean K  high mean K
       mat    a            0.061  0.947    0.400  0.379   0.061     0.958   0.941       0.441        0.604
       mat    b            0.054  0.896    0.277  0.401   0.054     0.959   0.737       0.408        0.476
       mat    c            0.057  0.743    0.444  0.474   0.057     0.537   0.990       0.552        0.749
       mat task            0.069  0.859    0.320  0.293   0.069     0.764   0.847       0.336        0.508
       tsv    a            0.061  0.947    0.400  0.379   0.061     0.958   0.941       0.441        0.604
       tsv    b            0.054  0.896    0.277  0.401   0.054     0.959   0.737       0.408        0.476
       tsv    c            0.057  0.743    0.444  0.474   0.057     0.537   0.990       0.552        0.749
       tsv task            0.069  0.859    0.320  0.293   0.069     0.764   0.847       0.336        0.508

p of paired t tests, high = 68 or more (shown only):
drug order   O1  smallest of six  low 3  low 3+2  low 5  high 3  high 3+2  high 5  low mean K  high mean K
       mat    a            0.121  0.892    0.268  0.348   0.121     0.833   1.000       0.354        0.729
       mat    b            0.100  0.947    0.193  0.371   0.100     0.919   0.793       0.330        0.578
       mat    c            0.129  0.911    0.304  0.417   0.129     0.411   0.874       0.433        0.951
       mat task            0.120  0.721    0.212  0.285   0.120     0.851   0.852       0.280        0.576
       tsv    a            0.121  0.892    0.268  0.348   0.121     0.833   1.000       0.354        0.729
[... 345 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/"results"/,/^    }/p' schemas/attempt.schema.json | head -110; grep -n 'verifications' tools/entry.py | head -20; grep -h -A3 'by: Independent agent' attempts/*.yaml | grep -A3 -m2 'conclusion cells' ; cat .gitignore | head -30; git check-ignore executed
```

```
"results"
        ],
        "properties": {
          "date": {
            "type": "string",
            "format": "date"
          },
          "kind": {
            "enum": [
              "agent",
              "person",
              "paper_author"
            ]
          },
          "by": {
            "type": "string"
          },
          "results": {
            "type": "array",
            "items": {
[... 122 more lines not kept]
```

**Agent**

Next: the conclusions, summary, README, record and round-1 verification entry.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit2.py <<'E'
import json
P='entries/broadway-2018/reproduce_broadway_2018.ipynb'
nb=json.load(open(P)); by={c['id']:c for c in nb['cells']}
src=lambda i:''.join(by[i]['source'])
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a,s.count(a)); by[i]['source']=s.replace(a,b).splitlines(True)
def app(i,b): by[i]['source']=(src(i).rstrip()+' '+b).splitlines(True)
rep('cell-016c','{k: {d: round(chg.loc[k, d], 2) for d in "PC"} for k in big.index[big > 1e-9]}','{k: {d: round(float(chg.loc[k, d]), 2) for d in "PC" if abs(chg.loc[k, d]) > 1e-9} for k in big.index[big > 1e-9]}')
rep('cell-016c','per = A.K.rename(columns=lambda c: c).copy()','per = A.K.copy()')
rep('cell-076','print("paper: KDD .110','''m = T.D.index != "sub-009"
hi = SPLITS[SPLIT](T.os)
b = stats.ttest_rel(T.D.P[hi & m], T.D.C[hi & m])
print(f"\\nTask code's score without sub-009 (19 unanswered trials under placebo): high group t({int((hi & m).sum()) - 1}) = {b.statistic:.3f}, p = {b.pvalue:.3f}")
print("paper: KDD .110''')
app('cell-029','The drug order was chosen partly because it fits this table, so the higher mean under cabergoline is built into that choice and is not evidence for it. The true direction is unresolved.')
app('cell-038','With the drug order of participants.tsv the three correlations change sign and six of nine tests agree, which is also partial.')
app('cell-041','The term does not depend on the drug order, but the direction of the moderation does.')
rep('cell-056',"which is well below the paper's .319.","which is close to .05 and well below the paper's .319. The printed p > .319 does not hold for the six tests even with the task code's score (smallest p .069). It fits better one test per group on K averaged over conditions, with p of .441 and .604 under (a), and .336 and .508 with the task code's score.")
rep('cell-062','which would make the claim partially reproduced.','which would make the claim partially reproduced. The outcome rests on the assumption that reading (a) decides when the readings disagree, and on the drug order: with that of participants.tsv one of the five is significant (.434 under (a)).')
app('cell-068','The outcome therefore rests on raw Ospan and does not show a larger average decrement under cabergoline. With the drug order of participants.tsv the larger decrement is under placebo.')
app('cell-071','The slope of the drug difference on Ospan is -.052 per point under (a), and +.052 with the drug order of participants.tsv.')
rep('cell-077',"The task code's score gives the paper's three tests exactly, none significant.","The task code's score gives the paper's three tests exactly, none significant, so with that score the claim would be reproduced. That rests on one session: sub-009 left 19 trials unanswered under placebo, and without this person the high group differs with the task code's score too.")
rep('cell-080',"which the task code's score gives exactly.","which the task code's score gives exactly, so with that score the claim would be reproduced. The difference between the scorings comes mostly from sub-009, whose decrement under placebo goes from -.36 to -1.08. Without this person the task code's score gives r = .498, p = .013.")
rep('cell-089',"by more than the tolerance.","by more than the tolerance. The task code's score gives -.543, with which the claim would be reproduced.")
rep('cell-092',"The task code's score gives the four printed values.","The task code's score gives the four printed values, with which the claim would be reproduced.")
rep('cell-096',"The printed values of Table 3 and of the text are matched by the 12 negative probes that were not on a distractor, with a missing answer counted as -1. Taking the open error of sub-008 as on a distractor gives 20 people and the printed values, as the claim tables below show in the rows `off+task 8:in`.","The printed values of Table 3 and of the text are matched by the 12 negative probes that were not on a distractor, with a missing answer counted as -1 and the open error of sub-008 taken as on a distractor (last column, and the rows `off+task 8:in` below). This suggests that the paper's FA-in errors are errors away from distractors. That is inferred from the match: the authors' analysis code for it is not in the dataset, and how it came about is not shown.")
app('cell-096',"By M5 the FA-in analyses use the people with at least one such error. That is 22 people here, not the paper's 20, in every claim below.")
rep('cell-108','r = .095, p = .674 under (a)','r = .095, p = .674 in 22 people under (a)')
rep('cell-114','r is -.117 (cabergoline, p = .603) and -.270 (placebo, p = .225) under (a)','In 22 people r is -.117 (cabergoline, p = .603) and -.270 (placebo, p = .225) under (a)')
rep('cell-120','**Result: reproduced.** Errors under cabergoline add','**Result: reproduced.** In 22 people, where the paper has 20, errors under cabergoline add')
app('cell-120','The support is weak: only reading (a) is within tolerance, and the errors under cabergoline are not correlated with the drug effect on the decrement by themselves (`fig5a-fa-in-cabergoline-kdeltadd`).')
rep('cell-123','**Result: reproduced.** Errors under placebo','**Result: reproduced.** In 22 people errors under placebo')
s='cell-125'
rep(s,'Most outcomes that involve the direction of the drug effect rest on the drug order of Placebo_Sessions.mat. With that of participants.tsv the moderation by span is as strong but reversed.','''Every outcome that involves the direction of the drug effect is conditional on the drug order of Placebo_Sessions.mat, which is the one the paper used. The dataset's README, signed by an author, points to participants.tsv, which has the opposite order. With that order the moderation by span is as strong but reversed. The true direction of the drug effect is unresolved, and only the authors can settle it.''')
rep(s,'It accounts for the claims on K that are partially or not reproduced, where the effect found here is stronger than the paper\'s.','With it `fig3a-ospan-kdelta-placebo`, `fig2b-group-tests-not-significant`, `fig4-partial-correlations` and `fig3c-ospan-kdeltadd` would all be reproduced. Under the readings of the Methods the effects are stronger than the paper\'s. For the first two, the paper\'s absence of an effect rests on the 19 unanswered trials of one person, sub-009, under placebo.')
rep(s,"On those that were, fewer of the paper's FA-in results hold.","This is inferred from the match, not shown. On the probes that were on a distractor, FA-in errors under cabergoline are not correlated with the drug effect on the decrement, so the paper's reading, that the drug led people to encode distractor locations, is not supported by them. Only the unique variance in the regression is found, and that weakly. These claims are tested on 22 people, not 20.")
rep(s,'- The scale of Ospan.',"- Readings that disagree. Where a claim must hold under every reading of O1 and they differ, reading (a) decides. This is an assumption of this attempt and decides `table2-ospan-other-cells` alone.\n- The scale of Ospan.")
rep(s,'- The drug order is given in two opposite ways.','- The drug order is given in two opposite ways, for all 27 people.')
json.dump(nb,open(P,'w'),indent=1,ensure_ascii=False); open(P,'a').write('\n')

P='entries/broadway-2018/README.md'; s=open(P).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r('''  direction of every drug effect is reversed. The files do not show which is true.''','''  direction of every drug effect is reversed. The dataset's README, signed by an author, points to
  `participants.tsv`. The files do not show which is true, so the direction is unresolved.''')
r('''- The paper's values for errors at distractor locations are matched by the probes that were not at a
  distractor location.''','''- The paper's values for errors at distractor locations are matched by the probes that were not at a
  distractor location. This is inferred from the match. The claims are tested on the probes that were
  at one, in 22 people where the paper has 20.''')
r('''  on K are matched with that score. The outcomes count hits as the Methods describe.''','''  on K are matched with that score. The outcomes count hits as the Methods describe. With the task
  code's score, three of the claims not reproduced (`fig2b-group-tests-not-significant`,
  `fig3a-ospan-kdelta-placebo`, `fig4-partial-correlations`) and `fig3c-ospan-kdeltadd` would be
  reproduced.''')
r('It takes about a minute.','It takes about two minutes.')
open(P,'w').write(s)
E
python $TMPDIR/edit2.py
(python tools/entry.py check entries/broadway-2018 > $TMPDIR/check.log 2>&1) & (python tools/entry.py run entries/broadway-2018 > $TMPDIR/run.log 2>&1) & 
python - <<'E'
import yaml
P='attempts/broadway-2018-01.yaml'
t=open(P).read(); d=yaml.safe_load(t)
for w in (90,95,100,105,110,120):
    print(w, yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w)==t)
E
wait; tail -3 $TMPDIR/check.log $TMPDIR/run.log
python - <<'E'
import json
nb=json.load(open('executed/broadway-2018/reproduce_broadway_2018.ipynb'))
for c in nb['cells']:
    if c['id'] in('cell-016c','cell-076','cell-124'): print(c['id'],''.join(o_t for o in c['outputs'] for o_t in o.get('text',[]))[-900:])
E
```

```
90 False
95 False
100 False
105 False
110 False
120 False
error: unexpected argument '-3' found

  tip: to pass '-3' as a value, use '-- -3'

Usage: tail [OPTION]... [FILE]...

For more information, try '--help'.
cell-016c 2
sub-009 P     2  3   1  9  1  3
sub-010 C     0  0   0  0  1  0
sub-012 C     0  0   0  0  0  1
sub-016 C     1  1   0  0  0  0
        P     0  1   0  0  0  1
sub-018 P     0  0   0  0  0  1
[... 24 more lines not kept]
```

**Agent**

The leave-one-out check confirms it: with the task code's score, the high-span test is significant once sub-009 is removed (p = .008). Now the record.

**Agent calls Bash**

```bash
cat > $TMPDIR/rt.py <<'E'
import yaml,difflib
t=open('attempts/broadway-2018-01.yaml').read(); d=yaml.safe_load(t)
best=min((sum(1 for l in difflib.unified_diff(t.splitlines(),yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w).splitlines(),lineterm='',n=0)),w) for w in range(88,112))
print(best)
print('\n'.join(list(difflib.unified_diff(t.splitlines(),yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=best[1]).splitlines(),lineterm='',n=0))[:20]))
E
python $TMPDIR/rt.py; cat $TMPDIR/check.log $TMPDIR/run.log | tail -n 6; git status --short | grep -v '^??'
```

```
(11, 100)
--- 
+++ 
@@ -298,4 +298,4 @@
-    target probes as -1. The drug order changes only signs. A reader answered this attempt's question on
-    the median split by amending M4, so that the printed sizes of 13 and 12 decide it. In the data that
-    is high as above 68, the split already used, so the numbers and the outcome are unchanged. The outcome
-    no longer rests on an assumption, and 68 or more is a variant that does not decide.
+    target probes as -1. The drug order changes only signs. A reader answered this attempt's question
+    on the median split by amending M4, so that the printed sizes of 13 and 12 decide it. In the data
+    that is high as above 68, the split already used, so the numbers and the outcome are unchanged. The
+    outcome no longer rests on an assumption, and 68 or more is a variant that does not decide.
0 error(s)
Installed kernelspec registry-broadway-2018 in executed/broadway-2018/.venv/share/jupyter/kernels/registry-broadway-2018
pass  reproduce_broadway_2018.ipynb  (97 s)
 M entries/broadway-2018/README.md
 M entries/broadway-2018/reproduce_broadway_2018.ipynb
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml,json
nbp='entries/broadway-2018/reproduce_broadway_2018.ipynb'
nb=json.load(open(nbp))
for c in nb['cells']:
    if c['id']=='cell-080':
        c['source']=(''.join(c['source']).rstrip()+' Reading (a) leans on one person as well: leaving out sub-016 gives r = .335, p = .110, and leaving out any other person keeps p below .05.').splitlines(True)
json.dump(nb,open(nbp,'w'),indent=1,ensure_ascii=False); open(nbp,'a').write('\n')

P='attempts/broadway-2018-01.yaml'
d=yaml.safe_load(open(P)); O={o['claim']:o for o in d['outcomes']}
def app(c,s): O[c]['notes']=O[c]['notes'].rstrip()+' '+s
D="The direction is conditional on the drug order: the dataset's README, signed by an author, points to participants.tsv, so the true direction is unresolved."
for c in ('table1-k-condition-by-drug','fig4-ospan-k3-cabergoline','kdelta-drug-effect','kdelta-drug-by-ospan','fig2b-crossover-means','fig3b-ospan-kdelta-cabergoline','fig3ab-correlations-differ','fig3c-ospan-kdeltadd','table3-ospan-kdeltadd-subsample','table4-fa-in-cabergoline-unique','table4-fa-in-placebo-not-unique','table2-ospan-other-cells'):
    app(c,D)
app('fig2b-group-tests-not-significant',"With the task code's score the claim would be reproduced, but that rests on sub-009, who left 19 trials unanswered under placebo; without this person that score gives t(11) = 3.235, p = .008 in the high group.")
app('fig3a-ospan-kdelta-placebo',"The claim would then be reproduced. The difference comes mostly from sub-009, with 19 unanswered trials under placebo; without this person the task code's score gives r = .498, p = .013. Under (a) p stays below .05 whoever is left out, except sub-016 (r = .335, p = .110).")
app('fig3c-ospan-kdeltadd',"With the task code's score the claim would be reproduced.")
app('fig4-partial-correlations',"With the task code's score the claim would be reproduced.")
app('fa-in-no-drug-effect','The match on the other 12 probes suggests that the paper used them; this is inferred, not shown.')
app('table4-fa-in-cabergoline-unique','The support is weak, as only reading (a) is within tolerance.')
n=0
for o in d['outcomes']:
    for i,x in enumerate(o.get('deviations',[])):
        if 'Placebo_Sessions.mat' in x and 'Assumed because' in x:
            o['deviations'][i]=x.replace('The files do not show which order is true.',"The README, signed by an author, points to participants.tsv, so the files do not show which order is true."); n+=1
        if x.startswith('Readings a, b and c of O1 differ'):
            o['deviations'][i]=x+" That reading (a) decides when the readings differ is this attempt's own assumption, not a rule of the claims file."
print(n)
F=d['findings']
F[0]['statement']=F[0]['statement'].replace("Blood pressure, heart rate and symptoms do not settle","The README, signed by an author, says that the sess1_Drug column shows who had cabergoline first, which supports participants.tsv. NSF_Metadata.xlsx has no legend for its column, whose number is that of the placebo session in Placebo_Sessions.mat for all 27. Blood pressure, heart rate, symptoms and people's own guess of the drug (p = .136) do not settle")
F[4]['statement']=F[4]['statement'].replace('Question for the authors:','That the paper used the other 12 probes is inferred from this match, not shown. Question for the authors:')
F[5]['statement']=F[5]['statement'].rstrip()+" The paper's two non-significant results rest on one of them, sub-009 under placebo (19 unanswered): without this person they are significant with the task code's score too (r = .498, p = .013, and p = .008)."
F[6]['statement']=F[6]['statement'].replace('and participants.tsv says the opposite.','and participants.tsv, which the README points to, says the opposite.')
for k,w in ((0,'README, signed'),(4,'is inferred from'),(6,'README points')): assert w in F[k]['statement'],k

NC='No change. The outcome does not depend on the drug order.'
DIR='(Problem 1) The drug direction is one of those the verifier marks as conditional on the drug order. '
DR='The result and notes now say that the direction is conditional on the drug order and unresolved. Outcome unchanged.'
N22='(Problem 6) The claim is run on 22 people, which follows from M5 but should be stated beside the outcome.'
T=' (Problem 2) The paper\'s numbers are matched only by WM.m\'s formula, which subtracts one hit for each unanswered target probe. It is not a hit rate as M2 defines it, so keeping it as a non-deciding variant is right; it explains this result, and the claim would be reproduced under that score.'
R={
'ospan-final-sample':('64.963 / 11.315, N = 25, 67.760 / 5.349, range 54 to 75. All within tolerance.','No change.'),
'k-condition-main-effect':('F = 48.9 to 63.1, all corrected pairs p <= .007, and the three means are within tolerance under a, b and c. It could not check per-person values, as K by cell and the unanswered trials by person, condition and probe type were not printed.','A new cell prints K per person and cell under reading (a) and the task code\'s score, and the unanswered trials by person, drug, condition and probe type. Outcome unchanged.'),
'distractor-decrement':('-0.126 to -0.134, corrected p = .002 to .007.','No change.'),
'table1-k-condition-by-drug':('6 of 6 means within tolerance and cabergoline higher in every condition. Under the order of participants.tsv only 2 to 4 means fit and the order flips. (Problem 1) The notebook uses Placebo_Sessions.mat mainly because it matches the paper\'s Table 1, which makes the "cabergoline higher" part circular. The choice is reasonable for testing the paper\'s own analysis. The notebook omits that the README, signed by an author, says "If he got cab first we indicated that in the Sess1_Drug column", which supports participants.tsv, so the true drug direction is unresolved and the conclusions must say so. It asked for any session or drug coding in Quex_DRUG.mat, DR_Genes.mat and Blinks.xlsx, the README sentence, and the raw "DRUG SESSION" column with any legend.','The README sentence is printed and quoted. A new cell prints the raw DRUG SESSION column (no legend; its number is the placebo session of Placebo_Sessions.mat in all 27) and shows that Quex_DRUG.mat, DR_Genes.mat, CC_Quex.mat and Blinks.xlsx hold no drug code. It also compares people\'s guess of the drug between sessions, which does not settle the order (p = .136). The result says that the higher mean under cabergoline is built into the choice, and the summary, README and finding 1 say that the direction is unresolved. Outcome unchanged.'),
'k-no-drug-main-effect':('p = .259 to .489.',NC),
'k-no-condition-by-drug':('F < 1, p >= .704.',NC),
'dprime-same-results':('8 of 9 tests match under a, b and c with both O4 corrections. Ospan with placebo K-delta is significant (p = .018 to .043), unlike the paper.','The result now also says that the three correlations change sign with the order of participants.tsv, which is partial too. Outcome unchanged.'),
'omnibus-condition-drug-ospan':('p = .004 to .005.','The result now says that the direction of the moderation, unlike the term, depends on the drug order. Outcome unchanged.'),
'omnibus-ancova-condition-by-drug':('Raw Ospan (assumption O2a), Condition x Drug p = .004 to .006, others >= .80. With z-scored Ospan, p = .60 to .85 and condition is significant.','No change; the result already gave both scales.'),
'filtering-condition-drug-ospan':('Three-way p = .001; Condition x Drug (z-scored) p = .36 to .72.','No change.'),
'load-no-interactions':('All p >= .55.','No change.'),
'fig2a-no-drug-difference-by-group':('Smallest p = .054 to .061, so none is below .05. This is close, and far from the printed "p > .319". (Problem 7) It is .069 even with the task score, so the printed p does not hold for the six tests. The per-group reading (b) comes closer (.336 and .508 with the task score).','The result now says so, with the values of both readings. Outcome unchanged.'),
'fig4-ospan-k3-cabergoline':('r = .434, .451, .421, all p < .05 and within tolerance. (Problem 1) The claim is among those conditional on the drug order.','The notes now say that the direction is conditional on the drug order and unresolved; the result already gave r with the other order. Outcome unchanged.'),
'table2-ospan-other-cells':('All positive and non-significant under a and b. Under c, r(3P) = -.009, which alone would be partial. (Problem 4) "Reading (a) when they differ" is the author\'s own rule and is not in the claims file. It decides only this claim and should be stated as an assumption.','The rule is now stated as an assumption where it is introduced, in the result, in the summary and in the deviation. Outcome unchanged.'),
'table2-correlations-homogeneous':('p = .173 to .300.',NC),
'kdelta-drug-effect':('Raw Ospan, means within tolerance, p = .001. This rests on O2a. With z-scored Ospan p = .36 to .72 and paired t p = .47 to .77, so the two printed means do not differ.','The result now says that the outcome rests on raw Ospan, does not show a larger average decrement under cabergoline, and reverses with the other drug order. Outcome unchanged.'),
'kdelta-drug-by-ospan':('F = 14.0 to 15.2, p = .001. Same test as the filtering three-way term. The slope reverses under the order of participants.tsv.','The result now gives the slope under both orders. Outcome unchanged.'),
'fig2b-crossover-means':('Reading (a) gives -.222, .000, -.100, -.220, all within tolerance. (Problem 1) The claim is among those conditional on the drug order.','The notes now say that the direction is conditional on the drug order and unresolved; the result already said that the crossover reverses. Outcome unchanged.'),
'fig2b-group-tests-not-significant':('High-Ospan paired t p = .035, .025, .007. The group difference is also significant under b and c.'+T,'The result and the summary now say that the claim would be reproduced under that score. The new per-person cell shows that the change comes mostly from sub-009 (19 unanswered trials under placebo), and without this person the high group differs under that score too (p = .008). Outcome unchanged.'),
'fig3a-ospan-kdelta-placebo':('r = .490 to .501, p = .011 to .013.'+T,'The result and the summary now say so. The values per person and a leave-one-out check are added, and show that the paper\'s p of .080 depends on sub-009. Outcome unchanged.'),
'fig3b-ospan-kdelta-cabergoline':('r = -.481 to -.516, p <= .015. (Problem 1) The claim is among those conditional on the drug order.','The notes now say that the direction is conditional on the drug order and unresolved; the result already gave the reversed r. Outcome unchanged.'),
'fig3ab-correlations-differ':('Z = -3.08 to -3.16, and the intervals exclude 0. (Problem 1) The claim is among those conditional on the drug order.','The notes now say that the direction is conditional on the drug order and unresolved; the result already gave the reversed sign. Outcome unchanged.'),
'fig3c-ospan-kdeltadd':('r = -.616 to -.630, p = .001, outside -.543 +- .0543.'+T,'The result and the summary now say so, and the notes say that the direction is unresolved. Outcome unchanged.'),
'fig4-partial-correlations':('The ranking holds, but no reading has all four values within tolerance (a, -.547 against -.492 +- .049). The criterion gives no partial credit for ranking alone.'+T+' (Problem 8) The criterion has no grade for "pattern holds, sizes differ".','The result and the summary now say that it would be reproduced under that score. The criterion is applied as written, and the notes already say that the pattern is present. The verifier found no misreading of the paper in the claims file, so no question is added. Outcome unchanged.'),
'fa-in-subsample':('22 people, not 20, under every reading. (Problem 3) With the task score and sub-008\'s open error placed on a distractor, the 12 probes not on a distractor give N = 20, .171 / .154, r = -.535 / .363 and the Table 4 values. This strongly suggests the paper\'s "FA-in" errors are really errors away from distractors. The mechanism is inferred, not shown. The claims are correctly judged on the 13 described probes, and the paper\'s reading about encoding distractor locations is not supported by them. (Problem 5) Both placements of sub-008\'s error were run, and no outcome changes.','The finding cell now shows both placements of the open error beside the paper\'s values. The text, the finding and the README say that the use of the other probes is inferred, and the summary says that the paper\'s reading is not supported on the described probes. A raw excerpt around a missing trigger is printed, as asked. Outcome unchanged.'),
'fa-in-no-drug-effect':('p = .32 to .80. The rates (about .10 to .13) do not match .171 / .154 under any O3 reading. '+N22,'No change; the result already gave 22 people and the rates.'),
'fig5a-fa-in-cabergoline-kdeltadd':('r = -.293 to -.347, p = .113 to .186. '+N22,'No change to the result, which already gave 22 people. The summary now says what this means for the paper\'s reading. Outcome unchanged.'),
'fig5b-fa-in-placebo-kdeltadd':('p = .175 to .674. '+N22,'The result now gives the number of people. Outcome unchanged.'),
'fig5ab-correlations-differ':('p = .072 to .213, and every interval includes 0. '+N22,'No change; the result already gave N = 22.'),
'table3-ospan-fa-in':('All p >= .225. '+N22,'The result now gives the number of people. Outcome unchanged.'),
'table3-ospan-kdeltadd-subsample':('r = -.586 to -.602, p <= .004; r and R squared are outside tolerance. '+N22,'The result already gave 22 people. The notes now say that the direction is unresolved. Outcome unchanged.'),
'table4-fa-in-cabergoline-unique':('Reading (a) gives a change in R squared of .211 (.201 with 8:in) and .175, p <= .016. Weak, as N = 22, readings b and c give only partial, and the zero-order correlation (fig5a) is absent. '+N22,'The result and notes now say that the support is weak and why, and give 22 people against the paper\'s 20. Outcome unchanged.'),
'table4-fa-in-placebo-not-unique':('All p >= .218. '+N22,'The result now gives the number of people. Outcome unchanged.'),
}
assert list(R)==[o['claim'] for o in d['outcomes']]
d['verifications']=[dict(date='2026-12-31',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The executed notebook with the conclusion cells and the summary removed, the helper module vswm.py and the claims file. The verifier checked the helpers against direct computation, statsmodels and synthetic input, and fetched from the archive only the file list, the README, participants.tsv and WM.m. Of the claims file it also noted that the task code's score has a denominator of 25 too, so the readings of O1 were incomplete, and found no misreading of the paper. Its report is transcripts/broadway-2018/verifier-1-report.md.",
 results=[dict(claim=c,agrees=True,outcome=O[c]['outcome'],reason=a,response=b) for c,(a,b) in R.items()])]
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
from collections import Counter; print(Counter(o['outcome'] for o in d['outcomes']))
E
python $TMPDIR/rec.py
grep -n '—\|\brather\b' attempts/broadway-2018-01.yaml entries/broadway-2018/README.md entries/broadway-2018/*.ipynb
python tools/entry.py all entries/broadway-2018 2>&1 | tail -n 4
python tools/readme_row.py --help 2>&1 | head -5; git diff --stat; git diff attempts | head -60; date -u
```

```
11
Counter({'reproduced': 24, 'not_reproduced': 6, 'partially_reproduced': 3})
Installed kernelspec registry-broadway-2018 in executed/broadway-2018/.venv/share/jupyter/kernels/registry-broadway-2018
0 error(s)
pass  reproduce_broadway_2018.ipynb  (97 s)
usage: readme_row.py [-h] paper

The README's table row for a paper, from its latest attempt.

positional arguments:
 attempts/broadway-2018-01.yaml                     | 423 ++++++++++++++++++---
 entries/broadway-2018/README.md                    |  13 +-
 .../broadway-2018/reproduce_broadway_2018.ipynb    | 145 +++++--
 3 files changed, 488 insertions(+), 93 deletions(-)
diff --git a/attempts/broadway-2018-01.yaml b/attempts/broadway-2018-01.yaml
index 55d753e6..9739d332 100644
--- a/attempts/broadway-2018-01.yaml
+++ b/attempts/broadway-2018-01.yaml
@@ -72,16 +72,19 @@ outcomes:
   - 3.32
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/fix.py <<'E'
import json,yaml
p='entries/broadway-2018/reproduce_broadway_2018.ipynb'; nb=json.load(open(p)); by={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    s=''.join(by[i]['source']); assert s.count(a)==1,(i,a); by[i]['source']=s.replace(a,b).splitlines(True)
rep('cell-125',"For the first two, the paper's absence of an effect rests on the 19 unanswered trials of one person, sub-009, under placebo.","For the first two, the paper's absence of an effect does not survive leaving out one person, sub-009, who left 19 trials unanswered under placebo.")
rep('cell-077',"That rests on one session: sub-009 left 19 trials unanswered under placebo, and without this person","That depends on one person: sub-009 left 19 trials unanswered under placebo, and without this person")
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
P='attempts/broadway-2018-01.yaml'; d=yaml.safe_load(open(P))
def r(o,k,a,b): assert o[k].count(a)==1,a; o[k]=o[k].replace(a,b)
r(d['findings'][5],'statement',"rest on one of them, sub-009 under placebo (19 unanswered): without this person they","(the correlation under placebo and the high-span test) depend on one person, sub-009, with 19 unanswered trials under placebo: without this person they")
o={x['claim']:x for x in d['outcomes']}
r(o['fig2b-group-tests-not-significant'],'notes','but that rests on sub-009','but that depends on sub-009')
open(P,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=100))
E
python $TMPDIR/fix.py
python tools/entry.py check entries/broadway-2018 > $TMPDIR/c.log 2>&1 & python tools/entry.py run entries/broadway-2018 > $TMPDIR/r.log 2>&1 & python tools/claims_check.py --help > /dev/null 2>&1 & wait
tail -n 2 $TMPDIR/c.log; tail -n 1 $TMPDIR/r.log
python - <<'E'
import json,yaml
nb=json.load(open('executed/broadway-2018/reproduce_broadway_2018.ipynb'))
out={c['id']:''.join(t for o in c.get('outputs',[]) for t in o.get('text',[])) for c in nb['cells']}
d=yaml.safe_load(open('attempts/broadway-2018-01.yaml')); rec={o['claim']:o['outcome'] for o in d['outcomes']}
short={'reproduced':'reproduced','partial':'partially_reproduced','not':'not_reproduced'}
seen=set()
for l in out['cell-126'].splitlines()[1:]:
    w=l.split(); c=w[0]
    if 'shown only' in l or c in seen: continue
    seen.add(c); print('' if any(short.get(x)==rec[c] for x in w[1:5]) else 'MISMATCH '+l,end='')
print(len(seen),'claims compared with the record')
src=json.load(open('entries/broadway-2018/reproduce_broadway_2018.ipynb'))
print('outputs in committed notebook:',sum(len(c.get('outputs',[])) for c in src['cells']))
E
git status --short | grep -v '^??'
```

```
0 error(s)
pass  reproduce_broadway_2018.ipynb  (96 s)
33 claims compared with the record
outputs in committed notebook: 0
 M attempts/broadway-2018-01.yaml
 M entries/broadway-2018/README.md
 M entries/broadway-2018/reproduce_broadway_2018.ipynb
```

**Agent**

Round 1 is answered, and **no outcome changed**. The verifier agreed with all 33: 24 reproduced, 3 partially reproduced, 6 not reproduced and 0 blocked. The final version of the entry passes its check (0 errors) and ran cleanly in 96 s. The round is recorded under `verifications`, claim by claim. Nothing is committed.

**Corrected**
- **Drug order (problem 1):** the notebook, README, record and finding 1 now quote the dataset README's sentence that supports `participants.tsv`. They say the true direction of the drug effect is unresolved. Table 1's "higher under cabergoline" is now described as built into the choice of order.
- **Unanswered trials (problem 2):** the text now says four claims would be reproduced with the task code's score: `fig3a-ospan-kdelta-placebo`, `fig2b-group-tests-not-significant`, `fig4-partial-correlations` and `fig3c-ospan-kdeltadd`.
- **FA-in probes (problem 3):** that the paper used the probes away from distractors is now called inferred, not shown. The summary says the paper's reading about encoding distractor locations is not supported on the probes it describes.
- **Smaller points (problems 4, 6 and 7):**
  - The rule that reading (a) decides when readings differ is stated as an assumption.
  - The FA-in results give 22 people, where the paper has 20.
  - The Figure 2A result says the printed p > .319 does not hold for the six tests.

**Added output**
- **Drug-order files:** the raw `DRUG SESSION` column has no legend, and its number is the placebo session of `Placebo_Sessions.mat` for all 27 people. `Quex_DRUG.mat`, `DR_Genes.mat`, `CC_Quex.mat` and `Blinks.xlsx` hold no drug code. People's own guesses of having had the drug don't settle the order (p = .136).
- **Per-person values:** K by cell, the unanswered trials, and a raw excerpt around missing triggers.
- **New result:** with the task code's score, the paper's two non-significant results (Figure 3A and the high-span test) both become significant if sub-009 is left out (p = .013 and .008). That person left 19 trials unanswered under placebo. My own Figure 3A result also depends on one person: without sub-016, p = .110.

**Not done**
- **Sub-008's open error (problem 5):** no new analysis, since both placements were already run and no outcome depends on it.
- **Question for a reader (problem 8):** none added, because the verifier found no misreading of the paper. Its notes on the claims file are in the record.
- **True drug order:** only the paper's authors can settle it, and the record asks them.

## End of run

30 turns, 11 minutes, $2.54 at API prices, result: success.
