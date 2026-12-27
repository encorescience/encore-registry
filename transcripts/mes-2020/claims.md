# mes-2020 · claims · run 51890279918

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
ls -la paper claims; wc paper/*.txt; grep -rl -i "11447811\|mes-2020" --include=* . 2>/dev/null | grep -v '^./.git/' | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; cat paper/*.txt | head -c 90000; echo; ls papers | head -30; grep -rl "11447811" papers claims docs 2>/dev/null | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -n "^#\|^---" paper/*.txt | head -60; grep -v '^\s*$' paper/*.txt | cut -d: -f1- | head -c 48000 | tail -c +2000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
ls papers papers/datasets | head -20; cat papers/datasets/mes-2020.yaml; grep -rn -A12 "11447811" papers --include=*.yaml | head -60; grep -ln "RNA-seq\|DESeq2\|qPCR" claims/*.yaml | head -20
```

```
papers:
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml

papers/datasets:
adams-2017.yaml
aimon-2019.yaml
aksenov-2026.yaml
alasfour-2024.yaml
allen-2026.yaml
alonso-2020.yaml
alvarez-estevez-2022.yaml
amjad-2025.yaml
[... 61 more lines not kept]
```

**Agent**

The text file from line 10659 on is supp2.xlsx, "Data file used for statistical analysis". That is the dataset itself, so I'll read only above that line.

**Agent calls Bash**

```bash
sed -n '15,125p' paper/*.txt | grep -v '^\s*$' | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1050,1132p' paper/*.txt | grep -v '^\s*$' | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '115,1054p' paper/*.txt | grep -v '^\s*$' | paste -sd'|' | head -c 29500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -n '1133,10658p' paper/*.txt | grep -v '^\s*$' > $TMPDIR/s1.txt; wc $TMPDIR/s1.txt; grep -n "[Tt]able S\|[Ff]igure S\|[Ff]ig\. S\|^#" $TMPDIR/s1.txt | cut -c1-700; head -c 12000 $TMPDIR/s1.txt | paste -sd'|'
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat tools/claims_check.py | head -120; ls docs | head -50; ls schema* 2>/dev/null; grep -n "F(\|value: \|F_\|df" claims/*.yaml | grep -i "statistic: \|F(" | shuf -n 12 --random-source=/dev/zero
f=$TMPDIR/s1.txt
echo S3 $(sed -n '88,3783p' $f | wc -l); echo S4 $(sed -n '3785,7184p' $f | wc -l)
sed -n '3778,3792p;7180,7196p;8150,8166p' $f; tail -8 $f
echo GOs $(sed -n '7185,8155p' $f | grep -c '^GO:') $(sed -n '8156,99999p' $f | grep -c '^GO:'); echo tx $(sed -n '87,3783p' $f | grep -cE '^[NX][MR]_') $(sed -n '3784,7184p' $f | grep -cE '^[NX][MR]_')
python3 -c "
from scipy.stats import f
for n,F,d in [('BM trt',2.54,203),('BM int',4.7,203),('SGR trt',8.16,203),('SGR int',.29,203),('sytDl trt',7.7,26),('sytDl int',7.81,26),('sytDl time',3.35,26),('sytDm time',.92,31),('sytDm trt',.11,31),('sytVv',6.06,28),('time',.26,28),('bdnfVv',4.22,32),('bdDl',.63,32),('bdDm t',1.76,32),('pcnaDl',5.15,25),('pcnaDm',.2,23),('pcnaVv23',.54,23),('pcnaVv26',.54,26),('ndDm t',4.75,31),('ndDm trt',1.98,31),('ndDl',2.77,31),('ndVv32',2.11,32),('ndVv28',2.11,28),('ndVv t',2.15,28)]: print(n,F,d,round(f.sf(F,1,d),4),round(f.sf(F,3 if d in(26,203) else 2,d),4))"
```

```
Exit code 1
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
[... 192 more lines not kept]
```

**Agent calls Bash**

```bash
cat schemas/claims.schema.json | head -c 9000
cat > $TMPDIR/p.py <<'E'
import math
def p(F,d):
    t=math.sqrt(F);n=200000;U=math.atan(t/math.sqrt(d))
    # P(|T|>t)=1-2*int
    c=math.exp(math.lgamma((d+1)/2)-math.lgamma(d/2))/math.sqrt(math.pi)
    h=U/20000;s=sum(math.cos((i+.5)*h)**(d-1) for i in range(20000))*h
    return 1-2*c*s
for n,F,d in [('t0',.97**2,221),('BM time',68.6,203),('BM trt',2.54,203),('BM int',4.7,203),('SGR trt',8.16,203),('SGR int',.29,203),('sytDl trt',7.7,26),('sytDl int',7.81,26),('sytDl time',3.35,26),('sytDm time',.92,31),('sytDm trt',.11,31),('sytVv',6.06,28),('time',.26,28),('bdnfVv',4.22,32),('Vv time',.42,32),('bdDl time',.11,32),('bdDl',.63,32),('bdDm t',1.76,32),('bdDm trt',.05,32),('pcnaDl',5.15,25),('pcna Dl t',.02,25),('pcnaDm t',.61,23),('pcnaDm',.2,23),('pcnaVv t',.28,26),('pcnaVv23',.54,23),('pcnaVv26',.54,26),('ndDm t',4.75,31),('ndDm trt',1.98,31),('ndDl time',.15,31),('ndDl',2.77,31),('ndVv32',2.11,32),('ndVv28',2.11,28),('ndVv t',2.15,28)]: print(n,F,d,round(p(F,d),4))
E
python3 $TMPDIR/p.py
grep -n -i -A4 "apopto\|synap\|neuro\|learning\|cognition\|dendrit" $TMPDIR/s1.txt | sed -n '/^71[89][0-9]\|^7[2-9]\|^[89][0-9][0-9][0-9]/p' | paste -sd'|' | sed 's/|--|/\n/g' | head -90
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
[... 305 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml
C=[]
def S(about,test,stat,p,rel=None,corr=None,n=None):
    d={}
    if about: d['about']=about
    d['test']=test
    if stat: d['statistic']=stat
    d['p']=p
    if rel: d['p_relation']=rel
    if corr: d['corrected']=corr
    if n: d['n']=n
    return d
def add(id,statement,source,quote,criterion,stats=None,expected=None,dep=None):
    d=dict(id=id,statement=statement,source=source,quote=quote)
    if stats: d['statistics']=stats
    if expected: d['expected']=[dict(quantity=q,value=v,tolerance=t,unit=u) for q,v,t,u in expected]
    d['criterion']=criterion; d['data']='dataset'
    if dep: d['depends_on']=dep
    C.append(d)
NF='10 fish per treatment and time point were microdissected (Methods, Microdissections)'

OUT=("Outliers: the Methods (Statistical analyses) remove them by a chi-squared test at 95% confidence, and do not give the set tested or whether the test is repeated. "
 "The readings are (a) the values as deposited, taken as already cleaned; (b) the value farthest from the mean removed when its squared deviation over the variance exceeds 3.84 (chi-squared, 1 df), within each treatment-by-time group, once; "
 "(c) as (b), repeated until none exceeds it; (d) and (e) as (b) and (c), over all values of the measure together. All are shown. The reading that decides is the one that gives the paper's residual df, {df}; "
 "(a) when it does, else the first of (b) to (e) that does, else (a) as an assumption. ")
ALPHA="The paper states no alpha for its ANOVAs; 0.05 is used, since the Results call p = 0.04 significant and p = 0.08 not. "

def q_method(gene,area,df,inter=False):
    m=(f"Per fish, the relative expression of {gene} in the {area}, as a ratio to s20 with the three-week control mean set to 1 (Methods, Relative transcript abundance), untransformed, as the Methods name no transformation. "
       "Two-way ANOVA on treatment and time, without sex (Methods, Statistical analyses), ")
    if inter:
        m+=("with their interaction, as the Results report it. The Methods do not give the type of sums of squares; the readings are type III with sum-to-zero contrasts and type II, and both are shown. ")
    else:
        m+=("without an interaction term, as the printed model df of 2 show. Each effect is adjusted for the other (types II and III agree in this model); sequential sums of squares are shown as a variant, as the type is not stated. ")
    return m+OUT.format(df=df)+ALPHA

def g_method(meas,df=203):
    m=(f"Per fish, {meas} at three and at eight weeks. Two-way ANOVA on treatment and time with their interaction (Methods, Statistical analyses; the interaction is in the Results). "
     "The Figure 1 legend calls it a repeated-measures ANOVA, but the Methods come first and 203 residual df fit four groups of independent values, 207 in all; a repeated-measures model is a variant where fish can be paired. "
     "The type of sums of squares is not given; type III with sum-to-zero contrasts and type II are both shown. ")
    return m+OUT.format(df=df)+ALPHA
SGR=("specific growth rate, as deposited, or if only masses are given 100 x (ln final mass - ln initial mass) / days (the Methods, Swimming exercise regime, define these terms, but the equation itself is missing from the text read; 21 and 56 days are used, as only weeks are stated),")
III="As a claim of absence it is judged on one test. Type III decides, as an assumption, because the paper does not state the type. "
TUK="Tukey-Kramer post hoc test over the four treatment-by-time groups (Methods, Statistical analyses). "

# Growth
gs="Results, Growth, paragraph 1"
add('initial-mass-no-difference',"At the start of the experiment the exercise and control groups did not differ in body size.",gs,
 "There were no significant morphometric differences between experimental groups at the start of the experiment [ t (221) = 0.97, p = 0.33]",
 "A claim of absence. Student's t-test (equal variances, two-sided) on body mass at the start, exercised against control fish; the Methods (Statistical analyses) name this test for body mass only, so mass decides, and fork length is shown as a variant. "+OUT.format(df=221)+"Reproduced when p is 0.05 or more, not reproduced when it is below. The difference of the means is given either way.",
 [S(None,"Student's t-test",'t(221) = 0.97',0.33)])
A2='two-way ANOVA'
add('body-mass-time-effect',"Body mass differed between the three-week and eight-week time points.",gs+"; Figure 1",
 "There was a significant effect of time [ F (3,203) = 68.6, p < 0.001]",
 g_method('body mass')+"Reproduced when the time effect has p < 0.05 under both types. The text does not state the direction, so the group means are reported and do not decide.",
 [S('main effect of time',A2,'F(3,203) = 68.6',0.001,'<')])
add('body-mass-no-treatment-main-effect',"There was no overall effect of exercise treatment on body mass.",gs+"; Figure 1",
 "but no treatment effect [ F (3,203) = 2.54, p = 0.11] on body mass",
 g_method('body mass')+III+"Reproduced when the treatment main effect has p of 0.05 or more, not reproduced when below.",
 [S('main effect of treatment',A2,'F(3,203) = 2.54',0.11)])
add('body-mass-higher-eight-weeks',"The effect of exercise on body mass depended on time, and exercised fish were heavier than controls at eight weeks.",gs+"; Figure 1",
 "a significant interaction between time and treatment [ F (3,203) = 4.7, p = 0.03] ... with exercised fish having a higher body mass at eight weeks ( p = 0.002)",
 g_method('body mass')+TUK+"Reproduced when the interaction has p < 0.05 and exercised fish are heavier than controls at eight weeks with Tukey-Kramer p < 0.05. Partially reproduced when only one of the two holds, with exercised fish heavier at eight weeks. Not reproduced otherwise.",
 [S('interaction of time and treatment',A2,'F(3,203) = 4.7',0.03),S('exercised against control, eight weeks','Tukey-Kramer post hoc test',None,0.002,None,'Tukey-Kramer')])
add('body-mass-no-difference-three-weeks',"At three weeks exercised and control fish did not differ in body mass.",gs+"; Figure 1",
 "but not at three weeks ( p = 0.99), compared to controls",
 g_method('body mass')+TUK+"A claim of absence. Reproduced when exercised against control at three weeks has Tukey-Kramer p of 0.05 or more, not reproduced when below. The type of sums of squares does not enter this comparison.",
 [S('exercised against control, three weeks','Tukey-Kramer post hoc test',None,0.99,None,'Tukey-Kramer')])
add('sgr-higher-with-exercise',"Exercised fish had a higher specific growth rate (SGR) than controls, with a significant treatment effect and a significant difference at eight weeks.",gs+"; Figure 1",
 "there was a significant treatment [ F (3,203) = 8.16, p = 0.005] ... effect on the SGR, with exercised fish having a higher SGR at eight weeks ( p = 0.007)",
 g_method(SGR)+TUK+"Reproduced when the treatment effect has p < 0.05 under both types and exercised fish have the higher SGR at eight weeks with Tukey-Kramer p < 0.05. Partially reproduced when only one of the two holds, with exercised fish higher at eight weeks. Not reproduced otherwise.",
 [S('main effect of treatment',A2,'F(3,203) = 8.16',0.005),S('exercised against control, eight weeks','Tukey-Kramer post hoc test',None,0.007,None,'Tukey-Kramer')])
add('sgr-no-difference-three-weeks',"At three weeks exercised and control fish did not differ in SGR.",gs+"; Figure 1",
 "but not at three weeks ( p = 0.53), compared to controls",
 g_method(SGR)+TUK+"A claim of absence. Reproduced when exercised against control at three weeks has Tukey-Kramer p of 0.05 or more, not reproduced when below.",
 [S('exercised against control, three weeks','Tukey-Kramer post hoc test',None,0.53,None,'Tukey-Kramer')])
add('sgr-time-effect',"SGR differed between the three-week and eight-week time points.",gs+"; Figure 1",
 "there was a significant treatment [ F (3,203) = 8.16, p = 0.005] and time [ F (3,203) = 334, p < 0.001]",
 g_method(SGR)+"Reproduced when the time effect has p < 0.05 under both types. The text does not state the direction, so the group means are reported and do not decide.",
 [S('main effect of time',A2,'F(3,203) = 334',0.001,'<')])
add('sgr-no-interaction',"The effect of exercise on SGR did not depend on time.",gs+"; Figure 1",
 "but no interaction [ F (3,203) = 0.29, p = 0.59] effect on the SGR",
 g_method(SGR)+"A claim of absence. Reproduced when the interaction has p of 0.05 or more, not reproduced when below. Types II and III give the same interaction test.",
 [S('interaction of time and treatment',A2,'F(3,203) = 0.29',0.59)])

# qPCR
DL,DM,VV='dorsolateral pallium (Dl)','dorsomedial pallium (Dm)','ventral part of the ventral telencephalon (Vv)'
def st(e,F,p): return S('main effect of '+e,A2,F,p,n=NF)
def up(id,gene,area,df,src,quote,F,p,extra=''):
    add(id,f"Exercised fish had higher {gene} expression than controls in the {area}, across the two time points.",src,quote,
     q_method(gene,area,df)+extra+"Reproduced when the treatment effect has p < 0.05 and is positive for exercised fish. Not reproduced otherwise. The F is reported beside the paper's.",[st('treatment',F,p)])
def none1(id,gene,area,df,src,quote,eff,F,p,inter=False,extra=''):
    t=(f"There was no effect of time on {gene} expression in the {area}." if eff=='time' else f"There was no effect of exercise on {gene} expression in the {area}.")
    add(id,t,src,quote,q_method(gene,area,df,inter)+(III if inter else "A claim of absence. ")+extra+f"Reproduced when the {eff} effect has p of 0.05 or more, not reproduced when below. The size of the effect is given either way.",[st(eff,F,p)])
def none2(id,gene,area,df,src,quote,Ft,pt,Fx,px,extra=''):
    add(id,f"Neither time nor exercise affected {gene} expression in the {area}.",src,quote,
     q_method(gene,area,df)+"A claim of absence. "+extra+"Reproduced when both effects have p of 0.05 or more, partially reproduced when only the time effect is below 0.05, not reproduced when the treatment effect is below 0.05. The sizes of the effects are given either way.",
     [st('time',Ft,pt),st('treatment',Fx,px)])

s="Results, Synaptotagmin, paragraph 1; Figure 2"
add('syt-dl-control-three-weeks-highest',f"In the {DL}, syt expression depended on treatment and on its interaction with time, with control fish at three weeks showing higher expression than all other groups.",s+"a",
 "There was a significant effect of treatment [ F (3,26) = 7.7, p = 0.01] and a significant interaction between treatment and time [ F (3,26) = 7.81, p = 0.001] ... with control fish at three weeks showing a higher expression, compared to all other groups",
 q_method('syt',DL,26,True)+TUK+"Reproduced when the treatment effect (under both types) and the interaction have p < 0.05 and the three-week controls exceed each of the other three groups with Tukey-Kramer p < 0.05. Partially reproduced when the three-week controls have the highest mean and the interaction has p < 0.05, but another part fails. Not reproduced otherwise. "
 "The printed interaction p of 0.001 does not fit its F, since 7.81 on 1 and 26 df gives 0.0096; the F is the value to compare.",
 [S('main effect of treatment',A2,'F(3,26) = 7.7',0.01,n=NF),S('interaction of treatment and time',A2,'F(3,26) = 7.81',0.001,n=NF)])
none1('syt-dl-no-time-effect','syt',DL,26,s+"a","but no effect of time [ F (3,26) = 3.35, p = 0.08] in the relative gene expression of syt in the Dl",'time','F(3,26) = 3.35',0.08,True)
none2('syt-dm-no-effects','syt',DM,31,s+"b","There were no effects of time [ F (2,31) = 0.92, p = 0.34] nor treatment [ F (2,31) = 0.11, p = 0.74] in the Dm",'F(2,31) = 0.92',.34,'F(2,31) = 0.11',.74)
up('syt-vv-higher-with-exercise','syt',VV,28,s+"c","there was a significant effect of treatment [ F (2,28) = 6.06, p = 0.02], with exercised fish showing an overall higher syt expression than controls",'F(2,28) = 6.06',.02)
none1('syt-vv-no-time-effect','syt',VV,28,s+"c","but not of time [ F (2,28) = 0.26, p = 0.61] in the Vv",'time','F(2,28) = 0.26',.61)
s="Results, Brain-derived neurotrophic factor, paragraph 1; Figure 2"
qb="There were no effects of time [ F (2,32) = 0.11, p = 0.74; F (2,32) = 1.76, p = 0.19] nor treatment [ F (2,32) = 0.63, p = 0.43; F (2,32) = 0.05, p = 0.83] in the Dl ( figure 2 d ) and Dm ( figure 2 e ), respectively"
none2('bdnf-dl-no-effects','bdnf',DL,32,s+"d",qb,'F(2,32) = 0.11',.74,'F(2,32) = 0.63',.43)
none2('bdnf-dm-no-effects','bdnf',DM,32,s+"e",qb,'F(2,32) = 1.76',.19,'F(2,32) = 0.05',.83)
up('bdnf-vv-higher-with-exercise','bdnf',VV,32,s+"f","There was a significant effect of treatment [ F (2,32) = 4.22, p = 0.05], with exercised fish showing an overall bdnf higher expression than controls",'F(2,32) = 4.22',.05,
 "The printed p of 0.05 is a rounded value that the paper calls significant; 4.22 on 1 and 32 df gives 0.048. ")
none1('bdnf-vv-no-time-effect','bdnf',VV,32,s+"f","but not of time [ F (2,32) = 0.42, p = 0.52] in the Vv",'time','F(2,32) = 0.42',.52)
s="Results, Proliferating nuclear cell antigen, paragraph 1; Figure 3"
up('pcna-dl-higher-with-exercise','pcna',DL,25,s+"a","There was a significant effect of treatment [ F (2,25) = 5.15, p = 0.03], with exercised fish showing an overall higher expression than controls",'F(2,25) = 5.15',.03)
add('pcna-dl-higher-at-both-times',f"The higher pcna expression of exercised fish in the {DL} is present at both three and eight weeks.","Discussion, paragraph 1; Abstract; Figure 3a",
 "there were region-specific differences in the expression of the neurogenesis marker pcna at both three and eight weeks, with higher expression in exercised fish in the Dl",
 q_method('pcna',DL,25)+"The paper reports no test at each time point. The readings are (i) an overall treatment effect with the exercised mean above the control mean at each time, and (ii) a significant Tukey-Kramer difference at each time. "
 "Reading (i) decides, since the Results support the finding by the overall effect only and the Figure 3 legend, unlike that of Figure 2, names no post hoc letters; (ii) is shown. Reproduced when the treatment effect has p < 0.05 and the exercised mean is higher at both times. Partially reproduced when the exercised mean is higher at both times without p < 0.05, or the effect has p < 0.05 with the exercised mean higher at one time only. Not reproduced otherwise.",
 None,None,['pcna-dl-higher-with-exercise'])
none1('pcna-dl-no-time-effect','pcna',DL,25,s+"a","but not of time [ F (2,25) = 0.02, p = 0.9; figure 3 a ] in the Dl",'time','F(2,25) = 0.02',.9)
qp="There were no effects of time [ F (2,23) = 0.61, p = 0.44; F (2,26) = 0.28, p = 0.6] nor treatment [ F (2,23) = 0.2, p = 0.66; F (2,23) = 0.54, p = 0.47] in the Dm ( figure 3 b ) and Vv ( figure 3 c ), respectively"
none2('pcna-dm-no-effects','pcna',DM,23,s+"b",qp,'F(2,23) = 0.61',.44,'F(2,23) = 0.2',.66)
none2('pcna-vv-no-effects','pcna',VV,"26 (the time effect) or 23 (the treatment effect), 26 first",s+"c",qp,'F(2,26) = 0.28',.6,'F(2,23) = 0.54',.47,
 "The two effects come from one model and cannot have different residual df, so one of the printed df is an error. ")
s="Results, Neural differentiation factor d, paragraph 1; Figure 3"
add('neurod-dm-decreases-over-time',f"In the {DM}, neurod expression was higher at three weeks than at eight weeks.",s+"e",
 "There was a significant effect of time [ F (2,31) = 4.75, p = 0.04], with fish at three weeks showing an overall higher expression than groups at eight weeks",
 q_method('neurod',DM,31)+"Reproduced when the time effect has p < 0.05 with three weeks above eight weeks. Not reproduced otherwise. The F is reported beside the paper's. The Discussion adds that the decrease is seen in both groups; the group means at each time are reported and do not decide.",
 [st('time','F(2,31) = 4.75',.04)])
none1('neurod-dm-no-treatment-effect','neurod',DM,31,s+"e","but not of treatment [ F (2,31) = 1.98, p = 0.17; figure 3 e ] in the Dm",'treatment','F(2,31) = 1.98',.17)
qn="There were no effects of time [ F (2,31) = 0.15, p = 0.7; F (2,28) = 2.15, p = 0.15] nor treatment [ F (2,31) = 2.77, p = 0.12; F (2,32) = 2.11, p = 0.16] in the Dl ( figure 3 d ) and Vv ( figure 3 f ), respectively"
none2('neurod-dl-no-effects','neurod',DL,31,s+"d",qn,'F(2,31) = 0.15',.7,'F(2,31) = 2.77',.12)
none2('neurod-vv-no-effects','neurod',VV,"28 (the time effect) or 32 (the treatment effect), 28 first",s+"f",qn,'F(2,28) = 2.15',.15,'F(2,32) = 2.11',.16,
 "The two effects come from one model and cannot have different residual df, so one of the printed df is an error. ")

# RNA-seq
r="Results, RNA-seq, paragraph 2"
DE=("Whole-telencephalon RNA-seq at eight weeks, exercised against control. Gene counts from TopHat 2.0.13 on ICSASG_v2 and HTSeq-count 0.10.0, intersection-nonempty (Methods, RNA sequencing tissue processing and analysis); in edgeR 3.20.9, genes with at least 10 reads in every sample, TMM normalization, outlier samples removed on the MDS plot and normalization repeated, quasi-likelihood F-test, FDR < 0.01 (Methods, Differential expression analysis). "
 "Open: the number of fish, 4 per treatment in the Methods and five per group in the Results, and which samples, if any, were removed as outliers. The readings are all samples, and the samples left after removing any that the paper's Figure 4 does not show. ")
add('rnaseq-mds-separates-treatments',"Whole-telencephalon expression profiles at eight weeks separate exercised from control fish in a multi-dimensional scaling plot.",r+"; Figure 4",
 "An MDS plot of all samples ( figure 4 ) shows a clear clustering of each experimental group, indicating robust gene expression changes correlated with the treatments",
 DE+"MDS plot with edgeR. The paper judges the clustering by eye and gives no measure or plotMDS settings; the package defaults are used. Reproduced when a straight line in the first two dimensions separates all exercised from all control samples, as the Figure 4 legend states that these dimensions clearly separate them. Not reproduced otherwise.")
add('rnaseq-1772-genes-differ',"After eight weeks of exercise 1772 of 27 171 analysed genes were differentially expressed in the telencephalon, 923 higher in exercised fish and 849 higher in controls.",r+"; Figure 5; Tables S3 and S4",
 "The contrast between exercise and control groups yielded 1772 genes differentially expressed using a FDR cut-off of 1%, of which 923 had significantly higher expression in swimmers",
 DE+"Reproduced when the total, the higher and the lower counts are all within tolerance under one reading. Partially reproduced when genes differ at FDR < 0.01 in both directions but a count is outside tolerance.",
 None,[('genes analysed',27171,2717.1,'genes'),('differentially expressed genes',1772,177.2,'genes'),('genes higher in exercised fish',923,92.3,'genes'),('genes higher in control fish',849,84.9,'genes')])
D=['rnaseq-1772-genes-differ']
add('rnaseq-plasticity-pathway-genes-up',"Exercise upregulated several genes of synaptic trafficking and plasticity signalling pathways, namely synaptotagmin, syntaxin, CAMK-II, MAPK, PKC and CREB related transcripts and two IGF receptor transcripts.","Discussion, paragraph 4; Table 1",
 "our forebrain transcriptome gene expression profile analysis in exercised fish uncovered an upregulation of several genes within these pathways, such as synaptotagmin, syntaxin CAMK-II, MAPK, PKC and CREB, as well as two IGF receptor-related transcripts",
 DE+"The genes are those Table 1 lists with fold change above 1 under synaptotagmin, syntaxin, CAM kinases, MAP kinases, protein kinase C, CREB and IGF (23 genes, by gene name). Reproduced when each of the seven families has at least one of its listed genes, and IGF both, at FDR < 0.01 and higher in exercised fish. Partially reproduced when four to six families do. Not reproduced otherwise. Fold changes are reported beside those of Table 1, where syntaxin-12-like is lower in exercised fish (0.78).",dep=D)
add('rnaseq-glutamate-up-gaba-mixed',"Exercise increased the expression of several glutamate receptor transcripts, and its effects on GABA receptor transcripts were mixed, some reduced and some increased.","Discussion, paragraph 4; Table 1",
 "exercised fish in our experiment showed increased expression of several glutamate receptor transcripts and reduced expression of several GABA receptor transcripts, although effects on the GABAergic system are somewhat ambivalent, as we observed concurrent upregulation of several GABA receptor subunit transcripts in exercised individuals",
 DE+"The genes are those Table 1 lists under the glutamatergic system (seven receptor transcripts, all higher in exercised fish, and glutamate decarboxylase 2, which is not a receptor) and the GABAergic system (seven lower, five higher). \"Several\" is read as at least three. Reproduced when at least three listed glutamate receptor transcripts are higher, at least three listed GABAergic transcripts lower and at least three higher, all at FDR < 0.01. Partially reproduced when two of these three parts hold. Not reproduced otherwise. Six of the seven lower GABAergic transcripts are receptor-associated proteins and one is a receptor subunit, which the result should show.",dep=D)
GO=("GO annotation from Ssa.RefSeq.db 1.2, Biological Process categories, overrepresentation with GOseq by the Wallenius method with correction for transcript length (Methods, Gene ontology analysis), run separately on the genes higher and the genes lower in exercised fish, categories with p < 0.05 (Results, Functional overrepresentation). "
 "Open: the background gene set, read as either the 27 171 analysed genes or all 48 436 protein-coding genes; both are run. The paper names no correction for multiple categories, so p is uncorrected. ")
g="Results, Functional overrepresentation, paragraph 1"
add('go-categories-overrepresented',"Of the GO categories tested, 194 were overrepresented among the genes upregulated by exercise and 271 among those downregulated.",g+"; Tables S5 and S6",
 "In total, 194 (electronic supplementary material, table S5) and 271 (electronic supplementary material, table S6) GO categories showed a significant overrepresentation of upregulated and downregulated genes, respectively ( p < 0.05)",
 GO+"The Abstract gives 195 and 272, and Table S5 as read lists 193 categories and Table S6 271; all lie within the tolerances. Reproduced when both counts are within tolerance under one reading. Partially reproduced when one is.",
 None,[('categories overrepresented among upregulated genes',194,19.4,'categories'),('categories overrepresented among downregulated genes',271,27.1,'categories')],D)
add('go-up-plasticity-proliferation-cognition',"Genes upregulated by exercise are overrepresented in GO categories of neural plasticity, cell proliferation, and learning and cognition.","Discussion, paragraph 4; Table 2",
 "GO analysis attributed these differences in transcript abundance to increased expression of genes associated with processes relating to neural plasticity, such as dendritic spine development, synaptic plasticity and cell proliferation",
 GO+"The categories are the 24 of Table 2, by GO identifier, in its themes neuroplasticity (9), cell proliferation (13) and behaviour (2). Reproduced when at least half the categories of each theme have p < 0.05 among upregulated genes. Partially reproduced when that holds for one or two themes. Not reproduced otherwise. The paper gives no rule for how many must agree; half is a choice made here before any analysis, and the count per theme is reported.",dep=D)
add('go-down-apoptosis',"Genes downregulated by exercise are overrepresented in several GO categories related to apoptosis.","Discussion, paragraph 5; Table 3",
 "The transcriptome of exercised fish revealed a significant overrepresentation of downregulated genes in several GO categories related to apoptosis",
 GO+"The categories are the six of Table 3 whose term names apoptosis (GO:0006915, GO:0097193, GO:0008625, GO:0042981, GO:1900740, GO:2001243). \"Several\" is read as at least three. Reproduced when at least three have p < 0.05 among downregulated genes, partially reproduced for one or two, not reproduced for none. "
 "GO:0097193 and GO:0042981 are also in Table 2 as overrepresented among upregulated genes, so the result in both directions is reported.",dep=D)
add('heatmap-clusters-by-treatment',"The expression of selected neuroplasticity-related genes groups the samples by treatment.",g+"; Figure 6",
 "The heat map in figure 6 provides a visual overview of the expression of selected neuroplasticity-related genes in all samples, showing a clustering of expression by treatment",
 DE+"The genes are the differentially expressed genes in the neuroplasticity GO categories (Figure 6 legend); the categories are read as those of theme np in Tables 2 and 3. RPKM values are converted to z-scores per gene and genes are arranged by hierarchical clustering on Pearson correlation (Figure 6 legend). The paper does not say that samples were clustered. The readings are (a) hierarchical clustering of samples on Pearson correlation, average linkage as a standard choice, cut into two, and (b) for each gene cluster of a cut into two, the sign of the difference between treatments. Reproduced when (a) separates the treatments without error and (b) gives opposite signs for the two clusters. Partially reproduced when one holds. The genes are selected for differing between treatments, so this result is not independent of that selection.",dep=D+['go-categories-overrepresented'])

HEAD='''# Claims for Mes, Palstra, Henkel, Mayer & Vindas (2020), "Swimming exercise enhances brain
# plasticity in fish", R. Soc. Open Sci., doi:10.1098/rsos.191640; data in FIGSHARE:11447811.
#
# Provenance: written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub
# Actions"), 2026-12-26, protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the version of record as served by Europe PMC (PMC7029906, open access JATS,
# flattened), main text with Methods, and electronic supplement 1 (Tables S1 to S6). No PDF or
# figure image was available, so nothing here was read from a figure, only from legends.
# Supplement 2 ("Data file used for statistical analysis") is the dataset itself. The text file
# holds a dump of it after supplement 1; it was not read, and only its two sheet names
# ("Morphometric data", "Gene expression data") were seen, in a listing of headings.
# The paper links no analysis code.
#
# The data the paper used:
# - Juvenile Atlantic salmon, two 800 l tanks of 110 fish each, one per treatment (exercise in a
#   water flow, control below 5 cm/s), eight weeks. At the start 123 +/- 5 mm fork length and
#   20.8 +/- 3.6 g (mean +/- s.d.). One tank per treatment, so tank and treatment are confounded,
#   as the Discussion says.
# - Growth: body mass at the start (t(221), so 223 fish, though two tanks of 110 make 220), and
#   body mass and specific growth rate (SGR) at three and eight weeks (residual df 203, so 207
#   values in four groups).
# - qPCR: syt, bdnf, pcna and neurod relative to s20 in microdissected Dl, Dm and Vv, 10 fish per
#   treatment at three and at eight weeks, normalized to the three-week control mean.
#   Samples with Cq above 35 or replicate s.d. above 0.1 were dropped.
# - RNA-seq: whole telencephalon at eight weeks, 4 (Methods) or 5 (Results) fish per treatment.
#   The paper names no archive for the reads or counts; it says all data are in the paper or
#   its supplement, which gives only the lists of significant genes and GO categories.
#
# Reading the printed statistics: the first df in each F (2 or 3) is the model's, not the
# effect's. Each effect has 1 df, and the printed p-values follow from F on 1 and the residual
# df (recomputed here; the exceptions are the syt Dl interaction, printed 0.001 for 0.0096, and
# the neurod Dl treatment effect, printed 0.12 for 0.11). A model df of 2 means no interaction
# term, and of 3 that it was kept.
#
# Other places where the paper disagrees with itself: Figure 1's legend says repeated-measures
# ANOVA, the Methods two-way ANOVA; 194 and 271 GO categories in the Results, 195 and 272 in the
# Abstract, 193 rows in Table S5; several p-values in Table 3 differ from Table S6 for the same
# category (neuron differentiation 0.034 against 0.00737).
'''
import textwrap
y=yaml.dump(dict(schema_version=2,paper='doi:10.1098/rsos.191640',claims=C),sort_keys=False,allow_unicode=True,width=96)
open('claims/mes-2020.yaml','w').write(HEAD+y)
q=sum('quote' in c for c in C);print(len(C),q,sum('statistics' in c for c in C),sum('criterion' in c for c in C),sum('expected' in c for c in C))
E
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/mes-2020.yaml paper/10.1098-rsos.191640.txt; grep -n -i "—\|rather" claims/mes-2020.yaml; git status --short; sed -n 45,75p claims/mes-2020.yaml; grep -n "GO:0030182\|LOC106561902" $TMPDIR/s1.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
sed -i 's/IGF (23 genes, by gene name)/IGF (24 genes, by gene name)/; s/and fork length is shown as a variant. "+OUT.format(df=221)/and fork length is shown as a variant. "+OUT.format(df=221).replace("within each treatment-by-time group","within each treatment group")/' $TMPDIR/gen.py
python3 $TMPDIR/gen.py && python tools/claims_check.py claims/mes-2020.yaml paper/10.1098-rsos.191640.txt; grep -c "24 genes" claims/mes-2020.yaml; tr '\n' ' ' < claims/mes-2020.yaml | tr -s ' ' | grep -o "IGF (2. genes\|within each treatment group"
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/mes-2020.yaml`: 35 claims, and the quote checker reports 0 problems. The RNA-seq claims will probably be blocked, because the paper names no archive for its reads or counts.

**Text read**
- I read the version of record from Europe PMC (PMC7029906): the main text with Methods, and supplement 1 (Tables S1 to S6).
- There was no PDF and there were no figure images, so figures were read only through their legends. The paper links no analysis code.
- **Dataset exposure:** the paper text file also contains a dump of supplement 2, which is the dataset itself. I did not read it. A listing of headings showed me its two sheet names, "Morphometric data" and "Gene expression data".

**Claims**

| Group | Claims |
|---|---|
| Growth | 9 |
| qPCR | 18 |
| RNA-seq and GO categories | 8 |

All 35 have quotes and criteria, 26 have statistics, and 2 have expected values with tolerances.

**Details the paper leaves open, with the readings named**
- **Outlier removal (chi-squared test, 95%):** the set tested and any repetition are not stated. There are five readings: as deposited, or tested within groups or over all values, once or repeated. The one that gives the paper's residual df decides.
- **Sums of squares:** the type is not stated. Models with an interaction use types III and II, and type III decides claims of absence, as an assumption. Models without one use adjusted effects, with sequential as a variant.
- **ANOVA type:** the Figure 1 legend says repeated measures and the Methods say two-way. The Methods are followed, and the residual df fit them.
- **pcna "at both three and eight weeks":** no test per time point is reported. The readings are an overall effect with higher means at both times (this decides), or Tukey at each time.
- **RNA-seq samples:** there are 4 fish per group in the Methods and 5 in the Results, and any removed outliers are not named. The readings are all samples, or only those shown in Figure 4.
- **GO background set:** the readings are the 27,171 analysed genes or all 48,436.
- **Heat map clustering:** the paper does not say samples were clustered, so two readings are named.
- **My own cut-offs:** where the paper says "several" or gives no rule, I set one (at least three, or half the categories). Some partial-reproduction cut-offs are also mine. The GO "half" rule is marked as my choice.

**Missing from the paper**
- The growth-rate equation is missing from the extracted text. I used the standard form, with 21 and 56 days.
- The directions of the time effects on body mass and growth rate are not stated.

**Inconsistencies in the paper**
- **syt Dl interaction:** p is printed as 0.001, but its F gives 0.0096.
- **pcna and neurod in the Vv:** the two effects in each model have different residual df.
- **GO category counts:** the Results give 194 and 271, the Abstract 195 and 272, and Table S5 lists 193 rows.
- **Table 3:** several p-values differ from Table S6.
- **Starting fish:** the t-test implies 223, but two tanks of 110 make 220.

## End of run

15 turns, 4 minutes, $1.36 at API prices, result: success.
