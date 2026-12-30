# campbell-2023 · claims · run 52527150668

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; ls tools; wc paper/*.txt; awk '/^#+ .*Reader/{f=1} f' docs/protocol.md | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; head -c 40000 paper/*.txt | sed -n '1,60p'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '61,146p' paper/*.txt; cat tools/claims_check.py | head -60; cat papers/datasets/campbell-2023.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.5334-cpsy.96.supp-cpsy-7-1-96-s1.pdf"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
which pdftotext; pdftotext -layout paper/*.pdf - | head -150; python -c "
import json;print(json.dumps(json.load(open('schemas/claims.schema.json')),indent=1)[:9000])"; grep -ln 'archive: openneuro' claims/*.yaml | head -8; grep -il 'code.*OpenNeuro\|not read.*code' claims/*.yaml | head; sed -n 60,140p tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1,40p' claims/dimakopoulos-2022.yaml; python -c "
from scipy import stats as s
import numpy as np
for n,b,se,p in [('2b',.416,.083,.001),('2b c',.208,.079,.009),('bon',.126,.059,.038),('bon c',.15,.07,.031),('3',.155,.068,.025),('3c',.133,.05,.007),('p3b',.045,.08,.575),('4',.116,.039,.004),('4c',.078,.027,.004),('4HD',.04,.037,.003),('4i',.227,.082,.007),('4ic',.179,.06,.003),('5',.198,.097,.045),('5c',.171,.074,.02)]:
  z=b/se; print(n,round(z,2),'norm',round(2*s.norm.sf(z),4),'t51',round(2*s.t.sf(z,51),4),'t98',round(2*s.t.sf(z,98),4),p)
for r,n in [(.445,27),(.34,27),(.192,53),(.298,53)]:
  t=r*np.sqrt((n-2)/(1-r*r));print(r,2*s.t.sf(t,n-2),s.t.sf(t,n-2))
T=s.ttest_ind_from_stats
for a in [(37.2,10.7,38.5,9.59),(16.1,3.02,15,2.34),(1.31,.928,10.6,5.64),(4.62,7.84,11.4,12.2)]:
  print(a,*[T(a[0],a[1],26,a[2],a[3],27,equal_var=e).pvalue for e in(True,False)])
for t in ([[15,11],[15,12]],[[9,17],[9,18]]):print(s.chi2_contingency(t,correction=False)[1],s.chi2_contingency(t)[1])
print(s.chi2_contingency([[3,18,2,0,1],[0,17,5,1,3]])[1])
print(2*s.t.sf(2.73,52),2*s.t.sf(3.78,52),1.96*.267/53**.5)
"
```

```
Exit code 1
# Claims for Dimakopoulos, Megevand, Stieglitz, Imbach & Sarnthein (2022), eLife 11:e78677,
# on OpenNeuro ds004752.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-10-28, protocol pilot-12 as stated in docs/protocol.md.
#
# Text read: the version of record, full text from Europe PMC (PMC9374435, full-text XML converted
# to text): main text, figure legends, Table 1 and Materials and methods. The supplement is
# given by its descriptions only: Supplementary file 1 (coordinates of the hippocampal electrode
# tips, and the ECoG locations of Participants 1 to 4) and the legends of Figure 1, figure
# supplement 1 and Figure 4, figure supplement 1 are not in the text. No claim below rests on
# their content beyond what the main text states.
#
# Code read: https://github.com/vdimakopoulos/verbal_working_memory at commit 395ae13 (MATLAB,
# FieldTrip). It holds the preprocessing helpers (trial selection, bipolar montage, task-period
# windows), the beamforming and Granger script (Source Localization/MainSourceAnalysisConnectivity.m),
# the 10% trial subsampling (calculateGranger_random_trial_sampling.m), the per-participant
# ΔGranger and figure scripts (MeanSourceGranger.m, DeltaGranger_EEG.m,
# Delta_Granger_EEG_incorrectTrials.m), the group spectrum statistics (statistics_fr.m) and a
# single-participant behaviour script (BehaviourAnalysis.m). It does not hold the calls of the
[... 25 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import math
def tsf(t,df):
  c=math.exp(math.lgamma((df+1)/2)-math.lgamma(df/2))/math.sqrt(df*math.pi)
  n=20000;U=200.;t=abs(t)
  # substitution x=t+u/(1-u)
  s=0
  for i in range(n):
    u=(i+.5)/n;x=t+u/(1-u);s+=c*(1+x*x/df)**(-(df+1)/2)/(1-u)**2/n
  return 2*s
N=lambda z:math.erfc(abs(z)/2**.5)
for n,b,se,p in [('2b',.416,.083,.001),('2b c',.208,.079,.009),('bon',.126,.059,.038),('bon c',.15,.07,.031),('3',.155,.068,.025),('3c',.133,.05,.007),('p3b',.045,.08,.575),('4',.116,.039,.004),('4c',.078,.027,.004),('4HD',.04,.037,.003),('4i',.227,.082,.007),('4ic',.179,.06,.003),('5',.198,.097,.045),('5c',.171,.074,.02)]:
  z=b/se;print(n,round(z,2),'norm %.4f t51 %.4f t98 %.4f'%(N(z),tsf(z,51),tsf(z,98)),p)
for r,n in [(.445,27),(.34,27),(.192,53),(.298,53)]:
  t=r*math.sqrt((n-2)/(1-r*r));print(r,'%.4f'%tsf(t,n-2),'one-sided %.4f'%(tsf(t,n-2)/2))
for a in [('age',37.2,10.7,38.5,9.59),('edu',16.1,3.02,15,2.34),('bdi',4.62,7.84,11.4,12.2)]:
  se=math.sqrt(a[2]**2/26+a[4]**2/27);t=(a[1]-a[3])/se;print(a[0],t,tsf(t,51))
def chi(a,b,c,d):
  n=a+b+c+d;x=n*(a*d-b*c)**2/((a+b)*(c+d)*(a+c)*(b+d));return math.erfc(math.sqrt(x/2))
print('sex',chi(15,11,15,12),'eth',chi(9,17,9,18))
print('t52',tsf(2.73,52),tsf(3.78,52),'ci half',2.007*.267/53**.5)
E
python $TMPDIR/c.py; grep -il 'rlmer\|robustlmm' claims/*.yaml | head -3
```

```
2b 5.01 norm 0.0000 t51 0.0000 t98 0.0000 0.001
2b c 2.63 norm 0.0085 t51 0.0112 t98 0.0098 0.009
bon 2.14 norm 0.0327 t51 0.0375 t98 0.0352 0.038
bon c 2.14 norm 0.0321 t51 0.0369 t98 0.0346 0.031
3 2.28 norm 0.0226 t51 0.0269 t98 0.0248 0.025
3c 2.66 norm 0.0078 t51 0.0104 t98 0.0091 0.007
p3b 0.56 norm 0.5738 t51 0.5762 t98 0.5751 0.575
4 2.97 norm 0.0029 t51 0.0045 t98 0.0037 0.004
4c 2.89 norm 0.0039 t51 0.0057 t98 0.0048 0.004
4HD 1.08 norm 0.2797 t51 0.2847 t98 0.2823 0.003
4i 2.77 norm 0.0056 t51 0.0078 t98 0.0067 0.007
4ic 2.98 norm 0.0029 t51 0.0044 t98 0.0036 0.003
5 2.04 norm 0.0412 t51 0.0464 t98 0.0439 0.045
5c 2.31 norm 0.0208 t51 0.0249 t98 0.0229 0.02
0.445 0.0200 one-sided 0.0100
0.34 0.0827 one-sided 0.0414
0.192 0.1684 one-sided 0.0842
0.298 0.0302 one-sided 0.0151
age -0.46518588137641464 0.6437786022583762
edu 1.4784297020875492 0.14544281599243114
[... 4 more lines not kept]
```

**Agent calls Bash**

```bash
cat > claims/campbell-2023.yaml <<'E'
# Claims for Campbell et al. (2023), "Electrophysiological Markers of Aberrant Cue-Specific
# Exploration in Hazardous Drinkers", Computational Psychiatry 7(1), doi:10.5334/cpsy.96, on
# OpenNeuro ds004595.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-29, protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC11104413, open access JATS, flattened),
# with main text, Methods and figure legends, and the supplement (Supplemental Table 1 and
# Supplemental Figure 1, PDF). The images of Figures 1 to 5 were not supplied. No expected value
# below comes from them, but the scale of their axes could not be checked.
#
# Code: the paper links no code repository. It says that all data and code are in the dataset
# itself (OpenNeuro ds004595). A reader does not open the dataset's files, so the code was NOT
# read. Every detail named as open below is open in the text. Where the deposited code settles
# one, that code is the paper's own and comes next after the Methods (protocol, Reader, step 2).
#
# Data the paper used: 53 participants, 27 hazardous drinkers (HD, 15 female, AUDIT > 7 for men
# and > 6 for women, recruited from ABQDrinQ) and 26 controls (15 female, AUDIT < 4), left from
# 30 and 28 recruited after five exclusions (one control with a high AUDIT score on the day, two
# with poor EEG, two outliers at SD >= 3 on the outcome measures). The groups of the last four
# are not given. Measures are AUDIT, BDI, demographics, an image rating task (puppies, nature,
# babies, alcohol, neutral, negative; 6 images each; pleasantness 1 to 9), and a three-armed
# bandit of 350 trials with alcohol and non-alcohol beverage images. Each trial has a fixation
# cross (600 to 800 ms), a choice display of three images (up to 1500 ms to respond), a blank
# (100 to 300 ms) and feedback (+1 or ~, 1000 ms). About 2.97% of trials had no response. 50 novel
# images (half alcohol) each replaced one option, 5 to 9 trials apart (M 6.86, SD 1.63). Reward
# probabilities were 0.2, 0.5 or 0.8, with at most two options sharing one.
# EEG has 64 channels (Brain Vision, 500 Hz, 0.01 to 100 Hz, reference CPz, ground FPz), with EKG
# and VEOG.
#
# Definitions the criteria share are written out in full in the first claim that needs them and
# referred to by claim id afterwards:
#   behaviour measure and robust model   fig2b-group-cue-interaction
#   POMDP coefficients                   fig2c-bonus-group-cue-interaction
#   P3a and P3b amplitudes               fig3-p3a-three-way-choice
#
# Tolerances: for a model estimate b the tolerance is the standard error printed with it, the
# paper's own uncertainty. Elsewhere it is 10% of the value, except where a reason is given.
#
# Points in the paper's numbers that bear on the criteria (arithmetic on the printed values only):
#   - b = 0.04, SE = 0.037, p = 0.003 (BONUS by P3a in HD) cannot all be right, as 0.04/0.037
#     gives p of about 0.28. With that SE, p = 0.003 needs a b of about 0.11.
#   - rho(25) = 0.34 with p = 0.041 (alcohol ratings by AUDIT) fits a one-sided test; two-sided
#     it is about 0.083.
#   - The paired comparisons' p-values fit a normal reference distribution (b = 0.208, SE = 0.079,
#     p = 0.009). Those of the BONUS interaction (p = 0.038) fit a t distribution with about 51
#     degrees of freedom.
#   - The group differences of Figure 2B (0.208 in each direction) are large beside Supplemental
#     Figure 1A and 1B, where the groups' probabilities of choosing the novel stimulus on the
#     post-insertion trial look to differ by about 0.03 (alcohol) and 0 (non-alcohol). How cue
#     type is assigned, and the scale of the outcome, are therefore named as open.
#   - The Discussion speaks of 26 hazardous drinkers, the Methods and Table S1 of 27.
#
# Not made claims: the checks of normality and homoscedasticity (they justify the robust tests),
# and the abstract's sentence that P3a and P3b amplitudes to non-alcohol cues did not differ
# between groups, since the Results report no test of the amplitudes themselves.
schema_version: 2
paper: doi:10.5334/cpsy.96
claims:
- id: demographics-groups-matched
  statement: Hazardous drinkers and controls did not differ significantly in sex, tobacco or
    nicotine use, ethnicity, race, age or years of education.
  source: Methods and Materials, Participants; Supplemental Table 1
  quote: There were no significant differences between groups for sex ( p = 0.874), tobacco/nicotine
    use ( p = 0.638), ethnicity ( p = 0.933), race ( p = 0.231), age ( p = 0.741), or years of
    education ( p = 0.151)
  statistics:
  - about: sex
    p: 0.874
    n: 27 hazardous drinkers and 26 controls
  - about: tobacco or nicotine use
    p: 0.638
  - about: ethnicity
    p: 0.933
  - about: race
    p: 0.231
  - about: age
    p: 0.741
  - about: years of education
    p: 0.151
  criterion: A claim of absence. The final sample of 53 (Participants), hazardous drinkers against
    controls. The paper does not name the tests. The readings are, for age and education, (a) a
    two-sample t-test or (b) a Mann-Whitney test, and for the categorical variables a chi-square
    test of the contingency table without continuity correction (a standard choice). The
    threshold is p < 0.05, the level the paper's significance statements imply. Reproduced
    when no variable differs significantly, not reproduced when any does. The
    group means, SDs and counts are shown beside Supplemental Table 1 (age 37.2 (10.7) and 38.5
    (9.59), education 16.1 (3.02) and 15 (2.34), 15 of 26 and 15 of 27 female). A variable that
    is not available is named and the claim is judged on the others.
- id: audit-bdi-group-difference
  statement: Hazardous drinkers had higher AUDIT scores and higher Beck Depression Inventory scores
    than controls.
  source: Methods and Materials, Participants; Supplemental Table 1
  quote: The groups did significantly differ for AUDIT ( p < .001) and Beck Depression Inventory (BDI)
    scores ( Beck et al., 1988 ) ( p = 0.023)
  statistics:
  - about: AUDIT, hazardous drinkers against controls
    p: 0.001
    p_relation: "<"
    n: 27 hazardous drinkers and 26 controls
  - about: BDI, hazardous drinkers against controls
    p: 0.023
    n: 27 hazardous drinkers and 26 controls
  expected:
  - quantity: mean AUDIT, controls
    value: 1.31
    tolerance: 0.131
  - quantity: mean AUDIT, hazardous drinkers
    value: 10.6
    tolerance: 1.06
  - quantity: mean BDI, controls
    value: 4.62
    tolerance: 0.462
  - quantity: mean BDI, hazardous drinkers
    value: 11.4
    tolerance: 1.14
  criterion: Means from Supplemental Table 1, over the final sample. The test is not named. The
    readings are (a) a two-sample t-test and (b) a Mann-Whitney test, two-sided. Reproduced when
    the four means are within tolerance and both scores are higher in hazardous drinkers at p <
    0.05. Partially reproduced when both differences hold but a mean is outside its tolerance,
    or when only one of the two differences holds.
- id: bdi-audit-correlation
  statement: Within the hazardous drinking group, BDI and AUDIT scores were positively correlated.
  source: Methods and Materials, Participants
  quote: within the hazardous drinking group, BDI and AUDIT scores were correlated ( rho (25) = 0.445,
    p = 0.018)
  statistics:
  - test: rank correlation (rho)
    statistic: rho(25) = 0.445
    p: 0.018
    n: 27 hazardous drinkers
  expected:
    quantity: rho between BDI and AUDIT, hazardous drinkers
    value: 0.445
    tolerance: 0.0445
  criterion: Spearman correlation (the paper prints rho with 25 degrees of freedom) over the 27
    hazardous drinkers. Reproduced when rho is within tolerance and p < 0.05, partially
    reproduced when rho is positive with p < 0.05 but outside tolerance.
- id: alcohol-image-ratings
  statement: Hazardous drinkers rated alcohol images as more pleasant than controls did, while the
    groups rated the other image categories similarly.
  source: Methods and Materials, Beverage Image Set and Participant Ratings
  quote: Both controls and hazardous drinkers rated all classes of affective imagery similarly except
    for the alcohol images, which were rated more pleasant in hazardous drinkers ( p < .001)
  statistics:
  - about: pleasantness of alcohol images, hazardous drinkers against controls
    p: 0.001
    p_relation: "<"
  criterion: Each participant's mean pleasantness rating (1 to 9) over the six images of a category,
    compared between groups for each of the six categories (puppies, nature, babies, alcohol,
    neutral, negative), as the section describes. The test is not named. The readings are (a) a
    two-sample t-test per category and (b) a Mann-Whitney test per category, two-sided, at 0.05.
    Reproduced when alcohol images are rated higher by hazardous drinkers at p < 0.05 and no
    other category differs. Partially reproduced when the alcohol difference holds and another
    category differs too.
- id: alcohol-ratings-audit-correlation
  statement: Within hazardous drinkers, a higher AUDIT score went with higher pleasantness ratings of
    alcohol images.
  source: Methods and Materials, Beverage Image Set and Participant Ratings
  quote: Within hazardous drinkers, AUDIT score correlated significantly with pleasantness ratings for
    alcohol images ( rho (25) = 0.34, p = 0.041)
  statistics:
  - test: rank correlation (rho)
    statistic: rho(25) = 0.34
    p: 0.041
    n: 27 hazardous drinkers
  expected:
    quantity: rho between AUDIT and mean alcohol image pleasantness, hazardous drinkers
    value: 0.34
    tolerance: 0.034
  criterion: Spearman correlation over the 27 hazardous drinkers of AUDIT with the mean rating of the
    six alcohol images. The paper does not say whether the test is one-sided; rho(25) = 0.34 with
    p = 0.041 fits a one-sided test and not a two-sided one. Both readings are shown. Reproduced
    when rho is within tolerance and p < 0.05 under one reading, partially reproduced when only
    one of the two conditions holds.
- id: fig2a-exploration-peaks-post-insertion
  statement: Participants tended not to choose the novel stimulus on the trial it was inserted, and
    waited until the next trial (post-insertion) to sample it.
  source: Results, Increased Exploration of Novel Alcohol Cues in Hazardous Drinkers, paragraph 1;
    Figure 2A; Supplemental Figure 1A and 1B
  quote: Participants did not tend to explore on the insertion trial and instead waited until the next
    trial (post-insertion) to sample new stimuli
  criterion: For each participant, the proportion of insertions on which the novel stimulus was chosen
    on the insertion trial (trial 0) and on the first trial after it (trial 1), over both cue
    types, as in Figure 2A. The paper reports no test. Reproduced when the mean over the 53
    participants is higher on trial 1 than on trial 0 in both groups, partially reproduced when
    it is in one group only. The paper does not say whether trials without a response count in
    the denominator. The readings are (a) responded trials only and (b) all trials. The values
    per cue type and group are shown beside Supplemental Figure 1A and 1B, where they read as
    about 0.23 to 0.30 on the insertion trial and 0.39 to 0.42 on the post-insertion trial.
- id: fig2a-exploit-more-than-explore
  statement: On the first post-insertion trial participants chose the best available alternative
    (exploitation) more often than the novel stimulus (exploration).
  source: Results, Increased Exploration of Novel Alcohol Cues in Hazardous Drinkers, paragraph 1;
    Figure 2A
  quote: Participants tended to exploit more often than they explored ( Figure 2a ; MD = 0.063; t(52) =
    2.73, p = 0.008)
  statistics:
  - about: best alternative against novel, first post-insertion trial
    test: t-test
    statistic: t(52) = 2.73
    p: 0.008
    n: 53 participants
  expected:
    quantity: mean difference in choice probability, best alternative minus novel
    value: 0.063
    tolerance: 0.023
  criterion: Per participant, over all insertions of both cue types, the probability on the first trial
    after the insertion of choosing the novel option, the best alternative (the familiar option
    with the highest reward probability) and the worst alternative (the familiar option with the
    lowest), as defined in Methods, Evaluating Assumptions of the General Linear Model. A paired
    t-test over participants, as t(52) for 53 participants implies. The tolerance is the standard
    error the paper's numbers give (0.063/2.73). Open are (1) the denominator, (a) responded
    trials or (b) all post-insertion trials; and (2) insertions whose two familiar options share
    one reward probability, which the design allows, (a) left out, (b) ranked by observed reward
    rate so far, or (c) a choice of either counted as best. Reproduced when the difference is
    within tolerance and positive with p < 0.05, partially reproduced when it is positive with p
    < 0.05 but outside tolerance.
- id: fig2a-explore-more-than-worst
  statement: On the first post-insertion trial participants chose the novel stimulus more often than
    the worst alternative.
  source: Results, Increased Exploration of Novel Alcohol Cues in Hazardous Drinkers, paragraph 1;
    Figure 2A
  quote: they also explored more often than they chose the worst stimulus ( Figure 2a ; MD = 0.064;
    t(52) = 3.78, p < .001)
  statistics:
  - about: novel against worst alternative, first post-insertion trial
    test: t-test
    statistic: t(52) = 3.78
    p: 0.001
    p_relation: "<"
    n: 53 participants
  expected:
    quantity: mean difference in choice probability, novel minus worst alternative
    value: 0.064
    tolerance: 0.017
  criterion: The probabilities, the paired t-test and the open readings of
    fig2a-exploit-more-than-explore. The tolerance is the standard error the paper's numbers give
    (0.064/3.78). Reproduced when the difference is within tolerance and positive with p < 0.05,
    partially reproduced when it is positive with p < 0.05 but outside tolerance.
- id: fig2b-group-cue-interaction
  statement: Explore minus exploit choice probability depended on the interaction of group and cue
    type, with hazardous drinkers' exploration biased towards alcohol cues relative to controls.
  source: Results, Increased Exploration of Novel Alcohol Cues in Hazardous Drinkers, paragraph 2;
    Figure 2B
  quote: we ran a model predicting choice behavior from group and cue type (b = –0.416, SE = 0.083, p <
    .001)
  statistics:
  - about: group by cue type
    test: robust linear mixed effects model
    statistic: b = -0.416, SE = 0.083
    p: 0.001
    p_relation: "<"
    n: 27 hazardous drinkers and 26 controls
  expected:
    quantity: group by cue type coefficient, oriented as (control minus hazardous drinker) for
      alcohol minus the same for non-alcohol
    value: -0.416
    tolerance: 0.083
  criterion: |-
    Behaviour measure. Per participant and cue type, on the first trial after a novel insertion,
    the probability of choosing the novel option minus that of choosing the best alternative (the
    familiar option with the highest reward probability; Results, same paragraph, and Methods,
    Evaluating Assumptions of the General Linear Model).
    Robust model. A robust linear mixed effects model that down-weights observations with
    excessively high residuals (same Methods section, citing Koller 2016, the robustlmm R package),
    with group, cue type and their interaction as fixed effects and participant as a random effect
    (Methods, Modeling Approach and Outlier Removal). Random intercept and the package's default
    weighting are standard choices, as the paper gives neither.
    The sentence does not say which coefficient b = -0.416 is. It equals the difference of the two
    group contrasts that follow it (-0.208 minus 0.208), so it is read as the interaction under
    treatment coding.
    Open in the text, each reading to be run. (1) Cue type is (a) that of the novel image
    inserted, as "in response to the presentation of each novel cue type" says, or (b) that of the
    image chosen, as "chosen cue type" in the P3 Results says, so that exploiting counts under the
    type of the familiar image picked. (2) The outcome is (a) in probability units or (b)
    standardised. (3) The denominator and tied alternatives, as in
    fig2a-exploit-more-than-explore. (4) How p is obtained from the robust model, (a) a t
    distribution with degrees of freedom from the matching non-robust model or (b) a normal
    distribution.
    Reproduced when the coefficient is within tolerance, in the stated direction, with p < 0.05.
    Partially reproduced when it has that direction with p < 0.05 but is outside tolerance.
- id: fig2b-hd-explore-alcohol
  statement: Hazardous drinkers explored novel alcohol stimuli more often than controls did.
  source: Results, Increased Exploration of Novel Alcohol Cues in Hazardous Drinkers, paragraph 2;
    Figure 2B
  quote: found that hazardous drinkers explored alcohol stimuli more often than controls ( Figure 2b ;
    b = –0.208, SE = 0.079, p = 0.009)
  statistics:
  - about: control minus hazardous drinker, alcohol cues
    test: paired comparison of estimated marginal means from the robust mixed effects model
    statistic: b = -0.208, SE = 0.079
    p: 0.009
    corrected: false discovery rate (two tests)
    n: 27 hazardous drinkers and 26 controls
  expected:
    quantity: explore minus exploit probability for alcohol cues, control minus hazardous drinker
    value: -0.208
    tolerance: 0.079
  depends_on:
  - fig2b-group-cue-interaction
  criterion: From the model of fig2b-group-cue-interaction, under each of its readings, the contrast of
    estimated marginal means between groups for alcohol cues, with false discovery rate
    correction over two tests (Methods, Modeling Approach and Outlier Removal), read as the two
    group contrasts, one per cue type. Reproduced when the contrast is within tolerance, with
    hazardous drinkers higher and p < 0.05. Partially reproduced when hazardous drinkers are
    higher at p < 0.05 but the contrast is outside tolerance.
- id: fig2b-controls-explore-nonalcohol
  statement: Controls explored novel non-alcohol stimuli more often than hazardous drinkers did.
  source: Results, Increased Exploration of Novel Alcohol Cues in Hazardous Drinkers, paragraph 2;
    Figure 2B
  quote: Controls also explored non-alcohol stimuli more often than hazardous drinkers ( Figure 2b ; b
    = 0.208, SE = 0.079, p = 0.009)
  statistics:
  - about: control minus hazardous drinker, non-alcohol cues
    test: paired comparison of estimated marginal means from the robust mixed effects model
    statistic: b = 0.208, SE = 0.079
    p: 0.009
    corrected: false discovery rate (two tests)
    n: 27 hazardous drinkers and 26 controls
  expected:
    quantity: explore minus exploit probability for non-alcohol cues, control minus hazardous drinker
    value: 0.208
    tolerance: 0.079
  depends_on:
  - fig2b-group-cue-interaction
  criterion: As fig2b-hd-explore-alcohol, for non-alcohol cues. Reproduced when the contrast is within
    tolerance, with controls higher and p < 0.05. Partially reproduced when controls are higher
    at p < 0.05 but the contrast is outside tolerance.
- id: pomdp-fit-choice-correlation
  statement: Estimates from the POMDP model correlated with each participant's choice behaviour (mean
    0.737), and the correlation did not differ between controls and hazardous drinkers.
  source: Results, Increased Exploration BONUS for Alcohol Cues in Hazardous Drinkers
  quote: POMDP model-derived estimates for all choices correlated with choice behavior for each
    participant ( M = 0.737, SD = 0.267, 95% CI = 0.6–0.84) and this correlation did not differ
    between controls and hazardous drinkers (t = 0.308, p = 0.758)
  statistics:
  - about: correlation of model estimates with choice behaviour, over participants
    ci:
      level: 0.95
      low: 0.6
      high: 0.84
  - about: correlation, controls against hazardous drinkers
    test: t-test
    statistic: t = 0.308
    p: 0.758
  expected:
    quantity: mean over participants of the correlation between model estimates and choices
    value: 0.737
    tolerance: 0.137
  depends_on:
  - fig2c-bonus-group-cue-interaction
  criterion: The tolerance reaches the lower bound of the printed confidence interval, the further of
    its two bounds (0.6 and 0.84). The model is that of fig2c-bonus-group-cue-interaction. The
    paper does not say what is correlated. The readings are (a) per participant, the model's
    choice probabilities and the observed choice proportions of the novel, best and worst options
    over trials since insertion, the quantities of Figure 2A; and (b) the model's choice
    probability and the choice made (0 or 1), over all options and trials. Pearson correlation is
    a standard choice. The groups are compared with a two-sample t-test. Reproduced when, under
    one reading, the mean is within tolerance and the groups do not differ at p < 0.05.
    Partially reproduced when only one of the two holds.
- id: bonus-iev-coefficient-correlation
  statement: Participants' BONUS and IEV coefficients were negatively correlated for non-alcohol cues,
    and not significantly correlated for alcohol cues.
  source: Results, Increased Exploration BONUS for Alcohol Cues in Hazardous Drinkers
  quote: Subject-level POMDP estimated coefficients reflected each individual's degree of reliance on
    the exploration BONUS and IEV signals in shaping their decision-making separately for alcohol (
    rho (51) = –0.192, p = 0.167) and non-alcohol cues ( rho (51) = –0.298, p = 0.031)
  statistics:
  - about: alcohol cues
    test: rank correlation (rho)
    statistic: rho(51) = -0.192
    p: 0.167
    n: 53 participants
  - about: non-alcohol cues
    test: rank correlation (rho)
    statistic: rho(51) = -0.298
    p: 0.031
    n: 53 participants
  expected:
  - quantity: rho, alcohol cues
    value: -0.192
    tolerance: 0.0192
  - quantity: rho, non-alcohol cues
    value: -0.298
    tolerance: 0.0298
  depends_on:
  - fig2c-bonus-group-cue-interaction
  criterion: The sentence does not name the two variables correlated. They are read as the BONUS and the
    IEV coefficient of each participant, the only two it mentions. Spearman correlation over the
    53 participants, per cue type, with the coefficients of fig2c-bonus-group-cue-interaction.
    Reproduced when both values are within tolerance and only the non-alcohol one has p < 0.05.
    Partially reproduced when the pattern of significance and the negative signs hold but a value
    is outside tolerance.
- id: fig2c-bonus-group-cue-interaction
  statement: Exploration BONUS coefficients depended on the interaction of group and cue type.
  source: Results, Increased Exploration BONUS for Alcohol Cues in Hazardous Drinkers; Figure 2C
  quote: We found that BONUS values were predicted by a two-way interaction between group and cue type
    (b = –0.126, SE = 0.059, p = 0.038)
  statistics:
  - about: group by cue type on BONUS
    test: robust linear mixed effects model
    statistic: b = -0.126, SE = 0.059
    p: 0.038
    n: 27 hazardous drinkers and 26 controls
  expected:
    quantity: group by cue type coefficient on BONUS, oriented as (control minus hazardous drinker)
      for alcohol minus the same for non-alcohol
    value: -0.126
    tolerance: 0.059
  criterion: |-
    POMDP coefficients. For each participant, the weights of the immediate expected value (IEV) and
    of the exploration BONUS in the choices, separately for alcohol and non-alcohol stimuli, over
    all trials (Methods, Computational Modeling, and Evaluating Assumptions of the General Linear
    Model). IEV is the likelihood that an option will be rewarded given its past outcomes. The
    future expected value (FEV) is the discounted future reward expected after choosing it, from a
    partially observable Markov decision process. BONUS is the FEV of an option minus the average
    FEV over all options.
    The paper gives no equations or parameters. For the state space and formalism it cites
    Averbeck 2015, Costa et al. 2019 and Hogeveen et al. 2022, from which this model is said to
    differ only in the separate weights for alcohol and non-alcohol stimuli. Open in the text are
    (1) the discount factor, horizon and novelty rate used for FEV; (2) the choice rule and the
    fitting (objective, starting points, bounds); and (3) whether IEV and BONUS weights for the two
    cue types are (a) fitted together in one model of all choices or (b) in a separate fit per cue
    type. The author takes (1) and (2) from the code the paper says is deposited with the data, or
    from the cited papers, and runs both readings of (3) unless that code settles it. Coefficients
    deposited by the authors may be shown as a comparison.
    Test. The robust model of fig2b-group-cue-interaction with BONUS as the outcome. Reproduced
    when the interaction is within tolerance, in the stated direction, with p < 0.05. Partially
    reproduced when it has that direction with p < 0.05 but is outside tolerance.
- id: fig2c-hd-higher-alcohol-bonus
  statement: Hazardous drinkers had higher BONUS values for alcohol cues than controls.
  source: Results, Increased Exploration BONUS for Alcohol Cues in Hazardous Drinkers; Figure 2C
  quote: Hazardous drinkers had higher BONUS values for alcohol cues than did controls ( Figure 2c ; b =
    –0.15, SE = 0.07, p = 0.031)
  statistics:
  - about: control minus hazardous drinker, BONUS for alcohol cues
    test: paired comparison of estimated marginal means from the robust mixed effects model
    statistic: b = -0.15, SE = 0.07
    p: 0.031
    corrected: false discovery rate (two tests)
    n: 27 hazardous drinkers and 26 controls
  expected:
    quantity: BONUS for alcohol cues, control minus hazardous drinker
    value: -0.15
    tolerance: 0.07
  depends_on:
  - fig2c-bonus-group-cue-interaction
  criterion: From the model of fig2c-bonus-group-cue-interaction, the contrast of estimated marginal
    means between groups for alcohol cues, with false discovery rate correction over two tests
    (Methods, Modeling Approach and Outlier Removal). The printed p fits the uncorrected value of
    b/SE, so the uncorrected p is shown too. Reproduced when the contrast is within tolerance,
    with hazardous drinkers higher and p < 0.05. Partially reproduced when hazardous drinkers are
    higher at p < 0.05 but the contrast is outside tolerance.
- id: fig2d-iev-no-difference
  statement: IEV coefficients did not differ by group, cue type or their interaction.
  source: Results, Increased Exploration BONUS for Alcohol Cues in Hazardous Drinkers; Figure 2D
  quote: No other main effects were significant, and IEV coefficients did not differ as a function of
    group, cue type, or their interaction
  depends_on:
  - fig2c-bonus-group-cue-interaction
  criterion: A claim of absence. The robust model of fig2b-group-cue-interaction with the IEV
    coefficient of fig2c-bonus-group-cue-interaction as the outcome, at the 0.05 level. The paper
    prints no values. Reproduced when neither main effect nor the interaction has p < 0.05, not
    reproduced when any does. The three estimates and their standard errors are given either way.
- id: fig3-p3a-three-way-choice
  statement: Explore minus exploit choice was predicted by a three-way interaction of group, cue type
    and P3a amplitude.
  source: Results, Increased P3a with Exploration of Alcohol Cues in Hazardous Drinkers; Figure 3
  quote: We found that probability of selecting the novel stimulus was predicted by a three-way
    interaction between group, chosen cue type, and P3a (b = 0.155, SE = 0.068, p = 0.025)
  statistics:
  - about: group by cue type by P3a
    test: robust linear mixed effects model
    statistic: b = 0.155, SE = 0.068
    p: 0.025
    n: 27 hazardous drinkers and 26 controls
  expected:
    quantity: size of the group by cue type by P3a coefficient, positive when the P3a slope for
      alcohol relative to non-alcohol is greater in hazardous drinkers than in controls
    value: 0.155
    tolerance: 0.068
  criterion: |-
    P3a and P3b amplitudes. From Methods, EEG Data Preprocessing and Analysis, band-pass 0.1 to
    20 Hz, ICA to remove eyeblinks, average reference, poor electrodes and epochs removed by visual
    inspection, epochs from -500 to 1000 ms around stimulus presentation (the three choice stimuli,
    as the Results say), baseline corrected and averaged. P3a is the mean at FCz from 350 to 530 ms
    and P3b the mean at POz from 230 to 430 ms. Each is the post-insertion trial minus the
    pre-insertion trial (Results, same section).
    Open in the text, each reading to be run. (1) The pre-insertion trial is (a) the trial before
    the novel image appears, as the legends of Figure 1B and Supplemental Figure 1 have it, or (b)
    the trial immediately before the post-insertion trial, which is the insertion trial itself, as
    the Results' "immediately preceding trial" can be read. (2) The baseline is (a) the whole
    pre-stimulus period, -500 to 0 ms, or (b) the last 200 ms before the stimulus, a common choice.
    (3) Cue type is that of (a) the inserted image or (b) the chosen image ("chosen cue type").
    The electrodes and epochs rejected, and the ICA components removed, are not listed; a stated
    automatic rule is needed, recorded as an assumption, unless the deposited data mark them.
    Test. The outcome is the explore minus exploit measure of fig2b-group-cue-interaction, as the
    Figure 3 legend states (the Results sentence calls it the probability of selecting the novel
    stimulus, shown as a variant). The robust model has group, cue type, P3a and all their
    interactions, with one row per participant and cue type and participant as a random effect.
    ERP outliers are removed when their Mahalanobis distance exceeds 13.82 (2 predictors, alpha =
    0.001; Methods, Modeling Approach and Outlier Removal). The two variables are not named and
    are read as (a) the P3 amplitude and the outcome or (b) P3a and P3b; the units are (a) the rows
    of the model or (b) single trials, as "ERP trial outliers" says. The coding of the factors and
    the scaling of the amplitude (microvolts or standardised) are not given either; treatment
    coding, which the numbers of fig2b-group-cue-interaction fit, is used, and both scalings run.
    Reproduced when the interaction has p < 0.05, the stated direction and a size within
    tolerance. Partially reproduced when p < 0.05 and the direction hold but not the size.
- id: fig3-hd-p3a-alcohol-exploration
  statement: In hazardous drinkers, unlike controls, exploring novel alcohol cues went with a larger
    P3a.
  source: Results, Increased P3a with Exploration of Alcohol Cues in Hazardous Drinkers; Figure 3 and
    its legend
  quote: In hazardous drinkers, the decision to explore novel alcohol cues was associated with an
    increase in the P3a relative to controls ( Figure 3 ; b = 0.133, SE = 0.05, p = 0.007)
  statistics:
  - about: paired comparison of P3a slopes on explore minus exploit choice
    test: paired comparison from the robust mixed effects model
    statistic: b = 0.133, SE = 0.05
    p: 0.007
    corrected: false discovery rate (two tests)
    n: 27 hazardous drinkers and 26 controls
  expected:
    quantity: difference between P3a slopes on explore minus exploit choice
    value: 0.133
    tolerance: 0.05
  depends_on:
  - fig3-p3a-three-way-choice
  criterion: From the model of fig3-p3a-three-way-choice, under each of its readings, a contrast of the
    estimated P3a slopes with false discovery rate correction over two tests (Methods, Modeling
    Approach and Outlier Removal). Two contrasts fit the text, (a) hazardous drinkers minus
    controls for alcohol cues, as the Results sentence says ("relative to controls"), and (b)
    alcohol minus non-alcohol cues within hazardous drinkers, as the Figure 3 legend says ("an
    increase in the exploration of alcohol cues relative to non-alcohol cues"). Both are shown.
    Reproduced when, under one of them, the contrast is within tolerance, positive, with p <
    0.05. Partially reproduced when it is positive with p < 0.05 but outside tolerance.
- id: p3b-not-related-to-choice
  statement: P3b amplitude was not related to explore-exploit choice toward alcohol or non-alcohol cues
    in either group.
  source: Results, Increased P3a with Exploration of Alcohol Cues in Hazardous Drinkers
  quote: P3b amplitude was not influenced by explore-exploit tendencies toward alcohol or non-alcohol
    cues in controls or hazardous drinkers (b = –0.045, SE = 0.08, p = 0.575)
  statistics:
  - about: P3b amplitude in the model of explore minus exploit choice
    test: robust linear mixed effects model
    statistic: b = -0.045, SE = 0.08
    p: 0.575
    n: 27 hazardous drinkers and 26 controls
  depends_on:
  - fig3-p3a-three-way-choice
  criterion: A claim of absence. The model of fig3-p3a-three-way-choice with P3b (POz, 230 to 430 ms) in
    place of P3a. The paper does not say which coefficient it prints. It is read as the group by
    cue type by P3b interaction, the counterpart of the P3a result and the only term that covers
    both groups and both cue types. Reproduced when that interaction has p >= 0.05, not
    reproduced when p < 0.05. The estimate is given beside -0.045 (SE 0.08), and the other P3b
    terms are shown as variants.
- id: fig4-bonus-p3a-stronger-alcohol
  statement: Across groups, the relation between BONUS and P3a amplitude was stronger for alcohol than
    for non-alcohol cues, a two-way interaction of cue type and P3a.
  source: Results, Increased P3a with Exploration BONUS for Alcohol Cues in Hazardous Drinkers
  quote: We found that BONUS coefficients were predicted by a two-way interaction between chosen cue type
    and P3a amplitude (b = –0.116, SE = 0.039, p = 0.004). The BONUS and P3a had a stronger
    relationship for alcohol relative to non-alcohol stimuli across groups (b = 0.078, SE = 0.027, p
    = 0.004)
  statistics:
  - about: cue type by P3a on BONUS
    test: robust linear mixed effects model
    statistic: b = -0.116, SE = 0.039
    p: 0.004
    n: 27 hazardous drinkers and 26 controls
  - about: P3a slope on BONUS, alcohol minus non-alcohol, across groups
    test: paired comparison from the robust mixed effects model
    statistic: b = 0.078, SE = 0.027
    p: 0.004
    n: 27 hazardous drinkers and 26 controls
  expected:
  - quantity: P3a slope on BONUS, alcohol minus non-alcohol, averaged over groups
    value: 0.078
    tolerance: 0.027
  - quantity: size of the cue type by P3a coefficient on BONUS
    value: 0.116
    tolerance: 0.039
  depends_on:
  - fig2c-bonus-group-cue-interaction
  - fig3-p3a-three-way-choice
  criterion: The robust model of fig3-p3a-three-way-choice with the BONUS coefficient of
    fig2c-bonus-group-cue-interaction as the outcome and group, cue type, P3a and their
    interactions as predictors, under each reading named there. The printed interaction is
    negative and the contrast positive, so the sign of the first depends on the factor coding,
    which the paper does not give; its size alone is compared. Under treatment coding it is the
    interaction in the reference group, and which group that is is not given, so (a) controls and
    (b) hazardous drinkers are both run, with (c) the average over groups. Reproduced when the
    slope is greater for alcohol across groups with p < 0.05 and both values are within
    tolerance under one reading. Partially reproduced when the slope is greater for alcohol with
    p < 0.05 but a value is outside tolerance.
- id: fig4-bonus-p3a-hd-only
  statement: The stronger relation of BONUS with P3a for alcohol than for non-alcohol cues was present
    in hazardous drinkers and not in controls.
  source: Results, Increased P3a with Exploration BONUS for Alcohol Cues in Hazardous Drinkers; Figure
    4 and its legend
  quote: Separated by group, this difference was only apparent in hazardous drinkers ( Figure 4 ; b =
    0.04, SE = 0.037, p = 0.003)
  statistics:
  - about: P3a slope on BONUS, alcohol minus non-alcohol, hazardous drinkers
    test: paired comparison from the robust mixed effects model
    statistic: b = 0.04, SE = 0.037
    p: 0.003
    corrected: false discovery rate (two tests)
    n: 27 hazardous drinkers
  depends_on:
  - fig4-bonus-p3a-stronger-alcohol
  criterion: From the model of fig4-bonus-p3a-stronger-alcohol, the alcohol minus non-alcohol contrast of
    the P3a slopes within each group, with false discovery rate correction over the two groups
    (Methods, Modeling Approach and Outlier Removal). No expected value is set, because b = 0.04
    and SE = 0.037 do not give p = 0.003; the measured estimate and SE are shown beside them, and
    beside the 0.11 that this SE and p would need. Reproduced when the contrast is positive with p <
    0.05 in hazardous drinkers and has p >= 0.05 in controls. Partially reproduced when it is
    positive with p < 0.05 in both groups.
- id: fig4-iev-p3a-three-way
  statement: IEV coefficients were predicted by a three-way interaction of group, cue type and P3a,
    driven by a P3a that decreased as the IEV of alcohol cues increased in hazardous drinkers.
  source: Results, Increased P3a with Exploration BONUS for Alcohol Cues in Hazardous Drinkers; Figure
    4 and its legend
  quote: IEV coefficients were predicted by a three-way interaction between group, chosen cue type, and
    P3a (b = –0.227, SE = 0.082, p = 0.007). Paired comparisons showed that this effect was driven
    primarily by greater attenuation of the P3a in response to familiar alcohol cues in hazardous
    drinkers ( Figure 4 ; b = –0.179, SE = 0.06, p = 0.003)
  statistics:
  - about: group by cue type by P3a on IEV
    test: robust linear mixed effects model
    statistic: b = -0.227, SE = 0.082
    p: 0.007
    n: 27 hazardous drinkers and 26 controls
  - about: P3a slope on IEV, hazardous drinkers, alcohol cues
    test: paired comparison from the robust mixed effects model
    statistic: b = -0.179, SE = 0.06
    p: 0.003
    corrected: false discovery rate (two tests)
  expected:
  - quantity: group by cue type by P3a coefficient on IEV, negative when the P3a slope for alcohol
      relative to non-alcohol is lower in hazardous drinkers than in controls
    value: -0.227
    tolerance: 0.082
  - quantity: difference between P3a slopes on IEV, hazardous drinkers' alcohol slope minus its
      comparison
    value: -0.179
    tolerance: 0.06
  depends_on:
  - fig2c-bonus-group-cue-interaction
  - fig3-p3a-three-way-choice
  criterion: The robust model of fig3-p3a-three-way-choice, under each reading named there, with the IEV
    coefficient of fig2c-bonus-group-cue-interaction as the outcome. The comparison for the
    second value is (a) non-alcohol cues within hazardous drinkers, as the Figure 4 legend says,
    or (b) controls for alcohol cues, the other paired comparison between groups that the Results
    sentence allows. Reproduced when the interaction and, under one of these, the contrast are
    negative with p < 0.05 and within tolerance. Partially reproduced when the interaction is
    negative with p < 0.05 but a value is outside tolerance or the contrast is not significant.
- id: fig5-iev-p3b-three-way
  statement: IEV coefficients were predicted by a three-way interaction of group, cue type and P3b
    amplitude, and the IEV of alcohol cues increased with P3b in hazardous drinkers relative to
    controls.
  source: Results, Increased P3a with Exploration BONUS for Alcohol Cues in Hazardous Drinkers; Figure
    5 and its legend
  quote: IEV coefficients were predicted by a three-way interaction between group, chosen cue type, and
    P3b amplitude (b = 0.198, SE = 0.097, p = 0.045). P3b amplitude was associated with increased
    IEV of alcohol cues for hazardous drinkers ... ( Figure 5 ; b = 0.171, SE = 0.074, p = 0.02)
  statistics:
  - about: group by cue type by P3b on IEV
    test: robust linear mixed effects model
    statistic: b = 0.198, SE = 0.097
    p: 0.045
    n: 27 hazardous drinkers and 26 controls
  - about: P3b slope on IEV for alcohol cues, hazardous drinkers against controls
    test: paired comparison from the robust mixed effects model
    statistic: b = 0.171, SE = 0.074
    p: 0.02
    corrected: false discovery rate (two tests)
    n: 27 hazardous drinkers and 26 controls
  expected:
  - quantity: group by cue type by P3b coefficient on IEV, positive when the P3b slope for alcohol
      relative to non-alcohol is greater in hazardous drinkers than in controls
    value: 0.198
    tolerance: 0.097
  - quantity: P3b slope on IEV for alcohol cues, hazardous drinkers minus controls
    value: 0.171
    tolerance: 0.074
  depends_on:
  - fig2c-bonus-group-cue-interaction
  - fig3-p3a-three-way-choice
  criterion: The robust model of fig3-p3a-three-way-choice, under each reading named there, with P3b
    (POz, 230 to 430 ms) as the amplitude and the IEV coefficient of
    fig2c-bonus-group-cue-interaction as the outcome. The contrast is between groups for alcohol
    cues, as both the Results and the Figure 5 legend say. Reproduced when the interaction and
    the contrast are positive with p < 0.05 and within tolerance. Partially reproduced when the
    interaction is positive with p < 0.05 but a value is outside tolerance or the contrast is
    not significant.
- id: fig5-bonus-p3b-no-relation
  statement: P3b amplitude was not related to the value of exploration (BONUS) in hazardous drinkers.
  source: Discussion, paragraph 1; Figure 5 (BONUS by P3b)
  quote: P3b amplitudes were not sensitive to the value of exploration in hazardous drinkers
  depends_on:
  - fig2c-bonus-group-cue-interaction
  - fig3-p3a-three-way-choice
  criterion: A claim of absence. The paper ran a robust model with group, cue type and P3b as predictors
    of BONUS (Results, Increased P3a with Exploration BONUS for Alcohol Cues in Hazardous
    Drinkers) and prints no values for it. That model is run as in fig5-iev-p3b-three-way with
    BONUS as the outcome. Reproduced when no term that contains P3b (its main effect, its two-way
    interactions and the three-way interaction) has p < 0.05, not reproduced when any does. The
    P3b slopes within hazardous drinkers, per cue type, are shown as a variant.
- id: figs1-response-time-insertion
  statement: In both groups and for both cue types, response times were longest on the trial of a novel
    insertion, compared with the trials before and after it.
  source: Supplemental Figure 1C and 1D
  inferred: Read from the bars of Supplemental Figure 1C and 1D. No sentence of the paper states it, and
    the legend only names the measure and the trials.
  criterion: Mean response time from the choice display, in ms, over responded trials, for the
    pre-insertion, insertion and post-insertion trials, per participant, then averaged per group
    and cue type, as the figure's axes and legend give it. The paper reports no test.
    Reproduced when the insertion trial has the longest mean response time in all four
    combinations of group and cue type, partially reproduced when it does in two or three. The
    means are shown beside the bars, which read as about 650 to 690 ms before, 760 to 815 ms on
    and 670 to 720 ms after the insertion. Trials are typed by the cue type of the inserted image.
E
python tools/claims_check.py claims/campbell-2023.yaml paper/10.5334-cpsy.96.txt
grep -n -i 'rather\|—' claims/campbell-2023.yaml; git status --short
python -c "
import yaml;c=yaml.safe_load(open('claims/campbell-2023.yaml'))['claims'];print(len(c),*[sum(k in x for x in c) for k in('quote','inferred','statistics','expected','criterion')])"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/campbell-2023.yaml`. The checker found every quote and statistical value in the text and reported 0 problems.

**Text read**
- I read the full text as served by PubMed Central (PMC11104413), including the Methods and figure legends. I also read the supplement PDF (Table S1 and Figure S1).
- **Code not read:** the paper says its code is only in ds004595, whose files I may not open.

**Claims:** 25 in total.

| Field | Claims |
|---|---|
| Quote | 24 |
| `inferred` (response times, read from Figure S1C and S1D) | 1 |
| Statistics | 21 |
| Expected values | 17 |
| Criterion | 25 |

**Details the paper leaves open, with the readings named**
- **Cue type:** that of the inserted image, or that of the chosen image.
- **Choice measure:**
  - Outcome in probability units or standardised.
  - Denominator of responded trials or all trials.
  - Tied alternatives left out, ranked by observed reward, or either counted as best.
- **Model p-values:** t or normal distribution. Factor coding is not given: treatment coding is used, with both reference groups run for the BONUS by P3a interaction.
- **POMDP model:**
  - Alcohol and non-alcohol weights fitted jointly or separately.
  - Discount factor, horizon, novelty rate, choice rule and fitting are not given. They must come from the deposited code or the cited papers.
  - Two readings of what "correlated with choice behavior" compares.
- **EEG:**
  - Pre-insertion trial as the one before the insertion, or the insertion trial itself.
  - Baseline of -500 to 0 ms or -200 to 0 ms.
  - Outlier variables and units, and amplitude scaling, each have two readings.
  - Rejected electrodes, epochs and ICA components are not listed.
- **Paired comparisons:** the text and legends differ for the P3a contrasts on choice and on IEV. Both contrasts are named.
- **Group and rating tests:** not named, so t-test or Mann-Whitney. The ratings by AUDIT correlation is one-sided or two-sided.
- **P3b null result (b = -0.045):** the coefficient is not identified. I read it as the three-way interaction.

**Missing or inconsistent in the paper**
- **BONUS by P3a in hazardous drinkers:** b = 0.04, SE = 0.037 and p = 0.003 cannot all be right, so that claim has no expected value.
- **Ratings by AUDIT:** rho = 0.34 with p = 0.041 fits only a one-sided test.
- **Figure 2B:** the group differences of 0.208 look large beside Figure S1A and S1B.
- **No printed values:** the IEV null result and the BONUS by P3b model have none.
- **Figures 1 to 5:** the images were not supplied. No expected value needs them, but I could not check their axis scales.
- **P3 amplitudes:** the abstract says they did not differ between groups for non-alcohol cues, but the Results report no such test, so I made no claim.

## End of run

11 turns, 4 minutes, $1.23 at API prices, result: success.
