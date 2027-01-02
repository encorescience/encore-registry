# lindenmuth-2025 · claims · run 53342685460

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls paper claims tools; wc paper/*.txt; cat docs/protocol.md; cat claims/fouke-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -150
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

[... 93 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; wc docs/protocol.md; awk '/^#+ .*Reader/{p=1} p' docs/protocol.md | head -c 28000; grep -n '^#' docs/protocol.md
```

**Agent calls Read**

```json
{
 "file_path": "claims/fouke-2025.yaml"
}
```

Result: not kept, because it reads the paper's text.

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
cat schemas/claims.schema.json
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
[... 333 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1017-s0954579425100643.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - paper/10.1017-s0954579425100643.supp-S0954579425100643sup001.docx <<'E'
import sys,zipfile,re
from xml.etree import ElementTree as T
z=zipfile.ZipFile(sys.argv[1]); print(z.namelist())
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
b=T.fromstring(z.read('word/document.xml'))[0]
tx=lambda e:''.join(t.text or '' for t in e.iter(W+'t'))
for e in b:
  if e.tag==W+'tbl':
    for r in e.iter(W+'tr'): print(' | '.join(tx(c) for c in r.iter(W+'tc')))
    print('---')
  else: print(tx(e))
E
ls papers/datasets/lindenmuth* ; cat papers/datasets/lindenmuth*; ls papers papers/author-notes | grep -i linden
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -rniE "standard error|\bSE\b" claims/*.yaml | grep -iE "toler|within" | head -8; grep -lE "openneuro|OPENNEURO" claims/*.yaml | head -60 | xargs ls -t | head -3; ls -t claims | head -3
curl -sS -m 30 https://openneuro.org/crn/graphql -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds007584\"){name latestSnapshot{tag description{Name} readme}}}"}' | head -c 6000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
f=$(grep -lE "mediation|indirect effect" claims/*.yaml | head -3); echo $f; for x in $f; do head -60 $x; done
```

```
claims/ammann-2025.yaml claims/cavanagh-2019.yaml claims/gao-2016.yaml
# Claims for Ammann et al. (2025), "Motor Cortex Disinhibition Correlates with Olfactory
# Dysfunction in Parkinson's Disease", Movement Disorders, doi:10.1002/mds.30171.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-27, protocol as stated in docs/protocol.md.
#
# Text read: the open access full text of the published article from Europe PMC (PMC12160977, JATS
# flattened to paper/10.1002-mds.30171.txt), with its supplement: Data S1 (Supplementary Methods and
# Results, s002.docx) and Tables S1 and S2 (s003.docx). Table S2 is a picture inside s003.docx, so
# its text is not in the .txt; it was read by eye from the picture. The main text's figures were not
# available as images; only their legends were read. The dataset's title and description on Zenodo
# were read; none of its files was opened or listed.
#
# Code: the paper links none. It says only that the MEP analysis was automated in MATLAB and the
# statistics were run in JASP 0.18.
#
# Data the paper used: 45 patients with early to mid-stage Parkinson's disease (PD; 17 women, 58.0
# +/- 10.3 years), of whom 20 were levodopa-naive, and 35 healthy controls (15 women, 57.4 +/- 12.0
# years). Patients were tested levodopa-naive or OFF medication for at least 12 h. For each hemisphere, EMG of
[... 161 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml,textwrap,sys
H='''# Claims for Lindenmuth et al. (2025), "Maltreatment effects on cognitive control functional
# connectivity across adolescence: Prospective links to young adult mental health", Development and
# Psychopathology, doi:10.1017/s0954579425100643. Data in OPENNEURO:ds007584.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2027-01-02, protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC12752472, JATS flattened), main text with
# Methods and Table 1, and its supplement (sup001.docx: models with baseline covariates, latent growth
# curves). No PDF or figure image was at hand. Figures 2 to 5 give standardized path estimates that
# the text does not repeat, so they are not recorded here; every claim rests on the unstandardized
# values (b) of the Results. Of the dataset, only its title on the archive, "ROI Dataset", was seen
# (the archive returned no README text); its files were neither opened nor listed.
#
# Code: the paper links none. It names SPM8, the gPPI toolbox, WFU PickAtlas and Mplus (no version).
#
# Data the paper used: 167 adolescents (53% male), seven yearly assessments, mean ages 14.07, 15.05,
# 16.07, 17.01, 18.89, 20.17 and 21.26. 157 took part at Time 1, 150 at Time 2, 147 at Time 3, 150 at
# Time 4, 126 at Time 5 and 124 at Time 6. Measures per participant:
#   - MACE maltreatment interview (52 items), filled in at 18 and again at 19 to 20, severity per year
#     of age 1 to 18, for physical neglect, emotional neglect, physical, sexual, verbal and emotional abuse;
#   - Adult Self-Report (ASR) DSM-oriented depression scale and substance use scale, ages 20 and 21;
#   - fMRI of the Multi-Source Interference Task (MSIT) at Times 1 to 6 (3T Siemens Tim Trio, TR 2 s,
#     TE 30 ms, 34 slices, 3.4 x 3.4 x 4 mm), from which one dACC-insula connectivity value per time;
#   - sex, race, family income; baseline depressive symptoms and substance use (supplement only).
#
# METHODS SHARED BY THE CRITERIA (a criterion names them by letter)
# [G] Connectivity. Methods, Imaging acquisition and analysis; Neural cognitive control; gPPI. SPM8:
#     realignment, coregistration, segmentation, normalization to MNI at 3 mm, 6 mm FWHM smoothing,
#     high-pass cutoff 168 s, interference and neutral blocks as boxcars convolved with the canonical
#     HRF, six motion regressors, one regressor per volume with FD > 0.9 mm (Power FD, 50 mm
#     sphere). gPPI with a dACC seed, 5 mm sphere at MNI -3, 8, 25; connectivity values taken from the
#     insula, 5 mm spheres at MNI -30, 14, 13 and 33, 20, 7.
#     Open: (1) the interaction value is (a) the interference minus neutral contrast of the gPPI
#     terms, or (b) the beta of one interaction term for interference versus neutral. (2) The two
#     insula spheres are (a) averaged, or (b) one mask of all their voxels. (3) The seed and insula
#     summaries are (a) means over voxels, or (b) first eigenvariates.
# [T] Composites. Methods, Statistical analysis: early connectivity is the average of Times 1 and 2,
#     late connectivity the average of Times 5 and 6. Methods, Depressive symptoms and Substance use: the
#     average of the scores at ages 20 and 21.
#     Open: (4) a participant with one of the two times (a) keeps the one value, or (b) is
#     missing. The paired test of the two connectivity composites has 114 degrees of freedom, so 115
#     participants had both; the rule that gives 115 is the better supported. (5) The
#     scale of the two ASR scores. Table 1 gives depression M .55, SD .48, and substance use M 54.54, SD 10.20.
#     The substance use values look like T-scores and fit the printed b. The depression values do
#     not fit the printed b: b = 3.28 with SDs of .32 and .48 would be a standardized path of about 2.2.
#     The depression score in the models is thus on another scale than in Table 1: (a) the raw
#     sum, or (b) the T-score. The Table 1 scale itself (an item mean, or a transformed
#     score) is not stated. The scale changes b and not its sign, and a linear rescaling does not
#     change p.
# [M] Maltreatment. Methods, Maltreatment: severity per age by the algorithm of Teicher and Parigger
#     (2015); the maximum of the two reports per age and subtype; periods are ages 1 to 5, 6 to 12 and
#     13 to 18. Results, Confirmatory factor analysis: per period one factor for neglect (physical,
#     emotional) and one for abuse (physical, emotional, verbal, sexual; sexual abuse left out at ages 1
#     to 5). Table 1 gives these six variables means of 0, and the path models' df (see [P]) leave
#     no room for indicators, so the models are read as using the factor scores.
#     Open: (6) a subtype's period score is (a) the maximum, (b) the mean, or (c) the sum of its yearly scores.
#     (7) How a factor with two indicators was identified; df = 0 implies one constraint beyond the
#     factor's scale, read here as equal loadings (a standard choice). (8) The factor score
#     method, read as the regression method, the usual Mplus one (a standard choice).
# [K] Chronicity. Methods, Maltreatment: the number of periods (0 to 3) in which maltreatment occurred, for
#     abuse and neglect apart. Table 1 (means 2.20 and 1.36) shows that the count was used. 
#     Open: (9) what counts as occurring: (a) any severity score above 0 in any subtype at any age
#     of the period, or (b) a score at or above the subtype's published MACE cutoff (Teicher and Parigger,
#     2015). (10) Whether sexual abuse counts at ages 1 to 5: (a) yes, (b) no, as in
#     the factor. The reading whose means come closest to Table 1 is the better supported.
# [P] Path model. Methods, Statistical analysis, paragraphs 2 and 3: four separate models in Mplus,
#     one each for chronicity and ages 13 to 18, 6 to 12 and 1 to 5; maximum likelihood with full information
#     for missing data (FIML). Late connectivity on abuse, neglect and early connectivity; depressive
#     symptoms and substance use each on abuse, neglect and late connectivity. The printed df = 2 is met by
#     this model when the three predictors covary freely, the residuals of the two outcomes covary,
#     and only the two paths from early connectivity to the outcomes are left out; the paper does
#     not write this out. No covariates (Results, paragraph 1).
#     Open: (11) cases with a missing predictor are (a) kept, the predictors being part of the
#     likelihood, or (b) dropped, as Mplus does by default. The sample size of the models is not given.
#     (12) Standard errors and p-values of the paths are (a) from maximum likelihood, or (b) from the
#     bootstrap of [B]; p is two-sided from b / SE in both.
# [B] Indirect effects. Methods, Statistical analysis, paragraph 3: product of the path from
#     maltreatment to late connectivity and the path from late connectivity to the outcome, with a
#     bias-corrected bootstrap 95% confidence interval from 10,000 samples. Significant when the
#     interval leaves out 0. The random seed is not given (a standard choice serves).
# [F] Fit. Methods, Statistical analysis, paragraph 2: acceptable when RMSEA < .08 and CFI > .90.
#
# RULES. Open details that could change an outcome are run under every reading listed; the outcome is the one
# they all give, and where they differ the protocol's rule for assumptions applies (Reader, step 3).
# A detail that bears on a step the dataset already gives as a result needs no readings. Significance is
# p < .05, the level of the figure legends. The tolerance of a path estimate is its printed SE, the
# paper's own spread; of other values, 10%. "Partially reproduced" is the reader's grading, not a
# method of the paper.
#
# Points where the paper disagrees with itself, found while reading:
# - Connectivity means are -.037 and .002 in the Results, -.01 and -.01 in Table 1. With the SDs and r of
#   Table 1, the Results' means give t of about -1.1 on 115 participants, as printed.
# - Abuse at ages 1 to 5 is said to predict substance use "significantly" with p = .052.
# - Saturated factor models (df = 0) are printed with p < .001, and a CFI of 1.86 is above its maximum of 1.
# - Supplement: chronic model, connectivity to depression, b = 3.28, SE = 2.92, p = .035 (b / SE gives about
#   .26); the same fit (2.59, df = 4, p = .629) is printed for two different models.
# The supplement's conditional growth models did not converge or had negative variances and were not
# interpreted by the authors; they have no claim here.
'''
C=[]
def claim(id,st,src,quote=None,crit=None,stats=None,exp=None,dep=None,inf=None):
    d=dict(id=id,statement=st,source=src)
    if quote:d['quote']=quote
    if inf:d['inferred']=inf
    if stats:d['statistics']=stats
    if exp:d['expected']=exp
    if dep:d['depends_on']=dep
    if crit:d['criterion']=crit
    C.append(d)
def b(about,v,se,p,rel=None):
    s=dict(about=about,test='path coefficient in the structural equation model',statistic=f'b = {v}, SE = {se}',p=p)
    if rel:s['p_relation']=rel
    return s
def ci(about,l,h):return dict(about=about,test='bias-corrected bootstrap, 10,000 samples',ci=dict(level=.95,low=l,high=h))
def e(q,v,t,u=None):
    d=dict(quantity=q,value=v,tolerance=t)
    if u:d['unit']=u
    return d
R1='Results, paragraph 1'
CF='Results, Confirmatory factor analysis for maltreatment subtypes and developmental periods, paragraph 1'
PA='Results, Path analysis models, paragraph %d'
def fit(x):return dict(test='chi-square test of model fit, df = 2',statistic=f'chi-square = {x[0]}',p=x[1])
SIG='Reproduced when %s p < .05 and within tolerance; partially reproduced when sign and significance hold but a value is outside tolerance.'
NUL='A claim of absence, judged on the paper\'s test, the two-sided p of the path in model [P] at .05. Reproduced when %s; not reproduced otherwise. The estimates are given either way.'

claim('connectivity-no-mean-change','dACC-insula connectivity during cognitive control is numerically higher at ages 18 to 20 than at ages 14 to 15, but the increase is not statistically significant.',R1,
 'dACC–insula connectivity increased from ages 14–15 ( M = −.037) to ages 18–20 ( M = .002), suggesting that dACC–insula connectivity became stronger across adolescence, although these increases were not statistically significant',
 'Composites by [G] and [T]. The paper prints t(114) and does not name the test; the degrees of freedom and the design make it a two-sided paired t-test of early against late connectivity over the participants with both. A claim of absence, reproduced when p is .05 or more and not reproduced otherwise. The means, their direction and n are reported, against the Results (-.037 and .002) and Table 1 (-.01 and -.01), which disagree; a mean that matches neither is noted and does not decide the outcome.',
 [dict(test='t-test, early against late connectivity (type not named)',statistic='t(114) = -1.11',p=.269,n='115 participants, from the degrees of freedom')])
claim('table1-connectivity-correlations','Late adolescent dACC-insula connectivity (ages 18 to 20) correlates positively with early adolescent connectivity (.22) and with young adult substance use (.27), and negatively with neglect at ages 1 to 5 (-.19) and 13 to 18 (-.19).','Table 1, row 10 and column 10',None,
 'Pairwise correlations of the variables of [G], [T] and [M]. Table 1 does not name the coefficient or the handling of missing data. Readings are Pearson\'s r on (a) the participants with both variables, or (b) the FIML covariance matrix. Reproduced when all four have the printed sign, p < .05 and lie within tolerance; partially reproduced when two or three do. The tolerance is .05, as 10% of so small a correlation (.02) is close to its rounding.',
 [dict(about=a,test='bivariate correlation',statistic='r = '+r,p=p,p_relation='<') for a,r,p in [('early against late connectivity','.22',.05),('late connectivity against substance use','.27',.01),('neglect ages 1 to 5 against late connectivity','-.19',.05),('neglect ages 13 to 18 against late connectivity','-.19',.05)]],
 [e('r, early and late connectivity',.22,.05),e('r, late connectivity and substance use',.27,.05),e('r, neglect ages 1 to 5 and late connectivity',-.19,.05),e('r, neglect ages 13 to 18 and late connectivity',-.19,.05)],
 inf='Numbers from Table 1; no sentence of the paper states these correlations.')
claim('table1-abuse-depression-correlations','Abuse in each developmental period, and its chronicity, correlates positively with depressive symptoms at ages 20 to 21 (.43, .45, .36 and .23), while none of them correlates significantly with substance use.','Table 1, rows 11 and 12, columns 1, 3, 5 and 7',None,
 'Correlations as in table1-connectivity-correlations, with the variables of [M], [K] and [T]. Reproduced when the four correlations with depression are positive with p < .05 and within tolerance and the four with substance use have p of .05 or more; partially reproduced when the signs and significance hold but a value is outside tolerance.',
 [dict(about=a+' against depressive symptoms',test='bivariate correlation',statistic='r = '+r,p=p,p_relation='<') for a,r,p in [('abuse ages 1 to 5','.43',.01),('abuse ages 6 to 12','.45',.01),('abuse ages 13 to 18','.36',.05),('abuse chronicity','.23',.05)]],
 [e('r, abuse ages 1 to 5 and depression',.43,.043),e('r, abuse ages 6 to 12 and depression',.45,.045),e('r, abuse ages 13 to 18 and depression',.36,.036),e('r, abuse chronicity and depression',.23,.023)],
 inf='Numbers from Table 1; no sentence of the paper states these correlations.')
claim('demographics-covariates','Sex and race do not predict substance use and depressive symptoms, while family income predicts substance use.',R1,
 'sex ( p = .540 ) and race ( p = .729) were not significant predictors of substance use and depressive symptoms, and thus were not included in subsequent models. Family income was a significant predictor of substance use ( p < .001) in the GLM',
 'A multivariate general linear model (Methods, Statistical analysis, paragraph 1) of the two outcomes of [T] on sex, race and family income. Open are the multivariate statistic (Wilks\' lambda and Pillai\'s trace are both shown) and the coding of race, (a) the four groups of Methods, Participants, or (b) White against all others. Reproduced when sex and race have p of .05 or more in the multivariate test and income has p < .05 for substance use; partially reproduced when one of the three fails.',
 [dict(about='sex',test='multivariate GLM',p=.54),dict(about='race',test='multivariate GLM',p=.729),dict(about='family income on substance use',test='multivariate GLM',p=.001,p_relation='<')])
claim('income-covariate-no-change','Adding family income as a covariate leaves the findings of the path models unchanged, and income does not predict substance use in those models.',R1,
 'Subsequent models were tested with family income as a covariate, but the findings were consistent, and income was not a significant predictor of substance use in the models',
 'The four models of [P] with family income added. Open is where income enters, (a) as a predictor of substance use only, (b) of both outcomes, or (c) of both outcomes and late connectivity. Reproduced when income has p of .05 or more for substance use in all four models and the four significant indirect effects of chronic-indirect-abuse and adolescent-indirect-neglect keep their sign and leave out 0; partially reproduced when only one of these two parts holds.',dep=['chronic-indirect-abuse','adolescent-indirect-neglect'])
claim('cfa-sexual-abuse-early-removed','For abuse at ages 1 to 5 a one-factor model with four subtypes does not fit acceptably; with the rarely endorsed and highly skewed sexual abuse score removed, the other three subtypes load significantly on one factor.',CF,
 'had a model fit that was not acceptable ... Skewness (9.65) and kurtosis (98.67) for the sexual abuse factor was high, and the prevalence (19.2% endorsed) was notably low, therefore this subscale was removed for the following model ... all three indicators significantly loaded onto one factor',
 'Period scores by [M], one-factor CFA by maximum likelihood with FIML. Reproduced when the four-indicator model fails [F] and the three loadings of the second model have p < .05. The fit statistics, skewness, kurtosis and prevalence are compared with the expected values and decide between reproduced and partially reproduced (at least the chi-square and the prevalence within tolerance for reproduced).',
 [dict(about='fit of the four-indicator model, df = 2',test='chi-square test of model fit',statistic='chi-square = 15.37',p=.001,p_relation='<'),dict(about='loadings of the three-indicator model',test='factor loadings in the CFA',p=.001,p_relation='<')],
 [e('chi-square of the four-indicator model',15.37,1.537),e('RMSEA of the four-indicator model',.22,.022),e('skewness of sexual abuse, ages 1 to 5',9.65,.965),e('kurtosis of sexual abuse, ages 1 to 5',98.67,9.867),e('participants endorsing sexual abuse, ages 1 to 5',19.2,1.92,'%')])
claim('cfa-abuse-later-periods','For abuse at ages 6 to 12 and at ages 13 to 18, sexual, physical, emotional and verbal abuse load significantly on one factor with acceptable fit.',CF,
 'For abuse at ages 6 to 12, model fit was acceptable ... and all four indicators significantly loaded onto one factor ... For abuse ages at 13 to 18, model fit was acceptable ... and all four indicators significantly loaded onto one factor',
 'Period scores by [M], one-factor CFA by maximum likelihood with FIML, df = 2. Reproduced when both models pass [F] and all eight loadings have p < .05; partially reproduced when one period does. The chi-square values (0.03 and 1.45) are reported alongside and do not decide, as they are close to 0 and move with open detail (6).',
 [dict(about='fit, ages 6 to 12, df = 2',test='chi-square test of model fit',statistic='chi-square = 0.03',p=.986),dict(about='fit, ages 13 to 18, df = 2',test='chi-square test of model fit',statistic='chi-square = 1.45',p=.474),dict(about='loadings, both periods',test='factor loadings in the CFA',p=.001,p_relation='<')])
claim('cfa-neglect','In each of the three periods physical and emotional neglect load significantly on one neglect factor, in a saturated model.',CF,
 'both physical neglect and emotional neglect significantly loaded onto one factor ... for neglect at ages 6 to 12, the model was fully saturated ... both indicators significantly loaded onto one factor ... for neglect at ages 13 to 18, the model was fully saturated ... both indicators significantly loaded onto one factor',
 'Period scores by [M], one factor with two indicators, df = 0, identified as in [M] detail (7). Reproduced when the loadings have p < .05 in all three periods; partially reproduced in two.',
 [dict(about='loadings, each period',test='factor loadings in the CFA',p=.001,p_relation='<')])
claim('path-models-fit','The four path models (chronicity, ages 13 to 18, ages 6 to 12, ages 1 to 5) all fit acceptably.',"Results, Path analysis models, paragraphs 1 to 4, first sentence of each",
 'The model including chronic abuse and neglect (occurring in more than one developmental period) had acceptable fit ... The model including abuse and neglect occurring during adolescence (ages 13 to 18) had acceptable fit ... The model including abuse and neglect occurring during middle childhood (ages 6 to 12) had acceptable fit ... The model including abuse and neglect occurring during early childhood (ages 1 to 5) had acceptable fit',
 'Models by [P]. Reproduced when all four pass [F]; partially reproduced when two or three do. The chi-square values against those printed show whether the same model was fitted, and are reported without deciding the outcome.',
 [dict(about=a,**fit(x)) for a,x in [('chronicity',(1.50,.471)),('ages 13 to 18',(1.48,.478)),('ages 6 to 12',(1.51,.471)),('ages 1 to 5',(.92,.632))]])
# chronic
M='Model [P] with the chronicity counts of [K]. '
claim('chronic-abuse-connectivity','Chronic abuse marginally predicts stronger late adolescent dACC-insula connectivity, controlling for early adolescent connectivity.',PA%1,
 'Chronic abuse marginally predicted stronger dACC–insula connectivity during late adolescence ( b = 0.06, SE = .03, p = .055)',
 M+'The paper does not define "marginally"; it uses the word for p = .055 here and for .054 and .057 in the supplement, so it is read as p < .10. Reproduced when b is positive with p < .10 and within tolerance; partially reproduced when sign and p hold but b is outside tolerance. Whether p falls below .05 is stated.',
 [b('chronic abuse to late connectivity',0.06,'.03',.055)],[e('b, chronic abuse to late connectivity',.06,.03)])
claim('chronic-neglect-connectivity-null','Chronic neglect does not predict changes in dACC-insula connectivity.',PA%1,
 'Chronic neglect did not predict changes in dACC–insula connectivity (b = -0.04, SE = .02, p = .102)',
 'With the chronicity counts of [K]. '+NUL%'chronic neglect to late connectivity has p of .05 or more',[b('chronic neglect to late connectivity',-0.04,'.02',.102)])
def fc(key,name,par,quote,intro,s,d):
    claim(f'{key}-connectivity-outcomes',f'In the {name} model, stronger late adolescent dACC-insula connectivity predicts higher substance use and higher depressive symptoms in young adulthood.',PA%par,quote,
     intro+SIG%'both paths from late connectivity are positive with'+' The depression value is compared on the scales of [T] detail (5). Partially reproduced also when only one of the two paths is significant.',
     [b('late connectivity to substance use',*s),b('late connectivity to depressive symptoms',*d)],
     [e('b, connectivity to substance use',s[0],float(s[1])),e('b, connectivity to depressive symptoms',d[0],float(d[1]))])
fc('chronic','chronicity',1,'Stronger dACC–insula connectivity significantly predicted substance use ( b = 9.62, SE = 4.33, p = .026) and depressive symptoms ( b = 3.28, SE = 1.43, p = .021) in young adulthood',M,(9.62,'4.33',.026),(3.28,'1.43',.021))
claim('chronic-direct-effects','Chronic abuse directly predicts higher depressive symptoms but not substance use, and chronic neglect directly predicts higher substance use but not depressive symptoms.',PA%1,
 'chronic abuse directly predicted higher levels of depressive symptoms ( b = 0.85, SE = .41, p = .039), but not substance use ( b = -0.34, SE = .68, p = .621). Chronic neglect directly predicted higher levels of substance use ( b = 1.62, SE = .73, p = .027), but not depressive symptoms ( b = 0.50, SE = .34, p = .138)',
 M+'Reproduced when abuse to depression and neglect to substance use are positive with p < .05 and within tolerance, and the other two paths have p of .05 or more; partially reproduced when the pattern holds outside tolerance, or for only one of abuse and neglect. Depression on the scales of [T] detail (5).',
 [b('chronic abuse to depressive symptoms',.85,'.41',.039),b('chronic abuse to substance use',-.34,'.68',.621),b('chronic neglect to substance use',1.62,'.73',.027),b('chronic neglect to depressive symptoms','0.50','.34',.138)],
 [e('b, chronic abuse to depressive symptoms',.85,.41),e('b, chronic neglect to substance use',1.62,.73)])
IND='%s by [B]. Reproduced when both 95%% intervals lie wholly %s 0; partially reproduced when one does. The bounds are reported next to those printed; that for depression depends on its scale, [T] detail (5), which cannot move it across 0.'
claim('chronic-indirect-abuse','Chronic abuse has significant indirect effects, through stronger dACC-insula connectivity, on higher depressive symptoms and higher substance use.',PA%1+'; Figure 2',
 'chronic abuse predicted higher depressive symptoms (95% CI [0.008; 0.561]) as well as higher substance use (95% CI [0.041;1.545]) through stronger dACC–insula connectivity',
 M+IND%('Indirect effects of chronic abuse','above'),[ci('chronic abuse to depressive symptoms through connectivity',.008,.561),ci('chronic abuse to substance use through connectivity',.041,1.545)])
# adolescence
M='Model [P] with the factor scores of [M] for ages 13 to 18. '
claim('adolescent-neglect-connectivity','Neglect during adolescence (ages 13 to 18) predicts weaker late adolescent dACC-insula connectivity, controlling for early adolescent connectivity.',PA%2,
 'Neglect during adolescence significantly predicted weaker dACC–insula connectivity ( b = −0.09, SE = .04, p = .022)',
 M+SIG%'the path from neglect to late connectivity is negative with',[b('neglect to late connectivity',-.09,'.04',.022)],[e('b, neglect to late connectivity',-.09,.04)])
claim('adolescent-abuse-connectivity-null','Abuse during adolescence does not predict changes in dACC-insula connectivity.',PA%2,
 'Abuse during adolescence did not predict changes in dACC–insula connectivity ( b = 0.04, SE = .03, p = .171)',
 'With the factor scores of [M] for ages 13 to 18. '+NUL%'abuse to late connectivity has p of .05 or more',[b('abuse to late connectivity',.04,'.03',.171)])
fc('adolescent','ages 13 to 18',2,'Higher dACC–insula connectivity significantly predicted higher levels of substance use ( b = 10.04 SE = 4.49, p = .026) and higher depressive symptoms ( b = 3.19, SE = 1.36, p = .019)',M,(10.04,'4.49',.026),(3.19,'1.36',.019))
claim('adolescent-direct-effects','Neglect during adolescence directly predicts higher substance use but not depressive symptoms, while abuse during adolescence directly predicts higher depressive symptoms but not substance use.',PA%2,
 'neglect during adolescence directly predicted higher substance use ( b = 2.38, SE = .99, p = .016), but not depressive symptoms ( b = 0.11, SE = .53, p = .840). In contrast, abuse during adolescence predicted higher depressive symptoms during young adulthood ( b = 1.49, SE = .48, p = .002), but not substance use ( b = 0.13, SE = .73, p = .857)',
 M+'Reproduced when neglect to substance use and abuse to depression are positive with p < .05 and within tolerance, and the other two paths have p of .05 or more; partially reproduced when the pattern holds outside tolerance, or for only one of abuse and neglect. Depression on the scales of [T] detail (5).',
 [b('neglect to substance use',2.38,'.99',.016),b('neglect to depressive symptoms',.11,'.53',.84),b('abuse to depressive symptoms',1.49,'.48',.002),b('abuse to substance use',.13,'.73',.857)],
 [e('b, neglect to substance use',2.38,.99),e('b, abuse to depressive symptoms',1.49,.48)])
claim('adolescent-indirect-neglect','Neglect during adolescence has significant indirect effects, through weaker dACC-insula connectivity, on lower substance use and lower depressive symptoms.',PA%2+'; Figure 3',
 'higher levels of neglect during adolescence predicted lower substance use (95% CI [−2.478 to −0.097]) and lower depressive symptoms through weaker dACC–insula connectivity (95% CI [−0.822 to −0.035])',
 M+IND%('Indirect effects of neglect','below'),[ci('neglect to substance use through connectivity',-2.478,-.097),ci('neglect to depressive symptoms through connectivity',-.822,-.035)])
def period(key,name,par,intro,qdir,sdir,edir,stdir,critdir,qn,sn,qf,f,qi,inds,qind):
    pass
# middle childhood
M='Model [P] with the factor scores of [M] for ages 6 to 12. '
claim('middle-direct-effects','Abuse during middle childhood (ages 6 to 12) predicts higher depressive symptoms but not substance use, and neglect in that period predicts neither.',PA%3,
 'Abuse occurring during middle childhood significantly predicted depressive symptoms during young adulthood ( b = 4.54, SE = 1.28, p < .001), but not substance use ( b = 2.12 SE = 1.71, p = .217). Neglect during middle childhood did not significantly predict depressive symptoms ( b = −0.14 SE = .54, p = .800) or substance use ( b = 0.76, SE = .82, p = .359)',
 M+'Reproduced when abuse to depression is positive with p < .05 and within tolerance and the other three paths have p of .05 or more; partially reproduced when the abuse to depression path is positive and significant but its value or one of the other paths fails. Depression on the scales of [T] detail (5).',
 [b('abuse to depressive symptoms',4.54,'1.28',.001,'<'),b('abuse to substance use',2.12,'1.71',.217),b('neglect to depressive symptoms',-.14,'.54',.8),b('neglect to substance use',.76,'.82',.359)],[e('b, abuse to depressive symptoms',4.54,1.28)])
fc('middle','ages 6 to 12',3,'Stronger dACC–insula connectivity significantly predicted higher depressive symptoms ( b = 3.01, SE = 1.31, p = .022) and substance use ( b = 9.10, SE = 4.39, p = .038)',M,(9.1,'4.39',.038),(3.01,'1.31',.022))
NIND='A claim of absence, judged on the paper\'s test, the intervals of [B]. Reproduced when all four contain 0; not reproduced otherwise. The estimates and intervals are given either way.'
claim('middle-connectivity-null','Neither abuse nor neglect during middle childhood predicts dACC-insula connectivity.',PA%3,
 'There were no significant associations of abuse ( b = 0.08, SE = .07, p = .244) or neglect ( b = −0.04, SE = .03, p = .207) with dACC–insula connectivity',
 'With the factor scores of [M] for ages 6 to 12. '+NUL%'abuse and neglect to late connectivity both have p of .05 or more',[b('abuse to late connectivity',.08,'.07',.244),b('neglect to late connectivity',-.04,'.03',.207)])
claim('middle-no-indirect','Abuse and neglect during middle childhood have no significant indirect effects on substance use or depressive symptoms through dACC-insula connectivity.',PA%3+'; Figure 4',
 'There were no significant indirect effects from abuse to substance use (95% CI [−0.235 to 2.683]) or depression (95% CI [−0.095 to 0.943]) and from neglect to substance use (95% CI [−1.543 to 0.080]) or depression (95% CI [−0.482 to 0.029])',
 M+NIND,[ci('abuse to substance use',-.235,2.683),ci('abuse to depression',-.095,.943),ci('neglect to substance use',-1.543,.08),ci('neglect to depression',-.482,.029)])
# early childhood
M='Model [P] with the factor scores of [M] for ages 1 to 5. '
claim('early-abuse-depression','Abuse during early childhood (ages 1 to 5) predicts higher depressive symptoms in young adulthood.',PA%4,
 'Abuse occurring during childhood significantly predicted depressive symptoms ( b = 2.12, SE = .63, p = .001)',
 M+SIG%'the path from abuse to depressive symptoms is positive with'+' Depression on the scales of [T] detail (5).',[b('abuse to depressive symptoms',2.12,'.63',.001)],[e('b, abuse to depressive symptoms',2.12,.63)])
claim('early-abuse-substance','Abuse during early childhood predicts higher substance use in young adulthood; the paper calls this significant and prints p = .052.',PA%4,
 'Abuse occurring during childhood significantly predicted depressive symptoms ... and substance use ( b = 1.70, SE = .87, p = .052) during young adulthood',
 M+'The word and the printed p disagree. The readings are (a) the printed value, met when b is positive, within tolerance and p < .10; (b) the word, met when b is positive and within tolerance with p < .05. Reproduced when (a) is met; whether (b) is met is stated.',[b('abuse to substance use','1.70','.87',.052)],[e('b, abuse to substance use',1.7,.87)])
claim('early-neglect-outcomes-null','Neglect during early childhood predicts neither depressive symptoms nor substance use.',PA%4,
 'neglect during early childhood did not predict depressive symptoms ( b = −0.39, SE = .51, p = .437) or substance use ( b = 1.48, SE = .86, p = .087)',
 'With the factor scores of [M] for ages 1 to 5. '+NUL%'neglect to each of the two outcomes has p of .05 or more',[b('neglect to depressive symptoms',-.39,'.51',.437),b('neglect to substance use',1.48,'.86',.087)])
fc('early','ages 1 to 5',4,'Stronger dACC–insula connectivity significantly predicted higher depressive symptoms ( b = 3.37, SE = 1.32, p = .011) and substance use ( b = 9.86, SE = 4.27, p = .021)',M,(9.86,'4.27',.021),(3.37,'1.32',.011))
claim('early-connectivity-null','Neither abuse nor neglect during early childhood predicts dACC-insula connectivity.',PA%4,
 'There were no significant associations of abuse ( b = −0.01, SE = .04, p = .780) or neglect ( b = −0.06, SE = .04 p = .152) with dACC–insula connectivity',
 'With the factor scores of [M] for ages 1 to 5. '+NUL%'abuse and neglect to late connectivity both have p of .05 or more',[b('abuse to late connectivity',-.01,'.04',.78),b('neglect to late connectivity',-.06,'.04',.152)])
claim('early-no-indirect','Abuse and neglect during early childhood have no significant indirect effects on substance use or depressive symptoms through dACC-insula connectivity.',PA%4+'; Figure 5',
 'There were no significant indirect effects from abuse to substance use (95% CI [−0.994 to 0.562]) or depression (95% CI [−0.331 to 0.232]) and from neglect to substance use (95% CI [−1.891 to 0.090]) or depression (95% CI [−0.621 to 0.041])',
 M+NIND,[ci('abuse to substance use',-.994,.562),ci('abuse to depression',-.331,.232),ci('neglect to substance use',-1.891,.09),ci('neglect to depression',-.621,.041)])
claim('adolescent-neglect-specific','Neglect during adolescence may be more evident in predicting depression and substance use through changes in dACC-insula connectivity than neglect in earlier periods or abuse in any period.','Discussion, paragraph 5',
 'neglect occurring between ages 13 and 18 (i.e., adolescence) may be more evident in predicting both depression and substance use through developmental changes of dACC–insula connectivity across adolescence, compared to neglect in earlier developmental periods or abuse experienced in any developmental period',
 'The paper compares the three period models by which indirect effects are significant and reports no test of the difference between them. Indirect effects by [B] of abuse and neglect on both outcomes in the models for ages 1 to 5, 6 to 12 and 13 to 18. Reproduced when the two intervals of adolescent neglect leave out 0 and the other ten contain 0; partially reproduced when adolescent neglect holds and one or two others also leave out 0. The intervals of adolescent abuse are not printed in the paper.',
 dep=['adolescent-indirect-neglect','middle-no-indirect','early-no-indirect'])
# supplement
SB='Models [P] with baseline depressive symptoms and baseline substance use added as covariates (Supplement, first section). Open are the measure and time of the baseline, which neither text names beyond "early adolescence", and the placement of the covariates. The printed df = 4 is met when (a) each baseline predicts its own outcome and late connectivity, or (b) both baselines predict both outcomes and not connectivity. '
claim('supp-baseline-indirect-remain','The significant indirect effects of chronic abuse and of adolescent neglect through dACC-insula connectivity remain when baseline substance use and depressive symptoms are controlled.','Results, Supplemental analyses, paragraph 1; Supplement, Testing Hypothesized Models with Baseline Depressive Symptoms and Substance Use as Covariates, paragraphs 1 and 2',
 'all the significant indirect pathways remained. This finding suggests that the predictive effects of maltreatment and dACC–insula connectivity were robust even after controlling for baseline substance use and depressive symptoms',
 SB+'Indirect effects by [B]. Reproduced when the two intervals of chronic abuse lie above 0 and the two of adolescent neglect below 0; partially reproduced when two or three do.',
 [ci('chronic abuse to depressive symptoms',.012,.54),ci('chronic abuse to substance use',.025,1.386),ci('adolescent neglect to substance use',-2.625,-.091),ci('adolescent neglect to depressive symptoms',-.823,-.04)])
claim('supp-baseline-chronic-neglect-indirect','With baseline symptoms controlled, chronic neglect predicts lower depressive symptoms through weaker dACC-insula connectivity.','Supplement, Testing Hypothesized Models with Baseline Depressive Symptoms and Substance Use as Covariates, paragraph 1',
 'chronic neglect predicted lower depressive symptoms (95% CI [-0.392; -0.004]) through weaker dACC-insula connectivity',
 SB+'Chronicity by [K], indirect effect by [B]. Reproduced when the interval lies below 0.',[ci('chronic neglect to depressive symptoms',-.392,-.004)])
claim('supp-baseline-substance-path-weakens','With baseline symptoms controlled, dACC-insula connectivity no longer significantly predicts substance use in the models for ages 13 to 18 and ages 6 to 12, while it still predicts depressive symptoms in both.','Supplement, Testing Hypothesized Models with Baseline Depressive Symptoms and Substance Use as Covariates, paragraphs 2 and 3',
 'Higher dACC-insula connectivity significantly predicted higher depressive symptoms (b = 2.82, SE = 1.34, p = .036). However, dACC-insula connectivity did not significantly predict substance use (b = 8.59 SE = 4.77, p = .072) ... Stronger dACC-insula connectivity significantly predicted higher depressive symptoms (b = 2.78, SE = 1.32, p = .035). However, dACC-insula connectivity did not significantly predict substance use (b = 8.12, SE = 4.51, p = .072)',
 SB+'Reproduced when, in both models, the path to depression is positive with p < .05 and the path to substance use has p of .05 or more; partially reproduced when that holds in one model. The estimates are reported next to those printed.',
 [b('ages 13 to 18, connectivity to depressive symptoms',2.82,'1.34',.036),b('ages 13 to 18, connectivity to substance use',8.59,'4.77',.072),b('ages 6 to 12, connectivity to depressive symptoms',2.78,'1.32',.035),b('ages 6 to 12, connectivity to substance use',8.12,'4.51',.072)])
GR='Latent growth model by maximum likelihood with FIML (Supplement, Data Analytic Plan), intercept at the last time, slope loadings fixed to -1 at the first and 0 at the last time and free between. The printed df are met only with one residual variance shared by all times, which the paper does not write out. '
claim('supp-growth-six-times','A latent basis growth model of dACC-insula connectivity over Times 1 to 6 does not fit acceptably even with residual correlations between consecutive times, and the mean and variance of its slope are not significant.','Supplement, Unconditional Growth Curve Models of dACC-insula Connectivity, paragraph 1',
 'The resulting model fit was still not acceptable ... both the variance (b = .03, SE = 0.02, p = .244) and the mean (b = .02, SE = 0.02, p = .507) of the slope factor were not significant',
 GR+'Connectivity by [G], residual correlations between consecutive times added, df = 12. Reproduced when the model fails [F] (the paper has RMSEA .03 and CFI .72) and the slope mean and variance have p of .05 or more; partially reproduced when only the slope part holds.',
 [dict(about='slope variance',test='growth model parameter',statistic='b = .03, SE = 0.02',p=.244),dict(about='slope mean',test='growth model parameter',statistic='b = .02, SE = 0.02',p=.507)])
claim('supp-growth-parceled','With connectivity averaged over pairs of consecutive times (Times 1 and 2, 3 and 4, 5 and 6), a latent basis growth model fits well and better than intercept-only and linear models; the intercept varies between individuals, but the mean and variance of the slope are not significant.','Supplement, Unconditional Growth Curve Models of dACC-insula Connectivity with Parceled Scores, paragraph 1',
 'provided the best fit compared to the intercept-only model ... The variance (b = .03, SE = 0.01 p = .033) of the intercept was significant ... The variance of the slope (b = .01, SE = 0.01, p = .469), and the means of the intercept (b = -.00, SE = 0.02, p = .970) and slope (b = .01, SE = 0.01, p = .520) were not significant',
 GR+'Connectivity by [G], pairs averaged as in [T]. The models are compared by chi-square difference tests and [F], as the Supplement says. The printed values (10.49 with df 6, 5.31 with df 3, 0.08 with df 2) give no difference between intercept-only and linear at .05, so "best fit" is read as (a) the only model that passes [F], or (b) chosen by the difference tests. Reproduced when the latent basis model is best under one reading, the intercept variance has p < .05, and the slope mean and variance have p of .05 or more; partially reproduced when the slope part holds and another part fails.',
 [dict(about='intercept variance',test='growth model parameter',statistic='b = .03, SE = 0.01',p=.033),dict(about='slope variance',test='growth model parameter',statistic='b = .01, SE = 0.01',p=.469),dict(about='slope mean',test='growth model parameter',statistic='b = .01, SE = 0.01',p=.52)])
with open('claims/lindenmuth-2025.yaml','w') as f:
    f.write('\n'.join(l.rstrip() for l in H.split('\n')))
    yaml.safe_dump(dict(schema_version=2,paper='doi:10.1017/s0954579425100643',claims=C),f,sort_keys=False,allow_unicode=True,width=98)
print(len(C),sum('quote' in c for c in C),sum('statistics' in c for c in C),sum('criterion' in c for c in C),sum('expected' in c for c in C))
E
python3 $TMPDIR/gen.py
python3 -I - paper/*.docx > $TMPDIR/supp.txt <<'E'
import sys,zipfile
from xml.etree import ElementTree as T
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
for p in T.fromstring(zipfile.ZipFile(sys.argv[1]).read('word/document.xml')).iter(W+'p'): print(''.join(t.text or '' for t in p.iter(W+'t')))
E
python tools/claims_check.py claims/lindenmuth-2025.yaml paper/10.1017-s0954579425100643.txt $TMPDIR/supp.txt
echo ==; python tools/claims_check.py claims/lindenmuth-2025.yaml paper/10.1017-s0954579425100643.txt
grep -nE "—|[Rr]ather|: .*: " claims/lindenmuth-2025.yaml | grep -v '^[0-9]*:#'; git status --short; sed -n 110,260p claims/lindenmuth-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd 
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/gen.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
r("MACE maltreatment interview (52 items), filled in at","MACE maltreatment questionnaire (52 items), filled in at")
r("""df = 0 implies one constraint beyond the
#     factor's scale, read here as equal loadings (a standard choice). (8) The factor score
#     method, read as the regression method, the usual Mplus one (a standard choice).""",
"""df = 0 implies one constraint beyond the
#     factor's scale, either (a) equal loadings, or (b) equal residual variances. (8) The factor score
#     method, read as the regression method (a standard choice; with complete data other methods
#     differ for one factor only by a linear rescaling).""")
r("""(b) a score at or above the subtype's published MACE cutoff (Teicher and Parigger,
#     2015).""","""(b) a score at or above the subtype's cutoff in Teicher and Parigger (2015), the
#     scoring source the paper cites; the paper itself names no cutoff.""")
open(p,'w').write(s)
E
python3 $TMPDIR/gen.py; python tools/claims_check.py claims/lindenmuth-2025.yaml paper/10.1017-s0954579425100643.txt $TMPDIR/supp.txt
grep -ncE "—|[Rr]ather" claims/lindenmuth-2025.yaml; ls -la scripts; git ls-files claims/fouke-2025.yaml
python3 -c "
import yaml;[print(c['id'],'|',c['statement'],'|',c.get('criterion')) for c in yaml.safe_load(open('claims/lindenmuth-2025.yaml'))['claims'][10:22]]"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/lindenmuth-2025.yaml` with 35 claims. All 33 quotes and 97 p-values and interval bounds check out against the main text plus the supplement.

**Running the check:** four supplement claims (the `supp-` ones) carry quotes, and some values, found only in the supplement. That file is a `.docx` the checker cannot read, so I extracted its text to a temporary file and passed both. With the main text alone, the checker reports those four quotes and 15 supplement values as not found.

**Text read**
- I read the PubMed Central full text (PMC12752472), with Methods and Table 1, and the supplement (baseline-covariate models and growth curves).
- The paper links no code.
- Of the dataset I saw only its archive title, "ROI Dataset".

**Counts**

| | Claims |
|---|---|
| Total | 35 |
| With a quote | 33 |
| Marked `inferred` (Table 1 correlations) | 2 |
| With statistics | 33 |
| With a criterion | 35 |
| With expected values | 14 |

**Details the paper leaves open, with the readings named**
1. **Interaction value:** the interference minus neutral contrast, or one interaction term.
2. **Two insula spheres:** averaged, or one combined mask.
3. **Region summary:** mean, or first eigenvariate.
4. **Composite with one time point missing:** keep the one value, or drop the participant. The printed t(114) implies 115 participants had both.
5. **Depression scale in the models:** raw sum, or T-score. The Table 1 scale cannot give the printed coefficients.
6. **Maltreatment score for a period:** maximum, mean or sum over its years.
7. **Two-indicator neglect factors:** equal loadings, or equal residual variances. The factor score method is also unstated; I used a standard choice.
8. **When maltreatment counts as "occurring":** any score above 0, or the instrument's cutoff. Sexual abuse at ages 1 to 5 is either counted or not.
9. **Missing predictors:** kept in the likelihood, or dropped.
10. **Standard errors:** maximum likelihood, or bootstrap.
11. **Single-claim details:**
    - correlation method
    - race coding
    - where income enters the models
    - how baseline covariates enter, and which measure they use
    - the meaning of "marginally"
    - the meaning of "best fit"

The path structure is not written out in the paper. I worked it out from the printed degrees of freedom, and the file says so.

**Missing from the paper**
- The standardized estimates in Figures 2 to 5 were not available, because there was no PDF. No claim rests on them.
- The paper does not give the sample size of the path models, a maltreatment cutoff, the baseline symptom measure, or the indirect effects of adolescent abuse.

**Inconsistencies in the paper, noted in the file**
- The connectivity means differ between the Results and Table 1.
- An effect with p = .052 is called significant.
- A fit index (CFI) is printed as 1.86, above its maximum of 1.
- In the supplement, one standard error does not match its p-value, and two different models share the same fit values.

The supplement's conditional growth models have no claim, because the authors did not interpret them.

## End of run

12 turns, 4 minutes, $1.42 at API prices, result: success.
