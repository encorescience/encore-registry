# hammer-2015 · verifier-1 · run 53049504732

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
ls -laR . | head -60; wc -c paper/* *.py *.ipynb *.y*ml *.json 2>/dev/null
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat hammer-2015.yaml | cut -c1-3000
```

```
<persisted-output>
Output too large (68.5KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f2d4c937-04ad-43d4-8678-728584447914/tool-results/b4wx0ji6y.txt

Preview (first 2KB):
# Claims for Hammer, Tennekoon, Cooke, Gayda, Stein & Booth (2015), "Feedback associated with
# expectation for larger-reward improves visuospatial working memory performances in children with
# ADHD", Developmental Cognitive Neuroscience, doi:10.1016/j.dcn.2015.06.002, on OpenNeuro ds002424.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
# protocol as stated in docs/protocol.md.
#
# Text read: the article as served by PubMed Central (PMC4536089, JATS XML flattened to text), with
# the main text, Experimental procedures, figure legends and Tables 1 to 5. The text cites no
# supplement. Not supplied: the images of Figures 1 to 5 and the reference list. The post hoc
# p-values printed only inside Figures 2, 3C, 4A and 5 are therefore not recorded, and no value was
# read from a figure.
# Code: the paper links no analysis code. It names SPM8, ArtRepair, SPSS, Matlab and E-Prime, which
# are general tools, so no open detail is settled by code.
# Seen of the dataset: no data and no listing of its files. The registry's record of the match between
# paper and dataset (papers/match/openneuro-ds002424.yaml) was read. It says that the dataset now has
# 79 subjects, against the paper's 34. The paper gives no participant identifiers (O1).
[... 12 more lines not kept]
```

**Agent calls Bash**

```bash
cat paper/*.txt | head -c 48000
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cat hammer.py spmstats.py
```

```
<persisted-output>
Output too large (38.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f2d4c937-04ad-43d4-8678-728584447914/tool-results/bq8tqtba1.txt

Preview (first 2KB):
"""Loading and measures for Hammer et al. (2015) on OpenNeuro ds002424, snapshot 1.2.0.

Letters M1 to M9 and O1 to O12 are those of claims/hammer-2015.yaml, whose opening comment cites the paper for each.
Everything is read from the archive into memory; nothing is written to disk except the registration tool's own
temporary transform files.

Where parameters come from
- Image preprocessing, steps i to vii of the paper: slice timing; realignment to the 24th image; coregistration;
  normalisation of the T1 image to the MNI305 template; 4 x 4 x 8 mm FWHM smoothing; images with more than 4 mm of
  movement (up to 9 per scan) interpolated from their neighbours and deweighted; correct trials only, onset at the
  start of the trial; 256 s high-pass filter.
- MNI305 template: canonical/avg305T1.nii of SPM8, the software the paper names.
- Standard choices that the paper leaves open (O12): slice times from the bold sidecar, reference time the middle of
  the TR, SPM8's canonical response, SPM8's grand mean scaling (scan mean 100), AR(1) prewhitening with one coefficient
  per scan, SPM8's implicit mask (80% of the scan's global mean), trilinear resampling in one step, 2 x 2 x 4 mm voxels
  (O7), SPM8's default bounding box.
[... 14 more lines not kept]
```

**Agent calls Bash**

```bash
python3 -I - <<'E' > $TMPDIR/nb.txt
import json
nb=json.load(open('reproduce_hammer_2015.ipynb'))
for i,c in enumerate(nb['cells']):
    print(f"\n##### [{i}] {c['cell_type']}"); print(''.join(c['source']))
    for o in c.get('outputs',[]):
        d=o.get('data',{})
        t=o.get('text') or d.get('text/plain') or o.get('traceback') or ''
        print('--- OUT', [k for k in d]); print(''.join(t))
E
wc $TMPDIR/nb.txt; head -c 60000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (58.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/f2d4c937-04ad-43d4-8678-728584447914/tool-results/b3uhz13fo.txt

Preview (first 2KB):
  2515  25131 171501 /tmp/claude-1001/nb.txt

##### [0] markdown
# Hammer et al. (2015): feedback, reward and visuospatial working memory in ADHD

Hammer, Tennekoon, Cooke, Gayda, Stein and Booth, "Feedback associated with expectation for larger-reward improves visuospatial working memory performances in children with ADHD", Developmental Cognitive Neuroscience 14, 38-49, [doi:10.1016/j.dcn.2015.06.002](https://doi.org/10.1016/j.dcn.2015.06.002).

**Dataset.** [OpenNeuro ds002424](https://openneuro.org/datasets/ds002424/versions/1.2.0), snapshot 1.2.0, doi:10.18112/openneuro.ds002424.v1.2.0. The paper predates the dataset and cites no version, so the most recent published snapshot is pinned. Every file is read from the address that the archive lists for this snapshot, except one table (see "Data check").

**Claims.** `claims/hammer-2015.yaml`, written from the article's full text in PubMed Central (PMC4536089) before the data were seen. Letters M1 to M9 and O1 to O12 refer to its opening comment. All 55 claims are tested and none is blocked.

LR and SR are large and small reward, FB and noFB feedback and no feedback. In the dataset's task names these are LR-noFB = SLD, LR-FB = SLI, SR-noFB = SSD and SR-FB = SSI.

| Claim | Tested or blocked |
|---|---|
| table1-adhd-symptoms | tested |
[... 18 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "hammer-2015.yaml",
 "allow_large": true
}
```

```
1	# Claims for Hammer, Tennekoon, Cooke, Gayda, Stein & Booth (2015), "Feedback associated with
2	# expectation for larger-reward improves visuospatial working memory performances in children with
3	# ADHD", Developmental Cognitive Neuroscience, doi:10.1016/j.dcn.2015.06.002, on OpenNeuro ds002424.
4	# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-31,
5	# protocol as stated in docs/protocol.md.
6	#
7	# Text read: the article as served by PubMed Central (PMC4536089, JATS XML flattened to text), with
8	# the main text, Experimental procedures, figure legends and Tables 1 to 5. The text cites no
9	# supplement. Not supplied: the images of Figures 1 to 5 and the reference list. The post hoc
10	# p-values printed only inside Figures 2, 3C, 4A and 5 are therefore not recorded, and no value was
11	# read from a figure.
12	# Code: the paper links no analysis code. It names SPM8, ArtRepair, SPSS, Matlab and E-Prime, which
13	# are general tools, so no open detail is settled by code.
14	# Seen of the dataset: no data and no listing of its files. The registry's record of the match between
15	# paper and dataset (papers/match/openneuro-ds002424.yaml) was read. It says that the dataset now has
16	# 79 subjects, against the paper's 34. The paper gives no participant identifiers (O1).
17	#
18	# Data the paper used (Experimental procedures).
19	# - 34 right-handed boys, native English speakers: 17 with ADHD combined type (off medication for at
20	#   least 24 h) and 17 age-matched normal controls (NC). Age 10.5 +- 0.9 and 10.9 +- 0.9 years.
[... 1178 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "paper/10.1016-j.dcn.2015.06.002.txt",
 "allow_large": true
}
```

Result: not kept, because it reads the paper's text.

**Agent calls Read**

```json
{
 "file_path": "hammer.py",
 "allow_large": true
}
```

```
1	"""Loading and measures for Hammer et al. (2015) on OpenNeuro ds002424, snapshot 1.2.0.
2	
3	Letters M1 to M9 and O1 to O12 are those of claims/hammer-2015.yaml, whose opening comment cites the paper for each.
4	Everything is read from the archive into memory; nothing is written to disk except the registration tool's own
5	temporary transform files.
6	
7	Where parameters come from
8	- Image preprocessing, steps i to vii of the paper: slice timing; realignment to the 24th image; coregistration;
9	  normalisation of the T1 image to the MNI305 template; 4 x 4 x 8 mm FWHM smoothing; images with more than 4 mm of
10	  movement (up to 9 per scan) interpolated from their neighbours and deweighted; correct trials only, onset at the
11	  start of the trial; 256 s high-pass filter.
12	- MNI305 template: canonical/avg305T1.nii of SPM8, the software the paper names.
13	- Standard choices that the paper leaves open (O12): slice times from the bold sidecar, reference time the middle of
14	  the TR, SPM8's canonical response, SPM8's grand mean scaling (scan mean 100), AR(1) prewhitening with one coefficient
15	  per scan, SPM8's implicit mask (80% of the scan's global mean), trilinear resampling in one step, 2 x 2 x 4 mm voxels
16	  (O7), SPM8's default bounding box.
17	- SPM8 itself (Matlab) is not used. Realignment, the GLM and the random field theory p-values are written here after
18	  SPM8's algorithms; coregistration and normalisation use ANTs (mutual information, affine and SyN).
19	"""
20	import os
[... 463 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "spmstats.py",
 "allow_large": true
}
```

```
1	"""Group maps and random field theory p-values after SPM8 (spm_est_smoothness, spm_resels_vol, spm_P_RF), and the Talairach
2	Daemon mask and labels, for Hammer et al. (2015). Letters M and O are those of claims/hammer-2015.yaml.
3	
4	- Thresholds are the paper's (M6: voxel p < 0.0002, cluster p[FWE] < 0.01, 50 voxels; M9: voxel p < 0.01, with cluster
5	  p[FWE] < 0.05 as O9 gives). Clusters join voxels that share a face or an edge (18 neighbours), SPM8's rule.
6	- MNI coordinates are taken to the atlas's Talairach space with the SPM version of Lancaster et al. (2007), doi:10.1002/hbm.20345
7	  (a standard choice: the paper does not say how its atlas tool was brought to MNI space).
8	- `dilate = 3` is taken as three steps of dilation at the 2 mm voxels of SPM's templates.
9	"""
10	import functools, hashlib
11	import numpy as np, pandas as pd, nibabel as nib
12	from scipy import ndimage as ndi, stats, special
13	import hammer as h
14	
15	CONN = ndi.generate_binary_structure(3, 2)
16	MNI2TAL = np.array([[0.9254, 0.0024, -0.0118, -1.0207], [-0.0048, 0.9316, -0.0871, -1.7667],
17	                    [0.0152, 0.0883, 0.8924, 4.0926], [0, 0, 0, 1]])
18	
19	@functools.cache
20	def talairach():
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
ls $TMPDIR/nb.txt; echo $TMPDIR; grep -n '^##### ' $TMPDIR/nb.txt | head -200; awk '{print length}' $TMPDIR/nb.txt | sort -n | tail -5
```

```
/tmp/claude-1001/nb.txt
/tmp/claude-1001
2:##### [0] markdown
71:##### [1] code
95:##### [2] markdown
100:##### [3] code
150:##### [4] markdown
153:##### [5] code
167:##### [6] code
184:##### [7] code
198:##### [8] markdown
203:##### [9] code
219:##### [10] markdown
222:##### [11] markdown
227:##### [12] code
285:##### [13] code
293:##### [14] code
315:##### [15] markdown
318:##### [16] code
331:##### [17] markdown
[... 132 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "limit": 1000,
 "allow_large": true
}
```

```
1	
2	##### [0] markdown
3	# Hammer et al. (2015): feedback, reward and visuospatial working memory in ADHD
4	
5	Hammer, Tennekoon, Cooke, Gayda, Stein and Booth, "Feedback associated with expectation for larger-reward improves visuospatial working memory performances in children with ADHD", Developmental Cognitive Neuroscience 14, 38-49, [doi:10.1016/j.dcn.2015.06.002](https://doi.org/10.1016/j.dcn.2015.06.002).
6	
7	**Dataset.** [OpenNeuro ds002424](https://openneuro.org/datasets/ds002424/versions/1.2.0), snapshot 1.2.0, doi:10.18112/openneuro.ds002424.v1.2.0. The paper predates the dataset and cites no version, so the most recent published snapshot is pinned. Every file is read from the address that the archive lists for this snapshot, except one table (see "Data check").
8	
9	**Claims.** `claims/hammer-2015.yaml`, written from the article's full text in PubMed Central (PMC4536089) before the data were seen. Letters M1 to M9 and O1 to O12 refer to its opening comment. All 55 claims are tested and none is blocked.
10	
11	LR and SR are large and small reward, FB and noFB feedback and no feedback. In the dataset's task names these are LR-noFB = SLD, LR-FB = SLI, SR-noFB = SSD and SR-FB = SSI.
12	
13	| Claim | Tested or blocked |
14	|---|---|
15	| table1-adhd-symptoms | tested |
16	| table1-iq-lower-in-adhd | tested |
17	| table1-age-matched | tested |
18	| table1-no-head-movement-difference | tested |
19	| head-displacement-below-voxel | tested |
20	| fixation-near-ceiling | tested |
[... 980 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1001,
 "limit": 760,
 "allow_large": true
}
```

```
1001	> a significant Group main effect, F (1, 32) = 18.52, p < 0.0001 ... (higher hit-rate in the NC group)
1002	>
1003	> Results, Behavioral results, paragraph 2
1004	
1005	##### [62] code
1006	show("hit", "G")
1007	--- OUT []
1008	strict  O2a no response left out   G F(1,37) = 9.09 p = 0.0046 | feedback gain at large, small reward: ADHD +0.041 -0.025  NC -0.070 +0.002 | large minus small +0.043 | NC minus ADHD +0.190
1009	strict  O2b no response an error   G F(1,37) = 9.80 p = 0.0034 | feedback gain at large, small reward: ADHD +0.058 -0.013  NC -0.057 +0.013 | large minus small +0.046 | NC minus ADHD +0.198
1010	wide    O2a no response left out   G F(1,41) = 8.02 p = 0.0071 | feedback gain at large, small reward: ADHD +0.050 -0.045  NC -0.087 +0.008 | large minus small +0.037 | NC minus ADHD +0.171
1011	wide    O2b no response an error   G F(1,41) = 9.08 p = 0.0044 | feedback gain at large, small reward: ADHD +0.067 -0.024  NC -0.075 +0.017 | large minus small +0.042 | NC minus ADHD +0.182
1012	table1  O2a no response left out   G F(1,32) = 12.13 p = 0.0015 | feedback gain at large, small reward: ADHD +0.066 -0.070  NC -0.077 -0.019 | large minus small +0.045 | NC minus ADHD +0.221
1013	table1  O2b no response an error   G F(1,32) = 12.92 p = 0.0011 | feedback gain at large, small reward: ADHD +0.083 -0.051  NC -0.063 -0.007 | large minus small +0.048 | NC minus ADHD +0.229
1014	
1015	
1016	##### [63] markdown
1017	### fig2b-group-differences-except-large-reward-feedback
1018	
1019	Hit-rate differs significantly between the groups in every condition except large-reward with feedback.
1020	
[... 740 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/nb.txt",
 "offset": 1761,
 "limit": 760,
 "allow_large": true
}
```

```
1761	table5(["MeFG", "l-AntI", "r-AntOFC"], EFF[:6])
1762	--- OUT []
1763	main                 strict  MeFG: GxFxR 0.746 GxF 0.539 GxR 0.698 FxR 0.659 F 0.300 R 0.746 | l-AntI: GxFxR 0.802 GxF 0.590 GxR 0.191 FxR 0.760 F 0.065 R 0.017 | r-AntOFC: GxFxR 0.050 GxF 0.166 GxR 0.518 FxR 0.951 F 0.591 R 0.579
1764	O4b                  strict  MeFG: GxFxR 0.411 GxF 0.387 GxR 0.552 FxR 0.513 F 0.253 R 0.434 | l-AntI: GxFxR 0.483 GxF 0.418 GxR 0.074 FxR 0.851 F 0.077 R 0.022 | r-AntOFC: GxFxR 0.038 GxF 0.187 GxR 0.794 FxR 0.926 F 0.572 R 0.512
1765	O5b                  strict  MeFG: GxFxR 0.833 GxF 0.515 GxR 0.773 FxR 0.597 F 0.337 R 0.740 | l-AntI: GxFxR 0.748 GxF 0.722 GxR 0.168 FxR 0.726 F 0.080 R 0.016 | r-AntOFC: GxFxR 0.051 GxF 0.139 GxR 0.508 FxR 0.918 F 0.698 R 0.566
1766	O6b                  strict  MeFG: GxFxR 0.964 GxF 0.724 GxR 0.623 FxR 0.285 F 0.869 R 0.328 | l-AntI: GxFxR 0.391 GxF 0.944 GxR 0.158 FxR 0.054 F 0.546 R 0.006 | r-AntOFC: GxFxR 0.482 GxF 0.913 GxR 0.429 FxR 0.480 F 0.980 R 0.128
1767	O8b                  strict  MeFG: GxFxR 0.670 GxF 0.441 GxR 0.765 FxR 0.166 F 0.108 R 0.164 | l-AntI: GxFxR 0.782 GxF 0.849 GxR 0.297 FxR 0.645 F 0.062 R 0.015 | r-AntOFC: GxFxR 0.311 GxF 0.613 GxR 0.624 FxR 0.806 F 0.100 R 0.399
1768	1-back not modelled  strict  MeFG: GxFxR 0.811 GxF 0.571 GxR 0.673 FxR 0.708 F 0.372 R 0.864 | l-AntI: GxFxR 0.635 GxF 0.535 GxR 0.140 FxR 0.655 F 0.049 R 0.014 | r-AntOFC: GxFxR 0.031 GxF 0.281 GxR 0.578 FxR 0.818 F 0.294 R 0.453
1769	main                 wide    MeFG: GxFxR 0.397 GxF 0.925 GxR 0.887 FxR 0.140 F 0.236 R 0.358 | l-AntI: GxFxR 0.580 GxF 0.621 GxR 0.361 FxR 0.780 F 0.097 R 0.071 | r-AntOFC: GxFxR 0.049 GxF 0.221 GxR 0.444 FxR 0.935 F 0.596 R 0.620
1770	main                 table1  MeFG: GxFxR 0.470 GxF 0.461 GxR 0.066 FxR 0.565 F 0.865 R 0.025 | l-AntI: GxFxR 0.754 GxF 0.958 GxR 0.756 FxR 0.803 F 0.137 R 0.110 | r-AntOFC: GxFxR 0.119 GxF 1.000 GxR 0.221 FxR 0.506 F 0.667 R 0.034
1771	grown                strict  MeFG: GxF
[... 745 more lines not kept]
```

**Agent calls Bash**

```bash
mkdir -p $TMPDIR/v && cd $TMPDIR/v && W= ls $W/docs 2>/dev/null; python3 -c "import numpy,scipy,nibabel,pandas,requests;print('ok')"
cat > t.py <<'E'
import sys; sys.path.insert(0,'
import hammer as h, json, collections
f=h.files(); print(len(f))
print([n for n in f if '/' not in n]); print([n for n in f if n.startswith('phenotype')])
ses=collections.Counter(n.split('/')[1] for n in f if n.startswith('sub-')); print(ses)
for n in ['task-SLI_bold.json','task-SLD_bold.json','task-SLI_events.json','participants.json','phenotype/ses-T1/ksads-pl.json','dataset_description.json']:
    if n in f:
        try: j=json.loads(h.content(n)); print('\n##',n); print(json.dumps(j)[:4500])
        except Exception as e: print(n,e)
for n in ('README','CHANGES'):
    if n in f: print(n, h.content(n)[:3500].decode())
E
python3 t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy,scipy,nibabel,pandas,requests;print('ok')
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
Traceback (most recent call last):
  File "/tmp/claude-1001/v/t.py", line 2, in <module>
    import hammer as h, json, collections
  File "hammer.py", line 24, in <module>
    import numpy as np, pandas as pd, requests, nibabel as nib
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR/v 2>/dev/null || mkdir -p $TMPDIR/v && cd $TMPDIR/v
cat > u.py <<'E'
import sys; sys.path.insert(0,'
import hammer as h, numpy as np, pandas as pd
from scipy import stats
rng=np.random.default_rng(0)
# aprime
print('A',h.aprime(.8,.2), .5+((.6)**2+.6)/(4*.8-4*.16), h.aprime(.2,.8), h.aprime(1,1))
# anova vs OLS (statsmodels if present)
y=rng.normal(size=(15,4))+np.arange(4)*.2; g=np.arange(15)<6
a=h.anova(y,g); print(a.round(4))
s=(y[:,1]-y[:,0]-y[:,3]+y[:,2])/2
print('GxFxR t^2', stats.ttest_ind(s[g],s[~g]).statistic**2)
X=np.column_stack([np.ones(15),np.where(g,1,-1)]); b=np.linalg.lstsq(X,s,rcond=None)[0]; r=s-X@b; C=np.linalg.inv(X.T@X)*(r@r)/13; print('FxR F', b[0]**2/C[0,0])
# slice timing: sine sampled at t_k
n=139; tt=np.arange(n)*2.; fr=.03
x=np.zeros((1,1,2,n),'f4'); times=[0.0,1.5]
for k,t in enumerate(times): x[0,0,k]=np.sin(2*np.pi*fr*(tt+t))
z=h.slice_timing(x.copy(),times); tr=np.sin(2*np.pi*fr*(tt+1)); print('ST err before/after',np.abs(x[0,0]-tr)[:,10:-10].max(1),np.abs(z[0,0]-tr)[:,10:-10].max(1))
# glm recovery
ev=pd.DataFrame(dict(trial_type=['2-back']*46+['baseline']*12+['1-back']*47+['baseline']*12,accuracy=1,response_time=.5))
ev['onset']=np.r_[8+2*np.arange(46),104+2*np.arange(12),132+2*np.arange(47),231+2*np.arange(12)]
rp=rng.normal(size=(n,6))
D=h.design(ev,n,rp,**h.MAIN); print(D.shape,np.linalg.cond(D[:,:3]))
beta=np.array([1.5,.5,1.])[:,None]*np.ones((1,400)); E=np.zeros((n,400)); e=rng.normal(size=(n,400))
for t in range(n): E[t]=e[t]+(.4*E[t-1] if t else 0)
Y=100+D[:,:3]@beta+.1*E
c,rho=h.glm(Y,D,np.ones(n)); print('glm contrast (1.0)',c.mean(),c.std(),'rho',rho)
c2,_=h.glm(100+D[:,:3]@beta+.1*E,h.design(ev,n,rp,**{**h.MAIN,'oneback':False}),np.ones(n)); print('1-back omitted',c2.mean())
# realign
from scipy import ndimage as ndi
v=ndi.gaussian_filter(rng.normal(size=(64,60,32)),3); m=np.zeros_like(v); ii=np.indices(v.shape); m=(((ii[0]-32)/22)**2+((ii[1]-30)/22)**2+((ii[2]-16)/11)**2<1); vol=(ndi.gaussian_filter(m.astype(float),1)*(1000+v/v.std()*150)).astype('f4')
aff=np.diag([3.4,3.4,3.5,1.]); aff[:3,3]=[-110,-100,-50]
P=np.array([1.,-.8,2.,.03,-.01,.02]); M=h.matrix(P); print('params roundtrip',h.params(M)-P)
g3=np.stack(np.meshgrid(*[np.arange(q) for q in vol.shape],indexing='ij'),-1).reshape(-1,3)
a=np.linalg.inv(aff)@np.linalg.inv(M)@aff; mv=ndi.map_coordinates(vol,(g3@a[:3,:3].T+a[:3,3]).T,order=3).reshape(vol.shape).astype('f4')
print('realign',h.params(h.Aligner(vol,aff)(mv)).round(4),'true',P)
E
python3 u.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/v/u.py", line 2, in <module>
    import hammer as h, numpy as np, pandas as pd
  File "hammer.py", line 24, in <module>
    import numpy as np, pandas as pd, requests, nibabel as nib
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd $TMPDIR/v 2>/dev/null || mkdir -p $TMPDIR/v && cd $TMPDIR/v
cat > w.py <<'E'
import sys; sys.path.insert(0,'
import numpy as np, hammer as h, spmstats as S
from scipy import ndimage as ndi, stats
rng=np.random.default_rng(1)
# RFT null: cluster FWE rate at p<.01 voxel & .0002 with FWHM like data
G=h.GRID; ii=np.indices(G); mask=(((ii[0]-39)/33)**2+((ii[1]-47)/40)**2+((ii[2]-17)/14)**2<1); print(mask.sum())
exp=mask.copy(); 
def noise(n): 
    return np.array([ndi.gaussian_filter(rng.normal(size=G),np.array([3.9,4.2,3.1])/2.3548)[mask] for _ in range(n)])
for (kind,pv,pc,N) in (("two",.01,.05,60),):
    hit=0; pk=0; fw=[]
    for it in range(N):
        n=39; Y=noise(n); g=np.arange(n)<19
        M=S.Map(S.two_sample(Y[:,None,:],g,0),mask,exp,pv); fw.append(M.fwhm)
        t=M.table; hit+=(t.p_cluster.min()<pc/1) if len(t) else 0; pk+=(t.p_peak.min()<.05) if len(t) else 0
    print(kind,'any-cluster rate both signs (nominal ~.10)',hit/N,'peak',pk/N,'fwhm',np.mean(fw,0))
# sign check
Y=noise(39); Y[19:,:]+=0; g=np.arange(39)<19; blob=np.zeros(G,bool); blob[35:45,40:50,14:20]=True; Y[19:][:,blob[mask]]; Y[np.ix_(np.arange(19,39),np.flatnonzero(blob[mask]))]+=1.5
M=S.Map(S.two_sample(Y[:,None,:],g,0),mask,exp,.01); print(M.passing().head(3))
# rena
v={n:rng.normal(size=(39,4)) for n in ("l-MFG","r-MFG","r-AntI","MeOFC")}; o,c=S.rena(v); print(o.min(),o.max(),{k:int(q.sum()) for k,q in c.items()})
# grow vol
t=np.full(G,np.nan); t[mask]=rng.normal(size=mask.sum()); print(S.grow(t,1,(28,-4,54),100).sum())
E
python3 w.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/v/w.py", line 2, in <module>
    import numpy as np, hammer as h, spmstats as S
ModuleNotFoundError: No module named 'numpy'
```

**Agent**

The notebook and claims file are read. This machine has no numpy, so I'll try to install the scientific packages in a temporary environment and then run synthetic tests of the helpers.

**Agent calls Bash**

```bash
cd $TMPDIR/v && ls /usr/bin/python3* /opt/hostedtoolcache/Python 2>/dev/null; which uv conda; python3 -m venv ve 2>&1 | tail -2; ./ve/bin/pip install -q numpy scipy pandas requests nibabel 2>&1 | tail -3; ./ve/bin/python -c "import numpy,scipy,nibabel,pandas,requests;print('ok')"
```

```
/usr/bin/python3
/usr/bin/python3-config
/usr/bin/python3.14
/usr/bin/python3.14-config

/opt/hostedtoolcache/Python:
3.11.18
3.12.16
3.13.18
3.14.11
3.15.3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/uv

[notice] A new release of pip is available: 26.2.2 -> 26.3.1
[notice] To update, run: /tmp/claude-1001/v/ve/bin/python3 -m pip install --upgrade pip
ok
Shell cwd was reset to
```

**Agent calls Bash**

```bash
cd $TMPDIR/v && timeout 100 ./ve/bin/python t.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/v && time timeout 100 ./ve/bin/python u.py
```

**Agent calls Bash**

```bash
cd $TMPDIR/v && nproc; sed -i 's/default_rng(1)/default_rng(int(sys.argv[1]))/; s/,60),)/,int(sys.argv[2])),)/' w.py
time ( for s in 1 2 3; do timeout 170 ./ve/bin/python w.py $s 20 > w$s.txt 2>&1 & done; wait ); cat w1.txt; grep cluster w2.txt w3.txt
```

```
1242
['CHANGES', 'README', 'dataset_description.json', '.gitattributes', 'participants.json', 'participants.tsv', 'task-SLD_bold.json', 'task-SLD_events.json', 'task-SLI_bold.json', 'task-SLI_events.json', 'task-SSD_bold.json', 'task-SSD_events.json', 'task-SSI_bold.json', 'task-SSI_events.json', 'task-VLD_bold.json', 'task-VLD_events.json', 'task-VLI_bold.json', 'task-VLI_events.json', 'task-VSD_bold.json', 'task-VSD_events.json', 'task-VSI_bold.json', 'task-VSI_events.json']
['phenotype/ses-T2/adhd-rs.json', 'phenotype/ses-T2/adhd-rs.tsv', 'phenotype/ses-T2/awma-s.json', 'phenotype/ses-T2/awma-s.tsv', 'phenotype/ses-T2/bis_bas.json', 'phenotype/ses-T2/bis_bas.tsv', 'phenotype/ses-T2/cpt-II.json', 'phenotype/ses-T2/cpt-II.tsv', 'phenotype/ses-T2/ksads-pl.json', 'phenotype/ses-T2/ksads-pl.tsv', 'phenotype/ses-T2/wasi.json', 'phenotype/ses-T2/wasi.tsv', 'phenotype/ses-T2/wj-III.json', 'phenotype/ses-T2/wj-III.tsv', 'phenotype/ses-T1/adhd-rs.json', 'phenotype/ses-T1/adhd-rs.tsv', 'phenotype/ses-T1/awma-s.json', 'phenotype/ses-T1/awma-s.tsv', 'phenotype/ses-T1/bis_bas.json', 'phenotype/ses-T1/bis_bas.tsv', 'phenotype/ses-T1/cpt-II.json', 'phenotype/ses-T1/cpt-II.tsv', 'phenotype/ses-T1/ctopp.json', 'phenotype/ses-T1/ctopp.tsv', 'phenotype/ses-T1/developmental_history_questionnaire.json', 'phenotype/ses-T1/developmental_history_questionnaire.tsv', 'phenotype/ses-T1/ksads-pl.json', 'phenotype/ses-T1/ksads-pl.tsv', 'phenotype/ses-T1/towre.json', 'phenotype/ses-T1/towre.tsv', 'phenotype/ses-T1/wasi.json', 'phenotype/ses-T1/wasi.tsv', 'phenotype/ses-T1/wj-III.json', 'phenotype/ses-T1/wj-III.tsv']
Counter({'ses-T1': 1171})

## task-SLI_bold.json
{"TaskName": "VisuoSpatial Working Memory, Large Reward, Immediate Feedback", "Instructions": "Press the first finger if letters are in the same position and every time the cross turns red. Press the second finger if letters are NOT in the same position. Respond as fast as you can! Remember, the better you do the more money you can m
[... 43 more lines not kept]
```

```
A 0.875 0.875 0.12499999999999994 0.5
             F       p     est  df
G       1.4073  0.2567 -0.3191  13
GxR     1.2789  0.2785 -0.6877  13
R       3.2391  0.0951 -0.5472  13
GxF     0.1973  0.6642  0.1657  13
F      10.4814  0.0065  0.6039  13
GxFxR   0.0465  0.8327  0.0713  13
FxR     0.6074  0.4497  0.1288  13
GxFxR t^2 0.04645214646773571
FxR F 0.607370226488295
ST err before/after [0.18812375 0.09420128] [0.0029093  0.00211216]
(139, 6) 1.383545378974799
glm contrast (1.0) 1.0042462 0.10647192 rho 0.33868061903979785
1-back omitted 1.264567
params roundtrip [0. 0. 0. 0. 0. 0.]
realign [ 0.9891 -0.8265  2.0021  0.03   -0.0102  0.0206] true [ 1.   -0.8   2.    0.03 -0.01  0.02]

real	0m1.227s
user	0m1.047s
[... 2 more lines not kept]
```

```
4

real	0m16.457s
user	0m53.320s
sys	0m1.067s
77249
two any-cluster rate both signs (nominal ~.10) 0.0 peak 0.05 fwhm [4.00595784 4.30049835 3.22576995]
    sign  label  size  x   y   z          t  p_peak  p_cluster
13     1     29   613  8 -32  14  83.261159     0.0   0.000027
0.21552923614142377 0.8793108051168681 {'l-MFG': 7, 'r-MFG': 6, 'r-AntI': 2, 'MeOFC': 6}
100
w2.txt:two any-cluster rate both signs (nominal ~.10) 0.0 peak 0.0 fwhm [4.00150982 4.29803209 3.22817908]
w2.txt:    sign  label  size  x   y   z           t  p_peak  p_cluster
w3.txt:two any-cluster rate both signs (nominal ~.10) 0.05 peak 0.05 fwhm [4.01180792 4.30808908 3.22788467]
w3.txt:    sign  label  size   x   y   z          t    p_peak  p_cluster
Shell cwd was reset to
```

**Agent calls Bash**

```bash
grep -c '^- id: ' hammer-2015.yaml; python3 - <<'E'
import json,base64,os
nb=json.load(open('reproduce_hammer_2015.ipynb'));k=0
for i,c in enumerate(nb['cells']):
    for o in c.get('outputs',[]):
        p=o.get('data',{}).get('image/png')
        if p: k+=1; f=os.environ['TMPDIR']+f'/fig{k}.png'; open(f,'wb').write(base64.b64decode(p if isinstance(p,str) else ''.join(p))); print(i,f)
E
cd $TMPDIR/v && timeout 60 ./ve/bin/python - <<'E'
import sys; sys.path.insert(0,'
import hammer as h, collections
f=h.files(); T=list(h.TASKS.values()); subs=sorted({n.split('/')[0] for n in f if n.startswith('sub-')})
print(len(subs), sum(all(f"{s}/ses-T1/func/{s}_ses-T1_task-{t}_bold.nii.gz" in f for t in T) for s in subs))
print(collections.Counter(n.split('_')[-1] for n in f if n.startswith('sub-')), [n for n in f if 'run-' in n][:5], [n for n in f if n.startswith('derivatives')][:5])
E
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/fig2.png"
}
```

```
55
144 /tmp/claude-1001/fig1.png
144 /tmp/claude-1001/fig2.png
79 59
Counter({'bold.nii.gz': 546, 'events.tsv': 546, 'T1w.nii.gz': 79}) [] []
Shell cwd was reset to
```

Result: no output.

**Agent**

# Verification report, round 1: Hammer et al. (2015) on ds002424 v1.2.0

I judged on the notebook's main analysis: the strict sample (19 ADHD, 20 NC), reading (a) of each open detail, and corrected p-values. Where another reading changes the outcome, I say so. The claims file has 55 claims. My outcomes are 19 reproduced, 9 partially reproduced, 27 not reproduced and 0 blocked.

## A. Outcomes

Cell numbers are 0-based indices. "px4" is the Bonferroni-corrected p.

| Claim | Outcome | Reason |
|---|---|---|
| table1-adhd-symptoms | partially_reproduced | Both tests hold (p ≤ 1e-13). The ADHD K-SADS mean is 15.42, outside 14.4 ± 0.49 (cell 21). |
| table1-iq-lower-in-adhd | partially_reproduced | p = 0.032 with ADHD lower. The ADHD mean is 108.4, outside 103.0 ± 3.7 (cell 23). |
| table1-age-matched | partially_reproduced | p = 0.37. The NC mean is 10.63, outside 10.9 ± 0.22 (cell 25). |
| table1-no-head-movement-difference | reproduced | 0 of 12 tests are significant under (a) and (b) (cell 27). In the wide sample, reading (b) gives one. |
| head-displacement-below-voxel | reproduced | Group means are at most 0.43, 0.52 and 1.58 mm (cell 29). Reading (b) fails: 12 of 156 scans reach a voxel's size. |
| fixation-near-ceiling | reproduced | 0.959 and 0.990 over all trials; 0.903 and 0.981 on colour changes (cell 32). |
| table2-aprime-means | not_reproduced | 2 of 8 means are within tolerance (cell 34). The matched `table1` set reaches 4 of 8, but it is not an O1 reading. |
| aprime-three-way-interaction | not_reproduced | p = 0.36; no sample or O2 reading falls below 0.10 (cell 37). |
| aprime-group-by-feedback | not_reproduced | F = 0.00, p = 0.999; the lowest p in any variant is 0.43 (cell 39). |
| aprime-reward-main-effect | reproduced | p = 0.023, large reward higher (cell 41). It depends on the sample: wide gives 0.073, `table1` 0.076. |
| aprime-group-main-effect | reproduced | p = 0.004, NC higher; holds in every variant (cell 43). |
| fig2a-adhd-best-with-large-reward-feedback | not_reproduced | LR-FB has the highest mean, but no test is significant even uncorrected (lowest p 0.072, cell 46). |
| fig2a-adhd-single-factor-no-gain | reproduced | Uncorrected p = 0.57 and 0.47 (cell 48). |
| fig2a-nc-best-with-large-reward-no-feedback | not_reproduced | LR-noFB has the highest mean, but p = 0.70, 0.48 and 0.16 (cell 50). |
| fig2a-nc-above-adhd-three-conditions | partially_reproduced | Only SR-FB passes (px4 = 0.016). The others are 0.086 and 0.090 (cell 52). |
| fig2a-large-reward-feedback-near-significant | reproduced | px4 = 0.152, not below 0.10 (cell 54). It is 0.013 in the `table1` set. |
| table2-hit-rate-means | not_reproduced | 2 of 8 are within tolerance (cell 56); the `table1` set reaches 6. |
| hit-rate-three-way-interaction | not_reproduced | p = 0.155 (cell 58). The wide sample gives p = 0.043 in the right direction, which would be reproduced. |
| hit-rate-group-by-feedback | not_reproduced | p = 0.42; the lowest in any variant is 0.30 (cell 60). |
| hit-rate-group-main-effect | reproduced | p = 0.005, NC higher (cell 62). |
| fig2b-group-differences-except-large-reward-feedback | partially_reproduced | LR-FB is not significant (0.45). LR-noFB (0.005) and SR-FB (0.035) pass; SR-noFB (0.089) does not (cell 64). |
| fig2b-adhd-highest-with-large-reward-feedback | partially_reproduced | LR-FB has the highest mean (0.542) with no significant test. The criterion counts this as partial (cell 66). |
| fig2b-nc-no-condition-differences | reproduced | No corrected p is below 0.37; the lowest uncorrected is 0.092 (cell 68). |
| hit-rate-nc-above-chance | reproduced | All px4 ≤ 0.021 (cell 70). Only LR-noFB is below 0.001. Chance is 0.5, as in the paper. |
| hit-rate-adhd-above-chance-only-large-reward-feedback | not_reproduced | LR-FB: mean 0.542, t = 0.71, px4 = 1 (cell 72). |
| table3-symptoms-predict-accuracy | not_reproduced | All r are negative, but only SR-FB of the three is significant (0.016; the others 0.117 and 0.119). Partial needs two (cell 74). |
| table3-iq-does-not-predict-accuracy | reproduced | Lowest px4 = 0.063 (cell 76). Wide with O2b gives 0.039. |
| reaction-time-no-differences | reproduced | No effect is below 0.05 on means, but not all exceed 0.20 (lowest 0.122). The hits-median variant has Reward p = 0.047 (cell 78). |
| table4-activated-network-nc | partially_reproduced | 5 of 9 found (cell 84). O8b finds 8, which would be reproduced; the wide sample finds 4. |
| table4-deactivated-network-nc | partially_reproduced | 5 of 9 found (cell 86). Movement regressors (O6b) leave 1. |
| fig3ab-nc-broader-task-response | reproduced | 15 against 4 clusters, and 10 against 2 regions; holds in every variant (cell 88). |
| fig3b-adhd-greater-posterior-deactivation | not_reproduced | No region holds in any variant; NC has more voxels wherever either group has any (cell 90). |
| table5-mfg-group-by-feedback | not_reproduced | G×F p = 0.16 and 0.33; none significant in any variant (cell 94). |
| table5-meofc-group-reward-feedback | not_reproduced | p = 0.86 and 0.31 (cell 96). |
| table5-right-insula-three-way | not_reproduced | p = 0.23 (cell 98). A Feedback main effect appears instead (p = 0.006). |
| table5-other-frontal-no-effects | not_reproduced | l-AntI has a Reward effect, p = 0.017 (cell 100). |
| fig3c-mfg-group-difference-without-feedback | reproduced | Both no-feedback differences are larger in both fROIs (cell 102). Only r-MFG LR-noFB is significant. |
| fig3c-meofc-group-difference-small-reward-feedback | not_reproduced | SR-FB px4 = 0.56, and NC's largest deactivation is in SR-noFB (cell 104). |
| fig3c-right-insula-group-difference-large-reward-no-feedback | not_reproduced | px4 = 1.0 in LR-noFB (cell 106). |
| fig3c-six-frontal-group-differences | not_reproduced | 2 of 6 (MeFG, r-MFG); partial needs 3 (cell 108). O4b, O8b and grown regions reach 3 or 4. |
| rena-three-way-interaction | not_reproduced | p = 0.40 (cell 112). Only O4b combined with O11b falls below 0.10 (0.060). |
| rena-group-by-feedback | not_reproduced | p = 0.46; the lowest in any variant is 0.105 (cell 114). |
| rena-group-by-reward | not_reproduced | p = 0.94 (cell 116). |
| rena-group-main-effect | reproduced | p = 0.0004, ADHD lower; holds in every variant (cell 118). |
| fig4a-adhd-highest-with-large-reward-feedback | not_reproduced | LR-FB is highest by 0.004. The one uncorrected result (p = 0.034) becomes 0.14 corrected (cell 120). Reading O3b would make it partial. |
| fig4a-nc-no-condition-differences | reproduced | The lowest uncorrected p is 0.134 (cell 122). |
| fig4a-group-differences-except-large-reward-feedback | partially_reproduced | LR-FB 0.32 and LR-noFB 0.002, but SR-noFB 0.091 and SR-FB 0.077 (cell 124). Several variants pass all three. |
| fig4b-no-within-group-correlation | reproduced | Lowest px4 = 0.87 (cell 126). |
| all-trials-qualitatively-similar | reproduced | 6 of 6 kept (cell 128). Five of the six were non-significant to begin with, so this is weak evidence. |
| fig5a-right-spl-group-difference | not_reproduced | No significant cluster includes r-SPL in any variant (cell 132). |
| fig5c-left-temporal-group-difference | not_reproduced | No significant cluster (cell 134). O9b gives one of the expected sign with 44 STG and 50 MTG voxels, p = 0.022, which would be reproduced. |
| fig5-no-group-difference-large-reward-feedback | reproduced | 0 clusters, lowest p 0.38 (cell 136). Weak evidence, because no condition has a cluster. |
| fig5-group-differences-other-conditions | not_reproduced | 0 of 3 conditions (cell 138). O4b, O9b and "1-back not modelled" give 2, which would be partial. |
| fig5-prefrontal-differences-restricted | not_reproduced | None of the five detected (cell 140). O4b detects 3, which would be partial. |
| fig5e-parietal-temporal-patterns | not_reproduced | r-AntI is largest in SR-FB and MeOFC in SR-noFB, so neither pair holds (cell 142). |

## B. Problems

1. **[affects a conclusion] The main sample is narrower than the claims file's O1(b)** (`select`, cells 3 and 18).
   - O1(b) lists the K-SADS cut-offs, combined type, right-handedness and four tasks. That corresponds to the `wide` sample.
   - `strict` also requires a prior diagnosis, no anxiety or depression, and a reviewed file. The paper's text supports most of this, but the notebook does not flag it as a departure from O1(b).
   - Using `wide` would move aprime-reward-main-effect to not reproduced and hit-rate-three-way-interaction to reproduced.

2. **[affects a conclusion] Two ADHD boys are dropped from the behavioural claims because of movement** (cell 18).
   - sub-12 (10 images over 4 mm) and sub-57 (10 and 12) barely exceed the paper's "up to 9", counted with the notebook's own realignment.
   - The paper gives no movement exclusion for behaviour.
   - Without them, ADHD sets of 17 that fit Table 1 fall from 5058 (cell 9) to 82 (cell 80). The paper's sample may well have included at least one of them.
   - No variant keeps them. Several behavioural results are borderline (px4 of 0.086 to 0.090), so outcomes could shift. The head-movement claims are also tested after removing the worst movers.

3. **[affects a conclusion] The 1-back block is a modelling choice not stated as an assumption** (`design`, `MAIN`).
   - Each scan holds a 1-back block that the paper never mentions. The main model gives it a regressor, which is reasonable, and a variant omits it.
   - The variant matters: fig5-no-group-difference-large-reward-feedback flips to not reproduced (a 560-voxel cluster, p < 0.0001). fig5-group-differences-other-conditions rises to partial.

4. **[affects a conclusion] Imaging outcomes depend on the reading**, so each should be reported with its variants.
   - O8b changes table4-activated-network-nc.
   - O9b changes fig5c-left-temporal-group-difference.
   - O4b changes fig5-prefrontal-differences-restricted and fig3c-six-frontal-group-differences.
   - O6b and O10b change fig5-no-group-difference-large-reward-feedback.

5. **[does not affect a conclusion] Three of the seven frontal fROIs are not Table 4 clusters recovered here** (`regions`, `grow`, cell 92).
   - MeFG, l-AntI and r-AntOFC are regions grown to the printed volume. MeFG is grown where the best t is only 2.31.
   - The rule is stated. table5-other-frontal-no-effects also fails with 8 mm spheres (l-AntI Feedback p = 0.020).

6. **[does not affect a conclusion] Winsorising changes far more data than in the paper** (`rena`, cell 110). Values are replaced in 13 boys, against one in the paper. The rule follows the text literally, so the beta distributions differ from the authors'.

7. **[does not affect a conclusion] The reference image may be a different one** (`REF = 23`). The files have 139 volumes because 6 of 145 were discarded. The paper's 24th image could be the file's 18th. This is not stated, and it could move the borderline counts in problem 2.

8. **[does not affect a conclusion] The implicit mask removes much of some Table 4 regions** (cells 84 and 86). Only 14% of the r-IOC neighbourhood, 33% of l-Angular and 58% of r-AntOFC is searched. Finding them all would still give 6 and 7 of 9, which is partial.

9. **[does not affect a conclusion] The onset check is coarse** (cell 14). It uses four scans and 4 s steps. It rules out a 12 s offset but not one of about 2 s.

10. **[does not affect a conclusion] The r-SPL "cluster" in cell 142 is not meaningful.** It has 32 voxels, 1 of them in r-SPL, at p = 0.999. The claim already fails on r-AntI and MeOFC.

11. **[does not affect a conclusion] Reporting gaps.**
    - Cell 10 says both sample variants are "shown throughout". Cells 21 to 29 omit `table1`, and cells 29 and 32 show only the strict sample.
    - Cell 78 drops two boys from the hits analysis without saying why.
    - Cells 120 and 122 print only uncorrected p-values, although the corrected test is the main one.

**Claims file against the paper:** I found no misreading. The quotes, tolerances and Table 4 coordinates I compared agree with the text.

**Checks that passed:**
- On synthetic data, `aprime`, `anova`, `slice_timing`, `params`, `Aligner`, `design` with `glm`, the sign of `two_sample`, and `rena` behaved correctly.
- The random field formulas match SPM's as I know them. In 60 null simulations the cluster test was conservative: 1 had a significant cluster, against about 6 expected.
- The archive's sidecars confirm the task mapping, sex and handedness codes, slice times and symptom threshold.
- There is no training/test split to leak. fROIs come from NC data only, as in the paper, and this favours NC in group comparisons.

**Blocked claims:** the notebook treats none as blocked. The archive listing agrees that the needed files exist: 79 subjects, 59 with all four visuospatial scans.

## C. What I could not check

- **Behaviour with sub-12 and sub-57 included.** Rerunning cells 34 to 78 with them kept would settle problem 2.
- **Registration quality.** Only a correlation per boy is printed (sub-38, a main-sample NC boy, is lowest at 0.77). Overlays of each T1 and mean EPI on the template would show it.
- **Sensitivity of group results to the registration seed.** Cell 16 shows median shifts of up to 1 mm in one boy, but no group map was rerun with another seed.
- **Agreement with SPM8 itself.** One boy's contrast map or realignment parameters from SPM8 would test the reimplementation on real data.
- **The paper's actual 34 boys, and the figure-only p-values.** The dataset does not mark the boys, and the figure images were not supplied.
- **The K-SADS file.** I did not refetch it, so the HTTP 500 and the matching hash rest on cell 5.

## End of run

23 turns, 4 minutes, $2.45 at API prices, result: success.
