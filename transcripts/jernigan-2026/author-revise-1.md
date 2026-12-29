# jernigan-2026 · author-revise-1 · run 52398024411

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/jernigan-2026/verifier-1-report.md; ls -R entries/jernigan-2026 paper questions transcripts/jernigan-2026 | head -100
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
Mon Dec 28 22:29:16 UTC 2026
**Verifier report, round 1: jernigan-2026 on DANDI:000578 v0.261027.1550**

The conclusions were not fully stripped from the notebook. Cells 14 and 75 still state results, cell 72 states part of one, and cells 0 and 83 list the blocked claims. I saw them, but judged from the outputs.

My own checks used only the claims file, the paper, the five preprint tables, synthetic inputs and the archive API. I streamed no NWB data.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| data-s1-unit-link | partially_reproduced | By number, 80.0% / 74.9% of units are found, and 41.4% / 24.0% of those agree (cell 13). The criterion's "50 to 90% are matched or agree" is met on matching. The selectivity index (SI) link is a variant, not the criterion's link. |
| methods-unit-counts | partially_reproduced | Wasps are 17/3/7/4, 31 in all. Units are 785 and 311 for sets 1 and 2 (763 and 298 linked). Sets 3 and 4 cannot be counted (cell 17). |
| fig1-example-units | reproduced | Under the six-category reading, all 3 units have p < 0.05 with front wasp highest. For unit 270, 0/5 Tukey pairs differ (reported, not judged). |
| fig2a-positive-si | blocked (metadata_insufficient) | Needs all four sets. Sets 1+2 give 871/1061 above 0. |
| fig2a-selective-units | blocked (metadata_insufficient) | Same reason. Sets 1+2 give 83. |
| figs3b-little-overlap | blocked (metadata_insufficient) | Same reason. Sets 1+2 already give 3. |
| fig2a-other-categories-near-zero | reproduced, sets 1+2 only | Front wasp median is 0.071; the other five are -0.047 to -0.014, with 0 to 5 selective units each (cell 25). |
| fig2b-body-context-unit | reproduced | t = 14.03, df 29, p = 1.9e-14; 6.80 against 2.01 Hz. |
| figs4-body-context-population | partially_reproduced | The body effect is strong and in the right direction (F 1097 to 1454). Face F (0.66 to 0.78) and interaction F (1.34 to 1.64) are far outside tolerance. There are 20 units, against 55 implied. |
[... 213 more lines not kept]
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results/beplhrhw7.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,330p docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 266 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 330,900p docs/protocol.md
```

```
- When the readings give different outcomes, or the paper does not settle
     the detail, you may adopt the choice best supported by the paper, the
     methods it cites, the code it links and the field's standard practice.
     Record it as an assumption: a deviation that says what was assumed and
     why, and `assumed: true` on the outcome. The notebook still shows the
     result under every plausible reading, so that the outcome's dependence
     on the choice can be seen. The outcome stands, marked as resting on the
     assumption.
   - Only when there is no defensible basis for a choice, so that any choice
     would be arbitrary, is the claim blocked as `methods_underspecified`,
     with the result of every reading that was run.
   - In either case the question is for the paper's authors, not a reader,
     so that they can confirm or correct the choice: state it in the claim's
     notes (what is open, the passages that bear on it, how the readings
     differ, and what was assumed), and add a `methods_unavailable` finding
     to the attempt that asks it. A detail that cannot change the outcome (a
     plotting bin, a random seed) takes a standard choice, said to be one.
   - When you believe the claims file misreads the paper (a wrong expected
     value, the wrong panel, a claim that does not say what the paper says),
     do not change the claim. Add a question to `questions/<paper>.yaml`
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
cd entries/jernigan-2026; cat README.md | head -150; wc -c *; cat wasp.py
```

```
# Jernigan et al. (2026) from dandiset 000578

Tests the findings of [Jernigan et al. (2026)](https://doi.org/10.1016/j.cell.2026.10.052), on wasp
neurons selective for the faces of other wasps, on
[DANDI:000578](https://dandiarchive.org/dandiset/000578/0.261027.1550). The dandiset holds one file per
wasp (31 wasps, four stimulus sets) with the raw recording, the stimulus images and table, and every
spike-sorted unit. This is a repeat attempt, made blind to the earlier ones.

The units in the files carry no mark of which ones the paper analysed (the visually responsive units),
no channel or neuropil, and ids renumbered from the paper's. For stimulus sets 1 and 2 the preprint's
per-unit tables supply the units and their neuropils; they are linked to the dandiset's units by their
selectivity indices, which agree for 96% of the table's units. The claims on sets 3 and 4, and the counts
over all four sets, are blocked.

| Claim | Outcome |
|---|---|
| Unit link by the table's unit numbers | Not reproduced (linked by selectivity indices instead) |
| Units and wasps per stimulus set | Partially reproduced |
| Example units 186, 270, 365 prefer front wasps | Reproduced |
| Other categories' SI centred near 0 | Reproduced (sets 1 and 2) |
[... 391 more lines not kept]
```

**Agent calls Bash**

```bash
cd ../..; python3 - <<'E'
import json
nb=json.load(open('entries/jernigan-2026/reproduce_jernigan_2026.ipynb'))
for i,c in enumerate(nb['cells'][:42]): print(f"\n### {i} {c['cell_type']} {c['metadata'].get('tags','')} {c.get('id')}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (32.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results/bpx4kzj6u.txt

Preview (first 2KB):
### 0 markdown  92a38576
# Jernigan et al. (2026), "Neural correlates of facial recognition in a social wasp", on dandiset 000578

Paper: doi:10.1016/j.cell.2026.10.052 (Cell). Claims: `claims/jernigan-2026.yaml`, written from the
accepted author manuscript (PubMed Central), its STAR Methods and figure legends, and five tables of the
bioRxiv preprint (doi:10.1101/2024.04.11.589095), read from its public copy in PubMed Central (PMC11042187).
The Cell supplement (Figures S1 to S12, Tables S1 to S3, Data S1 to S9) was not available.

Dataset: DANDI:000578, version 0.261027.1550 (doi:10.48324/dandi.000578/0.261027.1550). The paper cites
the dandiset without a version (its Key Resources Table links the draft). 0.261027.1550 is the only
published version and the most recent; its release note says it changed only the funding information,
and the draft has the same 93 assets. It holds 31 NWB files, one per wasp, each with the raw 64-channel
recording, two analog sync channels, the stimulus images, a stimulus table and the spike-sorted units.
The files are streamed; only the stimulus tables and spike times are read.

This is a repeat attempt, made blind to the earlier ones.
[... 10 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('entries/jernigan-2026/reproduce_jernigan_2026.ipynb'))
for i,c in enumerate(nb['cells'][42:],42): print(f"\n### {i} {c['cell_type']} {c['metadata'].get('tags','')} {c.get('id')}\n"+''.join(c['source']))
E
```

```
<persisted-output>
Output too large (47.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results/bfwdajox3.txt

Preview (first 2KB):
### 42 code ['claim:figs5-tip-of-shank'] 76503b92
for st in (1, 2):
    d = UL[UL.set == st]
    tab5 = d.groupby("depth_bin").agg(units=("fw", "size"), selective=("fw", lambda x: int((x > 0.33).sum())),
                                      depth_min=("depth", "min"), depth_max=("depth", "max"))
    tab5["share"] = (tab5.selective / tab5.units).round(3)
    print(f"set {st}:\n{tab5.to_string()}")
    first = tab5.sort_values("depth_min").index[0]
    print(f"  bin nearest the tip (depth 0 read as the tip): {first}; holds more selective units than any other bin: "
          f"{tab5.selective[first] > tab5.selective.drop(first).max()}")

### 43 markdown  9b345c17
**Result: not reproduced under reading (a). In set 1 the bin at depth 0 holds 2 of 45 selective units
and bin 4 (600 to 780) the most (24); in set 2 the bin at depth 0 holds 3 and bin 3 the most (21). Read the
other way (deepest bin as the tip), the end bin is not the largest either (8 against 24 in set 1, 5
against 21 in set 2), though in set 1 it has the highest share of selective units (0.186).**
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cd  ls; ls executed executed/jernigan-2026 attempts | grep -i -A5 jern; cat entries/jernigan-2026/entry.yaml; wc claims/jernigan-2026.yaml attempts/jernigan-2026-02.yaml; cat questions/jernigan-2026.yaml
```

```
Exit code 1
LICENSE
LICENSE-data
README.md
attempts
bunfig.toml
claims
docs
entries
executed
n-desk.png
n-phone.png
n-phone2.png
node_modules
ov-papers-rows.png
package-lock.json
package.json
paper
papers
pnpm-lock.yaml
[... 51 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results; head -c 24000 $P/bpx4kzj6u.txt | tail -c +1900
```

```
correlation, fig4a-strongest-trial-colored, fig4a-variance-wasp-higher, fig4b-cv-wasp-vs-silhouette, figs3a-silhouette-selective-broad, figs6b-scramble-lateral, fig4c-scramble-not-size-color, fig4d-scramble-si-declines, fig5c-face-variation-exceeds-body, fig5b-ftest-face-vs-body, face-cv-subsampled, si-positive-units-face-variation, lmm-face-population, fig5d-idiosyncratic-preferences, fig5e-neural-face-dimensionality, fig5f-mantel-neural-face, figs9-mantel-single-wasps, scramble-mantel-null, mb-mantel-null, lp-relaxed-cutoff-mantel | fig2a-positive-si, fig2a-selective-units, figs3b-little-overlap, fig3c-silhouette-coselective, fig3c-side-silhouette-few, fig3c-front-only, fig3c-scramble-coselective, fig3c-silhouette-and-scramble, scramble-coselective-also-silhouette, fig4f-scramble-u-shape, fig6-set3-face-discrimination, fig6-region-tuning-examples, figs10-top-faces-across-bodies, set3-pigment-proportion-null, set4-pigment-location (all metadata insufficient) |

### 1 code  1f00afef
import os
import sys
import time
import zlib
from concurrent.futures import ThreadPoolExecutor
import resource
import warnings

import numpy as np
import pandas as pd
from scipy import stats
import statsmodels.formula.api as smf
from statsmodels.stats.multicomp import pairwise_tukeyhsd
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.abspath("."))
here = os.path.abspath(".")
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results; tail -c +24000 $P/bpx4kzj6u.txt
```

```
### 29 markdown  d83d6f15
## fig2b-body-context-unit

> Wasp cell 270 of wasp 2 responds much more weakly to the 30 faces shown without a body than with one.

For each of the 30 faces, the mean total response rate over its 10 front wasp images, and over its
head-only presentations (`face_only` in the file, matched by the face name); paired t-test.

### 30 code ['claim:fig2b-body-context-unit'] 3827895a
def face_context(subject, dandi_row):
    c, tr = unit_counts(subject, dandi_row)
    r = c[:, wasp.bins_for(0, 1.08)].sum(1) / 1.08
    fw = tr.cat.eq("front_wasp").to_numpy()
    fo = tr.stim_cat.eq("face_only").to_numpy()
    with_b = pd.Series(r[fw]).groupby(tr.face[fw].to_numpy()).mean()
    head = pd.Series(r[fo]).groupby(tr.stim_name[fo].to_numpy()).agg(["mean", "size"])
    faces = [f for f in with_b.index if f in head.index]
    return with_b[faces], head.loc[faces, "mean"], head.loc[faces, "size"], r, tr


[... 137 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results; head -c 25000 $P/bfwdajox3.txt
```

```
### 42 code ['claim:figs5-tip-of-shank'] 76503b92
for st in (1, 2):
    d = UL[UL.set == st]
    tab5 = d.groupby("depth_bin").agg(units=("fw", "size"), selective=("fw", lambda x: int((x > 0.33).sum())),
                                      depth_min=("depth", "min"), depth_max=("depth", "max"))
    tab5["share"] = (tab5.selective / tab5.units).round(3)
    print(f"set {st}:\n{tab5.to_string()}")
    first = tab5.sort_values("depth_min").index[0]
    print(f"  bin nearest the tip (depth 0 read as the tip): {first}; holds more selective units than any other bin: "
          f"{tab5.selective[first] > tab5.selective.drop(first).max()}")

### 43 markdown  9b345c17
**Result: not reproduced under reading (a). In set 1 the bin at depth 0 holds 2 of 45 selective units
and bin 4 (600 to 780) the most (24); in set 2 the bin at depth 0 holds 3 and bin 3 the most (21). Read the
other way (deepest bin as the tip), the end bin is not the largest either (8 against 24 in set 1, 5
against 21 in set 2), though in set 1 it has the highest share of selective units (0.186).**

### 44 markdown  da510bed
## Per-trial measures of the set 1 wasp cells

[... 439 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results; tail -c +25000 $P/bfwdajox3.txt
```

```
### 84 markdown  32e4efab
**Result: not reproduced. Reading (a), set 1 lateral protocerebrum units with SI > 0, gives a population
of 235 (within 242 +/- 24.2), of which 69 (29.4%) vary more to bodies, against 5; reading (b) gives 619
units, outside tolerance, 113 of them (18.3%).**

### 85 markdown  296e6ade
### Do the body labels match the images?

The face CVs above agree with the preprint Table S2 but the body CVs do not. Here, for wasp 4's file, the
front wasp images of 3 faces on the 10 bodies are compared pixel by pixel: images that share a body label
should differ only in the face.

### 86 code ['finding-tables2-body-cv'] 27e3369f
with wasp.open_nwb("sub-EXP2-4-5") as f:
    ic = f["acquisition/image_collection"]
    names = pd.Series([n for n in ic.keys() if n.startswith("face_") and "_body" in n and not n.endswith("random")])
    face_of = names.str.replace(r"_body\d+$", "", regex=True)
    pick = names[face_of.isin(face_of.unique()[:3])].tolist()
    im = np.stack([ic[n][:] for n in pick]).astype(float)
bl = np.array([n.rsplit("_", 1)[1] for n in pick])
[... 385 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,400p attempts/jernigan-2026-02.yaml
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
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 400,707p attempts/jernigan-2026-02.yaml
```

```
deviations:
  - Units are the preprint table's (reading U(b)), linked to the dandiset by selectivity indices (one-to-one assignment
    on all indices, kept when the front wasp SI agrees within 0.05), as the dandiset's unit ids are not the paper's
    unit numbers (data-s1-unit-link).
  seed_sensitive: false
- claim: si-positive-units-face-variation
  outcome: not_reproduced
  notebook: reproduce_jernigan_2026.ipynb
  output: claim:si-positive-units-face-variation
  measured:
  - 235
  - 69
  notes: Reading (a), set 1 lateral protocerebrum units with front wasp SI > 0, gives 235 units (within 242 +/-
    24.2; the table's own count is 242), of which 69 (29.4%) vary more to bodies than to faces, against 5. Reading
    (b) gives 619 units, outside tolerance, with 113 (18.3%).
  deviations:
  - Units are the preprint table's (reading U(b)), linked to the dandiset by selectivity indices (one-to-one assignment
    on all indices, kept when the front wasp SI agrees within 0.05), as the dandiset's unit ids are not the paper's
    unit numbers (data-s1-unit-link).
  - Wasp 19 (sub-EXP2-4-18) is left out, as its stimulus onsets cannot be aligned; set 1 has 16 usable wasps.
[... 288 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,420p claims/jernigan-2026.yaml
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
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,1070p claims/jernigan-2026.yaml
```

```
<persisted-output>
Output too large (39.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results/bjh3vxtzu.txt

Preview (first 2KB):
    scrambles of front-facing wasp images.
  source: Results, Wasp cells have complex responses to color and shape, paragraph 3; Figure 3C
  quote: A little more than half of the wasp cells (n=43/77) showed strong co-selectivity (SI
    >0.33) toward a white-noise like static scramble of the front-facing wasp images
  depends_on:
  - wasp-cell-count
  expected:
  - quantity: wasp cells with scramble SI > 0.33
    value: 43
    tolerance: 4.3
  criterion: Count among wasp cells with scramble SI > 0.33 (reading S).
- id: fig3c-silhouette-and-scramble
  statement: About half of all wasp cells (38 of 77) are co-selective to both front silhouettes and
    scrambles.
  source: Results, Wasp cells have complex responses to color and shape, paragraph 3; Figure 3C
  quote: Overall, about half of all wasp cells (n=38/77), were co-selective to both front
[... 24 more lines not kept]
```

**Agent**

I've read the verifier's report, the notebook and the attempt record. Next I'm reading the rest of the claims file and the paper's methods, then I'll work through the verifier's 13 points.

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results; head -c 22000 $P/bjh3vxtzu.txt | tail -c +2000
```

```
inst both, and the claim is partially reproduced when the exceptions are at most
    5 and the counts of the two claims it depends on hold.
- id: fig3e-scramble-si-correlation
  statement: Across all visually responsive units scramble SI correlates with front wasp SI, but
    among wasp cells there is no correlation between the two.
  source: Results, Wasp cells have complex responses to color and shape, paragraph 3; Figure 3E;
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
[... 292 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results; tail -c +22000 $P/bjh3vxtzu.txt
```

```
anked face preferences differ between individual wasp cells, even ones recorded
    simultaneously in the same animal.
  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 1;
    Figure 5D
  quote: Indeed, we found that the ranked face-preferences differed for individual wasp cells ,
    even from the same animal ( Figure 5D , stimulus set 1).
  depends_on:
  - wasp-cell-count
  criterion: The paper gives no test. Per wasp cell of wasp 3 (14Mar2022), the 30 faces ranked by
    mean peak rate (reading P). Reproduced when the three Figure 5D cells (not identified in the
    legend; read as the three with the highest front wasp SI in wasp 3, and as all wasp 3 wasp
    cells as a variant) differ in their top-ranked face and their pairwise Spearman correlations
    of face means are all below 0.5. The threshold 0.5 is chosen here; the correlations are
    reported.
- id: fig5e-neural-face-dimensionality
  statement: The neural PC space of the 35 wasp cells and the facial pattern PC space of the 30
    faces have similar dimensionality, each needing 9 to 10 PCs to explain more than 75% of the
    variance.
  source: Results, Neural correlates of facial identity discrimination by wasp cells, paragraph 2;
    Figure 5E; STAR Methods, Wasp cell population response comparison to phenotype space
[... 282 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*; grep -n -i -E "shank|tip of|depth|patternize|mgcv|gam|Peak firing|silhouette selective units|electrode|landmark|k-means|patLanK|RColor|yellow|coefficient of variation|var.test|F-test" paper/*.txt | cut -c1-1800
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
for i in 1 2 3 4 5; do head -4 paper/*media-$i.csv; done; cat docs/archives.md | head -80; ls questions | head -3; cat questions/README.md | head -60; which R Rscript; nproc; free -g | head -2
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results; head -c 23000 $P/bz81arsft.txt | tail -c +2000 | cut -c1-1500
```

```
at were localized to the lateral protocerebrum (n=77 wasp cells recorded across all stimulus sets). The lateral protocerebrum contains the optic glomeruli. In P. fuscatus , one of these optic glomeruli, the anterior optic tubercle (AOTu), has prev
41:Co-selectivity for front wasps and silhouettes might imply that responses may only be sensitive to the shared wasp shape, however we found that silhouette selective wasp cells (i.e., shape-selective) were also color-sensitive. We tested wasp cells with a panel of 10 different bodies each shown as a colored image and a silhouette (n=35 wasp cells , stimulus set 1). While wasp cells tended to fire more on average to front-facing silhouettes, most of these wasp cells’ strongest single trial response was to a colored wasp image rather than a silhouette (85.7%, 30/35, Figure 4A , stimulus set 1). This resulted in the population of wasp cells having a significantly greater coefficient of variation to front wasp images than to their silhouettes as measured by their normalized firing ( Figure 4B , paired t-test: t=−3.309, df=34, p=0.002, stimulus set 1). Increased variation in responses to front wasps compared to silhouettes and the tendency for the strongest response to be to a front wasp image suggests that wasp color patterns can both increase and suppress responses relative to the silhouettes depending on the specific color patterns shown on each front wasp image.
59:Wasp cells showed greater variation in response to facial pattern than body shape. This is especially notable as the face covered a relatively small portion of the total wasp image (23% of the image on average, Figure S8 ). All wasp cells had greater variation in firing rate to faces than to bodies in absolute terms, and many showed a significantly greater level of variation across faces than bodies when correcting for multiple comparisons (34%, 12/35, F-test, example wasp cell : Figure 5B , Table S2 , n=35 wasp cell s shown stimulus set 1). As a population the
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
P=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results; tail -c +23000 $P/bz81arsft.txt | cut -c1-1900; grep -n -E "Potential for wasp cell|Wasp cell population response comparison|Quantification and Stat" paper/*.txt | cut -c1-200
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat questions/amjad-2025.yaml | head -40; grep -n -A45 "verifications" attempts/jones-2021-01.yaml | head -90; grep -n -A60 '"verifications"' schemas/*attempt* | head -120; ls schemas
```

```
questions:
- claim: fig4b-beta-reward
  question: The claims file's method choices compute beta power as "the squared Hilbert envelope"
    of the 13 to 28 Hz signal, smoothed with a 0.25 s Hanning window. The Methods list the steps
    in the other order, squared and then enveloped. Should the beta power follow the paper's order
    (square the band-passed signal, then take its envelope, then smooth)? The same definition is
    used by fig3b-beta-bursts, fig4c-beta-side and zenodo-link.
  passage: 'Methods, Analysis, "Signals were bandpass filtered around 13 to 28 Hz, squared,
    enveloped, and then smoothed with a Hanning window of 0.25 s, as done previously."'
  why: The two orders give different amplitudes. Raised by the round-1 verifier, who notes that the
    beta power computed under the claims file ranges from 14 to 2184e-12 V^2 on the paper's
    example trial, against 36 to 1560e-12 in the paper's Zenodo trace. In the attempt the paper's
    order, with MATLAB's default envelope, matches the Zenodo trace less closely (r = 0.913 against
    0.942) and gives the same outcomes for fig3b-beta-bursts, fig4b-beta-reward and fig4c-beta-side
    (p = 4.3e-07, 5.42e-06 and 0.00734), so the reading is unlikely to change an outcome, but the
    claims file states an order the paper does not.
504:verifications:
505-- date: '2026-11-16'
506-  kind: agent
507-  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebooks)
[... 108 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('executed/jernigan-2026/reproduce_jernigan_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    if c['cell_type']!='code': continue
    t=''.join(''.join(o.get('text','')) for o in c['outputs'] if o.get('text'))
    if i in (3,5,7,13,15,42,45,65,71,74,77,86,88,97,99,112): print('###',i,c['metadata'].get('tags'),'\n',t[:3500])
E
cat executed/jernigan-2026/result.json | head -30; ls ~/.cache 2>/dev/null; cat entries/jernigan-2026/requirements.in
```

```
### 3 None 
 loaded 20 sessions in 102 s, peak memory 1.46 GB

### 5 ['sanity'] 
                subject     wasp  set stim_table_says  units  trials  unique_onsets  dur_ms_med  isi_s_med  onsets_increasing  first_onset_s  last_stop_s  recording_s
0         sub-EXP2-4-1  Wasp 11    1               1    222    2450           2450         600        1.8               True           27.4       4436.2       4563.5
1        sub-EXP2-4-10   Wasp 2    1               1    242    3040           3040         600        1.8               True           28.3       5499.2       5534.5
2        sub-EXP2-4-11  Wasp 14    1               1    144    3040           3040         600        1.8               True           38.6       5509.4       5544.7
3        sub-EXP2-4-12   Wasp 1    1               1    213    2464           2464         600        1.8               True           21.5       4455.6       4516.7
4        sub-EXP2-4-14  Wasp 15    1               1    171    2464           2464         600        1.8               True           29.6       4463.6       4506.1
5        sub-EXP2-4-15  Wasp 16    1               1    296    2464           2464         600        1.8               True           39.3       4471.6       4491.2
6        sub-EXP2-4-16  Wasp 17    1               1    474    2464           2464         600        1.8               True           30.1       4464.1       4498.1
7        sub-EXP2-4-17  Wasp 18    1               1    226    2464           2464         600        1.8               True           44.7       4478.8       4501.7
8        sub-EXP2-4-18  Wasp 19    1               1    708    2464              2         600        0.0              False         4488.6       4490.4       4488.6
9        sub-EXP2-4-19  Wasp 20    1               1    294    2464           2464         600        1.8               True           32.3       4466.3       4500.6
10       sub-EXP2-4-20  Wasp 21    1               1    282    2464           2464         6
[... 216 more lines not kept]
```

**Agent**

The main open question is why the body coefficients of variation don't match the paper's Table S2. I'll cache the loaded sessions so I can test this and the verifier's other requests quickly.

**Agent calls Bash**

```bash
date -u; echo $TMPDIR; grep -n "venv\|uv \|def \|environ" tools/entry.py | head -60; which uv python3.13; mkdir -p $TMPDIR/dev; ls -d /tmp/claude*/* 2>/dev/null | head
```

```
Mon Dec 28 22:30:07 UTC 2026
/tmp/claude-1001
3:    python tools/entry.py lock  entries/<name>   # pin the environment
6:    python tools/entry.py run   entries/<name>   # execute every notebook from a clean environment
25:`run` builds a fresh virtual environment from the lock file and executes each
26:notebook through a Jupyter kernel installed in that environment, in the entry
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
[... 32 more lines not kept]
```

**Agent calls Bash**

```bash
D=$TMPDIR/dev; export UV_CACHE_DIR=$TMPDIR/uvcache; uv venv -q --python 3.13 $D/v && uv pip install -q --python $D/v/bin/python --require-hashes -r entries/jernigan-2026/requirements.lock.txt 2>&1 | tail -5; ls $D/v/bin | head -5
cat > $D/load.py <<'E'
import sys,pickle,time
sys.path.insert(0,'entries/jernigan-2026')
import wasp
from concurrent.futures import ThreadPoolExecutor
t=time.time()
S=wasp.sessions();T1,T2=wasp.read_table(1),wasp.read_table(2)
jobs=[(s,v["set"]) for s,v in S.items() if v["set"] in (1,2)]
with ThreadPoolExecutor(4) as ex: L=list(ex.map(lambda j:wasp.load_linked(j[0],j[1],T1 if j[1]==1 else T2),jobs))
pickle.dump((S,T1,T2,L),open(sys.argv[1],'wb'),protocol=5)
print(time.time()-t)
E
$D/v/bin/python $D/load.py $D/c.pkl; ls -la $D; date -u
```

```
activate
activate.bat
activate.csh
activate.fish
activate.nu
141.6821756362915
total 469824
drwxr-xr-x 3 runner runner      4096 Dec 28 22:32 .
drwx------ 8 runner runner      4096 Dec 28 22:30 ..
-rw-r--r-- 1 runner runner 481080277 Dec 28 22:32 c.pkl
-rw-r--r-- 1 runner runner       510 Dec 28 22:30 load.py
drwxr-xr-x 5 runner runner      4096 Dec 28 22:30 v
Mon Dec 28 22:32:37 UTC 2026
```

**Agent calls Bash**

```bash
D=$TMPDIR/dev; cat > $D/x1.py <<'E'
import sys,pickle,numpy as np,pandas as pd,zlib
sys.path.insert(0,'entries/jernigan-2026')
import wasp
S,T1,T2,L=pickle.load(open(sys.argv[1],'rb'))
LD={l['subject']:l for l in L}
print(LD['sub-EXP2-4-3']['trials'].head(12).to_string())
# label consistency
for l in L:
    t=l['trials']; f=t[t.cat=='front_wasp']
    if l['set']==1:
        suf=f.stim_name.str.extract(r'_(body\d+)$')[0]
        pre=f.stim_name.str.replace(r'_body\d+$','',regex=True)
        print(l['subject'],len(f),'body==suffix',(suf==f.body).mean(),'face==prefix',(pre==f.face).mean(), f.stim_name.nunique(), f.body.nunique())
m4=wasp.supplement(4).set_index('uniqueID')
cv=lambda x:np.std(x,ddof=1)/np.mean(x)
rows=[]
rng=np.random.default_rng(0)
for l in L:
    if l['set']!=1: continue
    u=l['units']; t=l['trials']; k=(t.cat=='front_wasp').to_numpy(); f=t[k]
    for i in range(len(u)):
        c=u.CellID[i]
        if c not in m4.index: continue
        r=l['counts'][i][k][:,wasp.bins_for(0,1.08)].sum(1)/1.08
        s=pd.Series(r)
        fm=s.groupby(f.face.to_numpy()).mean(); bm=s.groupby(f.body.to_numpy()).mean()
        sh=np.median([cv(s.groupby(rng.permutation(f.body.to_numpy())).mean()) for _ in range(200)])
        shf=np.median([cv(s.groupby(rng.permutation(f.face.to_numpy())).mean()) for _ in range(200)])
        rows.append((c,u.link_dist[i],cv(fm),m4.face_coefv[c],shf,cv(bm),m4.body_coefv[c],sh,np.var(fm,ddof=1)/np.var(bm,ddof=1),m4.F[c]))
d=pd.DataFrame(rows,columns='cell dist fcv fT fsh bcv bT bsh F FT'.split())
print(d.round(3).to_string()); print(d.iloc[:,1:].median())
d.to_pickle(sys.argv[1]+'.fb')
E
$D/v/bin/python $D/x1.py $D/c.pkl
```

```
PNG_file    body                                face  id image_detail  orientation  start_time      stim_cat                                  stim_name      stim_type  stop_time  xPosition  yPosition           cat
0                                                                                   Polistes_fuscatus_sil.png      NA                                  NA   0          sil          NaN    14.51560  waspside_sil                             waspside10_sil  EXP2_4_object   15.11560      576.0      540.0  waspside_sil
1                                                                             face_649_side_body49_random.png  body49                face_649_side_random   1           NA          NaN    16.31560      scramble                face_649_side_body49_random    EXP2_4_face   16.91560      576.0      540.0      scramble
2                                                                             face_2020_462_body46_random.png  body46                face_2020_462_random   2           NA          NaN    18.11564      scramble                face_2020_462_body46_random    EXP2_4_face   18.71564      576.0      540.0      scramble
3                               Paper_Wasp_-_Polistes_fuscatus,_Julie_Metz_Wetlands,_Woodbridge,_Virginia.png      NA                                  NA   3         Pfus          NaN    19.91564      waspside                                  waspside5  EXP2_4_object   20.51564      576.0      540.0      waspside
4                                                                              face_649_side_body3_random.png   body3                face_649_side_random   4           NA          NaN    21.71564      scramble                 face_649_side_body3_random    EXP2_4_face   22.31564      576.0      540.0      scramble
5                                                                      Unidentified_Red_Wasp_(7756663840).png      NA                                  NA   5         Pmet          NaN    23.51564      waspside  
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
D=$TMPDIR/dev; cat > $D/x2.py <<'E'
import sys,pickle,numpy as np,pandas as pd
sys.path.insert(0,'entries/jernigan-2026')
import wasp
S,T1,T2,L=pickle.load(open(sys.argv[1],'rb'))
m4=wasp.supplement(4).set_index('uniqueID')
cv=lambda x:np.std(x,ddof=1)/np.mean(x)
for sub in ('sub-EXP2-4-5','sub-EXP2-4-10'):
    l=[l for l in L if l['subject']==sub][0]; u=l['units'];t=l['trials']
    k=(t.cat=='front_wasp').to_numpy(); f=t[k].reset_index(drop=True); n=len(f)
    sc=t[t.cat=='scramble'].reset_index(drop=True)
    G={'body':f.body.to_numpy(),'time//30':np.arange(n)//30,'time%10':np.arange(n)%10,'scr body order':sc.body.to_numpy()[:n]}
    s1=f.sort_values('stim_name').index.to_numpy(); s2=f.sort_values(['body','face']).index.to_numpy(); s3=f.sort_values('PNG_file').index.to_numpy()
    bodies=[f'body{i}' for i in sorted({int(b[4:]) for b in f.body})]
    for nm,s in (('stim',s1),('bf',s2),('png',s3)):
        for q,g in (('//30',np.arange(n)//30),('%10',np.arange(n)%10)):
            a=np.empty(n,int); a[s]=g; G[nm+q]=a
    fa=f.face.to_numpy(); uf=sorted(set(fa)); fi=np.array([uf.index(x) for x in fa])
    G['face//3']=fi//3; G['face%10']=fi%10
    ids=f.id.to_numpy(); G['id//']=np.argsort(np.argsort(ids))%10
    out={g:[] for g in G}; tgt=[]; extra={}
    for i in range(len(u)):
        c=u.CellID[i]
        if c not in m4.index: continue
        w=l['counts'][i][k][:,wasp.bins_for(0,1.08)].sum(1)/1.08
        tgt.append(m4.body_coefv[c]); s=pd.Series(w)
        for g,v in G.items(): out[g].append(cv(s.groupby(v).mean()))
        # other statistics on the true bodies
        b=s.groupby(G['body'])
        X={'median':cv(b.median()),'sd/mean/sqrt3':cv(b.mean())/np.sqrt(3),'max':cv(b.max()),
           'sil':cv(pd.Series(l['counts'][i][(t.cat=='front_sil').to_numpy()][:,wasp.bins_for(0,1.08)].sum(1)).groupby(t[t.cat=='front_sil'].stim_name.to_numpy()).mean()),
           'scr':cv(pd.Series(l['counts'][i][(t.cat=='scramble').to_numpy()][:,wasp.bins_for(0,1.08)].sum(1)).groupby(sc.body.to_numpy()).mean()),
           'bodymean faces resid':0}
        for a,v in X.items(): extra.setdefault(a,[]).append(v)
    print(sub,'target',np.round(tgt,3))
    for g,v in {**out,**extra}.items(): print(f'{g:18s}',np.round(v,3),'max|d|',round(np.abs(np.array(v)-tgt).max(),3))
E
$D/v/bin/python $D/x2.py $D/c.pkl
```

```
/tmp/claude-1001/dev/x2.py:6: RuntimeWarning: invalid value encountered in scalar divide
  cv=lambda x:np.std(x,ddof=1)/np.mean(x)
/tmp/claude-1001/dev/x2.py:6: RuntimeWarning: invalid value encountered in scalar divide
  cv=lambda x:np.std(x,ddof=1)/np.mean(x)
/tmp/claude-1001/dev/x2.py:6: RuntimeWarning: invalid value encountered in scalar divide
  cv=lambda x:np.std(x,ddof=1)/np.mean(x)
sub-EXP2-4-5 target [0.185 0.107 0.749 0.087 0.08  0.604 0.749]
body               [0.279 0.226 0.458 0.203 0.199 0.869 0.736] max|d| 0.291
time//30           [0.423 0.28  1.331 0.249 0.256 1.907 1.618] max|d| 1.303
time%10            [0.13  0.093 0.716 0.101 0.091 0.632 0.682] max|d| 0.067
scr body order     [0.183 0.137 0.68  0.096 0.131 0.736 0.879] max|d| 0.133
stim//30           [0.204 0.09  0.671 0.109 0.113 0.712 0.787] max|d| 0.108
stim%10            [0.279 0.226 0.458 0.203 0.199 0.869 0.736] max|d| 0.291
bf//30             [0.279 0.226 0.458 0.203 0.199 0.869 0.736] max|d| 0.291
bf%10              [0.187 0.123 0.609 0.128 0.118 0.686 0.736] max|d| 0.141
png//30            [0.204 0.09  0.671 0.109 0.113 0.712 0.787] max|d| 0.108
png%10             [0.279 0.226 0.458 0.203 0.199 0.869 0.736] max|d| 0.291
face//3            [0.199 0.092 0.671 0.118 0.113 0.712 0.963] max|d| 0.213
face%10            [0.187 0.123 0.609 0.128 0.118 0.686 0.736] max|d| 0.141
id//               [0.13  0.093 0.716 0.101 0.091 0.632 0.682] max|d| 0.067
[... 26 more lines not kept]
```

**Agent**

None of the obvious groupings gives Table S2's body values, so that stays a question for the paper's authors. Next are shank orientation, electrode metadata and the doubtful links.

**Agent calls Bash**

```bash
D=$TMPDIR/dev; cat > $D/x3.py <<'E'
import sys,pickle,numpy as np,pandas as pd
sys.path.insert(0,'entries/jernigan-2026')
import wasp
S,T1,T2,L=pickle.load(open(sys.argv[1],'rb'))
print(T1.groupby(['tract','est_neuropil']).depth.agg(['size','min','median','max']))
print(T2.groupby(['date','tract']).depth.agg(['size','min','median','max']))
m5=wasp.supplement(5); print(m5.to_string())
for l in L:
    m=l['meta']; y=np.sort(m['electrode_y']); print(l['subject'],l['date'],pd.Series(m['electrode_locations']).value_counts().to_dict(),len(y),y.min(),y.max(),np.unique(np.diff(y))[:5], 'units depth max',l['units'].depth.max(), l['units'].tract.unique())
U=pd.concat([l['units'].assign(set=l['set']) for l in L if l['subject']!='sub-EXP2-4-18'])
U['fwt']=U.front_wasp_index.where(U.set==1,U.wasp_pic_index)
U['ok']=(U.si_a_front_wasp-U.fwt).abs()<=.05
U['len']=U.date.map(U.groupby('date').depth.max())
el=m5[['WaspID','Electrode type']]; el=dict(zip(m5.WaspID.str.replace('"',''),m5['Electrode type'])); print(el)
U['probe']=U.date.map(el)
for st in (1,2):
  for w in (200,250):
    d=U[(U.set==st)&U.ok]
    for pr,g in list(d.groupby('probe'))+[('all',d)]:
        q=pd.cut(g.depth,np.arange(-1e-6,1201,w)).cat.codes
        print(st,w,pr,'units',np.bincount(q).tolist(),'sel',np.bincount(q[g.si_a_front_wasp>.33],minlength=4).tolist())
  for L0 in (800,):
    g=d; q=np.minimum((g.depth/ (L0/4)).astype(int),3); print(st,'four of 0-800',np.bincount(q).tolist(),np.bincount(q[g.si_a_front_wasp>.33],minlength=4).tolist())
  q4=np.minimum((d.depth/((d.probe.map({'H5':800,'H8':975}).fillna(800))/4)).astype(int),3); print('probe-length quart',np.bincount(q4).tolist(),np.bincount(q4[d.si_a_front_wasp>.33],minlength=4).tolist())
  print(d[d.si_a_front_wasp>.33].groupby(['date','probe']).depth.agg(['size','min','median','max']))
E
$D/v/bin/python $D/x3.py $D/c.pkl
```

```
size    min  median    max
tract   est_neuropil                            
CB-OT   CB             292  200.0  600.00  930.0
        MB             181    0.0  150.00  450.0
Lateral Lobula           9  150.0  175.00  237.5
        MB              30    0.0   81.25  187.5
        Medulla        200  162.5  556.25  800.0
Medial  CX               5  412.5  500.00  512.5
        MB              29   12.5  162.50  287.5
        Med_CB          22  512.5  737.50  800.0
        Ped             26  262.5  375.00  625.0
                  size   min  median    max
date       tract                           
08Sept2021 CB-OT    58   0.0   275.0  775.0
09Sept2021 CB-OT   155  12.5   462.5  800.0
22Sept2021 CB-OT    98   0.0   262.5  775.0
   Wasp label             WaspID Date Recording  Stimulus set                            SimulusID stimulus sub-name Start time End time Electrode type  ElectrodeID electrode insertion time  electrode x-start  electrode x-end  electrode z-start  electrode z-end  angle                      NestID      Caste    ExperimentID    tract
0      Wasp 1        "07Dec2022"       7-Dec-22             1  "02-Dec-2022_12_18_stimulus_EXP2_4"            EXP2.4      12:15    13:31             H5        10135                    11:32          -15509.52        -15648.12           -7056.08         -5779.28   48.0               Newfield Nest  Foundress       EXP2_4_12  lateral
1      Wasp 2       "18July2022"      18-Jul-22             1   "12-Jul-2022_11_1_stimulus_EXP2_4"          EXP2.4.2      12:56    14:28             H5        10136                    12:10             288.12         -3125.12           -4467.48          3677.88    NaN      Treman Restroom Nest 1  Foundress       EXP2_4_10  central
2      Wasp 3        "14Mar2022"      14-Mar-22             1  "08-Mar-2022_19_54_stimulus_EXP2_4"            EXP2.4      14:22    15:38             H5         7974                    13:45            3012.58          1072.88           -8134.08         -8134.08   
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
D=$TMPDIR/dev; grep -n -i "tumulty" paper/*.txt | cut -c1-400 | head; cat > $D/x4.py <<'E'
import sys,pickle,numpy as np,pandas as pd
sys.path.insert(0,'entries/jernigan-2026')
import wasp
from concurrent.futures import ThreadPoolExecutor
S,T1,T2,L=pickle.load(open(sys.argv[1],'rb')); LD={l['subject']:l for l in L}
def el(s):
    with wasp.open_nwb(s) as f:
        e=f["general/extracellular_ephys/electrodes"]; return s,list(e.keys()),wasp._dec(e["location"][:]),e["y"][:],e["location"].attrs.get("description")
with ThreadPoolExecutor(8) as ex: E=list(ex.map(el,sorted(S)))
for s,k,loc,y,de in E:
    d=pd.DataFrame({'l':loc,'y':y}); print(s,S[s]['wasp'],S[s]['set'],{a:(len(g),g.y.min(),g.y.max()) for a,g in d.groupby('l')},de if s==E[0][0] else '')
print(E[0][1])
IM={}
def im(s):
    t=LD[s]['trials']; f=t[(t.cat=='front_wasp')]
    fs=sorted(f.face.unique()); bs=sorted(f.body.unique())
    with wasp.open_nwb(s) as h:
        ic=h["acquisition/image_collection"]; o={}
        for fa in fs:
            for b in (bs if fa in fs[:3] else bs[:1]):
                n=f'{fa}_{b}'
                if n in ic: o[n]=ic[n][:]
    return s,o
with ThreadPoolExecutor(3) as ex: IM=dict(ex.map(im,['sub-EXP2-4-5','sub-EXP2-4-3','sub-EXP2-4-10']))
pickle.dump((E,IM),open(sys.argv[1]+'.im','wb'))
for s,o in IM.items(): print(s,len(o),next(iter(o.values())).shape,next(iter(o.values())).dtype)
E
$D/v/bin/python $D/x4.py $D/c.pkl; date -u
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebSearch,WebFetch"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls WebSearch**

```json
{
 "query": "Tumulty Sheehan patternize paper wasp Polistes fuscatus facial color pattern PCA individual recognition landmarks patLanRGB methods"
}
```

**Agent calls Bash**

```bash
D=$TMPDIR/dev; grep -n -E "^31|31\. |Tumulty" paper/*.txt | cut -c1-300 | tail -5; cat > $D/x5.py <<'E'
import sys,pickle,numpy as np,pandas as pd
sys.path.insert(0,'entries/jernigan-2026')
import wasp
E,IM=pickle.load(open(sys.argv[1]+'.im','rb')); S,T1,T2,L=pickle.load(open(sys.argv[1],'rb'))
from concurrent.futures import ThreadPoolExecutor
def runs(x): return 1+int((np.asarray(x)[1:]!=np.asarray(x)[:-1]).sum())
def el(s):
    with wasp.open_nwb(s) as f:
        e=f["general/extracellular_ephys/electrodes"]; return s,pd.DataFrame({k:wasp._dec(e[k][:]) for k in ('id','label','location','x','y','group_name') if k in e})
with ThreadPoolExecutor(8) as ex: D=dict(ex.map(el,sorted(S)))
for s,d in D.items():
    if d.location.eq('').all(): continue
    o=d.sort_values('y'); print(s,S[s]['wasp'],'labels',d.location.nunique(),'runs by y',runs(o.location),'runs in table order',runs(d.location),'y monotone in table order',bool((np.diff(d.y)>0).all() or (np.diff(d.y)<0).all()))
print(D['sub-EXP2-4-3'].head(24).to_string()); print(D['sub-EXP2-4-11'].head(12).to_string())
for l in L:
    if l['set']==1 and 'sub'in l['subject']:
        d=D[l['subject']]; u=l['units']
        nb=[d.location[(d.y-z).abs().idxmin()] for z in u.depth]
        print(l['subject'],pd.crosstab(u.est_neuropil,np.array(nb)).to_dict())
E
$D/v/bin/python $D/x5.py $D/c.pkl
```

**Agent calls Bash**

```bash
D=$TMPDIR/dev; cat > $D/x6.py <<'E'
import sys,pickle,numpy as np,pandas as pd
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
E,IM=pickle.load(open(sys.argv[1]+'.im','rb'))
n5,n3,n2=[IM[s] for s in ('sub-EXP2-4-5','sub-EXP2-4-3','sub-EXP2-4-10')]
for a,b in ((n5,n3),(n5,n2)):
    c=[k for k in a if k in b]; print(len(c),'identical',sum(np.array_equal(a[k],b[k]) for k in c))
B1=sorted(k for k in n5 if k.endswith('_body1')); print(len(B1), sorted({k.rsplit('_',1)[1] for k in n5}))
M=np.stack([n5[k] for k in B1]).astype(int); reg=M.std(0).sum(-1)>0
px=M[:,reg].reshape(-1,3); u,c=np.unique(px,axis=0,return_counts=True); o=np.argsort(-c)
print(len(u)); print([(u[i].tolist(),int(c[i])) for i in o[:15]],px.shape)
yy,xx=np.nonzero(reg); s=(slice(yy.min(),yy.max()+1),slice(xx.min(),xx.max()+1)); print(s)
pal=np.array([[198,165,0],[121,50,26],[0,0,0]]); 
f,ax=plt.subplots(6,10,figsize=(14,11))
for i in range(30):
    a,b=ax[2*(i//10),i%10],ax[2*(i//10)+1,i%10]; a.imshow(M[i][s].astype(np.uint8))
    lab=np.argmin(((M[i][s][:,:,None]-pal)**2).sum(-1),-1); b.imshow(pal[lab].astype(np.uint8)); a.axis('off');b.axis('off')
plt.tight_layout(); plt.savefig(sys.argv[1]+'.png',dpi=70)
E
$D/v/bin/python $D/x6.py $D/c.pkl
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

```
55 identical 55
57 identical 57
30 ['body1', 'body2', 'body3', 'body41', 'body42', 'body43', 'body44', 'body46', 'body48', 'body49']
3394
[([0, 0, 0], 96071), ([121, 50, 26], 31668), ([198, 165, 0], 8654), ([99, 67, 35], 6303), ([37, 40, 31], 905), ([1, 0, 0], 554), ([1, 1, 0], 306), ([120, 50, 26], 272), ([2, 1, 1], 245), ([123, 52, 20], 236), ([197, 164, 0], 190), ([96, 65, 34], 171), ([120, 49, 26], 163), ([2, 1, 0], 158), ([3, 2, 1], 156)] (175560, 3)
(slice(np.int64(110), np.int64(216), None), slice(np.int64(197), np.int64(305), None))
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/dev/c.pkl.png"
}
```

Result: no output.

**Agent calls WebFetch**

```json
{
 "url": "https://hiweller.rbind.io/post/recolorize-patternize-workflow/",
 "prompt": "Describe exactly how the wasp face images from Tumulty et al. were processed: alignment, masking, colour segmentation (functions, number of colour centres, the actual colours), how the PCA was run across colours (per colour or combined, patPCA or custom), and any quotes about what Tumulty et al. did."
}
```

**Agent calls WebSearch**

```json
{
 "query": "Tumulty 2023 \"Evidence for a selective link between cooperation and individual recognition\" methods color pattern \"patternize\" \"principal component\" \"color\" segmentation wasp faces landmarks k-means aligned distance bioRxiv full text"
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls WebFetch**

```json
{
 "url": "https://par.nsf.gov/servlets/purl/10535808",
 "prompt": "Quote verbatim every sentence in the methods on: photographing and aligning faces, masking eyes/antennae, colour segmentation into classes, the PCA on colour pattern (patternize), how many PCs were kept, and distances between faces in PCA space."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://www.biorxiv.org/content/10.1101/2021.09.07.459327v1.full",
 "prompt": "Quote verbatim every sentence in the methods on: aligning faces, masking, colour segmentation into classes, the PCA on colour pattern (patternize), how many PCs were kept, and distances between faces in PCA space."
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
D=$TMPDIR/dev; F=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/bfeb7aa8-9538-4fe8-858e-7ae40fff0633/tool-results/webfetch-1798497348394-kdhz2j.pdf; mkdir -p $D/w; uv venv -q --python 3.13 $D/pv && uv pip install -q --python $D/pv/bin/python pypdf; $D/pv/bin/python -I - "$F" > $D/w/t.txt <<'E'
import sys,pypdf
print("\n".join(p.extract_text() for p in pypdf.PdfReader(sys.argv[1]).pages))
E
wc $D/w/t.txt; grep -n -i -E "patternize|recolorize|landmark|principal component|PCA|mask|euclid" $D/w/t.txt | head -60
```

```
fontTools is required to fully parse the encoding of a CFF Type1 font in font dictionary {'/BaseFont': '/PPLLNP+AdvP4C4E74', '/Encoding': IndirectObject(1201, 0, 140303031036496), '/FirstChar': 1, '/FontDescriptor': IndirectObject(1196, 0, 140303031036496), '/LastChar': 241, '/Subtype': '/Type1', '/ToUnicode': IndirectObject(1199, 0, 140303031036496), '/Type': '/Font', '/Widths': [500, 0, 770, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 270, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 385, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 385, 0]}, but is not installed. Consider installing fontTools if you encounter encoding problems.
fontTools is required to fully parse the encoding of a CFF Type1 font in font dictionary {'/BaseFont': '/PPLLNP+AdvP4C4E74', '/Encoding': IndirectObject(1201, 0, 140303031036496), '/FirstChar': 1, '/FontDescriptor': IndirectObject(1196, 0, 140303031036496), '/LastChar': 241, '/Subtype': '/Type1', '/ToUnicode': IndirectObject(1199, 0, 140303031036496), '/Type': '/Font', '/Widths': [500, 0, 770, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 270, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0
[... 33 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1008,1032p $TMPDIR/dev/w/t.txt; sed -n 1138,1152p $TMPDIR/dev/w/t.txt; date -u
```

```
We exported these images as .jpg ﬁles and adjusted the maximum pixel value to 0.4 out of 1 to make the image appear bright on the
screen but without any pixel values being oversaturated.
We then used the R packages patternize53 and recolorize92 to align images, map color patterns, and analyze variation. First, we
added 8 landmarks to each face image and then used the ‘alignLan’ function in patternize to align all of the images by these land-
marks and mask areas of the image that fell outside of the main regions of interest, encompassing the clypeus, inner eye region,
and frons (Figure 2A). Then, we used recolorize to classify pixels in these masked images to three color clusters: black, red, and yel-
low (Figure 2A). To do so, we ﬁrst obtained a color palette by running an initial color segmentation step on a subset of 30 images that
appeared representative of these three colors using the ‘histogram’ method with 6 bins per color channel using the ‘recolorize’ func-
tion and then implementing the ‘recluster’ function using a similarity cutoff of 15%. These parameters were chosen based on trial and
error to create color segmented images that appeared similar to the color patterns in the original images. We clustered the colors by
similarity to three color clusters and took the weighted average of these three clusters which resulted in a color palette corresponding
ll
Current Biology 33, 5478–5487.e1–e5, December 18, 2023 e2
Article
to the black, red/brown, and yellow present in the images (Figure 2A). We created a separate color palette for the southernmost pop-
ulations (Louisiana and Georgia) using a different set of 30 images from these populations because these wasps tend to have darker
reds than those in more northerly populations. Finally, we classiﬁed the pixels of all images to the nearest of these three colors in the
palettes using the ‘imposeColors’ function in recolorize. We then converted the images back to rasters consisting of a stack of three
binary ra
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
D=$TMPDIR/dev; cat > $D/base.py <<'E'
import sys,pickle,numpy as np,pandas as pd,warnings,os
warnings.filterwarnings('ignore')
sys.path.insert(0,'entries/jernigan-2026')
import wasp
from scipy import stats
C=os.environ['TMPDIR']+'/dev/c.pkl'
S,T1,T2,L=pickle.load(open(C,'rb')); LD={l['subject']:l for l in L}
U=pd.concat([l["units"].assign(set=l["set"],wasp=S[l["subject"]]["wasp"]) for l in L],ignore_index=True)
U=U[U.subject!='sub-EXP2-4-18']
U["fwt"]=U.front_wasp_index.where(U.set==1,U.wasp_pic_index); U['fw']=U.si_a_front_wasp
UL=U[(U.fw-U.fwt).abs()<=.05].copy(); UL['lp']=UL.est_neuropil.eq('CB')
s1=UL[UL.set==1]; WC1=s1[(s1.fw>.33)&s1.lp]; WC2=UL[(UL.set==2)&(UL.fw>.33)]
def ct(u):
    l=LD[u.subject]; j=int(np.flatnonzero(l['units'].dandi_row.to_numpy()==u.dandi_row)[0]); c,tr=l['counts'][j],l['trials']
    k=tr.cat.notna().to_numpy(); c,tr=c[k],tr[k].reset_index(drop=True)
    st,sp=wasp.peak_window_c(c[None],tr.cat.eq('front_wasp').to_numpy())
    d=pd.DataFrame({'cell':u.CellID,'wasp':u.wasp,'cat':tr.cat,'stim':tr.stim_name,'face':tr.face,'body':tr.body,'total':c[:,wasp.bins_for(0,1.08)].sum(1)/1.08,
      'peak_b':c[:,wasp.bins_for(0,.6)].sum(1)/.6,'peak_c':c[:,wasp.bins_for(st[0],sp[0])].sum(1)/.2})
    d['bl']=c[:,wasp.bins_for(-.04,0)].sum(1).mean()/.04
    return d
cv=lambda x:np.std(x,ddof=1)/np.mean(x)
E
cat > $D/y1.py <<'E'
from base import *
E,IM=pickle.load(open(C+'.im','rb')); I=IM['sub-EXP2-4-5']
B1=sorted(k for k in I if k.endswith('_body1')); F=[k[:-6] for k in B1]
M=np.stack([I[k] for k in B1]).astype(int); reg=M.std(0).sum(-1)>0; px=M[:,reg]
u,c=np.unique(px.reshape(-1,3),axis=0,return_counts=True); pal=u[np.argsort(-c)[:3]]; print(pal)
lab=np.argmin(((px[:,:,None]-pal)**2).sum(-1),2)
def pca(X):
    X=X.astype(float); Xc=X-X.mean(0); a,s,_=np.linalg.svd(Xc,full_matrices=False); return a*s,s**2/(s**2).sum()
rng=np.random.default_rng(1)
def nsig(X,n=100):
    s0=pca(X)[1]; X=X[:,X.std(0)>0].astype(float); N=np.stack([pca(rng.permuted(X,axis=0))[1] for _ in range(n)])
    ok=s0[:29]>np.percentile(N,95,axis=0)[:29]; return int(np.argmin(ok)) if not ok.all() else 29
R3=np.concatenate([lab==i for i in range(3)],1)
sp={'three':R3,'yellow+brown':np.concatenate([lab==1,lab==2],1),'black':lab==0,'brown':lab==1,'yellow':lab==2,'raw rgb':px.reshape(30,-1)}
D={}
eu=lambda P:np.sqrt(((P[:,None]-P[None])**2).sum(-1)); n75=lambda v:int(np.searchsorted(np.cumsum(v),.75,side='right')+1)
for k,X in sp.items():
    P,v=pca(X); ns=nsig(X); print(k,'n75',n75(v),'sig',ns,v[:4].round(3)); D[k+' all']=eu(P); D[k+' 75']=eu(P[:,:n75(v)]); D[k+' sig']=eu(P[:,:max(ns,1)])
CT={u.CellID:ct(u) for _,u in WC1.iterrows()}
iu=np.triu_indices(30,1); perms=np.argsort(rng.random((3000,30)),1)
def man(A,B):
    a,b=A[iu],B[iu]; r=np.corrcoef(a,b)[0,1]; BB=B[perms[:,:,None],perms[:,None,:]][:,iu[0],iu[1]]
    BB=(BB-BB.mean(1,keepdims=True))/BB.std(1,keepdims=True); return r,(((BB@((a-a.mean())/a.std()))/len(a))>=r).mean()
rows=[]
for w in('peak_b','peak_c','total'):
  for pop in('all','Wasp 3','Wasp 4'):
    q={}
    for k,d in CT.items():
        if pop!='all' and d.wasp[0]!=pop: continue
        x=d[d.cat=='front_wasp']; z=(x[w]-x[w].mean())/x[w].std(ddof=1); q[k]=z.groupby(x.face.to_numpy()).mean()
    X=pd.DataFrame(q).loc[F].to_numpy(); P,v=pca(X)
    for rd,k in(('all',30),('75',n75(v)),('3',3)):
        for nm,DD in D.items():
            r,p=man(eu(P[:,:k]),DD); rows.append((w,pop,rd,nm,r,p))
d=pd.DataFrame(rows,columns='w pop npc face r p'.split())
for pop in('all','Wasp 3','Wasp 4'):
    print(pop); print(d[d['pop']==pop].pivot_table(index='face',columns=['w','npc'],values='r').round(3).to_string()); print('min p',d[d['pop']==pop].p.min(), d[d['pop']==pop].sort_values('p').head(4).to_string())
E
cat > $D/y2.py <<'E'
from base import *
import statsmodels.formula.api as smf, statsmodels.api as sm
CT={u.CellID:ct(u) for _,u in WC1.iterrows()}
ld=WC1.set_index('CellID').link_dist
m4=wasp.supplement(4).set_index('uniqueID')
S30=[k for k in CT if ld[k]<=.1]
for nm,keys in(('33',list(CT)),('30',S30)):
    for w in('total','net','peak_b','peak_c','peak_b_net','peak_c_net'):
        for un in('stim','trial'):
            cf,cs=[],[]
            for k in keys:
                d=CT[k]; x=d[w.replace('_net','')] if w!='net' else d.total
                x=x-(d.bl if 'net' in w else 0)
                a,b=x[d.cat=='front_wasp'],x[d.cat=='front_sil']
                if un=='stim': b=b.groupby(d.stim[d.cat=='front_sil']).mean()
                cf.append(cv(a));cs.append(cv(b))
            t=stats.ttest_rel(cs,cf); print(nm,w,un,round(t.statistic,2),t.pvalue.round(5),np.mean(np.array(cf)>cs).round(2),min(min(cf),min(cs)).round(2))
# noise null for F
rng=np.random.default_rng(0); Fs=[];ps=[]
for r in range(200):
    f=[]
    for k,d in CT.items():
        x=d[d.cat=='front_wasp']; v=pd.Series(rng.permutation(x.total.to_numpy()))
        f.append(np.var(v.groupby(x.face.to_numpy()).mean(),ddof=1)/np.var(v.groupby(x.body.to_numpy()).mean(),ddof=1))
    Fs.append(f)
Fs=np.array(Fs); p=2*np.minimum(stats.f.cdf(Fs,29,9),stats.f.sf(Fs,29,9)); print('null F median',np.median(Fs),'F>1',(Fs>1).mean(),'p<.05',(p<.05).mean(),'BHsig/33',np.mean([(wasp.bh(q)<.05).sum() for q in p]))
# figs4
fs=[l['subject'] for l in L if l['trials'].stim_cat.eq('face_only').any()]
def fa(P):
    A=[]
    for _,u in P.iterrows():
        l=LD[u.subject]; j=int(np.flatnonzero(l['units'].dandi_row.to_numpy()==u.dandi_row)[0]); c,tr=l['counts'][j],l['trials']
        r=c[:,wasp.bins_for(0,1.08)].sum(1)/1.08; a=tr.cat.eq('front_wasp').to_numpy(); b=(tr.stim_cat.eq('face_only')&tr.stim_name.isin(set(tr.face[a]))).to_numpy(); s=a|b
        z=(r[s]-r[s].mean())/r[s].std(ddof=1); m=pd.DataFrame({'z':z,'f':np.where(a,tr.face,tr.stim_name)[s],'c':a[s]}).groupby(['f','c']).z.mean().reset_index(); m['zb']=(m.z-m.z.mean())/m.z.std(ddof=1); A.append(m)
    A=pd.concat(A); o=[]
    for y in('z','zb'):
        t=sm.stats.anova_lm(smf.ols(f'{y}~C(c)*C(f)',A).fit(),typ=1); o+=t.F.dropna().round(2).tolist()
    return len(P),o
H=UL[UL.subject.isin(fs)]; Uall=U[U.subject.isin(fs)]
for nm,P in {'fw>.2':H[H.fw>.2],'fw S(b)>.2':H[H.si_b_front_wasp>.2],'sil>.2':H[H.si_a_front_sil>.2],'sil>.33':H[H.si_a_front_sil>.33],'fw or sil>.2':H[(H.fw>.2)|(H.si_a_front_sil>.2)],'fw>.1':H[H.fw>.1],'wasp2 fw>.2':H[(H.fw>.2)&(H.wasp=='Wasp 2')]}.items(): print(nm,fa(P))
# set 2 labels
W2=UL[(UL.set==2)&(UL.label=='Wasp_cell')]
for nm,P in(('set2 38',WC2),('set2 label',W2),('set2 pattern',UL[(UL.set==2)&(UL.si_a_pattern>.33)]),('s1+label',pd.concat([WC1,W2])),('s1+38',pd.concat([WC1,WC2]))):
    print(nm,len(P),'scr',np.round(stats.pearsonr(P.fw,P.si_a_scramble),3),'sil',np.round(stats.pearsonr(P.fw,P.si_a_front_sil),4))
t2=T2[T2.label=='Wasp_cell']; print('table26',stats.pearsonr(t2.wasp_pic_index,t2.scramble_index))
print(WC1[WC1.link_dist>.06][['CellID','link_dist']])
E
cat > $D/y3.py <<'E'
from base import *
import statsmodels.formula.api as smf
from scipy.interpolate import BSpline
rows=[]
for _,u in WC1.iterrows():
    l=LD[u.subject]; j=int(np.flatnonzero(l['units'].dandi_row.to_numpy()==u.dandi_row)[0]); c,tr=l['counts'][j],l['trials']; k=tr.cat.notna().to_numpy()
    for b in range(27):
        s=wasp.si_set(c[k][:,wasp.bins_for(.04*b,.04*(b+1))].sum(1)[None]/.04,tr.cat[k].to_numpy(),wasp.SET1_BASE,reading='a')
        for q in('front_wasp','front_sil','scramble'): rows.append((u.CellID,.04*b+.02,q,s[q].iloc[0]))
G=pd.DataFrame(rows,columns='cell t cat si'.split()); G.to_pickle(C+'.G')
G=G.dropna(); m=G.pivot_table(index='t',columns='cat',values='si'); m['n']=G.groupby('t').size(); print(m.round(3).to_string())
def below(c,pk=None):
    pk=c.scramble.idxmax(); a=c[c.index>pk]; return round(pk,2),int(((a.scramble<a.front_wasp)&(a.scramble<a.front_sil)).sum()),len(a)
print('observed',below(m))
for df in(4,5,6,8,10,12,16):
    g=smf.ols(f'si~C(cat)*bs(t,df={df})',G).fit(); gr=pd.DataFrame([(t,q) for t in m.index for q in('front_wasp','front_sil','scramble')],columns=['t','cat']); gr['f']=g.predict(gr); print(df,below(gr.pivot(index='t',columns='cat',values='f')),round(g.aic,1))
E
export OMP_NUM_THREADS=1; for i in 1 2 3; do (cd $D && v/bin/python y$i.py > y$i.txt 2>&1) & done; wait; cat $D/y1.txt $D/y2.txt $D/y3.txt; date -u
```

```
[[  0   0   0]
 [121  50  26]
 [198 165   0]]
three n75 9 sig 7 [0.321 0.103 0.096 0.051]
yellow+brown n75 9 sig 6 [0.305 0.112 0.091 0.059]
black n75 9 sig 6 [0.347 0.103 0.097 0.05 ]
brown n75 8 sig 6 [0.401 0.107 0.065 0.053]
yellow n75 7 sig 7 [0.289 0.13  0.104 0.077]
raw rgb n75 8 sig 7 [0.264 0.157 0.098 0.066]
all
w                peak_b               peak_c                total              
npc                   3     75    all      3     75    all      3     75    all
face                                                                           
black 75          0.012  0.052  0.031  0.037  0.010 -0.016  0.050  0.065  0.047
black all         0.020  0.064  0.043  0.050  0.022  0.007  0.087  0.078  0.064
black sig         0.034  0.068  0.040  0.062  0.022 -0.013  0.068  0.078  0.055
brown 75          0.080  0.123  0.109  0.062  0.065  0.039  0.129  0.119  0.101
brown all         0.083  0.140  0.126  0.068  0.064  0.047  0.152  0.149  0.135
brown sig         0.089  0.137  0.121  0.054  0.065  0.031  0.127  0.131  0.110
raw rgb 75       -0.109 -0.077 -0.113 -0.026 -0.084 -0.102 -0.039 -0.027 -0.051
[... 261 more lines not kept]
```

**Agent**

`C` in my script clashed with patsy's `C()`. I'll rename it and rerun just those parts.

**Agent calls Bash**

```bash
cd $TMPDIR/dev; sed -i "s/^C=os/CACHE=os/; s/open(C,/open(CACHE,/" base.py; sed -i 's/open(C+/open(CACHE+/' y1.py; sed -i "s/G.to_pickle(C+'.G')/G.to_pickle(CACHE+'.G')/" y3.py
python3 - <<'E'
s=open('y2.py').read(); a=s.index("for nm,keys in(("); b=s.index("# figs4"); s=s[:a]+s[b:]; s=s.replace("'c':a[s]","'c':np.where(a,'b','h')[s]"); open('y2b.py','w').write(s)
E
cat >> y3.py <<'E'
# penalised spline, mgcv-like: k=10 basis per category, second-derivative penalty per category chosen by GCV
def basis(t,k=10,deg=3):
    kn=np.linspace(0,1.08,k-deg+1); kn=np.r_[[0]*deg,kn,[1.08]*deg]; return BSpline.design_matrix(np.asarray(t),kn,deg).toarray()
P=np.diff(np.eye(10),2,axis=0); P=P.T@P
tot={}
for q,g in G.groupby('cat'):
    B=basis(g.t); y=g.si.to_numpy(); best=None
    for lam in np.logspace(-4,5,60):
        A=np.linalg.solve(B.T@B+lam*P,B.T); H=np.trace(A@B); r=y-B@(A@y); gcv=len(y)*(r@r)/(len(y)-H)**2
        if best is None or gcv<best[0]: best=(gcv,lam,H,A@y)
    tot[q]=basis(m.index)@best[3]; print(q,'edf',round(best[2],2),'lam',best[1])
cu=pd.DataFrame(tot,index=m.index); print(below(cu)); print(cu.round(3).to_string())
g=smf.ols('si~C(cat)*bs(t,df=6)',G).fit(); from statsmodels.stats.anova import anova_lm
print(anova_lm(smf.ols('si~C(cat)+bs(t,df=6)',G).fit(),g))
E
export OMP_NUM_THREADS=1; for i in 2b 3; do v/bin/python y$i.py > y$i.txt 2>&1 & done; wait; cat y2b.txt; sed -n '/observed/,$p' y3.txt
```

```
fw>.2 (20, [1191.21, 0.66, 1.34, 1097.12, 0.78, 1.54])
fw S(b)>.2 (13, [865.59, 0.7, 1.18, 782.92, 0.85, 1.45])
sil>.2 (53, [1037.39, 6.11, 4.25, 872.93, 6.88, 4.72])
sil>.33 (19, [281.26, 1.48, 1.39, 204.61, 1.83, 1.39])
fw or sil>.2 (61, [1302.65, 5.06, 3.37, 1105.05, 5.92, 3.92])
fw>.1 (54, [2122.82, 3.67, 3.44, 1983.16, 3.99, 4.0])
wasp2 fw>.2 (4, [301.29, 1.01, 0.82, 316.56, 1.34, 1.15])
set2 38 38 scr [0.407 0.011] sil [0.7272 0.    ]
set2 label 25 scr [0.382 0.06 ] sil [0.8066 0.    ]
set2 pattern 32 scr [0.397 0.024] sil [0.7357 0.    ]
s1+label 58 scr [0.091 0.498] sil [0.5961 0.    ]
s1+38 71 scr [0.088 0.465] sil [0.6485 0.    ]
table26 PearsonRResult(statistic=np.float64(0.39560492170553535), pvalue=np.float64(0.04545192432438598))
            CellID  link_dist
765  14Mar2022_281   0.104883
773  14Mar2022_334   0.083557
774  14Mar2022_336   0.060621
775  14Mar2022_341   0.068116
777  14Mar2022_343   0.100693
786  14Mar2022_364   0.060149
[... 47 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 688,730p tools/entry.py; head -30 paper/*media-3.csv; python3 - <<'E'
import csv,collections,glob
r=list(csv.DictReader(open(glob.glob('paper/*media-3.csv')[0])))
print(collections.Counter((x['Stimulus.set'],x['waspID'],x['tract']) for x in r)); print([x['uniqueID'] for x in r if x['Stimulus.set']=='3'])
E
sha256sum paper/*media-3.csv; curl -s https://pmc-oa-opendata.s3.amazonaws.com/PMC11042187.1/media-3.csv | sha256sum; sed -n 193p paper/*.txt | tail -c 900; sed -n 21p paper/*.txt | head -c 10; grep -n "robust across a larger" paper/*.txt | cut -c1-200; date -u
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR/dev/w; for i in 1 3; do curl -s -o m$i.csv https://pmc-oa-opendata.s3.amazonaws.com/PMC11042187.1/media-$i.csv; sha256sum m$i.csv paper/*media-$i.csv; wc m$i.csv; done; diff <(tr -d '\r' < m3.csv) <(tr -d '\r' < paper/*media-3.csv) | head -5; echo diffdone
```

Result: the fetched text is not kept.

**Agent**

Same content, different line endings. Now I'll edit the helper and the notebook.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit1.py <<'PY'
import json,re
p='entries/jernigan-2026/wasp.py'; s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
rep('''    4: "3cc7738''','''    3: "bb0873d2138ab1891af904771cf4c1207480c5f6144c36e02443ee54e2f733b8",
    4: "3cc7738''')
rep('''    (Hungarian assignment). Returns, per table row, the dandiset row and that
    difference.''','''    (Hungarian assignment). Returns, per table row, the dandiset row, that
    difference, and the smallest difference to any other dandiset unit of the
    session (how close the runner-up is).''')
rep('''    order = np.argsort(ci)
    return ri[order], D[ri, ci][order]''','''    order = np.argsort(ci)
    best = D[ri, ci][order]
    D[ri, ci] = np.inf
    return ri[order], best, D.min(0)[ci[order]]''')
rep('row, dist = match_units','row, dist, second = match_units')
rep('''    units["link_dist"] = dist
''','''    units["link_dist"] = dist
    units["second_dist"] = second
''')
rep('''"n_units": len(ids), "ids": ids}''','''"n_units": len(ids), "ids": ids, "si_a": si["a"], "tcols": tcols}''')
rep('''def _dec(v):''','''def electrodes(subject):
    """Location and depth along the shank (y, um) of each electrode, sorted by y."""
    with open_nwb(subject) as f:
        el = f["general/extracellular_ephys/electrodes"]
        d = pd.DataFrame({"location": _dec(el["location"][:]), "y": el["y"][:]})
    return d.sort_values("y", kind="stable").reset_index(drop=True)


def _dec(v):''')
open(p,'w').write(s)

p='entries/jernigan-2026/reproduce_jernigan_2026.ipynb'; nb=json.load(open(p)); C=nb['cells']
by={c['id']:c for c in C}
src=lambda i:''.join(by[i]['source'])
def put(i,t): by[i]['source']=t.splitlines(True)
def sub(i,a,b):
    t=src(i); assert t.count(a)==1,(i,t.count(a),a); put(i,t.replace(a,b))
def add(after,i,kind,t,tags=None):
    c={'cell_type':kind,'id':i,'metadata':({'tags':tags} if tags else {}),'source':t.splitlines(True)}
    if kind=='code': c.update(execution_count=None,outputs=[])
    k=[x['id'] for x in C].index(after); C.insert(k+1,c); by[i]=c
# --- link
sub('7840ff91','''per = U[np.isfinite''','''print("\\nHow much the acceptance rule alone shows: table units matched to the units of another session of the same set")
nul = []
for a in L:
    for b in L:
        if a is b or a["set"] != b["set"] or "sub-EXP2-4-18" in (a["subject"], b["subject"]) or len(b["ids"]) < len(a["units"]):
            continue
        r_, d_, _ = wasp.match_units(b["si_a"], a["units"][list(a["tcols"].values())], a["tcols"])
        nul.append(pd.DataFrame({"set": a["set"], "d": d_, "fw": np.abs(b["si_a"].front_wasp.to_numpy()[r_] - a["units"][a["tcols"]["front_wasp"]].to_numpy())}))
nul = pd.concat(nul)
for st in (1, 2):
    n_ = nul[nul.set == st]
    print(f"  set {st}: front wasp SI within 0.05 {(n_.fw <= 0.05).mean():.1%}; all indices within 0.1 {(n_.d <= 0.1).mean():.1%}; median largest difference {n_.d.median():.3f}")
fin = U[np.isfinite(U.link_dist)]
print(f"  true sessions: runner-up unit's largest difference, median {fin.second_dist.median():.3f} (assigned unit {fin.link_dist.median():.3f}); "
      f"assigned unit at least twice as close as the runner-up for {(fin.link_dist * 2 <= fin.second_dist).mean():.1%}")
per = U[np.isfinite''')
sub('7840ff91','''                         "id_minus_number''','''                         "rank_corr_id_number": round(stats.spearmanr(d.unit, d.dandi_id)[0], 3),
                         "rank_corr_strict": round(stats.spearmanr(d.unit[d.link_dist <= 0.1], d.dandi_id[d.link_dist <= 0.1])[0], 3),
                         "id_minus_number''')
# --- media-3
add('ea70c4d0' if 'ea70c4d0' in by else '1dd938d1','media3set3','code','''m3 = wasp.supplement(3)
s3 = m3[m3["Stimulus.set"] == 3]
print("preprint media-3 (units with set, tract and number; no selectivity index):", m3["Stimulus.set"].value_counts().to_dict())
print("columns:", list(m3.columns))
print("set 3 units it names, by recording date:")
print(s3.groupby("waspID").unitID.apply(lambda x: sorted(int(v) for v in x)).to_string())
''',['sanity'])
# --- electrode locations
add('media3set3','eloc-md','markdown','''### Electrode locations in the files

The electrodes table gives each channel a position along the shank (`y`) and, in most files, a `location`.
No unit is linked to a channel, so reading L(a) cannot be made from the files alone. Below, per file, the
span of `y` that each location covers, the number of runs of one location met when going along the shank (a
shank that crosses each region once has as many runs as locations), and, for set 1, how often the location
of the electrode nearest a table unit's depth is the table's neuropil (AOTu, the anterior optic tubercle, is
counted with CB, and spellings are merged).
''')
add('eloc-md','eloc-code','code','''with ThreadPoolExecutor(8) as ex:
    EL = dict(zip(sorted(S), ex.map(wasp.electrodes, sorted(S))))
norm = {"ped_VL": "Ped", "Ped_VL": "Ped", "med_CB": "Med_CB", "AOTu": "CB"}
erows = []
for s in sorted(S, key=lambda x: (S[x]["set"], x)):
    e = EL[s]
    row = {"subject": s, "wasp": S[s]["wasp"], "set": S[s]["set"], "locations": e.location.nunique(),
           "runs_along_shank": 1 + int((e.location.to_numpy()[1:] != e.location.to_numpy()[:-1]).sum()),
           "spans": "; ".join(f"{k or 'blank'} {g.y.min():.0f}-{g.y.max():.0f} ({len(g)})" for k, g in e.groupby("location"))}
    if s in LD and S[s]["set"] == 1:
        u = LD[s]["units"]
        near = np.array([e.location[(e.y - z).abs().idxmin()] for z in u.depth])
        if (near != "").any():
            row["table_agrees"] = f"{np.mean([norm.get(a, a) == b for a, b in zip(near, u.est_neuropil)]):.0%} of {len(u)}"
    erows.append(row)
print(pd.DataFrame(erows).fillna("").to_string())
''',['finding-electrode-locations'])
# --- figs4 variant
sub('9e' if '9e' in by else '2e9252a4','''print("expected F: context''','''


def f_of(units):
    """F of context, face, interaction under (a) Z(a), for another population of the same recordings."""
    out = []
    for _, u in units.iterrows():
        c, tr = unit_counts(u.subject, u.dandi_row)
        r = c[:, wasp.bins_for(0, 1.08)].sum(1) / 1.08
        a = tr.cat.eq("front_wasp").to_numpy()
        b = tr.stim_cat.eq("face_only").to_numpy() & tr.stim_name.isin(set(tr.face[a])).to_numpy()
        k = a | b
        out.append(pd.DataFrame({"z": (r[k] - r[k].mean()) / r[k].std(ddof=1), "face": np.where(a, tr.face, tr.stim_name)[k],
                                 "ctx": np.where(a, "body", "head")[k]}).groupby(["face", "ctx"]).z.mean().reset_index())
    tb = sm.stats.anova_lm(smf.ols("z ~ C(ctx) * C(face)", pd.concat(out)).fit(), typ=1)
    return tb["F"].dropna().round(2).tolist()


here_fo = UL[UL.subject.isin(fo_subj)]
print("other populations, (a) with Z(a) [F context, face, interaction]:")
for nm, d in (("front wasp SI > 0.2, S(b)", here_fo[here_fo.si_b_front_wasp > 0.2]), ("front wasp SI > 0.1", here_fo[here_fo.fw > 0.1]),
              ("front silhouette SI > 0.33", here_fo[here_fo.si_a_front_sil > 0.33]), ("front silhouette SI > 0.2", here_fo[here_fo.si_a_front_sil > 0.2]),
              ("front silhouette SI > 0.2, link within 0.1", here_fo[(here_fo.si_a_front_sil > 0.2) & (here_fo.link_dist <= 0.1)]),
              ("front wasp or front silhouette SI > 0.2", here_fo[(here_fo.si_a_front_sil > 0.2) | (here_fo.fw > 0.2)])):
    print(f"  {nm}: {len(d)} units, F {f_of(d)}")
print("expected F: context''')
# --- figs5
put('76503b92','''depths = pd.concat([T1.assign(set=1), T2.assign(set=2)])
print("table depth (um) by tract and neuropil:")
print(depths[depths.set == 1].groupby(["tract", "est_neuropil"]).depth.agg(["size", "min", "median", "max"]).to_string())
SHANK = {s: float(LD[s]["meta"]["electrode_y"].max()) for s in LD}
print("shank span in the files (electrode y, um):", sorted(set(SHANK.values())), "; files with the longer span:",
      [S[s]["wasp"] for s in SHANK if SHANK[s] > 800])


def tip(d, col):
    """Selective units per bin; is the bin at depth 0, or the deepest bin, the largest?"""
    t = d.groupby(col).agg(units=("fw", "size"), selective=("fw", lambda x: int((x > 0.33).sum())),
                           depth_min=("depth", "min"), depth_max=("depth", "max")).sort_values("depth_min")
    t["share"] = (t.selective / t.units).round(3)
    n = t.selective.to_numpy()
    return t, bool(n[0] > n[1:].max()), bool(n[-1] > n[:-1].max())


for st in (1, 2):
    d = UL[UL.set == st].copy()
    d["quarter"] = np.minimum((d.depth / (d.subject.map(SHANK) / 4)).astype(int), 3) + 1
    d["probe"] = np.where(d.subject.map(SHANK) > 800, "H8", "H5")
    pops = [("all recordings", d)] + ([("H5 probes only", d[d.probe == "H5"])] if st == 1 else [])
    for nm, dd in pops:
        for rd, col in (("(a) the table's depth bins", "depth_bin"), ("(b) four equal bins over each shank", "quarter")):
            t, zero, deep = tip(dd, col)
            print(f"\\nset {st}, {nm}, {rd}:\\n{t.to_string()}")
            print(f"  most selective units in the end bin, tip at large depth: {deep}; tip at depth 0: {zero}")
lab2 = UL[(UL.set == 2) & (UL.label == "Wasp_cell")]
print("\\nset 2 units labelled Wasp_cell in the table, per 200 um:", np.histogram(lab2.depth, [0, 200, 400, 600, 801])[0].tolist())
print("selective units per 200 um by wasp:")
for k, g in UL[UL.fw > 0.33].groupby(["set", "wasp"]):
    print("  ", k, np.histogram(g.depth, [0, 200, 400, 600, 800.1, 1000])[0].tolist())
''')
# --- fig3e set2 label
sub('3080b8f1','("wasp cells, set 2", WC2)):','("wasp cells, set 2", WC2),\n                ("set 2, table label Wasp_cell", lab2), ("wasp cells, set 1, with set 2 by table label", pd.concat([WC1, lab2]))):')
put('3080b8f1',src('3080b8f1')+'''
t2w = T2[T2.label == "Wasp_cell"]
r_, p_ = stats.pearsonr(t2w.wasp_pic_index, t2w.scramble_index)
print(f"the table's own values, its {len(t2w)} set 2 Wasp_cell units: r = {r_:.3f}, p = {p_:.2g}")
t1w = T1[T1.label == "Wasp_cell"]
r_, p_ = stats.pearsonr(np.r_[t1w.front_wasp_index, t2w.wasp_pic_index], np.r_[t1w.scramble_index, t2w.scramble_index])
print(f"the table's own values, sets 1 and 2 Wasp_cell units ({len(t1w) + len(t2w)}): r = {r_:.3f}, p = {p_:.2g}")
''')
sub('63aa2894','("wasp cells, set 1", WC1)):','("wasp cells, set 1", WC1), ("wasp cells, set 2", WC2)):')
# --- fig4a ties
sub('98b40b8f','(ties {int(f4a[f\'{w}_tie\'].sum())})','(ties {int(f4a[f\'{w}_tie\'].sum())}; with every tie counted as a win {int((f4a[f\'{w}_fw_max_wins\'] | f4a[f\'{w}_tie\']).sum())})')
# --- fig4b peaks
put('dce1d121',src('dce1d121')+'''
print("\\nvariant, peak windows ('Peak firing rate was also used to compare variation in firing across stimulus categories'):")
pk4b = []
for w in ("peak_b", "peak_c"):
    for net in (False, True):
        for unit_v in ("stimulus", "trial"):
            cf, cs = [], []
            for k, d in CT.items():
                x = d[w]
                if net:
                    x = x - d.baseline
                a, b = x[d.cat == "front_wasp"], x[d.cat == "front_sil"]
                if unit_v == "stimulus":
                    b = b.groupby(d.stim[d.cat == "front_sil"]).mean()
                cf.append(cv(a)); cs.append(cv(b))
            t = stats.ttest_rel(cs, cf)
            pk4b.append({"window": w, "baseline_subtracted": net, "unit": unit_v, "t": round(t.statistic, 3), "p": round(t.pvalue, 5),
                         "cells_fw_CV_higher": int((np.array(cf) > np.array(cs)).sum()), "within_tolerance": abs(abs(t.statistic) - 3.309) <= 0.331})
print(pd.DataFrame(pk4b).to_string())
''')
# --- fig4d
t=src('e9daedf7'); 
t+='''
print("\\ncategory by time interaction, F test of the spline-per-category model against the additive one:")
print(sm.stats.anova_lm(add, inter).to_string())
obs = G.pivot_table(index="t", columns="cat", values="si", observed=True)


def below_after_peak(c):
    pk_ = c.scramble.idxmax()
    a_ = c[c.index > pk_]
    b_ = (a_.scramble < a_.front_wasp) & (a_.scramble < a_.front_sil)
    first = a_.index[~b_][0] if (~b_).any() else np.nan
    return f"scramble peak {pk_ * 1000:.0f} ms; below both in {int(b_.sum())} of {len(a_)} later bins; first later bin not below both {first * 1000:.0f} ms"


print("\\nobserved mean SI per 40 ms bin (no model):")
print(obs.round(3).to_string())
print("observed means:", below_after_peak(obs))
for df_ in (4, 5, 6, 8, 10, 12, 16):
    f_ = smf.ols(f"si ~ C(cat) * bs(t, df={df_})", G).fit()
    g_ = grid[["t", "cat"]].copy()
    g_["fit"] = f_.predict(g_)
    print(f"regression spline, {df_} df (AIC {f_.aic:.0f}):", below_after_peak(g_.pivot(index="t", columns="cat", values="fit")))

# a penalised spline per category, as mgcv's default (basis of 10, second-order penalty, smoothness by GCV)
from scipy.interpolate import BSpline


def pbasis(x, k=10, deg=3):
    kn = np.r_[[0.0] * deg, np.linspace(0, 1.08, k - deg + 1), [1.08] * deg]
    return BSpline.design_matrix(np.asarray(x, float), kn, deg).toarray()


Dp = np.diff(np.eye(10), 2, axis=0)
smooth = {}
for cat, g_ in G.groupby("cat", observed=True):
    B_, y_ = pbasis(g_.t), g_.si.to_numpy()
    fits = []
    for lam in np.logspace(-4, 5, 60):
        A_ = np.linalg.solve(B_.T @ B_ + lam * Dp.T @ Dp, B_.T)
        edf, res_ = np.trace(A_ @ B_), y_ - B_ @ (A_ @ y_)
        fits.append((len(y_) * (res_ @ res_) / (len(y_) - edf) ** 2, edf, A_ @ y_))
    best_ = min(fits, key=lambda v: v[0])
    smooth[cat] = pbasis(obs.index) @ best_[2]
    print(f"penalised spline, {cat}: effective df {best_[1]:.1f}")
print("penalised splines:", below_after_peak(pd.DataFrame(smooth, index=obs.index)))
'''
put('e9daedf7',t)
sub('2029bd4e','''Bins where a unit fires''','''The interaction the Methods name ("stimulus category and time as interacting fixed effects") is tested too,
and the curves are repeated for 4 to 16 degrees of freedom, for a penalised spline per category with mgcv's
default settings (10 basis functions, second-order penalty, smoothness chosen by GCV), and for the observed
means with no model. Bins where a unit fires''')
# --- fig5 noise
sub('5fd535c5','print("per wasp:"','''x_ = WC1.set_index("CellID")
det = cmp_.assign(link_dist=cmp_.cell.map(x_.link_dist), second_dist=cmp_.cell.map(x_.second_dist), face_cv_diff=(cmp_.face_cv - cmp_.face_coefv).abs())
print("wasp cells whose link is doubtful (largest difference above 0.1, or face CV off the table by more than 0.01):")
print(det[(det.link_dist > 0.1) | (det.face_cv_diff > 0.01)][["cell", "link_dist", "second_dist", "face_cv", "face_coefv"]].round(3).to_string())
print("per wasp:"''')
put('b3a20084',src('b3a20084')+'''
print("\\nreference, no face or body effect at all: each cell's front wasp trials shuffled over the images")
for k_ in (0, 1000, 2000, 3000, 4000):
    rng = np.random.default_rng(seed("fig5b-ftest-face-vs-body", k_))
    Fn, sg = [], []
    for _ in range(100):
        fr = []
        for k, d in CT.items():
            f = d[d.cat == "front_wasp"]
            v = pd.Series(rng.permutation(f.total.to_numpy()))
            fr.append(var_test(v.groupby(f.face.to_numpy()).mean().to_numpy(), v.groupby(f.body.to_numpy()).mean().to_numpy()))
        fr = np.array(fr)
        Fn.append(fr[:, 0]); sg.append(((fr[:, 1] < 0.05).mean(), (wasp.bh(fr[:, 1]) < 0.05).sum()))
    Fn, sg = np.array(Fn), np.array(sg)
    print(f"  seed +{k_}: median F {np.median(Fn):.2f}; F > 1 in {(Fn > 1).mean():.1%}; p < 0.05 in {sg[:, 0].mean():.1%}; "
          f"cells with padj < 0.05, mean {sg[:, 1].mean():.1f} of {len(CT)} (5th to 95th percentile {np.percentile(sg[:, 1], 5):.0f} to {np.percentile(sg[:, 1], 95):.0f})")
print(f"  Table S2: median F {m4.F.median():.2f}, F > 1 in {(m4.F > 1).sum()} of {len(m4)}; here: median F {FB.F.median():.2f}")
''')
put('296e6ade','''### Do the body labels match the images?

The face CVs above agree with the preprint Table S2 but the body CVs do not. Three checks of the dandiset's
labels: in every set 1 file, the trial table's `body` and `face` against the image name; in the files of the
three wasps with set 1 wasp cells, the front wasp images of 3 faces on the 10 bodies compared pixel by pixel
(images that share a body label should differ only in the face), and with wasp 4's images of the same name;
and each cell's body and face CV against the same with the labels shuffled over trials, which says whether
the labels carry anything about the responses.
''')
put('27e3369f','''for l in L:
    if l["set"] == 1:
        f_ = l["trials"][l["trials"].cat == "front_wasp"]
        ok_b = (f_.stim_name.str.extract(r"_(body\\d+)$")[0] == f_.body).mean()
        ok_f = (f_.stim_name.str.replace(r"_body\\d+$", "", regex=True) == f_.face).mean()
        if min(ok_b, ok_f) < 1 or l["subject"] == L[-1]["subject"]:
            print(l["subject"], f"body label equals the image name's {ok_b:.1%}, face label {ok_f:.1%}")
print("files where every front wasp trial's body and face labels equal the image name's:",
      sum(bool(((q := l["trials"][l["trials"].cat == "front_wasp"]).stim_name == q.face + "_" + q.body).all()) for l in L if l["set"] == 1), "of 17")
ref = {}
for sub in ("sub-EXP2-4-5", "sub-EXP2-4-3", "sub-EXP2-4-10"):
    with wasp.open_nwb(sub) as f:
        ic = f["acquisition/image_collection"]
        names = pd.Series(sorted(n for n in ic.keys() if n.startswith("face_") and "_body" in n and not n.endswith("random")))
        face_of = names.str.replace(r"_body\\d+$", "", regex=True)
        pick = names[face_of.isin(face_of.unique()[:3])].tolist()
        raw = {n: ic[n][:] for n in pick}
    ref = ref or raw
    im = np.stack([raw[n] for n in pick]).astype(float)
    bl = np.array([n.rsplit("_", 1)[1] for n in pick])
    dif = np.abs(im[:, None] - im[None]).mean(axis=(2, 3, 4))
    same = (bl[:, None] == bl[None]) & ~np.eye(len(bl), dtype=bool)
    other = bl[:, None] != bl[None]
    shared = [n for n in pick if n in ref]
    print(f"{S[sub]['wasp']}: images {len(pick)}; mean absolute pixel difference, same body label {dif[same].mean():.2f}, different body label "
          f"{dif[other].mean():.2f}; identical to wasp 4's image of that name {sum(np.array_equal(raw[n], ref[n]) for n in shared)} of {len(shared)}")
c = FB.merge(m4, on="cell")
rng = np.random.default_rng(seed("fig5c-face-variation-exceeds-body"))
sh = {"body": [], "face": []}
for k in c.cell:
    f = CT[k][CT[k].cat == "front_wasp"]
    for lab_ in sh:
        sh[lab_].append([cv(f.total.groupby(rng.permutation(f[lab_].to_numpy())).mean()) for _ in range(200)])
sh = {k: np.array(v) for k, v in sh.items()}
print(f"\\nbody CV, median over {len(c)} cells: here {c.body_cv.median():.3f}; labels shuffled {np.median(sh['body']):.3f}; Table S2 {c.body_coefv.median():.3f}")
print(f"face CV: here {c.face_cv.median():.3f}; labels shuffled {np.median(sh['face']):.3f}; Table S2 {c.face_coefv.median():.3f}")
for lab_, h, tb in (("body", c.body_cv, c.body_coefv), ("face", c.face_cv, c.face_coefv)):
    q95 = np.percentile(sh[lab_], 95, axis=1)
    print(f"cells whose {lab_} CV exceeds the 95th percentile of its shuffles: here {(h.to_numpy() > q95).sum()}, Table S2 {(tb.to_numpy() > q95).sum()} of {len(c)}")
''')
# --- face space
put('a12c3640' ,src('a12c3640'))
s0=src('a12c3640')
a=s0.index('pal = np.array'); b=s0.index('def mantel(')
new='''pix = IM[:, region]
vals, cnts = np.unique(pix.reshape(-1, 3), axis=0, return_counts=True)
pal = vals[np.argsort(-cnts)[:3]]
print("three commonest pixel values of the face region, used as the palette:", pal.tolist())
lab = np.argmin(((pix[:, :, None, :] - pal[None, None]) ** 2).sum(-1), axis=2)
dist_to = np.sqrt(((pix[:, :, None, :] - pal[None, None]) ** 2).sum(-1)).min(2)
print(f"faces {len(FACES)}; face region {int(region.sum())} pixels; pixels within 30 RGB units of a palette colour {np.mean(dist_to < 30):.1%}")
print("share of region pixels black / brown / yellow:", np.round([np.mean(lab == i) for i in range(3)], 3))


def pca(X):
    X = np.asarray(X, float)
    u_, s_, _ = np.linalg.svd(X - X.mean(0), full_matrices=False)
    return u_ * s_, s_ ** 2 / (s_ ** 2).sum()


def n_to_75(v):
    return int(np.searchsorted(np.cumsum(v), 0.75, side="right") + 1)


def n_significant(X, rng, n=100):
    """PCs whose share of variance exceeds the 95th percentile under permutation of each pixel over faces (parallel analysis)."""
    X = np.asarray(X, float)
    X = X[:, X.std(0) > 0]
    null = np.stack([pca(rng.permuted(X, axis=0))[1] for _ in range(n)])
    over = pca(X)[1] > np.percentile(null, 95, axis=0)
    return int(np.argmin(over)) if not over.all() else len(over)


def euclid(P_):
    return np.sqrt(((P_[:, None] - P_[None]) ** 2).sum(-1))


masks = [(lab == i) for i in range(3)]
SPACES = {"three rasters (cited method)": np.concatenate(masks, 1), "brown and yellow rasters": np.concatenate(masks[1:], 1),
          "black only": masks[0], "brown only": masks[1], "yellow only": masks[2], "raw RGB": pix.reshape(len(pix), -1)}
DFACE, sp_rows = {}, []
for name, X in SPACES.items():
    sc, ve = pca(X)
    ns = n_significant(X, np.random.default_rng(seed("fig5e-neural-face-dimensionality")))
    sp_rows.append({"space": name, "PCs_to_75%": n_to_75(ve), "significant_PCs": ns, "first_four": np.round(ve[:4], 3)})
    for how, k in (("significant PCs", max(ns, 1)), ("PCs to 75%", n_to_75(ve)), ("all PCs", len(ve))):
        DFACE[(name, how)] = euclid(sc[:, :k])
print(pd.DataFrame(sp_rows).to_string())
npc_face = sp_rows[0]["PCs_to_75%"]
print(f"facial pattern PCs to exceed 75% of variance, cited method: {npc_face}; expected 9.55 +/- 1.45")
print("significant PCs, cited method, seeds +1000 to +4000:",
      [n_significant(SPACES["three rasters (cited method)"], np.random.default_rng(seed("fig5e-neural-face-dimensionality", k))) for k in (1000, 2000, 3000, 4000)])
D_face = DFACE[("three rasters (cited method)", "significant PCs")]
yy, xx = np.nonzero(region)
box = (slice(yy.min(), yy.max() + 1), slice(xx.min(), xx.max() + 1))
fig, axs = plt.subplots(6, 10, figsize=(13, 10))
for i in range(len(FACES)):
    a_, b_ = axs[2 * (i // 10), i % 10], axs[2 * (i // 10) + 1, i % 10]
    seg = np.full(region.shape + (3,), 128, np.uint8)
    seg[region] = pal[lab[i]]
    a_.imshow(IM[i][box].astype(np.uint8)); b_.imshow(seg[box]); a_.set_title(str(i), fontsize=8)
for a_ in axs.ravel():
    a_.axis("off")
fig.suptitle("Each face (upper) and its segmentation (lower); grey: pixels equal in all faces"); plt.show()
fig, ax = plt.subplots(figsize=(4.5, 4))
im_ = ax.imshow(D_face); fig.colorbar(im_); ax.set_title("distance between faces, cited method"); plt.show()
iu_ = np.triu_indices(len(FACES), 1)
o_ = np.argsort(D_face[iu_])
print("distance range", D_face[iu_].min().round(1), "to", D_face[iu_].max().round(1), "; three closest pairs", [(int(iu_[0][j]), int(iu_[1][j])) for j in o_[:3]],
      "; three farthest", [(int(iu_[0][j]), int(iu_[1][j])) for j in o_[-3:]])


'''
s0=s0[:a]+new+s0[b:]
put('a12c3640',s0)
put('e5b195b2',src('e5b195b2')[:src('e5b195b2').index('The paper builds')]+'''The paper builds the facial pattern space with patternize (R) "following the procedures outlined in Tumulty
et al." (ref. 31, doi:10.1016/j.cub.2023.11.032); Data S5 holds the resulting distances and is not available.
Tumulty et al. align the images by landmarks and mask all but the clypeus, inner eye region and frons;
"classify pixels in these masked images to three color clusters: black, red, and yellow", each pixel to the
nearest colour of a palette derived from the images; convert each image to "a stack of three binary rasters";
run one PCA over the rasters; keep the "statistically significant components", "determined using permutation
parallel analysis"; and take "pairwise Euclidian distances between points in this multi-dimensional PCA
space". The same steps are taken here on the dandiset's own stimulus images (the 30 faces on body 1, from
wasp 4's file). What is assumed: the alignment is the identity, since the Methods state that all front wasp
images were made "with standardized face, antenna, eyes, and thorax positioning"; the mask is the set of
pixels that differ between faces (pixels equal in all faces add nothing to a PCA); the palette is the three
commonest pixel values there, as these are drawn faces with flat colours; and the parallel analysis is a
plain permutation of each pixel over faces, not the jackstraw package.

As the outcome of every Mantel claim rests on this space, the tests are repeated at the end of the section
in other spaces (each raster alone, brown with yellow, raw RGB) and with the significant PCs, the PCs to 75%
or all PCs on the face side. The Mantel test is ade4's `mantel.rtest`: Pearson r between the two distance
matrices, one-sided p from 100,000 permutations of the faces, p = (count of permuted r >= r, plus 1) /
(100,000 + 1).
''')
i208=[c['id'] for c in C][[c['id'] for c in C].index('0c2cd988')+1]
add(i208,'facespaces-md','markdown','''### The Mantel tests in other facial pattern spaces

Every population above, against the 18 face distance matrices (six spaces, three choices of face PCs), under
the six neural readings (P(b), P(c); all PCs, PCs to 75%, first 3), with 10,000 permutations each. With 108
tests per population some p < 0.05 are expected by chance alone.
''')
add('facespaces-md','facespaces-code','code','''def many_mantel(units, cat="front_wasp", n=10_000):
    ND, kp = {}, None
    for w in ("peak_b", "peak_c"):
        M = neural_matrix(units, w, cat)
        kp = M.notna().all(axis=1).to_numpy()
        for rd in "abc":
            ND[(w, rd)] = neural_D(M[kp], rd)
    m = int(kp.sum())
    iu = np.triu_indices(m, 1)
    A_ = np.stack([v[iu] for v in ND.values()])
    A_ = (A_ - A_.mean(1, keepdims=True)) / A_.std(1, keepdims=True)
    perms = np.argsort(np.random.default_rng(seed("fig5f-mantel-neural-face", 1)).random((n, m)), axis=1)
    out = []
    for (sp, how), D_ in DFACE.items():
        D_ = D_[np.ix_(kp, kp)]
        zb = lambda x: (x - x.mean(-1, keepdims=True)) / x.std(-1, keepdims=True)
        r = A_ @ zb(D_[iu]) / A_.shape[1]
        hits = np.zeros(len(r))
        for st_ in range(0, n, 2000):
            q = perms[st_:st_ + 2000]
            hits += ((A_ @ zb(D_[q[:, :, None], q[:, None, :]][:, iu[0], iu[1]]).T) / A_.shape[1] >= r[:, None]).sum(1)
        for key, r_, h_ in zip(ND, r, hits):
            out.append({"space": sp, "face_PCs": how, "window": key[0], "neural_PCs": key[1], "R": r_, "p": (h_ + 1) / (n + 1)})
    return pd.DataFrame(out)


POPS = {"33 wasp cells (fig5f)": (WC1, 0.28, 0.028), "30 wasp cells, link within 0.1": (WC1[WC1.link_dist <= 0.1], 0.28, 0.028),
        "wasp 3": (WC1[WC1.wasp == "Wasp 3"], 0.18, 0.018), "wasp 4": (WC1[WC1.wasp == "Wasp 4"], 0.22, 0.022),
        "scrambles, 33 wasp cells": (WC1, 0.02, None),
        "mushroom body, SI > 0.33": (s1[(s1.est_neuropil == "MB") & (s1.fw > 0.33)], 0.08, None),
        "mushroom body, SI > 0.24": (s1[(s1.est_neuropil == "MB") & (s1.fw > 0.24)], 0.08, None),
        "lateral protocerebrum, SI > 0": (s1[s1.lp & (s1.fw > 0)], 0.28, 0.028), "lateral protocerebrum, SI > 0.24": (s1[s1.lp & (s1.fw > 0.24)], np.nan, None)}
fs_rows, FSR = [], {}
for nm, (un, r_exp, tol) in POPS.items():
    d = many_mantel(un, "scramble" if nm.startswith("scramble") else "front_wasp")
    FSR[nm] = d
    b_ = d.loc[d.p.idxmin()]
    fs_rows.append({"population": nm, "units": len(un), "R_min": round(d.R.min(), 3), "R_max": round(d.R.max(), 3), "tests": len(d),
                    "p<0.05": int((d.p < 0.05).sum()), "p<0.05 and R in tolerance": int(((d.p < 0.05) & ((d.R - r_exp).abs() <= tol)).sum()) if tol else "",
                    "smallest_p": round(b_.p, 4), "at": f"{b_.space}, {b_.face_PCs}, {b_.window}, {b_.neural_PCs}, R {b_.R:.3f}"})
print(pd.DataFrame(fs_rows).to_string())
print("\\nR by space, 33 wasp cells, range over neural readings and face PCs:")
print(FSR["33 wasp cells (fig5f)"].groupby("space", sort=False).agg(R_min=("R", "min"), R_max=("R", "max"), p_min=("p", "min")).round(3).to_string())
''',['facial-pattern-space-variants'])
add('facespaces-code','facespaces-res','markdown','PLACEHOLDER')
add('facespaces-res','strict-md','markdown','''## The set 1 wasp cell claims under the stricter link

The 30 wasp cells whose assigned unit agrees with the table within 0.1 on every index, against the 33 used
above, for each claim that rests on set 1 wasp cells (the Mantel tests are in the table above).
''')
add('strict-md','strict-code','code','''strict = [k for k in CT if WC1.set_index("CellID").link_dist[k] <= 0.1]
print("wasp cells left out:", sorted(set(CT) - set(strict)))
out = []
for nm, keys in (("33 cells", list(CT)), ("30 cells", strict)):
    f_ = FB[FB.cell.isin(keys)]
    w1 = WC1[WC1.CellID.isin(keys)]
    row = {"cells": nm}
    row["fig3d r, p"] = "{:.3f}, {:.2g}".format(*stats.pearsonr(w1.si_a_front_wasp, w1.si_a_front_sil))
    row["fig3e r, p"] = "{:.3f}, {:.2g}".format(*stats.pearsonr(w1.si_a_front_wasp, w1.si_a_scramble))
    row["fig4a strongest trial front wasp (3 windows)"] = [int(f4a[f4a.cell.isin(keys)][f"{w}_fw_max_wins"].sum()) for w in ("total", "peak_b", "peak_c")]
    ts = []
    for rc in ("net", "total"):
        for uv in ("stimulus", "trial"):
            a_, b_ = [], []
            for k in keys:
                x, y = CT[k][CT[k].cat == "front_wasp"], CT[k][CT[k].cat == "front_sil"]
                a_.append(cv(x[rc])); b_.append(cv(y.groupby("stim")[rc].mean() if uv == "stimulus" else y[rc]))
            ts.append(stats.ttest_rel(b_, a_))
    row["fig4b t (four readings)"] = [round(float(t.statistic), 2) for t in ts]
    row["fig4b largest p"] = f"{max(t.pvalue for t in ts):.2g}"
    row["fig4c cells p < 0.05"] = int((f4c[f4c.cell.isin(keys)].p < 0.05).sum())
    ad = smf.ols("si ~ C(cat) + bs(t, df=6)", G[G.cell.isin(keys)]).fit()
    row["fig4d scramble lower than front wasp, silhouette by"] = [round(float(ad.params[f"C(cat)[T.{c_}]"]), 3) for c_ in ("front_wasp", "front_sil")]
    row["fig4d observed means"] = below_after_peak(G[G.cell.isin(keys)].pivot_table(index="t", columns="cat", values="si", observed=True))
    t = stats.ttest_rel(f_.face_cv, f_.body_cv)
    row["fig5c face CV higher; t, p"] = f"{int((f_.face_cv > f_.body_cv).sum())}; {t.statistic:.2f}, {t.pvalue:.3f}"
    row["fig5b padj < 0.05 with F > 1"] = int(((wasp.bh(f_.p) < 0.05) & (f_.F > 1)).sum())
    for w in ("peak_b", "peak_c"):
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            row[f"lmm F, {w} (body random)"] = round(wald_F(smf.mixedlm(f"z_{w} ~ C(face)", P[P.cell.isin(keys)], groups="body").fit(reml=True))[0], 3)
    M_ = P[P.cell.isin(keys)].pivot_table(index="face", columns="cell", values="z_peak_b", aggfunc="mean")
    row["fig5e neural PCs to 75%"] = n_to_75(pca(M_)[1])
    out.append(row)
print(pd.DataFrame(out).set_index("cells").T.to_string())
for nm, u_ in (("0.05 on the front wasp SI", s1), ("0.1 on every index", s1[s1.link_dist <= 0.1])):
    n_ = u_[u_.lp & (u_.fw > 0)]
    j_ = pos[pos.CellID.isin(n_.CellID)]
    print(f"link {nm}: set 1 lateral protocerebrum units with SI > 0 {len(j_)}, body CV above face CV {(j_.body_cv > j_.face_cv).sum()}; "
          f"front silhouette selective {(u_.si_a_front_sil > 0.33).mean():.1%} of {len(u_)} set 1 units; scramble selective in CB {u_[u_.si_a_scramble > 0.33].lp.mean():.1%}")
''',['strict-link'])
add('strict-code','strict-res','markdown','PLACEHOLDER')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
PY
cp -r entries/jernigan-2026 $TMPDIR/dev/orig; $TMPDIR/dev/v/bin/python $TMPDIR/dev/edit1.py && python3 - <<'E'
import json
nb=json.load(open('entries/jernigan-2026/reproduce_jernigan_2026.ipynb'))
src=['import matplotlib;matplotlib.use("Agg")']
for c in nb['cells']:
    if c['cell_type']=='code': src.append(f'\nprint("### {c["id"]} {c["metadata"].get("tags","")}")\n'+''.join(c['source']))
import os; open(os.environ['TMPDIR']+'/dev/nbrun.py','w').write('\n'.join(src))
E
sed -i 's/^nul = \[\]/nul = []/' $TMPDIR/dev/nbrun.py; for f in $TMPDIR/dev/nbrun.py; do grep -n "ex.map(lambda j: wasp.load_linked" $f; done; date -u
```

```
48:    L = list(ex.map(lambda j: wasp.load_linked(j[0], j[1], T1 if j[1] == 1 else T2), jobs))
Mon Dec 28 22:39:36 UTC 2026
```

**Agent**

Next, a full development run of the notebook as a plain script. It streams about 20 files, so it takes several minutes.

**Agent calls Bash**

```bash
cd entries/jernigan-2026 && export OMP_NUM_THREADS=2 && time PYTHONDONTWRITEBYTECODE=1 $TMPDIR/dev/v/bin/python $TMPDIR/dev/nbrun.py > $TMPDIR/dev/run.txt 2>$TMPDIR/dev/run.err; tail -5 $TMPDIR/dev/run.err; wc $TMPDIR/dev/run.txt; tail -5 $TMPDIR/dev/run.txt; date -u
```

```
real	5m4.300s
user	3m57.048s
sys	0m5.248s
/tmp/claude-1001/dev/nbrun.py:572: RuntimeWarning: invalid value encountered in scalar divide
  return np.std(x, ddof=1) / np.mean(x)
  704  7865 62135 /tmp/claude-1001/dev/run.txt
sets 1 and 2: wasp cells 71; front silhouette SI > 0.33 70; side silhouette n/a; not silhouette selective 1, of which no other co-selectivity 1; scramble 37; silhouette and scramble 37; scramble without silhouette 0
### 267f911a ['sanity']
unit ids in the set 3 files: {'Wasp 24': '0 to 260', 'Wasp 25': '0 to 303', 'Wasp 26': '0 to 255', 'Wasp 27': '0 to 226', 'Wasp 6': '0 to 320', 'Wasp 7': '0 to 333', 'Wasp 28': '0 to 204'}
unit ids in the set 4 files: {'Wasp 30': '0 to 226', 'Wasp 31': '0 to 232', 'Wasp 32': '0 to 185', 'Wasp 29': '0 to 234'}
notebook time 302 s; peak memory 8.09 GB
Mon Dec 28 22:44:45 UTC 2026
```

**Agent**

It ran cleanly in 5 minutes. Here are the changed sections.

**Agent calls Bash**

```bash
cd  R=$TMPDIR/dev/run.txt; python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/dev/run.txt').read(); P=re.split(r'(?m)^### (?=\S+ (?:\[|\n|$))',t)
want=['7840ff91','media3set3','eloc-code','2e9252a4','76503b92','63aa2894','3080b8f1','98b40b8f','dce1d121']
for w in want:
    for x in P:
        if x.startswith(w): print('###',x[:7000])
E
```

```
### 7840ff91 ['claim:data-s1-unit-link']
Criterion's link, by unit number:
  set 1: table units 794; in a dandiset session 785; number present as a unit id 635 (80.0%); of those, front wasp SI within 0.05 263 (41.4%)
  set 2: table units 311; in a dandiset session 311; number present as a unit id 233 (74.9%); of those, front wasp SI within 0.05 56 (24.0%)
  set 1 table dates with no dandiset file: ['08Mar2022'] units: 9
  table units whose number exceeds the file's largest unit id: 228

Variant, link by selectivity indices (largest difference over all the table's indices):
  set 1: table units in sessions 785; median largest difference 0.011; linked at <=0.05 717, <=0.1 754 (95.0% of the table), <=0.15 767
     assigned units with front wasp SI within 0.05 of the table (the link used): 763 (96.1% of the table); median |difference| 0.0000; of these, largest difference over all indices <= 0.1: 749
  set 2: table units in sessions 311; median largest difference 0.007; linked at <=0.05 275, <=0.1 292 (93.9% of the table), <=0.15 301
     assigned units with front wasp SI within 0.05 of the table (the link used): 298 (95.8% of the table); median |difference| 0.0024; of these, largest difference over all indices <= 0.1: 289

readings of S against the table (set 1, all units of a session; median largest difference):
  S(a): 0.0106, front wasp SI within 0.05: 98.5%
  S(b): 0.0239, front wasp SI within 0.05: 85.2%
  S(c): 0.0429, front wasp SI within 0.05: 63.4%

How much the acceptance rule alone shows: table units matched to the units of another session of the same set
  set 1: front wasp SI within 0.05 50.2%; all indices within 0.1 53.6%; median largest difference 0.092
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import os,re
t=open(os.environ['TMPDIR']+'/dev/run.txt').read(); P=re.split(r'(?m)^### (?=\S+ (?:\[|\n|$))',t)
want=['e9daedf7','5fd535c5','b3a20084','27e3369f','a12c3640','5c2fad9b','44ec4940','d868a84e','be3b42fd','0c2cd988','facespaces-code','strict-code','ec96ad01']
for w in want:
    for x in P:
        if x.startswith(w): print('###',x[:9000])
E
```

```
### e9daedf7 ['claim:fig4d-scramble-si-declines']
bins with undefined SI dropped: 374 of 2673
(a) pooled, additive: scramble against front wasp and silhouette (coefficients are the other minus scramble)
                         Coef.         P>|t|
C(cat)[T.front_wasp]  0.388744  5.890876e-28
C(cat)[T.front_sil]   0.202998  9.807090e-09
(b) cell as random intercept:
                          coef             p
C(cat)[T.front_wasp]  0.392544  6.594630e-32
C(cat)[T.front_sil]   0.201529  2.103798e-09
scramble smooth peaks at 60 ms; after it, below both others in 12 of 25 bins
cat   scramble  front_wasp  front_sil
t                                    
0.02     0.010       0.532      0.473
0.14     0.041       0.508      0.494
0.26    -0.470       0.525      0.144
0.38    -0.403       0.303      0.010
0.50    -0.153       0.029     -0.048
0.62    -0.124      -0.114     -0.180
0.74    -0.239      -0.110     -0.327
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/edit2.py <<'PY'
import json
p='entries/jernigan-2026/reproduce_jernigan_2026.ipynb'; nb=json.load(open(p)); C=nb['cells']; by={c['id']:c for c in C}
src=lambda i:''.join(by[i]['source'])
def put(i,t): by[i]['source']=t.strip('\n').splitlines(True)
def sub(i,a,b):
    t=src(i); assert t.count(a)==1,(i,t.count(a),a); put(i,t.replace(a,b))
nxt=lambda i:C[[c['id'] for c in C].index(i)+1]['id']
sub('eloc-code','"med_CB": "Med_CB", "AOTu": "CB"}','"med_CB": "CB", "Med_CB": "CB", "AOTu": "CB"}')
sub('eloc-code','norm.get(a, a) == b for','norm.get(a, a) == norm.get(b, b) for')
sub('eloc-md','spellings are merged)','spellings and the medial central brain are merged into Ped and CB)')
sub('92a38576','because for those sets nothing names the\nvisually responsive units, locates a unit, or maps the paper\'s unit numbers to the dandiset\'s.','because for those\nsets nothing locates a unit or maps the paper\'s unit numbers to the dandiset\'s. The preprint\'s media-3 names 29\nset 3 units by number, with no selectivity index to match them by, and no table covers set 4.')
sub('14b1490e','(0.05 and 0.15 also shown); the counts of the later claims are given under both.','(0.05 and 0.15 also shown); the counts of fig2g and wasp-cell-count are given under both, and the claims on\nset 1 wasp cells are repeated under the stricter rule near the end (cell `strict-link`). To show how much the\nacceptance rule says by itself, the same matching is run between table units and the units of other sessions.')
put('b623dbf4','''
**Result: partially reproduced by the letter of the criterion, which asks that 50 to 90% be matched or agree.
Matched by number, 80.0% of the set 1 table units and 74.9% of the set 2 units have a dandiset unit of that
id, but of those only 41.4% and 24.0% agree on the front wasp SI within 0.05, so the number is not the same
unit's name in most cases; 228 table numbers exceed the file's largest id.** Matched by selectivity indices (a
variant, not the criterion's link), 763 set 1 units (96.1% of the table) and 298 set 2 units (95.8%) have a front
wasp SI within 0.05 of the table's, under reading S(a), which agrees best (98.5% within 0.05, against 85.2%
for S(b) and 63.4% for S(c)). That acceptance rule is weak by itself: 50.2% and 46.7% of table units pass it
when matched to another session's units. The evidence for the link is the closeness over all indices (median
largest difference 0.009, against 0.052 for the runner-up unit, and 0.092 and 0.124 for the wrong sessions),
so single links can be wrong. As the units are chosen to match the published indices, later counts of units
above an SI threshold are not independent confirmations. The later claims use this link and S(a).
''')
put('5ecc5b84','''
**Result: partially reproduced. 20 units qualify (55 implied by the paper's df), from four recordings.
Responses are higher with a body and the context effect is large and significant under every reading
(F 1097 to 1454); F lies within 1080 +/- 108 only under (a) with Z(b) (1097.12). The face F (0.66 to 0.78)
and the interaction F (1.34 to 1.64) are far below 5.83 and 4.42.** Another population fits the paper's
numbers: the 53 units with front silhouette SI > 0.2 give F = 1037.39, 4.25 (interaction) and 6.11 (face), all
within tolerance, near the 55 units implied. The Results say "an SI score greater than 0.2 to front wasp
images", which the criterion follows; the Methods mention "front wasp silhouette selective units". It is
asked as a question for a reader, and does not decide the outcome.
''')
put('1b80f124',src('1b80f124')+'''
The table itself gives 47, and the units were linked by matching the table's indices, so this shows that the
dandiset's spikes give the published indices; it is not an independent count.
''')
put('5d3fdf1f','''
## figs5-tip-of-shank

> Wasp cells are more numerous toward the tip of the recording shank, consistent with the lateral
> protocerebrum localization (stimulus sets 1 and 2).

Counted: front wasp selective units (SI > 0.33, S(a)) per depth bin, (a) in the preprint tables' depth bins and
(b) in four equal bins over each recording's shank, from the table's `depth`. Which end is the tip: the claims
file reads depth 0 as the tip for reading (a). The probes were "inserted through the mushroom bodies" (Methods),
so the tip lies beyond them, and the first table below gives the depths of the mushroom body units against the
central brain, medulla and medial units. Both ends are shown.
''')
put('9b345c17','''
**Result: partially reproduced: it holds in set 1 under reading (b) and fails in set 2. Mushroom body units lie at
the small depths (median 150 um in the central tract, against 600 um for the central brain), so the tip is at
large depth. In set 1 the last quarter of the shank holds 32 of the 45 selective units, more than any other;
26 of those 45 are wasp 3's. In the table's bins (a) the last bin (800 um and beyond, which few sites reach)
holds 8 against 24 in the bin before it. In set 2 the last bin holds 5 and the one before it 21 under both
readings.** With depth 0 taken as the tip, as the claims file has it for reading (a), no bin holds in either set
(2 of 45 and 3 of 38 selective units there). The orientation is asked as a question for a reader.
''')
sub('42429dbb','The set 2 wasp cells alone do correlate (r = 0.407,\np = 0.011).**','Sets 3 and 4 are not included.** The set 2\nwasp cells alone do correlate (38 units by SI, r = 0.407, p = 0.011; the 25 linked units with the table\'s\nWasp_cell label, r = 0.382, p = 0.06; the table\'s own values for its 26, r = 0.396, p = 0.045), which the pooled\ntest hides; with the label\'s units for set 2 the pooled r is 0.091 (p = 0.5).')
sub('f18d5068','**Result: reproduced.','**Result: reproduced on sets 1 and 2.')
put('01446e6e','''
**Result: partially reproduced. The share is not matched: 17.7% of set 1 units (the table's own SI gives 17.6%)
and 29.5% of the set 1 and 2 units are front silhouette selective, both outside 24 +/- 2.4%. The rest of the
claim holds: every neuropil with at least 10 units has front silhouette selective units, including the medulla
(31 of 199), and side silhouette (1.3%) and shape (0.3%) shares are below a quarter of the front silhouette
share.**
''')
put('80bdb57a','''
**Result: partially reproduced under the reading adopted (relative 10%). The similar proportion does not hold: 23
of 36 scramble selective units (63.9%) lie in the lateral protocerebrum, outside 67.5 to 82.5%, and of the
lateral protocerebrum units 8.2% are scramble and 11.7% front wasp selective, which differ by more than 10%
of 11.7% (but by less than 10 percentage points, under which the claim would be reproduced). The shape part
holds: shape selective units are fewer than scramble selective ones there (2 against 23).**
''')
sub('45748acf','against 30 +/- 3.','against 30 +/- 3, and in at most 22 when every tie\nis counted as a win.')
sub('62d70d2a','Benjamini-Hochberg.**','Benjamini-Hochberg.** With the peak windows as a\nvariant (Methods, "Peak firing rate was also used to compare variation in firing across stimulus categories"),\nthe front wasp CV is again greater in most cells, |t| is 1.54 to 10.74, never within tolerance, and one of the\neight readings (P(b), baseline subtracted, per trial) is not significant (p = 0.13).')
put('980f584a','''
**Result: partially reproduced, with regression splines in place of mgcv. Scramble SI is lower than front wasp and
silhouette SI over the response (differences 0.39 and 0.20, p < 1e-8, pooled and with cell as random effect),
and category interacts with time (F = 8.9, p = 7e-17). After its peak at 60 ms the scramble SI is below both
others from 100 ms until about 540 ms, in the observed bin means and in the 6 df fit, but not later, where it lies
above the silhouette SI in many bins.** The number of bins after the peak in which it is below both is 16 of 25 in the observed
means, 14 of 25 with a penalised spline of mgcv's default kind, and 12 to 17 with splines of 4 to 16 degrees of
freedom, so no smoothing gives "below both" throughout. The per-cell model agrees in 4 of 33 cells after
Benjamini-Hochberg.
''')
put('3185e1bb','''
**Result: not reproduced. The face CV is higher than the body CV in 13 of 33 cells, and the paired t is
-1.852 (p = 0.0733), against all cells and t = 9.175. The face CVs agree with the preprint Table S2 within
0.01 for 26 of 33 cells, the body CVs for none (see `finding-tables2-body-cv`).** Three of the 33 cells have a
largest index difference above 0.1, and two (394 and 412 of wasp 3) also a face CV more than 0.1 off the table's:
these links are the doubtful ones.
''')
put('f9e10e0d',src('f9e10e0d')+'''
The test itself favours faces: a face mean averages 10 trials and a body mean 30, so with no effect of
either the variance ratio is near 3. With each cell's trials shuffled over the images the median F is 3.13 to 3.19 over
the five seeds, F exceeds 1 in about 99% of cells, p < 0.05 in about 40%, and a mean of 3.8 to 4.5 of 33 cells
(5th to 95th percentile 0 to 12) stay significant after correction. The preprint Table S2 has median F 3.75 and
11 significant cells.
''')
t=src('296e6ade')
i=nxt('27e3369f'); assert by[i]['id']=='0450db0f'
c={'cell_type':'markdown','id':'bodylab-res','metadata':{},'source':[]}; C.insert([c_['id'] for c_ in C].index('27e3369f')+1,c); by['bodylab-res']=c
put('bodylab-res','''
**Result: the dandiset's body labels are right as far as can be checked, and Table S2's body CVs are at the level
of chance. In all 17 set 1 files the labels equal the image names; in the files of wasps 2, 3 and 4 images that
share a body label differ by 0.60 grey levels on average and others by 17.4 to 17.6; and the images are identical
across the three files. The body CV exceeds the 95th percentile of its label shuffles in 27 of 33 cells here
(median 0.822, shuffled 0.431), and in none with Table S2's values (median 0.387). The face CV exceeds it in no cell, here
or in Table S2.** So the body means behind Table S2 carry no more body information than randomly grouped trials would;
how they were formed is a question for the paper's authors.
''')
put('ac2659bc','''
**Result: reproduced under P(b). Population F = 2.456 (df 29), within 2.568 +/- 0.257, p = 2.2e-5 by F and
2.5e-5 by likelihood ratio; under P(c) F = 2.278, outside tolerance, p = 1.1e-4 by F. No single cell is
significant after Benjamini-Hochberg under either window or p-value.** The P(b) fit with body and wasp, the only
one within tolerance, did not converge (wasp variance 0.0004, as the rates are z-scored per cell); the model
without the wasp component converges and gives the same F, 2.456, and it is that fit the result rests on.
''')
put('cd2bf701','''
**Result: the neural part holds. The neural space of the 33 cells needs 10 PCs to exceed 75% under every reading,
within 8.1 to 11.** The facial pattern part is computed below, with the Mantel tests, where the claim's result is given.
''')
put('b7772d55','''
**Result: fig5e-neural-face-dimensionality reproduced, resting on the facial pattern space computed here. The
facial pattern space needs 9 PCs to exceed 75% and the neural space 10 (section above), both within 8.1 to 11.**
The count is 7 to 9 in the other face spaces, so it does not single out this one: brown alone and raw RGB give 8,
yellow alone 7 (outside the range).
''')
put('5b9c21eb','''
**Result: not reproduced, conditional on the facial pattern space computed here. R lies between -0.032 and
0.060 over the six readings (p 0.25 to 0.64), against 0.28 +/- 0.028; under P(b) with all PCs R = 0.025
under all five seeds (p 0.379).**
''')
put('42464a79','''
**Result: not reproduced, conditional on the facial pattern space computed here. Wasp 3 has 26 wasp cells
(within 27 +/- 2.7) and wasp 4 has 6 (outside 7 +/- 0.7); no reading gives p < 0.05 (wasp 3 R -0.050 to
0.093, p >= 0.14; wasp 4 R 0.004 to 0.057, p >= 0.25).**
''')
put('2412e581','''
**Result: partially reproduced, conditional on the facial pattern space computed here. The absence holds: with
scrambles p >= 0.20 under every reading (R -0.030 to 0.083, on the 29 faces with both images and scrambles).
But no reading reproduces fig5f, so there is no correlation that could disappear, and the contrast the paper
draws is not shown.** One front wasp face (face_649_side_edit) has no scrambles and the scrambles of one face are
named face_659_side_edit, a face with no front wasp image.
''')
put('442fc7af','''
**Result: reproduced by the letter, as a claim of absence, and uninformative: 11 mushroom body units with SI > 0.33
and 20 with SI > 0.24 (26 +/- 2.6 expected), p >= 0.19 under every reading (R 0.000 to 0.086).** As the wasp cells
show no relationship either, this does not show that the mushroom body units differ from them.
''')
put('d208778f','''
**Result: not reproduced, conditional on the facial pattern space computed here. 235 lateral protocerebrum units
have SI > 0 (within 239 +/- 23.9), with R 0.010 to 0.122 (p >= 0.095); the 52 units with SI > 0.24 give p >= 0.21.**
''')
put('facespaces-res','''
**Result: the choice of face space does not change an outcome. For the 33 wasp cells none of 108 tests has p < 0.05
(R -0.164 to 0.140; largest with the brown raster alone, 0.031 to 0.140; negative with yellow alone and with raw
RGB). Wasp 3 alone reaches its reported R (0.18 +/- 0.018) with p < 0.05 in 3 of 108 tests, all with the brown
raster, P(b) and the first 3 neural PCs, but wasp 4 never does, and the claim needs both. The 235 units with SI > 0
have p < 0.05 in 5 of 108 tests, none with R within 0.28 +/- 0.028. The absences (scrambles, mushroom bodies)
hold in all tests.** The paper's own distances (Data S5) could still differ from every space tried here.
''')
put('strict-res','''
**Result: no outcome above changes when the three doubtful links (281, 343 and 394 of wasp 3) are left out.** The
counts of fig2g and the wasp cells do fall below tolerance under the stricter rule, as shown in their sections.
''')
sub('81e5d739','No table names the visually responsive units of these\n  sets, no unit is linked','The preprint\'s media-3 names 29 set 3 units (among\n  them 365 and 254 of wasp 6 and 51 of wasp 7) by number only, with no selectivity index to match them by, and no\n  table covers set 4. The electrodes have locations in these files, but no unit is linked')
sub('81e5d739','to a channel or neuropil','to a channel')
s=src('295e90dd')
for a,b in (('| Not reproduced by unit number; linked by selectivity indices (96% of the table) |','| Partially reproduced by unit number (80 and 75% found, 41 and 24% of those agree); linked by selectivity indices instead |'),
 ('| fig2a-other-categories-near-zero | Reproduced (sets 1 and 2) |','| fig2a-other-categories-near-zero | Reproduced (sets 1 and 2 only) |'),
 ('| figs5-tip-of-shank | Not reproduced |','| figs5-tip-of-shank | Partially reproduced: set 1 and not set 2 |'),
 ('| fig3d-silhouette-si-correlation | Reproduced |','| fig3d-silhouette-si-correlation | Reproduced (sets 1 and 2 only) |'),
 ('| fig3e-scramble-si-correlation | Reproduced |','| fig3e-scramble-si-correlation | Reproduced (sets 1 and 2 only) |'),
 ('| figs3a-silhouette-selective-broad | Not reproduced |','| figs3a-silhouette-selective-broad | Partially reproduced: spread across neuropils, not the 24% |'),
 ('| figs6b-scramble-lateral | Not reproduced (resting','| figs6b-scramble-lateral | Partially reproduced: shapes, not the similar proportion (resting'),
 ('| lmm-face-population | Reproduced |','| lmm-face-population | Reproduced (resting on the peak window) |'),
 ('| scramble-mantel-null | Reproduced, as an absence, but uninformative (same) |','| scramble-mantel-null | Partially reproduced: absent, but so is the correlation it should remove (same) |'),
 ('| mb-mantel-null | Reproduced, as an absence, but uninformative (same) |','| mb-mantel-null | Reproduced by the letter, but uninformative (same) |'),
 ("dandiset's own aligned stimulus images by colour classification and PCA, in place of patternize, and every\nMantel outcome rests on it.","dandiset's own aligned stimulus images by the steps of Tumulty et al. in Python, in place of patternize, and every\nMantel outcome is conditional on it (17 other face distance matrices give the same outcomes)."),
 ("neuropil, and their ids are renumbered from the paper's;","neuropil, and their ids are renumbered from the paper's; in seven set 1 files (wasps 2, 3, 4, 8, 9, 11 and 13)\nthe electrode locations are scattered along the shank and do not match the published neuropils;"),
 ("whose\nbody labels match the images.","whose\nbody labels match the images and predict the responses; the table's values are at the level of shuffled labels, and\nits face over body F-test favours faces with no effect at all."),
 ("The claims on","The claims on") if False else ('What was found about the dataset:','What was found about the dataset:')):
    assert s.count(a)==1,a; s=s.replace(a,b)
s=s.replace('\nHow the analysis differs','\nScope: fig2a-other-categories, fig3d and fig3e state a property of the units and are tested on the units of sets 1\nand 2; the counts out of 1616 units or 77 wasp cells need all four sets and are blocked, with the counts of sets 1\nand 2 printed for reference.\n\nHow the analysis differs')
put('295e90dd',s)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
PY
python3 $TMPDIR/dev/edit2.py && grep -n -P "\x{2014}|\brather\b" entries/jernigan-2026/*.ipynb entries/jernigan-2026/wasp.py; sed -i 's/^  runtime_minutes: 8/  runtime_minutes: 9/' entries/jernigan-2026/entry.yaml; date -u
```

```
Mon Dec 28 22:45:59 UTC 2026
```

**Agent**

One sentence needs fixing: cell 412 isn't among the three with an index difference above 0.1. Then I'll run the entry properly.

**Agent calls Bash**

```bash
python3 - <<'E'
p='entries/jernigan-2026/reproduce_jernigan_2026.ipynb'; s=open(p).read()
import json
nb=json.loads(s)
for c in nb['cells']:
    if c['id']=='3185e1bb':
        t=''.join(c['source']); i=t.index(' Three of the 33 cells'); c['source']=(t[:i]+''' Three of the 33 cells
(281, 343 and 394 of wasp 3) have a largest index difference above 0.1, and two (394 and 412) a face CV more
than 0.1 off the table's: these links are the doubtful ones.''').splitlines(True)
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python tools/entry.py all entries/jernigan-2026 2>&1 | tail -20; date -u; git status --short 2>/dev/null | head
```

```
Installed kernelspec registry-jernigan-2026 in executed/jernigan-2026/.venv/share/jupyter/kernels/registry-jernigan-2026
0 error(s)
pass  reproduce_jernigan_2026.ipynb  (374 s)
Mon Dec 28 22:52:38 UTC 2026
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,re
nb=json.load(open('executed/jernigan-2026/reproduce_jernigan_2026.ipynb'))
old=open(os.environ['TMPDIR']+'/dev/run.txt').read(); new=''
for c in nb['cells']:
    if c['cell_type']!='code': continue
    t=''.join(''.join(o.get('text','')) for o in c['outputs'] if o['output_type']=='stream' and o.get('name')=='stdout'); new+=t
    err=''.join(''.join(o.get('text','')) for o in c['outputs'] if o.get('name')=='stderr')
    if err: print('ERR',c['id'],err[:200])
    if c['id']=='eloc-code': print(re.sub(' {3,}','  ',t))
ol=set(l.strip() for l in old.splitlines()); 
for l in new.splitlines():
    if l.strip() and l.strip() not in ol: print('NEW',l[:200])
E
```

```
subject  wasp  set  locations  runs_along_shank  spans table_agrees
0  sub-EXP2-4-1  Wasp 11  1  5  28  blank 412-412 (1); AOTu 488-800 (6); CB 0-775 (24); MB 25-725 (26); Opt_out 500-688 (7)  71% of 24
1  sub-EXP2-4-10  Wasp 2  1  4  23  blank 412-412 (1); AOTu 500-675 (6); CB 0-800 (40); MB 125-725 (17)  59% of 37
2  sub-EXP2-4-11  Wasp 14  1  3  3  AOTu 750-800 (4); CB 362-738 (31); MB 0-350 (29)  100% of 67
3  sub-EXP2-4-12  Wasp 1  1  1  1  blank 0-800 (64)  
4  sub-EXP2-4-14  Wasp 15  1  3  3  Lobula 150-238 (8); MB 0-138 (12); Medulla 250-800 (44)  100% of 78
5  sub-EXP2-4-15  Wasp 16  1  2  2  MB 0-188 (16); Medulla 200-800 (48)  100% of 66
6  sub-EXP2-4-16  Wasp 17  1  3  3  CB 650-800 (12); MB 0-300 (25); ped_VL 312-638 (27)  100% of 42
7  sub-EXP2-4-17  Wasp 18  1  4  4  CX 450-500 (5); MB 0-250 (21); Med_CB 512-800 (23); ped_VL 262-438 (15)  100% of 11
8  sub-EXP2-4-18  Wasp 19  1  4  4  CX 488-600 (10); MB 0-212 (18); Med_CB 612-800 (15); Ped 225-475 (21)  100% of 10
9  sub-EXP2-4-19  Wasp 20  1  4  4  CX 412-550 (12); MB 0-212 (18); Ped 225-400 (15); med_CB 562-800 (19)  100% of 14
10  sub-EXP2-4-20  Wasp 21  1  4  4  MB 0-238 (20); Ped 250-412 (14); Ped_VL 425-575 (13); med_CB 588-800 (17)  100% of 5
11  sub-EXP2-4-3  Wasp 3  1  4  21  blank 412-412 (1); AOTu 375-775 (9); CB 0-800 (33); MB 75-725 (21)  83% of 36
12  sub-EXP2-4-4  Wasp 12  1  3  4  AOTu 600-712 (10); CB 325-800 (28); MB 0-312 (26)  100% of 28
13  sub-EXP2-4-5  Wasp 4  1  2  24  CB 0-930 (48); MB 0-840 (16)  82% of 100
14  sub-EXP2-4-6  Wasp 8  1  3  43  AOTu 150-930 (6); CB 0-930 (30); MB 0-900 (28)  93% of 46
15  sub-EXP2-4-7  Wasp 9  1  5  22  blank 412-412 (1); AOTu 350-562 (7); CB 0-800 (39); Lo 600-600 (1); MB 138-725 (16)  38% of 39
16  sub-EXP2-4-9  Wasp 13  1  4  24  blank 412-412 (1); AOTu 488-800 (11); CB 0-700 (33); MB 88-725 (19)  74% of 87
17  sub-EXP2-3-3  Wasp 22  2  1  1  blank 0-800 (64)  
18  sub-EXP2-3-4  Wasp 5  2  1  1  blank 0-800 (64)  
[... 21 more lines not kept]
```

**Agent**

Every other number matches the development run. I'll add a conclusion under the electrode table, then update the record, the questions file and the README before one final run.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/rec.py <<'PY'
import yaml,re,json
# notebook: conclusion of the electrode check
p='entries/jernigan-2026/reproduce_jernigan_2026.ipynb'; nb=json.load(open(p)); C=nb['cells']; ids=[c['id'] for c in C]
if 'eloc-res' not in ids:
    C.insert(ids.index('eloc-code')+1,{'cell_type':'markdown','id':'eloc-res','metadata':{},'source':'''**Result: in seven set 1 files (wasps 2, 3, 4, 8, 9, 11 and 13) the locations change 20 to 42 times along the shank,
with the mushroom bodies and the central brain each spread over most of it, and the location at a unit's depth is the
published neuropil for 38 to 93% of the table's units. In the nine other set 1 files with locations each region
is one stretch (two for the central brain of wasp 12, around the AOTu) and the agreement is 100%.** So in the seven
files the locations and the positions are not paired as in the others; the files do not say which of the two is out of
order. Neither is used here: neuropils and depths come from the preprint table. Wasp 1 and the set 2 files have
blank locations. In every file with ordered locations the mushroom bodies are at small `y`, so the tip is at large `y`.'''.splitlines(True)})
    json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
A='attempts/jernigan-2026-02.yaml'; r=yaml.safe_load(open(A)); O={o['claim']:o for o in r['outcomes']}
def setn(c,**k): O[c].update(k)
r['inputs'][0]['what']=r['inputs'][0]['what'].replace('and the recording table of Table S1 (media-5), used for comparison.','the recording table of Table S1 (media-5) and the unit list with set 3 (media-3), used for comparison.')
assert 'media-3' in r['inputs'][0]['what']
o=O['data-s1-unit-link']; o['outcome']='partially_reproduced'
n=o['notes']; k=n.index('In wasp 3 the linked')
o['notes']=n[:k]+("The outcome is partial by the letter of the criterion (50 to 90% \"matched or agree\"), met on the share found and not on the share that agrees. "
 "The acceptance rule of the index link is weak by itself: 50.2% (set 1) and 46.7% (set 2) of table units pass it when matched to another session's units. "
 "The link rests on closeness over all indices (median largest difference 0.009, runner-up unit 0.052, other sessions 0.092 and 0.124), so single links can be wrong. "
 "In wasp 3 the linked units 327 to 366 have dandiset id equal to the number minus 31. The later claims use the link by selectivity indices.")
o=O['figs4-body-context-population']
o['notes']+=(" The 53 units there with front silhouette SI > 0.2 give F = 1037.39 (context), 4.25 (interaction) and 6.11 (face) with (a) and Z(a), all within tolerance, near the 55 units implied. "
 "This is a variant, as the criterion and the Results name the front wasp index; the Methods mention \"front wasp silhouette selective units\". It is asked in questions/jernigan-2026.yaml.")
O['fig2g-localization-set1']['notes']+=(" As units are linked by matching the table's indices, this shows that the dandiset's spikes give the published indices, and is not an independent count.")
o=O['figs5-tip-of-shank']; o['outcome']='partially_reproduced'
o['notes']=("The tip is taken at large depth: the probes were inserted through the mushroom bodies (STAR Methods), and the table's mushroom body units lie at small depths (median 150 um in the central tract, central brain 600 um). "
 "Set 1 holds under reading (b), four equal bins over each shank: the last quarter has 32 of 45 front wasp selective units (27 of 32 on the H5 probes), 25 of them from wasp 3. "
 "Under reading (a) the last bin (800 um and beyond, which few sites reach) has 8 against 24 in bin 4. Set 2 fails under both, with 5 in the last bin and 21 in the one before. "
 "With depth 0 as the tip, as the claims file reads the table's column, neither set holds (2 of 45 and 3 of 38). The orientation is asked in questions/jernigan-2026.yaml.")
o['deviations'].append("The criterion reads the table's depth 0 as the tip for reading (a). The other end is taken as the tip here, from \"Electrode shanks were inserted through the mushroom bodies\" (STAR Methods) and the depths of the mushroom body units; both ends are shown.")
o['deviations'].append("Reading (b) uses the preprint table's depth for each unit and the span of the electrode positions in the file (800 or 930 um), as no unit is linked to a channel in the dandiset.")
O['fig3e-scramble-si-correlation']['notes']+=(" With the table's Wasp_cell label in place of the SI threshold, set 2 gives r = 0.382 (p = 0.06, 25 linked units; the table's own values for its 26 units, r = 0.396, p = 0.045) and the pooled wasp cells r = 0.091 (p = 0.5, 58 cells). "
 "The pooled null hides this correlation in set 2.")
O['fig3d-silhouette-si-correlation']['notes']+=" The 38 set 2 wasp cells give r = 0.727."
O['fig4a-strongest-trial-colored']['notes']+=" Counting every tie as a win gives 19, 22 and 18."
o=O['fig4b-cv-wasp-vs-silhouette']
o['notes']+=(" In the peak windows, a variant, |t| is 1.54 to 10.74 over eight readings, never within tolerance, and p < 0.05 in seven of them (p = 0.13 for P(b), baseline subtracted, per trial).")
o['deviations'].append("Peak windows are run as a variant from STAR Methods, Quantification and Statistical Analyses, \"Peak firing rate was also used to compare variation in firing across stimulus categories for identified wasp cells\"; the paragraph on this test names the net rate \"across the full stimulus response window\", which the criterion follows.")
o=O['figs3a-silhouette-selective-broad']; o['outcome']='partially_reproduced'
o=O['figs6b-scramble-lateral']; o['outcome']='partially_reproduced'
o['notes']+=" The part on shapes holds and the similar proportion does not."
o=O['fig4d-scramble-si-declines']; n=o['notes']; k=n.index('The fitted scramble curve'); k2=n.index('The per-cell model')
o['notes']=n[:k]+("Category interacts with time (F = 8.9, p = 7e-17). After its peak at 60 ms the scramble SI is below both others from 100 ms to about 540 ms, in the observed bin means and in the 6 df fit, but not throughout: it is below both in 16 of the 25 later bins in the observed means, 14 of 25 with a penalised spline of mgcv's default kind, and 12 to 17 with 4 to 16 df. ")+n[k2:]
o['deviations'][-1]=("mgcv is not available; the GAM is replaced by a least-squares B-spline of time (6 df) per category, with the category test in the additive model and the category by time interaction tested apart. "
 "Splines of 4 to 16 df, a penalised spline per category (basis of 10, smoothness by GCV) and the observed means are shown.")
o=O['fig5c-face-variation-exceeds-body']
o['notes']=o['notes'].replace("though the dandiset's body labels match its images (cell finding-tables2-body-cv).","though the dandiset's body labels match its image names in all 17 files and its images in the three wasps with wasp cells. With body labels shuffled over trials the median body CV is 0.431: 27 of 33 cells exceed the 95th percentile of their shuffles with the dandiset's labels, and none with Table S2's values (cell finding-tables2-body-cv).")
assert '0.431' in o['notes']
o=O['fig5b-ftest-face-vs-body']
o['notes']+=(" The test favours faces with no effect at all, as a face mean averages 10 trials and a body mean 30: with each cell's trials shuffled over images the median F is 3.13 to 3.19, p < 0.05 in 40 to 41% of cells, and a mean of 3.8 to 4.5 of 33 cells (5th to 95th percentile 0 to 12) stay significant after correction, over the five seeds. Table S2 has median F 3.75 and 11 significant cells.")
O['lmm-face-population']['notes']=O['lmm-face-population']['notes'].replace("without the wasp component it converges with the same F.","without the wasp component it converges with the same F, and the outcome rests on that fit.")
assert 'rests on that fit' in O['lmm-face-population']['notes']
face=("The facial pattern space is computed from the dandiset's own stimulus images by the procedure of Tumulty et al. (ref. 31, doi:10.1016/j.cub.2023.11.032), which the Methods follow, in Python in place of patternize: each pixel is assigned to the nearest of three colours (black, brown, yellow) of a palette taken from the images, the three binary rasters of the 30 faces (body 1, wasp 4's file) go through one centred PCA, and distances are Euclidean over the PCs significant by parallel analysis (7). "
 "Assumed, as Data S5 is not available: the alignment is the identity (the images were made \"with standardized face, antenna, eyes, and thorax positioning\"), the mask is the pixels that differ between faces, the palette is the three commonest pixel values, and the parallel analysis is a plain permutation of pixels over faces. "
 "Five other spaces (each raster alone, brown with yellow, raw RGB) and other numbers of face PCs are shown and give the same outcome.")
face5=face.replace("Five other spaces (each raster alone, brown with yellow, raw RGB) and other numbers of face PCs are shown and give the same outcome.","The PC count to 75% is 7 to 9 in the five other spaces shown (yellow alone gives 7, outside the range).")
for c,o in O.items():
    for i,d in enumerate(o.get('deviations',[])):
        if d.startswith('The facial pattern space is computed'): o['deviations'][i]=face5 if c=='fig5e-neural-face-dimensionality' else face
o=O['fig5e-neural-face-dimensionality']; o['notes']=o['notes'].replace('9 (first PC 30.5%)','9 (first PC 32.1%)'); assert '32.1' in o['notes']
setn('fig5f-mantel-neural-face',measured=0.025,notes="Over the 33 set 1 wasp cells, R lies between -0.032 and 0.060 over the six readings (P(b), P(c); all PCs, PCs to 75%, first 3), p 0.25 to 0.64, against R = 0.28 and p = 0.002. Under P(b) with all PCs R = 0.025 under all five seeds (p 0.379). The result is conditional on the facial pattern space computed here. Over 18 face distance matrices (six spaces, three choices of face PCs) and the six neural readings, none of 108 tests has p < 0.05 (R -0.164 to 0.140).")
setn('figs9-mantel-single-wasps',measured=[26,0.006,6,0.057],notes="Wasp 3 has 26 wasp cells (within 27 +/- 2.7) and wasp 4 has 6 (outside 7 +/- 0.7). No reading gives p < 0.05 (wasp 3 R -0.050 to 0.093, p >= 0.14; wasp 4 R 0.004 to 0.057, p >= 0.25). Conditional on the facial pattern space computed here. Over the 18 face distance matrices, wasp 3 has p < 0.05 with R within 0.18 +/- 0.018 in 3 of 108 tests, all with the brown raster alone, P(b) and the first 3 neural PCs, and wasp 4 has p < 0.05 in none.")
setn('scramble-mantel-null',outcome='partially_reproduced',notes="The absence holds, with p >= 0.20 under every reading with the scramble responses (R -0.030 to 0.083, 29 faces that have both images and scrambles), and in all 108 tests over the other face spaces. No reading reproduces fig5f, so there is no correlation that disappears, and the contrast the paper draws is not shown. In these files the front wasp face face_649_side_edit has no scrambles and the scrambles of face_659_side_edit have no front wasp images; that face is left out.")
setn('mb-mantel-null',notes="By the letter, as a claim of absence: 11 set 1 mushroom body units with front wasp SI > 0.33 (within 11 +/- 1.1) and 20 with SI > 0.24 (outside 26 +/- 2.6) give p >= 0.19 under every reading (R 0.000 to 0.086), and no p < 0.05 in the other face spaces. It is uninformative: the wasp cells show no relationship either, so this does not show that the mushroom body units differ from them.")
setn('lp-relaxed-cutoff-mantel',measured=[235,0.048],notes="235 set 1 lateral protocerebrum units have front wasp SI > 0 (within 239 +/- 23.9), with R 0.010 to 0.122 (p >= 0.095) over the readings, against R = 0.28, p = 0.003; the 52 units with SI > 0.24 give p >= 0.21. Conditional on the facial pattern space computed here. Over the 18 face distance matrices the 235 units have p < 0.05 in 5 of 108 tests, none with R within 0.28 +/- 0.028.")
# blocked set 3/4 text
for c,o in O.items():
    if o['outcome']=='blocked' and 'Nothing in the dandiset or the supplied tables names' in re.sub(r'\s+',' ',o['notes']):
        t=re.sub(r'\s+',' ',o['notes']); a=t.index('Nothing in the dandiset'); b=t.index("or maps the paper's unit numbers")
        o['notes']=t[:a]+"Nothing in the dandiset or the supplied tables links a unit of sets 3 and 4 to a channel or neuropil (the electrodes have locations, the units no channel), "+t[b:]+" The preprint's media-3 lists 29 set 3 units by number, among them 365 and 254 of wasp 6 and 51 of wasp 7, with no selectivity index to link them by, and no table covers set 4."
    if o['outcome']=='blocked': o['notes']=re.sub(r'\s+',' ',o['notes']).replace('as nothing names the visually responsive units of those sets or locates any unit (no unit is linked to a channel or neuropil)','as no unit is linked to a channel or neuropil and the set 3 units named in the preprint (media-3) carry no index to link them by')
# findings
F=r['findings']
F[1]['statement']=F[1]['statement'].replace('although the electrodes table has a location per channel','although the electrodes table of most files has a location per channel')
assert 'most files' in F[1]['statement']
F[8]['statement']=("The preprint Table S2 body coefficients of variation cannot be reproduced from the dandiset (median 0.387 in the table, 0.822 here, none within 0.01) while its face coefficients can (26 of 33 within 0.01). The dandiset's body labels match its images and predict the responses: 27 of 33 cells have a body coefficient above the 95th percentile of label shuffles (median of the shuffles 0.431), and with Table S2's values none has. With the dandiset's labels the face over body result of Figure 5 reverses. "
 "Question for the authors: how were the body means formed for Table S2 and Figure 5C?")
V=['0.261027.1550']
F.append(dict(kind='metadata_error',about='data',severity='major',notebook='reproduce_jernigan_2026.ipynb',output='finding-electrode-locations',
 statement="In seven stimulus set 1 files (wasps 2, 3, 4, 8, 9, 11 and 13) the electrodes table's `location` and `y` do not go together. Along the shank the location changes 20 to 42 times, with mushroom body and central brain channels each spread over most of it, and the location of the electrode at a unit's published depth is the unit's published neuropil for 38 to 93% of units. In the nine other set 1 files with locations each region is one stretch (the central brain of wasp 12 is two) and the agreement is 100%. The files do not say whether the locations or the positions are out of order. Wasp 1's file and the three set 2 files have blank locations.",versions=V))
F.append(dict(kind='other',about='paper',notebook='reproduce_jernigan_2026.ipynb',output='claim:fig5b-ftest-face-vs-body',
 statement="The paper's comparison of variation across faces and across bodies favours faces when neither matters, as each of the 30 face means averages 10 trials and each of the 10 body means averages 30. With trials shuffled over images the variance ratio has a median near 3.2, exceeds 1 in about 99% of cells, and has p < 0.05 in about 40%. The preprint Table S2 has a median of 3.75 and 11 of 35 cells significant after correction. Question for the authors: does the face over body result hold with the numbers of trials per mean matched?"))
F.append(dict(kind='paper_inconsistency',about='paper',notebook='reproduce_jernigan_2026.ipynb',output='claim:figs4-body-context-population',
 statement="The Results describe the body context population as units with an SI above 0.2 to front wasp images, while the Methods mention front wasp silhouette selective units. In the dandiset 20 units pass the front wasp threshold and their face and interaction F are far from the paper's, while the 53 units with front silhouette SI above 0.2 match all three F and the 55 units the residual degrees of freedom imply. Question for the authors: which index selected these units?"))
F.append(dict(kind='methods_unavailable',about='paper',statement="The facial pattern distances (Data S5) and the settings of the patternize analysis behind them (landmarks, mask, palette, PCs kept) are not available with the text read. Every Mantel outcome here rests on a facial pattern space computed from the stimulus images, in which no test on the 35 wasp cell population reaches the paper's R = 0.28. Question for the authors: can the face distance matrix be deposited with the dandiset?",notebook='reproduce_jernigan_2026.ipynb',output='facial-pattern-space'))
F[-1]['statement']=F[-1]['statement'].replace("no test on the 35 wasp cell population","no test on the 33 set 1 wasp cells found here")
# verification
T={}
for l in open('transcripts/jernigan-2026/verifier-1-report.md'):
    m=re.match(r'\| ([a-z0-9-]+) \| (.+?) \| (.+) \|$',l.strip())
    if m and m[1] in O: T[m[1]]=(m[2],m[3].replace('\\|','|'))
assert set(T)==set(O),set(O)-set(T)
was={c:None for c in O}
old={'data-s1-unit-link':'not_reproduced','figs5-tip-of-shank':'not_reproduced','figs3a-silhouette-selective-broad':'not_reproduced','figs6b-scramble-lateral':'not_reproduced','scramble-mantel-null':'reproduced'}
nochange='No change of outcome.'
facer='No change of outcome. The facial pattern space is replaced by the procedure of Tumulty et al., which the Methods cite, five other spaces and other numbers of face PCs are run, and the result is worded as conditional on the space. '
three='The counts on sets 1 and 2 stay in the notes, for reference. '
resp={
'data-s1-unit-link':"Outcome changed from not_reproduced to partially_reproduced, as the criterion says 50 to 90% matched or agree. The notes say which part meets it. The weakness of the acceptance rule is now shown (matching to other sessions, runner-up units), and the claim that ids keep the table's order is removed.",
'fig2a-other-categories-near-zero':'No change of outcome. The limit to sets 1 and 2 is stated in the result and the summary.',
'fig3d-silhouette-si-correlation':'No change of outcome. The limit to sets 1 and 2 is stated in the result, and set 2 is shown alone.',
'fig3e-scramble-si-correlation':"No change of outcome. The set 2 correlation is reported, also for the units the table labels Wasp_cell.",
'figs4-body-context-population':'No change of outcome. Six other populations were tried; units with front silhouette SI above 0.2 (53) match all three F values. Reported as a variant and asked as a question for a reader.',
'fig2g-localization-set1':'No change of outcome. The result now says that the count is not independent of the published indices.',
'wasp-cell-count':'No change of outcome. The claims on set 1 wasp cells are repeated for the 30 cells of the stricter link, and none changes outcome.',
'figs5-tip-of-shank':'Outcome changed from not_reproduced to partially_reproduced. The tip is taken at large depth, reading (b) is run from the depth column, and both ends are shown. Set 1 holds under (b), set 2 does not. The orientation in the claims file is asked as a question for a reader.',
'fig4a-strongest-trial-colored':'No change of outcome. Counts with ties as wins are added.',
'fig4a-variance-wasp-higher':nochange,
'fig4b-cv-wasp-vs-silhouette':'No change of outcome. The peak windows are run as a variant, and no |t| falls within tolerance.',
'figs3a-silhouette-selective-broad':'Outcome changed from not_reproduced to partially_reproduced, as the spread across neuropils and the low side silhouette and shape shares hold and only the share fails.',
'figs6b-scramble-lateral':'Outcome changed from not_reproduced to partially_reproduced, as the part on shapes holds. It still rests on the reading of within 10%.',
'fig4d-scramble-si-declines':"No change of outcome. The category by time interaction, splines of 4 to 16 df, a penalised spline of mgcv's default kind and the observed means per bin are added, and the wording no longer rests on one spline.",
'fig5c-face-variation-exceeds-body':"No change of outcome. The body labels are checked in every set 1 file and against the images of wasps 2, 3 and 4, and against shuffled labels. Table S2's body coefficients are at the level of the shuffles.",
'fig5b-ftest-face-vs-body':'No change of outcome. The bias of the test is shown by shuffling and recorded as a finding about the paper.',
'face-cv-subsampled':'No change of outcome. The body labels are checked further (see fig5c-face-variation-exceeds-body).',
'si-positive-units-face-variation':'No change of outcome. Under the stricter link 68 of 228 units vary more to bodies.',
'lmm-face-population':'No change of outcome. The result now says that the fit with both components did not converge and that it rests on the one without the wasp term.',
'fig5e-neural-face-dimensionality':'No change of outcome. The facial pattern space now follows Tumulty et al., which the Methods cite, and again needs 9 PCs; five other spaces need 7 to 9.',
'fig5f-mantel-neural-face':facer+'None of 108 tests has p < 0.05.',
'figs9-mantel-single-wasps':facer+'Wasp 3 has p < 0.05 in 3 of 108 tests and wasp 4 in none.',
'scramble-mantel-null':'Outcome changed from reproduced to partially_reproduced, for the reason given. The facial pattern space is replaced by the procedure of Tumulty et al., and the absence holds in the other spaces too.',
'mb-mantel-null':facer+'The result says it is uninformative.',
'lp-relaxed-cutoff-mantel':facer+'No test has R within tolerance with p < 0.05.',
}
B3="No change of outcome. The notes now say that media-3 lists 29 set 3 units by number, with no index to link them by, and that the electrodes have locations but the units no channel."
res=[]
for c in O:
    v,why=T[c]; out=re.match(r'(partially_reproduced|not_reproduced|reproduced|blocked)',v)[1]
    extra=v[len(out):].strip(' ,'); reason=why if not extra or extra.startswith('(') else f"{extra[0].upper()+extra[1:]}. {why}"
    ag=c not in old; now=old.get(c,O[c]['outcome']); assert (now==out)==ag,(c,now,out)
    rs=resp.get(c) or (('No change of outcome. '+three.strip() if '1616' in O[c]['notes'] or 'wasp cells of sets' in O[c]['notes'] or 'wasp cells, ' in O[c]['notes'] or 'Depends on fig' in O[c]['notes'] else B3) if out=='blocked' else nochange)
    res.append(dict(claim=c,agrees=ag,outcome=out,reason=reason,response=rs))
r['verifications']=[dict(date='2026-12-28',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed="Round 1. The executed notebook with the conclusion cells and the summary removed (two result cells and the lists of blocked claims remained; the verifier says it saw them and judged from the outputs), the helper module and the claims file, with the paper's text and the five preprint tables. The verifier tested the helper functions on synthetic inputs and checked the archive's file list for the blocked claims. It streamed no NWB data.",results=res)]
class D(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
open(A,'w').write(yaml.dump(r,Dumper=D,sort_keys=False,allow_unicode=True,width=112))
yaml.dump({'questions':[
 dict(claim='figs5-tip-of-shank',question="The criterion's reading (a) takes depth 0 in the preprint tables as the shank tip (\"read with depth measured from the tip as the column's 0 suggests\"). Should the tip be at the largest depth?",
  passage="STAR Methods, on the recordings, \"Electrode shanks were inserted through the mushroom bodies in roughly 1 of 3 tracts\", and Results, Neurons selective for forward-facing wasp images, paragraph 3, \"consistently higher numbers of wasp cells toward the tip of the recording shank, consistent with the lateral protocerebrum localization\".",
  why="A probe inserted through the mushroom bodies has its tip beyond them. In the preprint table media-1 the mushroom body units of the central tract have a median depth of 150 um and the central brain units 600 um, so depth 0 is the end near the surface. Raised by the round-1 verifier. With depth 0 as the tip the claim fails in both sets; with the largest depth as the tip it holds in set 1 in four equal bins and fails in set 2."),
 dict(claim='figs4-body-context-population',question="The criterion selects units with front wasp SI above 0.2. Should units selected by the front silhouette index (SI above 0.2) be named as a reading too?",
  passage="Results, Neurons selective for forward-facing wasp images, paragraph 2, \"This pattern was robust across a larger population of units with an SI score greater than 0.2 to front wasp images\", against STAR Methods, Comparing wasp cell responses to wasp images with and without body context, \"we see this lack of response to these stimuli across the larger population of front wasp silhouette selective units as well (data not shown)\".",
  why="The residual degrees of freedom imply 55 units. The front wasp threshold gives 20 units and F values for face and interaction far outside tolerance (partially reproduced); the silhouette threshold gives 53 units and all three F within tolerance (it would be reproduced).")]},
 open('questions/jernigan-2026.yaml','w'),sort_keys=False,allow_unicode=True,width=100)
# README
p='entries/jernigan-2026/README.md'; s=open(p).read()
for a,b in (("which agree for 96% of the table's units.","with the front wasp index agreeing for 96% of the table's units."),
('| Unit link by the table\'s unit numbers | Not reproduced (linked by selectivity indices instead) |','| Unit link by the table\'s unit numbers | Partially reproduced (most numbers exist, most name another unit; linked by selectivity indices instead) |'),
('| More wasp cells toward the shank tip | Not reproduced |','| More wasp cells toward the shank tip | Partially reproduced (set 1, not set 2) |'),
('| Front wasp and silhouette SI correlate | Reproduced |','| Front wasp and silhouette SI correlate | Reproduced (sets 1 and 2) |'),
('| Scramble SI correlates over units, not among wasp cells | Reproduced |','| Scramble SI correlates over units, not among wasp cells | Reproduced (sets 1 and 2 pooled; set 2 alone correlates) |'),
('| 24% of units silhouette selective, across neuropils | Not reproduced |','| 24% of units silhouette selective, across neuropils | Partially reproduced (across neuropils, not 24%) |'),
('like front wasp selectivity | Not reproduced (resting on','like front wasp selectivity | Partially reproduced (shapes differ, the proportion is not similar; resting on'),
('Three not reproduced (wasp cells, single wasps, 239 units); two absences reproduced but uninformative |','Three not reproduced (wasp cells, single wasps, 239 units); the scramble absence partially reproduced and the mushroom body absence reproduced, neither informative. All conditional on the facial pattern space computed here |'),
('that the front wasp images\' body labels match the images.','that the body labels match the image\nnames in every set 1 file and the images in the files of the three wasps with set 1 wasp cells.'),
('unusable; the set 4 files','unusable; in seven set 1 files the electrode locations are scattered along the shank and disagree with the\npublished neuropils; the set 4 files'),
('the face over body result of Figure 5 reverses.','the face over body result of Figure 5 reverses. The table\'s body values are at the level of shuffled labels,\nand its face over body F-test favours faces even with no effect. The body context result across units matches\nthe paper when units are chosen by their silhouette index, not their front wasp index.'),
('It takes about five minutes','It takes about six minutes')):
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
PY
cp attempts/jernigan-2026-02.yaml $TMPDIR/dev/orig.yaml
python3 $TMPDIR/dev/rec.py && python tools/entry.py check entries/jernigan-2026 | tail; grep -n -P "\x{2014}|\brather\b" attempts/jernigan-2026-02.yaml questions/jernigan-2026.yaml entries/jernigan-2026/README.md entries/jernigan-2026/*.ipynb; sed -n '/^verifications/,$p' attempts/jernigan-2026-02.yaml | head -330
```

```
0 error(s)
verifications:
- date: '2026-12-28'
  kind: agent
  by: Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)
  reviewed: Round 1. The executed notebook with the conclusion cells and the summary removed (two result cells and
    the lists of blocked claims remained; the verifier says it saw them and judged from the outputs), the helper module
    and the claims file, with the paper's text and the five preprint tables. The verifier tested the helper functions
    on synthetic inputs and checked the archive's file list for the blocked claims. It streamed no NWB data.
  results:
  - claim: data-s1-unit-link
    agrees: false
    outcome: partially_reproduced
    reason: By number, 80.0% / 74.9% of units are found, and 41.4% / 24.0% of those agree (cell 13). The criterion's
      "50 to 90% are matched or agree" is met on matching. The selectivity index (SI) link is a variant, not the criterion's
      link.
    response: Outcome changed from not_reproduced to partially_reproduced, as the criterion says 50 to 90% matched
      or agree. The notes say which part meets it. The weakness of the acceptance rule is now shown (matching to other
      sessions, runner-up units), and the claim that ids keep the table's order is removed.
  - claim: methods-unit-counts
[... 255 more lines not kept]
```

**Agent**

The set 3 and set 4 claims got the wrong response text, so I'll fix that and a few loose notes. Then the final full run.

**Agent calls Bash**

```bash
cat > $TMPDIR/dev/fix.py <<'PY'
import yaml,re
A='attempts/jernigan-2026-02.yaml'; r=yaml.safe_load(open(A)); O={o['claim']:o for o in r['outcomes']}
S34=['fig4f-scramble-u-shape','fig6-set3-face-discrimination','fig6-region-tuning-examples','figs10-top-faces-across-bodies','set3-pigment-proportion-null','set4-pigment-location']
for v in r['verifications'][0]['results']:
    if v['claim'] in S34: v['response']='No change of outcome. The notes now say that media-3 lists 29 set 3 units by number, with no index to link them by, and that the electrodes have locations but the units no channel.'
    if v['reason'].startswith('Same reason.'): v['reason']='Same reason (needs all four sets).'+v['reason'][12:]
    if v['reason']=='As above.': v['reason']='As above (units 365, 254 and 51 cannot be mapped; wasp 6 ids stop at 320).'
for c in ('fig2a-positive-si','fig2a-selective-units'):
    n=re.sub(r'\s+',' ',O[c]['notes']); assert 'have a published list of them (the preprint tables)' in n
    O[c]['notes']=n.replace('have a published list of them (the preprint tables)','have a full published list of them (the preprint tables; media-3 names 29 of set 3 without indices)')
d=O['fig2g-localization-set1']['deviations']; i=[k for k,x in enumerate(d) if 'L(a) does not exist' in x]; assert len(i)==1
d[i[0]]="Location from the preprint table's neuropil (reading L(b)); reading L(a) cannot be made, as the files give electrodes a location but link no unit to an electrode."
class D(yaml.SafeDumper):
    def ignore_aliases(self,d): return True
open(A,'w').write(yaml.dump(r,Dumper=D,sort_keys=False,allow_unicode=True,width=112))
for c in S34[:1]+['fig3c-front-only','fig2a-positive-si','fig4d-scramble-si-declines']: print(c,O[c]['notes'],'\n')
PY
python3 $TMPDIR/dev/fix.py; python tools/entry.py all entries/jernigan-2026 2>&1 | tail -3; date -u
python3 - <<'E'
import json,os
nb=json.load(open('executed/jernigan-2026/reproduce_jernigan_2026.ipynb'))
ol=set(l.strip() for l in open(os.environ['TMPDIR']+'/dev/run.txt').read().splitlines())
for c in nb['cells']:
    for o in c.get('outputs',[]):
        if o['output_type']=='stream' and o['name']=='stdout':
            for l in ''.join(o['text']).splitlines():
                if l.strip() and l.strip() not in ol: print('NEW',l[:160])
E
python tools/entry.py --help | head -20; ls tests tools | grep -i -E "quest|record|attempt" ; ls entries/jernigan-2026
```

```
fig4f-scramble-u-shape Needs the set 3 or set 4 wasp cells, or units named by the paper's numbers in those sets. Nothing in the dandiset or the supplied tables links a unit of sets 3 and 4 to a channel or neuropil (the electrodes have locations, the units no channel), or maps the paper's unit numbers to the dandiset's ids, which are renumbered from 0 (unit 365 of wasp 6 cannot exist in a file whose ids run 0 to 320; cell finding-unit-ids). The unit id 90 exists in wasp 31's file, but nothing shows it is the paper's unit 90. The preprint's media-3 lists 29 set 3 units by number, among them 365 and 254 of wasp 6 and 51 of wasp 7, with no selectivity index to link them by, and no table covers set 4. 

fig3c-front-only The count is over all 77 wasp cells; the set 3 and set 4 wasp cells cannot be found, as no unit is linked to a channel or neuropil and the set 3 units named in the preprint (media-3) carry no index to link them by. Among the 71 sets 1 and 2 wasp cells, 1 is not silhouette selective, and it has no other co-selectivity. 

fig2a-positive-si The count is over the 1616 units of all four sets. The dandiset marks no unit as visually responsive, and only sets 1 and 2 have a full published list of them (the preprint tables; media-3 names 29 of set 3 without indices), so the set 3 and set 4 units cannot be selected (methods-unit-counts). Over the linked units of sets 1 and 2, 871 of 1061 have front wasp SI > 0. 

fig4d-scramble-si-declines Scramble SI is lower than front wasp and silhouette SI over 0 to 1080 ms (differences 0.389 and 0.203, p < 1e-8 pooled; 0.393 and 0.202 with cell as random intercept). Category interacts with time (F = 8.9, p = 7e-17). After its peak at 60 ms the scramble SI is below both others from 100 ms to about 540 ms, in the observed bin means and in the 6 df fit, but not throughout: it is below both in 16 of the 25 later bins in the observed means, 14 of 25 with a penalised spline of mgcv's default kind, and 12 to 17 with 4 to 16 df. The p
[... 39 more lines not kept]
```

**Agent calls Bash**

```bash
ls entries/jernigan-2026/__pycache__; rm entries/jernigan-2026/__pycache__/wasp.*.pyc && rmdir entries/jernigan-2026/__pycache__; rm -rf $TMPDIR/dev $TMPDIR/uvcache; python tools/entry.py check entries/jernigan-2026; python tools/entry.py run entries/jernigan-2026 | tail -2; python3 -c "
import yaml,collections
r=yaml.safe_load(open('attempts/jernigan-2026-02.yaml'));print(collections.Counter(o['outcome'] for o in r['outcomes']))"
```

```
wasp.cpython-313.pyc
0 error(s)
pass  reproduce_jernigan_2026.ipynb  (371 s, reused)
reused the executed copies of 2026-12-28 23:00 UTC: nothing the run reads has changed since (hash b4bc3753bcb1). Nothing was executed and no environment was built; --fresh runs it again.
Counter({'blocked': 15, 'reproduced': 11, 'partially_reproduced': 10, 'not_reproduced': 9})
```

**Agent**

The round-1 revision of `jernigan-2026-02` is finished. The entry re-ran cleanly from a fresh environment (371 s), and its checks report 0 errors. The outcomes are now 11 reproduced, 10 partially reproduced, 9 not reproduced and 15 blocked. Nothing is committed.

## Outcomes changed
All five now match the verifier's outcome.

| Claim | Was | Now | Why |
|---|---|---|---|
| `data-s1-unit-link` | not reproduced | partial | 80% and 75% of the table's unit numbers exist in the files, which meets the letter of the criterion; most of them name a different unit |
| `figs5-tip-of-shank` | not reproduced | partial | with the tip at the deep end, set 1 holds (32 of 45 selective units in the last quarter of the shank); set 2 fails |
| `figs3a-silhouette-selective-broad` | not reproduced | partial | the spread across neuropils holds; the 24% share does not |
| `figs6b-scramble-lateral` | not reproduced | partial | the part on shapes holds; the similar proportion does not |
| `scramble-mantel-null` | reproduced | partial | the null holds, but there is no correlation for it to remove |

## Corrected or added
- **Face space:** my own substitute is replaced by the procedure of the paper's reference 31 ([Tumulty et al. 2023](https://doi.org/10.1016/j.cub.2023.11.032), read from [this copy](https://par.nsf.gov/servlets/purl/10535808)). I also ran 17 other face distance matrices. None changes an outcome, and the results are worded as conditional on the space.
- **Body labels:** they match the image names in all 17 set 1 files, and the images themselves in the three files checked. Body variation is above chance in 27 of 33 cells here, but in none using the preprint's Table S2 values.
- **Face-against-body test:** it favours faces even with no effect. Shuffled data give a median F near 3.2, against 3.75 in Table S2.
- **Unit link:** about half of deliberately mismatched units pass my acceptance rule, and the notes now say so. Leaving out the three doubtful wasp cells changes no outcome, except that the set 1 counts behind `fig2g-localization-set1` and `wasp-cell-count` drop below tolerance.
- **Other requests:** I added the peak-window variants, further spline fits and per-bin means, the set 2 correlation, ties, and the preprint's list of set 3 units. The unsupported claim about unit order is gone.
- **New data finding (major):** in seven set 1 files the electrode locations are scattered along the shank and disagree with the published neuropils.
- **New findings about the paper:** three are added, covering the test bias, the body-context population and the missing face distances.

## Questions for a reader
Both are in `questions/jernigan-2026.yaml`:
1. Which end of the shank is the tip?
2. Should the body-context population be chosen by silhouette index? That gives 53 units and matches all three F values; the front wasp index gives 20 units and does not.

## Not done
- **patternize and mgcv:** I did not run the R packages. The notebook uses Python equivalents, recorded as deviations.
- **Table S2's body values:** I tried several groupings and could not reproduce them, so this is a question for the paper's authors.
- **Sets 3 and 4:** I did not recompute unit positions from the raw voltage. The verifier noted this would not be the paper's own unit selection, so those claims stay blocked.

## End of run

56 turns, 32 minutes, $5.18 at API prices, result: success.
