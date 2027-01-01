# wang-2020-ovarian · claims · run 52938706001

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50
```

```
<persisted-output>
Output too large (51.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b600dd8f-a29b-4e84-9839-0d0bf0066f73/tool-results/bu8ou9yla.txt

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

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper claims | head -40; grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{f=1;print;next} /^## /{f=0} f' docs/protocol.md; cat schemas/claims.schema.json
```

```
claims:
total 39792
drwxr-xr-x 23 runner runner  36864 Dec 31 09:24 .
drwxr-xr-x 20 runner runner   4096 Dec 31 09:36 ..
-rw-r--r--  1 runner runner  59868 Dec 31 09:24 abadchi-2020.yaml
-rw-r--r--  1 runner runner  35131 Dec 31 09:24 abramson-2023.yaml
-rw-r--r--  1 runner runner  26653 Dec 31 09:24 adams-2017.yaml
-rw-r--r--  1 runner runner  46806 Dec 31 09:24 aerts-2018.yaml
-rw-r--r--  1 runner runner  48521 Dec 31 09:24 agarwal-2018.yaml
-rw-r--r--  1 runner runner  42705 Dec 31 09:24 aimon-2019.yaml
-rw-r--r--  1 runner runner  40422 Dec 31 09:24 aksenov-2026.yaml
-rw-r--r--  1 runner runner  44238 Dec 31 09:24 alagapan-2016.yaml
-rw-r--r--  1 runner runner  45146 Dec 31 09:24 alasfour-2024.yaml
-rw-r--r--  1 runner runner  51437 Dec 31 09:24 alatorre-cruz-2022.yaml
-rw-r--r--  1 runner runner  56908 Dec 31 09:24 ali-2023.yaml
-rw-r--r--  1 runner runner  55287 Dec 31 09:24 allen-2026.yaml
-rw-r--r--  1 runner runner  43264 Dec 31 09:24 alonso-2020.yaml
-rw-r--r--  1 runner runner  42266 Dec 31 09:24 alvarez-estevez-2022.yaml
-rw-r--r--  1 runner runner  53192 Dec 31 09:24 aminoff-2015.yaml
-rw-r--r--  1 runner runner  16607 Dec 31 09:24 amjad-2025.yaml
[... 550 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,520p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n 521,1038p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; ls papers | head; grep -rl "wang-2020-ovarian\|ds003114\|pone.0237032" --include=* . 2>/dev/null | grep -v '^./.git/' | head; ls -t claims | grep -v '^dandi' | wc -l; grep -lis "supplement.*\(not supplied\|not in the text\|not under paper\|not available\|not read\)" claims/*.yaml | head -20; grep -his "supplement.*\(not supplied\|not in the text\|not under paper\|not read\)" claims/*.yaml | head -20
```

**Agent calls Bash**

```bash
grep -l "openneuro\|OPENNEURO" claims/*.yaml | head; sed -n 1,140p claims/alatorre-cruz-2022.yaml
```

```
claims/aerts-2018.yaml
claims/alatorre-cruz-2022.yaml
claims/aminoff-2015.yaml
claims/brands-2024.yaml
claims/capurro-2026.yaml
claims/cavanagh-2019.yaml
claims/dimakopoulos-2022.yaml
claims/freedberg-2020.yaml
claims/gao-2016.yaml
claims/gaston-2023.yaml
# Claims for Alatorre-Cruz et al. (2022), "Effect of
# Obesity on Arithmetic Processing in Preteens With High and Low Math Skills: An Event-Related
# Potentials Study", Frontiers in Human Neuroscience, doi:10.3389/fnhum.2022.760234, on
# OPENNEURO:ds004019.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-29,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# Text read: the full text as served by PubMed Central (PMC8960456, open access JATS), in
# paper/10.3389-fnhum.2022.760234.txt: abstract, introduction, Materials and Methods, Results,
# legends, Tables 1 to 4 and Discussion. No PDF was supplied, so the figures were not seen; every
[... 130 more lines not kept]
```

```
total 116
drwxr-xr-x  2 runner runner  4096 Dec 31 09:36 .
drwxr-xr-x 20 runner runner  4096 Dec 31 09:36 ..
-rw-r--r--  1 runner runner 15857 Dec 31 09:36 10.1371-journal.pone.0237032.supp-pone.0237032.s004.docx
-rw-r--r--  1 runner runner 16237 Dec 31 09:36 10.1371-journal.pone.0237032.supp-pone.0237032.s005.docx
-rw-r--r--  1 runner runner 15929 Dec 31 09:36 10.1371-journal.pone.0237032.supp-pone.0237032.s006.docx
-rw-r--r--  1 runner runner 16378 Dec 31 09:36 10.1371-journal.pone.0237032.supp-pone.0237032.s007.docx
-rw-r--r--  1 runner runner 43548 Dec 31 09:36 10.1371-journal.pone.0237032.txt
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
./paper/10.1371-journal.pone.0237032.txt
./targets/openneuro.json
./papers/manifest.yaml
[... 46 more lines not kept]
```

**Agent**

Supplement tables are there. Reading those and the dataset record.

**Agent calls Bash**

```bash
cat papers/datasets/wang-2020-ovarian.yaml papers/match/openneuro-ds003114.yaml; cat > $TMPDIR/d.py <<'E'
import sys,zipfile,re
import xml.etree.ElementTree as E
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
for f in sys.argv[1:]:
    print('=====',f); b=E.fromstring(zipfile.ZipFile(f).read('word/document.xml'))[0]
    for el in b:
        if el.tag==W+'tbl':
            for r in el.iter(W+'tr'): print(' | '.join(''.join(t.text or '' for t in c.iter(W+'t')) for c in r.iter(W+'tc')))
        else: print(''.join(t.text or '' for t in el.iter(W+'t')))
E
python3 -I $TMPDIR/d.py paper/*.docx
python3 -I - <<'E'
from math import sqrt
from scipy import stats as s
for n,F in(('bis',4.494),('rsfc',11.129)): print(n,s.f.sf(F,1,45), F/(F+45))
for r in(.336,-.267,-.283,.037,-.126,.527,.494,.444,.287): 
  print(r,2*s.t.sf(abs(r)*sqrt(47/(1-r*r)),47), 'partial df46',2*s.t.sf(abs(r)*sqrt(46/(1-r*r)),46))
for t in (1.882,-1.384,2.414,-2.830): print(t,2*s.t.sf(abs(t),45))
def tt(a,sa,n,b,sb,m):print(s.ttest_ind_from_stats(a,sa,n,b,sb,m))
tt(68.172,98.072,25,135.125,131.148,24);tt(6.065,3.815,25,4.968,2.341,24)
for x in((2.952,.712,2.938,.738),(2.084,.904,2.1,.887),(14.04,1.744,13.833,1.373),(12.6,1.756,12.375,1.974),(14.92,2.178,15.167,2.278),(16.56,2.694,16.333,2.078),(22.52,2.38,23.21,2.19)): tt(x[0],x[1],25,x[2],x[3],24)
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/s.py <<'E'
from math import *
def p(t,df):
    t=abs(t); c=exp(lgamma((df+1)/2)-lgamma(df/2))/sqrt(df*pi)
    n=20000; h=t/n; f=lambda x:(1+x*x/df)**(-(df+1)/2)
    s=f(0)+f(t)+sum((4 if i%2 else 2)*f(i*h) for i in range(1,n)); return 1-2*c*s*h/3
print('F',p(sqrt(4.494),45),4.494/49.494,p(sqrt(11.129),45),11.129/56.129)
for r in(.336,-.267,-.283,.037,-.126,.527,.494,.444,.287,.177,.107,-.21,.184,-.071):
    g=lambda d:round(p(r*sqrt(d/(1-r*r)),d),4); print(r,'zero-order',g(47),'partial',g(46),'2cov',g(45))
for t in(1.882,-1.384,2.414,-2.83,-1.431,-2.872,.922):print(t,round(p(t,45),4))
for n,a,sa,b,sb in[('prog',68.172,98.072,135.125,131.148),('e2',6.065,3.815,4.968,2.341),('PA',2.952,.712,2.938,.738),('NA',2.084,.904,2.1,.887),('BASr',14.04,1.744,13.833,1.373),('BASd',12.6,1.756,12.375,1.974),('BASf',14.92,2.178,15.167,2.278),('BIS',16.56,2.694,16.333,2.078),('age',22.52,2.38,23.21,2.19)]:
    v=(24*sa*sa+23*sb*sb)/47; t=(b-a)/sqrt(v*(1/25+1/24)); w=(b-a)/sqrt(sa*sa/25+sb*sb/24); print(n,'t',round(t,3),'p',round(p(t,47),3),'d',round((b-a)/sqrt(v),3),'welch t',round(w,3))
for n,s0,a,sa,b,sb in[('prog',0,68.172,98.072,135.125,131.148),('e2',0,6.065,3.815,4.968,2.341)]:
    m=(25*a+24*b)/49; print(n,'overall',m,sqrt((24*sa**2+23*sb**2+25*(a-m)**2+24*(b-m)**2)/48))
E
python3 $TMPDIR/s.py; ls papers/match | wc -l; curl -sS -m 40 -H 'content-type: application/json' https://openneuro.org/crn/graphql -d '{"query":"{dataset(id:\"ds003114\"){latestSnapshot{tag readme description{Name}}}}"}' | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > claims/wang-2020-ovarian.yaml <<'E'
# Claims for Wang, Zhuang, Fu, Lei, Fan & Zhang (2020), "How ovarian hormones influence the
# behavioral activation and inhibition system through the dopamine pathway", PLoS ONE 15(8),
# e0237032, doi:10.1371/journal.pone.0237032, on OPENNEURO:ds003114.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# Text read: the full text of the published article as served by PubMed Central (PMC7425921, JATS),
# in paper/10.1371-journal.pone.0237032.txt, with Tables 1 to 5 and all legends; and the four
# supplementary tables S1 to S4 (docx). No PDF and no images were supplied, so Figs 1 to 4 and
# S1 to S3 Figs were not seen; only their legends were read. Every number below is printed in the
# text, a table or a supplementary table.
# Code read: none. The paper links no analysis code. It names DPABI V3.2, SPM8, SPSS 19.0 and
# PROCESS (Model 1).
# The dataset's title and README were read (they cite this paper); its files were not looked at.
#
# DATA THE PAPER USED. 53 healthy right-handed women, 19 to 28 years; two excluded for head motion
# (2.5 mm or more, or 2.5 degrees or more) and two for a cycle longer than 30 days. 49 analysed, each
# scanned once, 25 in the late follicular phase (FP) and 24 in the mid-luteal phase (LP), between
# subjects. Per participant: age; menstrual phase group; salivary estradiol (E2) and progesterone
# (PROG) in pg/ml; PANAS positive (PA) and negative (NA) affect, each the mean of 10 items rated 1
# to 5; BIS/BAS scale, items rated 1 to 4 and summed (BIS 5 items, BAS-reward responsiveness 4,
# BAS drive 4, BAS-fun seeking 5); a T1 image; one eyes-open resting-state fMRI run of about
# 8 minutes (TR 2 s, 33 slices, 3 x 3 x 3.5 mm voxels), first ten TRs discarded.
#
# SHARED IMAGING METHOD, cited by the criteria (Methods, Preprocessing; Whole brain
# resting-state functional connectivity analysis). In the order given: slice timing correction;
# realignment; T1 coregistered to the mean functional image and segmented; regression of the
# Friston 24 motion parameters, white matter and CSF signals, and linear and quadratic trends;
# smoothing at 4 mm FWHM; temporal filter 0.001 to 0.08 Hz. Seeds are spheres of 6 mm radius at
# MNI (0, -15, -12) for the VTA, (12, -12, -12) for the right SN and (-12, -12, -12) for the left
# SN. Seed-to-whole-brain connectivity (RSFC) maps per participant go to SPM8, separately per seed.
# "Regression": separate voxelwise regressions of each seed's maps on each BIS/BAS subscale,
# PROG and E2, over all 49 participants ignoring group, with age as covariate. Results at cluster
# level, family-wise error (FWE) corrected p < 0.05. Regions named with the AAL template.
#
# SHARED LOCATION RULE. The paper gives no rule for calling a cluster the same as one of its own.
# Using its own ROI radius, a cluster is "at" a printed location when it is significant, has the
# printed sign, and has a voxel within 6 mm of a printed peak of that cluster. This rule is the
# reader's, not the paper's, and is recorded as such. Cluster size k and peak T are reported
# beside the printed ones but not judged, as they depend on the open details below.
#
# DETAILS THE PAPER LEAVES OPEN, with the readings its text allows.
# O1. Cluster-forming threshold. Not stated. Readings are (a) voxel p < 0.001 uncorrected,
#     one-sided, and (b) voxel p < 0.005 uncorrected. The smallest printed peak is T = 3.41, above
#     the one-sided 0.001 limit for 46 degrees of freedom (about 3.28), so (a) is compatible with the
#     tables; it is also the usual SPM choice and the one best supported.
# O2. Normalisation. No step to MNI space is described, though all coordinates are MNI. Readings
#     are (a) the deformation from the T1 segmentation the Methods describe, applied to the
#     functional images, and (b) DARTEL, or (c) an EPI template, both offered by DPABI. (a) needs
#     no step the text does not name. All printed peaks are multiples of 3 mm, which points to a
#     3 mm isotropic grid. The place of this step in the order is not given either.
# O3. Covariates of the hormone analyses. Methods name age for the voxelwise regressions. Results
#     (Hormone assays) say E2 and PROG were "each other's control variable" in the behavioral and
#     neural correlation analyses. Readings for a voxelwise hormone regression are (a) age and the
#     other hormone, and (b) age alone. For a Pearson correlation with a hormone they are (a) partial,
#     controlling for the other hormone, and (b) zero-order. The printed r and p can be compared
#     (zero-order has 47 degrees of freedom, partial 46). In Table 3, r = 0.177 with p = 0.229,
#     r = 0.037 with p = 0.802 and the PROG with BIS value r = -0.126 with p = 0.395 fit the partial
#     form; E2 with PROG and the scale with scale values fit the zero-order form; PROG with BAS drive
#     (r = -0.267, p = 0.061) fits neither exactly. The VTA-OFC value (r = -0.283, p = 0.049) fits
#     the zero-order form.
# O4. ROI-to-ROI connectivity. Methods say the strength was extracted from the individual RSFC maps
#     in 6 mm spheres; Results say Fisher Z-transformed correlations between BOLD signals of ROI
#     pairs. Readings are (a) the mean of the seed's Fisher Z map over the target sphere, and (b)
#     the Fisher Z of the correlation of the two spheres' mean time series.
# O5. Whether whole-brain maps were Fisher Z transformed is not said for the voxelwise step. The Z
#     map is a standard choice, and the ROI step names it.
# O6. Filter band. 0.001 to 0.08 Hz is printed and is followed. 0.01 to 0.08 Hz is the more usual
#     band; it is shown as a variant only.
# O7. Not stated and treated as standard choices, to be recorded: slice timing reference,
#     definition of the white matter and CSF masks, analysis mask, and no global signal regression
#     (none is mentioned).
#
# MODERATION MODEL (Methods, Behavioral inhibition and activation scale; S1 to S4 Tables). PROCESS
# Model 1 is the linear regression Y = E2 + PROG + E2 x PROG with intercept. The printed degrees
# of freedom (1,45 with N = 49) leave no room for a covariate such as age. The printed E2
# coefficient equals the conditional effect at PROG = 0, so the predictors were not centred.
# Conditional effects of E2 are given at PROG = 7.210 (labelled -1 SD), 100.965 (the mean), 220.105
# (+1 SD) and 339.244 (+2 SD). Mean minus 1 SD would be about -18, so 7.210 is not that value; it is
# used as printed. The text's "higher" PROG levels are the +2 SD row and its "low" levels the 7.210
# row. The printed intervals of S2 Table equal the ordinary t intervals; the 5000 bootstrap samples
# do not enter the F, t and p values judged here.
#
# INCONSISTENCIES IN THE TEXT, noted for the author.
# - Group t-tests are printed with "2,47" degrees of freedom; the values are Student t-tests
#   with 47. The printed Cohen's d equals 2t divided by the square root of 47. t values are
#   printed without their sign.
# - Partial eta squared is printed as 0.557 and 0.856 for the two interactions; F(1,45) of 4.494
#   and 11.129 give 0.091 and 0.198. The printed values are not used.
# - The abstract and Discussion say E2 was positively or negatively correlated with BIS in women
#   with high or low PROG; Results say "tended", with p = 0.066 and 0.170. Results are followed.
# - S4 Table repeats the intervals of S2 Table in its first three rows, and its +1 SD effect (0.001,
#   SE 0.008) does not give its t (0.922). S3 Table prints the interaction as t = 3.336, whose
#   square is the F of the text (11.129).
# - Results place the hormone clusters in "the frontal and parietal lobe"; Table 4 also lists
#   temporal and occipital clusters.
#
# NOT CLAIMED: the exclusions (method), the scale's reliability (not reported), and the Discussion's
# interpretations about dopamine release, which the paper says it did not measure.
schema_version: 2
paper: doi:10.1371/journal.pone.0237032
claims:
- id: demographics-age-no-difference
  statement: Age does not differ between the late FP group (25 women, mean 22.52 years) and the
    mid-LP group (24 women, mean 23.21 years).
  source: Results, Demographics, paragraph 1
  quote: Age did not differ significantly between the two menstrual phase groups
  statistics:
  - test: independent t-test
    statistic: t(2,47) = 1.052, Cohen's d = 0.307
    p: 0.297
    n: 25 late FP and 24 mid-LP women
  criterion: A claim of absence, judged on the paper's test, an independent t-test of age between
    the groups (Results, Demographics), at p < .05 (Methods, Behavioral inhibition and activation
    scale). The 47 degrees of freedom are those of the equal-variance test. Reproduced when p is
    0.05 or more, not reproduced when it is below. The group sizes, means and Cohen's d are given
    either way.
- id: fig1-prog-higher-in-lp
  statement: Progesterone is higher in the mid-LP group than in the late FP group (mean 135.125
    against 68.172 pg/ml).
  source: Results, Hormone assays, paragraph 1; Table 1; Fig 1
  quote: An independent t -test revealed significant higher PROG levels in the mid-LP group than in
    the late FP group
  statistics:
  - test: independent t-test
    statistic: t(2,47) = 2.029, Cohen's d = 0.592
    p: 0.048
    n: 25 late FP and 24 mid-LP women
  expected:
  - quantity: mean PROG, late FP
    value: 68.172
    tolerance: 6.817
    unit: pg/ml
  - quantity: mean PROG, mid-LP
    value: 135.125
    tolerance: 13.513
    unit: pg/ml
  criterion: Independent t-test of PROG between the groups (Methods, Hormone assays), equal
    variances as the 47 degrees of freedom imply, at p < .05. Reproduced when both means are within
    tolerance and mid-LP is higher with p < 0.05. Partially reproduced when mid-LP is significantly
    higher but a mean is outside tolerance, or both means are within tolerance but p is 0.05 or
    more.
- id: fig1-e2-similar
  statement: Estradiol levels are similar in the two groups (mean 6.065 pg/ml in the late FP, 4.968
    pg/ml in the mid-LP).
  source: Results, Hormone assays, paragraph 1; Table 1; Fig 1
  quote: E2 levels were similar between these two groups
  statistics:
  - test: independent t-test
    statistic: t(2,47) = 1.207, Cohen's d = 0.352
    p: 0.233
    n: 25 late FP and 24 mid-LP women
  criterion: A claim of absence, judged on the paper's independent t-test of E2 between the groups
    (Methods, Hormone assays), equal variances as the 47 degrees of freedom imply, at p < .05.
    Reproduced when p is 0.05 or more, not reproduced when it is below. The means (printed 6.065 and
    4.968 pg/ml) and Cohen's d are given either way.
- id: tab3-e2-prog-correlated
  statement: Estradiol and progesterone levels are positively correlated across the 49 women (r =
    0.336).
  source: Results, Hormone assays, paragraph 1; Table 3
  quote: Furthermore, we found E2 levels were positive correlated with PROG ( r = 0.336, p = 0.018
  statistics:
  - test: Pearson correlation
    statistic: r = 0.336
    p: 0.018
    n: 49 women
  expected:
    quantity: Pearson r between E2 and PROG
    value: 0.336
    tolerance: 0.034
  criterion: Pearson correlation of E2 with PROG over all participants (Methods, Hormone assays, and
    Behavioral inhibition and activation scale), uncorrected (Table 3 footnote). Reproduced when r
    is within tolerance and p < 0.05. Partially reproduced when r is positive with p < 0.05 but
    outside tolerance.
- id: panas-no-difference
  statement: Positive and negative affect do not differ between the late FP and mid-LP groups.
  source: Results, PANAS, paragraph 1
  quote: No difference was observed between the late FP group and mid-LP group in PA
  statistics:
  - about: positive affect
    test: independent t-test
    statistic: t(2,47) = 0.070, Cohen's d = 0.020
    p: 0.944
    n: 25 late FP and 24 mid-LP women
  - about: negative affect
    test: independent t-test
    statistic: t(2,47) = 0.063, Cohen's d = 0.018
    p: 0.95
    n: 25 late FP and 24 mid-LP women
  criterion: A claim of absence, judged on the paper's independent t-tests (Methods, Positive affect
    and negative affect schedule) of each participant's mean over the 10 PA items and over the 10 NA
    items, at p < .05, uncorrected. Reproduced when neither differs, not reproduced when either
    does. Group means (printed PA 2.952 and 2.938, NA 2.084 and 2.100) and Cohen's d are given
    either way.
- id: tab2-bisbas-no-group-difference
  statement: None of the four BIS/BAS subscales differs between the late FP and mid-LP groups.
  source: Results, BIS/BAS scoring, paragraph 1; Table 2
  quote: There was no difference between the late FP group and the mid-LP group on any of the BIS/BAS
    subscales
  statistics:
  - about: BAS-reward responsiveness
    test: independent t-test
    statistic: t(2,47) = 0.460, Cohen's d = 0.134
    p: 0.648
    n: 25 late FP and 24 mid-LP women
  - about: BAS drive
    test: independent t-test
    statistic: t(2,47) = 0.422, Cohen's d = 0.123
    p: 0.675
    n: 25 late FP and 24 mid-LP women
  - about: BAS-fun seeking
    test: independent t-test
    statistic: t(2,47) = 0.388, Cohen's d = 0.113
    p: 0.7
    n: 25 late FP and 24 mid-LP women
  - about: BIS
    test: independent t-test
    statistic: t(2,47) = 0.329, Cohen's d = 0.096
    p: 0.744
    n: 25 late FP and 24 mid-LP women
  criterion: A claim of absence, judged on the paper's independent t-test on each subscale's summed
    score (Methods, Behavioral inhibition and activation scale), at p < .05, uncorrected. Reproduced
    when none of the four differs, not reproduced when any does. Group means and SDs are given
    beside Table 2, with Cohen's d.
- id: tab3-subscale-intercorrelations
  statement: The three BAS subscales correlate positively with one another (r = 0.444 to 0.527),
    and BIS correlates positively with BAS-reward responsiveness (r = 0.287) but not with BAS
    drive or BAS-fun seeking.
  source: Table 3
  inferred: Read from the values and significance marks of Table 3. No sentence of the Results
    states the correlations among the subscales.
  statistics:
  - about: BAS-reward responsiveness with BAS drive
    test: Pearson correlation
    statistic: r = .494
    p: 0
    n: 49 women
  - about: BAS-reward responsiveness with BAS-fun seeking
    test: Pearson correlation
    statistic: r = .527
    p: 0
    n: 49 women
  - about: BAS drive with BAS-fun seeking
    test: Pearson correlation
    statistic: r = .444
    p: 0.001
    n: 49 women
  - about: BIS with BAS-reward responsiveness
    test: Pearson correlation
    statistic: r = .287
    p: 0.046
    n: 49 women
  - about: BIS with BAS drive
    test: Pearson correlation
    statistic: r = -.126
    p: 0.388
    n: 49 women
  - about: BIS with BAS-fun seeking
    test: Pearson correlation
    statistic: r = .107
    p: 0.464
    n: 49 women
  expected:
  - quantity: r, BAS-reward responsiveness with BAS drive
    value: 0.494
    tolerance: 0.049
  - quantity: r, BAS-reward responsiveness with BAS-fun seeking
    value: 0.527
    tolerance: 0.053
  - quantity: r, BAS drive with BAS-fun seeking
    value: 0.444
    tolerance: 0.044
  - quantity: r, BIS with BAS-reward responsiveness
    value: 0.287
    tolerance: 0.029
  criterion: Pearson correlations over all participants, significant at uncorrected p < 0.05 (Table
    3 footnote). Reproduced when the four expected correlations are within tolerance and
    significant, and BIS with BAS drive and BIS with BAS-fun seeking are not significant. Partially
    reproduced when the pattern of significance holds for at least four of the six pairs.
- id: tab3-prog-bas-drive-trend
  statement: Progesterone shows a trend towards a negative correlation with BAS drive scores (r =
    -0.267, p = 0.061, uncorrected).
  source: Results, Correlations between hormone levels and BIS/BAS, paragraph 1; Table 3
  quote: There was a trend of negative correlation between PROG levels and BAS drive scores ( r =
    -0.267, p = 0.061, uncorrected)
  statistics:
  - test: Pearson correlation
    statistic: r = -0.267
    p: 0.061
    n: 49 women
  expected:
    quantity: r between PROG and BAS drive
    value: -0.267
    tolerance: 0.027
  criterion: Pearson correlation over all participants ignoring group (Methods, Behavioral
    inhibition and activation scale), uncorrected. Whether E2 was controlled is open (O3 in the
    opening comment); the readings are (a) partial, controlling for E2, as Results, Hormone assays
    says, and (b) zero-order. The paper does not define a trend; it uses the word for p = 0.061,
    above its threshold of .05. Reproduced when, under either reading, r is within tolerance.
    Partially reproduced when r is negative with p < 0.10 but outside tolerance under both. The
    limit of 0.10 is the reader's, not the paper's. The p-value is reported, and whether it falls
    below 0.05.
- id: tab3-no-other-hormone-correlations
  statement: Apart from the trend for progesterone with BAS drive, neither hormone correlates with any
    BIS/BAS subscale.
  source: Results, Correlations between hormone levels and BIS/BAS, paragraph 1; Table 3
  quote: no other correlations were found between ovarian hormones and BIS/BAS
  statistics:
  - about: E2 with BAS-reward responsiveness
    test: Pearson correlation
    statistic: r = -.009
    p: 0.953
    n: 49 women
  - about: E2 with BAS drive
    test: Pearson correlation
    statistic: r = .039
    p: 0.792
    n: 49 women
  - about: E2 with BAS-fun seeking
    test: Pearson correlation
    statistic: r = .177
    p: 0.229
    n: 49 women
  - about: E2 with BIS
    test: Pearson correlation
    statistic: r = .037
    p: 0.802
    n: 49 women
  - about: PROG with BAS-reward responsiveness
    test: Pearson correlation
    statistic: r = -.071
    p: 0.632
    n: 49 women
  - about: PROG with BAS-fun seeking
    test: Pearson correlation
    statistic: r = .036
    p: 0.81
    n: 49 women
  - about: PROG with BIS
    test: Pearson correlation
    statistic: r = -.126
    p: 0.395
    n: 49 women
  criterion: A claim of absence, judged on the paper's Pearson correlations over all participants, at
    uncorrected p < 0.05 (Table 3 footnote), for the seven pairs other than PROG with BAS drive.
    Results, Hormone assays says each hormone was controlled for the other, and the printed p-values
    fit that (O3 in the opening comment), so the partial correlation is the paper's test; the
    zero-order one is shown as a variant. Reproduced when none of the seven is significant, not
    reproduced when any is. All r values are given beside Table 3.
- id: fig2-prog-moderates-e2-bis
  statement: Progesterone moderates the relation between estradiol and BIS scores, a significant
    E2 by PROG interaction with a positive coefficient.
  source: Results, Correlations between hormone levels and BIS/BAS, paragraph 2; Fig 2; S1 Table
  quote: The moderating analysis revealed a moderating effect of PROG, F 1,45 = 4.494, p = 0.040
  statistics:
  - test: PROCESS Model 1 moderation, E2 x PROG interaction
    statistic: F(1,45) = 4.494
    p: 0.04
    n: 49 women
  expected:
  - quantity: F(1,45) of the E2 x PROG interaction on BIS
    value: 4.494
    tolerance: 0.449
  - quantity: E2 coefficient (effect of E2 at PROG = 0)
    value: -0.245
    tolerance: 0.025
    unit: BIS points per pg/ml
  criterion: The moderation model of the opening comment with BIS as outcome (Methods, Behavioral
    inhibition and activation scale; S1 Table), all participants, no covariate, uncentred, at
    p < .05. Reproduced when the interaction is positive with p < 0.05 and both expected values are
    within tolerance. Partially reproduced when the interaction is positive with p < 0.05 but a
    value is outside tolerance. The interaction coefficient (printed 0.002) is reported.
- id: fig2-conditional-e2-bis-tendencies
  statement: The conditional effect of estradiol on BIS tends to be positive when progesterone is
    high (p = 0.066) and tends to be negative when it is low (p = 0.170); neither is significant.
  source: Results, Correlations between hormone levels and BIS/BAS, paragraph 2; Fig 2; S2 Table
  quote: With higher PROG levels, the conditional effect of E2 on BIS scores tended to be positive (
    t 1,45 = 1.882, p = 0.066), but conditional effect tended to be negative when PROG levels were
    low ( t 1,45 = -1.384, p = 0.170)
  statistics:
  - about: effect of E2 at high PROG (339.244 pg/ml, +2 SD in S2 Table)
    test: PROCESS Model 1 conditional effect
    statistic: t(1,45) = 1.882
    p: 0.066
    n: 49 women
  - about: effect of E2 at low PROG (7.210 pg/ml, labelled -1 SD in S2 Table)
    test: PROCESS Model 1 conditional effect
    statistic: t(1,45) = -1.384
    p: 0.17
    n: 49 women
  expected:
  - quantity: conditional effect of E2 on BIS at PROG = 339.244 pg/ml
    value: 0.365
    tolerance: 0.037
    unit: BIS points per pg/ml
  - quantity: conditional effect of E2 on BIS at PROG = 7.210 pg/ml
    value: -0.232
    tolerance: 0.023
    unit: BIS points per pg/ml
  depends_on:
  - fig2-prog-moderates-e2-bis
  criterion: Conditional effects of E2 from the same model, at the PROG values printed in S2 Table.
    Reproduced when both effects are within tolerance. Partially reproduced when the effect is
    positive at 339.244 and negative at 7.210 but a value is outside tolerance. The t and p values
    are reported, and whether either effect reaches p < 0.05, since the paper calls both
    tendencies. Fig 2's legend describes the same result as PROG above and below its mean; how the
    figure's lines were drawn is not needed here.
- id: no-other-bisbas-moderation
  statement: Progesterone does not moderate the relation between estradiol and any BAS subscale.
  source: Results, Correlations between hormone levels and BIS/BAS, paragraph 2
  quote: No other moderating effects were found.
  criterion: A claim of absence. The paper prints no values for these tests. The sentence closes the
    paragraph on BIS/BAS, so it is read as the same moderation model (opening comment) with each of
    the three BAS subscales as outcome, at p < .05, uncorrected (Methods, Behavioral inhibition and
    activation scale). Reproduced when none of the three interactions is significant, not
    reproduced when any is. F and p are given for each.
- id: rsfc-no-group-difference
  statement: Whole-brain connectivity of the VTA and of the left and right SN does not differ
    between the late FP and mid-LP groups after FWE correction.
  source: Results, Group effects based on the menstrual cycle, paragraph 1
  quote: No significant different activation of brain regions were found between late FP and mid-LP
    groups after FWE correction in the RSFC analyses of VTA or bilateral SN.
  criterion: A claim of absence, judged on the paper's test, an independent t-test of the two groups
    on the RSFC maps of each seed (Methods, Whole brain resting-state functional connectivity
    analysis), both directions, cluster-level FWE p < 0.05, with the shared imaging method. The
    left and right SN are separate seeds (S1 Fig legend). The cluster-forming threshold is open
    (O1), and the best supported reading, voxel p < 0.001, is adopted for the judgement as an
    assumption, with p < 0.005 shown. Whether age was a covariate is open, as "these analyses" in
    the Methods can cover the t-test or only the regressions; both are run. Reproduced when no
    cluster is significant for any seed, not reproduced when one is, and resting on an assumption
    when the readings differ. The largest cluster and its corrected p are given per seed.
- id: tab4-prog-rsn-parietal-positive
  statement: Higher progesterone goes with stronger connectivity between the right SN and a right
    parietal cluster (postcentral gyrus and inferior parietal lobe).
  source: Results, Ovarian hormones, paragraph 1; Table 4; S2 Fig, panel C
  quote: Increased correlated coupling between the SN with inferior parietal lobe was associated
    with higher PROG levels.
  statistics:
  - about: right SN cluster, k = 83, peaks at (39, -42, 69) and (36, -42, 45)
    test: voxelwise regression, cluster level
    statistic: T = 4.42 and T = 4.46
    p: 0.003
    corrected: FWE, cluster level
    n: 49 women
  criterion: Regression of the right SN maps on PROG with the shared imaging method, positive
    contrast, cluster-level FWE p < 0.05. Covariates are open (O3), age and E2 or age alone; the
    cluster-forming threshold is open (O1); normalisation is open (O2). Reproduced when a
    significant positive cluster lies at one of the two printed peaks by the shared location rule.
    Partially reproduced when a significant positive cluster lies in the right postcentral gyrus or
    right inferior parietal lobe of the AAL template but not at a printed peak. Not reproduced
    otherwise.
- id: tab4-e2-vta-ifg-negative
  statement: Higher estradiol goes with weaker connectivity between the VTA and a right cluster in
    the inferior frontal gyrus, extending to one the table labels superior temporal gyrus.
  source: Results, Ovarian hormones, paragraph 1; Table 4; S2 Fig, panel A
  quote: a significant negative relationship was observed between E2 levels and RSFC between the VTA
    and the inferior frontal gyrus
  statistics:
  - about: VTA cluster, k = 71, peaks at (51, 12, 15) and (57, 12, 33)
    test: voxelwise regression, cluster level
    statistic: T = 4.55 and T = 4.25
    p: 0.007
    corrected: FWE, cluster level
    n: 49 women
  criterion: Regression of the VTA maps on E2 with the shared imaging method, negative contrast,
    cluster-level FWE p < 0.05. Covariates are open (O3), age and PROG or age alone; the
    cluster-forming threshold is open (O1); normalisation is open (O2). Reproduced when a
    significant negative cluster lies at one of the two printed peaks by the shared location rule.
    Partially reproduced when a significant negative cluster lies in the right inferior frontal
    gyrus of the AAL template but not at a printed peak. Not reproduced otherwise.
- id: tab4-e2-rsn-negative
  statement: Higher estradiol goes with weaker connectivity between the right SN and four clusters,
    in the left superior and inferior parietal lobe, the left inferior occipital and temporal gyri,
    the right inferior parietal lobe and the right inferior temporal gyrus.
  source: Table 4; S2 Fig, panel B
  quote: (B) Maps (sagittal, coronal, axial) of negative correlations between E2 and right SN
    pathways
  statistics:
  - about: left parietal, k = 94, peaks at (-21, -72, 57) and (-21, -63, 54)
    test: voxelwise regression, cluster level
    statistic: T = 5.54 and T = 4.16
    p: 0.002
    corrected: FWE, cluster level
    n: 49 women
  - about: left occipital and temporal, k = 323, peaks at (-45, -66, -12) and (-48, -60, -6)
    test: voxelwise regression, cluster level
    statistic: T = 4.94 and T = 4.23
    p: 0
    corrected: FWE, cluster level
    n: 49 women
  - about: right inferior parietal lobe, k = 147, peak at (36, -42, 45)
    test: voxelwise regression, cluster level
    statistic: T = 4.66
    p: 0
    corrected: FWE, cluster level
    n: 49 women
  - about: right inferior temporal gyrus, k = 66, peak at (57, -51, -12)
    test: voxelwise regression, cluster level
    statistic: T = 4.39
    p: 0.011
    corrected: FWE, cluster level
    n: 49 women
  criterion: Regression of the right SN maps on E2 with the shared imaging method, negative
    contrast, cluster-level FWE p < 0.05. Covariates are open (O3), age and PROG or age alone; the
    cluster-forming threshold is open (O1); normalisation is open (O2). A printed cluster is found
    when a significant negative cluster lies at one of its peaks by the shared location rule.
    Reproduced when all four are found, partially reproduced when one to three are, not reproduced
    when none is.
- id: tab4-opposite-hormone-parietal
  statement: The two hormones relate in opposite directions to connectivity between the midbrain
    seeds and frontal and parietal areas; in the table the right SN's connectivity with the same
    right inferior parietal peak rises with progesterone and falls with estradiol.
  source: Discussion, paragraph 2; Table 4
  quote: whole-brain analyses also found an opposite RSFC between the VTA/SN and the fronto-pairetal
    areas when respectively correlated to E2 and PROG levels
  depends_on:
  - tab4-prog-rsn-parietal-positive
  - tab4-e2-rsn-negative
  criterion: The paper makes no direct comparison of the two hormones; the statement rests on Table
    4, where the peak (36, -42, 45) appears for the right SN with PROG (T = 4.46, positive) and with
    E2 (T = 4.66, negative). Same maps, regressions and open details as the two claims it depends
    on. Reproduced when a significant positive cluster for PROG and a significant negative cluster
    for E2 both lie at that peak by the shared location rule. Partially reproduced when the two
    effects at that voxel have the printed signs but only one has a significant cluster there. Not
    reproduced otherwise.
- id: tab5-bas-drive-vta-reward
  statement: Higher BAS drive scores go with stronger connectivity between the VTA and reward-related
    regions, in one medial frontal cluster (orbitofrontal cortex, anterior cingulate, medial
    superior frontal gyrus) and one right striatal cluster (putamen, nucleus accumbens, caudate).
  source: Results, BIA/BAS, paragraph 1; Table 5; S3 Fig, panel A
  quote: The BAS drive scores were found significantly correlated with the RSFC strength between VTA
    and nodes of the reward related brain regions including OFC, anterior cingulate cortex (ACC),
    medial prefrontal cortex (mPFC), dorsal striatum, and NAc.
  statistics:
  - about: medial frontal cluster, k = 114, peaks at (-3, 51, -6), (0, 42, 6) and (0, 54, 6)
    test: voxelwise regression, cluster level
    statistic: T = 4.74, T = 4.33 and T = 3.78
    p: 0
    corrected: FWE, cluster level
    n: 49 women
  - about: striatal cluster, k = 52, peaks at (18, 18, -12), (9, 15, -18) and (18, 27, -6)
    test: voxelwise regression, cluster level
    statistic: T = 4.10, T = 4.05 and T = 3.97
    p: 0.045
    corrected: FWE, cluster level
    n: 49 women
  criterion: Regression of the VTA maps on BAS drive with age as covariate and the shared imaging
    method, positive contrast, cluster-level FWE p < 0.05. The cluster-forming threshold (O1) and
    normalisation (O2) are open. A printed cluster is found when a significant positive cluster
    lies at one of its peaks by the shared location rule. Reproduced when both are found, partially
    reproduced when one is, not reproduced when neither is.
- id: tab5-bas-reward-rsn-negative
  statement: Higher BAS-reward responsiveness goes with weaker connectivity between the right SN
    and prefrontal clusters the text calls dlPFC (left superior, medial superior and inferior
    frontal gyri), and a right cerebellar cluster.
  source: Results, BIA/BAS, paragraph 1; Table 5; S3 Fig, panel B
  quote: Meanwhile, negative correlations with the BAS-reward responsiveness were observed between
    the right SN and the dlPFC.
  statistics:
  - about: left superior frontal, k = 47, peaks at (-6, 42, 54) and (-21, 36, 51)
    test: voxelwise regression, cluster level
    statistic: T = 5.76 and T = 3.41
    p: 0.044
    corrected: FWE, cluster level
    n: 49 women
  - about: right cerebellum, k = 55, peak at (6, -51, -48)
    test: voxelwise regression, cluster level
    statistic: T = 5.42
    p: 0.022
    corrected: FWE, cluster level
    n: 49 women
  - about: left inferior frontal gyrus, k = 47, peak at (-54, 33, 6)
    test: voxelwise regression, cluster level
    statistic: T = 4.93
    p: 0.044
    corrected: FWE, cluster level
    n: 49 women
  - about: left superior frontal, BA 10, k = 87, peaks at (-12, 57, 24) and (-15, 60, 0)
    test: voxelwise regression, cluster level
    statistic: T = 4.66 and T = 4.32
    p: 0.002
    corrected: FWE, cluster level
    n: 49 women
  criterion: Regression of the right SN maps on BAS-reward responsiveness with age as covariate and
    the shared imaging method, negative contrast, cluster-level FWE p < 0.05. The cluster-forming
    threshold (O1) and normalisation (O2) are open. The text does not say which of the three frontal
    clusters it calls dlPFC, so all three count. A printed cluster is found when a significant
    negative cluster lies at one of its peaks by the shared location rule. Reproduced when all four
    are found, partially reproduced when at least one frontal cluster is, not reproduced otherwise.
- id: tab5-bis-rsn-dlpfc-positive
  statement: Higher BIS scores go with stronger connectivity between the right SN and the right
    dlPFC (middle frontal gyrus).
  source: Results, BIA/BAS, paragraph 1; Table 5; S3 Fig, panel C
  quote: For the BIS, increased correlated coupling between the right SN and dlPFC were associated
    with higher BIS scores
  statistics:
  - about: right middle frontal gyrus, k = 53, peaks at (45, 42, 27) and (33, 45, 39)
    test: voxelwise regression, cluster level
    statistic: T = 4.43 and T = 4.01
    p: 0.027
    corrected: FWE, cluster level
    n: 49 women
  criterion: Regression of the right SN maps on BIS with age as covariate and the shared imaging
    method, positive contrast, cluster-level FWE p < 0.05. The cluster-forming threshold (O1) and
    normalisation (O2) are open. Reproduced when a significant positive cluster lies at one of the
    two printed peaks by the shared location rule. Partially reproduced when a significant positive
    cluster lies in the right middle frontal gyrus of the AAL template but not at a printed peak.
    Not reproduced otherwise.
- id: tab5-bis-rsn-thalamus-putamen
  statement: Higher BIS scores also go with stronger connectivity between the right SN and a right
    cluster in the thalamus and putamen.
  source: Table 5, Positive correlations with BIS; S3 Fig, panel C
  inferred: Read from the first cluster listed under BIS in Table 5. The Results sentence on BIS
    names only the dlPFC.
  statistics:
  - about: right thalamus and putamen, k = 54, peaks at (21, -15, 12) and (21, -3, 12)
    test: voxelwise regression, cluster level
    statistic: T = 5.24 and T = 4.02
    p: 0.025
    corrected: FWE, cluster level
    n: 49 women
  criterion: Same regression, contrast, threshold and open details (O1, O2) as
    tab5-bis-rsn-dlpfc-positive. Reproduced when a significant positive cluster lies at one of the
    two printed peaks by the shared location rule. Partially reproduced when a significant positive
    cluster lies in the right thalamus or right putamen of the AAL template but not at a printed
    peak. Not reproduced otherwise.
- id: bas-vta-bis-sn-dissociation
  statement: BAS is related to the VTA pathway (nucleus accumbens and OFC) and BIS to the SN-dlPFC
    pathway.
  source: Discussion, paragraph 1; Table 5
  quote: On the brain level, we found BAS was more related with the VTA-NAc pathway, and also included
    other brain reward regions like OFC. Meanwhile, the BIS was more associated with the SN-dlPFC
    pathway.
  depends_on:
  - tab5-bas-drive-vta-reward
  - tab5-bis-rsn-dlpfc-positive
  criterion: The paper tests no difference between the seeds or between the scales; "more" rests
    on which regressions gave clusters in Table 5. There, BAS drive has clusters for the VTA only
    and BIS for the right SN only (BAS-reward responsiveness also has negative ones for the right
    SN). Reproduced when both claims it depends on are reproduced and, by the same regressions and
    cluster-level FWE p < 0.05, BAS drive has no significant cluster for either SN seed and BIS has
    none for the VTA. Partially reproduced when both claims it depends on are at least partially
    reproduced but the rest does not hold. Not reproduced otherwise. The open details are those of
    the claims it depends on.
- id: fig3-prog-vta-ofc-negative
  statement: Higher progesterone goes with weaker connectivity between the VTA and the left OFC ROIs
    (r = -0.283).
  source: Results, BIA/BAS, paragraph 2; Fig 3B
  quote: We found a negative correlation between PROG levels and the VTA-OFC pair ( r = -0.283, p =
    0.049)
  statistics:
  - test: Pearson correlation
    statistic: r = -0.283
    p: 0.049
    n: 49 women
  expected:
    quantity: r between PROG and VTA-OFC Fisher Z connectivity
    value: -0.283
    tolerance: 0.028
  criterion: Pearson correlation over all participants of PROG with the connectivity of the VTA
    sphere (0, -15, -12) and the left OFC sphere (-3, 51, -6), both of 6 mm radius (Methods,
    Region-of-interest resting-state functional connectivity analyses; Fig 3 legend), after the
    shared preprocessing, uncorrected at p < .05. The coordinates are printed, so no cluster needs to
    be found first. How the pair's strength was taken is open (O4), whether E2 was controlled is
    open (O3, partial as Results, Hormone assays says, or zero-order as the printed p fits), and
    normalisation is open (O2). Reproduced when r is within tolerance and p < 0.05. Partially
    reproduced when r is negative with p < 0.05 but outside tolerance, or within tolerance with p
    of 0.05 or more. Not reproduced otherwise.
- id: fig4-prog-moderates-e2-sn-dlpfc
  statement: Progesterone moderates the relation between estradiol and connectivity of the right SN
    with the right dlPFC, a significant E2 by PROG interaction with a positive coefficient.
  source: Results, BIA/BAS, paragraph 2; Fig 4B; S3 Table
  quote: Moderating effect analysis revealed levels of PROG could moderate relationships between E2
    levels and the ROIs pair of SN and dlPFC, F 1,45 = 11.129, p = 0.002
  statistics:
  - test: PROCESS Model 1 moderation, E2 x PROG interaction
    statistic: F(1,45) = 11.129
    p: 0.002
    n: 49 women
  expected:
  - quantity: F(1,45) of the E2 x PROG interaction on SN-dlPFC connectivity
    value: 11.129
    tolerance: 1.113
  - quantity: E2 coefficient (effect of E2 at PROG = 0)
    value: -0.032
    tolerance: 0.0032
    unit: Fisher Z per pg/ml
  criterion: The moderation model of the opening comment, with the outcome being the Fisher Z
    connectivity of the right SN sphere (12, -12, -12) and the right dlPFC sphere (45, 42, 27), both
    of 6 mm radius (Methods, Region-of-interest resting-state functional connectivity analyses; Fig
    4 legend; S3 Table), after the shared preprocessing, all participants, no covariate, uncentred,
    at p < .05. The coordinates are printed, so no cluster needs to be found first. How the pair's
    strength was taken (O4) and normalisation (O2) are open. Reproduced when the interaction is
    positive with p < 0.05 and both expected values are within tolerance. Partially reproduced when
    it is positive with p < 0.05 but a value is outside tolerance. Not reproduced otherwise.
- id: fig4-conditional-e2-sn-dlpfc
  statement: Estradiol goes with stronger SN-dlPFC connectivity when progesterone is high and with
    weaker SN-dlPFC connectivity when progesterone is low, both significantly.
  source: Results, BIA/BAS, paragraph 2; Fig 4B; S4 Table
  quote: Stronger correlated coupling in this pathway was associated with higher E2 levels under high
    levels of PROG ( t 1,45 = 2.414, p = 0.020), negative correlation was found with E2 levels under
    low levels of PROG ( t 1,45 = -2.830, p = 0.007)
  statistics:
  - about: effect of E2 at high PROG (339.244 pg/ml, +2 SD in S4 Table)
    test: PROCESS Model 1 conditional effect
    statistic: t(1,45) = 2.414
    p: 0.02
    n: 49 women
  - about: effect of E2 at low PROG (7.210 pg/ml, labelled -1 SD in S4 Table)
    test: PROCESS Model 1 conditional effect
    statistic: t(1,45) = -2.830
    p: 0.007
    n: 49 women
  expected:
  - quantity: conditional effect of E2 at PROG = 339.244 pg/ml
    value: 0.03
    tolerance: 0.003
    unit: Fisher Z per pg/ml
  - quantity: conditional effect of E2 at PROG = 7.210 pg/ml
    value: -0.03
    tolerance: 0.003
    unit: Fisher Z per pg/ml
  depends_on:
  - fig4-prog-moderates-e2-sn-dlpfc
  criterion: Conditional effects of E2 from the same model, at the PROG values printed in S4 Table,
    at p < .05, with the same open details (O2, O4). Reproduced when the effect is positive at
    339.244 and negative at 7.210, each with p < 0.05, and both are within tolerance. Partially
    reproduced when both have the printed sign and at least one has p < 0.05. Not reproduced
    otherwise. S4 Table finds no significant effect at the mean (p = 0.084) or at +1 SD (p =
    0.362), so the positive effect holds only at very high PROG; these two rows are reported as
    well. Fig 4's legend describes the result as PROG above and below its mean.
E
python tools/claims_check.py claims/wang-2020-ovarian.yaml paper/10.1371-journal.pone.0237032.txt
grep -nwi "rather\|—" claims/wang-2020-ovarian.yaml
cat >> $TMPDIR/s.py <<'E'
print('T .001',p(3.277,46)/2,p(3.41,46)/2)
E
python3 $TMPDIR/s.py | tail -1
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/wang-2020-ovarian.yaml'))['claims']
print(len(c),*[(k,sum(k in x for x in c)) for k in('quote','inferred','statistics','expected','criterion')])
E
git status --short | head
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/wang-2020-ovarian.yaml` with 25 claims. The checker reports 0 problems: all 23 quotes and all 45 statistical values were found in the text.

**Text read**
- I read the published article as served by PubMed Central (PMC7425921), including the Methods, Tables 1 to 5 and all legends. I also read supplementary tables S1 to S4.
- The paper links no analysis code.
- For the dataset I read only its title and README, not its files.

**Claims**

| | Count |
|---|---|
| Claims | 25 |
| With a quote | 23 |
| Marked `inferred` (read from Tables 3 and 5) | 2 |
| With statistics | 21 |
| With expected values | 9 |
| With a criterion | 25 |

**Details the paper leaves open, with the readings named**
- **Cluster-forming threshold:** voxel p < 0.001 or p < 0.005. The smallest printed peak (T = 3.41) is compatible with 0.001, which I name as best supported.
- **Normalisation to MNI space:** the paper describes no such step. The readings are the T1 segmentation deformation (best supported), DARTEL or an EPI template.
- **Covariates for the hormone analyses:**
  - Voxelwise regressions use age plus the other hormone, or age alone.
  - Pearson correlations are partial or zero-order. Several printed p-values in Table 3 fit the partial form, while the VTA-OFC one fits zero-order.
- **ROI-to-ROI strength:** the mean of the seed's map over the target sphere, or the correlation of the two spheres' mean time series.
- **Group comparison of the brain maps:** with or without age as a covariate.
- **Standard choices, to be recorded:** Fisher Z maps, slice timing reference, masks and no global signal regression. The printed 0.001 to 0.08 Hz filter is followed, with 0.01 to 0.08 Hz as a variant.

**Rules that are mine, not the paper's** (labelled so in the file)
- A cluster matches a printed one if it has a voxel within 6 mm of a printed peak.
- A "trend" gets partial credit up to p < 0.10.

**Inconsistencies in the paper, noted in the file**
- The printed partial eta squared values (0.557 and 0.856) do not follow from their F values, which give 0.091 and 0.198.
- The PROG level labelled "-1 SD" (7.210) is not the mean minus one SD. "High" PROG in the text is the +2 SD row.
- S4 Table repeats three intervals from S2 Table.
- The abstract states the E2 and BIS correlations as found, but the Results give only non-significant tendencies (p = 0.066 and 0.170).

**Missing**
- No PDF or images were supplied, so I did not see Figs 1 to 4 or S1 to S3 Figs. No claim needed them.
- The paper gives no values for the "no other moderating effects" tests or for the whole-brain group comparison. Those two claims are judged on the test alone.

## End of run

11 turns, 4 minutes, $1.21 at API prices, result: success.
