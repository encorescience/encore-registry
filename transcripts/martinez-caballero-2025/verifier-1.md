# martinez-caballero-2025 · verifier-1 · run 52115174958

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -not -path './.claude/*' | head -100; ls docs docs/archives; wc -c $(find . -name '*.ipynb' -o -name '*.py' -o -name '*claims*' | grep -v '^./.claude')
```

```
./.bashrc
./.idea
./bunfig.toml
./.bash_profile
./package.json
./.yarnrc.yml
./.npmrc
./.env.test
./.env.production
./paper/10.1007-s00213-025-06927-3.txt
./paper/10.1007-s00213-025-06927-3.supp-213_2025_6927_MOESM1_ESM.docx
./.env.test.local
./.github
./.vscode
./.env.production.local
./package-lock.json
./.gitmodules
./.env.development.local
./.profile
./scripts
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cat martinez-caballero-2025.yaml visd.py
```

```
<persisted-output>
Output too large (50.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/d43b470a-9887-4ac3-8162-f3a2e924a345/tool-results/bl7m0owuy.txt

Preview (first 2KB):
# Claims for Martinez-Caballero, Calpe-Lopez, Garcia-Pardo, Arenas, Manzanedo & Aguilar (2025),
# Psychopharmacology, doi:10.1007/s00213-025-06927-3, "Voluntary wheel running prevented the
# short-term behavioural effects of vicarious intermittent social defeat in female mice", tested on
# ZENODO:23645920.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The open access full text from Europe PMC (PMC13506583, JATS flattened, in
# paper/10.1007-s00213-025-06927-3.txt), with main text, Methods, legends and the supplement
# (213_2025_6927_MOESM1_ESM.docx). Tables S1 and S2 are images in the text, and were read from the
# worksheets and pictures embedded in the .docx. Figure S1 was seen there.
# Not available to this reader. (1) The body of Table 1 (two-way ANOVAs of the other elevated plus
# maze measures), of which the text holds only the caption. The article's XML at Europe PMC holds the
# table as an image only, and the publisher's page and image files could not be fetched. (2) The images of Figures 1 to 3, as no PDF was supplied. So no group mean is
# given as an expected value, and claims that rest on Table 1 say so.
#
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I -c "
import json
nb=json.load(open('reproduce_martinez_caballero_2025.ipynb'))
for i,c in enumerate(nb['cells']):
    print('=====',i,c['cell_type']);print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback','')
        print('--- OUT',o['output_type'],[k for k in o.get('data',{})]);print(''.join(t))
" > $TMPDIR/nb.txt; wc $TMPDIR/nb.txt; head -c 28000 $TMPDIR/nb.txt
```

```
1327  7632 68384 /tmp/claude-1001/nb.txt
===== 0 markdown
# Reproducing Martinez-Caballero et al. (2025) from Zenodo record 23645920

**Paper.** Martinez-Caballero MA, Calpe-Lopez C, Garcia-Pardo MP, Arenas MC, Manzanedo C, Aguilar MA (2025). Voluntary wheel running prevented the short-term behavioural effects of vicarious intermittent social defeat in female mice. *Psychopharmacology*. [doi:10.1007/s00213-025-06927-3](https://doi.org/10.1007/s00213-025-06927-3). The claims file was written from the open access full text (PMC13506583) and its supplement.

**Dataset.** [ZENODO:23645920](https://zenodo.org/records/23645920), DOI 10.5281/zenodo.23645920, version 23645920. The paper cites no version, and this record is the only version of the deposit. Files read, with the MD5 the record gives: `data.csv` 8463b5e7ca0c88d4d41736ad70d641e0 and `readme.odt` a855d39235be54e66a492ca5de7b25e6. The helper checks both.

**Methods.** M1 to M4 are the shared methods in the header of the claims file: outliers (M1), two-way ANOVA (M2), Bonferroni post-hoc tests (M3), and Welch's ANOVA with Games-Howell tests (M4). No outside data are used and no random numbers are drawn.

| Claim | Status |
|---|---|
| fig2a-visd-reduces-open-arm-time | tested |
| fig2a-exercise-stress-not-different | tested |
| table1-closed-and-total-entries-increase | tested |
| epm-closed-arm-latency-welch | tested |
| fig2b-visd-shortens-dip-latency | tested |
| fig2b-exercise-prevents-dip-latency-effect | tested |
| fig2c-fewer-dips-exercise-stress | tested |
| dip-frequency-anova-no-effect | tested |
[... 420 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*.txt; head -c 29000 paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 26000 martinez-caballero-2025.yaml
```

```
# Claims for Martinez-Caballero, Calpe-Lopez, Garcia-Pardo, Arenas, Manzanedo & Aguilar (2025),
# Psychopharmacology, doi:10.1007/s00213-025-06927-3, "Voluntary wheel running prevented the
# short-term behavioural effects of vicarious intermittent social defeat in female mice", tested on
# ZENODO:23645920.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read. The open access full text from Europe PMC (PMC13506583, JATS flattened, in
# paper/10.1007-s00213-025-06927-3.txt), with main text, Methods, legends and the supplement
# (213_2025_6927_MOESM1_ESM.docx). Tables S1 and S2 are images in the text, and were read from the
# worksheets and pictures embedded in the .docx. Figure S1 was seen there.
# Not available to this reader. (1) The body of Table 1 (two-way ANOVAs of the other elevated plus
# maze measures), of which the text holds only the caption. The article's XML at Europe PMC holds the
# table as an image only, and the publisher's page and image files could not be fetched. (2) The images of Figures 1 to 3, as no PDF was supplied. So no group mean is
# given as an expected value, and claims that rest on Table 1 say so.
#
# Code read. None, as the paper links none. It says "Data will be made available on request" and does
# not name the Zenodo record.
#
# The dataset, by its archive title and description only. "Effects of voluntary wheel running on the
[... 373 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +26001 martinez-caballero-2025.yaml
```

```
e
  statement: Stressed mice that exercised have a lower discrimination index than mice exposed only to
    VISD, which the paper reads as exercise preventing the effect of stress.
  source: Results, Short-term effects of exercise and vicarious defeat, paragraph 4; Figure 2f
  quote: the group exposed to exercise plus vicarious defeat demonstrated a lower discrimination index
    than the group exposed only to vicarious defeat (VWR + VISD vs. Control + VISD groups, p < 0.05),
    suggesting that exercise prevent the effects of stress
  statistics:
  - about: VWR + VISD against Control + VISD
    test: Bonferroni post-hoc
    p: 0.05
    p_relation: "<"
    corrected: Bonferroni
  criterion: Same measure, outliers and ANOVA as fig2f-visd-or-running-alone-raise-di, post-hoc by M3.
    Reproduced when VWR + VISD is below Control + VISD with p < 0.05. Not reproduced otherwise.
- id: fig2f-exercise-stress-di-like-control
  statement: In the object recognition test, mice exposed to both wheel running and VISD have
    discrimination index values like those of the non-stressed control group.
  source: Discussion, Short-term behavioural effects of exercise and vicarious defeat, paragraph 5;
    Figure 2f
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cat visd.py
```

```
"""Load ZENODO:23645920 and run the tests of Martinez-Caballero et al. (2025).

The labels M1 to M4 are the shared methods in the header of
claims/martinez-caballero-2025.yaml, which cites the paper for each.

Sources of the choices made here:
- Group and variable names: readme.odt of the record.
- Two-way ANOVA with Exercise and Stress between subjects, three-way with Days within, Bonferroni,
  Welch's ANOVA and Games-Howell tests: the paper's Methods, "Statistical analysis" (M2 to M4).
- Type III sums of squares: the default of SPSS, which the paper used (M2). Type II is a variant.
- Outliers, |z| at or above 2 to the two decimals Table S1 prints: Methods, "Statistical analysis",
  and the supplement's Table S1 (M1). The sample standard deviation (n - 1) is the SPSS default; the
  paper does not name it.
"""
import hashlib
import io
import itertools

import fsspec
import numpy as np
[... 271 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +27900 $TMPDIR/nb.txt | head -c 21000
```

```
TAL E).
===== 23 code
for y in ("ECA", "TOTALE"):
    print("=====", y)
    show(y, [A, C])
# Blank totals can be restored where the other columns allow it from the other columns: EOA = PEOA * ECA / (100 - PEOA)
eoa = d.EOA.fillna(d.TOTALE - d.ECA).fillna(d.PEOA * d.ECA / (100 - d.PEOA))
full = d.assign(TOTALE=d.TOTALE.fillna(eoa + d.ECA))
new = d.TOTALE.isna() & full.TOTALE.notna()
print("\nVariant, TOTALE with blanks restored from PEOA and ECA:", full[new][["group", "ECA", "PEOA", "TOTALE"]].round(2).to_dict("records"))
print(visd.anova(full, "TOTALE").round(4).to_string())
print(visd.posthoc(full, "TOTALE").loc[[A, C]].round(4).to_string())
readings("table1-closed-and-total-entries-increase")
--- OUT stream []
===== ECA
              count    mean    std    sem
group                                    
Control+Expl     12   8.500  3.529  1.019
VWR+Expl         11  11.818  2.136  0.644
Control+VISD     11  11.909  2.663  0.803
[... 481 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +48900 $TMPDIR/nb.txt
```

```
.844
missing: 1 of 51 mice

Welch F(3,23.89) = 4.872, p = 0.008768;  Levene p (mean, median): [0.0371, 0.0916]

--- OUT stream []
                                diff       df       p
pair                                                 
VWR+Expl - Control+Expl      17.9055  16.5817  0.4408
Control+VISD - Control+Expl -25.4417  15.7833  0.3035
VWR+VISD - Control+Expl      24.3719  24.8122  0.0610
Control+VISD - VWR+Expl     -43.3471  20.2943  0.0613
VWR+VISD - VWR+Expl           6.4664  18.8786  0.9493
VWR+VISD - Control+VISD      49.8135  17.3127  0.0139

Outcome under each reading: {'main': 'reproduced', 'M3b': 'reproduced', 'TypeII': 'reproduced', 'M1d': 'reproduced', 'M1d_all': 'reproduced'}

===== 48 markdown
### grooming-latency-no-effect

[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
curl -sS https://zenodo.org/api/records/23645920 | head -c 9000; python3 -c "import numpy,pandas,scipy;print('ok')"; python3 -I - <<'E'
import zipfile,re,glob
z=zipfile.ZipFile(glob.glob('paper/*.docx')[0]);print(z.namelist())
print(re.sub('<[^>]+>','',re.sub('</w:p>','\n',z.read('word/document.xml').decode()))[-9000:])
E
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import zipfile,re,glob,io
z=zipfile.ZipFile(glob.glob('paper/*.docx')[0])
for n in z.namelist():
    if n.endswith('.xlsx'):
        x=zipfile.ZipFile(io.BytesIO(z.read(n)))
        ss=[re.sub('<[^>]+>','',s) for s in re.findall('<si>.*?</si>',x.read('xl/sharedStrings.xml').decode(),re.S)]
        for m in x.namelist():
            if 'worksheets/sheet' in m and m.endswith('.xml'):
                print('##',n,m)
                for row in re.findall('<row.*?</row>',x.read(m).decode(),re.S):
                    out=[]
                    for a,b in re.findall(r'<c ([^>]*[^/])>(.*?)</c>',row,re.S):
                        v=re.search('<v>(.*?)</v>',b)
                        if v: out.append(ss[int(v[1])] if 't="s"' in a else v[1])
                    if out: print(out)
E
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy pandas scipy statsmodels fsspec 2>&1 | tail -3
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd,visd
from scipy import stats
import statsmodels.formula.api as smf, statsmodels.api as sm
from statsmodels.stats.oneway import anova_oneway
rng=np.random.default_rng(1)
G=visd.GROUPS; rows=[]
for k,n in zip(G,(12,11,12,16)):
    for i in range(n): rows.append((G[k],"VWR" if k in(2,4) else "Control","VISD" if k>2 else "Expl",rng.normal(k*.6,1+k*.5),rng.normal(300,50),rng.normal(330+10*k,60)))
d=pd.DataFrame(rows,columns="group exercise stress Y PREC POSTC".split()); d.loc[3,"Y"]=np.nan
f=smf.ols("Y~C(exercise,Sum)*C(stress,Sum)",d).fit()
print(sm.stats.anova_lm(f,typ=3));print(visd.anova(d,"Y"));print(sm.stats.anova_lm(f,typ=2));print(visd.anova(d,"Y",2))
gs=[d[d.group==g].Y.dropna() for g in G.values()]
r=anova_oneway(gs,use_var="unequal");print(r.statistic,r.pvalue,visd.welch(d,"Y"))
try: print(stats.tukey_hsd(*gs,equal_var=False).pvalue.round(5))
except TypeError as e: print(e)
print(visd.games_howell(d,"Y"))
print(visd.posthoc(d,"Y"))
t,s=visd.cpp(d);print(t);print(s)
l=pd.concat([d.assign(v=d.PREC,day=-1,m=range(len(d))),d.assign(v=d.POSTC,day=1,m=range(len(d)))])
l["e"]=np.where(l.exercise=="VWR",1,-1);l["s"]=np.where(l.stress=="VISD",1,-1)
m=smf.ols("v~C(m)+day+day:e+day:s+day:e:s",l).fit();print((m.tvalues**2)[["day","day:e","day:s","day:e:s"]],m.df_resid)
# recompute p from printed summaries
for n,F,df in (("PTOA",3.911,45),("CPP44",6.562,44)): print(n,stats.f.sf(F,1,df))
for n,t,df in (("PTOA VV-CE",1.7113,45),("FGR VV-CE",1.3475,44),("DI VV-CE",.2352,44)): print(n,2*stats.t.sf(t,df))
for g,mn,se,n in (("CE",20.571,6.17,11),("VE",41.589,9.469,11),("CV",47.473,5.991,12),("VV",22.864,6.185,14)): print("DI>0",g,mn/se,2*stats.t.sf(mn/se,n-1))
E
$TMPDIR/v/bin/python $TMPDIR/t.py "$PWD"
curl -sS https://zenodo.org/api/records/23645920/versions | python3 -c "import json,sys;h=json.load(sys.stdin)['hits']['hits'];print([(x['id'],[f['key'] for f in x['files']]) for x in h])"
```

**Agent calls Bash**

```bash
python3 -I -c "
import re
t=open('paper/10.1007-s00213-025-06927-3.txt').read()
i=t.find('Thus, sex differences can be observed in the protective');j=t.find('## References',i)
print(t[i:j if j>0 else i+22000][:22000])"
```

Result: the fetched text is not kept.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/x; python3 -I - $TMPDIR/x <<'E'
import zipfile,re,glob,io,sys
z=zipfile.ZipFile(glob.glob('paper/*.docx')[0])
for n in z.namelist():
    if 'media' in n: open(sys.argv[1]+'/'+n.split('/')[-1],'wb').write(z.read(n))
    if n.endswith('.xlsx'):
        x=zipfile.ZipFile(io.BytesIO(z.read(n)))
        ss=[re.sub('<[^>]+>','',s) for s in re.findall('<si>.*?</si>',x.read('xl/sharedStrings.xml').decode(),re.S)]
        print('##',n,x.namelist())
        s=x.read('xl/worksheets/sheet1.xml').decode()
        for a,b in re.findall(r'<c ((?:[^>/]|/(?!>))*)>(.*?)</c>',s,re.S):
            v=re.search('<v>(.*?)</v>',b)
            if v: print(re.search('r="(\w+)"',a)[1],ss[int(v[1])] if 't="s"' in a else v[1],end=' | ')
        print()
E
ls -la $TMPDIR/x; echo $TMPDIR
```

Result: not kept, because it reads the paper's text.

**Agent**

Checks so far: the helper's statistics match statsmodels and scipy on synthetic data. I'm now confirming Tables S1 and S2 against the supplement.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import zipfile,re,glob,io
z=zipfile.ZipFile(glob.glob('paper/*.docx')[0])
for n in z.namelist():
    if n.endswith('.xlsx'):
        x=zipfile.ZipFile(io.BytesIO(z.read(n)))
        ss=[re.sub('<[^>]+>','',s) for s in re.findall(r'<si>.*?</si>',x.read('xl/sharedStrings.xml').decode(),re.S)]
        s=x.read('xl/worksheets/sheet1.xml').decode()
        print('##',n)
        for m in re.finditer(r'<c r="([A-Z]+\d+)"([^>]*?)(/>|>(.*?)</c>)',s,re.S):
            v=re.search(r'<v>(.*?)</v>',m[4] or '')
            if v: print(m[1],ss[int(v[1])] if 't="s"' in m[2] else v[1],end=' | ')
        print()
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/x/image2.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
python3 -I - $TMPDIR/x/image1.emf $TMPDIR/x/image3.emf <<'E'
import sys,struct
for f in sys.argv[1:]:
    b=open(f,'rb').read();p=0;o=[]
    while p<len(b):
        t,s=struct.unpack_from('<II',b,p)
        if t==84:
            x,y,n,off=struct.unpack_from('<iiII',b,p+36)
            tx=b[p+off:p+off+2*n].decode('utf-16le','replace')
            if tx.strip(): o.append((y,x,tx))
        if s<8: break
        p+=s
    print('##',f,len(o))
    rows={}
    for y,x,t in o: rows.setdefault(y,[]).append((x,t))
    for y in sorted(rows): print(y,' | '.join(f'{x}:{t}' for x,t in sorted(rows[y])))
E
```

```
## /tmp/claude-1001/x/image1.emf 77
168 1107:% | 1240: T | 1373:O | 1493:A | 1773:L | 1867:a | 1933:t | 1973:e | 2040:nc | 2187:y di | 2427:ps | 2827:F | 2920:r | 2973:e | 3040:que | 3267:nc | 3413:y G | 3653:r | 4360:D | 4480:i | 4520:s | 4587:c | 4653:r | 4707:i | 4747:m | 4867: I | 4960:nde | 5187:x | 6107:IS | 6253:I
382 40:C | 147:ont | 347:r | 400:ol | 520:+ | 613:E | 707:xpl | 2040:2,09 | 3093:- | 3147:2,23 | 4653:- | 4707:2,34
595 40:C | 147:ont | 347:r | 400:ol | 520:+ | 613:V | 733:I | 787:S | 880:D | 1200:- | 1253:2,41 | 6267:- | 6320:2,29
808 40:V | 160:W | 307:R | 413:+ | 507:E | 600:xpl | 3093:- | 3147:2,38 | 6267:- | 6320:2,83
1022 40:WV | 307:R | 413:+ | 507:V | 627:I | 680:S | 773:D | 3120:2,91 | 4427:- | 4480:2 a | 4667:nd - | 4920:2,01
## /tmp/claude-1001/x/image3.emf 116
168 1640:TI | 1787:M | 1933:E | 2893:FR | 3093:E | 3187:Q | 3307:U | 3427:E | 3520:N | 3640:C | 3747:Y | 4440:LA | 4653:TEN | 4960:C | 5067:Y
382 40:C | 147:ont | 347:r | 400:ol | 520:+ | 613:E | 707:xpl | 1160:t | 1200:( | 1253:10) | 1467:= | 1560:- | 1613:2,707; | 2013: p< | 2227:0.05 | 2707:t | 2747:( | 2800:10) | 3013:= | 3107:- | 3160:2,547; | 3560: p< | 3773:0.05 | 4747:ns
595 40:V | 160:W | 307:R | 413:+ | 507:E | 600:xpl | 1160:t | 1200:( | 1253:10) | 1467:= | 1560:- | 1613:2,824; | 2013: p< | 2227:0.05 | 2707:t | 2747:( | 2800:10) | 3013:= | 3107:- | 3160:3,252; | 3560: p< | 3773:0.01 | 4747:ns
808 40:C | 147:ont | 347:r | 400:ol | 520:+ | 613:V | 733:I | 787:S | 880:D | 1187:t | 1227:( | 1280:9) | 1413:= | 1507:4,823; | 1907: p< | 2120:0.001 | 2773:t | 2813:( | 2867:9) | 3000:= | 3093:4,174; | 3493: p< | 3707:0.01 | 4213:t | 4253:( | 4307:9) | 4440:= | 4533:2,563; | 4933: p< | 5147:0.05
1022 40:WV | 307:R | 413:+ | 507:V | 627:I | 680:S | 773:D | 1160:t | 1200:( | 1253:13) | 1467:= | 1560:- | 1613:3,252; | 2013: p< | 2227:0.01 | 2667:t | 2707:( | 2760:13) | 2973:= | 3067:- | 3120:5,090; | 3520: p< | 3733:0.001 | 4747:ns
```

**Agent**

**A. Outcomes** (23 claims in the claims file: 21 tested, 2 blocked)

"Main reading" means values as deposited (M1c), post-hoc comparisons within a level of the other factor (M3a), and Type III sums of squares.

| Claim | My outcome | Reason |
|---|---|---|
| fig2a-visd-reduces-open-arm-time | partially_reproduced | Control+VISD is below Control+Expl by 15.2 points, p = 0.013. The interaction F(1,45) = 3.911 equals the paper's, but its p is 0.054, not < 0.05. The criterion prescribes "partial" here. Not reproduced under M3b (p = 0.078). |
| fig2a-exercise-stress-not-different | reproduced | Against Control+VISD: +5.9, p = 0.28. Against Control+Expl: −9.2, six-pair p = 0.56. The second is about 0.094 uncorrected (my calculation), so the correction does not decide it. |
| table1-closed-and-total-entries-increase | reproduced | All four tests are significant in the stated direction under reading (a), p = 0.004 to 0.010, and under reading (b), p = 0.006 to 0.035. |
| epm-closed-arm-latency-welch | reproduced | Welch F(3,21.9) = 3.170, p = 0.045. The smallest Games-Howell p is 0.088. Fragile: it fails if the data are screened again. |
| fig2b-visd-shortens-dip-latency | reproduced | Interaction F(1,46) = 6.437, p = 0.015, with main effects p > 0.35. The pair differs by −18.8 s, p = 0.022. Rests on M3a (partial under M3b). |
| fig2b-exercise-prevents-dip-latency-effect | reproduced | +18.4 s, p = 0.014. Rests on M3a (p = 0.084 under M3b). |
| fig2c-fewer-dips-exercise-stress | reproduced | Welch F(3,19.1) = 9.979, p = 0.0004. The Games-Howell pairs have p = 0.0018 and 0.017, both lower in VWR+VISD. |
| dip-frequency-anova-no-effect | reproduced | Type III p = 0.27, 0.065 and 0.13. Rests on Type III: Exercise has p = 0.047 under Type II. |
| fig2d-grooming-frequency-main-effects | reproduced | Stress F = 20.645 (lower in VISD). Exercise F = 7.534, p = 0.009 (higher in VWR). |
| fig2d-visd-or-running-alone-reduce-grooming | reproduced | Interaction F = 36.218. The pairs differ by −11.9 (p < 0.001) and −3.7 (p = 0.033). Rests on M3a (partial under M3b, where the second pair has p = 0.20). |
| fig2d-exercise-prevents-grooming-reduction | reproduced | +9.9 bouts, p < 0.001 under both families. |
| fig2d-exercise-stress-grooming-like-non-stressed | reproduced | Against Control+Expl: −2.0, p_b = 1.0. Against VWR+Expl: +1.7, p = 0.29. |
| fig2e-exercise-increases-grooming-time | reproduced | Exercise F(1,46) = 13.612, p = 0.0006. Stress p = 0.31, interaction p = 0.089. |
| fig2e-exercise-stress-groom-longer | reproduced | Welch F(3,23.9) = 4.872, p = 0.009. The pair differs by +49.8 s, Games-Howell p = 0.014. |
| grooming-latency-no-effect | reproduced | ANOVA p = 0.41, 0.11 and 0.16. Welch p = 0.33. |
| fig2f-visd-or-running-alone-raise-di | reproduced | Interaction F(1,44) = 10.569, p = 0.002. The pairs have p = 0.011 and 0.048. Rests on M3a (not reproduced under M3b), and the running-only pair is marginal. |
| fig2f-exercise-prevents-di-increase | reproduced | −24.6, p = 0.013. Rests on M3a (p = 0.079 under M3b). |
| fig2f-exercise-stress-di-like-control | reproduced | Difference +2.3, p_b = 1.0. |
| tables2-new-object-explored-more | blocked (data_missing) | The table has only `DI`, with no times or frequencies per object. |
| tables2-latency-only-visd | blocked (data_missing) | There are no object latencies in the table. |
| figs1-social-interaction-no-effect | reproduced | F = 0.222, 2.127 and 0.710; p = 0.640, 0.152 and 0.404, identical to the paper. |
| fig3-cpp-days-effect | reproduced | Days F(1,43) = 7.846, p = 0.008, with Post-C above Pre-C. All other effects have p > 0.12. It also holds under reading (b). |
| fig3-cpp-only-running-group | reproduced | VWR+Expl F = 6.562, p = 0.014. The other groups have p = 0.74, 0.39 and 0.063. It depends on the pooled error term (see B3). |

**Blocked claims, archive check.** The Zenodo API lists one version with two files, `data.csv` (7,046 bytes) and `readme.odt` (7,087 bytes). Neither blocked criterion can be tested.

The only related evidence is the sign of `DI`. From the printed means and SEMs, I find mean `DI` above zero in all four groups (one-sample p about 0.008, 0.001, < 0.001 and 0.003). This is consistent with the time part of the first claim. It is not the paper's paired test, and it says nothing about frequency or latency.

**B. Problems**

I found no error that changes an outcome under the main reading.

1. **[affects a conclusion]** Cells 12–13, `posthoc`. The Bonferroni family is an assumption, and cell 12 supports it by agreement with the paper's own significance levels, which is circular as independent evidence.
   - It is still reasonable. The claims file calls it best supported from the paper's wording, and it matches 9 of 9 reported levels against 2 of 9 for six pairs.
   - Six outcomes change under M3b: fig2a-visd-reduces-open-arm-time, both fig2b claims, fig2d-visd-or-running-alone-reduce-grooming, fig2f-visd-or-running-alone-raise-di and fig2f-exercise-prevents-di-increase.
   - Those conclusions must state this, and also that these "Bonferroni" p-values are in effect uncorrected.
2. **[affects a conclusion]** Cell 34. dip-frequency-anova-no-effect holds only under Type III. That choice is well supported: it is the SPSS default, and only Type III gives the paper's FGR and ISI main effects (cell 6). The dependence should be stated.
3. **[affects a conclusion]** Cell 67. "Only VWR+Expl" is weak.
   - VWR+VISD gains 41 s, with pooled p = 0.063 but paired t p = 0.030. The paired variant would give partially_reproduced.
   - No Days interaction is significant (p ≥ 0.12), so the groups are not shown to differ in their change.
   - The criterion's outcome stands, but the conclusion should carry this caveat.
4. **[does not affect a conclusion]** Cells 9–10. The Table S1 match compares z-scores recomputed after removal with z-scores from before removal, so a failure to match proves little. The real evidence that outliers were already removed is the exact F and error df in cell 6, which is sufficient.
5. **[does not affect a conclusion]** Cell 9, `judge` and `cpp_table`. The column `M1d_all` is described as z over all mice, but the CPP claims are always screened within group. Its two CPP entries therefore repeat `M1d`.
6. **[does not affect a conclusion]** Cell 9. The `M1d` columns screen an already screened table a second time, which the paper does not describe. The notebook says so. Changes seen only there should count as fragility, not as an alternative reading of equal weight.
7. **[does not affect a conclusion]** Cell 23. Restoring one blank TOTALE (36 entries, VWR+Expl) makes the Stress main effect non-significant (p = 0.088). The claim still holds under reading (a), with p = 0.022 and 0.002. The blank may be an unreported outlier removal.
8. **[does not affect a conclusion]** Cells 69–70. There are 27 blank cells in the analysed measures, against 10 removals in Table S1.
   - For FGR, Table S1 removes a VWR+VISD mouse, but the blank is in Control+VISD and all 16 VWR+VISD values are present.
   - The paper's F values come from the deposited table, so this is a discrepancy in the paper or deposit, not in the analysis.
9. **[does not affect a conclusion]** Cell 6. The simple effect in the paper has 44 error df, and the notebook has 43. F is the same (6.562), and p is about 0.014 either way. The notebook reports this.

**Checks that passed**
- On synthetic unbalanced data, `anova` (Types II and III), the F and p of `welch`, `games_howell`, and the within-subject effects of `cpp` agreed with statsmodels or scipy.
- All numbers derive from the loaded table. The only typed-in values are the paper's, used for comparison.
- Group labels fit the paper's group sizes, and the VISD-only columns (`LACT1` and similar) are filled only in the two VISD groups.
- There is no train/test split, and the paper states no chance level.

**Claims file against the paper.** I found no misreading that changes a test. Tables S1 and S2 in the supplement match the claims file. The note that F(1,45) = 3.911 gives p = 0.054 is correct.

**C. What I could not check**

1. **Table 1 of the paper.** Its body is not in the supplied text, so I could not tell which reading the authors used or compare ECA and TOTALE F values. Both readings give the same outcome. A transcription of Table 1 beside cell 23 would settle it.
2. **Group means against Figures 2 and 3.** The images were not supplied. Values read from the figures, printed beside the notebook's means, would allow this.
3. **Group coding in the readme.** I did not download the files, and the notebook does not print the readme lines that define `GROUP`, `STRESS` and `WHEEL`. Printing them would confirm the mapping directly.
4. **Why cells are blank, and the CPP exclusion threshold.** The notebook finds no mention of blanks or outliers in the readme, and the paper gives no threshold. No notebook output could resolve this; it needs the authors' unscreened data.
5. **The original outlier z-scores.** The removed values are not in the deposit, so whether z was taken within group or over all mice cannot be tested.

## End of run

17 turns, 2 minutes, $1.03 at API prices, result: success.
