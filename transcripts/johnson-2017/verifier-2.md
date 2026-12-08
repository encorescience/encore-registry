# johnson-2017 · verifier-2 · run 48004160045

Model `claude-opus-5-5`, Claude Code 2.1.284, permission mode `default`. Tools: `Task`, `Bash`, `DesignSync`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  ls -la; ls paper; cat round-1-report.md
```

```
total 536
drwxr-xr-x 6 runner runner    4096 Dec  8 07:22 .
drwxr-xr-x 8 runner runner    4096 Dec  8 07:22 ..
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 06:39 .bash_profile
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 06:39 .bashrc
drwxr-xr-x 5 runner runner    4096 Dec  8 07:22 .claude
-rw-r--r-- 1 runner runner       0 Dec  8 07:22 .env
-rw-r--r-- 1 runner runner       0 Dec  8 07:22 .env.development
-rw-r--r-- 1 runner runner       0 Dec  8 07:22 .env.development.local
-rw-r--r-- 1 runner runner       0 Dec  8 07:22 .env.local
-rw-r--r-- 1 runner runner       0 Dec  8 07:22 .env.production
-rw-r--r-- 1 runner runner       0 Dec  8 07:22 .env.production.local
-rw-r--r-- 1 runner runner       0 Dec  8 07:22 .env.test
-rw-r--r-- 1 runner runner       0 Dec  8 07:22 .env.test.local
drwx------ 2 runner runner    4096 Dec  8 07:22 .git
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 06:39 .gitconfig
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 06:39 .github
-rw-r--r-- 1 runner runner       0 Dec  8 07:22 .gitmodules
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 06:39 .idea
crw-rw-rw- 1 nobody nogroup   1, 3 Dec  8 06:39 .mcp.json
[... 83 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md; head -50 johnson-2017.yaml; grep -c "^  - id:\|^- id:" johnson-2017.yaml; grep -n "id:" johnson-2017.yaml | head -40
```

```
# Johnson et al. (2017) on CRCNS pfc-5

Tests the claims in `claims/johnson-2017.yaml` on CRCNS data set pfc-5 (doi:10.6080/K0ZC811B),
streamed from the public bucket `crcnsarchive`. The notebook `reproduce_johnson_2017.ipynb`
streams each subject's archive once, reduces it with `frontoparietal.py` and runs every test.

A failure to reproduce here may be a failure of this attempt, not of the paper: see the
reasoning and the differences from the paper's method.
# Claims for Johnson, Dewar, Solbakk, Endestad, Meling & Knight (2017), Current Biology 27,
# 1829-1835, "Bidirectional Frontoparietal Oscillatory Systems Support Working Memory",
# doi:10.1016/j.cub.2017.05.046, on CRCNS data set pfc-5 (doi:10.6080/K0ZC811B).
# Written by an agent (model "claude-opus-5-5", Claude Code, runner "GitHub Actions"), 2026-11-09,
# protocol as stated in docs/protocol.md (Reader), version pilot-14.
#
# Text read: the version of record with its supplemental information, as supplied under paper/
# (PDF extracted to text): main text (Results, Discussion), figure legends 1 to 4, STAR Methods
# (pages e1 to e4), and the supplement (legends of Figures S1 to S4, Tables S1 to S3, read from
# the text). The PDF could not be rendered in this run, so the figures themselves were not read:
# the channel list of the Figure 2 cluster (the PFC region of interest of the PSI analysis) and
# the time courses of Figures 2 to 4 are known only from the text and legends. The extraction
[... 61 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat johnson-2017-01.yaml
```

```
<persisted-output>
Output too large (57.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/46a65f69-1499-48d6-a0a6-dd45025ec9c2/tool-results/bpo0yp533.txt

Preview (first 2KB):
schema_version: 3
id: johnson-2017-01
datasets:
- archive: crcns
  id: pfc-5
  version: unversioned
  doi: 10.6080/K0ZC811B
  relation: primary
paper: doi:10.1016/j.cub.2017.05.046
date: '2026-11-09'
entry: johnson-2017
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/46a65f69-1499-48d6-a0a6-dd45025ec9c2/tool-results/bpo0yp533.txt"
}
```

```
1	schema_version: 3
2	id: johnson-2017-01
3	datasets:
4	- archive: crcns
5	  id: pfc-5
6	  version: unversioned
7	  doi: 10.6080/K0ZC811B
8	  relation: primary
9	paper: doi:10.1016/j.cub.2017.05.046
10	date: '2026-11-09'
11	entry: johnson-2017
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-5
19	    protocol: pilot-14
20	  runner:
[... 770 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('reproduce_johnson_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    src=''.join(c['source'])
    print(f"=== [{i}] {c['cell_type']} len={len(src)}")
    if c['cell_type']=='markdown': print(src[:3000])
    else:
        print(src[:300])
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            t=''.join(t)
            print('--OUT--'); print(t[:6000])
E
```

```
<persisted-output>
Output too large (150.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/46a65f69-1499-48d6-a0a6-dd45025ec9c2/tool-results/b6oklooh0.txt

Preview (first 2KB):
=== [0] markdown len=2575
# Reproducing Johnson et al. (2017) on CRCNS pfc-5

**Paper.** Johnson, Dewar, Solbakk, Endestad, Meling & Knight (2017), "Bidirectional
Frontoparietal Oscillatory Systems Support Working Memory", Current Biology 27, 1829-1835,
doi:10.1016/j.cub.2017.05.046. The claims file (`claims/johnson-2017.yaml`) was written from the
version of record with its supplemental information; it decides what is tested.

**Dataset.** CRCNS pfc-5 (doi:10.6080/K0ZC811B), read anonymously from the public bucket
`crcnsarchive` under `pfc-5/live/` (`crcns:pfc-5/unversioned`). CRCNS data sets have no versions;
the files under `live/` are the only published state of the data (the descriptor is at its
version 0.8, April 2021), so they are what is pinned. `analysis_scripts.tar.gz` holds both the
0.60 PSI scripts (July 2017) and the 0.61 update (May 2018); the 0.61 ones are followed, as the
0.60 ones cannot produce time courses (shown under "Directional connectivity"). The first code
cell prints the MD5 sums from the data set's `checksums.md5` for every file read, so that a
later change is detectable. Each subject's `.tar.gz` is streamed once; `data_derived.mat`
[... 20 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/46a65f69-1499-48d6-a0a6-dd45025ec9c2/tool-results/b6oklooh0.txt",
 "limit": 700
}
```

```
1	=== [0] markdown len=2575
2	# Reproducing Johnson et al. (2017) on CRCNS pfc-5
3	
4	**Paper.** Johnson, Dewar, Solbakk, Endestad, Meling & Knight (2017), "Bidirectional
5	Frontoparietal Oscillatory Systems Support Working Memory", Current Biology 27, 1829-1835,
6	doi:10.1016/j.cub.2017.05.046. The claims file (`claims/johnson-2017.yaml`) was written from the
7	version of record with its supplemental information; it decides what is tested.
8	
9	**Dataset.** CRCNS pfc-5 (doi:10.6080/K0ZC811B), read anonymously from the public bucket
10	`crcnsarchive` under `pfc-5/live/` (`crcns:pfc-5/unversioned`). CRCNS data sets have no versions;
11	the files under `live/` are the only published state of the data (the descriptor is at its
12	version 0.8, April 2021), so they are what is pinned. `analysis_scripts.tar.gz` holds both the
13	0.60 PSI scripts (July 2017) and the 0.61 update (May 2018); the 0.61 ones are followed, as the
14	0.60 ones cannot produce time courses (shown under "Directional connectivity"). The first code
15	cell prints the MD5 sums from the data set's `checksums.md5` for every file read, so that a
16	later change is detectable. Each subject's `.tar.gz` is streamed once; `data_derived.mat`
17	(preprocessed, surface Laplacian, lesions swapped to the left) and the trial tables are read
18	from it in memory, and the raw `.bdf` is skipped.
19	
20	**Method.** Measures follow the claims file; where it leaves a detail open, the paper's code
[... 680 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/46a65f69-1499-48d6-a0a6-dd45025ec9c2/tool-results/b6oklooh0.txt",
 "offset": 700,
 "limit": 700
}
```

```
File content (25255 tokens) exceeds maximum allowed tokens (25000). Use offset and limit parameters to read specific portions of the file, or search for specific content instead of reading the whole file.
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/46a65f69-1499-48d6-a0a6-dd45025ec9c2/tool-results/b6oklooh0.txt",
 "offset": 700,
 "limit": 450
}
```

```
700	  full, binomial logit, condition as number  lesion_vhf             F = 2.64  p = 0.106
701	  full, binomial logit, condition as number  condition              F = 24.12  p = 0.000
702	  full, binomial logit, condition as number  lesion_vhf:condition   F = 1.39  p = 0.239
703	  full, linear, hemifield 1/2                {'group': (0.39, 0.534), 'vhf12': (0.63, 0.43), 'group:vhf12': (1.85, 0.176), 'condition': (1.79, 0.183), 'group:condition': (2.13, 0.146), 'vhf12:condition': (0.41, 0.525), 'group:vhf12:condition': (2.04, 0.155)}
704	  full, linear, centred                      {'grp_c': (11.68, 0.001), 'vhf_c': (0.34, 0.558), 'grp_c:vhf_c': (0.01, 0.924), 'cond_c': (6.97, 0.009), 'grp_c:cond_c': (0.11, 0.74), 'vhf_c:cond_c': (0.37, 0.542), 'grp_c:vhf_c:cond_c': (2.04, 0.155)}
705	coding B, linear, hemifield 0/1: {'lesion_vhf': 0.468, 'condition': 0.022, 'lesion_vhf:condition': 0.602}
706	coding B, linear, centred: {'vhf_c': 0.52, 'cond_c': 0.007, 'vhf_c:cond_c': 0.602}
707	coding S1, linear, hemifield 0/1: {'lesion_vhf': 0.186, 'condition': 0.004, 'lesion_vhf:condition': 0.178}
708	
709	--OUT--
710	coding S1, linear, centred: {'vhf_c': 0.839, 'cond_c': 0.006, 'vhf_c:cond_c': 0.178}
711	mean accuracy by hemifield (coding A, subject means of cells): {0: 0.915, 1: 0.923} | by condition: {1: 0.879, 2: 0.956, 3: 0.922}
712	
713	--OUT--
714	entries/johnson-2017/frontoparietal.py:846: ConvergenceWarning: The MLE may be on the boundary of the parameter space.
715	  m = smf.mixedlm(formula, df, groups=df[group]).fit(reml=True)
716	
717	=== [31] markdown len=1071
718	**Result: not reproduced (assumption: main effects, as the binomial reading of the previous claim and centred predictors give them).** The answer depends on the model and on how the predictors are coded, since a model fitted on raw numeric codes tests each effect where the other codes are 0. With the condition and hemifield main effects (centred predictors), condition differs: p = 0.007 in the linear model a
[... 431 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/46a65f69-1499-48d6-a0a6-dd45025ec9c2/tool-results/b6oklooh0.txt",
 "offset": 1149,
 "limit": 400
}
```

```
1149	--OUT--
1150	hemifield 1 (intact), (a) channel x frequency x time:
1151	   + p = 0.834  sum t = 284.0  frequency 3-4 Hz, time 398.438-628.906 ms  channels (5): AF7 F5 F7 FT7 FC5
1152	   + p = 1.000  sum t = 12.6  frequency 3-3 Hz, time 238.281-250 ms  channels (3): AF7 F5 F7
1153	   + p = 1.000  sum t = 13.4  frequency 37-40 Hz, time 191.406-191.406 ms  channels (3): C5 CP5 CP3
1154	   - p = 1.000  sum t = -151.8  frequency 30-40 Hz, time 351.562-371.094 ms  channels (4): AF7 AF3 F5 F7
1155	hemifield 1, (b) channel x time, 3-4 Hz:
1156	   + p = 0.134  sum t = 110.8  time 460.938-578.125 ms  channels (4): F5 F7 FT7 FC5
1157	   index 3-4 Hz, AF7-F5-F7-FC5-FT7, whole segment: controls 0.29, patients -1.91
1158	
1159	--OUT--
1160	significant 3-4 Hz clusters (reading b), channels: {2: [['AF7', 'F5', 'F7', 'FT7', 'FC5']]}
1161	
1162	--OUT--
1163	coding B, pad, hemifield 2: index 3-4 Hz AF7-F5-F7-FC5-FT7, controls 0.27, patients -1.93
1164	
1165	--OUT--
1166	coding B, pad, hemifield 1: index 3-4 Hz AF7-F5-F7-FC5-FT7, controls 0.29, patients -1.77
1167	
1168	--OUT--
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('reproduce_johnson_2017.ipynb'))
for i,c in enumerate(nb['cells']):
    if i<68: continue
    src=''.join(c['source'])
    print(f"=== [{i}] {c['cell_type']}")
    if c['cell_type']=='markdown': print(src)
    else:
        for o in c.get('outputs',[]):
            t=o.get('text') or o.get('data',{}).get('text/plain','')
            t=''.join(t)
            if 'RuntimeWarning' in t or 'Warning' in t: continue
            if i in (68,74): 
                print('\n'.join(l for l in t.splitlines() if 'literal' in l or 'Mean' in l))
            elif i in (71,): print(t[-1500:])
            else: print(t)
E
```

```
<persisted-output>
Output too large (42.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/46a65f69-1499-48d6-a0a6-dd45025ec9c2/tool-results/bogamy5ol.txt

Preview (first 2KB):
=== [68] code
32    literal      (b) Figure S4 ANTERIOR      A          2  controls                        12.27                                            0.20               0.35
33    literal      (b) Figure S4 ANTERIOR      A          2  patients                        -6.24                                            0.57               0.64
34    literal      (b) Figure S4 ANTERIOR      A          1  controls                         7.63                                            0.35               0.55
35    literal      (b) Figure S4 ANTERIOR      A          1  patients                        -6.64                                            0.57               0.79
36    literal      (b) Figure S4 ANTERIOR      B          2  controls                        12.27                                            0.20               0.35
37    literal      (b) Figure S4 ANTERIOR      B          2  patients                        -7.83                                            0.57               0.71
38    literal      (b) Figure S4 ANTERIOR      B          1  controls                         7.63                                            0.35               0.55
39    literal      (b) Figure S4 ANTERIOR      B          1  patients                        -6.08                                            0.57               0.71
40    literal  (a) power-lowtheta cluster      A          2  controls                        12.27                                            0.20               0.35
41    literal  (a) power-lowtheta cluster      A          2  patients                        -6.24                                            0.57               0.64
42    literal  (a) power-lowtheta cluster      A          1  controls                         7.63               
[... 2 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work--temp-work/46a65f69-1499-48d6-a0a6-dd45025ec9c2/tool-results/; sed -n 15,80p bogamy5ol.txt; grep -n "=== \[" bogamy5ol.txt
```

```
45    literal  (a) power-lowtheta cluster      B          2  patients                        -7.83                                            0.57               0.71
46    literal  (a) power-lowtheta cluster      B          1  controls                         7.63                                            0.35               0.55
47    literal  (a) power-lowtheta cluster      B          1  patients                        -6.08                                            0.57               0.71
  dt literal   (b) Figure S4 ANTERIOR h2 coding A: controls enc [-200.   -47.4    6.5   16.4   19.1   12.3    2.9   17.7   12.1   12.5
=== [69] markdown
**Result: not reproduced.** No reading gives the PFC to parieto-occipital delta-theta Z at -9 or below near 400 ms in both groups. With Nolte's PSI the group means at 300 to 500 ms lie between -0.21 and 0.12 under codings A and B, and no subject reaches -1.96 there. With the trialwise PSI they stay positive (minima 1.2 to 8.6); with the literal code the controls' are positive (7.6 to 12.3) and the patients' -6.1 to -7.8.
=== [70] markdown
### psi-deltatheta-pfc-lead-controls
> In delta-theta PSI, controls shift to PFC leading parieto-occipital regions in
> mid-maintenance (Z > 1.96), and the PFC lead peaks early in active processing (Z of 10 or
> more), whereas patients show zero directionality (Z < 1.96).
=== [71] code
              219.47                  22.30                        False                       177.92                          True                                False
  dt nolte     (b) Figure S4 ANTERIOR h2 coding A: controls enc [-0.   0.1  0.1  0.  -0.2 -0.2 -0.1 -0.2 -0.2 -0.1 -0.2 -0.1 -0.1 -0.1
 -0.1 -0.1] proc [-0.2 -0.1 -0.1 -0.1  0.  -0.  -0.1  0.   0.1]
                                                    patients enc [ 0.2  0.1  0.2  0.2  0.1  0.  -0.1 -0.   0.1  0.   0.1  0.1 -0.1 -0.1
 -0.   0. ] proc [ 0.  -0.  -0.1  0.   0.2  0.4  0.4  0.2  0.3]
  dt trialwise (b) Figure S4 ANTERIOR h2 coding A: 
[... 69 more lines not kept]
```

**Agent calls Bash**

```bash
cd /home/runner/.claude/projects/-home-runner-work--temp-work/46a65f69-1499-48d6-a0a6-dd45025ec9c2/tool-results/; sed -n 81,400p bogamy5ol.txt | cut -c1-400
```

```
<persisted-output>
Output too large (31.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/46a65f69-1499-48d6-a0a6-dd45025ec9c2/tool-results/byaf9gymf.txt

Preview (first 2KB):
=== [77] code
=== [78] code
          PSI coding segment  hemifield    clustering  min p  significant clusters         ms covered, controls > patients                                    ms covered, patients > controls
0       nolte      A     enc          2  (a) per pair  0.104                     0                                      []                                                                 []
1       nolte      A     enc          2     (b) pairs  0.826                     0                                      []                                                                 []
2       nolte      A     enc          2  (c) per seed  0.000                     3                         [301, 398, 500]                             [0, 102, 199, 301, 398, 500, 602, 699]
3       nolte      A     enc          1  (a) per pair  0.272                     0                                      []                                                                 []
4       nolte      A     enc          1     (b) pairs  1.000                     0                                      []                                                                 []
5       nolte      A     enc          1  (c) per seed  0.006                     4  [301, 398, 500, 602, 1301, 1398, 1500]                                                       [1398, 1500]
6       nolte      A    proc          2  (a) per pair  1.000                     0                                      []                                                                 []
7       nolte      A    proc          2     (b) pairs  1.000                     0                                      []                                                                 []
8       nolte      A    proc          2  (c) per 
[... 3 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/46a65f69-1499-48d6-a0a6-dd45025ec9c2/tool-results/byaf9gymf.txt"
}
```

```
1	=== [77] code
2	=== [78] code
3	          PSI coding segment  hemifield    clustering  min p  significant clusters         ms covered, controls > patients                                    ms covered, patients > controls
4	0       nolte      A     enc          2  (a) per pair  0.104                     0                                      []                                                                 []
5	1       nolte      A     enc          2     (b) pairs  0.826                     0                                      []                                                                 []
6	2       nolte      A     enc          2  (c) per seed  0.000                     3                         [301, 398, 500]                             [0, 102, 199, 301, 398, 500, 602, 699]
7	3       nolte      A     enc          1  (a) per pair  0.272                     0                                      []                                                                 []
8	4       nolte      A     enc          1     (b) pairs  1.000                     0                                      []                                                                 []
9	5       nolte      A     enc          1  (c) per seed  0.006                     4  [301, 398, 500, 602, 1301, 1398, 1500]                                                       [1398, 1500]
10	6       nolte      A    proc          2  (a) per pair  1.000                     0                                      []                                                                 []
11	7       nolte      A    proc          2     (b) pairs  1.000                     0                                      []                                                                 []
12	8       nolte      A    proc          2  (c) per seed  0.032                     1                                      []                                                    [301, 398, 500]
13	9       nolte      A    proc          1  (
[... 251 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('reproduce_johnson_2017.ipynb'))
for i in (77,):
    c=nb['cells'][i]; print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print(''.join(o.get('text') or o.get('data',{}).get('text/plain',''))[:3000])
E
```

```
PAIRS, PADJ = fp.pair_adjacency(ADJ, "pairs")
_, SADJ = fp.pair_adjacency(ADJ, "seed")
CLUST = {"(a) per pair": (None, None, 0), "(b) pairs": (PADJ, None, 2), "(c) per seed": (SADJ, PAIRS[:, 0], 2)}
def psi_pairs(band, seg, h, reading, coding="A"):
    def one(s):
        v = fp.psi_bc(R[s], band, seg, hfor(s, h, coding), reading)
        return v[PAIRS[:, 0], PAIRS[:, 1]]
    return np.stack([one(s) for s in CTRL]), np.stack([one(s) for s in PFC])
def coverage(res, times, pthr=0.05):
    """Times (ms) covered by any cluster with p < pthr, by sign."""
    out = {}
    for c in res["clusters"]:
        if c["p"] < pthr:
            ti = np.flatnonzero(c["mask"].any(0))
            out.setdefault(c["sign"], set()).update(np.round(times[ti] * 1000).astype(int).tolist())
    return {k: sorted(v) for k, v in out.items()}
PSI_TESTS = {}
def run_psi(band, readings_clust, psi_readings, codings=("A",)):
    rows = []
    for reading in psi_readings:
[... 26 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('reproduce_johnson_2017.ipynb'))
for i in (79,82,85):
    print(i, ''.join(nb['cells'][i]['source']))
c=nb['cells'][5]
for o in c.get('outputs',[]):
    print(''.join(o.get('text') or o.get('data',{}).get('text/plain',''))[2500:])
E
```

```
79 **Result: not reproduced.** Clustering per pair or over neighbouring pairs (the claims file's readings a and b) finds no cluster in any segment, hemifield, coding or PSI reading (smallest p = 0.104). The per-seed test of `psi_stat_group.m` (reading c) finds clusters in 19 of its 20 tests, but with the group labels shuffled it finds 2.3 per test on average and at least one in 18 of 20 tests, so its clusters are what chance gives. Even so it does not give the paper's pattern: with Nolte's PSI under coding A its clusters cover 3 of the 7 processing points of the lesioned window (300 to 500 ms of 100 to 700 ms) and 3 of the 6 of the intact window (0 to 500 ms), with both signs; the trialwise PSI covers 2 of 7 and 2 of 6, the literal code 4 of 7 and 2 of 6.
82 **Result: not reproduced.** With Nolte's PSI, which counts 12% of baseline connections as true, no degree reading gives a cluster with p < 0.05 in either hemifield or coding (smallest p = 0.084, coding B). The trialwise and literal readings count 93 and 97% of baseline connections as true. Among them the closest are, with the trialwise PSI, a cluster of the sum of |Z| at 0 to 100 ms in right central-posterior channels (FC6 to PO8), p = 0.046, lesioned hemifield only, and the code's degree count at 800 ms (p = 0.022); with the literal code the out-degree count gives p = 0.006 at 0 to 100 ms but with patients above controls. No reading has p <= 0.01 with patients below controls early in processing in both hemifields.
85 **Result: reproduced (assumption: the claims file's clustering readings a and b).** Clustering per pair or over neighbouring pairs finds no alpha-beta cluster with p < 0.05 in any of the 32 tests (both segments and hemifields, codings A and B, Nolte's and the trialwise PSI; smallest p = 0.346). The per-seed test of `psi_stat_group.m` finds clusters in 16 of its 20 tests (smallest p < 0.001), but with the group labels shuffled it finds 3.5 per test on average and at least one in 20 of 20 tests: it t
[... 96 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 50,103p johnson-2017.yaml; sed -n 200,500p johnson-2017.yaml
```

```
# Methods shared by the EEG claims below, from STAR Methods (Spectral Decomposition; Phase Slope
# Index; Statistical Bootstrapping; Cluster-Based Permutation Testing), fixed for every criterion
# that cites "the shared methods":
# - Correct trials only, except the baseline spectra (all trials). Each visual hemifield is
#   analysed separately.
# - Power, per subject: time-frequency representations at each frequency 1 to 40 Hz with a
#   Hanning-tapered window of 3 cycles (3/f), 10 ms steps, segments zero-padded to 7500 ms. The
#   baseline power of all correct trials and time points is pooled per channel and frequency;
#   r values are drawn and averaged (r = the subject's trial count), 1000 times; the mean task
#   power is Z scored on that distribution.
# - PSI, per subject: the mean over correct trials (per visual hemifield) subtracted from each
#   trial; the same time-frequency analysis in 100 ms steps; cross-spectra per frequency; PSI
#   (Nolte et al. 2008) over 2 to 7 Hz (delta-theta) and 9 to 24 Hz (alpha-beta) for every
#   channel pair. Null: frequency bins shuffled per channel pair and time point and PSI
#   recomputed, 1000 times; raw PSI Z scored on the null. Encoding-maintenance and processing Z
#   then have the temporal mean of the baseline Z subtracted. Positive PSI from A to B means A
#   leads.
# - Group tests: Monte Carlo cluster-based permutation (FieldTrip), independent-samples t test
#   between patients (14) and controls (20), cluster-forming threshold 0.05 two-tailed, cluster
#   size the sum of t, 1000 shuffles of group labels, cluster p < 0.05. Clusters over spatial
[... 335 more lines not kept]
```

**Agent calls Bash**

```bash
cd  sed -n 104,200p johnson-2017.yaml | grep -n "criterion" -A12 | head -80; sed -n 499,700p johnson-2017.yaml
```

```
27:  criterion: Subjects are counted, and trials are counted per subject and visual hemifield
28-    after all exclusions. The paper does not say whether these counts include incorrect trials.
29-    Readings (a) all trials kept after cleaning; (b) correct trials only. Means use the paper's
30-    SD as tolerance. The ranges hold when the minimum and maximum fall within 55 to 119 and 51
31-    to 120 widened by 10% of each bound.
32-- id: demographics-matched
33-  statement: Controls do not differ from patients in age or education, nor in variance.
34-  source: STAR Methods, Experimental Model and Subject Details, paragraph 1
35-  quote: independent-samples t tests with equal variance confirmed that the control group matched
36-    on demographics (age t1,32 < 0.36, p > 0.72; education t1,32 < 1.22, p > 0.23; variance
37-    F13,19 < 1.31, one-tailed p > 0.31)
38-  statistics:
39-  - about: age, patients against controls
--
63:  criterion: A claim of absence, judged on the paper's tests. Two-tailed independent-samples t
64-    tests with pooled variance on age and on years of education, 14 patients against 20
65-    controls, and a one-tailed F test of variances with 13 and 19 degrees of freedom (patients
66-    in the numerator). The paper does not say which variable's variance was tested; readings
67-    (a) age, (b) education, (c) both. Reproduced when none of the tests gives p < 0.05; not
68-    reproduced when one does. The t, F and p values are reported either way.
[... 189 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 - <<'E'
import json
nb=json.load(open('reproduce_johnson_2017.ipynb'))
c=nb['cells'][3]
t=''.join(''.join(o.get('text') or '') for o in c['outputs'])
i=t.find('psi_compute.m, full text'); j=t.find('tfr_compute.m, full text')
print(t[i:i+200]); 
k=t.find('0.60'); print(t[k-200:k+3500])
k=t.find('ft_specest_mtmconvol'); print(t[k-100:k+2500])
E
```

```
psi_compute.m, full text -----
   1  % Compute task-induced PSI and associated graph theoretical degrees for all
   2  % subjects in a group. Requires fieldtrip toolbox.
   3  %
   4  % Key:
   5  % g
eDir 'tfr_' group '_proc_right'], 'tfr'); clear tfr
 131  clear proc_right*
 132  
 133  end

----- subfunctions/psianalysis_ver_0_60.m against subfunctions/psianalysis.m (unified diff, '-' lines are 0.60) -----
--- subfunctions/psianalysis_ver_0_60.m
+++ subfunctions/psianalysis.m
@@ -19,9 +19,2 @@
-for r = 1:ntrials
-    for f = 1:nfidx
-        for t = 1:npts
-            for e = 1:nchan
-                csd(r,e,:,f,t) = squeeze(data.fourierspctrm(r,e,f,t)).*...
[... 91 more lines not kept]
```

**Agent calls Bash**

```bash
cd  grep -n "def psi_z\|nolte\|def power_z_matched" frontoparietal.py | head -30
```

```
40:    (reading "nolte": coherency of the trial-averaged cross-spectrum). psianalysis.m (0.61; the
45:    independent permutations, which "trialwise" and "literal" follow. Only "nolte" gives a Z
285:def psi_z(F: np.ndarray, n_perm: int = 1000, seed: int = 0) -> dict:
287:    Returns {'nolte', 'trialwise', 'literal'}, each (chan, chan, nt). PSI(a, b) = Im sum_f
294:    out = {k: np.empty((nc, nc, nt), np.float32) for k in ("nolte", "trialwise", "literal")}
303:        out["nolte"][..., t] = _z_from_M(M, obs, P_adj).reshape(nc, nc)
732:def power_z_matched(r: dict, seg: str, k: int, h: int) -> np.ndarray:
```

**Agent calls Bash**

```bash
cd  sed -n 30,60p frontoparietal.py; sed -n 250,320p frontoparietal.py
```

```
convolution values over the zero padding the paper names ("zero-padded to 7,500 ms"). The
    two give identical values wherever the window fits.
  * The bootstrap of zbaseline.m is replaced by its exact expectation: the mean of r draws
    without replacement from N pooled baseline values has mean mu and standard deviation
    sd / sqrt(r) * sqrt((N - r) / (N - 1)). This removes the Monte Carlo noise of 1000 draws.
  * Matched window reading (power_z_matched): 500 ms pieces of the task segments, padded as the
    baseline is and scored on the baseline at the same position, so that the zero padding
    affects task and baseline alike. This attempt's construction, run to measure the bias of
    the "pad" reading; not the paper's method.
  * PSI. The Methods compute the cross-spectral density and PSI after Nolte et al. (2008)
    (reading "nolte": coherency of the trial-averaged cross-spectrum). psianalysis.m (0.61; the
    0.60 version computes the first time point only) instead averages per-trial phase slopes
    and multiplies the Fourier coefficients without a complex conjugate; reading "trialwise"
    follows its structure with the conjugate, reading "literal" follows it as written. The null
    shuffles the frequency bins and recomputes PSI (Methods); psianalysis.m draws two
    independent permutations, which "trialwise" and "literal" follow. Only "nolte" gives a Z
    with an sd near 1 under nulls (white noise; trials shuffled per channel, the psisurr_ keys),
    so it is the reading adopted for the claims' Z thresholds.
  * The code's selection of processing trials (tfr_compute.m, erp_compute.m: encmain indices
    applied to proc as stored) is kept as a variant (erp_proc_codeidx_*, tfr_proc_codeidx_*).
[... 82 more lines not kept]
```

**Agent**

**Verifier report, round 2: Johnson et al. 2017 on CRCNS pfc-5 (attempt johnson-2017-01)**

The claims file has 22 claims and the attempt record has 22 outcomes. By the record's own entries: 10 reproduced, 3 partially reproduced, 8 not reproduced, 1 blocked (other). Six outcomes are marked `assumed: true`.

### 1. Outcomes and assumptions

I agree with 21 of the 22 outcomes. I disagree with one.

**accuracy-no-hemifield-condition-effect, recorded as not_reproduced. I disagree.** The criterion says the claim is "judged on the paper's test", and that test is fitglme on the raw numeric codes, with condition as one degree of freedom. That test passes in cell 30:
- The linear model gives every p > 0.05 under hemifield 0/1 (condition p = 0.094) and under 1/2 (p = 0.602).
- The binomial model with the data's 1/2 codes gives condition p = 0.129. Its F values are the closest to Table S3: condition 2.32 against 1.74, interaction 0.62 against 0.39.

The centred model gives p = 0.007 (linear) and p < 0.001 (binomial). It is the right test of the sentence "accuracy does not differ between conditions", and the subject means do differ (0.879, 0.956, 0.922). But it is not the paper's test. The assumption is stated, but it replaces the criterion's test rather than filling a gap in it. I would record this claim as reproduced, resting on raw codes, and put the centred result in a finding. I accept the author's point that this claim has no partial level, so my round-1 "partially" was wrong.

The other assumptions:
- **erp-lesioned-maintenance (reproduced).** Coding A is stated and reasonable: it matches the trial counts to the trial, while coding B is off by one in two of the four numbers. But the outcome also rests on the segment clock: the criterion requires clusters "after 400 ms". The record lists the clock only as a deviation, and the Summary table names only coding A. It should be flagged as an assumption. The data also argue against the clock. The posterior cluster (754–863 ms) falls right after the first posterior response the data show (onset 656 ms, peak 684 ms, cell 7).
- **erp-intact-none (reproduced).** Coding A is stated and reasonable. Coding S1 fails (p = 0.022).
- **power-lowtheta-interaction (partially reproduced).** Padded windows and the 3–4 Hz band mean are stated and reasonable. Reading b is one of the claims file's own readings. The matched reading and codings A, B and S1 all give the same level: one hemifield passes.
- **psi-alphabeta-bottomup (not reproduced).** Nolte's PSI is stated and reasonable, since it is the only calibrated reading (cell 64).
- **psi-alphabeta-no-group-effect (reproduced).** Clustering readings a and b are stated and reasonable, and their low sensitivity is reported.
- **power-anterior-theta-controls (blocked).** I agree. The padded maximum of 3.74 sits on a noise bias of 2.55. The matched reading has its own bias of 0.50 and lands within 0.15 Z of the threshold.
- **PSI delta-theta claims.** Under Nolte's PSI, Z cannot reach ±9 (largest |Z| 2.87 on the surrogate). These outcomes therefore rest on direction alone. That is still a fair verdict, because the group means are about 0 (−0.21 to 0.12).

### 2. Text against outputs

Sentences the printed numbers do not support:
- **The "9 patients with one trial table" match.** Cell 9 says the docs file gives lesioned accuracy as hemifield 1 "in 9 of 14 patients (all those with one trial table)". The Summary (cell 86) says "in the 9 patients with one trial table", and the attempt-record finding (metadata_error) says "in all 9 single-block patients". Cell 5 shows the 9 matches are pfc01–pfc09. One of them, pfc03, has two trial tables. pfc14 has one table and does not match (0.838 against 0.82).
- **"The 4 patients recorded in two blocks".** Cell 22 and the record's notes call the misses "the 4 patients recorded in two blocks (pfc10 to pfc13)". Five patients were recorded in two blocks, and pfc03 matches.
- **ctrl08's trial table.** The finding says "ctrl08's first table has 240 rows of which 117 are empty". Cell 5 prints 123 rows numbered 1 to 240; the 240 and 117 are not printed.
- **Z spread of the code's PSI.** The PSI deviation says the code's PSI readings give "sd of 33 to 104 under the same nulls", where those nulls include the data. On the data the literal delta-theta Z has sd 106.11 (cell 64).
- **Nolte's Z called "sd near 1".** This is generous: 9–19% of pairs have |Z| > 1.96, and 12% of baseline connections count as true. No outcome changes.
- **Lateralised ERP.** The Summary's "gives no lateralised posterior ERP" was tested in the 14 patients only (cell 7).

Every other sentence I checked matches its cell: cells 13, 16, 19, 25, 28, 31, 36, 39, 42, 45, 48, 53, 56, 59, 62, 65, 69, 72, 75, 79, 82, 85, the Summary, the README, and all 22 notes. The 19 of 20 and 16 of 20 per-seed counts and the window-coverage counts in cell 78 recount correctly. The 0.60 PSI script diff and FieldTrip lines 305–317 are as described (cell 3).

**My round-1 reasons in the record.** The record states them faithfully, with these exceptions:
- **table-s1-patient-accuracy.** The added "(problem 12: the paper's labels are inconsistent with each other)" presents problem 12 as the explanation for the pfc10–14 misses. Problem 12 was that Table S1 matches only under coding S1, the opposite of the coding A used for the trial counts and the EEG.
- **Problems left out.** Problem 8 (the 0.60 script version) and problem 6's N1 evidence do not appear in any reason. Problem 6 is cited only by number. Problem 1 is attached only to the ERP claim, though it also bears on the power and PSI time windows.

### 3. Round-1 points

**Resolved:**
- Problem 2 (PSI calibration): Nolte's PSI adopted, with the calibration shown.
- Problem 3 (padding bias): measured on noise and on the data; the anterior-theta claim is now blocked.
- Problem 4 (per-seed test): its false-positive rate is measured with shuffled group labels.
- Problem 5 (processing-trial selection): run for power. It does not apply to PSI, which selects processing trials with their own trialinfo (`subtracterp.m`).
- Problem 7 (model parametrization): now stated; the outcome is disputed (section 1).
- Problems 8, 9, 10 and 12.
- All of section C, except the cause of the Table S1 misses, which is narrowed to "not missing rows". The neighbour template has a median of 7 neighbours per channel (range 3 to 8).

Problem 11 (the ERP baseline pooled across hemifields) is not addressed; it does not affect a conclusion.

**Remaining, bearing on a conclusion:**
1. **Segment clock and hemifield labels (problems 1 and 6).** The new checks deepen the concern rather than settle it:
   - The stimulus hemifield cannot be decoded at any point of either task segment.
   - No lateralised posterior ERP appears.
   - Yet the pretrial segment, recorded before the stimuli, decodes the hemifield above chance in all 4 windows (cell 7).

   So either the time axis or the trial labels may not line up with the stimuli. This bears on erp-lesioned-maintenance (reproduced, and its "after 400 ms" condition), and on every hemifield-split outcome: erp-intact-none and power-lowtheta-interaction. The clock should be marked as an assumption for erp-lesioned-maintenance.
2. **accuracy-no-hemifield-condition-effect.** The outcome rests on centred predictors, which replace the test the criterion names (section 1).

## End of run

21 turns, 4 minutes, $2.13 at API prices, result: success.
