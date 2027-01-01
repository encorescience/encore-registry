# pavlov-2020 · claims · run 52959931909

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; cat tools/claims_check.py
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't find source path .git/config.worktree.lock: No such file or directory
```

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

**Agent calls Glob**

```json
{
 "pattern": "paper/*"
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

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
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
 "file_path": "paper/10.1038-s41598-020-72940-5.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Glob**

```json
{
 "pattern": "schemas/*"
}
```

```
schemas/paper-match.schema.json
schemas/entry.schema.json
schemas/record.schema.json
schemas/attempt.schema.json
schemas/claims.schema.json
```

**Agent**

The supplement is present as a docx but has no text extract, so I'll extract it into a temp directory.

**Agent calls Bash**

```bash
cat > $TMPDIR/x.py <<'E'
import zipfile,sys,re
import xml.etree.ElementTree as ET
z=zipfile.ZipFile(sys.argv[1]);print([(i.filename,i.file_size) for i in z.infolist()])
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
b=ET.fromstring(z.read('word/document.xml'))[0]
t=lambda e:''.join((x.text or '') if x.tag==W+'t' else '\t' for x in e.iter() if x.tag in(W+'t',W+'tab'))
for e in b:
    if e.tag==W+'tbl':
        for r in e.iter(W+'tr'): print(' | '.join(t(c) for c in r.iter(W+'tc')))
    else: print(t(e))
E
python3 -I $TMPDIR/x.py paper/*.docx > $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; cat $TMPDIR/supp.txt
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

**Agent calls Grep**

```json
{
 "pattern": "pavlov-2020|ds003655",
 "path": "
 "output_mode": "content",
 "head_limit": 40
}
```

```
papers/datasets/pavlov-2020.yaml:7:  id: ds003655
papers/keys.yaml:327:  10.1038/s41598-020-72940-5: pavlov-2020
papers/manifest.yaml:6175:  openneuro-ds003655:
papers/match/openneuro-ds003655.yaml:1:# Whether each paper OpenNeuro:ds003655 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
papers/match/openneuro-ds003655.yaml:5:  id: ds003655
targets/openneuro.json:45853:   "id": "ds003655",
targets/openneuro.json:45855:   "url": "https://openneuro.org/datasets/ds003655/versions/1.0.2",
targets/openneuro.json:45856:   "doi": "10.18112/openneuro.ds003655.v1.0.2",
transcripts/match/openneuro-ds003655/paper-match.md:1:# openneuro-ds003655 · paper-match · run 52957869833
transcripts/match/openneuro-ds003655/paper-match.md:8:cat papers/match/openneuro-ds003655.yaml; ls paper | grep -i 72940; grep -n -A60 -i 'step 1\|^## 1' docs/pipeline.md | head -120; grep -n -i -B2 -A25 ds003655 targets/openneuro.json | cut -c1-1500 | head -80; grep -n -A8 ds003655 papers/triage.yaml | head -30
transcripts/match/openneuro-ds003655/paper-match.md:12:# Whether each paper OpenNeuro:ds003655 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
transcripts/match/openneuro-ds003655/paper-match.md:16:  id: ds003655
transcripts/match/openneuro-ds003655/paper-match.md:30:45853:   "id": "ds003655",
transcripts/match/openneuro-ds003655/paper-match.md:46:curl -sS -m 60 https://openneuro.org/crn/graphql -H 'Content-Type: application/json' -d '{"query":"{snapshot(datasetId:\"ds003655\",tag:\"1.0.2\"){readme description{Name Authors DatasetDOI ReferencesAndLinks HowToAcknowledge} summary{subjects sessions tasks modalities size totalFiles} files{filename directory}}}"}' | head -c 9000
transcripts/match/openneuro-ds003655/paper-match.md:84:p='papers/match/openneuro-ds003655.yaml'
transcripts/match/openneuro-ds003655/paper-match.md:106:python tools/paper_match.py validate papers/match/openneuro-ds003655.yaml; git status --short
transcripts/
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/pavlov-2020.yaml; python3 - <<'E'
import json
t=open('targets/openneuro.json').read().split('\n')
print('\n'.join(t[45850:45885])[:2500])
E
mkdir $TMPDIR/s; cat > $TMPDIR/y.py <<'E'
import zipfile,sys,struct,os
z=zipfile.ZipFile(sys.argv[1]);o=sys.argv[2]
for n in z.namelist():
    if n.startswith('word/media/'): open(os.path.join(o,os.path.basename(n)),'wb').write(z.read(n))
d=z.read('word/media/image6.emf');p=0;from collections import Counter;c=Counter()
while p<len(d):
    t,s=struct.unpack_from('<II',d,p);c[t]+=1
    if t in(83,84):
        x,y,n,off=struct.unpack_from('<iiII',d,p+36)
        print(x,y,d[p+off:p+off+n*(2 if t==84 else 1)].decode('utf-16le' if t==84 else 'latin1'))
    if t==14 or s==0:break
    p+=s
print(c)
E
python3 -I $TMPDIR/y.py paper/*.docx $TMPDIR/s; ls $TMPDIR/s; which libreoffice inkscape convert; ls claims | head; git log --oneline -3 -- claims | cat
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/m.py <<'E'
import zipfile,sys,re
d=zipfile.ZipFile(sys.argv[1]).read('word/document.xml').decode()
print([re.sub('<[^>]+>',' ',m)[:600] for m in re.findall(r'<m:oMath>.*?</m:oMath>',d,re.S)])
i=d.find('variance of subject average'); print(re.sub('<[^>]+>','',d[i-300:i+1500]))
E
python3 -I $TMPDIR/m.py paper/*.docx; file $TMPDIR/s/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/image1.jpeg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/image2.jpeg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/image3.jpeg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/image4.jpeg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/image5.jpeg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/pavlov-2020.yaml <<'E'
# Claims for Pavlov & Kotchoubey (2020), Scientific Reports, "The electrophysiological underpinnings
# of variation in verbal working memory capacity", tested on OPENNEURO:ds003655.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC7527344, JATS, flattened to
# text), complete with Methods, and the supplement (41598_2020_72940_MOESM1_ESM.docx: Figures S1 to
# S5, Tables S1 to S4, model formulas). The numbers of Figure S5 were read from the text records of
# its embedded vector image. The images of the main figures (1 to 4) were not supplied; their legends
# are in the text, and no claim below takes a number from them. The paper links no analysis code, and
# none was read. No data file of the dataset was looked at, only its title, archive summary (156
# subjects, EEG, one task) and identifiers.
#
# Data the paper used (Methods): 156 participants (82 females, mean age 21.23, SD 3.22), left from 186
# after excluding 8 with overall accuracy below 60% and 22 with fewer than 12 clean trials in any
# condition. One session of a verbal working memory task: 2 tasks (Retention, cue word "forward";
# Manipulation, cue word "alphabetical") by 3 loads (5, 6, 7 Cyrillic letters), 20 consecutive trials per
# condition, blocks in random order. A trial: exclamation mark 200 ms, fixation 3000 ms, cue 600 ms,
# letters 3000 ms, delay 6700 ms, letter-digit probe 1000 ms, button press (correct or wrong). EEG from
# 19 electrodes (10-20 system, averaged earlobes reference) and 2 EOG, 500 Hz, 150 Hz low-pass.
# Measured variables: accuracy per trial, and spectral power per trial.
#
# SHARED EEG METHOD (the criteria call it by this name). From Methods, "EEG recording and
# preprocessing", "Time-frequency analysis" and "Statistics":
#   - ocular components removed by ICA (AMICA) on visual inspection; epochs still with artefacts
#     discarded on visual inspection;
#   - 1 Hz high-pass, 45 Hz low-pass and 50 Hz notch filters (EEGLAB firfilt); epochs from -14200 to
#     2200 ms, 0 being the onset of the probe;
#   - complex Morlet wavelets, sigma = n/(2 pi f), f from 1 to 45 Hz in 45 linear steps, n from 3 to 12
#     cycles in 45 logarithmic steps; power is that of the complex signal;
#   - percent change of power from the interval -11500 to -10500 ms, per frequency and channel;
#   - mean over the last 6 s of the delay (-6000 to 0 ms; the first 700 ms of the delay are left out)
#     and over the region of interest: theta 4-8 Hz at Fz; alpha 9-14 Hz at T5, P3, O1 (left) and T6, P4,
#     O2 (right); beta 16-22 Hz at C3, Cz, C4;
#   - every clean trial is used. The paper names no selection by correctness of the answer, only the
#     rejection of artefacts; an analysis of correct trials alone may be shown as a variant.
# "Performance" is the mean percentage of correct answers averaged over all six conditions (Methods,
# Statistics). The alpha level is 0.005 (Methods, Statistics).
# The "executive index" is power in Manipulation minus power in Retention (Figures 2 to 4, legends).
#
# SHARED OPEN DETAILS (fixed neither by the paper nor by its supplement; each is a deviation to record).
# Run the first reading of each, then change one at a time:
#   O1 baseline of a trial: (a) each trial by its own baseline interval, which fits "Single trial EEG data
#      entered the analysis"; (b) each trial by the participant's baseline averaged over the trials of
#      the same condition.
#   O2 artefacts: which components and epochs were removed was decided by eye and is not reported. When
#      the dataset holds cleaned data or marks of rejected epochs, those are used. When it does not, the
#      paper gives no rule to rebuild the selection, only its outcome (at least 12 clean trials in every
#      condition), and any rule used is an assumption.
#   O3 a participant's power in a task, for the correlations: (a) mean over all clean trials of the task;
#      (b) mean of the three load means.
#   O4 trials without a button press, in accuracy: (a) counted as incorrect; (b) left out.
# Details that should not change an outcome, for which a standard choice is to be made and stated: the time
# step of the wavelet transform, the length of the wavelets in sigmas, filter orders.
#
# SHARED LME METHOD. Supplement, "Linear mixed-effect models", and Methods, Statistics: lmer (lme4) with
# lmerTest p-values (Satterthwaite) on single trials. Theta and beta: Power ~ Task * Load * Performance +
# (Load*Task | Participant). Alpha: Power ~ Hemisphere * Task * Load * Performance + (Hemisphere + Load +
# Task + Task:Load + Task:Load:Hemisphere | Participant). Continuous predictors centred, qualitative ones
# effect coded. If a model does not converge: main-effect random slopes only, then the highest-order
# interaction slope plus the slopes that interacted with Performance (Methods, Statistics).
#   Read from Tables S1 to S3: Load has one coefficient, so it entered as a number (5, 6, 7), centred.
#   The standard error of Performance equals that of the intercept in all three tables, so
#   Performance was also scaled to unit variance. The sign of Task is that of Retention positive,
#   Manipulation negative: only so do the negative theta and the positive beta Task:Performance
#   coefficients agree with the directions the Results state.
#   O5 size of the effect codes: (a) +1 and -1; (b) +0.5 and -0.5. It changes the size of a coefficient
#      and neither its sign nor its p-value. The scale of Load is likewise not stated.
#   Coefficients are given a tolerance of one standard error as printed in the table, the paper's own
#   uncertainty.
schema_version: 2
paper: doi:10.1038/s41598-020-72940-5
claims:
- id: fig1b-accuracy-task-load
  statement: Accuracy is lower in the manipulation task than in the retention task and falls with
    increasing memory load (main effects of Task and of Load).
  source: Results, Task performance, paragraph 1; Figure 1B
  quote: The accuracy was worse in the manipulation task and monotonically decreased with increasing WM
    load
  statistics:
  - about: main effect of Task
    test: repeated-measures ANOVA
    statistic: F(1, 155) = 431.8, η2 = 0.736
    p: 0.001
    p_relation: "<"
    n: 156 participants
  - about: main effect of Load
    test: repeated-measures ANOVA
    statistic: F(2, 307) = 138.8, η2 = 0.472
    p: 0.001
    p_relation: "<"
    n: 156 participants
  expected:
  - quantity: F of the main effect of Task
    value: 431.8
    tolerance: 43.18
  - quantity: partial eta squared of Task
    value: 0.736
    tolerance: 0.0736
  - quantity: F of the main effect of Load
    value: 138.8
    tolerance: 13.88
  - quantity: partial eta squared of Load
    value: 0.472
    tolerance: 0.0472
  criterion: Repeated-measures ANOVA of percent correct per participant and condition, with factors Task
    (Manipulation, Retention) and Load (5, 6, 7) (Methods, Statistics). The printed eta squared equals
    F*df1/(F*df1 + df2), so it is the partial one. The fractional loss of degrees of freedom (307
    where 310 is expected) shows a sphericity correction that the paper does not name; it changes
    neither F nor eta squared, so Greenhouse-Geisser is used as a standard choice. Trials
    without a response follow O4 in the opening comment. Reproduced when both effects have p < 0.005,
    mean accuracy is lower in Manipulation, mean accuracy over tasks falls from 5 to 6 to 7
    letters, and the four values are within tolerance. Partially reproduced when the effects
    and directions hold and a value is outside.
- id: fig1b-task-load-interaction
  statement: Task and Load interact in accuracy.
  source: Results, Task performance, paragraph 1; Figure 1B
  quote: The significant Task × Load interaction
  statistics:
  - test: repeated-measures ANOVA, Task by Load interaction
    statistic: F(2, 305) = 22.1, η2 = 0.125
    p: 0.001
    p_relation: "<"
    n: 156 participants
  expected:
  - quantity: F of the Task by Load interaction
    value: 22.1
    tolerance: 2.21
  - quantity: partial eta squared of the interaction
    value: 0.125
    tolerance: 0.0125
  criterion: The ANOVA of fig1b-accuracy-task-load. Reproduced when the interaction has p < 0.005 (the
    paper's alpha level, Methods, Statistics) and both values are within tolerance. Partially
    reproduced when it is significant and a value is outside.
- id: fig1b-pairwise-conditions
  statement: Going from 6 to 7 letters lowers accuracy strongly in the retention task but has no effect in
    the manipulation task. All other pairwise differences between conditions are significant, except
    that between Retention of 7 and Manipulation of 5 letters.
  source: Results, Task performance, paragraph 1; Figure 1B
  quote: load increment from 6 to 7 letters yielded a strong drop of accuracy in the retention task but
    no effect in the manipulation task (see Fig. 1 B). All other pairwise differences were
    significant except the non-significant difference in performance between Retention of 7 and
    Manipulation of 5 letters
  criterion: All 15 pairs of the six conditions, compared on percent correct per participant. The
    paper names neither the pairwise test, nor its correction, nor its threshold. The readings are
    within-participant t-tests (a) uncorrected, (b) Bonferroni, (c) Holm, (d) Tukey, each at
    0.005, the alpha level Methods, Statistics sets for the paper, and at the conventional 0.05. For
    each reading, the pattern holds when Manipulation 6 against 7 and Retention 7 against
    Manipulation 5 are not significant, the other 13 pairs are, and accuracy is lower at Retention 7
    than at Retention 6. Reproduced when the pattern holds under every reading, not reproduced when
    it holds under none. If the readings disagree, the 0.005 level is the better supported, and the
    choice of correction is an assumption. The size of each difference is given.
- id: figs1-evoked-response-early-delay
  statement: The first 700 ms of the delay contain evoked responses, two spikes in the grand average ERP
    at Cz, which is why this period is left out of the spectral analysis.
  source: Methods, Statistics, paragraph 2; Supplementary Figure S1
  quote: the first few hundred milliseconds after the onset of the delay contain evoked response
    activity that could distort the frequency data if not rejected
  criterion: Grand average waveform at Cz over all conditions, aligned to the probe (Figure S1 and its
    legend, which counts "two spikes" in the first 700 ms of the delay). The paper shows them and gives
    no measure or ERP baseline. As a standard choice, a spike is a positive local maximum, and
    prominence is its height above the higher of the two flanking minima. Reproduced when there are
    two maxima between -6700 and -6000 ms whose prominence exceeds that of every maximum between
    -6000 and 0 ms, partially reproduced when there is one. The baseline cannot change this, as it only
    shifts the waveform.
- id: figs2-s4-roi-topography
  statement: During the delay theta is maximal at Fz, alpha at the posterior channels and beta at the
    central channels.
  source: Methods, Statistics, paragraph 1; Supplementary Figures S2 to S4
  quote: theta (4–8 Hz) had the maximal power at Fz, alpha (9–14 Hz) at posterior channels (left, ...
    and beta (16–22 Hz) at central channels (C3, Cz, C4)
  criterion: Shared EEG method, for each of the 19 channels, averaged over all conditions and
    participants. The paper picks the regions by eye from the maps and gives no test. "Maximal power" can
    be read as (a) the largest baseline-normalized change in the direction the figures show,
    an increase for theta and alpha (Figures S2, S3) and a decrease for beta (Figure S4), or (b) the
    highest baseline-normalized power, signed, for all three. A band agrees when, for theta, Fz ranks
    first, and, for alpha and beta, the mean of the region's channels is more extreme than the mean
    of the channels outside it. Reproduced when all three bands agree under one reading,
    partially reproduced when one or two do.
- id: fig2-theta-task-performance-interaction
  statement: Theta power at Fz during the delay relates to working memory performance differently in the
    two tasks (Task by Performance interaction). The association is positive in the manipulation task and
    negative in the retention task.
  source: Results, Time-frequency analysis, paragraph 2; Figure 2; Supplementary Table S1
  quote: This Task by Performance interaction (p = 0.004) resulted from the association between the
    relative theta power and behavioral performance being positive in the Manipulation task but
    negative in the Retention task
  statistics:
  - test: linear mixed-effects model, Task by Performance
    statistic: β = -3.07, SE = 1.05, t = -2.93
    p: 0.004
    n: 156 participants, single trials
  expected:
  - quantity: Task by Performance coefficient, theta (Retention positive, Performance in SD units)
    value: -3.07
    tolerance: 1.05
    unit: percent change from baseline
  criterion: Shared EEG method and shared LME method (opening comment), theta. Reproduced when the
    interaction has p < 0.005, the fitted slope on Performance is positive in Manipulation and
    negative in Retention, and the coefficient is within tolerance under coding (a) or (b) of O5.
    Partially reproduced when the interaction has the stated direction with p < 0.005 but a slope sign
    or the coefficient does not hold, or has the stated direction with p from 0.005 to 0.05. Readings
    O1 and O4 are run.
- id: fig2-theta-high-performers
  statement: Participants with high performance show a stronger theta increase in the manipulation task
    than in the retention task.
  source: Results, Time-frequency analysis, paragraph 2; Figure 2A and 2B
  quote: the high performance group exhibited a stronger theta increase in the Manipulation task than in
    the Retention task
  criterion: Shared EEG method, theta. Groups by a median split of Performance, 78 and 78 (Results,
    Time-frequency analysis, paragraph 1). The paper gives no test within the groups, which it uses
    for illustration, so the claim is judged on direction. Reproduced when, in the high group, mean theta
    is above baseline in Manipulation and higher than in Retention, and the difference between tasks
    is larger than in the low group. Partially reproduced when only the first part holds. How ties at
    the median were assigned is not stated; if there are any, both extreme assignments are run. The
    group means with their standard errors are given. Readings O1, O3 and O4 are run.
- id: fig2-theta-main-effect-task
  statement: Theta power at Fz during the delay is higher in the manipulation task than in the retention
    task (main effect of Task).
  source: Supplementary Table S1, row Task
  inferred: The numbers are only in Supplementary Table S1, and no sentence states the main effect. The
    direction is read from the sign of the coefficient, given the coding that the direction of the
    Task by Performance interaction implies (opening comment, shared LME method).
  statistics:
  - test: linear mixed-effects model, main effect of Task
    statistic: β = -3.41, SE = 1.05, t = -3.25
    p: 0.001
    n: 156 participants, single trials
  expected:
  - quantity: Task coefficient, theta (Retention positive)
    value: -3.41
    tolerance: 1.05
    unit: percent change from baseline
  criterion: The model of fig2-theta-task-performance-interaction. Reproduced when Task has p < 0.005 with
    theta higher in Manipulation, and the coefficient is within tolerance under coding (a) or (b) of
    O5. Partially reproduced when the effect and direction hold and the coefficient does not.
- id: fig2c-theta-executive-index
  statement: The larger the difference in theta power between the manipulation and retention tasks (the
    theta executive index), the better the working memory performance.
  source: Results, Time-frequency analysis, paragraph 3; Figure 2C, right panel; Supplementary Figure S5
  quote: The larger was the difference between baseline normalized theta power in Manipulation and
    Retention conditions, the better the individual WM performance (Spearman’s rho = 0.24, p = 0.002)
  statistics:
  - test: Spearman correlation
    statistic: rho = 0.24
    p: 0.002
    n: 156 participants
  expected:
  - quantity: Spearman's rho, theta executive index against Performance
    value: 0.24
    tolerance: 0.024
  criterion: Shared EEG method, theta, Manipulation minus Retention per participant. Reproduced when rho is
    within tolerance and p < 0.005. Partially reproduced when rho is positive with p < 0.05 but one of
    these fails. Readings O1, O3 and O4 are run.
- id: figs5-theta-by-task-correlations
  statement: Theta power in the manipulation task correlates positively with performance (rho = 0.2).
  source: Supplementary Figure S5, row M_theta, column Performance; Figure 2C, left panel
  inferred: The value is printed only in the correlation matrix of Supplementary Figure S5, where coloured
    cells mark p < 0.05. The Results state only the sign, as part of the interaction.
  expected:
  - quantity: Spearman's rho, theta in Manipulation against Performance
    value: 0.2
    tolerance: 0.02
  criterion: Shared EEG method, theta in the Manipulation task per participant against Performance, by
    Spearman correlation as in the Results for the same matrix. Reproduced when rho is
    within tolerance. Partially reproduced when it is positive with p < 0.05 (the threshold in the legend
    of Figure S5) and outside. Readings O1, O3 and O4 are run.
- id: theta-retention-no-correlation
  statement: Theta power in the retention task does not correlate with behavioural performance.
  source: Discussion, paragraph 2; Supplementary Figure S5
  quote: we found no correlation between theta activity in the retention task and behavioral performance
    (rho = − 0.01, p = 0.88)
  statistics:
  - test: Spearman correlation
    statistic: rho = -0.01
    p: 0.88
    n: 156 participants
  criterion: A claim of absence. Shared EEG method, theta in the Retention task per participant, Spearman
    correlation with Performance (accuracy over all conditions, as Figure S5 defines it with the same
    rho). Reproduced when p is 0.005 or higher (the alpha level of Methods, Statistics), not reproduced
    when lower. Rho is given either way, and whether p is also above 0.05. Readings O1, O3 and O4 are
    shown. No tolerance is set, as 10% of a value near zero means nothing.
- id: theta-retention-load5-no-correlation
  statement: Even at the lowest load of 5 letters, theta during retention does not correlate with accuracy.
  source: Discussion, paragraph 2
  quote: even at the lowest level of 5 letters the correlation between theta during retention and the
    accuracy was not significant (rho = − 0.03, p = 0.67)
  statistics:
  - test: Spearman correlation
    statistic: rho = -0.03
    p: 0.67
    n: 156 participants
  criterion: A claim of absence. Shared EEG method, theta in Retention of 5 letters per participant, by
    Spearman correlation. "The accuracy" can be (a) Performance, over all conditions, as Methods,
    Statistics defines it for the paper's EEG analyses, or (b) accuracy in Retention of 5 letters. It is
    judged on (a), the better supported, and (b) is shown. Reproduced when p is 0.005 or higher
    (Methods, Statistics), not reproduced when lower. Rho is given either way. Readings O1 and O4 are
    shown.
- id: fig3-alpha-no-performance-effect
  statement: Posterior alpha power during the delay is not related to performance, neither as a main effect
    nor in interaction with Task.
  source: Results, Time-frequency analysis, paragraph 4; Figure 3; Supplementary Table S2
  quote: "No significant main effect (p = 0.359) or interactions with Performance (Task x Performance: p =
    0.454) were found in the alpha frequency band"
  statistics:
  - about: main effect of Performance (the Results print 0.359, Supplementary Table S2 prints 0.395 with
      β = -1.81, SE = 2.12, t = -0.85)
    test: linear mixed-effects model
    p: 0.359
    n: 156 participants, single trials
  - about: Task by Performance
    test: linear mixed-effects model
    statistic: β = 0.71, SE = 0.95, t = 0.75
    p: 0.454
    n: 156 participants, single trials
  criterion: A claim of absence. Shared EEG method and shared LME method (opening comment), alpha, with
    one value per trial and hemisphere. Reproduced when neither the main effect of Performance nor any of
    its seven interactions (with Hemisphere, Task, Load and their combinations, all in Table S2) has p <
    0.005 (the alpha level of Methods, Statistics). Not reproduced when one does. The coefficients are
    given either way. The printed p of the main effect differs between the Results and Table S2; the t
    of -0.85 agrees with the table. Readings O1 and O4 are shown.
- id: figs3-alpha-task-hemisphere
  statement: Alpha power during the delay is lower in the manipulation task than in the retention task, and
    higher over the right than over the left posterior channels.
  source: Supplementary Table S2, rows Task and Hemisphere; Supplementary Figure S3
  inferred: The numbers are only in Supplementary Table S2, and no sentence states these effects. The
    direction for Task assumes the same coding as in the theta and beta models. The direction for
    Hemisphere is read from the maps of Supplementary Figure S3, stronger at T6 and O2.
  statistics:
  - about: main effect of Task
    test: linear mixed-effects model
    statistic: β = 2.75, SE = 0.95, t = 2.9
    p: 0.004
    n: 156 participants, single trials
  - about: main effect of Hemisphere
    test: linear mixed-effects model
    statistic: β = 5.19, SE = 0.65, t = 8.04
    p: 0.001
    p_relation: "<"
    n: 156 participants, single trials
  expected:
  - quantity: Task coefficient, alpha (Retention positive)
    value: 2.75
    tolerance: 0.95
    unit: percent change from baseline
  - quantity: Hemisphere coefficient, alpha (right positive)
    value: 5.19
    tolerance: 0.65
    unit: percent change from baseline
  criterion: The model of fig3-alpha-no-performance-effect. Reproduced when both effects have p < 0.005 in
    the stated directions and both coefficients are within tolerance under the same coding, (a) or (b)
    of O5. Partially reproduced when one effect holds, or both hold and a coefficient does not.
- id: fig4-beta-task-performance-interaction
  statement: Central beta power during the delay is negatively related to performance in the manipulation
    task but not in the retention task (Task by Performance interaction).
  source: Results, Time-frequency analysis, paragraph 5; Figure 4; Supplementary Table S3
  quote: "Beta power negatively related to WM performance in the Manipulation task but not in the Retention
    task (Task by Performance interaction: p < 0.001"
  statistics:
  - test: linear mixed-effects model, Task by Performance
    statistic: β = 1.51, SE = 0.44, t = 3.47
    p: 0.001
    p_relation: "<"
    n: 156 participants, single trials
  expected:
  - quantity: Task by Performance coefficient, beta (Retention positive, Performance in SD units)
    value: 1.51
    tolerance: 0.44
    unit: percent change from baseline
  criterion: Shared EEG method and shared LME method (opening comment), beta. The only test the paper
    names for the sentence is the interaction. Reproduced when it has p < 0.005, the fitted slope on
    Performance is negative in Manipulation and lower than in Retention, and the coefficient is within
    tolerance under coding (a) or (b) of O5. Partially reproduced when the interaction has the
    stated direction with p < 0.005 but the coefficient or the negative slope does not hold, or has the
    stated direction with p from 0.005 to 0.05. The slopes and the correlations in each task
    are given (see figs5-beta-by-task-correlations). Readings O1 and O4 are run.
- id: figs5-beta-by-task-correlations
  statement: Beta power correlates negatively with performance in the manipulation task (rho = -0.23) and
    not in the retention task (rho = 0.02).
  source: Supplementary Figure S5, rows M_beta and R_beta, column Performance; Figure 4C, left panel
  inferred: The values are printed only in the correlation matrix of Supplementary Figure S5, where
    coloured cells mark p < 0.05. The Results state the pattern through the interaction.
  expected:
  - quantity: Spearman's rho, beta in Manipulation against Performance
    value: -0.23
    tolerance: 0.023
  criterion: Shared EEG method, beta per participant in each task against Performance, by Spearman
    correlation as in the Results for the same matrix. Reproduced when rho in Manipulation is within
    tolerance with p < 0.05 and the correlation in Retention has p of 0.05 or higher (the threshold in
    the legend of Figure S5). Partially reproduced when the first is negative with p < 0.05 and
    either its size or the absence in Retention fails. The rho in Retention is given; no tolerance is
    set for it, as 10% of a value near zero means nothing. Readings O1, O3 and O4 are run.
- id: fig4-beta-main-effect-task
  statement: Central beta power during the delay is below baseline, and lower in the manipulation
    task than in the retention task.
  source: Supplementary Table S3, rows Intercept and Task; Supplementary Figure S4
  inferred: The numbers are only in Supplementary Table S3, and no sentence of the Results states them. The
    direction for Task is read from the sign of the coefficient, given the coding that the direction of the
    Task by Performance interaction implies (opening comment, shared LME method).
  statistics:
  - about: intercept, beta power against baseline
    test: linear mixed-effects model
    statistic: β = -8.95, SE = 0.78, t = -11.44
    p: 0.001
    p_relation: "<"
    n: 156 participants, single trials
  - about: main effect of Task
    test: linear mixed-effects model
    statistic: β = 1.84, SE = 0.44, t = 4.22
    p: 0.001
    p_relation: "<"
    n: 156 participants, single trials
  expected:
  - quantity: Intercept, beta
    value: -8.95
    tolerance: 0.78
    unit: percent change from baseline
  - quantity: Task coefficient, beta (Retention positive)
    value: 1.84
    tolerance: 0.44
    unit: percent change from baseline
  criterion: The model of fig4-beta-task-performance-interaction. Reproduced when both terms have p <
    0.005 in the stated directions, the intercept is within tolerance, and the Task coefficient is within
    tolerance under coding (a) or (b) of O5. Partially reproduced when the directions and p-values hold
    and a value does not, or when one of the two terms holds.
- id: figs4-beta-task-load-interaction
  statement: The effect of memory load on central beta power differs between the two tasks (Task by Load
    interaction).
  source: Supplementary Table S3, row Task:Load
  inferred: The numbers are only in Supplementary Table S3, and no sentence states the interaction.
  statistics:
  - test: linear mixed-effects model, Task by Load
    statistic: β = -1.46, SE = 0.46, t = -3.17
    p: 0.002
    n: 156 participants, single trials
  criterion: The model of fig4-beta-task-performance-interaction. Reproduced when Task by Load has p <
    0.005 and, with Retention and higher load positive, a negative coefficient (beta rises with load more
    in Manipulation than in Retention). Partially reproduced when the direction is the same with p from
    0.005 to 0.05. The size is given and not judged, as the paper does not state the scale or
    direction of the Load variable; that a higher load is positive is the natural reading of a number of
    letters, and an assumption.
- id: fig4c-beta-executive-index
  statement: The beta executive index (Manipulation minus Retention) correlates negatively with working
    memory performance, with a magnitude similar to that of theta.
  source: Results, Time-frequency analysis, paragraph 5; Figure 4C, right panel; Supplementary Figure S5
  quote: The correlation between this index and WM performance had similar magnitude as yielded in the
    analysis of theta (rho = − 0.26, p = 0.001), but with the opposite sign
  statistics:
  - test: Spearman correlation
    statistic: rho = -0.26
    p: 0.001
    n: 156 participants
  expected:
  - quantity: Spearman's rho, beta executive index against Performance
    value: -0.26
    tolerance: 0.026
  criterion: Shared EEG method, beta, Manipulation minus Retention per participant. The test is Spearman's,
    as named for theta in the Results. Reproduced when rho is within tolerance and p < 0.005. Partially
    reproduced when rho is negative with p < 0.05 but one of these fails. Readings O1, O3 and O4 are run.
- id: figs5-alpha-executive-index
  statement: The difference in alpha power between the manipulation and retention tasks does not
    correlate with performance (rho = -0.05).
  source: Supplementary Figure S5, row diff_alpha, column Performance; Figure 3C, right panel
  inferred: The value is printed only in the correlation matrix of Supplementary Figure S5. The Results
    imply it when they say that the correlation between alpha and performance "remained"
    non-significant with residual change scores.
  criterion: A claim of absence. Shared EEG method, alpha averaged over the six posterior channels
    (Figure 3, legend), Manipulation minus Retention per participant, Spearman correlation with
    Performance. Reproduced when p is 0.05 or higher (the threshold in the legend of Figure S5), not
    reproduced when lower. Rho is given either way. Readings O1, O3 and O4 are shown.
- id: theta-beta-indices-uncorrelated
  statement: The theta and beta executive indices do not correlate significantly with each other.
  source: Results, Time-frequency analysis, paragraph 6; Supplementary Figure S5
  quote: The correlation between the constructs was in an expected direction but not statistically
    significant (rho = − 0.12, p = 0.124)
  statistics:
  - test: Spearman correlation
    statistic: rho = -0.12
    p: 0.124
    n: 156 participants
  criterion: A claim of absence. Shared EEG method, the theta and beta indices (Manipulation minus
    Retention) per participant, Spearman correlation. Reproduced when p is 0.005 or higher (the alpha
    level of Methods, Statistics), not reproduced when lower. Rho, its sign (negative in the paper) and
    whether p is also above 0.05 are given either way. Readings O1 and O3 are shown.
- id: bayes-two-predictor-model
  statement: A Bayesian linear regression of performance prefers the model with both the theta and the
    beta executive index over the models with one of them, which suggests that their contributions are
    largely independent.
  source: Results, Time-frequency analysis, paragraph 6
  quote: The model preferred by Bayes factor is the two predictors model (BF = 135.48), and the model is
    14.61 times better than only theta (BF = 9.27), and 3.85 times better than only beta model (BF =
    35.23)
  expected:
  - quantity: Bayes factor of the theta and beta model against the intercept only
    value: 135.48
    tolerance: 13.548
  - quantity: Bayes factor of the theta model against the intercept only
    value: 9.27
    tolerance: 0.927
  - quantity: Bayes factor of the beta model against the intercept only
    value: 35.23
    tolerance: 3.523
  - quantity: Bayes factor of the two predictor model against the theta model
    value: 14.61
    tolerance: 1.461
  - quantity: Bayes factor of the two predictor model against the beta model
    value: 3.85
    tolerance: 0.385
  criterion: Shared EEG method. Linear regression of Performance on the theta and beta indices
    (Manipulation minus Retention) per participant, each of the three models against the intercept
    only, then the two predictor model against each single one (Results, the same paragraph). The
    paper names neither the prior nor the package. The readings are the default priors of the
    usual R software (Methods, Statistics says that all statistics were run in R), (a) the
    Jeffreys-Zellner-Siow prior of the BayesFactor package at its default scale (sqrt(2)/4) and (b) the
    same prior at its other preset scales (1/2 and sqrt(2)/2). Reproduced when, under one of them, the
    five values are within tolerance. Partially reproduced when the two predictor model has the
    highest Bayes factor and is above 1 against each single model, and a value is outside. Not
    reproduced when it is not the preferred one. Readings O1, O3 and O4 are run.
- id: residual-change-theta
  statement: With a residual change score in place of the difference, the theta index still
    correlates positively with performance.
  source: Results, Time-frequency analysis, paragraph 7
  quote: Using a residual change scores for theta (rho = 0.24, p = 0.003)
  statistics:
  - test: Spearman correlation
    statistic: rho = 0.24
    p: 0.003
    n: 156 participants
  expected:
  - quantity: Spearman's rho, theta residual change score against Performance
    value: 0.24
    tolerance: 0.024
  criterion: Shared EEG method, theta. The paper does not define the residual change score. The reading
    is the usual one, the residual of a linear regression, across participants, of power in
    Manipulation on power in Retention; it keeps the sign of the difference (Manipulation minus
    Retention) that it replaces, which the opposite regression does not. That the score is this one
    is recorded as a deviation. Reproduced when rho is within tolerance and p < 0.005. Partially
    reproduced when rho is positive with p < 0.05 but one of these fails. Readings O1, O3 and O4 are run.
- id: residual-change-beta
  statement: With a residual change score in place of the difference, the beta index still
    correlates negatively with performance.
  source: Results, Time-frequency analysis, paragraph 7
  quote: and beta (rho = − 0.28, p < 0.001) successfully replicated the results obtained with the
    difference scores
  statistics:
  - test: Spearman correlation
    statistic: rho = -0.28
    p: 0.001
    p_relation: "<"
    n: 156 participants
  expected:
  - quantity: Spearman's rho, beta residual change score against Performance
    value: -0.28
    tolerance: 0.028
  criterion: As residual-change-theta, for beta. Reproduced when rho is within tolerance and p <
    0.005. Partially reproduced when rho is negative with p < 0.05 but one of these fails. Readings
    O1, O3 and O4 are run.
- id: residual-change-alpha
  statement: With a residual change score in place of the difference, alpha still does not correlate with
    performance.
  source: Results, Time-frequency analysis, paragraph 7
  quote: The correlation between alpha and performance remained non-significant (rho = − 0.06, p = 0.49)
  statistics:
  - test: Spearman correlation
    statistic: rho = -0.06
    p: 0.49
    n: 156 participants
  criterion: A claim of absence. The score of residual-change-theta, for alpha averaged over the six
    posterior channels (Figure 3, legend), Spearman correlation with Performance. Reproduced when p is
    0.005 or higher (the alpha level of Methods, Statistics), not reproduced when lower. Rho is given
    either way, and whether p is also above 0.05. Readings O1, O3 and O4 are shown.
- id: alpha-load-modulation-no-correlation
  statement: The modulation of alpha power by memory load does not correlate with performance, neither
    over the whole task nor for the retention task only.
  source: Discussion, paragraph 5
  quote: The test attained significance neither for the overall task performance (rho = 0.04, p = 0.64),
    nor for the retention task only (rho = 0.03, p = 0.72)
  statistics:
  - about: overall task performance
    test: Spearman correlation
    statistic: rho = 0.04
    p: 0.64
    n: 156 participants
  - about: retention task only
    test: Spearman correlation
    statistic: rho = 0.03
    p: 0.72
    n: 156 participants
  criterion: A claim of absence. Shared EEG method, alpha averaged over the six posterior channels
    (Figure 3, legend). The index is each participant's linear regression coefficient of alpha power on
    Load (Discussion, same paragraph), correlated with accuracy by Spearman's rho. The paper does
    not say what enters each regression. The first test is judged on the slope over both tasks against
    Performance, the second on the slope in Retention against accuracy in Retention, the most direct
    reading of "for the retention task only"; the slope in Retention against Performance is shown as a
    variant. Whether the regression is on single trials (as in the paper's mixed models) or on the
    load means is also open; single trials are used and the load means shown. Reproduced when both p
    are 0.005 or higher (the alpha level of Methods, Statistics), not reproduced when one is lower. Both
    rho are given either way. Readings O1 and O4 are shown.
- id: tables4-reliability-eeg
  statement: The EEG measures are internally consistent, with Cronbach's alpha of 0.94 to 0.97 for power
    in each task and overall, and of 0.83 to 0.89 for the difference between tasks.
  source: Supplementary Table S4, rows alpha, beta and theta; Methods, Statistics, last paragraphs
  inferred: The numbers are only in Supplementary Table S4; the Methods only point to it.
  expected:
  - {quantity: "Cronbach's alpha, Retention, alpha power", value: 0.948, tolerance: 0.0948}
  - {quantity: "Cronbach's alpha, Retention, beta power", value: 0.938, tolerance: 0.0938}
  - {quantity: "Cronbach's alpha, Retention, theta power", value: 0.94, tolerance: 0.094}
  - {quantity: "Cronbach's alpha, Manipulation, alpha power", value: 0.965, tolerance: 0.0965}
  - {quantity: "Cronbach's alpha, Manipulation, beta power", value: 0.952, tolerance: 0.0952}
  - {quantity: "Cronbach's alpha, Manipulation, theta power", value: 0.956, tolerance: 0.0956}
  - {quantity: "Adjusted Cronbach's alpha, difference score, alpha power", value: 0.874, tolerance: 0.0874}
  - {quantity: "Adjusted Cronbach's alpha, difference score, beta power", value: 0.891, tolerance: 0.0891}
  - {quantity: "Adjusted Cronbach's alpha, difference score, theta power", value: 0.832, tolerance: 0.0832}
  - {quantity: "Cronbach's alpha, overall, alpha power", value: 0.973, tolerance: 0.0973}
  - {quantity: "Cronbach's alpha, overall, beta power", value: 0.964, tolerance: 0.0964}
  - {quantity: "Cronbach's alpha, overall, theta power", value: 0.964, tolerance: 0.0964}
  criterion: Shared EEG method. Consistency by the splitHalf function of the R package psych; for the
    difference score, Rd = (sx^2 Rxx + sy^2 Ryy - 2 rxy sx sy) / (sx^2 + sy^2 - 2 rxy sx sy), with the
    variances of the subject averages, their correlation rxy and the split-half consistencies Rxx and
    Ryy of the two tasks (Supplement, Reliability analysis). The paper does not say what the items are.
    The readings are (a) the single trials of the task, over its three loads, with rejected trials
    missing, and (b) the three load means (six condition means for overall). Of the outputs of
    splitHalf, the one named alpha is used, after "Cronbach's alpha" in the table. Reproduced when all
    twelve values are within tolerance under one reading, partially reproduced when at least half are.
    Reading O1 is run.
- id: tables4-reliability-accuracy
  statement: Accuracy has a Cronbach's alpha of about 0.7 in each task and 0.77 overall, and of 0.51 for the
    difference between tasks.
  source: Supplementary Table S4, rows accuracy; Methods, Statistics, last paragraphs
  inferred: The numbers are only in Supplementary Table S4; the Methods only point to it.
  expected:
  - {quantity: "Cronbach's alpha, Retention, accuracy", value: 0.7, tolerance: 0.07}
  - {quantity: "Cronbach's alpha, Manipulation, accuracy", value: 0.679, tolerance: 0.0679}
  - {quantity: "Adjusted Cronbach's alpha, difference score, accuracy", value: 0.511, tolerance: 0.0511}
  - {quantity: "Cronbach's alpha, overall, accuracy", value: 0.772, tolerance: 0.0772}
  criterion: The method and the readings (a) and (b) of tables4-reliability-eeg, on correct or
    incorrect answers. Reproduced when all four values are within tolerance under one reading, partially
    reproduced when two or three are. Reading O4 is run.
E
python tools/claims_check.py claims/pavlov-2020.yaml paper/10.1038-s41598-020-72940-5.txt; grep -n -iw "rather\|—" claims/pavlov-2020.yaml
python3 -c "
import yaml;d=yaml.safe_load(open('claims/pavlov-2020.yaml'))['claims']
print(len(d),*[sum(k in c for c in d) for k in('quote','inferred','statistics','expected','criterion')])"; git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/pavlov-2020.yaml` with 28 claims. The quote checker reports 0 problems, and nothing is committed.

**Text read**
- **Main text:** the PubMed Central copy (PMC7527344), including the full Methods.
- **Supplement:** the docx, with Figures S1 to S5, Tables S1 to S4 and the model formulas. I read the Figure S5 correlations from the text inside its embedded vector image.
- **Code:** the paper links none, so I read none.
- **Dataset:** I looked only at its title and archive summary, not its data or files.

**Counts**

| Field | Claims |
|---|---|
| Quote | 19 |
| `inferred` note instead of a quote (values only in the supplement) | 9 |
| Statistics | 18 |
| Expected values | 16 |
| Criterion | 28 |

**Details the paper leaves open, and the readings named**
- **Baseline normalization:** each trial by its own baseline, or by the participant's average baseline for that condition.
- **Artefact rejection:** done by eye, with no reported rule. Use the dataset's cleaned data or marks if it has them; otherwise any rule is an assumption.
- **Participant's power per task:** mean over trials, or mean of the three load means.
- **Trials without a response:** counted as incorrect, or left out.
- **Mixed-model coding:** effect codes of ±1 or ±0.5. From Tables S1 to S3 I inferred that Load is numeric, Performance is standardized, and Retention is coded positive.
- **Pairwise accuracy tests:** uncorrected, Bonferroni, Holm or Tukey, each at 0.005 and 0.05.
- **Bayesian regression prior:** the default scale of the BayesFactor package, or its two other preset scales.
- **Residual change score:** not defined; read as the residual of Manipulation power regressed on Retention power.
- **Alpha load slope:** single trials are judged and load means shown. The accuracy measure for the retention-only test is also open.
- **"Accuracy" in the 5-letter theta test:** overall accuracy is judged, and 5-letter accuracy is shown.
- **Reliability items:** single trials, or load means.
- **"Maximal power" by channel:** largest change in the direction shown, or highest signed power.
- **My own standard choices:** the paper gives no measure for the ERP spikes or for comparing regions with other channels, so those criteria use choices of mine. The spike choice is labelled as standard; the author should record both as deviations.

**Missing or inconsistent in the paper**
- **Main figures:** images of Figures 1 to 4 were not supplied. No claim takes a number from them, but the mean accuracy per condition (Figure 1B) appears nowhere in the text, so no claim tests those values.
- **Alpha main effect of Performance:** the Results print p = 0.359 and Table S2 prints 0.395. The table's t value (-0.85) fits 0.395. Both are recorded in the claim.

## End of run

21 turns, 4 minutes, $1.28 at API prices, result: success.
