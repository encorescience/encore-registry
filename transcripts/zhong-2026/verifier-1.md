# zhong-2026 · verifier-1 · run 48013851778

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper docs 2>&1
```

```
Exit code 2
total 268
drwxr-xr-x 6 runner runner    4096 Dec  8 07:57 .
drwxr-xr-x 8 runner runner    4096 Dec  8 07:57 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 07:47 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 07:47 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec  8 07:57 .claude
-rw-r--r-- 1 runner runner       0 Dec  8 07:57 .env
-rw-r--r-- 1 runner runner       0 Dec  8 07:57 .env.development
-rw-r--r-- 1 runner runner       0 Dec  8 07:57 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec  8 07:57 .env.local
-rw-r--r-- 1 runner runner       0 Dec  8 07:57 .env.production
-rw-r--r-- 1 runner runner       0 Dec  8 07:57 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec  8 07:57 .env.test
-rw-r--r-- 1 runner runner       0 Dec  8 07:57 .env.test.local
drwx------ 2 runner runner    4096 Dec  8 07:57 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 07:47 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 07:47 .github
-rw-r--r-- 1 runner runner       0 Dec  8 07:57 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 07:47 .idea
[... 23 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat zhong-2026.yaml
```

```
# Claims for Zhong, Katkov & Tsodyks (2026), "Synaptic Theory of Chunking in Working Memory",
# eLife, doi:10.7554/elife.109538, tested on DANDI:000207.
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"),
# 2026-11-10, protocol pilot-14 as stated in docs/protocol.md.
#
# Text read. paper/10.7554-elife.109538.txt, fetched from eLife's site. Its header says
# "version of record", but the page it holds is the eLife Reviewed Preprint version 1
# (doi:10.7554/eLife.109538.1, 9 January 2026, "Not revised"). It holds the main text, the
# Methods (sections A to E), the legends of Figures 1 to 4 and of the supplementary Figures S1
# to S3, and the Data availability statement. No PDF was supplied. The equations (1) to (15)
# and the values of Table I (simulation parameters) did not survive extraction; Eq. (1) is
# known from the text as M* = 2^(C-1) ("M ∗ = 24−1 = 8" for C = 4, and "M ∗ = 2C−1" in the
# Figure 4 legend, superscripts lost). Figure axes and plotted values could not be read.
#
# Code. The paper links none. Data availability says "The code for simulation will be made
# available in a Github repository at a later stage"; no analysis code for Figure 3 or Figure 4
# is named. No repository or commit was read.
#
# Data the paper used.
# - Figures 1, 2 and S1, S2 are numerical simulations of the rate model of Methods A, with the
[... 334 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat chunking.py
```

```
"""Loading and measures for testing Zhong, Katkov & Tsodyks (2026) on DANDI:000207.

The paper (eLife reviewed preprint, doi:10.7554/eLife.109538.1) reanalyses the human
medial temporal lobe single-neuron recordings of Zheng et al. 2022 (ref. [41], Nat Neurosci
25:358) for its Figure 3 and Figure S3. Files are streamed from the DANDI archive with
remfile, h5py and pynwb; nothing is written to disk.

Where each parameter comes from:

- VERSION: the version the paper cites (Methods E, "Data analyzed in Fig. 3 is downloaded
  from the DANDI Archive at https://dandiarchive.org/dandiset/000207/0.220216.0323").
- Cut times. The encoding table gives boundary1_time to boundary3_time per clip and the clip
  category stimCategory (0 NB, 1 SB, 2 HB). How they map to cuts is taken from the
  dataset's own example code (rutishauserlab/cogboundary-zheng, commit 60f7ece,
  B01_raster_psth_encoding_BAligned_BSep_NWB.m): for SB clips boundary1 to boundary3 are
  soft boundaries, for HB clips boundary1 is the hard boundary and boundary2, boundary3 are
  soft boundaries within the clip, for NB clips boundary1 is the virtual boundary in the
  middle of the clip; boundaries that do not exist are set to the clip's start time in this
  version (the code prunes them).
- Selection of boundary and onset neurons (claims fig3a-dip-after-boundary reading 1b and
[... 414 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_zhong_2026.ipynb'))
for i,c in enumerate(nb['cells']):
    print('='*20,i,c['cell_type'])
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        if 'text' in o: print('--OUT--');print(''.join(o['text'])[:6000])
        elif 'data' in o:
            d=o['data']
            if 'text/plain' in d: print('--OUT--');print(''.join(d['text/plain'])[:6000])
            if 'image/png' in d: print('[image]')
        elif o.get('output_type')=='error': print('ERR',o['ename'],o['evalue'])
"
```

```
<persisted-output>
Output too large (77.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/3462fc59-c428-45e6-a3e7-ae29faceb532/tool-results/b3l45k0nz.txt

Preview (first 2KB):
==================== 0 markdown
# Zhong, Katkov & Tsodyks (2026), "Synaptic Theory of Chunking in Working Memory", on DANDI:000207

- **Paper.** doi:10.7554/elife.109538. The claims file (`claims/zhong-2026.yaml`) was written from the
  text under `paper/`, the eLife Reviewed Preprint version 1 (doi:10.7554/eLife.109538.1), with its
  Methods A to E and the legends of Figures 1 to 4 and S1 to S3.
- **Dataset.** DANDI:000207, "Data for: Neurons detect cognitive boundaries to structure episodic
  memories in humans", version **0.220216.0323** (doi:10.48324/dandi.000207/0.220216.0323). This is the
  version the paper cites (Methods E, "Data analyzed in Fig. 3 is downloaded from the DANDI Archive at
  https://dandiarchive.org/dandiset/000207/0.220216.0323"), so it is pinned. Two later versions exist:
  0.220721.1915 has the same files with the same sizes, and 0.230530.1822 renames them and changes
  some (one is compared below, in the data check). The files are streamed; nothing is downloaded.
- **What the dataset can test.** The dataset is the single-neuron recordings of Zheng et al. 2022
  (ref. [41] of the paper), which the paper reanalyses for Figure 3 and Figure S3. The simulations
  (Figures 1, 2, S1, S2), the derivation of Eq. (1) and the reanalysis of published recall tables
  (Figure 4) do not use these data.
[... 12 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/3462fc59-c428-45e6-a3e7-ae29faceb532/tool-results/b3l45k0nz.txt"
}
```

```
1	==================== 0 markdown
2	# Zhong, Katkov & Tsodyks (2026), "Synaptic Theory of Chunking in Working Memory", on DANDI:000207
3	
4	- **Paper.** doi:10.7554/elife.109538. The claims file (`claims/zhong-2026.yaml`) was written from the
5	  text under `paper/`, the eLife Reviewed Preprint version 1 (doi:10.7554/eLife.109538.1), with its
6	  Methods A to E and the legends of Figures 1 to 4 and S1 to S3.
7	- **Dataset.** DANDI:000207, "Data for: Neurons detect cognitive boundaries to structure episodic
8	  memories in humans", version **0.220216.0323** (doi:10.48324/dandi.000207/0.220216.0323). This is the
9	  version the paper cites (Methods E, "Data analyzed in Fig. 3 is downloaded from the DANDI Archive at
10	  https://dandiarchive.org/dandiset/000207/0.220216.0323"), so it is pinned. Two later versions exist:
11	  0.220721.1915 has the same files with the same sizes, and 0.230530.1822 renames them and changes
12	  some (one is compared below, in the data check). The files are streamed; nothing is downloaded.
13	- **What the dataset can test.** The dataset is the single-neuron recordings of Zheng et al. 2022
14	  (ref. [41] of the paper), which the paper reanalyses for Figure 3 and Figure S3. The simulations
15	  (Figures 1, 2, S1, S2), the derivation of Eq. (1) and the reanalysis of published recall tables
16	  (Figure 4) do not use these data.
17	- **Outside material.** The Methods of [41] (PMC8966433), for how boundary, event and onset cells
18	  are selected, and its Supplementary Table 2 (per-subject counts of those cells), transcribed into the
19	  helper as reference values. The dataset's example code (github.com/rutishauserlab/cogboundary-zheng at
20	  commit 60f7ece3c51fb424aaca57b9daa41d19a9ef768c) for how the boundary columns map to cuts.
[... 580 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/3462fc59-c428-45e6-a3e7-ae29faceb532/tool-results/b3l45k0nz.txt",
 "offset": 600
}
```

```
600	def ranked_members(s, k_bnd, k_on):
601	    t, k, _ = s.cuts("all")
602	    inc_b, inc_o = [], []
603	    for sp in s.spikes:
604	        post = C.window_counts(sp, t, 0, 1); pre = C.window_counts(sp, t, -1, 0)
605	        inc_b.append((post - pre)[k > 0].mean() - (post - pre)[k == 0].mean())
606	        inc_o.append((C.window_counts(sp, s.clip_start, 0, 1) - C.window_counts(sp, s.clip_start, -1, 0)).mean())
607	    mb = np.zeros(len(s.spikes), bool); mb[np.argsort(inc_b)[::-1][:k_bnd]] = True
608	    mo = np.zeros(len(s.spikes), bool); mo[np.argsort(inc_o)[::-1][:k_on]] = True
609	    return mb, mo
610	
611	by_pat = {s.patient: s for s in usable}
612	rank_b, rank_o = {}, {}
613	for p in included_a:
614	    rank_b[p], rank_o[p] = ranked_members(by_pat[p], int(t.loc[p, "cut_neurons"]), int(t.loc[p, "onset"]))
615	rows = []
616	for subset, pats_r in (("included", included_a), ("clock shown", [p for p in included_a if p in clock_ok])):
617	  for cs in CUTSETS + ("nb",):
618	    for b in BINS:
619	        for sm in SMOOTH:
[... 242 more lines not kept]
```

**Agent**

Need full outputs of cells 3, 13, 19, 26, 28.

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_zhong_2026.ipynb'))
for i in [3,13]:
    for o in nb['cells'][i].get('outputs',[]):
        if 'text' in o: t=''.join(o['text']); print(i, t[-3500:])
"
```

```
3 5.0                 16     90  30  30  30       75       30  4.000-4.000  4.00-4.00  6.87-9.17           1.2       925.6   1.277000e-02  2.847929e+03            True    180          180                    0.0
9   sub-10  TWH116_CBID10  TWH116         10  P25Y   f     27             0.0                 27     90  30  30  30       75       30  4.000-4.000  4.00-4.00  6.87-9.17           1.1       891.9   1.169375e-02  2.884128e+03            True    180          180                    0.0
10  sub-11  TWH117_CBID11  TWH117         11  P68Y   F     14             5.0                  6     90  30  30  30       75       30  4.000-4.000  4.00-4.00  6.87-9.17           1.1       965.0   1.075272e-01  3.012875e+03            True    180          180                    3.0
11  sub-12   P64CS_CBID12   P64CS         12  P63Y   F     28            17.0                 11     90  30  30  30       75       30  4.000-4.000  4.00-4.00  6.87-9.17           1.1       991.5   4.110750e-03  2.844638e+03            True    180          180                    0.0
12  sub-13   P65CS_CBID13   P65CS         13  P55Y   F     48            33.0                 15     90  30  30  30       75       30  4.000-4.000  4.00-4.00  6.87-9.17           1.1       899.6   4.600750e-03  2.697148e+03            True    180          180                    0.0
13  sub-14  TWH120_CBID14  TWH120         14  P25Y   F     30             5.0                 18     90  30  30  30       75       30  4.000-4.000  4.00-4.00  6.87-9.17           1.1       904.1   1.342900e-02  2.675312e+03            True    180          180                    7.0
14  sub-15  TWH125_CBID15  TWH125         15  P24Y   M     31            11.0                 14     90  30  30  30       75       30  4.000-4.000  4.00-4.00  6.87-9.17           1.0      1023.2   6.405000e-04  3.073663e+03            True    180          180                    6.0
15  sub-16  TWH126_CBID16  TWH126         16  P25Y   M     14             5.0              
[... 30 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import json
nb=json.load(open('reproduce_zhong_2026.ipynb'))
for i in [19,26,28]:
    for o in nb['cells'][i].get('outputs',[]):
        if 'text' in o: t=''.join(o['text']); print('#####',i); print(t[5500:])
"
```

```
##### 19
e     partial
33      paired_pooled     included    all      10          0    pre         9         10      215     565     350 -0.875  True  1.064   True   False     partial
34      paired_pooled     included    all      10         50  whole         9         10      215     525     310 -0.693  True  0.773   True   False     partial
35      paired_pooled     included    all      10         50    pre         9         10      215     545     330 -2.015  True  2.476   True   False     partial
36      paired_pooled     included    all      25          0  whole         9         10      188     563     375 -1.073  True  1.192   True   False     partial
37      paired_pooled     included    all      25          0    pre         9         10      188     563     375 -1.504  True  1.793   True   False     partial
38      paired_pooled     included    all      25         50  whole         9         10      213     538     325 -0.655  True  0.864   True   False     partial
39      paired_pooled     included    all      25         50    pre         9         10      213     538     325 -2.002  True  2.946   True   False     partial
40      paired_pooled     included  first      10          0  whole         9         10      215     415     200 -0.772  True  0.739   True   False     partial
41      paired_pooled     included  first      10          0    pre         9         10      215     455     240 -0.911  True  0.933   True   False     partial
42      paired_pooled     included  first      10         50  whole         9         10      225     515     290 -0.754  True  0.953   True   False     partial
43      paired_pooled     included  first      10         50    pre         9         10      225     535     310 -2.107  True  3.066   True   False     partial
44      paired_pooled     included  first      25          0  whole         9         10      188     463     275 -1.003  True  1.100   True   False     partial
45      paired_pooled     included  first    
[... 196 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -c "
import numpy as np, chunking as C
rng=np.random.default_rng(0)
# sorted vs slightly unsorted
sp=np.sort(rng.uniform(0,1000,2000))
t=np.arange(5,995,10.)
a=C.window_counts(sp,t,0,1)
sp2=sp.copy(); i=1000; sp2[i],sp2[i+1]=sp2[i+1],sp2[i]
print('one swap diff', np.abs(C.window_counts(sp2,t,0,1)-a).sum())
# two segments concatenated (e.g. offset reset)
sp3=np.concatenate([sp[1000:],sp[:1000]])
print('segment swap diff', np.abs(C.window_counts(sp3,t,0,1)-a).sum(), a.sum())
# dip_ramp sanity
c=np.arange(-1,2,0.01)+0.005
b=np.exp(-((c-0.2)/0.05)**2); r=np.where(c<0.33,0,0)+0.0; r=-np.exp(-((c-0.33)/0.03)**2)+ (c>0.33)*(c-0.33)
print(C.dip_ramp(b,r,c))
# zscore
print(C.zscore(np.array([1.,2,3,4]),np.array([-1,-.5,.5,1]),'pre'))
"
```

```
Exit code 1
Traceback (most recent call last):
  File "<string>", line 2, in <module>
    import numpy as np, chunking as C
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  ls ~/.venv* /opt 2>/dev/null; which -a python3 python uv pip 2>/dev/null; (uv --version; pip --version) 2>&1 | head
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
pipx_bin
post-generation
primer
runner-cache
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python3
/usr/bin/python3
/bin/python3
/opt/hostedtoolcache/Python/3.13.18/x64/bin/python
/opt/hostedtoolcache/Python/3.13.18/x64/python
/usr/bin/python
[... 7 more lines not kept]
```

**Agent calls Bash**

```bash
cd  for p in /usr/bin/python3; do $p -c "import numpy; print(numpy.__version__)"; done 2>&1; uv venv $TMPDIR/v -q 2>&1 && uv pip install -q --python $TMPDIR/v/bin/python numpy scipy h5py remfile requests 2>&1 | tail -2
```

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
    import numpy; print(numpy.__version__)
    ^^^^^^^^^^^^
ModuleNotFoundError: No module named 'numpy'
```

**Agent calls Bash**

```bash
cd  $TMPDIR/v/bin/python -c "
import numpy as np, chunking as C
rng=np.random.default_rng(0)
sp=np.sort(rng.uniform(0,1000,2000))
t=np.arange(5,995,10.)
a=C.window_counts(sp,t,0,1)
sp2=sp.copy(); i=1000; sp2[i],sp2[i+1]=sp2[i+1],sp2[i]
print('one swap diff', np.abs(C.window_counts(sp2,t,0,1)-a).sum())
sp3=np.concatenate([sp[1000:],sp[:1000]])
print('segment swap diff', np.abs(C.window_counts(sp3,t,0,1)-a).sum(), a.sum())
r1,_=C.unit_rates(sp3,t,0.01,None); r0,_=C.unit_rates(sp,t,0.01,None); print('unit_rates diff',np.abs(r1-r0).sum()/np.abs(r0).sum())
c=np.arange(-1,2,0.01)+0.005
b=np.exp(-((c-0.2)/0.05)**2); r=-np.exp(-((c-0.33)/0.03)**2)+ (c>0.33)*(c-0.33)
m=C.dip_ramp(b,r,c); print({k:m[k] for k in ['peak_t','dip_t','lag_ms','dip','ramp']})
print(C.zscore(np.array([1.,2,3,4]),np.array([-1,-.5,.5,1]),'pre'))
# perm test sanity: null p uniform
ps=[C.perm_paired(rng.poisson(3,60).astype(float),rng.poisson(3,60).astype(float),rng) for _ in range(300)]
print('null paired frac<0.05',np.mean(np.array(ps)<0.05))
ps=[C.perm_two(rng.poisson(3,60).astype(float),rng.poisson(3,30).astype(float),rng,'greater') for _ in range(300)]
print('null two greater frac<0.05',np.mean(np.array(ps)<0.05))
"
```

```
one swap diff 0.0
segment swap diff 93.0 203.0
unit_rates diff 0.4714765100671141
{'peak_t': np.float64(0.19500000000000106), 'dip_t': np.float64(0.3250000000000012), 'lag_ms': np.float64(130.0000000000001), 'dip': True, 'ramp': True}
[-1.  1.  3.  5.]
null paired frac<0.05 0.06666666666666667
null two greater frac<0.05 0.04666666666666667
```

**Agent calls Bash**

```bash
cd  curl -s "https://api.dandiarchive.org/api/dandisets/000207/versions/0.220216.0323/assets/?page_size=200" | $TMPDIR/v/bin/python -c "
import json,sys; d=json.load(sys.stdin); print(d['count']); [print(a['path'],a['size']) for a in d['results']]"; curl -s "https://api.dandiarchive.org/api/dandisets/000207/versions/0.220216.0323/info/" | head -c 1500
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; curl -s "https://api.github.com/repos/rutishauserlab/cogboundary-zheng/git/trees/60f7ece3c51fb424aaca57b9daa41d19a9ef768c?recursive=1" | $TMPDIR/v/bin/python -c "import json,sys; d=json.load(sys.stdin); [print(x['path']) for x in d.get('tree',[])] or print(d)" | head -60
```

Result: the fetched text is not kept.

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/rutishauserlab/cogboundary-zheng/60f7ece3c51fb424aaca57b9daa41d19a9ef768c/analysisNWB; curl -s $B/B01_raster_psth_encoding_SAligned_BSep_NWB.m; echo ======; curl -s $B/helpers/nwb_read_unit.m; echo =====; curl -s $B/B01_raster_psth_encoding_BAligned_BSep_NWB.m | head -150
```

```
%
% Plots response of cells during encoding, aliged to stimulus onset
%
%History
%12/2/21: This file is forked from original B01_raster_psth_encoding_BAligned_BSep.m by JZ.
%
function [] = B01_raster_psth_encoding_SAligned_BSep_NWB(nwbData, timestampsOfCell, channelid, cellNr, brainAreaOfCell, bin_width_raster, bin_width_fr, plot_flag)

%% prepare interval data (encoding period)
%=== load data from the interval table
encoding_table = nwbData.intervals.get('encoding_table');

ttls_clip_onsets = encoding_table.start_time.data.load();  % TTL=1
stimCategory = encoding_table.vectordata.get('stimCategory').data.load();  % NB, SB, HB

%=== convert relative boundary times to absolute times by adding start of each video
indxNB = ( stimCategory==0);
indxSB = ( stimCategory==1);
indxHB = ( stimCategory==2);

[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR; B=https://raw.githubusercontent.com/rutishauserlab/cogboundary-zheng/60f7ece3c51fb424aaca57b9daa41d19a9ef768c; curl -s $B/analysisNWB/CB_analysis_Dandi_main.m; curl -s $B/README.md | head -60
```

```
%
% Matlab code to read and plot cognitive boundary data based on NWB-formatted files downloaded from DANDI archive
%
% Pre-requisite: NWB routines are installed and in path and data has been downloaded locally.
% We tested this code with the matnwb 2.4.0 API, running on Matlab 2020b.
%
% Data: https://dandiarchive.org/dandiset/000207/draft
%
% Code by Jie Zheng and Ueli Rutishauser, December 2021
% See paper: Zheng et al., Nat Neurosci, 2022.
%

%% ==== Set paths (modify these three variables for your system)
% This is the path in which the NWB files were downloaded to from DANDI
basepathData = 'C:\projects\DandiDownload4\000207';  

% matnwb API. 2.4.0 release of NWB, downloaded from https://github.com/NeurodataWithoutBorders/matnwb/releases/tag/v2.4.0.0
basePathNWBCode = 'C:\svnwork\matnwb-2.4.0.0';

% where this code is checked out to
[... 116 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n -i -E "eighteen|dandi|z-scor|zscor|boundary neurons|onset neurons|Fig. 3|bin|smooth" paper/*.txt | head -60
```

Result: not kept, because it reads the paper's text.

**Agent**

**Verification report, round 1: Zhong, Katkov & Tsodyks 2026 on DANDI:000207 0.220216.0323**

I counted 13 claims in `zhong-2026.yaml`: 1 link claim and 12 paper claims. No attempt record was in my materials, so the counts below come from the claims file only.

### A. Outcomes

| Claim | My outcome | Reason |
|---|---|---|
| link-zheng-table-s2 | reproduced | Cell 11 matches all 19 table subjects on CBID, age and sex. No file holds more units than the table's all-cells count. |
| methods-subjects-included | partially_reproduced | Under reading (a), cell 17 excludes exactly the four subjects TWH103, TWH109, TWH111 and TWH125, and keeps P64CS and TWH120. But cell 3 finds 19 subjects with encoding data, while the claim expects 18 with tolerance 0. "18 kept, 14 included" only holds after the notebook drops TWH138 because its spikes are on a different clock, which is the notebook's own exclusion. Under the re-selection readings (b), only 5 to 9 subjects are kept. |
| fig3a-dip-after-boundary | blocked (metadata_insufficient) | The archive gives no unit labels and [41] names no units, so reading (1a) cannot be run. Reading (1b) gives 8 to 10 boundary plus event cells, against 76 in [41]. Its shuffle chance rate is 0.02% and 0.25%, against 2.11% and 2.26% in [41] (cell 15), so it is not [41]'s selection. Its results (cell 19: 5 of 128 readings reproduced, the rest mostly partial, lags 75 to 490 ms) also rest on spike arrays that the notebook found unsorted (problem 1). |
| fig3b-individual-subjects | blocked (metadata_insufficient) | Same selection problem as fig3a. Under every (1b) reading, P64CS is excluded, so the named-exception test cannot be run (cell 26, `P64CS_ramp=None`). The rank-matched variant is the author's own and not a reading. Even there, P64CS has a ramp and TWH120 has a dip, the opposite of the paper. |
| fig3c-onset-control | blocked (metadata_insufficient) | The onset selection has the same problem, and onset counts barely track [41] (per-subject r = 0.15 to 0.17, cell 13). Across readings, the non-onset trace passes in 0 to 6 of 8 readings (cell 28). The test is also degenerate here (problem 5). |
| fig1d-basic-capacity-four | blocked (other) | Simulation, with no recorded data. Table I and the model equations are lost and no code is published. |
| fig1d-chunking-retrieves-six | blocked (other) | Same as above. |
| eq1-new-magic-number | blocked (other) | A derivation, which the claims file puts outside the dataset. I enumerated the claims-file constraint by hand for C = 4: K=1 gives 4, K=2 gives 6, K=3 with c=(2,2,2) gives 8, and K=4 is infeasible. So M*=8 holds arithmetically, but nothing is tested on data. |
| fig2b-hierarchical-retrieval | blocked (other) | Simulation, same gaps as fig1d. |
| figs2-delayed-hebbian-binding | blocked (other) | Simulation. Eq. (15) and Table I are lost. |
| fig4a-universal-slope | blocked (data_missing) | Published recall tables, not in any archive. |
| fig4b-plateau-near-eight | blocked (data_missing) | Same. |
| fig4b-three-languages | blocked (data_missing) | Same. The Hindi source also has no DOI. |

**Chance level.** Zhong et al. state none. [41] gives 2.11% (boundary) and 2.26% (event). The notebook's re-selection gives 0.02% and 0.25% by chance (20 shuffles), and 0.18% and 1.28% observed, against 7.24% and 6.20% in [41]. The selection is about 10 times stricter than [41]'s, or it is broken.

**Archive check on the blocked Fig. 3 claims.** The API lists 19 assets of 1.4 to 5.2 MB, one per subject, matching cell 1. The linked example code (rutishauserlab/cogboundary-zheng@60f7ece) reads only `spike_times`, electrodes and the encoding table, and classifies no cells. That is consistent with cell 2's report that the units table has no classification column. I did not open the files, so I confirm that column list only indirectly. The subject-exclusion part could be tested from Table S2, and was.

### B. Problems

1. **[affects a conclusion]** Cell 3 prints `spike times sorted within every unit: False`, and the notebook carries on. `window_counts`, `unit_rates`, `clock_population_t` and `clock_decoding` all use `np.searchsorted`, which assumes sorted input. On synthetic data, moving one block of spikes out of order changed 93 of 203 window counts and 47% of binned rates; a single swapped pair changed nothing. The MATLAB example code uses boolean masks, so it is unaffected. The notebook never reports which units are unsorted or how badly. If only TWH138 is affected (spikes near -7e12), this is harmless; otherwise every selection, clock check and trace is suspect. The fix is one `np.sort` in `load_session`.
2. **[affects a conclusion]** Cell 7 shows no population response at clip onset in 11 of 18 sessions. Several of these have 5 to 7 onset cells in [41]'s table (TWH101, TWH110, TWH116, P64CS, TWH113), and TWH101, TWH110 and TWH113 do respond at recognition onsets. This points to an encoding-clock or spike-order problem (see 1) in those sessions. The notebook reports a "clock shown" subset but still uses all sessions as "included", and searched offsets of only ±12 s.
3. **[affects a conclusion]** Reading (1b) fails the chance-level comparison with [41] (cell 15), so it does not reproduce [41]'s selection. The notebook rightly declines to base fig3a/b/c outcomes on it. Its own summary still shows partial verdicts under (1b), which should not be read as evidence either way.
4. **[does not affect a conclusion]** The NB-reference control (cell 22) is uninformative. The NB "peak" falls at about 1.0 s, so the ramp window from the dip to 1 s is empty, the slope is NaN and the ramp is set to False mechanically. The dip test also passes in 32 of 32 NB readings, so the claims-file dip measure has no specificity. In cell 19, many dips sit at the edge of the 500 ms search window (lag about 490 ms), which suggests no local minimum.
5. **[does not affect a conclusion]** Cell 28 / fig3c criterion: onset peaks fall at 635 to 1995 ms, mostly about 850 ms. The ramp window therefore runs from a dip at or after the peak to 1 s, often under 150 ms or empty, which produces slopes of 50 to 70 or NaN. As applied to these data, the claims-file measure is degenerate. A peak at about 850 ms after `start_time` is also unexpectedly late for onset cells, and was not examined.
6. **[does not affect a conclusion]** `ZHENG_S2`: the all-cells column sums to 943 against the 985 in the table header (cell 11). Either the transcription or the header is off. The link criterion still passes by a wide margin (largest units/all_cells ratio about 0.65).
7. **[does not affect a conclusion]** Cell 19 adds an "all cuts" vs "first cut" trial reading that the claims file does not name. Both fall within the claims file's "cuts of clips with a cut" and are stated, so this is reasonable.
8. **[does not affect a conclusion]** The rank-matched variant (cells 24 and 26) is the author's own ranking and is labelled as such. It is not used for any outcome.
9. **Claims-file issue (report only).** methods-subjects-included expects 18 subjects in the dataset's encoding sessions. The claims file's own link claim, and the archive, have 19. The paper's "eighteen in [41]" fits only if one subject (probably TWH138, whose clock is broken) was already dropped, which the paper does not say.

### C. What I could not check

- **How unsorted the spike times are.** An output listing, per session, the number of units with `np.diff(x) < 0` and the number of out-of-order spikes, or a rerun after sorting, would settle problem 1.
- **Whether `start_time` is clip onset or an earlier event** (the onset peak at about 850 ms). An output of `start_time` against `fixcross_time`, and the onset-aligned PSTH of the 7 clock-shown sessions, would show it.
- **Whether the 11 sessions without a clear clock have an offset beyond ±12 s.** A wider offset scan, or a check on recognition-table alignment, would show it.
- **The units-table column list and the transcription of Table S2**, because I did not open the NWB files or [41]'s supplement. Printing `nwb.units.colnames` per file, and a scan of the table, would let me confirm both.
- **The plotted figure in cell 20**, which I saw only through its printed ranges.

## End of run

18 turns, 3 minutes, $1.31 at API prices, result: success.
