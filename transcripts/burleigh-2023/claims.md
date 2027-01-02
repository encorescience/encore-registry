# burleigh-2023 · claims · run 53151754690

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
ls -la paper claims | head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md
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
 "offset": 40,
 "limit": 160
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 140 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; cat schemas/claims.schema.json
```

```
total 1352
drwxr-xr-x  2 runner runner    4096 Jan  1 14:52 .
drwxr-xr-x 20 runner runner    4096 Jan  1 14:53 ..
-rw-r--r--  1 runner runner 1305456 Jan  1 14:52 10.1093-scan-nsac063.supp-scan-22-022-File013.docx
-rw-r--r--  1 runner runner   69200 Jan  1 14:52 10.1093-scan-nsac063.txt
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
[... 338 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1093-scan-nsac063.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement is there as a docx. I'll extract its text, and use a recent claims file on an OpenNeuro dataset for conventions.

**Agent calls Bash**

```bash
cat > $TMPDIR/x.py <<'E'
import zipfile,sys
import xml.etree.ElementTree as E
z=zipfile.ZipFile(sys.argv[1]); print([ (i.filename,i.file_size) for i in z.infolist()])
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
b=E.fromstring(z.read('word/document.xml')).find(W+'body')
def t(e): return ''.join((x.text or '') if x.tag==W+'t' else '\t' if x.tag==W+'tab' else '' for x in e.iter() if x.tag in (W+'t',W+'tab') or x.tag.endswith('}t') and 'math' in x.tag)
for e in b:
    if e.tag==W+'p':
        s=t(e); print(s + ('[IMG]' if any(x.tag.endswith('}blip') for x in e.iter()) else ''))
    elif e.tag==W+'tbl':
        for r in e.iter(W+'tr'): print(' | '.join(t(c) for c in r.iter(W+'tc')))
    else: print(t(e))
E
python3 -I $TMPDIR/x.py paper/*.docx > $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; cat $TMPDIR/supp.txt | grep -v '^$'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers papers/datasets 2>/dev/null | head; ls papers/datasets/burleigh* ; cat papers/datasets/burleigh*; ls | head -40; grep -rl -i 'FEAT\b' claims | head; grep -il ds00 claims/*.yaml | head
```

```
papers:
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
papers/datasets/burleigh-2023.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1093/scan/nsac063
title: 'Fear in the mind’s eye: the neural correlates of differential fear acquisition to imagined conditioned
  stimuli'
datasets:
- archive: openneuro
  id: ds004393
  relation: primary
[... 49 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/supp && cd $TMPDIR/supp && unzip -qo "$OLDPWD"/paper/*.docx 'word/media/*' && ls word/media; echo $TMPDIR; cd - >/dev/null; head -150 claims/schonberg-2012.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image6.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image7.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image8.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image9.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image10.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image11.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image12.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image13.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image14.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image3.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image1.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
ls -d targets/*4393* entries/*4393* 2>/dev/null; grep -ril "greening" claims papers targets 2>/dev/null | head; grep -rl -i "neurovault" claims | head -3; cat papers/match/*urleigh* 2>/dev/null | head -60; cat papers/match/*4393* 2>/dev/null | head -60
```

```
claims/mazor-2020.yaml
# Whether each paper OpenNeuro:ds004393 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds004393
date: '2027-01-01'
papers:
- doi: 10.1093/scan/nsac063
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names OpenNeuro:ds004393 and no other dataset.
```

**Agent**

Supplement read in full, including its image tables. I'll check the printed statistics for internal consistency, since several look misprinted.

**Agent calls Bash**

```bash
cat > $TMPDIR/b.py <<'E'
import math
def integ(f,n=200000,lo=-14,hi=14):
    h=(hi-lo)/n; return h*sum(f(math.exp(lo+i*h))*math.exp(lo+i*h) for i in range(n+1))
def bf(t,n=27,r=.707):
    v=n-1
    a=integ(lambda g:(1+n*g)**-.5*(1+t*t/((1+n*g)*v))**(-(v+1)/2)*r/math.sqrt(2*math.pi)*g**-1.5*math.exp(-r*r/(2*g)),20000)
    return a/(1+t*t/v)**(-(v+1)/2)
for t in (6.11,4.79,3.54,3.51,3.26,3.07,1.17,1.23): print(t,round(bf(t),3),round(1/bf(t),3),'d',round(t/27**.5,2))
for t in (2.11,2.48,3.16,2.30,2.03,2.38,3.30,2.56,4.13,2.37): print(t,'d',round(t/27**.5,2))
print('run s',(109-3)*2,(73-3)*2, 12*17.5, 8*17.5)
E
python3 -I $TMPDIR/b.py; python3 -c "import scipy" 2>&1 | tail -1
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image2.png"
}
```

```
6.11 10058.421 0.0 d 1.18
4.79 429.827 0.002 d 0.92
3.54 23.425 0.043 d 0.68
3.51 21.912 0.046 d 0.68
3.26 12.675 0.079 d 0.63
3.07 8.461 0.118 d 0.59
1.17 0.377 2.651 d 0.23
1.23 0.402 2.489 d 0.24
2.11 d 0.41
2.48 d 0.48
3.16 d 0.61
2.3 d 0.44
2.03 d 0.39
2.38 d 0.46
3.3 d 0.64
2.56 d 0.49
4.13 d 0.79
2.37 d 0.46
run s 212 140 210.0 140.0
ModuleNotFoundError: No module named 'scipy'
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/supp/word/media/image4.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > claims/burleigh-2023.yaml <<'E'
# Claims for Burleigh & Greening, "Fear in the mind's eye: the neural correlates of differential fear
# acquisition to imagined conditioned stimuli", Social Cognitive and Affective Neuroscience,
# doi:10.1093/scan/nsac063, on OpenNeuro ds004393.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The article as served by PubMed Central (PMC10036874, JATS flattened to text), in full,
# with Tables 1 to 3 and the figure legends, and its supplement (scan-22-022-File013.docx), in full,
# including the tables and the map it holds as images. No PDF was supplied and the main figures were
# not seen, so nothing below is read from Figures 1 to 8. The text mentions two supplementary files;
# one was supplied, and it holds every supplementary section the text cites.
#
# Code read. None. The paper links no analysis code. The dataset, its page and its files were not opened.
#
# Data the paper used, as it reports them. 31 healthy adults (17 females, 18 to 33 years). All 31 are
# in the imaging analyses. 27 are in the self-report and SCR analyses: two non-responders (no
# detectable response after a shock) and two with excessive noise in the SCR are left out. Each person
# did two phases in one MRI session, order counterbalanced:
#   Visual acquisition phase: Gabor patches "right" (45 degrees) and "horizontal" (0 degrees), one the
#     CS+ and one the CS-, counterbalanced. Only viewing the CS+ is paired with shock, on half its trials.
#   Imagery acquisition phase: "left" (135 degrees) and "vertical" (90 degrees), counterbalanced. Only
#     imagining the CS+ is paired with shock, on half its trials.
# Each phase has six habituation/practice runs (8 trials, 2 per condition, no shock, 73 volumes) and six
# acquisition runs (12 trials, 109 volumes). An acquisition run has, for the modality being conditioned,
# 2 CS+ with shock, 2 CS+ without shock and 4 CS-, and for the other modality 2 CS+ and 2 CS-. Volume
# counts include three dummy volumes. BOLD: 3T GE MR750w, TR 2 s, TE 25 ms, 3.5 mm voxels; one T1 per
# person. SCR: 2000 Hz, acquisition runs only. Self-report: after each phase, seven-point ratings of
# fear of shock (4 trial types), vividness and effort of imagery (2 imagery trial types each), asked by
# Gabor name (Supplementary 1.3, 1.4), so each person's CS+ assignment is needed to label them.
#
# Names used below. "Imagery phase" and "visual phase" are the two acquisition phases. "Conditioned
# modality" is imagining in the imagery phase and viewing in the visual phase.
#
# Slips in the paper that bear on the claims. (1) After the self-report ANOVA the text says no other
# effect was significant, but Supplementary Table S3 has a main effect of percept, F(1,26) = 9.45,
# p = .005. (2) The text gives eta squared 0.010 for the main effect of CS type on fear; Table S3 gives
# .25. (3) Two printed effect sizes do not follow from their t (d = t / sqrt(27), as all others do):
# 0.86 for t = 3.51 (would be 0.68) and 0.06 for t = 2.30 (would be 0.44). (4) Supplementary 2.2.5
# prints p = 0.52 where the main text has P = 0.052 for t(26) = 2.03, and says no pair of CS-
# conditions differs in fear, where the main text reports three that do. (5) Supplementary 2.5.6 labels
# as BF01 two values that are BF10. In each case the main text's t and P are followed. None is judged.
#
# METHOD R, ratings (Self-reported measures; Results, Self-report ratings of fear; Supplementary 2.2 to
# 2.4). One rating per person, phase and trial type. ANOVAs are repeated measures with CS type, phase
# and, for fear, percept modality. Pairs are compared by paired t-tests, two-sided (the printed p-values
# fit two-sided tests on 26 degrees of freedom), with no correction named. Significance is P < 0.05 (Figure 2
# legend). Tolerances on means are the standard error from the SDs of Table S2 (SD / sqrt(27)).
# Open in Method R, with the readings the paper allows:
#   R1. The paper does not name the four people left out. (a) the 27 that remain after leaving out
#       those the dataset marks, or those its SCR shows to be non-responders or noisy as the
#       Participants section says; (b) all 31, which the paper also ran for the fear ratings and calls
#       inferentially identical (Supplementary 2.2.3, 2.2.4). (a) is the main reading.
#
# METHOD S, skin conductance (SCR collection and analysis; Supplementary 2.5). For each trial, the
# maximum in the 1 to 6 s after CS onset minus the mean of the 0 to 1 s after CS onset. A response not
# above 0.02 microsiemens is scored zero and kept. Trials with shock are left out. Values are square-root
# transformed, averaged per person and condition (Figure 3 legend: each dot is a participant's mean SCR
# for a condition), and tested as in Method R with the 27 people. The means of Table S7 agree with the
# sums of squares of Table S8, so they are in the units of the tests, that is, after the square root.
# Tolerances on means are SD / sqrt(27) from Table S7.
# Open in Method S:
#   S1. CS onset. (a) the onset of the Gabor or of the imagery epoch; (b) the onset of the auditory cue
#       that starts the trial. (a) is the main reading.
#   S2. First and last CS- trials of each run. (a) left out, as the Imagery acquisition phase section
#       says for "analyses"; (b) kept, as the SCR section names only shock trials. (a) is the main reading.
#   S3. The square root. (a) of each trial's value, before averaging; (b) of each person's condition
#       mean. (a) is the main reading.
#   S4. The four people left out, as in R1 (a). Reading (b) is not available, as the paper never tests
#       the SCR of all 31; it is shown as a variant only.
#   S5. Filtering of the SCR signal. The paper names none, so the main reading uses none. If the noise makes
#       the peaks unusable, a filtered version is a variant that rests on an assumption.
#
# METHOD F, imaging (Functional MRI pre-processing; univariate analysis; Region-of-interest analysis;
# Whole-brain analyses). FSL 5.0.9, FEAT. Three dummy volumes discarded; motion correction; slice-timing
# correction; BET; 7 mm FWHM smoothing; grand-mean scaling; high-pass filter, sigma 50 s; FILM
# prewhitening; FLIRT registration to the T1 and to standard space. Each run is modelled on its own.
# Regressors, convolved with a double-gamma HRF: view CS+, view CS-, imagine CS+ and imagine CS-
# (unreinforced), plus two not used further, the CS+ trials with shock and the first and last CS- trials
# of the run. Runs are combined per person, separately for each task (phase, and habituation or
# acquisition), with fixed effects. Group: 31 people, FLAME 1 and 2 with automatic outlier detection.
# Clusters are formed at z > 2.3 and kept at corrected P < 0.05 (Gaussian random field theory). For the
# ROI tests the group analysis is masked before thresholding by the right anterior insula (aIn) map.
# "Significant" means in that thresholded map.
# Outside input. The right aIn map is the cluster of the "neural overlap analysis of experiment 1" of
# Greening et al. (2022), an independent sample. The paper does not print the mask, its size or where to
# get it. The author must find it. No other mask is the paper's: an atlas or sphere ROI can be shown as a
# variant, and without the map the ROI claims cannot be judged as the paper tested them. A check on any
# candidate is that the Table 1 peaks (40,24,6), (38,26,2), (36,26,4), (54,6,6) and (34,26,8) lie in it.
# Open in Method F. The first reading of each is the MAIN MODEL. For a finding of activation, each other
# reading is run by changing that one detail; the outcome is the one all give, and where they differ the
# main model decides and the outcome is marked as resting on an assumption. For a finding of absence the
# main model alone decides and the others are shown.
#   F1. Event timing. The text says the "onset of either viewing or imagining a given Gabor" is
#       convolved and gives no duration. (a) 4 s from the onset of the Gabor or imagery epoch (Figure 1
#       legend, "4 s imagery epoch"); (b) a brief event at that onset. Supplementary Figures S1 and S2
#       show 1.5 s cue, 6.5 s epoch and 12 s rest, which does not fit the run length (106 volumes, 212 s,
#       12 trials), while a 4 s epoch does (17.5 s per trial, 210 s). If the dataset's event durations
#       differ from 4 s, the recorded durations are shown as a variant.
#   F2. Motion regressors. (a) none, as the paper lists its regressors and names none; (b) the six
#       parameters of the motion correction.
#   F3. Temporal derivatives. (a) none, as none is named; (b) added for each regressor.
#   F4. Which CS- trials are first and last in the visual phase. The paper states the rule for imagine
#       CS- trials of the imagery phase and says the visual phase has the same structure. (a) the first
#       and last CS- trials of the conditioned modality (view CS- in the visual phase). No other reading
#       leaves equal trial numbers per condition, which the paper gives as the reason.
#   Standard choices, not stated in the paper: FEAT defaults for registration degrees of freedom and for
#   filtering the model, and the MNI152 2 mm template. All printed coordinates are even, as on that grid.
#   A later FSL version is a deviation, not a different method.
# Matching to Tables 2 and 3. The paper gives no rule for matching clusters; these are this file's
# operational choices. A region is found when (a) a significant cluster of the same contrast contains the
# printed peak or has a local maximum within 10 mm of it (about three acquired voxels), or (b) a
# significant cluster has voxels in the named region by the Harvard-Oxford atlas, which the paper uses
# for its labels (maximum probability, 25% threshold). Either is enough; both are shown. Cluster sizes
# and peak z values are given for comparison and are not judged, as no finding rests on them.
#
# METHOD M, cross-classification (MVPA cross-classification). Preprocessing and first level as in
# Method F, except that each trial is modelled independently. Trials: CS+ without shock, and CS- without
# the first and last of each run, which gives 12 CS+ and 12 CS- per modality and phase. Features:
# trial-wise normalized parameter estimates, from all voxels of the right aIn map (Method F), or from the
# 300 amygdala voxels with the largest univariate signal (bilateral Harvard-Oxford amygdala, thresholded
# at 50%). Support vector machine in PyMVPA, per person, trained on one condition pair (CS+ against CS-)
# and tested on another. Group statistic: mean accuracy over the 31 people. Null: 10 000 permutations of
# the training labels per person, each tested on the test data, then 10 000 bootstrap group means, each
# drawing one null accuracy per person. P is the share of the null at or above the observed mean,
# one-sided, as the paper asks whether accuracy is "above chance". Threshold P < 0.05, no correction
# named. The paper prints no mean accuracy; Figure 7 plots them. The accuracy is reported either way.
# Open in Method M. First readings are the MAIN MODEL, with the same rule as Method F:
#   M1. "Each trial was modeled independently". (a) one model per run with a regressor for every trial;
#       (b) one model per trial, with the other trials in regressors of no interest.
#   M2. "Normalized". (a) parameter estimates z-scored per voxel across the trials of a run; (b) each
#       estimate divided by its standard error (t or z values); (c) estimates resampled to standard
#       space, with no scaling.
#   M3. The "univariate signal" that ranks amygdala voxels. (a) the size of the CS+ against CS-
#       difference over the training trials; (b) the mean response over the training trials. Test trials
#       are not used in either, as the selection is "for a given participant's classifier training".
#   M4. SVM kernel and cost. Not stated. The PyMVPA default linear C-SVM is the standard choice.
#   The univariate options F1 to F3 apply here as well; the main model of Method F is used.
schema_version: 2
paper: doi:10.1093/scan/nsac063
claims:
- id: fear-three-way-interaction
  statement: Self-reported fear shows a three-way interaction of CS type, percept modality and phase.
  source: Results, Self-report ratings of fear, paragraph 1; Supplementary Table S3; Figure 2
  quote: There was a significant three-way interaction, F (1, 26) = 7.24, P = 0.012
  statistics:
  - {test: 2 x 2 x 2 repeated measures ANOVA, statistic: "F(1, 26) = 7.24", p: 0.012, n: 27 participants}
  criterion: Method R. Reproduced when the three-way interaction has p < 0.05 and the CS+ minus CS-
    difference is larger for the conditioned modality than for the other in the two phases taken
    together (from Table S2, 2.71 and 2.04 against 1.44 and 1.30). Readings R1.
- id: fear-percept-by-phase
  statement: Self-reported fear shows an interaction of percept modality and phase, with more fear for the
    modality that is conditioned in the phase.
  source: Results, Self-report ratings of fear, paragraph 1; Supplementary Tables S2 and S3
  quote: an interaction between percept modality and phase, F (1, 26) = 17.56, P < 0.001
  statistics:
  - {test: 2 x 2 x 2 repeated measures ANOVA, statistic: "F(1, 26) = 17.56", p: 0.001, p_relation: "<", n: 27 participants}
  criterion: Method R. Reproduced when the interaction has p < 0.05 and imagining minus viewing, averaged
    over CS type, is larger in the imagery phase than in the visual phase (the direction is from Table S2).
    Readings R1.
- id: fear-cs-main-effect
  statement: Self-reported fear is higher for the CS+ than for the CS- overall.
  source: Results, Self-report ratings of fear, paragraph 1; Supplementary Table S3
  quote: Finally, there was a main effect of CS type, F (1, 26) = 39.90, P < 0.001
  statistics:
  - {test: 2 x 2 x 2 repeated measures ANOVA, statistic: "F(1, 26) = 39.90", p: 0.001, p_relation: "<", n: 27 participants}
  criterion: Method R. Reproduced when the main effect of CS type has p < 0.05 with CS+ above CS-. Readings
    R1. The main effect of percept is reported with it, as the text says no other effect was
    significant and Table S3 has p = .005 for it. It is not judged.
- id: fear-imagery-acquisition
  statement: In the imagery phase, participants report more fear when imagining the CS+ than when
    imagining the CS- (means 4.52 and 1.81).
  source: Results, Self-report ratings of fear, paragraph 2; Figure 2; Supplementary Table S2
  quote: in the imagery acquisition phase participants had greater self-reported fear when imagining the
    CS+ than when imagining the CS−, t (26) = 6.11, P < 0.001, d = 1.18
  statistics:
  - {test: paired t-test, statistic: "t(26) = 6.11, d = 1.18", p: 0.001, p_relation: "<", n: 27 participants}
  expected:
  - {quantity: mean fear imagining CS+ in the imagery phase, value: 4.52, tolerance: 0.34, unit: rating (1 to 7)}
  - {quantity: mean fear imagining CS- in the imagery phase, value: 1.81, tolerance: 0.27, unit: rating (1 to 7)}
  criterion: Method R. Reproduced when, under one reading of R1, p < 0.05 with CS+ higher and both means
    are within tolerance. Partially reproduced when the test holds and a mean is outside tolerance under
    both readings.
- id: fear-visual-acquisition
  statement: In the visual phase, participants report more fear when viewing the CS+ than when viewing
    the CS- (means 3.93 and 1.89).
  source: Results, Self-report ratings of fear, paragraph 2; Figure 2; Supplementary Table S2
  quote: in the visual acquisition phase, participants reported more fear both when viewing the CS+ and
    viewing the CS−, t (26) = 4.79, P < 0.001, d = 0.92
  statistics:
  - {test: paired t-test, statistic: "t(26) = 4.79, d = 0.92", p: 0.001, p_relation: "<", n: 27 participants}
  expected:
  - {quantity: mean fear viewing CS+ in the visual phase, value: 3.93, tolerance: 0.37, unit: rating (1 to 7)}
  - {quantity: mean fear viewing CS- in the visual phase, value: 1.89, tolerance: 0.26, unit: rating (1 to 7)}
  criterion: Method R. The sentence is garbled ("both when ... and"); the t-test and Table S2 show that CS+
    against CS- is meant. Judged as fear-imagery-acquisition.
- id: fear-imagery-to-view-generalization
  statement: Fear acquired to imagined stimuli generalizes to viewing them. In the imagery phase, fear is
    higher when viewing the CS+ than when viewing the CS- (means 2.81 and 1.37).
  source: Results, Self-report ratings of fear, paragraph 3; Figure 2; Supplementary Table S2
  quote: in the imagery acquisition phase when viewing the CS+ vs viewing the CS−, t (26) = 3.54, P =
    0.002, d = 0.68
  statistics:
  - {test: paired t-test, statistic: "t(26) = 3.54, d = 0.68", p: 0.002, n: 27 participants}
  expected:
  - {quantity: mean fear viewing CS+ in the imagery phase, value: 2.81, tolerance: 0.41, unit: rating (1 to 7)}
  - {quantity: mean fear viewing CS- in the imagery phase, value: 1.37, tolerance: 0.19, unit: rating (1 to 7)}
  criterion: Method R. Judged as fear-imagery-acquisition.
- id: fear-view-to-imagery-generalization
  statement: Fear acquired to viewed stimuli generalizes to imagining them. In the visual phase, fear is
    higher when imagining the CS+ than when imagining the CS- (means 3.15 and 1.85).
  source: Results, Self-report ratings of fear, paragraph 3; Figure 2; Supplementary Table S2
  quote: in the visual acquisition phase, participants reported more fear when imagining the CS+ than
    imagining the CS−, t (26) = 3.51, P = 0.002
  statistics:
  - {test: paired t-test, statistic: "t(26) = 3.51, d = 0.86", p: 0.002, n: 27 participants}
  expected:
  - {quantity: mean fear imagining CS+ in the visual phase, value: 3.15, tolerance: 0.37, unit: rating (1 to 7)}
  - {quantity: mean fear imagining CS- in the visual phase, value: 1.85, tolerance: 0.27, unit: rating (1 to 7)}
  criterion: Method R. Judged as fear-imagery-acquisition. The printed d does not follow from the t (see
    the opening comment) and is not judged.
- id: fear-visual-phase-view-vs-imagine
  statement: In the visual phase, fear of the viewed CS+ is not significantly greater than fear of the
    imagined CS+.
  source: Results, Self-report ratings of fear, paragraph 4
  quote: Within the visual acquisition phase, the viewed CS+ was not significantly greater than the
    imagined CS+, t (26) = 2.03, P = 0.052, d = 0.39
  statistics:
  - {test: paired t-test, statistic: "t(26) = 2.03, d = 0.39", p: 0.052, n: 27 participants}
  criterion: A claim of absence, judged on the paper's test, the paired t-test of Method R at 0.05, in the
    27 people (R1 a). Reproduced when p >= 0.05. The difference and its size are reported either way, as
    the paper's own p-value is at the threshold.
- id: fear-imagery-phase-imagine-above-view
  statement: In the imagery phase, fear is greater for the imagined than for the viewed stimulus, for the
    CS+ and for the CS-.
  source: Results, Self-report ratings of fear, paragraph 4
  quote: in the imagery acquisition phase, the imagined CS+ was greater than the viewed CS+, t (26) = 4.13,
    P < 0.001, d = 0.79, and the imagined CS− was also greater than the viewed CS−, t (26) = 2.37, P =
    0.025, d = 0.46
  statistics:
  - {about: "CS+, imagined against viewed", test: paired t-test, statistic: "t(26) = 4.13, d = 0.79", p: 0.001, p_relation: "<", n: 27 participants}
  - {about: "CS-, imagined against viewed", test: paired t-test, statistic: "t(26) = 2.37, d = 0.46", p: 0.025, n: 27 participants}
  criterion: Method R. Reproduced when both differences have p < 0.05 with the imagined stimulus higher;
    partially reproduced when one does. Readings R1.
- id: fear-viewed-stimuli-between-phases
  statement: Fear of viewed stimuli is greater in the visual phase than in the imagery phase, for the CS+
    and for the CS-.
  source: Results, Self-report ratings of fear, paragraph 4
  quote: there was greater self-reported fear when conditioning to the viewed CS+ (visual acquisition
    phase) than generalizing to the viewed CS+ (imagery acquisition phase), t (26) = 2.11, P = 0.045, d =
    0.41. This was similarly the case for the viewed CS− in both phases
  statistics:
  - {about: "viewed CS+, visual against imagery phase", test: paired t-test, statistic: "t(26) = 2.11, d = 0.41", p: 0.045, n: 27 participants}
  - {about: "viewed CS-, visual against imagery phase", test: paired t-test, statistic: "t(26) = 2.48, d = 0.48", p: 0.02, n: 27 participants}
  criterion: Method R. Reproduced when both differences have p < 0.05 with the visual phase higher;
    partially reproduced when one does. Readings R1.
- id: fear-imagined-csplus-between-phases
  statement: Fear of the imagined CS+ is greater when it was conditioned (imagery phase) than when fear
    generalized to it (visual phase).
  source: Results, Self-report ratings of fear, paragraph 4
  quote: significantly greater fear reported when participants were conditioned to the imagined CS+ (imagery
    acquisition phase) than generalizing to the imagined CS+ (visual acquisition phase), t (26) = 3.16, P
    = 0.004, d = 0.61
  statistics:
  - {test: paired t-test, statistic: "t(26) = 3.16, d = 0.61", p: 0.004, n: 27 participants}
  criterion: Method R. Reproduced when p < 0.05 with the imagery phase higher. Readings R1.
- id: fear-generalized-csminus
  statement: Fear of the imagined CS- in the visual phase is greater than fear of the viewed CS- in the
    imagery phase.
  source: Results, Self-report ratings of fear, paragraph 4
  quote: the generalized fear to the imagined CS− (visual acquisition phase) was greater than the generalized
    fear to the viewed CS− (imagery acquisition phase), t (26) = 2.30, P = 0.030
  statistics:
  - {test: paired t-test, statistic: "t(26) = 2.30, d = 0.06", p: 0.03, n: 27 participants}
  criterion: Method R. Reproduced when p < 0.05 with the imagined CS- higher. Readings R1. The printed d does
    not follow from the t (see the opening comment) and is not judged.
- id: fear-other-pairs-not-different
  statement: The other pairs of conditions do not differ in fear. In particular, the conditioned CS+ does not
    differ between phases (viewed in the visual phase against imagined in the imagery phase), nor does the
    generalized CS+ (imagined in the visual phase against viewed in the imagery phase).
  source: Results, Self-report ratings of fear, paragraph 4, last sentence; Supplementary 2.2.5
  quote: All other comparisons were non-significant
  statistics:
  - {about: "conditioned CS+, visual against imagery phase", test: paired t-test, statistic: "t(26) = 1.44", p: 0.16, n: 27 participants}
  - {about: "generalized CS+, visual against imagery phase", test: paired t-test, statistic: "t(26) = 0.93", p: 0.36, n: 27 participants}
  - {about: "CS- in the visual phase, imagined against viewed", test: paired t-test, statistic: "t(26) = 0.44", p: 0.66, n: 27 participants}
  - {about: "conditioned CS-, visual against imagery phase", test: paired t-test, statistic: "t(26) = 0.34", p: 0.74, n: 27 participants}
  criterion: A claim of absence, judged on the paper's paired t-tests (Method R) at 0.05 in the 27 people
    (R1 a), for the four pairs whose values Supplementary 2.2.5 prints. Reproduced when none has p < 0.05,
    partially reproduced when one or two do, not reproduced otherwise. The mean differences are
    reported either way.
- id: fear-full-sample
  statement: With all 31 participants, the ANOVA on self-reported fear leads to the same inferences as with
    the 27.
  source: Results, Self-report ratings of fear, paragraph 1; Supplementary 2.2.4, table of ANOVA results with
    all participants
  quote: the results of the supplementary analysis on the full sample of self-reported fear data are
    inferentially identical
  statistics:
  - {about: three-way interaction, test: 2 x 2 x 2 repeated measures ANOVA, statistic: "F(1, 30) = 9.96", p: 0.004, n: 31 participants}
  - {about: percept by phase, test: 2 x 2 x 2 repeated measures ANOVA, statistic: "F(1, 30) = 21.94", p: 0.001, p_relation: "<", n: 31 participants}
  - {about: main effect of CS type, test: 2 x 2 x 2 repeated measures ANOVA, statistic: "F(1, 30) = 40.33", p: 0.001, p_relation: "<", n: 31 participants}
  criterion: Method R with all 31 people. Reproduced when the three-way interaction, the percept by phase
    interaction and the main effect of CS type all have p < 0.05, and the CS by percept interaction, the CS by
    phase interaction and the main effect of phase do not (p = .107, .363 and .968 in the supplement).
    Partially reproduced when the first three hold and one of the others is significant. The supplement prints
    .000 for two p-values, recorded here as below 0.001. The main effect of percept is significant in
    both supplementary tables and is reported, not judged.
- id: fear-no-order-effect
  statement: The order of the two phases has no main effect on self-reported fear and does not interact with
    the other factors.
  source: Results, Self-report ratings of fear, paragraph 5; Supplementary Tables S4 and S5 (2.2.3 and 2.2.4)
  quote: We found no significant main effect of order, nor any significant interactions involving order (see
    Supplementary 2.2.3 and 2.2.4 for details)
  statistics:
  - {about: "main effect of order, imagery phase", test: mixed ANOVA, statistic: "F(1, 25) = 0.01", p: 0.91, n: 27 participants}
  - {about: "order by CS, imagery phase", test: mixed ANOVA, statistic: "F(1, 25) = 0.00", p: 0.994, n: 27 participants}
  - {about: "order by percept, imagery phase", test: mixed ANOVA, statistic: "F(1, 25) = 0.11", p: 0.746, n: 27 participants}
  - {about: "order by CS by percept, imagery phase", test: mixed ANOVA, statistic: "F(1, 25) = 0.87", p: 0.359, n: 27 participants}
  - {about: "main effect of order, visual phase", test: mixed ANOVA, statistic: "F(1, 25) = 0.26", p: 0.615, n: 27 participants}
  - {about: "order by CS, visual phase", test: mixed ANOVA, statistic: "F(1, 25) = 0.52", p: 0.476, n: 27 participants}
  - {about: "order by percept, visual phase", test: mixed ANOVA, statistic: "F(1, 25) = 4.16", p: 0.052, n: 27 participants}
  - {about: "order by CS by percept, visual phase", test: mixed ANOVA, statistic: "F(1, 25) = 1.28", p: 0.268, n: 27 participants}
  criterion: A claim of absence, judged on the paper's test, a mixed ANOVA per phase with CS type and percept
    within and order between participants (Supplementary 2.2.3, 2.2.4), in the 27 people (R1 a). Reproduced
    when none of the eight terms with order has p < 0.05. Not reproduced when any does. F and p of each are
    reported either way.
- id: fear-bayes-acquisition
  statement: Bayes factors give decisive evidence for differential fear acquired to imagined stimuli (BF10 of
    9968.59) and to viewed stimuli (429.75).
  source: Results, Bayesian analysis self-reported fear data, paragraph 1; Supplementary 2.2.6
  quote: the Bayesian (Bayes) analysis resulted in very strong, decisive evidence for H 1 relative to H 0 , BF
    10 (0.707) > 1000.00
  expected:
  - {quantity: "BF10, imagining CS+ against CS- in the imagery phase, prior scale 0.707", value: 9968.59, tolerance: 996.9}
  - {quantity: "BF10, viewing CS+ against CS- in the visual phase, prior scale 0.707", value: 429.75, tolerance: 42.98}
  criterion: The paper does not name the Bayesian test. It gives a prior scale, 0.707, as of the default Bayesian
    paired t-test with a Cauchy prior on effect size, two-sided, and its values follow from the printed t
    values under that test. That test is used, on the data of Method R (R1). Reproduced when both are within
    tolerance under one reading. Partially reproduced when both exceed 100, the usual bound for decisive
    evidence, and one is outside tolerance.
- id: fear-bayes-generalization
  statement: Bayes factors give very strong evidence, in the paper's words, for differential fear that
    generalizes from imagined to viewed stimuli (BF10 of 23.59) and from viewed to imagined stimuli (22.02).
  source: Results, Bayesian analysis self-reported fear data, paragraph 2; Supplementary 2.2.6
  quote: the Bayes analysis resulted in very strong evidence for H 1 relative to H 0 , BF 10 (0.707) = 23.59 ...
    BF 10 (0.707) = 22.02
  expected:
  - {quantity: "BF10, viewing CS+ against CS- in the imagery phase, prior scale 0.707", value: 23.59, tolerance: 2.36}
  - {quantity: "BF10, imagining CS+ against CS- in the visual phase, prior scale 0.707", value: 22.02, tolerance: 2.2}
  criterion: The test of fear-bayes-acquisition. Reproduced when both are within tolerance under one reading of
    R1. Partially reproduced when both exceed 10 (at least strong evidence on the usual scale) and one is outside
    tolerance.
- id: effort-interaction
  statement: Self-reported imagery effort shows an interaction of CS type and phase.
  source: Results, Self-report ratings of imagery effort and vividness, paragraph 1; Supplementary 2.4
  quote: The imagery effort ANOVA found a significant interaction, F (1, 26) = 8.16, P = 0.008
  statistics:
  - {test: 2 x 2 repeated measures ANOVA, statistic: "F(1, 26) = 8.16", p: 0.008, n: 27 participants}
  criterion: Method R, effort ratings. Reproduced when the interaction has p < 0.05 and CS+ minus CS- is larger in
    the imagery phase than in the visual phase (0.44 against -0.30 from Table S2). Readings R1.
- id: effort-pairs-not-different
  statement: No pair of conditions differs significantly in imagery effort; two differences are trends, the CS+
    above the CS- in the imagery phase, and the CS- of the imagery phase against that of the visual phase.
  source: Results, Self-report ratings of imagery effort and vividness, paragraph 1
  quote: all possible combinations of t -tests were found to be not significant
  statistics:
  - {about: "imagery phase, CS+ against CS-", test: paired t-test, statistic: "t(26) = 2, d = 0.38", p: 0.056, n: 27 participants}
  - {about: "CS-, imagery against visual phase", test: paired t-test, statistic: "t(26) = 1.86, d = 0.36", p: 0.075, n: 27 participants}
  criterion: A claim of absence, judged on the paper's paired t-tests at 0.05 in the 27 people (R1 a), for all six
    pairs of the four conditions ("all possible combinations"). Reproduced when none has p < 0.05, not reproduced
    when any does. The text calls the CS- of the imagery phase greater than that of the visual phase,
    while Table S2 has the reverse (4.67 against 5.19). The direction is reported, not judged.
- id: vividness-no-effects
  statement: Imagery vividness does not depend on CS type, phase or their interaction.
  source: Results, Self-report ratings of imagery effort and vividness, paragraph 2; Supplementary 2.3
  quote: the imagery vividness ANOVA reported no significant findings
  statistics:
  - {about: main effect of CS type, test: 2 x 2 repeated measures ANOVA, statistic: "F(1, 26) = 0.05", p: 0.819, n: 27 participants}
  - {about: main effect of phase, test: 2 x 2 repeated measures ANOVA, statistic: "F(1, 26) = 0.14", p: 0.708, n: 27 participants}
  - {about: interaction, test: 2 x 2 repeated measures ANOVA, statistic: "F(1, 26) = 0.33", p: 0.574, n: 27 participants}
  criterion: A claim of absence, judged on the paper's ANOVA on vividness ratings (Method R) in the 27 people (R1
    a). Reproduced when no effect has p < 0.05, not reproduced when any does. The means are reported.
- id: vividness-robust
  statement: Participants report generally robust vividness of their imagery for both stimuli, with medians of 6 in
    the imagery phase and 5 in the visual phase on a scale of 1 to 7.
  source: Results, Self-report ratings of imagery effort and vividness, paragraph 2; Discussion, paragraph 6
  quote: imagery acquisition CS+ ... median = 6.00; imagery acquisition CS− ... median = 6.00; visual acquisition CS+
    ... median = 5.00; and visual acquisition CS− ... median = 5.00
  expected:
  - {quantity: "median vividness, CS+, imagery phase", value: 6, tolerance: 0.6, unit: rating (1 to 7)}
  - {quantity: "median vividness, CS-, imagery phase", value: 6, tolerance: 0.6, unit: rating (1 to 7)}
  - {quantity: "median vividness, CS+, visual phase", value: 5, tolerance: 0.5, unit: rating (1 to 7)}
  - {quantity: "median vividness, CS-, visual phase", value: 5, tolerance: 0.5, unit: rating (1 to 7)}
  criterion: Method R, vividness ratings. Reproduced when the four medians are within tolerance under one reading of
    R1. Partially reproduced when they are not but all four are above 4, the middle of the scale.
- id: scr-three-way-interaction
  statement: The SCR shows a three-way interaction of CS type, percept modality and phase.
  source: Results, SCR data, paragraph 1; Supplementary Table S8; Figure 3
  quote: There was a significant three-way interaction, F (1, 26) = 8.37, P = 0.008
  statistics:
  - {test: 2 x 2 x 2 repeated measures ANOVA, statistic: "F(1, 26) = 8.37", p: 0.008, n: 27 participants}
  criterion: Method S. Reproduced when the three-way interaction has p < 0.05 and the CS+ minus CS- difference is
    larger for the conditioned modality than for the other (0.16 and 0.16 against 0.04 and 0.02 from Table S7).
    Readings S1 to S3, run by changing one detail of the main reading at a time. The outcome is the one all
    give; where they differ the main reading decides and the outcome is marked as resting on an assumption.
- id: scr-percept-by-phase
  statement: The SCR shows an interaction of percept modality and phase, with larger responses for the modality that
    is conditioned in the phase.
  source: Results, SCR data, paragraph 1; Supplementary Tables S7 and S8
  quote: an interaction between percept modality and phase, F (1, 26) = 8.93, P = 0.006
  statistics:
  - {test: 2 x 2 x 2 repeated measures ANOVA, statistic: "F(1, 26) = 8.93", p: 0.006, n: 27 participants}
  criterion: Method S. Reproduced when the interaction has p < 0.05 and imagining minus viewing is larger in the
    imagery phase than in the visual phase (the direction is from Table S7). Readings as in
    scr-three-way-interaction.
- id: scr-cs-main-effect
  statement: The SCR is larger for the CS+ than for the CS- overall.
  source: Results, SCR data, paragraph 1; Supplementary Table S8
  quote: Finally, there was a main effect of CS type, F (1, 26) = 14.68, P < 0.001
  statistics:
  - {test: 2 x 2 x 2 repeated measures ANOVA, statistic: "F(1, 26) = 14.68", p: 0.001, p_relation: "<", n: 27 participants}
  criterion: Method S. Reproduced when the main effect of CS type has p < 0.05 with CS+ above CS-. Readings as in
    scr-three-way-interaction. The effects the text calls not significant (percept, phase, CS by percept, CS by
    phase) are reported with it.
- id: scr-imagery-acquisition
  statement: In the imagery phase, the SCR is larger when imagining the CS+ than when imagining the CS- (means 0.38
    and 0.22).
  source: Results, SCR data, paragraph 2; Figure 3; Supplementary Table S7
  quote: in the imagery acquisition phase, participants had a larger SCR when imagining the CS+ than when imagining
    the CS−, t (26) = 3.26, P = 0.003, d = 0.63
  statistics:
  - {test: paired t-test, statistic: "t(26) = 3.26, d = 0.63", p: 0.003, n: 27 participants}
  expected:
  - {quantity: "mean SCR imagining CS+, imagery phase", value: 0.38, tolerance: 0.075, unit: square root of microsiemens}
  - {quantity: "mean SCR imagining CS-, imagery phase", value: 0.22, tolerance: 0.042, unit: square root of microsiemens}
  criterion: Method S. The test is judged as in scr-three-way-interaction, and holds when p < 0.05 with CS+ larger.
    Reproduced when the test holds and both means are within tolerance under at least one reading. Partially
    reproduced when the test holds and no reading puts both means within tolerance.
- id: scr-visual-acquisition
  statement: In the visual phase, the SCR is larger when viewing the CS+ than when viewing the CS- (means 0.36 and
    0.20).
  source: Results, SCR data, paragraph 2; Figure 3; Supplementary Table S7
  quote: participants also showed a greater SCR when acquiring fear of viewing the CS+ than viewing the CS−, t (26) =
    3.07, P = 0.005, d = 0.59
  statistics:
  - {test: paired t-test, statistic: "t(26) = 3.07, d = 0.59", p: 0.005, n: 27 participants}
  expected:
  - {quantity: "mean SCR viewing CS+, visual phase", value: 0.36, tolerance: 0.067, unit: square root of microsiemens}
  - {quantity: "mean SCR viewing CS-, visual phase", value: 0.20, tolerance: 0.033, unit: square root of microsiemens}
  criterion: Method S. Judged as scr-imagery-acquisition.
- id: scr-no-imagery-to-view-generalization
  statement: In the imagery phase, the SCR does not differ between viewing the CS+ and viewing the CS-.
  source: Results, SCR data, paragraph 3; Figure 3
  quote: in the imagery acquisition phase, there was no significant difference in the generalized SCR when viewing the
    CS+ vs viewing the CS−, t (26) = 1.17, P = 0.252, d = 0.23
  statistics:
  - {test: paired t-test, statistic: "t(26) = 1.17, d = 0.23", p: 0.252, n: 27 participants}
  criterion: A claim of absence, judged on the paper's paired t-test at 0.05 under the main reading of Method S.
    Reproduced when p >= 0.05, not reproduced otherwise. The difference and d are reported, and the other readings
    shown.
- id: scr-no-view-to-imagery-generalization
  statement: In the visual phase, the SCR does not differ between imagining the CS+ and imagining the CS-.
  source: Results, SCR data, paragraph 3; Figure 3
  quote: In the visual acquisition phase, there was also no difference in SCR when imagining the CS+ vs imagining the
    CS−, t (26) = 1.23, P = 0.230, d = 0.24
  statistics:
  - {test: paired t-test, statistic: "t(26) = 1.23, d = 0.24", p: 0.23, n: 27 participants}
  criterion: A claim of absence, judged as scr-no-imagery-to-view-generalization.
- id: scr-conditioned-above-generalized-within-phase
  statement: Within each phase, the SCR to the CS+ is larger in the conditioned modality, imagined above viewed in the
    imagery phase and viewed above imagined in the visual phase.
  source: Results, SCR data, paragraph 4
  quote: the SCR was significantly greater for the imagined CS+ than the viewed CS+, t (26) = 2.38, P = 0.025, d = 0.46.
    Within the visual acquisition phase, the viewed CS+ SCR was greater than the imagined CS+ SCR, t (26) = 3.30, P =
    0.003, d = 0.63
  statistics:
  - {about: "imagery phase, imagined against viewed CS+", test: paired t-test, statistic: "t(26) = 2.38, d = 0.46", p: 0.025, n: 27 participants}
  - {about: "visual phase, viewed against imagined CS+", test: paired t-test, statistic: "t(26) = 3.30, d = 0.63", p: 0.003, n: 27 participants}
  criterion: Method S. Reproduced when both differences have p < 0.05 in the stated direction; partially reproduced when
    one does. Readings as in scr-three-way-interaction.
- id: scr-imagined-csplus-between-phases
  statement: The SCR to the imagined CS+ is larger when it was conditioned (imagery phase) than when it was a
    generalization stimulus (visual phase).
  source: Results, SCR data, paragraph 4
  quote: the CR to the imagined CS+ in the imagery acquisition phase was greater than the generalization response to the
    imagined CS+ from the visual acquisition phase, t (26) = 2.56, P = 0.017, d = 0.49
  statistics:
  - {test: paired t-test, statistic: "t(26) = 2.56, d = 0.49", p: 0.017, n: 27 participants}
  criterion: Method S. Reproduced when p < 0.05 with the imagery phase larger. Readings as in
    scr-three-way-interaction.
- id: scr-other-pairs-not-different
  statement: The other pairs of conditions do not differ in SCR. In particular, the conditioned CS+ does not differ
    between phases, nor does the generalized CS+, and no pair of CS- conditions differs.
  source: Results, SCR data, paragraph 4, last sentence; Supplementary 2.5.5
  quote: All other comparisons were non-significant ( Supplementary 2.5.5 )
  statistics:
  - {about: "conditioned CS+, visual against imagery phase", test: paired t-test, statistic: "t(26) = 0.42", p: 0.68, n: 27 participants}
  - {about: "generalized CS+, visual against imagery phase", test: paired t-test, statistic: "t(26) = 1.00", p: 0.32, n: 27 participants}
  - {about: "viewed CS+, visual against imagery phase", test: paired t-test, statistic: "t(26) = 1.84", p: 0.08, n: 27 participants}
  - {about: "CS- in the visual phase, viewed against imagined", test: paired t-test, statistic: "t(26) = 1.00", p: 0.33, n: 27 participants}
  - {about: "CS- in the imagery phase, imagined against viewed", test: paired t-test, statistic: "t(26) = 0.44", p: 0.66, n: 27 participants}
  - {about: "generalized CS-, visual against imagery phase", test: paired t-test, statistic: "t(26) = 0.66", p: 0.51, n: 27 participants}
  - {about: "viewed CS-, visual against imagery phase", test: paired t-test, statistic: "t(26) = 0.26", p: 0.8, n: 27 participants}
  - {about: "imagined CS-, imagery against visual phase", test: paired t-test, statistic: "t(26) = 1.36", p: 0.18, n: 27 participants}
  - {about: "conditioned CS-, visual against imagery phase", test: paired t-test, statistic: "t(26) = 0.71", p: 0.49, n: 27 participants}
  criterion: A claim of absence, judged on the paper's paired t-tests at 0.05 under the main reading of Method S, for the
    nine pairs listed. Reproduced when none has p < 0.05, partially reproduced when one or two do and the
    conditioned CS+ still does not differ between phases, not reproduced otherwise. The fifth pair is printed as
    "imagined CS-" against "imagined CS-" and is read as imagined against viewed.
- id: scr-no-order-effect
  statement: The order of the two phases has no main effect on the SCR and does not interact with the other factors.
  source: Results, SCR data, paragraph 5; Supplementary Tables S9 and S10
  quote: We found no significant main effect of order, nor any significant interactions involving order (see
    Supplementary 2.5.3 and 2.5.4 for details)
  statistics:
  - {about: "main effect of order, imagery phase", test: mixed ANOVA, statistic: "F(1, 25) = 0.03", p: 0.875, n: 27 participants}
  - {about: "order by CS, imagery phase", test: mixed ANOVA, statistic: "F(1, 25) = 0.34", p: 0.562, n: 27 participants}
  - {about: "order by percept, imagery phase", test: mixed ANOVA, statistic: "F(1, 25) = 1.23", p: 0.278, n: 27 participants}
  - {about: "order by CS by percept, imagery phase", test: mixed ANOVA, statistic: "F(1, 25) = 0.02", p: 0.898, n: 27 participants}
  - {about: "main effect of order, visual phase", test: mixed ANOVA, statistic: "F(1, 25) = 1.76", p: 0.196, n: 27 participants}
  - {about: "order by CS, visual phase", test: mixed ANOVA, statistic: "F(1, 25) = 0.17", p: 0.684, n: 27 participants}
  - {about: "order by percept, visual phase", test: mixed ANOVA, statistic: "F(1, 25) = 0.14", p: 0.714, n: 27 participants}
  - {about: "order by CS by percept, visual phase", test: mixed ANOVA, statistic: "F(1, 25) = 0.87", p: 0.359, n: 27 participants}
  criterion: A claim of absence, judged on the paper's mixed ANOVA per phase (CS type and percept within, order between
    participants; Supplementary 2.5.3, 2.5.4) under the main reading of Method S. Reproduced when none of the eight
    terms with order has p < 0.05, not reproduced when any does. F and p of each are reported.
- id: scr-bayes-acquisition
  statement: Bayes factors give strong evidence for a differential SCR acquired to imagined stimuli (BF10 of 12.56) and
    substantial evidence for one acquired to viewed stimuli (8.54).
  source: Results, Bayes analysis SCR data, paragraph 1; Supplementary 2.5.6
  quote: the Bayes analysis resulted in strong evidence for H 1 relative to H 0 , BF 10 (0.707) = 12.56 ... BF 10
    (0.707) = 8.54
  expected:
  - {quantity: "BF10, imagining CS+ against CS- in the imagery phase, prior scale 0.707", value: 12.56, tolerance: 1.26}
  - {quantity: "BF10, viewing CS+ against CS- in the visual phase, prior scale 0.707", value: 8.54, tolerance: 0.85}
  criterion: The test of fear-bayes-acquisition on the data of Method S. Reproduced when both are within tolerance under
    one of the readings S1 to S3. Partially reproduced when, under the main reading, both exceed 3, the usual lower
    bound of substantial evidence, and no reading puts both within tolerance.
- id: scr-bayes-generalization
  statement: Bayes factors give anecdotal evidence for no differential SCR in generalization, from imagined to viewed
    stimuli (BF01 of 2.65) and from viewed to imagined stimuli (2.49).
  source: Results, Bayes analysis SCR data, paragraph 2; Supplementary 2.5.6
  quote: the Bayes analysis resulted in anecdotal evidence for H 0 relative to H 1 , BF 01 (0.707) = 2.65 ... BF 01
    (0.707) = 2.49
  expected:
  - {quantity: "BF01, viewing CS+ against CS- in the imagery phase, prior scale 0.707", value: 2.65, tolerance: 0.27}
  - {quantity: "BF01, imagining CS+ against CS- in the visual phase, prior scale 0.707", value: 2.49, tolerance: 0.25}
  criterion: The test of fear-bayes-acquisition on the data of Method S. Reproduced when both are within tolerance under
    one of the readings S1 to S3. Partially reproduced when, under the main reading, both BF01 exceed 1 and no reading
    puts both within tolerance.
- id: roi-imagery-acquisition
  statement: In the right aIn ROI, imagining the CS+ gives more activation than imagining the CS- during the imagery
    phase (248 voxels, peak z 3.82 at 40, 24, 6).
  source: Results, Neuroimaging, Fear acquisition, paragraph 1; Figure 4, top row; Table 1
  quote: Both the imagery fear acquisition analysis (i.e. imagine CS+ vs imagine CS− from the imagery acquisition phase)
    and visual fear acquisition analysis (i.e. view CS+ vs view CS− from the visual acquisition phase) revealed
    significant activation within the ROI
  statistics:
  - {test: "FLAME 1 and 2 group test, cluster-forming z > 2.3, within the ROI", p: 0.05, p_relation: "<", corrected: "cluster-wise, Gaussian random field theory", n: 31 participants}
  data: with_inputs
  criterion: Method F with the right aIn map of Greening et al. (2022) as pre-threshold mask. Reproduced when the
    contrast imagine CS+ > imagine CS- of the imagery phase has at least one significant cluster in the ROI. Readings
    F1 to F3. Peak and size are compared with Table 1, not judged. The whole-brain result is shown with it.
- id: roi-visual-acquisition
  statement: In the right aIn ROI, viewing the CS+ gives more activation than viewing the CS- during the visual phase (185
    voxels, peak z 3.52 at 36, 26, 4, and 23 voxels, peak z 2.87 at 54, 6, 6).
  source: Results, Neuroimaging, Fear acquisition, paragraph 1; Figure 4, bottom row; Table 1
  quote: results from viewing the CS+ > viewing the CS− during the visual acquisition phase reveal significant
    differential acquisition in the right aIn
  statistics:
  - {test: "FLAME 1 and 2 group test, cluster-forming z > 2.3, within the ROI", p: 0.05, p_relation: "<", corrected: "cluster-wise, Gaussian random field theory", n: 31 participants}
  data: with_inputs
  criterion: Judged as roi-imagery-acquisition, for the contrast view CS+ > view CS- of the visual phase.
- id: roi-imagery-to-view-generalization
  statement: In the right aIn ROI, viewing the CS+ gives more activation than viewing the CS- during the imagery phase (54
    voxels, peak z 3.02 at 38, 26, 2).
  source: Results, Fear generalization, Imagery-to-view generalization; Figure 6, top row; Table 1
  quote: Our small-volume ROI analysis revealed significant activity in the right aIn when viewing the CS+ vs viewing the
    CS− during the imagery acquisition phase
  statistics:
  - {test: "FLAME 1 and 2 group test, cluster-forming z > 2.3, within the ROI", p: 0.05, p_relation: "<", corrected: "cluster-wise, Gaussian random field theory", n: 31 participants}
  data: with_inputs
  criterion: Judged as roi-imagery-acquisition, for the contrast view CS+ > view CS- of the imagery phase.
- id: roi-view-to-imagery-generalization
  statement: In the right aIn ROI, imagining the CS+ gives more activation than imagining the CS- during the visual phase
    (17 voxels, peak z 2.45 at 34, 26, 8).
  source: Results, Fear generalization, View-to-imagery generalization; Figure 6, bottom row; Table 1
  quote: ROI analysis revealed significant activity in the right aIn, this time when imagining the CS+ vs imagining the
    CS− during the visual acquisition phase
  statistics:
  - {test: "FLAME 1 and 2 group test, cluster-forming z > 2.3, within the ROI", p: 0.05, p_relation: "<", corrected: "cluster-wise, Gaussian random field theory", n: 31 participants}
  data: with_inputs
  criterion: Judged as roi-imagery-acquisition, for the contrast imagine CS+ > imagine CS- of the visual phase.
- id: roi-no-csminus-above-csplus
  statement: In the right aIn ROI, no contrast shows more activation for the CS- than for the CS+, in acquisition or in
    generalization.
  source: Table 1 (the four CS- > CS+ rows)
  inferred: Read from the four rows of Table 1 that say "No significant clusters"; no sentence of the text states it.
  data: with_inputs
  criterion: A claim of absence, judged on the paper's test, the ROI test of roi-imagery-acquisition under the main model
    of Method F, for the four CS- > CS+ contrasts (imagine and view, in each phase). Reproduced when none has a
    significant cluster in the ROI, not reproduced when any does.
- id: wholebrain-imagery-acquisition
  statement: Across the whole brain, imagining the CS+ gives more activation than imagining the CS- in a right-hemisphere
    cluster that includes the anterior insula, frontal operculum and inferior frontal gyrus (2076 voxels, peak z 4.30 at
    36, 14, -14).
  source: Results, Neuroimaging, Fear acquisition, paragraph 2; Figure 5, top row; Table 2
  quote: The whole-brain analysis of imagine CS+ vs imagine CS− from the imagery acquisition phase revealed significantly
    greater activity in a right-hemisphere cluster that included the aIn, frontal operculum and inferior frontal gyrus
  statistics:
  - {test: "FLAME 1 and 2 group test, cluster-forming z > 2.3, whole brain", p: 0.05, p_relation: "<", corrected: "cluster-wise, Gaussian random field theory", n: 31 participants}
  criterion: Method F, whole brain, with its matching rules. Reproduced when a significant right-hemisphere cluster matches
    the printed peak or has voxels in all three regions (Harvard-Oxford insular cortex, frontal operculum cortex and
    inferior frontal gyrus). Partially reproduced when a significant cluster reaches only the right insula. Readings F1
    to F3. Whether the left insula has a cluster, which Table 2 does not list, is reported.
- id: wholebrain-imagery-csminus-precentral
  statement: Across the whole brain, imagining the CS- gives more activation than imagining the CS+ in the left precentral
    gyrus during the imagery phase (4312 voxels, peak z 4.81 at -52, -8, 38).
  source: Results, Neuroimaging, Fear acquisition, paragraph 2; Table 2
  quote: A whole-brain analysis also revealed significantly greater activity in the precentral gyrus when imagining the CS−
    than when imagining the CS+
  statistics:
  - {test: "FLAME 1 and 2 group test, cluster-forming z > 2.3, whole brain", p: 0.05, p_relation: "<", corrected: "cluster-wise, Gaussian random field theory", n: 31 participants}
  criterion: Method F, whole brain, with its matching rules, for imagine CS- > imagine CS+ of the imagery phase. Reproduced
    when a significant cluster matches the printed peak or has voxels in the left precentral gyrus. Readings F1 to F3.
- id: wholebrain-visual-acquisition
  statement: Across the whole brain, viewing the CS+ gives more activation than viewing the CS- in the fear-conditioning
    network, namely the dorsal anterior cingulate and dorsal medial prefrontal cortex, the bilateral anterior insula and
    the bilateral posterior parietal cortex.
  source: Results, Neuroimaging, Fear acquisition, paragraph 3; Figure 5, bottom row; Table 2
  quote: The whole-brain analysis of the view CS+ vs view CS− from the visual acquisition phase revealed robust activity in
    multiple regions of the fear-conditioning network. For example, differential activity (CS+ > CS−) was observed in the
    bilateral aIn and the dACC/dmPFC
  statistics:
  - {test: "FLAME 1 and 2 group test, cluster-forming z > 2.3, whole brain", p: 0.05, p_relation: "<", corrected: "cluster-wise, Gaussian random field theory", n: 31 participants}
  criterion: Method F, whole brain, with its matching rules, for view CS+ > view CS- of the visual phase. The five Table 2
    peaks are dACC/dmPFC (-2, 6, 38; z 5.53), right posterior parietal (58, -26, 26; z 5.08), right aIn (50, -2, 12; z
    4.77), left aIn (-62, 6, 6; z 4.16) and left posterior parietal (-58, -30, 28; z 4.96). Atlas labels for rule (b) are
    the anterior cingulate or paracingulate gyrus, the insular cortex on each side, and the supramarginal gyrus or
    parietal operculum on each side, which is where the printed parietal peaks lie. Reproduced when all five are found.
    Partially reproduced when the dACC/dmPFC and at least one insula are found but not all five. Readings F1 to F3.
- id: wholebrain-visual-no-csminus
  statement: Across the whole brain, no region is more active when viewing the CS- than when viewing the CS+ in the visual
    phase.
  source: Table 2 (visual acquisition phase, view CS- > view CS+)
  inferred: Read from the last row of Table 2, which says "No significant clusters"; no sentence of the text states it.
  criterion: A claim of absence, judged on the whole-brain test under the main model of Method F, for view CS- > view CS+ of
    the visual phase. Reproduced when there is no significant cluster, not reproduced when there is any. The size and
    peak of any cluster are reported.
- id: no-difference-visual-vs-imagery-acquisition
  statement: Differential activity (CS+ against CS-) does not differ significantly between visual acquisition and imagery
    acquisition.
  source: Results, Differences in differential activity for visual acquisition vs imagery acquisition
  quote: This analysis revealed no significant clusters of activation
  criterion: A claim of absence. The section does not describe the analysis. From its heading it is the paired difference,
    per person, of (view CS+ minus view CS-, visual phase) and (imagine CS+ minus imagine CS-, imagery phase), in both
    directions, tested at the group level as in Method F (main model). The paper does not say whether the search volume was
    the whole brain or the right aIn ROI. It is read as the whole brain, as the section follows the whole-brain
    results and the ROI table has no row for it; the ROI test is shown as a variant. Reproduced when neither direction
    has a significant cluster, not reproduced when one does.
- id: mvpa-ain-imagery-to-visual-acquisition
  statement: In the right aIn, a classifier trained on imagined CS+ against CS- in the imagery phase classifies viewed CS+
    against CS- in the visual phase above chance.
  source: Results, MVPA cross-classification, Right aIn cross-classification, paragraph 1; Figure 7, top row
  quote: the classifier trained on the imagery trials of imagery acquisition phase (imagine CS+ non-reinforced trials vs
    imagine CS− trials) revealed significant cross-classification of view trials from visual acquisition trials (view CS+ vs
    view CS− trials) above chance, P < 0.001
  statistics:
  - {test: permutation and bootstrap group null (Stelzer et al. 2013), p: 0.001, p_relation: "<", n: 31 participants}
  data: with_inputs
  criterion: Method M, right aIn map. Train on imagine trials of the imagery phase, test on view trials of the visual phase.
    Reproduced when the group mean accuracy is above 50% with P < 0.05. Readings M1 and M2.
- id: mvpa-ain-visual-to-imagery-acquisition
  statement: In the right aIn, a classifier trained on viewed CS+ against CS- in the visual phase classifies imagined CS+
    against CS- in the imagery phase above chance.
  source: Results, MVPA cross-classification, Right aIn cross-classification, paragraph 1; Figure 7, top row
  quote: also revealed significant cross-classification of imagine trials from the imagery acquisition phase (imagine CS+ vs
    imagine CS− trials) above chance, P = 0.018
  statistics:
  - {test: permutation and bootstrap group null (Stelzer et al. 2013), p: 0.018, n: 31 participants}
  data: with_inputs
  criterion: Method M, right aIn map. Train on view trials of the visual phase, test on imagine trials of the imagery phase.
    Judged as mvpa-ain-imagery-to-visual-acquisition.
- id: mvpa-ain-no-imagery-to-view-generalization
  statement: In the right aIn, a classifier trained on imagined CS+ against CS- in the imagery phase does not classify the
    viewed stimuli of the same phase above chance.
  source: Results, MVPA cross-classification, Right aIn cross-classification, paragraph 2; Figure 7, top row
  quote: the classifier trained on the imagery trials of imagery acquisition was unable to classify the view trials of the
    imagery acquisition phase (i.e. the imagery-to-view generalization trials) above chance, P = 0.093
  statistics:
  - {test: permutation and bootstrap group null (Stelzer et al. 2013), p: 0.093, n: 31 participants}
  data: with_inputs
  criterion: A claim of absence, judged on the paper's test under the main model of Method M. Train on imagine trials and
    test on view trials of the imagery phase, right aIn map. Reproduced when P >= 0.05, not reproduced otherwise. The
    mean accuracy is reported, and the other readings shown.
- id: mvpa-ain-no-view-to-imagery-generalization
  statement: In the right aIn, a classifier trained on viewed CS+ against CS- in the visual phase does not classify the
    imagined stimuli of the same phase above chance.
  source: Results, MVPA cross-classification, Right aIn cross-classification, paragraph 2; Figure 7, top row
  quote: the classifier trained on the view trials of visual acquisition was unable to cross-classify the imagery trials of
    the visual acquisition phase (i.e. the view-to-imagery generalization trials) above chance, P = 0.11
  statistics:
  - {test: permutation and bootstrap group null (Stelzer et al. 2013), p: 0.11, n: 31 participants}
  data: with_inputs
  criterion: A claim of absence, judged as mvpa-ain-no-imagery-to-view-generalization. Train on view trials and test on
    imagine trials of the visual phase.
- id: mvpa-amygdala-imagery-to-visual-acquisition
  statement: In the bilateral amygdala, a classifier trained on imagined CS+ against CS- in the imagery phase classifies viewed
    CS+ against CS- in the visual phase above chance.
  source: Results, MVPA cross-classification, Bilateral amygdala, paragraph 1; Figure 7, bottom row
  quote: revealed significant cross-classification of view trials from visual acquisition trials (view CS+ vs view CS− trials)
    above chance, P = 0.004
  statistics:
  - {test: permutation and bootstrap group null (Stelzer et al. 2013), p: 0.004, n: 31 participants}
  criterion: Method M, amygdala voxels. Train on imagine trials of the imagery phase, test on view trials of the visual
    phase. Reproduced when the group mean accuracy is above 50% with P < 0.05. Readings M1 to M3.
- id: mvpa-amygdala-no-visual-to-imagery-acquisition
  statement: In the bilateral amygdala, a classifier trained on viewed CS+ against CS- in the visual phase does not classify
    imagined CS+ against CS- in the imagery phase significantly above chance.
  source: Results, MVPA cross-classification, Bilateral amygdala, paragraph 1; Figure 7, bottom row
  quote: did not reveal significant cross-classification of imagine trials from the imagery acquisition phase (imagine CS+ vs
    imagine CS− trials) above chance, P = 0.066
  statistics:
  - {test: permutation and bootstrap group null (Stelzer et al. 2013), p: 0.066, n: 31 participants}
  criterion: A claim of absence, judged on the paper's test under the main model of Method M, amygdala voxels. Train on view
    trials of the visual phase, test on imagine trials of the imagery phase. Reproduced when P >= 0.05, not reproduced
    otherwise. The mean accuracy is reported, and the other readings shown.
- id: mvpa-amygdala-imagery-to-view-generalization
  statement: In the bilateral amygdala, a classifier trained on imagined CS+ against CS- in the imagery phase classifies the
    viewed stimuli of the same phase above chance.
  source: Results, MVPA cross-classification, Bilateral amygdala, paragraph 2; Figure 7, bottom row
  quote: the classifier trained on the imagery trials of imagery acquisition significantly cross-classified the view trials of
    the imagery acquisition phase (i.e. the imagery-to-view generalization trials) above chance, P = 0.017
  statistics:
  - {test: permutation and bootstrap group null (Stelzer et al. 2013), p: 0.017, n: 31 participants}
  criterion: Method M, amygdala voxels. Train on imagine trials and test on view trials of the imagery phase. Judged as
    mvpa-amygdala-imagery-to-visual-acquisition.
- id: mvpa-amygdala-view-to-imagery-generalization
  statement: In the bilateral amygdala, a classifier trained on viewed CS+ against CS- in the visual phase classifies the
    imagined stimuli of the same phase above chance.
  source: Results, MVPA cross-classification, Bilateral amygdala, paragraph 2; Figure 7, bottom row
  quote: the classifier trained on the view trials of visual acquisition was able to cross-classify the imagery trials of the
    visual acquisition phase (i.e. the view-to-imagery generalization trials) significantly above chance, P = 0.015
  statistics:
  - {test: permutation and bootstrap group null (Stelzer et al. 2013), p: 0.015, n: 31 participants}
  criterion: Method M, amygdala voxels. Train on view trials and test on imagine trials of the visual phase. Judged as
    mvpa-amygdala-imagery-to-visual-acquisition.
- id: habituation-imagery-conjunction
  statement: Imagery before conditioning activates, in both phases, a frontoparietal network and parts of visual cortex,
    including the occipital pole and the lateral occipital cortex.
  source: Results, Conjunction analysis of imagery trials during habituation/practice; Figure 8, top; Table 3; Supplementary
    2.6.1
  quote: we observed bilateral activity aspects of the frontoparietal cortex including in the middle frontal gyrus, superior
    frontal gyrus, angular gyrus and superior parietal lobe ... Most notably, we observed significant activity in parts of the
    visual cortex including the occipital pole and the lateral occipital cortex
  statistics:
  - {test: "conjunction (easythresh_conj), cluster-forming z > 2.3, whole brain", p: 0.05, p_relation: "<", corrected: "cluster-wise, Gaussian random field theory", n: 31 participants}
  criterion: Methods, Independent evaluation of visual imagery. Habituation runs, Method F. Per phase, both imagery conditions
    against baseline at the group level; the two uncorrected z maps enter easythresh_conj (z > 2.3, cluster P < 0.05).
    Harvard-Oxford labels, with the rules of Method F. Reproduced when the conjunction has significant voxels in the middle
    frontal gyrus, superior frontal gyrus, angular gyrus and superior parietal lobule of both hemispheres, and in the
    occipital pole and the lateral occipital cortex of at least one. Partially reproduced when the occipital pole or the
    lateral occipital cortex is found but a frontoparietal region is missing on a side. Readings F1 to F3. Table 3 puts
    the occipital pole in the left cluster only (5652 voxels, peak z 6.71 at -42, -54, 54); the side is reported. The other
    Table 3 peaks are (54, 10, 8; z 5.13, 12 685 voxels) and (40, -52, 58; z 5.43, 2941 voxels).
- id: visual-cortex-imagery-phase
  statement: The visual cortex region found in the habituation runs is active above baseline during imagery trials of the
    imagery phase's acquisition runs.
  source: Results, Visual cortex ROI analysis on imagery trials during acquisition; Figure 8, bottom left
  quote: Using the visual cortex ROI, compared to baseline, there was significant activity in the visual cortex during the
    imagery trials for both the imagery acquisition runs, t(30) = 4.19, P < 0.001
  statistics:
  - {test: one-sample t-test against baseline, statistic: "t(30) = 4.19", p: 0.001, p_relation: "<", n: 31 participants}
  depends_on:
  - habituation-imagery-conjunction
  criterion: The ROI comes from the significant cluster of habituation-imagery-conjunction that reaches visual cortex. It is
    eroded until the visual part is disconnected, and that part is dilated by the same factor (Methods, Independent
    evaluation of visual imagery, last paragraph). Per person, the percent signal change (Figure 8 legend) of imagery
    against baseline in the ROI, averaged over its voxels and over the six acquisition runs, then a two-sided one-sample
    t-test over 31 people (the printed 30 degrees of freedom). Reproduced when the mean is above zero with p < 0.05.
    Open, with readings. (1) The erosion kernel and count. The smallest number of erosions that
    disconnects the part is used, with (a) the 3 x 3 x 3 voxel box that is the default of fslmaths, or (b) a 3D cross of
    face neighbours. (2) The imagery trials. (a) the unreinforced CS+ and the CS- regressors, averaged, as the others are
    "not used in higher-level analyses"; no other reading is supported. Readings F1 to F3 also apply. The rule of Method F
    decides when they differ.
- id: visual-cortex-visual-phase
  statement: The visual cortex region found in the habituation runs is active above baseline during imagery trials of the
    visual phase's acquisition runs.
  source: Results, Visual cortex ROI analysis on imagery trials during acquisition; Figure 8, bottom right
  quote: and the visual acquisition runs, t(30) = 2.47, P = 0.019
  statistics:
  - {test: one-sample t-test against baseline, statistic: "t(30) = 2.47", p: 0.019, n: 31 participants}
  depends_on:
  - habituation-imagery-conjunction
  criterion: Judged as visual-cortex-imagery-phase, for the imagine CS+ and imagine CS- trials of the visual phase's
    acquisition runs. None of these trials was reinforced, and the first and last CS- trials that are set aside are view
    trials (F4), so all imagery trials are used.
E
python tools/claims_check.py claims/burleigh-2023.yaml paper/10.1093-scan-nsac063.txt; echo ---; python tools/claims_check.py claims/burleigh-2023.yaml paper/10.1093-scan-nsac063.txt $TMPDIR/supp.txt
grep -nE '—|–|rather' -i claims/burleigh-2023.yaml; git status --short | head
python3 - <<'E'
import yaml
d=yaml.safe_load(open('claims/burleigh-2023.yaml'))['claims']
print(len(d),*[(k,sum(k in c for c in d)) for k in('quote','inferred','statistics','criterion','expected')],sum(c.get('data')=='with_inputs' for c in d),sum(len(c.get('statistics',[])) for c in d))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
p='claims/burleigh-2023.yaml'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('''# Claims for Burleigh & Greening, "Fear''','''# Claims for burleigh-2023, "Fear''')
r('''# one was supplied, and it holds every supplementary section the text cites.
''','''# one was supplied, and it holds every supplementary section the text cites. Every quote is from the
# article. The p-values of the order, vividness, full-sample and "other pairs" claims are from the
# supplement, mostly from tables that are images, so the checker cannot find them in the text; they
# were read from the images.
''')
r('''(a) is the main reading.
#
# METHOD S''','''(a) is the main reading.
#       Where a claim says "Readings R1", both are run. The outcome is the one both give; where they
#       differ, or the four cannot be identified, (a) decides if it can be run and (b) if not, and the
#       outcome is marked as resting on an assumption. Means may match under either reading.
#
# METHOD S''')
open(p,'w').write(s)
E
python tools/claims_check.py claims/burleigh-2023.yaml paper/10.1093-scan-nsac063.txt $TMPDIR/supp.txt | grep -v VALUE; head -20 claims/burleigh-2023.yaml; git status --short claims
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/burleigh-2023.yaml` with 55 claims. It is valid against the schema, and all 53 quotes match the article word for word.

**Text read**
- I read the PubMed Central version of the article (PMC10036874) in full, including Methods and Tables 1 to 3.
- I also read the supplement (`scan-22-022-File013.docx`) in full, including its image tables.
- The paper links no analysis code. I did not open the dataset.

**Counts**

| Item | Claims |
|---|---|
| Quote | 53 |
| Inferred from a table row | 2 |
| Statistics (80 tests) | 47 |
| Criterion | 55 |
| Expected values | 11 |

The checker flags 22 p-values against the article alone, and 16 once the supplement's text is added. Those 16 are only in supplement tables stored as images, and I read them there.

**Details the paper leaves open, with the readings named**
- **Excluded participants:** the four left out of the ratings and skin conductance (SCR) analyses are not identified. The ratings can use the 27 or all 31; SCR uses the 27.
- **SCR:**
  - Onset is the stimulus or the auditory cue.
  - The first and last CS- trials of a run are dropped or kept.
  - The square root is taken per trial or per mean.
  - No filter is named, so the main reading uses none.
- **Imaging model:**
  - Events last 4 s or are brief. The supplement's 6.5 s epoch does not fit the run length, while 4 s does.
  - Motion regressors and temporal derivatives are left out or included.
- **Cross-classification:**
  - Trials are modelled together in one model per run, or one model per trial.
  - "Normalized" has three readings.
  - The signal that ranks amygdala voxels has two readings.
  - The classifier's kernel and cost use the PyMVPA default.
- **Visual cortex region:** the erosion kernel has two readings.
- **Visual against imagery acquisition:** the search volume is not stated. I read it as whole brain and show the region test as a variant.
- **Bayesian test:** it is not named. The printed values closely fit the default paired test with a 0.707 prior scale.

**Missing from the paper**
- **Right anterior insula mask:** it comes from Greening et al. (2022), and the paper does not say where to get it. Nine claims need it and are marked `with_inputs`.
- **Mean classification accuracies:** they appear only in Figure 7, which was not supplied, so those claims rest on the p-values.
- **Second supplementary file:** the article mentions two and one was supplied. It holds every section the text cites.

**Inconsistencies in the paper**
- The text says no other effect on fear was significant, but Table S3 shows a main effect of percept (p = .005).
- Two effect sizes do not follow from their t values.
- The supplement and main text disagree on some CS- comparisons. I followed the main text.
- These and a few smaller slips are recorded in the file and not judged.

## End of run

30 turns, 5 minutes, $1.83 at API prices, result: success.
