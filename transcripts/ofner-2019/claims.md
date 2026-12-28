# ofner-2019 · claims · run 52024448283

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; ls tools; wc paper/*.txt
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
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; ls tools; wc paper/*.txt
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
 "file_path": "paper/10.1038-s41598-019-43594-9.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat schemas/claims.schema.json; grep -rl "2222268" --include=*.yaml --include=*.yml --include=*.json --include=*.md . | head
```

```
total 832
drwxr-xr-x  2 runner runner   4096 Dec 26 23:40 .
drwxr-xr-x 20 runner runner   4096 Dec 26 23:40 ..
-rw-r--r--  1 runner runner 777814 Dec 26 23:40 10.1038-s41598-019-43594-9.supp-41598_2019_43594_MOESM1_ESM.pdf
-rw-r--r--  1 runner runner  63776 Dec 26 23:40 10.1038-s41598-019-43594-9.txt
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
[... 343 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/ofner-2019.yaml papers/match/zenodo-2222268.yaml; grep -n -A12 "ofner\|43594" papers/manifest.yaml | head -40; grep -o '.\{200\}2222268.\{2500\}' targets/zenodo.json | head -c 4000 || grep -n -B5 -A40 2222268 targets/zenodo.json | head -80; which pdftotext pdftoppm; python -c "import fitz" ; head -60 claims/schwarz-2020.yaml; grep -il "eeg" claims/*.yaml | head -20
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41598-019-43594-9
title: Attempted Arm and Hand Movements can be Decoded from Low-Frequency EEG from Persons with Spinal
  Cord Injury
datasets:
- archive: zenodo
  id: '2222268'
  relation: primary
# Whether each paper Zenodo:2222268 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: zenodo
  id: '2222268'
date: '2026-12-26'
papers:
- doi: 10.1038/s41598-019-43594-9
  relation: isSupplementTo
  checks:
    text: true
[... 44 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS -m 60 https://zenodo.org/api/records/2222268 | python3 -I -c "import json,sys; d=json.load(sys.stdin); print(d['metadata']['title'], d['metadata'].get('publication_date'), d.get('conceptdoi')); print(d['metadata']['description'])"
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-019-43594-9.supp-41598_2019_43594_MOESM1_ESM.pdf"
}
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -70 claims/hristova-2025.yaml; mkdir -p $TMPDIR/figs; cd $TMPDIR/figs; for i in 2 3 4 5; do curl -sSL -m 60 -o f$i.png "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41598-019-43594-9/MediaObjects/41598_2019_43594_Fig${i}_HTML.png"; done; file *; pwd
```

Result: the fetched text is not kept.

**Agent**

The full text, Methods and supplement are here. The main paper's PDF isn't, so I'm trying the publisher's copies of the figures to read the confusion matrices and topoplots.

**Agent calls Bash**

```bash
cd $TMPDIR/figs; head -c 300 f2.png; echo; for i in 1 2 3 4 5 6; do curl -sSL -m 60 -A "Mozilla/5.0" -o g$i.jpg "https://media.springernature.com/full/springer-static/image/art%3A10.1038%2Fs41598-019-43594-9/MediaObjects/41598_2019_43594_Fig${i}_HTML.jpg"; done; curl -sSL -m 60 -A "Mozilla/5.0" https://www.nature.com/articles/s41598-019-43594-9 -o art.html; grep -o '[^"]*MediaObjects[^"]*' art.html | sort -u | head -20; curl -sSL -m 60 -o epmc.zip "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6509331/supplementaryFiles?includeInlineImage=true"; file *
```

Result: the fetched text is not kept.

**Agent**

Springer's site serves a block page to automated clients, so I'll leave it alone. Europe PMC's open-access package did download.

**Agent calls Bash**

```bash
cd $TMPDIR/figs && mkdir -p epmc && python3 -I -c "
import zipfile
z=zipfile.ZipFile('epmc.zip')
for i in z.infolist(): print(i.filename,i.file_size)
z.extractall('epmc')"; ls -la epmc
```

```
41598_2019_43594_Fig2_HTML.gif 7994
41598_2019_43594_Fig3_HTML.jpg 71725
41598_2019_43594_Fig4_HTML.gif 7268
41598_2019_43594_Fig2_HTML.jpg 96275
41598_2019_43594_Fig1_HTML.gif 6245
41598_2019_43594_Fig1_HTML.jpg 54995
41598_2019_43594_Fig3_HTML.gif 7136
41598_2019_43594_Fig4_HTML.jpg 62482
41598_2019_43594_Fig6_HTML.jpg 45168
41598_2019_43594_Fig5_HTML.jpg 79541
41598_2019_43594_MOESM1_ESM.pdf 777814
41598_2019_43594_Fig5_HTML.gif 7118
41598_2019_43594_Fig6_HTML.gif 9261
total 1236
drwxr-xr-x 2 runner runner   4096 Dec 26 23:41 .
drwxr-xr-x 3 runner runner   4096 Dec 26 23:41 ..
-rw-r--r-- 1 runner runner   6245 Dec 26 23:41 41598_2019_43594_Fig1_HTML.gif
-rw-r--r-- 1 runner runner  54995 Dec 26 23:41 41598_2019_43594_Fig1_HTML.jpg
-rw-r--r-- 1 runner runner   7994 Dec 26 23:41 41598_2019_43594_Fig2_HTML.gif
-rw-r--r-- 1 runner runner  96275 Dec 26 23:41 41598_2019_43594_Fig2_HTML.jpg
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/epmc/41598_2019_43594_Fig2_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/epmc/41598_2019_43594_Fig3_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/epmc/41598_2019_43594_Fig4_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/epmc/41598_2019_43594_Fig5_HTML.jpg"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/figs/epmc/41598_2019_43594_Fig6_HTML.jpg"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd $TMPDIR && curl -sS -m 60 https://www.ebi.ac.uk/europepmc/webservices/rest/PMC6509331/fullTextXML -o x.xml; python3 -I - <<'E'
import re,os,math
x=open(os.environ['TMPDIR']+'/x.xml').read()
for n in [31,32,37,38,39,40,82,85,86,87,89,90]:
    m=re.search(r'<ref id="CR%d">(.*?)</ref>'%n,x,re.S)
    print(n,re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',m.group(1)))[:260] if m else None)
print(re.findall(r'(?i)(github\S*|gitlab\S*|code avail\S*)',x)[:5])
from statistics import NormalDist
N=NormalDist()
for name,p,n in [('5cl',.2,3600),('3cl',1/3,1080)]:
  for k in (48,80,81):
    for side in (1,2):
      z=N.inv_cdf(1-.05/side/k); nt=n+z*z; pt=(p*n+z*z/2)/nt
      print(name,k,side,round(100*(pt+z*math.sqrt(pt*(1-pt)/nt)),2))
t=2.262
T={'pronation':(8.01,2.97,.44,.14,-5.48,2.38,1.10,.09),'supination':(8.44,3.79,.49,.13,-6.05,2.15,1.05,.11),'hand open':(8.17,3.36,.51,.11,-5.33,2.41,1.35,.59),'palmar grasp':(6.56,3.34,.53,.08,-4.45,2.02,1.41,.41),'lateral grasp':(6.68,2.86,.56,.08,-3.68,2.19,1.27,.21)}
for k,v in T.items(): print(k,[ (v[i],round(t*v[i+1]/10**.5,2)) for i in (0,2,4,6)])
E
cd - >/dev/null; python -c "import yaml,jsonschema"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import re,os
x=open('/tmp/claude-1001/x.xml').read()
print(len(x)); refs=re.findall(r'<ref id="([^"]+)">(.*?)</ref>',x,re.S)
print(len(refs))
for i in [31,32,37,38,39,40,82,85,86,87,89,90]:
    if i<=len(refs): print(i,refs[i-1][0],re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',refs[i-1][1]))[:260])
E
```

```
150
0
```

**Agent calls Bash**

```bash
cat $TMPDIR/x.xml; echo; curl -sSL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/MED/31076592/references?format=json&pageSize=100" | head -c 300; echo; curl -sSL -m 60 "https://api.crossref.org/works/10.1038/s41598-019-43594-9" | python3 -I -c "
import json,sys
r=json.load(sys.stdin)['message']['reference']
for i in [31,32,37,38,39,40,82,85,86,87,89,90]:
    d=r[i-1]; print(i,d.get('key'),d.get('author'),d.get('year'),d.get('article-title') or d.get('volume-title') or d.get('unstructured'),d.get('DOI'))"
```

Result: the fetched text is not kept.

**Agent**

Nothing in the paper links to analysis code, so the criteria rest on the text, figures and supplement. Writing the claims file now.

**Agent calls Bash**

```bash
cat > claims/ofner-2019.yaml <<'EOF'
# Claims for Ofner, Schwarz, Pereira, Wyss, Wildburger & Mueller-Putz (2019), Scientific Reports,
# doi:10.1038/s41598-019-43594-9, on Zenodo:2222268.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
# protocol as stated in docs/protocol.md. The data and the files of the dataset were not looked at;
# only its title and description on Zenodo, which repeat the paper's title and abstract, were read.
#
# Text read: the version of record, full text with Methods, as served by Europe PMC (PMC6509331),
# and the Supplementary Information (Supplementary Figures 1 and 2, Supplementary Tables 1 to 3; text
# and PDF). No PDF of the main paper was supplied. Figures 2 to 6 were read from the images in the
# open-access package of Europe PMC; numbers read from a figure are marked as such.
# Code: the paper links to no analysis code. It names Matlab R2017a, BioSig 3.3.0 and EEGLAB 14.1.1b.
#
# Data the paper used
# - Offline study: 10 participants with cervical spinal cord injury (P01 to P10), one tested hand each
#   (left for P07, right for the others; Table 1). Cue-based trials of 5 s: fixation cross and beep at 0 s,
#   class cue from 2 s to 5 s, break of 1 to 3 s. Five classes: pronation, supination, palmar grasp,
#   lateral grasp, hand open. 9 runs of 40 trials, 72 trials per class, 360 per participant.
# - Online proof of concept: P09, two sessions on different days. Training paradigm: 5 movement runs of
#   30 trials (75 hand open, 75 palmar grasp, time-locked to a go cue) and 4 rest runs of one 70 s rest
#   trial. Test paradigm: 6 runs in session 1 and 5 in session 2, each with 4 movement trials and 1 rest
#   trial of 60 s after a 5 s class cue; button presses mark the reported movement attempts.
# - Signals: 61 EEG and 3 EOG electrodes, reference left earlobe, ground AFF2h, 256 Hz, band-pass 0.01 to
#   100 Hz, 50 Hz notch.
#
# Time axes: Figures 2 and 3 are drawn with 0 s at the class cue. Table 2 and Supplementary Table 2 give
# latencies from the trial start, 2 s earlier (1.1 s after the cue is 3.1 s after the trial start).
#
# SHARED METHODS, named in the criteria below. Everything is from the paper unless marked OPEN.
#
# PREPROCESSING (Methods, Preprocessing). (1) Channels with perceptible noise removed by eye, and AFz
#   always. (2) 0.3 to 70 Hz zero-phase 4th order Butterworth; PCA keeping 99% of the variance; extended
#   infomax ICA (EEGLAB) computed on samples below 10.4 times the channel's median absolute deviation;
#   components with muscle or eye artefacts removed. (3) On that signal, trials marked for rejection with
#   values beyond -100 or 100 uV, abnormal joint probability or abnormal kurtosis, both at 5 standard
#   deviations. (4) The same components removed from the original (0.01 to 100 Hz) signal, then a
#   zero-phase 4th order Butterworth band-pass from 0.3 to 3 Hz; marked trials left out.
#   OPEN, may change an outcome: which channels and components were removed. The paper chose them by eye and
#   lists none. Readings: (P-a) the authors' own lists or marks, when the deposit gives them; (P-b) channels
#   and components chosen by inspection under the paper's stated categories (perceptible noise; muscle and
#   eye artefacts), each choice listed; (P-c) only AFz removed and no component removed, steps 3 and 4
#   otherwise as written, to show how far a result rests on the choice. P-a is the paper's method when it is
#   available, P-b otherwise; P-c is a variant and does not decide.
#   OPEN, standard choice: whether the joint probability and kurtosis limits apply per channel or over all
#   channels in EEGLAB; both limits are set to 5.
#
# CLASSIFICATION (Methods, Classification; Results, Classification accuracies). Preprocessed signals
#   re-referenced to the common average of the channels kept; multiclass shrinkage LDA on the samples of
#   all kept channels, spaced 200 ms over a feature extraction window of 1.4 s (8 samples per channel,
#   Supplementary Table 3); the window moved in steps of 1/16 s; accuracy placed at the window's centre;
#   trial-based 10 x 10-fold cross-validation, one classifier per participant and time point. The grand
#   average is the mean over participants. Figure 2a shows -2 s to 3 s around the class cue. Confidence
#   intervals are from a t-distribution over participants.
#   OPEN, may change a number: how the shrinkage parameter is set. The paper only cites Peck & Van Ness 1982
#   and Blankertz et al. 2011 (its references 86 and 87). Readings: (C-a) the analytic estimate described by
#   Blankertz et al. 2011; (C-b) a value chosen by cross-validation inside the training folds.
#   OPEN, standard choice: whether folds are stratified by class (stratified), the random seed, and the
#   sample nearest to each 200 ms or 1/16 s step at 256 Hz.
#
# SIGNIFICANCE LEVEL (Results, Classification accuracies, paragraph 1). Adjusted Wald interval around the
#   chance level, alpha 0.05, Bonferroni corrected for the length of the analysed time interval. The paper
#   prints 22.3% (5 classes) and 38.1% (3 classes); criteria use the printed values. OPEN: the number of
#   time points, the trials counted and the sidedness; since the printed values are used, this decides
#   nothing.
#
# CZ POTENTIALS (Results, MRCPs, paragraph 1). Preprocessed signals, 0.3 to 3 Hz, zero phase, monopolar
#   (left earlobe) reference, averaged over trials per participant and class; 95% confidence intervals from
#   a t-distribution over participants. When Cz was removed as noisy in a participant, the paper does not
#   say what was done; that participant's Cz is interpolated as the Methods do for the topoplots
#   (biharmonic spline), and the result without the participant is a variant.
#
# DIFFERENCE TOPOPLOTS (Methods, Difference topoplots). Removed channels interpolated by biharmonic spline;
#   per participant, trial-averaged potentials per class, their differences for all pairs of classes,
#   absolute values, mean over pairs, then means over non-overlapping segments from the class cue on. The
#   Methods print segments of "250 s" from 0 s to 3 s; Figure 2c has maps every 0.25 s, so 250 ms is meant.
#   The figures show the maps from 0 s to 2 s. Averaged over participants.
#   OPEN, may change an outcome: (T-a) the reference, monopolar as for the Cz potentials or common average as
#   for the classification; (T-b) whether a map's time label is the start or the centre of its segment.
#
# PERMUTATION TEST (Methods, Difference topoplots, paragraph 2). Class labels are shuffled once per
#   participant and shuffled difference topoplots computed; the statistic is the difference between the
#   unshuffled and shuffled maps, one-tailed, alpha 0.05, corrected with the maximum over channels and time
#   points. OPEN, may change an outcome: how the permutation distribution is formed from one shuffle per
#   participant. Readings: (S-a) the unshuffled and shuffled maps are exchanged within participants (all
#   2^n exchanges) and the statistic is the mean difference over participants; (S-b) the same exchanges with
#   a paired t statistic. The time points are the segments from 0 s to 3 s.
#
# ONLINE CLASSIFIER (Methods, Online classifier and detection thresholds). As above but with a causal
#   band-pass filter and feature window (the 1.4 s that end at the time point) and no ICA.
#   Classes for the choice of t_train: hand open, palmar grasp and rest, the 70 s rest trials cut into 150
#   epochs. OPEN: the order of the causal filter (4th order Butterworth 0.3 to 3 Hz, run forward only, since
#   the section says "in a manner similar"), and the placing of the 150 rest epochs. Readings for the
#   latter: (R-a) equal, non-overlapping cuts of the four 70 s trials (about 1.87 s each); (R-b)
#   overlapping epochs of the length of a movement epoch, evenly spaced. Rest features end at the end of
#   each epoch.
#
# When readings of an open method differ in outcome, docs/protocol.md applies: the outcome is the one they
# all give; otherwise the author adopts the reading the paper best supports and marks the assumption.
#
# Tolerances: the paper's 95% confidence interval where it prints one (accuracies at the grand average
# peak); for Table 3, the 95% t interval of a mean over 10 participants made from the printed standard
# deviation (2.262 x SD / sqrt(10)), the interval the paper itself uses for its potentials; 10% of the
# value elsewhere. Latencies of classification peaks are written from the trial start, as Table 2 and
# Supplementary Table 2 print them, with 10% of that value.
schema_version: 2
paper: doi:10.1038/s41598-019-43594-9
claims:
- id: fig2a-five-class-accuracy
  statement: Five attempted or executed arm and hand movements of the same limb can be classified from
    low-frequency EEG in persons with cervical spinal cord injury. The grand average accuracy peaks at
    45.3%, 1.1 s after the class cue, above the significance level of 22.3% (chance 20%).
  source: Results, Classification accuracies, paragraph 1; Figure 2a
  quote: This yielded a grand average accuracy, which peaked with 45.3% at 1.1 s after class cue
    presentation. The confidence interval at this peak was [40.3%, 50.3%] ... The chance level for 5 classes
    is 20% and the significance level for the grand average was determined as 22.3%
  statistics:
  - about: grand average accuracy at its peak
    test: confidence interval from a t-distribution over participants
    ci:
      level: 0.95
      low: 40.3
      high: 50.3
      unit: '%'
    n: 10 participants
  - about: grand average accuracy against chance (significance level 22.3%)
    test: adjusted Wald interval
    p: 0.05
    p_relation: <
    corrected: Bonferroni, for the length of the analysed time interval
    n: 10 participants
  expected:
  - quantity: peak of the grand average accuracy, 5 classes, 1.4 s window
    value: 45.3
    tolerance: 5.0
    unit: '%'
  - quantity: latency of that peak from the trial start (3.1 s, which is 1.1 s after the class cue)
    value: 3.1
    tolerance: 0.31
    unit: s
  criterion: PREPROCESSING and CLASSIFICATION (header) on all 10 participants and 5 classes. The peak is the
    maximum over time of the accuracy averaged over participants (Figure 2a). Reproduced when the
    peak accuracy and its latency are within tolerance and the peak is above 22.3%. Partially
    reproduced when the peak is above 22.3% but the accuracy or the latency is outside tolerance.
    The confidence interval at the peak is reported.
- id: table2-individual-peaks
  statement: The peak accuracies of the individual participants lie between 35.1% and 58.2%, at latencies
    of 2.2 s to 3.3 s after the trial start.
  source: Results, Classification accuracies, paragraph 1; Table 2
  quote: Additionally, the peak accuracies for individual participants with their corresponding latencies
    are shown in Table 2
  expected:
  - {quantity: peak accuracy P01, value: 35.1, tolerance: 3.51, unit: '%'}
  - {quantity: peak accuracy P02, value: 47.7, tolerance: 4.77, unit: '%'}
  - {quantity: peak accuracy P03, value: 50.2, tolerance: 5.02, unit: '%'}
  - {quantity: peak accuracy P04, value: 52.8, tolerance: 5.28, unit: '%'}
  - {quantity: peak accuracy P05, value: 52.7, tolerance: 5.27, unit: '%'}
  - {quantity: peak accuracy P06, value: 58.2, tolerance: 5.82, unit: '%'}
  - {quantity: peak accuracy P07, value: 40.4, tolerance: 4.04, unit: '%'}
  - {quantity: peak accuracy P08, value: 47.7, tolerance: 4.77, unit: '%'}
  - {quantity: peak accuracy P09, value: 44.2, tolerance: 4.42, unit: '%'}
  - {quantity: peak accuracy P10, value: 42.1, tolerance: 4.21, unit: '%'}
  - {quantity: peak latency P01 from the trial start, value: 2.4, tolerance: 0.24, unit: s}
  - {quantity: peak latency P02 from the trial start, value: 3.3, tolerance: 0.33, unit: s}
  - {quantity: peak latency P03 from the trial start, value: 3.1, tolerance: 0.31, unit: s}
  - {quantity: peak latency P04 from the trial start, value: 3.1, tolerance: 0.31, unit: s}
  - {quantity: peak latency P05 from the trial start, value: 3.0, tolerance: 0.3, unit: s}
  - {quantity: peak latency P06 from the trial start, value: 2.8, tolerance: 0.28, unit: s}
  - {quantity: peak latency P07 from the trial start, value: 3.1, tolerance: 0.31, unit: s}
  - {quantity: peak latency P08 from the trial start, value: 2.2, tolerance: 0.22, unit: s}
  - {quantity: peak latency P09 from the trial start, value: 3.1, tolerance: 0.31, unit: s}
  - {quantity: peak latency P10 from the trial start, value: 2.9, tolerance: 0.29, unit: s}
  criterion: PREPROCESSING and CLASSIFICATION (header) with the 1.4 s window; each participant's
    value is the maximum over time of that participant's own accuracy trace, and its time (Table 2).
    Reproduced when all ten accuracies and all ten latencies are within tolerance. Partially
    reproduced when at least five accuracies are. The counts for each are reported. The grading by
    count is the reader's, as the paper gives no spread for a single participant.
- id: fig2b-confusion-common-joints
  statement: All five classes can be told apart (recall 42% to 47% at the grand average peak), and classes
    that involve common joints are confused more often than classes that involve separate joints.
  source: Results, Classification accuracies, paragraph 1; Figure 2b
  quote: The confusion matrix in Fig. 2b , calculated at the peak of the grand average accuracy, shows that
    all classes are discriminable but classes involving common joints are more prone to be misclassified
    than classes involving separate joints
  expected:
  - {quantity: recall pronation (Figure 2b), value: 47, tolerance: 4.7, unit: '%'}
  - {quantity: recall supination (Figure 2b), value: 42, tolerance: 4.2, unit: '%'}
  - {quantity: recall hand open (Figure 2b), value: 46, tolerance: 4.6, unit: '%'}
  - {quantity: recall palmar grasp (Figure 2b), value: 43, tolerance: 4.3, unit: '%'}
  - {quantity: recall lateral grasp (Figure 2b), value: 46, tolerance: 4.6, unit: '%'}
  depends_on:
  - fig2a-five-class-accuracy
  criterion: Confusion matrix of the cross-validated classifications at the time of the peak of the grand
    average accuracy, as percentages of all trials (Figure 2b). Common joints are taken from the
    movements, pronation with supination (forearm) and hand open, palmar grasp and lateral grasp
    with one another (hand); the Discussion gives pronation against supination and against hand open
    as its example. The paper reports no test. Reproduced when all five recalls are
    within tolerance and the mean of the 8 off-diagonal cells within these groups is larger than the
    mean of the 12 cells between them. Partially reproduced when the comparison of cells holds and
    every recall is above 20% but a recall is outside tolerance. The paper does not say whether the
    matrix pools trials or averages participants' matrices; both readings are computed.
- id: figs2d-window-length
  statement: The peak accuracy rises with the length of the feature extraction window, from 33% with a
    single sample to about 45%, and saturates with windows of about 1 s and longer.
  source: Results, Classification accuracies, paragraph 1; Figure 2d; Supplementary Table 2
  quote: One can see in Fig. 2d and Supplementary Table 2 that the classification accuracies start
    saturating with feature extraction windows above 1 s
  expected:
  - {quantity: grand average peak accuracy with window 0 s, value: 33, tolerance: 3.3, unit: '%'}
  - {quantity: grand average peak accuracy with window 0.2 s, value: 38, tolerance: 3.8, unit: '%'}
  - {quantity: grand average peak accuracy with window 0.4 s, value: 41.3, tolerance: 4.13, unit: '%'}
  - {quantity: grand average peak accuracy with window 0.6 s, value: 43.3, tolerance: 4.33, unit: '%'}
  - {quantity: grand average peak accuracy with window 0.8 s, value: 45.2, tolerance: 4.52, unit: '%'}
  - {quantity: grand average peak accuracy with window 1.0 s, value: 45.3, tolerance: 4.53, unit: '%'}
  - {quantity: grand average peak accuracy with window 1.2 s, value: 45.1, tolerance: 4.51, unit: '%'}
  - {quantity: grand average peak accuracy with window 1.4 s, value: 45.3, tolerance: 4.53, unit: '%'}
  criterion: PREPROCESSING and CLASSIFICATION (header) repeated for the 8 window lengths, samples 200 ms
    apart (1 to 8 per channel, Supplementary Table 3), and the peak over time of each grand
    average. The paper reports no test. Reproduced when all eight peaks are within tolerance and
    the gain from 0 s to 1.0 s is larger than the gain from 1.0 s to 1.4 s. Partially reproduced when the
    comparison of gains holds but a peak is outside tolerance. The peak latencies (2.9, 2.6, 2.6,
    2.8, 2.8, 2.8, 2.9 and 3.1 s from the trial start) are reported next to those found. The
    standard deviations of Supplementary Table 2 are not a target; the one printed for 1.4 s (1%)
    does not fit the confidence interval printed for the same peak, which implies about 7%.
- id: fig2a-accuracy-before-cue
  statement: With the zero-phase filter and the symmetric window, the accuracy is already above the
    significance level before the class cue appears, which the authors ascribe to these non-causal steps.
  source: Discussion, Movement classification, paragraph 6; Figure 2a
  quote: One can observe in the classification accuracy plots that the accuracy raises above significance
    level before the cue onset ... We ascribe that effect to the employed zero-phase band-pass filter and
    the symmetric feature extraction window which were non-causal
  depends_on:
  - fig2a-five-class-accuracy
  criterion: In the grand average trace of fig2a-five-class-accuracy, reproduced when the accuracy
    is above 22.3% at the last time step before the class cue and has been so without a break since a crossing
    before the cue. The time of that crossing is reported. The cause the authors give is their
    interpretation and is not judged; the paper shows no causal version of this analysis.
- id: accuracy-at-both-cz-peaks
  statement: The classification accuracy is significant at the latencies of both the early positive and
    the later negative peak on Cz, especially with a short feature extraction window.
  source: Discussion, Movement classification, paragraph 4; Figure 2d and 2e
  quote: we obtained significant classification accuracies at both peak latencies (especially with a short
    feature extraction window)
  depends_on:
  - figs2d-window-length
  - fig2e-cz-peaks
  criterion: Grand average accuracy (figs2d-window-length) at the latency of the positive and of the
    negative peak of the Cz potential averaged over participants and classes (fig2e-cz-peaks), for the
    shortest window (0 s, one sample) and for 1.4 s. Reproduced when the accuracy with the 0 s window is above
    22.3% at both latencies. The values for 1.4 s are reported. The words in brackets are read as
    pointing to the window for which the finding is cleanest, since a short window does not reach
    from one peak to the other; a comparison of window lengths is not judged.
- id: fig3a-subset-three-class-accuracy
  statement: In 5 participants without active hand movement, palmar grasp, lateral grasp and hand open can
    be classified from attempted movements, with a grand average peak of 53.0% at 1 s after the class cue
    (chance 33.3%, significance level 38.1%).
  source: Results, Classification accuracies, paragraph 2; Figure 3a
  quote: The grand average peak was 53.0% at 1 s after class cue presentation with a 95% confidence interval
    of [47.5%, 58.6%] (the chance level is 33.3% and significance level is 38.1%)
  statistics:
  - about: grand average accuracy at its peak
    test: confidence interval from a t-distribution over participants
    ci:
      level: 0.95
      low: 47.5
      high: 58.6
      unit: '%'
    n: 5 participants
  - about: grand average accuracy against chance (significance level 38.1%)
    test: adjusted Wald interval
    p: 0.05
    p_relation: <
    corrected: Bonferroni, for the length of the analysed time interval
    n: 5 participants
  expected:
  - quantity: peak of the grand average accuracy, 3 classes, subset
    value: 53.0
    tolerance: 5.55
    unit: '%'
  - quantity: latency of that peak from the trial start (1 s after the class cue)
    value: 3.0
    tolerance: 0.3
    unit: s
  criterion: PREPROCESSING and CLASSIFICATION (header) with the 1.4 s window on the three hand classes only.
    The subset is defined as 5 participants with a motor score of 0 or 1 for finger flexors and finger
    abductors, but Supplementary Table 1 gives six who meet this (P01, P03, P04, P05, P09, P10), and the
    paper does not name the five. The readings are the six ways of leaving one of them
    out. For each reading, reproduced when the peak and its latency are within tolerance and the peak
    is above 38.1%; partially reproduced when only the last holds. The outcome is the one all six readings
    give. When they differ, the paper supports no reading over another, and the table of all six is
    shown. All six participants together are a variant.
- id: fig3b-subset-confusion
  statement: In the subset without active hand movement, all three hand classes can be told apart, with
    recalls of 55% (hand open), 52% (palmar grasp) and 52% (lateral grasp).
  source: Results, Classification accuracies, paragraph 2; Figure 3b
  quote: The confusion matrix in Fig. 3b indicates that all classes can be discriminated
  expected:
  - {quantity: recall hand open (Figure 3b), value: 55, tolerance: 5.5, unit: '%'}
  - {quantity: recall palmar grasp (Figure 3b), value: 52, tolerance: 5.2, unit: '%'}
  - {quantity: recall lateral grasp (Figure 3b), value: 52, tolerance: 5.2, unit: '%'}
  depends_on:
  - fig3a-subset-three-class-accuracy
  criterion: Confusion matrix at the time of the peak of the subset's grand average accuracy (Figure 3
    legend), for each reading of the subset in fig3a-subset-three-class-accuracy, pooled over trials
    and averaged over participants. Reproduced when the three recalls are within tolerance. Partially
    reproduced when all are above the chance level of 33.3% but one is outside tolerance.
- id: fig2e-cz-peaks
  statement: The trial-averaged potential on Cz has a positive peak about 500 ms after the class cue,
    followed by a negative peak around 1 s after the cue, which the authors relate to the movement attempt.
  source: Results, MRCPs, paragraph 1; Figure 2e
  quote: 500 ms after the presentation of the class cue, a positive peak developed corresponding to the
    cognitive processing of the cue. This positive peak is then followed by a negative peak around 1 s after
    cue presentation which we attribute to the movement attempt and related to MRCPs
  expected:
  - {quantity: latency of the positive peak from the class cue, value: 0.5, tolerance: 0.05, unit: s}
  - {quantity: latency of the negative peak from the class cue, value: 1.0, tolerance: 0.25, unit: s}
  criterion: CZ POTENTIALS (header), averaged over participants, per class as in Figure 2e and over
    the classes. The peaks are the largest value from the class cue to the end of the trial (0 to 3 s)
    and the smallest value after it. Reproduced when the average over classes has its positive peak and
    then its negative peak within tolerance, and at both the 95% confidence interval over
    participants excludes 0. Partially reproduced when the order and the signs hold but a latency is
    outside tolerance. The tolerance of the negative peak is wider than 10% because the
    paper says "around 1 s" and its own class means run from 1.05 to 1.41 s (Table 3, mean 1.24 s). The
    attribution to movement is interpretation and is not judged.
- id: table3-peak-values
  statement: The positive and negative peaks on Cz differ in mean amplitude and latency between classes, with
    the largest amplitudes for supination (8.44 and -6.05 uV) and smaller ones for the two grasps.
  source: Results, MRCPs, paragraph 2; Table 3
  quote: Descriptive statistics can be found in Table 3 which indicates differences of the peaks in the
    amplitudes and time latencies with respect to the movement classes
  expected:
  - {quantity: positive peak amplitude pronation, value: 8.01, tolerance: 2.12, unit: uV}
  - {quantity: positive peak amplitude supination, value: 8.44, tolerance: 2.71, unit: uV}
  - {quantity: positive peak amplitude hand open, value: 8.17, tolerance: 2.4, unit: uV}
  - {quantity: positive peak amplitude palmar grasp, value: 6.56, tolerance: 2.39, unit: uV}
  - {quantity: positive peak amplitude lateral grasp, value: 6.68, tolerance: 2.05, unit: uV}
  - {quantity: positive peak latency pronation, value: 0.44, tolerance: 0.1, unit: s}
  - {quantity: positive peak latency supination, value: 0.49, tolerance: 0.09, unit: s}
  - {quantity: positive peak latency hand open, value: 0.51, tolerance: 0.08, unit: s}
  - {quantity: positive peak latency palmar grasp, value: 0.53, tolerance: 0.06, unit: s}
  - {quantity: positive peak latency lateral grasp, value: 0.56, tolerance: 0.06, unit: s}
  - {quantity: negative peak amplitude pronation, value: -5.48, tolerance: 1.7, unit: uV}
  - {quantity: negative peak amplitude supination, value: -6.05, tolerance: 1.54, unit: uV}
  - {quantity: negative peak amplitude hand open, value: -5.33, tolerance: 1.72, unit: uV}
  - {quantity: negative peak amplitude palmar grasp, value: -4.45, tolerance: 1.44, unit: uV}
  - {quantity: negative peak amplitude lateral grasp, value: -3.68, tolerance: 1.57, unit: uV}
  - {quantity: negative peak latency pronation, value: 1.1, tolerance: 0.06, unit: s}
  - {quantity: negative peak latency supination, value: 1.05, tolerance: 0.08, unit: s}
  - {quantity: negative peak latency hand open, value: 1.35, tolerance: 0.42, unit: s}
  - {quantity: negative peak latency palmar grasp, value: 1.41, tolerance: 0.29, unit: s}
  - {quantity: negative peak latency lateral grasp, value: 1.27, tolerance: 0.15, unit: s}
  criterion: CZ POTENTIALS (header). For each participant and class, the amplitude and latency of the
    two peaks of the trial average, then mean and standard deviation over participants. The paper does not say in
    which time range the peaks were sought. Readings, from its words "early positive and later negative"
    and the trial's end 3 s after the cue, are (a) the maximum and the minimum over 0 to 3 s, each on its own,
    and (b) the maximum over 0 to 3 s and the minimum between it and 3 s. For each reading, reproduced when all 20
    means are within tolerance and partially reproduced when at least 10 are (a grading by count that is
    the reader's). The outcome is the one both readings give.
- id: friedman-peak-amplitude
  statement: The movement class has a significant effect on the amplitude of both the positive and the
    negative peak on Cz.
  source: Results, MRCPs, paragraph 2
  quote: a nonparametric Friedmann test (α = 0.05) found a statistically significant effect of the class on
    the amplitude of the positive and negative peak ([ χ 2 (4) = 16.3, p = 0.0026], [ χ 2 (4) = 20.3, p =
    0.0004])
  statistics:
  - about: amplitude of the positive peak
    test: Friedman test
    statistic: chi2(4) = 16.3
    p: 0.0026
  - about: amplitude of the negative peak
    test: Friedman test
    statistic: chi2(4) = 20.3
    p: 0.0004
  depends_on:
  - table3-peak-values
  criterion: Friedman test of the peak amplitudes of table3-peak-values, participants as blocks and the
    five classes as treatments (4 degrees of freedom, as printed), alpha 0.05, one test per peak, under
    both readings of the time range given there. Reproduced when both peaks have p < 0.05 and
    partially reproduced when one has. The paper applies no correction over the four tests. The outcome is
    the one both readings give.
- id: friedman-peak-latency
  statement: The movement class has a significant effect on the latency of both the positive and the
    negative peak on Cz.
  source: Results, MRCPs, paragraph 2
  quote: as well as on the latency of the positive and negative peak ([ χ 2 (4) = 22.1, p = 0.0002], [ χ 2
    (4) = 12.2, p = 0.0158])
  statistics:
  - about: latency of the positive peak
    test: Friedman test
    statistic: chi2(4) = 22.1
    p: 0.0002
  - about: latency of the negative peak
    test: Friedman test
    statistic: chi2(4) = 12.2
    p: 0.0158
  depends_on:
  - table3-peak-values
  criterion: As friedman-peak-amplitude, on the peak latencies of table3-peak-values. Reproduced when
    both peaks have p < 0.05 and partially reproduced when one has, under both readings of the time range.
- id: fig3d-subset-cz-similar
  statement: The averaged Cz potentials of the 5 participants without active hand movement have
    qualitatively similar features, a positive peak followed by a negative peak.
  source: Results, MRCPs, paragraph 1; Discussion, Movement classification, paragraph 7; Figure 3d
  quote: Also the averaged potentials of the 5 participant subset (i.e. without active hand movement) have
    qualitatively similar features
  depends_on:
  - fig2e-cz-peaks
  criterion: CZ POTENTIALS (header) for hand open, palmar grasp and lateral grasp, averaged over the subset,
    for the six readings of the subset in fig3a-subset-three-class-accuracy. The features are those
    the Discussion names, a positive peak followed by a negative peak. Reproduced when, for each of
    the three classes, the largest value over 0 to 3 s after the cue is positive, comes before 1 s, and is followed
    by a minimum that is negative and comes before 2 s. The limits of 1 s and 2 s are read from Figures 2e and
    3d, where the positive peaks end before 1 s and the negative ones before 2 s. The outcome is the one all
    six readings give.
- id: fig2c-difference-topoplots-central
  statement: The differences between the movement classes are largest over the central motor cortex around
    1 s after the class cue, with statistically significant differences on central electrodes.
  source: Results, Difference topoplots, paragraph 1; Figure 2c
  quote: For both sets, the difference topoplot sequences indicate differences on the central motor cortex,
    which peak around second 1 ... Statistically significant differences at time points and electrodes are
    marked (α = 0.05, one-tailed nonparametric permutation test)
  statistics:
  - about: difference topoplots against shuffled class labels, electrodes and time points marked in Figure 2c
    test: one-tailed nonparametric permutation test
    p: 0.05
    p_relation: <
    corrected: maximum statistic over channels and time points
    n: 10 participants
  criterion: DIFFERENCE TOPOPLOTS and PERMUTATION TEST (header) on all participants and 5 classes. Central
    electrodes are those with 10-5 names beginning FC, C or CP (the reader's rule for "central motor
    cortex"; the paper names no electrodes). In Figure 2c the marked electrodes are in the maps at 0.75, 1 and
    1.25 s. Reproduced when the largest value over electrodes and maps is on a central electrode in
    one of these three maps, and most electrodes with p < 0.05 are central and in these maps.
    Partially reproduced when the first holds but no electrode is significant. The outcome is the one the
    readings T-a, T-b, S-a and S-b give.
- id: fig2c-only-negative-peak-significant
  statement: Although both Cz peaks depend on the movement, only the time of the negative peak, not that of
    the positive peak, has significant differences in the difference topoplots.
  source: Discussion, Movement classification, paragraph 4; Figure 2c
  quote: Both peaks differ in their amplitude and latency depending on the movement, however only the
    negative peak around 3 s after cue leads to significant differences in the difference topoplots
  depends_on:
  - fig2c-difference-topoplots-central
  - fig2e-cz-peaks
  criterion: The printed "3 s after cue" is read as 3 s after the trial start, which is 1 s after the cue, in
    line with Results, MRCPs, paragraph 1. With the PERMUTATION TEST of
    fig2c-difference-topoplots-central, reproduced when the 250 ms segment that holds the negative peak
    of fig2e-cz-peaks has at least one significant electrode and the segment that holds the positive peak
    has none. Not reproduced when either fails. The second part is a claim of absence and is judged on the
    paper's test alone.
- id: fig2c-no-lateralization
  statement: The class differences show no apparent lateralization.
  source: Discussion, Movement classification, paragraph 4; Figure 2c
  quote: We found the EEG neural correlates of hand and arm movements differ in central brain areas. No
    apparent lateralization effect was observable
  depends_on:
  - fig2c-difference-topoplots-central
  criterion: A claim of absence for which the paper gives no test; it is a reading of the maps in Figure 2c,
    and the only test applied to them is the PERMUTATION TEST. It is therefore judged on the
    electrodes that test marks. Reproduced when significant electrodes lie on both sides of the
    midline, not reproduced when they lie on one side only, and not testable when none is significant. The
    numbers of significant left and right electrodes and the mean difference values over left and right
    central electrodes at the map of the maximum are reported. P07 was tested on the left hand (Table 1); the paper does not
    say that the maps were mirrored, so they are not, and a mirrored version is a variant.
- id: fig3c-subset-topoplots
  statement: In the subset without active hand movement the class differences are also found over central
    motor areas, peaking around 1 s, with an additional involvement of the occipital cortex around 1.5 s that
    is absent in the full group.
  source: Results, Difference topoplots, paragraph 1; Discussion, Movement classification, paragraph 7;
    Figure 3c
  quote: The subset difference topoplots furthermore show an involvement of the occipital cortex around 1.5 s
  depends_on:
  - fig2c-difference-topoplots-central
  - fig3a-subset-three-class-accuracy
  criterion: DIFFERENCE TOPOPLOTS (header) on the three hand classes for the six readings of the subset in
    fig3a-subset-three-class-accuracy. No marked electrode can be seen in Figure 3c, so the claim is judged on the
    maps; the PERMUTATION TEST is run and reported. The paper gives no measure of "involvement". The
    one fixed here is, in the map at 1.5 s, the mean value over the most posterior electrodes of
    the montage (names beginning O or PO; P when there are none) divided by the maximum of that map.
    Reproduced when this ratio is larger in the subset than in the full group with 5 classes
    (Figure 2c), as the Discussion says the effect vanished in the larger group, and the largest central
    value (FC, C, CP) of the subset lies in a map from 0.75 to 1.25 s. Partially reproduced when one of the two holds.
    The full group on the same three classes is a variant. The outcome is the one all readings give. The Methods name no
    occipital electrodes among those recorded (frontal, central, parietal and temporal areas).
- id: fig4c-training-cue-positivity-reduced
  statement: In the training paradigm with a predictable go cue, the positive peak before the negative peak
    on Cz is reduced, so that the potential is closer to a typical MRCP than in the offline paradigm.
  source: Results, Proof-of-Concept of an online classifier, paragraph 3; Figure 4c
  quote: One can see in Fig. 4c that the positive peak before the negative peak is reduced ... Overall, we can
    see that the potential time course is closer to that of typical MRCPs
  depends_on:
  - fig2e-cz-peaks
  criterion: Trial-averaged Cz potential of P09 time-locked to the go cue, hand open and palmar grasp
    together, per session, filtered as in Figure 4c (non-causal, 0.3 to 3 Hz), without ICA (Methods, Online
    classifier). The paper gives no measure or test. The positive peak is the largest value between the go
    cue and the negative peak, the latter being the minimum over 0 to 1 s after the go cue. It is
    compared with the positive peak after the class cue in the offline paradigm (Figure 2e), which the
    text sets it against, under two readings, (a) the group average over 10 participants and
    (b) P09's own offline average. Reproduced when it is smaller in both sessions under both readings.
- id: fig4c-training-sessions-differ
  statement: The Cz potentials of the two training sessions differ at about 0.5 to 1 s after the go cue, and a
    second negativity around 1.5 to 2 s is found in session 2 only, possibly because the movement attempt was
    sustained in session 1 and short in session 2.
  source: Results, Proof-of-Concept of an online classifier, paragraph 3; Figure 4c
  quote: The potentials corresponding to the two sessions differ right after the movement attempt at around
    0.5 s to 1 s ... Interestingly, it was noted that there is a second negativity around 1.5 s to 2 s
    exclusively for the second session
  criterion: Cz averages of fig4c-training-cue-positivity-reduced with 95% confidence intervals from a
    t-distribution over trials (Results, same paragraph). The paper compares the sessions by these
    intervals and reports no test. Reproduced when the two intervals do not overlap at some time between 0.5
    and 1 s, and the mean potential has a negative local minimum between 1.5 and 2 s in session 2 but not in
    session 1. Partially reproduced when one of the two parts holds. The reason the authors suggest is
    not judged.
- id: table4-online-accuracy
  statement: Self-paced attempts at hand open and palmar grasp by a participant with complete paralysis of the
    hand were classified online with an average accuracy of 68.4% (66.0% and 70.8% in the two sessions),
    above the significance levels of 62.4% and 65.3%.
  source: Results, Proof-of-Concept of an online classifier, paragraph 5; Table 4
  quote: Eventually, we obtained an average classification accuracy of 68.4% over both sessions, and the
    individual session results can be found in Table 4
  expected:
  - {quantity: accuracy session 1, value: 66.0, tolerance: 6.6, unit: '%'}
  - {quantity: accuracy session 2, value: 70.8, tolerance: 7.08, unit: '%'}
  - {quantity: average accuracy over both sessions, value: 68.4, tolerance: 6.84, unit: '%'}
  depends_on:
  - table4-online-detection
  criterion: Share of the true positives of table4-online-detection whose detected class is the class of the
    trial, hand open against palmar grasp (Results, same paragraph). Reproduced when the three
    accuracies are within tolerance and each session is above its printed significance level. Partially
    reproduced when the average is above 50% and within tolerance but another part fails. The average can be the mean of the
    two sessions or the share over all true positives; both give 68.4% from the printed numbers. The paper does not
    give the alpha or method of the significance levels in Table 4, so the printed levels are used. The source
    of the detections is as in table4-online-detection.
- id: table4-online-detection
  statement: The online classifier detected 50 of 188 reported movement attempts in session 1 (true positive
    rate 26.6%) and 48 of 130 in session 2 (36.9%), with 3.2 and 3.6 false positives per minute of rest.
  source: Results, Proof-of-Concept of an online classifier, paragraph 5; Table 4; Discussion, Proof-of-concept
    of an online classifier, paragraph 4
  quote: We obtained a TPR of around 30%, with more than 3 FP/min for participant P09. TPR and FP were
    calculated regardless of the movement class
  expected:
  - {quantity: reported movement attempts session 1, value: 188, tolerance: 18.8}
  - {quantity: reported movement attempts session 2, value: 130, tolerance: 13}
  - {quantity: true positives session 1, value: 50, tolerance: 5}
  - {quantity: true positives session 2, value: 48, tolerance: 4.8}
  - {quantity: true positive rate session 1, value: 26.6, tolerance: 2.66, unit: '%'}
  - {quantity: true positive rate session 2, value: 36.9, tolerance: 3.69, unit: '%'}
  - {quantity: false positives per minute session 1, value: 3.2, tolerance: 0.32, unit: 1/min}
  - {quantity: false positives per minute session 2, value: 3.6, tolerance: 0.36, unit: 1/min}
  criterion: The paper's numbers come from the detections made during the recording. When these are
    stored, they are used. When they are not, the detections are recomputed with the ONLINE CLASSIFIER
    (header) trained on the same session's training paradigm, at the printed t_train (1.875 and 1.625 s), on five classes (hand open,
    palmar grasp, rest, and pre and post taken 500 ms before and after t_train from both movement
    classes), with the detection rule of Methods, Online classifier and detection thresholds, paragraph
    2 (pre above 0.7 for at least 150 ms in -650 to -350 ms, movement class above 0.9 throughout -50 to 50 ms,
    post above 0.7 for at least 150 ms in 350 to 650 ms, refractory period 2 s), and the outcome is marked as resting on a
    recomputation. A true positive is a detection whose time minus the detection delay (2.5 s in session 1,
    2.2 s in session 2) falls in a window of 2 s centred on the reported attempt shifted by the offset
    (2.2 s, 4.2 s). The shift is read as going back in time, since the report follows the
    attempt (Methods, Definition of the true-positive window); a shift forward is a variant. The true
    positive rate divides by all reported attempts. False positives per minute count detections in
    the 60 s of the rest trials only. Reproduced when all eight values are within tolerance. Partially
    reproduced when both true positive rates, or both false positive rates, are.
- id: figs1ab-reporting-offset
  statement: The ratio of true to false positives is largest at a reporting offset of 2.2 s in session 1 and
    4.2 s in session 2, in line with the participant reporting attempts at once in session 1 and 2 s later in
    session 2.
  source: Methods, Definition of the true-positive window, paragraph 1; Supplementary Figure 1a and 1b
  quote: The offset which maximized the detection ratio was then used as the offset for a session (leading to
    an offset of 2.2 s in session 1 and 4.2 s in session 2)
  expected:
  - {quantity: offset with the largest detection ratio session 1, value: 2.2, tolerance: 0.22, unit: s}
  - {quantity: offset with the largest detection ratio session 2, value: 4.2, tolerance: 0.42, unit: s}
  criterion: Detections and reports of table4-online-detection, in movement trials. The offset runs from 0 to
    5 s; the step is not stated and Supplementary Figure 1 looks to be drawn in steps of 0.1 s, which are used. For
    each offset, the true positives in the 2 s window divided by the detections outside it (false
    positives in movement trials, Methods, same section, paragraph 2). When several offsets tie, the
    middle one is taken. Reproduced when both offsets are within tolerance. Partially reproduced when the
    offset of session 2 is 1.5 to 2.5 s longer than that of session 1 but one is outside tolerance.
- id: online-training-latency
  statement: In the training paradigm, the hand open, palmar grasp and rest classifier reaches its highest
    offline accuracy at 1.875 s after the go cue in session 1 and 1.625 s in session 2.
  source: Methods, Online classifier and detection thresholds, paragraph 1; Discussion, Proof-of-concept of an
    online classifier, paragraph 2
  quote: Interestingly, the hand open vs palmar grasp vs rest classifier had its maximum offline
    classification accuracy at t train = 1.875 s (session 1) and t train = 1.625 s (session 2), respectively
  expected:
  - {quantity: t_train session 1 after the go cue, value: 1.875, tolerance: 0.1875, unit: s}
  - {quantity: t_train session 2 after the go cue, value: 1.625, tolerance: 0.1625, unit: s}
  criterion: ONLINE CLASSIFIER (header) with three classes and a causal 1.4 s window that ends at the time point,
    10-fold cross-validation, time points from 1 to 2 s after the go cue in steps of 1/16 s (the step of Methods,
    Classification). t_train is the time of the highest accuracy. Reproduced when both times are
    within tolerance and partially reproduced when one is. The paper prints no accuracy for this
    classifier; it is reported. The outcome is the one the readings R-a and R-b of the rest epochs give.
- id: figs1cd-classifier-sequence
  statement: In the training paradigm the averaged output of the five-class online classifier runs through a
    peak of the pre class, then of the attempted movement class, then of the post class, about 500 ms apart.
  source: Methods, Online classifier and detection thresholds, paragraph 1; Supplementary Figure 1c and 1d
  quote: an ideal output of the online classifier would show a peak of the pre class probability, followed 500
    ms later by a peak of the hand open or palmar grasp class probability, and another 500 ms later by a peak
    of the post class probability. See Supplementary Fig. 1c,d for examples of the trial averaged classifier
    output
  depends_on:
  - online-training-latency
  criterion: ONLINE CLASSIFIER (header) with five classes trained at the printed t_train, its probabilities
    averaged over the hand open and over the palmar grasp trials of the training paradigm. The legend
    does not name the session; the peaks of the movement classes in the figure, near 1.6 s, fit session
    2, which is judged, and session 1 is a variant. The paper does not say whether the output is for trials
    used in training. Readings are (a) output of the classifier trained on all trials, (b) output for
    held-out trials in 10-fold cross-validation. Reproduced when, for both movement classes, the
    largest values of pre, the true movement class and post between 0 and 3 s after the go cue come in this
    order, each step between 350 and 650 ms (the limits of the paper's detection windows). The outcome is
    the one both readings give.
- id: fig4d-test-mrcp
  statement: Time-locked to the assumed movement onset of the true positives, the Cz potential in the test
    paradigm shows the negative deflection of an MRCP followed by a positive one, as in the training paradigm
    but with larger amplitude.
  source: Discussion, Proof-of-concept of an online classifier, paragraph 3; Results, Proof-of-Concept of an
    online classifier, paragraph 6; Figure 4d
  quote: they show a notable negative deflection followed by a positive deflection on Cz ... However, the test
    MRCPs have larger amplitudes than the training MRCPs
  depends_on:
  - table4-online-detection
  - fig4c-training-sessions-differ
  criterion: Per session, all true positives of either class aligned to the detection time minus the detection
    delay (2.5 s and 2.2 s), Cz filtered non-causally from 0.3 to 3 Hz and averaged, with 95% confidence
    intervals over trials (Results, paragraph 6). The paper gives no test for the amplitude. The negative
    deflection is the minimum over 0 to 1 s, which holds it in both paradigms in Figure 4c and 4d, and the
    positive deflection is the maximum after it up to 2 s. Reproduced when, in both sessions, the
    confidence interval at the minimum is below 0, the interval at the maximum is above 0, and
    the minimum is lower than the minimum over 0 to 1 s after the go cue in the same session's training
    paradigm. Partially reproduced when this holds in one session, or when only the amplitude
    comparison fails.
- id: fig6-test-topoplots
  statement: At the time lags the online classifier used, the topoplots of the true positives show a broad
    central negativity followed by a lateralized positivity, which the authors take as evidence that it
    decoded brain signals and not movement artefacts.
  source: Discussion, Proof-of-concept of an online classifier, paragraph 3; Figure 6
  quote: the associated topoplots are interesting as they show a broad but central negativity followed by a
    lateralized positivity
  depends_on:
  - table4-online-detection
  criterion: Per session, true positives time-locked to the detection time minus 575 ms, signals causally filtered
    from 0.3 to 3 Hz (Results, Proof-of-Concept, paragraph 6), averaged at the eight lags from -1.4 to 0 s in steps
    of 200 ms (Figure 6). The reference of these maps is not stated. Readings are (a) the common average, as
    in the classifier's input, and (b) the monopolar recording reference. The paper gives no
    measure. In Figure 6 the negativity is at -1.4 s and the positivity is strongest at -0.8 and -0.6 s and
    left of the midline. Reproduced when, in both sessions, the mean over central electrodes (names
    beginning FC, C or CP) is negative at -1.4 s and positive at -0.8 and -0.6 s, and at these two lags the
    mean over left central electrodes is above that over right ones. Partially reproduced when the
    order of signs holds but the side does not. The inference about artefacts is not judged. The
    outcome is the one both readings give.
EOF
python tools/claims_check.py claims/ofner-2019.yaml paper/10.1038-s41598-019-43594-9.txt
grep -n -i "rather\|—\|genuinely" claims/ofner-2019.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/ofner-2019.yaml'))['claims']
print(len(c),[sum(k in x for x in c) for k in('quote','statistics','criterion','expected','inferred')])
ids={x['id'] for x in c}; print([d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/ofner-2019.yaml` with 26 claims. The checker passes: 26 quotes, 11 statistical values, 0 problems. I did not look at the dataset's files, only its Zenodo title and description, and I did not commit anything.

## Text read
- **Main text:** the version of record with full Methods, from Europe PMC (PMC6509331).
- **Supplement:** Supplementary Figures 1 and 2 and Tables 1 to 3, as text and PDF.
- **Figures:** no main-paper PDF was supplied, so I read Figures 2 to 6 from Europe PMC's open-access images. Values read from a figure are marked as such.
- **Code:** the paper links to none.

## Claims

| | Count |
|---|---|
| Claims | 26 |
| With quotes | 26 |
| With criteria | 26 |
| With expected values | 12 |
| With statistics | 5 |

Seventeen claims cover the offline study of 10 participants. Nine cover the online proof of concept with P09.

## Open details and the readings named
- **Removed channels and ICA components:** these were chosen by eye and not listed. The readings are the authors' marks if deposited, or inspection under the paper's categories. Removing only AFz is a variant.
- **LDA shrinkage:** either the analytic estimate or cross-validation inside the training folds.
- **The subset of 5 without hand movement:** six participants meet the stated rule (P01, P03, P04, P05, P09, P10). All six ways of leaving one out are named.
- **Time range for the Cz peaks:** either independent extremes over 0 to 3 s, or the minimum after the maximum.
- **Difference topoplots:** open points are the reference (monopolar or common average) and whether a map's time label is the segment's start or centre.
- **Permutation test:** either a mean difference or a paired t statistic.
- **Confusion matrices:** either pooled over trials or averaged over participants.
- **Online classifier:** open points are the placing of the 150 rest epochs, whether the averaged output is from training or held-out trials, and the reference for Figure 6. A 4th order causal filter is assumed.
- **Findings without a stated test or measure:** these include common-joint confusions, lateralization, occipital involvement, the reduced cue positivity and Figures 4d and 6. The criteria use measures or cut-offs I set, and most say so. The second reader should look at these most closely.

## Inconsistencies in the paper
- The "250 s" topoplot segments are read as 250 ms.
- The negative peak "3 s after cue" is read as 3 s after trial start.
- Supplementary Table 2 gives an SD of 1% for the 1.4 s window. The printed confidence interval implies about 7%, so the SD is not a target.

## Missing from the paper
- The five subset participants are not named, nor are the removed channels and components.
- The method and alpha for the Table 4 significance levels are not given.
- No accuracy is given for the 3-class online training classifier.
- The Table 4 results come from detections made during recording. If the dataset lacks them, the criterion has them recomputed and the outcome marked as resting on that.

## End of run

24 turns, 5 minutes, $1.65 at API prices, result: success.
