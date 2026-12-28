# montero-crespo-2020 · claims · run 52163529864

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -la paper; wc paper/*.txt; grep -n '^#' docs/protocol.md; ls claims datasets 2>/dev/null | head -80; wc claims/fouke-2025.yaml tools/claims_check.py
```

Result: not kept, because it reads the paper's text.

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
awk '/^#+ .*Reader/{p=1;print;next} /^## /{p=0} p' docs/protocol.md; cat tools/claims_check.py
```

```
## Reader

### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
[... 248 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.57013.txt",
 "limit": 330,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.57013.txt",
 "offset": 331,
 "limit": 390,
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pdftotext -layout paper/*supp1.pdf $TMPDIR/s.txt; pdfinfo paper/*supp1.pdf | grep Pages; wc $TMPDIR/s.txt; cat papers/datasets/montero-crespo-2020.yaml; cat schemas/claims.schema.json; ls datasets/ebrains-6hre-f2y datasets/ebrains-nrfb-7n5 ; grep -ln '^  datasets:' claims/*.yaml | head -3
```

Result: not kept, because it reads the paper's text.

**Agent**

The supplement is a PDF and `pdftotext` isn't installed, so I'll look for another way to extract its text. I'll also fetch the two archive descriptions.

**Agent calls Bash**

```bash
python -c "
import importlib
for m in ['fitz','pypdf','PyPDF2','pdfplumber','pdfminer']:
    try: importlib.import_module(m); print(m)
    except Exception as e: print('no',m)
"; which mutool qpdf gs; ls papers | head; grep -rl -i 'nrfb-7n5' --include=* . 2>/dev/null | grep -v '^./.git/' | head; sed -n 1,60p claims/anderson-2025.yaml
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.7554-elife.57013.supp-elife-57013-supp1.pdf",
 "pages": "1-20"
}
```

**Agent calls ToolSearch**

```json
{
 "query": "select:WebFetch"
}
```

```
no fitz
no pypdf
no PyPDF2
no pdfplumber
no pdfminer
authors.yaml
datasets
institutions.yaml
journals.yaml
keys.yaml
manifest.yaml
match
renamed.yaml
triage.yaml
./targets/ebrains_choices.yaml
./targets/ebrains.json
./paper/10.7554-elife.57013.txt
./papers/datasets/montero-crespo-2020.yaml
./papers/match/ebrains-nrfb-7n5.yaml
./papers/manifest.yaml
[... 60 more lines not kept]
```

Result: no output.

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
pip install --target "$TMPDIR/lib" pdfplumber 2>&1 | tail -2; cat > $TMPDIR/x.py <<'E'
import sys; sys.path.insert(0,sys.argv[1]+'/lib')
import pdfplumber
with pdfplumber.open(sys.argv[2]) as p, open(sys.argv[1]+'/s.txt','w') as o:
    print(len(p.pages))
    for i,g in enumerate(p.pages): o.write(f'=== page {i+1}\n'+(g.extract_text(layout=False) or '')+'\n')
E
python $TMPDIR/x.py $TMPDIR paper/*supp1.pdf; wc $TMPDIR/s.txt; cat papers/match/ebrains-nrfb-7n5.yaml; python - <<'E'
import json
d=json.load(open('targets/ebrains.json'))
def w(x):
    if isinstance(x,dict):
        if any(isinstance(v,str) and v.lower() in('6hre-f2y','nrfb-7n5') or isinstance(v,str) and v.lower().endswith(('6hre-f2y','nrfb-7n5')) for v in x.values()): print(json.dumps(x)[:3500])
        for v in x.values(): w(v)
    elif isinstance(x,list):
        for v in x: w(v)
w(d)
E
```

**Agent calls WebFetch**

```json
{
 "url": "https://doi.org/10.25493/6HRE-F2Y",
 "prompt": "Give the title and the full dataset description verbatim, including which hippocampal layers, number of subjects and what measures are held."
}
```

**Agent calls WebFetch**

```json
{
 "url": "https://doi.org/10.25493/NRFB-7N5",
 "prompt": "Give the title and the full dataset description verbatim, including which hippocampal layers, number of subjects and what measures are held."
}
```

Result: not kept, because it reads the paper's text.

Result: the fetched text is not kept.

Result: the fetched text is not kept.

**Agent**

I now have both descriptions. That listing also printed some of the archive's file names, which I'll disclose in the header. Next is the supplement text.

**Agent calls Bash**

```bash
sed -n 1,760p $TMPDIR/s.txt | cut -c1-900
```

```
=== page 1
Thickness Percentage of
V (%; V (%; V (%; V (%;
bv g neu n
(mm; all CA1
mean±SD) mean±SD) mean±SD) mean±SD)
mean±SD) layers
SO 0.06±0.03 2% 7.58±3.29 1.95±0.83 0.46±0.47 90.01±3.07
SP 1.13±0.33 42% 5.06±0.99 0.60±0.30 4.23±1.07 90.11±1.32
SR 0.55±0.31 20% 4.79±0.75 0.88±0.75 0.15±0.20 94.19±1.17
SLM 0.62±0.16 23% 5.96±1.25 1.04±0.78 0.04±0.03 92.95±0.73
All
2.70±0.62 100% - - - -
layers
Supplementary file 1A.
Data on CA1 thickness and volume fraction occupied by different cortical elements per layer. SD:
standard deviation; SLM: stratum lacunosum-moleculare; SO: stratum oriens; SP: stratum
pyramidale; SR: stratum radiatum; V : volume fraction occupied by blood vessels; V : volume
bv g
fraction occupied by glia; V : volume fraction occupied by neurons; V : volume fraction occupied
[... 740 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 761,1491p $TMPDIR/s.txt | cut -c1-900
```

```
o AB3-AB4 (ANOVA, p=0.0004)
o AB3-M17 (ANOVA, p=0.006).
24
=== page 26
STRATUM RADIATUM
AB1 AB2 AB3 AB4 M17
No. AS 647 897 1048 572 672
No. SS 25 24 39 42 42
% AS 96.28% 97.39% 96.41% 93.16% 94.12%
% SS 3.72% 2.61% 3.59% 6.84% 5.88%
CF volume (µm3) 1,310 1,075 1,176 1,085 1,362
Density of AS/µm3
0.50±0.03 0.83±0.10 0.87±0.17 0.53±0.11 0.49±0.04
(mean±SD)
Density of SS/µm3
0.02±0.01 0.02±0.02 0.03±0.02 0.04±0.01 0.03±0.01
(mean±SD)
Density of AS+SS/µm3
0.52± 0.85± 0.91± 0.57± 0.53±
(mean±SD) 0.03 0.09 0.16 0.12 0.05
[... 711 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/c.py <<'E'
import numpy as np
from math import erfc,sqrt,exp
A={'SO':([399,961,446,346,496],[93342.82,73718.73,94969.69,107520.65,84635.58],[20,48,40,15,43],[70229.23,61411.26,139459.24,88163.18,68925.38],[.39,.78,.43,.28,.38],[798.45,647.61,732.96,802.36,732.66]),
'dSP':([528,1168,694,708,751],[92722.75,81061.6,97161.24,101859.21,94678.63],[45,103,39,46,48],[67643.28,72582.05,91389.02,69230.11,77574.95],[.48,1.05,.69,.58,.65],[722.14,586.62,646.9,704.29,689.09]),
'sSP':([1063,1242,1180,697,1001],[70955.73,78494.59,81458.42,120382.77,103428.73],[31,43,30,49,43],[42279.64,44082.07,73446.84,76579.79,64714.08],[1.09,1.14,1.09,.71,.94],[589.48,571.68,579.05,665.82,613.96]),
'SR':([647,897,1048,572,672],[76444.31,72546.21,72385.57,105184.59,100176.82],[25,24,39,42,42],[52100.88,41303.2,53992.48,64738.8,86398.68],[.52,.85,.91,.57,.53],[694.96,600.94,587.65,724.52,701.98]),
'SLM':([455,533,702,429,503],[88303.06,98697.11,76680.19,112152.43,89394.31],[43,40,70,70,93],[47017.73,72916.74,61925.95,53253.73,59848.75],[.44,.51,.61,.45,.58],[696.49,715.96,651.23,695.65,688.92])}
for k,(n,a,m,s,d,i) in A.items():
  n,a,m,s,d,i=map(np.array,(n,a,m,s,d,i))
  print(k,n.sum(),m.sum(),'AS pooled %.0f casemean %.0f'%((n*a).sum()/n.sum(),a.mean()),'SS %.0f %.0f'%((m*s).sum()/m.sum(),s.mean()),'dens %.3f sd %.3f'%(d.mean(),d.std(ddof=1)),'dist %.1f sd %.1f'%(i.mean(),i.std(ddof=1)),'U',sum(x<y for x in a for y in s))
L=list(A.values()); N=np.array([l[0] for l in L]);a=np.array([l[1] for l in L]);M=np.array([l[2] for l in L]);s=np.array([l[3] for l in L]);D=np.array([l[4] for l in L]);I=np.array([l[5] for l in L])
f=lambda x:(x.mean().round(3),(x.std(ddof=1)/sqrt(len(x))).round(3),x.std(ddof=1).round(3))
print('all AS: synapses',(N*a).sum()/N.sum(),'case pooled',f((N*a).sum(0)/N.sum(0)),'case mean of layers',f(a.mean(0)),'layers',f(a.mean(1)))
print('all SS: synapses',(M*s).sum()/M.sum(),'case pooled',f((M*s).sum(0)/M.sum(0)),'case mean of layers',f(s.mean(0)),'layers',f(s.mean(1)))
ca=(N*a).sum(0)/N.sum(0);cs=(M*s).sum(0)/M.sum(0);print('U all pooled',sum(x<y for x in ca for y in cs),'U layermean',sum(x<y for x in a.mean(0) for y in s.mean(0)))
print('dens all layers',f(D.mean(1)),'cases',f(D.mean(0)))
print('R2 25 pts',np.corrcoef(D.ravel(),I.ravel())[0,1]**2,'layers',np.corrcoef(D.mean(1),I.mean(1))[0,1]**2)
def aov(G):
  g=[np.array(x) for x in G];al=np.concatenate(g);k=len(g);n=len(al)
  sw=sum(((x-x.mean())**2).sum() for x in g);sb=sum(len(x)*(x.mean()-al.mean())**2 for x in g)
  return 'F(%d,%d)=%.2f MSE %.4g'%(k-1,n-k,sb/(k-1)/(sw/(n-k)),sw/(n-k)),sw/(n-k)
print(aov(D),aov(I)); 
def chi(t,y=False):
  t=np.array(t,float);e=t.sum(1,keepdims=1)*t.sum(0)/t.sum();dd=abs(t-e)-(.5 if y else 0);x=(dd**2/e).sum();df=(t.shape[0]-1)*(t.shape[1]-1)
  if df==1:p=erfc(sqrt(x/2))
  elif df==3:p=erfc(sqrt(x/2))+sqrt(2*x/np.pi)*exp(-x/2)
  else:
    h=x/2;q=1;p=1
    for i in range(1,df//2):q*=h/i;p+=q
    p*=exp(-h)
  return '%.2f df%d p=%.4g'%(x,df,p)
as_=N.sum(1);ss=M.sum(1);nm=list(A)
print('AS:SS all',chi(np.c_[as_,ss]))
for i in range(5):
  for j in range(i):print(nm[j],nm[i],chi([[as_[i],ss[i]],[as_[j],ss[j]]]),'yates',chi([[as_[i],ss[i]],[as_[j],ss[j]]],1))
T=np.array([[1359,259,150,9],[1788,202,176,37],[2184,131,161,17],[1278,188,159,6],[760,300,247,31]]);tn=T.sum(1)
print('targets',chi(T))
for c,l in enumerate(['spAS','deAS','deSS','spSS']):
  for i in range(5):
    for j in range(i):print(l,nm[j],nm[i],chi([[T[i,c],tn[i]-T[i,c]],[T[j,c],tn[j]-T[j,c]]]))
for i in range(5):print('assoc',nm[i],chi([[T[i,0],T[i,1]],[T[i,3],T[i,2]]]))
S={'SO':([2280,86,250,32],[133,22,8,3]),'dSP':([3294,141,357,57],[215,39,24,3]),'sSP':([4517,212,371,83],[164,16,6,10]),'SR':([3338,150,274,74],[141,21,3,7]),'SLM':([2160,189,222,51],[258,37,13,8])}
for i in range(5):
  x,y=map(np.array,S[nm[i]])
  print('HS SSvsAS',nm[i],chi([[x[1],x.sum()-x[1]],[y[1],y.sum()-y[1]]]),'macular',chi([[x[0],x.sum()-x[0]],[y[0],y.sum()-y[0]]]))
  for j in range(5):
    if i==j: continue
    u,v=map(np.array,S[nm[j]])
    if i>j: print(' ',nm[j],nm[i],'AS complex',chi([[x[0],x.sum()-x[0]],[u[0],u.sum()-u[0]]]),'HS',chi([[x[1],x.sum()-x[1]],[u[1],u.sum()-u[1]]]),'perf',chi([[x[2],x.sum()-x[2]],[u[2],u.sum()-u[2]]]),'SS macular',chi([[y[0],y.sum()-y[0]],[v[0],v.sum()-v[0]]]))
print('SLM complex shaft',chi([[202,98],[610,150]]),chi([[202,98],[610,150]],1))
E
python $TMPDIR/c.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/c.py", line 1, in <module>
    import numpy as np
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
grep -n "datasets" tools/*.py docs/protocol.md docs/paper-first.md | grep -i -E "claim|rest" | head -30; grep -n -B12 -A3 'elsewhere' claims/balakrishnan-2025.yaml claims/arbabi-2023.yaml | head -60; sed -n 60,200p claims/anderson-2025.yaml; python -c "import scipy;print(scipy.__version__)"
```

```
Exit code 1
tools/agent_run.py:114:        reader = (f" The paper's data are in {len(usable)} datasets ({folders}): give each claim `datasets:`, the "
tools/agent_run.py:117:        several = (f" The paper's data are in {len(usable)} datasets: use every one of them that a claim needs, "
tools/agent_run.py:118:                   f"as each claim's `datasets` says.")
tools/agent_run.py:277:                    f"for the paper, `{details['claims']}`, across all its datasets, from the full text; reuse those "
tools/build_site.py:27:    api/datasets/<archive>/<id>.json  one dataset's results and claims, for other sites
tools/build_site.py:292:    """A kind of record (claims, questions) with the datasets each is about: a paper's own file,
tools/build_site.py:1262:    return {"papers": paper_rows(data), "datasets": dandisets, "claims": claims, "findings": findings,
tools/build_site.py:1518:    papers' claims summed, and the datasets they are a contributor of."""
tools/build_site.py:1624:    dataset's badge counts them (claims on the datasets, reproduced in full, in current attempts an independent
tools/build_site.py:1745:    counts them (claims on its datasets, reproduced in full, in current attempts an independent verifier has
tools/build_site.py:1933:                          or k in data.get("claim_files", {}) else None} for k in p["datasets"]],
tools/build_site.py:3844:    "dataset_missing": "The claim rests on one of the paper's datasets that the attempt could not use. The attempt "
tools/build_site.py:4570:  <a href="{PROTOCOL_BLOB}/docs/pipeline.md">pipeline</a>: the match to its datasets, its text, the claims
tools/build_site.py:6228:    """The datasets with claims read from their paper but no attempt yet."""
tools/entry.py:90:    paper's own claims file (claims/<paper>.yaml) and for an attempt on several datasets."""
tools/migrate_paper_first.py:90:    # The datasets of each paper, from its claims files and attempts, in the order first seen.
tools/notify.py:235:    
[... 113 more lines not kept]
```

**Agent calls Bash**

```bash
pip install --target "$TMPDIR/lib" numpy scipy 2>&1 | tail -1; PYTHONPATH=$TMPDIR/lib python $TMPDIR/c.py
```

**Agent calls Bash**

```bash
grep -c . schemas/claims.schema.json; sed -n 280,345p docs/protocol.md; for f in claims/*.yaml; do grep -q '^  datasets:' $f && echo $f; done | wc -l
```

```
WARNING: Target directory /tmp/claude-1001/lib/bin already exists. Specify --upgrade to force replacement.
SO 2648 166 AS pooled 86717 casemean 90837 SS 85644 85638 dens 0.452 sd 0.191 dist 742.8 sd 63.1 U 7
dSP 3849 281 AS pooled 92047 casemean 93497 SS 74706 75684 dens 0.690 sd 0.216 dist 669.8 sd 54.2 U 1
sSP 5183 196 AS pooled 88072 casemean 90944 SS 60942 60220 dens 0.994 sd 0.176 dist 604.0 sd 38.1 U 2
SR 3836 172 AS pooled 82867 casemean 85348 SS 62484 59707 dens 0.676 sd 0.188 dist 662.0 sd 62.9 U 3
SLM 2622 316 AS pooled 91416 casemean 93045 SS 58756 58993 dens 0.518 sd 0.076 dist 689.7 sd 23.7 U 0
all AS: synapses 88100.03746388799 case pooled (np.float64(89731.398), np.float64(5775.133), np.float64(12913.59)) case mean of layers (np.float64(90734.23), np.float64(5190.802), np.float64(11606.987)) layers (np.float64(90734.23), np.float64(1449.902), np.float64(3242.079))
all SS: synapses 67611.07703801944 case pooled (np.float64(67100.496), np.float64(4305.593), np.float64(9627.599)) case mean of layers (np.float64(68048.282), np.float64(5068.686), np.float64(11333.926)) layers (np.float64(68048.282), np.float64(5387.712), np.float64(12047.291))
U all pooled 2 U layermean 1
dens all layers (np.float64(0.666), np.float64(0.094), np.float64(0.21)) cases (np.float64(0.666), np.float64(0.062), np.float64(0.139))
R2 25 pts 0.883796834687431 layers 0.9157244971716487
('F(4,20)=7.07 MSE 0.03112', np.float64(0.031120000000000002)) ('F(4,20)=4.87 MSE 2577', np.float64(2577.488862000001))
AS:SS all 199.78 df4 p=4.193e-42
SO dSP 2.27 df1 p=0.1315 yates 2.13 df1 p=0.1447
SO sSP 22.25 df1 p=2.393e-06 yates 21.72 df1 p=3.155e-06
dSP sSP 48.96 df1 p=2.607e-12 yates 48.30 df1 p=3.652e-12
SO SR 9.07 df1 p=0.002593 yates 8.74 df1 p=0.00312
dSP SR 24.43 df1 p=7.722e-07 yates 23.95 df1 p=9.886e-07
sSP SR 2.56 df1 p=0.1098 yates 2.39 df1 p=0.1222
SO SLM 44.16 df1 p=3.032e-11 yates 43.53 df1 p=4.184e-11
[... 65 more lines not kept]
```

```
353
     all, because the paper deposited them in another public archive (for
     example imaging in the BioImage Archive, proteomics in PRIDE, blots on
     Zenodo). Give the archive and the pinned identifier under `where`.
     Test the claim on those data, listing them under `inputs`, as for any
     other claim. If it cannot be tested here, block it for the reason that
     applies (`too_large`, `not_runnable`, `data_unreadable` and so on),
     never `data_missing`. Data the paper names but that are not public
     anywhere stay `data: dataset`, blocked with `data_missing`.
   - The notes of a `with_inputs` claim say which side a difference comes
     from as far as the outputs show: whether the dataset's measures match
     the paper's per-cell values where those are published, and whether the
     outside labels match the paper's counts.
5. Decide now which claims are blocked, and why; a block that depends on a
   selection (too few units under the claim's own rule) is decided once the
   selection is made. Give the main reason under
   `blocked_by` and any others in the notes:
   - `data_missing`: something the claim needs is not in the dataset and
     not public anywhere else, or for an outside input, not public. When the
     paper deposited it in another public archive, the claim is
[... 48 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/d.py <<'E'
import numpy as np
from scipy import stats as st
c=lambda a,b,c_,d,y=False: st.chi2_contingency([[a,b-a],[c_,d-c_]],correction=y)[1]
def f(t,y=False): return st.chi2_contingency(t,correction=y)[1]
S={'SO':([2280,86,250,32],[133,22,8,3]),'dSP':([3294,141,357,57],[215,39,24,3]),'sSP':([4517,212,371,83],[164,16,6,10]),'SR':([3338,150,274,74],[141,21,3,7]),'SLM':([2160,189,222,51],[258,37,13,8])}
for k,v in S.items(): print(k,'4x2 shape AS/SS',f(v),'HS vs macular',f([[v[0][0],v[0][1]],[v[1][0],v[1][1]]]),'perf/frag more in AS?',[f([[v[0][q],sum(v[0])-v[0][q]],[v[1][q],sum(v[1])-v[1][q]]]) for q in(2,3)])
print('SS shapes x layers',f([v[1] for v in S.values()]))
for a in range(5):
  for b in range(a):
    k=list(S);x,y=S[k[a]][1],S[k[b]][1];print('SS',k[b],k[a],[round(f([[x[q],sum(x)-x[q]],[y[q],sum(y)-y[q]]]),5) for q in range(4)])
P={'SO':[(50,399),(62,961),(26,446),(80,346),(32,496)],'dSP':[(44,528),(58,1168),(52,694),(134,708),(69,751)],'sSP':[(105,1063),(47,1242),(43,1180),(112,697),(64,1001)],'SR':[(36,647),(40,897),(31,1048),(99,572),(68,672)],'SLM':[(35,455),(47,533),(42,702),(62,429),(36,503)]}
Mc={'SO':[329,864,393,252,442],'dSP':[449,1070,598,532,645],'sSP':[871,1149,1061,542,894],'SR':[568,809,946,436,579],'SLM':[372,453,600,313,422]}
for k in P:
  a=P[k][3]; print('AB4 perf',k,['%.2g'%c(*a,*P[k][j]) for j in(0,1,2,4)],'nonmac',['%.2g'%c(Mc[k][3],a[1],Mc[k][j],P[k][j][1]) for j in(0,1,2,4)])
# HS AS per case
hn=np.array([[17,29,14,9,17],[31,29,22,27,32],[73,37,47,25,30],[34,39,43,20,14],[45,28,43,40,33]])
ha=np.array([[183219.77,182127.32,137568.89,167379.41,185560.52],[149675.87,174669.5,215452.94,180541.81,209129.34],[119267.3,254061,205616.9,245836.2,241140.4],[122773.4,198204.3,183521.6,173804.5,227324.7],[162197.29,201575.63,129287.65,164325.03,144353.95]])
z=(hn*ha).sum(0)/hn.sum(0);print('HS AS case pooled',z,z.mean(),st.sem(z),'synapses',(hn*ha).sum()/hn.sum())
D=[[.39,.78,.43,.28,.38],[.48,1.05,.69,.58,.65],[1.09,1.14,1.09,.71,.94],[.52,.85,.91,.57,.53],[.44,.51,.61,.45,.58]]
I=[[798.45,647.61,732.96,802.36,732.66],[722.14,586.62,646.9,704.29,689.09],[589.48,571.68,579.05,665.82,613.96],[694.96,600.94,587.65,724.52,701.98],[696.49,715.96,651.23,695.65,688.92]]
np.set_printoptions(precision=5,suppress=True)
print(st.tukey_hsd(*D).pvalue);print(st.tukey_hsd(*I).pvalue)
ss=[(20,419),(48,1009),(40,486),(15,361),(43,539)]
sl=[(43,498),(40,573),(70,772),(70,499),(93,596)];print('SLM M17 SS vs',['%.2g'%c(*sl[4],*sl[j]) for j in range(4)])
# spiny/aspiny AS SS vs spine
B={'SO':(1359,9,165,98,94,52),'dSP':(1788,37,107,144,95,32),'sSP':(2184,17,82,121,49,40),'SR':(1278,6,95,114,93,45),'SLM':(760,31,81,104,219,143)}
for k,(a,s,p,q,r,t) in B.items(): print(k,'spiny',f([[a,s],[p,q]]),'asp',f([[a,s],[r,t]]),'spinyvsaspiny ASxSS',f([[p,q],[r,t]]),'binom',st.binomtest(p+q,p+q+r+t).pvalue)
print('spiny x layer',f([[p+q,r+t] for (_,_,p,q,r,t) in B.values()]))
E
PYTHONPATH=$TMPDIR/lib python $TMPDIR/d.py
python - <<'E'
import yaml,glob
for f in glob.glob('claims/*.yaml'):
    d=yaml.safe_load(open(f)); c=d['claims']
    if any('datasets' in x for x in c):
        for x in [x for x in c if 'datasets' not in x][:2]: print(f,x['id'],x.get('data'),x.get('where'),'|',(x.get('criterion')or'')[:150])
E
```

```
SO 4x2 shape AS/SS 7.296514384836675e-10 HS vs macular 3.195517197692606e-10 perf/frag more in AS? [np.float64(0.04531802353189053), np.float64(0.4995248374708794)]
dSP 4x2 shape AS/SS 3.547880721834946e-14 HS vs macular 9.71010311428344e-16 perf/frag more in AS? [np.float64(0.6813769898687945), np.float64(0.5761873738172147)]
sSP 4x2 shape AS/SS 1.1777291690412685e-05 HS vs macular 0.00583573607119266 perf/frag more in AS? [np.float64(0.027431931157889573), np.float64(0.00022360406528591163)]
SR 4x2 shape AS/SS 3.2223299325374885e-08 HS vs macular 3.388074842377325e-07 perf/frag more in AS? [np.float64(0.006316652342773553), np.float64(0.05095674001382913)]
SLM 4x2 shape AS/SS 0.0021840467988938793 HS vs macular 0.00922646289460428 perf/frag more in AS? [np.float64(0.0070456474856807885), np.float64(0.48255987310617665)]
SS shapes x layers 0.0104331316530748
SS SO dSP [np.float64(0.37475), np.float64(0.85222), np.float64(0.1403), np.float64(0.51147)]
SS SO sSP [np.float64(0.38016), np.float64(0.11543), np.float64(0.38737), np.float64(0.0932)]
SS dSP sSP [np.float64(0.05684), np.float64(0.05448), np.float64(0.01529), np.float64(0.00776)]
SS SO SR [np.float64(0.66323), np.float64(0.77344), np.float64(0.1112), np.float64(0.21973)]
SS dSP SR [np.float64(0.16885), np.float64(0.6109), np.float64(0.00302), np.float64(0.03481)]
SS sSP SR [np.float64(0.66637), np.float64(0.19783), np.float64(0.41444), np.float64(0.63786)]
SS SO SLM [np.float64(0.68434), np.float64(0.62308), np.float64(0.7185), np.float64(0.61281)]
SS dSP SLM [np.float64(0.12278), np.float64(0.42717), np.float64(0.02514), np.float64(0.18429)]
SS sSP SLM [np.float64(0.5579), np.float64(0.2005), np.float64(0.5402), np.float64(0.12479)]
SS SR SLM [np.float64(0.92788), np.float64(0.87036), np.float64(0.1602), np.float64(0.34699)]
AB4 perf SO ['0.00015', '1.3e-17', '1.3e-12', '2.4e-12'] nonmac ['0.0016', '1.3e-14', '4.1e-08', '1e-09']
AB4 perf dSP ['1.5e-07', '4e-22', '2.8e-10', '7.8e-08'] nonmac ['2.1e-05', '1.2
[... 40 more lines not kept]
```

**Agent**

I have what I need, so I'm writing the claims file.

**Agent calls Bash**

```bash
cat > claims/montero-crespo-2020.yaml <<'E'
# Claims for Montero-Crespo, Dominguez-Alvaro, Rondon-Carrillo, Alonso-Nanclares, DeFelipe and
# Blazquez-Llorca (2020), "Three-dimensional synaptic organization of the human hippocampal CA1
# field", eLife, doi:10.7554/eLife.57013, tested on EBRAINS:6HRE-F2Y and EBRAINS:NRFB-7N5.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-27,
# protocol as stated in docs/protocol.md.
#
# Text read. The open access text as served by PubMed Central (PMC7375818, JATS flattened,
# paper/10.7554-elife.57013.txt), with main text, legends, Table 1, Methods and Appendix 1, and
# Supplementary file 1 (tables 1A to 1AE, 50 pages, text extracted from the PDF). The figures
# themselves were not opened.
#
# Code. The paper links no analysis code. It names software only (EspINA 2.4.1, GraphPad Prism 7.00,
# SPSS 24.0, R 3.5.1 with spatstat, EasyFit Professional 5.5, ImageJ 1.51, Stereo Investigator 8.0).
#
# Seen of the datasets. Titles and archive descriptions. The registry's listing that holds the
# descriptions (targets/ebrains.json) also printed some file names and sizes; no file was opened.
# 6HRE-F2Y is described as the superficial pyramidal layer and stratum radiatum of 3 cases (AB1, AB2,
# AB3), 18 stacks, with numbers of asymmetric and symmetric synapses, sizes and spatial distribution.
# NRFB-7N5 is described as the deep pyramidal layer, stratum oriens and stratum lacunosum-moleculare
# of 5 autopsies, 3 stacks per case and region, with numbers, densities, sizes, 3D positions and
# postsynaptic targets. The paper used 5 cases in every layer, so by these descriptions 12 of its 75
# stacks (sSP and SR of AB4 and M17) are in neither dataset, and 6HRE-F2Y does not mention
# postsynaptic targets. Neither description mentions synaptic shape or light microscopy. What the
# datasets hold is for the author to establish. Supplementary files 1O to 1AD print the paper's values
# per case, so the cases that are held can be compared with them.
#
# Data the paper used. Hippocampal body, medial CA1, of 5 human autopsies (AB1 male 45, AB2 female 53,
# AB3 male 53, AB4 female 65, M17 male 36; postmortem delay below 4.5 h). Layers SO (stratum oriens),
# dSP and sSP (deep and superficial stratum pyramidale), SR (stratum radiatum), SLM (stratum
# lacunosum-moleculare). 75 FIB/SEM stacks, 3 per case and layer, 5 nm pixels, 20 nm sections. Per
# synapse: type (AS asymmetric, SS symmetric), postsynaptic target (spine head or neck, spiny or aspiny
# shaft), shape (macular, horseshoe-shaped, perforated, fragmented), and area, perimeter and curvature
# of the synaptic apposition surface (SAS), and centroid. Light microscopy: layer thickness and volume
# fractions.
#
# SHARED METHODS, cited in the criteria by letter.
#
# (S) Synapses. Those kept by the unbiased counting frame, 19,269 of 24,752 (Results, Synaptic
#   density). Target analyses use the 9,442 with an identifiable target (Results, Postsynaptic targets).
#
# (C) Corrections (Methods, FIB/SEM technology). SAS area is divided by 0.933 and perimeter by 0.966;
#   the z factor is 0.901. Densities are also corrected for fixation artifacts, by a factor per stack
#   (0 to 20% of its volume) that the paper does not list. Supplementary files 1P to 1T give the counting
#   frame volume per case, and Table 1 gives values without the shrinkage correction in parentheses.
#   Intersynaptic distances in Table 1 are divided by 0.966 (by arithmetic, in all layers but SR).
#   Curvature is a ratio, and the paper gives no correction for it. Values already corrected in a
#   dataset are not corrected again.
#
# (U) Unit of analysis (Methods, Statistical analysis). ANOVA and Mann-Whitney (MW) tests have the
#   number of subjects as sample size, threshold p < 0.05. Kolmogorov-Smirnov (KS) and chi-squared tests
#   have the number of synapses as sample size, threshold p < 0.001. ANOVA is two-sided and one-way,
#   with Tukey post hoc tests. A subject's value for a size measure is the mean over its synapses, pooled
#   across its stacks; for density and intersynaptic distance it is the mean of its stacks. This follows
#   from the printed tables (N). MW tests are two-sided and exact.
#
# (T) Tolerances are 10% of the value. The SD and sem the paper prints describe the spread between
#   subjects or synapses and not the uncertainty of a value recomputed from the same recordings, so they
#   are not used. For two-way splits the smaller share is the expected value where possible, as 10% of a
#   share near 100% would decide nothing.
#
# (X) Chi-squared tests between layers are on 2x2 tables, one layer against another and one category
#   against all others (legend of Supplementary file 1C). The use of Yates' correction and of a
#   correction for multiple comparisons is not stated. The uncorrected test is used and Yates' version
#   shown. The threshold is that of (U).
#
# (N) Arithmetic on the paper's own printed tables, done to settle how its averages are taken. No
#   dataset was used.
#   - Layer means of SAS area are over pooled synapses. The "all layers" means are over the 5 subjects,
#     each pooled over all its synapses (89,731 against the printed 89,728 for AS, 67,100 against 67,236
#     for SS). Exact MW tests on such subject means give the printed p-values (0.032 overall; 0.016,
#     0.032 and 0.008 in dSP, sSP and SLM).
#   - Layer density is the mean and SD of 5 subject values; the all-layer 0.67 +/- 0.21 is the mean and
#     SD of the 5 layer means. One-way ANOVA with Tukey on the rounded densities of 1P to 1T gives p =
#     0.0008 (sSP and SO) and 0.003 (sSP and SLM), printed 0.0005 and 0.002; on distances, 0.0027 as
#     printed.
#   - The mean area of complex-shaped synapses is the unweighted mean of the three shapes' means.
#   Inconsistencies in the paper: the AS density row of dSP in 1Q repeats the AS+SS row; the SR distance
#   is 653.77 nm in Table 1 but 662.0 as the mean of 1S; the all-layer horseshoe-shaped AS area in 1N
#   (146,475) is below every layer's own value; 1F and 1G have wrong margins; the legend of 1Y says
#   stratum radiatum for SLM. Some chi-squared results do not reach the stated level on the printed
#   counts; the claims concerned say so.
#
# Not made into claims: the comparison with published rodent densities (Discussion) and the
# connectivity review (Figure 7, Appendix 1), which are not results of the paper.
schema_version: 2
paper: doi:10.7554/elife.57013
claims:
- id: link-per-case-counts
  kind: link
  statement: The datasets' synapse counts per case and layer are those of the paper's supplementary
    tables.
  source: Supplementary files 1P to 1T
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  criterion: For each case and layer the datasets hold, the numbers of AS and SS inside the counting
    frame, summed over its stacks, against the No. AS and No. SS rows of Supplementary files 1P to 1T.
    Matched by case name (AB1 to AB4, M17) and layer. Reproduced when every count is within 10% of the
    printed one, partially reproduced when at least half are. Exact matches are counted, and the cases
    and layers that are absent are listed.
- id: fig1b-layer-thickness
  statement: CA1 is 2.70 mm thick on average, and stratum pyramidale contributes most of it (1.13 mm,
    42%), followed by SLM (23%), SR (20%), the alveus (13%) and SO (2%).
  source: Results, Light microscopy, paragraph 1; Figure 1b; Supplementary file 1A
  quote: The average thickness was 2.70 ± 0.62 mm ... SP contributed the most to the total CA1 thickness
    (42%) followed by SLM (23%) then SR (20%), the alveus (13%) and SO (2%)
  expected:
  - quantity: Mean total CA1 thickness
    value: 2.70
    tolerance: 0.27
    unit: mm
  - quantity: Mean SP thickness
    value: 1.13
    tolerance: 0.113
    unit: mm
  criterion: From light microscopy measurements, three per case (Methods, Layer delimitation), which
    neither dataset's description mentions and for which the paper names no archive. Reproduced when both
    values are within tolerance and the order of the layers is as stated.
- id: figs1-2-neuropil-over-90
  statement: Neuropil is the main element of every CA1 layer, more than 90% of the volume, followed by
    blood vessels (4.79% in SR to 7.58% in SO).
  source: Results, Light microscopy, paragraph 1; Figure 1-figure supplement 2b, c, f; Supplementary
    file 1A
  quote: The neuropil constituted undoubtedly the main element in all layers (more than 90% ... followed
    by blood vessels (range from 4.79% in SR to 7.58% in SO
  criterion: From point counting on semithin sections (Methods, Volume fraction estimation of cortical
    elements), which neither dataset's description mentions and for which the paper names no archive.
    Reproduced when the mean neuropil fraction over cases exceeds 90% in every layer and blood vessels
    come second in every layer.
- id: sup1a-neuropil-neurons-by-layer
  statement: Neuronal bodies occupy more volume in SP (4.23%) than in any other layer, and neuropil is
    more abundant in SR (94.19%) than in SP (90.11%) and SO (90.01%).
  source: Results, Light microscopy, paragraph 1; Supplementary file 1A
  quote: the volume occupied by neurons was significantly higher in SP than in any other layer (ANOVA,
    p<0.001). The neuropil was significantly more abundant in SR (94.19 ± 1.17%) than in SP (90.11 ±
    1.32%, ANOVA, p=0.015) and SO (90.01 ± 3.07%; ANOVA, p=0.012)
  statistics:
  - about: neuronal volume fraction, SP against the other layers
    test: one-way ANOVA, Tukey post hoc
    p: 0.001
    p_relation: "<"
    n: 5 subjects
  - about: neuropil volume fraction, SR against SP
    test: one-way ANOVA, Tukey post hoc
    p: 0.015
    n: 5 subjects
  - about: neuropil volume fraction, SR against SO
    test: one-way ANOVA, Tukey post hoc
    p: 0.012
    n: 5 subjects
  criterion: Same light microscopy data as figs1-2-neuropil-over-90, in neither dataset's description.
    One-way ANOVA across SO, SP, SR and SLM with Tukey tests on the 5 subject values (U). Reproduced when
    all the stated differences hold in the stated direction at p < 0.05.
- id: synapse-counts
  statement: In 75 stacks 24,752 synapses were reconstructed, of which 19,269 were inside the counting
    frame (18,138 AS and 1,131 SS).
  source: Results, Synaptic density, paragraph 1; Table 1
  quote: All synapses (n = 24,752) in the 75 stacks of images examined were fully reconstructed. After
    discarding the synapses not included in the unbiased counting frame (CF), a total of 19,269 synapses
    (AS = 18,138; SS = 1,131) were further considered
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: Synapses reconstructed
    value: 24752
    tolerance: 2475
  - quantity: Synapses inside the counting frame
    value: 19269
    tolerance: 1927
  - quantity: AS inside the counting frame
    value: 18138
    tolerance: 1814
  - quantity: SS inside the counting frame
    value: 1131
    tolerance: 113
- id: density-overall
  statement: The mean synaptic density of CA1 neuropil is 0.67 synapses per cubic micrometre.
  source: Results, Synaptic density, paragraph 1; Table 1
  quote: The mean synaptic density was 0.67 ± 0.21 synapses/µm
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: Mean synaptic density, all layers
    value: 0.67
    tolerance: 0.067
    unit: synapses per cubic micrometre
  criterion: AS and SS in the counting frame per corrected volume (S, C), stack values averaged per
    subject, subjects per layer, then the 5 layers (N). The artifact factors per stack are not in the
    paper. The readings are (a) the corrected volumes or densities held with the data; (b) the counting
    frame volumes per case of Supplementary files 1P to 1T, with counts pooled over the case's stacks.
    The value without shrinkage correction is compared with the 0.70 of Table 1 as a variant.
    Reproduced when one reading is within tolerance.
- id: fig2a-density-by-layer
  statement: Synaptic density differs between layers. It is highest in sSP (0.99) and lowest in SO (0.45
    synapses per cubic micrometre), and only sSP against SO and sSP against SLM (0.52) differ
    significantly.
  source: Results, Synaptic density, paragraph 1; Figure 2a; Table 1
  quote: sSP was the layer with the highest number of synapses per volume unit (0.99 ± 0.18 ... whereas
    SO had the lowest synaptic density (0.45 ± 0.19 ... synaptic density differences were only
    statistically significant between sSP and both SO (ANOVA, p=0.0005) and SLM
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: sSP against SO
    test: one-way ANOVA, Tukey post hoc
    p: 0.0005
    n: 5 subjects per layer
  - about: sSP against SLM
    test: one-way ANOVA, Tukey post hoc
    p: 0.002
    n: 5 subjects per layer
  expected:
  - quantity: Mean density, sSP
    value: 0.99
    tolerance: 0.099
    unit: synapses per cubic micrometre
  - quantity: Mean density, SO
    value: 0.45
    tolerance: 0.045
    unit: synapses per cubic micrometre
  - quantity: Mean density, SLM
    value: 0.52
    tolerance: 0.052
    unit: synapses per cubic micrometre
  criterion: Densities as in density-overall, under the same two readings of the volume. One-way ANOVA
    across the five layers with Tukey tests on subject values (U). Reproduced when sSP is highest and SO
    lowest, both stated pairs differ at p < 0.05 and no other pair does, and the three values are within
    tolerance. Partially reproduced when the order and the two differences hold but another pair also
    differs or a value is out of tolerance.
- id: figs2-1-random-distribution
  statement: Synapses are distributed at random in space in all five layers.
  source: Results, Spatial distribution, paragraph 1; Figure 2-figure supplement 1
  quote: Synapses fitted into a random spatial distribution in all layers since the observed F, G and K
    functions laid within the envelope generated by 99 simulations of the CSR model
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  criterion: For each stack, the F, G and K functions of the synapse centroids against the envelope of 99
    simulations of complete spatial randomness in the same volume, with spatstat (Methods, Morphological
    and spatial measurements; legend). A claim of absence, judged on that comparison as written.
    Reproduced when, in every layer, the three observed functions lie within the envelope in every
    stack; partially reproduced when they do in more than half of the stacks of every layer. The paper
    does not state the edge correction, the range of distances, whether the envelope is pointwise,
    whether synapses outside the counting frame are included, or whether the one plot per layer is one
    stack or several combined. Spatstat's defaults (pointwise minimum and maximum) and all centroids of
    the stack are used as the standard choice; the counting frame subset and the extent and distance of
    any excursion are shown.
- id: fig2b-intersynaptic-distance
  statement: The mean distance to the nearest synapse is smallest in sSP (604 nm) and largest in SO (743
    nm), the only two layers that differ significantly.
  source: Results, Spatial distribution, paragraph 2; Figure 2b; Table 1
  quote: significant differences in the average intersynaptic distance were only found between sSP (604.00
    ± 38.08 nm) and SO (742.81 ± 63.06 nm, ANOVA, p=0.0027 ... The maximum value was found in SO, whereas
    the minimum value was observed in sSP
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: sSP against SO
    test: one-way ANOVA, Tukey post hoc
    p: 0.0027
    n: 5 subjects per layer
  expected:
  - quantity: Mean intersynaptic distance, sSP
    value: 604.00
    tolerance: 60.4
    unit: nm
  - quantity: Mean intersynaptic distance, SO
    value: 742.81
    tolerance: 74.3
    unit: nm
  criterion: The distance of every synapse to its nearest synapse (Methods, Morphological and spatial
    measurements), between centroids, averaged per stack, subject and layer, corrected as in (C). The
    paper does not say whether synapses outside the counting frame are included. The readings are (a) all
    synapses of the stack; (b) those in the counting frame, with neighbours from the whole stack; (c)
    those in the counting frame only. One-way ANOVA across layers with Tukey tests on subject values (U).
    Reproduced when, under one reading, both values are within tolerance, SO is highest and sSP lowest,
    and their difference is the only one at p < 0.05. Partially reproduced when the difference and the
    order hold and the rest does not.
- id: density-distance-correlation
  statement: Synaptic density and intersynaptic distance are strongly and inversely correlated (R2 =
    0.90).
  source: Results, Spatial distribution, paragraph 2
  quote: the variables synaptic density and intersynaptic distance were strongly and indirectly correlated
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  depends_on:
  - fig2a-density-by-layer
  - fig2b-intersynaptic-distance
  expected:
  - quantity: R2 of density and intersynaptic distance
    value: 0.90
    tolerance: 0.09
  criterion: Squared linear correlation. The paper does not say what a point is. The readings are (a) one
    stack; (b) one subject and layer; (c) one layer. On the printed tables (b) gives 0.88 and (c) 0.92.
    Reproduced when the slope is negative and R2 is within tolerance under one reading.
- id: fig2c-as-ss-ratio
  statement: Most synapses are asymmetric (excitatory). The AS to SS ratio is close to 95 to 5 in all
    layers except SLM, where it is close to 90 to 10, and the proportion differs between layers.
  source: Results, Proportion of AS and SS, paragraph 2; Figure 2c; Table 1
  quote: The AS:SS ratio was close to 95:5 in all layers, except SLM, where the percentages were close to
    90:10 ... We found significant differences in the proportion of excitatory and inhibitory contacts
    between layers
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: AS and SS across the five layers
    test: chi-squared
    p: 0.0001
    p_relation: "<"
    n: 19,269 synapses
  expected:
  - quantity: Percentage of SS, all layers
    value: 5.87
    tolerance: 0.587
    unit: '%'
  - quantity: Percentage of SS, SO
    value: 5.90
    tolerance: 0.59
    unit: '%'
  - quantity: Percentage of SS, dSP
    value: 6.80
    tolerance: 0.68
    unit: '%'
  - quantity: Percentage of SS, sSP
    value: 3.64
    tolerance: 0.364
    unit: '%'
  - quantity: Percentage of SS, SR
    value: 4.29
    tolerance: 0.429
    unit: '%'
  - quantity: Percentage of SS, SLM
    value: 10.76
    tolerance: 1.076
    unit: '%'
  criterion: Counts of synapses in the counting frame pooled over subjects (Table 1). Chi-squared test on
    the 5 by 2 table at p < 0.001 (U). Reproduced when it is significant and all percentages are within
    tolerance; partially reproduced when it is significant, AS exceed 85% in every layer and SLM has the
    highest percentage of SS.
- id: fig2c-ss-more-in-slm
  statement: The proportion of symmetric (inhibitory) synapses is higher in SLM (10.76%) than in any other
    layer.
  source: Results, Proportion of AS and SS, paragraph 2; Table 1
  quote: the proportion of SS was significantly higher in SLM than in any other layer (10.76%
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: SLM against each other layer
    test: chi-squared
    p: 0.0001
    p_relation: "<"
    n: 19,269 synapses in the five layers
  criterion: Pairwise 2x2 tests (X) of AS and SS counts, SLM against each other layer. Reproduced when SLM
    is higher at p < 0.001 in all four.
- id: fig2c-as-lower-in-dsp
  statement: The proportion of asymmetric synapses is lower in dSP (93.20%) than in sSP (96.36%) and SR
    (95.71%).
  source: Results, Proportion of AS and SS, paragraph 2; Figure 2c; Table 1
  quote: the frequency of AS was significantly lower in dSP (93.20%) as compared to sSP (96.36% ... and SR
    (95.71%
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: dSP against sSP
    test: chi-squared
    p: 4.381e-12
    n: 4,130 and 5,379 synapses
  - about: dSP against SR
    test: chi-squared
    p: 7.478e-07
    n: 4,130 and 4,008 synapses
  criterion: Pairwise 2x2 tests (X) of AS and SS counts. Reproduced when dSP is lower at p < 0.001 in both;
    partially reproduced when in one.
- id: sup1b-most-synapses-on-spines
  statement: Most synapses are on dendritic spines (79.10%), from 59.12% in SLM to 88.29% in sSP.
  source: Results, Total synaptic population, paragraph 1; Supplementary file 1B
  quote: most synapses (AS+SS) were established on dendritic spines ... (n = 7,469; 79.10%, ranging from
    59.12% in SLM to 88.29% in sSP
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: Percentage of synapses on dendritic shafts, all layers
    value: 20.90
    tolerance: 2.09
    unit: '%'
  - quantity: Percentage of synapses on dendritic shafts, sSP
    value: 11.71
    tolerance: 1.171
    unit: '%'
  - quantity: Percentage of synapses on dendritic shafts, SLM
    value: 40.88
    tolerance: 4.088
    unit: '%'
  criterion: Synapses with an identified target (S), pooled over subjects. Reproduced when all values are
    within tolerance, sSP has the lowest and SLM the highest share on shafts, and spines hold more than
    half in every layer. Partially reproduced when the last two hold.
- id: sup1b-spiny-over-aspiny-shafts
  statement: Synapses on spiny shafts outnumber those on aspiny shafts in every layer except SLM.
  source: Results, Total synaptic population, paragraph 1; Supplementary file 1B
  quote: Synapses (AS+SS) on spiny shafts were more abundant than synapses on aspiny shafts in all CA1
    layers, except for SLM
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - test: chi-squared
    p: 0.0001
    p_relation: "<"
    n: 1,973 axodendritic synapses
  criterion: Counts on spiny and aspiny shafts per layer, AS and SS together. The paper does not say what
    table was tested. The readings are (a) shaft type by the five layers; (b) in each layer, the two
    counts against equal numbers. Reproduced when spiny exceeds aspiny in SO, dSP, sSP and SR and not in
    SLM, with p < 0.001 (U) under one reading; partially reproduced when only the directions hold. On the
    printed counts (b) gives p = 0.0002 in SR, above the printed bound and below the Methods' threshold.
- id: fig5-axospinous-as-most-abundant
  statement: Axospinous AS are the most abundant type of synapse in all layers (78.04%), followed by
    axodendritic AS (11.44%), except in sSP where axodendritic SS come second (9.46% overall);
    axospinous SS are scarce (1.06%).
  source: Results, Total synaptic population, paragraph 2; Figure 5; Figure 5-figure supplement 1a;
    Supplementary file 1B
  quote: axospinous AS were clearly the most abundant type of synapses in all layers (n = 7,369; 78.04% ...
    followed by axodendritic AS, except for sSP (n = 1,080; 11.44% ... where axodendritic SS were the
    second most abundant type of synapses (n = 893; 9.46% ... Axospinous SS were remarkably scarce (n =
    100; 1.06%
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: Percentage of axospinous AS
    value: 78.04
    tolerance: 7.8
    unit: '%'
  - quantity: Percentage of axodendritic AS
    value: 11.44
    tolerance: 1.144
    unit: '%'
  - quantity: Percentage of axodendritic SS
    value: 9.46
    tolerance: 0.946
    unit: '%'
  - quantity: Percentage of axospinous SS
    value: 1.06
    tolerance: 0.106
    unit: '%'
  criterion: Synapses with an identified target (S), pooled over subjects and layers. Reproduced when all
    four values are within tolerance and the stated ranks hold in every layer; partially reproduced when
    only the ranks hold.
- id: sup1c-axodendritic-more-in-slm
  statement: The proportions of target types differ between layers, and both axodendritic AS and
    axodendritic SS are more frequent in SLM (22.42% and 18.46%) than in any other layer.
  source: Results, Total synaptic population, paragraph 3; Supplementary files 1B and 1C
  quote: Significant differences in the proportion of synapses were found between layers ... Both
    axodendritic AS and axodendritic SS were clearly more frequent in SLM than in any other layer
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: four target types across the five layers
    test: chi-squared
    p: 0.0001
    p_relation: "<"
    n: 9,442 synapses
  - about: axodendritic AS and axodendritic SS, SLM against each other layer
    test: chi-squared
    p: 0.0001
    p_relation: "<"
  expected:
  - quantity: Percentage of axodendritic AS, SLM
    value: 22.42
    tolerance: 2.242
    unit: '%'
  - quantity: Percentage of axodendritic SS, SLM
    value: 18.46
    tolerance: 1.846
    unit: '%'
  criterion: Chi-squared test on the 5x4 table of layer by target type, then pairwise 2x2 tests (X), as in
    the legend of Supplementary file 1C. Reproduced when the 5x4 test and all eight comparisons with SLM
    are significant at p < 0.001 with SLM higher, and both values are within tolerance; partially
    reproduced when this holds for one of the two types, or when only a value is out of tolerance.
- id: sup1c-ssp-axospinous-as
  statement: sSP has the largest proportion of axospinous AS (87.61%) and the lowest of axodendritic AS
    (5.25%) of all layers.
  source: Results, Total synaptic population, paragraph 3; Supplementary files 1B and 1C
  quote: sSP presented the largest proportion of axospinous AS (χ 2 , p<0.0001) and the lowest frequency
    of axodendritic AS
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: axospinous AS, sSP against the other layers
    test: chi-squared
    p: 0.0001
    p_relation: "<"
  - about: axodendritic AS, sSP against the other layers
    test: chi-squared
    p: 0.0001
    p_relation: "<"
  expected:
  - quantity: Percentage of axodendritic AS, sSP
    value: 5.25
    tolerance: 0.525
    unit: '%'
  criterion: Pairwise 2x2 tests (X) of sSP against each other layer, for the two types. Reproduced when sSP
    is highest for axospinous AS and lowest for axodendritic AS at p < 0.001 in all eight, with the value
    within tolerance; partially reproduced when this holds for one of the types, or when only the value
    is out of tolerance.
- id: sup1d-so-against-dsp
  statement: SO has fewer axospinous AS (76.48% against 81.16%) and more axodendritic AS (14.58% against
    9.17%) than dSP.
  source: Results, Total synaptic population, paragraph 3; Supplementary files 1B, 1D and 1E
  quote: a lower prevalence of axospinous AS and a larger proportion of axodendritic AS were observed in SO
    compared to dSP
  datasets: [ebrains-nrfb-7n5]
  statistics:
  - about: axospinous AS, SO against dSP
    test: chi-squared
    p: 0.0004
    n: 1,777 and 2,203 synapses
  - about: axodendritic AS, SO against dSP
    test: chi-squared
    p: 1.518e-07
    n: 1,777 and 2,203 synapses
  criterion: The 2x2 tests of Supplementary files 1D and 1E (X). Reproduced when both differences hold in
    the stated direction at p < 0.001; partially reproduced when one does.
- id: sup1c-axospinous-ss-dsp-slm
  statement: Axospinous SS are more prevalent in dSP (1.68%) and SLM (2.32%) than in the other layers.
  source: Results, Total synaptic population, paragraph 3; Supplementary files 1B, 1C and 1G
  quote: the prevalence of axospinous SS was significantly higher in dSP and SLM than in any other layer
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: dSP against SO and dSP against sSP
    test: chi-squared
    p: 0.001
    p_relation: "<"
  - about: the other comparisons
    test: chi-squared
    p: 0.0001
    p_relation: "<"
  criterion: Pairwise 2x2 tests (X) of dSP and of SLM against each of SO, sSP and SR. Reproduced when all
    six are significant at p < 0.001 with dSP or SLM higher; partially reproduced when four or five are.
    The counts printed in Supplementary file 1C give p = 0.0014 for dSP against sSP and 0.00014 for dSP
    against SR without Yates' correction, weaker than the text states.
- id: fig4l-as-prefer-spines
  statement: In every layer most AS are on dendritic spines (87.22%, from 71.70% in SLM to 94.34% in sSP),
    almost always on the spine head (over 99.5%).
  source: Results, Postsynaptic preference of AS and SS, paragraph 1; Figure 4l; Figure 5; Supplementary
    file 1H
  quote: most AS were established on dendritic spines (n = 7,369; 87.22%, ranging from 71.70% in SLM to
    94.34% in sSP in the population of AS ... and they were found almost exclusively on the head of the
    spines (>99.5% in all layers
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: Percentage of AS on dendritic shafts, all layers
    value: 12.78
    tolerance: 1.278
    unit: '%'
  - quantity: Percentage of AS on dendritic shafts, sSP
    value: 5.66
    tolerance: 0.566
    unit: '%'
  - quantity: Percentage of AS on dendritic shafts, SLM
    value: 28.30
    tolerance: 2.83
    unit: '%'
  criterion: AS with an identified target (S), pooled over subjects. Reproduced when the values are within
    tolerance and at least 99.5% of axospinous AS are on the head in every layer; partially reproduced
    when spines hold more than half of the AS in every layer and another part fails.
- id: fig4m-ss-prefer-shafts
  statement: In every layer most SS are on dendritic shafts (89.93%, from 82.63% in dSP to 96.36% in SR),
    mostly spiny shafts except in SLM; the few axospinous SS are mostly on the spine head (82%).
  source: Results, Postsynaptic preference of AS and SS, paragraph 1; Figure 4m; Figure 5; Supplementary
    files 1B and 1H
  quote: In the case of SS, most were axodendritic (n = 893; 89.93%), ranging from 82.63% in dSP to 96.36%
    in SR ... SS showed a clear preference for spiny shafts in all layers except in SLM ... These
    axospinous SS were found especially on the head of the spines (82%
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: Percentage of SS on dendritic spines, all layers
    value: 10.07
    tolerance: 1.007
    unit: '%'
  - quantity: Percentage of axospinous SS on the spine head
    value: 82
    tolerance: 8.2
    unit: '%'
  criterion: SS with an identified target (S), pooled over subjects. Reproduced when both values are within
    tolerance, shafts hold more than half of the SS in every layer, and spiny shafts have more SS than
    aspiny shafts in every layer but SLM. Partially reproduced when only the statements on layers hold.
- id: as-shaft-preference-by-layer
  statement: The AS on dendritic shafts prefer spiny shafts in SO and sSP and aspiny shafts in SLM.
  source: Results, Postsynaptic preference of AS and SS, paragraph 1; Figure 5; Supplementary file 1B
  quote: The remaining AS were established on dendritic shafts ... with a preference for spiny shafts in SO
    and sSP, whereas in SLM the preference was for aspiny shafts
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  criterion: Counts of axodendritic AS on spiny and aspiny shafts, pooled over subjects (Supplementary file
    1B has 165 and 94 in SO, 82 and 49 in sSP, 81 and 219 in SLM). The paper reports no test. Reproduced
    when the larger count is on the stated shaft type in all three layers; partially reproduced in two.
- id: target-association
  statement: In every layer AS are associated with spines and SS with shafts, and the preference of SS for
    shafts holds for spiny and for aspiny shafts.
  source: Results, Postsynaptic preference of AS and SS, paragraph 2
  quote: In every layer, we found a consistent association for AS and dendritic spines, and for SS and
    dendritic shafts (χ 2 , p<0.0001). Moreover, the preference of inhibitory contacts for dendritic
    shafts was found for both spiny and aspiny dendritic shafts, regardless of the layer
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: AS and SS by spine and shaft, every layer
    test: chi-squared
    p: 0.0001
    p_relation: "<"
  - about: spiny and aspiny shafts taken apart, every layer
    test: chi-squared
    p: 0.0001
    p_relation: "<"
  criterion: Per layer, 2x2 chi-squared tests of synapse type by target (spine or shaft; spine or spiny
    shaft; spine or aspiny shaft). The paper does not say what the shaft types were compared with; spines
    are the reading that fits a preference for shafts, and one shaft type against all other targets is the
    other. Reproduced when all tests are significant at p < 0.001 (U) with SS over-represented on shafts,
    under one reading; partially reproduced when the spine or shaft test holds in every layer and
    another fails.
- id: shaft-types-as-ss
  statement: Spiny shafts receive a higher proportion of SS than AS in all layers except SO, and aspiny
    shafts a higher proportion of AS than SS in all layers, especially in dSP.
  source: Results, Postsynaptic preference of AS and SS, paragraph 2; Supplementary file 1B
  quote: Spiny shafts received a higher proportion of SS than AS in all layers, except for SO, while aspiny
    shafts received a higher proportion of AS than SS in all layers, especially in dSP
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  criterion: The share of AS and of SS among the synapses on each shaft type, per layer, pooled over
    subjects. This reading agrees with the counts of Supplementary file 1B. The other reading, the share
    of each synapse type's axodendritic contacts that falls on each shaft type, is shown. No test is
    reported. Reproduced when all ten directions hold and the AS share on aspiny shafts is highest in dSP,
    under one reading; partially reproduced when at least eight directions hold.
- id: figs5-1c-multisynaptic-spines
  statement: Spines with several synapses (2.11%) and spines with several heads (1.39%) are scarce but
    found in all layers, and spines whose only synapse is symmetric are extremely rare.
  source: Results, Postsynaptic preference of AS and SS, paragraph 3; Figure 5-figure supplement 1c;
    Supplementary file 1I
  quote: dendritic spines receiving multiple synapses were found in all layers (2.11% of total spines in all
    layers ... whereas single axospinous SS were extremely rare or even not found in some layers ...
    multiple-headed dendritic spines (double-headed in most cases) were also observed (1.39% of total
    spines in all layers
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: Percentage of spines with more than one synapse
    value: 2.11
    tolerance: 0.211
    unit: '%'
  - quantity: Percentage of spines with more than one head
    value: 1.39
    tolerance: 0.139
    unit: '%'
  criterion: Needs a record of which synapses share a spine and of the number of heads. The denominator is
    the spines with an identified synapse, 7,310 for the first value and 7,286 for the second in
    Supplementary file 1I. That table also has 157 multisynaptic spines, which is 2.15% of 7,310, within
    tolerance. Reproduced when both values are within tolerance, both kinds of spine occur in every layer,
    and spines with a single SS are below 1% (11 of 7,310 in the table).
- id: fig2ef-macular-most
  statement: Most AS (85.95%) and SS (80.55%) are macular, more than 75% in every layer, followed by
    perforated synapses among AS (8.13%) and horseshoe-shaped synapses among SS (11.94%).
  source: Results, Shape of the synaptic junctions, paragraph 1; Figure 2e and 2f; Supplementary file 1J
  quote: The vast majority of both AS and SS (more than 75% in all layers) had a macular shape (85.95% and
    80.55%, respectively ... followed by perforated synapses in the case of AS (8.13% ... and
    horseshoe-shaped synapses in the case of SS (11.94%
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: Percentage of macular synapses among AS
    value: 85.95
    tolerance: 8.6
    unit: '%'
  - quantity: Percentage of macular synapses among SS
    value: 80.55
    tolerance: 8.1
    unit: '%'
  - quantity: Percentage of perforated synapses among AS
    value: 8.13
    tolerance: 0.813
    unit: '%'
  - quantity: Percentage of horseshoe-shaped synapses among SS
    value: 11.94
    tolerance: 1.194
    unit: '%'
  criterion: Synapses in the counting frame (S), pooled over subjects. Reproduced when all values are within
    tolerance and macular synapses exceed 75% of AS and of SS in every layer; partially reproduced when
    only the latter and the second ranks hold.
- id: fig2e-complex-as-in-slm
  statement: AS with complex shapes, and horseshoe-shaped AS in particular (7.21%), are more abundant in SLM
    than in any other layer.
  source: Results, Shape of the synaptic junctions, paragraph 1; Figure 2e; Supplementary file 1J
  quote: AS with complex shapes (that is, including either horseshoe-shaped, perforated or fragmented) were
    more abundant in SLM than in any other layer (χ 2 , p<0.001; Figure 2e ), especially horseshoe-shaped
    synapses
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: complex-shaped AS, SLM against the other layers
    test: chi-squared
    p: 0.001
    p_relation: "<"
  - about: horseshoe-shaped AS, SLM against the other layers
    test: chi-squared
    p: 0.0001
    p_relation: "<"
  criterion: Pairwise 2x2 tests (X) of SLM against each other layer, for complex against macular AS and for
    horseshoe-shaped against all other AS. Reproduced when SLM is higher at p < 0.001 in all eight;
    partially reproduced when in all four of one of the two measures.
- id: figs2-2e-slm-complex-on-shafts
  statement: In SLM, complex-shaped AS are more frequent among axodendritic than among axospinous AS, the
    only layer where this is so.
  source: Results, Shape of the synaptic junctions, paragraph 1; Figure 2-figure supplement 2e and its
    legend; Supplementary file 1K
  quote: Only in SLM, non-macular synapses are more abundant in the axodendritic AS population than in the
    axospinous AS one
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: SLM, shape by target
    test: chi-squared
    p: 1.259e-05
    n: 300 axodendritic and 760 axospinous AS
  criterion: Per layer, a 2x2 chi-squared test of macular or complex shape by axodendritic or axospinous
    target. Reproduced when complex shapes are more frequent on shafts in SLM at p < 0.001 (U) and less
    frequent on shafts in the other four layers (32.7% against 19.7% in SLM in Supplementary file 1K);
    partially reproduced when only the SLM part holds. The Results word this as complex synapses being
    "mainly located in dendritic shafts"; by count more are on spines in the same table (150 against 98),
    so the legend's wording is followed.
- id: fig2e-perforated-so-dsp
  statement: Perforated AS are more frequent in SO (9.44%) and dSP (9.28%) than in sSP (7.16%) and SR
    (7.14%).
  source: Results, Shape of the synaptic junctions, paragraph 1; Figure 2e; Supplementary file 1J
  quote: perforated AS were observed more frequently in SO and dSP than in sSP and SR
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - test: chi-squared
    p: 0.001
    p_relation: "<"
  criterion: Pairwise 2x2 tests (X) of perforated against all other AS. Reproduced when all four
    comparisons are significant at p < 0.001 in the stated direction; partially reproduced when two or
    three are.
- id: fig2f-ss-shapes-same-across-layers
  statement: The shapes of SS do not differ between layers.
  source: Results, Shape of the synaptic junctions, paragraph 1; Figure 2f; Supplementary file 1J
  quote: No differences could be observed in the case of SS
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - test: chi-squared
    p: 0.001
    p_relation: ">"
    n: 1,131 SS
  criterion: A claim of absence, judged on the paper's chi-squared test at p < 0.001. Following the
    procedure of the legend of Supplementary file 1C, the table of the five layers by four shapes, then
    pairwise 2x2 tests per shape. Reproduced when none is significant and not reproduced when one is.
- id: horseshoe-more-in-ss
  statement: Horseshoe-shaped synapses are more abundant among SS than among AS in all layers, and no shape
    is more frequent among AS.
  source: Results, Shape of the synaptic junctions, paragraph 2; Supplementary file 1J
  quote: horseshoe-shaped synapses were significantly more abundant in the SS population than in the AS
    population in all layers (χ 2 , p<0.001). No synaptic shape was more frequent among AS
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: horseshoe-shaped synapses, SS against AS, each layer
    test: chi-squared
    p: 0.001
    p_relation: "<"
  criterion: Per layer, 2x2 chi-squared tests of each shape against all others, by synapse type (X).
    Reproduced when horseshoe-shaped synapses are more frequent among SS at p < 0.001 in all five layers
    and no shape is more frequent among AS at p < 0.001. Partially reproduced when the horseshoe result
    holds in three or four layers, or when a shape is more frequent among AS. The counts printed in
    Supplementary file 1J give p = 0.005 in sSP and in SLM, and p = 0.00004 for more macular synapses
    among AS in dSP, so they do not support the sentence in full.
- id: fig6a-as-larger-than-ss
  statement: AS have a larger mean SAS area than SS over all layers (89,728 against 67,236 square nm).
  source: Results, SAS area and perimeter, paragraph 2; Figure 6a; Table 1; Supplementary file 1L
  quote: The mean SAS areas of AS and SS were 89,727.65 nm 2 and 67,236.17 nm 2 , respectively ... AS had
    significantly larger areas than SS when considering all synapses together (MW, p=0.032
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: SAS area, AS against SS, all layers
    test: Mann-Whitney U
    p: 0.032
    n: 5 subjects
  expected:
  - quantity: Mean SAS area of AS
    value: 89727.65
    tolerance: 8973
    unit: square nm
  - quantity: Mean SAS area of SS
    value: 67236.17
    tolerance: 6724
    unit: square nm
  criterion: Corrected area (C); one value per subject and type, the mean over its synapses in all layers,
    then the mean over subjects (U, N). The mean over all synapses is a variant. Reproduced when both
    values are within tolerance and the MW test on subject values gives p < 0.05 with AS larger;
    partially reproduced when only the test holds.
- id: fig6a-as-ss-area-by-layer
  statement: Within layers, AS are larger than SS in dSP, sSP and SLM only.
  source: Results, SAS area and perimeter, paragraph 2; Figure 6a; Supplementary file 1L
  quote: when focusing on particular layers, this difference in area between AS and SS was only observed in
    dSP, sSP and SLM (MW, p=0.016, p=0.032 and p=0.008, respectively
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: dSP
    test: Mann-Whitney U
    p: 0.016
    n: 5 subjects
  - about: sSP
    test: Mann-Whitney U
    p: 0.032
    n: 5 subjects
  - about: SLM
    test: Mann-Whitney U
    p: 0.008
    n: 5 subjects
  criterion: Per layer, an MW test between the subjects' mean areas of AS and of SS (U). Reproduced when AS
    are larger at p < 0.05 in dSP, sSP and SLM and no difference is significant in SO and SR; partially
    reproduced when two of the three differences hold.
- id: size-same-across-layers
  statement: SAS area and perimeter do not differ between layers, for AS or for SS.
  source: Results, SAS area and perimeter, paragraph 2; Figure 6a; Supplementary file 1L
  quote: No differences were observed between layers regarding the size (area and perimeter) of the synapses
    both for AS (ANOVA, p>0.05 ... and SS (ANOVA, p>0.05
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: AS, area and perimeter
    test: one-way ANOVA, Tukey post hoc
    p: 0.05
    p_relation: ">"
    n: 5 subjects per layer
  - about: SS, area and perimeter
    test: one-way ANOVA, Tukey post hoc
    p: 0.05
    p_relation: ">"
    n: 5 subjects per layer
  criterion: A claim of absence, judged on the paper's test, a one-way ANOVA across the five layers on
    subject means (U), for area and perimeter of AS and of SS. Reproduced when none of the four is
    significant at p < 0.05 and not reproduced when one is. The layer means are given either way.
- id: perimeter-as-ss-no-difference
  statement: SAS perimeter does not differ between AS (1,459 nm) and SS (1,378 nm).
  source: Results, SAS area and perimeter, paragraph 2; Supplementary file 1L
  quote: the mean SAS perimeters of AS and SS were 1,458.82 and 1,378.38 nm, respectively ... No differences
    were found in perimeter measurements (MW, p>0.05)
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: SAS perimeter, AS against SS
    test: Mann-Whitney U
    p: 0.05
    p_relation: ">"
    n: 5 subjects
  expected:
  - quantity: Mean SAS perimeter of AS
    value: 1458.82
    tolerance: 145.9
    unit: nm
  - quantity: Mean SAS perimeter of SS
    value: 1378.38
    tolerance: 137.8
    unit: nm
  criterion: A claim of absence, judged on the paper's MW test between subject means of AS and SS (U), over
    all layers and in each layer, as the sentence follows both comparisons of area. Reproduced when none
    is significant at p < 0.05 and both means are within tolerance; not reproduced when the test over all
    layers or in any layer is significant.
- id: area-perimeter-correlated
  statement: SAS area and perimeter are strongly correlated (R2 = 0.81 for all synapses, 0.82 for AS, 0.81
    for SS).
  source: Results, SAS area and perimeter, paragraph 2
  quote: there was a strong correlation between these two parameters (R 2 = 0.81 for all synapses; R 2 =
    0.82 for AS; R 2 = 0.81 for SS)
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: R2 of area and perimeter, all synapses
    value: 0.81
    tolerance: 0.081
  - quantity: R2 of area and perimeter, AS
    value: 0.82
    tolerance: 0.082
  - quantity: R2 of area and perimeter, SS
    value: 0.81
    tolerance: 0.081
  criterion: Over single synapses in the counting frame (S). The form of the fit is not stated. The
    readings are (a) a linear correlation; (b) a power law, linear in the logarithms. Reproduced when all
    three values are within tolerance under one reading.
- id: size-distribution-skewed
  statement: The distributions of SAS area are positively skewed for AS and SS, over all layers and within
    each layer, most synapses being small.
  source: Results, SAS area and perimeter, paragraph 3; Figure 6b; Figure 6-figure supplement 1a, b
  quote: Frequency histograms had similar shapes for both types of synapses when considering all layers and
    within each layer, with a positive skewness (that is, most synapses presented small SAS area values)
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  criterion: The paper shows this in histograms. The sample skewness of the area (a standard statistic, not
    named by the paper) over single synapses, for AS and SS, in each layer and in all. Reproduced when all
    twelve are positive and each median is below its mean.
- id: fig6b-size-distributions-overlap
  statement: The distributions of SAS area do not differ between AS and SS, or between layers.
  source: Results, SAS area and perimeter, paragraph 3; Figure 6b; Figure 6-figure supplement 1a, b
  quote: the frequency distributions of AS and SS greatly overlapped, as did the frequency distributions of
    SAS area between the layers (KS, p>0.001
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: AS against SS, and between layers (Results)
    test: Kolmogorov-Smirnov
    p: 0.001
    p_relation: ">"
    n: 18,138 AS and 1,131 SS
  - about: AS against SS (Figure 6b legend)
    test: Kolmogorov-Smirnov
    p: 0.05
    p_relation: ">"
    n: 18,138 AS and 1,131 SS
  criterion: A claim of absence, judged on the paper's test. The Methods give KS tests the number of
    synapses as sample size and the threshold p < 0.001. Two-sample KS tests on the areas of single
    synapses, AS against SS over all layers and in each layer, and between every pair of layers for AS and
    for SS. Reproduced when none is significant at p < 0.001 and not reproduced when one is, with the KS
    distances given. KS tests on the binned relative frequencies of the plotted histograms, which would
    have far less power, are shown as a variant.
- id: figs6-2-lognormal-fit
  statement: The distributions of SAS area of AS and SS can be fitted with log-normal or log-logistic
    functions, in each layer and in the whole CA1.
  source: Results, SAS area and perimeter, paragraph 3; Figure 6-figure supplement 2; Supplementary file 1L
  quote: both types of synapses (AS and SS) can be fitted to log-normal or log-logistic probability density
    functions
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: Log-normal sigma, AS, all layers
    value: 0.72
    tolerance: 0.072
  - quantity: Log-normal mu, AS, all layers
    value: 11.12
    tolerance: 0.1
  - quantity: Log-normal sigma, SS, all layers
    value: 0.74
    tolerance: 0.074
  - quantity: Log-normal mu, SS, all layers
    value: 10.87
    tolerance: 0.1
  - quantity: Log-logistic alpha, AS, all layers
    value: 2.35
    tolerance: 0.235
  - quantity: Log-logistic beta, AS, all layers
    value: 63425
    tolerance: 6343
    unit: square nm
  - quantity: Log-logistic alpha, SS, all layers
    value: 2.48
    tolerance: 0.248
  - quantity: Log-logistic beta, SS, all layers
    value: 55292
    tolerance: 5529
    unit: square nm
  criterion: Fits to the corrected areas in square nm (C) of all synapses pooled. Mu is on a log scale, so
    its tolerance of 0.1 is about 10% of the median area. EasyFit was used and the paper names neither its
    fitting method nor a measure of fit. The readings are (a) maximum likelihood on single synapses; (b)
    least squares to the frequency histogram. Reproduced when, under one reading, the parameters of both
    families are within tolerance; partially reproduced when those of one family are, for AS and SS. The
    log-logistic location is reported and not judged. The layers' fits are compared with Supplementary
    file 1L, and the KS distance of each fit is given.
- id: fig6c-axodendritic-as-larger-only-slm
  statement: Axodendritic AS are larger than axospinous AS on average (117,360 against 98,201 square nm), a
    difference that is not significant overall and is significant only in SLM, for area and perimeter.
  source: Results, SAS area and perimeter, paragraph 4; Figure 6c; Supplementary file 1M
  quote: these differences were not statistically significant (MW, p>0.05 ... Only axodendritic AS in SLM
    were significantly larger than axospinous AS regarding both SAS area and perimeter (MW, p=0.008 for
    area, p=0.016 for perimeter
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: all layers, area and perimeter
    test: Mann-Whitney U
    p: 0.05
    p_relation: ">"
    n: 5 subjects
  - about: SLM, area
    test: Mann-Whitney U
    p: 0.008
    n: 5 subjects
  - about: SLM, perimeter
    test: Mann-Whitney U
    p: 0.016
    n: 5 subjects
  expected:
  - quantity: Mean SAS area, axodendritic AS, all layers
    value: 117360.02
    tolerance: 11736
    unit: square nm
  - quantity: Mean SAS area, axospinous AS, all layers
    value: 98200.61
    tolerance: 9820
    unit: square nm
  criterion: MW tests between the subjects' means of axodendritic and axospinous AS (U), over all layers and
    in each. Reproduced when SLM is significant at p < 0.05 for area and perimeter with axodendritic
    larger, no other test is, and both values are within tolerance. Partially reproduced when the SLM
    result holds and another part fails.
- id: fig6d-axodendritic-ss-larger-only-slm
  statement: Axodendritic SS have a larger mean area than axospinous SS (71,218 against 49,045 square nm),
    significantly so only in SLM.
  source: Results, SAS area and perimeter, paragraph 4; Figure 6d; Supplementary file 1M
  quote: axodendritic SS (71,218.23 nm 2 ) had a larger mean area than axospinous SS (49,044.59 nm 2 ) ...
    this difference in the mean SAS area was significant only in SLM (MW, p=0.032
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: SLM, area
    test: Mann-Whitney U
    p: 0.032
    n: 5 subjects
  expected:
  - quantity: Mean SAS area, axodendritic SS, all layers
    value: 71218.23
    tolerance: 7122
    unit: square nm
  - quantity: Mean SAS area, axospinous SS, all layers
    value: 49044.59
    tolerance: 4904
    unit: square nm
  criterion: As fig6c-axodendritic-as-larger-only-slm, for the area of SS. A subject with no axospinous SS
    in a layer has no value there (AB2 in SLM in Supplementary file 1Y). Reproduced when SLM is
    significant at p < 0.05 with axodendritic larger, no other layer is, and both values are within
    tolerance; partially reproduced when the SLM result holds and another part fails.
- id: fig6e-macular-as-smaller
  statement: Macular AS are smaller than horseshoe-shaped, perforated and fragmented AS, in area and
    perimeter, over all layers and in each layer.
  source: Results, SAS area and perimeter, paragraph 5; Figure 6e; Supplementary file 1N
  quote: Macular synapses were smaller than the rest of the more complex-shaped synapses for both AS (mean
    macular SAS area ... these differences were only significant in the case of AS, as demonstrated by both
    mean SAS area and perimeter (ANOVA, p<0.0001 in all cases, except for macular AS and horseshoe-shaped
    AS, p=0.002 ... This difference was also observed between AS in all layers (ANOVA, p<0.05
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: macular against perforated and fragmented AS, all layers
    test: one-way ANOVA, Tukey post hoc
    p: 0.0001
    p_relation: "<"
    n: 5 subjects
  - about: macular against horseshoe-shaped AS, all layers
    test: one-way ANOVA, Tukey post hoc
    p: 0.002
    n: 5 subjects
  - about: macular against complex AS, each layer
    test: one-way ANOVA, Tukey post hoc
    p: 0.05
    p_relation: "<"
    n: 5 subjects
  expected:
  - quantity: Mean SAS area, macular AS
    value: 70322.92
    tolerance: 7032
    unit: square nm
  - quantity: Mean SAS area, complex-shaped AS
    value: 200539.32
    tolerance: 20054
    unit: square nm
  criterion: Subject means per shape; one-way ANOVA across the four shapes with Tukey tests (U). The complex
    mean is the unweighted mean of the three shapes' means (N); the printed horseshoe value that enters
    it is lower than every layer's own, so the mean over subjects of all their complex AS is a second
    reading. Reproduced when macular AS are smaller than each other shape at p < 0.05 in area and
    perimeter over all layers, and in area in every layer, and both values are within tolerance under one
    reading. Partially reproduced when the tests over all layers hold and another part fails.
- id: fig6f-macular-ss-not-significant
  statement: Macular SS are smaller on average than complex-shaped SS (56,770 against 115,170 square nm) but
    the difference is not significant.
  source: Results, SAS area and perimeter, paragraph 5; Figure 6f and Figure 6 legend; Supplementary file 1N
  quote: Macular synapses are significantly smaller than the other more complex-shaped ones (i.e.,
    horseshoe-shaped (HS), perforated and fragmented); however, this difference is only significant for AS
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: Mean SAS area, macular SS
    value: 56769.81
    tolerance: 5677
    unit: square nm
  - quantity: Mean SAS area, complex-shaped SS
    value: 115170.07
    tolerance: 11517
    unit: square nm
  criterion: The absence of a significant difference is judged on the paper's test, a one-way ANOVA with
    Tukey tests on subject means across the four shapes of SS, over all layers (U). Reproduced when no
    comparison of macular with another shape is significant at p < 0.05, the macular mean is the smallest,
    and both values are within tolerance (complex mean as the mean of the three shapes, N). Not
    reproduced when a comparison is significant.
- id: shape-size-same-across-layers
  statement: The size of each synaptic shape does not differ between layers.
  source: Results, SAS area and perimeter, paragraph 5; Supplementary file 1N
  quote: No differences were observed in the synaptic size of the different synaptic shapes between the
    layers (ANOVA, p>0.05)
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - test: one-way ANOVA, Tukey post hoc
    p: 0.05
    p_relation: ">"
    n: 5 subjects per layer
  criterion: A claim of absence, judged on the paper's test. For each shape, for AS and SS, a one-way ANOVA
    across layers on subject means of area and of perimeter (U). Reproduced when none is significant at p
    < 0.05 and not reproduced when one is.
- id: curvature-weakly-correlated
  statement: SAS curvature has very little association with area (R2 = 0.05) or perimeter (R2 = 0.08).
  source: Results, SAS curvature, paragraph 1
  quote: curvature measurements showed very little association with either area (R 2 = 0.05 for all synapses;
    R 2 = 0.05 for AS; R 2 = 0.00 for SS) or perimeter (R 2 = 0.08 for all synapses; R 2 = 0.09 for AS; R 2
    = 0.00 for SS)
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  criterion: R2 over single synapses, as in area-perimeter-correlated, with curvature as 1 minus the ratio
    of the projected area to the area of the SAS (Methods, Morphological and spatial measurements).
    Reproduced when each of the six values is within 0.03 of the printed one; partially reproduced when
    all are below 0.15. A 10% tolerance on values this close to zero would be below the rounding of the
    printed numbers, so these absolute bounds, chosen here, replace it.
- id: figs6-3a-curvature-no-difference
  statement: SAS curvature does not differ between AS (0.050) and SS (0.047), or between layers.
  source: Results, SAS curvature, paragraph 2; Figure 6-figure supplement 3a; Supplementary file 1L
  quote: No differences in the curvature of the synapses were observed between AS and SS (mean SAS curvature
    of AS ... Likewise, no curvature differences were seen between the layers (ANOVA, p>0.05
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: curvature between layers
    test: one-way ANOVA, Tukey post hoc
    p: 0.05
    p_relation: ">"
    n: 5 subjects per layer
  expected:
  - quantity: Mean SAS curvature, AS
    value: 0.050
    tolerance: 0.005
  - quantity: Mean SAS curvature, SS
    value: 0.047
    tolerance: 0.0047
  criterion: A claim of absence. Between layers, the paper's one-way ANOVA on subject means, for AS and for
    SS (U). Between AS and SS the paper names no test here; the MW test on subject means is used, as for
    the other AS and SS comparisons. Reproduced when no test is significant at p < 0.05 and both means are
    within tolerance; not reproduced when a test is significant.
- id: figs6-1cd-curvature-distribution
  statement: Curvature is positively skewed, flatter synapses being more common, and its distributions
    overlap between AS and SS and between layers.
  source: Results, SAS curvature, paragraph 3; Figure 6-figure supplements 1c, d and 3b
  quote: The frequency histograms of SAS curvature ratios showed a positive skewness ... meaning a larger
    prevalence of flatter synapses than more curved ones for both AS and SS populations, but also within
    every layer, with great overlap among all the distributions (KS, p>0.001
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - test: Kolmogorov-Smirnov
    p: 0.001
    p_relation: ">"
    n: 18,138 AS and 1,131 SS
  criterion: Skewness as in size-distribution-skewed, and KS tests as in fig6b-size-distributions-overlap,
    on curvature. Reproduced when all skewness values are positive and no KS test is significant at p <
    0.001. Partially reproduced when the skewness holds and a KS test is significant; the overlap is then
    not reproduced, and the notes say so.
- id: figs6-3cd-curvature-targets
  statement: Curvature does not differ between axospinous and axodendritic synapses, for AS or SS.
  source: Results, SAS curvature, paragraph 4; Figure 6-figure supplement 3c, d; Supplementary file 1M
  quote: the curvature ratio of axospinous and axodendritic synapses did not differ for either population
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: axospinous against axodendritic, AS and SS
    test: Mann-Whitney U
    p: 0.05
    p_relation: ">"
    n: 5 subjects
  criterion: A claim of absence, judged on the paper's MW test between subject means (U), for AS and for SS,
    over all layers and in each layer (the panels show both). Reproduced when none is significant at p <
    0.05 and not reproduced when one is.
- id: figs6-3e-fragmented-as-curved
  statement: Fragmented AS are more curved than macular AS, over all layers and in each layer.
  source: Results, SAS curvature, paragraph 5; Figure 6-figure supplement 3e; Supplementary file 1N
  quote: fragmented AS were found to be more curved than macular AS (ANOVA, p=0.04) ... a difference that was
    maintained through all layers (ANOVA, p<0.001
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: all layers
    test: one-way ANOVA, Tukey post hoc
    p: 0.04
    n: 5 subjects
  - about: each layer
    test: one-way ANOVA, Tukey post hoc
    p: 0.001
    p_relation: "<"
    n: 5 subjects
  criterion: Subject means of curvature per shape; one-way ANOVA across the four shapes with Tukey tests (U).
    Reproduced when fragmented AS are more curved than macular AS at p < 0.05 over all layers and in every
    layer; partially reproduced when over all layers and in at least three layers, or in every layer only.
- id: figs6-3f-fragmented-ss-curved-slm
  statement: In SLM, fragmented SS are more curved than macular, horseshoe-shaped and perforated SS.
  source: Results, SAS curvature, paragraph 5; Figure 6-figure supplement 3f; Supplementary file 1N
  quote: fragmented SS were observed to be more curved than the rest of the synaptic shape types in SLM
    (ANOVA, p=0.0480 for macular SS-fragmented SS; p=0.0050 for HS SS-fragmented SS; and p=0.0009 for
    perforated SS-fragmented SS
  datasets: [ebrains-nrfb-7n5]
  statistics:
  - about: macular against fragmented SS, SLM
    test: one-way ANOVA, Tukey post hoc
    p: 0.048
  - about: horseshoe-shaped against fragmented SS, SLM
    test: one-way ANOVA, Tukey post hoc
    p: 0.005
  - about: perforated against fragmented SS, SLM
    test: one-way ANOVA, Tukey post hoc
    p: 0.0009
  criterion: As figs6-3e-fragmented-as-curved, for SS in SLM. Only three subjects have fragmented SS there
    (8 synapses, Supplementary file 1AD), so that group has at most three values. Reproduced when all
    three comparisons hold at p < 0.05; partially reproduced when one or two do.
- id: figs6-3e-curvature-shape-by-layer
  statement: Horseshoe-shaped AS are flatter in SLM than in dSP and sSP, and perforated AS are flatter in SO
    than in sSP and SR.
  source: Results, SAS curvature, paragraph 5; Figure 6-figure supplement 3e; Supplementary file 1N
  quote: SLM presented flatter horseshoe-shaped AS than both dSP (ANOVA, p=0.0035) and sSP (p=0.0005), while
    SO exhibited flatter perforated AS than sSP
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: horseshoe-shaped AS, SLM against dSP
    test: one-way ANOVA, Tukey post hoc
    p: 0.0035
  - about: horseshoe-shaped AS, SLM against sSP
    test: one-way ANOVA, Tukey post hoc
    p: 0.0005
  - about: perforated AS, SO against sSP
    test: one-way ANOVA, Tukey post hoc
    p: 1.246e-05
  - about: perforated AS, SO against SR
    test: one-way ANOVA, Tukey post hoc
    p: 5.538e-05
  criterion: For each of the two shapes, a one-way ANOVA across the five layers with Tukey tests on subject
    means of curvature (U). Reproduced when all four differences hold at p < 0.05; partially reproduced
    when two or three do. The paper does not say whether this test took subjects or synapses as the unit;
    the Methods' rule for ANOVA is followed, and the test over single synapses is shown as a variant.
- id: sas-area-tracks-junction-size
  statement: SAS area is highly correlated with the surface (R2 = 0.96 for AS, 0.97 for SS) and the volume
    (R2 = 0.91 for AS, 0.90 for SS) of the segmented synaptic junctions.
  source: Materials and methods, Morphological and spatial measurements, paragraph 1
  quote: the SAS area is highly correlated to the surface (R 2 = 0.96 for AS; R 2 = 0.97 for SS) and the
    volume (R 2 = 0.91 for AS; R 2 = 0.90 for SS) of the 3D segmented synaptic junctions
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  expected:
  - quantity: R2 of SAS area and junction surface, AS
    value: 0.96
    tolerance: 0.096
  - quantity: R2 of SAS area and junction surface, SS
    value: 0.97
    tolerance: 0.097
  - quantity: R2 of SAS area and junction volume, AS
    value: 0.91
    tolerance: 0.091
  - quantity: R2 of SAS area and junction volume, SS
    value: 0.90
    tolerance: 0.09
  criterion: Over single synapses, under the two readings of the fit named in area-perimeter-correlated.
    Reproduced when all four values are within tolerance under one reading.
- id: sup1o-lm-differences-between-cases
  statement: Cases differ in the volume fractions of cortical elements. AB1 has more blood vessels in SO and
    more glia in SLM than most other cases, and AB2 more neuronal bodies in SR.
  source: Results, Interindividual variability, paragraph 1; Supplementary file 1O
  quote: case AB1 presented a larger volume fraction of blood vessels in SO than the rest of the cases (ANOVA,
    p<0.05; Supplementary file 1O ), except for case AB2. In case AB2, the volume fraction occupied by
    neuronal bodies in SR was higher than in the rest of the subjects, except for AB3 (ANOVA, p<0.01 ...
    the volume occupied by glia in the SLM of case AB1 was higher than in the rest of the cases, except for
    AB3
  statistics:
  - about: blood vessels in SO, AB1 against AB3, AB4 and M17
    test: one-way ANOVA, Tukey post hoc
    p: 0.05
    p_relation: "<"
  - about: neuronal bodies in SR, AB2 against AB1, AB4 and M17
    test: one-way ANOVA, Tukey post hoc
    p: 0.01
    p_relation: "<"
  - about: glia in SLM, AB1 against AB2, AB4 and M17
    test: one-way ANOVA, Tukey post hoc
    p: 0.05
    p_relation: "<"
  criterion: Light microscopy data, in neither dataset's description. One-way ANOVA across the 5 cases with
    Tukey tests on the three semithin sections per case (Methods, Volume fraction estimation of cortical
    elements). Reproduced when all nine differences hold at p < 0.05.
- id: density-differences-between-cases
  statement: Synaptic density differs between cases. AB2 and AB3 have higher densities in SR than the other
    cases, and AB2 a higher density in SO than all others.
  source: Results, Interindividual variability, paragraph 1; Supplementary files 1P and 1S
  quote: compared to the rest of the cases, AB2 and AB3 presented higher synaptic densities in SR (ANOVA,
    p<0.05; Supplementary file 1S ). Also, compared to the rest of the subjects, AB2 exhibited a higher
    synaptic density in SO (ANOVA, p<0.01
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: SR, AB2 and AB3 against AB1, AB4 and M17
    test: one-way ANOVA, Tukey post hoc
    p: 0.05
    p_relation: "<"
  - about: SO, AB2 against the other cases
    test: one-way ANOVA, Tukey post hoc
    p: 0.01
    p_relation: "<"
  criterion: One-way ANOVA across the 5 cases with Tukey tests, on the densities of the three stacks per case
    (Supplementary files 1P and 1S give mean and SD per case, which the three stacks supply). Densities as
    in density-overall; reading (b) there gives one volume per case, so each stack takes a third of it.
    Reproduced when all ten differences hold at p < 0.05; partially reproduced when all those of one
    layer do.
- id: sup1t-m17-more-ss-in-slm
  statement: In SLM the proportion of SS is higher in M17 (15.60%) than in AB1, AB2 and AB3.
  source: Results, Interindividual variability, paragraph 1; Supplementary file 1T
  quote: the proportion of SS was higher in SLM in M17 than in AB1, AB2 and AB3
  datasets: [ebrains-nrfb-7n5]
  statistics:
  - about: M17 against AB1, AB2 and AB3
    test: chi-squared
    p: 0.001
    p_relation: "<"
  expected:
  - quantity: Percentage of SS in SLM, M17
    value: 15.60
    tolerance: 1.56
    unit: '%'
  criterion: 2x2 chi-squared tests of AS and SS counts in the counting frame between cases (X). Reproduced
    when M17 is higher at p < 0.001 in all three and the value is within tolerance; partially reproduced
    when in one or two, or when only the value is out of tolerance.
- id: sup1y-slm-targets-between-cases
  statement: In SLM the cases differ in postsynaptic targets. AB1 has the highest proportion of axospinous AS
    (76.95%) and the lowest of axodendritic AS and SS, and AB3 has more axospinous AS than AB2 and M17.
  source: Results, Interindividual variability, paragraph 2; Supplementary file 1Y
  quote: case AB1 exhibited the highest proportion of axospinous AS and the lowest percentage of both
    axodendritic AS and SS (χ 2 , p<0.0001; Supplementary file 1Y ). Additionally, a larger proportion of
    axospinous AS was also observed in subject AB3 when compared to cases AB2 and M17
  datasets: [ebrains-nrfb-7n5]
  statistics:
  - about: target types across cases, SLM
    test: chi-squared
    p: 1.0e-17
  - about: AB1 against the other cases
    test: chi-squared
    p: 0.0001
    p_relation: "<"
  - about: axospinous AS, AB3 against AB2 and M17
    test: chi-squared
    p: 0.0001
    p_relation: "<"
  criterion: Chi-squared test of case by target type in SLM, then pairwise 2x2 tests of one type against all
    others (X). Reproduced when the overall test is significant at p < 0.001, AB1 has the highest
    axospinous AS share and the lowest axodendritic AS and SS shares, with p < 0.001 for axospinous AS
    against each other case, and AB3 exceeds AB2 and M17 in axospinous AS at p < 0.001. Partially
    reproduced when the part on AB1 holds. The table prints p = 0.0003 for AB3 against AB2, and no
    difference in axodendritic SS between AB1 and AB3, so the shares of axodendritic synapses are judged
    by rank and their tests reported.
- id: ab4-perforated-as
  statement: Macular synapses are the most abundant type in all cases and layers, but perforated AS are more
    abundant in AB4 than in the other cases in all layers, except AB1 in sSP.
  source: Results, Interindividual variability, paragraph 3; Supplementary files 1Z to 1AD
  quote: Macular synaptic junctions were clearly the most abundant type in all cases and layers. However,
    perforated AS were especially abundant in subject AB4 compared to the rest of the cases in all layers
  datasets: [ebrains-6hre-f2y, ebrains-nrfb-7n5]
  statistics:
  - about: AB4 against the other cases
    test: chi-squared
    p: 0.001
    p_relation: "<"
  criterion: Per layer, 2x2 chi-squared tests of AB4 against each other case (X). The readings are (a)
    perforated against all other AS, as the text has it; (b) non-macular against macular AS, the table the
    supplement says was tested. Reproduced when, under one reading, macular synapses are the largest group
    in every case and layer and AB4 is higher at p < 0.001 in all comparisons but AB1 in sSP. Partially
    reproduced when AB4 has the highest share of perforated AS in every layer and at least half of the
    tests are significant. The printed counts of SLM give p = 0.001 against AB1 and 0.006 against AB2
    under (a), above the stated level.
- id: sup1r-ab4-larger-as-in-ssp
  statement: In sSP the AS of AB4 (120,383 square nm) are larger than those of the other cases, apart from
    M17.
  source: Results, Interindividual variability, paragraph 3; Supplementary file 1R
  quote: in case AB4, the AS in sSP were larger than in the rest of the individuals (ANOVA, p<0.0001;
    Supplementary file 1R ), apart from in the case of M17
  datasets: [ebrains-6hre-f2y]
  statistics:
  - about: SAS area of AS in sSP, AB4 against AB1, AB2 and AB3
    test: one-way ANOVA, Tukey post hoc
    p: 0.0001
    p_relation: "<"
  criterion: One-way ANOVA across the 5 cases with Tukey tests on SAS area of AS in sSP. The unit is not
    stated for tests between cases. The readings are (a) the means of the three stacks per case, as for
    density; (b) single synapses. Reproduced when AB4 is larger than AB1, AB2 and AB3 at p < 0.05 and not
    significantly different from M17, under one reading. Supplementary file 1R prints p = 0.0002, 0.0009
    and 0.002 for the three pairs, weaker than the text. Needs AB4 and M17, which the description of
    6HRE-F2Y does not list.
E
python tools/claims_check.py claims/montero-crespo-2020.yaml paper/10.7554-elife.57013.txt
grep -n -i '\brather\b\|—' claims/montero-crespo-2020.yaml
python - <<'E'
import yaml
c=yaml.safe_load(open('claims/montero-crespo-2020.yaml'))['claims']
ids={x['id'] for x in c}
print(len(c),*(sum(k in x for x in c) for k in('quote','statistics','criterion','expected','datasets')))
print([x['id'] for x in c if 'datasets' not in x],[x['id'] for x in c if 'quote' not in x],[d for x in c for d in x.get('depends_on',[]) if d not in ids])
E
git status --short
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
python - <<'E'
p='claims/montero-crespo-2020.yaml'; s=open(p).read()
for a,b in [("# Claims for Montero-Crespo, Dominguez-Alvaro, Rondon-Carrillo, Alonso-Nanclares, DeFelipe and\n# Blazquez-Llorca (2020), \"Three","# Claims for Montero-Crespo et al. (2020), \"Three"),
 ("so each stack takes a third of it.","so each stack takes a third of it, a\n    choice made here."),
 ("give p = 0.001 against AB1 and 0.006 against AB2","give p = 0.0013 against AB1 and 0.006 against AB2")]:
    assert s.count(a)==1,a; s=s.replace(a,b)
open(p,'w').write(s)
E
python tools/claims_check.py claims/montero-crespo-2020.yaml paper/10.7554-elife.57013.txt; sed -n 1,8p claims/montero-crespo-2020.yaml
```

Result: not kept, because it reads the paper's text.

**Agent**

I wrote `claims/montero-crespo-2020.yaml`, and the quote checker reports 0 problems. Nothing was committed.

## Text read
- **Paper:** the PubMed Central open access text (PMC7375818), including Methods, legends, Table 1 and Appendix 1.
- **Supplement:** all 50 pages of Supplementary file 1. I did not open the figures, because the supplied files contain only their legends.
- **Code:** the paper links no analysis code, only names of software.
- **Datasets:** I used titles and descriptions. The registry listing that holds them also printed some file names and sizes; I opened no data file.

## Claims

| | Count |
|---|---|
| Claims | 59 (58 findings, 1 added link check on per-case counts) |
| With quotes | 58 |
| With statistics | 38 |
| With criteria | 58 (the other is settled by its expected values) |
| With expected values | 26 |

I set tolerances at 10% rather than the paper's SD or sem, which describe spread between subjects or synapses. The file states this and the few exceptions.

## Details the paper leaves open
- **Density:** the fixation artifact factor per stack is not given. Readings: the volumes held with the data, or the per-case volumes in the supplement.
- **Intersynaptic distance:** all synapses, counting-frame synapses with neighbours from the whole stack, or counting-frame synapses only.
- **Density and distance correlation:** one point per stack, per subject and layer, or per layer.
- **Area and perimeter correlation, and SAS (synaptic apposition surface) area against junction size:** a linear or a log-log fit.
- **Size distribution fits:** maximum likelihood, or least squares to the histogram.
- **Spiny against aspiny shafts, shaft associations and shaft shares:** the table tested or the denominator is not stated; two readings each.
- **Complex-shaped AS mean area:** the mean of the three shape means, or all complex synapses pooled.
- **AB4 comparisons:** perforated or non-macular synapses for shape; stack means or single synapses for size.
- **F, G and K functions:** edge correction, distance range and envelope type are not stated, so spatstat defaults are used.
- **Chi-squared tests:** Yates' and multiple-comparison corrections are not stated. The uncorrected test is used, with Yates' version shown.

## Missing or inconsistent
- **Light microscopy:** four claims rest on neither dataset by description, and the paper names no archive, so they have no `datasets:` field.
- **Cases:** by description, sSP and SR data for AB4 and M17 are in neither dataset (12 of the 75 stacks).
- **Variables:** 6HRE-F2Y's description does not mention postsynaptic targets, and neither description mentions synaptic shape.
- **Printed results:** some chi-squared results do not reach the stated significance on the paper's own counts. Examples are horseshoe-shaped synapses in sSP and SLM, axospinous SS in dSP against sSP, and AB4 perforated AS in SLM. The criteria say so.
- **Table errors:** several supplementary table inconsistencies are listed in the file's opening comment.

## End of run

22 turns, 7 minutes, $2.59 at API prices, result: success.
