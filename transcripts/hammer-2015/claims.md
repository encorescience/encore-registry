# hammer-2015 · claims · run 52898859981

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
ls -la paper claims tools; wc paper/*.txt; grep -rl ds002424 . --include=* 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -laR paper; wc paper/*.txt; grep -rl ds002424 papers docs claims | head; ls claims | grep -i hammer; cat papers/datasets/hammer-2015.yaml; cat tools/claims_check.py | head -80; grep -l "OPENNEURO\|openneuro" claims/*.yaml | head -5
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.dcn.2015.06.002.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds002424.yaml; cat schemas/claims.schema.json; head -c 9000 claims/aminoff-2015.yaml
```

```
# Whether each paper OpenNeuro:ds002424 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds002424
date: '2026-12-31'
papers:
- doi: 10.1016/j.dcn.2015.06.002
  relation: given
  checks:
    text: true
    title_in_text: true
    names_this: false
    names_others: []
  verdict: primary
  by: agent
  reason: The paper's fMRI study of boys with and without ADHD doing four visuospatial 2-back tasks (large or small reward, with or without trial-by-trial feedback) matches the dataset's children, tasks and technique, and the dataset lists the paper among its references with all six of the paper's authors as contributors. The paper does not name the dataset, and it used 34 of what are now 79 subjects, so which subjects it used has to be worked out.
  evidence:
  - source: Experimental procedures, Participants
    quote: Seventeen boys with a prior diagnosis of ADHD combined type and 17 age-matched Normal Control (NC) boys participated in the experiment.
[... 471 more lines not kept]
```

**Agent**

The full text is complete and cites no supplement or code. I'm checking the printed statistics against each other first, because that settles some details the Methods leave open.

**Agent calls Bash**

```bash
grep -n -i "supplement\|github\|available at\|appendix\|http" paper/*.txt | cut -c1-300; python3 - <<'E'
try:
    from scipy.stats import f,t
except ImportError:
    print("no scipy"); raise SystemExit
for F in [3.19,4.31,5.65,17.81,5.11,7.67,18.52,4.01,6.48,3.43,17.51,7.98,5.32,2.33,1.76,2.00,4.53,6.70,5.17,2.65,2.29,2.59,1.69]:
    print(F,"df32 %.5f df128 %.5f eta %.3f"%(f.sf(F,1,32),f.sf(F,1,128),F/(F+32)))
print("chance",2*t.sf(2.91,16)*4, t.sf(2.91,16)*4)
for r in [.58,.42,.53,.51,.34,.13,.14,.32]:
    T=r*(32/(1-r*r))**.5; print(r,8*t.sf(T,32))
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
from math import *
def sf(x,v,n=200000,):
    c=exp(lgamma((v+1)/2)-lgamma(v/2))/sqrt(v*pi)
    h=x/n; s=0
    g=lambda u:c*(1+u*u/v)**(-(v+1)/2)
    s=g(0)+g(x)+sum((4 if i%2 else 2)*g(i*h) for i in range(1,2000)) if False else None
    n=4000;h=x/n
    s=(g(0)+g(x)+sum((4 if i%2 else 2)*g(i*h) for i in range(1,n)))*h/3
    return .5-s
for F in [3.19,4.31,5.65,17.81,5.11,7.67,18.52,4.01,6.48,3.43,17.51,7.98,5.32,2.33,1.76,2.00,4.53,6.70,5.17,2.65,2.29,2.59,1.69]:
    print(F,"df32 %.5f df128 %.5f eta %.3f"%(2*sf(sqrt(F),32),2*sf(sqrt(F),128),F/(F+32)))
print("chance",8*sf(2.91,16),4*sf(2.91,16))
for r in [.58,.42,.53,.51,.34,.13,.14,.32]:
    print(r,8*sf(r*sqrt(32/(1-r*r)),32))
print("LRFB t for corrected .087 two-sided:",[ (x/100,8*sf(x/100,32)) for x in (236,241,246,270)])
for a,b in [((14.4,2.0),(1.8,1.8)),((37.4,8.8),(9.2,7.9)),((103,15.1),(118.7,12.7)),((10.5,.9),(10.9,.9))]:
    print((a[0]-b[0])/sqrt((a[1]**2+b[1]**2)/17))
E
```

```
3.19 df32 0.08357 df128 0.07646 eta 0.091
4.31 df32 0.04600 df128 0.03989 eta 0.119
5.65 df32 0.02360 df128 0.01894 eta 0.150
17.81 df32 0.00019 df128 0.00005 eta 0.358
5.11 df32 0.03073 df128 0.02548 eta 0.138
7.67 df32 0.00927 df128 0.00645 eta 0.193
18.52 df32 0.00015 df128 0.00003 eta 0.367
4.01 df32 0.05377 df128 0.04734 eta 0.111
6.48 df32 0.01593 df128 0.01210 eta 0.168
3.43 df32 0.07327 df128 0.06633 eta 0.097
17.51 df32 0.00021 df128 0.00005 eta 0.354
7.98 df32 0.00808 df128 0.00549 eta 0.200
5.32 df32 0.02771 df128 0.02269 eta 0.143
2.33 df32 0.13673 df128 0.12937 eta 0.068
1.76 df32 0.19401 df128 0.18699 eta 0.052
2.0 df32 0.16696 df128 0.15973 eta 0.059
4.53 df32 0.04110 df128 0.03522 eta 0.124
6.7 df32 0.01438 df128 0.01076 eta 0.173
5.17 df32 0.02983 df128 0.02465 eta 0.139
2.65 df32 0.11336 df128 0.10601 eta 0.076
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/hammer-2015.yaml <<'E'
# Claims for Hammer, Tennekoon, Cooke, Gayda, Stein & Booth (2015), "Feedback associated with
# expectation for larger-reward improves visuospatial working memory performances in children with
# ADHD", Developmental Cognitive Neuroscience, doi:10.1016/j.dcn.2015.06.002, on OpenNeuro ds002424.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC4536089, JATS XML flattened to text), with
# the main text, Experimental procedures, figure legends and Tables 1 to 5. The text cites no
# supplement. Not supplied: the images of Figures 1 to 5 and the reference list. The post hoc
# p-values printed only inside Figures 2, 3C, 4A and 5 are therefore not recorded, and no value was
# read from a figure.
# Code: the paper links no analysis code. It names SPM8, ArtRepair, SPSS, Matlab and E-Prime, which
# are general tools, so no open detail is settled by code.
# Seen of the dataset: no data and no listing of its files. The registry's record of the match between
# paper and dataset (papers/match/openneuro-ds002424.yaml) was read. It says that the dataset now has
# 79 subjects, against the paper's 34. The paper gives no participant identifiers (O1).
#
# Data the paper used (Experimental procedures).
# - 34 right-handed boys, native English speakers: 17 with ADHD combined type (off medication for at
#   least 24 h) and 17 age-matched normal controls (NC). Age 10.5 +- 0.9 and 10.9 +- 0.9 years.
#   Inattentive and hyperactive-impulsive K-SADS-PL scores of 6 or more (of 9) on both in ADHD,
#   with one boy at 5 on the second; 4 or less on both in NC. Also a parent ADHD rating scale and
#   performance-IQ.
# - Four functional scans per boy, one per condition, order counterbalanced: large or small reward,
#   with or without trial-by-trial feedback. Below, LR and SR are large and small reward, FB and
#   noFB are feedback and no feedback.
# - Each scan: a 48-trial spatial 2-back (VSWM) task with a fixation task before and after it, in
#   which a key is pressed when the cross changes colour (4/12 of the trials). A trial is 2 s (letter
#   1200 ms, then 800 ms). 145 images, TR 2 s, 32 interleaved slices, 2 x 2 x 4 mm effective voxels, 3 T.
#   48 trials of 2 s fill 96 s of the 290 s scan. The paper does not say how long each fixation task
#   lasts or how the rest is filled, so onsets are to be taken from the dataset's event records.
# - One T1-weighted image (1 mm).
# - Measured: responses and reaction times, A-prime, hit-rate, false-alarm rate, BOLD, head movement.
#
# Shared methods, cited in the criteria by letter.
# M1 Behaviour (Behavioral measures). H = hits / (hits + misses); F = false alarms / (false alarms +
#    correct rejections); A' = 0.5 + sign(H-F) x ((H-F)^2 + |H-F|) / (4 max(H,F) - 4 H F). One value
#    per boy and condition. A' is 0.5 when H = F, which is the formula's chance value.
# M2 Three-way ANOVA (Results, Behavioral results). Group (ADHD, NC) between subjects; Reward and
#    Feedback within subjects; F(1, 32). Threshold p < 0.05.
# M3 Post hoc t-tests (Results, Behavioral results; Figure 2 legend). Between groups, independent
#    samples t-tests, one per condition, Bonferroni corrected for four comparisons. Two-sided: the
#    printed p-values of t(16) = 2.91 and of the Table 3 correlations are the two-sided ones times 4.
#    Between conditions within a group, t-tests; paired, since the same boys did all conditions (the
#    paper does not write "paired"). See O3 for their correction.
# M4 Preprocessing (Image preprocessing). SPM8: slice timing; realignment to the 24th image;
#    coregistration; T1 normalized to the MNI305 template, linear and non-linear, applied to the
#    functional images; 4 x 4 x 8 mm FWHM smoothing; ArtRepair, replacing images with movement
#    above 4 mm (up to 9 per scan) by interpolation from the two adjacent images; high-pass 256 s.
# M5 First-level GLM (Image preprocessing). Only trials with a correct response are modelled, onset
#    locked to the start of the trial. Replaced images are deweighted. The mean beta of the fixation
#    tasks is subtracted from that of the VSWM task ("An executive network ...", paragraph 1).
# M6 Group map ("Brain network associated with the VSWM tasks in Normal Controls", Table 4 and
#    Figure 3 legends). All four VSWM tasks against all fixation tasks, and the reverse; grey matter
#    mask of the Talairach Daemon atlas, dilate = 3; voxel p < 0.0002 uncorrected; cluster p < 0.01
#    FWE; cluster size at least 50 voxels. NC boys only for the fROIs.
# M7 fROI values ("An executive network ...", paragraph 1). Mean beta over a Table 4 cluster, per boy
#    and condition, VSWM minus fixation. Then the ANOVA of M2. The printed p-values of Table 5 are
#    those of F(1, 32) and not of F(1, 128), so the ANOVA is the mixed one of M2, although the paper
#    calls it "full factorial".
# M8 Rescaled executive network activity, RENA ("An executive network ...", paragraphs 2 and 3). In
#    l-MFG, r-MFG, r-AntI and MeOFC: values two standard deviations or more from the fROI mean are
#    replaced by the closest non-outlier value; then x' = (x - min) / (max - min), with min and max
#    over all tasks and participants, and for MeOFC x' = (x - max) / (min - max); RENA is the
#    mean of the four x' (weights 1/4).
# M9 Whole-brain group contrasts ("Whole brain between-groups contrasts", paragraph 1). ADHD > NC and
#    NC > ADHD in each condition; the mask of M6; voxel p < 0.01; cluster p FWE corrected.
#
# Details the paper leaves open, with the readings its text allows. The notebook runs each reading that
# can change an outcome.
# O1 Which subjects. No identifiers are given. Readings: (a) the 34 boys the dataset itself marks as this
#    paper's sample, if it does; (b) all boys in the dataset who meet the paper's stated criteria (the
#    K-SADS-PL cut-offs above, combined type, right-handed, all four tasks present), whatever
#    their number. The group means of Table 1 can check a sample.
# O2 Trials without a response. Readings: (a) left out of H and F, as the four response types are all
#    defined by a decision (Figure 1 legend); (b) counted as misses on targets and as false alarms
#    on non-targets, as errors.
# O3 Correction of the between-condition t-tests. Readings: (a) Bonferroni for four, as "the p-values
#    reported in Fig. 2 are Bonferroni corrected for multiple (four) comparisons"; (b) uncorrected, as
#    the legends of Figures 2 and 4 name only the between-group p-values as corrected.
# O4 Trial regressors. Readings: (a) events of zero duration; (b) events lasting the 2 s trial. The haemodynamic
#    model is not named; the SPM8 canonical response is used as the standard choice.
# O5 Fixation regressor. Readings: (a) correct fixation trials only, as for "only trials in which the
#    participant responded correctly"; (b) all fixation trials. The two fixation tasks of a scan
#    form one condition, as the paper speaks of the mean of the fixation tasks.
# O6 Movement regressors are not mentioned. Readings: (a) none; (b) the six realignment parameters.
# O7 Voxel size after normalization. Not stated. The Table 4 coordinates all fit a grid with 2 mm steps in
#    x and y and 4 mm in z, like the acquired voxels, so 2 x 2 x 4 mm is used. Table 4 gives
#    "Volume" without a unit; Figure 3 states its cluster minimum in voxels, so voxels are assumed.
# O8 Group model of M6. Readings: (a) one-sample t-test on each boy's contrast averaged over the four
#    tasks; (b) one model with a contrast image per boy and task, and the mean over tasks tested in it.
# O9 Group model of M9. Readings: (a) a two-sample t-test per condition; (b) contrasts in one Group by
#    Reward by Feedback model. The cluster threshold is not printed; the reported p[FWE] are 0.025
#    and 0.005, and p[FWE] < 0.05 is used as the standard level.
# O10 Mask of M6 and M9. Readings: (a) the search volume of the FWE correction; (b) applied after a
#    whole-brain correction.
# O11 Outliers of M8. The mean and standard deviation can be (a) over all 136 values of an fROI, the
#    literal reading of "the fROI mean Beta value"; (b) within group and condition. The paper says one ADHD boy was
#    affected, in the left and right MFG and the MeFG. The MeFG is not one of the four fROIs.
# O12 Slice order, reference slice and the software settings not listed in M4 are standard
#    choices (the order recorded with the images, SPM8 defaults).
# The combinations of O4 to O6, O8 and O10 need not all be crossed: each is varied alone from the main
# reading, which is (a) in each.
#
# "Trend". The paper calls p-values from 0.054 to 0.087 a trend or close to significant and gives no
# bound. The criteria use p < 0.10, the customary bound, and say when p falls below 0.05.
#
# Printed p-values. The three Group main effects F(1, 32) = 17.81, 18.52 and 17.51 are printed with
# p < 0.0001, but give p = 0.00019, 0.00015 and 0.00021. They are recorded as printed and judged at
# p < 0.05. Tests are recorded under `statistics`; F values are not targets.
#
# Tolerances. Means in Tables 1 and 2 have the standard error, the printed SD over the square root of
# 17, which is the paper's own uncertainty of a mean (the error bars of Figure 2). Others are 10%.
# Where a criterion counts conditions, regions or clusters for "partially reproduced", or sets a
# distance for matching a cluster, that is this file's rule for grading and not a method of the paper.
schema_version: 2
paper: doi:10.1016/j.dcn.2015.06.002
claims:
- id: table1-adhd-symptoms
  statement: ADHD symptom scores are higher in the ADHD group than in the NC group, on the K-SADS-PL (14.4
    against 1.8) and on the parent ADHD report (37.4 against 9.2).
  source: Experimental procedures, Participants, paragraph 2; Table 1
  quote: Mean total ADHD score based on parent report was higher in the ADHD group than in the NC group
  statistics:
  - about: K-SADS-PL, ADHD against NC
    test: t-test
    statistic: t = -19.84
    p: 0.00001
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  - about: parent ADHD report, ADHD against NC
    test: t-test
    statistic: t = -10.07
    p: 0.00001
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  expected:
  - quantity: K-SADS-PL score, ADHD mean
    value: 14.4
    tolerance: 0.49
  - quantity: K-SADS-PL score, NC mean
    value: 1.8
    tolerance: 0.44
  - quantity: parent ADHD report, ADHD mean
    value: 37.4
    tolerance: 2.1
  - quantity: parent ADHD report, NC mean
    value: 9.2
    tolerance: 1.9
  criterion: Independent samples t-test per scale (Table 1). The K-SADS-PL score is taken as the sum of the
    inattentive and hyperactive-impulsive scores, since the mean of 14.4 exceeds the maximum of 9 of either.
    Whether the parent score is raw or scaled is not stated; the scale's total is used. Subjects as in
    O1. Reproduced when both differences have p < 0.05 with ADHD higher and all four means are within
    tolerance; partially reproduced when the tests hold but a mean is outside.
- id: table1-iq-lower-in-adhd
  statement: Mean performance-IQ is lower in the ADHD group than in the NC group (103.0 against 118.7).
  source: Experimental procedures, Participants, paragraph 3; Table 1
  quote: the average performance-IQ in the ADHD group was lower than the average performance-IQ in the NC group
  statistics:
  - test: t-test
    statistic: t = 3.28
    p: 0.003
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  expected:
  - quantity: performance-IQ, ADHD mean
    value: 103.0
    tolerance: 3.7
  - quantity: performance-IQ, NC mean
    value: 118.7
    tolerance: 3.1
  criterion: Independent samples t-test (Table 1), subjects as in O1. Reproduced when p < 0.05 with ADHD lower
    and both means are within tolerance; partially reproduced when only the test holds.
- id: table1-age-matched
  statement: The two groups do not differ in age (10.5 years in ADHD, 10.9 in NC).
  source: Table 1; Experimental procedures, Participants, paragraph 1
  inferred: Table 1 gives the ages and the test. The text says only that the NC boys were age-matched.
  statistics:
  - test: t-test
    statistic: t = 1.64
    p: 0.10
    p_relation: ">"
    n: 17 ADHD and 17 NC boys
  expected:
  - quantity: age, ADHD mean
    value: 10.5
    tolerance: 0.22
    unit: years
  - quantity: age, NC mean
    value: 10.9
    tolerance: 0.22
    unit: years
  criterion: A claim of absence, judged on the independent samples t-test of Table 1 at p < 0.05, subjects as in
    O1. Reproduced when the test is not significant and both means are within tolerance; not reproduced
    when it is significant; partially reproduced when only the test agrees.
- id: table1-no-head-movement-difference
  statement: Head movement does not differ between the groups on any translation or rotation axis, for either
    the maximum displacement or the mean image-to-image movement.
  source: Experimental procedures, Participants, paragraph 4; Table 1
  quote: There were no significant between-groups differences in head movements in any of the translation or rotation
    axes, in either one of the two measures
  criterion: A claim of absence, judged on the t-tests of Table 1 (independent samples, uncorrected, p < 0.05). For each
    of six axes, (i) the distance between the two most distant images of a scan and (ii) the sum of
    squares of the image-to-image movements divided by the number of images. Realignment is that of
    M4. Not stated is how a boy's four scans are combined; the readings are (a) the mean over scans and
    (b) the largest. The main result is (a), as Table 1 gives means. Reproduced when none of the
    twelve tests is significant, and not reproduced when any is. The printed p-values are all above 0.30.
- id: head-displacement-below-voxel
  statement: The maximum head displacement within a scan is smaller than one voxel on every axis.
  source: Experimental procedures, Participants, paragraph 4; Table 1
  quote: We found that the maximal displacements in all translational and rotational axes were smaller than the size
    of a single voxel.
  criterion: Maximum displacement as in table1-no-head-movement-difference, against the effective voxel of 2 x 2
    x 4 mm (MRI acquisition). The readings are (a) the group means, as in Table 1 (largest is 1.10
    mm, z axis, NC), and (b) every scan of every boy. Reproduced when all axes are below the voxel size
    under one reading; the number of scans above it is reported. Rotations have no voxel size and no
    stated conversion to millimeters, so they are reported in the units of the realignment and do not decide.
- id: fixation-near-ceiling
  statement: Performance in the fixation tasks is near ceiling in both groups.
  source: Experimental procedures, Working memory 2-back task, paragraph 3
  quote: performance in the fixation tasks was at near ceiling in both groups
  criterion: The paper gives no number or measure. The fraction of correct fixation trials is computed per boy over
    his four scans, a key press being correct only when the cross changed colour. "Near ceiling" is
    taken as a group mean of at least 0.90, a bound set here. The readings are (a) all fixation trials and (b)
    colour-change trials only. Reproduced when both groups reach it under one reading; partially reproduced
    when one group does.
- id: table2-aprime-means
  statement: Mean A-prime in the conditions LR-noFB, LR-FB, SR-noFB and SR-FB is .72, .82, .73 and .71 in ADHD
    and .93, .90, .90 and .88 in NC.
  source: Table 2; Figure 2A
  inferred: The means are given only in Table 2; no sentence states them.
  expected:
  - quantity: A-prime, ADHD, large reward no feedback
    value: 0.72
    tolerance: 0.044
  - quantity: A-prime, ADHD, large reward feedback
    value: 0.82
    tolerance: 0.024
  - quantity: A-prime, ADHD, small reward no feedback
    value: 0.73
    tolerance: 0.046
  - quantity: A-prime, ADHD, small reward feedback
    value: 0.71
    tolerance: 0.046
  - quantity: A-prime, NC, large reward no feedback
    value: 0.93
    tolerance: 0.017
  - quantity: A-prime, NC, large reward feedback
    value: 0.90
    tolerance: 0.017
  - quantity: A-prime, NC, small reward no feedback
    value: 0.90
    tolerance: 0.017
  - quantity: A-prime, NC, small reward feedback
    value: 0.88
    tolerance: 0.024
  criterion: A-prime as in M1, with the readings of O1 and O2. Reproduced when all eight means are within tolerance
    under one reading; partially reproduced when at least four are.
- id: aprime-three-way-interaction
  statement: A-prime shows a trend toward a Group by Reward by Feedback interaction.
  source: Results, Behavioral results, paragraph 1
  quote: A three-way ANOVA with A-prime (overall VSWM accuracy) as the dependent variable shows a trend toward Group by
    Reward by Feedback interaction, F (1, 32) = 3.19, p = 0.083
  statistics:
  - test: three-way ANOVA, Group by Reward by Feedback
    statistic: F(1, 32) = 3.19, partial eta squared = 0.09
    p: 0.083
    n: 17 ADHD and 17 NC boys
  criterion: M1 and M2, with O1 and O2. Reproduced when the interaction has p < 0.10 and the gain from feedback is
    larger with large than with small reward in ADHD relative to NC, as in Table 2 (ADHD .10 against -.02,
    NC -.03 against -.02). A p below 0.05 also counts and is reported.
- id: aprime-group-by-feedback
  statement: A-prime shows a Group by Feedback interaction.
  source: Results, Behavioral results, paragraph 1
  quote: This interaction is associated with a significant Group by Feedback interaction, F (1, 32) = 4.31, p < 0.05
  statistics:
  - test: three-way ANOVA, Group by Feedback
    statistic: F(1, 32) = 4.31, partial eta squared = 0.12
    p: 0.05
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  criterion: M1 and M2, with O1 and O2. Reproduced when the interaction has p < 0.05 and feedback raises A-prime more
    in ADHD than in NC, as in the means of Table 2.
- id: aprime-reward-main-effect
  statement: Accuracy (A-prime) is higher in the large-reward than in the small-reward tasks.
  source: Results, Behavioral results, paragraph 1
  quote: a significant Reward main effect, F (1, 32) = 5.65, p < 0.05 ... (higher accuracy in large-reward tasks)
  statistics:
  - test: three-way ANOVA, Reward main effect
    statistic: F(1, 32) = 5.65, partial eta squared = 0.15
    p: 0.05
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  criterion: M1 and M2, with O1 and O2. Reproduced when the Reward main effect has p < 0.05 with large reward higher.
- id: aprime-group-main-effect
  statement: Accuracy (A-prime) is higher in the NC group than in the ADHD group.
  source: Results, Behavioral results, paragraph 1
  quote: a Group main effect, F (1, 32) = 17.81, p < 0.0001 ... (higher accuracy in the NC group)
  statistics:
  - test: three-way ANOVA, Group main effect
    statistic: F(1, 32) = 17.81, partial eta squared = 0.36
    p: 0.0001
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  criterion: M1 and M2, with O1 and O2. Reproduced when the Group main effect has p < 0.05 with NC higher.
- id: fig2a-adhd-best-with-large-reward-feedback
  statement: In ADHD, mean A-prime in the large-reward with feedback condition is significantly higher than in each
    of the other three conditions.
  source: Results, Behavioral results, paragraph 1; Figure 2A
  quote: the mean accuracy in the ADHD group in the large-reward with feedback condition was significantly higher than the
    mean accuracy in all the other conditions
  criterion: Paired t-tests of LR-FB against each other condition in the ADHD group (M1, M3), with the readings of O1,
    O2 and O3. Reproduced when all three have p < 0.05 with LR-FB higher; partially reproduced when LR-FB
    has the highest mean and one or two tests are significant.
- id: fig2a-nc-best-with-large-reward-no-feedback
  statement: In NC, mean A-prime in the large-reward no-feedback condition is significantly higher than in each of
    the other three conditions.
  source: Results, Behavioral results, paragraph 1; Figure 2A
  quote: in the NC group mean accuracy in the large-reward no-feedback condition was significantly higher than the mean
    accuracy in all the other conditions
  criterion: Paired t-tests of LR-noFB against each other condition in the NC group (M1, M3), with the readings of O1, O2
    and O3. Reproduced when all three have p < 0.05 with LR-noFB higher; partially reproduced when
    LR-noFB has the highest mean and one or two tests are significant. The legend of Figure 2 says
    "significantly differed (or with a trend)" for NC, so p-values from 0.05 to 0.10 are reported.
- id: fig2a-nc-above-adhd-three-conditions
  statement: Mean A-prime is significantly higher in NC than in ADHD in both small-reward conditions and in the
    large-reward no-feedback condition.
  source: Results, Behavioral results, paragraph 1; Figure 2A
  quote: the mean accuracy in the NC group was significantly higher than in the ADHD group in the two small-reward
    conditions and in the large-reward no-feedback condition
  criterion: Independent samples t-tests, Bonferroni corrected for four (M1, M3), with O1 and O2. Reproduced when all three
    have corrected p < 0.05 with NC higher; partially reproduced when one or two do.
- id: fig2a-large-reward-feedback-near-significant
  statement: In the large-reward with feedback condition the group difference in A-prime is only close to significant.
  source: Results, Behavioral results, paragraph 1; Figure 2A
  quote: The between groups difference in the large reward with feedback condition was only close to significant with p =
    0.087.
  statistics:
  - test: independent sample t-test
    p: 0.087
    corrected: Bonferroni, four comparisons
    n: 17 ADHD and 17 NC boys
  criterion: Independent samples t-test, Bonferroni corrected for four (M1, M3), with O1 and O2. The claim is that the
    difference is not significant. Reproduced when corrected p is 0.05 or more, and not reproduced when it
    is below 0.05. Whether p is below 0.10 (close to significant), and the size of the difference, are
    reported.
- id: table2-hit-rate-means
  statement: Mean hit-rate in the conditions LR-noFB, LR-FB, SR-noFB and SR-FB is .47, .63, .50 and .52 in ADHD and
    .81, .73, .74 and .74 in NC.
  source: Table 2; Figure 2B
  inferred: The means are given only in Table 2; no sentence states them.
  expected:
  - quantity: hit-rate, ADHD, large reward no feedback
    value: 0.47
    tolerance: 0.058
  - quantity: hit-rate, ADHD, large reward feedback
    value: 0.63
    tolerance: 0.044
  - quantity: hit-rate, ADHD, small reward no feedback
    value: 0.50
    tolerance: 0.058
  - quantity: hit-rate, ADHD, small reward feedback
    value: 0.52
    tolerance: 0.049
  - quantity: hit-rate, NC, large reward no feedback
    value: 0.81
    tolerance: 0.039
  - quantity: hit-rate, NC, large reward feedback
    value: 0.73
    tolerance: 0.039
  - quantity: hit-rate, NC, small reward no feedback
    value: 0.74
    tolerance: 0.044
  - quantity: hit-rate, NC, small reward feedback
    value: 0.74
    tolerance: 0.046
  criterion: Hit-rate as in M1, with the readings of O1 and O2. Reproduced when all eight means are within tolerance under
    one reading; partially reproduced when at least four are.
- id: hit-rate-three-way-interaction
  statement: Hit-rate shows a Group by Reward by Feedback interaction.
  source: Results, Behavioral results, paragraph 2
  quote: A three-way ANOVA with hit-rate (correct-recollection rate) as the dependent variable shows a significant Group by
    Reward by Feedback interaction, F (1, 32) = 5.11, p < 0.05
  statistics:
  - test: three-way ANOVA, Group by Reward by Feedback
    statistic: F(1, 32) = 5.11, partial eta squared = 0.14
    p: 0.05
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  criterion: M1 and M2, with O1 and O2. Reproduced when the interaction has p < 0.05 and the gain from feedback is larger
    with large than with small reward in ADHD relative to NC, as in Table 2 (ADHD .16 against .02, NC -.08
    against .00).
- id: hit-rate-group-by-feedback
  statement: Hit-rate shows a Group by Feedback interaction.
  source: Results, Behavioral results, paragraph 2
  quote: This interaction is associated with a significant Group by Feedback interaction, F (1, 32) = 7.67, p < 0.01
  statistics:
  - test: three-way ANOVA, Group by Feedback
    statistic: F(1, 32) = 7.67, partial eta squared = 0.19
    p: 0.01
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  criterion: M1 and M2, with O1 and O2. Reproduced when the interaction has p < 0.05 and feedback raises the hit-rate more in
    ADHD than in NC, as in the means of Table 2.
- id: hit-rate-group-main-effect
  statement: Hit-rate is higher in the NC group than in the ADHD group.
  source: Results, Behavioral results, paragraph 2
  quote: a significant Group main effect, F (1, 32) = 18.52, p < 0.0001 ... (higher hit-rate in the NC group)
  statistics:
  - test: three-way ANOVA, Group main effect
    statistic: F(1, 32) = 18.52, partial eta squared = 0.37
    p: 0.0001
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  criterion: M1 and M2, with O1 and O2. Reproduced when the Group main effect has p < 0.05 with NC higher.
- id: fig2b-group-differences-except-large-reward-feedback
  statement: Hit-rate differs significantly between the groups in every condition except large-reward with feedback.
  source: Results, Behavioral results, paragraph 2; Figure 2B
  quote: Post hoc independent samples t -tests ( Fig. 2 B) show significant between-groups differences in all conditions
    except the large-reward with feedback condition.
  criterion: Independent samples t-tests, Bonferroni corrected for four (M1, M3), with O1 and O2. Reproduced when corrected p <
    0.05 with NC higher in the three other conditions and corrected p is 0.05 or more in LR-FB; partially
    reproduced when LR-FB is not significant and one or two of the others are; not reproduced otherwise.
- id: fig2b-adhd-highest-with-large-reward-feedback
  statement: In ADHD, mean hit-rate is higher in the large-reward with feedback condition than in the three other
    conditions.
  source: Results, Behavioral results, paragraph 2; Figure 2B
  quote: In the large-reward with feedback condition, the mean hit-rate in the ADHD group was higher than the mean hit-rate in
    the three other conditions.
  criterion: Paired t-tests of LR-FB against each other condition in the ADHD group (M1, M3), with the readings of O1, O2 and
    O3. The legend of Figure 2 calls it the condition "that significantly differed from the others in
    ADHD". Reproduced when all three have p < 0.05 with LR-FB higher; partially reproduced when LR-FB has the
    highest mean but not every test is significant.
- id: fig2b-nc-no-condition-differences
  statement: In NC, hit-rate does not differ significantly between conditions.
  source: Results, Behavioral results, paragraph 2; Figure 2B
  quote: There were no significant between-conditions differences in the NC group.
  criterion: A claim of absence, judged on paired t-tests between all six pairs of conditions in the NC group (M1, M3) at p < 0.05.
    The correction is open (O3). The main test is the one corrected for four, as the text says of the
    p-values of Figure 2, and the uncorrected one is shown as a variant. Reproduced when no pair is
    significant, and not reproduced when any is. The legend of Figure 2 allows for "a trend" in the NC
    group, so pairs with p from 0.05 to 0.10 are reported.
- id: hit-rate-nc-above-chance
  statement: In NC, hit-rate is above the chance level of 0.5 in all four conditions.
  source: Results, Behavioral results, paragraph 2
  quote: The hit-rate in the NC group was higher than chance level (0.5) in all four conditions (all p < 0.001; Bonferroni
    corrected for four comparisons).
  statistics:
  - about: each of the four conditions against 0.5
    p: 0.001
    p_relation: "<"
    corrected: Bonferroni, four comparisons
    n: 17 NC boys
  criterion: One-sample t-tests against 0.5, 16 degrees of freedom as for the ADHD group in the same paragraph, two-sided and
    Bonferroni corrected for four (M1, M3), with O1 and O2. Reproduced when all four have corrected p < 0.05
    with the mean above 0.5; partially reproduced when two or three do. Whether p is below 0.001 is
    reported.
- id: hit-rate-adhd-above-chance-only-large-reward-feedback
  statement: In ADHD, hit-rate is above the chance level of 0.5 only in the large-reward with feedback condition.
  source: Results, Behavioral results, paragraph 2
  quote: the hit-rate in the ADHD group was higher than chance only in the large-reward with feedback condition, t (16) =
    2.91, p < 0.05 (Bonferroni corrected; p > 0.50 in the three other conditions)
  statistics:
  - about: large reward with feedback against 0.5
    test: t-test
    statistic: t(16) = 2.91
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni, four comparisons
    n: 17 ADHD boys
  - about: each of the three other conditions against 0.5
    test: t-test
    p: 0.50
    p_relation: ">"
    corrected: Bonferroni, four comparisons
    n: 17 ADHD boys
  criterion: One-sample t-tests against 0.5, two-sided, Bonferroni corrected for four (M1, M3), with O1 and O2. Reproduced when
    LR-FB has corrected p < 0.05 with the mean above 0.5 and no other condition does; partially
    reproduced when LR-FB does and one other condition does too; not reproduced otherwise.
- id: table3-symptoms-predict-accuracy
  statement: Across both groups, K-SADS-PL scores correlate negatively with A-prime in every condition, significantly
    in all but the large-reward with feedback condition, where the correlation is only close to significant.
  source: Results, Behavioral results, paragraph 3; Table 3
  quote: We found significant negative correlations between the participants’ K-SADS-PL scores ... and their VSWM performances in
    all conditions, except for the large-reward with feedback condition where this correlation was only close to being
    significant.
  statistics:
  - about: large reward no feedback
    test: Pearson correlation
    statistic: r = -0.58
    p: 0.002
    p_relation: "<"
    corrected: Bonferroni, four tests
    n: 34 boys
  - about: large reward feedback
    test: Pearson correlation
    statistic: r = -0.42
    p: 0.056
    corrected: Bonferroni, four tests
    n: 34 boys
  - about: small reward no feedback
    test: Pearson correlation
    statistic: r = -0.53
    p: 0.006
    p_relation: "<"
    corrected: Bonferroni, four tests
    n: 34 boys
  - about: small reward feedback
    test: Pearson correlation
    statistic: r = -0.51
    p: 0.01
    p_relation: "<"
    corrected: Bonferroni, four tests
    n: 34 boys
  expected:
  - quantity: r of K-SADS-PL and A-prime, large reward no feedback
    value: -0.58
    tolerance: 0.058
  - quantity: r of K-SADS-PL and A-prime, large reward feedback
    value: -0.42
    tolerance: 0.042
  - quantity: r of K-SADS-PL and A-prime, small reward no feedback
    value: -0.53
    tolerance: 0.053
  - quantity: r of K-SADS-PL and A-prime, small reward feedback
    value: -0.51
    tolerance: 0.051
  criterion: Pearson correlations over the boys of both groups, two-sided, Bonferroni corrected for four (Table 3 legend; M3),
    A-prime as in M1, K-SADS-PL score as in table1-adhd-symptoms, with O1 and O2. Reproduced when all four are
    negative, the three others have corrected p < 0.05, LR-FB has not, and all r are within tolerance;
    partially reproduced when all four are negative and at least two of the three others are
    significant, but another part fails.
- id: table3-iq-does-not-predict-accuracy
  statement: Performance-IQ does not correlate significantly with A-prime in any of the four conditions.
  source: Results, Behavioral results, paragraph 3; Table 3
  quote: IQ scores were not significantly correlated with the participants’ VSWM performances in any of the four experimental
    conditions.
  statistics:
  - about: large reward no feedback
    test: Pearson correlation
    statistic: r = 0.34
    p: 0.18
    p_relation: ">"
    corrected: Bonferroni, four tests
    n: 34 boys
  - about: large reward feedback
    test: Pearson correlation
    statistic: r = 0.13
    p: 0.50
    p_relation: ">"
    corrected: Bonferroni, four tests
    n: 34 boys
  - about: small reward no feedback
    test: Pearson correlation
    statistic: r = 0.14
    p: 0.50
    p_relation: ">"
    corrected: Bonferroni, four tests
    n: 34 boys
  - about: small reward feedback
    test: Pearson correlation
    statistic: r = 0.32
    p: 0.25
    p_relation: ">"
    corrected: Bonferroni, four tests
    n: 34 boys
  criterion: A claim of absence, judged on Pearson correlations over the boys of both groups, two-sided, Bonferroni corrected
    for four (Table 3 legend; M3), A-prime as in M1. Reproduced when none has corrected p < 0.05, and not
    reproduced when any does. The four r are reported beside the printed ones.
- id: reaction-time-no-differences
  statement: Reaction time, over all responses or over hits only, does not differ between conditions or groups.
  source: Results, Behavioral results, paragraph 4
  quote: showed no significant differences in reaction time between conditions or between the two groups (all p > 0.20)
  statistics:
  - about: all effects, for overall and for hits-only reaction time
    test: three-way ANOVA
    p: 0.20
    p_relation: ">"
    n: 17 ADHD and 17 NC boys
  criterion: A claim of absence, judged on the ANOVA of M2 at p < 0.05, on each boy's reaction time per condition, once over all
    trials with a response and once over hits. The paper does not say whether a boy's value is a mean or
    a median; the mean is the main result and the median a variant. Reproduced when no main effect
    or interaction is significant in either ANOVA, and not reproduced when any is. Whether all p exceed 0.20
    is reported.
- id: table4-activated-network-nc
  statement: In NC boys, nine grey matter clusters are more active in the four VSWM tasks than in the fixation tasks,
    in the parietal, middle and superior frontal, medial frontal and anterior cingulate, anterior insula,
    superior occipital and right anterior orbitofrontal cortices.
  source: Table 4, regions marked (+); Figure 3A
  quote: Fig. 3 A shows the brain regions that were activated (orange) or deactivated (purple) in NC boys during the VSWM tasks
    (a total of 18 fROIs; Table 4 ).
  criterion: M4, M5 and M6 in the NC boys, with the readings of O1, O4 to O8 and O10. The nine peaks (MNI x, y, z) and volumes of
    Table 4 are r-Precuneus/SPL/IPL (6, -56, 50; 683), r-MFG/SFG (28, -4, 54; 420), l-AntI (-28, 26, 6; 78),
    r-SOC (20, -94, 6; 85), l-MFG/SFG (-26, 2, 58; 434), bi-MeFG/AntCing (-8, 24, 38; 476), r-AntI (36, 22, 6;
    123), l-SPL/IPL/Precuneus (-28, -52, 46; 123) and r-AntOFC (28, 50, -10; 112). A cluster is found when a
    cluster that passes M6 for VSWM > fixation has a voxel within 8 mm, the largest smoothing width, of the
    listed peak. Reproduced when at least eight of nine are found, partially reproduced when five to
    seven are, not reproduced otherwise. Volumes, peak FWE p-values, clusters that merge and
    clusters not in Table 4 are reported.
- id: table4-deactivated-network-nc
  statement: In NC boys, nine grey matter clusters are less active in the four VSWM tasks than in the fixation tasks,
    in the medial orbitofrontal, left temporal, posterior and middle cingulate, right precentral and posterior
    insula, left angular, right postcentral and right inferior occipital cortices.
  source: Table 4, regions marked (-); Figure 3A
  quote: Fig. 3 A shows the brain regions that were activated (orange) or deactivated (purple) in NC boys during the VSWM tasks
    (a total of 18 fROIs; Table 4 ).
  criterion: As table4-activated-network-nc, for fixation > VSWM. The nine peaks and volumes are r-IOC (34, -92, -14; 58),
    bi-MeOFC (0, 48, 2; 750), l-MTG/STG/MeTG (-38, -18, -22; 830), l-PostCing (-8, -56, 14; 244),
    r-Precentral/PostI (50, -4, 10; 626), l-Angular (-46, -68, 30; 154), r-Postcentral (32, -30, 70; 65), l-STG
    (-40, -16, -2; 156) and bi-MidCing (-2, -16, 38; 102). Reproduced when at least eight of nine are
    found, partially reproduced when five to seven are, not reproduced otherwise.
- id: fig3ab-nc-broader-task-response
  statement: NC boys show task-related activation and deactivation across more brain regions than boys with ADHD.
  source: Results, Brain network associated with the VSWM tasks in Normal Controls, paragraph 2; Figure 3A and 3B
  quote: These maps show that NC boys exhibit greater task related sensitivity across more brain regions
  criterion: The map of M6 is made for each group alone, with the readings of O1, O4 to O8 and O10. The paper gives no measure or test
    for the comparison. The readings are (a) the number of clusters that pass M6, activated and
    deactivated together, and (b) the number of the 18 regions of Table 4 in which a passing cluster of the
    same sign lies within 8 mm of the listed peak. Reproduced when NC exceeds ADHD under both, partially
    reproduced when under one. The number of voxels that pass is reported for each map. Reading (b) favours
    NC, since the regions were chosen in that group.
- id: fig3b-adhd-greater-posterior-deactivation
  statement: Greater deactivation in the posterior cingulate cortex, paracentral lobule, precuneus and postcentral gyrus is
    evident only in the ADHD group.
  source: Results, Brain network associated with the VSWM tasks in Normal Controls, paragraph 2; Figure 3B
  quote: with the exception of greater deactivation in the posterior cingulate cortex, paracentral lobule, precuneus, and
    postcentral gyrus, evident only in the ADHD group
  criterion: From the maps of fig3ab-nc-broader-task-response, fixation > VSWM. The paper names no test and no source for the region
    borders; the Talairach Daemon labels are used, as the paper's mask comes from that atlas. NC boys also have
    posterior cingulate and postcentral clusters in Table 4, so the readings are (a) more voxels pass M6 in
    the region in ADHD than in NC, and (b) voxels pass in ADHD and none in NC. A region holds when it
    meets either. Reproduced when all four hold, partially reproduced when two or three do.
- id: table5-mfg-group-by-feedback
  statement: Activity in the left and right middle frontal gyrus fROIs shows a Group by Feedback interaction, and no
    significant effect that involves reward.
  source: Table 5, l-MFG and r-MFG; Results, An executive network associated with feedback and reward processing, paragraph 1
  quote: the l-MFG and r-MFG where we found significant sensitivity only to the feedback manipulation
  statistics:
  - about: l-MFG, Group by Feedback
    test: full factorial ANOVA
    statistic: F = 7.98
    p: 0.01
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  - about: r-MFG, Group by Feedback
    test: full factorial ANOVA
    statistic: F = 5.32
    p: 0.03
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  depends_on:
  - table4-activated-network-nc
  criterion: M7 in the l-MFG/SFG and r-MFG/SFG clusters of Table 4, with the readings of O1 and O4 to O8. Reproduced when Group by
    Feedback has p < 0.05 in both fROIs and no effect with Reward (main effect, G x R, F x R, G x F x R) has;
    partially reproduced when Group by Feedback holds in one fROI, or in both beside a reward effect.
- id: table5-meofc-group-reward-feedback
  statement: Activity in the medial orbitofrontal fROI shows a Group by Reward by Feedback and a Group by Reward
    interaction.
  source: Table 5, MeOFC; Results, An executive network associated with feedback and reward processing, paragraph 1
  quote: These include the MeOFC and r-AntI, in which we found significant sensitivity to both reward and feedback manipulation
  statistics:
  - about: Group by Feedback by Reward
    test: full factorial ANOVA
    statistic: F = 4.53
    p: 0.05
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  - about: Group by Reward
    test: full factorial ANOVA
    statistic: F = 5.17
    p: 0.03
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  depends_on:
  - table4-deactivated-network-nc
  criterion: M7 in the bi-MeOFC cluster of Table 4, with the readings of O1 and O4 to O8. Reproduced when both interactions have p < 0.05;
    partially reproduced when one does.
- id: table5-right-insula-three-way
  statement: Activity in the right anterior insula fROI shows a Group by Reward by Feedback interaction.
  source: Table 5, r-AntI; Results, An executive network associated with feedback and reward processing, paragraph 1
  quote: These include the MeOFC and r-AntI, in which we found significant sensitivity to both reward and feedback manipulation
  statistics:
  - test: full factorial ANOVA, Group by Feedback by Reward
    statistic: F = 6.70
    p: 0.02
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  depends_on:
  - table4-activated-network-nc
  criterion: M7 in the r-AntI cluster of Table 4, with the readings of O1 and O4 to O8. Reproduced when the three-way interaction has p <
    0.05. No other effect is significant in this fROI in Table 5; any that is here is reported.
- id: table5-other-frontal-no-effects
  statement: The medial frontal, left anterior insula and right anterior orbitofrontal fROIs show no significant main effect or
    interaction of feedback or reward.
  source: Table 5, MeFG, l-AntI and r-AntOFC; Results, An executive network associated with feedback and reward processing, paragraph 1
  quote: Only four fROIs exhibited significant feedback or reward main effect or a significant interaction effect ( Table 5 ).
  depends_on:
  - table4-activated-network-nc
  criterion: A claim of absence, judged on the ANOVA of M7 at p < 0.05 in the bi-MeFG/AntCing, l-AntI and r-AntOFC clusters of Table 4.
    Reproduced when none of the six effects of Table 5 is significant in any of the three, and not
    reproduced when any is. The smallest printed p-value among them is 0.11 (F x R, MeFG).
- id: fig3c-mfg-group-difference-without-feedback
  statement: Group differences in the left and right middle frontal gyrus are largest in the two conditions without feedback.
  source: Discussion, paragraph 3; Figure 3C
  quote: Between-groups differences in pattern of activity in the l-MFG and r-MFG were largest in the two experimental conditions
    in which feedback was not available.
  depends_on:
  - table4-activated-network-nc
  criterion: M7 values in the l-MFG/SFG and r-MFG/SFG clusters. The difference is the absolute NC minus ADHD difference of mean beta in each
    condition, with independent t-tests Bonferroni corrected for four (Figure 3 legend). Reproduced when, in
    both fROIs, the differences in LR-noFB and SR-noFB both exceed those in LR-FB and SR-FB; partially
    reproduced when that holds in one fROI. The corrected p-values are reported.
- id: fig3c-meofc-group-difference-small-reward-feedback
  statement: In the medial orbitofrontal fROI the groups differ in the small-reward with feedback condition, where NC boys show
    their largest deactivation and boys with ADHD minimal deactivation.
  source: Discussion, paragraph 4; Figure 3C
  quote: Between-groups differences in the MeOFC were significant in the small-reward with feedback condition. ... Minimal MeOFC
    deactivation in ADHD boys, specifically in the small-reward with feedback condition ... NC boys showed maximal
    MeOFC deactivation in this VSWM task
  depends_on:
  - table4-deactivated-network-nc
  criterion: M7 values in the bi-MeOFC cluster, independent t-tests Bonferroni corrected for four (Figure 3 legend). Reproduced when the SR-FB
    difference has corrected p < 0.05 with NC more negative, and SR-FB has the most negative of the four NC
    means and the least negative of the four ADHD means; partially reproduced when only the test holds.
- id: fig3c-right-insula-group-difference-large-reward-no-feedback
  statement: In the right anterior insula fROI boys with ADHD have lower activity than NC boys when large reward is expected and
    feedback is not available.
  source: Discussion, paragraph 5; Figure 3C
  quote: Between-groups differences in pattern of activity in the r-AntI were significant when the participants expected large-reward,
    yet feedback was not available.
  depends_on:
  - table4-activated-network-nc
  criterion: M7 values in the r-AntI cluster, independent t-tests Bonferroni corrected for four (Figure 3 legend). Reproduced when LR-noFB has
    corrected p < 0.05 with ADHD lower. The other conditions are reported, with whether the difference is
    largest in LR-noFB, as the whole brain section says.
- id: fig3c-six-frontal-group-differences
  statement: Six of the seven frontal fROIs show a significant group difference in at least one condition; the right anterior
    orbitofrontal cortex shows no significant effect.
  source: Figure 3C legend
  quote: the six fROIs in frontal cortices in which significant between-groups simple main effects were evident ... The right anterior
    orbitofrontal cortex is the only frontal fROI associated with the VSWM tasks in NC boys in which no significant
    effects were evident.
  depends_on:
  - table4-activated-network-nc
  - table4-deactivated-network-nc
  criterion: M7 values in the seven frontal fROIs of Table 5, independent t-tests per condition, Bonferroni corrected for four (Figure 3 legend).
    Reproduced when l-MFG, MeFG, r-MFG, l-AntI, MeOFC and r-AntI each have at least one condition with
    corrected p < 0.05 and r-AntOFC has none; partially reproduced when at least three of the six do.
- id: rena-three-way-interaction
  statement: Rescaled executive network activity shows a trend toward a Group by Reward by Feedback interaction.
  source: Results, An executive network associated with feedback and reward processing, paragraph 4
  quote: A three-way ANOVA with the rescaled executive network activity as the dependent variable shows a trend toward a Group by
    Reward by Feedback interaction, F (1, 32) = 4.01, p = 0.054
  statistics:
  - test: three-way ANOVA, Group by Reward by Feedback
    statistic: F(1, 32) = 4.01, partial eta squared = 0.11
    p: 0.054
    n: 17 ADHD and 17 NC boys
  depends_on:
  - table4-activated-network-nc
  - table4-deactivated-network-nc
  criterion: M7, M8 and M2, with the readings of O1, O4 to O8 and O11. The four fROIs are the ones the paper names. Reproduced when the
    interaction has p < 0.10 and the gain from feedback is larger with large than with small reward in ADHD
    relative to NC, as the post hoc result for ADHD implies. A p below 0.05 also counts and is reported.
- id: rena-group-by-feedback
  statement: Rescaled executive network activity shows a Group by Feedback interaction.
  source: Results, An executive network associated with feedback and reward processing, paragraph 4
  quote: This interaction was associated with a significant Group by Feedback interaction, F (1, 32) = 6.48, p < 0.02
  statistics:
  - test: three-way ANOVA, Group by Feedback
    statistic: F(1, 32) = 6.48, partial eta squared = 0.17
    p: 0.02
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  depends_on:
  - table4-activated-network-nc
  - table4-deactivated-network-nc
  criterion: M7, M8 and M2, with the readings of O1, O4 to O8 and O11. Reproduced when the interaction has p < 0.05. The paper does not
    print its direction; the means are reported.
- id: rena-group-by-reward
  statement: Rescaled executive network activity shows a close to significant Group by Reward interaction.
  source: Results, An executive network associated with feedback and reward processing, paragraph 4
  quote: a close to significant Group by Reward interaction, F (1, 32) = 3.43, p = 0.073
  statistics:
  - test: three-way ANOVA, Group by Reward
    statistic: F(1, 32) = 3.43, partial eta squared = 0.10
    p: 0.073
    n: 17 ADHD and 17 NC boys
  depends_on:
  - table4-activated-network-nc
  - table4-deactivated-network-nc
  criterion: M7, M8 and M2, with the readings of O1, O4 to O8 and O11. Reproduced when the interaction has p < 0.10. A p below 0.05 also
    counts and is reported. The paper does not print its direction; the means are reported.
- id: rena-group-main-effect
  statement: Rescaled executive network activity differs between the groups, with lower activity in ADHD.
  source: Results, An executive network associated with feedback and reward processing, paragraph 4; Figure 4A
  quote: a Group main effect, F (1, 32) = 17.51, p < 0.0001
  statistics:
  - test: three-way ANOVA, Group main effect
    statistic: F(1, 32) = 17.51, partial eta squared = 0.35
    p: 0.0001
    p_relation: "<"
    n: 17 ADHD and 17 NC boys
  depends_on:
  - table4-activated-network-nc
  - table4-deactivated-network-nc
  criterion: M7, M8 and M2, with the readings of O1, O4 to O8 and O11. Reproduced when the Group main effect has p < 0.05 with ADHD lower. The
    direction is not in the sentence; it is read from the Discussion, where activity in ADHD becomes
    normal-like when it rises in the large-reward with feedback condition.
- id: fig4a-adhd-highest-with-large-reward-feedback
  statement: In ADHD, rescaled executive network activity is significantly higher in the large-reward with feedback condition than in
    each of the other conditions.
  source: Results, An executive network associated with feedback and reward processing, paragraph 4; Figure 4A
  quote: the mean rescaled executive network activity in the ADHD group, in the large-reward with feedback condition, was significantly
    higher than the mean activity in all the other conditions
  depends_on:
  - table4-activated-network-nc
  - table4-deactivated-network-nc
  criterion: Paired t-tests of LR-FB against each other condition in the ADHD group (M3) on the values of M8, with the readings of O1, O3, O4 to O8
    and O11. Reproduced when all three have p < 0.05 with LR-FB higher; partially reproduced when LR-FB has
    the highest mean and one or two tests are significant.
- id: fig4a-nc-no-condition-differences
  statement: In NC, rescaled executive network activity does not differ between conditions.
  source: Results, An executive network associated with feedback and reward processing, paragraph 4; Figure 4A
  quote: There were no between-conditions differences in the NC group.
  depends_on:
  - table4-activated-network-nc
  - table4-deactivated-network-nc
  criterion: A claim of absence, judged on paired t-tests between all six pairs of conditions in the NC group (M3) on the values of M8, at p <
    0.05. The main test is corrected for four, as the paragraph ends "p-values are Bonferroni corrected for
    four comparisons", and the uncorrected one is a variant (O3). Reproduced when no pair is significant,
    and not reproduced when any is.
- id: fig4a-group-differences-except-large-reward-feedback
  statement: Rescaled executive network activity differs significantly between the groups in every condition except large-reward with
    feedback.
  source: Results, An executive network associated with feedback and reward processing, paragraph 4; Figure 4A
  quote: Significant between-groups differences were evident in all conditions, excluding the large-reward with feedback condition
  depends_on:
  - table4-activated-network-nc
  - table4-deactivated-network-nc
  criterion: Independent samples t-tests, Bonferroni corrected for four (M3; Figure 4 legend), on the values of M8, with the readings of O1, O4 to O8 and
    O11. Reproduced when corrected p < 0.05 with NC higher in the three other conditions and corrected p is
    0.05 or more in LR-FB; partially reproduced when LR-FB is not significant and one or two of the
    others are; not reproduced otherwise.
- id: fig4b-no-within-group-correlation
  statement: Within each group, rescaled executive network activity does not correlate with A-prime in any condition.
  source: Results, An executive network associated with feedback and reward processing, paragraph 5; Figure 4B
  quote: There were no significant within-group correlations between the rescaled executive network activity and the participants’ VSWM
    performances in either group, in any of the four experimental conditions (all corrected p > 0.20; Fig. 4 B).
  statistics:
  - about: each group and condition, eight correlations
    test: correlation
    p: 0.20
    p_relation: ">"
    corrected: corrected, method not named
    n: 17 boys per correlation
  depends_on:
  - table4-activated-network-nc
  - table4-deactivated-network-nc
  criterion: A claim of absence, judged on eight correlations of the values of M8 with A-prime (M1), Pearson's as in Table 3, two-sided. The number of
    tests corrected for is not stated; the main test is Bonferroni for the four conditions, as everywhere
    else in the paper, with correction for eight as a variant. Reproduced when none has corrected p < 0.05,
    and not reproduced when any does. Whether all exceed 0.20 is reported.
- id: all-trials-qualitatively-similar
  statement: Modelling all trials in place of correct trials only gives qualitatively similar results.
  source: Experimental procedures, Image preprocessing, step vi
  quote: This had only a small quantitative impact on the reported findings (qualitatively similar results were obtained using the data from
    all trials).
  depends_on:
  - table4-activated-network-nc
  - table4-deactivated-network-nc
  criterion: M5 is repeated with all VSWM and fixation trials modelled, then M7 and M8, in the same clusters. "Qualitatively similar" is not defined. It is
    judged on the four significant fROI interactions of l-MFG, r-MFG and r-AntI (G x F, G x F, G x F x R)
    and of MeOFC (G x R and G x F x R, counted as one), and on the RENA effects of Group and Group by
    Feedback. Reproduced when each of the six keeps the significance at p < 0.05 and the direction it has here
    with correct trials only; partially reproduced when four or five do.
- id: fig5a-right-spl-group-difference
  statement: The groups differ in the right superior parietal lobe in the large-reward no-feedback condition.
  source: Results, Whole brain between-groups contrasts, paragraph 2; Figure 5A
  quote: we found significant between-groups differences in the right superior parietal lobe (r-SPL; large-reward no-feedback condition; p
    [FWE] = 0.025; Fig. 5 A)
  statistics:
  - test: whole brain between-groups contrast, cluster level
    p: 0.025
    corrected: family wise error
    n: 17 ADHD and 17 NC boys
  criterion: M4, M5 and M9 in LR-noFB, with the readings of O1, O4 to O7, O9 and O10. No coordinates are printed. Reproduced when a cluster with p[FWE] < 0.05
    includes voxels of the right superior parietal lobule by the Talairach Daemon labels. The sign is not in
    the sentence; NC > ADHD is expected, since the next sentence says that the r-SPL follows the r-AntI,
    where ADHD is lower. A cluster of the opposite sign is not a match.
- id: fig5c-left-temporal-group-difference
  statement: The groups differ in a large left temporal cluster (superior, middle and medial temporal gyri) in the small-reward with
    feedback condition.
  source: Results, Whole brain between-groups contrasts, paragraph 2; Figure 5C
  quote: in a voxel-cluster occupying a large portion of the left temporal lobe, including the Superior, Middle and Medial Temporal Gyri
    (l-STG/MTG; small-reward with feedback condition; p [FWE] = 0.005; Fig. 5 C)
  statistics:
  - test: whole brain between-groups contrast, cluster level
    p: 0.005
    corrected: family wise error
    n: 17 ADHD and 17 NC boys
  criterion: M4, M5 and M9 in SR-FB, with the readings of O1, O4 to O7, O9 and O10. No coordinates are printed. Reproduced when one cluster with p[FWE] < 0.05
    includes voxels of both the left superior and the left middle temporal gyrus by the Talairach Daemon labels;
    partially reproduced when it includes one of them. The sign is not in the sentence; ADHD > NC is
    expected, since the text says that the cluster mirrors the MeOFC, where NC boys deactivate more. A
    cluster of the opposite sign is not a match.
- id: fig5-no-group-difference-large-reward-feedback
  statement: In the large-reward with feedback condition the whole brain analysis finds no group difference in activity.
  source: Results, Whole brain between-groups contrasts, paragraph 2; Figure 5
  quote: here again we found no differences in brain activity between the two groups in the large-reward with feedback condition
  criterion: A claim of absence, judged on M9 in LR-FB, both directions, at p[FWE] < 0.05 at cluster level (O9). The main test is the two-sample t-test with
    the mask as search volume; the other readings of O9 and O10 are shown as variants. Reproduced when no
    cluster is significant, and not reproduced when any is.
- id: fig5-prefrontal-differences-restricted
  statement: Significant group differences in prefrontal cortex are restricted to the left and right middle frontal gyrus, the left and
    right anterior insula and the medial orbitofrontal cortex.
  source: Results, Whole brain between-groups contrasts, paragraph 1; Figure 5
  quote: This analysis confirms that significant between-groups differences in prefrontal cortices were restricted to the l-MFG, r-MFG, l-AntI,
    r-AntI and the MeOFC, all of which were detected using the above analysis.
  criterion: M4, M5 and M9 in all four conditions, with the readings of O1, O4 to O7, O9 and O10. The paper does not say in which condition each region
    appears or how overlap was judged. A region is detected when a cluster with p[FWE] < 0.05 in any
    condition overlaps its Table 4 cluster, or lies within 8 mm of its Table 4 peak. Reproduced when all five
    are detected and no prefrontal cluster lies wholly outside them; partially reproduced when at least
    three are detected.
- id: fig5e-parietal-temporal-patterns
  statement: The group difference in the right superior parietal lobe is largest in the large-reward no-feedback condition, as in the
    right anterior insula, and that in the left temporal cluster is largest in the small-reward with feedback condition, as in the
    medial orbitofrontal cortex.
  source: Results, Whole brain between-groups contrasts, paragraph 2; Figure 5E
  quote: Activity pattern in the r-SPL largely reflects the pattern of between-groups differences evident in the r-AntI, where these differences
    were maximal in the large-reward no-feedback condition. Activity pattern in the l-STG/MTG largely mirrors the pattern in
    the MeOFC, where the between groups differences were maximal in the small-reward with feedback condition.
  depends_on:
  - fig5a-right-spl-group-difference
  - fig5c-left-temporal-group-difference
  - table4-activated-network-nc
  - table4-deactivated-network-nc
  criterion: Mean beta (VSWM minus fixation) per boy and condition in the two clusters of Figure 5A and 5C, as in Figure 5E, and in the r-AntI and MeOFC
    fROIs (M7). The difference is the absolute difference of the group means. Reproduced when it is largest in
    LR-noFB in both r-SPL and r-AntI, and largest in SR-FB in both l-STG/MTG and MeOFC; partially
    reproduced when one of the two pairs holds. The clusters were chosen by the group difference in one
    condition, which favours that condition; this is reported with the result.
E
python tools/claims_check.py claims/hammer-2015.yaml paper/10.1016-j.dcn.2015.06.002.txt; grep -n -i "—\|–\|rather" claims/hammer-2015.yaml; git status --short
python3 - <<'E'
import yaml
c=yaml.safe_load(open('claims/hammer-2015.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/hammer-2015.yaml` with 53 claims. The quote checker reports 0 problems and I haven't committed anything.

**Text read:** the article as served by PubMed Central (PMC4536089), covering the main text, Methods, legends and Tables 1 to 5. It cites no supplement and links no analysis code. I did not look at the dataset's data or files.

| | Claims |
|---|---|
| Total | 53 |
| With a quote | 50 |
| With an `inferred` note (Tables 1 and 2 values no sentence states) | 3 |
| With statistics | 26 |
| With expected values | 6 |
| With a criterion | 53 |

**Details the paper leaves open, with the readings named:**
- **Subjects:** the paper gives no identifiers for its 34 boys, and the registry's match record says the dataset now has 79 subjects. Readings are the sample the dataset marks, or everyone meeting the stated criteria.
- **Trials without a response:** left out, or counted as errors.
- **Tests between conditions:** Bonferroni for four, or uncorrected.
- **First-level model:**
  - trials as zero-duration or 2 s events
  - correct or all fixation trials
  - with or without movement regressors
- **Group maps:**
  - one-sample test or one model per task
  - two-sample test or factorial contrasts
  - mask as search volume or applied afterwards
- **Outlier replacement for the network score:** over all values, or within group and condition.
- **Single claims:**
  - mean or median reaction time
  - how head movement is combined over scans
  - correction for the brain-behaviour correlations
  - how "more regions", "greater deactivation" and "near ceiling" are measured

I inferred the 2 x 2 x 4 mm normalized voxel size from the Table 4 coordinates. The printed p-values show the region ANOVAs used F(1, 32).

**Rules I set because the paper gives none:** p < 0.10 for "trend", 0.90 for "near ceiling", an 8 mm distance for matching clusters, and the counts for partial reproduction. The file says these are not the paper's.

**Missing from the paper or the supplied text:**
- The figure images were not supplied, so the post hoc p-values printed only in Figures 2, 3C, 4A and 5 are not recorded.
- The paper gives no coordinates for the Figure 5 clusters, no unit for the Table 4 volumes, and no fixation task duration.

**Inconsistencies in the paper:**
- Three group effects are printed as p < 0.0001, but their F values give about 0.0002.
- The outlier passage names the medial frontal gyrus, which is not one of the four regions in the network score.

## End of run

10 turns, 4 minutes, $1.66 at API prices, result: success.
