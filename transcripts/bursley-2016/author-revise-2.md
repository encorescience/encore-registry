# bursley-2016 · author-revise-2 · run 52868027223

Model `claude-opus-5-6`, Claude Code 2.1.354, permission mode `default`. Tools: `Task`, `Bash`, `Edit`, `EnterWorktree`, `ExitWorktree`, `Glob`, `Grep`, `ListAgents`, `NotebookEdit`, `Read`, `ReportFindings`, `SendMessage`, `Skill`, `TaskCreate`, `TaskGet`, `TaskList`, `TaskStop`, `TaskUpdate`, `ToolSearch`, `WebFetch`, `WebSearch`, `Write`.

**Agent calls Bash**

```bash
date -u; cat transcripts/bursley-2016/verifier-2-report.md; ls -la entries/bursley-2016 transcripts/bursley-2016 paper questions | head -80; wc docs/protocol.md
```

**Agent calls Bash**

```bash
cat docs/protocol.md
```

```
<persisted-output>
Output too large (48.8KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89546b48-02f7-48a6-901d-14d68777422c/tool-results/b1y5fd9nd.txt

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
Thu Dec 31 00:25:29 UTC 2026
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
[... 151 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 45,420p docs/protocol.md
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
[... 356 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 420,819p docs/protocol.md
```

```
the notes. The outcome is the one under the claim's own seed: the criterion
  is applied as it is written. When the five do not all give that outcome,
  set `seed_sensitive: true` on the outcome (step 5).
- **Put loading and reusable measures in a helper module**, so later notebooks
  on the dataset can import it. Say in its docstring where a parameter comes
  from: the claim's criterion (which cites the paper or its code), the
  passage of the paper it was taken from (author, step 1.6), an assumption
  (say what and why), or a standard choice for a detail that cannot change a
  result (say so).
- **Keep it fast.** Reduce the data to what the analysis needs as it loads.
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
[... 380 more lines not kept]
```

**Agent calls Bash**

```bash
ls -R attempts claims 2>/dev/null | grep -i bursley; grep -rl bursley-2016 --include=* . 2>/dev/null | grep -v '^./.git/' | head -20; cat entries/bursley-2016/README.md entries/bursley-2016/entry.yaml; nproc; free -g; df -h . | tail -1
```

```
bursley-2016-01.yaml
bursley-2016.yaml
./executed/bursley-2016/result.json
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/eventloop/__pycache__/__init__.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/eventloop/__pycache__/zmqstream.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/__pycache__/asyncio.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/__pycache__/error.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/__pycache__/constants.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/__pycache__/__init__.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/__pycache__/_typing.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/__pycache__/_future.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/socket.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/attrsettr.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/stopwatch.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/context.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/version.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/__init__.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/poll.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/tracker.cpython-313.pyc
./executed/bursley-2016/.venv/lib/python3.13/site-packages/zmq/sugar/__pycache__/frame.cpython-313.pyc
[... 77 more lines not kept]
```

**Agent calls Bash**

```bash
cat attempts/bursley-2016-01.yaml; ls -la executed/bursley-2016; head -c 600 executed/bursley-2016/result.json; ls questions/bursley* transcripts/bursley-2016 docs/agents
```

```
Exit code 2
schema_version: 3
id: bursley-2016-01
datasets:
- archive: openneuro
  id: ds000168
  version: 1.0.0
  doi: 10.18112/openneuro.ds000168.v1.0.0
  relation: primary
paper: doi:10.1371/journal.pone.0127522
date: 2026-12-30
entry: bursley-2016
provenance:
  kind: agent
  accountable:
    name: CatalystNeuro
  agent:
    harness: Claude Code
    model: claude-opus-5-6
    protocol: pilot-20
[... 183 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/show.py <<'E'
import json,sys
nb=json.load(open(sys.argv[1]))
a,b=int(sys.argv[2]),int(sys.argv[3])
for i,c in enumerate(nb['cells']):
    if not a<=i<=b: continue
    print(f"\n===== {i} {c['cell_type']} {c['metadata'].get('tags',[])} id={c.get('id')}")
    print(''.join(c['source']))
    for o in c.get('outputs',[]):
        t=o.get('text') or o.get('data',{}).get('text/plain')
        if t: print('--- OUT\n'+''.join(t))
E
f=$(find executed/bursley-2016 -maxdepth 1 -name '*.ipynb'); echo $f; python3 $TMPDIR/show.py $f 0 32
```

```
<persisted-output>
Output too large (37.3KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89546b48-02f7-48a6-901d-14d68777422c/tool-results/bzjlkyft4.txt

Preview (first 2KB):
executed/bursley-2016/reproduce_bursley_2016.ipynb

===== 0 markdown [] id=cell-00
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
f=$(find executed/bursley-2016 -maxdepth 1 -name '*.ipynb'); python3 $TMPDIR/show.py $f 33 80
```

```
<persisted-output>
Output too large (66.4KB). Full output saved to: /home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89546b48-02f7-48a6-901d-14d68777422c/tool-results/b3v310m76.txt

Preview (first 2KB):
===== 33 code ['claim:fig3-encoding-clusters'] id=cell-31
READINGS = {True: "(2a) screens modelled", False: "(2b) screens left in the baseline"}


def maps(contrast="encoding > baseline", screens=True, deposited=False):
    c = [R[s]["own", screens]["con"][contrast] for s in recordings]
    return np.array(c + ([R["sub-07"]["sub-11", screens]["con"][contrast]] if deposited else []))


groups = {(scr, dep): o.group(maps(screens=scr, deposited=dep)) for scr in (True, False) for dep in (False, True)}
for (scr, dep), g in groups.items():
    print(f"\n=== {READINGS[scr]}; " + (f"35 as deposited, sub-11's copy included" if dep else f"{g['df'] + 1} distinct recordings")
          + f"\nFWE 0.05 threshold t({g['df']}) = {g['u']:.2f} (random field {g['u_rf']:.2f}, Bonferroni {g['u_bonf']:.2f}); "
          f"smoothness {np.round(g['fwhm_mm'], 1)} mm; {g['mask'].sum()} voxels; {(np.nan_to_num(g['t']) > g['u']).sum()} above threshold")
    print("Clusters of more than 20 voxels, with their highest peak:")
    print(g["table"].round(2).to_string(index=False))
[... 20 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 55,330p attempts/bursley-2016-01.yaml
```

```
p = 0.471, as printed. The printed standard deviations (2.54 and 2.68) are those over all 70
    task occurrences; over the 35 subject means they are 2.29 and 2.21. Without sub-42, who scored 0 on
    all four tasks, p = 0.471.
- claim: vocabulary-rt-no-difference
  outcome: blocked
  blocked_by: data_missing
  notebook: reproduce_bursley_2016.ipynb
  output: finding-no-reaction-times
  notes: The dataset holds no reaction times. The events files have onset, duration and task for whole
    blocks, the scans files seven accuracy scores, and participants.tsv sex and age. The paper and its
    data statement name no other place for them.
- claim: fig3-encoding-clusters
  outcome: partially_reproduced
  assumed: true
  notebook: reproduce_bursley_2016.ipynb
  output: claim:fig3-encoding-clusters
  notes: Two of four clusters are found under both readings of the model. With the screens modelled (2a,
    adopted) the threshold is t(33) = 5.47. Left DLPFC has a peak of t = 8.45 at (-51, 8, 28), 9.0 mm from
    Table 1, and PrC one of t = 7.51 at (-24, -73, 40), 10.8 mm away. Left middle frontal and right
    precentral gyrus reach 4.05 and 4.22 within 15 mm. With the screens in the baseline (2b) the same two
[... 256 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89546b48-02f7-48a6-901d-14d68777422c/tool-results; head -c 26000 $T/bzjlkyft4.txt | tail -c 24000
```

```
ing-peaks | yes |
| fig4-dlpfc-discriminates-vocabulary-tasks | yes |
| fig4-prc-discriminates-vocabulary-tasks | yes |
| fig4-mfg-marginal-discrimination | yes |
| fig4-precentral-no-discrimination | yes |
| hippocampus-no-discrimination | yes |
| fig4-dlpfc-encoding-classified-as-distractor | yes |
| fig4-prc-encoding-not-above-chance | yes |
| no-temporal-proximity-effect | yes |

No step draws random numbers, so no claim has a seed.

===== 1 code [] id=cell-01
import os
for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "ITK_GLOBAL_DEFAULT_NUMBER_OF_THREADS"):
    os.environ[name] = "1"                                    # four recordings are processed side by side
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

import matplotlib.pyplot as plt
[... 360 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89546b48-02f7-48a6-901d-14d68777422c/tool-results; tail -c +26000 $T/bzjlkyft4.txt
```

```
0.024            0.028      0.573          68941 0.361  9.413            127
sub-41     A        0.022            0.040      0.632          67220 0.400 12.466            304
sub-42     B        0.035            0.062      0.582          68312 0.447 14.196             13
sub-45     B        0.065            0.051      0.505          65708 0.297  8.894            537
sub-46     A        0.021            0.025      0.571          66669 0.241 11.805              0
sub-47     B        0.018            0.040      0.657          68138 0.439 12.510            118
sub-48     A        0.024            0.042      0.643          65613 0.399 11.923            456
sub-49     A        0.045            0.032      0.729          66777 0.366 13.185            118

--- OUT
<Figure size 800x500 with 6 Axes>

===== 22 markdown [] id=cell-22
The mean images line up with the template; single recordings are checked in the next cell. `voxels_missing` counts the kept voxels
that fall outside the field of view; a sphere's missing voxels are left out of its patterns.

===== 23 code ['sanity'] id=cell-22b
inv = np.linalg.inv(template.affine)
target = ndimage.map_coordinates(template_data, inv[:3, :3] @ o.GRID_XYZ.T + inv[:3, 3:], order=1).reshape(o.SHAPE)
brain = np.isfinite(np.array([R[s]["own", True]["con"]["encoding > baseline"] for s in recordings])).all(0).reshape(o.SHAPE)
[... 203 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89546b48-02f7-48a6-901d-14d68777422c/tool-results; tail -c +2000 $T/b3v310m76.txt | head -c 28000
```

```
t_at_table1  max_t_within  found  peak_t             xyz     mm       k cluster_max_within
region                                                                                                      
PrC                      1.12          8.13   True    7.51  (-24, -73, 40)  10.82  4933.0              False
left MFG                 1.81          4.05  False     NaN             NaN    NaN     NaN                NaN
left DLPFC               7.71          8.45   True    8.45    (-51, 8, 28)   9.00   391.0              False
right precentral         3.07          4.22  False     NaN             NaN    NaN     NaN                NaN
Found: 2 of 4; found by the cluster's highest peak alone: 0 of 4

=== (2a) screens modelled; 35 as deposited, sub-11's copy included
FWE 0.05 threshold t(34) = 5.42 (random field 5.42, Bonferroni 5.76); smoothness [16. 16. 14.] mm; 57088 voxels; 5739 above threshold
Clusters of more than 20 voxels, with their highest peak:
 cluster    k     t     x     y    z
       4 4941 19.54 -24.0 -94.0  4.0
       5   58  9.23 -21.0 -31.0 -5.0
       6  108  9.17  -6.0  14.0 61.0
       2  400  8.69 -54.0  17.0 25.0
       9   39  8.50  21.0 -31.0 -2.0
      11  115  7.13  45.0  20.0 25.0
       3   60  7.12 -39.0  29.0 -5.0
Table 1 regions (found: a peak of such a cluster within 15 mm):
[... 400 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89546b48-02f7-48a6-901d-14d68777422c/tool-results; tail -c +30000 $T/b3v310m76.txt | head -c 28000
```

```
down [] id=cell-43
**Result: not reproduced.** Mean d' is 0.177, Z = 0.45, p = 0.325 over 34 recordings under the adopted
reading, against the paper's Z = 1.99, p = 0.023. No reading reaches p < 0.05 (the lowest is 0.313).
With the duplicated recording left in, p = 0.262. The 95% interval of the mean, -0.27 to 0.63, includes the
paper's value of about 0.30, so the data do not rule out an effect of the paper's size. Removing a
straight line over the run does not bring it out (d' = 0.128, p = 0.409).

===== 48 markdown [] id=cell-44
### fig4-prc-discriminates-vocabulary-tasks

> Indeed, both left DLPFC ... and PrC ( Z = 2.50, P = 0.006) contained local information sufficient for
> a linear classifier to discriminate between the tasks

===== 49 code ['claim:fig4-prc-discriminates-vocabulary-tasks'] id=cell-45
a_prc = show("PrC", "Z = 2.50, p = 0.006, mean d' about 0.43")
--- OUT
PrC: paper Z = 2.50, p = 0.006, mean d' about 0.43
                    centering folds d' from  mean d'  s.e.      Z     p  n above 0
         (1b) all four blocks  four    mean   -1.426 0.159 -4.916 1.000          3
         (1b) all four blocks  four  pooled   -1.406 0.164 -4.932 1.000          3
[... 398 more lines not kept]
```

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89546b48-02f7-48a6-901d-14d68777422c/tool-results; tail -c +58000 $T/b3v310m76.txt; sed -n 330,420p attempts/bursley-2016-01.yaml
```

```
ry
reading with the encoding volumes' own means gives p of 0.10 or more. With the training data's mean
removed instead, over the same two blocks, the percentage is 60 to 66% and p is 0.005 or less, which would not reproduce the claim.
The own-mean readings can hardly detect a shared mean pattern in this region either (38% for the
classifier's own training blocks), so this is weak evidence of absence.

===== 69 markdown [] id=cell-65
### no-temporal-proximity-effect

> We found no evidence of such a positive correlation between classification proportion and volume
> number of the encoding period ( r (33) = –0.31, P = 0.964)

===== 70 code ['claim:no-temporal-proximity-effect'] id=cell-66
cols_t = ["centering", "train", "encoding_mean", "dropped", "blocks", "r_volumes", "p_volumes", "r_subjects", "p_33df", "p_32df"]
print("Left DLPFC: paper r(33) = -0.31, p = 0.964 (one-tailed, positive r).")
print("r_volumes: reading (a), one point per volume; r_subjects: reading (b), mean of per-recording correlations, on the 33 degrees of freedom the criterion names and on the 32 of 34 recordings.")
print(enc["left DLPFC"][cols_t].to_string(index=False, float_format=lambda v: f"{v:.3g}"))
V = np.array([P[s]["enc"]["left DLPFC", "all", "C=1", "all", "joint", 4, 2] for s in recordings]).mean(1)
curve = 100 * V.mean(0)
print("\nAdopted reading, percentage by volume of the encoding period, means of 4 volumes from the fifth on:",
[... 211 more lines not kept]
```

**Agent calls Bash**

```bash
sed -n 1,140p entries/bursley-2016/offline.py; grep -n "def \|header\|fetch" entries/bursley-2016/offline.py; cat claims/bursley-2016.yaml | sed -n 1,60p
```

```
"""Loading and measures for OpenNeuro ds000168, snapshot 1.0.0 (Bursley et al. 2016, doi:10.1371/journal.pone.0127522).

The paper used SPM8 in MATLAB, which cannot be installed from a Python lock file. This module follows the published
source of SPM8 (github.com/spm/spm8 at commit SPM8_COMMIT) for the steps it re-implements, and takes the template from
it. Where each parameter comes from:

- realignment to the first image, 8 mm smoothing, six motion regressors, epochs, fixation as the implicit baseline,
  FWE P < 0.05 voxelwise, more than 20 voxels, spheres of 15 mm, 4 volumes dropped, d': the claims' criteria (Methods).
- realignment details (5 mm smoothing, 4 mm sampling, 2nd-degree splines), trilinear resampling, bounding box of the
  normalized images, HRF, 128 s high-pass, AR(1) by ReML, 0.8 masking threshold, grand mean of 100, random field
  theory: the SPM8 defaults (the criterion of fig3-encoding-clusters names them as the standard choice). At 3 mm the
  SPM8 default bounding box gives a grid on which all four peaks of Table 1 lie.
- coregistration (rigid, mutual information) and normalization (affine and SyN) use ANTs in place of SPM8's
  unified segmentation. This is a substitution, recorded as a deviation. The target is SPM8's own canonical/avg152T1.nii.
"""
import gzip
import hashlib
import io
import json
import os
[... 230 more lines not kept]
```

**Agent calls Bash**

```bash
grep -n -i "0\.003\|0\.024\|late\|three" transcripts/bursley-2016/verifier-1-report.md; grep -n -i "raises\|not in the \|output" tools/entry.py | head -30; ls tools schemas schema 2>/dev/null; grep -rn "critical" attempts/*.yaml -l | head -5; grep -n -A14 "^  findings:" attempts/*.yaml | head -60; git status --short; git diff --stat
```

```
7:| fig2-distractor-improves-recall | reproduced | Cell 13: 8.73 (1.75) against 7.94 (1.88), t(34) = 2.142, p = 0.039, n = 35. All three values are within tolerance. The notebook uses the paper's stated chance level (5⅓). The result is thin: Wilcoxon p = 0.056, and neither distractor block alone reaches 0.05. |
40:   - With p = 0.054, small changes cross 0.05. Centering over 48 volumes and then dropping 4 gives 54.75%, p = 0.003. Using three blocks gives 52.5%, p = 0.024.
58:   - `template_r` is low for sub-30 (0.328), with no individual check shown.
18:- notebooks are committed without outputs;
28:go to --output-dir (default: executed/<name>/, which git ignores). A notebook
237:        if any(c.cell_type == "code" and (c.get("outputs") or c.get("execution_count")) for c in nb.cells):
238:            report.error(rel / name, "commit notebooks without outputs (clear them before committing)")
269:                    report.error(path.relative_to(ROOT), f"claim {c['id']!r} depends on {other!r}, which is not in the file")
389:            shown, tag = f.get("notebook"), f.get("output")
392:                                    f"(`notebook` and `output`)")
396:                                    f"output shows it (`notebook`, `output`)")
400:                    report.error(where, f"finding {n}: notebook {shown!r} is not in the entry")
452:                report.error(path.relative_to(ROOT), f"claim {outcome.get('claim')!r} is not in the claims file")
459:                             "and names no notebook; give the notebook that tests it (`notebook`) and its cell (`output`)")
466:                report.error(path.relative_to(ROOT), f"notebook {notebook!r} is not in the entry")
467:            tag = outcome.get("output")
546:def tagged_outputs(notebook: Path) -> dict[str, str]:
555:                for o in cell.get("outputs", []):
561:def upgrade_python(entry_dir: Path, version: str, before: Path, output_dir: Path, timeout: int,
568:    if lock(entry_dir, version) or run(e
[... 152 more lines not kept]
```

**Agent**

The report changes no outcome. What's left is wording fixes plus a few outputs it says were never printed. I'm looking at the archive files behind those before I edit.

**Agent calls Bash**

```bash
export PYTHONPATH=entries/bursley-2016 PYTHONDONTWRITEBYTECODE=1; cat > $TMPDIR/x.py <<'E'
import offline as o, zlib, urllib.request, collections, nibabel as nib
f=o.list_files(); g=o.list_files("00001")
print("differ", sorted(k for k in set(f)|set(g) if k not in f or k not in g or f[k]["id"]!=g[k]["id"]), len(f),len(g))
print("sizes differ",[k for k in f if k in g and f[k]["size"]!=g[k]["size"]])
for k in f:
    if k in("README","CHANGES") or k.endswith(".json"): print("##",k); print(o.fetch(f[k]["url"]).decode())
for k in("CHANGES","dataset_description.json"):
    if k in g: print("## old",k,o.fetch(g[k]["url"]).decode())
D=collections.Counter()
for k in sorted(f):
    if k.endswith("bold.nii.gz"):
        r=urllib.request.Request(f[k]["url"],headers={"Range":"bytes=0-65535"})
        raw=urllib.request.urlopen(r).read()
        h=nib.Nifti1Header(zlib.decompressobj(31).decompress(raw,400)[:348]); D[h["descrip"].item().decode(),h.get_data_shape()]+=1
print(D)
rec=sum(v["size"] for k,v in f.items() if k.endswith(".nii.gz")); print(rec/1e9, (rec-sum(v["size"] for k,v in f.items() if k.startswith("sub-11") and k.endswith(".nii.gz")))/1e9)
E
executed/bursley-2016/.venv/bin/python $TMPDIR/x.py; sed -n 60,120p attempts/bursley-2016-01.yaml >/dev/null; sed -n 370,405p tools/entry.py; date -u
```

```
differ ['CHANGES', 'dataset_description.json'] 223 223
sizes differ ['CHANGES', 'dataset_description.json']
## CHANGES
1.0.0 2019-05-16
  - Added link to corresponding publication
1.0.0 20160421
    - Initial Publishing

## README
Offline Processing in Associative Learning

This is structural and functional MRI data from 35 healthy volunteers that accompanies 
Bursley et al. (2015), "Awake, Offline Processing During Associative Learning." Subjects 
encoded paired associates and then performed a distractor task before being probed on 
associate pairs. Pattern analyses suggest that encoded memories were reactivated during 
the distractor task, and performance of the distractor task led to superior recall for 
the associate pairs, compared to a control condition in which no distractor task was 
performed.


[... 160 more lines not kept]
```

**Agent calls Bash**

```bash
cat > $TMPDIR/edit.py <<'E'
import json
p="entries/bursley-2016/reproduce_bursley_2016.ipynb"
raw=open(p).read(); nb=json.loads(raw)
C={c["id"]:c for c in nb["cells"]}
def ed(i,*prs):
    s="".join(C[i]["source"])
    for a,b in prs:
        assert s.count(a)==1,(i,s.count(a),a)
        s=s.replace(a,b)
    C[i]["source"]=s.splitlines(keepends=True) if isinstance(C[i]["source"],list) else s
ed("cell-00",("00001, differs from it in `CHANGES` and `dataset_description.json` alone, so the choice changes no\nresult.",
 "00001, differs from it in `CHANGES` and `dataset_description.json` alone (file ids compared in the cell\n`finding-duplicate-recording`), so the choice changes no result."))
ed("cell-06",("pair = [",'''print("Files that differ between 00001 and 1.0.0, by id or presence:",
      sorted(k for k in files.keys() | old.keys() if files.get(k, {}).get("id") != old.get(k, {}).get("id")))
pair = ['''))
ed("cell-07",("Whose it is can be told from the task\norder, tested further down.","Whose task\norder it fits is tested further down."))
ed("cell-20",('print(f"{len(R)} recordings processed in','''images = [files[f"{s}/{k}"]["size"] for s in recordings for k in (f"func/{s}_task-OP_bold.nii.gz", f"anat/{s}_T1w.nii.gz")]
print(f"Image files read here: {len(images)}, {sum(images) / 1e9:.2f} GB")
print(f"{len(R)} recordings processed in'''))
ed("cell-27",("The shared recording follows sub-07's order, not sub-11's. It is therefore used as sub-07's, and\nsub-11's own images are missing from the dataset: the image analyses have 34 recordings.",
"The shared recording follows sub-07's order, not sub-11's, so sub-11's own images are missing from the\ndataset. It is used as sub-07's. Fifteen subjects share that order, so the order is consistent with\nsub-07 and does not by itself identify the person. The image analyses have 34 recordings."))
C["cell-24"]["metadata"]["tags"].append("own-order-fits-better")
ed("cell-28",('print("Slices that are zero','''def description(url):                                          # the header alone, from the first 64 kB of the file
    request = o.urllib.request.Request(url, headers={"Range": "bytes=0-65535"})
    with o.urllib.request.urlopen(request, timeout=120) as r:
        start = zlib.decompressobj(31).decompress(r.read(65536), 348)
    return o.nib.Nifti1Header(start)["descrip"].item().decode()
print("Header description of every BOLD file:", pd.Series([description(files[f"{s}/func/{s}_task-OP_bold.nii.gz"]["url"]) for s in subjects]).value_counts().to_dict())
texts = [k for k in files if k in ("README", "CHANGES") or k.endswith(".json")]
words = ("motion", "realign", "movement", "mcflirt", "fsl", "preproc", "correct", "register")
print("Text files searched:", texts, "for", words)
print("  found:", {k: hit for k in texts if (hit := [w for w in words if w in o.fetch(files[k]["url"]).decode().lower()])})
print("Slices that are zero'''))
ed("cell-28",("image = o.read_nifti(","import zlib\nimage = o.read_nifti("))
ed("cell-29",("The dataset does not say so, and","The header of every BOLD file names FSL5.0, and the\nREADME, `CHANGES` and the JSON files mention no such step (words searched above). The"),)
ed("cell-29",("The six motion regressors","six motion regressors") if False else ("The the six","The six")) if "The the six" in "".join(C["cell-29"]["source"]) else None
ed("cell-61",("The effect is\nnot specific to left DLPFC either: the left hippocampus, which does not discriminate the tasks, gives\n51.9%, p = 0.023.",
"A region\nthat does not discriminate the tasks passes the same test: the left hippocampus gives 51.9%, p = 0.023."))
ed("cell-61",("- All the other readings with the encoding volumes' own means gives p","- All other two-block readings with the encoding volumes' own means give p"))
ed("cell-57",("It was adopted for the\nreason above before its result was computed.","It was adopted for the\nreason above, by the author's account before its result was computed, which the files cannot confirm."))
ed("cell-64",("which would not reproduce the claim.\n","which would not reproduce the claim.\nWith all three encoding blocks it is 55.7%, p = 0.049. Dropping or keeping the first 4 volumes changes no outcome.\n"))
ed("cell-66",('V = np.array([P[s]["enc"]','''two = enc["left DLPFC"].query("blocks == 2")
print(f"Reading (b), {len(two)} two-block rows: r {two.r_subjects.min():.2f} to {two.r_subjects.max():.2f}; p >= 0.05 on 33 degrees of freedom in {(two.p_33df >= 0.05).sum()}:",
      sorted(two.p_33df[two.p_33df >= 0.05].round(3)))
V = np.array([P[s]["enc"]'''))
ed("cell-67",("positive in 26 of the 29 recordings where it is defined.","positive in 26 of the 29 recordings where it is defined. That reading (b) is mixed: p is 0.05 or more on\n33 degrees of freedom in 4 of the 24 two-block rows (0.057 twice, 0.106 and 0.121). It does not decide\nunder the criterion; reading (a) does."))
ed("cell-68",("| not reproduced (assumption) |","| not reproduced (assumption, unstable) |"),
("The behavioural results are reproduced to the printed digits. The encoding map agrees with the paper in\nleft DLPFC and in part in PrC.",
"The two accuracy results are reproduced, with the paper's means and t-values to the printed digits (the\nrecall p is 0.039 where the paper prints 0.040). The reaction-time result could not be tested. The encoding\nmap agrees with the paper in left DLPFC and, less securely, in PrC, where the match is lost with the affine\nnormalization alone."),
("They are weak nulls: slow signal change leaves the classifier of the vocabulary tasks with\nlittle power, and the encoding result changes with details the paper does not give.",
"They are weak nulls: slow signal change probably leaves the classifier of the vocabulary tasks with\nlittle power, which was not measured, and the result for encoding in left DLPFC is unstable, as it changes\nwith details the paper does not give."),
("The task order shows that the recording is\n  sub-07's; sub-11's is missing.","The recording fits\n  sub-07's task order and not sub-11's, so sub-11's own images are missing."),
("before deposit, and nothing says so.","before deposit, and the README and the JSON files do not say so."))
end="\n" if raw.endswith("\n") else ""
ind=1 if raw.startswith('{\n "') else 2
open(p,"w").write(json.dumps(nb,indent=ind,ensure_ascii=False)+end)
E
python3 $TMPDIR/edit.py && git diff entries | cat; grep -n "^import zlib\|import zlib" entries/bursley-2016/*
```

```
diff --git a/entries/bursley-2016/reproduce_bursley_2016.ipynb b/entries/bursley-2016/reproduce_bursley_2016.ipynb
index c3647558..5eefb893 100644
--- a/entries/bursley-2016/reproduce_bursley_2016.ipynb
+++ b/entries/bursley-2016/reproduce_bursley_2016.ipynb
@@ -15,8 +15,8 @@
     "**Dataset.** [OPENNEURO:ds000168](https://openneuro.org/datasets/ds000168/versions/1.0.0), snapshot\n",
     "1.0.0, [doi:10.18112/openneuro.ds000168.v1.0.0](https://doi.org/10.18112/openneuro.ds000168.v1.0.0).\n",
     "The paper cites the dataset without a version. 1.0.0 is the most recent snapshot. The only other one,\n",
-    "00001, differs from it in `CHANGES` and `dataset_description.json` alone, so the choice changes no\n",
-    "result. The git or git-annex id of each metadata file read is printed below; those of the images are\n",
+    "00001, differs from it in `CHANGES` and `dataset_description.json` alone (file ids compared in the cell\n",
+    "`finding-duplicate-recording`), so the choice changes no result. The git or git-annex id of each metadata file read is printed below; those of the images are\n",
     "in the snapshot's file list, which the code reads.\n",
     "\n",
     "**What the dataset holds.** One T1 image and one 528-volume BOLD run for each of 35 subjects, the\n",
@@ -159,6 +159,8 @@
     "old = o.list_files(\"00001\")\n",
     "print(\"Same two pairs in the earlier snapshot 00001:\", all(\n",
     "    old[a][\"id\"] == old[b][\"id\"] for a, b in same[same.str.len() > 1]))\n",
+    "print(\"Files that differ between 00001 and 1.0.0, by id or presence:\",\n",
[... 174 more lines not kept]
```

**Agent**

Before the full run, which takes about 20 minutes, I'll test the new lines on their own.

**Agent calls Bash**

```bash
cat > $TMPDIR/e2.py <<'E'
p="entries/bursley-2016/reproduce_bursley_2016.ipynb"; s=open(p).read()
a="sorted(two.p_33df[two.p_33df >= 0.05].round(3)))"; assert s.count(a)==1
s=s.replace(a,"sorted(two.p_33df[two.p_33df >= 0.05].round(3).tolist()))"); open(p,"w").write(s)
import json
C={c["id"]:"".join(c["source"]) for c in json.loads(s)["cells"]}
import sys; sys.path.insert(0,"entries/bursley-2016")
g={}
exec(C["cell-01"],g); g["cols"]=[c for c in g["scores"].columns if c!="filename"]; exec(C["cell-06"],g)
g["recordings"]=[x for x in g["subjects"] if x!="sub-11"]
exec("\n".join(l for l in C["cell-20"].splitlines() if l.startswith(("images =","print(f\"Image files"))),g)
exec(C["cell-28"].split('print("Slices')[0],g)
E
MPLBACKEND=agg PYTHONDONTWRITEBYTECODE=1 executed/bursley-2016/.venv/bin/python $TMPDIR/e2.py | tail -25
```

```
ds000168 snapshot 1.0.0: 223 files, 35 subjects

Files outside the subject folders and derivatives, with their ids:
  CHANGES                         101 bytes  13fcd379c2f81f39b818a30771a0aa564e70b82c
  README                         1551 bytes  5381ec144070e32e2068b8d08616b5061c22c999
  dataset_description.json        979 bytes  a917e84a6b2f13b61d760d3f7fec5a9c3414fd57
  T1w.json                        204 bytes  30cf729a621967fcca26d3fc67ef7649b72f93b1
  participants.tsv                453 bytes  b739ebd127ddaa5e948ce44b611deec89f1f16c6
  task-OP_bold.json               839 bytes  5953ca6b03f0b9710013ecb14e81e971fd687e3a
Image files: 70 ; distinct checksums: 68
  MD5E-s100605453--5567a00b6e2070fbc6b5c5eabaaed205.nii.gz: ['sub-11/func/sub-11_task-OP_bold.nii.gz', 'sub-07/func/sub-07_task-OP_bold.nii.gz']
  MD5E-s10283565--e2fea48c01dbc4d8b44c900be6cf4b91.nii.gz: ['sub-11/anat/sub-11_T1w.nii.gz', 'sub-07/anat/sub-07_T1w.nii.gz']
Same two pairs in the earlier snapshot 00001: True
Files that differ between 00001 and 1.0.0, by id or presence: ['CHANGES', 'dataset_description.json']

The tables of the two subjects differ:
       sex   age order  FirstALDT  SecondALDT  ALIR  FirstALDTVoc  SecondALDTVoc  FirstALFloatVoc  SecondALFloatVoc
sub-07   M  18.0     A          6           8     6            10              8                8                 9
sub-11   F   NaN     B         12          10    12             5              5                7                 8
Image files read here: 68, 3.75 GB
[... 4 more lines not kept]
```

**Agent**

All of those print what the text says. The README, `entry.yaml` and the record come next, so that one full run covers everything.

**Agent calls Bash**

```bash
cat > $TMPDIR/e3.py <<'E'
import re
def sub(p,prs):
    s=open(p).read()
    for a,b in prs:
        assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
    open(p,"w").write(s)
sub("entries/bursley-2016/README.md",[
("classified as the distractor-condition task | Not reproduced (assumption) |","classified as the distractor-condition task | Not reproduced (assumption, unstable) |"),
("weak evidence of absence, as slow signal change leaves the classifier little power. The two results on\nencoding activity depend on which mean is removed from the encoding volumes and on whether the first 4 are\ndropped, which the paper does not say; for left DLPFC the readings give all three outcomes.",
"weak evidence of absence, as slow signal change probably leaves the classifier little power. The two results\non encoding activity depend on which mean is removed from the encoding volumes, which the paper does not say.\nThe one for left DLPFC is unstable: it also depends on whether the first 4 encoding volumes are dropped, and its\nreadings give all three outcomes."),
("It takes about 17 minutes on 4 CPUs, most of it\n  registration, and streams 3.7 GB.","It takes about 20 minutes on 4 CPUs, nearly all of it\n  the processing of the images, of which it streams 3.75 GB."),
("The recording follows sub-07's task order,\nso sub-11's images are missing","The recording follows sub-07's task order and not sub-11's,\nso sub-11's own images are missing"),
])
sub("entries/bursley-2016/entry.yaml",[("runtime_minutes: 18","runtime_minutes: 20")])
A="attempts/bursley-2016-01.yaml"
sub(A,[
(""" Peak
    height and cluster size depend on the normalization and the threshold more than the presence of a
    cluster does.""",""" With
    the affine part of the normalization alone the PrC match is lost, while the left DLPFC peak is 8.12 in
    place of 8.45 and its cluster 344 voxels in place of 391."""),
("All other readings with the encoding volumes' own means give p of 0.054 to 0.639","All other two-block readings with the encoding volumes' own means give p of 0.054 to 0.639"),
("The left hippocampus, which does not\n    discriminate the tasks, gives 51.9%, p = 0.023, so the effect is not specific to left DLPFC.",
 "A region that does not discriminate the\n    tasks passes the same test, the left hippocampus with 51.9%, p = 0.023."),
("verification, before its own result was computed.","verification, by the author's account before its own result was computed, which the files cannot confirm."),
("With the training data's means removed the percentage is 60 to\n    66% with p of 0.005 or less, which would not reproduce the claim.",
 "With the training data's means removed, over the same\n    two blocks, the percentage is 60 to 66% with p of 0.005 or less, which would not reproduce the claim. With all\n    three encoding blocks it is 55.7%, p = 0.049. Dropping or keeping the first 4 volumes changes no outcome."),
("positive in 26 of the 29 recordings where it is defined. The volumes",
 "positive in 26 of the 29 recordings where it is defined. Reading (b) is mixed, as p is 0.05 or\n    more on 33 degrees of freedom in 4 of its 24 two-block rows (0.057 twice, 0.106 and 0.121). It does not decide. The volumes"),
("""The recording follows sub-07's task order (variance explained by the
    task blocks 0.078 against 0.050 for sub-11's; every other recording fits its own order better), so the
    files under sub-11 are a copy and sub-11's own images are missing.""",
"""The recording follows sub-07's task order and not sub-11's (variance
    explained by the task blocks 0.078 against 0.050, cell finding-copy-follows-sub-07), and every other recording
    fits its own subject's order better (cell own-order-fits-better), so sub-11's own images are missing. Fifteen
    subjects share sub-07's order, so it does not by itself identify the person."""),
("before deposit, and neither the README nor the\n    sidecars say so.","before deposit, and neither the README nor the\n    JSON files mention it."),
("and the header description reads FSL5.0.","and the header description of all 35 files reads FSL5.0."),
("""      which would be partially. A mean over""","""      which would be partially. Centering over 48 volumes and then dropping 4 gives p = 0.003, and three
      blocks give p = 0.024. A mean over"""),
])
R=[
("fig2-distractor-improves-recall","reproduced","Cell 13. All three values are within tolerance, p = 0.039.",
 "The summary no longer says that the behavioural results are reproduced to the printed digits. It names the two accuracy results, their means and t-values, and the recall p of 0.039 against the printed 0.040."),
("vocabulary-accuracy-no-difference","reproduced","Cell 16.","No change."),
("vocabulary-rt-no-difference","blocked","Cell 9 now covers the MRIQC tables as well.","The summary now says that the reaction-time result could not be tested."),
("fig3-encoding-clusters","partially_reproduced","The any-local-maximum assumption is stated and follows the criterion's wording (\\\"a peak\\\"). The PrC half is weak: it is lost with affine-only normalization, and under (2a) with the duplicate kept in.",
 "The summary now says that the PrC match is less secure and is lost with the affine normalization alone. SPM8 itself was not run, as it needs MATLAB."),
("table1-encoding-peaks","not_reproduced","1 of 8 values is within tolerance under (2a), 0 of 8 under (2b).",
 "The sentence that peak height and cluster size depend on the normalization and the threshold more than the presence of a cluster does is removed, as no output shows it. The affine-only values are given in its place."),
("fig4-dlpfc-discriminates-vocabulary-tasks","not_reproduced","Cell 46. The lowest p of any reading is 0.313.",
 "The summary now says that slow signal change probably leaves the classifier little power, and that power was not measured."),
("fig4-prc-discriminates-vocabulary-tasks","not_reproduced","Cell 49. The lowest p of any reading is 0.081. The two variants that pass (cell 49, p = 0.031; cell 42, p = 0.018) do not decide under the criterion, and both are disclosed.","The same change to the summary."),
("fig4-mfg-marginal-discrimination","not_reproduced","Cell 52. The lowest p is 0.270.","The same change to the summary."),
("fig4-precentral-no-discrimination","reproduced","Cell 55. Weak evidence, and stated as such.","No change."),
("hippocampus-no-discrimination","reproduced","Cell 58. The atlas assumption is stated and reasonable, as the criterion lets the atlas decide.","No change."),
("fig4-dlpfc-encoding-classified-as-distractor","not_reproduced","Agrees, as an unstable result. Cell 64: 51.44%, p = 0.242. All three assumptions are stated and each is reasonable. Changing only the dropped volumes gives 52.21%, Z = 1.79, p = 0.037, which would reproduce the claim. The outcome should therefore always be quoted with the word \\\"unstable\\\". That the joint mean was adopted before its own result was computed is the author's statement, and the files cannot confirm it.",
 "The README and the summary table now say unstable beside the outcome. The notebook and the record say that the timing of the choice is the author's account and cannot be confirmed from the files. The sentence that the effect is not specific to left DLPFC is reworded as the verifier proposed. Two sensitivity results left out of the verifier's round 1 reason above (p = 0.003 and p = 0.024) are added to it."),
("fig4-prc-encoding-not-above-chance","reproduced","Cell 67: 49.67%, p = 0.623. Every own-mean reading agrees and every training-mean reading disagrees. The assumption is stated.",
 "The notes now say that 60 to 66% holds over the same two blocks, and give the three-block variant (55.7%, p = 0.049). The README no longer says that this result depends on dropping the first 4 volumes."),
("no-temporal-proximity-effect","not_reproduced","Cell 70. Under reading (a), which decides, r is 0.79 or more in every row. No `assumed` flag is needed. Reading (b) does not decide, but the conclusion should say that it is mixed: 4 of the 24 two-block rows have p >= 0.05 on 33 degrees of freedom.",
 "The notebook prints that count, and the conclusion and the notes say that reading (b) is mixed."),
]
import textwrap
def q(k,t,ind):
    return "\n".join(textwrap.wrap(f'{k}: "{t}"',108,initial_indent=ind,subsequent_indent=ind+"  ",break_long_words=False,break_on_hyphens=False))+"\n"
o="- date: '2026-12-31'\n  kind: agent\n  by: \"Independent agent run by CatalystNeuro (same harness, separate context, did not write the notebook)\"\n"
o+=q("reviewed","Round 2. The full executed notebook with its conclusions, the helper module, the attempt record, the README and the claims file. The verifier read outputs, figures and code, and did not query the archive or re-run anything. Its report is transcripts/bursley-2016/verifier-2-report.md. It agreed with all 13 outcomes and again found no place where the claims file misreads the paper, so no question to a reader was added. No change of outcome is proposed.","  ")
o+="  results:\n"
for c,out,r,resp in R:
    o+=f"  - claim: {c}\n    agrees: true\n    outcome: {out}\n"+q("reason",r,"    ")+q("response",resp,"    ")
o+="  findings:\n  - finding: 1\n    agrees: true\n"
o+=q("reason","Cell 6 prints identical checksums for both the BOLD and the T1 pair, and the differing sex, task order and scores, in 1.0.0 and for the same two pairs in 00001. That the recording follows sub-07's task order is in cell 28 and that every other recording fits its own order better in cell 26; both are correct, but the finding should name these cells too. Fifteen subjects share order A, so the recording is consistent with sub-07 but does not identify that person uniquely. \\\"sub-11's own images are missing\\\" is well supported. `critical` is right: one recording is deposited as two subjects, one of them with the wrong task order, and the notebook reports no notice of it in the files.","    ")
o+=q("response","Severity kept. The statement now names the two other cells, and no longer says that the files under sub-11 are the copy. It says that sub-11's own images are missing and that the shared order does not identify the person. The notebook and the README are worded the same way.","    ")
s=open(A).read(); assert s.endswith("\n"); open(A,"w").write(s+o)
E
python3 $TMPDIR/e3.py && python tools/entry.py check entries/bursley-2016; grep -n "sub-11 are a copy" attempts/bursley-2016-01.yaml; grep -nE "—|\brather\b" attempts/bursley-2016-01.yaml entries/bursley-2016/README.md entries/bursley-2016/*.ipynb; date -u; tail -40 attempts/bursley-2016-01.yaml
```

```
0 error(s)
86:  - 34 recordings, where the paper has 35, as the images of sub-11 are a copy of those of sub-07.
Thu Dec 31 00:28:08 UTC 2026
    outcome: not_reproduced
    reason: "Agrees, as an unstable result. Cell 64: 51.44%, p = 0.242. All three assumptions are stated and
      each is reasonable. Changing only the dropped volumes gives 52.21%, Z = 1.79, p = 0.037, which would
      reproduce the claim. The outcome should therefore always be quoted with the word \"unstable\". That
      the joint mean was adopted before its own result was computed is the author's statement, and the files
      cannot confirm it."
    response: "The README and the summary table now say unstable beside the outcome. The notebook and the
      record say that the timing of the choice is the author's account and cannot be confirmed from the
      files. The sentence that the effect is not specific to left DLPFC is reworded as the verifier
      proposed. Two sensitivity results left out of the verifier's round 1 reason above (p = 0.003 and p =
      0.024) are added to it."
  - claim: fig4-prc-encoding-not-above-chance
    agrees: true
    outcome: reproduced
    reason: "Cell 67: 49.67%, p = 0.623. Every own-mean reading agrees and every training-mean reading
      disagrees. The assumption is stated."
    response: "The notes now say that 60 to 66% holds over the same two blocks, and give the three-block
[... 23 more lines not kept]
```

**Agent**

The checks pass. Two last wording fixes for consistency, then the full run. It already uses all 4 CPUs and is a single notebook, so splitting it wouldn't make it faster.

**Agent calls Bash**

```bash
python3 - <<'E'
def sub(p,a,b):
    s=open(p).read(); assert s.count(a)==1,(a,s.count(a)); open(p,"w").write(s.replace(a,b))
A="attempts/bursley-2016-01.yaml"
sub(A,"as the images of sub-11 are a copy of those of sub-07.","as the images filed under sub-11 are identical to those of sub-07.")
sub(A,"and 0.80 to 0.94 under every reading of the classifier,","0.80 to 0.94 under every two-block reading of the classifier and 0.79 to 0.82 with all three encoding blocks,")
sub("entries/bursley-2016/reproduce_bursley_2016.ipynb","Slow signal change also weakens the adopted two-fold reading.","Slow signal change probably also weakens the adopted two-fold reading.")
E
grep -n -B1 -A4 "two-block reading of the classifier" attempts/bursley-2016-01.yaml
time python tools/entry.py all entries/bursley-2016; date -u
```

```
228-  notes: With one point per volume r = 0.80 over 44 volumes under the adopted reading (one-tailed
229:    p = 4.5e-11), 0.80 to 0.94 under every two-block reading of the classifier and 0.79 to 0.82 with all three encoding blocks, where the paper has r(33) = -0.31.
230-    The percentage rises from 37.5% in volumes 5 to 8 to between 52 and 61% from volume 21 on, in both task orders
231-    (r 0.89 and 0.52). Any 35 consecutive volumes give r of 0.59 to 0.83. Reading (b), the mean of
232-    per-recording correlations, gives 0.29, p = 0.043 on the paper's 33 degrees of freedom and 0.045 on the 32
233-    of 34 recordings, positive in 26 of the 29 recordings where it is defined. Reading (b) is mixed, as p is 0.05 or
Installed kernelspec registry-bursley-2016 in executed/bursley-2016/.venv/share/jupyter/kernels/registry-bursley-2016
0 error(s)
pass  reproduce_bursley_2016.ipynb  (841 s)

real	14m16.706s
user	47m54.122s
sys	1m23.876s
Thu Dec 31 00:42:32 UTC 2026
```

**Agent**

The run passed in 14 min. Next I'm comparing its outputs with the previous run's, and checking whether a README edit would force a re-run.

**Agent calls Bash**

```bash
T=/home/runner/.claude/projects/-home-runner-work-encore-registry-encore-registry/89546b48-02f7-48a6-901d-14d68777422c/tool-results
f=executed/bursley-2016/reproduce_bursley_2016.ipynb
python3 $TMPDIR/show.py $f 0 32 > $TMPDIR/a; python3 $TMPDIR/show.py $f 33 80 > $TMPDIR/b
diff <(tail -n +2 $T/bzjlkyft4.txt) $TMPDIR/a | grep '^[<>]' | cut -c1-260; echo =======; diff $T/b3v310m76.txt $TMPDIR/b | grep '^[<>]' | cut -c1-260
sed -n 590,632p tools/entry.py; cat executed/bursley-2016/result.json
```

```
< 00001, differs from it in `CHANGES` and `dataset_description.json` alone, so the choice changes no
< result. The git or git-annex id of each metadata file read is printed below; those of the images are
> 00001, differs from it in `CHANGES` and `dataset_description.json` alone (file ids compared in the cell
> `finding-duplicate-recording`), so the choice changes no result. The git or git-annex id of each metadata file read is printed below; those of the images are
> print("Files that differ between 00001 and 1.0.0, by id or presence:",
>       sorted(k for k in files.keys() | old.keys() if files.get(k, {}).get("id") != old.get(k, {}).get("id")))
> Files that differ between 00001 and 1.0.0, by id or presence: ['CHANGES', 'dataset_description.json']
< order and scores differ. The recording is counted once below. Whose it is can be told from the task
< order, tested further down.
> order and scores differ. The recording is counted once below. Whose task
> order it fits is tested further down.
> images = [files[f"{s}/{k}"]["size"] for s in recordings for k in (f"func/{s}_task-OP_bold.nii.gz", f"anat/{s}_T1w.nii.gz")]
> print(f"Image files read here: {len(images)}, {sum(images) / 1e9:.2f} GB")
< 34 recordings processed in 17.9 min
> Image files read here: 68, 3.75 GB
> 34 recordings processed in 12.9 min
< ===== 26 code ['sanity'] id=cell-24
> ===== 26 code ['sanity', 'own-order-fits-better'] id=cell-24
< The shared recording follows sub-07's order, not sub-11's. It is therefore used as sub-07's, and
< sub-11's own images are missing from the dataset: the image analyses have 34 recordings.
[... 131 more lines not kept]
```

**Agent**

Every analysis number matches the previous run. Only the timings and the new lines differ. Last come the record checks, which don't need a re-run.

**Agent calls Bash**

```bash
(python tools/entry.py check entries/bursley-2016; python tools/claims_check.py --help >/dev/null 2>&1; python - <<'E'
import yaml
d=yaml.safe_load(open("attempts/bursley-2016-01.yaml")); v=d["verifications"]
print(len(v),[(len(r["results"]),len(r.get("findings",[]))) for r in v])
o={x["claim"]:x["outcome"] for x in d["outcomes"]}
print("same outcomes:",all(o[r["claim"]]==r["outcome"] for r in v[1]["results"]), "proposed:",[x["claim"] for x in d["outcomes"] if "proposed" in x])
print(d["findings"][0]["statement"]); print(d["findings"][2]["statement"])
E
) ; git diff --stat; ls -A entries/bursley-2016; date -u
```

```
0 error(s)
2 [(13, 0), (13, 1)]
same outcomes: True proposed: []
sub-07 and sub-11 have the same T1 image and the same BOLD run, byte for byte, while their sex, task order and scores differ. The recording follows sub-07's task order and not sub-11's (variance explained by the task blocks 0.078 against 0.050, cell finding-copy-follows-sub-07), and every other recording fits its own subject's order better (cell own-order-fits-better), so sub-11's own images are missing. Fifteen subjects share sub-07's order, so it does not by itself identify the person. An analysis that takes the files as given counts one person twice and models sub-11 with the wrong blocks.
The BOLD runs appear to have been realigned before deposit, and neither the README nor the JSON files mention it. The largest shift from the first volume is 0.085 mm over 22 minutes in all 34 distinct recordings (median 0.033 mm), and the header description of all 35 files reads FSL5.0. The original motion estimates are not given, so motion cannot be modelled or used to exclude subjects as in the paper. The archive's MRIQC table also gives a mean framewise displacement of at most 0.041 mm.
 attempts/bursley-2016-01.yaml                     | 151 +++++++++++++++++++---
 entries/bursley-2016/README.md                    |  17 +--
 entries/bursley-2016/entry.yaml                   |   2 +-
 entries/bursley-2016/reproduce_bursley_2016.ipynb |  72 +++++++----
 4 files changed, 192 insertions(+), 50 deletions(-)
README.md
__pycache__
entry.yaml
offline.py
reproduce_bursley_2016.ipynb
requirements.in
requirements.lock.txt
Thu Dec 31 00:42:57 UTC 2026
```

**Agent**

## Round 2 revision of `bursley-2016-01`

**Outcomes:** none changed and none are proposed for change. The verifier agreed with all 13: 5 reproduced, 1 partially reproduced, 6 not reproduced and 1 blocked. The full run passed in 14 minutes, the entry check gives 0 errors, and every analysis number is the same as in the previous run.

### Outputs added to the notebook
- **Snapshots:** 00001 and 1.0.0 are now compared file by file. Only `CHANGES` and `dataset_description.json` differ.
- **Earlier realignment:** the header description of all 35 BOLD files reads FSL5.0. A word search of the README, `CHANGES` and JSON files finds no mention of realignment or motion correction.
- **Data read:** the image processing reads 3.75 GB.
- **Temporal claim, reading (b):** p is 0.05 or more in 4 of its 24 two-block rows. The conclusion now calls this reading mixed; reading (a) still decides.

### Wording corrected
- **All nine unsupported sentences:** each is now removed, reworded or backed by a printed output.
- **Left DLPFC encoding:** the README and summary table now say "unstable" beside this outcome. The notebook and record say that the files cannot confirm when the joint mean was chosen.
- **PrC encoding:** the record now gives the three-block variant (55.7%, p = 0.049). The README no longer says this result depends on dropping the first 4 volumes.
- **My summary of round 1:** I added two sensitivity results I had left out of the verifier's reason for left DLPFC encoding (p = 0.003 and p = 0.024).

### Critical finding (sub-07 and sub-11 share images)
The verifier agreed with the `critical` rating, so it stays. The finding now names the two other cells that support it. It also says that 15 subjects share that task order, so the order alone does not identify the person.

### Not done
- **SPM8:** not run, because it needs MATLAB. The PrC match in the encoding map therefore still depends on the ANTs normalization.
- **Subject-specific hippocampus:** not run. The paper names no segmentation tool, the criterion lets the atlas decide, and the verifier accepted this.
- **Classifier power:** not measured. The text now says slow signal change "probably" leaves little power.
- **Questions for a reader:** none added, as the verifier found no misreading in the claims file.
- **Runtime:** the README and `entry.yaml` give about 20 minutes. The last two runs took 14 and 19.

## End of run

24 turns, 18 minutes, $1.64 at API prices, result: success.
