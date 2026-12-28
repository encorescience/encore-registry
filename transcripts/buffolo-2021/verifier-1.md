# buffolo-2021 · verifier-1 · run 52056561950

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | grep -v '/dev/null' | head -80; wc -c paper/* docs/* 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('reproduce_buffolo_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback') or ''
        print('--- OUT'); print(''.join(t))
        if 'data' in o: print(list(o['data']))
E
```

```
<persisted-output>
Output too large (34.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7f75af2c-be56-4f85-81a3-28160a0e66d6/tool-results/bral9579c.txt

Preview (first 2KB):
##### [0] markdown
# Reproducing Buffolo et al. (2021) from Zenodo record 17805854

**Paper.** Buffolo F, Petrosino V, Albini M, et al. (2021). Neuroinflammation induces synaptic scaling
through IL-1β-mediated activation of the transcriptional repressor REST/NRSF. *Cell Death & Disease*
12:180. [doi:10.1038/s41419-021-03465-6](https://doi.org/10.1038/s41419-021-03465-6). The claims file
was written from the version of record (full text and supplement).

**Dataset.** [ZENODO:17805854](https://zenodo.org/records/17805854), doi:10.5281/zenodo.17805854,
published 2025-12-03. The paper cites no deposit. This is the only published version, so it is the one
pinned. It holds one file, read here from Zenodo into memory:

| File | Bytes | MD5 |
|---|---|---|
| Buffolo et al, 2021 Cell Death Dis - deposited data.xlsx | 15225 | 438883e9eef6813bde3f38e845a74575 |

[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
cat deposited.py
```

```
"""Loading and tests for the deposited values of Buffolo et al. (2021), Zenodo record 17805854.

Buffolo, Petrosino, Albini et al. (2021), Cell Death & Disease 12:180, doi:10.1038/s41419-021-03465-6.

The record holds one Excel workbook of three sheets. It is read from Zenodo into memory, its MD5 is
checked against the record's, and nothing is written to disk.

Where the choices come from:

- Which column is which panel is not in the paper. `COLUMNS` gives the mapping used, from the
  sheets' titles and headings (the notebook's data check says why for each).
- Two groups: the Student's t test and the Mann-Whitney test, exact and by normal approximation, are
  the readings the claims' criteria name. The rule that picks one (t when the Kolmogorov-Smirnov test
  finds both groups normal) is in the paper's Methods, "Statistical analysis". Its form is open, so
  the plain test with the sample's mean and SD and the Lilliefors correction are both run.
- Four groups: two-way ANOVA with Bonferroni's tests (Figure 6 legend). The comparisons use the
  ANOVA's residual variance, as Bonferroni's tests after an ANOVA do (standard form). The three
  families are those of the criteria. The uncorrected p is a lower bound for any family.
- The exact Mann-Whitney p is conditional on the observed ties (midranks), computed by counting.
- `STEPS`: the smallest nonzero value in each block of the VGLUT sheet, as an exact fraction. They
[... 164 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 36000 buffolo-2021.yaml
```

```
<persisted-output>
Output too large (35.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7f75af2c-be56-4f85-81a3-28160a0e66d6/tool-results/b5aupg6pl.txt

Preview (first 2KB):
# Claims for Buffolo, Petrosino, Albini et al. (2021), Cell Death & Disease 12:180, on ZENODO:17805854.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (pilot-20).
#
# Text read: the version of record, full text with Methods and figure legends (Europe PMC JATS,
# PMC7884694), and the supplement (41419_2021_3465_MOESM1_ESM.docx, Supplementary Figures 1 to 3
# with legends). The significance marks are printed only in the figures, so Figures 1 to 6 were read
# in the PMC open-access PDF and Supplementary Figures 1 to 3 in the docx. The correction of
# 2023-05-08 (doi:10.1038/s41419-023-05805-0) was read too: it changes the funding statement only.
# The paper links no analysis code, so none was read. It names Minianalysis, Prism 7, SigmaStat 13
# and ImageJ. Of the dataset only the title and description on Zenodo were read; they say that it is
# the dataset of this paper, without listing experiments.
#
# The data the paper used, as it reports them (all in vitro, mouse):
# - N2a neuroblastoma cells, differentiated 3 days in retinoic acid, 24 h in supernatant of activated
#   (Stim) or non-activated (NS) T cells (Figure 1a to 1d), or treated with IL-1beta (Suppl. Figure 1).
[... 9 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +36001 buffolo-2021.yaml
```

**Agent calls Bash**

```bash
head -c 45000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

```
<persisted-output>
Output too large (33.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7f75af2c-be56-4f85-81a3-28160a0e66d6/tool-results/btmvsptfh.txt

Preview (first 2KB):
d and (b) divided by
    Lamin B1. Unpaired two-tailed Student's t test, as the legend names. The figure draws vehicle as
    a line at 1, so if vehicle values are all 1 the test is run on them as they are, with a one-sample
    t test against 1 as a variant. Reproduced when the mean is higher in IL-1β than in vehicle with
    p < 0.05; not reproduced otherwise. The figure also marks the cytosolic fraction as raised (p <
    0.01), which the text does not mention; it is reported and not judged.
- id: fig4c-il1b-pcreb-up
  statement: IL-1β for 20 min raises Ser133-phosphorylated CREB in cortical neurons.
  source: Results, IL-1β increases β-catenin nuclear translocation, paragraph 1; Figure 4c
  quote: we found a significant increase in Ser-133-phosphorylated CREB
  statistics:
  - test: unpaired two-tailed Student's t test
    p: 0.001
    p_relation: <
  criterion: Values are band intensities over calnexin, the loading control (figure legend), relative
    to control. The paper does not describe the densitometry, so blot images without values leave the
[... 16 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/7f75af2c-be56-4f85-81a3-28160a0e66d6/tool-results/bral9579c.txt"
}
```

```
1	
2	##### [0] markdown
3	# Reproducing Buffolo et al. (2021) from Zenodo record 17805854
4	
5	**Paper.** Buffolo F, Petrosino V, Albini M, et al. (2021). Neuroinflammation induces synaptic scaling
6	through IL-1β-mediated activation of the transcriptional repressor REST/NRSF. *Cell Death & Disease*
7	12:180. [doi:10.1038/s41419-021-03465-6](https://doi.org/10.1038/s41419-021-03465-6). The claims file
8	was written from the version of record (full text and supplement).
9	
10	**Dataset.** [ZENODO:17805854](https://zenodo.org/records/17805854), doi:10.5281/zenodo.17805854,
11	published 2025-12-03. The paper cites no deposit. This is the only published version, so it is the one
12	pinned. It holds one file, read here from Zenodo into memory:
13	
14	| File | Bytes | MD5 |
15	|---|---|---|
16	| Buffolo et al, 2021 Cell Death Dis - deposited data.xlsx | 15225 | 438883e9eef6813bde3f38e845a74575 |
17	
18	**What the record holds.** Five measures in cultured cortical neurons, one value per row, in three
19	sheets. There is no README. A search of Zenodo for the paper's subject found no other record of it, and
20	the paper's data statement says that data are available from the corresponding author on request.
[... 567 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "buffolo-2021.yaml",
 "allow_large": true
}
```

```
1	# Claims for Buffolo, Petrosino, Albini et al. (2021), Cell Death & Disease 12:180, on ZENODO:17805854.
2	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
3	# protocol as stated in docs/protocol.md (pilot-20).
4	#
5	# Text read: the version of record, full text with Methods and figure legends (Europe PMC JATS,
6	# PMC7884694), and the supplement (41419_2021_3465_MOESM1_ESM.docx, Supplementary Figures 1 to 3
7	# with legends). The significance marks are printed only in the figures, so Figures 1 to 6 were read
8	# in the PMC open-access PDF and Supplementary Figures 1 to 3 in the docx. The correction of
9	# 2023-05-08 (doi:10.1038/s41419-023-05805-0) was read too: it changes the funding statement only.
10	# The paper links no analysis code, so none was read. It names Minianalysis, Prism 7, SigmaStat 13
11	# and ImageJ. Of the dataset only the title and description on Zenodo were read; they say that it is
12	# the dataset of this paper, without listing experiments.
13	#
14	# The data the paper used, as it reports them (all in vitro, mouse):
15	# - N2a neuroblastoma cells, differentiated 3 days in retinoic acid, 24 h in supernatant of activated
16	#   (Stim) or non-activated (NS) T cells (Figure 1a to 1d), or treated with IL-1beta (Suppl. Figure 1).
17	# - Primary cortical neurons, C57BL/6J, embryonic day 17. T cell supernatant from 7 to 8 DIV
18	#   (Figure 1e to 1h); contactless co-culture for 24 h with LPS-activated or vehicle-treated microglia
19	#   from 14 DIV (Figure 2); TNF-alpha, IL-1beta, IFN-gamma, IL-6 or their mix, 20 ng/ml each, from
20	#   7 DIV for 24 h, and IL-1beta for 20 min to 72 h (Figure 3); IL-1beta for 24 h (Figure 4a, 4b) or
[... 923 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "VGLUT|statistic|normal|kolmogorov|bonferroni|Fig(ure|\.) ?(1|3|4|6)|n ?=|supplement|availab|request" paper/*.txt | cut -c1-2500
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://zenodo.org/api/records/17805854; echo; curl -s https://zenodo.org/api/records/17805854/versions; echo; curl -s 'https://zenodo.org/api/records?q=REST+neuroinflammation+synaptic+scaling&size=10' | python3 -c "import json,sys;[print(h['id'],h['metadata']['title']) for h in json.load(sys.stdin)['hits']['hits']]"; python3 -c "import scipy,pandas,statsmodels;print('ok')"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
f=paper/10.1038-s41419-021-03465-6.txt; grep -n -i -E "Statistical analysis" $f; grep -n -A6 -i -E "^#+ .*(Statistical|Immunofluor|Data avail)" $f | cut -c1-3500; grep -n -E "activated T cells, |VGLUT|Bonferroni|independent" $f | cut -c1-4500 | tail -n 22
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy pandas scipy statsmodels fsspec 2>&1 | tail -3; $TMPDIR/v/bin/python -c "import statsmodels;print('ok')"
python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_buffolo_2021.ipynb'))
for i,c in enumerate(nb['cells']):
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        if 'image/png' in d:
            p=os.environ['TMPDIR']+f'/c{i}.png';open(p,'wb').write(base64.b64decode(d['image/png']));print(p)
E
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
ok
/tmp/claude-1001/c16.png
/tmp/claude-1001/c18.png
/tmp/claude-1001/c20.png
```

**Agent calls Bash**

```bash
f=paper/10.1038-s41419-021-03465-6.txt; grep -n -E "Fig(ure)?\.? ?[1346]" $f | grep -v "^8[0-9]:" | cut -c1-90; grep -n -o -E ".{600}Bonferroni.{300}" $f | tail -8; grep -n -o -E ".{0,700}Mann.Whitney U.{0,200}" $f; grep -n -o -E ".{500}\(Fig\. 6 ?a, b.{900}" $f; grep -n -i -o -E ".{200}(on reasonable request|from the corresponding).{50}" $f
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np,pandas as pd, deposited as d
from scipy import stats
r=np.random.default_rng(0)
x,y=r.normal(size=7),r.normal(.8,1,8)
print('exactMW',d.exact_mann_whitney(x,y),stats.mannwhitneyu(x,y,method='exact').pvalue)
from itertools import combinations
x=np.array([0,0,1,2.]);y=np.array([1,2,2,3,3.]);a=np.r_[x,y];k=stats.rankdata(a);c=4*k.sum()/9;s=abs(k[:4].sum()-c)
print('ties',d.exact_mann_whitney(x,y),np.mean([abs(sum(k[list(i)])-c)>=s-1e-9 for i in combinations(range(9),4)]))
g={n:pd.Series(r.normal(m,1,k)) for n,m,k in zip(d.GROUPS,[1,0,2,2],[18,16,32,36])}
t=d.long_table(g); c=d.compare(t,'dCre Veh','dCre IL-1b')
sse=sum(((s-s.mean())**2).sum() for s in g.values()); ms=sse/98
D=g['dCre IL-1b'].mean()-g['dCre Veh'].mean(); p=2*stats.t.sf(abs(D)/np.sqrt(ms*(1/18+1/16)),98)
print('compare',c['uncorrected p'],p,c['(a) all six pairs'],min(1,6*p))
# dunn: 2-group equals KW
t2=t[t.group.isin(d.GROUPS[:2])].copy(); t2['y']=t2.y.round(0)
print('dunn',d.dunn(t2,*d.GROUPS[:2]),stats.kruskal(*[t2.y[t2.group==q] for q in d.GROUPS[:2]]).pvalue)
# summary-based rechecks
from math import sqrt
for nm,a,b in (('dCre',(1.2029,18),(.5176,16)),('Cre',(2.0473,32),(1.5467,36))):
    print(nm,2*stats.t.sf(abs(b[0]-a[0])/sqrt(191.2051/98*(1/a[1]+1/b[1])),98))
# ANOVA re-derive: SE diff
print('REST t p',2*stats.t.sf(2.1815,10),'bcat',2*stats.t.sf(3.771784,54))
# false-fit chance of block test for arbitrary values: 1/3-decimal data
v=r.uniform(.4,3.5,20000)
for st in (6/551,20/2234): print('bcat chance fit',np.mean(abs(v/st-np.round(v/st))<1e-3))
print('vglut chance fit',np.mean([len(d.blocks_of(q))>0 for q in v]))
E
$TMPDIR/v/bin/python $TMPDIR/t.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c18.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c20.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c16.png"
}
```

Result: not kept, because it reads the paper's text.

```
exactMW 0.8665112665112665 0.8665112665112666
ties 0.07936507936507936 0.07936507936507936
compare 0.38640466672231627 0.38640466672231627 1.0 1
dunn 0.5428567114614674 0.5428567114614665
dCre 0.15649682551946337
Cre 0.14338715772558255
REST t p 0.05410811162936706 bcat 0.0004039937924899738
bcat chance fit 0.0027
bcat chance fit 0.0015
vglut chance fit 0.0
```

Result: no output.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
f=paper/10.1038-s41419-021-03465-6.txt; sed -n '115,122p;125,130p;139,148p;151,160p' $f | cut -c1-3500; grep -n -i "availab" $f | cut -c1-400; sed -n '91p;255,265p' $f
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
$TMPDIR/v/bin/pip -q install pyyaml 2>&1 | grep -v notice; cat > $TMPDIR/q.py <<'E'
import sys; sys.path.insert(0,'
import yaml,re,glob,json,collections
import numpy as np,pandas as pd,deposited as d
from scipy import stats
n=lambda s:re.sub(r'\s+','',s)
T=n(open(glob.glob('paper/*.txt')[0]).read())
C=yaml.safe_load(open('buffolo-2021.yaml'))['claims']
print(len(C),'claims')
for c in C:
    for q in (c.get('quote') or '').split(' ... '):
        if q and n(q) not in T: print('QUOTE MISSING',c['id'],q)
nb=json.load(open('reproduce_buffolo_2021.ipynb'));s=''.join(nb['cells'][0]['source'])
st=dict(re.findall(r'^\| (\S+) \| (\w+)',s,re.M)); ids=[c['id'] for c in C]
print(set(ids)-set(st),collections.Counter(st[i] for i in ids))
# type III main effects/interaction vs contrast t-tests on cell means
r=np.random.default_rng(1);g={k:pd.Series(r.normal(m,1,z)) for k,m,z in zip(d.GROUPS,[1,0,2,2],[18,16,32,36])}
t=d.long_table(g);fit,a=d.two_way(t);m=[g[k].mean() for k in d.GROUPS];N=[18,16,32,36]
for w,nm in (([1,1,-1,-1],'virus'),([1,-1,1,-1],'treat'),([1,-1,-1,1],'int')):
    print(nm,np.dot(w,m)**2/(fit.mse_resid*sum(1/x for x in N)))
print(a.F.round(6).tolist())
# notebook F's from printed summaries
m=[1.2029,.5176,2.0473,1.5467];ms=191.2051/98
print([round(np.dot(w,m)**2/(ms*sum(1/x for x in N)),4) for w in ([1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1])])
print('NB block mean t',stats.ttest_ind([2.414,1.455],[1,1]).pvalue)
E
$TMPDIR/v/bin/python $TMPDIR/q.py
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/dx && cd $TMPDIR/dx && unzip -qo paper/*.docx && ls -la word/media; ls docs 2>&1 | head -3
```

Result: not kept, because it reads the paper's text.

Result: not kept, because it reads the paper's text.

**Agent**

The printed cell means, sizes and residual sum of squares are enough to compute the block-adjusted ANOVA that the helper supports but the notebook never runs, so I'll check that as well.

**Agent calls Bash**

```bash
cat > $TMPDIR/b.py <<'E'
import numpy as np
from scipy import stats
# columns dCreVeh,dCreIL,CreVeh,CreIL ; rows blocks 1-3 (cell 21)
M=np.array([[1.275,.174,1.252,1.797],[1.0,.566,.920,.802],[1.286,.568,4.048,2.405]])
N=np.array([[6,2,5,6],[5,9,16,17],[7,5,11,13]])
gm=(M*N).sum(0)/N.sum(0);print('group means',gm.round(3),N.sum(0))
SSW=191.2051-(N*(M-gm)**2).sum()
X=[];y=[];w=[]
for b in range(3):
  for g in range(4):
    X.append([g==k for k in range(4)]+[b==1,b==2]);y.append(M[b,g]);w.append(N[b,g])
X=np.array(X,float);y=np.array(y);W=np.diag(w)
C=np.linalg.inv(X.T@W@X);B=C@X.T@W@y;lof=(np.array(w)*(y-X@B)**2).sum()
df=102-6;ms=(SSW+lof)/df
def out(n,c,e,V,m,df):
    s=np.sqrt(m*V);p=2*stats.t.sf(abs(e/s),df);print(n,round(e,3),'p',round(p,4),'x2,3,6',[round(min(1,k*p),4) for k in (2,3,6)])
for n,c in {'dCre IL-Veh':[-1,1,0,0,0,0],'Cre IL-Veh':[0,0,-1,1,0,0],'Cre-dCre veh':[-1,0,1,0,0,0],'interaction':[1,-1,-1,1,0,0]}.items():
    c=np.array(c,float);out('additive block: '+n,c,c@B,c@C@c,ms,df)
ms2=SSW/90
for n,(i,j) in {'dCre IL-Veh':(0,1),'Cre IL-Veh':(2,3),'Cre-dCre veh':(0,2)}.items():
    out('full block model, equal block weight: '+n,0,(M[:,j]-M[:,i]).mean(),(1/N[:,i]+1/N[:,j]).sum()/9,ms2,90)
E
$TMPDIR/v/bin/python $TMPDIR/b.py
```

```
group means [1.203 0.518 2.047 1.547] [18 16 32 36]
additive block: dCre IL-Veh -0.444 p 0.2917 x2,3,6 [np.float64(0.5835), np.float64(0.8752), 1]
additive block: Cre IL-Veh -0.535 p 0.069 x2,3,6 [np.float64(0.138), np.float64(0.2071), np.float64(0.4141)]
additive block: Cre-dCre veh 1.017 p 0.0055 x2,3,6 [np.float64(0.011), np.float64(0.0165), np.float64(0.0331)]
additive block: interaction -0.091 p 0.8591 x2,3,6 [1, 1, 1]
full block model, equal block weight: dCre IL-Veh -0.751 p 0.0712 x2,3,6 [np.float64(0.1423), np.float64(0.2135), np.float64(0.427)]
full block model, equal block weight: Cre IL-Veh -0.405 p 0.1654 x2,3,6 [np.float64(0.3308), np.float64(0.4961), np.float64(0.9923)]
full block model, equal block weight: Cre-dCre veh 0.886 p 0.0091 x2,3,6 [np.float64(0.0182), np.float64(0.0273), np.float64(0.0546)]
```

**Agent**

Checked against the claims file and the paper text. The dataset was not downloaded and the notebook was not re-run. `docs/protocol.md` is not among my materials, so its rules are applied only as the task and the claims file restate them.

## A. Outcomes

The claims file has 42 claims. The notebook tests 4 and lists 38 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig1e-neuron-rest-protein-up | not_reproduced | Cell 16: Stim is higher (1.267 vs 1.000, n = 6 and 6), but Student t gives p = 0.0541 (95% CI -0.006 to 0.539). Mann-Whitney gives 0.132 exact, 0.109 and 0.128 by normal approximation. Both forms of the KS test call both groups normal, so the t test applies, and every reading of the criterion misses p < 0.05. |
| fig1h-neuron-nuclear-bcatenin-up | reproduced | Cell 18: 1.551 vs 1.000, Student t p = 0.0004, exact Mann-Whitney p = 0.0002. It holds within each normalisation block (p = 0.015 and 0.003). This depends on treating 26 and 30 values as independent points (B1). |
| fig6b-control-excitatory-density-down | not_reproduced | Cell 21: the mean is lower with IL-1β (0.518 vs 1.203), but the ANOVA comparison gives uncorrected p = 0.157, and 0.94, 0.47 and 0.31 under the three families. All listed variants and Dunn's test (uncorrected p = 0.064) also miss 0.05. |
| fig6b-rest-ko-occludes-excitatory-density | reproduced, by the letter of the criterion | Cell 22: p = 0.143 uncorrected, and 0.86, 0.43 and 0.29 corrected. The evidence for occlusion is weak: the claim depends on fig6b-control, which fails. The differences are similar (-0.50 in Cre, -0.69 in ΔCre), and the interaction p is 0.754. |
| fig3a, fig3b (IL-1β selective) | blocked: data_missing | Only control and IL-1β 24 h are deposited. IL-1β is raised (cell 24: p = 0.0002 for mRNA, 0.0035 for protein), but selectivity needs the other cytokines and the mix. |
| fig3c-il1b-rest-mrna-fast | blocked: data_missing | The criterion is decided at 20 min, which is absent. |
| fig3d-il1b-rest-protein-24h | blocked: data_missing | The 24 h half points the paper's way (p = 0.0035, two-group t test). The 20 min group and the ANOVA are missing. |
| fig6bd-rest-ko-synapse-density-up | blocked: data_missing | The inhibitory counts are absent. The excitatory half can be tested (B4). |
| The other 33 claims | blocked: data_missing | No sheet matches them. |

**Archive check.** The Zenodo API shows one version and one file (15,225 bytes, matching MD5), and the description lists no other data. A title search found no companion record. The sheet headings in cell 3 support the notebook's list of missing panels. Only the five partly covered claims (fig3a, 3b, 3c, 3d and 6bd) can be tested in part.

## B. Problems

1. **[affects a conclusion] Cells 17 and 18, unit of analysis for fig1h.**
   - The claims file reads four plotted points per group, but the record has 26 and 30 values, probably cells or fields. The legend's unit is "at least n = 3 independent experiments".
   - The notebook states the assumption but not that it risks pseudoreplication. With the two block means as units, p = 0.190, although n = 2 per group has almost no power.
   - "Reproduced" holds for the deposited values, not for independent experiments.

2. **[affects a conclusion] Cells 19 and 22, the occlusion claim.** "Reproduced" comes from a non-significant result while the effect it should abolish is also non-significant. Any conclusion should state the failed dependency and the interaction p of 0.754.

3. **[does not affect a conclusion] Cells 19 to 21, the normality rule.**
   - The paper's Methods prescribe Kruskal-Wallis/Dunn for non-normal data. Lilliefors rejects normality in three of the four groups (p = 0.001 each).
   - The notebook calls the ANOVA "the paper's test" and lists Dunn among variants that do not decide, without mentioning the rule. Plain KS is not shown here, unlike in cells 16 and 18.
   - The Figure 6 legend and the criterion do name ANOVA, and Dunn's corrected p is at least 0.129 for both claims.

4. **[does not affect a conclusion] Cells 23 to 25, fig6bd.**
   - The notebook does not say what its excitatory result implies. Under the criterion's test, p is 0.257, 0.129 and 0.086 for the three families, so full reproduction is already ruled out and the best possible outcome is partial.
   - This is sensitive to the model. My block-adjusted ANOVA, rebuilt from the rounded means in cell 21, gives uncorrected p of about 0.006, or about 0.03 after multiplying by 6.

5. **[does not affect a conclusion] `two_way(block=True)` is never called.** From the printed summaries, an additive block term gives uncorrected p of about 0.29 for IL-1β in ΔCre and 0.07 in Cre. Neither tested outcome changes.

6. **[does not affect a conclusion] Cells 11 and 12, missing ΔCre vehicle values.**
   - The inference that four low counts (1, 0, 0, 0) were used for normalisation and then left out is well supported: all 96 nonzero values fit exactly one block, and the refilled mean is 1.0.
   - It remains an inference. Restoring the values weakens the ΔCre effect (uncorrected p = 0.291).
   - `STEPS` and the β-catenin divisors were found from the data. This is disclosed for `STEPS` in the module docstring, and they feed only variants.

7. **[does not affect a conclusion] Cell 24, control variance.** The t tests use controls that are all 1 (protein) or mostly one repeated value (mRNA), which understates the variance. Cell 14 says so, but cell 24 does not repeat it. The one-sample tests give p = 0.006 and 0.048, so the protein result is marginal.

8. **[does not affect a conclusion] Cell 4, column mapping.** The mapping rests on headings only. The IL-1β protein columns are headed "Unstimulated/Stimulated", not vehicle/IL-1β, and cell 4 does not mention this. It touches blocked claims only.

9. **[does not affect a conclusion] Cells 0 and 5.** The claim status table and the `have` dictionary are typed by hand, not derived from the data. I checked them against the claims file and the printed headings and found no error.

10. **[does not affect a conclusion] Claims file, Figure 6b.**
    - The criterion says the legend leaves open whether a point is one count or a mean. The panel b legend says "the mean number of excitatory boutons", which leans towards a mean.
    - The Figure 5 and 6 criteria also omit the Kruskal-Wallis/Dunn rule.
    - All quotes in the claims file match the paper text.

**Checks that passed**
- `exact_mann_whitney`, `compare`, `dunn` and the type III ANOVA match independent calculations on synthetic data, including ties.
- The headline p-values recompute from the printed statistics.
- Nothing is simulated, no train/test split or chance level applies, and I found no hard-coded result.

## C. What I could not check

- **Raw cell values and blank positions**, because the dataset was not to be downloaded. A printout of each sheet with row numbers would allow it.
- **Match to the published panels.** Significance marks, bar heights and point counts are only in the figures, and the main figures are not in `paper/`. A table of deposited n and means beside those read from Figures 1e, 1h and 6b would show whether these are the plotted data.
- **Coverslip, dendrite, cell or preparation for any value.** The record does not name them, so reading (ii) for Figure 6b cannot be run and the effective n for Figure 1h is unknown.
- **Block assignment of zeros in `add_blocks`**, including its special case for row 4. A printout of row, value, block and count for all 102 VGLUT values would allow it.
- **Robustness of the excitatory half of fig6bd.** Dunn's test for Cre Veh vs ΔCre Veh and the output of `two_way(block=True)` would settle it.

## End of run

22 turns, 4 minutes, $1.06 at API prices, result: success.
