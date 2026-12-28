# novak-2019 · recorder · run 46491913674

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/novak-2019/; python tools/readme_row.py novak-2019; grep -n -B2 -A15 inipdmsa targets/dandisets.json
```

```
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/amjad-2025-01.md
docs/pilot-notes/amjad-2025-02.md
docs/pilot-notes/andreassen-2022-01.md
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
| [PHYSIONET:inipdmsa](https://physionet.org/content/inipdmsa/1.0/) | [Novak et al. 2019](https://doi.org/10.1371/journal.pone.0214364) | 19 | 0 | 2 | 3 | [`novak-2019`](entries/novak-2019) |
```

**Agent calls Bash**

```bash
cd  grep -n -i -A12 'inipdmsa\|novak' targets/dandisets.json | head -40; head -5 tools/readme_row.py; grep -n "def \|print" tools/readme_row.py | head -30; for f in docs/pilot-notes/{allen-2026-01,alonso-2020-01,amjad-2025-01,amjad-2025-02,andreassen-2022-01,knierim-2000-02}.md; do echo "== $f"; cat $f; done
```

```
<persisted-output>
Output too large (31.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d5dbd1c8-f01c-4752-9f91-37b3184a85b5/tool-results/bo3s3tulq.txt

Preview (first 2KB):
"""The README's table row for a paper, from its latest attempt.

    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)

Counts are of the paper's findings on the dandiset, including those that name its codes from
3:    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)
30:def lead(record: dict) -> str:
40:def claim_kinds(record: dict) -> dict[str, str]:
48:def row(name: str) -> str:
74:def main() -> int:
78:    print(row(args.paper))
== docs/pilot-notes/allen-2026-01.md
# allen-2026, Allen et al. 2026

Fifteen claims reproduced on the dataset, one partially, one not reproduced
and four blocked, all four for missing data; the ten transcriptomic claims,
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d5dbd1c8-f01c-4752-9f91-37b3184a85b5/tool-results/bo3s3tulq.txt"
}
```

```
1	"""The README's table row for a paper, from its latest attempt.
2	
3	    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)
4	
5	Counts are of the paper's findings on the dandiset, including those that name its codes from
6	3:    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)
7	30:def lead(record: dict) -> str:
8	40:def claim_kinds(record: dict) -> dict[str, str]:
9	48:def row(name: str) -> str:
10	74:def main() -> int:
11	78:    print(row(args.paper))
12	== docs/pilot-notes/allen-2026-01.md
13	# allen-2026, Allen et al. 2026
14	
15	Fifteen claims reproduced on the dataset, one partially, one not reproduced
16	and four blocked, all four for missing data; the ten transcriptomic claims,
17	whose reads and assembly are in NCBI SRA and TSA (`data: elsewhere`), are
18	counted apart, with seven reproduced, two partially and one not reproduced.
19	One outcome, `fig4a-pca`, rests on an assumption. The first verification round
20	agreed with 28 of the 31 outcomes and gave `fig2g-attack-willingness` as
[... 441 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 1,80p tools/readme_row.py; grep -c . targets/dandisets.json; grep -n -i 'physionet\|novak' targets/dandisets.json | head; ls targets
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
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/novak-2019-01.yaml; wc -c claims/novak-2019.yaml transcripts/novak-2019/*-report.md
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d5dbd1c8-f01c-4752-9f91-37b3184a85b5/tool-results/b4mmr9yh2.txt

Preview (first 2KB):
schema_version: 3
id: novak-2019-01
datasets:
- archive: physionet
  id: inipdmsa
  version: '1.0'
  doi: 10.13026/bn1x-my19
  relation: primary
paper: doi:10.1371/journal.pone.0214364
date: 2026-11-30
entry: novak-2019
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/d5dbd1c8-f01c-4752-9f91-37b3184a85b5/tool-results/b4mmr9yh2.txt"
}
```

```
1	schema_version: 3
2	id: novak-2019-01
3	datasets:
4	- archive: physionet
5	  id: inipdmsa
6	  version: '1.0'
7	  doi: 10.13026/bn1x-my19
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0214364
10	date: 2026-11-30
11	entry: novak-2019
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 767 more lines not kept]
```

**Agent**

Record read: 19 reproduced, 0 partial, 2 not reproduced, 3 blocked; round 1 disagreed on one outcome. Reading the reports and the claims file next.

**Agent calls Bash**

```bash
cd  grep -n -A12 inipdmsa targets/physionet.json | head -30; cd transcripts/novak-2019; for f in author-report.md author-revise-1-report.md author-revise-2-report.md claims-report.md claims-check-report.md; do echo "== $f"; cat $f; done
```

```
75:   "id": "inipdmsa",
76-   "name": "Safety and Preliminary Efficacy of Intranasal Insulin for Cognitive Impairment in Parkinson Disease and Multiple System Atrophy",
77:   "url": "https://physionet.org/content/inipdmsa/1.0/",
78-   "doi": "10.13026/bn1x-my19",
79-   "published_version": "1.0",
80-   "core_doi": "10.13026/2572-db54",
81-   "versions": [
82-    "1.0"
83-   ],
84-   "version_dois": [
85-    "10.13026/2572-db54",
86-    "10.13026/bn1x-my19"
87-   ],
88-   "resource_type": "Database",
89-   "access_policy": "Open",
--
102:    "url": "https://physionet.org/files/inipdmsa/1.0/SHA256SUMS.txt",
103-    "sha256": "c2e3816a8049458fe5bcfd5a0363c0770aaaa5c0d3e1db1d032f72d1f427a560"
104-   },
105-   "files": [
[... 187 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 70,100p targets/physionet.json; grep -n catalystneuro targets/physionet.json | head -3; cat transcripts/novak-2019/verifier-1-report.md transcripts/novak-2019/verifier-2-report.md; sed -n 1,40p claims/novak-2019.yaml
```

```
}
   ],
   "catalystneuro": []
  },
  {
   "id": "inipdmsa",
   "name": "Safety and Preliminary Efficacy of Intranasal Insulin for Cognitive Impairment in Parkinson Disease and Multiple System Atrophy",
   "url": "https://physionet.org/content/inipdmsa/1.0/",
   "doi": "10.13026/bn1x-my19",
   "published_version": "1.0",
   "core_doi": "10.13026/2572-db54",
   "versions": [
    "1.0"
   ],
   "version_dois": [
    "10.13026/2572-db54",
    "10.13026/bn1x-my19"
   ],
   "resource_type": "Database",
   "access_policy": "Open",
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "title\|plos one 14\|e0214364" claims/novak-2019.yaml | head; ls paper 2>/dev/null | grep -i novak; grep -rn -i "intranasal insulin for cognitive" --include=*.yaml --include=*.json . 2>/dev/null | grep -v physionet.json | head -5; grep -n "^  - id:\|^- id:" claims/novak-2019.yaml | head -30; grep -n -A3 "id: fas-total-ini" claims/novak-2019.yaml
```

```
./papers/datasets/novak-2019.yaml:4:title: 'Safety and preliminary efficacy of intranasal insulin for cognitive impairment in Parkinson disease
44:- id: participant-flow
66:- id: medications
100:- id: table1-demographics
167:- id: table1-groups-similar
201:- id: baseline-outcomes-similar
240:- id: fas-total-ini-better-than-placebo
278:- id: fas-percent-change
300:- id: fas-letters
376:- id: fas-within-group-unchanged
395:- id: fas-effect-size
412:- id: fas-within-normal-range
423:- id: hy-decreased-ini
449:- id: hy-placebo-unchanged
468:- id: hy-between-groups-no-difference
482:- id: updrs3-decreased-ini
511:- id: updrs3-placebo-unchanged
528:- id: updrs1-trend-ini
553:- id: bradykinesia-trend-ini
582:- id: updrs-between-groups-no-difference
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for l in 423 482 753 816; do sed -n "${l},$((l+5))p" claims/novak-2019.yaml; done
```

```
- id: hy-decreased-ini
  statement: In the INI group the modified Hoehn and Yahr score decreased after treatment
    (2.6 to 2.0, p = 0.04).
  source: Results, Modified Hoehn and Yahr Scale, paragraph 1; Table 2
  quote: In the INI group, the modified HY scale score decreased after treatment when compared
    to the baseline (p = 0.04) (lower-upper 95% 1.6–2.43).
- id: updrs3-decreased-ini
  statement: The UPDRS part III motor score was lower after treatment in the INI group (31.5
    to 25.6, p = 0.02).
  source: Results, UPDRS part III, Motor score, paragraph 1; Table 2
  quote: The UPDRS part III was lower after treatment in the INI group when compared to
    baseline (p = 0.02) (lower-upper 95% 9.74–41.5)
- id: msa-case-stable
  statement: The INI participant with probable MSA (50 years old, female) remained stable over
    the four weeks, with similar baseline and post-treatment scores (MoCA 30 and 27, HY 2.5 and
    2.5, FAS 44 and 46, BDI 11 and 12, UPDRS I 9 and 8, UPDRS II 18 and 20, UPDRS III 36 and
    34, bradykinesia 20 and 18).
  source: Results, Multiple system atrophy case 1
- id: safety-no-hypoglycemia
  statement: INI was well tolerated, with no hypoglycemic episodes, nasal irritation, allergic
[... 4 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/novak-2019-01.md",
 "content": "# novak-2019, Novak et al. 2019\n\nNineteen claims reproduced, none partially, two not reproduced and three\nblocked, all three for missing data. Four outcomes rest on an assumption:\n`baseline-outcomes-similar`, `fas-total-ini-better-than-placebo` and\n`fas-letters` on reading M1 of Table 2's between-group test, and\n`msa-case-stable` on the second pre-treatment block as baseline. The first\nverification round agreed with 23 of the 24 outcomes and gave\n`table1-demographics` as not reproduced where the record had partially\nreproduced, since the claims file had removed its rules for a partial match;\nthe author took it. The second round agreed with all 24 and would rate no\nfinding critical, and nothing was proposed after it, so there was no third\nround. The round-2 reports tally 18 reproduced and 4 blocked, where the\nrecord's outcomes give 19 and 3. It pins version 1.0 of the PhysioNet project,\nthe only version. The paper, Novak, Pimentel Maldonado and Novak (PLoS ONE\n2019), is a single-center, double-blinded, placebo-controlled pilot trial of 40\nIU intranasal insulin (INI) or saline once daily for four weeks in Parkinson\ndisease, one patient also with probable multiple system atrophy (MSA), and\nreports that the FAS verbal fluency total, the primary outcome, rose in the INI\ngroup and fell on placebo (p = 0.02), that Hoehn and Yahr (HY) and UPDRS III\nscores fell in the INI group only, that the MSA case stayed stable, and that INI\nwas well tolerated with no hypoglycemic episodes. The claims were written from\nthe version of record; the paper links no code, and the analyses were run in\nJMP 13. The dataset is two per-subject CSV tables and a data dictionary. The\nFAS, HY, UPDRS, MoCA, BDI and gait claims reproduce, often with the paper's p\nexactly. Reading M1, the group effect over both visits with age as covariate,\ngives the printed between-group p within 0.01 for 10 of 16 measures of Table 2,\nagainst none for M2 and one for M3; under it FAS total gives p = 0.021, but\nbaseline FAS already differs (p = 0.041), and the group by time test (M2) gives\np = 0.27, so the claim reproduces the printed statistic and does not by itself\nshow that the groups changed differently. For the same reason\n`baseline-outcomes-similar` is not reproduced, and `table1-demographics` is not\nreproduced because the placebo disease duration is 5.17 years against 4.6.\nMedications, vital signs and safety are blocked; the glucose part of\n`vitals-unchanged`, 2 of its 8 tests, was tested and holds (p = 0.055 and\n0.446). Round 1 found that M1 carries the baseline difference without the two\nnumbers set side by side, that the placebo UPDRS paired p values differ from\nthe paper's, that stride was not computed as the criterion defines it, that no\nKS reading gave the printed p, and that the vitals header hid the glucose\nresult; in reply the readings were set side by side, per-subject placebo scores\nand a Wilks' lambda test were added (it matches no printed p), stride became 4 m\nover the number of steps, and a third KS reading, the Kolmogorov limiting\ndistribution, gave the three printed p (0.591, 0.665, 0.721). Round 2 found five\nsentences the outputs did not support, among them three of eight HY improvers\nwhere there are four, which were corrected. The author asked a reader no\nquestions. The author's session ran from 18:02 to 18:22 UTC and the notebook in\n8 s; the first run hit a pandas join bug, fixed before the final run.\n\n`PD-Table1.csv` holds no post-treatment heart rate, systolic or diastolic blood\npressure or weight (major), so the paper's claim that vital signs did not change\ncannot be tested. The same file has two pre-treatment blocks of columns, with\nSBP, DBP and HR under the same names twice, and nothing says which visit each\nis; the second gives the paper's baseline vital signs and MSA case MoCA, and the\nfirst is likely the screening visit. The data dictionary describes 25 of the 52\ncolumns, not `HnH`, `PGI-I`, `Pre-Post`, `excluded`, `Pharmacy` or the \" 2\" and\n\" 3\" suffixes, and `PD-Table2.csv` has no dictionary entry (major). The paper\nand the project page describe a four meter walk, but every gait speed in the\nfiles is 5 m over the walk duration and every average stride about 144 inches\n(3.66 m) over the number of steps (major). The dataset holds no medications, no\nlevodopa equivalent dose and no adverse event records, and the subject excluded\nfor an adverse event has a row with only its group and label. The MSA subject\n(study 16) is coded as a man where the case report says female, though Table 1's\nsex counts agree with the codes. The placebo disease durations (3, 3, 5, 5, 7, 8\nyears) give a mean of 5.17 and SD 2.0 where Table 1 prints 4.6 and 1.7, and both\ntables agree on them. Study 8 has a height of 61.1 inches and a weight of 197 lb,\nwhich give a BMI of 37.1 where its BMI column says 27.5. Missing values are\nwritten four ways (\"mv\", \"MV\", an empty cell, and -99 in `PD-Table2.csv`). For the\nsame group means, the placebo paired p values the data give differ from Table 2's\nfor UPDRS I (0.844 against 1.0), UPDRS II (0.082 against 0.18), UPDRS III (0.824\nagainst 0.27) and bradykinesia (0.578 against 0.82), and no other test tried\ngives the printed values for UPDRS I, II or III. In the paper, Table 2's\npost-treatment gait speeds (1.1 m/s for INI and 1.3 for placebo) appear swapped,\nas the data give 1.29 and 1.11 m/s for those walk durations. One question is put\nto the paper's authors: which effect of the \"repeated measures MANOVA adjusted\nfor age\" gives Table 2's between-group p, and whether age is the age at\nenrolment.\n\nThe author's points on the protocol: it does not say what to do when only part\nof a claim's data exists, and `vitals-unchanged` was blocked with its glucose\nresults in the notes; `measured` cannot mark an expected value as not measured,\nand it was left out for `table1-demographics`; the clock check does not apply to\ntables of scores; no seed was used, as nothing draws random numbers; the basis\nfor an assumption does not list how closely a reading matches the printed p\nvalues, which was used and recorded; and the rule that a mismatch between the\nfiles and the paper is about the data fits badly when the data agree with the\npaper elsewhere, and the placebo paired p values were filed as about the data,\nrated minor.\n"
}
```

```
File created successfully at: docs/pilot-notes/novak-2019-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/novak-2019-01.md",
 "content": "Most of this pilot trial's main findings hold up in this data, though the safety findings could not be tested. Verbal fluency (FAS total, the primary outcome) gives the paper's between-group p of 0.02, and Hoehn and Yahr and UPDRS III scores fall in the intranasal insulin group only. The FAS result rests on an assumed reading of the paper's test, which the Methods do not specify, and the groups already differ in FAS at baseline; the group by time test gives p = 0.27. Safety and unchanged vital signs could not be tested, as the dataset holds no adverse event records and no post-treatment heart rate or blood pressure. Among the minor claims, one Table 1 value differs and the groups are not similar at baseline.\n"
}
```

```
File created successfully at: summaries/novak-2019-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/novak-2019-01.md; grep -c -e '—' -e rather docs/pilot-notes/novak-2019-01.md summaries/novak-2019-01.md; git status --short
```

```
127 summaries/novak-2019-01.md
docs/pilot-notes/novak-2019-01.md:0
summaries/novak-2019-01.md:0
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
?? docs/pilot-notes/novak-2019-01.md
?? scripts
?? summaries/novak-2019-01.md
```

**Agent calls Write**

```json
{
 "file_path": "summaries/novak-2019-01.md",
 "content": "Most of this pilot trial's main efficacy findings hold up in this data, but its safety findings could not be tested. Verbal fluency (FAS total, the primary outcome) gives the paper's between-group p of 0.02, and Hoehn and Yahr and UPDRS III scores fall in the intranasal insulin group only. The FAS result rests on an assumed reading of a test the Methods do not specify, and the groups already differ in FAS at baseline; the group by time test gives p = 0.27. The dataset holds no adverse event records and no post-treatment heart rate or blood pressure. Among the minor claims, one Table 1 value differs and the groups are not similar at baseline.\n"
}
```

```
The file summaries/novak-2019-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/novak-2019-01.md
```

```
116 summaries/novak-2019-01.md
```

**Agent**

# novak-2019, Novak et al. 2019

Nineteen claims reproduced, none partially, two not reproduced and three
blocked, all three for missing data. Four outcomes rest on an assumption:
`baseline-outcomes-similar`, `fas-total-ini-better-than-placebo` and
`fas-letters` on reading M1 of Table 2's between-group test, and
`msa-case-stable` on the second pre-treatment block as baseline. The first
verification round agreed with 23 of the 24 outcomes and gave
`table1-demographics` as not reproduced where the record had partially
reproduced, since the claims file had removed its rules for a partial match;
the author took it. The second round agreed with all 24 and would rate no
finding critical, and nothing was proposed after it, so there was no third
round. The round-2 reports tally 18 reproduced and 4 blocked, where the
record's outcomes give 19 and 3. It pins version 1.0 of the PhysioNet project,
the only version. The paper, Novak, Pimentel Maldonado and Novak (PLoS ONE
2019), is a single-center, double-blinded, placebo-controlled pilot trial of 40
IU intranasal insulin (INI) or saline once daily for four weeks in Parkinson
disease, one patient also with probable multiple system atrophy (MSA). It
reports that the FAS verbal fluency total, the primary outcome, rose in the INI
group and fell on placebo (p = 0.02), that Hoehn and Yahr (HY) and UPDRS III
scores fell in the INI group only, that the MSA case stayed stable, and that INI
was well tolerated with no hypoglycemic episodes. The claims were written from
the version of record; the paper links no code, and the analyses were run in
JMP 13. The dataset is two per-subject CSV tables and a data dictionary. The
FAS, HY, UPDRS, MoCA, BDI and gait claims reproduce, often with the paper's p
exactly. Reading M1, the group effect over both visits with age as covariate,
gives the printed between-group p within 0.01 for 10 of 16 measures of Table 2,
against none for M2 and one for M3. Under M1, FAS total gives p = 0.021, but
baseline FAS already differs (p = 0.041), and the group by time test (M2) gives
p = 0.27. So the claim reproduces the printed statistic and does not by itself
show that the groups changed differently. For the same reason
`baseline-outcomes-similar` is not reproduced, and `table1-demographics` is not
reproduced because the placebo disease duration is 5.17 years against 4.6.
Medications, vital signs and safety are blocked; the glucose part of
`vitals-unchanged`, 2 of its 8 tests, was tested and holds (p = 0.055 and
0.446).

Round 1 found five problems:
- M1 carries the baseline difference, and the two numbers were not set side by side.
- The placebo UPDRS paired p values differ from the paper's.
- Stride was not computed as the criterion defines it.
- No KS reading gave the printed p.
- The vitals header hid the glucose result.

In reply the readings were set side by side and per-subject placebo scores and a Wilks' lambda test were added (it matches no printed p). Stride became 4 m over the number of steps, and a third KS reading, the Kolmogorov limiting distribution, gave the three printed p (0.591, 0.665, 0.721). Round 2 found five
sentences the outputs did not support, among them three of eight HY improvers
where there are four, which were corrected. The author asked a reader no
questions. The author's session ran from 18:02 to 18:22 UTC and the notebook in
8 s; the first run hit a pandas join bug, fixed before the final run.

`PD-Table1.csv` holds no post-treatment heart rate, systolic or diastolic blood
pressure or weight (major), so the paper's claim that vital signs did not change
cannot be tested. The same file has two pre-treatment blocks of columns, with
SBP, DBP and HR under the same names twice, and nothing says which visit each
is. The second gives the paper's baseline vital signs and MSA case MoCA, and the
first is likely the screening visit. The data dictionary describes 25 of the 52
columns, not `HnH`, `PGI-I`, `Pre-Post`, `excluded`, `Pharmacy` or the " 2" and
" 3" suffixes, and `PD-Table2.csv` has no dictionary entry (major). The paper
and the project page describe a four meter walk, but every gait speed in the
files is 5 m over the walk duration and every average stride about 144 inches
(3.66 m) over the number of steps (major). The dataset holds no medications, no
levodopa equivalent dose and no adverse event records, and the subject excluded
for an adverse event has a row with only its group and label. The MSA subject
(study 16) is coded as a man where the case report says female, though Table 1's
sex counts agree with the codes. The placebo disease durations (3, 3, 5, 5, 7, 8
years) give a mean of 5.17 and SD 2.0 where Table 1 prints 4.6 and 1.7, and both
tables agree on them. Study 8 has a height of 61.1 inches and a weight of 197 lb,
which give a BMI of 37.1 where its BMI column says 27.5. Missing values are
written four ways ("mv", "MV", an empty cell, and -99 in `PD-Table2.csv`). For the
same group means, the placebo paired p values the data give differ from Table 2's
for UPDRS I (0.844 against 1.0), UPDRS II (0.082 against 0.18), UPDRS III (0.824
against 0.27) and bradykinesia (0.578 against 0.82). No other test tried
gives the printed values for UPDRS I, II or III. In the paper, Table 2's
post-treatment gait speeds (1.1 m/s for INI and 1.3 for placebo) appear swapped,
as the data give 1.29 and 1.11 m/s for those walk durations. One question is put
to the paper's authors: which effect of the "repeated measures MANOVA adjusted
for age" gives Table 2's between-group p, and whether age is the age at
enrolment.

The author's points on the protocol: it does not say what to do when only part
of a claim's data exists, and `vitals-unchanged` was blocked with its glucose
results in the notes; `measured` cannot mark an expected value as not measured,
and it was left out for `table1-demographics`; the clock check does not apply to
tables of scores; no seed was used, as nothing draws random numbers; the basis
for an assumption does not list how closely a reading matches the printed p
values, which was used and recorded; and the rule that a mismatch between the
files and the paper is about the data fits badly when the data agree with the
paper elsewhere, and the placebo paired p values were filed as about the data,
rated minor.

---

Most of this pilot trial's main efficacy findings hold up in this data, but its safety findings could not be tested. Verbal fluency (FAS total, the primary outcome) gives the paper's between-group p of 0.02, and Hoehn and Yahr and UPDRS III scores fall in the intranasal insulin group only. The FAS result rests on an assumed reading of a test the Methods do not specify, and the groups already differ in FAS at baseline; the group by time test gives p = 0.27. The dataset holds no adverse event records and no post-treatment heart rate or blood pressure. Among the minor claims, one Table 1 value differs and the groups are not similar at baseline.

## End of run

16 turns, 2 minutes, $0.91 at API prices, result: success.
