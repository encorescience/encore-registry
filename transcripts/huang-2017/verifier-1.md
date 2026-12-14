# huang-2017 · verifier-1 · run 49178907891

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs docs/archives 2>/dev/null
```

```
Exit code 2
total 168
drwxr-xr-x 6 runner runner   4096 Dec 13 23:59 .
drwxr-xr-x 8 runner runner   4096 Dec 13 23:59 ..
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 13 23:25 .bash_profile
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 13 23:25 .bashrc
drwxr-xr-x 5 runner runner   4096 Dec 13 23:59 .claude
-rw-r--r-- 1 runner runner      0 Dec 13 23:59 .env
-rw-r--r-- 1 runner runner      0 Dec 13 23:59 .env.development
-rw-r--r-- 1 runner runner      0 Dec 13 23:59 .env.development.local
-rw-r--r-- 1 runner runner      0 Dec 13 23:59 .env.local
-rw-r--r-- 1 runner runner      0 Dec 13 23:59 .env.production
-rw-r--r-- 1 runner runner      0 Dec 13 23:59 .env.production.local
-rw-r--r-- 1 runner runner      0 Dec 13 23:59 .env.test
-rw-r--r-- 1 runner runner      0 Dec 13 23:59 .env.test.local
drwx------ 2 runner runner   4096 Dec 13 23:59 .git
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 13 23:25 .gitconfig
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 13 23:25 .github
-rw-r--r-- 1 runner runner      0 Dec 13 23:59 .gitmodules
crw-rw-rw- 1 nobody nogroup  1, 3 Dec 13 23:25 .idea
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat huang-2017.yaml
```

```
<persisted-output>
Output too large (39.2KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9b1f939d-bce9-4b35-8437-bd7d68bbd941/tool-results/bzwgvhdj8.txt

Preview (first 2KB):
# Claims for Huang, Liu, Lafon, Friedman, Dayan, Wang, Bikson, Doyle, Devinsky & Parra (2017),
# eLife 6:e18834, "Measurements and models of electric fields in the in vivo human brain during
# transcranial electric stimulation", doi:10.7554/elife.18834, on CRCNS data set tes-1
# (doi:10.6080/K0XW4GQ1).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-13,
# protocol as stated in docs/protocol.md (Reader), version pilot-20.
#
# Text read: the version of record (PMC5370189, open access), JATS XML flattened to text under
# paper/: main text, Materials and methods, the legends of Figures 1 to 9, of Figure 8, figure
# supplement 1 and of Figure 5, source data 1 (animations), and Table 1. The paper has no other
# supplementary file. No PDF was supplied. The text of the Figure 2 legend lacks its panel A (the
# P014 montages), so the positions of the P014 montages B to D are not given in words.
# The published correction (eLife 2018, doi:10.7554/eLife.35178) was not supplied and was not
# read. The data set's descriptor says its voltages were updated to follow that correction, so
# numbers recorded here are those of the original version of record and may differ from the
# corrected ones. The descriptor (paper/tes-1.data-description.txt) was read only to know what
[... 11 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat tes.py
```

```
"""Loading and measures for CRCNS tes-1 (Huang, Liu et al. 2017, eLife 6:e18834).

The data set is unversioned (docs/archives/crcns.md). Its files are read from the public bucket
crcnsarchive, streamed: the tar.gz archives are decompressed as a stream, and only the members
needed are kept in memory.

- ``live/data.tar.gz``: the current release (descriptor version 0.92, "Recording data have been
  updated following the published Correction Notice").
- ``live/old/data.tar.gz``: the earlier release kept by CRCNS, with the voltages as they were
  before that update. The paper's numbers predate the correction, so magnitudes are computed on
  both.

Where each parameter comes from is said at the parameter: the claims file (which cites the
paper), a passage of the paper (author, step 1.6), an assumption, or a standard choice.
"""
import io
import tarfile
import time

import fsspec
[... 342 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_huang_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text']))
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain']))
            if 'image/png' in d: print('[image]')
        elif o.get('output_type')=='error': print('--ERR--',o['ename'],o['evalue'])
"
```

```
<persisted-output>
Output too large (60.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/9b1f939d-bce9-4b35-8437-bd7d68bbd941/tool-results/b8v0w9e0r.txt

Preview (first 2KB):
==================== 0 markdown
# Reproducing Huang, Liu et al. (2017) from CRCNS tes-1: recordings and literature-conductivity models

**Paper.** Huang Y, Liu AA, Lafon B, Friedman D, Dayan M, Wang X, Bikson M, Doyle WK, Devinsky O,
Parra LC (2017). Measurements and models of electric fields in the in vivo human brain during
transcranial electric stimulation. *eLife* 6:e18834.
[doi:10.7554/eLife.18834](https://doi.org/10.7554/eLife.18834). The claims file
(`claims/huang-2017.yaml`) was written from the version of record (PMC5370189), main text,
Methods, legends and Table 1. The published correction (doi:10.7554/eLife.35178) was not read.

**Data set.** CRCNS tes-1, [doi:10.6080/K0XW4GQ1](https://doi.org/10.6080/K0XW4GQ1), read from
the public bucket `crcnsarchive` under `tes-1/live/`. CRCNS data sets are not versioned
(`docs/archives/crcns.md`); the version is recorded as `unversioned`, with the MD5 sums of the
files read from the data set's `checksums.md5`:

| File | MD5 | What it is |
[... 14 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/9b1f939d-bce9-4b35-8437-bd7d68bbd941/tool-results/bzwgvhdj8.txt"
}
```

```
1	# Claims for Huang, Liu, Lafon, Friedman, Dayan, Wang, Bikson, Doyle, Devinsky & Parra (2017),
2	# eLife 6:e18834, "Measurements and models of electric fields in the in vivo human brain during
3	# transcranial electric stimulation", doi:10.7554/elife.18834, on CRCNS data set tes-1
4	# (doi:10.6080/K0XW4GQ1).
5	# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-12-13,
6	# protocol as stated in docs/protocol.md (Reader), version pilot-20.
7	#
8	# Text read: the version of record (PMC5370189, open access), JATS XML flattened to text under
9	# paper/: main text, Materials and methods, the legends of Figures 1 to 9, of Figure 8, figure
10	# supplement 1 and of Figure 5, source data 1 (animations), and Table 1. The paper has no other
11	# supplementary file. No PDF was supplied. The text of the Figure 2 legend lacks its panel A (the
12	# P014 montages), so the positions of the P014 montages B to D are not given in words.
13	# The published correction (eLife 2018, doi:10.7554/eLife.35178) was not supplied and was not
14	# read. The data set's descriptor says its voltages were updated to follow that correction, so
15	# numbers recorded here are those of the original version of record and may differ from the
16	# corrected ones. The descriptor (paper/tes-1.data-description.txt) was read only to know what
17	# the data set holds; no claim comes from it.
18	#
19	# Code: the paper links no analysis code. Models were built with SPM8, ScanIP v4.2 and Abaqus
20	# v6.11 and fitted with Matlab's Pattern Search (Methods, Computational current-flow models).
[... 595 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/9b1f939d-bce9-4b35-8437-bd7d68bbd941/tool-results/b8v0w9e0r.txt"
}
```

```
1	==================== 0 markdown
2	# Reproducing Huang, Liu et al. (2017) from CRCNS tes-1: recordings and literature-conductivity models
3	
4	**Paper.** Huang Y, Liu AA, Lafon B, Friedman D, Dayan M, Wang X, Bikson M, Doyle WK, Devinsky O,
5	Parra LC (2017). Measurements and models of electric fields in the in vivo human brain during
6	transcranial electric stimulation. *eLife* 6:e18834.
7	[doi:10.7554/eLife.18834](https://doi.org/10.7554/eLife.18834). The claims file
8	(`claims/huang-2017.yaml`) was written from the version of record (PMC5370189), main text,
9	Methods, legends and Table 1. The published correction (doi:10.7554/eLife.35178) was not read.
10	
11	**Data set.** CRCNS tes-1, [doi:10.6080/K0XW4GQ1](https://doi.org/10.6080/K0XW4GQ1), read from
12	the public bucket `crcnsarchive` under `tes-1/live/`. CRCNS data sets are not versioned
13	(`docs/archives/crcns.md`); the version is recorded as `unversioned`, with the MD5 sums of the
14	files read from the data set's `checksums.md5`:
15	
16	| File | MD5 | What it is |
17	|---|---|---|
18	| `live/data.tar.gz` | 16f7c143bc706d521345f3066f09ffa4 | current release (descriptor version 0.92) |
19	| `live/old/data.tar.gz` | 3c3ebe296126c3163f9af1c4f1d457f3 | the earlier release CRCNS keeps under `old/` |
20	
[... 939 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat paper/tes-1.data-description.txt; wc -c paper/*
```

Result: not kept, because it reads the paper's text.

**Agent**

Read the notebook, helper and claims. Now checking paper passages on voltage scale and pairing.

**Agent calls Bash**

```bash
cd  grep -n -o -i ".\{250\}\(mV\|V/m\|closest electrode\|polarity\|sign of\|phase\|peak\|amplitude\).\{200\}" paper/10.7554-elife.18834.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 250,262p paper/10.7554-elife.18834.txt; grep -n -o -i ".\{300\}\(sinusoid\|Figure 3\b\|Figure 5\. \|calibrat.\{0,10\} to 1 mA\|divided by\).\{300\}" paper/10.7554-elife.18834.txt | head
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -o -i ".\{900\}t (89).\{300\}" paper/10.7554-elife.18834.txt; grep -n -o -i ".\{400\}\(MNI\).\{400\}" paper/10.7554-elife.18834.txt | head -8
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  grep -n -o -i ".\{300\}\(subgaleal\|2.5 × 10\|10 −14\|silastic\).\{300\}" paper/10.7554-elife.18834.txt | head; grep -n -o -i ".\{200\}\(resolution\|1 mm 3\|mesh\).\{200\}" paper/10.7554-elife.18834.txt | head -8
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  sed -n 277,290p paper/10.7554-elife.18834.txt | cut -c1-3000; python3 -c "import pyamg, scipy; print(pyamg.__version__, scipy.__version__)"
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/t.py <<'EOF'
import sys; sys.path.insert(0,'.')
import numpy as np, scipy.sparse.linalg as sl
import tes
seg=np.zeros((22,42,22),np.uint8)
seg[1:21,1:41,1:21]=7
seg[1:21,1,1:21]=1; seg[1:21,40,1:21]=1
for z,(sig,label) in [((1,1,1),(1.0,7)),((1,1.5,1),(1.0,7))]:
    m=tes.Model(seg,z)
    A=m.matrix({7:sig,**{k:v for k,v in tes.LITERATURE.items() if k!=7}})
    x=sl.spsolve(A.tocsc(),m.rhs)
    full=np.zeros(m.N); full[m.keep]=x[m.num[m.keep]]; full[m.ai]=x[m.num[m.ai[0]]]
    V=np.full(seg.shape,np.nan); V[m.node]=full
    L=39*z[1]*1e-3; Aa=20*20*z[0]*z[2]*1e-6
    print(z,'anode V',V[10,40,10],'expected',1e-3*L/(sig*Aa),'cathode',V[10,1,10])
    a,c=tes.stim_electrodes(seg); print(' anode y',np.argwhere(a)[:,1].mean())
# two-material in series
seg2=seg.copy(); seg2[1:21,2:21,1:21]=9
m=tes.Model(seg2); A=m.matrix(tes.LITERATURE); x=sl.spsolve(A.tocsc(),m.rhs)
print('series check anode V', x[m.num[m.ai[0]]])
# expected: links: cathode->first skull: s=0.01; skull-skull 18 links; skull->GM harmonic; GM ... 
Aa=4e-4; h=1e-3
R=h/(0.01*Aa)+18*h/(0.01*Aa)+h/((2*0.01*0.276/(0.286))*Aa)+19*h/(0.276*Aa)
print('expected',1e-3*R)
# pairs / r_and_slope
import pandas as pd
d=pd.DataFrame({'name':['G1','G2','G3','D1','D2'],'mx':0,'my':0,'mz':0,'vx':[0,10,25,0,4],'vy':0,'vz':0,'v':[1.,2.,4.,0.,1.]})
d=tes.annotate(d); print(d)
print(tes.pairs(d)); print(tes.pairs(d,count='undirected')); print(tes.pairs(d,coords='nominal'))
print(tes.r_and_slope([1,2,3,4],[2,4,6,8.5]))
EOF
python3 $TMPDIR/t.py
```

```
Exit code 1
Traceback (most recent call last):
  File "/tmp/claude-1001/t.py", line 2, in <module>
    import numpy as np, scipy.sparse.linalg as sl
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls /usr/bin/python* ~/.local/bin 2>/dev/null; which -a python3 python; pip --version 2>&1 | head -2; uv --version 2>&1
```

```
/usr/bin/python
/usr/bin/python3
/usr/bin/python3-config
/usr/bin/python3.14
/usr/bin/python3.14-config

/home/runner/.local/bin:
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
/bin/python
pip 26.3 from /opt/hostedtoolcache/Python/3.13.18/x64/lib/python3.13/site-packages/pip (python 3.13)
uv 0.13.15 (x86_64-unknown-linux-gnu)
```

**Agent calls Bash**

```bash
cd $TMPDIR && uv venv -q v 2>&1 | tail -1; . v/bin/activate && uv pip install -q numpy scipy pandas nibabel fsspec 2>&1 | tail -2; cd  && python $TMPDIR/t.py
```

```
(1, 1, 1) anode V 0.09749999999998978 expected 0.0975 cathode 0.0
 anode y 40.0
(1, 1.5, 1) anode V 0.1462499999999136 expected 0.14625000000000002 cathode 0.0
 anode y 40.0
series check anode V 5.051630434814509
expected 5.051630434782608
  name  mx  my  mz  vx  vy  vz    v array  num  depth   grid
0   G1   0   0   0   0   0   0  1.0     G    1  False  False
1   G2   0   0   0  10   0   0  2.0     G    2  False  False
2   G3   0   0   0  25   0   0  4.0     G    3  False  False
3   D1   0   0   0   0   0   0  0.0     D    1   True  False
4   D2   0   0   0   4   0   0  1.0     D    2   True  False
   i  j   dist  depth
0  0  1  0.010  False
1  1  0  0.010  False
2  3  4  0.004   True
3  4  3  0.004   True
   i  j   dist  depth
0  0  1  0.010  False
1  3  4  0.004   True
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://crcnsarchive.s3-us-west-2.amazonaws.com/?list-type=2&prefix=tes-1/" | python3 -c "import sys,re; t=sys.stdin.read(); [print(k,s) for k,s in re.findall(r'<Key>(.*?)</Key>.*?<Size>(\d+)</Size>',t)]"; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/tes-1/live/filelist.txt | head -100; curl -s https://crcnsarchive.s3-us-west-2.amazonaws.com/tes-1/live/old/0_README.txt
```

Result: the fetched text is not kept.

**Agent**

**Verifier report, round 1: Huang, Liu et al. 2017 (eLife 6:e18834) on CRCNS tes-1**

The claims file has 25 claims. The notebook tests 4 of them, blocks 7 for missing data and blocks 14 as too large to run.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| electrode-counts | reproduced | Cell 23: all ten per-subject usable and recorded counts and both totals (1205 of 1380) match exactly, under all three P014 readings and in both releases. |
| fig3a-linear-with-intensity | blocked (data_missing) | I checked the archive (S3 listing and filelist.txt): there is one 1 mA-calibrated value per electrode, with no per-current values and no raw recordings. |
| fig3b-frequency-drop | blocked (data_missing) | Same as above: there are no per-frequency values. |
| fig3c-stability | blocked (data_missing) | Same as above: there are no per-session values. |
| voltage-correlation | blocked (too_large) | It needs the optimized conductivities, which were not run. The reason given is the run-time budget, not the size of the data (problem 5). |
| fig5e-p03-field-correlation | blocked (too_large) | The r part needs the optimized model. The N part can be tested from the recordings: cell 26 gives 69 pairs for P03 (voxel distances, each electrode counted with its own pair), outside 45 ± 4.5. The other pair-counting readings are not output for P03. |
| field-correlation-per-subject | blocked (too_large) | Needs the optimized and median conductivities. |
| fig5fg-pooled-correlation | blocked (too_large) | The r values need the optimized model. Cell 25 already shows the pair counts. No reading puts the cortical N inside 405 ± 40.5: 453, 259, 253, 135, 863 and 648 with the mid-line P014 montage, 591 and 340 with all four. The depth N is inside 164 ± 16.4 only under voxel distances with directed pairs (176 with the mid-line montage). |
| depth-fields-as-strong | reproduced | Cell 25 gives cortical and depth SDs of 0.0593 and 0.0658 V/m on the current release. That reading uses voxel distances, directed pairs and P014B, and the ratio is 1.11 against the paper's 1.10. It also holds with pairs counted once. On the earlier ("old") release every SD is exactly half (0.030 and 0.033), so the outcome rests on which release matches the paper (problem 2). |
| fig6a-max-field-midline | blocked (too_large) | Needs the optimized conductivities. |
| p014-lateral-montages | blocked (too_large) | Needs the optimized conductivities. Cell 9 settles which montage is which: B is mid-line, A fronto-lateral, C lateral occipital. |
| max-field-08-at-2ma | blocked (too_large) | Needs the optimized conductivities. |
| prediction-error-maxima | blocked (too_large) | Needs the optimized conductivities. |
| fig6c-deep-field | blocked (too_large) | Needs the optimized conductivities. |
| fig7-literature-slopes | not_reproduced | Cell 28: no reading of the 24 has all three within tolerance. On the old release the three values are about 0.49–0.55, 0.40–0.42 and 0.32–0.39, all out. On the current release the mean voltage and field slopes are in (0.80–0.85 and 0.64–0.79), but the P03 field slope (0.97–1.09) is outside 0.72 ± 0.072. The Corrected P03 value (0.862 on the current release) is also out. |
| optimal-conductivities | blocked (too_large) | The conductivity search was not run. |
| median-better-distribution | blocked (too_large) | Needs the median of the optimized conductivities. |
| median-magnitude-not-different | blocked (too_large) | Needs the median of the optimized conductivities. |
| individual-anatomy-matters | reproduced (fragile) | Cell 32, with pairs chosen and spaced by MNI coordinates: own model higher, mean difference 0.057, t(89) = 3.91, p = 1.8e-4, which meets "p < 0.05 under one reading". The primary voxel-pair reading fails (cell 31: t(89) = 0.66, p = 0.51). The registration-matched control reverses the sign (own model read through MNI: t(89) = −2.19, p = 0.031). The nominal reading (p = 0.021) is implemented wrongly (problem 1). |
| extended-fov-better | blocked (data_missing) | Confirmed: there is no RMcut segmentation and the original field of view is not marked. Partly testable, but not checked (section C). |
| csf-matters-for-magnitude | blocked (data_missing) | Confirmed: the archive holds only the realistic-model segmentations. There is no intact model, and the craniotomy voxels are not marked. |
| three-layer-skull-no-gain | blocked (data_missing / methods_underspecified) | There is one skull label, and the spongiosa threshold is not reported. |
| dti-no-advantage | blocked (data_missing) | Confirmed: the archive has no DTI data. |
| calibrated-magnitude-unbiased | blocked (too_large) | Needs the median of the optimized conductivities. |
| peak-under-electrodes | blocked (too_large) | Needs the optimized conductivities. |

None of the claims involves a chance level.

### B. Problems

1. **[affects a conclusion]** `tes.pairs(coords="nominal")` does not implement the claims file's detail 3. That detail changes only the distance the voltage difference is divided by (10 or 5 mm); the pair is still the closest electrode within the radius. The helper instead pairs the next contact by index (+1, −1, +8, −8) and applies no radius test. On a synthetic strip it paired contacts 15 mm apart. Cortical pair counts rise to 648–1097. This is the reading that gives p = 0.021 for individual-anatomy-matters, and it also enters depth-fields-as-strong and fig7.
2. **[affects a conclusion]** Cell 0 assumes the earlier ("old") release holds the voltages the paper used, and calls the current release "twice the voltages". Cell 4 confirms the factor is exactly 2.0. But the notebook's own results point the other way: the paper's depth and cortical SDs are matched on the current release under the most natural reading, while the old release gives exactly half. The release question is never resolved, yet it decides depth-fields-as-strong and whether fig7 fails on all three numbers or only on one.
3. **[affects a conclusion]** individual-anatomy-matters, cells 31–32:
   - Other subjects' models are placed through an affine fitted by least squares to each subject's own electrode cloud (`tes.fit_affine`). This is an unvalidated assumption. The fit is extrapolated outside each implant's coverage and is not robust: P06 has a 40.5 mm maximum residual.
   - Own-model r uses native coordinates, while other-model r goes through this crude registration. Registration error alone therefore favours the own model.
   - The matched control (own model via MNI) was computed only for voxel pairs, where it reverses the sign. It is not given for the MNI-pair reading on which the claim passes.
4. **[affects a conclusion]** Cells 25–26 contain, or could easily contain, the pair counts that the claims file says can be checked from the recordings: N = 45 for P03, and 405 and 164 pooled. The notebook does not evaluate them against fig5e or fig5fg. Under the readings shown, the cortical count fails.
5. **[affects a conclusion]** Fourteen claims are blocked as "too_large" because of run time, not data size. The notebook's own figure (89 evaluations in 4.5 min at 2 mm for P03) implies a coarse search over 13 montages takes a few hours. The blocking is a budget choice and should be recorded as "other: run time".
6. **[does not affect a conclusion]** `tes.Model` matches the analytic resistance on synthetic bars. This holds for a uniform bar, a two-material series bar and anisotropic 1.5 mm voxels, to 1e-6 relative error. The anode is correctly identified as the pad with the larger y. The solver tolerance is checked in cell 18. The substitution of a voxel finite-volume model for the paper's FEM is stated.
7. **[does not affect a conclusion]** The model's sign is flipped per montage from the sign of the voltage correlation (cells 19–20). This is stated, and the paper says the sign was fitted but not how it was referenced; it changes only the sign. Treating the subgaleal electrodes as insulating is a stated, reasonable assumption.
8. **[does not affect a conclusion]** The Corrected-segmentation variant and the variant counting voxel coordinates from 0 (cell 29) are shown only per montage for four montages, not propagated to the aggregate criteria. The per-montage changes do not bring P03 inside tolerance.
9. **[does not affect a conclusion]** Using the MNI distance as a "localized coordinates" reading measures distances in normalized space, not physical ones. It is defensible for r but not for magnitudes.

### C. What I could not check

- **Which release the paper's numbers correspond to.** The correction (doi:10.7554/eLife.35178) was not supplied. Reporting both releases side by side for every criterion, with a statement of which one matches, would have settled problem 2 only if the correction's text were available.
- **I could not re-run any number.** I did not download the data. My checks are on the helpers with synthetic inputs and on the printed outputs.
- **Missing outputs that would have let me check more:**
  - per-subject pair counts for P03 under every reading, and pooled cortical and depth N checked against fig5e and fig5fg;
  - a corrected nominal reading (closest-within-radius pairs divided by the nominal distance);
  - own-via-MNI against other-model r for the MNI and nominal pair readings;
  - the fraction of co-registered electrodes that land in the other subject's brain, and the affine residuals after dropping outliers;
  - fig7 aggregates using the Corrected segmentations.
- **extended-fov-better.** Whether each subject's `P*mri.nii` is zero below the skull base was not checked. If it is, that would mark the original field of view and allow a truncated model (RMcut) to be approximated for that claim.

## End of run

17 turns, 4 minutes, $1.35 at API prices, result: success.
