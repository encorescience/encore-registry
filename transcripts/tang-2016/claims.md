# tang-2016 · claims · run 51875732676

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py; grep -rl "b2t22" --include=* . 2>/dev/null | grep -v .git/ | head
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*; grep -n "^#" docs/protocol.md; wc claims/fouke-2025.yaml tools/claims_check.py
```

**Agent calls Bash**

```bash
cat tools/claims_check.py; grep -rl "b2t22" --exclude-dir=.git . | head
```

Result: not kept, because it reads the paper's text.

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

[... 110 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0146017.txt",
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1371-journal.pone.0146017.txt",
 "offset": 331
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/dryad-b2t22.yaml papers/datasets/tang-2016.yaml; cat schemas/claims.schema.json
```

```
# Whether each paper Dryad:b2t22 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: dryad
  id: b2t22
date: '2026-12-26'
papers:
- doi: 10.1371/journal.pone.0146017
  relation: primary_article
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: The paper's published data availability statement names this Dryad dataset as the place of all its data files. The dataset has the paper's title and abstract, authors at the same institution, and a description of spike times and sample code for the paper's figures.
  evidence:
  - source: Data availability (PLOS ONE article page and Europe PMC XML, absent from the stored text)
    quote: 'All data files are available from the public repository Dryad (DOI: doi:10.5061/dryad.b2t22).'
[... 367 more lines not kept]
```

**Agent**

The stored text is complete except for one gap: the DSI and OSI equations dropped out ("the two equations given below"). I'll check the publisher's copy of the article for them.

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p art && for u in "https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0146017&type=manuscript" "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC4712148/fullTextXML"; do n=$(echo "$u"|md5sum|cut -c1-6); curl -sSL -m 60 -o art/$n.xml -w "%{http_code} %{size_download} $n\n" "$u"; done; ls -la art; python3 -I - <<'E'
import re,glob
for f in glob.glob('art/*.xml'):
    s=open(f,errors='replace').read()
    print(f,len(s)); 
    i=s.find('two equations given below'); print(s[i-100:i+3500] if i>0 else 'none')
    print(re.findall(r'<supplementary-material.{0,300}',s,re.S)[:5]); 
    i=s.lower().find('data availab');print(s[i:i+500])
E
```

```
200 170527 a46d9a
500 150 904444
total 180
drwxr-xr-x 2 runner runner   4096 Dec 26 01:26 .
drwx------ 7 runner runner   4096 Dec 26 01:25 ..
-rw-r--r-- 1 runner runner    150 Dec 26 01:26 904444.xml
-rw-r--r-- 1 runner runner 170527 Dec 26 01:25 a46d9a.xml
art/a46d9a.xml 170099
onses. The orientation and direction selectivity indices were obtained as the absolute value of the two equations given below. Preferred orientation and direction was calculated as the phase of the same equation.</p>
<disp-formula id="pone.0146017.e006">
<alternatives>
<graphic id="pone.0146017.e006g" mimetype="image" position="anchor" xlink:href="info:doi/10.1371/journal.pone.0146017.e006" xlink:type="simple"/>
<mml:math display="block" id="M6">
<mml:mrow><mml:mfrac><mml:mrow><mml:mi>∑</mml:mi><mml:mspace width="0.15em"/><mml:mi mathvariant="bold-italic">F</mml:mi><mml:mrow><mml:mo>(</mml:mo><mml:mi mathvariant="bold-italic">θ</mml:mi><mml:mo>)</mml:mo></mml:mrow><mml:msup><mml:mi mathvariant="bold-italic">e</mml:mi><mml:mrow><mml:mn mathvariant="bold">2</mml:mn><mml:mi mathvariant="bold-italic">i</mml:mi><mml:mi mathvariant="bold-italic">θ</mml:mi></mml:mrow></mml:msup></mml:mrow><mml:mrow><mml:mi>∑</mml:mi><mml:mspace width="0.15em"/><mml:mi mathvariant="bold-italic">F</mml:mi><mml:mrow><mml:mo>(</mml:mo><mml:mi mathvariant="bold-italic">θ</mml:mi><mml:mo>)</mml:mo></mml:mrow></mml:mrow></mml:mfrac><mml:mspace width="0.25em"/><mml:mi mathvariant="bold-italic">for OSI and</mml:mi><mml:mspace width="0.25em"/><mml:mfrac><mml:mrow><mml:mi>∑</mml:mi><mml:mspace width="0.15em"/><mml:mi mathvariant="bold-italic">F</mml:mi><mml:mrow><mml:mo>(</mml:mo><mml:mi mathvariant="bold-italic">θ</mml:mi><mml:mo>)</mml:mo></mml:mrow><mml:msup><mml:mi mathvariant="bold-italic">e</mml:mi><mml:mrow><mml:mi mathvariant="bold-italic">i</mml:mi><mml:mi mathvariant="bold-italic">θ</mml:mi></mml:mrow></mml:msup></mml:mrow><mml:mrow><mml:mi>∑</mml:mi><mml:mspace width="0.15em"/><mml:mi mathvariant="bold-italic">F</m
[... 27 more lines not kept]
```

**Agent**

Eq. 6 is recovered from the PLOS XML, and the article lists no supplement. One quick check of how the other flattened equations are structured, then I'll write the file.

**Agent calls Bash**

```bash
grep -L "^dataset:" claims/*.yaml | wc -l; ls claims/*.yaml | wc -l
python3 -I - $TMPDIR/art/a46d9a.xml <<'E'
import sys,re
s=open(sys.argv[1]).read()
def f(m):
    m=re.sub(r'\s*\n\s*','',m)
    m=m.replace('<mml:mfrac>','FRAC{').replace('</mml:mfrac>','}').replace('<mml:msup>','SUP{').replace('</mml:msup>','}').replace('<mml:msubsup>','SUBSUP{').replace('</mml:msubsup>','}').replace('<mml:mrow>','(').replace('</mml:mrow>',')')
    return re.sub(r'<[^>]+>',' ',m)
for d in re.findall(r'<disp-formula.*?</disp-formula>',s,re.S): print(re.sub(' +',' ',f(d)),'\n')
E
```

```
326
554
 ( RF ( ( ( x , y ) ) ) = SUP{ Ae ( − ( ( (( ( (FRAC{( x − x c )( 2 SUBSUP{ σ x 2 })}) ) ) − ( ( (FRAC{( y − y c )( 2 SUBSUP{ σ y 2 })}) ) )) ) ))}) Eq. 1  

 ( R ( v ) = b + ( ( k c − b ) ) ( (SUP{ e ( − SUP{( ( ( π r c v ) ) ) 2 })} − k s SUP{ e ( − SUP{( ( ( π r s v ) ) ) 2 })}) ) ) Eq. 2  

 ( R ( ( ω ) ) = b 1 + ( ( ( a − b 1 ) ) )SUP{ e ( − SUP{(( [ (FRAC{( p − ω ) s }) ] )) 2 })} for ω &lt; p ) Eq. 3  

 ( R ( ( ω ) ) = b 2 + ( ( ( a − b 2 ) ) )SUP{ e ( − SUP{(( [ (FRAC{( p − ω ) s }) ] )) 2 })} for ω &gt; p ) Eq. 4  

 ( R ( ( c ) ) = b + ( ( ( R ( max ) − b ) ) )FRAC{(SUP{ c n })(SUP{ c n } + SUP{ h n })}) Eq. 5  

 (FRAC{( ∑ F ( ( θ ) )SUP{ e ( 2 i θ )})( ∑ F ( ( θ ) ))} for OSI and FRAC{( ∑ F ( ( θ ) )SUP{ e ( i θ )})( ∑ F ( ( θ ) ))} for DSI ) Eq. 6
```

**Agent calls Bash**

```bash
cat > claims/tang-2016.yaml <<'E'
# Claims for Tang, Ardila Jimenez, Chakraborty & Schultz (2016), "Visual Receptive Field Properties of
# Neurons in the Mouse Lateral Geniculate Nucleus", PLOS ONE, doi:10.1371/journal.pone.0146017.
# Dataset: DRYAD:b2t22 (papers/datasets/tang-2016.yaml).
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record, full text with Methods and tables (PMC4712148, JATS XML flattened to
# text). The article lists no supplement. The stored text drops the equation of the orientation and
# direction indices and garbles the others, so the six equations were read from the publisher's JATS XML of
# the same version (journals.plos.org). No PDF was supplied and no figure image was opened; every number
# here is from the text, legends or tables.
#
# Code: the article links no code repository. The archive's description of the dataset mentions sample
# MATLAB code for generating figures. It is one of the dataset's files, so the reader did not open it. An
# author who reads it should follow the Methods where they speak, use the code where they are silent, and
# show the code's choice as a variant where they disagree (protocol, Reader, step 2).
#
# Data the paper used: extracellular recordings from the LGN of 20 adult (2 to 4 months) female C57Bl/6
# mice under isoflurane with chlorprothixene, 28 penetrations, 16-channel NeuroNexus arrays
# (A1x16-Poly2-5mm-50s-177), sampled at 20 kHz, 300 to 9000 Hz; spikes sorted with Klusta-Kwik. 189 single
# units with centre-surround receptive fields, 185 kept (90 ON, 95 OFF).
# Stimuli (Table 1), full-screen drifting sinusoidal gratings, each trial with 1 s blank before and after:
#   spatial frequency 0.02, 0.03, 0.04, 0.06, 0.08, 0.12, 0.16, 0.32, 0.64, 0.96 c/deg at 1 Hz, contrast
#     0.98, direction 0; 7 s trials, 6 repeats (60 trials);
#   temporal frequency 0.3, 0.4, 0.6, 1.2, 1.6, 2.4, 3.2, 4.8, 6.4, 9.6 Hz at 0.03 c/deg, contrast 0.98,
#     direction 0; 14 s trials, 4 repeats (40 trials);
#   contrast 0.10, 0.20, 0.39, 0.58, 0.78, 0.98 at 0.03 c/deg, 1 Hz, direction 0; 7 s trials, 10 repeats
#     (60 trials);
#   direction 0 to 315 deg in steps of 45 at 0.03 c/deg, 1 Hz, contrast 0.98; 7 s trials, 6 repeats
#     (48 trials).
# Flicker: full-field black and white, 600 ms each, interleaved, 800 presentations. Contrast noise movie:
# 5 min grey then 5 min movie, four times. Units per analysis: 185 receptive field and firing rate, 92
# spatial frequency and linearity, 58 temporal frequency, 131 (128 fitted) contrast, 129 direction, 127
# flicker. Each unit has a location in the anterior, middle or posterior LGN from histology.
#
# Conventions used by the criteria below.
#   Fits. Least-square error minimisation (Methods, Data analysis). A unit is well fitted when the fit
#   explains at least 95% of the variance in the response (Results, Spatial frequency tuning properties and
#   Contrast sensitivity; Temporal frequency tuning says "the same criterion"). Starting values and bounds
#   are not given; use several starts and keep the best fit, a standard choice. That the variance explained
#   is that of the trial-averaged tuning curve is read from the figure legends (open circles are mean
#   firing rates, curves the fits of these data).
#     Eq. 2: R(v) = b + (kc - b)(exp(-(pi rc v)^2) - ks exp(-(pi rs v)^2)).
#     Eqs. 3 and 4: R(w) = b1 + (a - b1) exp(-((p - w)/s)^2) for w < p, and the same with b2 for w > p.
#     Eq. 5: R(c) = b + (Rmax - b) c^n / (c^n + h^n).
#     Eq. 6: OSI = |sum F(t) exp(2it) / sum F(t)|, DSI = |sum F(t) exp(it) / sum F(t)|.
#   Tolerances. A mean printed with its SEM has the SEM as tolerance. A median printed with quartiles has
#   10% of the value, because the quartiles describe the spread of cells and not the uncertainty of the
#   median. Counts and percentages have 10%, so small counts must match exactly.
#   Statistics. All tests two-tailed at 0.05; unpaired t-test for normal data, Mann-Whitney-Wilcoxon for
#   two non-normal groups, Kruskal-Wallis for three or more; normality by D'Agostino-Pearson when n > 30
#   (Methods, Statistics).
#   OPEN, "amplitude". The paper never says whether a response amplitude at 1%, 20% or 50% of peak is (a)
#   the fitted firing rate itself or (b) the rate above the baseline parameter of the fit. The criteria
#   name both where it matters.
#
# Places where the paper disagrees with itself, recorded in the claims they touch: C50 mean 0.51 (Results)
# or 0.50 (Figure 7F); 4 non-linear cells (Figure 6C) or 7 (Results on Figure 11H); 4 of 58 low-pass cells
# (Results) or 4 of 57 (Discussion); 2 cells evoked below spontaneous (Results) or "cells below the line"
# among the 4 of 189 undriven units (Discussion).
schema_version: 2
paper: doi:10.1371/journal.pone.0146017
claims:
- id: unit-yield
  statement: Of 189 well-isolated LGN units with centre-surround receptive fields, from 28 penetrations in
    20 mice, 4 (2.1%) did not respond to any drifting grating, which left 185 units.
  source: Results, paragraph 2
  quote: A small subset of units were excluded from our dataset due to their lack of response to any episodic
    drifting grating stimuli (4/189, 2.1%). After these exclusions, 185 units were used to characterize
    response features of the LGN.
  expected:
  - quantity: units kept
    value: 185
    tolerance: 18.5
    unit: units
  - quantity: units not driven by any grating
    value: 4
    tolerance: 0.4
    unit: units
  criterion: The number of units in the dataset, and the number that respond to no grating. The paper gives
    no test for a lack of response, so the 4 can be judged only if the dataset holds or marks the excluded
    units. Partially reproduced when only the 185 can be confirmed.
- id: on-off-proportions
  statement: ON-centre and OFF-centre cells are similarly frequent, 90 of 185 (48.6%) ON and 95 of 185
    (51.4%) OFF.
  source: Results, paragraph 5; Results, Parallel projections of ON- and OFF- centre cells, paragraph 1
  quote: ON- and OFF-centre cells were similarly frequent in our data set, with 48.6% (90/185) ON-centre cells
    and 51.4% (95/185) OFF-centre cells observed.
  expected:
  - quantity: ON-centre units
    value: 90
    tolerance: 9
    unit: units
  - quantity: OFF-centre units
    value: 95
    tolerance: 9.5
    unit: units
  criterion: ON or OFF is the polarity of the receptive field from the spike-triggered average of the contrast
    noise movie (Results, paragraph 5; Methods, Data analysis), that is the sign of the centre. The lag of
    the average is not given; the lag of the largest absolute response is a standard choice. If the
    dataset holds only the authors' ON and OFF labels, the counts are taken from them and the notes say that
    the classification was not recomputed.
- id: fig1d-rf-centres
  statement: Most receptive field centres lie between -30 and 0 deg vertically and between 40 and 100 deg
    horizontally on the monitor.
  source: Figure 1D; Results, paragraph 6
  quote: The majority of the cells reveal receptive field centres located within -30~0 deg (Y axis) and 40~100
    deg (X axis) in the visual dimensions of the monitor.
  criterion: Centres are the peak coordinates (xc, yc) of the 2D Gaussian fitted to the spike-triggered
    average (Methods, Eq. 1), in the monitor coordinates of Figure 1D. Reproduced when more than half of the
    185 units have both coordinates inside the stated ranges. "Majority" is read as more than half. A second
    reading takes each axis separately, more than half of the units inside each range.
- id: fig1e-circular-fields
  statement: Receptive fields are mostly circular; 139 of 185 units (75.1%) have a horizontal to vertical
    radius ratio between 0.7 and 1.3.
  source: Figure 1E; Results, paragraph 7
  quote: Based on this criterion, 75.1% (139/185) of the units in the data set displayed circular receptive
    fields.
  expected:
    quantity: units with circular receptive fields
    value: 75.1
    tolerance: 7.51
    unit: percent of units
  criterion: Radii are the standard deviations sigma x and sigma y of the 2D Gaussian fitted to the
    spike-triggered average (Methods, Eq. 1; Results, paragraph 7). Eq. 1 is printed without squares on (x -
    xc) and (y - yc) and with a minus sign between the terms; it is read as the usual 2D Gaussian the text
    names. The ratio is horizontal over vertical, and circular means 0.7 to 1.3. If the dataset holds the
    fitted radii, they are used and the notes say so.
- id: rf-radius
  statement: Among the circular units the median receptive field centre radius is 6.5 deg (quartiles 5.3 and
    8.1), 5 of 139 (3.6%) exceed 10 deg, and the largest is 11.5 deg.
  source: Results, paragraph 7; Table 2
  quote: there were 3.6% (5/139) units with receptive field radius exceeding 10 deg, with a maximum radius of
    11.5 deg, and the median with interquartile ranges of receptive field centre radius was 6.5 (5.3, 8.1)
    deg.
  depends_on:
  - fig1e-circular-fields
  expected:
  - quantity: median receptive field radius
    value: 6.5
    tolerance: 0.65
    unit: deg
  - quantity: circular units with radius above 10 deg
    value: 5
    tolerance: 0.5
    unit: units
  - quantity: largest radius
    value: 11.5
    tolerance: 1.15
    unit: deg
  criterion: The radius of a circular unit is the average of its horizontal and vertical radii (Results,
    paragraph 7), over the units with a radius ratio of 0.7 to 1.3. Reproduced when all three values are
    within tolerance, partially when only the median is.
- id: spontaneous-below-5
  statement: Most units (149 of 185, 80.5%) fire below 5 spikes/s spontaneously, with a median spontaneous
    rate of 2.0 spikes/s (quartiles 0.9 and 4.3).
  source: Figure 2A; Results, Spontaneous and evoked activities, paragraph 3
  quote: Most of the units (149/185, 80.5%) fired at a frequency below 5 spikes/sec during the spontaneous
    condition ... the median with interquartile ranges of spontaneous firing activity was 2.0 (0.9, 4.3)
    spikes/sec
  expected:
  - quantity: units with spontaneous rate below 5 spikes/s
    value: 80.5
    tolerance: 8.05
    unit: percent of units
  - quantity: median spontaneous rate
    value: 2.0
    tolerance: 0.2
    unit: spikes/s
  criterion: The spontaneous rate is the mean firing rate during a grey full field at mean luminance (Results,
    Spontaneous and evoked activities, paragraph 2). The paper does not say which grey period. The readings
    are (a) the 5 min grey backgrounds that begin each session of the noise movie (Methods, Stimulus
    presentation), and (b) the 1 s blank screens before and after the grating trials (Table 1).
- id: fig2a-evoked-rate
  statement: The median evoked firing rate is 7.3 spikes/s (quartiles 3.7 and 13.0), with rates up to 35
    spikes/s.
  source: Figure 2A; Results, Spontaneous and evoked activities, paragraph 3
  quote: the evoked response covered a broader range and reached as high as 35 spikes/sec ... the median with
    interquartile ranges of the evoked response was 7.3 (3.7, 13.0) spikes/sec
  expected:
  - quantity: median evoked rate
    value: 7.3
    tolerance: 0.73
    unit: spikes/s
  - quantity: largest evoked rate
    value: 35
    tolerance: 3.5
    unit: spikes/s
  criterion: Evoked activity is the maximal response to any grating stimulus (Results, Spontaneous and evoked
    activities, paragraph 2). The response is read as the mean firing rate over the trial averaged over
    repeats, as in the tuning curves (legends of Figures 3, 4 and 7), and the maximum is over all conditions
    of all four grating sets the unit was given. The spontaneous rate is not subtracted, since the paper
    compares the two. Reproduced when both values are within tolerance, partially when only the median is.
- id: evoked-above-spontaneous
  statement: The evoked rate exceeds the spontaneous rate in 183 of 185 units (98.9%).
  source: Results, Spontaneous and evoked activities, paragraph 3; Figure 2B
  quote: The evoked firing rate of the majority of units (183/185, 98.9%) was above the corresponding
    spontaneous firing rate.
  depends_on:
  - spontaneous-below-5
  - fig2a-evoked-rate
  expected:
    quantity: units with evoked rate above spontaneous rate
    value: 98.9
    tolerance: 9.89
    unit: percent of units
  criterion: Per unit, evoked and spontaneous rates as in fig2a-evoked-rate and spontaneous-below-5, under both
    readings of the spontaneous period. The count itself is reported next to the percentage, as the
    tolerance on a percentage near 100 is loose.
- id: fig2b-evoked-slope
  statement: Evoked activity is about 125% higher than spontaneous activity; the least-squares line of evoked
    on spontaneous rate is y = 2.25x (95% confidence interval 2.08 to 2.42, R2 = 0.31).
  source: Figure 2B; Results, Spontaneous and evoked activities, paragraph 3
  quote: the evoked activity was approximately 125% higher than the baseline response (y = 2.25x, with a 95%
    confidence interval of 2.08–2.42, and R 2 = 0.31)
  statistics:
  - test: least-squares best-fit line
    statistic: slope 2.25, R2 = 0.31
    ci:
      level: 0.95
      low: 2.08
      high: 2.42
    n: 185 units
  depends_on:
  - spontaneous-below-5
  - fig2a-evoked-rate
  expected:
  - quantity: slope of evoked on spontaneous rate
    value: 2.25
    tolerance: 0.17
  - quantity: R2 of the line
    value: 0.31
    tolerance: 0.031
  criterion: Least-squares line of evoked (y) on spontaneous (x) rate over units (Figure 2B legend), with no
    intercept, as the printed equation has none. How R2 is computed for such a line is not said. The
    readings are (a) one minus the residual over the total sum of squares about the mean, (b) the same about
    zero, and (c) the squared Pearson correlation. Reproduced when slope and R2 both match under a
    reading, partially when only the slope does.
- id: sf-well-fitted
  statement: 92 of 185 units have spatial frequency tuning well fitted by a difference of Gaussians (at least
    95% of the variance explained).
  source: Results, Spatial frequency tuning properties, paragraph 1
  quote: A total of 92 out of 185 units in the data set were well fitted (i.e. the fit explained at least 95%
    of the variance in the response) and were included in subsequent spatial frequency tuning analysis.
  expected:
    quantity: units well fitted
    value: 92
    tolerance: 9.2
    unit: units
  criterion: Mean firing rate per spatial frequency (Figure 3A legend) fitted with Eq. 2 by least squares;
    counted when the variance explained is at least 95%. Whether the rate is taken over the whole 7 s trial
    is not stated; the whole trial is the standard choice. Bounds on the parameters are not given; the
    count is shown with and without rc, rs, kc and ks held non-negative.
- id: sf-low-pass-half
  statement: Over half of the well-fitted neurons (47 of 92, 51.1%) are low-pass for spatial frequency, and the
    other 45 are band-pass.
  source: Results, Spatial frequency tuning properties, paragraph 3; Figure 3B legend
  quote: LGN cells typically preferred very low spatial frequencies, with over half of the neurons in the
    dataset (47/92, 51.1%) showing “low-pass” characteristics.
  depends_on:
  - sf-well-fitted
  expected:
    quantity: low-pass units among the well fitted
    value: 51.1
    tolerance: 5.11
    unit: percent of units
  criterion: The paper describes low-pass as activity that progressively decreases as spatial frequency
    increases, starting from the lowest value (Results, Spatial frequency tuning properties, paragraph 2),
    and gives no numerical rule. The readings are (a) the fitted function peaks at or below the lowest
    frequency tested, 0.02 c/deg; (b) the largest measured mean response is at 0.02 c/deg.
- id: fig3b-preferred-sf
  statement: The median preferred spatial frequency of the band-pass cells is 0.035 c/deg (quartiles 0.0307 and
    0.045).
  source: Figure 3B; Results, Spatial frequency tuning properties, paragraph 3
  quote: The median preferred spatial frequency was 0.035 (0.0307, 0.045) c/deg
  depends_on:
  - sf-low-pass-half
  expected:
    quantity: median preferred spatial frequency
    value: 0.035
    tolerance: 0.0035
    unit: c/deg
  criterion: The preferred frequency is that of the peak of the fitted function (Methods, Data analysis), over
    the band-pass cells only, since low-pass units were excluded (Results, Spatial frequency tuning
    properties, paragraph 3), under each reading of low-pass in sf-low-pass-half.
- id: fig3c-cutoff-sf
  statement: The median spatial frequency cut-off of the band-pass cells is low, 0.16 c/deg (quartiles 0.13 and
    0.25).
  source: Figure 3C; Results, Spatial frequency tuning properties, paragraph 3
  quote: The cut-off frequency, which represents the highest spatial frequency that LGN cells are capable of
    resolving, was relatively low in mice, with a median of 0.16 (0.13, 0.25) c/deg
  depends_on:
  - sf-low-pass-half
  expected:
    quantity: median cut-off spatial frequency
    value: 0.16
    tolerance: 0.016
    unit: c/deg
  criterion: The cut-off is the high spatial frequency at which the response amplitude reaches 1% of its peak
    amplitude (Methods, Data analysis; Results, Spatial frequency tuning properties, paragraph 2), on the
    fitted function, for the band-pass cells. The amplitude is open. The readings are (a) the fitted rate
    itself, for which a cell whose baseline exceeds 1% of the peak has no cut-off; (b) the fitted rate above
    the baseline b of Eq. 2. When the fitted curve dips below b, the cut-off is the first crossing above the
    peak. The number of cells with a defined cut-off is reported.
- id: tf-well-fitted
  statement: 58 units have temporal frequency tuning well fitted by the two-half-Gaussian function and enter
    the temporal frequency analysis.
  source: Results, Temporal frequency tuning properties, paragraph 1
  quote: 58 units were included in the analysis using the same criterion as with spatial frequency analysis.
  expected:
    quantity: units included
    value: 58
    tolerance: 5.8
    unit: units
  criterion: Mean firing rate per temporal frequency (Figure 4A legend) fitted with Eqs. 3 and 4 by least
    squares, counted when at least 95% of the variance is explained. How many units were given the temporal
    frequency set is not reported. Whether s is one value for both halves is read from the equations, which
    print a single s. Whether the peak p was held inside the tested range is not given; both are shown.
- id: tf-tuning-types
  statement: Most temporal frequency tuning is band-pass (49 of 58, 84.5%), with a few low-pass (4, 6.9%) and
    high-pass (5, 8.6%) cells.
  source: Results, Temporal frequency tuning properties, paragraphs 3 and 4; Figures 4 and 5
  quote: For the majority of the units revealing band-pass response (49/58, 84.5%) ... Among the 58 units
    included for temporal frequency tuning analysis, four cells (6.9%) showed low-pass filtering
    characteristics ( Fig 5A ), while five cells (8.6%) showed high-pass filtering characteristics
  depends_on:
  - tf-well-fitted
  expected:
  - quantity: band-pass units
    value: 84.5
    tolerance: 8.45
    unit: percent of units
  - quantity: low-pass units
    value: 4
    tolerance: 0.4
    unit: units
  - quantity: high-pass units
    value: 5
    tolerance: 0.5
    unit: units
  criterion: The types are defined with respect to the band presented, 0.3 to 9.6 Hz (Results, paragraph 4;
    Discussion, Temporal frequency tuning), with no numerical rule. The readings are (a) low-pass when the
    fitted peak is at or below the lowest frequency tested and high-pass when it is at or above the highest;
    (b) low-pass when the fitted response has a high50 but does not fall to 50% of its maximum on the low
    side within the band, and high-pass when it has a low50 but no high50 within the band, as the paper
    reports only a high50 for low-pass and only a low50 for high-pass cells. Both amplitude readings of the
    50% point apply to (b). Reproduced when all three match under a reading; partially when band-pass is
    within tolerance and both other types occur. The Discussion prints 4 of 57 for the low-pass cells.
- id: fig4-bandpass-cutoffs
  statement: In band-pass cells the median high50 is 6.0 Hz (quartiles 5.3 and 7.0), the median low50 1.40 Hz
    (1.07 and 1.60) and the median bandwidth 4.70 Hz (4.07 and 5.60).
  source: Figure 4B, 4C and 4D; Results, Temporal frequency tuning properties, paragraph 3
  quote: The median of high 50 and low 50 were 6.0 (5.3, 7.0) Hz and 1.40 (1.07, 1.60) Hz ( Fig 4B and 4C ).
    The tuning bandwidth was calculated from the difference between high 50 and low 50 of each unit, and the
    median bandwidth of the population 4.70 (4.07, 5.60) Hz
  depends_on:
  - tf-tuning-types
  expected:
  - quantity: median high50
    value: 6.0
    tolerance: 0.6
    unit: Hz
  - quantity: median low50
    value: 1.4
    tolerance: 0.14
    unit: Hz
  - quantity: median bandwidth
    value: 4.7
    tolerance: 0.47
    unit: Hz
  criterion: low50 and high50 are the temporal frequencies at which the fitted response amplitude reaches 50%
    of its maximum before and after the peak, and bandwidth is their difference (Methods, Data analysis),
    over the band-pass cells. The amplitude readings are (a) the fitted rate itself and (b) the fitted rate
    above the baseline of that side, b1 or b2. Reproduced when all three are within tolerance under one
    reading, partially when one or two are.
- id: fig4e-preferred-tf
  statement: Band-pass cells prefer temporal frequencies of 2.0 to 5.5 Hz, with a median of 3.2 Hz (quartiles
    2.9 and 3.6).
  source: Figure 4E; Results, Temporal frequency tuning properties, paragraph 3
  quote: The preferred temporal frequency of band-pass filtering cells was in the range of 2.0–5.5 Hz, with
    median 3.2 (2.9, 3.6) Hz.
  depends_on:
  - tf-tuning-types
  expected:
    quantity: median preferred temporal frequency
    value: 3.2
    tolerance: 0.32
    unit: Hz
  criterion: The preferred frequency is the peak p of the fitted function (Methods, Eqs. 3 and 4) for the
    band-pass cells. Reproduced when the median is within tolerance and every cell lies between 1.8 and 6.05
    Hz (the range widened by 10% of each bound); partially when only the median holds.
- id: fig5-low-high-pass-values
  statement: The four low-pass cells have high50 values of 1.1, 6.2, 6.2 and 6.8 Hz, and the five high-pass
    cells low50 values of 4.1, 2.3, 5.4, 1.7 and 1.4 Hz.
  source: Figure 5A and 5B insets; Results, Temporal frequency tuning properties, paragraph 4
  quote: The high 50 values for the four low-pass units were 1.1 Hz, 6.2 Hz, 6.2 Hz, and 6.8 (inset panel in Fig
    5A ), whereas the low 50 values of the five high-pass responsive cells were 4.1 Hz, 2.3 Hz, 5.4 Hz, 1.7
    Hz, 1.4 Hz
  depends_on:
  - tf-tuning-types
  criterion: Cells and 50% points as in tf-tuning-types and fig4-bandpass-cutoffs, under the same readings. The
    values found are sorted and paired with the printed ones, sorted. Reproduced when the numbers of cells
    match and every value is within 10% of its pair, partially when at least half of the nine printed values
    have a pair within 10%.
- id: fig6c-mostly-linear
  statement: Most cells respond linearly (F1/F0 above 1), 88 of 92 (95.6%), and four are non-linear.
  source: Figure 6C; Results, Linearity, paragraph 2
  quote: Overall, the majority of cells displayed linear response characteristics (88/92, 95.6%), as might be
    expected.
  depends_on:
  - sf-well-fitted
  expected:
    quantity: linear units
    value: 95.6
    tolerance: 9.56
    unit: percent of units
  criterion: From the responses to the spatial frequency set, spontaneous activity is subtracted, a discrete
    Fourier transform is taken, and F1/F0 is the response at the drift frequency (1 Hz) over the mean
    response, at the tested spatial frequency closest to the unit's preferred one; linear means F1/F0 above
    1 (Methods, Data analysis). The units are the 92 well fitted, as the denominator shows. Open details.
    F1 can be (a) the amplitude of the 1 Hz sinusoid, twice the modulus of the Fourier coefficient, or (b)
    the modulus itself, half of (a). A unit whose mean response is at or below the spontaneous rate has F0
    at or below zero; the readings are the absolute value of the ratio, which the logarithmic axis of Figure
    6C suggests, or leaving such units out. The spontaneous period has the two readings of
    spontaneous-below-5. The bin of the response histogram is not given; 50 ms or finer is a standard
    choice. The number of non-linear units (4 in the paper) is reported.
- id: table2-linearity-index
  statement: The median F1/F0 is 13.66 (quartiles 5.71 and 34.6) over all cells and 45.6 (9.36 and 87.7) over
    the direction or orientation selective cells, which are thus more linear than the general population.
  source: Table 2, Linearity row; Discussion, Direction/Orientation selectivity, paragraph 1
  quote: the cells that we describe are not only highly linear, but have a larger F1/F0 ratio than our general
    population
  depends_on:
  - fig6c-mostly-linear
  - fig8-selective-cells
  expected:
  - quantity: median F1/F0, all cells
    value: 13.66
    tolerance: 1.366
  - quantity: median F1/F0, DS/OS cells
    value: 45.6
    tolerance: 4.56
  criterion: F1/F0 as in fig6c-mostly-linear, under the same readings. The paper reports no test of the
    difference. Reproduced when both medians are within tolerance under a reading, partially when the DS/OS
    median is only higher than the median of all cells. Whether the nine DS/OS cells were all among the 92
    well-fitted units is not said; the readings are (a) those among the 92 and (b) all nine.
- id: dsos-linear
  statement: 8 of the 9 direction or orientation selective cells respond linearly.
  source: Discussion, Convergence, paragraph 2
  quote: In our dataset 8 out of 9 DS/OS cells responded in a linear manner
  depends_on:
  - fig6c-mostly-linear
  - fig8-selective-cells
  expected:
    quantity: linear DS/OS cells
    value: 8
    tolerance: 0.8
    unit: cells
  criterion: DS/OS cells of fig8-selective-cells with F1/F0 above 1, computed for all nine as in
    fig6c-mostly-linear and under the same readings.
- id: contrast-well-fitted
  statement: 131 of 185 units were characterised for contrast tuning, and the hyperbolic function explains at
    least 95% of the variance in 128 of them.
  source: Results, Contrast sensitivity, paragraph 1
  quote: Out of 185 units, 131 were characterized for contrast tuning. ... After curve fitting (see Materials
    and Methods ), 128 units were kept for further analysis. For these units, the fitted model explained at
    least 95% of the data variance.
  expected:
  - quantity: units characterised
    value: 131
    tolerance: 13.1
    unit: units
  - quantity: units well fitted
    value: 128
    tolerance: 12.8
    unit: units
  criterion: Mean firing rate per contrast (Figure 7 legend) fitted with Eq. 5 by least squares, counted when
    at least 95% of the variance is explained. Bounds on the parameters are not given; the count is shown
    with and without h, n and Rmax held positive.
- id: fig7ad-contrast-response-types
  statement: Contrast responses fall into four types, with early saturation at low threshold (11 of 128),
    sigmoid (9), nearly linear without saturation (50), and a rise only at higher contrast (58).
  source: Figure 7A to 7D; Results, Contrast sensitivity, paragraph 2
  quote: Some cells (11/128) showed low thresholds of contrast sensitivity ... Some cells (9/128) displayed a
    sigmoidal response curve ... some cells (50/128) responded linearly and did not saturate even at the
    highest contrast ( Fig 7C ). A further group (58/128) displayed an increased response to gratings of
    higher contrasts, while not responding to changes in contrast in the lower range
  depends_on:
  - contrast-well-fitted
  expected:
  - quantity: low threshold, early saturation
    value: 11
    tolerance: 1.1
    unit: cells
  - quantity: sigmoid
    value: 9
    tolerance: 0.9
    unit: cells
  - quantity: linear, no saturation
    value: 50
    tolerance: 5
    unit: cells
  - quantity: rise only at higher contrast
    value: 58
    tolerance: 5.8
    unit: cells
  criterion: The paper describes the types in words and gives no rule or threshold, in the Methods or the
    legend, so no reading of the text fixes the counts. They can be judged only if the dataset or its code
    holds the classification or its rule. Otherwise the claim is blocked as methods_underspecified, and the
    spread of the fitted exponent n and half-saturation h is shown for information.
- id: contrast-all-increase
  statement: All cells increase their firing rate with increasing contrast, and none is suppressed by contrast.
  source: Discussion, Contrast tuning, paragraph 1; Discussion, ON/OFF centre-surround receptive fields,
    paragraph 2
  quote: Although contrast-tuning curves varied across cells, all cells showed increasing firing rates to
    increasing contrast.
  depends_on:
  - contrast-well-fitted
  criterion: The paper names no test. Eq. 5 is monotonic in contrast, so the direction of the fitted curve
    decides, with an increase when the fitted Rmax exceeds the baseline b (n positive). Reproduced when all of
    the well-fitted units increase; not reproduced when any decreases, with the number given. The same
    comparison of the mean rate at 0.98 and at 0.10 contrast is shown as a variant.
- id: fig7e-contrast-gain
  statement: The mean contrast gain is 0.98 +/- 0.04 spikes/s (SEM), ranging from 0.15 to 1.78, about twice the
    value of an earlier study.
  source: Figure 7E; Results, Contrast sensitivity, paragraph 3
  quote: The distribution of contrast gain fell in the range from 0.15 to 1.78 spikes/sec, with mean ± SEM being
    0.98 ± 0.04 spikes/sec
  depends_on:
  - contrast-well-fitted
  expected:
    quantity: mean contrast gain
    value: 0.98
    tolerance: 0.04
    unit: spikes/s
  criterion: Contrast gain is the slope of the tangent to the fitted curve where the response amplitude is 20%
    of its value at full contrast (Methods, Data analysis), over the 128 fitted units. Full contrast is 1.0
    (Results, Contrast sensitivity, paragraph 3). Two details are open. The amplitude is (a) the fitted rate
    itself or (b) the rate above b. The gain is printed in spikes/s with no contrast unit; the readings are
    a slope per unit contrast (0 to 1) and a slope per percent contrast. The comparison with 0.47 of the
    earlier study (reference 8) is the paper's reading of the literature and is not tested. The range is
    reported next to the mean.
- id: fig7f-c50
  statement: C50 is spread widely, from 0.10 to 0.98, with a mean of 0.51 +/- 0.02 (SEM).
  source: Figure 7F; Results, Contrast sensitivity, paragraph 3
  quote: spread widely within the range from 0.10 to 0.98, with mean ± SEM at 0.51 ± 0.02
  depends_on:
  - contrast-well-fitted
  expected:
    quantity: mean C50
    value: 0.51
    tolerance: 0.02
    unit: contrast (0 to 1)
  criterion: C50 is the contrast at which the response amplitude falls to 50% of its value at full contrast,
    1.0 (Methods, Data analysis; Results, Contrast sensitivity, paragraph 3), on the fitted curve of the 128
    units; it is not the parameter h, which is shown as a variant. The amplitude is (a) the fitted rate
    itself or (b) the rate above b. The Figure 7F legend prints the mean as 0.50 +/- 0.02, inside the
    tolerance. The range is reported next to the mean.
- id: fig8-selective-cells
  statement: A small proportion of cells are selective, 7 of 129 for direction (DSI above 0.33) and 2 of 129
    for orientation (OSI above 0.6), together 7.0%.
  source: Figure 8C and 8D; Results, Direction/orientation selectivity, paragraph 2; Table 2
  quote: There were, however, 7 cells categorized as DS cells (DSI above 0.33, red dash line in Fig 8C ) and 2
    cells categorized as OS cells (OSI above 0.6, red dash line in Fig 8D ).
  expected:
  - quantity: direction selective cells
    value: 7
    tolerance: 0.7
    unit: cells
  - quantity: orientation selective cells
    value: 2
    tolerance: 0.2
    unit: cells
  criterion: Spontaneous activity is subtracted from the responses to the eight directions, and DSI and OSI are
    the absolute values of Eq. 6 (Methods, Data analysis). F is read as the mean firing rate over the trial.
    A direction whose response falls below the spontaneous rate is open; the readings are (a) keep the
    negative value and (b) set it to zero. The spontaneous period has the two readings of
    spontaneous-below-5. A cell above both thresholds would count twice; the paper's total of 9 has none, and
    any such cell is reported. Reproduced when both counts match under a reading; partially when the cells
    above either threshold are 7.0% of the units within 10% but the two counts are not matched.
- id: fig8cd-median-indices
  statement: Most cells are not direction or orientation selective; the median DSI is 0.0717 (quartiles 0.0380
    and 0.1261) and the median OSI 0.1332 (0.0824 and 0.2060).
  source: Figure 8C and 8D; Results, Direction/orientation selectivity, paragraph 2
  quote: The median DSI was 0.0717 (0.0380, 0.1261) and OSI 0.1332 (0.0824, 0.2060). As previously reported, most
    cells are not direction or orientation selective.
  expected:
  - quantity: median DSI
    value: 0.0717
    tolerance: 0.00717
  - quantity: median OSI
    value: 0.1332
    tolerance: 0.01332
  criterion: DSI and OSI as in fig8-selective-cells, over the 129 cells given the direction set, under the same
    readings. Partially reproduced when one of the two medians is within tolerance.
- id: dsos-noncircular
  statement: 3 of the 9 direction or orientation selective cells have non-circular receptive fields.
  source: Discussion, Convergence, paragraph 1
  quote: Of the nine DS/OS cells characterized in this study, 33% (3 of 9) of them displayed non-circular
    receptive fields (receptive field size ratio was out of the range from 0.7 to 1.3).
  depends_on:
  - fig1e-circular-fields
  - fig8-selective-cells
  expected:
    quantity: DS/OS cells with non-circular receptive fields
    value: 3
    tolerance: 0.3
    unit: cells
- id: fig9c-mostly-transient
  statement: Most cells respond transiently to full-field flicker, 121 of 127 (95.3%) with a transient/sustained
    index above 1.
  source: Figure 9C; Results, Transient/sustained responses, paragraph 3
  quote: The majority of the cells in our dataset (121 out of 127, 95.3%) responded transiently.
  expected:
    quantity: transient units
    value: 95.3
    tolerance: 9.53
    unit: percent of units
  criterion: The index is the average firing rate in the first 50 ms of the response over the average rate in
    the rest of it, transient above 1 (Methods, Data analysis). The Discussion (Transient/Sustained
    responses) puts the window at the first 50 ms after response onset against the rest of the 600 ms
    stimulus. Two details are open. The window starts at (a) the stimulus onset or (b) the onset of the
    response, for which no detection rule is given; the first 50 ms bin of the histogram (the bin of Figure
    9A) with the largest rise after stimulus onset is a standard choice. The stimulus is (i) the one of
    white and black that drives the unit more, or matches its ON or OFF sign, or (ii) both pooled. No
    subtraction of the spontaneous rate is mentioned, so none is made. The number of sustained units (6 in
    the paper) is reported.
- id: fig10a-on-higher-gain
  statement: ON-centre cells have a higher contrast gain than OFF-centre cells (1.10 +/- 0.05 against 0.87 +/-
    0.06 spikes/s, P < 0.01).
  source: Figure 10A; Results, Parallel projections of ON- and OFF- centre cells, paragraph 2
  quote: compared to OFF-centre cells, ON-centre cells showed significantly higher contrast gain
  statistics:
  - test: unpaired t-test, two-tailed
    p: 0.01
    p_relation: "<"
    n: the ON and OFF cells among 128 fitted units; the split is not given
  depends_on:
  - fig7e-contrast-gain
  - on-off-proportions
  expected:
  - quantity: mean contrast gain, ON
    value: 1.1
    tolerance: 0.05
    unit: spikes/s
  - quantity: mean contrast gain, OFF
    value: 0.87
    tolerance: 0.06
    unit: spikes/s
  criterion: Contrast gain as in fig7e-contrast-gain, under the same readings, compared between ON and OFF cells
    with a two-tailed unpaired t-test (Figure 10A legend; Methods, Statistics). Reproduced when both means
    are within tolerance and ON is higher with p < 0.05, the paper's level; partially when only the
    difference holds. Whether p is also below the printed 0.01 is reported.
- id: fig10b-on-lower-c50
  statement: ON-centre cells have a lower C50 than OFF-centre cells (0.47 +/- 0.03 against 0.56 +/- 0.03, P <
    0.05).
  source: Figure 10B; Results, Parallel projections of ON- and OFF- centre cells, paragraph 2
  quote: ON-centre cells show significantly lower mean C 50 values than OFF-centre cells ( t -test, P <0.05).
  statistics:
  - test: unpaired t-test, two-tailed
    p: 0.05
    p_relation: "<"
    n: the ON and OFF cells among 128 fitted units; the split is not given
  depends_on:
  - fig7f-c50
  - on-off-proportions
  expected:
  - quantity: mean C50, ON
    value: 0.47
    tolerance: 0.03
    unit: contrast (0 to 1)
  - quantity: mean C50, OFF
    value: 0.56
    tolerance: 0.03
    unit: contrast (0 to 1)
  criterion: C50 as in fig7f-c50, under the same readings, compared with a two-tailed unpaired t-test (Figure
    10B legend; Methods, Statistics). Reproduced when both means are within tolerance and ON is lower with p <
    0.05; partially when only the difference holds.
- id: fig10c-on-lower-preferred-tf
  statement: ON-centre cells prefer lower temporal frequencies than OFF-centre cells (3.1 +/- 0.1 against 3.6
    +/- 0.2 Hz, P < 0.01).
  source: Figure 10C; Results, Parallel projections of ON- and OFF- centre cells, paragraph 3
  quote: ON-centre cells show significantly lower mean preferred temporal frequencies than OFF-centre cells ( t
    -test, P <0.01).
  statistics:
  - test: unpaired t-test, two-tailed
    p: 0.01
    p_relation: "<"
    n: not given; at most the 58 units of the temporal frequency analysis
  depends_on:
  - fig4e-preferred-tf
  - on-off-proportions
  expected:
  - quantity: mean preferred temporal frequency, ON
    value: 3.1
    tolerance: 0.1
    unit: Hz
  - quantity: mean preferred temporal frequency, OFF
    value: 3.6
    tolerance: 0.2
    unit: Hz
  criterion: Preferred frequency as in fig4e-preferred-tf, compared with a two-tailed unpaired t-test (Figure
    10C legend; Methods, Statistics). The paper does not say which units enter Figure 10C to 10F. The
    readings are (a) the 49 band-pass units, the only ones for which all four measures are reported, and (b)
    all 58 fitted units for which the measure is defined. Reproduced when both means are within tolerance and
    ON is lower with p < 0.05; partially when only the difference holds. Whether p is also below the printed
    0.01 is reported.
- id: fig10d-on-narrower-bandwidth
  statement: ON-centre cells have a narrower temporal frequency bandwidth than OFF-centre cells (4.9 +/- 0.3
    against 6.5 +/- 0.3 Hz, P < 0.001).
  source: Figure 10D; Results, Parallel projections of ON- and OFF- centre cells, paragraph 3
  quote: ON-centre cells have significantly lower mean temporal frequency bandwidths than OFF-centre cells ( t
    -test, P <0.001).
  statistics:
  - test: unpaired t-test, two-tailed
    p: 0.001
    p_relation: "<"
    n: not given; at most the 58 units of the temporal frequency analysis
  depends_on:
  - fig4-bandpass-cutoffs
  - on-off-proportions
  expected:
  - quantity: mean bandwidth, ON
    value: 4.9
    tolerance: 0.3
    unit: Hz
  - quantity: mean bandwidth, OFF
    value: 6.5
    tolerance: 0.3
    unit: Hz
  criterion: Bandwidth as in fig4-bandpass-cutoffs, with its amplitude readings, and units as in the two readings
    of fig10c-on-lower-preferred-tf; two-tailed unpaired t-test (Figure 10D legend; Methods, Statistics).
    Reproduced when both means are within tolerance and ON is lower with p < 0.05; partially when only the
    difference holds. Whether p is also below the printed 0.001 is reported.
- id: fig10e-high50-comparable
  statement: The high50 of ON-centre and OFF-centre cells is comparable (7.2 +/- 0.4 against 7.6 +/- 0.3 Hz, P >
    0.1).
  source: Figure 10E; Results, Parallel projections of ON- and OFF- centre cells, paragraph 3
  quote: Mean temporal frequency high 50 values are comparable between ON- and OFF-centre cells ( t -test, P
    >0.1).
  statistics:
  - test: unpaired t-test, two-tailed
    p: 0.1
    p_relation: ">"
    n: not given; at most the 58 units of the temporal frequency analysis
  depends_on:
  - fig4-bandpass-cutoffs
  - on-off-proportions
  criterion: A claim of absence, judged on the paper's test, a two-tailed unpaired t-test at 0.05 (Figure 10E
    legend; Methods, Statistics) on high50 as in fig4-bandpass-cutoffs. Reproduced when p is at or above
    0.05, not reproduced when it is below. The units and amplitude follow the reading that best matches the
    printed means of Figure 10C, 10D and 10F, chosen before this test is read, and the other readings are
    shown. The two means are given next to the printed 7.2 and 7.6 Hz, with the size of the difference.
- id: fig10f-on-higher-low50
  statement: ON-centre cells have a higher low50 than OFF-centre cells (1.0 +/- 0.1 against 0.6 +/- 0.1 Hz, P <
    0.01).
  source: Figure 10F; Results, Parallel projections of ON- and OFF- centre cells, paragraph 3
  quote: ON-centre cells have significantly higher mean temporal frequency low 50 values than OFF-centre cells (
    t -test, P <0.01).
  statistics:
  - test: unpaired t-test, two-tailed
    p: 0.01
    p_relation: "<"
    n: not given; at most the 58 units of the temporal frequency analysis
  depends_on:
  - fig4-bandpass-cutoffs
  - on-off-proportions
  expected:
  - quantity: mean low50, ON
    value: 1.0
    tolerance: 0.1
    unit: Hz
  - quantity: mean low50, OFF
    value: 0.6
    tolerance: 0.1
    unit: Hz
  criterion: low50 as in fig4-bandpass-cutoffs, with its amplitude readings, and units as in the two readings of
    fig10c-on-lower-preferred-tf; two-tailed unpaired t-test (Figure 10F legend; Methods, Statistics). Both
    printed means are below the 1.40 Hz median of the band-pass cells (Figure 4C), which bears on the choice
    of units. Reproduced when both means are within tolerance and ON is higher with p < 0.05; partially when
    only the difference holds. Whether p is also below the printed 0.01 is reported.
- id: on-off-overlap-size-rates
  statement: ON and OFF cells overlap considerably in receptive field size and in spontaneous and evoked
    activity.
  source: Results, Parallel projections of ON- and OFF- centre cells, paragraph 1
  quote: ON- and OFF-cells overlapped considerably in receptive field sizes, spontaneous and evoked activities.
  depends_on:
  - on-off-proportions
  - rf-radius
  - spontaneous-below-5
  - fig2a-evoked-rate
  criterion: A claim of absence of a difference, for which the paper prints no test. The Methods (Statistics)
    fix the one for two groups at 0.05, two-tailed, an unpaired t-test when both groups pass the
    D'Agostino-Pearson normality test and a Mann-Whitney-Wilcoxon test otherwise. It is applied to receptive
    field radius (circular units), spontaneous rate and evoked rate. Reproduced when none of the three
    differs, partially when one does, not reproduced when two or three do. No correction is mentioned, so
    none is applied. The medians and quartiles of each group are given.
- id: on-off-other-properties-comparable
  statement: ON and OFF cells are comparable in spatial frequency tuning, direction and orientation selectivity,
    transient or sustained response, and linearity.
  source: Results, Parallel projections of ON- and OFF- centre cells, paragraph 4
  quote: ON- and OFF-centre cells were comparable in other response parameters characterized in this study,
    including spatial frequency tuning, direction/orientation selectivity, transient/sustained response and
    response linearity.
  depends_on:
  - on-off-proportions
  - fig3b-preferred-sf
  - fig3c-cutoff-sf
  - fig8cd-median-indices
  - fig9c-mostly-transient
  - fig6c-mostly-linear
  criterion: A claim of absence of a difference, for which the paper prints no test. The two-group test of the
    Methods (Statistics) is used as in on-off-overlap-size-rates, on six measures, namely preferred and cut-off
    spatial frequency, DSI, OSI, the transient/sustained index and F1/F0. Reproduced when none differs at
    0.05, partially when one or two do, not reproduced when three or more do. No correction is mentioned,
    so none is applied. The medians and quartiles of each group are given.
- id: fig11-3d-model
  statement: A 3D model of the mouse LGN was reconstructed from 280 of 290 coronal sections of 5 um from one
    brain stained with Sudan Blue II.
  source: Results, Histological reconstruction of mouse LGN in 3D and cell location mapping, paragraphs 2 and 3;
    Figure 11A to 11C
  quote: In total, 290 coronal sections were obtained from one mouse brain spanning the entire LGN. Among them,
    280 sections were included for reconstruction.
  criterion: Needs the image stack or the segmented volume. Reproduced when the deposited volume or stack holds
    280 sections at 5 um and divides evenly into three parts along the anterior-posterior axis (Methods, 3D
    histological reconstruction of the LGN).
- id: fig11fg-cell-regions
  statement: Most recorded units lie in the middle LGN, with 41 anterior, 129 middle and 15 posterior.
  source: Figure 11F and 11G; Results, Histological reconstruction of mouse LGN in 3D and cell location mapping,
    paragraph 6
  quote: with 41, 129 and 15 units categorized as locating within the anterior, middle and posterior LGN
    respectively
  expected:
  - quantity: anterior units
    value: 41
    tolerance: 4.1
    unit: units
  - quantity: middle units
    value: 129
    tolerance: 12.9
    unit: units
  - quantity: posterior units
    value: 15
    tolerance: 1.5
    unit: units
  criterion: The region of a unit is the third of the LGN volume, divided evenly along the anterior-posterior
    axis, in which it lies (Methods, 3D histological reconstruction of the LGN), from the unit's stored region
    or its stored coordinates.
- id: fig11h-on-off-regions
  statement: ON and OFF cells are both found in all three regions of the LGN (14, 72 and 4 ON and 27, 57 and 11
    OFF cells in the anterior, middle and posterior LGN), which the paper reads as an even distribution.
  source: Figure 11H, left panel; Results, Histological reconstruction of mouse LGN in 3D and cell location
    mapping, paragraph 7; Discussion, Neuronal localization and non-overlapping pathways in mouse LGN,
    paragraph 5
  quote: we found 14, 72 and 4 ON-cells, and 27, 57 and 11 OFF-cells in the anterior, middle and posterior LGN in
    that order
  depends_on:
  - on-off-proportions
  - fig11fg-cell-regions
  expected:
  - quantity: ON cells, anterior
    value: 14
    tolerance: 1.4
    unit: cells
  - quantity: ON cells, middle
    value: 72
    tolerance: 7.2
    unit: cells
  - quantity: ON cells, posterior
    value: 4
    tolerance: 0.4
    unit: cells
  - quantity: OFF cells, anterior
    value: 27
    tolerance: 2.7
    unit: cells
  - quantity: OFF cells, middle
    value: 57
    tolerance: 5.7
    unit: cells
  - quantity: OFF cells, posterior
    value: 11
    tolerance: 1.1
    unit: cells
  criterion: Judged on the six counts. The paper calls the two types evenly distributed without a test, so that
    reading is not part of the outcome; a chi-square test of type by region is shown as a variant that the
    paper did not make. Partially reproduced when both types occur in every region but a count is outside
    tolerance.
- id: fig11h-dsos-regions
  statement: Of the nine direction or orientation selective cells, 8 are in the middle LGN and 1 in the posterior
    LGN.
  source: Figure 11H, middle panel; Results, Histological reconstruction of mouse LGN in 3D and cell location
    mapping, paragraph 7
  quote: We only found 8 DS/OS cells in the middle LGN and only one in the posterior LGN
  depends_on:
  - fig8-selective-cells
  - fig11fg-cell-regions
  expected:
  - quantity: DS/OS cells, middle
    value: 8
    tolerance: 0.8
    unit: cells
  - quantity: DS/OS cells, posterior
    value: 1
    tolerance: 0.1
    unit: cells
- id: fig11h-nonlinear-regions
  statement: Non-linear cells show no clear spatial segregation, with 1 in the anterior and 6 in the middle LGN.
  source: Figure 11H, right panel; Results, Histological reconstruction of mouse LGN in 3D and cell location
    mapping, paragraph 7; Discussion, Neuronal localization and non-overlapping pathways in mouse LGN,
    paragraph 5
  quote: only one cell showing non-linear characteristics was seen in the anterior LGN while 6 cells from the
    middle LGN had such property
  depends_on:
  - fig6c-mostly-linear
  - fig11fg-cell-regions
  expected:
  - quantity: non-linear cells, anterior
    value: 1
    tolerance: 0.1
    unit: cells
  - quantity: non-linear cells, middle
    value: 6
    tolerance: 0.6
    unit: cells
  criterion: These 7 cells do not agree with the 4 non-linear cells of Figure 6C, and the paper does not explain
    it. The readings are (a) the non-linear cells among the 92 units well fitted for spatial frequency, and
    (b) those among all units given the spatial frequency set, using for a unit without a good fit the
    tested frequency with the largest response. F1/F0 is computed under the readings of fig6c-mostly-linear.
    Reproduced when both counts match under a reading. The absence of segregation has no test in the paper
    and is not part of the outcome.
E
python tools/claims_check.py claims/tang-2016.yaml paper/10.1371-journal.pone.0146017.txt
grep -niE "—|\brather\b" claims/tang-2016.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/tang-2016.yaml'))['claims'];ids=[x['id'] for x in c]
print(len(ids),len(set(ids)),[d for x in c for d in x.get('depends_on',[]) if d not in ids])
for k in('quote','statistics','criterion','expected'):print(k,sum(k in x for x in c))
print([x['id'] for x in c if not('expected' in x or 'criterion' in x)])
E
grep -n "authors\|Tang" $TMPDIR/art/a46d9a.xml | head -5; grep -A1 "<surname>" $TMPDIR/art/a46d9a.xml | head -12; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/tang-2016.yaml` is written with 43 claims, and the quote checker reports 0 problems. I did not commit anything.

**Text read:** the version of record (PMC4712148), full text with Methods and tables. The article lists no supplement. The stored text drops the equation for the direction and orientation indices and garbles the others. I read all six from the publisher's XML of the same version, and the file's opening comment says so. I opened no figure images, as no PDF was supplied.

**Code:** the paper links none. The archive's description mentions sample MATLAB code, but it is one of the dataset's files, so I did not open it. It may settle some of the open details below.

**Counts:** all 43 claims have quotes, 7 have statistics, 41 have criteria and 36 have expected values. The two without a criterion are settled by their expected counts.

**Open details and the readings named**

| Detail | Readings |
|---|---|
| Response amplitude at 1%, 20% or 50% of peak | fitted rate itself; rate above the fit's baseline |
| Spontaneous period | 5 min grey before the noise movie; 1 s blanks around grating trials |
| Low-pass, spatial frequency | fitted peak at or below the lowest frequency tested; largest measured response there |
| Low-pass and high-pass, temporal frequency | fitted peak at the edge of the tested band; no 50% point on that side |
| Contrast gain scale | slope per unit contrast; slope per percent contrast |
| F1 in F1/F0 | sinusoid amplitude; modulus of the Fourier coefficient (half of that) |
| F0 at or below zero | absolute value of the ratio; unit left out |
| Rates below spontaneous in the direction indices | kept negative; set to zero |
| Units in Figure 10C to 10F | 49 band-pass; all 58 fitted |
| Transient index | window from stimulus onset or response onset; preferred flicker polarity or both pooled |
| R2 of the evoked against spontaneous line | about the mean; about zero; squared correlation |
| DS/OS cells in the Table 2 linearity median | those among the 92 fitted units; all nine |

**Missing from the paper**
- **Contrast types (Figure 7A to 7D):** no rule defines the four types. That claim is blocked as `methods_underspecified` unless the dataset or its code supplies one.
- **Undriven units:** no test is given for the 4 units that did not respond to gratings.
- **ON and OFF comparisons:** the Figure 10 group sizes are not given. The "comparable" properties have no printed test, so the general rule in the Methods is used.
- **Fits:** no parameter bounds or starting values are given.

**Where the paper disagrees with itself**
- Non-linear cells number 4 in Figure 6C but 7 in the text on Figure 11H.
- Mean C50 is 0.51 in the Results and 0.50 in the Figure 7F legend.
- Low-pass cells are 4 of 58 in the Results and 4 of 57 in the Discussion.
- Two units have evoked rates at or below spontaneous in the Results, while the Discussion places the 4 undriven units there.

## End of run

14 turns, 4 minutes, $1.40 at API prices, result: success.
