# bursley-2016 · verifier-2 · run 52863388142

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
cd  find . -type f -not -path './.claude/*' | head -50 | xargs ls -la; cat round-1-report.md
```

```
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 23:36 ./.bash_profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 23:36 ./.bashrc
-rw-r--r-- 1 runner runner        0 Dec 31 00:06 ./.env
-rw-r--r-- 1 runner runner        0 Dec 31 00:06 ./.env.development
-rw-r--r-- 1 runner runner        0 Dec 31 00:06 ./.env.development.local
-rw-r--r-- 1 runner runner        0 Dec 31 00:06 ./.env.local
-rw-r--r-- 1 runner runner        0 Dec 31 00:06 ./.env.production
-rw-r--r-- 1 runner runner        0 Dec 31 00:06 ./.env.production.local
-rw-r--r-- 1 runner runner        0 Dec 31 00:06 ./.env.test
-rw-r--r-- 1 runner runner        0 Dec 31 00:06 ./.env.test.local
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 23:36 ./.gitconfig
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 23:36 ./.github
-rw-r--r-- 1 runner runner        0 Dec 31 00:06 ./.gitmodules
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 23:36 ./.idea
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 23:36 ./.mcp.json
-rw-r--r-- 1 runner runner        0 Dec 31 00:06 ./.npmrc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 23:36 ./.profile
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 23:36 ./.ripgreprc
crw-rw-rw- 1 nobody nogroup    1, 3 Dec 30 23:36 ./.vscode
-rw-r--r-- 1 runner runner        0 Dec 31 00:06 ./.yarnrc
[... 115 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat README.md bursley-2016-01.yaml
```

**Agent calls Bash**

```bash
cd  cat bursley-2016.yaml
```

```
# Claims for Bursley, Nestor, Tarr & Creswell (2016), PLOS ONE 11(4):e0127522, "Awake, Offline
# Processing during Associative Learning", doi:10.1371/journal.pone.0127522, on OpenNeuro
# ds000168.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record as served by PubMed Central (PMC4847934, JATS flattened to
# text), in paper/10.1371-journal.pone.0127522.txt, with its Methods, Results, legends and
# Table 1. The publisher's JATS XML was searched for a supplement and for code: it lists neither.
# Its data availability statement gives only https://openfmri.org/dataset/ds000168/. The publisher's
# images of Figures 2 and 4 were viewed. No code was read, as the paper links none; it names SPM8,
# MATLAB R2011b and "custom MATLAB scripts".
# Of the dataset, only the archive's title and readme were read. The readme says the data are
# structural and functional MRI from 35 healthy volunteers, and describes per-subject accuracy
# scores for the two distractor-condition memory tests, the immediate-recall test, the two
# distractor vocabulary tasks and the two independent vocabulary tasks. It names no reaction times.
#
# Data the paper used, as it reports them.
# - Subjects: 41 recruited (18 females, aged 18 to 35, right-handed); 5 excluded for head movement
#   and 1 for (un)familiarity with the animal stimuli; final sample 35.
[... 375 more lines not kept]
```

```
<persisted-output>
Output too large (30.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/5b04564e-71de-4734-8680-e01c84bc4a68/tool-results/bo9q9hz5z.txt

Preview (first 2KB):
# Bursley, Nestor, Tarr & Creswell (2016) from OpenNeuro ds000168

Tests the findings of [Bursley et al. (2016)](https://doi.org/10.1371/journal.pone.0127522) on
[OPENNEURO:ds000168](https://openneuro.org/datasets/ds000168/versions/1.0.0), snapshot 1.0.0: block
fMRI and accuracy scores of 35 subjects who learned the names of fictitious animals and were tested at
once or after a two-minute vocabulary task.

| Claim | Outcome |
|---|---|
| Recall is better after the distractor task (8.73 against 7.94 of 16) | Reproduced |
| Vocabulary accuracy does not differ between the two tasks | Reproduced |
| Vocabulary reaction time does not differ | Blocked: data missing |
| Encoding activates PrC, left MFG, left DLPFC and right precentral gyrus | Partially reproduced (assumption) |
| Peak t-values and cluster sizes of Table 1 | Not reproduced |
| Left DLPFC patterns discriminate the two vocabulary tasks | Not reproduced |
| PrC patterns discriminate them | Not reproduced |
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  python3 -I - > $TMPDIR/nb.txt <<'E'
import json
n=json.load(open('reproduce_bursley_2016.ipynb'))
for i,c in enumerate(n['cells']):
    print(f"\n##### CELL {i} {c['cell_type']}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        print('--- OUT',o['output_type'])
        if 'text' in o: print(''.join(o['text']))
        d=o.get('data',{})
        if 'text/plain' in d: print(''.join(d['text/plain']))
        if o['output_type']=='error': print(o['evalue'])
E
wc $TMPDIR/nb.txt; head -c 48000 $TMPDIR/nb.txt
```

```
<persisted-output>
Output too large (46.9KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/5b04564e-71de-4734-8680-e01c84bc4a68/tool-results/b174c9e2b.txt

Preview (first 2KB):
  1645  14516 105156 /tmp/claude-1001/nb.txt

##### CELL 0 markdown
# Reproducing Bursley et al. (2016) from OpenNeuro ds000168

**Paper.** Bursley JK, Nestor A, Tarr MJ, Creswell JD (2016). Awake, Offline Processing during
Associative Learning. *PLOS ONE* 11(4): e0127522.
[doi:10.1371/journal.pone.0127522](https://doi.org/10.1371/journal.pone.0127522). The claims file was
written from the version of record as PubMed Central serves it (PMC4847934). The paper links no code.

**Dataset.** [OPENNEURO:ds000168](https://openneuro.org/datasets/ds000168/versions/1.0.0), snapshot
1.0.0, [doi:10.18112/openneuro.ds000168.v1.0.0](https://doi.org/10.18112/openneuro.ds000168.v1.0.0).
The paper cites the dataset without a version. 1.0.0 is the most recent snapshot. The only other one,
00001, differs from it in `CHANGES` and `dataset_description.json` alone, so the choice changes no
result. The git or git-annex id of each metadata file read is printed below; those of the images are
in the snapshot's file list, which the code reads.
[... 19 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +48001 $TMPDIR/nb.txt | head -c 50000
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work--temp-work/5b04564e-71de-4734-8680-e01c84bc4a68/tool-results/bwiuukdgj.txt

Preview (first 2KB):
 -0.71          3.08  False
right precentral         2.76          4.94  False
  highest peaks: 

The paper's contrast, (2a), with the affine part of the normalization alone:

--- OUT stream
threshold 5.38, 7 clusters, 1 of 4 found
                  t_at_table1  max_t_within  found  peak_t           xyz    mm      k cluster_max_within
region                                                                                                  
PrC                      0.85          7.19  False     NaN           NaN   NaN    NaN                NaN
left MFG                 2.07          3.57  False     NaN           NaN   NaN    NaN                NaN
left DLPFC               6.32          8.12   True    8.12  (-42, 8, 34)  9.49  344.0               True
right precentral         2.30          5.06  False     NaN           NaN   NaN    NaN                NaN

--- OUT display_data
[... 17 more lines not kept]
```

**Agent calls Bash**

```bash
cd  tail -c +98001 $TMPDIR/nb.txt | head -c 60000
```

```
ngs.
centering train encoding_mean  dropped  blocks  r_volumes  p_volumes  r_subjects  p_33df  p_32df
      all   all    own, joint        4       2      0.798    4.5e-11       0.295  0.0429  0.0454
      all   all    own, joint        0       2      0.843   2.71e-14       0.346   0.021  0.0226
      all folds    own, joint        4       2      0.923   2.27e-19       0.358  0.0174  0.0189
      all folds    own, joint        0       2      0.936   7.74e-23       0.381   0.012  0.0131
      set   all    own, joint        4       2      0.798    4.5e-11       0.295  0.0429  0.0454
      set   all    own, joint        0       2      0.843   2.71e-14       0.346   0.021  0.0226
      set folds    own, joint        4       2      0.855    7.9e-14       0.203   0.121   0.124
      set folds    own, joint        0       2      0.846   1.88e-14       0.217   0.106   0.109
      all   all own, by block        4       2      0.832   1.32e-12       0.272  0.0569  0.0598
      all   all own, by block        0       2      0.852   7.79e-15        0.31   0.035  0.0373
      all folds own, by block        4       2      0.911   4.82e-18       0.301  0.0397  0.0421
      all folds own, by block        0       2      0.915   4.42e-20       0.296  0.0423  0.0448
      set   all own, by block        4       2      0.832   1.32e-12       0.272  0.0569  0.0598
      set   all own, by block        0       2      0.852   7.79e-15        0.31   0.035  0.0373
      set folds own, by block        4       2      0.872   6.16e-15       0.329  0.0267  0.0286
      set folds own, by block        0       2      0.883   4.88e-17       0.356   0.018  0.0195
      all   all      training        4       2       0.86   3.54e-14       0.354  0.0186  0.0201
      all   all      training        0       2      0.884   4.23e-17       0.421 0.00584 0.00653
[... 84 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/5b04564e-71de-4734-8680-e01c84bc4a68/tool-results/bo9q9hz5z.txt"
}
```

```
1	# Bursley, Nestor, Tarr & Creswell (2016) from OpenNeuro ds000168
2	
3	Tests the findings of [Bursley et al. (2016)](https://doi.org/10.1371/journal.pone.0127522) on
4	[OPENNEURO:ds000168](https://openneuro.org/datasets/ds000168/versions/1.0.0), snapshot 1.0.0: block
5	fMRI and accuracy scores of 35 subjects who learned the names of fictitious animals and were tested at
6	once or after a two-minute vocabulary task.
7	
8	| Claim | Outcome |
9	|---|---|
10	| Recall is better after the distractor task (8.73 against 7.94 of 16) | Reproduced |
11	| Vocabulary accuracy does not differ between the two tasks | Reproduced |
12	| Vocabulary reaction time does not differ | Blocked: data missing |
13	| Encoding activates PrC, left MFG, left DLPFC and right precentral gyrus | Partially reproduced (assumption) |
14	| Peak t-values and cluster sizes of Table 1 | Not reproduced |
15	| Left DLPFC patterns discriminate the two vocabulary tasks | Not reproduced |
16	| PrC patterns discriminate them | Not reproduced |
17	| Left MFG discriminates them marginally | Not reproduced |
18	| Right precentral gyrus does not discriminate them | Reproduced |
19	| The hippocampi do not discriminate them | Reproduced (assumption) |
20	| Encoding in left DLPFC is classified as the distractor-condition task | Not reproduced (assumption) |
[... 454 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/5b04564e-71de-4734-8680-e01c84bc4a68/tool-results/b174c9e2b.txt"
}
```

```
1	  1645  14516 105156 /tmp/claude-1001/nb.txt
2	
3	##### CELL 0 markdown
4	# Reproducing Bursley et al. (2016) from OpenNeuro ds000168
5	
6	**Paper.** Bursley JK, Nestor A, Tarr MJ, Creswell JD (2016). Awake, Offline Processing during
7	Associative Learning. *PLOS ONE* 11(4): e0127522.
8	[doi:10.1371/journal.pone.0127522](https://doi.org/10.1371/journal.pone.0127522). The claims file was
9	written from the version of record as PubMed Central serves it (PMC4847934). The paper links no code.
10	
11	**Dataset.** [OPENNEURO:ds000168](https://openneuro.org/datasets/ds000168/versions/1.0.0), snapshot
12	1.0.0, [doi:10.18112/openneuro.ds000168.v1.0.0](https://doi.org/10.18112/openneuro.ds000168.v1.0.0).
13	The paper cites the dataset without a version. 1.0.0 is the most recent snapshot. The only other one,
14	00001, differs from it in `CHANGES` and `dataset_description.json` alone, so the choice changes no
15	result. The git or git-annex id of each metadata file read is printed below; those of the images are
16	in the snapshot's file list, which the code reads.
17	
18	**What the dataset holds.** One T1 image and one 528-volume BOLD run for each of 35 subjects, the
19	timing of the task blocks, and seven accuracy scores per subject in the `*_scans.tsv` files. It holds
20	no reaction times, no single-trial responses, and not the second functional run (the "fast mapping"
[... 784 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work--temp-work/5b04564e-71de-4734-8680-e01c84bc4a68/tool-results/bwiuukdgj.txt"
}
```

```
1	 -0.71          3.08  False
2	right precentral         2.76          4.94  False
3	  highest peaks: 
4	
5	The paper's contrast, (2a), with the affine part of the normalization alone:
6	
7	--- OUT stream
8	threshold 5.38, 7 clusters, 1 of 4 found
9	                  t_at_table1  max_t_within  found  peak_t           xyz    mm      k cluster_max_within
10	region                                                                                                  
11	PrC                      0.85          7.19  False     NaN           NaN   NaN    NaN                NaN
12	left MFG                 2.07          3.57  False     NaN           NaN   NaN    NaN                NaN
13	left DLPFC               6.32          8.12   True    8.12  (-42, 8, 34)  9.49  344.0               True
14	right precentral         2.30          5.06  False     NaN           NaN   NaN    NaN                NaN
15	
16	--- OUT display_data
17	<Figure size 1300x260 with 7 Axes>
18	--- OUT stream
19	Reading (2a). Circles: Table 1 peaks within 6 mm of the slice. Map maximum t = 19.8; 110 voxels exceed the colour range.
20	
[... 720 more lines not kept]
```

**Agent calls Bash**

```bash
cd  cat paper/*.txt | sed -n '1,400p' | cut -c1-3000 | grep -n -i -E "centered|baseline|across all runs|motion|hippocamp|r \(33\)|r\(33\)|leave|remaining|48|excluded" | head -50
```

Result: not kept, because it reads the paper's text.

**Agent calls Bash**

```bash
cd  python3 -I - <<'E'
import json,base64,os
n=json.load(open('reproduce_bursley_2016.ipynb'))
for i,c in enumerate(n['cells']):
    print(i,c.get('id'),c['metadata'],c.get('execution_count'))
    for j,o in enumerate(c.get('outputs',[])):
        d=o.get('data',{})
        if 'image/png' in d:
            p=f"{os.environ['TMPDIR']}/c{i}_{j}.png"; b=d['image/png']; open(p,'wb').write(base64.b64decode(''.join(b))); print('   ',p)
E
grep -n "18\|neighb\|generate_binary\|^def " offline.py | head -80
```

```
0 cell-00 {} None
1 cell-01 {'execution': {'iopub.execute_input': '2026-12-30T23:37:59.866715Z', 'iopub.status.busy': '2026-12-30T23:37:59.866566Z', 'iopub.status.idle': '2026-12-30T23:38:21.615270Z', 'shell.execute_reply': '2026-12-30T23:38:21.614604Z'}} 1
2 cell-02 {} None
3 cell-03 {'execution': {'iopub.execute_input': '2026-12-30T23:38:21.616967Z', 'iopub.status.busy': '2026-12-30T23:38:21.616818Z', 'iopub.status.idle': '2026-12-30T23:38:21.648461Z', 'shell.execute_reply': '2026-12-30T23:38:21.647671Z'}, 'tags': ['sanity']} 2
4 cell-04 {} None
5 cell-05 {} None
6 cell-06 {'execution': {'iopub.execute_input': '2026-12-30T23:38:21.649875Z', 'iopub.status.busy': '2026-12-30T23:38:21.649740Z', 'iopub.status.idle': '2026-12-30T23:38:21.932150Z', 'shell.execute_reply': '2026-12-30T23:38:21.931562Z'}, 'tags': ['finding-duplicate-recording']} 3
7 cell-07 {} None
8 cell-08 {} None
9 cell-09 {'execution': {'iopub.execute_input': '2026-12-30T23:38:21.933950Z', 'iopub.status.busy': '2026-12-30T23:38:21.933804Z', 'iopub.status.idle': '2026-12-30T23:38:22.101749Z', 'shell.execute_reply': '2026-12-30T23:38:22.101124Z'}, 'tags': ['finding-no-reaction-times']} 4
10 cell-10 {'execution': {'iopub.execute_input': '2026-12-30T23:38:22.103172Z', 'iopub.status.busy': '2026-12-30T23:38:22.103015Z', 'iopub.status.idle': '2026-12-30T23:38:22.261866Z', 'shell.execute_reply': '2026-12-30T23:38:22.261200Z'}, 'tags': ['finding-zero-vocabulary-scores']} 5
11 cell-11 {'execution': {'iopub.execute_input': '2026-12-30T23:38:22.263326Z', 'iopub.status.busy': '2026-12-30T23:38:22.263193Z', 'iopub.status.idle': '2026-12-30T23:38:22.595997Z', 'shell.execute_reply': '2026-12-30T23:38:22.595260Z'}, 'tags': ['finding-scans-filename']} 6
12 cell-12 {} None
13 cell-13 {'execution': {'iopub.execute_input': '2026-12-30T23:38:22.597592Z', 'iopub.status.busy': '2026-12-30T23:38:22.597443Z', 'iopub.status.idle': '2026-12-30T23:38:23.004989Z', 'shell.execute_reply': '2026-12-30T23:38:23.004366Z'}, 'tags': ['cl
[... 112 more lines not kept]
```

**Agent calls Bash**

```bash
cd  n=$(grep -n "^def center\|^def no_solution\|^def match\|^def local_maxima" offline.py | cut -d: -f1 | sort -n | head -1); sed -n "${n},\$p" offline.py; grep -n "affine" offline.py | head -30
```

```
def local_maxima(t, u):
    """Voxels above u that no neighbour exceeds, among 18 neighbours as in SPM8 (spm_max.m, src/spm_get_lm.c)."""
    v = np.where(np.isfinite(t), t, -np.inf).reshape(SHAPE)
    near = ndimage.generate_binary_structure(3, 2)
    return np.flatnonzero(((ndimage.maximum_filter(v, footprint=near) == v) & (v > u)).ravel())


def match(g, peaks=PEAKS, dist=RADIUS):
    """For each peak of Table 1, the suprathreshold cluster (more than 20 voxels) with a peak within `dist` mm: the
    cluster's own maximum, or any local maximum in it."""
    loc = local_maxima(g["t"], g["u"])
    size = g["table"].set_index("cluster").k
    rows = []
    for name, p in peaks.items():
        d = np.linalg.norm(GRID_XYZ - p, axis=1)
        near = [i for i in loc if d[i] <= dist and g["label"][i] in size.index]
        at = np.argmin(d)
        r = dict(region=name, t_at_table1=g["t"][at], max_t_within=np.nanmax(np.where(d <= dist, g["t"], np.nan)))
        if near:
            i = max(near, key=lambda j: g["t"][j])
[... 288 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c23_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c21_1.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c34_6.png"
}
```

Result: no output.

**Agent calls Bash**

```bash
cd  grep -n -i -E "52\.0|chance|immediate-recall condition were|not used|8\.73|7\.41|reaction time|1\.091|Table 1|rank" paper/*.txt | cut -c1-900; grep -c "^- id:" bursley-2016.yaml; grep -c "^- claim:" bursley-2016-01.yaml; python3 - <<'E'
import yaml
c=yaml.safe_load(open('bursley-2016.yaml'));a=yaml.safe_load(open('bursley-2016-01.yaml'))
from collections import Counter
print(len(c['claims']),len(a['outcomes']),Counter(o['outcome'] for o in a['outcomes']),[o['claim'] for o in a['outcomes'] if o.get('assumed')],[f.get('severity') for f in a['findings']])
print([x['id'] for x in c['claims']]==[o['claim'] for o in a['outcomes']])
E
```

Result: not kept, because it reads the paper's text.

**Agent**

# Verifier report, round 2: bursley-2016-01

The claims file has 13 claims and the attempt record has 13 outcomes with the same ids: 5 reproduced, 1 partially reproduced, 6 not reproduced and 1 blocked. I did not query the archive or re-run anything this round. I read the outputs, figures and helper code.

## 1. Outcomes and assumptions

I agree with all 13 outcomes.

| Claim | Stated outcome | Agree | Comment |
|---|---|---|---|
| fig2-distractor-improves-recall | reproduced | yes | Cell 13. All three values are within tolerance, p = 0.039. |
| vocabulary-accuracy-no-difference | reproduced | yes | Cell 16. |
| vocabulary-rt-no-difference | blocked, data_missing | yes | Cell 9 now covers the MRIQC tables as well. |
| fig3-encoding-clusters | partially_reproduced, assumed | yes | Cells 33 and 34. The any-local-maximum assumption is stated and follows the criterion's wording ("a peak"). The PrC half is weak: it is lost with affine-only normalization, and under (2a) with the duplicate kept in. |
| table1-encoding-peaks | not_reproduced | yes | Cell 37. 1 of 8 values is within tolerance under (2a), 0 of 8 under (2b). |
| fig4-dlpfc-discriminates-vocabulary-tasks | not_reproduced | yes | Cell 46. The lowest p of any reading is 0.313. |
| fig4-prc-discriminates-vocabulary-tasks | not_reproduced | yes | Cell 49. The lowest p of any reading is 0.081. The two variants that pass (cell 49, p = 0.031; cell 42, p = 0.018) do not decide under the criterion, and both are disclosed. |
| fig4-mfg-marginal-discrimination | not_reproduced | yes | Cell 52. The lowest p is 0.270. |
| fig4-precentral-no-discrimination | reproduced | yes | Cell 55. Weak evidence, and stated as such. |
| hippocampus-no-discrimination | reproduced, assumed | yes | Cell 58. The atlas assumption is stated and reasonable, as the criterion lets the atlas decide. |
| fig4-dlpfc-encoding-classified-as-distractor | not_reproduced, assumed | yes, as an unstable result | Cell 64: 51.44%, p = 0.242. See below. |
| fig4-prc-encoding-not-above-chance | reproduced, assumed | yes | Cell 67: 49.67%, p = 0.623. Every own-mean reading agrees and every training-mean reading disagrees. The assumption is stated. |
| no-temporal-proximity-effect | not_reproduced | yes | Cell 70. Under reading (a), which decides, r is 0.79 or more in every row. No `assumed` flag is needed. |

**The DLPFC encoding assumptions.** There are three: training on all four blocks, dropping the first 4 volumes, and the joint own mean. All are stated and each is reasonable.
- Changing only the dropped volumes gives 52.21%, Z = 1.79, p = 0.037. That would reproduce the claim and is very close to the paper's 52.0%, Z = 1.89, p = 0.030.
- The outcome should therefore always be quoted with the word "unstable", as the record and cell 65 do.
- The joint mean was adopted after round 1. That it was adopted "before its own result was computed" is the author's statement. The files cannot confirm it.

**Claims file.** I again found no place where it misreads the paper.

## 2. Sentences against the printed outputs

The numbers in every "**Result:" conclusion match the outputs. The following sentences are not supported, or go further than the outputs.

**Attempt record**
1. table1-encoding-peaks, deviations: "Peak height and cluster size depend on the normalization and the threshold more than the presence of a cluster does." Nothing printed shows this, and cell 34 points the other way. With affine-only normalization the PrC match disappears, while the left DLPFC peak changes only from 8.45 to 8.12 and its cluster from 391 to 344 voxels. Peak height also does not depend on the threshold. Delete or reword.
2. fig4-prc-encoding, notes: "With the training data's means removed the percentage is 60 to 66% with p of 0.005 or less". This holds for the two-block readings only. The three-block variant gives 55.7%, p = 0.049 (cell 67). Cell 68 has the qualifier "over the same two blocks"; the record lacks it.
3. Finding 3: "the header description reads FSL5.0". Cell 30 prints this for sub-01 only. "neither the README nor the sidecars say so" is not printed anywhere.

**README**
4. "The two results on encoding activity depend on which mean is removed from the encoding volumes and on whether the first 4 are dropped". The second half is true of left DLPFC only. In PrC, keeping the 4 volumes changes no outcome (cell 67: p = 0.623 against 0.527).
5. "It takes about 17 minutes on 4 CPUs". Cell 20 alone prints 17.9 minutes. "streams 3.7 GB" is not printed.

**Notebook**
6. Cell 72 (Summary): "The behavioural results are reproduced to the printed digits." This is too broad. The reaction-time result is blocked, and the recall p is 0.039 against the printed 0.040 (cell 13). It should say the two accuracy results, with their means and t.
7. Cell 72: "slow signal change leaves the classifier of the vocabulary tasks with little power". This is a reasonable inference from cell 42, but power was not measured. In left DLPFC, removing a linear drift does not bring the effect out (p = 0.409). "Probably" would fit.
8. Cell 65: "The effect is not specific to left DLPFC either". Under the adopted reading there is no significant effect in left DLPFC. Better: "a region that does not discriminate the tasks passes the same test".
9. Cell 0: snapshot 00001 "differs from it in `CHANGES` and `dataset_description.json` alone". The notebook compares only the two duplicated image pairs between snapshots (cell 6).

**Omission.** Cell 71 and the record give reading (b) of the temporal claim only for the adopted row (p = 0.043). In cell 70, 4 of the 24 two-block rows have p ≥ 0.05 on 33 degrees of freedom (0.057 twice, 0.106 and 0.121). Reading (b) does not decide, but the conclusion should say that it is mixed.

**My round-1 reasons.** They are stated faithfully, mostly in my own words, with some points from my problem list merged in. For left DLPFC encoding, two sensitivity results I gave are left out of the reason: p = 0.003 for late dropping and p = 0.024 for three blocks. The record's notes give the equivalent results under the new adopted reading, so nothing is hidden.

## 3. Round-1 points

| # | Point | Status |
|---|---|---|
| 1 | What counts as a peak | Resolved. It opens the conclusion (cell 35), with both counts given. |
| 2 | Which mean is removed from the encoding volumes | Resolved as disclosure. It is labelled an assumption, and cell 62 shows what each centering can detect (37%, 40% and 100%). |
| 3 | How the reading was justified | Resolved. The standard-error argument and the "fixed before" statement are withdrawn. |
| 4 | Joint own mean not run | Resolved. It was run and adopted, and the outcome is called unstable. |
| 5 | Slow drift and d' of exactly 0 | Resolved. Cell 42 gives fold counts, zeros, the n of each test and a detrended variant. |
| 6 | Weak positive control | Resolved by wording (cell 41). |
| 7 | Duplicated recording | Resolved. |
| 8 | Normalization | Partly resolved. The overlays for sub-30, sub-02 and sub-38 (cell 23) look well aligned. SPM8 itself was not run, and the affine-only map shows that the PrC match depends on the normalization. |
| 9 | Realignment before deposit | Resolved. MRIQC motion is now printed (cell 30). |
| 10 | 26 neighbours against 18 | Resolved in `local_maxima`. |
| 11 | Hard margin and rank-sum not shown | Resolved. The difference from C = 1 is 0.0 (cell 40), and rank-sum p-values are in cells 64 and 67. |
| 12 | Subject-specific hippocampus | Not run. The reason is given and is acceptable. |
| 13 | Degrees of freedom | Resolved. Both are printed (cell 70). |

**What remains that bears on a conclusion**
- **fig3-encoding-clusters:** the PrC match rests on the peak rule and on ANTs standing in for SPM8. Losing it would make the outcome not_reproduced.
- **fig4-dlpfc-encoding:** the outcome depends on whether the first 4 encoding volumes are dropped and on which mean is removed. Only the authors can settle this.
- **fig4-prc-encoding:** the outcome depends on which mean is removed.
- **The discrimination nulls:** these are weak. The 95% intervals for left DLPFC, PrC and left MFG include the paper's values.

None of these requires a change of outcome. The wording points in section 2 should be corrected.

## 4. Critical findings

One finding is rated `critical`: number 1, the identical images of sub-07 and sub-11.

- **Shown by the named cell:** `finding-duplicate-recording` is cell 6. It prints identical checksums for both the BOLD and the T1 pair, and the differing sex, task order and scores.
- **Not shown by the named cell:** the statement that the recording follows sub-07's task order (0.078 against 0.050) is in cell 28, tagged `finding-copy-follows-sub-07`. That every other recording fits its own order better is in cell 26. Both are correct, but the finding should name these cells too.
- **Strength of the inference:** the task order shows that the recording does not fit sub-11's order. Fifteen subjects share order A, so it is consistent with sub-07 but does not identify that person uniquely. "sub-11's own images are missing" is well supported.
- **Versions:** cell 6 shows the duplication in 1.0.0 and prints `True` for the same two pairs in 00001. Both named versions are supported. No `fixed_in` is given, which is correct, as no version shown fixes it.
- **Rating:** `critical` is right. One recording is deposited as two subjects, one of them with the wrong task order, and the notebook reports no notice of it in the files. An analysis that takes the files as given counts one person twice and models sub-11 with the wrong blocks.

## End of run

17 turns, 2 minutes, $1.24 at API prices, result: success.
