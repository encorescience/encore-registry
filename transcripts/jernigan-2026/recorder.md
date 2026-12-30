# jernigan-2026 · recorder · run 52435541658

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
for f in $(git log --diff-filter=A --name-only --format= -- docs/pilot-notes | head -n 5) docs/pilot-notes/knierim-2000-02.md; do echo "=== $f"; cat $f; done; python tools/readme_row.py jernigan-2026; ls transcripts/jernigan-2026 docs/pilot-notes summaries | head -150
```

```
<persisted-output>
Output too large (41.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7bbed6cd-e051-4a90-8652-cb41c920bb89/tool-results/bs87cv81h.txt

Preview (first 2KB):
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/jernigan-2026-02.yaml; grep -n -B5 -A40 '000578' targets/dandisets.json | head -120
```

**Agent calls Bash**

```bash
cat claims/jernigan-2026.yaml
```

```
<persisted-output>
Output too large (64.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7bbed6cd-e051-4a90-8652-cb41c920bb89/tool-results/bnm3f3jgo.txt

Preview (first 2KB):
# Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
# wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS
# flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends
# of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the
# Cell supplement (Figures S1 to S12, Tables S1 to S3, Video S1) and Data S1 to S9, of which Data S9
# is the paper's R script for its statistics and figure panels. Supplied instead, and read: five
# tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored as paper/...supp-media-1
# to -5.csv, which may differ from the Cell files. By their columns they are (1) per-unit
# selectivity indices, depth, neuropil and label for 794 stimulus set 1 units (the paper reports
# 785; 47 have front wasp SI > 0.33 and 35 are labelled Wasp_cell, as the paper reports); (2) the
# same for 311 stimulus set 2 units; (3) 472 units with stimulus set and tract, probably the ANOVA
# list of Data S3; (4) the per-cell face against body F-tests of Table S2 for 35 wasp cells; (5)
[... 9 more lines not kept]
```

```
<persisted-output>
Output too large (101.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/7bbed6cd-e051-4a90-8652-cb41c920bb89/tool-results/b4t7rgom3.txt

Preview (first 2KB):
schema_version: 3
id: jernigan-2026-02
datasets:
- archive: dandi
  id: 000578
  version: 0.261027.1550
  doi: 10.48324/dandi.000578/0.261027.1550
  relation: primary
paper: doi:10.1016/j.cell.2026.10.052
date: '2026-12-11'
entry: jernigan-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 29 more lines not kept]
```

**Agent calls Bash**

```bash
cat transcripts/jernigan-2026/author-report.md; wc transcripts/jernigan-2026/*report.md
```

```
## Report: jernigan-2026, attempt 02 (blind repeat)

The entry is at `entries/jernigan-2026/`, the record at `attempts/jernigan-2026-02.yaml`, and the handover package was built. `tools/entry.py check` reports 0 errors, and the notebook runs clean in 282 s. I did not see any earlier attempt on this paper.

### 1. Outcomes per claim

There are 45 claims: 12 reproduced, 5 partially reproduced, 13 not reproduced and 15 blocked.

| Claim | Outcome |
|---|---|
| data-s1-unit-link | Not reproduced (the criterion links by unit number, and that fails) |
| methods-unit-counts | Partially reproduced (wasp counts and set 1/2 unit counts match; sets 3/4 cannot be counted) |
| fig1-example-units | Reproduced |
| fig2a-other-categories-near-zero | Reproduced (sets 1 and 2 only) |
| fig2b-body-context-unit | Reproduced (t = 14.03 against 14.08) |
| figs4-body-context-population | Partially reproduced |
| fig2g-localization-set1 | Reproduced (45 / 33 / 11 against 47 / 35 / 11; rests on an assumption) |
| wasp-cell-count | Partially reproduced (33 set 1 wasp cells; sets 3/4 cannot be counted) |
| figs5-tip-of-shank | Not reproduced |
| fig3d-silhouette-si-correlation, fig3e-scramble-si-correlation | Reproduced |
[... 78 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/7bbed6cd-e051-4a90-8652-cb41c920bb89/tool-results/; head -c 24000 bs87cv81h.txt
```

```
=== docs/pilot-notes/abramson-2023-01.md
# abramson-2023, Abramson et al. 2023

Ten claims reproduced on the dataset, three partially and three not
reproduced; none is blocked. Seven outcomes rest on an assumption, the rule for
keeping cells, which the paper leaves open: all 12 combinations of its readings
were run, and where they differ the one whose counts are closest to the paper's
444 and 235 cells (acb) decides, as the claims file directs. Both verification
rounds agreed with all 16 outcomes and nothing was proposed after the second,
so there was no third round. It pins version 288013. The paper, Abramson,
Kraus, White, Hasselmo, Morris and Derdikman, "Flexible coding of time or
distance in hippocampal cells" (eLife 12:e83930), re-analyses CA1 recordings of
Kraus et al. (2013) from six rats running on a treadmill for a fixed time or a
fixed distance, and reports that distance cells are the majority in
fixed-distance sessions (67%) and time cells in fixed-time sessions (68%). The
claims were written from the version of record and the authors' code, without
the figure images, so counts printed only in figures are not held to a value.
Every claim could be tested, but on 15 of the paper's 18 sessions, and rat
BK49's own dependence on session type could not. Cell type depends on session
type in every reading (chi-square 28.2, p = 1.1e-07 in the adopted one, against
[... 315 more lines not kept]
```

**Agent calls Bash**

```bash
cd ~/.claude/projects/-home-runner-work-encore-registry-encore-registry/7bbed6cd-e051-4a90-8652-cb41c920bb89/tool-results/; tail -c +24001 bs87cv81h.txt
```

```
st 68 ms; the paper has six pairs,
over all six coloured pairs the mean is 93.5 ms, outside, and with the labels
swapped the claw-like component would lead. Photobleaching after 30 s is 14.5%
for 18 GCaMP6 flies and 11.7% for 5 ArcLight flies under reading (a) with 1 s
means, both inside, but ArcLight is inside under one reading of four, at about
half the paper's value. Every claim that needs a brain region (Figure 2, the
component sorting of Figure 4 and S14 to S17 Figs, the counts of S22 Fig, the
ArcLight comparisons and Figure 8) is blocked, and the norpA, Cha-Gal4, TH-Gal4
and TH and DDC claims lack their flies or their behaviour. The author's work
ran from 02:20 to about 03:28 UTC, and each full run of the first notebook took
11 to 15 min, mostly streaming 38 GB, with peak memory 3.4 GB; two development
runs failed on bugs in the notebook, both fixed. In the first revision a run of
all 26 photobleaching flies (about 230 GB) timed out at 60 minutes, so the claim
stayed blocked until round 2. The run reviewed in round 3 took 73.4 min, over
the 60-minute limit, and the run kept with the record 13.2 min, as the read time
depends on the download speed from the archive; at the end the main notebook ran
in 625 s and `photobleaching.ipynb` in 794 s.

The TemplateAlignment folders hold the landmark coordinates in each fly's
background volume and that volume, but not the template's landmarks, the
[... 354 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 attempts/jernigan-2026-02.yaml
```

```
schema_version: 3
id: jernigan-2026-02
datasets:
- archive: dandi
  id: 000578
  version: 0.261027.1550
  doi: 10.48324/dandi.000578/0.261027.1550
  relation: primary
paper: doi:10.1016/j.cell.2026.10.052
date: '2026-12-11'
entry: jernigan-2026
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-5
    protocol: pilot-20
  runner:
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +28001 attempts/jernigan-2026-02.yaml | head -c 28000
```

```
metadata_insufficient
  notes: Needs the set 3 or set 4 wasp cells, or units named by the paper's numbers in those sets. Nothing in the
    dandiset or the supplied tables links a unit of sets 3 and 4 to a channel or neuropil (the electrodes have locations,
    the units no channel), or maps the paper's unit numbers to the dandiset's ids, which are renumbered from 0 (unit
    365 of wasp 6 cannot exist in a file whose ids run 0 to 320; cell finding-unit-ids). The unit id 90 exists in
    wasp 31's file, but nothing shows it is the paper's unit 90. The preprint's media-3 lists 29 set 3 units by number,
    among them 365 and 254 of wasp 6 and 51 of wasp 7, with no selectivity index to link them by, and no table covers
    set 4.
- claim: fig5c-face-variation-exceeds-body
  outcome: not_reproduced
  notebook: reproduce_jernigan_2026.ipynb
  output: claim:fig5c-face-variation-exceeds-body
  measured:
  - 13
  - -1.852
  notes: 'Face CV above body CV in 13 of 33 set 1 wasp cells; paired t = -1.852, df 32, p = 0.0733. The face CVs agree
    with the preprint Table S2 within 0.01 for 26 of 33 cells and the body CVs for none (median body CV 0.822 here
    against 0.387 in the table), though the dandiset''s body labels match its image names in all 17 files and its
    images in the three wasps with wasp cells. With body labels shuffled over trials the median body CV is 0.431:
    27 of 33 cells exceed the 95th percentile of their shuffles with the dandiset''s labels, and none with Table S2''s
[... 375 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +56001 attempts/jernigan-2026-02.yaml | head -c 28000
```

```
of 33 within 0.01). The
    dandiset''s body labels match its images and predict the responses: 27 of 33 cells have a body coefficient above
    the 95th percentile of label shuffles (median of the shuffles 0.431), and with Table S2''s values none has. With
    the dandiset''s labels the face over body result of Figure 5 is not found, and the direction flips (face above
    body in 13 of 33 cells, paired t = -1.852, p = 0.073). Question for the authors: how were the body means formed
    for Table S2 and Figure 5C?'
  notebook: reproduce_jernigan_2026.ipynb
  output: finding-tables2-body-cv
- kind: methods_unavailable
  about: paper
  statement: 'The visually responsive units and each unit''s peak window were chosen by hand and are not published
    (for sets 1 and 2 the preprint tables give the units, not the windows). lmm-face-population holds with a 0 to
    600 ms window and not with a 200 ms window around the PSTH peak. Question for the authors: can the per-unit peak
    windows and the set 3 and set 4 unit lists, with each unit''s channel, be published with the dandiset?'
- kind: other
  about: paper
  statement: The preprint tables hold a set 1 recording not in the dandiset or the Cell paper's counts (08Mar2022,
    9 units), and the preprint Table S1 lists 18 set 1 wasps, including Wasp 10 (EXP2_4_8), against the paper's 17
    and the dandiset's 17.
- kind: metadata_error
[... 475 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +84001 attempts/jernigan-2026-02.yaml | head -c 28000; python - <<'E'
import json
d=json.load(open('targets/dandisets.json'))
def w(o):
    if isinstance(o,dict):
        if any('000578' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print("\nENTRY",json.dumps(o,indent=1)[:4000])
        for k,v in o.items():
            if '000578' in str(k): print("\nKEY",k,json.dumps(v,indent=1)[:4000])
            w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d)
E
```

```
the outcome.
    response: No change of outcome. The result and the notes now say this.
  - claim: figs3a-silhouette-selective-broad
    agrees: true
    outcome: partially_reproduced
    reason: Agrees with the outcome changed since round 1.
    response: No change of outcome.
  - claim: figs6b-scramble-lateral
    agrees: true
    outcome: partially_reproduced
    reason: Agrees with the outcome changed since round 1. The assumption is stated and reasonable.
    response: No change of outcome.
  - claim: fig4c-scramble-not-size-color
    agrees: true
    outcome: reproduced
    reason: Among the 44 of the 45 outcomes agreed with; no separate reason given.
    response: No change of outcome.
  - claim: fig4d-scramble-si-declines
    agrees: false
    outcome: reproduced
[... 313 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/jernigan-2026; cat claims-report.md claims-check-report.md verifier-1-report.md author-revise-1-report.md
```

```
I wrote `claims/jernigan-2026.yaml`, and the quote checker passes: 45 claims, 44 quotes, 17 statistical values, 0 problems. Nothing is committed.

**Text read.** The author manuscript from PubMed Central (PMC13795034): main text, STAR Methods and the legends of Figures 1 to 6. No PDF was supplied and no figure was read. The Cell supplement is not in `paper/`: Figures S1 to S12, Tables S1 to S3, and Data S1 to S9. Data S9 is the paper's R script, and the paper links no other code, so no code was read. I also read five tables from the bioRxiv preprint's supplement, which the header says may differ from the Cell files. They match the per-unit SI tables for stimulus sets 1 and 2, Table S2 and Table S1 (sets 1 to 3 only). The preprint's Table S2 settles one method detail: the per-cell face against body F-test is R's two-sided `var.test`, Benjamini-Hochberg adjusted. I wrote claims despite the missing supplement because the main findings and their statistics are all in the main text and Methods.

**Counts**
- 45 claims: 44 findings and one link claim that matches the dataset's units to the preprint's SI tables.
- 44 have quotes; the link claim has none.
- 13 claims carry 17 statistics entries.
- All 45 have criteria.
- 6 claims are `data: with_inputs`. The face-pattern PCA and Mantel tests need the face distance matrices (Data S4 and S5, not supplied), recomputed with patternize as in Tumulty et al.

**Details the paper leaves open, with the readings named**
- **Which units are visually responsive** (chosen by hand from rasters): (a) as the dandiset marks them; (b) the preprint tables' units for sets 1 and 2.
- **Which categories enter the SI**: (a) for front wasp, silhouette or scramble targets, the other two are left out, and for other targets the three are pooled as one category; (b) for those three targets, the other two are pooled; (c) all categories kept separate. For set 2, "front wasp" is either the photos or the patterns.
- **Where a unit is**: the neuropil the d
[... 218 more lines not kept]
```

**Agent calls Bash**

```bash
cd transcripts/jernigan-2026; cat verifier-2-report.md author-revise-2-report.md verifier-3-report.md author-revise-3-report.md reconcile-report.md
```

```
/bin/bash: line 1: cd: transcripts/jernigan-2026: No such file or directory
**Verifier report, round 2: jernigan-2026-02 on DANDI:000578 v0.261027.1550**

I worked from the printed outputs, the figures, the paper text and the preprint tables. I did not re-run the notebook or open any NWB data. The `questions/` file that the record cites was not supplied. By my count, the claims file has 45 claims. The record has 45 outcomes: 11 reproduced, 10 partially reproduced, 9 not reproduced and 15 blocked.

## 1. Outcomes and assumptions

**I agree with 44 of the 45 outcomes.** This includes the five changed since round 1: data-s1-unit-link, figs5-tip-of-shank, figs3a, figs6b and scramble-mantel-null. The 15 blocks stand.

**I disagree on fig4d-scramble-si-declines (recorded: partially reproduced). I would now say reproduced, which changes my round-1 view.**
- The criterion asks for two things: scramble SI lower than both others with p < 0.05, and the scramble smooth "falls below both after its first peak bin".
- Cell 75 shows both. The p-values are below 1e-8. In the observed means and the 6 df fit, scramble is below both in every bin from 100 to 540 ms.
- The notebook grades on "below both throughout", which neither the criterion nor the paper says ("quickly dropped lower … particularly after the initial onset response").
- If partial is kept, that reading should be stated as an assumption and marked `assumed: true`.

**Assumptions**

| Claim | Marked | Assessment |
|---|---|---|
| fig2g, figs6b, lmm-face-population | yes | Stated and reasonable. |
[... 226 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 claims/jernigan-2026.yaml
```

```
Exit code 1
head: cannot open 'claims/jernigan-2026.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
tail -c +28001 claims/jernigan-2026.yaml | head -c 29000
```

```
tail: cannot open 'claims/jernigan-2026.yaml' for reading: No such file or directory
```

**Agent calls Bash**

```bash
tail -c +57001 claims/jernigan-2026.yaml; ls summaries | tail -5; for f in $(ls -t summaries/*.md | head -4); do echo "== $f"; cat $f; done; ls docs/pilot-notes summaries | grep jern; python tools/readme_row.py jernigan-2026
```

```
Exit code 2
tail: cannot open 'claims/jernigan-2026.yaml' for reading: No such file or directory
ls: cannot access 'summaries': No such file or directory
ls: cannot access 'summaries/*.md': No such file or directory
ls: cannot access 'docs/pilot-notes': No such file or directory
ls: cannot access 'summaries': No such file or directory
python: can't open file 'transcripts/jernigan-2026/tools/readme_row.py': [Errno 2] No such file or directory
```

**Agent calls Bash**

```bash
cd  head -c 28000 claims/jernigan-2026.yaml
```

```
# Claims for Jernigan et al. (2026), Cell, "Neural correlates of facial recognition in a social
# wasp", doi:10.1016/j.cell.2026.10.052, on dandiset 000578.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The accepted author manuscript as served by PubMed Central (PMC13795034, JATS
# flattened): Summary, Introduction, Results, Discussion, Limitations, STAR Methods, figure legends
# of Figures 1 to 6, the list of supplementary items and the Key Resources Table. Not supplied: the
# Cell supplement (Figures S1 to S12, Tables S1 to S3, Video S1) and Data S1 to S9, of which Data S9
# is the paper's R script for its statistics and figure panels. Supplied instead, and read: five
# tables of the bioRxiv preprint (doi:10.1101/2024.04.11.589095), stored as paper/...supp-media-1
# to -5.csv, which may differ from the Cell files. By their columns they are (1) per-unit
# selectivity indices, depth, neuropil and label for 794 stimulus set 1 units (the paper reports
# 785; 47 have front wasp SI > 0.33 and 35 are labelled Wasp_cell, as the paper reports); (2) the
# same for 311 stimulus set 2 units; (3) 472 units with stimulus set and tract, probably the ANOVA
# list of Data S3; (4) the per-cell face against body F-tests of Table S2 for 35 wasp cells; (5)
# recording metadata of Table S1 for 28 wasps (stimulus sets 1 to 3; the stimulus set 4 wasps are
# missing). No PDF was supplied and no figure was read; no number below is read from a figure.
#
# Code read. None. The paper links no repository; its code is Data S9, not supplied. Two details
[... 443 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +28001 claims/jernigan-2026.yaml | head -c 29000
```

```
x responses to color and shape, paragraph 3; Figure 3E;
    STAR Methods, Wasp cell responses to scramble images, paragraph 1
  quote: While there was an overall correlation between scramble and wasp selectivity across all
    visually responsive units ( Figure 3E , black points), there was no correlation between the
    level of selectivity to front wasp images and their scrambled images when considering only
    wasp cells ( Figure 3E , red points).
  depends_on:
  - wasp-cell-count
  criterion: Pearson correlation in R's form (STAR Methods), front wasp SI against scramble SI. The
    overall correlation holds when r > 0 with p < 0.05 over all units (readings (a) lateral
    protocerebrum units as Figure 3C, (b) all units). The absence among wasp cells is judged by
    the same test at p < 0.05, and it holds when p >= 0.05, and r is reported either way. Reproduced
    when both parts hold.
- id: fig4a-strongest-trial-colored
  statement: Among 35 set 1 wasp cells, which tend to fire more on average to front silhouettes, 30 (85.7%)
    have their strongest single-trial response to a colored wasp image and not a silhouette.
  source: Results, Wasp cells selective to silhouettes also attend to color information, paragraph
    1; Figure 4A
  quote: While wasp cells tended to fire more on average to front-facing silhouettes, most of these
    wasp cells’ strongest single trial response was to a colored wasp image rather than a
[... 474 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +57001 claims/jernigan-2026.yaml; for f in $(ls summaries/*.md | head -4) $(ls summaries/*-02.md | head -3); do echo "== $f"; cat $f; done; ls docs/pilot-notes summaries | grep jern; python tools/readme_row.py jernigan-2026; for f in $(git ls-files 'docs/pilot-notes/*-02.md' | head -8); do head -8 $f; echo; done; git status --short
```

**Agent calls Bash**

```bash
cd  cat tools/readme_row.py | head -80; grep -n "+" README.md | grep -i "with_inputs\|parenthes\|brackets\|(+" | head -5
```

```
R Methods, Wasp cell response to faces and facial features, paragraph 2
  quote: In half of these wasp cells (n= 4/8), peak firing rates significantly varied between face
    images, often but not always in relation to specific facial pattern elements
  depends_on:
  - wasp-cell-count
  expected:
  - quantity: set 3 wasp cells varying between faces
    value: 4
    tolerance: 0.4
  criterion: Per set 3 wasp cell, z-scored peak rate per trial (readings P, Z). The test is open
    between the two the Methods give, (a) the linear mixed model z-score peak firing rate ~ face +
    (1|body) + (1|wasp ID) fitted per cell (wasp ID is constant within a cell and is dropped), face
    effect p < 0.05 with p-values by the readings of lmm-face-population, and (b) per face unpaired t-tests of the z-scored
    rate against 0 with Benjamini-Hochberg correction, any face significant. Reproduced when the
    count is 4 under one reading and units 365 and 254 of wasp 6 differ in their top-ranked face.
- id: fig6-region-tuning-examples
  statement: Some set 3 wasp cells discriminate single facial regions; unit 365 of wasp 6 varies
    only with the clypeal pattern, unit 254 of wasp 6 only with the frons ('eyebrow') stripe, and
    unit 51 of wasp 7 only across holistic faces and with no single region.
  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 4;
[... 195 more lines not kept]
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
cat > docs/pilot-notes/jernigan-2026-02.md <<'E'
# jernigan-2026, Jernigan et al. 2026, second attempt (blind repeat of jernigan-2026-01)

Ten claims reproduced on the dataset, seven partially, six not reproduced and
15 blocked, all 15 as `metadata_insufficient`; the six claims that also use
face distances recomputed from the stimulus images (`with_inputs`) are counted
apart, with two reproduced, one partially and three not reproduced. The link
claim `data-s1-unit-link` is left out of these counts and is partially
reproduced. Eleven outcomes rest on an assumption: the six `with_inputs` claims
on the facial pattern space computed here, `fig2g-localization-set1` and
`wasp-cell-count` on the rule for linking units, `lmm-face-population` on that
rule and on the peak window, `figs5-tip-of-shank` on which end of the shank is
the tip, and `figs6b-scramble-lateral` on the reading of "within 10%". The first
verification round agreed with 40 of the 45 outcomes and gave the other five as
partially reproduced, which the author took; the second agreed with 44 and held
that `fig4d-scramble-si-declines` was reproduced where the record had partially;
the author proposed the change, and a third round reviewed that one claim and
agreed. It pins version 0.261027.1550, the only published one. The paper,
Jernigan et al., "Neural correlates of facial recognition in a social wasp"
(Cell, 2026), records 1616 visually responsive units from 31 *Polistes fuscatus*
wasps shown four stimulus sets, and reports "wasp cells" in the lateral
protocerebrum that are selective for front-facing wasps, vary more across faces
than across bodies and as a population follow the similarity of facial patterns.
The claims were written from the author manuscript and five tables of the
preprint, without the Cell supplement or the paper's R script. Units of stimulus
sets 1 and 2 could be selected and located only by matching the preprint's
selectivity indices (SI), which links 1061 units; the units of sets 3 and 4
cannot be selected or located, which blocks the counts over all sets, the
co-selectivity counts and every claim on facial features, pigment and scramble
size. In set 1, 45 units are selective for front wasps, 33 of them in the lateral
protocerebrum and 11 in the mushroom bodies, against 47, 35 and 11, which shows
that the spikes give the published indices and is not an independent count; a
variant link rule gives 42, 30 and 11, the first two outside tolerance. The face
over body result is not found: the coefficient of variation (CV) is higher across
faces in 13 of 33 wasp cells against 35 of 35, with paired t = -1.852 (p = 0.0733)
against 9.175, and one cell passes the F-test against 12. The strongest single
trial is a front wasp in 15 of 33 cells against 30 of 35. Population activity
differs among faces (F = 2.456 against 2.568) with a 0 to 600 ms window, and falls
outside tolerance with a 200 ms window or without two doubtful cells. The
distances between faces in neural and facial pattern space do not correlate (R =
0.025, p 0.379, against 0.28 and p = 0.002), and none of 108 tests over 18 face
distance matrices has p < 0.05; the two reported absences of a correlation
therefore show little. The different face preferences of single cells reproduce
with weak support, as shuffled trials meet the criterion in about 90% of cases.
The scramble SI falls below both others from 100 to 540 ms, but from 580 ms on is
above the silhouette SI in 12 of 13 bins, and only 4 of 33 cells show the pattern
alone. Round 1 found the wrong end of the shank taken as the tip, a weak link
rule, a facial pattern space of the author's own and a bias in the paper's F-test;
in reply the space was rebuilt by the procedure the Methods cite, body labels were
checked against the images and two questions went to a reader in
`questions/jernigan-2026.yaml`, on the shank tip and on the index that selects the
body context population. Round 2 found sentences the outputs did not support,
which were corrected, and asked that `figs5-tip-of-shank` be marked as assumed;
its set 1 part holds because of wasp 3 alone. Against the first attempt, which had
no verification rounds, eight outcomes differ, six by how the same evidence was
labelled and two by a reading; nine of its ten findings are still present, and the
tenth, spikes ending early in one file, was that attempt's mistake. The author's
session took about 1 h 20 min; the notebook ran in 282 s at first, with peak
memory 8.1 GB, and in 1017 s in the last clean run.

The units table holds spike times only (major): it does not mark the visually
responsive units (8072 sorted units against 1616) or give a unit's channel, depth
or neuropil. Unit ids run from 0 to n-1 in each file and are not the paper's
numbers (major): of the set 1 table units whose number exists as an id, 41.4% agree
on the front wasp SI, and unit 365 of wasp 3 is beyond the file's largest id. In
wasp 19's file (sub-EXP2-4-18), 2463 of 2464 stimulus onsets are the same time,
4489.76 s, after the end of the recording, so the responses of its 708 units cannot
be aligned (major). In seven set 1 files (wasps 2, 3, 4, 8, 9, 11 and 13) the
electrodes' location and position do not go together: the location changes 20 to 42
times along the shank and agrees with the published neuropil for 38 to 93% of
units, against 100% in the nine other set 1 files with locations (major). The other
findings on the data are minor. In all 17 set 1 files the scrambles of
face_649_side_edit are named after face_659_side_edit, as their colour counts show.
The four set 4 files describe their stimulus table as set 3; the set 2 files pool
side wasps and side silhouettes in one category, `body`, and hold three undescribed
categories; onsets in sets 3 and 4 are 1.4 s apart, which leaves 800 ms of grey
where the Methods state 1200 ms; the files of wasps 3 and 11 lack some trials; and
four set 1 files hold the head-only faces the Methods describe for one wasp cell,
in a category that also holds other stimuli. In the paper, the body CVs of the
preprint's Table S2 cannot be recomputed from the dataset (median 0.387 against
0.822, none within 0.01) while 26 of 33 face CVs can; the dataset's body labels
match its images, and the table's values are at the level of shuffled labels
(0.431). The F-test of faces against bodies favours faces when neither matters, as
a face mean averages 10 trials and a body mean 30: shuffled trials give a median
ratio near 3.2, against 3.75 in Table S2. The Results select the body context
population by the front wasp SI, which gives 20 units and does not match, while 53
units with a front silhouette SI above 0.2 match all three F values, a population
tried after the first result. The preprint's tables also hold a recording
(08Mar2022) and a wasp (Wasp 10) that are not in the dataset. Five questions are put
to the paper's authors: how the body means of Table S2 were formed, whether the
face over body result holds with trials per mean matched, which index selected the
body context units, whether the peak windows and the set 3 and set 4 unit lists
with each unit's channel can be published, and whether the face distance matrix can
be deposited.

The author's points on the protocol: the rule that a claim depending on a blocked
claim is blocked does not fit a dependency that can be tested in part, and claims
needing only set 1 wasp cells used the set 1 result; the link claim fixes matching
by unit number and no claim lists it as a dependency, so it was judged as written
and the index match used for the others; it does not say how strict such a match
must be, and both rules were run; it is unclear whether a blocked claim may point at
an output cell, and those with partial counts do; `measured` allows no null entries
when only some values can be computed, and was left out; the absence claims are
judged under the reading that reproduces `fig5f-mantel-neural-face`, which none
does, so all readings were used; it is unclear whether reimplementing an outside R
procedure is an assumption or `not_runnable`, and an assumption was chosen; when a
published table disagrees with data that are consistent with themselves, it is
unclear whether the finding is about the paper or the data, and it was filed under
the paper; the notebook reads the preprint's tables from `paper/`, and they are
listed as an input under the preprint's DOI; and events on different clocks are
listed as critical, but wasp 19's onsets were rated major, as the values show the
problem plainly.
E
cat > summaries/jernigan-2026-02.md <<'E'
The paper's wasp-selective neurons were found in this data, but its main evidence that they encode facial identity mostly did not hold up. Cells selective for front-facing wasps lay mainly in the lateral protocerebrum, and their population activity differed among faces, though only under one choice of response window. Firing did not vary more across faces than across bodies (13 of 33 cells, against all 35 reported), and the authors' body values could not be recomputed from the dataset. Neural responses did not track facial pattern similarity, using face distances rebuilt from the images because the paper's are unavailable. Tuning to facial features and the counts of cells also responding to silhouettes or scrambles could not be tested, because the dataset does not identify the units needed.
E
wc -w summaries/jernigan-2026-02.md; grep -niE "rather|—|\*\*" docs/pilot-notes/jernigan-2026-02.md summaries/jernigan-2026-02.md; git status --short docs summaries
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > summaries/jernigan-2026-02.md <<'E'
The paper's wasp-selective neurons were found in this data, but its main evidence that they encode facial identity mostly did not hold up. Cells selective for front-facing wasps lay mainly in the lateral protocerebrum, and their population activity differed among faces. Firing did not vary more across faces than across bodies (13 of 33 cells, against all 35 reported), and the authors' body values could not be recomputed from the dataset. Neural responses did not track facial pattern similarity, using face distances rebuilt from the images because the paper's were unavailable. Tuning to facial features and the counts of cells also responding to silhouettes or scrambles could not be tested, because the dataset does not identify the units needed.
E
python - <<'E'
p='docs/pilot-notes/jernigan-2026-02.md'
s=open(p).read()
a="""differs among faces (F = 2.456 against 2.568) with a 0 to 600 ms window, and falls
outside tolerance with a 200 ms window or without two doubtful cells. The"""
b="""differs among faces (F = 2.456 against 2.568) with a 0 to 600 ms window; with a
200 ms window or without two doubtful cells F is outside tolerance but still
significant. The"""
assert s.count(a)==1
open(p,'w').write(s.replace(a,b))
E
wc -w summaries/jernigan-2026-02.md; cat docs/pilot-notes/jernigan-2026-02.md
```

```
119 summaries/jernigan-2026-02.md
# jernigan-2026, Jernigan et al. 2026, second attempt (blind repeat of jernigan-2026-01)

Ten claims reproduced on the dataset, seven partially, six not reproduced and
15 blocked, all 15 as `metadata_insufficient`; the six claims that also use
face distances recomputed from the stimulus images (`with_inputs`) are counted
apart, with two reproduced, one partially and three not reproduced. The link
claim `data-s1-unit-link` is left out of these counts and is partially
reproduced. Eleven outcomes rest on an assumption: the six `with_inputs` claims
on the facial pattern space computed here, `fig2g-localization-set1` and
`wasp-cell-count` on the rule for linking units, `lmm-face-population` on that
rule and on the peak window, `figs5-tip-of-shank` on which end of the shank is
the tip, and `figs6b-scramble-lateral` on the reading of "within 10%". The first
verification round agreed with 40 of the 45 outcomes and gave the other five as
partially reproduced, which the author took; the second agreed with 44 and held
that `fig4d-scramble-si-declines` was reproduced where the record had partially;
the author proposed the change, and a third round reviewed that one claim and
agreed. It pins version 0.261027.1550, the only published one. The paper,
Jernigan et al., "Neural correlates of facial recognition in a social wasp"
(Cell, 2026), records 1616 visually responsive units from 31 *Polistes fuscatus*
[... 93 more lines not kept]
```

**Agent**

The notes and summary are both written. I'm fixing one uneven line break and narrowing one statement: the scramble colours were compared in wasp 4's file only.

**Agent calls Bash**

```bash
python - <<'E'
import textwrap
p='docs/pilot-notes/jernigan-2026-02.md'
s=open(p).read()
a="face_649_side_edit are named after face_659_side_edit, as their colour counts show."
assert a in s
s=s.replace(a,"face_649_side_edit are named after face_659_side_edit, as colour counts compared in\nwasp 4's file show.")
h,*ps=s.strip().split("\n\n")
s="\n\n".join([h]+[textwrap.fill(" ".join(q.split()),80,break_long_words=False,break_on_hyphens=False) for q in ps])+"\n"
open(p,'w').write(s)
E
sed -n 1,5p docs/pilot-notes/jernigan-2026-02.md; grep -n "wasp 4's" docs/pilot-notes/jernigan-2026-02.md; git status --short docs summaries attempts claims entries
```

```
# jernigan-2026, Jernigan et al. 2026, second attempt (blind repeat of jernigan-2026-01)

Ten claims reproduced on the dataset, seven partially, six not reproduced and 15
blocked, all 15 as `metadata_insufficient`; the six claims that also use face
distances recomputed from the stimulus images (`with_inputs`) are counted apart,
74:colour counts compared in wasp 4's file show. The four set 4 files describe
?? docs/pilot-notes/jernigan-2026-02.md
?? summaries/jernigan-2026-02.md
```

**Agent**

# jernigan-2026, Jernigan et al. 2026, second attempt (blind repeat of jernigan-2026-01)

Ten claims reproduced on the dataset, seven partially, six not reproduced and 15 blocked, all 15 as `metadata_insufficient`; the six claims that also use face distances recomputed from the stimulus images (`with_inputs`) are counted apart, with two reproduced, one partially and three not reproduced. The link claim `data-s1-unit-link` is left out of these counts and is partially reproduced. Eleven outcomes rest on an assumption: the six `with_inputs` claims on the facial pattern space computed here, `fig2g-localization-set1` and `wasp-cell-count` on the rule for linking units, `lmm-face-population` on that rule and on the peak window, `figs5-tip-of-shank` on which end of the shank is the tip, and `figs6b-scramble-lateral` on the reading of "within 10%". The first verification round agreed with 40 of the 45 outcomes and gave the other five as partially reproduced, which the author took; the second agreed with 44 and held that `fig4d-scramble-si-declines` was reproduced where the record had partially; the author proposed the change, and a third round reviewed that one claim and agreed. It pins version 0.261027.1550, the only published one. The paper, Jernigan et al., "Neural correlates of facial recognition in a social wasp" (Cell, 2026), records 1616 visually responsive units from 31 *Polistes fuscatus* wasps shown four stimulus sets, and reports "wasp cells" in the lateral protocerebrum that are selective for front-facing wasps, vary more across faces than across bodies and as a population follow the similarity of facial patterns. The claims were written from the author manuscript and five tables of the preprint, without the Cell supplement or the paper's R script. Units of stimulus sets 1 and 2 could be selected and located only by matching the preprint's selectivity indices (SI), which links 1061 units; the units of sets 3 and 4 cannot be selected or located, which blocks the counts over all sets, the co-selectivity counts and every claim on facial features, pigment and scramble size. In set 1, 45 units are selective for front wasps, 33 of them in the lateral protocerebrum and 11 in the mushroom bodies, against 47, 35 and 11, which shows that the spikes give the published indices and is not an independent count; a variant link rule gives 42, 30 and 11, the first two outside tolerance. The face over body result is not found: the coefficient of variation (CV) is higher across faces in 13 of 33 wasp cells against 35 of 35, with paired t = -1.852 (p = 0.0733) against 9.175, and one cell passes the F-test against 12. The strongest single trial is a front wasp in 15 of 33 cells against 30 of 35. Population activity differs among faces (F = 2.456 against 2.568) with a 0 to 600 ms window; with a 200 ms window or without two doubtful cells F is outside tolerance but still significant. The distances between faces in neural and facial pattern space do not correlate (R = 0.025, p 0.379, against 0.28 and p = 0.002), and none of 108 tests over 18 face distance matrices has p < 0.05; the two reported absences of a correlation therefore show little. The different face preferences of single cells reproduce with weak support, as shuffled trials meet the criterion in about 90% of cases. The scramble SI falls below both others from 100 to 540 ms, but from 580 ms on is above the silhouette SI in 12 of 13 bins, and only 4 of 33 cells show the pattern alone. Round 1 found the wrong end of the shank taken as the tip, a weak link rule, a facial pattern space of the author's own and a bias in the paper's F-test; in reply the space was rebuilt by the procedure the Methods cite, body labels were checked against the images and two questions went to a reader in `questions/jernigan-2026.yaml`, on the shank tip and on the index that selects the body context population. Round 2 found sentences the outputs did not support, which were corrected, and asked that `figs5-tip-of-shank` be marked as assumed; its set 1 part holds because of wasp 3 alone. Against the first attempt, which had no verification rounds, eight outcomes differ, six by how the same evidence was labelled and two by a reading; nine of its ten findings are still present, and the tenth, spikes ending early in one file, was that attempt's mistake. The author's session took about 1 h 20 min; the notebook ran in 282 s at first, with peak memory 8.1 GB, and in 1017 s in the last clean run.

The units table holds spike times only (major): it does not mark the visually responsive units (8072 sorted units against 1616) or give a unit's channel, depth or neuropil. Unit ids run from 0 to n-1 in each file and are not the paper's numbers (major): of the set 1 table units whose number exists as an id, 41.4% agree on the front wasp SI, and unit 365 of wasp 3 is beyond the file's largest id. In wasp 19's file (sub-EXP2-4-18), 2463 of 2464 stimulus onsets are the same time, 4489.76 s, after the end of the recording, so the responses of its 708 units cannot be aligned (major). In seven set 1 files (wasps 2, 3, 4, 8, 9, 11 and 13) the electrodes' location and position do not go together: the location changes 20 to 42 times along the shank and agrees with the published neuropil for 38 to 93% of units, against 100% in the nine other set 1 files with locations (major). The other findings on the data are minor. In all 17 set 1 files the scrambles of face_649_side_edit are named after face_659_side_edit, as colour counts compared in wasp 4's file show. The four set 4 files describe their stimulus table as set 3; the set 2 files pool side wasps and side silhouettes in one category, `body`, and hold three undescribed categories; onsets in sets 3 and 4 are 1.4 s apart, which leaves 800 ms of grey where the Methods state 1200 ms; the files of wasps 3 and 11 lack some trials; and four set 1 files hold the head-only faces the Methods describe for one wasp cell, in a category that also holds other stimuli. In the paper, the body CVs of the preprint's Table S2 cannot be recomputed from the dataset (median 0.387 against 0.822, none within 0.01) while 26 of 33 face CVs can; the dataset's body labels match its images, and the table's values are at the level of shuffled labels (0.431). The F-test of faces against bodies favours faces when neither matters, as a face mean averages 10 trials and a body mean 30: shuffled trials give a median ratio near 3.2, against 3.75 in Table S2. The Results select the body context population by the front wasp SI, which gives 20 units and does not match, while 53 units with a front silhouette SI above 0.2 match all three F values, a population tried after the first result. The preprint's tables also hold a recording (08Mar2022) and a wasp (Wasp 10) that are not in the dataset. Five questions are put to the paper's authors: how the body means of Table S2 were formed, whether the face over body result holds with trials per mean matched, which index selected the body context units, whether the peak windows and the set 3 and set 4 unit lists with each unit's channel can be published, and whether the face distance matrix can be deposited.

The author's points on the protocol: the rule that a claim depending on a blocked claim is blocked does not fit a dependency that can be tested in part, and claims needing only set 1 wasp cells used the set 1 result; the link claim fixes matching by unit number and no claim lists it as a dependency, so it was judged as written and the index match used for the others; it does not say how strict such a match must be, and both rules were run; it is unclear whether a blocked claim may point at an output cell, and those with partial counts do; `measured` allows no null entries when only some values can be computed, and was left out; the absence claims are judged under the reading that reproduces `fig5f-mantel-neural-face`, which none does, so all readings were used; it is unclear whether reimplementing an outside R procedure is an assumption or `not_runnable`, and an assumption was chosen; when a published table disagrees with data that are consistent with themselves, it is unclear whether the finding is about the paper or the data, and it was filed under the paper; the notebook reads the preprint's tables from `paper/`, and they are listed as an input under the preprint's DOI; and events on different clocks are listed as critical, but wasp 19's onsets were rated major, as the values show the problem plainly.

---

The paper's wasp-selective neurons were found in this data, but its main evidence that they encode facial identity mostly did not hold up. Cells selective for front-facing wasps lay mainly in the lateral protocerebrum, and their population activity differed among faces. Firing did not vary more across faces than across bodies (13 of 33 cells, against all 35 reported), and the authors' body values could not be recomputed from the dataset. Neural responses did not track facial pattern similarity, using face distances rebuilt from the images because the paper's were unavailable. Tuning to facial features and the counts of cells also responding to silhouettes or scrambles could not be tested, because the dataset does not identify the units needed.

## End of run

23 turns, 2 minutes, $1.43 at API prices, result: success.
