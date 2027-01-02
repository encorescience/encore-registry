# shao-2024 · verifier-1 · run 53292948359

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -size +0 | grep -v '^./\.' | head -100; wc -c $(find . -name '*.py' -o -name '*.ipynb' -o -name '*claims*' -type f)
```

```
./bbb.py
./reproduce_shao_2024.ipynb
./paper/10.7554-elife.96155.txt
./paper/10.7554-elife.96155.supp-elife-96155-supp1.docx
./claims.py
./shao-2024.yaml
  31368 ./bbb.py
2518763 ./reproduce_shao_2024.ipynb
  19536 ./claims.py
2569667 total
```

**Agent calls Bash**

```bash
cat shao-2024.yaml; cat bbb.py
```

```
<persisted-output>
Output too large (108.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/264059e1-0a53-436c-833d-5ba07a133bff/tool-results/bss7yfurk.txt

Preview (first 2KB):
# Claims for "Age-related decline in blood-brain barrier function is more pronounced in males than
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
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
nb=json.load(open('reproduce_shao_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=''.join(o.get('text',[])) or ''.join(o.get('data',{}).get('text/plain',[])) or str(o.get('evalue',''))
        print('--- out', list(o.get('data',{}))); print(t[:9000])
E
```

```
<persisted-output>
Output too large (164.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/264059e1-0a53-436c-833d-5ba07a133bff/tool-results/b6pfli5ig.txt

Preview (first 2KB):
=== [0] markdown
# Reproducing Shao et al. (2024) from OpenNeuro ds005529

Paper: Age-related decline in blood-brain barrier function is more pronounced in males than females in parietal and temporal regions. eLife, 2024. [doi:10.7554/elife.96155](https://doi.org/10.7554/elife.96155).

Dataset: [OpenNeuro ds005529](https://openneuro.org/datasets/ds005529/versions/1.0.1), version 1.0.1, [doi:10.18112/openneuro.ds005529.v1.0.1](https://doi.org/10.18112/openneuro.ds005529.v1.0.1). For each of 186 scans it holds maps of the water exchange rate across the blood-brain barrier (kw), cerebral blood flow (CBF) and arterial transit time (ATT), an M0 image, a T1w image, and age, sex, race and intracranial volume.

Why this version: The paper cites no version, so the newest published one is used. Version 1.0.0 holds the same maps, images and demographics: only `dataset_description.json`, `CHANGES` and `README` differ (shown under "Problems in the data").

Claims: From `claims/shao-2024.yaml`, written from the full text of the version of record (PubMed Central, PMC11534331) and Supplementary file 1. The method blocks M1 to M6 cited below are in its opening comment.

How the files are read: The files are listed through OpenNeuro's GraphQL interface at the pinned version and read into memory. Two tools of the paper's method come from elsewhere and are checked by SHA-256: the AAL atlas for SPM12, and SPM12's tissue priors.

All 39 claims are tested, and none is blocked.

| Claim | Finding | |
[... 8 more lines not kept]
```

**Agent calls Bash**

```bash
wc paper/*.txt; cat paper/*.txt | head -c 60000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat claims.py | head -150; python3 - <<'E'
import zipfile,re
z=zipfile.ZipFile('paper/10.7554-elife.96155.supp-elife-96155-supp1.docx')
x=z.read('word/document.xml').decode()
x=re.sub(r'</w:tc>',' | ',x);x=re.sub(r'</w:tr>|</w:p>(?! \|)','\n',x)
print(re.sub(r'<[^>]+>','',x)[:20000])
E
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "shao-2024.yaml",
 "allow_large": true
}
```

```
1	# Claims for "Age-related decline in blood-brain barrier function is more pronounced in males than
2	# females in parietal and temporal regions" (eLife, 2024), doi:10.7554/elife.96155 (shao-2024), whose
3	# data are in OPENNEURO:ds005529.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-02,
5	# protocol as stated in docs/protocol.md (Reader).
6	#
7	# Text read. The full text as served by PubMed Central (PMC11534331, JATS flattened, in
8	# paper/10.7554-elife.96155.txt): main text, Methods and all figure legends. The supplement,
9	# Supplementary file 1 (supp-elife-96155-supp1.docx), tables a to f, in full. No PDF was supplied, so no
10	# figure image was seen, and what only a figure shows is described from its legend. Values taken
11	# from tables 1a to 1f are in the docx only. To check them, extract its text and give it to
12	# tools/claims_check.py as a second text.
13	#
14	# Code. The paper links no analysis code. Its Data availability section names a reconstruction
15	# toolbox (LOFT BBB toolbox, loft-lab.org/index-5.html), sent on request under a material transfer
16	# agreement. The page describes it as making ATT, CBF and kw maps from raw DP-pCASL data. It was not
17	# available to read, and nothing says it holds the MARS, group or voxel-wise analyses. No
18	# repository or commit can be recorded, and no criterion rests on code.
19	#
20	# The dataset, by its title and the paper's Data availability section only: NIfTI files of CBF, ATT and
[... 1654 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "bbb.py",
 "allow_large": true
}
```

```
1	"""Loading, normalization and measures for OPENNEURO:ds005529 (Shao et al. 2024, doi:10.7554/elife.96155).
2	
3	Where the choices come from. "M1" to "M6" are the method blocks at the head of claims/shao-2024.yaml, which
4	cite the paper.
5	
6	- Normalization (M1; Methods, "Image preprocessing"). The maps are normalized to MNI space at 2 mm through
7	  the T1w image. The paper used SPM12, which needs MATLAB and cannot be installed in
8	  a locked Python environment. ANTs does it here, driven by SPM12's own tissue priors (TPM.nii), so
9	  that the target space is SPM12's. Tissue classes come from a Gaussian mixture with the warped priors, the
10	  model of SPM12's segmentation.
11	  This substitution is a deviation.
12	- Interpolation (standard choice). Linear, normalized by the interpolated brain mask, so that the zeros
13	  outside the slices do not enter the values. A voxel with under half of its weight in the mask is missing.
14	- Coregistration. The headers of the maps already place them on the T1w image (checked in the notebook's
15	  sanity cell), so this step of M1 is not repeated. M0 is not needed.
16	- The T1w images are skull-stripped, many with part of the neck left. The target is therefore a brain
17	  made from the priors, and a fourth class takes what is left outside the brain.
18	"""
19	import os
20	
[... 647 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "claims.py",
 "offset": 145
}
```

```
145	# ---------------------------------------------------------------- what the criteria ask of a model
146	
147	def within(x, v, tol):
148	    return abs(x - v) <= tol + 1e-12
149	
150	
151	def term_p(fit, which):
152	    """p of every refitted coefficient whose term is in `which`: {term in words: (estimate, p)}."""
153	    out = {}
154	    for j, t in enumerate(fit.terms):
155	        if t in which:
156	            c = np.zeros(len(fit.terms))
157	            c[j] = 1
158	            r = fit.contrast(c)
159	            out[bbb.name(t)] = (r["est"], r["p"])
160	    return out
161	
162	
163	def knee(fit, age, tol_age, slope, tol, before="none", slope_before=None, tol_before=None):
164	    """Does the model change course at `age` as the claim says? Returns (holds, description of the nearest knot).
[... 232 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/264059e1-0a53-436c-833d-5ba07a133bff/tool-results/b6pfli5ig.txt",
 "allow_large": true
}
```

```
1	
2	=== [0] markdown
3	# Reproducing Shao et al. (2024) from OpenNeuro ds005529
4	
5	Paper: Age-related decline in blood-brain barrier function is more pronounced in males than females in parietal and temporal regions. eLife, 2024. [doi:10.7554/elife.96155](https://doi.org/10.7554/elife.96155).
6	
7	Dataset: [OpenNeuro ds005529](https://openneuro.org/datasets/ds005529/versions/1.0.1), version 1.0.1, [doi:10.18112/openneuro.ds005529.v1.0.1](https://doi.org/10.18112/openneuro.ds005529.v1.0.1). For each of 186 scans it holds maps of the water exchange rate across the blood-brain barrier (kw), cerebral blood flow (CBF) and arterial transit time (ATT), an M0 image, a T1w image, and age, sex, race and intracranial volume.
8	
9	Why this version: The paper cites no version, so the newest published one is used. Version 1.0.0 holds the same maps, images and demographics: only `dataset_description.json`, `CHANGES` and `README` differ (shown under "Problems in the data").
10	
11	Claims: From `claims/shao-2024.yaml`, written from the full text of the version of record (PubMed Central, PMC11534331) and Supplementary file 1. The method blocks M1 to M6 cited below are in its opening comment.
12	
13	How the files are read: The files are listed through OpenNeuro's GraphQL interface at the pinned version and read into memory. Two tools of the paper's method come from elsewhere and are checked by SHA-256: the AAL atlas for SPM12, and SPM12's tissue priors.
14	
15	All 39 claims are tested, and none is blocked.
16	
17	| Claim | Finding | |
18	|---|---|---|
19	| `fig1b-gm-kw-decline-after-62` | Gray matter kw falls after 62 (Figure 1B) | tested |
20	| `fig1b-gm-kw-no-sex-difference` | No sex difference in gray matter kw (Figure 1B) | tested |
[... 2493 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.96155.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -c '^- id:' shao-2024.yaml; python3 - <<'E'
import json,urllib.request,collections,re
def q(s):
    r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":s}).encode(),{"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=120))
d=q('{dataset(id:"ds005529"){snapshots{tag created} latestSnapshot{tag}} snapshot(datasetId:"ds005529",tag:"1.0.1"){readme description{Name License} files(recursive:true){filename size directory id urls}}}')
print(d['data']['dataset']); s=d['data']['snapshot']; print(s['readme'][:3000]); F=[f for f in s['files'] if not f['directory']]
c=collections.Counter(re.sub(r'\d{3}','#',f['filename']) for f in F);print(c)
for f in F:
    if f['filename'] in('dataset_description.json','CHANGES'): print(urllib.request.urlopen(f['urls'][0]).read().decode()[:3000])
t=collections.defaultdict(list)
for f in F:
    if 'T1w' in f['filename']: t[f['id']].append(f['filename'][:7])
print(len(t),[v for v in t.values() if len(v)>1])
E
python3 -c "import statsmodels,scipy,numpy,nibabel,pandas;print('ok')"; ls -d docs 2>&1
```

```
Exit code 2
39
{'snapshots': [{'tag': '1.0.0', 'created': '2024-09-25T08:20:08.000Z'}, {'tag': '1.0.1', 'created': '2024-09-25T08:36:09.000Z'}], 'latestSnapshot': {'tag': '1.0.1'}}
This data set contains CBF, ATT and blood-brain barrier (BBB) kw (water exchange rate) acquired using DP-pCASL technique from 186 cognitively normal participant with age 8-92 years. 

For details about the age-related patterns of perfusion and BBB function changes in healthy populations, please refer to our eLife paper: 

Shao et al.,  Age-Related Decline in Blood-Brain Barrier Function is More Pronounced in Males than Females in Parietal and Temporal Regions eLife 13:RP96155

For details about DP-pCASL technique, please refer to: 

Shao X, et al., Mapping water exchange across the blood-brain barrier using 3D diffusion-prepared arterial spin labeled perfusion MRI. Magn Reson Med. 2019 May;81(5):3065-3079. doi: 10.1002/mrm.27632.

Shao X, et al., Quantification of blood-brain barrier water exchange and permeability with multidelay diffusion-weighted pseudo-continuous arterial spin labeling. Magn Reson Med. 2023 May;89(5):1990-2004. doi: 10.1002/mrm.29581.

For questions, please contact Dr. Xingfeng Shao ([removed: an e-mail address]) and Dr. Danny JJ Wang ([removed: an e-mail address]).

Thanks for your interest!

09/25/2024 
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "import numpy,scipy,nibabel,pandas;print('ok')" || pip install --target $TMPDIR/p numpy scipy nibabel pandas 2>&1 | tail -1
export PYTHONPATH=$TMPDIR/p:. PYTHONDONTWRITEBYTECODE=1
cat > $TMPDIR/t.py <<'E'
import numpy as np, bbb, claims as C
from scipy.integrate import quad
rng=np.random.default_rng(0)
# SPA
for kw,att,T in((115,1470,1.2),(60,2000,.9),(190,1000,1.5)):
    k=kw/60;a1=1/1.66;r=1/T;J=k+a1;a=max(1.8-att/1000,0);b=3.3-att/1000
    c=quad(lambda s:np.exp(-J*s),a,b)[0]; t=quad(lambda s:quad(lambda u:k*np.exp(-J*u)*np.exp(-r*(s-u)),0,s)[0],a,b)[0]
    print('spa',t/(t+c),float(bbb.tissue_fraction(kw,att,r)))
n=186
age=rng.integers(8,93,n).astype(float);sex=(rng.random(n)<.48).astype(float);race=rng.choice([0,1,2,3,4],n,p=[.03,.34,.14,.25,.24]).astype(float)
# glm
Y=rng.normal(size=(n,5));Z=rng.normal(size=(n,5));W=rng.normal(size=(n,5));g=rng.random((n,5));Y[3,0]=np.nan;Z[3,0]=np.nan
B=np.column_stack([age,sex]+[race==l for l in(1,2,3,4)]+[rng.normal(size=n),(age-50)*sex]).astype(float);col=["age","sex","r1","r2","r3","r4","icv","axs"]
T,D=bbb.voxel_glm(Y,[Z,W],g,B,col,"axs",np.ones(5,bool))
for v in(0,1):
    w=np.isfinite(Y[:,v]);X=np.column_stack([np.ones(n),B,g[:,v],Z[:,v],W[:,v]])[w];y=Y[w,v];G=np.linalg.inv(X.T@X);b=G@X.T@y;s=((y-X@b)**2).sum()/(w.sum()-X.shape[1]);print('glm',T[v],b[8]/np.sqrt(s*G[8,8]),D[v],w.sum()-X.shape[1])
# clusters strict >501
m=np.ones(bbb.SHAPE,bool)
for N in(501,502):
    v=np.zeros(bbb.SHAPE);v[5,5,5:5+70]=0;v.ravel()[:0]=0;q=np.zeros(91*109*91);x=np.zeros(bbb.SHAPE);idx=[(i,j,k) for i in range(8) for j in range(8) for k in range(8)][:N]
    for i in idx:x[i]=3
    print('clu',N,bbb.clusters(x[m],m,1.97,1)[1])
# false age x sex when truth = age hinge + sex main only (GM CBF / ATT table effects)
def H(k,s):return np.maximum(s*(age-k),0)
for nm,mu,sd,tr,tol in(("ATT",1300+5.55*H(36,1)+83.15*sex,158,83.15,45.965),("CBF",45+1.39*H(22,-1)-.39*H(22,1)-8.91*sex,10.3,-8.91,3.03)):
  for cv in(True,False):
    R=dict(axs=0,level=0,avg=0,main2=0,knee=0,kneeavg=0);N=40
    for i in range(N):
        y=mu+rng.normal(0,sd,n);f=bbb.Refit(bbb.mars(y,age,sex,race,"forced",cv_rng=np.random.default_rng(i) if cv else None),y,age,sex,race)
        R['axs']+=any(p<.05 for _,p in C.term_p(f,f.axs).values()) if f.axs else 0
        l=C.sex_level(f);R['level']+=l is not None and l['p']<.05 and abs(l['est']-tr)<=tol
        d=f.contrast(np.mean([f.row(a,1)-f.row(a,0) for a in age],0));R['avg']+=d['p']<.05 and abs(d['est']-tr)<=tol
        f2=bbb.Refit(f.terms,y,age,sex,race,sex_main=True);R['main2']+=(f2.terms!=f.terms) and C.sex_level(f2) is not None
    print(nm,'cv' if cv else 'gcv',R)
E
python3 $TMPDIR/t.py
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_shao_2024.ipynb'));d=os.environ['TMPDIR']
for i in(5,89,91,15):
    for j,o in enumerate(nb['cells'][i]['outputs']):
        p=o.get('data',{}).get('image/png')
        if p: open(f'{d}/c{i}.png','wb').write(base64.b64decode(p)); print(f'{d}/c{i}.png')
import re
print([ (i,c.get('execution_count')) for i,c in enumerate(nb['cells']) if c['cell_type']=='code'])
E
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,nibabel,pandas;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
Successfully installed nibabel-5.5.0 numpy-2.6.0 packaging-26.4 pandas-3.1.2 python-dateutil-4.0.0 scipy-1.18.1 tzdata-2026.6
spa 0.7641679231076239 0.7641679231076237
spa 0.3449858595765721 0.34498585957657224
spa 0.9771564388592485 0.9771564388592485
glm -0.33153254 -0.33153254376625996 173 173
glm -0.13849607 -0.13849607532732752 174 174
clu 501 {}
clu 502 {1: 502}
ATT cv {'axs': 15, 'level': 11, 'avg': 25, 'main2': 0, 'knee': 0, 'kneeavg': 0}
ATT gcv {'axs': 24, 'level': 11, 'avg': 34, 'main2': 0, 'knee': 0, 'kneeavg': 0}
CBF cv {'axs': 22, 'level': 13, 'avg': 38, 'main2': 0, 'knee': 0, 'kneeavg': 0}
CBF gcv {'axs': 25, 'level': 14, 'avg': 37, 'main2': 0, 'knee': 0, 'kneeavg': 0}
```

```
/tmp/claude-1001/c5.png
/tmp/claude-1001/c89.png
/tmp/claude-1001/c91.png
/tmp/claude-1001/c15.png
[(1, 1), (3, 2), (5, 3), (7, 4), (8, 5), (9, 6), (10, 7), (11, 8), (13, 9), (15, 10), (17, 11), (19, 12), (21, 13), (23, 14), (25, 15), (27, 16), (29, 17), (31, 18), (33, 19), (35, 20), (37, 21), (39, 22), (41, 23), (43, 24), (45, 25), (47, 26), (49, 27), (51, 28), (53, 29), (55, 30), (57, 31), (59, 32), (61, 33), (63, 34), (65, 35), (67, 36), (69, 37), (71, 38), (73, 39), (75, 40), (77, 41), (79, 42), (81, 43), (83, 44), (85, 45), (87, 46), (89, 47), (91, 48), (93, 49), (95, 50), (97, 51), (99, 52), (101, 53), (103, 54)]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c5.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c91.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c89.png"
}
```

Result: no output.

**Agent**

# Verifier report, round 1: Shao et al. 2024 (ds005529 v1.0.1)

I read the notebook, both helper modules, the claims file, the paper and Supplementary file 1. I also queried the archive's file list and ran helper functions on synthetic data. I did not re-run the notebook or download any images. There are 39 claims, all tested. By my reading, 15 are reproduced, 21 partially reproduced and 3 not reproduced.

## A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| fig1b-gm-kw-decline-after-62 | partially_reproduced | Step A holds in 0 of 21 readings. Step B (knot 62) gives -0.82 [-1.38, -0.26], p = 0.005 (cell 15). See B2. |
| fig1b-gm-kw-no-sex-difference | not_reproduced | A significant sex or age x sex term appears in all 24 readings, and in the adopted one at all 5 seeds (cell 17). A sex effect added to step B has p = 0.033. |
| fig1c-gm-att-longer-in-males | partially_reproduced | Step A 0 of 24. Step B gives 89.9 ms, p = 0.0002 (cell 19). The step A failure is partly built into the test (B1). |
| fig1c-gm-att-rise-after-36 | partially_reproduced | The knot is near 36 in 20 of 24 readings, but no reading meets every condition. Step B gives 5.48 ms per year (cell 21). |
| fig1d-gm-cbf-higher-in-females | partially_reproduced | Step A 0 of 24. Step B gives -9.32, p = 6e-9 (cell 23). See B1. |
| fig1d-gm-cbf-decline-slows-after-22 | partially_reproduced | The knot is near 22 in 24 of 24 readings, but the slopes of both sexes never comply. Step B gives -1.71 and -0.37, both within tolerance (cell 25). |
| fig2a-parietal-kw-age-by-sex | partially_reproduced | Step B only: -0.305, p = 0.006. It is not significant once a sex main effect is added (0 of 8, cell 29). |
| fig2b-temporal-kw-age-by-sex | partially_reproduced | Step B only: -0.195, p = 0.002. With a sex main effect, 3 of 8 hold (cell 31). |
| fig2c-mtl-kw-age-by-sex | partially_reproduced | Step B only: -0.152, p = 0.009. With a sex main effect, 1 of 8 holds (cell 33). |
| fig2d-hippocampus-kw-age-by-sex | partially_reproduced | Step B only: -0.187, p = 0.035. With a sex main effect, 0 of 4 hold (cell 35). |
| fig2e-phg-kw-age-by-sex | partially_reproduced | Step B only: -0.154, p = 0.007. With a sex main effect, 0 of 4 hold (cell 37). |
| fig2f-hippocampus-cbf-age-by-sex | partially_reproduced | Step B gives -0.104, p = 2e-5. Step A holds at one of five seeds, in one reading, which would make it "reproduced" (cell 39). |
| supp1a-other-regions-kw-no-sex-difference | partially_reproduced | The adopted reading agrees in 8, 6, 6, 4 and 3 of 9 regions over the seeds, so two seeds give not_reproduced (cell 43). Low confidence. |
| supp1a-regional-kw-decline-onset-varies | partially_reproduced | At most 1 of 5 regions in step A. All five slopes agree in step B (cell 45). |
| supp1a-frontal-putamen-amygdala-kw-stable | partially_reproduced | 2 of 3 regions; the frontal lobe fails. One of five seeds gives 3 of 3 (cell 47). |
| fig2-cbf-att-rates-similar-between-sexes | not_reproduced | 6 to 10 of 27 models agree, and the best reading at any seed gives 17, below 18 (cell 49). This is a formal result only, weak evidence against the paper (B1). |
| supp1b-regional-cbf-lower-in-males | partially_reproduced | At most 5 of 12 regions in step A, 12 of 12 in step B (cell 51). See B1. |
| supp1c-regional-att-longer-in-males | partially_reproduced | At most 2 of 6 regions in step A, 6 of 6 in step B (cell 53). See B1. |
| fig3a-kw-group-means | reproduced | All six means and SDs match the print with the legend's groups (cell 57). |
| fig3b-cbf-group-means | reproduced | All six means and SDs match (cell 59). |
| fig3c-att-group-means | reproduced | All six means match, and the SDs to within 0.1 (cell 61). |
| fig3-att-longer-males-by-age-group | reproduced, resting on an assumption | The differences match (8.7, 3.7, 4.0%). All three groups are significant only with voxels as the ANOVA unit. With participants, only the youngest is (p = 0.009, 0.31, 0.10; cell 65). |
| fig3-cbf-lower-males-by-age-group | reproduced | Brain mask, legend groups: -15.0, -14.2, -19.6%, with p = 0.004, 0.018, 0.001 (cell 67). The printed p < 0.001 is not reached. |
| fig3-kw-lower-older-males | reproduced | -14.7%, p = 0.011 on participants (cell 69). The printed p < 0.001 is reached only on voxels. |
| fig3-kw-similar-young-middle-aged | reproduced | -0.9% and -1.2% (cell 71). |
| discussion-male-kw-decline-18pct | reproduced | 16.5 to 19.2% in males and a smaller decline in females, in 18 of 18 readings (cell 73). |
| figs3-1ab-older-kw-distribution | reproduced | All three conditions hold with participants' voxels pooled. With average maps, kw is not broader in males (cell 75). |
| figs3-1c-kw-difference-not-from-att | reproduced | Reading (b): kw rises 8.5 to 9.6% and stays above males (cell 77). Whether that is "marginal" is open. |
| fig4a-kw-age-decrease-regions | reproduced | 6 of 6 regions in every mask and connectivity (cell 81). |
| fig4b-cbf-age-decrease-widespread | reproduced | 110 of 110 AAL regions, 98.5% of gray matter (cell 83). |
| fig4c-att-age-increase-widespread | reproduced | 90 to 92% of AAL regions. The gray matter share is 0.49 to 0.52 (cell 85). |
| fig4-kw-decrease-with-cbf-att-change | partially_reproduced | CBF share 0.998 or more, ATT share 0.35 to 0.39 (cell 87). |
| fig5a-kw-age-by-sex-regions | reproduced, resting on an assumption | 3 of 3 regions in the "most" mask, 2 of 3 in the "all" mask (cell 89). See B4. |
| fig5b-cbf-age-by-sex-clusters | reproduced | 3 of 3 regions in both masks (cell 91). The frontal hit depends on the label set (B5). |
| fig5c-att-age-by-sex-clusters | not_reproduced | No positive cluster in any reading. The same regions are significant with the opposite sign (cell 93). |
| supp1f-kw-cbf-negative-8-61 | partially_reproduced | 4 of 5 regions in all 48 readings. Putamen has p = 0.07 (cell 97). See B3. |
| supp1f-kw-cbf-none-62-92 | reproduced, fragile | 0 of 14 regions in the adopted reading, but 18 of 24 sex-only readings find 1 to 3 regions (cell 99). |
| supp1f-kw-att-negative-8-61 | reproduced | 3 of 3 regions with sex only, 2 of 3 with race added (cell 101). |
| supp1f-kw-att-negative-62-92 | reproduced | 11 of 11 regions in all 48 readings (cell 103). The parietal lobe is also significant here (p = 0.034) but not in the paper. |

## B. Problems

1. **[affects a conclusion] The free MARS step cannot separate a constant sex offset from an age x sex term** (`bbb.mars`, `claims.sex_level`, `level` in cell 13; cells 19, 23, 49, 51, 53).
   - The notebook's own recovery test shows this. With data made from the paper's model, which has no interaction, a significant age x sex term appears in 17 to 20 of 40 ATT sets and 27 to 29 of 40 CBF sets.
   - I saw the same on synthetic ages: 15 to 25 of 40.
   - `sex_level` then rejects any model that holds an age x sex term. In my simulation the true sex effect passed in only 11 to 14 of 40 sets. The sex difference averaged over the sample's ages passed in 25 to 38 of 40.
   - The `sex_main=True` readings can never pass this test, yet they are counted in the denominators ("0 of 24").
   - So fig2-cbf-att-rates "not reproduced" is close to what the paper's own model would produce. None of the 27 direct interaction tests in step B is significant. The conclusion must say this.
   - fig1c-gm-att-longer, fig1d-gm-cbf-higher, supp1b and supp1c could move from partial to reproduced if the averaged sex difference were used.

2. **[affects a conclusion] `claims.knee` requires the slopes of both sexes to comply, which the criterion does not say** (cells 15, 21, 25).
   - It is stated only in the docstring, not as an assumption in the notebook.
   - For gray matter kw, the adopted model has a knot at 57 (within tolerance), no earlier slope, and a male slope of -0.99. It fails only because the female slope is 0.
   - For ATT, the slope is within tolerance for females in 10 readings and for males in 4.
   - Step A also has little power. In the recovery test it meets the criterion in 2 to 7 of 40 sets when the paper's model is true. "Step A fails" is therefore weak evidence against the paper.

3. **[affects a conclusion] The age split of the regional regressions ignores what the notebook itself found** (cell 95).
   - Cells 55 to 61 show that the authors' "62 to 92" group is really 64 to 92 (n = 73), because the means and SDs match exactly.
   - Cell 95 splits only at 62 (107 and 79 participants) and never tries 63/64 (113 and 73).
   - Putamen (p = 0.07) and the absence claim, with several p values of 0.06 to 0.08, could change.

4. **[affects a conclusion] The "most" mask is adopted for the voxel-wise claims without a stated reason** (cells 79, 87, 89, 91, 93).
   - The claims file lists "covered in all participants" first and "most" as the second reading. `claims.py` gives no adopted mask.
   - For fig5a the choice decides between reproduced and partial.
   - There is a fair argument for it: 4 of the paper's 15 locations lie outside the "all" mask. It should be stated, together with the fact that it was seen after the fact.
   - In the map, the fig5a clusters lie mostly along the brain edge. Only 33 to 39 voxels are medial temporal.

5. **[affects a conclusion] The "frontal" label set for fig5b is broad and was not varied** (`FRONTAL`, cell 91).
   - It includes the precentral gyrus, Rolandic operculum and paracentral lobule. The overlap is 115 to 451 voxels and is not broken down by label.
   - At the paper's own frontal location T is -1.81, below the threshold.
   - If the overlap is only Rolandic or precentral, a `Frontal_` reading would give partial.

6. **[affects a conclusion] Several MARS outcomes depend on the random seed** (cells 17, 39, 43, 47).
   - Three claims change outcome across the five seeds: fig2f, supp1a-other-regions and supp1a-frontal-putamen-amygdala.
   - Gray matter kw in the adopted reading has a significant age x sex term at all 5 seeds in cell 17, but not at the first seed in cell 43. The data and model are the same.
   - The conclusions should give the spread, not only the first seed.

7. **[affects a conclusion] The ATT group claim is reproduced only through the voxel ANOVA** (cell 65). Voxels are not independent, so its p of 0 is not valid inference. The criterion requires the outcome to be marked as resting on an assumption, and the code does not print that.

8. **[does not affect a conclusion] Repeat scans are treated as independent** (cell 7). Eight people supply 18 of the 186 scans. The one-scan-per-person variants are shown. In them, the middle group of the CBF claim loses significance (p = 0.0595, cell 67), and the gray matter kw absence claim holds in 4 of 20 readings (cell 17).

9. **[does not affect a conclusion] Some normalization quality signals are not followed up** (cell 5). In 5 scans CBF does not correlate positively with gray matter, and the supplied ICV correlates only 0.55 with the estimated brain volume. The ANTs-for-SPM12 substitution is disclosed.

10. **[does not affect a conclusion] Some data oddities have no sensitivity run.** Race code 0 (6 scans) is modelled as its own level. Sub-021 has kw above the cap of 200 that applies to all other scans (cells 9, 10).

11. **[does not affect a conclusion] The simulated rise in kw with longer ATT follows from the model** (cell 77). With a fixed signal ratio, longer ATT raised kw in every scan. The result checks the paper's arithmetic and is not independent evidence. Reading (a) cannot be run.

**Checks that passed**
- `tissue_fraction` matches numerical integration.
- `voxel_glm` matches ordinary least squares, including with missing data.
- `clusters` keeps only clusters above 501 voxels.
- The expected values and tolerances I compared between the code and the claims file agree.
- There is no training/test leakage: cross-validation repeats the whole selection in each fold.
- The paper states no chance level.
- I found no place where the claims file misreads the paper.

**Archive.** The notebook treats no claim as blocked. Version 1.0.1 is the latest. It holds kw, CBF, ATT, M0, T1w, ICV, age/sex and race files for 186 subjects. It has no b = 0 or b = 50 signals and no R1b maps, which confirms that reading (a) of figs3-1c is not testable. My query also finds 176 distinct T1w files.

## C. What I could not check

- **Sex effect in the free models.** Needed: the male-minus-female difference averaged over the sample's ages, with CI, for each reading (cells 19, 23, 51, 53).
- **Slope after the knot, averaged over sexes.** Needed: that slope with its p value for each reading (cells 15, 21, 25).
- **Regional regressions with the authors' actual groups.** Needed: cells 97 to 103 repeated with a 63/64 split.
- **Which frontal labels carry the fig5b overlap.** Needed: overlap voxels per AAL label.
- **Agreement with SAS MARS.** Needed: a comparison with an independent MARS implementation on the same data. I checked the code only by reading and simulation.
- **Registration of the five scans with no CBF-to-gray-matter correlation.** Needed: overlays of those scans and their IDs.
- **That the adopted readings were fixed before any result was seen,** as `claims.py` says. Nothing in my materials can show this.
- **Figure content.** No figure image of the paper was supplied, so the sign of the ATT effect in Figure 5C could not be compared with the map.

## End of run

17 turns, 3 minutes, $2.14 at API prices, result: success.
