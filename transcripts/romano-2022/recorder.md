# romano-2022 · recorder · run 50844938169

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5; python tools/readme_row.py romano-2022; ls transcripts/romano-2022/; cat attempts/romano-2022-01.yaml claims/romano-2022.yaml
```

```
<persisted-output>
Output too large (81.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/03a86df0-6c14-4a4b-a9ec-77245219f68c/tool-results/be4lb9zx4.txt

Preview (first 2KB):
docs/pilot-notes/adams-2017-01.md
docs/pilot-notes/aimon-2019-01.md
docs/pilot-notes/alasfour-2024-01.md
docs/pilot-notes/allen-2026-01.md
docs/pilot-notes/alonso-2020-01.md
| [EBRAINS:42NK-RYF](https://search.kg.ebrains.eu/instances/ebbe3627-7411-4e8f-966f-3f12a050b5e4) | [Romano et al. 2022](https://doi.org/10.1016/j.cub.2021.12.020) | 1 | 2 | 3 | 16 | [`romano-2022`](entries/romano-2022) |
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
[... 40 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/03a86df0-6c14-4a4b-a9ec-77245219f68c/tool-results/be4lb9zx4.txt"
}
```

```
1	docs/pilot-notes/adams-2017-01.md
2	docs/pilot-notes/aimon-2019-01.md
3	docs/pilot-notes/alasfour-2024-01.md
4	docs/pilot-notes/allen-2026-01.md
5	docs/pilot-notes/alonso-2020-01.md
6	| [EBRAINS:42NK-RYF](https://search.kg.ebrains.eu/instances/ebbe3627-7411-4e8f-966f-3f12a050b5e4) | [Romano et al. 2022](https://doi.org/10.1016/j.cub.2021.12.020) | 1 | 2 | 3 | 16 | [`romano-2022`](entries/romano-2022) |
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
[... 810 more lines not kept]
```

**Agent calls Bash**

```bash
grep -m3 -B2 '^| \[' README.md | head -5; for f in adams-2017-01 aimon-2019-01 alasfour-2024-01 allen-2026-01 alonso-2020-01; do echo "=== $f"; cat docs/pilot-notes/$f.md; done; cat docs/pilot-notes/knierim-2000-02.md | head -3; python -c "
import json;d=json.load(open('targets/dandisets.json'))
it=d if isinstance(d,list) else d.get('dandisets',d)
import sys
s=json.dumps(d)
" ; grep -n -i -B3 -A15 '42NK' targets/dandisets.json
```

```
<persisted-output>
Output too large (36.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/03a86df0-6c14-4a4b-a9ec-77245219f68c/tool-results/bcukldrn3.txt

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
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/03a86df0-6c14-4a4b-a9ec-77245219f68c/tool-results/bcukldrn3.txt"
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
[... 493 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -B3 -A20 '42nk' targets/dandisets.json | head -60; grep -n -m2 'Reproduced\|reproduced |' README.md | head; cat transcripts/romano-2022/author-report.md
```

```
I did author steps 1 to 6 for romano-2022 and built the verifier's package. The entry passes `python tools/entry.py all` with 0 errors, and the notebook takes 533 s in a clean environment. Nothing is committed.

**1. Outcomes (22 claims)**

| Claim | Outcome |
|---|---|
| fig1i-ss-not-different | reproduced, `assumed: true` (p = 0.17 and 0.56 under the adopted reading; p < 0.001 under the other) |
| fig3-subset-larger-faster-protractions | reproduced on the single averaged whisker trace (subset of 40 to 58 cells; population Z within ±2 under every reading, all 5 seeds and both variants) |
| figs3-ss-during-cs-protractions | reproduced, `assumed: true` (middle third 51.1 Hz against 63.3 and 52.1 Hz under reading (a); not under reading (b)) |
| fig4-cells-with-three-issr-groups | not reproduced (81.7% to 98.7% of cells against 58.1% to 71.1%, under every reading) |
| fig1b, fig1d ×2, fig1f, fig2e, fig2g, fig2h, fig3kl, fig4-higher, fig4-low | blocked, `data_missing` (no left and right traces; fig2h also has no grid positions) |
| fig5 ×3, figs5b, fig6, figs6, fig7, figs7 | blocked, `data_missing` (no optogenetic, cerebellar nuclei or histology data) |

**2. The dataset, assumptions and questions**
- **Version:** v1, the only published version.
- **Main finding:** each cell has a single whisker angle trace, averaged across whiskers, with no left or right side (major). That is why 10 of the whisker claims are blocked.
- **Paper's cells not marked:** nothing says which of the 233 cells are the paper's 127, which mouse each came from, or each cell's electrode position (major). I used the 229 cells of at least 40 s, the paper's own rule, and compared counts as fractions.
- **Minor findings:**
  - Spike times (seconds) and whisker times (milliseconds) have no stated units.
  - 108 cells have SS intervals under 3 ms, and 21 cells have SSs at exactly the same time.
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i 'romano\|42nk\|ebbe3627' targets/dandisets.json | head; head -c 600 targets/dandisets.json; echo; grep -n '| Dataset\|^| ---' README.md | head -3; grep -n -A1 'Dataset |' README.md | head -4
```

```
{
 "schema_version": 1,
 "generated": "2026-12-08T09:25:19+00:00",
 "source": "https://api.dandiarchive.org/api",
 "counts": {
  "public_dandisets": 691,
  "with_a_paper": 374,
  "with_a_published_version": 325,
  "papers": 387,
  "converted_by_catalystneuro": 52
 },
 "targets": [
  {
   "dandiset": "000003",
   "name": "Physiological Properties and Behavioral Correlates of Hippocampal Granule Cells and Mossy Cells",
   "published_version": "0.261122.2143",
   "asset_count": 101,
   "size_gb": 1887.65,
   "data_standards": [
    "Neurodata Without Borders (NWB)"
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -B3 'romano-2022\|adams-2017' README.md | head -20; grep -n 'Reproduced\|Blocked' README.md | head -5
```

```
(Bash completed with no output)
```

**Agent calls Bash**

```bash
sed -n 1,60p tools/readme_row.py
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
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/romano-2022; wc -w *-report.md; cat author-revise-1-report.md author-revise-2-report.md; head -c 2500 claims-check-report.md
```

```
792 author-report.md
  591 author-revise-1-report.md
  465 author-revise-2-report.md
  590 claims-check-report.md
  625 claims-report.md
 1455 verifier-1-report.md
 1137 verifier-2-report.md
 5655 total
I've revised the attempt for every point in the round-1 report and re-run the entry from a clean environment. The notebook passes in 1306 s, under the 60-minute limit, and `tools/entry.py check` gives 0 errors. Round 1 is recorded under `verifications`, with the verifier's reasons in its own words and my replies under `response`.

**Outcome changes**

| Claim | Before | Now | Why |
|---|---|---|---|
| fig1i-ss-not-different | reproduced | **not reproduced** | The reading (ii) window was a bug (problem 9): it also counted CSs after the end of a short epoch. Fixed, the raw rate differs under all four readings the criterion names. Under (i) it is lower with CSs (p = 0.0007 and 0.0002); under (ii) it is higher (p < 0.0001). The old window, kept as a variant (iii), gives p = 0.17 and 0.57, and it was the only basis for "reproduced". The verifier gave partially reproduced; I went one step further and recorded why. |
| figs3-ss-during-cs-protractions | reproduced | **partially reproduced**, still resting on reading (a) | Agrees with the verifier. When the 20 ms after each CS is masked, the pattern goes (p = 0.083), and shuffled CS times give flat thirds. So the pattern is the SS pause that follows a CS. The strict count (middle third lowest) is 98 of 228 cells, now reported as a reading. |
| fig4-higher-issr-larger-protractions | blocked | **partially reproduced** | Now tested on the single trace. The median amplitude and peak velocity rise from the low to the middle to the high group under all 8 readings. The left-right comparison the criterion asks for cannot be made. |
| fig4-low-issr-at-chance | blocked | **not reproduced** | Now tested on the single trace, with shuffles grouped the same way. The low group stays within ±2, but the middle and high groups reach at most 1.
[... 50 more lines not kept]
```

**Agent calls Bash**

```bash
cd  head -c 3000 transcripts/romano-2022/verifier-1-report.md; echo ----; head -c 2000 transcripts/romano-2022/verifier-2-report.md; echo; ls questions/ | grep romano
```

```
**Verifier report, round 1: Romano et al. 2022 on EBRAINS 42NK-RYF v1**

The claims file has 22 claims. The notebook tests 4 of them, all on the 229 cells of at least 40 s, and blocks 18. I confirmed what the archive holds through the data-proxy listing and the data descriptor PDF: one 5.6 GB .mat file, the descriptor and a licence. The descriptor describes one whisker angle "averaged across whiskers", with no side, no electrode position, and no CNN, optogenetic or histology data.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-in-phase-at-high-coherence | blocked (data_missing) | Needs separate left and right traces. The descriptor gives one averaged trace. `NEW_angle_vector` was never checked as a possible second trace (B1). |
| fig1d-coherence-higher-with-cs | blocked (data_missing) | Same as fig1b. |
| fig1d-difference-in-whisking-band | blocked (data_missing) | Same as fig1b. |
| fig1f-coherence-zscore-counts | blocked (data_missing) | Same as fig1b. |
| fig1i-ss-not-different | partially_reproduced | Cell 20: p ≥ 0.05 only when "with CSs" means a CS anywhere in the epoch (aii p=0.17, bii p=0.56). When it means a CS in 0–500 ms, p=0.0007 and 0.0002. The baseline-subtracted variant gives p ≤ 0.008 under all four readings. fig1d is blocked, so no reading is fixed, and the result depends on the reading. |
| fig2e-crosscorr-zscore-counts | blocked (data_missing) | Needs left and right traces. |
| fig2g-symmetry-change-after-cs | blocked (data_missing) | Depends on fig2e, which needs left and right traces. |
| fig2h-spatial-map | blocked (data_missing) | Needs left and right traces. A grid position may be recoverable from the `ChNN` channel number in each cell name, but no channel-to-grid map is documented. |
| fig3-subset-larger-faster-protractions | reproduced | Cell 23: 40–58 cells have max Z > 2 for both angle and velocity (the criterion needs ≥ 1). The population mean Z stays between −0.03 and 0.74, inside ±2. This holds under both readi
[... 16 more lines not kept]
```

**Agent calls Write**

```json
{
 "file_path": "docs/pilot-notes/romano-2022-01.md",
 "content": "# romano-2022, Romano et al. 2022\n\nOne claim reproduced on the dataset, two partially, three not reproduced and\n16 blocked, all 16 for missing data. Four outcomes rest on an assumption:\n`fig3-subset-larger-faster-protractions`, `fig4-higher-issr-larger-protractions`\nand `fig4-low-issr-at-chance`, that the dataset's single whisker trace,\naveraged across whiskers and of unknown side, stands for one side, and\n`figs3-ss-during-cs-protractions`, that a protraction is tied to a CS when the\nCS falls within it. A claims check before the attempt made nine corrections to\nthe claims file. The first verification round agreed with 20 of the 22\noutcomes and gave `fig1i-ss-not-different` and\n`figs3-ss-during-cs-protractions` as partially reproduced where the record had\nreproduced; the author took the second and went one step further on the\nfirst, to not reproduced, after the verifier found that reading (ii) also\ncounted CSs after the end of a short epoch, a bug that had been the only basis\nof the first outcome. The second round agreed with all 22, and nothing was\nproposed after it, so there was no third round. It pins version v1, the only\npublished version. The paper, Romano, Zhai, van der Horst, Mazza, Jacobs,\nBauer, Wang, White and De Zeeuw, \"Olivocerebellar control of movement\nsymmetry\" (Current Biology 32, 654-670), films the whiskers of both sides in\nawake head-fixed mice while recording Purkinje cells in Crus1 and Crus2, and\nreports that complex spikes (CSs) come with the onset of symmetric whisking,\nthat CS-related protractions are larger and faster in a subset of cells and\ngraded by the simple spike rate before the CS, that optogenetic stimulation of\nthe inferior olive changes symmetry by location, that cerebellar nuclei\nneurons follow the coherence, and that Crus1 and Crus2 project to the\ncontralateral side. The claims were written from the version of record and\nits supplements; the paper links only its whisker tracking code\n(BWTT_PP), which holds none of its analyses, and leaves how a whisking epoch\nis defined and how a protraction is tied to a CS open. Every left-right\ncoherence and cross-correlation claim of Figures 1 and 2 and the per-side\ncounts of Figure 3K and 3L are blocked, as are the optogenetic, cerebellar\nnuclei and histology claims, whose data are not in the dataset. On the 229\ncells of at least 40 s the subset of Figure 3 reproduces (41 of 228 cells\nunder reading a, 55 of 229 under reading b). The SS rate of Figure 1I differs\nbetween epochs with and without CSs under all four named readings (p = 0.0007\nand 0.0002, lower with CSs, under reading i). The Figure S3 pattern holds\nunder reading (a), with a middle third of 51.1 Hz against 63.3 and 52.1 Hz,\nbut much of it is the SS pause after the CS, and it is partial because the\nstrict count gives 98 of 228 cells. In Figure 4, 81.7% to 98.7% of cells have\nall three ISSR groups against a band of 58.1% to 71.1%; amplitude and peak\nvelocity rise with the ISSR group under all eight readings, partial as the\nsides cannot be compared; and the middle and high groups reach a Z of at most\n1.07 and 0.72, not above 2. Round 1 also found that the other whisker fields\nhad not been checked as a second side, that 115 of the cells date from 2021,\nthat six cells had backward time stamps, and that the two Figure 4 claims\ncould be tested on the one trace; in reply the fields were compared, every\nresult was rerun on the 114 cells recorded before 2021 and on other subsets\nwith no outcome changing, the frames were sorted, and the two claims moved\nfrom blocked to partially reproduced and not reproduced. Round 2 found\nsentences that overstated the role of the CS pause in Figure S3, which were\ncorrected. The author's session took about 1 h 35 min, and the notebook ran in\n533 s at first, 1306 s after the first revision and 16.5 min at the end. The\nfirst survey of the file died on an HTTP 500 from the EBRAINS data proxy,\nwhich a reader with retries fixed, and the filter-order variant was silently\nnot applied in the first full run, which was fixed and rerun.\n\nEach of the 233 cells has one whisker angle trace, averaged across whiskers,\nwith no field for the left or right side and nothing saying which whiskers\nwere averaged, so 8 of the paper's claims on whisker data cannot be tested and\ntwo claims of Figure 4 only on the one trace (major); NEW_angle_vector is the\nsame trace over a longer span (correlation 1.000 in 224 cells), and\nx1pos_vector and angle_fanning are a position and a fanning measure of the\nsame whiskers. The CNN, optogenetic and histological data are not in the\ndataset either, which its description says. The dataset holds 233 cells,\nrecorded on 54 days from 2015 to 2021, for eight papers, where this paper\nanalysed 127, and nothing marks which cells are the paper's, which mouse each\ncame from or each cell's electrode position, which the spatial map of Figure\n2H needs (major); half of the 233 (115) were recorded in 2021, up to\n2021-07-05, a week before the paper was received. Five recordings are each\ndeposited as two or three units with consecutive time spans, 12 units in all,\nso the 233 units may count about 226 cells. 108 of 233 cells have SS intervals\nunder 3 ms, 15344 of 5078092 intervals (0.30%), and 21 cells have two SSs at\nthe same time. In six cells recorded in 2015 the whisker time stamps go\nbackwards, and in one cell the frames are 1.35 ms apart where the descriptor\ngives 1 ms. The descriptor gives no units and does not describe the other\nwhisker fields, and in 18 cells the spikes start or end more than 1 s outside\nthe whisker trace (all minor). Two questions are put to the paper's authors:\nhow a whisking epoch, its onset and an epoch \"with CSs\" were defined for\nFigure 1, and how a protraction was tied to a CS in Figures 3, 4 and S3.\n\nThe author's points on the protocol: the rule that a claim depending on a\nblocked claim is blocked does not fit fig1i, which depends on fig1d only for\nthe epochs and was tested under every reading fig1d names; several criteria\nrefer to \"the reading that reproduced\" a blocked claim, and every reading was\nrun; criteria that name a side meet a dataset with one trace of unknown side,\nwhich was tested as a deviation where the statement allowed and blocked where\nthe sides are compared; the severity table rates one unit deposited as two as\ncritical, but split units visible from their names were rated minor; and the\nEBRAINS archive notes say nothing about retries, though the data proxy returns\noccasional HTTP 500 errors.\n"
}
```

```
File created successfully at: docs/pilot-notes/romano-2022-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Write**

```json
{
 "file_path": "summaries/romano-2022-01.md",
 "content": "Most of this paper's main findings could not be tested in this data. The central claim, that complex spikes come with the onset of symmetric whisking, needs left and right whisker traces, and the dataset holds one trace averaged across whiskers; the optogenetic, cerebellar nuclei and tracing results have no data here at all. On that one trace, a subset of Purkinje cells showing larger, faster protractions after complex spikes held up, and protraction size rose with the simple spike rate before the spike. The share of cells with all three pre-spike rate groups came out higher (82.5% against 64.6%), and the unchanged simple spike rate at whisking onset did not hold. The paper does not define whisking epochs, and the dataset does not mark which cells it analysed.\n"
}
```

```
File created successfully at: summaries/romano-2022-01.md (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
cd  wc -w summaries/romano-2022-01.md; grep -n -i 'rather\|—\|\*\*' summaries/romano-2022-01.md docs/pilot-notes/romano-2022-01.md; git status --short
```

```
129 summaries/romano-2022-01.md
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
?? docs/pilot-notes/romano-2022-01.md
?? scripts
?? summaries/romano-2022-01.md
```

**Agent**

Need to trim under 120 words.

**Agent calls Write**

```json
{
 "file_path": "summaries/romano-2022-01.md",
 "content": "Most of this paper's main findings could not be tested in this data. The central claim, that complex spikes come with the onset of symmetric whisking, needs left and right whisker traces, but the dataset holds one trace averaged across whiskers, and it has no optogenetic, cerebellar nuclei or tracing data. On that one trace, a subset of Purkinje cells with larger, faster protractions after complex spikes held up, and protraction size rose with the simple spike rate before the spike. The share of cells with all three pre-spike rate groups came out higher (82.5% against 64.6%), and simple spike rates at whisking onset differed with complex spikes, where the paper found no difference. The paper does not define whisking epochs, and the dataset does not mark which cells it analysed.\n"
}
```

```
The file summaries/romano-2022-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/romano-2022-01.md
```

```
131 summaries/romano-2022-01.md
```

**Agent calls Write**

```json
{
 "file_path": "summaries/romano-2022-01.md",
 "content": "Most of this paper's main findings could not be tested in this data. Its central claim, that complex spikes come with the onset of symmetric whisking, needs left and right whisker traces, but the dataset holds one averaged trace and no optogenetic, cerebellar nuclei or tracing data. On that trace, a subset of Purkinje cells with larger, faster protractions after complex spikes held up, and protraction size rose with the pre-spike simple spike rate. Cells with all three pre-spike rate groups were more common than reported (82.5% against 64.6%), and simple spike rates at whisking onset differed with complex spikes. The paper does not define whisking epochs, and the dataset does not mark which cells it analysed.\n"
}
```

```
The file summaries/romano-2022-01.md has been updated successfully. (file state is current in your context — no need to Read it back)
```

**Agent calls Bash**

```bash
wc -w summaries/romano-2022-01.md
```

```
117 summaries/romano-2022-01.md
```

**Agent**

I wrote both files and changed nothing else; nothing is committed. `targets/dandisets.json` has no entry for this EBRAINS dataset, so the notes leave out the CatalystNeuro sentence.

# romano-2022, Romano et al. 2022

One claim reproduced on the dataset, two partially, three not reproduced and 16 blocked, all 16 for missing data. Four outcomes rest on an assumption: `fig3-subset-larger-faster-protractions`, `fig4-higher-issr-larger-protractions` and `fig4-low-issr-at-chance`, that the dataset's single whisker trace, averaged across whiskers and of unknown side, stands for one side, and `figs3-ss-during-cs-protractions`, that a protraction is tied to a CS when the CS falls within it. A claims check before the attempt made nine corrections to the claims file. The first verification round agreed with 20 of the 22 outcomes and gave `fig1i-ss-not-different` and `figs3-ss-during-cs-protractions` as partially reproduced where the record had reproduced; the author took the second and went one step further on the first, to not reproduced, after the verifier found that reading (ii) also counted CSs after the end of a short epoch, a bug that had been the only basis of the first outcome. The second round agreed with all 22, and nothing was proposed after it, so there was no third round. It pins version v1, the only published version. The paper, Romano, Zhai, van der Horst, Mazza, Jacobs, Bauer, Wang, White and De Zeeuw, "Olivocerebellar control of movement symmetry" (Current Biology 32, 654-670), films the whiskers of both sides in awake head-fixed mice while recording Purkinje cells in Crus1 and Crus2, and reports that complex spikes (CSs) come with the onset of symmetric whisking, that CS-related protractions are larger and faster in a subset of cells and graded by the simple spike rate before the CS, that optogenetic stimulation of the inferior olive changes symmetry by location, that cerebellar nuclei neurons follow the coherence, and that Crus1 and Crus2 project to the contralateral side. The claims were written from the version of record and its supplements; the paper links only its whisker tracking code (BWTT_PP), which holds none of its analyses, and leaves how a whisking epoch is defined and how a protraction is tied to a CS open. Every left-right coherence and cross-correlation claim of Figures 1 and 2 and the per-side counts of Figure 3K and 3L are blocked, as are the optogenetic, cerebellar nuclei and histology claims, whose data are not in the dataset. On the 229 cells of at least 40 s the subset of Figure 3 reproduces (41 of 228 cells under reading a, 55 of 229 under reading b). The SS rate of Figure 1I differs between epochs with and without CSs under all four named readings (p = 0.0007 and 0.0002, lower with CSs, under reading i). The Figure S3 pattern holds under reading (a), with a middle third of 51.1 Hz against 63.3 and 52.1 Hz, but much of it is the SS pause after the CS, and it is partial because the strict count gives 98 of 228 cells. In Figure 4, 81.7% to 98.7% of cells have all three ISSR groups against a band of 58.1% to 71.1%; amplitude and peak velocity rise with the ISSR group under all eight readings, partial as the sides cannot be compared; and the middle and high groups reach a Z of at most 1.07 and 0.72, not above 2. Round 1 also found that the other whisker fields had not been checked as a second side, that 115 of the cells date from 2021, that six cells had backward time stamps, and that the two Figure 4 claims could be tested on the one trace; in reply the fields were compared, every result was rerun on the 114 cells recorded before 2021 and on other subsets with no outcome changing, the frames were sorted, and the two claims moved from blocked to partially reproduced and not reproduced. Round 2 found sentences that overstated the role of the CS pause in Figure S3, which were corrected. The author's session took about 1 h 35 min, and the notebook ran in 533 s at first, 1306 s after the first revision and 16.5 min at the end. The first survey of the file died on an HTTP 500 from the EBRAINS data proxy, which a reader with retries fixed, and the filter-order variant was silently not applied in the first full run, which was fixed and rerun.

Each of the 233 cells has one whisker angle trace, averaged across whiskers, with no field for the left or right side and nothing saying which whiskers were averaged, so 8 of the paper's claims on whisker data cannot be tested and two claims of Figure 4 only on the one trace (major); NEW_angle_vector is the same trace over a longer span (correlation 1.000 in 224 cells), and x1pos_vector and angle_fanning are a position and a fanning measure of the same whiskers. The CNN, optogenetic and histological data are not in the dataset either, which its description says. The dataset holds 233 cells, recorded on 54 days from 2015 to 2021, for eight papers, where this paper analysed 127, and nothing marks which cells are the paper's, which mouse each came from or each cell's electrode position, which the spatial map of Figure 2H needs (major); half of the 233 (115) were recorded in 2021, up to 2021-07-05, a week before the paper was received. Five recordings are each deposited as two or three units with consecutive time spans, 12 units in all, so the 233 units may count about 226 cells. 108 of 233 cells have SS intervals under 3 ms, 15344 of 5078092 intervals (0.30%), and 21 cells have two SSs at the same time. In six cells recorded in 2015 the whisker time stamps go backwards, and in one cell the frames are 1.35 ms apart where the descriptor gives 1 ms. The descriptor gives no units and does not describe the other whisker fields, and in 18 cells the spikes start or end more than 1 s outside the whisker trace (all minor). Two questions are put to the paper's authors: how a whisking epoch, its onset and an epoch "with CSs" were defined for Figure 1, and how a protraction was tied to a CS in Figures 3, 4 and S3.

The author's points on the protocol: the rule that a claim depending on a blocked claim is blocked does not fit fig1i, which depends on fig1d only for the epochs and was tested under every reading fig1d names; several criteria refer to "the reading that reproduced" a blocked claim, and every reading was run; criteria that name a side meet a dataset with one trace of unknown side, which was tested as a deviation where the statement allowed and blocked where the sides are compared; the severity table rates one unit deposited as two as critical, but split units visible from their names were rated minor; and the EBRAINS archive notes say nothing about retries, though the data proxy returns occasional HTTP 500 errors.

---

Most of this paper's main findings could not be tested in this data. Its central claim, that complex spikes come with the onset of symmetric whisking, needs left and right whisker traces, but the dataset holds one averaged trace and no optogenetic, cerebellar nuclei or tracing data. On that trace, a subset of Purkinje cells with larger, faster protractions after complex spikes held up, and protraction size rose with the pre-spike simple spike rate. Cells with all three pre-spike rate groups were more common than reported (82.5% against 64.6%), and simple spike rates at whisking onset differed with complex spikes. The paper does not define whisking epochs, and the dataset does not mark which cells it analysed.

## End of run

18 turns, 1 minutes, $0.83 at API prices, result: success.
