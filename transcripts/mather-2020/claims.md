# mather-2020 · claims · run 52911908614

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la . paper claims | head -80; wc paper/*; cat docs/protocol.md
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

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
cat tools/claims_check.py; grep -rl "ds002647" --include=* . 2>/dev/null | grep -v '^./.git/' | head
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

[... 98 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*; grep -n '^#' docs/protocol.md; wc docs/protocol.md; cat papers/datasets/mather-2020.yaml papers/match/openneuro-ds002647.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat schemas/claims.schema.json; awk '/[Rr]eader/{print NR": "$0}' docs/protocol.md | cut -c1-200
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
[... 357 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "limit": 385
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
[... 365 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2020.116560.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent**

The text has the full Methods and cites no supplement. Next is the one code repository it links.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/et && cd $TMPDIR/et && git clone -q https://github.com/EmotionCognitionLab/ET-remove-artifacts repo 2>&1 | tail -3; cd repo && git log --format='%H %ad %s' | head -8 && git ls-files | head -60 && wc -c README* ; cat README* | head -150
```

**Agent calls Bash**

```bash
cd  grep -n -i "supplement\|osf\|github\|available\|smooth\|FEAT\|melodic\|motion\|register\|registr\|ANTs\|resid\|outlier" paper/*.txt | cut -c1-60; ls claims | head -40; cat transcripts/match/openneuro-ds002647/paper-match.md | head -60 | cut -c1-600
```

```
4e37f5b61cbe0c642f970c2096a3277caf0a9ac9 Sat Apr 15 01:22:17 2023 -0700 Update README.md
3fb8e16d2b5ebdad11acb4ffb91da48587e364ee Tue Mar 7 16:10:31 2023 -0800 readme typo
a19577124fa7e5423c92fa9ce22dc8f4fef3c032 Tue Mar 7 16:09:46 2023 -0800 update readme
23f19f2270dc106da3246cd88e6df1c4c0a214fd Tue Nov 22 10:21:01 2022 -0800 Update README.md
9527ca9b1f55e4090940764d794c59404c08e520 Tue Nov 22 10:08:10 2022 -0800 Update README.md
62b9fe904f35327516b69507eacb2f354ff1e46d Tue Nov 22 10:06:51 2022 -0800 added updated overview image
04a676cb84c3cbfd8f87c941542a1eb6f7edfc95 Thu Oct 13 11:44:10 2022 -0700 allow user to specify 'nanimpute' or 'nan impute' as a config
8a0e15353155dc6d0138ce6d4215172c24a717cb Tue Jul 26 17:55:20 2022 -0700 Updated readme
.gitignore
ET_EditArtifacts_Manual_GUI.m
ET_RemoveArtifacts_App.mlapp
ET_RemoveBlinks_Algorithm.m
Example_Data_Final.mat
Example_Data_Input.mat
Example_Data_Output.mat
README.md
RawData2Structure/ET_ReadFile.m
RawData2Structure/Example_Data_Input.mat
RawData2Structure/Example_RawData101.txt
RawData2Structure/Example_RawData102.txt
[... 181 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd $TMPDIR/et/repo; sed -n 150,330p README.md; cat ET_RemoveBlinks_Algorithm.m | head -170; git log --reverse --format='%h %ad %s' | head -5; git log --until=2020-02-15 --format='%H %ad' | head -1
```

```
Finally, the **Velocity Threshold (+)** and **Velocity Threshold (-)** options fine-tune the placement of the endpoints around each of the identified artifactual peak-trough periods.

(TODO - Figure of a blink profile to describe the thresholds)

### Detect Invalid Samples

Some eye-trackers also tag whether or not each recorded sample is valid, or provides a confidence metric for the sample quality. This information can be used in conjunction with the blink detection algorithm.

* **Front Padding (s)**: Padding prior to the onset of invalid periods 
* **Rear Padding (s)**: Padding after the offset of invalid periods 
* **Merge Invalids Gap (s)**: If two invalid periods fall within this value, the entire period between the two invalid periods are merged into one invalid period
* **Valid Range Upper (0-1)**: Samples above this value (fraction of the range of pupil values in this recording) are tagged as "invalid samples"
* **Valid Range Lower (0-1)**: Samples below this value (fraction of the range of pupil values in this recording) are tagged as "invalid samples" (e.g., if this is set at .3, any sample with a value below .3 of the pupil range is an "invalid sample")

The **Front Padding** and **Rear Padding** options control the amount of padding around invalid periods that the program will interpolate over.

The artifacts identified by the blink detection and invalid detection portions of the algorithm are merged so that any overlap is treated as the same artifact.

### Interpolation Options
* **Merge Artifacts Gap (s)**: If two *artifacts* (could be a blink or invalid period) fall within this value, the entire period between the two artifacts are merged into one artifacts
[... 300 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "osf" docs/*.md | cut -c1-300 | head; grep -l "data: elsewhere" claims/*.yaml | head; grep -h -A1 "where:.*OSF\|where:.*osf" claims/*.yaml | head; grep -l "openneuro\|OPENNEURO" claims/*.yaml | head; ls -t claims | wc -l; python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(x):
    if isinstance(x,dict):
        if x.get('id')=='ds002647': print(json.dumps(x,indent=1)[:5000]); return
        for v in x.values(): f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)
E
```

**Agent calls Bash**

```bash
cat claims/aminoff-2015.yaml | head -150
```

```
claims/adams-2017.yaml
claims/aimon-2019.yaml
claims/allen-2026.yaml
claims/andrews-2024.yaml
claims/arbabi-2023.yaml
claims/azcorra-2023.yaml
claims/banjac-2025.yaml
claims/bardsley-2018.yaml
claims/behar-2018.yaml
claims/beinlich-2024.yaml
  where: OSF ekxm2 (https://osf.io/ekxm2), the project the paper's Data availability section links
  expected:
--
  where: OSF ekxm2 (https://osf.io/ekxm2), the project the paper's Data availability section links
  criterion: A claim of absence. The Compartment x Treatment ANOVA of cpp-morph-wky-15min, on
--
  where: OSF osf.io/b6afs (elderly); the young adults are those of Forcato et al. 2020 (reference 46, Commun
    Biol 3:733, experiment 3, group NR, S61 to S75), for which this paper gives no repository identifier
--
  where: OSF osf.io/b6afs (elderly); young adults of Forcato et al. 2020 (reference 46), no repository
[... 195 more lines not kept]
```

```
# Claims for Aminoff & Tarr (2015), "Associative Processing Is Inherent in Scene Perception",
# PLOS ONE, doi:10.1371/journal.pone.0128840, on OpenNeuro dataset ds000149.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the version of record as served by PubMed Central (PMC4467091, JATS XML flattened to
# text), with the main text, figure legends and Methods, and S1 Supporting Methods (PDF: excluded
# participants, data selection, Tables S2 and S3, Figure S2). Not supplied: the images of Figures 1
# to 3, S1 Fig (right hemisphere gradient, JPG), S1 Table (list of overlapping clusters, JPG) and the
# reference list. The findings they show are stated in the Results, from which the claims are
# written; no value was read from those figures.
# Code: the paper links no analysis code. It names SPM8, MarsBaR, CARET, a robust weighted least
# squares (rWLS) method and Psychophysics Toolbox, which are general tools. So no open detail is
# settled by code.
# Seen of the dataset: no data and no listing of its files. The registry's record of the match
# between paper and dataset (papers/match/openneuro-ds000149.yaml) was read. It says that the file
# list shows fifteen subjects with two experimental runs and one localizer run each, and that runs 3
# to 6 and the learning tests are not evident. No criterion was changed for that.
#
# Data the paper used (Methods; S1 Supporting Methods).
[... 130 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR/et/repo; git ls-tree --name-only 98c907e; for c in 98c907e HEAD; do echo "== $c"; git show $c:ET_RemoveBlinks_Algorithm.m | grep -n -A110 "^function.*default" | cut -c1-150; done; git log -1 --format=%ad 98c907e
cd - >/dev/null; python3 - <<'E'
try:
    from scipy import stats as s
except ImportError: print('no scipy'); raise SystemExit
for n,F,a,b in [('acc',4.93,2,81),('rtg',3.19,2,81),('rth',3.43,1,81),('estr',12.86,2,80),('prog',7.05,2,80),('progc1',3.92,1,80),('progc2',3.92,2,80),('saag',6.02,2,81),('saat',23.35,1,81),('sect',23.86,1,68),('secg',3.35,2,68),('ton',2.40,1,45),('ton1',4.71,1,50),('tone',82.5,2,88),('int',3.75,2,88),('gm',3.0,1,44),('gm2',3.0,2,44),('odd',5.68,1,44),('lc',4.55,2,81),('full',15.61,12,166),('fh',5.44,1,81),('fg',5.66,2,81),('hgint',8.17,1,43)]: print(n,round(s.f.sf(F,a,b),4))
for r,d in [(.25,85),(.27,84),(.27,83),(-.29,84),(-.30,83),(.29,48),(-.39,48),(-.39,47),(-.38,46)]:
    print(r,d,round(2*s.t.sf(abs(r)*(d/(1-r*r))**.5,d),4))
for z in (6.91,4.75,.83,2.71,5.15,7.77): print(z,s.norm.sf(z))
for n,d,se,df in [('rt lut-pm',60,(17**2*2)**.5,81),('prog lut-hc',85,(22.68**2+21.68**2)**.5,80),('prog lut-pm',110.59,(21.68**2+22.05**2)**.5,80),('prog hc-pm',25.59,(22.68**2+22.05**2)**.5,80),('estr lh',.39,.212,80),('estr hp',.66,.212,80)]: print(n,round(2*s.t.sf(d/se,df),4))
E
```

```
ET_EditArtifacts_Manual_GUI.m
ET_RemoveArtifacts_App.mlapp
ET_RemoveBlinks_Algorithm.m
Example_Data_Final.mat
Example_Data_Input.mat
Example_Data_Output.mat
README.md
RawData2Structure
docs
== 98c907e
346:function config = check_sub_field_and_assign_default(config, sub_field_name)
347-% Checks that sub_field of config exists and is populated; If it's
348-% invalid, assign default value
349-%
350-% Note: define default values for each sub_field parameter here
351-
352-if ~isfield(config,sub_field_name) || isempty(config.(sub_field_name))
353-    switch sub_field_name
354-        case 'resample_rate'
355-            default_value = 120;
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import math
def bi(a,b,x):
    n=20000; s=0  # substitution t=x*u^2 handles a=.5
    for i in range(n):
        u=(i+.5)/n; t=x*u*u; s+=t**(a-1)*(1-t)**(b-1)*2*x*u/n
    return s*math.exp(math.lgamma(a+b)-math.lgamma(a)-math.lgamma(b))
f=lambda F,a,b: bi(b/2,a/2,b/(b+a*F))
for n,F,a,b in [('acc',4.93,2,81),('rtg',3.19,2,81),('rth',3.43,1,81),('progcond df1',3.92,1,80),('progcond df2',3.92,2,80),('prog',7.05,2,80),('saag',6.02,2,81),('secg',3.35,2,68),('ton',2.4,1,45),('ton1',4.71,1,50),('int',3.75,2,88),('gm1',3.,1,44),('gm2',3.,2,44),('odd',5.68,1,44),('lc',4.55,2,81),('fh',5.44,1,81),('fg',5.66,2,81),('hg',8.17,1,43)]: print(n,round(f(F,a,b),4))
t=lambda t,d: round(f(t*t,1,d),4)
for r,d in [(.25,85),(.27,84),(.27,83),(-.29,84),(-.30,83),(.29,48),(-.39,48),(-.39,47),(-.38,46)]: print(r,d,t(abs(r)*(d/(1-r*r))**.5,d))
for n,d,se,df in [('rt lut-pm',60,17*2**.5,81),('prog lut-hc',85,31.38,80),('prog lut-pm',110.59,30.92,80),('prog hc-pm',25.59,31.63,80),('estr lh',.39,.212,80),('estr hp',.66,.212,80)]: print(n,t(d/se,df))
E
```

```
acc 0.0095
rtg 0.0464
rth 0.0677
progcond df1 0.0512
progcond df2 0.0238
prog 0.0015
saag 0.0037
secg 0.041
ton 0.1283
ton1 0.0348
int 0.0274
gm1 0.0903
gm2 0.0601
odd 0.0215
lc 0.0134
fh 0.0222
fg 0.005
hg 0.0065
0.25 85 0.0195
0.27 84 0.0119
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/mather-2020.yaml <<'E'
# Claims for Mather, Huang, Clewett, Nielsen, Velasco, Tu, Han & Kennedy (2020), "Isometric exercise
# facilitates attention to salient events in women via the noradrenergic system", NeuroImage 210,
# 116560, doi:10.1016/j.neuroimage.2020.116560, on OpenNeuro dataset ds002647.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text served by PubMed Central (PMC7061882, JATS XML flattened to text), which is
# the accepted, unedited manuscript, with Introduction, Methods, Results, Discussion and figure legends.
# The version of record was not supplied. The text cites no supplement. Not supplied: a PDF, the figure
# images and the reference list. No value was read from a figure.
# Code: the paper links one repository, github.com/EmotionCognitionLab/ET-remove-artifacts, read at
# commit 4e37f5b (15 April 2023) and, for its default settings, at 98c907e (17 January 2020, the last
# before publication). It holds the Matlab tool that finds and interpolates blinks in pupil
# recordings, a manual editor and example data. It holds no code for trial measures, statistics, MRI or
# the LC measure, so it settles only the blink step (P1). The paper links no other analysis code.
# Seen of the dataset: no data. The registry's target record (title, task names, file counts by type and
# names of the top-level files) and its match record were read. The match record says that the archive's
# README places additional pupillometry, behavioural and subject data in an OSF project
# (https://osf.io/2y47s/). The paper does not name that project, and it was not opened. No criterion was
# changed for any of this.
#
# Data the paper used (Methods).
# - 92 women recruited, 87 analysed. Three hormone groups: younger women on hormonal contraception (HC),
#   younger women in the luteal phase (luteal), postmenopausal women (PM). The younger were 18 to 33
#   years old, the older 49 to 75 (printed "4975"). Each was assigned at random to handgrip or control.
#   n = 15 per cell, except luteal control 14, PM control 14 and PM handgrip 14.
# - Excluded from all analyses: one younger adult with an incomplete oddball scan, one younger and two
#   older adults below chance on the oddball task, one older adult without button responses.
# - One scan session at 3 T: T1-weighted anatomy (1 mm), a neuromelanin-sensitive T1-weighted FSE scan (11
#   axial slices of 2.5 mm), handgrip task (BOLD, TR 2 s, 7 min 4 s), oddball task (BOLD, TR 2 s, TE 30
#   ms, 37 slices of 3.5 mm, 6 min 12 s, thus 186 volumes).
# - Handgrip task: five cycles of 18 s squeeze (handgrip) or hold (control) with 60 s rest between.
# - Oddball task: 120 tones of 200 ms, 96 standard (500 Hz), 12 novel, 12 oddball targets (1000 Hz), in
#   the same order and timing for everyone. A button press is required to the oddball only. Younger women
#   did a second block, which is not analysed. All claims are on the first block.
#   The printed interval of 1 or 2 s between tones would fill at most 264 s of the 372 s scan, so tone
#   onsets are to be taken from the event files and not built from the printed interval.
# - Pupil diameter at 60 Hz during a dark screen (10 s), the handgrip task and the oddball task.
# - Saliva before and after the scan session: alpha-amylase (sAA), estradiol, progesterone.
#
# Shared methods, cited in the criteria by letter.
# S1 Group test: ANOVA with handgrip condition (2) and hormone group (3) between subjects, and event,
#    sample timing or tone type within subjects where named (Results, each section). Alpha .05. The
#    paper calls p-values of .057 to .09 a trend or marginal (Results, Behavioral performance; Tonic
#    and phasic pupillary activity).
# S2 Correlations: r with n - 2 degrees of freedom, and partial correlations with one degree less for each
#    covariate (Results, Associations). Pearson's r is assumed as the standard meaning of "r". The printed
#    p-values are the two-sided ones for these r and degrees of freedom.
# B1 Response time: mean over oddball tones that got a response (Results, Behavioral performance,
#    paragraph 2; Figure 3 legend, "mean response times to oddball tones").
# P1 Pupil cleaning (Methods, Pupillometry preprocessing): blinks found from the velocity profile and
#    linearly interpolated, by the linked tool, then corrected by hand by a trained user. Noise longer
#    than 1 s is set to missing. The tool's README suggests 2 s and a comment in its code 5 s, and the
#    Methods come first. Tool defaults at 98c907e: differentiator filter of order 20, passband 10 Hz,
#    stopband 12 Hz, peak and trough factors 1, no merging of artifacts.
# P2 Pupil scale: percentage of the maximum diameter in the dark screen, the maximum being taken
#    from a 500 ms moving average. The printed formula reduces to 100 x / xmax. The white screen is not
#    used (Methods), although the Figure 4 legend names a black-and-white screen baseline.
# P3 Oddball pupil measures: tonic is the mean over trials of the diameter in the 1 s before tone onset.
#    Phasic is the mean from 0.5 to 1.5 s after onset minus the trial's baseline. Trials with more than
#    half of their samples missing are left out. Subjects are left out of the tonic analysis with more
#    than 50% of trials missing, and of the phasic one with more than 50% missing in any tone type,
#    leaving 51 (25 control, 26 handgrip) and 50 (25 and 25) (Methods, Pupillometry preprocessing).
# L1 LC contrast (Methods, Quantifying LC MRI contrast): on the FSE scan, two slices (7 mm) below the most
#    inferior slice showing the inferior colliculus, two raters each place a 3 x 3 voxel cross on the
#    peak intensity of left and right LC. The reference is a 10 x 10 voxel region 6 voxels more ventral
#    than the more ventral LC and midway between them. Contrast is (LC - reference) / reference, averaged
#    over raters. Averaging the two sides before or after the ratio gives the same number.
# F1 Network analysis (Results, Tensor independent component analysis): tensor ICA (Beckmann & Smith 2005)
#    of the first oddball block of all 87 participants, 20 components. The component is the one that
#    correlates best with network 15, the right frontoparietal network, of Laird et al. (2011). Task
#    relation is a GLM of the component's time course on oddball, novel and standard onsets. A
#    participant's loading is the estimated factor loading on the component.
# F2 LC connectivity (Results, LC-frontoparietal network connectivity analysis from dual regression):
#    individual maps of that component from dual regression, Z-statistics extracted in an LC mask, a
#    probabilistic group mask in MNI space from 74 participants with good FSE registrations, thresholded
#    at 20%.
#
# Outside inputs. The 20 network maps of Laird et al. (2011) are not the paper's data, and the paper gives no
# address for them. Every claim that rests on the component chosen with them is `with_inputs`. The pupil
# claims are `elsewhere`, because the archive's description places those data at OSF. Claims that join
# pupil and MRI or response time data are `with_inputs`.
#
# Details the paper leaves open, with the readings its text allows. The notebook runs each reading that can
# change an outcome.
# O1 Sums of squares in the unbalanced ANOVAs, and whether printed means are estimated marginal means.
#    Readings: (a) type III with marginal means; (b) type II with raw means.
# O2 Post hoc "t-tests". Readings: (a) two-sample t-tests of the two groups; (b) comparisons with the
#    ANOVA's pooled error. No correction is named. Neither is excluded: the printed estradiol p-values
#    are close to (b), the response time and progesterone ones are not.
# O3 Denominators of the corrected response rate. The false alarm rate is "mis-presses to standard or novel
#    tones". Readings: (a) false alarms over all 108 non-target tones; (b) the sum of the rates for
#    standard and for novel tones. The response window is not given; a response counts for the tone before
#    it, up to the next tone, as a standard choice.
# O4 Preprocessing of the BOLD data. The paper describes none: not motion correction, smoothing, temporal
#    filter, registration or volumes discarded. It names FSL tools only (fslmaths, FSLVIEW, and tensor ICA
#    and dual regression, which are FSL methods). Readings: (a) FSL's default steps for group ICA (motion
#    correction, brain extraction, 5 mm smoothing, 100 s high-pass filter, registration to MNI space
#    through the T1 image); (b) the same without spatial smoothing, which bears on the small LC; (c) the
#    same with motion or noise components removed.
# O5 GLM of the component's time course. The full model has 12 regressors, F(12,166), but only three event
#    types are named. Readings: (a) three event types with temporal derivatives and six motion
#    parameters; (b) three event types with four response functions each; (c) the three event types alone.
#    The haemodynamic response is not named. The degrees of freedom imply fewer than 186 time points
#    (178 or 179), so some volumes were probably dropped, which the paper does not say.
# O6 Spatial correlation with the template, computed as the mean product of two Z-scored images. Readings: (a)
#    over all voxels of the image; (b) over voxels in the brain mask.
# O7 LC crosses. "3 x 3 voxel cross" reads as (a) the five voxels of a plus sign or (b) all nine voxels. How
#    a rater finds the peak is by eye. An automatic peak search near the fourth ventricle stands in for
#    the raters where their placements are not available, and is then an assumption.
# O8 LC mask and score. Readings of what enters the group mask: (a) each participant's cross; (b) the
#    single peak voxel on each side. The 74 participants are not listed; (a) those listed in the data, or
#    (b) all with a registration that passes visual review. The score is taken as the mean Z in the mask.
# O9 Samples that count for a missing trial. Readings: (a) the baseline and response windows (-1 to 1.5 s);
#    (b) the whole trial up to the next tone.
# O10 "Oddball-evoked pupil dilation" in its correlation with LC contrast. Readings: (a) the phasic response
#    to oddball tones; (b) that minus the response to standard tones, as defined in the next section
#    of the Results for the correlation with response time.
#
# Printing errors, recorded as printed: F(2,80) for the condition effect on progesterone (not a claim here)
# and F(2,44) for the grip effect on phasic pupil responses belong to a two-level factor, and the printed
# p-values are those of F(1,80) and F(1,44). In the progesterone post hoc tests, the two younger groups
# are said to differ (p = .003) and not to differ (p = .38), see progesterone-group.
#
# F, t, r and z values are recorded under `statistics` and are not targets: the criteria judge the result of
# the test. Tolerances on means are the standard errors the paper prints. Loadings are given in
# statements but not as expected values, because the unit of an ICA loading depends on the software's
# scaling. Where a criterion counts parts for "partially reproduced", the count is this file's rule for
# grading and not a method of the paper.
# Left out as claims: the ages of the groups, the trend of condition on progesterone (no direction is given)
# and the sample-by-sample comparison drawn in Figure 4 (no sentence of the Results states it).
schema_version: 2
paper: doi:10.1016/j.neuroimage.2020.116560
claims:
- id: handgrip-pupil-increase
  statement: Pupil size rises from the rest baseline to the ball hold phase, and the rise is larger when
    participants squeeze the ball (67.73 to 73.08% of maximum) than when they only hold it (69.11 to
    71.66%).
  source: Results, Pupil size increases during isometric handgrip exercise, paragraph 1
  quote: revealed a main effect of event, F (1,43) = 65.11, p < .001, partial η 2 =.60 that was qualified
    by an interaction of event and condition, F (1,43) = 8.17, p = .007
  statistics:
  - about: main effect of event (baseline against ball hold)
    test: 3 x 2 x 2 mixed-factor ANOVA
    statistic: F(1,43) = 65.11
    p: 0.001
    p_relation: "<"
    n: 25 handgrip and 24 control participants
  - about: interaction of event and condition
    test: 3 x 2 x 2 mixed-factor ANOVA
    statistic: F(1,43) = 8.17
    p: 0.007
    n: 25 handgrip and 24 control participants
  expected:
  - quantity: control group, pupil size at baseline
    value: 69.11
    tolerance: 1.62
    unit: percent of maximum
  - quantity: control group, pupil size during ball hold
    value: 71.66
    tolerance: 1.5
    unit: percent of maximum
  - quantity: handgrip group, pupil size at baseline
    value: 67.73
    tolerance: 1.7
    unit: percent of maximum
  - quantity: handgrip group, pupil size during ball hold
    value: 73.08
    tolerance: 1.57
    unit: percent of maximum
  data: elsewhere
  where: OSF 2y47s (https://osf.io/2y47s/), named in the dataset's archive description and not in the paper
  criterion: Per trial, baseline is the 10 s before the blue cue and grip the 18 s after it. Trials with
    more than 50% of either period missing are dropped, and participants with fewer than three trials
    left are dropped (Methods, Pupillometry preprocessing). Cleaning and scale by P1 and P2, test by S1
    with event as the within-subject factor. Reproduced when both the event effect and the event by
    condition interaction have p < .05, with the larger rise in the handgrip group, and the four means are
    within tolerance (one printed SE). Partially reproduced when only the tests hold, or only the event
    effect. O1 is open.
- id: fig2-handgrip-pupil-divergence
  statement: The pupil time courses of the two groups rise alike after the grip cue and first differ
    significantly 15.2 s into the trial (5.2 s after the cue), when the dilation is more sustained in the
    handgrip group.
  source: Results, Pupil size increases during isometric handgrip exercise, paragraph 2; Figure 2
  quote: The handgrip and control plots did not significantly diverge until t = 15.2s, at which point the
    pupil dilation was more sustained in the handgrip compared to the control group
  statistics:
  - about: handgrip against control, pupil diameter per sample
    p: 0.05
    p_relation: "<"
    n: 25 handgrip and 24 control participants
  expected:
    quantity: time of the first significant difference, with the cue at 10 s
    value: 15.2
    tolerance: 1.52
    unit: s
  data: elsewhere
  where: OSF 2y47s (https://osf.io/2y47s/), named in the dataset's archive description and not in the paper
  criterion: Trial-averaged pupil diameter per participant (P1, P2, trial and participant exclusions
    as in handgrip-pupil-increase), compared between groups at each sample at p < .05 (Results; Figure 2
    legend). The test is not named and no correction is mentioned. Readings are (a) a two-sample
    t-test per sample and (b) the condition effect of the condition by group ANOVA per sample. Reproduced
    when the first significant sample after the cue is within tolerance and the handgrip group is higher
    there. Partially reproduced when a significant stretch with handgrip higher exists before the
    release at 28 s but starts outside the tolerance.
- id: oddball-accuracy-group
  statement: Postmenopausal women detect oddballs less accurately (corrected response rate .93) than
    luteal women (.99) and women on hormonal contraception (.99).
  source: Results, Behavioral performance during oddball task, paragraph 1
  quote: revealed a main effect of group, F (2,81) = 4.93, p = .010, partial η 2 = .11. Postmenopausal
    women ( M = .93, SE = .015) were less accurate than women in the luteal group ( M = .99, SE = .015)
    and women in the hormonal contraception group ( M = .99, SE = .014)
  statistics:
  - about: main effect of group
    test: 2 x 3 ANOVA
    statistic: F(2,81) = 4.93
    p: 0.01
    n: 87 participants
  expected:
  - quantity: corrected response rate, postmenopausal
    value: 0.93
    tolerance: 0.015
  - quantity: corrected response rate, luteal
    value: 0.99
    tolerance: 0.015
  - quantity: corrected response rate, hormonal contraception
    value: 0.99
    tolerance: 0.014
  criterion: Corrected response rate is the hit rate on oddball tones minus the false alarm rate on standard
    and novel tones (Results, same paragraph), first block. Test by S1. Reproduced when the group effect
    has p < .05, the postmenopausal mean is the lowest and the three means are within tolerance (one
    printed SE). Partially reproduced when only the test and order hold. O1 and O3 are open.
- id: fig3a-rt-group
  statement: Response times to oddballs differ between the groups. They are shortest in luteal women (539
    ms), then women on hormonal contraception (569 ms), and longest in postmenopausal women (599 ms).
  source: Results, Behavioral performance during oddball task, paragraph 2; Figure 3A
  quote: The younger luteal group had the quickest ( M = 539 ms, SE = 17), the younger hormone group the
    next quickest ( M = 569 ms, SE = 16), and postmenopausal women had the slowest responses ( M = 599 ms,
    SE = 17)
  statistics:
  - about: main effect of group
    test: 2 x 3 ANOVA
    statistic: F(2,81) = 3.19
    p: 0.046
    n: 87 participants
  - about: luteal against postmenopausal
    test: post-hoc t-test
    p: 0.023
  expected:
  - quantity: mean response time, luteal
    value: 539
    tolerance: 17
    unit: ms
  - quantity: mean response time, hormonal contraception
    value: 569
    tolerance: 16
    unit: ms
  - quantity: mean response time, postmenopausal
    value: 599
    tolerance: 17
    unit: ms
  criterion: Response time by B1, test by S1. Reproduced when the group effect has p < .05, luteal women are
    faster than postmenopausal women at p < .05 in the post hoc test, and the three means are in
    the stated order and within tolerance (one printed SE). Partially reproduced when the group
    effect holds without one of the others. O1 and O2 are open.
- id: fig3a-rt-handgrip
  statement: Participants who did the handgrip tend to respond faster to oddballs than controls (551
    against 587 ms), a trend that does not reach p < .05.
  source: Results, Behavioral performance during oddball task, paragraph 2; Figure 3A
  quote: Participants in the handgrip condition trended faster at detecting goal-relevant oddball tones
    ( M = 551 ms, SE = 13) than those in the control condition ( M = 587 ms, SE = 14), F (1,81) = 3.43, p
    = .068
  statistics:
  - about: main effect of condition
    test: 2 x 3 ANOVA
    statistic: F(1,81) = 3.43
    p: 0.068
    n: 87 participants
  expected:
  - quantity: mean response time, handgrip
    value: 551
    tolerance: 13
    unit: ms
  - quantity: mean response time, control
    value: 587
    tolerance: 14
    unit: ms
  criterion: Response time by B1, test by S1. The claim is a trend. Reproduced when the handgrip group is
    faster, the condition effect has p < .10 (the paper calls values up to .09 a trend, S1) and both
    means are within tolerance (one printed SE). Partially reproduced when the direction and the test
    hold but a mean is outside. Report whether p is below .05, since the abstract says that handgrip
    speeded detection without calling it a trend. O1 is open.
- id: rt-handgrip-older
  statement: Among postmenopausal women, those who squeezed the ball respond marginally faster to
    oddballs than those who did not.
  source: Results, Behavioral performance during oddball task, paragraph 2
  quote: the performance benefit of prior handgrip was marginally significant between the older women who
    had squeezed versus those who had not squeezed the exercise ball, p = .057
  statistics:
  - about: handgrip against control, postmenopausal women
    test: post-hoc comparison
    p: 0.057
    n: 14 handgrip and 14 control participants
  criterion: Response time by B1, the two postmenopausal cells compared by the post hoc test. Reproduced
    when the handgrip women are faster with p < .10 (S1), two-sided, under the readings of O2.
- id: rt-no-interaction
  statement: The effect of handgrip on response time does not differ significantly between the hormone
    groups.
  source: Results, Behavioral performance during oddball task, paragraph 2
  quote: The interaction of condition and group did not achieve significance ( p = .21)
  statistics:
  - about: condition by group interaction
    test: 2 x 3 ANOVA
    p: 0.21
    n: 87 participants
  criterion: A claim of absence, judged on the paper's test, the condition by group interaction of the ANOVA
    of fig3a-rt-handgrip. Reproduced when p > .05, not reproduced otherwise. Give the handgrip
    minus control difference in each group.
- id: estradiol-group
  statement: Estradiol differs between the groups. Postmenopausal women (1.23) have lower levels than
    luteal women (2.28) and women on hormonal contraception (1.89), and luteal women tend to have more
    than women on contraception.
  source: Results, Progesterone and estradiol levels, paragraph 1
  quote: postmenopausal women had significantly lower estradiol levels than the younger luteal women ( p
    < .001) and women on hormonal contraceptives ( p = .003). There was a trend towards younger luteal
    women having higher estradiol than women on hormonal contraceptives ( p < .09)
  statistics:
  - about: main effect of group
    test: 2 x 3 ANOVA
    statistic: F(2,80) = 12.86
    p: 0.001
    p_relation: "<"
  - about: postmenopausal against luteal
    test: post hoc t-test
    p: 0.001
    p_relation: "<"
  - about: postmenopausal against hormonal contraception
    test: post hoc t-test
    p: 0.003
  - about: luteal against hormonal contraception (trend)
    test: post hoc t-test
    p: 0.09
    p_relation: "<"
  expected:
  - quantity: mean estradiol, hormonal contraception (unit not printed)
    value: 1.89
    tolerance: 0.15
  - quantity: mean estradiol, luteal (unit not printed)
    value: 2.28
    tolerance: 0.15
  - quantity: mean estradiol, postmenopausal (unit not printed)
    value: 1.23
    tolerance: 0.15
  criterion: Per participant, the average of the two saliva samples. The Methods (Assays of saliva samples)
    state this for the correlation analyses, and the ANOVA is taken to use the same value. Test by S1. The
    error degrees of freedom show 86 participants. Reproduced when the group effect and both
    comparisons with postmenopausal women have p < .05, with postmenopausal lowest, and the means are
    within tolerance (one printed SE). Partially reproduced when only the group effect and the order
    hold. The trend is reported and not decisive. O1 and O2 are open.
- id: progesterone-group
  statement: Progesterone differs between the groups and is highest in luteal women (174.72), above women
    on hormonal contraception (89.72) and postmenopausal women (64.13).
  source: Results, Progesterone and estradiol levels, paragraph 2
  quote: revealed a significant main effect of group, F (2, 80) = 7.05, p = .002 ... younger luteal women
    had significantly higher progesterone levels than both younger women on contraceptives ( p = .003) and
    the older postmenopausal women ( p = .003)
  statistics:
  - about: main effect of group
    test: 2 x 3 ANOVA
    statistic: F(2,80) = 7.05
    p: 0.002
  - about: luteal against hormonal contraception
    test: post hoc t-test
    p: 0.003
  - about: luteal against postmenopausal
    test: post hoc t-test
    p: 0.003
  expected:
  - quantity: mean progesterone, hormonal contraception (unit not printed)
    value: 89.72
    tolerance: 22.68
  - quantity: mean progesterone, luteal (unit not printed)
    value: 174.72
    tolerance: 21.68
  - quantity: mean progesterone, postmenopausal (unit not printed)
    value: 64.13
    tolerance: 22.05
  criterion: Measure and test as in estradiol-group. Reproduced when the group effect and both comparisons
    with luteal women have p < .05, with luteal highest, and the means are within tolerance (one printed
    SE). Partially reproduced when only the group effect and the order hold. The next sentences of the
    paper say that the two younger groups did not differ (p = .38) and that luteal levels were only
    numerically higher, against the p = .003 quoted here. The printed means and SEs fit p = .38 better
    for contraception against postmenopausal. All three comparisons are to be reported. O1 and O2 are
    open.
- id: saa-concentration-group
  statement: Salivary alpha-amylase concentration differs between the groups and is highest in
    postmenopausal women (248.49 U/ml, against 162.58 on contraception and 151.65 in the luteal phase).
  source: Results, Salivary alpha amylase (sAA), paragraph 1
  quote: revealed a significant effect of group, F (2, 81) = 6.02, p = .004, partial η 2 = .13.
    Postmenopausal women had the highest average sAA concentration values
  statistics:
  - about: main effect of group
    test: 2 x 3 x 2 ANOVA
    statistic: F(2,81) = 6.02
    p: 0.004
    n: 87 participants
  expected:
  - quantity: mean sAA concentration, postmenopausal
    value: 248.49
    tolerance: 21.78
    unit: U/ml
  - quantity: mean sAA concentration, hormonal contraception
    value: 162.58
    tolerance: 21.09
    unit: U/ml
  - quantity: mean sAA concentration, luteal
    value: 151.65
    tolerance: 21.42
    unit: U/ml
  criterion: Concentrations at the two samples (before and after the scan session), S1 with sample timing
    within subjects. Reproduced when the group effect has p < .05, postmenopausal women are highest and
    the means are within tolerance (one printed SE). Partially reproduced when only the test and the
    order hold. O1 is open.
- id: saa-concentration-timing
  statement: Salivary alpha-amylase concentration is higher after the scan session (225.82 U/ml) than
    before it (149.33 U/ml).
  source: Results, Salivary alpha amylase (sAA), paragraph 1
  quote: there was a significant main effect of sample timing, F (1, 81) = 23.35, p < .001, partial η 2 =
    .22, as participants had higher sAA values after exiting the scanner (M = 225.82 U/ml, SE = 17.67)
    than before entering it (M = 149.33 U/ml
  statistics:
  - about: main effect of sample timing
    test: 2 x 3 x 2 ANOVA
    statistic: F(1,81) = 23.35
    p: 0.001
    p_relation: "<"
    n: 87 participants
  expected:
  - quantity: mean sAA concentration after the scan session
    value: 225.82
    tolerance: 17.67
    unit: U/ml
  - quantity: mean sAA concentration before the scan session
    value: 149.33
    tolerance: 10.93
    unit: U/ml
  criterion: The ANOVA of saa-concentration-group. Reproduced when the timing effect has p < .05 with the
    later sample higher and both means within tolerance (one printed SE). Partially reproduced when only
    the test holds. O1 is open.
- id: saa-secretion-timing
  statement: The rate of alpha-amylase secretion, which corrects for saliva flow, is also higher after the
    scan session than before it (log10 values 1.92 against 1.67).
  source: Results, Salivary alpha amylase (sAA), paragraph 2
  quote: there was a significant effect of sample timing, F (1, 68) = 23.86, p < .001, partial η 2 = .26,
    as participants had higher sAA secretion rates after exiting the scanner (M = 1.92 U/min, SE = .05)
    than before entering it (M = 1.67 U/min, SE = .05)
  statistics:
  - about: main effect of sample timing
    test: 2 x 3 x 2 ANOVA
    statistic: F(1,68) = 23.86
    p: 0.001
    p_relation: "<"
    n: 74 participants
  expected:
  - quantity: mean secretion after the scan session
    value: 1.92
    tolerance: 0.05
    unit: log10 U/min
  - quantity: mean secretion before the scan session
    value: 1.67
    tolerance: 0.05
    unit: log10 U/min
  criterion: Secretion is the concentration in U/ml times the flow rate in ml/min (Methods, Assays of
    saliva samples), base-10 log transformed, for the 74 participants with both collection times (Results,
    same paragraph). The sample was 1 ml, so the flow rate is 1 ml over the recorded time. S1 with sample
    timing within subjects. Reproduced when the timing effect has p < .05 with the later sample higher and
    both means within tolerance (one printed SE). Partially reproduced when only the test holds. O1 is
    open.
- id: saa-secretion-group
  statement: Alpha-amylase secretion differs between the groups, with lower values in luteal women (1.64)
    than in postmenopausal women (1.88) and women on contraception (1.85), who are alike.
  source: Results, Salivary alpha amylase (sAA), paragraph 2
  quote: there was a significant effect of group, F (2, 68) = 3.35, p = .04, partial η 2 = .09. Here,
    however, there was a change from the raw scores, as the postmenopausal group had similar sAA
    secretion values ... as the younger hormone group ... whereas the younger luteal group had lower
    values
  statistics:
  - about: main effect of group
    test: 2 x 3 x 2 ANOVA
    statistic: F(2,68) = 3.35
    p: 0.04
    n: 74 participants
  expected:
  - quantity: mean secretion, postmenopausal
    value: 1.88
    tolerance: 0.08
    unit: log10 U/min
  - quantity: mean secretion, hormonal contraception
    value: 1.85
    tolerance: 0.07
    unit: log10 U/min
  - quantity: mean secretion, luteal
    value: 1.64
    tolerance: 0.07
    unit: log10 U/min
  criterion: The ANOVA of saa-secretion-timing. Reproduced when the group effect has p < .05, luteal women
    are lowest and the means are within tolerance (one printed SE), which also bounds "similar" for the
    other two. Partially reproduced when only the test and the lowest group hold. O1 is open.
- id: saa-no-condition-effect
  statement: Handgrip has no significant effect on alpha-amylase, alone or in interaction, in the samples
    taken before and after the scan session.
  source: Results, Salivary alpha amylase (sAA), paragraphs 1 and 2
  quote: There was no significant main effect of condition nor significant interactions with condition
    ... As in the analysis with raw scores, there were no significant effects of condition
  criterion: A claim of absence, judged on the ANOVAs of saa-concentration-group and saa-secretion-timing at
    alpha .05. Reproduced when neither the condition effect nor any interaction with condition is
    significant in either; not reproduced when one is. Give the condition means.
- id: tonic-pupil-overall-null
  statement: Over the whole oddball task, baseline (tonic) pupil size does not differ significantly
    between handgrip and control, although it is numerically larger in controls.
  source: Results, Tonic and phasic pupillary activity during the oddball task, paragraph 1; Figure 4
  quote: No significant overall main effect of grip condition was observed, although the direction of the
    effect suggested greater baseline pupil diameter for the control than the handgrip group, F (1,45) =
    2.40, p = .13
  statistics:
  - about: main effect of grip condition
    test: 2 x 3 between-subjects ANOVA
    statistic: F(1,45) = 2.40
    p: 0.13
    n: 25 control and 26 handgrip participants
  data: elsewhere
  where: OSF 2y47s (https://osf.io/2y47s/), named in the dataset's archive description and not in the paper
  criterion: A claim of absence, judged on the paper's test, the grip effect of S1 on the tonic measure of P3
    over all trials, with P1 and P2. Reproduced when p > .05, not reproduced otherwise. Give both
    means and say which is larger. O1 and O9 are open.
- id: tonic-pupil-first-segment
  statement: In the first third of the oddball task (40 trials), baseline pupil size is smaller after
    handgrip (67.70% of maximum) than in controls (72.99%), with no significant difference in the second
    and third segments.
  source: Results, Tonic and phasic pupillary activity during the oddball task, paragraph 1
  quote: revealed a significant difference in baseline pupil size between the handgrip group ( M = 67.70,
    SE = 1.80) and the control group ( M = 72.99, SE = 1.64), F (1,50) = 4.71, p = .035, partial η 2 =
    .086, in the first subset, but not the other two ( p = .17 and .26
  statistics:
  - about: grip condition, segment 1
    test: 2 x 3 between-subjects ANOVA
    statistic: F(1,50) = 4.71
    p: 0.035
    n: 29 control and 27 handgrip participants
  - about: grip condition, segment 2
    test: 2 x 3 between-subjects ANOVA
    p: 0.17
    n: 24 control and 26 handgrip participants
  - about: grip condition, segment 3
    test: 2 x 3 between-subjects ANOVA
    p: 0.26
    n: 20 control and 25 handgrip participants
  expected:
  - quantity: handgrip group, baseline pupil size in segment 1
    value: 67.7
    tolerance: 1.8
    unit: percent of maximum
  - quantity: control group, baseline pupil size in segment 1
    value: 72.99
    tolerance: 1.64
    unit: percent of maximum
  data: elsewhere
  where: OSF 2y47s (https://osf.io/2y47s/), named in the dataset's archive description and not in the paper
  criterion: Tonic measure of P3 in three successive segments of 40 trials, participants with more than 50% of
    a segment's trials missing left out of that segment (Methods, Pupillometry preprocessing, last
    paragraph), with P1, P2 and S1. Reproduced when the grip effect has p < .05 in segment 1 with handgrip
    lower, p > .05 in segments 2 and 3, and both means are within tolerance (one printed SE). Partially
    reproduced when segment 1 is significant with handgrip lower and another part fails. O1 and O9 are
    open.
- id: tonic-pupil-no-hormone-group
  statement: Baseline pupil size during the oddball task does not differ significantly between the hormone
    groups.
  source: Results, Tonic and phasic pupillary activity during the oddball task, paragraph 1
  quote: No significant hormone group effects were found
  data: elsewhere
  where: OSF 2y47s (https://osf.io/2y47s/), named in the dataset's archive description and not in the paper
  criterion: A claim of absence, judged on the group effect (alpha .05) in the ANOVAs of
    tonic-pupil-overall-null and tonic-pupil-first-segment, to which the sentence refers. Reproduced
    when it is not significant in any of the four, not reproduced when it is in one. Give the
    group means. O1 and O9 are open.
- id: fig5-phasic-tone-type
  statement: Pupil dilation is largest to oddball tones (3.05), smaller to novel sounds (1.55) and
    smallest to standard tones (.12).
  source: Results, Tonic and phasic pupillary activity during the oddball task, paragraph 2; Figure 5
  quote: There was a large effect of tone type, F (2,88) = 82.50, p < .001, partial η 2 = .65, with the
    largest pupil dilation responses to oddball sounds ( M = 3.05, SE = .24), next largest to novel sounds
    ( M = 1.55, SE = .19) and smallest to standard sounds ( M = .12, SE = .07)
  statistics:
  - about: main effect of tone type
    test: 3 x 2 x 3 mixed-effects ANOVA
    statistic: F(2,88) = 82.50
    p: 0.001
    p_relation: "<"
    n: 25 control and 25 handgrip participants
  expected:
  - quantity: phasic pupil response to oddball tones
    value: 3.05
    tolerance: 0.24
    unit: percent of maximum
  - quantity: phasic pupil response to novel sounds
    value: 1.55
    tolerance: 0.19
    unit: percent of maximum
  - quantity: phasic pupil response to standard tones
    value: 0.12
    tolerance: 0.07
    unit: percent of maximum
  data: elsewhere
  where: OSF 2y47s (https://osf.io/2y47s/), named in the dataset's archive description and not in the paper
  criterion: Phasic measure of P3, with P1, P2 and S1, tone type within subjects. The printed degrees of
    freedom are uncorrected for sphericity. Reproduced when the tone type effect has p < .05, the
    order is oddball, novel, standard, and the means are within tolerance (one printed SE). Partially
    reproduced when only the test and the order hold. O1 and O9 are open.
- id: fig5-phasic-tone-by-grip
  statement: The effect of tone type on pupil dilation depends on whether participants did the handgrip.
  source: Results, Tonic and phasic pupillary activity during the oddball task, paragraph 2; Figure 5
  quote: There was also a significant tone-type-by-grip condition interaction, F (2,88) = 3.75, p = .03
  statistics:
  - about: tone type by grip condition interaction
    test: 3 x 2 x 3 mixed-effects ANOVA
    statistic: F(2,88) = 3.75
    p: 0.03
    n: 25 control and 25 handgrip participants
  data: elsewhere
  where: OSF 2y47s (https://osf.io/2y47s/), named in the dataset's archive description and not in the paper
  criterion: The ANOVA of fig5-phasic-tone-type. Reproduced when the interaction has p < .05. O1 and O9
    are open.
- id: phasic-grip-main-effect
  statement: Across all tones, handgrip participants tend to show larger pupil dilations (1.79) than
    controls (1.35), a marginal effect.
  source: Results, Tonic and phasic pupillary activity during the oddball task, paragraph 2
  quote: We also found a marginal main effect of grip condition, F (2,44) = 3.00, p = .09, partial η 2 =
    .06, such that handgrip subjects ( M = 1.79, SE = .18) tended to show a larger pupil dilation than
    control subjects ( M = 1.35, SE = .18) in response to all tones
  statistics:
  - about: main effect of grip condition
    test: 3 x 2 x 3 mixed-effects ANOVA
    statistic: F(2,44) = 3.00
    p: 0.09
    n: 25 control and 25 handgrip participants
  expected:
  - quantity: handgrip group, phasic response over tone types
    value: 1.79
    tolerance: 0.18
    unit: percent of maximum
  - quantity: control group, phasic response over tone types
    value: 1.35
    tolerance: 0.18
    unit: percent of maximum
  data: elsewhere
  where: OSF 2y47s (https://osf.io/2y47s/), named in the dataset's archive description and not in the paper
  criterion: The ANOVA of fig5-phasic-tone-type. The printed F(2,44) is recorded as printed; a factor of two
    levels has one degree of freedom, and p = .09 is that of F(1,44). Reproduced when handgrip is
    larger with p < .10 (S1) and both means are within tolerance (one printed SE). Partially reproduced
    when only the test and direction hold. O1 and O9 are open.
- id: fig5-phasic-oddball-handgrip
  statement: Pupil dilation to oddball tones is larger after handgrip (3.63) than in controls (2.48).
  source: Results, Tonic and phasic pupillary activity during the oddball task, paragraph 3; Figure 5
  quote: For the oddball tones, we found a significant main effect of grip condition on pupil dilation
    response, F (1,44) = 5.68, p =.02, partial η 2 = .11, such that the dilation in the handgrip group ( M
    = 3.63, SE = .34) was significantly greater than the dilation in the control group ( M = 2.48, SE =
    .34)
  statistics:
  - about: main effect of grip condition, oddball tones
    test: 2 x 3 between-subjects ANOVA
    statistic: F(1,44) = 5.68
    p: 0.02
    n: 25 control and 25 handgrip participants
  expected:
  - quantity: handgrip group, phasic response to oddball tones
    value: 3.63
    tolerance: 0.34
    unit: percent of maximum
  - quantity: control group, phasic response to oddball tones
    value: 2.48
    tolerance: 0.34
    unit: percent of maximum
  data: elsewhere
  where: OSF 2y47s (https://osf.io/2y47s/), named in the dataset's archive description and not in the paper
  criterion: Phasic measure of P3 for oddball tones, with P1, P2 and S1. Reproduced when the grip effect has p
    < .05 with handgrip larger and both means within tolerance (one printed SE). Partially reproduced when
    only the test holds. O1 and O9 are open.
- id: fig5-phasic-novel-standard-null
  statement: Pupil dilation to novel and to standard tones does not differ significantly between handgrip
    and control.
  source: Results, Tonic and phasic pupillary activity during the oddball task, paragraph 3; Figure 5
  quote: In contrast, the other ANOVAs did not show any significant differences in the pupil dilation
    response to novel and standard tones between the two grip conditions
  data: elsewhere
  where: OSF 2y47s (https://osf.io/2y47s/), named in the dataset's archive description and not in the paper
  criterion: A claim of absence, judged on the paper's test, the grip effect of the ANOVA of
    fig5-phasic-oddball-handgrip run on novel and on standard tones. Reproduced when p > .05 for both,
    not reproduced when either is significant. Give the means. O1 and O9 are open.
- id: fig3b-lc-contrast-group
  statement: LC MRI contrast differs between the groups and is highest in postmenopausal women. It is
    significantly higher than in women on hormonal contraception but not than in luteal women, and the
    two younger groups do not differ.
  source: Results, LC MRI contrast; Figure 3B
  quote: revealed a significant effect of group, F (2,81) = 4.55, p = .013, partial η 2 = .10 ...
    postmenopausal women had the highest LC MRI contrast values. Post-hoc t-tests revealed that the two
    younger groups did not differ significantly from each other ( p = .33). Postmenopausal women had
    significantly greater LC contrast than the younger women on hormonal contraceptives ( p = .006) but
    not the younger luteal women ( p = .17)
  statistics:
  - about: main effect of group
    test: 2 x 3 ANOVA
    statistic: F(2,81) = 4.55
    p: 0.013
    n: 87 participants
  - about: luteal against hormonal contraception
    test: post-hoc t-test
    p: 0.33
  - about: postmenopausal against hormonal contraception
    test: post-hoc t-test
    p: 0.006
  - about: postmenopausal against luteal
    test: post-hoc t-test
    p: 0.17
  criterion: LC contrast by L1, test by S1. Reproduced when the group effect has p < .05, postmenopausal women
    have the highest mean and the three post hoc tests fall on the same side of .05 as in the
    paper. Partially reproduced when the group effect holds with postmenopausal highest and a post hoc
    test differs. The raters' values are used if they are deposited, and the regions are placed again
    otherwise. O1, O2 and O7 are open.
- id: fig6a-component-matches-fpn
  statement: One of the 20 components of the tensor ICA of the oddball scans matches the right
    frontoparietal network of Laird et al. (2011), with a spatial correlation of .47, and matches none of
    their other 19 networks as well (next highest .20).
  source: Results, Tensor independent component analysis, paragraph 2; Figure 6A
  quote: The component most strongly correlated to Laird et al.'s right frontoparietal network ( r = .47)
    from our independent component analysis is shown in Figure 6A ... No other correlations were as high
    (the next highest was r = .20)
  data: with_inputs
  expected:
  - quantity: spatial correlation of the component with Laird network 15
    value: 0.47
    tolerance: 0.047
  - quantity: highest spatial correlation of the component with the other 19 networks
    value: 0.2
    tolerance: 0.02
  criterion: Component analysis and choice by F1, with the correlation as the mean over voxels of the product
    of the two Z-scored images (Results, same section, paragraph 1). The outside input is the set of 20
    network maps of Laird et al. (2011). Reproduced when both correlations are within tolerance (10%).
    Partially reproduced when the component's best match among the 20 networks is network 15 but a value
    is outside tolerance. O4 and O6 are open. Exclusions as in the Methods (87 participants).
- id: fpn-responds-to-oddball-and-novel
  statement: The right frontoparietal component follows the task events. It responds to oddball and to novel
    sounds, but not significantly to standard sounds.
  source: Results, Tensor independent component analysis, paragraph 3
  quote: This right frontoparietal network component had a strong full model fit, F (12,166) = 15.61, p <
    .001 ... this component was strongly related to both oddball, z = 6.91, p < .001, and novel, z = 4.75,
    p < .001, but not standard, z = 0.83, p = .20, sounds during the task
  statistics:
  - about: full model fit
    test: F-test of the GLM on the component's time course
    statistic: F(12,166) = 15.61
    p: 0.001
    p_relation: "<"
  - about: oddball
    test: contrast in the tensor ICA
    statistic: z = 6.91
    p: 0.001
    p_relation: "<"
  - about: novel
    test: contrast in the tensor ICA
    statistic: z = 4.75
    p: 0.001
    p_relation: "<"
  - about: standard
    test: contrast in the tensor ICA
    statistic: z = 0.83
    p: 0.2
  data: with_inputs
  depends_on:
  - fig6a-component-matches-fpn
  criterion: GLM of the chosen component's time course (F1). The printed p-values are one-sided for their z.
    Reproduced when the full model, oddball and novel each have p < .05 with positive z, and standard has p
    > .05, one-sided. Partially reproduced when oddball and novel hold and standard is also significant,
    or when only oddball holds. O4 and O5 are open.
- id: fpn-oddball-over-novel-over-standard
  statement: The right frontoparietal component responds most strongly to oddball targets, then to novel
    sounds, and least to standard sounds.
  source: Results, Tensor independent component analysis, paragraph 3
  quote: Both the oddball > novel contrast, z = 2.71, p = .0034, and the novel > standard contrast, z =
    5.15, p < .001, were significant, as well as the oddball > standard contrast, z = 7.77, p < .001. Thus,
    this component responded most strongly to oddball targets, then to novel sounds, and least of all to
    standard sounds
  statistics:
  - about: oddball > novel
    test: contrast in the tensor ICA
    statistic: z = 2.71
    p: 0.0034
  - about: novel > standard
    test: contrast in the tensor ICA
    statistic: z = 5.15
    p: 0.001
    p_relation: "<"
  - about: oddball > standard
    test: contrast in the tensor ICA
    statistic: z = 7.77
    p: 0.001
    p_relation: "<"
  data: with_inputs
  depends_on:
  - fig6a-component-matches-fpn
  criterion: Contrasts of the GLM of fpn-responds-to-oddball-and-novel. Reproduced when all three have p < .05,
    one-sided, in the stated direction. Partially reproduced when oddball > standard and one other hold. O4
    and O5 are open.
- id: fig6b-handgrip-increases-fpn
  statement: Participants who did the handgrip load more on the right frontoparietal component during the
    oddball task (2.43) than controls (1.80).
  source: Results, Tensor independent component analysis, paragraph 4; Figure 6B
  quote: participants that completed the handgrip task ( M = 2.43, SE = .19) loaded more onto this component
    during the task than did those who did not complete the handgrip task ( M = 1.80, SE = .19), F (1,81) =
    5.44, p = .022
  statistics:
  - about: main effect of condition
    test: 2 x 3 ANOVA
    statistic: F(1,81) = 5.44
    p: 0.022
    n: 87 participants
  data: with_inputs
  depends_on:
  - fig6a-component-matches-fpn
  criterion: Loadings of each participant on the component (F1), test by S1. Reproduced when the condition
    effect has p < .05 with handgrip higher, not reproduced otherwise. Give the means beside the paper's. O1
    and O4 are open.
- id: fig6b-older-lower-fpn
  statement: Postmenopausal women load less on the right frontoparietal component (1.47) than women on
    hormonal contraception (2.39) and luteal women (2.48).
  source: Results, Tensor independent component analysis, paragraph 4; Figure 6B
  quote: The main effect of group, F (2,81) = 5.66, p = .005, η 2 = .12, emerged because postmenopausal
    women loaded less onto this component during the task sequence ( M = 1.47, SE = .24) than did either
    the younger hormone contraception group ( M = 2.39, SE = .23) or the younger luteal phase group ( M =
    2.48, SE = .23)
  statistics:
  - about: main effect of group
    test: 2 x 3 ANOVA
    statistic: F(2,81) = 5.66
    p: 0.005
    n: 87 participants
  data: with_inputs
  depends_on:
  - fig6a-component-matches-fpn
  criterion: The ANOVA of fig6b-handgrip-increases-fpn. Reproduced when the group effect has p < .05 and
    postmenopausal women have the lowest mean, not reproduced otherwise. The paper reports no pairwise
    test here; the post hoc tests of O2 are shown beside it. O1 and O4 are open.
- id: fpn-younger-groups-similar
  statement: The two groups of younger women do not differ significantly in the activation of the
    frontoparietal network during the task.
  source: Discussion, paragraph 3
  quote: The two groups of younger women with different hormone statuses did not show significant differences
    in frontoparietal network activation during the task
  data: with_inputs
  depends_on:
  - fig6a-component-matches-fpn
  criterion: A claim of absence. The paper names no test for it here. The test is taken to be the post hoc
    t-test it uses for the other measures (Results, Behavioral performance; LC MRI contrast), on the
    loadings of luteal women against women on hormonal contraception, alpha .05, two-sided. Reproduced
    when it is not significant under both readings of O2. Give the difference. O4 is open.
- id: fpn-no-condition-by-group
  statement: The effect of handgrip on frontoparietal network loading does not differ significantly between
    the groups, so that older women benefit about as much as younger women.
  source: Results, Tensor independent component analysis, paragraph 4; Abstract
  quote: There was not a significant interaction effect ( p = .64)
  statistics:
  - about: condition by group interaction
    test: 2 x 3 ANOVA
    p: 0.64
    n: 87 participants
  data: with_inputs
  depends_on:
  - fig6a-component-matches-fpn
  criterion: A claim of absence, judged on the paper's test, the interaction in the ANOVA of
    fig6b-handgrip-increases-fpn. Reproduced when p > .05, not reproduced otherwise. Give the handgrip
    minus control difference in each group. O1 and O4 are open.
- id: fpn-older-handgrip-like-young-control
  statement: Older women who did the handgrip show a frontoparietal network loading comparable to that of
    younger women who did not.
  source: Discussion, second to last paragraph; Figure 6B
  quote: when older women performed an arousing handgrip task just beforehand, they showed increases in
    frontoparietal network integration that were comparable to younger adults in the no-handgrip condition
  data: with_inputs
  depends_on:
  - fig6a-component-matches-fpn
  criterion: A claim of absence for which the paper reports no test or number. The test is taken to be the
    paper's post hoc t-test (O2), on loadings, alpha .05, two-sided, of postmenopausal handgrip women
    against (a) the two younger control cells pooled and (b) each of them. Reproduced when no difference
    is significant under either reading. Give the cell means and differences, as cells of 14 and 15 women
    have little power. O4 is open.
- id: lc-fpn-connectivity-no-group-effects
  statement: Functional connectivity of the LC with the right frontoparietal network during the oddball task
    does not differ significantly by handgrip condition or hormone group, and the two do not interact.
  source: Results, LC-frontoparietal network connectivity analysis from dual regression
  quote: between-subjects ANOVA on the LC-frontoparietal connectivity scores for each participant yielded
    no significant main effects or interactions
  data: with_inputs
  depends_on:
  - fig6a-component-matches-fpn
  criterion: A claim of absence, judged on the paper's test, S1 on the connectivity scores of F2, alpha .05.
    Reproduced when neither main effect nor the interaction is significant, not reproduced when one is.
    Give the cell means. O1, O4, O7 and O8 are open.
- id: fig7a-lc-contrast-fpn-connectivity
  statement: Participants with higher LC MRI contrast have stronger LC connectivity with the right
    frontoparietal network, also when age and handgrip condition are controlled for.
  source: Results, Relationship with LC structural contrast, paragraph 1; Figure 7A
  quote: participants with greater structural LC MRI contrast had higher LC-frontoparietal network
    connectivity, r (85) = .25, p = .017 ( Figure 7A ). This correlation remained significant when age was
    partialled out, r (84) = .27, p = .011, as well as when both age and handgrip condition were partialled
    out, r (83) = .27, p = .012
  statistics:
  - about: correlation
    test: correlation
    statistic: r(85) = .25
    p: 0.017
    n: 87 participants
  - about: age partialled out
    test: partial correlation
    statistic: r(84) = .27
    p: 0.011
    n: 87 participants
  - about: age and handgrip condition partialled out
    test: partial correlation
    statistic: r(83) = .27
    p: 0.012
    n: 87 participants
  data: with_inputs
  depends_on:
  - fig6a-component-matches-fpn
  criterion: LC contrast by L1 and connectivity scores by F2, correlated by S2. Reproduced when all three
    correlations are positive with p < .05. Partially reproduced when one or two of them are. Give each r
    beside the paper's. O4, O7 and O8 are open.
- id: fig7b-lc-contrast-rt
  statement: With age controlled for, participants with higher LC MRI contrast respond faster to oddball
    targets, also when handgrip condition is controlled for as well.
  source: Results, Relationship with LC structural contrast, paragraph 2; Figure 7B
  quote: participants with higher LC MRI contrast responded faster to the oddball targets, r (84) = −.29, p =
    .008 ( Figure 7B ). This correlation remained significant after controlling for grip condition as well,
    r (83) = −.30, p = .006
  statistics:
  - about: age partialled out
    test: partial correlation
    statistic: r(84) = -.29
    p: 0.008
    n: 87 participants
  - about: age and grip condition partialled out
    test: partial correlation
    statistic: r(83) = -.30
    p: 0.006
    n: 87 participants
  criterion: LC contrast by L1 and response time by B1, correlated by S2. Reproduced when both partial
    correlations are negative with p < .05. Partially reproduced when one is. Give each r beside the
    paper's. O7 is open.
- id: fig7c-lc-contrast-pupil
  statement: Participants with higher LC MRI contrast show larger oddball-evoked pupil dilations, also when
    age, or age and condition, are controlled for.
  source: Results, Relationship with LC structural contrast, paragraph 3; Figure 7C
  quote: Oddball-evoked pupil dilations were also positively correlated with LC MRI contrast, r (48) = 0.29,
    p = .040, which remained significant after controlling for age and after controlling for both age and
    condition ( p 's < .05
  statistics:
  - about: correlation
    test: correlation
    statistic: r(48) = 0.29
    p: 0.04
    n: 50 participants
  - about: age partialled out, and age and condition partialled out
    test: partial correlations
    p: 0.05
    p_relation: "<"
    n: 50 participants
  data: with_inputs
  criterion: LC contrast by L1 from the dataset, and the oddball-evoked dilation from the pupil recordings (P1
    to P3; OSF 2y47s as named in the archive description), for the 50 participants of the phasic
    analysis, correlated by S2. Reproduced when all three correlations are positive with p < .05.
    Partially reproduced when one or two are. O7, O9 and O10 are open.
- id: fig8-pupil-rt
  statement: Participants with larger oddball-evoked pupil dilations detect oddballs faster, also when age,
    or age and condition, are controlled for.
  source: Results, Relationship with pupil dilation, paragraph 2; Figure 8
  quote: greater oddball-evoked pupil dilations were associated with faster oddball detection, r (48) = −.39
    p = .005. This relationship also remained significant after controlling for age, r (47) = −.39 p = .005
    ( Figure 8 ), and controlling for both age and condition, r (46) = −.38 p = .008
  statistics:
  - about: correlation
    test: correlation
    statistic: r(48) = -.39
    p: 0.005
    n: 50 participants
  - about: age partialled out
    test: partial correlation
    statistic: r(47) = -.39
    p: 0.005
    n: 50 participants
  - about: age and condition partialled out
    test: partial correlation
    statistic: r(46) = -.38
    p: 0.008
    n: 50 participants
  data: with_inputs
  criterion: Response time by B1 from the dataset, and the phasic response to oddball tones minus that to
    standard tones (Results, same section, paragraph 1) from the pupil recordings (P1 to P3; OSF 2y47s as
    named in the archive description), for the 50 participants of the phasic analysis, correlated by S2.
    Reproduced when all three correlations are negative with p < .05. Partially reproduced when one or
    two are. O9 is open.
E
python tools/claims_check.py claims/mather-2020.yaml paper/10.1016-j.neuroimage.2020.116560.txt
grep -n -i "rather\|—\|–" claims/mather-2020.yaml
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/mather-2020.yaml'))['claims']
print(len(c),*(sum(k in x for x in c) for k in('quote','statistics','criterion','expected')))
from collections import Counter;print(Counter(x.get('data','dataset') for x in c), sum(len(x.get('statistics',[])) for x in c))
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -ld scripts; ls -la scripts | head; rm -rf "$TMPDIR/et"
```

```
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 05:58 scripts
crw-rw-rw- 1 nobody nogroup 1, 3 Dec 31 05:58 scripts
```

**Agent**

I wrote `claims/mather-2020.yaml` with 36 claims. The checker passes with 0 problems: every quote was found word for word, and so were all 52 p-values. Nothing is committed.

**Text read**
- I read the PubMed Central full text (PMC7061882), which is the accepted, unedited manuscript with full Methods and legends.
- It cites no supplement. The version of record, a PDF, the figure images and the reference list were not supplied, and I took no value from a figure.
- **Code:** the only repository the paper links is `EmotionCognitionLab/ET-remove-artifacts`, read at 4e37f5b, with default settings taken from 98c907e. It settles the pupil blink-cleaning step only.

**Claims**

| | Count |
|---|---|
| Claims | 36 |
| With quotes | 36 |
| With statistics | 29 (52 entries) |
| With criteria | 36 |
| With expected values | 16 |
| Data: dataset alone | 14 |
| Data: with outside inputs | 12 |
| Data: elsewhere | 10 |

- **Expected values:** tolerances are the printed standard errors, or 10% for the two spatial correlations. ICA loadings are not targets, because their unit depends on software scaling.
- **Pupil data:** the ten pupil-only claims point to OSF 2y47s. That project is named in the archive's description, as quoted in the registry's match record, and not in the paper. I did not open it.

**Details the paper leaves open (O1 to O10 in the file)**
- **O1, ANOVA:** type III with marginal means, or type II with raw means.
- **O2, post hoc tests:** two-sample t-tests, or pooled ANOVA error.
- **O3, false alarm rate:** over all 108 non-target tones, or the sum of the standard and novel rates.
- **O4, BOLD preprocessing:** the paper describes none. Readings are FSL defaults, the same without smoothing, or the same with motion or noise components removed.
- **O5, the 12-regressor model:** event types with derivatives and motion parameters, four response functions per event type, or the three event types alone.
- **O6, template correlation:** over all voxels, or within the brain mask.
- **O7, LC (locus coeruleus) "3 x 3 cross":** five voxels or nine. Raters placed it by eye.
- **O8, LC group mask:** built from crosses or from peak voxels. The 74 participants used are not listed.
- **O9, missing pupil trials:** judged on the analysis windows, or on the whole trial.
- **O10, dilation in Figure 7C:** the oddball response, or oddball minus standard.
- **In single criteria:** the per-sample test in Figure 2 is unnamed. So are the tests behind two Discussion claims: that the younger groups are similar, and that older handgrip women resemble younger controls.

**Missing for some claims**
- The paper gives no address for the Laird et al. (2011) network maps. All frontoparietal network claims need them.
- The paper does not say whether the raters' LC placements were deposited.
- Units for estradiol and progesterone are not printed.

**Inconsistencies in the paper, noted in the file**
- The progesterone post hoc text says the two younger groups both differ (p = .003) and do not differ (p = .38).
- Two F-tests on the two-level handgrip factor are printed with 2 degrees of freedom.
- The abstract says handgrip speeded detection, but the Results call it a trend (p = .068). The claim follows the Results.

I left out three things as claims: group ages, the progesterone trend by condition, and the sample-by-sample comparison in Figure 4.

## End of run

17 turns, 5 minutes, $1.75 at API prices, result: success.
