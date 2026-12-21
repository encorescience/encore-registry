# morea-2025 · recorder · run 50772516859

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/morea-2025/; python tools/readme_row.py morea-2025; ls summaries | head
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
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
| [OSF:4rn7p](https://osf.io/4rn7p/) | [Morea et al. 2025](https://doi.org/10.1167/jov.25.12.16) | 20 | 3 | 1 | 0 | [`morea-2025`](entries/morea-2025) |
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd docs/pilot-notes; for f in adams-2017-01 aimon-2019-01 alasfour-2024-01 allen-2026-01 alonso-2020-01; do echo "=== $f"; cat $f.md; done; cd ../..; grep -n "| Dataset\|^| ---\|Paper |" README.md | head; cat summaries/adams-2017-01.md summaries/alonso-2020-01.md
```

```
<persisted-output>
Output too large (37.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/14a9b413-2bbf-406e-a334-175b1d503d91/tool-results/bkmhv8hjo.txt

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

**Agent calls Bash**

```bash
cat attempts/morea-2025-01.yaml claims/morea-2025.yaml; grep -n -B2 -A12 '4rn7p' targets/dandisets.json
```

```
<persisted-output>
Output too large (87.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/14a9b413-2bbf-406e-a334-175b1d503d91/tool-results/bn4i0fsvs.txt

Preview (first 2KB):
schema_version: 3
id: morea-2025-01
datasets:
- archive: osf
  id: 4rn7p
  version: '2025-07-16T08:14:56.242640'
  doi: 10.17605/osf.io/4rn7p
  relation: primary
paper: doi:10.1167/jov.25.12.16
date: 2026-12-21
entry: morea-2025
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 36 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/14a9b413-2bbf-406e-a334-175b1d503d91/tool-results/bkmhv8hjo.txt"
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
[... 492 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/14a9b413-2bbf-406e-a334-175b1d503d91/tool-results/bn4i0fsvs.txt"
}
```

```
1	schema_version: 3
2	id: morea-2025-01
3	datasets:
4	- archive: osf
5	  id: 4rn7p
6	  version: '2025-07-16T08:14:56.242640'
7	  doi: 10.17605/osf.io/4rn7p
8	  relation: primary
9	paper: doi:10.1167/jov.25.12.16
10	date: 2026-12-21
11	entry: morea-2025
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 863 more lines not kept]
```

**Agent calls Bash**

```bash
F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/14a9b413-2bbf-406e-a334-175b1d503d91/tool-results/bn4i0fsvs.txt; grep -n "^- id:\|^  source:" $F; sed -n 1500,1550p $F; grep -n "author\|data:\|note" claims/morea-2025.yaml | grep -v "^ *#" | head -30
```

```
847:- id: exp1-crowding-160ms
850:  source: Results, Experiment 1, Behavioral results, paragraph 1; Figure 2a
897:- id: exp1-interaction
899:  source: Results, Experiment 1, Behavioral results, paragraph 1
921:- id: exp1-uncrowding-160ms
924:  source: Results, Experiment 1, Behavioral results, paragraph 1; Figure 2a
961:- id: exp1-crowding-20ms
964:  source: Results, Experiment 1, Behavioral results, paragraph 3; Figure 2a
1003:- id: exp1-no-difference-20ms
1005:  source: Results, Experiment 1, Behavioral results, paragraph 3; Figure 2a
1031:- id: exp1-duration-effect
1034:  source: Results, Experiment 1, Behavioral results, paragraph 3; Figure 2a and its legend
1071:- id: exp1-model
1075:  source: Results, Experiment 1, Model simulations, paragraph 1; Figure 2b and its legend
1085:- id: exp1-model-segmentation
1090:  source: Results, Experiment 1, Model simulations, paragraphs 1 and 3; Figures 3 and 4
1104:- id: exp2-crowding-20ms
1107:  source: Results, Experiment 2, Behavioral results, paragraph 1; Figure 5a
1137:- id: exp2-interaction
1140:  source: Results, Experiment 2, Behavioral results, paragraph 1
[... 79 more lines not kept]
```

**Agent**

I've read the attempt record and claims; now the reports and the target entry.

**Agent calls Bash**

```bash
grep -n -B3 -A12 '4rn7p' targets/dandisets.json | head -40; cd transcripts/morea-2025; wc -w *-report.md; cat author-report.md
```

```
1143 author-report.md
  614 author-revise-1-report.md
  434 author-revise-2-report.md
  500 claims-check-report.md
  743 claims-report.md
 1696 verifier-1-report.md
  938 verifier-2-report.md
 6068 total
I've finished steps 1 to 5 and the handover (step 6). `tools/entry.py all` passes on the entry and the notebook runs in 12 s. The run took about 21 minutes (08:14 to 08:35 UTC). No claim is blocked and nothing uses random draws, so no seeds were needed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| exp1-crowding-160ms | reproduced |
| exp1-interaction | reproduced |
| exp1-uncrowding-160ms | reproduced |
| exp1-crowding-20ms | partially reproduced (the paper's Rectangles and Cubes d values match the data with the two labels exchanged) |
| exp1-no-difference-20ms | reproduced |
| exp1-duration-effect | reproduced |
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -B3 -A15 '4rn7p\|morea' targets/dandisets.json | head -50; grep -c catalystneuro targets/dandisets.json; ls targets
```

```
409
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
```

**Agent calls Bash**

```bash
grep -n -i -B3 -A15 '4rn7p' targets/osf.json | head -40
```

```
9837-   "catalystneuro": []
9838-  },
9839-  {
9840:   "id": "4rn7p",
9841-   "name": "Preview crowding",
9842:   "url": "https://osf.io/4rn7p/",
9843:   "doi": "10.17605/osf.io/4rn7p",
9844-   "api_type": "nodes",
9845-   "kind": "project",
9846-   "category": "project",
9847-   "published_version": "2025-07-16T08:14:56.242640",
9848-   "published": "2024-07-31",
9849-   "withdrawn": false,
9850-   "license": {},
9851-   "contributors": [
9852-    "Gregory Francis",
9853-    "Mauro Manassi",
9854-    "Martina Morea"
9855-   ],
9856-   "description": "The zip file opens to a directory containing all the simulation code and results. To run the simulations you will need to install the NEST simulation code and imageio (a Python package).",
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 9858,9900p targets/osf.json | grep -n catalystneuro; cd transcripts/morea-2025; cat author-revise-1-report.md author-revise-2-report.md; cat claims-check-report.md claims-report.md | head -150
```

```
I've worked through the round-1 report. One outcome changed. The entry re-ran cleanly with `python tools/entry.py all entries/morea-2025` (16 s, 0 errors), and the check passes on the entry, the attempt record and the new questions file. Nothing is committed.

**Outcome changed**
- **exp4-scrambled-lines-no-uncrowd**: from reproduced (assumed) to **not_reproduced**, as the verifier gave it. The criterion says "no effect" holds only when the adjusted p is 0.05 or more. Scrambled Cubes gives 0.0471, so the paper's own test finds an effect. The data match the paper's printed t = 2.60 and d = 0.75 exactly. The issue is that the paper calls 0.047 not significant.
- I read the criterion's "0.045 to 0.05" clause as a rule for reporting the value, not for deciding the outcome. I removed `assumed`, revised the conclusion, notes, deviation, summary and README, and asked a reader about the conflict between the two clauses.

**Added or corrected, by verifier point**
- **Log thresholds (point 9):** a new notebook section reruns the main tests on log thresholds:
  - the four ANOVAs;
  - the Experiment 1 and 2 contrasts;
  - the tests against the vernier alone;
  - the Experiment 3 tests;
  - Table 1.

  Every conclusion about significance stays the same. Only the arcsec values match the paper's printed numbers, so the paper used arcsec.
- **exp3-isi-effect (point 3):** the helper now works out the mixed model's degrees of freedom from the data instead of fixing them in the code. The notebook shows the claims file's two readings are the same test on these data: their F values differ by 0.00002. No model I tried gives the paper's 64 error degrees of freedom. The outcome stays partially reproduced.
- **exp2-interaction (point 1):** I added a reader question about the paper's printed F and partial eta squared, which cannot both be true. The outcome stays partially reproduced.
- **exp2-lines-preview-no-effect (point 5):** the notebook now prints 1.62/√10 = 0.512, so the paper's d was 
[... 75 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/osf.json'))
d=d if isinstance(d,list) else d.get('datasets',d)
for e in d:
  if e.get('id')=='4rn7p': print(e.get('catalystneuro'), list(e.keys()))"; head -5 README.md; grep -n "^| Dataset\|^| Data" README.md | head -3; sed -n 1,40p transcripts/morea-2025/verifier-2-report.md
```

```
Traceback (most recent call last):
  File "<string>", line 5, in <module>
    if e.get('id')=='4rn7p': print(e.get('catalystneuro'), list(e.keys()))
       ^^^^^
AttributeError: 'str' object has no attribute 'get'
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
## Verifier report, round 2: Morea et al. 2025 (OSF 4rn7p)

The claims file has 24 claims and the attempt record has 24 outcomes: 20 reproduced, 3 partially reproduced and 1 not reproduced. One outcome is marked `assumed: true`. The cell numbers have changed since round 1. The cells cited below are those of the re-executed notebook.

### 1. Outcomes

I agree with all 24 stated outcomes. Each one follows from its claim's criterion and the printed outputs:

- **exp1:**
  - exp1-crowding-160ms: cell 13.
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  awk 'NR>=9839 && NR<=10100 && /catalystneuro/ {print NR": "$0; exit}' targets/osf.json; grep -c 4rn7p targets/dandisets.json; sed -n 40,80p transcripts/morea-2025/verifier-2-report.md; sed -n 1,60p transcripts/morea-2025/verifier-1-report.md
```

```
9945:    "catalystneuro": []
0
**Assumptions not marked `assumed`.** Three label mappings are stated as deviations and are reasonable:
- `Square` is taken as the paper's Central-Rectangle, and Table 1's values confirm it (cell 87).
- `Vernier` is taken as the 20 ms unflanked vernier.
- ISI `0` is taken as the no-preview baseline. Version 1 of EXP3.csv lacks this level, which supports the reading (cell 3).

### 2. Sentences the printed numbers do not support

- **Cell 21, and the exp1-uncrowding-160ms notes:** "The degrees of freedom and t values match the paper's to the printed precision" / "The df and t match the paper's." The paper prints Lines vs Rectangles as t(51.8) = **4.04**, but cell 20 gives 4.02. Lines vs Cubes d is 1.29 against the printed 1.28. Both are within tolerance, so the outcome stands, but "to the printed precision" is not true.
- **Cell 30, and the exp1-duration-effect notes:** "All as printed." Lines d is 0.106 (cell 29), which rounds to 0.11, against the printed 0.10. This is trivial.
- **Cell 82:** "Central-Rectangle t(11) = 3.11, d = 0.90, as printed." The paper prints d = 0.89; cell 81 gives 0.898. The attempt record states this one correctly, without "as printed".
- **Cell 6:** the quoted code comment ("A bit after vernier onset to maximize integration") does not appear in any printed output. Cell 5 prints only the `templateTime` lines.
- **Cell 0:** the version dates of EXP3.csv (2024-10-23 and 2025-01-24) are not printed by any cell. Cell 3 shows only the row and ISI comparison.

Everything else is supported by the cells it cites, including the following:
- the Summary (cell 95);
- the log-threshold section (cells 93–94);
- the README;
- the attempt record's notes and findings, for example the 14 values above 1,600 with 8 at exactly 2,000 (cell 7), the 13 reversed signs out of 21 (cell 87), and the 21 + 3 evidence windows (cell 5).
[... 77 more lines not kept]
```

**Agent**

The dataset's entry is in `targets/osf.json`, not `targets/dandisets.json`, and its `catalystneuro` field is empty. Now checking the README column order, then writing.

**Agent calls Bash**

```bash
cd  grep -n "^| *Data" README.md | head -2; cat docs/pilot-notes/knierim-2000-02.md | head -3
```

```
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
```

**Agent calls Bash**

```bash
cd  grep -n "Reproduced\|Partial" README.md | head -3
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
cd  sed -n 1,40p tools/readme_row.py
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
[... 18 more lines not kept]
```

**Agent**

I have everything I need. Writing the notes file.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/morea-2025-01.md",
 "content": "# morea-2025, Morea et al. 2025\n\nTwenty claims reproduced on the dataset, three partially and one not\nreproduced; none is blocked. One outcome, `exp2-preview-comparable-to-160ms`,\nrests on an assumption, as the paper gives no measure of \"comparable\" and the\nclaims file supplies two (a ratio within a factor of 1.5 and a Welch test),\nwhich agree: mean relative reductions of 0.586 and 0.606, ratio 1.04, Welch p\n= 0.85. The first verification round agreed with 23 of the 24 outcomes and\ngave `exp4-scrambled-lines-no-uncrowd` as not reproduced where the record had\nreproduced on an assumption; the author took it. The second round agreed with\nall 24, and nothing was proposed after it, so there was no third round. It\npins the project's version of 2025-07-16T08:14:56.242640, with the newest\nversion of each file; version 1 of `EXP3.csv` lacks the no-preview baseline\nand the 20 ms ISI. The paper, Morea, Francis, Herzog and Manassi, \"Dynamics of\nvision: Grouping takes longer than crowding\" (Journal of Vision 25(12):16),\nmeasures vernier offset thresholds in four experiments and reports that Lines,\nRectangles and Cubes flankers crowd alike at 20 ms while at 160 ms Cubes and\nRectangles crowd less than Lines, that a 20 ms Cubes preview reduces crowding\nwhere a Lines preview or a postview does not, that the preview helps at ISIs up\nto 1,000 ms, that intermediate Cubes, Rectangles, Triangles and\nCentral-Rectangle frames reduce crowding while Scrambled Cubes and Lines do\nnot, and that LAMINART model simulations follow the thresholds through\nsegmentation. The claims were written from the version of record; the paper\nhas no supplement and links no analysis code. The dataset holds one fitted\nthreshold per observer and condition, for the 14, 10, 10 and 12 observers the\npaper analyses, and `OSFfiles.zip` with the LAMINART code and one deterministic\nsimulated trial per condition, so every claim could be tested, though not the\nthreshold fits. The post hoc reading the claims file makes its main one, ANOVA\ncontrasts with pooled error and Satterthwaite df, gives the paper's fractional\ndf (51.8, 37.2, 35.9) and t values, and the deposited model evidence equals\nwhat the code computes. `exp4-scrambled-lines-no-uncrowd` is not reproduced:\nScrambled Cubes gives t(11) = 2.60, d = 0.75, as printed, with an FDR-adjusted\np of 0.0471, which the paper prints as 0.05 and calls no uncrowding; under the\ncriterion's other clause, which counts 0.045 to 0.05 as agreeing with the\nprinted value, it would be reproduced, and that conflict is asked of a reader\nin `questions/morea-2025.yaml`. The three partial outcomes rest on the paper's\nprinted values: in Experiment 1 the 20 ms Rectangles and Cubes values match the\ndata with the labels exchanged, Experiment 2's interaction is F(2, 18) = 15.12\nagainst 25.26 with partial eta squared 0.627 as printed, and Experiment 3's ISI\neffect is F(7, 63) = 5.69, partial eta squared 0.387, against F(7, 64) = 4.03\nand 0.31. Experiment 3's post hoc tests reproduce only as paired t-tests with 9\ndf. Round 1 found that the printed Experiment 2 F mixes two effects, that the\ntwo readings of Experiment 3 are one test on these data, that the log-threshold\nvariant was not run and that the GIF scaling and the evidence windows could not\nbe checked; in reply a reader question was added for the F, a log-threshold\nsection was added, in which every conclusion about significance is the same,\nand a cell now prints each condition's evidence window and the GIF-scaling\nlines of `PreviewSims.py`, which show one scale for all layers. Round 2 found\nsentences the outputs did not support, among them values called as printed\nthat differ in the last digit and a code comment and version dates no cell\nprinted, which were corrected. The author's run took about 21 minutes (08:14\nto 08:35 UTC), and the notebook ran in 12 s at first and 16 s at the end. The\nfirst entry check failed on its image rule, as the dataset's own GIF and BMP\nfiles were opened with `Image.open`; they are now decoded with PIL's reader\nclasses.\n\nThe project has no README, wiki or codebook for the behavioural files: the\ncolumns, the unit (arcsec), the condition labels (`Cubs`, `Rect`, `Vernier`\nwith no duration, ISI `0` for the no-preview baseline, `Square` for the\nCentral-Rectangle) and the observers tested at 6 instead of 9 degrees\neccentricity are not described, and the only spreadsheet in the zip,\n`~$MartinaExpResults.xlsx` (165 bytes), is an Office lock file (minor). Only\nfitted thresholds are deposited, not the PEST trials they come from, so the\nfits cannot be checked or repeated (minor). Experiment 1 holds 14 thresholds\nabove the 1,600 arcsec cap the General methods give, 8 of them at exactly 2,000\narcsec, and six of the ten unflanked thresholds in Experiment 2 are exactly 10\narcsec, an undocumented floor (both minor). In the paper, the Experiment 2 Lines\npreview contrast is printed as t(35.9) = 1.62, d = 0.51, where the data give t =\n0.16, d = 0.05, and the printed d follows the printed t; Table 1 mixes sign\nconventions, 13 of its 21 t values having the sign of column minus row; and the\nsignificance threshold is applied unevenly, 0.047 for Scrambled Cubes counting\nas no uncrowding and 0.054 for the 600 ms ISI as uncrowding. A between-subjects\none-way ANOVA gives F(7, 72) = 3.93, p = 0.0011, near the printed Experiment 3\nvalues, but no model tried gives 64 error df. The deposited PreviewSims.py sums\nsix 20 ms steps, 20 to 120 ms after vernier onset in 21 of its 24 conditions and\n60 to 160 ms in the three 160 ms conditions, not the 20 to 100 ms the General\nmethods give, and for the postview conditions the window (40 to 140 ms) ends\nbefore the postview flankers appear at 160 ms, so the model cannot show a\npostview effect. Experiment 4's Central-Rectangle sits below Lines in model\nevidence by 0.004, between two single deterministic simulated trials. Three\nquestions are put to the paper's authors: which model gave F(7, 64), whether\n0.047 was meant to count as not significant, and what measure supports\n\"comparable\".\n\nThe author's points on the protocol: the entry check rejects `Image.open` as\nreading an image file when the GIF and BMP files are the dataset's own\nsimulation output and stimuli, and they were decoded with PIL's reader classes;\nthe no-download rule does not say whether scratch exploration counts, and the\nzip was briefly written to `$TMPDIR` and deleted; it has no rule for a\ncriterion that contradicts itself, as `exp4-scrambled-lines-no-uncrowd`'s does;\nit does not say how to record a reading the files cannot support, such as the\nunflanked vernier of the model claims of Experiments 3 and 4, which was\nreported as not run; its clock check assumes time series, which this dataset\ndoes not have; and none of the four Experiment 2 mixed-model fits converged,\nwhich was counted and recorded as a deviation.\n"
}
```

```
File created successfully at: docs/pilot-notes/morea-2025-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat > summaries/morea-2025-01.md <<'EOF'
The paper's main findings held up in this data: all flankers crowd alike in brief displays, Cubes and Rectangles crowd less than Lines in longer ones, a Cubes preview reduces crowding even after long gaps, and the LAMINART model's evidence follows the thresholds. Intermediate Cubes, Rectangles, Triangles and Central-Rectangle frames also reduced crowding as reported. The claim that Scrambled Cubes frames do not did not reproduce: the paper's own test on the deposited thresholds gives an adjusted p of 0.047, which the paper prints as 0.05 and reads as no effect. Three statistics reproduced only in part, where the printed values appear to exchange two labels, report a main effect's F, or come from a model the paper does not describe.
EOF
wc -w summaries/morea-2025-01.md; grep -c "—\|rather" summaries/morea-2025-01.md docs/pilot-notes/morea-2025-01.md; git status --short
```

```
121 summaries/morea-2025-01.md
summaries/morea-2025-01.md:0
docs/pilot-notes/morea-2025-01.md:0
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
?? docs/pilot-notes/morea-2025-01.md
?? scripts
?? summaries/morea-2025-01.md
```

**Agent**

Trimming the summary to under 120 words.

**Agent calls Bash**

```bash
cd  cat > summaries/morea-2025-01.md <<'EOF'
The paper's main findings held up in this data: all flankers crowd alike in brief displays, Cubes and Rectangles crowd less than Lines in longer ones, a Cubes preview reduces crowding even after long gaps, and the LAMINART model's evidence follows the thresholds. Intermediate Cubes, Rectangles, Triangles and Central-Rectangle frames also reduced crowding as reported. The claim that Scrambled Cubes frames do not did not reproduce: the paper's own test on the deposited thresholds gives an adjusted p of 0.047, which the paper prints as 0.05 and reads as no effect. Three statistics reproduced only in part, where the printed values appear to swap two labels, give a main effect's F, or come from an undescribed model.
EOF
wc -w summaries/morea-2025-01.md
```

```
117 summaries/morea-2025-01.md
```

**Agent**

# morea-2025, Morea et al. 2025

Twenty claims reproduced on the dataset, three partially and one not
reproduced; none is blocked. One outcome, `exp2-preview-comparable-to-160ms`,
rests on an assumption, as the paper gives no measure of "comparable" and the
claims file supplies two (a ratio within a factor of 1.5 and a Welch test),
which agree: mean relative reductions of 0.586 and 0.606, ratio 1.04, Welch p
= 0.85. The first verification round agreed with 23 of the 24 outcomes and
gave `exp4-scrambled-lines-no-uncrowd` as not reproduced where the record had
reproduced on an assumption; the author took it. The second round agreed with
all 24, and nothing was proposed after it, so there was no third round. It
pins the project's version of 2025-07-16T08:14:56.242640, with the newest
version of each file; version 1 of `EXP3.csv` lacks the no-preview baseline
and the 20 ms ISI. The paper, Morea, Francis, Herzog and Manassi, "Dynamics of
vision: Grouping takes longer than crowding" (Journal of Vision 25(12):16),
measures vernier offset thresholds in four experiments and reports that Lines,
Rectangles and Cubes flankers crowd alike at 20 ms while at 160 ms Cubes and
Rectangles crowd less than Lines, that a 20 ms Cubes preview reduces crowding
where a Lines preview or a postview does not, that the preview helps at ISIs up
to 1,000 ms, that intermediate Cubes, Rectangles, Triangles and
Central-Rectangle frames reduce crowding while Scrambled Cubes and Lines do
not, and that LAMINART model simulations follow the thresholds through
segmentation. The claims were written from the version of record; the paper
has no supplement and links no analysis code. The dataset holds one fitted
threshold per observer and condition, for the 14, 10, 10 and 12 observers the
paper analyses, and `OSFfiles.zip` with the LAMINART code and one deterministic
simulated trial per condition, so every claim could be tested, though not the
threshold fits. The post hoc reading the claims file makes its main one, ANOVA
contrasts with pooled error and Satterthwaite df, gives the paper's fractional
df (51.8, 37.2, 35.9) and t values, and the deposited model evidence equals
what the code computes. `exp4-scrambled-lines-no-uncrowd` is not reproduced:
Scrambled Cubes gives t(11) = 2.60, d = 0.75, as printed, with an FDR-adjusted
p of 0.0471, which the paper prints as 0.05 and calls no uncrowding; under the
criterion's other clause, which counts 0.045 to 0.05 as agreeing with the
printed value, it would be reproduced, and that conflict is asked of a reader
in `questions/morea-2025.yaml`. The three partial outcomes rest on the paper's
printed values: in Experiment 1 the 20 ms Rectangles and Cubes values match the
data with the labels exchanged, Experiment 2's interaction is F(2, 18) = 15.12
against 25.26 with partial eta squared 0.627 as printed, and Experiment 3's ISI
effect is F(7, 63) = 5.69, partial eta squared 0.387, against F(7, 64) = 4.03
and 0.31. Experiment 3's post hoc tests reproduce only as paired t-tests with 9
df. Round 1 found that the printed Experiment 2 F mixes two effects, that the
two readings of Experiment 3 are one test on these data, that the log-threshold
variant was not run and that the GIF scaling and the evidence windows could not
be checked; in reply a reader question was added for the F, a log-threshold
section was added, in which every conclusion about significance is the same,
and a cell now prints each condition's evidence window and the GIF-scaling
lines of `PreviewSims.py`, which show one scale for all layers. Round 2 found
sentences the outputs did not support, among them values called as printed
that differ in the last digit and a code comment and version dates no cell
printed, which were corrected. The author's run took about 21 minutes (08:14
to 08:35 UTC), and the notebook ran in 12 s at first and 16 s at the end. The
first entry check failed on its image rule, as the dataset's own GIF and BMP
files were opened with `Image.open`; they are now decoded with PIL's reader
classes.

The project has no README, wiki or codebook for the behavioural files: the
columns, the unit (arcsec), the condition labels (`Cubs`, `Rect`, `Vernier`
with no duration, ISI `0` for the no-preview baseline, `Square` for the
Central-Rectangle) and the observers tested at 6 instead of 9 degrees
eccentricity are not described, and the only spreadsheet in the zip,
`~$MartinaExpResults.xlsx` (165 bytes), is an Office lock file (minor). Only
fitted thresholds are deposited, not the PEST trials they come from, so the
fits cannot be checked or repeated (minor). Experiment 1 holds 14 thresholds
above the 1,600 arcsec cap the General methods give, 8 of them at exactly 2,000
arcsec, and six of the ten unflanked thresholds in Experiment 2 are exactly 10
arcsec, an undocumented floor (both minor). In the paper, the Experiment 2 Lines
preview contrast is printed as t(35.9) = 1.62, d = 0.51, where the data give t =
0.16, d = 0.05, and the printed d follows the printed t; Table 1 mixes sign
conventions, 13 of its 21 t values having the sign of column minus row; and the
significance threshold is applied unevenly, 0.047 for Scrambled Cubes counting
as no uncrowding and 0.054 for the 600 ms ISI as uncrowding. A between-subjects
one-way ANOVA gives F(7, 72) = 3.93, p = 0.0011, near the printed Experiment 3
values, but no model tried gives 64 error df. The deposited PreviewSims.py sums
six 20 ms steps, 20 to 120 ms after vernier onset in 21 of its 24 conditions and
60 to 160 ms in the three 160 ms conditions, not the 20 to 100 ms the General
methods give, and for the postview conditions the window (40 to 140 ms) ends
before the postview flankers appear at 160 ms, so the model cannot show a
postview effect. Experiment 4's Central-Rectangle sits below Lines in model
evidence by 0.004, between two single deterministic simulated trials. Three
questions are put to the paper's authors: which model gave F(7, 64), whether
0.047 was meant to count as not significant, and what measure supports
"comparable".

The author's points on the protocol: the entry check rejects `Image.open` as
reading an image file when the GIF and BMP files are the dataset's own
simulation output and stimuli, and they were decoded with PIL's reader classes;
the no-download rule does not say whether scratch exploration counts, and the
zip was briefly written to `$TMPDIR` and deleted; it has no rule for a
criterion that contradicts itself, as `exp4-scrambled-lines-no-uncrowd`'s does;
it does not say how to record a reading the files cannot support, such as the
unflanked vernier of the model claims of Experiments 3 and 4, which was
reported as not run; its clock check assumes time series, which this dataset
does not have; and none of the four Experiment 2 mixed-model fits converged,
which was counted and recorded as a deviation.

---

The paper's main findings held up in this data: all flankers crowd alike in brief displays, Cubes and Rectangles crowd less than Lines in longer ones, a Cubes preview reduces crowding even after long gaps, and the LAMINART model's evidence follows the thresholds. Intermediate Cubes, Rectangles, Triangles and Central-Rectangle frames also reduced crowding as reported. The claim that Scrambled Cubes frames do not did not reproduce: the paper's own test on the deposited thresholds gives an adjusted p of 0.047, which the paper prints as 0.05 and reads as no effect. Three statistics reproduced only in part, where the printed values appear to swap two labels, give a main effect's F, or come from an undescribed model.

## End of run

19 turns, 2 minutes, $1.06 at API prices, result: success.
