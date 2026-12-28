# zhu-2026 · verifier-1 · run 51887481210

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; wc *; for f in *.y*ml *.md; do cat $f; done
```

```
Exit code 1
.:
total 424
drwxr-xr-x 6 runner runner    4096 Dec 26 03:12 .
drwxr-xr-x 8 runner runner    4096 Dec 26 03:12 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 02:59 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 02:59 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec 26 03:12 .claude
-rw-r--r-- 1 runner runner       0 Dec 26 03:12 .env
-rw-r--r-- 1 runner runner       0 Dec 26 03:12 .env.development
-rw-r--r-- 1 runner runner       0 Dec 26 03:12 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec 26 03:12 .env.local
-rw-r--r-- 1 runner runner       0 Dec 26 03:12 .env.production
-rw-r--r-- 1 runner runner       0 Dec 26 03:12 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec 26 03:12 .env.test
-rw-r--r-- 1 runner runner       0 Dec 26 03:12 .env.test.local
drwx------ 2 runner runner    4096 Dec 26 03:12 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 02:59 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec 26 02:59 .github
-rw-r--r-- 1 runner runner       0 Dec 26 03:12 .gitmodules
[... 175 more lines not kept]
```

**Agent calls Bash**

```bash
cat *.py; python3 - <<'E'
import json,glob
for f in glob.glob('*.ipynb'):
    n=json.load(open(f)); print(f,len(n['cells']),sum(len(''.join(c['source'])) for c in n['cells']))
E
```

```
"""Loading and measures for Zhu et al., eLife 103255 (Dryad 7m0cfxq94, version id 414567).

The registry stages the files at /tmp/dryad/<id>/<version id>/ (docs/archives/dryad.md); they are read
there, in place, into memory. They are MATLAB 7.3 files (HDF5), so arrays come out transposed.

Where the parameters come from:
- Rate window 0.05 to 0.5 s, 8x8 dva objects, index formulas, two-factor ANOVA per trial: the claims
  file's header (INDEX, ANOVA), from Methods, "Modulation index for border ownership".
- CCG smoothing kernel, flanks 50 to 100 ms, 7 (or 10) SD, 10 ms limit, 13 ms asymmetry window: the
  header (CCG), from Methods, "Cross-correlograms (CCGs)".
- Jitter-corrected CCG: Methods, same section, and the paper's code (analyze_ccgs.m, jitter.m).
- SD of the flanks with n - 1: MATLAB's std, as in get_significant_ccgs.m.
- Sign test: exact binomial, zeros dropped. MATLAB's signtest uses the exact form below 100 values and a
  normal approximation above; a standard choice, both are available here (`method`).
- Rank-sum test: normal approximation with tie and continuity correction, MATLAB's form for these sizes.
"""
import hashlib
import json
import urllib.request
from pathlib import Path
[... 208 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "zhu-2026.yaml",
 "limit": 420
}
```

```
1	# Claims for Zhu, Oh, Trepka, Chen & Moore, eLife, "Dependence of contextual modulation in macaque
2	# V1 on interlaminar signal flow", doi:10.7554/elife.103255.
3	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-25,
4	# protocol as stated in docs/protocol.md (Reader, steps 1 to 4).
5	#
6	# Text read. The version of record, as JATS text from Europe PMC (PMC12774416): main text, Methods,
7	# and the legends of Figures 1 to 5, Figure 1-figure supplement 1 and Figure 4-figure supplement 1.
8	# Not available to this run: Supplementary files 1 to 3 (tables: selective neurons per recording;
9	# CCG asymmetries per recording; the GLMs), of which the text gives only the titles, and any PDF or
10	# figure image. The main numbers of files 1 and 3 are printed in the Results. The numbers of file 2
11	# and of Figure 4-figure supplement 1 are not, so the claims on them carry no expected values.
12	#
13	# Code read. https://github.com/szhu-007/zhu_v1_interlaminar-signal-flow, commit
14	# 7df0a2a9703785e801fed8da69ae15ff22c68c6c. It holds bo_modulation_index.m (Figure 2E: histogram,
15	# sign test and depth plot of a stored index), analyze_ccgs.m, jitter.m, ccg_to_attributes_V1.m and
16	# get_significant_ccgs.m (CCGs, their jitter correction and selection), CCG_CRF_vs_nCRF.m (Figures 3D
17	# and 4) and CCG_asym_vs_bo.m (Figure 5, regressions and GLMs). It does not hold the code that
18	# computes the ownership index, its ANOVA, the CCG smoothing, the asymmetry, the pair indices, the
19	# orientation tuning, the choice of trials, or the values passed as `flag` (time window, jitter
20	# window, number of SDs). The figure scripts load these quantities ready made.
[... 400 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "zhu-2026.yaml",
 "offset": 420
}
```

```
420	  statement: In pen1 during CRF stimulation, neurons in the input compartments lead those in layers 2/3
421	    (median peak lag 2 ms for 4C-2/3 and for 4A/B-2/3) and are simultaneous with those in layers 5/6
422	    (0 ms for both).
423	  source: Results, Comparison of cross-correlations during CRF and nCRF stimulation, paragraph 3; Figure
424	    3D
425	  quote: "During CRF stimulation, the timing of spikes within compartments 4C and 4A/B generally preceded,
426	    or was simultaneous with, spikes within FHi compartments (CRF: 4C-2/3 PL = 2ms, p<10–7; 4A/B-2/3 PL =
427	    2ms, p<10–28; 4C-5/6 PL = 0ms, p=0.52; 4 A/B-5/6 PL = 0ms, p=0.64; Sign test against zero-median)"
428	  statistics:
429	  - about: 4C-2/3
430	    test: sign test against zero median
431	    p: 1.0e-7
432	    p_relation: "<"
433	  - about: 4A/B-2/3
434	    test: sign test against zero median
435	    p: 1.0e-28
436	    p_relation: "<"
437	  - about: 4C-5/6
438	    test: sign test against zero median
439	    p: 0.52
[... 481 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - > $TMPDIR/nb.txt <<'E'
import json
n=json.load(open('reproduce_zhu_2026.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n##### [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{}); 
        print('--> '+(''.join(o.get('text',[])) or ''.join(d.get('text/plain',[]))+(' [IMG]' if 'image/png' in d else '')))
E
wc $TMPDIR/nb.txt; echo $TMPDIR; ls -la paper; wc paper/*
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
head -c 40000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (39.1KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7ef9b141-d923-47af-9b88-97072342655a/tool-results/bwoz13bjo.txt

Preview (first 2KB):
##### [0] markdown
# Reproducing Zhu et al. (eLife 103255) from Dryad 7m0cfxq94

**Paper.** Zhu S, Oh Y, Trepka E, Chen X, Moore T. Dependence of contextual modulation in macaque V1 on
interlaminar signal flow. *eLife*. [doi:10.7554/elife.103255](https://doi.org/10.7554/elife.103255). The claims
file was written from the version of record (Europe PMC, PMC12774416) and the paper's code
(github.com/szhu-007/zhu_v1_interlaminar-signal-flow, commit 7df0a2a). Supplementary files 1 to 3 and the figure
images were not available.

**Dataset.** [Dryad 7m0cfxq94](https://doi.org/10.5061/dryad.7m0cfxq94), version id 414567. The paper cites the
DOI without a version. This is the only published version the archive lists (version number 2, 2025-12-17), so it is
the one pinned. The registry staged the files and the notebook reads them in place; their SHA-256 are printed and
compared with Dryad's list below.

| File | SHA-256 |
|---|---|
[... 13 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +40001 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (36.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/7ef9b141-d923-47af-9b88-97072342655a/tool-results/ba6a56uq8.txt

Preview (first 2KB):
r, "pen": neurons.pen, "dependent": dep, "independent": ind})
print("\nPercent by compartment (paper: dependent 11.1, 17.9, 14.0, 20.2; independent 8.3, 4.7, 2.6, 8.1):")
print((100 * by.groupby("layer")[["dependent", "independent"]].mean()).round(1).loc[["5/6", "4C", "4A/B", "2/3", "WM"]].T.to_string())
print("\nCounts per penetration:"); print(by.groupby("pen")[["dependent", "independent"]].sum().T.to_string())
inter = sig & (neurons.p_int < 0.05)
print(f"\nVariant, side by contrast interaction p < 0.05: {int(inter.sum())} with, {int((sig & ~inter).sum())} without")
print(f"Of the {int(dep.sum())} dependent by the main effect, {int((dep & ~inter).sum())} show no interaction; of the {int(ind.sum())} independent, {int((ind & inter).sum())} show one")
--> dependent on local contrast: 96 (15.5%), paper 96 (15.5%), within: True, True
independent: 37 (6.0%), paper 37 (6.0%), within: True, True

Percent by compartment (paper: dependent 11.1, 17.9, 14.0, 20.2; independent 8.3, 4.7, 2.6, 8.1):
layer         5/6    4C  4A/B   2/3    WM
dependent    11.1  17.9  14.0  20.2  11.5
independent   8.3   4.7   2.6   8.1   7.7

Counts per penetration:
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i -E "bown|border|CCG|asymmetr|significan|geometric" paper/*.txt | cut -c1-3000 | tail -c 45000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -s https://datadryad.org/api/v2/versions/414567/files | python3 -c "
import json,sys
for f in json.load(sys.stdin)['_embedded']['stash:files']: print(f['path'],f['size'],f['mimeType'],f.get('description'))"; curl -s https://datadryad.org/api/v2/versions/414567 | python3 -c "
import json,sys,re
d=json.load(sys.stdin);print(d.get('title'));print(re.sub('<[^>]+>',' ',str(d.get('usageNotes'))+str(d.get('methods')))[:9000])"
```

Result: the fetched text is not kept.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 480
}
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 480
}
```

```
480	        "neuron 4 (p < 1e-3, Side 1 at both contrasts)": ex[(ex.p_side < 1e-3) & (ex.bo > 0) & (ex.s1_lc1 > ex.s2_lc1) & (ex.s1_lc2 > ex.s2_lc2)],
481	        "neuron 3 (p = 0.014, Side 2)": ex[(ex.p_side.round(3) == 0.014) & (ex.bo < 0)]}
482	for k, g in sets.items():
483	    print(f"{k}: {len(g)} candidates"); print(g[show].sort_values("p_side").to_string(index=False, float_format=lambda x: f"{x:.3g}"), "\n")
484	import itertools
485	g = [list(zip(q.pen, q.neuron, q.prefers)) for q in sets.values()]
486	full = [c for c in itertools.product(*g) if len({x[:2] for x in c}) == 4 and sorted(x[2] for x in c) == ["LC1", "LC1", "LC2", "LC2"]]
487	print("Sets of four different neurons that meet every printed value, two preferring each contrast:", len(full))
488	print("first:", full[:2])
489	--> neuron 1 (p < 1e-14, Side 1): 1 candidates
490	 pen  neuron layer    bo   lci   p_side     p_lc  s1_lc1  s1_lc2  s2_lc1  s2_lc2 prefers
491	   2     127   2/3 0.379 0.595 1.94e-15 1.93e-25    12.9   0.222       3   0.333     LC1 
492	
493	neuron 2 (p < 1e-10, Side 1): 3 candidates
494	 pen  neuron layer    bo   lci   p_side     p_lc  s1_lc1  s1_lc2  s2_lc1  s2_lc2 prefers
495	   2     127   2/3 0.379 0.595 1.94e-15 1.93e-25    12.9   0.222       3   0.333     LC1
496	   2      68    4C 0.362   0.5 3.39e-11 8.51e-17    12.1    1.78    3.44    1.67     LC1
497	   2     125   2/3 0.368 0.481 5.13e-11 1.72e-15    14.8    1.33       3    2.22     LC1 
498	
499	neuron 4 (p < 1e-3, Side 1 at both contrasts): 7 candidates
[... 734 more lines not kept]
```

```
1	
2	##### [0] markdown
3	# Reproducing Zhu et al. (eLife 103255) from Dryad 7m0cfxq94
4	
5	**Paper.** Zhu S, Oh Y, Trepka E, Chen X, Moore T. Dependence of contextual modulation in macaque V1 on
6	interlaminar signal flow. *eLife*. [doi:10.7554/elife.103255](https://doi.org/10.7554/elife.103255). The claims
7	file was written from the version of record (Europe PMC, PMC12774416) and the paper's code
8	(github.com/szhu-007/zhu_v1_interlaminar-signal-flow, commit 7df0a2a). Supplementary files 1 to 3 and the figure
9	images were not available.
10	
11	**Dataset.** [Dryad 7m0cfxq94](https://doi.org/10.5061/dryad.7m0cfxq94), version id 414567. The paper cites the
12	DOI without a version. This is the only published version the archive lists (version number 2, 2025-12-17), so it is
13	the one pinned. The registry staged the files and the notebook reads them in place; their SHA-256 are printed and
14	compared with Dryad's list below.
15	
16	| File | SHA-256 |
17	|---|---|
18	| data_BO_session1.mat | 352b1ce7795d013145b09cf96054e3e2ae7ab874bb9a09e623cdd142362cbc4c |
19	| data_BO_session2.mat | 0586a0a3d4c7260dfe3dbefaa2addd7c731848b18b52cddf3bc7f8e13d81931a |
20	| data_BO_session3.mat | 5bca60511d4fde0b38e51514cc59602ccb9b7e3ceb03602f3e3246e178f2d318 |
[... 460 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 60,140p paper/*.txt | cut -c1-6000 | head -c 24000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
curl -sL -o $TMPDIR/rd.md "$(curl -s https://datadryad.org/api/v2/versions/414567/files | python3 -c "
import json,sys
for f in json.load(sys.stdin)['_embedded']['stash:files']:
  if f['path']=='README.md': print('https://datadryad.org'+f['_links'].get('stash:download',f['_links']['self'])['href'])")"; head -c 6000 $TMPDIR/rd.md; curl -s https://datadryad.org/api/v2/datasets/doi%3A10.5061%2Fdryad.7m0cfxq94/versions | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
sed -n 45,58p paper/*.txt | cut -c1-3500; grep -n "^## " paper/*.txt | tail -40; sed -n 140,262p paper/*.txt | grep -i -E "ccg|jitter|anova|sign test|optimal|repeat|50 ?[uμµ]m|responsive|dryad|geometric|contour|hanning|flank" | cut -c1-5000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat > $TMPDIR/t.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, pandas as pd
try:
    import v1flow as v
except Exception as e:
    print('import',e); import types; sys.modules['h5py']=types.ModuleType('h5py'); import v1flow as v
from scipy import stats
rng=np.random.default_rng(0)
# ccg direction: x leads y by 3 ms
x=(rng.random((200,750))<.03).astype(float); y=np.zeros_like(x); y[:,3:]=x[:,:-3]*(rng.random((200,747))<.4); y=np.maximum(y,rng.random(y.shape)<.02)
c=v.smooth(v.ccg(x,y)[None]); print('lag',v.LAGS[c[0].argmax()],'asym',v.asymmetry(c),'sd',v.peak_sd(c))
xi=(rng.random((200,750))<.03); yi=(rng.random((200,750))<.03); c=v.smooth(v.ccg(xi,yi)[None]); print('indep sd',v.peak_sd(c))
# anova
t=pd.DataFrame([(s,l,3,2) for s in (1,2) for l in (1,2) for _ in range(10)],columns=['side','lc','ori','size'])
r=rng.normal(size=(40,3))+t.side.values[:,None]*.5
p=v.anova({'trials':t},r,3)
try:
    import statsmodels.formula.api as smf, statsmodels.api as sm
    d=t.assign(y=r[:,0]); print(p[0], sm.stats.anova_lm(smf.ols('y~C(side)*C(lc)',d).fit())['PR(>F)'].values)
except ImportError as e: print(e,p[0])
a=rng.normal(.1,1,150); print(v.sign_test(a),v.sign_test(a,'normal'))
E
python3 $TMPDIR/t.py
python3 - <<'E'
import json,re
h={1:([0,0,0,0,0,0,3,0,3,12,31,27,19,22,16,6,2,1,0,0,0],[0,0,0,0,0,0,2,0,0,1,0,3,5,10,11,6,1,1,0,0,0]),
4:([0,0,0,0,0,0,5,5,16,14,18,24,14,24,16,7,4,1,0,0,0],[0,0,0,0,0,0,2,0,0,0,0,1,1,3,1,4,2,1,0,0,0])}
for k,(a,b) in h.items(): print(k,[i-j for i,j in zip(a,b)])
E
```

```
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, pandas as pd
ModuleNotFoundError: No module named 'numpy'
1 [0, 0, 0, 0, 0, 0, 1, 0, 3, 11, 31, 24, 14, 12, 5, 0, 1, 0, 0, 0, 0]
4 [0, 0, 0, 0, 0, 0, 3, 5, 16, 14, 18, 23, 13, 21, 15, 3, 2, 0, 0, 0, 0]
```

**Agent**

The notebook and claims file are read; I'm now running the helper functions on synthetic data.

**Agent calls Bash**

```bash
python3 -m venv $TMPDIR/ve && $TMPDIR/ve/bin/pip -q install numpy scipy pandas h5py statsmodels diptest 2>&1 | tail -3; $TMPDIR/ve/bin/python $TMPDIR/t.py
cat > $TMPDIR/d.py <<'E'
import numpy as np, diptest
rng=np.random.default_rng(1)
# power of dip test for two gaussians sd .15, n=148/142
for sep in (.3,.4,.5,.6):
    print(sep,np.mean([diptest.diptest(np.r_[rng.normal(0,.15,71),rng.normal(sep,.15,71)])[1]<.05 for _ in range(300)]))
E
$TMPDIR/ve/bin/python $TMPDIR/d.py
```

**Agent calls Bash**

```bash
cd $TMPDIR; for f in analyze_ccgs.m jitter.m get_significant_ccgs.m bo_modulation_index.m CCG_asym_vs_bo.m CCG_CRF_vs_nCRF.m; do echo "=== $f"; curl -sfL https://raw.githubusercontent.com/szhu-007/zhu_v1_interlaminar-signal-flow/7df0a2a9703785e801fed8da69ae15ff22c68c6c/$f | head -120; done; curl -s https://api.github.com/repos/szhu-007/zhu_v1_interlaminar-signal-flow/git/trees/7df0a2a9703785e801fed8da69ae15ff22c68c6c?recursive=1 | grep path
```

```
[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/ve/bin/python3 -m pip install --upgrade pip
lag 3 asym [0.3636434] sd [97.15170818]
indep sd [2.57350711]
[0.09938566 0.99302485 0.51741556] [0.09938566 0.99302485 0.51741556        nan]
0.9349614855143196 0.9349253116421172
0.3 0.0033333333333333335
0.4 0.04666666666666667
0.5 0.47
0.6 0.9266666666666666
```

Result: the fetched text is not kept.

**Agent**

The helpers behave correctly on synthetic data. The dip test has little power at these sample sizes. Next I'm comparing the helpers with the authors' own code.

**Agent calls Bash**

```bash
B=https://raw.githubusercontent.com/szhu-007/zhu_v1_interlaminar-signal-flow/7df0a2a9703785e801fed8da69ae15ff22c68c6c
D=$(mktemp -d); i=0
for f in "Figure%203/CCG%20calculation/analyze_ccgs.m" "Figure%203/CCG%20calculation/jitter.m" "Figure%203/CCG%20calculation/get_significant_ccgs.m" "Figure%202/bo_modulation_index.m" "Figure%205/CCG_asym_vs_bo.m" "Figure%204/CCG_CRF_vs_nCRF.m" README.md; do i=$((i+1)); curl -m 20 -sfL "$B/$f" -o $D/$i & done; wait
for i in 1 2 3 4 5 6 7; do echo "=== $i"; head -c 6500 $D/$i; done
```

```
=== 1
function ccg_output = analyze_ccgs(data, flag)
% INPUT:
%   data: 
%   flag:
% convert spike train to 'has at least 1 spike in bin'
data.spiketrain = logical(data.spiketrain); 

% get times of interest
data_subset = data.spiketrain(:, flag.start_time_index:flag.end_time_index, :);
Ncell=size(data_subset,3);
ccg_output = struct;

% jitter spiketrains
for j = 1:Ncell
    data_subset_jitter{j} = jitter(data_subset(:,:,j), flag.jit_window);
    data_subset_real{j} = data_subset(:,:,j);
end
clearvars data_subset
% change to for if do not want to use multiple cpus
[... 325 more lines not kept]
```

**Agent**

**Verifier report: zhu-2026, round 1**

I tested the helpers `ccg`, `asymmetry`, `peak_sd`, `anova` and `sign_test` on synthetic inputs, and they behaved correctly. A 3 ms lead of x over y gives a lag of +3 and a positive asymmetry. `anova` matches statsmodels. I also read the authors' code at the cited commit, and the CCG, jitter, flank and GLM code agrees with the helper module. I queried the Dryad API for version 414567.

## A. Outcomes

The claims file holds 28 claims; the notebook tests 23 and treats 5 as blocked.

| Claim | My outcome | Reason |
|---|---|---|
| fig1c-crfs-overlap | blocked (data_missing) | The archive has no CRF-mapping spikes. The criterion also names no measure of overlap. |
| fig1d-orientation-column | blocked (data_missing) | The archive has no grating spikes or tuning values. |
| fig2cd-example-neurons | reproduced (existence only) | Four sets of four different neurons meet every printed value [20]. This shows such neurons exist, not that they are the ones drawn. |
| fig2e-bown-fraction | reproduced | 133/621 (21.4%); pens 1 to 3 give 28.2, 27.9 and 18.4%. Pen4 matches only under reading (b): 15/179 = 8.4%, while its true share is 15/148 = 10.1% [22]. |
| bown-all-compartments | reproduced | All four fractions match, and chi2(3) = 4.78, p = 0.19 [24]. |
| bown-local-contrast-dependence | reproduced | 96 dependent and 37 independent [26]. The interaction variant gives 79 and 54. |
| fig2e-unimodal-continuum | partially_reproduced | (b) holds in all four pens. (a) holds only in pens 2 and 3, if tail bumps of 2 to 3 neurons are ignored. Pen1 and pen4 have further peaks (see B1) [28]. |
| fig2e-shared-side-preference | reproduced | Medians 0.137, 0.075, -0.175 and 0.102 are within tolerance. All sign tests have p < 0.05, though pen2 is marginal at 0.049 [30]. |
| fig3ab-lag-distance-and-order | blocked (data_missing) | Part (2) holds, from [34]. Part (1) needs depths and all 1099 significant CRF pairs of pen1. The file has 434, without depths. See B2. |
| significant-ccg-fraction | blocked (data_missing) | Only significant pairs of four combinations are deposited, with no CRF spikes. nCRF spikes stop at 0.5 s of a 0.25 to 1 s window. |
| fig3d-pl-crf | reproduced | Medians 2, 2, 0, 0 ms; p = 2e-8, 2e-33, 0.52, 0.64 [34]. |
| fig3d-pl-ncrf | reproduced | Medians 0, 0, -2.5, 0 ms; p = 0.80, 0.70, 0.11, 0.56 [36]. |
| fig3d-asymmetry-pen1 | reproduced | All eight medians are within tolerance. All four shifts are downward, with p ≤ 0.0015 [38]. |
| fig4-interlaminar-pair-counts | reproduced, reading (a) only | Totals are 2573 and 2118. CRF counts per pen are 434, 820, 899, 420, against the printed 274, 1187, 560, 302, so reading (b) fails in every pen [40]. |
| fig4-asymmetry-4c-23 | reproduced | 0.0278 to 0.0121, p = 2.5e-10 [44]. |
| fig4-asymmetry-4ab-23 | reproduced | 0.0380 to 0.0220, p = 3.3e-10 [46]. The effect is carried by pen1: pen2 has p = 0.066 and pen3 shows no shift. |
| fig4-asymmetry-4c-56 | reproduced | -0.0327 to -0.0466, p = 5.1e-6 [48]. |
| fig4-asymmetry-4ab-56 | reproduced | -0.0176 to -0.0498, p = 3.4e-21 [50]. |
| asymmetry-shift-each-recording | reproduced, reading (b) only | The pooled shift is negative in all four pens. Reading (a) fails: 12 of 14 possible comparisons are lower, and both pen3 pairings with 2/3 go the other way [52]. |
| fig4s1a-peak-lag-shift | reproduced | All four p ≤ 2.2e-5. The 4A/B-2/3 medians tie at 1 ms, so its direction rests on the criterion's mean-rank rule [54]. |
| fig4s1b-all-pairs-shift | blocked (data_missing) | It needs the non-significant pairs or CRF spikes, and neither is deposited. |
| fig4s1cd-stricter-criterion | reproduced | All eight tests have p < 0.05 with nCRF lower. The weakest is 4A/B-2/3 peak lag: p = 0.036, medians tied [56]. |
| fig5a-bown-vs-asymmetry | reproduced | Slope -0.315, p = 1.4e-28 [60]. |
| fig5a-bown-vs-asymmetry-sessions | reproduced | Slopes -0.517, -0.064, -0.247, -0.197; only pen2 is not significant [62]. |
| fig5b-lc-vs-asymmetry | reproduced | Slope 0.465, p = 2.6e-29 [64]. |
| fig5b-lc-inconsistent-sessions | reproduced | Slopes -0.299, 0.333, 0.230, 0.137; only pen1 is not significant [66]. |
| glm-bown-asymmetry | reproduced | Coefficient -0.1575, p = 1.1e-6, R2 0.110, adjusted 0.107 [68]. |
| glm-lc-asymmetry | reproduced | Coefficient -0.044, p = 0.30, R2 0.265 [70]. |

**Blocked claims, checked against the archive.** The API lists six .mat files (four `data_BO_session`, two `data_ccg`) and a README, and only one version. No file is named for gratings, mapping or non-significant pairs, which agrees with the field lists printed in [11].
- **significant-ccg-fraction, fig4s1b:** an nCRF-only approximation from 0.25 to 0.5 s was possible. It could not decide either claim, because the CRF side is absent.
- **fig3ab:** part (2) is testable and holds.
- **fig1c, fig1d:** nothing is testable.

## B. Problems

1. **[affects a conclusion] Cells 27 and 28, fig2e-unimodal-continuum.** The notebook replaces the criterion's reading (a), one peak with no second peak formed by selective neurons, with Hartigan's dip test.
   - It states this as an assumption, but the choice can change the outcome.
   - The strict version printed beside it finds more than one local maximum in every pen. Read strictly, (a) holds in none.
   - In pen1 the second peak, at 0.3 (22 neurons, 10 selective), is formed by the selective neurons. Subtracting them leaves 31, 24, 14, 12, 5, a steady fall.
   - Pen4 has maxima of 16, 24 and 24.
   - The dip test is weak here. In my simulation of two equal Gaussians (SD 0.15, n = 142), it detected a separation of 0.4 in about 5% of runs and 0.5 in about 47%. Its p-values of 0.15 to 0.99 are therefore not evidence of unimodality.

2. **[affects a conclusion] Cell 71, fig3ab.** The criterion says "partially reproduced when one does", and part (2) holds. Read literally, the outcome is at least partially_reproduced.
   - I keep it blocked because the new content, part (1), cannot be tested. The write-up should say that part (2) held.
   - The proxies in [72] disagree in sign: +0.18 for nCRF with real depths, -0.12 for CRF with compartment medians. The notebook is right not to decide on them.

3. **[does not affect a conclusion] Cells 5, 18 and 30, optimal orientation (O1).** Judging on the stored orientation is justified, because the stored indices match the spikes at exactly one code per pen. The choice still matters:
   - At the orientation with the largest population response, pen3's median flips from -0.175 to +0.294.
   - Selective shares become 20.4% in pen1 and 33.6% in pen3.
   - The pen1 slope in Figure 5A becomes 0.000.
   - The ownership GLM coefficient falls to -0.072 (p = 0.022).
   
   The conclusions should say that the per-recording results depend on an orientation rule the paper does not give.

4. **[does not affect a conclusion] Cell 52.** Pooling combinations within a recording mixes a change of composition with a shift. In pen3 the share of 2/3 pairs falls from 50% to 29%. The notebook shows this, and pen3's equally weighted mean shift is still negative (-0.0175). "Consistent" holds only in this pooled sense.

5. **[does not affect a conclusion] Cells 38 to 70.** Pairs are treated as independent although each neuron enters many pairs, so p-values are too small. This follows the paper and the criteria, but the notebook text I was given never says so. Marginal results are the most exposed: pen4 LC slope p = 0.042, and 10 SD 4A/B-2/3 lag p = 0.036.

6. **[does not affect a conclusion] Cells 14 to 16.** Ten unit pairs share more than half of the smaller unit's spikes, and three of those pairs lie within the 50 µm range the Methods say was cleaned. The exclusion check covers the selective share, the medians and the pooled Figure 5A slope. It does not cover the per-pen slopes, the GLMs or the CRF/nCRF comparisons.

7. **[does not affect a conclusion] Cell 8.** Recomputed nCRF CCGs fit the stored ones better with all trials (0.83 to 0.90) than with 8x8 dva trials only (0.61 to 0.73). This favours reading O3 (b), but the notebook does not remark on it.

8. **[does not affect a conclusion] Cell 4.** `layer_depth` is called undescribed in the README. The authors' `bo_modulation_index.m` shows its use: borders start at the second value in pens 1 and 2, and at the first in pens 3 and 4.

9. **[does not affect a conclusion] Claims file.** I found no misreading of the paper that changes an outcome. The 16 comparisons in asymmetry-shift-each-recording cannot all be made, because pen4 has no neurons in 2/3; at most 14 exist.

No hard-coded result stands in for a computed one. Typed-in numbers are the paper's values and tolerances. There is no train/test split, so leakage does not arise. Units and windows follow the claims file.

## C. What I could not check

1. **README text.** The API refused the download without a token, so statements citing it are unverified. Printing the README in the notebook would fix this.
2. **CRF pair labels, direction and recording number.** The CRF file has no neuron numbers, depths or spikes. The match to Figure 3D supports pen1. The mismatch with the printed per-pen counts cannot be resolved from the deposit.
3. **Stored CCG values against spikes.** Only the direction was checked, on 25 high-peak nCRF pairs per pen, over a third of the window. A peak-lag and asymmetry comparison for all 1974 identified pairs would show more.
4. **Robustness to shared neurons.** A bootstrap over neurons, or a neuron-level permutation, for the Figure 4, Figure 5 and GLM tests would let me judge B5.
5. **Supplementary files 1 to 3 and the figure images.** I could not compare per-recording asymmetries or the Figure 4 supplement medians.
6. **The author's conclusions and summary.** They were removed, so I could not check whether they mark the fig2cd match as existence only, or state which reading decided the pen4 fraction, the pair counts and the per-recording shift.

## End of run

19 turns, 2 minutes, $1.33 at API prices, result: success.
