# liebherr-2021 · claims · run 52692218092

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
 "file_path": "docs/protocol.md",
 "offset": 34,
 "limit": 165
}
```

```
34	when the last of these proposes changes of outcome, `verifier-3` and `author-revise-3`. Each run's
35	transcript and final report are kept in
36	[`transcripts/<paper>/`](https://github.com/encorescience/encore-registry/tree/main/transcripts). Records are filed under the paper's
37	key, its first author's surname and year (`tingley-2021`; papers/keys.yaml),
38	and the datasets it is tested on are listed in `papers/datasets/<paper>.yaml`
39	([paper-first.md](paper-first.md)). A dataset's folder name is its identifier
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
[... 145 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1038-s41598-021-01772-8.txt",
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

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/s; cd $TMPDIR/s; unzip -oq "$OLDPWD/paper/10.1038-s41598-021-01772-8.supp-41598_2021_1772_MOESM1_ESM.docx"; ls -R . | head -40; which pandoc; cat > ../x.py <<'E'
import re,sys,html
x=open(sys.argv[1],encoding='utf8').read()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:tr>','\n',x)
x=re.sub(r'</w:p>(?! \| )','\n',x)
print(html.unescape(re.sub(r'<[^>]+>','',x)))
E
python3 -I ../x.py word/document.xml; cd "$OLDPWD"
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "schemas/claims.schema.json"
}
```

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
 "pattern": "ds003620",
 "path": "
 "output_mode": "content",
 "head_limit": 40
}
```

```
papers/datasets/liebherr-2021.yaml:8:  id: ds003620
papers/manifest.yaml:6161:  openneuro-ds003620:
papers/match/openneuro-ds003620.yaml:1:# Whether each paper OpenNeuro:ds003620 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
papers/match/openneuro-ds003620.yaml:5:  id: ds003620
papers/match/openneuro-ds003620.yaml:17:  reason: The paper names OpenNeuro:ds003620 and no other dataset.
targets/openneuro.json:25444:   "id": "ds003620",
targets/openneuro.json:25446:   "url": "https://openneuro.org/datasets/ds003620/versions/1.1.1",
targets/openneuro.json:25447:   "doi": "10.18112/openneuro.ds003620.v1.1.1",
```

**Agent calls Grep**

```json
{
 "pattern": "(openneuro|dataset's (own )?code|code (folder|directory)|code/)",
 "path": "claims",
 "output_mode": "content",
 "-i": true,
 "head_limit": 60
}
```

```
claims/aksenov-2026.yaml:16:# availability statement. It holds PaperCode/NeuronVasomotionFunc.py (lag matrix, rolling
claims/alatorre-cruz-2022.yaml:4:# OPENNEURO:ds004019.
claims/anjum-2024.yaml:3:# doi:10.1038/s41531-023-00602-0, tested on OpenNeuro ds004584.
claims/anjum-2024.yaml:26:# The dataset. By its archive title and description, OpenNeuro ds004584 ("Rest eyes open") holds
claims/anjum-2024.yaml:641:    names OpenNeuro ds004584 and the lab site without saying which holds them. Parameters of H and class
claims/bai-2025.yaml:3:# doi:10.3390/brainsci15040423. Tested on OpenNeuro ds004902.
claims/baker-2024.yaml:18:# experimentcode/ holds the Matlab stimulus programs (not read in detail). No data file was opened.
claims/beest-2019.yaml:367:    r2 > 0.3 in the deposited Fig. 2 code (Code/FoceaPaper_Figure2_Createfigure.m, laminar
claims/brands-2024.yaml:3:# OPENNEURO:ds004194.
claims/campbell-2023.yaml:3:# OpenNeuro ds004595.
claims/campbell-2023.yaml:13:# itself (OpenNeuro ds004595). A reader does not open the dataset's files, so the code was NOT
claims/capurro-2026.yaml:27:# - Dataset 2, 23 young and 16 elderly from the Bitbrain Open Access Sleep Dataset (OpenNeuro ds005555
claims/capurro-2026.yaml:314:  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
claims/capurro-2026.yaml:360:  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
claims/capurro-2026.yaml:369:  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
claims/capurro-2026.yaml:407:  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
claims/capurro-2026.yaml:417:  where: OpenNeuro ds005555 v1.1.0, doi:10.18112/openneuro.ds005555.v1.1.0
claims/cavanagh-2019.yaml:4:# Data in OPENNEURO:ds003474.
claims/coen-cagli-2015.yaml:18:# (http://neuroscience.aecom.yu.edu/labs/schwartzlab/code/standard.zip), which is data, not code.
claims/cowley-2024.yaml:715:    (saved_models/KO_models/KO_model0, stimuli/simple_seqs, code/s
[... 42 more lines not kept]
```

**Agent calls Grep**

```json
{
 "pattern": "dataset's (data|files)|its files|code",
 "path": "docs/archives.md",
 "output_mode": "content"
}
```

```
51:3. If agents cannot read its files directly (the archive needs credentials, as
```

**Agent calls Read**

```json
{
 "file_path": "claims/campbell-2023.yaml",
 "limit": 110
}
```

```
1	# Claims for Campbell et al. (2023), "Electrophysiological Markers of Aberrant Cue-Specific
2	# Exploration in Hazardous Drinkers", Computational Psychiatry 7(1), doi:10.5334/cpsy.96, on
3	# OpenNeuro ds004595.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
5	# 2026-12-29, protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC11104413, open access JATS, flattened),
8	# with main text, Methods and figure legends, and the supplement (Supplemental Table 1 and
9	# Supplemental Figure 1, PDF). The images of Figures 1 to 5 were not supplied. No expected value
10	# below comes from them, but the scale of their axes could not be checked.
11	#
12	# Code: the paper links no code repository. It says that all data and code are in the dataset
13	# itself (OpenNeuro ds004595). A reader does not open the dataset's files, so the code was NOT
14	# read. Every detail named as open below is open in the text. Where the deposited code settles
15	# one, that code is the paper's own and comes next after the Methods (protocol, Reader, step 2).
16	#
17	# Data the paper used: 53 participants, 27 hazardous drinkers (HD, 15 female, AUDIT > 7 for men
18	# and > 6 for women, recruited from ABQDrinQ) and 26 controls (15 female, AUDIT < 4), left from
19	# 30 and 28 recruited after five exclusions (one control with a high AUDIT score on the day, two
20	# with poor EEG, two outliers at SD >= 3 on the outcome measures). The groups of the last four
[... 90 more lines not kept]
```

**Agent calls Bash**

```bash
cat papers/datasets/liebherr-2021.yaml papers/match/openneuro-ds003620.yaml; sed -n 25435,25470p targets/openneuro.json; head -45 claims/gregory-2021.yaml; ls -la $TMPDIR/s/word/media; echo $TMPDIR
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1038/s41598-021-01772-8
title: EEG and behavioral correlates of attentional processing while walking and navigating naturalistic
  environments
datasets:
- archive: openneuro
  id: ds003620
  relation: primary
# Whether each paper OpenNeuro:ds003620 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds003620
date: '2026-12-30'
papers:
- doi: 10.1038/s41598-021-01772-8
  relation: metadata
  checks:
    text: true
[... 99 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/image7.png"
}
```

Result: no output.

## Prompt

[Image: original 2598x2362, displayed at 2000x1818. Multiply coordinates by 1.30 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/image8.png"
}
```

Result: no output.

**Message**

[Image: original 2598x2362, displayed at 2000x1818. Multiply coordinates by 1.30 to map to original image.]

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s/word/media/image2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import math
try:
    from scipy.stats import studentized_range as q, norm, chi2
except ImportError: raise SystemExit("no scipy")
for t in (1.5,1.8,2,2.2,2.5,2.8,3.3,3.4,3.6): print(t, 'k12',round(q.sf(t*2**.5,12,1e5),3),'k2',round(2*norm.sf(t),4))
for c,d in((12.08,2),(7.67,2),(8.73,2),(33.4,2),(16.38,1),(7.25,1)): print(c,chi2.sf(c,d))
S={'std':1,'dev':-1};T={'ign':1,'cnt':-1};E={'lab':(1,0),'field':(0,1),'campus':(-1,-1)}
M=dict(MMN=[.21,.22,0,.17,-.07,0,.12,-.05,.03,-.04,-.01,.01],P3=[-.16,-.18,-.04,-.06,.03,.03,-.13,.04,-.06,0,.02,0])
for m,b in M.items():
  for e,(l,f) in E.items():
    for t,k in T.items():
      v={s:b[0]+b[1]*x+b[2]*k+b[3]*l+b[4]*f+b[5]*x*k+x*(b[6]*l+b[7]*f)+k*(b[8]*l+b[9]*f)+x*k*(b[10]*l+b[11]*f) for s,x in S.items()}
      print(m,e,t,{a:round(z,2) for a,z in v.items()},'std-dev',round(v['std']-v['dev'],2))
E
python3 $TMPDIR/t.py
```

```
Exit code 1
no scipy
```

**Agent calls Bash**

```bash
python3 - <<'E'
import re,os
p=os.environ['TMPDIR']+'/t.py'; s=open(p).read()
a=s.index('try:'); b=s.index('for t in')
new='''P=lambda x:.5*math.erfc(-x/2**.5)
class q:
  def sf(x,k,_): return 1-k*sum(math.exp(-z*z/2)/(2*math.pi)**.5*(P(z)-P(z-x))**(k-1)*.01 for z in [i*.01-6 for i in range(1500)])
class norm: sf=lambda x:1-P(x)
class chi2: sf=lambda c,d: math.exp(-c/2) if d==2 else 2*(1-P(c**.5))
'''
open(p,'w').write(s[:a]+new+s[b:])
E
python3 $TMPDIR/t.py
```

```
1.5 k12 0.941 k2 0.1336
1.8 k12 0.818 k2 0.0719
2 k12 0.694 k2 0.0455
2.2 k12 0.55 k2 0.0278
2.5 k12 0.34 k2 0.0124
2.8 k12 0.18 k2 0.0051
3.3 k12 0.045 k2 0.001
3.4 k12 0.033 k2 0.0007
3.6 k12 0.017 k2 0.0003
12.08 0.0023815589136168707
7.67 0.021601338470175833
8.73 0.012714655175249731
33.4 5.588331392518268e-08
16.38 5.1829242738499204e-05
7.25 0.0070901012238155925
MMN lab ign {'std': 0.74, 'dev': 0.08} std-dev 0.66
MMN lab cnt {'std': 0.7, 'dev': 0.0} std-dev 0.7
MMN field ign {'std': 0.28, 'dev': -0.08} std-dev 0.36
MMN field cnt {'std': 0.34, 'dev': 0.02} std-dev 0.32
MMN campus ign {'std': 0.27, 'dev': -0.03} std-dev 0.3
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/liebherr-2021.yaml <<'E'
# Claims for Liebherr, Corcoran and colleagues (2021), "EEG and behavioral correlates of attentional
# processing while walking and navigating naturalistic environments", Scientific Reports,
# doi:10.1038/s41598-021-01772-8, on OpenNeuro ds003620.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# TEXT READ. The full text as served by PubMed Central (PMC8595363, open access JATS, flattened),
# with Methods, tables and figure legends, and the supplement (MOESM1, docx: Figures S1 to S8 and
# Table S1). The images of Figures 1 to 4 were not supplied (no PDF), so these were read from their
# legends and the Results. No value below was read off a figure.
#
# CODE. The Data availability statement says that raw and preprocessed data "along with all code
# necessary to reproduce the analysis pipeline" are in OpenNeuro ds003620 (version 1.1.0 cited). The
# code is inside the dataset, whose files a reader does not open, so it was NOT read. Every
# detail called open below is open in the paper and supplement. Where the deposited code settles
# one, that code is the paper's own and comes next after the Methods (protocol, Reader, step 2).
#
# DATA THE PAPER USED. 44 recruited, 1 excluded for left-handedness and 2 for missing EEG, leaving
# 41 (26 female, 15 male, 18 to 39 years, M 23.1, SD 4.8). Within-subject design, task (Count or
# Ignore the deviant tones) by environment (Lab, seated; Field, walking round a sports field;
# Campus, wayfinding on a set route), 5 blocks per cell, 30 blocks in all. Auditory oddball with
# 150 tones per block, 13 to 30% deviants (M 20%), French horn C6 and piano C5 tones assigned at
# random as standard and deviant, 150 ms tones, 350 ms interstimulus interval. Measured variables:
# the reported deviant count of each Count block, the number of deviants presented, EEG (32
# electrodes, 500 Hz, LiveAmp, ground AFz, reference FCz), and the amplifier's 3-axis
# accelerometer. Final samples: 39 participants for counts and gait, 36 for ERPs.
#
# METHODS SHARED BY THE CRITERIA (referred to by letter and number).
# B1 Behavioural sample (Results, Behavioral data): from the 41, leave out two participants whose
#    counts were more than double the presented deviants on the majority of blocks; leave out count
#    estimates more than 3 SD from the sample mean after normalizing by the number of presented
#    deviants (16 in the paper). 21 participants lack the count of the final block (a median of 14
#    counts each fits one missing block, not one per environment).
#    OPEN: "normalized by" can be (a) count divided by presented deviants or (b) count minus
#    presented deviants; the mean and SD are of all remaining counts pooled ("sample mean").
# B2 Behavioural model (Data analysis, paragraphs 1, 2 and 4): lmer, count per Count block on number
#    of presented deviants plus environment, by-participant random intercept, sum-to-zero coding;
#    Type II Wald chi-square tests (car); post-hoc contrasts by emmeans, Tukey over the three
#    environment pairs.
# E1 EEG preprocessing (EEG acquisition and preprocessing): EEGLAB 2019.1, ERPLAB 8.10. Artefactual
#    triggers removed; downsample to 250 Hz; drop accelerometer channels and non-experimental
#    segments; restore FCz; re-reference to the mean of TP9 and TP10; high-pass 0.5 Hz (transition 0.5);
#    pop_clean_artifacts (flatline 5 s, channel correlation 0.80, line noise 4, burst 10);
#    low-pass 40 Hz (transition 10); extended infomax ICA (binica); subtract ICLabel ocular or
#    cardiac components above 90%; shift events by -200 ms; epoch -200 to 800 ms; mean-centre each
#    epoch; reject by moving window peak-to-peak (125 uV, -200 to 600 ms, 100 ms window, 50 ms
#    step). Mean voltage per trial and channel in prestimulus (-200 to 0 ms), MMN (100 to 250 ms) and
#    P3 (250 to 500 ms) windows. Removed channels are interpolated for plots only and left out of
#    the statistics. The paper deposits preprocessed data too; starting from those follows the
#    paper's pipeline.
#    OPEN: the trigger editing was manual and has no stated rule; whether the ASR window
#    criterion was applied (readings: off, or the function's default) is not stated; the ICA seed is
#    not given (a standard choice, any fixed seed). The preprocessed deposit, if it is after these
#    steps, settles all three.
# E2 ERP sample (Results, Event related potentials): the 39 of B1 less three with more than 50% of
#    epochs rejected, 36 participants. Rejection rates of the 36 were 0 to 38.6% (M 7.2, SD 9.9).
# E3 ERP models (Data analysis, paragraphs 1, 3 and 5): lmer on single-trial, single-channel mean
#    voltage, one model per window. Fixed effects stimulus by task by environment, all
#    interactions, plus scaled mean prestimulus voltage; random intercepts for participant and
#    channel; by-participant random slopes of environment (MMN model), or of environment and
#    stimulus (P3 model); sum-to-zero coding. 31 channels (Table 2), which are the 32 electrodes
#    plus FCz less TP9 and TP10. All standards are used, as no selection is stated and the
#    4,400,681 observations of Table 2 leave no room for a large one. Type II Wald chi-square tests.
# E4 ERP contrasts (Data analysis, paragraph 5; Results): emmeans, 84% intervals in plots; pairwise
#    contrasts Tukey-corrected, interaction contrasts Sidak-corrected; "sequential" interaction
#    contrasts compare consecutive environments (Lab with Field, Field with Campus).
#    OPEN (Tukey family): (a) all 12 cells of stimulus by task by environment, 66 pairs; or (b) the
#    pairs of one factor within each cell of the other two. The printed numbers support (a). From
#    Table 2 the P3 stimulus difference for Campus and Ignore is 0.16 uV (0.12 to 0.20 with
#    rounding) with a standard error near 0.06. The printed p of 0.588 needs about 2.15 standard
#    errors under (a), which fits; under (b) it needs 0.03 uV, which does not.
#    OPEN (Sidak family): (a) all interaction contrasts of the one emmeans call; or (b) those within
#    each level of a "by" factor.
# E5 Grand averages (EEG acquisition and preprocessing, paragraph 3; Figure 3 legend): epochs of
#    E1 and E2 averaged per participant, then across participants weighted by number of trials
#    (pop_gaverager); difference wave is deviant minus standard; topographies are the mean
#    difference in the MMN and P3 windows. These claims are described by eye in the paper; the
#    numerical rules in their criteria restate the words and have no threshold from the paper.
# G1 Gait measures (Accelerometry preprocessing): vertical accelerometer axis, low-pass 4 Hz
#    (transition 2 Hz); four segments (Count and Ignore in Field and Campus), each from 1 s before
#    the first to 1 s after the last stimulus trigger; heel-strikes by findpeaks, MinPeakDistance
#    300 ms; peaks dropped when prominence is more than 5 median average deviations below the
#    segment's median prominence. Per segment, mean step-time (ms) and natural log of step-time
#    variability (Table 3 legend), 39 participants, 156 values.
#    OPEN: the variability measure is not named. Readings are the log of (a) the variance or (b) the
#    SD of step times. The intercept of 7.85 (Table 4) is exp(7.85) = 2566, a plausible variance in
#    ms2 (SD 51 ms) but not an SD in ms, so (a) is the better supported. The two are proportional
#    on the log scale and give the same tests.
#    OPEN: whether long intervals (stops, gaps between blocks) were removed before the mean and
#    variability. Readings are (a) all intervals kept, as nothing is said of removing any; or (b)
#    intervals that span a break between blocks left out, as those are not part of a block.
#    OPEN: the median average deviation can be (a) raw, or (b) scaled by 1.4826.
# G2 Gait models (Data analysis, paragraphs 1, 4 and 5): lmer on task, environment and their
#    interaction; by-participant random intercept, plus a random slope of environment for mean
#    step-time only; Type II Wald chi-square tests.
#
# The significance level is 0.05 throughout (notes to Tables 1 to 4). Where a criterion rests on an
# open detail, each reading is run and the outcome is the one they all give (protocol, step 3).
#
# NOT MADE CLAIMS. The Discussion's remarks that counting was done "with a high degree of accuracy"
# (no threshold) and that Field and Campus ERPs differed "largely" in the Count task and more for P3
# than MMN (no test; the Results report a P3 change from Field to Campus in both tasks). Main
# effects and two-way terms of Table 1 are not claims by themselves, as the paper interprets
# the three-way interactions; they are to be reported beside those claims.
schema_version: 2
paper: doi:10.1038/s41598-021-01772-8
claims:
- id: fig2-environment-affects-count
  statement: Environment had a significant effect on deviant count estimates after controlling for
    the number of deviants presented.
  source: Results, Behavioral data, paragraph 2; Figure 2
  quote: Linear mixed-effects modelling revealed a significant effect of Environment (χ 2 (2) =
    12.08, p = 0.002) after controlling for the number of presented deviants
  statistics:
  - test: Type II Wald chi-square test, linear mixed-effects model
    statistic: χ2(2) = 12.08
    p: 0.002
    n: 39 participants, median 14 counts each
  criterion: Sample as in B1, model as in B2 (opening comment). Reproduced when the Type II Wald test
    of environment has p < 0.05, not reproduced otherwise. Open is how counts are normalized for
    the outlier rule (B1, readings a ratio or a difference).
- id: fig2-campus-count-reduced
  statement: Count estimates were significantly lower in the Campus condition than in both the Lab
    and the Field conditions.
  source: Results, Behavioral data, paragraph 2; Figure 2
  quote: Post-hoc contrasts revealed that count estimates were significantly reduced during the
    Campus condition compared to both the Lab ( p adj = 0.005) and Field ( p adj = 0.014)
    conditions
  statistics:
  - about: Campus against Lab
    test: post-hoc contrast of estimated marginal means
    p: 0.005
    corrected: Tukey
    n: 39 participants
  - about: Campus against Field
    test: post-hoc contrast of estimated marginal means
    p: 0.014
    corrected: Tukey
    n: 39 participants
  criterion: From the model of fig2-environment-affects-count, Tukey-corrected contrasts over the
    three environment pairs (B2). Reproduced when the Campus estimate is lower than Lab and lower
    than Field, both at adjusted p < 0.05; partially reproduced when only one of the two holds. Same open
    detail as in fig2-environment-affects-count.
  depends_on:
  - fig2-environment-affects-count
- id: fig2-lab-field-count-same
  statement: Count estimates did not differ significantly between the Lab and Field conditions.
  source: Results, Behavioral data, paragraph 2; Figure 2
  quote: No significant difference was found between Lab and Field conditions ( p adj = 0.930)
  statistics:
  - test: post-hoc contrast of estimated marginal means
    p: 0.93
    corrected: Tukey
    n: 39 participants
  criterion: A claim of absence, judged on the paper's test, the Tukey-corrected Lab against Field
    contrast of the model in B2. Reproduced when adjusted p >= 0.05, not reproduced when below. Give
    the difference in counts and its confidence interval either way.
  depends_on:
  - fig2-environment-affects-count
- id: fig3-lab-mmn-and-p3
  statement: In the Lab, deviant tones evoked a marked negative-going deflection in the early window
    (MMN) in both tasks and a strong positive deflection in the first half of the later window (P3)
    at Fz and Cz.
  source: Results, Event related potentials, paragraph 2; Figure 3, left column
  quote: In the Lab condition, both channels revealed a marked negative-going waveform in the early
    time-window for deviant stimuli, consistent with a MMN component. This effect was evident
    irrespective of task manipulation ... Conversely, deviants elicited a strong positive deflection
    in the first half of the later time-window, consistent with a P3 response
  criterion: Grand averages as in E5, Lab condition, Fz and Cz, each task. Reproduced when, at both
    electrodes and in both tasks, the deviant minus standard wave has a negative mean over 100 to
    250 ms and a positive mean over the first half of the P3 window (250 to 375 ms). Partially
    reproduced when one of the two components meets this in full and the other does not.
- id: fig3-lab-count-centroparietal
  statement: In the Lab, the deviant minus standard effect in the MMN window was more pronounced over
    centro-parietal sensors in the Count task than in the Ignore task, and the P3 effect was
    strongest over centro-parietal channels in the Count task.
  source: Results, Event related potentials, paragraph 2; Figure 3, topographies, left column
  quote: scalp topographies displaying the mean voltage difference between stimuli indicate that the
    effect was more pronounced over centro-parietal sensors during the Count task ... This effect
    was also strongest over centro-parietal channels in the Count task
  criterion: Topographies as in E5, Lab condition. The paper does not list the centro-parietal
    sensors. The readings are (a) the CP electrodes of the montage (CP1, CP2, CP5, CP6), or (b) these
    with the central and parietal midline (Cz, Pz). Reproduced when, averaged over the set, the
    MMN-window difference is more negative and the P3-window difference more positive in Count
    than in Ignore, and the electrode with the largest P3-window difference in Count is a central,
    centro-parietal or parietal one. Partially reproduced when this holds for one window only.
- id: fig3-walking-erps-similar-but-reduced
  statement: The Field and Campus conditions gave similar waveforms to each other, with a central
    negative difference wave in the MMN window and a central positivity peaking about 300 ms after
    onset that was weaker in Campus than in Field; the pattern was like that of the Lab but smaller.
  source: Results, Event related potentials, paragraphs 3 and 4; Figure 3, middle and right columns
  quote: rendering a negative difference wave that was most pronounced over central electrode sites.
    This pattern of activity was again reversed in the P3 time-window, resulting in a centrally
    distributed positivity that peaked approximately 300 ms post stimulus onset. This effect was
    less pronounced in the Campus compared to the Field condition ... the qualitative pattern of
    both the early and late ERP components elicited during the walking conditions was generally
    similar to those elicited in the Lab condition, but of reduced magnitude
  expected:
  - quantity: latency of the peak of the deviant minus standard positivity, Field and Campus
    value: 300
    tolerance: 30
    unit: ms
  criterion: Grand averages as in E5 for Field and Campus. The paper does not say where or in
    which task the peak was read; the readings are Cz (a plotted, central electrode) in (a) each
    task, or (b) the mean of the two tasks. Reproduced when, at Cz, the difference wave has a
    negative mean in the MMN window and a positive mean in the P3 window for both conditions, both
    are smaller in magnitude than in the Lab, the P3-window mean is smaller in Campus than in
    Field, and the peak latency is within tolerance. Partially reproduced when the signs and the
    reduction from the Lab hold but the Campus against Field order or the latency does not. The
    electrode with the largest difference in each window is reported.
- id: fig3-walking-task-differences
  statement: While walking, the deviant minus standard difference in the MMN window was slightly larger
    and more frontal in the Ignore task, and that in the P3 window slightly larger over
    centro-parietal regions in the Count task.
  source: Results, Event related potentials, paragraph 3; Figure 3
  quote: Comparing across task manipulations, the difference between deviant and standard waveforms
    in the MMN time-window was slightly accentuated, and more frontally distributed, in the Ignore
    task, while the P3 window revealed slight accentuation over centro-parietal regions in the Count
    task
  criterion: Topographies as in E5. The paragraph is about Field and Campus, so the readings are (a)
    each of the two conditions, or (b) their mean. The regions are not listed; frontal is taken as F3, Fz and
    F4 (the frontal electrodes plotted in Figures S1 to S6), and centro-parietal as in
    fig3-lab-count-centroparietal. Where the MMN accentuation was read is not said either; the
    readings are at Fz and Cz (the plotted electrodes) or over the frontal set. Reproduced when the
    MMN-window difference is more negative in Ignore than in Count there, the frontal minus
    centro-parietal MMN difference is more negative in Ignore than in Count, and the P3-window
    difference over the centro-parietal set is more positive in Count. Partially reproduced when
    only the MMN part or only the P3 part holds.
- id: table1-mmn-three-way-interaction
  statement: Mean voltage in the MMN window showed a significant three-way interaction between
    stimulus, task and environment.
  source: Results, MMN time-window, paragraph 1; Table 1
  quote: Type II Wald tests revealed a significant three-way interaction between stimulus, task, and
    environmental condition for the MMN model (χ 2 (2) = 7.67, p = 0.022
  statistics:
  - test: Type II Wald chi-square test, linear mixed-effects model
    statistic: χ2(2) = 7.67
    p: 0.022
    n: 36 participants, 31 channels, 4,400,681 observations
  criterion: Preprocessing, sample and MMN model as in E1, E2 and E3. Reproduced when the
    stimulus by task by environment term has p < 0.05, not reproduced otherwise. The other terms of
    Table 1 and the coefficients of Table 2 are reported beside the paper's. Open details are those
    of E1.
- id: fig4-mmn-present-in-every-cell
  statement: In the MMN window, voltage was significantly more negative for deviants than for standards
    in every combination of task and environment.
  source: Results, MMN time-window, paragraph 1; Figure 4, left column
  quote: mean voltage was significantly more negative for all pairwise contrasts of stimulus type
    within each factorial combination of Task and Environment (all p adj < 0.001), consistent with
    the elicitation of the MMN
  statistics:
  - about: deviant against standard, each of six task by environment cells
    test: post-hoc pairwise contrast of estimated marginal means
    p: 0.001
    p_relation: "<"
    corrected: Tukey
    n: 36 participants
  criterion: Contrasts from the MMN model (E3) as in E4. Reproduced when deviants are more negative
    than standards at adjusted p < 0.05 in all six cells; partially reproduced when in three to five.
    Open is the Tukey family (E4, readings a and b).
  depends_on:
  - table1-mmn-three-way-interaction
- id: fig4-mmn-largest-in-lab
  statement: The difference between deviants and standards in the MMN window was greatest in the Lab
    and reduced in the Field and Campus conditions.
  source: Results, MMN time-window, paragraph 1; Figure 4, left column; Table 1, stimulus by environ
  quote: the magnitude of this difference was greatest in the Lab condition, and reduced in the other
    two conditions
  statistics:
  - about: stimulus by environment interaction
    test: Type II Wald chi-square test, linear mixed-effects model
    statistic: χ2(2) = 799.65
    p: 0.001
    p_relation: "<"
    n: 36 participants
  criterion: From the MMN model (E3). Reproduced when the stimulus by environment term has p < 0.05
    and, in both tasks, the estimated standard minus deviant difference is larger in Lab than in
    Field and than in Campus. Partially reproduced when the term is significant but the order
    holds in one task only.
  depends_on:
  - table1-mmn-three-way-interaction
- id: fig4-mmn-reduction-from-standards
  statement: The smaller MMN while walking came mainly from responses to standard tones, which were
    significantly less positive in Field and Campus than in the Lab in both tasks, while deviant
    responses stayed similar.
  source: Results, MMN time-window, paragraph 1; Figure 4, left column; Discussion, paragraph 7
  quote: This diminution was predominantly driven by the modulation of cortical responses to standard
    stimuli, which were less positive-going in the Field and Campus conditions compared to the
    corresponding Lab condition, irrespective of task instructions (all p adj < 0.001) ... deviants,
    by contrast, evoked similar voltage levels irrespective of environmental or task condition
  statistics:
  - about: standards, Lab against Field and Lab against Campus, each task
    test: post-hoc pairwise contrast of estimated marginal means
    p: 0.001
    p_relation: "<"
    corrected: Tukey
    n: 36 participants
  criterion: Contrasts from the MMN model (E3) as in E4. Reproduced when standards are less positive in
    Field and in Campus than in Lab at adjusted p < 0.05 in both tasks (four contrasts), and in each
    of the four the change for standards is larger in magnitude than the matching change for
    deviants. Partially reproduced when the four contrasts are significant but the comparison with
    deviants fails, or when two or three of the four contrasts hold. The paper gives no test for
    the similarity of deviants, so their contrasts are reported and do not decide. Open is the
    Tukey family (E4, readings a and b).
  depends_on:
  - table1-mmn-three-way-interaction
- id: mmn-counting-effect-differs-from-field
  statement: Counting increased the deviant to standard difference in the MMN window in the Lab
    relative to the Field, and in the Campus relative to the Field.
  source: Results, MMN time-window, paragraph 2
  quote: sequential interaction contrasts revealed that counting accentuated the difference between
    standard and deviant responses in the Lab condition relative to the Field condition ( p adj =
    0.028). A similar effect was noted for the Campus relative to the Field condition, on account of
    the increased difference between stimulus responses when participants counted deviants ( p adj =
    0.038)
  statistics:
  - about: stimulus by task contrast, Lab against Field
    test: sequential interaction contrast of estimated marginal means
    p: 0.028
    corrected: Sidak
    n: 36 participants
  - about: stimulus by task contrast, Campus against Field
    test: sequential interaction contrast of estimated marginal means
    p: 0.038
    corrected: Sidak
    n: 36 participants
  criterion: From the MMN model (E3), the contrast (standard minus deviant) in Count minus the same in
    Ignore, compared between Lab and Field and between Campus and Field, Sidak-corrected (E4) over
    these two contrasts, the only ones the paper reports for this window. Reproduced when both are
    positive (Lab above Field, Campus above Field) at adjusted p < 0.05; partially reproduced when
    one is.
  depends_on:
  - table1-mmn-three-way-interaction
- id: table1-p3-three-way-interaction
  statement: Mean voltage in the P3 window showed a significant three-way interaction between
    stimulus, task and environment.
  source: Results, P3 time-window, paragraph 1; Table 1
  quote: Type II Wald tests revealed a significant three-way interaction between stimulus, task, and
    environment for the P3 model (χ 2 (2) = 33.40, p < 0.001
  statistics:
  - test: Type II Wald chi-square test, linear mixed-effects model
    statistic: χ2(2) = 33.40
    p: 0.001
    p_relation: "<"
    n: 36 participants, 31 channels
  criterion: Preprocessing, sample and P3 model as in E1, E2 and E3. Reproduced when the stimulus
    by task by environment term has p < 0.05, not reproduced otherwise. The other terms of Table 1
    and the coefficients of Table 2 are reported beside the paper's. Open details are those of E1.
- id: fig4-p3-present-in-five-cells
  statement: In the P3 window, responses to deviants and standards differed significantly in every
    combination of task and environment other than Ignore in the Campus condition.
  source: Results, P3 time-window, paragraph 2; Figure 4, right column
  quote: Pairwise comparisons of the difference in responses to standards and deviants were significant
    across all factorial combinations of Task and Environment (all p adj < 0.038), with the exception
    of the Ignore task in the Campus condition
  statistics:
  - about: deviant against standard, the five other task by environment cells
    test: post-hoc pairwise contrast of estimated marginal means
    p: 0.038
    p_relation: "<"
    corrected: Tukey
    n: 36 participants
  criterion: Contrasts from the P3 model (E3) as in E4. Reproduced when deviants are more positive than
    standards at adjusted p < 0.05 in all five cells (Lab and Field in both tasks, Campus in Count);
    partially reproduced when in three or four. The Campus and Ignore cell is judged in
    fig4-p3-absent-campus-ignore. Open is the Tukey family (E4, readings a and b).
  depends_on:
  - table1-p3-three-way-interaction
- id: fig4-p3-absent-campus-ignore
  statement: In the P3 window, responses to deviants and standards did not differ significantly when
    tones were ignored in the Campus condition.
  source: Results, P3 time-window, paragraph 2; Figure 4, right column
  quote: with the exception of the Ignore task in the Campus condition ( p adj = 0.588)
  statistics:
  - about: deviant against standard, Ignore task, Campus
    test: post-hoc pairwise contrast of estimated marginal means
    p: 0.588
    corrected: Tukey
    n: 36 participants
  criterion: A claim of absence, judged on the paper's test, the Tukey-corrected contrast from the P3
    model (E3) with the family of all 12 cells (E4, reading a), the one the printed p-value fits.
    Reproduced when adjusted p >= 0.05, not reproduced when below. Give the difference in uV and its
    confidence interval either way. The contrast within its own cell (reading b, no correction)
    is shown as a variant, as Table 2 implies that the absence rests on the correction (about 2.15
    standard errors, p near 0.03 uncorrected).
  depends_on:
  - table1-p3-three-way-interaction
- id: fig4-p3-decreases-lab-field-campus
  statement: The deviant to standard difference in the P3 window became progressively smaller from Lab
    to Field to Campus in both tasks.
  source: Results, P3 time-window, paragraph 2; Figure 4, right column
  quote: Sequential interaction contrasts revealed that the difference between stimulus responses
    became progressively smaller from Lab, to Field, to Campus conditions in both task manipulations
    (all p adj < 0.001)
  statistics:
  - about: stimulus difference, Lab against Field and Field against Campus, each task
    test: sequential interaction contrast of estimated marginal means
    p: 0.001
    p_relation: "<"
    corrected: Sidak
    n: 36 participants
  criterion: From the P3 model (E3), the deviant minus standard difference compared between Lab and
    Field and between Field and Campus within each task, Sidak-corrected (E4). Reproduced when
    all four contrasts show a decrease at adjusted p < 0.05; partially reproduced when two or three
    do. Open is the Sidak family (E4, readings a, the four contrasts together, and b, two per task).
  depends_on:
  - table1-p3-three-way-interaction
- id: fig4-p3-counting-amplifies
  statement: Counting increased the deviant to standard difference in the P3 window in each environment.
  source: Results, P3 time-window, paragraph 2; Figure 4, right column
  quote: Counting served to increase the difference between stimulus responses (i.e. amplify the
    magnitude of the P3 effect) in each environmental condition (all p adj < 0.001)
  statistics:
  - about: stimulus by task contrast, each environment
    test: interaction contrast of estimated marginal means
    p: 0.001
    p_relation: "<"
    corrected: Sidak
    n: 36 participants
  criterion: From the P3 model (E3), the deviant minus standard difference in Count minus that in
    Ignore, within each environment, Sidak-corrected (E4). Reproduced when it is positive at
    adjusted p < 0.05 in all three; partially reproduced when in two. Open is the Sidak family (E4,
    readings a, the three contrasts together, and b, one per environment).
  depends_on:
  - table1-p3-three-way-interaction
- id: fig4-p3-counted-deviants-stronger-lab-field
  statement: Task differences in the P3 window came mainly from deviant tones, which evoked
    significantly stronger positivities when counted than when ignored in the Lab and the Field.
  source: Results, P3 time-window, paragraph 3; Figure 4, right column
  quote: differences between the Count and Ignore tasks in the P3 time-window were primarily driven by
    modulations of deviant tone processing. Deviant stimuli elicited significantly stronger
    positivities in both the Lab and Field conditions when being counted as opposed to being ignored
    (all p adj < 0.001)
  statistics:
  - about: deviants, Count against Ignore, Lab and Field
    test: post-hoc pairwise contrast of estimated marginal means
    p: 0.001
    p_relation: "<"
    corrected: Tukey
    n: 36 participants
  criterion: Contrasts from the P3 model (E3) as in E4. Reproduced when deviants are more positive in
    Count than in Ignore at adjusted p < 0.05 in Lab and in Field, and in both the task difference is
    larger in magnitude for deviants than for standards. Partially reproduced when the contrast
    holds in one of the two, or in both without the comparison with standards. Open is the Tukey
    family (E4, readings a and b).
  depends_on:
  - table1-p3-three-way-interaction
- id: fig4-p3-counted-deviants-same-campus
  statement: In the Campus condition, counted and ignored deviants did not differ significantly in the
    P3 window.
  source: Results, P3 time-window, paragraph 3; Figure 4, right column
  quote: Counted and ignored deviants did not significantly differ from one another in the Campus
    condition ( p adj = 0.999)
  statistics:
  - about: deviants, Count against Ignore, Campus
    test: post-hoc pairwise contrast of estimated marginal means
    p: 0.999
    corrected: Tukey
    n: 36 participants
  criterion: A claim of absence, judged on the paper's test, the Tukey-corrected contrast from the P3
    model (E3) with the family of all 12 cells (E4, reading a, the one the printed p-values
    support). Reproduced when adjusted p >= 0.05, not reproduced when below. Give the difference in uV
    and its confidence interval either way, and the contrast without correction as a variant.
  depends_on:
  - table1-p3-three-way-interaction
- id: p3-standards-less-negative-walking
  statement: Standard tones evoked less negative potentials in the P3 window in the walking conditions
    than in the Lab.
  source: Discussion, paragraph 7; Figure 4, right column
  quote: Analogously, standard stimuli evoked less-negative potentials in the P3 time-window during the
    walking conditions compared to the lab
  criterion: Estimated marginal means of the P3 model (E3). The paper reports no test for this, so it is judged
    on the estimates. Reproduced when the standard's estimate is less negative in Field and in Campus
    than in Lab in both tasks (four comparisons); partially reproduced when in two or three. The
    Tukey-corrected contrasts (E4) are reported and do not decide.
  depends_on:
  - table1-p3-three-way-interaction
- id: tables1-midline-topography
  statement: Along the midline, the difference between standards and deviants was largest at Cz and
    smallest at Oz in both the MMN and the P3 windows.
  source: Supplementary Table S1; Supplementary Figures S7 and S8
  inferred: Read from the stimulus by channel coefficients of Supplementary Table S1 (added to the
    stimulus coefficient; Pz is minus the sum of the other three). No sentence of the paper states it;
    the main text only refers to the supplement for these models.
  statistics:
  - about: MMN window, stimulus[S.Standard] by channel Cz, estimate 0.14
    test: linear mixed-effects model coefficient, Satterthwaite degrees of freedom
    statistic: t = 9.08
    p: 0.001
    p_relation: "<"
    n: 36 participants, 572,291 observations
  - about: MMN window, stimulus[S.Standard] by channel Oz, estimate -0.21
    test: linear mixed-effects model coefficient, Satterthwaite degrees of freedom
    statistic: t = -12.42
    p: 0.001
    p_relation: "<"
  - about: P3 window, stimulus[S.Standard] by channel Cz, estimate -0.17
    test: linear mixed-effects model coefficient, Satterthwaite degrees of freedom
    statistic: t = -13.91
    p: 0.001
    p_relation: "<"
  - about: P3 window, stimulus[S.Standard] by channel Oz, estimate 0.23
    test: linear mixed-effects model coefficient, Satterthwaite degrees of freedom
    statistic: t = 17.82
    p: 0.001
    p_relation: "<"
  criterion: Data as in E1 and E2, electrodes Fz, Cz, Pz and Oz. Models as in E3 with channel as a
    fixed effect in full interaction with stimulus, task and environment, and no random intercept for channel.
    By-participant random slopes, from the random effects of Table S1, are environment (MMN), and stimulus,
    environment and channel (P3). Reproduced when, in both windows, the stimulus difference is
    largest in magnitude at Cz and smallest at Oz, and the stimulus by Cz and stimulus by Oz
    coefficients have the signs of Table S1 at p < 0.05. Partially reproduced when this holds in one
    window.
- id: table3-step-time-faster-campus
  statement: Mean step-time depended on environment, being 18 ms shorter in the Campus than in the
    Field condition.
  source: Results, Gait parameters, paragraph 1; Tables 3 and 4
  quote: Type II Wald tests revealed a significant main effect of environmental condition on both mean
    step-time and step-time variability (see Table 3 ). On average, step time was 18 ms faster, and
    evinced greater variability, in the Campus condition
  statistics:
  - test: Type II Wald chi-square test, linear mixed-effects model, main effect of environment
    statistic: χ2(1) = 16.38
    p: 0.001
    p_relation: "<"
    n: 39 participants, 156 observations
  expected:
  - quantity: mean step-time, Field minus Campus (twice the coefficient of 9.00; the tolerance is
      twice its standard error of 2.22, the paper's own uncertainty)
    value: 18
    tolerance: 4.44
    unit: ms
  criterion: Measures as in G1, model as in G2. Reproduced when the environment term has p < 0.05 and
    the Field minus Campus difference is within tolerance; partially reproduced when the term is
    significant with Campus shorter but the size is outside it. Open are the treatment of long
    intervals and the scaling of the median average deviation (G1, two readings each).
- id: table3-step-time-variability-higher-campus
  statement: Step-time variability depended on environment, being greater in the Campus than in the
    Field condition.
  source: Results, Gait parameters, paragraph 1; Tables 3 and 4
  quote: On average, step time was 18 ms faster, and evinced greater variability, in the Campus
    condition
  statistics:
  - test: Type II Wald chi-square test, linear mixed-effects model, main effect of environment
    statistic: χ2(1) = 7.25
    p: 0.007
    n: 39 participants, 156 observations
  criterion: Natural log of step-time variability as in G1, model as in G2. Reproduced when the environment term has
    p < 0.05 with Campus above Field, not reproduced otherwise. Open are the measure of variability
    (variance or SD, which give the same test), the treatment of long intervals, and the scaling of
    the median average deviation (G1).
- id: table3-no-task-effect-on-gait
  statement: Task instruction (Count or Ignore) had no significant effect on mean step-time or on
    step-time variability.
  source: Results, Gait parameters, paragraph 1; Table 3
  quote: Conversely, there was no significant effect of task instruction on these gait parameters
  statistics:
  - about: mean step-time
    test: Type II Wald chi-square test, linear mixed-effects model, main effect of task
    statistic: χ2(1) = 0.32
    p: 0.57
    n: 39 participants, 156 observations
  - about: step-time variability
    test: Type II Wald chi-square test, linear mixed-effects model, main effect of task
    statistic: χ2(1) = 0.51
    p: 0.475
    n: 39 participants, 156 observations
  criterion: A claim of absence, judged on the paper's test, the Type II Wald test of task in the two
    models of G2. Reproduced when p >= 0.05 in both, partially reproduced when in one, not
    reproduced when in neither. Give the Count minus Ignore differences with confidence intervals.
    Open details as in the two environment claims (G1).
  depends_on:
  - table3-step-time-faster-campus
  - table3-step-time-variability-higher-campus
- id: table3-no-task-by-environment-on-gait
  statement: The effect of environment on step-time was not modulated by task instruction, and Table 3
    shows the same for step-time variability.
  source: Results, Gait parameters, paragraph 1; Table 3
  quote: The effect of environmental condition on step-time was not modulated by task instruction
  statistics:
  - about: mean step-time
    test: Type II Wald chi-square test, linear mixed-effects model, task by environment
    statistic: χ2(1) = 1.61
    p: 0.205
    n: 39 participants, 156 observations
  - about: step-time variability
    test: Type II Wald chi-square test, linear mixed-effects model, task by environment
    statistic: χ2(1) = 0.18
    p: 0.673
    n: 39 participants, 156 observations
  criterion: A claim of absence, judged on the paper's test, the Type II Wald test of task by
    environment in the two models of G2. Reproduced when p >= 0.05 in both, partially reproduced when
    for mean step-time only, not reproduced when the mean step-time interaction is significant. Give
    the interaction estimates with confidence intervals. Open details as in the two environment
    claims (G1).
  depends_on:
  - table3-step-time-faster-campus
  - table3-step-time-variability-higher-campus
E
python3 tools/claims_check.py claims/liebherr-2021.yaml paper/10.1038-s41598-021-01772-8.txt
grep -nE "—|–|[Rr]ather" claims/liebherr-2021.yaml
python3 -c "
import yaml;c=yaml.safe_load(open('claims/liebherr-2021.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')])"
git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/liebherr-2021.yaml` with 25 claims. The checker reports 0 problems: every quote is found word for word, and the schema and p-values pass. Nothing is committed.

**Text read**
- **Main text:** the PubMed Central full text (PMC8595363), with Methods, tables and legends.
- **Supplement:** the docx, with Figures S1 to S8 and Table S1.
- **Not supplied:** the images of Figures 1 to 4. I read their legends and the Results instead, and took no values from any figure.
- **Code not read:** the paper's code is only inside ds003620, whose files a reader may not open. The file says so, and tells the author to follow that code wherever it settles an open detail.

**Claims**

| | Number |
|---|---|
| With a quote | 24 |
| Marked `inferred` (from Table S1, no sentence states it) | 1 |
| With statistics | 20 |
| With a criterion | 25 |
| With expected values | 2 |

The claims cover behaviour (3), grand averages (3), the MMN window (5), the P3 window (8), midline channels (1), and gait (5, counting the step-time and variability effects separately from the two absence claims) — see the correction below.

**Details the paper leaves open, with the readings named**
- **Count outliers:** the count is normalized as a ratio to, or a difference from, the presented deviants.
- **EEG preprocessing:** three details are not given.
  - Manual trigger editing has no stated rule.
  - The artifact subspace reconstruction window criterion is either off or the default.
  - The ICA seed is missing, so any fixed seed is used.
  - The deposited preprocessed data may settle all three.
- **Tukey family:** all 12 cells, or within each cell. The printed p-values support all 12.
- **Sidak family:** all contrasts together, or per level.
- **Step-time variability:** log variance or log SD. Both give the same tests, and the intercept fits variance.
- **Gait intervals:** long intervals are kept, or those spanning block breaks are dropped. The median deviation is raw or scaled.
- **Topographies:** the centro-parietal set, where the MMN difference was read, and how the walking conditions or tasks are combined. The paper gives no numerical rule for these visual findings, so the rules in those three criteria restate its words.

**Weak point in the paper:** the missing P3 effect for ignored tones on campus (p = 0.588) appears to rest on the Tukey correction. Table 2 implies about p = 0.03 uncorrected. The criterion uses the paper's test and shows the uncorrected contrast as a variant.

**Missing from the paper**
- Mean counts are not given as numbers, so the count claims rest on tests alone.
- There is no test for deviants staying similar across environments (MMN), or for standards being less negative while walking (P3). The first is reported without deciding its claim; the second is judged on the estimates.

**Correction to the breakdown above:** gait has 4 claims, and the P3 window has 9 with the standards claim included.

## End of run

25 turns, 3 minutes, $1.45 at API prices, result: success.
