# feierstein-2006 · claims · run 51051160111

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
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
[... 301 more lines not kept]
```

**Agent calls Bash**

```bash
cat tools/claims_check.py; grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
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
cat paper/ofc-1.data-description.txt; ls -la paper; cat schemas/claims.schema.json; ls claims | grep -i -E 'feier|ofc'
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2006.06.032.txt",
 "limit": 950
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2006.06.032.txt",
 "offset": 951
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -75 claims/asari-2009.yaml; grep -n 'criterion' -A14 claims/asari-2009.yaml | head -60; cat papers/datasets/feierstein-2006.yaml; ls tools; cat docs/style* 2>/dev/null | head -30
```

```
# Claims for Asari & Zador (2009), J Neurophysiol 102:2638-2656, on CRCNS ac-1.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-10,
# protocol pilot-14 as stated in docs/protocol.md. The writer did not look at the dataset's data or
# files; only its description on crcns.org (paper/ac-1.data-description.txt) was read.
#
# Text read: the version of record, as a text extraction of the publisher's PDF (PyMuPDF), with
# the PDF. The extraction garbles some symbols (Greek letters, "<", ">", "~", "=" and "+/-" print
# as a replacement glyph); they were read from context, and quotes are cut around them. The PDF
# pages could not be rendered in this run, so figure axes were not read; every value used here is
# printed in the text or a legend. The online supplement (Supplemental Figures S1 to S10) was not
# supplied and was not read. The main findings rest on the main-text Figures 2 to 9 and their
# legends; the supplement holds example traces (S2 to S10) and the "silence probe" analysis (S1),
# whose one claim (figs1-silence-probe) is quoted from the Methods only.
#
# Code read: none. The paper links no code; it says all analysis was done in MATLAB.
#
# Data the paper used. Long-Evans rats, 20 to 28 days old, anesthetized with ketamine and
# medetomidine; in vivo blind patch recordings sampled at 10 kHz.
# - A1 current clamp (whole cell): 194 cells in 139 animals, of which 123 met the analysis
#   criterion (at least 4 repeats of a probe tested with at least 2 conditioning stimuli). By
[... 177 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2006.06.032.pdf",
 "pages": "6-8"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuron.2006.06.032.pdf",
 "pages": "2"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -c "
import fitz,os
d=fitz.open('paper/10.1016-j.neuron.2006.06.032.pdf')
for i in (1,4,5,6,7):
    d[i].get_pixmap(dpi=130).save(os.environ['TMPDIR']+f'/p{i+1}.png')
s=fitz.open('paper/10.1016-j.neuron.2006.06.032.supp.pdf')
for i in (13,14): s[i].get_pixmap(dpi=90).save(os.environ['TMPDIR']+f'/s{i+1}.png')
"; echo $TMPDIR; python -c "import fitz" 2>&1; which mutool gs convert; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python -m pip install -q --target "$TMPDIR/pylib" pymupdf 2>&1 | tail -3; PYTHONPATH=$TMPDIR/pylib python -c "
import fitz,os
d=fitz.open('paper/10.1016-j.neuron.2006.06.032.pdf')
for i in (1,4,5,6,7):
    d[i].get_pixmap(dpi=130).save(os.environ['TMPDIR']+f'/p{i+1}.png')
s=fitz.open('paper/10.1016-j.neuron.2006.06.032.supp.pdf')
for i in (10,13): s[i].get_pixmap(dpi=90).save(os.environ['TMPDIR']+f'/s{i+1}.png')
"; ls $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p6.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p7.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s11.png"
}
```

Result: no output.

**Agent**

Rendering worked. I'll zoom in on the panels where I need detail: Figures 3C, 4C, 6D, 7 and S4.

**Agent calls Bash**

```bash
PYTHONPATH=$TMPDIR/pylib python -W ignore -c "
import pymupdf as f,os
T=os.environ['TMPDIR']
d=f.open('paper/10.1016-j.neuron.2006.06.032.pdf')
def c(i,r,n,z=4):
    p=d[i]; w,h=p.rect.width,p.rect.height
    p.get_pixmap(matrix=f.Matrix(z,z),clip=f.Rect(r[0]*w,r[1]*h,r[2]*w,r[3]*h)).save(T+'/'+n)
d[3].get_pixmap(dpi=130).save(T+'/p4.png')
c(5,(.66,.34,.95,.5),'z6d.png',5)
c(4,(.48,.28,.7,.43),'z4c.png',5)
c(6,(.12,.09,.68,.24),'z7.png',4)
s=f.open('paper/10.1016-j.neuron.2006.06.032.supp.pdf')
s[13].get_pixmap(dpi=100).save(T+'/s14.png')
"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z6d.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z4c.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/z7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s14.png"
}
```

Result: no output.

**Agent**

The paper and figures are fully read, and the paper links no code. Writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/feierstein-2006.yaml <<'EOF'
# Claims for Feierstein, Quirk, Uchida, Sosulski & Mainen (2006), Neuron 51:495-507, on CRCNS ofc-1.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
# only its description on crcns.org (paper/ofc-1.data-description.txt) was read.
#
# Text read: the version of record with its Supplemental Data (16 pages, Figures S1 to S5), as a
# text extraction of the PDFs. The extraction garbles some symbols ("+/-" prints as "6", a minus
# sign as "2", chi as "c", micrometres as "mm"); they were read from the PDF or from context, and
# quotes are cut around them. Figures 1, 3 to 9, S1 and S4 were also read from the rendered PDF.
# A value read off a figure is said to be so where it is used.
#
# Code read: none. The paper links no code; it says all analysis was done in MATLAB.
#
# Data the paper used. Five male Long-Evans rats, tetrode drives (six tetrodes) in left
# orbitofrontal cortex (VLO, LO and AI), 7 to 22 recording sessions per rat, 62 to 452 trials per
# session. 598 well isolated single units (at least 100 spikes, less than 0.5% refractory
# violations, isolation distance of 20 or more), of which 544 wide-spiking units (spike width of
# 260 microseconds or more) are analysed.
# Task: the rat pokes into a central odor port, an odor comes on after 0.2 to 0.5 s, the rat
# leaves the port and goes to the left or right goal port, 57 mm away. Water comes 0.2 to 0.5 s
# after entry for a correct choice, nothing for an error. Variants: two odors (1-hexanol for left,
# caproic acid for right; pentanol and caproic acid in one rat); four or six odors, half for each
# side, with a first block of only two odors; and binary mixtures (100/0, 68/32, 56/44, 44/56,
# 32/68, 0/100), the dominant odor giving the side. Variables needed: spike times, times of odor
# port entry and exit, odor valve opening, goal port entry and exit, water valve opening, odor
# identity, chosen side, correct or error.
# The dataset's description says one rat (P5) had a new pair of odors introduced later in each
# session, not analysed in the paper; those trials are to be left out.
#
# Method details fixed by the paper and used below.
# - Epochs (Experimental Procedures, Epoch Definitions). Stimulus: odor valve opening to odor port
#   exit. Response: odor port exit to goal port entry. Outcome: 500 ms from water valve onset on
#   correct trials, and from the maximum delay (0.5 s after goal port entry; the delay is 0.2 to
#   0.5 s) on error trials. Firing rates over the whole epoch unless stated.
# - Trials (Behavioral Analysis). Error trials are incorrect choices; trials with no choice are out.
# - Preference (Selectivity Analysis). p = 2(ROCarea - 0.5), from -1 to 1; A, left and water are
#   positive. Absolute selectivity is its absolute value. At least ten trials per condition compared.
# - Significance (Supplemental Data, Permutation procedure; Statistics). Firing rates assigned at
#   random to the two groups, 1000 iterations; p is the fraction of random values exceeding the
#   actual value; criterion p < 0.01, no correction for multiple comparisons.
# - Odors (Supplemental Data, Selectivity in multiple-odor and binary mixture experiments). For
#   stimulus selectivity, mixture sessions use pure odor trials only, and multiple-odor sessions
#   only a block with a single pair of odors. For direction and outcome selectivity, all left odors
#   (or left mixture ratios) are pooled, and all right odors.
#
# Details the paper leaves open that several claims share. Claims refer to these by name.
# - SIDEDNESS. "Exceeding" can be taken on absolute selectivity or on signed preference. The paper
#   expects five or six false positives in 544 cells at p < 0.01 (Statistics), a rate of 1% over
#   both signs, which is the test on absolute selectivity. That reading is used. Random values
#   equal to the actual one are counted as exceeding it, so that a silent cell is not called
#   significant; this is a standard choice. Strict exceedance is shown as a variant.
# - DENOMINATOR. The paper gives stimulus, direction and location fractions over all 544 units and
#   does not say what became of units with fewer than ten trials in a condition. Readings: (a) they
#   stay in the denominator as not selective; (b) they are left out of it.
# - TRIALS. Whether a preference uses correct trials only or correct and error trials together is
#   stated for some panels (Figures 4D, 5B, 9B) and not for others. Where it is not, both are run.
# - The narrow-spiking units can be left out only with spike widths. If the units used cannot be
#   sorted by width, that is a deviation to record; the fractions are still compared.
#
# Tolerances. 10% of the value unless said. For fractions resting on few cells (fewer than about
# ten selective cells) 10% is less than one or two cells, and a cell near p = 0.01 changes side with
# the random permutations, so the tolerance is two cells of the paper's denominator.
#
# Disagreements inside the paper. (1) 598 units less the 8% narrow-spiking gives about 550, not 544.
# (2) The text and supplement give 8 of 221 cells whose best regression model includes past
# choices; Figure 7B shows about 203 cells in the current-choice bar, which leaves about 18.
# (3) Cells selective for both location and outcome number 40 in one sentence and 36 in the next.
schema_version: 2
paper: doi:10.1016/j.neuron.2006.06.032
claims:
- id: recorded-units
  statement: The data set held 598 single units from orbitofrontal cortex; 8% were narrow-spiking
    putative interneurons, and the remaining 544 units were analysed.
  source: Results, Task and Recordings, last paragraph; Figure 2C
  quote: The total data set consisted of 598 OFC single units ... In the population of single units
    recorded, 8% were classified as ... narrow spiking, putative interneurons ... In this report we
    focus exclusively on the remaining 544 units
  expected:
  - quantity: single units recorded
    value: 598
    tolerance: 0
  - quantity: units analysed (wide-spiking)
    value: 544
    tolerance: 0
  - quantity: narrow-spiking units, percent of all units
    value: 8
    tolerance: 1.1
    unit: "%"
  criterion: Units that pass the paper's isolation rules (Supplemental Data, Spike sorting), split at
    a spike width of 260 microseconds (Results; Figure 2C). Counts have tolerance 0, as they define
    the sample. The percentage has tolerance 1.1 because the paper's own counts give 54 of 598, or
    9.0%. The measurement of spike width (peak to valley, or width at some height) is not defined
    in the paper; the readings are any width that separates the two groups at 260 microseconds.
    If only one of the counts can be checked, the claim is at most partially reproduced.
- id: tetrode-yield
  statement: Up to ten single units were isolated on a tetrode, 2.8 on average (SD or SEM 2).
  source: Results, Task and Recordings, paragraph 3
  quote: up to ten single units were isolated on individual tetrodes (mean 2.8
  expected:
  - quantity: mean units per tetrode
    value: 2.8
    tolerance: 0.28
  - quantity: most units on one tetrode
    value: 10
    tolerance: 0
  criterion: Units counted per tetrode and session. The paper does not say whether tetrodes with no
    unit enter the mean, or whether the count is over all 598 units or the 544 analysed. All of
    these readings are run; the claim holds when the mean and the maximum match under one.
- id: fig2a-recording-sites
  statement: Recording sites lay in ventrolateral orbitofrontal, lateral orbitofrontal and agranular
    insular cortex, from 3.2 to 4.0 mm anterior to bregma.
  source: Results, Task and Recordings, paragraph 3; Figure 2A
  quote: Recording locations were in three subregions of OFC ... in ventrolateral orbitofrontal (VLO)
    and lateral orbitofrontal (LO) cortex and agranular insular cortex (AI) (Figure 2A)
  criterion: Judged from histology (Supplemental Data, Histology), electrode tracks or lesions placed
    on the atlas. Reproduced when sites are found in all three subregions.
- id: sessions-and-trials
  statement: Rats performed 62 to 452 trials per recording session (227 on average, SD 119), over 7
    to 22 sessions per rat.
  source: Results, Task and Recordings, paragraph 2
  quote: During recordings, animals performed 62 to 452 trials per recording session ... and data were
    collected for 7 to 22 sessions per rat
  expected:
  - quantity: fewest trials in a session
    value: 62
    tolerance: 6.2
  - quantity: most trials in a session
    value: 452
    tolerance: 45.2
  - quantity: mean trials per session
    value: 227
    tolerance: 22.7
  - quantity: fewest sessions in a rat
    value: 7
    tolerance: 0
  - quantity: most sessions in a rat
    value: 22
    tolerance: 0
  criterion: The paper does not define a trial for this count. Readings are (a) all trials started;
    (b) trials with a choice, the only ones counted for accuracy (Behavioral Analysis). The mean is
    given with "n = 5 rats", so it is (i) over all sessions or (ii) over the five rats' means. The
    claim holds when all five numbers match under one combination. The spread is 10% of each trial
    count, as the SD of 119 describes the sessions and not the error of the mean.
- id: accuracy-improves
  statement: Accuracy for pure odors rose from 82% in the first recording session to 89% in the last
    (means over the five rats, SD 7.0 and 2.6).
  source: Results, Task and Recordings, paragraph 2
  quote: Performance accuracy for pure odors improved from 82% ... (grand average of means ... for all
    five rats) in the first recording session to 89% ... in the last one
  expected:
  - quantity: accuracy in the first session, mean over rats
    value: 82
    tolerance: 7.0
    unit: "%"
  - quantity: accuracy in the last session, mean over rats
    value: 89
    tolerance: 2.6
    unit: "%"
  criterion: Accuracy is correct choices over correct and error trials, no-choice trials left out
    (Behavioral Analysis), on pure odor trials, so mixture trials other than 100/0 and 0/100 are
    out. Per rat, first and last recording session in date order, then the mean over rats.
    Tolerances are the paper's SDs. Reproduced when both values are within tolerance and the last
    is higher than the first; the paper gives no test. Whether all pure odors of multiple-odor
    sessions count is not said; the readings are all of them, or the two-odor block only.
- id: odor-sampling-and-movement-times
  statement: Odor sampling lasted 255 ms and movement to the goal port 386 ms (grand averages of
    medians); compared with unimplanted rats, sampling was similar (223 ms) and movement slower
    (274 ms).
  source: Results, Task and Recordings, paragraph 2
  quote: odor-sampling time (see Experimental Procedures) was similar (223 versus 255 ... grand
    average of medians), but movement time was somewhat slower (274 versus 386
  data: with_inputs
  expected:
  - quantity: odor sampling duration, grand average of medians
    value: 255
    tolerance: 49
    unit: ms
  - quantity: movement time, grand average of medians
    value: 386
    tolerance: 84
    unit: ms
  criterion: Odor sampling duration is odor valve opening to odor port exit less 100 ms for the odor
    delay; movement time is odor port exit to goal port entry (Behavioral Analysis). The median is
    taken per session (Figure 1D legend). The grand average is (a) over sessions within a rat and
    then over rats, or (b) over all sessions; the text allows both. Tolerances are the spreads the
    paper prints. Reproduced when both values are within tolerance under one reading and movement
    time is above 274 ms. The unimplanted values (223 and 274 ms) are those the paper quotes from
    Uchida and Mainen (2003), whose data are not part of this paper; the paper gives no test.
- id: fig1bcd-example-rat
  statement: In one rat followed over 15 recording sessions, median odor sampling duration averaged
    0.255 s and median movement time 0.454 s.
  source: Figure 1B to 1D and legend
  quote: Grand average of median odor sampling duration and movement time across the 15 recording
    sessions are shown in the corresponding plots
  expected:
  - quantity: odor sampling duration, average of session medians (printed in Figure 1D)
    value: 0.255
    tolerance: 0.0255
    unit: s
  - quantity: movement time, average of session medians (printed in Figure 1D)
    value: 0.454
    tolerance: 0.0454
    unit: s
  criterion: Definitions as in odor-sampling-and-movement-times. The paper does not name the rat. It
    is the one with 15 sessions; if none has 15, the values are given for each rat, and the claim is
    reproduced only if one rat matches both. Figure 1B shows its accuracy rising from about 89% to
    above 95% (read off the figure); this is reported too.
- id: figs3-equal-water
  statement: The left and right water valves delivered equal volumes for each opening time tested.
  source: Supplemental Data, Water valve calibration, paragraph 2; Figure S3
  quote: it can be seen that for different open time values the amount of water delivered in the left
    and right ports did not differ significantly
  criterion: A claim of absence on the calibration weights (three repeats of 50 openings at 0.3, 0.4,
    0.5 and 0.6 s; Figure S3 legend). The paper does not name the test. Reproduced when left and
    right volumes do not differ at any opening time; the size of the difference is given.
- id: mean-firing-rate
  statement: The average firing rate of orbitofrontal units was low, 3.54 Hz over 544 cells.
  source: Supplemental Data, Results, General firing properties, paragraph 1
  quote: The average firing rate of OFC units was low (mean 3.54 Hz, n = 544 cells)
  expected:
    quantity: mean firing rate over units
    value: 3.54
    tolerance: 0.354
    unit: Hz
  criterion: The mean over units of each unit's rate. The span is the entire recording session, as
    Figure 2C's legend says for firing rates. The session's start and end are not defined for spike
    times alone; readings are (a) first to last spike of any unit in the session, (b) first to last
    trial event.
- id: epoch-modulation
  statement: Most units (87%) changed their firing from baseline in at least one epoch, 57% in the
    stimulus, 56% in the response and 75% in the outcome period.
  source: Supplemental Data, Results, General firing properties, paragraph 1; Results, Outcome
    Representations, paragraph 1
  quote: a large majority of units (87%) responded during one or more task epochs (stimulus ... 57%;
    response ... 56%; outcome ... 75%)
  expected:
  - quantity: units modulated in one or more epochs
    value: 87
    tolerance: 8.7
    unit: "%"
  - quantity: units modulated in the stimulus epoch
    value: 57
    tolerance: 5.7
    unit: "%"
  - quantity: units modulated in the response epoch
    value: 56
    tolerance: 5.6
    unit: "%"
  - quantity: units modulated in the outcome epoch
    value: 75
    tolerance: 7.5
    unit: "%"
  criterion: As in Supplemental Data, Epoch modulation. A unit is modulated in an epoch when its
    firing rates for at least one of four trial types (correct A, correct B, error A, error B) can be
    told from baseline by ROC, permutation p < 0.01 (header). Baseline is 350 to 100 ms before odor
    port entry, on trials with no entry into any port in that time. The paper reports numbers for
    fixed 250 ms windows and says whole epochs gave the same. It does not say where the 250 ms lie.
    Readings are (a) the start of each epoch; (b) the end of the stimulus and response epochs, where
    the paper puts its other 250 ms windows (Choice Probability; Speed/Firing Rate), and the start
    of the outcome epoch; (c) the whole epochs. Nor does it say whether the baseline is that of all
    trials or of the trial type tested; both are run. Trial types with fewer than ten trials are
    left out. Reproduced when the four values are within tolerance under one combination; partially
    reproduced when they are not but outcome is the most common epoch and the total exceeds half.
- id: modulation-across-epochs
  statement: Units responded in more than one epoch; 24% were modulated in one epoch, 27% in two and
    36% in all three.
  source: Supplemental Data, Results, General firing properties, paragraph 2
  quote: Units responded in more than one of the defined temporal epochs (24% modulated in 1 epoch;
    27% in 2 epochs; 36% in all 3 epochs)
  depends_on:
  - epoch-modulation
  expected:
  - quantity: units modulated in one epoch
    value: 24
    tolerance: 2.4
    unit: "%"
  - quantity: units modulated in two epochs
    value: 27
    tolerance: 2.7
    unit: "%"
  - quantity: units modulated in three epochs
    value: 36
    tolerance: 3.6
    unit: "%"
  criterion: Counted from the units and readings of epoch-modulation. The claim holds when the three
    values match under one combination of those readings; partially reproduced when they do not but
    more units are modulated in two or three epochs than in one.
- id: figs1-balanced-rate-changes
  statement: The distribution of firing rates was similar across epochs, and increases and decreases
    from baseline were roughly balanced in each epoch.
  source: Supplemental Data, Results, General firing properties, paragraph 1; Figure S1
  quote: The distribution of firing rates across the population was similar across task epochs (Figure
    S1A) and increases and decreases in firing rate were roughly balanced in each epoch (Figure S1B)
  criterion: Per unit, mean rate in the baseline, stimulus, response and outcome epochs, and the
    ratio of epoch rate to baseline rate, for correct A and correct B trials separately, two values
    per unit (Figure S1B legend). "Roughly balanced" and "similar" have no test or bound in the
    paper. In Figure S1B each histogram peaks at a ratio of 1. The readings are (a) balance of all
    values, the share above 1 among those not equal to 1; (b) balance among units modulated in
    that epoch (epoch-modulation). Reproduced when under one reading the share of increases is
    between 40% and 60% in all three epochs, that is 50% widened by 10 points. This bound is ours,
    a deviation to record. The rate distributions are shown on a log scale. A ratio with a zero in it
    cannot be drawn on that scale; how many there are is reported.
- id: fig3b-stimulus-selective
  statement: A small population, 14.5% of units (79/544), fired differently for the two odors during
    the stimulus period.
  source: Results, Stimulus Representations, paragraph 1; Figure 3B
  quote: the fraction of neurons showing significant preference (p < 0.01, based on a permutation
    procedure) for one of two odors was 14.5% (79/544 units)
  expected:
    quantity: stimulus-selective units
    value: 14.5
    tolerance: 1.45
    unit: "%"
  criterion: Firing rate over the whole stimulus epoch, odor A (left) against odor B (right), ROC
    preference, permutation p < 0.01, at least ten trials each (header). Pure odors only in mixture
    sessions, and only a block with one pair of odors in multiple-odor sessions (Supplemental Data,
    Selectivity in multiple-odor and binary mixture experiments). SIDEDNESS as in the header. Two
    details are open, DENOMINATOR (a) and (b), and TRIALS, (i) correct only, as in Figure 3A and
    the x axis of Figure 4C, or (ii) correct and error. Reproduced when the value is within tolerance
    under one combination.
- id: multiodor-category-selective
  statement: In multiple-odor sessions 7 of 57 units (12.3%) separated left odors from right odors, a
    fraction similar to that in two-odor sessions (14.5%).
  source: Results, Stimulus Representations, paragraph 3
  quote: A total of 57 neurons were recorded during multiple-odor discrimination sessions; of those,
    seven showed ... when selectivity was calculated between left/right response categories ... The
    fraction of category-selective neurons was similar to the fraction of stimulus-selective units
    observed in two-odor sessions (12.3% versus 14.5%; p > 0.5
  statistics:
  - about: category-selective fraction in multiple-odor sessions against stimulus-selective fraction
      in two-odor sessions
    test: chi-square test
    p: 0.5
    p_relation: ">"
    n: 57 units and 544 units
  depends_on:
  - fig3b-stimulus-selective
  expected:
    quantity: category-selective units in multiple-odor sessions
    value: 12.3
    tolerance: 3.5
    unit: "%"
  criterion: Firing rate in the stimulus epoch, all left odors against all right odors, ROC with
    permutation p < 0.01 (header), in sessions with four or six odors. Tolerance is two cells of 57.
    The similarity is a claim of absence, judged on the paper's chi-square test of the two fractions
    as printed, which holds when p > 0.5. The paper prints 14.5% as the fraction of the two-odor
    sessions and also as 79 of all 544 units, so (a) all units or (b) units of two-odor sessions
    only is open, as are TRIALS and a continuity correction (standard choice, none). The main test
    is (a), whose numbers the paper prints. A p between 0.01 and 0.5 is partially reproduced, as the
    fractions then do not differ but the printed bound fails.
- id: multiodor-within-category-stimulus
  statement: Only 2 of 57 units told apart odors that shared a response side during the stimulus
    period, so units code the response category more than the single odor.
  source: Results, Stimulus Representations, paragraph 3
  quote: When odors within a response category were compared, only 2 of 57 units showed significant
    selectivity, suggesting that OFC neurons primarily encode the behavioral response category
  expected:
    quantity: units selective among odors of one response side
    value: 3.5
    tolerance: 3.5
    unit: "%"
  criterion: Stimulus epoch rates. Four-odor sessions use ROC on the two odors of each side, with the
    permutation test; six-odor sessions use a Kruskal-Wallis test on the three odors of each side
    (Selectivity Analysis), at p < 0.01, at least ten trials per odor. Tolerance is two cells of 57.
    Open details are TRIALS, and whether a unit counts when (a) either side is significant or (b) a
    side is chosen, the preferred one. Reproduced when the value is within tolerance under one
    combination and is below the category-selective fraction (multiodor-category-selective).
- id: fig3c-stimulus-time-course
  statement: In stimulus-selective units the average response to the preferred odor rises about 100 to
    130 ms after the odor reaches the animal and peaks near the end of the stimulus period.
  source: Results, Stimulus Representations, paragraph 4; Figure 3C
  quote: The peak-normalized average PSTH shows a short-latency onset, a rise of approximately 100-130
    ms (after accounting for the experimentally estimated odor delay of 70-100 ms, see Experimental
    Procedures), and a peak near the end of the stimulus period (Figure 3C)
  depends_on:
  - fig3b-stimulus-selective
  criterion: PSTHs aligned to odor valve opening, 2 ms bins, Gaussian filter of 10 ms SD
    (Supplemental Data, PSTHs), each unit normalized to its peak and averaged over the units of
    fig3b-stimulus-selective, for the preferred and the nonpreferred odor. A rise at 100 to 130 ms
    after a delay of 70 to 100 ms is a rise near 200 ms after valve opening. How the rise is timed
    is not said. Readings are (a) the time the preferred average passes half way from its value at
    valve opening to its peak; (b) the first time after valve opening that the preferred average
    less its SEM stays above the nonpreferred average plus its SEM up to the peak. The rise
    holds when under one reading its time, less a delay between 70 and 100 ms, lies in 90 to 143 ms
    (the range widened by 10%), that is 160 to 243 ms after valve opening. The peak is near 0.3 s in
    Figure 3C (read off the figure), against a median stimulus period of about 0.355 s (255 ms of
    sampling plus 100 ms); the peak holds when it is within 0.055 s of 0.3 s, the distance between
    those two numbers. Whether each odor's PSTH is divided by its own peak or by the unit's larger
    one is open; both are run (the figure's curves differ in height, which favours the second), as
    are TRIALS. Partially reproduced when only the rise or only the peak holds.
- id: choice-probability-few
  statement: Few units (5.8%, 10/172) predicted the choice before movement began, and mean choice
    probability was 0.57.
  source: Results, Stimulus Representations, last paragraph
  quote: Choice probability for the population of cells was ... 0.57 ... 0.03; few cells (5.8% or
    10/172 units) showed choice probability that significantly differed from chance
  expected:
  - quantity: mean choice probability
    value: 0.57
    tolerance: 0.03
  - quantity: units with significant choice probability
    value: 5.8
    tolerance: 1.2
    unit: "%"
  criterion: For each stimulus, left against right choices (correct against error) by ROC on the rate in
    the 250 ms before odor port exit; a unit counts once if either stimulus is significant; the mean
    takes each unit's higher value of A and B (Experimental Procedures, Choice Probability). First,
    two-odor block of multiple-odor sessions; in mixture sessions stimuli are grouped by response
    category (Supplemental Data, Choice probability analysis). At least ten trials per condition,
    permutation p < 0.01 (header). The denominator is the units with ten left and ten right choices
    for a stimulus; the paper's is 172. Tolerance is the printed spread for the mean and two cells
    of 172 for the fraction. Open is what the choice probability of a stimulus is before the higher
    is taken. Readings are (a) the ROC area with left choices as the positive class; (b) the area
    with the unit's preferred side positive, so never below 0.5. The preferred side for (b) is
    the side with the larger area. Also open is whether a unit with enough trials for only one
    stimulus enters; both are run. Reproduced when both values match under one combination.
- id: fig4b-direction-selective
  statement: 41% of units (221/544) were selective for the direction of movement from the odor port to
    the goal port.
  source: Results, Encoding of Choice Direction and Goal Location, paragraph 1; Figure 4B
  quote: A large fraction of OFC neurons showed significant selectivity for response direction during
    the response period (221/544 cells, 41%)
  expected:
    quantity: direction-selective units, response epoch
    value: 41
    tolerance: 4.1
    unit: "%"
  criterion: Firing rate over the whole response epoch, left against right movement, ROC preference,
    permutation p < 0.01, at least ten trials each (header), all left odors or ratios pooled and all
    right ones (Supplemental Data, Selectivity in multiple-odor and binary mixture experiments).
    SIDEDNESS as in the header. Open are DENOMINATOR (a) and (b), and TRIALS, (i) all choices, as
    Figure 4D states for the same analysis in its example cell, or (ii) correct only, as Figure 5B
    states for the outcome period. Reproduced when the value is within tolerance under one
    combination.
- id: fig4b-direction-symmetric
  statement: Direction selectivity in left orbitofrontal cortex was symmetric for left and right, with
    117 left-selective and 104 right-selective units and a mean preference of 0.02.
  source: Results, Encoding of Choice Direction and Goal Location, paragraph 1; Figure 4B
  quote: While we recorded exclusively from the left OFC, selectivity for direction was symmetric for
    left and right directions (mean direction preference = 0.02 ... n = 221 selective cells, 117
    left-selective cells, 104 right-selective cells
  depends_on:
  - fig4b-direction-selective
  expected:
  - quantity: mean direction preference of selective units
    value: 0.02
    tolerance: 0.03
  - quantity: left-selective units, percent of selective units
    value: 52.9
    tolerance: 5.3
    unit: "%"
  criterion: Over the units of fig4b-direction-selective, signed preference with left positive
    (Selectivity Analysis). The tolerance of the mean is the paper's SEM of 0.03; the percentage is
    117 of 221. The readings are those of fig4b-direction-selective. The paper gives no test of
    symmetry. Reproduced when both values are within tolerance under one combination.
- id: fig5b-location-selective
  statement: 35% of units (189/544) were selective for the left or right port while the rat was at the
    goal port.
  source: Results, Encoding of Choice Direction and Goal Location, paragraph 1; Figure 5B
  quote: Overall, 35% of the cells (189/544) were selective for left/right location while the rat was
    at the goal port
  expected:
    quantity: location-selective units, outcome epoch
    value: 35
    tolerance: 3.5
    unit: "%"
  criterion: Firing rate in the outcome epoch, 500 ms from water valve onset, correct trials only
    (Figure 5B legend), left against right port, ROC preference, permutation p < 0.01, at least ten
    trials each (header). SIDEDNESS as in the header; DENOMINATOR (a) and (b) both run. Reproduced
    when the value is within tolerance under one.
- id: left-right-tuned-either-epoch
  statement: Over half of the units (56%) were tuned to left or right in the response or the outcome
    period; some kept their selectivity on entering the port, and others fired only after entry.
  source: Results, Encoding of Choice Direction and Goal Location, paragraph 1
  quote: Altogether, 56% of cells were left/right tuned in either the response or outcome periods
  depends_on:
  - fig4b-direction-selective
  - fig5b-location-selective
  expected:
    quantity: units selective in the response or the outcome epoch
    value: 56
    tolerance: 5.6
    unit: "%"
  criterion: The union of the units of fig4b-direction-selective and fig5b-location-selective, under
    the readings of those claims. Reproduced when the value is within tolerance under one. The units
    selective in both epochs, and in the outcome epoch only, are counted and reported; the paper's
    numbers imply about 105 and 84.
- id: direction-most-common-selectivity
  statement: Selectivity for response direction was more common than selectivity for the odor or the
    trial outcome.
  source: Discussion, Encoding Goal Locations and Response Directions, paragraph 1; Results, Encoding
    of Choice Direction and Goal Location, paragraph 1
  quote: more than half of OFC neurons showed selectivity for response direction; this selectivity was
    more prominent than for any other task variable
  depends_on:
  - fig3b-stimulus-selective
  - fig4b-direction-selective
  - left-right-tuned-either-epoch
  - fig8b-outcome-selective
  criterion: Fractions as those claims give them, with their readings. The paper rests this on
    the counts (41% in the response period and 56% in either period, against 14.5% for stimulus and
    29% for outcome) and gives no test. Reproduced when the response-period direction fraction
    exceeds both the stimulus and the outcome fractions under every reading, and the either-period
    fraction exceeds 50% under one.
- id: multiodor-within-category-left-right
  statement: Among left/right-selective units tested with multiple odors, 23% (9/39) in the response
    period and 8% (3/36) in the outcome period were also modulated by odor within a side, and this
    modulation was much weaker than the selectivity between sides.
  source: Results, Encoding of Choice Direction and Goal Location, paragraph 2
  quote: there was a statistically significant modulation by odors within a response category ... 23%
    (9/39) during the response period and 8% (3/ 36) during the outcome. However, this modulation was
    in each case much weaker than selectivity across categories
  depends_on:
  - fig4b-direction-selective
  - fig5b-location-selective
  expected:
  - quantity: units modulated by odor within a side, response epoch
    value: 23
    tolerance: 5.1
    unit: "%"
  - quantity: units modulated by odor within a side, outcome epoch
    value: 8
    tolerance: 5.6
    unit: "%"
  criterion: Sessions with four or six odors; within a side, ROC with permutation for two odors and
    Kruskal-Wallis for three, p < 0.01 (Selectivity Analysis), on rates of the epoch concerned, among
    trials sharing a response direction. Tolerances are two cells of 39 and of 36. The paper does
    not say what the 39 and 36 are. Readings are (a) units selective for left or right in that
    epoch; (b) all units of those sessions with ten trials per odor. Also open are whether either
    side or the preferred side counts, and whether trials sharing a direction are correct trials only
    or also errors, which came from the other side's odors. "Much weaker" is judged on absolute
    selectivity, the measure the paper defines for two groups; in each modulated unit the largest
    value between two odors of a side is below the value between sides. For six odors, where the
    paper has no such measure, the largest pairwise ROC value is used, a deviation. Reproduced when
    both fractions match under one combination and this holds in every modulated unit; partially
    reproduced when only one of the two parts holds.
- id: fig4c-direction-not-odor
  statement: Selective units followed the direction of the choice and not the odor; their odor
    preference reversed between correct and error trials.
  source: Results, Encoding of Choice Direction and Goal Location, paragraph 3; Figure 4C
  quote: In this plot, neurons that are stimulus selective should fall along the line x = y, while those
    that are direction selective should fall along the x ... diagonal. It can be seen that the
    population of selective units falls along the latter diagonal
  expected:
    quantity: units significant in both correct and error trials whose preferences have opposite
      signs (all but one of the purple points, read off Figure 4C)
    value: 98
    tolerance: 9.8
    unit: "%"
  criterion: Preference for odor A against B in the response epoch, computed on correct trials and on
    error trials separately, permutation p < 0.01 for each, at least ten trials per condition (header;
    Figure 4C legend). The epoch is the response period, from the panel's place in Figure 4 and its
    arrow to the example of Figure 4A. The paper judges the panel by eye and gives no test.
    Reproduced when at least 88% of the units significant in both have opposite signs, and the
    correlation of the two preferences is negative over all units significant in either. Partially
    reproduced when only one of these holds. Odor A is any left odor and B any right one, pooled as
    for direction; for multiple-odor and mixture sessions the pooling for stimulus selectivity is
    the other reading, and both are run.
- id: fig4d-direction-during-return
  statement: Of the direction-selective units, 41 of 221 (19%) were also selective for direction during
    the movement from the goal port back to the odor port.
  source: Results, Encoding of Choice Direction and Goal Location, paragraph 4; Figure 4D
  quote: Of the 221 units showing direction selectivity during the movement from odor port to goal port,
    41 (19%) also showed significant direction selectivity during the movement from the goal port
    back to the odor port
  depends_on:
  - fig4b-direction-selective
  expected:
    quantity: direction-selective units also selective during the return movement
    value: 19
    tolerance: 1.9
    unit: "%"
  criterion: Trials are grouped by the previous trial's choice, a previous left choice giving a rightward
    return, with correct and error trials included (Figure 4D legend); ROC preference, permutation
    p < 0.01, at least ten trials each (header). The Methods define no window for initiation,
    although the Results refer to them for it. Readings are (a) from the last goal port exit
    before the poke to odor port entry, the movement as the legend shades it; (b) the 250 ms before
    odor port entry, the fixed length used elsewhere in the paper; (c) the 500 ms before odor port
    entry, the span Figure 4D shows. Trials following one with no choice are out, as they have no
    direction. Reproduced when the value is within tolerance under one reading, whichever direction is
    preferred, since the sentence asks only for selectivity; how many keep the same preferred
    direction of movement is reported.
- id: fig6c-speed-correlation
  statement: Firing correlated with movement speed in the preferred direction in 34.4% (76/221) of
    direction-selective units.
  source: Results, Encoding of Choice Direction and Goal Location, paragraph 5; Figure 6C
  quote: Indeed, 34.4% of this population (76/221) showed a significant correlation between firing rate
    and speed in their preferred directions
  depends_on:
  - fig4b-direction-selective
  expected:
    quantity: direction-selective units with a significant speed correlation, preferred direction
    value: 34.4
    tolerance: 3.44
    unit: "%"
  criterion: Speed is 57 mm over movement time; firing rate is that of the 250 ms before goal port
    entry; Pearson correlation over trials in the preferred direction, p from the t statistic
    (Experimental Procedures, Speed/Firing Rate), significant at p < 0.01 (Figure 6C key). The
    preferred direction is the sign of the preference of fig4b-direction-selective. TRIALS is
    open; correct only, and correct and error, are both run. Trials that took under 250 ms are kept,
    as the Methods state a fixed window. Reproduced when the value is within tolerance under one.
- id: fig6d-same-sign-both-directions
  statement: Speed tuning had the same sign for the preferred and nonpreferred directions.
  source: Results, Encoding of Choice Direction and Goal Location, paragraph 6; Figure 6D
  quote: Note that the speed tuning for the preferred and nonpreferred directions in the population of
    direction-selective cells showed the same sign of correlation (Figure 6D)
  depends_on:
  - fig6c-speed-correlation
  expected:
    quantity: units significant in both directions whose two correlations have the same sign (all but
      one of about 24 purple points, read off Figure 6D)
    value: 96
    tolerance: 9.6
    unit: "%"
  criterion: Correlations as in fig6c-speed-correlation, for each direction; units with p < 0.01 in both
    (Figure 6D legend). The paper gives no count and no test. Reproduced when at least 86% of these
    units have two correlations of one sign. The correlation of the two coefficients over all
    direction-selective units is reported.
- id: fig6b-example-speed-cell
  statement: An example unit fired less the faster the rat moved, for both directions (r = -0.45 for
    the preferred, left, and -0.57 for the nonpreferred direction).
  source: Figure 6A and 6B and legend
  quote: Note that speed and firing rate are negatively correlated for both trial types (correlation
    coefficient r for preferred ... 0.45, for nonpreferred ... 0.57)
  depends_on:
  - fig6c-speed-correlation
  expected:
  - quantity: r, preferred direction (left)
    value: -0.45
    tolerance: 0.045
  - quantity: r, nonpreferred direction (right)
    value: -0.57
    tolerance: 0.057
  criterion: Correlations as in fig6c-speed-correlation. The paper does not name the unit. It is sought
    among left-selective units in sessions with the trial counts printed in Figure 6A (162 left, 158
    right). Reproduced when one such unit has both values within tolerance.
- id: fig7a-no-correlation-with-bias
  statement: Direction preference did not correlate with the choice bias of the session, though most
    rats had a small overall bias.
  source: Results, Encoding of Choice Direction and Goal Location, paragraph 7; Figure 7A
  quote: Most rats did in fact show a small overall left/right choice bias (Figure 1C), but direction
    selectivity was not correlated with this bias (Figure 7A)
  depends_on:
  - fig4b-direction-selective
  criterion: A claim of absence. Choice bias is (nleft - nright)/(nleft + nright) per session
    (Behavioral Analysis), against each unit's direction preference (Figure 7A legend). The paper
    names no test. The Pearson correlation with its t statistic is used, the one correlation test the
    Methods describe, at the paper's criterion of p < 0.01. Readings of the units are (a) all units,
    as plotted; (b) the direction-selective ones. Reproduced when neither is significant, not
    reproduced when both are. If they differ, (a) decides, as the legend says "for each cell", and
    the outcome rests on that. The coefficient is given either way. Each rat's bias is reported; the
    paper sets no bound for "small".
- id: choice-history-no-drift
  statement: The autocorrelation of the choice history showed very little evidence of slowly drifting
    biases.
  source: Supplemental Data, Results, Regression analysis, paragraph 2
  quote: Autocorrelation of the choice history vectors showed very little evidence for slowly drifting
    biases, suggesting that rats were not tracking changes in relative port value
  criterion: Per session, the autocorrelation of the vector of choices, -1 right, 1 left, 0 no choice
    (Supplemental Data, Regression analysis). The paper gives no lags, no threshold and no numbers.
    The lags used are 1 to 9 trials, those of the paper's regression. The threshold, the usual 95%
    white-noise band of 1.96 over the square root of the trial count, is ours, a deviation to record.
    Whether the mean is removed is open; it is removed in the main result, as a steady bias is not a
    drift, and kept in a variant. Reproduced when, at every lag, fewer than half of the sessions lie
    above the band.
- id: fig7bc-current-choice-only
  statement: For all but 8 of 221 direction-selective units (3.6%) the current choice alone gave the
    best model of response-period firing; past choices added nothing.
  source: Results, Encoding of Choice Direction and Goal Location, paragraph 7; Figure 7B and 7C;
    Supplemental Data, Regression analysis, last paragraph
  quote: showed that for all but a handful of direction-selective cells (8/221, or 3.6%) only the current
    trial choice contributed significantly to explaining trial-by-trial variance in firing rate
    during the response period
  depends_on:
  - fig4b-direction-selective
  expected:
    quantity: direction-selective units whose best model includes past choices
    value: 3.6
    tolerance: 0.9
    unit: "%"
  criterion: As in Supplemental Data, Regression analysis. Response-epoch rate regressed on the current
    choice and up to 9 past choices (ten models; -1 right, 1 left, 0 no choice), least squares, fit
    on 90% of trials and tested on 10%, 100 times with different subsets; mean R2 per model; the best
    model is the smallest whose R2 is within 1 SEM of the largest. Tolerance is two cells of 221. Four
    details are open. (1) Intercept. The printed equations have none. Readings are (a) none,
    as printed; (b) an intercept, or rates with the training mean removed. (2) The SEM. It is
    read as the SD of the 100 values over the square root of 100; the bars of Figure S4 look large
    for that, so the SD over the square root of 10, for ten disjoint tenths of the data, is the other
    reading. (3) The subsets, (a) drawn at random each time or (b) ten repeats of ten folds.
    (4) Whether trials with no choice are predicted; they have no response epoch, so they enter only
    as past choices. R2 is one less the squared prediction error over the variance of the held-out
    rates. The first nine trials are left out of all models so that all see the same trials, a
    standard choice. Reproduced when the value is within tolerance under one combination; partially
    reproduced when it is not but at least 90% of units have the current choice alone as best model.
    Figure 7B shows about 203 cells in that bar, or 92% (read off the figure), which does not agree
    with the 8 of the text; both are reported beside the result.
- id: figs4c-average-coefficients
  statement: Averaged over direction-selective units, only the coefficient of the current choice
    differed from zero in a model with the current and three past choices.
  source: Supplemental Data, Regression analysis, last paragraph; Figure S4C
  quote: only the regression coefficient for the current trial's choice was different from 0 (Figure
    S4C)
  depends_on:
  - fig4b-direction-selective
  - fig7bc-current-choice-only
  criterion: Per unit, least squares on the current and three past choices, coefficients divided by that
    of the current choice, then averaged over units (Figure S4C legend). The absence is of the three
    past coefficients. The paper names no test. A one-sample t-test over units at p < 0.01, the
    paper's criterion, is used and is a deviation to record. Reproduced when none of the three
    differs from zero. Figure S4C puts them within about 0.03 of zero (read off the figure); their
    means and SEMs are given. The intercept readings of fig7bc-current-choice-only are both run; if
    they disagree, (b) decides, as a rate has a nonzero mean.
- id: figs4ab-example-cells
  statement: In one example unit (N1_040624_6.30) only the current choice explained the firing, and in
    another (w1_040731_1.1) both the current and the previous choice did.
  source: Figure S4A and S4B and legend
  quote: Note that for this cell the best model includes only the current trial's choice (arrowhead), as
    R2 does not increase by adding more predictors ... Note that in this case the best model is the one
    including 2 trials
  depends_on:
  - fig7bc-current-choice-only
  criterion: The units are those named above the panels of Figure S4, a rat, a date and a tetrode and
    cluster number. The analysis and its readings are those of fig7bc-current-choice-only. Reproduced
    when, under one reading, the best model has one term for the first unit and two for the
    second; partially reproduced when one unit agrees. If a unit cannot be identified by its name,
    that is said. Read off the figure, R2 is about 0.45 for the first, and rises from about 0.28 to
    0.43 for the second.
- id: figs5-no-depth-trend
  statement: The size of direction selectivity did not vary systematically with recording depth, from
    3.5 to 6.5 mm.
  source: Supplemental Data, Distribution of direction-selective cells across recording locations;
    Figure S5
  quote: The magnitude of direction selectivity did not vary systematically with recording depth (3.5 mm
    to 6.5 mm, corresponding to the depth of OFC; see Figure S5)
  depends_on:
  - fig4b-direction-selective
  criterion: A claim of absence, on absolute direction selectivity against electrode depth, all units
    (Figure S5 legend). The paper speaks of a correlation and names no test; the Pearson correlation
    with its t statistic, the one correlation test in the Methods, at p < 0.01 is used. Reproduced
    when it is not significant. It needs the depth of each unit.
- id: fig8b-outcome-selective
  statement: 29% of units (133/463) fired differently on rewarded and unrewarded trials in the 500 ms
    after water delivery or its expected time.
  source: Results, Outcome Representations, paragraph 1; Figure 8B
  quote: many responsive cells were selective for the type of outcome (29%, or 133/463 cells during a 500
    ms epoch following water delivery or its expected delivery)
  expected:
    quantity: outcome-selective units
    value: 29
    tolerance: 2.9
    unit: "%"
  criterion: Outcome epoch, from water valve onset on correct trials and from the maximum delay, 0.5 s
    after goal port entry, on error trials, for 500 ms (Epoch Definitions). Correct against error
    trials with both sides pooled (Figure 8B legend), ROC preference, permutation p < 0.01 (header).
    SIDEDNESS as in the header. The denominator is not explained. Readings are (a) units with
    at least ten correct and ten error trials, the paper's general rule; (b) of these, the
    units modulated in the outcome epoch (epoch-modulation), since the sentence speaks of "responsive
    cells". Reproduced when the value is within tolerance under one.
- id: fig8b-omission-preferred
  statement: More units preferred the omission of reward than its delivery (mean outcome preference
    -0.21 over 133 selective units).
  source: Results, Outcome Representations, paragraph 1; Figure 8B
  quote: At the population level, more OFC neurons were selective for reward omission than reward
    delivery (mean outcome preference ... 0.21 ... 0.03, for 133 outcome-selective units)
  depends_on:
  - fig8b-outcome-selective
  expected:
    quantity: mean outcome preference of selective units
    value: -0.21
    tolerance: 0.03
  criterion: Signed preference, water positive (Selectivity Analysis), over the units of
    fig8b-outcome-selective, with its readings. Tolerance is the paper's SEM. Reproduced when the mean
    is within tolerance under one reading and more units prefer omission than delivery; partially
    reproduced when the mean is negative and more units prefer omission but the value is outside the
    tolerance.
- id: fig9b-location-cells-with-outcome
  statement: Of the units selective for location, 30% (40/134) were also selective for the outcome at
    their preferred location.
  source: Results, Outcome Representations, paragraph 2; Figure 9B
  quote: Of the direction-selective cells, 30% (40/134 cells for which enough error trials were available)
    were also selective for the outcome at the preferred location
  depends_on:
  - fig5b-location-selective
  expected:
    quantity: location-selective units also selective for outcome at the preferred location
    value: 30
    tolerance: 3.0
    unit: "%"
  criterion: Outcome epoch for both measures. The preferred side comes from left/right preference on
    correct trials (Figure 9B legend), odors of a side pooled; correct against error trials are then
    compared for choices of that side only, ROC, permutation p < 0.01 (Results; header). The
    denominator is the location-selective units with at least ten correct and ten error trials at the
    preferred side; the paper's is 134. "Direction-selective" here is read as selective in the
    outcome epoch, as the legend and the sentence before it have it; selectivity in the response
    epoch (fig4b-direction-selective) is shown as a variant.
- id: fig9b-outcome-cells-with-location
  statement: Of the outcome-selective units, 34% (36/106) were also selective for direction, so units
    combine where the goal is with how the trial ended.
  source: Results, Outcome Representations, paragraph 2; Figure 9B
  quote: selective neurons, 34% (36/106 cells) were direction selective as well. Thus, OFC units combined
    information about the location of the reward port or the direction of preceding response used to
    reach it and the outcome associated with the choice
  depends_on:
  - fig5b-location-selective
  - fig8b-outcome-selective
  expected:
    quantity: outcome-selective units also selective for direction or location
    value: 34
    tolerance: 3.4
    unit: "%"
  criterion: Outcome epoch, ROC, permutation p < 0.01 (header). The joint count here is 36 and in
    fig9b-location-cells-with-outcome 40, so the two sentences do not use the same sets, and the paper
    does not say how they differ. Readings of outcome-selective are (a) at the preferred side, as in
    Figure 9B; (b) with both sides pooled, as in fig8b-outcome-selective, among units with ten error
    trials at the preferred side. Readings of direction-selective are (i) in the outcome epoch on
    correct trials (fig5b-location-selective); (ii) in the response epoch
    (fig4b-direction-selective). Reproduced when the value is within tolerance under one combination.
- id: example-cells
  statement: Single units show each kind of selectivity, for the odor (3A), the direction of the choice
    on correct and error trials (4A), the direction of movement in both phases (4D), the goal port
    (5A), the omission of reward (8A), and the port and outcome together (9A).
  source: Figures 3A, 4A, 4D, 5A, 8A and 9A
  inferred: One statement for six example panels, read from their legends and the Results sentences
    that cite them; no single sentence states it. The trial counts are printed in the panels.
  criterion: The paper names none of these units. Each is sought by the trial counts printed in its panel,
    3A (84 and 78 correct trials), 4A (68 and 58 correct, 23 and 8 error), 4D (95 right and 86 left
    choices), 5A (86 and 95 correct, 23 and 23 error), 8A (175 and 169 correct, 29 and 9 error) and 9A
    (53, 23, 20, 56, 45 and 49 correct for six odors). In a session with those counts, a unit is
    accepted when it has the panel's selectivity and sign at p < 0.01 by the method of the claim for
    that kind (fig3b-stimulus-selective, A; fig4b-direction-selective, right for 4A and left for 4D,
    with fig4d-direction-during-return; fig5b-location-selective, right; fig8b-outcome-selective,
    error; fig9b-location-cells-with-outcome, right and water). Reproduced when all six are found;
    partially reproduced when one to five are.
EOF
python tools/claims_check.py claims/feierstein-2006.yaml paper/10.1016-j.neuron.2006.06.032.txt
grep -n -iE 'rather|—|–' claims/feierstein-2006.yaml; awk 'length>104' claims/feierstein-2006.yaml
python - <<'E'
import yaml,re
c=yaml.safe_load(open('claims/feierstein-2006.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*(sum(k in x for x in c) for k in('quote','inferred','statistics','criterion','expected')))
print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

The quote checker passes. Re-reading turned up three things to fix: two unclear phrases, and one `data` flag that is wrong because the comparison values come from the paper itself.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/feierstein-2006.yaml';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r("  data: with_inputs\n","")
r("""Choice Probability). First,
    two-odor block of multiple-odor sessions; in mixture sessions stimuli are grouped by response
    category (""","""Choice Probability). In
    multiple-odor sessions only the first block, with two odors, is used; in mixture sessions stimuli
    are grouped by response category (""")
r("""whether a unit counts when (a) either side is significant or (b) a
    side is chosen, the preferred one.""","""whether a unit counts when (a) either side's odors differ or (b)
    only when those of its preferred side do.""")
open(p,'w').write(s)
E
python tools/claims_check.py claims/feierstein-2006.yaml paper/10.1016-j.neuron.2006.06.032.txt
rm -rf $TMPDIR/pylib $TMPDIR/*.png
```

Result: not kept, because it reads the paper's text.

**Agent**

The cleanup `rm` got that whole command blocked, so none of the edits were made. I'll apply them with the Edit tool and leave the temp files in place.

**Agent calls Bash**

```bash
grep -n -A1 -E 'data: with_inputs|Choice Probability\). First|whether a unit counts when|^    two-odor block of multiple' claims/feierstein-2006.yaml
```

```
172:  data: with_inputs
173-  expected:
--
365:    Open details are TRIALS, and whether a unit counts when (a) either side is significant or (b) a
366-    side is chosen, the preferred one. Reproduced when the value is within tolerance under one
--
407:    takes each unit's higher value of A and B (Experimental Procedures, Choice Probability). First,
408:    two-odor block of multiple-odor sessions; in mixture sessions stimuli are grouped by response
409-    category (Supplemental Data, Choice probability analysis). At least ten trials per condition,
```

**Agent calls Read**

```json
{
 "file_path": "claims/feierstein-2006.yaml",
 "offset": 165,
 "limit": 250
}
```

```
165	- id: odor-sampling-and-movement-times
166	  statement: Odor sampling lasted 255 ms and movement to the goal port 386 ms (grand averages of
167	    medians); compared with unimplanted rats, sampling was similar (223 ms) and movement slower
168	    (274 ms).
169	  source: Results, Task and Recordings, paragraph 2
170	  quote: odor-sampling time (see Experimental Procedures) was similar (223 versus 255 ... grand
171	    average of medians), but movement time was somewhat slower (274 versus 386
172	  data: with_inputs
173	  expected:
174	  - quantity: odor sampling duration, grand average of medians
175	    value: 255
176	    tolerance: 49
177	    unit: ms
178	  - quantity: movement time, grand average of medians
179	    value: 386
180	    tolerance: 84
181	    unit: ms
182	  criterion: Odor sampling duration is odor valve opening to odor port exit less 100 ms for the odor
183	    delay; movement time is odor port exit to goal port entry (Behavioral Analysis). The median is
184	    taken per session (Figure 1D legend). The grand average is (a) over sessions within a rat and
[... 230 more lines not kept]
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/feierstein-2006.yaml",
 "old_string": "  data: with_inputs\n",
 "new_string": ""
}
```

```
The file claims/feierstein-2006.yaml has been updated successfully.
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/feierstein-2006.yaml",
 "old_string": "whether a unit counts when (a) either side is significant or (b) a\n    side is chosen, the preferred one. Reproduced",
 "new_string": "whether a unit counts when (a) the odors of either side differ or\n    (b) only when those of its preferred side do. Reproduced"
}
```

```
The file claims/feierstein-2006.yaml has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	# Claims for Feierstein, Quirk, Uchida, Sosulski & Mainen (2006), Neuron 51:495-507, on CRCNS ofc-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
...
361	  criterion: Stimulus epoch rates. Four-odor sessions use ROC on the two odors of each side, with the
362	    permutation test; six-odor sessions use a Kruskal-Wallis test on the three odors of each side
363	    (Selectivity Analysis), at p < 0.01, at least ten trials per odor. Tolerance is two cells of 57.
364	    Open details are TRIALS, and whether a unit counts when (a) the odors of either side differ or
365	    (b) only when those of its preferred side do. Reproduced when the value is within tolerance under one
366	    combination and is below the category-selective fraction (multiodor-category-selective).
367	- id: fig3c-stimulus-time-course
368	  statement: In stimulus-selective units the average response to the preferred odor rises about 100 to
```

**Agent calls Edit**

```json
{
 "replace_all": false,
 "file_path": "claims/feierstein-2006.yaml",
 "old_string": "Choice Probability). First,\n    two-odor block of multiple-odor sessions; in mixture sessions stimuli are grouped by response\n    category (",
 "new_string": "Choice Probability). In\n    multiple-odor sessions only the first block, with two odors, is used; in mixture sessions stimuli\n    are grouped by response category ("
}
```

```
The file claims/feierstein-2006.yaml has been updated successfully.

You may not have seen this part of the file. Its first lines and the lines around your edit:
1	# Claims for Feierstein, Quirk, Uchida, Sosulski & Mainen (2006), Neuron 51:495-507, on CRCNS ofc-1.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
3	# protocol as stated in docs/protocol.md. The writer did not look at the dataset's data or files;
...
403	    unit: "%"
404	  criterion: For each stimulus, left against right choices (correct against error) by ROC on the rate in
405	    the 250 ms before odor port exit; a unit counts once if either stimulus is significant; the mean
406	    takes each unit's higher value of A and B (Experimental Procedures, Choice Probability). In
[your edit]
408	    are grouped by response category (Supplemental Data, Choice probability analysis). At least ten trials per condition,
409	    permutation p < 0.01 (header). The denominator is the units with ten left and ten right choices
410	    for a stimulus; the paper's is 172. Tolerance is the printed spread for the mean and two cells
411	    of 172 for the fraction. Open is what the choice probability of a stimulus is before the higher
```

**Agent calls Bash**

```bash
python tools/claims_check.py claims/feierstein-2006.yaml paper/10.1016-j.neuron.2006.06.032.txt; git diff --stat
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/feierstein-2006.yaml` with 39 claims. The schema and quote checker reports 0 problems.

**Text read:** the version of record (Neuron 51:495-507), including the Methods, and the full Supplemental Data (16 pages, Figures S1 to S5). I also viewed Figures 1, 3 to 9, S1 and S4 in the PDF; the few values read off a figure are marked as such. The paper links no code, and I did not look at the dataset's data.

**Counts**

| | Claims |
|---|---|
| With a quote | 38 |
| With an `inferred` note (the example-cells claim) | 1 |
| With statistics (the only between-group test printed, chi-square p > 0.5) | 1 |
| With a criterion | 39 |
| With expected values | 28 |

**Details left open, with the readings named**
- **Trials used:** correct trials only, or correct and error, where a panel does not say.
- **Denominators:** units with fewer than ten trials in a condition are kept as non-selective or dropped. For 133/463, it is all eligible units or only the modulated ones.
- **Epoch modulation:** the 250 ms windows sit at the epoch start, at the epoch end, or cover the whole epoch. The baseline is pooled or per trial type.
- **Return movement (41/221):** the Methods define no initiation window. Readings are goal port exit to odor port entry, or the last 250 or 500 ms before entry.
- **Choice probability:** the raw ROC area or the preferred-side area, and whether units with enough trials for only one stimulus count.
- **Choice-history regression:** with or without an intercept (the printed equations have none), how the SEM is computed, and how the 10% subsets are drawn.
- **Multiple odors:** which units make up the 39 and 36, and whether either side or only the preferred side counts.
- **Joint location and outcome coding (36/106):** which sets of units are meant.
- **Smaller ones:** timing of the stimulus rise, PSTH normalization, what counts as a trial or a session span, and how grand averages are taken.
- **No test or bound given:** choice bias, recording depth, average coefficients, choice-history drift and "roughly balanced" rates. The stand-ins I chose are named in each criterion. Those for drift, balance and the average coefficients are marked as deviations; those for bias and depth use the paper's only correlation test.

**Inconsistencies in the paper** (the first three are noted in the file header)
- 598 units less 8% gives about 550, not 544.
- The text says 8 of 221 cells depend on past choices; Figure 7B suggests about 18.
- The joint location and outcome count is 40 in one sentence and 36 in the next.
- The example rat in Figure 1 has 15 sessions, but no rat in the archive's description does (22, 7, 13, 12, 13). This one is not in the file.

**Missing from the paper:**
- The names of most example cells.
- The test used for the "no correlation" findings.
- The definition of spike width.

**Not cleaned up:** a command that included deleting my temporary files was denied. A PDF renderer and page images remain in `/tmp/claude-1001`, outside the repository.

## End of run

34 turns, 5 minutes, $2.09 at API prices, result: success.
