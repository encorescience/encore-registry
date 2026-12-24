# willett-2016 · verifier-1 · run 51151723848

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | xargs ls -la; for f in $(find . -name '*claims*' -type f); do echo "== $f"; cat $f; done
```

```
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 19:40 ./.bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 19:40 ./.bashrc
-rw-r--r-- 1 runner runner       0 Dec 22 19:48 ./.env
-rw-r--r-- 1 runner runner       0 Dec 22 19:48 ./.env.development
-rw-r--r-- 1 runner runner       0 Dec 22 19:48 ./.env.development.local
-rw-r--r-- 1 runner runner       0 Dec 22 19:48 ./.env.local
-rw-r--r-- 1 runner runner       0 Dec 22 19:48 ./.env.production
-rw-r--r-- 1 runner runner       0 Dec 22 19:48 ./.env.production.local
-rw-r--r-- 1 runner runner       0 Dec 22 19:48 ./.env.test
-rw-r--r-- 1 runner runner       0 Dec 22 19:48 ./.env.test.local
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 19:40 ./.gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 19:40 ./.github
-rw-r--r-- 1 runner runner       0 Dec 22 19:48 ./.gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 19:40 ./.idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 19:40 ./.mcp.json
-rw-r--r-- 1 runner runner       0 Dec 22 19:48 ./.npmrc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 19:40 ./.profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 19:40 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 22 19:40 ./.vscode
-rw-r--r-- 1 runner runner       0 Dec 22 19:48 ./.yarnrc
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,glob
for f in glob.glob('**/*.ipynb',recursive=True):
    nb=json.load(open(f))
    print(f,len(nb['cells']))
    for i,c in enumerate(nb['cells']):
        print(f'\n##### {i} {c["cell_type"]}'); print(''.join(c['source']))
        for o in c.get('outputs',[]):
            t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
            print('--- OUT',o['output_type']); print(t)
E
```

```
<persisted-output>
Output too large (79KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/cb77eef4-e6cc-47db-86b4-3674df0ca061/tool-results/b4b92t354.txt

Preview (first 2KB):
reproduce_willett_2016.ipynb 65

##### 0 markdown
# Reproducing Willett et al. (2016) from DRYAD:m905qfv5j

**Paper.** Willett JA, Will T, Hauser CA, Dorris DM, Cao J, Meitzen J (2016). No Evidence for Sex Differences in the
Electrophysiological Properties and Excitatory Synaptic Input onto Nucleus Accumbens Shell Medium Spiny Neurons.
*eNeuro* 3(1). [doi:10.1523/eneuro.0147-15.2016](https://doi.org/10.1523/eneuro.0147-15.2016). The claims file was
written from the open-access full text (PMC4757778); its figures were not seen.

**Dataset.** [DRYAD:m905qfv5j](https://doi.org/10.5061/dryad.m905qfv5j), version id 220993. The paper cites no
version, and this is the only published version Dryad lists. The analysis reads `Data.xlsx`, SHA-256
`c19df6b947f19db09f476a4bad833aa65f6172e22c098305d75722be79fa7a20`. Dryad files need a token to download, so the
registry stages the pinned version before the notebook runs (docs/archives/dryad.md); the first cell checks the
file against the SHA-256 in Dryad's public file list.

[... 27 more lines not kept]
```

**Agent calls Bash**

```bash
cut -c1-3000 willett-2016.yaml | head -c 26000
```

```
# Claims for "No Evidence for Sex Differences in the Electrophysiological Properties and Excitatory
# Synaptic Input onto Nucleus Accumbens Shell Medium Spiny Neurons" (eNeuro, 2016).
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-22,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read: the full text in PubMed Central (PMC4757778, open access JATS as served by Europe PMC,
# flattened), with the Methods, Tables 1 to 3, the figure legends and the published review synthesis.
# The text cites no supplement and links no code, so none was read. No PDF was supplied, so the figures
# themselves were not seen; every value here comes from the text and the tables. The dataset's data and
# files were not looked at.
#
# Data the paper used: whole-cell patch-clamp recordings from medium spiny neurons (MSNs) in the medial
# nucleus accumbens shell, in acute coronal slices at 27 C, from 12 female and 9 male Sprague Dawley CD
# IGS rats aged P17 to P21. Current clamp, 27 male and 35 female neurons: at least three series of
# depolarizing and hyperpolarizing current injections per neuron, giving the 16 properties of Table 1
# (delay to first spike for 25 and 27 neurons). Voltage clamp at -70 mV in TTX and picrotoxin, in a subset
# of the recordings, 15 male and 21 female neurons: mEPSC frequency, amplitude and decay (Table 2). Signals were filtered at 2 kHz
# and digitized at 10 kHz. The variables needed per neuron are its sex and one value of each property,
# and for Figures 3A and 4C its firing rate and voltage change at each current step.
#
[... 464 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +26001 willett-2016.yaml
```

```
against female with one value per neuron, at the threshold in Statistics
    (p < 0.05). Reproduced when p is 0.05 or more and both means are within tolerance, which is the
    SEM in Table 1. Partially reproduced when p is 0.05 or more and a mean is outside its tolerance.
    Not reproduced when p is below 0.05. The difference in means and its 95% confidence interval are
    reported either way. The time constant is that of a single exponential fitted to the membrane
    potential change in response to -0.02 nA pulses (Data analysis).
- id: table1-capacitance
  statement: Capacitance does not differ between male and female prepubertal nucleus accumbens shell
    medium spiny neurons (mean 70.53 against 78.28 pF).
  source: Table 1, row Capacitance
  inferred: Read from the capacitance row of Table 1. No sentence of the text names this property;
    the note under the table says that no significant differences were detected.
  statistics:
  - about: capacitance, male against female
    test: Student's t test, two-tailed
    statistic: t = 1.17 as printed
    p: 0.09
    ci:
      level: 0.95
      low: -16.7
[... 369 more lines not kept]
```

**Agent calls Bash**

```bash
cat nac_msn.py
```

```
"""Loading and measures for DRYAD:m905qfv5j (Willett et al. 2016), version 220993.

The dataset is one Excel workbook, Data.xlsx. Its sheet "All Cells" has one row per neuron (27 male, 35 female)
with the value of each property of Tables 1 and 2. Further sheets, one per neuron, hold the current-step tables
the values were measured from, for 27 of the 62 neurons (and one neuron that is not in "All Cells").

Where each choice comes from:
- The test of each property (Student's t or Mann-Whitney U) is the one Tables 1 and 2 name for its row (each
  claim's criterion). Threshold p < 0.05, no correction (Statistics).
- Values are rounded to 10 decimals before a Mann-Whitney test, so that equal averages of three measurements that
  differ only in floating-point error count as ties. A standard choice that cannot change an outcome.
- The Mann-Whitney p uses the normal approximation with tie and continuity correction. The paper does not say
  which form was used; the exact and approximate p differ in the third decimal at these n. A standard choice.
- The ANCOVA of Figure 4C (voltage change on injected current, sex as factor, every neuron at every
  hyperpolarizing step; two readings of the effect) is the reading given in the claim's criterion.
- The dip test (Hartigan and Hartigan 1985) is not in the paper. It is shown as the field's usual test for
  bimodality and does not decide an outcome.
"""

from __future__ import annotations
[... 193 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 27000 /home/runner/.claude/projects/-home-runner-work--temp-work/cb77eef4-e6cc-47db-86b4-3674df0ca061/tool-results/b4b92t354.txt
```

```
reproduce_willett_2016.ipynb 65

##### 0 markdown
# Reproducing Willett et al. (2016) from DRYAD:m905qfv5j

**Paper.** Willett JA, Will T, Hauser CA, Dorris DM, Cao J, Meitzen J (2016). No Evidence for Sex Differences in the
Electrophysiological Properties and Excitatory Synaptic Input onto Nucleus Accumbens Shell Medium Spiny Neurons.
*eNeuro* 3(1). [doi:10.1523/eneuro.0147-15.2016](https://doi.org/10.1523/eneuro.0147-15.2016). The claims file was
written from the open-access full text (PMC4757778); its figures were not seen.

**Dataset.** [DRYAD:m905qfv5j](https://doi.org/10.5061/dryad.m905qfv5j), version id 220993. The paper cites no
version, and this is the only published version Dryad lists. The analysis reads `Data.xlsx`, SHA-256
`c19df6b947f19db09f476a4bad833aa65f6172e22c098305d75722be79fa7a20`. Dryad files need a token to download, so the
registry stages the pinned version before the notebook runs (docs/archives/dryad.md); the first cell checks the
file against the SHA-256 in Dryad's public file list.

**What it holds.** A summary sheet with one value of each property per neuron (27 male, 35 female), and per-neuron
sheets with the current-step tables of 27 of the 62. There are no voltage or current traces.

**Methods.** Each property is judged on the test its table names, at p < 0.05 without correction, with the neuron as
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27001 /home/runner/.claude/projects/-home-runner-work--temp-work/cb77eef4-e6cc-47db-86b4-3674df0ca061/tool-results/b4b92t354.txt | head -c 27000
```

```
ainst the paper's 27 +/- 1 C for both sexes.
print(cells.groupby("sex").temperature.agg(["count", "mean", "std", "min", "max"]).round(2).to_string())
print("outside 26 to 28 C:", (~cells.temperature.between(26, 28)).groupby(cells.sex).sum().to_dict())
--- OUT stream
     count   mean   std   min   max
sex                                
F       35  27.12  0.82  25.7  29.3
M       27  26.73  1.61  22.5  29.8
outside 26 to 28 C: {'F': 8, 'M': 14}


##### 12 code
# Table 2 against the file: mean, SEM and p recomputed from the deposited values, beside the printed ones.
for claim in ("fig5b-mepsc-frequency", "fig5c-mepsc-amplitude", "fig5d-mepsc-decay"):
    col, label, unit, test, pm, pf, pstat, pp = nac.PAPER[claim]
    m, f = nac.by_sex(cells, col)
    t_, p_ = nac.compare(m, f, test)
    lo, hi = nac.difference(m, f)[1:]
    print(f"{label}: male {m.mean():.2f} +/- {stats.sem(m):.2f} (printed {pm[0]} +/- {pm[1]}), female {f.mean():.2f} +/- {stats.sem(f):.2f} "
          f"(printed {pf[0]} +/- {pf[1]}); t = {t_:.2f}, p = {p_:.2f} (printed {pstat}, {pp}); CI {lo:.2f} to {hi:.2f}")
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +54001 /home/runner/.claude/projects/-home-runner-work--temp-work/cb77eef4-e6cc-47db-86b4-3674df0ca061/tool-results/b4b92t354.txt
```

```
OUT stream
Inward rectification (MOhm), Mann-Whitney U, two-tailed
  male   n=27  mean 132.9 +/- 17.2 SEM   paper 132.9 +/- 17.17   within tolerance: True   range 26.83 to 430.2
  female n=35  mean 109.3 +/- 9.4 SEM   paper 109.3 +/- 9.4   within tolerance: True   range 24.42 to 234
  U = 426, p = 0.514   paper U = 426.0, p = 0.51
  male minus female 23.6, 95% CI -13.4 to 60.6
  variants: the other test (t) p = 0.206; 
--- OUT stream
one mean per animal (9 male, 12 female) U p = 0.241; leaving out one neuron, p from 0.3620 to 0.678
  by animal, mean (n): F 11-04 131 (3); F 11-05 43.3 (1); F 12-02 73.2 (1); F 12-05 72.2 (3); F 12-13 90.1 (1); F 12-15 113 (3); F 12-16 52.2 (3); F 12-21 150 (3); F 12-23 109 (6); F 12-24 77.9 (3); F 12-28 132 (4); F 12-29 163 (4); M 11-06 78.3 (2); M 12-01 250 (1); M 12-03 67.8 (3); M 12-04 54.1 (4); M 12-14 148 (2); M 12-17 204 (4); M 12-20 139 (2); M 12-22 95.4 (4); M 12-30 198 (5)
  by the criterion: reproduced


##### 47 markdown
### fig4f-percent-inward-rectification

> Percentage of inward rectification does not differ between male and female prepubertal nucleus accumbens shell medium spiny neurons (mean 62.83 against 62.53 %).
>
> "No sex differences were detected in ... percentage of rectification ( Fig. 4 F ; t (61) = 464.0; p > 0.05)" (Results, Passive MSN electrophysiological properties are comparable across sex, paragraph 1; Figure 4F; Table 1, row Inward rectification (%))

[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
head -c 28000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
tail -c +28001 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -c "import yaml,scipy,statsmodels,openpyxl,pandas;print(scipy.__version__)" || pip list 2>/dev/null | grep -i -E "scipy|pandas|yaml|statsm|openpyxl"
for u in versions/220993 versions/220993/files "datasets/doi%3A10.5061%2Fdryad.m905qfv5j" "datasets/doi%3A10.5061%2Fdryad.m905qfv5j/versions"; do echo "== $u"; curl -sS -m 60 "https://datadryad.org/api/v2/$u" | head -c 5000; echo; done
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cat > $TMPDIR/ck.py <<'E'
import re,sys
t=open('willett-2016.yaml').read(); p=re.sub(r'\s+',' ',open('paper/10.1523-eneuro.0147-15.2016.txt').read())
try:
    import yaml
    c=yaml.safe_load(t)['claims']; print('claims',len(c))
    for x in c:
        q=x.get('quote')
        if not q: print('noquote',x['id']);continue
        for part in q.split(' ... '):
            if re.sub(r'\s+',' ',part).strip() not in p: print('QUOTE MISS',x['id'],part)
    import ast
    src=open('nac_msn.py').read(); m=re.search(r'PAPER = (\{.*?\n\})',src,re.S); P=ast.literal_eval(m[1])
    for x in c:
        if x['id'] in P:
            v=P[x['id']];e=x['expected']; s=x['statistics'][0]
            ok=(v[4]==(e[0]['value'],e[0]['tolerance']) and v[5]==(e[1]['value'],e[1]['tolerance']) and v[7]==s['p'] and str(v[6]).rstrip('0').rstrip('.') in s['statistic'] and (v[3]=='U')==('Mann' in s['test']))
            print(x['id'],ok, '' if ok else (v,e,s))
except ImportError: print('no yaml', t.count('\n- id:'))
E
python3 $TMPDIR/ck.py
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sS -m 60 "https://datadryad.org/api/v2/versions/220993" | python3 -I -c "
import json,sys
d=json.load(sys.stdin)
for k,v in d.items():
    if k not in('_links','authors','abstract','funders'): print(k,':',v)"
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install scipy statsmodels pandas openpyxl 2>&1 | tail -2; $TMPDIR/v/bin/python -c "import scipy;print(scipy.__version__)"
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_willett_2016.ipynb'))
for i,c in enumerate(nb['cells']):
    for j,o in enumerate(c.get('outputs',[])):
        d=o.get('data',{}).get('image/png')
        if d:
            p=f"{os.environ['TMPDIR']}/c{i}.png"; open(p,'wb').write(base64.b64decode(''.join(d))); print(p)
E
```

Result: the fetched text is not kept.

```
/tmp/claude-1001/c15.png
/tmp/claude-1001/c56.png
/tmp/claude-1001/c60.png
```

**Agent calls Bash**

```bash
cat > $TMPDIR/syn.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, pandas as pd, nac_msn as nac
from scipy import stats
rng=np.random.default_rng(0)
# ANCOVA helper vs hand-coded nested RSS
I=-np.arange(1,15)/100.; rows=[]
for k in range(27):
    sx='M' if k<11 else 'F'; g=rng.normal(220 if sx=='M' else 180,60)
    rows+= [dict(cell=k,sex=sx,current=i,dv=g*i+rng.normal(0,1)) for i in I]
d=pd.DataFrame(rows); a=nac.ancova(d)
s=(d.sex=='M').astype(float).values;x=d.current.values;y=d.dv.values;o=np.ones_like(x)
rss=lambda X:np.sum((y-X@np.linalg.lstsq(X,y,rcond=None)[0])**2)
r0,r1,r2=rss(np.c_[o,x]),rss(np.c_[o,x,s]),rss(np.c_[o,x,s,s*x]);n=len(y)
print('slopes',a['Fa'],(r1-r2)/(r2/(n-4)),'elev',a['Fb'],(r0-r1)/(r1/(n-3)))
# false-positive rate of the ANCOVA under no sex difference (neurons as clusters)
def fast(sd=80):
    g=rng.normal(200,sd,27); y=(g[:,None]*I+rng.normal(0,1,(27,14))).ravel(); x=np.tile(I,27); s=np.repeat(np.arange(27)<11,14).astype(float);o=np.ones_like(x)
    r=lambda X:np.sum((y-X@np.linalg.lstsq(X,y,rcond=None)[0])**2)
    r0,r1,r2=r(np.c_[o,x]),r(np.c_[o,x,s]),r(np.c_[o,x,s,s*x]);n=len(y)
    return stats.f.sf((r1-r2)/(r2/(n-4)),1,n-4)<.05, stats.f.sf((r0-r1)/(r1/(n-3)),1,n-3)<.05
print('null rejection rate slopes, elevations',np.mean([fast() for _ in range(2000)],axis=0))
# MW exact vs approx at n 27/35 for printed U
for U in (364,369.5,397,400,421,426,444.5,448,448.5,458.5,464):
    mu=27*35/2; sd=np.sqrt(27*35*63/12); print(U,'approx p',round(2*stats.norm.sf((mu-U-.5)/sd),4),end='; ')
dif=[]
for _ in range(200):
    m,f=rng.normal(0,1,27),rng.normal(.5,1,35); dif.append(abs(stats.mannwhitneyu(m,f,method='exact').pvalue-nac.compare(m,f,'U')[1]))
print('\nmax exact-approx',max(dif))
m,f=rng.normal(0,1,27),rng.normal(.5,1,35)
print('t',nac.compare(m,f,'t'),'diff',nac.difference(m,f)); 
print('sag SEM half-tie: printed 448.5')
# mEPSC by animal, by row name vs owner
import json,re
nb=json.load(open('reproduce_willett_2016.ipynb'))
t=''.join(''.join(o.get('text',[])) for o in nb['cells'][5]['outputs'])
R=[l.split() for l in t.splitlines() if re.match(r'\s*\d+ 14[nd]',l)]
q=pd.DataFrame([(int(r[0]),r[1],r[5],float(r[8]) ) for r in R if r[8]!='NaN'],columns='row cell owner freq'.split())
q['sex']=np.where(q.row<=30,'M','F'); print(len(q),q.sex.value_counts().to_dict())
for k in('cell','owner'):
    g=q.assign(an=q[k].str[:5]).groupby(['sex','an']).freq.mean().reset_index(); M,F=[g[g.sex==z].freq.values for z in 'MF']
    print(k,len(M),len(F),'p',stats.ttest_ind(M,F).pvalue, g[g.sex=='M'].an.tolist())
print('own row p',stats.ttest_ind(q[q.sex=='M'].freq,q[q.sex=='F'].freq))
print('animals changed:',(q.cell.str[:5]!=q.owner.str[:5]).sum())
E
timeout 100 $TMPDIR/v/bin/python $TMPDIR/syn.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c15.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c56.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c60.png"
}
```

```
slopes 0.345559067433924 0.34555906743378234 elev 1.5004794846911977 1.5004794846911977
null rejection rate slopes, elevations [0.2725 0.5375]
364 approx p 0.1252; 369.5 approx p 0.1456; 397 approx p 0.287; 400 approx p 0.3067; 421 approx p 0.469; 426 approx p 0.5137; 444.5 approx p 0.6962; 448 approx p 0.7333; 448.5 approx p 0.7387; 458.5 approx p 0.848; 464 approx p 0.9096; 
max exact-approx 0.002763968686462781
t (np.float64(-1.1839923505107106), np.float64(0.24108550416697436)) diff (np.float64(-0.2639311394832382), np.float64(-0.7098300367542705), np.float64(0.181967757787794))
sag SEM half-tie: printed 448.5
36 {'F': 21, 'M': 15}
cell 7 10 p 0.41121280513507225 ['14d03', '14d04', '14d14', '14d17', '14d20', '14d22', '14d30']
owner 7 11 p 0.4289451571100721 ['14d03', '14d04', '14d14', '14d17', '14d20', '14d22', '14d30']
own row p TtestResult(statistic=np.float64(0.7667034764534092), pvalue=np.float64(0.44854898581591673), df=np.float64(34.0))
animals changed: 34
```

Result: no output.

Result: no output.

Result: no output.

**Agent**

## A. Outcomes

The claims file has 24 claims. My count is 21 reproduced, 2 partially reproduced and 1 blocked. No attempt record was supplied, so I could not compare counts with it.

| Claim | Outcome | Reason |
|---|---|---|
| overall-no-sex-difference | reproduced | Cell 64: 0 of 19 tests give p < 0.05; the smallest is 0.062 (resting potential). See B3 for how fragile this is. |
| fig2b-ap-threshold | reproduced | U = 400, p = 0.307. Both means are within the SEM. |
| fig2c-ahp-peak | reproduced | t = -1.683, p = 0.098. Both means are within the SEM. |
| fig2d-delay-to-first-spike | reproduced | t = -0.444, p = 0.659, with n = 25 and 27 as printed. Both means are within the SEM. |
| fig2e-ap-half-width | reproduced | U = 444.5, p = 0.696. Both means are within the SEM. |
| fig2f-ap-amplitude | reproduced | U = 421, p = 0.469. Both means are within the SEM. |
| fig2g-ahp-time-to-peak | reproduced | U = 458.5, p = 0.848. Both means are within the SEM. |
| table1-rheobase | reproduced | t = -1.409, p = 0.164. Both means are within the SEM. The printed t of 0.03 is inconsistent with its own row, as the claims file says. |
| fig3b-fi-slope | reproduced | U = 369.5, p = 0.146. Both means are within the SEM. The recorded slopes are used, as the criterion says; see B4. |
| table1-resting-potential | reproduced | t = 1.90, p = 0.062. Both means are within the SEM. This is the most fragile property (B3). |
| table1-input-resistance | reproduced | U = 397, p = 0.287. Both means are within the SEM. |
| fig4b-time-constant | reproduced | t = 1.177, p = 0.244. Both means are within the SEM. |
| table1-capacitance | reproduced | t = -1.734, p = 0.088. Both means are within the SEM. The printed t of 1.17 is not a value to match. |
| table1-sag-index | reproduced | U = 448, p = 0.733 (printed 448.5, 0.74). Both means are within the SEM. The filed index does not follow the paper's definition (B5). |
| fig4c-ancova-rectification | partially_reproduced | Cell 56: slopes F(1,372) = 4.20, p = 0.041; elevations F(1,373) = 27.98, p = 2.1e-7. The direction is as stated at 14 of 14 steps. Neither F is within 11.61 ± 1.16, and only 27 of 62 neurons have step tables. |
| fig4d-rectified-range-resistance | reproduced | U = 364, p = 0.125. Both means are within the SEM. |
| fig4e-inward-rectification | reproduced | U = 426, p = 0.514. Both means are within the SEM. |
| fig4f-percent-inward-rectification | reproduced | U = 464, p = 0.910. Both means are within the SEM. |
| fig4c-driven-by-male-minority | reproduced | Cell 58: the Figure 4D to 4F tests give p = 0.125, 0.514 and 0.910. All three readings pick the same 3 of 27 males. Without them, slopes give p = 0.58 and elevations p = 0.206. This rests on the claims file's assumed cut and on 27 neurons (B1). |
| fig5b-mepsc-frequency | reproduced | t = 0.767, p = 0.449. Both means are within the SEM. |
| fig5c-mepsc-amplitude | reproduced | t = -0.208, p = 0.837. Both means are within the SEM. |
| fig5d-mepsc-decay | reproduced | t = 0.072, p = 0.943. Both means are within the SEM. |
| no-bimodal-distribution | blocked (methods_underspecified) | The paper gives no test, decision rule or pooling choice, and the criterion supplies none. Cell 60 shows both readings. The dip test gives p < 0.05 in 2 of 38 by-sex tests (female half-width 0.016, female mEPSC decay 0.0497) and 0 of 19 pooled. |
| table1-no-spontaneous-firing | partially_reproduced | Cell 62: 0 spikes in 81 sweeps at 0 nA (48.6 s), but for only 27 of the 62 neurons the criterion names. The other 35 have only a rheobase, which is indirect evidence (B2). The criterion defines no partial outcome, so this is my judgement. |

**Archive check for the blocked claim.** Dryad's API lists one published version (220993) with three files: `Data.xlsx`, `README.docx` and `README.md`. The SHA-256 of `Data.xlsx` equals the one in the notebook. There are no traces. The block comes from the missing decision rule, not missing data. The 19 distributions can be described, and the notebook does that, but the claim cannot be decided.

## B. Problems

1. **[does not affect a conclusion]** Cells 57 and 58, reference analysis.
   - Cell 57 says the reference shows "that dropping any three males is not enough". Under the adopted reading (slopes), the output contradicts this: 84 of 165 sets of three males give p ≥ 0.05. The full-sample slope p is only 0.041, so losing significance there says little about these three males.
   - The specific evidence is in elevations. Only 9 of 165 sets reach p ≥ 0.05, and each contains at least two of the three high males.
   - The criterion is still met, but the text should be corrected and the conclusion should rest on elevations.

2. **[affects a conclusion]** Cell 62, table1-no-spontaneous-firing.
   - The direct evidence covers 16 of 35 females and 11 of 27 males.
   - Rheobase is a mean over series (cell 3), so a positive mean does not strictly exclude a spike at 0 nA in one series.
   - Calling this fully reproduced for all 62 neurons would overstate it.

3. **[does not affect a conclusion]** Cells 20, 34, 40 and 64, fragility of the absence claims.
   - Dropping one neuron brings p below 0.05 for resting potential (0.009), AHP peak (0.046) and capacitance (0.0497).
   - With one mean per animal, resting potential gives p = 0.017.
   - The criterion uses the neuron as the unit, so outcomes stand. This should be stated beside the overall claim.

4. **[does not affect a conclusion]** Cells 6 and 32, FI slope variant.
   - `own_row` corrects the firing rates but keeps the original start and end rows, although the correction can move the first current that evokes a spike.
   - In sheet 14d29033, series 3, the rate at 0.020 nA becomes 0 and the first spike moves to 0.025 nA. The recomputed 750 Hz/nA equals (15 - 0)/0.02, so it appears to start from a step with no spike.
   - The notebook never checks whether the filed slopes follow the paper's range rule. In that same series the filed 500 Hz/nA matches the 0.02 to 0.03 nA span, while the filed rate first repeats at 0.035 and 0.040 nA.
   - Slopes typed in as numbers are silently kept (`fillna`) and not counted.

5. **[does not affect a conclusion]** Cells 7 and 42, sag index.
   - The filed index divides by the steady-state potential, not by the deflection the paper defines. The paper's definition gives values about 3.4 times larger (median).
   - The notebook shows this and runs the variant on 27 neurons (p = 0.824). It cannot be tested for the other 35.

6. **[does not affect a conclusion]** Cells 5, 50, 52, 54 and 64, mEPSC per-animal variants.
   - Cell 5 shows the post-TTX/PTX columns are on the wrong rows. The "<20%" flag, which every mEPSC row passes, follows the shifted values (50 of 51) and not the named neuron (25 of 41). The mEPSC values are therefore probably shifted too.
   - The per-animal variants still group by the row's own date. Regrouping the frequencies in cell 5's table by matched neuron changes the animal for 34 of 36 values, and gives 7 male and 11 female animals with p = 0.43 (notebook: 7 and 10, p = 0.41).
   - No match crosses sex, so the main mEPSC tests are unaffected. The caveat is missing from those cells.

7. **[does not affect a conclusion]** Cell 56 and `ancova`, repeated measures.
   - All steps of a neuron are treated as independent. The criterion prescribes this, but the notebook does not warn about it.
   - In my synthetic data with no sex difference (11 and 16 neurons, 14 steps, between-neuron SD 80 MΩ), slopes gave p < 0.05 in 27% of runs and elevations in 54%.
   - The notebook's one-slope-per-neuron variant finds no difference (p = 0.137 and 0.444).

8. **[does not affect a conclusion]** Cell 12, mismatch filter. The threshold for U is 0.6, so the sag index mismatch (448 against the printed 448.5) is not listed. The heading implies the list is complete.

9. **[does not affect a conclusion]** Cell 12, Table 2. Most Table 1 statistics match the print, but the mEPSC ones do not (t = 0.77, 0.21 and 0.07 against 0.73, 0.10 and 0.24). The deposited mEPSC values therefore differ slightly from those analysed in the paper. The notebook prints this without saying so.

10. **[does not affect a conclusion]** Cell 11, temperature. 22 of 62 recordings (14 male, 8 female) fall outside 26 to 28 °C, while the paper says 27 ± 1 °C with no sex difference. The notebook does not test the sex difference.

11. **[does not affect a conclusion]** Cell 0, files. The notebook never mentions the two README files, so it is unclear whether column definitions or row notes in them were consulted.

**Checks that passed**
- The values in `PAPER` agree with the claims file for all 19 properties, and every quote in the claims file is in the paper text.
- `ancova` equals a hand-coded nested-model F.
- `compare` differs from the exact Mann-Whitney p by less than 0.003 in 200 synthetic draws at n = 27 and 35.
- The choice of test, two-tailed threshold, neuron as unit and exclusion of sheet 14d03017 (no summary row, no hyperpolarizing data) follow the criteria.
- There is no train/test split, so leakage does not apply. No chance level is stated.
- I found no misreading of the paper in the claims file. Its readings of Figure 4C and of the "minority" are assumptions, and it labels them so.

## C. What I could not check

- **Workbook parsing.** I did not have the workbook, so I could not confirm `COLUMNS`, `load_cells` or `load_tabs` directly. Agreement with the printed means, n and most statistics is strong indirect support. A print of the header row beside `COLUMNS`, with two raw rows, would settle it.
- **The paper's F of 11.6143.** It needs step tables for all 62 neurons, which the archive lacks. No added output would fix this.
- **FI slope range rule.** A table per neuron and series with the filed start and end currents, the first spiking current, the first repeated rate, and whether the slope is a formula or a typed number would let me check it.
- **Spontaneous firing in the 35 neurons without sheets.** No added output would settle this. The per-series rheobases are not in the archive.
- **ANCOVA sensitivity to single neurons.** Leave-one-neuron-out p values for both readings would show how much the slope p of 0.041 depends on one cell.
- **mEPSC ownership.** The per-neuron sheets might hold mEPSC values. Printing any that exist beside the summary rows would confirm or rule out the shift in B6.
- **README contents and the paper's figures.** I did not download the READMEs, and no figures were supplied. Printing the README text in the notebook would cover the first.

## End of run

19 turns, 2 minutes, $1.25 at API prices, result: success.
