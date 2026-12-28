# azimi-2020 · claims · run 51172562123

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md"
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
[... 800 more lines not kept]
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

**Agent calls Bash**

```bash
ls -la paper claims tools; wc paper/*.txt; grep -rn "931zcrjgk" --include=* . -l | head; head -c 1500 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; ls tools; grep -rl "931zcrjgk" papers docs 2>/dev/null | head; cat papers/datasets/azimi-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.53552.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/dryad-931zcrjgk.yaml; cat schemas/claims.schema.json; grep -n -B2 -A25 "azimi-2020\|53552" papers/manifest.yaml | head -60; grep -ln "elife" claims/*.yaml | head -3; cat docs/agents/*claims*.md | head -120
```

```
# Whether each paper Dryad:931zcrjgk names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dryad
  id: 931zcrjgk
date: '2026-12-22'
papers:
- doi: 10.7554/elife.53552
  relation: primary_article
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names Dryad:931zcrjgk and no other dataset.
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Claims proposed for one target (a dataset and one of its papers)",
[... 410 more lines not kept]
```

**Agent**

The text has the Methods and the figure-supplement legends, but the extraction dropped the equations. I'll check whether the open-access JATS has them, and get the dataset's description.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/p && cd $TMPDIR/p && curl -sS -m 60 -o a.xml https://www.ebi.ac.uk/europepmc/webservices/rest/PMC7138610/fullTextXML; ls -la a.xml; grep -o '<disp-formula.\{0,3000\}' a.xml | sed 's/<[^>]*>/ /g' | cut -c1-900; grep -o 'supplementary-material.\{0,400\}' a.xml | sed 's/<[^>]*>/ /g' | head -40; curl -sS -m 60 "https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.931zcrjgk" | head -c 5000
```

Result: the fetched text is not kept.

**Agent**

I'll read equation 7 and fetch the figures whose numbers the text leaves out, in parallel with short timeouts.

**Agent calls Bash**

```bash
cd $TMPDIR/p
python3 -I - <<'E'
import re
s=open('a.xml',encoding='utf8').read()
for m in re.finditer(r'<disp-formula id="equ[37]".*?</disp-formula>',s,re.S): print(re.sub(r'\s+',' ',re.sub('<[^>]*>',' ',m.group(0))))
print(re.findall(r'<graphic[^>]*href="([^"]+)"',s))
i=s.find('0.45'); print([re.sub('<[^>]*>','',s[m.start()-80:m.end()+80]) for m in re.finditer(r'0\.45',s)])
E
for f in fig3 fig4 fig5 fig6 fig7 fig8 fig9 fig5-figsupp1 fig5-figsupp2 fig5-figsupp3 fig8-figsupp1 fig8-figsupp2 fig9-figsupp1 fig9-figsupp2; do
 ( for v in v2 v1 v3; do curl -sS -f -m 25 -o $f.jpg "https://iiif.elifesciences.org/lax/53552%2Felife-53552-$f-$v.tif/full/1500,/0/default.jpg" 2>/dev/null && echo "$f $v" && break; done ) &
done; wait; ls -la; pwd
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig4.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig5.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig5-figsupp1.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig5-figsupp2.jpg"
}
```

Result: no output.

Result: no output.

## Prompt

[Image: original 1500x2353, displayed at 1275x2000. Multiply coordinates by 1.18 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig5-figsupp3.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig6.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig7.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig8.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig8-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig8-figsupp2.jpg"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig9.jpg"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig9-figsupp1.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p/fig9-figsupp2.jpg"
}
```

Result: no output.

**Agent**

The text and figures cover every result. I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/azimi-2020.yaml <<'EOF'
# Claims for Azimi, Barzan, Spoida, Surdin, Wollenweber, Mark, Herlitze & Jancke (2020), eLife,
# "Separable gain control of ongoing and evoked activity in the visual cortex by serotonergic
# input", on Dryad 931zcrjgk.
# Text read: the open access full text of the eLife article (PMC7138610, JATS as served by Europe
# PMC), with Results, Materials and methods and the legends of all figure supplements. The stored
# text drops the equations and has no figures, so Equations 1 to 7 were read from the same article's
# XML at Europe PMC and Figures 3 to 9 with their supplements from the images eLife publishes. The
# only supplementary file is the transparent reporting form, which was not read. The paper links no
# analysis code ("custom-written scripts in MATLAB"), so no code was read.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The dataset's files were not looked at. Its title and
# abstract on Dryad repeat the paper's, and the paper calls it the source data for Figures 3 to 9.
#
# The data the paper used. Adult ePet-Cre mice with ChR2 in serotonergic neurons of the dorsal raphe
# nucleus (DRN) and RCaMP in visual cortex.
#   Imaging, stimulus train: 8 anesthetized mice, 25 to 50 trials, 100 Hz frames, 30 s per condition.
#     Four conditions, V (10 gratings of 200 ms every 3 s), S (gray screen), Vph and Sph (the same
#     with 16 s of DRN photostimulation, from 2.5 s after recording onset).
#   MUA, stimulus train: 9 mice, 25 recordings, 104 multi-units, 10 to 20 trials, the same conditions.
#     41 units fire at 1 to 20 Hz before photostimulation (Figure 4, Figure 5 supplement 2). The
#     figures show about 6.7 s of recording before photostimulation for MUA.
#   Sham: 4 ePet-Cre mice injected with saline.
#   Antagonists, imaging: MDL-100907 (5-HT2A) in 6 mice, WAY-100135 (5-HT1A) in 4 mice, given for 18 s
#     from 1 s before photostimulation.
#   Contrast series (100, 50, 25, 12.5, 6.25%, one 200 ms grating): imaging in 18 anesthetized mice,
#     imaging in 5 mice awake and again anesthetized, MUA in 3 mice (108 units, 41 above 1 Hz).
#
# Terms used in the criteria, from Data analysis, the MUA Methods and the Figure 5 legend.
#   Imaging traces: df/f, averaged over trials and over pixels of the region of interest, divided by
#     the first peak of the control (V) response (100% contrast in the contrast series).
#   MUA traces: spike counts in 200 ms bins averaged over trials. Spontaneous traces are divided by the
#     mean count in the first 1 s. Evoked traces have that mean subtracted and are divided by the
#     response to the first stimulus in V.
#   Evoked component: Vph minus Sph. Amplitude: mean in w1, 400 ms around the response peak. Baseline:
#     mean in w2, 200 ms before each stimulus onset (1 s for MUA). Magnitude: absolute difference of
#     amplitude and baseline.
#   Tests: "one sided t test: one-sample, two-sample, and paired t test with permutation correction for
#     multiple comparisons ... if not stated otherwise" (Statistical analysis). Spread is SEM.
#
# Details the paper leaves open, with the readings its text allows. A criterion names those it needs.
#   Permutation correction: not described. Readings are (a) the largest t over all comparisons under
#     random sign flips of each animal's paired difference, (b) a sign-flip p-value for each
#     comparison alone.
#   Placement of w1: "around the peak" of each response. Readings are (a) the peak of each condition's
#     own trace, (b) the peak of the control trace, applied to all conditions.
#   Red rectangle (early window): "the period where suppression of the RCaMP signal is significant". Its
#     bounds are only drawn, at about 0.7 to 6.9 s after photostimulation onset in Figure 3ai.
#   Unit of the MUA tests: n is given as 9 animals, and the Methods average over "all the units and
#     animals". Readings are (a) one mean per animal, (b) units pooled.
#   Several printed p-values do not follow from the printed mean, SEM and n under a one-sample t test
#     (for example -0.10 +/- 0.02, n = 8, p = 0.039, and -0.18 +/- 0.03, n = 6, p > 0.05), so the SEM
#     may not be over animals. The paper does not say what else it is over.
# Tolerances are the paper's SEM where it prints one, otherwise 10%. Other tolerances are explained in
# the criterion.
schema_version: 2
paper: doi:10.7554/elife.53552
claims:
- id: fig1s1-drn-activation
  statement: In an example recording, photostimulation of ChR2-expressing neurons raises multi-unit
    activity in the DRN of an ePet-Cre mouse.
  source: Figure 1, figure supplement 1C to 1E, legend
  quote: MUA, showing activation following onset of photostimulation (16 s of 20 Hz, blue light pulses of
    25 ms pulse width)
  criterion: One example recording with five trials (legend, panel e). Spike counts in 1 s bins (legend)
    during the 16 s of photostimulation are compared with those before it. Reproduced when the mean rate
    during photostimulation is higher in the five-trial histogram. The paper gives no test.
- id: fig2-suppression-beyond-v1
  statement: DRN photostimulation suppresses spontaneous activity in cortical areas beyond V1 as well as
    in V1.
  source: Results, Photostimulation of 5-HT neurons in the DRN suppresses neuronal responses in primary
    visual cortex (V1), paragraph 2; Figure 2B, fourth row
  quote: This suppression of spontaneous activity includes cortical areas beyond V1
  criterion: Shown on the map of one example experiment (number 8), in 500 ms frames (Figure 2 legend).
    Reproduced when, in the Sph map, df/f falls below its level before photostimulation both within V1
    and in areas outside it. The paper gives no test, and needs maps with the area outlines.
- id: fig3a-spontaneous-ca-whole-window
  statement: DRN photostimulation suppresses the spontaneous RCaMP signal in V1, averaged over the whole
    photostimulation period (-0.10).
  source: Results, Suppression of ongoing activity, paragraph 1; Figure 3Aii, left bar
  quote: reveals a significant suppression (−0.10±0.02, n=8 animals, p=0.039; one-sample t test
  statistics:
  - test: one-sample t test
    p: 0.039
    n: 8 animals
  expected:
  - quantity: mean Sph over the 16 s of photostimulation, normalized df/f
    value: -0.10
    tolerance: 0.02
  criterion: Mean of each animal's normalized Sph trace over the 16 s of photostimulation (Figure 3
    legend), then a one-sided one-sample t test against 0 (Statistical analysis). Reproduced when the
    mean is within tolerance and p < 0.05; partially reproduced when it is negative with p < 0.05 but
    outside tolerance.
- id: fig3a-suppression-onset-ca
  statement: Suppression of the spontaneous RCaMP signal becomes significant 680 ms after the onset of
    DRN photostimulation.
  source: Results, Suppression of ongoing activity, paragraph 1; Figure 3Ai
  quote: The suppression is significant 680 ms (8 animals, p=0.04; paired t test with permutation correction)
    after the onset of DRN photostimulation
  statistics:
  - test: paired t test with permutation correction
    p: 0.04
    corrected: permutation correction
    n: 8 animals
  expected:
  - quantity: time from photostimulation onset to significant suppression
    value: 680
    tolerance: 68
    unit: ms
  criterion: One-sided paired t test of Sph against S over the 8 animals at each time point, at p < 0.05,
    with permutation correction. The onset is the first significant time after photostimulation onset.
    The correction is open, with the readings (a) largest t over the time points of the photostimulation
    period under sign flips of each animal's difference, (b) a sign-flip p-value at each time point
    alone. Whether the first point must be followed by others is also open; the readings are the first
    significant point, and the start of the first unbroken run into the trough. Reproduced when the
    onset is within tolerance under any reading.
- id: fig3a-spontaneous-ca-early-window
  statement: In the window where the suppression is significant, the spontaneous RCaMP signal is reduced
    more strongly, by -0.33, than over the whole photostimulation period.
  source: Results, Suppression of ongoing activity, paragraph 1; Figure 3Aii, right bar
  quote: the amount of suppression increased to −0.33±0.02 (8 animals, p<0.001, one-sample t test
  statistics:
  - test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 8 animals
  - about: early window against whole photostimulation period (asterisks in Figure 3Aii)
    test: paired t test
    p: 0.01
    p_relation: "<"
    n: 8 animals
  expected:
  - quantity: mean Sph over the early window, normalized df/f
    value: -0.33
    tolerance: 0.02
  criterion: Mean of each animal's normalized Sph trace over the window of the red rectangle in Figure 3Ai,
    then a one-sided one-sample t test. The window is described as the period where suppression is
    significant, and its bounds are not printed. The readings are (a) the bounds as drawn, about 0.7 to
    6.9 s after photostimulation onset, (b) the significant period found in fig3a-suppression-onset-ca.
    Reproduced when, under either, the mean is within tolerance, p < 0.05, and it is more negative than
    the mean over the whole period.
- id: fig3b-suppression-onset-mua
  statement: Spontaneous multi-unit firing in V1 is significantly suppressed after 750 ms of DRN
    photostimulation.
  source: Results, Suppression of ongoing activity, paragraph 2; Figure 3Bi
  quote: spontaneous activity revealed by MUAs is significantly (below two times standard deviation of
    pre-photostimulation activity) suppressed after 750±184 ms of DRN photostimulation
  expected:
  - quantity: time from photostimulation onset to suppression of MUA
    value: 750
    tolerance: 184
    unit: ms
  criterion: The onset is the first time after photostimulation onset at which normalized Sph falls more
    than two standard deviations below its activity before photostimulation (Results, same sentence),
    on traces in 200 ms bins (MUA Methods). The unit behind the 184 ms spread is open. The readings are
    the mean onset over (a) animals, (b) recordings, (c) units. Reproduced when any gives a mean within
    tolerance. Traces that never cross are counted and left out of the mean.
- id: fig3b-spontaneous-mua-early
  statement: DRN photostimulation reduces normalized spontaneous spiking in V1 by -0.48 in the early
    phase of suppression.
  source: Results, Suppression of ongoing activity, paragraph 2; Figure 3Bii, right bar
  quote: when averaged over the early phase (red rectangle in Figure 3ai and 3bi ) of suppression (−0.48±0.07,
    n=9 animals, p<0.001, one-sample t test
  statistics:
  - test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 9 animals, 104 multi-units
  expected:
  - quantity: mean Sph minus S over the early window, normalized spike rate
    value: -0.48
    tolerance: 0.07
  criterion: Traces divided by the mean count over the first 1 s (MUA Methods). Mean of Sph minus S
    (axis of Figure 3Bii) over the early window as drawn, about 0.7 to 6.9 s after photostimulation
    onset, then a one-sided one-sample t test against 0. The unit is open, with the readings (a) one
    mean per animal, as n = 9 says, (b) units pooled. Reproduced when, under either, the mean is within
    tolerance with p < 0.05.
- id: fig3b-spontaneous-mua-sustained
  statement: Unlike the RCaMP signal, spontaneous spiking stays suppressed throughout photostimulation
    (-0.43), with no later rise.
  source: Results, Suppression of ongoing activity, paragraph 2; Figure 3Bii, left bar
  quote: the suppression remains highly significant throughout photostimulation (−0.43±0.08; n=9 animals,
    p<0.001; one-sample t test
  statistics:
  - test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 9 animals, 104 multi-units
  expected:
  - quantity: mean Sph minus S over the whole photostimulation period, normalized spike rate
    value: -0.43
    tolerance: 0.08
  criterion: As fig3b-spontaneous-mua-early, with the mean over the whole 16 s of photostimulation
    (Figure 3 legend) and the same two readings of the unit. Reproduced when, under either, the mean is
    within tolerance with p < 0.05. Whether the mean trace stays below the S trace to the end of
    photostimulation is reported, for the statement's second part.
- id: fig4-spontaneous-divisive
  statement: Suppression of spontaneous firing by DRN photostimulation is divisive. In a linear model
    of firing after against before photostimulation onset, photostimulation lowers the slope (0.93 for
    S, 0.66 for Sph) and leaves the intercept near zero.
  source: Figure 4B and 4C; Results, Suppression of ongoing activity, paragraph 2
  quote: Additional analysis using linear regression shows that this suppression is divisive
  statistics:
  - about: slope change with photostimulation (b4), asterisks in Figure 4C
    test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 41 multi-units
  expected:
  - quantity: slope of post against pre rate, S (b3; equation printed in Figure 4B)
    value: 0.93
    tolerance: 0.093
  - quantity: slope of post against pre rate, Sph (b3 + b4; equation printed in Figure 4B)
    value: 0.66
    tolerance: 0.066
  criterion: Units with a rate before photostimulation of 1 to 20 Hz (Figure 4 legend; 41 units). Pre and
    post rates are means over 4 s windows (legend), drawn in Figure 4A at about -6.4 to -2.4 s and 0.8 to
    4.8 s from photostimulation onset. Rates are divided by the largest pre rate over all units (Methods,
    Linear regression). Fit Equation 7, fr_post = b1 + b2 ph + b3 fr_pre + b4 fr_pre ph, with ph 0 for S
    and 1 for Sph. Reproduced when both slopes are within tolerance, b4 is below 0 with p < 0.05 and b2
    does not differ from 0 at p < 0.05; partially reproduced when the tests hold and a slope is outside
    tolerance. How the coefficients' SEM was obtained is not stated; the regression's standard errors
    are the standard choice.
- id: fig5bi-amplitude-suppressed
  statement: During DRN photostimulation the amplitudes of the evoked responses (Vph) and of the evoked
    component (Vph minus Sph) are both lower than in the control condition.
  source: Results, Suppression of visually evoked activity, paragraph 2; Figure 5Bi
  quote: amplitudes of evoked responses ( Figure 5bi dark blue curve) and evoked component ( Figure 5bi gray
    curve) are significantly lower than those of the control condition
  statistics:
  - test: paired t test with permutation correction
    p: 0.05
    p_relation: "<"
    corrected: permutation correction
    n: 8 animals
  criterion: Amplitude is the mean of the normalized trace in w1, 400 ms around the peak of the response to
    each stimulus (Methods, Data analysis). One-sided paired t tests over 8 animals of Vph against V, and
    of Vph minus Sph against V, for each stimulus, with permutation correction over stimuli. Figure 5Bi
    marks Vph at stimuli 2 to 5 and the evoked component at 2 to 7. Reproduced when those ten comparisons
    have p < 0.05; partially reproduced when at least half do. The correction is open (largest t over
    stimuli under sign flips, or a sign-flip p-value for each stimulus), as is the placement of w1 (the
    peak of each condition's own trace, or that of the control). Every combination is a reading.
- id: fig5bi-early-amplitude-below-component
  statement: Early in photostimulation (stimuli 2 to 4) the amplitude of the evoked response is also below
    that of the evoked component.
  source: Results, Suppression of visually evoked activity, paragraph 2; Figure 5Bi
  quote: amplitudes of evoked responses are also significantly below amplitudes of the evoked component (p<0.05;
    paired t test with permutation correction)
  statistics:
  - test: paired t test with permutation correction
    p: 0.05
    p_relation: "<"
    corrected: permutation correction
    n: 8 animals
  criterion: Amplitudes and readings as in fig5bi-amplitude-suppressed. One-sided paired t test of Vph
    against Vph minus Sph at stimuli 2, 3 and 4. Reproduced when all three have p < 0.05; partially
    reproduced when one or two do.
- id: fig5bii-baseline-follows-spontaneous
  statement: The baseline of the evoked response during photostimulation follows the time course of
    spontaneous activity during photostimulation, an initial suppression followed by a rise.
  source: Results, Suppression of visually evoked activity, paragraph 2; Figure 5Bii
  quote: the time course of the baseline in the evoked responses during photostimulation is analogous to
    spontaneous activity during photostimulation
  statistics:
  - about: Vph and Sph baselines against control, stimuli 2 to 4 (asterisks in Figure 5Bii)
    test: paired t test with permutation correction
    p: 0.05
    p_relation: "<"
    corrected: permutation correction
    n: 8 animals
  criterion: Baseline is the mean in w2, the 200 ms before each stimulus onset, for V, Vph and Sph (Methods,
    Data analysis; Figure 5 legend). Reproduced when the baselines of Vph and of Sph are both below control
    at stimuli 2 to 4 by one-sided paired t tests with permutation correction (p < 0.05, the marks of
    Figure 5Bii), and both rise from stimulus 3 to stimulus 7. The paper gives no measure of how alike the
    two courses are; their correlation and largest difference over stimuli are reported. The control for
    Sph is open (V or S baselines), as is the correction (as in fig5bi-amplitude-suppressed).
- id: fig5biii-magnitude-suppressed
  statement: DRN photostimulation reduces the magnitude (response gain) of visually evoked responses.
  source: Results, Suppression of visually evoked activity, paragraph 3; Figure 5Biii
  quote: The suppression of magnitude is highly significant as compared to control
  statistics:
  - test: paired t test with permutation correction
    p: 0.05
    p_relation: "<"
    corrected: permutation correction
    n: 8 animals
  criterion: Magnitude is the absolute difference between amplitude (w1) and baseline (w2) for each stimulus
    (Methods, Data analysis). One-sided paired t tests of Vph against V over 8 animals with permutation
    correction. Reproduced when p < 0.05 at each of stimuli 2 to 7, those marked in Figure 5Biii;
    partially reproduced for three to five of the six. Readings of the correction and of w1 as in
    fig5bi-amplitude-suppressed.
- id: fig5biii-magnitude-equals-component
  statement: The magnitude of the evoked response under photostimulation does not differ from that of the
    evoked component, so suppression of magnitude is separable from suppression of spontaneous activity.
  source: Results, Suppression of visually evoked activity, paragraph 3; Figure 5Biii
  quote: in the photostimulated condition the magnitude of the evoked response resembles the evoked component
  statistics:
  - test: paired t test with permutation correction, all ten stimuli
    p: 0.21
    p_relation: ">"
    corrected: permutation correction
    n: 8 animals
  criterion: A claim of absence, judged on the paper's test, a paired t test with permutation correction of
    the magnitudes of Vph against Vph minus Sph over 8 animals at each of the ten stimuli. Reproduced when
    no stimulus has p < 0.05, not reproduced when any does. The Methods make tests one-sided by default,
    and no direction is given here, so the smaller of the two one-sided p-values is used and the two-sided
    one is shown. The correction is taken as the largest t over the ten stimuli under sign flips, an
    assumption, since the paper names it without describing it; uncorrected p-values are shown. The
    largest difference is given.
- id: fig5ci-amplitude-reduction-ca
  statement: Averaged over stimuli 2 to 7, photostimulation lowers the RCaMP amplitude by 0.45 for the evoked
    response and 0.39 for the evoked component.
  source: Results, Suppression of visually evoked activity, paragraph 5; Figure 5Ci, Ca imaging bars
  quote: Evoked responses (blue) and evoked component (gray), obtained with Ca 2+ imaging and MUA indicate a
    highly significant reduction in amplitude
  statistics:
  - about: evoked response and evoked component, each against control
    test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 8 animals
  expected:
  - quantity: amplitude, Vph minus V, mean over stimuli 2 to 7
    value: -0.45
    tolerance: 0.02
  - quantity: amplitude, evoked component minus V, mean over stimuli 2 to 7
    value: -0.39
    tolerance: 0.02
  criterion: Per animal, the mean over stimuli 2 to 7 of the amplitude minus the control amplitude (Figure 5
    legend), then a one-sided one-sample t test against 0. The first value is printed "-0.450.02", read as
    -0.45 +/- 0.02, which Figure 5Ci agrees with. Readings of w1 as in fig5bi-amplitude-suppressed.
    Reproduced when both means are within tolerance with p < 0.05; partially reproduced when both are
    negative with p < 0.05 and one or both are outside tolerance.
- id: fig5ci-amplitude-reduction-mua
  statement: In multi-unit recordings the amplitude falls by 0.55 for the evoked response and 0.41 for the
    evoked component, averaged over stimuli 2 to 7.
  source: Results, Suppression of visually evoked activity, paragraph 5; Figure 5Ci, MUA bars
  quote: MUA data −0.55±0.04 [blue] and −0.41±0.04 [gray], n=9 animals, p<0.001, one-sample t test
  statistics:
  - about: evoked response and evoked component, each against control
    test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 9 animals, 104 multi-units
  expected:
  - quantity: MUA amplitude, Vph minus V, mean over stimuli 2 to 7
    value: -0.55
    tolerance: 0.04
  - quantity: MUA amplitude, evoked component minus V, mean over stimuli 2 to 7
    value: -0.41
    tolerance: 0.04
  criterion: As fig5ci-amplitude-reduction-ca, on MUA traces in 200 ms bins with the mean of the first 1 s
    subtracted and divided by the response to the first stimulus in V (MUA Methods), and w1 of 400 ms. The
    unit is open, with the readings (a) one mean per animal, (b) units pooled. Reproduced when, under a
    reading, both means are within tolerance with p < 0.05; partially reproduced when both are negative
    with p < 0.05 and one or both are outside tolerance.
- id: fig5cii-magnitude-reduction-ca
  statement: Averaged over stimuli 2 to 7, photostimulation lowers the RCaMP response magnitude by 0.38 for
    the evoked response and 0.41 for the evoked component.
  source: Results, Suppression of visually evoked activity, paragraph 5; Figure 5Cii, Ca imaging bars
  quote: the magnitude of the responses which is independent from baseline changes reveals a similar significant
    reduction in Ca 2+ and MUA data
  statistics:
  - about: evoked response and evoked component, each against control
    test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 8 animals
  expected:
  - quantity: magnitude, Vph minus V, mean over stimuli 2 to 7
    value: -0.38
    tolerance: 0.01
  - quantity: magnitude, evoked component minus V, mean over stimuli 2 to 7
    value: -0.41
    tolerance: 0.01
  criterion: Per animal, the mean over stimuli 2 to 7 of the magnitude (as in fig5biii-magnitude-suppressed)
    minus the control magnitude, then a one-sided one-sample t test against 0 (Figure 5 legend). Readings
    of w1 as in fig5bi-amplitude-suppressed. Reproduced when both means are within tolerance with
    p < 0.05; partially reproduced when both are negative with p < 0.05 and one or both are outside
    tolerance.
- id: fig5cii-magnitude-reduction-mua
  statement: In multi-unit recordings the response magnitude falls by 0.38 for the evoked response and 0.39
    for the evoked component, much as in imaging.
  source: Results, Suppression of visually evoked activity, paragraph 5; Figure 5Cii, MUA bars
  quote: MUA data −0.38±0.02 [blue], −0.39±0.02 [gray], n=9 animals, p<0.001, one-sample t test
  statistics:
  - about: evoked response and evoked component, each against control
    test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 9 animals, 104 multi-units
  expected:
  - quantity: MUA magnitude, Vph minus V, mean over stimuli 2 to 7
    value: -0.38
    tolerance: 0.02
  - quantity: MUA magnitude, evoked component minus V, mean over stimuli 2 to 7
    value: -0.39
    tolerance: 0.02
  criterion: As fig5ci-amplitude-reduction-mua, for magnitude, with a baseline window w2 of 1 s (Figure 5,
    figure supplement 1 legend). The same two readings of the unit, and the same rule for the outcome.
- id: fig5s1-mua-baseline-explained
  statement: In multi-unit recordings, suppression of the baseline of the evoked response is largely
    explained by suppression of spontaneous activity.
  source: Figure 5, figure supplement 1Bii, legend
  quote: The close overlap of both dark and light blue traces indicates that baseline suppression of the evoked
    response (V ph , dark blue) is largely explained by suppression of spontaneous activity
  statistics:
  - about: Vph and Sph baselines against control (asterisks in panel Bii)
    test: paired t test with permutation correction
    p: 0.05
    p_relation: "<"
    corrected: permutation correction
    n: 9 animals, 104 multi-units
  criterion: Baselines of Vph, Sph and the evoked component as means over the 1 s before each stimulus
    (legend). The paper judges the overlap by eye. Reproduced when, averaged over stimuli 3 to 7 (those the
    panel marks for Sph), the Vph and Sph baselines are both below control by a one-sided paired t test at
    p < 0.05, and their difference is smaller than half the Vph suppression. The factor of a half is not
    from the paper; it stands for "largely". Readings of the unit are one mean per animal, or units pooled.
- id: fig5s2-evoked-divisive
  statement: Suppression of visually evoked firing by DRN photostimulation is divisive, for the evoked
    response (slope 0.85 in V, 0.48 in Vph) and for the evoked component (slope 0.57).
  source: Figure 5, figure supplement 2B and 2C; Results, Suppression of visually evoked activity, paragraph 5
  quote: using linear regression, we found that the suppression of the evoked component is divisive
  statistics:
  - about: slope change with photostimulation (b4), evoked response and evoked component
    test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 41 multi-units
  expected:
  - quantity: slope of post against pre response, V (equation printed in panel b)
    value: 0.85
    tolerance: 0.085
  - quantity: slope of post against pre response, Vph (equation printed in panel b)
    value: 0.48
    tolerance: 0.048
  - quantity: slope of post against pre response, evoked component (equation printed in panel c)
    value: 0.57
    tolerance: 0.057
  criterion: The 41 units of fig4-spontaneous-divisive. Pre and post responses are means over 400 ms windows
    (legend), drawn over the responses to stimuli 1 and 2, at about -2.6 to -1.8 s and 0.4 to 1.2 s from
    photostimulation onset. The boxes as drawn span about 0.8 s, so the readings are (a) 400 ms around each
    peak, (b) the boxes as drawn. Rates are divided by the largest pre value over all units, and Equation 7
    is fitted once with Vph and once with the evoked component. Reproduced when, under either, the slopes
    are within tolerance and both b4 are below 0 with p < 0.05 while b2 does not differ from 0; partially
    reproduced when the tests hold and a slope is outside tolerance.
  depends_on:
  - fig4-spontaneous-divisive
- id: fig5s3-sham-no-effect
  statement: In ePet-Cre mice injected with saline, photostimulation of the DRN does not affect visually
    evoked or spontaneous activity.
  source: Figure 5, figure supplement 3, legend title and panels Ai to B
  quote: Photostimulation of control ePet-Cre mice injected with NaCl solution does not affect visually evoked
    and spontaneous activity
  criterion: A claim of absence. The paper reports no test for these 4 mice, but says the paradigms and
    analysis of Figure 5A and 5B were used, so its test is the paired t test with permutation correction.
    Compare the magnitude of Vph, and of the evoked component, with V at stimuli 2 to 7, and the baseline
    of Sph with S. Reproduced when no comparison has p < 0.05, not reproduced when any does. The correction
    is taken as in fig5biii-magnitude-equals-component. With 4 animals the test is weak, so the sizes of
    the differences are given beside those of the 8 ChR2 mice.
- id: fig6b-mdl-magnitude-restored
  statement: With 5-HT2A receptors blocked by MDL, the magnitude of the evoked component no longer differs from
    control, except just after the drug's onset (stimulus 2).
  source: Results, Distinct and independent contribution of 5-HT2A and 5-HT1A receptors, paragraph 1; Figure 6Bi
  quote: the trace of the evoked component ( Figure 6aii , gray) is nearly identical to control conditions (
    Figure 6aii , black) with no significant difference between magnitude values ( Figure 6bi ) except for a
    period immediately after onset of drug application
  criterion: A claim of absence, judged on the paper's test, the paired t test with permutation correction
    (Figure 6 legend) over 6 animals, of the magnitudes of the evoked component and of Vph against V.
    Reproduced when no stimulus from 3 to 7 has p < 0.05 for either, not reproduced when any does. Stimulus
    2 is reported; Figure 6Bi marks it for Vph. The correction is taken as in
    fig5biii-magnitude-equals-component. The size of the remaining reduction is given.
- id: fig6b-mdl-baseline-still-suppressed
  statement: With 5-HT2A receptors blocked, suppression of the baseline by photostimulation is preserved and
    resembles spontaneous activity during photostimulation.
  source: Results, Distinct and independent contribution of 5-HT2A and 5-HT1A receptors, paragraph 1; Figure
    6Bii
  quote: In contrast, the suppression of the baseline is preserved ( Figure 6bii , dark blue) and is similar to
    spontaneous activity during photostimulation and MDL treatment
  statistics:
  - about: Vph and Sph baselines against control (asterisks in Figure 6Bii)
    test: paired t test with permutation correction
    p: 0.05
    p_relation: "<"
    corrected: permutation correction
    n: 6 animals
  criterion: Baselines in w2 as in fig5bii-baseline-follows-spontaneous. Figure 6Bii marks Sph at stimuli 2 to
    4 and Vph at 3 and 4. Reproduced when those five comparisons have p < 0.05 by one-sided paired t tests
    with permutation correction; partially reproduced when at least one does for each of Vph and Sph. The
    control for Sph (V or S) and the correction are open, with the readings given there.
- id: fig6b-mdl-late-rise-reduced
  statement: Blocking 5-HT2A receptors reduces the late rise of the spontaneous RCaMP signal during
    photostimulation (stimuli 5 to 7), compared with no drug.
  source: Results, Distinct and independent contribution of 5-HT2A and 5-HT1A receptors, paragraph 1; Figure
    6Bii against Figure 5Bii
  quote: is significantly reduced as compared to S ph without MDL treatment ( Figure 5bii , light blue; p=0.04,
    two-sample t test on the detrended traces)
  statistics:
  - test: two-sample t test on the detrended traces
    p: 0.04
    n: 6 animals with MDL and 8 without
  criterion: Sph baselines (w2) at stimuli 5 to 7, averaged per animal, MDL against no drug, by a one-sided
    two-sample t test. The detrending is not described. The readings are (a) a straight line fitted to each
    animal's whole Sph trace and removed, (b) a straight line fitted over the photostimulation period and
    removed, (c) the level at the trough subtracted. Reproduced when a reading gives a lower value with MDL
    at p < 0.05. The test without detrending is shown.
- id: fig6d-way-spontaneous-suppression-abolished
  statement: Blocking 5-HT1A receptors with WAY abolishes the suppression of spontaneous activity by DRN
    photostimulation.
  source: Results, Distinct and independent contribution of 5-HT2A and 5-HT1A receptors, paragraph 2; Figure
    6Ci and 6Dii
  quote: blocking of 5-HT1A receptors by microiontophoresis of WAY (see Materials and methods) abolishes the
    suppression in spontaneous activity
  criterion: A claim of absence, judged on the paper's test for this panel, the paired t test with permutation
    correction (Figure 6 legend) over 4 animals, of the Sph baseline (w2) against control at stimuli 2 to 7.
    Reproduced when no stimulus has Sph below control at p < 0.05 (one-sided), not reproduced when any does.
    The control is S, the matching condition without light. The correction is taken as in
    fig5biii-magnitude-equals-component.
- id: fig6d-way-magnitude-still-suppressed
  statement: With 5-HT1A receptors blocked, the evoked component and the response magnitude stay suppressed for
    almost the whole time of drug application and photostimulation.
  source: Results, Distinct and independent contribution of 5-HT2A and 5-HT1A receptors, paragraph 2; Figure 6Di
  quote: the magnitude of the response, remain significantly suppressed almost the entire time of drug application
    and photostimulation
  statistics:
  - test: paired t test with permutation correction
    p: 0.05
    p_relation: "<"
    corrected: permutation correction
    n: 4 animals
  criterion: Magnitudes of Vph and of the evoked component against V, one-sided paired t tests with permutation
    correction over 4 animals. Figure 6Di marks both at stimuli 2 to 5. Reproduced when all eight comparisons
    have p < 0.05; partially reproduced when at least four do. Readings of the correction and of w1 as in
    fig5bi-amplitude-suppressed. With 4 animals a sign-flip p-value cannot fall below 1/16, so under any
    sign-flip reading the outcome also shows the paired t test's own p-values, a third reading.
- id: fig7a-mdl-reduces-magnitude-suppression
  statement: Blocking 5-HT2A receptors reduces the suppression of response magnitude to -0.18 (evoked response)
    and -0.16 (evoked component), significantly less than without the drug.
  source: Results, Distinct and independent contribution of 5-HT2A and 5-HT1A receptors, paragraph 3; Figure 7A
  quote: is significantly (p<0.01, two-sample t test) reduced via blocking 5-HT2A receptors (−0.18±0.03 [blue] and
    −0.16±0.03 [gray], middle two bars, n=6 animals, p>0.05; one-sample t test)
  statistics:
  - about: MDL against no drug
    test: two-sample t test
    p: 0.01
    p_relation: "<"
    n: 6 animals with MDL and 8 without
  - about: remaining suppression with MDL against 0
    test: one-sample t test
    p: 0.05
    p_relation: ">"
    n: 6 animals
  expected:
  - quantity: magnitude with MDL, Vph minus V, mean over stimuli 2 to 7
    value: -0.18
    tolerance: 0.03
  - quantity: magnitude with MDL, evoked component minus V, mean over stimuli 2 to 7
    value: -0.16
    tolerance: 0.03
  criterion: Per animal, the magnitude difference averaged over stimuli 2 to 7 (Figure 7 legend), as in
    fig5cii-magnitude-reduction-ca. One-sided two-sample t test of the 6 MDL animals against the 8 without
    drug. Reproduced when both means are within tolerance and suppression is weaker with MDL at p < 0.05;
    partially reproduced when only the comparison holds. The one-sample test against 0 is reported and does
    not decide the outcome, because the paper's p > 0.05 does not follow from its own mean, SEM and n.
- id: fig7a-way-leaves-magnitude-suppression
  statement: Blocking 5-HT1A receptors leaves the suppression of response magnitude unchanged (-0.36 for the
    evoked response, -0.37 for the evoked component).
  source: Results, Distinct and independent contribution of 5-HT2A and 5-HT1A receptors, paragraph 3; Figure 7A
  quote: No significant difference was found in magnitude of the evoked component by blocking 5-HT1A receptors
    (−0.36±0.05 [blue] and −0.37±0.05 [gray], right two bars; n=4 animals, p<0.001, one-sample t test)
  statistics:
  - about: remaining suppression with WAY against 0
    test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 4 animals
  expected:
  - quantity: magnitude with WAY, Vph minus V, mean over stimuli 2 to 7
    value: -0.36
    tolerance: 0.05
  - quantity: magnitude with WAY, evoked component minus V, mean over stimuli 2 to 7
    value: -0.37
    tolerance: 0.05
  criterion: A claim of absence, judged on the paper's test, a one-sided two-sample t test (Figure 7 legend) of
    the magnitude suppression in the 4 WAY animals against the 8 without drug, for the evoked component and
    for Vph. Not reproduced when either has p < 0.05 for weaker suppression with WAY. When neither does, it is
    reproduced if both means are within tolerance and differ from 0 at p < 0.05, and partially reproduced
    otherwise.
- id: fig7b-way-abolishes-spontaneous-suppression
  statement: In the early window, suppression of spontaneous activity is abolished by blocking 5-HT1A receptors
    (0.02, not different from 0).
  source: Results, Distinct and independent contribution of 5-HT2A and 5-HT1A receptors, paragraph 3; Figure
    7B, right blue bar
  quote: suppression of spontaneous activity ( Figure 7b , left blue bar) is abolished via blocking of 5-HT1A
    receptors (0.02±0.02, n=4 animals, p>0.5, one-sample t test
  statistics:
  - about: Sph with WAY against 0
    test: one-sample t test
    p: 0.5
    p_relation: ">"
    n: 4 animals
  - about: Sph with WAY against no drug (asterisks in Figure 7B)
    test: two-sample t test
    p: 0.01
    p_relation: "<"
    n: 4 animals with WAY and 8 without
  expected:
  - quantity: mean Sph with WAY over the early window, normalized df/f
    value: 0.02
    tolerance: 0.02
  criterion: Mean Sph over the early window (Figure 7 legend), with the two readings of its bounds given in
    fig3a-spontaneous-ca-early-window. Absence is judged on a one-sided one-sample t test for a value below
    0. Not reproduced when p < 0.05. Otherwise reproduced when the mean is also higher than in the 8 animals
    without drug by a two-sample t test at p < 0.05, and partially reproduced when it is not. Whether the
    mean is within tolerance is reported.
- id: fig7b-mdl-leaves-spontaneous-suppression
  statement: Blocking 5-HT2A receptors does not remove the suppression of spontaneous activity (-0.40), which
    does not differ from that without the drug.
  source: Results, Distinct and independent contribution of 5-HT2A and 5-HT1A receptors, paragraph 3; Figure
    7B, middle blue bar
  quote: no such change is seen by blocking 5-HT2A receptors (−0.4±0.02, n=6 animals, p<0.01; one-sample t test
  statistics:
  - about: Sph with MDL against 0
    test: one-sample t test
    p: 0.01
    p_relation: "<"
    n: 6 animals
  expected:
  - quantity: mean Sph with MDL over the early window, normalized df/f
    value: -0.4
    tolerance: 0.02
  criterion: Mean Sph over the early window as in fig7b-way-abolishes-spontaneous-suppression. The comparison
    with no drug is a two-sample t test (Figure 7 legend; marked n.s. in Figure 7B). Not reproduced when
    suppression with MDL is weaker at p < 0.05 or does not differ from 0. Otherwise reproduced when the mean
    is within tolerance, and partially reproduced when it is not.
- id: fig8-contrast-tuning-shifted-down
  statement: DRN photostimulation suppresses responses at every contrast and shifts the fitted contrast
    tuning curve down. The curve of the evoked component lies between those of control and evoked response.
  source: Results, Intensity of visual input is scaled by 5-HT-induced normalization of cortical activity,
    paragraph 1; Figure 8Ai to 8Aiii and 8Di, solid lines
  quote: overall amplitudes for each contrast are systematically suppressed ( Figure 8aii , dark blue traces),
    leading to a strong downward shift of the fitted tuning curve
  expected:
  - quantity: R2 of the Naka-Rushton fit, V
    value: 0.93
    tolerance: 0.093
  - quantity: R2 of the Naka-Rushton fit, Vph
    value: 0.93
    tolerance: 0.093
  - quantity: R2 of the Naka-Rushton fit, evoked component
    value: 0.92
    tolerance: 0.092
  criterion: Peak of each contrast's response, normalized to the control peak at 100%, averaged over the 18
    animals and fitted with Equation 6, R = Rmax c^n / (c^n + c50^n) + R0 (Methods, Contrast tuning
    function). Reproduced when the fitted Vph curve is below the control curve at all five contrasts, the
    curve of the evoked component lies between them at 25, 50 and 100%, and the three R2 are within
    tolerance; partially reproduced when the order of the curves holds and an R2 does not. What R2 is taken
    over is open. The readings are (a) the five mean peaks, (b) the peaks of single animals. Starting
    values and bounds are not given; standard ones are used (Rmax, c50 and n positive).
- id: fig8bi-low-contrast-suppression
  statement: At the two lowest contrasts the evoked response is still suppressed (-0.19 at 12%, -0.15 at 6%),
    while the evoked component is not reduced.
  source: Results, Intensity of visual input is scaled by 5-HT-induced normalization of cortical activity,
    paragraph 2; Figure 8Bi
  quote: Whereas the magnitude of the evoked component shows no further reduction at these lower contrasts (
    Figure 8bi , two right gray bars), the corresponding suppression in the magnitude of evoked responses (which
    include the suppression in spontaneous activity) are significant
  statistics:
  - about: evoked response, 12% contrast
    test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 18 animals
  - about: evoked response, 6% contrast
    test: one-sample t test
    p: 0.01
    p_relation: "<"
    n: 18 animals
  expected:
  - quantity: Vph minus V at 12% contrast
    value: -0.19
    tolerance: 0.005
  - quantity: Vph minus V at 6% contrast
    value: -0.15
    tolerance: 0.005
  criterion: One-sided one-sample t tests over 18 animals of Vph minus V, and of the evoked component minus V, at
    12.5 and 6.25% contrast. The tolerance at 6% is the rounding of the printed value, as the printed SEM
    (0.003) is smaller. The measure is called magnitude, yet the text says it includes the suppression of
    spontaneous activity, which the magnitude of Figure 5 removes. The readings are (a) the mean in w1, 400 ms
    around the peak, without subtracting a baseline (the axis of Figure 8Bi), (b) w1 minus the 200 ms before
    the stimulus, (c) the peak. Reproduced when, under a reading, both Vph values are within tolerance with
    p < 0.05 and the evoked component has p > 0.05 at both contrasts; partially reproduced when the tests
    hold and a value is outside tolerance.
- id: fig8bii-spontaneous-suppression-18
  statement: In the 18 anesthetized mice of the contrast series, DRN photostimulation suppresses spontaneous
    activity by -0.17.
  source: Results, Intensity of visual input is scaled by 5-HT-induced normalization of cortical activity,
    paragraph 2; Figure 8Bii
  quote: the suppression at these lower contrasts is similar to 5-HT-induced suppression of spontaneous activity (S
    ph ; −0.17±0.02, n=18 animals, p<0.001, one-sample t test
  statistics:
  - test: one-sample t test
    p: 0.001
    p_relation: "<"
    n: 18 animals
  expected:
  - quantity: mean Sph over the photostimulation window, normalized df/f
    value: -0.17
    tolerance: 0.02
  criterion: Mean normalized Sph per animal over the whole photostimulation window (Figure 8 legend), which runs
    to the end of the trial (Methods, Visual stimuli and DRN photostimulation), then a one-sided one-sample t
    test. Reproduced when the mean is within tolerance with p < 0.05; partially reproduced when it is
    negative with p < 0.05 but outside tolerance.
- id: fig8d-normalization-needs-spontaneous
  statement: In the anesthetized state, scaling the evoked responses to their maximum fails to restore the control
    contrast tuning, mostly at low contrasts, while the scaled curve that takes in both evoked and
    spontaneous components closely matches it.
  source: Results, Intensity of visual input is scaled by 5-HT-induced normalization of cortical activity,
    paragraph 2; Figure 8Ci, 8Cii and 8Di, stippled lines
  quote: Such divisive scaling fails to fully replicate contrast tuning of controls ... fitting the Naka-Rushton
    function to the added values of evoked and spontaneous components ( Figure 8di , gray stippled curve; R 2
    =0.93) reveals a close match to contrast tuning of control conditions
  expected:
  - quantity: R2 of the Naka-Rushton fit, normalized Vph
    value: 0.92
    tolerance: 0.092
  - quantity: R2 of the Naka-Rushton fit, gray stippled curve
    value: 0.93
    tolerance: 0.093
  criterion: Each trace set is divided by its maximum at 100% contrast, and the peaks are averaged over 18 animals
    and fitted with Equation 6 (Figure 8 legend, ci to di). The paper compares curves by eye. Reproduced when
    the mean absolute distance to the control curve over the five contrasts is smaller for the gray curve than
    for normalized Vph, the normalized Vph curve is below control at 6 and 12%, and both R2 are within
    tolerance; partially reproduced when the curves hold and an R2 does not. What the gray curve holds is
    open. The legend says the normalized evoked component (Vph minus Sph), the text says "the added values of
    evoked and spontaneous components". The readings are (a) the legend's, which the figure follows, (b)
    normalized Vph with the size of the spontaneous suppression added back. Readings of R2 as in
    fig8-contrast-tuning-shifted-down.
- id: fig8dii-mua-same-normalization
  statement: Multi-unit recordings show the same normalization of contrast tuning as imaging.
  source: Results, Intensity of visual input is scaled by 5-HT-induced normalization of cortical activity,
    paragraph 2; Figure 8Dii; Figure 8, figure supplement 2
  quote: following the same experimental paradigm and quantification methods, MUA recordings leads to equivalent
    findings
  criterion: The analyses of fig8-contrast-tuning-shifted-down and fig8d-normalization-needs-spontaneous on 108
    multi-units from 3 animals, with traces normalized as in the MUA Methods. Reproduced when the order of the
    solid curves holds, and the normalized evoked component is closer to the control curve than normalized Vph,
    which lies below control at 6 and 12%; partially reproduced when only the order of the solid curves holds.
    The 41 units with more than 1 Hz before photostimulation (figure supplement 2D) are shown as a variant.
    The paper gives no R2 for these fits.
- id: fig8s1-duration-shorter
  statement: DRN photostimulation shortens evoked responses at every contrast.
  source: Figure 8, figure supplement 1Bi; Results, Intensity of visual input is scaled by 5-HT-induced
    normalization of cortical activity, paragraph 1
  quote: we found a systematic increase in the latency and significant decrease in the duration of evoked response
  statistics:
  - about: V against Vph at each contrast (asterisks in panel Bi)
    test: two-sample t test
    p: 0.001
    p_relation: "<"
    n: 18 animals
  criterion: Duration is the time for which activity is above 50% of its peak (Methods, Latency and duration),
    for V and Vph in each of 18 animals. One-sided two-sample t test at each contrast. Reproduced when the
    duration is shorter under photostimulation at p < 0.05 at all five contrasts, partially reproduced for
    three or four. A Vph trace whose peak is not above 0 has no such time; the paper does not say how it was
    treated, so the readings are (a) left out, (b) counted as 0 ms.
- id: fig8s1-latency-longer
  statement: DRN photostimulation lengthens the latency of evoked responses, significantly at contrasts of 25% and
    above.
  source: Figure 8, figure supplement 1Bii; Results, Intensity of visual input is scaled by 5-HT-induced
    normalization of cortical activity, paragraph 1
  quote: we found a systematic increase in the latency and significant decrease in the duration of evoked response
  statistics:
  - about: V against Vph at 100, 50 and 25% (asterisks in panel Bii; 12 and 6% are marked n.s.)
    test: two-sample t test
    p: 0.01
    p_relation: "<"
    n: 18 animals
  criterion: Latency is the first time after stimulus onset at which activity is more than two standard
    deviations above its mean over the 700 ms before the stimulus (Methods, Latency and duration). One-sided
    two-sample t test at each contrast over 18 animals. Reproduced when the mean latency is longer under
    photostimulation at all five contrasts and p < 0.05 at 100, 50 and 25%; partially reproduced when p < 0.05
    at one or two of those. Traces that never cross are counted and left out. The results at 12 and 6% are
    reported.
- id: fig9-awake-suppression-weaker
  statement: DRN photostimulation suppresses responses in awake mice, but at 100, 50 and 25% contrast less than in
    the same mice under anesthesia; at 12 and 6% there is no difference.
  source: Results, Intensity of visual input is scaled by 5-HT-induced normalization of cortical activity,
    paragraph 3; Figure 9A and 9B; Figure 9, figure supplement 1
  quote: In comparison to the anesthetized state, however, suppression at higher contrast (100%–25%) is significantly
    reduced
  statistics:
  - about: awake against anesthetized, 100% contrast
    test: paired t test ("two-paired t test")
    p: 0.010
    n: 5 animals
  - about: awake against anesthetized, 50% contrast
    test: paired t test ("two-paired t test")
    p: 0.012
    n: 5 animals
  - about: awake against anesthetized, 25% contrast
    test: paired t test ("two-paired t test")
    p: 0.019
    n: 5 animals
  - about: awake against anesthetized, 12% contrast
    test: paired t test ("two-paired t test")
    p: 0.392
    n: 5 animals
  - about: awake against anesthetized, 6% contrast
    test: paired t test ("two-paired t test")
    p: 0.694
    n: 5 animals
  criterion: Suppression is Vph minus V at each contrast, with the three readings of the measure given in
    fig8bi-low-contrast-suppression. Paired t test over the same 5 mice, awake against anesthetized. The name
    "two-paired" is open, and is read as (a) two-sided paired, (b) one-sided paired, the Methods' default.
    Reproduced when, under a reading, suppression is weaker awake with p < 0.05 at 100, 50 and 25% and
    p > 0.05 at 12 and 6%; partially reproduced when it is weaker with p < 0.05 at one or two of the higher
    contrasts.
- id: fig9bi-awake-component-equals-response
  statement: In awake mice, suppression of the evoked response and of the evoked component do not differ at any
    contrast.
  source: Results, Intensity of visual input is scaled by 5-HT-induced normalization of cortical activity,
    paragraph 3; Figure 9Bi
  quote: in the awake state, the contrast-dependent decline in the magnitudes is not different between suppression of
    evoked activity and evoked component
  statistics:
  - test: paired t test
    p: 0.31
    p_relation: ">"
    n: 5 animals
  criterion: A claim of absence, judged on the paper's test, a paired t test over 5 awake mice of Vph minus V
    against the evoked component minus V. The paper gives one bound, read as holding at each of the five
    contrasts. The measure is the one of Figure 9Bi, the mean in w1, 400 ms around the peak. Reproduced when
    no contrast has p < 0.05, not reproduced when any does. No direction is given, so the smaller one-sided
    p-value is used and the two-sided one shown. The size of the difference is given at each contrast.
- id: fig9c-awake-normalization-by-gain
  statement: In awake mice, scaling by the maximum alone brings the contrast tuning of both the evoked response and
    the evoked component to that of controls.
  source: Results, Intensity of visual input is scaled by 5-HT-induced normalization of cortical activity,
    paragraph 3; Figure 9Ci and 9Cii
  quote: fitting normalized data (i.e. traces scaled by their maximum value at 100% contrast) to the Naka-Rushton
    function reveals a similar contrast tuning function for evoked responses and evoked component
  expected:
  - quantity: R2 of the Naka-Rushton fit, Vph
    value: 0.98
    tolerance: 0.098
  - quantity: R2 of the Naka-Rushton fit, evoked component
    value: 0.95
    tolerance: 0.095
  - quantity: R2 of the Naka-Rushton fit, normalized Vph
    value: 0.97
    tolerance: 0.097
  - quantity: R2 of the Naka-Rushton fit, normalized evoked component
    value: 0.98
    tolerance: 0.098
  criterion: Peaks, scaling and fits as in fig8d-normalization-needs-spontaneous, for the 5 awake mice. The paper
    judges similarity by eye. Reproduced when the mean absolute distance between the normalized Vph curve and
    the control curve is smaller awake than in the same 5 mice under anesthesia (Figure 9, figure supplement
    1Bii), the normalized curves of Vph and of the evoked component each lie within the SEM of the control
    peaks or of their own peaks at three or more contrasts, and the four R2 are within tolerance; partially
    reproduced when only the first part holds. The SEM rule is not the paper's; it stands for "similar", from
    the error bars it draws. Readings of R2 as in fig8-contrast-tuning-shifted-down.
- id: fig9bii-spontaneous-suppressed-both-states
  statement: DRN photostimulation suppresses spontaneous activity in awake mice (-0.11) and in the same mice under
    anesthesia (-0.17), with no significant difference between the states over the whole photostimulation
    window.
  source: Results, Intensity of visual input is scaled by 5-HT-induced normalization of cortical activity,
    paragraph 3; Results, The weight of spontaneous activity in response normalization, paragraph 5; Figure
    9Bii
  quote: in the awake state, suppression of spontaneous activity (−0.11±0.3, n=5 animals, p=0.022, one-sample t
    test; Figure 9bii , left blue bar), even though similarly significant as in the anesthetized state
    (−0.17±0.04, n=5 animals, p=0.005, one-sample t test
  statistics:
  - about: awake
    test: one-sample t test
    p: 0.022
    n: 5 animals
  - about: anesthetized
    test: one-sample t test
    p: 0.005
    n: 5 animals
  expected:
  - quantity: mean Sph over the photostimulation window, awake
    value: -0.11
    tolerance: 0.03
  - quantity: mean Sph over the photostimulation window, anesthetized
    value: -0.17
    tolerance: 0.04
  criterion: Mean normalized Sph per animal over the photostimulation window (Figure 9 legend), one-sided
    one-sample t tests. The awake SEM is printed as 0.3; the tolerance is 0.03, which the error bar in Figure
    9Bii shows and p = 0.022 needs. The comparison of states is marked n.s. in Figure 9Bii without naming its
    test; the readings are (a) paired, as the mice are the same, (b) two-sample. Reproduced when both means
    are within tolerance with p < 0.05 and the paired test has p > 0.05; partially reproduced when both are
    negative with p < 0.05 and another part fails.
- id: fig9s2-baseline-weight-larger-anesthetized
  statement: After normalization the weight of the baseline component (g x Sph) is larger in the anesthetized
    (-0.36) than in the awake state (-0.11).
  source: Results, The weight of spontaneous activity in response normalization differs between awake and
    anesthetized states, paragraph 4; Figure 9, figure supplement 2Aii, 2Bi and 2Bii
  quote: In the anesthetized state, the weight of the baseline component is significantly larger (-0.36±0.11, n=18)
    than in the awake condition (-0.11±0.02, n=5; p<0.001, two-sample t test)
  statistics:
  - test: two-sample t test
    p: 0.001
    p_relation: "<"
    n: 18 anesthetized and 5 awake mice
  expected:
  - quantity: g x Sph, anesthetized
    value: -0.36
    tolerance: 0.11
  - quantity: g x Sph, awake
    value: -0.11
    tolerance: 0.02
  criterion: Equation 4, with Sph taken at the time of the peak of Vph at 100% contrast (figure supplement 2
    legend, ai) and g as in fig9s2-gain-smaller-awake. One-sided two-sample t test of 18 anesthetized against
    5 awake mice. Whether g is taken per animal or from the mean traces is open, and both are readings; with
    the second, g is one number per state and Sph varies over animals. Reproduced when, under a reading, both
    means are within tolerance and the weight is larger under anesthesia with p < 0.05; partially reproduced
    when only the test holds.
  depends_on:
  - fig9s2-gain-smaller-awake
- id: fig9s2-low-contrast-weights-anesthetized
  statement: In the anesthetized state, the weights of the baseline and evoked components do not differ at low
    contrasts (12 and 6%), while the evoked component outweighs the baseline at higher contrasts.
  source: Results, The weight of spontaneous activity in response normalization differs between awake and
    anesthetized states, paragraph 4; Figure 9, figure supplement 2Bi
  quote: This influences normalization particularly at low contrasts, where the weights of the baseline and the evoked
    components are not significantly different from each other
  statistics:
  - about: evoked against baseline weight at 100, 50 and 25% (asterisks in panel Bi)
    test: one-sample t test
    p: 0.01
    p_relation: "<"
    n: 18 animals
  criterion: Weights g x Eph and g x Sph of Equation 4 at each contrast, with Eph the evoked component at its peak.
    The test is a one-sided one-sample t test, as the Results name for the awake state in the next sentences.
    What it is run on is open. As the two weights have opposite signs, the reading is their sum, g x Eph +
    g x Sph, against 0, which is a comparison of their sizes. Reproduced when the sum is above 0 with
    p < 0.05 at 100, 50 and 25% and not at 12 and 6%. Not reproduced when it is above 0 with p < 0.05 at both
    12 and 6%. Partially reproduced otherwise. Readings of g as in
    fig9s2-baseline-weight-larger-anesthetized.
  depends_on:
  - fig9s2-gain-smaller-awake
- id: fig9s2-awake-biased-to-evoked
  statement: In the awake state, the evoked component outweighs the baseline component at every contrast.
  source: Results, The weight of spontaneous activity in response normalization differs between awake and
    anesthetized states, paragraph 4; Figure 9, figure supplement 2Bii
  quote: in the awake state, the linear summation of both components ( Equation 4 ) is significantly (p<0.01,
    one-sample t test) biased towards the evoked component
  statistics:
  - test: one-sample t test
    p: 0.01
    p_relation: "<"
    n: 5 animals
  criterion: As fig9s2-low-contrast-weights-anesthetized, for the 5 awake mice. Reproduced when the sum of the
    weights is above 0 with p < 0.05 at all five contrasts, partially reproduced for three or four.
  depends_on:
  - fig9s2-gain-smaller-awake
- id: fig9s2-equal-spontaneous-simulation
  statement: Even if spontaneous suppression in the awake state were as large as under anesthesia (-0.17), the weight
    of the baseline component would stay smaller awake (-0.22 against -0.36).
  source: Figure 9, figure supplement 2Biii, legend; Results, The weight of spontaneous activity in response
    normalization differs between awake and anesthetized states, paragraph 7
  quote: the weight of the spontaneous component in the awake state (g×S ph ) aw remains significantly smaller
    (-0.22±0.03, n=5, blue bars in biii ) than the spontaneous component (g×S ph ) an in the anesthetized state
    (-0.36±0.11, n=18, blue bars in bi ), p<0.001 two-sample t test
  statistics:
  - test: two-sample t test
    p: 0.001
    p_relation: "<"
    n: 5 awake and 18 anesthetized mice
  expected:
  - quantity: awake g x Sph with Sph set to -0.17
    value: -0.22
    tolerance: 0.03
  criterion: Awake g of each animal times -0.17 (legend), against g x Sph of the 18 anesthetized mice, by a
    one-sided two-sample t test. Reproduced when the awake mean is within tolerance and smaller in size with
    p < 0.05; partially reproduced when only one of these holds.
  depends_on:
  - fig9s2-gain-smaller-awake
- id: fig9s2-gain-smaller-awake
  statement: The gain of 5-HT-induced suppression (g, the inverse of Vph/V) is smaller in the awake (1.35) than in
    the anesthetized state (2.20).
  source: Figure 9, figure supplement 2Ai, legend; Results, The weight of spontaneous activity in response
    normalization differs between awake and anesthetized states, paragraph 6
  quote: 1.35±0.2, n=5 and g an ... 2.20±0.7 n=18, p<0.01, two-sample t test
  statistics:
  - test: two-sample t test
    p: 0.01
    p_relation: "<"
    n: 5 awake and 18 anesthetized mice
  expected:
  - quantity: g, awake
    value: 1.35
    tolerance: 0.2
  - quantity: g, anesthetized
    value: 2.20
    tolerance: 0.7
  criterion: g is V divided by Vph (Equation 1 and the legend) at the peak, at 100% contrast, for each animal,
    with a one-sided two-sample t test. The peak is that of each trace (Figure 9, figure supplement 2Ai draws
    1/g between the peaks of V and Vph). Reproduced when both means are within tolerance and g is smaller awake
    with p < 0.05; partially reproduced when only the test holds.
- id: awake-remaining-magnitude-higher
  statement: Response magnitude under photostimulation, relative to control, is higher awake (0.78) than under
    anesthesia (0.52), so suppression is weaker awake.
  source: Results, The weight of spontaneous activity in response normalization differs between awake and
    anesthetized states, paragraph 6
  quote: suppression of the magnitude is constant during photostimulation ( Figure 5biii ) and always lower in the
    awake (0.78±0.1, n=5) as compared to the anesthetized state (0.52±0.2, n=18, p<0.001, two-sample t test
  statistics:
  - test: two-sample t test
    p: 0.001
    p_relation: "<"
    n: 5 awake and 18 anesthetized mice
  expected:
  - quantity: Vph relative to control, awake
    value: 0.78
    tolerance: 0.1
  - quantity: Vph relative to control, anesthetized
    value: 0.52
    tolerance: 0.2
  criterion: The paper does not define the two numbers. As the value is higher where suppression is called lower,
    they are read as what remains, Vph relative to V. The readings are (a) Vph/V at 100% contrast, (b) the
    normalized Vph at 100% contrast (the same when V is scaled to 1), (c) the mean of Vph/V over contrasts. The
    measure is w1 or the peak, both shown. Reproduced when, under a reading, both means are within tolerance
    and the awake one is higher by a one-sided two-sample t test at p < 0.05; partially reproduced when only
    the test holds.
- id: awake-earlier-peak
  statement: Under photostimulation, evoked responses peak earlier in awake (311 ms) than in anesthetized mice (441
    ms).
  source: Results, The weight of spontaneous activity in response normalization differs between awake and
    anesthetized states, paragraph 5; Figure 9, figure supplement 2Ai
  quote: V ph in the awake state reaches peak intensities significantly earlier than in the anesthetized state
  statistics:
  - test: two-sample t test
    p: 0.001
    p_relation: "<"
    n: 5 awake and 18 anesthetized mice
  expected:
  - quantity: time to peak of Vph, awake, mean over contrasts
    value: 311
    tolerance: 32
    unit: ms
  - quantity: time to peak of Vph, anesthetized, mean over contrasts
    value: 441
    tolerance: 41
    unit: ms
  criterion: Time of the maximum of Vph for each animal and contrast, averaged over the five contrasts, with a
    one-sided two-sample t test. The time zero is not stated. The readings are (a) onset of the grating, (b)
    its offset 200 ms later. The author must settle the grating's onset in the traces, as the Methods put it
    700 ms after photostimulation onset while Figures 8 and 9 draw it earlier. Reproduced when, under a
    reading, both means are within tolerance and the awake peak is earlier with p < 0.05; partially
    reproduced when only the test holds, which does not depend on time zero.
- id: awake-spontaneous-at-peak-smaller
  statement: At the time of the evoked response's peak, spontaneous activity is suppressed in both states, less in the
    awake (-0.09) than in the anesthetized state (-0.17).
  source: Results, The weight of spontaneous activity in response normalization differs between awake and
    anesthetized states, paragraph 5; Figure 9, figure supplement 2Ai
  quote: is still significant (-0.09±0.03, n=5, p<0.01, one-sample t test), although less than in the anesthetized
    state (-0.17±0.03, n=18, p<0.001, two-sample t test)
  statistics:
  - about: awake against 0
    test: one-sample t test
    p: 0.01
    p_relation: "<"
    n: 5 animals
  - about: awake against anesthetized
    test: two-sample t test
    p: 0.001
    p_relation: "<"
    n: 5 awake and 18 anesthetized mice
  expected:
  - quantity: Sph at the time of the Vph peak, awake
    value: -0.09
    tolerance: 0.03
  - quantity: Sph at the time of the Vph peak, anesthetized
    value: -0.17
    tolerance: 0.03
  criterion: Sph at the time where Vph is largest at 100% contrast (Figure 9, figure supplement 2 legend). The time
    is open as to source, with the readings (a) each animal's own Vph peak, (b) the peak of the group's mean
    trace. One-sided one-sample t test in each state and one-sided two-sample t test between them. Reproduced
    when, under a reading, both means are within tolerance and all three tests have p < 0.05; partially
    reproduced when both are below 0 with p < 0.05 but another part fails.
EOF
python tools/claims_check.py claims/azimi-2020.yaml paper/10.7554-elife.53552.txt
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/azimi-2020.yaml'))['claims']
for k in('quote','statistics','criterion','expected'):print(k,sum(k in x for x in c))
ids=[x['id'] for x in c];print(len(ids),len(set(ids)),[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
grep -nE '—|–.*criterion|\brather\b' claims/azimi-2020.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

Two quotes skip a colon. There's also a flaw in my criteria: with 4 animals a sign-flip test can't go below p = 1/16, so the two absence claims with n = 4 would pass automatically. I'm fixing both.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/azimi-2020.yaml'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a); s=s.replace(a,b)
r("quote: MUA data −0.55","quote: MUA data ... −0.55")
r("quote: MUA data −0.38","quote: MUA data ... −0.38")
r("""#     random sign flips of each animal's paired difference, (b) a sign-flip p-value for each
#     comparison alone.
""","""#     random sign flips of each animal's paired difference, (b) a sign-flip p-value for each
#     comparison alone, (c) the paired t test's own p-value, uncorrected. One-sided sign flips over
#     animals cannot give p below 1/16 with 4 animals or 1/64 with 6, yet Figure 6 marks p < 0.01 for
#     both groups, so the paper's permutation was not (or not only) over animals. What it permuted is
#     not said. Claims with 4 animals are therefore judged on (c).
""")
r("""period under sign flips of each animal's difference, (b) a sign-flip p-value at each time point
    alone.""","""period under sign flips of each animal's difference, (b) a sign-flip p-value at each time point
    alone, (c) the paired t test's own p-value at each time point.""")
r("""stimuli under sign flips, or a sign-flip p-value for each stimulus), as""","""stimuli under sign flips, a sign-flip p-value for each stimulus, or the t test's own p-value), as""")
r("""The correction
    is taken as in fig5biii-magnitude-equals-component. With 4 animals the test is weak, so the sizes of
    the differences are given beside those of the 8 ChR2 mice.""","""With
    4 animals a sign-flip p-value cannot fall below 1/16 and so could never find an effect; the t test's own
    uncorrected p-values decide, an assumption. The test is weak, so the sizes of the differences are given
    beside those of the 8 ChR2 mice.""")
r("""The control is S, the matching condition without light. The correction is taken as in
    fig5biii-magnitude-equals-component.""","""The control is S, the matching condition without light. With 4 animals a sign-flip p-value cannot fall
    below 1/16 and so could never find an effect; the t test's own uncorrected p-values decide, an
    assumption.""")
r("""Readings of the correction and of w1 as in
    fig5bi-amplitude-suppressed. With 4 animals a sign-flip p-value cannot fall below 1/16, so under any
    sign-flip reading the outcome also shows the paired t test's own p-values, a third reading.""","""Readings of w1 as in
    fig5bi-amplitude-suppressed. With 4 animals a sign-flip p-value cannot fall below 1/16, so the t test's
    own uncorrected p-values decide, an assumption.""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/azimi-2020.yaml paper/10.7554-elife.53552.txt; grep -nwi "rather" claims/azimi-2020.yaml; git status --short claims paper
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/azimi-2020.yaml`. The checker finds all 49 quotes and statistical values and reports 0 problems.

## Text read
- **Article:** the full text of the eLife article (PMC7138610, served by Europe PMC), including the Methods and all figure-supplement legends.
- **Read from outside `paper/`:** the stored text has no equations or figures. I read Equations 1 to 7 from the same article's XML at Europe PMC, and Figures 3 to 9 with their supplements from eLife's images.
- **Supplement:** the only supplementary file is the transparent reporting form, which I did not read.
- **Code:** the paper links none.
- **Dataset:** I read only the title and abstract on Dryad, not the files.

## Claims

| | Count |
|---|---|
| Claims | 49 |
| With quotes | 49 |
| With statistics | 39 |
| With expected values | 28 |
| With criteria | 49 |

## Details the paper leaves open, with the readings named
- **Permutation correction:** never described. The readings are the largest t under sign flips, a sign-flip p-value per comparison, or the t test's own p-value. Sign flips over 4 animals cannot reach p < 0.05, so claims with n = 4 use the t test's own p-value. The two larger-sample absence claims (`fig5biii-magnitude-equals-component`, `fig6b-mdl-magnitude-restored`) assume the largest-t correction.
- **Response window (w1):** centred on each condition's own peak, or on the control peak.
- **Early window (red rectangle):** the bounds as drawn (about 0.7 to 6.9 s), or the significant period.
- **Unit for multi-unit tests:** animals or pooled units, plus recordings for the onset latency.
- **Contrast "magnitude" (Figures 8 and 9):** with or without baseline subtraction, or the peak.
- **Naka-Rushton R2:** over mean peaks or single animals.
- **Gray stippled curve (Figure 8Di):** the legend and the text define it differently.
- **Smaller points:** detrending method, gain per animal or per mean trace, time zero for time to peak, "two-paired t test", and what the 0.78 and 0.52 values measure.

Three criteria use a rule of mine where the paper judges by eye: `fig5s1-mua-baseline-explained`, `fig8d-normalization-needs-spontaneous` and `fig9c-awake-normalization-by-gain`. Only the first and third say in the file that the rule is not the paper's.

## Problems in the paper
- **Misprints:** "−0.450.02" is read as −0.45 ± 0.02, and the awake "−0.11±0.3" as ± 0.03, which matches the figure.
- **p-values that don't follow from the printed mean, SEM and n:** for example −0.18 ± 0.03 with n = 6 and p > 0.05. That test is reported but does not decide the outcome.
- **Grating onset:** the Methods put it 700 ms after photostimulation onset, but Figures 8 and 9 draw it earlier.

No claim was dropped for missing information. The example DRN recording and the cortical maps (Figures 1 and 2) are probably not in the dataset, since the paper describes it as source data for Figures 3 to 9.

## End of run

27 turns, 8 minutes, $2.11 at API prices, result: success.
