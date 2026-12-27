# uhlmann-2020 · claims · run 52027294015

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims | head -50; wc paper/*.txt; grep -n '^#' docs/protocol.md; cat claims/fouke-2025.yaml
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/aead3d33-4540-47cd-82c2-f6e39bdb9af5/tool-results/bi4glgz0j.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 36,
 "limit": 180
}
```

```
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
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
[... 160 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-hbm.24958.txt",
 "limit": 620
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1002-hbm.24958.txt",
 "offset": 620
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; cat tools/claims_check.py; ls; grep -rl -i zenodo claims | head; grep -rn 2621302 --include=* . 2>/dev/null | cut -c1-600 | head
```

```
total 1060
drwxr-xr-x  2 runner runner    4096 Dec 26 23:59 .
drwxr-xr-x 20 runner runner    4096 Dec 27 00:00 ..
-rw-r--r--  1 runner runner 1000032 Dec 26 23:59 10.1002-hbm.24958.supp-HBM-41-2474-s001.docx
-rw-r--r--  1 runner runner   72963 Dec 26 23:59 10.1002-hbm.24958.txt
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
[... 146 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 450,475p targets/zenodo.json | cut -c1-1500; cat schemas/claims.schema.json; ls papers/datasets | grep uhl; cat papers/datasets/uhlmann-2020.yaml; curl -sS https://zenodo.org/api/records/2621302 | python3 -c "import json,sys; m=json.load(sys.stdin)['metadata']; print(m['title'],m.get('description'),m.get('related_identifiers'))"
```

**Agent calls Bash**

```bash
cd claims; grep -lE "SPM|voxel" *.yaml | head; sed -n 1,40p seyedolmohadesin-2026.yaml | cut -c1-200
```

Result: the fetched text is not kept.

```
aimon-2019.yaml
arsenault-2019.yaml
bierlich-2024.yaml
bouabid-2026.yaml
cross-2024.yaml
erb-2018.yaml
huang-2017.yaml
jarzebowski-2026.yaml
kalugin-2026.yaml
kay-2008.yaml
# Claims for Seyedolmohadesin et al. (2026), "Whole-brain chemosensory responses of both C. elegans
# sexes", Current Biology 36, 4803-4816, on dandiset 000981.
#
# Provenance. Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions),
# 2026-10-22, protocol pilot-10 as stated in docs/protocol.md. No data of the dandiset were seen;
# only its title and description on the archive ("Datasets for the Current Biology paper", 47 assets).
#
# Text read. The version of record (PDF supplied by a person, text extracted with PyMuPDF), in
# paper/10.1016-j.cub.2026.08.040.txt: main text, STAR Methods, and the supplement's Figures S1 to
# S20 with their legends. Data S1 to S4 (spreadsheets behind Figures 2 to 5) and Videos S1 and S2
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd 
python3 -c "
from scipy import stats
for d in (66,88): print(d, stats.t.isf(.001,d))
print(2*stats.t.sf(3.959,22), [(F,(F-1)/(F+23),F/(F+22),stats.f.sf(F,1,22)) for F in (20.762,7.524,23.599,.185,.986,2.541,1.737,2.142,1.88)])"
git ls-remote https://github.com/wichmann-lab/psignifit.git | head
mkdir -p $TMPDIR/ps; for f in psignifit.m getThreshold.m getSlopePC.m getSlope.m; do echo "== $f"; curl -sS -o $TMPDIR/ps/$f https://raw.githubusercontent.com/wichmann-lab/psignifit/master/$f; done; wc $TMPDIR/ps/*
grep -nE "expType|threshPC|widthalpha|sigmoidName|fixedPars|estimateType" $TMPDIR/ps/psignifit.m | head -60; cat $TMPDIR/ps/getThreshold.m | head -70
```

**Agent calls Bash**

```bash
cd  ls entries | grep -i zenodo | head -3; grep -n "deviation\|flexible factorial" -i claims/huang-2017.yaml claims/erb-2018.yaml | head; grep -n "Common method" -A25 claims/seyedolmohadesin-2026.yaml | cut -c1-160
```

Result: the fetched text is not kept.

```
claims/huang-2017.yaml:133:    mV for 1 mA stimulation (standard deviation pooled across electrodes and subjects
claims/huang-2017.yaml:254:    in cortical electrodes ( Figure 5F vs. Figure 5G ; standard deviation of measured field
40:# Common methods, cited once here and named in the criteria.
41-#
42-# RESPONSE (Methods, Calculating stimulus onset and offset responses; code compile_all_traces.ipynb,
43-# normalized_odor_response). For each neuron and stimulus presentation, the onset response is the
44-# mean dF/F0 over the 40 frames (15 s) from stimulus onset, F0 the mean of the 10 frames (3.75 s)
45-# before onset; the offset response is the mean dF/F0 over the 40 frames after offset, F0 the mean of
46-# the 10 frames before offset. The code takes onset frames from config.py (181, 340, 500, ... 4818,
47-# 30 presentations), offset = onset + 40 frames, and the stimulus at each position from the
48-# recording's stimulus order.
49-#
50-# EXCLUSION (Methods, same section). Per neuron class, sex and stimulus, the means of the 15 s before
51-# onset, during delivery and after offset (onset F0) are pooled over cycles, animals and the class's
52-# neurons; a presentation with any of the three below Q1 - 5 IQR or above Q3 + 5 IQR is excluded. The
53-# code (Fig2&3_prepare_data.ipynb) also excludes, with the same 5 IQR rule, presentations whose range
54-# (max - min of dF/F0) in any of the three windows is extreme; keeps only identifications with
55-# confidence 1; drops presentations with more than 7 missing frames of 120; and blanks time ranges
56-# and ganglia listed per recording in a spreadsheet not in the repository. The Methods name only the
57-# outlier rule. Two readings are run: (a) the Methods' rule alone; (b) the code's filters as well, as
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import math
def sf(x,d,n=40000,U=400):
    c=math.gamma((d+1)/2)/math.gamma(d/2)/math.sqrt(d*math.pi)
    b=math.atan(x/math.sqrt(d)); h=(math.pi/2-b)/n
    f=lambda th: math.cos(th)**(d-1)
    s=f(b)+f(math.pi/2)+sum((4 if i%2 else 2)*f(b+i*h) for i in range(1,n))
    return c*math.sqrt(d)*s*h/3
def q(p,d):
    lo,hi=0,20
    for _ in range(40):
        m=(lo+hi)/2
        if sf(m,d,2000)>p: lo=m
        else: hi=m
    return lo
print({d:round(q(.001,d),4) for d in (22,66,88)}, 2*sf(3.959,22))
for F in (20.762,7.524,23.599,.185,.986,.744,2.541,1.036,1.737,.769,1.941,.868,2.142,1.88):
    print(F, round((F-1)/(F+23),4), round(F/(F+22),4), round(2*sf(math.sqrt(F),22),4))
E
python3 $TMPDIR/t.py
cat > claims/uhlmann-2020.yaml <<'E'
# Claims for Uhlmann et al. (2020), "Seeing your own or someone else's hand moving in accordance
# with your action: The neural interaction of agency and hand identity", Human Brain Mapping,
# doi:10.1002/hbm.24958. The paper names one dataset, Zenodo 2621302.
#
# Provenance. Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-26, protocol as stated in docs/protocol.md. No data or file of the dataset was seen, only
# its title and description on the archive ("Data supporting the findings of the publication", with
# details said to be in a readme file).
#
# Text read. The published open-access article as served by Europe PMC (PMC7268012, JATS XML
# flattened), in paper/10.1002-hbm.24958.txt, with the text of the supplement (Appendix S1,
# HBM-41-2474-s001.docx) at the end of that file. No PDF was supplied, so the plots of the main
# figures were not seen, only their legends. Video S1 is a demonstration of the task and was not
# seen. No claim rests on a value read from a plot.
#
# Code. The paper links no analysis code. It names SPM12, Psignifit4 and SPSS24. Where a criterion
# below refers to the defaults of Psignifit4, they were read in that toolbox's own repository
# (https://github.com/wichmann-lab/psignifit, commit 5f7241f6288c7dd3e1b34353118ca919ad28e51b,
# psignifit.m and getThreshold.m). That is third-party software, not the paper's code, and the
# paper does not state its version or options.
#
# The data the paper used. 24 right-handed healthy adults were measured. One, who detected no delay
# in the active self condition, was excluded, leaving 23 (12 female, 20 to 35 years, mean 26.43).
# Within-subjects design, agency (active or passive movement) by hand identity ("self", a live video
# of the own hand, or "other", a recorded hand of a person of the opposite sex). Each trial showed a
# hand for 4 s, moving with the participant's movement of a handle at a delay of 0, 83, 167, 250, 333
# or 417 ms (plus 43 ms of setup delay), then a yes or no answer to "Delay?". fMRI session, two runs
# of 48 trials (96 trials, 24 per condition, each delay 4 times per condition). Preparatory session
# 5 to 19 days earlier, one run of 48 trials (12 per condition). Measured variables are the yes or no
# answers, movement durations, ratings after the experiment (10-point scales) and BOLD images (3 T,
# TR 1,650 ms, 330 volumes per run, 34 slices, 3 x 3 x 4.6 mm).
#
# METHODS SHARED BY SEVERAL CRITERIA, named in them.
#
# PSYCHOMETRIC FIT (Methods, Behavioral data analysis). Trials with no movement or no response are
# excluded (0.8% of all trials). For each participant and condition the proportion of "yes" answers
# at each delay is fitted with a cumulative normal function in Psignifit4. The threshold is the delay
# at which the fitted function gives a "yes" probability of .50. The slope is the standard deviation
# of the fitted function. Delays are the nominal 0 to 417 ms, because the Results say that the 43 ms
# of setup delay must still be added to the threshold means. The 23 participants of the final sample
# are used.
#   Open in the paper, whether the asymptotes of the function (guess and lapse rates) were fitted or
#   fixed. Two readings are run.
#     (a) Psignifit4's defaults (experiment type YesNo, both asymptotes free, default priors, MAP
#         estimate), as the paper names the toolbox and no option.
#     (b) both asymptotes fixed at 0, as the paper says only that "cumulative normal functions" were
#         fitted.
#   These are readings of a method, so the outcome is the one both give. When they differ, the
#   protocol's rule applies (the reading the paper best supports, as an assumption, or blocked).
#   Under (a) the .50 point of the fitted function and the midpoint of its sigmoid can differ. The
#   paper's definition is the .50 point (getThreshold at 0.5); the midpoint is shown as a variant.
#   Psignifit4 returns a width (5% to 95% of the sigmoid), not a standard deviation; for a cumulative
#   normal the standard deviation is the width divided by 3.29.
#   If the dataset gives thresholds and slopes per participant, those are the paper's own fits and
#   the ANOVAs are run on them, with the refits as a check where the answers are also given.
#
# ANOVA (Methods, Behavioral data analysis; Results, Behavioral results, paragraph 1). Repeated
# measures, factors agency (active, passive) and hand identity (self, other), 23 participants, so
# F(1, 22) for every effect, alpha .05 (given in the Methods for the sensitivity analysis). The
# partial omega squared values printed in the main text agree with (F - 1) / (F + 23).
#
# GROUP MAPS (Methods, Functional and anatomical data preprocessing and analysis). SPM12.
#   Per participant. Realignment, runs with more than 3 mm translation excluded (n = 1),
#   coregistration, segmentation, normalization to MNI at 2 mm, 8 mm FWHM smoothing. A general linear
#   model with one regressor per condition for the time a hand was on the screen, regressors of no
#   interest for the cues, the delay questions and six motion parameters, the canonical hemodynamic
#   response and a 128 s high-pass filter. Each condition is contrasted with the implicit baseline.
#   Group. The four contrast images of the 23 participants enter a flexible factorial model, and
#   one-sided t contrasts are taken. Voxels with p < .001 uncorrected (the paper gives T = 3.19) in
#   clusters of at least 83 voxels of 2 mm, the extent the paper's Monte-Carlo simulation gave for a
#   corrected p < .05. The paper's 3.19 and 83 are used as given; the simulation is not rerun.
#   Locations are labelled with the AAL atlas.
#   Open in the paper, whether the flexible factorial model has a subject factor. Two readings.
#     (a) no subject factor. With 92 images and four condition means there are 88 degrees of freedom,
#         for which one-sided p = .001 is T = 3.19, the value the paper prints.
#     (b) a subject factor. 66 degrees of freedom, for which p = .001 is T = 3.22.
#   The printed threshold supports (a), which decides the outcome; (b) is run and shown.
#   Also open, and shown only if they turn out to matter. The variance assumptions between conditions
#   (SPM's default for a repeated factor is dependent levels with unequal variance), the connectivity
#   that defines a cluster (SPM's 18 neighbours is the standard choice), the AAL version, and whether
#   slice timing was corrected (the Methods list no such step).
#
# FINDING A REPORTED CLUSTER. The paper prints peaks, not a rule for comparing two maps. This is a
# judging rule of this file, not a method of the paper. A reported cluster is found when a
# suprathreshold cluster of the same contrast contains the voxel at the reported main peak, or has a
# local maximum within 8 mm of it (the smoothing kernel). The expected T values and cluster sizes
# have a tolerance of 10%, the protocol's default, as the paper gives no uncertainty for them.
#
# Expected means have the printed standard error of the mean as tolerance (the paper's own
# uncertainty); other expected values have 10%.
schema_version: 2
paper: doi:10.1002/hbm.24958
claims:
- id: fig3b-threshold-agency
  statement: Delay detection thresholds are higher for active (229 ms) than for passive (183 ms)
    movements, a main effect of agency.
  source: Results, Behavioral results, paragraph 1; Figure 3b
  quote: The analysis of thresholds revealed a main effect of agency, F (1, 22) = 20.762, p < .001,
    ω p 2 = 0.452, with higher thresholds (i.e., longer delays needed for detection) for active (
    M = 229 ms, SEM = 16 ms) than for passive ( M = 183 ms, SEM = 18 ms) movements.
  statistics:
  - test: repeated-measures ANOVA, main effect of agency
    statistic: F(1, 22) = 20.762, partial omega squared = 0.452
    p: 0.001
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: mean threshold, active
    value: 229
    tolerance: 16
    unit: ms
  - quantity: mean threshold, passive
    value: 183
    tolerance: 18
    unit: ms
  - quantity: F(1, 22), main effect of agency on thresholds
    value: 20.762
    tolerance: 2.08
  criterion: PSYCHOMETRIC FIT and ANOVA as in the opening comment, on thresholds. Reproduced when
    the main effect of agency has p < .05 with the active mean higher and the two means and F are
    within tolerance. Partially reproduced when the effect holds in that direction but a value is
    outside its tolerance. Not reproduced otherwise.
- id: fig3b-threshold-agency-self
  statement: When participants see their own hand, thresholds are higher for active (223 ms) than
    for passive (185 ms) movements.
  source: Results, Behavioral results, paragraph 1; Figure 3b
  quote: This effect was significant during both “self” trials, F (1, 22) = 7.524, p = .012, ω p 2
    = 0.214 (active self ... M = 223 ms, SEM = 18 ms; passive self ... M = 185 ms, SEM = 17 ms)
  statistics:
  - test: effect of agency within self trials
    statistic: F(1, 22) = 7.524, partial omega squared = 0.214
    p: 0.012
    n: 23 participants
  expected:
  - quantity: mean threshold, active self
    value: 223
    tolerance: 18
    unit: ms
  - quantity: mean threshold, passive self
    value: 185
    tolerance: 17
    unit: ms
  - quantity: F(1, 22), effect of agency within self trials
    value: 7.524
    tolerance: 0.75
  criterion: PSYCHOMETRIC FIT as in the opening comment. The paper does not name the test of agency
    within one hand identity. Its F has 1 and 22 degrees of freedom, which is the repeated-measures
    comparison of the two conditions over 23 participants with their own error term (the square of
    the paired t), and that is the test used. Reproduced when p < .05 with the active mean higher
    and the means and F are within tolerance; partially reproduced when the effect holds in that
    direction but a value is outside its tolerance; not reproduced otherwise.
- id: fig3b-threshold-agency-other
  statement: When participants see someone else's hand, thresholds are higher for active (235 ms)
    than for passive (182 ms) movements.
  source: Results, Behavioral results, paragraph 1; Figure 3b
  quote: and “other” trials, F (1, 22) = 23.599, p < .001, ω p 2 = 0.485 (active other ... M = 235
    ms, SEM = 17 ms; passive other ... M = 182 ms, SEM = 21 ms
  statistics:
  - test: effect of agency within other trials
    statistic: F(1, 22) = 23.599, partial omega squared = 0.485
    p: 0.001
    p_relation: "<"
    n: 23 participants
  expected:
  - quantity: mean threshold, active other
    value: 235
    tolerance: 17
    unit: ms
  - quantity: mean threshold, passive other
    value: 182
    tolerance: 21
    unit: ms
  - quantity: F(1, 22), effect of agency within other trials
    value: 23.599
    tolerance: 2.36
  criterion: As for fig3b-threshold-agency-self, on the other trials.
- id: threshold-no-hand-identity-effect
  statement: Thresholds do not differ significantly between trials showing the own hand and trials
    showing someone else's hand.
  source: Results, Behavioral results, paragraph 1
  quote: Neither the main effect of hand identity nor the interaction between agency and hand
    identity were significant, F (1, 22) = 0.185, p = .671, ω p 2 = −0.035
  statistics:
  - test: repeated-measures ANOVA, main effect of hand identity
    statistic: F(1, 22) = 0.185, partial omega squared = -0.035
    p: 0.671
    n: 23 participants
  criterion: A claim of absence. PSYCHOMETRIC FIT and ANOVA as in the opening comment, on
    thresholds. Reproduced when the main effect of hand identity has p of .05 or more; not
    reproduced when p < .05. F, partial omega squared and the difference of the means are given
    either way.
- id: threshold-no-interaction
  statement: The effect of agency on thresholds does not depend significantly on whose hand is seen.
  source: Results, Behavioral results, paragraph 1
  quote: Neither the main effect of hand identity nor the interaction between agency and hand
    identity were significant ... and F (1, 22) = 0.986, p = .332, ω p 2 = −0.0006, respectively.
  statistics:
  - test: repeated-measures ANOVA, interaction of agency and hand identity
    statistic: F(1, 22) = 0.986, partial omega squared = -0.0006
    p: 0.332
    n: 23 participants
  criterion: A claim of absence. PSYCHOMETRIC FIT and ANOVA as in the opening comment, on
    thresholds. Reproduced when the interaction has p of .05 or more; not reproduced when p < .05.
    F, partial omega squared and the interaction in ms (active minus passive, self minus other) are
    given either way.
- id: slope-no-effects
  statement: The slopes of the psychometric functions show no significant effect of agency, of hand
    identity, or of their interaction.
  source: Results, Behavioral results, paragraph 1
  quote: The analysis of slopes revealed no significant effects, agency, F (1, 22) = 0.744, p =
    .398, ω p 2 = −0.011; hand identity, F (1, 22) = 2.541, p = .125, ω p 2 = 0.060; agency × hand
    identity, F (1, 22) = 1.036, p = .320, ω p 2 = 0.001.
  statistics:
  - about: agency
    test: repeated-measures ANOVA
    statistic: F(1, 22) = 0.744, partial omega squared = -0.011
    p: 0.398
    n: 23 participants
  - about: hand identity
    test: repeated-measures ANOVA
    statistic: F(1, 22) = 2.541, partial omega squared = 0.060
    p: 0.125
    n: 23 participants
  - about: interaction of agency and hand identity
    test: repeated-measures ANOVA
    statistic: F(1, 22) = 1.036, partial omega squared = 0.001
    p: 0.320
    n: 23 participants
  criterion: A claim of absence. PSYCHOMETRIC FIT and ANOVA as in the opening comment, on slopes
    (the standard deviations of the fitted functions). Reproduced when all three effects have p of
    .05 or more; not reproduced when any has p < .05. F and partial omega squared of each are given
    either way.
- id: movement-duration-no-difference
  statement: Movement durations do not differ significantly between active (1,228 ms) and passive
    (1,239 ms) movements.
  source: Methods, Procedure, paragraph 1
  quote: A paired t ‐test showed no significant differences in movement durations between active and
    passive movements, t (22) = 0.214, p = .833, d = 0.05
  statistics:
  - test: paired t-test
    statistic: t(22) = 0.214, d = 0.05
    p: 0.833
    n: 23 participants
  criterion: A claim of absence. A paired t-test of each participant's mean movement duration,
    active against passive. Reproduced when p is .05 or more; not reproduced when p < .05. The two
    means (paper, active 1,228 ms with SEM 29, passive 1,239 ms with SEM 45) and d are given either
    way. The paper does not say from which session the durations come. The sentence stands in the
    description of the preparatory session, which allows (a) that session or (b) the fMRI session,
    whose 96 trials the reported analyses are based on (Methods, Experimental design, paragraph 2).
    Whichever sessions the dataset has are tested. The outcome is the one they give, and the
    protocol's rule for differing readings applies when they disagree.
- id: ownership-rating-self-higher
  statement: After scanning, participants rate the displayed hand as feeling more like their own
    in self trials (7.61 of 10) than in other trials (4.83 of 10).
  source: Methods, Procedure, paragraph 3; Supplementary Table 1, Q1a and Q1b
  quote: A paired t ‐test revealed that the displayed hand felt more like their own hand during
    “self” compared to “other” trials (“self” ... M = 7.61, SEM = 0.52; “other” ... M = 4.83, SEM =
    0.60), t (22) = 3.959, p = .001, d = 0.83.
  statistics:
  - test: paired t-test
    statistic: t(22) = 3.959, d = 0.83
    p: 0.001
    n: 23 participants
  expected:
  - quantity: mean rating, self trials
    value: 7.61
    tolerance: 0.52
  - quantity: mean rating, other trials
    value: 4.83
    tolerance: 0.60
  - quantity: t(22), self against other
    value: 3.959
    tolerance: 0.396
  criterion: A paired t-test of the two ratings over the 23 participants. Reproduced when p < .05
    with the self rating higher and the means and t are within tolerance; partially reproduced when
    the difference holds in that direction but a value is outside its tolerance; not reproduced
    otherwise.
- id: tables1-hands-distinguishable
  statement: Participants rate the two hands as dissimilar (2.74 on a scale from 1, very dissimilar,
    to 10) and as easy to tell apart (1.70 on a scale from 1, very easy, to 10).
  source: Supplement, section 1, Supplementary Table 1, Q2 and Q3
  inferred: Read from the group means and scale labels of Supplementary Table 1. The supplement's
    text only says that the mean response values are listed there.
  expected:
  - quantity: mean rating of similarity (Q2)
    value: 2.74
    tolerance: 0.42
  - quantity: mean rating of difficulty to distinguish (Q3)
    value: 1.70
    tolerance: 0.25
- id: prep-threshold-no-effects
  statement: In the preparatory session, thresholds show no significant effect of agency, of hand
    identity, or of their interaction.
  source: Supplement, section 2, Results from the preparatory session
  quote: The analysis of thresholds revealed no significant effects, agency, F(1, 22) = 1.737, p =
    .201, ωp2 = 0.029; hand identity, F(1, 22) = 0.769, p = .390, ωp2 < 0; agency × hand identity,
    F(1, 22) = 1.941, p = .177, ωp2 = 0.038.
  statistics:
  - about: agency
    test: repeated-measures ANOVA
    statistic: F(1, 22) = 1.737, partial omega squared = 0.029
    p: 0.201
    n: 23 participants
  - about: hand identity
    test: repeated-measures ANOVA
    statistic: F(1, 22) = 0.769, partial omega squared < 0
    p: 0.390
    n: 23 participants
  - about: interaction of agency and hand identity
    test: repeated-measures ANOVA
    statistic: F(1, 22) = 1.941, partial omega squared = 0.038
    p: 0.177
    n: 23 participants
  criterion: A claim of absence. PSYCHOMETRIC FIT and ANOVA as in the opening comment, on the
    thresholds of the one preparatory run (the supplement names the same toolbox and ANOVAs).
    Reproduced when all three effects have p of .05 or more; not reproduced when any has p < .05.
    F and partial omega squared of each are given either way.
- id: prep-slope-no-effects
  statement: In the preparatory session, slopes show no significant effect of agency, of hand
    identity, or of their interaction.
  source: Supplement, section 2, Results from the preparatory session
  quote: Similarly, no significant effects were observed in terms of the slopes, agency, F(1, 22) =
    0.868, p = .362, ωp2 < 0; hand identity, F(1, 22) = 2.142, p = .157, ωp2 = 0.089; agency × hand
    identity, F(1, 22) = 1.880, p = .184, ωp2 = 0.035.
  statistics:
  - about: agency
    test: repeated-measures ANOVA
    statistic: F(1, 22) = 0.868, partial omega squared < 0
    p: 0.362
    n: 23 participants
  - about: hand identity
    test: repeated-measures ANOVA
    statistic: F(1, 22) = 2.142, partial omega squared = 0.089
    p: 0.157
    n: 23 participants
  - about: interaction of agency and hand identity
    test: repeated-measures ANOVA
    statistic: F(1, 22) = 1.880, partial omega squared = 0.035
    p: 0.184
    n: 23 participants
  criterion: A claim of absence. As for prep-threshold-no-effects, on slopes. Reproduced when all
    three effects have p of .05 or more; not reproduced when any has p < .05. The effect size
    printed for hand identity (0.089) does not follow from its F as the paper's others do, which
    would give 0.045; it equals the partial eta squared for that F. It does not enter the outcome.
- id: figs1-prep-threshold-direction
  statement: In the preparatory session, thresholds are descriptively higher for active (200 ms)
    than for passive (184 ms) movements.
  source: Supplement, section 2, Results from the preparatory session; Supplementary Figure 1
  quote: threshold values indicated that detection performance in the preparatory session was
    descriptively worse during active (M = 200 ms, SEM = 17 ms) than passive trials (M = 184 ms,
    SEM = 15 ms
  expected:
  - quantity: mean threshold in the preparatory session, active
    value: 200
    tolerance: 17
    unit: ms
  - quantity: mean threshold in the preparatory session, passive
    value: 184
    tolerance: 15
    unit: ms
  criterion: PSYCHOMETRIC FIT as in the opening comment, on the preparatory run. A descriptive
    claim, for which the paper reports a nonsignificant test (prep-threshold-no-effects).
    Reproduced when the active mean is higher than the passive mean and both are within tolerance;
    partially reproduced when only the direction holds; not reproduced otherwise.
- id: table1-passive-over-active
  statement: Across both hand identities, active movements give less BOLD activation than passive
    ones in a large cluster with peaks in the right precuneus, left superior frontal gyrus and right
    superior parietal lobule, and in clusters in the right superior temporal gyrus, right cerebellar
    lobule VIII and right postcentral gyrus.
  source: Results, Main effects of agency and hand identity, paragraph 1; Table 1, Passive > Active;
    Figure 4, top row
  quote: This contrast revealed a large cluster with local maxima in the right precuneus, the left
    superior frontal gyrus, and the right superior parietal lobule ... Further clusters were found in
    the right superior temporal gyrus, the lobule VIII of the right cerebellum and the right
    postcentral gyrus.
  statistics:
  - test: t contrast in a flexible factorial model, passive over active
    statistic: peak T = 6.79 (precuneus), 5.51 (superior temporal gyrus), 4.07 (cerebellum), 3.78
      (postcentral gyrus)
    p: 0.05
    p_relation: "<"
    corrected: Monte-Carlo cluster extent, voxel p < .001, at least 83 voxels
    n: 23 participants
  expected:
  - quantity: peak T, right precuneus (18, -48, 42)
    value: 6.79
    tolerance: 0.68
  - quantity: size of the precuneus cluster
    value: 29552
    tolerance: 2955
    unit: voxels
  - quantity: peak T, right superior temporal gyrus (44, -16, -6)
    value: 5.51
    tolerance: 0.55
  - quantity: size of the superior temporal cluster
    value: 321
    tolerance: 32
    unit: voxels
  - quantity: peak T, right cerebellum lobule VIII (20, -58, -50)
    value: 4.07
    tolerance: 0.41
  - quantity: size of the cerebellar cluster
    value: 124
    tolerance: 12
    unit: voxels
  - quantity: peak T, right postcentral gyrus (62, -8, 22)
    value: 3.78
    tolerance: 0.38
  - quantity: size of the postcentral cluster
    value: 178
    tolerance: 18
    unit: voxels
  criterion: GROUP MAPS as in the opening comment, contrast (passive self + passive other) >
    (active self + active other). Reproduced when all four clusters are found (rule in the opening
    comment) with peak T and size within tolerance. Partially reproduced when at least one cluster
    is found but a cluster is missing or a value is outside its tolerance. Not reproduced when none
    is found.
- id: passive-over-active-visual-areas
  statement: The large cluster of reduced activation for active movements also covers visual areas,
    namely the lingual, middle occipital, calcarine, fusiform, superior occipital, cuneus and
    inferior occipital regions of both hemispheres, and the right posterior superior temporal sulcus.
  source: Results, Main effects of agency and hand identity, paragraph 1
  quote: Apart from the local maxima, this cluster also covered areas involved in visual processing
    (bilateral lingual gyrus, bilateral middle occipital gyrus, bilateral calcarine sulcus, bilateral
    fusiform gyrus, bilateral superior occipital gyrus, bilateral cuneus, bilateral inferior
    occipital gyrus, right posterior superior temporal sulcus).
  statistics:
  - test: t contrast in a flexible factorial model, passive over active
    p: 0.05
    p_relation: "<"
    corrected: Monte-Carlo cluster extent, voxel p < .001, at least 83 voxels
    n: 23 participants
  depends_on:
  - table1-passive-over-active
  criterion: In the cluster of table1-passive-over-active that holds the right precuneus peak, the
    voxels in each of the 14 AAL regions named (seven areas, two hemispheres) are counted. The paper
    gives no smallest number of voxels for "covered", so any voxel counts and the share of each
    region covered is shown. Reproduced when all 14 have voxels in the cluster, partially reproduced
    for 7 to 13, not reproduced below 7. The posterior superior temporal sulcus is not an AAL
    region and the paper does not say how it was identified, so it does not enter the outcome; the
    cluster's voxels in the right superior and middle temporal regions are listed with their
    coordinates.
- id: table1-active-over-passive-none
  statement: No cluster is significantly more activated during active than during passive movements.
  source: Results, Main effects of agency and hand identity, paragraph 1; Table 1, Active > Passive
  quote: The opposite contrast [(active self + active other) > (passive self + passive other)]
    yielded no significant clusters.
  criterion: A claim of absence. GROUP MAPS as in the opening comment, contrast (active self +
    active other) > (passive self + passive other). Reproduced when no cluster of at least 83 voxels
    passes the voxel threshold; not reproduced when any does. The largest T and the largest cluster
    are given either way.
- id: table1-other-over-self
  statement: Seeing someone else's hand gives more activation than seeing the own hand in a cluster
    covering the left hippocampus, amygdala and parahippocampus, and in clusters in the middle
    temporal gyrus of both hemispheres.
  source: Results, Main effects of agency and hand identity, paragraph 2; Table 1, Other > Self;
    Figure 4, bottom row
  quote: This contrast revealed a cluster encompassing the left hippocampus, the left amygdala, and
    the left parahippocampus. Further clusters were found in the bilateral middle temporal gyrus
  statistics:
  - test: t contrast in a flexible factorial model, other over self
    statistic: peak T = 4.40 (left hippocampus), 3.98 (right middle temporal gyrus), 3.73 (left
      middle temporal gyrus)
    p: 0.05
    p_relation: "<"
    corrected: Monte-Carlo cluster extent, voxel p < .001, at least 83 voxels
    n: 23 participants
  expected:
  - quantity: peak T, left hippocampus (-14, -6, -18)
    value: 4.40
    tolerance: 0.44
  - quantity: size of the hippocampal cluster
    value: 140
    tolerance: 14
    unit: voxels
  - quantity: peak T, right middle temporal gyrus (64, -42, -2)
    value: 3.98
    tolerance: 0.40
  - quantity: size of the right middle temporal cluster
    value: 179
    tolerance: 18
    unit: voxels
  - quantity: peak T, left middle temporal gyrus (-56, -46, -10)
    value: 3.73
    tolerance: 0.37
  - quantity: size of the left middle temporal cluster
    value: 87
    tolerance: 8.7
    unit: voxels
  criterion: GROUP MAPS as in the opening comment, contrast (active other + passive other) >
    (active self + passive self). Reproduced when all three clusters are found (rule in the opening
    comment) with peak T and size within tolerance, and the first has voxels in the left
    hippocampus, amygdala and parahippocampal regions of the AAL atlas. Partially reproduced when at
    least one cluster is found but another part fails. Not reproduced when none is found.
- id: table1-self-over-other
  statement: Seeing the own hand gives more activation than seeing someone else's hand in a cluster
    in the calcarine region of both hemispheres that extends to the left lingual gyrus.
  source: Results, Main effects of agency and hand identity, paragraph 2; Table 1, Self > Other
  quote: The opposite contrast [(active self + passive self) > (active other + passive other)]
    revealed a significant cluster in the bilateral calcarine gyrus, extending to the left lingual
    gyrus.
  statistics:
  - test: t contrast in a flexible factorial model, self over other
    statistic: peak T = 6.63 (right calcarine sulcus)
    p: 0.05
    p_relation: "<"
    corrected: Monte-Carlo cluster extent, voxel p < .001, at least 83 voxels
    n: 23 participants
  expected:
  - quantity: peak T, right calcarine sulcus (10, -94, 10)
    value: 6.63
    tolerance: 0.66
  - quantity: size of the calcarine cluster
    value: 2815
    tolerance: 282
    unit: voxels
  criterion: GROUP MAPS as in the opening comment, contrast (active self + passive self) > (active
    other + passive other). Reproduced when the cluster is found (rule in the opening comment) with
    peak T and size within tolerance, and has voxels in both calcarine regions and the left lingual
    region of the AAL atlas. Partially reproduced when the cluster is found but another part fails.
    Not reproduced when it is not found.
- id: table2-interaction-parietal
  statement: The reduction of activation for active against passive movements is stronger for the
    own than for someone else's hand in the angular gyrus of both hemispheres and the precuneus.
  source: Results, Interaction between agency and hand identity, paragraph 1; Table 2; Figure 5a
  quote: The contrast revealed several supra‐threshold clusters in parietal, frontal and temporal
    cortices ... More specifically, parietal regions encompassed the bilateral angular gyrus and the
    precuneus.
  statistics:
  - test: t contrast in a flexible factorial model, interaction of agency and hand identity
    statistic: peak T = 3.95 (left angular gyrus), 3.82 (right angular gyrus), 3.75 (left precuneus)
    p: 0.05
    p_relation: "<"
    corrected: Monte-Carlo cluster extent, voxel p < .001, at least 83 voxels
    n: 23 participants
  expected:
  - quantity: peak T, left angular gyrus (-42, -68, 50)
    value: 3.95
    tolerance: 0.40
  - quantity: size of the left angular cluster
    value: 367
    tolerance: 37
    unit: voxels
  - quantity: peak T, right angular gyrus (58, -62, 30)
    value: 3.82
    tolerance: 0.38
  - quantity: size of the right angular cluster
    value: 173
    tolerance: 17
    unit: voxels
  - quantity: peak T, left precuneus (-2, -56, 34)
    value: 3.75
    tolerance: 0.38
  - quantity: size of the precuneus cluster
    value: 155
    tolerance: 16
    unit: voxels
  criterion: GROUP MAPS as in the opening comment, contrast (passive self > active self) > (passive
    other > active other), that is weights +1 passive self, -1 active self, -1 passive other, +1
    active other. Reproduced when all three clusters are found (rule in the opening comment) with
    peak T and size within tolerance. Partially reproduced when at least one is found but a cluster
    is missing or a value is outside its tolerance. Not reproduced when none is found.
- id: table2-interaction-frontal
  statement: The reduction of activation for active against passive movements is stronger for the
    own than for someone else's hand in the left middle frontal gyrus, the superior frontal gyrus of
    both hemispheres and the right medial frontal gyrus.
  source: Results, Interaction between agency and hand identity, paragraph 1; Table 2; Figure 5a
  quote: Frontal regions included the left middle frontal gyrus, the bilateral superior frontal
    gyrus, and the right medial frontal gyrus.
  statistics:
  - test: t contrast in a flexible factorial model, interaction of agency and hand identity
    statistic: peak T = 4.71 (left middle frontal gyrus), 4.38 (left superior frontal gyrus), 3.98
      (right superior frontal gyrus), 3.71 (right medial frontal gyrus)
    p: 0.05
    p_relation: "<"
    corrected: Monte-Carlo cluster extent, voxel p < .001, at least 83 voxels
    n: 23 participants
  expected:
  - quantity: peak T, left middle frontal gyrus (-46, 24, 44)
    value: 4.71
    tolerance: 0.47
  - quantity: size of the left middle frontal cluster
    value: 243
    tolerance: 24
    unit: voxels
  - quantity: peak T, left superior frontal gyrus (-12, 26, 60)
    value: 4.38
    tolerance: 0.44
  - quantity: size of the left superior frontal cluster
    value: 269
    tolerance: 27
    unit: voxels
  - quantity: peak T, right superior frontal gyrus (10, 30, 62)
    value: 3.98
    tolerance: 0.40
  - quantity: size of the right superior frontal cluster
    value: 106
    tolerance: 11
    unit: voxels
  - quantity: peak T, right medial frontal gyrus (4, 54, -14)
    value: 3.71
    tolerance: 0.37
  - quantity: size of the right medial frontal cluster
    value: 98
    tolerance: 9.8
    unit: voxels
  criterion: As for table2-interaction-parietal, on these four clusters.
- id: table2-interaction-temporal
  statement: The reduction of activation for active against passive movements is stronger for the
    own than for someone else's hand in the right middle temporal gyrus.
  source: Results, Interaction between agency and hand identity, paragraph 1; Table 2; Figure 5a
  quote: Finally, activation in the temporal lobule was found in the right middle temporal gyrus.
  statistics:
  - test: t contrast in a flexible factorial model, interaction of agency and hand identity
    statistic: peak T = 4.17 (right middle temporal gyrus)
    p: 0.05
    p_relation: "<"
    corrected: Monte-Carlo cluster extent, voxel p < .001, at least 83 voxels
    n: 23 participants
  expected:
  - quantity: peak T, right middle temporal gyrus (64, -20, -18)
    value: 4.17
    tolerance: 0.42
  - quantity: size of the right middle temporal cluster
    value: 89
    tolerance: 8.9
    unit: voxels
  criterion: As for table2-interaction-parietal, on this one cluster. Partially reproduced when it is
    found but T or size is outside its tolerance.
- id: interaction-not-in-sensory-areas
  statement: The reduction of activation for active movements in sensory areas is not significantly
    modulated by hand identity.
  source: Discussion, The role of the interaction between agency and hand identity in self-other
    distinction, paragraph 1; Table 2
  quote: neither the neural suppression effect in sensory areas nor delay detection performances were
    significantly modulated by hand identity. Instead, the interaction effect was found in areas
    linked to higher‐order social‐cognitive processing.
  criterion: A claim of absence, judged on the interaction contrast of table2-interaction-parietal
    at the paper's thresholds. The sensory areas are those in which the paper reports suppression
    and which its Discussion calls sensory (same section, paragraph 2), the postcentral gyrus and
    the visual areas listed in passive-over-active-visual-areas, as AAL regions of both hemispheres.
    Reproduced when no suprathreshold cluster has its peak or a local maximum in one of them; not
    reproduced when one does. Voxels of any cluster that reach into them, and the largest
    interaction T within them, are given either way. The right posterior superior temporal sulcus,
    also named there, is not an AAL region and does not enter the outcome.
- id: fig5b-interaction-pattern
  statement: In the interaction clusters, the reduction of the BOLD signal for active compared to
    passive movements is larger when the own hand is seen than when someone else's hand is seen.
  source: Figure 5b; Discussion, paragraph 1
  quote: The interaction pattern revealed that BOLD suppression for active compared to passive
    movements was stronger when participants were viewing their own compared to someone else's hand.
  depends_on:
  - table2-interaction-parietal
  - table2-interaction-frontal
  - table2-interaction-temporal
  criterion: For each of the eight clusters of Table 2, the first principal component (eigenvariate)
    of the contrast images over the cluster's voxels, averaged over the 23 participants per
    condition with its SEM (Figure 5 legend). Reproduced when, in every cluster found, passive minus
    active is positive for self and larger for self than for other; partially reproduced when that
    holds in some of them; not reproduced when in none. The clusters are selected by the same
    contrast, so the direction of the interaction follows from their selection, and only the
    positive sign for self is a further test. The legend does not say whether the eigenvariates
    were adjusted for effects of no interest. The unadjusted ones are used, since the group model
    as described has no covariates, and this is stated as an assumption.
- id: figs2-overlap-with-agency
  statement: The interaction clusters overlap with the clusters less activated for active than for
    passive movements, by 90% in the left superior frontal gyrus, 86% in the left precuneus, 67% in
    the left angular gyrus, 36% in the right medial frontal gyrus, 29% in the right angular gyrus,
    9% in the left middle frontal gyrus and 3% in the right superior frontal gyrus.
  source: Supplement, section 3; Supplementary Figure 2
  quote: There was overlap in the left superior frontal gyrus (90%), the left precuneus (86%), the
    left angular gyrus (67%), the right medial frontal gyrus (36%), the right angular gyrus (29%),
    the left middle frontal gyrus (9%), and the right superior frontal gyrus (3%; percentage values
    refer to the amount of overlap in clusters activated by the interaction contrast
  depends_on:
  - table1-passive-over-active
  - table2-interaction-parietal
  - table2-interaction-frontal
  expected:
  - quantity: overlap, left superior frontal gyrus
    value: 90
    tolerance: 9
    unit: "%"
  - quantity: overlap, left precuneus
    value: 86
    tolerance: 8.6
    unit: "%"
  - quantity: overlap, left angular gyrus
    value: 67
    tolerance: 6.7
    unit: "%"
  - quantity: overlap, right medial frontal gyrus
    value: 36
    tolerance: 3.6
    unit: "%"
  - quantity: overlap, right angular gyrus
    value: 29
    tolerance: 2.9
    unit: "%"
  - quantity: overlap, left middle frontal gyrus
    value: 9
    tolerance: 0.9
    unit: "%"
  - quantity: overlap, right superior frontal gyrus
    value: 3
    tolerance: 0.5
    unit: "%"
  criterion: For each interaction cluster, the share of its voxels that also lie in a suprathreshold
    cluster of the passive over active contrast (Supplement, section 3). The 3% has a tolerance of
    0.5, the rounding of the printed value, which is wider than 10% of it. Reproduced when all seven
    shares are within tolerance, partially reproduced when at least four of the seven are, not
    reproduced otherwise. The share for the right middle temporal cluster, which the supplement does
    not list, is shown.
- id: figs2-no-overlap-with-other-over-self
  statement: The interaction clusters do not overlap with the clusters more activated by someone
    else's hand than by the own hand.
  source: Supplement, section 3; Supplementary Figure 2
  quote: There was no overlap between regions from the interaction contrast and the other > self
    contrast.
  depends_on:
  - table1-other-over-self
  - table2-interaction-parietal
  - table2-interaction-frontal
  - table2-interaction-temporal
  criterion: Reproduced when no voxel lies in both a suprathreshold cluster of the interaction
    contrast and one of the other over self contrast, both at the thresholds of GROUP MAPS in the
    opening comment; not reproduced when any does. The number of shared voxels is given.
- id: tables2-precentral-over-baseline
  statement: The left precentral gyrus, contralateral to the moving hand, is activated against
    baseline during both active and passive movements.
  source: Results, Main effects of agency and hand identity, paragraph 1; Supplement, section 4,
    Supplementary Table 2 and Supplementary Figure 3
  quote: This analysis revealed activations in the contralateral precentral gyrus for both active and
    passive movements
  statistics:
  - about: active over baseline
    test: t contrast in a flexible factorial model
    statistic: T = 12.77 at the left precentral gyrus
    p: 0.05
    p_relation: "<"
    corrected: Monte-Carlo cluster extent, voxel p < .001, at least 83 voxels
    n: 23 participants
  - about: passive over baseline
    test: t contrast in a flexible factorial model
    statistic: T = 12.95 at the left precentral gyrus
    p: 0.05
    p_relation: "<"
    corrected: Monte-Carlo cluster extent, voxel p < .001, at least 83 voxels
    n: 23 participants
  expected:
  - quantity: T, left precentral gyrus (-42, -22, 64), active over baseline
    value: 12.77
    tolerance: 1.28
  - quantity: T, left precentral gyrus (-40, -12, 62), passive over baseline
    value: 12.95
    tolerance: 1.30
  criterion: GROUP MAPS as in the opening comment, contrasts (active self + active other) > baseline
    and (passive self + passive other) > baseline. Reproduced when, in both, a suprathreshold
    cluster has a local maximum in the left precentral region of the AAL atlas within 8 mm of the
    reported one, with T within tolerance. Partially reproduced when both contrasts have
    suprathreshold voxels in the left precentral region but a peak or T does not match. Not
    reproduced when either contrast has none there.
E
python tools/claims_check.py claims/uhlmann-2020.yaml paper/10.1002-hbm.24958.txt; grep -nE "—|\brather\b" claims/uhlmann-2020.yaml; git status --short
grep -c "criterion:" claims/uhlmann-2020.yaml; grep -c "statistics:" claims/uhlmann-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/uhlmann-2020.yaml`. `tools/claims_check.py` reports 25 claims, 24 quotes, 25 statistical values and 0 problems. Nothing was committed.

**Text read**
- I read the published open-access article as served by Europe PMC (PMC7268012), including the Methods, both fMRI tables and the full text of supplement Appendix S1.
- No PDF was supplied, so I saw the main figures only through their legends. No claim uses a value read from a plot.
- The paper links no analysis code. I read the public Psignifit4 repository (commit 5f7241f) for the toolbox defaults only.
- Of the dataset, I saw only the title and description on the archive.

**Claims**

| | Count |
|---|---|
| Claims | 25 |
| With a quote | 24 |
| Marked `inferred` (two questionnaire means, Supplementary Table 1) | 1 |
| With statistics | 18 |
| With a criterion | 24 |

The claim without a criterion is the questionnaire one, which its expected values settle. The claims cover:
- behaviour in the scanner and preparatory sessions
- movement durations
- hand ratings
- the fMRI main effects, interaction, overlap and baseline results

**Details the paper leaves open**
- **Psychometric fit:** the paper does not say how the guess and lapse rates were handled. The readings are (a) Psignifit4 defaults, both free, or (b) both fixed at 0.
- **Group fMRI model:** the paper does not say whether it had a subject factor. The readings are (a) none or (b) included. The printed threshold of T = 3.19 fits (a), with 88 degrees of freedom; (b) would give 3.22. Reading (a) decides and (b) is shown.
- **Movement durations:** the session is not stated. The readings are (a) preparatory or (b) fMRI.
- **Agency effect within each hand identity:** the test is not named. F(1, 22) implies a paired comparison with its own error term, which is what the criterion uses.
- **Figure 5b eigenvariates:** adjustment is not stated. Unadjusted values are used, as an assumption.
- **Posterior superior temporal sulcus:** the paper does not say how it was identified, and it is not a region of the AAL atlas used for labelling. It is reported but does not affect the outcome.
- **Smaller settings:** the variance assumptions, cluster connectivity, AAL version and slice timing are listed in the opening comment.

**For the second reader to check**
- The paper gives no rule for matching clusters between maps. I set one: the reported peak lies inside a cluster, or a local maximum lies within 8 mm of it. The file labels this as its own judging rule. The cut-offs for "partially reproduced" are also mine.
- The supplement's effect size for hand identity on preparatory slopes (0.089) does not follow from its F value, which gives 0.045. It equals partial eta squared, so it is noted and left out of the outcome.

**Missing from the paper:** nothing that stopped a claim from being written. The Psignifit4 options and the full group model specification are the gaps most likely to matter for the author.

## End of run

12 turns, 3 minutes, $1.24 at API prices, result: success.
