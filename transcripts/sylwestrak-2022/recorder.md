# sylwestrak-2022 · recorder · run 48660119536

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; ls transcripts/sylwestrak-2022/; python tools/readme_row.py sylwestrak-2022; ls docs/pilot-notes | head -50
```

```
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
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
reconcile-report.md
reconcile.md
verifier-1-report.md
verifier-1.md
verifier-2-report.md
[... 52 more lines not kept]
```

**Agent calls Bash**

```bash
ls docs/pilot-notes | grep -E "sylwestrak|knierim"; ls summaries | grep sylw; grep -n "^| Dandiset\|^| DANDI" README.md | head; for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01 knierim-2000-02; do echo "=== $f"; cat docs/pilot-notes/$f.md; done
```

```
<persisted-output>
Output too large (37KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee738c99-6ae7-4fcc-859d-22796b930e4c/tool-results/b95al2w1v.txt

Preview (first 2KB):
knierim-2000-01.md
knierim-2000-02.md
knierim-2000-03.md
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
[... 17 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee738c99-6ae7-4fcc-859d-22796b930e4c/tool-results/b95al2w1v.txt"
}
```

```
1	knierim-2000-01.md
2	knierim-2000-02.md
3	knierim-2000-03.md
4	=== adams-2017-01
5	# adams-2017, Adams et al. 2017
6	
7	Three claims reproduced on the dataset and seven not reproduced; the four
8	claims that also use the neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd,
9	`with_inputs`) are counted apart, with one reproduced and three not
10	reproduced, and `group-b-subset`, on that dataset alone (`data: elsewhere`),
11	is blocked as `metadata_insufficient`. Three outcomes rest on an assumption:
12	`table3-analysis-subset`, that a PD participant with an empty Impact field
13	counts as Mild, and `individual-features-unreliable` and
14	`under-400-words-sufficient`, on the readings and cleaning used where the
15	criterion fixes only the evaluation scheme. The first verification round
16	agreed with 14 of the 15 outcomes and gave `group-b-subset` as blocked where
17	the record had not reproduced; the author took it. The second round agreed
18	with all 15, and nothing was proposed after it, so there was no third round.
19	It pins version 1.0.0, the only version. The paper, Adams, "High-accuracy
20	detection of early Parkinson's Disease using multiple characteristics of
[... 514 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts | grep sylw; ls summaries | grep -E "sylw|knierim"; ls transcripts/sylwestrak-2022/ -la; wc -c attempts/sylwestrak-2022-02.yaml claims/sylwestrak-2022.yaml transcripts/sylwestrak-2022/*-report.md; python -c "
import json;d=json.load(open('targets/dandisets.json'))
items=d if isinstance(d,list) else d.get('dandisets',d)
import sys
for x in (items if isinstance(items,list) else items.values()):
  if '000302' in json.dumps(x)[:200]: print(json.dumps(x,indent=1))
"
```

```
sylwestrak-2022-01.yaml
sylwestrak-2022-02.yaml
knierim-2000-01.md
knierim-2000-02.md
knierim-2000-03.md
total 768
drwxr-xr-x   2 runner runner   4096 Dec 10 22:14 .
drwxr-xr-x 410 runner runner  20480 Dec 10 22:14 ..
-rw-r--r--   1 runner runner   4243 Dec 10 22:14 author-report.md
-rw-r--r--   1 runner runner   3914 Dec 10 22:14 author-revise-1-report.md
-rw-r--r--   1 runner runner 116977 Dec 10 22:14 author-revise-1.md
-rw-r--r--   1 runner runner   2393 Dec 10 22:14 author-revise-2-report.md
-rw-r--r--   1 runner runner  37811 Dec 10 22:14 author-revise-2.md
-rw-r--r--   1 runner runner 243919 Dec 10 22:14 author.md
-rw-r--r--   1 runner runner   3707 Dec 10 22:14 claims-check-report.md
-rw-r--r--   1 runner runner  65959 Dec 10 22:14 claims-check.md
-rw-r--r--   1 runner runner   3848 Dec 10 22:14 claims-report.md
-rw-r--r--   1 runner runner  74301 Dec 10 22:14 claims.md
-rw-r--r--   1 runner runner   4826 Dec 10 22:14 reconcile-report.md
-rw-r--r--   1 runner runner  78250 Dec 10 22:14 reconcile.md
[... 15 more lines not kept]
```

**Agent calls Bash**

```bash
head -3 docs/pilot-notes/knierim-2000-0*.md; grep -n -B2 -A25 '"000302"' targets/dandisets.json | head -60; cd transcripts/sylwestrak-2022; for f in author-report.md author-revise-1-report.md author-revise-2-report.md reconcile-report.md verifier-1-report.md verifier-2-report.md; do echo "=== $f"; cat $f; done
```

```
<persisted-output>
Output too large (33KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee738c99-6ae7-4fcc-859d-22796b930e4c/tool-results/btsv9jx2s.txt

Preview (first 2KB):
==> docs/pilot-notes/knierim-2000-01.md <==
# 001754, Knierim, McNaughton and Poe 2000

Two claims reproduced, two not reproduced and three blocked, all on the

==> docs/pilot-notes/knierim-2000-02.md <==
# 001754 again, on the fixed draft (2026-10-15)

The first repeat attempt, under the rules added for it (docs/agents/author-again.md).

==> docs/pilot-notes/knierim-2000-03.md <==
# 001754, Knierim et al. 2000, third attempt

One claim reproduced, two partially, two not reproduced and five blocked on
2335-  },
2336-  {
[... 37 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/ee738c99-6ae7-4fcc-859d-22796b930e4c/tool-results/btsv9jx2s.txt"
}
```

```
1	==> docs/pilot-notes/knierim-2000-01.md <==
2	# 001754, Knierim, McNaughton and Poe 2000
3	
4	Two claims reproduced, two not reproduced and three blocked, all on the
5	
6	==> docs/pilot-notes/knierim-2000-02.md <==
7	# 001754 again, on the fixed draft (2026-10-15)
8	
9	The first repeat attempt, under the rules added for it (docs/agents/author-again.md).
10	
11	==> docs/pilot-notes/knierim-2000-03.md <==
12	# 001754, Knierim et al. 2000, third attempt
13	
14	One claim reproduced, two partially, two not reproduced and five blocked on
15	2335-  },
16	2336-  {
17	2337:   "dandiset": "000302",
18	2338-   "name": "Habenular neurophysiology",
19	2339-   "published_version": "0.260825.0031",
20	2340-   "asset_count": 32,
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B3 "000302\|^| Dandiset" README.md | head -20; sed -n 1,80p tools/readme_row.py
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

**Agent calls Read**

```json
{
 "file_path": "attempts/sylwestrak-2022-02.yaml"
}
```

```
1	schema_version: 3
2	id: sylwestrak-2022-02
3	datasets:
4	- archive: dandi
5	  id: "000302"
6	  version: 0.260825.0031
7	  doi: 10.48324/dandi.000302/0.260825.0031
8	  relation: primary
9	paper: doi:10.1016/j.cell.2022.08.019
10	date: 2026-12-10
11	entry: sylwestrak-2022
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 798 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/sylwestrak-2022-02.yaml",
 "offset": 819,
 "limit": 260
}
```

```
819	    outcome: not_reproduced
820	    reason: Agreed, not reproduced (cell 40). The per-session and tagged-unit results asked for in round 1 are given.
821	    response: No change.
822	  - claim: fig7h-no-integration-unrewarded-perturbation
823	    agrees: true
824	    outcome: not_reproduced
825	    reason: Agreed, not reproduced (cell 43).
826	    response: No change.
827	  - claim: fig7i-baseline-ramps-despite-perturbation
828	    agrees: true
829	    outcome: reproduced
830	    reason: Agreed, no assumption involved (cell 46).
831	    response: No change.
832	  - claim: fig2f-th-cue
833	    agrees: true
834	    outcome: reproduced
835	    reason: Agreed, no assumption involved (cell 10).
836	    response: No change.
837	  - claim: fig2f-chat-precue
838	    agrees: true
[... 235 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 2362,2380p targets/dandisets.json; sed -n 1,80p claims/sylwestrak-2022.yaml; grep -n "^  - id:\|^- id:\|statement:\|  data:\|kind:" claims/sylwestrak-2022.yaml | head -150
```

```
],
   "catalystneuro": []
  },
  {
   "dandiset": "000336",
   "name": "Allen Institute Openscope - Dendritic Coupling project",
   "published_version": "0.260325.1802",
   "asset_count": 2356,
   "size_gb": 42229.35,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
   ],
   "species": [
    "Mus musculus - House mouse"
   ],
   "approaches": [
    "microscopy approach; cell population imaging"
   ],
   "papers": [
# Claims for Sylwestrak, Jo, Vesuna, Wang, Holcomb, Tien, Kim, Fenno, Ramakrishnan, Allen, Chen,
[... 167 more lines not kept]
```

**Agent**

Next I'm writing the notes file. It's a second attempt, and the dataset was not converted by CatalystNeuro.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/sylwestrak-2022-02.md",
 "content": "# sylwestrak-2022, Sylwestrak et al. 2022, second attempt\n\nSeven claims reproduced on the dataset, two not reproduced and thirteen\nblocked, all thirteen for missing data; the twelve photometry claims, whose\nprocessed data are in the paper's photometry repository (`data: elsewhere`),\nare counted apart, with eight reproduced, three partially and one not\nreproduced, `fig1-starmap-clusters`, whose data are cited at NeMO, is blocked\nas `other`, and the link claim `ccf-region-link` is reproduced (10548 of 10548\nunits). Four outcomes rest on an assumption: `figs2gh-tac1-head-entry-kinetics`\nand `figs4-tac1-trial-history` on methods the paper does not give,\n`fig3c-th-cue-not-reward` on Prism's two-stage FDR method and\n`fig3d-tac1-withheld` on the Greenhouse-Geisser correction. The first\nverification round agreed with 34 of the 36 outcomes, gave `fig3c` as\nreproduced where the record had partially reproduced and `fig4bc` as not\nreproduced where it had partially reproduced; the author took `fig3c`, moved\n`fig3d` to reproduced on the round's sphericity point, and kept `fig4bc`. The\nsecond round agreed with all 36, accepting `fig4bc` as partial, and nothing was\nproposed after it, so there was no third round. It pins version\n0.260825.0031, the only published version; the paper cites the dandiset\nwithout a version. The attempt was run blind to `sylwestrak-2022-01`, which a\nreconciliation found had never been verified (its only commit is \"author\n(failure)\"); every one of its nine findings is still present, and three\noutcomes differ with the same numbers, `fig3c` and `fig3d` on the reading and\n`fig4bc` on the label. The paper, Sylwestrak, Jo, Vesuna et al.,\n\"Cell-type-specific population dynamics of diverse reward computations\" (Cell\n185, 3568-3587), defines habenula cell types by Th, Tac1, Chat and Calb1,\nrecords them with fiber photometry in a three-choice task and a withheld reward\ntask, and reports from Neuropixels recordings, two-photon imaging and trLFADS\nmodels that Tac1 MHb neurons ramp their baseline across a session, that a line\nattractor integrates rewarded trials, and that this integration survives\ntransient optogenetic perturbation. The claims were written from the author\nmanuscript and its supplement, with the electrophysiology and photometry code\nread; the dandiset holds only the Neuropixels sessions. Every design and unit\ncount matches the paper exactly (6099 MHb-targeted units, 29 tagged MH and 25\ntagged LH, 2181 septal units), and re-computed SALT tags the same units. The\nTac1 MHb ramp gives p = 4.5e-16 against the paper's 4.6e-16, though in spikes/s\nover all rewarded trials it is flat (p = 0.80); the LHb non-ramp, the mixture\nof ramp directions, the perturbation recovery and the baseline ramp under\nperturbation reproduce. Rewarded trials do not integrate in the 4 perturbation\nsessions (1078 units, the paper's count; mean change -0.0030 z, 0.57 of\nresampled means at or below zero against 0.05), in any selection or session\ntried, while the 18 MHb-targeted sessions show a positive change;\nMHb_analysis.m loads both cohorts for its plots, which the data cannot settle.\nUnrewarded trials do integrate (0.03 at or below zero), so that claim fails\ntoo. In the photometry, ChAT pre-cue activity predicts outcome at p = 0.059\nuncorrected against Table S1's 0.01, the Tac1 session ramp is significant only\nbefore FDR (0.026, then 0.078), no Figure S2 time constant is within tolerance,\nand `fig3d` holds only in %dF/F, as in the z scores the script sends to Prism\nChAT has a type effect under either correction. The imaging, trLFADS, in situ,\nhistology, inhibition behaviour and remaining photometry claims are blocked.\nRound 1 found the missing sphericity correction, the unnamed FDR method, the\nuntested omitted trials at the poke, degenerate exponential fits and the code's\nrecovery convention; in reply both corrections were added, the omitted trials\nwere shown to have no poke trace, and the 0.45 start-of-window figure became\nthe lead. Round 2 found stale fit values, two numbers in reverse order and a\nREADME that left out four blocked photometry claims, which were corrected. The\nauthor's session took about 41 minutes (19:39 to 20:20 UTC), and the notebooks\nran in 117 s and 14 s with under 1 GB peak memory. The DANDI REST API returned\nserver errors all session, so assets were listed from the version's manifest\non S3, and one syntax error in an untested cell was fixed before the final run.\n\nAll five findings about the files are minor. The units tables hold every\nsorted unit above 0.2 Hz, 10548 in all, including 1190 with isi_violation 0.5\nor more that the paper does not count, and nothing in the dandiset gives the\nselection, with which the counts match exactly. In the 4 perturbation sessions\nthe perturbation pulses (15 per trial at 30 Hz) are stored with power, width\nand frequency 0 and zero duration, and the stimblock tables hold 5 rows of -1\nvalues with no description. sub-ANM-0174_ses-20210910 is named \"+ogen\" but has\nno pulse tables, and its 281 units have NaN optotagging metrics. The trials\ntables hold only non-premature trials with start equal to stop at the cue onset,\nwithout the premature trials, cue offset or trial ends. The region ids need\nstructure_tree_safe_2017.csv, which the dandiset neither holds nor links, and\nthe electrodes table's coordinates and location are described as \"my\ndescription\", with no units. Events, pulses and spikes share the trials' clock.\nIn the paper, the STARmap data are cited as NeMO:9ACQ8G1, which does not exist,\nand the linked collection lists no files; Table S1 compares correct against\nomitted trials at the nose poke, but none of the 3941 omitted trials in the\nphotometry repository has a poke trace; the Figure 3 legend gives %dF/F and 4\nLHb animals where Fig3_FPplots.m exports z scores and loads 7; Figure S4's 2860\ntrials do not match the 3796 trials (1780 correct) from stages 0 and 4 in the\nrepository's file; Fig4_FPplots.m takes the TH window from the 1 s before port\nentry against the legend's 4 s after; and the ChAT and LHb standard task files\nhold stage 5 sessions loaded as stage 6, and Int-LHb26.mat has rewLat NaN for\nall 2524 trials. Questions are put to the paper's authors on how the Figure S2\ntime constants and the Figure S4 window were computed, which sphericity\ncorrection and FDR method were used, and which multiple comparison test and FDR\nfamily lie behind Table S1 and Figure 4C. No question went to a reader.\n\nThe author's points on the protocol: the DANDI REST API failed all session and\nthe assets were read from the S3 manifest; a `data: elsewhere` claim whose cited\narchive record is empty fits no block reason, and `other` was used; several\ncriteria have no partial rule, and `partially_reproduced` was used when only\nsome parts held; it is not clear whether code read only for method details is\nan input, and it was listed under `inputs`; and the variants' second generator\nseed (seed + 1) is easy to confuse with the five-seed rule.\n"
}
```

```
File created successfully at: docs/pilot-notes/sylwestrak-2022-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "docs/pilot-notes/sylwestrak-2022-02.md",
 "old_string": "resampled means at or below zero against 0.05), in any selection or session\ntried, while the 18 MHb-targeted sessions show a positive change;",
 "new_string": "resampled means at or below zero against 0.05), nor do the 25 tagged MH units\n(0.82), while the 18 MHb-targeted sessions show a positive change;"
}
```

```
The file docs/pilot-notes/sylwestrak-2022-02.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/sylwestrak-2022-02.md",
 "content": "Of the findings this dataset and the authors' photometry files can test, most hold up, but the integration of rewarded trials under perturbation does not. Unit counts match exactly, and the slow baseline ramp of tagged Tac1 medial habenula neurons reproduces, as does recovery after optogenetic perturbation. In the four perturbation sessions rewarded trials did not raise firing by the end of the trial while unrewarded trials did; the paper's code may pool more sessions for that figure. The two-photon imaging and line attractor models could not be tested, as those data are not public. Most cell-type photometry responses held, two only under statistical corrections the paper does not name, and ChAT pre-cue activity did not predict trial outcome.\n"
}
```

```
File created successfully at: summaries/sylwestrak-2022-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/sylwestrak-2022-02.md; grep -c "—\|rather" docs/pilot-notes/sylwestrak-2022-02.md summaries/sylwestrak-2022-02.md; git status --short
```

```
119 summaries/sylwestrak-2022-02.md
docs/pilot-notes/sylwestrak-2022-02.md:0
summaries/sylwestrak-2022-02.md:0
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
?? docs/pilot-notes/sylwestrak-2022-02.md
?? scripts
?? summaries/sylwestrak-2022-02.md
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "summaries/sylwestrak-2022-02.md",
 "old_string": "the slow baseline ramp",
 "new_string": "the baseline ramp"
}
```

```
The file summaries/sylwestrak-2022-02.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent**

I wrote the notes and the summary and committed nothing. The `catalystneuro` field for 000302 is empty, so the notes don't open with the CatalystNeuro sentence. The summary is 118 words.

`docs/pilot-notes/sylwestrak-2022-02.md`:

# sylwestrak-2022, Sylwestrak et al. 2022, second attempt

Seven claims reproduced on the dataset, two not reproduced and thirteen
blocked, all thirteen for missing data; the twelve photometry claims, whose
processed data are in the paper's photometry repository (`data: elsewhere`),
are counted apart, with eight reproduced, three partially and one not
reproduced, `fig1-starmap-clusters`, whose data are cited at NeMO, is blocked
as `other`, and the link claim `ccf-region-link` is reproduced (10548 of 10548
units). Four outcomes rest on an assumption: `figs2gh-tac1-head-entry-kinetics`
and `figs4-tac1-trial-history` on methods the paper does not give,
`fig3c-th-cue-not-reward` on Prism's two-stage FDR method and
`fig3d-tac1-withheld` on the Greenhouse-Geisser correction. The first
verification round agreed with 34 of the 36 outcomes, gave `fig3c` as
reproduced where the record had partially reproduced and `fig4bc` as not
reproduced where it had partially reproduced; the author took `fig3c`, moved
`fig3d` to reproduced on the round's sphericity point, and kept `fig4bc`. The
second round agreed with all 36, accepting `fig4bc` as partial, and nothing was
proposed after it, so there was no third round. It pins version
0.260825.0031, the only published version; the paper cites the dandiset
without a version. The attempt was run blind to `sylwestrak-2022-01`, which a
reconciliation found had never been verified (its only commit is "author
(failure)"); every one of its nine findings is still present, and three
outcomes differ with the same numbers, `fig3c` and `fig3d` on the reading and
`fig4bc` on the label. The paper, Sylwestrak, Jo, Vesuna et al.,
"Cell-type-specific population dynamics of diverse reward computations" (Cell
185, 3568-3587), defines habenula cell types by Th, Tac1, Chat and Calb1,
records them with fiber photometry in a three-choice task and a withheld reward
task, and reports from Neuropixels recordings, two-photon imaging and trLFADS
models that Tac1 MHb neurons ramp their baseline across a session, that a line
attractor integrates rewarded trials, and that this integration survives
transient optogenetic perturbation. The claims were written from the author
manuscript and its supplement, with the electrophysiology and photometry code
read; the dandiset holds only the Neuropixels sessions. Every design and unit
count matches the paper exactly (6099 MHb-targeted units, 29 tagged MH and 25
tagged LH, 2181 septal units), and re-computed SALT tags the same units. The
Tac1 MHb ramp gives p = 4.5e-16 against the paper's 4.6e-16, though in spikes/s
over all rewarded trials it is flat (p = 0.80); the LHb non-ramp, the mixture
of ramp directions, the perturbation recovery and the baseline ramp under
perturbation reproduce. Rewarded trials do not integrate in the 4 perturbation
sessions (1078 units, the paper's count; mean change -0.0030 z, 0.57 of
resampled means at or below zero against 0.05), nor do the 25 tagged MH units
(0.82), while the 18 MHb-targeted sessions show a positive change;
MHb_analysis.m loads both cohorts for its plots, which the data cannot settle.
Unrewarded trials do integrate (0.03 at or below zero), so that claim fails
too. In the photometry, ChAT pre-cue activity predicts outcome at p = 0.059
uncorrected against Table S1's 0.01, the Tac1 session ramp is significant only
before FDR (0.026, then 0.078), no Figure S2 time constant is within tolerance,
and `fig3d` holds only in %dF/F, as in the z scores the script sends to Prism
ChAT has a type effect under either correction. The imaging, trLFADS, in situ,
histology, inhibition behaviour and remaining photometry claims are blocked.
Round 1 found the missing sphericity correction, the unnamed FDR method, the
untested omitted trials at the poke, degenerate exponential fits and the code's
recovery convention; in reply both corrections were added, the omitted trials
were shown to have no poke trace, and the 0.45 start-of-window figure became
the lead. Round 2 found stale fit values, two numbers in reverse order and a
README that left out four blocked photometry claims, which were corrected. The
author's session took about 41 minutes (19:39 to 20:20 UTC), and the notebooks
ran in 117 s and 14 s with under 1 GB peak memory. The DANDI REST API returned
server errors all session, so assets were listed from the version's manifest
on S3, and one syntax error in an untested cell was fixed before the final run.

All five findings about the files are minor. The units tables hold every
sorted unit above 0.2 Hz, 10548 in all, including 1190 with isi_violation 0.5
or more that the paper does not count, and nothing in the dandiset gives the
selection, with which the counts match exactly. In the 4 perturbation sessions
the perturbation pulses (15 per trial at 30 Hz) are stored with power, width
and frequency 0 and zero duration, and the stimblock tables hold 5 rows of -1
values with no description. sub-ANM-0174_ses-20210910 is named "+ogen" but has
no pulse tables, and its 281 units have NaN optotagging metrics. The trials
tables hold only non-premature trials with start equal to stop at the cue onset,
without the premature trials, cue offset or trial ends. The region ids need
structure_tree_safe_2017.csv, which the dandiset neither holds nor links, and
the electrodes table's coordinates and location are described as "my
description", with no units. Events, pulses and spikes share the trials' clock.
In the paper, the STARmap data are cited as NeMO:9ACQ8G1, which does not exist,
and the linked collection lists no files; Table S1 compares correct against
omitted trials at the nose poke, but none of the 3941 omitted trials in the
photometry repository has a poke trace; the Figure 3 legend gives %dF/F and 4
LHb animals where Fig3_FPplots.m exports z scores and loads 7; Figure S4's 2860
trials do not match the 3796 trials (1780 correct) from stages 0 and 4 in the
repository's file; Fig4_FPplots.m takes the TH window from the 1 s before port
entry against the legend's 4 s after; and the ChAT and LHb standard task files
hold stage 5 sessions loaded as stage 6, and Int-LHb26.mat has rewLat NaN for
all 2524 trials. Questions are put to the paper's authors on how the Figure S2
time constants and the Figure S4 window were computed, which sphericity
correction and FDR method were used, and which multiple comparison test and FDR
family lie behind Table S1 and Figure 4C. No question went to a reader.

The author's points on the protocol: the DANDI REST API failed all session and
the assets were read from the S3 manifest; a `data: elsewhere` claim whose cited
archive record is empty fits no block reason, and `other` was used; several
criteria have no partial rule, and `partially_reproduced` was used when only
some parts held; it is not clear whether code read only for method details is
an input, and it was listed under `inputs`; and the variants' second generator
seed (seed + 1) is easy to confuse with the five-seed rule.

`summaries/sylwestrak-2022-02.md`:

Of the findings this dataset and the authors' photometry files can test, most hold up, but the integration of rewarded trials under perturbation does not. Unit counts match exactly, and the baseline ramp of tagged Tac1 medial habenula neurons reproduces, as does recovery after optogenetic perturbation. In the four perturbation sessions rewarded trials did not raise firing by the end of the trial while unrewarded trials did; the paper's code may pool more sessions for that figure. The two-photon imaging and line attractor models could not be tested, as those data are not public. Most cell-type photometry responses held, two only under statistical corrections the paper does not name, and ChAT pre-cue activity did not predict trial outcome.

## End of run

16 turns, 2 minutes, $1.11 at API prices, result: success.
