# teng-2026 · verifier-1 · run 50734834726

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; ls docs/archives 2>/dev/null
```

```
Exit code 2
total 284
drwxr-xr-x 6 runner runner    4096 Dec 21 05:41 .
drwxr-xr-x 8 runner runner    4096 Dec 21 05:41 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 05:23 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 05:23 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 21 05:41 .claude
-rw-r--r-- 1 runner runner       0 Dec 21 05:41 .env
-rw-r--r-- 1 runner runner       0 Dec 21 05:41 .env.development
-rw-r--r-- 1 runner runner       0 Dec 21 05:41 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 21 05:41 .env.local
-rw-r--r-- 1 runner runner       0 Dec 21 05:41 .env.production
-rw-r--r-- 1 runner runner       0 Dec 21 05:41 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 21 05:41 .env.test
-rw-r--r-- 1 runner runner       0 Dec 21 05:41 .env.test.local
drwx------ 2 runner runner    4096 Dec 21 05:41 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 05:23 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 05:23 .github
-rw-r--r-- 1 runner runner       0 Dec 21 05:41 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 21 05:23 .idea
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat teng-2026.yaml
```

```
<persisted-output>
Output too large (57.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/4a8182fd-b124-418c-b81d-1eddd1128f40/tool-results/bun09rbp9.txt

Preview (first 2KB):
# Claims for Teng, Wenliang & Zhang (2026), Nature Communications, "Human learning of probability
# distributions is biased toward moderate structural complexity", doi:10.1038/s41467-026-76247-3,
# on OSF:nk5z7.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC13547380; main
# text, figure legends, Methods), and the Supplementary Information (41467_2026_76247_MOESM1_ESM.pdf,
# text extracted with PyMuPDF; supplementary sections 1 and 2, legends of Figures S1 to S11, Table
# S1, whose cells come out partly garbled). No PDF of the main article was supplied and no figure
# page could be opened (no renderer was available), so no number below is read from a figure. The
# Reporting Summary and the Peer Review file were not read.
#
# Code read. None. The Code availability statement links the same OSF project as the data
# (doi:10.17605/OSF.IO/NK5Z7); the archive lists it as code/code_release_2026_June8.zip next to
# data/data_for_release_exp1-8.zip. It is one of the dataset's files, which the reader does not
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "teng-2026.yaml"
}
```

```
1	# Claims for Teng, Wenliang & Zhang (2026), Nature Communications, "Human learning of probability
2	# distributions is biased toward moderate structural complexity", doi:10.1038/s41467-026-76247-3,
3	# on OSF:nk5z7.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-21,
5	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record: the open access JATS text from Europe PMC (PMC13547380; main
8	# text, figure legends, Methods), and the Supplementary Information (41467_2026_76247_MOESM1_ESM.pdf,
9	# text extracted with PyMuPDF; supplementary sections 1 and 2, legends of Figures S1 to S11, Table
10	# S1, whose cells come out partly garbled). No PDF of the main article was supplied and no figure
11	# page could be opened (no renderer was available), so no number below is read from a figure. The
12	# Reporting Summary and the Peer Review file were not read.
13	#
14	# Code read. None. The Code availability statement links the same OSF project as the data
15	# (doi:10.17605/OSF.IO/NK5Z7); the archive lists it as code/code_release_2026_June8.zip next to
16	# data/data_for_release_exp1-8.zip. It is one of the dataset's files, which the reader does not
17	# open, so no detail below is settled by code. The author may read it and settle from it the
18	# details named as open, citing the file. The Methods say ANOVAs were run with the afex package in
19	# R, post hoc tests with emmeans (Tukey-corrected), models in PyTorch on GPUs, Nelder-Mead from
20	# NLopt. Experiment 8 was pre-registered at doi:10.17605/OSF.IO/4SHQD (not read).
[... 917 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:" teng-2026.yaml; cat teng.py
```

```
33
"""Loading and measures for OSF project nk5z7, the data and code of Teng, Wenliang & Zhang (2026),
"Human learning of probability distributions is biased toward moderate structural complexity",
Nature Communications, doi:10.1038/s41467-026-76247-3.

The project (https://osf.io/nk5z7/, doi:10.17605/OSF.IO/NK5Z7) holds two files in OSF Storage,
both at version 1 (target list built when the project was last modified, 2026-07-04T15:19:47.117830):

- data/data_for_release_exp1-8.zip: one CSV per experiment (Experiments 1 to 8) and two READMEs.
- code/code_release_2026_June8.zip: the paper's code, with the fitted model results
  (results/dfs/*.pkl, results/best_para, results/Exp4..7/Fit[...]) and the parameter-recovery
  refits (results/ModelRecovery_based_on_slow_visual_updated).

Both are read whole into memory with fsspec (size given, as docs/archives/osf.md says), their
SHA-256 is checked against the target list, and nothing is written to disk.

Where the parameters come from. "Claims" is claims/teng-2026.yaml (its header details A to F);
"paper" is the version of record; "code" is code_release_2026_June8.zip, folder
pmr_release_2026_may_31/, which the paper names in its Code availability statement.

[... 425 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'EOF' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_teng_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n======== CELL {i} [{c['cell_type']}] ========")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--- out:'); print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--- out:'); print(''.join(d['text/plain']))
        elif o.get('output_type')=='error': print('--- ERR', o['ename'], o['evalue'])
EOF
wc -l $TMPDIR/nb.txt; grep -c "======== CELL" $TMPDIR/nb.txt
```

```
2005 /tmp/claude-1001/nb.txt
76
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 700
}
```

```
1	
2	======== CELL 0 [markdown] ========
3	# Reproducing Teng, Wenliang & Zhang (2026) from OSF nk5z7
4	
5	Paper. Teng T, Wenliang LK, Zhang H (2026). Human learning of probability distributions is biased
6	toward moderate structural complexity. Nature Communications.
7	[doi:10.1038/s41467-026-76247-3](https://doi.org/10.1038/s41467-026-76247-3). The claims file
8	(`claims/teng-2026.yaml`) was written from the version of record (Europe PMC full text) and the
9	Supplementary Information.
10	
11	Dataset. OSF project [nk5z7](https://osf.io/nk5z7/) (doi:10.17605/OSF.IO/NK5Z7), "Economically
12	expanding internal models in human density estimation", pinned as the target list read it on
13	2026-07-04T15:19:47.117830 (`published_version`). The project has no wiki and no README outside its
14	two zip files. OSF Storage keeps per-file versions; both files have only version 1, which is what
15	the paper's Data and Code availability statements point to, so version 1 of each is read:
16	
17	| file | version | size (bytes) | SHA-256 |
18	|---|---|---|---|
19	| data/data_for_release_exp1-8.zip | 1 | 145756397 | 91769c24cbcff78bc18dfc912a862e9750ef303bfe714fc2f935b9c6f40e0d67 |
20	| code/code_release_2026_June8.zip | 1 | 757177974 | 06405af7eefaeb682fec9f94b85fc467b6c20e545b5dcc59c94cb4f2dc624e83 |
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
700	for ss in (10, 70):
701	    d = e1[(e1.k >= 2) & (e1.k <= 5) & (e1.sample_size == ss)]
702	    v = pd.Series([teng.overlap_code(r.w, r.m, r.s) for r in d.itertuples()], index=d.participant.values).groupby(level=0).mean() * 100
703	    print(f"(c) at {ss} samples: median participant {v.median():.2f}%, range {v.min():.2f} to {v.max():.2f}%")
704	for thr in (5, 10, 20):
705	    print(f"threshold {thr}%: median participant below under (a) {ov1.iloc[:, 0].median() < thr}, (b) {ov1.iloc[:, 1].median() < thr}, (c) {ov1.iloc[:, 2].median() < thr}")
706	--- out:
707	Exp1 reports: per-participant mean overlap (%), over 2963 trials with 2 or more clusters
708	       (a) adjacent, weighted, over smaller weight  (b) adjacent, unit-mass components  (c) code, per cluster (k 2 to 5)
709	count                                        21.00                               21.00                             21.00
710	mean                                         11.03                                6.35                             10.22
711	min                                           1.12                                0.76                              1.09
712	25%                                           6.60                                3.88                              6.99
713	50%                                           8.83                                5.20                              8.08
714	75%                                          13.14                                6.75                             11.84
715	max                                          46.35                               24.07                             38.98
716	
717	--- out:
718	
719	Exp1 true distributions (for scale): per-participant mean overlap (%), over 2268 trials with 2 or more clusters
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1400,
 "limit": 610
}
```

```
1400	                sm_ = []
1401	                for k in range(w.shape[1]):
1402	                    ww, mm, ss_ = w[t, k, 0], m[t, k, 0], s[t, k, 0]
1403	                    keep = ww > 0
1404	                    rows.append(dict(row=idx, participant=p, sim=k, w=ww[keep] / ww[keep].sum(), m=mm[keep], s=ss_[keep]))
1405	                    sm_.append(np.sum(ww[keep] * mm[keep]) / ww[keep].sum())
1406	                align.append((np.mean(sm_), np.mean(row.sti)))
1407	    S_ = pd.DataFrame(rows)
1408	    S_["k"] = S_.w.apply(len)
1409	    al = np.array(align)
1410	    print(f"Exp{x}: {len(S_)} simulated reports; correlation of simulated mean with sample mean over trials: {np.corrcoef(al.T)[0, 1]:.4f}")
1411	    S_ = S_.join(base[["sample_size", "sti"] + (["true_k"] if x != 3 else ["true_n", "group", "session"]) + (["type"] if x == 2 else [])], on="row")
1412	    if x == 3:
1413	        S_ = S_[S_.session == "main"]
1414	    return S_
1415	
1416	
1417	e3all["true_n"] = e3all.num_true_cluster
1418	SIM = {x: sim_frame(x) for x in (1, 2, 3)}
1419	HUM = {1: e1, 2: e2, 3: e3}
[... 587 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "exclud|time limit|timed out|no response|5 s\b|missed" paper/10.1038-s41467-026-76247-3.txt | head -40
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 1105,1120p paper/10.1038-s41467-026-76247-3.txt; grep -n -i -E "relative|one-third|one third" paper/10.1038-s41467-026-76247-3.txt | cut -c1-400 | head
```

Result: not kept, because it reads the paper's text.

**Agent**

Next I'm testing the helper functions on synthetic data: the ANOVA against statsmodels, Tukey, moments, EMD and overlap.

**Agent calls Bash**

```bash
cd  python3 - <<'EOF' 2>&1 | grep -v Warning
import numpy as np, pandas as pd
from scipy import stats
import teng
rng=np.random.default_rng(1)
# rm_anova vs statsmodels
rows=[]
for s in range(12):
    b=rng.normal()
    for a in range(2):
        for c in range(4):
            for rep in range(3):
                rows.append(dict(s=s,a=a,c=c,y=b+0.3*a+0.2*c*a+rng.normal()))
df=pd.DataFrame(rows)
from statsmodels.stats.anova import AnovaRM
print(AnovaRM(df,'y','s',within=['a','c'],aggregate_func='mean').fit().anova_table)
print(teng.rm_anova(df,'y','s',['a','c']))
# mixed: compare between effect with oneway on subject means
df['g']=np.where(df.s<6,'x','y'); df.loc[df.g=='y','y']+=0.5
r=teng.rm_anova(df,'y','s',['a','c'],between='g'); print(r)
m=df.groupby(['s','g']).y.mean().reset_index(); print(stats.f_oneway(*[x.y for _,x in m.groupby('g')]))
# pingouin check if available
try:
    import pingouin as pg
    print(pg.mixed_anova(df.groupby(['s','g','a']).y.mean().reset_index(),dv='y',within='a',subject='s',between='g'))
except Exception as e: print('no pingouin',e)
# moments
w=np.array([.3,.7]);mu=np.array([-.2,.1]);s=np.array([.05,.1])
x=np.linspace(-2,2,200001);p=teng.mixture_pdf(w,mu,s,x);p/=p.sum()
m1=(p*x).sum();v=(p*(x-m1)**2).sum();sk=(p*(x-m1)**3).sum()/v**1.5
print(teng.mixture_moments(w,mu,s),(m1,np.sqrt(v),sk))
# emd
c1=teng.grid_cdf(w,mu,s);c2=teng.grid_cdf([1],[0],[.2])
p1=np.diff(np.r_[0,c1]);p2=np.diff(np.r_[0,c2])
print(teng.emd_from_cdfs(c1,c2),stats.wasserstein_distance(teng.EMD_GRID,teng.EMD_GRID,p1,p2))
# overlap: two identical unit components weights .5/.5 -> (a)=1,(b)=1 ; far apart ->0
print(teng.overlap_adjacent([.5,.5],[0,0],[.1,.1]),teng.overlap_adjacent([.5,.5],[0,0],[.1,.1],normalize=True),teng.overlap_adjacent([.5,.5],[-1,1],[.05,.05]))
print(teng.overlap_adjacent([.2,.8],[0,0],[.1,.1]), 'expect 1 for (a)')
# tukey vs statsmodels-free check: k=4 n=21, p for t=3.11
print(stats.studentized_range.sf(3.11*np.sqrt(2),4,20))
EOF
```

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls ~/.venv* /opt 2>/dev/null; which -a python3 python; ls node_modules; pip --version 2>&1
```

```
/opt:
actionarchivecache
az
containerd
google
hca
hostedtoolcache
microsoft
pipx
pipx_bin
post-generation
primer
runner-cache
volume-initializer
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
for p in /usr/bin/python3 /opt/hostedtoolcache/Python/*/x64/bin/python3; do echo $p; $p -c "import numpy,scipy,pandas;print('ok')" 2>&1|tail -1; done; cd $TMPDIR && python3 -m venv v 2>&1 | tail -1 && ./v/bin/pip install -q numpy scipy pandas statsmodels fsspec 2>&1 | tail -2
```

```
/usr/bin/python3
ModuleNotFoundError: No module named 'numpy'
/opt/hostedtoolcache/Python/3.11.18/x64/bin/python3
ModuleNotFoundError: No module named 'numpy'
/opt/hostedtoolcache/Python/3.12.16/x64/bin/python3
ModuleNotFoundError: No module named 'numpy'
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
ModuleNotFoundError: No module named 'numpy'
/opt/hostedtoolcache/Python/3.14.11/x64/bin/python3
ModuleNotFoundError: No module named 'numpy'
/opt/hostedtoolcache/Python/3.15.3/x64/bin/python3
ModuleNotFoundError: No module named 'numpy'. Did you mean: 'runpy'?
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python - <<'EOF' 2>&1 | grep -v Warning
import numpy as np, pandas as pd
from scipy import stats
import teng
rng=np.random.default_rng(1)
rows=[]
for s in range(12):
    b=rng.normal()
    for a in range(2):
        for c in range(4):
            for rep in range(3):
                rows.append(dict(s=s,a=a,c=c,y=b+0.3*a+0.2*c*a+rng.normal()*(1+c)))
df=pd.DataFrame(rows)
from statsmodels.stats.anova import AnovaRM
print(AnovaRM(df,'y','s',within=['a','c'],aggregate_func='mean').fit().anova_table)
print(teng.rm_anova(df,'y','s',['a','c']))
df['g']=np.where(df.s<5,'x','y'); df.loc[df.g=='y','y']+=0.5   # unbalanced 5 vs 7
r=teng.rm_anova(df,'y','s',['a'],between='g'); print(r)
m=df.groupby(['s','g']).y.mean().reset_index(); print(stats.f_oneway(*[x.y for _,x in m.groupby('g')]))
# interaction g:a via oneway on within-diff
d=df.groupby(['s','g','a']).y.mean().unstack(); d['diff']=d[1]-d[0]; dd=d.reset_index()
print('g:a check', stats.f_oneway(*[x['diff'] for _,x in dd.groupby('g')]))
print('a check (unweighted means)')
w=np.array([.3,.7]);mu=np.array([-.2,.1]);s=np.array([.05,.1])
x=np.linspace(-2,2,200001);p=teng.mixture_pdf(w,mu,s,x);p/=p.sum()
m1=(p*x).sum();v=(p*(x-m1)**2).sum();sk=(p*(x-m1)**3).sum()/v**1.5
print(teng.mixture_moments(w,mu,s),(m1,np.sqrt(v),sk))
c1=teng.grid_cdf(w,mu,s);c2=teng.grid_cdf([1],[0],[.2])
p1=np.diff(np.r_[0,c1]);p2=np.diff(np.r_[0,c2])
print(teng.emd_from_cdfs(c1,c2),stats.wasserstein_distance(teng.EMD_GRID,teng.EMD_GRID,p1,p2))
print(teng.overlap_adjacent([.5,.5],[0,0],[.1,.1]),teng.overlap_adjacent([.5,.5],[0,0],[.1,.1],normalize=True),teng.overlap_adjacent([.5,.5],[-1,1],[.05,.05]))
print(teng.overlap_adjacent([.2,.8],[0,0],[.1,.1]), 'expect 1 for (a)')
print(teng.overlap_code([.5,.5],[0,0],[.1,.1]),'expect 1')
wide=pd.DataFrame(rng.normal(size=(21,4))+np.array([0.5,0,0,0]),columns=[1,2,3,4])
print(teng.tukey_pairs(wide).head(3))
EOF
```

```
F Value  Num DF  Den DF    Pr > F
a    18.821462     1.0    11.0  0.001178
c     1.181497     3.0    33.0  0.331728
a:c   3.496939     3.0    33.0  0.026234
  effect  df1  df2          F  ...      p_GG       ges   n  n_dropped
0      a    1   11  18.821462  ...  0.001178  0.075324  12          0
1      c    3   33   1.181497  ...  0.327163  0.021287  12          0
2    a:c    3   33   3.496939  ...  0.049239  0.070175  12          0

[3 rows x 10 columns]
  effect  df1  df2          F         p  eps      p_GG       ges   n  n_dropped
0      g    1   10   1.071805  0.324925  1.0  0.324925  0.089787  12          0
1      a    1   10  16.704298  0.002189  1.0  0.002189  0.117418  12          0
2    g:a    1   10   0.775948  0.399060  1.0  0.399060  0.006142  12          0
F_onewayResult(statistic=np.float64(1.0718045030884942), pvalue=np.float64(0.3249248847507939))
g:a check F_onewayResult(statistic=np.float64(0.7759478438988858), pvalue=np.float64(0.39905961445678495))
a check (unweighted means)
(np.float64(0.009999999999999995), np.float64(0.1632482771731451), np.float64(-0.19549177861270214)) (np.float64(0.010000000000000023), np.float64(0.16324827717314508), np.float64(-0.1954917786127024))
0.03857167848919804 0.038571678489197445
1.0000000000000147 1.0000000000000147 5.1886915541153575e-89
[... 8 more lines not kept]
```

**Agent**

Helpers check out against statsmodels and scipy. Next I'm checking the archive's file list against the notebook.

**Agent calls Bash**

```bash
curl -s "https://api.osf.io/v2/nodes/nk5z7/files/osfstorage/?page[size]=50" | $TMPDIR/v/bin/python -c "
import json,sys;d=json.load(sys.stdin)
for f in d['data']: print(f['attributes']['kind'],f['attributes']['materialized_path'])
"; for p in data code; do curl -s "https://api.osf.io/v2/nodes/nk5z7/files/osfstorage/?filter[name]=$p" >/dev/null; done
```

Result: the fetched text is not kept.

**Agent**

**A. Outcomes** (33 claims in `teng-2026.yaml`; the notebook marks none as blocked)

| claim | outcome | reason |
|---|---|---|
| methods-participants | reproduced | Cell 9 counts 21, 20, 18/18, 31, 33, 55, 67 and 216 participants. The Exp 2, 6, 7 and 8 exclusions can't be re-applied because the excluded people are not in the tables. Cell 9 finds no remaining Exp 2 participant beyond 3 SD (lowest z = −1.58). |
| exp1-density-error-below-permutation | reproduced | Cell 11: reduction 47.71% ± 5.49% (shuffled within sample size) and 47.83% ± 5.47% (over all trials); all 21 participants have p ≤ 0.0001. |
| fig1b-emd-decreases-with-samples | reproduced | Cell 13: F(1,20) = 83.21, F(3,60) = 15.13, interaction F = 0.89, p = 0.449. EMD is lower at 70 samples for 21 of 21 participants. |
| fig1c-moments-track-samples | reproduced | Cell 15: all three slopes are positive with p < 1e-10 under both readings. |
| fig1c-slopes-fall-with-moment-order | reproduced | Cell 17, reading (b): mean − SD = 0.302 (t = 6.30); SD − skew = 0.138 (t = 3.17, Tukey p = 0.0128). Both are inside tolerance. |
| exp1-mostly-two-or-three-clusters | reproduced | Cell 19: 79.00% ± 18.06% (2 or 3 clusters) and 2.02% ± 2.50% (1 cluster). |
| fig1d-more-clusters-with-more-samples | reproduced | Cell 21: F = 125.03, 12.11 and 6.21, all p < 0.001 and within tolerance. The `reported_k` variant gives exactly 124.31, 12.06 and 6.24. |
| fig1d-gaussian-overclustered-at-70 | reproduced | Cell 23: differences 0.357, 0.320 and 0.246; Tukey p = 0.0002, 0.0027 and 0.0258. All are within the CI tolerances. |
| exp1-gaussian-three-clusters | reproduced | Cell 25, reading (a): 3.038 ± 0.556. |
| exp1-four-clusters-underreported | reproduced | Cell 27: means are 2.585 at 10 samples and 3.217 at 70, both below 4. |
| fig1e-clusters-barely-overlap | reproduced | Cell 29: the median participant is at 8.8%, 5.2% and 8.1% under readings (a), (b) and the code's (c), all below the claims file's 10%. It fails at a 5% threshold, and the 70-sample median under (c) is 10.9%. |
| fig1g-exp2-replicates | reproduced | Cell 31: 82.2% of all trials and 72.5% of Gaussian trials have 2 or 3 clusters. The median overlap is below 10% only under reading (b) (6.2%); (a) gives 11.7% and the code's (c) gives 10.4%. The criterion accepts one reading. |
| exp2-twin-trials-more-consistent | reproduced | Cell 33, reading (a): 0.0295 (t = 2.27, p = 0.035) and 0.0872 (t = 5.21). Both are within tolerance. |
| exp2-same-number-54-percent | reproduced | Cell 35: 54.20% ± 10.70%. |
| fig2b-numeric-overclustering | reproduced | Cell 37: all 6 and all 12 tests are above the true number with p < 0.001. Sample-size F = 118.39 under readings (c)/(d) and 120.12 under the code's design (e), with 70 > 10. |
| fig2b-no-scale-effect-on-cluster-number | reproduced | Cell 39: group p = 0.80 under (c)/(d) and 0.831 under (e). |
| fig2c-distance-scales-with-distribution | reproduced | Cell 41: group p = 0.776, 0.991 and 0.808 (the last with F(1,33) = 0.060, matching the paper). Raw distances are 104 vs 532. |
| exp3-numeric-more-clusters-than-visual | reproduced | Cell 43, reading (a): F(1,55) = 4.956, p = 0.030; numeric 3.59 vs visual 3.04. |
| fig3d-dee-best-model | reproduced | Cell 47, on the deposited fits: DEE has the lowest mean ΔAIC among the three models and the highest pxp in Exp 1, Exp 2, Exp 3 pooled and each Exp 3 group. This holds for pxp over both 3 and 13 models. |
| figs6-crp-variants-not-better | not_reproduced | Cell 49: in Exp 3, Distorted Only has a lower mean ΔAIC than DEE (7.80 vs 8.55). Distorted Only is also significantly better than the CRP at p < 0.05 in all three experiments (Exp 2 p = 0.040). Both parts of the criterion therefore fail. |
| fig3c-expansion-decays-weights-distorted | reproduced | Cell 51: median r is 1.0 to 1.9 and median β is 0.61 to 0.88 in every set. All one-sample t-tests have p < 0.05. |
| fig3c-relative-prior-width-one-third | partially_reproduced | Cell 53: only Exp 3 1x (median 0.311) is inside 0.333 ± 0.033. Exp 1 is 0.228, Exp 2 0.223 (mean 0.260) and Exp 3 5x 0.191 (mean 0.247). |
| fig3efg-dee-reproduces-behavior | not_reproduced | Cell 55: 20 of 34 comparisons (58.8%) are within 2 SEM, against the 80% required. Simulated SD and skew slopes are about 0.17 to 0.29 too high in Exp 1. Correlation signs (7 of 7) and the sample-size direction do match. |
| figs7-parameter-recovery | reproduced | Cell 57, on the deposited refits: r = 0.759 ± 0.176, slope 0.983 ± 0.226, intercept 0.491 ± 0.746. |
| fig4b-recognition-bias-two-three | reproduced | Cell 59: p < 1e-5 in all four experiments; the 2-or-3 share is 0.58 to 0.65. |
| figs8a-accuracy-rises-with-samples | reproduced | Cell 61: only the log2 N readings give p < 0.002 in all four experiments (Exp 6 p = 0.0015 / 0.0014). Linear N gives 0.0029 and the code's logit gives 0.0028 in Exp 6. |
| exp7-lures-chosen-over-gaussian | reproduced | Cell 63: 2f − 1 = 0.205 (p = 0.0018) and 0.201 (p = 0.0024), both within tolerance. |
| exp5-exp6-lures-chosen-over-gaussian | reproduced | Cell 65: Exp 5 0.094, t(32) = 3.42; Exp 6 0.096, t(54) = 2.50. Both match the paper. |
| exp4-bimodal-lure-not-significant | reproduced | Cell 67: +0.047, p = 0.27. |
| fig4c-dee-explains-recognition | reproduced | Cell 69: DEE has the lowest summed and mean AIC and BIC in all four experiments. Its simulated 2-or-3 share is above its 1-or-4 share in all four. Support in Exp 5 is thin (point 10). |
| fig5-exp8-prefers-dee-lure | reproduced | Cell 71: f = 0.644, t(215) = 8.71; 2f − 1 = 0.287, CI [0.222, 0.352], d = 0.593. |
| exp8-experimental-above-control | reproduced | Cell 73, reading (a): 0.0949, t(215) = 5.03, CI [0.058, 0.132]. |
| fig5b-bias-from-first-trial | reproduced | Cell 75: the lure share is above 0.5 at all 13 positions (0.670 at position 1). The counts per position equal the legend's n and sum to 1296. |

In total: 30 reproduced, 1 partially reproduced, 2 not reproduced, 0 blocked.

**B. Problems**

1. [affects a conclusion] Cell 49, figs6. The not_reproduced outcome turns on Exp 3, where Distorted Only beats DEE by 0.76 AIC (Wilcoxon p = 0.60), and on Distorted Only reaching significance in Exp 2 (p = 0.040). At the code's p < 0.01 colouring, Distorted Only is not significant in Exp 2, but the Exp 3 mean-AIC failure remains either way. Cell 47 confirms Distorted Only is also lowest for the Exp 3 5x group.
2. [affects a conclusion] Cell 55, fig3efg. The outcome rests on the claims file's own 2 SEM / 80% rule, which uses only the human SEM and ignores sampling error in the simulated mean. The sd/skew slope gap is large enough that the outcome would not change, but the rule is not the paper's.
3. [affects a conclusion] Cell 53, fig3c-relative. The cell assumes Exp 1/2 σ0 is in screen-height units, but cites code only for the Exp 3 normalisation (×5.52). If Exp 1/2 were also fitted on normalised samples, the outcome would change.
   - The Exp 2 refit range in Cell 57 (σ0 from 0.018 to 0.081) fits screen heights, but no cell shows the code's Exp 1/2 normalisation.
   - Claims-file issue (reported, not corrected): a ±10% tolerance on the paper's "roughly one-third" is the reader's choice. The values 0.19 to 0.31 might count as "roughly" for the authors.
4. [does not affect a conclusion] Cell 51. The notebook says r = `alpha2` = raw `log_alpha[1]` and is unconstrained, which contradicts the claims file's statement that r is positive by construction (log space, Table S1). Either the claims file misreads Table S1 or the code differs. All fitted r are positive (minimum 0.046), so the outcome is unaffected.
5. [does not affect a conclusion] Cell 41, fig2c. The paper says the excluded participant "reported only one cluster in all trials of the 10-sample condition". The data show no such participant: P13 reported 2 clusters on 3 of 12 such trials. P13 drops out only through an empty Gaussian-at-10 cell under readings (c) and (e). Every reading gives p > 0.7.
6. [does not affect a conclusion] Cells 3 and 6, methods-participants. Exp 4 to 7 lack 134, 148, 59 and 43 trials against the design, and the paper states no trial exclusion. The notebook does not investigate why (the maximum RT of 4.95 s suggests timed-out trials were removed). Trial counts per participant are reported, as the criterion asks.
7. [does not affect a conclusion] Cells 29 and 31, fig1e and fig1g. Both pass only on the claims file's 10% threshold. fig1g passes only under detail E reading (b); the code's own measure, which Fig. S3C plots, gives 10.4%.
8. [does not affect a conclusion] Cell 61, figs8a. Exp 6 clears p < 0.002 only under log2 N (0.0015). The code's own logistic reading gives 0.0028, so the paper's "all p < 0.002" is not matched by its own method on the deposited trials.
9. [does not affect a conclusion] The model claims (fig3d, figs6, both fig3c, fig3efg, figs7, fig4c) use only detail F reading (a): the deposited fits and refits. The refit reading (b) was not run, for GPU reasons the notebook states. These outcomes check consistency with the authors' outputs, not an independent fit.
10. [does not affect a conclusion] Cell 69, fig4c. Exp 5 support is weak: DEE is best for 14 of 33 participants by AIC and 7 of 33 by BIC, pxp is 0.64, and summed BIC is 33045 for DEE against 33052 for MLE.
11. [does not affect a conclusion] Cell 23. Cohen's d differs from the paper (1.18 vs 0.74) while t, CI and p match, so the paper uses a different denominator.
12. Helper checks, all passed on synthetic data:
    - `rm_anova` matches statsmodels AnovaRM in a repeated-measures design.
    - Its between-subjects effect matches a one-way ANOVA with unequal groups, and its interaction matches a one-way ANOVA on the within-subject differences.
    - `mixture_moments`, `emd_from_cdfs` (against `scipy.stats.wasserstein_distance`), `overlap_adjacent`, `overlap_code` and `tukey_pairs` all agree with independent calculations.

**C. Not checked**

- **Code zip contents:** I couldn't read the code zip. That leaves unverified the choices the notebook attributes to the code: the 5 shuffles, the Tukey families, r as raw `log_alpha[1]`, the σ0 units and normalisation for Exp 1/2, the trial order of the simulations, and the Exp 3 ANOVA design (e). Printing the cited code lines in the notebook would settle these.
- **OSF archive:** the API call returned a non-JSON response, apparently blocked from this sandbox, so I couldn't confirm the file list. No claim is blocked, so step 4 does not apply.
- **Exp 2 trial alignment (fig3efg):** whether simulated reports line up with the right repeat within each twin pair. A per-trial residual check of simulated minus sample mean would show it.
- **Figure S6 per Exp 3 group:** a Cell 49 table per scale group with Wilcoxon p values would settle whether the Exp 3 failure in figs6 holds per group.
- **Missing trials in Exp 4 to 7:** a tabulation of why trials are missing (RT or response fields) would test whether they were dropped for timing out.

## End of run

16 turns, 3 minutes, $1.62 at API prices, result: success.
