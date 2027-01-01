# reinke-2026 · claims · run 52745772754

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cat docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
```

**Agent calls Bash**

```bash
cat claims/fouke-2025.yaml; cat tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

```
Exit code 1
bwrap: Can't get type of source .git/config.worktree.lock: No such file or directory
```

**Agent calls Bash**

```bash
grep -n '^#' docs/protocol.md; ls -la paper claims | head -50; wc paper/*.txt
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

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "tools/claims_check.py"
}
```

```
1	"""Check a claims file against the full text of its paper.
2	
3	    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
4	
5	Validates the file against schemas/claims.schema.json, checks every quote word for word
6	(fragments split on "...", found in order) and looks for every recorded p-value and
7	confidence-interval bound in the text. The text may be plain text, HTML or JATS XML; several
8	files (a paper and its supplement) are searched together. A value printed in a form the
9	checker does not know (a garbled PDF glyph, "p = 0.04, 0.05 and 0.16") is reported, to be
10	confirmed by reading. Exits non-zero on any problem.
11	"""
12	
13	from __future__ import annotations
14	
15	import html
16	import re
17	import sys
18	import unicodedata
19	from pathlib import Path
20	
[... 93 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 1,
 "limit": 200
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
[... 180 more lines not kept]
```

**Agent calls Bash**

```bash
ls -la paper; cat schemas/claims.schema.json; wc -L paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.3389-fpsyg.2026.1879495.txt"
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/dx.py <<'E'
import zipfile,re,sys
import xml.etree.ElementTree as T
W='{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
z=zipfile.ZipFile(sys.argv[1])
print([n for n in z.namelist() if 'media' in n])
b=T.fromstring(z.read('word/document.xml'))[0]
tx=lambda e:''.join(t.text or '' for t in e.iter() if t.tag in(W+'t','{http://schemas.openxmlformats.org/officeDocument/2006/math}t'))
for e in b:
    if e.tag==W+'tbl':
        for r in e.iter(W+'tr'): print(' | '.join(tx(c) for c in r.iter(W+'tc')))
    else: print(tx(e))
E
for i in 1 2; do echo "=== $i"; python3 -I $TMPDIR/dx.py paper/*Sheet_$i.docx; done
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat papers/datasets/reinke-2026.yaml; grep -n -A6 'reinke' papers/keys.yaml | head -40; curl -sS -m 30 "https://api.osf.io/v2/nodes/g74vq/files/osfstorage/?view_only=cc40b6db1a9d4745b70164d417fbe731&page[size]=100" -g | head -c 6000
```

Result: the fetched text is not kept.

**Agent**

The OSF project has a `00_Code` folder. I'll list and read that folder only, not the data folders.

**Agent calls Bash**

```bash
cat > $TMPDIR/ls.py <<'E'
import json,urllib.request
V="view_only=cc40b6db1a9d4745b70164d417fbe731"
def ls(fid,ind=""):
    u=f"https://api.osf.io/v2/nodes/g74vq/files/osfstorage/{fid}/?{V}&page[size]=100"
    while u:
        d=json.load(urllib.request.urlopen(u,timeout=60))
        for f in d["data"]:
            a=f["attributes"]; print(ind+a["kind"],a["name"],a["size"],f["id"],a["date_modified"],a["current_version"])
            if a["kind"]=="folder": ls(f["id"],ind+"  ")
        u=d["links"].get("next")
ls("67bdb4d007037e318c556bac")
d=json.load(urllib.request.urlopen(f"https://api.osf.io/v2/nodes/g74vq/?{V}",timeout=60))["data"]["attributes"]
print(d["title"],d["description"],d["date_modified"])
E
python3 -I $TMPDIR/ls.py
```

```
file Statistical_Analyses_EEG_Asymmetries.R 96130 67c0525b69ecc6681c556a1c 2025-02-27T11:54:03.458040 1
Hemispheric asymmetries in the EEG: Is there an association between N1 lateralization and alpha asymmetry? Hemispheric asymmetries are a basic principle of brain organization. One of the most commonly investigated forms of hemispheric asymmetries are electroencephalography (EEG) alpha asymmetries (EEG oscillations within the 8-13Hz frequency band). A basic assumption is, that EEG alpha asymmetries reflect absence of active cognition (left sided alpha reflects right sided cognition and vice versa). However, in the past years this assumption got challenged. 

Event-related potentials (ERPs) are thought to reflect cognition in relation to specific stimuli/tasks. Many of these ERPs also show an asymmetric distribution across both hemispheres. The N1 component (negative component approximately 120-200ms after stimulus presentation) is often found to be lateralized to the left after visual word presentation and lateralized to the right after viewing faces. 

The goal of the current study is to investigate the association between ERPs and oscillations in asymmetric brain activity. If ERPs reflect cognition and EEG alpha asymmetries reflect the absence of active cognition, a significant negative correlation between both measurements should exist. 

To investigate this relationship between EEG oscillation asymmetry and N1 asymmetry, five different tasks (some of which are known to induce lateralized brain activation) will be performed. A language-task (written words) which is known to induce left-sided N1 lateralization, a face-viewing task which is known to induce right-sided activity, an emotional-face-viewing task where the direction of lateralization is less clear (but with stronger evidence for a right-hemispheric dominance), a house-viewing task for which no lateralization has been found, and a resting-state measurement to assess the brain lateralization in absence o
[... 1 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/code; curl -sSL -m 60 -o $TMPDIR/code/a.R "https://files.osf.io/v1/resources/g74vq/providers/osfstorage/67c0525b69ecc6681c556a1c?view_only=cc40b6db1a9d4745b70164d417fbe731"; wc $TMPDIR/code/a.R; md5sum $TMPDIR/code/a.R; sed -n 1,330p $TMPDIR/code/a.R | cut -c1-260
```

**Agent calls Bash**

```bash
grep -niE 'EHI|handed|sex|gender|peak|chisq|binom|P1|O1|exclu|filter\(' $TMPDIR/code/a.R | cut -c1-220 | head -150
```

Result: the fetched text is not kept.

```
49:Data <- subset(Data, Channels != 'Fp1' & Channels != 'Fp2') # remove prefrontal electrodes
52:                                                  'FT9','FT10', 'C3','C4', 'T7','T8', 'CP1','CP2', 'CP5','CP6',
53:                                                  'TP9','TP10', 'P3','P4', 'P7','P8', 'O1','O2'))
57:Data <- subset(Data, !is.na(Data$Sex)) # remove participants without data on sex 
70:Data_emotions <- subset(Data_emotions, Channels != 'Fp1' & Channels !='Fp2') # remove central electrodes
71:Data_emotions <- subset(Data_emotions, Hemisphere != 'Central') # remove FP1/FP2 electrodes 
73:                                                                    'FT9','FT10', 'C3','C4', 'T7','T8', 'CP1','CP2', 'CP5','CP6',
74:                                                                    'TP9','TP10', 'P3','P4', 'P7','P8', 'O1','O2'))
78:Data_emotions <- subset(Data_emotions, !is.na(Data_emotions$Sex)) # remove participants with missing sex 
88:Asymmetry_Indices <- subset(Asymmetry_Indices, Location != 'FP1_FP2') # remove FP electrodes
89:Asymmetry_Indices_emototions <- subset(Asymmetry_Indices_emototions, Location != 'FP1_FP2') # remove FP electrodes
92:                                                                            'FT9_FT10', 'C3_C4', 'T7_T8', 'CP1_CP2', 'CP5_CP6',
93:                                                                            'TP9_TP10', 'P3_P4', 'P7_P8', 'O1_O2'))
95:                                                                                                  'FT9_FT10', 'C3_C4', 'T7_T8', 'CP1_CP2', 'CP5_CP6',
96:                                                                                                  'TP9_TP10', 'P3_P4', 'P7_P8', 'O1_O2'))
97:# remove participants with missing sex 
98:Asymmetry_Indices <- subset(Asymmetry_Indices, !is.na(Asymmetry_Indices$Sex))
99:Asymmetry_Indices_emototions <- subset(Asymmetry_Indices_emototions, !is.na(Asymmetry_Indices_emototions$Sex))
101:Asymmetry_Indices2 <- subset(Asymmetry_I
[... 131 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p sup1 sup2 && unzip -qo -j $OLDPWD/paper/*Sheet_1.docx 'word/media/*' -d sup1; unzip -qo -j $OLDPWD/paper/*Sheet_2.docx 'word/media/*' -d sup2; python3 -c "
from PIL import Image;import glob
for f in sorted(glob.glob('sup*/*.*')):
    i=Image.open(f);print(f,i.size);i=i.convert('RGB');i.thumbnail((1500,1500));i.save(f.rsplit('.',1)[0]+'_v.png')
"; which convert; cd - >/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sSL -m 30 "https://api.openneuro.org/crn/graphql" -H 'content-type: application/json' -d '{"query":"{dataset(id:\"ds007172\"){name latestSnapshot{tag readme description{Name Authors DatasetDOI ReferencesAndLinks}}}}"}' | head -c 6000; grep -n -i -A12 'elsewhere\|osf' docs/archives.md | head -60; ls claims | wc -l
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
python3 -c "import numpy,scipy;print(scipy.__version__)"; which Rscript ffmpeg; cat > $TMPDIR/c.py <<'E'
import numpy as np
from math import comb,sqrt
rng=np.random.default_rng(0)
# TFS,L,F,E,FE,FL,EL,r
T={'FL':[3,1,0,3,3,0,2,2],'ML':[2,3,0,2,4,1,1,0],'FM':[14,1,1,0,4,0,0,1],'MM':[1,2,0,0,5,0,0,2],'FR':[5,5,0,2,5,1,0,0],'MR':[11,2,1,2,5,0,0,1]}
A={k:np.array(v) for k,v in T.items()}
print('tot',sum(A.values()))
def x2(t):
    t=np.array(t,float); t=t[:,t.sum(0)>0]
    e=np.outer(t.sum(1),t.sum(0))/t.sum(); return ((t-e)**2/e).sum(),e,t
def V(t):
    c,e,t=x2(t);n=t.sum();r,k=t.shape
    p=max(0,c/n-(k-1)*(r-1)/(n-1));kk=k-(k-1)**2/(n-1);rr=r-(r-1)**2/(n-1)
    return sqrt(p/min(kk-1,rr-1))
def mc(t,B=10000):
    c,e,t=x2(t);r=np.repeat(range(t.shape[0]),t.sum(1).astype(int));k=np.repeat(range(t.shape[1]),t.sum(0).astype(int))
    h=0
    for _ in range(B):
        m=np.zeros(t.shape);np.add.at(m,(r,rng.permutation(k)),1);h+=((m-e)**2/e).sum()>=c-1e-9
    return (h+1)/(B+1)
def sr(t):
    c,e,t=x2(t);n=t.sum();return ((t-e)/np.sqrt(e*(1-t.sum(1,keepdims=True)/n)*(1-t.sum(0)/n))).round(2)
def pear(t):
    c,e,t=x2(t);return ((t-e)/np.sqrt(e)).round(2)
def show(n,t,res=1): 
    print(n,'X2 %.2f p %.3f V %.2f'%(x2(t)[0],mc(t),V(t)));
    if res: print(sr(t).tolist())
def holm(p):
    o=np.argsort(p);m=len(p);a=np.zeros(m);c=0
    for i,j in enumerate(o): c=max(c,min(1,(m-i)*p[j]));a[j]=c
    return a
def bt(k,n):
    P=[comb(n,i)/2**n for i in range(n+1)];return sum(q for q in P if q<=P[k]*(1+1e-7))
ks=list(A);tasks={'emo':[0,1,2,5],'faces':[0,1,3,6],'words':[0,2,3,4]}
ps=[];lab=[];cp=[]
for t,i in tasks.items():
    tab=[[A[k][i].sum(),A[k].sum()-A[k][i].sum()] for k in ks]
    show(t,tab);print({k:round(100*a/(a+b),1) for k,(a,b) in zip(ks,tab)},'pooled',np.sum(tab,0),'binom pooled',bt(np.sum(tab,0)[0],98));cp.append(mc(tab))
    for k,(a,b) in zip(ks,tab): ps.append(bt(a,a+b));lab.append(t+k)
print('chi holm3',holm(np.array(cp)).round(3));h=holm(np.array(ps));print('holm18',{l:round(x,3) for l,x in zip(lab,h) if x<.9})
g=lambda v:np.array([v[0],v[1:4].sum(),v[4:7].sum(),v[7]])
G={k:g(v) for k,v in A.items()}
L3=[G['FL']+G['ML'],G['FM']+G['MM'],G['FR']+G['MR']];S=[G['FL']+G['FM']+G['FR'],G['ML']+G['MM']+G['MR']]
H2=[np.array([13,11,15,5]),np.array([23,14,16,1])]
for n,t in [('hand2',H2),('hand3',L3),('sex',S),('males',[G['ML'],G['MM'],G['MR']]),('fem',[G['FL'],G['FM'],G['FR']]),('males8',[A['ML'],A['MM'],A['MR']]),('fem8',[A['FL'],A['FM'],A['FR']])]: print(t[0:3]);show(n,t)
def gof(o,B=10000):
    o=np.array(o,float);n=int(o.sum());e=n/len(o);c=((o-e)**2/e).sum()
    s=rng.multinomial(n,[1/len(o)]*len(o),B);return c,(1+(((s-e)**2/e).sum(1)>=c-1e-9).sum())/(B+1)
nm=['TFS','1r','2r','rT']
for n,o in [('H2L',H2[0]),('H2R',H2[1]),('L',L3[0]),('M',L3[1]),('R',L3[2]),('F',S[0]),('Ma',S[1])]+list(G.items())+[('all',sum(S))]:
    pr=[(i,j) for i in range(4) for j in range(i+1,4)]
    p=np.array([gof([o[i],o[j]])[1] if o[i]+o[j] else 1 for i,j in pr]);h=holm(p)
    c,q=gof(o);print(n,o,'%.2f %.3f'%(c,q),{nm[i]+'-'+nm[j]:round(x,3) for (i,j),x in zip(pr,h)}, '3cat X2 %.2f'%gof(o[o>0])[0], gof(o[o>0])[1])
tot=sum(A.values());print((100*tot/98).round(1)); print('8pat pair vs TFS',[round(gof([36,x])[1],4) for x in tot[1:]],'vs rTFS',[round(gof([6,x])[1],3) for x in tot[:7]])
E
python3 -I $TMPDIR/c.py
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy;print(scipy.__version__)
    ^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "/tmp/claude-1001/c.py", line 1, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls -la $TMPDIR/sup1 $TMPDIR/sup2
```

```
/tmp/claude-1001/sup1:
total 1416
drwxr-xr-x 2 runner runner   4096 Dec 30 12:24 .
drwx------ 9 runner runner   4096 Dec 30 12:24 ..
-rw-r--r-- 1 runner runner 238942 Jan  1  1980 image1.tiff
-rw-r--r-- 1 runner runner 293078 Jan  1  1980 image2.tiff
-rw-r--r-- 1 runner runner 256730 Jan  1  1980 image3.tiff
-rw-r--r-- 1 runner runner 643561 Jan  1  1980 image4.jpeg

/tmp/claude-1001/sup2:
total 2244
drwxr-xr-x 2 runner runner   4096 Dec 30 12:24 .
drwx------ 9 runner runner   4096 Dec 30 12:24 ..
-rw-r--r-- 1 runner runner 244528 Jan  1  1980 image1.tiff
-rw-r--r-- 1 runner runner 318748 Jan  1  1980 image2.tiff
-rw-r--r-- 1 runner runner 300344 Jan  1  1980 image3.tiff
-rw-r--r-- 1 runner runner 238330 Jan  1  1980 image4.tiff
-rw-r--r-- 1 runner runner 235906 Jan  1  1980 image5.tiff
-rw-r--r-- 1 runner runner 292230 Jan  1  1980 image6.tiff
-rw-r--r-- 1 runner runner 643561 Jan  1  1980 image7.jpeg
```

**Agent**

Numpy and Pillow are missing. I'll install them in a temporary virtual environment.

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip -q install numpy pillow 2>&1 | tail -3; $TMPDIR/v/bin/python -I $TMPDIR/c.py; cd $TMPDIR; ./v/bin/python -I -c "
from PIL import Image;import glob
for f in sorted(glob.glob('sup*/*.*')):
    i=Image.open(f);print(f,i.size);i=i.convert('RGB');i.thumbnail((1500,1500));i.save(f.rsplit('.',1)[0]+'_v.png')
"; cd - >/dev/null; ls $TMPDIR/sup1
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
tot [36 14  2  9 26  2  3  6]
emo X2 11.64 p 0.040 V 0.26
[[-2.16, 2.16], [-0.7, 0.7], [2.19, -2.19], [-1.68, 1.68], [0.57, -0.57], [0.91, -0.91]]
{'FL': np.float64(28.6), 'ML': np.float64(46.2), 'FM': np.float64(76.2), 'MM': np.float64(30.0), 'FR': np.float64(61.1), 'MR': np.float64(63.6)} pooled [54 44] binom pooled 0.36335418766405314
faces X2 5.70 p 0.344 V 0.08
[[0.09, -0.09], [-0.14, 0.14], [0.88, -0.88], [-2.3, 2.3], [0.33, -0.33], [0.54, -0.54]]
{'FL': np.float64(64.3), 'ML': np.float64(61.5), 'FM': np.float64(71.4), 'MM': np.float64(30.0), 'FR': np.float64(66.7), 'MR': np.float64(68.2)} pooled [62 36] binom pooled 0.011174544214771173
words X2 8.06 p 0.156 V 0.18
[[-0.95, 0.95], [-1.15, 1.15], [1.9, -1.9], [-1.11, 1.11], [-0.84, 0.84], [1.45, -1.45]]
{'FL': np.float64(64.3), 'ML': np.float64(61.5), 'FM': np.float64(90.5), 'MM': np.float64(60.0), 'FR': np.float64(66.7), 'MR': np.float64(86.4)} pooled [73 25] binom pooled 1.2796062450772916e-06
chi holm3 [0.115 0.339 0.3  ]
holm18 {'emoFM': np.float64(0.426), 'wordsFM': np.float64(0.004), 'wordsMR': np.float64(0.015)}
[array([13, 11, 15,  5]), array([23, 14, 16,  1])]
hand2 X2 4.87 p 0.183 V 0.14
[[-1.33, -0.1, 0.47, 1.95], [1.33, 0.1, -0.47, -1.95]]
[array([ 5,  9, 11,  2]), array([15,  4,  9,  3]), array([16, 12, 11,  1])]
hand3 X2 9.16 p 0.167 V 0.13
[[-2.31, 1.1, 1.2, 0.33], [1.63, -1.95, -0.38, 1.0], [0.56, 0.85, -0.73, -1.24]]
[... 50 more lines not kept]
```

**Agent**

The table counts reproduce every printed chi-square and residual. That fixes the forms of the tests the Methods leave implicit. Next, the supplement figures, for the per-group values.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup1/image1_v.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup1/image2_v.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup1/image3_v.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup2/image1_v.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup2/image4_v.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup2/image2_v.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup2/image5_v.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
sed -n 1,75p claims/aksenov-2026.yaml; grep -l "openneuro" papers/datasets/*.yaml | head -3; cd $TMPDIR && for i in 1 2; do python3 -I dx.py $OLDPWD/paper/*Sheet_$i.docx > sup$i.txt; done; grep -niE "peak_to_peak_amplitude_n170|mean_ampl|N170_" code/a.R | head; cd - >/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
grep -il "docx" claims/*.yaml | wc -l; grep -i -h -B1 -A4 "docx" claims/*.yaml | head -90; sed -n 1915,1990p $TMPDIR/code/a.R | cut -c1-200
```

```
60
# flattened to paper/10.1002-mds.30171.txt), with its supplement: Data S1 (Supplementary Methods and
# Results, s002.docx) and Tables S1 and S2 (s003.docx). Table S2 is a picture inside s003.docx, so
# its text is not in the .txt; it was read by eye from the picture. The main text's figures were not
# available as images; only their legends were read. The dataset's title and description on Zenodo
# were read; none of its files was opened or listed.
#
--
  changes:
  - Table S2 was read again from its picture in s003.docx. Every p-value, interval and Bayes factor recorded from it agrees; the checker's "VALUE NOT FOUND" lines are these values. The printed Bayes factors were recomputed from the printed t, z, r, tau and n to test the recipes in the header.
  - Header [C]. It gave a uniform prior from -1 to 1 for Kendall's tau as well as for Pearson's r. Data S1 says only "default flat priors", and the printed Kendall values fit the JASP default (the prior a uniform Pearson correlation implies for tau) and not a uniform prior on tau. Corrected, since it moves values near a threshold, such as the controls' 9.86.
  - Header [M]. It cited Data S1 for measuring ICF and SICF as SICI is and for pooling SICF over three intervals. Data S1 does not say so; it is now marked as a reading that rests on the pooling rule in Methods, Data Analysis.
  - Header, data the paper used. Added that in SICF the conditioning stimulus follows the test stimulus (Data S1, Transcranial magnetic stimulation), because the MEP window is timed from the test stimulus.
  - Header, disagreements inside the paper. Added (6) the RMT Bayes factor marked one-tailed with a two-tailed value, (7) the exchanged pair in the direct effect without the outlier, (8) three wordings of the evidence in levodopa-naive patients.
--
# by ncbi_pmc: main text, Methods, figure legends 1 to 13 and Tables 1 to 5, and the one
# supplement file, the Supplemental Methods (NIHMS1900413-supplement-SUPP_METHODS.docx), which
# gives
[... 149 more lines not kept]
```

**Agent calls Bash**

```bash
grep -rn "claims_check\|supp-\|docx" .github/workflows/papers.yml tools/*.py docs/*.md | cut -c1-260 | head -40
```

```
tools/build_ebrains_targets.py:183:            "md": "Markdown", "docx": "Word", "doc": "Word", "ibw": "Igor", "pxp": "Igor", "wcp": "WinWCP",
tools/build_osf_targets.py:127:            "tif": "TIFF", "tiff": "TIFF", "docx": "Word", "sav": "SPSS"}.get(ext, ext or "no extension")
tools/claims_check.py:3:    python tools/claims_check.py claims/<dandiset>/<doi>.yaml paper/<text>.txt [more texts ...]
tools/entry.py:255:    claims_by_target, labels_used, kinds_by_target, claims_checked = {}, {}, {}, {}
tools/entry.py:260:        claims_checked[claims_target(data)] = max((str(c.get("date") or "") for c in data.get("checks") or []),
tools/entry.py:322:        reread = str(attempt.get("date") or "") < (lookup(claims_checked, attempt) or "")
tools/papers_manifest.py:102:                                            if f.suffix in (".pdf", ".docx", ".doc")])}
docs/protocol.md:177:quote is word for word (the quote checker, `tools/claims_check.py`, does this
```

**Agent**

Everything a criterion needs is now settled or identified as open. I'll write the file through a small generator so the YAML is valid.

**Agent calls Bash**

```bash
cat > $TMPDIR/gen.py <<'E'
import yaml,sys
HEAD='''\
# Claims for Reinke & Ocklenburg, "Hemispheric segregation is evident in early perception, not
# just higher cognition", Frontiers in Psychology (2026), 1879495, on OPENNEURO:ds007172.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"),
# 2026-12-30, protocol as stated in docs/protocol.md.
#
# Text read: the version of record, open access, as served by PubMed Central (PMC13627375, JATS
# flattened to paper/10.3389-fpsyg.2026.1879495.txt), with Methods, Results, Tables 1 to 5 and
# legends, and both supplements: Supplement A (Data_Sheet_1.docx, the P1 analysis) and Supplement B
# (Data_Sheet_2.docx, other amplitude measures), text and figures. No PDF was supplied, so main
# Figures 1 to 7 were not seen. Nothing rests on them alone. Figures 2 to 7 are printed as numbers in
# the text and Tables 1 to 5; the emotional faces and faces rows of Figure 1 are repeated in
# Supplementary Figure 1 of Supplement B, and its words row in Supplementary Figure 4 there.
# Quotes from the supplements are in the two .docx files, not in the .txt. To check them, extract the
# text of each .docx and give it to tools/claims_check.py after the paper's text.
# The dataset's page on OpenNeuro could not be reached from this run; what it holds is taken from
# the paper's own Dataset section.
#
# Code read: the paper links no code for its own analysis. The OSF project it links for the
# preprocessed data (osf.io/g74vq) has a folder 00_Code with one file,
# Statistical_Analyses_EEG_Asymmetries.R (version 1, 2025-02-27, md5
# eeaa2af11ac953fc2c976b2693ec6e77). It is the script of the original study (Reinke et al. 2026, on
# ERP and alpha asymmetries): ANOVAs, t-tests and correlations on tables of amplitudes made
# elsewhere. It has no lateralization classes, binomial tests or chi-square tests, and does not
# measure the amplitudes. It fixes nothing below. It removes extreme outliers per electrode; the
# present paper describes no such step, so none is applied. The data folders of that project were
# not opened.
#
# Data the paper used: 100 native German speakers of 18 to 39 years. One was excluded for bad data
# quality and one for being of diverse gender, leaving 98 (53 females, 45 males). By the Edinburgh
# Handedness Inventory (EHI) 40 are right-handed (18 F, 22 M), 31 mixed-handed (21 F, 10 M) and 27
# left-handed (14 F, 13 M). EEG from 32 active electrodes at 500 Hz, online reference between Fz and
# Cz. Three tasks of 160 stimuli each are used: words (go/no-go to animal names, 20%, two blocks,
# one per response hand), faces (neutral; go to female faces, 20%) and emotional faces (80 happy, 40
# angry, 40 fearful; go to female faces, 20%). The EHI scores and the preprocessed ERP data are said
# to be on the OSF; whether the dataset itself holds the EHI is the author's to find.
#
# Shared method, cited by letter in the criteria. All of it is from the paper except where it says
# "open" or "from the arithmetic".
#
# [M] Measure and classification (Methods, Data preparation). Common average reference, 1 Hz high
#   pass, 40 Hz low pass, 50 Hz notch; epochs -300 to 800 ms, baseline the pre-stimulus interval;
#   ICA for ocular and other artifacts; remaining bad epochs rejected by an automatic peak-to-peak
#   procedure; a participant needs more than 100 valid epochs in each task. From each participant's
#   ERP per task, per electrode: for faces and emotional faces, the peak-to-peak amplitude, the
#   difference between the P1 (90 to 130 ms) and the subsequent N1/N170 peak (130 to 220 ms), signed
#   as N1 minus P1 so that a larger deflection is more negative; for words, the mean amplitude at 130
#   to 220 ms. The amplitudes are then averaged over left (O1, P3, P7) and right (O2, P4, P8)
#   electrodes. The side with the more negative value is the side of lateralization; there is no
#   threshold and no asymmetry index. Typical is left for words and right for both face tasks.
# [P] Patterns (Methods, Analysis). TFS, typical in all three tasks; rTFS, reversed in all three;
#   1rFS, reversed in one (language, faces or emotional faces); 2rFS, reversed in two.
# [H] Handedness (Methods, Participants and Analysis). Three groups: right, EHI above 60; left, EHI
#   below -60; mixed, from -60 to 60. Two groups: right, EHI above 0; left, EHI of 0 or below. The
#   Results write "EHI < 0" for the left group, but the two groups add up to all 98 participants, so
#   nobody was dropped and the Methods' rule holds.
# [B] Between groups (Methods, Analysis). Chi-square test of independence on the group by pattern
#   table, p by Monte Carlo simulation with 10,000 permutations (R chisq.test), alpha 0.05. Effect
#   size, bias-corrected Cramer's V. Residuals (SRM) count as significant beyond |2|.
# [W] Within a group (Methods, Analysis). Chi-square test that the patterns are equally frequent,
#   same simulation; then the same test on each pair of patterns, Holm-corrected, alpha 0.05.
# [N] Binomial tests (Methods, Analysis). Per group and task, the number of typical participants
#   against 50%, Holm-corrected across groups and tasks.
#
# From the arithmetic. Applied to the printed counts of Tables 1 to 5, the tests return the
# printed values only in these forms, which settles what the Methods leave implicit:
#   - [B] SRM is the adjusted standardized residual (chisq.test()$stdres), not the Pearson residual.
#   - [B] The "p adj" of the three per-task chi-square tests is Holm over the three tasks.
#   - [N] The binomial tests are exact and two-sided, Holm over 18 (six groups by three tasks).
#   - [W] All four patterns enter, one with a count of zero included (left-handed males, X2 = 7.00;
#     dropping the empty pattern would give 2.00). Holm runs over the six pairs.
#   - The number of typical participants in each task follows from Table 5 (54 of 98 emotional
#     faces, 62 faces, 73 words).
# The random seed of the simulation is not given; it is a standard choice, with an exact or
# asymptotic p beside it when the simulated p lies close to 0.05.
#
# [O] Details the paper leaves open, with the readings it allows. They can move a participant from
# one side to the other, so every reading that can be run is run, for all claims. The outcome is
# the one the readings agree on; when they differ, the first reading of each is the one the paper
# best supports, and the outcome rests on that assumption.
#   O1. Preprocessing. The paper summarizes it and refers to Reinke et al. (2026) for the rest,
#     which was not supplied: the rule for choosing ICA components and the thresholds of the
#     epoch rejection are not given. The paper analysed "the already preprocessed ERP data
#     published on the OSF". Readings: (a) any preprocessed epochs or ERPs by the authors that the
#     dataset holds; (b) the raw recordings processed with the MNE-BIDS-Pipeline (named in the
#     paper) to the settings in [M], with that pipeline's automatic peak-to-peak rejection and
#     automatic detection of ocular components. The OSF deposit is the paper's actual input; it is
#     outside the dataset, and is named as such if it is used.
#   O2. What a "peak" is. Readings: (a) the most positive sample at 90 to 130 ms and the most
#     negative at 130 to 220 ms; (b) the largest local maximum and minimum in those windows, the
#     extreme sample where there is no local one.
#   O3. Which trials enter the ERP. The paper says that each task had 160 presentations and that
#     more than 100 valid epochs were required, and nothing on leaving out the 20% of targets.
#     Readings: (a) all valid epochs; (b) non-target epochs only.
#   O4. The emotional faces ERP. Readings: (a) all valid epochs averaged together; (b) one ERP per
#     expression, then their mean.
#   O5. The participant excluded for bad data quality is not named. The one who fails the rule of
#     more than 100 epochs is taken; if none or several fail, this is reported with the sample used.
# Not open: per-electrode amplitudes are taken first and then averaged ("the mean of the amplitudes
# was calculated for left ... and right ... electrodes"). Filter design is a standard choice.
#
# Tolerances. 10% of the reported value, or one participant of the group (100/N percentage points)
# where that is larger, because the paper's percentages are counts of people and cannot differ by
# less than one person. For the sample of 98, one participant is 1.02 points.
#
# Disagreements inside the paper, for the author:
#   - Results, "all patterns", says that reversed language is the most common 1rFS pattern for
#     females, "shown by" all three groups, and the most common in all three male groups. In Table
#     5 left-handed females have reversed emotional faces more often (3 against 1) and right-handed
#     males have the two equally often (2 and 2). The claim is judged on the pooled sexes.
#   - 27% of right-handed females with reversed language is 27.8% elsewhere (5 of 18).
#   - 83.6% for faces and emotional faces on the same side is 82 of 98, 83.7%.
#   - The Discussion says that none of the differences among right-handers reached significance; the
#     Results report rTFS as rarer than each other pattern there.
#   - For mixed-handed females the Results name only TFS against rTFS (p adj = 0.007). The
#     printed counts also give TFS against 1rFS (14 against 2) as significant, near 0.02.
#   - Supplement B gives 32.8% typical faces for right-handed males by the mean amplitude; its
#     Supplementary Figure 4 prints 31.8% (7 of 22). It writes "mean amplitude" twice where the
#     second must be peak-to-peak (50% typical words), says "right-handers" for right-handed males,
#     and leaves out one pattern in each list (reversed emotional faces, about 9.2% by peak-to-peak
#     and 4.1% by mean amplitude, from the figures).
'''
C=[]
def ex(q,v,n,unit='%'): return dict(quantity=q,value=v,tolerance=round(max(.1*v,100/n),2),unit=unit)
def st(p,about=None,test=None,statistic=None,rel=None,corr=None,n=None,ci=None):
    d={}
    if about:d['about']=about
    if test:d['test']=test
    if statistic:d['statistic']=statistic
    d['p']=p
    if rel:d['p_relation']=rel
    if corr:d['corrected']=corr
    if ci:d['ci']=dict(level=.95,low=ci[0],high=ci[1],unit="Cramer's V")
    if n:d['n']=n
    return d
def c(id,statement,source,quote,criterion,expected=None,statistics=None,inferred=None):
    d=dict(id=id,statement=statement,source=source)
    if quote:d['quote']=quote
    if inferred:d['inferred']=inferred
    if statistics:d['statistics']=statistics
    if expected:d['expected']=expected
    d['criterion']=criterion
    C.append(d)
IND='chi-square test of independence, Monte Carlo p'
GOF='chi-square test between patterns within the group, Monte Carlo p'
PW='pairwise chi-square test'
H='Holm'
S1='Results, Patterns of hemispheric asymmetry across tasks, '
S2='Results, Patterns of hemispheric segregation, paragraph 1; Figure 2'
S3='Results, Hemispheric segregation by handedness (left and right), '
S4='Results, Hemispheric segregation by handedness (left, right, and mixed), '
S5='Results, Hemispheric segregation by sex, '
S6='Results, Hemispheric segregation by sex and handedness, '
S7='Results, Hemispheric segregation by handedness and sex across all patterns, '
CLS='Classes from [M]. '
PAT='Patterns from [M] and [P]. '
VAL=' Reproduced when every value is within tolerance and '
PART=' Partially reproduced when only part of this holds.'

c('task-compliance','Participants made few errors in the tasks, with a median of two (misses and false alarms) in the words task and one in the faces and emotional faces tasks.',
 'Methods, EEG tasks','Task compliance was high, with a median of two errors (misses and false alarms) in the words task and one in the faces and emotional faces tasks',
 'Errors per participant and task are misses (a target without a press of the space button) plus false alarms (a press to a non-target); targets are animal names, or female faces (Methods, EEG tasks). The median is over the 98 participants. The paper does not give the time in which a press counts. The readings are (a) any press before the next stimulus; (b) a press within the 800 ms of the epoch. It also does not say whether the two face tasks are counted apart or pooled; the readings are (c) one median per task; (d) one over both tasks\' values. Reproduced when the medians match under one combination of these. The tolerance of 10% admits only the printed medians.',
 [dict(quantity='median errors, words task',value=2,tolerance=.2,unit='errors'),dict(quantity='median errors, faces and emotional faces tasks',value=1,tolerance=.1,unit='errors')])

c('fig1-typical-most-common','In each of the three tasks typical lateralization (left for words, right for faces and emotional faces) is more common than atypical lateralization over all participants, with large differences between the groups.',
 S1+'paragraph 1; Figure 1','As expected, the typical lateralization was overall the most common pattern, however with large differences between the groups',
 CLS+'The share of typical participants per task, over the 98. The expected values are not printed as such; they are the counts of Table 5 summed over groups and patterns (54, 62 and 73 of 98).'+VAL+'each is above 50%.'+PART+' The share per sex and handedness group is reported; no test of this overall statement is given in the paper.',
 [ex('typical lateralization, emotional faces task',55.1,98),ex('typical lateralization, faces task',63.3,98),ex('typical lateralization, words task',74.5,98)])

c('fig1-no-group-difference','The share of typical and atypical lateralization does not differ between the six groups of sex and handedness in any of the three tasks.',
 S1+'paragraph 2; Figure 1','The chi-square tests did not show differences in lateralization between all groups for any of the tasks',
 'A claim of absence, judged on the paper\'s test. '+CLS+'Per task, test [B] on the table of six groups by typical or atypical, with the three p-values Holm-corrected over tasks. Reproduced when all three corrected p-values are 0.05 or more; not reproduced when any is below. Cramer\'s V is given for each.',
 statistics=[st(.12,'emotional faces',IND,'X2 = 11.64, V = 0.26',corr=H,ci=(0,.44),n='98 participants in six groups'),st(.341,'faces',IND,'X2 = 5.70, V = 0.08',corr=H,ci=(0,.29),n='98 participants in six groups'),st(.3,'words',IND,'X2 = 8.06, V = 0.18',corr=H,ci=(0,.36),n='98 participants in six groups')])

c('fig1-emotional-faces-female-residuals','In the emotional faces task left-handed females show typical lateralization less often than expected (28.6%) and mixed-handed females more often than expected (76.2%).',
 S1+'paragraph 2; Figure 1','residual analysis suggested that during the emotional faces task, left-handed females showed a lower-than-expected proportion of typical lateralization (28.6%; SRM = −2.16) and mixed-handed females showed a higher-than-expected proportion of typical lateralization (76.2%; SRM = 2.19)',
 CLS+'Residuals [B] of the emotional faces table of six groups by typical or atypical.'+VAL+'the residual for typical lateralization is below -2 in left-handed females and above 2 in mixed-handed females.'+PART,
 [ex('typical, emotional faces, left-handed females',28.6,14),ex('typical, emotional faces, mixed-handed females',76.2,21),dict(quantity='SRM, left-handed females',value=-2.16,tolerance=.22),dict(quantity='SRM, mixed-handed females',value=2.19,tolerance=.22)][:2])

c('fig1-faces-mixed-male-residual','In the faces task only mixed-handed males depart from expectation, with less typical lateralization than expected (30.0%).',
 S1+'paragraph 2; Figure 1','For the faces task, only mixed-handed males showed a lower-than-expected proportion of typical lateralization (30.0%; SRM = −2.30)',
 CLS+'Residuals [B] of the faces table of six groups by typical or atypical.'+VAL+'the residual for typical lateralization is below -2 in mixed-handed males (printed -2.30) and within 2 of zero in the five other groups.'+PART,
 [ex('typical, faces, mixed-handed males',30.0,10)])

c('fig1-words-no-residual','In the words task no group departs from the expected share of typical lateralization.',
 S1+'paragraph 2; Figure 1','For the words task, no differences between the groups were identified',
 'A claim of absence. '+CLS+'Residuals [B] of the words table of six groups by typical or atypical. Reproduced when no residual is beyond |2|; not reproduced when any is. The largest residual is given.')

c('fig1-words-typical-two-groups','In the words task mixed-handed females and right-handed males show left lateralization more often than chance.',
 S1+'paragraph 3; Figure 1','After correction for multiple comparisons, only mixed-handed females ( p adj = 0.004) and right-handed males ( p adj =0.015) showed a significantly higher than chance proportion of typical lateralization during the words task (compared to atypical lateralization)',
 CLS+'Tests [N]. The expected shares are those printed in the words row of Supplementary Figure 4 of Supplement B, which uses the main analysis\'s measure (86.4% is also in its text).'+VAL+'the corrected p is below 0.05 with more than half typical in both groups.'+PART,
 [ex('typical, words, mixed-handed females',90.5,21),ex('typical, words, right-handed males',86.4,22)],
 [st(.004,'mixed-handed females','binomial test against 50%',corr=H,n='21 participants'),st(.015,'right-handed males','binomial test against 50%',corr=H,n='22 participants')])

c('fig1-no-other-group-above-chance','No other group in any task shows a share of typical lateralization different from chance.',
 S1+'paragraph 3; Figure 1','No other group showed such a pattern during any of the tasks, suggesting that typical and atypical lateralization do not differ within each task and group',
 'A claim of absence, judged on the paper\'s test. '+CLS+'Tests [N]. Reproduced when the corrected p is 0.05 or more in the 16 combinations of group and task other than words in mixed-handed females and in right-handed males; not reproduced when any is below. The shares and the smallest p are given.')

c('disc-atypical-majority-groups','Atypical lateralization is in the majority among mixed-handed males for faces (70.0%) and emotional faces (70.0%), and among left-handed females (71.4%) and left-handed males (53.8%) for emotional faces.',
 'Discussion, paragraph 1; Figure 1','mixed-handed males showed a heightened proportion of atypical lateralization during the faces (70.0%) and emotional faces (70.0%) task. The same was true for left-handed females (71.4%) and left-handed males (53.8%) during the emotional faces task',
 CLS+'Shares of atypical participants.'+VAL+'each is above 50%.'+PART+' A description, with no test in the paper beyond those of the claims above.',
 [ex('atypical, faces, mixed-handed males',70.0,10),ex('atypical, emotional faces, mixed-handed males',70.0,10),ex('atypical, emotional faces, left-handed females',71.4,14),ex('atypical, emotional faces, left-handed males',53.8,13)])

c('fig2-tfs-most-common','Typical functional segregation (language left, faces and emotional faces right) is the most common of the eight patterns, in 36.7% of participants.',
 S2,'TFS was the most common pattern with 36.7% of participants showing this pattern',
 PAT+'Share of the 98 participants.'+VAL+'no other of the eight patterns is as frequent.'+PART+' The paper reports no test of TFS against the other patterns in the whole sample, so none is asked for.',
 [ex('participants with TFS',36.7,98)])

c('fig2-pattern-distribution','All eight patterns occur. After TFS come faces and emotional faces reversed (26.5%), language reversed (14.3%), emotional faces reversed (9.2%), rTFS (6.1%), language and emotional faces reversed (3.1%), faces and language reversed (2.0%) and faces reversed (2.0%).',
 S2,'26.5% of participants showed a pattern where faces and emotional faces showed a reverse lateralization ... Another 14.3% of participants show a pattern of reversed language lateralization ... with reversed emotional faces lateralization was shown by 9.2% of participants. RTFS was displayed by 6.1% of all participants ... was shown by 3.1% of participants. 2.0% of participants showed an atypical face lateralization to the left together with an atypical language lateralization to the right. Another 2.0% of participants showed an atypical left lateralization for faces',
 PAT+'Shares of the 98 participants.'+VAL+'all eight patterns occur. Partially reproduced when at least four of the seven values are within tolerance.',
 [ex('faces and emotional faces reversed (all left)',26.5,98),ex('language reversed (all right)',14.3,98),ex('emotional faces reversed',9.2,98),ex('rTFS',6.1,98),ex('language and emotional faces reversed',3.1,98),ex('faces and language reversed',2.0,98),ex('faces reversed',2.0,98)])

c('fig2-crowding-common','Crowding of all three functions in one hemisphere is common, all left being the second and all right the third most common pattern.',
 'Discussion, paragraph 3; Figure 2','crowding of all functions in one hemisphere are the 2nd and 3rd most common patterns within our data',
 PAT+'All left is faces and emotional faces reversed; all right is language reversed. Reproduced when they rank second and third among the eight patterns by share of the 98 participants. Partially reproduced when both are among the three most common in another order.')

c('fig2-rtfs-not-rarest','Complete reversal (rTFS, 6.1%) is not the rarest pattern, as patterns that split faces from emotional faces with reversed language are rarer.',
 'Discussion, paragraph 2; Figure 2','a complete reversal of asymmetries was found in 6.1% of participants and is therefore not the least common pattern. A split-up of processing emotional and neutral faces, especially with a reversed language lateralization occurred less often than the complete reversal',
 PAT+'The split patterns with reversed language are faces and language reversed, and emotional faces and language reversed.'+VAL+'each of these two is less frequent than rTFS.'+PART,
 [ex('participants with rTFS',6.1,98)])

c('fig2-two-reversals-not-rarer','Contrary to the segregation bias model\'s prediction, patterns with one reversal are not more prevalent than patterns with two. The most common pattern after TFS has two reversals.',
 'Discussion, paragraph 2; Figure 2','that the 1rFS pattern will be more prevalent than the 2rFS pattern (4th hypothesis) ... Furthermore, the 2rFS pattern was the 2nd most common pattern (reversal of face and emotional faces) with 26.5% of participants showing this crowding of functions in the left hemisphere',
 PAT+'Shares of the 98 participants with 1rFS and with 2rFS. The expected totals are the sums of the printed shares\' counts (Table 5, 25 and 31 of 98).'+VAL+'2rFS is at least as frequent as 1rFS.'+PART+' The paper reports no test of the two in the whole sample.',
 [ex('participants with 1rFS',25.5,98),ex('participants with 2rFS',31.6,98)])

c('disc-language-faces-same-hemisphere','Language and faces lie in the same hemisphere in 45.9% of participants.',
 'Discussion, paragraph 3','45.9% of participants show a segregation pattern, where language and face processing are located within the same hemisphere',
 'Classes from [M]. The share of the 98 participants whose words task and faces task are lateralized to the same side (45 of 98 in Table 5). Reproduced when the value is within tolerance.',
 [ex('language and faces in the same hemisphere',45.9,98)])

c('disc-faces-emotional-faces-same-hemisphere','Faces and emotional faces lateralize to the same hemisphere in 83.6% of participants, and split between hemispheres in 16.3%.',
 'Discussion, paragraphs 3 and 4','face and emotional face perception lateralize to the same hemisphere in 83.6% of participants ... of face and emotional faces which was seen in 16.3% of participants',
 'Classes from [M]. Shares of the 98 participants whose two face tasks are lateralized to the same and to opposite sides. Reproduced when both values are within tolerance.',
 [ex('faces and emotional faces in the same hemisphere',83.6,98),ex('faces and emotional faces in different hemispheres',16.3,98)])

c('disc-emotional-faces-left','Emotional faces are lateralized to the left in 44.9% of participants.',
 'Discussion, paragraph 4','Across all segregation patterns, emotion was lateralized to the left in 44.9% of participants, suggesting a variable pattern across participants',
 'Classes from [M]. The share of the 98 participants lateralized to the left in the emotional faces task. Reproduced when the value is within tolerance.',
 [ex('emotional faces lateralized to the left',44.9,98)])

c('fig3-two-handedness-no-difference','Left- and right-handers, divided at an EHI of zero, do not differ in their segregation patterns, and no single pattern stands out in the residuals.',
 S3+'paragraph 1; Figure 3; Table 1','Dividing the sample into left- (EHI < 0) and right- (EHI >0) handers did not show the expected higher proportion of TFS in right-handers ... This, however, is not reflected in the residual analysis, where none of the values were above our threshold of |2|',
 'A claim of absence, judged on the paper\'s test. '+PAT+'Two groups from [H]; test [B] on groups by TFS, 1rFS, 2rFS and rTFS. Reproduced when p is 0.05 or more and no residual is beyond |2|; partially reproduced when p is 0.05 or more and a residual is beyond |2|; not reproduced when p is below 0.05. V is given.',
 statistics=[st(.191,test=IND,statistic='X2 = 4.87, V = 0.14',ci=(0,.35),n='44 left-handers and 54 right-handers')])

c('fig3-tfs-share-two-handedness','Descriptively, TFS is more frequent in right-handers (42.6%) than in left-handers (29.5%), divided at an EHI of zero.',
 S3+'paragraph 1; Figure 3','while 42.6% of the right-handers showed an TFS pattern, only 29.5% of the left-handers showed TFS',
 PAT+'Two groups from [H].'+VAL+'the share is higher in right-handers.'+PART,
 [ex('TFS, right-handers (EHI above 0)',42.6,54),ex('TFS, left-handers (EHI 0 or below)',29.5,44)])

c('table1-left-no-pattern-difference','Among left-handers (EHI of zero or below) the four segregation patterns do not differ in frequency.',
 S3+'paragraph 2; Table 1','Left-handers did not show significant differences between all segregation patterns ( X 2 = 5.09, p = 0.171)',
 'A claim of absence, judged on the paper\'s test. '+PAT+'Two groups from [H]; the omnibus test [W] in left-handers. Reproduced when p is 0.05 or more; not reproduced when it is below.',
 statistics=[st(.171,test=GOF,statistic='X2 = 5.09',n='44 left-handers')])

c('table1-right-rtfs-rarer','Among right-handers (EHI above zero) the patterns differ in frequency, because rTFS is rarer than 1rFS, 2rFS and TFS, which do not differ from each other.',
 S3+'paragraph 2; Table 1','Right-handers, on the other hand, showed significant differences between the patterns ( X 2 = 18.74, p < 0.001). Post-hoc tests showed that this difference was most likely driven by the difference between rTFS and 1rFS ( p adj = 0.004), 2rFS ( p adj = 0.002), and typical ( p adj < 0.001). No differences between typical, 1rFS, and 2rFS were found',
 PAT+'Two groups from [H]; tests [W] in right-handers. Reproduced when the omnibus p is below 0.05, rTFS is rarer than each of the three others at corrected p below 0.05, and no pair among TFS, 1rFS and 2rFS has corrected p below 0.05. Partially reproduced when the omnibus test holds and only some of the pairs come out this way.',
 statistics=[st(.001,'all four patterns',GOF,'X2 = 18.74','<',n='54 right-handers'),st(.004,'rTFS against 1rFS',PW,corr=H),st(.002,'rTFS against 2rFS',PW,corr=H),st(.001,'rTFS against TFS',PW,rel='<',corr=H)])

c('fig4-three-handedness-no-difference','Left-, mixed- and right-handers do not differ significantly in their segregation patterns.',
 S4+'paragraph 1; Figure 4; Table 2','slightly different patterns of hemispheric segregation across all three groups, which, however, failed to get statistically significant',
 'A claim of absence, judged on the paper\'s test. '+PAT+'Three groups from [H]; test [B] on groups by TFS, 1rFS, 2rFS and rTFS. Reproduced when p is 0.05 or more; not reproduced when it is below. V is given.',
 statistics=[st(.162,test=IND,statistic='X2 = 9.16, V = 0.13',ci=(0,.17),n='27 left-, 31 mixed- and 40 right-handers')])

c('fig4-tfs-share-three-handedness','TFS is shown by 40.0% of right-handers, 48.4% of mixed-handers and only 18.5% of left-handers, who show it less often than expected.',
 S4+'paragraph 1; Figure 4; Table 2','the percentage of TFS was 40.0% in the right-handed group, 48.4% in the mixed -handed group, but only 18.5% in the left -handed group ... inspection of SRM suggested a tendency for left-handers to show TFS less often than expected (18.5%; SRM = −2.31)',
 PAT+'Three groups from [H]; residuals [B] of the table of three groups by four patterns.'+VAL+'the residual of TFS in left-handers is below -2.'+PART,
 [ex('TFS, right-handers',40.0,40),ex('TFS, mixed-handers',48.4,31),ex('TFS, left-handers',18.5,27)])

c('fig4-rtfs-least-common','rTFS is the least common pattern in left-, mixed- and right-handers, with only 2.5% of right-handers showing it, while 2rFS is relatively frequent in left-handers (40.7%).',
 S4+'paragraph 1; Figure 4; Table 2','Across all groups, rTFS is the least common pattern, with only 2.5% of right-handers showing this pattern. Interestingly, left-handers seem to show a relatively high percentage of 2rFS (40.7%)',
 PAT+'Three groups from [H].'+VAL+'rTFS is the rarest of TFS, 1rFS, 2rFS and rTFS in each of the three groups.'+PART,
 [ex('rTFS, right-handers',2.5,40),ex('2rFS, left-handers',40.7,27)])

c('table2-left-no-pattern-difference','Among left-handers (EHI below -60) the four segregation patterns do not differ in frequency.',
 S4+'paragraph 2; Table 2','no significant differences between all patterns for left-handers ( X 2 = 7.22, p = 0.068)',
 'A claim of absence, judged on the paper\'s test. '+PAT+'Three groups from [H]; the omnibus test [W] in left-handers. Reproduced when p is 0.05 or more; not reproduced when it is below.',
 statistics=[st(.068,test=GOF,statistic='X2 = 7.22',n='27 left-handers')])

c('table2-right-rtfs-rarer','Among right-handers (EHI above 60) the patterns differ in frequency, with rTFS rarer than TFS, 1rFS and 2rFS and no difference among those three.',
 S4+'paragraph 2; Table 2','For the right-handers ( X 2 = 12.2, p = 0.007) ... Within the group of right-handers, there seem to be differences between the number of occurrences of rTFS and TFS ( p adj = 0.004), 1rFS ( p adj = 0.015), and 2rFS ( p adj = 0.026) functions. No differences were found between the TFS, 1rFS, and 2rFS functions',
 PAT+'Three groups from [H]; tests [W] in right-handers. Reproduced when the omnibus p is below 0.05, rTFS is rarer than each of the three others at corrected p below 0.05, and no pair among TFS, 1rFS and 2rFS has corrected p below 0.05. Partially reproduced when the omnibus test holds and only some of the pairs come out this way.',
 statistics=[st(.007,'all four patterns',GOF,'X2 = 12.2',n='40 right-handers'),st(.004,'rTFS against TFS',PW,corr=H),st(.015,'rTFS against 1rFS',PW,corr=H),st(.026,'rTFS against 2rFS',PW,corr=H)])

c('table2-mixed-tfs-over-rtfs','Among mixed-handers the patterns differ in frequency, and only the difference between TFS and rTFS survives correction.',
 S4+'paragraph 2; Table 2','mixed-handers ( X 2 = 11.71, p = 0.007) significant differences were found ... For mixed-handers, only the difference between rTFS and TFS survived correction for multiple comparisons ( p adj = 0.040)',
 PAT+'Three groups from [H]; tests [W] in mixed-handers. Reproduced when the omnibus p is below 0.05, TFS is more frequent than rTFS at corrected p below 0.05, and no other pair has corrected p below 0.05. Partially reproduced when the omnibus test holds and the pairs come out otherwise.',
 statistics=[st(.007,'all four patterns',GOF,'X2 = 11.71',n='31 mixed-handers'),st(.04,'TFS against rTFS',PW,corr=H)])

c('disc-right-handers-model-order','Among right-handers the patterns are ordered as the segregation bias model predicts (TFS 40%, 1rFS 30%, 2rFS 27.5%, rTFS 2.5%), while the whole sample does not keep this order.',
 'Discussion, paragraph 2; Table 2','when considering right-handers separately, the ordering is at least numerically consistent with the model\'s predictions (TFS 40%, 1rFS 30%, 2rFS 27.5%, rTFS 2.5%), whereas this ordering is not preserved in the sample as a whole',
 PAT+'Right-handers of the three groups in [H].'+VAL+'the order TFS, 1rFS, 2rFS, rTFS holds in right-handers and not in the 98 participants.'+PART+' The order is descriptive; in right-handers 1rFS and 2rFS differ by one participant.',
 [ex('TFS, right-handers',40,40),ex('1rFS, right-handers',30,40),ex('2rFS, right-handers',27.5,40),ex('rTFS, right-handers',2.5,40)])

c('fig5-sex-no-difference','Females and males do not differ in their segregation patterns.',
 S5+'paragraph 1; Figure 5; Table 3','Investigating whether males and females show diverging patterns of hemispheric segregation revealed no significant differences between both sexes',
 'A claim of absence, judged on the paper\'s test. '+PAT+'Test [B] on sex by TFS, 1rFS, 2rFS and rTFS. Reproduced when p is 0.05 or more; not reproduced when it is below. V is given.',
 statistics=[st(.765,test=IND,statistic='X2 = 1.21, V = 0.00',ci=(0,.25),n='53 females and 45 males')])

c('fig5-shares-by-sex','TFS is shown by 41.5% of females and 31.1% of males, and rTFS is the rarest pattern in both (5.7% and 6.7%).',
 S5+'paragraph 1; Figure 5; Table 3','females showed about 41.5% and males 31.1% of TFS. In both groups, the rTFS pattern is the rarest, with 5.7% of females and 6.7% of males showing this pattern',
 PAT+'Shares per sex.'+VAL+'TFS is more frequent in females than in males and rTFS is the rarest of the four patterns in each sex.'+PART,
 [ex('TFS, females',41.5,53),ex('TFS, males',31.1,45),ex('rTFS, females',5.7,53),ex('rTFS, males',6.7,45)])

c('table3-females-pattern-difference','Among females the patterns differ in frequency, with rTFS rarer than TFS and than 2rFS.',
 S5+'paragraph 2; Table 3','females displayed significant differences between the segregation patterns ( X 2 = 13.94, p = 0.003), with significant differences between the rTFS and TFS ( p adj = 0.001), as well as between rTFS and 2rFS ( p adj = 0.046)',
 PAT+'Tests [W] in females. Reproduced when the omnibus p is below 0.05 and rTFS is rarer than TFS and than 2rFS at corrected p below 0.05. Partially reproduced when the omnibus test holds with one of the two pairs or neither. The other pairs are reported.',
 statistics=[st(.003,'all four patterns',GOF,'X2 = 13.94',n='53 females'),st(.001,'rTFS against TFS',PW,corr=H),st(.046,'rTFS against 2rFS',PW,corr=H)])

c('table3-males-pattern-difference','Among males the patterns differ in frequency, and only the difference between 2rFS and rTFS survives correction.',
 S5+'paragraph 2; Table 3','A similar pattern was also observed in males ( X 2 = 8.78, p = 0.032), however, only the comparison between 2rFS and rTFS survived correction for multiple comparisons ( p adj = 0.027)',
 PAT+'Tests [W] in males. Reproduced when the omnibus p is below 0.05, 2rFS is more frequent than rTFS at corrected p below 0.05, and no other pair has corrected p below 0.05. Partially reproduced when the omnibus test holds and the pairs come out otherwise.',
 statistics=[st(.032,'all four patterns',GOF,'X2 = 8.78',n='45 males'),st(.027,'2rFS against rTFS',PW,corr=H)])

c('fig6-males-handedness-no-difference','Among males, left-, mixed- and right-handers do not differ in the frequency of the four patterns.',
 S6+'paragraph 1; Figure 6; Table 4','Investigating the relationship between handedness and hemispheric segregation separately for males and females showed no significant effects for the males',
 'A claim of absence, judged on the paper\'s test. '+PAT+'Males, three groups from [H]; test [B] on groups by TFS, 1rFS, 2rFS and rTFS. Reproduced when p is 0.05 or more; not reproduced when it is below. V is given.',
 statistics=[st(.065,test=IND,statistic='X2 = 11.66, V = 0.25',ci=(0,.44),n='13 left-, 10 mixed- and 22 right-handed males')])

c('fig6-females-handedness-difference','Among females, handedness groups differ in the frequency of the four patterns.',
 S6+'paragraph 1; Figure 6; Table 4','However, for the females the test reached significance',
 PAT+'Females, three groups from [H]; test [B] on groups by TFS, 1rFS, 2rFS and rTFS. Reproduced when p is below 0.05; not reproduced otherwise. V is given.',
 statistics=[st(.036,test=IND,statistic='X2 = 12.87, V = 0.26',ci=(0,.42),n='14 left-, 21 mixed- and 18 right-handed females')])

c('fig6-mixed-females-tfs','The difference among females comes from mixed-handed females, who show TFS more often (66.7%) and 1rFS less often (9.5%) than expected.',
 S6+'paragraph 1; Figure 6; Table 4','these differences seem to be driven by the mixed-handed females, who tend to show more often than expected the TFS (66.7%; RSM = 3.01) and less often than expected the 1rFS pattern (9.5%; RSM=-2.06)',
 PAT+'Females, three groups from [H]; residuals [B] of the table of three groups by four patterns.'+VAL+'in mixed-handed females the residual is above 2 for TFS and below -2 for 1rFS.'+PART,
 [ex('TFS, mixed-handed females',66.7,21),ex('1rFS, mixed-handed females',9.5,21)])

c('fig6-males-tfs-by-handedness','Half of right-handed males show TFS, more than expected, against only 15.4% of left-handed and 10.0% of mixed-handed males.',
 S6+'paragraph 1; Figure 6; Table 4','the proportion of TFS in males was 50%, while only 15.4% and 10.0% of the left-handed and mixed-handed males, respectively, showed a typical pattern of segregation ... only suggested a slightly higher proportion of TFS in right-handers (50.0%; RSM = 2.68)',
 PAT+'Males, three groups from [H]; residuals [B] of the table of three groups by four patterns. The 50% printed for "males" is that of right-handed males (Table 4, 11 of 22).'+VAL+'the residual of TFS in right-handed males is above 2.'+PART,
 [ex('TFS, right-handed males',50.0,22),ex('TFS, left-handed males',15.4,13),ex('TFS, mixed-handed males',10.0,10)])

c('fig6-males-2rfs-most-common','In left- and mixed-handed males 2rFS is the most common pattern (46.2% and 50.0%).',
 S6+'paragraph 1; Figure 6; Table 4','For the left- and mixed-handed males a pattern of 2rFS seemed to be the most common, with 46.2% (left-handers) and 50.0% (mixed-handers)',
 PAT+'Males, three groups from [H].'+VAL+'2rFS is the most frequent of TFS, 1rFS, 2rFS and rTFS in both groups.'+PART,
 [ex('2rFS, left-handed males',46.2,13),ex('2rFS, mixed-handed males',50.0,10)])

c('table4-right-males-tfs-over-rtfs','Among right-handed males the patterns differ in frequency, mostly through TFS being more frequent than rTFS.',
 S6+'paragraph 2; Table 4','significant differences between segregation patterns for right-handed males ( X 2 = 9.27, p = 0.026) which was mostly driven by the difference between TFS and rTFS ( p adj = 0.046)',
 PAT+'Tests [W] in right-handed males, three groups from [H]. Reproduced when the omnibus p is below 0.05 and TFS is more frequent than rTFS at corrected p below 0.05. Partially reproduced when only the omnibus test holds.',
 statistics=[st(.026,'all four patterns',GOF,'X2 = 9.27',n='22 right-handed males'),st(.046,'TFS against rTFS',PW,corr=H)])

c('table4-mixed-females-tfs-over-rtfs','Among mixed-handed females the patterns differ in frequency, mostly through TFS being more frequent than rTFS.',
 S6+'paragraph 2; Table 4','For mixed-handed females, a significant effect was found (X 2 = 20.33, p < 0.001) which was mostly driven by the significant difference between rTFS and TFS ( p adj = 0.007)',
 PAT+'Tests [W] in mixed-handed females, three groups from [H]. Reproduced when the omnibus p is below 0.05 and TFS is more frequent than rTFS at corrected p below 0.05. Partially reproduced when only the omnibus test holds. The other pairs are reported and do not decide the outcome (see the header on TFS against 1rFS).',
 statistics=[st(.001,'all four patterns',GOF,'X2 = 20.33','<',n='21 mixed-handed females'),st(.007,'TFS against rTFS',PW,corr=H)])

c('table4-other-groups-no-pattern-difference','The patterns do not differ in frequency among left-handed males, mixed-handed males, right-handed females or left-handed females. No left-handed male shows rTFS.',
 S6+'paragraph 2; Table 4','For left-handed males ( X 2 = 7.00, p = 0.068) and mixed-handed males ( X 2 = 3.60, p =0.434) no significant differences were found, even though it is noticeable that no left-handed male showed the rTFS pattern. For the females, no differences in segregation patterns were found for right-handers ( X 2 = 6.44, p = 0.108) and left-handers ( X 2 = 1.43, p = 0.819)',
 'A claim of absence, judged on the paper\'s test. '+PAT+'The omnibus test [W] in each of the four groups, three handedness groups from [H], with all four patterns counted. Reproduced when p is 0.05 or more in all four; not reproduced when any is below. The number of left-handed males with rTFS is reported beside it.',
 statistics=[st(.068,'left-handed males',GOF,'X2 = 7.00',n='13 participants'),st(.434,'mixed-handed males',GOF,'X2 = 3.60',n='10 participants'),st(.108,'right-handed females',GOF,'X2 = 6.44',n='18 participants'),st(.819,'left-handed females',GOF,'X2 = 1.43',n='14 participants')])

c('fig7-males-2rfs-left-crowding','In right- and mixed-handed males 2rFS consists only of the pattern with faces and emotional faces reversed (all functions left). Left-handed males show all three 2rFS patterns, with that one the most common (30.8%, against 7.7% for each other).',
 S7+'paragraph 1; Figure 7; Table 5','In right- and mixed-handed males, the 2rFS pattern seems to be solely driven by the “emotional faces and faces reversed” pattern (all functions crowding in the left hemisphere). In contrast to that, left-handed males showed all three possible patterns of 2rFS (7.7% language and faces; 30.8% emotional faces and faces; 7.7% emotional faces and language reversed)',
 PAT+'Males, three groups from [H], the eight patterns.'+VAL+'no right- or mixed-handed male shows either other 2rFS pattern.'+PART,
 [ex('faces and emotional faces reversed, left-handed males',30.8,13),ex('language and faces reversed, left-handed males',7.7,13),ex('emotional faces and language reversed, left-handed males',7.7,13)])

c('fig7-females-2rfs-left-crowding','In females the most common 2rFS pattern is faces and emotional faces reversed (all functions left), shown in all three handedness groups. Faces and language reversed occurs only in right-handed females (5.6%), and emotional faces and language reversed only in left-handed females (14.3%).',
 S7+'paragraph 1; Figure 7; Table 5','For the females, the most common 2rFS pattern is a pattern of reversed face and emotional faces lateralization (all functions crowding in the left hemisphere), which is shown by all three handedness groups. Atypical face and language lateralization is only shown by right-handed females (5.6%) and atypical emotional faces and language lateralization only by left-handed females (14.3%)',
 PAT+'Females, three groups from [H], the eight patterns.'+VAL+'faces and emotional faces reversed is the most frequent 2rFS pattern over all females and occurs in each group, and among females each of the other two occurs only in the group named.'+PART,
 [ex('faces and language reversed, right-handed females',5.6,18),ex('emotional faces and language reversed, left-handed females',14.3,14)])

c('fig7-language-reversal-most-common-1rfs','Among patterns with one reversal, reversed language (all functions right) is the most common in both sexes. It is shown by 9.1%, 20% and 23.1% of right-, mixed- and left-handed males and by 27%, 4.8% and 7.1% of right-, mixed- and left-handed females.',
 S7+'paragraph 1; Figure 7; Table 5','the pattern of reversed language lateralization is the most common across all three handedness groups (9.1% in right-handers; 20% in mixed-handers; 23.1% left-handers) ... Across the 1rFS patterns, an atypical language lateralization is the most common pattern (all functions crowding in the right hemisphere), which is shown by 27% of right-handed, 4.8% of mixed-handed, and 7.1% of left-handed women',
 PAT+'Three groups from [H], the eight patterns.'+VAL+'reversed language is the most frequent of the three 1rFS patterns over all males and over all females. The rank is taken over each sex and not in each group, because Table 5 does not have it first in left-handed females and has a tie in right-handed males; the ranks per group are reported.'+PART,
 [ex('language reversed, right-handed males',9.1,22),ex('language reversed, mixed-handed males',20,10),ex('language reversed, left-handed males',23.1,13),ex('language reversed, right-handed females',27,18),ex('language reversed, mixed-handed females',4.8,21),ex('language reversed, left-handed females',7.1,14)])

c('fig7-males-eight-patterns-no-difference','Across all eight patterns, left-, mixed- and right-handed males do not differ.',
 S7+'paragraph 2; Figure 7; Table 5','shows no differences in functional segregation between right-, left-, and mixed-handed males',
 'A claim of absence, judged on the paper\'s test. '+PAT+'Males, three groups from [H]; test [B] on groups by the eight patterns, a pattern no male shows being left out. Reproduced when p is 0.05 or more; not reproduced when it is below. V and the residual of TFS in right-handed males (printed 2.68) are given.',
 statistics=[st(.125,test=IND,statistic='X2 = 18.98, V = 0.23',ci=(0,.34),n='13 left-, 10 mixed- and 22 right-handed males')])

c('fig7-females-eight-patterns-difference','Across all eight patterns, left-, mixed- and right-handed females differ.',
 S7+'paragraph 2; Figure 7; Table 5','The chi-square test for the females on the other hand did reach significance',
 PAT+'Females, three groups from [H]; test [B] on groups by the eight patterns, a pattern no female shows being left out. Reproduced when p is below 0.05; not reproduced otherwise. V is given.',
 statistics=[st(.007,test=IND,statistic='X2 = 26.23, V = 0.34',ci=(0,.45),n='14 left-, 21 mixed- and 18 right-handed females')])

c('fig7-females-eight-patterns-residuals','The difference among females comes from left-handed females showing emotional faces and language reversed (14.3%), mixed-handed females showing TFS (66.7%) and right-handed females showing language reversed (27.8%), each more often than expected.',
 S7+'paragraph 2; Figure 7; Table 5','this was due to left-handed females showing more often than expected a pattern where emotional faces and language are atypically lateralized (14.3%; RSM = 2.41), mixed-handed females showing more often than expected a TFS pattern (66.7%; RSM = 3.01), and right-handed females having a heightened proportion of reversed language lateralization (27.8%; RSM = 2.25)',
 PAT+'Females, three groups from [H]; residuals [B] of the table of three groups by eight patterns.'+VAL+'the three residuals named are above 2.'+PART,
 [ex('emotional faces and language reversed, left-handed females',14.3,14),ex('TFS, mixed-handed females',66.7,21),ex('language reversed, right-handed females',27.8,18)])

P1='Mean amplitude at 90 to 130 ms in all three tasks (Methods, Exploratory analysis, with the P1 window of Data preparation), averaged over left and right electrodes as in [M]; the side with the more positive value is the side of lateralization. '
A='Supplement A, '
c('supa-p1-right-handers-right','For the mean P1 amplitude, right-handers of both sexes are mostly right-lateralized in all three tasks, most clearly for faces and emotional faces.',
 A+'Patterns of Hemispheric Asymmetry across Tasks, paragraph 2; Supplementary Figure 1','across all tasks, right-handers show an overall right-lateralized P1, especially during the faces and emotions task',
 P1+'The expected values are printed in Supplementary Figure 1. Right-handers from the three groups in [H].'+VAL+'each is above 50% and, in each sex, the words task has the lowest.'+PART,
 [ex('right-lateralized P1, emotional faces, right-handed females',83.3,18),ex('right-lateralized P1, faces, right-handed females',83.3,18),ex('right-lateralized P1, words, right-handed females',66.7,18),ex('right-lateralized P1, emotional faces, right-handed males',77.3,22),ex('right-lateralized P1, faces, right-handed males',81.8,22),ex('right-lateralized P1, words, right-handed males',59.1,22)])

c('supa-p1-mixed-females-emotional-faces','Only mixed-handed females in the emotional faces task (85.7% right) have a P1 lateralized to one side more often than chance.',
 A+'Patterns of Hemispheric Asymmetry across Tasks, paragraph 2; Supplementary Figure 1','only mixed-handed females during the emotions task (85.7% right-lateralized; p.adj=.027) show significantly more right- than leftward lateralization. No other group showed such a pattern during any of the tasks',
 P1+'Tests [N] on the number right-lateralized, 18 tests.'+VAL+'the corrected p is below 0.05 in this group and task and 0.05 or more in the 17 others. Partially reproduced when this group is significant and another is too.',
 [ex('right-lateralized P1, emotional faces, mixed-handed females',85.7,21)],
 [st(.027,test='binomial test against 50%',corr=H,n='21 participants')])

c('supa-p1-pattern-distribution','For the P1, the most common pattern is all three tasks right (39.8%), then words left with both face tasks right (23.5%), all left (12.2%), words right with both face tasks left (10.2%), and the other four at 5.1% or less.',
 A+'Patterns of Hemispheric Segregation, paragraph 1; Supplementary Figure 2','A pattern where all P1 amplitudes are larger over the right hemisphere is the most common pattern (39.8%), followed by a pattern where the P1 amplitude is larger over the right for faces and emotions, but larger over the left for words (23.5%) ... A pattern of all left P1 amplitudes is shown by 12.2% of participants, and 10.2% show a pattern where the P1 amplitude is larger over the left for faces and emotions, but larger over the right for words',
 P1+'Shares of the 98 participants with each combination of sides.'+VAL+'the all-right pattern is the most common. Partially reproduced when it is the most common and at least four of the eight values are within tolerance.',
 [ex('P1, all right',39.8,98),ex('P1, words left, faces and emotional faces right',23.5,98),ex('P1, all left',12.2,98),ex('P1, words right, faces and emotional faces left',10.2,98),ex('P1, words and faces left, emotional faces right',5.1,98),ex('P1, words and emotional faces left, faces right',5.1,98),ex('P1, words and faces right, emotional faces left',3.1,98),ex('P1, words and emotional faces right, faces left',1.0,98)])

c('supa-p1-handedness-no-difference','P1 segregation patterns do not differ between left-, mixed- and right-handers, in males or in females.',
 A+'Hemispheric Segregation by Sex and Handedness, paragraph 1; Supplementary Figure 3','Even though none of the X2-tests did reach significance (males: X2=16.59, p=.138; females: X2=14.67, p=.417)',
 'A claim of absence, judged on the paper\'s test. '+P1+'Per sex, three groups from [H]; test [B] on groups by the eight combinations of sides, a combination nobody of that sex shows being left out. Reproduced when both p-values are 0.05 or more; not reproduced when either is below.',
 statistics=[st(.138,'males',IND,'X2 = 16.59',n='13 left-, 10 mixed- and 22 right-handed males'),st(.417,'females',IND,'X2 = 14.67',n='14 left-, 21 mixed- and 18 right-handed females')])

c('supa-p1-males-all-right','Among males, the P1 is larger on the right in all three tasks more often than expected in right-handers (50%) and less often in left-handers (7.7%), and mixed-handers show the all-left pattern more often than expected (40.0%).',
 A+'Hemispheric Segregation by Sex and Handedness, paragraph 1; Supplementary Figure 3','residual analysis for the male participants suggest a higher than expected proportion of “all left” P1 patterns (40.0%; RSM=2.42) for mixed-handed males, a higher than expected proportion of “all right” patterns (50%, RSM=2.68) for right-handed males, and a lower than expected “all right” pattern (7.7%, RSM=-2.16) in left-handed males',
 P1+'Males, three groups from [H]; residuals [B] of the table of groups by combinations of sides.'+VAL+'the residual is above 2 for all left in mixed-handers and all right in right-handers, and below -2 for all right in left-handers.'+PART,
 [ex('P1 all left, mixed-handed males',40.0,10),ex('P1 all right, right-handed males',50,22),ex('P1 all right, left-handed males',7.7,13)])

B='Supplement B, '
PP='Supplement B measure, peak-to-peak amplitude in all three tasks, otherwise as in [M]. '
MM='Supplement B measure, mean amplitude at 130 to 220 ms in all three tasks, otherwise as in [M]. '
c('supb-p2p-words-no-lateralization','With the peak-to-peak amplitude the left lateralization of the words task is lost. No group differs from chance, the groups do not differ, and typical lateralization in right-handed males falls from 86.4% to 50%, while left-handed females keep 71.4%.',
 B+'Peak-to-Peak amplitude across all tasks, Patterns of Hemispheric Asymmetry across Tasks, paragraph 1; Supplementary Figure 1','While right-handers showed 86.4% typical lateralization using the mean amplitude, only 50% showed a typical lateralization ... Except for left-handed females (where 71.4% show typical lateralization), all other participant groups seem to show almost equal parts of typically and atypically lateralized participants ... None of the pairwise comparisons between typical and atypical lateralization during the words task got significant, for any of the participant groups',
 PP+'Words task. "Right-handers" are right-handed males, whose values these are in Supplementary Figures 1 and 4. Tests [N] with Holm over 18, and test [B] on the six groups with Holm over the three tasks, as in the main analysis, which the supplement says it repeats.'+VAL+'no binomial test in the words task and not the chi-square test has corrected p below 0.05.'+PART,
 [ex('typical, words, peak-to-peak, right-handed males',50,22),ex('typical, words, peak-to-peak, left-handed females',71.4,14)],
 [st(.706,'six groups, words task',IND,'X2 = 3.28, V = 0.00',corr=H,ci=(0,.18),n='98 participants'),st(.999,'typical against atypical, words task, every group','binomial test against 50%',rel='>',corr=H)])

c('supb-p2p-pattern-distribution','With the peak-to-peak amplitude in all tasks, language reversed becomes the most common pattern (29.6%), followed by faces and emotional faces reversed (22.4%) and TFS (21.4%), with rTFS at 10.2%.',
 B+'Peak-to-Peak amplitude across all tasks, Patterns of Hemispheric Segregation, paragraph 1; Supplementary Figure 2','the analysis using the peak-to-peak amplitude shows the highest proportion of the pattern with reversed language (29.6% vs. 14.3% in the main analysis). This is followed by the pattern with reversed faces and emotional faces (22.4% vs. 26.5% in the main analysis). Typical segregation was only found in 21.4% (vs. 36.7% in the main analysis) of participants. The rTFS pattern was shown by 10.2% of participants',
 PP+'Patterns from [P], shares of the 98 participants.'+VAL+'language reversed is the most common pattern. Partially reproduced when it is the most common and TFS is less frequent than in the main analysis, but a value is outside its tolerance.',
 [ex('language reversed',29.6,98),ex('faces and emotional faces reversed',22.4,98),ex('TFS',21.4,98),ex('rTFS',10.2,98),ex('faces and language reversed',1.0,98),ex('faces reversed',3.1,98),ex('emotional faces and language reversed',3.1,98)])

c('supb-mean-faces-reversal','With the mean amplitude, typical (right) lateralization for faces and emotional faces turns into a minority in right-handed males (31.8% emotional faces, from 63.6%; about 32% faces, from 68.2%) and in right- and mixed-handed females.',
 B+'Mean amplitude across all tasks, Patterns of Hemispheric Asymmetry across Tasks, paragraph 1; Supplementary Figure 4','While in the main analysis 63.6% of right-handed males showed a typical lateralization during the emotional faces task, the analysis using the mean amplitude suggests that only 31.8% show typical lateralization. The same holds true for the faces task, where 68.2% of right-handed males showed typical lateralization in the main analysis, while the analysis using the mean amplitude reveals only 32.8% of typical lateralization. The same can also be observed for right- and mixed-handed females',
 MM+'The first two values by the main measure [M] and the next two by the mean amplitude. The text prints 32.8% for faces and Supplementary Figure 4 prints 31.8%; both are within the tolerance of either.'+VAL+'by the mean amplitude fewer than half of right-handed males, right-handed females and mixed-handed females are typical in both face tasks, against more than half by the main measure.'+PART,
 [ex('typical, emotional faces, main measure, right-handed males',63.6,22),ex('typical, faces, main measure, right-handed males',68.2,22),ex('typical, emotional faces, mean amplitude, right-handed males',31.8,22),ex('typical, faces, mean amplitude, right-handed males',32.8,22)])

c('supb-mean-mixed-males-unchanged','In mixed-handed males the choice of measure makes little difference for the face tasks, with 80% (emotional faces) and 70% (faces) atypical by the mean amplitude against 70% in the main analysis.',
 B+'Mean amplitude across all tasks, Patterns of Hemispheric Asymmetry across Tasks, paragraph 1; Supplementary Figure 4','left- and mixed-handed males show very similar percentages when using the peak-to-peak (main) analysis or the mean amplitude (70% atypical lateralization the main analysis vs. 80% and 70% atypical lateralization in the emotional faces and faces task, respectively, using the mean amplitude)',
 MM+'Left-handed males have 61.5% atypical emotional faces and 38.5% atypical faces by the mean amplitude in Supplementary Figure 4, against 53.8% and 38.5% in Supplementary Figure 1; these are reported beside the values below. Reproduced when both values are within tolerance.',
 [ex('atypical, emotional faces, mean amplitude, mixed-handed males',80,10),ex('atypical, faces, mean amplitude, mixed-handed males',70,10)])

c('supb-mean-pattern-distribution','With the mean amplitude in all tasks, faces and emotional faces reversed (all functions left) is by far the most common pattern (51.0%), and TFS falls to 14.3%.',
 B+'Mean amplitude across all tasks, Patterns of Hemispheric Segregation, paragraph 1; Supplementary Figure 5','Here the pattern with reversed faces and emotional faces shows the highest proportion with 51.0% of participants showing the pattern. This is followed by the typical pattern, which is only shown by 14.3% of participants (vs. 36.7% in the main analysis). A pattern of reversed language is found in 11.2% of participants (vs. 14.3% in the main analysis). The rTFS pattern was shown by 8.2%',
 MM+'Patterns from [P], shares of the 98 participants.'+VAL+'faces and emotional faces reversed is the most common pattern. Partially reproduced when it is the most common and TFS is less frequent than in the main analysis, but a value is outside its tolerance.',
 [ex('faces and emotional faces reversed',51.0,98),ex('TFS',14.3,98),ex('language reversed',11.2,98),ex('rTFS',8.2,98),ex('emotional faces and language reversed',5.1,98),ex('faces reversed',5.1,98),ex('faces and language reversed',1.0,98)])

c('supb-tfs-reduced-by-group','With either uniform measure TFS is less frequent than in the main analysis in each group of sex and handedness, through more reversed language with peak-to-peak and more reversal of both face tasks with the mean amplitude.',
 B+'Hemispheric Segregation by Handedness and Sex across all Patterns, in both parts; Supplementary Figures 3 and 6','typical lateralization is reduced in each of the groups (compared with the main analysis). This seems to be mostly driven by the increased prevalence of reversed language functions across all groups ... we observe a reduction of typical segregation across all participants group, when compared with the main analysis. For the mean analysis, the main driver of the reduction seems to be the increased prevalence of a reversed face and emotional face pattern',
 'Patterns from [P] by the main measure [M], by peak-to-peak in all tasks and by the mean amplitude in all tasks (Supplement B), in the six groups of sex and handedness from [H]. Reproduced when, for both uniform measures, the share with TFS is below that of the main analysis in all six groups, and the pattern that gains most over the 98 participants is language reversed for peak-to-peak and faces and emotional faces reversed for the mean amplitude. Partially reproduced when the share is lower in at least four groups for each measure, or when this holds for one measure only.')

class D(yaml.SafeDumper):pass
doc=dict(schema_version=2,paper='doi:10.3389/fpsyg.2026.1879495',claims=C)
open(sys.argv[1],'w').write(HEAD+yaml.dump(doc,Dumper=D,sort_keys=False,allow_unicode=True,width=98))
E
sed -i 's/,dict(quantity=.SRM, left-handed females.*\]\[:2\])/])/' $TMPDIR/gen.py
python3 $TMPDIR/gen.py claims/reinke-2026.yaml
echo "--- paper only"; python tools/claims_check.py claims/reinke-2026.yaml paper/10.3389-fpsyg.2026.1879495.txt
echo "--- with supplements"; python tools/claims_check.py claims/reinke-2026.yaml paper/10.3389-fpsyg.2026.1879495.txt $TMPDIR/sup1.txt $TMPDIR/sup2.txt
grep -niE '\brather\b|—' claims/reinke-2026.yaml; head -5 claims/reinke-2026.yaml; git status --short
python3 -c "
import yaml;d=yaml.safe_load(open('claims/reinke-2026.yaml'))['claims'];print(len(d),*[sum(k in c for c in d) for k in('quote','statistics','criterion','expected')])"
sed -n 135,215p claims/reinke-2026.yaml
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup2/image3_v.png"
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/sup2/image6_v.png"
}
```

Result: not kept, because it reads the paper's text.

Result: no output.

Result: no output.

**Agent calls Bash**

```bash
python3 - <<'E'
import os
p=os.environ['TMPDIR']+'/gen.py';s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r('# Claims for Reinke & Ocklenburg, "Hemispheric','# Claims for the Reinke 2026 paper "Hemispheric')
r("and 4.1% by mean amplitude, from the figures).\n","and 4.1% by mean amplitude, from the figures).\n#   - Supplement B says that TFS is reduced in each group. Its Supplementary Figures 3 and 6 print the\n#     share of the main analysis (Table 5) for left-handed males by both measures (15.4%) and for\n#     right-handed females by peak-to-peak (27.8%); it is lower in the other groups.\n")
r("Reproduced when, for both uniform measures, the share with TFS is below that of the main analysis in all six groups, and","The text says \"each of the groups\", but Supplementary Figures 3 and 6 print an unchanged share for left-handed males (both measures) and right-handed females (peak-to-peak), so an equal share is allowed. Reproduced when, for both uniform measures, the share with TFS is below that of the main analysis over the 98 participants and above it in none of the six groups, and")
r("Partially reproduced when the share is lower in at least four groups for each measure, or when this holds for one measure only.","Partially reproduced when the share over the 98 participants is lower for both measures and the rest does not hold in full. The number of groups with a lower share is reported.")
open(p,'w').write(s)
E
python3 $TMPDIR/gen.py claims/reinke-2026.yaml
python tools/claims_check.py claims/reinke-2026.yaml paper/10.3389-fpsyg.2026.1879495.txt $TMPDIR/sup1.txt $TMPDIR/sup2.txt
grep -niE '\brather\b|—' claims/reinke-2026.yaml; ls -la scripts | head; tail -25 claims/reinke-2026.yaml; awk 'length>104' claims/reinke-2026.yaml | wc -l
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/reinke-2026.yaml` with 57 claims. No text a claim needed was missing.

**Text read**
- I read the version of record from PubMed Central (PMC13627375): main text, Methods, Tables 1 to 5 and legends.
- I also read both supplements, text and figures. Supplement A covers the P1 analysis and Supplement B covers other amplitude measures.
- There was no PDF, so I did not see main Figures 1 to 7. Every value used is in the text, tables or supplement figures.
- The paper links no code for its own analysis. Its OSF project holds one R script (2025-02-27) from the group's original study, which settles nothing here. I did not open any data folders.

**Counts**

| | Claims |
|---|---|
| Total | 57 |
| With a quote | 57 |
| With statistics | 22 |
| With a criterion | 57 |
| With expected values | 34 |

**Quote check:** there are 0 problems when the checker gets the paper's text plus the extracted text of both supplements. With only the paper's `.txt`, as in your command, it reports 15 problems. All are in the 11 supplement claims, whose source is the two `.docx` files. The file's header explains how to check them.

**Settled from the paper's own numbers:** rerunning the tests on the printed tables gave the printed values in only one form of each. This fixed the type of residual, the Holm families (3 tasks, 18 binomial tests, 6 pairs) and the counting of empty patterns.

**Left open, with the readings named**
1. **Preprocessing:** the ICA component choice and rejection thresholds are not given.
   - the authors' preprocessed data, if the dataset holds them
   - the raw data run through the MNE-BIDS-Pipeline with the stated settings
2. **Definition of a peak:** the extreme sample in the window, or a local extremum.
3. **Trials in the ERP:** all valid epochs, or non-targets only.
4. **Emotional faces ERP:** all epochs averaged together, or one average per expression and then their mean.
5. **Participant excluded for bad data:** not named. The file takes whoever fails the rule of more than 100 valid epochs.
6. **Task errors:** the time in which a press counts, and whether the two face tasks are pooled.

**Not available**
- Reinke et al. (2026), which the paper cites for full preprocessing, was not supplied. This is why item 1 is open.
- The OpenNeuro page could not be reached, so the dataset description comes from the paper.
- The paper says the handedness scores are on OSF. The author must find out whether the dataset also holds them.

**For the second reader**
- **Tolerance:** it is 10% or one participant of the group, whichever is larger, because the percentages are counts of people.
- **Contradictions in the paper:** the header lists them. Two affected how a claim is judged:
  - Supplement B says typical segregation falls in every group, but its figures show no change in some.
  - The text says reversed language is the most common single reversal in every male group and in females, but Table 5 does not show this for left-handed females and has a tie in right-handed males.

## End of run

33 turns, 5 minutes, $2.19 at API prices, result: success.
