# liu-2024-object · verifier-1 · run 50723178926

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; find . -maxdepth 3 -type f | grep -v '^./paper' | head -50
```

```
total 260
drwxr-xr-x 6 runner runner    4096 Dec 21 04:03 .
drwxr-xr-x 8 runner runner    4096 Dec 21 04:03 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 03:40 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 03:40 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 21 04:03 .claude
-rw-r--r-- 1 runner runner       0 Dec 21 04:03 .env
-rw-r--r-- 1 runner runner       0 Dec 21 04:03 .env.development
-rw-r--r-- 1 runner runner       0 Dec 21 04:03 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 21 04:03 .env.local
-rw-r--r-- 1 runner runner       0 Dec 21 04:03 .env.production
-rw-r--r-- 1 runner runner       0 Dec 21 04:03 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 21 04:03 .env.test
-rw-r--r-- 1 runner runner       0 Dec 21 04:03 .env.test.local
drwx------ 2 runner runner    4096 Dec 21 04:03 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 03:40 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 03:40 .github
-rw-r--r-- 1 runner runner       0 Dec 21 04:03 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 03:40 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 03:40 .mcp.json
[... 54 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "liu-2024-object.yaml"
}
```

```
1	# Claims for Liu, Ayzenberg & Lourenco (2024), "Object geometry serves humans' intuitive physics
2	# of stability", Scientific Reports, doi:10.1038/s41598-024-51677-5, on OSF:q4yce.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
4	# protocol pilot-20 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record, open access, as served by Europe PMC (PMC10799025, JATS
7	# flattened to text), main text and Methods, and the Supplementary Information
8	# (41598_2024_51677_MOESM1_ESM.docx, from the publisher's site), whose text is appended to the
9	# same .txt file. No PDF was supplied; figures were not seen, only their legends.
10	#
11	# Code: the paper links no code repository. Its only code is the "supplemental scripts" for the
12	# centroid and critical-angle calculations, and the stimuli and data, all on OSF:q4yce (Data
13	# availability; SI Table 1). That project is the dataset, so its files were not opened by the
14	# reader; its scripts may settle details named as open below, and the author should read them.
15	# The archive record gives the title of the paper and the description "Published paper" with a
16	# link to it, so the project is meant to hold all experiments of the paper.
17	#
18	# The data the paper used. A psychophysical task: a tilted 3D object (Blender renders) on the
19	# edge of a table; on each trial the participant judged whether it would fall to the green mat
20	# (response 1) or onto the red table (response 0); responses and RTs were recorded.
[... 1038 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_liu_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain']))
        elif o.get('output_type')=='error': print('--ERR--',o['ename'],o['evalue'])
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1674 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	==================== 0 markdown
2	# Reproducing Liu, Ayzenberg & Lourenco (2024) from OSF:q4yce
3	
4	**Paper.** Liu Y, Ayzenberg V, Lourenco SF (2024). Object geometry serves humans' intuitive
5	physics of stability. *Scientific Reports* 14, 1701.
6	[doi:10.1038/s41598-024-51677-5](https://doi.org/10.1038/s41598-024-51677-5). The claims file
7	(`claims/liu-2024-object.yaml`) was written from the version of record (Europe PMC, PMC10799025)
8	and its Supplementary Information; this attempt read the same text.
9	
10	**Dataset.** OSF project [q4yce](https://osf.io/q4yce/) (DOI 10.17605/OSF.IO/Q4YCE), OSF Storage
11	only, no components, wiki disabled, no README. OSF versions files one by one, not the project;
12	the registry's target list was built when the project was last modified at
13	2026-02-15T05:11:40.599639, and every file read here is pinned at the version and SHA-256 that
14	list gives (all at version 1, the only version each file has). The paper cites the project but no
15	file version; the current listing from the OSF API (304 files) matches the target list in every
16	version and hash, so the pinned files are the newest published ones. Files read, each checked
17	against its SHA-256 as it is streamed (`stability.FILES`):
18	
19	| file | version | sha256 |
20	|---|---|---|
[... 637 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 658,
 "limit": 520
}
```

```
658	exp1_four   24.74      4.71   -1.47      0.24      22.59
659	exp1_one   -25.32    -10.69  -12.16      3.53     -20.26
660	exp1_three   6.84      5.39    5.39      0.64       8.34
661	exp1_two    -1.83      1.06   -1.83      5.04      -0.37
662	exp2a_cone  -2.83      0.89   -5.43      2.61       0.42
663	exp2a_cyl    4.38       0.4    6.24     -7.49     -28.09
664	exp2b_six    2.87      4.69    1.89     -1.95       3.38
665	exp2b_two   -8.22     -0.27   -6.51      -1.5      -5.54
666	exp3_one   -12.77     -3.68    2.21      0.18     -11.88
667	exp3_three   28.4     -0.64    2.34     19.23      27.86
668	exp3_two     5.94      4.79    8.94      2.67        9.2
669	
670	Unit (b) mean difference per model under the five seeds:
671	              0    1     2     3    4
672	model                                
673	Base       1.82 1.86  1.85  1.85 1.86
674	Centroid   0.67 0.79  0.72  0.67 0.63
675	Height    -0.04    0 -0.03 -0.04 -0.1
676	ResNet50   0.68 0.72  0.77  0.77 0.72
677	T/B ratio   0.2 0.25  0.19  0.23 0.18
[... 500 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1178,
 "limit": 500
}
```

```
1178	            seed_b.append(dict(seed=i, exp=e, model=model, b=r["b"], p=r["p"]))
1179	sb = pd.DataFrame(seed_b)
1180	print("\nUnit (a), orthonormal: b and p over the five seeds")
1181	print(sb.groupby(["exp", "model"]).agg(b_min=("b", "min"), b_max=("b", "max"), p_max=("p", "max")).to_string())
1182	--OUT--
1183	  exp     model unit       scale       b          p    n  b_deposited  expected  within
1184	exp1a  Centroid    a orthonormal  -23.42          0 4000       -23.83    -24.21    True
1185	exp1a  Centroid    a     integer  -10.47          0 4000       -10.66    -24.21   False
1186	exp1a  Centroid    b orthonormal  -23.44          0 4000       -23.83    -24.21    True
1187	exp1a  Centroid    b     integer  -10.48          0 4000       -10.66    -24.21   False
1188	exp1a    Height    a orthonormal  -23.59          0 4000       -26.34    -25.31    True
1189	exp1a    Height    a     integer  -10.55          0 4000       -11.78    -25.31   False
1190	exp1a    Height    b orthonormal  -25.44          0 4000       -26.34    -25.31    True
1191	exp1a    Height    b     integer  -11.38          0 4000       -11.78    -25.31   False
1192	exp1a T/B ratio    a orthonormal  -2.067  1.016e-48 4000       -4.432     -4.22   False
1193	exp1a T/B ratio    a     integer -0.9245  1.016e-48 4000       -1.982     -4.22   False
1194	exp1a T/B ratio    b orthonormal  -2.587          0 4000       -4.432     -4.22   False
1195	exp1a T/B ratio    b     integer  -1.157          0 4000       -1.982     -4.22   False
1196	exp1a  ResNet50    a orthonormal  -38.65          0 3997       -38.32    -38.33    True
1197	exp1a  ResNet50    a     integer  -17.29          0 3997       -17.14    -38.33   False
[... 478 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "stability.py"
}
```

```
1	"""Loading and measures for Liu, Ayzenberg & Lourenco (2024), Sci Rep 14:1701, on OSF:q4yce.
2	
3	Every file is streamed from OSF at the version pinned below and checked against its SHA-256;
4	nothing is written to disk. Where a parameter comes from is said beside it:
5	
6	- "claims": the claim's criterion in claims/liu-2024-object.yaml (which cites the paper);
7	- "paper": a passage of the paper, quoted or cited (protocol, author step 1.6);
8	- "code": the paper's own scripts on OSF (Computational data/Computational_script.py, the .Rmd
9	  files under Analytical scripts/);
10	- "assumption": a choice the paper leaves open, said why;
11	- "standard": a detail that cannot change a result.
12	"""
13	from __future__ import annotations
14	
15	import hashlib
16	import io
17	import zlib
18	
19	import fsspec
20	import numpy as np
[... 470 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; cat > crawl.py <<'EOF'
import json, urllib.request
out=[]
def get(url):
    while url:
        d=json.load(urllib.request.urlopen(url))
        for it in d['data']:
            a=it['attributes']
            if a['kind']=='folder':
                get(it['relationships']['files']['links']['related']['href'])
            else:
                out.append((a['materialized_path'],a['size'],a.get('date_modified')))
        url=d['links'].get('next')
get('https://api.osf.io/v2/nodes/q4yce/files/osfstorage/?page[size]=100')
for o in sorted(out): print(*o, sep='\t')
print(len(out))
EOF
python3 crawl.py > files.txt 2>&1; tail -1 files.txt; grep -v -iE '\.(png|jpg|jpeg)\b' files.txt | head -150
```

```
304
/Analytical scripts/Analytical_script_Exp1.Rmd	1511	2023-10-20T22:33:48.262602
/Analytical scripts/Analytical_script_Exp1.html	625014	2023-02-25T16:09:51.387484
/Analytical scripts/Exp.2A.Rmd	866	2023-10-20T22:36:37.939151
/Analytical scripts/Exp.2A.html	624139	2023-02-25T16:13:32.501756
/Analytical scripts/Exp.2B.Rmd	691	2023-10-20T22:36:48.733315
/Analytical scripts/Exp.2B.html	623878	2023-02-25T16:16:50.777991
/Analytical scripts/Experiment 1B.Rmd	718	2023-10-20T22:46:41.126176
/Analytical scripts/commonality_analysis_OSF.html	1622140	2023-10-17T17:46:06.708278
/Computational data/Computational_script.py	16860	2023-10-21T00:34:19.501872
/Computational data/labels_adjusted.csv	5954	2023-02-26T00:02:18.674275
/Computational data/pca90_geo_feature.csv	28080	2023-02-26T00:01:31.836029
/Computational data/qp_thresholds.csv	4767	2023-02-25T23:58:55.747864
/Experiment 1A/Data/Exp1_adults.csv	5169	2021-07-11T19:41:11.826120
/Experiment 1A/Data/Exp1_children.csv	4788	2021-07-11T19:41:19.078421
/Experiment 1B/Data/Exp_rect_Adults.csv	4405	2021-07-11T19:42:49.367096
/Experiment 1B/Data/Exp_rect_children.csv	3172	2021-07-11T19:42:49.513144
/Experiment 2/Data/Exp_2Conds_full.csv	13308	2021-07-11T19:42:00.129479
/Practice demo videos/practice1_demo.mp4	927359	2021-07-11T19:30:39.172378
/Practice demo videos/practice2_demo.mp4	457277	2021-07-11T19:30:40.764353
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; grep -iE '\.(png|jpg|jpeg)' files.txt | awk -F'\t' '{n=split($1,a,"/"); p=""; for(i=2;i<n;i++)p=p"/"a[i]; print p}' | sort | uniq -c; grep -iE 'height|check|tall' files.txt | head
```

```
52 /Stimuli/Different-centroid stimuli
     91 /Stimuli/Exp1A_Stimuli
     70 /Stimuli/Exp1B_Stimuli
     68 /Stimuli/same-centroid stimuli
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF' 2>&1 | grep -v Warning
import numpy as np, pandas as pd, statsmodels.api as sm
import stability as st
rng=np.random.default_rng(1)
x=np.arange(5,106,10.); n=np.full(len(x),8)
p=1/(1+np.exp(-(x-50)/8)); k=rng.binomial(n,p)
a,b,pse=st.fit_psychometric(x,k[None],n,'logit')
g=sm.GLM(np.c_[k,n-k],sm.add_constant(x),family=sm.families.Binomial()).fit()
print(pse, -g.params[0]/g.params[1])
a,b,pse=st.fit_psychometric(x,k[None],n,'probit')
g=sm.GLM(np.c_[k,n-k],sm.add_constant(x),family=sm.families.Binomial(sm.families.links.Probit())).fit()
print(pse, -g.params[0]/g.params[1])
# vpa
y=rng.normal(size=200); A=y+rng.normal(size=200); B=A+rng.normal(size=200); C=rng.normal(size=200)+y
v=st.vpa(y,{'a':A,'b':B,'c':C})
tot=sum(v['unique'].values())+v['shared_ab']+v['shared_ac']+v['shared_bc']+v['shared_abc']
print(tot, v['full'])
# linear trend orth vs paper-like
df=pd.DataFrame({'obj':['one','two','three','four']*5,'y':[40,30,20,10]*5,'subject':np.repeat(range(5),4)})
print(st.linear_trend(df,'y',['one','two','three','four'])['b'])
# mixed anova type3 vs pingouin, balanced: should agree
d=pd.DataFrame([(g,s,o,rng.normal()+ (o=='b')*0.5) for g in ['adults','children'] for s in range(10) for o in ['a','b']],columns=['age','subject','obj','y'])
d['subject']=d.age+d.subject.astype(str)
print(st.mixed_anova_2x(d,'y')[['Source','F']].values.tolist(), st.within_main_type3(d,'y')['F'])
EOF
```

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls /usr/bin/python3* /opt/*/bin/python* ~/.venv* 2>/dev/null; which -a python python3 uv; ls node_modules
```

```
/opt/az/bin/python-argcomplete-check-easy-install-script
/opt/az/bin/python3
/opt/az/bin/python3-config
/opt/az/bin/python3.14
/opt/az/bin/python3.14-config
/usr/bin/python3
/usr/bin/python3-config
/usr/bin/python3.14
/usr/bin/python3.14-config
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && VIRTUAL_ENV=$TMPDIR/v uv pip install -q numpy pandas scipy statsmodels pingouin scikit-learn fsspec 2>&1 | tail -2; ls v/bin/python
```

```
v/bin/python
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'EOF' 2>&1 | grep -v Warning
import numpy as np, pandas as pd, statsmodels.api as sm
import stability as st
rng=np.random.default_rng(1)
x=np.arange(5,106,10.); n=np.full(len(x),8)
p=1/(1+np.exp(-(x-50)/8)); k=rng.binomial(n,p)
a,b,pse=st.fit_psychometric(x,k[None],n,'logit')
g=sm.GLM(np.c_[k,n-k],sm.add_constant(x),family=sm.families.Binomial()).fit()
print(pse, -g.params[0]/g.params[1])
a,b,pse=st.fit_psychometric(x,k[None],n,'probit')
g=sm.GLM(np.c_[k,n-k],sm.add_constant(x),family=sm.families.Binomial(sm.families.links.Probit())).fit()
print(pse, -g.params[0]/g.params[1])
y=rng.normal(size=200); A=y+rng.normal(size=200); B=A+rng.normal(size=200); C=rng.normal(size=200)+y
v=st.vpa(y,{'a':A,'b':B,'c':C})
tot=sum(v['unique'].values())+v['shared_ab']+v['shared_ac']+v['shared_bc']+v['shared_abc']
print('vpa sum',tot, v['full'], v['shared']+sum(v['unique'].values()))
df=pd.DataFrame({'obj':['one','two','three','four']*5,'y':[40,30,20,10]*5,'subject':np.repeat(range(5),4)})
print('trend',st.linear_trend(df,'y',['one','two','three','four'])['b'], st.linear_trend(df,'y',['one','two','three','four'],'integer')['b'])
d=pd.DataFrame([(g,s,o,rng.normal()+ (o=='b')*0.5) for g in ['adults','children'] for s in range(10) for o in ['a','b']],columns=['age','subject','obj','y'])
d['subject']=d.age+d.subject.astype(str)
print(st.mixed_anova_2x(d,'y')[['Source','F']].values.tolist(), st.within_main_type3(d,'y')['F'])
c=st.within_contrast(d,'y','b','a'); print(c[['group','t','df']].values.tolist())
EOF
```

```
[47.4388396] 47.43883960152773
[47.08388127] 47.0838804286671
vpa sum 0.6438032176483884 0.6438032176483885 0.6438032176483885
trend -22.36067977499789 -9.999999999999998
[['age', 0.01931715692417265], ['obj', 5.882013148491998], ['Interaction', 1.6978189449308356]] 5.882013148491999
[['adults', 0.7935734835202375, 18], ['children', 2.6362991521594012, 18]]
```

**Agent**

**Verifier report, round 1: Liu, Ayzenberg & Lourenco (2024), OSF:q4yce**

The claims file has 24 claims. The notebook tests 21 and treats 3 as blocked.

### A. Outcomes

| claim id | my outcome | reason |
|---|---|---|
| fig2-humans-underestimate | reproduced | Cell 23: under all four PSE readings and both units, the mean is negative with p < 0.001 for both groups (adults −4.18, p 2e-17; children −7.34, p 1e-12). |
| fig2-adults-more-accurate-than-children | reproduced | Cell 25: Welch test, adults 5.93 vs children 11.82, p 2e-12. Adults are closer to the ground truth in 4 of 4 experiments under every reading. |
| fig2-models-closer-and-above | not_reproduced | Cell 30: with the deposited per-object PSEs (unit a), no model is above the ground truth at p < 0.001. With the resample PSEs (unit b), only Centroid and ResNet50 are both above and closer than humans. Base and T/B are farther from the ground truth than humans (11.3 and 12.5 vs 8.8). That is 2 of 5 models, below the 3 needed for partial. |
| fig3b-exp1a-linear-trend | partially_reproduced | Cell 32: all trends are negative with p < 0.001. Under the claims' contrast readings no combination puts both coefficients within tolerance (adults −28.09 vs −31.40). However, paper b / orthonormal b = 1.118 = √5/2 in both age groups, so the data match the paper up to a contrast scale that neither reading names (problem 3). |
| fig3b-exp1b-linear-trend | partially_reproduced | Same pattern. The ratio is 1.411 and 1.414 (√2), and no coefficient is within tolerance under the named scales. |
| fig3b-exp2a-no-object-difference | reproduced | Cell 34: the smallest p over all parts, readings and seeds is 0.079. Adults' contrast is t −1.04, p_bonf 0.611; the type III object effect is F 0.83, p 0.367. Both are exactly the paper's values. |
| fig3b-exp2b-object-by-age | reproduced | Cell 36: every part holds under every reading with the type III object test (F 4.581, p 0.039, which is the paper's). Adults 3.80 (t 4.07); children −1.13 (t −1.37, p_bonf 0.357). With pingouin's weighted test the object p is 0.08–0.13 (problem 6). |
| sfig1-adults-more-accurate | reproduced | Cell 38: adults are more accurate at p < 0.001 in 4 of 4 experiments under both readings. The eta squared values are within 10% (2B: 0.486 vs 0.54, at the edge). |
| si-exp1a-age-interaction | reproduced | Cell 40, aspect-ratio reading (a): interaction p 4e-5, np2 0.245; object `one` −11.99, t −2.85, p 0.007. No other object differs, under all readings and both corrections. |
| si-exp1b-no-age-effect | reproduced | Cell 42: object p < 1e-11; age p ≥ 0.65; interaction p_GG ≥ 0.059 under all readings. With logit point PSEs, F 72.68, np2 0.694 and p .686 / .059 equal the paper's. |
| si-exp2b-children-lower-both | reproduced | Cell 44: −9.72 and −4.79 (t −4.66, −2.99), both p_bonf < 0.05 and within tolerance under every reading. |
| si-children-age-no-difference | blocked (data_missing), not fully demonstrated | No ages in the raw trial table. The evidence for the PSE tables is a column list printed after a column selection (problem 1), and the knitted .html outputs were not inspected (problem 2). |
| si-adults-no-order-effect | blocked (data_missing), not fully demonstrated | Same evidence gap as the previous claim. `participant_recode` is unexplained. |
| exp2a-height-check | blocked (data_missing) | The archive listing (304 files: 281 stimulus images, 4 videos, 9 CSVs, scripts, html, 1 pdf) has no height-check file. The raw 2A data hold only cone/cyl trials (cell 15). Results could only sit in Exp.2A.html, which was not read. |
| fig3c-exp1a-model-trends | not_reproduced | Cell 47: the retrained Base trend is negative and significant (b −1.13, p 5e-21) where the paper reports +0.19, p 0.092. T/B is −2.07 / −2.59 vs −4.22 ± 0.42, so the signs-and-significance condition fails. The deposited per-object PSEs give b within tolerance for the other four models and Base +0.39 (problem 4). |
| fig3c-exp1b-model-trends | partially_reproduced | Signs match, all p < 0.001, under both units. T/B (2.68 / 2.77 vs 2.18 ± 0.22) is out of tolerance under both units; ResNet is out under unit (a). The deposited PSEs put all five within tolerance, but they carry no p-value. |
| fig3c-exp2a-models | partially_reproduced | Cell 49: Centroid has the smallest difference and is not significant; the other four are significant. ResNet is out of tolerance on every source (deposited 10.1, retrained 6.4 / 10.39 vs 8.40 ± 0.84). |
| fig3c-exp2b-models | partially_reproduced | Retrained PSEs: all 5 signs match, only Centroid is within tolerance. The deposited PSEs give wrong signs for Height (0.00) and T/B (−0.52), so on the dataset's own outputs this would be not_reproduced (problem 5). |
| geometric-regression | reproduced | Cell 51, pooled, all images: R² 0.879 / 0.832. Centroid 0.525 / 0.253 and Height 0.268 / 0.211 are within tolerance with p < 0.05. Base and T/B have p ≥ 0.08. Centroid has the largest unique variance in both groups. |
| fig4ab-vpa-centroid-height | reproduced (fragile) | Cell 53: shared share 92.97% / 94.0%. The difference as a share of total variance is 3.76% / 1.08%, within tolerance. Under permutation (a), adults p 0.001; children p 0.056 on the claim's seed but 0.040–0.060 over the five seeds. Permutation (b) fails for adults (p ≈ 0.15). |
| resnet-regression-vpa | reproduced (only with the `fall` column) | Cell 55: R² 0.79 / 0.68, b 0.79 / 0.62, three-way shared share 83.3% / 81.8%, all pairwise p ≥ 0.149. Without the label column R² is 0.22 (problem 8). |
| fig5-resnet-geometry-correlation | reproduced | Cell 57: all four coefficients differ from zero at p ≈ 0, Centroid is the largest, and Tukey and Bonferroni p ≈ 0 under every seed and reading. The 15 components are taken from the file, not recomputed. F is 2523 / 7989 vs 364.80. |
| si-rt-no-simulation-effect | partially_reproduced | Cell 59: the all-trial effect is absent under every unit (p 0.18–0.87), and unit (b) means 2.22 / 2.27 are within tolerance. The correct-trial effect never reaches p < 0.001 (0.011–0.15). |
| si-rt-proportion-of-falling | not_reproduced | Cell 61: the all-trial absence and the positive low-range slope hold. The high-range slope is negative and significant under all four readings (p ≤ 0.001), and the correct-trial low/high difference is absent (p ≥ 0.47). |

### B. Problems

1. **[affects a conclusion]** Cell 15 and `load_deposited_pse`: the "Columns of the PSE tables" line prints columns after the function has kept only 9 of them, so `Exp_2Conds_full.csv`'s other columns (at least `condition` and `age_group`, possibly more) are never shown. `participant_recode` is not explained. The blocked status of the age and order claims is therefore not demonstrated for these files.
2. **[affects a conclusion]** The archive holds `Analytical_script_Exp1.html`, `Exp.2A.html`, `Exp.2B.html` (Feb 2023, about 625 KB each) and `commonality_analysis_OSF.html` (1.6 MB). They are the paper's knitted analyses, separate from the 1 KB .Rmd files the notebook read. The notebook never mentions them. They could settle:
   - the contrast scale of the trend analyses (fig3b, fig3c);
   - the permutation scheme (fig4ab, resnet-regression-vpa);
   - possibly the height-check, order and age analyses.
3. **[affects a conclusion]** Cell 32: the constant ratios (1.1179–1.1183 at four levels, 1.4107–1.4139 at three) show the paper used a contrast scale that neither claims reading covers. The criterion's tolerance is applied on the wrong scale. The notebook prints the ratio but does not evaluate the criterion under that scale. This is a gap in the claims file, which I report rather than correct.
4. **[affects a conclusion]** Cell 47 and `retrain_geometric`: the model-trend p-values come from 3000–4000 resample PSEs, so any non-zero b is significant. Under the claims' readings, the paper's Base p = 0.092 cannot be reached. The retrained per-object PSEs also differ from the deposited ones by about 1–2°, which flips the near-zero Base trend and halves T/B in 1A. The deposited per-object PSEs (`b_deposited`) match the paper's coefficients.
5. **[affects a conclusion]** Cell 49: tolerances are checked only on the deposited differences, not on the retrained resample-mean differences. In 2A those put Base, Centroid, Height and T/B within tolerance. For 2B the notebook does not say whether the deposited or the retrained model outputs govern, and the two give different sign patterns.
6. **[affects a conclusion]** Cell 36, `within_main_type3` vs `mixed_anova_2x`: the 2B object effect passes only with unweighted (type III) means. This is the author's addition, not a claims reading. It is justified, because it reproduces the paper's F of 4.58, 140.6 and 72.68 exactly, but the outcome depends on it.
7. **[affects a conclusion]** Cell 53: the children's permutation p straddles 0.05 across the five seeds (0.040–0.060), so the fig4ab outcome depends on the seed. Permutation reading (a), permuting y across rows, is a weak null for comparing unique variances.
8. **[affects a conclusion]** Cells 18–19 and `retrain_resnet`: every ResNet-50 result reproduces only when the `fall` column, the test label, is an SVM input. That is leakage between the correct answer and the features. The notebook tests the claims as the paper's code apparently does, inferring this from a 0.63° vs 25° PSE match. The scientific claims about ResNet-50 features do not survive the variant without the column (R² 0.22).
9. **[does not affect a conclusion]** Cells 16–17: the ground truth for 1A objects three and four may be the inverted frustum (labels give base_r 0.6, top_r 1). This is left unresolved; the claims use the labelled values.
10. **[does not affect a conclusion]** Cell 61: the mixed models are fitted on unit means, not trials. The high-range slope is significant under all four readings, so a trial-level fit is unlikely to change the outcome.
11. **[does not affect a conclusion]** Cell 44, `between_contrast`: it uses per-object two-sample t-tests, not the ANOVA's pooled error that the criterion names. The t values match the paper's (−4.66, −2.99).
12. **[does not affect a conclusion]** Cell 14: 2A child 303 has 204 trials (3 per cell) and is kept without examination. Cell 12: 1A has 139 trials per participant, not 176. The deposited PSEs are refitted from this table to within 1e-5°.
13. **[does not affect a conclusion]** Cell 21, `human_pse`: the bootstrap means drop out-of-range resamples (up to 431 of 1000). The bootstrap readings never decide an outcome.
14. **[does not affect a conclusion]** Cell 57: F and np2 are far from the paper's (2523 vs 364.80). The criterion does not judge them.

Helper checks on synthetic inputs:
- `fit_psychometric` (logit and probit) matches the statsmodels GLM PSE.
- `vpa` commonality parts sum to the full R².
- `within_main_type3` equals pingouin's F on balanced data.
- `within_contrast` gives df N − groups.

### C. Not checked, and what would have let me

- **The `fall` column and C values:** I could not confirm that `Computational_script.py` fits on the `fall` column, or its C values. A cell printing the script's model-fitting lines would settle it.
- **Full column lists:** a cell printing the raw columns of every deposited CSV before selection, plus the unique values of `participant_recode`.
- **The .html outputs:** a cell listing the content and section headings of the four html files, or the statistics they print.
- **Trend tolerance on the paper's scale:** the fig3b criterion rerun with the contrast scaled to the paper's.
- **Model differences:** the 2A and 2B tolerance checks applied to the retrained differences, not only the deposited ones.
- **1A ground truth:** the per-object 1A human PSEs for objects three and four, compared with both candidate critical angles (38.6 / 28.4° vs 19.0 / 20.4°).
- **Fig5 component count:** the "15 components retain 90%" part cannot be recomputed without the 2048 ResNet features or the images and pretrained weights.

## End of run

14 turns, 5 minutes, $1.77 at API prices, result: success.
