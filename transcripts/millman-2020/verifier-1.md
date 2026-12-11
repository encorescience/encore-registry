# millman-2020 · verifier-1 · run 48686382730

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>/dev/null; ls docs/archives 2>/dev/null
```

```
Exit code 2
total 416
drwxr-xr-x 6 runner runner    4096 Dec 11 02:05 .
drwxr-xr-x 8 runner runner    4096 Dec 11 02:05 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 00:59 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 00:59 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 11 02:05 .claude
-rw-r--r-- 1 runner runner       0 Dec 11 02:05 .env
-rw-r--r-- 1 runner runner       0 Dec 11 02:05 .env.development
-rw-r--r-- 1 runner runner       0 Dec 11 02:05 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 11 02:05 .env.local
-rw-r--r-- 1 runner runner       0 Dec 11 02:05 .env.production
-rw-r--r-- 1 runner runner       0 Dec 11 02:05 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 11 02:05 .env.test
-rw-r--r-- 1 runner runner       0 Dec 11 02:05 .env.test.local
drwx------ 2 runner runner    4096 Dec 11 02:05 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 00:59 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 00:59 .github
-rw-r--r-- 1 runner runner       0 Dec 11 02:05 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 11 00:59 .idea
[... 24 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat millman-2020.yaml
```

```
<persisted-output>
Output too large (45.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/6e1f507f-96ac-4060-9377-566e670f4285/tool-results/bnpx1k8o7.txt

Preview (first 2KB):
# Claims for Millman, Ocker, Caldejon, Kato, Larkin, Lee, Luviano, Nayan, Nguyen, North, Seid,
# White, Lecoq, Reid, Buice & de Vries (2020), eLife 9:e55130, on dandiset 000039.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
# files; only its title and description on the archive (as recorded in papers/match/000039.yaml)
# were read.
#
# Text read: the version of record (open access), full text as served by Europe PMC (PMC7591255,
# JATS flattened): main text, Materials and methods, all figure and figure supplement legends. The
# paper has no separate supplement beyond its figure supplements, whose legends are in the text.
# No PDF was available, so values shown only inside figures (the fractions of Figure 2a, 2d and 2e,
# the p-values printed on Figure 2e, and the table Figure 1, source data 1) could not be read; no
# claim takes an expected value from them.
#
# Code read. The paper links github.com/AllenInstitute/Contrast_Analysis, archived at Software
# Heritage as swh:1:rev:c7ddda11647093e8a0173dbd2a1986ac6239c821 (commit c7ddda1, "added
[... 10 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "millman-2020.yaml"
}
```

```
1	# Claims for Millman, Ocker, Caldejon, Kato, Larkin, Lee, Luviano, Nayan, Nguyen, North, Seid,
2	# White, Lecoq, Reid, Buice & de Vries (2020), eLife 9:e55130, on dandiset 000039.
3	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-08,
4	# protocol pilot-20 as stated in docs/protocol.md. The writer did not look at the dandiset's data or
5	# files; only its title and description on the archive (as recorded in papers/match/000039.yaml)
6	# were read.
7	#
8	# Text read: the version of record (open access), full text as served by Europe PMC (PMC7591255,
9	# JATS flattened): main text, Materials and methods, all figure and figure supplement legends. The
10	# paper has no separate supplement beyond its figure supplements, whose legends are in the text.
11	# No PDF was available, so values shown only inside figures (the fractions of Figure 2a, 2d and 2e,
12	# the p-values printed on Figure 2e, and the table Figure 1, source data 1) could not be read; no
13	# claim takes an expected value from them.
14	#
15	# Code read. The paper links github.com/AllenInstitute/Contrast_Analysis, archived at Software
16	# Heritage as swh:1:rev:c7ddda11647093e8a0173dbd2a1986ac6239c821 (commit c7ddda1, "added
17	# license"). That commit holds contrast_analysis.py (Figures 1 to 3 as first numbered),
18	# contrast_metrics.py, contrast_running.py, chisq_categorical.py, contrast_utils.py and
19	# SSN_flexible_size.py. The one later commit, 2994d41 (2020-11-25, "updated to python 3.7"), adds
20	# contrast_model_selection.py (Figure 2e fits), contrast_GLM.py (Figure 4), contrast_decoder.py
[... 579 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -c "^- id:" millman-2020.yaml; grep "^- id:" millman-2020.yaml | wc -l; python3 - <<'EOF'
import json
for fn in ['reproduce_millman_2020.ipynb','ssn_model.ipynb']:
    nb=json.load(open(fn))
    out=[]
    for i,c in enumerate(nb['cells']):
        out.append(f"\n######## CELL {i} [{c['cell_type']}]\n"+''.join(c['source']))
        for o in c.get('outputs',[]):
            if 'text' in o: out.append("--- OUT:\n"+''.join(o['text']))
            elif 'data' in o:
                d=o['data']
                if 'text/plain' in d: out.append("--- OUT(data):\n"+''.join(d['text/plain'])[:5000])
                if 'image/png' in d: out.append("--- [image]")
            elif o.get('output_type')=='error': out.append("--- ERROR: "+o['ename']+o['evalue'])
    open(fn+'.txt','w').write('\n'.join(out))
    print(fn,len(nb['cells']))
EOF
wc -l *.txt
```

```
31
31
reproduce_millman_2020.ipynb 71
ssn_model.ipynb 15
  2014 reproduce_millman_2020.ipynb.txt
   368 ssn_model.ipynb.txt
  2382 total
```

**Agent calls Bash**

```bash
cd  mv *.ipynb.txt $TMPDIR/; echo $TMPDIR
```

```
/tmp/claude-1001
```

**Agent calls Read**

```json
{
 "file_path": "millman.py"
}
```

```
1	"""Loading and measures for Millman et al. (2020), eLife 9:e55130, on DANDI:000039.
2	
3	Each NWB file of the dandiset is streamed from the archive's S3 store at the pinned version
4	(VERSION). Nothing is written to disk.
5	
6	Where parameters come from:
7	- The trial response is the mean of the cell's L0 event series over the frames of the trial,
8	  from the epoch's start frame to its stop frame (claims file, shared method; paper, Results
9	  paragraph 2, "mean event magnitude per second"; code 2994d41 load_mean_sweep_events). The
10	  code reads `l0_events/true_false_events`, which holds the event magnitudes despite its name;
11	  `dff_events` holds a dense signal with negative values (see the notebook's finding cells).
12	- The epoch table's start_time and stop_time are frame indices into the imaging series, as the
13	  code uses them (load_mean_sweep_events takes int(Start) as a frame), although the table says
14	  seconds.
15	- Running trials: mean running speed over the trial frames >= 1 cm/s (Methods, Stimulus tuning
16	  conditioned on locomotion behavior).
17	- Responsiveness: the chi-square test of the Methods (Statistical test for responsiveness), with
18	  O the mean response per condition and E the grand mean per presentation, p against shuffles
19	  drawn with replacement across all presentations, p < 0.01; the code's variant sums responses
20	  per condition with E scaled to the trial count and uses 1000 shuffles (chisq_categorical.py).
[... 440 more lines not kept]
```

**Agent**

Read the claims file (31 claims) and the helper module. Now reading the main notebook.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_millman_2020.ipynb.txt",
 "limit": 700
}
```

```
1	
2	######## CELL 0 [markdown]
3	# Reproducing Millman et al. (2020) from dandiset 000039
4	
5	Paper: Millman, Ocker, Caldejon, ... Buice & de Vries (2020), "VIP interneurons in mouse primary
6	visual cortex selectively enhance responses to weak but specific stimuli", eLife 9:e55130,
7	doi:10.7554/elife.55130. The claims file (`claims/millman-2020.yaml`) was written from the version
8	of record (Europe PMC full text, PMC7591255) and the paper's code, github.com/AllenInstitute/Contrast_Analysis.
9	
10	Dataset: DANDI:000039, version 0.230223.1216, streamed from the archive. The paper cites the
11	dandiset without a version. Two versions are published, 0.210902.2328 and 0.230223.1216; both
12	hold the same 100 files (same paths and sizes, compared in the data check below), so the most recent
13	published version is pinned, as the protocol asks when the paper cites none.
14	
15	Outside inputs (`with_labels`): the code's `targeted_manifest.csv` (sessions, Cre line, area,
16	depth) and `duplicate_rois.csv` (ROIs imaged in an earlier session), read from the paper's
17	repository at commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585. The model claims (Figure 5) run the
18	paper's `SSN_flexible_size.py` at the same commit, in the notebook `ssn_model.ipynb`.
19	
20	Claims tested here and where:
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_millman_2020.ipynb.txt",
 "offset": 700,
 "limit": 700
}
```

```
700	Sst        24.7   5.7   36.3   40.4   56.4   48.9
701	Cux2        6.8  24.9    1.4 -127.4  135.4   12.5
702	Rorb      -21.6  85.1   71.8  119.7   26.1  -12.9
703	Rbp4      115.6 -92.8 -161.7  -77.2  123.1 -150.0
704	Ntsr1      75.6  13.8  -18.8   36.3  -76.1  -20.6
705	
706	
707	######## CELL 24 [code]
708	def bias_readings(vt):
709	    piv = vt.pivot(index="line", columns="contrast", values="r")
710	    ang = vt.pivot(index="line", columns="contrast", values="angle")
711	    res = {}
712	    for name, col in [("a 5%", 5), ("b 10%", 10)]:
713	        top = piv[col].idxmax()
714	        res[name] = (top, piv[col]["Vip"], ang[col]["Vip"], top == "Vip" and abs(ang[col]["Vip"]) <= 22.5)
715	    best_c = piv.idxmax(axis=1)
716	    mx = piv.max(axis=1)
717	    top = mx.idxmax()
718	    a = ang.loc["Vip", best_c["Vip"]]
719	    res["c max over contrasts"] = (top, mx["Vip"], a, top == "Vip" and abs(a) <= 22.5)
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/reproduce_millman_2020.ipynb.txt",
 "offset": 1399,
 "limit": 700
}
```

```
1399	
1400	
1401	def peak_curves(v):
1402	    i = np.arange(len(v["run"]))
1403	    return v["run"][i, v["pdir"], :], v["stat"][i, v["pdir"], :]
1404	--- OUT:
1405	('Vip', True, 'resp_m') cells 32 sessions 5 | conditions without enough trials (of 48): 0
1406	('Vip', True, 'all') cells 57 sessions 5 | conditions without enough trials (of 48): 0
1407	('Sst', True, 'resp_m') cells 63 sessions 8 | conditions without enough trials (of 48): 0
1408	('Sst', True, 'all') cells 66 sessions 8 | conditions without enough trials (of 48): 0
1409	('Sst', False, 'resp_m') cells 53 sessions 7 | conditions without enough trials (of 48): 0
1410	('Sst', False, 'all') cells 54 sessions 7 | conditions without enough trials (of 48): 0
1411	('Cux2', True, 'resp_m') cells 231 sessions 7 | conditions without enough trials (of 48): 0
1412	('Cux2', True, 'all') cells 338 sessions 7 | conditions without enough trials (of 48): 0
1413	('Rorb', True, 'resp_m') cells 448 sessions 4 | conditions without enough trials (of 48): 4
1414	('Rorb', True, 'all') cells 640 sessions 4 | conditions without enough trials (of 48): 4
1415	691862168 Vip running trials: 0.043
1416	695640480 Vip running trials: 0.607
1417	696742747 Vip running trials: 0.161
1418	697383979 Vip running trials: 0.122
[... 597 more lines not kept]
```

**Agent**

Main notebook read; now the model notebook and helper.

**Agent calls Bash**

```bash
cat /tmp/claude-1001/ssn_model.ipynb.txt; echo ======; cat ssn.py
```

```
######## CELL 0 [markdown]
# Millman et al. (2020), Figure 5: the stabilized supralinear network model

Paper: Millman et al. (2020), eLife 9:e55130, doi:10.7554/elife.55130. These claims are simulations
and use no recorded data (`data: elsewhere`). The model is the paper's `SSN_flexible_size.py` at
commit 2994d41e793a06b293a0e8fcecd6722ad2fd3585 of github.com/AllenInstitute/Contrast_Analysis,
fetched at that commit by `ssn.py` and run unchanged (see its docstring for the two NumPy shims and
where each parameter comes from). The archived commit the paper cites, c7ddda1, holds only an
earlier `run_model` with inputs 0 to 40 (claims file).

| Claim | Here |
|---|---|
| fig5c-model-reproduces-tuning | tested |
| fig5d-vip-sst-ablation-gain | tested |
| fig5e-pv-weak-sst-strong-inhibition | tested |
| fig5g-isn-transition-and-critical-weight | run; the E-E stability is not computed by the code and its formula is open (see the record) |
| fig5i-gain-enhancement-low-input | tested |
| fig5jl-pv-sst-ratio-robust | tested |

######## CELL 1 [code]
[... 435 more lines not kept]
```

**Agent**

Main and model notebooks read. Now checking specific passages in the paper (Figure 2d legend, Figure 2—supplement 1, SSN stability formula).

**Agent calls Bash**

```bash
cd paper; wc -c *.txt; grep -n -i -E "family-wise|familywise|suppressed by|suppression|Stabiliz|E-E|stability|Fourier|bifurcation|Figure 2—figure supplement 1|vector sum|uniform" 10.7554-elife.55130.txt | cut -c1-400
```

```
80914 10.7554-elife.55130.txt
9:Vasoactive intestinal peptide-expressing (VIP) interneurons in the cortex regulate feedback inhibition of pyramidal neurons through suppression of somatostatin-expressing (SST) interneurons and, reciprocally, SST neurons inhibit VIP neurons. Although VIP neuron activity in the primary visual cortex (V1) of mouse is highly correlated with locomotion, the relevance of locomotion-related VIP neuron
13:Inhibitory interneurons play a major role in establishing the dynamics of cortical microcircuits ( Roux and Buzsáki, 2015 ; Cardin, 2018 ). In the superficial layers of the cortex, vasoactive intestinal peptide-expressing (VIP) interneurons regulate feedback inhibition of pyramidal neurons through suppression of Martinotti-type somatostatin-expressing (SST) interneurons ( Pfeffer et al., 2013 )
33:We observed direction- or orientation-tuned neurons that responded preferentially either to high contrast gratings or low contrast gratings. The majority of neurons were responsive to the stimulus set ( Figure 2a ), measured as a statistically significant bias in responses depending on grating contrast and direction (bootstrapped χ 2 test, p<0.01; see Materials and methods). Substantial differe
35:Contrast and direction preferences are cell-type and layer specific. ( a ) The fraction of imaged cells that were significantly responsive to the gratings stimulus (bootstrapped χ 2 test, p<0.01). ( b ) Waterfall plots showing the response significance at each contrast and direction of all responsive cells (χ 2 test; p < 0.01) from mice of each Cre line. Each row is one neuron and neurons are o
39:( a ) The fraction of imaged cells that were significantly responsive to the gratings stimulus (bootstrapped χ 2 test, p<0.01). ( b ) Waterfall plots showing the response significance at each contrast and direction of all responsive cells (χ 2 test; p < 0.01) from mice of each Cre line. Each row is one neuron and neurons are ordered by direction preference at t
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd paper; sed -n '35p;43p;61p;99p;101p;269,275p;283,290p;305,320p' 10.7554-elife.55130.txt
```

```
Contrast and direction preferences are cell-type and layer specific. ( a ) The fraction of imaged cells that were significantly responsive to the gratings stimulus (bootstrapped χ 2 test, p<0.01). ( b ) Waterfall plots showing the response significance at each contrast and direction of all responsive cells (χ 2 test; p < 0.01) from mice of each Cre line. Each row is one neuron and neurons are ordered by direction preference at the cell’s peak contrast. The responses to each stimulus condition are normalized per neuron to be R N = ( R d , c − R b ) / ( R ¯ d , c + R b ) , where R N is the normalized response, R d , c is the mean response to a grating with direction d and contrast c , R b is the mean blank (0% contrast) response, and R ¯ d , c is the mean response to gratings across all directions and contrasts. ( c ) Radial plot of the average direction preference of cells of each Cre line at each contrast. Arrows are the vector sum of all responsive cells at a given contrast. Gray shaded region indicates a 95% confidence interval of the vector sum for a population with uniformly-distributed direction preferences, multiple comparisons corrected for the six contrasts. Scale: The distance between each pair of concentric dashed rings is 25%. N: Nasal, T: Temporal, U: Up, D: Down. ( d ) Fraction of all cells of each Cre line that are suppressed by contrast. The mean response to all grating directions at 80% contrast must be significantly below the mean blank response (bootstrapped distribution of mean response differences; family-wise type 1 error < 0.05; see Materials and methods). ( e ) Distribution of contrast response types by Cre line determined by fitting of rising sigmoid (high contrast preferring), falling sigmoid (low contrast preferring), or the product of rising and falling sigmoids (intermediate contrast preferring; not shown due to a very small percentage of neurons tuned for intermediate contrasts). P-values are shown for pairwise comparisons of the fractio
[... 34 more lines not kept]
```

**Agent**

Found a likely gap in the fig5g stability readings. Next: test helper functions on synthetic inputs and check the archive listing.

**Agent calls Bash**

```bash
cd  timeout 600 python3 - <<'EOF'
import numpy as np, pandas as pd
import millman as M
rng=np.random.default_rng(0)
# synthetic trials: 8 dirs x 6 contrasts x 15 + 30 blanks
rows=[(d,c) for d in M.DIRECTIONS for c in M.CONTRASTS for _ in range(15)]+[(np.nan,np.nan)]*30
tr=pd.DataFrame(rows,columns=["direction","contrast"]); tr["blank"]=tr.contrast.isna()
T=len(tr)
X=np.zeros((T,4))
X[:,1]=rng.exponential(0.01,T)*(rng.random(T)<0.1)   # noise cell
k=M.condition_index(tr)
X[:,2]=X[:,1]+ (k==0)*0.05                            # tuned cell
X[5,3]=0.3                                            # one event only
p=M.chisq_pvalues(X,tr,rng,n_shuffles=2000)
print("p (all-zero, noise, tuned, single event):",p)
pc=M.chisq_pvalues(X,tr,rng,n_shuffles=2000,mean_form=False)
print("code form:",pc)
# vector sum / null bound
print(M.vector_sum(np.array([1,0,0,0,0,0,0,1.])))
print("null bound n=34:",M.null_bound(34,rng), "n=231", M.null_bound(231,rng))
# selectivity
cr=np.zeros((1,8,6)); cr[0,0,0]=1
print(M.selectivity(cr,np.array([0]),np.array([0])))
EOF
```

```
Exit code 1
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls node_modules; which python3 uv pip 2>&1; ls ~/.local/bin 2>/dev/null; python3 -c "import sys;print(sys.version)"
```

```
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv
/opt/hostedtoolcache/Python/3.13.18/x64/bin/pip
3.13.18 (main, Oct 26 2026, 14:19:33) [GCC 15.2.0]
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v && . v/bin/activate && uv pip install -q numpy pandas scipy h5py remfile 2>&1 | tail -2; python -c "import numpy, scipy, pandas; print('ok')"
```

```
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd  timeout 900 $TMPDIR/v/bin/python - <<'EOF'
import numpy as np, pandas as pd
import millman as M
rng=np.random.default_rng(0)
rows=[(d,c) for d in M.DIRECTIONS for c in M.CONTRASTS for _ in range(15)]+[(np.nan,np.nan)]*30
tr=pd.DataFrame(rows,columns=["direction","contrast"]); tr["blank"]=tr.contrast.isna()
T=len(tr)
X=np.zeros((T,4))
X[:,1]=rng.exponential(0.01,T)*(rng.random(T)<0.1)
k=M.condition_index(tr)
X[:,2]=X[:,1]+ (k==0)*0.05
X[5,3]=0.3
p=M.chisq_pvalues(X,tr,rng,n_shuffles=2000)
print("p (all-zero, noise, tuned, single event):",p)
pc=M.chisq_pvalues(X,tr,rng,n_shuffles=2000,mean_form=False)
print("code form:",pc)
print(M.vector_sum(np.array([1,0,0,0,0,0,0,1.])))
print("null bound n=34:",M.null_bound(34,rng), "n=231", M.null_bound(231,rng))
cr=np.zeros((1,8,6)); cr[0,0,0]=1
print(M.selectivity(cr,np.array([0]),np.array([0])))
# blank_subtracted_percentiles: suppressed cell
Y=np.ones((T,1))*0.01; Y[np.isclose(tr.contrast,0.8)]=0
print("SbC pct:",M.blank_subtracted_percentiles(Y,tr,rng,[np.isclose(tr.contrast.fillna(0),0.8).values],n_shuffles=2000))
# _trial_means
x=np.arange(10.)
print(M._trial_means(x,np.array([0,2]),np.array([2,5])))
# G0 readings for fig5g
ns=sum(np.exp(-.5*min(d,180-d)**2/900) for d in range(180))
print("normed_sum",ns, "W00*0.08 =",0.222/ns, "coef 30*sqrt(2/pi):",0.222/ns*30*np.sqrt(2/np.pi))
I40=61.795+5.149-12.740-41.817; I80=121.591+8.018-20.992-91.918
print("I40",I40,"I80",I80)
EOF
```

```
Exit code 1
p (all-zero, noise, tuned, single event): [0.     0.416  0.     0.0075]
code form: [0.     0.4385 0.     0.252 ]
(np.float64(-22.500000000000007), np.float64(0.9238795325112867))
null bound n=34: 0.36566352271838637 n=231 0.14454508731706867
(array([1.]), array([1.]), array([1.]))
Traceback (most recent call last):
  File "<stdin>", line 22, in <module>
AttributeError: 'numpy.ndarray' object has no attribute 'values'
```

**Agent calls Bash**

```bash
cd  timeout 900 $TMPDIR/v/bin/python - <<'EOF'
import numpy as np, pandas as pd
import millman as M
rng=np.random.default_rng(0)
rows=[(d,c) for d in M.DIRECTIONS for c in M.CONTRASTS for _ in range(15)]+[(np.nan,np.nan)]*30
tr=pd.DataFrame(rows,columns=["direction","contrast"]); tr["blank"]=tr.contrast.isna()
T=len(tr)
Y=np.ones((T,1))*0.01; m=np.isclose(tr.contrast.fillna(0).values,0.8); Y[m]=0
print("SbC pct (should be ~0):",M.blank_subtracted_percentiles(Y,tr,rng,[m],n_shuffles=2000))
x=np.arange(10.)
print("trial means [0,2),[2,5):",M._trial_means(x,np.array([0,2]),np.array([2,5])))
ns=sum(np.exp(-.5*min(d,180-d)**2/900) for d in range(180))
c=0.222/ns
print("normed_sum",ns, "W00*2k =",c, "coef 30/sqrt(2pi):",c*30/np.sqrt(2*np.pi), "coef 30*sqrt(2/pi):",c*30*np.sqrt(2/np.pi))
I40=61.795+5.149-12.740-41.817; I80=121.591+8.018-20.992-91.918; I15=24.423+3.211-7.642-11.300
print("I15",I15,"I40",I40,"I80",I80, "I needed:",1/(c*30*np.sqrt(2/np.pi)))
# vip peak at 5.6 gain etc. -- check fit_contrast_models on synthetic LP cell
lc=np.repeat([5,10,20,40,60,80],15).astype(float)
resp=np.where(lc<=10,0.02,0.0)+rng.exponential(0.002,len(lc))
print(M.fit_contrast_models(resp,lc,[5,10,20,40,60,80],rng))
resp=np.where(lc>=40,0.02,0.0)+rng.exponential(0.002,len(lc))
print(M.fit_contrast_models(resp,lc,[5,10,20,40,60,80],rng))
EOF
```

```
SbC pct (should be ~0): [[0.]]
trial means [0,2),[2,5): [0.5 3. ]
normed_sum 74.9956415551222 W00*2k = 0.0029601720232878973 coef 30/sqrt(2pi): 0.0354281333205299 coef 30*sqrt(2/pi): 0.0708562666410598
I15 8.691999999999997 I40 12.387 I80 16.69899999999997 I needed: 14.113077747459528
{'LP': np.float64(6.016012013351361), 'HP': np.float64(33.861353778362414), 'BP': np.float64(21.82952157064847)}
{'LP': np.float64(54.01900063158255), 'HP': np.float64(6.012006004003003), 'BP': np.float64(8.012006004003002)}
```

**Agent**

Helpers behave as intended except the all-zero-cell case in the chi-square test. Checking the archive listing.

**Agent calls Bash**

```bash
curl -s "https://api.dandiarchive.org/api/dandisets/000039/versions/0.230223.1216/" | $TMPDIR/v/bin/python -c "import json,sys;d=json.load(sys.stdin);print(d.get('assetsSummary',{}).get('numberOfFiles'), d.get('assetsSummary',{}).get('dataStandard'), [m.get('name') for m in d.get('assetsSummary',{}).get('measurementTechnique',[])])"; curl -s "https://api.dandiarchive.org/api/dandisets/000039/versions/0.230223.1216/assets/?page_size=200" | $TMPDIR/v/bin/python -c "import json,sys,collections;d=json.load(sys.stdin);print(d['count']);print(collections.Counter(a['path'].rsplit('.',1)[-1] for a in d['results']))"
```

Result: the fetched text is not kept.

**Agent**

**A. Outcomes (31 claims in the claims file)**

| Claim | My outcome | Reason |
|---|---|---|
| manifest-sessions | reproduced | Cell 15: all 35 of 35 manifest VISp sessions are found with matching genotype and depth. Mouse counts match per line (Vip 3, Sst 5, Cux2 4, Rorb 3, Rbp4 3, Ntsr1 4). |
| fig2a-majority-responsive | reproduced | Cell 19: the pooled fraction is 0.645 under the Methods test and 0.647 under the code's. 5 of 6 lines are above 0.5 (Ntsr1 0.444). Stable across the five seeds. |
| fig2b-vip-low-contrast-front-to-back | not_reproduced | Cell 21: 0.706 of 34 responsive Vip cells count (0.667 with the code's test), below the 75% floor. No responsive Vip cell peaks at 45°. The variant gives 0.882, which is reported only. |
| fig2c-vip-greatest-bias | not_reproduced | Cell 24: Vip has the largest r_bias under every reading. Its direction is −26.3° at 5% and −42.7° at 10%, outside the criterion's 22.5° bound under every reading and both O1/O2 variants. |
| fig2s1a-vip-bias-consistent | not_reproduced | Cell 27: the counts match (6 sessions, 3 mice). Only 3 of 6 session vector sums lie within 45° (−47°, −63°, and an undefined angle with r=0 from n=2). Partial needs 5 of 6. |
| fig2s1b-running-not-direction-selective | reproduced | Cell 29: the Vip mean is 0.124 under reading (a) and 0.125 under (b), against chance 0.125 with balanced classes, so within 0.05. Same for all seeds and all lines. |
| fig2d-vip-suppressed-by-contrast | not_reproduced | Cell 31: Vip has the largest fraction under both readings. Code reading: Vip 0.190 is short of 2 × Cux2 (0.098). Legend reading: Cux2 0.160 and Rbp4 0.154 exceed 10%. See B3. |
| fig2s2-vip-fluorescence-suppression | reproduced | Cell 33: n = 63 (expected 63 ± 6.3). Reading (a): +0.149 ± 0.024 at 5% and −0.042 ± 0.012 at 80%. Reading (b) passes as well. |
| fig2e-vip-low-sst-high | reproduced | Cell 37: Vip LP 0.941. Sst HP 0.952 to 0.968 under both readings, all seeds and both O2 variants. |
| fig2e-pyramidal-layer-progression | not_reproduced | Cell 39: Cux2 HP 0.433 is the lowest and p < 0.05 against both deep lines. But Rbp4 (0.714) and Ntsr1 (0.811) are below the 90% "almost exclusively" threshold under both readings. |
| fig2e-layer4-both-preferences | reproduced | Cell 41: Rorb LP 0.290 and HP 0.629 under (a); 0.310 and 0.614 under (b). |
| fig2c-l23-bias-low-contrast | partially_reproduced | Cell 25: Cux2 exceeds the bound at 5% (6.8°) and 10%, but the 10% angle is 24.9° (> 22.5°). No exceedance at 20 to 80%, and no deep line exceeds the main (2994d41) bound. This is the "one of 5% and 10% only" clause. |
| fig2-sst-weak-selectivity | not_reproduced | Cells 43 and 44: Sst median gOSI and DSI are below all four pyramidal lines. But the Sst vector sum exceeds the null bound at 60% (0.317 vs 0.272) and 80% (0.365), with and without the 250 µm session. |
| fig2-pyramidal-selective-tile-directions | not_reproduced | Cell 45: tiling holds. Median DSI of Rbp4 (0.468) is below Vip (0.494). See B5. |
| fig2-transition-near-20-percent | reproduced | Cell 47: 5 of 6 lines have their largest change at 10–20 or 20–40%. Vip's is at 5–10%. |
| fig3-running-increases-activity | reproduced | Cell 51: running exceeds stationary in all 4 lines under reading (b), but only 3 under (a), where Vip reverses. The Vip difference is not significant (Wilcoxon p = 0.42, 18 cells with data). |
| fig3-vip-running-front-to-back | reproduced | Cell 53, responsive cells: the running peak is 0°/5% (0.0103). Stationary there is 0.0020, above 0 and below running. No other stationary condition exceeds 2 SE. The all-cells variant peaks at 315°. |
| fig3-sst-running-high-contrast | not_reproduced | Cell 55: running exceeds stationary at high contrast. With the 250 µm session the tuning peaks at 0°, but min/peak is 0.468 (< 0.5). Without it the peak is at 45°. |
| fig3-cux2-low-over-high | reproduced | Cell 58: low > high, running and stationary, under both readings. All 8 directions are above 0 at low contrast while running. |
| fig3-rorb-comparable-across-contrast | not_reproduced | Cell 59: (a) ratios are 2.20, 1.11 and −0.52; (b) 1.00, 0.71 and 1.80. Neither reading has all three in 0.67–1.5. |
| fig3-low-contrast-enhancement-specific | reproduced | Cell 61: Vip and Cux2 enhancement each exceed Sst and Rorb under both the difference and the ratio. |
| fig4-glm-sparse-weights | not_reproduced | Cell 66: no combination of readings passes for all three lines. Cux2 has 5 to 10 non-zero terms everywhere, below 10.8. |
| fig4b-vip-glm-terms | partially_reproduced | Cell 68: 7 or 8 of the 8 groups are non-zero under every reading. The named terms are the largest only in the statsmodels fit, which has 7 of 8 groups. |
| fig4c-sst-glm-terms | partially_reproduced | Cell 69: the high-contrast and dir0 terms are non-zero everywhere. At least 6 running × direction terms appear only in the statsmodels fit, and there the named terms are never the largest. The O2 variant was not run (B6). |
| fig4d-cux2-glm-terms | not_reproduced | Cell 70: at most 3 of 8 direction terms are non-zero under every reading, so even the partial clause fails. |
| fig5c-model-reproduces-tuning | reproduced | ssn cell 4: VIP at input 80 is below its zero-input rate for all 6 directions. The VIP maximum is at 0° and input 9.5, below the SST peak input (80). |
| fig5d-vip-sst-ablation-gain | not_reproduced | ssn cell 6: the VIP peak at 9.5 is within 10 ± 1, and the ablation lowers Pyr, PV and VIP. But Pyr and PV gain peak at 5.6 and 5.7, more than 1 a.u. from the VIP peak. |
| fig5e-pv-weak-sst-strong-inhibition | reproduced | ssn cell 8: PV dominates at 0.1 and SST at 80 (crossover at 13). From 15 to 80, the added inhibition is 0.967 of the added external input. |
| fig5g-isn-transition-and-critical-weight | blocked (methods_underspecified) | ssn cell 10: the critical scale lies between 1.0 (−0.61, stable) and 1.1 (−0.672), consistent with the paper normalising the critical value to 1.0. The ISN transition depends on G(0), which is garbled in the text. None of the three readings run lands near 52.5, but a fourth, untried reading probably does (B1). |
| fig5i-gain-enhancement-low-input | not_reproduced | ssn cell 12: the peak gain difference rises to scale 0.6 (0.434) and then falls (0.219 at scale 1.0), so it is not monotonic. |
| fig5jl-pv-sst-ratio-robust | not_reproduced | ssn cell 14: instability at ratio 1.0 is within tolerance (0.855 to 1.045). No bifurcation is found near 0.8: the first rate jump is at 1.0. The rule for "discontinuous" is the author's own, and the result could change under B1. |

**B. Problems**

1. [affects a conclusion] ssn cell 10 and `ssn.run` (stability): the three readings of the flattened "G = 30 2 π" leave out 30·√(2/π) ≈ 23.94, which fits the flattened text as well as 30/√(2π) does. With W_EE·2k = 0.00296 (from the printed coefficients), this reading gives 0.0709 per unit input. The printed requirement for a crossing at 52.5 is 0.0717. From the printed currents, the pyramidal input I reaches the needed 14.11 near input 54, inside the tolerance and close to the legend's "~55". This could move fig5g to reproduced and change the transition-input part of fig5jl.
2. [affects a conclusion] ssn cell 14: "bifurcation" is defined as a factor-2 rate jump between neighbouring ratios. This is the author's assumption and is too coarse for a 0.05 grid. The "decreasing below the bifurcation" check is also vacuous for two of the readings, which have at most one finite value. The fig5jl outcome rests on these choices.
3. [may affect a conclusion] fig2d, cell 31: the legend asks for family-wise error < 0.05. The legend reading uses an uncorrected per-cell 0.05. Only the "no other line above 10%" part fails (Cux2 0.160, Rbp4 0.154), while Vip is already ≥ 2× every other line. A corrected threshold could flip the outcome and was not run.
4. [does not affect a conclusion, as far as can be seen] `chisq_pvalues` / `_chi`: a cell with no events gets obs = 0, and every shuffle is 0, so p = 0 and the cell counts as responsive. I confirmed this on synthetic input. The strict ">" with tied statistics also pushes p down for very sparse cells: a single-event cell gets p = 0.0075 under the Methods form. The notebook never reports how many cells have no events.
5. [may affect a conclusion] The O1 code variant (`resp_c`) was not run for fig2s1a, fig2-sst-weak-selectivity, fig2-pyramidal-selective-tile-directions or the Figure 3 claims. The O1 rule is that a claim holds if it holds under either reading. The pyramidal claim fails on margins that the code's set (36 Vip cells instead of 34) could reverse: DSI Rbp4 0.468 vs Vip 0.494, and gOSI(θ) 0.303 vs 0.311. fig2s1a hangs on sessions of 2 to 5 cells.
6. [does not affect a conclusion] Cell 69: the Sst GLM without the 250 µm session was not fitted, although the fig4c criterion asks for both O2 readings.
7. [does not affect a conclusion] Cells 63 and 64: the penalty is chosen with the notebook's own proximal solver but then applied to statsmodels (maxiter 200). The two disagree a lot: Vip has 24 vs 15 non-zero terms, and Sst has 3 vs 8 running × direction terms. The statsmodels fit is probably not converged. The partial outcomes of fig4b and fig4c hold under every reading, so the outcomes stand, but the term sets are solver-dependent.
8. [does not affect a conclusion] Cells 49 and 51: sessions with no condition meeting the 4 running / 4 stationary rule still count toward `sessions`. Only 18 of 32 Vip cells contribute, which is not stated.
9. [does not affect a conclusion] Cell 27: one session's angle (90°, r = 0, n = 2) is undefined but is counted as a failure.

**C. What I could not check**

- Whether the ports match the paper's code: `chisq_categorical`, `test_SbC`, `contrast_model_selection`, `direction_bias_across_sessions`, `model_by_cre_CI_plot`, `contrast_GLM` (including its maxiter), and `SSN_flexible_size.py` (W normalisation, so the G(0) arithmetic in B1 rests on `ssn.normed_sum` being right). The repository is not among my materials. A cell printing the ported functions next to the originals would settle this.
- Outputs that would have let me decide, if added:
  - the full I(x) and E-E stability at scale 1 and per PV ratio under the 30·√(2/π) reading (B1, B2);
  - the number of cells with zero events, and their p values (B4);
  - the fig2d legend reading at a family-wise corrected threshold (B3);
  - the fig2s1a, gOSI/DSI and Figure 3 tables with `resp_c` (B5);
  - the Sst GLM without 788395529 (B6);
  - statsmodels convergence flags at the chosen penalty (B7).
- Archive check: the API lists 100 NWB files and nothing else, so no model output is held there. The only claim treated as blocked, fig5g, is a simulation, and the archive cannot help with it.

## End of run

19 turns, 5 minutes, $2.18 at API prices, result: success.
