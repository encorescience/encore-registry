# day-2011 · claims · run 51167955550

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls; ls -la paper claims; wc paper/*.txt; cat docs/protocol.md; cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Grep**

```json
{
 "pattern": "^#+ ",
 "path": "docs/protocol.md",
 "output_mode": "content"
}
```

```
1:# Protocol for an attempt
43:## Reader
45:### 1. Get the paper
59:### 2. Read the paper's code
69:### 3. Write the claims file
165:### 4. Data from outside the paper's own recordings
173:### 5. Check
186:### 6. Answer questions
199:## Author
215:### 1. Establish what can be tested
374:### 2. Check the data against its description
398:### 3. Write the entry
483:### 4. Lock, check and run
503:### 5. Record the attempt
639:### 6. Hand over for verification
677:## Repeat attempts
743:## Local and remote datasets
766:## Verifier
770:### Round 1: without the author's conclusions
795:### Round 2: with the author's conclusions
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; wc docs/protocol.md claims/fouke-2025.yaml tools/claims_check.py; ls claims | grep -i day; ls schemas; head -30 paper/*.txt | cut -c1-600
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

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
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

**Agent calls Read**

```json
{
 "file_path": "paper/10.1152-jn.00468.2011.txt"
}
```

**Agent calls Read**

```json
{
 "file_path": "schemas/claims.schema.json"
}
```

Result: not kept, because it reads the paper's text.

```
1	{
2	  "$schema": "https://json-schema.org/draft/2020-12/schema",
3	  "title": "Claims proposed for one target (a dataset and one of its papers)",
4	  "description": "Draft. To be revised after the pilot.",
5	  "type": "object",
6	  "additionalProperties": false,
7	  "required": [
8	    "schema_version",
9	    "paper",
10	    "claims"
11	  ],
12	  "properties": {
13	    "schema_version": {
14	      "const": 2
15	    },
16	    "dataset": {
17	      "description": "Before the cutover to paper-first records, the dataset a per-dataset claims file was read for. A paper's own claims file (claims/<paper>.yaml) leaves it out.",
18	      "type": "object",
19	      "additionalProperties": false,
20	      "required": [
[... 334 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1152-jn.00468.2011.pdf",
 "pages": "3-9"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/am-1.data-description.txt",
 "limit": 330
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -60 claims/asari-2009.yaml; cat papers/datasets/day-2011.yaml; ls claims | xargs -I{} sh -c 'grep -L "^dataset:" claims/{}' | wc -l; python tools/claims_check.py claims/asari-2009.yaml paper/10.1152-jn.00468.2011.txt | tail -1
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "import fitz; print(fitz.__doc__)"; python -c "import pypdfium2"; python -c "import PIL, numpy; print('pil')"; which mutool gs convert magick; echo $TMPDIR; tail -n +330 paper/am-1.data-description.txt | tr '\n' ' ' | tail -c 6500
```

Result: not kept, because it reads the paper's text.

**Agent**

The text is complete, but its symbols are garbled ("�5 ms", "�0.1"), and no PDF renderer is installed here. I'll try putting one in a temporary directory so I can check those signs and Figure 9.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/pylib $TMPDIR/pages && pip install -q --target $TMPDIR/pylib pymupdf 2>&1 | tail -3; cat > $TMPDIR/render.py <<'E'
import sys
sys.path.insert(0, sys.argv[1])
import fitz
d=fitz.open(sys.argv[2])
for i in range(1,9):
    d[i].get_pixmap(dpi=130).save(f"{sys.argv[3]}/p{i+1}.png")
r=d[8]
r.get_pixmap(dpi=260, clip=fitz.Rect(0,0,r.rect.width,r.rect.height*0.45)).save(f"{sys.argv[3]}/fig9.png")
E
python -I $TMPDIR/render.py $TMPDIR/pylib paper/10.1152-jn.00468.2011.pdf $TMPDIR/pages; ls -la $TMPDIR/pages
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/fig9.png"
}
```

Result: no output.

## Prompt

[Image: original 2178x1273, displayed at 2000x1169. Multiply coordinates by 1.09 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p6.png"
}
```

Result: no output.

**Agent**

The page images settle the garbled signs. I'll zoom in on Figure 9C and D to read the bar heights, which the text never states.

**Agent calls Bash**

```bash
cat > $TMPDIR/r2.py <<'E'
import sys
sys.path.insert(0, sys.argv[1])
import fitz
d=fitz.open(sys.argv[2]); r=d[8].rect
k=72/130
d[8].get_pixmap(dpi=400, clip=fitz.Rect(130*k,1160*k,720*k,1345*k)).save(sys.argv[3]+"/f9cd.png")
for g in d[8].get_drawings():
    b=g["rect"]
    if b.y0>1165*k and b.y1<1300*k: print([round(v,2) for v in b], g["type"], g.get("fill"))
print([ (w[4],round(w[1],1),round(w[3],1)) for w in d[8].get_text("words") if w[1]>1165*k and w[0]<720*k][:30])
E
python -I $TMPDIR/r2.py $TMPDIR/pylib paper/10.1152-jn.00468.2011.pdf $TMPDIR/pages 2>/dev/null
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/p7.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

**Agent calls Bash**

```bash
grep -il "spread" claims/*.yaml | wc -l; grep -ih -B1 -A2 "stated spread\|not the uncertainty\|spread across\|SD across" claims/*.yaml | head -70; python - <<'E'
c0,cs=706.98,(706.98-661.91)/.1; d0,ds=708.51,(708.51-661.11)/.1
print((c0-703.38)/cs,(c0-691.45)/cs,(c0-653.78)/cs,(d0-705.51)/ds,(d0-695.78)/ds,(d0-655.31)/ds)
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pages/f9cd.png"
}
```

```
288
  criterion: Animal 489, population-averaged rate in Hz (header), OL_L and OL_R separately.
    Tolerances are the paper's stated spread for the rates, one 5 ms bin for the epoch 2 peak time
    (10% of 0.026 s is smaller than the bin), and 10% for the epoch 4 time. The epoch 1 window is
    not given beyond t < 0; readings (a) -0.5 to 0 s and (b) -1 to 0 s. Epoch 2 peak is the maximum
--
    deviation over mean) and its mean ISI; then the mean and sample standard deviation over the
    cells of each class (Table S1). The tolerance is the paper's stated spread (protocol
    default), which is wide; reproduced when all six means are within it, the NEUTRAL mean CV is
    below 1 and both ON and OFF mean CVs above 1. Whether the six values also lie within 10% of
--
    deviation over cells of each class (Panel_4.ipynb, make_latex_table). The tolerance is the
    stated spread over cells. Reproduced when all six means are within tolerance; partially
    reproduced when the three periods are. Since the periods start at 300 s, the change from
    the initial value per cell is reported.
--
    when ON and OFF have p < 0.05 with positive medians, NEUTRAL has p < 0.05 with a negative
    median, and the three means are within the stated spread.
- id: table1-latent-variance-order
  statement: >-
[... 52 more lines not kept]
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/day-2011.yaml <<'E'
# Claims for Day, Kerrigan, Aoki & Nick (2011), J Neurophysiol 106:3205-3215, on CRCNS am-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files.
# Its description (paper/am-1.data-description.txt) was read, including the table there that lists
# sessions, birds, ages, identified units and antidromic latencies. No claim, expected value or
# criterion comes from it.
#
# Text read: the version of record, as a text extraction of the publisher's PDF, with the PDF.
# The extraction prints "<", ">", "=", "+/-" and Greek letters as a replacement glyph. They were
# read from rendered PDF pages 3 to 9, and quotes are cut around them. The paper refers to no
# supplement.
#
# Code read: none. The paper links no analysis code of its own. It names MClust 3.5
# (A. D. Redish) and KlustaKwik (K. Harris) for spike sorting and otherwise says "custom software".
#
# Data the paper used. Male zebra finches under urethane anesthesia, head-fixed. HVC of the right
# hemisphere recorded with a 4-tetrode NeuroNexus array (a4x1, shanks 150 um apart, rostrocaudal),
# 15 channels (one site of one tetrode was given up to record sound), 22.05 kHz, 300 to 10,000 Hz,
# in 10- to 15-min sessions. Bipolar electrodes in Area X and RA, one stimulated at a time, single
# 200-us monophasic pulses at 0.5 Hz, 20 to 400 uA, at the beginning and end of each session, with
# spontaneous activity between. In a subset, a spontaneous spike triggered the stimulus within
# 1.5 ms (collision test). Final quantitative sample: 9 adults older than 130 days, 12 sessions,
# 134 single units, 12 antidromic units (5 HVCX, 7 HVCRA). Example birds named in the legends:
# O-365 (155 days, Fig. 2), O-236 (139 days, Fig. 3), R-757 (270 days, Fig. 4), R-161 (150 days,
# Figs. 5 and 6), O-37 (49 days, Fig. 7, a juvenile, so outside the quantitative sample) and
# R-493 (166 days, Fig. 8, auditory playback).
#
# Methods shared by the criteria, all from the Methods:
# - Spike detection (Spike sorting). Threshold mean +/- 4 SD, per channel and session; 22-point
#   (about 1 ms) waveforms for clustering, 64-point waveforms for display and analysis. Features
#   per channel are energy, derivative of energy and first principal component (12 dimensions).
# - Cluster quality (Spike sorting). L-ratio < 0.1, isolation distance > 16, fewer than 1%
#   violations of a 1-ms refractory period, and visual separation from noise and other clusters on
#   at least 2 of 12 dimensions. Clusters failing any were discarded.
# - Antidromic units (Identification of clustered antidromic single units). Latency is the mean
#   time from stimulation to the peak of the action potential over at least 10 trials; latency
#   variability is the SD of the latencies; a projection unit has variability < 125 us. Spikes
#   during and for 100 ms after stimulation are excluded from waveform and network analyses.
# - The quantitative sample (Analyses of functional interactions and statistics). Recordings of
#   spontaneous activity in adults older than 130 days.
#
# The final sample. The paper does not list its 12 units or 12 sessions. The criteria call
# "the final sample" the units that meet the rules above (age, cluster quality, variability); the
# legends name four of the birds (O-365, O-236, R-757, R-161) as adults with identified units, but
# do not say that these are in it. The fourth quality criterion is a visual judgement: where the
# authors' own clusters are deposited, they are taken as having passed it.
#
# Inconsistencies in the paper, noted where they matter: 42 birds (Methods) against 41 implanted
# (Results); the unit of Fig. 5A was stimulated with 110 uA (Results) or 42 uA (legend); Fig. 9 C
# and D have P < 0.005 in the legend and much smaller bounds in the Results.
schema_version: 2
paper: doi:10.1152/jn.00468.2011
claims:
- id: results-antidromic-yield
  statement: >-
    Of 41 adult zebra finches successfully implanted, 35 had antidromic units that fired reliably
    with low latency variability, and 11 had antidromic units that met the four cluster quality
    criteria.
  source: Results, paragraph 1
  quote: >-
    Forty-one adult zebra finches were successfully ... implanted with stimulating and recording
    electrodes. Of these, 35 animals had antidromic units that fired reliably with low latency
    variability during the recording. Eleven animals had antidromic units that met our four
    conservative criteria for cluster quality.
  expected:
  - quantity: animals implanted
    value: 41
    tolerance: 0
    unit: animals
  - quantity: animals with reliable low-variability antidromic units
    value: 35
    tolerance: 0
    unit: animals
  - quantity: animals with antidromic units meeting the cluster quality criteria
    value: 11
    tolerance: 0
    unit: animals
  criterion: >-
    Counts of animals, so the tolerance is zero. The test needs every implanted bird, including
    those without a usable unit. The Methods give 42 males for tetrode recordings and the Results
    41 implanted; either is accepted for the first count. The four cluster criteria are those of
    Methods, Spike sorting (L-ratio < 0.1, isolation distance > 16, fewer than 1% violations of a
    1-ms refractory period, visual separation on at least 2 of 12 dimensions). "Low latency
    variability" for the 35 animals has no stated bound; the readings are (a) the 125 us cut-off
    of Methods, Identification of clustered antidromic single units, and (b) the authors' own
    judgement, which only their records can show.
- id: results-final-sample
  statement: >-
    The final quantitative analyses included 12 antidromically identified units, 5 HVCX and
    7 HVCRA, from 9 animals.
  source: Results, paragraph 1
  quote: >-
    Ultimately, 12 antidromic units ... from 9 animals were included in our final quantitative
    analyses.
  expected:
  - quantity: antidromic units in the final sample
    value: 12
    tolerance: 0
    unit: units
  - quantity: HVCX units
    value: 5
    tolerance: 0
    unit: units
  - quantity: HVCRA units
    value: 7
    tolerance: 0
    unit: units
  - quantity: animals
    value: 9
    tolerance: 0
    unit: animals
  criterion: >-
    Counts of units and animals, so the tolerance is zero. Count the identified units that satisfy
    the paper's rules (Methods, Spike sorting; Identification of clustered antidromic single
    units; Analyses of functional interactions and statistics), which are age over 130 days, the
    four cluster quality criteria, and latency variability below 125 us. A unit is HVCX when
    driven from Area X and HVCRA when driven from RA (Fig. 1 legend). The Results say units of two
    animals were discarded because their variability exceeded 125 us and collision data were
    unavailable, which leaves open whether a unit above 125 us with collision data was kept. The
    readings are (a) the 125 us cut-off alone, and (b) the cut-off or a successful collision test.
    Whether a bird recorded in two sessions contributes the same neuron twice is not stated; a
    unit is counted once per session in which it is identified.
- id: results-units-and-sessions
  statement: >-
    Across the 9 adult animals, 134 single units were recorded over 12 sessions, with 5 to 21
    units recorded simultaneously.
  source: Results, Tetrode recordings in the zebra finch, paragraph 1 (its end)
  quote: >-
    Across all 9 adult animals included in this study, we recorded 134 single units over 12 10- to
    15-min recording sessions. The number of simultaneously recorded units ranged between 5 and
    21.
  depends_on:
  - results-final-sample
  expected:
  - quantity: single units
    value: 134
    tolerance: 13.4
    unit: units
  - quantity: recording sessions
    value: 12
    tolerance: 0
    unit: sessions
  - quantity: smallest number of simultaneously recorded units
    value: 5
    tolerance: 0.5
    unit: units
  - quantity: largest number of simultaneously recorded units
    value: 21
    tolerance: 2.1
    unit: units
  criterion: >-
    Sessions are those of the final sample (results-final-sample). Units are all clusters of the
    four tetrodes that pass the four quality criteria of Methods, Spike sorting, the identified
    projection units included. The number of simultaneously recorded units is the count per
    session. Tolerances are 10%, except zero for the number of sessions, which is a small count.
- id: fig2-hvcx-ensemble
  statement: >-
    An identified HVCX was recorded together with 14 other single units, 15 in all, across the four
    tetrodes in one session of an adult bird (O-365, 155 days).
  source: Figure 2; Results, Tetrode recordings in the zebra finch, paragraph 1
  quote: >-
    The time frame is expanded in Fig. 2C (3 s) to show the simultaneous activity of these 3 units
    and an additional 12 that were recorded and clustered in the same session.
  expected:
    quantity: single units in the session, the HVCX included
    value: 15
    tolerance: 0
    unit: units
  criterion: >-
    Bird O-365, age 155 days (Fig. 2 legend). Count the clusters over the four tetrodes that pass
    the criteria of Methods, Spike sorting, the HVCX included. The legend's "(n = 15)" is attached
    to "all clusters from a given tetrode", but the Results sentence and the rows of Fig. 2C show
    it is the total over tetrodes. The tolerance is zero because it is the count of one session.
    Reproduced when the session has an identified HVCX and 15 units.
- id: fig3-hvcra-ensemble
  statement: >-
    An identified HVCRA was recorded together with its local circuit, 15 single units in all,
    across the four tetrodes in one session of an adult bird (O-236, 139 days).
  source: Figure 3 and its legend
  quote: >-
    C: spikes of single neurons across all tetrodes of the recording are shown in a longer time
    window. The activity of the HVCRA unit (top) is labeled on the left. All clusters
  expected:
    quantity: clusters in the session, the HVCRA included
    value: 15
    tolerance: 0
    unit: units
  criterion: >-
    Bird O-236, age 139 days (Fig. 3 legend, which gives n = 15). Count as in fig2-hvcx-ensemble.
    Fewer rows than 15 are drawn in Fig. 3C, so two readings are named, (a) 15 is the total over
    the four tetrodes, as in Fig. 2, and (b) only the units active in the window are drawn while
    15 were clustered; both lead to the same count of the session. The tolerance is zero because
    it is the count of one session. Reproduced when the session has an identified HVCRA and 15
    units.
- id: fig4-hvcra-burst-captured
  statement: >-
    Spike sorting of tetrode data captures every spike of the high-frequency burst of an HVCRA
    unit (example from bird R-757, 270 days).
  source: Figure 4; Results, Tetrode recordings in the zebra finch, paragraph 1
  quote: >-
    Figure 4 shows that spike sorting of tetrode data captures every spike in the characteristic
    high-frequency burst of an HVCRA projection unit
  criterion: >-
    Bird R-757, age 270 days (Fig. 4 legend). The figure shows one burst of four spikes of the
    HVCRA, each marked on the raw trace and each present in the sorted raster. The paper gives
    neither the time of the burst nor a measure of capture, so the claim is judged on the raw
    traces as the figure does. Take bursts of the identified HVCRA that contain at least four
    spikes, overlay the sorted spike times on the raw channels of its tetrode, and look for
    threshold crossings (mean +/- 4 SD, Methods, Spike sorting) with the unit's waveform that are
    not assigned to it. Reproduced when at least one such burst exists in which every crossing with
    that waveform is assigned to the unit; the number of bursts examined and the number complete
    are given. The burst definition is open, with the readings of results-hvcra-burst-rate.
- id: results-hvcra-burst-rate
  statement: >-
    The firing rate of spikes within HVCRA bursts was 248 +/- 121 Hz.
  source: Results, Tetrode recordings in the zebra finch, paragraph 1
  quote: >-
    The firing rate of spikes within HVCRA bursts using our methods was 248 ... which is
    consistent with previously published results
  depends_on:
  - results-final-sample
  expected:
  - quantity: firing rate within HVCRA bursts, central value
    value: 248
    tolerance: 24.8
    unit: Hz
  - quantity: firing rate within HVCRA bursts, spread
    value: 121
    tolerance: 12.1
    unit: Hz
  criterion: >-
    HVCRA units of the final sample, spikes outside the 100 ms after each stimulus (Methods,
    Identification of clustered antidromic single units). The tolerance is 10% and not the stated
    spread, because a spread of 121 Hz would accept almost any burst definition. The paper gives
    no definition of a burst, no formula for the rate, and does not name the spread. Nothing in
    the Methods or legends fixes the maximum interspike interval of a burst; the only guides are
    the examples, four spikes about 4 to 5 ms apart in Fig. 4, and the HVCRA spikes of Fig. 3A.
    The readings run are a burst of at least two spikes with every interval at most (a) 5 ms, as
    in Fig. 4, or (b) 10 ms, a common choice that is not the paper's. The rate is (i) the number
    of intervals over the burst duration, or (ii) the reciprocal of each interval. The value is
    taken over (1) all bursts or intervals pooled, or (2) units. The spread is the SD, since the
    value is printed with +/-, though the Methods say medians with interquartile range are used
    except where noted. Every combination is shown. Reproduced when both values match under one of
    them, marked as resting on an assumption; an author who finds none defensible blocks the claim
    as methods_underspecified. The agreement with earlier publications is not tested.
- id: fig5a-example-latency
  statement: >-
    Stimulation of RA reliably drove an HVCRA unit at an antidromic latency of 8.09 ms with a
    latency variability of 119 us (bird R-161, 150 days).
  source: Results, Antidromic stimulation is used to identify single units in an ensemble, paragraph 1; Figure 5A
  quote: >-
    This HVCRA neuron had an antidromic latency of 8.09 ms stimulated with ... The latency
    variability of the antidromic spike was 119
  expected:
  - quantity: antidromic latency
    value: 8.09
    tolerance: 0.809
    unit: ms
  - quantity: latency variability (SD)
    value: 119
    tolerance: 11.9
    unit: us
  criterion: >-
    Bird R-161, age 150 days, the unit driven from RA (Fig. 5 legend). If more than one such unit
    or session exists, the one of Fig. 5A is the one with a latency near 8.1 ms. Latency is the
    mean time from stimulation to the peak of the action potential over at least 10 trials, and
    variability the SD of those latencies (Methods, Identification of clustered antidromic single
    units). Collision trials are left out, as they have no antidromic spike. The search window for
    the antidromic spike is not given; the figure shades a few ms around the spike. Which trials
    are pooled is open, with readings (a) all stimuli at the beginning and end of the session and
    (b) each of the two epochs alone. The stimulus current differs between the text (110 uA) and
    the legend (42 uA) and is not tested.
- id: fig5b-collision
  statement: >-
    When a spontaneous spike of the unit triggered the stimulus within 1.5 ms, the orthodromic and
    antidromic spikes collided and no antidromic spike was seen, which confirms antidromic
    activation.
  source: Figure 5B; Results, Antidromic stimulation is used to identify single units in an ensemble, paragraph 3
  quote: >-
    The stimulation occurred within 1.5 ms of the spontaneous spike and resulted in a collision of
    the orthodromic and antidromic spikes (Fig. 5B).
  depends_on:
  - fig5a-example-latency
  criterion: >-
    The unit of fig5a-example-latency (bird R-161, Fig. 5 legend). Collision trials are stimuli
    that follow a spontaneous spike of the unit by at most 1.5 ms (Methods, Recording and
    electrical stimulation). In these and in the other stimuli of the session, count the trials
    with a spike of the unit at its antidromic latency. The width of the latency window is not
    given; the readings are the mean latency (a) +/- 3 SD of the unit's latencies and (b) +/- the
    shaded band of Fig. 5, about 1.6 ms. The paper gives no test or proportion and
    shows six overlaid traces with no spike in the band. Reproduced when, under both windows,
    antidromic spikes are present in most non-collision trials ("reliably", Fig. 5 legend) and
    absent in every collision trial; partially reproduced when they are present in some collision
    trials but in a smaller proportion than without a preceding spike.
- id: results-latency-hvcx
  statement: >-
    The antidromic latencies of HVCX neurons ranged from 3.4 to 9.9 ms, mean 5.1 +/- 2.4 ms (SD).
  source: Results, Antidromic stimulation is used to identify single units in an ensemble, paragraph 1
  quote: >-
    the latency to first spike of HVCX neurons was 3.4-9.9 ms
  depends_on:
  - results-final-sample
  expected:
  - quantity: shortest HVCX latency
    value: 3.4
    tolerance: 0.34
    unit: ms
  - quantity: longest HVCX latency
    value: 9.9
    tolerance: 0.99
    unit: ms
  - quantity: mean HVCX latency
    value: 5.1
    tolerance: 2.4
    unit: ms
  - quantity: SD of HVCX latencies
    value: 2.4
    tolerance: 0.24
    unit: ms
  criterion: >-
    HVCX units of the final sample. Each unit's latency is the mean time from stimulation to the
    peak of the action potential over at least 10 trials (Methods, Identification of clustered
    antidromic single units); then the range, mean and SD over units. The tolerance on the mean is
    the paper's stated spread, which is wide, so whether it also lies within 10% is reported; the
    range and SD have 10%. Which stimuli are pooled is open, with readings (a) and (b) as in
    fig5a-example-latency. The paper does not say whether its latency summary covers only the final sample or
    all "putative" identified neurons; the readings are (i) the final sample of five units and
    (ii) all adult HVCX units that pass the cluster criteria, whatever their variability.
- id: results-latency-hvcra
  statement: >-
    The antidromic latencies of HVCRA neurons ranged from 3.5 to 8.1 ms, mean 5.4 +/- 1.7 ms (SD).
  source: Results, Antidromic stimulation is used to identify single units in an ensemble, paragraph 1
  quote: >-
    whereas that of HVCRA neurons was 3.5-8.1 ms
  depends_on:
  - results-final-sample
  expected:
  - quantity: shortest HVCRA latency
    value: 3.5
    tolerance: 0.35
    unit: ms
  - quantity: longest HVCRA latency
    value: 8.1
    tolerance: 0.81
    unit: ms
  - quantity: mean HVCRA latency
    value: 5.4
    tolerance: 1.7
    unit: ms
  - quantity: SD of HVCRA latencies
    value: 1.7
    tolerance: 0.17
    unit: ms
  criterion: >-
    As results-latency-hvcx, for HVCRA units, with the same readings (the final sample here is
    seven units). The tolerance on the mean is the stated spread, and whether it also lies within
    10% is reported.
- id: results-latency-variability
  statement: >-
    The latency variability of antidromic spikes was 0.078 +/- 0.035 ms in HVCX neurons and
    0.072 +/- 0.027 ms in HVCRA neurons (mean +/- SD).
  source: Results, Antidromic stimulation is used to identify single units in an ensemble, paragraph 1
  quote: >-
    The latency variability of HVCX neurons was 0.078 ... whereas that of HVCRA neurons was 0.072
  depends_on:
  - results-final-sample
  expected:
  - quantity: mean HVCX latency variability
    value: 0.078
    tolerance: 0.035
    unit: ms
  - quantity: SD of HVCX latency variability
    value: 0.035
    tolerance: 0.0035
    unit: ms
  - quantity: mean HVCRA latency variability
    value: 0.072
    tolerance: 0.027
    unit: ms
  - quantity: SD of HVCRA latency variability
    value: 0.027
    tolerance: 0.0027
    unit: ms
  criterion: >-
    Each unit's variability is the SD of its latencies over at least 10 trials (Methods,
    Identification of clustered antidromic single units); then the mean and SD over units of each
    type. Units and trials as in results-latency-hvcx, with the same readings. The tolerance on
    the means is the stated spread, which is wide, so whether they also lie within 10% is
    reported.
- id: fig6ab-hvcra-cluster-isolated
  statement: >-
    An antidromically identified HVCRA unit is well isolated from noise and from the other units
    of its tetrode, with an L-ratio of 0.001 and an isolation distance of 120.9 (bird R-161,
    150 days).
  source: Figure 6, A and B, and its legend; Results, Clustering of antidromic units
  quote: >-
    The black cluster contains spontaneous as well as antidromic spikes that were evoked by
    stimulation of RA. L-ratio: 0.001; isolation distance: 120.9.
  expected:
  - quantity: L-ratio of the HVCRA cluster
    value: 0.001
    tolerance: 0.0005
  - quantity: isolation distance of the HVCRA cluster
    value: 120.9
    tolerance: 12.09
  criterion: >-
    Bird R-161, age 150 days, the HVCRA of Fig. 6. L-ratio and isolation distance as in the papers
    the Methods cite (Schmitzer-Torbert et al. 2005; Harris et al. 2001), from the Mahalanobis
    distances of all other detected events of the tetrode to the cluster. The tolerance of the
    L-ratio is its rounding, as it is printed to one digit. The Methods list 12 features (energy,
    derivative of energy and first principal component of each channel) but do not say which enter
    the two measures. The readings are (a) all 12, and (b) the energy and first principal
    component of each channel, without the derivative. Whether the principal component is taken on energy-normalised waveforms, as MClust offers, is also not said; both
    are run. Reproduced when both values match under one reading. Partially reproduced when they do
    not but the cluster passes the paper's cut-offs (L-ratio < 0.1, isolation distance > 16) under
    every reading.
- id: fig6c-waveforms-similar
  statement: >-
    Antidromic and spontaneous waveforms of the identified unit are very similar, with a slight
    difference, the initial segment spike, seen in the antidromic waveforms.
  source: Figure 6C; Results, A solution to the potential problem of waveform differences in spontaneous and antidromically stimulated spikes
  quote: >-
    Comparison of overlaid waveforms (Fig. 6C) demonstrates that antidromic and spontaneous
    waveforms were very similar. However, there were slight differences in waveform such as the
    initial segment spikes (arrowheads in Fig. 6C, left) characteristic of antidromic waveforms
  depends_on:
  - fig6ab-hvcra-cluster-isolated
  criterion: >-
    The unit of Fig. 6 (bird R-161). Its spikes are divided as in the legend into antidromically
    driven, spontaneous collided (those that triggered a collision stimulus) and spontaneous in
    the stimulation-off period; Fig. 6C prints 53, 30 and 274 spikes, which are reported beside the
    counts found. The 64-point waveforms (Methods, Spike sorting) are overlaid with the median of
    each group on each of the four channels. The paper gives no measure of similarity and judges
    by eye; so does this criterion. Reproduced when, in the figure drawn this way, the three
    medians have the same shape on every channel (a negative peak followed by a positive one, with
    the same order of channels by amplitude) and the antidromic median has a small deflection
    before its negative peak that the spontaneous median lacks. Partially reproduced when the
    shapes agree but the deflection is not seen. The correlation between medians is reported as a
    description only.
- id: fig6d-coclustering
  statement: >-
    Antidromic, collided and spontaneous spikes of the unit fall in one cluster, which allows its
    spontaneous spikes to be assigned to an identified projection neuron.
  source: Figure 6D and its legend; Results, A solution to the potential problem of waveform differences in spontaneous and antidromically stimulated spikes
  quote: >-
    D: the antidromic, collided, and spontaneous spikes cluster together based on clustering
    criteria and visual inspection.
  depends_on:
  - fig6ab-hvcra-cluster-isolated
  criterion: >-
    The unit and the three groups of spikes of fig6c-waveforms-similar. The paper judges by its
    clustering criteria and by inspection of Fig. 6D (energy of channels 1 and 2 and derivative of
    energy of channel 1). Reproduced when the single cluster that holds all three groups passes
    the quantitative criteria of Methods, Spike sorting (L-ratio < 0.1, isolation distance > 16,
    fewer than 1% violations of a 1-ms refractory period), and in the three dimensions of Fig. 6D
    the antidromic and collided spikes lie within the cloud of the spontaneous ones and apart from
    the noise. The features entering the measures have the readings of
    fig6ab-hvcra-cluster-isolated. As the groups are defined by cluster membership, the share of
    stimuli outside collisions that have a spike of the cluster at the antidromic latency is
    reported, to show that antidromic spikes were not lost to another cluster.
- id: fig7-three-hvcx-simultaneous
  statement: >-
    Three HVCX neurons, two of them on the same tetrode, were identified in one session (bird
    O-37, 49 days) with antidromic latencies of 9.47, 10.85 and 6.68 ms, and were active together
    in a population burst.
  source: Figure 7 and its legend; Results, Simultaneous recording of multiple projection neurons
  quote: >-
    Three HVCX neurons recorded on 2 tetrodes were active in a population burst. Antidromic
    latencies for each projection neuron were (from top to bottom): 9.47, 10.85, and 6.68 ms.
  expected:
  - quantity: latency of the first HVCX
    value: 9.47
    tolerance: 0.947
    unit: ms
  - quantity: latency of the second HVCX, on the same tetrode as the first
    value: 10.85
    tolerance: 1.085
    unit: ms
  - quantity: latency of the third HVCX, on another tetrode
    value: 6.68
    tolerance: 0.668
    unit: ms
  criterion: >-
    Bird O-37, age 49 days (Fig. 7 legend). Latencies as in Methods, Identification of clustered
    antidromic single units, over the stimuli of Area X, with the trial readings of
    fig5a-example-latency. The colours of Fig. 7A place the first two units on tetrode 2 and the
    third on tetrode 3. The paper does not define a population burst or give the time of the
    window. For the burst part, search the stimulation-free recording for windows of 1.2 s, the
    length in the legend, in which all three HVCX units and other units fire; the figure is an
    example, so one such window is enough. Reproduced when the three latencies match and such a
    window exists; partially reproduced when only the latencies do.
- id: fig8-unit-prefers-bos
  statement: >-
    An unidentified HVC unit recorded with an HVCX responds more to playback of the bird's own song
    than to reversed song, conspecific song or silence (bird R-493, 166 days).
  source: Figure 8, A2 to D2 and A3 to D3; Results, Auditory playback
  quote: >-
    One unidentified unit responds more to BOS (Fig. 8, A2 and A3) than to other songs
  criterion: >-
    Bird R-493, age 166 days (Fig. 8 legend), 15 trials of each of bird's own song (BOS), reversed
    BOS, conspecific song and silence (Methods, Recording and electrical stimulation). Dot rasters
    in 1-ms bins, summed over trials and smoothed with a 5-ms moving average (Methods, Auditory
    analyses). The paper gives no response measure or test. The readings are (a) the highest peak
    of the smoothed histogram, which is what sets A3 apart in the figure, and (b) the mean firing
    rate during the stimulus. Reproduced when the unit's value for BOS exceeds that for each of the
    other three under both; when they disagree, (a) is the reading the figure supports. The paper
    does not say how the unit is numbered, so the unit is found by its raster.
- id: fig8-hvcx-precise-to-bos
  statement: >-
    An HVCX fires precisely, at the same times, across repeated playbacks of the bird's own song.
  source: Figure 8, A4 and A5; Results, Auditory playback
  quote: >-
    An HVCX fires precisely across repeated playbacks of BOS, as observed in previous single-unit
    studies
  criterion: >-
    The HVCX of bird R-493 (Fig. 8 legend), 15 trials of BOS, with rasters and histograms as in
    fig8-unit-prefers-bos (Methods, Auditory analyses). The paper gives no measure of precision and
    shows it by spikes aligned across trials (A4) and sharp peaks in the 5-ms histogram (A5, the
    highest reaching about 0.6). Judged as the figure shows it. Reproduced when the histogram for
    BOS has at least one peak in which spikes fall in the same 5-ms window in at least half of the
    15 trials, and its highest peak exceeds the highest for silence (D5). The threshold of half the
    trials is read from A5, where the highest peak is about 0.6 on an axis labelled probability of
    firing.
- id: fig9ab-active-in-population-bursts
  statement: >-
    Both HVCX and HVCRA units fire within population bursts of HVC under anesthesia (example
    rasters from two animals).
  source: Figure 9, A and B, and its legend; Results, Evaluating spike-time relationships among identified HVC neurons
  quote: >-
    Example raster plots in Fig. 9, A and B, show HVCX and HVCRA neurons that were active during
    population bursts.
  depends_on:
  - results-final-sample
  criterion: >-
    The paper names neither the birds nor the times of the examples and does not define a
    population burst; Fig. 9 marks as within a burst the spikes of units on several tetrodes that
    fire together for some tens of ms. No threshold can be taken from the paper. As the figure
    shows examples, the claim is judged by finding them. In the recordings of the final sample,
    between stimulation epochs, look for windows of about 100 ms (the span of the panels, from
    their 10-ms scale bars) in which the projection unit and units on at least three of the four
    tetrodes fire, as in both panels. Reproduced when such windows are found for at least one HVCX
    and one HVCRA, in different animals. The number of such windows per unit is reported beside the
    number after shuffling the unit's interspike intervals. The quantitative test of the finding is
    in fig9c-hvcx-conditional-probability and fig9d-hvcra-conditional-probability.
- id: fig9c-hvcx-conditional-probability
  statement: >-
    HVCX units are more likely to fire within 5 ms of a spike of another HVC unit than expected
    from spike trains with shuffled interspike intervals (86 pairs).
  source: Figure 9C; Results, Evaluating spike-time relationships among identified HVC neurons (its last sentence)
  quote: >-
    Compared with shuffled spike times, both HVCX and HVCRA units were significantly more likely to
    fire when other units were active
  statistics:
  - test: Wilcoxon signed-rank test
    p: 1.5e-06
    p_relation: "<"
    n: 86 pairs of an HVCX and another unit
  depends_on:
  - results-final-sample
  expected:
    quantity: HVCX pairs
    value: 86
    tolerance: 8.6
    unit: pairs
  criterion: >-
    From Methods, Analyses of functional interactions and statistics. Pairs are each HVCX of the
    final sample with every other unit of the same session, on any tetrode. Spikes are those of the
    entire recording between the stimulation epochs, without the 100 ms after any stimulus
    (Methods, Identification of clustered antidromic single units). For each pair, the conditional
    probability that the projection neuron fires within +/- 5 ms of a spike of the other unit,
    given that the other unit fired; the same after randomly reordering the interspike intervals of
    one train. Recorded and shuffled values are compared over pairs with a Wilcoxon signed-rank
    test at P < 0.05. The sides of the test are not given; it is run two-sided, the standard
    choice, and the direction is read from the medians. Open in the paper, with the readings run.
    The probability is (a) the fraction of the other unit's spikes with at least one projection
    neuron spike in the window, or (b) the number of projection neuron spikes in the windows
    divided by the number of the other unit's spikes. The shuffled train is (i) the projection
    neuron's or (ii) the other unit's ("one of the spike trains"). The shuffle is (1) a single one
    per pair or (2) the mean of many; the paper gives no number, and 100 with a fixed seed is a
    choice of this file. Pairs of two projection neurons are included, as the Methods say "all
    other neurons". Reproduced when, under every reading, P < 0.05 and the median recorded
    probability exceeds the shuffled one. The number of pairs and whether P is below the paper's
    1.5e-6 are reported, and a count outside tolerance is a deviation of the sample that does not
    by itself decide the claim. The legend of Fig. 9 gives P < 0.005 for the same test.
- id: fig9d-hvcra-conditional-probability
  statement: >-
    HVCRA units are more likely to fire within 5 ms of a spike of another HVC unit than expected
    from spike trains with shuffled interspike intervals (43 pairs).
  source: Figure 9D; Results, Evaluating spike-time relationships among identified HVC neurons (its last sentence)
  quote: >-
    Compared with shuffled spike times, both HVCX and HVCRA units were significantly more likely to
    fire when other units were active
  statistics:
  - test: Wilcoxon signed-rank test
    p: 2.1e-07
    p_relation: "<"
    n: 43 pairs of an HVCRA and another unit
  depends_on:
  - results-final-sample
  expected:
    quantity: HVCRA pairs
    value: 43
    tolerance: 4.3
    unit: pairs
  criterion: >-
    As fig9c-hvcx-conditional-probability, for the HVCRA units of the final sample, with the same
    method, readings and rule; the paper's bound here is 2.1e-7. The legend of Fig. 9 gives
    P < 0.005 for the same test.
- id: fig9cd-probability-values
  statement: >-
    The typical conditional probability of a projection unit firing within 5 ms of another unit is
    about 0.034 for HVCX and 0.027 for HVCRA, against about 0.008 and 0.006 after shuffling.
  source: Figure 9, C and D (bar heights)
  inferred: >-
    The values are printed nowhere in the text. They were read from the heights of the bars in the
    PDF's vector drawing of Figure 9, C and D, against the axis ticks.
  depends_on:
  - fig9c-hvcx-conditional-probability
  - fig9d-hvcra-conditional-probability
  expected:
  - quantity: HVCX conditional probability, recorded
    value: 0.034
    tolerance: 0.0034
  - quantity: HVCX conditional probability, shuffled
    value: 0.008
    tolerance: 0.001
  - quantity: HVCRA conditional probability, recorded
    value: 0.027
    tolerance: 0.0027
  - quantity: HVCRA conditional probability, shuffled
    value: 0.006
    tolerance: 0.001
  criterion: >-
    Over the pairs and with the method and readings of fig9c-hvcx-conditional-probability. The bars
    are taken as medians and their upper lines as the upper quartile, since the Methods say all
    measures of central tendency are medians with interquartile range except where noted and the
    legend notes nothing else; the mean is shown as a variant. Tolerances are 10%, or 0.001 for the
    shuffled bars, which is about the width of the line they are drawn with. The upper lines reach
    about 0.118 (HVCX) and 0.112 (HVCRA) for the recorded data and are reported for comparison,
    not required. Reproduced when all four values match under one reading; partially reproduced
    when both recorded values do.
E
python tools/claims_check.py claims/day-2011.yaml paper/10.1152-jn.00468.2011.txt
grep -niw "rather" claims/day-2011.yaml; grep -n "—" claims/day-2011.yaml; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/r3.py <<'E'
import sys
sys.path.insert(0, sys.argv[1])
import fitz
d=fitz.open(sys.argv[2])
for g in d[4].get_drawings():
    b=g["rect"]
    if b.y0<560 and (b.height>150 or 25<b.width<45): print([round(v,1) for v in b], g["type"], g.get("fill"))
print("p9")
for g in d[8].get_drawings():
    b=g["rect"]
    if 630<b.y0<640 and b.width>8: print([round(v,1) for v in b])
E
python -I $TMPDIR/r3.py $TMPDIR/pylib paper/10.1152-jn.00468.2011.pdf 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent**

The band and scale bars confirm two values I used in the criteria. Figure 9B turns out to span less time than 9A, so I'm correcting that wording.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/day-2011.yaml'; s=open(p).read()
a="""windows of about 100 ms (the span of the panels, from
    their 10-ms scale bars)"""
assert s.count(a)==1
s=s.replace(a,"""windows of at most 100 ms (panel A spans about 100 ms and
    panel B about 70 ms, by their 10-ms scale bars)""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/day-2011.yaml paper/10.1152-jn.00468.2011.txt; python -c "
import yaml;c=yaml.safe_load(open('claims/day-2011.yaml'))['claims']
print({k:sum(k in x for x in c) for k in ('quote','inferred','statistics','expected','criterion')})"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/day-2011.yaml` with 22 claims. It fits the schema and every quote is found word for word. The checker still exits non-zero, because it can't find two p-values in the text.

**The two flagged values:** P < 1.5 × 10⁻⁶ (HVCX) and P < 2.1 × 10⁻⁷ (HVCRA) have garbled signs and exponents in the extracted text. I confirmed both on the rendered PDF page (p. 3213), so I kept them.

**Text read:** the version of record, main text with Methods. The paper refers to no supplement and links no analysis code of its own. I installed a PDF renderer in the temporary directory to read the garbled signs and the figures. I also read the dataset's description, including its table of units and latencies; no claim or criterion comes from it.

**Counts**

| Item | Claims |
|---|---|
| Claims | 22 |
| With a quote | 21 |
| Marked `inferred` (Figure 9C/D bar heights, read from the drawing) | 1 |
| With statistics | 2 |
| With expected values | 15 |
| With a criterion | 22 |

**Details the paper leaves open, with the readings named**
- **Conditional probability (Fig. 9):**
  - The measure is the fraction of the other unit's spikes with a projection spike within ±5 ms, or the number of projection spikes per spike of the other unit.
  - Either train could be the shuffled one.
  - The shuffle is run once, or averaged over 100 runs (100 is my choice).
  - The test's sidedness isn't stated, so it is run two-sided.
- **HVCRA burst rate (248 ± 121 Hz):** there is no burst definition or rate formula. The readings are a maximum interval of 5 ms (from Fig. 4) or 10 ms (not from the paper), two rate formulas, and pooling over bursts or over units. This claim may end up blocked as `methods_underspecified`.
- **Latencies:** these use both stimulation epochs together or each alone. The summary covers the final sample or all adult units that pass the cluster criteria.
- **Final sample:** units over 125 µs are excluded outright, or kept if they passed a collision test.
- **L-ratio and isolation distance:** these use all 12 features or a subset, with or without energy normalisation.
- **Collision test:** the latency window is ±3 SD or the shaded band in Fig. 5.
- **Song response (Fig. 8):** this is the peak of the histogram or the mean firing rate.
- **Judged by eye or by example:** the paper gives no measure for waveform similarity, coclustering, burst capture, population bursts or firing precision. The criteria follow the figures.

**Missing from the paper**
- It doesn't list the 12 units or 12 sessions of the final sample.
- It doesn't identify the birds or times in Fig. 9A and B.
- It doesn't print the Fig. 9C/D values.

**Inconsistencies in the paper, noted in the file**
- 42 birds in the Methods, but 41 in the Results.
- The Fig. 5A stimulus is 110 µA in the text, but 42 µA in the legend.
- The Fig. 9 legend gives P < 0.005, but the Results give much smaller bounds.

## End of run

29 turns, 4 minutes, $1.53 at API prices, result: success.
