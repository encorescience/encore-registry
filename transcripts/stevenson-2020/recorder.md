# stevenson-2020 · recorder · run 51910314358

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5 | while read f; do echo "== $f"; cat "$f"; done; python tools/readme_row.py stevenson-2020; ls -la transcripts/stevenson-2020 summaries | head -60; wc attempts/stevenson-2020-01.yaml claims/stevenson-2020.yaml transcripts/stevenson-2020/*.md
```

```
<persisted-output>
Output too large (41.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27d12a1c-6847-4c27-87f6-ced3cbbabac1/tool-results/b49gme23f.txt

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
cat claims/stevenson-2020.yaml; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if '11841708' in json.dumps({k:v for k,v in o.items() if not isinstance(v,(dict,list))}): print(json.dumps(o,indent=1))
        else: [w(v) for v in o.values()]
        for k in o:
            if '11841708' in k: print(k,json.dumps(o[k],indent=1))
    elif isinstance(o,list): [w(v) for v in o]
w(d)
E
```

```
<persisted-output>
Output too large (54.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27d12a1c-6847-4c27-87f6-ced3cbbabac1/tool-results/byzl51h37.txt

Preview (first 2KB):
# Claims for Stevenson et al. (2020), Royal Society Open Science, doi:10.1098/rsos.191338.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the open-access full text in PubMed Central (PMC7062097, JATS flattened, as served by
# Europe PMC), with the Method, Results, Tables 1 to 3 and figure legends. No PDF was supplied, so
# the figures were not seen; no claim rests on a value read from a figure. The paper has two
# supplements. "Experimental data" (an Excel file) is the deposited dataset itself, and was not
# opened. "Reviewer comments" was not supplied; the paper rests no result on it. The paper links no
# analysis code and names no statistics software (FoodWorks 8 is named for the diaries).
#
# What the reader knew of the data: the text file ends with a note on the Excel file giving its
# size (one sheet, 106 rows, 90 columns) and its first 24 or so column names. These were seen while
# reading. No values were seen, and no criterion below is drawn from that note.
#
# Data the paper used: healthy lean adults aged 17 to 35, randomised (stratified by gender) to a
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/stevenson-2020-01.yaml
```

**Agent calls Bash**

```bash
for f in transcripts/stevenson-2020/*report.md; do echo "=== $f"; cat "$f"; done
```

```
<persisted-output>
Output too large (61.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27d12a1c-6847-4c27-87f6-ced3cbbabac1/tool-results/bxakgw8r0.txt

Preview (first 2KB):
schema_version: 3
id: stevenson-2020-01
datasets:
- archive: figshare
  id: '11841708'
  version: '1'
  doi: 10.6084/m9.figshare.11841708.v1
  relation: primary
paper: doi:10.1098/rsos.191338
date: '2026-12-26'
entry: stevenson-2020
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 54 more lines not kept]
```

```
<persisted-output>
Output too large (33.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27d12a1c-6847-4c27-87f6-ced3cbbabac1/tool-results/bm7oql1wq.txt

Preview (first 2KB):
=== transcripts/stevenson-2020/author-report.md
The attempt on Stevenson et al. (2020) is finished: of 38 claims, 29 are reproduced, 3 are not reproduced and 6 are blocked for missing data. The entry passes its checks and runs cleanly, and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome | Key result |
|---|---|---|
| table1-groups-matched-at-baseline | reproduced | smallest p 0.2335; 22 of 22 means fit |
| ws-diet-score-below-norm | reproduced | 0.72 s.d. |
| table2-breakfast-energy-higher | reproduced | Group F = 227.7 |
| table2-breakfast-volume-same | reproduced | all p ≥ 0.227 |
| glucose-rises-across-breakfast | reproduced | +1.84 mmol/l |
| table2-glucose-change-same | reproduced | all p ≥ 0.150 |
| hunger-fullness-thirst-change-across-breakfast | reproduced | all p < 0.001 |
| table2-hunger-fullness-thirst-change-same | **not reproduced** | fullness differs by day, p = 0.020 |
| table2-breakfast-evaluations-same | reproduced | all p ≥ 0.16 |
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27d12a1c-6847-4c27-87f6-ced3cbbabac1/tool-results/b49gme23f.txt"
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
[... 568 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27d12a1c-6847-4c27-87f6-ced3cbbabac1/tool-results/byzl51h37.txt"
}
```

```
1	# Claims for Stevenson et al. (2020), Royal Society Open Science, doi:10.1098/rsos.191338.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the open-access full text in PubMed Central (PMC7062097, JATS flattened, as served by
6	# Europe PMC), with the Method, Results, Tables 1 to 3 and figure legends. No PDF was supplied, so
7	# the figures were not seen; no claim rests on a value read from a figure. The paper has two
8	# supplements. "Experimental data" (an Excel file) is the deposited dataset itself, and was not
9	# opened. "Reviewer comments" was not supplied; the paper rests no result on it. The paper links no
10	# analysis code and names no statistics software (FoodWorks 8 is named for the diaries).
11	#
12	# What the reader knew of the data: the text file ends with a note on the Excel file giving its
13	# size (one sheet, 106 rows, 90 columns) and its first 24 or so column names. These were seen while
14	# reading. No values were seen, and no criterion below is drawn from that note.
15	#
16	# Data the paper used: healthy lean adults aged 17 to 35, randomised (stratified by gender) to a
17	# one-week Western-style (WS) diet or to their habitual diet (control). 110 completed Day 1, 105
18	# Day 8 and 102 Day 29. Table 1 and the degrees of freedom give 105 analysed, 54 WS-diet (33 female,
19	# 21 male) and 51 control (30 female, 21 male). Measured: age, body mass index, waist, DASS total,
20	# WS-diet score, IPAQ activity, TFEQ restraint, disinhibition and hunger, sleep quality, matrix
[... 782 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27d12a1c-6847-4c27-87f6-ced3cbbabac1/tool-results/bxakgw8r0.txt"
}
```

```
1	schema_version: 3
2	id: stevenson-2020-01
3	datasets:
4	- archive: figshare
5	  id: '11841708'
6	  version: '1'
7	  doi: 10.6084/m9.figshare.11841708.v1
8	  relation: primary
9	paper: doi:10.1098/rsos.191338
10	date: '2026-12-26'
11	entry: stevenson-2020
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 1142 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/27d12a1c-6847-4c27-87f6-ced3cbbabac1/tool-results/bm7oql1wq.txt"
}
```

```
1	=== transcripts/stevenson-2020/author-report.md
2	The attempt on Stevenson et al. (2020) is finished: of 38 claims, 29 are reproduced, 3 are not reproduced and 6 are blocked for missing data. The entry passes its checks and runs cleanly, and the handover package is built. Nothing is committed.
3	
4	## 1. Outcomes
5	
6	| Claim | Outcome | Key result |
7	|---|---|---|
8	| table1-groups-matched-at-baseline | reproduced | smallest p 0.2335; 22 of 22 means fit |
9	| ws-diet-score-below-norm | reproduced | 0.72 s.d. |
10	| table2-breakfast-energy-higher | reproduced | Group F = 227.7 |
11	| table2-breakfast-volume-same | reproduced | all p ≥ 0.227 |
12	| glucose-rises-across-breakfast | reproduced | +1.84 mmol/l |
13	| table2-glucose-change-same | reproduced | all p ≥ 0.150 |
14	| hunger-fullness-thirst-change-across-breakfast | reproduced | all p < 0.001 |
15	| table2-hunger-fullness-thirst-change-same | **not reproduced** | fullness differs by day, p = 0.020 |
16	| table2-breakfast-evaluations-same | reproduced | all p ≥ 0.16 |
17	| mood-arousal-no-group-differences | **not reproduced** | alertness Day by Group, p = 0.047 (marginal) |
18	| anthropometrics-stable-across-days | blocked | no Day 8 or Day 29 values |
19	| compliance-with-intervention | blocked | no such columns |
20	| table2-diary-intake | reproduced | energy p = 0.019 (paper 0.003) |
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn -i "11841708\|stevenson" targets/ | cut -c1-1200 | head -20; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d),list(d)[:5] if isinstance(d,dict) else d[0])" | cut -c1-1500; grep -rn "catalystneuro" targets/README* docs/*.md | head; cat summaries/README.md summaries/adams-2017-01.md summaries/allen-2026-01.md; grep -rn -h -o -i "authors\?[^|]\{0,30\}Stevenson.\{0,300\}\|Stevenson R.\{0,200\}\|Hippocampal-dependent appetitive.\{0,120\}" transcripts/stevenson-2020 entries/stevenson-2020/README.md | sort -u | head; git status --short
```

```
targets/contributors.yaml:335:  - name: Ian H. Stevenson
targets/figshare.json:638:   "id": "11841708",
targets/figshare.json:640:   "url": "https://rs.figshare.com/articles/dataset/Experimental_data_from_Hippocampal-dependent_appetitive_control_is_impaired_by_experimental_exposure_to_a_Western-style_diet/11841708",
targets/figshare.json:641:   "doi": "10.6084/m9.figshare.11841708.v1",
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
grep: targets/README*: No such file or directory
docs/conversion-tracker.md:5:The conversion code was matched by hand from the dandiset's metadata and the catalystneuro organization; "to confirm" marks a guess. The Drive folder is the lab's folder in the CatalystNeuro data share, matched by lab name, so confirm it holds this dataset before relying on it. "Converted by" lists the CatalystNeuro contributors named in the dandiset's metadata.
docs/conversion-tracker.md:9:| [000003](https://encorescience.org/datasets/dandi/000003/#findings) | Senzai 2017 | 14 | [buzsaki-lab-to-nwb](https://github.com/catalystneuro/buzsaki-lab-to-nwb) `yuta_mossy_cell` | Buzsaki-data-share | Cody Baker | Issue open ([issue](https://github.com/catalystneuro/buzsaki-lab-to-nwb/issues/74)) |
docs/conversion-tracker.md:11:| [000041](https://encorescience.org/datasets/dandi/000041/#findings) | Watson 2016 | 11 | [buzsaki-lab-to-nwb](https://github.com/catalystneuro/buzsaki-lab-to-nwb) `watson` | Buzsaki-data-share | Cody Baker | Issue open ([issue](https://github.com/catalystneuro/buzsaki-lab-to-nwb/issues/75)) |
docs/conversion-tracker.md:12:| [000044](https://encorescience.org/datasets/dandi/000044/#findings) | Grosmark 2016 | 7 | [buzsaki-lab-to-nwb](https://github.com/catalystneuro/buzsaki-lab-to-nwb) `grosmark` | Buzsaki-data-share | Cody Baker | Issue open ([issue](https://github.com/catalystneuro/buzsaki-lab-to-nwb/issues/76)) |
docs/conversion-tracker.md:13:| [000056](https://encorescience.org/datasets/dandi/000056/#findings) |
[... 31 more lines not kept]
```

**Agent calls Bash**

```bash
grep -L "converted by CatalystNeuro" docs/pilot-notes/*.md | head -5; grep -l -i figshare docs/pilot-notes/*.md | head; grep -n -i "fail\|error\|round 3\|third round" transcripts/stevenson-2020/author-revise-*.md | cut -c1-200 | head -40; grep -n -i "Stevenson" transcripts/stevenson-2020/claims.md | cut -c1-300 | head; ls questions | grep stev
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/andreassen-2022-01.md
docs/pilot-notes/bellet-2021-01.md
docs/pilot-notes/duszkiewicz-2024-01.md
docs/pilot-notes/economo-2018-02.md
docs/pilot-notes/gardner-2022-01.md
docs/pilot-notes/ishii-2025-01.md
docs/pilot-notes/ling-2023-01.md
docs/pilot-notes/mallory-2021-01.md
docs/pilot-notes/mes-2020-01.md
transcripts/stevenson-2020/author-revise-1-report.md:1:The round 1 revision of `stevenson-2020-01` is done, and **no outcome changed**. The verifier agreed with all 38: 29 reproduced, 3 not reproduced
transcripts/stevenson-2020/author-revise-1-report.md:15:- **Fullness:** described as one of nine absences failing, significant within a group only in controls.
transcripts/stevenson-2020/author-revise-1.md:117:473	     failed, did not converge or had nothing to fit.
transcripts/stevenson-2020/author-revise-1.md:221:   "error": null
transcripts/stevenson-2020/author-revise-1.md:774:    that an empty Impact field counts as Mild. Without that assumption "sided None" is 4 against 5 +/- 0.5, which fails. (Problem 10) The assumption i
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 625,665p targets/figshare.json; mkdir -p summaries
cat > docs/pilot-notes/stevenson-2020-01.md <<'E'
# stevenson-2020, Stevenson et al. 2020

Twenty-nine claims reproduced on the dataset, three not reproduced and six
blocked, all six for missing data. No outcome rests on an assumption. Both
verification rounds agreed with all 38 outcomes, and nothing was proposed after
the second, so there was no third round. It pins version 1, the only version. The
paper, Stevenson, Francis, Attuquayefio, Gupta, Yeomans, Oaten and Davidson,
"Hippocampal-dependent appetitive control is impaired by experimental exposure
to a Western-style diet" (Royal Society Open Science,
doi:10.1098/rsos.191338), randomises healthy lean adults to a one-week
Western-style (WS) diet (54 analysed) or their habitual diet (51), and reports
that after the diet wanting falls less relative to liking across breakfast, that
delayed retention on the Hopkins verbal learning test (HVLT) is lower on Day 8
and no longer differs at Day 29, and that the two changes are correlated in the
WS-diet group only. The claims were written from the open-access full text
without its figures; the paper links no code. The wanting and liking results
reproduce with nearly the paper's F values: the three-way interaction gives
F(2,206) = 3.555 against 3.56, wanting against liking 5.80 against 5.81, and the
Day 8 group difference 8.107 against 8.11. Day 8 retention is 92.0% against
97.05% (F = 4.716, p = 0.032), and Spearman's rho between the two changes is
0.458 in the WS-diet group and 0.0095 in controls. The three claims not
reproduced are absences or an equivalence: the change in fullness differs between
days (p = 0.020), one of nine effects tested; the change in alertness has a Day by
Group interaction at p = 0.047, one of eight group effects tested without
correction, which the record calls weak evidence against the paper; and wanting
falls by 27.5 and liking by 18.9 in the WS-diet group on Day 8 (p = 0.0042),
where the Discussion calls the decline equivalent and the paper's own Results do
not. The paper does not say which test gave the fullness and alertness results,
so a different test could change those two outcomes. The two claims on ratings
before breakfast, the HVLT trial scores, compliance, body measures across days
and the memory and craving questionnaires are blocked.
`energy-covariate-enlarges-effects` reproduces under every reading, but the rise
in the Day 8 group difference is negligible (d 0.561 to 0.565) and most of the
rest comes from adjusting for the group difference in breakfast energy, which the
record reads as relying on extrapolation. Round 1 found that this was not said,
that the mood result was fragile and its two readings the same test, that the
diary energy values do not give the paper's p, and that no run without the
participants outside the inclusion criteria was shown; in reply those runs were
added and the notes reworded. Round 2 found sentences the outputs did not
support, among them that no answer from the authors would change an outcome, and
a diary reservation limited to energy, which were corrected. The author's attempt
took from 05:10 to 05:21 UTC, and the notebook ran in 25 s at first and 32 s at
the end. No analysis or entry check failed.

The workbook leaves out measurements the paper reports (major): the wanting,
liking and want more ratings before and after breakfast (only their differences
are given), the HVLT learning and delayed trials (only per cent retention),
weight, height and waist for Days 8 and 29, compliance, and the everyday memory
and food craving scores; six claims are blocked for this. All other findings about
the data are minor. On the Day 1 values, 30 of 105 participants fall outside an
inclusion criterion of the Method, 18 of them with a WS-diet score at or above the
normative mean of 61.5, and without the 30 the three-way interaction, its wanting
against liking form and Day 8 retention are no longer significant (p = 0.183,
0.117 and 0.075), as happens to each of them, taken separately, in 44 to 64% of
random omissions of 30. The diary values do not all give Table 2: the WS-diet
means differ for all six measures and the control means for energy and protein,
and energy gives p = 0.019 where the paper prints 0.003; the directions and
significance hold, and which source is wrong could not be shown. No column has a
description, and the change columns run in different directions, hunger, thirst,
wanting and liking as pre minus post and fullness and blood glucose as post minus
pre. The Day 8 change in thirst carries the name of the Day 1 column, D1chthir.
Subject 80 has a digit span of 0 on all three days, which looks like missing
values entered as 0; subject 69 has an activity of 101544 MET min, more than a
week of vigorous activity for 24 hours a day (80640), which raises the control
mean from 6298.6 to Table 1's 8166.2; and subject 78's hunger and fullness ratings
before and after the Day 8 breakfast may be exchanged. In the paper, the WS-diet
breakfast evaluations of Table 2 are those of the workbook without subject 7,
which suggests an omission and does not show one; the appetitive control score is
described in the order that gives the opposite sign to the printed means; and the
lower bound of control activity in Table 1 is printed as 3963.4 where the
workbook gives 3693.4. Four questions are put to the paper's authors: how HVLT
retention was computed, what was bootstrapped in the ANCOVAs and how, which day's
energy intake was the covariate and in which analyses, and which test was used for
the mood and arousal ratings and for fullness across days.

The author's points on the protocol: no finding kind fits a paper whose stated
result disagrees with its own deposited data, and `other` was used; one of eight
uncorrected tests at p = 0.047 forces not reproduced on a claim of absence, and
the criterion was followed with the weakness noted; it does not say what to do
when only two of a table's expected values can be computed, and the claim was
blocked with the two values reported; it is unclear whether open details that
change nothing need a `methods_unavailable` finding, and one combined finding was
recorded; the five-seed rule asks for the range of the measured value where only
the bootstrap interval varies, and the range of its bounds was given; the severity
table lists data under the wrong session as critical, but the column's position
shows the error and it was rated minor; and the README says the example records
and protocol files come from a separate repository where the prompt treats them as
local, and the local ones were used.
E
cat > summaries/stevenson-2020-01.md <<'E'
The paper's main findings hold up in this data. After a week on a Western-style diet, wanting for palatable foods fell less relative to liking across breakfast than in controls, and delayed verbal memory retention was lower (92% against 97%), a gap gone at three weeks. The loss of appetitive control tracked the memory decline in the diet group only. The diet group's lower ratings before breakfast could not be tested, because only change scores are deposited. The Discussion's statement that wanting and liking declined equally when sated did not reproduce, and the paper's own Results contradict it.
E
wc -w summaries/stevenson-2020-01.md; grep -n -i "—\|\brather\b\|\*\*" docs/pilot-notes/stevenson-2020-01.md summaries/stevenson-2020-01.md; awk 'length>84' docs/pilot-notes/stevenson-2020-01.md; grep -n -i "palatable" claims/stevenson-2020.yaml; git status --short docs summaries
```

```
],
   "papers": [
    {
     "doi": "10.1111/ejn.13921",
     "title": "A silent eligibility trace enables dopamine‐dependent synaptic plasticity for reinforcement learning in the mouse striatum",
     "relation": "IsSupplementTo",
     "resource_type": "JournalArticle",
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "id": "11841708",
   "name": "Experimental data from Hippocampal-dependent appetitive control is impaired by experimental exposure to a Western-style diet",
   "url": "https://rs.figshare.com/articles/dataset/Experimental_data_from_Hippocampal-dependent_appetitive_control_is_impaired_by_experimental_exposure_to_a_Western-style_diet/11841708",
   "doi": "10.6084/m9.figshare.11841708.v1",
   "published_version": "1",
   "versions": 1,
   "item_type": "dataset",
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
sed -i 's/wanting for palatable foods fell/wanting for test foods fell/; s/a gap gone at three weeks/a difference no longer present three weeks later/' summaries/stevenson-2020-01.md
python -c "
import json
for t in json.load(open('targets/figshare.json'))['targets']:
    if t['id']=='11841708': print(t['catalystneuro'])"
wc -w summaries/stevenson-2020-01.md; cat docs/pilot-notes/stevenson-2020-01.md; echo ----; cat summaries/stevenson-2020-01.md; git status --short
```

```
[]
100 summaries/stevenson-2020-01.md
# stevenson-2020, Stevenson et al. 2020

Twenty-nine claims reproduced on the dataset, three not reproduced and six
blocked, all six for missing data. No outcome rests on an assumption. Both
verification rounds agreed with all 38 outcomes, and nothing was proposed after
the second, so there was no third round. It pins version 1, the only version. The
paper, Stevenson, Francis, Attuquayefio, Gupta, Yeomans, Oaten and Davidson,
"Hippocampal-dependent appetitive control is impaired by experimental exposure
to a Western-style diet" (Royal Society Open Science,
doi:10.1098/rsos.191338), randomises healthy lean adults to a one-week
Western-style (WS) diet (54 analysed) or their habitual diet (51), and reports
that after the diet wanting falls less relative to liking across breakfast, that
delayed retention on the Hopkins verbal learning test (HVLT) is lower on Day 8
and no longer differs at Day 29, and that the two changes are correlated in the
WS-diet group only. The claims were written from the open-access full text
without its figures; the paper links no code. The wanting and liking results
reproduce with nearly the paper's F values: the three-way interaction gives
F(2,206) = 3.555 against 3.56, wanting against liking 5.80 against 5.81, and the
[... 85 more lines not kept]
```

**Agent**

I wrote both files, changed nothing else and committed nothing. `targets/dandisets.json` has no entry for this dataset. I used its entry in `targets/figshare.json`, where `catalystneuro` is empty, so the notes have no conversion sentence.

`docs/pilot-notes/stevenson-2020-01.md`:

# stevenson-2020, Stevenson et al. 2020

Twenty-nine claims reproduced on the dataset, three not reproduced and six blocked, all six for missing data. No outcome rests on an assumption. Both verification rounds agreed with all 38 outcomes, and nothing was proposed after the second, so there was no third round. It pins version 1, the only version. The paper, Stevenson, Francis, Attuquayefio, Gupta, Yeomans, Oaten and Davidson, "Hippocampal-dependent appetitive control is impaired by experimental exposure to a Western-style diet" (Royal Society Open Science, doi:10.1098/rsos.191338), randomises healthy lean adults to a one-week Western-style (WS) diet (54 analysed) or their habitual diet (51), and reports that after the diet wanting falls less relative to liking across breakfast, that delayed retention on the Hopkins verbal learning test (HVLT) is lower on Day 8 and no longer differs at Day 29, and that the two changes are correlated in the WS-diet group only. The claims were written from the open-access full text without its figures; the paper links no code. The wanting and liking results reproduce with nearly the paper's F values: the three-way interaction gives F(2,206) = 3.555 against 3.56, wanting against liking 5.80 against 5.81, and the Day 8 group difference 8.107 against 8.11. Day 8 retention is 92.0% against 97.05% (F = 4.716, p = 0.032), and Spearman's rho between the two changes is 0.458 in the WS-diet group and 0.0095 in controls. The three claims not reproduced are absences or an equivalence: the change in fullness differs between days (p = 0.020), one of nine effects tested; the change in alertness has a Day by Group interaction at p = 0.047, one of eight group effects tested without correction, which the record calls weak evidence against the paper; and wanting falls by 27.5 and liking by 18.9 in the WS-diet group on Day 8 (p = 0.0042), where the Discussion calls the decline equivalent and the paper's own Results do not. The paper does not say which test gave the fullness and alertness results, so a different test could change those two outcomes. The two claims on ratings before breakfast, the HVLT trial scores, compliance, body measures across days and the memory and craving questionnaires are blocked. `energy-covariate-enlarges-effects` reproduces under every reading, but the rise in the Day 8 group difference is negligible (d 0.561 to 0.565) and most of the rest comes from adjusting for the group difference in breakfast energy, which the record reads as relying on extrapolation. Round 1 found that this was not said, that the mood result was fragile and its two readings the same test, that the diary energy values do not give the paper's p, and that no run without the participants outside the inclusion criteria was shown; in reply those runs were added and the notes reworded. Round 2 found sentences the outputs did not support, among them that no answer from the authors would change an outcome, and a diary reservation limited to energy, which were corrected. The author's attempt took from 05:10 to 05:21 UTC, and the notebook ran in 25 s at first and 32 s at the end. No analysis or entry check failed.

The workbook leaves out measurements the paper reports (major): the wanting, liking and want more ratings before and after breakfast (only their differences are given), the HVLT learning and delayed trials (only per cent retention), weight, height and waist for Days 8 and 29, compliance, and the everyday memory and food craving scores; six claims are blocked for this. All other findings about the data are minor. On the Day 1 values, 30 of 105 participants fall outside an inclusion criterion of the Method, 18 of them with a WS-diet score at or above the normative mean of 61.5, and without the 30 the three-way interaction, its wanting against liking form and Day 8 retention are no longer significant (p = 0.183, 0.117 and 0.075), as happens to each of them, taken separately, in 44 to 64% of random omissions of 30. The diary values do not all give Table 2: the WS-diet means differ for all six measures and the control means for energy and protein, and energy gives p = 0.019 where the paper prints 0.003; the directions and significance hold, and which source is wrong could not be shown. No column has a description, and the change columns run in different directions, hunger, thirst, wanting and liking as pre minus post and fullness and blood glucose as post minus pre. The Day 8 change in thirst carries the name of the Day 1 column, D1chthir. Subject 80 has a digit span of 0 on all three days, which looks like missing values entered as 0; subject 69 has an activity of 101544 MET min, more than a week of vigorous activity for 24 hours a day (80640), which raises the control mean from 6298.6 to Table 1's 8166.2; and subject 78's hunger and fullness ratings before and after the Day 8 breakfast may be exchanged. In the paper, the WS-diet breakfast evaluations of Table 2 are those of the workbook without subject 7, which suggests an omission and does not show one; the appetitive control score is described in the order that gives the opposite sign to the printed means; and the lower bound of control activity in Table 1 is printed as 3963.4 where the workbook gives 3693.4. Four questions are put to the paper's authors: how HVLT retention was computed, what was bootstrapped in the ANCOVAs and how, which day's energy intake was the covariate and in which analyses, and which test was used for the mood and arousal ratings and for fullness across days.

The author's points on the protocol: no finding kind fits a paper whose stated result disagrees with its own deposited data, and `other` was used; one of eight uncorrected tests at p = 0.047 forces not reproduced on a claim of absence, and the criterion was followed with the weakness noted; it does not say what to do when only two of a table's expected values can be computed, and the claim was blocked with the two values reported; it is unclear whether open details that change nothing need a `methods_unavailable` finding, and one combined finding was recorded; the five-seed rule asks for the range of the measured value where only the bootstrap interval varies, and the range of its bounds was given; the severity table lists data under the wrong session as critical, but the column's position shows the error and it was rated minor; and the README says the example records and protocol files come from a separate repository where the prompt treats them as local, and the local ones were used.

`summaries/stevenson-2020-01.md`:

The paper's main findings hold up in this data. After a week on a Western-style diet, wanting for test foods fell less relative to liking across breakfast than in controls, and delayed verbal memory retention was lower (92% against 97%), a difference no longer present three weeks later. The loss of appetitive control tracked the memory decline in the diet group only. The diet group's lower ratings before breakfast could not be tested, because only change scores are deposited. The Discussion's statement that wanting and liking declined equally when sated did not reproduce, and the paper's own Results contradict it.

## End of run

13 turns, 1 minutes, $1.10 at API prices, result: success.
