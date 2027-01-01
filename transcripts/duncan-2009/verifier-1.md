# duncan-2009 · verifier-1 · run 52837250433

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
find . -type f -size +0 | head -100; wc -c $(find . -name "*.ipynb" -o -name "*.py" -o -name "*.yaml" -o -name "*.md" -o -name "*.txt" | grep -v '^./\.')
```

```
./localiser.py
./paper/10.1016-j.neuroimage.2009.03.014.txt
./duncan-2009.yaml
./reproduce_duncan_2009.ipynb
 56273 ./localiser.py
 48439 ./paper/10.1016-j.neuroimage.2009.03.014.txt
 45756 ./duncan-2009.yaml
247445 ./reproduce_duncan_2009.ipynb
     0 ./pnpm-lock.yaml
397913 total
```

**Agent calls Bash**

```bash
cat duncan-2009.yaml
```

```
<persisted-output>
Output too large (44.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ed4a56ea-4ce6-4d86-a89f-fcd1d3c10ea7/tool-results/blf7p1p6z.txt

Preview (first 2KB):
# Claims for Duncan et al. (2009), "Consistency and variability in
# functional localisers", NeuroImage, doi:10.1016/j.neuroimage.2009.03.014.
#
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md.
#
# Text read: the full text as served by PubMed Central (PMC2686646, JATS flattened), with the
# Methods, Tables 1 to 3 and all figure legends. The text cites no supplement. No PDF was
# supplied and the figure images could not be fetched, so what only the images show was not
# read: the bar heights of Figure 2D and which pairs carry its asterisk, and in Figure 3 the
# mean ratios at Z > 2.3 and Z > 3.09 and the white numbers of included subjects. No claim
# gives a value for these. The dataset was not looked at beyond its title on OpenNeuro, "Word
# and object processing".
#
# Code: the paper links no analysis code. It names FSL 4.0 and Freesurfer, third-party tools.
# None was read, so nothing below is settled by code.
[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat localiser.py
```

```
<persisted-output>
Output too large (55KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ed4a56ea-4ce6-4d86-a89f-fcd1d3c10ea7/tool-results/bil8rbtzc.txt

Preview (first 2KB):
"""Loading and analysis of OPENNEURO:ds000107 (snapshot 00001) for Duncan et al. (2009).

FSL 4.0, which the paper used, cannot be installed from a Python lock file, so its steps are written
here after the publications the paper cites and FSL's documentation. Each parameter's source is given
where it is set: M1 to M7 are the shared methods in the opening comment of claims/duncan-2009.yaml
(which cite the paper); "standard choice" marks a detail that the paper leaves open and that is not
expected to change an outcome; the open details that could change one are run under every reading.

Nothing is written to disk except the small temporary transform files ANTs makes itself.
"""
import gzip
import hashlib
import io
import os
import struct
import time
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_duncan_2009.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n=== [{i}] {c['cell_type']} ec={c.get('execution_count')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain') or o.get('traceback','')
        print('--- out',o['output_type'],list(o.get('data',{})));print(''.join(t))
E
wc $TMPDIR/nb.txt; echo $TMPDIR; head -c 45000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (44KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/ed4a56ea-4ce6-4d86-a89f-fcd1d3c10ea7/tool-results/boppk3efa.txt

Preview (first 2KB):
 1408 11108 85653 /tmp/claude-1001/nb.txt
/tmp/claude-1001

=== [0] markdown ec=None
# Reproducing Duncan et al. (2009) from OPENNEURO:ds000107

Paper. Duncan KJ, Pattamadilok C, Knierim I, Devlin JT (2009). Consistency and variability in functional
localisers. *NeuroImage* 46, 1018 to 1026.
[doi:10.1016/j.neuroimage.2009.03.014](https://doi.org/10.1016/j.neuroimage.2009.03.014). The claims file was
written from the full text served by PubMed Central (PMC2686646).

Dataset. [OPENNEURO:ds000107](https://openneuro.org/datasets/ds000107/versions/00001), snapshot 00001,
[doi:10.18112/openneuro.ds000107.v00001](https://doi.org/10.18112/openneuro.ds000107.v00001). The paper predates
the archive and cites no version. 00001 is the newest snapshot; the only other one has a hash for a tag
(58054c33cce88d000ca33620) and was made three minutes earlier. Every file is read from the address the
archive's API gives for this snapshot and checked against the checksum in its `id`; the ids are printed below.
[... 15 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "duncan-2009.yaml"
}
```

```
1	# Claims for Duncan et al. (2009), "Consistency and variability in
2	# functional localisers", NeuroImage, doi:10.1016/j.neuroimage.2009.03.014.
3	#
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the full text as served by PubMed Central (PMC2686646, JATS flattened), with the
8	# Methods, Tables 1 to 3 and all figure legends. The text cites no supplement. No PDF was
9	# supplied and the figure images could not be fetched, so what only the images show was not
10	# read: the bar heights of Figure 2D and which pairs carry its asterisk, and in Figure 3 the
11	# mean ratios at Z > 2.3 and Z > 3.09 and the white numbers of included subjects. No claim
12	# gives a value for these. The dataset was not looked at beyond its title on OpenNeuro, "Word
13	# and object processing".
14	#
15	# Code: the paper links no analysis code. It names FSL 4.0 and Freesurfer, third-party tools.
16	# None was read, so nothing below is settled by code.
17	#
18	# Data the paper used
19	# - 45 healthy, right-handed, monolingual English speakers (23 M, 22 F; 19 to 38 years, mean 25).
20	#   The paper reports no exclusions from the imaging analyses. If the dataset holds another
[... 764 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.neuroimage.2009.03.014.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "localiser.py"
}
```

```
1	"""Loading and analysis of OPENNEURO:ds000107 (snapshot 00001) for Duncan et al. (2009).
2	
3	FSL 4.0, which the paper used, cannot be installed from a Python lock file, so its steps are written
4	here after the publications the paper cites and FSL's documentation. Each parameter's source is given
5	where it is set: M1 to M7 are the shared methods in the opening comment of claims/duncan-2009.yaml
6	(which cite the paper); "standard choice" marks a detail that the paper leaves open and that is not
7	expected to change an outcome; the open details that could change one are run under every reading.
8	
9	Nothing is written to disk except the small temporary transform files ANTs makes itself.
10	"""
11	import gzip
12	import hashlib
13	import io
14	import os
15	import struct
16	import time
17	import zlib
18	from concurrent.futures import ProcessPoolExecutor
19	
20	os.environ.setdefault("ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS", "1")
[... 1109 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 700,
 "allow_large": true
}
```

```
1	
2	=== [0] markdown ec=None
3	# Reproducing Duncan et al. (2009) from OPENNEURO:ds000107
4	
5	Paper. Duncan KJ, Pattamadilok C, Knierim I, Devlin JT (2009). Consistency and variability in functional
6	localisers. *NeuroImage* 46, 1018 to 1026.
7	[doi:10.1016/j.neuroimage.2009.03.014](https://doi.org/10.1016/j.neuroimage.2009.03.014). The claims file was
8	written from the full text served by PubMed Central (PMC2686646).
9	
10	Dataset. [OPENNEURO:ds000107](https://openneuro.org/datasets/ds000107/versions/00001), snapshot 00001,
11	[doi:10.18112/openneuro.ds000107.v00001](https://doi.org/10.18112/openneuro.ds000107.v00001). The paper predates
12	the archive and cites no version. 00001 is the newest snapshot; the only other one has a hash for a tag
13	(58054c33cce88d000ca33620) and was made three minutes earlier. Every file is read from the address the
14	archive's API gives for this snapshot and checked against the checksum in its `id`; the ids are printed below.
15	
16	What is tested. 49 subjects, two localiser runs and one T1 scan each; the paper reports 45 subjects.
17	
18	Method. The paper used FSL 4.0, which cannot be installed from a Python lock file. Its steps are written out
19	in `localiser.py`: discard two images, realign, smooth at 6 mm, prewhitened GLM with a double gamma response and
20	motion covariates, 12-DOF affine to the MNI-152 template, fixed effects over runs, FLAME stage 1 over subjects.
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 701,
 "allow_large": true
}
```

```
701	  45 subjects with responses: reproduced [-39.  , -51.  , -17.  ,   8.17]
702	  ordinary least squares: reproduced [-43. , -51. , -15. ,   8.4]
703	
704	
705	=== [38] markdown ec=None
706	### group-objects-ventral-peak
707	
708	> At the group level, objects relative to scrambled objects also activate the ventral occipito-temporal region, with a peak at MNI (-40, -58, -20), Z = 7.9.
709	
710	Results, Group effects, paragraph 1; Figure 2B and 2D.
711	
712	=== [39] code ec=20
713	print("Peak x, y, z (mm) and Z")
714	summary("group-objects-ventral-peak")
715	--- out stream []
716	Peak x, y, z (mm) and Z
717	ADOPTED: partially_reproduced [-39.  , -48.  , -19.  ,   9.54]
718	  partially_reproduced: 24 readings, values from [-39.  , -48.  , -20.  ,   9.47] to [-38.  , -46.  , -18.  ,   9.69]
719	  45 subjects with responses: partially_reproduced [-39.  , -48.  , -19.  ,   9.08]
720	  ordinary least squares: partially_reproduced [-39.  , -47.  , -19.  ,   9.49]
[... 689 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -c "
import importlib
for m in 'nibabel numpy scipy pandas requests ants statsmodels'.split():
    try: print(m, importlib.import_module(m).__version__)
    except Exception as e: print(m,'ERR',e)"
cat > $TMPDIR/q.py <<'E'
import json,urllib.request,collections
q='query{dataset(id:"ds000107"){snapshots{tag created}} snapshot(datasetId:"ds000107",tag:"00001"){readme description{Name} files(recursive:true){filename size id directory}}}'
r=urllib.request.Request("https://openneuro.org/crn/graphql",json.dumps({"query":q}).encode(),{"Content-Type":"application/json","User-Agent":"generic-client"})
d=json.load(urllib.request.urlopen(r,timeout=120)); print(d.get("errors")); d=d["data"]
print(d["dataset"]); s=d["snapshot"]; print(s["readme"],s["description"])
f=[x for x in s["files"] if not x["directory"]]
print(len(f)); print([x["filename"] for x in f if not x["filename"].startswith("sub-")])
print(collections.Counter(x["filename"].split("_")[-1] for x in f if x["filename"].startswith("sub-")))
t={}
for x in f: t.setdefault(x["id"],[]).append(x["filename"])
print("dups",[v for v in t.values() if len(v)>1][:10])
E
python3 -I $TMPDIR/q.py
curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-fsaverage/&max-keys=400" | grep -o '<Key>[^<]*' | grep -iE 'destrieux|a2009|atlas|annot' | head -20
curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-MNI152NLin6Asym/&max-keys=600" | grep -o '<Key>[^<]*' | grep -iE 'destrieux|a2009' | head
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://templateflow.s3.amazonaws.com/?prefix=tpl-fsaverage/&max-keys=1000" | grep -o '<Key>[^<]*' | grep -E 'Destrieux.*(gii|label)|den-164k_(white|pial|midthickness|sulc)' | head -20
cd $TMPDIR && python3 -m venv v 2>&1 | tail -2; ./v/bin/pip -q install numpy scipy pandas nibabel requests statsmodels 2>&1 | tail -3; ./v/bin/python -c "import nibabel,scipy;print(nibabel.__version__,scipy.__version__)"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; W=
cat > film.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np,pandas as pd,localiser as L
rows=[];t=0;o=[[0,1,2,3],[2,0,3,1],[3,2,1,0],[1,3,0,2],[0,2,1,3],[3,1,0,2]]
for b in o:
    for c in b:
        for k in range(16): rows.append((t,L.CONDITIONS[c]));t+=1.02
    t+=16
ev=pd.DataFrame(rows,columns=['onset','condition']);print('dur',t)
n=163;X=L.design(ev,n+2);C=np.array(list(L.CONTRASTS.values()),float);rng=np.random.default_rng(1)
for rho in (0,.2,.4):
    e=rng.normal(size=(4000,n+50))
    for i in range(1,n+50): e[:,i]+=rho*e[:,i-1]
    for nm,H in (('none',np.eye(n)),('hp100',L.highpass_matrix(n))):
        b,v,d=L.film(e[:,50:]@H.T,H@X,np.ones((20,20,10),bool),C)
        z=L.t_to_z(b/np.sqrt(v),d);print(rho,nm,'SD z',dict(zip(L.CONTRASTS,z.std(0).round(3))),'P>3.09',(z>3.09).mean())
E
cat > hi.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np,localiser as L
from scipy import stats,ndimage
for t,d in ((2.,30),(-3.,48),(12.,150)):
    print('t2z',t,d,L.t_to_z(t,d),np.sign(t)*stats.norm.isf(stats.t.sf(abs(t),d)))
r=np.random.default_rng(2)
v=r.chisquare(20,(49,5000))/20
for s in (0,1.,4.):
    c=r.normal(size=v.shape)*np.sqrt(v+s); m,z=L.flame1(c,v); print('flame null, between var',s,'sd z',z.std().round(3),'P>1.64',(z>1.64).mean(), 'OLS',L.ols_group(c)[1].std().round(3))
m,z=L.flame1(r.normal(size=v.shape)*np.sqrt(v+1)+1,v);print('flame mean',m.mean(),z.mean())
print('fe',L.fixed_effects(np.array([1.,3.]),np.array([1.,1.]),10))
# contiguous
z=np.zeros(L.ROI_SHAPE);z[5:9,10:30,10]=4;z[6,12,10]=6;z[20:24,30:34,20]=5
M=np.ones(z.size,bool)
for q in L.M7_READINGS:
    a=L.contiguous(z.ravel(),M,3.09,q[0],1,q[2],q[1]);p=L.ROI_XYZ[a];pk=L.ROI_XYZ[z.ravel().argmax()]
    print(q,a.sum(),np.linalg.norm(p-pk,axis=1).max())
a=np.array([1,1,0,0],bool);b=np.array([0,1,1,0],bool);print('R',L.consistency(a,b),L.consistency(a&False,a&False))
# realign
g=np.indices((40,40,24)).astype(float)
base=ndimage.gaussian_filter(r.normal(size=(40,40,24)),2.5);base=base/base.std()
ball=(((g-np.array([20,20,12])[:,None,None,None])/np.array([14,15,9])[:,None,None,None])**2).sum(0)<1
vol=ndimage.gaussian_filter(np.where(ball,1000+200*base,0),.8)
D=np.empty((40,40,24,9),np.float32);tr=[]
for t in range(9):
    k=t-4;R=L._rigid(np.r_[np.radians(.3*k),0,np.radians(.2*k),.1*k,-.05*k,.08*k],np.array([20.,20,12]))
    D[...,t]=ndimage.map_coordinates(vol,(R@np.vstack([g.reshape(3,-1),np.ones(g[0].size)]))[:3],order=3,mode='nearest').reshape(vol.shape)
o,p=L.realign(D,ball)
i=ndimage.binary_erosion(ball,iterations=2);rm=lambda x:np.sqrt(((x[i]-x[i][:,[4]])**2).mean())
print('realign rms before/after',rm(D),rm(o))
E
cat > reg.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np,localiser as L
T=L.Template()
for n in L.BOXES:
    for v in (1,2):
        b=L.region(n,'box',v,T);g=L.region(n,'gyri',v,T);lab=L.sample(T.atlas,T.atlas_affine,L.ROI_XYZ[b],0)
        u,c=np.unique(lab,return_counts=True);print(n,v,b.sum(),g.sum(),dict(zip(u.astype(int),c)))
for p in ((-42,-50,-20),(-40,-58,-20),(-41,-78,-9),(-37,-84,-11)): print(p,L.sample(T.atlas,T.atlas_affine,np.array([p],float),0))
E
for s in film hi reg; do timeout 170 ./v/bin/python $s.py $W > $s.log 2>&1 & done; wait; tail -n 40 film.log hi.log reg.log; cd $W
```

```
==> film.log <==
dur 487.67999999999756
0 none SD z {'words': np.float64(1.065), 'objects': np.float64(1.049), 'objects_words': np.float64(1.034), 'words_consonants': np.float64(1.047), 'objects_fix': np.float64(1.066)} P>3.09 0.0015
0 hp100 SD z {'words': np.float64(1.156), 'objects': np.float64(1.12), 'objects_words': np.float64(1.09), 'words_consonants': np.float64(1.117), 'objects_fix': np.float64(1.154)} P>3.09 0.0028
0.2 none SD z {'words': np.float64(1.067), 'objects': np.float64(1.052), 'objects_words': np.float64(1.082), 'words_consonants': np.float64(1.07), 'objects_fix': np.float64(1.066)} P>3.09 0.00225
0.2 hp100 SD z {'words': np.float64(1.148), 'objects': np.float64(1.122), 'objects_words': np.float64(1.132), 'words_consonants': np.float64(1.137), 'objects_fix': np.float64(1.152)} P>3.09 0.0039
0.4 none SD z {'words': np.float64(1.052), 'objects': np.float64(1.063), 'objects_words': np.float64(1.063), 'words_consonants': np.float64(1.041), 'objects_fix': np.float64(1.068)} P>3.09 0.0021
0.4 hp100 SD z {'words': np.float64(1.134), 'objects': np.float64(1.13), 'objects_words': np.float64(1.119), 'words_consonants': np.float64(1.11), 'objects_fix': np.float64(1.157)} P>3.09 0.00375

==> hi.log <==
t2z 2.0 30 1.9218467411527254 1.9218467411527254
t2z -3.0 48 -2.8573710032578483 -2.8573710032578474
t2z 12.0 150 10.031179111406306 10.031179111406306
flame null, between var 0 sd z 0.962 P>1.64 0.0462 OLS 1.002
flame null, between var 1.0 sd z 1.029 P>1.64 0.0536 OLS 1.002
flame null, between var 4.0 sd z 1.025 P>1.64 0.0572 OLS 1.005
flame mean 0.9991963620730572 4.5600271638725784
fe (np.float64(2.0), np.float64(0.5), 20)
('cluster', True, 26) 45 9.0
('cluster', True, 6) 45 9.0
[... 18 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; W=
cat > re2.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import numpy as np,localiser as L
from scipy import ndimage
r=np.random.default_rng(2);g=np.indices((40,40,24)).astype(float);c=np.array([20.,20,12])
base=ndimage.gaussian_filter(r.normal(size=(40,40,24)),2.5);base/=base.std()
ball=(((g-c[:,None,None,None])/np.array([14,15,9])[:,None,None,None])**2).sum(0)<1
vol=ndimage.gaussian_filter(np.where(ball,1000+200*base,0),.8)
h=np.vstack([g.reshape(3,-1),np.ones(g[0].size)]);D=np.empty((40,40,24,9),np.float32);Rs=[]
for t in range(9):
    k=t-4;R=L._rigid(np.r_[np.radians(.3*k),0,np.radians(.2*k),.1*k,-.05*k,.08*k],c);Rs.append(R)
    D[...,t]=ndimage.map_coordinates(vol,(R@h)[:3],order=3,mode='nearest').reshape(vol.shape)
o,p=L.realign(D,ball)
inner=ndimage.binary_erosion(ball);inner[:,:,[0,1,-2,-1]]=False;cen=np.argwhere(inner).mean(0)
x=np.column_stack([np.argwhere(ball),np.ones(ball.sum())]).T
for t in (0,2,6,8):
    m=L._rigid(p[t],cen);d=(Rs[t]@m@x-x)[:3];d0=(Rs[t]@x-x)[:3]
    print(t,'displacement voxels before %.3f after %.3f'%(np.linalg.norm(d0,axis=0).mean(),np.linalg.norm(d,axis=0).mean()))
E
cat > z.py <<'E'
import sys; sys.path.insert(0,sys.argv[1])
import localiser as L
T=L.Template();b=L.region('lateral','box',1,T);lab=L.sample(T.atlas,T.atlas_affine,L.ROI_XYZ,0);b0=b&(lab==0)
print('label0 in lateral box',b0.sum(),'inside brain mask',(L.sample(T.mask,T.affine,L.ROI_XYZ[b0])>.5).sum(), 'z range',L.ROI_XYZ[b0].min(0),L.ROI_XYZ[b0].max(0))
v=L.region('ventral','box',1,T);print('ventral label23 in brain',(L.sample(T.mask,T.affine,L.ROI_XYZ[v&(lab==23)])>.5).sum())
E
for s in re2 z; do ./v/bin/python $s.py $W > $s.log 2>&1 & done
curl -s https://templateflow.s3.amazonaws.com/tpl-fsaverage/tpl-fsaverage_atlas-Destrieux2009_dseg.tsv | grep -iE 'oc-temp|occipital_(inf|mid)|temporal_inf' > d.log &
wait; cat re2.log z.log d.log; cd $W; ls; rm -rf __pycache__
```

Result: the fetched text is not kept.

**Agent**

## A. Outcomes

The claims file has 32 claims. My outcomes are 17 reproduced, 13 partially reproduced, 1 not reproduced and 1 blocked. "Adopted" means the notebook's main reading: 100 s filter, 1 mm voxels, named gyri, template grey matter, M6(a).

| Claim | My outcome | Reason |
|---|---|---|
| behav-accuracy | reproduced | Hit rate is 0.833 (limit 0.870) and false alarm rate 0.0110, both within tolerance (cell 24). |
| behav-dprime-category | reproduced | F(3,132) = 156.9 and scrambled is lowest. Words against objects gives p = 0.756 under (a), and 0.586 and 0.967 under (b) and (c). |
| behav-dprime-no-run-effect | reproduced, conditional | Run p = 0.841 and interaction p = 0.813, and all variants are non-significant. This holds only if run number is scan order (B1). |
| behav-rt-category | reproduced | F(3,123) = 6.50, p = 0.0004, in 42 subjects. |
| behav-rt-no-run-effect | reproduced, conditional | p = 0.870 and 0.364. Same condition as above (B1). |
| group-words-ventral-peak | reproduced | (-43, -51, -15), Z 8.41 against a limit of 8.47. It holds in all 24 readings. |
| group-objects-ventral-peak | partially_reproduced | (-39, -48, -19), Z 9.54. Y is 10 mm off and Z is too high, but the peak is significant. |
| group-ventral-objects-words-equal | reproduced, fragile | Z = 2.67 at the objects peak, with objects 77.0 against words 61.5. All 12 no-filter readings give Z 3.50 to 3.62, which is not reproduced (B5). |
| group-objects-lateral-peak | partially_reproduced | (-41, -77, -3) is within 6 mm, but Z 8.67 exceeds 8.25. |
| group-words-lateral-peak | partially_reproduced | (-35, -89, -5), Z 8.56. Z is outside tolerance, and the peak sits on the mask's Y = -89 edge. |
| group-lateral-objects-over-words | partially_reproduced | Z is 7.93 under (a) and 7.11 under (b), against 5.31 to 6.49. It is significant, and the cluster is bilateral. |
| words-over-consonants-group-only | reproduced | Group Z is 5.23. At Z > 3.09, 20 of 49 subjects have no active voxel, against 0 for words over fixation. R is 0.02 against 0.52. At Z > 5, 12 of 24 readings fail. |
| inter-words-all-have-peak | reproduced, narrow | The lowest peak is 3.24 (sub-08) against a limit of 3.15 (B4). |
| inter-words-rostrocaudal-spread | partially_reproduced | SDs are 5.21, 6.45 and 5.67. Y is largest, but Z exceeds 5.5. |
| inter-words-peak-anatomy | blocked (other: labelling method) | The T1 data exist. The atlas used has no sulci (B6). |
| inter-words-distance-to-group | not_reproduced, not robust | 12.17 and 13.695 mm against a lower limit of 13.7. It misses by 0.005 mm, and 22 of 24 readings reproduce (B2). |
| inter-objects-all-have-peak | reproduced | The lowest peak is 3.20 against 2.43. Two of 24 readings are partial, at 2.378. |
| inter-objects-peak-anatomy | partially_reproduced | Scaled to 45, 42.2 lateral occipital and 2.8 fusiform, against 26 and 19. Only the direction holds. |
| inter-objects-distance-to-group | partially_reproduced | 10.77 and 10.46 mm exceed 10.2 but are below words. All twelve 2 mm readings reproduce. |
| intra-peak-distance | partially_reproduced | Words 8.67 (limit 8.14) is out and objects 7.51 is in. 17 of 24 readings reproduce. |
| intra-peaks-same-place | partially_reproduced | Under (b), words 15.6 is in and objects 16.5 is out. The other readings span all three outcomes. |
| intra-peaks-far-apart | partially_reproduced | Words 12.9 is in and objects 8.3 is out. The other readings span all three outcomes. |
| fig3a-overlap-lowest-threshold | partially_reproduced | Words 0.699 is at the limit and objects 0.741 exceeds 0.678. Both are the highest of their five. |
| fig3a-overlap-falls-with-threshold | reproduced | The mean falls at every step in both regions. 18 of 48 readings are partial. |
| fig3a-overlap-highest-thresholds | reproduced, narrow | The region mean is 0.396 (limit 0.398) and 0.278; objects also pass. M6(b) gives not reproduced. |
| froi-missing-at-highest-threshold | partially_reproduced | (a) 2.8 and 12.9, (b) 13.8 and 20.2, against 8 and 18. More subjects lack an fROI for objects, and none lack one at 1.64. |
| fig4-fewer-and-separate-voxels | reproduced | The shared fraction falls (0.91 to 0.71, 0.93 to 0.63). Center distance rises (1.8 to 4.0 mm, 1.5 to 5.5 mm). |
| fig3b-contiguous-lowest-threshold | reproduced | 0.434 and 0.518 are within tolerance and highest, under every reading run. |
| fig3b-contiguous-highest-threshold | reproduced, fragile | Words 0.172 is exactly at the lower limit. Five of the eight M7 readings under M6(a) are partial (B3). |
| fig3b-similar-to-fig3a | partially_reproduced | The qualitative part holds. The gaps at Z > 1.64 are 0.265 and 0.223, above 0.165. |
| active-voxels-threshold-effect | reproduced | F(4,192) = 459.0 and 293.4. |
| active-voxels-no-run-effect | reproduced, conditional | All four adopted p values are at least 0.155, and the smallest over readings is 0.096. It depends on scan order (B1). |

## B. Problems

1. **[affects a conclusion] Run order is unverified (cells 19, 20, 28, 32, 92).**
   - Run 1 is the same list in all 48 subjects with stimulus names, but the paper says lists were counterbalanced across runs. "Run" may therefore mean list, not time.
   - The two subjects with exchanged events files (sub-42, sub-49) are consistent with files having been renumbered.
   - The archive has no scans or participants file to settle it. All three no-run-effect claims depend on this. Cell 20 says "two claims", but there are three.

2. **[affects a conclusion] inter-words-distance-to-group turns on rounding and one mask choice (cell 58, `region`, `NAMED`).**
   - The claims file's stated rule, 1.96 x 5.2 / sqrt(45), gives 1.52, not the printed 1.5. With 1.52 the limit is 13.68 and the adopted 13.695 passes.
   - The adopted ventral outline leaves out Harvard-Oxford label 23 (inferior lateral occipital). I counted 1,779 in-brain voxels of the ventral box under that label, before the grey matter cut. The lateral mask does include label 23.
   - All 12 box readings reproduce. A "not reproduced" conclusion must say it is not robust.

3. **[affects a conclusion] The adopted M7 reading is not declared as an assumption (cell 0, `measure` default `("cluster", True, 26)`).** Cell 0 lists only M1, M2, M4 and M6. This choice decides fig3b-contiguous-highest-threshold.

4. **[affects a conclusion] First-level Z values are inflated (cell 6, `film`).**
   - The notebook's noise check gives a Z SD of 1.13 to 1.15 with the adopted filter. I found 1.09 to 1.16 on synthetic noise, including white noise. Without the filter it is 1.03 to 1.08.
   - Degrees of freedom are not reduced for the filter. The notebook discloses the inflation but does not carry it into any claim.
   - Dividing sub-08's 3.24 by 1.14 gives about 2.8, which would make inter-words-all-have-peak partial. The no-filter readings lessen this concern.
   - Inflation also pushes missing-fROI counts down, and probably overlap up. Both deviate from the paper in that direction.

5. **[affects a conclusion] group-ventral-objects-words-equal depends on the filter assumption and on location (cell 41).** The mask-mean variant gives Z = 4.60, and 36% of mask voxels exceed 3.09. The test voxel is 10 mm from the printed peak, and the contrast at the printed peak is not shown.

6. **[affects a conclusion] The reason given for blocking inter-words-peak-anatomy is incomplete (cell 55).**
   - The same TemplateFlow bucket the notebook reads serves the Destrieux 2009 atlas on fsaverage, with surfaces. It has separate labels for the lateral occipito-temporal sulcus, the fusiform gyrus and the inferior temporal gyrus.
   - An approximate test was therefore possible, though it would not be FreeSurfer on each subject's scan. T1 scans exist for 48 of 49 subjects.

7. **[does not affect a conclusion] sub-21's gyral label uses sub-16's anatomy (`warp_atlas`, `peak_labels`, cells 56 and 62).** The two subjects share one T1, confirmed by file id. The grey matter code handles this, but the labels do not, and it is not stated. One peak cannot change 46 against 3.

8. **[does not affect a conclusion] Weak checks on event timing (cells 4, 5, 11).**
   - sub-43 run 2 fits best at a -4.5 s shift, after a reconstruction of its events. The text says "nearly every run" and does not name it.
   - Among runs called unswapped, the smallest margin is 0.004, and that run is not identified.

9. **[does not affect a conclusion] Some readings are not independent tests.**
   - For the lateral mask, "box" and "gyri" are identical once grey matter is applied, so its 24 readings are really 12 (cell 6).
   - The two response-window readings in cell 24 cannot differ, because recorded times stop at 999 ms.

10. **[does not affect a conclusion] FSL is replaced throughout by custom code.** This is disclosed. On synthetic inputs, `t_to_z`, `fixed_effects`, `consistency`, `contiguous` and `flame1` behaved correctly. `realign` reduced displacement from 0.59 to 0.02 voxels.

11. **[does not affect a conclusion] Claims file.** I found no misreading of the paper. The objects distance tolerance of 1.0 is also rounded, from 1.02, without effect.

## C. What I could not check

- **Scan order.** No archive file gives it. Nothing in the notebook could settle it unless the image headers hold times. Printing the header description fields would show whether they do.
- **Whether the adopted reading was fixed before scoring,** as cell 0 says. A dated record would be needed.
- **sub-43's event repair.** The clock profile for each candidate pass in both runs would show it.
- **Which 45 subjects the paper used.** The archive does not say. A resampling of 45 from 49 would show how stable the count claims are.
- **Effect of Z inflation.** Rerunning the claims with Z rescaled by the noise SD, or with degrees of freedom reduced for the filter, would show it.
- **Ventral mask with label 23 included.** The words distance under that outline would show whether B2 is only a masking effect.
- **Objects over words at the printed peak (-40, -58, -20).** Its Z value would settle the location part of B5.
- **Registration quality by eye.** Only summary numbers are given. Overlays for a few subjects, including sub-21, would help.
- **`segment`, `register` and `warp_atlas`.** I did not test these, as ANTs was not installed here.
- **`docs/protocol.md` and `docs/archives/`.** They were not among my materials, so I followed the instructions as given in the request.

## End of run

15 turns, 3 minutes, $1.63 at API prices, result: success.
