# stevenson-2020 · verifier-1 · run 51902524716

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100; wc -c $(find . -name '*.py' -o -name '*.y*ml' -o -name '*.md' -o -name '*.ipynb'| grep -v .claude)
```

```
./.bashrc
./.idea
./bunfig.toml
./.bash_profile
./package.json
./stevenson-2020.yaml
./.yarnrc.yml
./.npmrc
./.env.test
./.env.production
./paper/10.1098-rsos.191338.supp-rsos191338supp1.xlsx
./paper/10.1098-rsos.191338.txt
./.env.test.local
./.github
./.vscode
./.env.production.local
./package-lock.json
./.gitmodules
./.env.development.local
./.profile
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "stevenson-2020.yaml",
 "allow_large": true
}
```

```
1	# Claims for Stevenson et al. (2020), Royal Society Open Science, doi:10.1098/rsos.191338.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-26,
3	# protocol as stated in docs/protocol.md.
4	#
5	# Text read: the open-access full text in PubMed Central (PMC7062097, JATS flattened, as served by
6	# Europe PMC), with the Method, Results, Tables 1 to 3 and figure legends. No PDF was supplied, so
7	# the figures were not seen; no claim rests on a value read from a figure. The paper has two
8	# supplements. "Experimental data" (an Excel file) is the deposited dataset itself, and was not
9	# opened. "Reviewer comments" was not supplied; the paper rests no result on it. The paper links no
10	# analysis code and names no statistics software (FoodWorks 8 is named for the diaries).
11	#
12	# What the reader knew of the data: the text file ends with a note on the Excel file giving its
13	# size (one sheet, 106 rows, 90 columns) and its first 24 or so column names. These were seen while
14	# reading. No values were seen, and no criterion below is drawn from that note.
15	#
16	# Data the paper used: healthy lean adults aged 17 to 35, randomised (stratified by gender) to a
17	# one-week Western-style (WS) diet or to their habitual diet (control). 110 completed Day 1, 105
18	# Day 8 and 102 Day 29. Table 1 and the degrees of freedom give 105 analysed, 54 WS-diet (33 female,
19	# 21 male) and 51 control (30 female, 21 male). Measured: age, body mass index, waist, DASS total,
20	# WS-diet score, IPAQ activity, TFEQ restraint, disinhibition and hunger, sleep quality, matrix
[... 782 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "wsdiet.py"
}
```

```
1	"""Loading and tests for the Western-style diet data of Stevenson et al. (2020).
2	
3	Stevenson, Francis, Attuquayefio, Gupta, Yeomans, Oaten & Davidson (2020), Royal Society Open
4	Science 7: 191338, doi:10.1098/rsos.191338. Data: Figshare item 11841708, version 1
5	(doi:10.6084/m9.figshare.11841708.v1), one workbook with one sheet, one row per participant.
6	The workbook is read from Figshare into memory; nothing is written to disk.
7	
8	Where the parameters come from:
9	
10	- Difference scores (pre minus post breakfast) of ratings averaged over the six foods: Method,
11	  Analysis, paragraph 1. The workbook holds these scores already computed (`prepos1_want` and so
12	  on); it does not hold the ratings before and after breakfast.
13	- The tests (independent t-tests, univariate ANCOVAs, mixed-design ANOVAs): Method, Analysis,
14	  paragraph 2. No sphericity correction: the claims file, from the printed degrees of freedom.
15	- Type III and type II sums of squares are the two readings of the claims file. With one between
16	  factor and complete within-participant data they differ only for effects without Group: type III
17	  weighs the two group means equally, type II weighs participants equally.
18	- Cohen's d = 2 * sqrt(df1 * F / df2): the claims file.
19	- Column meanings are read from the column names and checked against Tables 1 to 3 in the notebook,
20	  because the workbook has no description of its columns.
[... 240 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "
import json
nb=json.load(open('reproduce_stevenson_2020.ipynb'))
for i,c in enumerate(nb['cells']):
  print('=====',i,c['cell_type']);print(''.join(c['source']))
  for o in c.get('outputs',[]):
    print('--out');print(''.join(o.get('text',[]) or o.get('data',{}).get('text/plain',[]) or o.get('traceback',[])))
" > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; echo $TMPDIR; head -c 28000 $TMPDIR/nb.txt
```

```
1437 10113 77328 /tmp/claude-1001/nb.txt
/tmp/claude-1001
===== 0 markdown
# Reproducing Stevenson et al. (2020) from Figshare 11841708

**Paper.** Stevenson RJ, Francis HM, Attuquayefio T, Gupta D, Yeomans MR, Oaten MJ, Davidson T (2020).
Hippocampal-dependent appetitive control is impaired by experimental exposure to a Western-style diet.
*Royal Society Open Science* 7: 191338. [doi:10.1098/rsos.191338](https://doi.org/10.1098/rsos.191338).
The claims file was written from the open-access full text (PMC7062097).

**Dataset.** [Figshare 11841708](https://doi.org/10.6084/m9.figshare.11841708.v1), version 1. It is the
only published version, and the paper cites none (its data statement points to the electronic
supplementary material, which is this file). One file is read, `rsos191338_si_001.xlsx` (file id 21697299,
MD5 4c287d1e431a070c4215573236d89652). It is streamed into memory and checked against that list's MD5.

**What it holds.** One row for each of 105 adults, 54 given a Western-style (WS) diet for a week and 51
controls, with derived scores for Days 1, 8 and 29. The group is `Treatment` for the WS diet.

Random numbers are used only for bootstrap intervals, seeded from the claim.

[... 490 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27900 $TMPDIR/nb.txt | head -c 26000
```

```
fast did not differ by day, by group or by their interaction.

Source: Results, Group and manipulation check data; Table 2.
===== 22 code
print(wsdiet.against_paper(wsdiet.group_means(df, ["volume_1", "volume_8"]), [(557.7, 18.0), (549.9, 15.9), (548.5, 18.2), (553.5, 16.0)]).to_string(index=False))
for t in (3, 2):
    print(f"\nType {t} sums of squares\n", day_anova("volume", t).to_string(index=False))
--out
variable   group  n  mean  ci_low  ci_high  paper  tolerance  within
volume_1 WS-diet 54 557.6   539.7    575.6  557.7         18    True
volume_1 control 51 549.9     534    565.7  549.9       15.9    True
volume_8 WS-diet 54 548.5   530.3    566.7  548.5       18.2    True
volume_8 control 51 553.4   537.5    569.4  553.5         16    True

Type 3 sums of squares
      effect  df1  df2       F    MSE      p      d   n
      Group    1  103 0.01741 6185.2 0.8953  0.026 105
        Day    1  103  0.2795 1437.4 0.5982 0.1042 105
Day x Group    1  103   1.475 1437.4 0.2273 0.2394 105

[... 486 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +53800 $TMPDIR/nb.txt
```

```
iet 54 8.637   2.839    14.43
   gap_8 control 51  20.2   14.49     25.9

===== 51 markdown
### wl-other-pairs-no-interaction

> The interaction of rating type, day and group was not significant when want more was contrasted with liking, or wanting with want more.

Source: Results, Appetitive control, paragraph 2.
===== 52 code
for pair in (["more", "liking"], ["want", "more"]):
    print(pair, wl_anova(pair).set_index("effect").loc["Rating x Day x Group"].round(4).to_dict())
--out
['more', 'liking'] {'df1': 1.0, 'df2': 103.0, 'F': 1.6908, 'MSE': 134.9866, 'p': 0.1964, 'd': 0.2562, 'n': 105.0}
['want', 'more'] {'df1': 1.0, 'df2': 103.0, 'F': 2.3164, 'MSE': 140.5775, 'p': 0.1311, 'd': 0.2999, 'n': 105.0}

===== 53 markdown
### fig1f-ws-group-day1-vs-day8

> Within the WS-diet group, the difference between the changes in wanting and liking across breakfast was significantly smaller on Day 8 than on Day 1.
[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('paper/10.1098-rsos.191338.txt').read()
a=s.find('## Method'); print(len(s),a); print(s[a:a+27000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
s=open('paper/10.1098-rsos.191338.txt').read()
a=s.find('## Method'); print(s[a+27000:a+38000]); print("#######TAIL"); print(s[-5500:])
E
ls -la paper; curl -s https://api.figshare.com/v2/articles/11841708/versions/1 | python3 -c "
import json,sys;d=json.load(sys.stdin);print(d['title'],d['description'],d['files'],d.get('references'),d.get('related_materials'))"; curl -s https://api.figshare.com/v2/articles/11841708/versions; curl -s -X POST -H 'Content-Type: application/json' -d '{"search_for":"10.1098/rsos.191338"}' https://api.figshare.com/v2/articles/search | head -c 3000
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
md5sum paper/*.xlsx
python3 -c "
import json
nb=json.load(open('reproduce_stevenson_2020.ipynb'))
print([(i,c.get('id'),c.get('execution_count')) for i,c in enumerate(nb['cells']) if c['cell_type']=='code'])"
python3 -c "import statsmodels,scipy,fsspec,openpyxl,yaml" || pip install -q --target $TMPDIR/lib statsmodels scipy fsspec openpyxl pandas pyyaml 2>&1 | tail -2
cat > $TMPDIR/t.py <<'E'
import sys; sys.path[:0]=['.', sys.argv[1]]
import numpy as np, pandas as pd, wsdiet as w
from scipy import stats
rng=np.random.default_rng(0); n=105
g=np.array(['Treatment']*54+['Control']*51)
s=rng.normal(size=n)
C=[f'{a}_{k}' for a in 'abc' for k in (1,8)]
df=pd.DataFrame({c:s+rng.normal(size=n)*(1+i*.3)+.3*i*(g=='Treatment') for i,c in enumerate(C)}); df['group']=g; df['cov']=rng.normal(size=n)+2*(g=='Treatment')
r3=w.mixed_anova(df,C,{'R':3,'Day':2}); r2=w.mixed_anova(df,C,{'R':3,'Day':2},2); print(r3,r2,sep='\n')
import statsmodels.formula.api as smf, statsmodels.api as sm
# independent check by explicit SS via per-contrast OLS
def chk(typ,cov=''):
  df['g']=np.where(df.group=='Treatment',1,-1.); df['cc']=df['cov']-df['cov'].mean()
  def con(cs):
    ssb=ssg=sse=0
    for c in cs:
      df['v']=df[C].to_numpy()@c
      m=smf.ols('v~g'+cov,df).fit(); sse+=m.ssr
      ssg+=smf.ols('v~1'+cov,df).fit().ssr-m.ssr
      if typ==3: ssb+=m.tvalues['Intercept']**2*m.mse_resid
      else: ssb+=smf.ols('v~0'+(cov or '+zero'),df.assign(zero=0)).fit().ssr-smf.ols('v~1'+cov,df).fit().ssr
    d=len(cs)*(n-(3 if cov else 2)); q=len(cs)
    return ssb/q/(sse/d),ssg/q/(sse/d)
  A=[np.array([1,-1,0])/2**.5,np.array([1,1,-2])/6**.5]; o=np.ones(2)/2**.5; dd=np.array([1,-1])/2**.5
  return {'R':con([np.kron(a,o) for a in A]),'Day':con([np.kron(np.ones(3)/3**.5,dd)]),'RxDay':con([np.kron(a,dd) for a in A])}
print(3,chk(3)); print(2,chk(2)); print('cov',chk(3,'+cc')); print(w.mixed_anova(df,C,{'R':3,'Day':2},3,['cov']))
print(w.grand_mean_test(df,['a_1','a_8']))
a=w.ancova(df,'a_1','cov'); m=smf.ols('a_1~C(group)+cov',df).fit(); print(a['F'],m.tvalues.iloc[1]**2,a['p'],m.pvalues.iloc[1])
print(w.bootstrap_group(df,'a_1','cov',1), m.conf_int().iloc[1].tolist())
print(w.compare_correlations(.46,54,.01,51,1),w.compare_correlations(.46,54,.01,51,1.06))
# type I error
ps=[w.mixed_anova(pd.DataFrame(rng.normal(size=(n,6)),columns=C).assign(group=g),C,{'R':3,'Day':2}).p for _ in range(1000)]
print('FPR',(np.array(ps)<.05).mean(0))
import yaml
y=yaml.safe_load(open('stevenson-2020.yaml')); print(len(y['claims']),{c['id']:len(c['expected']) for c in y['claims'] if isinstance(c.get('expected'),list)}, [c['id'] for c in y['claims'] if 'criterion' not in c])
E
python3 $TMPDIR/t.py $TMPDIR/lib
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  export OPENBLAS_NUM_THREADS=1
sed -i 's/C(group)+cov/g+cov/' $TMPDIR/t.py
python3 - <<'E'
import os
T=os.environ['TMPDIR']; L=open(T+'/t.py').read().split('\n')
i=[k for k,l in enumerate(L) if l.startswith('# type I')][0]; j=[k for k,l in enumerate(L) if l=='import yaml'][0]
h=[k for k,l in enumerate(L) if l.startswith('r3=')][0]; a=[k for k,l in enumerate(L) if l.startswith('a=w.ancova')][0]
g=["df['g']=np.where(df.group=='Treatment',1,-1.)","import statsmodels.formula.api as smf"]
open(T+'/t1.py','w').write('\n'.join(L[:h]+g+L[a:i]))
open(T+'/t2.py','w').write('\n'.join(L[:h]+L[i:j]))
open(T+'/t3.py','w').write('\n'.join(L[:2]+L[j:]))
E
for k in 1 2 3; do (timeout 90 python3 -W ignore $TMPDIR/t$k.py $TMPDIR/lib > $TMPDIR/o$k 2>&1) & done; wait; tail -n 12 $TMPDIR/o1 $TMPDIR/o2 $TMPDIR/o3
```

**Agent calls Bash**

```bash
cd  PYTHONPATH=$TMPDIR/lib python3 - <<'E'
import re
from scipy import stats
# printed diary CIs -> t test implied by Table 2
import math
def tt(m1,l1,h1,n1,m2,l2,h2,n2):
    s1=(h1-l1)/2/stats.t.ppf(.975,n1-1);s2=(h2-l2)/2/stats.t.ppf(.975,n2-1)
    r=stats.ttest_ind_from_stats(m1,s1*n1**.5,n1,m2,s2*n2**.5,n2);return r
print('energy',tt(10127.4,9338.9,10916.3,53,8548.8,7745.1,9292.5,51))
print('sugar',tt(25.0,23.3,26.6,53,20.4,17.9,22.8,51))
E
curl -s https://api.figshare.com/v2/articles/23475077 | python3 -c "
import json,sys;d=json.load(sys.stdin);print([(f['name'],f['size']) for f in d['files']])"
curl -s -X POST -H 'Content-Type: application/json' -d '{"search_for":":resource_doi: \"10.1098/rsos.191338\""}' https://api.figshare.com/v2/articles/search | python3 -c "
import json,sys
for d in json.load(sys.stdin): print(d['id'],d['title'],d['defined_type_name'])"
```

```
==> /tmp/claude-1001/o1 <==
2.022065986121126 2.022065986121124 0.15807876619231465 0.1580787661923149
{'seed': 1, 'coef': np.float64(-0.4830379898891236), 'pct_low': np.float64(-1.1381500137142713), 'pct_high': np.float64(0.17081742883207554), 'bca_low': np.float64(-1.1132563117928482), 'bca_high': np.float64(0.1999089349155174)} [-0.5784064177104332, 0.09536842782131016]
(np.float64(2.4232280270074367), np.float64(0.015383267276493449)) (np.float64(2.3536471239002097), np.float64(0.018590249567582248))

==> /tmp/claude-1001/o2 <==
FPR [0.049 0.046 0.052 0.061 0.062 0.052 0.053]

==> /tmp/claude-1001/o3 <==
38 {'table1-groups-matched-at-baseline': 22, 'table2-breakfast-energy-higher': 4, 'table2-breakfast-volume-same': 4, 'table2-glucose-change-same': 4, 'table2-hunger-fullness-thirst-change-same': 12, 'table2-breakfast-evaluations-same': 8, 'compliance-with-intervention': 5, 'table2-diary-intake': 6, 'table2-diary-macronutrients': 6, 'table3-hvlt-day8-retention': 3, 'digit-span-day8-same': 2, 'table3-hvlt-day29-retention-same': 2, 'digit-span-day29-same': 2, 'table3-hvlt-scores': 26, 'appetitive-control-score': 2} ['compliance-with-intervention', 'table3-hvlt-scores']
```

Result: the fetched text is not kept.

**Agent**

**Round 1 verification: Stevenson et al. (2020), Figshare 11841708 v1**

The claims file has 38 claims. My outcomes are 29 reproduced, 3 not reproduced and 6 blocked. "Cell" is the 0-based notebook index.

## A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| table1-groups-matched-at-baseline | reproduced | Cell 16: smallest t-test p = 0.2335, gender p = 0.81 and 0.97, and 22 of 22 means are within tolerance. Every p exceeds 0.23. |
| ws-diet-score-below-norm | reproduced | Cell 18: pooled distance is 0.723 s.d. The separate groups give 0.804 and 0.638, so both readings hold. |
| table2-breakfast-energy-higher | reproduced | Cell 20: Group F = 227.7, p = 7.7e-28, WS higher. Day p = 0.53 and Day x Group p = 0.17. All four means fit. |
| table2-breakfast-volume-same | reproduced | Cell 22: all p ≥ 0.227, and the means fit. |
| glucose-rises-across-breakfast | reproduced | Cell 24: mean rise 1.84, F ≈ 650, p < 1e-45. |
| table2-glucose-change-same | reproduced | Cell 26: all p ≥ 0.149, and the means fit. |
| hunger-fullness-thirst-change-across-breakfast | reproduced | Cell 28: all three p ≤ 2.4e-6, in the stated directions. |
| table2-hunger-fullness-thirst-change-same | **not_reproduced** | Cell 30: Day effect on fullness has p = 0.0197 (type III) and 0.0205 (type II). It stays below 0.05 when any one participant is left out (maximum 0.034). The 12 means all match, so the data agree with the paper but its "no effect" statement does not. |
| table2-breakfast-evaluations-same | reproduced | Cell 32: all p ≥ 0.16. All eight means are within tolerance, though the WS means differ slightly from Table 2. |
| mood-arousal-no-group-differences | **not_reproduced** | Cell 35: alertness Day x Group p = 0.047 under (a), and the same test under (b). The criterion fails on any p < 0.05. The result is fragile (see B2). |
| anthropometrics-stable-across-days | blocked (data_missing) | Weight, height and waist appear once each in the header (cell 3). |
| compliance-with-intervention | blocked (data_missing) | There is no column for target food eaten, receipts or photographs. |
| table2-diary-intake | reproduced | Cell 38: energy p = 0.019, saturated fat p = 5e-8, sugar p = 0.004. Welch agrees, and all six means are within tolerance. The printed p = 0.003 for energy is not matched. |
| table2-diary-macronutrients | reproduced | Cell 40: protein p = 0.009 (lower), fat p = 0.0002 (higher), carbohydrate p = 0.69. The means fit. |
| wl-rating-type-main-effect | reproduced | Cell 43: F = 78.01 (III) and 77.38 (II). Liking falls least in all four cells. |
| wl-three-way-interaction | reproduced | Cell 46: F(2,206) = 3.555, p = 0.030. |
| wl-no-other-effects | reproduced | Cell 48: smallest p = 0.155 under both types. |
| fig1ef-wanting-liking-interaction | reproduced | Cell 50: F = 5.80, p = 0.018. The gap falls from 18.1 to 8.6 in WS and rises from 16.7 to 20.2 in controls. |
| wl-other-pairs-no-interaction | reproduced | Cell 52: p = 0.196 and 0.131, both above 0.13. |
| fig1f-ws-group-day1-vs-day8 | reproduced | Cell 54: F(1,53) = 6.588, p = 0.013, smaller on Day 8. |
| fig1e-controls-unchanged | reproduced | Cell 56: p = 0.377. |
| fig1ef-day8-group-difference | reproduced | Cell 58: F = 8.107, p = 0.0053, WS smaller. |
| day1-no-group-difference | reproduced | Cell 60: p = 0.763. |
| ws-group-day8-equivalent-decline | **not_reproduced** | Cell 62: wanting falls 27.5 and liking 18.9, F(1,53) = 8.93, p = 0.004. The literal Discussion sentence also conflicts with the paper's own Results. |
| prebreakfast-lower-ratings-ws | blocked (data_missing) | Only pre minus post differences are deposited, and pre-breakfast levels cannot be recovered from them. |
| prebreakfast-no-group-interactions | blocked (data_missing) | Same reason. |
| energy-covariate-enlarges-effects | reproduced | Cell 64: d rises for all three effects under every covariate reading run. The Day 8 rise is only 0.004 (see B3). |
| table3-hvlt-day8-retention | reproduced | Cell 67: F = 4.716, p = 0.032, means 92.0 and 97.0. All bootstrap intervals exclude zero. |
| digit-span-day8-same | reproduced | Cell 69: p = 0.225. Raw means 14.15 and 14.73 and adjusted means are within tolerance. |
| table3-hvlt-day29-retention-same | reproduced | Cell 71: p = 0.363, n = 102, and the means fit. |
| digit-span-day29-same | reproduced | Cell 73: p = 0.409, and the means fit. |
| table3-hvlt-scores | blocked (data_missing) | No trial or delayed-recall scores exist. Two of the 26 expected values (Day 1 retention) can be tested, and both match (cell 87). |
| memory-and-craving-questionnaires-same | blocked (data_missing) | There is no such column. |
| appetitive-control-score | reproduced | Cell 76, reading (b): 9.455 (2.07 to 16.84) and -3.492 (-11.37 to 4.38). Reading (a) has the opposite signs. |
| hvlt-appetitive-correlation-all | reproduced | Cell 78: rho = 0.249, p = 0.010. |
| fig2b-correlation-ws-group | reproduced | Cell 80: rho = 0.4585, p = 0.00049, which is also below 0.001. |
| fig2a-no-correlation-controls | reproduced | Cell 82: rho = 0.0095, p = 0.947. |
| correlations-differ-between-groups | reproduced | Cell 85: Z = 2.416 (a) and 2.347 (b), p = 0.016 and 0.019. |

**Archive check for the blocked claims.** Figshare's API lists one version with one file, `rsos191338_si_001.xlsx` (52,994 bytes, MD5 4c287d1e…). The only other Figshare record I found for the paper is a Sussex repository entry holding one PDF. Beyond the two Day 1 retention values, no part of a blocked claim can be tested from the deposit.

## B. Problems

No problem I found changes an outcome. Items 1 to 3 limit how three of the outcomes should be described.

1. **[does not affect a conclusion] Fullness, cell 30.** The Day effect should be described as contradicting one of nine absences. Hunger, thirst and every effect involving Group are null. Within groups, the change is significant only in controls (p = 0.009; WS p = 0.29).
2. **[does not affect a conclusion] Mood, cell 35.** The failure rests on p = 0.047, uncorrected, among 8 tests in reading (a). It rises above 0.05 in 44 of 105 leave-one-out runs. The two readings are not independent confirmation, because (b)'s Day x State x Group is algebraically the same test as (a)'s Day x Group. "Not reproduced" follows the criterion but is weak evidence against the paper.
3. **[does not affect a conclusion] Energy covariate, cell 64.**
   - Breakfast energy is almost determined by group (cell 20, Group d = 2.97), so the adjusted group effects rely heavily on extrapolation. The notebook does not say this.
   - The Day 8 increase (d 0.561 to 0.565) is negligible.
   - A covariate that varies by day within the three-way ANOVA was not run. The claims file does not list it either.
4. **[does not affect a conclusion] Wrong count, cell 86.** It says "Of the 22 expected values" for table3-hvlt-scores. The claims file lists 26.
5. **[does not affect a conclusion] Broken reference, cell 86.** It points to a cell named `finding-missing-measures`, but no cell has that id. The intended cell is index 6 (id `c006`).
6. **[does not affect a conclusion] Unshown statement, cell 86.** It says the paper's supplement is the same file, with no output to support it. I compared MD5s and it is true.
7. **[does not affect a conclusion] Diary mismatch, cells 12 and 38.**
   - The deposited diary values do not exactly give Table 2. Energy is 10244.7 and 8836.7, against 10127.4 and 8548.8 printed.
   - Energy p is 0.019, against 0.003 printed. The printed means and intervals themselves imply about 0.005.
   - The deposit therefore differs from the analysed diary data, or the table contains errors. A plain "reproduced" should carry this note.
8. **[does not affect a conclusion] Post hoc search, cell 33.** Dropping subject 7 reproduces the four WS breakfast evaluation means. The cell is honestly labelled as a search made after the fact, and it is suggestive only.
9. **[does not affect a conclusion] Inclusion criteria, cell 13.** 30 of 105 participants fall outside at least one stated criterion on Day 1 values. Keeping them is right, since the paper's n and F values need all 105. No sensitivity run is shown.
10. **[does not affect a conclusion] Inferred columns, `COLUMNS` in `wsdiet.py`.** `happy1` and `happy2` (and the other moods) are assumed to be before and after breakfast, with no table to check against. Swapping them would flip signs but leave every p-value unchanged. The second `D1chthir` column as Day 8 thirst is confirmed by its means (cell 8).
11. **[does not affect a conclusion] Claims file.**
    - `compliance-with-intervention` and `table3-hvlt-scores` have no criterion, so neither could be judged by a stated rule if data appeared.
    - I found no misreading of the paper that changes a test. The conflicts it flags are real: the energy sentence, "equivalent decline", and the sign of the control score.
    - Its suspicion of a misprint in the control activity interval is supported. Cell 16 gives a lower bound of 3693.4 against 3963.4 printed, which looks like transposed digits.

**Code checks that passed**
- `mixed_anova` matched independent per-contrast OLS on synthetic data for type III, type II and a covariate model.
- Its false-positive rate was 0.046 to 0.062 over 1,000 null simulations.
- `ancova` matched statsmodels, and `bootstrap_group` gave intervals close to the OLS interval.
- `compare_correlations` gives 2.42 and 2.35 from the printed coefficients.
- I found no hard-coded results; typed-in paper values are used only for comparison. There is no train/test step, so leakage does not arise, and the paper states no chance level.

## C. What I could not check

- **Workbook values.** I did not recompute anything from the data, as instructed. All outcomes rest on the notebook's printed outputs and my tests of the helper on synthetic data.
- **How `%Del Ret` was computed.** Trial and delayed-recall scores are not deposited, so no added output could settle this.
- **Averaging over six foods, and over two diary days.** Only the finished scores are deposited, so both must be taken on trust.
- **What the paper bootstrapped.** The text does not say. The F test and both bootstrap intervals agree, so the outcome does not depend on it.
- **Effect of ineligible participants.** The key ANOVAs, the ANCOVA and the correlations rerun without the 30 participants in cell 13 would have shown this.
- **Energy covariate overlap.** The range of breakfast energy by group, and a run with the day-varying covariate, would have shown how far the adjustment extrapolates.

## End of run

13 turns, 2 minutes, $1.16 at API prices, result: success.
