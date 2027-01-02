# shao-2024 · claims · run 53268399833

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper tools claims | head -80; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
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
[... 413 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; awk '/^#+ .*[Rr]eader/{p=1} /^#+ .*[Aa]uthor/{if(p)exit} p' docs/protocol.md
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
ls -la paper claims schemas; wc paper/*.txt; cat schemas/claims.schema.json
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -laR paper; wc paper/*.txt; cat papers/datasets/shao-2024.yaml; python3 - <<'E'
import json;d=json.load(open('schemas/claims.schema.json'));print(json.dumps(d,indent=1)[:9000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 24000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +23900 paper/*.txt | head -c 22500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +46300 paper/*.txt; python3 -c "import docx" ; cat .github/workflows/papers.yml | grep -n -i docx; grep -rn docx tools | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dx.py <<'E'
import zipfile,sys
import xml.etree.ElementTree as E
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
r=E.fromstring(zipfile.ZipFile(sys.argv[1]).read('word/document.xml'))
t=lambda e:''.join((x.text or '') if x.tag in(W+'t','{http://schemas.openxmlformats.org/officeDocument/2006/math}t') else '' for x in e.iter())
for e in r.find(W+'body'):
    if e.tag==W+'tbl':
        for row in e.iter(W+'tr'): print(' | '.join(t(c) for c in row.findall(W+'tc')))
        print('---')
    elif t(e): print(t(e))
E
python3 -I $TMPDIR/dx.py paper/*.docx > $TMPDIR/supp.txt; wc $TMPDIR/supp.txt; head -c 28000 $TMPDIR/supp.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rIl "ds005529" . --exclude-dir=.git | head; grep -rIh -A12 "ds005529" --include=*.yaml --include=*.json --include=*.csv --include=*.tsv . 2>/dev/null | cut -c1-600 | head -40; curl -sL -m 20 https://loft-lab.org/index-5.html | sed 's/<[^>]*>/ /g' | grep -i -n -E "water exchange|github|BBB|MARS" | head -20
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
ls -t claims | head -3; grep -l -i "voxel" claims/*.yaml | head -5; grep -L '^dataset:' claims/*.yaml | wc -l; head -90 claims/aerts-2018.yaml; python3 - <<'E'
from math import sqrt
try:
  from scipy.stats import ttest_ind_from_stats as t
  G={'kw':[(120.7,17.4,121.7,18.2),(117.5,26.5,118.9,14.0),(97.9,31.4,114.8,23.7)],'cbf':[(51.5,11.9,60.5,10.7),(43.9,10.7,51.2,11.7),(31.9,8.5,39.6,10.3)],'att':[(1325.8,157.7,1220.2,134.2),(1383.9,199.6,1334.4,155.4),(1526.7,117.4,1468.1,166.9)]}
  for k,v in G.items():
    for (a,b,c,d),(m,f) in zip(v,[(31,26),(28,28),(30,43)]): print(k,round(100*(a/c-1),2),t(a,b,m,c,d,f))
except ImportError as e: print(e)
E
```

```
zhuang-2025.yaml
zynudheen-2026.yaml
zhu-2023.yaml
claims/aerts-2018.yaml
claims/aimon-2019.yaml
claims/alatorre-cruz-2022.yaml
claims/aminoff-2015.yaml
claims/arsenault-2019.yaml
542
# Claims for "Modeling Brain Dynamics in Brain Tumor Patients Using the Virtual Brain" (eNeuro,
# 2018), doi:10.1523/eneuro.0083-18.2018 (aerts-2018), whose data are in OPENNEURO:ds001226.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The full text from PubMed Central (PMC6001263, JATS flattened, in
# paper/10.1523-eneuro.0083-18.2018.txt): main text, Methods, Table 1, all figure legends and the
# published review synthesis. No PDF was supplied, so no figure was seen. Two extended data items
# were not supplied. Table 1-1 (a TIF) shows the percentage of voxels of each tumor node that the
# tumor affected; no result is computed from it, as the Methods define tumor nodes in words.
# Extended Data 1 (a ZIP) is the code, which was read from the repositories the paper names.
[... 80 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "claims_check" .github docs tools --include=* | head; grep -n "docx" -r .github docs claims | head -20
```

```
docs/agents/claims-check.md:5:1. Run `python tools/claims_check.py {claims} paper/<text>.txt`: it validates the file and checks every quote word for word and every recorded p-value and interval against the text.
docs/agents/claims.md:7:Write the claims file as steps 1 to 4 of the Reader section say. Every part of every criterion's method comes from the paper or its code, cited; a detail none of them fixes is named as open, with the readings the paper allows. Check every quote with `python tools/claims_check.py {claims} paper/<text>.txt` and fix the quote, never the checker. Do not commit or push: the workflow commits your changes. Only `{claims}` is kept.
docs/agents/answer.md:5:For each question not yet answered: check the claim against the paper and decide whether the claims file misreads it. Where it does, amend the claim (its statement, source, quote, expected values or criterion, as the paper shows), and say in the question's `answer` what changed and why, quoting the passage briefly. Where it does not, leave the claim as it is and say in `answer` why it stands. A question that only asks for a method detail the claims file lacks is not yours to settle: the author takes such details from the paper (Author, step 1.6); say so in `answer` and change nothing. Set `answered: {date}` on each question. Check quotes with `python tools/claims_check.py`.
docs/pilot-notes/bardsley-2018-01.md:100:`claims_check.py` reports seven p-values as not found that the claims file's
docs/pilot-notes/agarwal-2018-01.md:51:failed on a second image layout, both fixed, and `tools/claims_check.py`
docs/pilot-notes/cserpan-2021-01.md:57:NCBI, and `tools/claims_check.py` printed only its usage text in the author's
docs/protocol.md:177:quote is word for word (the quote checker, `tools/claims_check.py`, does this
tools/claims_check.py:3:    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
tools/entry.py:255:    claims_by_target, labels_used, kinds_by_
[... 21 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml,re,sys
HEAD='''# Claims for "Age-related decline in blood-brain barrier function is more pronounced in males than
# females in parietal and temporal regions" (eLife, 2024), doi:10.7554/elife.96155 (shao-2024), whose
# data are in OPENNEURO:ds005529.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The full text as served by PubMed Central (PMC11534331, JATS flattened, in
# paper/10.7554-elife.96155.txt): main text, Methods and all figure legends. The supplement,
# Supplementary file 1 (supp-elife-96155-supp1.docx), tables a to f, in full. No PDF was supplied, so no
# figure image was seen, and what only a figure shows is described from its legend. Values taken
# from tables 1a to 1f are in the docx only. To check them, extract its text and give it to
# tools/claims_check.py as a second text.
#
# Code. The paper links no analysis code. Its Data availability section names a reconstruction
# toolbox (LOFT BBB toolbox, loft-lab.org/index-5.html), sent on request under a material transfer
# agreement. The page describes it as making ATT, CBF and kw maps from raw DP-pCASL data. It was not
# available to read, and nothing says it holds the MARS, group or voxel-wise analyses. No
# repository or commit can be recorded, and no criterion rests on code.
#
# The dataset, by its title and the paper's Data availability section only: NIfTI files of CBF, ATT and
# kw maps, with demographic information, of the 186 participants. The paper does not say that T1w
# images, ICV, gray matter density or raw DP-pCASL images were deposited.
#
# Data the paper used, as it reports them. 207 cognitively normal people recruited, 21 excluded
# (missing demographics or severe artifacts), 186 analysed, one scan each, aged 8 to 92 years, 89 males
# and 97 females. Race is 65 White (29 M, 36 F), 27 Latinx (11 M, 16 F), 47 African American (21 M,
# 26 F) and 47 Asian (28 M, 19 F). Cohorts are USC MarkVCID, USC sickle cell trait, University
# of Maryland and University of Kentucky. 3T Siemens Prisma, DP-pCASL at 3.5 x 3.5 x 8 mm, 12 slices
# (96 mm), T1w MPRAGE at 1 mm. Measures are kw (min-1), CBF (ml/100 g/min) and ATT (ms).
#
# METHOD BLOCKS, cited by the criteria.
#
# M1 Maps (Methods, "Image preprocessing"). ATT from the PLD 0.9 s data (FEAST), CBF from the PLD 1.8 s
# data (Buxton model), kw from the TGV-regularized SPA model. All are coregistered to the T1w image
# and normalized to MNI space at 2 mm isotropic with SPM12. The authors' maps are used as given. Steps
# already applied to them are not repeated.
#
# M2 Regional values (Methods, "Regional analysis using MARS"). The mean of each map in each of 14 regions
# from the AAL template: GM, WM, frontal, temporal and parietal lobes, ACC, PCC, precuneus,
# caudate, putamen, amygdala, hippocampus, PHG, MTL. (The Methods list omits the putamen; the legends and
# tables have it.)
# OPEN in M2:
# - GM and WM, which AAL does not define as single regions (it has no WM). Readings: (a) the SPM12 tissue
#   segmentation of the participant, or the SPM tissue map in MNI space; (b) for GM only, the
#   union of the AAL regions. The tissue threshold is not given; 0.5 is a standard choice.
# - Which AAL labels form the lobes and the MTL. Readings for the MTL: (a) hippocampus and PHG;
#   (b) hippocampus, PHG and amygdala. For the lobes: (a) all AAL labels of the lobe; (b) the same
#   without the labels the paper reports apart (precuneus; hippocampus, PHG and amygdala).
# - Whether AAL regions are limited to gray matter voxels. Readings: (a) all voxels; (b) GM voxels.
# - Voxels outside the 96 mm slice coverage. A standard choice is to leave them out of the means.
#
# M3 MARS and refit (Methods, "Regional analysis using MARS"; Results, "Population"). For each region and measure,
# MARS with hockey stick basis functions of age, interactions allowed, age, sex (F 0, M 1) and
# race as predictors, "10-fold generalized cross-validation" to limit the model, SAS 9.4. The
# basis functions MARS selects are then refitted in a generalized linear model, which gives the slopes,
# 95% CI and p-values of Supplementary file 1a to 1c. The threshold age is the knot in age.
# OPEN in M3:
# - How the model size is chosen. Readings: (a) Friedman's GCV criterion; (b) 10-fold
#   cross-validation error. The paper's phrase mixes both. Fold assignment is a random seed, and
#   several seeds are to be run and shown.
# - The largest number of basis functions, the GCV penalty per knot and the SAS procedure are not
#   given. Defaults of the software used are a standard choice. The interaction order is at least 2,
#   as age x sex terms are reported.
# - How race enters. Readings: (a) as a candidate predictor of MARS, kept in the refit when selected;
#   (b) as a four-level covariate always in the refit.
# - Whether the refit holds a sex main effect beside an age x sex term. Readings: (a) only the selected
#   basis functions, as the Methods say and as table 1a, which lists no sex effect, suggests; (b) with
#   the sex main effect.
# - How "threshold N.A." is coded when an age x sex term is reported. Readings: (a) sex x age, linear
#   over the whole range; (b) sex x a hinge of age at the knot MARS selects.
# Each claim on M3 is judged in two steps. Step A, free: MARS selects the terms and knots. Step B, fixed:
# the same refit with the paper's terms and its threshold age put in. Step B tests the slopes even
# when MARS, in other software, lands on another model. Step B is the registry's reading of "refitted", not
# a separate analysis in the paper, so it alone gives at most a partial reproduction.
#
# M4 Age groups (Results, "Average kw, ATT, and CBF maps across age groups"; Figure 3 legend). 8 to 35, 36 to 61
# and 62 to 92 years. The Results give N = 56, 55 and 75. The legend gives 57, 56 and 73 (M 31, 28,
# 30; F 26, 28, 43) and "36-63 years" for the middle group. Both sum to 186. Readings: (a) the
# Results' limits; (b) the limits that give the legend's counts. Values are whole-brain averages.
# OPEN in M4:
# - The whole-brain mask. Readings: (a) all brain voxels in the coverage; (b) gray matter; (c) gray and white
#   matter.
# - What the means and SDs run over. Readings: (a) participants' whole-brain means; (b) voxels of the
#   group average map.
# - The unit of the one-way ANOVA between males and females. Readings: (a) participants; (b) voxels of
#   the group average maps, which the voxel-wise distributions of Figure 3-figure supplement 1
#   suggest. If the printed SDs are across participants, the printed means, SDs and n give t of about
#   2.5 (kw) and 1.8 (ATT) in the oldest group, which cannot be p < 0.001, so (a) and the
#   printed p do not agree by the paper's own numbers.
# Tolerances on group means are 10% of the value. The printed SDs describe the spread of the sample,
# not the uncertainty of the mean, and are too wide to test anything.
#
# M5 Voxel-wise GLM (Methods, "Voxel-wise analysis using GLM"; legends of Figures 4 and 5).
# GLM1: Y ~ intercept + age + sex + race + ICV + GM density + Z. GLM2: Y ~ intercept + age + sex + age x sex
# + race + ICV + GM density + Z. Y is one of kw, CBF and ATT, Z the other two. GM density is voxel-wise,
# and ICV and GM density come from the SPM12 segmentation of the T1w image. (The equation of GLM2 is
# garbled in the text, which prints "age x covariates"; its heading and prose say age x sex.)
# Clusters of more than 501 voxels (2 mm) with |T| > 1.97 (Figure 4, GLM1) or |T| > 1.90
# (Figure 5, GLM2) are significant, by AlphaSim at a global alpha of 0.05.
# OPEN in M5:
# - Voxel connectivity in clusters. Readings: faces; faces and edges; faces, edges and corners.
# - Race coding. Three indicator variables is a standard choice for four groups.
# - The analysis mask and any smoothing. None is described. No smoothing is applied, and the mask is
#   the voxels covered in all participants or, as a second reading, in most.
# - What T and P in tables 1d and 1e are (they are close to the threshold for clusters of thousands of
#   voxels, so a cluster mean is likelier than a peak). Readings: (a) cluster mean; (b) peak.
# - The origin of the "Location (mm)" in tables 1d and 1e. The values are all positive, so they are not
#   plain MNI coordinates. They are used for no criterion.
# - Which AAL labels form the named regions. A region counts as found when a significant cluster
#   overlaps its AAL labels. The overlap in voxels is reported.
# A model without ICV or GM density is not the paper's test, and can only be shown as a variant.
#
# M6 Regional regressions (Discussion, paragraph 3; Supplementary file 1f). In each region of M2, regional kw on
# regional CBF, or on regional ATT, in separate models with sex as covariate, in participants aged 8 to 61 and
# 62 to 92 years. p < 0.05, no correction stated.
# OPEN in M6: whether race is also a covariate. Readings: (a) sex only, as this passage and the
# legend of table 1f say; (b) sex and race, as the Results say race is in "the following statistical
# analyses".
#
# Notes on the paper's numbers.
# - Table 1a prints female slopes whose CI is centred on the male slope: parietal -0.33 [-0.76, -0.3] (centre
#   -0.53, the male slope) and hippocampus -0.12 [-0.43, -0.09] (centre -0.26, the male slope). Table
#   1b does the same for hippocampal CBF, where the female slope -0.17 is outside its CI [-0.34, -0.19].
#   Those CIs seem to belong to males. Their half-widths are used as tolerances for either sex.
# - Figure 2's legend labels two panels E. The hippocampal CBF panel is 2F, as the Results cite it.
# - Cut-offs for "most regions" and for partial reproduction are set here, as the paper gives none, and
#   each criterion says so.
'''
C=[]
def c(id,st,src,quote=None,inferred=None,stats=None,exp=None,crit=None,dep=None):
    d=dict(id=id,statement=st,source=src)
    if quote:d['quote']=quote
    if inferred:d['inferred']=inferred
    if stats:d['statistics']=stats
    if exp:d['expected']=exp
    if dep:d['depends_on']=dep
    if crit:d['criterion']=crit
    for k in('statement','source','quote','inferred','criterion'):
        if k in d:d[k]=re.sub(r'\s+',' ',d[k]).strip()
    C.append(d)
R='linear model refit of the MARS basis functions'
def s(about,p,lo=None,hi=None,stat=None,rel=None,test=R,unit=None,**k):
    d=dict(about=about,test=test)
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if lo is not None:
        d['ci']=dict(level=.95,low=lo,high=hi)
        if unit:d['ci']['unit']=unit
    d.update(k);return d
def e(q,v,t,u):return dict(quantity=q,value=v,tolerance=t,unit=u)
def hw(lo,hi):return round((hi-lo)/2,3)
K='min-1 per year';B='ml/100 g/min';BY=B+' per year'
Tci='Slope tolerances are the half-width of the printed CI, and threshold ages have 10%.'

# ---- Figure 1
c('fig1b-gm-kw-decline-after-62','''In gray matter, BBB water exchange (kw) is stable until about 62 years of age and declines after
 it, by 0.82 min-1 per year.''','Results, Age and sex-dependent trajectories, paragraph 2; Figure 1B; Supplementary file 1a',
'''Within the gray matter, we observed that BBB kw remained relatively consistent before the age of 62 years and declined thereafter with a yearly slope of –0.82 (95% CI: [–1.35, –0.28]) (p=0.003)''',
stats=[s('gray matter kw slope after 62 years',.003,-1.35,-.28,'slope = -0.82',unit=K)],
exp=[e('threshold age, gray matter kw',62,6.2,'years'),e('gray matter kw slope after the threshold',-.82,hw(-1.35,-.28),K)],
crit='''M1 to M3 (Methods, Regional analysis using MARS). Reproduced when, under one reading of M2 and M3, step A selects an age
 knot within tolerance, no age term acts before it, and the slope after it is negative with p < 0.05 and within
 tolerance. Partially reproduced when only step B (knot fixed at 62) gives that slope. Not reproduced otherwise. '''+Tci)
c('fig1b-gm-kw-no-sex-difference','''In gray matter, MARS finds no statistically significant sex difference in kw.''',
'Results, Age and sex-dependent trajectories, paragraph 2; Figure 1B; Supplementary file 1a',
'while no statistically significant sex differences were observed by MARS analysis',
crit='''A claim of absence, judged on the paper's test, MARS with the refit (M3). Reproduced when the gray matter kw model
 holds no sex or age x sex term that is significant at p < 0.05 in the refit, and not reproduced when it does. The
 open settings of M3 are shown each. If they disagree, the one the paper best supports is adopted as an assumption.
 The size of the sex and age x sex effects added to the step B model is given either way.''')
c('fig1c-gm-att-longer-in-males','Gray matter arterial transit time (ATT) is longer in males than in females across the lifespan, by about 83 ms.',
'Results, Age and sex-dependent trajectories, paragraph 2; Figure 1C; Supplementary file 1c',
'ATT was overall longer in males, while CBF was higher in females across the lifespan',
stats=[s('sex effect on gray matter ATT (male minus female)',.001,37.19,129.12,'estimate = 83.15',rel='<',unit='ms')],
exp=[e('gray matter ATT, male minus female',83.15,hw(37.19,129.12),'ms')],
crit='''M1 to M3. Reproduced when, under one reading, the sex term of the gray matter ATT model is positive with p < 0.05
 and within tolerance (the half-width of the printed CI). Partially reproduced when this holds in step B only (knot fixed at 36).''')
c('fig1c-gm-att-rise-after-36','Gray matter ATT changes its course at about 36 years of age, and lengthens after it by 5.55 ms per year, with no significant slope before.',
'Results, Age and sex-dependent trajectories, paragraph 2; Figure 1C; Supplementary file 1c (slopes)',
'the patterns of change in these three physiological parameters were different ... ATT around the age of 36 years',
stats=[s('gray matter ATT slope after 36 years',.001,3.83,7.27,'slope = 5.55',rel='<',unit='ms per year')],
exp=[e('threshold age, gray matter ATT',36,3.6,'years'),e('gray matter ATT slope after the threshold',5.55,hw(3.83,7.27),'ms per year')],
crit='''M1 to M3. Reproduced when, under one reading, step A selects a knot within tolerance, no significant age term acts
 before it, and the slope after it is positive with p < 0.05 and within tolerance. Partially reproduced when only step B
 (knot fixed at 36) gives that slope. '''+Tci)
c('fig1d-gm-cbf-higher-in-females','Gray matter cerebral blood flow (CBF) is higher in females than in males across the lifespan, by about 8.9 ml/100 g/min.',
'Results, Age and sex-dependent trajectories, paragraph 2; Figure 1D; Supplementary file 1b',
'while CBF was higher in females across the lifespan',
stats=[s('sex effect on gray matter CBF (male minus female)',.001,-11.94,-5.88,'estimate = -8.91',rel='<',unit=B)],
exp=[e('gray matter CBF, male minus female',-8.91,hw(-11.94,-5.88),B)],
crit='''M1 to M3. Reproduced when, under one reading, the sex term of the gray matter CBF model is negative with p < 0.05
 and within tolerance (the half-width of the printed CI). Partially reproduced when this holds in step B only (knot fixed at 22).''')
c('fig1d-gm-cbf-decline-slows-after-22','Gray matter CBF falls steeply until about 22 years of age (1.39 ml/100 g/min per year) and more slowly after it (0.39 per year).',
'Results, Age and sex-dependent trajectories, paragraph 2; Figure 1D; Supplementary file 1b (slopes)',
'the patterns of change in these three physiological parameters were different ... and CBF around the age of 22 years',
stats=[s('gray matter CBF slope before 22 years',.001,-2.01,-.77,'slope = -1.39',rel='<',unit=BY),s('gray matter CBF slope after 22 years',.001,-.47,-.31,'slope = -0.39',rel='<',unit=BY)],
exp=[e('threshold age, gray matter CBF',22,2.2,'years'),e('gray matter CBF slope before the threshold',-1.39,hw(-2.01,-.77),BY),e('gray matter CBF slope after the threshold',-.39,hw(-.47,-.31),BY)],
crit='''M1 to M3. Reproduced when, under one reading, step A selects a knot within tolerance and both slopes are negative
 with p < 0.05 and within tolerance. Partially reproduced when only step B (knot fixed at 22) gives both slopes. '''+Tci)

# ---- Figure 2
I='Sex difference became evident for kw in MARS analyses of brain regions such as the parietal lobe'
DECL='In these regions, kw decline with age was more pronounced in males than females'
def inter(id,name,panel,quote,v,lo,hi,p,thr,extra=(),more=''):
    fix=(f'the knot fixed at {thr}' if thr else 'no age term for females and the age x sex term coded as in the readings of M3')
    c(id,f'''In the {name}, kw declines faster with age in males than in females, with an age x sex term of {v} min-1 per year.{more}''',
    f'Results, Age and sex-dependent trajectories, paragraph 3; Figure {panel}; Supplementary file 1a (estimates)',quote,
    stats=[s('age x sex term',p,lo,hi,f'estimate = {v}',unit=K)],
    exp=[e(f'age x sex term, {name} kw (male minus female slope)',v,hw(lo,hi),K)]+list(extra),
    crit=f'''M1 to M3. Reproduced when, under one reading of M2 and M3, MARS keeps an age x sex term (step A) and its refitted estimate is
 negative with p < 0.05 and within tolerance (the half-width of the printed CI). Partially reproduced when this
 holds in step B only ({fix}). Not reproduced otherwise.'''+(' The threshold age and the slopes of each sex are reported beside the expected values and do not decide the outcome, as their printed CI is doubtful (opening comment).' if extra else ''))
inter('fig2a-parietal-kw-age-by-sex','parietal lobe','2A',I+' ... p=0.01), temporal lobe ... '+DECL,-.2,-.35,-.04,.01,19,
 [e('threshold age, parietal kw',19,1.9,'years'),e('female slope after the threshold, parietal kw',-.33,.23,K),e('male slope after the threshold, parietal kw',-.53,.23,K)],
 ' The decline starts at about 19 years of age.')
inter('fig2b-temporal-kw-age-by-sex','temporal lobe','2B','temporal lobe ... p=0.001), medial temporal lobe (MTL) ... '+DECL,-.22,-.34,-.1,.001,None,more=' Females show no significant decline.')
inter('fig2c-mtl-kw-age-by-sex','medial temporal lobe (MTL)','2C','medial temporal lobe (MTL) ... p=0.008), hippocampus ... '+DECL,-.15,-.26,-.04,.008,None,more=' Females show no significant decline.')
inter('fig2d-hippocampus-kw-age-by-sex','hippocampus','2D','hippocampus ... p=0.02) and parahippocampal gyrus (PHG) ... '+DECL,-.14,-.26,-.02,.02,19,
 [e('threshold age, hippocampal kw',19,1.9,'years'),e('female slope after the threshold, hippocampal kw',-.12,.17,K),e('male slope after the threshold, hippocampal kw',-.26,.17,K)],
 ' The decline starts at about 19 years of age.')
inter('fig2e-phg-kw-age-by-sex','parahippocampal gyrus (PHG)','2E','parahippocampal gyrus (PHG) ... p=0.006) ... '+DECL,-.15,-.26,-.04,.006,None,more=' Females show no significant decline.')
c('supp1a-other-regions-kw-no-sex-difference','''In the other nine regions (gray matter, white matter, frontal lobe, ACC, PCC, precuneus, caudate, putamen and amygdala) no
 significant age x sex term for kw is found.''','Supplementary file 1a, column Age x Sex; Figure 2-figure supplement 1',
inferred='Read from the N.A. (N.S.) entries of Supplementary file 1a. The Results name only the five regions with a sex difference, and no sentence lists the others.',
crit='''A claim of absence, judged on the paper's test, MARS with the refit (M3), in each of the nine regions. A region agrees when
 no age x sex term for kw is significant at p < 0.05. Reproduced when all nine agree, partially reproduced for five to eight, not
 reproduced below five (cut-offs set here). The estimate of an age x sex term added to the step B model is given for each region.''')
reg=[('white matter',62,-.87,-1.42,-.33,.002),('caudate',62,-.83,-1.41,-.24,.006),('ACC',36,-.35,-.59,-.11,.005),('PCC',19,-.41,-.63,-.18,.001),('precuneus',19,-.36,-.57,-.16,.001)]
c('supp1a-regional-kw-decline-onset-varies','''The start and rate of the kw decline differ between regions. It starts at 62 years in white matter and caudate (-0.87 and
 -0.83 min-1 per year), at 36 in the ACC (-0.35), and at 19 in the PCC (-0.41) and precuneus (-0.36).''','Supplementary file 1a, columns Threshold age and Slope; Figure 2-figure supplement 1',
inferred='Numbers only in Supplementary file 1a. The abstract says that the pattern of kw decline varies across regions, without these values.',
stats=[s(f'{n} kw slope after {t} years',p,lo,hi,f'slope = {v}',unit=K) for n,t,v,lo,hi,p in reg],
exp=[x for n,t,v,lo,hi,p in reg for x in(e(f'threshold age, {n} kw',t,round(t*.1,1),'years'),e(f'{n} kw slope after the threshold',v,hw(lo,hi),K))],
crit='''M1 to M3, in five regions. A region agrees when, under one reading, step A selects a knot within tolerance and the slope after it is
 negative with p < 0.05 and within tolerance. One reading must serve all regions. Reproduced when all five agree. Partially
 reproduced when three or four agree, or when all five slopes agree in step B only (cut-offs set here). '''+Tci)
c('supp1a-frontal-putamen-amygdala-kw-stable','In the frontal lobe, putamen and amygdala, MARS finds no significant change of kw with age in either sex.',
'Supplementary file 1a, rows Frontal lobe, Putamen and Amygdala; Figure 2-figure supplement 1',
inferred='Read from the N.A. (N.S.) entries of Supplementary file 1a. No sentence of the text states it.',
crit='''A claim of absence, judged on the paper's test, MARS with the refit (M3). Reproduced when no age or age x sex term for kw is
 significant at p < 0.05 in any of the three regions, partially reproduced when that holds in two, not reproduced
 otherwise. The linear slope of kw on age with its CI is given for each region.''')
c('fig2f-hippocampus-cbf-age-by-sex','In the hippocampus, CBF declines faster with age in males than in females (age x sex term -0.1 ml/100 g/min per year).',
'Results, Age and sex-dependent trajectories, paragraph 3; Figure 2F; Supplementary file 1b (estimates)',
'except for a more rapid CBF decrease in males within the hippocampus',
stats=[s('age x sex term, hippocampal CBF',.001,-.14,-.05,'estimate = -0.1',rel='<',unit=BY)],
exp=[e('age x sex term, hippocampal CBF (male minus female slope)',-.1,hw(-.14,-.05),BY)],
crit='''M1 to M3. Reproduced when, under one reading, MARS keeps an age x sex term (step A) whose refitted estimate is negative with p < 0.05 and
 within tolerance (the half-width of the printed CI). Partially reproduced when this holds in step B only (knot fixed at 22, the term
 acting over the whole age range, as table 1b gives the same difference before and after the threshold). The slopes (F -0.74 then -0.17, M -0.84 then -0.27) are
 reported beside the paper's and do not decide the outcome, as their printed CI is doubtful (opening comment).''')
c('fig2-cbf-att-rates-similar-between-sexes','Outside hippocampal CBF, the rates at which CBF falls and ATT rises with age do not differ between males and females in any of the 14 regions.',
'Results, Age and sex-dependent trajectories, paragraph 3; Supplementary files 1b and 1c; Figure 2-figure supplements 2 and 3',
'In contrast, the rates of CBF decrease and ATT increase with aging were largely consistent between the males and females, except for',
crit='''A claim of absence, judged on the paper's test, MARS with the refit (M3), in 27 models (13 regions for CBF, without the hippocampus, and 14 for
 ATT). A model agrees when it holds no age x sex term significant at p < 0.05. Reproduced when at least 25 agree, as the paper says "largely", partially
 reproduced for 18 to 24, not reproduced below (cut-offs set here). The age x sex estimate added to the step B model is given for each.''')
cb=[('white matter',-7.81,-10.57,-5.06),('frontal lobe',-8.43,-11.60,-5.25),('temporal lobe',-9.36,-12.56,-6.16),('parietal lobe',-10.77,-14.11,-7.43),('ACC',-8.01,-11.44,-4.59),('PCC',-10.97,-15.16,-6.78),('precuneus',-10.65,-14.14,-7.16),('caudate',-5.28,-7.52,-3.04),('putamen',-4.75,-7.32,-2.17),('amygdala',-5.35,-8.16,-2.53),('PHG',-5.75,-8.45,-3.04),('MTL',-5.59,-8.17,-3.02)]
c('supp1b-regional-cbf-lower-in-males','CBF is lower in males than in females in each of the 12 regions other than gray matter and hippocampus, by 4.75 to 10.97 ml/100 g/min.',
'Additional files, legend of Supplementary file 1b; Supplementary file 1b, column Sex effect',
'In other brain regions, the rate of CBF decline with age is largely similar between males and females, although males consistently exhibit lower CBF',
stats=[s(f'sex effect on CBF, {n}',.001,lo,hi,f'estimate = {v}',rel='<',unit=B) for n,v,lo,hi in cb],
exp=[e(f'{n} CBF, male minus female',v,hw(lo,hi),B) for n,v,lo,hi in cb],
crit='''M1 to M3, one reading for all regions. A region agrees when its sex term is negative with p < 0.05 and within tolerance (the half-width of
 the printed CI). Reproduced when all 12 agree, partially reproduced for seven to 11, not reproduced below seven (cut-offs set here).
 When step A selects other knots, step B uses the threshold ages of table 1b (22 years, but 29 for the caudate and 52 for amygdala, PHG and MTL).''')
at=[('white matter',73.93,28.18,119.68,.002,None),('frontal lobe',84.99,38.66,131.32,.001,'<'),('temporal lobe',91.12,42.21,140.03,.001,'<'),('ACC',95.01,43.55,146.46,.001,'<'),('putamen',80.03,31.87,128.18,.001,None),('amygdala',61.81,16.47,107.16,.008,None)]
c('supp1c-regional-att-longer-in-males','''ATT is longer in males than in females in white matter, frontal lobe, temporal lobe, ACC, putamen and amygdala, by 62 to 95 ms. The table shows
 no significant sex effect in the parietal lobe, PCC, precuneus, caudate, hippocampus, PHG and MTL.''',
'Additional files, legend of Supplementary file 1c; Supplementary file 1c, column Sex effect',
'The rate of ATT increase with age is largely similar between males and females, although males consistently exhibit longer ATT',
stats=[s(f'sex effect on ATT, {n}',p,lo,hi,f'estimate = {v}',rel=r,unit='ms') for n,v,lo,hi,p,r in at],
exp=[e(f'{n} ATT, male minus female',v,hw(lo,hi),'ms') for n,v,lo,hi,p,r in at],
crit='''M1 to M3, one reading for all regions. The claim is judged on the six regions with a sex effect, where a region agrees when its sex term is positive with
 p < 0.05 and within tolerance (the half-width of the printed CI). Reproduced when all six agree, partially reproduced for three to five, not
 reproduced below three (cut-offs set here). When step A selects other knots, step B uses the threshold ages of table 1c (36 years, but 69 for
 the temporal lobe). The seven regions listed as N.S. are tested and reported apart. The legend's "consistently" and those entries do not agree, so they do not decide the outcome.''')

# ---- Figure 3
G=['8 to 35 years','36 to 61 years','62 to 92 years']
def means(id,m,unit,M,F,st,q,panel):
    c(id,st,f'Results, Average kw, ATT, and CBF maps across age groups, paragraph 1; Figure 3{panel}',q,
    exp=[e(f'{m}, {sx}, {g}',v,round(abs(v)*.1,2),unit) for sx,V in(('males',M),('females',F)) for g,v in zip(G,V)],
    crit=f'''M4. Whole-brain average {m} by sex and age group. Reproduced when, under one reading of the mask and of the group limits, all six means are within 10%
 and the direction of change across groups in each sex is the paper's. Partially reproduced when four or five are (cut-off set here). The
 tolerance is 10% and not the printed SD, which describes the sample and not the mean. SDs across participants and across voxels are shown beside the paper's.''')
means('fig3a-kw-group-means','kw','min-1',(120.7,117.5,97.9),(121.7,118.9,114.8),'''Whole-brain kw is about 121, 118 and 98 min-1 in young, middle-aged and older males, and about 122, 119 and 115 min-1
 in females, so that the marked reduction is in older males.''','Whole-brain average kw values for males were 120.7±17.4, 117.5±26.5, and 97.9±31.4 min –1 across the three age groups, while females’ kw values were 121.7±18.2, 118.9±14.0, and 114.8±23.7 min –1','A')
means('fig3b-cbf-group-means','CBF',B,(51.5,43.9,31.9),(60.5,51.2,39.6),'''Whole-brain CBF falls across the three age groups, from 51.5 to 43.9 to 31.9 ml/100 g/min in males and from 60.5 to 51.2 to 39.6 in
 females.''','Whole-brain average CBF values were 51.5±11.9, 43.9±10.7, and 31.9±8.5 ml/100 g/min for males, and 60.5±10.7, 51.2±11.7, and 39.6±10.3 ml/100 g/min for females from young to middle age to elderly groups','B')
means('fig3c-att-group-means','ATT','ms',(1325.8,1383.9,1526.7),(1220.2,1334.4,1468.1),'''Whole-brain ATT lengthens across the three age groups, from 1326 to 1384 to 1527 ms in males and from 1220 to 1334 to 1468 ms in
 females.''','Whole-brain average ATT values were 1325.8±157.7, 1383.9±199.6, and 1526.7±117.4 ms for males, and 1220.2±134.2, 1334.4±155.4, and 1468.1±166.9 ms for females across the three age groups','C')
AN='one-way ANOVA'
P4='Results, Average kw, ATT, and CBF maps across age groups, paragraph 2'
TOL='The tolerance is 2 percentage points, as 10% of these small percentages is less than a 1% change in either mean.'
def pct(id,st,q,m,vals,sign):
    c(id,st,P4,q,stats=[s(f'{m}, males against females, three age groups',.001,rel='<',test=AN)],
    exp=[e(f'{m} difference, males relative to females, {g}',v,2.0,'%') for g,v in vals],
    crit=f'''M4. The difference is (male mean minus female mean) / female mean, which the printed means confirm. Reproduced when, under one reading of M4, each expected
 difference is within tolerance and the one-way ANOVA of males against females in that age group has p < 0.05 with {sign}. Partially reproduced when the direction holds
 in every group listed and at least one is significant. The ANOVA is run on participants and on voxels (readings of M4), and both are shown. An outcome that
 rests on the voxel reading is marked as resting on an assumption. The printed bound p < 0.001 is compared and reported. '''+TOL)
pct('fig3-att-longer-males-by-age-group','Males have longer whole-brain ATT than females in each age group, by 8.6%, 3.7% and 3.9% from young to old.',
'males had 8.6%, 3.7% and 3.9% longer ATT and 14.8%, 14.3%, and 19.4% lower CBF as compared to females across three age groups respectively (p<0.001, one-way ANOVA)','whole-brain ATT',list(zip(G,(8.6,3.7,3.9))),'males longer')
pct('fig3-cbf-lower-males-by-age-group','Males have lower whole-brain CBF than females in each age group, by 14.8%, 14.3% and 19.4% from young to old.',
'males had 8.6%, 3.7% and 3.9% longer ATT and 14.8%, 14.3%, and 19.4% lower CBF as compared to females across three age groups respectively (p<0.001, one-way ANOVA)','whole-brain CBF',list(zip(G,(-14.8,-14.3,-19.4))),'males lower')
pct('fig3-kw-lower-older-males','Among participants aged 62 to 92 years, males have a whole-brain kw 14.7% lower than females.',
'The sex difference in kw values was more pronounced among older participants (62–92 years), while males had an average of 14.7% lower kw compared to females (p<0.001, one-way ANOVA)','whole-brain kw',[(G[2],-14.7)],'males lower')
C[-1]['statistics'][0]['about']='whole-brain kw, males against females, 62 to 92 years'
c('fig3-kw-similar-young-middle-aged','In the young and middle-aged groups, mean kw differs by less than 2% between males and females.',P4,
'Minimal differences (<2%) in mean kw values were found in young and middle-aged cohorts',
crit='''M4. The absolute difference between the male and female mean whole-brain kw, as a percentage of the female mean, in the 8 to 35 and the 36 to 61 year groups.
 The paper gives this bound and no test. Reproduced when both are at most 2.2% (the bound widened by 10%) under one reading of M4, partially reproduced
 when one is, not reproduced otherwise. A one-way ANOVA is shown beside it.''')
c('discussion-male-kw-decline-18pct','The marked kw decline in the early 60s is strongest in males, about 18%.','Discussion, BBB kw during normal aging, paragraph 1',
'The kw remained relatively stable throughout early to mid-adulthood, with a marked decline in the early 60 s, especially in males (~18%)',
exp=[e('kw decline in males aged 62 to 92 years, relative to younger males',18,1.8,'%')],
crit='''The paper does not say what the 18% is taken against. Readings, on the male whole-brain kw means of M4: (a) 62 to 92 against 8 to 35 years (18.9% from the printed
 means); (b) against 36 to 61 years (16.7%); (c) against all males aged 8 to 61 years. Reproduced when one reading is within tolerance and the same measure is
 smaller in females. Partially reproduced when the decline is larger in males but no reading is within tolerance.''')
c('figs3-1ab-older-kw-distribution','''In participants aged 62 years and over, the voxel-wise kw distribution has a higher mean in females and is broader in males, while ATT is slightly longer in
 males with a similar width.''',P4+'; Figure 3-figure supplement 1A and 1B',
'sex differences can be observed in kw distributions ... where females show higher mean kw values while males present a broader distribution',
stats=[s('ATT, males against females, 62 to 92 years (3.9% longer)',.001,rel='<',test=AN+' (named for the same comparison earlier in the paragraph)')],
crit='''Voxel-wise distributions of kw and ATT in participants aged 62 to 92 years (legend of Figure 3-figure supplement 1). How voxels are pooled is open. Readings:
 (a) voxels of each sex's average map; (b) voxels of all participants of a sex pooled. Width is the SD, a standard choice, as the paper names no measure.
 Reproduced when, under one reading, mean kw is higher in females, the SD of kw is higher in males, and mean ATT is longer in males. Partially reproduced when two of the
 three hold. The ratio of ATT widths is reported, as "similar" has no stated bound.''')
c('figs3-1c-kw-difference-not-from-att','''Recomputing older females' kw with their ATT lengthened by 60 ms, to match males, raises their kw marginally, so the lower kw of older males is not explained by their longer ATT.''',
P4+'; Figure 3-figure supplement 1C','we conducted simulations recalculating females’ kw values to match males’ ATT by adding 60ms, leading to marginally higher kw values in females',
crit='''The kw maps of females aged 62 to 92 years are recomputed with the SPA model (Methods, Image preprocessing; Shao et al., 2019) with ATT + 60 ms and the same perfusion signals. It needs
 the b = 0 and 50 s/mm2 signals at PLD 1.8 s and the tissue R1b map, or a stated inversion of the model from kw, CBF and ATT, which the paper does not describe. Reproduced when the mean
 recomputed kw is at least the original mean and stays above the male mean. The size of the rise is reported, as "marginally" has no stated bound. The model equations are in the cited paper,
 not in this one, and the toolbox is sent on request only.''')

# ---- Figure 4
glm='GLM1, voxel-wise T, AlphaSim cluster correction'
d=[('prefrontal cortex','-2.55',.022),('cingulate cortex','-2.47',.024),('precuneus','-2.42',.024),('lateral temporal lobe','-2.60',.02),('occipital lobe','-2.60',.02),('insula','-2.75',.017)]
CL='AlphaSim, clusters over 501 voxels'
c('fig4a-kw-age-decrease-regions','''With CBF, ATT, sex, race, ICV and gray matter density controlled for, kw decreases with age in specific regions, which are the lateral and ventromedial prefrontal cortex,
 cingulate cortex, precuneus, medial and lateral temporal lobe, occipital lobe and insula.''','Results, Age trend, paragraph 1; Figure 4A; Supplementary file 1d (T and P)',
'significant decreases in kw were primarily observed in specific brain regions ... including the lateral and ventromedial prefrontal cortex, cingulate cortex (CC), precuneus, medial and lateral temporal lobe, occipital lobe, and insula',
stats=[s(f'age effect on kw, {n}',p,stat=f'T = {t}',test=glm,corrected=CL) for n,t,p in d],
crit='''GLM1 of M5 with kw as Y. Judged on the six regions of Supplementary file 1d (prefrontal, cingulate, precuneus, lateral temporal, occipital, insula). A region is found when a cluster of more than
 501 voxels with T < -1.97 overlaps its AAL labels. Reproduced when all six are found, partially reproduced for three to five, not reproduced below three (cut-offs set here). Cluster
 sizes and T are reported beside table 1d (9026, 2543, 2938, 8598, 3967 and 1878 voxels). Medial temporal clusters, which the text names and the table does not, are reported.''')
for id,m,w,sg,pan in(('fig4b-cbf-age-decrease-widespread','CBF','decreases','T < -1.97','B'),('fig4c-att-age-increase-widespread','ATT','increases','T > 1.97','C')):
    c(id,f'{m} {w} with age in the majority of brain regions.',f'Results, Age trend, paragraph 1; Figure 4{pan}',
    'age-related differences in CBF and ATT were widespread, encompassing the majority of brain regions',
    crit=f'''GLM1 of M5 with {m} as Y. Clusters of more than 501 voxels with {sg} (legend of Figure 4). How "majority of brain regions" is counted is open. Readings: (a) more than half of
 the AAL regions in the slice coverage overlap a significant cluster; (b) more than half of the gray matter voxels in the coverage are in significant clusters. Reproduced when either holds and
 the significant voxels in this direction outnumber those in the other. Partially reproduced when significant clusters exist but neither reading holds.''')
c('fig4-kw-decrease-with-cbf-att-change','In the regions where kw decreases with age, CBF mostly decreases and ATT mostly increases as well.',
'Results, Age trend, paragraph 1; Figure 4A to 4C','these decreases are mostly accompanied by CBF decreases',
crit='''From the three GLM1 maps of M5. The share of voxels in significant kw decrease clusters that are also in significant CBF decrease clusters, and the share also in significant ATT increase
 clusters. "Mostly" is read as more than half. Reproduced when both shares exceed 50%, partially reproduced when one does, not reproduced otherwise. The paper gives no number.''',
dep=['fig4a-kw-age-decrease-regions','fig4b-cbf-age-decrease-widespread','fig4c-att-age-increase-widespread'])

# ---- Figure 5
g2='GLM2, voxel-wise T of age x sex, AlphaSim cluster correction'
def f5(id,m,pan,st,q,rows,sg,n):
    c(id,st,f'Results, Sex effect, paragraph 1; Figure 5{pan}; Supplementary file 1e (T and P)',q,
    stats=[s(f'age x sex effect on {m}, {r}',p,stat=f'T = {t}',test=g2,corrected=CL) for r,t,p,k in rows],
    crit=f'''GLM2 of M5 with {m} as Y and the age x sex term tested. Judged on the three regions of Supplementary file 1e ({", ".join(r[0] for r in rows)}). A region is found when a cluster of more than 501 voxels with
 {sg} for males relative to females overlaps its AAL labels. Reproduced when all three are found, partially reproduced for one or two, not reproduced for none (cut-offs set here). Cluster
 sizes and T are reported beside table 1e ({n} voxels).''')
f5('fig5a-kw-age-by-sex-regions','kw','A','kw declines faster with age in males than in females in the lateral prefrontal cortex, the parietal lobe, and the lateral and medial temporal lobes.',
'We found an accelerated decline in kw as males age in comparison to females in regions including the lateral prefrontal cortex, parietal as well as lateral and medial temporal lobes',
[('lateral prefrontal cortex','-2.22',.031,0),('parietal lobe','-2.23',.03,0),('lateral and medial temporal lobe','-2.24',.03,0)],'T < -1.90','1055, 1375 and 1517')
f5('fig5b-cbf-age-by-sex-clusters','CBF','B','CBF declines faster with age in males than in females in clusters around the supramarginal gyrus, hippocampus and frontal lobe.',
'We found a pronounced decline in CBF with advancing age in males relative to females in specific clusters located around the supramarginal gyrus, hippocampus, and frontal lobe',
[('supramarginal gyrus','-2.27',.029,0),('hippocampus','-2.35',.026,0),('frontal lobe','-2.37',.025,0)],'T < -1.90','584, 560 and 588')
f5('fig5c-att-age-by-sex-clusters','ATT','C','ATT lengthens faster with age in males than in females in a few clusters, in the supramarginal gyrus, posterior temporal lobe and calcarine sulcus.',
'An accelerated increase in ATT with aging in males was found in a few clusters within regions including supramarginal gyrus, posterior temporal lobe, and calcarine sulcus',
[('supramarginal gyrus','2.30',.027,0),('posterior temporal lobe','2.54',.019,0),('calcarine sulcus','2.33',.026,0)],'T > 1.90','1967, 4016 and 1531')

# ---- Supp 1f
D='Discussion, paragraph 3; Supplementary file 1f'
LR='linear regression with sex as covariate'
def f(id,st,q,x,grp,rows,u,extra=''):
    n=len(rows)
    c(id,st,D,q,stats=[s(f'kw on {x}, {r}, {grp}',p,lo,hi,f'estimate = {v}',rel=rl,test=LR,unit=u) for r,v,lo,hi,p,rl in rows],
    exp=[e(f'coefficient of kw on {x}, {r}, {grp}',v,hw(lo,hi),u) for r,v,lo,hi,p,rl in rows],
    crit=f'''M6, in participants aged {grp}. A region agrees when its coefficient of kw on {x} is negative with p < 0.05 and within tolerance (the half-width of the printed CI). Reproduced when, under one
 reading of M2 and M6, all {n} regions agree, partially reproduced when at least half do, not reproduced otherwise (cut-off set here). '''+extra)
uC='min-1 per ml/100 g/min';uA='min-1 per ms'
f('supp1f-kw-cbf-negative-8-61','At 8 to 61 years of age, regional kw is negatively associated with regional CBF in the putamen, amygdala, hippocampus, PHG and MTL.',
'BBB kw was significantly negatively associated with CBF in the putamen, amygdala, hippocampus, PHG, and MTL in participants aged 8–61 years','CBF','8 to 61 years',
[('putamen',-.54,-1.01,-.08,.02,None),('amygdala',-.57,-.98,-.17,.006,None),('hippocampus',-.59,-.97,-.22,.002,None),('PHG',-.5,-.85,-.16,.004,None),('MTL',-.54,-.9,-.18,.003,None)],uC,'The other nine regions, not significant in the paper, are reported.')
c('supp1f-kw-cbf-none-62-92','At 62 to 92 years of age, regional kw is not significantly associated with regional CBF in any region.',D,
'but no significant correlations were found in any brain regions in the 62–92 years group',
crit='''A claim of absence, judged on the paper's test, the linear regression of regional kw on regional CBF with sex as covariate (M6, reading a), at p < 0.05, in 14 regions, aged 62 to 92 years.
 Reproduced when no region is significant, not reproduced when any is. Coefficients and CI are given for all 14 beside table 1f (-0.03 to 0.51 in the paper). The fit with race is a variant.''')
f('supp1f-kw-att-negative-8-61','At 8 to 61 years of age, regional kw is negatively associated with regional ATT in gray matter, temporal lobe and precuneus.',
'kw was significantly negatively associated with ATT in the GM, temporal lobe, and precuneus in participants aged 8–61 years','ATT','8 to 61 years',
[('gray matter',-.03,-.05,-.01,.01,None),('temporal lobe',-.03,-.05,-.01,.01,None),('precuneus',-.03,-.06,0.0,.03,None)],uA,'The other 11 regions, not significant in the paper, are reported.')
f('supp1f-kw-att-negative-62-92','''At 62 to 92 years of age, the negative association of regional kw with regional ATT is significant in more regions, which are WM, frontal lobe, ACC, caudate, putamen, amygdala, hippocampus, PHG and MTL, beside gray matter and
 temporal lobe.''',
'these correlations became significant in additional brain regions, including WM, frontal lobe, ACC, caudate, putamen, amygdala, hippocampus, PHG, and MTL in participants aged 62–92 years','ATT','62 to 92 years',
[('gray matter',-.07,-.11,-.03,.001,'<'),('white matter',-.07,-.11,-.03,.001,'<'),('frontal lobe',-.07,-.11,-.03,.001,'<'),('temporal lobe',-.05,-.08,-.01,.01,'<'),('ACC',-.05,-.09,-.01,.007,None),('caudate',-.05,-.09,-.01,.007,None),('putamen',-.05,-.08,-.01,.006,None),('amygdala',-.06,-.09,-.02,.002,None),('hippocampus',-.07,-.1,-.03,.001,'<'),('PHG',-.07,-.11,-.03,.001,'<'),('MTL',-.07,-.11,-.04,.001,'<')],uA,
'Gray matter and temporal lobe are significant in table 1f though the sentence lists only the additional regions. The parietal lobe, PCC and precuneus are not significant in the paper and are reported.')

class Dm(yaml.SafeDumper):
    def ignore_aliases(self,d):return True
class L(Dm):
    pass
body=yaml.dump(dict(schema_version=2,paper='doi:10.7554/elife.96155',claims=C),Dumper=L,sort_keys=False,allow_unicode=True,width=100)
open('claims/shao-2024.yaml','w').write(HEAD+body)
print(len(C),sum('quote'in x for x in C),sum('inferred'in x for x in C),sum('statistics'in x for x in C),sum('criterion'in x for x in C),sum('expected'in x for x in C))
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/shao-2024.yaml paper/10.7554-elife.96155.txt; echo ======; python tools/claims_check.py claims/shao-2024.yaml paper/10.7554-elife.96155.txt $TMPDIR/supp.txt; grep -n -E '—|\brather\b' claims/shao-2024.yaml; git status --short; awk 'length>115' claims/shao-2024.yaml | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/shao-2024.yaml` with 39 claims, and nothing is committed. All 36 quotes pass the checker.

**Text read**
- I read the PubMed Central full text (PMC11534331): main text, Methods and figure legends. I also read Supplementary file 1 (docx), tables a to f.
- No PDF was supplied, so I saw no figure images.
- The paper links no analysis code. Its toolbox is sent on request only and is described as map reconstruction.

**Claims**

| | Count |
|---|---|
| With a quote | 36 |
| Marked `inferred` (numbers only in table 1a) | 3 |
| With statistics | 25 |
| With expected values | 24 |
| With a criterion | 39 |

- **Checker:** run on the main text alone, it reports 127 values as not found, all p-values or CI bounds. With the docx text added as a second input, it reports 0 problems. The file's opening comment explains this.

**Details the paper leaves open** (readings are in the file's method blocks)
- **MARS (the spline regression):**
  - model size chosen by GCV or by 10-fold error
  - how race enters the model
  - whether a sex main effect stays in the refit
  - how the age x sex term is coded when no threshold age is given

  Each of these claims is judged on a free fit. A refit with the paper's own terms and threshold gives at most a partial reproduction.
- **Regions:** how gray and white matter are defined, which AAL labels form the lobes and the medial temporal lobe, and whether regions are limited to gray matter voxels.
- **Group maps:** the brain mask, the age-group limits (the Results and Figure 3 legend differ), whether means and SDs run over participants or voxels, and the ANOVA unit.
- **Voxel-wise models:** cluster connectivity, the analysis mask, whether T is a cluster mean or a peak, and how "majority of brain regions" is counted.
- **Others:** what the "~18%" male kw decline is measured against, whether race is a covariate in table 1f, and how voxels are pooled in Figure 3-figure supplement 1.
- **My cut-offs:** the paper gives none for partial reproduction or for "most", so I set them and labelled most of them that way in the criteria.

**Inconsistencies in the paper, noted in the file**
- The parietal and hippocampal female kw slopes, and the hippocampal CBF slopes, have confidence intervals centred on the male slopes.
- If the printed SDs are across participants, p < 0.001 is not possible for the kw and ATT sex differences in the oldest group.
- The printed equation for the age x sex model is garbled, so I used its heading and prose.

**Missing from the paper**
- **Voxel-wise claims:** they need intracranial volume and gray matter density. The paper doesn't say these, or the T1w images, were deposited.
- **60 ms ATT simulation:** it needs the raw signals or the kw model equations, and the paper gives neither.

## End of run

14 turns, 4 minutes, $1.43 at API prices, result: success.
