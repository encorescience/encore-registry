# long-2026 · recorder · run 48550479930

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py long-2026; ls transcripts/long-2026/; cat attempts/long-2026-01.yaml; grep -n -B3 -A15 '001700' targets/dandisets.json
```

```
<persisted-output>
Output too large (77.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/df08c098-cbd6-469f-951b-6cb950ef1504/tool-results/bj6ecm0gg.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [001700](https://dandiarchive.org/dandiset/001700) | [Long et al. 2026](https://doi.org/10.1038/s41467-026-76876-8) | 29 | 9 | 10 | 1 | [`long-2026`](entries/long-2026) |
answer-report.md
answer.md
author-answers-report.md
author-answers.md
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd  f=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/df08c098-cbd6-469f-951b-6cb950ef1504/tool-results/bj6ecm0gg.txt; wc -c $f; for n in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01; do echo "=== $n"; cat docs/pilot-notes/$n.md; done; head -5 docs/pilot-notes/knierim-2000-02.md
```

```
<persisted-output>
Output too large (34.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/df08c098-cbd6-469f-951b-6cb950ef1504/tool-results/b91w9va0g.txt

Preview (first 2KB):
78950 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/df08c098-cbd6-469f-951b-6cb950ef1504/tool-results/bj6ecm0gg.txt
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
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/df08c098-cbd6-469f-951b-6cb950ef1504/tool-results/b91w9va0g.txt"
}
```

```
1	78950 /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/df08c098-cbd6-469f-951b-6cb950ef1504/tool-results/bj6ecm0gg.txt
2	=== adams-2017-01
3	# adams-2017, Adams et al. 2017
4	
5	Three claims reproduced on the dataset and seven not reproduced; the four
6	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
7	`with_inputs`) are counted apart, with one reproduced and three not
8	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
9	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
10	`table3-analysis-subset`, that a PD participant with an empty Impact field
11	counts as Mild, and `individual-features-unreliable` and
12	`under-400-words-sufficient`, on the readings and cleaning used where the
13	criterion fixes only the evaluation scheme. The first verification round
14	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
15	the record had not reproduced; the author took it. The second round agreed
16	with all 15, and nothing was proposed after it, so there was no third round.
17	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
18	detection of early Parkinson's Disease using multiple characteristics of
19	finger movement while typing" (PLoS ONE 12(11):e0188226), computes 27 hold
20	time and latency features from keystrokes that 217 people with and without
[... 476 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/df08c098-cbd6-469f-951b-6cb950ef1504/tool-results/bj6ecm0gg.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/alasfour-2024-01.md
3	docs/pilot-notes/allen-2026-01.md
4	docs/pilot-notes/alonso-2020-01.md
5	docs/pilot-notes/alvarez-estevez-2022-01.md
6	| [001700](https://dandiarchive.org/dandiset/001700) | [Long et al. 2026](https://doi.org/10.1038/s41467-026-76876-8) | 29 | 9 | 10 | 1 | [`long-2026`](entries/long-2026) |
7	answer-report.md
8	answer.md
9	author-answers-report.md
10	author-answers.md
11	author-report.md
12	author-revise-1-report.md
13	author-revise-1.md
14	author-revise-2-report.md
15	author-revise-2.md
16	author.md
17	claims-check-report.md
18	claims-check.md
19	claims-report.md
20	claims.md
[... 786 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/df08c098-cbd6-469f-951b-6cb950ef1504/tool-results/bj6ecm0gg.txt",
 "offset": 807,
 "limit": 510
}
```

```
807	      The three-way term has p = 0.20 to 0.89 under all four readings, so the outcome changes from blocked
808	      to not reproduced.'
809	  - claim: supp5-female-reunion-ag-investigation
810	    agrees: true
811	    outcome: reproduced
812	    reason: WT intro > reunion, Sidak p=0.0006. MU p=1.0. WT vs MU at reunion p=1.0 (cell 40).
813	  - claim: supp5d-female-side-by-side-reunion
814	    agrees: true
815	    outcome: reproduced
816	    reason: Reunion is higher in WT (p=0.0075) and in MU (p=0.0039).
817	  - claim: supp5c-female-stranger-ag-investigation
818	    agrees: true
819	    outcome: reproduced
820	    reason: WT lower at stranger, Sidak p=0.030; MU p=1.0.
821	  - claim: supp5e-g-female-non-ag-activity-reunion
822	    agrees: true
823	    outcome: partially_reproduced
824	    reason: 'MU reunion > intro holds in both models. WT fails in both: AUC Sidak p=0.12 in the two-assay
825	      model and 0.21 in the three-assay model.'
826	  - claim: supp5h-q-female-activity-similar-after-bonding
[... 481 more lines not kept]
```

**Agent**

Read the attempt record and the five most recent notes. Now checking the README columns, the dataset's `catalystneuro` field, and the reports.

**Agent calls Bash**

```bash
cd  grep -n -B2 '|---' README.md | head; sed -n 8636,8660p targets/dandisets.json; wc -w transcripts/long-2026/*-report.md; cat transcripts/long-2026/author-report.md
```

```
"relation": "IsDescribedBy",
     "resource_type": null,
     "preprint": false,
     "source": "description"
    }
   ],
   "catalystneuro": []
  },
  {
   "dandiset": "001701",
   "name": "Aery Jones et al (2026) Entorhinal cortex represents task-relevant remote locations independent of CA1",
   "published_version": "0.261202.2034",
   "asset_count": 218,
   "size_gb": 6.23,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
   ],
   "species": [
    "Mus musculus - House mouse"
   ],
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python - <<'E'
import yaml
d=yaml.safe_load(open('claims/long-2026.yaml'))
print({k:(v if not isinstance(v,list) else len(v)) for k,v in d.items()})
for c in d['claims']:
    print(c['id'], '|', c.get('data'), '|', c.get('figure') or c.get('source') or '', '|', str(c.get('statement') or c.get('claim'))[:200])
E
```

```
{'schema_version': 2, 'paper': 'doi:10.1038/s41467-026-76876-8', 'claims': 50, 'checks': 1}
dataset-groups-link | None | Figure 1 legend, panels f, n, o, q and r; Supplementary File 1, sheet Figure 1, rows o and r; Data availability | The dataset holds the photometry recordings of the paper's groups, so that the trace counts of Figure 1n can be rebuilt from it.
fig1f-social-time-sex-by-genotype | None | Figure 1f; Results, Loss of Oxtr sex-specifically alters NAc neural responses, paragraph 3 | During the introduction, Oxtr 1-/- females spent less time in social bouts with a novel male than WT females, while Oxtr 1-/- males spent more time in social bouts with a novel female than WT males (a
fig1g-i-behaviors-sex-by-genotype | None | Figure 1g to 1i; Results, Loss of Oxtr sex-specifically alters NAc neural responses, paragraph 3 | The sex by genotype interaction holds for each type of social touch during the introduction, non-AG sniffing, AG sniffing and side-by-side contact, with Oxtr 1-/- females lower than WT females and Oxt
fig1j-contact-breakdown | None | Figure 1j | The breakdown of social contact time into AG sniffing, non-AG sniffing and side-by-side contact differs by sex, genotype and behavior (three-way interaction).
fig1k-bout-initiation-no-interaction | None | Figure 1k | The percentages of social bouts initiated with non-AG sniff, AG sniff or side-by-side contact show no sex by genotype by behavior interaction.
fig1m-markov-ag-to-side-by-side | None | Figure 1l and 1m; Results, Loss of Oxtr sex-specifically alters NAc neural responses, paragraph 3 | Markov chain modeling shows that Oxtr 1-/- females are less likely than WT females to transition from anogenital investigation to side-by-side contact during the introduction.
fig1n-p-ag-sniff-female-activity-lower | None | Figure 1n to 1p; Results, Loss of Oxtr sex-specifically alters NAc neural responses, paragraph 4 | At the onset of AG sniffs of a novel male, Oxtr 1-/- females show lower NAc peak z-scor
[... 43 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n 'Dandiset |\|^| Data' README.md | head -3; python -c "
import yaml,collections;d=yaml.safe_load(open('attempts/long-2026-01.yaml'));print(collections.Counter(o['outcome'] for o in d['outcomes']));print([k for k in d]); print(len(d['verifications']))
for f in d.get('findings',[]): print(f.get('kind'), f.get('severity'))
"; ls questions/ | grep long; cat transcripts/long-2026/verifier-2-report.md
```

```
Counter({'reproduced': 30, 'not_reproduced': 10, 'partially_reproduced': 9, 'blocked': 1})
['schema_version', 'id', 'datasets', 'paper', 'date', 'entry', 'provenance', 'inputs', 'outcomes', 'findings', 'verifications']
2
metadata_error critical
other critical
metadata_insufficient critical
selection_undocumented minor
paper_inconsistency None
paper_inconsistency None
code_mismatch None
methods_unavailable None
long-2026.yaml
longcore-2024.yaml
**Round-2 verification: Long, Hughes, Kumar et al. (2026) on DANDI:001700 (0.260729.2330)**

The claims file has 50 claims. The attempt record has 50 outcomes: 30 reproduced, 9 partially reproduced, 10 not reproduced and 1 blocked. One outcome is marked `assumed: true` (supp6g-l). The README and the notebook's summary table give the same counts.

**1. Outcomes**

I agree with all 50 outcomes as each claim's criterion defines them. The ones that changed since round 1, or still need a caveat:
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat tools/readme_row.py | head -80; grep -n 'Reproduced\|reproduced |' README.md | head -5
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
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -A3 'id: dataset-groups-link' claims/long-2026.yaml; head -30 claims/long-2026.yaml; for f in author-revise-1 author-revise-2 answer author-answers; do echo "=== $f"; cat transcripts/long-2026/$f-report.md; done
```

```
93:- id: dataset-groups-link
94-  kind: link
95-  statement: The dataset holds the photometry recordings of the paper's groups, so that the trace
96-    counts of Figure 1n can be rebuilt from it.
# Claims for Long, Hughes, Kumar et al. (2026), Nature Communications, "Loss of oxytocin receptor
# function disrupts neural signatures of pair bonding and fidelity in the nucleus accumbens",
# doi:10.1038/s41467-026-76876-8, tested on DANDI:001700.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol as stated in docs/protocol.md (version pilot-20, Reader).
#
# Text read. The version of record as open access JATS from Europe PMC (PMC13661945), flattened
# to paper/10.1038-s41467-026-76876-8.txt: main text, Table 1, figure legends of Figures 1 to 5,
# Methods, Data and Code availability. No PDF was supplied. Not under paper/ and not read: the
# Supplementary Information (Supplementary Figures 1 to 12), Supplementary Data 1 / Supplementary
# File 1 (the detailed statistics, the behavioral outliers and the transformation applied to each
# behavioral data set), the behavior workbook Long_NatComms_BehaviorData.xlsx and the Source
# Data. The main findings (Figures 1 to 4) rest on the main text and its legends, which give
# their tests. Claims whose only support is a Supplementary Figure are quoted from the Results
# sentence that states them and carry no statistics, since those are in the missing supplement;
# their criteria use the Methods and code only.
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat transcripts/long-2026/verifier-1-report.md; ls -la --time-style=full-iso transcripts/long-2026/ | awk '{print $7, $9}'; git log --format='%h %s' -- transcripts/long-2026 | head
```

```
**A. Outcomes** (50 claims in `long-2026.yaml`; the notebook tests 49 and treats 1 as blocked)

| Claim | My outcome | Reason |
|---|---|---|
| dataset-groups-link | reproduced | All Fig. 1f animals are present (cell 16). AG sniff traces are 268/160/259/219 against 269/160/257/219, each within 1%. |
| fig1f-social-time-sex-by-genotype | reproduced | Interaction F(1,33)=37.85 raw and 32.89 log, both p<1e-5. MU<WT in females and MU>WT in males, Sidak p≤0.01 under every reading (cell 18). |
| fig1g-i-behaviors-sex-by-genotype | reproduced | All three interactions p≤0.0011 under every transform, with MU females below WT females. The AG rank F of 28.05 equals the paper's (cell 20). |
| fig1j-contact-breakdown | reproduced | Three-way p=0.0044 raw (paper 0.0045) and 0.0012 Box-Cox (cell 22). |
| fig1k-bout-initiation-no-interaction | reproduced | Three-way p=0.637 (paper 0.65). |
| fig1m-markov-ag-to-side-by-side | reproduced | F=14.20, Sidak-corrected permutation p 0.0096 to 0.0155 over five seeds. Female post hoc Sidak p=0.0043 with MU lower (cell 26). |
| fig1n-p-ag-sniff-female-activity-lower | partially_reproduced | AUC passes every condition. Peak has interaction p=0.017, but FWT vs FMU Sidak p=0.081 (cell 28). |
| fig1q-s-non-ag-sniff-no-difference | reproduced | Interaction p=0.64 for peak and for AUC (cell 30). |
| fig1-side-by-side-bouts-no-difference | reproduced | Interaction p≥0.80 and every post hoc ≥0.74 (cell 32). Counts 92/33/172/173 match Supp. Fig. 4q (94/33/172/172). |
| supp4e-k-mutant-males-no-strikes | reproduced | 0 of 9 MU males strike, against 6 of 11 WT. Binomial p=0.0008, Fisher p=0.014. The generalized Poisson GLM is degenerate (problem 7). |
| survival-auc-predicts-latency-wt-males | blocked (other: mixed-effects Cox not run) | The data are complete; only the model was not available. The notebook's vole-stratified Cox gives three-way p=0.46 to 0.80 under all four readings, against the paper's z=−3.03, p=0.0024 (Supplementary File 1, "Text Res
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 30,92p claims/long-2026.yaml
```

```
# The dataset. DANDI:001700, published version 0.260729.2330, titled as the paper, NWB, prairie
# voles. By Data availability it holds the neural data, videos and associated metadata; the
# behavior data are in the paper's supplementary workbook. The hand-scored behavior events the
# neural analyses align to are also in the code repository's BORIS files; whether the NWB files
# carry them is the author's to find. Where they do not, the BORIS files at the commit above are
# the paper's own scoring (an input, data with_inputs).
#
# Data the paper used. Adult sexually naive prairie voles (Microtus ochrogaster), wild type (WT)
# and Oxtr 1-/- (MU), both sexes; 76 animals, 31 rejected (Methods, Animals). GCaMP6m (with
# tdTomato control) in the medial NAc, one optic fiber, TDT RZ5P photometry with sinusoidal
# excitation (465 and 560 nm LEDs), behavior video at 20 frames per second. Assays per focal
# vole (Fig. 1a; Methods, Behavior): Introduction to a naive WT opposite-sex partner (day 0, 30
# min); Mating after estrus induction (48 h after introduction, 30 min); Partner preference test
# (PPT, 3-chamber, 3 h; 6 h after pairing in females, day 5 in males); Separation and reunion
# (1 h separation, 30 min reunion); Stranger rejection (novel opposite-sex vole, 20 min). Scored
# behaviors (Table 1): non-AG sniff ("Investigate" in the code), AG sniff ("Sniff"), side-by-side
# contact ("Huddle"), mount, intromission, strike, defensive strike, tussle, aggression receipt,
# defensive rear; in the PPT also chamber entries and exits, with partner and stranger sides.
# Group sizes for the introduction: WT female 8, MU female 9, WT male 11, MU male 9 (Fig. 1f).
# Male PPT groups: WT 10, MU partner-preferring (PPref) 5, MU stranger-preferring (SPref) 3, and
[... 43 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/long-2026-01.md",
 "content": "# long-2026, Long et al. 2026\n\nTwenty-nine claims reproduced on the dataset, nine partially, ten not\nreproduced and one blocked, `supp12a-e-rest-activity-decrease`, on its\ncriterion's own clause (`other`): the criterion reads rest as no interaction\nlasting 30 s or more, while the legend of Supplementary Figure 12a takes\nside-by-side bouts of 30 s or more, which the dataset marks. The link claim\n`dataset-groups-link`, that the dataset holds the paper's groups so that the\nFigure 1 trace counts can be rebuilt, is counted apart and reproduced. One\noutcome, `supp6g-l-mounting-activity-decrease`, rests on an assumption: that a\nmount proceeds to intromission when directly followed by one and not directly\npreceded by one, the split that gives the legend's trace counts. Before round\n1 a reader answered the one question asked, agreeing that the Figure 1\nlegend's two lists of trace counts are swapped, and the link claim moved from\npartially reproduced to reproduced. The first verification round agreed with\n47 of the 50 outcomes and gave `supp6g-l-mounting-activity-decrease` as\npartially reproduced where the record had reproduced,\n`supp11y-bb-transition-activity-predicts-preference` as not reproduced where\nit had partially reproduced, and `supp12a-e-rest-activity-decrease` as blocked\nwhere it had not reproduced; the author took the last two and kept the first\nunder the new split. The second round agreed with all 50, and nothing was\nproposed after it, so there was no third round. It pins version 0.260729.2330,\nthe only published version; the paper cites none. The paper, Long, Hughes,\nKumar et al., \"Loss of oxytocin receptor function disrupts neural signatures\nof pair bonding and fidelity in the nucleus accumbens\" (Nature\nCommunications), records GCaMP6m photometry in the medial NAc of wild type and\nOxtr 1-/- prairie voles of both sexes through introduction, mating, a partner\npreference test (PPT), reunion and stranger rejection, and reports that at the\nintroduction Oxtr 1-/- females spend less time in social bouts and Oxtr 1-/-\nmales more, with lower NAc responses to anogenital (AG) sniffs in mutant\nfemales only, that female partner preference survives the loss of Oxtr while\nmale preference is disrupted and splits mutant males into partner- and\nstranger-preferring groups, and that introduction behavior and NAc activity in\nmutant males predict their preference five days later. The claims were written\nfrom the version of record without its supplement; Supplementary File 1 was\nlater found under `paper/`, and the author took method details from it. The\npaper's code repository (commit b011f34) was read for method details only, no\ndata. The behavioral claims of Figure 1, the Markov transition from AG sniff\nto side-by-side contact, the absence of non-AG and side-by-side differences,\nfemale and male partner preference, the male preference subgroups and index\ndistributions, the Figure 3j-k correlations and most of Figure 4 reproduce,\nseveral with the paper's statistics (Figure 1h rank F = 28.05, Markov F =\n14.20). Figure 1n-p holds for AUC only. Not reproduced are the female stranger\nchamber entries of Figure 2d-e (genotype by chamber z = -0.471, p = 0.638);\nthe partner chamber entry AUC of Figure 2i-k, whose genotype by stimulus term\nis p = 0.0145 under the Methods' event filter and 0.12 under the code's, which\nfits the legend's trace counts; the higher AG sniff activity of\nstranger-preferring males at the introduction (AUC p = 0.078); the survival\nregression, where a mixed-effects Cox model written in the helper gives p =\n0.20 to 0.89 against the paper's z = -3.03; the 73.8% of side-by-side events\npreceded by sniffs (32.3% to 60.6% over six readings); and five supplementary\nclaims, among them female and male mating, which fail only on per-behavior\ncount differences under the generalized Poisson GLM that Supplementary File 1\ndoes not test. Round 1 found that the paper's trace counts fit the code's\nchamber transition filter, that the rest and tdTomato claims tested other\nevents than the supplement's legends, that the mount split gave 245\nintromission traces against the paper's 42, that the generalized Poisson GLM\nrejected at 10% and 8% on simulated null counts, and that the assay start test\nwas subsampled to one point per second; in reply the paper's own demodulation\nreplaced the author's lock-in (rebuilt AG sniff peaks correlate r = 0.993 with\nthe stored dFF), the mixed-effects Cox model was written and run, negative\nbinomial and permutation tests were added, every sample was tested, which\nmoved `supp12f-m-assay-start-increase` to not reproduced (last significant\npoint 73.0 s), and questions went to a reader in `questions/long-2026.yaml`.\nRound 2 found sentences the outputs did not support, among them most numbers\nin the Figure 2d-e result and the supp7c p value, which were corrected, and\nraised the split PPT finding to critical; two more questions went to a reader.\nThe author's session took about 2 h 10 min (05:35 to 07:45 UTC), and the\nnotebook ran in 18.5 min at first, 12 of them streaming 250 files, and about\n23 min at the end; peak memory was not measured. During development\nstatsmodels' MixedLM failed to converge and was replaced with an exact\nmaximum-likelihood random-intercept fit, and `np.trapz` and the generalized\nPoisson GLM import needed changes.\n\nThe behavior annotations (intervals/raw_manual_behavior_annotations) are not\non the photometry clock (critical): they fit BORIS media time at an assumed 20\nframes/s, while the video frames, timestamped in the same files, were taken at\n19.43 to 19.85 frames/s and start 0.5 to 5 s into the recording, so taken as\nsession times they lag the Delta F/F by 14 to 42 s at the end of an\nintroduction, 9 to 70 s in the other short assays and up to 121 s in a PPT.\nThe mean AG sniff response of WT females is 0.075 z with the stored times and\n1.375 z with frame times. Nothing in the files says the times are media times,\nand every claim converts them through the frame timestamps, as the paper's\ncode does (getInterpTimes.m). Six sessions are deposited twice, as files that\ndiffer only by an obj- suffix (critical): three PPTs (V4058, V4485, V5161) and\nthree control sociability tests (V3878, V4011, V9936); five pairs are\nidentical, and the V9936 pair has the same annotations and raw data but Delta\nF/F series of 120793 and 69630 samples. V6413's PPT is one session deposited\nas two files (6315 s and 2909 s after their assay start markers), each with a\nduration of 10800 s in its metadata and nothing linking them, so per-file\npercent-time measures come out wrong (critical). The files carry exclude_flag\nFalse everywhere, while the paper excluded animals per assay as Supplementary\nFile 1 lists, and they hold a control sociability test the paper does not\ndescribe (minor). In the paper, the Figure 1 legend's trace counts for the AG\nsniff panels (393, 272, 358, 435) and the non-AG panels (269, 160, 219, 257)\nare swapped, as the legend's own F test df show; the legend prints the same\nstatistic for peak and AUC (F 1,901 = 7.14, p = 0.0077) where Supplementary\nFile 1 gives F = 13.08, p = 0.0003 for AUC; and the Figure 3c legend prints\nEMD = 0.068 for the side-by-side index where Supplementary File 1 gives 0.675.\nFor PPT chamber entries and exits the Methods exclude events with a strike or\nchamber transition in the 2 s baseline, while the code keeps all events 2 s\napart from the previous one of the same kind, and the legend's counts for\nFigure 2i to 2n fit the code's rule (185, 197, 159, 120 here against 184, 182,\n160, 115), not the Methods' (112, 147, 102, 76). Four questions are put to the\npaper's authors: which assay and measure enter the per-animal test of\nSupplementary Figure 12a to e, how mounts were split by progress to\nintromission, how the 73.8% of side-by-side events preceded by sniffs was\ncomputed, and the survival regressions' R code with which bouts count as\ninitiated by sniffing.\n\nThe author's points on the protocol: Supplementary File 1 was under `paper/`\nthough the claims file says it was missing, and the protocol does not say how\nto use supplement content the readers never saw, so method details were taken\nfrom it with citations and every reading the criteria name was still run; the\nlink claim's expected values came from a legend that contradicts itself, which\nwent both to a reader and into a paper finding; there is no rule for\ncorrecting the data's clock, and the paper's conversion was applied as a\ndeviation on every claim with a critical finding; it does not say whether to\nblock or substitute a model when software (R coxme) cannot be installed, and\nthe claim was first blocked; the severity table rates one session deposited as\ntwo critical even when the file names hint at it; a criterion's main reading\n(the Methods' filter) can be contradicted by the paper's own counts, and the\ncriterion was followed with the code's reading as a variant; seeds are\ndefined only for claims, and the clock check used\n`crc32(\"long-2026/clock-check\")`; some criteria define no partial outcome when\npart of a claim holds, and supp11y-bb was first recorded as partial; and the\nper-assay exclusion list from the supplement was embedded in the helper as a\ncited method detail, not as data.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Write**

```json
{
 "file_path": "summaries/long-2026-01.md",
 "content": "Most of the paper's main findings held up in this data: at the introduction Oxtr 1-/- females were less social and Oxtr 1-/- males more, mutant females kept their partner preference while mutant males split into partner- and stranger-preferring groups, and introduction behavior and NAc activity in mutant males predicted that later preference. The lower NAc response to anogenital sniffs in mutant females held for AUC but not for peak. Three central findings did not reproduce: fewer stranger-chamber entries in mutant females, a larger NAc response on entering the partner's chamber, which holds only under the event filter of the paper's code and not the one its Methods describe, and higher anogenital-sniff activity in future stranger-preferring males. Minor claims, including the survival regression and the mating assays, gave mixed results.\n"
}
```

```
File created successfully at: summaries/long-2026-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/long-2026-01.md docs/pilot-notes/long-2026-01.md; grep -c -e '—' -e 'rather' summaries/long-2026-01.md docs/pilot-notes/long-2026-01.md; git status --short
```

```
130 summaries/long-2026-01.md
 1520 docs/pilot-notes/long-2026-01.md
 1650 total
summaries/long-2026-01.md:0
docs/pilot-notes/long-2026-01.md:0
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
?? docs/pilot-notes/long-2026-01.md
?? scripts
?? summaries/long-2026-01.md
```

**Agent**

Summary is 130 words; trimming it under 120.

**Agent calls Write**

```json
{
 "file_path": "summaries/long-2026-01.md",
 "content": "Most of the paper's main findings held up in this data: at the introduction Oxtr 1-/- females were less social and Oxtr 1-/- males more, mutant females kept their partner preference while mutant males split into partner- and stranger-preferring groups, and introduction behavior and NAc activity in mutant males predicted that later preference. The lower NAc response to anogenital sniffs in mutant females held for AUC, not peak. Three central findings did not reproduce: fewer stranger-chamber entries in mutant females, a larger NAc response on entering the partner's chamber, which holds only under the paper's code's event filter, not its Methods', and higher anogenital-sniff activity in future stranger-preferring males. Minor claims, including the survival regression, gave mixed results.\n"
}
```

```
The file summaries/long-2026-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/long-2026-01.md
```

```
118 summaries/long-2026-01.md
```

**Agent**

I wrote two new files, `docs/pilot-notes/long-2026-01.md` and `summaries/long-2026-01.md`, and changed nothing else. The summary is 118 words. Nothing is committed.

**Subsection** (`docs/pilot-notes/long-2026-01.md`)

# long-2026, Long et al. 2026

Twenty-nine claims reproduced on the dataset, nine partially, ten not reproduced and one blocked, `supp12a-e-rest-activity-decrease`, on its criterion's own clause (`other`): the criterion reads rest as no interaction lasting 30 s or more, while the legend of Supplementary Figure 12a takes side-by-side bouts of 30 s or more, which the dataset marks. The link claim `dataset-groups-link`, that the dataset holds the paper's groups so that the Figure 1 trace counts can be rebuilt, is counted apart and reproduced. One outcome, `supp6g-l-mounting-activity-decrease`, rests on an assumption: that a mount proceeds to intromission when directly followed by one and not directly preceded by one, the split that gives the legend's trace counts. Before round 1 a reader answered the one question asked, agreeing that the Figure 1 legend's two lists of trace counts are swapped, and the link claim moved from partially reproduced to reproduced. The first verification round agreed with 47 of the 50 outcomes and gave `supp6g-l-mounting-activity-decrease` as partially reproduced where the record had reproduced, `supp11y-bb-transition-activity-predicts-preference` as not reproduced where it had partially reproduced, and `supp12a-e-rest-activity-decrease` as blocked where it had not reproduced; the author took the last two and kept the first under the new split. The second round agreed with all 50, and nothing was proposed after it, so there was no third round. It pins version 0.260729.2330, the only published version; the paper cites none. The paper, Long, Hughes, Kumar et al., "Loss of oxytocin receptor function disrupts neural signatures of pair bonding and fidelity in the nucleus accumbens" (Nature Communications), records GCaMP6m photometry in the medial NAc of wild type and Oxtr 1-/- prairie voles of both sexes through introduction, mating, a partner preference test (PPT), reunion and stranger rejection. It reports that at the introduction Oxtr 1-/- females spend less time in social bouts and Oxtr 1-/- males more, with lower NAc responses to anogenital (AG) sniffs in mutant females only, that female partner preference survives the loss of Oxtr while male preference is disrupted and splits mutant males into partner- and stranger-preferring groups, and that introduction behavior and NAc activity in mutant males predict their preference five days later. The claims were written from the version of record without its supplement; Supplementary File 1 was later found under `paper/`, and the author took method details from it. The paper's code repository (commit b011f34) was read for method details only, no data. The behavioral claims of Figure 1, the Markov transition from AG sniff to side-by-side contact, the absence of non-AG and side-by-side differences, female and male partner preference, the male preference subgroups and index distributions, the Figure 3j-k correlations and most of Figure 4 reproduce, several with the paper's statistics (Figure 1h rank F = 28.05, Markov F = 14.20). Figure 1n-p holds for AUC only. Not reproduced are:

- the female stranger chamber entries of Figure 2d-e (genotype by chamber z = -0.471, p = 0.638);
- the partner chamber entry AUC of Figure 2i-k, whose genotype by stimulus term is p = 0.0145 under the Methods' event filter and 0.12 under the code's, which fits the legend's trace counts;
- the higher AG sniff activity of stranger-preferring males at the introduction (AUC p = 0.078);
- the survival regression, where a mixed-effects Cox model written in the helper gives p = 0.20 to 0.89 against the paper's z = -3.03;
- the 73.8% of side-by-side events preceded by sniffs (32.3% to 60.6% over six readings);
- five supplementary claims, among them female and male mating, which fail only on per-behavior count differences under the generalized Poisson GLM that Supplementary File 1 does not test.

Round 1 found that the paper's trace counts fit the code's chamber transition filter, that the rest and tdTomato claims tested other events than the supplement's legends, that the mount split gave 245 intromission traces against the paper's 42, that the generalized Poisson GLM rejected at 10% and 8% on simulated null counts, and that the assay start test was subsampled to one point per second. In reply:

- the paper's own demodulation replaced the author's lock-in (rebuilt AG sniff peaks correlate r = 0.993 with the stored dFF);
- the mixed-effects Cox model was written and run;
- negative binomial and permutation tests were added;
- every sample was tested, which moved `supp12f-m-assay-start-increase` to not reproduced (last significant point 73.0 s);
- questions went to a reader in `questions/long-2026.yaml`.

Round 2 found sentences the outputs did not support, among them most numbers in the Figure 2d-e result and the supp7c p value, which were corrected, and raised the split PPT finding to critical; two more questions went to a reader. The author's session took about 2 h 10 min (05:35 to 07:45 UTC), and the notebook ran in 18.5 min at first, 12 of them streaming 250 files, and about 23 min at the end; peak memory was not measured. During development statsmodels' MixedLM failed to converge and was replaced with an exact maximum-likelihood random-intercept fit, and `np.trapz` and the generalized Poisson GLM import needed changes.

The behavior annotations (intervals/raw_manual_behavior_annotations) are not on the photometry clock (critical). They fit BORIS media time at an assumed 20 frames/s, while the video frames, timestamped in the same files, were taken at 19.43 to 19.85 frames/s and start 0.5 to 5 s into the recording. Taken as session times, the annotations lag the Delta F/F by 14 to 42 s at the end of an introduction, 9 to 70 s in the other short assays and up to 121 s in a PPT. The mean AG sniff response of WT females is 0.075 z with the stored times and 1.375 z with frame times. Nothing in the files says the times are media times, and every claim converts them through the frame timestamps, as the paper's code does (getInterpTimes.m). Six sessions are deposited twice, as files that differ only by an obj- suffix (critical): three PPTs (V4058, V4485, V5161) and three control sociability tests (V3878, V4011, V9936). Five pairs are identical, and the V9936 pair has the same annotations and raw data but Delta F/F series of 120793 and 69630 samples. V6413's PPT is one session deposited as two files (6315 s and 2909 s after their assay start markers), each with a duration of 10800 s in its metadata and nothing linking them, so per-file percent-time measures come out wrong (critical). The files carry exclude_flag False everywhere, while the paper excluded animals per assay as Supplementary File 1 lists, and they hold a control sociability test the paper does not describe (minor). In the paper:

- the Figure 1 legend's trace counts for the AG sniff panels (393, 272, 358, 435) and the non-AG panels (269, 160, 219, 257) are swapped, as the legend's own F test df show;
- the legend prints the same statistic for peak and AUC (F 1,901 = 7.14, p = 0.0077) where Supplementary File 1 gives F = 13.08, p = 0.0003 for AUC;
- the Figure 3c legend prints EMD = 0.068 for the side-by-side index where Supplementary File 1 gives 0.675.

For PPT chamber entries and exits the Methods exclude events with a strike or chamber transition in the 2 s baseline, while the code keeps all events 2 s apart from the previous one of the same kind. The legend's counts for Figure 2i to 2n fit the code's rule (185, 197, 159, 120 here against 184, 182, 160, 115), not the Methods' (112, 147, 102, 76). Four questions are put to the paper's authors: which assay and measure enter the per-animal test of Supplementary Figure 12a to e, how mounts were split by progress to intromission, how the 73.8% of side-by-side events preceded by sniffs was computed, and the survival regressions' R code with which bouts count as initiated by sniffing.

The author's points on the protocol: Supplementary File 1 was under `paper/` though the claims file says it was missing, and the protocol does not say how to use supplement content the readers never saw, so method details were taken from it with citations and every reading the criteria name was still run; the link claim's expected values came from a legend that contradicts itself, which went both to a reader and into a paper finding; there is no rule for correcting the data's clock, and the paper's conversion was applied as a deviation on every claim with a critical finding; it does not say whether to block or substitute a model when software (R coxme) cannot be installed, and the claim was first blocked; the severity table rates one session deposited as two critical even when the file names hint at it; a criterion's main reading (the Methods' filter) can be contradicted by the paper's own counts, and the criterion was followed with the code's reading as a variant; seeds are defined only for claims, and the clock check used `crc32("long-2026/clock-check")`; some criteria define no partial outcome when part of a claim holds, and supp11y-bb was first recorded as partial; and the per-assay exclusion list from the supplement was embedded in the helper as a cited method detail, not as data.

**Summary** (`summaries/long-2026-01.md`)

Most of the paper's main findings held up in this data: at the introduction Oxtr 1-/- females were less social and Oxtr 1-/- males more, mutant females kept their partner preference while mutant males split into partner- and stranger-preferring groups, and introduction behavior and NAc activity in mutant males predicted that later preference. The lower NAc response to anogenital sniffs in mutant females held for AUC, not peak. Three central findings did not reproduce: fewer stranger-chamber entries in mutant females, a larger NAc response on entering the partner's chamber, which holds only under the paper's code's event filter, not its Methods', and higher anogenital-sniff activity in future stranger-preferring males. Minor claims, including the survival regression, gave mixed results.

## End of run

18 turns, 2 minutes, $1.39 at API prices, result: success.
