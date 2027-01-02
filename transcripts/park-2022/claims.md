# park-2022 · claims · run 53133544115

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -40; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py | head -80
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
[... 381 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n "^#" docs/protocol.md; awk '/^#+ .*[Rr]eader/{f=1} /^#+ .*([Aa]uthor|[Vv]erifier)/{if(f)f=0} f' docs/protocol.md | head -c 28000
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
402:### 3. Write the entry
536:### 4. Lock, check and run
556:### 5. Record the attempt
695:### 6. Hand over for verification
733:## Repeat attempts
799:## Local and remote datasets
822:## Verifier
826:### Round 1: without the author's conclusions
851:### Round 2: with the author's conclusions
[... 156 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper claims | head -60; wc paper/*.txt; cat schemas/claims.schema.json | head -c 15000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; head -c 34000 paper/10.1016-j.dcn.2022.101152.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +34001 paper/10.1016-j.dcn.2022.101152.txt; ls papers/datasets/park-2022.yaml && cat papers/datasets/park-2022.yaml; ls questions/park* claims/park* 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.dcn.2022.101152.txt",
 "limit": 150
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.dcn.2022.101152.txt",
 "offset": 151
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/park-2022.yaml; ls papers/datasets | head -3; grep -rl "ds004228" --include=*.yaml --include=*.json --include=*.md . | head
```

```
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.dcn.2022.101152
title: Early stressful experiences are associated with reduced neural responses to naturalistic emotional
  and social content in children
datasets:
- archive: openneuro
  id: ds004228
  relation: primary
abadchi-2020.yaml
abramson-2023.yaml
adams-2017.yaml
grep: ./.mcp.json: Permission denied
./papers/manifest.yaml
./papers/match/openneuro-ds004228.yaml
./papers/datasets/park-2022.yaml
./targets/openneuro.json
```

**Agent calls Bash**

```bash
cat papers/match/openneuro-ds004228.yaml; grep -n -B3 -A25 "dcn.2022.101152" papers/manifest.yaml | head -60; python3 - <<'E'
import json
d=json.load(open('targets/openneuro.json'))
def f(x):
    if isinstance(x,dict):
        if 'ds004228' in [v for v in x.values() if isinstance(v,str)]: print(json.dumps(x)[:3000]);return
        for v in x.values(): f(v)
    elif isinstance(x,list):
        for v in x: f(v)
f(d)
E
grep -ln "FLAME" claims/*.yaml | head -5
python3 -c "
from scipy.stats import t
for v,d in [(3.39,69),(2.0,69),(2.3,69),(3.73,68),(4.01,68),(.49,64),(1.81,62),(2.85,25),(2.09,62),(1.34,59),(1.48,22),(4.2,22),(3.49,22)]: print(v,d,t.sf(v,d),2*t.sf(v,d))"
```

```
Exit code 1
# Whether each paper OpenNeuro:ds004228 names is the paper behind its data (tools/paper_match.py, docs/pipeline.md step 1).
schema_version: 1
dataset:
  archive: openneuro
  id: ds004228
date: '2027-01-01'
papers:
- doi: 10.1016/j.dcn.2022.101152
  relation: metadata
  checks:
    text: true
    title_in_text: true
    names_this: true
    names_others: []
  verdict: primary
  by: checks
  reason: The paper names OpenNeuro:ds004228 and no other dataset.
6341-    pdf: false
6342-    supplements: 1
[... 37 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -sL -m 60 "https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9493069/fullTextXML" -o x.xml; ls -l x.xml; grep -o -i "<supplementary-material.\{0,300\}\|supplementa.\{0,80\}\|github.\{0,80\}\|osf\.io.\{0,40\}" x.xml | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
head -c 15000 claims/oosterwijk-2017.yaml; python3 - <<'E'
from math import *
def sf(t,v,n=200000,U=60):
    c=exp(lgamma((v+1)/2)-lgamma(v/2))/sqrt(v*pi)
    h=(U-t)/n
    return sum((1+((t+(i+.5)*h)**2)/v)**(-(v+1)/2) for i in range(n))*c*h
for v,d in [(3.39,69),(2.0,69),(2.3,69),(3.73,68),(4.01,68),(.49,64),(1.81,62),(2.85,25),(2.09,62),(1.34,59),(1.48,22),(4.2,22),(3.49,22)]: p=sf(v,d);print(v,d,round(p,5),round(2*p,5))
E
```

```
# Claims for Oosterwijk, Snoek, Rotteveel, Barrett & Scholte (2017), Social Cognitive and Affective
# Neuroscience, tested on OpenNeuro ds002547 (SharedStates).
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-31, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC5490677, JATS flattened to text), with Methods
# and legends, and its supplement (nsx037_supp.docx), text, tables and figure images. No PDF was supplied,
# and the images of the main figures were not. The numbers of Figure 3 are read from Supplementary Figure
# 5, whose upper row shows the same precision matrices, and from the notebook that drew Figure 3 (its cells
# are headed "Figure 3 (main text)"). Figures 1, 2, 4 and 5 were read through their legends and the text.
# Quotes marked in `source` as Supplementary come from the docx; to check them, extract its text and give
# it to tools/claims_check.py as a second text.
#
# Code read: github.com/lukassnoek/SharedStates at 8be60c7c (the analysis scripts, the notebooks with
# their printed outputs, the voxel tables, the Presentation scripts) and github.com/lukassnoek/skbold,
# branch SharedStates, at 8f791d72 (feature selection, voting, conversion of FEAT output), which the
# README names for the main analyses. SharedStates also holds a draft of the article and an excerpt of its
# Methods (two PDFs); they settle none of the details left open below. It holds no FEAT design file, no
# preprocessing script
# and no code for Supplementary Figure 2 (its notebook says that was an old MATLAB pipeline). The
[... 177 more lines not kept]
```

**Agent**

The one-sided/two-sided check is informative: the amygdala baseline p-values only match one-sided tests, while the regressions match two-sided ones. Writing the file now.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'PY'
import yaml
HEAD = '''# Claims for Park et al. (2022), Developmental Cognitive Neuroscience, "Early stressful experiences are
# associated with reduced neural responses to naturalistic emotional and social content in children",
# whose data are in OpenNeuro ds004228.
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-01, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC9493069, JATS flattened to text), in full, with
# Methods, Table 1 and all legends. It cites no supplement, and its JATS lists none. No PDF or figure
# image was supplied, so what only the images show (the component correlations of Figure 2, the event
# times of Figure 3, the maps of Figures 4 to 6) is not recorded here.
# Code: the paper links none, so no detail could be settled from code.
# The contents of the dataset's files were not looked at. The registry's index entry for the dataset
# (targets/openneuro.json) was displayed while looking up its title. It lists file names and sizes, the
# number of subjects (70) and the task name. No claim or criterion uses it.
#
# DATA THE PAPER USED. 70 typically developing children aged 4 to 11 (82 scanned, 12 excluded), pooled
# from two studies, called "dataset" in the models. The 40 children of the ASD study's typically
# developing group saw the movie without audio. One T1w scan (1 mm) and one BOLD run (Siemens Prisma 3T,
# TR 2 s, 2 mm, 75 slices, multiband 3, 150 volumes, 5 dummy scans) during Pixar's 5-minute film "Piper".
# - Age, gender, race, ethnicity; parental education in years (n = 70) and family income (n = 63).
# - Stressful life events, the sum of 12 stress ratings of 0 to 4 (n = 68).
# - PARCHISY ratings (1 to 7) of parent behavior in a 15-minute parent-child interaction, in a sub-sample
#   of 30. Positive parenting is the mean of positive affect and positive content; negative parenting is
#   the mean of negative affect and negative content.
# - Events of the movie in three categories (positive affect, negative affect, parent-child interaction),
#   the 1 s bins labelled by at least three of five annotators. Their times are shown only in Figure 3.
#
# SHARED IMAGING METHOD (criteria say "the shared imaging method").
# 1. Preprocessing (Methods, Preprocessing). Simultaneous realignment and slice timing correction (Nipy);
#    outlier volumes from ART (over 1 mm of composite displacement between volumes, or over 3 SD from the
#    mean global signal); regression, inside a BET mask (threshold 0.4), of 6 realignment parameters and
#    their first derivatives, one regressor per outlier volume, composite motion, linear and quadratic
#    trends, and five aCompCor components from FreeSurfer masks of CSF and white matter; 100 s high-pass
#    filter; 6 mm FWHM smoothing; normalization through bbregister and ANTs to the OASIS-30 Atropos
#    template in MNI152 2 mm space.
# 2. Subject level (Methods, Whole-brain analyses). Three separate models, one for each event type, each
#    with that one event regressor and its temporal derivative, convolved with FSL's double-gamma response
#    and fitted with fsl_glm. fsl_glm does not prewhiten.
# 3. Group level (same section). FLAME 1, in voxels covered in every subject. Full sample models of gender,
#    age, SES and stressful life events each have as covariates those of age, gender, number of outlier
#    volumes and dataset that are not the effect tested. The group average has outlier volumes and dataset
#    only. Parenting models (n = 30) have age, gender and number of outlier volumes. Positive and
#    negative associations are both tested.
# 4. Inference (same section). FSL cluster, z = 3.1, 26 neighbors, FWE-corrected cluster p < .05.
#
# SHARED ROI METHOD (Methods, Region-of-interest analyses). Bilateral amygdala of the Harvard-Oxford
# subcortical atlas; one value per child and event type from the subject-level maps. Regressions on one
# measure use the covariates of step 3. The printed degrees of freedom confirm this (70 - 6 = 64 for SES,
# 68 - 6 = 62 for stressful life events, 30 - 5 = 25 for parenting).
#
# DETAILS THE PAPER LEAVES OPEN, with the readings its text allows.
# - (O1) aCompCor. "Five principal components were also derived from segmentations of both" CSF and white
#   matter. Readings (a) five from each tissue; (b) five in all.
# - (O2) Confound regression and high-pass filter. Readings (a) one after the other in the order the
#   Methods give them (confounds, filter, smoothing, normalization); (b) the confounds filtered like the
#   data, so that the filter does not bring back removed variance.
# - (O3) Filtering of the event regressor at the subject level is not stated. Readings (a) convolved
#   regressor used as it is; (b) given the same 100 s high-pass filter as the data.
# - (O4) Movie onset. The start of the scan triggered the movie, and there were 5 dummy scans. Readings
#   (a) movie time 0 is the first of the 150 volumes, which fits 150 volumes of 2 s for a 5-minute movie;
#   (b) the movie began with the dummy scans, 10 s before the first of the 150 volumes.
# - (O5) SES. It is the mean of Z-scored income and Z-scored parental education, with education alone when
#   income is missing. The sample for the Z-scores is not stated for analyses of the sub-sample. Readings
#   (a) the 70 children; (b) the 30 of the sub-sample. In the full sample only (a) applies.
# - (O6) Stressful life events were scored for 68 children, but the whole-brain model is said to have
#   n = 70. Readings (a) the 68 with a score, as in the ROI tests; (b) all 70, the two missing scores set
#   to the mean.
# - (O7) ROI value. Figures 5 and 6 plot "extracted Z-statistic values", while the Results speak of
#   "parameter estimates" that were extracted. Neither is said of the amygdala. Readings (a) mean
#   Z-statistic in the ROI; (b) mean parameter estimate in the ROI.
# - (O8) Probability threshold of the amygdala mask. Not stated. Readings are the thresholds at which FSL
#   ships the atlas as labels, (a) 25%; (b) 50%; (c) 0%.
# - (O9) Atlas that gives the group average maps their region names. Not stated; see group-average claims.
# - (O10) Comparison of amygdala activity between event types. The test is not named, and its printed df is
#   68, where a paired t-test on 70 children has 69. Readings (a) paired t-test, df 69; (b) the
#   intercept of a regression of the within-child difference on one centered covariate, df 68, the
#   covariate being the number of outlier volumes ("All analyses controlled for the number of outlier
#   volumes") or dataset ("we controlled for dataset in all analyses").
# Standard choices that should not change an outcome, and are not the paper's. Covariates centered, so that
# the group average is that of the mean child; the event regressor built at 1 s or finer and sampled at the
# volume times; smoothness for the cluster test from the model residuals; quartiles by R's default method.
#
# HOW READINGS DECIDE (docs/protocol.md, Reader, step 3). O1 to O10 are open details of method. Each is
# run, and the outcome is the one they all give; where they differ, the author adopts the reading the
# paper best supports, as an assumption, and shows the others. Readings may be varied one at a time from
# the set of (a) readings. Claims of absence are judged on the paper's test alone, with the (a) readings,
# and the others shown.
#
# SIDEDNESS. The printed p-values of the amygdala against baseline are one-sided (t(69) = -2.00 is
# p = .025 one-sided and .049 two-sided; printed .02). Those of the amygdala regressions are two-sided
# (t(25) = -2.85 gives .009). Computed here from the printed t and df; the paper does not state it.
#
# The abstract and Discussion say that stressful life events "were associated with less activation of the
# amygdala during positive emotional events". The Results give p = .076 and call it marginal. The claim
# follows the Results. The Results give no amygdala test of positive parenting during positive affect
# events, so there is no claim on it.
#
# Words such as reproduced and partially reproduced, and rules said to be the registry's, are not the paper's.
# Tolerances are 10% of the printed value unless a criterion gives another and its reason.
'''
C=[]
def c(id,st,src,q,crit,stats=None,exp=None,dep=None):
    d=dict(id=id,statement=st,source=src,quote=q)
    if stats: d['statistics']=stats
    if dep: d['depends_on']=dep
    if exp: d['expected']=exp
    d['criterion']=crit
    C.append(d)
def s(test=None,statistic=None,p=None,rel=None,n=None,about=None,corr=None):
    d={}
    for k,v in (('about',about),('test',test),('statistic',statistic),('p',p),('p_relation',rel),('corrected',corr),('n',n)):
        if v is not None: d[k]=v
    return d
def e(q,v,tol=None,unit=None):
    d=dict(quantity=q,value=v,tolerance=round(abs(v)*.1,4) if tol is None else tol)
    if unit: d['unit']=unit
    return d
GRF='FLAME 1 GLM, cluster inference (Gaussian random field) at z = 3.1'
FWE='FWE, clusterwise'
P5=' Reproduced when '

# ---- sample and measures
c('sample-demographics','The final sample has 70 children with a mean age of 8.36 years (SD 1.74), 48 of them male; the parenting sub-sample has 30 with a mean age of 7.58 years (SD 1.78), 16 of them male.',
 'Methods, Participants, paragraph 2; Table 1',
 'In the final sample, children were between the ages of 4 and 11 ( M = 8.36, SD = 1.74, range = 4.27–11.85) ... In the sub-sample that participated in the parent-child interaction task ( n = 30), children were between the ages of 4 and 10 ( M = 7.58, SD = 1.78, range = 4.27–10.93)',
 'Counts, means and sample standard deviations over the children of each sample (Table 1). Reproduced when all values are within tolerance; partially reproduced when those of one sample are. Counts have tolerance 0, as they should be exact for the same children. The age ranges (4.27 to 11.85 and 4.27 to 10.93) and the race and ethnicity counts of Table 1 are reported beside them.',
 exp=[e('children, full sample',70,0),e('mean age, full sample',8.36,unit='years'),e('SD of age, full sample',1.74,unit='years'),e('male children, full sample',48,0),
      e('children, parenting sub-sample',30,0),e('mean age, parenting sub-sample',7.58,unit='years'),e('SD of age, parenting sub-sample',1.78,unit='years'),e('male children, parenting sub-sample',16,0)])
c('ses-stress-descriptives','Parental education has a median of 16 years (SD 2.53, n = 70), annual family income a median of $125 K (SD $71 K, n = 63), and the stressful life events score a median of 1.5 (SD 3.93, n = 68).',
 'Methods, Socioeconomic status, paragraph 1, and Stressful life events, paragraph 1; Table 1',
 'Average parental education ranged from 10 to 20 years ( Mdn = 16, SD = 2.53, n = 70) ... Annual family income was estimated as the median value of the selected income bracket ( Mdn = $125 K, SD = $71 K, n = 63) ... A stressful life events score was calculated by summing all stress ratings, and ranged from 0 to 19 ( Mdn = 1.5, SD = 3.93, n = 68)',
 'As the Methods define the measures. Education is the mean over both parents where both are reported, income the middle of the chosen bracket, and stressful life events the sum of the stress ratings. The value given to the open bracket ($200,000 and greater) is not stated; it affects only the income SD, which is then reported with the values the dataset gives, or named as not testable if only brackets are given. Reproduced when all values are within tolerance; partially reproduced when those of one or two of the three measures are. Table 1 also gives the sub-sample (education median 15, SD 2.64, n = 30; income median $62.5 K, SD $76.4 K, n = 26), reported beside them.',
 exp=[e('median parental education',16,unit='years'),e('SD of parental education',2.53,unit='years'),e('median family income',125,unit='thousand US dollars'),e('SD of family income',71,unit='thousand US dollars'),e('median stressful life events score',1.5),e('SD of stressful life events score',3.93)])
c('parenting-composites','The positive parenting composite averages 4.58 (SD 0.88, range 2.67 to 6.11) and the negative parenting composite 1.44 (SD 0.49, range 1.00 to 2.92) on a 7-point scale.',
 'Methods, Coding scheme for parent behaviors, paragraph 1; Figure 2, histograms',
 'We created a positive parenting composite that averaged the two positive behaviors in the PARCHISY coding scheme ( M = 4.58, SD = 0.88, range = 2.67–6.11; Fig. 2 ) ... We also created a negative parenting composite ( M = 1.44, SD = 0.49, range = 1.00–2.92)',
 'Each composite is the mean of its two behaviors, averaged over the usable tasks (at least two of three) and over coding pairs, as the Methods say. Mean, sample SD, minimum and maximum over the 30 parents. Reproduced when all values are within tolerance; partially reproduced when those of one composite are.',
 exp=[e('mean positive parenting',4.58),e('SD positive parenting',.88),e('minimum positive parenting',2.67),e('maximum positive parenting',6.11),e('mean negative parenting',1.44),e('SD negative parenting',.49),e('minimum negative parenting',1.0),e('maximum negative parenting',2.92)])
c('interrater-reliability',"The six coding pairs agree closely on parent behavior (Cronbach's alpha 0.90 for positive content, 0.95 for positive affect, 0.93 for negative content, 0.97 for negative affect).",
 'Methods, Coding scheme for parent behaviors, paragraph 2',
 'Nine videos (30% of the sample) were coded by all pairs to assess interrater reliability using Cronbach’s alpha ( ltm package in R): parent positive content, α = 0.90; parent positive affect, α = 0.95; parent negative content, α = 0.93; parent negative affect, α = 0.97',
 "Cronbach's alpha with the six coding pairs as items, on the nine videos coded by all pairs. It needs the ratings of each pair. Whether a case is a video or a task within a video is not stated. Readings (a) nine videos, ratings averaged over tasks; (b) each task of each video. Reproduced when, under one reading, all four values are within tolerance; partially reproduced when two or three are.",
 exp=[e('alpha, positive content',.90),e('alpha, positive affect',.95),e('alpha, negative content',.93),e('alpha, negative affect',.97)])
c('parenting-unrelated-to-demographics',"Neither positive nor negative parenting behaviors are significantly related to the child's age, gender or race.",
 'Methods, Coding scheme for parent behaviors, paragraph 2',
 'Positive parenting behaviors were not significantly related to the child’s age ( r s (28) = −0.30, p = .11), gender ( t (28) = −1.16, p = .26), or race ( F (3, 26) = 0.78, p = .546). Negative parenting behaviors also were not significantly related to the child’s age ( r s (28) = 0.12, p = .52), gender ( t (28) = −0.60, p = .55), or race ( F (3, 26) = 1.07, p = .39)',
 'A claim of absence, judged on the tests printed there, in the 30 children. Spearman correlation with age, two-sample t-test between genders with pooled variance (df 28), and one-way ANOVA over race, at p < .05. Table 1 lists five race categories in the sub-sample, but F(3, 26) has four groups of 30 children. Which were merged is not stated; readings (a) Other with Multiracial; (b) Other with Asian. Reproduced when none of the six tests is significant, not reproduced when any is. All six statistics are reported.',
 [s('Spearman correlation','r_s(28) = -0.30',.11,n='30 parent-child dyads',about='positive parenting and age'),s('t-test','t(28) = -1.16',.26,n='30 parent-child dyads',about='positive parenting and gender'),s('F test','F(3, 26) = 0.78',.546,n='30 parent-child dyads',about='positive parenting and race'),
  s('Spearman correlation','r_s(28) = 0.12',.52,n='30 parent-child dyads',about='negative parenting and age'),s('t-test','t(28) = -0.60',.55,n='30 parent-child dyads',about='negative parenting and gender'),s('F test','F(3, 26) = 1.07',.39,n='30 parent-child dyads',about='negative parenting and race')])
FDR=' Figure 2 marks correlations significant after Benjamini-Hochberg correction over its matrix; the text prints no corrected p. The corrected result over the correlations of Figure 2 (four behaviors, SES, stressful life events) is reported beside it.'
c('fig2-positive-negative-parenting','Parents who show more positive parenting behaviors show fewer negative ones.','Methods, Coding scheme for parent behaviors, paragraph 3; Figure 2',
 'Higher frequency of positive parenting behaviors was significantly associated with lower frequency of negative parenting behaviors ( r s (28) = −0.49, p = .006)',
 'Spearman correlation of the two composites over 30 dyads (Methods, same paragraph). Reproduced when r is within tolerance and p < .05; partially reproduced when r is negative with p < .05 but outside tolerance.'+FDR,
 [s('Spearman correlation','r_s(28) = -0.49',.006,n='30 parent-child dyads')],[e('Spearman r',-.49)])
c('fig2-ses-parenting','Higher SES goes with more positive and fewer negative parenting behaviors.','Methods, Coding scheme for parent behaviors, paragraph 3; Figure 2',
 'Higher SES was associated with higher frequency of positive parenting behaviors ( r s (28) = 0.49, p = .006), and lower frequency of negative parenting behaviors ( r s (28) = −0.54, p = .002)',
 'Spearman correlations of SES (Methods, Socioeconomic status; O5) with each composite over 30 dyads. Reproduced when both are within tolerance with p < .05; partially reproduced when both have the printed sign with p < .05 but one or both are outside tolerance, or when only one is within tolerance with p < .05.'+FDR,
 [s('Spearman correlation','r_s(28) = 0.49',.006,n='30 parent-child dyads',about='SES and positive parenting'),s('Spearman correlation','r_s(28) = -0.54',.002,n='30 parent-child dyads',about='SES and negative parenting')],[e('Spearman r, SES and positive parenting',.49),e('Spearman r, SES and negative parenting',-.54)])
c('fig2-stress-parenting','Stressful life events are not significantly related to positive parenting behaviors and are marginally related to more negative ones.','Methods, Coding scheme for parent behaviors, paragraph 3; Figure 2',
 'Exposure to stressful life events was not significantly related to positive parenting behaviors ( r s (28) = −0.13, p = .49), and was marginally related to greater frequency of negative parenting behaviors ( r s (28) = 0.34, p = .07)',
 'Spearman correlations over 30 dyads. "Marginally" is read as .05 <= p < .10, which fits every result the paper calls marginal (p = .051, .07, .076 and .08). Reproduced when the correlation with positive parenting has p >= .05 and that with negative parenting is positive with p in that range; partially reproduced when one of the two parts holds.',
 [s('Spearman correlation','r_s(28) = -0.13',.49,n='30 parent-child dyads',about='stressful life events and positive parenting'),s('Spearman correlation','r_s(28) = 0.34',.07,n='30 parent-child dyads',about='stressful life events and negative parenting')])
# ---- motion, events
c('motion-summary','Head motion during the movie is low, with a mean displacement of 0.20 mm (range 0.05 to 0.72) and 3.10% outlier volumes on average, and no child exceeds 1 mm of mean displacement or 20% outlier volumes.',
 'Methods, Summary of motion considerations',
 'participants had an average head displacement of 0.20 mm (range = 0.05–0.72 mm, SD = 0.14 mm, significantly non-normally distributed, W = 0.80, p < .001), and an average of 3.10% outlier volumes, as defined by ART ( SD = 4.09%, significantly non-normally distributed, W = 0.73, p < .001 ... Thus, no participants exceeded our motion threshold of 1 mm average head displacement (3 translations, 3 rotations), or > 20% outlier volumes',
 "Per child, the mean over volumes of ART's composite displacement between volumes and the percentage of volumes ART flags (Methods, Preprocessing and this section). W is read as the Shapiro-Wilk statistic, which the paper does not name. Reproduced when the four expected values are within tolerance and no child exceeds either limit; partially reproduced when no child exceeds either limit but a value is outside tolerance.",
 [s('normality test (W)','W = 0.80',.001,'<','70 children','distribution of mean head displacement'),s('normality test (W)','W = 0.73',.001,'<','70 children','distribution of percent outlier volumes')],
 [e('mean head displacement',.20,unit='mm'),e('SD of head displacement',.14,unit='mm'),e('mean outlier volumes',3.10,unit='%'),e('SD of outlier volumes',4.09,unit='%')])
c('motion-age-ses','Children with more outlier volumes tend to be younger and of lower SES, both marginally.','Methods, Summary of motion considerations',
 'Higher percent outlier volumes was marginally correlated with younger age ( r s (68) = −0.23, p = .051) and lower SES ( r s (68) = −0.21, p = .08)',
 'Spearman correlations of percent outlier volumes (ART, as in motion-summary) with age and with SES, 70 children. "Marginally" is read as .05 <= p < .10 (see fig2-stress-parenting). Reproduced when both are negative with p < .10; partially reproduced when one is. A p below .05 is stronger than printed and is noted.',
 [s('Spearman correlation','r_s(68) = -0.23',.051,n='70 children',about='percent outlier volumes and age'),s('Spearman correlation','r_s(68) = -0.21',.08,n='70 children',about='percent outlier volumes and SES')])
c('fig3-event-regressors','The movie has 10 positive affect events (47 s in all), 5 negative affect events (42 s) and 7 parent-child interaction events (91 s). Positive and negative events never overlap; the interaction events share 13 time points with positive and 8 with negative events.',
 'Methods, Regressor definition, paragraph 2; Figure 3',
 'In total, there were 10 positive affect events, summing to 47 s, 5 negative affect events, summing to 42 s, and 7 parent-child interaction events, summing to 91 s. The positive affect events had no overlap with negative affect events ... The parent-child interaction events overlapped with 13 positive affect time points, and with 8 negative affect time points',
 'Count the events of each type, sum their durations and count the 1 s bins shared between types. A "time point" is read as the 1 s bin to which the Methods round event times. Tolerance is 0 for every number, as these are exact counts of one fixed set of events. Reproduced when all match; partially reproduced when the three numbers of events and the three durations match but an overlap does not. If only the individual annotations are available, the events are built by the rule of at least three of five annotators.',
 exp=[e('positive affect events',10,0),e('duration of positive affect events',47,0,'s'),e('negative affect events',5,0),e('duration of negative affect events',42,0,'s'),e('parent-child interaction events',7,0),e('duration of parent-child interaction events',91,0,'s'),e('time points shared by positive and negative affect events',0,0),e('time points shared by interaction and positive affect events',13,0),e('time points shared by interaction and negative affect events',8,0)])
# ---- group average
ATL=(' The paper names no atlas for its region names (O9). Readings (a) the Harvard-Oxford cortical atlas, the family its amygdala ROI comes from; (b) another published atlas with these labels. '
     'A region is present when at least one significant voxel of the positive map lies in its label, in either hemisphere, a rule of the registry; the number of voxels in each is reported, so that an unspecific map can be recognized. Reproduced when every named region is present, partially reproduced when at least half are, not reproduced otherwise. In the Harvard-Oxford atlas the names map to ')
def ga(id,st,src,q,mp): c(id,st,src,q,'The shared imaging method, group average model (covariates outlier volumes and dataset, n = 70), positive direction (Figure 4 legend).'+ATL+mp,
   [s(GRF,None,.05,'<','70 children',None,FWE)],dep=['fig3-event-regressors'])
ga('fig4a-positive-affect-average','Positive affect events activate default mode regions (precuneus, angular gyrus or TPJ, middle temporal gyrus, medial prefrontal cortex) as well as orbitofrontal, lateral prefrontal and somatomotor cortex.',
 'Results, Group average results; Figure 4A',
 'The positive affect events of the movie were associated with activity in regions of the default mode network, including precuneus, angular gyrus or temporoparietal junction (TPJ), middle temporal gyrus, and medial prefrontal cortex, as well as regions in orbitofrontal cortex (OFC), lateral prefrontal cortex, and somatomotor cortex ( Fig. 4 A)',
 'precuneous cortex; angular gyrus or posterior supramarginal gyrus; any part of the middle temporal gyrus; frontal medial cortex or paracingulate gyrus; frontal orbital cortex; middle or inferior frontal gyrus; precentral or postcentral gyrus. This mapping is an assumption.')
ga('fig4b-negative-affect-average','Negative affect events activate precuneus, angular gyrus or TPJ, medial prefrontal cortex, middle temporal gyrus and lingual gyrus.',
 'Results, Group average results; Figure 4B',
 'The negative affect events also showed overlap with the default mode network, in precuneus, angular gyrus/TPJ, and medial prefrontal cortex, as well as middle temporal gyrus and lingual gyrus ( Fig. 4 B)',
 'precuneous cortex; angular gyrus or posterior supramarginal gyrus; frontal medial cortex or paracingulate gyrus; any part of the middle temporal gyrus; lingual gyrus. This mapping is an assumption.')
ga('fig4c-interaction-average','Parent-child interaction events activate the superior temporal sulcus, middle temporal gyrus, temporal poles, postcentral gyrus, lateral occipital cortex and fusiform face area.',
 'Results, Group average results; Figure 4C',
 'the parent-child interaction events were associated with activity in the superior temporal sulcus (STS), middle temporal gyrus, temporal poles, postcentral gyrus, lateral occipital cortex, and fusiform face area ( Fig. 4 C)',
 'superior temporal gyrus, either part, for the sulcus, which has no label of its own; any part of the middle temporal gyrus; temporal pole; postcentral gyrus; lateral occipital cortex, either part; temporal occipital fusiform cortex or occipital fusiform gyrus for the fusiform face area, which the paper does not localize. This mapping is an assumption.')
# ---- whole brain
c('no-age-gender-stress-effects','No brain region shows a significant relationship with age, gender or stressful life events during positive affect, negative affect or parent-child interaction events.',
 'Results, Associations with demographics and stressful life events',
 'No significant relationships with age, gender, or stressful life events were found for positive affect, negative affect, or parent-child interaction events',
 'A claim of absence, judged on the shared imaging method. Models of age, gender and stressful life events (O6), for the three event types, in both directions. Reproduced when none of the 18 maps has a significant cluster, not reproduced when any has. Every cluster found is listed with its peak, maximum z and volume.',
 dep=['fig3-event-regressors'])
LOC=' The location holds when the cluster contains the printed peak voxel or its own peak is within 6 mm of it, the smoothing kernel of the Methods; this rule is the registry\'s, as the paper gives no region mask.'
c('fig5-ses-medial-ofc','Higher SES is related to greater activity in medial orbitofrontal cortex during parent-child interaction events.',
 'Results, Associations with demographics and stressful life events; Figure 5',
 'During parent-child interaction events in the movie, higher socioeconomic status (SES) was related to greater activity in medial orbitofrontal cortex (OFC), controlling for age, gender, number of outlier volumes, and dataset',
 'The shared imaging method, SES model (O5), parent-child interaction events, positive direction, n = 70. Reproduced when there is a significant cluster at the printed location, peak MNI -4, 32, -22.'+LOC+' Partially reproduced when a significant cluster is elsewhere in medial orbitofrontal cortex (Harvard-Oxford frontal medial or subcallosal cortex, or the medial part of frontal orbital cortex).',
 [s(GRF,'maximum z = 4.23',.05,'<','70 children',None,FWE)],dep=['fig3-event-regressors'])
c('ses-no-other-effects','SES is not related to reduced activity in any region, nor to activity during positive or negative affect events.',
 'Results, Associations with demographics and stressful life events',
 'Higher SES was not related to reduced activity in any brain regions, nor were there any significant relationships during positive affect or negative affect events',
 'A claim of absence, judged on the shared imaging method, SES model (O5). Negative direction for the three event types and positive direction for positive and negative affect events. Reproduced when none of these five maps has a significant cluster, not reproduced when any has. Clusters found are listed.',
 dep=['fig3-event-regressors'])
def np_(id,region,name,fig,q,peak,z,part):
  c(id,f'More negative parenting behaviors are related to less activation of the {name} during positive affect events.',
  f'Results, Associations with parenting measures, paragraph 1; Figure {fig}',q,
  f'The shared imaging method, negative parenting model (n = 30), positive affect events, negative direction. Reproduced when there is a significant cluster at the printed location, peak MNI {peak}.'+LOC+part,
  [s(GRF,f'maximum z = {z}',.05,'<','30 children',None,FWE)],dep=['fig3-event-regressors'])
np_('fig6a-negative-parenting-vta','VTA','ventral tegmental area (VTA)','6A','greater occurrence of negative parenting behaviors during the parent-child interaction task was related to reduced activation during positive affect events in the movie in the VTA ( Fig. 6 A; peak voxel coordinates (MNI): 12, − 6, − 14, maximum z -statistic = 5.32, cluster volume = 190 voxels)','12, -6, -14',5.32,
 ' The paper defines no VTA mask, so the location is that of its cluster. Whether the cluster reaches the VTA of a published atlas is reported and does not decide.')
np_('fig6b-negative-parenting-cerebellum','cerebellum','left cerebellum','6B','greater occurrence of negative parenting behaviors during the parent-child interaction task was related to reduced activation during positive affect events in the movie in the VTA ... and left cerebellum ( Fig. 6 B; peak voxel coordinates (MNI): − 34, − 44, − 42, maximum z -statistic = 4.25, cluster volume = 183 voxels)','-34, -44, -42',4.25,
 ' Partially reproduced when a significant cluster is elsewhere in the left cerebellum.')
c('whole-brain-cluster-values','The three significant clusters have maximum z values of 4.23 (medial OFC), 5.32 (VTA) and 4.25 (left cerebellum), and volumes of 316, 190 and 183 voxels.',
 'Results, Associations with demographics and stressful life events, and Associations with parenting measures, paragraph 1; Figures 5 and 6',
 'peak voxel coordinates (MNI): − 4, 32, − 22, maximum z -statistic = 4.23, cluster volume = 316 voxels ... peak voxel coordinates (MNI): 12, − 6, − 14, maximum z -statistic = 5.32, cluster volume = 190 voxels ... peak voxel coordinates (MNI): − 34, − 44, − 42, maximum z -statistic = 4.25, cluster volume = 183 voxels',
 'The maximum z and the volume in 2 mm voxels of the clusters found for fig5-ses-medial-ofc, fig6a-negative-parenting-vta and fig6b-negative-parenting-cerebellum. Reproduced when all six values are within tolerance; partially reproduced when the three maximum z values are, or when both values of at least one cluster are. The distance of each peak from the printed one is reported.',
 exp=[e('maximum z, medial OFC cluster',4.23),e('volume, medial OFC cluster',316,unit='voxels'),e('maximum z, VTA cluster',5.32),e('volume, VTA cluster',190,unit='voxels'),e('maximum z, left cerebellum cluster',4.25),e('volume, left cerebellum cluster',183,unit='voxels')],
 dep=['fig5-ses-medial-ofc','fig6a-negative-parenting-vta','fig6b-negative-parenting-cerebellum'])
c('negative-parenting-no-other-events','Negative parenting behaviors are not related to activity during negative affect or parent-child interaction events.',
 'Results, Associations with parenting measures, paragraph 1','Negative parenting behaviors were not related to activity during negative affect events or parent-child interaction events',
 'A claim of absence, judged on the shared imaging method, negative parenting model (n = 30), both directions. Reproduced when none of the four maps has a significant cluster, not reproduced when any has. Clusters found are listed.',dep=['fig3-event-regressors'])
c('positive-parenting-no-effects','Positive parenting behaviors are not related to activity during any type of movie event.',
 'Results, Associations with parenting measures, paragraph 1','We also found no significant effects of positive parenting behaviors on activity during any of the movie events',
 'A claim of absence, judged on the shared imaging method, positive parenting model (n = 30), three event types, both directions. Reproduced when none of the six maps has a significant cluster, not reproduced when any has. Clusters found are listed.',dep=['fig3-event-regressors'])
c('vta-cerebellum-robust-to-outliers','The association of negative parenting with lower VTA and cerebellum activity during positive affect events holds without the three parents whose negative parenting scores are outliers.',
 'Results, Associations with parenting measures, paragraph 2',
 'we tested for robustness to removing these three data points, and found that negative parenting behaviors was still significantly related to reduced activation during positive affect events in the VTA ( t (22) = −4.20, p < .001) and cerebellum ( t (22) = −3.49, p = .002), controlling for age, gender, and number of outlier volumes',
 'Outliers are parents more than 1.5 times the interquartile range above the third quartile of negative parenting, three by the paper (same paragraph). In the other 27, a linear regression of the mean value in each significant cluster of the full model on negative parenting, age, gender and number of outlier volumes (df 22), two-sided. The value extracted is open (O7). If a cluster is not found here, voxels within 6 mm of its printed peak are used, which is an assumption and is marked. Reproduced when both coefficients are negative with p < .05; partially reproduced when one is. The paper notes that significance is inflated, as the regions were selected on the same effect.',
 [s('linear regression, t-test of the coefficient','t(22) = -4.20',.001,'<','27 children','VTA'),s('linear regression, t-test of the coefficient','t(22) = -3.49',.002,None,'27 children','cerebellum')],
 dep=['fig6a-negative-parenting-vta','fig6b-negative-parenting-cerebellum'])
# ---- amygdala
ROI='The shared ROI method (O7, O8). '
D=['fig3-event-regressors']
S3='Results, Amygdala region-of-interest analyses, paragraph '
c('fig7a-amygdala-above-baseline-positive','The amygdala is activated above baseline during positive affect events.',S3+'1; Figure 7A',
 'The amygdala was significantly activated above baseline only during the positive affect events ( Fig. 7 A; t (69) = 3.39, p < .001)',
 ROI+'One-sample t-test against zero over 70 children (df 69), one-sided, as the printed p implies. Reproduced when the mean is above zero with p < .05. The two-sided p is shown as a variant. That it is the only event type above baseline is settled with fig7a-amygdala-below-baseline.',
 [s('one-sample t-test against baseline','t(69) = 3.39',.001,'<','70 children')],dep=D)
c('fig7a-amygdala-below-baseline','The amygdala is activated below baseline during negative affect events and parent-child interaction events.',S3+'1; Figure 7A',
 'was significantly activated below baseline during the negative affect events ( t (69) = −2.00, p = .02) and parent-child interaction events ( t (69) = −2.30, p = .01)',
 ROI+'One-sample t-tests against zero over 70 children (df 69), one-sided, as the printed p-values imply. Reproduced when both means are below zero with p < .05; partially reproduced when one is. The two-sided p is shown as a variant.',
 [s('one-sample t-test against baseline','t(69) = -2.00',.02,None,'70 children','negative affect events'),s('one-sample t-test against baseline','t(69) = -2.30',.01,None,'70 children','parent-child interaction events')],dep=D)
c('fig7a-amygdala-positive-greater','The amygdala is more active during positive affect events than during negative affect events and parent-child interaction events.',S3+'1; Figure 7A',
 'The amygdala was significantly more active during positive affect events relative to negative affect events ( t (68) = 3.73, p < .001) and parent-child interaction events ( t (68) = 4.01, p < .001)',
 ROI+'Within-child comparison of the event types under the readings of O10. Reproduced when both differences are above zero with two-sided p < .05; partially reproduced when one is.',
 [s('t-test','t(68) = 3.73',.001,'<','70 children','positive against negative affect events'),s('t-test','t(68) = 4.01',.001,'<','70 children','positive affect against parent-child interaction events')],dep=D)
LR='linear regression, t-test of the coefficient'
c('amygdala-positive-ses-null','Amygdala activity during positive affect events is not related to SES.',S3+'2','Amygdala activity during positive affect events was not related to SES ( t (64) = −0.49, p = .63)',
 ROI+'A claim of absence. Linear regression on SES, age, gender, number of outlier volumes and dataset (70 children, df 64), two-sided. Reproduced when SES has p >= .05, not reproduced when p < .05. The coefficient is reported.',
 [s(LR,'t(64) = -0.49',.63,None,'70 children')],dep=D)
c('amygdala-positive-stress-marginal','More stressful life events are marginally related to lower amygdala activity during positive affect events.',S3+'2','Reduced amygdala activity was marginally related to more stressful life events ( t (62) = −1.81, p = .076)',
 ROI+'Linear regression on stressful life events, age, gender, number of outlier volumes and dataset (68 children, df 62), two-sided. "Marginally" is read as .05 <= p < .10 (see fig2-stress-parenting). Reproduced when the coefficient is negative with p < .10; a p below .05 is stronger than printed and is noted. Not reproduced otherwise.',
 [s(LR,'t(62) = -1.81',.076,None,'68 children')],dep=D)
c('fig7b-amygdala-negative-parenting','More negative parenting behaviors are related to lower amygdala activity during positive affect events.',S3+'2; Figure 7B',
 'Reduced amygdala activity was marginally related to more stressful life events ( t (62) = −1.81, p = .076), and significantly related to more negative parenting behaviors ( t (25) = −2.85, p = .009; Fig. 7 B)',
 ROI+'Linear regression on negative parenting, age, gender and number of outlier volumes (30 children, df 25), two-sided. Reproduced when the coefficient is negative with p < .05.',
 [s(LR,'t(25) = -2.85',.009,None,'30 children')],dep=D)
c('amygdala-negative-events-null','SES, stressful life events, and positive and negative parenting behaviors are not related to amygdala activity during negative affect events.',S3+'2',
 'SES, stressful life events, and positive and negative parenting behaviors were not related to amygdala activity during the negative affect events (all p s > .3)',
 ROI+'A claim of absence. Four linear regressions, one for each measure, with the covariates of the shared method (70, 68, 30 and 30 children), two-sided. Reproduced when all four have p >= .05, not reproduced when any has p < .05. Whether all exceed .3, as printed, is reported.',
 [s(LR,None,.3,'>','70 children for SES, 68 for stressful life events, 30 for parenting','each of the four measures')],dep=D)
c('amygdala-interaction-stress','More stressful life events are related to greater amygdala activity during parent-child interaction events.',S3+'2',
 'Greater amygdala activity during the parent-child interaction events was related to more stressful life events ( t (62) = 2.09, p = .04)',
 ROI+'Linear regression on stressful life events, age, gender, number of outlier volumes and dataset (68 children, df 62), two-sided. Reproduced when the coefficient is positive with p < .05.',
 [s(LR,'t(62) = 2.09',.04,None,'68 children')],dep=D)
c('amygdala-interaction-ses-parenting-null','SES and positive and negative parenting behaviors are not related to amygdala activity during parent-child interaction events.',S3+'2',
 'SES and positive and negative parenting behaviors were not related to amygdala activity during the parent-child interaction events (all p s > .2)',
 ROI+'A claim of absence. Three linear regressions, one for each measure, with the covariates of the shared method (70, 30 and 30 children), two-sided. Reproduced when all three have p >= .05, not reproduced when any has p < .05. Whether all exceed .2, as printed, is reported.',
 [s(LR,None,.2,'>','70 children for SES, 30 for parenting','each of the three measures')],dep=D)
OUT='Outliers are those more than 1.5 times the interquartile range above the third quartile, three by the paper. '
c('amygdala-interaction-stress-not-robust','Without three children with outlying stressful life events scores, stressful life events are no longer significantly related to amygdala activity during parent-child interaction events.',S3+'2',
 'After testing for robustness by removing the three outlying data points, we found that stressful life events were not significantly associated with amygdala activity during the parent-child interaction events ( t (59) = 1.34, p = .18)',
 ROI+OUT+'The regression of amygdala-interaction-stress in the other 65 children (df 59), two-sided. Reproduced when stressful life events has p >= .05, not reproduced when p < .05. The coefficient is given with and without the outliers, and the number of outliers found is reported.',
 [s(LR,'t(59) = 1.34',.18,None,'65 children')],dep=['amygdala-interaction-stress'])
c('amygdala-negative-parenting-not-robust','Without the three parents with outlying negative parenting scores, negative parenting is no longer significantly related to amygdala activity during positive affect events.',S3+'2',
 'After removing the three data points that were outlying for negative parenting behaviors, we also found that the association with negative parenting behaviors was no longer significant ( t (22) = −1.48, p = .15)',
 ROI+OUT+'The regression of fig7b-amygdala-negative-parenting in the other 27 children (df 22), two-sided. Reproduced when negative parenting has p >= .05, not reproduced when p < .05. The coefficient is given with and without the outliers, and the number of outliers found is reported.',
 [s(LR,'t(22) = -1.48',.15,None,'27 children')],dep=['fig7b-amygdala-negative-parenting'])
body=yaml.safe_dump(dict(schema_version=2,paper='doi:10.1016/j.dcn.2022.101152',claims=C),sort_keys=False,allow_unicode=True,width=100)
open('claims/park-2022.yaml','w').write(HEAD+body)
print(len(C),sum('quote' in x for x in C),sum('statistics' in x for x in C),sum('criterion' in x for x in C),sum('expected' in x for x in C))
PY
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/park-2022.yaml paper/10.1016-j.dcn.2022.101152.txt
grep -n -i "—\|rather" claims/park-2022.yaml; git status --short; awk 'length>115' claims/park-2022.yaml | head; sed -n 110,200p claims/park-2022.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/gen.py'; s=open(p).read()
a="it affects only the income SD, which is then reported with the values the dataset gives, or named as not testable if only brackets are given."
assert a in s
s=s.replace(a,"the values the dataset gives are used, and if it gives only brackets the income SD is named as not testable.")
b="#   (a) the 70 children; (b) the 30 of the sub-sample. In the full sample only (a) applies.\n"
assert b in s
s=s.replace(b,b+"#   The income given to the open top bracket ($200,000 and greater) is not stated either and enters SES.\n#   The dataset's own value is used if it has one; if not, readings (a) $200,000; (b) $225,000, which\n#   keeps the 50 K width of the bracket below. Neither is the paper's.\n")
open(p,'w').write(s)
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/park-2022.yaml paper/10.1016-j.dcn.2022.101152.txt; grep -c ": .*: " claims/park-2022.yaml; grep -n -i "rather\|—" claims/park-2022.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n ": .*: " claims/park-2022.yaml
```

```
642:  quote: 'peak voxel coordinates (MNI): − 4, 32, − 22, maximum z -statistic = 4.23, cluster volume = 316
```

**Agent**

`claims/park-2022.yaml` is written with 34 claims. The quote checker finds 0 problems, and nothing is committed.

**Text read**
- I read the PubMed Central version (PMC9493069, JATS flattened to text) in full, including the Methods, Table 1 and legends.
- The paper cites no supplement and its JATS lists none. It links no analysis code, so no open detail could be settled from code.
- There is no PDF and no figure images.
- **Disclosure:** while looking up the dataset title, I displayed the registry's index entry for ds004228. It shows file names and sizes, 70 subjects and the task name. I opened no dataset files, no claim uses that entry, and the opening comment records it.

**Counts**

| | Claims |
|---|---|
| Total | 34 |
| With a quote | 34 |
| With a criterion | 34 |
| With reported statistics | 24 |
| With expected values | 9 |

**Details the paper leaves open, with the readings named**
- **aCompCor:** five components per tissue, or five in all.
- **Confounds and high-pass filter:** applied in sequence, or confounds filtered like the data.
- **Event regressor:** unfiltered, or high-pass filtered.
- **Movie onset:** at the first of the 150 volumes, or at the dummy scans 10 s earlier.
- **SES:** Z-scored over the 70 children or the 30 in the sub-sample. The value for the top income bracket is $200,000 or $225,000, if the dataset gives none.
- **Stressful life events, whole brain:** 68 scored children, or 70 with the two missing scores set to the mean.
- **Amygdala value:** mean Z-statistic, or mean parameter estimate.
- **Amygdala mask threshold:** 25%, 50% or 0%.
- **Region names in Figure 4:** Harvard-Oxford atlas, or another published atlas.
- **Amygdala comparison between event types:** the printed df is 68, where a paired test on 70 children gives 69. The readings are a paired t-test, or a regression with one covariate.
- **Smaller items:** which race groups were merged (the printed F(3, 26) implies four, Table 1 lists five), and the unit for Cronbach's alpha (video, or task within a video).

The rules for cluster location (6 mm), region presence and "marginal" (.05 ≤ p < .10) are not the paper's. The criteria say where each is used.

**Points for the second reader**
- The abstract says stressful life events were associated with less amygdala activation during positive events. The Results give p = .076 and call it marginal, so the claim follows the Results.
- The printed amygdala-against-baseline p-values fit one-sided tests, which the paper does not state.

**Missing from the paper**
- The correlations between individual parenting behaviors (Figure 2), the event times (Figure 3) and the maps (Figures 4 to 6) appear only in images, so they are not recorded.
- No amygdala test of positive parenting during positive events is reported, so there is no claim on it.
- The alpha claim needs each coding pair's ratings.

## End of run

16 turns, 4 minutes, $1.33 at API prices, result: success.
