# bierlich-2024 · recorder · run 50842997584

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/bierlich-2024/; python tools/readme_row.py bierlich-2024; wc -c attempts/bierlich-2024-01.yaml claims/bierlich-2024.yaml transcripts/bierlich-2024/*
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
| [OSF:cw7n4](https://osf.io/cw7n4/) | [Bierlich et al. 2024](https://doi.org/10.1002/hbm.70052) | 13 | 0 | 1 | 3 | [`bierlich-2024`](entries/bierlich-2024) |
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in docs/pilot-notes/adams-2017-01.md docs/pilot-notes/aimon-2019-01.md docs/pilot-notes/alasfour-2024-01.md docs/pilot-notes/allen-2026-01.md docs/pilot-notes/alonso-2020-01.md docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done; grep -n "^|" README.md | head -3; grep -n -i "cw7n4" -A12 targets/dandisets.json
```

```
<persisted-output>
Output too large (38.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/287321b5-d435-4093-bac4-53ba6b13d3d5/tool-results/b6kc8otm4.txt

Preview (first 2KB):
=== docs/pilot-notes/adams-2017-01.md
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
cd  cd transcripts/bierlich-2024; for f in author-report.md author-revise-1-report.md author-revise-2-report.md claims-check-report.md claims-report.md verifier-1-report.md verifier-2-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (30.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/287321b5-d435-4093-bac4-53ba6b13d3d5/tool-results/bh2bosiyj.txt

Preview (first 2KB):
=== author-report.md
The entry is done: one full run on the final files passed, and the handover package is built at `executed/bierlich-2024/handover/`. Of the 18 claims, 14 reproduced (3 of them rest on a stated assumption), 1 did not reproduce, and 3 are blocked because their data are not deposited.

## 1. Outcomes

| claim | outcome |
|---|---|
| sample-analysed | reproduced (26 autistic / 25 non-autistic; sex not deposited) |
| table1-groups-matched-age-iq | blocked, data_missing |
| table1-groups-differ-aq-adc | blocked, data_missing (ADC is deposited and matches the paper; AQ is not) |
| roi-ips-modulation | reproduced (10/10 clusters, sizes and peaks exact) |
| roi-ips-no-group-difference | reproduced |
| roi-task-nonautistic-greater | reproduced (3/3 clusters) |
| roi-task-no-autistic-greater | reproduced |
| wb-ips-modulation | reproduced (9/9 clusters) |
| wb-task-nonautistic-greater-mfg | reproduced (right MFG 189 voxels, p 0.043 to 0.049, close to the threshold) |
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/bierlich-2024-01.yaml
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/287321b5-d435-4093-bac4-53ba6b13d3d5/tool-results/b9bdoc5qx.txt

Preview (first 2KB):
schema_version: 3
id: bierlich-2024-01
datasets:
- archive: osf
  id: cw7n4
  version: "2026-11-05T08:54:19.121750"
  relation: primary
paper: doi:10.1002/hbm.70052
date: 2026-12-21
entry: bierlich-2024
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
[... 33 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/287321b5-d435-4093-bac4-53ba6b13d3d5/tool-results/b6kc8otm4.txt"
}
```

```
1	=== docs/pilot-notes/adams-2017-01.md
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
[... 531 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/287321b5-d435-4093-bac4-53ba6b13d3d5/tool-results/bh2bosiyj.txt"
}
```

```
1	=== author-report.md
2	The entry is done: one full run on the final files passed, and the handover package is built at `executed/bierlich-2024/handover/`. Of the 18 claims, 14 reproduced (3 of them rest on a stated assumption), 1 did not reproduce, and 3 are blocked because their data are not deposited.
3	
4	## 1. Outcomes
5	
6	| claim | outcome |
7	|---|---|
8	| sample-analysed | reproduced (26 autistic / 25 non-autistic; sex not deposited) |
9	| table1-groups-matched-age-iq | blocked, data_missing |
10	| table1-groups-differ-aq-adc | blocked, data_missing (ADC is deposited and matches the paper; AQ is not) |
11	| roi-ips-modulation | reproduced (10/10 clusters, sizes and peaks exact) |
12	| roi-ips-no-group-difference | reproduced |
13	| roi-task-nonautistic-greater | reproduced (3/3 clusters) |
14	| roi-task-no-autistic-greater | reproduced |
15	| wb-ips-modulation | reproduced (9/9 clusters) |
16	| wb-task-nonautistic-greater-mfg | reproduced (right MFG 189 voxels, p 0.043 to 0.049, close to the threshold) |
17	| wb-ips-no-group-difference | reproduced |
18	| task-effect-pooled | reproduced (5/5 clusters) |
19	| wb-no-association-with-produced-ips | reproduced (closest test p 0.054) |
20	| dyad-composition-no-effect | **not reproduced** (see below) |
[... 271 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/287321b5-d435-4093-bac4-53ba6b13d3d5/tool-results/b9bdoc5qx.txt"
}
```

```
1	schema_version: 3
2	id: bierlich-2024-01
3	datasets:
4	- archive: osf
5	  id: cw7n4
6	  version: "2026-11-05T08:54:19.121750"
7	  relation: primary
8	paper: doi:10.1002/hbm.70052
9	date: 2026-12-21
10	entry: bierlich-2024
11	provenance:
12	  kind: agent
13	  accountable:
14	    name: CatalystNeuro
15	  agent:
16	    harness: Claude Code
17	    model: claude-opus-5-5
18	    protocol: pilot-20
19	  runner:
20	    platform: GitHub Actions
[... 670 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i "cw7n4\|bierlich" -A12 targets/dandisets.json | head -40; head -5 README.md; grep -n "^| Dataset\|^| Data" README.md | head; sed -n 1,80p tools/readme_row.py
```

```
# Encore Science: the registry

Encore Science checks datasets against the papers they came from. This repository holds its public record, the Encore registry, served at <https://encorescience.org>. The protocol the checks follow, and the `encore` command that runs the same check on your own data, are in [encore-protocol](https://github.com/encorescience/encore-protocol). It is developed by [CatalystNeuro](https://www.catalystneuro.com).

Agents, and people, try to reproduce the key findings of papers from the open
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
[... 65 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "" targets/dandisets.json; grep -n -i "osf" targets/dandisets.json | head; sed -n 1,80p claims/bierlich-2024.yaml
```

```
10484
# Claims for Bierlich, Scheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank & Falter-Wagner
# (2024), Human Brain Mapping, "Neural Mechanisms of Social Interaction Perception: Observing
# Interpersonal Synchrony Modulates Action Observation Network Activation and Is Spared in Autism",
# doi:10.1002/hbm.70052, on OSF project cw7n4.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC11502411; main
# text, Methods, Table 1 and Table 2, figure legends) and the Supporting Information (Data S1,
# HBM-45-e70052-s001.docx, sections S1 to S8, including Tables S4.1, S7.1 and S8.1). No PDF page
# or figure was opened; no number below is read from a figure.
#
# Code read. The paper's scripts in the same OSF project (cw7n4), folder "Interpersonal synchrony
# modulates neuronal processing in the Action Observation Network and is spared in autism/Scripts",
# read on 2026-12-21 (OSF keeps no commit; files dated 2024-02-09 unless noted). Read: the
# fMRIanalysis and behav README files; subj-level/subj-settings_sync.fsf and
# subj-settings_dyad-type.fsf with 1a/1b_subj-level scripts; group-level/hyp (3b, 3c_ostt, 3c_uptt,
# 3d_uptt, sync.mat, sync.con, sync_pooled.mat, sync_pooled.con); group-level/exp/sync (4b, 4c_ostt,
# 4c_uptt); group-level/exp/dyad-type (5c_ostt, 5c_uptt); group-level/ctrl (6a, 6b, 6c);
[... 61 more lines not kept]
```

**Agent**

No `targets/dandisets.json` entry exists for OSF cw7n4, so the notes won't open with a CatalystNeuro sentence. Checking where each claim sits in the paper.

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
d=yaml.safe_load(open('claims/bierlich-2024.yaml'))
for c in d['claims']:
    print(c['id'], c.get('data'), '|', {k:c[k] for k in c if k in ('source','where','location','figure','section')}, '|', str(c.get('statement'))[:200])
E
```

```
sample-analysed dataset | {'source': 'Methods, Participants, paragraph 3'} | After exclusions the analysed sample is 26 autistic participants (9 female, 17 male) and 25 non-autistic participants (8 female, 17 male), 51 in all.
table1-groups-matched-age-iq dataset | {'source': 'Methods, Participants, paragraph 3; Table 1'} | The groups are matched for age and IQ. Age (35 against 34.8 years), nonverbal IQ (CFT-20-R, 111 against 120.08) and verbal IQ (MWT-B, 110.96 against 117.4) give log Bayes factors BF10 of -1.240, -0.20
table1-groups-differ-aq-adc dataset | {'source': 'Methods, Participants, paragraph 3; Table 1'} | The groups differ in autistic traits (AQ, 35.58 against 16.04) and motor coordination (ADC, 58.92 against 18), with log BF10 of 7.298 and 25.115.
roi-ips-modulation dataset | {'source': 'Results, ROI Analysis, paragraph 1; Figure 2; Table 2 (Interpersonal synchrony (IPS) modulation)'} | In the ROI analysis of the pooled sample, the IPS of the observed videos modulates activation in the lateral occipital temporal cortex (LOC, MTG), the IPL (SMG, AG), the frontal gyri (IFG, MFG, SFG), 
roi-ips-no-group-difference dataset | {'source': 'Results, ROI Analysis, paragraph 2'} | In the ROI analysis the IPS modulation of activation does not differ between autistic and non-autistic participants, in either direction.
roi-task-nonautistic-greater dataset | {'source': 'Results, ROI Analysis, paragraph 3; Figure 3; Table 2 (Non-autistic > autistic)'} | Regardless of IPS, non-autistic participants show more task activation than autistic participants in the ROI analysis, in three right-hemisphere clusters, MFG (174 voxels, t = 5.08 at 38, 22, 26), STG
roi-task-no-autistic-greater dataset | {'source': 'Figure 3 legend; Table 2 (Autistic > non-autistic)'} | In the ROI analysis no region shows more task activation in autistic than in non-autistic participants.
wb-ips-modulation dataset | {'source': 'Results, Whole Brain Analysis, paragraph 1; Figure 4; Supporting Informat
[... 10 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/bierlich-2024-01.md",
 "content": "# bierlich-2024, Bierlich et al. 2024\n\nThirteen claims reproduced on the dataset, one not reproduced and three\nblocked, all three for missing data; `wb-no-association-with-produced-ips`,\nwhich the claims file lists as data elsewhere (`data: elsewhere`), is counted\napart and reproduced, tested on the produced IPS that turned out to be in the\ncompanion study's folder of the same OSF project. No outcome rests on an\nassumption: the three ratings claims did at first, on fitting all 59\nparticipants of the ratings file, until the paper's deposited fitted model\n(`mod_full_IDint.rds`) showed 59 random intercepts. Both verification rounds\nagreed with all 18 outcomes, and nothing was proposed after the second, so\nthere was no third round. It pins the project as modified on\n2026-11-05T08:54:19.121750, every file at version 1. The paper, Bierlich,\nScheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank and\nFalter-Wagner, \"Neural Mechanisms of Social Interaction Perception: Observing\nInterpersonal Synchrony Modulates Action Observation Network Activation and\nIs Spared in Autism\" (Human Brain Mapping, doi:10.1002/hbm.70052), shows 26\nautistic and 25 non-autistic adults silent videos of conversing dyads in\nfMRI and reports that the interpersonal synchrony (IPS) of the videos\nmodulates activation in the action observation network without a group\ndifference, that non-autistic participants show more task activation, that\ndyad composition has no effect, and Bayesian models of the naturalness\nratings. The claims were written from the version of record and Data S1,\nwith the paper's scripts on OSF read for the cluster-forming threshold\n(t = 3.1), the contrasts and the masks. The dataset holds the subject-level\ncopes and masks, not the scans, and FSL randomise and TFCE were\nreimplemented in Python; the recomputed group t maps equal all 17 deposited\nones to within 1e-6, and cluster by cluster the corrected p agree with the\ndeposited maps within 0.008 below p 0.1, each on the same side of 0.05. All\nten Table 2 clusters are found with the reported sizes and peaks, the nine\nof Table S7.1 and the five of Table S8.1 likewise, the three ROI clusters\nwhere non-autistic participants have more task activation, and the single\nwhole-brain right MFG cluster (189 voxels, p 0.043 to 0.049 over the five\nseeds, close to the threshold); no group difference in IPS modulation\nappears in either analysis, and no reading of the produced-IPS association\ngives a cluster. TFCE gives one cluster of 38018 voxels with maximum 6.29,\nas Table S4.1 reports. The ratings estimates reproduce on the 59\nparticipants (IPS 0.2585, P 0.767) and not on the 51 of the fMRI analysis.\n`dyad-composition-no-effect` is not reproduced: under cluster mass, the test\nthe Methods and the criterion name, the pooled mixed > non-autistic test has\na 535-voxel cluster at 54, -24, -2 (p 0.010 to 0.012 over five seeds), while\nunder TFCE, which the paper's dyad scripts use, there is none (p 0.072, as in\nthe deposited output). Age, IQ, AQ and the structural comparison are blocked.\nRound 1 found that the claim's not reproduced outcome follows from the claims\nfile preferring the Methods to the code, that the corrected p were never\nchecked against the deposited maps, and that the 59-participant ratings\nreading rested on a model file not read; in reply the deposited model was\nread and `assumed` removed, check cells compare the corrected p with the\ndeposited maps, every IPS column runs under the five seeds, and whether to\njudge the dyad claim on TFCE went to a reader in `questions/bierlich-2024.yaml`.\nRound 2 found sentences the outputs did not support, among them run times,\na mask size and the claim that every t map had been compared, which were\ncorrected; it also noted that the produced IPS is in the dataset, which went\nto a reader as a second question. On the re-run the NUTS ratings fits moved\nin the third decimal, within tolerance, as they are not bitwise reproducible\nacross machines. The final run took 52 min (9, 19, 13 and 11 min for the four\nnotebooks), with peak memory about 2 GB; early development runs failed on\nOSF rate limits (429), fixed with retries, and a typo found after the first\nfull entry run forced a second.\n\nNo demographic, questionnaire or structural per-participant data are\ndeposited: age, sex, CFT-20-R, MWT-B and AQ, and the regional grey and white\nmatter values, are absent, so Table 1 and the structural comparison cannot be\ntested (minor); the project holds only the group summary tables of the\nstructural test, and the ADC, deposited in the companion study's folder,\ngives the paper's means of 58.92 and 18.00. The Methods say the group\nanalyses used cluster mass, but the dyad-composition scripts use TFCE, and\nthe two give different answers for the pooled mixed > non-autistic test. The\nratings file holds 59 participants, the 51 analysed and the 8 the paper\nexcluded (IDs 7, 23, 25, 26, 28, 29, 35, 40), the ratings script and the\ndeposited model use all of them, and the paper reports a single sample of 51\nwithout saying so. The whole-brain two-group tests pass randomise a 4D file of\nthe 51 subject masks, but the deposited outputs cover only the first\nsubject's (sub-04's) mask, 227942 voxels, restricted to voxels non-zero in any\nsubject, 225763 voxels; the intersection of all masks has 183902 voxels, and\nthe results do not change with it. The produced IPS is deposited only in the\ncompanion study's folder (`data-for-analysis.csv`), with no pointer from the\npaper's folder and no description of its columns, the meaning of the _h and\n_m suffixes given only by comments in `conv_brms.R` (minor). In the paper,\nTable S8.1 prints the left IFG pars triangularis peak as 17, 76, 49, its voxel\nindex on the 2 mm grid, which is -56, 26, 26 in MNI coordinates, and the\nResults close \"All modulations were present in both hemispheres\" though the\nsuperior temporal cluster is in the right hemisphere only. One question is\nput to the paper's authors: which produced IPS value (`sync_head_h` or\n`sync_head_m`) and which design the association analysis used.\n\nThe author's points on the protocol: a notebook cannot be re-run after its\nconclusions are written without re-running the whole entry, costly at about\n50 minutes, so the analysis was run outside the entry first and the entry run\nonce against it; the five-seed rule multiplies the cost of permutation tests\nby five, so it was applied to every main test and only the claim's seed to\nthe variants; a `data: elsewhere` claim whose data turn out to be in the\ndataset has no defined handling, and the file was listed under `inputs`; the\nOSF guide does not mention 429 Too Many Requests; and a claim that leaves the\ninput variable and design open, with every reading agreeing, was recorded as a\n`methods_unavailable` question with no assumption.\n"
}
```

```
File created successfully at: docs/pilot-notes/bierlich-2024-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/bierlich-2024-01.md",
 "content": "Most of the paper's main findings hold up in this data. Observed interpersonal synchrony modulates activity in the action observation network, this modulation does not differ between autistic and non-autistic adults, and non-autistic adults show more task activation. The naturalness ratings results also match, on all 59 participants that the authors' own deposited model uses. The reported absence of a dyad composition effect did not reproduce: under the cluster-mass test the Methods name, a 535-voxel right temporal cluster appears, while the TFCE test of the paper's scripts finds none. Group matching on age, IQ and autistic traits and the structural comparison could not be tested, as those data are not deposited.\n"
}
```

```
File created successfully at: summaries/bierlich-2024-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/bierlich-2024-01.md; grep -n -i "—\|rather\|\*\*" docs/pilot-notes/bierlich-2024-01.md summaries/bierlich-2024-01.md; git status --short
```

```
111 summaries/bierlich-2024-01.md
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
?? docs/pilot-notes/bierlich-2024-01.md
?? scripts
?? summaries/bierlich-2024-01.md
```

**Agent**

I wrote both files. The summary is 111 words, and neither file has an em dash, "rather" or bold text. The notes skip the CatalystNeuro opening: `targets/dandisets.json` has no entry for OSF cw7n4, so it has no `catalystneuro` field to report. The repo also has untracked files I didn't create (`.bashrc`, `.idea`, `scripts/` and others); the author's report saw them too, and I left them alone. Nothing is committed.

**`docs/pilot-notes/bierlich-2024-01.md`**

# bierlich-2024, Bierlich et al. 2024

Thirteen claims reproduced on the dataset, one not reproduced and three blocked, all three for missing data; `wb-no-association-with-produced-ips`, which the claims file lists as data elsewhere (`data: elsewhere`), is counted apart and reproduced, tested on the produced IPS that turned out to be in the companion study's folder of the same OSF project. No outcome rests on an assumption: the three ratings claims did at first, on fitting all 59 participants of the ratings file, until the paper's deposited fitted model (`mod_full_IDint.rds`) showed 59 random intercepts. Both verification rounds agreed with all 18 outcomes, and nothing was proposed after the second, so there was no third round. It pins the project as modified on 2026-11-05T08:54:19.121750, every file at version 1. The paper, Bierlich, Scheel, Traiger, Keeser, Tepest, Georgescu, Koehler, Plank and Falter-Wagner, "Neural Mechanisms of Social Interaction Perception: Observing Interpersonal Synchrony Modulates Action Observation Network Activation and Is Spared in Autism" (Human Brain Mapping, doi:10.1002/hbm.70052), shows 26 autistic and 25 non-autistic adults silent videos of conversing dyads in fMRI and reports that the interpersonal synchrony (IPS) of the videos modulates activation in the action observation network without a group difference, that non-autistic participants show more task activation, that dyad composition has no effect, and Bayesian models of the naturalness ratings. The claims were written from the version of record and Data S1, with the paper's scripts on OSF read for the cluster-forming threshold (t = 3.1), the contrasts and the masks. The dataset holds the subject-level copes and masks, not the scans, and FSL randomise and TFCE were reimplemented in Python; the recomputed group t maps equal all 17 deposited ones to within 1e-6, and cluster by cluster the corrected p agree with the deposited maps within 0.008 below p 0.1, each on the same side of 0.05. All ten Table 2 clusters are found with the reported sizes and peaks, the nine of Table S7.1 and the five of Table S8.1 likewise, the three ROI clusters where non-autistic participants have more task activation, and the single whole-brain right MFG cluster (189 voxels, p 0.043 to 0.049 over the five seeds, close to the threshold); no group difference in IPS modulation appears in either analysis, and no reading of the produced-IPS association gives a cluster. TFCE gives one cluster of 38018 voxels with maximum 6.29, as Table S4.1 reports. The ratings estimates reproduce on the 59 participants (IPS 0.2585, P 0.767) and not on the 51 of the fMRI analysis. `dyad-composition-no-effect` is not reproduced: under cluster mass, the test the Methods and the criterion name, the pooled mixed > non-autistic test has a 535-voxel cluster at 54, -24, -2 (p 0.010 to 0.012 over five seeds), while under TFCE, which the paper's dyad scripts use, there is none (p 0.072, as in the deposited output). Age, IQ, AQ and the structural comparison are blocked. Round 1 found that the claim's not reproduced outcome follows from the claims file preferring the Methods to the code, that the corrected p were never checked against the deposited maps, and that the 59-participant ratings reading rested on a model file not read; in reply the deposited model was read and `assumed` removed, check cells compare the corrected p with the deposited maps, every IPS column runs under the five seeds, and whether to judge the dyad claim on TFCE went to a reader in `questions/bierlich-2024.yaml`. Round 2 found sentences the outputs did not support, among them run times, a mask size and the claim that every t map had been compared, which were corrected; it also noted that the produced IPS is in the dataset, which went to a reader as a second question. On the re-run the NUTS ratings fits moved in the third decimal, within tolerance, as they are not bitwise reproducible across machines. The final run took 52 min (9, 19, 13 and 11 min for the four notebooks), with peak memory about 2 GB; early development runs failed on OSF rate limits (429), fixed with retries, and a typo found after the first full entry run forced a second.

No demographic, questionnaire or structural per-participant data are deposited: age, sex, CFT-20-R, MWT-B and AQ, and the regional grey and white matter values, are absent, so Table 1 and the structural comparison cannot be tested (minor); the project holds only the group summary tables of the structural test, and the ADC, deposited in the companion study's folder, gives the paper's means of 58.92 and 18.00. The Methods say the group analyses used cluster mass, but the dyad-composition scripts use TFCE, and the two give different answers for the pooled mixed > non-autistic test. The ratings file holds 59 participants, the 51 analysed and the 8 the paper excluded (IDs 7, 23, 25, 26, 28, 29, 35, 40), the ratings script and the deposited model use all of them, and the paper reports a single sample of 51 without saying so. The whole-brain two-group tests pass randomise a 4D file of the 51 subject masks, but the deposited outputs cover only the first subject's (sub-04's) mask, 227942 voxels, restricted to voxels non-zero in any subject, 225763 voxels; the intersection of all masks has 183902 voxels, and the results do not change with it. The produced IPS is deposited only in the companion study's folder (`data-for-analysis.csv`), with no pointer from the paper's folder and no description of its columns, the meaning of the _h and _m suffixes given only by comments in `conv_brms.R` (minor). In the paper, Table S8.1 prints the left IFG pars triangularis peak as 17, 76, 49, its voxel index on the 2 mm grid, which is -56, 26, 26 in MNI coordinates, and the Results close "All modulations were present in both hemispheres" though the superior temporal cluster is in the right hemisphere only. One question is put to the paper's authors: which produced IPS value (`sync_head_h` or `sync_head_m`) and which design the association analysis used.

The author's points on the protocol: a notebook cannot be re-run after its conclusions are written without re-running the whole entry, costly at about 50 minutes, so the analysis was run outside the entry first and the entry run once against it; the five-seed rule multiplies the cost of permutation tests by five, so it was applied to every main test and only the claim's seed to the variants; a `data: elsewhere` claim whose data turn out to be in the dataset has no defined handling, and the file was listed under `inputs`; the OSF guide does not mention 429 Too Many Requests; and a claim that leaves the input variable and design open, with every reading agreeing, was recorded as a `methods_unavailable` question with no assumption.

**`summaries/bierlich-2024-01.md`**

Most of the paper's main findings hold up in this data. Observed interpersonal synchrony modulates activity in the action observation network, this modulation does not differ between autistic and non-autistic adults, and non-autistic adults show more task activation. The naturalness ratings results also match, on all 59 participants that the authors' own deposited model uses. The reported absence of a dyad composition effect did not reproduce: under the cluster-mass test the Methods name, a 535-voxel right temporal cluster appears, while the TFCE test of the paper's scripts finds none. Group matching on age, IQ and autistic traits and the structural comparison could not be tested, as those data are not deposited.

## End of run

14 turns, 1 minutes, $0.88 at API prices, result: success.
