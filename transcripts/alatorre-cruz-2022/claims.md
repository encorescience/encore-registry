# alatorre-cruz-2022 · claims · run 52554169038

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims | head -60; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
awk '/^#+ .*[Rr]eader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md | head -c 28000
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 135 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fnhum.2022.760234.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls papers | head; cat papers/datasets/alatorre-cruz-2022.yaml 2>/dev/null; grep -ril alatorre papers docs 2>/dev/null | head
```

```
total 68
drwxr-xr-x  2 runner runner  4096 Dec 29 16:02 .
drwxr-xr-x 20 runner runner  4096 Dec 29 16:02 ..
-rw-r--r--  1 runner runner 60998 Dec 29 16:02 10.3389-fnhum.2022.760234.txt
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.3389/fnhum.2022.760234
title: 'Effect of Obesity on Arithmetic Processing in Preteens With High and Low Math Skills: An Event-Related
  Potentials Study'
datasets:
- archive: openneuro
[... 3 more lines not kept]
```

**Agent**

The text is complete: the paper cites no supplement and links no analysis code. Next I'm checking which printed statistics agree with each other, because that decides some of the readings.

**Agent calls Bash**

```bash
python - <<'E'
try:
    from scipy import stats as s
except ImportError:
    print("no scipy"); raise SystemExit
for f in (5.32,5.42,4.10,4.65,4.71,4.37,4.96): print(f, s.f.sf(f,1,58))
print('F TM',s.f.sf(12.89,1,57),'WRAT',s.f.sf(9.84,1,56),s.f.sf(11.03,1,56))
print('t',2*s.t.sf(.3,60),2*s.t.sf(.9,60))
print('chi',s.chi2.sf(.91,1),s.chi2.sf(.29,1))
for c in (False,True): print([s.chi2_contingency(t,correction=c)[:2] for t in ([[11,18],[13,20]],[[10,21],[14,17]])])
for r,n in((-.42,61),(.38,31),(-.39,31)): print(r,2*s.t.sf(abs(r)*((n-2)/(1-r*r))**.5,n-2))
for m,p,h,F in((1.98,.03,.75,4.65),(2.53,.04,1.2,4.71)):
    se=m/s.t.isf(p/2,58); print('int F opp',((m+h)/(se*2**.5))**2,'same',((m-h)/(se*2**.5))**2,F)
E
sed -n 1,90p claims/andreassen-2022.yaml
```

```
no scipy
# Claims for Andreassen, Hall, Khatibzadeh, Jutfelt & Kermen (2022), "Brain dysfunction during
# warming is linked to oxygen limitation in larval zebrafish", PNAS 119, e2207052119, on Figshare
# item 19640805.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-26,
# protocol as stated in docs/protocol.md (version pilot-19).
#
# Text read: the version of record (open access, PMC9522358), as served by Europe PMC from its
# JATS XML, in paper/10.1073-pnas.2207052119.txt: Significance, introduction, Results, figure
# legends of Figs. 1 to 6, Discussion, Methods and Data availability; and the SI Appendix
# (pnas.2207052119.sapp.pdf), appended to the same file: legends of Figs. S1 to S4, Movies S1 to
# S3, SI Statistical Analyses and the captions of Tables S1 to S10. The bodies of Tables S1 to
# S10 are images and are not in the text; they were read from the rendered pages 6 to 11 of
# paper/10.1073-pnas.2207052119.supp-sapp.pdf. Values quoted from those tables have no sentence
# in the text and are marked as read from the table. The quote checker cannot find three
# p-values printed only in those images (0.233 in Table S1; 0.008 and 0.030 in Table S10); they
# were confirmed by reading the rendered pages.
#
# Code read: none. The R code for the statistical analyses and figures is deposited in the same
# Figshare item as the data (doi:10.6084/m9.figshare.19640805, "Data and R script for ..."), and
[... 71 more lines not kept]
```

**Agent calls Bash**

```bash
python - <<'E'
from math import *
def p2(t,n):
    c=gamma((n+1)/2)/sqrt(n*pi)/gamma(n/2); N=20000; h=abs(t)/N
    f=lambda x:c*(1+x*x/n)**(-(n+1)/2)
    s=f(0)+f(abs(t))+sum((4 if i%2 else 2)*f(i*h) for i in range(1,N))
    return 1-2*s*h/3
def tinv(p,n):
    a,b=0,10
    for _ in range(35):
        m=(a+b)/2
        if p2(m,n)>p:a=m
        else:b=m
    return a
for F in(5.32,5.42,4.10,4.65,4.71,4.37,4.96):print(F,round(p2(sqrt(F),58),4))
print('TM',p2(sqrt(12.89),57),'WRAT',p2(sqrt(9.84),56),p2(sqrt(11.03),56))
print('t60',p2(.3,60),p2(.9,60)); print('chi p',erfc(sqrt(.91/2)),erfc(sqrt(.29/2)))
for a,b,c,d in((11,18,13,20),(10,21,14,17)):
    n=a+b+c+d;x=n*(a*d-b*c)**2/((a+b)*(c+d)*(a+c)*(b+d));print('chi2',x,erfc(sqrt(x/2)))
for r,n in((-.42,61),(.38,31),(-.39,31)):print(r,p2(r*sqrt((n-2)/(1-r*r)),n-2))
for m,p,h,F in((1.98,.03,.75,4.65),(2.53,.04,1.2,4.71)):
    se=m/tinv(p,58);print('F opp',((m+h)/(se*2**.5))**2,'same',((m-h)/(se*2**.5))**2,F, 'p high',p2(h/se,58))
print('TM',(8.03+9.61+9.16+8.75)/4,(10.75+11.27+10.49+10.76)/4,'WRAT',(104.01+108.2+105.74)/3,(108.62+116.37+113.32)/3)
print('asin max',asin(1))
E
```

```
5.32 0.0247
5.42 0.0234
4.1 0.0475
4.65 0.0352
4.71 0.0341
4.37 0.041
4.96 0.0298
TM 0.0006881767224510282 WRAT 0.0027212044324321782 0.0015824817159048044
t60 0.7652140752134595 0.3717183723881837
chi p 0.3401144187180106 0.5902205302745532
chi2 0.013923261654659114 0.9060701368453563
chi2 1.087719298245614 0.29697709161512464
-0.42 0.0007524124441777857
0.38 0.03497620434178106
-0.39 0.030089973104988954
F opp 4.704816298827542 same 0.9550532783877669 4.65 p high 0.4028451323234994
F opp 4.797186521752217 same 0.6099190850453535 4.71 p high 0.3231428509118496
TM 8.8875 10.817499999999999 WRAT 105.98333333333333 112.77
asin max 1.5707963267948966
```

**Agent calls Bash**

```bash
cat > claims/alatorre-cruz-2022.yaml <<'E'
# Claims for Alatorre-Cruz, Downs, Hagood, Sorensen, Williams & Larson-Prior (2022), "Effect of
# Obesity on Arithmetic Processing in Preteens With High and Low Math Skills: An Event-Related
# Potentials Study", Frontiers in Human Neuroscience, doi:10.3389/fnhum.2022.760234, on
# OPENNEURO:ds004019.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# Text read: the full text as served by PubMed Central (PMC8960456, open access JATS), in
# paper/10.3389-fnhum.2022.760234.txt: abstract, introduction, Materials and Methods, Results,
# legends, Tables 1 to 4 and Discussion. No PDF was supplied, so the figures were not seen; every
# number below is printed in the text or a table. The text cites no supplement.
# Code read: none. The paper links no analysis code. The dataset's files were not looked at.
#
# DATA THE PAPER USED. 62 right-handed preteens aged 9 to 10 years (38 female, 24 male). 29 obese
# (above the 95th BMI percentile) and 33 non-obese (5th to 90th). K-means clustering split them
# into obese low math skill 14, obese high 15, non-obese low 17, non-obese high 16. Per subject:
# age, sex, SES score, BMI, BMI percentile; CAS score (30 three-operand addition and subtraction
# problems, given before the EEG); psychometric tests (BRIEF, D-KEFS, CMS, WASI-II, WCST, WRAT-4);
# accuracy and response time (RT) in the task; 128-channel EGI HydroCel EEG at 500 Hz.
# Task (Experimental Design; Figure 1): blank 100 ms, two-operand problem 300 ms, blank 1200 ms,
# three answer choices 400 ms (always including the correct one), response interval 1400 ms,
# feedback 500 ms. Two blocks of 120 trials, 120 additions and 120 subtractions in all, after
# 20 practice trials (10 and 10), which are not experimental trials.
#
# SHARED METHOD, cited by the criteria as "the shared ERP method" (Data Acquisition/
# Pre-processing; Event-Related Potential Data; Amplitude and Latency Analyses). EEGLAB; common
# average reference; band-pass 0.1 to 57 Hz; ICA with removal of eye movement, blink and heart
# components; bad channels interpolated by spherical splines (fewer than ten); segments from -200
# to 1000 ms around the onset of the answer choices; segments with a zero-variance channel or a
# channel amplitude above 100 microvolts dropped, then visual inspection; baseline -200 to 0 ms;
# averages per participant and condition of correctly answered trials only. Mean amplitude, and
# latency as time to peak amplitude, per component. Windows given with the components: P150
# positive, 100 to 200 ms; P300 positive, 200 to 400 ms; arithmetic N400 negative, 300 to 500 ms.
# ROIs (EGI sensor numbers). P150 and P300: right frontal 3, 4, 117, 118, 122, 123, 124; left
# frontal 19, 20, 23, 24, 27, 28, 33; fronto-central 5, 6, 10, 11, 12, 16, 18. N400: right central
# 87, 93, 103, 104, 105, 110, 111; left central 29, 30, 35, 36, 37, 41, 42; central 6, 7, 31, 55,
# 80, 106, Cz; right parietal 85, 86, 91, 92, 97, 98; left parietal 47, 51, 52, 53, 59, 60;
# centro-parietal 61, 62, 67, 72, 77, 78.
#
# SHARED TEST, cited as "the shared ANOVA". Weight group (obese, non-obese) by math skill level
# (low, high) between subjects, separately for addition and subtraction, for each measure and
# each ROI, in SPSS 20. The paper calls it a three-way ANOVA with the measure (or the ROI's
# sensors) as the within-subject factor. The between-subject effects of such a design equal those
# of a two-way ANOVA on each subject's mean over the within-subject levels, with F(1,58) for 62
# subjects, as printed. The type of sums of squares is not stated; type III, the SPSS default, is
# a standard choice, and type II is shown beside it.
#
# DETAILS THE PAPER LEAVES OPEN, with the readings its text allows.
# 1. Measurement windows. A collapsed localizer (average over conditions) identified them, and
#    the ranges are given where the grand averages are described. Readings: (W1) the printed
#    ranges are the measurement windows; (W2) the ranges only bound the search, and the window of
#    each component is found on the collapsed average inside its range. The rule that would fix
#    W2's width is not given, so W1 is the reading the text best supports.
# 2. Latency. Readings: (L1) peak found at each sensor and averaged over the ROI, which the
#    sensors as within-subject factor supports; (L2) peak found on the ROI's average waveform.
#    The peak is the most positive point for P150 and P300, the most negative for N400. For mean
#    amplitude the two are the same.
# 3. FDR. The set of comparisons corrected together is not stated, and the text says only
#    p-values significant after FDR are reported. The printed ERP p-values are the uncorrected
#    ones of the printed F (5.32 gives 0.025, 5.42 gives 0.023, 4.10 gives 0.048, 4.65 gives
#    0.035, 4.71 gives 0.034). The positive ERP claims are therefore judged on the uncorrected p,
#    and FDR (Benjamini-Hochberg) over the ROIs of a component and measure is shown beside it.
# 4. Clustering inputs. See clustering-four-groups.
# 5. RT and accuracy scoring. See rt-skill-addition and accuracy-no-differences.
# 6. ICA components and segments were judged by eye. No reading replaces that; if the dataset
#    holds no cleaned data, any automatic substitute is an assumption, to be recorded. Filter type
#    and order are not given either; a standard zero-phase filter is a standard choice.
# 7. sLORETA settings. See source-p300-left-spl.
#
# MATH SKILL GROUPS. Claims that use math skill level depend on clustering-four-groups. If the
# dataset gives the paper's own group of each subject, that is the paper's assignment and is used;
# otherwise the groups come from the clustering.
#
# INCONSISTENCIES IN THE TEXT, noted for the author.
# - N400 latency in the central ROI: the sentence, Figure 4's legend, the Discussion and the sign
#   of Cohen's d say shorter in obese; the printed means say longer (431.0 against 404.81 ms).
# - Table 3 gives subtraction accuracy of non-obese low-skill preteens as 1.86; the arcsine
#   transform cannot exceed 1.571. The value is probably a misprint.
# - The chi-squared statistics for sex, printed as 0.91 and 0.29, do not give the printed p-values
#   0.56 and 0.21. Uncorrected tests on Table 2's counts give 0.014 (p = 0.91) and 1.09
#   (p = 0.30), so the printed statistics look like p-values.
# - Accepted segments, subtraction: t(60) = -0.90 would give p = 0.37, not the printed 0.93.
# - WRAT-4 weight effect: p = 0.003 in the text, 0.002 in Table 4. TM effect size 0.69 in the
#   text, 0.68 in Table 4.
# - The source analysis threshold is p < 0.05 and the reported result has p = 0.05.
# - The TM and N400 amplitude correlation is said to hold "in both regions"; only the left
#   parietal ROI is reported.
#
# NOT CLAIMED: the power analysis (a method), and the Discussion's interpretations (attention
# allocation, retrieval, compensation), which no test in the paper addresses.
schema_version: 2
paper: doi:10.3389/fnhum.2022.760234
claims:
- id: clustering-four-groups
  statement: K-means clustering on arithmetic score and task performance divides the preteens into
    14 obese with low, 15 obese with high, 17 non-obese with low and 16 non-obese with high math
    skills.
  source: Results, Clustering Analyses Results of Preteens's Math Skill Level, paragraph 1
  quote: Cluster analysis resulted in identification of four weight by math skill groups. (1) 14
    participants with obesity and low math skills, (2) 15 preteens with obesity and high math
    skills, (3) 17 non-obese preteens with low math skills, and (4) 16 non-obese preteens with high
    math skills
  expected:
  - quantity: obese participants with low math skills
    value: 14
    tolerance: 1.4
    unit: participants
  - quantity: obese participants with high math skills
    value: 15
    tolerance: 1.5
    unit: participants
  - quantity: non-obese participants with low math skills
    value: 17
    tolerance: 1.7
    unit: participants
  - quantity: non-obese participants with high math skills
    value: 16
    tolerance: 1.6
    unit: participants
  criterion: K-means on five variables per participant, the CAS score and the accuracy and RT of
    each condition (Methods, Clustering Analysis to Determinate Math Skill Level). The section says
    the level was determined "for each weight group", so k = 2 within each weight group, the
    cluster with the shorter RTs being the high-skill one (Results, Behavioral Results). The paper
    does not say how the variables were scaled. Readings are (a) raw values and (b) z-scores.
    Whether accuracy entered as a percentage or arcsine transformed is not said either; both are
    run under each reading. The starting centres are not given; many random starts keeping the
    lowest within-cluster sum of squares is a standard choice. Reproduced when all four counts are
    within tolerance under one reading. Counting group labels supplied with the dataset does not
    test the clustering and is reported apart.
- id: fig3a-cas-weight
  statement: Non-obese preteens score higher than obese preteens on the complex addition and
    subtraction problems (CAS) given before the task (21.30 against 18.91).
  source: Results, Clustering Analyses Results of Preteens's Math Skill Level, paragraph 1; Figure 3A
  quote: The non-obese preteens had higher CAS scores than participants with obesity (Obese, M =
    18.91; non-obese, M = 21.30)
  statistics:
  - about: main effect of weight group
    test: three-way ANOVA
    statistic: F(1,58) = 4.37, Cohen's d = -0.50
    p: 0.04
    n: 29 obese and 33 non-obese preteens
  expected:
  - quantity: mean CAS score, obese
    value: 18.91
    tolerance: 1.891
    unit: problems correct
  - quantity: mean CAS score, non-obese
    value: 21.3
    tolerance: 2.13
    unit: problems correct
  criterion: The shared ANOVA on the CAS score (Methods, Clustering Analysis to Determinate Math
    Skill Level). Reproduced when the weight effect has p < 0.05, the non-obese mean is higher and
    both means are within tolerance. Partially reproduced when the effect holds but a mean does
    not. The paper does not say whether the means are over participants or marginal means over the
    skill levels; both are readings.
  depends_on:
  - clustering-four-groups
- id: fig3a-cas-skill
  statement: Preteens in the high math skill groups score higher on the CAS problems than those in
    the low-skill groups (21.38 against 18.83), with no interaction between weight group and skill
    level.
  source: Results, Clustering Analyses Results of Preteens's Math Skill Level, paragraph 1; Figure 3A
  quote: higher CAS scores were found for preteens with high math skill level than those with lower
    performance (Low, M = 18.83; high, 21.38). No significant weight group by math skill level
    interaction in CAS scores was observed
  statistics:
  - about: main effect of math skill level
    test: three-way ANOVA
    statistic: F(1,58) = 4.96, Cohen's d = -0.53
    p: 0.03
    n: 31 low-skill and 31 high-skill preteens
  expected:
  - quantity: mean CAS score, low math skill
    value: 18.83
    tolerance: 1.883
    unit: problems correct
  - quantity: mean CAS score, high math skill
    value: 21.38
    tolerance: 2.138
    unit: problems correct
  criterion: The shared ANOVA on the CAS score. Reproduced when the skill effect has p < 0.05 with
    the high-skill mean higher, both means are within tolerance and the interaction has p >= 0.05.
    Partially reproduced when the skill effect holds but another part does not. Means over
    participants and marginal means are both readings, as in fig3a-cas-weight.
  depends_on:
  - clustering-four-groups
- id: table2-age-ses-no-difference
  statement: Age and socioeconomic status do not differ between weight groups or math skill levels.
  source: Results, Demographic Results, paragraph 1; Table 2
  quote: No differences between weight groups or math skill level in age or SES score were found
  criterion: A claim of absence, on the paper's test, the shared ANOVA on age and on SES score
    (Methods, Demographic Data) at p < 0.05, the level marked in the paper's legends. Reproduced
    when neither main effect is significant for either measure; not reproduced when any is. The
    four group means are reported beside Table 2.
  depends_on:
  - clustering-four-groups
- id: table2-bmi
  statement: BMI and BMI percentile are higher in the obese than in the non-obese group, with no
    interaction with math skill level.
  source: Results, Demographic Results, paragraph 1; Table 2
  quote: As expected, significant main effect of weight group in BMI ... and BMI percentile ... were
    seen. The preteens with obesity showed higher scores in both measures than their normal-weight
    peers
  statistics:
  - about: BMI, main effect of weight group
    test: three-way ANOVA
    statistic: F(1,58) = 144.88, Cohen's d = 3.00
    p: 0.001
    p_relation: "<"
    n: 29 obese and 33 non-obese preteens
  - about: BMI percentile, main effect of weight group
    test: three-way ANOVA
    statistic: F(1,58) = 94.58, Cohen's d = 2.60
    p: 0.001
    p_relation: "<"
    n: 29 obese and 33 non-obese preteens
  expected:
  - quantity: mean BMI, obese low skill
    value: 26.4
    tolerance: 2.64
    unit: kg/m2
  - quantity: mean BMI, obese high skill
    value: 26.9
    tolerance: 2.69
    unit: kg/m2
  - quantity: mean BMI, non-obese low skill
    value: 17.45
    tolerance: 1.745
    unit: kg/m2
  - quantity: mean BMI, non-obese high skill
    value: 17.13
    tolerance: 1.713
    unit: kg/m2
  - quantity: mean BMI percentile, obese low skill
    value: 96.73
    tolerance: 9.673
    unit: percentile
  - quantity: mean BMI percentile, obese high skill
    value: 97.63
    tolerance: 9.763
    unit: percentile
  - quantity: mean BMI percentile, non-obese low skill
    value: 53.94
    tolerance: 5.394
    unit: percentile
  - quantity: mean BMI percentile, non-obese high skill
    value: 51.16
    tolerance: 5.116
    unit: percentile
  criterion: The shared ANOVA on BMI and on BMI percentile (Methods, Demographic Data). Reproduced
    when both weight effects have p < 0.001 with obese higher, neither interaction has p < 0.05 and
    the means are within tolerance. Partially reproduced when the weight effects hold but another
    part does not.
  depends_on:
  - clustering-four-groups
- id: table2-sex-no-difference
  statement: The proportion of girls and boys does not differ between weight groups or between math
    skill levels.
  source: Results, Demographic Results, paragraph 1; Table 2
  quote: The weight groups or participants with low or high math skill level did not differ in gender
  statistics:
  - about: weight group
    test: Chi-squared test
    statistic: χ2(1) = 0.91
    p: 0.56
    n: 29 obese and 33 non-obese preteens
  - about: math skill level
    test: Chi-squared test
    statistic: χ2(1) = 0.29
    p: 0.21
    n: 31 low-skill and 31 high-skill preteens
  criterion: A claim of absence, on the paper's test, a Chi-squared test of sex by weight group and
    of sex by skill level (Methods, Demographic Data). Reproduced when both have p >= 0.05. The
    printed statistics and p-values do not agree with each other (see the opening comment), so they
    are not values to match. The counts are compared with Table 2 (male/female, obese low 5/9,
    obese high 6/9, non-obese low 5/12, non-obese high 8/8).
  depends_on:
  - clustering-four-groups
- id: accuracy-no-differences
  statement: Response accuracy in the arithmetic task does not differ between weight groups or math
    skill levels, for addition or for subtraction.
  source: Results, Behavioral Results of Math Task, Addition, paragraph 1 and Subtraction, paragraph 1;
    Figure 3B and 3C; Table 3
  quote: no differences in response accuracy between weight groups or math skill level were observed
    ... There were no differences between weight groups or math skill levels in response accuracy
  criterion: A claim of absence, on the paper's test, the shared ANOVA per condition on accuracy
    transformed as arcsine(square root(percentage/100)) (Methods, Behavioral Data in Math Task), at
    p < 0.05. Reproduced when neither main effect is significant in either condition; not
    reproduced when any is. The paper records "no response" but does not say how it is scored.
    Accuracy over all 120 trials of a condition, with a missing response counted as not correct, is
    the primary scoring; accuracy over answered trials is shown as a variant. Group means are
    reported beside Table 3, whose value of 1.86 for non-obese low-skill subtraction is impossible
    under the transform.
  depends_on:
  - clustering-four-groups
- id: rt-no-weight-difference
  statement: Response times in the arithmetic task do not differ between obese and non-obese
    preteens, in either condition, and weight group does not interact with math skill level.
  source: Discussion, paragraph 1; Results, Behavioral Results of Math Task; Figure 3B and 3C; Table 3
  quote: Behaviorally, we observed no differences in accuracy or RT during the experimental math task
    between obese and non-obese participants
  criterion: A claim of absence, on the paper's test, the shared ANOVA on mean RT, separately for
    addition and subtraction (Methods, Behavioral Data in Math Task), at p < 0.05. Reproduced when
    neither the weight effect nor the interaction is significant in either condition; not
    reproduced when any is. RT is scored as in rt-skill-addition, with correct trials as the
    primary scoring and all answered trials as a variant.
  depends_on:
  - clustering-four-groups
- id: rt-skill-addition
  statement: In addition, preteens with low math skills respond more slowly than those with high math
    skills, whatever their weight group.
  source: Results, Behavioral Results of Math Task, Addition, paragraph 1; Figure 3B; Table 3
  quote: Preteens with low math skills had longer RT than those with high math skills
  statistics:
  - about: main effect of math skill level
    test: three-way ANOVA
    statistic: F(1,58) = 98.02, Cohen's d = 2.50 (printed "p < 0.000")
    p: 0.0
    p_relation: "<"
    n: 31 low-skill and 31 high-skill preteens
  expected:
  - quantity: mean RT, addition, obese low skill
    value: 850.64
    tolerance: 85.064
    unit: ms
  - quantity: mean RT, addition, non-obese low skill
    value: 826.41
    tolerance: 82.641
    unit: ms
  - quantity: mean RT, addition, obese high skill
    value: 651.87
    tolerance: 65.187
    unit: ms
  - quantity: mean RT, addition, non-obese high skill
    value: 626.12
    tolerance: 62.612
    unit: ms
  criterion: The shared ANOVA on each participant's mean RT in addition trials (Methods, Behavioral
    Data in Math Task). RT is timed from the onset of the answer choices, when the response
    interval opens (Experimental Design, "Upon choice presentation"). The paper does not say which
    trials enter. Readings are (a) correct trials and (b) all answered trials. Reproduced when,
    under one reading, the skill effect has p < 0.001 with low skill slower and the four means are
    within tolerance. Partially reproduced when the effect holds but a mean does not. RT is one of
    the clustering variables, so the effect is partly built in; the notes should say so.
  depends_on:
  - clustering-four-groups
- id: rt-skill-subtraction
  statement: In subtraction, preteens with low math skills respond more slowly than those with high
    math skills, whatever their weight group.
  source: Results, Behavioral Results of Math Task, Subtraction, paragraph 1; Figure 3C; Table 3
  quote: The participants with low math skill level displayed longer RT than preteens with high math
    skill level regardless of weight status
  statistics:
  - about: main effect of math skill level
    test: three-way ANOVA
    statistic: F(1,58) = 108.24, Cohen's d = 2.60 (printed "p < 0.000")
    p: 0.0
    p_relation: "<"
    n: 31 low-skill and 31 high-skill preteens
  expected:
  - quantity: mean RT, subtraction, obese low skill
    value: 864.0
    tolerance: 86.4
    unit: ms
  - quantity: mean RT, subtraction, non-obese low skill
    value: 819.94
    tolerance: 81.994
    unit: ms
  - quantity: mean RT, subtraction, obese high skill
    value: 648.27
    tolerance: 64.827
    unit: ms
  - quantity: mean RT, subtraction, non-obese high skill
    value: 615.75
    tolerance: 61.575
    unit: ms
  criterion: As rt-skill-addition, on subtraction trials, with the same two readings of which trials
    enter and the same rule for the outcome.
  depends_on:
  - clustering-four-groups
- id: table4-tm-weight
  statement: Obese preteens score lower than non-obese preteens on the trail making (TM) subtest of
    the D-KEFS, regardless of math skill level (8.89 against 10.81).
  source: Results, Psychometric Tests, paragraph 1; Table 4
  quote: Differences in psychometric tests were observed between weight groups regardless of math
    skill level in TM subtest of the D-KEFS ... with participants with obesity exhibiting lower
    scores than their normal-weight peers (TM subtest, obese, M = 8.89; non-obese, M = 10.81
  statistics:
  - about: main effect of weight group
    test: three-way ANOVA
    statistic: F(1,57) = 12.89, Cohen's d = 0.69
    p: 0.001
    n: 61 preteens, from the degrees of freedom
  expected:
  - quantity: mean TM score, obese
    value: 8.89
    tolerance: 0.889
    unit: scaled score
  - quantity: mean TM score, non-obese
    value: 10.81
    tolerance: 1.081
    unit: scaled score
  criterion: ANOVA with weight group and skill level between subjects and the four TM scores of Table
    1 (visual scanning, number sequencing, letter sequencing, number letter switching) within
    subjects (Methods, Psychometric Tests; Table 1, note 1). The printed means equal the averages of
    the four subscale means of Table 4, so a participant's TM score is the mean of the four.
    Reproduced when the weight effect has p < 0.05 with obese lower and both means are within
    tolerance. Partially reproduced when the effect holds but a mean does not. The degrees of
    freedom imply one participant without the test; who is not said.
  depends_on:
  - clustering-four-groups
- id: table4-wrat-weight
  statement: Obese preteens score lower than non-obese preteens on the WRAT-4 test of academic skills,
    regardless of math skill level (105.98 against 112.77).
  source: Results, Psychometric Tests, paragraph 1; Table 4
  quote: and WRAT-4 test ... with participants with obesity exhibiting lower scores than their
    normal-weight peers ... WRAT-4 scores, obese, M = 105.98; non-obese, M = 112.77
  statistics:
  - about: main effect of weight group
    test: three-way ANOVA
    statistic: F(1,56) = 9.84, Cohen's d = 0.68
    p: 0.003
    n: 60 preteens, from the degrees of freedom
  expected:
  - quantity: mean WRAT-4 score, obese
    value: 105.98
    tolerance: 10.598
    unit: standard score
  - quantity: mean WRAT-4 score, non-obese
    value: 112.77
    tolerance: 11.277
    unit: standard score
  criterion: ANOVA with weight group and skill level between subjects and the reading, spelling and
    math computation scores within subjects (Methods, Psychometric Tests; Table 1). The printed
    means equal the averages of the three subtest means of Table 4. Reproduced when the weight
    effect has p < 0.05 with obese lower and both means are within tolerance. Partially reproduced
    when the effect holds but a mean does not. The degrees of freedom imply two participants
    without the test; who is not said.
  depends_on:
  - clustering-four-groups
- id: table4-wrat-skill
  statement: Preteens with high math skills score higher on the WRAT-4 than those with low math skills
    (112.97 against 105.78).
  source: Results, Psychometric Tests, paragraph 1; Table 4
  quote: in the WRAT-4 test, where participants with high math skills had higher WRAT-4 scores than
    those with low math skills (Math skill level. low, M = 105.78; high, M = 112.97)
  statistics:
  - about: main effect of math skill level
    test: three-way ANOVA
    statistic: F(1,56) = 11.03, Cohen's d = 0.71
    p: 0.003
    n: 60 preteens, from the degrees of freedom
  expected:
  - quantity: mean WRAT-4 score, low math skill
    value: 105.78
    tolerance: 10.578
    unit: standard score
  - quantity: mean WRAT-4 score, high math skill
    value: 112.97
    tolerance: 11.297
    unit: standard score
  criterion: The ANOVA of table4-wrat-weight, main effect of math skill level. Reproduced when it has
    p < 0.05 with high skill higher and both means are within tolerance. Partially reproduced when
    the effect holds but a mean does not.
  depends_on:
  - clustering-four-groups
- id: table4-other-tests-no-difference
  statement: The other psychometric tests (BRIEF, CMS, WASI-II, WCST, and the verbal fluency and color
    word subtests of the D-KEFS) show no main effect of weight group or math skill level.
  source: Table 4
  inferred: Read from the p-value columns of Table 4. The Results name only the TM and WRAT-4 effects
    and no sentence states that the others were not significant.
  statistics:
  - about: BRIEF, weight group
    test: three-way ANOVA
    p: 0.9
  - about: BRIEF, math skill level
    test: three-way ANOVA
    p: 0.31
  - about: CMS, weight group
    test: three-way ANOVA
    p: 0.2
  - about: CMS, math skill level
    test: three-way ANOVA
    p: 0.67
  - about: D-KEFS verbal fluency, weight group
    test: three-way ANOVA
    p: 0.06
  - about: D-KEFS verbal fluency, math skill level
    test: three-way ANOVA
    p: 0.52
  - about: D-KEFS color word, weight group
    test: three-way ANOVA
    p: 0.31
  - about: D-KEFS color word, math skill level
    test: three-way ANOVA
    p: 0.1
  - about: WASI-II, weight group
    test: three-way ANOVA
    p: 0.26
  - about: WASI-II, math skill level
    test: three-way ANOVA
    p: 0.4
  - about: WCST, weight group
    test: three-way ANOVA
    p: 0.14
  - about: WCST, math skill level
    test: three-way ANOVA
    p: 0.79
  criterion: A claim of absence, on the paper's test, one ANOVA per test (per subtest for the D-KEFS)
    with weight group and skill level between subjects and the indices or subscales of Table 1
    within subjects, at p < 0.05. Reproduced when none of the twelve main effects is significant;
    not reproduced when any is. A test the dataset lacks is reported as untested.
  depends_on:
  - clustering-four-groups
- id: accepted-segments
  statement: On average 54 addition and 50 subtraction segments per participant are accepted, and the
    percentage accepted does not differ between groups.
  source: Methods, Event-Related Potential Data, paragraph 1
  quote: On average 54 segments of addition condition and 50 of subtraction condition were accepted).
    The percentage of accepted segments was not significantly different between groups
  statistics:
  - about: addition
    test: t-test
    statistic: t(60) = -0.30
    p: 0.76
    n: 62 preteens
  - about: subtraction
    test: t-test
    statistic: t(60) = -0.90
    p: 0.93
    n: 62 preteens
  expected:
  - quantity: mean number of accepted segments, addition
    value: 54
    tolerance: 5.4
    unit: segments
  - quantity: mean number of accepted segments, subtraction
    value: 50
    tolerance: 5.0
    unit: segments
  criterion: Segments left after the shared ERP method's artifact rejection, per participant and
    condition. The groups are not named; 60 degrees of freedom mean two groups, and obese against
    non-obese is the comparison of the study. Whether the count is before or after keeping correct
    trials only is not said; both are readings. Reproduced when, under one reading, both means are
    within tolerance and an independent t-test of the percentage accepted has p >= 0.05 in both
    conditions. Partially reproduced when only the tests or only the means hold. The final
    rejection was by eye, so counts from an automatic substitute rest on an assumption.
- id: erp-components-present
  statement: After the answer choices appear, the grand average ERPs show a frontal positivity at 100
    to 200 ms (P150), a frontal positivity at 200 to 400 ms (P300) and a central and parietal
    negativity at 300 to 500 ms (arithmetic N400), for addition and subtraction alike.
  source: Methods, Amplitude and Latency Analyses, paragraph 1; Discussion, paragraph 3
  quote: Grand averaged ERPs showed positivity between 100 and 200 ms (P150 component), followed by a
    positivity between 200 and 400 ms (P300 component, Polich, 2007 ) on frontal regions and a
    negative wave between 300 and 500 ms on central parietal regions (arithmetic N400)
  criterion: Grand average over all participants of the shared ERP method's averages, per condition,
    in the ROIs listed for each component. The paper describes polarity, window and region and
    gives no test. Reproduced when, in both conditions, the mean amplitude relative to baseline is
    positive over 100 to 200 ms and over 200 to 400 ms in the average of the three frontal ROIs,
    and negative over 300 to 500 ms in the average of the six central and parietal ROIs. Partially
    reproduced when some but not all of the six hold. Each ROI is also shown on its own.
- id: erp-addition-no-differences
  statement: In addition, no ERP component differs in amplitude or latency between weight groups or
    math skill levels, and the two factors do not interact.
  source: Results, Amplitude and Latency, Addition, paragraph 1
  quote: There were no significant differences between weight or math skill level groups in the
    amplitude or latency of ERPs components. No weight group by math skill level interaction was
    statistically significant
  criterion: A claim of absence, on the paper's test, the shared ANOVA on mean amplitude and on
    latency of P150 and P300 (three ROIs) and N400 (six ROIs) in addition, with FDR correction
    (Methods, Amplitude and Latency Analyses, paragraph 3), windows W1 and latency L1 of the opening
    comment. The set corrected together is not defined; it is taken as the ROIs of one component,
    measure and effect, an assumption, and all tests of the condition together are shown beside
    it. Reproduced when no main effect or interaction has a corrected p < 0.05; not reproduced when
    any does. The number of uncorrected p < 0.05 is reported either way.
  depends_on:
  - clustering-four-groups
- id: p150-subtraction-no-differences
  statement: In subtraction, P150 amplitude and latency do not differ between weight groups or math
    skill levels in any region.
  source: Results, Amplitude and Latency, Subtraction, paragraph 1
  quote: Comparison between preteens revealed no significant differences in P150 amplitude or latency
    between weight groups or math skill level for any ROI analyzed
  criterion: A claim of absence, on the paper's test, the shared ANOVA on P150 mean amplitude and
    latency in the three frontal ROIs in subtraction, with windows, latency and FDR sets as in
    erp-addition-no-differences. Reproduced when no main effect has a corrected p < 0.05; not
    reproduced when any does. Uncorrected p-values are reported either way.
  depends_on:
  - clustering-four-groups
- id: fig4a-p300-latency
  statement: In subtraction, P300 latency over left frontal sensors is longer in obese than in
    non-obese preteens, regardless of math skill level (315.14 against 285.86 ms).
  source: Results, Amplitude and Latency, Subtraction, paragraph 1; Figure 4A
  quote: A significant main effect of weight groups in P300 latency in the left frontal ROI was seen
    ... The participants with obesity showed longer P300 latency than their normal-weight peers
    (Obese, M = 315.14 ms; non-obese, M = 285.86 ms)
  statistics:
  - about: main effect of weight group, left frontal ROI
    test: three-way ANOVA
    statistic: F(1,58) = 5.32, Cohen's d = 0.44
    p: 0.02
    corrected: FDR, as the Methods state; the printed p matches the uncorrected one
    n: 29 obese and 33 non-obese preteens
  expected:
  - quantity: mean P300 latency, left frontal ROI, subtraction, obese
    value: 315.14
    tolerance: 31.514
    unit: ms
  - quantity: mean P300 latency, left frontal ROI, subtraction, non-obese
    value: 285.86
    tolerance: 28.586
    unit: ms
  criterion: The shared ERP method and the shared ANOVA on the latency of the positive peak in the left
    frontal ROI, under the window readings W1 and W2 and the latency readings L1 and L2 of the
    opening comment. Reproduced when, under one reading, the weight effect has uncorrected p < 0.05
    with obese longer and both means are within tolerance. Partially reproduced when the effect
    holds but a mean does not. A mean within tolerance does not count alone, as the tolerances of
    the two groups overlap. The FDR-corrected p over the three ROIs, and the other two ROIs, are
    shown.
  depends_on:
  - clustering-four-groups
- id: fig4b-n400-latency-right-central
  statement: In subtraction, arithmetic N400 latency over right central sensors is shorter in obese
    than in non-obese preteens, regardless of math skill level (384.96 against 416.67 ms).
  source: Results, Amplitude and Latency, Subtraction, paragraph 2; Figure 4B
  quote: The preteens with obesity showed shorter arithmetic N400 latency than their normal-weight peers
    in both ROIs (Right central, obese, M = 384.96 ms; non-obese, M = 416.67 ms
  statistics:
  - about: main effect of weight group, right central ROI
    test: three-way ANOVA
    statistic: F(1,58) = 5.42, Cohen's d = -0.46
    p: 0.02
    corrected: FDR, as the Methods state; the printed p matches the uncorrected one
    n: 29 obese and 33 non-obese preteens
  expected:
  - quantity: mean N400 latency, right central ROI, subtraction, obese
    value: 384.96
    tolerance: 38.496
    unit: ms
  - quantity: mean N400 latency, right central ROI, subtraction, non-obese
    value: 416.67
    tolerance: 41.667
    unit: ms
  criterion: As fig4a-p300-latency, on the latency of the negative peak in the right central ROI, with
    the same window and latency readings. Reproduced when, under one reading, the weight effect has
    uncorrected p < 0.05 with obese shorter and both means are within tolerance. Partially
    reproduced when the effect holds but a mean does not. The FDR-corrected p over the six ROIs is
    shown.
  depends_on:
  - clustering-four-groups
- id: fig4b-n400-latency-central
  statement: In subtraction, arithmetic N400 latency over central sensors is shorter in obese than in
    non-obese preteens, regardless of math skill level.
  source: Results, Amplitude and Latency, Subtraction, paragraph 2; Figure 4B
  quote: There were significant main effects of weight group in arithmetic N400 latency in right central
    ... and central ... The preteens with obesity showed shorter arithmetic N400 latency than their
    normal-weight peers in both ROIs
  statistics:
  - about: main effect of weight group, central ROI
    test: three-way ANOVA
    statistic: F(1,58) = 4.10, Cohen's d = -0.38
    p: 0.05
    corrected: FDR, as the Methods state; the printed p matches the uncorrected one
    n: 29 obese and 33 non-obese preteens
  criterion: As fig4b-n400-latency-right-central, in the central ROI. The means are printed as obese
    431.0 ms and non-obese 404.81 ms, the reverse of the sentence, of Figure 4's legend and of the
    negative Cohen's d. The direction is taken from those three, and the printed means are most
    simply read as swapped, so they are not given as expected values. Reproduced when, under one
    reading of window and latency, the weight effect has uncorrected p < 0.05 with obese shorter.
    Not reproduced when the effect is absent or has the opposite direction; an opposite and
    significant effect would match the printed means and is reported as such. The group means are
    shown beside both assignments of the printed ones.
  depends_on:
  - clustering-four-groups
- id: fig5a-n400-amplitude-left-parietal
  statement: In subtraction, weight group and math skill level interact in arithmetic N400 amplitude
    over left parietal sensors. Among low-skill preteens the N400 is smaller (less negative) in obese
    than in non-obese (-1.97 against -3.95 µV); among high-skill preteens the weight groups do not
    differ.
  source: Results, Amplitude and Latency, Subtraction, paragraph 3; Figure 5A
  quote: significant weight group by math skill interactions in arithmetic N400 amplitude in left
    parietal ... For both comparisons, post hoc tests revealed significant differences between weight
    groups only for participants with low math skill level ... The non-obese participants showed
    greater arithmetic N400 amplitude than preteens with obesity in both ROIs (Left parietal, obese,
    M = −1.97 μV; non-obese, M = −3.95 μV
  statistics:
  - about: weight group by math skill interaction, left parietal ROI
    test: three-way ANOVA
    statistic: F(1,58) = 4.65
    p: 0.03
    corrected: FDR, as the Methods state; the printed p matches the uncorrected one
    n: 62 preteens
  - about: obese against non-obese, low math skill
    test: Tukey's HSD post hoc
    statistic: mean difference = 1.98
    p: 0.03
    n: 14 obese and 17 non-obese preteens
  - about: obese against non-obese, high math skill
    test: Tukey's HSD post hoc
    statistic: mean difference = 0.75
    p: 0.4
    n: 15 obese and 16 non-obese preteens
  expected:
  - quantity: mean N400 amplitude, left parietal ROI, subtraction, obese low skill
    value: -1.97
    tolerance: 0.197
    unit: µV
  - quantity: mean N400 amplitude, left parietal ROI, subtraction, non-obese low skill
    value: -3.95
    tolerance: 0.395
    unit: µV
  criterion: The shared ERP method and the shared ANOVA on N400 mean amplitude in the left parietal ROI,
    under window readings W1 and W2 of the opening comment. The printed means differ by 1.98, the
    low-skill mean difference, so they are the low-skill groups' means. The Methods name Tukey's HSD
    for post hoc tests but not the family. Readings are (a) the two weight groups within each skill
    level, where Tukey's test equals an unadjusted comparison, and (b) all four groups. Reproduced
    when, under one reading, the interaction has uncorrected p < 0.05, the low-skill comparison has
    p < 0.05 with obese less negative, the high-skill comparison has p >= 0.05 and both means are
    within tolerance. Partially reproduced when the interaction and post hoc pattern hold but a mean
    does not, or when the low-skill difference holds without the interaction. The direction of the
    high-skill difference is not printed; the printed F fits only if it is opposite to the low-skill
    one, and the direction found is reported. FDR over the six ROIs is shown.
  depends_on:
  - clustering-four-groups
- id: fig5b-n400-amplitude-centroparietal
  statement: In subtraction, weight group and math skill level interact in arithmetic N400 amplitude
    over centro-parietal sensors. Among low-skill preteens the N400 is smaller (less negative) in
    obese than in non-obese (-1.66 against -4.19 µV); among high-skill preteens the weight groups do
    not differ.
  source: Results, Amplitude and Latency, Subtraction, paragraph 3; Figure 5B
  quote: and parieto-central ... For both comparisons, post hoc tests revealed significant differences
    between weight groups only for participants with low math skill level ... centro-parietal, obese,
    M = −1.66 μV; non-obese, M = −4.19 μV
  statistics:
  - about: weight group by math skill interaction, centro-parietal ROI
    test: three-way ANOVA
    statistic: F(1,58) = 4.71
    p: 0.03
    corrected: FDR, as the Methods state; the printed p matches the uncorrected one
    n: 62 preteens
  - about: obese against non-obese, low math skill
    test: Tukey's HSD post hoc
    statistic: mean difference = 2.53
    p: 0.04
    n: 14 obese and 17 non-obese preteens
  - about: obese against non-obese, high math skill
    test: Tukey's HSD post hoc
    statistic: mean difference = 1.20
    p: 0.33
    n: 15 obese and 16 non-obese preteens
  expected:
  - quantity: mean N400 amplitude, centro-parietal ROI, subtraction, obese low skill
    value: -1.66
    tolerance: 0.166
    unit: µV
  - quantity: mean N400 amplitude, centro-parietal ROI, subtraction, non-obese low skill
    value: -4.19
    tolerance: 0.419
    unit: µV
  criterion: As fig5a-n400-amplitude-left-parietal, in the centro-parietal ROI, with the same readings
    and the same rule for the outcome. The printed means differ by 2.53, the low-skill mean
    difference.
  depends_on:
  - clustering-four-groups
- id: source-low-skill-no-differences
  statement: Among preteens with low math skills, sLORETA source activity does not differ between obese
    and non-obese for any ERP component or condition.
  source: Results, Source Analyses of Event-Related Potentials, paragraph 1
  quote: source analyses showed no differences between obese and non-obese participants with low math
    skills in any ERP component or experimental condition
  criterion: A claim of absence, on the paper's test, the sLORETA analysis of source-p300-left-spl for
    the low-skill groups, for each component and condition. The Methods list P300 and N400 where the
    sources are computed and P150, P300 and N400 where they are tested; all three are run.
    Reproduced when no voxel reaches the permutation threshold of p < 0.05 in any of the six
    comparisons; not reproduced when any does. The settings the paper leaves open are those named in
    source-p300-left-spl, whose reading (a) with untransformed values is the primary one, as an
    assumption.
  depends_on:
  - clustering-four-groups
- id: source-p300-left-spl
  statement: Among preteens with high math skills, obese preteens show lower P300 source activity than
    non-obese preteens in the left superior parietal lobule (BA 5) during subtraction.
  source: Results, Source Analyses of Event-Related Potentials, paragraph 1; Figure 6
  quote: Source localization of the P300 component indicated a hypoactivation in left superior parietal
    lobule (BA 5) in obese compared to non-obese participants (tmax = −4.57, p = 0.05)
  statistics:
  - about: obese against non-obese, high math skill, subtraction, P300
    test: t-statistic for independent groups with 5,000 random permutations
    statistic: tmax = -4.57
    p: 0.05
    n: 15 obese and 16 non-obese preteens
  expected:
  - quantity: extreme voxel t, obese minus non-obese, high skill, P300, subtraction
    value: -4.57
    tolerance: 0.457
  criterion: sLORETA (version 20200414 in the paper) on each participant's subtraction ERP, 6239 voxels
    of 5 mm in MNI space, independent-groups t per voxel, 5000 permutations of the maximum statistic
    (Methods, Source Analyses). How the P300 window enters is not said. Readings are (a) the mean
    over the P300 window and (b) each time frame of the window tested, with the maximum taken over
    frames. Normalization and log transform of the sLORETA values are not said; untransformed and
    log-transformed values are both run. Reproduced when, under one reading, the extreme t is
    negative (obese lower), lies in the left superior parietal lobule or BA 5, is within tolerance,
    and has a corrected p that rounds to 0.05 or less, as the paper counts p = 0.05 as a finding.
    Partially reproduced when the place, sign and p hold but t is out of tolerance. The Methods
    promise MNI coordinates of the maximum; none are printed, so the place is judged by its label.
    Another inverse program is a deviation.
  depends_on:
  - clustering-four-groups
- id: fig7a-bmi-tm-correlation
  statement: Across all preteens, higher BMI goes with lower trail making (TM) scores (R = -0.42).
  source: Results, Correlation Analyses, paragraph 1; Figure 7A
  quote: a negative correlation was found between BMI and TM scores ( R = −0.42, p = 0.000) in preteens
    regardless of math skills level, preteens with greater BMI showed lower TM scores
  statistics:
  - test: Pearson correlation
    statistic: R = -0.42
    p: 0.0
  expected:
  - quantity: Pearson correlation of BMI and TM score, all preteens
    value: -0.42
    tolerance: 0.042
  criterion: Pearson correlation (Figure 7 legend) of BMI with the TM score over every participant who
    has both. The TM score is the mean of the four TM subscales, the composite whose group means the
    Results print (see table4-tm-weight). Reproduced when R is within tolerance and p < 0.05.
    Partially reproduced when R is negative with p < 0.05 but out of tolerance.
- id: fig7b-bmi-n400-correlation
  statement: Among preteens with low math skills, higher BMI goes with a smaller (less negative)
    arithmetic N400 amplitude over left parietal sensors (R = 0.38).
  source: Results, Correlation Analyses, paragraph 1; Figure 7B
  quote: In preteens with low math skills level, a positive correlation was observed between BMI and
    arithmetic N400 amplitude in left parietal ( R = 0.38, p = 0.03) ROI, suggesting a smaller
    arithmetic N400 amplitude as BMI increases
  statistics:
  - test: Pearson correlation
    statistic: R = 0.38
    p: 0.03
    n: preteens with low math skills
  expected:
  - quantity: Pearson correlation of BMI and left parietal N400 amplitude, low skill
    value: 0.38
    tolerance: 0.038
  criterion: Pearson correlation (Figure 7 legend) over the low-skill participants of BMI with the N400
    mean amplitude in the left parietal ROI in subtraction. The condition is not named in the
    sentence; the Methods (Correlations Analyses) correlate the ERP measures that differed
    significantly, which for this ROI is subtraction. The amplitude is that of
    fig5a-n400-amplitude-left-parietal, under its window readings. Reproduced when, under one
    reading, R is within tolerance and p < 0.05. Partially reproduced when R is positive with
    p < 0.05 but out of tolerance.
  depends_on:
  - clustering-four-groups
  - fig5a-n400-amplitude-left-parietal
- id: fig7c-tm-n400-correlation
  statement: Among preteens with low math skills, lower trail making (TM) scores go with a smaller (less
    negative) arithmetic N400 amplitude over left parietal sensors (R = -0.39).
  source: Results, Correlation Analyses, paragraph 1; Figure 7C
  quote: the TM scores negatively correlated with the arithmetic N400 amplitude in left parietal ROI ( R
    = −0.39, p = 0.03), that is, those participants with lower TM scores showed smaller N400 amplitude
  statistics:
  - test: Pearson correlation
    statistic: R = -0.39
    p: 0.03
    n: preteens with low math skills
  expected:
  - quantity: Pearson correlation of TM score and left parietal N400 amplitude, low skill
    value: -0.39
    tolerance: 0.039
  criterion: As fig7b-bmi-n400-correlation, with the TM score of fig7a-bmi-tm-correlation in place of
    BMI. The restriction to low-skill participants is from the legend of Figure 7. Reproduced when,
    under one reading, R is within tolerance and p < 0.05. Partially reproduced when R is negative
    with p < 0.05 but out of tolerance.
  depends_on:
  - clustering-four-groups
  - fig5a-n400-amplitude-left-parietal
E
python tools/claims_check.py claims/alatorre-cruz-2022.yaml paper/10.3389-fnhum.2022.760234.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/alatorre-cruz-2022.yaml'; t=open(p).read()
def r(a,b,n=1):
    global t
    assert t.count(a)==n,(a,t.count(a)); t=t.replace(a,b)
r("""  quote: Cluster analysis resulted in identification of four weight by math skill groups. (1) 14
    participants""","""  quote: >-
    Cluster analysis resulted in identification of four weight by math skill groups: (1) 14
    participants""")
r("""  quote: in the WRAT-4 test, where""","""  quote: >-
    in the WRAT-4 test, where""")
r("(Math skill level. low,","(Math skill level: low,")
r("    p: 0.0\n    p_relation: \"<\"\n","    p: 0.0\n",2)
r("    unit: problems correct\n","",4); r("    unit: scaled score\n","",2); r("    unit: standard score\n","",4)
r("Alatorre-Cruz, Downs, Hagood, Sorensen, Williams & Larson-Prior (2022)","Alatorre-Cruz et al. (2022)")
r("""# - N400 latency in the central ROI: the sentence, Figure 4's legend, the Discussion and the sign
#   of Cohen's d say shorter in obese; the printed means say longer (431.0 against 404.81 ms).
""","""# - N400 latency in the central ROI: the sentence, Figure 4's legend and the sign of Cohen's d say
#   shorter in obese; the printed means say longer (431.0 against 404.81 ms). The Discussion
#   (paragraph 5) says shorter, then speaks of a longer latency in obese over right regions.
""")
open(p,'w').write(t)
E
python tools/claims_check.py claims/alatorre-cruz-2022.yaml paper/10.3389-fnhum.2022.760234.txt
grep -nwi rather claims/alatorre-cruz-2022.yaml; grep -n '—' claims/alatorre-cruz-2022.yaml
python -c "
import yaml;c=yaml.safe_load(open('claims/alatorre-cruz-2022.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','criterion','expected')])"
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent**

`claims/alatorre-cruz-2022.yaml` is written with 28 claims, and the quote checker reports 0 problems. The other untracked names in `git status` (`.bashrc`, `.vscode`, `scripts` and similar) are not files I made. They look like sandbox placeholders and should not be committed.

**Text read**
- I read the full text as served by PubMed Central (PMC8960456), including the Methods, legends and Tables 1 to 4.
- The paper cites no supplement and links no analysis code.
- No PDF was supplied, so I did not see the figures. Every number in the file is printed in the text or a table.
- I did not look at the dataset or its archive page.

**Claims**

| Total | With quote | Inferred | With statistics | With expected values | With criterion |
|---|---|---|---|---|---|
| 28 | 27 | 1 (Table 4 null results) | 20 | 18 | 28 |

**Details the paper leaves open, and the readings named**
- **ERP windows:** either the printed ranges are the measurement windows (best supported), or they only bound a search on the collapsed average.
- **Peak latency:** found per sensor then averaged, or found on the region's average waveform.
- **FDR correction:** the set of tests corrected together is not defined. The printed ERP p-values are the uncorrected ones.
    - Positive ERP claims are judged on uncorrected p, with FDR shown beside.
    - ERP claims of no difference use FDR over the regions of one component, measure and effect, as an assumption.
- **K-means inputs:** raw or z-scored, with accuracy as a percentage or arcsine transformed.
- **Response times:** correct trials only, or all answered trials. For accuracy, a missing response counts as not correct, with answered trials only as a variant.
- **Post hoc family for Tukey's test:** within each skill level, or all four groups.
- **Accepted segment count:** before or after keeping correct trials only.
- **Mean CAS (arithmetic pre-test) scores:** over participants, or marginal means.
- **sLORETA:** window mean or each time frame, and untransformed or log-transformed values.
- **No reading possible:** ICA components and segments were rejected by eye, so any automatic substitute is an assumption.

**Missing or inconsistent in the paper**
- **Central N400 latency:** the printed means (obese 431.0 ms, non-obese 404.81 ms) contradict the sentence, the legend and Cohen's d. The claim follows those three and gives no expected values.
- **Source analysis:** the promised MNI coordinates are not printed. The result has p = 0.05 against a threshold of p < 0.05.
- **Table 3:** one accuracy value (1.86) is impossible under the arcsine transform.
- **Sex and accepted-segment tests:** the chi-squared values for sex, and the t for subtraction segments, do not match their printed p-values.
- **High-skill N400 difference:** its direction is not printed. The F values fit only if it is opposite to the low-skill one.
- **Missing psychometric data:** the degrees of freedom imply one participant without the trail making (TM) test and two without the WRAT-4. The paper does not say who.

## End of run

11 turns, 4 minutes, $1.32 at API prices, result: success.
