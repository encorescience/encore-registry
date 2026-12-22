# takasaki-2020 · claims-check · run 48178902409

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper/; cat claims/takasaki-2020.yaml; sed -n '/Reader/,/^## /p' docs/protocol.md | head -80
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/takasaki-2020.yaml
```

```
# Claims for Takasaki, Abbasi-Asl & Waters (2020), eNeuro 7(1):ENEURO.0255-19.2019, "Superficial
# Bound of the Depth Limit of Two-Photon Imaging in Mouse Brain", doi:10.1523/eneuro.0255-19.2019,
# on CRCNS data set pvc-13 (doi:10.6080/K0NK3C7J).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record (PMC6984806, open access), as JATS XML flattened to text under
# paper/: Abstract, Introduction, Materials and Methods, Results, Discussion and the legends of
# Figures 1 to 4 and of Movie 1. The only supplementary material is Movie 1 (example movie pairs at
# 250, 450 and 650 um); no claim rests on it. No PDF was supplied. The extraction has lost the
# displayed equations of "Modeling in-focus and out-of-focus fluorescence" (Equation 1 and the
# ballistic and scattered intensity profiles are garbled or missing) and the reference list, and
# places the Figure 3 legend under "Experimental design and statistical analysis". No number is
# read from a figure: the text gives every expected value below. The data set's description
# (paper/pvc-13.data-description.txt) was read only to know what it holds; no claim comes from it.
#
# Code: the paper links none ("custom routines in Python 3", Methods, Image analysis). Every method
# below is from the Methods, the Results or the legends; a detail none of them fixes is named as
# open in the criterion, with the readings the text allows.
#
[... 388 more lines not kept]
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/takasaki-2020.yaml paper/10.1523-eneuro.0255-19.2019.txt; wc -c paper/*; sed -n '/^### Reader/,/^### /p;/Reader/,+60p' docs/protocol.md | head -120
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '/### 3. Write the claims file/,/^## Author/p' docs/protocol.md
```

```
### 3. Write the claims file

Write `claims/<paper>.yaml`, one file for the paper, across all its datasets. Its opening comment
says which text was read (the version of record or a preprint version, and the
supplement), and describes the data the paper used: the subjects, sessions,
conditions and measured variables, as the paper reports them, so that the
author can find them in the dataset.

   - One claim per finding, at the level of a figure panel or a reported
     number when the full text is available. Cover the paper's main findings,
     including those the dataset cannot test.
   - `statement`: the finding in words. `source`: where the paper shows it,
     precise enough to find without searching: a figure panel, or a section
     and paragraph ("Results, Place fields, paragraph 3").
   - `quote`: the sentence at `source` that states the finding, copied word
     for word from the full text, cut with "..." where it runs long. It lets a
     reader check the statement against the paper without opening it. For a
     finding shown only in a figure, quote the legend or the sentence of the
     Results that cites the panel.
   - `inferred`: every finding has a quote or, when no sentence of the paper
[... 111 more lines not kept]
```

**Agent**

Now the paper.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1523-eneuro.0255-19.2019.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "below [0-9]\|paragraph" claims/takasaki-2020.yaml | grep -v "^ *#"; tail -5 docs/protocol.md; grep -n "checks" -A12 docs/*.md | grep -i "ready\|changes\|kind" | head
```

```
73:    uses, Methods, Image analysis, paragraphs 4 and 5), summed over all image planes of the three experiments.
80:  source: Results, paragraph 1; Figure 1A
89:  source: Results, paragraph 1
99:  source: Results, paragraph 2; Figure 1B
107:    three-photon movies, with SDs of motion correction below 2 um at less than 350 um.
108:  source: Results, paragraph 4; Figure 3C
112:  - quantity: SD of motion correction, two-photon and three-photon, below 350 um (upper bound)
118:    frame is the mean of the x and y corrections Suite2p applied (Methods, Image analysis, paragraph 4);
120:    at depths below 350 um, the SD is below 2.2 um. Open, the pixel size (0.68 or 0.78 um per pixel, header
125:  source: Results, paragraph 4; Figure 3D
137:    paragraph 4); the paper's manual editing cannot be repeated. A range, judged widened by 10% of each
139:    read as (a) below 350 um or (b) up to and including 350 um (Results, paragraphs 4 and 6 use both).
145:  source: Results, paragraph 4; Figure 3E
148:  - quantity: ROI match below 350 um (lower bound)
153:    (Methods, Image analysis, paragraph 4). The paper matched by eye; the rule is open. Readings, a three-photon
156:    350 um or (b) up to and including 350 um (Results, paragraphs 4 and 6 use both). Reproduced when,
162:  source: Results, paragraph 4; Figure 3F
174:    paragraphs 4 and 5). A range, judged widened by 10% of each bound, 0.72 to 0.99. Open, (a) the two-photon
177:    350 um or (b) up to and including 350 um (Results, paragraphs 4 and 6 use both). Reproduced when,
182:  source: Results, paragraph 5; Figure 3B to 3D
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
cd claims && python - <<'EOF'
import re
p='takasaki-2020.yaml'; s=open(p).read()
m={'4':'3','5':'4','6':'5','7':'6','8':'7'}
s=re.sub(r'Results, paragraph (\d)\b', lambda x:'Results, paragraph '+m.get(x.group(1),x.group(1)), s)
s=s.replace('Results, paragraphs 4 and 6 use both','Results, paragraphs 3 and 5 use both')
s=s.replace('Results, paragraphs 7 and 8;','Results, paragraphs 6 and 7;')
s=s.replace('source: Results, paragraph 6; Discussion, paragraphs 1 and 4','source: Results, paragraph 6; Discussion, paragraphs 1 and 5')
open(p,'w').write(s)
EOF
grep -n "Results, paragraph\|Discussion, paragraphs" takasaki-2020.yaml
```

```
80:  source: Results, paragraph 1; Figure 1A
89:  source: Results, paragraph 1
99:  source: Results, paragraph 2; Figure 1B
108:  source: Results, paragraph 3; Figure 3C
125:  source: Results, paragraph 3; Figure 3D
139:    read as (a) below 350 um or (b) up to and including 350 um (Results, paragraphs 3 and 5 use both).
145:  source: Results, paragraph 3; Figure 3E
156:    350 um or (b) up to and including 350 um (Results, paragraphs 3 and 5 use both). Reproduced when,
162:  source: Results, paragraph 3; Figure 3F
177:    350 um or (b) up to and including 350 um (Results, paragraphs 3 and 5 use both). Reproduced when,
182:  source: Results, paragraph 4; Figure 3B to 3D
198:  source: Results, paragraph 4; Figure 3B; Discussion, paragraph 1
211:  source: Results, paragraph 4; Figure 3C
236:  source: Results, paragraph 4; Figure 3D
246:  source: Results, paragraph 4; Figure 3E and 3F
261:  source: Results, paragraph 5; Figure 3H
288:  source: Results, paragraph 5; Figure 3G
306:  source: Results, paragraph 5; Figure 3J
320:  source: Results, paragraph 6; Figure 4A
333:  source: Results, paragraphs 6 and 7; Figure 4A; Discussion, paragraph 2
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims/takasaki-2020.yaml",
 "offset": 96,
 "limit": 160
}
```

```
96	- id: fig1b-two-photon-contrast-loss
97	  statement: In mice expressing GCaMP broadly in cortical pyramidal neurons, two-photon images lose contrast
98	    hundreds of micrometers below the surface, where three-photon images keep it.
99	  source: Results, paragraph 2; Figure 1B
100	  quote: loss of contrast was noticeable in two-photon images from hundreds of micrometers below the brain
101	    surface, where contrast was preserved by three-photon excitation
102	  criterion: Figure 1B is from an Emx1-IRES-Cre;CaMK2a-tTA;Ai94 mouse with separate fields of view, which
103	    the data set's description does not list. If those images are not there, the claim is not tested here;
104	    the same comparison on the Figure 3 movies is claim fig3b-two-photon-contrast-decline.
105	- id: fig3c-superficial-motion
106	  statement: In superficial cortex, Suite2p motion correction gives similar results on two-photon and
107	    three-photon movies, with SDs of motion correction below 2 um at less than 350 um.
108	  source: Results, paragraph 3; Figure 3C
109	  quote: the results of motion correction and segmentation on two-photon and three-photon movies were
110	    similar (SDs of motion correction distributions <2 µm at <350 µm
111	  expected:
112	  - quantity: SD of motion correction, two-photon and three-photon, below 350 um (upper bound)
113	    value: 2
114	    tolerance: 0.2
115	    unit: um
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='takasaki-2020.yaml'; s=open(p).read()
R=[
# fig1b: criterion when images exist
("""If those images are not there, the claim is not tested here;
    the same comparison on the Figure 3 movies is claim fig3b-two-photon-contrast-decline.""",
"""If those images are not there, the claim is not tested here;
    the same comparison on the Figure 3 movies is claim fig3b-two-photon-contrast-decline. If they are,
    contrast is measured as in that claim; the paper gives no rule, and fixed here, reproduced when at
    the deepest Figure 1B depth (600 um) the two-photon contrast is below half the three-photon contrast."""),
# fig3c-superficial-motion
("""  - quantity: SD of motion correction, two-photon and three-photon, below 350 um (upper bound)""",
 """  - quantity: SD of motion correction, two-photon and three-photon, shallower than 350 um (upper bound)"""),
("""Motion correction per
    frame is the mean of the x and y corrections Suite2p applied (Methods, Image analysis, paragraph 4);
    its SD over frames is taken per movie. Reproduced when, for every two-photon and three-photon movie
    at depths below 350 um, the SD is below 2.2 um. Open, the pixel size (0.68 or 0.78 um per pixel, header
    item 2); both are shown, as is the SD of x and y corrections taken apart.""",
"""Motion correction
    is the mean of the x and y corrections Suite2p applied (Methods, Image analysis, paragraph 4). Open,
    how the mean and the SD combine, (a) the per-frame mean of the x and y corrections, its SD over frames,
    or (b) the SD over frames of the x and of the y corrections, averaged. Open, the depth value as (c)
    the mean of experiments at each depth (Figure 3C plots mean and SEM of three experiments) or (d) each
    movie. Reproduced when, under one reading, the two-photon and the three-photon SD at every depth shallower
    than 350 um is below 2.2 um. Open, the pixel size (0.68 or 0.78 um per pixel, header item 2); both
    are shown."""),
# depth wording
("""read as (a) below 350 um or (b) up to and including 350 um""","""read as (a) shallower than 350 um or (b) up to and including 350 um"""),
("""  - quantity: ROI match below 350 um (lower bound)""","""  - quantity: ROI match shallower than 350 um (lower bound)"""),
("""Superficial depths read as (a) below
    350 um or (b) up to and including 350 um (Results, paragraphs 3 and 5 use both). Reproduced when,
    under one reading, the match""","""Superficial depths read as (a) shallower
    than 350 um or (b) up to and including 350 um (Results, paragraphs 3 and 5 use both). Reproduced when,
    under one reading, the match"""),
# fig3f
("""neuropil subtracted with r = 1, and correlated with scipy.stats.pearsonr (Methods, Image analysis,
    paragraphs 4 and 5). A range""","""neuropil subtracted with r = 1, and correlated with scipy.stats.pearsonr (Methods, Image analysis,
    paragraphs 3 and 4). A range"""),
("""mean or (d) the median over ROIs, then the mean over experiments. Superficial depths read as (a) below
    350 um""","""mean or (d) the median over ROIs, then the mean over experiments; the ROIs correlated (e) all three-photon
    ROIs or (f) only those matched in a two-photon image under a reading of claim fig3e-superficial-roi-match
    ("traces extracted from matching neurons", Results, paragraph 3). Superficial depths read as (a) shallower
    than 350 um"""),
# fig3c deep
("""its SD was below 3
    um above 400 um, and""","""its SD was below 3
    um at depths shallower than 400 um, and"""),
("""  - quantity: SD of motion correction below 400 um (upper bound)""","""  - quantity: SD of motion correction shallower than 400 um (upper bound)"""),
("""Reproduced when the
    SDs below 400 um and the three-photon SD""","""Reproduced when the
    two-photon and three-photon SDs at every depth shallower than 400 um and the three-photon SD"""),
("""Open, the 650 um value as (a) the mean
    of experiments or (b) each experiment.""","""Open, the 650 um value as (a) the mean
    of experiments or (b) each experiment. The increase with depth is judged by these values alone; the
    paper gives no test of it."""),
# fig3ef
("""Reproduced when both measures stay within 10% of that
    mean down to 350 um and fall more than 10% below it at some depth beyond 400 um, the first such depth
    lying between 350 and 450 um (the 350 to 400 um onset with 10% of the bounds).""",
"""Reproduced when both measures stay within 10% of that
    mean at every depth up to 350 um and, for each, the first depth at which it falls more than 10% below
    that mean lies in 360 to 450 um (the paper's onset, beyond 350 to 400 um, as the next plane, with
    10% of the bounds)."""),
# fig3h / fig3g citations
]
for a,b in R:
    n=s.count(a); assert n>=1,(n,a[:60])
    s=s.replace(a,b)
s=s.replace("""Image analysis, paragraphs 4 and 5); per trial""","""Image analysis, paragraphs 3 to 5); per trial""")
open(p,'w').write(s)
EOF
grep -n "below 3[05]0\|below 400\|paragraphs 3 to 5" takasaki-2020.yaml
```

```
283:    Image analysis, paragraphs 3 to 5); per trial the peak dF/F in the 2 s grating; the preferred direction
301:    Image analysis, paragraphs 3 to 5); per trial the peak dF/F in the 2 s grating; the preferred direction
362:    less similar below 400 um, so the two-photon depth limit matches the depth at which in-focus and out-of-focus
```

**Agent calls Read**

```json
{
 "file_path": "claims/takasaki-2020.yaml",
 "offset": 358,
 "limit": 20
}
```

```
358	  depends_on:
359	  - fig4a-in-focus-decline
360	- id: depth-limit-equals-balance-depth
361	  statement: Two-photon and three-photon results are equivalent at depths down to about 450 um and become
362	    less similar below 400 um, so the two-photon depth limit matches the depth at which in-focus and out-of-focus
363	    fluorescence are equal.
364	  source: Results, paragraph 6; Discussion, paragraphs 1 and 5
365	  quote: Hence our results support the depth limit corresponding to the depth at which in-focus and out-of-focus
366	    fluorescence are equal
367	  criterion: The paper names the measures (Discussion, paragraph 1, motion, ROI count, ROI match, trace
368	    correlation, preferred direction) but gives no rule for the depth at which each deteriorates. Fixed
369	    here, for each of ROI match, trace correlation and direction match (claims fig3e, fig3f, fig3h, same
370	    readings), the deepest depth at which the mean of experiments is still at least 80% of its mean at
371	    200 to 350 um. Reproduced when the median of these three depths lies in 360 to 495 um and within 50
372	    um (one plane step as the text's depths suggest) of the balance depth of claim fig4a-balance-depth.
373	  depends_on:
374	  - fig3ef-match-correlation-decline
375	  - fig3j-direction-match-decline
376	  - fig4a-balance-depth
377	- id: fig4a-model-prediction
```

**Agent calls Bash**

```bash
python - <<'EOF'
p='takasaki-2020.yaml'; s=open(p).read()
a="""become
    less similar below 400 um, so"""
b="""become
    less similar more than 400 um below the surface, so"""
assert s.count(a)==1; s=s.replace(a,b)
new='''- id: measures-deteriorate-400-550
  statement: Many measures (estimated motion, number of neurons segmented, matching of segmented neurons,
    trace correlation, similarity of fluorescence changes, similarity of preferred direction) were robust
    to two-photon contrast loss to about 400 um but deteriorated between 400 and 550 um on average, some
    abruptly.
  source: Discussion, paragraph 1; Figure 3C to 3J
  quote: Many measures (estimated motion, number of neurons segmented, matching of segmented neurons,
    correlation traces, similarity of fluorescence changes, similarity of preferred direction) were robust
    to changes in two-photon image contrast to ∼400 µm, but deteriorated between 400 and 550 µm on average
  criterion: The paper gives no rule for when a measure deteriorates. Measures as in claims fig3c-superficial-motion
    (two-photon SD), fig3d-superficial-roi-count (two-photon count), fig3e-superficial-roi-match, fig3f-superficial-correlation
    and fig3h-direction-match-superficial (per depth), under the same readings, as the mean of experiments
    per depth (direction match pooled over experiments). Fixed here, a measure has deteriorated at the
    first depth where it is below 80% of its mean at 200 to 350 um (for the motion SD, above 3 um, the
    value the Results give for depths shallower than 400 um). Reproduced when, for every measure, that
    first depth is deeper than 350 um, and the median of the five lies in 360 to 605 um (400 to 550 um
    widened by 10% of each bound). "Some abruptly" is not judged; the per-depth values are shown. Similarity
    of fluorescence changes is left out, as the paper defines no per-depth measure of it.
  depends_on:
  - fig3c-two-photon-motion-deep
  - fig3d-few-rois-deep
  - fig3ef-match-correlation-decline
  - fig3j-direction-match-decline
'''
k='- id: fig4a-model-prediction'
assert s.count(k)==1; s=s.replace(k,new+k)
s=s.rstrip('\n')+'''
checks:
- date: 2026-12-08
  kind: agent
  model: claude-opus-5-5
  ready: true
  changes:
  - All claims citing Results paragraphs 4 to 8 renumbered 3 to 7 (and "paragraphs 4 and 6 use both" to
    3 and 5); in the text supplied "In superficial cortex, two-photon and three-photon results were similar"
    is the third Results paragraph, since "To compare two-photon and three-photon excitation more directly"
    continues the second.
  - depth-limit-equals-balance-depth, source Discussion paragraph 4 changed to 5; the "equivalent less
    than or equal to ∼450 µm" sentence is in the fifth Discussion paragraph (In summary); statement "less
    similar below 400 um" reworded to "more than 400 um below the surface", as "below" is used elsewhere
    in the file for shallower depths.
  - fig3c-superficial-motion, fig3d-superficial-roi-count, fig3e-superficial-roi-match, fig3f-superficial-correlation,
    fig3c-two-photon-motion-deep, depth wording "below 350/400 um" changed to "shallower than", since
    "below" in the paper means deeper below the pia and the old wording could be read either way.
  - fig3c-superficial-motion, "Motion correction was the mean of x- and y-corrections" (Methods, Image
    analysis, paragraph 4) allows a per-frame mean of x and y or a mean of their SDs; both are now readings
    (the SD of x and y apart was only shown before). The test was on every movie, but Figure 3C plots
    the mean of three experiments per depth; both are now readings.
  - fig3c-two-photon-motion-deep, the sub-400 um bound now applies to both two-photon and three-photon
    SDs at each depth, and the criterion says that the "increased with depth" part is judged by these values,
    as the paper gives no test.
  - fig3f-superficial-correlation, added readings for which ROIs are correlated (all three-photon ROIs,
    Methods, Image analysis, paragraph 4, or only matched ones, Results, "traces extracted from matching
    neurons"); citation for r = 1 corrected to Image analysis paragraph 3.
  - fig3h-direction-match-superficial and fig3g-trial-responses-superficial, citation for the traces
    widened to Image analysis paragraphs 3 to 5 (neuropil subtraction and dF/F are in paragraph 3).
  - fig3ef-match-correlation-decline, the old rule was self-contradictory (a fall "at some depth beyond
    400 um" with the first fall "between 350 and 450 um"); rewritten as the first depth falling more
    than 10% below the 200 to 350 um mean lying in 360 to 450 um.
  - fig1b-two-photon-contrast-loss, had no rule should the Figure 1B images be in the data; added one,
    fixed here and said to be.
  - Added claim measures-deteriorate-400-550, the Discussion's summary that the measures held to about
    400 um and deteriorated between 400 and 550 um, a main finding with no claim.
  - Open, not settled from the paper. The Results paragraph count depends on the text's paragraph breaks;
    no PDF was supplied to confirm them. The model equations (fig4a-model-prediction, fig4a-three-photon-no-background)
    are lost from the text supplied, and the refractive index is not given. The manual ROI editing and
    matching, the F0 of dF/F, the peak window, and the 22.5-pixel contrast blocks stay open as the file
    names them. Several thresholds (fig3-three-photon-stable, fig3d-few-rois-deep, fig3g, fig3j, depth-limit-equals-balance-depth,
    mouse-variability-deep, measures-deteriorate-400-550) are fixed here, as the paper gives none, and
    say so.
'''
open(p,'w').write(s)
EOF
cd .. && python tools/claims_check.py claims/takasaki-2020.yaml paper/10.1523-eneuro.0255-19.2019.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "—\|rather" claims/takasaki-2020.yaml; git diff --stat
```

```
claims/takasaki-2020.yaml | 155 ++++++++++++++++++++++++++++++++++------------
 1 file changed, 115 insertions(+), 40 deletions(-)
```

**Agent**

The checked file is fit for an attempt (`ready: true`), with the open points listed below. The edits and the new `checks` entry are in `claims/takasaki-2020.yaml`; nothing is committed.

**Checker:** before my edits it reported `22 claims, 22 quotes, 0 statistical values, 0 problems`; after them, `claims/takasaki-2020.yaml: 23 claims, 23 quotes, 0 statistical values, 0 problems`. The paper reports no tests, so no statistics are recorded, which is correct.

**Changes, by claim**
- **All claims citing Results paragraphs 4 to 8:** the numbers were one too high for the supplied text, where the "To compare..." passage belongs to paragraph 2. They are now 3 to 7.
- **depth-limit-equals-balance-depth:** the source said Discussion paragraph 4; the sentence is in paragraph 5 ("In summary"). In the statement, "less similar below 400 um" now reads "more than 400 um below the surface".
- **fig3c-superficial-motion, fig3d-superficial-roi-count, fig3e-superficial-roi-match, fig3f-superficial-correlation, fig3c-two-photon-motion-deep:** "below 350/400 um" could mean deeper or shallower, so it now says "shallower than".
- **fig3c-superficial-motion:** two pairs of readings were added.
  - The Methods' "mean of x- and y-corrections" could be a per-frame mean, then its SD, or the mean of the x and y SDs.
  - The test can be per depth (the mean of experiments, as Figure 3C plots it) or per movie. The old criterion required it for every movie.
- **fig3c-two-photon-motion-deep:** the bound for depths shallower than 400 um now covers both two-photon and three-photon. The criterion now says the "increased with depth" part has no test in the paper.
- **fig3f-superficial-correlation:** added readings for which ROIs are correlated (all three-photon ROIs, or only the matched ones) and fixed the citation for r = 1.
- **fig3g / fig3h:** the Methods citation now covers Image analysis paragraphs 3 to 5.
- **fig3ef-match-correlation-decline:** the old rule contradicted itself. It now passes when the first depth that falls more than 10% below the 200 to 350 um mean lies between 360 and 450 um.
- **fig1b-two-photon-contrast-loss:** it had no rule in case the Figure 1B images are in the data. I added one and marked it as fixed by the file, since the paper gives none.
- **New claim, measures-deteriorate-400-550:** this covers the Discussion's finding that the measures held to about 400 um and got worse between 400 and 550 um, which had no claim.

**Still open**
- The paragraph numbers depend on the text's paragraph breaks, and no PDF was supplied to confirm them.
- The model equations are missing from the text, and the refractive index is not given. This affects fig4a-model-prediction and fig4a-three-photon-no-background.
- The paper's manual ROI editing and matching cannot be repeated.
- The method leaves several details open, each named in the file as readings:
  - the baseline (F0) for dF/F
  - the time window for the peak response
  - how the 22.5-pixel contrast blocks are formed
  - the pixel size
- Several claims use thresholds the file sets because the paper gives none, and each says so.

## End of run

13 turns, 2 minutes, $0.95 at API prices, result: success.
