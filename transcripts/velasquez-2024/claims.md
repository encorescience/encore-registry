# velasquez-2024 · claims · run 52081679523

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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
ls -la paper claims tools; wc paper/*.txt; grep -n '^#' docs/protocol.md; wc claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls tools | head -80; ls claims | grep -i velas; wc paper/*.txt; grep -n '^#' docs/protocol.md; wc claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 43,
 "limit": 156
}
```

```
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
60	
61	Read the code the paper links to before writing criteria. Say what it holds,
62	and record the repository and commit read. Where the Methods leave a choice
[... 136 more lines not kept]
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
 "file_path": "paper/10.3389-fnhum.2024.1384179.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; ls papers | head; grep -rl "22553919" --include=*.yaml --include=*.json --include=*.md --include=*.csv . | head; grep -l "archive: zenodo" claims/*.yaml | head -3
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
[... 349 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/f.py <<'E'
def F(a,sa,b,sb,n1=11,n2=12):
    p=((n1-1)*sa*sa+(n2-1)*sb*sb)/(n1+n2-2); return (a-b)**2/(p*(1/n1+1/n2))
R={'Simon effect':(44.89,16.98,61.0,17.7),'Stroop effect':(159,53.96,163.1,58.5),
'S N1 MA cz':(.665073,.913667,-.259801,.647009),'S N1 MA fz':(.490712,.854997,.049467,.969421),'S N1 MA pz':(.48885,.941288,-.38121,.778039),
'St N1 MA cz':(.228654,.763422,-.448753,.538498),'St N1 MA fz':(.423252,1.05129,-.582226,.640208),'St N1 MA pz':(.231818,.610766,-.122923,.644624),
'S N450 MA cz':(2.782161,1.522798,1.527755,.955097),'S N450 MA fz':(1.861863,1.222829,.772456,2.096688),'S N450 MA pz':(2.40424,1.256331,1.164052,1.06867),
'St N1 PA cz':(.360905,1.522102,-.932771,.967979),'St N1 PA fz':(-.064266,1.872263,-1.059986,.984131),
'S N1 PA cz':(.695055,1.544553,-.652656,1.269747),'S N1 PA pz':(.711225,1.30737,-.647788,1.363595),'S N450 PA cz':(4.518422,1.769361,2.02502,3.077767),
'S N450 lat pz':(485.0909,46.28,502.1818,53.28),'S P3 lat pz':(336.36,35.72,345.27,22.63)}
for k,v in R.items(): print(k, round(F(*v),2), round(F(*v,11,11),2))
from math import sqrt
print('unpaired simon/stroop approx')
E
python3 $TMPDIR/f.py
curl -s -m 30 https://zenodo.org/api/records/22553919 | python3 -c "
import json,sys;m=json.load(sys.stdin)['metadata'];print(m['title'],'\n',m.get('description'),m.get('related_identifiers'))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat papers/datasets/velasquez-2024.yaml; f=$(ls -t claims/*2026.yaml | head -1); head -40 $f; grep -L "^dataset:" claims/*.yaml | wc -l
grep -n -i "tolerance.*standard error\|standard error.*tolerance\|as the tolerance" claims/*.yaml | head -5
python3 - <<'E'
try:
    from scipy.stats import f,t
except ImportError: raise SystemExit("no scipy")
for F in (6.92,.04,6.8,6.913,.83,6.55,7.43,2.19,6.54,5.71,2.23,4.89,5.0,7.41,12.23,9.14):
    print(F,'df21',round(f.sf(F,1,21),4),'df84',round(f.sf(F,1,84),4),'df42',round(f.sf(F,1,42),4))
print('F2.68 df42',f.sf(2.68,1,42),'F4.85',f.sf(4.85,1,42),'F5.92',f.sf(5.92,1,42),f.sf(5.92,1,21))
print('6.91',f.sf(6.91,1,84),'4.35',f.sf(4.35,1,84))
for x in (3.38,6.47): print(x,2*t.sf(x,22),2*t.sf(x,44))
E
```

```
Exit code 1
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3389/fnhum.2024.1384179
title: Music training is related to late ERP modulation and enhanced performance during Simon task but
  not Stroop task
datasets:
- archive: zenodo
  id: '22553919'
  relation: primary
# Claims for Aliyam Veetil Zynudheen, Nicolaidou, Groh, Dürr, Rössler & Strube-Bloss (2026),
# Frontiers in Physiology, "Form informs function: innervation patterns of projection neurons
# correspond to response profiles of mushroom body output neurons during olfactory-visual
# integration", doi:10.3389/fphys.2026.1898182, on dandiset 002133.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13531775; main
# text, Methods, figure legends; the article carries a correction note saying the changes do not
# touch the scientific content), the text of the publisher's PDF for the displayed equations the
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
from math import lgamma,exp,pi,sqrt,log
def p(F,d):
    t=sqrt(F);c=exp(lgamma((d+1)/2)-lgamma(d/2))/sqrt(d*pi);N=20000;h=t/N
    g=lambda x:c*(1+x*x/d)**(-(d+1)/2)
    s=g(0)+g(t)+sum((4 if i%2 else 2)*g(i*h) for i in range(1,N)); return 1-2*s*h/3
for F in (6.92,.04,6.8,6.913,.83,6.55,7.43,2.19,6.54,5.71,2.23,4.89,5.0,7.41,12.23,9.14,2.68,4.85,5.92,6.91,4.35,1.62,3.55,5.897,4.825):
    print(F,*[f"df{d} {p(F,d):.4f}" for d in (20,21,42,84)])
n=23
for nm,a in {'Simon':((390.9,43.2,391.66,56.8),(436.55,64.08,452,58.1)),'Stroop':((633.95,60.36,657.3,82.6),(793.55,83.53,820.4,127.4))}.items():
    ms=[]
    for m1,s1,m2,s2 in a:
        m=(11*m1+12*m2)/23; v=(10*s1*s1+11*s2*s2+11*(m1-m)**2+12*(m2-m)**2)/22; ms.append((m,v))
    d=ms[0][0]-ms[1][0]; print(nm,'unpaired t',d/sqrt((ms[0][1]+ms[1][1])/23), 'diff',d)
for d in (22,44): print(d,p(3.38**2,d),p(6.47**2,d))
E
```

```
6.92 df20 0.0160 df21 0.0156 df42 0.0119 df84 0.0101
0.04 df20 0.8435 df21 0.8434 df42 0.8424 df84 0.8420
6.8 df20 0.0168 df21 0.0164 df42 0.0126 df84 0.0108
6.913 df20 0.0161 df21 0.0157 df42 0.0119 df84 0.0102
0.83 df20 0.3731 df21 0.3726 df42 0.3675 df84 0.3649
6.55 df20 0.0187 df21 0.0183 df42 0.0142 df84 0.0123
7.43 df20 0.0130 df21 0.0127 df42 0.0093 df84 0.0078
2.19 df20 0.1545 df21 0.1538 df42 0.1464 df84 0.1427
6.54 df20 0.0188 df21 0.0183 df42 0.0142 df84 0.0123
5.71 df20 0.0268 df21 0.0263 df42 0.0214 df84 0.0191
2.23 df20 0.1510 df21 0.1502 df42 0.1428 df84 0.1391
4.89 df20 0.0388 df21 0.0382 df42 0.0325 df84 0.0297
5.0 df20 0.0369 df21 0.0363 df42 0.0307 df84 0.0280
7.41 df20 0.0131 df21 0.0128 df42 0.0094 df84 0.0079
12.23 df20 0.0023 df21 0.0021 df42 0.0011 df84 0.0008
9.14 df20 0.0067 df21 0.0065 df42 0.0043 df84 0.0033
2.68 df20 0.1173 df21 0.1165 df42 0.1091 df84 0.1054
4.85 df20 0.0395 df21 0.0390 df42 0.0332 df84 0.0304
5.92 df20 0.0245 df21 0.0240 df42 0.0193 df84 0.0171
6.91 df20 0.0161 df21 0.0157 df42 0.0119 df84 0.0102
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/velasquez-2024.yaml <<'E'
# Claims for Velasquez et al. (2024), Frontiers in Human Neuroscience, "Music training is related to
# late ERP modulation and enhanced performance during Simon task but not Stroop task",
# doi:10.3389/fnhum.2024.1384179. Its data are in Zenodo record 22553919.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record, as the open access JATS text from Europe PMC (PMC11070544;
# main text, Methods, figure legends, Table 1), with both supplementary files flattened into the
# same text: Table_1.xlsx (Supplementary Table 1: mean and SD of every ERP measure by group, site,
# component and task, sheets "Comparison Waves" and "Difference waves") and Table_2.docx (tables
# captioned Table 2 and Table 3: hemispheric analyses at F7 and F8). No PDF was supplied, so the
# figures were not seen and nothing below is read from a figure.
#
# Code read. None. The paper links no code. It names BrainVision Analyzer 2.2.0 and R 4.2.1.
#
# Dataset. Only the title and description on the archive were read ("Stroop and Simon tasks in
# Musicians and Non-Musicians EEG dataset"; "Dataset used in Velasquez et al., 2024 recording EEG
# activity in musicians and non-musicians during Stroop and Simon tasks."). No data or file was
# looked at.
#
# Data the paper used, as it reports them. 33 participants recorded, 10 removed "due to excessive
# noise in EEG signals and missing data", 23 analysed (16 female, 7 male, age 19.2 +/- 1.5). Groups
# by years of formal instrument training, split at the median of 2 years: low training n = 12
# (0.3 +/- 0.4 years), high training n = 11 (5.86 +/- 3.5 years). Supplementary Table 1 calls them
# nm and mus. Each participant did both tasks in counterbalanced order, five blocks of 120 trials
# each, 80% congruent and 20% incongruent. Stroop: one of four colour words in one of four ink
# colours, respond to the ink. Simon: H (leftmost button) or N (rightmost button) on the left or
# right of fixation. EEG: 32 active electrodes, 10-20 layout, reference FCz, 500 Hz. Other measured
# variables: reaction time, response accuracy, Gold-MSI questionnaire scores, years of training.
#
# Methods common to the behavioural claims (section 2.4.1). For each participant, task and
# congruency condition, the mean reaction time of correct trials. The Stroop or Simon effect is the
# incongruent mean minus the congruent mean. No reaction time trimming is described, so none is
# applied. Practice trials are described apart from the experimental blocks and are left out.
#
# Methods common to the ERP claims (sections 2.3 and 2.4.2). Correct trials only; band-pass 0.1 to
# 30 Hz; reference to the average of the mastoids; segments from -100 to 800 ms around stimulus
# onset; baseline -100 to 0 ms; visual artifact inspection; ICA correction of eye blinks. Averages
# per participant, task and condition; the difference wave is incongruent minus congruent. Sites
# Cz, Fz, Pz (F7 and F8 for hemispheres). Windows: N100 90 to 120 ms, P200 170 to 240 ms, P300 320
# to 380 ms, N450 450 to 530 ms. Mean amplitude is the mean in the window. The groups are compared
# by an ANOVA with F(1,21), which for a difference wave is a one-way ANOVA on training group, one
# test per task, component, site and measure. Significance is p < 0.05 (Figure 1 legend).
#
# Details the paper leaves open, shared by the claims whose criterion names their letter.
#   G. Group membership. How a participant at exactly 2 years is placed is not said. Readings:
#      (G1) high is 2 years or more; (G2) high is more than 2 years. The one that gives 12 low and
#      11 high is the paper's; if the dataset carries the paper's own labels, those are used. The 10
#      removed participants are not identified; the test is on the 23 the paper analysed.
#   E. Preprocessing. Not given: filter type, order and slope, the names of the mastoid channels,
#      the ICA components removed, the segments rejected by eye. If the dataset holds the authors'
#      processed segments or averages, these are used. Otherwise the steps are applied in the
#      order given above and a standard filter, blink-component rule and rejection rule are chosen,
#      each stated as an assumption. No minimum number of trials is given and none is applied.
#   P. Peak rule. The Methods say peaks are "the local maximum and minimum within the time windows"
#      and do not say which is taken for a difference wave. Readings: (P1) the polarity the
#      component is named for, minimum for N100 and N450, maximum for P200 and P300; (P2) the
#      extreme of largest absolute value, with its sign. Supplementary Table 1 fits P2 better for
#      difference waves (mean N450 peaks in the Simon task are positive, mean P300 peaks negative).
#      Latency is the time of the same peak. If a window has no local extremum, the largest sample
#      in the stated sense is taken (a standard choice).
#   W. Peak window for single-condition waves. The Methods give the windows above, but the mean
#      N450 latencies of the congruent and incongruent waves in Supplementary Table 1 (about 419 to
#      474 ms) lie mostly before 450 ms, so other windows must have been used there. No other window
#      is stated. The stated windows are the test; the disagreement is recorded.
#   S. Slope. A linear regression of amplitude on time "from the point of initial deflection to the
#      ERP peak". The point is not defined. Readings: (S1) the start of the component's window; (S2)
#      the last local extremum of opposite polarity before the peak.
#   A. Area under the curve. "using the trapezoid rule", over the component's window. Readings:
#      (A1) of the absolute amplitude; (A2) of the signed amplitude. All means in Supplementary
#      Table 1 are positive, N100 included, which fits A1 better.
#   M. Correction for multiple comparisons. The Results name Bonferroni-Holm for error rates and
#      for the hemispheric tests; the midline tests print "q" with no method or family. The q values
#      of the mean amplitude tests equal Benjamini-Hochberg values over the three sites of one
#      component and task (0.017 and 0.016 give 0.026); those of peak amplitude and latency do not.
#      The supplement's corrected values at midline sites are mostly three times p, and at F7 and F8
#      in difference waves four times p. So a claim that a difference exists is judged on the
#      printed test's p < 0.05, with Benjamini-Hochberg and Holm values over three sites shown
#      beside it. A claim of absence at midline sites is judged after Holm correction over the three
#      sites, the correction the paper names, with uncorrected p shown.
#   N. Sample of the Simon difference waves. The paper gives n = 12 and 11, F(1,21). The low group's
#      mean latencies in the Simon difference-wave table are all multiples of 1/11 ms (93.8181...,
#      485.0909...), as if one low-training participant were missing there; in the Stroop table
#      they fit 12. Readings: (N1) all 23; (N2) 22, only if one low-training participant has no
#      usable Simon data. Which one is not said.
#
# Inconsistencies in the paper, recorded so that they are not taken for failures of the data.
#   - N450 mean amplitude, Simon, Cz: the Results print F = 6.55, p = 0.018, q = 0.027, identical to
#     the N100 Stroop Cz test; Supplementary Table 1 prints F = 5.71, p = 0.026, q = 0.04, and its
#     means and SDs give 5.71 with n = 11 and 12.
#   - N450 latency, Simon, Pz: F = 7.41 is printed, but the means and SDs in Supplementary Table 1
#     (485.1 +/- 46.3 and 502.2 +/- 53.3 ms) give F of about 0.7.
#   - Simon effect by group: F = 6.92 is printed; Table 1's means, with +/- read as SD, give about
#     4.9 (p still below 0.05). N100 peak amplitude, Stroop, Fz: 5.00 printed, about 2.6 from the
#     table; Cz: 4.89 printed, about 6.0 from the table.
#   - The Discussion (paragraph 1) places the N100 Simon effect at Fz and Pz; the Results, the
#     abstract and section 4.2 say Cz and Pz, which is followed here.
#   - Section 4.4 says years of training were associated with the Simon effect. No test other than
#     the group comparison is reported, so this is read as a restatement of simon-effect-group.
#
# Tolerances. The paper prints SDs between participants. The tolerance of a group mean is the
# standard error from that SD (SD over the square root of 11 or 12), the paper's own uncertainty of
# the mean. Table 1 does not label its +/-; it is read as SD, as in the supplement.
schema_version: 2
paper: doi:10.3389/fnhum.2024.1384179
claims:
- id: simon-effect-overall
  statement: Across all participants, responses in the Simon task are slower on incongruent than on
    congruent trials.
  source: Results, 3.1 Behavioral results, paragraph 1
  quote: Across all participants, incongruent trials were significantly slower than congruent trials for
    both Stroop ( t = −6.47, p < 0.001) and Simon ( t = −3.38, p < 0.001)
  statistics:
  - test: t-test
    statistic: t = -3.38
    p: 0.001
    p_relation: "<"
    n: 23 participants
  criterion: Per participant, mean reaction time of correct trials by condition (section 2.4.1). The
    paper does not say whether the t-test is paired. Readings are (a) a paired t-test, or equally a
    one-sample test of the incongruent minus congruent difference, as section 2.4.1 words it; (b) an
    unpaired t-test of the 23 congruent against the 23 incongruent means, which Table 1 suggests, as
    its means and SDs give t of about -3.3. Two-sided. Reproduced when, under one reading, the
    incongruent mean is slower with p < 0.05. The t of both readings is shown beside -3.38, and
    whether p is below the printed bound of 0.001 is reported.
- id: stroop-effect-overall
  statement: Across all participants, responses in the Stroop task are slower on incongruent than on
    congruent trials.
  source: Results, 3.1 Behavioral results, paragraph 1
  quote: Across all participants, incongruent trials were significantly slower than congruent trials for
    both Stroop ( t = −6.47, p < 0.001)
  statistics:
  - test: t-test
    statistic: t = -6.47
    p: 0.001
    p_relation: "<"
    n: 23 participants
  criterion: As for simon-effect-overall, on the Stroop task, with the same two readings of the t-test
    (paired, or unpaired between the 23 congruent and 23 incongruent means). Two-sided. Reproduced
    when, under one reading, the incongruent mean is slower with p < 0.05. The t of both readings is
    shown beside -6.47, and whether p is below 0.001 is reported.
- id: simon-effect-group
  statement: The high-training group has a smaller Simon effect (incongruent minus congruent reaction
    time) than the low-training group, 44.89 against 61.0 ms.
  source: Results, 3.1 Behavioral results, paragraph 2; Figure 1A; Table 1
  quote: The high formal instrument training group had a significantly smaller Simon effect than the low
    training group [ F (1,21) = 6.92, p = 0.014]
  statistics:
  - test: ANOVA, training group
    statistic: F(1,21) = 6.92
    p: 0.014
    n: 11 high-training and 12 low-training participants
  expected:
  - quantity: Simon effect, high-training group mean
    value: 44.89
    tolerance: 5.12
    unit: ms
  - quantity: Simon effect, low-training group mean
    value: 61.0
    tolerance: 5.11
    unit: ms
  criterion: One-way ANOVA of the Simon effect on training group (section 2.4.1), groups by detail G.
    Reproduced when p < 0.05 with the smaller effect in the high-training group and both means are
    within tolerance. Partially reproduced when the test and its direction hold but a mean is outside
    tolerance. Not reproduced otherwise.
- id: stroop-effect-group
  statement: The Stroop effect does not differ between the high- and low-training groups (159 against
    163.1 ms).
  source: Results, 3.1 Behavioral results, paragraph 2; Figure 1B; Table 1
  quote: there was no significant difference between the two groups in the Stroop effect [ F (1,21) =
    0.04, p = 0.84]
  statistics:
  - test: ANOVA, training group
    statistic: F(1,21) = 0.04
    p: 0.84
    n: 11 high-training and 12 low-training participants
  expected:
  - quantity: Stroop effect, high-training group mean
    value: 159
    tolerance: 16.3
    unit: ms
  - quantity: Stroop effect, low-training group mean
    value: 163.1
    tolerance: 16.9
    unit: ms
  criterion: A claim of absence, judged on the paper's test, a one-way ANOVA of the Stroop effect on
    training group (section 2.4.1) at 0.05, groups by detail G. Reproduced when p is 0.05 or more, not
    reproduced when it is below. The group means are compared with the expected values and the size of
    the difference is given either way; a mean outside tolerance makes the outcome partial.
- id: error-rates-group
  statement: Error rates do not differ between the training groups in congruent or incongruent trials
    of either task after Bonferroni-Holm correction.
  source: Results, 3.1 Behavioral results, paragraph 2; Table 1
  quote: After Bonferroni-Holm correction for multiple comparisons, there were no significant differences
    in error rates between high and low training groups for either Stroop or Simon congruent or
    incongruent trials
  expected:
  - quantity: error rate, Simon congruent, low training
    value: 0.008
    tolerance: 0.002
  - quantity: error rate, Simon congruent, high training
    value: 0.004
    tolerance: 0.0015
  - quantity: error rate, Simon incongruent, low training
    value: 0.013
    tolerance: 0.0027
  - quantity: error rate, Simon incongruent, high training
    value: 0.005
    tolerance: 0.0018
  - quantity: error rate, Stroop congruent, low training
    value: 0.026
    tolerance: 0.0058
  - quantity: error rate, Stroop congruent, high training
    value: 0.03
    tolerance: 0.006
  - quantity: error rate, Stroop incongruent, low training
    value: 0.05
    tolerance: 0.0087
  - quantity: error rate, Stroop incongruent, high training
    value: 0.08
    tolerance: 0.0151
  criterion: A claim of absence. Per participant, the fraction of trials with an incorrect response in
    each task and condition, compared between groups (detail G) by one-way ANOVA, the test section
    2.4.1 names for group differences, with Bonferroni-Holm correction at 0.05. The paper names the
    correction but not the family; the four tests the sentence lists (two tasks by two conditions)
    are taken as the family. Reproduced when no corrected p is below 0.05, not reproduced when any is.
    A family of two within each task and the uncorrected p are shown as variants. Whether a trial
    with no response counts as an error is not said; the means are shown both ways and compared with
    the expected values, and the counting that fits them better is used for the test. Means outside
    tolerance under both make the outcome partial.
- id: reaction-time-group
  statement: Reaction times do not differ significantly between the training groups, although the
    high-training group is numerically faster.
  source: Discussion, 4.1, paragraph 1; Table 1
  quote: in the current study a significant difference in reaction time (RT) between the high and low
    training groups was not observed, although the high training group did show a numerically faster RT
  expected:
  - quantity: reaction time, Simon congruent, low training
    value: 391.66
    tolerance: 16.4
    unit: ms
  - quantity: reaction time, Simon congruent, high training
    value: 390.9
    tolerance: 13.0
    unit: ms
  - quantity: reaction time, Simon incongruent, low training
    value: 452.0
    tolerance: 16.8
    unit: ms
  - quantity: reaction time, Simon incongruent, high training
    value: 436.55
    tolerance: 19.3
    unit: ms
  - quantity: reaction time, Stroop congruent, low training
    value: 657.3
    tolerance: 23.8
    unit: ms
  - quantity: reaction time, Stroop congruent, high training
    value: 633.95
    tolerance: 18.2
    unit: ms
  - quantity: reaction time, Stroop incongruent, low training
    value: 820.4
    tolerance: 36.8
    unit: ms
  - quantity: reaction time, Stroop incongruent, high training
    value: 793.55
    tolerance: 25.2
    unit: ms
  criterion: A claim of absence. No test is printed. Section 2.4.1 gives ANOVA for group differences, so
    a one-way ANOVA on training group (detail G) of each participant's mean correct reaction time is
    run for each task and condition, at 0.05 uncorrected, as no correction is named for reaction time.
    Reproduced when none of the four has p < 0.05, the high-training mean is the lower in all four,
    and the means are within tolerance. Partially reproduced when no test is significant but the
    order or a mean fails. Not reproduced when any test is significant. A group by condition ANOVA
    per task is shown as a variant.
- id: gold-msi-no-relation
  statement: None of the Gold-MSI scales is significantly related to behavioural performance in the
    Stroop or Simon task.
  source: Results, 3.1 Behavioral results, paragraph 2; Discussion, 4.4
  quote: None of the calculated Gold-MSI scales yielded a significant relationship to either Stroop or
    Simon behavioral performance
  criterion: A claim of absence. The paper names neither the test, the scales calculated, nor the
    performance measure. The measure is the Stroop and the Simon effect, the only group measures of
    section 2.4.1. The scales are those section 2.2 lists (active engagement, perceptual abilities,
    singing abilities, emotional responses), scored as the Gold-MSI documentation it cites says, plus
    any other scale score the dataset gives. Two forms of test fit the wording, (a) Pearson
    correlation of scale and effect over the 23 participants and (b) an ANOVA of the effect between
    groups split at the scale's median, as the paper splits training. The Pearson correlation at p <
    0.05, uncorrected, is the test, as the word relationship fits it best, and (b) and a
    Bonferroni-Holm correction over the scales are shown as variants. Reproduced when no scale is
    significant for either task, not reproduced when any is. The choice of test is an assumption, and
    the largest correlation is given either way.
- id: condition-waves-no-group-difference
  statement: The congruent and the incongruent ERP waves themselves do not differ between the training
    groups, on any measure, in either task.
  source: Results, 3.2.1; Figure 2; Supplementary Table 1, sheet Comparison Waves
  quote: Across all measures, there were no significant differences between high- and low-musical
    training groups’ incongruent or congruent waves in either Stroop or Simon tasks
  criterion: A claim of absence. For each task, condition (congruent, incongruent), component (N100,
    P200, P300, N450), site (Cz, Fz, Pz) and measure (mean amplitude, peak amplitude, latency, slope,
    area under the curve), a one-way ANOVA on training group, the layout of Supplementary Table 1.
    Judged at 0.05 after Holm correction over the three sites (detail M), as the supplement lists a
    few uncorrected p below 0.05 with corrected values above it. Reproduced when no corrected p is
    below 0.05, not reproduced when any is; the number of tests below 0.05 with and without correction
    is reported. Details G, E, W, S and A apply. Peaks here take the component's own polarity (P1),
    which the signs in the supplement fit. The verdict uses S1 and A1; S2 and A2 are shown as
    variants. The group means are shown beside the supplement's.
- id: n100-mean-amplitude-simon
  statement: In the Simon task the N100 mean amplitude of the difference wave (incongruent minus
    congruent) is greater in the high- than the low-training group at Cz and Pz, but not at Fz.
  source: Results, 3.2.2.1 Mean amplitude, paragraph 1; Figure 3; Supplementary Table 1, sheet
    Difference waves
  quote: The N100 mean amplitude difference for the Simon task was greater for the high music-training
    group than the low music-training group at Cz [ F (1,21) = 6.8, p = 0.017, q = 0.026] and Pz [ F
    (1,21) = 6.913, p = 0.016, q = 0.026] but not at Fz [ F (1,21) = 0.83, p = 0.37]
  statistics:
  - about: Cz, uncorrected p (q = 0.026)
    test: ANOVA, training group
    statistic: F(1,21) = 6.8
    p: 0.017
    n: 11 high-training and 12 low-training participants
  - about: Pz, uncorrected p (q = 0.026)
    test: ANOVA, training group
    statistic: F(1,21) = 6.913
    p: 0.016
    n: 11 high-training and 12 low-training participants
  - about: Fz
    test: ANOVA, training group
    statistic: F(1,21) = 0.83
    p: 0.37
    n: 11 high-training and 12 low-training participants
  expected:
  - quantity: N100 mean amplitude difference, Simon, Cz, high training
    value: 0.665
    tolerance: 0.275
    unit: uV
  - quantity: N100 mean amplitude difference, Simon, Cz, low training
    value: -0.26
    tolerance: 0.187
    unit: uV
  - quantity: N100 mean amplitude difference, Simon, Pz, high training
    value: 0.489
    tolerance: 0.284
    unit: uV
  - quantity: N100 mean amplitude difference, Simon, Pz, low training
    value: -0.381
    tolerance: 0.225
    unit: uV
  criterion: Mean of the difference wave from 90 to 120 ms (section 2.4.2), one-way ANOVA on training
    group at each site. Details G, E, M and N apply. Reproduced when, under one reading of N, p < 0.05
    with the high-training mean larger (more positive) at both Cz and Pz, p is 0.05 or more at Fz, and
    the four means are within tolerance. Partially reproduced when the difference is significant in
    that direction at one or both of Cz and Pz but another part fails. Not reproduced when it is
    significant in that direction at neither.
- id: n100-mean-amplitude-stroop
  statement: In the Stroop task the N100 mean amplitude of the difference wave is greater in the high-
    than the low-training group at Cz and Fz, but not at Pz.
  source: Results, 3.2.2.1 Mean amplitude, paragraph 1; Figure 3; Supplementary Table 1, sheet
    Difference waves
  quote: The N100 mean amplitude difference for the Stroop task was greater for the high music-training
    group than the low music-training group at Cz [ F (1,21) = 6.55, p = 0.018, q = 0.027] and Fz [ F
    (1,21) = 7.43, p = 0.01, q = 0.027] but not Pz [ F (1,21) = 2.19, p = 0.15]
  statistics:
  - about: Cz, uncorrected p (q = 0.027)
    test: ANOVA, training group
    statistic: F(1,21) = 6.55
    p: 0.018
    n: 11 high-training and 12 low-training participants
  - about: Fz, uncorrected p (q = 0.027); Supplementary Table 1 prints p = 0.013
    test: ANOVA, training group
    statistic: F(1,21) = 7.43
    p: 0.01
    n: 11 high-training and 12 low-training participants
  - about: Pz
    test: ANOVA, training group
    statistic: F(1,21) = 2.19
    p: 0.15
    n: 11 high-training and 12 low-training participants
  expected:
  - quantity: N100 mean amplitude difference, Stroop, Cz, high training
    value: 0.229
    tolerance: 0.23
    unit: uV
  - quantity: N100 mean amplitude difference, Stroop, Cz, low training
    value: -0.449
    tolerance: 0.155
    unit: uV
  - quantity: N100 mean amplitude difference, Stroop, Fz, high training
    value: 0.423
    tolerance: 0.317
    unit: uV
  - quantity: N100 mean amplitude difference, Stroop, Fz, low training
    value: -0.582
    tolerance: 0.185
    unit: uV
  criterion: Mean of the difference wave from 90 to 120 ms (section 2.4.2), one-way ANOVA on training
    group at each site. Details G, E and M apply. Reproduced when p < 0.05 with the high-training mean
    larger (more positive) at both Cz and Fz, p is 0.05 or more at Pz, and the four means are within
    tolerance. Partially reproduced when the difference is significant in that direction at one or
    both of Cz and Fz but another part fails. Not reproduced when it is significant in that direction
    at neither.
- id: n100-difference-direction
  statement: The N100 difference wave is positive in the high-training group and negative in the
    low-training group, so that N100 is smaller on incongruent than congruent trials in the first and
    larger in the second.
  source: Discussion, 4.2, paragraph 1; Figures 2 and 3
  quote: In the high music training group, the N100 difference waveform had a positive deflection while
    the low music training group displayed a negative deflection
  criterion: No test is reported for the sign. It is judged on the group mean of the difference wave's
    mean amplitude from 90 to 120 ms (section 2.4.2) at the sites the same paragraph names, Cz and Pz
    in the Simon task and Cz and Fz in the Stroop task. Details G, E and N apply. Reproduced when the
    high-training mean is above zero and the low-training mean below zero at all four, partially
    reproduced when that holds at two or three, not reproduced otherwise. One-sample t-tests against
    zero are shown for information and do not decide.
- id: n450-mean-amplitude-simon
  statement: In the Simon task the N450 mean amplitude of the difference wave is greater in the high-
    than the low-training group at Cz and Pz, but not at Fz.
  source: Results, 3.2.2.1 Mean amplitude, paragraph 2; Figure 3; Supplementary Table 1, sheet
    Difference waves
  quote: The N450 mean amplitude for the Simon task was significantly greater for the high than low music
    training group at Cz [ F (1,21) = 6.55, p = 0.018, q = 0.027] and Pz [ F (1,21) = 6.54, p = 0.018, q
    = 0.04] but not at Fz [ F (1,21) = 2.23, p = 0.15]
  statistics:
  - about: Cz, as printed in the Results (q = 0.027)
    test: ANOVA, training group
    statistic: F(1,21) = 6.55
    p: 0.018
    n: 11 high-training and 12 low-training participants
  - about: Cz, as printed in Supplementary Table 1 (q = 0.04)
    test: ANOVA, training group
    statistic: F(1,21) = 5.71
    p: 0.026
    n: 11 high-training and 12 low-training participants
  - about: Pz, uncorrected p (q = 0.04)
    test: ANOVA, training group
    statistic: F(1,21) = 6.54
    p: 0.018
    n: 11 high-training and 12 low-training participants
  - about: Fz
    test: ANOVA, training group
    statistic: F(1,21) = 2.23
    p: 0.15
    n: 11 high-training and 12 low-training participants
  expected:
  - quantity: N450 mean amplitude difference, Simon, Cz, high training
    value: 2.782
    tolerance: 0.459
    unit: uV
  - quantity: N450 mean amplitude difference, Simon, Cz, low training
    value: 1.528
    tolerance: 0.276
    unit: uV
  - quantity: N450 mean amplitude difference, Simon, Pz, high training
    value: 2.404
    tolerance: 0.379
    unit: uV
  - quantity: N450 mean amplitude difference, Simon, Pz, low training
    value: 1.164
    tolerance: 0.309
    unit: uV
  criterion: Mean of the difference wave from 450 to 530 ms (section 2.4.2), one-way ANOVA on training
    group at each site. The sentence does not repeat the word difference, but it stands under the
    heading Difference waves and the supplement gives the test there. Details G, E, M and N apply.
    Reproduced when, under one reading of N, p < 0.05 with the high-training mean larger at both Cz and
    Pz, p is 0.05 or more at Fz, and the four means are within tolerance. Partially reproduced when the
    difference is significant in that direction at one or both of Cz and Pz but another part fails. Not
    reproduced when it is significant in that direction at neither.
- id: n450-mean-amplitude-stroop
  statement: In the Stroop task the N450 mean amplitude of the difference wave does not differ between
    the training groups.
  source: Results, 3.2.2.1 Mean amplitude, paragraph 2; Supplementary Table 1, sheet Difference waves
  quote: There were no significant differences in mean amplitude at N450 during the Stroop task between
    the two groups
  criterion: A claim of absence. Mean of the Stroop difference wave from 450 to 530 ms, one-way ANOVA on
    training group at Cz, Fz and Pz (section 2.4.2), at 0.05 after Holm correction over the three sites
    (detail M). Details G and E apply. Reproduced when no corrected p is below 0.05, not reproduced
    when any is. The uncorrected p and the group means, beside those of Supplementary Table 1, are
    given either way.
- id: p200-p300-mean-amplitude
  statement: The P200 and P300 mean amplitudes of the difference wave do not differ between the
    training groups in either task.
  source: Results, 3.2.2.1 Mean amplitude, paragraph 3; Supplementary Table 1, sheet Difference waves
  quote: There were no significant differences in mean amplitude at P2 or P3
  criterion: A claim of absence. Mean of the difference wave from 170 to 240 ms (P200) and from 320 to
    380 ms (P300), one-way ANOVA on training group at Cz, Fz and Pz in each task (section 2.4.2), at
    0.05 after Holm correction over the three sites of one component and task (detail M). Details G, E
    and N apply, with all 23 participants (N1) as the test. Reproduced when none of the twelve
    corrected p is below 0.05, not reproduced when any is. The uncorrected p and the group means are
    given either way.
- id: n100-peak-amplitude-stroop
  statement: In the Stroop task the N100 peak amplitude of the difference wave is greater in the high-
    than the low-training group at Cz and Fz.
  source: Results, 3.2.2.2 Peak amplitude, paragraph 1; Figure 3; Supplementary Table 1, sheet
    Difference waves
  quote: The N100 peak amplitude difference was significantly greater in the high music training group
    than in the low music training group at Cz [ F (1,21) = 4.89, p = 0.039, q = 0.04] and Fz [ F (1,21)
    = 5.00, p = 0.039, q = 0.04] during Stroop
  statistics:
  - about: Cz, uncorrected p (q = 0.04)
    test: ANOVA, training group
    statistic: F(1,21) = 4.89
    p: 0.039
    n: 11 high-training and 12 low-training participants
  - about: Fz, uncorrected p (q = 0.04)
    test: ANOVA, training group
    statistic: F(1,21) = 5.00
    p: 0.039
    n: 11 high-training and 12 low-training participants
  expected:
  - quantity: N100 peak amplitude difference, Stroop, Cz, high training
    value: 0.361
    tolerance: 0.459
    unit: uV
  - quantity: N100 peak amplitude difference, Stroop, Cz, low training
    value: -0.933
    tolerance: 0.279
    unit: uV
  - quantity: N100 peak amplitude difference, Stroop, Fz, high training
    value: -0.064
    tolerance: 0.565
    unit: uV
  - quantity: N100 peak amplitude difference, Stroop, Fz, low training
    value: -1.06
    tolerance: 0.284
    unit: uV
  criterion: Peak of the difference wave between 90 and 120 ms (section 2.4.2), one-way ANOVA on
    training group at each site. Readings P1 and P2 of the peak are both run, and a third (P3), the
    difference between each participant's incongruent and congruent N100 peaks, which the words peak
    amplitude difference also allow. Details G, E and M apply. Reproduced when, under one reading, p <
    0.05 with the high-training mean larger (more positive) at both sites and the four means are within
    tolerance. Partially reproduced when, under one reading, the difference is significant in that
    direction at one or both sites but another part fails. Not reproduced otherwise.
- id: other-peak-amplitudes
  statement: Apart from the Stroop N100 at Cz and Fz, no peak amplitude of the difference wave differs
    between the training groups.
  source: Results, 3.2.2.2 Peak amplitude, paragraph 2; Supplementary Table 1, sheet Difference waves
  quote: There were no other significant differences in peak amplitude for other ERP components or
    electrode sites
  criterion: A claim of absence. Peak of the difference wave in each component's window, one-way ANOVA
    on training group for the 22 tests left of two tasks, four components and three sites once Stroop
    N100 at Cz and Fz are set aside (section 2.4.2), at 0.05 after Holm correction over the three sites
    of one component and task (detail M). Details G, E and N apply, with all 23 participants (N1) as
    the test. The peak follows P2, which the supplement's signs fit, and P1 is shown as a variant.
    Reproduced when no corrected p is below 0.05, not reproduced when any is. The supplement's own means
    and SDs give uncorrected F(1,21) above 5 for the Simon N100 at Cz and Pz and the Simon N450 at Cz,
    which it does not mark, so the uncorrected p of all 22 are listed.
- id: n450-latency-simon-pz
  statement: In the Simon task the N450 peak of the difference wave at Pz comes earlier in the high-
    than in the low-training group.
  source: Results, 3.2.2.3 Peak latency, AUC and slope, paragraph 1; Figure 3; Supplementary Table 1,
    sheet Difference waves
  quote: The N450 peak latency for the Simon task was significantly earlier in the high music training
    group than the low music training group at Pz [ F (1,21) = 7.41, p = 0.013, q = 0.03]
  statistics:
  - about: Pz, uncorrected p (q = 0.03)
    test: ANOVA, training group
    statistic: F(1,21) = 7.41
    p: 0.013
    n: 11 high-training and 12 low-training participants
  expected:
  - quantity: N450 peak latency of the difference wave, Simon, Pz, high training
    value: 485.1
    tolerance: 14.0
    unit: ms
  - quantity: N450 peak latency of the difference wave, Simon, Pz, low training
    value: 502.2
    tolerance: 15.4
    unit: ms
  criterion: Time after stimulus onset of the difference wave's peak between 450 and 530 ms at Pz
    (section 2.4.2), one-way ANOVA on training group. Readings P1 and P2 of the peak and N1 and N2 of
    the sample are run; details G, E and M apply. Reproduced when, under one reading, p < 0.05 with the
    earlier mean in the high-training group and both means are within tolerance. Partially reproduced
    when the test and direction hold but a mean is outside tolerance. Not reproduced otherwise. The
    printed F does not follow from the printed means and SDs, which give about 0.7, so a result that
    matches the means without a significant test is to be reported as agreeing with the supplement and
    not with the Results.
- id: other-latency-auc-slope
  statement: Apart from the Simon N450 latency at Pz, no peak latency, area under the curve or slope of
    the difference wave differs between the training groups.
  source: Results, 3.2.2.3 Peak latency, AUC and slope, paragraph 2; Supplementary Table 1, sheet
    Difference waves
  quote: There were no other significant differences between low and high music training groups in
    latency, area under the curve, or slope for any other ERP components or electrode site
  criterion: A claim of absence. For latency, area and slope of the difference wave (section 2.4.2), one
    ANOVA on training group per task, component and site, 71 tests once Simon N450 latency at Pz is set
    aside, at 0.05 after Holm correction over the three sites of one measure, component and task
    (detail M). Details G, E and N apply, with all 23 participants (N1) as the test. The verdict uses
    P2, S1 and A1; P1, S2 and A2 are shown as variants, and the choice is an assumption. Reproduced when
    no corrected p is below 0.05, not reproduced when any is. The number of uncorrected p below 0.05 is
    given either way.
- id: f8-larger-than-f7-simon
  statement: In the Simon task, over all participants and both conditions, the P300 and N450 peak
    amplitudes are higher at F8 (right) than at F7 (left).
  source: Results, 3.2.2.4 Hemispheric differences, paragraph 1; Supplementary Table 3 (in Table_2.docx)
  quote: The F8 (right hemisphere) electrode site showed significantly higher peak amplitude for both
    P300 [ F (1,21) = 12.23, p < 0.001] and N450 [ F (1,21) = 9.14, p = 0.003] than F7 (left hemisphere)
    during the Simon task for all participants and across both incongruent and congruent conditions
  statistics:
  - about: P300, main effect of channel; the supplement prints p = 0.0008
    test: ANOVA, music by channel by condition
    statistic: F(1,21) = 12.23
    p: 0.001
    p_relation: "<"
    corrected: the text says after adjusting for multiple comparisons
    n: 23 participants
  - about: N450, main effect of channel
    test: ANOVA, music by channel by condition
    statistic: F(1,21) = 9.14
    p: 0.003
    corrected: the text says after adjusting for multiple comparisons
    n: 23 participants
  criterion: Peak amplitude at F7 and F8 of each participant's congruent and incongruent Simon waves in
    the P300 (320 to 380 ms, maximum) and N450 (450 to 530 ms, minimum) windows, and an ANOVA with
    factors training group, channel and condition, the columns of Supplementary Table 3. How the
    repeated measures enter is not said. Readings are (a) channel and condition within participants,
    which gives the printed F(1,21); (b) all factors between, 92 values and 84 residual degrees of
    freedom, which is what the printed p values fit (F = 12.23 gives 0.0008 with 84 and 0.002 with 21).
    Higher is read as more positive; the larger absolute value is shown as a variant. Details G, E and
    W apply. Reproduced when, under one reading of the ANOVA, the channel effect has p < 0.05 with F8
    higher for both components, after Holm correction over the two. Partially reproduced when that holds
    for one component, not reproduced otherwise.
- id: f7-f8-no-interactions
  statement: The hemispheric difference in Simon peak amplitude does not depend on training group or
    congruency; neither interaction with channel is significant.
  source: Results, 3.2.2.4 Hemispheric differences, paragraph 1; Supplementary Table 3 (in Table_2.docx)
  quote: However, there were no significant interactions between musicianship and channel or channel and
    congruency condition
  statistics:
  - about: P300, music by channel; the supplement prints 0.72 after correction
    test: ANOVA, music by channel by condition
    statistic: F = 4.35
    p: 0.04
    n: 23 participants
  - about: N450, music by channel
    test: ANOVA, music by channel by condition
    statistic: F = 1.10
    p: 0.3
    n: 23 participants
  - about: P300, channel by condition
    test: ANOVA, music by channel by condition
    statistic: F = 0.032
    p: 0.85
    n: 23 participants
  - about: N450, channel by condition
    test: ANOVA, music by channel by condition
    statistic: F = 0.01
    p: 0.93
    n: 23 participants
  depends_on:
  - f8-larger-than-f7-simon
  criterion: A claim of absence, on the ANOVA of f8-larger-than-f7-simon for Simon P300 and N450 peak
    amplitude, the measures the sentence before it is about. The test is the form with all factors
    between, which the printed p values fit; the repeated measures form is a variant. The two
    interactions (group by channel, channel by condition) are judged at 0.05 after Bonferroni-Holm
    correction, named in the next paragraph of the Results. The family is not stated. The four tests of
    this claim are taken as the family, an assumption; the supplement's step from 0.04 to 0.72 implies
    a larger one, and the uncorrected p is shown. Reproduced when no corrected p is below 0.05, not
    reproduced when any is. The same interactions in the Stroop task and for the other measures are
    reported and do not decide; the supplement prints an uncorrected p of 0.01 for group by channel in
    the Stroop N450 peak. Details G, E and W apply.
- id: hemispheric-no-group-difference
  statement: No ERP measure shows a hemispheric difference (F7 against F8) between the training groups
    after Bonferroni-Holm correction.
  source: Results, 3.2.2.4 Hemispheric differences, paragraph 2; Discussion, 4.3; Supplementary Table 2
    (in Table_2.docx)
  quote: There were no significant effects indicating a hemispheric difference between musicians and
    non-musicians for these measures after Bonferroni-Holm correction for multiple comparisons
  statistics:
  - about: smallest music by channel p in the supplement's difference-wave table (Stroop N450 slope);
      0.12 after correction
    test: ANOVA, music by channel
    statistic: F = 4.85
    p: 0.03
    n: 23 participants
  criterion: A claim of absence. For the difference wave, each measure (peak amplitude, mean amplitude,
    latency, area, slope), component (N100, P200, P300, N450) and task, an ANOVA with factors training
    group and channel (F7, F8), as in Supplementary Table 2, which prints P300 and N450 only. The
    effect that indicates a hemispheric difference between groups is the group by channel interaction.
    Both factors are entered as between, which the printed p values fit (F = 4.85 gives 0.03 with 42
    residual degrees of freedom and 0.04 with 21); channel within participants is a variant. Judged at
    0.05 after Holm correction over four tests of one measure (two components by two tasks), as the
    supplement's corrected values are four times p; N100 with P200 form the second such family, an
    assumption. Reproduced when no corrected p is below 0.05, not reproduced when any is. The verdict
    uses P2, S1 and A1, and P1, S2 and A2 are variants. Details G, E and N apply, with all 23
    participants (N1) as the test. The main effects of group and the same analysis on the
    single-condition waves are reported and do not decide.
E
python tools/claims_check.py claims/velasquez-2024.yaml paper/10.3389-fnhum.2024.1384179.txt
grep -niE "rather|—|–" claims/velasquez-2024.yaml; git status --short | head
python3 -c "
import yaml;c=yaml.safe_load(open('claims/velasquez-2024.yaml'))['claims']
print(len(c),*[sum(k in x for x in c) for k in('quote','statistics','criterion','expected')],sum(len(x.get('statistics',[])) for x in c))"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/velasquez-2024.yaml` from the full text. The quote checker finds 0 problems. I didn't commit or push anything.

**Text read**
- I read the version of record (Europe PMC JATS, PMC11070544): main text, Methods and Table 1.
- I also read both supplementary files: the ERP means and SDs (Table_1.xlsx) and the F7/F8 tests (Table_2.docx).
- The paper links no code. No PDF was supplied, so I didn't see the figures and used no numbers from them.
- From the archive I used only the title and description.

**Claims**
- There are 21 claims. All have quotes and criteria, 12 have statistics (24 entries) and 9 have expected values.
- Tolerances are standard errors worked out from the printed SDs. Table 1 doesn't label its ±, so I read it as SD.

**Details the paper leaves open, with the readings named**

| Detail | Readings |
|---|---|
| Participants at exactly 2 years of training | High group or low group; the split giving 12 low and 11 high is the paper's |
| Overall reaction time t-tests | Paired or unpaired; Table 1 suggests unpaired |
| Gold-MSI test | Pearson correlation (used for the verdict), or ANOVA on a median split |
| Peak rule for difference waves | The component's own polarity, or the largest absolute value; for the Stroop N100, also the difference of the two peaks |
| Slope start | Window start, or the last opposite extremum |
| Area under the curve | Absolute or signed |
| Simon difference-wave sample | 23 or 22; the low group's latencies look like n = 11 |
| F7/F8 ANOVA | Repeated measures, or all factors between participants; the printed p values fit the second |
| Multiple-comparison correction | Method and family are mostly unstated; the family used is given in each criterion |
| Error rates | Whether a missing response counts as an error |

Where a claim of absence needed one test, the file picks it, marks it as an assumption where the paper doesn't settle it, and shows the others as variants. These details are also open, but no fixed readings could be named:
- filter type and order
- mastoid channel names
- ICA and artifact rejection rules
- peak windows for the single-condition waves, whose N450 latencies fall mostly before the stated window

**Inconsistencies in the paper, recorded in the file**
- **N450 amplitude, Simon, Cz:** the text prints F = 6.55 and the supplement prints 5.71. The supplement's means give 5.71.
- **N450 latency, Simon, Pz:** the text prints F = 7.41, but the supplement's means and SDs give about 0.7. This is one of the paper's main findings.
- **Simon effect by group:** the text prints F = 6.92, and Table 1 gives about 4.9, still below p = 0.05.
- **N100 peak amplitude, Stroop:** the printed F values don't match the table at Cz (4.89 against about 6.0) or Fz (5.00 against about 2.6).
- **N100 sites, Simon:** the Discussion names Fz and Pz, while the Results name Cz and Pz. The claims follow the Results.

**Missing from the paper**
- which 10 participants were excluded
- any statistics for the Gold-MSI, error rate and reaction time group comparisons
- F7/F8 results for N100 and P200

## End of run

14 turns, 4 minutes, $1.38 at API prices, result: success.
