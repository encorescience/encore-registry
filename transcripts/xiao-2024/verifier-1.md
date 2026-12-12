# xiao-2024 · verifier-1 · run 48476360450

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; ls docs/archives 2>/dev/null
```

```
Exit code 2
total 340
drwxr-xr-x 6 runner runner    4096 Dec 10 05:32 .
drwxr-xr-x 8 runner runner    4096 Dec 10 05:32 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 05:00 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 05:00 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 10 05:32 .claude
-rw-r--r-- 1 runner runner       0 Dec 10 05:32 .env
-rw-r--r-- 1 runner runner       0 Dec 10 05:32 .env.development
-rw-r--r-- 1 runner runner       0 Dec 10 05:32 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 10 05:32 .env.local
-rw-r--r-- 1 runner runner       0 Dec 10 05:32 .env.production
-rw-r--r-- 1 runner runner       0 Dec 10 05:32 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 10 05:32 .env.test
-rw-r--r-- 1 runner runner       0 Dec 10 05:32 .env.test.local
drwx------ 2 runner runner    4096 Dec 10 05:32 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 05:00 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 05:00 .github
-rw-r--r-- 1 runner runner       0 Dec 10 05:32 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 10 05:00 .idea
[... 22 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat xiao-2024.yaml
```

```
<persisted-output>
Output too large (49.7KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/b65afff7-1c64-46c5-8500-8b4a5d6e2400/tool-results/bwk592ns3.txt

Preview (first 2KB):
# Claims for Xiao, Sharma, Kreiman & Livingstone (2024), Nature Neuroscience, "Feature-selective
# responses in macaque visual cortex follow eye movements during natural vision",
# doi:10.1038/s41593-024-01631-5, on dandiset 000628.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
#
# Text read. The version of record: the open access JATS text from Europe PMC (PMC11156562; main
# text, figure legends, Methods, Extended Data figure legends 1 to 9, Data and Code availability).
# The Supplementary Information file (the Nature Portfolio Reporting Summary) was not provided; no
# result rests on it. No PDF was provided and no figure page was opened; no number below is read
# from a figure.
#
# Code read. https://github.com/willwx/free_viewing at commit 8b0c4af8e93d2855696dd46644ba107660038ae3
# (2025-03-12). It holds per-session analysis notebooks (Analysis/script_*.ipynb, run with
# papermill), postprocessing of per-neuron latency and RF estimates (Postprocessing/), shared
# routines (lib/, notably self_consistency.py, stats_utils.py, summary_utils.py), precomputed
[... 11 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "xiao-2024.yaml"
}
```

```
1	# Claims for Xiao, Sharma, Kreiman & Livingstone (2024), Nature Neuroscience, "Feature-selective
2	# responses in macaque visual cortex follow eye movements during natural vision",
3	# doi:10.1038/s41593-024-01631-5, on dandiset 000628.
4	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-09,
5	# protocol pilot-20 as stated in docs/protocol.md (Reader, steps 1 to 4).
6	#
7	# Text read. The version of record: the open access JATS text from Europe PMC (PMC11156562; main
8	# text, figure legends, Methods, Extended Data figure legends 1 to 9, Data and Code availability).
9	# The Supplementary Information file (the Nature Portfolio Reporting Summary) was not provided; no
10	# result rests on it. No PDF was provided and no figure page was opened; no number below is read
11	# from a figure.
12	#
13	# Code read. https://github.com/willwx/free_viewing at commit 8b0c4af8e93d2855696dd46644ba107660038ae3
14	# (2025-03-12). It holds per-session analysis notebooks (Analysis/script_*.ipynb, run with
15	# papermill), postprocessing of per-neuron latency and RF estimates (Postprocessing/), shared
16	# routines (lib/, notably self_consistency.py, stats_utils.py, summary_utils.py), precomputed
17	# tables (db/: per-unit latency and RF, unit lists, array regions, eye-tracker lags, face ROIs per
18	# image) and one summary notebook per figure panel (Summary/). Its test_data folder holds dataset
19	# files; they were not opened.
20	#
[... 800 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_xiao_2024.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text'])[:6000])
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain'])[:6000])
            if 'image/png' in d: print('[image]')
        if o.get('output_type')=='error': print('ERR',o['ename'],o['evalue'])
" > $TMPDIR/nb.txt; wc -l $TMPDIR/nb.txt
```

```
1015 /tmp/claude-1001/nb.txt
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt"
}
```

```
1	==================== 0 markdown
2	# Xiao, Sharma, Kreiman & Livingstone (2024) on DANDI:000628
3	
4	Paper: "Feature-selective responses in macaque visual cortex follow eye movements during natural
5	vision", Nature Neuroscience (2024), doi:10.1038/s41593-024-01631-5.
6	
7	Dataset: [DANDI:000628](https://dandiarchive.org/dandiset/000628/0.240501.1912), version
8	0.240501.1912. The paper cites the dandiset without a version. Five versions are published
9	(0.230912.0201, 0.230922.1642, 0.240428.2041, 0.240501.1912 and the draft); all hold the same 2,037
10	assets and 52,741,296,155 bytes. The most recent published version is pinned, as the protocol asks
11	when the paper cites none; no earlier version matches the claims file better, since their contents
12	have the same size and asset count (printed below).
13	
14	Claims: `claims/xiao-2024.yaml`, written from the version of record (open access text, PMC11156562)
15	and the paper's code (https://github.com/willwx/free_viewing at commit 8b0c4af). The claim
16	`code-db-link` was added by this attempt (protocol, author step 1.4).
17	
18	The files are streamed from the archive; nothing is downloaded to disk. Each session has three
19	files: spike rasters (`<ses>.nwb`), presentations, trials and ClusterFix fixations
20	(`<ses>_image.nwb`), and raw eye traces (`<ses>_behavior.nwb`, not used: the fixations are given).
[... 761 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 782
}
```

```
782	==================== 34 code
783	for ucol in ("u_methods", "u_code"):
784	    V = U[U[ucol]].copy()
785	    V["vs"] = X.bky(V.p_perm.values, 0.01) & (V.rsc >= 0.1)
786	    W = V[V.vs]
787	    higher = (W.rsc > W.rsame).mean() * 100
788	    sig_all = (X.bky(V.p_diff.values, 0.01) & V.vs).sum() / V.vs.sum() * 100
789	    sig_vs = X.bky(W.p_diff.values, 0.01).mean() * 100
790	    print(f"{ucol}: {V.vs.sum()} selective; return > same image {higher:.1f}%; significant (FDR over all units) "
791	          f"{sig_all:.1f}%; (FDR over the selective units) {sig_vs:.1f}%")
792	    print("   by monkey, % higher:", (W.rsc > W.rsame).groupby(W.Subject).mean().mul(100).round(1).to_dict())
793	--OUT--
794	u_methods: 26261 selective; return > same image 96.4%; significant (FDR over all units) 66.1%; (FDR over the selective units) 75.6%
795	   by monkey, % higher: {'An': 98.6, 'Bf': 84.4, 'Bo': 98.2, 'Fr': 98.8, 'Lo': 95.2, 'Na': 92.7, 'Oc': 97.9, 'Ot': 86.9, 'Pa': 98.2, 'Re': 93.2, 'Sw': 96.0, 'Ve': 95.1, 'Ye': 99.4}
796	u_code: 27024 selective; return > same image 96.0%; significant (FDR over all units) 65.2%; (FDR over the selective units) 74.5%
797	   by monkey, % higher: {'An': 98.6, 'Bf': 81.3, 'Bo': 97.9, 'Fr': 98.8, 'Lo': 94.9, 'Na': 92.2, 'Oc': 97.8, 'Ot': 84.9, 'Pa': 98.0, 'Re': 92.9, 'Sw': 95.9, 'Ve': 94.5, 'Ye': 99.2}
798	
799	==================== 35 markdown
800	## fig3e-example-neuron
801	
[... 215 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "xiao2024.py"
}
```

```
1	"""Loading and per-session measures for Xiao, Sharma, Kreiman & Livingstone (2024) on DANDI:000628.
2	
3	The dandiset holds three NWB files per session: `<ses>.nwb` (spike rasters at 1 ms, one column
4	per unit, with unit names only), `<ses>_image.nwb` (presentations, trials, ClusterFix fixations
5	and saccades, image file names, image size) and `<ses>_behavior.nwb` (raw eye traces, not used).
6	Files are streamed from the archive with remfile and h5py at the pinned version.
7	
8	Where each parameter comes from (C = the claims file, which cites the paper or its code;
9	P = the paper or its code, cited here; A = an assumption; S = a standard choice that cannot
10	change a result):
11	
12	- Eye-tracker lag subtracted from fixation times, per rig and tracker (C, shared method F; the
13	  code's db/sess_rig_info.csv and db/rig_eye_latency.csv; script_0a).
14	- Fixations in presentations, zeroth fixation clipped to onset (C, F; script_0a).
15	- Selected fixations: duration >= 100 ms, inside the image, >= 500 ms from the recording's ends
16	  (C, F; script_0c).
17	- Unit stability, first against second half (Methods, main) and second half against the whole
18	  session (script_0a, variant); threshold 50% (C, U).
19	- Response window: 200 ms from the unit's latency, latency lower-bounded at 40 ms (C, V and L;
20	  script_2d). Latency from the code's db/per_unit_latency-fix_on.csv.gz (C, L reading b) or from
[... 621 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; grep -n -i -E "Extended Data Fig. 2|zeroth fixations only|nonzeroth|returned to baseline|95.7|60.7|0.25 dva|eight and seven|differing by|second half" *.txt | cut -c1-600
```

```
31:We recorded extracellular single- and multi-unit activity (hereafter, neurons) using chronically implanted multielectrode arrays. The recordings spanned six visual areas: V1, V2, V4 and the posterior, central and anterior divisions of IT (PIT, CIT and AIT). Most data were collected in CIT and AIT (eight and seven monkeys; neuron and monkey numbers included are noted per plot; see the Methods for detailed inclusion criteria), followed by V4 (three monkeys), V1 (two), V2 and PIT (one each). Ventral visual neurons were generally more active during image presentations ( Fig. 1f , g ): mean firi
37:Face-selective neurons responded according to whether fixations placed RFs on a face or not. a , Fixations were categorized as face or nonface per neuron based on RF overlap with face ROIs, here illustrated for a foveal RF 5 dva in diameter for the same image as in Fig. 1b . The two dark-shaded areas indicate face ROIs; dots, fixations; colors, categories (orange, face; blue, nonface). b , Neuronal face selectivity was quantified by an index (FSI) and compared between zeroth and nonzeroth fixations (respectively, x and y axes). Each dot corresponds to a neuron. The top and right subplots sh
41:a , Fixations were categorized as face or nonface per neuron based on RF overlap with face ROIs, here illustrated for a foveal RF 5 dva in diameter for the same image as in Fig. 1b . The two dark-shaded areas indicate face ROIs; dots, fixations; colors, categories (orange, face; blue, nonface). b , Neuronal face selectivity was quantified by an index (FSI) and compared between zeroth and nonzeroth fixations (respectively, x and y axes). Each dot corresponds to a neuron. The top and right subplots show marginal distributions. Neurons colored dark red had significantly different FSI between z
43:Parafoveally previewing a stimulus before fixating it leads to better perception, both during reading and specifically for faces 33 – 35 . Therefore, we asked whether face neurons were more sele
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n 247p *.txt; echo; sed -n 31p *.txt | cut -c600-1500; grep -n -i -E "Fig. 1g|Figure 1g|g , " *.txt | cut -c1-400 | head
```

```
a , Return-fixation self-consistency was calculated separately for fixation pairs within a presentation or between two presentations. Lines and shading indicate the mean and its bootstrap 95% CI; horizontal bars, time bins with significantly higher self-consistency for current than previous return fixations (purple) or vice versa (green; p < 0.01, one-tailed permutation test, FDR-corrected), separately for within-presentation and between-presentation types (open and filled bars, respectively). b, c , Return-fixation self-consistency ( b ) and same-image self-consistency ( c ) separately for zeroth fixations ( x axis) or non-zeroth fixations ( y axis). Each dot indicates a neuron, showing 5,000 examples; dashed line, identity; top and right subplots, marginal distributions across neurons (numbers indicated as n values). The self-consistency was correlated between zeroth and nonzeroth fixations ( r = 0.28. 0.35) and slightly lower for non-zeroth fixations (difference = 0.03, 0.08; P < 10 −156 , P ≈ 0, Wilcoxon signed-rank test, uncorrected), consistent with Fig. 4c .

 rates (FRs) increased following image onset, remained elevated as the monkey explored the image and returned to baseline after image offset.
25:Overview ofthe free-viewing experiment. a , Monkeys freely viewed images presented in a random sequence. A fixation dot was displayed before some image presentations. b , The gaze trajectory in an example presentation. The inset shows gaze trajectories for the same image across repeat presentations in one experimental session. Colors indicate different presentations; dots, fixations. c - e , Di
29:a , Monkeys freely viewed images presented in a random sequence. A fixation dot was displayed before some image presentations. b , The gaze trajectory in an example presentation. The inset shows gaze trajectories for the same image across repeat presentations in one experimental session. Colors indicate different presentations; dots, fixations. c - e , Distributions of
[... 6 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/000628/versions/0.240501.1912/" | python3 -c "
import json,sys; d=json.load(sys.stdin)
for k in ('name','assetsSummary','description'): print(k, json.dumps(d.get(k))[:1500])
"; curl -s "https://api.dandiarchive.org/api/dandisets/000628/versions/0.240501.1912/assets/?page_size=5" | python3 -c "
import json,sys; d=json.load(sys.stdin); print(d['count']); a=d['results'][0]; print(a)"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.dandiarchive.org/api/dandisets/000628/versions/0.240501.1912/assets/381639df-d423-4b67-b441-da2561246e91/" | python3 -c "
import json,sys; d=json.load(sys.stdin); print(json.dumps({k:d[k] for k in d if k not in ('digest',)},indent=0)[:3000])"; curl -s "https://api.dandiarchive.org/api/dandisets/000628/versions/0.240501.1912/assets/?page_size=1000&glob=*" | python3 -c "
import json,sys,collections; d=json.load(sys.stdin); print(d['count'], collections.Counter(a['path'].rsplit('.',1)[-1] for a in d['results']))"
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd  python3 -c "
import numpy as np, pandas as pd, xiao2024 as X
rng=np.random.default_rng(0)
# return_pairs
im=np.array([0,0,1,0,1]); pos=np.array([[0,0],[0.5,0],[3,3],[5,0],[3.2,3]])
print(X.return_pairs(im,pos,1.0))
print(len(X.return_pairs(im,np.zeros_like(pos),1.0)))
# window_rates
cs=np.concatenate([[0],np.cumsum(np.r_[np.zeros(100),np.ones(100),np.zeros(100)])]); print(X.window_rates(cs,np.array([100,150,0]),100))
# hier_perm null calibration
g=np.repeat(['a','b','c'],[50,80,30]); 
ps=[X.hier_perm(rng.normal(size=(1,160)),g,rng,1000,'greater')[0] for _ in range(300)]; print('null P<0.05 frac',np.mean(np.array(ps)<0.05))
# perm_p_rsc null
R=rng.normal(size=(400,200)); pairs=np.array([rng.permutation(400)[:300],rng.permutation(400)[:300]]).T
p=X.perm_p_rsc(R,pairs,rng,200); print('perm rsc null frac<0.05',np.mean(p<0.05))
# with signal
p2=X.perm_p_diff(R,pairs[:150],pairs[150:],rng,200); print('perm diff null frac<0.05',np.mean(p2<0.05))
print(X.presentation_duration(pd.DataFrame({'t0':[0,2,4,6.],'t1':[1.5,3.52,5.48,6.2]})))
print(X.exclude_rare(np.array(['a']*100+['b']*4+['c']*90), np.array(['x']*194)).sum())
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, pandas as pd, xiao2024 as X
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls ~/.venv* /opt 2>/dev/null | head; which -a python3 python uv pip 2>/dev/null; pip install --quiet numpy pandas scipy statsmodels h5py remfile requests 2>&1 | tail -2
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
pipelinesagent-cache
pipx
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
/usr/bin/pip
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -m venv $TMPDIR/v && $TMPDIR/v/bin/pip install --quiet numpy pandas scipy statsmodels h5py remfile requests 2>&1 | tail -2; $TMPDIR/v/bin/python -c "import numpy, statsmodels; print('ok')"
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3
[notice] To update, run: /tmp/claude-1001/v/bin/python3 -m pip install --upgrade pip
ok
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -c "
import numpy as np, pandas as pd, xiao2024 as X
rng=np.random.default_rng(0)
im=np.array([0,0,1,0,1]); pos=np.array([[0,0],[0.5,0],[3,3],[5,0],[3.2,3]])
print(X.return_pairs(im,pos,1.0).tolist(), len(X.return_pairs(im,np.zeros_like(pos),1.0)))
cs=np.concatenate([[0],np.cumsum(np.r_[np.zeros(100),np.ones(100),np.zeros(100)])]); print(X.window_rates(cs,np.array([100,150,0]),100))
g=np.repeat(['a','b','c'],[50,80,30])
ps=[X.hier_perm(rng.normal(size=(1,160)),g,rng,1000,'greater')[0] for _ in range(300)]; print('hier_perm null P<0.05',np.mean(np.array(ps)<0.05))
ps=[X.hier_perm(rng.normal(size=(1,160))+0.3,g,rng,1000,'greater')[0] for _ in range(20)]; print('hier_perm signal P',np.max(ps))
R=rng.normal(size=(400,200)); pairs=np.array([rng.permutation(400)[:300],rng.permutation(400)[:300]]).T
p=X.perm_p_rsc(R,pairs,rng,200); print('perm rsc null <0.05',np.mean(p<0.05))
p2=X.perm_p_diff(R,pairs[:150],pairs[150:],rng,200); print('perm diff null <0.05',np.mean(p2<0.05))
# signal for perm_p_rsc
Rs=R.copy(); Rs[pairs[:,1]]=Rs[pairs[:,0]]*0.5+rng.normal(size=(300,200)); print('perm rsc signal', np.mean(X.perm_p_rsc(Rs,pairs,rng,200)<0.05), X.pair_r(Rs,pairs).mean())
print(X.presentation_duration(pd.DataFrame({'t0':[0,2,4,6.],'t1':[1.5,3.52,5.48,6.2]})))
print(X.exclude_rare(np.array(['a']*100+['b']*4+['c']*90), np.array(['x']*194)).sum())
print(X.bky(np.r_[np.full(50,1e-4),rng.uniform(size=950)],0.01).sum())
"
```

```
[[0, 1], [2, 4]] 4
[1000.  500.    0.]
hier_perm null P<0.05 0.03666666666666667
hier_perm signal P 0.14
perm rsc null <0.05 0.055
perm diff null <0.05 0.05
perm rsc signal 0.57 0.1012567923051953
1500.0
190
51
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -c "
import numpy as np, xiao2024 as X
rng=np.random.default_rng(1)
g=np.repeat(['a','b','c'],[50,80,30])
ps=[X.hier_perm(rng.normal(size=(1,160))+0.3,g,rng,1000,'greater')[0] for _ in range(20)]; print(np.round(ps,4))
d=rng.normal(size=(3,160))+np.array([[0.3],[0],[-0.3]]); print(X.hier_perm(d,g,rng,2000,None))
"
```

```
[0.012 0.002 0.001 0.001 0.001 0.001 0.01  0.001 0.001 0.001 0.001 0.005
 0.001 0.003 0.001 0.001 0.001 0.001 0.001 0.001]
{'greater': array([4.99750125e-04, 9.40500000e-01, 9.60000000e-01]), 'less': array([1.    , 0.0595, 0.04  ]), 'both': array([0.0005, 0.1135, 0.079 ])}
```

**Agent**

**A. Outcomes**

The claims file has 29 claims. The notebook tests 13 and treats 16 as blocked.

| Claim | Outcome | Reason |
|---|---|---|
| code-db-link | reproduced | Cell 18: all 679 sessions match, and 100% of the code's units are found. The code's stability rule run here gives exactly db/units.csv.gz (symmetric difference 0). 98.8% of the code's visually selective units are selected here, against a bar of 90%. Caveat: 19 sessions are matched by time order alone (cell 15). |
| dataset-scale | reproduced | Cell 20: 679 sessions, 13 monkeys, 883.4 h. Fixations overlapping a presentation number 4,564,838, inside 4.6M ± 0.46M. The other two counts fall outside: 6.57M (all fixations in the files) and 3.72M (after selection F). The criterion allows either a before-F or an after-F count. |
| areas-per-monkey | not_reproduced | The main reading cannot run: I confirmed the asset metadata has no anatomy or electrode location. The variant, using the code's region table, gives CIT 9 and AIT 8 monkeys against the paper's 8 and 7, and the criterion requires an exact match (cell 22). The code's array table gives the same 9 and 8. |
| presentation-design | reproduced | Cell 24: 418 sessions have a modal duration of 1.5 s (410 ± 41), and 487 have 16 × 16 dva images (487 ± 48.7). The ranges also match. |
| fig1cde-eye-movements | reproduced | Cell 26, across monkeys: fixation 275.8 ± 48.5 ms, saccade 49.7 ± 4.7 ms, saccade size 5.42 ± 0.93 dva. All are within tolerance, including the s.d. of fixation duration. |
| fig1g-fr-follows-presentation | not_reproduced | Cell 28: the rule holds only in V2 and PIT. In V4, CIT and AIT the bootstrap CIs over monkeys for the pre-onset and presentation windows overlap. In V1 the rate after offset (0.871) is above the presentation rate (0.811). The point estimates rise in every area, so the failure comes mostly from the criterion's strict rule that the CIs must not overlap. |
| fig2b-face-neurons, fig2b-fsi-correlated, fig2b-few-fsi-differ, fig2e-face-responses-follow-fixation, fig2e-face-adaptation, ed1-large-saccades, fig5f-no-individual-face-prediction | blocked (other: not run in the time limit) | Not a data limit. The archive holds the rasters, ClusterFix fixations and saccades, and image names per presentation. The face ROIs and RF table are code-repo inputs the claims file allows. All of it could be tested. |
| fig3b-visually-selective | reproduced | Cell 31: with the code's U, 66,745 units and 27,024 selective (40.5% of units after U, 40.7% of valid units). With the Methods' U, 63,734 and 26,261 (41.2%). All are within tolerance, and the result is stable across seeds (cell 32). Latency reading (a) was not run. |
| fig3c-gaze-specific | reproduced | Cell 34: 96.4% (Methods U) or 96.0% (code U) have return above same-image self-consistency, against 95.7 ± 9.6. 66.1% or 65.2% are significant with FDR over all units, against 60.7 ± 6.07. Both significant fractions are close to the 66.77 upper bound, and they come from 1,000 permutations (problem 1). |
| fig3e-example-neuron | reproduced | Cell 36, plain pairs: 0.562, 0.281, 0.594 and 0.341, all within tolerance and stable over four seeds. Decorrelated pairs fail (0.135 against 0.29), but the criterion accepts either. |
| fig3h-gaze-specific-dynamics | reproduced | Cell 38: every area has significant current-above-previous bins after onset (6 to 13) and previous-above-current bins before onset (4 to 15). The two-sided variant gives the same, and the result is stable over seeds (cell 39). |
| ed2a-within-between | reproduced | Cell 41, pooled reading: within and between pairs each have 13 bins after onset and 15 before. Per area, PIT between-presentation has 0 significant bins, so only the pooled reading holds. |
| ed2bc-zeroth-vs-nonzeroth | partially_reproduced | Cell 43, return: r 0.289, mean difference 0.030, P = 2.7e-178, all pass. Same-image: mean difference 0.077 and P = 0 pass, but r = 0.272 is outside 0.35 ± 0.035. The criterion requires both r values. |
| fig4a-spatial-precision | partially_reproduced | Cell 45: in V1 and PIT the 0.5 dva value is the highest, not the 0.25 dva value (0.205 against 0.200, and 0.289 against 0.287). No rise exceeds the m.a.d. in any area. This meets the criterion's "holds down to 0.5 dva only". |
| fig4c-no-integration | blocked (other: time) | Testable from the archive: presentation and fixation times, positions and rasters are all there. |
| fig5ab-latency, fig5c-fixation-faster-than-image | blocked (other: time) | Re-estimating latency is heavy compute but needs only archive data. Nothing is missing. |
| fig5hi-no-individual-feature-prediction | blocked (other: time) | Testable from the archive. |
| fig6b-models-predict-free-viewing, fig6d-example-rf, fig6f-rf-follows-saccade, fig7d-no-expansion-limited-prediction, ed9b-well-fit-prediction | blocked (too_large / other: compute; images outside the archive) | I confirmed the 2,037 assets are all NWB and the stimulus templates are empty references (`external_file`, data shape (0,0,0)). The images are only on OSF, which the claims file allows. Nothing in these claims can be tested from the archive alone. |

**B. Problems**

1. [does not affect a conclusion] Cell 7 / `run_all`, `perm_p_rsc`, `perm_p_diff`: the per-unit tests use 1,000 permutations, where the claims file and the code use 10,000. The notebook states this but does not justify it. It coarsens P to a floor of 1/1001 before the BKY step. fig3c's significant fractions (66.1% and 65.2%) are within 0.7 to 1.6 points of the tolerance edge, so the outcome there is fragile.
2. [could affect a conclusion] Cell 43 / `process_session`, ED 2b,c: "nonzeroth" is taken as all fixations with ord ≥ 1. No reading of script_2d `ifix_sel 1` is checked; it might mean only the first nonzeroth fixation. No minimum pair count is applied, and no pairs-per-unit output is shown. Zeroth-only same-image pairs are few per unit, which would attenuate r across units. This could explain the failing 0.272.
3. [does not affect a conclusion] Cells 31 and 34: latency reading (a), re-estimation, is not run for fig3b and downstream claims. Reading (b) is the paper's own output table. Reading (c), the region defaults, gives similar counts (26,607), which supports robustness.
4. [does not affect a conclusion] `TC_TIMES` (cells 38 and 41): only the Methods time-course reading (50-ms bins in 25-ms steps) is run. Claim fig3h asks for both readings of T; the code's 10-ms moving average is not run. The main reading passes.
5. [does not affect a conclusion] `process_session`: the raster `starting_time` is never read. Spike row 0 is assumed to be t = 0 on the behaviour clock. The clock checks in cell 12 support this for most sessions, but the 12 sessions where no check passed are still included.
6. [does not affect a conclusion] `fixation_table` / `select_fixations`: presentation `position` has no unit (cell 14), and it is subtracted from fixation positions in dva without checking its values.
7. [does not affect a conclusion] Cell 26: 877 saccades longer than 100 dva (the largest 15,497 dva, for example in Pa210217) are kept in the saccade-size means. By my bound, the shift in the cross-monkey mean is at most about 0.3 dva, which stays inside tolerance. The notebook does not test it.
8. [does not affect a conclusion] `process_session`, `u_methods`: "more than 50% different" is implemented as h2/h1 in [0.5, 1.5] without being stated as an assumption. Both U readings give the same outcomes.
9. [does not affect a conclusion] Cell 28, fig1g: the claims file's rule of non-overlapping marginal CIs ignores that the bootstrap is paired across windows. The pre-onset window may include the fixation-dot period. Neither point is a notebook error. Cell 29's plot omits `exclude_rare`.
10. [does not affect a conclusion] `map_code_sessions`: for the 19 sessions matched by time order, same-day latency and lag tables could be swapped without detection.
11. [does not affect a conclusion] Cell 20: the notebook labels fixations overlapping a presentation as "before selection F". The count of everything in the files is 6.57M. The paper's "fixations on … images" supports the notebook's choice.
12. Helper tests on synthetic inputs gave correct results: `return_pairs`, `window_rates`, `presentation_duration`, `exclude_rare` and `bky`. The null rejection rates of `hier_perm`, `perm_p_rsc` and `perm_p_diff` at P < 0.05 were 0.037 to 0.055, so they are calibrated.

**C. Not checked, and the output that would settle it**

- Raster `starting_time` across sessions: print its distinct values.
- Presentation positions: print their range per session and confirm they are in dva.
- ED 2b,c: show the distribution of zeroth-only pair counts per unit, r recomputed with a minimum pair count, and the "first nonzeroth fixation only" reading.
- fig3c: the significant fraction with 10,000 permutations.
- fig1cde: saccade size per monkey after excluding fixations outside the screen.
- fig1g: the distribution of intervals from offset to the next onset, the per-monkey values, and a CI of the paired difference (presentation minus pre-onset).
- fig3h and ed2a: the code's T reading.
- areas-per-monkey: unit counts per monkey in the extra CIT and AIT monkeys, to see whether a per-plot inclusion explains 8 and 7.

## End of run

17 turns, 4 minutes, $1.55 at API prices, result: success.
