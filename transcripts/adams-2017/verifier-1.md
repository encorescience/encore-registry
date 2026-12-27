# adams-2017 · verifier-1 · run 47023378211

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null
```

```
Exit code 2
total 212
drwxr-xr-x 6 runner runner    4096 Dec  3 03:16 .
drwxr-xr-x 8 runner runner    4096 Dec  3 03:16 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 02:53 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 02:53 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec  3 03:16 .claude
-rw-r--r-- 1 runner runner       0 Dec  3 03:16 .env
-rw-r--r-- 1 runner runner       0 Dec  3 03:16 .env.development
-rw-r--r-- 1 runner runner       0 Dec  3 03:16 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec  3 03:16 .env.local
-rw-r--r-- 1 runner runner       0 Dec  3 03:16 .env.production
-rw-r--r-- 1 runner runner       0 Dec  3 03:16 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec  3 03:16 .env.test
-rw-r--r-- 1 runner runner       0 Dec  3 03:16 .env.test.local
drwx------ 2 runner runner    4096 Dec  3 03:16 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 02:53 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 02:53 .github
-rw-r--r-- 1 runner runner       0 Dec  3 03:16 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  3 02:53 .idea
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "adams-2017.yaml"
}
```

```
1	# Claims for Adams (2017), PLoS ONE 12(11), e0188226, on PhysioNet tappy (Tappy Keystroke Data).
2	# Written by an agent (model claude-opus-5-5, Claude Code, runner GitHub Actions), 2026-12-03,
3	# protocol pilot-20 (docs/protocol.md, Reader).
4	#
5	# Text read: the version of record as served by Europe PMC (PMC5708704, open access JATS,
6	# flattened to paper/10.1371-journal.pone.0188226.txt), with Introduction, Materials and
7	# methods, Results and discussion, Conclusion, Tables 1 to 9 and the figure legends. The paper
8	# has no supplement. No PDF was available. The two display equations (Eq 1, the n-tuple
9	# sequence, and Eq 2, the weighted combination of probabilities) were lost in extraction; the
10	# sentences around Eq 2 say it is a weighted mean of the Hold and Latency probabilities with
11	# Wt = 1.2 on Latency, and its exact form is named as open below. Figs 1 to 9 are images; Fig 3
12	# (the keyboard area captured) is described in the text only.
13	#
14	# Code: the paper links no code. Features were extracted by a custom VB.NET application with the
15	# Math.NET Numerics library, and the classification used Python and scikit-learn with default
16	# parameters (Materials and methods, Data analysis and Data reliability and cross-validation);
17	# neither program is published.
18	#
19	# Data the paper used.
20	# - Group A, the Tappy cohort (the dataset). 217 participants who installed the Tappy keylogger on
[... 421 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "tappy.py"
}
```

```
1	"""Loading, features and the ensemble classifier for the Tappy keystroke data (PhysioNet tappy 1.0.0).
2	
3	Adams WR (2017), PLoS ONE 12(11): e0188226, doi:10.1371/journal.pone.0188226. Group B is the
4	neuroQWERTY MIT-CSXPD dataset (PhysioNet nqmitcsxpd 1.0.0), the paper's ref 44.
5	
6	Files are read whole into memory from https://physionet.org/files/<slug>/<version>/<path> and
7	checked against the SHA-256 in the version's SHA256SUMS.txt; nothing is written to disk.
8	
9	Where the parameters come from (claims file = claims/adams-2017.yaml, whose header names the open
10	details O1 to O9):
11	
12	- Columns of the keystroke files: the project page (UserKey, Date, Timestamp, Hand, Hold time,
13	  Direction, Latency time, Flight time). The files are tab separated, not comma separated as the
14	  page says. Lines that do not parse (wrong user key, hand or direction, or a non-numeric time)
15	  are dropped and counted.
16	- Analysis subset: Materials and methods, Data analysis, the three filters (at least 2000
17	  keystrokes; PD only of 'Mild' impact; no levodopa). A PD participant whose Impact field is
18	  empty is counted as Mild under `blank_impact_mild=True`: an assumption, from Table 3, whose
19	  'All Participants' Mild count of 68 is reached only by counting the four PD participants with an
20	  empty Impact as Mild (64 + 4).
[... 434 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_adams_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text'])[:6000])
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain'])[:6000])
        elif o.get('output_type')=='error': print('--ERR--', o.get('ename'), o.get('evalue'))
"
```

```
<persisted-output>
Output too large (71.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/62b4306d-9fdd-48ab-a63c-794f90e6c411/tool-results/bm2scpmbm.txt

Preview (first 2KB):
==================== 0 markdown
# Reproducing Adams (2017) on PhysioNet tappy

Paper. Adams WR (2017). High-accuracy detection of early Parkinson's Disease using multiple
characteristics of finger movement while typing. *PLoS ONE* 12(11): e0188226.
[doi:10.1371/journal.pone.0188226](https://doi.org/10.1371/journal.pone.0188226). The claims file
(`claims/adams-2017.yaml`) was written from the version of record in Europe PMC (PMC5708704); the
paper has no supplement and links no code.

Dataset. [PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/)
(doi:10.13026/c2k08d), Tappy Keystroke Data. It is the only published version, and the one the
paper's data statement points to; it is pinned for that reason. Files read whole and checked
against `SHA256SUMS.txt` of the version:

| File | SHA-256 |
|---|---|
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/62b4306d-9fdd-48ab-a63c-794f90e6c411/tool-results/bm2scpmbm.txt"
}
```

```
1	==================== 0 markdown
2	# Reproducing Adams (2017) on PhysioNet tappy
3	
4	Paper. Adams WR (2017). High-accuracy detection of early Parkinson's Disease using multiple
5	characteristics of finger movement while typing. *PLoS ONE* 12(11): e0188226.
6	[doi:10.1371/journal.pone.0188226](https://doi.org/10.1371/journal.pone.0188226). The claims file
7	(`claims/adams-2017.yaml`) was written from the version of record in Europe PMC (PMC5708704); the
8	paper has no supplement and links no code.
9	
10	Dataset. [PhysioNet tappy 1.0.0](https://physionet.org/content/tappy/1.0.0/)
11	(doi:10.13026/c2k08d), Tappy Keystroke Data. It is the only published version, and the one the
12	paper's data statement points to; it is pinned for that reason. Files read whole and checked
13	against `SHA256SUMS.txt` of the version:
14	
15	| File | SHA-256 |
16	|---|---|
17	| Archived-Data.zip | d5fb550625211deed5a712705316bb4c79593d752f8403d9dc25e58c8230e580 |
18	| Archived-users.zip | a15f5eeac9004aaba0aa3c31b81d791256b6012bc8ae64f6fc556cd607df77fd |
19	
20	Outside input. Group B, the neuroQWERTY MIT-CSXPD dataset that the paper names as its
[... 830 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/62b4306d-9fdd-48ab-a63c-794f90e6c411/tool-results/bm2scpmbm.txt",
 "offset": 850,
 "limit": 530
}
```

```
850	
851	def lda_rows(off):
852	    a = readouts(GRIDS[off]); b = readouts(GRIDS_NOLDA[off])
853	    a["acc no LDA"] = b.acc.to_numpy(); a["auc no LDA"] = b.auc.to_numpy()
854	    return a
855	
856	
857	LD = lda_rows(0)
858	print("Readings:", len(LD), "; accuracy with LDA higher:", int((LD.acc > LD["acc no LDA"]).sum()),
859	      "; equal:", int((LD.acc == LD["acc no LDA"]).sum()), "; lower:", int((LD.acc < LD["acc no LDA"]).sum()))
860	print("Mean accuracy with LDA", round(LD.acc.mean(), 1), "without", round(LD["acc no LDA"].mean(), 1),
861	      "; mean AUC with", round(LD.auc.mean(), 3), "without", round(LD["auc no LDA"].mean(), 3))
862	print(LD.groupby("O1")[["acc", "acc no LDA", "auc", "auc no LDA"]].mean().round(2).to_string())
863	fail_all = np.zeros(8, int); fail_any = np.zeros(8, int)
864	for g in GRIDS_NOLDA.values():
865	    for ev in g.values():
866	        for G in (ev["H"], ev["L"]):
867	            fail_all += np.isnan(G).all(axis=1); fail_any += np.isnan(G).any(axis=1)
868	print("Without LDA, over 5 seeds x 48 configurations x 2 groups, model fits failing in every fold:",
869	      dict(zip(tappy.MODEL_NAMES, fail_all.tolist())), "; in at least one fold:", dict(zip(tappy.MODEL_NAMES, fail_any.tolist())))
[... 510 more lines not kept]
```

**Agent**

Notebook read. Next: checking the archive file lists, the paper's Group B passage, and the helpers on synthetic data.

**Agent calls Bash**

```bash
cd  grep -n -i -E "levodopa|group b|MIT-CS|neuroQWERTY|ref 44|\[44\]|\[26\]" paper/*.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s -m 60 https://physionet.org/files/nqmitcsxpd/1.0.0/SHA256SUMS.txt | awk '{print $2}' | grep -v "data_MIT" ; echo ---; curl -s -m 60 https://physionet.org/files/tappy/1.0.0/SHA256SUMS.txt
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  sed -n 499,530p paper/*.txt; curl -s -m 60 "https://physionet.org/api/v1/project/published/nqmitcsxpd/1.0.0/" | python3 -c "import sys,json,re;d=json.load(sys.stdin);[print(k,':',re.sub('<[^>]+>',' ',str(d[k]))[:2500]) for k in ('abstract','description','content_description','methods','usage_notes') if k in d]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 60 "https://physionet.org/api/v1/project/published/nqmitcsxpd/1.0.0/" | python3 -c "
import sys,json,re;d=json.load(sys.stdin);print(list(d.keys()))
for k,v in d.items():
  s=re.sub('<[^>]+>',' ',str(v))
  if any(w in s.lower() for w in ('levodopa','medicat','column','hold time','press')): print(k,':',s[:3000]);print()
"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s -m 60 "https://physionet.org/content/nqmitcsxpd/1.0.0/" | python3 -c "
import sys,re,html;s=html.unescape(re.sub('<[^>]+>',' ',sys.stdin.read()));s=re.sub(r'\s+',' ',s)
for w in ('levodopa','medicat','hold time','column','De-Novo','de novo','release'):
  for m in re.finditer(w,s,re.I): print(w,'::',s[max(0,m.start()-300):m.start()+300]);print()
" | head -60
```

Result: the fetched text is not kept.

**Agent**

Column layout confirmed and no medication records in the archive. Now testing the helpers on synthetic inputs.

**Agent calls Bash**

```bash
cd  timeout 900 python3 -c "
import numpy as np, warnings; warnings.filterwarnings('ignore')
import tappy
from scipy import stats
rng=np.random.default_rng(0)
# welch
a=rng.normal(0,1,20);b=rng.normal(1,2,33)
F,df2,p=tappy.welch_anova(a,b)
# manual Welch ANOVA k groups
def welch(*g):
    k=len(g);n=np.array([len(x) for x in g]);m=np.array([x.mean() for x in g]);v=np.array([x.var(ddof=1) for x in g])
    w=n/v;mw=(w*m).sum()/w.sum();A=(w*(m-mw)**2).sum()/(k-1);t=((1-w/w.sum())**2/(n-1)).sum()
    B=1+2*(k-2)/(k**2-1)*t;return A/B,(k**2-1)/(3*t)
print('welch',F,df2,p,'manual',welch(a,b))
# features
hand=np.array(list('LRLRLLRR'*50));hold=np.where(hand=='L',100.,80.)+rng.normal(0,5,400)
d=np.array(['LR','RL','LL','RR']*100);lat=rng.uniform(100,900,400)
f=tappy.features_from(hand,hold,d,lat,True,False)
print('holdLminusR',f['hold_LminusR'],'latLRmean',f['lat_LR_mean'],np.mean(lat[(d=='LR')&(lat<=800)]))
# evaluate on separable synthetic
n=53;y=np.r_[np.ones(20,int),np.zeros(33,int)]
Xh=rng.normal(0,1,(n,9))+y[:,None]*1.0;Xl=rng.normal(0,1,(n,18))+y[:,None]*1.0
for s in 'abc':
  ev=tappy.evaluate(Xh,Xl,y,s,1,False)
  for o in ({'a':['a','e'],'b':['b','e'],'c':['c','d']}[s]):
    r=tappy.readout(ev,y,o,'a');print(s,o,round(r['acc'],1),round(r['auc'],3))
# null synthetic
Xh=rng.normal(0,1,(n,9));Xl=rng.normal(0,1,(n,18))
for s in 'abc':
  ev=tappy.evaluate(Xh,Xl,y,s,1,False); r=tappy.readout(ev,y,s,'a');print('null',s,round(r['acc'],1),round(r['auc'],3))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, warnings; warnings.filterwarnings('ignore')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls node_modules; which -a python3 python; ls ~/.venv* /opt 2>/dev/null | head; pip --version 2>&1 | head -1
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
/opt:
actionarchivecache
az
containerd
google
hca
hostedtoolcache
microsoft
pipelinesagent-cache
pipx
pip 26.3 from /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/pip (python 3.13)
```

**Agent calls Bash**

```bash
for p in /usr/bin/python3; do $p -c "import numpy,scipy,sklearn,pandas;print(sklearn.__version__)"; done 2>&1; python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install -q numpy scipy pandas scikit-learn requests 2>&1 | tail -2; $TMPDIR/v/bin/python -c "import sklearn;print(sklearn.__version__)"
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,sklearn,pandas;print(sklearn.__version__)
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
1.9.1
```

**Agent calls Bash**

```bash
cd  timeout 1200 $TMPDIR/v/bin/python -c "
import numpy as np, warnings; warnings.filterwarnings('ignore')
import tappy
rng=np.random.default_rng(0)
a=rng.normal(0,1,20);b=rng.normal(1,2,33)
F,df2,p=tappy.welch_anova(a,b)
def welch(*g):
    k=len(g);n=np.array([len(x) for x in g]);m=np.array([x.mean() for x in g]);v=np.array([x.var(ddof=1) for x in g])
    w=n/v;mw=(w*m).sum()/w.sum();A=(w*(m-mw)**2).sum()/(k-1);t=((1-w/w.sum())**2/(n-1)).sum()
    B=1+2*(k-2)/(k**2-1)*t;return A/B,(k**2-1)/(3*t)
print('welch',F,df2,p,'manual',welch(a,b))
hand=np.array(list('LRLRLLRR'*50));hold=np.where(hand=='L',100.,80.)+rng.normal(0,5,400)
d=np.array(['LR','RL','LL','RR']*100);lat=rng.uniform(100,900,400)
f=tappy.features_from(hand,hold,d,lat,True,False)
print('holdLminusR',f['hold_LminusR'],'latLRmean',f['lat_LR_mean'],np.mean(lat[(d=='LR')&(lat<=800)]))
n=53;y=np.r_[np.ones(20,int),np.zeros(33,int)]
Xh=rng.normal(0,1,(n,9))+y[:,None]*1.0;Xl=rng.normal(0,1,(n,18))+y[:,None]*1.0
for s in 'abc':
  ev=tappy.evaluate(Xh,Xl,y,s,1,False)
  for o in ({'a':['a','e'],'b':['b','e'],'c':['c','d']}[s]):
    r=tappy.readout(ev,y,o,'a');print(s,o,round(r['acc'],1),round(r['auc'],3))
for seed in range(3):
  Xh=rng.normal(0,1,(n,9));Xl=rng.normal(0,1,(n,18))
  out=[]
  for s in 'abc':
    ev=tappy.evaluate(Xh,Xl,y,s,seed,False); r=tappy.readout(ev,y,s,'a');out.append((s,round(r['acc'],1),round(r['auc'],3)))
  ev=tappy.evaluate(Xh,Xl,y,'c',seed,False); r=tappy.readout(ev,y,'d','a');out.append(('d',round(r['acc'],1)))
  print('null',out)
"
```

```
welch 22.16415623143819 49.10570881654025 2.082548648938082e-05 manual (np.float64(22.16415623143819), np.float64(49.105708816540265))
holdLminusR 19.70099945156501 latLRmean 451.7078449567414 451.7078449567414
a a 98.1 0.995
a e 98.0 1.0
b b 100.0 1.0
b e 100.0 1.0
c c 98.1 1.0
c d 94.7 1.0
null [('a', 58.5, 0.429), ('b', 73.6, 0.806), ('c', 84.9, 0.902), ('d', 57.9)]
null [('a', 56.6, 0.48), ('b', 84.9, 0.908), ('c', 75.5, 0.832), ('d', 36.8)]
null [('a', 58.5, 0.647), ('b', 79.2, 0.929), ('c', 86.8, 0.902), ('d', 63.2)]
```

**Agent calls Bash**

```bash
cd  timeout 1200 $TMPDIR/v/bin/python -c "
import numpy as np, warnings; warnings.filterwarnings('ignore')
import tappy
rng=np.random.default_rng(5);n=53;y=np.r_[np.ones(20,int),np.zeros(33,int)]
for seed in range(4):
  Xh=rng.normal(0,1,(n,9));Xl=rng.normal(0,1,(n,18))
  ev=tappy.evaluate(Xh,Xl,y,'a',seed,False);p=tappy.readout(ev,y,'a','a')['p'];g=(p>=.5).astype(int)
  print(seed,'pred F,df2,p',[round(v,4) for v in tappy.welch_anova(p[g==1],p[g==0])],'true',[round(v,4) for v in tappy.welch_anova(p[y==1],p[y==0])])
"
```

```
0 pred F,df2,p [98.5149, 37.2372, 0.0] true [1.1979, 30.0094, 0.2825]
1 pred F,df2,p [83.2145, 25.2944, 0.0] true [0.3196, 37.3048, 0.5752]
2 pred F,df2,p [106.5602, 34.4138, 0.0] true [0.0463, 44.0095, 0.8306]
3 pred F,df2,p [127.0051, 31.0017, 0.0] true [0.1866, 38.4119, 0.6682]
```

**Agent**

Confirmed: grouping by predicted class gives F of 83–127 at p≈0 on pure noise. Checking whether the paper gives the UPDRS < 20 cut-off the claims file attributes to Table 6.

**Agent calls Bash**

```bash
cd  grep -n -i -E "UPDRS|below 20|< ?20" paper/*.txt | head; sed -n 530,560p paper/*.txt
```

Result: not kept, because it reads the paper's text.

**Agent**

**Verifier report, round 1: Adams (2017) on PhysioNet tappy 1.0.0**

The claims file has 15 claims and the notebook tests all 15. My outcomes: 3 reproduced (2 of them only by the letter of a weak criterion, see B1), 11 not reproduced, 1 blocked.

### A. Outcomes

| Claim | Outcome | Reason |
|---|---|---|
| table3-all-participants | reproduced | Cell 16: 217 participants, 162 PD, 55 non-PD; Mild 64, Medium 70, Severe 24. All are within tolerance (Mild 64 against 68 ± 6.8). |
| table3-analysis-subset | reproduced | Cell 18: 53 / 20 / 33, 26 M / 27 F, tremors 10, sidedness 7/8/5. This holds under O6 a and O6 b (after `clean`), with the stated assumption that an empty Impact field counts as Mild. Without that assumption "sided None" is 4 against 5 ± 0.5, which fails. |
| table7-fig6-group-a | not_reproduced | Cell 23: 0 of 192 combinations are within tolerance, for each of the 5 claim seeds and seeds 0–9 (cell 24). Best accuracy is 83–89% and best AUC 0.90–0.92, never with all four values ≥ 90. The honest out-of-sample scheme (O1 a) gives accuracy 50.9% and AUC 0.44. |
| fig7-group-a-probabilities | reproduced (criterion met, but the match is not evidence) | Cell 27: 4 of 384 readings have p < 0.01 and F = 91.67, all grouped by predicted class. df2 there is 33.4 against the paper's 12.224. Grouping by true status gives F ≤ 29 under schemes b and c (b fits pre-processing on all 53, c also scores the training rows) and F = 0.73, p = 0.40 under O1 a. The predicted-class grouping is circular (see B1), and at seed +3000 no reading matches. |
| latency-better-than-hold | not_reproduced | Cell 29: Latency is more accurate in only 30 of 96 readings (12–30 across the seeds), against Hold in 58. No reading reproduces table7, so the criterion needs every reading, and it fails. |
| ensemble-better-than-single-models | not_reproduced | Cell 31: the condition holds in 4 of 192 readings, all in the O1 c scheme. Mean ensemble accuracy is 62.3, against 62.5 for the mean single model and 68.9 for the best single model. |
| lda-improves-accuracy | not_reproduced | Cell 33: accuracy with LDA is higher in 68 of 192 readings and lower in 118. The pattern is the same for all 5 seeds. |
| weight-1-2-optimal | not_reproduced | Cell 35: Wt = 1.2 is optimal in 16 of 192 readings (range a) and 34 of 192 (range b). Mean accuracy peaks at Wt 0.5–0.8. |
| individual-features-unreliable | not_reproduced | Cell 37: the full ensemble scores 43.4% (below the 62.3% majority class), so every feature reaches it under reading (b) and most do under (a). The best single feature is hold_R_kurt at 73.6%. Because the baseline is below chance, the comparison says nothing (B4). |
| group-b-subset | blocked: metadata_insufficient | The archive's file list is the two GT_DataPD CSVs, nqDataLoader.py, readme.ipynb, neuroQWERTY.zip and the data files. The GT columns hold no medication field, and the project page lists none. Table 6 implies some subjects took levodopa ("on LDopa had not taken it for 18 hours"). The parts that can be tested (cell 42): controls 40 (38 ± 3.8, within) and mild PD with ≥ 500 keys 21. Under the notebook's own "CS1PD PD excluded" reading the counts are 54 / 14 / 40, with 14 just outside 12 ± 1.2. |
| table8-fig8-group-b | not_reproduced | Cell 45: 0 of 256 combinations are within tolerance. Under every combination AUC is ≤ 0.69 and sensitivity ≤ 78.6%. No plausible levodopa filter could close that gap. |
| fig9-group-b-probabilities | reproduced (criterion met, but the match is not evidence) | Cell 47: 14 of 512 readings match, all grouped by predicted class. Some have df2 of 3.9–5.2, meaning one group has only a few subjects. Grouping by true status never reaches p < 0.01 (minimum p = 0.022, F ≤ 5.8). The matches use n = 54 or 61, not 50. |
| table9-better-than-clinicians | not_reproduced | Cell 49: Group B passes in 0 of 256 readings, so no choice of reading satisfies "both groups". Group A passes in 10 of 192. |
| under-400-words-sufficient | not_reproduced | Cell 39: with N = 2000 keystrokes sensitivity is 35–45% and accuracy 58–64%; with N = 500 they are 30–50% and 55–62%. The threshold is ≥ 90. |
| abstract-two-groups-combined | not_reproduced | Cell 51: the mean of the two groups gives 29 / 67 / 0.49 and pooling gives 29 / 67 / 0.49. Even the mean of each group's best values (77 / 95 / 0.79) misses sensitivity and AUC. |

### B. Problems

1. **[affects a conclusion] Cells 27 and 47, and the fig7/fig9 criteria in the claims file.** Grouping P_PD by predicted class is circular. Thresholding P_PD at 0.5 and then testing P_PD between the two sides is guaranteed to give a large F. I ran `tappy.evaluate` scheme a plus `welch_anova` on pure-noise features (n = 53, 20/33). Grouped by predicted class it gave F = 83, 98, 107 and 127, all with p ≈ 0. Grouped by true status it gave p of 0.28–0.83. So the two "reproduced" outcomes are a flaw in the criteria, not evidence for the paper. The notebook does not point this out. The matches also do not hold up: df2 is far from the paper's, the count swings from 0 to 20 across seeds, and the Group B matches use the wrong subset size. Under the only grouping that is not circular, the true-status Welch test, fig9 has no reading with p < 0.01, and fig7 is significant only under the two schemes item 2 shows are biased.
2. **[does not affect a conclusion] `evaluate` schemes b, c and e-b are biased upward.** Scheme b fits LDA on all 53 before the folds. Scheme c scores the 65% it was trained on. On my noise features these schemes gave 74–87% accuracy and AUC 0.81–0.93. That is the size of the notebook's best Group A results (83%, 0.90). The schemes that are truly out-of-sample (a, e-a, d) give accuracy 41–59% and AUC 0.33–0.58 on the real data, which is chance or worse. The notebook never says this. Nearly every reading where a secondary claim holds comes from scheme c. All of these outcomes are not_reproduced anyway.
3. **[does not affect a conclusion] Cells 40–42, group-b-subset.** The levodopa reading "(ii) CS1PD PD excluded" rests on an unquoted line in the readme ("De-Novo") and assumes every CS1PD PD subject took levodopa. That is the author's assumption, not something from the paper, and the notebook does not mark it as one. Cells 44–47 (table8, fig9) and cell 51 then run on 54 or 61 subjects instead of 50, which inflates the pooled count to 114/41 against 103/32. This changes no outcome, since Group B AUC is ≤ 0.69 everywhere. The claim itself should be recorded as blocked (metadata_insufficient), not as not reproduced.
4. **[does not affect a conclusion] Cell 37, individual-features-unreliable.** The baseline ensemble scores below the majority class (43.4% against 62.3%), so the comparison cannot discriminate. Logistic regression on single features mostly predicts the majority class (62.3% for 23 of 27 features).
5. **[does not affect a conclusion] Cell 31, ensemble-better-than-single-models.** The criterion does not say whether one reading is enough. If it were, the 4 readings in scheme c, which scores its own training rows, would technically count. I judge not_reproduced because the mean ensemble is below the mean single model.
6. **[does not affect a conclusion] Cell 33, lda-improves-accuracy.** Without LDA, QDA fails in 436 of 480 model groups. The no-LDA arm is therefore effectively a 7-model ensemble, and the notebook does not say so when it makes the comparison.
7. **[does not affect a conclusion] Cells 49 and 51.** The criteria name the readings that reproduce table7 and table8, and none do. The notebook falls back to its own O1–O9 a defaults. The all-reading counts it also prints (Group B 0 of 256) make the table9 outcome robust.
8. **[does not affect a conclusion] O4 in cells 20 and 44.** O4 does nothing for Group A, because no latency exceeds 800 ms (cell 11). For Group B, O4 b keeps pauses of more than 800 ms that the Group A training data never contains, so training and test differ. O4 a is the consistent reading, and both are shown.
9. **[does not affect a conclusion] Cell 39, `feature_table(first_n=...)`.** "First N" means file order, and cell 9 shows timestamps are not monotonic within files. The N also counts space-key rows.
10. **[does not affect a conclusion] Cell 18.** The empty-Impact-as-Mild assumption is stated and fits Table 3 (68 = 64 + 4). The extra `clean` reading is stated, run both ways, and reasonable, since without it hold_R_mean reaches −5142 ms.

**Checked with no problem found:**
- `welch_anova` matches a hand-written Welch ANOVA: F = 22.164, df2 = 49.106 in both.
- `features_from` gives the right moments, signed differences and pause filter.
- `evaluate` and `readout` reach 98–100% on separable synthetic data.
- Scheme a has no leakage between training and test folds.
- The Group B columns (key, hold s, release s, press s) agree with the project page, and the conversion from seconds to ms is correct.
- The O3 b defaults are set as the claims file says.

### C. What I could not check

- **Group B conversion.** There is no output of Group B hold and latency quantiles, the share of keys mapped to L/R/S, or the kept-key counts per subject. Printing the cell-3 style quantiles for Group B would show whether the conversion is sane.
- **The readme's "De-Novo" wording and any medication information.** I did not download readme.ipynb or neuroQWERTY.zip. A quoted excerpt in the notebook would settle reading (ii).
- **Whether the hand-set O3 b defaults reproduce 0.18/0.19 behaviour.** This covers SVC Platt scaling and whether QDA warned rather than failed in those versions. A run under a real 0.19 environment, or a note on the gaps, would settle it.
- **Fold-level fit failures with LDA.** `failed_fits` counts only models that failed in every fold, and the per-fold failure count for the LDA grids is not printed.
- **The fig7/fig9 matches.** The size of each predicted-class group is not printed, and there is no permutation or noise baseline for F. Either would show directly in the notebook that the match is circular.
- **The 4 readings where the ensemble condition holds (cell 31).** They are not listed.

## End of run

18 turns, 5 minutes, $1.30 at API prices, result: success.
