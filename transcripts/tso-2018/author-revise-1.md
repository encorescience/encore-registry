# tso-2018 · author-revise-1 · run 52855419605

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/tso-2018/verifier-1-report.md; ls -R entries/tso-2018 transcripts/tso-2018 paper questions | head -80; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6decf51-7017-42eb-b851-3ee33e82210d/tool-results/bq95rvrc4.txt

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
Wed Dec 30 22:58:50 UTC 2026
## A. Outcomes

Under rule M0 of the claims file, the outcome is the one all readings give. Where they differ, I adopt the best supported reading and mark the outcome as resting on an assumption. All imaging outcomes use 13 participants, not 14.

| Claim | Outcome | Reason |
|---|---|---|
| fig1a-ratings-matched | blocked (data_missing) | My query of snapshot 00003 (172 files) shows only T1, bold and events files plus top-level metadata, with no ratings. No part can be tested. |
| fig1b-appraisal-time | blocked (data_missing) | Events columns are onset, duration, Run, Trial and image (cell 11; I also read two events files). `duration` is on-screen time (about 5 s), not time to a button press. No part can be tested. |
| neurosynth-eleven-clusters | reproduced | Release 0.6 has exactly 1,000 studies with the term. With 26 neighbours there are 135 clusters, 11 of at least 100 voxels, and all 11 regions are present (cell 21). |
| table1-neurosynth-values | reproduced (assumption: downsampling and reclustering) | "Nearest, ties down, reclustered" matches all 11 sizes exactly, with peaks within 0.015 and z-weighted centres equal to one decimal (cell 23). The other forms pass 8, 5 and 0 of 11. M4 prefers the form closest to Table 1. |
| table2-social-regions | partially_reproduced (assumption: SPM-style normalization) | SPM style finds 5 of 9 regions (partial); FLIRT style finds 4 of 9 (not reproduced) (cell 25). I adopt SPM style: SPM8 is named, and all 10 Table 2 peaks lie on SPM's default grid against 0 on FSL's (cell 23). The result sits on the 5-region boundary. |
| table2-cluster-values | not_reproduced | 2 of 17 values (SPM) and 4 of 17 (FLIRT) are within 10%, and partial needs 9 (cell 28). The three largest clusters are still L OTJ, PCC and R OTJ. |
| fig2-map-overlap | partially_reproduced (assumption: significant clusters, SPM style) | Significant clusters overlap in 6 of 9 regions (SPM) or 4 of 9 (FLIRT); both amygdalae and R tempora
[... 125 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 40,
 "limit": 400
}
```

```
40	on DANDI and `<archive>-<id>` otherwise ([archives.md](archives.md)). The
41	pipeline is described in [pipeline.md](pipeline.md).
42	
43	## Reader
44	
45	### 1. Get the paper
46	
47	The workflow puts the paper's full text, and its PDF where there is one, under
48	`paper/`: the main text, the Methods, and the supplement. Read the text; open
49	the PDF only to read a figure or a table the text garbles. If the full text is
50	not there, or lacks the Methods or a supplement the results rest on, stop:
51	write no claims, and end with a report that names what is missing, so that it
52	can be supplied. Never write claims from the abstract. Do not copy figures.
53	Do not look at the dataset's data: its title and description on the archive
54	are enough to know which paper and which experiments it is meant to hold. A
55	data descriptor under `paper/` (`<id>.data-description.txt`, the dataset's own
56	documentation) is a longer description, to be read for that alone; it is not
57	the paper, and no claim comes from it.
58	
59	### 2. Read the paper's code
[... 380 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "docs/protocol.md",
 "offset": 440,
 "limit": 380
}
```

```
440	  2026-11-06 an author run was killed nine times this way, each time on its
441	  full run, by a helper that read four sequencing libraries at once into
442	  lists of lines. The runner now ends the largest Python process when
443	  almost no memory is free: a command that stops with `Terminated` or
444	  `Killed` was using too much, so read less at once before running it again.
445	- **Develop on a subset.** Build and debug each analysis on one or two
446	  sessions, or a few units, and run it on the whole dataset once, when it
447	  works; do not re-run whole notebooks to test a change. Time the subset and
448	  measure its peak memory (`resource.getrusage(resource.RUSAGE_SELF).ru_maxrss`,
449	  in kilobytes on Linux), and estimate the whole. If the estimate is over the
450	  notebook limit, over the time left (see "Time" above), or over 12 GB of
451	  memory, record the claim as blocked, `too_large`, with the estimate, and do
452	  not run it. To survey the dataset, read each file's
453	  metadata and array shapes, not its data.
454	
455	The notebook has these parts, in this order:
456	
457	1. **Header.** The paper, the dataset and version, the text the claims file
458	   was written from, and a table of the claims saying which are tested and which blocked.
459	2. **Data check.** A cell tagged `sanity` that prints what was loaded: counts
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/tso-2018/entry.yaml entries/tso-2018/README.md; find . -path ./.git -prune -o -name '*tso-2018*' -print; nproc; free -g; df -h . | tail -1; cat questions/tso-2018.yaml
```

```
Exit code 1
schema_version: 1
name: tso-2018
type: reproduction
title: Social and non-social pictures in the social brain (Tso et al. 2018)
description: Tests the findings of Tso, Rutherford, Fang, Angstadt and Taylor (2018) on OpenNeuro
  ds001339, fMRI of people judging social and non-social pictures. It rebuilds the NeuroSynth map of the
  term "social" from the database release the paper used, maps the social minus non-social contrast from
  the raw functional images, and compares the two by overlap and by Bayes factors in 11 regions. The
  picture ratings and appraisal times are not in the dataset.
license: Apache-2.0
python: "3.13"
notebooks:
- path: reproduce_tso_2018.ipynb
  title: Reproducing Tso et al. (2018) from OpenNeuro ds001339
  runtime_minutes: 8
helpers:
- prep.py
- tso.py
related:
[... 55 more lines not kept]
```

**Agent calls Bash**

```bash
cat entries/tso-2018/tso.py entries/tso-2018/prep.py
```

```
<persisted-output>
Output too large (34.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/b6decf51-7017-42eb-b851-3ee33e82210d/tool-results/bq1htsu4h.txt

Preview (first 2KB):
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
[... 35 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/tso-2018/tso.py"
}
```

```
1	"""Loading and analysis for Tso et al. (2018) on OpenNeuro ds001339, snapshot 00003.
2	
3	Every file is read into memory from the address OpenNeuro gives for this snapshot. Parameters come from the
4	criteria of claims/tso-2018.yaml (M1 to M6 in its opening comment), which cite the paper, unless a comment
5	here says "standard choice" (SPM's default, for a detail the paper leaves out) or "assumption".
6	Registration is in prep.py.
7	"""
8	import gzip
9	import io
10	import time
11	
12	import nibabel as nib
13	import numpy as np
14	import pandas as pd
15	import requests
16	import scipy.sparse as sp
17	from scipy import integrate, ndimage as ndi, optimize, special, stats
18	
19	import prep as P
20	
[... 403 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "entries/tso-2018/prep.py"
}
```

```
1	"""Registration and resampling for ds001339, in numpy and scipy.
2	
3	SPM8, SPM12 and FSL, which the paper used, cannot be pinned in a Python lock file, so the steps the paper
4	names are written here after the published algorithms. Sources of the choices:
5	
6	- slice timing by sinc interpolation with a Hanning window, realignment to the 10th volume, coregistration to
7	  the high resolution T1, normalization to MNI152, 6 mm smoothing: the paper, "fMRI acquisition and
8	  processing", paragraph 2 (M1 of the claims file);
9	- slice order, sequential ascending: the dataset's task-iaps_bold.json;
10	- reference slice: the middle of the TR, a standard choice (SPM12's default for the microtime onset);
11	- normalization (a), SPM8's Normalise (Ashburner & Friston 1999): a 12-parameter affine fit and discrete
12	  cosine warps with a 25 mm cutoff, 16 iterations, bending energy, regularization 1, images smoothed 8 mm,
13	  which are the defaults in toolbox/OldNorm of SPM12, whose spm_normalise.m this follows;
14	- normalization (b), an affine registration with 12 parameters, as FSL's FLIRT does by default;
15	- trilinear interpolation, the default of SPM8's Normalise (Write), applied once to the composed transform.
16	"""
17	import numpy as np
18	from scipy import ndimage as ndi
19	from scipy.optimize import minimize
20	
[... 257 more lines not kept]
```

**Agent calls Read**

```json
{
 "file_path": "attempts/tso-2018-01.yaml"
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
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
ls -laR executed/tso-2018 --ignore=.venv | head -30; python3 - <<'E'
import json
nb=json.load(open('executed/tso-2018/reproduce_tso_2018.ipynb'))
out=[]
for i,c in enumerate(nb['cells']):
    out.append(f"\n##### [{i}] {c['cell_type']} id={c.get('id')} tags={c['metadata'].get('tags')}\n"+''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain','')
        out.append('--- OUT\n'+''.join(t))
s='\n'.join(out)
import os
open(os.environ['TMPDIR']+'/nb.txt','w').write(s); print(len(s), os.environ['TMPDIR'])
E
```

```
executed/tso-2018:
total 428
drwxr-xr-x 3 runner runner   4096 Dec 30 22:29 .
drwxr-xr-x 3 runner runner   4096 Dec 30 22:58 ..
-rw-r--r-- 1 runner runner    310 Dec 30 22:29 .clean-run.json
-rw-r--r-- 1 runner runner 421868 Dec 30 22:29 reproduce_tso_2018.ipynb
-rw-r--r-- 1 runner runner    164 Dec 30 22:29 result.json
99364 /tmp/claude-1001
```

**Agent calls Bash**

```bash
head -c 52000 $TMPDIR/nb.txt | head -c 29000
```

```
##### [0] markdown id=c00 tags=None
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

Outside inputs. (1) The NeuroSynth map of "social". The website that served it is offline (it
answered 503 on 2026-12-30), so the map is computed here from the NeuroSynth database, release 0.6 of
July 2015 (GitHub `neurosynth/neurosynth-data` at commit 209c33c), with the method of the NeuroSynth
code (`neurosynth/neurosynth` at commit c1a1571). Release 0.6 is the one in which exactly 1,000
[... 409 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +29001 $TMPDIR/nb.txt | head -c 29500
```

```
ings (26 neighbours), not judged:")
for k, v in alt.items():
    s = components(v["z"], 26)[1]; print(f"  {k}: {v['n']} studies, {s.size} clusters, {(s >= 100).sum()} of at least 100 voxels")
--- OUT
NeuroSynth release 0.6: 1000 of 11406 studies have the term; p cut for FDR 0.01 = 3.78e-04, smallest z kept 3.56
 neighbours  clusters  >= 100 voxels  under 10 voxels  Table 1 regions in large clusters  clusters with negative z too
          6       308             11              274                                 11                           404
         18       158             11              129                                 11                           218
         26       135             11              108                                 11                           191
Paper: 135 clusters, 11 of at least 100 voxels, most under 10 voxels

Large clusters (26 neighbours):
region (nearest in Table 1)  voxels  peak z               centre
                      R OTJ     957    7.28  [52.5, -51.2, 12.3]
                    R TempP     743    7.77   [52.2, 3.7, -28.3]
                      R IFG     390    8.13   [50.3, 28.2, -2.9]
                     R Fusi     208    6.68 [43.6, -45.8, -21.8]
                     R Amyg     417    7.82  [21.5, -1.7, -19.4]
                      dmPFC    1667    9.63   [-1.3, 53.4, 27.4]
                      vmPFC     773    7.47   [1.7, 45.2, -15.1]
[... 331 more lines not kept]
```

**Agent calls Bash**

```bash
tail -c +58501 $TMPDIR/nb.txt | head -c 29500
```

**Agent calls Bash**

```bash
tail -c +88001 $TMPDIR/nb.txt
```

```
144.0     NaN     3.85    False False   2 voxels, z 3.04, FDR p 0.699
R superior parietal     NaN          66.0     NaN     3.85    False False  31 voxels, z 4.00, FDR p 0.268
         R fusiform     NaN          91.0     NaN     3.75    False False  22 voxels, z 3.49, FDR p 0.401
L sup / mid frontal     NaN          84.0     NaN     4.04    False False  29 voxels, z 3.54, FDR p 0.277
Three largest clusters: [(606, (-54, -67, 10)), (494, (0, -64, 28)), (333, (54, -43, 16))]

(b) FSL FLIRT style, 14 as deposited, variant: 2 of 17 values within 10%
             region  voxels  paper_voxels  peak_z  paper_z  ok_size  ok_z                     uncorrected
               mPFC   304.0         210.0    4.58     4.01    False False 304 voxels, z 4.58, FDR p 0.000
         L amygdala     NaN           NaN     NaN     4.64    False False                            none
              R OTJ   418.0         695.0    4.56     5.14    False False 418 voxels, z 4.56, FDR p 0.000
   L OTJ / fusiform   701.0        1006.0    5.37     5.06    False  True 701 voxels, z 5.37, FDR p 0.000
                PCC   548.0         704.0    4.97     4.67    False  True 548 voxels, z 4.97, FDR p 0.000
         R amygdala     NaN         144.0     NaN     3.85    False False   3 voxels, z 3.25, FDR p 0.700
R superior parietal     NaN          66.0     NaN     3.85    False False  32 voxels, z 4.18, FDR p 0.224
         R fusiform     NaN          91.0     NaN     3.75    False False  31 voxels, z 3.74, FDR p 0.224
L sup / mid frontal     NaN          84.0     NaN     4.04    False False  30 voxels, z 3.49, FDR p 0.224
Three largest clusters: [(701, (-54, -67, 10)), (548, (0, -64, 28)), (418, (48, -76, 4))]


[... 302 more lines not kept]
```

```
s down    joint   R IFG      90 108       0.059 1.068 0.538
          spm              nearest, ties down     mean   R IFG      90 108       0.059 1.104 0.552
          spm              nearest, ties down separate   R IFG      90 108       0.060 1.077 0.541
          spm nearest, ties down, reclustered    joint   R IFG      89 107       0.059 1.071 0.539
          spm nearest, ties down, reclustered     mean   R IFG      89 107       0.060 1.108 0.553
          spm nearest, ties down, reclustered separate   R IFG      89 107       0.060 1.079 0.542
          spm                nearest, ties up    joint   R IFG      85 119       0.069 1.189 0.588
          spm                nearest, ties up     mean   R IFG      85 119       0.069 1.252 0.618
          spm                nearest, ties up separate   R IFG      85 119       0.069 1.201 0.593

Combinations with a Bayes factor of 1 or lower: {'L TempP': 2, 'R IFG': 16} of 16
Paper: R IFG 0.61, L TempP 0.91
Variant, 14 as deposited : {'L TempP': {'min': 0.99, 'max': 1.51}, 'R IFG': {'min': 0.53, 'max': 0.67}}
Variant, lower mask threshold (0.2) : {'L TempP': {'min': 1.21, 'max': 1.82}, 'R IFG': {'min': 0.54, 'max': 0.63}}


##### [44] markdown id=c44 tags=None
**Result: partially reproduced, on an assumption about the normalization and the masks.** The right inferior frontal
gyrus shows no credible effect: its Bayes factor is 0.54 in the adopted reading and at most 0.74 in all 16
combinations (paper 0.61). The left temporal pole has 1.79 in the adopted reading (paper 0.91), above the
[... 124 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/tso-2018.yaml | head -c 29500
```

```
# Claims for Tso, Rutherford, Fang, Angstadt & Taylor (2018), PLOS ONE 13(5), e0196503, "The 'social
# brain' is highly sensitive to the mere presence of social information: An automated meta-analysis
# and an independent study", doi:10.1371/journal.pone.0196503, tested on OPENNEURO:ds001339.
# Written by an agent (model "claude-opus-5-6", Claude Code, runner "GitHub Actions"), 2026-12-30,
# protocol as stated in docs/protocol.md (Reader).
#
# Text read: the version of record as served by PubMed Central (PMC5933734), full text including the
# Methods, both tables and all legends, in paper/10.1371-journal.pone.0196503.txt, and the only
# supplement, S1 Table (the IAPS image numbers per condition). There is no PDF under paper/ and the
# text garbles Table 2 and leaves out the figures and the data availability statement, so these were
# read from the publisher's copy of the same article (journals.plos.org, article XML and the images of
# Figures 1 to 3). Bayes factors in Figure 3 are printed numbers in that image.
#
# Code. The paper links no analysis code. It names SPM8, SPM12, FSL (mcflirt) and the anovaBF command
# of the R package BayesFactor. Every method below is from the text, a legend or a table, or is named
# as open. The data availability statement gives the dataset (openneuro ds001339 version 00001,
# doi:10.5281/zenodo.1210217) and the NeuroSynth page of the term "social".
#
# Data the paper used, as it reports them (Materials and methods). Fifteen healthy participants, one
# lost to archival errors, so 14 (4 female), 23 to 50 years (mean 38.6, SD 10.1). Appraisal task with
[... 374 more lines not kept]
```

**Agent calls Bash**

```bash
cat claims/tso-2018.yaml | tail -c +29501 | head -c 20000
```

```
veral criteria passed a claim when it held under any one reading of an open method, or did not say how readings combine. The protocol asks for the outcome all readings give, or the best supported one as an assumption. M0 also says that the partial grades and matching distances are not the paper's.
  - table1-neurosynth-values, table2-social-regions, table2-cluster-values, fig2-map-overlap, fig3-social-higher-all-rois, fig3-bf-nine-of-eleven, fig3-no-credible-effect-ifg-ltp and fig3-bayes-factor-values, criterion. Now refer to M0 for combining readings, for the reason above.
  - Opening comment, M1. The Hanning kernel was missing, the 3 mm voxel size is in paragraph 1 and not 2, and the size of "1 voxel" in the movement limit was not named as open.
  - Opening comment, M2. The paper does not say outright that each block holds one condition. This is now named as a reading, with what to do if blocks are mixed.
  - table2-social-regions, criterion. It spoke of nine peaks, each the first of its row, but lists ten peaks for nine regions, and two (dorsal mPFC and left amygdala) are not first in a printed cluster. Reworded; the peaks are unchanged. Parts of the statement it does not judge (left fusiform, hippocampus, temporal pole) are now named.
  - table2-cluster-values, criterion. Added the table's note a, which supports reading (b), and the order and number of peaks per cluster, which support reading (a).
  - fig2-map-overlap, criterion. Added that the legend's wording favours reading (a).
  - fig3-social-higher-all-rois, criterion. The case of fewer than 6 ROIs was not graded; added.
  - discussion-tpj-absent, statement. The paper says the TPJ is often implicated in social cognitive processes, with theory of mind as its example. Reworded to that.
  - Not settled, fig1a-ratings-matched and fig1b-appraisal-time. The paper names no test. The paired test over participants is inferred from the bars and error bars of Figure 1 and stays an assumption.
  - Not settled, table2-
[... 3 more lines not kept]
```

**Agent calls Bash**

```bash
date -u; which Rscript R flirt micromamba conda; cat tools/entry.py | grep -n "def \|add_parser" | head -80; grep -n "sandbox\|allow" docs/agents/author-revise*.md | head; ls docs/agents; ls executed/tso-2018/.venv/bin | head -40
for u in https://conda.anaconda.org/conda-forge/linux-64/repodata.json.zst https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/linux-64/repodata.json https://cran.r-project.org https://openneuro.org; do curl -sIL -m 20 $u | grep -i "^HTTP" | tail -1; echo $u; done
python3 - <<'E'
import yaml,glob
for f in sorted(glob.glob('attempts/*.yaml'))[:400]:
    d=yaml.safe_load(open(f))
    if d.get('verifications') and d.get('schema_version')==3:
        print(f); print(yaml.safe_dump(d['verifications'],sort_keys=False)[:3500]); break
E
```

**Agent calls Bash**

```bash
grep -n "verifications" -A60 schema/*attempt* docs/*.md tools/*.py 2>/dev/null | head -150; ls
```

```
Wed Dec 30 22:59:44 UTC 2026
80:    def __init__(self):
83:    def error(self, where, message: str) -> None:
88:def dataset_id(record: dict) -> str | None:
97:def dataset_ids(record: dict) -> list[str]:
102:def claims_paths() -> list[Path]:
108:def claims_target(data: dict) -> tuple:
113:def lookup(index: dict, attempt: dict):
122:def schema(name: str) -> Draft202012Validator:
133:def _parsed(text: str):
141:def _schema_errors(text: str, schema_name: str) -> tuple[str, ...]:
147:def load(report: Report, path: Path):
155:def validate(report: Report, path: Path, schema_name: str) -> dict | None:
164:def _plain(value):
175:def code_of(notebook_path: Path) -> str:
182:def check(entry_dir: Path) -> Report:
475:def _local_data(code: str, start: int) -> bool:
488:def _derivation_checks(report: Report, where, code: str) -> None:
507:def python_of(entry_dir: Path) -> str:
521:def set_python(entry_dir: Path, version: str) -> None:
[... 127 more lines not kept]
```

```
docs/pipeline.md:19:| 6 | Verification | yes | agents (verifier rounds, revisions), `papers` environment | the record's verifications |
docs/pipeline.md-20-| 7 | Questions | yes | a reader, `papers` environment | answers in `questions/<folder>.yaml`, and amendments to the claims |
docs/pipeline.md-21-| 8 | Confirmation | no | CI | executed notebooks, passing checks |
docs/pipeline.md-22-| 9 | Record | no | agent (recorder) | pilot notes; merged |
docs/pipeline.md-23-| 10 | Report | no | script, sent by a person | issues to the dataset's owners |
docs/pipeline.md-24-| 11 | Upkeep | depends | runner | deprecation; repeat attempts, made blind and then reconciled with the attempt before (agent `reconcile`, after verification; [protocol](protocol.md), "Repeat attempts") |
docs/pipeline.md-25-
docs/pipeline.md-26-New targets come from the [Track DANDI](https://github.com/encorescience/encore-registry/blob/main/.github/workflows/targets.yml)
docs/pipeline.md-27-workflow. Every day it rebuilds `targets/dandisets.json` from the archive. When
docs/pipeline.md-28-the list has changed, it opens or updates a pull request that says what
docs/pipeline.md-29-changed: new dandisets that name a paper, papers added to existing targets
docs/pipeline.md-30-(an attempted one needs claims for each new paper), and new published versions
docs/pipeline.md-31-of attempted dandisets, which are candidates for a repeat attempt. Merging the
docs/pipeline.md-32-pull request puts the new targets in the runner's queue.
docs/pipeline.md-33-A person asks for a particular attempt, such as a repeat after a conversion was
docs/pipeline.md-34-fixed, with a run request ([queue.md](https://github.com/encorescience/encore-registry/blob/main/docs/queue.md)); requests run before the
docs/pipeline.md-35-targets the runner chooses itself.
docs/pipeline.md-36-
docs/pipeline.md-37-## Paper match
docs/pipeline.md-38-
[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cd $TMPDIR && mkdir -p mm && cd mm && curl -sL -m 120 https://micro.mamba.pm/api/micromamba/linux-64/latest | tar xj bin/micromamba && export MAMBA_ROOT_PREFIX=$TMPDIR/mm/root && 
(time ./bin/micromamba create -y -q -p $TMPDIR/mm/bf -c conda-forge r-base r-bayesfactor) 2>&1 | tail -5
(time ./bin/micromamba create -y -q -p $TMPDIR/mm/fsl -c https://fsl.fmrib.ox.ac.uk/fsldownloads/fslconda/public/ -c conda-forge fsl-flirt) 2>&1 | tail -5
ls bf/bin/Rscript fsl/bin/flirt; ls -a | head; date -u
```

**Agent calls Bash**

```bash
grep -n "verif" -A45 schemas/attempt*.json | sed -n 1,140p; cat docs/agents/author-revise.md | head -40
```

Result: the fetched text is not kept.

```
205:          "description": "Where the attempt was run: the platform, and the run that wrote this record. Its other runs (verification rounds, revisions) are linked from their transcripts.",
206-          "type": "object",
207-          "additionalProperties": false,
208-          "required": [
209-            "platform"
210-          ],
211-          "properties": {
212-            "platform": {
213-              "description": "The platform that ran it, e.g. GitHub Actions, or local for a person's machine.",
214-              "type": "string",
215-              "minLength": 1
216-            },
217-            "url": {
218-              "description": "The run that wrote the record, e.g. https://github.com/<owner>/<repo>/actions/runs/<id>.",
219-              "type": "string",
220-              "pattern": "^https://"
221-            }
222-          }
223-        },
224-        "author_notes": {
[... 129 more lines not kept]
```

**Agent**

Both tools installed. Next I'm adding the requested outputs to the helpers: fit measures, coverage, and an affine variant that uses FLIRT's own cost.

**Agent calls Bash**

```bash
cd entries/tso-2018 && python3 - <<'E'
p='prep.py'; s=open(p).read()
s=s.replace("""- normalization (b), an affine registration with 12 parameters, as FSL's FLIRT does by default;
""","""- normalization (b), an affine registration with 12 parameters, as FSL's FLIRT does by default, fitted by least
  squares; FLIRT's default cost, the correlation ratio (Jenkinson & Smith 2001), is a variant (`affine_cr`);
""")
s=s.replace('''def dct(n, k, at=None):''','''def corr_ratio(tb, f, bins):
    """1 - correlation ratio: the variance of f left within the intensity bins tb of the template."""
    n = np.bincount(tb, minlength=bins); m = np.bincount(tb, f, bins); q = np.bincount(tb, f * f, bins)
    return (q - m ** 2 / np.maximum(n, 1)).sum() / max(len(f) * f.var(), 1e-12)


def affine_cr(T, AT, V, AV, start, scales=((8.0, 8), (4.0, 4)), bins=64):
    """Affine from template mm to image mm with FLIRT's default cost, the correlation ratio, refined from the
    least squares fit `start` by Powell's method at 8 and 4 mm. FLIRT's search over large angles is not needed."""
    unit = np.array([1, 1, 1] + [.02] * 9); p = np.zeros(12); iA = np.linalg.inv(AV); lim = np.array(V.shape)[:, None] - 1

    def moved(q):
        D = np.eye(4); q = q * unit; D[:3, 3] = q[:3]; D[:3, :3] += q[3:].reshape(3, 3)
        return start @ D
    for fw, sep in scales:
        t, v = smooth(T, fw, voxsize(AT)), smooth(V, fw, voxsize(AV))
        s = np.maximum(np.round(sep / voxsize(AT)), 1).astype(int)
        ijk = np.stack([q.ravel() for q in np.meshgrid(*[np.arange(0, k, i) for k, i in zip(T.shape, s)], indexing="ij")])
        x = apply(AT, ijk.astype(float)); tb = np.round(_bins(t, 0, 100, bins - 1)[tuple(ijk)]).astype(int)

        def cost(q):
            c = apply(iA @ moved(q), x); ok = ((c >= 0) & (c <= lim)).all(0)
            return corr_ratio(tb[ok], ndi.map_coordinates(v, c[:, ok], order=1, output=np.float64), bins) if ok.sum() > .3 * ok.size else 1.0
        p = minimize(cost, p, method="Powell", options=dict(xtol=0.01, ftol=1e-5, maxiter=6)).x
    return moved(p)


def dct(n, k, at=None):''')
open(p,'w').write(s)
p='tso.py'; s=open(p).read()
s=s.replace("gamma densities peaking at 6 and 16 s, ratio 6,","gamma densities of shape 6 and 16 (peaks at 5 and 15 s), ratio 6,")
s=s.replace('''def anatomy(files, s, T, AT, readings=("spm", "affine")):
    """Overlay and high resolution T1 of a subject, and the two normalizations (template mm to T1 mm)."""''','''def anatomy(files, s, T, AT):
    """Overlay and high resolution T1 of a subject, and the normalizations (template mm to T1 mm): the affine
    (M) and its cosine warps (C), and a variant of the affine with FLIRT's default cost (R)."""''')
s=s.replace('''    out["ov2hi"], _ =''','''    out["R"] = P.affine_cr(T, AT, hi, Ah, out["M"])
    out["ov2hi"], _ =''')
s=s.replace('''normalization, motion, and the checks of orientation and timing."""''','''normalization, motion, and the checks of orientation, timing, normalization and coverage."""''')
s=s.replace('''shift={}, con={}, strict={}, runs=[])''','''shift={}, con={}, strict={}, runs=[], t1={}, fov={}, signal={})''')
s=s.replace('''P.warp_points(GRID_MM, AT, T.shape, an["C"]))}
''','''P.warp_points(GRID_MM, AT, T.shape, an["C"])),
           "affine_cr": P.apply(an["R"], GRID_MM)}
    for name, y in pts.items():                           # the T1 on the 3 mm grid, for the checks of the fit
        out["t1"][name] = P.sample(P.smooth(an["hi"], 3, P.voxsize(an["Ah"])), an["Ah"], y)
''')
s=s.replace('''            out["strict"][name] = out["strict"].get(name, True) & m
''','''            out["strict"][name] = out["strict"].get(name, True) & m
            # coverage: inside the field of view in every volume, and the lowest smoothed signal over the
            # volumes as a share of the global mean (a voxel is in the mask when this is above 0.8)
            out["fov"][name] = out["fov"].get(name, True) & inside
            out["signal"][name] = np.minimum(out["signal"].get(name, np.inf), (Y / g[:, None]).min(0))
''')
open(p,'w').write(s)
E
cat > $TMPDIR/dev.py <<'E'
import sys,os,time,pickle
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,'entries/tso-2018')
import numpy as np, tso, prep, resource
from concurrent.futures import ProcessPoolExecutor
files=tso.snapshot(); T,A=tso.template()
runs={s:[r for r in range(1,6) if tso.bold_name(s,r) in files] for s in tso.SUBJECTS}
def work(s):
    t=time.time(); r=tso.subject(files,s,runs[s],T,A); print(s,round(time.time()-t),resource.getrusage(resource.RUSAGE_SELF).ru_maxrss//1024,'MB',flush=True); return r
if __name__=='__main__':
    t=time.time(); an=tso.anatomy(files,1,T,A); print('anat',time.time()-t); print(np.round(np.linalg.inv(an['M'])@an['R'],3),flush=True)
    with ProcessPoolExecutor(4) as p: res=dict(zip(tso.SUBJECTS,p.map(work,tso.SUBJECTS)))
    pickle.dump(res,open(os.environ['TMPDIR']+'/res.pkl','wb')); print(time.time()-t)
E
time ../../executed/tso-2018/.venv/bin/python $TMPDIR/dev.py
```

**Agent calls Bash**

```bash
cat > $TMPDIR/flirt.py <<'E'
# outside check: real FLIRT 12 dof default cost, per participant, against the fits of prep.py
import sys,os,subprocess,pickle
for v in ("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"): os.environ[v]="1"
sys.path.insert(0,'entries/tso-2018')
import numpy as np, tso, prep as P, nibabel as nib
from concurrent.futures import ThreadPoolExecutor
D=os.environ['TMPDIR']+'/flirt'; os.makedirs(D,exist_ok=True); F=os.environ['TMPDIR']+'/mm/fsl'
files=tso.snapshot(); T,A=tso.template(); nib.save(nib.Nifti1Image(T,A),D+'/mni.nii.gz')
def fslmm(aff,shape):   # fsl scaled-voxel coords from voxel: flip x when det>0
    vs=P.voxsize(aff); S=np.diag([*vs,1.]); 
    if np.linalg.det(aff[:3,:3])>0: S=np.array([[-vs[0],0,0,(shape[0]-1)*vs[0]],[0,vs[1],0,0],[0,0,vs[2],0],[0,0,0,1]])
    return S
def one(s):
    hi,Ah=tso.image(files,f"sub-{s:02d}/anat/sub-{s:02d}_acq-highres_T1w.nii"); nib.save(nib.Nifti1Image(hi.astype(np.float32),Ah),f'{D}/{s}.nii.gz')
    subprocess.run([F+'/bin/flirt','-in',f'{D}/{s}.nii.gz','-ref',D+'/mni.nii.gz','-omat',f'{D}/{s}.mat','-dof','12'],env={**os.environ,'FSLDIR':F,'FSLOUTPUTTYPE':'NIFTI_GZ'},check=True)
    m=np.loadtxt(f'{D}/{s}.mat')   # T1 fsl mm -> MNI fsl mm
    return s, Ah@np.linalg.inv(fslmm(Ah,hi.shape))@np.linalg.inv(m)@fslmm(A,T.shape)@np.linalg.inv(A)  # MNI mm->T1 mm
with ThreadPoolExecutor(4) as p: out=dict(p.map(one,tso.UNIQUE))
pickle.dump(out,open(os.environ['TMPDIR']+'/flirt.pkl','wb'))
E
time executed/tso-2018/.venv/bin/python $TMPDIR/flirt.py
```

```
anat 15.484393835067749
[[ 0.978  0.002  0.001  0.025]
 [-0.002  0.982 -0.011 -0.586]
 [-0.002  0.018  0.981  0.321]
 [ 0.     0.     0.     1.   ]]
4 68 903 MB
3 71 898 MB
2 83 882 MB
1 86 885 MB
5 87 903 MB
6 87 898 MB
8 95 905 MB
7 100 905 MB
10 89 900 MB
9 92 903 MB
12 81 905 MB
11 96 905 MB
14 65 904 MB
13 66 900 MB
328.63961267471313
[... 4 more lines not kept]
```

```
Exit code 127
/bin/bash: line 22: executed/tso-2018/.venv/bin/python: No such file or directory

real	0m0.000s
user	0m0.000s
sys	0m0.000s
```

**Agent**

The full preprocessing took 5.5 minutes, but its result is now cached. I'll develop the rest from that cache, with the independent checks running side by side.

**Agent calls Bash**

```bash
cd  time timeout 600 executed/tso-2018/.venv/bin/python $TMPDIR/flirt.py
```

**Agent calls Bash**

```bash
cd  cat > $TMPDIR/a.py <<'E'
import sys,os,pickle
sys.path.insert(0,'entries/tso-2018')
import numpy as np, pandas as pd, tso, prep as P
from scipy import ndimage as ndi
res=pickle.load(open(os.environ['TMPDIR']+'/res.pkl','rb')); T,A=tso.template()
t3=tso.downsample(P.smooth(T,3,(2,2,2)),A,"linear"); brain=tso.downsample(T,A,"linear")>0
box=lambda b:(np.abs(tso.GRID_MM[0])>=b[0])&(np.abs(tso.GRID_MM[0])<=b[1])&(tso.GRID_MM[1]>=b[2])&(tso.GRID_MM[1]<=b[3])&(tso.GRID_MM[2]>=b[4])&(tso.GRID_MM[2]<=b[5])
mt=box((14,60,-14,20,-38,-10))&brain
R=("spm","affine","affine_cr")
rows=[]
for s in tso.UNIQUE:
    for k in R:
        v=res[s]["t1"][k]; b=v>0.2*np.median(v[brain]); tb=t3>0.2*np.median(t3[brain]); f=res[s]["strict"][k]
        rows.append(dict(s=s,k=k,r=np.corrcoef(v[brain],t3[brain])[0,1],r_mt=np.corrcoef(v[mt],t3[mt])[0,1],dice=2*(b&tb).sum()/(b.sum()+tb.sum())))
d=pd.DataFrame(rows); print(d.pivot(index='s',columns='k').round(3).to_string()); print(d.groupby('k').mean().round(3))
con=lambda k:(lambda c:c[:,0]-c[:,1])(tso.condition_images(res,tso.UNIQUE,k))
REG={"mPFC":[(-6,56,-14),(-6,56,16)],"LA":[(-36,-7,-20)],"ROTJ":[(48,-73,4)],"LOTJ":[(-54,-73,7)],"PCC":[(-3,-46,22)],"RA":[(33,-1,-20)],"RSP":[(30,-43,67)],"RF":[(42,-61,-20)],"LSF":[(-18,32,40)]}
for k in R:
    g=tso.group(con(k)); print(k,[n for n,p in REG.items() if all(g['sig'][tso.near(q,6)].any() for q in p)]); print(g['table'].head(9).round(3).to_string())
E
time executed/tso-2018/.venv/bin/python $TMPDIR/a.py
```

```
real	2m4.511s
user	7m11.063s
sys	0m3.225s
```

```
r                    r_mt                    dice                 
k  affine affine_cr    spm affine affine_cr    spm affine affine_cr    spm
s                                                                         
1   0.700     0.622  0.830  0.732     0.721  0.791  0.964     0.956  0.981
2   0.680     0.604  0.838  0.664     0.604  0.718  0.955     0.947  0.981
3   0.759     0.716  0.835  0.640     0.629  0.749  0.970     0.957  0.981
5   0.772     0.743  0.849  0.699     0.620  0.797  0.967     0.962  0.981
6   0.644     0.548  0.817  0.724     0.691  0.741  0.954     0.945  0.980
7   0.627     0.565  0.809  0.678     0.646  0.743  0.947     0.943  0.979
8   0.699     0.644  0.832  0.696     0.644  0.774  0.957     0.951  0.980
9   0.686     0.612  0.842  0.547     0.484  0.716  0.956     0.950  0.982
10  0.655     0.606  0.793  0.610     0.548  0.730  0.952     0.953  0.978
11  0.698     0.628  0.830  0.733     0.694  0.748  0.962     0.955  0.980
12  0.629     0.570  0.801  0.569     0.551  0.663  0.951     0.947  0.978
13  0.596     0.528  0.802  0.667     0.647  0.713  0.944     0.940  0.980
14  0.735     0.688  0.831  0.707     0.653  0.747  0.967     0.957  0.981
               s      r   r_mt   dice
k                                    
affine     7.769  0.683  0.667  0.957
affine_cr  7.769  0.621  0.626  0.951
[... 38 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/b.py <<'E'
import sys,os,pickle,subprocess
sys.path.insert(0,'entries/tso-2018')
import numpy as np, pandas as pd, tso, prep as P
res=pickle.load(open(os.environ['TMPDIR']+'/res.pkl','rb')); fl=pickle.load(open(os.environ['TMPDIR']+'/flirt.pkl','rb'))
T,A=tso.template(); files=tso.snapshot(); brain=tso.downsample(T,A,"linear")>0; X=tso.GRID_MM[:,brain]
t3=tso.downsample(P.smooth(T,3,(2,2,2)),A,"linear")[brain]
from concurrent.futures import ProcessPoolExecutor
def one(s):
    hi,Ah=tso.image(files,f"sub-{s:02d}/anat/sub-{s:02d}_acq-highres_T1w.nii"); M=P.affine_fit(T,A,hi,Ah,np.eye(4)); R=P.affine_cr(T,A,hi,Ah,M); F=fl[s]
    h=P.smooth(hi,3,P.voxsize(Ah)); d=lambda a,b:np.linalg.norm(P.apply(a,X)-P.apply(b,X),axis=0)
    c=lambda m:np.corrcoef(P.sample(h,Ah,P.apply(m,X)),t3)[0,1]
    return dict(s=s,LS_mean=d(M,F).mean(),LS_max=d(M,F).max(),CR_mean=d(R,F).mean(),CR_max=d(R,F).max(),r_flirt=c(F),r_LS=c(M),r_CR=c(R))
if __name__=='__main__':
    with ProcessPoolExecutor(3) as p: d=pd.DataFrame(p.map(one,tso.UNIQUE))
    print(d.round(3).to_string()); print(d.mean().round(3).to_dict())
E
cat > $TMPDIR/c.py <<'E'
import sys,os,pickle,subprocess
sys.path.insert(0,'entries/tso-2018')
import numpy as np, pandas as pd, tso, prep as P
from scipy import ndimage as ndi
TD=os.environ['TMPDIR']; res=pickle.load(open(TD+'/res.pkl','rb')); T,A=tso.template(); files=tso.snapshot(); ns=tso.neurosynth(6)
z=ns['z']; lab26,_=ndi.label(z>0,np.ones((3,3,3))); size=np.bincount(lab26.ravel())[1:]; large=np.flatnonzero(size>=100)+1; floor=z[z>0].min()
def reg(p): c=p.mean(1); return min(tso.TABLE1,key=lambda k:np.linalg.norm(c-np.array(tso.TABLE1[k][2])))
n0=np.array([v[1] for v in tso.TABLE1.values()]); keep={}
for how in ("nearest, ties down","nearest, ties up","linear"):
    w=tso.downsample(np.where(z>0,z,0),ns['affine'],how); w=np.where(w>=floor-1e-9,w,0)
    for nb,o in ((6,1),(18,2),(26,3)):
        l3=ndi.label(w.reshape(tso.SHAPE)>0,ndi.generate_binary_structure(3,o))[0].ravel(); r={}
        for i in large:
            v=tso.downsample(np.where(lab26==i,z,0),ns['affine'],how); k=v>=floor-1e-9; k=l3==np.bincount(l3[k&(l3>0)]).argmax(); r[reg(tso.GRID_MM[:,k])]=k
        n=np.array([r[q].sum() if q in r else -1 for q in tso.TABLE1]); keep[how,nb]=r; print(how,nb,'exact',(n==n0).sum(),'10%',(abs(n-n0)<=.1*n0).sum(),n.tolist())
rois=keep["nearest, ties down",6]
print('--coverage')
for k in ("spm","affine"):
    st=np.stack([res[s]['strict'][k] for s in tso.UNIQUE]); fov=np.stack([res[s]['fov'][k] for s in tso.UNIQUE]); sg=np.stack([res[s]['signal'][k] for s in tso.UNIQUE]); t1=np.stack([res[s]['t1'][k] for s in tso.UNIQUE])
    br=t1>0.2*np.median(t1[:,tso.downsample(T,A,"linear")>0],axis=1)[:,None]
    rows=[]
    for q,m in rois.items():
        lost=~st.all(0)&m
        rows.append(dict(r=q,of=m.sum(),in08=(st.all(0)&m).sum(),in02=((sg>.2).all(0)&fov.all(0)&m).sum(),fovlost=(~fov.all(0)&m).sum(),brainout=(~br.all(0)&m).sum(),nsub_med=np.median((~st[:,m]).mean(1)).round(2),nsub_max=(~st[:,m]).mean(1).max().round(2),sig_med_lost=np.median(sg[:,lost]).round(2) if lost.any() else np.nan, lost_sig_brain=((~st&fov&br)[:,m]).sum()/max((~st[:,m]).sum(),1)))
    print(k);print(pd.DataFrame(rows).to_string())
con=lambda k,sub=tso.UNIQUE,strict=True:(lambda c:c[:,0]-c[:,1])(tso.condition_images(res,sub,k,strict))
print('--fusiform + LOO')
REG={"mPFC":[(-6,56,-14),(-6,56,16)],"LA":[(-36,-7,-20)],"ROTJ":[(48,-73,4)],"LOTJ":[(-54,-73,7)],"PCC":[(-3,-46,22)],"RA":[(33,-1,-20)],"RSP":[(30,-43,67)],"RF":[(42,-61,-20)],"LSF":[(-18,32,40)]}
f=lambda g:[n for n,p in REG.items() if all(g['sig'][tso.near(q,6)].any() for q in p)]
G={}
for k in ("spm","affine"):
    g=G[k]=tso.group(con(k)); w=tso.near((42,-61,-20),6)&g['sig']; print(k,w.sum(),'voxels of',tso.near((42,-61,-20),6).sum(),[(tso.GRID_MM[:,i].tolist(),round(g['z'][i],2)) for i in np.flatnonzero(w)])
    print('0.2',f(tso.group(con(k,strict=False)))); print('LOO',{o:len(f(tso.group(con(k,[s for s in tso.UNIQUE if s!=o])))) for o in tso.UNIQUE})
print('--tpj'); b=f"{tso.RAW}/neurosynth-data/{tso.NS_DATA}/data-neurosynth_version-6"; voc=tso.fetch(b+"_vocab-terms_vocabulary.txt").decode().split("\n"); print([v for v in voc if 'tpj' in v or 'parietal' in v or 'temporo' in v])
for t in ("tpj","temporoparietal junction","temporo parietal"):
    if t in voc:
        n=tso.neurosynth(6,term=t); mm=P.apply(n['affine'],np.indices(z.shape).reshape(3,-1).astype(float)); zz=n['z'].ravel()
        for side in (-1,1):
            i=np.argmax(np.where(mm[0]*side>20,zz,0)); print(t,n['n'],mm[:,i],zz[i].round(1))
print('--sub04 v 14'); 
for r in (1,2,3): 
    a,c=tso.events(files,4,r),tso.events(files,14,r); print(r,(a.picture==c.picture).all(),abs(a.onset-c.onset).max(),abs(a.duration-c.duration).max())
rows=[]
for k in ("spm","affine"):
    c=tso.condition_images(res,tso.UNIQUE,k); ok=np.isfinite(c).all((0,1))
    for q,m in rois.items():
        Y=c[:,:,m&ok]; e=tso.eigenvariate(np.concatenate([Y[:,0],Y[:,1]])); a,b_=e[:13],e[13:]
        for i in range(13): rows.append((f"{k}_{q}",i,a[i],b_[i],tso.anova_bf(a,b_) if i==0 else 0))
pd.DataFrame(rows,columns=['roi','id','s','n','bf']).to_csv(TD+'/bf.csv',index=False)
open(TD+'/bf.R','w').write('''suppressMessages(library(BayesFactor)); d<-read.csv(commandArgs(TRUE)[1]); print(packageVersion("BayesFactor")); set.seed(1)
for(r in unique(d$roi)){x<-d[d$roi==r,]; y<-data.frame(v=c(x$s,x$n),Socialness=factor(rep(c("s","n"),each=nrow(x))),id=factor(c(x$id,x$id)))
b<-extractBF(anovaBF(v~Socialness+id,data=y,whichRandom="id",iterations=50000,progress=FALSE)); cat(sprintf("%-15s R %.5g +-%.1f%%  py %.5g ratio %.4f\\n",r,b$bf,100*b$error,x$bf[1],b$bf/x$bf[1]))}''')
subprocess.run([TD+'/mm/bf/bin/Rscript',TD+'/bf.R',TD+'/bf.csv'],env={**os.environ,'R_HOME':TD+'/mm/bf/lib/R'})
E
PY=executed/tso-2018/.venv/bin/python; export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
$PY $TMPDIR/b.py > $TMPDIR/b.txt 2>&1 & time $PY $TMPDIR/c.py > $TMPDIR/c.txt 2>&1; wait; cat $TMPDIR/b.txt $TMPDIR/c.txt
```

```
real	2m11.218s
user	6m27.775s
sys	0m3.002s
     s  LS_mean  LS_max  CR_mean  CR_max  r_flirt   r_LS   r_CR
0    1    1.343   2.801    1.234   2.392    0.673  0.700  0.622
1    2    1.592   3.349    1.363   2.830    0.645  0.680  0.604
2    3    0.797   1.736    1.449   2.732    0.756  0.759  0.716
3    5    0.882   1.639    1.322   2.796    0.763  0.772  0.743
4    6    2.279   5.021    2.040   4.915    0.612  0.644  0.548
5    7    3.644   8.306    1.840   3.968    0.604  0.627  0.565
6    8    1.143   2.230    1.539   3.311    0.686  0.699  0.644
7    9    1.449   3.063    0.913   1.677    0.655  0.686  0.612
8   10    0.608   1.246    0.914   1.766    0.641  0.655  0.606
9   11    0.962   2.117    1.062   2.056    0.680  0.698  0.628
10  12    0.513   1.086    0.769   1.369    0.619  0.629  0.570
11  13    0.573   1.483    0.989   1.948    0.590  0.596  0.528
12  14    1.479   3.055    1.796   3.910    0.715  0.735  0.688
{'s': 7.769, 'LS_mean': 1.328, 'LS_max': 2.856, 'CR_mean': 1.325, 'CR_max': 2.744, 'r_flirt': 0.665, 'r_LS': 0.683, 'r_CR': 0.621}
[1] ‘0.9.12.4.8’
spm_R OTJ       R 536.95 +-0.6%  py 540.5 ratio 0.9934
[... 76 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 546,560p tools/entry.py; sed -n 691,730p tools/entry.py
cat > $TMPDIR/edit.py <<'E'
import json
p='entries/tso-2018/reproduce_tso_2018.ipynb'; nb=json.load(open(p)); C={c.get('id'):c for c in nb['cells']}
src=lambda i:''.join(C[i]['source'])
def put(i,s): C[i]['source']=s.splitlines(True)
def rep(i,a,b):
    s=src(i); assert s.count(a)==1,(i,a[:50],s.count(a)); put(i,s.replace(a,b))
def add(after,i,kind,s,tags=None):
    c=dict(cell_type=kind,id=i,metadata=({'tags':tags} if tags else {}),source=s.splitlines(True))
    if kind=='code': c.update(execution_count=None,outputs=[])
    k=[x.get('id') for x in nb['cells']].index(after); nb['cells'].insert(k+1,c); C[i]=c
# --- duplicates
put('c07',src('c07').rstrip()+'''
for r in (1, 2, 3):
    a, c = ev[4, r], ev[14, r]
    print(f"run {r}, events of sub-04 against sub-14: same block order {list(tso.blocks(a).folder) == list(tso.blocks(c).folder)}, same picture order {bool((a.picture == c.picture).all())}, onsets differ by at most {abs(a.onset - c.onset).max():.2f} s")''')
put('c08','''The voxels of both T1 images and of the three functional runs of sub-04 are those of sub-14. One
participant's images are missing, and 13 participants are left of the paper's 14. Whose images they are is an
inference: sub-14 has five runs with images and sub-04 only these three, so they are taken to be sub-14's, but
nothing in the files proves it. It matters little here, because the block order is the same for both and the
onsets differ by at most 0.55 s.

The main analysis uses these 13. The 14 as deposited are shown as a variant only to say what a user who misses
the copy would get. They count one brain twice, so a higher count under that variant is no support for a claim.
With 13 participants the tests have less power than the paper's, so a region that falls short here is not clean
evidence against the paper.''')
# --- left right
put('c19',src('c19').rstrip()+'''
gain = fit.mirrored - fit.header
print(f"Gain in normalized mutual information when mirrored: {gain.min():.4f} to {gain.max():.4f}, median {gain.median():.4f}; T1 asymmetry correlation {fit['T1 asymmetry vs MNI152'].min():.2f} to {fit['T1 asymmetry vs MNI152'].max():.2f}")''')
put('c20','''In all 13 participants the functional image fits the T1 better when mirrored against its header. The gain is
small in each (0.002 to 0.011) but always in the same direction, so one of the two headers has left and right
reversed. Which one is an inference. The T1 images have the left-right asymmetry of the MNI152 template (which is
not symmetric), weakly (correlation 0.07 to 0.25) but in every participant, which supports the T1 headers, and the
lateral peaks of the paper's Table 2 fit better that way too (printed under table2-social-regions). The analysis
therefore mirrors the functional images. A user who takes the headers as given, and does not notice the slightly
poorer fit, gets left and right exchanged.

### Quality of the normalization

How well each participant's brain fits the template, for the two readings and for a variant of the affine fit that
uses FLIRT's default cost, the correlation ratio, in place of least squares.''')
add('c20','c50','code','''# Fit of every normalized T1 to the template, on the 3 mm grid
FITS = {"spm": "(a) SPM8 style", "affine": "(b) affine, least squares", "affine_cr": "affine, FLIRT's cost (variant)"}
in_brain = tso.downsample(template, template_affine, "linear") > 0
t3 = tso.downsample(prep.smooth(template, 3, (2, 2, 2)), template_affine, "linear")
ax_, ay_, az_ = np.abs(tso.GRID_MM[0]), tso.GRID_MM[1], tso.GRID_MM[2]
temporal = in_brain & (ax_ >= 14) & (ax_ <= 60) & (ay_ >= -14) & (ay_ <= 20) & (az_ >= -38) & (az_ <= -10)    # box over amygdala and temporal pole
def outline(v): return v > 0.2 * np.median(v[in_brain])
rows = []
for s in tso.UNIQUE:
    for k in FITS:
        v = results[s]["t1"][k]; o, q = outline(v), outline(t3)
        rows.append({"subject": f"sub-{s:02d}", "fit": k, "r, brain": np.corrcoef(v[in_brain], t3[in_brain])[0, 1], "r, amygdala and temporal pole": np.corrcoef(v[temporal], t3[temporal])[0, 1], "Dice of outlines": 2 * (o & q).sum() / (o.sum() + q.sum())})
qc = pd.DataFrame(rows)
print("Correlation of the normalized T1 with the template, and overlap of the brain outlines:"); print(qc.pivot(index="subject", columns="fit").round(3).to_string())
print("\\nMean and lowest over participants:"); print(qc.drop(columns="subject").groupby("fit").agg(["mean", "min"]).round(3).to_string())
ext = (-79.5, 79.5, -113.5, 75.5); gx, gy = np.linspace(-78, 78, 53), np.linspace(-112, 74, 63); iz = 10
fig, ax = plt.subplots(4, 13, figsize=(15, 6.2))
for row, (k, what) in enumerate((k, w) for k in READINGS for w in ("t1", "signal")):
    for a, s in zip(ax[row], tso.UNIQUE):
        v = results[s][what][k].reshape(tso.SHAPE)[:, :, iz]
        a.imshow(v.T, origin="lower", cmap="gray", extent=ext, vmin=0, vmax=np.percentile(v, 99.5))
        a.contour(gx, gy, outline(t3).reshape(tso.SHAPE)[:, :, iz].T.astype(float), [0.5], colors=ORANGE, linewidths=.8); a.set_xticks([]); a.set_yticks([])
        if row == 0: a.set_title(f"sub-{s:02d}", fontsize=8)
    ax[row, 0].set_ylabel(f"{k}\\n{'T1' if what == 't1' else 'functional'}", fontsize=8)
fig.suptitle(f"Normalized T1 and functional images at z = {-50 + 3 * iz} mm, through amygdala and temporal pole. Orange: outline of the MNI152 brain.", fontsize=9); plt.tight_layout(); plt.show()
print("Functional rows: lowest smoothed signal over the volumes, as a share of the global mean; each panel is scaled from 0 to its own 99.5th percentile")''',['sanity'])
add('c50','c51','markdown','''No participant's normalization failed. With the SPM8 style fit the outlines overlap the template's with a Dice
coefficient of at least 0.978 in all 13, and the fit is better than the affine one in every participant, over the
brain and in the box that holds the amygdala and temporal pole. This shows that the fit worked. It does not show which
normalization the paper used. The affine fit with FLIRT's own cost is no better than the least squares one.

SPM and FSL themselves are not run in this notebook, because neither can be pinned in its environment.''')
# --- table1
put('c24',src('c24').rstrip()+'''
print("\\nHow specific the match is: clusters formed again on the 3 mm map, by resampling and neighbours joined")
rows = []
for how in METHODS[1:]:
    w = tso.downsample(np.where(ns["z"] > 0, ns["z"], 0), ns["affine"], how); w = np.where(w >= floor - 1e-9, w, 0)
    for nb, order_ in ((6, 1), (18, 2), (26, 3)):
        l3 = ndi.label(w.reshape(tso.SHAPE) > 0, ndi.generate_binary_structure(3, order_))[0].ravel(); found = {}
        for i in large:
            k = (tso.downsample(np.where(lab26 == i, ns["z"], 0), ns["affine"], how) >= floor - 1e-9) & (l3 > 0)
            j = np.bincount(l3[k]).argmax(); found[region_of(tso.GRID_MM[:, l3 == j])] = int((l3 == j).sum())
        n_ = np.array([found.get(q, 0) for q in tso.TABLE1]); n0_ = np.array([v[1] for v in tso.TABLE1.values()])
        rows.append({"resampling": how, "neighbours": nb, "sizes equal": int((n_ == n0_).sum()), "sizes within 10%": int((abs(n_ - n0_) <= .1 * n0_).sum()), **found})
print(pd.DataFrame(rows)[["resampling", "neighbours", "sizes equal", "sizes within 10%"] + list(tso.TABLE1)].to_string(index=False, na_rep="merged", float_format=lambda v: f"{v:.0f}"))''')
rep('c23','better, with voxels joined by their faces (6 neighbours).','''better, with voxels joined by their faces (6 neighbours). That reading is this notebook's addition: M4 of the
claims file does not name it, and it was found by comparing variants with Table 1. The last table shows every
combination of resampling and connectivity, so that the match can be judged against its alternatives.''')
rep('c25','error. The other readings','''error. This reading is not one the claims file lists, and it was judged on the table it was matched to. What speaks
for it is how specific the match is: of nine combinations of resampling and connectivity, this one gives 11 sizes
exactly and no other gives more than 2. It joins 6 neighbours at 3 mm where the count of 135 clusters needs 26 at 2 mm,
which the paper does not explain. The other readings''')
# --- table2
put('c27',src('c27').rstrip()+'''
print("Regions found with the lower mask threshold (0.2), reading a:", (lambda j: list(j.region[j.found]))(judge(tso.group(contrast(tso.UNIQUE, "spm", False)))))
cr = tso.group(contrast(tso.UNIQUE, "affine_cr")); j = judge(cr); print("Variant, affine with FLIRT's default cost: regions found", int(j.found.sum()), "of 9:", list(j.region[j.found]))
w = tso.near(REGIONS["R fusiform"][0], 6); on = w & g["sig"]
print(f"\\nR fusiform, reading a: {on.sum()} of the {w.sum()} voxels within 6 mm of the peak are in a significant cluster (the R OTJ one), largest z {g['z'][on].max():.2f}, nearest {np.sqrt(((tso.GRID_MM[:, on] - np.array(REGIONS['R fusiform'][0])[:, None]) ** 2).sum(0)).min():.1f} mm from it")
for k in READINGS:
    left = {o: judge(tso.group(contrast([s for s in tso.UNIQUE if s != o], k))) for o in tso.UNIQUE}
    print(f"Regions found of 9 with one participant left out, {READINGS[k]}:", {f"sub-{o:02d}": int(v.found.sum()) for o, v in left.items()}, "| times each is found, of 13:", {q: int(sum(v.found[i] for v in left.values())) for i, q in enumerate(REGIONS)})''')
rep('c29','''written by SPM's normalization. Three of the''','''written by SPM's normalization.

The grade sits on its boundary. Five regions are the least that counts as partial, the normalization decides
between 5 and 4, and the fifth region, the right fusiform gyrus, is a weak hit: no cluster of its own, but 7 of the 33
voxels within 6 mm of its peak in the right occipito-temporal cluster, with a largest z of 3.12. With one of the 13
participants left out, 5 regions are found in 3 cases and 4 in the other 10. The four large medial and
occipito-temporal regions are found under both normalizations. An affine fit with FLIRT's own cost also finds these 4.
With 13 participants for the paper's 14 the power is lower, so the shortfall is not clean evidence against the paper.

Three of the''')
rep('c29','''With the 14 participants as deposited, one of them counted twice, the
right superior parietal cluster is also found (6 of 9).''','''With a mask
threshold of 0.2 the right superior parietal cluster is also found (6 of 9), which is the same grade. It is found with
the 14 as deposited too, but that counts one brain twice and is no support.''')
rep('c35','''and the SPM8 style normalization for the reason given above.''','''and the SPM8 style normalization for the reason given above. The grade therefore depends on two choices the paper
does not state: the threshold decides between all nine and fewer, and with clusters the normalization decides between
partial and not reproduced.''')
# --- ROI
rep('c36','''ROI is a variant.''','''ROI is a variant.

`joint` is adopted where one number has to be given, for two reasons. It is the first reading of M5 in the claims
file. And it gives both conditions the same voxel weights, so the difference between them is a difference of one
measure, where separate eigenvariates weight the voxels differently for each condition. The paper does not settle it,
and every grade below is the same under both.

First, how much of each ROI holds data, and why voxels are lost. A voxel is in the analysis mask when its smoothed
signal stays above 0.8 of the global mean in every volume of every participant.''')
add('c36','c52','code','''shapes = rois[METHODS[0]]
for k in READINGS:
    st, fov, sg, t1_ = (np.stack([results[s][w][k] for s in tso.UNIQUE]) for w in ("strict", "fov", "signal", "t1"))
    tissue = np.stack([outline(v) for v in t1_]); rows = []
    for name, w in shapes.items():
        out_ = ~st[:, w]; lost = out_.any(0)
        rows.append({"region": name, "voxels": int(w.sum()), "in mask, 0.8": int(st[:, w].all(0).sum()), "in mask, 0.2": int(((sg > .2) & fov)[:, w].all(0).sum()), "outside the field of view": int((~fov[:, w]).any(0).sum()),
                     "low signal where the T1 has brain, %": round(100 * (out_ & fov[:, w] & tissue[:, w]).sum() / out_.sum()) if out_.any() else None, "participants with any loss": int(out_.any(1).sum()), "largest share lost in one, %": round(100 * out_.mean(1).max())})
    print(f"\\n{READINGS[k]}: ROI voxels with data in all 13"); print(pd.DataFrame(rows).to_string(index=False))
print("'low signal where the T1 has brain': of all losses (voxel by participant), the share inside the field of view and inside the participant's own normalized brain")
level = np.stack([results[s]["strict"]["spm"] for s in tso.UNIQUE]).sum(0).reshape(tso.SHAPE)
show = [-32, -26, -20, -14, -8, 13, 28]; fig, ax = plt.subplots(1, len(show), figsize=(13, 2.9))
for a, h in zip(ax, show):
    i = int(round((h + 50) / 3)); im = a.imshow(level[:, :, i].T, origin="lower", cmap="Blues", vmin=0, vmax=13, extent=ext)
    m_ = np.any(list(shapes.values()), axis=0).reshape(tso.SHAPE)[:, :, i]
    if m_.any(): a.contour(gx, gy, m_.T.astype(float), [0.5], colors=ORANGE, linewidths=1)
    a.set_title(f"z = {-50 + 3 * i} mm", fontsize=8); a.axis("off")
fig.colorbar(im, ax=ax, shrink=.8, label="participants in mask"); fig.suptitle("Coverage of the functional images, SPM8 style (0 to 13 participants). Orange: the 11 ROIs.", fontsize=9); plt.show()''',['sanity'])
add('c52','c53','markdown','''No ROI voxel is outside the field of view. The voxels lost in the amygdalae, the right temporal pole and the vmPFC
almost all lie where the participant's own normalized T1 has brain, so the loss is one of functional signal in those voxels,
as expected near the air spaces of the skull. A small error in the alignment of the functional image to the T1 cannot be
excluded as a part of it. With a threshold of 0.2 every ROI is complete; the Bayes factors of that variant are printed
under fig3-bf-nine-of-eleven.''')
rep('c38','''lost: 51 of 103 voxels remain in the right amygdala and 95 of 195 in the left temporal pole.''','''low: 51 of 103 voxels remain in the right amygdala, 49 of 74 in the left amygdala, 95 of 195 in the left temporal pole
and 141 of 209 in the right one. The values there describe part of the ROI.''')
rep('c41','''The 14 participants as deposited, and a lower mask threshold, also give 7 of 9.''','''
The two regions that fall short are among those where the analysis mask keeps only part of the ROI (51 of 103 voxels in
the right amygdala, 141 of 209 in the right temporal pole). Missing voxels are not the explanation, though: with a mask
threshold of 0.2 both ROIs are complete and their Bayes factors are no higher (0.39 and 1.42), again 7 of 9 above 3, with
8 above 1. The paper's 14 participants against 13 here may be part of the difference. The 14 as deposited also give 7 of
9, but count one brain twice.''')
rep('c44','''interpolation does not give the paper's masks, so it is not adopted.''','''interpolation does not give the paper's masks, so it is not adopted. The analysis mask keeps 95 of the 195 voxels of the
left temporal pole; with all of them (threshold 0.2) its Bayes factor is 1.80.''')
# --- TPJ
add('c47','c54','markdown','''### Claim discussion-tpj-absent (blocked, description only)

> The temporo-parietal junction, a region often implicated in social cognitive processes such as theory of mind, did
> not show up in the NeuroSynth "social" map or in the social minus non-social map of the independent study.

The claim stays blocked: the paper does not say where its TPJ is. To show what lies near the usual place, the cell below
takes the strongest voxel in each hemisphere of the NeuroSynth maps of three terms for the region, from the same release
0.6, and counts the significant voxels of both maps around them. This is the notebook's choice, not the paper's, and
decides nothing.''')
add('c54','c55','code','''social3 = np.any(list(rois[METHODS[0]].values()), axis=0); rows = []
for term in ("tpj", "temporoparietal junction", "temporo parietal"):
    m_ = tso.neurosynth(6, term=term); zz = m_["z"].ravel()
    for side, sign in (("L", -1), ("R", 1)):
        i = np.argmax(np.where(mm2[0] * sign > 20, zz, 0)); c = mm2[:, i]; w = tso.near(c, 10)
        r = {"term": term, "studies": m_["n"], "side": side, "peak": c.astype(int).tolist(), "voxels within 10 mm": int(w.sum()), 'in the "social" clusters': int((w & social3).sum())}
        for k in READINGS: r[f"in the study's clusters, {k}"] = int((w & maps[k]["sig"]).sum())
        rows.append(r)
print("Voxels (3 mm) within 10 mm of the strongest voxel of each term's map:"); print(pd.DataFrame(rows).to_string(index=False))
def extent(w): p_ = tso.GRID_MM[:, w]; return f"{int(w.sum())} voxels, x {p_[0].min():.0f} to {p_[0].max():.0f}, y {p_[1].min():.0f} to {p_[1].max():.0f}, z {p_[2].min():.0f} to {p_[2].max():.0f}"
print("\\nExtent of the occipito-temporal clusters (mm):")
for side, name in (("L", "L OTJ / fusiform"), ("R", "R OTJ")):
    print(f"  {side} OTJ, NeuroSynth:", extent(rois[METHODS[0]][side + " OTJ"]))
    for k in READINGS: print(f"  {side} OTJ, study, {READINGS[k]}:", extent(np.isin(maps[k]["lab"].ravel(), judge(maps[k]).set_index("region").cluster[name])))''',['tpj-description'])
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
# script for a quick test against the cached preprocessing
out=[]
for c in nb['cells']:
    if c['cell_type']!='code': continue
    s=''.join(c['source'])
    if c['id']=='c16': s="import pickle\ntemplate, template_affine = tso.template()\nresults=pickle.load(open(os.environ['TMPDIR']+'/res.pkl','rb'))\nREADINGS = {'spm': '(a) SPM8 style', 'affine': '(b) FSL FLIRT style'}"
    if c['id'] in ('c05','c09','c12','c14'): continue
    out.append(f"print('\\n@@{c['id']}', round(time.time()-T0))\n"+s.replace('plt.show()',f"plt.savefig(os.environ['TMPDIR']+'/{c['id']}.png',dpi=80)"))
import os
open(os.environ['TMPDIR']+'/t.py','w').write("import sys,time;T0=time.time();sys.path.insert(0,'entries/tso-2018')\nimport matplotlib;matplotlib.use('Agg')\n"+'\n'.join(out))
E
cp entries/tso-2018/reproduce_tso_2018.ipynb $TMPDIR/orig.ipynb; python3 $TMPDIR/edit.py && time executed/tso-2018/.venv/bin/python -W ignore $TMPDIR/t.py > $TMPDIR/t.txt 2>&1; grep -n "@@" $TMPDIR/t.txt; tail -3 $TMPDIR/t.txt; for i in c07 c19 c50 c52 c55; do awk "/@@$i/{f=1} /@@/&&!/@@$i/{f=0} f" $TMPDIR/t.txt | tail -n 75; done; awk '/How specific/{f=1} /@@/{f=0} f' $TMPDIR/t.txt; awk '/Significant voxels with one/{f=1} /@@/{f=0} f' $TMPDIR/t.txt
```

```
def tagged_outputs(notebook: Path) -> dict[str, str]:
    """The text each claim-tagged cell of an executed notebook printed, by tag."""
    import nbformat
    nb = nbformat.read(notebook, as_version=4)
    out = {}
    for cell in nb.cells:
        for tag in cell.get("metadata", {}).get("tags", []):
            if tag.startswith("claim:"):
                text = []
                for o in cell.get("outputs", []):
                    text.append(o.get("text") or (o.get("data") or {}).get("text/plain") or "")
                out[tag] = "".join(t if isinstance(t, str) else "".join(t) for t in text)
    return out


def strip_conclusions(nb):
    """The notebook without the author's conclusions, for a verifier's first round."""
    kept = []
    for cell in nb.cells:
        text = cell.source.lstrip()
[... 187 more lines not kept]
```

**Agent**

Every number I wrote matches the test run. Now I'll look at the new figures, fix a few sentences, and run the six slow NeuroSynth maps in parallel.

**Agent calls Bash**

```bash
cat >> $TMPDIR/edit.py <<'E'
E
cat > $TMPDIR/edit2.py <<'E'
import json
p='entries/tso-2018/reproduce_tso_2018.ipynb'; nb=json.load(open(p)); C={c.get('id'):c for c in nb['cells']}
def rep(i,a,b):
    s=''.join(C[i]['source']); assert s.count(a)==1,(i,a[:50],s.count(a)); C[i]['source']=s.replace(a,b).splitlines(True)
rep('c21','alt = {"0.6, Talairach foci not converted": tso.neurosynth(6, talairach=False), "0.5": tso.neurosynth(5), "0.7": tso.neurosynth(7)}','''with ProcessPoolExecutor(3) as pool:
    alt = {k: pool.submit(tso.neurosynth, v, talairach=t) for k, v, t in (("0.6, Talairach foci not converted", 6, False), ("0.5", 5, True), ("0.7", 7, True))}
    alt = {k: f.result() for k, f in alt.items()}''')
rep('c55','''rows = []
for term in ("tpj", "temporoparietal junction", "temporo parietal"):
    m_ = tso.neurosynth(6, term=term); zz''','''rows = []
TERMS = ("tpj", "temporoparietal junction", "temporo parietal")
with ProcessPoolExecutor(3) as pool:
    term_maps = dict(zip(TERMS, pool.map(tso.neurosynth, [6] * 3, TERMS)))
for term, m_ in term_maps.items():
    zz''')
rep('c53','With a threshold of 0.2 every ROI is complete;','With a threshold of 0.2 every ROI is complete in\nreading (a), and all but one voxel in reading (b);')
rep('c51','''The affine fit with FLIRT's own cost is no better than the least squares one.''','''By these measures the affine fit with FLIRT's own cost is no
better than the least squares one.''')
rep('c51','''SPM and FSL themselves are not run in this notebook, because neither can be pinned in its environment.''','''SPM and FSL themselves are not run in this notebook, because neither can be pinned in its environment. FLIRT was run
outside it on the 13 T1 images, as a check that decides nothing here, and placed the brain close to both affine fits.''')
s='''
Near the usual place of the TPJ both maps have significant voxels: within 10 mm of the strongest voxel of each term's
map, 58 to 106 voxels are in the "social" clusters of NeuroSynth and 32 to 126 in the study's clusters. They belong to
the clusters the paper calls occipito-temporal junction. Whether the paper would call them TPJ cannot be told from its
text, so the claim stays blocked as `methods_underspecified`.'''
k=[c['id'] for c in nb['cells']].index('c55'); nb['cells'].insert(k+1,dict(cell_type='markdown',id='c56',metadata={},source=("**Result: blocked, methods underspecified.**"+s.replace('\nNear',' Near',1)).splitlines(True)))
rep('c48','''differs from its occipito-temporal clusters, so no test of it is defined.''','''differs from its occipito-temporal clusters, so no test of it is defined.

How firm the partial grades are. The images allow 13 participants for the paper's 14, so regions that fall short are not
clean evidence against the paper. For table2-social-regions the grade is on its boundary: 5 of 9 regions with the SPM8
style normalization, 4 with the affine one, and 4 in 10 of the 13 maps with one participant left out. For
fig2-map-overlap the normalization decides in the same way, and the threshold of the study's map decides between 6 and 9
of 9. The ROIs in the amygdalae and temporal poles are covered only in part, but the count of Bayes factors above 3 is 7
of 9 with full coverage too.''')
rep('c48','''Bayes factors are integrated numerically where the R package samples.''','''Bayes factors are integrated numerically where the R package samples. The affine reading is fitted by least squares; a
variant with FLIRT's default cost finds the same number of regions.''')
rep('c48','''- Left and right are reversed in the headers of the functional images, compared with the T1 images.''','''- Left and right are reversed in the headers of the functional images, compared with the T1 images. That the T1 headers
  are the right ones is an inference from weak but consistent evidence.''')
json.dump(nb,open(p,'w'),indent=1,ensure_ascii=False); open(p,'a').write('\n')
E
python3 $TMPDIR/edit2.py; grep -n "\brather\b\|—" entries/tso-2018/*; ls entries/tso-2018
```

```
grep: entries/tso-2018/__pycache__: Is a directory
README.md
__pycache__
entry.yaml
prep.py
reproduce_tso_2018.ipynb
requirements.in
requirements.lock.txt
tso.py
```

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c50.png"
}
```

Result: no output.

**Agent calls Read**

```json
{
 "file_path": "/tmp/claude-1001/c52.png"
}
```

Result: no output.

**Agent**

The figures show the normalization working in every participant. Next is the record, including the verification round, then the full run.

**Agent calls Bash**

```bash
rm -r entries/tso-2018/__pycache__; git status --short | head; sed -n 445,545p schemas/attempt*.json; grep -n "runtime_minutes" schemas/entry*.json
cat > $TMPDIR/rec.py <<'E'
import yaml
p='attempts/tso-2018-01.yaml'; t=open(p).read(); d=yaml.safe_load(t)
O={o['claim']:o for o in d['outcomes']}
def rep(c,a,b):
    n=O[c]['notes']; assert n.count(a)==1,(c,a,n.count(a)); O[c]['notes']=n.replace(a,b)
def dev(c,a,b):
    k=[i for i,x in enumerate(O[c]['deviations']) if a in x]; assert len(k)==1,(c,a); O[c]['deviations'][k[0]]=O[c]['deviations'][k[0]].replace(a,b)
rep('table1-neurosynth-values','Questions for','Of nine combinations of resampling and connectivity at 3 mm, the adopted one gives all 11 sizes exactly and no other gives more than 2. Questions for')
dev('table1-neurosynth-values','The reading was found by comparing variants with Table 1.','The reading was found by comparing variants with Table 1. It is an addition of this attempt, not one of the readings the claims file names, and it joins 6 neighbours at 3 mm where the count of 135 clusters needs 26 at 2 mm.')
rep('table2-social-regions','As deposited with 14, 6 of 9 and 4 of 9. A further','The grade is on its boundary. Right fusiform has no cluster of its own; 7 of the 33 voxels within 6 mm of its peak are in the R OTJ cluster (largest z 3.12). With one of the 13 participants left out, 5 regions are found in 3 cases and 4 in 10. A mask threshold of 0.2 gives 6 of 9, with R superior parietal. An affine fit with FLIRT\'s default cost gives the 4 of the least squares one. With 13 participants the power is lower than the paper\'s, so the shortfall is not clean evidence against it. The 14 as deposited give 6 of 9 and 4 of 9, but count one brain twice and are no support. A further')
rep('fig2-map-overlap','As deposited with 14, 7 of 9 and 5 of 9 with clusters.','So the threshold and, with clusters, the normalization decide the grade. The 14 as deposited give 7 of 9 and 5 of 9 with clusters, but count one brain twice and are no support.')
rep('fig3-social-higher-all-rois','49 of 74 in L amygdala and 95 of 195 in L temporal pole.','49 of 74 in L amygdala, 95 of 195 in L temporal pole and 141 of 209 in R temporal pole. None of the missing voxels is outside the field of view; the functional signal is low there.')
rep('fig3-bf-nine-of-eleven','As deposited with 14, also 7 above 3.','R amygdala and R temporal pole are covered only in part (51 of 103 and 141 of 209 voxels). With a mask threshold of 0.2 both are complete and have 0.39 and 1.42, again 7 of 9 above 3 and 8 above 1. The 14 as deposited also give 7 above 3, but count one brain twice.')
rep('fig3-no-credible-effect-ifg-ltp','so it is little evidence for an effect.','so it is little evidence for an effect. The analysis mask keeps 95 of the 195 voxels of L temporal pole; with all of them (mask threshold 0.2) it has 1.80.')
rep('discussion-tpj-absent','so no reading was run.','so no reading was run. For description only, the notebook counts the significant voxels within 10 mm of the strongest voxel of the NeuroSynth maps of "tpj", "temporoparietal junction" and "temporo parietal". There are 58 to 106 in the "social" clusters and 32 to 126 in the study\'s clusters, all but any stray voxels being those the paper calls occipito-temporal junction.')
O['discussion-tpj-absent']['notes']=O['discussion-tpj-absent']['notes'].replace(", all but any stray voxels being those the paper calls occipito-temporal junction.",".")
JOINT=" The joint eigenvariate is adopted where one number is given, because it is the first reading of the criterion and gives both conditions the same voxel weights."
for c in ('fig3-social-higher-all-rois','fig3-bf-nine-of-eleven','fig3-no-credible-effect-ifg-ltp','fig3-bayes-factor-values'):
    dev(c,'Both readings of the criterion were run.','Both readings of the criterion were run.'+JOINT)
for o in d['outcomes']:
    for i,x in enumerate(o.get('deviations',[])):
        if x.startswith('The functional images are mirrored'):
            o['deviations'][i]='The functional images are mirrored left to right against their headers, because they fit the T1 images better that way in all 13 participants (second finding). That the T1 headers are the right ones is an inference.'
dev('table2-social-regions','Two were run, SPM8 style (affine and cosine warps) and FSL FLIRT style (affine).','Two were run, SPM8 style (affine and cosine warps) and FSL FLIRT style (affine, fitted by least squares; a variant uses FLIRT\'s default cost, the correlation ratio).')
F=d['findings']
def frep(i,a,b): assert F[i]['statement'].count(a)==1,(i,a); F[i]['statement']=F[i]['statement'].replace(a,b)
frep(0,"so the images are taken to be sub-14's, and one participant's images are missing.","so the images are taken to be sub-14's, which nothing in the files proves. Either way one participant's images are missing.")
frep(1,"the functional image fits the T1 better when mirrored, and the T1 images have the asymmetry of the MNI152 brain, which supports their headers.","the functional image fits the T1 better when mirrored (normalized mutual information higher by 0.002 to 0.011). That the T1 header is the right one is an inference. The T1 images have the asymmetry of the MNI152 brain, weakly (correlation 0.07 to 0.25) but in all 13, and the lateral peaks of the paper's Table 2 fit better with the functional images mirrored.")
P_="partially_reproduced"
R=[
('fig1a-ratings-matched','blocked','Its query of snapshot 00003 (172 files) shows only T1, bold and events files plus top-level metadata, with no ratings. No part can be tested.','No change.'),
('fig1b-appraisal-time','blocked','Events columns are onset, duration, Run, Trial and image (cell 11; it also read two events files). `duration` is on-screen time (about 5 s), not time to a button press. No part can be tested.','No change.'),
('neurosynth-eleven-clusters','reproduced','Release 0.6 has exactly 1,000 studies with the term. With 26 neighbours there are 135 clusters, 11 of at least 100 voxels, and all 11 regions are present (cell 21).','No change.'),
('table1-neurosynth-values','reproduced','Assumption, downsampling and reclustering. "Nearest, ties down, reclustered" matches all 11 sizes exactly, with peaks within 0.015 and z-weighted centres equal to one decimal (cell 23). The other forms pass 8, 5 and 0 of 11. M4 prefers the form closest to Table 1. Problem 6 adds that the reclustering reading is the notebook\'s addition, is not in M4 and was judged on the table it was matched to, and that the exact match on 11 sizes makes chance implausible.','No change of outcome. The notebook now prints every combination of three resamplings with 6, 18 and 26 neighbours at 3 mm. The adopted one gives 11 sizes exactly and no other more than 2. The notebook and the deviation say that the reading is this attempt\'s addition.'),
('table2-social-regions',P_,'Assumption, SPM-style normalization. SPM style finds 5 of 9 regions (partial); FLIRT style finds 4 of 9 (not reproduced) (cell 25). It adopts SPM style, since SPM8 is named and all 10 Table 2 peaks lie on SPM\'s default grid against 0 on FSL\'s (cell 23). The result sits on the 5-region boundary. Problem 5 adds that R fusiform is a weak hit, counted only because the R OTJ cluster reaches within 6 mm of the peak (z 3.12), and that the partial grade depends on it.','No change of outcome. The conclusion and notes now say that the grade is on its boundary, that the normalization and the right fusiform decide it, and that 13 participants give less power. Added are the voxels behind the right fusiform hit, the regions found with each participant left out (4 in 10 of 13 cases), the regions at a mask threshold of 0.2, a variant with FLIRT\'s default cost (4 of 9), and the fit of each participant\'s T1 to the template with a figure.'),
('table2-cluster-values','not_reproduced','2 of 17 values (SPM) and 4 of 17 (FLIRT) are within 10%, and partial needs 9 (cell 28). The three largest clusters are still L OTJ, PCC and R OTJ.','No change.'),
('fig2-map-overlap',P_,'Assumption, significant clusters and SPM style. Significant clusters overlap in 6 of 9 regions (SPM) or 4 of 9 (FLIRT); both amygdalae and R temporal pole are missing. At uncorrected p < .005 all 9 overlap. R IFG is 0 throughout (cell 30). The legend favours the cluster reading.','No change of outcome. The conclusion and notes now say that the threshold and, with clusters, the normalization decide the grade.'),
('fig3-social-higher-all-rois','reproduced','Social is higher in 11 of 11 ROIs under every combination (cell 32).','No change of outcome. A table and a figure of ROI coverage were added before this claim, and the reason for adopting the joint eigenvariate is stated (problems 4 and 10).'),
('fig3-bf-nine-of-eleven',P_,'In all 16 judged combinations, 7 of 9 ROIs have BF > 3 and 8 or 9 have BF > 1 (cell 34). R temporal pole (1.19 to 1.84) and R amygdala (0.38 to 2.35) never exceed 3.','No change of outcome. The conclusion now says that these two ROIs are covered only in part, and that with a mask threshold of 0.2, where they are complete, the count is still 7 of 9.'),
('fig3-no-credible-effect-ifg-ltp',P_,'Assumption, downsampling and normalization. R IFG is at or below 1 in 16 of 16 combinations. L temporal pole is in only 2 of 16, both FLIRT with linear downsampling, the least supported masks. The adopted value is 1.79 (cells 36, 38).','No change of outcome. The conclusion now gives the coverage of the left temporal pole and its value with all voxels (1.80).'),
('fig3-bayes-factor-values','not_reproduced','At most 2 of 11 values are within 10%, and at most 7 of 11 fall in the paper\'s band, in any judged combination (cell 38). Partial needs all 11 in band.','No change.'),
('discussion-tpj-absent','blocked','Neither the paper nor the archive defines a TPJ region or how it differs from OTJ. Significant voxels near it could be listed, but not judged.','No change of outcome. The list was added, for description only. It uses the strongest voxels of the NeuroSynth maps of three terms for the region as the usual place, and gives the extent of the occipito-temporal clusters.')]
assert [r[0] for r in R]==[o['claim'] for o in d['outcomes']] and all(O[c]['outcome']==o for c,o,_,_ in R)
d['verifications']=[dict(date='2026-12-30',kind='agent',by='Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)',
 reviewed=('Round 1, the executed notebook with the conclusion cells and the summary removed, the helper modules, the claims file and the paper. The verifier queried the archive\'s file list, tested helper functions on synthetic input and compared the Bayes factor with its own Monte Carlo version. It gave the same outcome as the attempt for all 12 claims and found no misreading of the paper\'s text in the claims file. It listed 11 problems. '
 'Those on single claims are answered under each. On the others, the notebook now says that a shortfall with 13 participants is not clean evidence against the paper (1), shows the fit of every normalized T1 to the template (3), says that the 14 as deposited count one brain twice and are no support (7), says that the images of sub-04 being sub-14\'s is an inference, with the difference of the two events files (8), and gives the small margins of the left-right check and calls its direction an inference (9). The docstring of hrf is corrected (11). '
 'Of what it could not check, the notebook now shows the normalization per participant, a coverage map with the ROIs and their voxel counts at a threshold of 0.2, and the forms of the Table 1 match. No lost ROI voxel is outside the field of view and most lie where the T1 has brain, so the loss is of functional signal; a part played by the alignment of the functional images to the T1 is not excluded. '
 'FLIRT and the R package BayesFactor cannot be pinned in the entry and were run outside the notebook. They agreed closely with the fits and Bayes factors here, and no outcome or number in this record rests on them. SPM was not run. The cell numbers in the reasons are those of the notebook handed over in this round.'),
 results=[dict(claim=c,agrees=True,outcome=o,reason=r,response=a) for c,o,r,a in R])]
s=yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=115); assert yaml.safe_load(s)==d
open(p,'w').write(s)
E
python3 $TMPDIR/rec.py && git diff --stat; grep -n "rather\|—" attempts/tso-2018-01.yaml
sed -i 's/runtime_minutes: 8/runtime_minutes: 9/' entries/tso-2018/entry.yaml
python3 - <<'E'
p='entries/tso-2018/README.md'; s=open(p).read()
for a,b in (("and right are reversed in the headers of the functional images, compared with the T1 images.","and right are reversed in the headers of the functional images, compared with the T1 images. That the T1 headers\nare the right ones is an inference."),
("the orientation of the functional images in every participant, and copies","the orientation of the functional images in every participant, the fit of every normalized T1 to the template,\nthe coverage of the ROIs, and copies"),
("It takes about eight minutes","It takes about nine minutes")):
    assert a in s,a; s=s.replace(a,b)
open(p,'w').write(s)
E
date -u; time python tools/entry.py all entries/tso-2018 2>&1 | tail -15; date -u
```

```
M entries/tso-2018/prep.py
 M entries/tso-2018/reproduce_tso_2018.ipynb
 M entries/tso-2018/tso.py
?? .bash_profile
?? .bashrc
?? .gitconfig
?? .idea
?? .mcp.json
?? .profile
?? .ripgreprc
                },
                "response": {
                  "description": "What the author changed or replied, kept apart from the verifier's reason.",
                  "type": "string"
                },
                "outcome": {
                  "description": "The outcome the verifier would give.",
                  "enum": [
                    "reproduced",
                    "partially_reproduced",
[... 107 more lines not kept]
```

**Agent**

The entry passes with 0 errors. Now I'll compare the clean run's outputs with the previous run and with my cached test, so I know the text matches these numbers.

**Agent calls Bash**

```bash
python3 - <<'E'
import json,os,re,difflib
T=os.environ['TMPDIR']; nb=json.load(open('executed/tso-2018/reproduce_tso_2018.ipynb'))
new={c['id']:''.join(''.join(o.get('text','')) for o in c.get('outputs',[])) for c in nb['cells'] if c['cell_type']=='code'}
old={}; 
for m in re.finditer(r"\n##### \[\d+\] code id=(\w+).*?\n(.*?)(?=\n##### |\Z)",open(T+'/nb.txt').read(),re.S): old[m[1]]=m[2]
norm=lambda s:[l.strip() for l in s.split('\n') if l.strip()]
for k,v in new.items():
    if k in old:
        miss=[l for l in norm(v) if l not in norm(old[k])]; gone=[l for l in norm(old[k].split('--- OUT',1)[-1]) if l not in norm(v) and '--- OUT' not in l and '<Figure' not in l and 'ipykernel' not in l]
        print(k,'new',len(miss),'gone',gone[:4])
t=open(T+'/t.txt').read()
for k in ('c07','c19','c24','c27','c50','c52','c55','c40','c43'):
    seg=t.split('@@'+k,1)[1].split('@@',1)[0]; print(k,'same as cached test:',all(l in seg for l in norm(new[k])))
print(new['c49'],[ (c['id'],o) for c in nb['cells'] for o in c.get('outputs',[]) if o['output_type']=='error'])
print(new['c17'][:900])
E
python tools/entry.py check entries/tso-2018 | tail -3; python tools/entry.py handover entries/tso-2018; git status --short | grep -v '^??'; git status --short entries attempts questions; grep -n " rather\|—" entries/tso-2018/*.* attempts/tso-2018-01.yaml; sed -n '/^verifications/,$p' attempts/tso-2018-01.yaml | head -40; rm -rf $TMPDIR/mm $TMPDIR/flirt; date -u
```

```
c01 new 0 gone []
c03 new 2 gone []
c05 new 0 gone []
c07 new 3 gone []
c09 new 0 gone []
c11 new 0 gone []
c12 new 0 gone []
c14 new 0 gone []
c16 new 1 gone ['68 runs processed in 3.4 min']
c17 new 0 gone []
c19 new 1 gone []
c21 new 0 gone []
c24 new 11 gone []
c27 new 5 gone []
c28 new 0 gone []
c31 new 0 gone []
c34 new 0 gone []
c37 new 0 gone []
c40 new 0 gone []
c43 new 0 gone []
[... 90 more lines not kept]
```

**Agent**

One wording fix in the record: FLIRT matched well on average but less well in one participant, so "agreed closely" is too strong. The record isn't part of the entry, so this needs no re-run.

**Agent calls Bash**

```bash
python3 - <<'E'
import yaml
p='attempts/tso-2018-01.yaml'; d=yaml.safe_load(open(p)); v=d['verifications'][0]
a="They agreed closely with the fits and Bayes factors here, and no outcome"
assert v['reviewed'].count(a)==1
v['reviewed']=v['reviewed'].replace(a,"The Bayes factors agreed closely. FLIRT placed the brain near the affine fits here on average, less so in one participant (sub-07). No outcome")
open(p,'w').write(yaml.safe_dump(d,sort_keys=False,allow_unicode=True,width=115))
E
python tools/entry.py check entries/tso-2018 | tail -2; git diff --quiet -- claims questions && echo claims/questions untouched
```

```
0 error(s)
claims/questions untouched
```

**Agent**

Round 1 is answered: no outcome changed, because the verifier gave the same outcome as the attempt for all 12 claims. The entry re-ran cleanly in about 8 minutes with 0 errors. Every number from before is unchanged, and the new text matches the new outputs.

**Added to the notebook**
- **Normalization:** each participant's fit to the template, with a figure. The SPM-style fit worked in all 13 (brain outline overlap, Dice, at least 0.978). A variant using FLIRT's own cost finds the same 4 of 9 regions as the affine fit.
- **ROI coverage:** a map and voxel counts. No missing voxel is outside the field of view; the functional signal is low there. With full coverage, 7 of 9 Bayes factors are still above 3.
- **Table 1 match:** of nine ways to resample and recluster, only the adopted one gives all 11 sizes exactly. No other gives more than 2.
- **Table 2 regions:** the "partially reproduced" grade is fragile. Leaving out one participant gives 4 regions, not 5, in 10 of 13 cases, and the fifth region (right fusiform) is a weak hit. The conclusion now says so.
- **TPJ:** significant voxels near its usual location are listed for description only; the claim stays blocked.

**Corrected**
- The text now says that 13 participants give less power than the paper's 14, and that the "14 as deposited" variant is no support for a claim.
- Two points are now called inferences: that sub-04's images belong to sub-14, and that the T1 headers have left and right correct. Both findings stay rated `critical`, for review in round 2.
- The reason for the "joint" eigenvariate is stated, and the `hrf` docstring is fixed.

**Checked outside the notebook**

These tools can't be pinned in the entry, so no outcome rests on them.
- **`anovaBF`:** agrees with my Bayes factors within 2.5% on all 22 values compared.
- **FLIRT:** lands 1.3 mm from my affine fit on average, but 3.6 mm in sub-07 (8.3 mm at worst).

**Not done**
- SPM was not run, so agreement with it is untested.
- A small misalignment between functional and T1 images can't be ruled out as part of the signal loss.
- No question for a reader was added, since the verifier found no misreading in the claims file.

## End of run

33 turns, 28 minutes, $2.52 at API prices, result: success.
