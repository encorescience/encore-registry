# burleigh-2023 · verifier-1 · run 53182280597

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | grep -v '^./.claude' | head -100; wc -c $(find . -name '*.ipynb' -o -name '*.py' -o -name '*claims*' -type f)
```

```
./burleigh.py
./burleigh-2023.yaml
./feat_lite.py
./paper/10.1093-scan-nsac063.supp-scan-22-022-File013.docx
./paper/10.1093-scan-nsac063.txt
./reproduce_burleigh_2023.ipynb
  28791 ./burleigh.py
  18461 ./feat_lite.py
2376580 ./reproduce_burleigh_2023.ipynb
2423832 total
```

**Agent calls Bash**

```bash
cat burleigh-2023.yaml; cat burleigh.py
```

```
<persisted-output>
Output too large (97.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/6f40e5b1-df1d-4494-97c1-5831444e0a23/tool-results/bbzrlax3m.txt

Preview (first 2KB):
# Claims for burleigh-2023, "Fear in the mind's eye: the neural correlates of differential fear
# acquisition to imagined conditioned stimuli", Social Cognitive and Affective Neuroscience,
# doi:10.1093/scan/nsac063, on OpenNeuro ds004393.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The article as served by PubMed Central (PMC10036874, JATS flattened to text), in full,
# with Tables 1 to 3 and the figure legends, and its supplement (scan-22-022-File013.docx), in full,
# including the tables and the map it holds as images. No PDF was supplied and the main figures were
# not seen, so nothing below is read from Figures 1 to 8. The text mentions two supplementary files;
# one was supplied, and it holds every supplementary section the text cites. Every quote is from the
# article. The p-values of the order, vividness, full-sample and "other pairs" claims are from the
# supplement, mostly from tables that are images, so the checker cannot find them in the text; they
# were read from the images.
#
# Code read. None. The paper links no analysis code. The dataset, its page and its files were not opened.
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cat feat_lite.py; wc paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python3 -I - <<'E'
import json
n=json.load(open('reproduce_burleigh_2023.ipynb'))
for i,c in enumerate(n['cells']):
    print(f'\n##### [{i}] {c["cell_type"]}'); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        t=''.join(o.get('text',[])) or ''.join(d.get('text/plain',[])) or str(o.get('evalue',''))
        print('--- OUT',list(d.keys())); print(t[:9000])
E
```

```
<persisted-output>
Output too large (164KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/6f40e5b1-df1d-4494-97c1-5831444e0a23/tool-results/bohbbv4ew.txt

Preview (first 2KB):
##### [0] markdown
# Reproducing Burleigh et al. (2023) from OpenNeuro ds004393

Paper. Burleigh L, Jiang X, Greening SG (2023). Fear in the mind's eye: the neural correlates of differential fear acquisition to imagined conditioned stimuli. Social Cognitive and Affective Neuroscience. [doi:10.1093/scan/nsac063](https://doi.org/10.1093/scan/nsac063).

Dataset. [OpenNeuro ds004393](https://openneuro.org/datasets/ds004393/versions/1.0.4), version 1.0.4, [doi:10.18112/openneuro.ds004393.v1.0.4](https://doi.org/10.18112/openneuro.ds004393.v1.0.4). The paper cites version 1.0.0. That version has no `participants.tsv`, which holds the ratings and the phase order that the 21 ratings claims need. The recordings and events are the same files in both (compared in the data check), so the newest version is used.

Claims. From `claims/burleigh-2023.yaml`, written from the full text in PubMed Central (PMC10036874) and its supplement. 52 claims are tested and 3 are blocked.

Outside inputs. The right anterior insula (aIn) map is the overlap map of Greening et al. (2022), [NeuroVault collection 5138](https://neurovault.org/collections/5138/), image 437564. The MNI152 template, its brain mask and the Harvard-Oxford atlas are from TemplateFlow (tpl-MNI152NLin6Asym).

Method. The claims file gives each method and the readings the paper allows. The main reading comes first and the others are run around it. Rows marked "shown" are extra checks that decide nothing. FSL is not a Python package, and PyMVPA 2.6.5 on PyPI does not build in a clean environment, so `feat_lite.py` and `burleigh.py` hold their steps, and say where each parameter comes from.

| Claim | Data | Status |
|---|---|---|
| fear-three-way-interaction | dataset | tested |
[... 7 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/6f40e5b1-df1d-4494-97c1-5831444e0a23/tool-results/bbzrlax3m.txt",
 "allow_large": true
}
```

```
1	# Claims for burleigh-2023, "Fear in the mind's eye: the neural correlates of differential fear
2	# acquisition to imagined conditioned stimuli", Social Cognitive and Affective Neuroscience,
3	# doi:10.1093/scan/nsac063, on OpenNeuro ds004393.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2027-01-01,
5	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The article as served by PubMed Central (PMC10036874, JATS flattened to text), in full,
8	# with Tables 1 to 3 and the figure legends, and its supplement (scan-22-022-File013.docx), in full,
9	# including the tables and the map it holds as images. No PDF was supplied and the main figures were
10	# not seen, so nothing below is read from Figures 1 to 8. The text mentions two supplementary files;
11	# one was supplied, and it holds every supplementary section the text cites. Every quote is from the
12	# article. The p-values of the order, vividness, full-sample and "other pairs" claims are from the
13	# supplement, mostly from tables that are images, so the checker cannot find them in the text; they
14	# were read from the images.
15	#
16	# Code read. None. The paper links no analysis code. The dataset, its page and its files were not opened.
17	#
18	# Data the paper used, as it reports them. 31 healthy adults (17 females, 18 to 33 years). All 31 are
19	# in the imaging analyses. 27 are in the self-report and SCR analyses: two non-responders (no
20	# detectable response after a shock) and two with excessive noise in the SCR are left out. Each person
[... 1419 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/6f40e5b1-df1d-4494-97c1-5831444e0a23/tool-results/bohbbv4ew.txt",
 "allow_large": true
}
```

```
1	
2	##### [0] markdown
3	# Reproducing Burleigh et al. (2023) from OpenNeuro ds004393
4	
5	Paper. Burleigh L, Jiang X, Greening SG (2023). Fear in the mind's eye: the neural correlates of differential fear acquisition to imagined conditioned stimuli. Social Cognitive and Affective Neuroscience. [doi:10.1093/scan/nsac063](https://doi.org/10.1093/scan/nsac063).
6	
7	Dataset. [OpenNeuro ds004393](https://openneuro.org/datasets/ds004393/versions/1.0.4), version 1.0.4, [doi:10.18112/openneuro.ds004393.v1.0.4](https://doi.org/10.18112/openneuro.ds004393.v1.0.4). The paper cites version 1.0.0. That version has no `participants.tsv`, which holds the ratings and the phase order that the 21 ratings claims need. The recordings and events are the same files in both (compared in the data check), so the newest version is used.
8	
9	Claims. From `claims/burleigh-2023.yaml`, written from the full text in PubMed Central (PMC10036874) and its supplement. 52 claims are tested and 3 are blocked.
10	
11	Outside inputs. The right anterior insula (aIn) map is the overlap map of Greening et al. (2022), [NeuroVault collection 5138](https://neurovault.org/collections/5138/), image 437564. The MNI152 template, its brain mask and the Harvard-Oxford atlas are from TemplateFlow (tpl-MNI152NLin6Asym).
12	
13	Method. The claims file gives each method and the readings the paper allows. The main reading comes first and the others are run around it. Rows marked "shown" are extra checks that decide nothing. FSL is not a Python package, and PyMVPA 2.6.5 on PyPI does not build in a clean environment, so `feat_lite.py` and `burleigh.py` hold their steps, and say where each parameter comes from.
14	
15	| Claim | Data | Status |
16	|---|---|---|
17	| fear-three-way-interaction | dataset | tested |
18	| fear-percept-by-phase | dataset | tested |
19	| fear-cs-main-effect | dataset | tested |
20	| fear-imagery-acquisition | dataset | tested |
[... 2545 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/v; cat > $TMPDIR/v/q.py <<'E'
import json,urllib.request,collections,re
H={"Content-Type":"application/json","User-Agent":"research-client"}
def gq(q):
    return json.load(urllib.request.urlopen(urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),H),timeout=120))
d=gq('{dataset(id:"ds004393"){snapshots{tag created}}}');print(d)
fs=gq('{snapshot(datasetId:"ds004393",tag:"1.0.4"){files(recursive:true){filename size annexed urls}}}')["data"]["snapshot"]["files"]
F={f["filename"]:f for f in fs}
c=collections.Counter(re.sub(r"sub-\d+","sub-X",re.sub(r"run-\d+","run-N",n)) for n in F)
for k,v in sorted(c.items()):print(v,k)
def head(u):
    try:
        r=urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":"research-client"},method="HEAD"),timeout=60);return r.status,r.headers.get("Content-Length"),r.headers.get("x-amz-version-id")
    except Exception as e:return str(e)
for s in ("01","02","15","32","23"):
    n=f"sub-{s}/anat/sub-{s}_T1w.nii.gz";u=F[n]["urls"];print(n,F[n]["size"],u,head(u[0]),"| unversioned",head(u[0].split("?")[0]))
def get(n):return urllib.request.urlopen(urllib.request.Request(F[n]["urls"][0],headers={"User-Agent":"research-client"}),timeout=60).read().decode()
js=[n for n in F if n.endswith("bold.json")]
print(js[:5]); 
for n in js[:1]+[x for x in js if 'hab' in x][:1]:print(n,get(n)[:3000])
ev=[n for n in F if n.endswith("events.tsv")]
print(len(ev),[n for n in ev if 'hab' in n][:5],ev[:3])
print(get("README")); print(get("CHANGES"))
for s,t in((31,"ImAcq"),(31,"VisAcq"),(30,"ImAcq"),(29,"ImAcq"),(24,"VisAcq"),(26,"VisAcq"),(28,"VisAcq"),(32,"VisAcq")):
    for n in sorted(x for x in ev if f"sub-{s:02d}/" in x and t in x):
        rows=[l.split("\t") for l in get(n).split("\n")[1:] if l.strip()]
        print(n[-45:],[(r[0][:6],r[2].strip()) for r in rows])
E
python3 -I $TMPDIR/v/q.py
```

**Agent calls Bash**

```bash
sed -n 1,400p paper/*.txt | cut -c1-2500 | grep -n -i -E "habituation|slice|registr|normal|300|univariate|first and last|insula|threshold|TABLE|voxels|noise|non-respond|filter|dilat|motion|erode|permut|Table [123]|open" | cut -c1-900
```

**Agent calls Bash**

```bash
python3 -c "import numba,SimpleITK,scipy,nibabel;print('ok')"; python3 -c "import sklearn" ; python3 -I - <<'E'
import json,base64,os
n=json.load(open('reproduce_burleigh_2023.ipynb'));T=os.environ['TMPDIR']
for i in (7,70,114,116,118):
    k=0
    for o in n['cells'][i].get('outputs',[]):
        p=o.get('data',{}).get('image/png')
        if p: open(f'{T}/c{i}_{k}.png','wb').write(base64.b64decode(p));k+=1;print(f'{T}/c{i}_{k-1}.png')
E
```

```
{'data': {'dataset': {'snapshots': [{'tag': '1.0.0', 'created': '2023-01-09T01:08:04.000Z'}, {'tag': '1.0.1', 'created': '2023-01-16T18:35:19.000Z'}, {'tag': '1.0.2', 'created': '2023-01-17T15:51:36.000Z'}, {'tag': '1.0.3', 'created': '2023-01-17T15:52:41.000Z'}, {'tag': '1.0.4', 'created': '2023-01-17T15:54:17.000Z'}]}}, 'extensions': {'openneuro': {'version': '5.14.0'}}}
1 .datalad/config
1 .gitattributes
1 CHANGES
1 README
1 dataset_description.json
1 participants.tsv
32 sub-X/anat/sub-X_T1w.json
32 sub-X/anat/sub-X_T1w.nii.gz
192 sub-X/func/sub-X_task-ImAcq_acq-hab_run-N_bold.json
192 sub-X/func/sub-X_task-ImAcq_acq-hab_run-N_bold.nii.gz
192 sub-X/func/sub-X_task-ImAcq_acq-task_run-N_bold.json
192 sub-X/func/sub-X_task-ImAcq_acq-task_run-N_bold.nii.gz
192 sub-X/func/sub-X_task-ImAcq_run-N_events.tsv
167 sub-X/func/sub-X_task-ImAcq_run-N_recording-scr_physio.json
167 sub-X/func/sub-X_task-ImAcq_run-N_recording-scr_physio.tsv.gz
192 sub-X/func/sub-X_task-VisAcq_acq-hab_run-N_bold.json
192 sub-X/func/sub-X_task-VisAcq_acq-hab_run-N_bold.nii.gz
192 sub-X/func/sub-X_task-VisAcq_acq-task_run-N_bold.json
192 sub-X/func/sub-X_task-VisAcq_acq-task_run-N_bold.nii.gz
[... 87 more lines not kept]
```

Result: not kept, because it reads the paper's text.

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numba,SimpleITK,scipy,nibabel;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numba'
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import sklearn
ModuleNotFoundError: No module named 'sklearn'
/tmp/claude-1001/c7_0.png
/tmp/claude-1001/c70_0.png
/tmp/claude-1001/c114_0.png
/tmp/claude-1001/c116_0.png
/tmp/claude-1001/c118_0.png
```

**Agent calls Bash**

```bash
cat > $TMPDIR/v/seq.py <<'E'
import json,urllib.request,collections
from concurrent.futures import ThreadPoolExecutor
H={"Content-Type":"application/json","User-Agent":"research-client"}
q='{snapshot(datasetId:"ds004393",tag:"1.0.4"){files(recursive:true){filename urls}}}'
F={f["filename"]:f["urls"][0] for f in json.load(urllib.request.urlopen(urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),H)))["data"]["snapshot"]["files"] if f["urls"]}
ev=sorted(n for n in F if n.endswith("events.tsv"))
g=lambda n:urllib.request.urlopen(urllib.request.Request(F[n],headers={"User-Agent":"research-client"}),timeout=60).read().decode()
with ThreadPoolExecutor(8) as ex: T=list(ex.map(g,ev))
S=collections.defaultdict(str);on=collections.defaultdict(list)
for n,t in zip(ev,T):
    r=[l.split("\t") for l in t.split("\n")[1:] if l.strip()]
    k=(n[4:6],"Im" if "ImAcq" in n else "Vis"); S[k]+="".join(x[2].strip() for x in r)+"|"; on[len(r)].append([round(float(x[0]),1) for x in r])
G=collections.defaultdict(list)
for k,s in S.items():G[s].append(k)
for s,k in sorted(G.items(),key=lambda x:(len(x[0]),x[1])):print(len(s),k)
for k,v in on.items():print(k,"onset spread per trial",[(min(c),max(c)) for c in zip(*v)])
E
python3 -I $TMPDIR/v/seq.py
python3 -m pip install -q --target $TMPDIR/lib numba SimpleITK scikit-learn nibabel scipy pandas 2>&1 | tail -3
sed -n 173,620p paper/*.txt | cut -c1-700
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c70_0.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c118_0.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent**

The habituation trial codes can't be reliably recovered from other people's files. I'm now testing the helper functions on synthetic data.

**Agent calls Bash**

```bash
cat > $TMPDIR/v/t.py <<'E'
import sys,os
sys.path[:0]=[os.environ['TMPDIR']+'/lib',os.getcwd()]
import numpy as np,time
t0=time.time()
import burleigh as b, feat_lite as fl
from scipy import stats, ndimage as ndi
from sklearn.svm import SVC
rng=np.random.default_rng(0)
# SVM
dis=0;n=0
for k in range(200):
    y=rng.permutation(np.r_[np.ones(12),-np.ones(12)]);X=rng.normal(size=(24,300))+.05*y[:,None];Xt=rng.normal(size=(24,300))
    K,Kt,C=b.kernels(X,Xt);w,o=b._svm(K,y,C);m=SVC(kernel='linear',C=C).fit(X,y)
    dis+=((Kt@w+o>0)!=(m.decision_function(Xt)>0)).sum();n+=24
print('SVM sign disagreements with libsvm',dis,'of',n)
# null calibration of crossclassify
ps=[]
for r in range(40):
    y=np.r_[np.ones(12),-np.ones(12)]
    pairs=[((rng.normal(size=(24,50)),y),(rng.normal(size=(24,50)),y)) for _ in range(24)]
    ps.append(b.crossclassify(pairs,rng,permutations=500)['p'])
print('null crossclassify: mean p %.2f, share<.05 %.3f'%(np.mean(ps),np.mean(np.array(ps)<.05)))
# ANOVA / BF
print('bf10 t=6.11,n=27',b.bf10(6.1062,27),'t=1.17',1/b.bf10(1.17,27))
# regressor
x=fl.regressor([20],4.,40);print('HRF peak volume time',(np.argmax(x)+.5)*2-20,'s after onset')
# group mean: null z and power vs t
Y=rng.normal(size=(28,20000))*1.0;S=np.full_like(Y,.5)*rng.uniform(.7,1.3,size=Y.shape);Y2=Y+rng.normal(size=Y.shape)*np.sqrt(S)
for o in(False,True):
    z,res,sh=fl.group_mean(Y2,S,o);print('outliers',o,'null P(z>2.3)=%.4f (nominal .0107) sd z %.3f share %.4f'%((z>2.3).mean(),z.std(),sh))
t=Y2.mean(0)/(Y2.std(0,ddof=1)/28**.5);zt=stats.norm.isf(stats.t.sf(t,27));print('corr with t->z',np.corrcoef(z,zt)[0,1])
# cluster FWE on smooth null
m=np.ones((40,40,40),bool);hit=0;N=60
for r in range(N):
    Z=np.stack([ndi.gaussian_filter(rng.normal(size=(56,56,56)),3)[8:48,8:48,8:48] for _ in range(20)]);Z/=Z.std()
    Yv=Z[:,m];tt=Yv.mean(0)/(Yv.std(0,ddof=1)/20**.5);zz=stats.norm.isf(stats.t.sf(tt,19));rs=(Yv-Yv.mean(0))/Yv.std(0)
    cl,k,f=fl.clusters(zz,rs,m,np.eye(4));hit+=any(c['p']<.05 for c in cl)
    if time.time()-t0>150:N=r+1;break
print('cluster FWE smooth null (FWHM 7.1 vox): %d/%d; fwhm est'%(hit,N),f.round(2))
H=fl.highpass_matrix(109,25);print('highpass removes line',np.abs(H@np.arange(109.)).max())
print('secs',time.time()-t0)
E
NUMBA_CACHE_DIR=$TMPDIR/nb timeout 280 python3 $TMPDIR/v/t.py 2>&1 | tail -30
```

**Agent calls Bash**

```bash
cat > $TMPDIR/v/js.py <<'E'
import json,urllib.request,collections
from concurrent.futures import ThreadPoolExecutor
H={"Content-Type":"application/json","User-Agent":"research-client"}
q='{snapshot(datasetId:"ds004393",tag:"1.0.4"){files(recursive:true){filename urls}}}'
F={f["filename"]:f["urls"][0] for f in json.load(urllib.request.urlopen(urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),H)))["data"]["snapshot"]["files"] if f["urls"]}
js=sorted(n for n in F if n.endswith("run-01_bold.json"))
with ThreadPoolExecutor(8) as ex: T=list(ex.map(lambda n:json.loads(urllib.request.urlopen(urllib.request.Request(F[n],headers={"User-Agent":"research-client"}),timeout=60).read()),js))
k=collections.Counter(x for t in T for x in t);print(len(T),[x for x in k if 'lice' in x.lower() or 'ultiband' in x.lower()])
for n,t in zip(js,T):
    if 'acq-task' in n: print(n[:6],n.split('task-')[1][:6],t.get("ProtocolName"),t.get("AcquisitionTime"))
E
python3 -I $TMPDIR/v/js.py
```

**Agent calls Bash**

```bash
grep -n -i -E "amygdala.{0,200}(300|large|signal)|support vector|PyMVPA" paper/*.txt | cut -c1-2600; sed -n 51,57p paper/*.txt; curl -s -A research-client "https://neurovault.org/api/images/437564/?format=json" | head -c 1800; python3 -I - <<'E'
import zipfile,re
t=zipfile.ZipFile('paper/10.1093-scan-nsac063.supp-scan-22-022-File013.docx').read('word/document.xml').decode()
t=re.sub(r'<[^>]+>','',re.sub(r'</w:p>','\n',t))
for l in t.split('\n'):
    if re.search('SCR|order|exclu|non-resp|noise|filter',l): print('*',l[:500])
E
```

```
SVM sign disagreements with libsvm 1 of 4800
null crossclassify: mean p 0.50, share<.05 0.025
bf10 t=6.11,n=27 9968.370574224684 t=1.17 2.650805691309222
HRF peak volume time 7.0 s after onset
outliers False null P(z>2.3)=0.0117 (nominal .0107) sd z 0.999 share 0.0000
outliers True null P(z>2.3)=0.0117 (nominal .0107) sd z 1.000 share 0.0010
corr with t->z 0.9977174117051802
cluster FWE smooth null (FWHM 7.1 vox): 3/60; fwhm est [6.87 6.95 6.92]
highpass removes line 1.176836406102666e-13
secs 15.316270351409912
```

```
128 []
sub-01 ImAcq_ SET_1_TASK_fMRI_1 12:05:45.000000
sub-01 VisAcq SET_2_TASK_fMRI_1 12:52:36.000000
sub-02 ImAcq_ SET_1_TASK_fMRI_1 13:17:56.000000
sub-02 VisAcq SET_2_TASK_fMRI_1 14:06:44.000000
sub-03 ImAcq_ SET_1_TASK_fMRI_1 13:38:20.000000
sub-03 VisAcq SET_2_TASK_fMRI_1 14:24:37.000000
sub-04 ImAcq_ SET_1_TASK_fMRI_1 09:12:41.000000
sub-04 VisAcq SET_2_TASK_fMRI_1 09:59:20.000000
sub-05 ImAcq_ SET_1_TASK_fMRI_1 13:25:1.000000
sub-05 VisAcq SET_2_TASK_fMRI_1 14:15:43.000000
sub-06 ImAcq_ SET_1_TASK_fMRI_1 14:05:59.000000
sub-06 VisAcq SET_2_TASK_fMRI_1 13:19:45.000000
sub-07 ImAcq_ SET_1_TASK_fMRI_1 13:50:55.000000
sub-07 VisAcq SET_2_TASK_fMRI_1 13:03:26.000000
sub-08 ImAcq_ SET_1_TASK_fMRI_1 14:03:40.000000
sub-08 VisAcq SET_2_TASK_fMRI_1 13:11:14.000000
sub-09 ImAcq_ SET_1_TASK_fMRI_1 13:48:20.000000
sub-09 VisAcq SET_2_TASK_fMRI_1 13:01:53.000000
sub-10 ImAcq_ SET_1_TASK_fMRI_1 12:57:23.000000
[... 45 more lines not kept]
```

Result: the fetched text is not kept.

**Agent**

## Verifier report, round 1: burleigh-2023 (ds004393 v1.0.4)

My tally over the 55 claims in the claims file is 38 reproduced, 3 partially reproduced, 11 not reproduced and 3 blocked.

"(A)" marks an outcome that rests on an assumption, because readings differ or because of the SCR filter. All SCR outcomes are (A).

### A. Outcomes

**Ratings** (27 people; cells 24–68)

| Claim | Outcome | Reason |
|---|---|---|
| fear-three-way-interaction | reproduced | F(1,26)=7.24, p=.012; all 31: p=.004. Conditioned differences 2.70 and 2.04, against 1.44 and 1.30. |
| fear-percept-by-phase | reproduced | F=17.56, p=.0003; all 31: p<.001. Direction correct. |
| fear-cs-main-effect | reproduced | F=39.90, p<.001; same in all 31. |
| fear-imagery-acquisition | reproduced | t=6.11; means 4.52 and 1.81. |
| fear-visual-acquisition | reproduced | t=4.79; means 3.93 and 1.89. |
| fear-imagery-to-view-generalization | reproduced | t=3.54; means 2.81 and 1.37. |
| fear-view-to-imagery-generalization | reproduced | t=3.51; means 3.15 and 1.85. |
| fear-visual-phase-view-vs-imagine | reproduced | p=.0523 in the 27, who decide. All 31 give p=.019. |
| fear-imagery-phase-imagine-above-view | reproduced | p=.0003 and .025; both also hold in all 31. |
| fear-viewed-stimuli-between-phases | reproduced | p=.045 and .020; both also hold in all 31. |
| fear-imagined-csplus-between-phases | reproduced | p=.004; all 31: p=.0006. |
| fear-generalized-csminus | reproduced (A) | p=.030 in the 27, p=.078 in all 31. The readings differ, so R1 (a) decides. |
| fear-other-pairs-not-different | reproduced | Five pairs, smallest p=.16. |
| fear-full-sample | reproduced | Three effects p≤.004; the other three are .107, .363 and .968. |
| fear-no-order-effect | reproduced | Eight terms, smallest p=.052. All 31 give .0496 for order x percept (shown only). |
| fear-bayes-acquisition | reproduced | 9968.59 and 429.75. |
| fear-bayes-generalization | reproduced | 23.59 and 22.02. |
| effort-interaction | reproduced | F=8.16, p=.008; all 31: p=.019. Direction correct. |
| effort-pairs-not-different | reproduced | Six pairs, smallest p=.056. |
| vividness-no-effects | reproduced | p=.82, .71 and .57. |
| vividness-robust | reproduced | Medians 6, 6, 5, 5. |

**SCR** (1 Hz low-pass; 21–23 people instead of 27; cells 70–98)

| Claim | Outcome | Reason |
|---|---|---|
| scr-three-way-interaction | reproduced (A) | p=.0185 in the main reading. S1 (b) fails (p=.37), so the main reading decides. |
| scr-percept-by-phase | reproduced (A) | p=.0045. S1 (b) fails (p=.18). |
| scr-cs-main-effect | reproduced (A) | p=.004; holds in all readings. |
| scr-imagery-acquisition | partially_reproduced (A) | The test holds in all readings (p=.015–.047). No S1–S3 reading puts both means in tolerance. |
| scr-visual-acquisition | reproduced (A) | The test holds in all readings. S3 (b) means .425 and .210 are within .36±.067 and .20±.033, the first only just. |
| scr-no-imagery-to-view-generalization | not_reproduced (A) | Main p=.045, a marginal result. |
| scr-no-view-to-imagery-generalization | reproduced (A) | p=.79. |
| scr-conditioned-above-generalized-within-phase | partially_reproduced (A) | Visual phase p=.002; imagery phase p=.13. Same split in every reading. |
| scr-imagined-csplus-between-phases | reproduced (A) | p=.006. S1 (b) fails (p=.11). |
| scr-other-pairs-not-different | reproduced (A) | Nine pairs, smallest p=.089. |
| scr-no-order-effect | reproduced (A) | Smallest p=.13. |
| scr-bayes-acquisition | not_reproduced (A) | Main BF10 is 1.94 (below 3) and 9.57. No reading has both in tolerance. |
| scr-bayes-generalization | not_reproduced (A) | Main BF01 is 0.70 (below 1) and 4.34. No reading has both in tolerance. |

**Imaging** (28 people in the imagery phase, 26 in the visual phase, 24 in both; cells 102–122)

| Claim | Outcome | Reason |
|---|---|---|
| roi-imagery-acquisition | reproduced | 224 voxels, z 3.37, P=.004; significant under F1–F3. |
| roi-visual-acquisition | reproduced (A) | 133 voxels, z 3.18. Brief events (F1 b) give no voxel above 2.3. |
| roi-imagery-to-view-generalization | not_reproduced (A) | Main model has no voxel above 2.3 (highest z 1.59). Motion regressors (F2 b) give 154 voxels. |
| roi-view-to-imagery-generalization | not_reproduced | No voxel above 2.3 in any reading. |
| roi-no-csminus-above-csplus | reproduced | No cluster in any of the four contrasts, in any reading. |
| wholebrain-imagery-acquisition | reproduced | One cluster holds right insula, operculum and IFG in every reading. The nearest maximum is 4 mm from the printed peak. |
| wholebrain-imagery-csminus-precentral | reproduced (A) | 1532 voxels, 153 of them left precentral. F1 (b) has none (P=.08). |
| wholebrain-visual-acquisition | partially_reproduced (A) | dACC/dmPFC and right insula found; left insula and both parietal regions not. F1 (b) finds none, F2 (b) finds four of five. |
| wholebrain-visual-no-csminus | reproduced | Largest cluster 405 voxels, P=.64. |
| no-difference-visual-vs-imagery-acquisition | reproduced | No cluster in either direction (n=24). |

**MVPA** (chance 50% in the paper's Figure 7; notebook null means 49.97–50.02%; cells 126–140)

| Claim | Outcome | Reason |
|---|---|---|
| mvpa-ain-imagery-to-visual-acquisition | not_reproduced (A) | 53.47%, P=.066. M2 (c) gives P=.020. |
| mvpa-ain-visual-to-imagery-acquisition | not_reproduced | 52.08%, P=.20; no reading below .05. |
| mvpa-ain-no-imagery-to-view-generalization | not_reproduced | 53.72%, P=.026 (.026–.035 over seeds). The main model alone decides; M2 (b) and (c) give P>.2. |
| mvpa-ain-no-view-to-imagery-generalization | reproduced | 51.28%, P=.29. M2 (b) gives .042 (shown only). |
| mvpa-amygdala-imagery-to-visual-acquisition | not_reproduced | 50.17%, P=.48; no reading significant. |
| mvpa-amygdala-no-visual-to-imagery-acquisition | reproduced | 51.74%, P=.21. |
| mvpa-amygdala-imagery-to-view-generalization | not_reproduced | 50.30%, P=.45; no reading significant. |
| mvpa-amygdala-view-to-imagery-generalization | not_reproduced | 48.88%, P=.73; no reading significant. |

**Blocked**

| Claim | Outcome | Reason |
|---|---|---|
| habituation-imagery-conjunction | blocked (data_missing) | I confirmed in the archive that no events file is named for habituation. Only eight analysed person-phases have 8-trial files: imagery 29, 30, 31; visual 24, 26, 28, 31, 32. Only sub-31 has both phases. |
| visual-cortex-imagery-phase | blocked (data_missing) | The ROI depends on the conjunction. The acquisition data exist, but the paper's ROI does not. |
| visual-cortex-visual-phase | blocked (data_missing) | Same reason. |

**Could any blocked part be tested?** Only as a token map of 3 and 5 people, which is not the paper's test.
- Onsets are identical in all 54 eight-trial files, so only the trial types are missing for the other people.
- Some habituation orders are shared between people (30 and 31 imagery; 31 and 32 visual; 26 visual and 29 imagery).
- Sharing cannot be used to fill the gaps. Sub-26 and sub-28 share an imagery acquisition order but have different visual habituation orders.

### B. Problems

1. **[affects a conclusion] SCR filter is the author's own choice** (cells 70–72, `scr_run`). The claims file makes the unfiltered signal the main reading. The notebook replaces it with a 1 Hz low-pass and says so.
   - Dropping the unfiltered reading is well supported: the peak measure correlates with noise at r=.99, and condition means are about 1.0 against the paper's 0.18–0.38.
   - The cutoff has no source, and the notebook says 10 ms means come closer to the printed means.
   - scr-three-way-interaction: unfiltered p=.22.
   - scr-no-imagery-to-view-generalization: unfiltered p=.09; 10 ms and 5 Hz p<.04.
   - scr-imagined-csplus-between-phases: 10 ms p=.057, unfiltered p=1.0.
   - scr-bayes-acquisition: 10 ms gives 3.70 and 6.44, which would be partial.
   - scr-bayes-generalization: unfiltered gives 1.21 and 1.47, which would be partial.

2. **[affects a conclusion] Smaller samples than the paper.** SCR has 23, 22 and 21 people (imagery, visual, both) against 27. Imaging has 28, 26 and 24 against 31. The cause is missing files, not the author. Non-significant results, including the "reproduced" claims of absence, are weaker evidence than in the paper.

3. **[affects a conclusion] MVPA results near threshold are fragile** (cells 123, 126, 130).
   - Cell 123 says earlier pipeline versions moved mean accuracy by up to 1.5 points.
   - The two aIn results trained on imagery sit 0.2 and 0.6 points from the 95th percentile of their nulls.
   - Its statement that no outcome changed is not shown in any output.

4. **[affects a conclusion] Univariate outcomes depend on open model details** (cells 104, 106, 116, 118). The rule was applied as written, but these four outcomes should carry the assumption mark: roi-visual-acquisition, roi-imagery-to-view-generalization, wholebrain-imagery-csminus-precentral and wholebrain-visual-acquisition.

5. **[does not affect a conclusion, as far as can be seen] FSL steps are re-implemented or omitted** (`feat_lite.py`).
   - There is no slice-timing correction. I checked the run-01 BOLD sidecars of all 32 people (128 files) and none gives slice timing.
   - Registration goes straight from EPI to the template. I tested five T1 files: four return 404, and sub-23's is only 84 kB.
   - BET, MCFLIRT, FLIRT, SUSAN and FLAME are replaced by substitutes. This is stated and reasonable, but never compared with FSL on real data.

6. **[does not affect a conclusion] Departure from F4 in the visual phase** (`set_aside`, cell 13). The claims file sets aside view CS- trials; the code sets aside imagine CS- trials. The files force this: code 5 occurs four times per run. The occipital response confirms the label (0.86% for code 4, 0.19% for code 5). The paper's description and the data disagree, and trial numbers stay equal.

7. **[does not affect a conclusion] The 27 people were found by fitting Table S2** (cell 21), not from SCR quality as R1 (a) describes. The match is unique (32 of 32 values, next best 22). Agreement with the printed rating means is therefore partly built in. The F, t, order and Bayes results do not enter the fit directly, and they also match.

8. **[does not affect a conclusion] The printed left aIn peak (-62, 6, 6) is outside the group mask** (cell 118). Matching rule (a) could only succeed through a nearby maximum. Rule (b) was still available and found nothing.

9. **[does not affect a conclusion] `RECOVERED` is hard-coded.** The claimed 72-of-72 trigger match is not printed, and the triggers cannot separate view from imagine. It is used only in "shown" rows.

10. **[does not affect a conclusion] The M5 variant differs from the claims file.** It samples the ROI on a 3.5 mm standard-space grid, not in each person's functional space. It is shown only.

11. **[does not affect a conclusion] The blocked-claims text omits the fixed onsets and shared orders** described in section A.

**Checks that passed**
- The SVM agrees with libsvm on 4799 of 4800 test signs.
- The cross-classification null is calibrated: mean P is .50 on null data.
- The group z has a null rate of .0117 against a nominal .0107.
- Cluster correction gave 3 false positives in 60 smooth null maps.
- The Bayes factor function returns the paper's values from its t values.
- I found no leakage: amygdala voxels are chosen from training trials only.
- The NeuroVault image is labelled as the experiment 1 overlap. Its right aIn cluster has 304 voxels and contains all five Table 1 peaks.
- I found no misreading of the paper in the claims file that changes an outcome. F4 follows the paper, which the data contradict.

### C. What I could not check

- **Preprocessing quality per person.** Only Dice (0.892–0.943) and motion summaries are printed. Registered mean EPI outlines for each person, especially around the insula and amygdala, would allow it.
- **Agreement with FSL.** One person's run through FEAT, compared with `process`, would show it.
- **Source of the SCR noise, and the two non-responders and two noisy recordings.** A spectrum and a per-person table of shock responses and noise would test R1 (a) independently. Sub-28 has no SCR file, so its exclusion cannot be checked at all.
- **The "no outcome changed" statement in cell 123.** A table of accuracies and P values from the earlier versions is needed.
- **The recovered sets.** A printed trigger match for sub-26 and sub-29, with occipital view-against-imagine responses, is needed.
- **Scope of my own checks.** I did not re-run the notebook or download any BOLD or SCR data. I read the file list, the README and CHANGES files, the small events files and the run-01 BOLD sidecars. The main figures of the paper were not available.

## End of run

16 turns, 3 minutes, $2.04 at API prices, result: success.
