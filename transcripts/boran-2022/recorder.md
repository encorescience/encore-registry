# boran-2022 · recorder · run 48965946784

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/boran-2022/; python tools/readme_row.py boran-2022; grep -n -A12 '"000575"' targets/dandisets.json
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
attempt-01
author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author.md
reconcile-report.md
reconcile.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
verifier-2.md
| [000575](https://dandiarchive.org/dandiset/000575) | [Boran et al. 2022](https://doi.org/10.1016/j.neuroimage.2022.119123) | 7 | 4 | 6 | 0 | [`boran-2022`](entries/boran-2022) |
3429:   "dandiset": "000575",
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 3441,3470p targets/dandisets.json; grep -n -B3 '^| \[0' README.md | head -5; grep -n '^| Dandiset\|^| DANDI' README.md; ls docs/pilot-notes | grep -- '-02'; cat docs/pilot-notes/knierim-2000-02.md | head -3
```

```
"electrophysiological approach",
    "behavioral approach"
   ],
   "papers": [
    {
     "doi": "10.1016/j.neuroimage.2022.119123",
     "title": "Persistent neuronal firing in the medial temporal lobe supports performance and workload of visual working memory in humans",
     "relation": "IsSupplementTo",
     "resource_type": null,
     "preprint": false
    }
   ],
   "catalystneuro": []
  },
  {
   "dandiset": "000576",
   "name": "Dataset of neurons and intracranial EEG from human amygdala during aversive dynamic visual stimulation",
   "published_version": "0.231010.1811",
   "asset_count": 27,
   "size_gb": 2.19,
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cat docs/pilot-notes/knierim-2000-02.md; for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; grep -n 'Dandiset |' README.md
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2b81c963-a56f-496a-871b-ec91cc045c27/tool-results/bsd2za72y.txt

Preview (first 2KB):
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
The conversion was redone (`mcnaughton2000-to-nwb` at commit `7346882`) and
the draft re-uploaded on 2026-10-14, and the attempt pins `draft`. Three
claims reproduced, one not reproduced and three blocked, against two, two
and three before; both rounds agreed with every outcome and nothing was
proposed, so there was no third round.

The one change of outcome, `fd4-abnormal-selectivity` from not reproduced to
reproduced (one-sided p 0.024 against 0.055), comes from the data, not the
analysis: the draft drops every copy of each group of identical rate maps,
which removes three near-empty Rat2 maps the first attempt counted, and a
notebook cell runs the same test on the earlier maps to show it. Dropping
every copy instead of keeping one also removed six maps from the dandiset.
`flight-spatial-code` stays not reproduced (Rat1 10 of 25 significant on
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd docs/pilot-notes; for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01; do echo "=== $f"; cat $f.md; done; head -5 README.md; grep -n '| Dandiset\|Paper |' ../../README.md | head
```

```
<persisted-output>
Output too large (34.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2b81c963-a56f-496a-871b-ec91cc045c27/tool-results/bppdahuf2.txt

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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2b81c963-a56f-496a-871b-ec91cc045c27/tool-results/bppdahuf2.txt"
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
[... 471 more lines not kept]
```

**Agent**

Read the recent notes; now reading the README columns, the repeat-note example and the attempt's sources.

**Agent calls Bash**

```bash
cd  grep -n -m3 '^| ' README.md; sed -n 1,200p docs/pilot-notes/knierim-2000-02.md; ls attempts | grep boran; ls docs/pilot-notes | grep boran; wc -c attempts/boran-2022-02.yaml claims/boran-2022.yaml transcripts/boran-2022/*report.md
```

```
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
The conversion was redone (`mcnaughton2000-to-nwb` at commit `7346882`) and
the draft re-uploaded on 2026-10-14, and the attempt pins `draft`. Three
claims reproduced, one not reproduced and three blocked, against two, two
and three before; both rounds agreed with every outcome and nothing was
proposed, so there was no third round.

The one change of outcome, `fd4-abnormal-selectivity` from not reproduced to
reproduced (one-sided p 0.024 against 0.055), comes from the data, not the
analysis: the draft drops every copy of each group of identical rate maps,
which removes three near-empty Rat2 maps the first attempt counted, and a
notebook cell runs the same test on the earlier maps to show it. Dropping
every copy instead of keeping one also removed six maps from the dandiset.
`flight-spatial-code` stays not reproduced (Rat1 10 of 25 significant on
flight day 9, Rat2 2 of 28); the rounds added tests of the shuffle null on
real spike trains cut off from position, which give fewer false positives
than the 0.05 the test assumes, and the record now calls a low fraction weak
evidence against a spatial code, since the test's power is unmeasured.
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat tools/readme_row.py | head -60; cat docs/pilot-notes/boran-2022-01.md; cat transcripts/boran-2022/*report.md
```

```
<persisted-output>
Output too large (44.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2b81c963-a56f-496a-871b-ec91cc045c27/tool-results/bs4te9wqg.txt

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

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/2b81c963-a56f-496a-871b-ec91cc045c27/tool-results/bs4te9wqg.txt",
 "offset": 60
}
```

```
60	        for outcome in COLUMNS:
61	# 000575, Boran et al. 2022
62	
63	Eight claims reproduced, three partially, six not reproduced and none blocked,
64	and both verification rounds agreed with all 17 outcomes, so there was no
65	third round. It pins version 0.231010.1811. The paper, Boran, Hilfiker,
66	Stieglitz, Sarnthein and Klaver in NeuroImage, records 809 units from
67	microwires in the hippocampus, entorhinal cortex and amygdala of 13 epilepsy
68	patients over 16 sessions of a change detection task with arrays of 1, 2, 4
69	or 6 coloured squares, and reports persistent firing during maintenance that
70	relates to workload and performance, with per-neuron permutation tests, dPCA
71	and decoding of workload. The claims were written from the version of record;
72	the paper names a GIN repository of NIX files, of which the dandiset is a
73	variant form, and publishes no analysis code. All 17 claims were tested. The
74	behaviour, Table 1 (all 13 Kmax values and all 13 neuron counts exact), the
75	firing rates by period, the fig2c maintenance neuron counts and the dPCA speed
76	claim reproduce, as does `decode-performance-not-significant`, which carries
77	little weight since the same pipeline does not decode workload.
78	`neurons-recorded` and `fig2c-maintenance-neurons` rest on an assumption: the
79	133 units whose tip contact has no MTL label are placed by the nearest contact
[... 389 more lines not kept]
```

**Agent**

The tool gives 7 reproduced, 4 partially, 6 not reproduced, 0 blocked. This is a blind repeat of `boran-2022-01`, with a reconciliation step. Next I'm reading the attempt record and the claims file.

**Agent calls Bash**

```bash
cd  grep -n '^[a-z_]*:' attempts/boran-2022-02.yaml; sed -n 1,80p attempts/boran-2022-02.yaml
```

```
1:schema_version: 3
2:id: boran-2022-02
3:datasets:
9:paper: doi:10.1016/j.neuroimage.2022.119123
10:date: 2026-12-12
11:entry: boran-2022
12:provenance:
23:outcomes:
338:findings:
462:verifications:
829:reconciliation:
schema_version: 3
id: boran-2022-02
datasets:
- archive: dandi
  id: "000575"
  version: 0.231010.1811
  doi: 10.48324/dandi.000575/0.231010.1811
  relation: primary
paper: doi:10.1016/j.neuroimage.2022.119123
[... 71 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/boran-2022-02.yaml",
 "offset": 80,
 "limit": 385
}
```

```
80	- claim: neurons-recorded
81	  outcome: partially_reproduced
82	  notebook: reproduce_boran_2022.ipynb
83	  output: claim:neurons-recorded
84	  measured: [809, 362, 168, 146, 50.6, 25.4, 11, 96]
85	  notes: The files hold 809 neurons in 16 sessions, 50.6 plus or minus 25.4 per session (SD with n
86	    minus 1; 24.6 with n), range 11 to 96, all as printed. Neither reading of the regions gives the
87	    paper's split. By the atlas label of the deepest contact of the unit's shaft (a) the counts are
88	    hippocampus 362, entorhinal 168 and amygdala 146 (equal to the paper), with 133 units on shafts
89	    whose deepest contact has no MTL label (participants 5, 6, 7, 8 and 13). By shaft name (b) they
90	    are 364, 217 and 226, with 2 units on a shaft named PCL. Hippocampus is outside 454 plus or
91	    minus 45.4 under both. The measured values are reading (a). Two variants the verifier asked for
92	    are printed (cell regions and this claim's cell). Variant (c), by name with participant 8's
93	    amygdala-named units counted as hippocampus, gives 439, 217 and 151, all within tolerance; it is
94	    not adopted, because participants 1 and 3 have amygdala-named shafts whose deepest contact is
95	    also labelled rostral hippocampus (3 and 46 units, at coordinates like participant 8's), and
96	    nothing in the paper or the files singles out participant 8. Variant (d), one rule for all
97	    participants (by name, with the deepest contact's atlas label where it is hippocampus or
98	    amygdala), gives 493, 168 and 146, with entorhinal outside.
99	  deviations:
[... 365 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/boran-2022-02.yaml",
 "offset": 465,
 "limit": 500
}
```

```
465	  by: Independent agent run by CatalystNeuro (verifier-1 role, separate context, did not write the notebook)
466	  reviewed: The handover of the first run, the executed notebook with the conclusions and summary
467	    removed, the helper module and the claims file, with the paper under paper/
468	    (transcripts/boran-2022/verifier-1-report.md).
469	  results:
470	  - claim: behavior-accuracy-by-set-size
471	    agrees: true
472	    outcome: reproduced
473	    reason: "Cell 17, reading (a), 97.8 / 97.9 / 84.3 / 72.6 %, overall 88.2 %. The order holds,
474	      F(3,45) = 89.78 (paper 89.79) and p = .0002 at all 5 seeds."
475	    response: "No change."
476	  - claim: behavior-capacity
477	    agrees: true
478	    outcome: reproduced
479	    reason: "Cell 19, reading (a), median KP 3.23, range 2.25 to 5.00. Median KC (max) 3.00, range
480	      2.11 to 4.50. Both ranges fall inside the reported ranges widened by 10 %."
481	    response: "No change."
482	  - claim: table1-capacity-and-neurons
483	    agrees: true
484	    outcome: reproduced
[... 464 more lines not kept]
```

**Agent**

Now the claims file, to see where each claim sits in the paper.

**Agent calls Bash**

```bash
cd  sed -n 1,40p claims/boran-2022.yaml; grep -n -E '^  - id:|^- id:|location|section|figure|abstract|statement:' claims/boran-2022.yaml | head -120
```

```
# Claims for Boran, Hilfiker, Stieglitz, Sarnthein & Klaver (2022), NeuroImage 254, 119123, on
# dandiset 000575.
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-23,
# protocol pilot-10 as stated in docs/protocol.md.
#
# Text read: the version of record (paper/10.1016-j.neuroimage.2022.119123.txt, extracted from the
# publisher PDF), with its Methods, Results, figure legends and Table 1. The paper has no
# supplement and cites none. Figures 2c, 2d, 3b and 4d were read from the PDF for the per-region
# counts and accuracies that the text does not print.
#
# Code read: the paper's Data and code availability names one repository,
# https://gin.g-node.org/USZ_NCH/Human_MTL_units_visual_WM. GIN did not answer from this run;
# its listing was read from the Internet Archive snapshot of 2026-10-15 (head commit
# 5ccc2377802efec9522e3c3baa0e600419ee4383, data files at commit 798bf013ee). It holds the 16
# session files (Data_Subject_XX_Session_YY.h5, NIX format), a README and a LICENSE. The README
# describes a code_MATLAB folder with a data-loading example script only, and that folder is not
# on master. No analysis code is published, so no method detail below is settled by code. The
# dandiset is a variant form of this GIN repository (its related resources say so).
# The Methods say the recording scheme and non-task-specific analyses are "identical to Boran
# et al. (2019)" and that dPCA methods were adapted from Kaminski et al. (2017). Neither paper is
[... 59 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for l in 67 438 470 527 596 682 765; do sed -n "$l,$((l+12))p" claims/boran-2022.yaml; echo ---; done; sed -n 40,66p claims/boran-2022.yaml
```

```
- id: behavior-accuracy-by-set-size
  statement: >-
    Performance was almost perfect at set sizes 1 (98% correct) and 2 (99%) and fell at 4 (88%)
    and 6 (73%), a significant effect of set size in a permuted repeated-measures ANOVA over 16
    sessions; average performance was 89%.
  source: Results, 3.1 Task and behavior, paragraph 1; Figure 1b; Discussion 4.1, paragraph 2
  quote: >-
    The partici- pants showed almost perfect performance at set size of 1 (98% correct responses)
    and 2 (99 %), and a decrease at 4 (88%) and 6 (73%) ( Fig. 1 b, permuted repeated-measures
    ANOVA, F 3,45 = 89.79, p = .0002, 16 ses- sions)
  statistics:
  - test: permuted repeated-measures ANOVA
    statistic: F(3, 45) = 89.79
---
- id: fig2c-maintenance-neurons
  statement: >-
    Maintenance neurons, firing more during maintenance than during fixation, were found in all
    three regions, 55 of 454 in hippocampus, 21 of 209 in entorhinal cortex and 16 of 146 in
    amygdala, each a significant proportion.
  source: Results, 3.2 Neuronal firing, paragraph 4; Figure 2c
[... 105 more lines not kept]
```

**Agent**

I have what I need. The heading will mark this as the blind repeat of boran-2022-01. The `catalystneuro` field is empty, so the findings paragraph does not open with the CatalystNeuro sentence.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/boran-2022-02.md",
 "content": "# boran-2022, Boran et al. 2022, again (blind repeat of boran-2022-01)\n\nSeven claims reproduced, four partially, six not reproduced and none blocked.\nThree outcomes rest on an assumption, `fig4a-dpca-separates-set-sizes`,\n`fig4b-speed-lowest-in-maintenance` and `fig4c-distance-largest-in-maintenance`,\non smoothing divided by the kernel mass inside the trial and on time points at\nleast 3 kernel SD from the trial edges, and fig4c is seed sensitive. The first\nverification round agreed with all 17 outcomes but raised problems that bore on\nthem; in reply fig4c moved from partially reproduced to reproduced, and the\nsecond round agreed with all 17. Nothing was proposed after it, so there was no\nthird round. This is a blind repeat of boran-2022-01, made under pilot-20 where\nthe first was under pilot-12, on the same version 0.231010.1811, the only\npublished one; the author did not see the earlier attempt. The paper, Boran,\nHilfiker, Stieglitz, Sarnthein and Klaver (NeuroImage 254, 119123), records 809\nunits from microwires in the hippocampus, entorhinal cortex and amygdala of 13\nepilepsy patients over 16 sessions of a change detection task with 1, 2, 4 or 6\ncoloured squares, and reports persistent firing during maintenance that relates\nto workload and performance, with per-neuron permutation tests, dPCA and\ndecoding of workload. The claims were written from the version of record; the\npaper has no supplement, and its GIN repository of NIX files, of which the\ndandiset is a variant form, holds no analysis code. All 17 claims were tested.\nAccuracy by set size (F = 89.78 against 89.79), capacity, Table 1 (every neuron\ncount and Kmax exact) and firing rates by period reproduce.\n`behavior-rt-set-size` is partial: per-session median RTs give the paper's\nF = 48.47, but the slope is 68.8 to 76.2 ms/item against 118, which the\nleast-squares slope on the set-size step gives (118.1 ms). `neurons-recorded`,\n`fig2c-maintenance-neurons` and `fig3b-test-neurons` are partial on their\nregion counts: 809 neurons and 50.6 plus or minus 25.4 per session match, but\nthe atlas label of the shaft's deepest contact gives 362, 168 and 146 against\n454, 209 and 146, with 133 units unassigned, and the 94 maintenance neurons\n(the paper's sum 92) give hippocampus 46 against 55. `spike-sorting-quality`\nfails on the ISI SD (1.77 against 1.54). Every claim on workload fails: 2, 0\nand 2 workload-modulated maintenance neurons against 10, 5 and 6, set-size\nvariance in dPCA at its shuffled null (p = 0.408), and decoding at 44.2%\nagainst 87.5%; the hippocampal count on correct against incorrect trials (47\nand 15) is not above its null. Maintenance is the slowest period in the dPCA\nspace (p = 0.001 in every combination), while maintenance is the largest\ndistance only under the claim's seed (largest in 47% of runs).\n`decode-performance-not-significant` reproduces, but the decoder would not have\ndetected the paper's 55% either. Round 1 found that the claims file's slope\nreadings leave out the set-size step, an untested mixed region reading giving\n439, 217 and 151, that the SNR reading is not the paper's noise, that the edge\ntreatment decided fig4b and fig4c, and that a misalignment of trials was not\nruled out; in reply two questions went to a reader in `questions/boran-2022.yaml`\n(the slope and the SNR), the region variants were printed and not adopted, as\nparticipants 1 and 3 show the same pattern as participant 8, edge-free time\npoints and the 167 ms kernel were run, and circular shifts of the labels by 1 to\n173 trials were added. Round 2 found sentences the outputs did not support,\namong them that the behaviour matches exactly, which were corrected, and an\nunreported Probe epoch of 245.9 s, which became a finding. The reconciliation\nfound all eight earlier findings still present and three outcomes changed, all\nby reading: boran-2022-01 reproduced `neurons-recorded` and fig2c by placing the\n133 units by the nearest labelled contact of their shaft, a rule chosen after\nseeing the counts, and judged fig4c over the whole trial, where fixation is\nlargest (5.777 and 5.78); for `neurons-recorded` and fig4c it supports partially\nreproduced. The author's session took about 2 h, and the notebook ran in 38 min\nat first, with peak memory about 2 GB, and in 34 min at the end. Nothing failed\nin the final run; one command reading a saved tool output was denied, and the\nauthor wrote its own copy of that output.\n\nParticipant 12's two sessions are each deposited twice (critical): obj-1h9ryn9\nand obj-p4v231 hold the same session (29 units, 33670 spikes) and obj-16z48k1\nand obj-cpvbt2 the other (28 units), so the dandiset counts 18 files for 16\nsessions, only the shared `identifier` inside the files marks the copies, and a\nuser who loads every file counts 57 neurons twice. Each unit points to a macro\ncontact of its shaft numbered like its microwire, up to 35 mm from the\nmicrowires at the tip, so 614 of 809 units get a location outside the\nhippocampus, amygdala and parahippocampal gyrus (critical). The response\ntimestamps precede the test array onset in 45.6% of trials (25.8% to 80.7% per\nsession) and nothing says what they are relative to (major). No neural measure\ndistinguishes the set sizes (major): 3.3% to 5.2% of units differ between low\nand high workload, no circular shift of the labels restores a signal, units are\nmodulated from 360 ms after the memory array, and whether the test array\nchanged stands out from its shifts (60 units against a median of 39), but\nwhether the set-size labels alone are reordered or the effect is absent could\nnot be settled, as the original files on G-Node GIN were not compared. The\nfiles give no region and no microwire location for a unit (major). Nine of the\n16 sessions hold fewer than 192 trials (174 to 191; 3038 of 3072) with no\nreason given. Participant 12's two sessions share one session_start_time\n(2016-12-17T10:38), and its shafts ECL and LR have contacts labelled in the\nopposite hemisphere. Spikes are stored only inside the 4.6 s trial rows, and the\nProbe epochs run from the test array onset to the next trial's start, up to\n245.9 s, where the trial rows end after 2 s. Four questions are put to the\npaper's authors: how each neuron was assigned to a region, whether 118 ms/item\nis a slope per item or per step of set size, how the noise of the waveform SNR\nwas defined, and which labels were scrambled in each permutation test, how many\ntimes, and whether the t-tests were paired. The paper defines test neurons in\nthe Methods as firing more during test than maintenance and in the Results as\nfiring more than during encoding and maintenance, which give 88 and 44 here\nagainst its 46.\n\nThe author's points on the protocol: it has no rule for an outcome when the\ncriterion defines no partial case but the counts match in part, and the general\ndefinition was used; it does not say what to give as `measured` when no reading\nmatches, and the first listed reading was given; full nulls under all five\nseeds did not fit the time limit, so the seed checks use 49, 99 or 100\nrepetitions; a matching reading the criterion does not list was shown only as a\nvariant and asked of the authors; and only one cell can carry the `sanity` tag,\nso the clock check was tagged `clock`.\n"
}
```

```
File created successfully at: docs/pilot-notes/boran-2022-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/boran-2022-02.md",
 "old_string": "space (p = 0.001 in every combination), while maintenance is the largest\ndistance only under the claim's seed (largest in 47% of runs).",
 "new_string": "space (p = 0.001 in every combination), but its distance is the largest of the\nfour periods only under the claim's seed (largest in 47% of runs)."
}
```

```
The file docs/pilot-notes/boran-2022-02.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/boran-2022-02.md",
 "content": "The behaviour held up in this data, as did the finding that neurons in hippocampus, entorhinal cortex and amygdala fire more during maintenance than fixation, though the per-region counts differ because the files give no region per unit. The workload findings did not reproduce: few maintenance neurons changed with set size, dPCA did not separate set sizes beyond shuffled labels, and decoding of workload was at chance (44.2% against the paper's 87.5%). No neural measure in the files distinguishes set sizes, and whether the set-size labels are misaligned with the spikes or the effect is absent could not be settled. The population trajectory slowed during maintenance as reported, while its larger distance held only weakly. Spike-sorting quality did not match.\n"
}
```

```
File created successfully at: summaries/boran-2022-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/boran-2022-02.md; grep -c -E '—|rather|\*\*' docs/pilot-notes/boran-2022-02.md summaries/boran-2022-02.md; git status --short
```

```
120 summaries/boran-2022-02.md
docs/pilot-notes/boran-2022-02.md:0
summaries/boran-2022-02.md:0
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
?? docs/pilot-notes/boran-2022-02.md
?? scripts
?? summaries/boran-2022-02.md
```

**Agent**

The summary came to 120 words and has to be under 120, so I'm cutting it.

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/boran-2022-02.md",
 "old_string": "The population trajectory slowed during maintenance as reported, while its larger distance held only weakly. Spike-sorting quality did not match.",
 "new_string": "The population trajectory slowed during maintenance as reported; its larger distance held only weakly."
}
```

```
The file summaries/boran-2022-02.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

I wrote the notes in `docs/pilot-notes/boran-2022-02.md` and the summary in `summaries/boran-2022-02.md`. The summary is now about 114 words. No other file was changed and nothing was committed. The untracked dotfiles and `scripts` in `git status` were there before this run; the reconciliation report describes them as sandbox placeholders.

# boran-2022, Boran et al. 2022, again (blind repeat of boran-2022-01)

Seven claims reproduced, four partially, six not reproduced and none blocked. Three outcomes rest on an assumption, `fig4a-dpca-separates-set-sizes`, `fig4b-speed-lowest-in-maintenance` and `fig4c-distance-largest-in-maintenance`, on smoothing divided by the kernel mass inside the trial and on time points at least 3 kernel SD from the trial edges, and fig4c is seed sensitive. The first verification round agreed with all 17 outcomes but raised problems that bore on them; in reply fig4c moved from partially reproduced to reproduced, and the second round agreed with all 17. Nothing was proposed after it, so there was no third round. This is a blind repeat of boran-2022-01, made under pilot-20 where the first was under pilot-12, on the same version 0.231010.1811, the only published one; the author did not see the earlier attempt. The paper, Boran, Hilfiker, Stieglitz, Sarnthein and Klaver (NeuroImage 254, 119123), records 809 units from microwires in the hippocampus, entorhinal cortex and amygdala of 13 epilepsy patients over 16 sessions of a change detection task with 1, 2, 4 or 6 coloured squares, and reports persistent firing during maintenance that relates to workload and performance, with per-neuron permutation tests, dPCA and decoding of workload. The claims were written from the version of record; the paper has no supplement, and its GIN repository of NIX files, of which the dandiset is a variant form, holds no analysis code. All 17 claims were tested. Accuracy by set size (F = 89.78 against 89.79), capacity, Table 1 (every neuron count and Kmax exact) and firing rates by period reproduce. `behavior-rt-set-size` is partial: per-session median RTs give the paper's F = 48.47, but the slope is 68.8 to 76.2 ms/item against 118, which the least-squares slope on the set-size step gives (118.1 ms). `neurons-recorded`, `fig2c-maintenance-neurons` and `fig3b-test-neurons` are partial on their region counts: 809 neurons and 50.6 plus or minus 25.4 per session match, but the atlas label of the shaft's deepest contact gives 362, 168 and 146 against 454, 209 and 146, with 133 units unassigned, and the 94 maintenance neurons (the paper's sum 92) give hippocampus 46 against 55. `spike-sorting-quality` fails on the ISI SD (1.77 against 1.54). Every claim on workload fails: 2, 0 and 2 workload-modulated maintenance neurons against 10, 5 and 6, set-size variance in dPCA at its shuffled null (p = 0.408), and decoding at 44.2% against 87.5%; the hippocampal count on correct against incorrect trials (47 and 15) is not above its null. Maintenance is the slowest period in the dPCA space (p = 0.001 in every combination), but its distance is the largest of the four periods only under the claim's seed (largest in 47% of runs). `decode-performance-not-significant` reproduces, but the decoder would not have detected the paper's 55% either. Round 1 found that the claims file's slope readings leave out the set-size step, an untested mixed region reading giving 439, 217 and 151, that the SNR reading is not the paper's noise, that the edge treatment decided fig4b and fig4c, and that a misalignment of trials was not ruled out; in reply two questions went to a reader in `questions/boran-2022.yaml` (the slope and the SNR), the region variants were printed and not adopted, as participants 1 and 3 show the same pattern as participant 8, edge-free time points and the 167 ms kernel were run, and circular shifts of the labels by 1 to 173 trials were added. Round 2 found sentences the outputs did not support, among them that the behaviour matches exactly, which were corrected, and an unreported Probe epoch of 245.9 s, which became a finding. The reconciliation found all eight earlier findings still present and three outcomes changed, all by reading: boran-2022-01 reproduced `neurons-recorded` and fig2c by placing the 133 units by the nearest labelled contact of their shaft, a rule chosen after seeing the counts, and judged fig4c over the whole trial, where fixation is largest (5.777 and 5.78); for `neurons-recorded` and fig4c it supports partially reproduced. The author's session took about 2 h, and the notebook ran in 38 min at first, with peak memory about 2 GB, and in 34 min at the end. Nothing failed in the final run; one command reading a saved tool output was denied, and the author wrote its own copy of that output.

Participant 12's two sessions are each deposited twice (critical): obj-1h9ryn9 and obj-p4v231 hold the same session (29 units, 33670 spikes) and obj-16z48k1 and obj-cpvbt2 the other (28 units), so the dandiset counts 18 files for 16 sessions, only the shared `identifier` inside the files marks the copies, and a user who loads every file counts 57 neurons twice. Each unit points to a macro contact of its shaft numbered like its microwire, up to 35 mm from the microwires at the tip, so 614 of 809 units get a location outside the hippocampus, amygdala and parahippocampal gyrus (critical). The response timestamps precede the test array onset in 45.6% of trials (25.8% to 80.7% per session) and nothing says what they are relative to (major). No neural measure distinguishes the set sizes (major): 3.3% to 5.2% of units differ between low and high workload, no circular shift of the labels restores a signal, units are modulated from 360 ms after the memory array, and whether the test array changed stands out from its shifts (60 units against a median of 39), but whether the set-size labels alone are reordered or the effect is absent could not be settled, as the original files on G-Node GIN were not compared. The files give no region and no microwire location for a unit (major). Nine of the 16 sessions hold fewer than 192 trials (174 to 191; 3038 of 3072) with no reason given. Participant 12's two sessions share one session_start_time (2016-12-17T10:38), and its shafts ECL and LR have contacts labelled in the opposite hemisphere. Spikes are stored only inside the 4.6 s trial rows, and the Probe epochs run from the test array onset to the next trial's start, up to 245.9 s, where the trial rows end after 2 s. Four questions are put to the paper's authors: how each neuron was assigned to a region, whether 118 ms/item is a slope per item or per step of set size, how the noise of the waveform SNR was defined, and which labels were scrambled in each permutation test, how many times, and whether the t-tests were paired. The paper defines test neurons in the Methods as firing more during test than maintenance and in the Results as firing more than during encoding and maintenance, which give 88 and 44 here against its 46.

The author's points on the protocol: it has no rule for an outcome when the criterion defines no partial case but the counts match in part, and the general definition was used; it does not say what to give as `measured` when no reading matches, and the first listed reading was given; full nulls under all five seeds did not fit the time limit, so the seed checks use 49, 99 or 100 repetitions; a matching reading the criterion does not list was shown only as a variant and asked of the authors; and only one cell can carry the `sanity` tag, so the clock check was tagged `clock`.

---

The behaviour held up in this data, as did the finding that neurons in hippocampus, entorhinal cortex and amygdala fire more during maintenance than fixation, though the per-region counts differ because the files give no region per unit. The workload findings did not reproduce: few maintenance neurons changed with set size, dPCA did not separate set sizes beyond shuffled labels, and decoding of workload was at chance (44.2% against the paper's 87.5%). No neural measure in the files distinguishes set sizes, and whether the set-size labels are misaligned with the spikes or the effect is absent could not be settled. The population trajectory slowed during maintenance as reported; its larger distance held only weakly.

## End of run

19 turns, 2 minutes, $1.12 at API prices, result: success.
