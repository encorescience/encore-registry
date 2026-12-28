# romo-1999 · claims · run 50978440221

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
ls -la paper claims tools; wc paper/*.txt; git grep -il "pfc-4\|romo" | head -20
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; git grep -il "pfc-4\|romo" | head -20; ls papers/datasets | grep -i romo; cat papers/datasets/romo-1999.yaml; ls tools
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-20939.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/pfc-4.data-description.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-20939.pdf"
}
```

Result: not kept, because it reads the paper's text.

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

**Agent**

The full text and Methods are here. The paper cites no supplement and links no code. Next I'll zoom in on the figures the text garbles and check the schema.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; which pdftoppm; python -c "
import fitz,os
d=fitz.open('paper/10.1038-20939.pdf');T=os.environ['TMPDIR'];print(T,d[0].rect,d[2].rect)
p=d[0];r=p.rect
p.get_pixmap(dpi=400,clip=fitz.Rect(r.width*.5,r.height*.54,r.width*.95,r.height*.70)).save(T+'/f1.png')
p=d[2]
p.get_pixmap(dpi=350,clip=fitz.Rect(r.width*.5,r.height*.37,r.width*.95,r.height*.82)).save(T+'/f3.png')
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which mutool gs convert magick qpdf node; python -c "
import importlib
for m in ['pypdfium2','pdfplumber','pypdf','PIL','pdf2image','numpy','scipy']:
  try: importlib.import_module(m);print(m)
  except Exception as e: print('no',m)"; pip download pymupdf -d $TMPDIR/w --no-deps 2>&1 | tail -2
```

```
/opt/hostedtoolcache/node/22.24.0/x64/bin/node
no pypdfium2
no pdfplumber
no pypdf
no PIL
no pdf2image
no numpy
no scipy
Saved /tmp/claude-1001/w/pymupdf-2.3-cp311-abi3-manylinux_2_28_x86_64.whl
Successfully downloaded pymupdf
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/lib && pip install -q --no-deps --target $TMPDIR/lib $TMPDIR/w/*.whl 2>&1 | tail -2; cat > $TMPDIR/r.py <<'E'
import sys,os
T=os.environ['TMPDIR'];sys.path.insert(0,T+'/lib')
import fitz
d=fitz.open('paper/10.1038-20939.pdf')
p=d[0];r=p.rect;print(T,r)
p.get_pixmap(dpi=350,clip=fitz.Rect(r.width*.5,r.height*.54,r.width*.95,r.height*.70)).save(T+'/f1.png')
p=d[2]
p.get_pixmap(dpi=250,clip=fitz.Rect(r.width*.5,r.height*.37,r.width*.95,r.height*.82)).save(T+'/f3.png')
E
python $TMPDIR/r.py; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/f3.png"
}
```

Result: no output.

**Agent**

The paper is complete, so I'm writing the claims file.

**Agent calls Bash**

```bash
cat > claims/romo-1999.yaml <<'E'
# Claims for Romo, Brody, Hernandez & Lemus (1999), "Neuronal correlates of parametric working
# memory in the prefrontal cortex", Nature 399, 470-473, on CRCNS:pfc-4.
#
# Text read: the version of record, all four pages (main text, figure legends and Methods). The
# paper cites no supplement and links no code or data deposit, so no code was read. Figures 1b, 1c
# and 3 were read from the PDF, because the text garbles them. The file under paper/ begins with the
# end of another article that shares the first page; nothing here comes from it.
#
# Data the paper used:
# - Four macaques (Macaca mulatta) discriminating two vibrations given in sequence to one fingertip.
#   Base stimulus (500 ms in Figure 1a), delay, comparison stimulus, then key release (KU) and a push
#   button to say whether the comparison was higher or lower than the base.
# - Single neurons from seven microelectrodes in the inferior convexity of the prefrontal cortex
#   (PFC), left hemisphere of three monkeys and right hemisphere of two (Methods).
# - Stimulus set A (first three monkeys), base>comparison in Hz, read from Figure 1b: 10>18, 14>22,
#   18>26, 18>10, 22>30, 22>14, 26>34, 26>18, 30>22, 34>26. 493 neurons judged task-related during
#   recording, 318 of them monotonic in the delay, 260 of those studied with a fixed 3-s delay, and
#   43 also with a 6-s delay.
# - Stimulus set B (a fourth monkey), read from Figure 1c: 10>18, 10>6, 14>22, 14>8, 18>26, 18>10,
#   24>32, 24>16, 30>38, 30>22, 34>44, 34>26. The axis has no tick at 24, 8, 16, 32 or 44 Hz; these
#   are read from the positions of the boxes. 123 neurons judged task-related, 85 monotonic.
# - The paper gives no monkey numbers and does not say which hemisphere the fourth monkey's data
#   come from.
#
# From the dataset's description only (no data file was opened): it holds PFC recordings of two
# monkeys, 14 and 15, both with base frequencies 10, 14, 18, 24, 30 and 34 Hz, each paired with a
# higher and a lower comparison. That is the design of set B, not of set A. The description also
# names Brody et al. 2003 as an original publication. Each claim below names the stimulus set its
# numbers come from. A set A number is not to be judged on set B data.
#
# The paper reports no test or interval whose result is a finding. Its P < 0.01 and Q > 0.05 select
# time points, so they are in the criteria and no claim has a statistics field. Tolerances are 10%
# of the reported value unless a criterion gives another reason.
#
# The method that marks a neuron as monotonic is written once, in full, with its open details and
# their readings, in the criterion of setb-monotonic-fraction ("the marking procedure"). Other
# criteria refer to it.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-22, protocol as stated in docs/protocol.md.
schema_version: 2
paper: doi:10.1038/20939
claims:
- id: fig1b-seta-performance
  statement: With stimulus set A the monkeys discriminated every base and comparison pair well, with
    91 to 97% correct trials per pair.
  source: Figure 1b (numbers in the boxes) and Figure 1 legend
  quote: Each grey box indicates a base frequency/comparison frequency stimulus pair used; the number
    inside the box indicates overall per cent correct trials for that base/comparison pair.
  expected:
  - {quantity: correct trials at base 10 and comparison 18 Hz, value: 91, tolerance: 9.1, unit: "%"}
  - {quantity: correct trials at base 14 and comparison 22 Hz, value: 92, tolerance: 9.2, unit: "%"}
  - {quantity: correct trials at base 18 and comparison 26 Hz, value: 95, tolerance: 9.5, unit: "%"}
  - {quantity: correct trials at base 22 and comparison 30 Hz, value: 96, tolerance: 9.6, unit: "%"}
  - {quantity: correct trials at base 26 and comparison 34 Hz, value: 94, tolerance: 9.4, unit: "%"}
  - {quantity: correct trials at base 18 and comparison 10 Hz, value: 96, tolerance: 9.6, unit: "%"}
  - {quantity: correct trials at base 22 and comparison 14 Hz, value: 96, tolerance: 9.6, unit: "%"}
  - {quantity: correct trials at base 26 and comparison 18 Hz, value: 97, tolerance: 9.7, unit: "%"}
  - {quantity: correct trials at base 30 and comparison 22 Hz, value: 96, tolerance: 9.6, unit: "%"}
  - {quantity: correct trials at base 34 and comparison 26 Hz, value: 91, tolerance: 9.1, unit: "%"}
  criterion: Set A trials only. Per pair, correct trials over all trials with a recorded answer. The
    legend says "overall" and no more, so there are two readings, (a) all trials of all recording
    sessions pooled, the closer to the word "overall", and (b) the mean over sessions of each
    session's per cent correct. Reproduced when all ten pairs are within tolerance under one
    reading, partially reproduced when at least five are, not reproduced otherwise.
- id: fig1c-setb-performance
  statement: With stimulus set B performance was 82 to 95% correct per base and comparison pair.
  source: Figure 1c (numbers in the boxes) and Figure 1 legend
  quote: Each grey box indicates a base frequency/comparison frequency stimulus pair used; the number
    inside the box indicates overall per cent correct trials for that base/comparison pair.
  expected:
  - {quantity: correct trials at base 10 and comparison 18 Hz, value: 82, tolerance: 8.2, unit: "%"}
  - {quantity: correct trials at base 14 and comparison 22 Hz, value: 89, tolerance: 8.9, unit: "%"}
  - {quantity: correct trials at base 18 and comparison 26 Hz, value: 85, tolerance: 8.5, unit: "%"}
  - {quantity: correct trials at base 24 and comparison 32 Hz, value: 89, tolerance: 8.9, unit: "%"}
  - {quantity: correct trials at base 30 and comparison 38 Hz, value: 94, tolerance: 9.4, unit: "%"}
  - {quantity: correct trials at base 34 and comparison 44 Hz, value: 95, tolerance: 9.5, unit: "%"}
  - {quantity: correct trials at base 10 and comparison 6 Hz, value: 93, tolerance: 9.3, unit: "%"}
  - {quantity: correct trials at base 14 and comparison 8 Hz, value: 91, tolerance: 9.1, unit: "%"}
  - {quantity: correct trials at base 18 and comparison 10 Hz, value: 94, tolerance: 9.4, unit: "%"}
  - {quantity: correct trials at base 24 and comparison 16 Hz, value: 90, tolerance: 9.0, unit: "%"}
  - {quantity: correct trials at base 30 and comparison 22 Hz, value: 89, tolerance: 8.9, unit: "%"}
  - {quantity: correct trials at base 34 and comparison 26 Hz, value: 82, tolerance: 8.2, unit: "%"}
  criterion: Set B trials only. Per pair, correct trials over all trials with a recorded answer. The
    readings of "overall" are (a) all trials of all recording sessions pooled and (b) the mean over
    sessions. The paper recorded set B from one monkey, which it does not identify, so when the data
    hold set B from more than one monkey the values are given for each alone and for all together,
    each a reading. The frequencies 24, 8, 16, 32 and 44 Hz are read from box positions; a pair in
    the data within 1 Hz of a listed one is taken as that pair. Reproduced when all twelve pairs are
    within tolerance under one reading, partially reproduced when at least six are, not reproduced
    otherwise.
- id: seta-motor-probability
  statement: In set A the base frequency predicts the motor act. The probability P that the correct
    answer is "comparison lower than base" rises monotonically with base frequency, from 0 at 10 and
    14 Hz to 1 at 30 and 34 Hz.
  source: Main text, page 472, paragraph beginning "Were PFC neurons of the inferior convexity"; Figure 1b
  quote: P is a monotonic function of the base frequency, ranging from 0 (base frequencies 10 and 14 Hz)
    to 1 (base frequencies 30 and 34 Hz)
  expected:
  - {quantity: P at base 10 and 14 Hz, value: 0, tolerance: 0}
  - {quantity: P at base 30 and 34 Hz, value: 1, tolerance: 0}
  criterion: Set A trials only. P per base frequency is the share of trials whose comparison is lower
    than the base, as the paper defines it. The tolerance is zero because the values follow from
    the pairs in Figure 1b. Reproduced when the values match and P never falls as the base rises.
- id: setb-motor-probability
  statement: In set B the base frequency carries no information about the motor act. The probability
    P that the correct answer is "comparison lower than base" is 0.5 for every base frequency.
  source: Main text, page 472, paragraph beginning "Were PFC neurons of the inferior convexity"; Figure 1c
  quote: This is a stimulus set specifically designed so that P was constant at 0.5 for each base
    frequency. Thus, the base stimulus frequency carried no information about the required motor act.
  expected:
    quantity: P at each base frequency
    value: 0.5
    tolerance: 0.05
  criterion: Set B trials only. P is the share of trials whose comparison is lower than the base. The
    readings are (a) over the pairs of the set, each counted once, and (b) over the trials
    presented, pooled over sessions. Reproduced when P is within tolerance at every base frequency
    under one reading, partially reproduced when it is at more than half of them.
- id: seta-monotonic-fraction
  statement: With set A, 318 of 493 neurons with task-related responses (65%) had delay period
    firing rates that varied as a monotonic function of the base stimulus frequency.
  source: Main text, page 471, paragraph beginning "With the first three monkeys"
  quote: 318 neurons (65%) were found, based on off-line statistical tests, to have discharge rates
    during the delay period that varied as a monotonic function of the frequency of the base stimulus
  expected:
    quantity: fraction of task-related neurons marked monotonic in the delay, set A
    value: 0.65
    tolerance: 0.065
  criterion: Set A neurons only. The marking procedure of setb-monotonic-fraction, with its readings,
    over each neuron's whole delay period. The denominator is the neurons "judged during recording to
    have task-related responses", a judgement the paper does not describe; see that criterion.
    Reproduced when the fraction is within tolerance, partially reproduced when it is outside but
    more than half of the neurons are marked, not reproduced otherwise.
- id: seta-sign
  statement: Of the 318 monotonic neurons of set A, 160 (50%) were positive monotonic, 141 (44%)
    negative monotonic, and 17 (5%) changed sign during the delay.
  source: Main text, page 471, paragraph beginning "With the first three monkeys"; Figure 2
  quote: Some of them discharged most weakly after stimulation with the lowest base frequency, and
    increased their firing rates steadily for increasing base frequencies ... Others had discharge
    rates that varied in the opposite direction ... A minority of the neurons ... changed the sign of
    their signal during the delay period
  expected:
  - {quantity: fraction of monotonic neurons that are positive, value: 0.5, tolerance: 0.05}
  - {quantity: fraction of monotonic neurons that are negative, value: 0.44, tolerance: 0.044}
  - {quantity: fraction of monotonic neurons that change sign, value: 0.05, tolerance: 0.005}
  criterion: Set A neurons marked by the marking procedure. A neuron is positive when the slope of the
    linear fit is positive at all its significantly monotonic delay times, negative when it is
    negative at all of them, and sign-changing when both occur ("positive monotonic at one time and
    negative monotonic at a different time"). Reproduced when all three fractions are within
    tolerance, partially reproduced when positive and negative neurons are each at least a third of
    the total and sign-changing neurons are the smallest group.
  depends_on:
  - seta-monotonic-fraction
- id: seta-fit-shape
  statement: With set A the delay firing rate was well described as a linear function of base
    frequency 40% of the time, best described by a soft sigmoid 21% of the time and by a hard
    sigmoid 39% of the time, so encoding was most often smoothly graded.
  source: Main text, page 471, paragraph beginning "With the first three monkeys", continued on page 472
  quote: Forty per cent of the time the neuronal firing rate was well described as a linear function of
    the base stimulus frequency; 21% of the time it was best described as a ‘soft’ sigmoid function,
    and 39% of the time it was best described as
  expected:
  - {quantity: share of monotonic time best fit as linear, value: 0.4, tolerance: 0.04}
  - {quantity: share of monotonic time best fit as soft sigmoid, value: 0.21, tolerance: 0.021}
  - {quantity: share of monotonic time best fit as hard sigmoid, value: 0.39, tolerance: 0.039}
  criterion: Set A neurons. The shape procedure and readings of setb-smooth-shape. Reproduced when all
    three shares are within tolerance, partially reproduced when linear and soft sigmoid together
    exceed half of the time ("most often in a smoothly graded fashion"), not reproduced otherwise.
  depends_on:
  - seta-monotonic-fraction
- id: fig2-example-neurons
  statement: Example neurons show delay firing that rises (positive) or falls (negative) with base
    frequency, and their mean rates over the entire delay are fitted by a soft sigmoid.
  source: Figure 2a to 2f and legend
  quote: Mean firing rates, averaged across the entire delay period. ... Thick grey lines are ‘soft’
    sigmoid fits to the data
  criterion: The two neurons were recorded with set A (seven base frequencies are drawn) and the paper
    does not identify them. The claim is tested as one of existence, on the measure of Figure 2e and
    2f. Per neuron, the mean and s.e.m. over trials of the firing rate over the entire delay, per
    base frequency, with the linear fit, the sigmoid fit and the thresholds of the marking procedure
    (slope P < 0.01, sigmoid Q > 0.05) and the soft sigmoid definition of setb-smooth-shape.
    Reproduced when at least one positive and one negative neuron meet both thresholds with a soft
    sigmoid, partially reproduced when only one sign does. The numbers of such neurons are reported.
    Set B neurons can show the same but are not the paper's examples, and the notes must say which
    were used.
- id: seta-timing-groups
  statement: Of the 260 monotonic neurons of set A studied with a fixed 3-s delay, 89 (34%) were
    early (signal in the first but not the last second), 60 (23%) persistent (signal in all three
    seconds), 85 (33%) late (signal in the last but not the first second) and 26 (10%) fitted none
    of these groups.
  source: Main text, page 472, paragraph beginning "Response characteristics during the delay period";
    Figure 3a to 3f
  quote: Most neurons could be described as falling into three main groups, illustrated in Fig. 3. ‘Early’
    neurons (Fig. 3a, b) carried a signal about the base stimulus frequency during the first second,
    but not during the last second, of the delay period ... ‘Persistent’ neurons ... carried a signal
    about the base stimulus during all three seconds of the delay period ... Finally, ‘late’ neurons
    ... carried a signal about the base stimulus during the last second, but not during the first
    second, of the delay period
  expected:
  - {quantity: fraction early, value: 0.34, tolerance: 0.034}
  - {quantity: fraction persistent, value: 0.23, tolerance: 0.023}
  - {quantity: fraction late, value: 0.33, tolerance: 0.033}
  - {quantity: fraction in none of the three groups, value: 0.1, tolerance: 0.01}
  criterion: Set A neurons marked by the marking procedure in runs with a fixed 3-s delay. The grouping
    rule is that of setb-timing-groups. Reproduced when all four fractions are within tolerance,
    partially reproduced when each of the three main groups is larger than the unassigned group.
  depends_on:
  - seta-monotonic-fraction
- id: fig3af-both-signs-per-group
  statement: Each timing group, early, persistent and late, contains both positive and negative
    monotonic neurons.
  source: Figure 3a to 3f and legend
  quote: a, c, e, Positive monotonic neurons. b, d, f, Negative monotonic neurons.
  criterion: The paper shows one neuron per group and sign and does not identify them, so the claim is
    one of existence. Neurons marked by the marking procedure in runs with a fixed 3-s delay, grouped
    as in setb-timing-groups and signed as in seta-sign. The legend does not name the stimulus set;
    each set in the data is reported apart. Reproduced when all six combinations of group and sign
    have at least one neuron, partially reproduced when four or five do.
- id: fig3g-signal-time-course
  statement: The number of neurons carrying a significant monotonic signal falls after the start of
    a fixed 3-s delay and rises markedly towards its end, with a maximum of 105 in the first second,
    a minimum of 45 in the middle second and a maximum of 106 in the last second.
  source: Figure 3g and legend; main text, page 472, paragraph beginning "Response characteristics during
    the delay period"
  quote: A decrease following the beginning of the delay period is followed by a marked rise towards its
    end, reflecting the large number of ‘late’ neurons.
  expected:
  - {quantity: maximum share of neurons with signal in the first second (105 of 260), value: 0.404, tolerance: 0.04}
  - {quantity: minimum share of neurons with signal in the middle second (45 of 260), value: 0.173, tolerance: 0.017}
  - {quantity: maximum share of neurons with signal in the last second (106 of 260), value: 0.408, tolerance: 0.041}
  criterion: Per time bin of the delay, the number of neurons with a significantly monotonic time in the
    bin, by the marking procedure, in fixed 3-s delay runs; a neuron may count in more than one bin
    (legend). The paper prints counts. They are given here as shares of the 260 monotonic neurons
    studied with a fixed 3-s delay, the reader's denominator, so that a dataset with another number
    of neurons can be compared; the counts are reported too. The bin width is not stated and the
    drawn steps are about 0.1 s wide, so 0.1 s is used, with 0.05 s as a variant. The 260 neurons are
    those of set A, but the legend says only "recorded neurons", so (a) set A alone and (b) all
    neurons with a fixed 3-s delay are the readings. Set B alone is shown as a variant, never as the
    paper's population. Reproduced when the three shares are within tolerance under one reading,
    partially reproduced when the maxima of the first and last seconds both exceed the minimum of
    the middle second by at least half of that minimum, not reproduced otherwise.
- id: late-neurons-scale-with-delay
  statement: In the 43 neurons also studied with a 6-s delay, the time at which late neurons carry
    their strongest signal about the base stimulus is not locked to the start of the delay but shifts
    in proportion to the length of the delay.
  source: Main text, page 472, paragraph beginning "Forty-three of the neurons" (given as unpublished
    results)
  quote: the time at which ‘late’ neurons carry the strongest signal about the base stimulus is not
    locked to the beginning of the delay period, but shifts in proportion to the length of the delay
    period, thus anticipating its end
  criterion: Neurons recorded with both a 3-s and a 6-s delay and late in the 3-s runs (rule of
    setb-timing-groups). The paper shows no data and does not define "strongest signal". The readings
    are the delay time at which (a) the slope of the linear fit divided by its standard error, the
    quantity its Methods test, is largest in absolute value, and (b) the slope itself is largest in
    absolute value. Per neuron, the ratio of this time in the 6-s runs to that in the 3-s runs; 1
    means locked to the start of the delay and 2 means proportional. Reproduced when the median ratio
    is nearer 2 than 1, partially reproduced when it is above 1 but nearer 1. The paper gives no test
    and no number of late neurons among the 43.
- id: setb-monotonic-fraction
  statement: With set B, in which the base frequency does not predict the motor act, 85 of 123
    neurons with task-related responses (69%) still had delay firing rates that were significantly
    monotonic functions of the base stimulus frequency.
  source: Main text, page 472, paragraph beginning "Were PFC neurons of the inferior convexity"
  quote: 85 neurons (69%) had firing rates during the delay period that were significantly monotonic
    functions of the base stimulus frequency
  expected:
    quantity: fraction of task-related neurons marked monotonic in the delay, set B
    value: 0.69
    tolerance: 0.069
  criterion: |-
    Set B neurons only.
    THE MARKING PROCEDURE (Methods, Data analysis). Each trial's spike train is convolved with a gaussian kernel, sigma 150 ms in the delay and 50 ms in stimulus periods, each period computed separately from the others and corrected for edge effects. At each time point, the mean and s.e.m. over trials of the density are taken per base frequency. A line is fitted to the means against base frequency and the significance of its slope is computed from the standard errors. The chi-squared goodness-of-fit probability Q is computed for the linear fit and for a sigmoidal fit. A time is significantly monotonic when the slope differs from zero at P < 0.01 and the linear fit, the sigmoidal fit or both have Q > 0.05. A neuron with significantly monotonic times in the delay is marked monotonic. The Methods state no minimum duration and no correction over time points, so one time point is enough. The delay runs from the end of the base stimulus to the start of the comparison.
    OPEN DETAILS that could change the outcome. The first reading of each is the main one, and the others are run one at a time against it.
    (1) Trials. The paper does not say whether error trials were used. (a) all trials, as no exclusion is stated; (b) correct trials only.
    (2) Slope test. The Methods say only "from the standard errors", citing Ross and Numerical Recipes. (a) least squares weighted by 1/s.e.m. squared, the slope over its standard error propagated from the s.e.m. values, two-sided against the normal distribution; (b) a t test on the residuals of the line through the means, with number of base frequencies minus 2 degrees of freedom.
    (3) "Linear (2 degrees of freedom)" and "sigmoidal (4 degrees of freedom)". (a) the numbers of fitted parameters, so that Q uses the number of base frequencies minus 2 and minus 4; (b) literally the degrees of freedom of the chi-squared distribution, 2 and 4.
    (4) Conditions with zero s.e.m. (no spikes near that time in any trial), for which chi-squared is undefined. The paper is silent. (a) the time point is not marked; (b) the condition is left out of the fit at that time.
    (5) Neurons. "Judged during recording to have task-related responses" is a judgement by the experimenters that cannot be repeated. (a) all set B neurons in the dataset, or those it flags as task-related if it has such a flag; (b) neurons whose firing rate in the base, delay or comparison period differs from the rate before the base stimulus, a stand-in that the paper does not give, to show how the denominator matters. No minimum number of trials is stated; at least two per base frequency are needed for an s.e.m., and neurons with fewer are dropped and counted.
    (6) Monkey. The paper has set B from one monkey, not identified. When the data hold set B from several, each alone and all together are readings. No reading is preferred by the paper, but the number of neurons (123) is reported beside each.
    STANDARD CHOICES, said to be such. The sigmoid is a four-parameter logistic function (baseline, amplitude, midpoint, width), as the paper gives no formula beyond its 4 degrees of freedom. The edge correction divides by the kernel's mass inside the period. The time step is 10 ms, with 50 ms as a variant.
    Because the paper states a false-positive rate, the shuffle of shuffle-false-positive-rate is run for the main reading and reported with this claim.
    OUTCOME. Reproduced when the fraction is within tolerance, partially reproduced when it is outside but more than half of the neurons are marked, not reproduced otherwise.
- id: setb-sign
  statement: Of the 85 monotonic neurons of set B, 59 (69%) were positive monotonic, 25 (29%)
    negative monotonic, and one changed sign during the delay.
  source: Main text, page 472, paragraph beginning "Were PFC neurons of the inferior convexity"
  quote: Fifty-nine of these (69%) were positive monotonic, and 25 (29%) were negative monotonic (one
    neuron changed sign during the delay period).
  expected:
  - {quantity: fraction of monotonic neurons that are positive, value: 0.69, tolerance: 0.069}
  - {quantity: fraction of monotonic neurons that are negative, value: 0.29, tolerance: 0.029}
  criterion: Set B neurons marked by the marking procedure, signed as in seta-sign. The one sign-changing
    neuron (1 of 85) has no expected value because 10% of one neuron is no usable tolerance; the
    number is reported. Reproduced when both fractions are within tolerance, partially reproduced
    when positive neurons outnumber negative ones and sign-changing neurons are the smallest group.
  depends_on:
  - setb-monotonic-fraction
- id: setb-timing-groups
  statement: With set B, 38% of the monotonic neurons were early, 35% persistent and 19% late.
  source: Main text, page 472, paragraph beginning "Were PFC neurons of the inferior convexity"
  quote: Thirty-eight per cent of the neurons were classified as ‘early’, 35% as ‘persistent’ and 19% as
    ‘late’.
  expected:
  - {quantity: fraction early, value: 0.38, tolerance: 0.038}
  - {quantity: fraction persistent, value: 0.35, tolerance: 0.035}
  - {quantity: fraction late, value: 0.19, tolerance: 0.019}
  criterion: Set B neurons marked by the marking procedure. Grouping rule (main text, page 472). Early
    has signal in the first second of the delay and not in the last; persistent has signal in all
    three seconds; late has signal in the last second and not in the first; any other marked neuron is
    unassigned. "Signal during a second" is taken as at least one significantly monotonic time within
    it. The text does not say so, but the persistent examples settle it, since the significance bar
    of Figure 3c stops before the end of the delay and that of Figure 3d starts after about 0.4 s, so
    signal throughout was not required. The groups are defined for a 3-s delay, so only 3-s delay
    runs are used. "Of the neurons" has two readings for the denominator, (a) the monotonic neurons
    with a fixed 3-s delay, as for set A, and (b) all 85 monotonic neurons of set B. Reproduced when
    all three fractions are within tolerance under one reading, partially reproduced when early,
    persistent and late rank in that order and together hold more than half of the neurons.
  depends_on:
  - setb-monotonic-fraction
- id: setb-smooth-shape
  statement: With set B the delay responses were smooth functions (linear or soft sigmoid) of the
    base frequency 69% of the time.
  source: Main text, page 472, paragraph beginning "Were PFC neurons of the inferior convexity"
  quote: per cent of the time the responses were smooth functions (linear or soft sigmoid) of the base
    frequency
  expected:
    quantity: share of monotonic time best fit as linear or soft sigmoid
    value: 0.69
    tolerance: 0.069
  criterion: |-
    Set B neurons marked by the marking procedure.
    THE SHAPE PROCEDURE (Methods, Data analysis). Each significantly monotonic delay time is linear or sigmoidal according to which fit has the higher Q. A sigmoid is soft when it is "approximately linear over at least half the range of base stimulus frequencies" and hard otherwise.
    OPEN DETAILS that could change the outcome.
    (1) "Approximately linear" has no numerical rule in the paper. Two operational readings, neither of them the paper's, are the part of the base range where (a) the sigmoid's slope is at least half its maximum, and (b) the sigmoid departs from the tangent at its midpoint by at most 5% of its amplitude. The sigmoid is soft when that part covers at least half the range from the lowest to the highest base frequency.
    (2) "Per cent of the time" is read as (a) the share of all significantly monotonic delay times, pooled over neurons, the closer to the words, or (b) the mean over neurons of each neuron's share.
    The readings of the degrees of freedom in the marking procedure also bear on Q and are run here.
    OUTCOME. Reproduced when the share is within tolerance, partially reproduced when it is outside but above half, not reproduced otherwise. The linear, soft and hard shares are reported apart. When the readings of (1) give different outcomes, the paper supports neither over the other, and the claim is for the author to judge under the protocol's rule on underspecified methods.
  depends_on:
  - setb-monotonic-fraction
- id: setb-encodes-base-not-motor
  statement: Monotonic delay activity, including that of late neurons, is present when the base
    frequency carries no information about the coming motor act, so these neurons can encode the
    remembered base stimulus and not only an anticipated motor act.
  source: Main text, page 472, paragraphs beginning "Were PFC neurons of the inferior convexity" and "The
    conclusion that some monotonic neurons"
  quote: The conclusion that some monotonic neurons can encode the base stimulus frequency applied to all
    monotonic neuron types, including ‘late’ neurons.
  criterion: Set B neurons. The paper's argument is that monotonic neurons, late ones among them, are
    found with set B; it reports no test beyond the marking procedure and the shuffle of its Methods.
    The share of analysed neurons marked monotonic, and the share marked monotonic and late (rule of
    setb-timing-groups), are compared with the same two shares after the base labels are shuffled
    among the trials of every analysed neuron. Reproduced when both shares exceed their shuffled
    values, partially reproduced when only the first does, not reproduced otherwise. That P is 0.5
    for each base frequency is checked by setb-motor-probability.
  depends_on:
  - setb-motor-probability
  - setb-monotonic-fraction
- id: shuffle-false-positive-rate
  statement: After the base frequency labels were shuffled among the trials of each of the 318
    monotonic neurons, only 13 were marked monotonic again, a chance rate of about 0.04.
  source: Methods, Data analysis, last three sentences
  quote: Upon re-analysis, only 13 of the shuffled neurons were marked as significantly monotonic. Thus,
    the net probability of marking a neuron as monotonic by chance was approximately
  expected:
    quantity: fraction of shuffled monotonic neurons marked monotonic
    value: 0.04
    tolerance: 0.022
  criterion: The neurons marked monotonic by the marking procedure, each with its base frequency labels
    shuffled once among its trials and analysed again in the same way. The tolerance is the 95%
    sampling error of 13 of 318 (1.96 times 0.011), because 10% of the value is less than two
    neurons. The paper's 318 neurons are those of set A. The rate describes the marking procedure, so
    it is computed for whichever stimulus set the data hold, and the notes say which. Reproduced when
    the fraction is within tolerance. A rate far from the paper's means that the marking procedure
    differs from the paper's, which bears on every claim that uses it.
- id: firing-depends-on-time
  statement: The delay firing rate of many neurons depended on elapsed time as well as on the
    memorized stimulus.
  source: Main text, page 473, first paragraph; Figures 2b and 3
  quote: the firing rate of many neurons during the delay period was not only a function of the memorized
    stimulus but also a function of time
  criterion: Neurons marked by the marking procedure in runs with a fixed 3-s delay, each stimulus set
    apart. The paper gives no test and no count. Its evidence is the change over the delay seen in
    Figures 2b and 3, so the readings are (a) the firing rate itself changes, judged per neuron by a
    paired Wilcoxon signed-rank test over trials of the rate in the first against the last second of
    the delay, at the paper's threshold of P < 0.01 (the test is a standard choice, not the paper's),
    and (b) the signal changes, meaning that the neuron is early, late or unassigned and not
    persistent by the rule of setb-timing-groups. "Many" is taken from the paper's own usage as at
    least 23% of the neurons, the smallest group it calls a main one, while 10% is "a smaller number".
    Reproduced when the share reaches 23%, partially reproduced between 10 and 23%, not reproduced
    below 10%.
- id: inferior-convexity-only
  statement: In pilot recordings around the principal sulcus of the left PFC of the first monkey,
    neurons that responded during the task were found only in the inferior convexity.
  source: Main text, page 471, paragraph beginning "In pilot experiments with the first monkey"; Figure 1d
  quote: We found neurons which responded during the task only in the inferior convexity of the PFC
  criterion: Needs the pilot recordings outside the inferior convexity, with their sites. The paper does
    not say how a response was judged in them, nor how many neurons or sites were tried. If such
    recordings and sites are in the data, the marking procedure is applied to neurons by site.
    Reproduced when the share marked monotonic outside the inferior convexity is no higher than the
    shuffled rate and the share inside it is higher.
- id: s2-early-like-neurons
  statement: Neurons in the second somatosensory cortex responded like early PFC neurons, encoding
    the base frequency monotonically and carrying the signal into the early part of the delay.
  source: Main text, page 473, first paragraph (cites ref. 20, a meeting abstract)
  quote: we found neurons in the second somatosensory cortex that responded in a manner similar to ‘early’
    neurons, encoding the base stimulus frequency monotonically in their firing rates, and carrying
    signal into the early part of the delay period
  criterion: Needs recordings from the second somatosensory cortex in the same task, which the paper
    cites without a count, a method or a deposit. If they are available, the marking procedure and
    the rule of setb-timing-groups are applied to them. Reproduced when early neurons are found in a
    share above that after the base labels are shuffled.
- id: s1-no-delay-response
  statement: Many neurons in the primary somatosensory cortex responded during the stimulus periods,
    but none did so during the delay period.
  source: Main text, page 473, first paragraph (cites refs 1 and 20)
  quote: Although many neurons in the primary somatosensory cortex responded during the stimulus periods,
    none did so during the delay period
  criterion: A claim of absence that needs recordings from the primary somatosensory cortex in the same
    task, which the paper cites without a count, a test or a deposit. The only test the paper
    describes is the marking procedure. If such recordings are available, it is applied to their delay
    period. Reproduced when the share marked monotonic in the delay is no higher than after the base
    labels are shuffled, not reproduced when it is higher.
E
python tools/claims_check.py claims/romo-1999.yaml paper/10.1038-20939.txt; grep -n "—\|–" claims/romo-1999.yaml; grep -niw rather claims/romo-1999.yaml; python -c "
import yaml;d=yaml.safe_load(open('claims/romo-1999.yaml'));c=d['claims'];ids={x['id'] for x in c}
print(len(c),[sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')],[q for x in c for q in x.get('depends_on',[]) if q not in ids])"; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/romo-1999.yaml` with 22 claims, and the quote checker reports 0 problems.

**Text read:** the version of record (Nature 399, 470-473), all four pages including the Methods. The paper cites no supplement and links no code. I read Figures 1b, 1c and 3 from the PDF because the text garbles them. I opened no data files, only the dataset's description.

**Counts**

| | Claims |
|---|---|
| Total | 22 |
| With a quote | 22 |
| With a criterion | 22 |
| With expected values | 14 |
| With statistics | 0 |

No claim has statistics because the paper reports no test whose result is a finding. Its P < 0.01 and Q > 0.05 only select time points.

**Details the paper leaves open, and the readings named**
- **Trials:** all trials, or correct trials only.
- **Slope test:** a fit weighted by the standard errors with a normal test, or a t test on the residuals.
- **"2" and "4 degrees of freedom":** the number of fitted parameters, or the degrees of freedom of the chi-squared itself.
- **Conditions with zero s.e.m.:** the time point is not marked, or the condition is left out of the fit.
- **"Task-related" neurons:** all deposited or flagged neurons, or a stand-in test on firing rates that is not the paper's.
- **The set B monkey, which is not identified:** each monkey alone, or all together.
- **"Approximately linear" (soft or hard sigmoid):** two working rules, neither from the paper. This is the weakest point and may block the claims about fit shape.
- **"Per cent of the time":** pooled over neurons, or the mean per neuron.
- **"Overall" per cent correct:** pooled trials, or the mean over sessions.
- **P in set B (chance that "lower" is correct):** counted over stimulus pairs, or over trials.
- **Denominator of the set B timing groups:** neurons with a 3-s delay, or all 85.
- **Population in Figure 3g:** set A only, or all neurons with a 3-s delay.
- **"Strongest signal":** the largest slope over its standard error, or the largest slope.
- **"Function of time":** a change in firing rate, or a change in signal. "Many" is taken as at least 23%, from the paper's own usage.

The sigmoid formula, edge correction, time step and 0.1-s bins are standard choices and are labelled as such.

**My own readings to check**
- The Figure 3g counts are given as shares of 260 neurons, a denominator I inferred.
- The shuffle rate has a tolerance of 0.022, from sampling error, not the usual 10%.
- "Signal during a second" means at least one significant time in it, based on the bars in Figures 3c and 3d.

**Missing from the paper**
- Monkey numbers, and the identity of the example neurons.
- The data behind the 6-s delay result, which is given as unpublished.
- Counts and data for the pilot recordings and the two somatosensory areas.

**Fit with the dataset:** its description lists base frequencies of 10, 14, 18, 24, 30 and 34 Hz for both monkeys, each paired with a higher and a lower comparison. That is the set B design, so the claims that rest on set A may not be testable. The file says set A numbers must not be judged on set B data.

## End of run

16 turns, 3 minutes, $1.43 at API prices, result: success.
