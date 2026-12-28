# collins-2025 · claims · run 52112931562

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims tools; wc paper/*.txt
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
ls -la paper claims schemas| head -60; wc paper/*.txt; grep -n '^#' docs/protocol.md; awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md | head -c 28000
```

Result: not kept, because it reads the paper's text.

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
 "file_path": "paper/10.1016-j.neuropharm.2025.110541.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper papers/datasets/collins* papers/collins* 2>/dev/null; cat papers/datasets/collins-2025.yaml; grep -rl "15583892" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

```
-rw-r--r-- 1 runner runner 299 Dec 27 13:06 papers/datasets/collins-2025.yaml

paper:
total 4012
drwxr-xr-x  2 runner runner    4096 Dec 27 13:12 .
drwxr-xr-x 20 runner runner    4096 Dec 27 13:13 ..
-rw-r--r--  1 runner runner 4035801 Dec 27 13:12 10.1016-j.neuropharm.2025.110541.supp-EMS212194-supplement-Supplementary.docx
-rw-r--r--  1 runner runner   57540 Dec 27 13:12 10.1016-j.neuropharm.2025.110541.txt
# The datasets this paper is tested on (docs/paper-first.md).
schema_version: 1
paper: doi:10.1016/j.neuropharm.2025.110541
title: Increased c-Fos immunoreactivity in anxiety-related brain regions following paroxetine discontinuation
datasets:
- archive: zenodo
  id: '15583892'
  relation: primary
./targets/zenodo.json
./papers/manifest.yaml
./papers/match/zenodo-15583892.yaml
./papers/datasets/collins-2025.yaml
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
d=json.load(open('targets/zenodo.json'))
def f(o):
    if isinstance(o,dict):
        if any('15583892' in str(v) for v in o.values() if not isinstance(v,(dict,list))): print({k:v for k,v in o.items() if k in('id','title','name','description','doi','paper')})
        for k,v in o.items():
            if '15583892' in str(k): print(k,{a:b for a,b in v.items() if a in('title','description')} if isinstance(v,dict) else v)
            f(v)
    elif isinstance(o,list):
        for v in o:f(v)
f(d)
E
grep -niE "title|descri" papers/match/zenodo-15583892.yaml | cut -c1-1500
ls papers | head; mkdir -p $TMPDIR/x; cd $TMPDIR/x && unzip -qo "$OLDPWD"/paper/*.docx && ls -la word/media
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -l "Tukey" claims/*.yaml | xargs grep -l "no code\|No code\|links no" | head -5; grep -l "kind: link" claims/*2025.yaml | wc -l; head -60 claims/ashworth-2025.yaml
```

```
claims/alasfour-2024.yaml
claims/allen-2026.yaml
claims/arsenault-2019.yaml
claims/beinlich-2024.yaml
claims/bressan-2026.yaml
20
# Claims for Ashworth, Martenson, Shi, De Preter, Heinricher & Mancini, "Multi-timescale dynamics
# organize descending pain modulation" (bioRxiv doi:10.64898/2025.12.15.693905; the task names it
# "Multi-timescale Rhythmic Dynamics in Rostral Ventromedial Medulla Neurons", the title of its code
# repository), on dandiset 001708.
#
# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-21, protocol
# as stated in docs/protocol.md (version pilot-10).
#
# Text read: the bioRxiv preprint, version 4 (posted June 4, 2026), from a PDF supplied by a person,
# with its Supplementary Information (one supplement PDF, 13 pages: Tables S1 to S11, Figures S1
# to S11, and the notes "Spike train power spectra", "Technicalities of GP fitting", "Gaussian CDF
# Fits" and "Coherence vs correlation"). All in paper/10.64898-2025.12.15.693905.txt. The main text
# carries line numbers inside its sentences, so quotes are cut with "..." where a line number falls.
#
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cp $TMPDIR/x/word/media/image2.png $TMPDIR/s2.png; echo $TMPDIR; python3 -c "import scipy,statsmodels" ; python3 -c "
import scipy.stats as s
for F,a,b in [(23.55,2,30),(1.104,1,30),(1.27,2,30),(5.44,2,31),(3.106,1,31),(1.457,2,31),(7.645,2,30),(.0654,1,30),(.0287,2,30),(3.883,2,31),(6.518,1,31),(3.455,2,31),(10.74,2,30),(.2996,1,30),(.4369,2,30),(4.509,2,30),(.7383,1,30),(.1874,2,30),(3.527,2,31),(20.14,1,31),(5.744,2,31),(3.075,2,31),(3.39,1,31),(1.48,2,31),(3.554,2,31),(.0002,1,31),(.5051,2,31),(22.13,2,30),(4.168,1,30),(1.057,2,30),(.5851,2,30),(3.672,2,31),(1.52,1,31),(.7084,2,31),(3.177,2,31),(5.383,2,30),(.9301,2,30),(.1646,2,30),(1.116,2,31),(1.847,2,31),(1.835,2,31),(2.035,2,31),(.8491,2,31),(1.065,2,31),(3.477,2,31),(.5545,2,31),(4.183,2,30),(10.86,1,30),(2.684,2,30),(1.318,2,31),(2.243,2,30)]: print(F,a,b,round(s.f.sf(F,a,b),4))
for t,d in [(.9577,12),(.0894,9),(1.245,12),(2.448,12),(2.295,12),(.1971,12),(.1942,12)]: print(t,d,round(2*s.t.sf(t,d),4),round(s.t.sf(t,d),4))
"
```

```
Exit code 1
/tmp/claude-1001
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import scipy,statsmodels
ModuleNotFoundError: No module named 'scipy'
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import scipy.stats as s
ModuleNotFoundError: No module named 'scipy'
```

**Agent**

The full text and supplement are present, and the paper links no code. Next I'm checking whether the printed statistics are internally consistent, and looking at Supplementary Figure 2.

**Agent calls Bash**

```bash
cat > $TMPDIR/s.py <<'E'
from math import gamma,sqrt,pi
def t2(t,d):
    n=200000;h=t/n;c=gamma((d+1)/2)/sqrt(d*pi)/gamma(d/2)
    f=lambda x:c*(1+x*x/d)**(-(d+1)/2)
    return 1-2*h*(sum(f(i*h) for i in range(1,n))+(f(0)+f(t))/2)
print("treat/inter")
for F,d,p in [(23.55,30,.0001),(1.27,30,.2956),(5.44,31,.0094),(1.457,31,.2485),(7.645,30,.0021),(.0287,30,.9717),(3.883,31,.0313),(3.455,31,.0442),(10.74,30,.0003),(.4369,30,.6501),(4.509,30,.0194),(.1874,30,.8301),(3.527,31,.0417),(5.744,31,.0075),(3.075,31,.0605),(1.48,31,.2433),(3.554,31,.0408),(.5051,31,.6083),(22.13,30,.0001),(1.057,30,.36),(.5851,30,.5635),(.5819,30,.5652),(3.672,31,.037),(.7084,31,.5002),(3.177,31,.0556),(.1615,31,.8515),(5.383,30,.0101),(.9301,30,.4056),(.1646,30,.849),(.2348,30,.7922),(1.116,31,.3405),(1.776,31,.1861),(1.847,31,.1746),(.2558,31,.7759),(1.835,31,.1765),(1.036,31,.3668),(2.035,31,.1478),(.0658,31,.9365),(.8491,31,.4375),(.5326,31,.5923),(1.065,31,.3357),(1.561,31,.2259),(3.477,31,.0434),(.0338,31,.9668),(.5545,31,.5799),(.7456,31,.4828),(4.183,30,.0253),(2.684,30,.0852),(1.318,31,.2822),(.0491,31,.9522),(2.243,30,.1237),(2.207,30,.1276),(9.902,33,.0004),(7.708,33,.0018)]:
    q=(1+2*F/d)**(-d/2); print(F,d,p,round(q,4),"" if abs(q-p)<.0006 else "<<<")
print("day")
for F,d,p in [(1.104,30,.3017),(3.106,31,.0897),(.0654,30,.7999),(6.518,31,.0158),(.2996,30,.5882),(.7383,30,.397),(20.14,31,.0001),(3.39,31,.0752),(.0002,31,.9899),(4.168,30,.0501),(1.52,31,.227),(.1075,30,.7452),(10.86,30,.0026)]:
    q=t2(sqrt(F),d); print(F,d,p,round(q,4),"" if abs(q-p)<.0006 else "<<<")
print("t")
for t,d,p in [(.9577,12,.3571),(.0894,9,.9308),(1.245,12,.2368),(2.448,12,.0148),(2.295,12,.0405),(.1971,12,.8471),(.1942,12,.8492)]: print(t,d,p,round(t2(t,d),4))
E
python3 -I $TMPDIR/s.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/s2.png"
}
```

```
treat/inter
23.55 30 0.0001 0.0 
1.27 30 0.2956 0.2955 
5.44 31 0.0094 0.0094 
1.457 31 0.2485 0.2484 
7.645 30 0.0021 0.0021 
0.0287 30 0.9717 0.9717 
3.883 31 0.0313 0.0313 
3.455 31 0.0442 0.0442 
10.74 30 0.0003 0.0003 
0.4369 30 0.6501 0.6501 
4.509 30 0.0194 0.0194 
0.1874 30 0.8301 0.8301 
3.527 31 0.0417 0.0417 
5.744 31 0.0075 0.0076 
3.075 31 0.0605 0.0605 
1.48 31 0.2433 0.2433 
3.554 31 0.0408 0.0408 
0.5051 31 0.6083 0.6083 
22.13 30 0.0001 0.0 
[... 57 more lines not kept]
```

Result: no output.

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch,WebSearch"
}
```

Result: no output.

**Agent calls WebSearch**

```json
{
 "query": "GraphPad Prism 9 two-way ANOVA unequal sample sizes type III sum of squares",
 "allowed_domains": [
  "graphpad.com"
 ]
}
```

**Agent calls WebSearch**

```json
{
 "query": "GraphPad Prism ROUT method identify outliers default Q 1% column analysis",
 "allowed_domains": [
  "graphpad.com"
 ]
}
```

**Agent calls WebSearch**

```json
{
 "query": "GraphPad Prism 9 two-way ANOVA multiple comparisons simple effects within each row family Tukey \"one family per row\" main column effect",
 "allowed_domains": [
  "graphpad.com"
 ]
}
```

Result: the fetched text is not kept.

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml,sys
HEAD='''# Claims for Collins, Gullino, F., P., Bannerman & Sharp, "Increased c-Fos immunoreactivity in
# anxiety-related brain regions following paroxetine discontinuation" (Neuropharmacology 2025,
# doi:10.1016/j.neuropharm.2025.110541), on Zenodo record 15583892.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (version pilot-20).
#
# Text read: the full text in Europe PMC (PMC7618679, open access JATS, flattened), with main text,
# Methods, figure legends and Tables 1 and 2, and its supplement
# (EMS212194-supplement-Supplementary.docx: Supplementary Tables 1 to 3, Supplementary Figures 1
# and 2). Supplementary Figure 2 was looked at as an image. No PDF and no image of the main figures
# was supplied, so Figures 1 to 4 are known from their legends and the Results only, and their
# significance marks were not seen. Of the dataset, only the archive's title and description were read.
#
# Code: the paper links none. It names GraphPad Prism v9 (statistics) and the ImageJ Cell Counter
# plugin (manual counts).
#
# Data the paper describes. Male C57BL/6J mice, 7 weeks old on arrival, given paroxetine 10 mg/kg
# s.c. or saline once daily for 12 days, then 2 or 5 more days of saline (SAL), continued paroxetine
# (CON) or saline in place of paroxetine (discontinuation, DIS). 12 mice per group were tested on the
# elevated plus maze (EPM, 5 min); 6 to 7 per group were perfused 90 min later for c-Fos counts (day
# 2: SAL 6, CON 6, DIS 7; day 5: 6 each; 37 mice). Counts of c-Fos, TPH2, NeuN and their overlaps in
# dorsal DRN (dDRN), ventral DRN (vDRN) and MRN; c-Fos, TPH2, VGLUT3 and DAPI in vDRN; c-Fos with
# NeuN in PLC, ACC, OFC, BLA, PVN, dorsolateral and ventrolateral PAG; c-Fos per mm2 in the dentate
# gyrus and CA3 of dorsal and ventral hippocampus. A separate cohort of drug-naive mice was put on
# the EPM (n = 5 to 8) or in a clean home cage (n = 6).
#
# COMMON METHOD, which the criteria call "the common method". Each part is from the paper.
# - Value per mouse: the region's measure in three sections, averaged per mouse (Methods, c-Fos
#   quantification). The measure is the proportion in Supplementary Table 2 that each criterion
#   names. In hippocampus it is c-Fos cells per mm2: Supplementary Table 2 lists c-Fos/NeuN for all
#   of Table 2 and Fig. 4, but the Methods say NeuN was too dense to count there, and the Methods
#   are followed (the axes of Supplementary Figure 2d and 2e agree).
# - Scaling: percent of the SAL group mean of the same discontinuation day (Methods, c-Fos
#   quantification). SAL means are therefore 100 by construction.
# - Test: two-way ANOVA with treatment (SAL, CON, DIS) and day (2, 5) as between-subject factors and
#   their interaction, then Tukey's post-hoc test, p < 0.05 (Methods, Statistical analysis).
# - Outliers: "identified and removed using ROUT analysis" (same place).
#
# DETAILS THE PAPER LEAVES OPEN, with the readings used throughout:
# - Outliers. Neither ROUT's Q, nor what it was run on, nor (except one CON mouse in Fig. 2) which
#   mice it removed is stated. The printed residual degrees of freedom fix how many remained: 31
#   means all 37 mice, 30 means 36. Readings: (O1) the values the dataset gives, with any exclusion
#   it marks or leaves blank, when they give the printed degrees of freedom; (O2) ROUT within each
#   treatment-by-day group at Q = 1%, the value GraphPad's guide recommends. A claim of absence is
#   judged on the reading that gives the printed degrees of freedom, O1 first, the other shown.
# - Post-hoc family. Table 1's legend gives the Tukey tests "for significant effects of treatment",
#   read as (T1) SAL, CON and DIS means over both days, three comparisons. Where the text speaks of
#   one day, (T2) the three comparisons within that day, or (T3) all pairs of the six
#   treatment-by-day cells. All use the ANOVA's residual mean square. Each criterion says which.
# - Average over sections. Readings: (S1) the mean of the three sections' proportions; (S2) the
#   proportion of the counts summed over sections. S1 is the plainer reading of the Methods. This
#   matters only if the dataset gives counts per section.
# - Sums of squares for unequal groups are not stated. Type III is used, as GraphPad documents for
#   Prism's two-way ANOVA; type II is shown as a variant.
#
# Tolerances: the printed SEM of each group mean, the paper's own uncertainty.
#
# Slips in the paper that bear on the claims. The Results cite Fig. 1d for vDRN and MRN, which the
# legend puts in 1e and 1f, and Fig. 4a for ventral and 4b for dorsal dentate gyrus, which the legend
# has the other way round. Printed p-values that do not follow from their own statistic: EPM against
# home cage in dorsal dentate gyrus (t(12) = 2.448 gives two-sided p = 0.031, printed 0.0148),
# dorsolateral PAG treatment (F(2,31) = 1.065 gives 0.357, printed 0.33570) and vDRN c-Fos/TPH2 day
# (F(1,31) = 3.106 gives 0.0879, printed 0.0897). Others are noted at their claims.
'''
C=[]
def S(about,p,rel=None,stat=None,test='two-way ANOVA',n=None):
    d=dict(about=about,test=test)
    if stat:d['statistic']=stat
    d['p']=p
    if rel:d['p_relation']=rel
    if n:d['n']=n
    return d
def A(df,T,D,I,n=None):
    n=n or('37 mice (from the residual degrees of freedom)' if df==31 else '36 mice (from the residual degrees of freedom)')
    o=[]
    for a,(F,p),k in(('main effect of treatment',T,2),('main effect of day',D,1),('treatment by day interaction',I,2)):
        o.append(S(a,abs(p),'<' if p<0 else None,f'F({k},{df}) = {F}',n=n))
    return o
def P(about,p,rel=None):
    return S(about,p,rel,test="Tukey's post-hoc test")
def E(what,*v):
    names=['CON, day 2','DIS, day 2','CON, day 5','DIS, day 5']
    return [dict(quantity=f'{what}, {a}',value=m,tolerance=s,unit='% of SAL mean') for a,(m,s) in zip(names,v)]
def c(id,st,src,q,crit,stats=None,exp=None,dep=None):
    d=dict(id=id,statement=st,source=src,quote=q)
    if stats:d['statistics']=stats
    if exp:d['expected']=exp
    d['criterion']=crit
    if dep:d['depends_on']=dep
    C.append(d)
R1='Results, Paroxetine discontinuation increased c-Fos expression in DRN 5-HT neurons, paragraph '
R2='Results, Paroxetine discontinuation increased c-Fos expression in DRN 5-HT-glutamate co-releasing neurons, paragraph '
R3='Results, Paroxetine discontinuation increased c-Fos expression in ventral hippocampus'
R4='Results, Paroxetine discontinuation did not increase c-Fos expression in other anxiety-related brain regions, paragraph '
R5='Results, Effect of EPM exposure alone on c-Fos expression, paragraph 2'
CF='c-Fos neurons as a proportion of NeuN neurons (c-Fos/NeuN, Supplementary Table 2)'
CT='c-Fos/TPH2 double-labelled neurons as a proportion of TPH2 neurons (Supplementary Table 2; Fig. 1 legend)'
MM='c-Fos neurons per mm2 (Methods, c-Fos quantification)'

c('fig1c-cfos-in-tph2-and-non-tph2-neurons',
 'In the dorsal DRN, ventral DRN and MRN, c-Fos is found both in TPH2-positive (5-HT) neurons and in TPH2-negative neurons.',
 R1+'1; Figure 1C',
 'C-Fos immunoreactive neurons co-localised TPH2 in both the dorsal and ventral DRN as well as the MRN ... c-Fos was also detected in DRN and MRN neurons that were immunonegative for TPH2, i.e. non-5-HT neurons',
 'The paper shows this with example images and gives no test. Judged on the manual counts of c-Fos/TPH2 double-labelled and c-Fos-positive TPH2-negative neurons (Methods, c-Fos quantification; Supplementary Table 3). Reproduced when both kinds have counts above zero in each of the three regions; partially reproduced when that holds in one or two regions. The number of mice with each kind is reported.')
c('table1-ddrn-cfos-increase',
 'Paroxetine discontinuation increases the number of c-Fos neurons in the dorsal DRN compared with both continued paroxetine and saline.',
 R1+'2; Table 1, dDRN c-Fos row and legend (*)',
 'In the dorsal DRN, paroxetine discontinuation increased the number of c-Fos immunoreactive neurons compared to both continued paroxetine and saline controls',
 f'Measure, {CF}, by the common method, Tukey reading T1 (Table 1 legend). Reproduced when the main effect of treatment and both comparisons, DIS above SAL and DIS above CON, have p < 0.05 and the four group means are within tolerance. Partially reproduced when the main effect holds but one comparison or any mean does not. Not reproduced otherwise.',
 A(30,(22.13,-.0001),(4.168,.0501),(1.057,.36))+[P('SAL against DIS',.0007),P('CON against DIS',.0001,'<')],
 E('dDRN c-Fos',(63.7,12.9),(131.4,12.9),(92.5,2.5),(152.7,10.87)))
c('fig1d-ddrn-cfos-tph2-increase',
 'Paroxetine discontinuation increases the proportion of dorsal DRN TPH2 neurons that express c-Fos compared with both continued paroxetine and saline, whichever the discontinuation day.',
 R1+'2; Figure 1D',
 'paroxetine discontinuation increased the number of c-Fos/TPH2 double-labelled neurons (as a proportion of the total number of TPH2 immunoreactive neurons) compared to continued paroxetine and saline controls ... This was evident as a main effect of treatment, regardless of discontinuation day',
 f'Measure, {CT}, by the common method, Tukey reading T1, as the text ties the effect to treatment regardless of day. Reproduced when the main effect of treatment and both comparisons, DIS above SAL and DIS above CON, have p < 0.05 while the effect of day and the interaction do not. Partially reproduced when the main effect and at least one of the two comparisons hold but another part fails. Not reproduced otherwise. The group means are printed only in the figure.',
 A(30,(23.55,-.0001),(1.104,.3017),('1.270',.2956))+[P('SAL against DIS',.0002),P('CON against DIS',.0001,'<')])
c('table1-vdrn-cfos-increase',
 'Paroxetine discontinuation increases the number of c-Fos neurons in the ventral DRN compared with both continued paroxetine and saline.',
 R1+'3; Table 1, vDRN c-Fos row and legend (†)',
 'In the ventral DRN, paroxetine discontinuation increased the overall number of c-Fos immunoreactive neurons compared to continued paroxetine and saline controls',
 f'Measure, {CF}, by the common method, Tukey reading T1 (Table 1 legend). Reproduced when the main effect of treatment and both comparisons, DIS above SAL and DIS above CON, have p < 0.05 and the four group means are within tolerance. Partially reproduced when the main effect holds but one comparison or any mean does not. Not reproduced otherwise.',
 A(31,(3.672,.037),('1.520',.227),(.7084,.5002))+[P('SAL against DIS',.0382),P('CON against DIS',.0017)],
 E('vDRN c-Fos',(87.7,20.6),(165.6,33.2),(71.4,15.8),(113.3,8.9)))
c('fig1e-vdrn-cfos-tph2-increase',
 'Paroxetine discontinuation increases the proportion of ventral DRN TPH2 neurons that express c-Fos compared with continued paroxetine, with only a trend compared with saline and no treatment by day interaction.',
 R1+'3; Figure 1E (cited in the text as Fig. 1d)',
 'Paroxetine discontinuation also significantly increased the overall number of c-Fos/TPH2 double-labelled neurons compared to continued paroxetine, and there was a trend towards an increase compared to saline controls ... although there was no significant treatment*day interaction',
 f'Measure, {CT}, by the common method, Tukey reading T1 ("overall number"). Reproduced when the main effect of treatment and DIS above CON have p < 0.05, the DIS mean is above SAL with p of 0.05 or more, and the interaction is not significant. Partially reproduced when DIS above CON holds but another part fails. Not reproduced otherwise. The paper sets no bound for "trend"; the p-value is reported beside the printed 0.0894.',
 A(31,('5.440',.0094),(3.106,.0897),(1.457,.2485))+[P('CON against DIS',.009),P('SAL against DIS',.0894)])
c('fig1f-mrn-no-increase-over-saline',
 'Paroxetine discontinuation does not increase the proportion of MRN TPH2 neurons that express c-Fos compared with saline.',
 R1+'4; Figure 1F (cited in the text as Fig. 1d)',
 'In contrast to the DRN, paroxetine discontinuation did not increase the number of c-Fos/TPH2 double-labelled neurons in the MRN compared to saline controls',
 f'A claim of absence. Measure, {CT}, by the common method, Tukey reading T1. Reproduced when the SAL against DIS comparison has p of 0.05 or more, or DIS is below SAL; not reproduced when DIS is above SAL at p < 0.05. The paper prints no p-value for this comparison. The difference is reported either way.')
c('fig1f-mrn-dis-above-con',
 'In the MRN, the proportion of TPH2 neurons that express c-Fos is higher after paroxetine discontinuation than under continued paroxetine.',
 R1+'4; Figure 1F (cited in the text as Fig. 1d)',
 'post-hoc tests showed that there were more in the discontinuation group than in the group receiving continued paroxetine',
 f'Measure, {CT}, by the common method, Tukey reading T1. Reproduced when the main effect of treatment and DIS above CON both have p < 0.05; partially reproduced when only one of them does; not reproduced otherwise. The effect of day and the interaction are reported beside the printed values.',
 A(30,(7.645,.0021),(.0654,.7999),(.0287,.9717))+[P('CON against DIS',.0015)])
c('table1-mrn-cfos-reduced-by-continued-paroxetine',
 'In the MRN, continued paroxetine lowers the number of c-Fos neurons compared with saline, and the number returns to control levels after discontinuation.',
 R1+'4; Table 1, MRN c-Fos row and legend (††)',
 'Notably, continued paroxetine reduced the number of c-Fos immunoreactive neurons compared to saline controls, and c-Fos expression returned to control levels following discontinuation',
 f'Measure, {CF}, by the common method, Tukey reading T1 (Table 1 legend). Reproduced when CON is below SAL and below DIS, each at p < 0.05, DIS does not differ from SAL, and the four group means are within tolerance. Partially reproduced when CON is below SAL at p < 0.05 but another part fails. Not reproduced otherwise.',
 A(30,(5.383,.0101),(.1075,.7452),(.9301,.4056))+[P('SAL against CON',.0458),P('CON against DIS',.0126)],
 E('MRN c-Fos',(65.4,6.9),(104.2,10.1),(81.5,7.3),(95.6,10.6)))
c('table1-tph2-number-unchanged',
 'Treatment has no significant effect on the number of TPH2 neurons in the dorsal DRN, ventral DRN or MRN.',
 R1+'5; Table 1, TPH2 rows',
 'There were no significant effects of any treatment on the number of TPH2 expressing neurons in either the DRN or MRN',
 'A claim of absence. Measure, TPH2 neurons as a proportion of NeuN neurons (TPH2/NeuN, Supplementary Table 2), by the common method, one ANOVA per region. Reproduced when the main effect of treatment has p of 0.05 or more in all three regions; not reproduced when it is below 0.05 in any. The interaction and the group means are reported beside Table 1 (CON then DIS, % of SAL; dDRN 102.4 and 102.3 on day 2, 91.7 and 110.3 on day 5; vDRN 96.6 and 112.0, 89.6 and 113.5; MRN 95.9 and 95.9, 97.0 and 109.3).',
 [S('dDRN, main effect of treatment',.5635,stat='F(2,30) = 0.5851'),S('dDRN, interaction',.5652,stat='F(2,30) = 0.5819'),
  S('vDRN, main effect of treatment',.0556,stat='F(2,31) = 3.177'),S('vDRN, interaction',.8515,stat='F(2,31) = 0.1615'),
  S('MRN, main effect of treatment',.849,stat='F(2,30) = 0.1646'),S('MRN, interaction',.7922,stat='F(2,30) = 0.2348')])
NT='c-Fos-positive TPH2-negative neurons as a proportion of all TPH2-negative neurons (Results, same paragraph)'
c('supptable3-ddrn-non-tph2-cfos',
 'In the dorsal DRN, c-Fos in TPH2-negative neurons is higher after discontinuation than under continued paroxetine, but not significantly different from saline.',
 R1+'5; Supplementary Table 3, dDRN row',
 'in the dorsal DRN, the number of these neurons was greater in the discontinuation versus continuation group, but this effect was not significant from saline controls',
 f'Measure, {NT}, by the common method, Tukey reading T1 (the legend of Supplementary Table 3 ties the test to the effect of treatment). Reproduced when DIS is above CON at p < 0.05, SAL against DIS has p of 0.05 or more, and the four group means are within tolerance. Partially reproduced when DIS above CON holds but another part fails. Not reproduced otherwise.',
 A(30,(4.183,.0253),(10.86,.0026),(2.684,.0852))+[P('CON against DIS',.0192)],
 E('dDRN c-Fos in TPH2-negative neurons',(57.3,7.9),(89.0,10.0),(104.0,7.1),(143.7,19.5)))
c('supptable3-vdrn-mrn-non-tph2-cfos-unchanged',
 'Discontinuation has no effect on c-Fos in TPH2-negative neurons of the ventral DRN or MRN.',
 R1+'5; Supplementary Table 3, vDRN and MRN rows',
 'There were generally no effects of discontinuation on the number of c-Fos positive neurons that were immunonegative for TPH2 (as a proportion of the total number of TPH2 immunonegative neurons)',
 f'A claim of absence. Measure, {NT}, by the common method, one ANOVA per region. Reproduced when neither the main effect of treatment nor the interaction has p < 0.05 in either region; not reproduced when any does. The group means are reported beside Supplementary Table 3 (CON then DIS, % of SAL; vDRN 87.8 and 121.9 on day 2, 83.7 and 110.3 on day 5; MRN 63.0 and 101.3, 89.1 and 81.2).',
 [S('vDRN, main effect of treatment',.2822,stat='F(2,31) = 1.318'),S('vDRN, interaction',.9522,stat='F(2,31) = 0.0491'),
  S('MRN, main effect of treatment',.1237,stat='F(2,30) = 2.243'),S('MRN, interaction',.1276,stat='F(2,30) = 2.207')])
c('fig1de-day5-persists-dorsal-not-ventral',
 'The increase in c-Fos/TPH2 double-labelled neurons is still present five days after discontinuation in the dorsal DRN but not in the ventral DRN.',
 R1+'6; Figure 1D and 1E',
 'This effect persisted on discontinuation day five in the dorsal DRN but not the ventral DRN',
 f'Measure, {CT}, by the common method. The paper prints no test for day 5 alone, and neither region has a treatment by day interaction. Two details are open. The comparison group is (a) SAL ("above saline-control levels in the dorsal DRN", same paragraph) or (b) CON. The post-hoc family is T2 or T3. Under each of the four combinations the claim holds when, on day 5, DIS is above the comparison group at p < 0.05 in dDRN and not in vDRN. Reproduced when it holds under at least one combination, which is named; partially reproduced when under none but dDRN is significant on day 5 under at least one; not reproduced otherwise. Reading (a) with T2 is the one the text best supports.')
c('fig2a-vglut3-tph2-mostly-ventral-drn',
 'Most neurons double-labelled for VGLUT3 and TPH2 lie in the ventral DRN, with sparse labelling in the other DRN subregions and the MRN.',
 R2+'1; Figure 2A',
 'We found the majority of neurons double-labelled for VGLUT3 and TPH2 in the ventral DRN ( Fig. 2a ), with sparse labelling in other DRN subregions or the MRN',
 'The paper shows this with example images and gives no numbers or test. Needs VGLUT3/TPH2 counts (Methods, c-Fos quantification) in dDRN and MRN as well as vDRN. "Majority" is read as more than half. Two readings of the measure are allowed, (a) the share of all VGLUT3/TPH2 neurons counted that lie in vDRN, and (b) the proportion of TPH2 neurons that are VGLUT3-positive (Supplementary Table 2) being higher in vDRN than in each other region. Reproduced when (a) is above one half or (b) holds, over all mice; the notebook shows both. Counts from vDRN alone cannot test it.')
c('fig2b-triple-labelled-increase-day2',
 'Two days after paroxetine discontinuation, but not five, the proportion of ventral DRN VGLUT3/TPH2 neurons that express c-Fos is higher than under both continued paroxetine and saline.',
 R2+'2; Figure 2B',
 'Post-hoc tests showed that two days of paroxetine discontinuation increased the number of c-Fos/VGLUT3/TPH2 neurons compared to both continued paroxetine and saline controls, but this effect was not evident on discontinuation day five',
 'Measure, c-Fos/VGLUT3/TPH2 triple-labelled neurons as a proportion of VGLUT3/TPH2 neurons (Supplementary Table 2), in vDRN, by the common method. The per-day post-hoc p-values are only marked in the figure, and the family is open, T2 or T3. Reproduced when, under either, the interaction has p < 0.05, DIS is above SAL and above CON at p < 0.05 on day 2, and neither comparison is significant on day 5. Partially reproduced when DIS is above at least one of the two on day 2 and neither comparison is significant on day 5, but another part fails. Not reproduced otherwise. The printed CON against DIS p = 0.0245 is read as T1, as it follows the main effect. The legend (SAL 5 to 6, CON 5 after one outlier was excluded, on day 2) and the printed F(2,31), which needs all 37 mice, disagree; the test is run with and without the excluded mouse if the dataset has it, and the claim is reproduced if either matches.',
 A(31,(3.883,.0313),(6.518,.0158),(3.455,.0442))+[P('CON against DIS',.0245)])
c('fig2b-vglut3-negative-increase',
 'Paroxetine discontinuation increases c-Fos in ventral DRN TPH2 neurons that lack VGLUT3 compared with both continued paroxetine and saline, with no difference between days.',
 R2+'2; Figure 2B',
 'paroxetine discontinuation increased c-Fos expression in TPH2-immunopostive VGLUT3-immunonegative neurons in the ventral DRN compared to continued paroxetine and saline controls, but this effect did not differ between discontinuation days',
 'Measure, c-Fos/TPH2 VGLUT3-negative neurons in vDRN, by the common method, Tukey reading T1. The denominator is not stated and Supplementary Table 2 has no row for it. Readings are (a) all TPH2-positive VGLUT3-negative neurons, by analogy with the triple-labelled row, and (b) all TPH2 neurons, as in the c-Fos/TPH2 row. Reproduced when, under either, the main effect of treatment and both comparisons, DIS above SAL and DIS above CON, have p < 0.05 while the effect of day and the interaction do not. Partially reproduced when the main effect and at least one comparison hold but another part fails. Not reproduced otherwise. The paper prints no post-hoc p-values here.',
 A(30,(10.74,.0003),(.2996,.5882),(.4369,.6501)))
c('fig2c-vglut3-tph2-decrease',
 'The proportion of ventral DRN TPH2 neurons that co-express VGLUT3 is lower after paroxetine discontinuation than in saline controls, with a modest reduction under continued paroxetine.',
 R2+'3; Figure 2C',
 'continued paroxetine produced a modest reduction in the number of neurons co-expressing TPH2 and VGLUT3 compared to saline controls (as a proportion of the total number of TPH2 neurons), which was then significantly decreased following discontinuation',
 'Measure, VGLUT3/TPH2 neurons as a proportion of TPH2 neurons (Supplementary Table 2), in vDRN, by the common method, Tukey reading T1. The only post-hoc result printed is SAL against DIS, so the reduction under CON is judged on its direction. Reproduced when the main effect of treatment and DIS below SAL have p < 0.05 and the CON mean over both days lies between DIS and SAL. Partially reproduced when DIS is below SAL at p < 0.05 but another part fails. Not reproduced otherwise. The CON against DIS and SAL against CON comparisons are reported.',
 A(30,(4.509,.0194),(.7383,.397),(.1874,.8301))+[P('SAL against DIS',.016)])
c('fig4-vdg-increase-day2',
 'Paroxetine discontinuation increases c-Fos in the dentate gyrus of the ventral hippocampus compared with saline on day two but not on day five.',
 R3+'; Figure 4B by the legend (cited in the text as Fig. 4a)',
 'Compared to saline controls, paroxetine discontinuation increased the number of c-Fos immunoreactive neurons in the dentate gyrus of the ventral hippocampus on discontinuation day two, but not on day five',
 f'Measure, {MM}, in the ventral dentate gyrus, by the common method. The family of the day-specific post-hoc test is open, T2 or T3. Reproduced when, under either, the interaction has p < 0.05, DIS is above SAL at p < 0.05 on day 2, and DIS is not above SAL at p < 0.05 on day 5. Partially reproduced when the day 2 and day 5 comparisons hold without the interaction, or the interaction holds and DIS is above SAL only under T1. Not reproduced otherwise. The printed SAL against DIS p = 0.0477 may be T1 or day 2 alone; all are shown beside it.',
 A(31,(3.527,.0417),(20.14,-.0001),(5.744,.0075))+[P('SAL against DIS',.0477)])
c('fig4-ddg-no-effect',
 'Paroxetine discontinuation has no effect on c-Fos in the dentate gyrus of the dorsal hippocampus.',
 R3+'; Figure 4A by the legend (cited in the text as Fig. 4b)',
 'Discontinuation had no effect on the number of c-Fos-immunoreactive neurons in either the dentate gyrus (no main effect of treatment',
 f"A claim of absence. Measure, {MM}, in the dorsal dentate gyrus, by the common method. Reproduced when neither the main effect of treatment nor the interaction has p < 0.05; not reproduced when either does. The paper also prints a Tukey CON against DIS p = 0.0484 and still concludes there is no effect, so the T1 comparisons are reported and do not decide the outcome.",
 A(31,(3.075,.0605),('3.390',.0752),('1.480',.2433))+[P('CON against DIS',.0484)])
def absent(id,name,row,src,q,T,D,I,m,measure,pre=''):
    c(id,f'Paroxetine discontinuation has no effect on c-Fos in the {name}.',src+f'; Table 2, {row} row',q,
     f'A claim of absence. Measure, {measure}, by the common method. Reproduced when neither the main effect of treatment nor the interaction has p < 0.05; not reproduced when either does. The group means are reported beside Table 2 (CON then DIS, % of SAL; {m[0]} and {m[1]} on day 2, {m[2]} and {m[3]} on day 5).'+pre,A(31,T,D,I))
absent('table2-dca3-no-effect','CA3 region of the dorsal hippocampus','dCA3',R3,'Discontinuation had no effect on the number of c-Fos-immunoreactive neurons in ... or CA3 region ( Table 2 ) of the dorsal hippocampus',(1.116,.3405),(1.683,.2041),(1.776,.1861),('70.1','104.4','106.1','103.7'),MM)
absent('table2-vca3-no-effect','CA3 region of the ventral hippocampus','vCA3',R3,'There was no effect of treatment on c-Fos expression in the CA3 subregion of the ventral hippocampus',(1.847,.1746),(.9719,.3318),(.2558,.7759),('77.7','96.2','89.4','111.5'),MM)
c('fig4c-plc-reduced-by-continued-paroxetine',
 'In the prelimbic cortex, continued paroxetine lowers c-Fos compared with saline.',
 R4+'1; Figure 4C',
 'In the PLC, continued paroxetine reduced c-Fos expression compared to saline controls',
 f'Measure, {CF}, by the common method, Tukey reading T1. The sentence states a SAL against CON difference, but the only p-value printed for it is labelled CON against DIS (p = 0.0445), which the same sentence calls not different. The claim is judged on the words. Reproduced when the main effect of treatment and CON below SAL have p < 0.05; partially reproduced when only one of them does; not reproduced otherwise. The CON against DIS p-value is reported, to show which comparison the printed value belongs to.',
 A(31,(3.554,.0408),(.0002,.9899),(.5051,.6083))+[P('printed as CON against DIS',.0445)])
c('fig4c-plc-no-increase-after-discontinuation',
 'In the prelimbic cortex, c-Fos after paroxetine discontinuation does not differ significantly from saline or from continued paroxetine.',
 R4+'1; Figure 4C',
 'paroxetine discontinuation did not significantly differ from continued paroxetine or saline controls',
 f'A claim of absence. Measure, {CF}, by the common method, Tukey reading T1. Reproduced when neither SAL against DIS nor CON against DIS has p < 0.05; not reproduced when either does. The text prints CON against DIS p = 0.0445, which contradicts the sentence unless the label is wrong (see fig4c-plc-reduced-by-continued-paroxetine). The outcome says which comparison, if any, was significant.')
q3='There were no effects of paroxetine discontinuation on the number of c-Fos immunoreactive neurons in the ACC, OFC or BLA'
absent('table2-acc-no-effect','anterior cingulate cortex','ACC',R4+'1',q3,(1.835,.1765),(.3303,.5696),(1.036,.3668),('52.9','115.9','93.6','102.7'),CF)
absent('table2-ofc-no-effect','orbitofrontal cortex','OFC',R4+'1',q3,(2.035,.1478),(.0764,.7841),(.0658,.9365),('69.2','79.5','69.7','89.1'),CF)
absent('table2-bla-no-effect','basolateral amygdala','BLA',R4+'1',q3,(.8491,.4375),(.0628,.8039),(.5326,.5923),('94.1','132.5','106.9','108.6'),CF)
q4='There were also no effects of paroxetine discontinuation on c-Fos in the dorsolateral PAG or PVN'
absent('table2-dlpag-no-effect','dorsolateral periaqueductal grey','Dorsolateral PAG',R4+'2',q4,(1.065,.3357),('1.480',.2329),(1.561,.2259),('65.5','94.1','100.7','93.4'),CF,' The printed treatment p of 0.33570 does not follow from F(2,31) = 1.065, which gives 0.357.')
absent('table2-pvn-no-effect','paraventricular nucleus of the hypothalamus','PVN',R4+'2',q4,(.5545,.5799),(.0181,.8938),(.7456,.4828),('102.3','122.3','115.8','104.5'),CF)
c('table2-vlpag-main-effect-without-pairwise-difference',
 'In the ventrolateral periaqueductal grey there is a main effect of treatment on c-Fos, but no two groups differ in post-hoc tests.',
 R4+'2; Table 2, Ventrolateral PAG row and legend (*)',
 'Although there was a main effect of treatment on the number of c-Fos immunoreactive neurons in the ventrolateral PAG, post-hoc tests found no significant differences between groups',
 f'Measure, {CF}, by the common method, Tukey reading T1, the comparisons that follow a main effect. Reproduced when the main effect of treatment has p < 0.05, none of the three comparisons does, and the four group means are within tolerance. Partially reproduced when no comparison is significant but the main effect or a mean fails, or when the main effect holds and a comparison is significant. Not reproduced otherwise. T2 is shown as a variant.',
 A(31,(3.477,.0434),(.0406,.8415),(.0338,.9668)),
 E('vlPAG c-Fos',(96.4,11.4),(123.0,11.5),(96.1,7.0),(118.3,9.6)))
TT="Values are per-mouse means over three sections, as a percent of the home cage group mean (Supplementary Figure 2 legend). Student's t-test, EPM against home cage (Methods, Statistical analysis), equal variances, p < 0.05. The paper does not say one- or two-sided; two-sided is used, as the other printed p-values follow from their t only two-sided. Outlier readings O1 and O2 as in the opening comment."
def t(a,s,p,n):return S(a,p,stat=s,test="Student's t-test",n=n)
N='6 home cage and 8 EPM mice'
c('suppfig2abc-epm-no-effect-on-5ht-neurons',
 'In drug-naive mice, EPM exposure compared with home cage does not alter the proportion of TPH2 neurons that express c-Fos in the dorsal DRN, ventral DRN or MRN.',
 R5+'; Supplementary Figure 2A to 2C',
 'EPM exposure (compared to homecage exposure) did not alter the number of c-Fos/TPH2 double-labelled neurons in either the dorsal DRN ... or ventral DRN ... or the MRN',
 f'A claim of absence. Measure, {CT}. {TT} Reproduced when no region has p < 0.05; not reproduced when any does.',
 [t('dDRN','t(12) = 0.9577',.3571,N),t('vDRN','t(9) = 0.0894',.9308,'6 home cage and 5 EPM mice'),t('MRN','t(12) = 1.245',.2368,N)])
c('suppfig2d-epm-increases-ddg',
 'In drug-naive mice, EPM exposure increases c-Fos in the dentate gyrus of the dorsal hippocampus compared with home cage.',
 R5+'; Supplementary Figure 2D',
 'EPM exposure increased the number of c-Fos immunoreactive neurons in the dentate gyrus of both the dorsal',
 f'Measure, {MM}. {TT} Reproduced when EPM is above home cage at p < 0.05; not reproduced otherwise. The printed p = 0.0148 does not follow from t(12) = 2.448, which gives 0.031 two-sided and 0.015 one-sided; both are reported and either is below 0.05.',
 [t('dorsal dentate gyrus','t(12) = 2.448',.0148,N)])
c('suppfig2e-epm-increases-vdg',
 'In drug-naive mice, EPM exposure increases c-Fos in the dentate gyrus of the ventral hippocampus compared with home cage.',
 R5+'; Supplementary Figure 2E',
 'EPM exposure increased the number of c-Fos immunoreactive neurons in the dentate gyrus of both the dorsal ... and ventral hippocampus',
 f'Measure, {MM}. {TT} Reproduced when EPM is above home cage at p < 0.05; not reproduced otherwise.',
 [t('ventral dentate gyrus','t(12) = 2.295',.0405,N)])
c('suppfig2fg-epm-no-effect-on-plc-bla',
 'In drug-naive mice, EPM exposure does not increase c-Fos in the prelimbic cortex or basolateral amygdala compared with home cage.',
 R5+'; Supplementary Figure 2F and 2G',
 'but not in the PLC ... or BLA',
 f'A claim of absence. Measure, {CF}. {TT} Reproduced when neither region has p < 0.05; not reproduced when either does.',
 [t('PLC','t(12) = 0.1971',.8471,N),t('BLA','t(12) = 0.1942',.8492,N)])
BM="Per mouse, time in open arms, entries to open arms and total distance on the 5 min EPM test, 12 mice per group. One-way ANOVA over SAL, CON and DIS, then Fisher's Least Significant Difference (Supplementary Table 1 legend), p < 0.05. The paper says these data were presented in Collins et al. (2024) and names no deposit for them."
def F(a,s,p):return S(a,p,stat='F(2,33) = '+s,test='one-way ANOVA',n='12 mice per group')
def E2(rows):return [dict(quantity=q,value=v,tolerance=s,**({'unit':u} if u else {})) for q,v,s,u in rows]
RB=R1+'1; Supplementary Table 1, '
c('supptable1-epm-anxiety-day2',
 'Two days after paroxetine discontinuation, mice spend less time in the open arms of the EPM, enter them less often and travel less than both saline and continued paroxetine mice.',
 RB+'discontinuation day 2',
 'two but not five days after paroxetine discontinuation, male mice show evidence of increased anxiety-like behaviour on the EPM, evident as reduced time spent in and entries to the open arms, as well as reduced distance travelled on the EPM',
 BM+' Reproduced when, for all three measures on day 2, the ANOVA and both comparisons (DIS below SAL, DIS below CON) have p < 0.05 and the group means are within tolerance. Partially reproduced when the tests hold for at least one measure but some test or mean fails. Not reproduced otherwise. The table labels distance in cm, but 12.0 over 5 min fits metres; distance is compared after converting the dataset to the unit that puts it on this scale, and this is stated.',
 [F('time in open arms','9.902',.0004),F('entries to open arms','7.708',.0018),F('total distance','7.415',.0022)]+
 [S(f'{g} against DIS, each measure',.01,'<',test="Fisher's Least Significant Difference") for g in('SAL','CON')],
 E2([(f'{m}, {g}, day 2',v,s,u) for m,u,r in(('time in open arms','s',((31.6,4.1),(37.9,5.4),(12.9,2.1))),('entries to open arms',None,((5.7,.7),(6.6,.7),(3.3,.4))),('total distance','as printed (labelled cm)',((12.0,.5),(12.3,.6),(9.7,.4)))) for g,(v,s) in zip(('SAL','CON','DIS'),r)]))
c('supptable1-epm-no-anxiety-day5',
 'Five days after paroxetine discontinuation, treatment has no significant effect on open arm time, open arm entries or distance travelled on the EPM.',
 RB+'discontinuation day 5',
 'two but not five days after paroxetine discontinuation, male mice show evidence of increased anxiety-like behaviour on the EPM',
 'A claim of absence. '+BM+' Reproduced when the ANOVA has p of 0.05 or more for all three measures on day 5; not reproduced when any is below 0.05. The group means are reported beside Supplementary Table 1 (SAL, CON, DIS; time 30.7, 17.1, 28.2 s; entries 4.1, 2.9, 4.3; distance 9.2, 8.3, 10.7).',
 [F('time in open arms','1.451',.249),F('entries to open arms','1.100',.3449),F('total distance','2.588',.0908)])
doc=dict(schema_version=2,dataset=dict(archive='zenodo',id='15583892',doi='10.5281/zenodo.15583892'),paper='doi:10.1016/j.neuropharm.2025.110541',claims=C)
class D(yaml.SafeDumper):
    def ignore_aliases(self,d):return True
b=yaml.dump(doc,Dumper=D,sort_keys=False,allow_unicode=True,width=96)
HEAD=HEAD.replace('Collins, Gullino, F., P., Bannerman & Sharp, ','Collins et al., ')
open('claims/collins-2025.yaml','w').write(HEAD+b)
print(len(C),sum('quote' in x for x in C),sum('statistics' in x for x in C),sum('criterion' in x for x in C),sum('expected' in x for x in C))
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/collins-2025.yaml paper/*.txt; grep -nE "—|[Rr]ather|: .*: " claims/collins-2025.yaml; tail -n +75 claims/collins-2025.yaml | head -90; git status --short; grep -n "^dataset" claims/*2026.yaml | wc -l; ls claims/*2026.yaml | wc -l; grep -L "^dataset" $(grep -l 'zenodo' papers/datasets/*.yaml | sed 's#papers/datasets#claims#') 2>/dev/null | head -4
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i "s/schema_version=2,dataset=dict([^)]*),/schema_version=2,/" $TMPDIR/gen.py && python3 $TMPDIR/gen.py && python tools/claims_check.py claims/collins-2025.yaml paper/*.txt; head -5 claims/collins-2025.yaml; grep -n -A3 "^schema_version" claims/collins-2025.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/collins-2025.yaml` with 34 claims. The checker reports 0 problems.

**Text read**
- I read the Europe PMC full text (PMC7618679), including the Methods, legends and Tables 1 and 2. I also read the supplement: Supplementary Tables 1 to 3 and the legends of Supplementary Figures 1 and 2. I viewed Supplementary Figure 2 as an image.
- The paper links no code. Of the dataset, I read only its title and archive description.

**Counts**

| | Claims |
|---|---|
| Total | 34 |
| With a quote | 34 |
| With statistics | 29 |
| With a criterion | 34 |
| With expected values | 6 |

Expected values use the printed SEM as tolerance. For claims of absence, the criterion lists any printed group means, but the test alone decides the outcome.

**Details the paper leaves open, and the readings named**
- **Outliers (ROUT):** the paper gives neither the Q value nor what the test was run on, and it doesn't identify the mice removed.
  - One reading uses the dataset's own values and marked exclusions, when they give the printed degrees of freedom.
  - The other runs ROUT per group at Q = 1%, which [GraphPad's guide](https://www.graphpad.com/guides/prism/latest/statistics/stat_how_to_removing_outliers.htm) recommends.
- **Tukey comparisons:** treatment means over both days, the three comparisons within one day, or all six cells.
- **Averaging over sections:** the mean of the section proportions, or the proportion of the summed counts.
- **c-Fos in VGLUT3-negative TPH2 neurons:** the denominator is either VGLUT3-negative TPH2 neurons or all TPH2 neurons.
- **Persistence to day five:** no test is printed. The comparison group is either saline or continued paroxetine.
- **"Majority" of VGLUT3/TPH2 neurons in ventral DRN:** the share of all double-labelled neurons, or the proportion of TPH2 neurons compared across regions.
- **Standard choices, stated as such:**
  - Sums of squares are type III, following [GraphPad's documentation](https://www.graphpad.com/guides/prism/latest/statistics/how_prism_computes_two-way_anova.htm), with type II as a variant. I found no page specific to Prism 9.
  - The t-tests are two-sided with equal variances.

**Inconsistencies in the paper, noted in the file**
- **Prelimbic cortex:** the text says discontinuation did not differ from continued paroxetine, yet prints p = 0.0445 for that comparison. I judged the claim on the words.
- **EPM exposure, dorsal dentate gyrus:** t(12) = 2.448 gives p = 0.031 two-sided, not the printed 0.0148.
- **Other p-values:** two smaller mismatches between a printed p and its F are listed in the opening comment.
- **Figure 2B:** the legend's group sizes disagree with the printed degrees of freedom.
- **Figure 4:** the panel letters for dorsal and ventral dentate gyrus are swapped between text and legend.

**Missing from what was supplied**
- There was no PDF and no image of the main figures. The significance marks in Figures 1, 2 and 4, and group means shown only there, could not be read. The day-specific criteria for Figures 2B and 4 therefore rest on the text.
- The EPM behaviour in Supplementary Table 1 was first presented in Collins et al. (2024), and the paper names no deposit for it. The two behaviour claims may not be testable on this dataset.

## End of run

18 turns, 4 minutes, $1.77 at API prices, result: success.
