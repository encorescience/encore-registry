# boran-2022 · verifier-1 · run 48924720904

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs docs/* 2>/dev/null | head -50
```

```
total 324
drwxr-xr-x 6 runner runner    4096 Dec 12 04:01 .
drwxr-xr-x 8 runner runner    4096 Dec 12 04:01 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:19 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:19 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 12 04:01 .claude
-rw-r--r-- 1 runner runner       0 Dec 12 04:01 .env
-rw-r--r-- 1 runner runner       0 Dec 12 04:01 .env.development
-rw-r--r-- 1 runner runner       0 Dec 12 04:01 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 12 04:01 .env.local
-rw-r--r-- 1 runner runner       0 Dec 12 04:01 .env.production
-rw-r--r-- 1 runner runner       0 Dec 12 04:01 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 12 04:01 .env.test
-rw-r--r-- 1 runner runner       0 Dec 12 04:01 .env.test.local
drwx------ 2 runner runner    4096 Dec 12 04:01 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:19 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:19 .github
-rw-r--r-- 1 runner runner       0 Dec 12 04:01 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:19 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 12 03:19 .mcp.json
[... 22 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "boran-2022.yaml"
}
```

```
1	# Claims for Boran, Hilfiker, Stieglitz, Sarnthein & Klaver (2022), NeuroImage 254, 119123, on
2	# dandiset 000575.
3	# Written by an agent (model "claude-opus-5-5", Claude Code in GitHub Actions), 2026-10-23,
4	# protocol pilot-10 as stated in docs/protocol.md.
5	#
6	# Text read: the version of record (paper/10.1016-j.neuroimage.2022.119123.txt, extracted from the
7	# publisher PDF), with its Methods, Results, figure legends and Table 1. The paper has no
8	# supplement and cites none. Figures 2c, 2d, 3b and 4d were read from the PDF for the per-region
9	# counts and accuracies that the text does not print.
10	#
11	# Code read: the paper's Data and code availability names one repository,
12	# https://gin.g-node.org/USZ_NCH/Human_MTL_units_visual_WM. GIN did not answer from this run;
13	# its listing was read from the Internet Archive snapshot of 2026-10-15 (head commit
14	# 5ccc2377802efec9522e3c3baa0e600419ee4383, data files at commit 798bf013ee). It holds the 16
15	# session files (Data_Subject_XX_Session_YY.h5, NIX format), a README and a LICENSE. The README
16	# describes a code_MATLAB folder with a data-loading example script only, and that folder is not
17	# on master. No analysis code is published, so no method detail below is settled by code. The
18	# dandiset is a variant form of this GIN repository (its related resources say so).
19	# The Methods say the recording scheme and non-task-specific analyses are "identical to Boran
20	# et al. (2019)" and that dPCA methods were adapted from Kaminski et al. (2017). Neither paper is
[... 812 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "mtlwm.py"
}
```

```
1	"""Loading and measures for dandiset 000575 (Boran et al. 2022, visual working memory in the human MTL).
2	
3	Everything is streamed from the DANDI archive at the pinned version (remfile + h5py); nothing is
4	written to disk. Where a parameter comes from is said next to it:
5	
6	- "claim" means the criterion of the claim in claims/boran-2022.yaml (which cites the paper);
7	- "paper" cites the passage of the paper (author, step 1.6);
8	- "assumption" is a choice the paper leaves open, stated as such in the attempt record;
9	- "standard" is a choice that cannot change an outcome.
10	
11	Trial layout in the files (checked in the notebook's sanity cell): each trial row starts at the
12	fixation epoch; fixation 0.9 s, memory array (encoding) 0.8 s, retention (maintenance) 0.9 s, test
13	array 2 s, so the trial row lasts 4.6 s and ends at test array offset. Spike times are stored only
14	inside the trial rows (units/obs_intervals equal the trial rows).
15	"""
16	from __future__ import annotations
17	
18	import zlib
19	from dataclasses import dataclass, field
20	
[... 582 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_boran_2022.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--'); print(''.join(o['text'])[:6000])
        elif 'data' in o and 'text/plain' in o['data']: print('--OUT--'); print(''.join(o['data']['text/plain'])[:4000])
        elif o.get('output_type')=='error': print('--ERR--', o['ename'], o['evalue'])
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1632 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 600
}
```

```
1	==================== 0 markdown
2	# Reproducing Boran et al. (2022) on DANDI:000575
3	
4	Paper. Boran E, Hilfiker P, Stieglitz L, Sarnthein J, Klaver P (2022). Persistent neuronal firing
5	in the medial temporal lobe supports performance and workload of visual working memory in humans.
6	*NeuroImage* 254, 119123.
7	[doi:10.1016/j.neuroimage.2022.119123](https://doi.org/10.1016/j.neuroimage.2022.119123). The
8	claims file (`claims/boran-2022.yaml`) was written from the version of record, with its Methods,
9	figure legends and Table 1; the paper has no supplement and publishes no analysis code.
10	
11	Dataset. [DANDI:000575](https://dandiarchive.org/dandiset/000575/0.231010.1811), version
12	0.231010.1811 (doi:10.48324/dandi.000575/0.231010.1811), "Dataset of human medial temporal lobe
13	neurons during a visual working memory task". This version was asked for by the attempt's prompt;
14	it is also the only published version and the newest, so no other version needs comparing. The 18
15	NWB files are streamed with remfile and h5py; nothing is downloaded. The files hold, per session,
16	the trial table (set size, correct answer), the epochs, the participant's answers with their
17	timestamps, and the sorted units (spike times inside trials only, mean and SD waveforms, the
18	electrode each unit points to), with the macro-contact table and its atlas labels. The large files
19	add LFP, which is not used.
20	
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 600,
 "limit": 520
}
```

```
600	> plus or minus 25 (range 11 to 96) per session.
601	==================== 25 code
602	n = np.array([s.n_units for s in S])
603	print(f"neurons {n.sum()}; per session mean {n.mean():.1f}, SD {n.std(ddof=1):.1f} (n-1) / {n.std():.1f} (n), range {n.min()} to {n.max()}")
604	for name, reg in (("(a) atlas, deepest contact", REG_A), ("(b) shaft name", REG_B)):
605	    c = collections.Counter(reg)
606	    print(f"{name:28s}: Hipp {c['Hipp']}, Ent {c['Ent']}, Amg {c['Amg']}, unassigned {c['other']}")
607	print("by participant and region, reading (b):")
608	print(pd.crosstab(SUBJ, REG_B).to_string())
609	print("by participant and region, reading (a):")
610	print(pd.crosstab(SUBJ, REG_A).to_string())
611	--OUT--
612	neurons 809; per session mean 50.6, SD 25.4 (n-1) / 24.6 (n), range 11 to 96
613	(a) atlas, deepest contact  : Hipp 362, Ent 168, Amg 146, unassigned 133
614	(b) shaft name              : Hipp 364, Ent 217, Amg 226, unassigned 2
615	by participant and region, reading (b):
616	col_0  Amg  Ent  Hipp  other
617	row_0                       
618	01       4    5    24      0
619	02       0   30     6      0
[... 500 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1119,
 "limit": 520
}
```

```
1119	trials, the kernel is truncated at the trial edges; the main analysis divides by the kernel mass
1120	inside the trial (an assumption), and the uncorrected rates are shown. Permutation test: set-size
1121	labels shuffled across correct trials within each session, dPCA refit, 499 repetitions, on the
1122	variance of dPCs 2 to 4 and on the total variance of the set-size components.
1123	==================== 39 code
1124	cid = "fig4a-dpca-separates-set-sizes"
1125	t_d = time.time()
1126	SM = {}
1127	for sd in (0.2, 1 / 6):
1128	    for ec in (True, False):
1129	        Rs = [mtlwm.smoothed_rates(s, sd, edge_correct=ec, trials=np.flatnonzero(s.correct)) for s in S]
1130	        SM[(sd, ec)] = [r for r, _ in Rs]
1131	GRID = Rs[0][1]
1132	FIXI = GRID < mtlwm.FIX[1]
1133	SSc = [s.set_size[s.correct] for s in S]
1134	def cond_means(R_list, ss_list):
1135	    return np.concatenate([np.stack([R[:, ss == n].mean(1) for n in (1, 2, 4, 6)], 1) for R, ss in zip(R_list, ss_list)], 0)
1136	print(f"smoothing {time.time() - t_d:.0f} s; peak memory {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1e6:.2f} GB")
1137	DP = {}
1138	for (sd, ec), R_list in SM.items():
[... 495 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "table 1|AH|PH[LR ,]|amygdala \(|electrode|response time|ms/item|SNR|kernel|gauss|dPC|speed|1000 ms|pseudo|libsvm|max_corr|resampl" *.txt | head -80
```

```
106:croelectrode recording of neuronal firing in the human MTL (e.g. see 
116:torhinal cortex, amygdala, and parahippocampal cortex, where partic- 
180:monitoring with implanted electrodes in the MTL (13 participants, age 
181:18–56 years, 7 male, Table 1 ). All participants had normal or corrected- 
224:Each dotted line connects an individual session. A total of 16 sessions were performed by 13 participants. (c) Median response time (relative to onset of the test 
225:array) as a function of workload. The jitter reflects the rank order of the response time in trials with array size 6. Each dotted line connects an individual session. (d) 
226:Location of the microelectrodes at the tip of the depth electrodes in MNI152 space. Recording locations are projected on the parasagittal plane x = − 25.2 mm and 
228:session, the average memory capacity was used (see Table 1 for details). 
239:available depth electrodes (1.3 mm diameter, 8 contacts of 1.6 mm 
242:macroelectrodes implanted. Each macroelectrode had a bushel of nine 
243:microelectrodes protruding 4 mm from its tip, one of which had low 
245:croelectrodes. Recordings were done at 32 kHz via the ATLAS record- 
248:these microelectrodes. 
253:twice on the same day ( Table 1 ). We are aware that one hypotheti- 
257:pseudo-population, which may affect the statistical significance of a test. 
259:( Table 1 ) and their double counting does not affect the conclusions of 
283:demixed principal component analysis (dPCA) as a dimensionality re- 
289:Table 1 
296:Implanted electrodes 
297:SOZ electrodes 
[... 60 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n 286,430p *.txt | tr '\n' '|' | head -c 4000; echo; sed -n 430,475p *.txt
```

```
=== page 4 ===|E. Boran, P. Hilfiker, L. Stieglitz et al. |NeuroImage 254 (2022) 119123 |Table 1 |Participant characteristics. |Participant |Age |Sex |Pathology |Handedness |Implanted electrodes |SOZ electrodes |Number of Sessions |Memory capacity ( K max ) |Number of neurons |1 |31 |M |Hippocampal sclerosis |Right |AHL,AHR,AL,AR,ECL,ECR,PHL,PHR |AHL,PHL,ECL,AL |1 |2.41 |33 |2 |31 |F |Hippocampal sclerosis |Right |AHR,ECR,PHR |PHR, AHR |1 |2.25 |36 |3 |56 |F |Hippocampal sclerosis |Right |AHL,AHR,AL,AR,ECL,ECR,PHL,PHR |ECR |2 |3.04 (2.50, 3.58) |106 |4 |28 |M |Brain contusion |Right |AHL,AHR,AL,AR,ECL,ECR,PHL,PHR |AHL,AHR,PHL,PHR |1 |3.00 |85 |5 |20 |F |FCD |Right |AHL,AHR,PHL,PHR |1 |2.87 |29 |6 |35 |M |Unknown |Right |AHL,AHR,AL,AR,ECL,ECR,PHR |AHL |1 |3.88 |96 |7 |19 |M |Unknown |Right |AHR,PHL,PHR |PHL |1 |3.00 |48 |8 |51 |F |Hippocampal sclerosis |Right |AHL,AHR,AL,AR,ECL,ECR,PHL,PHR |AHL,PHL |2 |3.23 (3.33, 3.13) |150 |9 |18 |F |Hippocampal sclerosis |Right |AHL,AHR,AL,ECL,PHL |AHL,PHL |1 |3.58 |23 |10 |47 |M |Hippocampal sclerosis |Right |AHL,AHR,AL,AR,ECL,ECR,PHL,PHR |AHR,PHR |1 |3.81 |62 |11 |37 |M |FCD |Right |AHL,AHR,AL,AR |1 |5.00 |11 |12 |24 |F |Xanthoastrocytoma WHO II |Right |AHL,AL,LR,ECL,PHL,PHR |AHR |2 |3.83 (4.00, 3.67) |57 |13 |39 |M |Gliosis |Right |AHL,AHR,AL,AR,ECL,ECR,PHL,PHR |AHR,PHR |1 |4.50 |73 |M: male; F: female; AH: hippocampal head; PH: hippocampal body; EC: entorhinal cortex; A: amygdala; L: left; R: right; SOZ: seizure onset zone; K max: max ( K P). |duction method ( Kobak et al., 2016 ). Multidimensional speed describes |
duction method ( Kobak et al., 2016 ). Multidimensional speed describes 
whether a system is stable or rapidly changing in the state space, i.e., a 
stable system shows low speed, a system changing from one state to an- 
other shows high speed. Multidimensional speed is thus an ideal marker 
to indicate stages of neural processing during phases within a trial (e.g. 
see Kami ń ski et al. (2017) for an example). In 
[... 40 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t.py <<'EOF'
import numpy as np, mtlwm
from scipy import stats
g=np.random.default_rng(0)
# perm t-tests vs scipy
a=g.normal(0.3,1,(5,40)); b=g.normal(0,1,(5,40))
t,p,d=mtlwm.perm_ttest_paired(a,b,5000,g); print("paired", np.round(p,3), np.round(stats.ttest_rel(a,b,axis=1).pvalue,3), np.allclose(t,stats.ttest_rel(a,b,axis=1).statistic))
a2=g.normal(0.5,1,(5,30))
t,p,d=mtlwm.perm_ttest_unpaired(a2,b,5000,g); print("unpaired", np.round(p,3), np.round(stats.ttest_ind(a2,b,axis=1).pvalue,3), np.allclose(t,stats.ttest_ind(a2,b,axis=1).statistic))
# rm anova vs pingouin-like manual check using statsmodels
try:
    import pandas as pd
    from statsmodels.stats.anova import AnovaRM
    Y=g.normal(0,1,(16,4))+np.array([0,.1,.5,1])
    df=pd.DataFrame([(i,j,Y[i,j]) for i in range(16) for j in range(4)],columns=['s','c','y'])
    print("F", mtlwm.rm_anova_F(Y), AnovaRM(df,'y','s',within=['c']).fit().anova_table['F Value'].iloc[0])
except Exception as e: print(e)
# decoder: null data and signal data
def sess(nu,nt,sig):
    lab=np.r_[np.zeros(nt//2,int),np.ones(nt-nt//2,int)]; g.shuffle(lab)
    c=g.poisson(5,(nu,nt)).astype(float)+sig*lab[None]*g.normal(0,1,(nu,1))
    return c,lab
for sig in (0,1.0):
    accs=[]
    data=[sess(50,160,sig) for _ in range(5)]
    for r in range(40):
        sp=mtlwm.make_splits([l for _,l in data],60,20,g)
        accs.append(mtlwm.decode_run([c for c,_ in data],sp,True))
    print("sig",sig,"median acc",np.median(accs))
EOF
python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 1, in <module>
    import numpy as np, mtlwm
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
ls /home/runner/work/_temp/ ; which -a python python3; ls ~/.venv* /opt 2>/dev/null | head; pip --version 2>&1 | head -2
```

```
027a6f33-22e8-4822-aaa9-3cc4e2eb2a92.sh
048478bd-5f5e-487c-bcb5-ce94ce4e939e.sh
06c4b259-0947-41a5-aa08-62cbff2f5985.sh
2520ef77-2280-489b-b6dc-3caeda5f013f.sh
28454fb7-0f27-4c54-97aa-96b114bbf33b.sh
57c5e8d9-4f4b-4022-92db-1e8276d7d26a.sh
5c3da7c0-93b5-49ab-980e-a5bc9cf0b624.sh
6607c1fe-5b74-4a33-8f02-cdead583fa2e.sh
660c0481-b929-4f2d-9307-935dfec0690c.sh
775aaa56-adf2-4e43-9fba-6cdaf0e663c3.sh
9030db06-dfd3-40f7-88a4-e173384c6782.sh
_github_workflow
_runner_file_commands
bc2bc670-b122-4f35-acaa-e7dd8d86b86d.sh
blind.sh
bunfig.toml
d44606cf-05b2-4281-99a0-34abb4ee9161.sh
dcaaf30e-109a-40d6-b4d0-0a6be4b25a9a
e0288672-622c-4633-9719-cee6d6728f75.sh
e917dcb6-01f7-4ca1-a5c1-70323e763a73.sh
[... 35 more lines not kept]
```

**Agent**

Installing numpy/scipy/sklearn in a scratch venv to test the helpers on synthetic data.

**Agent calls Bash**

```bash
cd $TMPDIR && python3 -m venv v && v/bin/pip -q install numpy scipy scikit-learn pandas statsmodels h5py remfile requests 2>&1 | tail -2; cd  && $TMPDIR/v/bin/python $TMPDIR/t.py
```

```
Exit code 1
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 1, in <module>
    import numpy as np, mtlwm
ModuleNotFoundError: No module named 'mtlwm'
```

**Agent calls Bash**

```bash
cd  && PYTHONPATH=. $TMPDIR/v/bin/python $TMPDIR/t.py
```

```
paired [0.067 0.032 0.01  0.675 0.097] [0.072 0.033 0.01  0.68  0.096] True
unpaired [0.007 0.004 0.036 0.009 0.062] [0.007 0.004 0.035 0.006 0.064] True
F 2.6623466498503645 2.662346649850364
sig 0 median acc 0.47916666666666663
sig 1.0 median acc 1.0
```

**Agent calls Bash**

```bash
cat > $TMPDIR/t2.py <<'EOF'
import numpy as np, mtlwm
g=np.random.default_rng(1)
def sess(nu,nt):
    lab=np.r_[np.zeros(nt//2,int),np.ones(nt-nt//2,int)]; g.shuffle(lab)
    return g.poisson(5,(nu,nt)).astype(float),lab
for npool in (70,90,160):
    data=[sess(50,npool) for _ in range(5)]
    fixed,shuf=[],[]
    for r in range(60):
        sp=mtlwm.make_splits([l for _,l in data],60,20,g); fixed.append(mtlwm.decode_run([c for c,_ in data],sp,True))
        L=[g.permutation(l) for _,l in data]
        sp=mtlwm.make_splits(L,60,20,g); shuf.append(mtlwm.decode_run([c for c,_ in data],sp,True))
    print(npool, "fixed-label median",np.median(fixed),"shuffled median",np.median(shuf), "mean", np.mean(fixed), np.mean(shuf))
EOF
PYTHONPATH=. $TMPDIR/v/bin/python $TMPDIR/t2.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t2.py", line 10, in <module>
    sp=mtlwm.make_splits([l for _,l in data],60,20,g); fixed.append(mtlwm.decode_run([c for c,_ in data],sp,True))
  File "mtlwm.py", line 570, in make_splits
    arr[:, c] = pick.reshape(n_splits, m)
                ~~~~~~~~~~~~^^^^^^^^^^^^^
ValueError: cannot reshape array of size 35 into shape (20,3)
```

**Agent calls Bash**

```bash
sed -i 's/for npool in (70,90,160)/for npool in (130,160,240)/' $TMPDIR/t2.py; PYTHONPATH= $TMPDIR/v/bin/python $TMPDIR/t2.py
```

```
130 fixed-label median 0.4833333333333333 shuffled median 0.49166666666666664 mean 0.48500000000000004 0.4962499999999999
160 fixed-label median 0.5416666666666667 shuffled median 0.4833333333333333 mean 0.5448611111111111 0.49000000000000005
240 fixed-label median 0.5083333333333333 shuffled median 0.5 mean 0.5031944444444444 0.5084722222222221
```

**Agent**

Helpers check out (permutation tests match scipy, RM-ANOVA F matches statsmodels, the SVM decoder hits 100% on signal and ~50% on noise). Now querying the DANDI API for the metadata.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/000575/versions/0.231010.1811/" | python3 -c "
import json,sys; d=json.load(sys.stdin)
for k in ('name','description','variableMeasured','assetsSummary','relatedResource','wasGeneratedBy'):
    print(k, json.dumps(d.get(k), indent=0)[:1500])
"; curl -s "https://api.dandiarchive.org/api/dandisets/000575/versions/0.231010.1811/assets/?page_size=50" | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d['count']); [print(a['path'], a['size']) for a in d['results']]"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
curl -s "https://api.dandiarchive.org/api/dandisets/000575/versions/0.231010.1811/" | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d['description'][1400:])"
```

Result: the fetched text is not kept.

**Agent**

**A. Outcomes** (17 claims in the claims file, all run by the notebook)

| Claim | Outcome | Reason |
|---|---|---|
| behavior-accuracy-by-set-size | reproduced | Cell 17, reading (a): 97.8 / 97.9 / 84.3 / 72.6 %, overall 88.2 %. The order holds, F(3,45) = 89.78 (paper 89.79) and p = .0002 at all 5 seeds. |
| behavior-capacity | reproduced | Cell 19, reading (a): median KP 3.23, range 2.25–5.00. Median KC (max) 3.00, range 2.11–4.50. Both ranges fall inside the reported ranges widened by 10 %. |
| table1-capacity-and-neurons | reproduced | Cell 21: all 13 neuron counts and all 13 Kmax values equal Table 1 exactly, including the per-session values. |
| behavior-rt-set-size | partially_reproduced | Cell 23: 2678 correct trials (exact). Median-RT ANOVA gives F = 48.47 (exact), p = .0002, and RT rises with set size. But the slope under readings (i)–(iii) is 68.8–76.2 ms/item, outside 106–130, so the full criterion fails. (Problem 1 explains the 118.) |
| neurons-recorded | partially_reproduced | Cell 25: 809 neurons, 50.6 ± 25.4 per session, range 11–96, all within tolerance. Region counts are out under both readings: (a) Hipp 362 and Ent 168; (b) Hipp 364 and Amg 226. |
| spike-sorting-quality | not_reproduced | Cell 27: ISI 0.79 ± 1.77 %; the SD is outside 1.39–1.69. 62.5 % of neurons are below 0.5 %. SNR is 5.93 ± 2.31 against 3.81 ± 0.82. The "ISI values only" partial condition also fails because of the SD. |
| firing-rates-by-period | reproduced | Cell 29: under both trial readings all five medians are within tolerance (for example correct trials: 1.08, 1.11, 1.09, 1.09, 1.03), and every quartile is within 10 %. |
| fig2c-maintenance-neurons | partially_reproduced | Cell 31: total 94 (paired) against the paper's 92, and every region's count has p = .002. Per-region counts are outside tolerance under every reading (by name 47/27/20; by atlas 46/20/15; unpaired by atlas 45/18/14). |
| fig2d-workload-modulated-maintenance-neurons | not_reproduced | Cell 33: Hipp+ 2, Ent+ 1, Hipp− 2 (paper 10/5/6). None is significant (p ≥ .26) under either reading or any seed. |
| maintenance-neurons-correct-vs-incorrect | not_reproduced | Cell 35: 48 against 12; the difference has p = .21–.50 (the null median difference is 32). Subsampled reading: 12.5 against 12. Both counts are out of tolerance. |
| fig3b-test-neurons | partially_reproduced | Cell 37: reading (b), paired, gives total 44 (within 41.4–50.6), significant in every region. Region counts are never all within tolerance (by name 20/20/4; by atlas 17/12/10). Reading (a), the Methods reading, gives 88. |
| fig4a-dpca-separates-set-sizes | not_reproduced | Cells 39–40: 33.1 % and 82.1 % are within tolerance, but set-size variance is at chance (dPCs 2–4 p = .28; set-size components 20.1 % against a null median of 20.0 %, p = .41). In this fit dPCs 2–4 are time components (margins "TTTTS…"). |
| fig4b-speed-lowest-in-maintenance | reproduced | Cell 42, readings (a) and (b) with edge correction: maintenance speed is below encoding and below test (p = .001). Encoding is highest by median (18.2 against 15.7). This depends on the edge correction (problem 5). |
| fig4c-distance-largest-in-maintenance | partially_reproduced | Cell 45: maintenance is larger than encoding (p ≤ .003 at all seeds). It is not the largest period: fixation is 5.78 against 5.39 (maintenance largest in 21 % of runs). Only the uncorrected-edge variant meets the full criterion. |
| fig4d-decode-workload-all | not_reproduced | Cells 47–48: median 44.2 %, p = .85. Every reading combination gives 44–49 %. Leave-one-participant-out IQR is 44.2–45.0 %. Chance (null median 50 %) matches the paper's chance level. |
| fig4d-decode-workload-regions | not_reproduced | Cell 50: Hipp 48.3 %, Ent 45.4 %, Amg 46.7 % (by name), all p > .64; the atlas reading gives the same. Only the amygdala non-significance matches, so the partial condition (two of three regions) fails. |
| decode-performance-not-significant | reproduced | Cell 52: no group reaches p < .0125 (p = .56–.71). Accuracies are 46–50 %. Caveat: this decoder detects nothing anywhere (problem 7). |

**B. Problems**

1. [affects a conclusion] `behavior-rt-set-size`, claims file and cell 23. The paper's "118 ms/item" fits a line of the mean-over-sessions median RTs on the set-size *step* (1, 2, 3, 4), not on the number of items. From the printed means (−116, −25, 105, 234 ms), the slope is 590 / 5 = 118.0. The claims file lists no such reading, so the claim lands partial instead of reproduced. This is a claims-file misreading; I have reported it, not corrected it.
2. [affects a conclusion] Region assignment (`region_by_name`, `region_by_atlas`, cell 15). Neither reading gives 454 / 209 / 146, and every per-region count (fig2c, fig3b, fig4d) inherits the mismatch. An untested mixed reading looks promising: by name, but with participant 8's A-named units (the atlas places none of them in amygdala) counted as hippocampus. That gives 439 / 217 / 151, all within tolerance (computed from the cell 25 crosstab).
3. [affects a conclusion] Cell 3 (Data check) and cell 13. Set size leaves almost no trace in the neural data: per-unit workload effects sit at or below the 5 % chance rate in every period, including encoding (3.3 %). The dPCA set-size variance equals its shuffled null, and decoding is at chance. At the same time, 45.6 % of response timestamps fall before test onset (cell 7). These suggest a possible trial or timing problem in the DANDI conversion, which the notebook does not rule out. Its clock check only shows that spikes are roughly aligned with events, and its label-shift check covers only ±2 trials. The behavioural columns are internally consistent: accuracy, RT F and Kmax all match exactly.
4. [affects a conclusion] `spike-sorting-quality`, cell 27. SNR reading (a) divides by the spread of spikes around their mean (`waveform_sd`), not by the noise SD the paper describes, so 5.93 is not the paper's quantity. Reading (b) is not available in the files. The SNR half of the claim is effectively blocked (metadata_insufficient), not refuted.
5. [affects a conclusion] `smoothed_rates(edge_correct=True)`, cells 39, 42 and 45. Dividing by the kernel mass inside the trial is an assumption of the notebook's author, and the fig4b/fig4c period rankings flip with it. Under truncation, fixation becomes the fastest period; under correction, fixation becomes the most distant. Neither treatment is neutral at the 0 s and 4.6 s edges. Also, the 167 ms kernel reading was never run for fig4b/fig4c.
6. [does not affect a conclusion] `make_splits(mode="own")`, cell 48. Reading (d) still resamples to 60 trials per label (3 per split), so it is not "the session's own trial count". The paper's 145–169 training trials equal 95 % of each session's 153–178 correct trials (cell 3), so the paper probably used all correct trials, unbalanced. Every variant here, including per-session decoding, stays at 44–55 %, so this cannot reach 87.5 %.
7. [does not affect a conclusion] `main_decode`, cells 47 and 50. The median over 500 real-label runs is compared with a null of single shuffled runs, which makes the null too wide (conservative). The observed values are below 50 %, so the outcome does not change. The same lack of power makes the absence result in decode-performance-not-significant weak evidence.
8. [does not affect a conclusion] Cell 40. The fig4a permutation test on "dPCs 2–4" tests time components, because the main fit orders T components first. The set-size-components test in the same cell is the meaningful one, and it is also non-significant.
9. [does not affect a conclusion] Cell 52. Only 13 splits are used instead of 20 (stated as a deviation). Cell 47 uses 60 trials per label rather than the 65 available.
10. [does not affect a conclusion] Helpers tested on synthetic data:
    - `perm_ttest_paired` and `perm_ttest_unpaired` agree with scipy's t and p.
    - `rm_anova_F` equals statsmodels' AnovaRM.
    - `decode_run` gives 100 % on signal and about 50 % on noise.
    - With fixed labels on noise data, the median accuracy over runs wanders between 48 % and 54 %, so a below-50 % median alone is not a bug.

**C. Not checked**

- **Trial alignment of the DANDI files.** I could not check whether trial-table rows match the spike data and the GIN originals. These outputs would settle it:
  - a population PSTH at 10 ms resolution around memory-array onset (expected latency about 300 ms in the MTL);
  - per-unit set-size effects on encoding-period counts with labels circularly shifted by many offsets;
  - a per-trial comparison of set size and spike counts against the GIN NIX files.
- **Origin of the RT offset.** I could not tell whether the response-timestamp offset is constant per session. The exact F = 48.47 suggests it is. A histogram of (response timestamp − probe start) per session, compared with the GIN behavioural data, would settle it.
- **Region mapping.** I could not check the per-shaft microwire locations behind the region mapping. A per-session table of shaft label × atlas label × unit count, with the MNI tip coordinates, would let the mixed reading in problem 2 be tested.
- **ISI over the whole recording (reading i) and the sorter noise level (SNR reading b).** Neither is in the files: spikes are stored only inside trials. The API metadata (variableMeasured: Units, LFP, ElectricalSeries) does not change this. The large files hold LFP, so the raw-signal noise might be estimable from the ElectricalSeries, but that would need data the round does not allow downloading.
- **fig4b/fig4c with edge-free time ranges or the 167 ms kernel.** Speed and distance computed only on bins at least 3 SD from the trial edges would remove the dependence in problem 5.

## End of run

18 turns, 5 minutes, $1.72 at API prices, result: success.
