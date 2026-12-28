# braunwarth-2026 · recorder · run 50726392152

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py braunwarth-2026; ls transcripts/braunwarth-2026/; cat attempts/braunwarth-2026-01.yaml; cat claims/braunwarth-2026.yaml
```

```
<persisted-output>
Output too large (88.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0be21a85-ea7a-4675-9380-c967b2a1756b/tool-results/baoy8vbu7.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
| [OSF:qm37x](https://osf.io/qm37x/) | [Braunwarth et al. 2026](https://doi.org/10.3389/fnagi.2026.1756618) | 5 | 5 | 0 | 11 | [`braunwarth-2026`](entries/braunwarth-2026) |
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
[... 45 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0be21a85-ea7a-4675-9380-c967b2a1756b/tool-results/baoy8vbu7.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/aimon-2019-01.md
3	docs/pilot-notes/alasfour-2024-01.md
4	docs/pilot-notes/allen-2026-01.md
5	docs/pilot-notes/alonso-2020-01.md
6	| [OSF:qm37x](https://osf.io/qm37x/) | [Braunwarth et al. 2026](https://doi.org/10.3389/fnagi.2026.1756618) | 5 | 5 | 0 | 11 | [`braunwarth-2026`](entries/braunwarth-2026) |
7	author-report.md
8	author-revise-1-report.md
9	author-revise-1.md
10	author-revise-2-report.md
11	author-revise-2.md
12	author.md
13	claims-check-report.md
14	claims-check.md
15	claims-report.md
16	claims.md
17	verifier-1-report.md
18	verifier-1.md
19	verifier-2-report.md
20	verifier-2.md
[... 948 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -nE "^- id:|^  source:|^  statement:" claims/braunwarth-2026.yaml | sed -n 1,200p; grep -n -A12 '"qm37x"' targets/dandisets.json | head -30
```

```
101:- id: sample
102:  statement: The final sample is 26 younger adults (mean age 22.6, SD 2.7; 13 male, 13 female) and
104:  source: Table 1; Abstract; Methods, Participants, paragraph 1
124:- id: cognitive-tests
125:  statement: Younger adults score higher than older adults on the DSST (60.7 against 41.5), and
127:  source: Methods, Participants, paragraph 1; Table 1
164:- id: acc-learning-block
165:  statement: Accuracy increases over the four learning blocks (main effect of Learning Block).
166:  source: Results, Behavioral data, Accuracies, paragraph 1; Figure 2
181:- id: acc-feedback-condition
182:  statement: Accuracy is higher after strong than after weak emotional feedback.
183:  source: Results, Behavioral data, Accuracies, paragraph 1; Figure 2
196:- id: acc-age-interactions
197:  statement: Younger adults are more accurate than older adults, and the age difference depends
199:  source: Results, Behavioral data, Accuracies, paragraph 1
229:- id: acc-blocks-within-groups
230:  statement: In each age group and feedback condition, accuracy rises significantly from LB1 to
232:  source: Results, Behavioral data, Accuracies, paragraph 2
318:- id: acc-age-by-block
319:  statement: After strong emotional feedback younger adults are more accurate than older adults
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in adams-2017-01 aimon-2019-01 alasfour-2024-01 allen-2026-01 alonso-2020-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; echo ===; cat docs/pilot-notes/knierim-2000-02.md | head -3; ls summaries | head; cat summaries/$(ls summaries | head -1)
```

```
<persisted-output>
Output too large (36.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0be21a85-ea7a-4675-9380-c967b2a1756b/tool-results/bv8fgkkfe.txt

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
cd transcripts/braunwarth-2026; cat author-report.md; echo =====; cat claims-report.md claims-check-report.md author-revise-1-report.md author-revise-2-report.md | head -150; echo =====; wc -l *-report.md
```

```
I tested 10 of the 21 claims; the other 11 are blocked because the EEG files can't be read or epoched. The entry check and a clean run both pass (`entry.py all`: 0 errors), and the handover package is built. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| sample | reproduced, rests on an assumption (the reconstructed sample) |
| cognitive-tests | reproduced (t(47) = −6.76 and t(46) = 8.39, the same as the paper) |
| acc-learning-block | reproduced, rests on an assumption (F 180.5; within tolerance only on the reconstructed sample with timeouts excluded) |
| acc-feedback-condition | reproduced (F 78.3) |
| acc-age-interactions | partially reproduced (the three-way F is 4.20 against 5.14 under every reading) |
| acc-blocks-within-groups | reproduced (8 of 8 increases significant, 4 of 4 flat steps not significant; 4 of 8 t values within tolerance) |
| acc-age-by-block | partially reproduced, rests on an assumption (strong feedback LB2 also differs, p = 0.044) |
| rt-age | reproduced (F 46.5) |
| rt-learning-block | partially reproduced (LB3 vs LB4 p = 0.067, paper 0.028) |
| rt-feedback-condition | partially reproduced (Age × Condition F 13.6 against 10.9; older t just outside tolerance) |
| 6 FRN and 5 P3b claims | blocked, `metadata_insufficient` |

## 2. The dataset

[... 137 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0be21a85-ea7a-4675-9380-c967b2a1756b/tool-results/bv8fgkkfe.txt"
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
[... 507 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B3 -A10 'qm37x' targets/dandisets.json | head -40; cat transcripts/braunwarth-2026/verifier-1-report.md transcripts/braunwarth-2026/verifier-2-report.md
```

```
**A. Outcomes**

The claims file has 21 claims. 10 are tested in the notebook and 11 (all EEG) are blocked.

| Claim | Outcome | Reason |
|---|---|---|
| sample | partially_reproduced | The counts of 26 and 23 hold only because cell 19 chose the exclusions to match Table 1, so the match is circular. Ages are within tolerance on either sample (cell 32: 22.58 and 71.57; available 22.56 and 71.24). The older group's sex count is 14 male / 9 female, against Table 1's 9/14. Cell 21 shows that no two exclusions can give 14 women, and the questionnaire agrees with E-Prime. |
| cognitive-tests | reproduced | Reconstructed sample: DSST t(47) = −6.76 and MWT-B t(46) = 8.39, means 41.48/60.69 and 27.59/20.04 (cell 34). The reconstructed match is partly circular (problem 2). The available sample also passes: t = −7.17 and 8.95, both within tolerance. |
| acc-learning-block | reproduced | Learning Block F(3,141) = 180.5 (type III) or 183.3 (type II) under O5 (a), inside 152.4–186.3, p < 0.001. Accuracy rises 0.691 → 0.846 (cell 36). The available sample is outside tolerance (F = 192). |
| acc-feedback-condition | reproduced | F(1,47) = 78.3 (III) or 73.7 (II), inside 67.8–82.9. Strong 0.849 > weak 0.735 (cell 38). |
| acc-age-interactions | partially_reproduced | All three effects are significant with younger higher. Age F = 18.36 and Age × Condition F = 21.00 are within tolerance. The three-way F is 4.20 (p = 0.007), outside 4.63–5.65, and no reading brings all three into tolerance (cell 40). |
| acc-blocks-within-groups | reproduced | Reconstructed sample, O5 (a), uncorrected: 8/8 increases significant and 4/4 LB3–LB4 not significant (cell 42). The criterion does not judge t tolerance; only 4/8 t are within it (problem 7). |
| acc-age-by-block | partially_reproduced | Reconstructed sample, O5 (a), uncorrected: the five stated differences are significant. Strong LB2 has p = 0.044, which breaks the "only LB1" part (7/8). The other readings are no better on the paper's uncorrecte
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i 'qm37x\|braunwarth' targets/dandisets.json; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d), len(d))
items = d if isinstance(d,list) else list(d.values())
print(items[0] if isinstance(d,list) else list(d.items())[:1])"
```

```
<class 'dict'> 5
[('schema_version', 1)]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'));print(list(d.keys()))
for k,v in d.items():
  if isinstance(v,list): print(k,len(v), v[0] if v else None)
  elif isinstance(v,dict): print(k,len(v), list(v.items())[:1])
"; grep -rl qm37x targets/ | head
```

```
['schema_version', 'generated', 'source', 'counts', 'targets']
counts 5 [('public_dandisets', 691)]
targets 374 {'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral approach', 'electrophysiological approach'], 'papers': [{'doi': '10.1016/j.neuron.2016.12.011', 'title': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'relation': 'IsDescribedBy', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': ['contributor Baker, Cody of CatalystNeuro']}
targets/osf.json
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/osf.json'))
for t in d['targets']:
  if 'qm37x' in json.dumps(t): print(json.dumps(t,indent=1)[:1500])
"
```

```
{
 "id": "qm37x",
 "name": "Learning through socio-emotional feedback and age differences: An ERP study",
 "url": "https://osf.io/qm37x/",
 "doi": "10.17605/osf.io/qm37x",
 "api_type": "nodes",
 "kind": "project",
 "category": "project",
 "published_version": "2026-11-06T15:26:42.128973",
 "published": "2025-09-26",
 "withdrawn": false,
 "license": {
  "name": "CC-By Attribution 4.0 International",
  "url": "https://creativecommons.org/licenses/by/4.0/legalcode"
 },
 "contributors": [
  "Jana Isabelle Braunwarth",
  "Nicola Ferdinand"
 ],
 "description": "This project includes raw data of our study in which we investigated whether socio-emotional feedback helps older adults during learning and whether this type of feedback has an advantage on a neural level.",
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/osf.json'))
for t in d['targets']:
  if t['id']=='qm37x': print({k:v for k,v in t.items() if k!='files'})
"; sed -n 969,1100p /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/0be21a85-ea7a-4675-9380-c967b2a1756b/tool-results/baoy8vbu7.txt | grep -n -A6 "acc-age-by-block\|rt-feedback-condition" | head -40
```

```
{'id': 'qm37x', 'name': 'Learning through socio-emotional feedback and age differences: An ERP study', 'url': 'https://osf.io/qm37x/', 'doi': '10.17605/osf.io/qm37x', 'api_type': 'nodes', 'kind': 'project', 'category': 'project', 'published_version': '2026-11-06T15:26:42.128973', 'published': '2025-09-26', 'withdrawn': False, 'license': {'name': 'CC-By Attribution 4.0 International', 'url': 'https://creativecommons.org/licenses/by/4.0/legalcode'}, 'contributors': ['Jana Isabelle Braunwarth', 'Nicola Ferdinand'], 'description': 'This project includes raw data of our study in which we investigated whether socio-emotional feedback helps older adults during learning and whether this type of feedback has an advantage on a neural level.', 'components': [], 'providers': ['osfstorage'], 'asset_count': 58, 'size_gb': 9.0058, 'data_standards': ['CSV', 'Excel', 'eeg'], 'readme': False, 'code': [], 'species': [], 'approaches': [], 'keywords': [], 'papers': [{'doi': '10.3389/fnagi.2026.1756618', 'title': 'Age differences in socio-emotional feedback processing during learning: an ERP study', 'relation': 'given', 'resource_type': 'JournalArticle', 'preprint': False}, {'doi': '10.31234/osf.io/yxsd5_v2', 'title': 'Age differences in socio-emotional feedback processing during learning: An ERP study', 'relation': 'preprint', 'resource_type': 'JournalArticle', 'preprint': True}], 'catalystneuro': []}
106:- id: acc-age-by-block
107-  statement: After strong emotional feedback younger adults are more accurate than older adults
108-    only in LB1; after weak emotional feedback younger adults are more accurate in all four
109-    blocks.
110-  source: Results, Behavioral data, Accuracies, paragraph 3; Figure 2
111-  quote: "After strong emotional feedback, younger adults showed significantly higher accuracies than older adults in LB1 [ t (44) = −2.88, p = 0.006, d = −0.83]. In contrast, age differences did not reach statistical significance in LB2, LB3 or LB4 (all p -values >0.050). In th
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -m3 "^| Data" README.md; grep -n -B2 -A2 "readme_row\|columns" tools/readme_row.py | head -30
```

```
1-"""The README's table row for a paper, from its latest attempt.
2-
3:    python tools/readme_row.py PAPER              # print the row (a paper key, or a dataset listed for one)
4-
5-Counts are of the paper's findings on the dandiset, including those that name its codes from
```

**Agent calls Bash**

```bash
cd  sed -n 1,40p tools/readme_row.py; grep -n "Reproduced\|Partial" README.md | head -5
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

Dataset has no CatalystNeuro conversion (`catalystneuro: []` in `targets/osf.json`, where this OSF project is listed). Writing the two files now.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/braunwarth-2026-01.md",
 "content": "# braunwarth-2026, Braunwarth et al. 2026\n\nFive claims reproduced on the dataset, five partially reproduced and eleven\nblocked, all eleven for missing data. Seven outcomes rest on an assumption,\nthe final sample reconstructed from Table 1, as neither the paper nor the\ndataset names the excluded participants. The first verification round agreed\nwith 20 of the 21 outcomes and gave `sample` as partially reproduced where the\nrecord had reproduced, as the counts of 26 and 23 hold only on a sample chosen\nto match them; the author took it, and changed the reason for the eleven EEG\nclaims from `metadata_insufficient` to `data_missing`, as the verifier gave it.\nThe second round agreed with all 21, and nothing was proposed after it, so\nthere was no third round. It pins version 2026-11-06T15:26:42.128973. The\npaper, Braunwarth and Ferdinand, \"Age differences in socio-emotional feedback\nprocessing during learning: an ERP study\" (Frontiers in Aging Neuroscience),\nhas 26 younger and 23 older adults learn to sort objects over four learning\nblocks with strong or weak emotional feedback (happy or disgusted faces, or\nthe same faces morphed to 40% emotion), and reports accuracy and reaction time\neffects of age, feedback condition and learning block, a larger peak-to-peak\nFRN in older adults with no other effect, and larger P3b amplitudes in older\nadults with different topographies in the two groups. The claims were written\nfrom the version of record; the paper has no supplement and links no code, and\nten details are left open (O1 to O10), among them the Bonferroni correction\nthe Methods name though the printed p values are uncorrected, the ANOVA's sums\nof squares and how timeouts count in accuracy. The exact match to Table 1 is\nunique and drops younger 305 and older 357 and 370, besides 300, 359 and 367,\nwhich lack data; on it the cognitive tests, the Learning Block and Feedback\nCondition effects on accuracy, the within-group block steps and the age effect\non reaction time reproduce, and the cognitive tests also do on all available\nparticipants. The three-way accuracy interaction is F = 4.20 against a\ntolerance of 4.63 to 5.65, strong feedback LB2 also differs by age (p = 0.044),\nLB3 to LB4 in reaction time is not significant (p = 0.067, paper 0.028), and\nAge x Feedback Condition in reaction time is F = 13.57, above its tolerance,\nso these four are partial. Round 1 found that the reconstruction was not\ntested for robustness, that the cognitive-test match was circular and that the\nreversed sex counts were only reported; in reply every behavioural claim after\n`cognitive-tests` was re-run on the 15 samples within 0.1 of Table 1, where\n`acc-age-by-block` gives not reproduced on 12, and a first-language check and\nan event-channel check of 301.eeg were added. Round 2 found sentences the\noutputs did not support, among them an rt-age F that no cell printed, the 23\nGerman speakers the files give as 21, and an unquantified chance level, which\nwere corrected. The author's run took about 21 minutes (02:06 to 02:27 UTC),\nand the notebook ran in about 25 s at first, with peak memory 0.3 GB, and\nabout 3 minutes at the end. The OSF API returned HTTP 500 intermittently,\nwhich retries handled; nothing failed.\n\nThe 53 BrainVision `.eeg` files have no `.vhdr` header and no `.vmrk` marker\nfile, so the channels cannot be named (FCz, Fz, Cz, Pz) and no\nfeedback-locked epoch can be cut, which blocks every FRN and P3b claim\n(major); the values fit int16 over 64 channels at 500 Hz, and in 301.eeg, read\nwhole, no channel stands in for the markers, matching at most 27 of the 720\nobject onsets at one offset, where the onsets of ten other participants give\n24 to 28 and a positive control 716 to 718. The other 52 files were not\nchecked for such a channel. The project does not record which participants\nform the final sample (major): the files hold 28 younger and 27 older\nparticipants, and taking every participant with data gives 27 and 25. The\nolder adults' sex counts are reversed against Table 1, 14 male and 9 female in\nthe files against 9 and 14, more likely swapped columns in the paper. The\ndemographic questionnaire identifies participants by a typed code with errors:\n300 and 357 have two rows each, codes 123, 168 and 999 belong to no\nparticipant, 368 and 375 have no row, and its 126 columns have no codebook.\nThe E-Prime exports describe none of their columns, `fbvalence` is \"positive\"\non every valid-feedback trial whatever the response, the condition values\n\"emotional\" and \"neutral_scr\" are not mapped to strong and weak feedback, and\ntimeouts are coded as RT 0. The younger group's first languages differ from\nTable 1 by one participant (23 German and 1 Persian against 22 German and 2\nFarsi). Five questions are put to the paper's authors: which participants were\nexcluded and why, whether the older sex counts are reversed, whether timeouts\nwere excluded from accuracy or counted as errors, whether Bonferroni applies,\nand which R function, sum-of-squares type and Greenhouse-Geisser rule gave the\nANOVAs.\n\nThe author's points on the protocol: it does not say whether EEG without\nheader or markers is blocked as `metadata_insufficient` or `data_missing`, and\nthe first was used at first; it does not cover a sample rebuilt from the\npaper's own statistics, which makes the sample claim circular, and it was\nadopted as an assumption; it says a mismatch between data and paper is about\nthe data, though here the files agree with each other and the paper is more\nlikely wrong, and it was filed as `other` about the data; a criterion that\ndefines only reproduced was read with the protocol's general meaning of\npartially reproduced; and in `acc-age-by-block` the criterion's instruction to\njudge the absence part at uncorrected p was followed though a Bonferroni\nreading could make it pass.\n"
}
```

```
File created successfully at: docs/pilot-notes/braunwarth-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat > summaries/braunwarth-2026-01.md <<'EOF'
The behavioural findings largely hold up in this data, but the central ERP findings, a larger FRN and a larger P3b in older adults, could not be tested because the EEG files were deposited without their header and marker files. Accuracy rose over learning blocks and was higher after strong than weak emotional feedback, younger adults were more accurate and faster, and both groups responded faster after strong feedback, the older ones more so. Some interaction and follow-up statistics fell outside the paper's values, and the age difference after strong feedback was not confined to the first block. These results rest on a final sample rebuilt from Table 1, as the excluded participants are not named.
EOF
wc -w summaries/braunwarth-2026-01.md; git status --short
```

```
116 summaries/braunwarth-2026-01.md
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
?? docs/pilot-notes/braunwarth-2026-01.md
?? scripts
?? summaries/braunwarth-2026-01.md
```

**Agent**

I wrote both files, `docs/pilot-notes/braunwarth-2026-01.md` and `summaries/braunwarth-2026-01.md`, and changed nothing else. The summary is four sentences and 116 words.

The instructions pointed to `targets/dandisets.json` for the CatalystNeuro field, but this OSF dataset isn't listed there. Its entry is in `targets/osf.json`, where `catalystneuro` is empty, so the second paragraph doesn't open with the CatalystNeuro sentence.

`git status` also shows some untracked dotfiles and the `.idea`, `.vscode` and `scripts` folders. The author's report says these were already there before its run; I left them alone, and they shouldn't be committed.

**Notes subsection**

# braunwarth-2026, Braunwarth et al. 2026

Five claims reproduced on the dataset, five partially reproduced and eleven blocked, all eleven for missing data. Seven outcomes rest on an assumption, the final sample reconstructed from Table 1, as neither the paper nor the dataset names the excluded participants. The first verification round agreed with 20 of the 21 outcomes and gave `sample` as partially reproduced where the record had reproduced, as the counts of 26 and 23 hold only on a sample chosen to match them; the author took it, and changed the reason for the eleven EEG claims from `metadata_insufficient` to `data_missing`, as the verifier gave it. The second round agreed with all 21, and nothing was proposed after it, so there was no third round. It pins version 2026-11-06T15:26:42.128973. The paper, Braunwarth and Ferdinand, "Age differences in socio-emotional feedback processing during learning: an ERP study" (Frontiers in Aging Neuroscience), has 26 younger and 23 older adults learn to sort objects over four learning blocks with strong or weak emotional feedback (happy or disgusted faces, or the same faces morphed to 40% emotion), and reports accuracy and reaction time effects of age, feedback condition and learning block, a larger peak-to-peak FRN in older adults with no other effect, and larger P3b amplitudes in older adults with different topographies in the two groups. The claims were written from the version of record; the paper has no supplement and links no code, and ten details are left open (O1 to O10), among them the Bonferroni correction the Methods name though the printed p values are uncorrected, the ANOVA's sums of squares and how timeouts count in accuracy. The exact match to Table 1 is unique and drops younger 305 and older 357 and 370, besides 300, 359 and 367, which lack data; on it the cognitive tests, the Learning Block and Feedback Condition effects on accuracy, the within-group block steps and the age effect on reaction time reproduce, and the cognitive tests also do on all available participants. The three-way accuracy interaction is F = 4.20 against a tolerance of 4.63 to 5.65, strong feedback LB2 also differs by age (p = 0.044), LB3 to LB4 in reaction time is not significant (p = 0.067, paper 0.028), and Age x Feedback Condition in reaction time is F = 13.57, above its tolerance, so these four are partial. Round 1 found that the reconstruction was not tested for robustness, that the cognitive-test match was circular and that the reversed sex counts were only reported; in reply every behavioural claim after `cognitive-tests` was re-run on the 15 samples within 0.1 of Table 1, where `acc-age-by-block` gives not reproduced on 12, and a first-language check and an event-channel check of 301.eeg were added. Round 2 found sentences the outputs did not support, among them an rt-age F that no cell printed, the 23 German speakers the files give as 21, and an unquantified chance level, which were corrected. The author's run took about 21 minutes (02:06 to 02:27 UTC), and the notebook ran in about 25 s at first, with peak memory 0.3 GB, and about 3 minutes at the end. The OSF API returned HTTP 500 intermittently, which retries handled; nothing failed.

The 53 BrainVision `.eeg` files have no `.vhdr` header and no `.vmrk` marker file, so the channels cannot be named (FCz, Fz, Cz, Pz) and no feedback-locked epoch can be cut, which blocks every FRN and P3b claim (major); the values fit int16 over 64 channels at 500 Hz, and in 301.eeg, read whole, no channel stands in for the markers, matching at most 27 of the 720 object onsets at one offset, where the onsets of ten other participants give 24 to 28 and a positive control 716 to 718. The other 52 files were not checked for such a channel. The project does not record which participants form the final sample (major): the files hold 28 younger and 27 older participants, and taking every participant with data gives 27 and 25. The older adults' sex counts are reversed against Table 1, 14 male and 9 female in the files against 9 and 14, more likely swapped columns in the paper. The demographic questionnaire identifies participants by a typed code with errors: 300 and 357 have two rows each, codes 123, 168 and 999 belong to no participant, 368 and 375 have no row, and its 126 columns have no codebook. The E-Prime exports describe none of their columns, `fbvalence` is "positive" on every valid-feedback trial whatever the response, the condition values "emotional" and "neutral_scr" are not mapped to strong and weak feedback, and timeouts are coded as RT 0. The younger group's first languages differ from Table 1 by one participant (23 German and 1 Persian against 22 German and 2 Farsi). Five questions are put to the paper's authors: which participants were excluded and why, whether the older sex counts are reversed, whether timeouts were excluded from accuracy or counted as errors, whether Bonferroni applies, and which R function, sum-of-squares type and Greenhouse-Geisser rule gave the ANOVAs.

The author's points on the protocol: it does not say whether EEG without header or markers is blocked as `metadata_insufficient` or `data_missing`, and the first was used at first; it does not cover a sample rebuilt from the paper's own statistics, which makes the sample claim circular, and it was adopted as an assumption; it says a mismatch between data and paper is about the data, though here the files agree with each other and the paper is more likely wrong, and it was filed as `other` about the data; a criterion that defines only reproduced was read with the protocol's general meaning of partially reproduced; and in `acc-age-by-block` the criterion's instruction to judge the absence part at uncorrected p was followed though a Bonferroni reading could make it pass.

**Summary**

The behavioural findings largely hold up in this data, but the central ERP findings, a larger FRN and a larger P3b in older adults, could not be tested because the EEG files were deposited without their header and marker files. Accuracy rose over learning blocks and was higher after strong than weak emotional feedback, younger adults were more accurate and faster, and both groups responded faster after strong feedback, the older ones more so. Some interaction and follow-up statistics fell outside the paper's values, and the age difference after strong feedback was not confined to the first block. These results rest on a final sample rebuilt from Table 1, as the excluded participants are not named.

## End of run

16 turns, 1 minutes, $0.92 at API prices, result: success.
