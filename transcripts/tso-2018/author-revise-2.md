# tso-2018 · author-revise-2 · run 52864990467

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/tso-2018/verifier-2-report.md; ls -R entries/tso-2018 | head -80; ls paper questions transcripts/tso-2018; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8eec695-3307-4fcf-a700-40c6290def7f/tool-results/bkr82lx8e.txt

Preview (first 2KB):
# Protocol for an attempt

Version: `pilot-20`. Record this version in the attempt's provenance.

This is what agents, or people, do to attempt a target and deposit the
result. A target is a dataset in a public archive and a paper it names. How
each archive's datasets are named, versioned and read is in
[archives.md](archives.md); the examples here are from DANDI, the first. It is written from the pilot attempts
([pilot notes](https://github.com/encorescience/encore-registry/blob/main/docs/pilot-notes.md)); the reasons for the rules are there.

An attempt has three roles, each a separate run with a separate context:

- The **reader** reads the paper and writes the claims file: every finding,
  and how each is to be tested, taken from the paper. A second reader checks
  it against the paper. Readers never see the dataset's data.
- The **author** tests the claims on the dataset. It reads the paper to
[... 19 more lines not kept]
```

```
Thu Dec 31 00:03:55 UTC 2026
# Round 2 verification: tso-2018-01

Cell numbers are 0-based indices in the notebook handed over now. The claims file has 12 claims and the attempt record has 12 outcomes.

## 1. Outcomes and assumptions

I agree with all 12 outcomes.

| Claim | Outcome | Agree | Assumption, or basis |
|---|---|---|---|
| fig1a-ratings-matched | blocked (data_missing) | yes | No ratings files (cells 3, 11). |
| fig1b-appraisal-time | blocked (data_missing) | yes | No press times (cell 11). |
| neurosynth-eleven-clusters | reproduced | yes | 1,000 studies, 135 clusters, 11 large, 11 regions (cell 23). |
| table1-neurosynth-values | reproduced | yes | **Assumed: downsampling and reclustering.** Stated and reasonable. The reading is not in M4 and was found by matching Table 1; the record says both. Under M4's own nearest-neighbour reading the grade would be partial (8 of 11). All 11 sizes match exactly, and no other of the nine combinations matches more than 2 (cell 26). |
| table2-social-regions | partially_reproduced | yes | **Assumed: SPM8 style normalization.** Stated and reasonable: 10 of 10 Table 2 peaks lie on SPM's grid, 0 on FSL's (cell 26). 5 of 9 regions against 4 of 9 (cell 29). |
| table2-cluster-values | not_reproduced | yes | 2 and 4 of 17 values; 9 are needed for partial (cell 33). |
| fig2-map-overlap | partially_reproduced | yes | **Assumed: significant clusters, SPM8 style.** Stated and reasonable from the legend. 6, 4 or 9 of 9 by reading (cell 36). |
| fig3-social-higher-all-rois | reproduced | yes | 11 of 11 in all 16 combinations (cell 41). |
| fig3-bf-nine-of-eleven | partially_reproduced | yes | 7 above 3, and 8 or 9 above 1, in all 16 (cell 44). |
[... 510 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,430p docs/protocol.md
```

```
### 1. Get the paper

The workflow puts the paper's full text, and its PDF where there is one, under
`paper/`: the main text, the Methods, and the supplement. Read the text; open
the PDF only to read a figure or a table the text garbles. If the full text is
not there, or lacks the Methods or a supplement the results rest on, stop:
write no claims, and end with a report that names what is missing, so that it
can be supplied. Never write claims from the abstract. Do not copy figures.
Do not look at the dataset's data: its title and description on the archive
are enough to know which paper and which experiments it is meant to hold. A
data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
documentation) is a longer description, to be read for that alone; it is not
the paper, and no claim comes from it.

### 2. Read the paper's code

Read the code the paper links to before writing criteria. Say what it holds,
and record the repository and commit read. Where the Methods leave a choice
open and the code settles it, follow the code and say so. Where they disagree,
follow the Methods for the main result and name the code's choice as a
[... 366 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 430,819p docs/protocol.md
```

```
Aim for under ten minutes, and keep every notebook under sixty in your own
  run. The verifier's re-run and the pull request's checks allow eighty, as a
  download from the archive can be slower there; that margin is not for
  using. If the analysis
  runs many small model fits, limit linear-algebra threads to one.
- **Keep it within memory.** The runner has 16 GB of memory and 4 CPUs, shared
  with the agent itself. Read a large file as a stream (decompress and iterate
  over it, or read the slices needed), not whole into memory; hold one large
  file's contents at a time; and run in parallel only as many as fit. A run
  that exhausts the memory ends the whole job, with nothing saved: on
  2026-11-06 an author run was killed nine times this way, each time on its
  full run, by a helper that read four sequencing libraries at once into
  lists of lines. The runner now ends the largest Python process when
  almost no memory is free: a command that stops with `Terminated` or
  `Killed` was using too much, so read less at once before running it again.
- **Develop on a subset.** Build and debug each analysis on one or two
  sessions, or a few units, and run it on the whole dataset once, when it
  works; do not re-run whole notebooks to test a change. Time the subset and
  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
  in kilobytes on Linux), and estimate the whole. If the estimate is over the
[... 370 more lines not kept]
```

**Agent calls Bash**

```bash
ls attempts* | grep -i tso; grep -rl tso-2018 --include=*.yaml --include=*.json . | head; cat entries/tso-2018/entry.yaml entries/tso-2018/README.md; wc entries/tso-2018/*; git log --stat | head -20; cat transcripts/tso-2018/author-revise-1-report.md
```

```
tso-2018-01.yaml
watson-2016-01.yaml
watson-2016-02.yaml
watson-2016-03.yaml
grep: ./.mcp.json: Permission denied
./executed/tso-2018/result.json
./executed/tso-2018/.venv/share/jupyter/kernels/registry-tso-2018/kernel.json
./executed/tso-2018/.clean-run.json
./entries/tso-2018/entry.yaml
./papers/keys.yaml
./attempts/tso-2018-01.yaml
schema_version: 1
name: tso-2018
type: reproduction
title: Social and non-social pictures in the social brain (Tso et al. 2018)
description: Tests the findings of Tso, Rutherford, Fang, Angstadt and Taylor (2018) on OpenNeuro
  ds001339, fMRI of people judging social and non-social pictures. It rebuilds the NeuroSynth map of the
  term "social" from the database release the paper used, maps the social minus non-social contrast from
  the raw functional images, and compares the two by overlap and by Bayes factors in 11 regions. The
  picture ratings and appraisal times are not in the dataset.
[... 106 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/tso-2018-01.yaml; ls -la executed/tso-2018
```

```
<persisted-output>
Output too large (31.6KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8eec695-3307-4fcf-a700-40c6290def7f/tool-results/b5zqqs2nc.txt

Preview (first 2KB):
schema_version: 3
id: tso-2018-01
datasets:
- archive: openneuro
  id: ds001339
  version: '00003'
  doi: 10.18112/openneuro.ds001339.v00003
  relation: primary
paper: doi:10.1371/journal.pone.0196503
date: '2026-12-30'
entry: tso-2018
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
[... 35 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/tso-2018/reproduce_tso_2018.ipynb'))
for i,c in enumerate(n['cells'][:23]):
    print(f"\n##### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('>>',''.join(t))
E
```

```
<persisted-output>
Output too large (33.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8eec695-3307-4fcf-a700-40c6290def7f/tool-results/boqlf1vtn.txt

Preview (first 2KB):
##### 0 markdown c00 None
# Reproducing Tso et al. (2018) from OpenNeuro ds001339

Paper. Tso IF, Rutherford S, Fang Y, Angstadt M, Taylor SF (2018). The "social brain" is highly
sensitive to the mere presence of social information: An automated meta-analysis and an independent
study. *PLOS ONE* 13(5): e0196503. [doi:10.1371/journal.pone.0196503](https://doi.org/10.1371/journal.pone.0196503).
The claims file was written from the version of record (PubMed Central, PMC5933734), its supplement
(S1 Table) and the publisher's copy of the figures.

Dataset. [OpenNeuro ds001339](https://openneuro.org/datasets/ds001339/versions/00003), snapshot
00003, doi:10.18112/openneuro.ds001339.v00003. The paper cites version 00001. This notebook pins 00003,
the newest of the three snapshots, because the events files of 00001 give neither the image nor the
condition of a block, so social and non-social blocks cannot be told apart in it. The images are the
same: the T1 files have the same checksums in all snapshots, and the functional files differ in their
headers only (checked below on the runs read from both).

[... 16 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/tso-2018/reproduce_tso_2018.ipynb'))
for i,c in enumerate(n['cells'][23:],23):
    print(f"\n##### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('>>',''.join(t))
E
```

```
<persisted-output>
Output too large (89.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8eec695-3307-4fcf-a700-40c6290def7f/tool-results/bw3w7p5ds.txt

Preview (first 2KB):
##### 23 code c21 ['claim:neurosynth-eleven-clusters']
ns = tso.neurosynth(6)
print(f"NeuroSynth release 0.6: {ns['n']} of {ns['total']} studies have the term; p cut for FDR 0.01 = {ns['p_cut']:.2e}, smallest z kept {ns['z'][ns['z'] > 0].min():.2f}")
def components(z, neighbours, sign=1):
    lab, k = ndi.label(z * sign > 0, ndi.generate_binary_structure(3, {6: 1, 18: 2, 26: 3}[neighbours]))
    return lab, np.bincount(lab.ravel())[1:]
def region_of(points):
    c = points.mean(1); return min(tso.TABLE1, key=lambda k: np.linalg.norm(c - np.array(tso.TABLE1[k][2])))
mm2 = prep.apply(ns["affine"], np.indices(ns["z"].shape).reshape(3, -1).astype(float))
def present(lab, size, reach=3.0):
    big = np.isin(lab.ravel(), np.flatnonzero(size >= 100) + 1)
    return [k for k, v in tso.TABLE1.items() if (((mm2[:, big] - np.array(v[2])[:, None]) ** 2).sum(0) <= reach ** 2 + 1e-6).any()]
rows = []
for nb in (6, 18, 26):
    lab, size = components(ns["z"], nb); both = size.size + components(ns["z"], nb, -1)[1].size
    rows.append({"neighbours": nb, "clusters": size.size, ">= 100 voxels": int((size >= 100).sum()), "under 10 voxels": int((size < 10).sum()), "Table 1 regions in large clusters": len(present(lab, size)), "clusters with negative z too": both})
[... 8 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8eec695-3307-4fcf-a700-40c6290def7f/tool-results/b5zqqs2nc.txt"
}
```

```
1	schema_version: 3
2	id: tso-2018-01
3	datasets:
4	- archive: openneuro
5	  id: ds001339
6	  version: '00003'
7	  doi: 10.18112/openneuro.ds001339.v00003
8	  relation: primary
9	paper: doi:10.1371/journal.pone.0196503
10	date: '2026-12-30'
11	entry: tso-2018
12	provenance:
13	  kind: agent
14	  accountable:
15	    name: CatalystNeuro
16	  agent:
17	    harness: Claude Code
18	    model: claude-opus-5-6
19	    protocol: pilot-20
20	  runner:
[... 469 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8eec695-3307-4fcf-a700-40c6290def7f/tool-results/boqlf1vtn.txt"
}
```

```
1	
2	##### 0 markdown c00 None
3	# Reproducing Tso et al. (2018) from OpenNeuro ds001339
4	
5	Paper. Tso IF, Rutherford S, Fang Y, Angstadt M, Taylor SF (2018). The "social brain" is highly
6	sensitive to the mere presence of social information: An automated meta-analysis and an independent
7	study. *PLOS ONE* 13(5): e0196503. [doi:10.1371/journal.pone.0196503](https://doi.org/10.1371/journal.pone.0196503).
8	The claims file was written from the version of record (PubMed Central, PMC5933734), its supplement
9	(S1 Table) and the publisher's copy of the figures.
10	
11	Dataset. [OpenNeuro ds001339](https://openneuro.org/datasets/ds001339/versions/00003), snapshot
12	00003, doi:10.18112/openneuro.ds001339.v00003. The paper cites version 00001. This notebook pins 00003,
13	the newest of the three snapshots, because the events files of 00001 give neither the image nor the
14	condition of a block, so social and non-social blocks cannot be told apart in it. The images are the
15	same: the T1 files have the same checksums in all snapshots, and the functional files differ in their
16	headers only (checked below on the runs read from both).
17	
18	Outside inputs. (1) The NeuroSynth map of "social". The website that served it is offline (it
19	answered 503 on 2026-12-30), so the map is computed here from the NeuroSynth database, release 0.6 of
20	July 2015 (GitHub `neurosynth/neurosynth-data` at commit 209c33c), with the method of the NeuroSynth
[... 447 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^##### 23/,/^##### 38/p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8eec695-3307-4fcf-a700-40c6290def7f/tool-results/bw3w7p5ds.txt | cut -c1-1500 | head -c 48000 | split -b 24000 - $TMPDIR/p_; ls $TMPDIR; cat $TMPDIR/p_aa
```

```
-home-runner-work--temp
-home-runner-work-encore-registry-encore-registry
bash-edit-diff
p_aa
p_ab
plugin-tool-staging
##### 23 code c21 ['claim:neurosynth-eleven-clusters']
ns = tso.neurosynth(6)
print(f"NeuroSynth release 0.6: {ns['n']} of {ns['total']} studies have the term; p cut for FDR 0.01 = {ns['p_cut']:.2e}, smallest z kept {ns['z'][ns['z'] > 0].min():.2f}")
def components(z, neighbours, sign=1):
    lab, k = ndi.label(z * sign > 0, ndi.generate_binary_structure(3, {6: 1, 18: 2, 26: 3}[neighbours]))
    return lab, np.bincount(lab.ravel())[1:]
def region_of(points):
    c = points.mean(1); return min(tso.TABLE1, key=lambda k: np.linalg.norm(c - np.array(tso.TABLE1[k][2])))
mm2 = prep.apply(ns["affine"], np.indices(ns["z"].shape).reshape(3, -1).astype(float))
def present(lab, size, reach=3.0):
    big = np.isin(lab.ravel(), np.flatnonzero(size >= 100) + 1)
    return [k for k, v in tso.TABLE1.items() if (((mm2[:, big] - np.array(v[2])[:, None]) ** 2).sum(0) <= reach ** 2 + 1e-6).any()]
rows = []
for nb in (6, 18, 26):
[... 227 more lines not kept]
```

**Agent calls Bash**

```bash
cat $TMPDIR/p_ab
```

```
h FLIRT's default cost: regions found", int(j.found.sum()), "of 9:", list(j.region[j.found]))
w = tso.near(REGIONS["R fusiform"][0], 6); on = w & g["sig"]
print(f"\nR fusiform, reading a: {on.sum()} of the {w.sum()} voxels within 6 mm of the peak are in a significant cluster (the R OTJ one), largest z {g['z'][on].max():.2f}, nearest {np.sqrt(((tso.GRID_MM[:, on] - np.array(REGIONS['R fusiform'][0])[:, None]) ** 2).sum(0)).min():.1f} mm from it")
for k in READINGS:
    left = {o: judge(tso.group(contrast([s for s in tso.UNIQUE if s != o], k))) for o in tso.UNIQUE}
    print(f"Regions found of 9 with one participant left out, {READINGS[k]}:", {f"sub-{o:02d}": int(v.found.sum()) for o, v in left.items()}, "| times each is found, of 13:", {q: int(sum(v.found[i] for v in left.values())) for i, q in enumerate(REGIONS)})
>> 
=== (a) SPM8 style: 13 participants, t > 3.05 (p < .005), 54091 voxels, smoothness [10.7, 10.8, 10.6] mm
 label  size      p  p_fdr  peak_z     x     y     z
     1   706 0.0000 0.0000  5.2649 -51.0 -76.0   1.0
    25   528 0.0000 0.0000  5.5673   0.0 -64.0  28.0
    53   445 0.0000 0.0000  4.7887  51.0 -73.0   1.0
    28   278 0.0000 0.0000  4.6927   0.0  59.0  19.0
     2    87 0.0008 0.0103  3.8968 -51.0 -16.0 -14.0
    15    51 0.0068 0.0710  3.9253 -24.0  -7.0 -14.0
    43    49 0.0078 0.0710  4.1922  33.0 -43.0  67.0
    20    39 0.0154 0.1234  4.1027 -21.0  35.0  43.0
    27    35 0.0206 0.1422  3.3921  -6.0   2.0  -8.0
     4    34 0.0222 0.1422  4.0000 -54.0  23.0  19.0
             region  found  max_z cluster
[... 259 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n '/^##### 38/,/^##### 48/p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8eec695-3307-4fcf-a700-40c6290def7f/tool-results/bw3w7p5ds.txt
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Claude requested permissions to edit /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8eec695-3307-4fcf-a700-40c6290def7f/tool-results/bw3w7p5ds.txt which is a sensitive file.
```

**Agent calls Bash**

```bash
sed -n '/^##### 48/,$p' /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8eec695-3307-4fcf-a700-40c6290def7f/tool-results/bw3w7p5ds.txt
```

```
Permission for this tool use was denied. It requires approval, and this session has no approval surface — nobody can answer a permission prompt here — so it was denied automatically. The action was NOT performed; do not claim it succeeded, and do not retry it: this action, and anything else that requires approval, will be denied the same way for the rest of this session. Tell the user what was blocked and why you needed it, then continue with the parts of the task that do not require approval. What required approval: Claude requested permissions to edit /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b8eec695-3307-4fcf-a700-40c6290def7f/tool-results/bw3w7p5ds.txt which is a sensitive file.
```

**Agent**

That saved output file is off limits to `sed`, so I'll print the remaining cells straight from the repository's executed notebook.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/tso-2018/reproduce_tso_2018.ipynb'))
for i,c in enumerate(n['cells']):
    if not 38<=i<=47: continue
    print(f"\n##### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('>>',''.join(t))
E
```

```
##### 38 markdown c36 None
## ROI analysis

### Claim fig3-social-higher-all-rois

> In all 11 NeuroSynth ROIs, social images elicited higher activation than non-social images.

Every combination is run: two normalizations, four forms of the ROI masks, and the first eigenvariate over the
images of both conditions together (`joint`) or over each condition's images (`separate`). The mean over the
ROI is a variant.

`joint` is adopted where one number has to be given, for two reasons. It is the first reading of M5 in the claims
file. And it gives both conditions the same voxel weights, so the difference between them is a difference of one
measure, where separate eigenvariates weight the voxels differently for each condition. The paper does not settle it,
and every grade below is the same under both.

First, how much of each ROI holds data, and why voxels are lost. A voxel is in the analysis mask when its smoothed
signal stays above 0.8 of the global mean in every volume of every participant.

##### 39 code c52 ['sanity']
[... 286 more lines not kept]
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/tso-2018/reproduce_tso_2018.ipynb'))
for i,c in enumerate(n['cells']):
    if i<48: continue
    print(f"\n##### {i} {c['cell_type']} {c.get('id')} {c['metadata'].get('tags')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        print('>>',''.join(t))
E
```

**Agent calls Bash**

```bash
cat entries/tso-2018/prep.py
```

```
##### 48 markdown c44 None
**Result: partially reproduced, on an assumption about the normalization and the masks.** The right inferior frontal
gyrus shows no credible effect: its Bayes factor is 0.54 in the adopted reading and at most 0.74 in all 16
combinations (paper 0.61). The left temporal pole has 1.79 in the adopted reading (paper 0.91), above the
threshold of 1 but in the weakest band, with a difference of 0.134. It is above 1 in 14 of 16 combinations; the two at or below 1
(0.86 and 0.78, affine normalization with linear interpolation) would alone give "reproduced". That
interpolation does not give the paper's masks, so it is not adopted. The analysis mask keeps 95 of the 195 voxels of the
left temporal pole; with all of them (threshold 0.2) its Bayes factor is 1.80.

##### 49 markdown c45 None
### Claim fig3-bayes-factor-values

> The Bayes factors for a Social effect are 7.38 in dmPFC, 3.02 in vmPFC, 0.61 in right IFG, 387.32 in PCC, 27.19 in
> right fusiform gyrus, 583402.3 in left and 185.87 in right occipito-temporal junction, 0.91 in left and 3.22 in
> right temporal pole, and 4.95 in left and 3.59 in right amygdala.

##### 50 code c46 ['claim:fig3-bayes-factor-values']
PAPER = {"dmPFC": 7.38, "vmPFC": 3.02, "R IFG": 0.61, "PCC": 387.32, "R Fusi": 27.19, "L OTJ": 583402.3, "R OTJ": 185.87, "L TempP": 0.91, "R TempP": 3.22, "L Amyg": 4.95, "R Amyg": 3.59}
BAND = {**{k: (3, 10) for k in ("dmPFC", "vmPFC", "R TempP", "L Amyg", "R Amyg")}, "R IFG": (0, 1), "L TempP": (0, 1), "R Fusi": (10, 30), "PCC": (100, np.inf), "L OTJ": (100, np.inf), "R OTJ": (100, np.inf)}
order = list(PAPER); p = pd.Series(PAPER); lo_, hi_ = (pd.DataFrame(BAND)[order].loc[i] for i in (0, 1))
[... 167 more lines not kept]
```

```
"""Registration and resampling for ds001339, in numpy and scipy.

SPM8, SPM12 and FSL, which the paper used, cannot be pinned in a Python lock file, so the steps the paper
names are written here after the published algorithms. Sources of the choices:

- slice timing by sinc interpolation with a Hanning window, realignment to the 10th volume, coregistration to
  the high resolution T1, normalization to MNI152, 6 mm smoothing: the paper, "fMRI acquisition and
  processing", paragraph 2 (M1 of the claims file);
- slice order, sequential ascending: the dataset's task-iaps_bold.json;
- reference slice: the middle of the TR, a standard choice (SPM12's default for the microtime onset);
- normalization (a), SPM8's Normalise (Ashburner & Friston 1999): a 12-parameter affine fit and discrete
  cosine warps with a 25 mm cutoff, 16 iterations, bending energy, regularization 1, images smoothed 8 mm,
  which are the defaults in toolbox/OldNorm of SPM12, whose spm_normalise.m this follows;
- normalization (b), an affine registration with 12 parameters, as FSL's FLIRT does by default, fitted by least
  squares; FLIRT's default cost, the correlation ratio (Jenkinson & Smith 2001), is a variant (`affine_cr`);
- trilinear interpolation, the default of SPM8's Normalise (Write), applied once to the composed transform.
"""
import numpy as np
from scipy import ndimage as ndi
from scipy.optimize import minimize
[... 284 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/tso-2018/tso.py
```

```
"""Loading and analysis for Tso et al. (2018) on OpenNeuro ds001339, snapshot 00003.

Every file is read into memory from the address OpenNeuro gives for this snapshot. Parameters come from the
criteria of claims/tso-2018.yaml (M1 to M6 in its opening comment), which cite the paper, unless a comment
here says "standard choice" (SPM's default, for a detail the paper leaves out) or "assumption".
Registration is in prep.py.
"""
import gzip
import io
import time

import nibabel as nib
import numpy as np
import pandas as pd
import requests
import scipy.sparse as sp
from scipy import integrate, ndimage as ndi, optimize, special, stats

import prep as P

[... 412 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; ls claims | grep tso; ls questions | grep tso; cat executed/tso-2018/result.json executed/tso-2018/.clean-run.json; grep -n "verif\|findings\|proposed" tools/entry.py | head -60; ls attempts/*.yaml | xargs grep -l "  findings:" | head -3; git status --short | head
```

```
Thu Dec 31 00:04:22 UTC 2026
tso-2018.yaml
watson-2016
watson-2016.yaml
watson-2016.yaml
{
 "entry": "tso-2018",
 "python": "3.13",
 "results": [
  {
   "notebook": "reproduce_tso_2018.ipynb",
   "ok": true,
   "seconds": 455,
   "error": null
  }
 ]
}
{
 "entry": "tso-2018",
 "hash": "5f21b6284f8dd621d053ea22643d2acb0af6c6d16f3f5b6a92863f3cd27a8fc0",
[... 53 more lines not kept]
```

**Agent**

Everything is read. Before editing I'll check whether header-only range requests work. They'd let me show the orientation and T1 facts for every participant and snapshot cheaply.

**Agent calls Bash**

```bash
cd executed/tso-2018 && ls .venv/bin | grep -i python | head -3; cd ../..; cat > $TMPDIR/t.py <<'E'
import sys,io,time,re,hashlib
sys.path.insert(0,'entries/tso-2018')
import tso,requests,numpy as np,nibabel as nib
from concurrent.futures import ThreadPoolExecutor
L={t:tso.snapshot(t) for t in("00001","00002","00003")}
print({t:len(v) for t,v in L.items()})
def part(url,a,b):
    r=requests.get(url,headers={"Range":f"bytes={a}-{b-1}"},timeout=60);r.raise_for_status();return r.status_code,r.content
n=tso.bold_name(1,1)
for t in L:
    s,c=part(L[t][n]["urls"][0],0,348);h=nib.Nifti1Header.from_fileobj(io.BytesIO(c+bytes(4)))
    print(t,s,len(c),L[t][n]["size"],h.get_data_shape(),h.get_data_dtype(),int(h['qform_code']),int(h['sform_code']));print(h.get_qform());print(h.get_sform())
t0=time.time()
names=[f for f in L["00003"] if f.endswith("_bold.nii")]
def one(a):
    t,f=a
    x=L[t][f];_,c=part(x["urls"][0],0,348);h=nib.Nifti1Header.from_fileobj(io.BytesIO(c+bytes(4)))
    m=x["size"]//2;_,d=part(x["urls"][0],m,m+65536)
    return t,f,int(h['qform_code']),int(h['sform_code']),str(np.diag(h.get_qform())[:3].round(4).tolist()),str(h.get_qform()[:3,3].tolist()),str(h.get_sform().round(4).tolist()),x["size"],hashlib.md5(d).hexdigest()
import pandas as pd
with ThreadPoolExecutor(8) as p: r=list(p.map(one,[(t,f) for t in L for f in names if f in L[t]]))
d=pd.DataFrame(r,columns="tag file qc sc qd qo sf size md5".split())
print(time.time()-t0);print(d.groupby(["tag","qc","sc","qd","qo","sf"]).size().to_string())
print("runs with same size & chunk across tags",(d.groupby("file")[["size","md5"]].nunique()==1).all(axis=1).sum(),d.file.nunique())
ids=pd.DataFrame({t:{f:x["id"] for f,x in L[t].items() if f.endswith(".nii")} for t in L});eq=ids.nunique(axis=1)==1
print(eq.groupby(ids.index.str.contains("T1w")).agg(["sum","size"]))
for t in L: print(t,tso.fetch(L[t]["sub-01/func/sub-01_task-iaps_run-01_events.tsv"]["urls"][0]).decode()[:200])
hs=[]
for s in range(1,15):
    c=part(L["00003"][f"sub-{s:02d}/anat/sub-{s:02d}_acq-highres_T1w.nii"]["urls"][0],0,348)[1];h=nib.Nifti1Header.from_fileobj(io.BytesIO(c+bytes(4)));print(s,h.get_data_shape(),h.get_zooms(),h.get_data_dtype(),h['descrip'])
    c=part(L["00003"][f"sub-{s:02d}/anat/sub-{s:02d}_T1w.nii"]["urls"][0],0,348)[1];h=nib.Nifti1Header.from_fileobj(io.BytesIO(c+bytes(4)));print('   ov',h.get_data_shape(),h.get_zooms(),np.diag(h.get_best_affine())[:3])
E
time executed/tso-2018/.venv/bin/python $TMPDIR/t.py
```

```
ipython
ipython3
python
{'00001': 171, '00002': 171, '00003': 172}
00001 206 348 39321952 (64, 64, 40, 120) int16 1 1
[[3.125 0.    0.    0.   ]
 [0.    3.125 0.    0.   ]
 [0.    0.    3.    0.   ]
 [0.    0.    0.    1.   ]]
[[0. 0. 0. 0.]
 [0. 0. 0. 0.]
 [0. 0. 0. 0.]
 [0. 0. 0. 1.]]
00002 206 348 39321952 (64, 64, 40, 120) int16 1 1
[[3.125 0.    0.    0.   ]
 [0.    3.125 0.    0.   ]
 [0.    0.    3.    0.   ]
 [0.    0.    0.    1.   ]]
[[0. 0. 0. 0.]
 [0. 0. 0. 0.]
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 350,450p tools/entry.py
```

```
report.error(where, f"`provenance: author_notes` names {issue}, which is not a note in "
                                        f"papers/author-notes/{key}.yaml")
            if there and not named:
                report.error(where, f"the paper's authors had sent notes (papers/author-notes/{key}.yaml) when this "
                                    "attempt was made; list those it used under `provenance: author_notes`")
        for n, f in enumerate(attempt.get("findings") or [], 1):
            if told and f.get("kind") in ("other", "selection_undocumented") and not f.get("about"):
                report.error(where, f"finding {n} ({f.get('kind')}): say what it is about, `about: data` or `about: paper`")
            about = f.get("about") or ("paper" if f.get("kind") in ("methods_unavailable", "code_mismatch",
                                                                   "paper_inconsistency") else "data")
            if told and about == "data" and len(used) > 1 and not f.get("datasets"):
                report.error(where, f"finding {n}: the attempt used {len(used)} datasets; name the ones it is about "
                                    f"(`datasets:`, from {', '.join(used)})")
            # From pilot-18 a finding about the data says how much it harms a user of the dataset (docs/protocol.md,
            # the attempt record). Earlier attempts were not asked.
            if version and int(version[1]) >= 18 and about == "data" and not f.get("severity"):
                report.error(where, f"finding {n}: it is about the data; give its `severity` (critical, major, minor "
                                    f"or none, as docs/protocol.md defines them)")
            for d in f.get("datasets") or []:
                if str(d) not in used:
[... 81 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/u.py <<'E'
import sys
sys.path.insert(0,'entries/tso-2018')
import tso,collections
from concurrent.futures import ThreadPoolExecutor
from scipy import stats
L={t:tso.snapshot(t) for t in("00001","00002","00003")}
def c(a): t,f=a; return t,tuple(tso.fetch(L[t][f]["urls"][0]).decode().split("\n")[0].split("\t"))
with ThreadPoolExecutor(8) as p: print(collections.Counter(p.map(c,[(t,f) for t in L for f in L[t] if f.endswith("events.tsv")])))
E
time executed/tso-2018/.venv/bin/python $TMPDIR/u.py
```

**Agent calls Bash**

```bash
grep -n "FLIRT\|sub-07\|anovaBF" transcripts/tso-2018/author-revise-1.md | cut -c1-400 | head -30; grep -n -A25 "findings:" $(grep -l "round 2\|Round 2" attempts/*.yaml | head -1) | tail -30
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json
a=json.load(open('entries/tso-2018/reproduce_tso_2018.ipynb'));b=json.load(open('executed/tso-2018/reproduce_tso_2018.ipynb'))
print(len(a['cells']),[ (x['id'],y['id']) for x,y in zip(a['cells'],b['cells']) if x['source']!=y['source'] or x['id']!=y['id']],type(a['cells'][0]['source']),a['nbformat_minor'])
raw=open('entries/tso-2018/reproduce_tso_2018.ipynb').read()
print([ (i,e) for i in (1,2,4) for e in(True,False) if json.dumps(a,indent=i,ensure_ascii=e)+"\n"==raw or json.dumps(a,indent=i,ensure_ascii=e)==raw])
E
nproc; free -g | head -2
```

```
Counter({('00003', ('onset', 'duration', 'Run', 'Trial', 'image')): 70, ('00001', ('onset', 'duration', 'run', 'trial')): 69, ('00002', ('onset', 'duration', 'run', 'trial')): 69})

real	0m6.338s
user	0m3.339s
sys	0m0.297s
```

```
53:| table2-social-regions | partially_reproduced (assumption: SPM-style normalization) | SPM style finds 5 of 9 regions (partial); FLIRT style finds 4 of 9 (not reproduced) (cell 25). I adopt SPM style: SPM8 is named, and all 10 Table 2 peaks lie on SPM's default grid against 0 on FSL's (cell 23). The result sits on the 5-region boundary. |
54:| table2-cluster-values | not_reproduced | 2 of 17 values (SPM) and 4 of 17 (FLIRT) are within 10%, and partial needs 9 (cell 28). The three largest clusters are still L OTJ, PCC and R OTJ. |
55:| fig2-map-overlap | partially_reproduced (assumption: significant clusters, SPM style) | Significant clusters overlap in 6 of 9 regions (SPM) or 4 of 9 (FLIRT); both amygdalae and R tempora
241:14	- normalization (b), an affine registration with 12 parameters, as FSL's FLIRT does by default;
391:(b) FSL FLIRT style, 14 as deposited, variant: 2 of 17 values within 10%
452:# Code. The paper links no analysis code. It names SPM8, SPM12, FSL (mcflirt) and the anovaBF command
594:Both tools installed. Next I'm adding the requested outputs to the helpers: fit measures, coverage, and an affine variant that uses FLIRT's own cost.
601:s=s.replace("""- normalization (b), an affine registration with 12 parameters, as FSL's FLIRT does by default;
602:""","""- normalization (b), an affine registration with 12 parameters, as FSL's FLIRT does by default, fitted by least
603:  squares; FLIRT's default cost, the correlation ratio (Jenkinson & Smith 2001), is a variant (`affine_cr`);
612:    """Affine from template mm to image mm with FLIRT's default cost, the correlation ratio, refined from the
613:    least squares fit `start` by Powell's method at 8 and 4 mm. FLIRT's search over large angles is not needed."""
639:    (M) and its cosine warps (C), and a variant of the affine with FLIRT's default cost (R)."""''')
681:# outside check: real FLIRT 12 dof default cost, per participant, against the fits of prep.py
876:b<-extractBF(anovaBF(v~Socialness+id,
[... 41 more lines not kept]
```

```
57 [] <class 'list'> 5
[(1, True), (1, False)]
4
               total        used        free      shared  buff/cache   available
Mem:              15           1          10           0           4          14
```

**Agent**

Now the notebook edits.

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json
p='entries/tso-2018/reproduce_tso_2018.ipynb'
nb=json.load(open(p)); by={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    s=''.join(by[i]['source']); assert s.count(a)==1,(i,s.count(a),a[:60]); by[i]['source']=s.replace(a,b).splitlines(True)
def new(after,i,typ,src,tags=None):
    c={'cell_type':typ,'id':i,'metadata':{'tags':tags} if tags else {},'source':src.splitlines(True)}
    if typ=='code': c.update(execution_count=None,outputs=[])
    k=[x['id'] for x in nb['cells']].index(after); nb['cells'].insert(k+1,c); by[i]=c
# item 11
rep('c00','''The images are the
same: the T1 files have the same checksums in all snapshots, and the functional files differ in their
headers only (checked below on the runs read from both).''','''The images are the
same as far as they were compared (printed below): every T1 file has the same checksum in all three snapshots, the
runs of sub-04 and sub-14 have the same voxels in all three, and every other functional file has the same size and the
same 64 KB in its middle. The headers of the functional files differ.''')
rep('c07','for tag in listing:\n','hashes = {}\nfor tag in listing:\n')
rep('c07','        h = list(pool.map(voxels, pairs))\n','        h = hashes[tag] = list(pool.map(voxels, pairs))\n')
rep('c10','''The origin of the functional headers is a corner voxel, so these headers do not place the images
relative to the T1 either.''','''The origin of the functional headers is a corner voxel, so these headers do not place the images
relative to the T1 either. The next cell reads the headers of all runs in the three snapshots.''')
new('c10','c57','code','''# Headers of every functional file in the three snapshots, and whether the images are the same files or voxels
bolds = [f for f in files if f.endswith("_bold.nii")]
def header(a):
    tag, name = a; f = listing[tag][name]; url, mid = f["urls"][0], f["size"] // 2
    h = nib.Nifti1Header.from_fileobj(io.BytesIO(tso.fetch(url, span=(0, 348)) + bytes(4))); S = h.get_sform()
    return dict(snapshot=tag, file=name.split("/")[-1], qform_xyz=str(np.diag(h.get_qform())[:3].tolist()), qform_code=int(h["qform_code"]), sform_code=int(h["sform_code"]),
                sform="same as qform" if np.allclose(S, h.get_qform()) else "all zero" if not S[:3].any() else "other", size=f["size"], middle=hashlib.md5(tso.fetch(url, span=(mid, mid + 65536))).hexdigest())
with ThreadPoolExecutor(8) as pool:
    heads = pd.DataFrame(pool.map(header, [(t, f) for t in listing for f in bolds]))
print("Functional files by header:"); print(heads.groupby(["snapshot", "qform_xyz", "qform_code", "sform_code", "sform"]).size().rename("files").reset_index().to_string(index=False))
print("Files of 00001 whose sform is not all zero:", heads.file[(heads.snapshot == "00001") & (heads.sform != "all zero")].tolist())
print("Functional files with the same size and the same 64 KB in the middle in all three:", int((heads.groupby("file")[["size", "middle"]].nunique() == 1).all(axis=1).sum()), "of", len(bolds))
print("Files of sub-04 and sub-14 with the same voxels in all three (whole image):", sum(a is not None and a == b == c for a, b, c in zip(*hashes.values())), "of", sum(a is not None for a in hashes["00003"]))
t1s = [f for f in files if f.endswith("T1w.nii")]
print("T1 files with the same checksum in all three:", sum(len({listing[t][f]["id"] for t in listing}) == 1 for f in t1s), "of", len(t1s))
''',['finding-sform-empty','sanity'])
new('c57','c58','code','''# The events files of 00001 and 00002 give neither the picture nor the condition
def first_line(a): return a[0], tuple(tso.fetch(listing[a[0]][a[1]]["urls"][0]).decode().split("\\n")[0].split("\\t"))
with ThreadPoolExecutor(8) as pool:
    lines = pd.Series(list(pool.map(first_line, [(t, f) for t in listing for f in listing[t] if f.endswith("_events.tsv")])))
for (tag, cols), n_ in lines.value_counts().sort_index().items(): print(f"{tag}: {n_} events files with the columns {cols}")
''',['finding-events-no-condition','sanity'])
new('c58','c59','markdown','''The first axis of the functional qform is positive in every run and every snapshot, so the disagreement with the T1 is in
all three. What a reader of the files sees differs. In 00003 the sform is a copy of the qform. In 00001 and 00002 the
sform is all zero in 67 of 68 files, though its code says that it is valid. Software that uses the sform first has no usable orientation there,
and software that uses the qform reads the wrong one. The events files of 00001 and 00002 have no column for the picture or the
condition, which is why 00003 is used. Both are repaired in 00003.
''')
# item 4
rep('c13','(about 5 s for every image)','(median about 5 s for the first three images of a block and 4.4 s for the fourth)')
# item 3
rep('c14','''print(pd.DataFrame([t1(s) for s in (1, 2, 3)]).to_string(index=False))''','''with ThreadPoolExecutor(4) as pool:
    print(pd.DataFrame(pool.map(t1, tso.SUBJECTS)).to_string(index=False))''')
rep('c15','''The high resolution images are skull-stripped (most voxels are exactly 0) and have 116 or more slices of
1.0 mm, not 100 of 1.5 mm. Nothing in the dataset says that they were processed.''','''In all 14 subjects' files the high resolution images are skull-stripped (most voxels are exactly 0) and have 116 or more
slices of 1.0 mm, not 100 of 1.5 mm. Whether they were resampled or acquired that way cannot be told from the files.
Nothing in the dataset says that they were processed.''')
# item 5
rep('c51','''FLIRT was run
outside it on the 13 T1 images, as a check that decides nothing here, and placed the brain close to both affine fits.''','''FLIRT was run
outside it on the 13 T1 images. It placed the brain near the affine fits on average, less so in sub-07. No output here
shows that check, and nothing here rests on it.''')
# item 2, 9
rep('c29','''With one of the 13
participants left out, 5 regions are found in 3 cases and 4 in the other 10.''','''With one of the 13
participants left out, 5 regions are found in 3 cases and 4 in the other 10. The right fusiform is the fifth region in only 2
of the 3; in the third it is the right superior parietal cortex.''')
rep('c29','''Three of the
missing regions have weaker effects near their peaks in reading (a): right superior parietal (z 4.19, 49 voxels,
FDR p = .071) and left superior/middle frontal (z 4.10, 39 voxels, p = .123) do not pass the cluster threshold,
and the right amygdala reaches z 2.77 within 6 mm.''','''Two of the
missing regions fall short in cluster size, not in peak height, in reading (a): right superior parietal has z 4.19 (paper 3.85) but
49 voxels (paper 66), FDR p = .071, and left superior/middle frontal has z 4.10 (paper 4.04) but 39 voxels (paper 84), p = .123.
The amygdalae are weaker at the peak: the right one reaches z 2.77 within 6 mm (paper 3.85).''')
# item 8
rep('c32','''and their order is partly the same: these three are the largest here too.''','''but these three are the largest here too, in the paper's order (left occipito-temporal junction, posterior cingulate, right
occipito-temporal junction).''')
# item 1
rep('c41','''Missing voxels are not the explanation, though: with a mask
threshold of 0.2 both ROIs are complete and their Bayes factors are no higher (0.39 and 1.42), again 7 of 9 above 3, with
8 above 1. The paper's 14 participants against 13 here may be part of the difference.''','''With a mask
threshold of 0.2 both ROIs are complete and their Bayes factors are no higher (0.39 and 1.42), again 7 of 9 above 3, with
8 above 1. This does not rule out signal loss as the explanation: the threshold adds back voxels whose functional signal
is low, and does not recover that signal. The value of the right amygdala does depend on those voxels, since it falls from 1.58 to 0.39
when they are added. The shortfall in these two regions cannot be assigned here to signal loss, a misalignment of the functional images to
the T1, the missing participant, or a real difference from the paper.''')
rep('c44','with all of them (threshold 0.2) its Bayes factor is 1.80.','with all of them (threshold 0.2), those of low signal included, its Bayes factor is 1.80.')
rep('c48','''but the count of Bayes factors above 3 is 7
of 9 with full coverage too.''','''and the functional signal of
the lost voxels is low. The count of Bayes factors above 3 is 7 of 9 with those voxels included too, but including them does not recover
their signal, so signal loss is not ruled out as a cause of the shortfall in the right amygdala and right temporal pole.''')
rep('c48','- The T1 images are skull-stripped and resampled, which is not stated.','- The high resolution T1 images are skull-stripped, and their slices (1.0 mm) are not those the paper reports (1.5 mm). Neither is stated.')
rep('c48','- The dataset\'s own DOI field','''- In snapshots 00001 and 00002 the events files give no condition, and the sform of 67 of 68 functional files is all zero. Both are repaired in 00003.
- The dataset's own DOI field''')
# item 7
rep('c46','for r in b.to_numpy()]})','for r in b.to_numpy()], "rank correlation": [stats.spearmanr(r, p).statistic for r in b.to_numpy()], "rank, without L OTJ": [stats.spearmanr(r, p.drop("L OTJ")).statistic for r in b.drop(columns="L OTJ").to_numpy()]})')
# item 10
rep('c55','''        for k in READINGS: r[f"in the study's clusters, {k}"] = int((w & maps[k]["sig"]).sum())
''','''        r[f'of those, in "social" {side} OTJ'] = int((w & rois[METHODS[0]][side + " OTJ"]).sum())
        for k in READINGS:
            r[f"in the study's clusters, {k}"] = int((w & maps[k]["sig"]).sum())
            r[f"of those, in {side} OTJ, {k}"] = int((w & otj[k, side]).sum())
''')
rep('c55','''for term, m_ in''','''otj = {(k, side): np.isin(maps[k]["lab"].ravel(), judge(maps[k]).set_index("region").cluster[name]) for k in READINGS for side, name in (("L", "L OTJ / fusiform"), ("R", "R OTJ"))}
for term, m_ in''')
rep('c55','''of those, in "social" {side} OTJ''','''of those, in "social" OTJ''')
rep('c55','''of those, in {side} OTJ, {k}''','''of those, in OTJ, {k}''')
rep('c55','''    for k in READINGS: print(f"  {side} OTJ, study, {READINGS[k]}:", extent(np.isin(maps[k]["lab"].ravel(), judge(maps[k]).set_index("region").cluster[name])))''','''    for k in READINGS: print(f"  {side} OTJ, study, {READINGS[k]}:", extent(otj[k, side]))''')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
t='entries/tso-2018/tso.py'; s=open(t).read()
a='''def fetch(url, tries=5):
    for i in range(tries):
        try:
            r = requests.get(url, timeout=180)
'''
assert a in s
s=s.replace(a,'''def fetch(url, tries=5, span=None):
    """A file's bytes, or only those from span[0] up to span[1]."""
    head = {"Range": f"bytes={span[0]}-{span[1] - 1}"} if span else None
    for i in range(tries):
        try:
            r = requests.get(url, headers=head, timeout=180)
''')
open(t,'w').write(s)
E
cp entries/tso-2018/reproduce_tso_2018.ipynb $TMPDIR/before.ipynb
tail -c 1 entries/tso-2018/reproduce_tso_2018.ipynb | xxd; python3 $TMPDIR/edit.py && git diff --stat
cat > $TMPDIR/q.py <<'E'
# run only the cheap changed cells
import json,sys,time; sys.path.insert(0,'entries/tso-2018')
import matplotlib; matplotlib.use('Agg')
nb=json.load(open('entries/tso-2018/reproduce_tso_2018.ipynb')); g={}
for c in nb['cells']:
    if c['id'] in ('c01','c57','c58','c14'):
        if c['id']=='c57': exec('listing={t:tso.snapshot(t) for t in ("00001","00002","00003")}; hashes={t:[None,"x"] for t in listing}',g)
        t=time.time(); exec(''.join(c['source']),g); print('--',c['id'],round(time.time()-t,1))
    elif c['cell_type']=='code': compile(''.join(c['source']),c['id'],'exec')
E
time executed/tso-2018/.venv/bin/python $TMPDIR/q.py
```

```
00000000: 0a                                       .
 entries/tso-2018/reproduce_tso_2018.ipynb | 124 ++++++++++++++++++++++++------
 entries/tso-2018/tso.py                   |   6 +-
 2 files changed, 104 insertions(+), 26 deletions(-)
ds001339 snapshot 00003 (10.18112/openneuro.ds001339.v00003): 172 files
-- c01 1.5
Functional files by header:
snapshot           qform_xyz  qform_code  sform_code         sform  files
   00001 [3.125, 3.125, 3.0]           1           1      all zero     67
   00001 [3.125, 3.125, 3.0]           1           1 same as qform      1
   00002 [3.125, 3.125, 3.0]           1           1      all zero     67
   00002 [3.125, 3.125, 3.0]           1           1 same as qform      1
   00003 [3.125, 3.125, 3.0]           1           1 same as qform     68
Files of 00001 whose sform is not all zero: ['sub-14_task-iaps_run-01_bold.nii']
Functional files with the same size and the same 64 KB in the middle in all three: 68 of 68
Files of sub-04 and sub-14 with the same voxels in all three (whole image): 1 of 1
T1 files with the same checksum in all three: 28 of 28
-- c57 11.3
00001: 69 events files with the columns ('onset', 'duration', 'run', 'trial')
00002: 69 events files with the columns ('onset', 'duration', 'run', 'trial')
[... 23 more lines not kept]
```

**Agent**

The cheap cells work. I'll confirm the `tso.py` change is only my own edit, then finish the README and `entry.yaml` so the one full run covers everything.

**Agent calls Bash**

```bash
git diff entries/tso-2018/tso.py; python3 - <<'E'
p='entries/tso-2018/README.md'; s=open(p).read()
def r(a,b):
    global s; assert s.count(a)==1,a; s=s.replace(a,b)
r("It takes about nine minutes","It takes about eight minutes")
r("""are the right ones is an inference.
""","""are the right ones is an inference. In snapshots 00001 and 00002 the events files do not give the condition of a block, and
the sform of nearly all functional files is all zero. Snapshot 00003 repairs both.
""")
r("the orientation of the functional images in every participant,","the orientation of the functional images in every participant, the headers of the functional images in all three snapshots,")
open(p,'w').write(s)
p='entries/tso-2018/entry.yaml'; s=open(p).read(); r("runtime_minutes: 9","runtime_minutes: 8"); open(p,'w').write(s)
E
sed -n 25,40p entries/tso-2018/README.md; python tools/entry.py check entries/tso-2018 2>&1 | tail -8; date -u
```

```
diff --git a/entries/tso-2018/tso.py b/entries/tso-2018/tso.py
index 9668b00d..1391129a 100644
--- a/entries/tso-2018/tso.py
+++ b/entries/tso-2018/tso.py
@@ -30,10 +30,12 @@ TEMPLATE = f"{RAW}/neurosynth/{NS_CODE}/neurosynth/resources/MNI152_T1_2mm_brain
 
 
 # ---- files -----------------------------------------------------------------------------------------------------
-def fetch(url, tries=5):
+def fetch(url, tries=5, span=None):
+    """A file's bytes, or only those from span[0] up to span[1]."""
+    head = {"Range": f"bytes={span[0]}-{span[1] - 1}"} if span else None
     for i in range(tries):
         try:
-            r = requests.get(url, timeout=180)
+            r = requests.get(url, headers=head, timeout=180)
             r.raise_for_status()
             return r.content
         except requests.RequestException:
Anyone using this dataset should know that the images of sub-04 are copies of sub-14's, and that left
[... 17 more lines not kept]
```

**Agent**

Now the one full run (about 8 minutes, unavoidable), with the record edits alongside it.

**Agent calls Bash**

```bash
date -u; python tools/entry.py all entries/tso-2018 2>&1 | tail -15; date -u
```

**Agent calls Bash**

```bash
cat > $TMPDIR/rec.py <<'E'
import yaml
p='attempts/tso-2018-01.yaml'; raw=open(p).read(); d=yaml.safe_load(raw)
dump=lambda x: yaml.safe_dump(x,sort_keys=False,allow_unicode=True,width=120)
print('roundtrip identical:',dump(d)==raw)
O={o['claim']:o for o in d['outcomes']}; F=d['findings']
def r(o,k,a,b): assert o[k].count(a)==1,(a,o[k].count(a)); o[k]=o[k].replace(a,b)
r(O['fig1b-appraisal-time'],'notes','about 5 s for every image, not the time to the press.','not the time to the press. Its median is about 5 s for the first three images of a block and 4.4 s for the fourth.')
r(O['table2-social-regions'],'notes','5 regions are found in 3 cases and 4 in 10.','5 regions are found in 3 cases and 4 in 10. The right fusiform is among them in 2 cases; in the third the fifth region is R superior parietal.')
r(O['table2-social-regions'],'notes','R amygdala z 2.77 and L amygdala z 2.23 within 6 mm;','so these two fall short in cluster size and not in peak height (paper z 3.85 and 4.04, 66 and 84 voxels). R amygdala has z 2.77 and L amygdala z 2.23 within 6 mm;')
r(O['table2-cluster-values'],'notes',"The three largest clusters are the paper's three.","The three largest clusters are the paper's three, in the paper's order.")
r(O['fig3-bf-nine-of-eleven'],'notes','again 7 of 9 above 3 and 8 above 1.','again 7 of 9 above 3 and 8 above 1. That threshold adds back voxels of low functional signal and does not recover the signal, so signal loss is not ruled out. The shortfall cannot be assigned to signal loss, misalignment of the functional images to the T1, the missing participant or a real difference.')
r(O['fig3-no-credible-effect-ifg-ltp'],'notes','with all of them (mask threshold 0.2) it has 1.80.','with all of them, those of low signal included (mask threshold 0.2), it has 1.80.')
r(F[1],'statement','In 00001 and 00002 this was seen in the header of one run, whose qform is the same.',"In 00001 and 00002 the qform of all 68 functional files is the same as in 00003, so software that uses the qform reads the same orientation there. The sform differs. It has code 1 in all three, but in 00001 and 00002 it is all zero in 67 of 68 files, and software that uses it first has no usable orientation. The fit was tested in 00003 only. The headers are shown in the cells finding-func-left-right and finding-sform-empty, and the comparison with the peaks of Table 2 in the cell claim:table2-social-regions.")
F[4]['statement']='The high resolution T1 images of all 14 subjects are skull-stripped (77 to 82% of voxels are exactly 0) and have 116 to 124 slices of 1.0 mm, where the paper reports 100 slices of 1.5 mm. The dataset does not say that they were processed or how.'
nbk='reproduce_tso_2018.ipynb'
F.append(dict(kind='metadata_error',about='data',severity='minor',notebook=nbk,output='finding-sform-empty',versions=['00001','00002'],fixed_in='00003',
 statement='In snapshots 00001 and 00002 the sform of 67 of the 68 functional files is all zero although its code is 1 (valid). Software that uses the sform first has no usable orientation. In 00003 the sform is a copy of the qform, which has left and right reversed (second finding).'))
F.append(dict(kind='metadata_insufficient',about='data',severity='major',notebook=nbk,output='finding-events-no-condition',versions=['00001','00002'],fixed_in='00003',
 statement='In snapshots 00001 and 00002 the events files have the columns onset, duration, run and trial only. They give neither the picture nor the condition, so social and non-social blocks cannot be told apart from the files. The paper cites version 00001. In 00003 an image column gives both.'))
v=d['verifications'][0]
r(v,'reviewed','The Bayes factors agreed closely. FLIRT placed the brain near the affine fits here on average, less so in one participant (sub-07). No outcome or number in this record rests on them.','The outputs show neither check, and no outcome or number in this record rests on them.')
r(v,'reviewed','are those of the notebook handed over in this round.','are those of the notebook handed over in round 1.')
R=[]
def c(claim,reason,response='No change.'): R.append(dict(claim=claim,agrees=True,outcome=O[claim]['outcome'],reason=reason,response=response))
c('fig1a-ratings-matched','No ratings files (cells 3, 11).')
c('fig1b-appraisal-time','No press times (cell 11). Section 2 adds that "about 5 s for every image" does not hold, since cell 11 gives a median of 4.43 s for the fourth image of a block.','No change of outcome. The notes and the notebook now give the median by position in the block.')
c('neurosynth-eleven-clusters','1,000 studies, 135 clusters, 11 large, 11 regions (cell 23).')
c('table1-neurosynth-values',"Assumption, downsampling and reclustering, stated and reasonable. The reading is not in M4 and was found by matching Table 1; the record says both. Under M4's own nearest-neighbour reading the grade would be partial (8 of 11). All 11 sizes match exactly, and no other of the nine combinations matches more than 2 (cell 26).")
c('table2-social-regions',"Assumption, SPM8 style normalization, stated and reasonable. 10 of 10 Table 2 peaks lie on SPM's grid, 0 on FSL's (cell 26). 5 of 9 regions against 4 of 9 (cell 29). Section 2 adds that two of the three regions said to have weaker effects near their peaks do not (R superior parietal z 4.19, L superior/middle frontal 4.10; what falls short is cluster size), and that the right fusiform is found in only 2 of the 13 leave-one-out maps. What remains is that the claim is on its grade boundary, which is disclosed and cannot be settled from the paper.",'No change of outcome. The conclusion now says that these two regions fall short in cluster size and that only the amygdalae are weaker at the peak. The conclusion and notes say which region is the fifth in each leave-one-out case.')
c('table2-cluster-values','2 and 4 of 17 values; 9 are needed for partial (cell 33). Section 2 adds that "their order is partly the same" is understated, because in reading (a) the three largest clusters are in the paper\'s order.','No change of outcome. The conclusion and notes now say that the three largest clusters are in the paper\'s order.')
c('fig2-map-overlap','Assumption, significant clusters, SPM8 style, stated and reasonable from the legend. 6, 4 or 9 of 9 by reading (cell 36). It depends on the threshold and the normalization, which is disclosed.')
c('fig3-social-higher-all-rois','11 of 11 in all 16 combinations (cell 41).')
c('fig3-bf-nine-of-eleven','7 above 3, and 8 or 9 above 1, in all 16 (cell 44). Section 2 adds that "Missing voxels are not the explanation, though" is not supported. The threshold of 0.2 adds back the voxels that have lost functional signal, so it cannot rule out signal loss, and R amygdala falls from 1.58 to 0.39, so its value does depend on those voxels. The shortfalls cannot be assigned to signal loss, functional-to-T1 misalignment, the missing participant or a real difference.','No change of outcome. The sentence is withdrawn. The conclusion, summary and notes now say that the voxels are included but their signal is not recovered, and that the shortfall cannot be assigned to any of the four causes.')
c('fig3-no-credible-effect-ifg-ltp','Assumption, normalization and masks, stated and reasonable. R IFG is at or below 1 in 16 of 16, L temporal pole in 2 of 16 (cell 47).','No change of outcome. The conclusion and notes now say that the value with all voxels of the left temporal pole includes those of low signal.')
c('fig3-bayes-factor-values','At most 2 values within 10% and 7 in band over the 16 combinations (cell 50). Section 2 adds that "The order of the regions is much the same" rests on a correlation of log values, not of ranks. From the printed values it gets a rank correlation of 0.79 in the adopted reading, or 0.72 without L OTJ, and "broadly similar" would fit.','@RANK@')
c('discussion-tpj-absent','The paper defines no TPJ. The added counts (cell 53) are descriptive. Section 2 adds that cell 53 counts voxels in any significant cluster, so it does not show that they belong to the occipito-temporal clusters, though the printed extents make this likely.','@TPJ@')
d['verifications'].append(dict(date='2026-12-30',kind='agent',by=v['by'],
 reviewed='''Round 2, the full executed notebook with the conclusions and summary, the README, this record and the claims file. The verifier agreed with all 12 outcomes, found every assumption stated and reasonable, and found no misreading of the paper's text in the claims file. It could not check the values taken from the figure images, because the figures are not in paper/. It listed 11 sentences the outputs do not support, none of which changes a grade. Those on single claims are answered under each. On the others, the T1 finding now rests on all 14 subjects and no longer says that the images were resampled (3), the claims about the outside FLIRT and BayesFactor checks are withdrawn from this record and marked in the notebook as not shown (5), the README gives the run time as about eight minutes (6), and the comparison of files across snapshots is now printed, for all T1 files by checksum, for sub-04 and sub-14 by voxels, and for the other functional files by size and a 64 KB sample (11). Two findings about snapshots 00001 and 00002, both fixed in 00003, were added in this revision and were not reviewed (12 and 13). Agreement with SPM and the alignment of the functional images to the T1, beyond the figure and the mutual information values, remain unshown. The cell numbers in the reasons are those of the notebook handed over in round 2.''',
 results=R,
 findings=[dict(finding=1,agrees=True,reason="Shown in cell 7. Both T1 images and runs 1 to 3 have identical voxels, in 00001, 00002 and 00003, and the five file pairs share checksums in 00003. Picture order differs in all three runs. No other image files in 00003 share a checksum, which supports 13 distinct participants. Critical is right, since one person is deposited as two, nothing in the files says so, and an analysis of 14 counts one brain twice.",response='No change.'),
  dict(finding=2,agrees=True,reason="The main part is shown (cell 19). The mirrored image fits better in 13 of 13 and T1 asymmetry correlations are positive in 13 of 13. The header signs and origin are in cell 9, for sub-01 only, and the Table 2 comparison in cell 29, and the finding should name both. It is shown for all participants only in 00003. The finding omits that in 00001 and 00002 the sform has code 1 and a zero diagonal, so software that uses the sform would not read the same orientation there. Critical is right for 00003, because the two headers contradict each other, no file says so, and following them exchanges the hemispheres. That the functional header is the wrong one is an inference, and the finding says so. For 00001 and 00002 the rating is less well supported.",
   response='Rating kept. The finding now names the other cells and describes the sform. The notebook now reads the header of all 68 functional files in the three snapshots. The qform is the same in all, so the reversal is there for software that uses it, and the all-zero sform of 00001 and 00002 is a finding of its own (12).')]))
open(p,'w').write(dump(d))
E
python3 $TMPDIR/rec.py; ls schemas* tools | head -40; grep -rn "findings" --include=*.json schema* | head -5
```

```
Thu Dec 31 00:07:06 UTC 2026
Installed kernelspec registry-tso-2018 in executed/tso-2018/.venv/share/jupyter/kernels/registry-tso-2018
0 error(s)
pass  reproduce_tso_2018.ipynb  (508 s)
Thu Dec 31 00:15:53 UTC 2026
```

Result: not kept, because it reads the paper's text.

**Agent**

The run passed with 0 errors. I'll check the new outputs, that every earlier number is unchanged, and the record's formatting.

**Agent calls Bash**

```bash
python3 - <<'E'
import json
n=json.load(open('executed/tso-2018/reproduce_tso_2018.ipynb'))
def out(c): return ''.join(''.join(o.get('text') or o.get('data',{}).get('text/plain','')) for o in c.get('outputs',[]))
by={c['id']:(i,c) for i,c in enumerate(n['cells'])}
for k in ('c07','c57','c58','c46','c55','c49'): print('#####',k,by[k][0]); print(out(by[k][1])[:3800])
import re
allt=out(by['c27'][1])
for s in ('Regions found: 5 of 9','Regions found: 4 of 9',"'R superior parietal': 1, 'R fusiform': 2",'7 of the 33','706 0.0000','49 0.0078',"3.78; at","of the 13"): print(s, s in allt)
print(out(by['c37'][1])[-1000:]); print(out(by['c40'][1])[-1500:]); print(out(by['c43'][1])[-420:])
E
```

```
##### c07 7
snapshot 00001: {'anat/*_T1w.nii': 'identical voxels', 'anat/*_acq-highres_T1w.nii': 'identical voxels', 'func/*_task-iaps_run-01_bold.nii': 'identical voxels', 'func/*_task-iaps_run-02_bold.nii': 'identical voxels', 'func/*_task-iaps_run-03_bold.nii': 'identical voxels', 'func/*_task-iaps_run-04_bold.nii': 'absent for sub-04', 'func/*_task-iaps_run-05_bold.nii': 'absent for sub-04'}
snapshot 00002: {'anat/*_T1w.nii': 'identical voxels', 'anat/*_acq-highres_T1w.nii': 'identical voxels', 'func/*_task-iaps_run-01_bold.nii': 'identical voxels', 'func/*_task-iaps_run-02_bold.nii': 'identical voxels', 'func/*_task-iaps_run-03_bold.nii': 'identical voxels', 'func/*_task-iaps_run-04_bold.nii': 'absent for sub-04', 'func/*_task-iaps_run-05_bold.nii': 'absent for sub-04'}
snapshot 00003: {'anat/*_T1w.nii': 'identical voxels', 'anat/*_acq-highres_T1w.nii': 'identical voxels', 'func/*_task-iaps_run-01_bold.nii': 'identical voxels', 'func/*_task-iaps_run-02_bold.nii': 'identical voxels', 'func/*_task-iaps_run-03_bold.nii': 'identical voxels', 'func/*_task-iaps_run-04_bold.nii': 'absent for sub-04', 'func/*_task-iaps_run-05_bold.nii': 'absent for sub-04'}
Files with the same checksum in 00003: [['sub-14_acq-highres_T1w.nii', 'sub-04_acq-highres_T1w.nii'], ['sub-14_task-iaps_run-02_bold.nii', 'sub-04_task-iaps_run-02_bold.nii'], ['sub-14_task-iaps_run-01_bold.nii', 'sub-04_task-iaps_run-01_bold.nii'], ['sub-14_task-iaps_run-03_bold.nii', 'sub-04_task-iaps_run-03_bold.nii'], ['sub-14_T1w.nii', 'sub-04_T1w.nii']]
sub-04 run 5 events file: 'onset\tduration\tRun\tTrial\timage\n' ; sub-04 events files with images: [1, 2, 3, 4]
run 1, events of sub-04 against sub-14: same block order True, same picture order False, onsets differ by at most 0.55 s
run 2, events of sub-04 against sub-14: same block order True, same picture order False, onsets differ by at most 0.03 s
run 3, events of sub-04 against sub-14: same block order True, same picture order False, onsets differ by at m
[... 110 more lines not kept]
```

**Agent calls Bash**

```bash
git diff --stat; git diff attempts/tso-2018-01.yaml | head -60
```

```
attempts/tso-2018-01.yaml                 | 578 +++++++++++++++++++-----------
 entries/tso-2018/README.md                |   7 +-
 entries/tso-2018/entry.yaml               |   2 +-
 entries/tso-2018/reproduce_tso_2018.ipynb | 124 +++++--
 entries/tso-2018/tso.py                   |   6 +-
 5 files changed, 468 insertions(+), 249 deletions(-)
diff --git a/attempts/tso-2018-01.yaml b/attempts/tso-2018-01.yaml
index fce7d856..29a1001b 100644
--- a/attempts/tso-2018-01.yaml
+++ b/attempts/tso-2018-01.yaml
@@ -21,11 +21,11 @@ provenance:
     platform: GitHub Actions
     url: https://github.com/encorescience/encore-registry/actions/runs/52840438303
 inputs:
-- what: The NeuroSynth database (study terms, foci), release 0.6 of July 2015, from which the map of the term "social"
-    is computed; releases 0.5 and 0.7 for comparison
+- what: The NeuroSynth database (study terms, foci), release 0.6 of July 2015, from which the map of the term "social" is
+    computed; releases 0.5 and 0.7 for comparison
   source: https://github.com/neurosynth/neurosynth-data at commit 209c33cd009d0b069398a802198b41b9c488b9b7
-- what: The method of the NeuroSynth meta-analysis code (analysis/meta.py) and its MNI152 2 mm brain template, also used
[... 46 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
import json,yaml,re,subprocess
n=json.load(open('executed/tso-2018/reproduce_tso_2018.ipynb'))
c=[c for c in n['cells'] if c['id']=='c46'][0]; t=''.join(''.join(o.get('text',[])) for o in c['outputs']); print('\n'.join(l for l in t.split('\n') if 'separate' in l or 'joint' in l))
p='entries/tso-2018/reproduce_tso_2018.ipynb'
nb=json.load(open(p)); by={c['id']:c for c in nb['cells']}
def rep(i,a,b):
    s=''.join(by[i]['source']); assert s.count(a)==1,(i,a); by[i]['source']=s.replace(a,b).splitlines(True)
rows=[l.split() for l in t.split('\n') if re.search(r'(joint|separate)\s+\d',l)]; assert len(rows)==16
rk=[float(r[-2]) for r in rows]; rw=[float(r[-1]) for r in rows]; R=(min(rk),max(rk),min(rw),max(rw)); print(R)
rep('c47','''The order of the regions is much the same:
the correlation of the log Bayes factors with the paper's is 0.91 to 0.97 over the combinations, and the left
occipito-temporal junction has by far the largest value in each.''',f'''The order of the regions is
broadly similar: the rank correlation with the paper's values is 0.79 in the adopted reading ({R[0]:.2f} to {R[1]:.2f} over the 16 combinations), and 0.72
({R[2]:.2f} to {R[3]:.2f}) without the left occipito-temporal junction, which has by far the largest value in each. The correlation of the log
Bayes factors is 0.91 to 0.97.''')
rep('c56','''They belong to
the clusters the paper calls occipito-temporal junction.''','''All of them
lie in the clusters that match those the paper calls occipito-temporal junction (the columns "of those").''')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
p='entries/tso-2018/README.md'; s=open(p).read()
s=s.replace('''the orientation of the functional images in every participant, the headers of the functional images in all three snapshots, the fit of every normalized T1 to the template,
the coverage''','''the orientation of the functional images in every participant, the headers of the functional images in all
three snapshots, the fit of every normalized T1 to the template, the coverage'''); open(p,'w').write(s)
p='attempts/tso-2018-01.yaml'; d=yaml.safe_load(open(p))
O={o['claim']:o for o in d['outcomes']}
def r(k,a,b): assert O[k]['notes'].count(a)==1,a; O[k]['notes']=O[k]['notes'].replace(a,b)
r('fig3-bayes-factor-values',"The log values correlate with the paper's at 0.91 to 0.97.",f"The rank correlation with the paper's values is 0.79 in the adopted reading ({R[0]:.2f} to {R[1]:.2f} over the combinations), or 0.72 without L OTJ, and the log values correlate at 0.91 to 0.97.")
r('discussion-tpj-absent',"in the study's clusters.","in the study's clusters, all of them in the occipito-temporal clusters.")
for x in d['verifications'][1]['results']:
    if x['response']=='@RANK@': x['response']='No change of outcome. The notebook now prints the rank correlation, with and without L OTJ, and the conclusion says "broadly similar".'
    if x['response']=='@TPJ@': x['response']='No change of outcome. The cell now also counts the voxels that lie in the occipito-temporal clusters. All of them do, in both maps, and the conclusion cites this.'
old=subprocess.run(['git','show','HEAD:'+p],capture_output=True,text=True).stdout
w=[w for w in range(80,140) if yaml.safe_dump(yaml.safe_load(old),sort_keys=False,allow_unicode=True,width=w)==old]; print('width',w)
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=w[0] if w else 115))
E
python3 $TMPDIR/e2.py; git diff --stat; grep -n "@RANK\|@TPJ\|—\|–\|\brather\b" attempts/tso-2018-01.yaml entries/tso-2018/README.md entries/tso-2018/tso.py; grep -nP "—|–|\brather\b" entries/tso-2018/reproduce_tso_2018.ipynb; python tools/entry.py check entries/tso-2018 | tail -5
```

```
affine        linear                          joint              1                    6                       0.936             0.864                0.818
                                              separate           0                    6                       0.945             0.864                0.818
              nearest, ties down              joint              1                    5                       0.959             0.900                0.867
                                              separate           1                    5                       0.967             0.864                0.818
              nearest, ties down, reclustered joint              1                    5                       0.955             0.900                0.867
                                              separate           1                    5                       0.966             0.864                0.818
              nearest, ties up                joint              1                    6                       0.971             0.909                0.879
                                              separate           1                    6                       0.967             0.873                0.830
spm           linear                          joint              1                    5                       0.913             0.864                0.818
                                              separate           1                    5                       0.949             0.882                0.842
              nearest, ties down              joint              0                    5                       0.929             0.800                0.733
                                              separate           0                    5                       0.954             0.791                0.721
              nearest, ties down, reclustered joint              0                    5                       0.925             0.791       
[... 12 more lines not kept]
```

**Agent**

A last read of the changed text before the final run, since any later edit would force another.

**Agent calls Bash**

```bash
git diff -U1 entries/tso-2018/reproduce_tso_2018.ipynb | grep '^[+]' | cut -c1-420; git diff -U0 attempts | grep '^[+]' | sed -n '1,70p'
```

```
+++ b/entries/tso-2018/reproduce_tso_2018.ipynb
+    "same as far as they were compared (printed below): every T1 file has the same checksum in all three snapshots, the\n",
+    "runs of sub-04 and sub-14 have the same voxels in all three, and every other functional file has the same size and the\n",
+    "same 64 KB in its middle. The headers of the functional files differ.\n",
+    "hashes = {}\n",
+    "        h = hashes[tag] = list(pool.map(voxels, pairs))\n",
+    "relative to the T1 either. The next cell reads the headers of all runs in the three snapshots."
+   ]
+  },
+  {
+   "cell_type": "code",
+   "id": "c57",
+   "metadata": {
+    "tags": [
+     "finding-sform-empty",
+     "sanity"
+    ]
+   },
+   "source": [
+    "# Headers of every functional file in the three snapshots, and whether the images are the same files or voxels\n",
[... 157 more lines not kept]
```

**Agent**

The text reads correctly, so this is the final full run. The notebook changed, so the stored copy can't be reused.

**Agent calls Bash**

```bash
python tools/entry.py all entries/tso-2018 2>&1 | tail -5; date -u
```

**Agent calls Bash**

```bash
ls tools | grep -i valid; python - <<'E'
import yaml,json
d=yaml.safe_load(open('attempts/tso-2018-01.yaml'))
try:
    import jsonschema; jsonschema.validate(d,json.load(open('schemas/attempt.schema.json'))); print('schema ok')
except ImportError: print('no jsonschema')
v=d['verifications'][1]; O={o['claim']:o['outcome'] for o in d['outcomes']}
print(len(v['results']),all(O[r['claim']]==r['outcome'] for r in v['results']),len(d['findings']))
E
git status --short | grep -v '^??'
```

```
Installed kernelspec registry-tso-2018 in executed/tso-2018/.venv/share/jupyter/kernels/registry-tso-2018
0 error(s)
pass  reproduce_tso_2018.ipynb  (498 s)
Thu Dec 31 00:25:19 UTC 2026
```

```
schema ok
12 True 13
 M attempts/tso-2018-01.yaml
 M entries/tso-2018/README.md
 M entries/tso-2018/entry.yaml
 M entries/tso-2018/reproduce_tso_2018.ipynb
 M entries/tso-2018/tso.py
```

**Agent calls Bash**

```bash
python3 - <<'E'
import json,re
n=json.load(open('executed/tso-2018/reproduce_tso_2018.ipynb')); m=json.load(open('entries/tso-2018/reproduce_tso_2018.ipynb'))
print('same source:',all(a['source']==b['source'] for a,b in zip(n['cells'],m['cells'])))
t={c['id']:''.join(''.join(o.get('text') or o.get('data',{}).get('text/plain','')) for o in c.get('outputs',[])) for c in n['cells']}
for k,s in [('c21','135             11'),('c24','sizes equal to the paper\'s 11'),('c27','Regions found: 5 of 9'),('c27',"'R fusiform': 2"),('c31','13 participants: 2 of 17'),('c31','13 participants: 4 of 17'),('c37','8653.418'),('c43',"'L TempP': 2, 'R IFG': 16"),('c46','0.791'),('c57','12 of 12'),('c57','68 of 68'),('c58','69 events'),('c14','sub-14')]: print(k,s,s in t[k])
print(t['c49'])
E
python tools/entry.py check entries/tso-2018 | tail -2
```

```
same source: True
c21 135             11 True
c24 sizes equal to the paper's 11 True
c27 Regions found: 5 of 9 True
c27 'R fusiform': 2 True
c31 13 participants: 2 of 17 True
c31 13 participants: 4 of 17 True
c37 8653.418 True
c43 'L TempP': 2, 'R IFG': 16 True
c46 0.791 True
c57 12 of 12 True
c57 68 of 68 True
c58 69 events True
c14 sub-14 True
Whole notebook: 8.2 min

0 error(s)
```

**Agent**

Round 2 is answered and no outcome changed: the verifier agreed with all 12, and I propose no changes, so no third round is needed. The entry re-ran with 0 errors in about 8 minutes, and the numbers I rechecked match the earlier run. The round is recorded in `attempts/tso-2018-01.yaml`; nothing is committed.

**Corrected**
- **Signal loss:** the claim that missing voxels don't explain the two weak Bayes factors (right amygdala, right temporal pole) is withdrawn. The text now says the cause can't be settled between signal loss, misalignment, the missing participant or a real difference.
- **Table 2 regions:** right superior parietal and left superior/middle frontal fall short in cluster size, not peak height. The text also says the right fusiform is found in only 2 of the 13 leave-one-out maps.
- **Outside checks:** the results of the FLIRT and BayesFactor checks are removed from the record. The notebook still mentions FLIRT, marked as not shown.
- **Smaller wording:** image durations, cluster order, run time, "resampled" T1 images and the round-1 cell numbers are fixed.

**Added to the notebook**
- **T1 images:** the skull-stripping and slice check now covers all 14 subjects.
- **Bayes factor order:** the rank correlation with the paper is 0.79, or 0.72 without the left occipito-temporal junction.
- **TPJ:** every significant voxel counted near its usual location lies in the occipito-temporal clusters.
- **Snapshots:** the functional headers, events columns and image files are compared across all three.

**Findings**
- Both `critical` ratings stay, as the verifier agreed. Finding 2 (left and right reversed) now names its other cells and describes how the headers differ between snapshots.
- I added two findings about snapshots 00001 and 00002, both fixed in 00003. **The verifier has not reviewed these:**
  - **Finding 12 (minor):** the sform, one of the two orientation fields in the header, is all zero in 67 of 68 functional files.
  - **Finding 13 (major):** the events files give no picture or condition.

**Not done**
- SPM was not run, so agreement with it is untested.
- The alignment of functional to T1 images is still shown only by a figure and the mutual information values.
- For most functional files, the comparison across snapshots uses file size and a 64 KB sample, not every voxel.
- I added no question for a reader, because the verifier found no misreading. Values the claims file takes from the figure images are still unchecked, since the figures are not in `paper/`.

## End of run

36 turns, 22 minutes, $2.28 at API prices, result: success.
