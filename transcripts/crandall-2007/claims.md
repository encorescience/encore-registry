# crandall-2007 · claims · run 51158580332

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md
```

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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1152-jn.00907.2006.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/am-2.data-description.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper papers/datasets/crandall* papers/author-notes/crandall* ; cat papers/datasets/crandall*; grep -n -A12 crandall-2007 papers/keys.yaml; ls claims | grep -i -E 'cran|asari|am-'; head -c 6000 tools/claims_check.py
```

```
ls: cannot access 'papers/author-notes/crandall*': No such file or directory
-rw-r--r-- 1 runner runner 259 Dec 22 20:12 papers/datasets/crandall-2007.yaml
-rw-r--r-- 1 runner runner 288 Dec 22 20:12 papers/datasets/crandall-2026.yaml

paper:
total 860
drwxr-xr-x  2 runner runner   4096 Dec 22 20:19 .
drwxr-xr-x 20 runner runner   4096 Dec 22 20:19 ..
-rw-r--r--  1 runner runner 795095 Dec 22 20:19 10.1152-jn.00907.2006.pdf
-rw-r--r--  1 runner runner  61004 Dec 22 20:19 10.1152-jn.00907.2006.txt
-rw-r--r--  1 runner runner   8571 Dec 22 20:19 am-2.data-description.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1152/jn.00907.2006
title: Developmental Modulation of the Temporal Relationship Between Brain and Behavior
datasets:
- archive: crcns
  id: am-2
  relation: primary
# The datasets this paper is tested on (docs/paper-first.md).
[... 136 more lines not kept]
```

**Agent**

The main text and Methods are there. The supplement (Suppl. Figs. 1-6 and videos) isn't, so I'll check how the registry has handled that before, along with the schema and the PDF figures.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; grep -il "supplement.*\(not supplied\|not available\|missing\|not under\|was not\)" claims/*.yaml | head -20; grep -ih -B1 -A3 "supplement.*\(not supplied\|missing\|not under\|was not\)" claims/*.yaml | head -90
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
[... 443 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1152-jn.00907.2006.pdf",
 "pages": "2-10"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

Precedent is clear: proceed when the main results rest on the main text. I'll render the PDF pages another way.

**Agent calls Bash**

```bash
echo $TMPDIR; which mutool gs convert magick pdfimages; python -c "
import fitz,os
d=fitz.open('paper/10.1152-jn.00907.2006.pdf')
for i in (3,4,5,6,8,9):
    pass
for i in range(10): d[i].get_pixmap(dpi=170).save(os.environ['TMPDIR']+f'/p{i+1}.png')
"; python -c "import pypdf" ; python -c "import pypdfium2"; ls $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $PWD; python -m pip install -q --target $TMPDIR/pylib pymupdf 2>&1 | tail -3; mkdir -p $TMPDIR/pg; PYTHONPATH=$TMPDIR/pylib python -c "
import fitz,os
d=fitz.open('paper/10.1152-jn.00907.2006.pdf')
for i in range(10): d[i].get_pixmap(dpi=170).save(os.environ['TMPDIR']+f'/pg/p{i+1}.png')
"; ls $TMPDIR/pg
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p2.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p4.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p7.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p9.png"
}
```

Result: no output.

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/p10.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $PWD; PYTHONPATH=$TMPDIR/pylib python -W ignore -c "
import pymupdf as f,os
d=f.open('paper/10.1152-jn.00907.2006.pdf')
T=os.environ['TMPDIR']+'/pg/'
def c(p,a,b,x,y,n,dpi=330):
    r=d[p].rect; d[p].get_pixmap(dpi=dpi,clip=f.Rect(r.width*a,r.height*b,r.width*x,r.height*y)).save(T+n)
c(3,0,.5,1,.95,'f2.png',260)
c(4,0,.05,1,.95,'f3.png',260)
c(6,0,.6,1,.97,'f4.png',260)
c(8,.3,.35,1,.97,'f6.png',260)
"
```

Result: not kept, because it reads the paper's text.

**Agent**

The PDF renders, and it resolves the garbled symbols (≥, <, ±) and shows the figure axes. Before writing, I'll check whether the reported statistics agree with each other.

**Agent calls Bash**

```bash
python - <<'E'
try:
    from scipy import stats as s
except ImportError: raise SystemExit('no scipy')
import math
def t(m1,e1,n1,m2,e2,n2): return s.ttest_ind_from_stats(m1,e1*n1**.5,n1,m2,e2*n2**.5,n2)
for a in [(26.31,2.25,18,15.38,1.72,18),(24.7,.3,216,23.1,.4,116),(20.3,.2,216,22.2,.2,116),(28.2,1.2,41,20.7,.4,103),(17.3,.7,41,24.1,.4,103)]: print(a,t(*a))
J=[27.1,26,25.7,25.3,24.5,23.4];A=[25.25,23.1,22.2,21.8,20.1,19.2]
print(s.mannwhitneyu(J,A,method='exact'),s.ranksums(J,A)); print(s.mannwhitneyu(range(6),range(6,12),method='exact'))
r=.61;n=37;tt=r*math.sqrt((n-2)/(1-r*r));print('r p',2*s.t.sf(tt,n-2))
p=[.21,.15,.14,.13];q=[.17,.13,.14,.22,.21,.26,.18]; p2=[.30,.08,.07,.10];q2=[.17,.09,.10,.33,.34,.29,.22]
for a,b in((p,q),(p2,q2)): print(s.ttest_ind(a,b).pvalue,s.ranksums(a,b).pvalue)
E
```

```
Exit code 1
no scipy
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/pg/f2.png"
}
```

Result: no output.

## Prompt

[Image: original 2145x1274, displayed at 2000x1188. Multiply coordinates by 1.07 to map to original image.]

**Agent**

The hand-computed checks are enough, so I'm writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/crandall-2007.yaml <<'E'
# Claims for Crandall, Aoki & Nick (2007), J Neurophysiol 97:806-816, "Developmental Modulation of
# the Temporal Relationship Between Brain and Behavior", doi:10.1152/jn.00907.2006.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-22, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, paper/10.1152-jn.00907.2006.txt (main text, Methods, legends,
# Table 1). PDF pages 2 to 7, 9 and 10 were rendered to read the figure axes, Table 1 and the
# symbols the text garbles ("<", ">", "+/-", "=" all print as one unknown character).
# Not supplied: the online supplement (Supplementary Figs. 1 to 6, Supplementary Videos 1 to 3).
# The main results rest on the main text. Four claims lean on the supplement and say so:
# burst-threshold-robust, supfig3-second-juvenile, supfig4-similarity-correlation and
# prepostmotor-phasic-all-stimuli.
# Code: the paper links none ("custom-written Matlab functions (by TA Nick)"), so none was read.
# The data set's own description says that a ToolBox of the laboratory's Matlab analysis code
# comes with the data. It is part of the data set's files, so this reader did not open it. Where it
# settles a detail named open below, the order of docs/protocol.md (Reader, step 2) applies.
# The data description (paper/am-2.data-description.txt) was read only to know what the data set
# is meant to hold; no claim comes from it.
#
# Data the paper used, in two sets.
# 1. Chronic population recordings in HVC, undirected song, no playback. One or two 50 um wires in
#    HVC per bird and a reference wire next to HVC; 44.1 kHz; neural signal amplified and filtered
#    300 to 10,000 Hz; microphone high-passed at 100 Hz. Five juveniles (earliest ages 62, 65, 66,
#    72 and 72 days; 6 electrodes) and four adults (Red-87 at 141 days, three over 200 days; 6
#    electrodes). Birds named: Blue-81 (Bu81), Blue-46, Blue-70 (Bu70), Black-161 (Blk161), Red-87.
#    Blue-70 was recorded on 37 days from 72 to 111 days of age (22,527 motifs).
# 2. Triode (one stereotrode) single-unit recordings in HVC of six juveniles of 53 to 62 days,
#    four of them with playback of noise, silence, tutor song, two conspecific songs and, in two
#    birds, the bird's own song. 16 units (Table 1).
# The data set's description covers set 1 only.
#
# THE BURST METHOD, used by every claim that says "the burst method" (Methods, Chronic population
# analysis, paragraphs 3 to 5, unless another place is given).
#   Preliminary songs: sounds lasting at least 500 ms with gaps of no more than 20 ms.
#   Canonical motif: one per bird, chosen by a skilled observer from the oldest day available.
#   Song envelope: band-pass 1 to 8 kHz, rectify, low-pass 50 Hz. All digital filters are FIR with a
#   Hamming window.
#   Motif extraction: cross-correlate the envelopes of canonical motif and preliminary songs; sharp
#   peaks give motif onsets; cut out song and neural signal over the motif.
#   Neural envelope: band-pass 300 to 6,000 Hz, rectify, low-pass 50 Hz.
#   Burst: a continuous period above the mean of the neural motif activity of the same day.
#   Burst duration and burst rate are taken motif by motif (Figure 2 legend).
# What the paper leaves open in it, with the readings its text allows:
#   O1. Which motif the observer chose. No times or files are given. Any repeated syllable sequence
#       of the bird's oldest day fits the text. The choice made is an assumption; the bird's
#       sonogram in Figure 2A (Blue-46), 2B (Black-161) or 3A (Blue-70) guides it where there is
#       one, and a second candidate motif is run as a variant.
#   O2. How high a "sharp peak" must be. Readings are (a) the cut that gives the motif counts the
#       paper prints (Blk161, 116 and 103 motifs at 6 and 7 days after implant; Bu70, 216 at 6
#       days and 22,527 over all days; Bu81, 41 at 7 days), carried to the other birds, or (b) one
#       fixed normalized correlation for all birds, shown at several levels. The restriction to
#       motifs within 1 SD of the mean envelope is for the line drawings of Figures 2 and 3 only.
#   O3. Filter lengths, and whether filtering is zero-phase. A short filter does not reach a 50 Hz
#       cutoff at 44.1 kHz, so the length can change burst duration. Readings are (a) a length whose
#       response does fall off near 50 Hz, the plain meaning of the text, and (b) a shorter length if
#       the laboratory's code shows one. (a) is run at two lengths.
#   O4. Whether the neural signal is the HVC wire alone or the HVC wire minus the reference wire.
#       The Methods call the extra wire a "reference electrode" and do not say where the subtraction
#       is done. Readings are (a) wire minus reference and (b) the wire as stored.
#   O5. Burst rate. Readings are (a) number of bursts divided by motif duration and (b) the inverse of
#       the interval between burst onsets.
#   O6. Bursts cut by the edge of the motif. Readings are (a) kept and (b) left out.
#   O7. The mean of a recording. Readings are (a) the mean over motifs of each motif's mean ("motif by
#       motif", Figure 2 legend) and (b) the mean over all bursts, the unit the degrees of freedom
#       of the duration ANOVA imply (267,353).
#
# Places where the paper does not agree with itself, for the author to know.
#   Figure 2D plots burst rates of about 11.8 to 14.6 Hz (juvenile) and 16 to 18.9 Hz (adult), while
#   the text gives 20.3 Hz (Bu70) and 22.2 and 24.1 Hz (Blk161), and Figure 3E starts near 21 Hz for
#   Blue-70. Rates in Figure 2D are on another scale or from another definition, not stated.
#   The ANOVAs of the Blue-70 series have 24 numerator degrees of freedom (25 groups) and the rate
#   ANOVA 15,825 error degrees of freedom, while Figure 3 has 37 days and 22,527 motifs.
#   The auditory response window is 250 to 750 ms in the Methods and 250 to 700 ms in the Results.
#
# Tolerances are 10% of the reported value. The paper's SEs are not used as tolerances, since they
# cover the spread over motifs or days and not the observer's choice of motif (O1) or the draw of
# silent periods, which the paper does not let anyone repeat.
# Thresholds marked "this file's" are the reader's, set before any analysis, where the paper gives none.
schema_version: 2
paper: doi:10.1152/jn.00907.2006
claims:
- id: fig1-activity-outlasts-vocalization
  statement: In juveniles HVC population activity begins hundreds of milliseconds to seconds before
    a vocalization and continues for up to seconds after it, while in adults it is tightly locked to
    the vocalization.
  source: Figure 1, A and B; Results, Vocal-associated activity in HVC changes with development,
    paragraph 1
  quote: In the HVC of juvenile zebra finches, activity can begin hundreds of milliseconds to seconds
    before vocalization and continue seconds after (A; bird Blue-81, age 67 days). HVC activity in
    adults is tightly locked to the vocalization
  criterion: The paper shows this with one recording per group (Blue-81 at 67 days, Black-161) and
    names no measure of onset or offset. Judged on the quantities Figure 1 draws, the neural
    amplitude envelope (Methods, band-pass 300 to 6,000 Hz, rectified, low-pass 50 Hz) against
    baseline activity, before the onset and after the offset of the vocalization. The baseline (the
    dotted line) is not defined; the readings are (a) the mean envelope of silent periods between
    vocalizations, the ongoing activity of the Methods, and (b) the mean envelope of the quietest
    stretch of the same recording. Lead and lag are the time the envelope, averaged over
    vocalizations, stays above baseline without a break before onset and after offset. Reproduced
    when, under one reading, both lead and lag are at least 200 ms in Blue-81 (this file's floor for
    "hundreds of milliseconds") and both are shorter in Black-161. Partially reproduced when that
    holds for only one of lead and lag. The other birds are reported as well. If the recordings do
    not reach far enough beyond the vocalization to see a return to baseline, the lead or lag is a
    lower bound and is reported as one.
- id: near-vocalization-rms
  statement: HVC activity in silent periods near vocalizations is greater in juveniles (RMS 26.31 uV)
    than in adults (15.38 uV).
  source: Results, Vocal-associated activity in HVC changes with development, paragraph 1
  quote: We found that HVC near-vocalization activity in juveniles was significantly greater than that
    of adults
  statistics:
  - test: two-tailed Student's t-test
    p: 0.0005
    p_relation: "<"
    n: 18 juvenile days and 18 adult days
  expected:
  - quantity: juvenile RMS in silent periods within 5 s of vocalization
    value: 26.31
    tolerance: 2.63
    unit: uV
  - quantity: adult RMS in silent periods within 5 s of vocalization
    value: 15.38
    tolerance: 1.54
    unit: uV
  criterion: From the Methods (Chronic population analysis, paragraph 2), RMS of the neural recording
    in 2 s silent periods between vocalizations, within 5 s of a vocalization, 20 randomly selected
    periods per day, 3 days per electrode (18 days per group from 6 electrodes), one mean per day, and
    a two-tailed Student's t-test of juvenile against adult days. Reproduced when juveniles are
    higher with p < 0.05 and both means are within tolerance; partially reproduced when juveniles are
    higher with p < 0.05 but a mean is out of tolerance. Open, which 3 days; the readings are (a) the
    three youngest days of each electrode, (b) three days at random. Open, the band of the RMS; the
    readings are (a) the recording as acquired (300 to 10,000 Hz) and (b) the 300 to 6,000 Hz band
    of the burst analysis. Whether the reference is subtracted is O4 of the opening comment. Periods
    shorter than 2 s are not the paper's measure; a test on them is a deviation.
- id: fig2c-burst-duration
  statement: HVC activity bursts during learned song motifs are longer in juveniles than in adults.
  source: Figure 2C; Results, Activity bursts during learned motifs are longer in juveniles,
    paragraph 3
  quote: group comparison of bursts ... across HVC activity motifs reveals that the mean duration of
    HVC activity bursts decreases, whereas the mean rate of bursts increases with development
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.02
    p_relation: "<"
    n: 6 electrodes in 5 juveniles and 6 electrodes in 4 adults
  criterion: The burst method of the opening comment, with its open points O1 to O4, O6 and O7. Each
    electrode gives one value, the mean burst duration of its recording (Methods, "Each electrode
    contributed one datum per comparison"), and the groups are compared with a Wilcoxon rank-sum
    test at alpha 0.05. The Methods compare "means of the youngest juvenile and adult recordings";
    the readings are (a) the youngest day with motifs of every bird, juvenile and adult, and (b)
    the youngest day of each juvenile and all days of each adult. Reproduced when juvenile durations
    are higher with p < 0.05; partially reproduced when the juvenile median is higher without
    significance. The paper prints no group means; the points of Figure 2C read about 23.4 to
    27.1 ms (juvenile) and 19.2 to 25.3 ms (adult), for comparison only.
- id: fig2d-burst-rate
  statement: The rate of HVC activity bursts during learned song motifs is higher in adults than in
    juveniles.
  source: Figure 2D; Results, Activity bursts during learned motifs are longer in juveniles,
    paragraph 3
  quote: In addition, the rate of bursts was higher in adults. Statistics on group data revealed that
    both burst duration and rate were significantly different between adults and juveniles
  statistics:
  - test: Wilcoxon rank-sum test
    p: 0.02
    p_relation: "<"
    n: 6 electrodes in 5 juveniles and 6 electrodes in 4 adults
  criterion: As fig2c-burst-duration (burst method, one value per electrode, Wilcoxon rank-sum at
    alpha 0.05, the same two readings of the recordings compared), with the mean burst rate under both
    readings of O5. Reproduced when adult rates are higher with p < 0.05; partially reproduced when
    the adult median is higher without significance. The points of Figure 2D read about 11.8 to
    14.6 Hz (juvenile) and 16.0 to 18.9 Hz (adult), below the rates the text gives for single birds
    (opening comment), so the values are reported and not judged.
- id: burst-threshold-robust
  statement: The differences in burst duration and rate do not depend on the burst threshold; they
    hold when the median or the mean plus one SD replaces the mean.
  source: Methods, Chronic population analysis, paragraph 5 (Supplementary Fig. 1)
  quote: The findings that we report were not dependent on a specific threshold (mean) because they
    held if median or mean ... were used instead
  criterion: Supplementary Fig. 1 was not supplied, so which findings it shows is not known. The
    reading used is the group comparison of Figure 2, C and D. fig2c-burst-duration and
    fig2d-burst-rate are repeated with the threshold at the median and at the mean plus 1 SD of the
    same day's neural motif activity, all else unchanged. Reproduced when all four tests (two
    thresholds, duration and rate) give the paper's direction with p < 0.05; partially reproduced
    when some do. The Blue-70 series of Figure 3 under both thresholds is shown as a variant.
- id: implant-day6-comparison
  statement: With days since implantation matched at 6, bursts are shorter and more frequent in an
    adult (Blk161, 23.1 ms and 22.2 Hz) than in a juvenile (Bu70, 24.7 ms and 20.3 Hz).
  source: Results, Activity bursts during learned motifs are longer in juveniles, paragraph 4
  quote: Controlling for implant days, we found that burst duration and rate were significantly
    different between adults and juveniles
  statistics:
  - about: burst duration, Blk161 against Bu70
    test: t-test
    p: 0.0001
    p_relation: "<"
    n: 116 adult motifs and 216 juvenile motifs
  - about: burst rate, Blk161 against Bu70
    test: t-test
    p: 0.0001
    p_relation: "<"
    n: 116 adult motifs and 216 juvenile motifs
  expected:
  - quantity: Blk161 burst duration, 6 days after implant
    value: 23.1
    tolerance: 2.31
    unit: ms
  - quantity: Blk161 burst rate, 6 days after implant
    value: 22.2
    tolerance: 2.22
    unit: Hz
  - quantity: Bu70 burst duration, 6 days after implant
    value: 24.7
    tolerance: 2.47
    unit: ms
  - quantity: Bu70 burst rate, 6 days after implant
    value: 20.3
    tolerance: 2.03
    unit: Hz
  criterion: The burst method of the opening comment, one value per motif, and a t-test over motifs
    (the paper says "t-test"; the two-tailed Student's test is the one its Methods name). Reproduced
    when the juvenile has longer bursts and a lower rate, each with p < 0.05 (the alpha of the
    Methods), and all four means are within tolerance under one combination of the readings O2 to O6;
    partially reproduced when only one of the two differences holds, or both hold with a mean out of
    tolerance. The tolerances are wider than the differences, so the directions and tests carry
    the claim. The bound P < 0.0001 is reported and not required; for duration it does not
    follow from the printed means and SEs, which give t of about 3.2. Days implanted are counted as
    recording date minus surgery date; counting the surgery day as day 1 is a variant.
- id: implant-day7-comparison
  statement: With days since implantation matched at 7, bursts are shorter and more frequent in an
    adult (Blk161, 20.7 ms and 24.1 Hz) than in a juvenile (Bu81, 28.2 ms and 17.3 Hz).
  source: Results, Activity bursts during learned motifs are longer in juveniles, paragraph 4
  quote: Controlling for implant days, we found that burst duration and rate were significantly
    different between adults and juveniles
  statistics:
  - about: burst duration, Blk161 against Bu81
    test: t-test
    p: 0.0001
    p_relation: "<"
    n: 103 adult motifs and 41 juvenile motifs
  - about: burst rate, Blk161 against Bu81
    test: t-test
    p: 0.0001
    p_relation: "<"
    n: 103 adult motifs and 41 juvenile motifs
  expected:
  - quantity: Blk161 burst duration, 7 days after implant
    value: 20.7
    tolerance: 2.07
    unit: ms
  - quantity: Blk161 burst rate, 7 days after implant
    value: 24.1
    tolerance: 2.41
    unit: Hz
  - quantity: Bu81 burst duration, 7 days after implant
    value: 28.2
    tolerance: 2.82
    unit: ms
  - quantity: Bu81 burst rate, 7 days after implant
    value: 17.3
    tolerance: 1.73
    unit: Hz
  criterion: As implant-day6-comparison, with Blk161 and Bu81 at 7 days. If Bu81 has two HVC
    electrodes, the paper does not say which was used; the readings are each electrode alone.
- id: canonical-motif-longer-in-adults
  statement: The canonical motif of every adult is longer than that of every juvenile.
  source: Results, Activity bursts during learned motifs are longer in juveniles, paragraph 1
  quote: The canonical motifs of all of our adults were longer in duration than all of the canonical
    motifs of our juveniles
  criterion: Duration of the one canonical motif per bird, chosen from the bird's oldest day (Methods,
    Chronic population analysis, paragraph 3), 4 adults against 5 juveniles. Reproduced when the
    shortest adult motif is longer than the longest juvenile motif; partially reproduced when only
    the adult median is longer. The motifs were picked by an observer and are not identified (O1),
    so the outcome rests on the picks. They are fixed before durations are compared, and the
    result with the second candidate motif of each bird is shown.
- id: fig3d-duration-falls-with-age
  statement: In one finch recorded through the sensorimotor phase (Blue-70, 72 to 111 days), the
    duration of HVC bursts during motifs decreases with age.
  source: Figure 3D; Results, HVC vocal activity is sculpted daily during song development,
    paragraph 1
  quote: longitudinal recordings from the same finch reveal that the duration of activity bursts
    decreased and their rate increased as song learning proceeded
  statistics:
  - test: ANOVA, burst duration across age
    statistic: F(24,267353) = 63.8
    p: 0.0001
    p_relation: "<"
    n: bird Blue-70; 22,527 motifs over 37 days in Figure 3
  criterion: The burst method of the opening comment on every recording day of Blue-70, and a one-way
    ANOVA of burst duration with day as the factor at alpha 0.05 (Methods, "Comparison of activity
    across age within the same finch"). The error degrees of freedom show single bursts as the
    unit; motif means are a variant. Reproduced when the ANOVA has p < 0.05 and the mean of the daily
    means before 80 days is higher than that after 85 days (the paper places the change at about 80
    to 85 days). Not reproduced when the direction is absent. The ANOVA has 25 groups and Figure 3
    has 37 days, and the paper does not say which days were left out; the reading used is all days,
    and F is reported and not judged.
- id: fig3e-rate-rises-with-age
  statement: In the same finch (Blue-70) the rate of HVC bursts during motifs increases with age.
  source: Figure 3E; Results, HVC vocal activity is sculpted daily during song development,
    paragraph 1
  quote: longitudinal recordings from the same finch reveal that the duration of activity bursts
    decreased and their rate increased as song learning proceeded
  statistics:
  - test: ANOVA, burst rate across age
    statistic: F(24,15825) = 92.2
    p: 0.0001
    p_relation: "<"
    n: bird Blue-70; 22,527 motifs over 37 days in Figure 3
  criterion: As fig3d-duration-falls-with-age, with burst rate per motif (the unit the error degrees
    of freedom show) under both readings of O5. Reproduced when the ANOVA has p < 0.05 and the mean
    of the daily means after 85 days is higher than that before 80 days.
- id: fig3de-transition-and-plateau
  statement: In Blue-70 the change from long bursts at a low rate to short bursts at a higher rate
    falls at about 80 to 85 days, and both measures plateau at adult values at about 90 days, with
    day-by-day shaping and no abrupt crystallization.
  source: Figure 3, D and E; Results, HVC vocal activity is sculpted daily during song development,
    paragraph 1
  quote: An abrupt crystallization of HVC activity was not observed, but instead motif burst duration
    and rate were shaped daily and plateaued at adult values at the approximate time of song
    crystallization (about 90 days) ... Comparison across all days revealed a transition from long
    bursts at a low rate to short bursts at a higher rate at about 80-85 days
  depends_on:
  - fig3d-duration-falls-with-age
  - fig3e-rate-rises-with-age
  criterion: The paper reads this off the daily means and gives no test. Two parts, on the daily means
    of the two claims it depends on. Transition, the single split of the days that best separates the
    daily means into two levels (least squares, this file's measure) falls between 78 and 87 days,
    which is 80 to 85 widened by 2 days (this file's margin for "about"). Plateau, the mean of the
    daily means from 90 days on lies within the range of the adult electrodes' means, computed as in
    fig2c-burst-duration and fig2d-burst-rate. Reproduced when both parts hold for duration and for
    rate; partially reproduced when some of the four hold. "Shaped daily" is described from the
    plotted daily means and not judged.
- id: fig4a-entropy-variance-falls
  statement: The entropy variance of a single tracked syllable of Blue-70 decreases during vocal
    learning.
  source: Figure 4A; Results, Transitions in HVC activity correlate with behavioral changes,
    paragraph 1
  quote: The entropy variance feature of a single syllable decreased during vocal learning
  criterion: From the Methods (Behavioral analysis) and the Results paragraph, syllables extracted from
    50 randomly selected motifs per day, clustered in Sound Analysis Pro on duration, mean pitch,
    mean entropy, mean FM and mean goodness of pitch, with default zebra finch settings; the
    longest-duration syllable is followed and its entropy variance averaged per day. The paper gives no
    test of the decrease. Reproduced when the daily mean has a negative Pearson correlation with age
    at p < 0.05 (this file's test, with the coefficient the paper uses in Figure 4B) and is lower
    after 85 days than before 80. Open, the segmentation threshold and the program's version; a
    reimplementation of its features is a deviation and must state how entropy and its variance are
    computed. The Figure 4A insets (250 ms frames) help to identify the syllable. Daily means in
    Figure 4A read about 2.8 at the start and 2.0 to 2.3 after 95 days, for comparison only.
- id: fig4b-burst-duration-entropy-variance
  statement: Across days in Blue-70, HVC burst duration correlates with the entropy variance of the
    syllable (Pearson r = 0.61).
  source: Figure 4B; Results, Transitions in HVC activity correlate with behavioral changes, paragraph 1
  quote: correlation between entropy variance and HVC motif burst duration was significant for this
    finch
  statistics:
  - test: Pearson correlation
    statistic: r = 0.61
    p: 0.0001
    p_relation: "<"
    n: days of bird Blue-70
  depends_on:
  - fig3d-duration-falls-with-age
  - fig4a-entropy-variance-falls
  expected:
  - quantity: Pearson r between daily entropy variance and daily burst duration
    value: 0.61
    tolerance: 0.061
  criterion: Pearson correlation over days of the daily mean burst duration (fig3d) with the daily mean
    entropy variance (fig4a). Reproduced when r is within tolerance and p < 0.05; partially
    reproduced when r is positive with p < 0.05 and outside the tolerance. Each day draws 50 motifs
    at random, so r varies with the draw.
- id: supfig3-second-juvenile
  statement: In another juvenile finch HVC burst duration also correlates with syllable entropy
    variance, whichever way that feature changes with development.
  source: Results, Transitions in HVC activity correlate with behavioral changes, paragraph 1
    (Supplementary Fig. 3)
  quote: Analysis of entropy variance data from another juvenile finch ... indicated that HVC burst
    duration correlated with entropy variance regardless of the direction of developmental change of
    this syllable feature
  criterion: Supplementary Fig. 3 was not supplied, so the bird, r and p are not known. The method of
    fig4b-burst-duration-entropy-variance on another juvenile recorded over several days. The readings
    are each such juvenile in turn. The sign of r is not given; the text implies that it follows the
    direction in which entropy variance changes. Reproduced when, in at least one other juvenile, the
    Pearson correlation has p < 0.05 and a sign that agrees with burst duration falling with age.
    All juveniles tried are reported, with their number, since trying several raises the chance of
    one passing.
- id: supfig4-similarity-correlation
  statement: Song maturity, measured as the similarity of each day's motifs to those of the most mature
    day, correlates with HVC burst duration, so that bursts shorten as song matures.
  source: Results, Transitions in HVC activity correlate with behavioral changes, paragraph 1
    (Supplementary Fig. 4)
  quote: As with syllable entropy variance, song maturity and HVC burst duration were correlated ...
    Collectively, these data indicate that the time course of the shortening of HVC bursts parallels
    the maturation of song behavior
  depends_on:
  - fig3d-duration-falls-with-age
  criterion: Supplementary Fig. 4 was not supplied, so the bird, r and p are not known. From the Methods
    (Behavioral analysis), the Sound Analysis Pro percentage similarity of 25 randomly selected motifs
    of each day to 25 randomly selected motifs of the most mature day, defaults for zebra finch,
    averaged per day and correlated over days with the daily mean burst duration (Pearson, as in
    Figure 4B). The abstract gives the sign ("inversely correlated with song maturation"). The bird is
    read as (a) Blue-70, the bird of Figures 3 and 4, or (b) the second juvenile of Supplementary
    Fig. 3. Reproduced when r is negative with p < 0.05 under one reading. Open, the program's
    comparison mode, and whether the most mature day itself is a point; the correlation is run with
    and without it.
- id: table1-pre-and-postmotor-neurons
  statement: Single HVC neurons in singing juveniles fire both before and after vocalizations; 4 of the
    16 units of Table 1 are pre/postmotor, 7 premotor only and 5 neither.
  source: Table 1; Figure 5D; Results, A subset of single HVC neurons are both premotor and postmotor,
    paragraph 3
  quote: we found that single HVC neurons fired both before and after vocalization
  expected:
  - quantity: pre/postmotor units
    value: 4
    tolerance: 0.4
  - quantity: premotor-only units
    value: 7
    tolerance: 0.7
  - quantity: units with neither
    value: 5
    tolerance: 0.5
  criterion: From the Methods (Chronic single-unit analysis), units sorted with KlustaKwik on energy,
    derivative of energy and first principal component of each wire, kept when L-ratio < 0.05 and
    isolation distance > 16; spike rate in the 50 ms before and the 50 ms after vocalizations against
    baseline in 500 ms bins without vocalization or playback; a unit is pre/postmotor when both are
    significantly above baseline (Table 1 legend). The test is not named; the readings are the tests
    the paper uses elsewhere for two groups, (a) Student's t-test and (b) Wilcoxon rank-sum, at alpha
    0.05. Reproduced when the three counts match under one reading; partially reproduced when at least
    one unit is pre/postmotor and the counts differ.
- id: table1-interneurons-premotor-projection-not
  statement: All putative interneurons are active before vocalizations, while neurons with wide spikes
    (putative projection neurons) do not raise their firing immediately before vocalization.
  source: Table 1; Results, Pre/postmotor neurons respond to auditory stimuli and belong to a putative
    subclass of interneurons, paragraph 2
  quote: All putative interneurons were active before vocalizations ... Neurons with longer-duration
    action potentials (putative projection neurons) ... did not increase their firing rate immediately
    before vocalization
  depends_on:
  - table1-pre-and-postmotor-neurons
  criterion: Units typed by spike width (negative to positive peak, and at 25% of the positive peak;
    Methods, Chronic single-unit analysis), following Rauske et al. 2003. The cutoff is not printed;
    in Table 1 the interneurons run from 0.13 to 0.26 ms peak to peak and the others from 0.35 to
    0.43 ms, so any cut between 0.26 and 0.35 ms gives the same groups. Premotor activity as in
    table1-pre-and-postmotor-neurons. Reproduced when every narrow-spike unit is significantly above
    baseline in the 50 ms before vocalization and no wide-spike unit is; partially reproduced when
    there is one exception in all.
- id: table1-spike-width-same
  statement: The spike widths of interneurons that also fire after vocalization do not differ from those
    of premotor-only neurons.
  source: Table 1; Results, Pre/postmotor neurons respond to auditory stimuli and belong to a putative
    subclass of interneurons, paragraph 2
  quote: The spike widths of these neurons that fired after vocalizations were not different from those
    of premotor-only neurons
  depends_on:
  - table1-pre-and-postmotor-neurons
  criterion: A claim of absence for which the paper names no test and prints no p. The two-tailed
    Student's t-test, the test its Methods name first for two groups, at alpha 0.05, on the unit
    means of the 4 pre/postmotor and 7 premotor-only units, for peak-to-peak width and for width at
    25% of the positive peak. Reproduced when neither differs; not reproduced when either does. The
    Wilcoxon rank-sum test is shown as a variant, and the size of the difference is given either way.
- id: prepostmotor-neurons-auditory
  statement: Pre/postmotor neurons also respond to auditory stimuli in awake juveniles (3 of 3 tested),
    while none of the 7 premotor-only neurons does.
  source: Table 1, column Auditory Response; Results, Pre/postmotor neurons respond to auditory stimuli
    and belong to a putative subclass of interneurons, paragraph 3
  quote: All pre/postmotor neurons were putative interneurons ... Pre/postmotor neurons were also
    auditory
  depends_on:
  - table1-pre-and-postmotor-neurons
  expected:
  - quantity: auditory units among the pre/postmotor units with playback
    value: 3
    tolerance: 0.3
  - quantity: auditory units among the premotor-only units
    value: 0
    tolerance: 0
  criterion: From the Methods (Chronic single-unit analysis), spike rates 250 to 750 ms after stimulus
    onset compared across stimuli with a one-way ANOVA and post hoc Tukey-Kramer at alpha 0.05; a unit
    is auditory when its response to at least one stimulus is significantly above baseline. The
    baseline is read as (a) the silence stimulus, as in Figure 6, I to K, or (b) the 500 ms baseline
    bins. Trials with movement or vocalization during the stimulus are discarded. Reproduced when both
    counts match under one reading; partially reproduced when pre/postmotor units are auditory and
    some premotor-only unit is too.
- id: prepostmotor-phasic-all-stimuli
  statement: Pre/postmotor neurons fire phasically, for about 250 ms, to every auditory stimulus.
  source: Results, Pre/postmotor neurons respond to auditory stimuli and belong to a putative subclass of
    interneurons, paragraph 3 (Supplementary Figs. 5 and 6)
  quote: These neurons fired phasically to all auditory stimuli for about 250 ms
  depends_on:
  - prepostmotor-neurons-auditory
  criterion: Supplementary Figs. 5 and 6 were not supplied and the text gives no test or bin width. Spike
    rate 0 to 250 ms after stimulus onset against the silence stimulus, one-way ANOVA with post hoc
    Tukey-Kramer at alpha 0.05 (the paper's test for auditory responses), for each pre/postmotor
    unit. Reproduced when every such unit is significantly above silence for every sound stimulus and
    its mean rate in 0 to 250 ms is above that in the later window; partially reproduced when this
    holds for some units or stimuli.
- id: fig6j-tutor-song-strongest
  statement: After the phasic burst, pre/postmotor neurons are activated most by the tutor song, though
    not significantly more than by other conspecific songs.
  source: Figure 6J; Results, Pre/postmotor neurons respond to auditory stimuli and belong to a putative
    subclass of interneurons, paragraph 3
  quote: these neurons were activated most by tutor song (Fig. 6J), although the response to tutor song
    was not significantly greater than that to other conspecific songs
  statistics:
  - about: tutor song against silence, the unit of Figure 6J
    test: ANOVA with post hoc Tukey-Kramer
    p: 0.05
    p_relation: "<"
  - about: tutor song against noise, the unit of Figure 6J
    test: ANOVA with post hoc Tukey-Kramer
    p: 0.05
    p_relation: "<"
  depends_on:
  - prepostmotor-neurons-auditory
  criterion: Spike rate after the phasic burst, compared across stimuli with a one-way ANOVA and post hoc
    Tukey-Kramer at alpha 0.05 (Methods). The window is (a) 250 to 700 ms after stimulus start
    (Results) or (b) 250 to 750 ms (Methods). Judged on the unit of Figure 6J, the others reported.
    Reproduced when the tutor song has the highest mean rate, significantly above silence and noise,
    and does not differ significantly from either conspecific song. The last part is a claim of
    absence and is judged on this test alone, in the window of the Results, which describe it.
    Partially reproduced when the tutor song is highest and another part fails. The bird's own song,
    played to two birds, is not in the figure.
- id: fig6j-conspecific-similarity-trend
  statement: The response to Conspecific Song 2, which is 80% similar to the tutor song, tends to be
    greater than that to Conspecific Song 1, which is 51% similar.
  source: Figure 6J; Results, Pre/postmotor neurons respond to auditory stimuli and belong to a putative
    subclass of interneurons, paragraph 3
  quote: response to Conspecific Song 2 (Fig. 6J; 80% similar to tutor song as computed by the Sound
    Analysis Pro software) ... tended to be greater than that to Conspecific Song 1 (51% similar)
  depends_on:
  - prepostmotor-neurons-auditory
  criterion: Same rates and windows as fig6j-tutor-song-strongest. The paper reports a tendency and no
    test of it. Reproduced when the mean rate to Conspecific Song 2 is higher than to Conspecific
    Song 1 in the unit of Figure 6J; the Tukey-Kramer result for the pair is reported. The
    similarities are taken as printed.
- id: fig6k-projection-neuron-inhibited
  statement: One putative projection neuron, identified as projecting to Area X, is inhibited by auditory
    stimuli.
  source: Figure 6K; Table 1, first row of Other; Results, Pre/postmotor neurons respond to auditory
    stimuli and belong to a putative subclass of interneurons, paragraph 2
  quote: One of these neurons was inhibited by auditory stimuli (Table 1; Fig. 6, blue cell)
  statistics:
  - about: conspecific songs 1 and 2 and tutor song, each against silence
    test: ANOVA with post hoc Tukey-Kramer
    p: 0.05
    p_relation: "<"
  criterion: For the blue unit of Figure 6 (peak-to-peak width 0.36 ms), spike rate 250 to 750 ms after
    stimulus onset, one-way ANOVA with post hoc Tukey-Kramer at alpha 0.05 (Methods). Reproduced when
    the rate is significantly below silence for both conspecific songs and the tutor song, as marked in
    Figure 6K; partially reproduced when for one or two of them. The 250 to 700 ms window of the
    Results is a variant. The antidromic identification is cited as unpublished and is not tested.
E
python tools/claims_check.py claims/crandall-2007.yaml paper/10.1152-jn.00907.2006.txt; grep -niE '—|rather' claims/crandall-2007.yaml; git status --short
python -c "
import yaml;c=yaml.safe_load(open('claims/crandall-2007.yaml'))['claims'];ids={x['id'] for x in c}
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','statistics','expected','criterion')],sum(len(x.get('statistics',[])) for x in c),[d for x in c for d in x.get('depends_on',[]) if d not in ids])"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/crandall-2007.yaml`. The checker finds every quote and reports 0 problems, and nothing is committed.

**Text read**
- I read the version of record in full (main text, Methods, legends, Table 1). I rendered the PDF pages to read the figure axes and the symbols the text garbles.
- **The supplement was not supplied** (Supplementary Figs. 1 to 6, Videos 1 to 3). I went ahead because the main results rest on the main text.
- The paper links no code. The data description mentions a laboratory Matlab ToolBox stored with the data. I did not open it, because it is part of the dataset's files.

**Claims:** there are 23, all with a quote and a criterion. Ten have statistics (13 entries) and six have expected values. Eight rest on single-unit recordings, which the dataset's description does not mention.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Canonical motif, picked by an observer and not identified | any repeated sequence from the oldest day; a second candidate is run as a variant |
| Cross-correlation cut for motifs | the cut that gives the paper's motif counts, or one fixed level |
| Filter length | one that truly cuts near 50 Hz, or a shorter one if the lab code shows it |
| Reference electrode | subtracted, or signal as stored |
| Burst rate | count over motif duration, or inverse of the onset interval |
| Bursts cut by the motif edge | kept, or left out |
| Averaging | motif by motif, or over all bursts |
| Adult days in the group comparison | youngest day, or all days |
| Near-vocalization RMS | the three youngest days or three at random; acquired band or 300 to 6,000 Hz |
| Baseline in Figure 1 | mean of silent periods, or the quietest stretch |
| Test for pre/postmotor activity | t-test, or rank-sum |
| Auditory baseline | silence stimulus, or 500 ms bins |
| Auditory window | 250 to 700 ms, or 250 to 750 ms |

- Sound Analysis Pro's version and segmentation settings are also open. No alternative readings are named for them.
- Where the paper gives no measure or cutoff, the criterion uses one I set and generally marks it "this file's". Examples are the 200 ms lead and lag, and the measure of the 80 to 85 day transition.

**Inconsistencies in the paper, recorded in the file**
- Figure 2D's burst rates (about 12 to 19 Hz) are below those in the text and Figure 3E (about 17 to 28 Hz).
- The ANOVAs imply 25 days, and the rate ANOVA about 15,850 motifs. Figure 3 reports 37 days and 22,527 motifs.
- P < 0.0001 for burst duration at 6 implant days does not follow from the printed means and SEs, which give t of about 3.2.

**Missing from the paper that a claim needed**
- **From the supplement:** four claims lean on it: `burst-threshold-robust`, `supfig3-second-juvenile`, `supfig4-similarity-correlation` and `prepostmotor-phasic-all-stimuli`. The birds, r and p values behind the two correlation claims are unknown.
- **From the main text:** no test is named for the spike-width comparison or for the fall in entropy variance.

## End of run

24 turns, 4 minutes, $1.68 at API prices, result: success.
