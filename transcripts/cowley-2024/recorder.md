# cowley-2024 · recorder · run 48998739369

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py cowley-2024; ls transcripts/cowley-2024/; ls summaries | head; cat attempts/cowley-2024-02.yaml; ls docs/pilot-notes | grep -E "cowley|02"
```

```
<persisted-output>
Output too large (67.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1c8ef38-d6a9-4023-879e-ac74f134ff15/tool-results/b57eg2qoz.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md
| [000951](https://dandiarchive.org/dandiset/000951) | [Cowley et al. 2024](https://doi.org/10.1038/s41586-024-07451-8) | 4 (+5) | 2 (+1) | 2 (+3) | 2 (+5) | [`cowley-2024`](entries/cowley-2024) |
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
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01 knierim-2000-02; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; ls docs/pilot-notes | grep -- -02; cat summaries/amjad-2025-02.md 2>/dev/null; ls summaries | grep -- -02
```

```
<persisted-output>
Output too large (40.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1c8ef38-d6a9-4023-879e-ac74f134ff15/tool-results/b0bl9ku5q.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1c8ef38-d6a9-4023-879e-ac74f134ff15/tool-results/b0bl9ku5q.txt"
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
[... 646 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls docs/pilot-notes | grep cowley; ls attempts | grep cowley; head -3 docs/pilot-notes/amjad-2025-02.md docs/pilot-notes/zhu-2023-02.md docs/pilot-notes/yu-2016-02.md; grep -n '"000951"' -A25 targets/dandisets.json | head -40
```

```
cowley-2024-01.yaml
cowley-2024-02.yaml
==> docs/pilot-notes/amjad-2025-02.md <==
# amjad-2025, Amjad et al. 2025, second attempt

Seven claims reproduced, one partially, one not reproduced and four blocked,

==> docs/pilot-notes/zhu-2023-02.md <==
# zhu-2023, Zhu et al. 2023, second attempt

Seven claims reproduced on the dataset, four partially, seven not reproduced

==> docs/pilot-notes/yu-2016-02.md <==
# 000005, Yu et al. 2016, second attempt

Five claims reproduced, nine partially, six not reproduced and thirteen
4753:   "dandiset": "000951",
4754-   "name": "Dataset for Mapping model units to visual neurons reveals population code for social behavior",
4755-   "published_version": "0.240418.2218",
4756-   "asset_count": 1413,
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat attempts/cowley-2024-02.yaml
```

```
<persisted-output>
Output too large (60.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1c8ef38-d6a9-4023-879e-ac74f134ff15/tool-results/bdvbp0le8.txt

Preview (first 2KB):
schema_version: 3
id: cowley-2024-02
datasets:
- archive: dandi
  id: 000951
  version: 0.240418.2218
  doi: 10.48324/dandi.000951/0.240418.2218
  relation: primary
paper: doi:10.1038/s41586-024-07451-8
date: 2026-12-11
entry: cowley-2024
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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1c8ef38-d6a9-4023-879e-ac74f134ff15/tool-results/bdvbp0le8.txt"
}
```

```
1	schema_version: 3
2	id: cowley-2024-02
3	datasets:
4	- archive: dandi
5	  id: 000951
6	  version: 0.240418.2218
7	  doi: 10.48324/dandi.000951/0.240418.2218
8	  relation: primary
9	paper: doi:10.1038/s41586-024-07451-8
10	date: 2026-12-11
11	entry: cowley-2024
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-20
20	  runner:
[... 857 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/f1c8ef38-d6a9-4023-879e-ac74f134ff15/tool-results/bdvbp0le8.txt",
 "offset": 878
}
```

```
878	    reason: Agrees; the outcome matches its criterion and the printed numbers.
879	  - claim: extfig11-one-hot
880	    agrees: true
881	    outcome: not_reproduced
882	    reason: Agrees; the outcome matches its criterion and the printed numbers.
883	  - claim: fig4-single-inactivation-small
884	    agrees: true
885	    outcome: reproduced
886	    reason: Agrees; the outcome matches its criterion and the printed numbers.
887	  - claim: fig4bc-clip-contributors
888	    agrees: true
889	    outcome: not_reproduced
890	    reason: Agrees; the outcome matches its criterion and the printed numbers.
891	    response: 'Corrected the notes and the notebook 02 conclusion: LC13 does not contribute to angular velocity
892	      (0.04) under either reading; its sine change is -0.14, so it contributes to sine under reading a and
893	      not under reading b. The LC13 part fails either way. Outcome unchanged.'
894	  - claim: fig3g-size-encoders
895	    agrees: true
896	    outcome: partially_reproduced
897	    reason: Agrees; the outcome matches its criterion and the printed numbers.
[... 157 more lines not kept]
```

**Agent calls Bash**

```bash
cd  wc -w transcripts/cowley-2024/*-report.md claims/cowley-2024.yaml; cat docs/pilot-notes/zhu-2023-02.md; cat transcripts/cowley-2024/author-report.md
```

```
942 transcripts/cowley-2024/author-report.md
   665 transcripts/cowley-2024/author-revise-1-report.md
   512 transcripts/cowley-2024/author-revise-2-report.md
   490 transcripts/cowley-2024/claims-check-report.md
   694 transcripts/cowley-2024/claims-report.md
   802 transcripts/cowley-2024/reconcile-report.md
  1776 transcripts/cowley-2024/verifier-1-report.md
  1241 transcripts/cowley-2024/verifier-2-report.md
  9332 claims/cowley-2024.yaml
 16454 total
# zhu-2023, Zhu et al. 2023, second attempt

Seven claims reproduced on the dataset, four partially, seven not reproduced
and 23 blocked, 21 for missing data and two, `fig3e-medial-vs-lateral` and
`ed7d-dentate-no-localization`, as `metadata_insufficient`; the claim that
also uses the MouseLight database (`with_inputs`), `ed2-mouselight-divergent`,
is counted apart and blocked, as the ALM-recipient pons it needs is not in the
dataset and the NeuronBrowser database has no version that could be pinned.
Twelve outcomes rest on an assumption, most on the one the region claims
share: the dataset has no unit positions, so each unit is placed in the lobule
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/cowley-2024; cat claims-report.md claims-check-report.md reconcile-report.md author-revise-1-report.md author-revise-2-report.md
```

```
I wrote `claims/cowley-2024.yaml` with 36 claims, and the quote checker passes: 36 quotes, 12 statistical values, 0 problems. Nothing is committed.

**Text read.** I read the version of record from Europe PMC (PMC11136655): main text, Methods, the legends of Figures 1 to 5 and Extended Data Figures 1 to 12, and the data and code statements. The only supplement is the Supplementary Tables PDF, which lists the genetic lines. There is no PDF of the article, so I could not see the figure images, and no number in the file is read from a figure. The reference list is also missing from the text.

**Code read.** I read github.com/murthylab/one2one-mapping at commit 211e498. It holds the saved weights for 10 runs each of the three training methods: knockout (the paper's 1-to-1 network), dropout, and no knockout. It also has the network class, the code that rebuilds the male's view from tracking, the three simple stimuli, scripts for inactivating model units, and the simulations of Extended Data Figure 2. It has no training script, no data split, and no code for the behaviour statistics, the imaging analysis, the cumulative inactivation or the connectome analysis.

**Claims.**
- All 36 have a quote, 11 have statistics, 36 have a criterion and 12 have expected values.
- Data: 10 use the dataset alone and 14 use it with the released weights (`with_inputs`).
- 12 use other data (`elsewhere`):
  - 10 use only the released model or the simulation code, on the paper's synthetic stimuli.
  - 1 uses the FlyWire connectome, release 630.
  - 1 uses the blind and wild-type male data of the paper's refs. 9 and 52.

**Details the paper leaves open, and the readings named:**
- **Permutation test statistic:** difference of means, or difference of medians.
- **Held-out frames:** the train/test split is not published, so most frames are training frames for the released weights. Readings: (a) the released weights on 3-s windows drawn as the Methods describe; (b) networks retrained on a new spl
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -40 claims/cowley-2024.yaml; grep -n "^- id:\|^  id:\|figure:\|  source:" claims/cowley-2024.yaml | head -120
```

```
# Claims for Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow & Murthy (2024), Nature,
# "Mapping model units to visual neurons reveals population code for social behaviour",
# doi:10.1038/s41586-024-07451-8, on dandiset 000951 ("Dataset for Mapping model units to visual
# neurons reveals population code for social behavior"; behavioural and cell population imaging
# data of Drosophila melanogaster).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, as the open access JATS text from Europe PMC (PMC11136655):
# main text, Methods, the legends of Figures 1 to 5 and of Extended Data Figures 1 to 12, data and
# code availability. The supplement read is the Supplementary Tables PDF (41586_2024_7451_MOESM1_ESM;
# genetic lines of the silencing and imaging experiments). The figures themselves are not under
# paper/ (no PDF of the article), so no value below is read from a figure: values shown only in a
# figure (the R2 of Figure 1f, the correlations of Figure 1g,h and Extended Data Figure 4) have no
# expected number. The reference list is not in the text read; references cited by number (for
# example ref. 59 for the noise-corrected R2) are named by number.
#
# Code read. github.com/murthylab/one2one-mapping at commit 211e49886f74bd954866ded2474cace72187f4a6
# (2025-01-10), linked in Code availability. It holds the trained weights of the 10 knockout (KO),
# 10 dropout (DO) and 10 no-knockout (noKO) networks (saved_models/, Keras), the network class
[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "^| Dandiset\|^|---" README.md | head -3; sed -n 1,60p tools/readme_row.py; python - <<'E'
import yaml
c=yaml.safe_load(open('claims/cowley-2024.yaml'))
a=yaml.safe_load(open('attempts/cowley-2024-02.yaml'))
d={x['id']:x.get('data') for x in (c['claims'] if isinstance(c,dict) else c)}
for o in a['outcomes']: print(o['claim'],d.get(o['claim']),o['outcome'],o.get('blocked_by',''),o.get('assumed',''),o.get('seed_sensitive',''))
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
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/cowley-2024; head -c 3500 verifier-1-report.md; echo; echo ======; head -c 2500 verifier-2-report.md
```

```
**A. Outcomes** (36 claims in `cowley-2024.yaml`)

| claim | outcome | reason |
|---|---|---|
| methods-courtship-sessions | reproduced | NB01 cell 13: total 459, control 75, all 24 per-genotype counts match. |
| methods-courtship-frames | not_reproduced | NB01 cell 14: under all four readings the control share is 78 to 90% and LC9 is 59 to 86% (target 42 ± 4.2). LC9 is the lowest only under angle reading a. |
| fig1e-distance-changes | partially_reproduced | NB01 cell 16, difference of medians: LC10a, LC6 and LC26 are BH-significant in the stated direction, and LC9 has the stated sign (p 0.055). With the difference of means, none of the 23 types survives BH. |
| extfig1c-distance-values | not_reproduced | NB01 cell 17: LC10a +1.05 mm is within tolerance, but LC6 is −1.82 mm (outside −2.15 ± 0.215), and the largest decrease is LC26 (−2.08), not LC6. |
| extfig1c-blind-larger | blocked (data_missing) | The dandiset holds only the 23 LC lines and PDB-control (NB01 cell 3). The CSTul and blind sessions are not in it. |
| fig1e-sine-proportion | partially_reproduced | NB01 cell 18, difference of means, claim seed: 5 of 6 are significant (LPLC1 p 0.023, not significant after BH). Other seeds give 6 of 6 in 3 of 5, so this is borderline. |
| extfig1f-lc10a-lc9-less-song | reproduced | NB01 cell 19: all 6 comparisons are below control. |
| extfig1b-female-in-front | reproduced | NB01 cell 20: LC9, LC10a, LC10ad and LC21 are all below control (0.58 to 0.65 vs 0.685). None is significant, which the criterion does not require. |
| extfig1g-control-years | reproduced | NB01 cell 21, difference of means: only Pfast differs (p 0.032), the same under all 5 seeds. With medians nothing is significant, including Pfast. |
| fig1f-behaviour-prediction | not_reproduced | NB02 cell 7: forward R2 is 0.431, 0.426 and 0.444 across the three readings, all below 0.45. Lateral (0.16) is within tolerance, angular (0.09) is not. Forward under control-only is 0.006 short, so this is borderline (
[... 40 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/cowley-2024-02.md",
 "content": "# cowley-2024, Cowley et al. 2024, second attempt\n\nFour claims reproduced on the dataset, two partially, two not reproduced and\ntwo blocked, both as `metadata_insufficient`; the 14 claims that also use the\ntrained networks and stimuli of the paper's code repository (`with_inputs`)\nare counted apart, with five reproduced, one partially, three not reproduced\nand five blocked, all five as `metadata_insufficient`. The 12 claims on the\nreleased model, the simulation code, the FlyWire connectome or other\nsessions (`data: elsewhere`) are left out of the counts: three reproduced,\ntwo partially, five not reproduced and two blocked as `other`, the connectome\nclaim `fig5bc-connectome-sharing` and `extfig1c-blind-larger` as not\nattempted. Two outcomes rest on an assumption about the permutation statistic,\nwhich the paper does not name: `fig1e-distance-changes` on the difference of\nmedians and `extfig1g-control-years` on the difference of means, and no single\nstatistic makes these two and `fig1e-sine-proportion` all hold. Three outcomes\nare seed-sensitive. The first verification round agreed with 32 of the 36\noutcomes and gave `extfig1c-distance-values`, `fig3e-variance-decomposition`\nand `extfig2-simulation-recovery` as not reproduced where the record had\npartially reproduced, as none of their criteria names a partial case; the\nauthor took all three, and kept `extfig1c-blind-larger` blocked as `other`\nwhere the verifier gave `data_missing`. The second round agreed with all 36,\nasked that `fig1e-distance-changes` be marked as assumed, which was done, and\nnothing was proposed after it, so there was no third round. The attempt was\nmade blind to the first (cowley-2024-01), an author run logged as a failure\nwhose record has no verification rounds. It pins version 0.240418.2218, the\nonly published version; the paper cites none. The paper, Cowley, Calhoun,\nRangarajan, Ireland, Turner, Pillow and Murthy, \"Mapping model units to visual\nneurons reveals population code for social behaviour\" (Nature, 2024), silences\neach of 23 LC types in courting male flies, trains a network with knockout so\nthat each of its 23 units stands for one LC type and predicts the male's\nmovement and song from his reconstructed view, compares the units with\ntwo-photon imaging of LC neurons, and reports that visual features are\nencoded and behaviour driven by a distributed population code, with LC types\nsharing connections in the connectome. The claims were written from the\nversion of record without its figures; the code repository holds the trained\nweights of 10 knockout, 10 dropout and 10 no-knockout networks, but no\ntraining script, data split, imaging analysis or cumulative inactivation\n(CLIP) code. The session and genotype counts and the song and heading effects\nreproduce, and across types the network's predicted mean changes correlate\nwith the real ones (r 0.912 for forward velocity, 0.803 for sine song). The\nMethods' courtship criteria give 78.2% of control and 59.4% of LC9 frames\nagainst 70% and 42%. The network's forward velocity R2 is 0.431, below the\ntolerance of 0.45 to 0.55 under every reading and in two further draws of\ntest frames, which were mostly training frames for the released weights.\nAll-unit decoding beats every single unit, and single-unit inactivations stay\nbelow 0.30, but the one-hot examples, the CLIP contributors of Figures 4b, 4c,\n4e and 4f, the Figure 3d tuning examples and the Figure 3e interaction share\n(32.3% against 25 +- 2.5%) do not reproduce; the simulation claim holds under\none of 10 seeds. Round 1 found that the record gave partial outcomes the\ncriteria do not allow, that the imaging files' stimulus series were not shown,\nthat the angular target kept tracking jumps and that only one draw of test\nframes was used; in reply the imaging metadata of all 36 files were printed,\nthe angular R2 was computed without the jumps (0.121, still below 0.135), two\nnew draws were run, and the other size scale was added for Figures 3d and 3e\n(interaction share 44.5%). Round 2 found sentences the outputs did not\nsupport, among them the position range and the test minutes per type, which\nwere corrected. A blind reconciliation found all ten findings of the earlier\nattempt still present, added three of them to the record, and traced six\noutcome differences to the earlier attempt's choice of statistic, the random\ndraw, the test frames, and, for `extfig2-simulation-recovery`, an error in the\nearlier attempt, whose numpy rewrite departed from the published script. The\nnotebooks ran in 2, 30, 24 and 10 minutes at first and 341 s, 3,100 s, 1,933\ns and 716 s in the final run. The author's re-run in the first revision hit\nthe 2-hour command limit in notebook 04, and so did the reconciliation's\nrun, after which notebook 04 and the reconciliation notebook were run on\ntheir own, so there is no clean-run stamp.\n\nThe 36 two-photon imaging files do not say which LC type was imaged and hold\nno record of when each stimulus was shown: the 32 stimulus image series in\neach file are templates that all start at time 0 at 30 Hz, and the dF/F trace\nis split into 108 to 173 unlabelled segments, so no imaging claim can be\ntested (major). The dF/F is sampled at 30 Hz where the paper imaged at 50 Hz,\nthe subject ids are recording dates (27 for 36 files, where the paper reports\n25 flies), the single ROI mask covers the whole 256 x 256 frame, and 7 of 36\nfiles have backward timestamps. 459 of the 1,413 assets are NWB files of\n187,360 bytes, one beside each courtship file, with metadata and no data. The\njoint positions are labelled meters but hold millimetres (2.1 to 42.8). The\nsong-label series states 30 Hz but holds two labels per behaviour frame in\nmost sessions, runs on in 108 sessions to about 11.8 times the track duration,\nand is described as holding NaN though it is int64. The male angular velocity\nexceeds 90 degrees per bin in 449 of 459 sessions, consistent with head and\ntail swaps, and these frames are not marked. The deposited images draw the\nfemale wider than the Methods' size scale allows (median ratio 1.63 to 1.72),\nas the repository's code does; the test split behind the network results is\nnot published; and the repository has no code for the static bank of Figure\n3c-e. Questions are put to the paper's authors on the permutation statistic,\nthe selection of courtship frames, how a unit's contribution is taken from the\nCLIP order, whether the angular jumps were removed, and whether the test\nwindows and the code that drew the static bank and simple sequences can be\nreleased.\n\nThe author's points on the protocol: the paper's network files no longer load\nin current Keras, so the network was evaluated from its weights in numpy and\nKeras 3; the check flags any `Image.open` call as reading a figure, where here\nthe images are the network's input stimuli; the five-seed rule does not fit a\nsample of test frames too slow to redraw five times, and half of the windows\nwere redrawn; for `data: elsewhere` claims whose data are not known to be\npublic the protocol forbids `data_missing` and no other reason fits, so\n`other` was used; the simulation criterion does not say how to take the\noutcome over seeds; and neither the paper nor the protocol says whether the\npermutation p-value is (k+1)/(n+1) or k/n.\n"
}
```

```
File created successfully at: docs/pilot-notes/cowley-2024-02.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  cat > summaries/cowley-2024-02.md <<'E'
The behavioural side of the paper held up in part, the comparison of model units with recorded LC neurons could not be tested, and several unit-level results did not reproduce. Across the 23 silenced LC types the network tracked how mean behaviour changed (r 0.912 for forward velocity), but its frame-by-frame forward velocity fell short of the paper's (R2 0.431), on test frames that were probably training data since the split is not published. The imaging comparison was blocked because the imaging files name neither the LC type nor when each stimulus was shown. A distributed population code and small single-unit inactivation effects reproduced, but the tuning examples, variance shares and per-unit contributions did not, and the silencing effects depend on a permutation statistic the paper does not name.
E
wc -w summaries/cowley-2024-02.md; git status --short
```

```
129 summaries/cowley-2024-02.md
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
?? docs/pilot-notes/cowley-2024-02.md
?? scripts
?? summaries/cowley-2024-02.md
```

**Agent calls Bash**

```bash
cd  cat > summaries/cowley-2024-02.md <<'E'
The network's behavioural predictions held up in part, the comparison of model units with recorded LC neurons could not be tested, and several unit-level results did not reproduce. Across the 23 silenced LC types the network tracked how mean behaviour changed (r 0.912 for forward velocity), but its frame-by-frame forward velocity fell short (R2 0.431), on test frames that were probably training data, as the split is not published. The imaging comparison was blocked because the imaging files name neither the LC type nor when each stimulus was shown. The distributed population code and small single-unit inactivation effects reproduced, but the tuning examples and per-unit contributions did not. The silencing effects on behaviour depend on an unnamed test statistic.
E
wc -w summaries/cowley-2024-02.md
```

```
119 summaries/cowley-2024-02.md
```

**Agent calls Bash**

```bash
cd  sed -i 's/The silencing effects on behaviour depend on an unnamed test statistic\./The silencing effects depend on a test statistic the paper does not name./' summaries/cowley-2024-02.md; wc -w summaries/cowley-2024-02.md; cat summaries/cowley-2024-02.md
```

```
121 summaries/cowley-2024-02.md
The network's behavioural predictions held up in part, the comparison of model units with recorded LC neurons could not be tested, and several unit-level results did not reproduce. Across the 23 silenced LC types the network tracked how mean behaviour changed (r 0.912 for forward velocity), but its frame-by-frame forward velocity fell short (R2 0.431), on test frames that were probably training data, as the split is not published. The imaging comparison was blocked because the imaging files name neither the LC type nor when each stimulus was shown. The distributed population code and small single-unit inactivation effects reproduced, but the tuning examples and per-unit contributions did not. The silencing effects depend on a test statistic the paper does not name.
```

**Agent calls Bash**

```bash
cd  sed -i 's/ frame-by-frame forward velocity fell short (R2 0.431), on test frames that were probably training data, as the split is not published\./ frame-by-frame forward velocity fell short (R2 0.431), on test frames that were probably training data, since no split is published./; s/The silencing effects depend on a test statistic the paper does not name\./The silencing effects depend on an unnamed test statistic./' summaries/cowley-2024-02.md; wc -w summaries/cowley-2024-02.md
```

```
116 summaries/cowley-2024-02.md
```

**Agent**

I wrote both files. No other files changed and nothing is committed. The note's heading marks this as a second attempt. The attempt was made without seeing the first one (cowley-2024-01), and the reconciliation run that compared the two hit the 2-hour command limit, so the entry has no clean-run stamp. The note says this.

**docs/pilot-notes/cowley-2024-02.md**

# cowley-2024, Cowley et al. 2024, second attempt

Four claims reproduced on the dataset, two partially, two not reproduced and two blocked, both as `metadata_insufficient`; the 14 claims that also use the trained networks and stimuli of the paper's code repository (`with_inputs`) are counted apart, with five reproduced, one partially, three not reproduced and five blocked, all five as `metadata_insufficient`. The 12 claims on the released model, the simulation code, the FlyWire connectome or other sessions (`data: elsewhere`) are left out of the counts: three reproduced, two partially, five not reproduced and two blocked as `other`, the connectome claim `fig5bc-connectome-sharing` and `extfig1c-blind-larger` as not attempted. Two outcomes rest on an assumption about the permutation statistic, which the paper does not name: `fig1e-distance-changes` on the difference of medians and `extfig1g-control-years` on the difference of means, and no single statistic makes these two and `fig1e-sine-proportion` all hold. Three outcomes are seed-sensitive. The first verification round agreed with 32 of the 36 outcomes and gave `extfig1c-distance-values`, `fig3e-variance-decomposition` and `extfig2-simulation-recovery` as not reproduced where the record had partially reproduced, as none of their criteria names a partial case; the author took all three, and kept `extfig1c-blind-larger` blocked as `other` where the verifier gave `data_missing`. The second round agreed with all 36, asked that `fig1e-distance-changes` be marked as assumed, which was done, and nothing was proposed after it, so there was no third round. The attempt was made blind to the first (cowley-2024-01), an author run logged as a failure whose record has no verification rounds. It pins version 0.240418.2218, the only published version; the paper cites none. The paper, Cowley, Calhoun, Rangarajan, Ireland, Turner, Pillow and Murthy, "Mapping model units to visual neurons reveals population code for social behaviour" (Nature, 2024), silences each of 23 LC types in courting male flies, trains a network with knockout so that each of its 23 units stands for one LC type and predicts the male's movement and song from his reconstructed view, compares the units with two-photon imaging of LC neurons, and reports that visual features are encoded and behaviour driven by a distributed population code, with LC types sharing connections in the connectome. The claims were written from the version of record without its figures; the code repository holds the trained weights of 10 knockout, 10 dropout and 10 no-knockout networks, but no training script, data split, imaging analysis or cumulative inactivation (CLIP) code. The session and genotype counts and the song and heading effects reproduce, and across types the network's predicted mean changes correlate with the real ones (r 0.912 for forward velocity, 0.803 for sine song). The Methods' courtship criteria give 78.2% of control and 59.4% of LC9 frames against 70% and 42%. The network's forward velocity R2 is 0.431, below the tolerance of 0.45 to 0.55 under every reading and in two further draws of test frames, which were mostly training frames for the released weights. All-unit decoding beats every single unit, and single-unit inactivations stay below 0.30, but the one-hot examples, the CLIP contributors of Figures 4b, 4c, 4e and 4f, the Figure 3d tuning examples and the Figure 3e interaction share (32.3% against 25 +- 2.5%) do not reproduce; the simulation claim holds under one of 10 seeds. Round 1 found that the record gave partial outcomes the criteria do not allow, that the imaging files' stimulus series were not shown, that the angular target kept tracking jumps and that only one draw of test frames was used; in reply the imaging metadata of all 36 files were printed, the angular R2 was computed without the jumps (0.121, still below 0.135), two new draws were run, and the other size scale was added for Figures 3d and 3e (interaction share 44.5%). Round 2 found sentences the outputs did not support, among them the position range and the test minutes per type, which were corrected. A blind reconciliation found all ten findings of the earlier attempt still present, added three of them to the record, and traced six outcome differences to the earlier attempt's choice of statistic, the random draw, the test frames, and, for `extfig2-simulation-recovery`, an error in the earlier attempt, whose numpy rewrite departed from the published script. The notebooks ran in 2, 30, 24 and 10 minutes at first and 341 s, 3,100 s, 1,933 s and 716 s in the final run. The author's re-run in the first revision hit the 2-hour command limit in notebook 04, and so did the reconciliation's run, after which notebook 04 and the reconciliation notebook were run on their own, so there is no clean-run stamp.

The 36 two-photon imaging files do not say which LC type was imaged and hold no record of when each stimulus was shown: the 32 stimulus image series in each file are templates that all start at time 0 at 30 Hz, and the dF/F trace is split into 108 to 173 unlabelled segments, so no imaging claim can be tested (major). The dF/F is sampled at 30 Hz where the paper imaged at 50 Hz, the subject ids are recording dates (27 for 36 files, where the paper reports 25 flies), the single ROI mask covers the whole 256 x 256 frame, and 7 of 36 files have backward timestamps. 459 of the 1,413 assets are NWB files of 187,360 bytes, one beside each courtship file, with metadata and no data. The joint positions are labelled meters but hold millimetres (2.1 to 42.8). The song-label series states 30 Hz but holds two labels per behaviour frame in most sessions, runs on in 108 sessions to about 11.8 times the track duration, and is described as holding NaN though it is int64. The male angular velocity exceeds 90 degrees per bin in 449 of 459 sessions, consistent with head and tail swaps, and these frames are not marked. The deposited images draw the female wider than the Methods' size scale allows (median ratio 1.63 to 1.72), as the repository's code does; the test split behind the network results is not published; and the repository has no code for the static bank of Figure 3c-e. Questions are put to the paper's authors on the permutation statistic, the selection of courtship frames, how a unit's contribution is taken from the CLIP order, whether the angular jumps were removed, and whether the test windows and the code that drew the static bank and simple sequences can be released.

The author's points on the protocol: the paper's network files no longer load in current Keras, so the network was evaluated from its weights in numpy and Keras 3; the check flags any `Image.open` call as reading a figure, where here the images are the network's input stimuli; the five-seed rule does not fit a sample of test frames too slow to redraw five times, and half of the windows were redrawn; for `data: elsewhere` claims whose data are not known to be public the protocol forbids `data_missing` and no other reason fits, so `other` was used; the simulation criterion does not say how to take the outcome over seeds; and neither the paper nor the protocol says whether the permutation p-value is (k+1)/(n+1) or k/n.

**summaries/cowley-2024-02.md**

The network's behavioural predictions held up in part, the comparison of model units with recorded LC neurons could not be tested, and several unit-level results did not reproduce. Across the 23 silenced LC types the network tracked how mean behaviour changed (r 0.912 for forward velocity), but its frame-by-frame forward velocity fell short (R2 0.431), on test frames that were probably training data, since no split is published. The imaging comparison was blocked because the imaging files name neither the LC type nor when each stimulus was shown. The distributed population code and small single-unit inactivation effects reproduced, but the tuning examples and per-unit contributions did not. The silencing effects depend on an unnamed test statistic.

## End of run

18 turns, 2 minutes, $1.14 at API prices, result: success.
