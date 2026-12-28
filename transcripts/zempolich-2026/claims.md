# zempolich-2026 · claims · run 51699520579

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la . paper claims | head -80; wc paper/*.txt; cat docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

```
1	# Claims for Fouke, He, Loring & Naumann (2025) on dandiset 001453.
2	# Source: the accepted author manuscript in PubMed Central (PMC12218792), full text, read
3	# from its Results, figure legends and STAR Methods. The version of record is not open access.
4	#
5	# When these criteria were written, the author had seen the data check only: the file list,
6	# subject metadata, frame rates, units, trial structure and stimulus codes of every file, and
7	# the extent of positions. No claim's analysis had been run. The author had also read the
8	# outputs printed in the paper's own analysis notebook (Fig1-S1.ipynb, GitLab commit 33a5c29),
9	# which include per-stimulus median speeds and angular velocities and its statistics.
10	#
11	# The dandiset holds only the freely swimming tracking data of Figure 1 and Figure S1. Its
12	# stimulus codes 0 to 20 carry no names. The names come from the paper's code and from the
13	# stimulus software's protocol file (see stimulus-code-link), so the claims that need them
14	# use outside data and depend on that claim.
15	#
16	# Method choices fixed here, from the paper's Fig1-S1.ipynb where the Methods are silent: a
17	# trial is one stim_index; tracked frames only; positions smoothed with a Savitzky-Golay filter
18	# (21 frames, order 2); trials rejected when the absolute cumulative heading change exceeds
19	# 1000 degrees in the first 10 s or 2000 degrees in the first 35 s, or the mean speed exceeds
20	# 100 mm/s; measures taken from 3 s to 35 s after the first frame (the 3 s stationary phase is
[... 302 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py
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

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls claims | grep -i -E "zemp|001259"; wc docs/protocol.md; grep -n '^#' docs/protocol.md; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 215
}
```

```
1	# Protocol for an attempt
2	
3	Version: `pilot-20`. Record this version in the attempt's provenance.
4	
5	This is what agents, or people, do to attempt a target and deposit the
6	result. A target is a dataset in a public archive and a paper it names. How
7	each archive's datasets are named, versioned and read is in
8	[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
9	([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.
10	
11	An attempt has three roles, each a separate run with a separate context:
12	
13	- The **reader** reads the paper and writes the claims file: every finding,
14	  and how each is to be tested, taken from the paper. A second reader checks
15	  it against the paper. Readers never see the dataset's data.
16	- The **author** tests the claims on the dataset. It reads the paper to
17	  understand the claims, but the claims file binds it: it cannot change a
18	  claim's statement, expected values or criterion. A method detail the file
19	  lacks it takes from the paper, citing the passage, and it asks a reader
20	  only when it believes the file misreads the paper.
[... 195 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 60000 paper/*.txt | sed -n '1,700p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.08.02.742317.txt",
 "limit": 1000
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.08.02.742317.txt",
 "offset": 1001,
 "limit": 1100
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.08.02.742317.txt",
 "offset": 2101,
 "limit": 1200
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.08.02.742317.txt",
 "offset": 3301
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rl -i zempolich --include=* . 2>/dev/null | grep -v '^./.git/' | head; cat papers/datasets/zempolich-2026.yaml; git log -3 --stat | head -40; ls -t claims | head -30
```

```
./paper/10.64898-2026.08.02.742317.txt
./papers/keys.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.64898/2026.08.02.742317
title: A shared cortical manifold links sensory error to motor planning
datasets:
- archive: dandi
  id: 001259
  relation: primary
commit 0b625b6265ba7d86051537b9c1efae9071c08fd6
Author: github-actions[bot] <github-actions[bot]@users.noreply.github.com>
Date:   Thu Dec 24 20:10:05 2026 -0500

    Paper match for DANDI:001259: matched
    
    From attempt/001259 (docs/pipeline.md, step 1).

 .github/ISSUE_TEMPLATE/author-response.yml         |    88 +
 .github/ISSUE_TEMPLATE/outside-attempt.yml         |    39 +
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "github|code avail|data avail|dandi|zenodo|osf\.io|supplement|upon request" paper/*.txt; python3 - <<'E'
try:
    import fitz
except Exception as e: print(e); raise SystemExit
d=fitz.open('paper/10.64898-2026.08.02.742317.pdf'); print(len(d))
s=set()
for p in d:
    for l in p.get_links():
        if l.get('uri'): s.add(l['uri'])
print(sorted(s))
E
which pdftoppm; curl -s -m 30 https://api.dandiarchive.org/api/dandisets/001259/versions/draft/ | python3 -c "
import json,sys
m=json.load(sys.stdin); print(m.get('name')); print(m.get('description')); print([ (r.get('identifier'),r.get('url'),r.get('relation'),r.get('name')) for r in m.get('relatedResource') or []])"
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.08.02.742317.pdf",
 "pages": "23-26"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.64898-2026.08.02.742317.pdf",
 "pages": "27-42"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which mutool gs convert magick qpdf chromium google-chrome; python3 -c "import pypdfium2" ; python3 -c "import pypdf"; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q pymupdf 2>&1 | tail -3; mkdir -p $TMPDIR/pg; cat > $TMPDIR/r.py <<'E'
import sys,fitz
d=fitz.open(sys.argv[1]); s=set()
for i,p in enumerate(d):
    for l in p.get_links():
        if l.get('uri'): s.add(l['uri'])
    if i>=22: p.get_pixmap(dpi=130).save(f"{sys.argv[2]}/p{i+1}.png")
print(len(d),sorted(s))
E
$TMPDIR/v/bin/python -I $TMPDIR/r.py paper/*.pdf $TMPDIR/pg; ls $TMPDIR/pg; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p23.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p24.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p25.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p26.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p31.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p41.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p42.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p28.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p37.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p38.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p34.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p33.png"
}
```

Result: no output.

**Agent**

The full text, Methods and all figure pages are now read. I'm checking three more Extended Data panels, then I'll write the file.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p35.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p39.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p30.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p32.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
head -60 claims/zynudheen-2026.yaml; grep -c . claims/zhong-2026.yaml; grep -h -A1 "^dataset:" claims/*2026*.yaml | sort | uniq -c | head
```

```
# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
# correspond to response profiles of mushroom body output neurons during olfactory-visual
# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13531775; main
# text, Methods, figure legends; the article carries a correction note saying the changes do not
# touch the scientific content), the text of the publisher's PDF for the displayed equations the
# JATS text lacks (the contrasts of section 2.9.4 and model Equations 1 to 10), and the
# Supplementary Material (DataSheet1.pdf; Figures S1 to S3, Tables S1 and S2). No figure page was
# opened (no renderer was available); no number below is read from a figure.
#
# Code read. None. The paper links no analysis or model code; its Data availability statement says
# the raw data "will be made available by the authors". Analysis was done in MATLAB R2022b and the
# model in MATLAB, neither published. Every method detail below is from the Methods (sections 2.9
# and 2.10), the figure legends or the supplement, and the details they leave open are named in
# the criteria.
#
[... 45 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/zempolich-2026.yaml <<'EOF'
# Claims for Zempolich, Zhou, Holey, Williams & Schneider (2026), "A shared cortical manifold links
# sensory error to motor planning", bioRxiv preprint, doi:10.64898/2026.08.02.742317, on dandiset
# 001259.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The preprint version posted August 4, 2026, from the PDF supplied under paper/ (42
# pages) and its extracted text: main text, Methods, main figure legends, and Extended Data Figures 1
# to 16 with their legends. The paper cites no other supplement. Most figure pages were opened as
# images to see which bars each star joins; no expected value below is read off a figure.
#
# Code read. None. The paper has no code or data availability statement and links no repository, so
# every method below is from the Methods, the Results or a legend. Of the dandiset only the title and
# description were read (the description is the paper's abstract). Its archive page names a data
# conversion repository and an example notebook; the paper does not, and they were not opened.
#
# Data the paper used, as it reports them. Head-fixed wild-type (C57BL/6) or VGAT-ChR2-EYFP mice, 12
# females and 9 males, 3 to 4 months old, push a lever from a home position into a hidden target
# zone. A 16 kHz entry tone (50 ms) sounds when the lever enters the zone and an 8 kHz exit tone (50
# ms, delayed by 50 ms from the zone exit point) when it leaves at the far side. Correct presses peak
# in the zone (entry tone only) and are rewarded on return to home; undershoots give no tone;
# overshoots give both. The zone moves every 30 trials to one of 3 non-overlapping places (zone 1
# nearest, zone 3 farthest), 1.77 mm wide at the end of training and 2.80 +/- 0.38 mm early in it.
# Behavior has N = 20 mice. Every third block omits the tones (N = 20; Extended Data Figure 3d says
# 21), or silences auditory cortex (AC; 12 VGAT(+), 9 control mice) or M2 (4 VGAT(+), 4 control) with
# a 473 nm laser during each press. Kilosort4 and Phy units come from 128-channel recordings, not
# simultaneous across areas, in A1 (n = 1164 in the microzone analyses) and M2 (n = 676 from N = 9; n
# = 632 in the microzone analyses), and in M2 during AC silencing (n = 533). There are 3,022 curated
# units in all. Tones are played passively after behavior. Licks and lever position are recorded.
# Non-skilled lever-task recordings (M2 n = 1326, A1 n = 409) are reused from the paper's references
# 12 (Holey & Schneider 2024, Cell Rep. 43, 114396) and 30 (Zhou & Schneider 2024, bioRxiv
# doi:10.1101/2024.02.08.579532). The paper does not say where they are deposited, so claims that
# need them are marked with_inputs.
#
# Shared methods (Methods, "Statistical analyses" and "Population dynamics analyses").
#   Tests. Two-sided Wilcoxon rank-sum unless stated; one-sided rank-sum to find neurons whose
#     response increases over baseline; two-sided paired t-test for the same mice across behavioral or
#     perturbation conditions. Stars are * p < 0.05, ** p < 0.005, *** p < 0.001. "n.s." is recorded
#     as p > 0.05, from that legend of stars. Values after +/- are standard deviations.
#   PSTHs. 10 ms bins, Gaussian kernel with sigma 20 ms, neurons with at least 10 trials in every
#     condition, pooled across animals; each neuron z-scored over all time points and conditions.
#   Splits. Projections and their 95% intervals come from 1000 random 50-50 splits of the trials of
#     each condition, PCA fitted on one half and applied to the other; Procrustes and PLS use 20.
#   Procrustes. PCA per population to 3 PCs, condition trajectories (-500 to +1000 ms around trial
#     start) concatenated in time, MATLAB procrustes with rotation, scaling and translation. The score
#     is the residual sum of squares (0 perfect, 1 maximal), as MATLAB standardizes it on the
#     reference. The legends name the reference population.
#
# Open details shared by several claims; criteria call them by letter. The paper fixes none of them.
#   T. Trial start ("trial initiation", "movement onset") has no threshold. (a) the trial start the
#      recording marks; (b) the lever leaving the home position. (a) is used where it exists.
#   S. How sessions make a mouse's value, and which sessions are expert, is not said. (a) pool the
#      trials of a mouse's sessions of that experiment; (b) average its session values.
#   C. "Corrected on the next trial" after an overshoot (Results, "fix their behavior on the next
#      trial (trial n+1) or whether they continued to overshoot"). (a) the next trial is correct,
#      against the next trial is an overshoot; (b) the next trial is anything but an overshoot,
#      against an overshoot. After an undershoot, the same with undershoot for overshoot.
#   P. What the permutation test of Figure 2h and 2p shuffles (Methods, "the spike counts all neurons
#      from each condition were randomly shuffled"). (a) the condition labels of trials within each
#      neuron; (b) spike counts pooled across neurons.
#   R. What the rank-sum samples are when one percentage or one projection per condition is compared.
#      (a) the resampling runs (permutations, splits or bootstraps); (b) the units or time bins the
#      displayed value averages. A test on runs reaches p < 0.001 with a trivial difference if the
#      runs are many, so the size and direction of the difference are reported with it.
#   Z. Which presses form a zone or microzone condition. (a) every press whose peak lands in the
#      range, whatever the target ("groups of different lever-press magnitudes"); (b) correct presses
#      only ("lever presses to each of the three target zones"). Microzones are each mouse's three
#      zones cut in three equal parts (Results; Extended Data Figure 7g).
#   V. Variance explained. (a) PCA on the PSTHs of all trials; (b) the mean over the splits' training
#      halves.
# Where readings are listed, the claim is reproduced if the result matches under any of them when a
# reported number is ambiguous; where a method is open, the outcome is the one they all give, and if
# they differ the author adopts the one the paper best supports, as an assumption (docs/protocol.md).
#
# Slips in the paper. Extended Data Figure 12a cites "Figure 3n" for the analysis of Figure 3o. The
# Results cite Figure 1g,h for the correction after errors that Figure 1i,j shows. Not made into claims, as
# they show no result with a measure of their own: Figure 4i and Extended Data Figure 16f,g (views of
# the joint CCA spaces), and the schematics and single example cells.
schema_version: 2
dataset:
  archive: dandi
  id: "001259"
paper: doi:10.64898/2026.08.02.742317
claims:
- id: ed1b-training-improves
  statement: The fraction of correct trials is higher in late than in early training sessions, although
    the target zones become smaller.
  source: Extended Data Figure 1b; Results, Mice expertly perform a skilled acoustic behavior,
    paragraph 4
  quote: Fraction of trials that are correct across early versus late training sessions, (N=20, paired
    t-test, ***p<0.001)
  statistics:
  - test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 20 mice
  criterion: Per mouse, the fraction of correct trials in early and in late training sessions,
    compared by a two-sided paired t-test over mice (Extended Data Figure 1b legend; Methods,
    Statistical analyses). Reproduced when late is higher at p < 0.05; the paper's level is p < 0.001.
    Open, which sessions are early and late. The paper gives only that early zones measured 2.80 +/-
    0.38 mm and late ones 1.77 mm. Readings, (a) the first and the last session with the three-zone
    task; (b) the sessions with zones wider than 1.77 mm against those at 1.77 mm. Open detail S.
- id: ed1c-above-chance
  statement: Late in training, mice perform above chance in each of the three zones.
  source: Extended Data Figure 1c; Results, Mice expertly perform a skilled acoustic behavior, paragraph
    4
  quote: Fraction of correct trials per individual zone during late training sessions compared to chance
    levels (gray), (N=20, paired t-test, ***p<0.001)
  statistics:
  - about: each zone against chance
    test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 20 mice
  criterion: Per mouse and zone, the fraction correct in late sessions against that mouse's chance level
    for the zone, by a two-sided paired t-test (Extended Data Figure 1c legend). Reproduced when all three zones are above
    chance at p < 0.05, partially when one or two are. Open, how chance is computed; the paper does not
    say. Readings, (a) zone labels shuffled across the session's trials, the only chance procedure the
    Methods describe (Decoding analyses); (b) the fraction of presses made while another zone was the
    target whose peak lands in this zone. Late sessions as in ed1b-training-improves; open detail S.
- id: fig1g-peak-follows-zone
  statement: After the target zone moves farther or nearer, mice shift the peak of their presses in the
    same direction.
  source: Figure 1g; Results, Mice expertly perform a skilled acoustic behavior, paragraph 4
  quote: When the zone location shifts nearer or farther away, mice adjust their pressing amplitude
    accordingly, producing changes that mirror the direction of the shift
  statistics:
  - about: upward and downward transitions, each
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 20 mice
  criterion: Per mouse, the distance of the press peak to the entry of the new block's zone, for the 30
    trials before and after near-to-far (upward) and far-to-near (downward) transitions (Figure 1g).
    Reproduced when the peak after the transition is larger for upward and smaller for downward ones,
    each at p < 0.05 by a two-sided rank-sum test over mice. Open, the trials compared. Readings, (a)
    the 30 trials before against the 30 after; (b) the last 10 before against the last 10 of the new
    block, the trial groups of Figure 1h. Open detail S.
- id: fig1h-improves-within-block
  statement: Performance rises within a block; the last 10 trials have a higher fraction correct than the
    first 10.
  source: Figure 1h
  quote: Performance on the last 10 trials is significantly higher than the first 10 trials within a block
    (ranksum, ***p<0.001)
  statistics:
  - about: last 10 against first 10 trials of a block
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 20 mice
  criterion: Fraction correct for trials 1 to 10 and 21 to 30 of the 30-trial blocks, by a two-sided
    rank-sum test (Figure 1h legend). Reproduced when the last 10 are higher at p < 0.05. Open, the samples
    of the test. Readings, (a) one value per mouse and trial group (20 against 20); (b) one value per
    mouse and trial position (200 against 200); (c) the mean over mice at each position (10 against 10).
    Open detail S.
- id: fig1i-example-opposite-corrections
  statement: In an example mouse, undershoots and overshoots that ended in the zone 2 range had the same
    amplitude, but the next presses differed.
  source: Figure 1i
  quote: Example data from a single mouse showing press amplitudes on errors that ended in Zone 2 range
    (trial n) and on the subsequent trial (trial n+1) (ranksum, ***p<0.001; n.s. not-significant)
  statistics:
  - about: undershoot against overshoot amplitude, trial n
    test: Wilcoxon rank-sum
    p: 0.05
    p_relation: ">"
    n: 1 mouse
  - about: undershoot against overshoot amplitude, trial n+1
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 1 mouse
  criterion: Errors whose peak lies in the zone 2 range, split into undershoots (target zone 3) and
    overshoots (target zone 1), peak amplitude on trials n and n+1, two-sided rank-sum tests within a
    mouse (Figure 1i legend; the targets from Results, Acoustic error feedback selectively impacts M2 dynamics for
    motor planning, paragraph 3). The paper does not name the mouse or session, so each is tested.
    Reproduced when at least one mouse has p > 0.05 on trial n and p < 0.001 on trial n+1 with larger
    presses after undershoots. The number of mice that do is reported.
- id: fig1j-correction-after-errors
  statement: Mice press farther after an undershoot and less far after an overshoot.
  source: Figure 1j; Results, Mice expertly perform a skilled acoustic behavior, paragraph 4
  quote: After an overshoot trial, mice tend to reduce their press amplitude on the subsequent attempt,
    whereas after an undershoot, they increase it
  statistics:
  - about: change in peak after undershoots against after overshoots
    test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 20 mice
  criterion: Per mouse, the mean change of peak amplitude from trial n to n+1 after undershoots and after
    overshoots, by a two-sided paired t-test over mice (Figure 1j legend). Reproduced when the change is positive on
    average after undershoots, negative after overshoots, and the two differ at p < 0.05; partially when
    they differ but one sign is wrong. Open, which errors enter. Readings, (a) all errors (legend,
    "trials following undershoot and overshoot errors"); (b) only errors that ended in the zone 2 range
    (Results, "within the range of zone 2", citing Figure 1i,j). Open detail S.
- id: ed2b-slower-entry-on-correct
  statement: The lever enters the zone more slowly on correct trials than on overshoots.
  source: Extended Data Figure 2b
  quote: Mean zone entry speed quantified across all mice for correct and overshoot trials (N=20, paired
    t-test, ***p<0.001)
  statistics:
  - test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 20 mice
  criterion: Per mouse, the mean lever speed at zone entry on correct and on overshoot trials, by a
    two-sided paired t-test (Extended Data Figure 2b legend). Reproduced when correct is slower at p < 0.05.
    Open, how speed at entry is measured. Readings, (a) the derivative of lever position at the sample of
    zone entry; (b) the mean speed over the 50 ms before entry (a window chosen here). Open detail S.
- id: ed2d-entry-speed-falls-in-block
  statement: Zone entry speed falls from the first to the second ten trials of a block and then stays the
    same, as mice learn to slow down before the zone.
  source: Extended Data Figure 2d; Results, Mice expertly perform a skilled acoustic behavior, paragraph
    4
  quote: mice gradually learn to decelerate just prior to reaching the target zone, demonstrating an
    ability to anticipate the zone's location through experience
  statistics:
  - about: trials 1-10 against 11-20
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 20 mice
  - about: trials 11-20 against 21-30
    test: Wilcoxon rank-sum
    p: 0.05
    p_relation: ">"
    n: 20 mice
  criterion: Mean zone entry speed in trials 1-10, 11-20 and 21-30 of a block, by two-sided rank-sum tests
    (Extended Data Figure 2c,d legends). Reproduced when epoch 1 is faster than epoch 2 at p < 0.05 and
    epochs 2 and 3 do not differ at that level; partially when only the first holds. Open, the samples
    of the test, read as (a) mice, or (b) mouse by trial position; and the speed measure and detail S, as in
    ed2b-slower-entry-on-correct.
- id: fig1l-tone-omission
  statement: Performance falls when the tones are omitted for a block and recovers in the next block with
    sound.
  source: Figure 1l; Results, Mice expertly perform a skilled acoustic behavior, paragraph 5
  quote: With sounds omitted, performance dropped toward chance levels, and behavior recovered immediately
    during the next sound-generating block
  statistics:
  - about: omission against pre-omission blocks
    test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 20 mice
  - about: omission against post-omission blocks
    test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 20 mice
  criterion: Per mouse, the fraction correct in omission blocks and in the control blocks just before and just
    after them, by two-sided paired t-tests (Figure 1l legend). Correct in omission blocks is a press that
    peaks in the zone (Results, "still received rewards for apexing the lever within the target zone").
    Reproduced when omission is below both at p < 0.05, partially when below one. Open detail S.
- id: ed3d-omission-after-correct
  statement: With the tones omitted, mice are less likely to follow a correct press with another correct
    press.
  source: Extended Data Figure 3d; Results, Mice expertly perform a skilled acoustic behavior, paragraph
    5
  quote: Although mice sometimes apexed their lever movement within the target zone during omission trials
    and received a reward, they failed to maintain this behavior on subsequent trials
  statistics:
  - test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 21 mice
  criterion: Per mouse, the fraction correct on trials that follow a correct trial, in control and in
    omission blocks, by a two-sided paired t-test (Extended Data Figure 3d legend). Reproduced when it is
    lower under omission at p < 0.05. Open, whether the pair may span a block border; the main reading
    keeps both trials in one block, as the legend sorts by block type, and the other is a variant. Open
    detail S.
- id: fig2b-ac-silencing
  statement: Silencing auditory cortex during presses lowers the performance of VGAT-ChR2-EYFP mice
    compared with the blocks before and after.
  source: Figure 2b; Results, Auditory cortex activity predicts overshoot behavioral adaptations,
    paragraph 1
  quote: In VGAT+ mice but not in WT/VGAT- controls, performance decreased toward chance levels with
    auditory cortex silenced
  statistics:
  - about: silencing against pre-silencing blocks
    test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 12 VGAT(+) mice
  - about: silencing against post-silencing blocks
    test: paired t-test
    p: 0.05
    p_relation: "<"
    n: 12 VGAT(+) mice
  criterion: Per VGAT(+) mouse, the fraction correct in AC laser blocks and in the control blocks just before
    and just after, by two-sided paired t-tests (Figure 2b legend). Reproduced when silencing is below both at p
    < 0.05, partially when below one. Open detail S.
- id: ed4d-ac-laser-control
  statement: The same laser over auditory cortex does not change performance in mice without the opsin.
  source: Extended Data Figure 4d
  quote: Mean performance (fraction correct) shown for wild-type (WT)/VGAT(-) mice during AC optogenetic
    perturbation blocks and the control blocks surrounding the perturbation blocks, (N=9, paired t-test;
    n.s. not-significant)
  statistics:
  - about: silencing against pre-silencing, and against post-silencing blocks
    test: paired t-test
    p: 0.05
    p_relation: ">"
    n: 9 WT/VGAT(-) mice
  criterion: A claim of absence, judged on the paper's test. As fig2b-ac-silencing in WT/VGAT(-) mice.
    Reproduced when neither paired t-test has p < 0.05, not reproduced when either has. The differences
    are reported either way. Open detail S.
- id: ed4ef-ac-silencing-after-correct
  statement: With auditory cortex silenced, VGAT(+) mice are less likely to be correct after a correct
    trial. In control mice the laser goes with a difference too, which Extended Data Figure 4f shows as an
    increase.
  source: Extended Data Figure 4e and 4f
  quote: Mean performance (fraction correct) following a correct trial shown for all VGAT(+) mice during
    control and AC optogenetic perturbation blocks (N=12, paired t-test, ***p<0.001). f, Mean performance
    (fraction correct) following a correct trial shown for all wild-type (WT)/VGAT(-) mice during control
    and AC optogenetic perturbation blocks (N=9, paired t-test; *p<0.05)
  statistics:
  - about: VGAT(+) mice, laser on against off
    test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 12 VGAT(+) mice
  - about: WT/VGAT(-) mice, laser on against off
    test: paired t-test
    p: 0.05
    p_relation: "<"
    n: 9 WT/VGAT(-) mice
  criterion: Per mouse, the fraction correct on trials after a correct trial, in laser and in control
    blocks, by a two-sided paired t-test in each group (legends). Reproduced when laser is lower in VGAT(+)
    mice and higher in WT/VGAT(-) mice, both at p < 0.05; partially when only the VGAT(+) decrease holds.
    Block borders as in ed3d-omission-after-correct; open detail S.
- id: fig2j-within-trial-correction-rates
  statement: On 58% of undershoot trials mice turn the lever around about 70 ms after the first apex, and
    57% of these turn-around trials reach the zone and are rewarded.
  source: Results, Auditory cortex activity predicts undershoot behavioral adaptations, paragraph 1;
    Figure 2j
  quote: On 58% of undershoot trials (range ... 17-83%), mice turned the lever around within 70+/-1ms of
    their original apex, and a majority of these turn-around trials (57%; range ... 21-87%) entered the
    target zone and led to reward
  expected:
  - quantity: undershoot trials with a turn-around before return to home
    value: 58
    tolerance: 5.8
    unit: percent
  - quantity: turn-around trials that enter the zone
    value: 57
    tolerance: 5.7
    unit: percent
  - quantity: time from the original apex to the turn-around
    value: 70
    tolerance: 7
    unit: ms
  criterion: Undershoot trials whose lever, after a first apex short of the zone, moves back toward the zone
    before returning home (Results). Tolerances are 10%, as the ranges are spreads across mice and not
    errors of the mean; for the 70 ms, 10% is used because the paper does not say what its +/- 1 ms is
    taken over. Reproduced when both percentages are within tolerance under one reading; the time is
    judged with them, and a miss on it alone makes the outcome partial. Open, (1) the average, read as (a)
    the mean over mice or (b) all trials pooled; (2) how an apex and a turn-around are detected (no
    smoothing or minimum size is given), so several detection thresholds are shown; (3) the 70 ms, read as
    (a) the time from the apex to the renewed forward movement or (b) the time to the second apex.
- id: fig2k-double-peaks-after-undershoot
  statement: Double-peaked presses are common when the first peak falls short of the zone and rare when it
    falls after zone entry.
  source: Figure 2k; Results, Auditory cortex activity predicts undershoot behavioral adaptations,
    paragraph 1
  quote: Such multi-peaked movements were rarely observed on correct trials following the zone entry apex
  statistics:
  - test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 20 mice
  criterion: Per mouse, the fraction of trials with a second peak whose first peak lies before the zone
    (undershoot) or after zone entry (correct), by a two-sided paired t-test (Figure 2k legend). Reproduced when the
    undershoot fraction is higher at p < 0.05. Peak detection as in fig2j-within-trial-correction-rates
    (open there), the same for both trial types. Open detail S.
- id: fig2f-exit-tone-responsive
  statement: On overshoot trials, 28.2% of A1 neurons (379) respond to the exit tone with an increase over
    baseline.
  source: Figure 2f; Results, Auditory cortex activity predicts overshoot behavioral adaptations,
    paragraph 2
  quote: Aligning neural activity to the exit tone on overshoot trials, we found that 28.2% of A1 neurons
    respond significantly above baseline to the exit tone (n=379, rank-sum, p<0.05)
  expected:
  - quantity: A1 neurons with an increase to the exit tone
    value: 28.2
    tolerance: 2.82
    unit: percent
  - quantity: number of these neurons
    value: 379
    tolerance: 38
    unit: neurons
  criterion: Per neuron, firing 0 to 100 ms after the exit tone against -300 to -200 ms before it, across
    overshoot trials, by a one-sided rank-sum test at p < 0.05 (Figure 2f legend; Methods, Statistical
    analyses). The percentage decides; the count is reproduced only if the same recordings are present.
    Reproduced when the percentage is within tolerance, partially when it is not but exceeds the 5% the
    test gives by chance. The denominator is not stated (379 at 28.2% implies about 1344 neurons).
    Readings, (a) every curated A1 unit of the skilled mice; (b) units with at least 10 overshoot
    trials, the minimum the Methods set for population analyses.
- id: fig2h-exit-tone-predicts-correction
  statement: More exit-tone-responsive A1 neurons fire more to the exit tone on overshoots that are
    corrected on the next trial than on those that are not. Activity before the exit tone, or at the entry
    tone of the same trials, does so in fewer neurons. The neurons favoring correction number 45.
  source: Figure 2g and 2h; Results, Auditory cortex activity predicts overshoot behavioral adaptations,
    paragraph 3
  quote: Exit-tone responsive neurons were significantly more responsive to the exit-tone on overshoot
    trials that preceded a behavioral adaptation compared to overshoot trials that were not subsequently
    corrected
  statistics:
  - about: percent of neurons favoring corrected, against non-corrected, against corrected before the exit
      tone, and against corrected at the entry tone (three comparisons)
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
  expected:
    quantity: exit-tone-responsive neurons favoring corrected trials
    value: 45
    tolerance: 4.5
    unit: neurons
  depends_on:
  - fig2f-exit-tone-responsive
  criterion: Spike counts 0 to 50 ms after the exit tone per overshoot trial, modulation index (C1 -
    C2)/(C1 + C2) of the mean counts on corrected and non-corrected trials, against 1000 permutations; a
    neuron favors a condition when its index lies beyond the 2.5th or 97.5th percentile (Methods,
    Statistical analyses, last paragraph). The controls use -50 to 0 ms before the exit tone and 0 to 50
    ms from the entry tone of the same trials (Figure 2h legend). Reproduced when the percentage favoring
    corrected exceeds the 2.5% chance level and all three comparison percentages; partially when it
    exceeds the non-corrected one only. The count of 45 is reported against its tolerance and does not
    decide, as it depends on the number of recorded units. Open details C, P and R (the rank-sum samples
    are not stated). Also open, the neurons, read as (a) the exit-tone-responsive ones (Results; 45 of
    379) or (b) all A1 neurons.
- id: fig2i-decode-correction
  statement: The exit-tone responses of single correction-favoring A1 neurons predict above chance whether
    the mouse will correct on the next trial.
  source: Figure 2i; Results, Auditory cortex activity predicts overshoot behavioral adaptations,
    paragraph 3
  quote: Using the trial-by-trial responses to the exit tone of individual neurons, we could decode whether a
    mouse would adapt its behavior significantly above chance
  statistics:
  - about: decoding of correction against shuffled labels
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig2h-exit-tone-predicts-correction
  criterion: For each correction-favoring neuron of fig2h-exit-tone-predicts-correction, a linear SVM
    (fitcecoc) on its z-scored spike count 0 to 50 ms after the exit tone, trials subsampled to equal
    numbers per condition, 80% training and 20% test, 1000 repeats, and the same with shuffled labels
    (Figure 2i legend; Methods, Decoding analyses). Reproduced when accuracy over neurons exceeds shuffled at p <
    0.05 by a two-sided rank-sum test. The neurons are chosen on the same trials that are decoded, as
    in the paper; choosing them on held-out trials is a variant. Open, the unit, read as (a) the neuron
    ("of individual neurons") or (b) the recording, with its favoring neurons as features ("averaged
    across iterations for each animal"). Open detail C.
- id: ed5b-correction-signal-at-exit-tone
  statement: The percentage of A1 neurons that signal a next-trial correction after an overshoot rises around
    the exit tone and is low before it.
  source: Extended Data Figure 5b; Results, Auditory cortex activity predicts overshoot behavioral
    adaptations, paragraph 3
  quote: Neural activity during an early phase before exit-tone playback failed to predict these across-trial
    changes in behavior, nor did neural responses aligned to the entry tone
  depends_on:
  - fig2f-exit-tone-responsive
  criterion: The permutation test of fig2h-exit-tone-predicts-correction in 50 ms windows moved in 1 ms
    steps over -250 to 250 ms around the exit tone (Extended Data Figure 5b). The paper gives no test for
    the time course. Reproduced when the curve for corrected trials peaks in a window that overlaps 0 to 50 ms,
    the window of Figure 2h, and there exceeds the curve for uncorrected trials. Open, whether a window is
    plotted at its start, center or end; all three are read. Open details C and P, and the neurons as in
    fig2h-exit-tone-predicts-correction.
- id: fig2l-entry-tone-responsive
  statement: On correct trials 414 A1 neurons respond to the entry tone with an increase in spiking.
  source: Figure 2l legend
  quote: A1 population neural response to entry tone for neurons exhibiting significant increases in spiking
    (0ms to 100ms) on correct trials (green) (n=414, rank-sum compared to baseline -300ms to -200ms, p<0.05)
  expected:
    quantity: A1 neurons with an increase to the entry tone
    value: 414
    tolerance: 41.4
    unit: neurons
  criterion: Per neuron, firing 0 to 100 ms after the entry tone against -300 to -200 ms before it, across
    correct trials, by a one-sided rank-sum test at p < 0.05 (legend; Methods, Statistical analyses).
    Reproduced when the count is within tolerance. The percentage of recorded A1 neurons is reported too,
    as the count depends on how many units are present; the paper gives no percentage.
- id: fig2n-omission-responses
  statement: On undershoot trials, A1 responses gather in a window of -75 to +75 ms around the initial apex,
    when the tone would have been heard, and 235 neurons have increased activity there.
  source: Figure 2l and 2n; Results, Auditory cortex activity predicts undershoot behavioral adaptations,
    paragraph 1
  quote: Within this window, we identified a substantial population of A1 neurons that exhibited enhanced
    activity around the initial peak of the mouse’s lever press on undershoot trials (n=235)
  expected:
    quantity: A1 neurons with enhanced activity around the undershoot apex
    value: 235
    tolerance: 23.5
    unit: neurons
  criterion: Per neuron, spike counts in 50 ms bins moved in 10 ms steps from -500 to 500 ms around the
    first undershoot apex, whether or not it is corrected later, each against baseline by a one-sided
    rank-sum test at p < 0.05 (Methods, Statistical analyses; Figure 2l to 2n legends). Reproduced when
    the share of neurons with an increase is highest in a bin within -75 to +75 ms and the count is within
    tolerance; partially when only the first holds. Open, (1) the baseline, read as (a) -300 to -200 ms
    before the apex, the window of Figure 2f and 2l, or (b) the same span before trial start; (2) the
    selection of the 235, read as (a) neurons with a significant bin in -75 to +75 ms, or (b) those whose
    peak response in the analysis also falls there (Figure 2n legend, "exhibiting peak responses between").
- id: fig2p-omission-predicts-within-trial-correction
  statement: More omission-responsive A1 neurons fire more around the apex on undershoots that are corrected
    within the trial than on uncorrected ones, while activity before the movement does not depend on
    correction.
  source: Figure 2p; Results, Auditory cortex activity predicts undershoot behavioral adaptations,
    paragraph 1
  quote: exhibited significantly elevated activity at the time of sound omission on within-trial corrected
    trials relative to uncorrected trials
  statistics:
  - about: percent of neurons favoring corrected, against uncorrected and against corrected before
      movement
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig2n-omission-responses
  criterion: The modulation index and permutation test of fig2h-exit-tone-predicts-correction (Methods,
    Statistical analyses, last paragraph), on undershoots corrected within the trial (reaching the zone before the
    return home) against uncorrected ones, for the neurons of fig2n-omission-responses. Reproduced when
    the percentage favoring corrected exceeds the 2.5% chance level, the uncorrected percentage and the
    pre-movement percentage; partially when it exceeds only the uncorrected one. The two controls are
    reported against 2.5%. Open details P and R. Also open, (1) the count window, read as (a) -75 to +75
    ms around the apex (Results, "Within this window") or (b) 0 to 50 ms as in Figure 2h; (2) the
    pre-movement window, read as (a) -350 to -200 ms before the apex, as in Extended Data Figure 5d, or (b)
    a window of equal length that ends at trial start.
- id: ed5c-within-trial-time-course
  statement: The percentage of A1 neurons that favor corrected undershoots rises around the apex, and again
    at the time of the entry tone the correction produces.
  source: Extended Data Figure 5c; Results, Auditory cortex activity predicts undershoot behavioral
    adaptations, paragraph 1
  quote: strong activity during within-trial corrected omission trials does not reflect a global change in
    neuronal excitability, but instead is specific for the moment of error
  depends_on:
  - fig2n-omission-responses
  criterion: The sliding analysis of ed5b-correction-signal-at-exit-tone around the undershoot apex, -200
    to 300 ms (Extended Data Figure 5c). The paper gives no test for the time course. Reproduced when the
    mean of the corrected curve over -75 to +75 ms exceeds both the uncorrected curve there and the
    corrected curve before -75 ms. The second rise is reported with the entry tone times. Open,
    whether "corrected" means within the trial (Results, which cite the panel for within-trial
    correction) or on the next trial (legend, "Same analysis as in (b)"); both are run. Open detail P.
- id: ed5d-omission-predicts-next-trial
  statement: After undershoots left uncorrected, more A1 neurons fire more around the apex when the next
    trial is corrected than when it is not.
  source: Extended Data Figure 5d; Results, Auditory cortex activity predicts undershoot behavioral
    adaptations, paragraph 1
  quote: with larger responses at the moment of omitted feedback during uncorrected undershoot trials that
    precede behavioral corrections on the next trial
  statistics:
  - about: percent of neurons favoring next-trial correction, against uncorrected and against the
      pre-undershoot window
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
  criterion: The permutation test of fig2h-exit-tone-predicts-correction on undershoots without a
    within-trial correction, spike counts -75 to +75 ms around the apex, control window -350 to -200 ms
    before it (Extended Data Figure 5d legend). Reproduced when the percentage favoring corrected exceeds
    the 2.5% chance level and both other percentages; partially when it exceeds only the uncorrected one.
    Open details C, P and R. Also open, the neurons, read as (a) the omission-responsive ones of
    fig2n-omission-responses or (b) all A1 neurons (legend, "percent of neurons").
- id: ed5e-omission-neurons-not-motor
  statement: Neurons that respond to tone omission are not active when mice start a press on correct trials,
    so their activity is separable from movement.
  source: Extended Data Figure 5e and Figure 2q; Results, Auditory cortex activity predicts undershoot
    behavioral adaptations, paragraph 1
  quote: neurons were not active during windows preceding non-corrective lever movements (i.e. trial
    initiation on correct presses), indicating that their activity is dissociable from motor execution
  depends_on:
  - fig2n-omission-responses
  criterion: A claim of absence for which the paper names no test; it shows trial-averaged PSTHs aligned
    to the start of correct trials, -300 to 300 ms. Judged with the paper's own response test (one-sided
    rank-sum against baseline, p < 0.05; Methods, Statistical analyses) on the neurons of
    fig2n-omission-responses. Open, the window, read as (a) the 75 ms before trial start ("windows
    preceding"), or (b) -75 to +75 ms around it, the window of the omission response; and the level,
    read as (a) per neuron, the share with an increase, which should not exceed the test's 5%, or (b)
    across neurons, the mean rate in the window against baseline. Reproduced when no increase is found.
    The outcome rests on an assumption, and the size of the response relative to that at the undershoot
    apex is reported.
- id: fig2r-distinct-error-populations
  statement: A1 neurons that respond to overshoots and those that respond to undershoots hardly overlap; 34
    neurons do both.
  source: Figure 2r; Results, Auditory cortex activity predicts undershoot behavioral adaptations,
    paragraph 2
  quote: auditory cortex neurons encoding overshoot and undershoot errors are almost completely
    nonoverlapping
  expected:
    quantity: neurons in both populations
    value: 34
    tolerance: 3.4
    unit: neurons
  depends_on:
  - fig2f-exit-tone-responsive
  - fig2n-omission-responses
  criterion: The intersection of the neurons of fig2f-exit-tone-responsive and
    fig2n-omission-responses (Figure 2r). Reproduced when 34 is matched within tolerance. If the two
    populations differ in size from 379 and 235, the shares 34/379 (9.0%) and 34/235 (14.5%) are compared
    in the same way, at 10%. Partially reproduced when neither fits but fewer than half of either
    population is shared. The overlap expected by chance is reported; the paper gives none.
- id: fig3b-m2-silencing
  statement: Silencing M2 during presses lowers the performance of VGAT-ChR2-EYFP mice compared with the
    blocks before and after.
  source: Figure 3b; Results, Secondary motor cortex encodes acoustic errors, paragraph 2
  quote: We found that M2 was critical for the successful execution of the task
  statistics:
  - about: silencing against pre-silencing blocks
    test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 4 VGAT(+) mice
  - about: silencing against post-silencing blocks
    test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 4 VGAT(+) mice
  criterion: As fig2b-ac-silencing, with M2 laser blocks (Figure 3b legend). Reproduced when silencing is below
    both the preceding and the following control blocks at p < 0.05, partially when below one. Open
    detail S.
- id: ed6d-m2-laser-control
  statement: The same laser over M2 does not change performance in mice without the opsin.
  source: Extended Data Figure 6d
  quote: perturbation blocks and the control blocks surrounding the perturbation blocks, (N=4, paired t-test;
    n.s. not-significant)
  statistics:
  - about: silencing against pre-silencing, and against post-silencing blocks
    test: paired t-test
    p: 0.05
    p_relation: ">"
    n: 4 WT/VGAT(-) mice
  criterion: A claim of absence, judged on the paper's test. Reproduced when neither paired t-test (laser
    against preceding, laser against following control blocks) has p < 0.05 in WT/VGAT(-) mice (legend);
    not reproduced when either has. The differences are reported, as four mice give little power. Open
    detail S.
- id: ed6ef-m2-silencing-after-correct
  statement: With M2 silenced, VGAT(+) mice are less likely to be correct after a correct trial; control mice
    do not change.
  source: Extended Data Figure 6e and 6f
  quote: Mean performance (fraction correct) following a correct trial shown for all VGAT(+) mice during
    control and M2 optogenetic perturbation blocks (N=4, paired t-test, ***p<0.001)
  statistics:
  - about: VGAT(+) mice, laser on against off
    test: paired t-test
    p: 0.001
    p_relation: "<"
    n: 4 VGAT(+) mice
  - about: WT/VGAT(-) mice, laser on against off
    test: paired t-test
    p: 0.05
    p_relation: ">"
    n: 4 WT/VGAT(-) mice
  criterion: As ed4ef-ac-silencing-after-correct, with M2 laser blocks (legends). Reproduced when the laser
    lowers the value in VGAT(+) mice at p < 0.05 and the control mice show no difference at that level;
    partially when only the first holds. Open detail S.
- id: ed7a-m2-activity-around-trial-start
  statement: M2 activity as a population peaks around trial start, while single neurons peak at many
    different times and either rise or fall.
  source: Extended Data Figure 7a and Figure 3d; Results, Secondary motor cortex encodes acoustic errors,
    paragraph 2
  quote: While population activity peaked around trial onset, individual M2 neurons exhibited diverse
    task-related modulation patterns, including both increases and decreases in activity
  criterion: Each M2 neuron's PSTH on correct trials, -500 to 500 ms around trial start (Extended Data
    Figure 7a), PSTHs as in the Methods. The paper gives no test and no bin width for the histogram of
    peak times. Reproduced when the fullest bin of that histogram lies within 100 ms of trial start (a
    limit set here for "around", with 50 ms bins), and both rising and falling neurons are found by the
    paper's rank-sum test (0 to 100 ms against -300 to -200 ms, p < 0.05, each direction) beyond the 5%
    chance level. Neurons with 676 units from 9 recordings in the paper. Open detail T.
- id: ed7c-passive-tone-responses-gated
  statement: 145 M2 neurons respond at short latency to tones played passively, and these responses are almost
    absent when the same tone is heard during behavior.
  source: Extended Data Figure 7b and 7c; Results, Secondary motor cortex encodes acoustic errors,
    paragraph 2
  quote: Many M2 neurons (n=145, rank-sum, p<0.05) have rapid, short-latency responses to passive tones
    presented outside of the context of behavior ... However, these transient sound-evoked responses in M2
    are almost completely gated off during behavior
  expected:
    quantity: M2 neurons responsive to passive tones
    value: 145
    tolerance: 14.5
    unit: neurons
  criterion: Per M2 neuron, a one-sided rank-sum test of firing after the passive 16 kHz tone against
    baseline at p < 0.05, then the same neurons aligned to the entry tone in behavior (Extended Data
    Figure 7c). Windows are not given for M2; 0 to 100 ms against -300 to -200 ms is taken from the paper's
    tone analyses in A1 (Figure 2f and 2l). Gating has no test in the paper. It is judged present when, over
    the responsive neurons, the increase over baseline in 0 to 100 ms is smaller in behavior than
    passively (two-sided rank-sum, p < 0.05), and almost complete when the increase in behavior is not
    itself significant. Reproduced when the count is within tolerance and gating is almost complete;
    partially when gating is present but the rest fails. Open, whether the baseline before the tone in
    behavior, which falls within the movement, is the one used; a baseline before trial start is the
    second reading.
- id: fig3e-m2-sustained-error-activity
  statement: 158 M2 neurons show a sustained increase in firing after errors, some preferring overshoots and
    some undershoots.
  source: Figure 3e; Results, Secondary motor cortex encodes acoustic errors, paragraph 2
  quote: neurons (n=158, rank-sum test, p<0.05) displays a more sustained increase following errors, with
    individual neurons preferring different error types
  expected:
    quantity: M2 neurons with a sustained increase after errors
    value: 158
    tolerance: 15.8
    unit: neurons
  criterion: Reproduced when the count is within tolerance under one reading and neurons that prefer each
    error type are found. Open, the windows and the comparison; the paper gives only a rank-sum test at p <
    0.05. Readings, (a) firing from the error feedback (exit tone, or undershoot apex) to the next trial
    start against the baseline -300 to -200 ms before the feedback (Figure 2f), increase after either
    error type; (b) the same with the inter-trial interval, from the lever's return home to the next
    trial start (Results, "during the inter-trial interval following an error"); (c) overshoot against
    undershoot trials in the interval of (b). The percentage of recorded M2 neurons is reported with each
    count.
- id: fig3f-m2-decodes-error-type
  statement: The type of the last error can be decoded above chance from M2 population activity before the next
    trial starts.
  source: Figure 3f; Results, Secondary motor cortex encodes acoustic errors, paragraph 2
  quote: error type could be decoded significantly above chance based on neural activity during the
    inter-trial interval following an error
  statistics:
  - about: decoding against shuffled labels
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 9 recordings
  criterion: Per recording, a linear SVM (fitcecoc) on z-scored spike counts of the M2 neurons, overshoot
    against undershoot, trials subsampled to equal numbers, 80% training and 20% test, 1000 repeats, with
    shuffled labels as chance (Methods, Decoding analyses). Reproduced when accuracy exceeds shuffled at p
    < 0.05 by a two-sided rank-sum test over recordings. The Methods say time bins are given in the
    legends, and this legend gives none. Readings, (a) one count per neuron over the interval from the
    lever's return home to the next trial start; (b) from the error feedback to the next trial start.
- id: ed7d-licking-same-after-errors
  statement: Lick rate after overshoots and after undershoots does not differ, so licking does not explain the
    M2 difference between error types.
  source: Extended Data Figure 7d; Results, Secondary motor cortex encodes acoustic errors, paragraph 2
  quote: Average licking rate PSTHs aligned to overshoot and undershoot errors. (ranksum, n.s.
    not-significant)
  statistics:
  - test: Wilcoxon rank-sum
    p: 0.05
    p_relation: ">"
  criterion: A claim of absence, judged on the paper's test. Lick rate aligned to the error feedback,
    overshoot against undershoot, by a two-sided rank-sum test; reproduced when p is not below 0.05, not
    reproduced when it is. Open, the window and the samples. The plot runs from -50 to 100 ms. Readings, (a)
    one mean rate per recording, 0 to 100 ms after feedback; (b) time bins of the mean PSTHs in that
    window; (c) single trials. The difference is reported under each.
- id: fig3h-m2-planning-by-zone
  statement: M2 population activity separates the three target zones along the top component of activity
    before the press, with zones 1, 2 and 3 in order.
  source: Figure 3h and 3i; Results, Acoustic error feedback selectively impacts M2 dynamics for motor
    planning, paragraph 1
  quote: distinct neural trajectories for each target were offset from one another within 3-dimensional PC
    space (47% variance explained, top 3 PCs), not only during movement execution but also during the period
    prior to movement onset
  statistics:
  - about: projection values, each pair of zones
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
  expected:
    quantity: variance explained by the top 3 PCs of the trial-aligned three-zone data
    value: 47
    tolerance: 4.7
    unit: percent
  criterion: Three-zone PSTHs of M2 (676 neurons in the paper). For the variance, -500 to +1000 ms around
    trial start (Figure 3g). For the planning component, PCA on -1000 to -300 ms before trial start, with
    held-out halves projected on PC1 over 1000 splits (Figure 3h; Methods, Principal Component Analysis).
    Reproduced when the variance is within tolerance, the zones are ordered 1, 2, 3 along PC1 and all
    three pairs differ at p < 0.05; partially when the pairs differ in order but the variance is off. The
    window of the component is read from the axis of Figure 3h; the Methods give -1000 to -300 ms for the
    PLS analysis. Open details R (runs, or the 70 time bins of the window, "over full analysis window"), T,
    V and Z.
- id: fig3l-m2-planning-graded
  statement: With presses split into nine microzones, the M2 pre-press projection grows linearly with press
    amplitude (R2 = 0.93).
  source: Figure 3j to 3l; Results, Acoustic error feedback selectively impacts M2 dynamics for motor
    planning, paragraph 1
  quote: revealed a finely graded, linear organization of neural activity as a function of lever-press
    magnitude (29.4% variance explained, top 3 PCs
  statistics:
  - about: regression of mean projection on microzone
    test: linear regression
    statistic: R2 = 0.93
    p: 0.001
    p_relation: "<"
    n: 9 microzones
  expected:
  - quantity: R2 of mean pre-trial projection on microzone
    value: 0.93
    tolerance: 0.093
  - quantity: variance explained by the top 3 PCs of the trial-aligned nine-microzone data
    value: 29.4
    tolerance: 2.94
    unit: percent
  criterion: As fig3h-m2-planning-by-zone with nine microzones; the mean projection of each microzone over
    -1000 to -300 ms is regressed on its number, 1 to 9 (Figure 3k and 3l). Reproduced when R2 is within
    tolerance with p < 0.05 and the variance is within tolerance; partially when only the regression
    holds. Open details T, V and Z.
- id: fig3o-m2-error-deflections-away
  statement: For presses that end in the zone 2 range, feedback moves M2 along the planning axis toward
    longer presses after undershoots and toward shorter presses after overshoots, while the entry tone on
    correct trials has little effect.
  source: Figure 3o; Results, Acoustic error feedback selectively impacts M2 dynamics for motor planning,
    paragraph 3
  quote: Following the exit tone on overshoot errors, activity was rapidly displaced toward the neural state
    associated with shorter press amplitudes. Conversely, the timepoint of initial apex during undershoot
    trials (i.e., omission of a tone) induced a rapid shift toward neural states corresponding to longer
    presses. Hearing only the entry tone on correct trials had a negligible effect
  statistics:
  - about: undershoot, correct and overshoot projections, each pair
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
  depends_on:
  - fig3l-m2-planning-graded
  criterion: Planning axis, PC1 of M2 PSTHs -540 to -290 ms before trial start over the amplitude
    conditions, refitted on 1000 bootstrap samples of the neurons. PSTHs -125 to +125 ms around feedback
    (entry tone on correct, exit tone on overshoot, first apex on undershoot trials, the last moved
    75 ms earlier), scaled with the training mean and SD, are projected on it (Methods, Principal
    Component Analysis; Statistical analyses). All presses peak in the zone 2 range, with targets 2, 1
    and 3. PC1 is signed so that longer presses are positive. Reproduced when after feedback undershoot
    lies above correct and overshoot below it, each pair at p < 0.05, and each error's projection moves
    in its direction from before to after feedback; partially when only the undershoot and overshoot
    order holds. The shift on correct trials is reported, as the paper gives no test for "negligible". Open, (1) what is tested, read as (a) the bootstrap values at +125 ms, where
    Figure 3o draws the stars, (b) their mean over 0 to 125 ms, or (c) the time bins of 0 to 125 ms; (2)
    the amplitude conditions of the axis, read as (a) nine microzones or (b) three zones. Open details T
    and Z.
- id: fig3p-m2-error-deflections-toward
  statement: When mice aimed for zone 2 but landed in zone 1 or 3, feedback moves M2 planning activity back
    toward intermediate presses, so undershoots and overshoots end at similar values.
  source: Figure 3p; Results, Acoustic error feedback selectively impacts M2 dynamics for motor planning,
    paragraph 3
  quote: error-aligned deflections shifted M2 planning dynamics back toward intermediate sized movements,
    consistent with behavioral updating in the opposite direction
  statistics:
  - about: undershoot against overshoot projection after feedback
    test: Wilcoxon rank-sum
    p: 0.05
    p_relation: ">"
  depends_on:
  - fig3o-m2-error-deflections-away
  criterion: As fig3o-m2-error-deflections-away, for presses with target zone 2 that peak in zone 1
    (undershoot) or zone 3 (overshoot). Before feedback overshoot lies above undershoot (Figure 3p).
    Reproduced when undershoot rises, overshoot falls, and the paper's rank-sum test after feedback gives
    no difference (p not below 0.05); partially when the gap shrinks but the test still finds one. The
    sizes of both shifts are reported. Open, the same details as in fig3o-m2-error-deflections-away.
- id: ed8-errors-spare-execution-axes
  statement: Error feedback does not change the execution-related components of M2 activity (PC1, PC2 and
    PC4 of trial-aligned activity).
  source: Extended Data Figure 8f to 8h and 8j to 8l; Results, Acoustic error feedback selectively impacts
    M2 dynamics for motor planning, paragraph 3
  quote: execution-related dimensions of neural activity were not impacted by acoustic feedback and
    displayed equivalent dynamics for the course of the entire trial
  depends_on:
  - fig3l-m2-planning-graded
  criterion: A claim of absence for which the paper names no test; it shows curves with 95% bootstrap
    intervals. Execution axes, PC1, PC2 and PC4 of the microzone PSTHs -500 to +1000 ms around trial start.
    Undershoot, correct and overshoot PSTHs, from -200 ms before trial start to the 90th percentile of trial
    duration in 200 bins, smoothed with a 30-bin Gaussian (Methods, Trial-duration normalization), are
    projected on them, for the trial groups of fig3o-m2-error-deflections-away (f to h) and
    fig3p-m2-error-deflections-toward (j to l). Open, how equivalence is judged. Readings, (a) the
    95% intervals of the outcomes overlap from the feedback time to trial end; (b) the rank-sum test of
    Figure 3o on the feedback-aligned projection finds no difference. Reproduced when no difference is
    found. The paper allows for divergence from "slight differences in movement durations" (legend of
    Extended Data Figure 8a), so where in the trial curves separate is reported, with the size of the
    separation next to that on the planning axis. The outcome rests on an assumption. Also open, whether
    "kernel of width 30 bins" is the sigma or the full width.
- id: ed9-deflections-in-single-mice
  statement: The deflections along the planning axis after feedback are seen in single M2 recordings.
  source: Extended Data Figure 9a
  quote: Acoustic feedback interacts with M2 planning dynamics robustly across single animals
  depends_on:
  - fig3o-m2-error-deflections-away
  criterion: The analysis of fig3o-m2-error-deflections-away in each M2 recording with at least 10 trials
    per condition (legend; four mice are shown). The paper gives no test per mouse. A recording shows the
    effect when, from before to after feedback, undershoot moves toward longer and overshoot toward
    shorter presses and the change exceeds the bootstrap 95% interval. Reproduced when all qualifying
    recordings show it, partially when more than half do. Open, the times compared, read as (a) 0 and
    +125 ms or (b) the means of -125 to 0 and 0 to +125 ms.
- id: ed10-execution-axes-single-mice
  statement: In single M2 recordings, too, error feedback does not change the execution axes.
  source: Extended Data Figure 10
  quote: Acoustic errors do not modulate execution dimensions of M2 activity at the single mouse level
  depends_on:
  - ed8-errors-spare-execution-axes
  criterion: The analysis and readings of ed8-errors-spare-execution-axes on PC1 and PC2, in each M2 recording
    with at least 10 trials per condition (legend). A claim of absence with no test in the paper.
    Reproduced when no recording shows a difference, partially when more than half show none. The outcome
    rests on the assumption named there.
- id: fig4e-a1-planning-graded
  statement: A1 activity before the press also varies linearly with the amplitude of the coming press (R2 =
    0.96).
  source: Figure 4d and 4e; Results, Auditory cortex and M2 share experience-dependent manifold
    geometries, paragraph 3
  quote: Doing so revealed a finely graded, linear organization of neural activity as a function of future
    lever-press magnitude, reminiscent of motor planning signals observed in M2
  statistics:
  - about: regression of mean projection on microzone
    test: linear regression
    statistic: R2 = 0.96
    p: 0.001
    p_relation: "<"
    n: 9 microzones
  expected:
    quantity: R2 of mean pre-trial projection on microzone, A1
    value: 0.96
    tolerance: 0.096
  criterion: As the regression of fig3l-m2-planning-graded, in A1 (Figure 4c to 4e). Reproduced when R2 is
    within tolerance (at most 1) with p < 0.05. Open details T and Z.
- id: fig4h-top-components-variance
  statement: The top 4 principal components of nine-microzone activity explain 27.89% of variance in A1 and
    33.7% in M2, and evolve in parallel in the two areas before and during the press.
  source: Figure 4h; Results, Auditory cortex and M2 share experience-dependent manifold geometries,
    paragraph 4
  quote: the top principal components of activity evolved in parallel with one another prior to and
    throughout behavior, consistent with coupled dynamics
  expected:
  - quantity: variance explained by the top 4 PCs, A1
    value: 27.89
    tolerance: 2.789
    unit: percent
  - quantity: variance explained by the top 4 PCs, M2
    value: 33.7
    tolerance: 3.37
    unit: percent
  criterion: PCA per area on nine-microzone PSTHs, -500 to +1000 ms around trial start (Figure 4f and 4h;
    1164 A1 and 632 M2 neurons in the paper). Reproduced when both percentages are within tolerance,
    partially when one is. The paper measures no parallel course for single components, so the correlation
    of each pair of components (PC1 to PC4, A1 with M2, signs aligned) is reported and does not decide;
    ed13-cca-shared-space tests the shared dynamics. Open details T, V and Z.
- id: ed11-structure-in-single-mice
  statement: The offset of the three zones in low-dimensional activity is present in single recordings from
    M2 and from A1.
  source: Extended Data Figure 11
  quote: Low-dimensional dynamics and planning-related structure are conserved across individual mice
  criterion: PCA of three-zone PSTHs (-500 to +1000 ms around trial start) in each recording (9 from M2 and
    15 from A1 are shown). The paper gives no measure or test. From the figure, whose third axis is PC3 in
    some recordings and PC4 in others, a recording has the structure when the mean projections of the
    zones over the window are in the order 1, 2, 3 (or the reverse) on PC3 or on PC4. Two components
    and two directions make this likely by chance (each ordering has probability 1/3), so the share of
    recordings is given with that chance level. Reproduced when at least 90% of the recordings have it
    in each area, partially when more do than expected by chance (one-sided binomial test, p < 0.05). The
    measure is an assumption. Open details T and Z.
- id: ed12-a1-deflections-delayed
  statement: Error feedback also moves A1 activity along its planning axis, but only after a delay of about
    80 to 100 ms, later than in M2.
  source: Extended Data Figure 12; Results, Auditory cortex and M2 share experience-dependent manifold
    geometries, paragraph 4
  quote: These deflections emerged with a delay of approximately 80-100 milliseconds, consistent with updated
    motor plans arising first in M2 and then being routed to A1
  depends_on:
  - fig3o-m2-error-deflections-away
  criterion: The analysis of fig3o-m2-error-deflections-away and fig3p-m2-error-deflections-toward in A1
    neurons with at least 10 trials per condition (852 in the paper), from -100 to 200 ms around feedback
    (Extended Data Figure 12). Reproduced when undershoot ends above overshoot in panel a, the gap closes
    in panel b, and the delay lies in 80 to 100 ms widened by 10% of each bound (72 to 110 ms); partially
    when the deflections are there and later than in M2 but outside that range. Open, (1) what the delay
    is relative to, read as (a) the feedback or (b) the same onset in M2 (legend title, "with a delay
    relative to M2"); (2) how an onset is measured, which the paper does not say, read as (a) the first bin
    after which the 95% intervals of undershoot and overshoot stay apart, or (b) the first bin at which
    each error's curve leaves the 95% interval of its value at feedback. The other open details of
    fig3o-m2-error-deflections-away apply.
- id: ed13-cca-shared-space
  statement: Canonical correlation analysis finds a space shared by A1 and M2; A1 activity in its top four
    dimensions predicts M2 activity for a held-out amplitude (mean R2 = 0.96).
  source: Methods, Canonical Correlation Analysis of shared population dynamics across brain regions,
    paragraph 3; Figure 4i and Extended Data Figure 13a and 13b
  quote: The mean crossvalidated R2 across conditions was used to assess the generalizability of the shared
    subspace between A1 and M2 (mean R2 = 0.96)
  expected:
    quantity: mean cross-validated R2, M2 canonical activity from A1 canonical activity
    value: 0.96
    tolerance: 0.096
  criterion: Nine-microzone PSTHs of all trials (no resampling), PCA per area to 15 (A1) and 17 (M2) PCs,
    canoncorr on the scores, top four canonical dimensions; with one microzone held out in turn, CCA and
    a linear regression from A1 to M2 canonical activity are fitted on the rest and R2 is taken on the
    held-out one (Methods). Reproduced when the mean R2 is within tolerance (at most 1). The paper picked
    15 and 17 by the highest leave-one-out correlation over 5 to 20 PCs; the pair chosen that way on the
    data is a variant. Open, how R2 is averaged over four dimensions, read as (a) the mean of the
    per-dimension R2 or (b) one R2 on all dimensions pooled; and whether PCA is refitted without the
    held-out microzone, as in the first cross-validation. Open details T and Z.
- id: ed13c-planning-pc-in-shared-axes
  statement: In both areas the planning component, PC3, is spread over the first two canonical dimensions.
  source: Extended Data Figure 13c; Results, Auditory cortex and M2 share experience-dependent manifold
    geometries, paragraph 5
  quote: In both A1 and M2, dynamics related to motor planning (originally PC3 in each region) were
    distributed across the top two canonical axes
  depends_on:
  - ed13-cca-shared-space
  criterion: The angle between each of PCs 1 to 10 and each of the four canonical dimensions, per area, in the
    CCA of ed13-cca-shared-space (Extended Data Figure 13c). Reproduced when, in both areas, the two
    smallest of PC3's four angles are with dimensions 1 and 2; partially when in one area. If the
    component ordered by press amplitude is not PC3 in the data, that component is used and this is said.
    Open, how the angle is computed. Readings, (a) between the PC and the canonical weight vector in PC
    space; (b) from the correlation of the PC scores with the canonical scores.
- id: fig4j-a1-m2-procrustes
  statement: The three-dimensional trajectories of A1 and M2 align closely (Procrustes distance 0.18), better
    than when the time bins of M2 are shuffled.
  source: Figure 4j and Extended Data Figure 14a; Results, Auditory cortex and M2 share
    experience-dependent manifold geometries, paragraph 5
  quote: This analysis revealed that the distance score between the representations was low despite
    restricting the alignment to only the top dimensions (0.18 +/- 0.001 distance score)
  statistics:
  - about: aligned A1 and M2 against time-shuffled M2 (Extended Data Figure 14a)
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 20 data splits
  expected:
    quantity: Procrustes distance, A1 to M2
    value: 0.18
    tolerance: 0.018
  criterion: Procrustes as in the shared methods, nine microzones, 20 random halves, reference M2. The
    tolerance is 10% and not the paper's SD, as 0.001 is finer than the two decimals of the score itself.
    Shuffled scores permute the time bins of each condition's M2 trajectory after PCA (Methods,
    Procrustes Alignment, paragraph 4). Reproduced when the mean score is within tolerance and below the
    shuffled scores at p < 0.05 by a two-sided rank-sum test over splits; partially when only the
    comparison holds. The Methods align shuffled M2 "to the unshuffled A1", so the reference there may
    be A1; both are run. Open details T and Z.
- id: fig4n-ac-silencing-deforms-m2
  statement: M2 activity aligns with intact A1 when auditory cortex is active (0.13) and much less when it
    is silenced (0.53).
  source: Figure 4l to 4n; Results, Auditory cortex and M2 share experience-dependent manifold geometries,
    paragraph 6
  quote: Procrustes aligned 3D neural manifolds (0.53 score +/- 0.041), intact A1 (green) vs. M2 with AC
    silenced (purple). Reference region ... intact A1
  statistics:
  - about: score with laser off against laser on
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 20 data splits
  expected:
  - quantity: Procrustes distance, intact A1 to M2, laser off
    value: 0.13
    tolerance: 0.014
  - quantity: Procrustes distance, intact A1 to M2, laser on
    value: 0.53
    tolerance: 0.041
  criterion: Procrustes as in the shared methods, with the three zones in place of microzones (Methods,
    Procrustes Alignment, paragraph 5), M2 of VGAT(+) mice in control and in AC laser blocks, reference
    intact A1 of the skilled mice, 20 random halves of trials. Tolerances are the paper's SDs. Reproduced
    when both scores are within tolerance and laser on is higher at p < 0.05 by a two-sided rank-sum test
    over splits; partially when only the comparison holds. The trial counts of the two laser conditions
    are reported, as fewer trials alone raise the score; a variant equalizes them. Open details T and Z.
- id: ed14b-silencing-affects-all-components
  statement: Silencing auditory cortex raises the misfit between A1 and M2 on each of the three components,
    both execution and planning.
  source: Extended Data Figure 14b; Results, Auditory cortex and M2 share experience-dependent manifold
    geometries, paragraph 6
  quote: latent dynamics, affecting dimensions related to both motor planning and motor execution
  statistics:
  - about: residual on PC1, PC2 and PC3, laser on against off, each
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 20 data splits
  depends_on:
  - fig4n-ac-silencing-deforms-m2
  criterion: From the alignments of fig4n-ac-silencing-deforms-m2, the residual on each of the three
    dimensions per split, laser on against off, by a two-sided rank-sum test (Extended Data Figure 14b
    legend). Reproduced when laser on is higher at p < 0.05 for all three, partially for one or two. Open, the
    form of the residual (a.u.), read as (a) the sum of squared differences over time and conditions, or
    (b) the mean absolute difference.
- id: ed15g-laser-without-opsin
  statement: In mice without the opsin the laser over auditory cortex leaves M2 aligned with intact A1 (0.13
    off, 0.17 on), far better than in silenced VGAT(+) mice.
  source: Extended Data Figure 15e to 15g; Results, Auditory cortex and M2 share experience-dependent
    manifold geometries, paragraph 6
  quote: Laser stimulation of auditory cortex in mice not expressing opsins resulted in no perturbation of
    the low-dimensional M2 manifold
  statistics:
  - about: laser off, VGAT(+) against WT
    test: Wilcoxon rank-sum
    p: 0.05
    p_relation: ">"
    n: 20 data splits
  - about: laser on, VGAT(+) against WT
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 20 data splits
  expected:
  - quantity: Procrustes distance, intact A1 to M2 of WT mice, laser off
    value: 0.13
    tolerance: 0.013
  - quantity: Procrustes distance, intact A1 to M2 of WT mice, laser on
    value: 0.17
    tolerance: 0.032
  depends_on:
  - fig4n-ac-silencing-deforms-m2
  criterion: As fig4n-ac-silencing-deforms-m2 in WT/VGAT(-) mice. Tolerances are the larger of the paper's SD
    (0.011 and 0.032) and 10%. The tests are those of Extended Data Figure 15g, two-sided rank-sum over
    splits. Reproduced when both scores are within tolerance, laser-off scores do not differ between
    genotypes (p not below 0.05) and laser-on scores are lower in WT mice at p < 0.05; partially when
    only the last holds. The paper does not test laser on against off within WT mice; that comparison is
    shown as a variant, as it bears on "no perturbation" most directly.
- id: ed15b-silencing-acts-at-trial-start
  statement: The effect of silencing auditory cortex on M2 begins right after the laser comes on at trial
    start, before any tone.
  source: Extended Data Figure 15a to 15c; Results, Auditory cortex and M2 share experience-dependent
    manifold geometries, paragraph 6
  quote: The effect of auditory cortex silencing was not constrained to moments of acoustic feedback, but
    began immediately after laser activation at trial initiation
  criterion: M2 PSTHs on AC laser trials aligned to trial start (533 neurons in the paper), as in Extended
    Data Figure 15a,b, which show a fall in the population rate after trial start. The paper gives no
    test and no comparison with laser-off trials. Judged on the neurons' mean rates 0 to 100 ms after
    trial start against -300 to -200 ms before it, the windows of Figure 2f, by a two-sided rank-sum
    test; reproduced when the rate falls at p < 0.05. The time of the entry tone relative to trial start is
    reported, as is the same measure on laser-off trials (a variant that shows whether the fall is due to
    silencing). The windows are an assumption. Open detail T, read here as the laser onset.
- id: ed15h-equal-press-amplitudes
  statement: The presses compared between laser-on and laser-off trials have equivalent amplitudes in each
    zone.
  source: Extended Data Figure 15h; Results, Auditory cortex and M2 share experience-dependent manifold
    geometries, paragraph 6
  quote: Nor could these effects be explained by overt behavioral differences across conditions, since
    analyses involved lever presses with equivalent amplitudes
  depends_on:
  - fig4n-ac-silencing-deforms-m2
  criterion: A claim of absence for which the legend names no test. The Methods' general test applies
    (two-sided rank-sum). Peak amplitude of the presses used in fig4n-ac-silencing-deforms-m2, laser on
    against off, in each zone. Reproduced when no zone differs at p < 0.05, partially when one does; the
    difference in cm is reported either way. Open detail Z.
- id: ed15i-ac-and-m2-silencing-differ
  statement: Silencing auditory cortex makes presses longer relative to the zone entry, while silencing M2
    makes them shorter.
  source: Extended Data Figure 15i; Results, Auditory cortex and M2 share experience-dependent manifold
    geometries, paragraph 6
  quote: the behavioral impact of A1 silencing was inconsistent with behavioral changes induced by M2
    inactivation
  statistics:
  - about: distance to zone entry, AC laser on against off
    test: paired t-test
    p: 0.001
    p_relation: "<"
  - about: distance to zone entry, M2 laser on against off
    test: paired t-test
    p: 0.05
    p_relation: "<"
  criterion: Per VGAT(+) mouse, the mean signed distance of the press peak to the zone entry position in
    laser and in control blocks, by a two-sided paired t-test for each area (Extended Data Figure 15i
    legend). The directions are read from the figure. Reproduced when AC silencing increases and M2
    silencing decreases the distance, both at p < 0.05; partially when one does. Open, the control blocks,
    read as (a) all laser-off blocks or (b) only those next to a laser block, as in Figure 2b. Open
    detail S.
- id: fig4r-skilled-vs-nonskilled
  statement: M2 trajectories of skilled mice align with those of mice doing a non-skilled lever task (0.13);
    A1 trajectories align much less (0.36).
  source: Figure 4p to 4r; Results, Auditory cortex and M2 share experience-dependent manifold geometries,
    paragraph 7
  quote: In contrast, A1 of non-skilled mice lacked aligned low-dimensional geometry with the skilled A1
    manifold
  statistics:
  - about: M2 score against A1 score, skilled to non-skilled
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 20 data splits
  expected:
  - quantity: Procrustes distance, skilled to non-skilled M2
    value: 0.13
    tolerance: 0.013
  - quantity: Procrustes distance, skilled to non-skilled A1
    value: 0.36
    tolerance: 0.036
  data: with_inputs
  criterion: Procrustes as in the shared methods, reference the skilled population, 20 random halves
    (Methods, Procrustes Alignment, paragraph 6). Tolerances are 10%, wider than the SDs over splits
    (0.006 and 0.019), as the amplitude groups of the non-skilled task are not defined and move the score.
    Reproduced when both scores are within tolerance and A1 is higher at p < 0.05 by a two-sided
    rank-sum test over splits; partially when only the comparison holds. Open, (1) the conditions, read as
    (a) three zones ("A similar procedure to the above") or (b) nine microzones (Extended Data Figure 16a
    to 16d); (2) how non-skilled presses, which have no zones, are grouped by amplitude, read as (a) the
    same amplitude limits as in skilled mice ("a comparable range of lever-press amplitudes") or (b)
    equal divisions of each mouse's own range. Open details T and Z. The non-skilled recordings are from
    the paper's references 12 and 30; no deposit is named.
- id: ed16ac-nonskilled-variance
  statement: In non-skilled mice the top 3 principal components explain 23.8% of variance in M2 and 26.1% in
    A1.
  source: Extended Data Figure 16a and 16c
  quote: activity onto top 3 principal components individually, 23.8% variance captured by top 3 PCs ...
    activity onto top 3 principal components individually, 26.1% variance captured by top 3 PCs
  expected:
  - quantity: variance explained by the top 3 PCs, non-skilled M2
    value: 23.8
    tolerance: 2.38
    unit: percent
  - quantity: variance explained by the top 3 PCs, non-skilled A1
    value: 26.1
    tolerance: 2.61
    unit: percent
  data: with_inputs
  criterion: As fig4h-top-components-variance, with 3 PCs, for the non-skilled recordings (1326 M2 and 409 A1
    neurons in the paper) in nine amplitude groups. Reproduced when both are within tolerance, partially
    when one is. The amplitude groups are open as in fig4r-skilled-vs-nonskilled. Open details T and V.
- id: ed16e-planning-residual
  statement: The misfit between skilled and non-skilled mice on the planning component, PC3, is larger in A1
    than in M2.
  source: Extended Data Figure 16e
  quote: residual resulting from 3D procrustes alignment of M2 (skilled/non-skilled) manifolds versus A1
    (skilled/non-skilled) manifolds, (ranksum, ***p<0.001)
  statistics:
  - test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 20 data splits
  data: with_inputs
  depends_on:
  - fig4r-skilled-vs-nonskilled
  criterion: The PC3 residual of the alignments of fig4r-skilled-vs-nonskilled, A1 against M2, by a two-sided
    rank-sum test over splits (legend). Reproduced when A1 is higher at p < 0.05. The form of the residual
    is open as in ed14b-silencing-affects-all-components, and the conditions as in
    fig4r-skilled-vs-nonskilled.
- id: ed16hi-planning-axis-absent-in-nonskilled-a1
  statement: The planning signal of skilled M2 can be read out from skilled A1 and M2 and from non-skilled
    M2, but much less from A1 of non-skilled mice.
  source: Extended Data Figure 16h and 16i; Results, Auditory cortex and M2 share experience-dependent
    manifold geometries, paragraph 7
  quote: planning-related dimensions were not detectable in the full-dimensional neural space of A1 in
    non-skilled mice
  statistics:
  - about: variance explained, non-skilled A1 against each of the other three populations
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 20 data splits
  - about: Pearson correlation, non-skilled A1 against each of the other three populations
    test: Wilcoxon rank-sum
    p: 0.001
    p_relation: "<"
    n: 20 data splits
  data: with_inputs
  criterion: Planning axis, PC1 of skilled-M2 PSTHs -1000 to -300 ms before trial start over three zones,
    on which M2 activity is projected as the reference. For each population and 20 splits, a PLS regression
    (plsregress) from the PSTHs of all neurons, -500 to +1000 ms around trial start, to the reference is
    trained on half of the trials and tested on the other half; measures are the Pearson correlation and
    the fraction of variance explained (Methods, Partial least-squares regression). Reproduced when
    non-skilled A1 is below the other three on both measures at p < 0.05 by two-sided rank-sum tests over
    splits; partially when on one measure or against two. The paper's word is "not detectable", yet
    its own figure shows values above zero, so the size is reported. Open, (1) the reference, as the text
    describes a pre-trial projection (-1000 to -300 ms) but predictors of -500 to +1000 ms, of unequal
    length. Readings, (a) skilled-M2 activity of -500 to +1000 ms projected on the pre-trial axis; (b)
    predictors and reference both from -1000 to -300 ms; (2) the number of PLS components, not given; 1 to
    10 are run (a range chosen here) and the outcome is the one they all give. Amplitude groups of the
    non-skilled task as in fig4r-skilled-vs-nonskilled.
- id: ed16jk-execution-axis-persists
  statement: The execution signal of skilled M2 can be read out from all populations, including A1 of
    non-skilled mice.
  source: Extended Data Figure 16j and 16k; Results, Auditory cortex and M2 share experience-dependent
    manifold geometries, paragraph 7
  quote: while motor execution-related activity persisted
  data: with_inputs
  depends_on:
  - ed16hi-planning-axis-absent-in-nonskilled-a1
  criterion: As ed16hi-planning-axis-absent-in-nonskilled-a1, with the execution axis, PC1 of skilled-M2
    PSTHs -500 to +1000 ms around trial start (Methods, Partial least-squares regression), so the
    reference and the predictors cover the same bins. The paper gives no test and no value in the text.
    Reproduced when, in non-skilled A1, variance explained and correlation are both higher for the
    execution than for the planning axis at p < 0.05 by a two-sided rank-sum test over splits, the
    paper's test for these measures; partially when for one. The values of all four populations are
    reported. The number of PLS components is open as there.
EOF
python tools/claims_check.py claims/zempolich-2026.yaml paper/10.64898-2026.08.02.742317.txt
grep -n -i -w rather claims/zempolich-2026.yaml; grep -n '—' claims/zempolich-2026.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la scripts | head; python3 - <<'E'
p='claims/zempolich-2026.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("chance level. Neurons with 676 units from 9 recordings in the paper. Open detail T.","chance level. The paper has 676 neurons from 9 recordings. Open detail T.")
r("push a lever from a home position into a hidden target\n# zone.","push a lever from a home position into a narrow target\n# zone.")
r("""Two components
    and two directions make this likely by chance (each ordering has probability 1/3), so the share of
    recordings is given with that chance level.""","""For
    unrelated projections this happens by chance in 5 of 9 recordings (1/3 on each component), so the
    share of recordings is given with that chance level.""")
r("""    value: 0.13
    tolerance: 0.013
  - quantity: Procrustes distance, intact A1 to M2 of WT mice, laser on""","""    value: 0.13
    tolerance: 0.011
  - quantity: Procrustes distance, intact A1 to M2 of WT mice, laser on""")
r("Tolerances are the larger of the paper's SD\n    (0.011 and 0.032) and 10%.","Tolerances are the paper's SDs.")
open(p,'w').write(s)
E
python tools/claims_check.py claims/zempolich-2026.yaml paper/10.64898-2026.08.02.742317.txt
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/zempolich-2026.yaml'))['claims']; ids=[c['id'] for c in d]
print(len(d),len(set(ids)),[k+':'+str(sum(k in c for c in d)) for k in('quote','statistics','criterion','expected','inferred','data')])
print([x for c in d for x in c.get('depends_on',[]) if x not in ids], [c['id'] for c in d if ' # ' in str(c)])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I read the paper in full and wrote `claims/zempolich-2026.yaml`. It has 59 claims, and the quote and value checker reports 0 problems. I did not commit anything.

**Text read**
- I read the bioRxiv preprint version posted August 4, 2026: main text, Methods, main legends, and Extended Data Figures 1 to 16 with their legends. The paper cites no other supplement.
- I opened most figure pages as images to see which comparisons the stars mark. No expected value comes from a figure.
- **Code:** none read. The paper links no repository and has no code or data availability statement. The DANDI page names a conversion repository and an example notebook; I did not open them, because the paper does not link them.
- **Dataset:** I read only the title and description on the archive, plus its list of related links.

**Claims**

| Field | Claims with it |
|---|---|
| Quote | 59 (none inferred) |
| Criterion | 59 |
| Statistics | 36 (46 tests) |
| Expected values | 18 |
| `data: with_inputs` (non-skilled recordings) | 5 |

- "n.s." is recorded as p > 0.05, following the paper's own star legend.
- Tolerances are the paper's SDs or 10%. The two Procrustes claims where I used 10% despite a reported SD give the reason (Figures 4j and 4r).

**Details the paper leaves open, with the readings named**
- **Trial start:** the recorded event, or the lever leaving home.
- **A mouse's value:** pooled trials, or an average over sessions.
- **"Corrected" next trial:** correct, or anything but a repeat of the error.
- **Permutation test:** labels shuffled within each neuron, or counts pooled across neurons.
- **Rank-sum samples:** resampling runs, or the underlying units or time bins.
- **Zone and microzone trials:** all presses landing there, or correct presses only.
- **Variance explained:** all trials, or the mean over training halves.
- **Early sessions, chance level and entry speed:** two readings each.
- **M2 sustained-activity, decoder and licking windows:** two or three readings each.
- **Undershoot baseline and the 235-neuron selection:** two readings each.
- **Stars in Figure 3o:** the bootstrap values at +125 ms, their mean over 0 to 125 ms, or the time bins.
- **A1 delay:** relative to feedback, or relative to M2, with two onset rules.
- **PLS reference:** the text pairs a -1000 to -300 ms reference with -500 to +1000 ms predictors, which differ in length. Two readings are given.
- **Number of PLS components:** not stated, so 1 to 10 are run. That range is my choice.
- **Amplitude groups in the non-skilled task:** the skilled limits, or equal divisions of each mouse's range.

**Missing from the paper**
- **No test or measure:** several findings have none, so those criteria are marked as assumptions or as lacking a test. They are:
  - execution axes unaffected by errors (Extended Data 8 and 10)
  - omission neurons not motor (5e)
  - single-mouse structure (9 and 11)
  - M2 tone gating (7c)
  - onset of the silencing effect (15a to 15c)
- **Non-skilled recordings:** they are reused from the paper's references 12 and 30, and no deposit is named.
- **Total number of A1 neurons:** not given. 379 neurons at 28.2% implies about 1344.

## End of run

35 turns, 7 minutes, $2.66 at API prices, result: success.
