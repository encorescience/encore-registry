# neyhart-2026 · claims · run 49051631099

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md | head -50; ls paper/ claims/ | head -50
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 1,200p docs/protocol.md; ls -la paper/
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml | head -150; cat papers/datasets/neyhart-2026.yaml; grep -n neyhart papers/keys.yaml
```

```
# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
# from its Results, figure legends and STAR Methods. The version of record is not open access.
#
# When these criteria were written, the author had seen the data check only: the file list,
# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
# the extent of positions. No claim's analysis had been run. The author had also read the
# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
# which include per-stimulus median speeds and angular velocities and its statistics.
#
# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
# use outside data and depend on that claim.
#
# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 140 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.03.29.715097.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
t=open('paper/10.64898-2026.03.29.715097.txt').read()
i=t.find('Figure 1',60000)
import re
for k in ['Figure 1.','Fig. 1','Data availability','Code availability','github','Data Availability','dandi','DANDI']:
    print(k,[m.start() for m in re.finditer(re.escape(k),t)][:10])
print(len(t))
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
t=open('paper/10.64898-2026.03.29.715097.txt').read()
print(t[74000:])
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
t=open('paper/10.64898-2026.03.29.715097.txt').read()
print(t[52700:74000])
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -o -i ".\{100\}\(available\|repository\|code \).\{100\}" paper/*.txt | head; curl -s https://api.dandiarchive.org/api/dandisets/001865/ | python3 -c "import json,sys;d=json.load(sys.stdin);print(json.dumps(d,indent=1)[:1500])"; curl -s "https://api.dandiarchive.org/api/dandisets/001865/versions/draft/" | python3 -c "import json,sys;d=json.load(sys.stdin);print(d.get('name'));print(d.get('description'));print(d.get('relatedResource'));print(d.get('assetsSummary'))"
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.03.29.715097.supp-NIHPP2026.03.29.715097v2-supplement-1.pdf",
 "pages": "3"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import fitz
d=fitz.open('paper/10.64898-2026.03.29.715097.supp-NIHPP2026.03.29.715097v2-supplement-1.pdf')
for i in [2,5]:
    p=d[i]; pix=p.get_pixmap(dpi=110); pix.save('$TMPDIR/s%d.png'%(i+1))
print('ok')
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip install -q --target $TMPDIR/py pymupdf 2>&1 | tail -2; PYTHONPATH=$TMPDIR/py python3 -c "
import fitz,os
d=fitz.open('paper/10.64898-2026.03.29.715097.supp-NIHPP2026.03.29.715097v2-supplement-1.pdf')
for i in [2]:
    d[i].get_pixmap(dpi=130).save(os.environ['TMPDIR']+'/s%d.png'%(i+1))
print('ok', os.environ['TMPDIR'])
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s3.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 1,80p tools/claims_check.py; ls schemas 2>/dev/null; ls docs
```

```
"""Check a claims file against the full text of its paper.

    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]

Validates the file against schemas/claims.schema.json, checks every quote word for word
(fragments split on "...", found in order) and looks for every recorded p-value and
confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
files (a paper and its supplement) are searched together. A value printed in a form the
checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
confirmed by reading. Exits non-zero on any problem.
"""

from __future__ import annotations

import html
import re
import sys
import unicodedata
from pathlib import Path

[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s,indent=1)[:6000])"
```

```
{
 "$schema": "https://json-schema.org/draft/2020-12/schema",
 "title": "Claims proposed for one target (a dataset and one of its papers)",
 "description": "Draft. To be revised after the pilot.",
 "type": "object",
 "additionalProperties": false,
 "required": [
  "schema_version",
  "paper",
  "claims"
 ],
 "properties": {
  "schema_version": {
   "const": 2
  },
  "dataset": {
   "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
   "type": "object",
   "additionalProperties": false,
   "required": [
[... 181 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['\$defs'],indent=1)); print(json.dumps(s['properties'].get('checks'),indent=1)[:1500])"; head -30 claims/allen-2026.yaml
```

```
{
 "expected": {
  "type": "object",
  "additionalProperties": false,
  "required": [
   "quantity",
   "value"
  ],
  "properties": {
   "quantity": {
    "type": "string"
   },
   "value": {
    "type": "number"
   },
   "tolerance": {
    "type": "number",
    "minimum": 0
   },
   "unit": {
[... 153 more lines not kept]
```

**Agent calls Bash**

```bash
PYTHONPATH=$TMPDIR/py python3 -W ignore -c "
import pymupdf,os
d=pymupdf.open('paper/10.64898-2026.03.29.715097.supp-NIHPP2026.03.29.715097v2-supplement-1.pdf')
for i in [5]:
    d[i].get_pixmap(dpi=130,clip=pymupdf.Rect(0,0,612,560)).save(os.environ['TMPDIR']+'/s%d.png'%(i+1))
"; sed -n '/"then"/,$p' schemas/claims.schema.json | head -30
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s6.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 -c "
import json;s=json.load(open('schemas/claims.schema.json'));print(json.dumps(s['properties']['claims']['items']['allOf'][2:],indent=1))"; grep -l "data: elsewhere" claims/*.yaml | head -3
```

```
[
 {
  "if": {
   "properties": {
    "data": {
     "const": "elsewhere"
    }
   },
   "required": [
    "data"
   ]
  },
  "then": {
   "required": [
    "where"
   ]
  }
 }
]
claims/adams-2017.yaml
[... 2 more lines not kept]
```

**Agent**

Full text, Methods, legends and the supplement are all present; the paper links no code. Writing the claims file now.

**Agent calls Write**

```json
{
 "file_path": "claims/neyhart-2026.yaml",
 "content": "# Claims for Neyhart, Munn, Zhou, Yang, Feng, Li, Shine and Reimer (2026), \"Inferring norepinephrine\n# dynamics from partial observations reveals the temporal structure of elevations during arousal\",\n# bioRxiv preprint doi:10.64898/2026.03.29.715097, on DANDI:001865.\n# Written by an agent (model \"claude-opus-5-5\", Claude Code, runner \"GitHub Actions\"), 2026-12-13,\n# protocol pilot-20 as stated in docs/protocol.md.\n#\n# Text read: the preprint, version 2 (posted April 20, 2026), as the PubMed Central text of\n# PMC13060068.2 (main text, Methods, figure legends of Figures 1 to 5), and the one supplement PDF\n# (NIHPP2026.03.29.715097v2-supplement-1.pdf, Supplemental Figures 1 to 6 with legends). The\n# main-text PDF is not under paper/, so values \"noted in plot\" in Figures 2B, 2C, 3B and 5B could not\n# be read; those of 3B and 5B are given in the Results. Supplement pages 3 and 6 were opened to read\n# the quartile edges of Supplemental Figure 3 and the medians printed in Supplemental Figure 6.\n#\n# Code read: none. The paper links no code repository and has no data or code availability statement.\n# Its Methods point to Neyhart et al. 2024 (Cell Reports 43:114808, reference 23) for the full details\n# of locomotion and pupil processing, motion correction and deconvolution.\n#\n# The dataset. DANDI:001865 has the paper's title. Its description: simultaneous in vivo imaging of NE\n# sensors (GRAB-NE and rNE) and an inert reporter (NE-mut) in cortex during spontaneous changes of\n# behavioral state in awake mice, with axon activity, pupil size, locomotion speed, and NE-mut and\n# GRAB-NE traces predicted by the LSTM models. It does not mention the aged cohort, GRAB-ACh, GFP or\n# mApple; whether it holds those recordings is the author's to find.\n#\n# Data the paper used (Methods). 49 mice aged 2 to 20 months (27 male, 22 female), head-fixed on a\n# cylindrical treadmill (optical encoder), pupil filmed at 20 fps and tracked with DeepLabCut (pupil\n# radius in mm). Two-photon imaging (ThorLabs resonant), most scans at about 30 fps (268 scans), 33\n# at 5.7 to 58.3 fps. Cohorts:\n# - Dual-channel rNE + NE-mut: windows over VIS (n=2), SS/VIS (n=2) or MO (n=3) mice. Figure 2A gives\n#   VIS 3 mice, SS 2 and MO 3; Figure 1D gives 6 animals. Excitation 1020 to 1055 nm.\n# - Dual-channel GRAB-NE + mApple: one mouse each over VIS, SS and MO (Supplemental Figure 1E).\n# - Dual-field GRAB-NE and NE-mut in separate regions of one window: 2 mice, VIS (Supplemental Fig 1F).\n# - Single-channel (\"legacy\") GRAB-NE over VIS: 16 mice; GFP only: 1 mouse. Excitation 920 nm.\n# - Axon + rNE: DBH-Cre mice with jGCaMP8s in LC axons and rNE0.5 (n=3, VIS) or rNE1.0 (n=4, SS/MO).\n# - Aged cohort: 13 mice, rNE1.0 and GRAB-ACh in separate regions over SS/MO (12 and 20 months).\n# Measured variables: FOV-mask mean fluorescence per channel, 10 intensity-bin traces, treadmill\n# speed, pupil radius. Event counts the legends give are quoted in each claim.\n#\n# Methods shared by the claims (all from the Methods unless stated).\n# - Preprocessing of every trace: discard the first 20 s, detrend with a 4th-order polynomial,\n#   low-pass filter at 1 Hz, convert to dF/F with a rolling 5th-percentile baseline over a 20-minute\n#   non-causal window. Scan exclusions: negative baseline; range over 5th-percentile baseline above 5;\n#   dual-channel scans whose two channels show substantially similar deflections; jumps of at least\n#   20 times the average derivative. Open: the filter type and order (a standard zero-phase\n#   Butterworth is a choice that should not change outcomes), and how \"substantially similar\" is\n#   judged (if the dataset's traces are already screened, the screening stands).\n# - Runs: speed of at least 1 cm/s sustained for at least 1 s. Dilations: periods of increasing pupil\n#   radius lasting over 1 s with average speed over 0.02 mm/s. \"Outside of running\" (quiescence) is\n#   open: (a) dilation onsets not inside a run; (b) also excluding the 5 s before onset and 15 s after\n#   offset that the correction's quiescent periods exclude.\n# - Peri-event traces: baselined to the mean of the full pre-event window; axon peri-run traces to the\n#   first 3 s of the 5 s pre-onset window; peri-offset traces to the pre-onset period of the same run.\n#   Averages are means over events with SEM. The run pre-onset window is 5 s (Methods, axon traces).\n#   Open: the post-event windows and the dilation pre-event window, as the main figures' axes could\n#   not be read. Readings, from the axes of Supplemental Figure 6C and 6D, the only ones readable:\n#   about 5 s before to 10 s after run onset, 0 to 20 s after run offset, and 2 s before to 2 s after\n#   dilation onset.\n# - Hemodynamic correction (two-channel, or with predicted NE-mut): beta from a linear regression of\n#   the control on the sensor over quiescent frames (running excluded with a 5 s pre-onset and 15 s\n#   post-offset buffer); the control is shifted by the mean quiescent offset between the two;\n#   F_corrected = F_sensor - beta * F_control_aligned; then shifted by the median of quiescent sensor\n#   frames and low-pass filtered. Open: the regression direction, (a) sensor regressed on control\n#   (beta scales the control, the reading Figure 1C and the Discussion support) or (b) control\n#   regressed on sensor as the Methods sentence can also be read; and the final filter cutoff\n#   (reading: 1 Hz, as in preprocessing).\n#\n# Not claimed: Figure 1A to 1C and 4A (schematics and an example), and Figure 4B (example traces of\n# one recording, not identified). Supplemental Figure 1F (two-field correction) is described only as a\n# method the authors set aside, with no measure.\nschema_version: 2\npaper: doi:10.64898/2026.03.29.715097\nclaims:\n- id: supp1a-uncorrected-run-dip\n  statement: In uncorrected GRAB-NE recordings in visual cortex, fluorescence decreases at run onset\n    and increases at run offset, opposite to the expected NE increase.\n  source: Results, Validation of two-channel correction method, paragraph 1; Supplemental Figure 1A\n  quote: \"we instead observed a decrease in fluorescence, followed by an increase at run offset\"\n  criterion: Single-channel GRAB-NE scans, preprocessed and baselined as in the header; mean\n    run onset- and offset-triggered traces over runs. Reproduced when the mean trace after run onset\n    falls below the pre-onset baseline and the mean trace after run offset rises. The paper reports no\n    test and judges the mean trace with its SEM shading; the dip and rise are counted when the SEM band\n    is clear of the baseline. The paper's count (n=1,414 runs from 120 ROIs and 18 mice) is reported\n    for comparison and does not decide the outcome.\n- id: supp1a-uncorrected-dilation\n  statement: Aligned to spontaneous dilations during quiescence, uncorrected GRAB-NE shows a small\n    increase followed by a larger decrease.\n  source: Results, Validation of two-channel correction method, paragraph 1; Supplemental Figure 1A,\n    right\n  quote: \"We observed a small increase, then larger decrease in NE levels proceeding pupil dilation\"\n  criterion: Single-channel GRAB-NE scans; mean dilation-triggered trace over dilation onsets outside\n    running (both readings of the header). Reproduced when, after dilation onset, the mean trace first\n    rises above baseline and then falls below it by a larger magnitude than the rise. The paper's count\n    (n=18,382 dilations from 101 ROIs) is reported for comparison.\n- id: supp1b-artifact-depth\n  statement: In five simultaneous GRAB-NE planes 100 um apart, the run-aligned artifact is stronger at\n    deeper planes.\n  source: Results, Validation of two-channel correction method, paragraph 1; Supplemental Figure 1B\n  quote: \"Aligning to run onset and run offset (n=44 run periods) reveals a stronger artifact at deeper\n    depths\"\n  criterion: The multi-plane GRAB-NE recording(s); for each plane the mean run onset-triggered trace,\n    and the size of the post-onset dip as the minimum below baseline in the post-onset window. The\n    paper does not say how \"stronger\" is measured or whether it must hold at every step. Readings\n    (a) the dip grows monotonically with depth across the five planes; (b) the deepest plane's dip\n    is larger than the shallowest. Reproduced under (a); partially reproduced under (b) only.\n- id: supp1c-static-fluorophores\n  statement: Static fluorophores (GFP, mApple, NE-mut) imaged under the same conditions show similar\n    run- and dilation-aligned fluorescence changes, so these changes are hemodynamic.\n  source: Results, Validation of two-channel correction method, paragraph 2; Supplemental Figure 1C\n  quote: \"All three reporters exhibited qualitatively similar fluorescence changes at run onset and\n    dilation, confirming that these dynamics were hemodynamic in origin\"\n  criterion: For each control indicator, mean run onset- and offset-triggered and dilation-triggered\n    traces. Reproduced when each indicator shows a decrease after run onset and a rise after offset,\n    as GRAB-NE does in supp1a-uncorrected-run-dip. The paper's counts (runs, mApple 108, NE-mut 418,\n    GFP 15; dilations, mApple 1,517, NE-mut 6,267, GFP 801) are reported for comparison. An indicator\n    the dataset does not hold is reported as missing.\n- id: supp1c-artifact-wavelength\n  statement: The artifact is larger in GFP and NE-mut, which share a fluorophore, than in mApple.\n  source: Results, Validation of two-channel correction method, paragraph 2; Supplemental Figure 1C\n  quote: \"the artifact was more pronounced in GFP and NE-mut, which share the same fluorophore, than in\n    mApple\"\n  criterion: The size of the post-onset dip (minimum of the mean run onset-triggered trace below\n    baseline) and of the dilation-triggered deflection per indicator. Reproduced when the dip in GFP\n    and in NE-mut each exceeds that in mApple. No test is reported.\n- id: supp1d-ach-artifact-small\n  statement: With ACh indicators under the same conditions the hemodynamic artifact is small relative\n    to the biological signal, and run-aligned elevations are visible without correction.\n  source: Results, Validation of two-channel correction method, paragraph 2; Supplemental Figure 1D\n  quote: \"recordings with genetically encoded acetylcholine (ACh) indicators under the same conditions\n    reveal a hemodynamic artifact that is small relative to the biological signal\"\n  data: elsewhere\n  where: Neyhart et al. 2024, Cell Reports 43:114808 (doi:10.1016/j.celrep.2024.114808), reference 23;\n    the legend says the panel is reproduced from it. The paper gives no archive identifier.\n  criterion: Uncorrected rACh or GRAB-ACh run onset-triggered mean traces rise above the pre-onset\n    baseline, and the ACh-mut deflection is smaller in magnitude than that rise.\n- id: supp1e-mapple-undercorrection\n  statement: Using mApple as the inert reporter with GRAB-NE undercorrects the NE signal, because mApple\n    is less sensitive to the artifact.\n  source: Results, Validation of two-channel correction method, paragraph 3; Supplemental Figure 1E\n  quote: \"mApple's reduced sensitivity to the hemodynamic artifact resulted in systematic undercorrection\n    of the NE signal\"\n  criterion: GRAB-NE + mApple scans, corrected as in the header with mApple as the control. The paper\n    does not state a measure of undercorrection. Readings (a) the corrected GRAB-NE run onset-triggered\n    mean still dips below baseline after onset; (b) the run-onset dip in mApple is smaller in magnitude\n    than in GRAB-NE in the same scans. Reproduced when both hold. The paper's count (n=141 run periods\n    from 14 ROIs) is reported for comparison.\n- id: fig1d-corrected-run\n  statement: After two-channel correction with NE-mut, corrected NE increases at run onset and returns\n    to baseline after run offset, while uncorrected rNE and NE-mut show locomotion-locked transients.\n  source: Results, Validation of two-channel correction method, paragraph 4; Figure 1D\n  quote: \"Following correction, the expected increase in NE activity at run onset and return to baseline\n    at run offset were recovered\"\n  criterion: rNE + NE-mut scans from VIS, SS and MO, corrected as in the header (both readings of the\n    regression direction). Mean run onset- and offset-triggered corrected NE, rNE and NE-mut. Reproduced\n    when the corrected NE mean rises above the pre-onset baseline after onset (SEM band clear of\n    baseline) and after offset falls back to within the SEM band of the pre-onset baseline by the end\n    of the post-offset window, and the NE-mut mean shows a run-locked deflection. The paper's count\n    (n=422 bouts, 31 ROIs, 6 animals) is reported for comparison.\n- id: fig1e-corrected-dilation\n  statement: Corrected NE increases with pupil dilation outside running.\n  source: Results, Validation of two-channel correction method, paragraph 4; Figure 1E\n  quote: \"as was the anticipated increase in NE during pupil dilation\"\n  criterion: The same scans; mean dilation-triggered corrected NE over dilations outside running (both\n    readings of the header). Reproduced when the corrected NE mean rises above the pre-dilation\n    baseline after dilation onset, SEM band clear of baseline. The paper's count (n=3,787 dilations, 27\n    ROIs, 5 animals) is reported for comparison.\n- id: fig2a-regions\n  statement: In VIS, SS and MO each, corrected NE increases at run onset and returns to baseline after\n    run offset.\n  source: Results, Applying two-channel correction to characterize behaviorally-linked NE dynamics,\n    paragraph 1; Figure 2A\n  quote: \"In all three regions, the corrected NE signal showed the expected increase at run onset and\n    return to baseline following run offset\"\n  depends_on:\n  - fig1d-corrected-run\n  criterion: The test of fig1d-corrected-run applied to each region separately. Reproduced when it holds\n    in all three; partially reproduced in two. The paper's counts (VIS 115 runs, 8 ROIs, 3 mice; SS\n    144, 10, 2; MO 165, 13, 3) are reported for comparison.\n- id: fig2b-run-duration-scaling\n  statement: Peak corrected NE grows with run duration across quartiles; all pairwise quartile\n    comparisons are significant except Q3 against Q4.\n  source: Results, Applying two-channel correction to characterize behaviorally-linked NE dynamics,\n    paragraph 2; Figure 2B legend\n  quote: \"longer runs were accompanied by progressively larger peak NE responses\"\n  statistics:\n  - about: Q1 against Q2\n    test: Mann-Whitney (Results) or Kruskal-Wallis (legend), pairwise\n    p: 2.2e-6\n    corrected: Bonferroni\n    n: 105 to 106 runs per quartile\n  - about: Q1 against Q3\n    test: Mann-Whitney (Results) or Kruskal-Wallis (legend), pairwise\n    p: 1.9e-14\n    corrected: Bonferroni\n  - about: Q1 against Q4\n    test: Mann-Whitney (Results) or Kruskal-Wallis (legend), pairwise\n    p: 6.3e-18\n    corrected: Bonferroni\n  - about: Q2 against Q3\n    test: Mann-Whitney (Results) or Kruskal-Wallis (legend), pairwise\n    p: 0.003\n    corrected: Bonferroni\n  - about: Q2 against Q4\n    test: Mann-Whitney (Results) or Kruskal-Wallis (legend), pairwise\n    p: 4.8e-6\n    corrected: Bonferroni\n  - about: Q3 against Q4\n    test: Mann-Whitney (Results) or Kruskal-Wallis (legend), pairwise\n    p: 0.694\n    corrected: Bonferroni\n  depends_on:\n  - fig1d-corrected-run\n  criterion: All corrected rNE runs from all regions pooled, split into duration quartiles (the paper's\n    edges are 5.42, 10.53 and 16.51 s, Supplemental Figure 3A; quartiles are recomputed from the runs\n    found and the edges compared). Peak NE dF/F per run on the baselined run onset-triggered trace.\n    Open, the peak window. Readings (a) from onset to run offset; (b) over the post-onset window of the\n    header. The test is named two ways. Readings (c) two-sided Mann-Whitney U per pair (Results); (d)\n    Kruskal-Wallis on each pair (legend); with Bonferroni over 6 pairs. Whether the printed p-values\n    are already multiplied is open; readings (e) corrected p below 0.05; (f) uncorrected p below\n    0.05/6. Reproduced when median peaks rise from Q1 to Q4 (Q4 not below Q3 required only within\n    noise, as Q3 against Q4 is not significant) and the five pairs other than Q3 against Q4 are\n    significant while Q3 against Q4 is not. Partially reproduced when the medians rise and at least\n    four of the five pairs are significant. Median values per quartile are noted only in the figure,\n    which could not be read; they are reported.\n- id: supp2a-scaling-in-uncorrected\n  statement: The run-duration scaling of peak NE is present in uncorrected rNE, and NE-mut shows a\n    different, non-progressive structure (an initial dip, then different baseline levels by quartile).\n  source: Results, Applying two-channel correction to characterize behaviorally-linked NE dynamics,\n    paragraph 2; Supplemental Figure 2A\n  quote: \"this scaling was present in the uncorrected rNE signal and did not appear to be driven by\n    hemodynamics\"\n  depends_on:\n  - fig2b-run-duration-scaling\n  criterion: The quartiles and peak measure of fig2b-run-duration-scaling, applied to uncorrected rNE\n    and to NE-mut. Reproduced when uncorrected rNE median peaks rise from Q1 to Q4, and NE-mut median\n    peaks do not rise progressively across quartiles (Q1 to Q4 not monotonic, or the Q1 against Q4\n    pair not significant under the fig2b test). The paper shows only sorted heat maps and reports no\n    test here.\n- id: fig2c-dilation-scaling\n  statement: Peak corrected NE grows with pupil dilation amplitude across quartiles, with all pairwise\n    quartile comparisons significant except Q1 against Q2 and Q2 against Q3.\n  source: Results, Applying two-channel correction to characterize behaviorally-linked NE dynamics,\n    paragraph 3; Figure 2C legend\n  quote: \"stratifying dilations by amplitude revealed that larger dilations were accompanied by larger\n    peak NE responses ( Figure 2C ), with all quartile pairs significantly different except Q1 vs Q2\n    and Q2 vs Q3\"\n  statistics:\n  - about: Q1 against Q2\n    test: Mann-Whitney (Results, Figure 2B) or Kruskal-Wallis (legend), pairwise\n    p: 0.062\n    corrected: Bonferroni\n    n: 946 to 947 dilations per quartile\n  - about: Q1 against Q3\n    test: Mann-Whitney (Results, Figure 2B) or Kruskal-Wallis (legend), pairwise\n    p: 1.1e-6\n    corrected: Bonferroni\n  - about: Q1 against Q4\n    test: Mann-Whitney (Results, Figure 2B) or Kruskal-Wallis (legend), pairwise\n    p: 7.0e-25\n    corrected: Bonferroni\n  - about: Q2 against Q3\n    test: Mann-Whitney (Results, Figure 2B) or Kruskal-Wallis (legend), pairwise\n    p: 0.062\n    corrected: Bonferroni\n  - about: Q2 against Q4\n    test: Mann-Whitney (Results, Figure 2B) or Kruskal-Wallis (legend), pairwise\n    p: 2.0e-14\n    corrected: Bonferroni\n  - about: Q3 against Q4\n    test: Mann-Whitney (Results, Figure 2B) or Kruskal-Wallis (legend), pairwise\n    p: 2.2e-7\n    corrected: Bonferroni\n  depends_on:\n  - fig1e-corrected-dilation\n  criterion: All dilations outside running from the corrected rNE scans, pooled over regions, split into\n    quartiles of dilation magnitude (the paper's edges are 20.11, 29.19 and 44.95 um, Supplemental\n    Figure 3B). Open, the magnitude measure; readings (a) the rise in pupil radius over the dilation\n    period, (b) in diameter; the paper's unit (delta um) is compared to the edges found. Peak NE dF/F\n    per dilation on the baselined dilation-triggered trace, with peak window readings (c) the dilation\n    period, (d) the post-onset window of the header. The tests and the reading of the printed p-values\n    are as in fig2b-run-duration-scaling. The legend says all pairs are significant \"except Q1 vs Q2\"\n    but prints p=0.062 for Q2 against Q3 as well; the Results sentence, which names both, is followed.\n    Reproduced when median peaks rise from Q1 to Q4, Q1-Q3, Q1-Q4, Q2-Q4 and Q3-Q4 are significant and\n    Q1-Q2 and Q2-Q3 are not. Partially reproduced when the medians rise and Q1-Q4, Q2-Q4 and Q3-Q4\n    are significant.\n- id: supp2b-nemut-no-dilation-scaling\n  statement: NE-mut shows no scaling with pupil dilation amplitude.\n  source: Results, Applying two-channel correction to characterize behaviorally-linked NE dynamics,\n    paragraph 3; Supplemental Figure 2B\n  quote: \"NE-mut showed no scaling with pupil dilation amplitude\"\n  depends_on:\n  - fig2c-dilation-scaling\n  criterion: A claim of absence. The paper reports no test on NE-mut; the test it uses for the same\n    measure on NE is the pairwise test of fig2c-dilation-scaling (Bonferroni over 6 pairs), applied\n    here to NE-mut peak dF/F by the same dilation quartiles. Reproduced when the Q1 against Q4 pair is\n    not significant and median peaks do not rise monotonically; not reproduced when Q1 against Q4 is\n    significant with medians rising. The median per quartile and all six p-values are reported.\n- id: fig2d-sustained-after-offset\n  statement: Longer runs produce more sustained corrected NE elevations after run offset.\n  source: Results, Applying two-channel correction to characterize behaviorally-linked NE dynamics,\n    paragraph 4; Figure 2D\n  quote: \"NE responses scaled with run duration not only in peak magnitude but also in their post-offset\n    time course, with longer runs producing more sustained NE elevations\"\n  depends_on:\n  - fig1d-corrected-run\n  criterion: Mean run offset-triggered corrected NE by run-duration quartile (the paper's edges 6.01,\n    10.67 and 16.42 s, Supplemental Figure 3C; n=56 to 57 runs per bin, so a subset of the 422 runs).\n    Open, which runs; readings (a) runs without running in the post-offset window, as in Figure 4D;\n    (b) all runs with an offset inside the recording. The paper gives no measure of \"sustained\".\n    Readings (c) mean dF/F over the post-offset window of the header; (d) time for the mean trace to\n    fall to half its value at offset. Reproduced when the measure rises from Q1 to Q4 (Q4 highest, Q1\n    lowest) under the readings; no test is reported.\n- id: fig3b-hemodynamic-model-performance\n  statement: An LSTM predicting NE-mut from rNE, intensity-binned rNE and behavior reaches a median\n    correlation of 0.69 on training and 0.65 on held-out data, against 0.55 and 0.53 for the rNE-only\n    model; the binned model shows 0.62 and 0.61; RMSE is 0.02 to 0.03 dF/F on training and 0.02 to 0.04\n    on held-out data.\n  source: Results, Development and validation of an LSTM-based hemodynamic prediction model, paragraph\n    2; Figure 3B\n  quote: \"The full model incorporating all inputs (rNE + binned NE + behavior) performed best, achieving\n    a median training correlation of 0.69 and a median held-out correlation of 0.65, compared to 0.55\n    and 0.53, respectively, for the NE-only baseline model\"\n  expected:\n  - quantity: full model, median training Pearson r\n    value: 0.69\n    tolerance: 0.069\n  - quantity: full model, median held-out Pearson r\n    value: 0.65\n    tolerance: 0.065\n  - quantity: rNE-only model, median training Pearson r\n    value: 0.55\n    tolerance: 0.055\n  - quantity: rNE-only model, median held-out Pearson r\n    value: 0.53\n    tolerance: 0.053\n  - quantity: binned model, median training Pearson r\n    value: 0.62\n    tolerance: 0.062\n  - quantity: binned model, median held-out Pearson r\n    value: 0.61\n    tolerance: 0.061\n  - quantity: RMSE on training, range 0.02 to 0.03 widened by 10% of each bound\n    value: 0.0255\n    tolerance: 0.0075\n    unit: dF/F\n  - quantity: RMSE on held-out data, range 0.02 to 0.04 widened by 10% of each bound\n    value: 0.03\n    tolerance: 0.012\n    unit: dF/F\n  criterion: Per the Methods. rNE + NE-mut scans with pupil data, pooled over VIS, SS and MO;\n    preprocessed as in the header; 10 intensity-bin rNE traces jointly z-scored; behavior is pupil\n    radius, median-filtered locomotion speed (1 Hz low-pass) and their first derivatives; all at 20\n    fps; non-overlapping 2-minute windows. Single LSTM layer of 256 units, a fully connected layer of\n    256 units with ReLU, dropout 0.1, linear output; MSE loss, Adam, learning rate 1e-3, 50 epochs,\n    batch size 32. Split by whole recording, about 20% held out per region (V1 1, S1 2, M1 3; 267\n    training segments from 23 recordings and 72 held-out from 6). Pearson r and RMSE per segment,\n    median over segments. Open, which recordings were held out and the random seed. Readings (a)\n    retrain with a split of 1, 2 and 3 recordings held out from VIS, SS and MO, repeated over several\n    seeds and splits, the median of the medians compared; (b) where the dataset holds the paper's\n    predicted NE-mut traces and marks the held-out recordings, score those predictions against\n    recorded NE-mut directly. Reproduced when all values fall within tolerance under a reading and the\n    full model has the highest held-out median; partially reproduced when the ordering holds (full\n    above rNE-only on held-out data) but some values fall outside.\n- id: fig3c-model-correction-run\n  statement: Applying the full hemodynamic model to legacy GRAB-NE recordings substantially reduces the\n    run-locked hemodynamic artifact while keeping the sustained NE elevation during locomotion.\n  source: Results, Development and validation of an LSTM-based hemodynamic prediction model, paragraph\n    3; Figure 3C\n  quote: \"Following correction, the prominent hemodynamic artifacts were substantially reduced, revealing\n    a cleaner underlying NE signal. Importantly, the corrected signal retained the sustained elevation in\n    NE\"\n  depends_on:\n  - fig3b-hemodynamic-model-performance\n  - supp1a-uncorrected-run-dip\n  criterion: Single-channel GRAB-NE scans corrected as in the header with the full model's predicted\n    NE-mut as control (the deposited predictions if the dataset holds them, else a model trained as in\n    fig3b). Mean run onset- and offset-triggered uncorrected and corrected traces. Reproduced when the\n    post-onset dip below baseline of the uncorrected mean is reduced in the corrected mean (smaller\n    minimum below baseline) and the corrected mean stays above baseline over the post-onset window.\n    The paper's counts (1,010 onsets, 698 offsets, 99 ROIs, 15 animals) are reported for comparison.\n- id: fig3d-model-correction-dilation\n  statement: After model-based correction, legacy GRAB-NE shows clear pupil-linked increases at\n    dilation during quiescence.\n  source: Results, Development and validation of an LSTM-based hemodynamic prediction model, paragraph\n    3; Figure 3D\n  quote: \"the corrected signal revealed clear pupil-size-dependent modulation of NE\"\n  depends_on:\n  - fig3c-model-correction-run\n  criterion: The same corrected scans; mean dilation-triggered corrected GRAB-NE over dilations outside\n    running. Reproduced when the mean rises above the pre-dilation baseline after dilation onset, SEM\n    band clear of baseline. The paper's count (18,317 dilations, 99 ROIs, 15 animals) is reported.\n- id: fig4c-axon-ne-run\n  statement: LC axon activity and model-corrected NE both rise at run onset and return toward baseline\n    after run offset.\n  source: Results, Characterizing the relationship between noradrenergic axon activity and extracellular\n    NE, paragraph 2; Figure 4C\n  quote: \"Both axonal and corrected NE activity were modulated by locomotion, rising at run onset and\n    returning toward baseline following run offset\"\n  criterion: Axon + rNE scans; axon GCaMP from the axon mask, rNE corrected with the full model's\n    predicted NE-mut (as in fig3c). Axon peri-run traces baselined to the first 3 s of the 5 s\n    pre-onset window; peri-offset to the pre-onset period of the same run. Reproduced when both mean\n    traces rise above baseline after onset and decline after offset toward the pre-onset baseline. The\n    paper's counts (224 onsets, 169 offsets, 35 ROIs, 7 animals) are reported for comparison.\n- id: fig4c-ne-lags-axons\n  statement: Extracellular NE rises with a small lag relative to axon activity at run onset.\n  source: Discussion, paragraph 4; Figure 4C\n  quote: \"extracellular NE rises with a small lag relative to axonal activity and peaks much later within\n    a run\"\n  depends_on:\n  - fig4c-axon-ne-run\n  criterion: The mean onset-triggered traces of fig4c-axon-ne-run. The paper gives no latency measure.\n    Readings (a) the time each mean trace reaches half its maximum within the post-onset window; (b)\n    the first time each mean trace exceeds its baseline by 2 SEM. Reproduced when the NE latency is\n    later than the axon latency under both.\n- id: fig4d-offset-decay\n  statement: After run offset, a single exponential fit gives a slower decay for corrected NE (tau 3.8\n    s) than for axon activity (tau 0.4 s).\n  source: Results, Characterizing the relationship between noradrenergic axon activity and extracellular\n    NE, paragraph 2; Figure 4D\n  quote: \"This revealed a slower decay for extracellular NE (τ = 3.8 ± 0.05 sec) than for axonal activity\n    (τ = 0.4 ± 0.05 sec)\"\n  expected:\n  - quantity: NE decay time constant after run offset\n    value: 3.8\n    tolerance: 0.05\n    unit: s\n  - quantity: axon decay time constant after run offset\n    value: 0.4\n    tolerance: 0.05\n    unit: s\n  depends_on:\n  - fig4c-axon-ne-run\n  criterion: Runs without running in the post-offset window (Results); a single exponential decay fit\n    to each signal. Tolerances are the paper's stated spread (0.05 s; what it is, fit error or SEM, is\n    not said). Open, (1) the length of the post-offset window, readings 10 s and 20 s (the latter the\n    axis of Supplemental Figure 6C); (2) what is fit, readings (a) the mean offset-triggered trace of\n    each signal (the legend says fits to the signals \"following run offset in C\"), (b) each run\n    separately, then the mean and SEM of tau; (3) whether the fit has a free offset, readings with and\n    without. Reproduced when both taus fall within tolerance under a reading; partially reproduced when\n    NE tau exceeds axon tau under the readings but the values fall outside tolerance.\n- id: fig4e-peak-timing\n  statement: Within runs, axon activity peaks near run onset (median about 1.1% of run duration) while\n    corrected NE peaks much later (median 45.4%), a significant difference.\n  source: Results, Characterizing the relationship between noradrenergic axon activity and extracellular\n    NE, paragraph 3; Figure 4E, top\n  quote: \"axonal activity peaked very early (near run onset), with a median peak location of\n    approximately 1.1% of the way through the run ... In contrast, extracellular NE peaked much later, at\n    a median of 45.4% of run duration\"\n  statistics:\n  - about: axon against NE peak location\n    test: Kruskal-Wallis\n    p: 2.59e-15\n  expected:\n  - quantity: median axon peak location\n    value: 1.1\n    tolerance: 1.0\n    unit: percent of run duration\n  - quantity: median NE peak location\n    value: 45.4\n    tolerance: 4.54\n    unit: percent of run duration\n  depends_on:\n  - fig4c-axon-ne-run\n  criterion: Per run, the time of the maximum of each signal between run onset (0%) and run offset\n    (100%), as a percent of run duration; median over runs; Kruskal-Wallis on the two distributions.\n    The axon tolerance is not 10% of the value (0.11 points), which is below the frame resolution; at\n    30 fps one frame is about 0.7% of a 4.7 s run (the median duration, Supplemental Figure 3D), so 1\n    percentage point is used. Open, whether the maximum is taken on the raw or the baselined trace\n    (the location does not depend on a constant baseline, so this cannot change the outcome).\n    Reproduced when both medians fall within tolerance and p < 0.05 with NE later.\n- id: fig4e-peak-timing-by-duration\n  statement: Longer runs have later NE peaks relative to run onset, a monotonic relationship, while axon\n    activity peaks near run onset regardless of duration.\n  source: Results, Characterizing the relationship between noradrenergic axon activity and extracellular\n    NE, paragraph 3; Figure 4E, bottom\n  quote: \"binning runs by duration revealed a monotonic relationship in which longer runs were associated\n    with later NE peaks relative to run onset, while axonal activity consistently peaked near the\n    beginning of the run regardless of duration\"\n  depends_on:\n  - fig4e-peak-timing\n  criterion: Runs of fig4e-peak-timing split into duration quartiles (the paper's edges 2.60, 4.69 and\n    8.93 s, Supplemental Figure 3D); median peak time in seconds after onset per quartile and signal.\n    Reproduced when the NE median rises from each quartile to the next, and the axon median stays near\n    onset in all quartiles (below the NE median in each, and without a monotonic rise). No test is\n    reported.\n- id: fig4f-dilation-axon-phasic\n  statement: Outside running, both axon and corrected NE are modulated by pupil dilation; axon responses\n    are more phasic and NE co-varies with pupil in a more sustained way.\n  source: Results, Characterizing the relationship between noradrenergic axon activity and extracellular\n    NE, paragraph 4; Figure 4F\n  quote: \"axonal responses appeared more phasic, while extracellular NE and pupil diameter co-varied in a\n    more sustained, sinusoidal manner\"\n  depends_on:\n  - fig4c-axon-ne-run\n  criterion: Mean dilation-triggered axon and corrected NE outside running. The paper judges the shape by\n    eye. Reading, the full width at half maximum of each mean response after dilation onset. Reproduced\n    when both mean traces rise above baseline after dilation onset and the NE width exceeds the axon\n    width. The paper's count (4,312 dilations, 38 ROIs, 7 animals) is reported.\n- id: supp5b-deconvolved-peak-timing\n  statement: After deconvolution (Wiener for rNE, CNMF for axons), the peak-timing dissociation between\n    axons and NE is preserved.\n  source: Results, Characterizing the relationship between noradrenergic axon activity and extracellular\n    NE, paragraph 5; Supplemental Figure 5B\n  quote: \"The peak-timing dissociation between axons and NE was preserved following deconvolution\"\n  statistics:\n  - about: axon against NE peak location, deconvolved\n    test: Kruskal-Wallis\n    p: 2.33e-15\n  depends_on:\n  - fig4e-peak-timing\n  criterion: rNE deconvolved by Wiener deconvolution with a single falling-exponential kernel, T_off 1.5\n    s for rNE0.5 (VIS) and 3.1 s for rNE1.0 (SS/MO); axon GCaMP by CNMF, then low-pass at 1 Hz. The\n    regularization lambda was chosen per scan by eye (Methods) and is open; readings, lambda over a\n    range of a decade either side of the value that minimizes ringing. The CNMF parameters are not\n    given; the default of the CaImAn implementation is a standard choice. Then the peak measure and\n    test of fig4e-peak-timing. Reproduced when the NE median peak location exceeds the axon median and\n    p < 0.05 under the readings.\n- id: supp5c-deconvolved-dilation\n  statement: After deconvolution, axon activity and NE rise together around dilation, and NE shows a\n    broader, more sustained profile than axon activity.\n  source: Results, Characterizing the relationship between noradrenergic axon activity and extracellular\n    NE, paragraph 5; Supplemental Figure 5C\n  quote: \"axonal activity and extracellular NE rose contemporaneously around pupil dilation events, while\n    extracellular NE showed a broader, more sustained profile than axonal activity\"\n  depends_on:\n  - supp5b-deconvolved-peak-timing\n  - fig4f-dilation-axon-phasic\n  criterion: The deconvolved traces of supp5b; the test of fig4f-dilation-axon-phasic.\n- id: supp5d-deconvolved-fast-clearance\n  statement: The deconvolved rNE signal decays near-instantaneously after run offset, so the slow decay\n    of the raw signal may be largely due to sensor kinetics.\n  source: Results, Characterizing the relationship between noradrenergic axon activity and extracellular\n    NE, paragraph 6; Supplemental Figure 5D\n  quote: \"the deconvolved rNE signal decayed near-instantaneously following run offset\"\n  depends_on:\n  - supp5b-deconvolved-peak-timing\n  - fig4d-offset-decay\n  criterion: The deconvolved rNE mean run offset-triggered trace, with the fit of fig4d-offset-decay.\n    The paper gives no number. Reading, \"near-instantaneously\" as a tau no longer than the axon tau of\n    fig4d (0.4 s plus its 0.05 s spread). Reproduced when the deconvolved NE tau is at most 0.45 s,\n    partially reproduced when it is shorter than the raw NE tau but longer than 0.45 s. The paper\n    notes ringing in the deconvolved trace; the fit runs on it as is.\n- id: fig5b-behavior-model-performance\n  statement: An LSTM predicting raw NE fluorescence from pupil, run speed and their derivatives reaches\n    median correlations of 0.40 on training and 0.33 on held-out data, with RMSE of 1.22 and 1.34 SD.\n  source: Results, Development and validation of a behavior-only model, paragraph 1; Figure 5B\n  quote: \"The model achieved fair predictive accuracy on both training and held-out data, with median\n    correlations of 0.40 and 0.33 and RMSE of 1.22 and 1.34 SD respectively\"\n  expected:\n  - quantity: median training Pearson r\n    value: 0.40\n    tolerance: 0.04\n  - quantity: median held-out Pearson r\n    value: 0.33\n    tolerance: 0.033\n  - quantity: median training RMSE\n    value: 1.22\n    tolerance: 0.122\n    unit: SD\n  - quantity: median held-out RMSE\n    value: 1.34\n    tolerance: 0.134\n    unit: SD\n  criterion: Per the Methods. Legacy GRAB-NE and rNE + NE-mut recordings; NE preprocessed as in the\n    header and z-scored over the recording; pupil radius, locomotion speed (1 Hz low-pass) and their\n    first derivatives, each z-scored; sensor type one-hot; 20 fps; non-overlapping 2-minute windows.\n    Architecture as in fig3b; Pearson correlation loss, Adam, learning rate 1e-3, 50 epochs, batch\n    size 32. About 10% of recordings held out at random without stratification (paper, 1,290 training\n    segments from 116 recordings, 141 held-out from 13). Open, the split and seed; reading, repeat\n    over several random splits and seeds, and report the spread. Reproduced when all four medians fall\n    within tolerance under the median split; partially reproduced when the correlations do and the\n    RMSE does not, or the reverse.\n- id: fig5cd-behavior-model-triggered\n  statement: For held-out GRAB-NE and rNE scans, mean run-triggered and dilation-triggered predicted NE\n    closely agrees with recorded NE.\n  source: Results, Development and validation of a behavior-only model, paragraph 1; Figure 5C and 5D\n  quote: \"Mean run-triggered and dilation-triggered activity for held-out GRABNE and rNE scans showed\n    close agreement between predicted and recorded NE\"\n  depends_on:\n  - fig5b-behavior-model-performance\n  criterion: Held-out recordings of fig5b; mean run onset-, offset- and dilation-triggered predicted and\n    recorded z-scored NE, separately for GRAB-NE and rNE. The paper judges agreement by eye and gives no\n    measure. Readings (a) the two mean traces change in the same direction after onset, after offset\n    and after dilation, and peak within the window at times differing by less than 1 s; (b) the Pearson\n    correlation between the two mean traces over the window, reported. Reproduced when (a) holds for\n    both sensors. The paper's counts (GRAB-NE 54 runs from 11 recordings and 8 animals, 2,269\n    dilations; rNE 12 runs from 2 recordings and 1 animal, 444 dilations) are reported.\n- id: fig5e-aged-cohort\n  statement: On an unseen cohort of aged mice, the behavior-only model reaches median correlations of\n    0.33 (12 months) and 0.51 (20 months) with RMSE of 1.58 and 1.36 SD.\n  source: Results, Development and validation of a behavior-only model, paragraph 2; Figure 5E\n  quote: \"median correlations were 0.33 and 0.51 for the 12-month and 20-month cohorts respectively, with\n    RMSE of 1.58 and 1.36 SD\"\n  expected:\n  - quantity: 12-month median Pearson r\n    value: 0.33\n    tolerance: 0.033\n  - quantity: 20-month median Pearson r\n    value: 0.51\n    tolerance: 0.051\n  - quantity: 12-month median RMSE\n    value: 1.58\n    tolerance: 0.158\n    unit: SD\n  - quantity: 20-month median RMSE\n    value: 1.36\n    tolerance: 0.136\n    unit: SD\n  depends_on:\n  - fig5b-behavior-model-performance\n  criterion: The model of fig5b applied to full recordings (not 2-minute windows, legend) of the aged\n    cohort's rNE (from the rNE mask only), one value per recording (29 at 12 months, 25 at 20 months).\n    The sensor one-hot is set to rNE. Reproduced when all four medians fall within tolerance; the\n    paper's text reads this as performance \"as well or better\" than on training data, which the\n    numbers support only for the 20-month correlation, so only the numbers are tested.\n- id: supp6-corrected-ne-model\n  statement: A behavior-only model trained to predict hemodynamic-corrected NE reaches substantially\n    higher accuracy than the model for raw NE (medians in the figure, r 0.70 training and 0.71 held-out;\n    RMSE 0.72 and 0.71 SD; aged cohort r 0.92 and 0.85, RMSE 0.43 and 0.55 SD).\n  source: Results, Development and validation of a behavior-only model, paragraph 2; Supplemental Figure\n    6B and 6E\n  quote: \"an equivalent model trained to predict hemodynamic-corrected NE achieved substantially higher\n    accuracy\"\n  expected:\n  - quantity: median training Pearson r\n    value: 0.70\n    tolerance: 0.07\n  - quantity: median held-out Pearson r\n    value: 0.71\n    tolerance: 0.071\n  - quantity: median training RMSE\n    value: 0.72\n    tolerance: 0.072\n    unit: SD\n  - quantity: median held-out RMSE\n    value: 0.71\n    tolerance: 0.071\n    unit: SD\n  - quantity: 12-month median Pearson r\n    value: 0.92\n    tolerance: 0.092\n  - quantity: 20-month median Pearson r\n    value: 0.85\n    tolerance: 0.085\n  - quantity: 12-month median RMSE\n    value: 0.43\n    tolerance: 0.043\n    unit: SD\n  - quantity: 20-month median RMSE\n    value: 0.55\n    tolerance: 0.055\n    unit: SD\n  depends_on:\n  - fig5b-behavior-model-performance\n  - fig3c-model-correction-run\n  criterion: Per the Methods. Targets are corrected NE (recorded NE-mut where available, else the\n    predicted NE-mut), pooled over dual-channel, legacy and axon + rNE recordings; inputs pupil radius,\n    pupil derivative and locomotion speed only (no acceleration, no sensor one-hot); otherwise as in\n    fig5b (paper, 1,605 training segments from 146 scans and 27 animals, 171 held-out from 16 scans).\n    The medians were read from the figure, which prints them. Reproduced when the held-out median r\n    exceeds that of fig5b and the values fall within tolerance; partially reproduced when the held-out\n    median r exceeds that of fig5b only.\n"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python tools/claims_check.py claims/neyhart-2026.yaml paper/10.64898-2026.03.29.715097.txt; grep -n -- "—\|rather" claims/neyhart-2026.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import yaml;d=yaml.safe_load(open('claims/neyhart-2026.yaml'))
c=d['claims'];print(len(c),sum('statistics' in x for x in c),sum('criterion' in x for x in c),sum('expected' in x for x in c))"; grep -nE "^\s+[a-z_]+: [^\"].*: " claims/neyhart-2026.yaml | head
```

```
31 4 31 6
```

**Agent calls Bash**

```bash
grep -nE "^\s{4,}[^\"-].*: " claims/neyhart-2026.yaml | grep -v '^\S*\s*\(about\|test\|p\|corrected\|n\|quantity\|value\|tolerance\|unit\|p_relation\): ' | head
```

```
(Bash completed with no output)
```

**Agent**

I wrote `claims/neyhart-2026.yaml`: 31 claims, all with word-for-word quotes, and the quote checker reports 0 problems. Nothing is committed.

**Text read.** The bioRxiv preprint, version 2 (April 20, 2026), as the PubMed Central text (main text, Methods, legends of Figures 1 to 5), plus the one supplement PDF (Supplemental Figures 1 to 6). I opened supplement pages 3 and 6 only to read the quartile edges and the printed medians. The paper links no code and has no data or code availability statement, so no code was read.

**Counts.** 31 claims, all quoted, none inferred. 4 have statistics (14 p-values in all: the six pairwise tests each for Figures 2B and 2C, and the Kruskal-Wallis tests for Figure 4E and Supplemental Figure 5B). 6 have expected values (Figure 3B and 5B performance, the Figure 4D decay times, Figure 4E peak timing, the Figure 5E aged cohort, Supplemental Figure 6). All 31 have criteria. One claim, Supplemental Figure 1D (ACh), is marked as data elsewhere: the paper reuses that panel from its reference 23 (Neyhart et al. 2024) and gives no archive identifier.

**Details the paper leaves open, with the readings named:**
- **Regression direction in the correction:** the sensor regressed on the control, or the control on the sensor. The final low-pass cutoff is taken as 1 Hz.
- **"Outside running" for dilations:** dilations not inside a run, or also excluding the 5 s before and 15 s after each run.
- **Event windows:** the main figures' axes could not be read. The readings come from the axes of Supplemental Figure 6C and 6D: about 5 s before to 10 s after onset, 0 to 20 s after offset, and ±2 s around dilation.
- **Figure 2B and 2C tests:** the Results say Mann-Whitney and the legends say Kruskal-Wallis, so both are named. It is also open whether the printed p-values are already Bonferroni corrected, so both thresholds are named. The peak window is either the event period or the fixed post-event window.
- **Figure 2C contradiction:** the legend says only Q1 vs Q2 is not significant, but it prints p=0.062 for Q2 vs Q3 as well. The Results sentence, which names both pairs, is followed. Dilation magnitude is read as either radius or diameter.
- **Figure 2D:** which runs are included (those with no running after offset, or all runs), and how "sustained" is measured (mean over the window, or time to half decay).
- **Figure 4D decay fit:** a 10 s or 20 s window, fit to the mean trace or per run, with or without a free offset. What the ±0.05 s is (fit error or SEM) is not said.
- **Figure 4E:** the axon tolerance is 1 percentage point instead of 10% of 1.1%. The reason is given in the claim: 10% is below the time resolution of one frame.
- **Measures the paper never gives**, each with readings in the claim: the axon-to-NE lag, the "phasic vs sustained" width, "near-instantaneous" decay, and "close agreement" in Figures 5C and 5D.
- **Model training:** which recordings were held out and the random seeds are open. The readings are to retrain over several splits and seeds, or to score the dataset's deposited predictions if it marks which recordings were held out.
- **Deconvolution:** the regularization λ was chosen per scan by eye, and the CNMF parameters are not given.

**Missing from the paper.**
- The main-text PDF is not under `paper/`. Because of that, the per-quartile medians "noted in plot" in Figure 2B and 2C could not be read and have no expected values.
- The supplement medians were read from the figure, since no sentence states them.
- Mouse counts per cohort differ between the Methods and the legends; this is noted in the file's header.
- The dataset description does not mention the aged, GFP, mApple or ACh recordings, so some claims may rest on data the dataset does not hold. That is for the author to check.

## End of run

23 turns, 5 minutes, $1.65 at API prices, result: success.
