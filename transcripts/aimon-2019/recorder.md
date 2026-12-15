# aimon-2019 · recorder · run 49529035191

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; echo; python tools/readme_row.py aimon-2019; echo; ls transcripts/aimon-2019/; cat attempts/aimon-2019-01.yaml; cat claims/aimon-2019.yaml
```

```
<persisted-output>
Output too large (95.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b35fa61b-3c50-4a7a-9124-56d88973f1b3/tool-results/bjjk5rxk8.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
docs/pilot-notes/alvarez-estevez-2022-01.md

| [CRCNS:fly-1](http://crcns.org/data-sets/ia/fly-1) | [Aimon et al. 2019](https://doi.org/10.1371/journal.pbio.2006732) | 4 | 0 | 0 | 21 | [`aimon-2019`](entries/aimon-2019) |

author-report.md
author-revise-1-report.md
author-revise-1.md
author-revise-2-report.md
author-revise-2.md
author-revise-3-report.md
author-revise-3.md
author.md
[... 42 more lines not kept]
```

**Agent calls Bash**

```bash
cd docs/pilot-notes; for f in adams-2017-01 alasfour-2024-01 allen-2026-01 alonso-2020-01 alvarez-estevez-2022-01; do echo "=== $f"; cat $f.md; done; cat knierim-2000-02.md | head -5
```

```
<persisted-output>
Output too large (34.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b35fa61b-3c50-4a7a-9124-56d88973f1b3/tool-results/bjr3xxquu.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b35fa61b-3c50-4a7a-9124-56d88973f1b3/tool-results/bjjk5rxk8.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/alasfour-2024-01.md
3	docs/pilot-notes/allen-2026-01.md
4	docs/pilot-notes/alonso-2020-01.md
5	docs/pilot-notes/alvarez-estevez-2022-01.md
6	
7	| [CRCNS:fly-1](http://crcns.org/data-sets/ia/fly-1) | [Aimon et al. 2019](https://doi.org/10.1371/journal.pbio.2006732) | 4 | 0 | 0 | 21 | [`aimon-2019`](entries/aimon-2019) |
8	
9	author-report.md
10	author-revise-1-report.md
11	author-revise-1.md
12	author-revise-2-report.md
13	author-revise-2.md
14	author-revise-3-report.md
15	author-revise-3.md
16	author.md
17	claims-check-report.md
18	claims-check.md
19	claims-report.md
20	claims.md
[... 754 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b35fa61b-3c50-4a7a-9124-56d88973f1b3/tool-results/bjjk5rxk8.txt",
 "offset": 775,
 "limit": 700
}
```

```
775	  results:
776	  - claim: methods-photobleaching
777	    agrees: true
778	    outcome: reproduced
779	    reason: 'Agrees, with one correction to the stated reason. The numbers come from the data: fly1.raw_window_means
780	      sums every voxel of each frame of the decompressed raw stream before any detrending, as the criterion requires,
781	      and the a_1s means recomputed from the per-fly values of cell 7 are 11.73% for ArcLight and 14.47% for all 18
782	      GCaMP6 flies, matching the record, as does the 20x set at 19.42%. Reading (a) with 1 s means and all GCaMP6
783	      recordings are among the readings the claims file lists in advance, and both means are within tolerance under
784	      that one reading, so the claim passes; the pass does not depend on taking GSB1 to GSB7 as 20x. ArcLight fails
785	      the other three readings and the 20x-by-folder set fails a_1s, all reported openly. The only choice outside
786	      the criterion, leaving AOL1, GOL5 and GOL7 out of reading (a), is justified by their dark first second; with
787	      GOL5 put back at its light-on value of -32.8% all GCaMP6 becomes about 12.0% and the 20x set about 15.1%, both
788	      still inside, and ArcLight would leave tolerance only if AOL1 were below about -16.7%, which its 5 s readings
789	      (+8.6% and +9.5%) make unlikely. The 0.5 cut-off is far from the values it separates. Correction: the reason
790	      says both halves run in about ten minutes, but the re-executed notebook shows 4.3 min for ArcLight, 69.0 min
791	      for GCaMP6 and 73.4 min in all; the README, the outcome notes and cell 9 repeat the unsupported times and
792	      should give the time the run took and say that it depends on download speed. Reproduced still holds, as the
793	      full run finished and produced every value the criterion needs, though if the 60-minute limit applies to the
794	      re-execution itself, that run went over it. Caveats to keep in the record: the N here (18 GCaMP6 a
[... 607 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b35fa61b-3c50-4a7a-9124-56d88973f1b3/tool-results/bjr3xxquu.txt"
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
[... 475 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -B2 -A10 '"fly-1"\|fly-1' targets/dandisets.json | head -40; wc -w transcripts/aimon-2019/*-report.md
```

```
842 transcripts/aimon-2019/author-report.md
  740 transcripts/aimon-2019/author-revise-1-report.md
  507 transcripts/aimon-2019/author-revise-2-report.md
  293 transcripts/aimon-2019/author-revise-3-report.md
  467 transcripts/aimon-2019/claims-check-report.md
  682 transcripts/aimon-2019/claims-report.md
 1480 transcripts/aimon-2019/verifier-1-report.md
 1070 transcripts/aimon-2019/verifier-2-report.md
  753 transcripts/aimon-2019/verifier-3-report.md
 6834 total
```

**Agent calls Bash**

```bash
cd  grep -n -i 'aimon\|crcns' targets/dandisets.json | head; python -c "
import json;d=json.load(open('targets/dandisets.json'));print(type(d), list(d)[:5] if isinstance(d,dict) else d[0])"
```

```
<class 'dict'> ['schema_version', 'generated', 'source', 'counts', 'targets']
```

**Agent calls Bash**

```bash
cd  python -c "
import json;d=json.load(open('targets/dandisets.json'));t=d['targets'];print(d['source'],d['counts']);print(t[0] if isinstance(t,list) else list(t.items())[0])
s=json.dumps(t).lower();print('fly-1' in s, 'aimon' in s, '2006732' in s)"
```

```
https://api.dandiarchive.org/api {'public_dandisets': 691, 'with_a_paper': 374, 'with_a_published_version': 325, 'papers': 387, 'converted_by_catalystneuro': 52}
{'dandiset': '000003', 'name': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'published_version': '0.261122.2143', 'asset_count': 101, 'size_gb': 1887.65, 'data_standards': ['Neurodata Without Borders (NWB)'], 'species': ['Mus musculus - House mouse'], 'approaches': ['behavioral approach', 'electrophysiological approach'], 'papers': [{'doi': '10.1016/j.neuron.2016.12.011', 'title': 'Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells', 'relation': 'IsDescribedBy', 'resource_type': 'JournalArticle', 'preprint': False}], 'catalystneuro': ['contributor Baker, Cody of CatalystNeuro']}
False False False
```

**Agent**

No entry for CRCNS fly-1 in `targets/dandisets.json`, so the notes won't carry the CatalystNeuro opener. Reading the reports now.

**Agent calls Bash**

```bash
cd transcripts/aimon-2019; for f in author-report author-revise-1-report author-revise-2-report author-revise-3-report; do echo "=== $f"; cat $f.md; done
```

```
=== author-report
I finished steps 1 to 6 for aimon-2019. Of the 25 claims, 4 were tested: 3 reproduced (two of them resting on stated assumptions) and 1 not reproduced. The other 21 are blocked. `entry.py all` passes with 0 errors (notebook run 659 s), and the handover is in `executed/aimon-2019/handover/`. Nothing is committed.

## 1. Outcomes

| Claim | Outcome |
|---|---|
| s2-psf-resolution | reproduced, using the paper's own bead widths in S1 Data (`data: elsewhere`) |
| walk-global-r2 | reproduced: mean R2 0.379 with the hand-annotated walk column (5 flies); 0.373 with the sum of the ball columns (6 flies) |
| fig5-turning-components-r | reproduced, assumed: R 0.518 for the claw-like components and 0.524 for the inverted V ones |
| fig5-v-precedes-lag | not reproduced, assumed: the V component leads in both pairs, but the mean lag is 155 ms against 68 ± 11 |
| methods-photobleaching | blocked, too_large: about 215 GB of raw volumes, estimated at about 55 min on top of an 11-min notebook |
| fig2c, s9, fig2a, groom-local, fig2b, fig4, s14, s14c, s17, fig6b, s22, s23, fig8, s25, s28 | blocked, metadata_insufficient |
| norpa, cha-walk-r2, s18-cha, th-walk-locked, thddc, s26 | blocked, data_missing |
| s27-two-photon-comparison | blocked, other: the source of the two-photon data cannot be identified |

## 2. Dataset, assumptions, questions

**Version.** CRCNS has one published state of fly-1 (descriptor v0.51, the one the paper's DOI points to), recorded as `unversioned`. The notebook prints the MD5 sums of the files it reads in full.

[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/aimon-2019; head -c 5000 verifier-1-report.md; echo; echo =====; head -c 3500 verifier-2-report.md; echo ====; head -c 2000 verifier-3-report.md
```

```
**A. Outcome per claim** (27 claims in `aimon-2019.yaml`)

| Claim | My outcome | Reason |
|---|---|---|
| s2-psf-resolution | reproduced | Cell 25: the S1 Data bead widths fall inside the widened ranges for both objectives and both axes, and width rises with distance (ρ 0.92–0.99). I re-parsed the xlsx and the values match. These are the paper's own numbers, not CRCNS data (`data: elsewhere`). |
| methods-photobleaching | blocked (too_large), but partly testable | Cell 31 estimates 64 min for 215 GB, against a 60-min limit; the whole notebook took 11.1 min. The ArcLight half (6 files, about 32 GB, about 10 min at the measured 56 MB/s) and the 20x GCaMP6 reading both fit in time and were not run (problem 3). |
| fig2c-stimulus-regions | blocked (metadata_insufficient) | Cell 14: there are only fly landmarks and a background tif, with a different number of z-layers (34–37 against 9–11) and no transform or region masks. GOL8/TemplateAlignment.tar.gz was not opened (problem 4). |
| s9-calcium-voltage-similar | blocked (metadata_insufficient) | Depends on fig2c. |
| fig2a-walk-global-increase | blocked (metadata_insufficient) | Needs the 12 region averages. The variant without regions (cell 35) gives global walk minus rest positive in 4 of 5 flies (GSB7 −0.006). That is not the criterion. |
| walk-global-r2 | reproduced | Cell 32: reading (a), the annotated walk column, gives mean R² 0.379 (SD 0.207, N = 5). Reading (c), the sum of the ball columns, gives 0.373 (SD 0.193, N = 6). Both are within 0.37 ± 0.19. |
| norpa-walk-increase | blocked (data_missing) | Confirmed: no norpA fly in Renaming_notes or anywhere in the bucket listing. |
| groom-local-activation | blocked (metadata_insufficient) | Needs the small-region masks. |
| cha-walk-r2 | blocked (data_missing) | Confirmed: there is no Cha-Gal4-only behaving fly. Cha+GMR57C10 appears only in the odor/light flies (GOL1, 6, 7). |
| th-walk-locked | blocked (data_missing) | Confirmed in the listing: TGSB1/2 hold only r
[... 86 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c '^- id:' claims/aimon-2019.yaml; grep -c '^- claim:' attempts/aimon-2019-01.yaml; sed -n 1,60p tools/readme_row.py | head -60; ls entries/aimon-2019; grep -n -i 'aimon\|fly-1' -r README.md | head
```

```
27
27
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
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/aimon-2019; grep -n '^[0-9]\+\. \*\*' verifier-1-report.md verifier-2-report.md | cut -c1-250
```

```
verifier-1-report.md:35:1. **[affects a conclusion] Lag tested on the wrong indicator** (fig5-v-precedes-lag, cells 41–43). The paper's 68 ms (N = 6 pairs) is for GCaMP6f. The only GCaMP6f flies with behaviour files are GSB4, GSB5 and GSB7; three fli
verifier-1-report.md:39:2. **[affects a conclusion] Shapes judged in one fly only** (fig5-turning-components-r, cells 37–40). Claw and V shapes are taken from the code's colours for GSB2 alone. Maps of the other flies were plotted but not judged, and
verifier-1-report.md:42:3. **[affects a conclusion] Photobleaching marked too large when part of it fits** (methods-photobleaching, cells 27 and 31). The cost estimate uses a 36 s window for every recording, the worst case. Reading (a) needs about 30
verifier-1-report.md:45:4. **[may affect several conclusions] Two archive files never inspected** (cells 3 and 14).
verifier-1-report.md:48:5. **[does not affect a conclusion] The all-voxel R² is not an independent check** (cell 32). The all-voxel mean is the masked mean times a constant (voxels outside the mask are zero), so its R² is identical by construction. I
verifier-1-report.md:49:6. **[does not affect a conclusion] Wrong block reasons.** fig6b should be data_missing (no components for TGSB1/2), not metadata_insufficient. s28 is closer to too_large / methods_underspecified.
verifier-1-report.md:50:7. **[does not affect a conclusion] Clock offsets** (cell 34). R² peaks at +0.6 s in GSB2 and +2.3 s in GSB7, which suggests misalignment. The R² readings stay within tolerance anyway.
verifier-1-report.md:51:8. **[does not affect a conclusion] Half-maximum threshold** (cell 35). The variant uses half of each column's maximum as the walk threshold instead of a value separating the annotated levels. It is a variant only.
verifier-1-report.md:52:9. **Helpers on synthetic inputs** (my own check):
```

**Agent calls Bash**

```bash
cd  mkdir -p summaries; cat > summaries/aimon-2019-01.md <<'EOF'
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning left or right, with the inverted V components leading the claw-like ones, held up in this data. The turning results take the component shapes from the colours in the authors' code, and the lead rests on 2 of the paper's 6 component pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are missing too, among them the norpA, Cha-Gal4 and GFP control flies and the behaviour of the dopamine-neuron flies. Photobleaching and the point spread function, two methods details, held up.
EOF
wc -w summaries/aimon-2019-01.md
```

```
132 summaries/aimon-2019-01.md
```

**Agent calls Bash**

```bash
cd  cat > summaries/aimon-2019-01.md <<'EOF'
Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.
EOF
wc -w summaries/aimon-2019-01.md
```

```
118 summaries/aimon-2019-01.md
```

**Agent**

Summary written (118 words). Now writing the notes file.

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/aimon-2019-01.md",
 "content": "# aimon-2019, Aimon et al. 2019\n\nFour claims reproduced on the dataset and 21 blocked, 14 for insufficient\nmetadata and seven for missing data; the two claims on data elsewhere are\ncounted apart, with `s2-psf-resolution`, tested on the paper's own bead widths\nin S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the\ntwo-photon data of Mann and colleagues cannot be identified. Two outcomes rest\non an assumption: `fig5-turning-components-r` and `fig5-v-precedes-lag` take\nthe inverted V and claw-like shapes from the colours the paper's code gives the\ncomponents, as the shapes could not be judged from the maps. The first\nverification round agreed with 25 of the 27 outcomes and gave\n`fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag`\nas blocked where the record had reproduced and not reproduced; the author kept\nthe first, and with saved checkpoint copies of the turning notebooks that\ncolour three more flies changed the second to reproduced (assumed). The second\nround agreed with 25 outcomes, would have rated `fig5-v-precedes-lag`\npartially reproduced, which the author kept as reproduced with the\ndisagreement recorded, and held that `methods-photobleaching` had not been\nshown too large; the author proposed reproduced, and a third round reviewed\nthat one claim and agreed. CRCNS has one published state of fly-1, recorded as\n`unversioned`. The paper, Aimon, Katsuki, Jia, Grosenick, Broxton, Deisseroth,\nSejnowski and Greenspan, \"Fast near-whole-brain imaging in adult Drosophila\nduring responses to stimuli and behavior\" (PLoS Biology 17(2):e2006732),\nimages head-fixed flies on a ball with a light field microscope, with GCaMP6\nand ArcLight under pan-neuronal and restricted drivers, and reports regional\nresponses to odor and UV light, a global increase of activity with walking,\nlocal activation with grooming, antisymmetric patterns with turning, PCA/ICA\ncomponents that match anatomy and track turning, dopaminergic maps matching\nPPL1 neurons, and voltage components with slow state switches and fast\nactivity. The claims were written from the version of record and S1 Data, and\nthe paper's code (sophie63/FlyLFM) was read for method details but not run.\nGlobal Delta F/F is correlated with walking at mean R2 0.379 (SD 0.207, five\nflies with hand annotation), inside 0.37 +/- 0.19, and 0.434 with each fly's\nR2 at its best time shift, though R2 peaks at +2.3 s in GSB7. The turning\ncomponents give mean R 0.622 over 8 claw-like and 0.610 over 3 inverted V\ncomponents, and in the two GCaMP6f pairs that could be formed the V component\nleads by 100 and 51 ms, mean 75.5 ms against 68 ms; the paper has six pairs,\nover all six coloured pairs the mean is 93.5 ms, outside, and with the labels\nswapped the claw-like component would lead. Photobleaching after 30 s is 14.5%\nfor 18 GCaMP6 flies and 11.7% for 5 ArcLight flies under reading (a) with 1 s\nmeans, both inside, but ArcLight is inside under one reading of four, at about\nhalf the paper's value. Every claim that needs a brain region (Figure 2, the\ncomponent sorting of Figure 4 and S14 to S17 Figs, the counts of S22 Fig, the\nArcLight comparisons and Figure 8) is blocked, and the norpA, Cha-Gal4, TH-Gal4\nand TH and DDC claims lack their flies or their behaviour. The author's work\nran from 02:20 to about 03:28 UTC, and each full run of the first notebook took\n11 to 15 min, mostly streaming 38 GB, with peak memory 3.4 GB; two development\nruns failed on bugs in the notebook, both fixed. In the first revision a run of\nall 26 photobleaching flies (about 230 GB) timed out at 60 minutes, so the claim\nstayed blocked until round 2. The run reviewed in round 3 took 73.4 min, over\nthe 60-minute limit, and the run kept with the record 13.2 min, as the read time\ndepends on the download speed from the archive; at the end the main notebook ran\nin 625 s and `photobleaching.ipynb` in 794 s.\n\nThe TemplateAlignment folders hold the landmark coordinates in each fly's\nbackground volume and that volume, but not the template's landmarks, the\ntransform or the region masks in the fly's space, and the background volumes\n(30 to 37 layers) do not match the layers of the same flies' preprocessed\nvolumes (9 to 11), with no mapping given, so no voxel or component can be\nassigned to a brain region, which blocks 14 claims (major). Recordings the\npaper analyses are not in the dataset: the norpA fly, the Cha-Gal4 behaving\nfly, the GFP controls, the TH-Gal4 and DDC-Gal4 ArcLight flies and the bead\nrecordings, and the two TH-Gal4-only flies have neither behaviour nor\ncomponents; seven claims are blocked for this (major). The deposited component\nsets hold every ICA component (118 to 236 per ArcLight fly) with no label for\nwhich are activity-related, while the paper counts 28 to 77 per ArcLight fly\n(major). The descriptor gives the ball columns as forward speed, right turning\nand left turning, but in GSB2 to GSB5 and GSB7 columns 1 and 2 are almost never\nhigh together (0 to 3.4% of samples) while column 3 is high with either, which\nfits columns 1 and 2 being turning and column 3 forward speed, as the paper's\ncode uses them (major). Five behaving flies have no behaviour file, three have\nno hand annotation, and in GSB2 the groom and rest columns are all zero (major).\nFor GSB1 to GSB5 the preprocessed and component series hold 1.8 to 2.9 times as\nmany frames as the raw volumes, as the fluorescence was interpolated onto the\nbehaviour video's time stamps, which the dataset does not say, and the video\ntime stamps are not deposited (major). Four raw volume files store time in the\nthird axis, and every header gives voxel size 1 and time step 0 or 1; GSB1 to\nGSB4 have two behaviour columns the descriptor does not describe; AOL1a, GOL5a\nand GOL7 begin with the excitation light off; TDGSB2_psfproj_dff_kfAvROI.mat is\nnot described; and the Renaming notes head a 20x NA 1.0 group \"20X_NA1.5\" (all\nminor). In the paper's code the lag is one sample short of the cross-correlation\nlag, 10 ms at 0.01 s per sample, and the saved turning notebooks carry names\nthat do not match the fly they load, so which code made Figure 5 is unclear.\nTwo questions are put to the paper's authors: which components are the inverted\nV and claw-like ones and which six GCaMP6f pairs give the 68 ms lag, and whether\nthe template landmarks or transform, or the region masks in each fly's space,\ncould be published. One question went to a reader in `questions/aimon-2019.yaml`,\nwhether the lag criterion is limited to GCaMP6f flies, as the paper's sentence is.\n\nThe author's points on the protocol: its rule against reading local paths\nconflicts with the S1 Data sheet under `paper/`, which was streamed from the\njournal by its DOI; the entry check flags `tifffile.imread` as reading an image\nwhen the file is a data volume, so only its shape was read; it does not cover\nthe paper's code fixing a visual judgement for one fly only, and those labels\nwere taken as an assumption; it gives no rule for how far below 60 min a\n`too_large` estimate must be, when the estimate varied from 55 to 75 min between\nruns; and it has no category for an outside source the paper needs, the\ntemplate, when the paired files that would make it usable are missing, so those\nclaims were blocked as `metadata_insufficient`.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  git status --short; grep -n -i 'rather\|—' docs/pilot-notes/aimon-2019-01.md summaries/aimon-2019-01.md
```

```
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
?? docs/pilot-notes/aimon-2019-01.md
?? scripts
?? summaries/aimon-2019-01.md
```

**Agent**

I wrote two new files, `docs/pilot-notes/aimon-2019-01.md` and `summaries/aimon-2019-01.md`, and changed nothing else. The summary is 118 words. CRCNS fly-1 has no entry in `targets/dandisets.json`, so the notes leave out the CatalystNeuro opening sentence. Nothing is committed.

# aimon-2019, Aimon et al. 2019

Four claims reproduced on the dataset and 21 blocked, 14 for insufficient metadata and seven for missing data; the two claims on data elsewhere are counted apart, with `s2-psf-resolution`, tested on the paper's own bead widths in S1 Data, reproduced and `s27-two-photon-comparison` blocked, as the two-photon data of Mann and colleagues cannot be identified. Two outcomes rest on an assumption: `fig5-turning-components-r` and `fig5-v-precedes-lag` take the inverted V and claw-like shapes from the colours the paper's code gives the components, as the shapes could not be judged from the maps. The first verification round agreed with 25 of the 27 outcomes and gave `fig5-turning-components-r` as partially reproduced and `fig5-v-precedes-lag` as blocked where the record had reproduced and not reproduced; the author kept the first, and with saved checkpoint copies of the turning notebooks that colour three more flies changed the second to reproduced (assumed). The second round agreed with 25 outcomes, would have rated `fig5-v-precedes-lag` partially reproduced, which the author kept as reproduced with the disagreement recorded, and held that `methods-photobleaching` had not been shown too large; the author proposed reproduced, and a third round reviewed that one claim and agreed. CRCNS has one published state of fly-1, recorded as `unversioned`. The paper, Aimon, Katsuki, Jia, Grosenick, Broxton, Deisseroth, Sejnowski and Greenspan, "Fast near-whole-brain imaging in adult Drosophila during responses to stimuli and behavior" (PLoS Biology 17(2):e2006732), images head-fixed flies on a ball with a light field microscope, with GCaMP6 and ArcLight under pan-neuronal and restricted drivers, and reports regional responses to odor and UV light, a global increase of activity with walking, local activation with grooming, antisymmetric patterns with turning, PCA/ICA components that match anatomy and track turning, dopaminergic maps matching PPL1 neurons, and voltage components with slow state switches and fast activity. The claims were written from the version of record and S1 Data, and the paper's code (sophie63/FlyLFM) was read for method details but not run. Global Delta F/F is correlated with walking at mean R2 0.379 (SD 0.207, five flies with hand annotation), inside 0.37 +/- 0.19, and 0.434 with each fly's R2 at its best time shift, though R2 peaks at +2.3 s in GSB7. The turning components give mean R 0.622 over 8 claw-like and 0.610 over 3 inverted V components, and in the two GCaMP6f pairs that could be formed the V component leads by 100 and 51 ms, mean 75.5 ms against 68 ms; the paper has six pairs, over all six coloured pairs the mean is 93.5 ms, outside, and with the labels swapped the claw-like component would lead. Photobleaching after 30 s is 14.5% for 18 GCaMP6 flies and 11.7% for 5 ArcLight flies under reading (a) with 1 s means, both inside, but ArcLight is inside under one reading of four, at about half the paper's value. Every claim that needs a brain region (Figure 2, the component sorting of Figure 4 and S14 to S17 Figs, the counts of S22 Fig, the ArcLight comparisons and Figure 8) is blocked, and the norpA, Cha-Gal4, TH-Gal4 and TH and DDC claims lack their flies or their behaviour. The author's work ran from 02:20 to about 03:28 UTC, and each full run of the first notebook took 11 to 15 min, mostly streaming 38 GB, with peak memory 3.4 GB; two development runs failed on bugs in the notebook, both fixed. In the first revision a run of all 26 photobleaching flies (about 230 GB) timed out at 60 minutes, so the claim stayed blocked until round 2. The run reviewed in round 3 took 73.4 min, over the 60-minute limit, and the run kept with the record 13.2 min, as the read time depends on the download speed from the archive; at the end the main notebook ran in 625 s and `photobleaching.ipynb` in 794 s.

The TemplateAlignment folders hold the landmark coordinates in each fly's background volume and that volume, but not the template's landmarks, the transform or the region masks in the fly's space, and the background volumes (30 to 37 layers) do not match the layers of the same flies' preprocessed volumes (9 to 11), with no mapping given, so no voxel or component can be assigned to a brain region, which blocks 14 claims (major). Recordings the paper analyses are not in the dataset: the norpA fly, the Cha-Gal4 behaving fly, the GFP controls, the TH-Gal4 and DDC-Gal4 ArcLight flies and the bead recordings, and the two TH-Gal4-only flies have neither behaviour nor components; seven claims are blocked for this (major). The deposited component sets hold every ICA component (118 to 236 per ArcLight fly) with no label for which are activity-related, while the paper counts 28 to 77 per ArcLight fly (major). The descriptor gives the ball columns as forward speed, right turning and left turning, but in GSB2 to GSB5 and GSB7 columns 1 and 2 are almost never high together (0 to 3.4% of samples) while column 3 is high with either, which fits columns 1 and 2 being turning and column 3 forward speed, as the paper's code uses them (major). Five behaving flies have no behaviour file, three have no hand annotation, and in GSB2 the groom and rest columns are all zero (major). For GSB1 to GSB5 the preprocessed and component series hold 1.8 to 2.9 times as many frames as the raw volumes, as the fluorescence was interpolated onto the behaviour video's time stamps, which the dataset does not say, and the video time stamps are not deposited (major). Four raw volume files store time in the third axis, and every header gives voxel size 1 and time step 0 or 1; GSB1 to GSB4 have two behaviour columns the descriptor does not describe; AOL1a, GOL5a and GOL7 begin with the excitation light off; TDGSB2_psfproj_dff_kfAvROI.mat is not described; and the Renaming notes head a 20x NA 1.0 group "20X_NA1.5" (all minor). In the paper's code the lag is one sample short of the cross-correlation lag, 10 ms at 0.01 s per sample, and the saved turning notebooks carry names that do not match the fly they load, so which code made Figure 5 is unclear. Two questions are put to the paper's authors: which components are the inverted V and claw-like ones and which six GCaMP6f pairs give the 68 ms lag, and whether the template landmarks or transform, or the region masks in each fly's space, could be published. One question went to a reader in `questions/aimon-2019.yaml`, whether the lag criterion is limited to GCaMP6f flies, as the paper's sentence is.

The author's points on the protocol: its rule against reading local paths conflicts with the S1 Data sheet under `paper/`, which was streamed from the journal by its DOI; the entry check flags `tifffile.imread` as reading an image when the file is a data volume, so only its shape was read; it does not cover the paper's code fixing a visual judgement for one fly only, and those labels were taken as an assumption; it gives no rule for how far below 60 min a `too_large` estimate must be, when the estimate varied from 55 to 75 min between runs; and it has no category for an outside source the paper needs, the template, when the paired files that would make it usable are missing, so those claims were blocked as `metadata_insufficient`.

---

Of the paper's main findings, the correlation of global brain activity with walking and the components that track turning, with inverted V components leading claw-like ones, held up in this data. The turning results take the component shapes from colours in the authors' code, and the lead rests on 2 of the paper's 6 pairs. The regional maps of responses to odor, light, walking, grooming and turning, the match of components to anatomy and the ArcLight voltage findings could not be tested, mainly because the template alignment and region masks are not deposited. Several recordings are also missing, among them the norpA, Cha-Gal4 and GFP control flies. Two methods details, photobleaching and the point spread function, held up.

## End of run

17 turns, 2 minutes, $1.15 at API prices, result: success.
