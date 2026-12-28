# alasfour-2024 · verifier-1 · run 47988520610

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; wc -c *
```

```
Exit code 1
total 268
drwxr-xr-x 6 runner runner    4096 Dec  8 05:04 .
drwxr-xr-x 8 runner runner    4096 Dec  8 05:04 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 04:41 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 04:41 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec  8 05:04 .claude
-rw-r--r-- 1 runner runner       0 Dec  8 05:04 .env
-rw-r--r-- 1 runner runner       0 Dec  8 05:04 .env.development
-rw-r--r-- 1 runner runner       0 Dec  8 05:04 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec  8 05:04 .env.local
-rw-r--r-- 1 runner runner       0 Dec  8 05:04 .env.production
-rw-r--r-- 1 runner runner       0 Dec  8 05:04 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec  8 05:04 .env.test
-rw-r--r-- 1 runner runner       0 Dec  8 05:04 .env.test.local
drwx------ 2 runner runner    4096 Dec  8 05:04 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 04:41 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 04:41 .github
-rw-r--r-- 1 runner runner       0 Dec  8 05:04 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 04:41 .idea
[... 36 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "alasfour-2024.yaml"
}
```

```
1	# Claims for Alasfour & Gilja (2024), Front. Hum. Neurosci. 18:1388267, "Consistent
2	# spectro-spatial features of human ECoG successfully decode naturalistic behavioral states",
3	# on dandiset 000055 (AJILE12).
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
5	# 2026-11-10, protocol pilot-14 as stated in docs/protocol.md.
6	#
7	# Text read. The version of record from PubMed Central (PMC11169785), in
8	# paper/10.3389-fnhum.2024.1388267.txt: abstract, Introduction, Methods, Results, figure legends
9	# (Figures 1 to 7), Table 1, Discussion and Data availability statement. The paper has no
10	# supplement (PMC lists none, and the text cites none). No PDF was supplied, so the figures
11	# could not be read; every claim rests on the text and the legends. Values shown only in the
12	# figures (per-feature accuracies, confidence intervals, the finite chance level, the
13	# per-participant matrices and curves) are not known here.
14	#
15	# Code read. None. The paper links no analysis code and names no software or toolbox.
16	#
17	# Data the paper used. Five of the twelve AJILE12 participants (Peterson et al., 2022), 2 male
18	# and 3 female, numbered 1, 2, 4, 5 and 8 in Table 1, chosen as those with at least 1 h of the
19	# behaviours of interest, in epilepsy monitoring with ECoG placed for clinical needs.
20	# Post-surgical days 3 to 7 only. ECoG at 1 kHz, preprocessed as in AJILE12 (median removed,
[... 712 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_alasfour_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f'=== CELL {i} [{c[\"cell_type\"]}] ===')
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--'); print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--'); print(''.join(d['text/plain'])[:5000])
            if 'image/png' in d: print('[image]')
        elif o.get('output_type')=='error': print('--ERR--', o['ename'], o['evalue'])
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1962 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 700
}
```

```
1	=== CELL 0 [markdown] ===
2	# Alasfour and Gilja (2024) on AJILE12 (DANDI:000055)
3	
4	Paper: A. Alasfour and V. Gilja, "Consistent spectro-spatial features of human ECoG successfully
5	decode naturalistic behavioral states", Front. Hum. Neurosci. 18:1388267 (2024),
6	doi:10.3389/fnhum.2024.1388267. The claims file (`claims/alasfour-2024.yaml`) was written from the
7	version of record (PMC11169785); the paper has no supplement and links no code.
8	
9	Dataset: DANDI:000055 (AJILE12), version 0.220127.0436, streamed from the archive. The paper
10	cites no version; this is the only published version (the draft has the same 55 assets and size),
11	so it is pinned.
12	
13	Outside input: the electrode-to-ROI projection matrices of Peterson et al. (2021a), Figshare item
14	doi:10.6084/m9.figshare.12114408.v1, which the claims file names for every claim on regions
15	(`data: with_inputs`).
16	
17	| Claim | Tested here |
18	|---|---|
19	| roi-projection-link (link claim added by the author) | tested |
20	| cohort-selection | tested |
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 700,
 "limit": 700
}
```

```
700	7    (a-ii, c, i, b, b)         (postcentral, low_gamma)     0.574  0.496          False       False
701	8   (a-ii, a, ii, a, a)   (inferior temporal, low_gamma)     0.698  0.695          False        True
702	9   (a-ii, a, ii, a, b)  (inferior temporal, high_gamma)     0.705  0.705           True        True
703	10  (a-ii, a, ii, b, a)   (inferior parietal, low_gamma)     0.588  0.568          False       False
704	11  (a-ii, a, ii, b, b)   (inferior parietal, low_gamma)     0.598  0.544          False       False
705	12   (a-ii, a, i, a, a)   (inferior temporal, low_gamma)     0.698  0.695          False        True
706	13   (a-ii, a, i, a, b)  (inferior temporal, high_gamma)     0.705  0.705           True        True
707	14   (a-ii, a, i, b, a)         (precentral, high_gamma)     0.572  0.568          False       False
708	15   (a-ii, a, i, b, b)         (precentral, high_gamma)     0.579  0.544          False       False
709	16  (a-ii, b, ii, a, a)  (inferior temporal, high_gamma)     0.695  0.695           True        True
710	17  (a-ii, b, ii, a, b)  (inferior temporal, high_gamma)     0.708  0.708           True        True
711	18  (a-ii, b, ii, b, a)   (inferior parietal, low_gamma)     0.593  0.571          False       False
712	19  (a-ii, b, ii, b, b)   (inferior parietal, low_gamma)     0.602  0.556          False       False
713	20   (a-ii, b, i, a, a)  (inferior temporal, high_gamma)     0.695  0.695           True        True
714	21   (a-ii, b, i, a, b)  (inferior temporal, high_gamma)     0.708  0.708           True        True
715	22   (a-ii, b, i, b, a)   (inferior parietal, low_gamma)     0.593  0.571          False       False
716	23   (a-ii, b, i, b, b)   (inferior parietal, low_gamma)     0.602  0.556          False       False
717	24  (b-ii, c, ii, a, a)    (middle temporal, high_gamma)     0.631  0.617          False       False
718	25  (b-ii, c, ii, a, b)    (middle temporal, high_gamma)     0.626  0.618          False       False
719	2
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1399,
 "limit": 600
}
```

```
1399	=== CELL 54 [code] ===
1400	SIGNS = {"theta": -1, "alpha": -1, "low_gamma": 1, "high_gamma": 1}
1401	
1402	
1403	def prepost(G):
1404	    top = G.loc[G.meandiff.abs().idxmax()]
1405	    n = 0
1406	    for r in ["Precentral", "Postcentral"]:
1407	        for b, s in SIGNS.items():
1408	            row = G[(G.roi == r) & (G.band == b)]
1409	            n += int(len(row) and row.consistent.iloc[0] and np.sign(row.meandiff.iloc[0]) == s)
1410	    return top.roi in ("Precentral", "Postcentral"), n, (SHORT[top.roi], top.band, round(top.meandiff, 3))
1411	
1412	
1413	print("main:", prepost(GM))
1414	ok = readings_meeting(lambda G, F: prepost(G)[0] and prepost(G)[1] == 8)
1415	show_readings(ok)
1416	ns = pd.Series([prepost(GROUP[k])[1] for k in GROUP])
1417	print("of the 8 features consistent with the expected sign, over readings:", ns.value_counts().sort_index().to_dict())
1418	print("largest |difference| in pre- or postcentral in %d of %d readings" % (sum(prepost(GROUP[k])[0] for k in GROUP), len(GROUP)))
[... 545 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "ajile.py"
}
```

```
1	"""Loading and measures for AJILE12 (DANDI:000055) as used by Alasfour and Gilja (2024).
2	
3	Where each parameter comes from:
4	
5	- ``VERSION``: the only published version of the dandiset (the paper cites none).
6	- ``PARTICIPANTS``: Table 1 of the paper (participants 1, 2, 4, 5, 8); the dandiset's
7	  ``sub-01`` and so on are AJILE12's participant numbers (Peterson et al., 2022).
8	- ``BANDS``: the claims file, M2 (Methods 2.1; beta is 8 to 32 Hz as printed).
9	- Butterworth order 4, zero phase: the claims file, O3, a standard choice. Zero-phase
10	  filtering (filtfilt) has the frequency response ``|H(f)|**2``; it is applied here in the
11	  frequency domain together with the Hilbert transform, which gives the same envelope as
12	  ``sosfiltfilt`` followed by ``scipy.signal.hilbert`` up to edge effects. 5 s of signal on
13	  each side of a block is filtered with it and then dropped (``PAD_S``), a standard choice.
14	- ``BIN_S``: 10-s bins, the claims file, M2.
15	- Artifact rule constants (``ART_SD``, ``ART_FRAC``, ``ART_DUR_S``): the claims file, M3 and
16	  O4 (Methods 2.1). The SD of a channel is the ``standard_deviation`` column of the day's
17	  electrodes table (reading O4 (ii)) or the pooled SD over the participant's days (O4 (i)).
18	- Labels: the epochs table's ``labels``; only blocks labelled with exactly one of ``Talk``,
19	  ``TV`` or ``Computer/phone`` are classes (an assumption: a block with two labels cannot be
20	  given to one class; the paper does not say).
[... 784 more lines not kept]
```

**Agent**

Notebook, helper and claims read. Next: synthetic tests of the helper functions and a check of the archive metadata (sex/age).

**Agent calls Bash**

```bash
cd  python3 - <<'EOF' 2>&1 | grep -v Warning
import numpy as np, pandas as pd
import ajile as A
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from statsmodels.stats.multitest import multipletests
rng=np.random.default_rng(0)
# bh
for _ in range(200):
    p=rng.uniform(0,0.05,40)**rng.uniform(0.5,3)
    assert (A.bh_fdr(p,0.01)==multipletests(p,0.01,'fdr_bh')[0]).all()
print("bh ok")
print("chance n=100,c=2,a=.05:",A.finite_chance(100,2,0.05), " n=1000:",A.finite_chance(1000,2,0.05))
# lda2 vs sklearn
X=rng.normal(size=(200,6)); y=np.r_[np.zeros(100,bool),np.ones(100,bool)]; X[y]+=0.3
Xt=rng.normal(size=(300,6))
p,_,_=A.lda2(X,y,Xt)
s=LinearDiscriminantAnalysis().fit(X,y).predict(Xt)
print("lda2 agree sklearn:",(p==s).mean())
# folds
f,plan=A.folds_and_buffers(70,"a"); print([ (t,i) for t,i in plan][:2], plan[-1])
f,plan=A.folds_and_buffers(70,"b"); print(plan[0],plan[-1])
# runs
m=np.zeros((20,2),bool); m[2:5,0]=True; m[8:10,0]=True; m[:,1]=False
print(A._runs(m))
# roi_assignment 'a' with all-zero row
W=pd.DataFrame(np.zeros((2,len(A.ROIS)+1)),columns=[r+"_L" for r in A.ROIS]+["Frontal_Sup_L"]); W.iloc[1,7]=1; W.iloc[0,8]=1
dens=pd.Series(np.ones(9)*5,index=W.columns)
print("assign a, electrode 0 has weight only outside the eight:",A.roi_assignment(dens,W,np.zeros((2,3)),None,"a"))
print("assign c:",A.roi_assignment(dens,W,np.zeros((2,3)),None,"c"))
EOF
```

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls /usr/bin/python3* /usr/local/bin/python* 2>/dev/null; which -a python python3 uv pip 2>/dev/null; ls ~/.venv* ~/venv* /opt 2>/dev/null | head
```

```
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
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/usr/bin/pip
/bin/pip
/opt:
actionarchivecache
az
containerd
google
[... 5 more lines not kept]
```

**Agent calls Bash**

```bash
cd  P=/opt/hostedtoolcache/Python/3.13.18/x64/bin/python; $P -c "import numpy,scipy,pandas,sklearn,statsmodels,h5py,remfile;print('ok')" 2>&1 | tail -1
```

```
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR && /opt/hostedtoolcache/Python/3.13.18/x64/bin/uv venv -q v && . v/bin/activate && uv pip install -q numpy scipy pandas scikit-learn statsmodels requests h5py remfile 2>&1 | tail -2; python -c "import numpy;print(numpy.__version__)"
```

```
2.5.5
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'EOF' 2>&1 | grep -v Warning
import numpy as np, pandas as pd
import ajile as A
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from statsmodels.stats.multitest import multipletests
rng=np.random.default_rng(0)
for _ in range(200):
    p=rng.uniform(0,0.05,40)**rng.uniform(0.5,3)
    assert (A.bh_fdr(p,0.01)==multipletests(p,0.01,'fdr_bh')[0]).all()
print("bh ok")
print("chance n=100,c=2,a=.05:",A.finite_chance(100,2,0.05), " n=1000:",A.finite_chance(1000,2,0.05))
X=rng.normal(size=(200,6)); y=np.r_[np.zeros(100,bool),np.ones(100,bool)]; X[y]+=0.3
Xt=rng.normal(size=(300,6))
p,_,_=A.lda2(X,y,Xt)
s=LinearDiscriminantAnalysis().fit(X,y).predict(Xt)
print("lda2 agree sklearn:",(p==s).mean())
f,plan=A.folds_and_buffers(70,"a"); print(plan[0], plan[3], plan[-1])
f,plan=A.folds_and_buffers(70,"b"); print(plan[0],plan[3],plan[-1])
m=np.zeros((20,2),bool); m[2:5,0]=True; m[8:10,0]=True
print(A._runs(m))
W=pd.DataFrame(np.zeros((2,len(A.ROIS)+1)),columns=[r+"_L" for r in A.ROIS]+["Frontal_Sup_L"]); W.iloc[1,7]=1; W.iloc[0,8]=1
dens=pd.Series(np.ones(9)*5,index=W.columns)
print("assign a (electrode 0 weight only outside eight):",A.roi_assignment(dens,W,np.zeros((2,3)),None,"a"))
print("assign c:",A.roi_assignment(dens,W,np.zeros((2,3)),None,"c"))
# envelope amplitude check: sine of amplitude 10 at 100 Hz
t=np.arange(0,60,1/500); x=(10*np.sin(2*np.pi*95*t))[:,None]
env=A.band_envelopes(x)[4][1]; print("HG envelope of 10-amp sine, middle:",env[len(env)//2,0].round(3))
# artifact_drop: 10% rule
blk={"exceed_total":np.array([[1001]*10+[0]*90]),"exceed_longest":np.array([[0]*100])}
print("drop 10/100 a:",A.artifact_drop(blk,np.ones(100,bool),("a",0)), "b:",A.artifact_drop(blk,np.ones(100,bool),("b",0)))
EOF
```

```
bh ok
chance n=100,c=2,a=.05: 0.58  n=1000: 0.526
lda2 agree sklearn: 1.0
([2, 3, 4, 5, 6], 0) ([0, 1, 5, 6], 3) ([0, 1, 2, 3, 4], 6)
([2, 3, 4, 5, 6], 0) ([0, 1, 2, 5, 6], 3) ([0, 1, 2, 3, 4], 6)
(array([5, 0]), array([3, 0]))
assign a (electrode 0 weight only outside eight): [0 7]
assign c: [-1  7]
HG envelope of 10-amp sine, middle: 9.999
drop 10/100 a: True b: False
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'EOF' 2>&1 | grep -v Warning
import requests, json
r=requests.get("https://api.dandiarchive.org/api/dandisets/000055/versions/0.220127.0436/assets/?page_size=200",timeout=60).json()
seen={}
for a in r["results"]:
    s=a["path"].split("/")[0]
    if s in seen: continue
    m=requests.get(f"https://api.dandiarchive.org/api/dandisets/000055/versions/0.220127.0436/assets/{a['asset_id']}/",timeout=60).json()
    seen[s]=[(w.get("sex"),w.get("age"),w.get("species",{}).get("name")) for w in m.get("wasAttributedTo",[])]
print(r["count"]); print(seen)
v=requests.get("https://api.dandiarchive.org/api/dandisets/000055/versions/0.220127.0436/info/",timeout=60).json()
print(json.dumps(v["metadata"].get("assetsSummary"),indent=0)[:800])
EOF
```

```
55
{'sub-01': [(None, None, 'Human')], 'sub-03': [(None, None, 'Human')], 'sub-02': [(None, None, 'Human')], 'sub-04': [(None, None, 'Human')], 'sub-06': [(None, None, 'Human')], 'sub-05': [(None, None, 'Human')], 'sub-12': [(None, None, 'Human')], 'sub-07': [(None, None, 'Human')], 'sub-08': [(None, None, 'Human')], 'sub-09': [(None, None, 'Human')], 'sub-10': [(None, None, 'Human')], 'sub-11': [(None, None, 'Human')]}
{
"species": [
{
"name": "Human",
"schemaKey": "SpeciesType",
"identifier": "http://purl.obolibrary.org/obo/NCBITaxon_9606"
}
],
"approach": [
{
"name": "behavioral approach",
"schemaKey": "ApproachType"
},
{
"name": "electrophysiological approach",
"schemaKey": "ApproachType"
}
],
[... 25 more lines not kept]
```

**Agent**

DANDI confirms no sex or age for any subject. Now checking the Figshare matrices for electrodes with zero weight in all eight ROIs.

**Agent calls Bash**

```bash
cd  timeout 300 $TMPDIR/v/bin/python - <<'EOF' 2>&1 | grep -v Warning
import numpy as np, ajile as A
files=A.figshare_files()[0]
CEN=A.load_centroids(files); print(CEN.shape, list(CEN.columns)[:5])
for p in A.PARTICIPANTS:
    dens,W=A.load_projection(p,files)
    w8=W[[r+"_L" for r in A.ROIS]].values.astype(float)
    a=A.roi_assignment(dens,W,np.zeros((len(W),3)),CEN,"a"); c=A.roi_assignment(dens,W,np.zeros((len(W),3)),CEN,"c")
    print(p, W.shape, "rows with all-zero weight in the eight:", int((w8.max(1)<=0).sum()), "| assigned precentral under a:", int((a==0).sum()), "of which zero-weight:", int(((a==0)&(w8.max(1)<=0)).sum()), "| c none:", int((c<0).sum()), "| rowsum range", W.values.astype(float).sum(1).min().round(3), W.values.astype(float).sum(1).max().round(3))
EOF
```

```
(116, 3) ['x', 'y', 'z']
01 (98, 116) rows with all-zero weight in the eight: 4 | assigned precentral under a: 12 of which zero-weight: 4 | c none: 42 | rowsum range 0.0 21.122
02 (86, 116) rows with all-zero weight in the eight: 0 | assigned precentral under a: 1 of which zero-weight: 0 | c none: 33 | rowsum range 0.062 38.846
04 (84, 116) rows with all-zero weight in the eight: 0 | assigned precentral under a: 15 of which zero-weight: 0 | c none: 26 | rowsum range 0.108 26.374
05 (106, 116) rows with all-zero weight in the eight: 0 | assigned precentral under a: 7 of which zero-weight: 0 | c none: 42 | rowsum range 0.058 29.147
08 (92, 116) rows with all-zero weight in the eight: 0 | assigned precentral under a: 9 of which zero-weight: 0 | c none: 38 | rowsum range 0.092 23.254
```

**Agent calls Bash**

```bash
cd  timeout 300 $TMPDIR/v/bin/python - <<'EOF' 2>&1 | grep -v Warning
import numpy as np, ajile as A
files=A.figshare_files()[0]
dens,W=A.load_projection("01",files)
v=W.values.astype(float)
print("zero rows idx:", np.where(v.sum(1)==0)[0], "| zero in eight:", np.where(W[[r+'_L' for r in A.ROIS]].values.astype(float).max(1)<=0)[0])
EOF
```

```
zero rows idx: [94 95 96 97] | zero in eight: [94 95 96 97]
```

**Agent calls Grep**

```json
{
 "pattern": "chance|good electrodes|standard deviation|density|buffer|z-score|normaliz|Table 1|post-surgical|day",
 "path": "paper/10.3389-fnhum.2024.1388267.txt",
 "output_mode": "content",
 "-i": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  tr '\n' ' ' < paper/*.txt | grep -oiE ".{250}(chance|good electrodes|standard deviation|electrode density|buffer|z-scor|post-surgical day).{250}" | head -30
```

Result: not kept, because it reads the paper's text.

**Agent**

**A. Outcomes** (31 claims in the claims file; the notebook tests all 31 and treats none as blocked)

| Claim | Outcome | Reason |
|---|---|---|
| roi-projection-link | partially_reproduced | Row counts match for 4 of 5 participants (01: 98 rows, 94 electrodes). ROI agreement is 0.51–0.64, which meets "at least half" but not 90% (cell 14). The log-weight vs distance correlation is 0.955. Participant 01's 4 extra rows are all zero (I checked), which supports matching rows by index. |
| cohort-selection | reproduced | Under O2 (a), single-label epochs, exactly 01, 02, 04, 05, 08 qualify (cell 16). Sex can't be checked: the archive has no sex or age for any subject (I queried the asset metadata). |
| table1-participants | not_reproduced | No reading matches all five electrode counts (best: minimum over days, 4 of 5; 05 has 100 against 104). At most 4 of 15 minute values are within 10% (cell 18). The partial rule needs the electrode counts to match, so the outcome is not partial. |
| fig2-highest-accuracy | reproduced | Under O5 (a) and (b), inferior temporal high gamma is the top feature at 0.695–0.73, within 62.1–75.9% (30 of 96 pipelines). Under the main reading (O5 c), middle temporal high gamma is top (0.628) (cell 20). |
| fig2-rois-three-bands | reproduced | Met in 14 of 384 readings, all with artifact rule a-i, including 8 with O5 (a) and 2 with (b). Not met under the main reading (cell 24). Fragile. |
| fig2-inferior-temporal-all-bands | reproduced | All 5 bands are significant in 134 of 384 readings, mostly with O5 (a) and (b). The main reading has 2 (cell 26). |
| fig2-beta-temporal-only | reproduced | Met in 29 of 384 readings, 9 of them with O5 (a). The main reading also has beta significant in supramarginal (cell 28). |
| fig2-single-band-rois | reproduced | Met in 4 of 384 readings, only O5 a-i with artifact rule b. No overlap with the a-i-only readings of fig2-rois-three-bands (cells 24, 30). |
| anova-roi-band-effects | reproduced | Main reading, type II on fold accuracies: ROI p = 1.7e-8, band p = 1e-5 (cell 32). |
| anova-no-interaction | reproduced | Interaction F = 0.78, p = 0.79, as the criterion specifies (type II, fold accuracies). p ≥ 0.05 in 77 of 96 fold-level readings and 96 of 96 participant-level readings (cell 34). |
| posthoc-band-averages | reproduced (provisional) | Met in 12 of 768 readings. The main reading fails because theta, not beta, is lowest (cell 36). The output doesn't say whether any of the 12 uses O5 (a) or (b) rather than the author's (c). |
| posthoc-roi-averages | reproduced (provisional) | Met in 64 of 384 readings. The main reading fails: inferior temporal differs from only 3 of the 7 other ROIs (cell 38). Same gap: no O5 breakdown. |
| fig3-three-class | partially_reproduced | All participants are above chance in 10 of 12 readings. Participant 2 is never above 70% in all bands: its lowest band is at most 0.569 (cell 40). |
| fig4-not-single-participant | reproduced | Under O13 (b), all five participants have 2 or more significant features in 192 readings. Under O13 (a) almost none are significant (cell 42). |
| fig4-missing-rois | partially_reproduced | 02 and 04 lack an ROI under every reading, but 08 (and usually 01) lacks inferior parietal too (cell 44). |
| fig4-participant2-high | partially_reproduced | Met in 0 of 96 readings; the partial condition holds in 44. Inferior temporal low and high gamma reach at most 0.800, never above 0.8 (cell 46). |
| fig5-gamma-higher-talking | reproduced | Met in 68 of 384 readings, 41 of them with O5 (a) or (b) (cell 50). |
| fig5-theta-alpha-lower-talking | reproduced | Met in 30 of 384 readings, all a-i, 22 with O5 (a) or (b) (cell 52). |
| fig5-pre-postcentral | reproduced | Met in 2 of 384 readings (a-i, O5 a-i, O6 a, O7 a). Fragile (cell 54). |
| fig5-parietal-temporal-no-gamma | partially_reproduced | Full criterion met in 0 readings. The gamma part plus theta/alpha in 2 of 3 ROIs holds in 22 readings (cell 56); no O5 breakdown. |
| fig5-middle-temporal-tv | partially_reproduced | Never 4 bands; 3 bands in 19 readings (cell 58); no O5 breakdown. |
| inferior-temporal-high-gamma-inconsistent | reproduced | Main reading: accuracy significant (p = 2.4e-5); mean difference 0.032, 95% CI −0.059 to 0.122, p = 0.48. The mean difference is significant in 0 of 384 readings (cell 60). |
| all-rois-but-inferior-parietal | reproduced | Met in 2 of 384 readings (a-i, O5 a-i, O7 b). Fragile (cell 62). |
| fig6-sign-consistency | reproduced (provisional) | 8–10 combinations in 49 of 192 readings; the main reading gives 7 (O14 a) and 2 (O14 b) (cell 64). No O5 breakdown. |
| fig6-examples | partially_reproduced | All six never share a sign; 4 or 5 do in 44 readings (cell 66). |
| fig7-non-additive | reproduced | Under additivity reading (b), at most 5 of 25 curves are additive in 36 of 48 readings, including O5 (a) and (b). Under reading (a), only 2 of 48 (cell 70). |
| fig7-participant4-low-gamma | partially_reproduced | Never the largest gain; among the top three in 5 of 96 (cell 72). |
| fig7-above-70 | partially_reproduced | All five participants exceed 70% in only 2 readings, which then fail the participant 4 part; 4 or more exceed it in 20. Never fully met (cell 74). |
| discussion-above-80 | partially_reproduced | At most 1 participant is above 80%, in 31 of 48 readings (cell 76). |
| fig7-exceeds-group | reproduced | Reading (a): 4 or more of 5 participants in 39 of 48; reading (b): more than 12 of 25 curves in 48 of 48 (cell 78). |
| fig7-best-band-varies | partially_reproduced | Never both; one of the two holds in 16 of 48 (cell 80). |

Chance level: the paper gives no number, but says beta at 56% is "barely above" chance. The notebook's chance from all of a participant's test samples, 0.520 at α = 0.05 and 0.528 at α = 0.01, fits that. The per-fold chance, 0.565 and 0.591, would put 56% below chance, so the per-fold readings look implausible (cell 22).

**B. Problems**

1. [affects a conclusion] **Analysed channels (cells 9–10).** Only electrodes good on every day are used. This cuts 04 to 58 and 08 to 68 electrodes, where Table 1 has 67 and 82. The rule is stated as an assumption, but Table 1 matches the minimum-over-days count for 4 of 5 participants, and no channel set of that size was run. This changes the ROI electrode sets, and the fragile decoding outcomes could move.
2. [affects a conclusion] **Main ROI reading is the author's own (cell 10, `roi_assignment` reading "c").** It is not one of the claims file's O5 readings. The grid also runs (a) and (b), so outcomes broken down by O5 still stand. For posthoc-band-averages, posthoc-roi-averages, fig6-sign-consistency and the partial outcomes of fig5-parietal-temporal-no-gamma, fig5-middle-temporal-tv and fig6-examples, the output doesn't show whether a qualifying reading is (a) or (b) rather than (c).
3. [affects a conclusion] **Reproductions rest on disjoint readings.** Several "reproduced" outcomes hold in 2–14 of 384 readings, and different claims need incompatible ones. fig2-rois-three-bands holds only under a-i; fig2-single-band-rois only under b-i/b-ii. fig5-pre-postcentral needs O7 (a); all-rois-but-inferior-parietal needs O7 (b). No single reading reproduces the Figure 2 or Figure 5 claims jointly, and the main reading reproduces few claims. The claims file's "under one reading" rule allows this, but these outcomes are weak.
4. [does not affect a conclusion] **`roi_assignment` reading "a".** It uses argmax over the eight ROIs with no nonzero-weight check, so an electrode with zero weight in all eight goes to precentral (I confirmed this on a synthetic input). The only all-zero rows in the Figshare matrices are participant 01's rows 94–97. These lie beyond the 94 electrodes and are truncated, so there is no effect here.
5. [does not affect a conclusion] **ANOVA type III (cell 32).** `anova_lm(typ=3)` is run with treatment coding, so the type III main effects are not valid. This only touches a variant.
6. [does not affect a conclusion] **Ranking leak in fig7 reading O15 (b) (cell 68).** ROIs are ranked by cross-validated accuracies that include the test folds. The claims file allows this, but it inflates the Figure 7 maxima. It is the only reading where any participant passes 80% (discussion-above-80), and that outcome stays partial either way.
7. [does not affect a conclusion] **O13 (a) chance (cell 42).** It tests only against the per-fold chance, not the per-participant one. fig4-not-single-participant is reproduced via O13 (b) anyway.
8. [does not affect a conclusion] **Checks that passed.** `bh_fdr` matches statsmodels BH on 200 random sets. `finite_chance` follows Combrisson and Jerbi's formula. `lda2` agrees 100% with scikit-learn LDA. Fold and buffer layouts match O7. `_runs` and `artifact_drop` behave as documented. A 10-amplitude sine gives a high-gamma envelope of 9.999. Units are consistent (the electrodes table's SD and the RMS ratio is about 0.8–1.05). The shuffled-label control drops accuracy to about 0.5.

**C. What I could not check**

- **Which ROI reading qualifies (problem 2).** A per-claim count of qualifying readings by O5 value, as cells 24–62 print for most claims, would settle it for cells 36, 38, 56, 58, 64 and 66.
- **Participant 04, day 3.** A classifier trained on the other days scores 0.460 on this day, below its chance of 0.551, against 0.71–0.82 on days 4–6 (cell 12). The 8.35 h epoch offset fits the ECoG ending at 24 h, but labels start 5.3 h after the ECoG does, so the alignment isn't confirmed. Per-day accuracy for the other participants, and day 3 of 04 run without that day's data or with a shifted offset, would show whether this is misalignment or early post-operative signal.
- **How Table 1's minutes and electrode counts were defined.** Pre-rejection minutes are well above Table 1 for 01, 02 and 04, and every artifact reading overshoots in the other direction for 01. The paper doesn't say. Per-day minutes, and the minutes for each blocklist label, would show whether some day or label subset reproduces Table 1.
- **Signal-level features.** I could not re-derive them without the data (as instructed). The envelope cross-check (cell 8) covers one channel and one block only.
- **Effect of the channel-set assumption (problem 1).** Not quantified. The main pipeline rerun with each participant's electrodes good on a given day, with bins dropped where a channel is NaN, would show it.

## End of run

18 turns, 5 minutes, $1.82 at API prices, result: success.
